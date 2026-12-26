"""The documented block layouts read back from a small built file and its offset file."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from .class_array_block import read_block
from .class_array_shapes import SHAPE_1096, SHAPE_1118, SHAPE_1192, SHAPE_1754, ArrayShape
from .class_list_block import SHAPE_3381, SHAPE_3387, SHAPE_3561, BlockShape
from .contents_event import CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX, CONTENTS_EVENT_MARBLE_DICE, NO_CONTENTS_EVENT
from .layouts import LAYOUTS
from .parser import (
    build_character_item_index,
    build_customized_item_box_index,
    build_enchant_key_item_index,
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
}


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


def _array_header(key: int, shape: ArrayShape) -> bytes:
    """Everything before the first counted list."""
    front = _packed(
        0x63,
        (0x00, "I", (key,)),
        (0x0E, "B", (32,)),  # no slot
        (0x53, "i", (_SALE_FIELDS["weight"],)),
        (0x58, "BI", (1, _EXPIRATION_MINUTES)),  # do_apply_directly, expiration_minutes
        (0x60, "B", (1,)),  # for_trade
    )
    if not shape.has_awaken_equip_type:
        front = front[:0x51] + front[0x52:]
    if shape.servant_flags:
        # Warrior and Valkyrie, and servant kind 1.
        masks = _packed(32 + shape.servant_flags, *((bit, "B", (1,)) for bit in (*_SKILL_CLASSES, 33)))
    else:
        masks = struct.pack("<QI", _SKILL_CLASS_MASK, 1 << 1)
    limits = _packed(
        0x7A,
        (0x00, "II", (0, 0x7FFF_FFFF)),  # required_level, max_level
        (0x0D, "B", (1,)),  # is_removable
        (0x0F, "qq", (_SALE_FIELDS["buy_price"], _SALE_FIELDS["sell_price"])),
    )
    return front + masks + bytes(shape.mask_padding) + limits


def _array_event_part(shape: ArrayShape, event: int) -> bytes:
    part = _packed(
        0x47,
        (0x0A, "Hii", (event, _CUSTOMIZED_ITEM, 0)),
        (0x2D, "B", (1,)),  # is_cash
        (0x32, "B", (_SALE_FIELDS["guild_stock_level"],)),
        (0x38, "H", (_CHARACTER,)),
    )
    if not shape.has_unknown_a5:
        part = part[:0x2E] + part[0x2F:]
    return part if shape.has_event_param3 else part[:0x14] + part[0x18:]


def _array_class_part(shape: ArrayShape, *, has_class_skills: bool) -> bytes:
    enchant = b"\x01" + bytes(0x15B) + struct.pack("<3I", 2, 7, 8) + bytes(0x1D) if shape.has_inline_enchant else b""
    if not has_class_skills:
        return enchant + b"\x00"
    # The mesh keys per class type follow the skill keys, and those per servant kind follow them.
    class_mesh_keys = 4 * shape.class_count
    keys = _packed(
        shape.class_skills_size,
        *((4 * bit, "I", (_SKILL_KEY,)) for bit in _SKILL_CLASSES),
        *((class_mesh_keys + 2 * bit, "H", (_CLASS_MESH_KEY,)) for bit in _SKILL_CLASSES),
        (class_mesh_keys + 2 * shape.class_count, "H", (_SERVANT_MESH_KEY,)),
    )
    return enchant + b"\x01" + keys


def _array_block(
    key: int,
    shape: ArrayShape = SHAPE_1754,
    *,
    has_class_skills: bool = True,
    event: int = CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX,
) -> bytes:
    """A block of a client up to 1784 with an entry in most of its lists, so the walk has to skip them."""
    market = _packed(0x46, (0x22, "B", (1,)), (0x31, "H", (32_767,)))  # personal_trade, no durability
    texts = (
        b"".join(_str8(text) if at in (2, 5) else _str16(text) for at, text in enumerate(_TEXTS))
        if shape.has_inline_texts
        else struct.pack(f"<{len(_TEXTS)}I", *range(len(_TEXTS)))
    )
    tail = bytearray(shape.tail_size)
    if shape.family_inventory_at is not None:
        tail[shape.family_inventory_at] = 2  # Family Inventory allowed
    return b"".join((
        _array_header(key, shape), struct.pack("<Q", 1), bytes(16),
        _array_event_part(shape, event), struct.pack("<Q", 0),
        bytes(8), struct.pack("<QII", 2, 1, 2),
        market, _array_class_part(shape, has_class_skills=has_class_skills),
        bytes(4 if shape.has_special_event_gap else 2),  # special_event_type and the gap
        struct.pack("<II", 1, 0x6016CFF7), bytes(2),
        struct.pack("<II", 1, 5131) if shape.has_fifth_list else struct.pack("<I", 5131),
        struct.pack("<QH", 1, 0),
        _packed(0x1B, (0x09, "I", (_ENCHANT_KEY,))),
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
    return b"".join((
        struct.pack("<III", _SKILL_KEY, 0, 1), shape.mesh_entry.pack(0, _CLASS_MESH_KEY),
        struct.pack("<I", 1), shape.mesh_entry.pack(4, _SERVANT_MESH_KEY),
    ))


def _shaped_block(
    key: int, shape: BlockShape, equip_slot: int, character: int, *, has_class_skills: bool = True,
) -> bytes:
    """A newer block with no `unknown_5d` bytes, up to its crystal group."""
    header = bytearray(0xCC)
    header[0xCB] = has_class_skills
    struct.pack_into("<I", header, 0x00, key)
    header[0x0E] = equip_slot
    struct.pack_into("<i", header, 0x3F, _SALE_FIELDS["weight"])
    header[0x4B] = 1  # for_trade
    struct.pack_into("<qq", header, 0x6E, _SALE_FIELDS["buy_price"], _SALE_FIELDS["sell_price"])
    struct.pack_into("<H", header, 0x86, NO_CONTENTS_EVENT)
    header[0xA4] = 1  # is_cash
    header[0xA7] = _SALE_FIELDS["guild_stock_level"]
    header[0xC4] = 1  # personal_trade
    # The slot list follows +0x10 in the header and +0x2B in the tail.
    after_character = 0xAA + 2
    header[0xAA:after_character] = shape.character_id.pack(character)
    header[0x10:0x10 + 46] = bytes([shape.slot_count]) * shape.slot_count
    message_tail = bytearray(91)
    message_tail[0x11] = 1  # is_removable
    message_tail[0x2B:0x2B + 46] = b"\x78" * shape.slot_count
    return b"".join((
        header, _class_skills(shape) if has_class_skills else b"",
        struct.pack("<II", 0, 0),  # special_event_type, two more bytes and an empty u32 list
        struct.pack("<I", _ENCHANT_KEY), _str16(_NAME), _str8(_ICON),
        bytes(0x12), _str16(""), _str16(""), _str16(""), message_tail,
        struct.pack("<IH", key, 0xFFFF),
    ))


def _block_3387(key: int) -> bytes:
    return _shaped_block(key, SHAPE_3387, equip_slot=46, character=_CHARACTER)


def _block_3561(key: int) -> bytes:
    return _shaped_block(key, SHAPE_3561, equip_slot=47, character=_WIDE_CHARACTER)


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
    for build in (_block_3387, _block_3561):
        (item,) = parse_itemenchant_records(*_files([(_ITEM, build(_ITEM))]))

        assert list(item_1784) == list(item)
        assert (item["equip_slot"], item["contents_event_type"]) == (NO_SLOT, NO_CONTENTS_EVENT)
        assert (item["enchant_key"], item["name_kr"]) == (_ENCHANT_KEY, _NAME)
        # Stored 0: applies on use, never expires.
        assert (item["do_apply_directly"], item["expiration_minutes"]) == (False, None)


def test_client_3561_items_hold_a_character_id_above_16_bits() -> None:
    index = build_character_item_index(*_files([(_ITEM, _block_3561(_ITEM))]))

    assert index == {_WIDE_CHARACTER: _ITEM}


def test_the_layouts_read_the_price_weight_and_trade_fields() -> None:
    (item_1784,) = parse_itemenchant_records(*_array_files_1784())
    (item_3387,) = parse_itemenchant_records(*_files([(_ITEM, _block_3387(_ITEM))]))
    (item_3561,) = parse_itemenchant_records(*_files([(_ITEM, _block_3561(_ITEM))]))

    for item in (item_1784, item_3387, item_3561):
        assert {field: item[field] for field in _SALE_FIELDS} == _SALE_FIELDS


def test_client_1784_files_feed_the_lookup_indexes() -> None:
    data, offsets = _array_files_1784()

    assert build_item_icon_index(data, offsets)[_ITEM].endswith("00010011.dds")
    assert build_enchant_key_item_index(data, offsets) == {_ENCHANT_KEY: (_ITEM,)}
    assert build_character_item_index(data, offsets) == {_CHARACTER: _ITEM}
    assert build_customized_item_box_index(data, offsets) == {_CUSTOMIZED_ITEM: (_ITEM,)}
    assert build_mesh_key_item_index(data, offsets) == {_CLASS_MESH_KEY: (_ITEM,)}


@pytest.mark.parametrize("shape", [SHAPE_3381, SHAPE_3387, SHAPE_3561], ids=["3381", "3387", "3561"])
def test_the_class_skill_block_holds_the_skill_and_mesh_keys(shape: BlockShape) -> None:
    files = _files([(_ITEM, _shaped_block(_ITEM, shape, shape.slot_count, _CHARACTER))])

    (item,) = parse_itemenchant_records(*files)
    assert item["skill_keys"] == [_SKILL_KEY]
    assert build_mesh_key_item_index(*files) == {_CLASS_MESH_KEY: (_ITEM,)}


@pytest.mark.parametrize("block", [
    pytest.param(_array_block(_ITEM, has_class_skills=False), id="1784"),
    pytest.param(_shaped_block(_ITEM, SHAPE_3387, 46, _CHARACTER, has_class_skills=False), id="3387"),
    pytest.param(_shaped_block(_ITEM, SHAPE_3561, 47, _CHARACTER, has_class_skills=False), id="3561"),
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

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 32: .*; Layout 31: .*; Layout 29: .*before the block end"):
        parse_itemenchant_records(data, offsets)


def test_the_layout_covering_the_client_is_tried_first() -> None:
    set_handler_client(1784)
    data, offsets = _files([(_ITEM, bytes(64))])

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 29: .*; Layout 32: .*; Layout 31: "):
        parse_itemenchant_records(data, offsets)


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
