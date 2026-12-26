"""The documented block layouts read back from a small built file and its offset file."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from .contents_event import CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX, NO_CONTENTS_EVENT
from .layout_2 import SHAPE_2, SHAPE_3, BlockShape
from .parser import (
    build_character_item_index,
    build_customized_item_box_index,
    build_enchant_key_item_index,
    build_item_icon_index,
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
_CLASS_MESH_KEY = 336_000
_SERVANT_MESH_KEY = 1_011
_CHARACTER = 2053
# Above 16 bits, which only Layout 3 can hold.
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


def _layout_1_block(key: int, *, has_class_skills: bool = True) -> bytes:
    """A Layout 1 block with an entry in most of its lists, so the walk has to skip them."""
    header = bytearray(0xEE)
    struct.pack_into("<I", header, 0x00, key)
    header[0x0E] = 32  # no slot
    struct.pack_into("<BI", header, 0x58, 1, _EXPIRATION_MINUTES)  # do_apply_directly, expiration_minutes
    struct.pack_into("<II", header, 0x74, 0, 0x7FFF_FFFF)  # required_level, max_level
    struct.pack_into("<i", header, 0x53, _SALE_FIELDS["weight"])
    header[0x60] = 1  # for_trade
    header[0x81] = 1  # is_removable
    struct.pack_into("<qq", header, 0x83, _SALE_FIELDS["buy_price"], _SALE_FIELDS["sell_price"])
    event = bytearray(0x47)
    event[0x2D] = 1  # is_cash
    event[0x32] = _SALE_FIELDS["guild_stock_level"]
    struct.pack_into("<HiI", event, 0x0A, CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX, _CUSTOMIZED_ITEM, 0)
    struct.pack_into("<H", event, 0x38, _CHARACTER)
    market = bytearray(0x47)
    market[0x22] = 1  # personal_trade
    struct.pack_into("<H", market, 0x31, 32_767)  # no durability
    market[0x46] = has_class_skills
    class_skills = bytearray(0x29C if has_class_skills else 0)
    if has_class_skills:
        # The same skill key at two class types (Warrior and Valkyrie).
        struct.pack_into("<I", class_skills, 0, _SKILL_KEY)
        struct.pack_into("<I", class_skills, 24 * 4, _SKILL_KEY)
    key_part = bytearray(0x1B)
    struct.pack_into("<I", key_part, 0x09, _ENCHANT_KEY)
    tail = bytearray(25)
    tail[0x10] = 2  # Family Inventory allowed
    return b"".join((
        header, struct.pack("<Q", 1), bytes(16),
        event, struct.pack("<Q", 0),
        bytes(8), struct.pack("<QII", 2, 1, 2),
        market, class_skills, bytes(2),  # special_event_type
        struct.pack("<II", 1, 0x6016CFF7),
        struct.pack("<HI", 0, 0),
        struct.pack("<QH", 1, 0),
        key_part,
        _str16(_NAME), _str16(""), _str8(_ICON), _str16("설명"), _str16(""),
        _str8(_SECOND_STRING), _str16(""), _str16(""),
        b"\x01", struct.pack("<II", 1, 0), tail, struct.pack("<IH", 1, 0), b"\x00",
    ))


def _class_skills() -> bytes:
    """The Class Skill Block of Layouts 2 and 3: one skill key, one class entry and one servant entry."""
    return struct.pack("<IIIBIIBI", _SKILL_KEY, 0, 1, 0, _CLASS_MESH_KEY, 1, 4, _SERVANT_MESH_KEY)


def _shaped_block(
    key: int, shape: BlockShape, equip_slot: int, character: int, *, has_class_skills: bool = True,
) -> bytes:
    """A Layout 2 or 3 block with no `unknown_5d` bytes, up to its crystal group."""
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
        header, _class_skills() if has_class_skills else b"",
        struct.pack("<II", 0, 0),  # special_event_type, two more bytes and an empty u32 list
        struct.pack("<I", _ENCHANT_KEY), _str16(_NAME), _str8(_ICON),
        bytes(0x12), _str16(""), _str16(""), _str16(""), message_tail,
        struct.pack("<IH", key, 0xFFFF),
    ))


def _layout_2_block(key: int) -> bytes:
    return _shaped_block(key, SHAPE_2, equip_slot=46, character=_CHARACTER)


def _layout_3_block(key: int) -> bytes:
    return _shaped_block(key, SHAPE_3, equip_slot=47, character=_WIDE_CHARACTER)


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


def _layout_1_files() -> tuple[bytes, bytes]:
    return _files([(_ITEM, _layout_1_block(_ITEM)), (_LEVEL_1_KEY, _layout_1_block(_LEVEL_1_KEY))])


def test_layout_1_items_read_with_the_meanings_of_layout_2() -> None:
    (item,) = parse_itemenchant_records(*_layout_1_files())

    assert (item["item_id"], item["max_enchant_level"], item["enchant_key"]) == (_ITEM, 1, _ENCHANT_KEY)
    assert (item["name_kr"], item["second_string"]) == (_NAME, _SECOND_STRING)
    assert item["icon_path"].endswith("00010011.dds")
    assert (item["equip_slot"], item["contents_event_type"]) == (NO_SLOT, CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX)
    assert item["skill_keys"] == [_SKILL_KEY]
    assert (item["max_level"], item["max_durability"], item["crystal_group"]) == (None, None, None)
    assert item["marketable"] and item["family_inventory"]
    assert (item["do_apply_directly"], item["expiration_minutes"]) == (True, _EXPIRATION_MINUTES)


def test_the_layouts_give_the_same_fields_in_the_same_order() -> None:
    (layout_1,) = parse_itemenchant_records(*_layout_1_files())
    for build in (_layout_2_block, _layout_3_block):
        (item,) = parse_itemenchant_records(*_files([(_ITEM, build(_ITEM))]))

        assert list(layout_1) == list(item)
        assert (item["equip_slot"], item["contents_event_type"]) == (NO_SLOT, NO_CONTENTS_EVENT)
        assert (item["enchant_key"], item["name_kr"]) == (_ENCHANT_KEY, _NAME)
        # Stored 0: applies on use, never expires.
        assert (item["do_apply_directly"], item["expiration_minutes"]) == (False, None)


def test_layout_3_items_hold_a_character_id_above_16_bits() -> None:
    index = build_character_item_index(*_files([(_ITEM, _layout_3_block(_ITEM))]))

    assert index == {_WIDE_CHARACTER: _ITEM}


def test_the_layouts_read_the_price_weight_and_trade_fields() -> None:
    (layout_1,) = parse_itemenchant_records(*_layout_1_files())
    (layout_2,) = parse_itemenchant_records(*_files([(_ITEM, _layout_2_block(_ITEM))]))
    (layout_3,) = parse_itemenchant_records(*_files([(_ITEM, _layout_3_block(_ITEM))]))

    for item in (layout_1, layout_2, layout_3):
        assert {field: item[field] for field in _SALE_FIELDS} == _SALE_FIELDS


def test_layout_1_files_feed_the_lookup_indexes() -> None:
    data, offsets = _layout_1_files()

    assert build_item_icon_index(data, offsets)[_ITEM].endswith("00010011.dds")
    assert build_enchant_key_item_index(data, offsets) == {_ENCHANT_KEY: (_ITEM,)}
    assert build_character_item_index(data, offsets) == {_CHARACTER: _ITEM}
    assert build_customized_item_box_index(data, offsets) == {_CUSTOMIZED_ITEM: (_ITEM,)}
    # Layout 1 has no class entries.
    assert build_mesh_key_item_index(data, offsets) == {}


@pytest.mark.parametrize("shape", [SHAPE_2, SHAPE_3], ids=["layout_2", "layout_3"])
def test_the_class_skill_block_holds_the_skill_and_mesh_keys(shape: BlockShape) -> None:
    files = _files([(_ITEM, _shaped_block(_ITEM, shape, shape.slot_count, _CHARACTER))])

    (item,) = parse_itemenchant_records(*files)
    assert item["skill_keys"] == [_SKILL_KEY]
    assert build_mesh_key_item_index(*files) == {_CLASS_MESH_KEY: (_ITEM,)}


@pytest.mark.parametrize("block", [
    pytest.param(_layout_1_block(_ITEM, has_class_skills=False), id="layout_1"),
    pytest.param(_shaped_block(_ITEM, SHAPE_2, 46, _CHARACTER, has_class_skills=False), id="layout_2"),
    pytest.param(_shaped_block(_ITEM, SHAPE_3, 47, _CHARACTER, has_class_skills=False), id="layout_3"),
])
def test_a_block_without_class_skills_reads_the_fields_after_it(block: bytes) -> None:
    """`has_class_skills` 0 leaves the block out, and every later field follows the byte directly."""
    data, offsets = _files([(_ITEM, block)])

    (item,) = parse_itemenchant_records(data, offsets)
    assert (item["enchant_key"], item["name_kr"]) == (_ENCHANT_KEY, _NAME)
    assert item["skill_keys"] == []
    assert build_mesh_key_item_index(data, offsets) == {}


def test_a_block_with_a_byte_too_many_names_where_each_layout_broke() -> None:
    data, offsets = _files([(_ITEM, _layout_1_block(_ITEM) + b"\x00")])

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 3: .*; Layout 2: .*; Layout 1: .*before the block end"):
        parse_itemenchant_records(data, offsets)


def test_the_layout_covering_the_client_is_tried_first() -> None:
    set_handler_client(1784)
    data, offsets = _files([(_ITEM, bytes(64))])

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 3: .*; Layout 2: "):
        parse_itemenchant_records(data, offsets)
