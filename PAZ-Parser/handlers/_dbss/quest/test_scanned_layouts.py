"""Scanned layouts read back from small built files: the same quests in several Quest Heads, Record Ends and entry sizes."""

from __future__ import annotations

import struct

import pytest

from _common.quest.reward_entry import FAMILY_STAT_OFFSET, REWARD_ITEM

from .parser import build_quest_index, build_quest_icon_index, parse_quest_record
from .scanned import ScannedQuestIndex, build_scanned_index
from .shapes import (
    LAYOUT_2_SHAPE,
    LAYOUT_5_SHAPE,
    LAYOUT_8_SHAPE,
    LAYOUT_9_SHAPE,
    LAYOUT_11_SHAPE,
    LAYOUT_12_SHAPE,
    LAYOUT_13_SHAPE,
    ScanShape,
)


_NO_LIFE_SKILL = 15
_NO_FAMILY_STAT = 16
# Every entry opens unknown_36 with u32 16.
_UNKNOWN_36 = 0x36
_UNKNOWN_36_VALUE = 16
# Packed IDs: (quest_id << 16) | quest_chain_id.
_FIRST_ID = (4 << 16) | 343
_SECOND_ID = (1 << 16) | 1003
_QUEST_TYPE = 2
_BLOCK_KIND = 4
_ICON = "Icon/Quest/343_2.dds"
_OBJECTIVE_GAP = bytes(24)
_Q_BYTES = bytes((0, 0, 1, 0))
_LIMIT = 300
_EXPECTED_PRICE = 3000
_LIST_04 = 24
_EMPTY_STR8 = bytes(8)
# The two u8 that end every Record End: is_escort_quest, is_hide_quest_count.
_ESCORT_AND_HIDE = bytes((0, 1))

_SHAPES = {
    "layout13": LAYOUT_13_SHAPE,
    "layout12": LAYOUT_12_SHAPE,
    "layout11": LAYOUT_11_SHAPE,
    "layout9": LAYOUT_9_SHAPE,
    "layout8": LAYOUT_8_SHAPE,
    "layout5": LAYOUT_5_SHAPE,
    "layout2": LAYOUT_2_SHAPE,
}


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


