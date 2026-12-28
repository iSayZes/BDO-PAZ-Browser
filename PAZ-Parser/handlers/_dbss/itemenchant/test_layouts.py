"""The documented block layouts read back from a small built file and its offset file."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from _dbss.itemenchantbackendtest.parser import LAYOUTS as FRONT_LAYOUTS, parse_itemenchantbackendtest_records
from .back_fields import BACK_FIELD_NAMES
from .class_array_block import read_block
from .class_array_shapes import SHAPE_1096, SHAPE_1118, SHAPE_1192, SHAPE_1754, ArrayShape
from .class_list_block import check_block, front_end
from .class_list_shapes import SHAPE_2151, SHAPE_3435, SHAPE_3561, BlockShape
from .contents_event import CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX, CONTENTS_EVENT_MARBLE_DICE, NO_CONTENTS_EVENT
from .layouts import LAYOUTS
from .life_slots import NO_LIFE_EQUIP_TYPE, NO_LIFE_RESTRICT_TYPE
from .parser import (
    build_character_item_index,
    build_customized_item_box_index,
    build_enchant_key_item_index,
    build_enhancement_type_item_index,
    build_item_icon_index,
    build_item_name_kr_index,
    build_marble_dice_group_item_index,
    build_mesh_key_item_index,
    parse_itemenchant_records,
)
from .slot_labels import NO_SLOT


_ITEM = 10011
_LEVEL_1_KEY = (1 << 24) | _ITEM
_ENCHANT_KEY = 6
_NAME = "바스터 롱소드"
_ICON = "New_Icon/06_PC_EquipItem/00_Common/01_Weapon/00010011.dds"
_SECOND_STRING = "ITEM_BIC_HIT_1"
_SKILL_KEY = 0x1234
_SECOND_SKILL_KEY = 0x5678
_CLASS_MESH_KEY = 7_005
_SERVANT_MESH_KEY = 1_011
# Warrior and Valkyrie, the class types with the skill key.
_SKILL_CLASSES = (0, 24)
_SKILL_CLASS_MASK = sum(1 << bit for bit in _SKILL_CLASSES)
# The value client 1749 stores on items without a contents event.
_NO_EVENT_1749 = 123
# Name, condition script, icon, description, pet script, second string, box prompt, Exchange Info.
_TEXTS = (_NAME, "", _ICON, "설명", "", _SECOND_STRING, "", "")
_CHARACTER = 2053
# Above 16 bits, which only client 3561 can hold.
_WIDE_CHARACTER = 70_001
_CUSTOMIZED_ITEM = 7
_ENHANCEMENT_TYPE = 19
_CRYSTAL_GROUP = 17
# Three days, as the Inventory 30% DC Coupon stores (itemenchant_dbss.md).
_EXPIRATION_MINUTES = 4_320
# The price, weight and trade fields, with values that do not repeat.
_SALE_FIELDS = {
    "for_trade": True,
    "personal_trade": True,
    "weight": 1_000,
    "buy_price": 5_000_000_000,
    "sell_price": 1_551,
    "is_cash": True,
    "guild_stock_level": 6,
    "is_removable": True,
    "repair_price": 100_000,
}
# The fields the newer blocks store after their Message Tail, with values that do not repeat.
_BACK_FIELDS = {
    "item_access_level": 10,
    "repair_time": 4_500_000,
    "maxest_percent_for_item_market": 150_000,
    "minest_percent_for_item_market": 700_000,
    "base_price_for_item_market": 6_000_000_000,
    "max_register_count_for_item_market": 500,
    "jewel_equip_type": 18,
    "jewel_color_type": 6,
    "jewel_demolition_rate": 900_000,
    "collect_tool_type": 11,
    "collect_time": 9_000,
    "need_contribute": 50,
    "target_type": 1,
    "enchant_difficulty": 3,
    "expiration_period_type": 2,
    "expiration_period_param1": -1,
    "expiration_period_param2": 86_400_000,
    "connect_ui": 4,
    "market_filter_1": 8,
    "market_filter_2": 5,
    "item_properties": 155,
    "fairy_feed_key": 7,
    "restore_type": 9,
}


def _back(*fields: str) -> tuple[int, ...]:
    return tuple(_BACK_FIELDS[field] for field in fields)


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


def _str8(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("ascii")


def _packed(size: int, *fields: tuple[int, str, tuple[int, ...]]) -> bytes:
    """`size` zero bytes with each (offset, format, values) packed into them."""
    part = bytearray(size)
    for offset, layout, values in fields:
        struct.pack_into(f"<{layout}", part, offset, *values)
    return bytes(part)


_ITEM_MARKET = _back(
    "maxest_percent_for_item_market", "minest_percent_for_item_market",
    "base_price_for_item_market", "max_register_count_for_item_market",
)
_EXPIRATION_PERIOD = _back("expiration_period_type", "expiration_period_param1", "expiration_period_param2")


def _array_header(key: int, shape: ArrayShape) -> bytes:
    """Everything before the first counted list."""
    front = _packed(
        0x63,
        (0x00, "I", (key,)),
        (0x0E, "B", (shape.slot_count,)),  # no slot
        (0x53, "i", (_SALE_FIELDS["weight"],)),
        (0x58, "BI", (1, _EXPIRATION_MINUTES)),  # do_apply_directly, expiration_minutes
        (0x60, "B", (1,)),  # for_trade
    )
    if not shape.has_awaken_equip_type:
        front = front[:0x51] + front[0x52:]
    # Both slot lists sit in front of `+0x51` and grow with the slot count.
    front = front[:0x10] + bytes(2 * (shape.slot_count - 32)) + front[0x10:]
    if shape.servant_flags:
        # Warrior and Valkyrie, and servant kind 1.
        masks = _packed(32 + shape.servant_flags, *((bit, "B", (1,)) for bit in (*_SKILL_CLASSES, 33)))
    else:
        masks = struct.pack("<QI", _SKILL_CLASS_MASK, 1 << 1)
    limits = _packed(
        0x7A,
        (0x00, "II", (0, 0x7FFF_FFFF)),  # required_level, max_level
        (0x0D, "B", (1,)),  # is_removable
        (0x0E, "B", _back("item_access_level")),
        (0x0F, "qq", (_SALE_FIELDS["buy_price"], _SALE_FIELDS["sell_price"])),
        (0x37, "qq", (_SALE_FIELDS["repair_price"], _BACK_FIELDS["repair_time"])),
        (0x67, "iiqH", _ITEM_MARKET),
    )
    return front + masks + bytes(shape.mask_padding) + limits


def _array_event_part(shape: ArrayShape, event: int) -> bytes:
    part = _packed(
        0x47,
        (0x00, "BBi", _back("jewel_equip_type", "jewel_color_type", "jewel_demolition_rate")),
        (0x0A, "Hii", (event, _CUSTOMIZED_ITEM, 0)),
        (0x19, "Bq", _back("collect_tool_type", "collect_time")),
        (0x29, "h", _back("need_contribute")),
        (0x2D, "B", (1,)),  # is_cash
        (0x32, "B", (_SALE_FIELDS["guild_stock_level"],)),
        (0x36, "B", _back("target_type")),
        (0x38, "H", (_CHARACTER,)),
    )
    if not shape.has_is_enchantable:
        part = part[:0x2E] + part[0x2F:]
    return part if shape.has_event_param3 else part[:0x14] + part[0x18:]


def _class_arrays(shape: ArrayShape) -> bytes:
    """The Class Skill Block as arrays: the mesh keys per class type follow the skill keys, then those per servant kind."""
    class_mesh_keys = 4 * shape.class_count
    return _packed(
        shape.class_skills_size,
        *((4 * bit, "I", (_SKILL_KEY,)) for bit in _SKILL_CLASSES),
        *((class_mesh_keys + 2 * bit, "H", (_CLASS_MESH_KEY,)) for bit in _SKILL_CLASSES),
        (class_mesh_keys + 2 * shape.class_count, "H", (_SERVANT_MESH_KEY,)),
    )


def _array_class_part(shape: ArrayShape, *, has_class_skills: bool) -> bytes:
    enchant = b"\x01" + bytes(0x15B) + struct.pack("<3I", 2, 7, 8) + bytes(0x1D) if shape.has_inline_enchant else b""
    if not has_class_skills:
        return enchant + b"\x00"
    return enchant + b"\x01" + _class_arrays(shape)


def _array_block(
    key: int,
    shape: ArrayShape = SHAPE_1754,
    *,
    has_class_skills: bool = True,
    event: int = CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX,
) -> bytes:
    """A block of a client up to 1784 with an entry in most of its lists, so the walk has to skip them."""
    market = _packed(
        0x46,
        (0x10, "B", _back("enchant_difficulty")),
        (0x22, "B", (1,)),  # personal_trade
        (0x24, "Biq", _EXPIRATION_PERIOD),
        (0x31, "H", (32_767,)),  # no durability
        (0x34, "i", _back("connect_ui")),
        (0x3A, "BB", _back("market_filter_1", "market_filter_2")),
        (0x40, "B", _back("item_properties")),
    )
    texts = (
        b"".join(_str8(text) if at in (2, 5) else _str16(text) for at, text in enumerate(_TEXTS))
        if shape.has_inline_texts
        else struct.pack(f"<{len(_TEXTS)}I", *range(len(_TEXTS)))
    )
    tail = bytearray(shape.tail_size)
    if shape.family_inventory_at is not None:
        tail[shape.family_inventory_at] = 2  # Family Inventory allowed
        tail[shape.family_inventory_at + 1] = _BACK_FIELDS["restore_type"]
    return b"".join((
        _array_header(key, shape), struct.pack("<Q", 1), bytes(16),
        _array_event_part(shape, event), struct.pack("<Q", 0),
        bytes(8), struct.pack("<QII", 2, 1, 2),
        market, _array_class_part(shape, has_class_skills=has_class_skills),
        bytes(4 if shape.has_special_event_gap else 2),  # special_event_type and the gap
        struct.pack("<II", 1, 0x6016CFF7), bytes(2),
        struct.pack("<II", 1, 5131) if shape.has_fifth_list else struct.pack("<I", 5131),
        struct.pack("<QH", 1, 0),
        _packed(0x1B, (0x09, "I", (_ENCHANT_KEY,)), (0x19, "H", _back("fairy_feed_key"))),
        texts, b"\x01", struct.pack("<I", 1), bytes(shape.tail_entry_size), tail,
        struct.pack("<IH", 1, 0) if shape.has_end_list else b"", b"\x00" if shape.has_end_byte else b"",
    ))


def _array_files(shape: ArrayShape, *blocks: tuple[int, bytes]) -> tuple[bytes, bytes]:
    """The two files of a client up to 1784, without the block sizes when the texts are in a string table."""
    if shape.has_inline_texts:
        return _files(list(blocks))
    data = bytearray(b"PABR" + struct.pack("<I", len(blocks)))
    rows = b""
    for key, block in blocks:
        rows += struct.pack("<III", key, len(data), 0)
        data += block
    table_start = len(data)
    data += struct.pack("<I", len(_TEXTS))
    for text in _TEXTS:
        raw = text.encode("utf-16-le")
        data += struct.pack("<BI", 1, len(raw)) + raw
    data += struct.pack("<II", table_start, 0)
    offsets = b"PABR" + struct.pack("<I", len(blocks)) + rows + struct.pack("<III", 0, 8 + len(rows), 0)
    return bytes(data), offsets


def _class_skills(shape: BlockShape) -> bytes:
    """The Class Skill Block of a newer client: one skill key, one class entry and one servant entry."""
    if shape.class_arrays is not None:
        return _class_arrays(shape.class_arrays)
    return b"".join((
        struct.pack("<III", _SKILL_KEY, 0, 1), shape.mesh_entry.pack(0, _CLASS_MESH_KEY),
        struct.pack("<I", 1), shape.mesh_entry.pack(4, _SERVANT_MESH_KEY),
    ))


def _shaped_header(key: int, shape: BlockShape, equip_slot: int, character: int, *, has_class_skills: bool) -> bytes:
    """Everything up to the Class Skill Block, with two `sub_types` bytes where the client counts them."""
    front = _packed(0x10, (0x00, "I", (key,)), (0x0E, "B", (equip_slot,)))
    masks = _packed(
        0x1F,  # from +0x3E
        (0x01, "i", (_SALE_FIELDS["weight"],)),
        (0x0D, "B", (1,)),  # for_trade
        (0x0F, "QI", (_SKILL_CLASS_MASK, 1 << 1)),
    )
    limits = _packed(
        0x27,  # from +0x61
        (0x00, "II", (0, 0x7FFF_FFFF)),  # required_level, max_level
        (0x0D, "qqq", (_SALE_FIELDS["buy_price"], _SALE_FIELDS["sell_price"], _SALE_FIELDS["repair_price"])),
        (0x25, "H", (NO_CONTENTS_EVENT,)),
    )
    params = shape.event_param.pack(_CUSTOMIZED_ITEM) + shape.event_param.pack(0) * 2
    flags = _packed(0x05, (0x04, "B", (1,)))  # is_cash, from +0xA0
    guild = _packed(0x04, (0x01, "B", (_SALE_FIELDS["guild_stock_level"],)))  # from +0xA6
    last = _packed(
        0x20,  # from +0xAC
        (0x18, "B", (1,)),  # personal_trade
        (0x19, "H", (32_767,)),  # no durability
        (0x1F, "B", (has_class_skills,)),
    )
    return b"".join((
        front, bytes([shape.slot_count]) * shape.slot_count, masks,
        struct.pack("<I", 2) + bytes(2) if shape.has_counted_5d else b"\x00", limits,
        params, flags, b"\x00", bytes(shape.has_byte_after_a5), guild,
        shape.character_id.pack(character), last,
    ))


def _message_tail(shape: BlockShape) -> bytes:
    """The Message Tail with the slot list and the bytes after it."""
    tail = bytearray(shape.message_tail) + b"\x78" * shape.slot_count + bytes(shape.slot_gap)
    tail[shape.is_removable_at] = 1
    if shape.has_enhancement_type:
        struct.pack_into("<I", tail, 0x0D, _ENHANCEMENT_TYPE)
    if shape.life_equip_type_at is not None:
        tail[shape.life_equip_type_at] = shape.no_life_equip_type
    if shape.life_restrict_type_at is not None:
        tail[shape.life_restrict_type_at] = NO_LIFE_RESTRICT_TYPE
    return bytes(tail)


def _price_part(shape: BlockShape) -> bytes:
    return _packed(
        shape.price_part,
        (0x00, "B", _back("item_access_level")),
        (0x19, "q", _back("repair_time")),
        (0x41, "iiqH", _ITEM_MARKET),
    )


def _jewel_part(shape: BlockShape) -> bytes:
    # The documented offsets, by the size of the part.
    collect, contribute, target = {32: (0x06, 0x13, 0x17), 36: (0x06, 0x14, 0x1A), 40: (0x0A, 0x18, 0x1E)}[shape.jewel_part]
    return _packed(
        shape.jewel_part,
        (0x00, "BBi", _back("jewel_equip_type", "jewel_color_type", "jewel_demolition_rate")),
        (collect, "Bq", _back("collect_tool_type", "collect_time")),
        (contribute, "h", _back("need_contribute")),
        (target, "B", _back("target_type")),
    )


def _window_part(shape: BlockShape) -> bytes:
    difficulty, period = (0x09, 0x0A) if shape.window_part == 35 else (0x0C, 0x0F)
    return _packed(
        shape.window_part,
        (difficulty, "B", _back("enchant_difficulty")),
        (period, "Biq", _EXPIRATION_PERIOD),
        (period + 0x0D, "i", _back("connect_ui")),
        (period + 0x11, "BB", _back("market_filter_1", "market_filter_2")),
        (period + 0x17, "B", _back("item_properties")),
    )


def _shaped_back(shape: BlockShape) -> bytes:
    """Everything after the icon, with an entry in most lists so the walk has to skip them."""
    # The one ASCII text is `second_string`, the others are read past.
    late = b"".join(_str16("설명") if is_wide else _str8(_SECOND_STRING) for is_wide in shape.texts.late)
    fairy = _packed(shape.fairy_part, ({14: 0x0C, 15: 0x0D, 23: 0x15}[shape.fairy_part], "H", _back("fairy_feed_key")))
    restore = _packed(shape.restore_part, ({1: 0x00, 5: 0x03, 6: 0x04}[shape.restore_part], "B", _back("restore_type")))
    end = bytearray(shape.end_part)
    if shape.crystal_group_from_end is not None:
        struct.pack_into("<H", end, shape.end_part - shape.crystal_group_from_end, _CRYSTAL_GROUP)
    return b"".join((
        _packed(shape.icon_tail, (0x00, "B", (1,)), (0x0D, "B", (2,))),  # marketable, family_inventory
        _str16("메시지") * shape.texts.message_count, _message_tail(shape), _price_part(shape),
        struct.pack("<Q", 1), bytes(16), _jewel_part(shape),
        struct.pack("<Q", 1) + bytes(16) if shape.has_wide_popup_items else struct.pack("<I", 1) + bytes(12), bytes(8),
        struct.pack("<Q", 2), bytes(2 * shape.character_entry), _window_part(shape),
        struct.pack("<I", 1), bytes(4), fairy, late,
        struct.pack("<I", 1), bytes(4), restore, struct.pack("<I", 1), bytes(2), end,
    ))


def _shaped_block(
    key: int, shape: BlockShape, character: int = _CHARACTER, *, has_class_skills: bool = True,
) -> bytes:
    """A block of client 1832 or later that takes no equipment slot."""
    return b"".join((
        _shaped_header(key, shape, shape.slot_count, character, has_class_skills=has_class_skills),
        _class_skills(shape) if has_class_skills else b"",
        bytes(4), struct.pack("<II", 1, 0x6016CFF7),  # special_event_type, two more bytes and a u32 list
        struct.pack("<QH", 1, 5) if shape.has_second_value_list else b"",
        struct.pack("<I", _ENCHANT_KEY), _str16(_NAME), _str8(_ICON), _shaped_back(shape),
    ))


def _files(blocks: list[tuple[int, bytes]]) -> tuple[bytes, bytes]:
    """`itemenchant.dbss` holding the (key, block) pairs, and its offset file."""
    data = bytearray(struct.pack("<I", len(blocks)))
    rows = []
    for key, block in blocks:
        rows.append(struct.pack("<III", key, len(data), len(block)))
        data += block
    end_of_rows = 8 + 12 * len(rows)
    offsets = b"PABR" + struct.pack("<I", len(rows)) + b"".join(rows) + struct.pack("<III", 0, end_of_rows, 0)
    return bytes(data), offsets


def _array_files_1784() -> tuple[bytes, bytes]:
    return _array_files(SHAPE_1754, (_ITEM, _array_block(_ITEM)), (_LEVEL_1_KEY, _array_block(_LEVEL_1_KEY)))


def test_client_1784_items_read_with_the_meanings_of_the_newer_blocks() -> None:
    (item,) = parse_itemenchant_records(*_array_files_1784())

    assert (item["item_id"], item["max_enchant_level"], item["enchant_key"]) == (_ITEM, 1, _ENCHANT_KEY)
    assert (item["name_kr"], item["second_string"]) == (_NAME, _SECOND_STRING)
    assert item["icon_path"].endswith("00010011.dds")
    assert (item["equip_slot"], item["contents_event_type"]) == (NO_SLOT, CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX)
    assert item["skill_keys"] == [_SKILL_KEY]
    assert (item["max_level"], item["max_durability"], item["crystal_group"]) == (None, None, None)
    assert item["marketable"] and item["family_inventory"]
    assert (item["do_apply_directly"], item["expiration_minutes"]) == (True, _EXPIRATION_MINUTES)


def test_the_layouts_give_the_same_fields_in_the_same_order() -> None:
    (item_1784,) = parse_itemenchant_records(*_array_files_1784())
    for shape in (SHAPE_3435, SHAPE_3561):
        (item,) = parse_itemenchant_records(*_files([(_ITEM, _shaped_block(_ITEM, shape))]))

        assert list(item_1784) == list(item)
        assert (item["equip_slot"], item["contents_event_type"]) == (NO_SLOT, NO_CONTENTS_EVENT)
        assert (item["enchant_key"], item["name_kr"]) == (_ENCHANT_KEY, _NAME)
        # Stored 0: applies on use, never expires.
        assert (item["do_apply_directly"], item["expiration_minutes"]) == (False, None)


def test_client_3561_items_hold_a_character_id_above_16_bits() -> None:
    index = build_character_item_index(*_files([(_ITEM, _shaped_block(_ITEM, SHAPE_3561, _WIDE_CHARACTER))]))

    assert index == {_WIDE_CHARACTER: _ITEM}


def test_client_1784_items_hold_the_price_weight_and_trade_fields() -> None:
    (item_1784,) = parse_itemenchant_records(*_array_files_1784())

    assert {field: item_1784[field] for field in _SALE_FIELDS} == _SALE_FIELDS


def test_client_1784_files_feed_the_lookup_indexes() -> None:
    data, offsets = _array_files_1784()

    assert build_item_icon_index(data, offsets)[_ITEM].endswith("00010011.dds")
    assert build_enchant_key_item_index(data, offsets) == {_ENCHANT_KEY: (_ITEM,)}
    assert build_character_item_index(data, offsets) == {_CHARACTER: _ITEM}
    assert build_customized_item_box_index(data, offsets) == {_CUSTOMIZED_ITEM: (_ITEM,)}
    assert build_mesh_key_item_index(data, offsets) == {_CLASS_MESH_KEY: (_ITEM,)}


@pytest.mark.parametrize("block", [
    pytest.param(_array_block(_ITEM, has_class_skills=False), id="1784"),
    pytest.param(_shaped_block(_ITEM, SHAPE_3435, has_class_skills=False), id="3435"),
    pytest.param(_shaped_block(_ITEM, SHAPE_3561, has_class_skills=False), id="3561"),
])
def test_a_block_without_class_skills_reads_the_fields_after_it(block: bytes) -> None:
    """`has_class_skills` 0 leaves the block out, and every later field follows the byte directly."""
    data, offsets = _files([(_ITEM, block)])

    (item,) = parse_itemenchant_records(data, offsets)
    assert (item["enchant_key"], item["name_kr"]) == (_ENCHANT_KEY, _NAME)
    assert item["skill_keys"] == []
    assert build_mesh_key_item_index(data, offsets) == {}


def test_a_block_with_a_byte_too_many_names_where_each_layout_broke() -> None:
    data, offsets = _files([(_ITEM, _array_block(_ITEM) + b"\x00")])

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 58: .*; Layout 57: .*; Layout 29: .*before the block end"):
        parse_itemenchant_records(data, offsets)


def test_the_layout_covering_the_client_is_tried_first() -> None:
    set_handler_client(1784)
    data, offsets = _files([(_ITEM, bytes(64))])

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 29: .*; Layout 58: .*; Layout 57: "):
        parse_itemenchant_records(data, offsets)


_LIST_LAYOUTS = [
    pytest.param(layout.clients[0].first, layout.shape, id=f"layout_{layout.number}")
    for layout in LAYOUTS
    if isinstance(layout.shape, BlockShape)
]


@pytest.mark.parametrize(("client", "shape"), _LIST_LAYOUTS)
def test_every_newer_layout_reads_the_same_item(client: int, shape: BlockShape) -> None:
    # One small block can fit a neighbouring layout too, so the client decides, as in the app.
    set_handler_client(client)
    files = _files([(_ITEM, _shaped_block(_ITEM, shape))])

    (item,) = parse_itemenchant_records(*files)
    assert {field: item[field] for field in _SALE_FIELDS} == _SALE_FIELDS
    assert {field: item[field] for field in BACK_FIELD_NAMES} == _BACK_FIELDS
    assert (item["name_kr"], item["second_string"], item["enchant_key"]) == (_NAME, _SECOND_STRING, _ENCHANT_KEY)
    assert (item["equip_slot"], item["contents_event_type"]) == (NO_SLOT, NO_CONTENTS_EVENT)
    assert (item["class_mask"], item["servant_kinds"], item["skill_keys"]) == (_SKILL_CLASS_MASK, 1 << 1, [_SKILL_KEY])
    assert (item["contents_event_param1"], item["character_id"]) == (_CUSTOMIZED_ITEM, _CHARACTER)
    assert (item["max_level"], item["max_durability"]) == (None, None)
    assert item["marketable"] and item["family_inventory"]
    assert (item["life_equip_type"], item["life_restrict_type"]) == (NO_LIFE_EQUIP_TYPE, NO_LIFE_RESTRICT_TYPE)
    assert item["enhancement_type"] == (_ENHANCEMENT_TYPE if shape.has_enhancement_type else None)
    assert item["crystal_group"] == (None if shape.crystal_group_from_end is None else _CRYSTAL_GROUP)
    assert build_item_icon_index(*files)[_ITEM].endswith("00010011.dds")
    assert build_enhancement_type_item_index(*files) == (
        {_ENHANCEMENT_TYPE: (_ITEM,)} if shape.has_enhancement_type else {}
    )
    assert build_mesh_key_item_index(*files) == {_CLASS_MESH_KEY: (_ITEM,)}


@pytest.mark.parametrize(("client", "shape"), _LIST_LAYOUTS)
def test_a_newer_block_must_end_at_its_last_byte(client: int, shape: BlockShape) -> None:
    del client
    block = _shaped_block(_ITEM, shape)

    check_block(block, 0, len(block), shape)
    with pytest.raises(ValueError, match="the walk ends at"):
        check_block(block + b"\x00", 0, len(block) + 1, shape)
    with pytest.raises(ValueError, match="the walk ends at"):
        check_block(block, 0, len(block) - 1, shape)


@pytest.mark.parametrize(
    ("client", "shape"),
    [pytest.param(layout.clients[0].first, layout.shape, id=f"layout_{layout.number}") for layout in FRONT_LAYOUTS],
)
def test_the_front_file_reads_the_items_of_the_whole_blocks(client: int, shape: BlockShape) -> None:
    """`itemenchantbackendtest.dbss` holds the blocks up to the end of their Message Tail."""
    set_handler_client(client)
    block = _shaped_block(_ITEM, shape)
    (item,) = parse_itemenchant_records(*_files([(_ITEM, block)]))

    front = block[:front_end(block, 0, len(block), shape)]
    (front_item,) = parse_itemenchantbackendtest_records(struct.pack("<I", 1) + front)
    del front_item["block_size"]
    assert front_item == {field: item[field] for field in front_item}


def test_a_list_count_past_any_position_does_not_fit() -> None:
    """A layout tried on another client can read a u64 count of any size."""
    block = _shaped_block(_ITEM, SHAPE_2151)
    count_at = block.index(struct.pack("<QHI", 1, 5, _ENCHANT_KEY))
    broken = block[:count_at] + b"\xFF" * 8 + block[count_at + 8:]

    with pytest.raises(ValueError, match="the lists run past the file|the lists run past its end"):
        check_block(broken, 0, len(broken), SHAPE_2151)


_ARRAY_LAYOUTS = [
    pytest.param(layout.clients[0].first, layout.shape, id=f"layout_{layout.number}")
    for layout in LAYOUTS
    if isinstance(layout.shape, ArrayShape)
]


@pytest.mark.parametrize(("client", "shape"), _ARRAY_LAYOUTS)
def test_every_older_layout_reads_the_same_item(client: int, shape: ArrayShape) -> None:
    # One small block can fit a neighbouring layout too, so the client decides, as in the app.
    set_handler_client(client)
    files = _array_files(shape, (_ITEM, _array_block(_ITEM, shape)))

    (item,) = parse_itemenchant_records(*files)
    assert {field: item[field] for field in _SALE_FIELDS} == _SALE_FIELDS
    restore_type = _BACK_FIELDS["restore_type"] if shape.family_inventory_at is not None else None
    assert {field: item[field] for field in BACK_FIELD_NAMES} == {**_BACK_FIELDS, "restore_type": restore_type}
    assert (item["name_kr"], item["second_string"], item["enchant_key"]) == (_NAME, _SECOND_STRING, _ENCHANT_KEY)
    assert (item["class_mask"], item["servant_kinds"], item["skill_keys"]) == (_SKILL_CLASS_MASK, 1 << 1, [_SKILL_KEY])
    assert (item["contents_event_param1"], item["character_id"]) == (_CUSTOMIZED_ITEM, _CHARACTER)
    assert (item["max_level"], item["max_durability"]) == (None, None)
    assert item["marketable"]
    assert item["family_inventory"] is (shape.family_inventory_at is not None)
    assert build_item_icon_index(*files)[_ITEM].endswith("00010011.dds")
    assert build_item_name_kr_index(*files) == {_ITEM: _NAME}
    assert build_mesh_key_item_index(*files) == {_CLASS_MESH_KEY: (_ITEM,)}


@pytest.mark.parametrize(("client", "shape"), _ARRAY_LAYOUTS)
def test_an_older_block_must_end_at_its_last_byte(client: int, shape: ArrayShape) -> None:
    del client
    block = _array_block(_ITEM, shape)

    for data in (block + b"\x00", block[:-1]):
        with pytest.raises(ValueError, match="before the block end|runs past its record"):
            read_block(data, 0, len(data), shape, _TEXTS)


def test_an_item_for_every_class_sets_the_whole_mask_from_its_flags() -> None:
    set_handler_client(1118)
    block = bytearray(_array_block(_ITEM, SHAPE_1118))
    block[0x62:0x62 + 32] = b"\x01" * 32

    (item,) = parse_itemenchant_records(*_array_files(SHAPE_1118, (_ITEM, bytes(block))))
    assert item["class_mask"] == 0xFFFF_FFFF_FFFF_FFFF


def test_the_highest_event_type_of_an_older_client_means_no_event() -> None:
    blocks = ((_ITEM, _array_block(_ITEM, event=_NO_EVENT_1749)), (_ITEM + 1, _array_block(_ITEM + 1)))
    files = _array_files(SHAPE_1754, *blocks)

    events = [item["contents_event_type"] for item in parse_itemenchant_records(*files)]
    assert events == [NO_CONTENTS_EVENT, CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX]
    assert build_customized_item_box_index(*files) == {_CUSTOMIZED_ITEM: (_ITEM + 1,)}


def test_the_marble_dice_index_is_empty_when_its_type_means_no_event() -> None:
    files = _array_files(SHAPE_1754, (_ITEM, _array_block(_ITEM, event=CONTENTS_EVENT_MARBLE_DICE)))

    assert build_marble_dice_group_item_index(*files) == {}


def test_a_text_outside_the_string_table_does_not_fit() -> None:
    block = _array_block(_ITEM, SHAPE_1096)

    with pytest.raises(ValueError, match="string 7 is outside the 7 of the string table"):
        read_block(block, 0, len(block), SHAPE_1096, _TEXTS[:-1])


def test_the_second_skill_keys_follow_the_first_ones() -> None:
    set_handler_client(1192)
    block = bytearray(_array_block(_ITEM, SHAPE_1192))
    class_skills = block.index(struct.pack("<I", _SKILL_KEY))
    # 101 skill keys, 101 class mesh keys, 27 servant mesh keys and 27 servant values come first.
    struct.pack_into("<I", block, class_skills + 101 * 6 + 27 * 6, _SECOND_SKILL_KEY)

    (item,) = parse_itemenchant_records(*_array_files(SHAPE_1192, (_ITEM, bytes(block))))
    assert item["skill_keys"] == [_SKILL_KEY, _SECOND_SKILL_KEY]