def _str8(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("ascii")


def _item(item_key: int, item_count: int, size: int) -> bytes:
    """One item entry of `size` bytes."""
    head = struct.pack("<IqiiBiIqHi", REWARD_ITEM, 0, 0, 0, _NO_LIFE_SKILL, 0, item_key, item_count, 0, 0)
    entry = bytearray(head + bytes(size - len(head)))
    struct.pack_into("<I", entry, _UNKNOWN_36, _UNKNOWN_36_VALUE)
    struct.pack_into("<I", entry, FAMILY_STAT_OFFSET, _NO_FAMILY_STAT)
    return bytes(entry)


def _rewards(size: int, *items: tuple[int, int]) -> bytes:
    return struct.pack("<I", len(items)) + b"".join(_item(key, count, size) for key, count in items)


def _quest_head(packed_quest_id: int, shape: ScanShape) -> bytes:
    """quest_category to base_reward_count, as the shape places the fields."""
    before_id = struct.pack("<I", _QUEST_TYPE) + bytes(shape.before_quest_id - 4)
    after_id = _Q_BYTES[:shape.q_bytes] + (struct.pack("<I", 0) if shape.counted_list else struct.pack("<H", 0))
    list_tail = struct.pack("<I", 0)
    if shape.block_kind_in_end is None:
        list_tail += struct.pack("<IB", _LIST_04, _BLOCK_KIND)
    moved = shape.after_list - len(list_tail)
    if moved:
        list_tail += struct.pack("<BBQ", 1, 1, _LIMIT)
    return before_id + struct.pack("<I", packed_quest_id) + after_id + list_tail


def _record_end(packed_quest_id: int, shape: ScanShape) -> bytes:
    """The second icon path (empty) to the end of the trailer."""
    before_echo = _EMPTY_STR8
    if shape.post_icon_sizes[0] >= 16:
        before_echo += struct.pack("<Q", _LIMIT)
    if shape.post_icon_sizes[0] >= 24:
        before_echo = _EMPTY_STR8 + struct.pack("<QQ", _EXPECTED_PRICE, _LIMIT)
    trailer = bytearray(shape.trailer_size)
    trailer[-2:] = _ESCORT_AND_HIDE
    if shape.block_kind_in_end is not None:
        trailer[shape.block_kind_in_end] = _BLOCK_KIND
    return before_echo + struct.pack("<I", packed_quest_id) + bytes(trailer)


def _record(packed_quest_id: int, shape: ScanShape) -> bytes:
    """One record in the order of quest_dbss.md "Layout 13", with `shape`'s Quest Head and Record End."""
    size = shape.entry.size
    return b"".join((
        struct.pack("<III", 102689, 102690, 0),
        _str16("clearquest(343,4);"),
        _str16("collectKnowledge(5706);"),
        _OBJECTIVE_GAP,
        _str16("미스틱의 자질 습득하기;"),
        _quest_head(packed_quest_id, shape),
        _rewards(size, (55, 1), (56, 2)),
        _rewards(size, (184, 3)),
        struct.pack("<Iq", 0, 0),
        _str8(_ICON),
        _record_end(packed_quest_id, shape),
    ))


def _quest_file(shape: ScanShape) -> bytes:
    records = [_record(_FIRST_ID, shape), _record(_SECOND_ID, shape)]
    return struct.pack("<I", len(records)) + b"".join(records)


def _allquestlist(ids: list[int]) -> bytes:
    return b"PABR" + struct.pack(f"<I{len(ids)}I", len(ids), *ids) + bytes(12)


@pytest.mark.parametrize("shape", list(_SHAPES.values()), ids=list(_SHAPES))
def test_scanned_layout_reads_its_own_file(shape: ScanShape) -> None:
    data = _quest_file(shape)

    index = build_quest_index(data, [_FIRST_ID, _SECOND_ID])
    first = parse_quest_record(data, index, 0)
    second = parse_quest_record(data, index, 1)

    assert isinstance(index, ScannedQuestIndex) and index.shape == shape
    assert (first["quest_chain_id"], first["quest_id"]) == (343, 4)
    assert first["action_script"] == "collectKnowledge(5706);"
    assert first["objective_text_kr"] == "미스틱의 자질 습득하기;"
    assert (first["quest_category"], first["block_kind"]) == (_QUEST_TYPE, _BLOCK_KIND)
    assert [(r["item_key"], r["item_count"]) for r in first["base_rewards"]] == [(55, 1), (56, 2)]
    assert [r["item_key"] for r in first["select_rewards"]] == [184]
    assert first["icon_path"] == _ICON
    assert first["offset"] + first["size"] == second["offset"]
    assert second["offset"] + second["size"] == len(data)


def test_every_scanned_layout_gives_the_same_icon_index() -> None:
    order = _allquestlist([_FIRST_ID, _SECOND_ID])

    icons = [build_quest_icon_index(_quest_file(shape), order) for shape in _SHAPES.values()]

    assert all(icon_index == icons[0] for icon_index in icons)
    assert list(icons[0]) == [_FIRST_ID, _SECOND_ID]


@pytest.mark.parametrize(
    ("file_shape", "walk_shape", "message"),
    [
        (LAYOUT_13_SHAPE, LAYOUT_12_SHAPE, "has no ID echo"),
        (LAYOUT_12_SHAPE, LAYOUT_13_SHAPE, "has no ID echo"),
        # Same walk, other Quest Head: the counted list is 2 bytes longer.
        (LAYOUT_12_SHAPE, LAYOUT_11_SHAPE, "reward lists of another size"),
        # Same walk, other entry size.
        (LAYOUT_8_SHAPE, LAYOUT_9_SHAPE, "reward lists of another size"),
    ],
    ids=["13-by-12", "12-by-13", "12-by-11", "8-by-9"],
)
def test_a_scanned_layout_does_not_read_another(file_shape: ScanShape, walk_shape: ScanShape, message: str) -> None:
    data = _quest_file(file_shape)

    with pytest.raises(ValueError, match=message):
        build_scanned_index(data, [_FIRST_ID, _SECOND_ID], walk_shape)
