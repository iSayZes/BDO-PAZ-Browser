"""Both documented Row layouts read back from small built files: the live client ships the table as a .bss."""

from __future__ import annotations

import struct

import pytest

from _common.pabr_offset import parse_bare_u32_offset_rows
from tests.offset_rows import offset_row_problems

from .handler import YachtNpcDiceInfoDbssHandler
from .parser import parse_yachtnpcdiceinfo_dbss_records


_U32 = struct.Struct("<I")
_ISLIN = 40001
_PRESET = 26
_KEYS = {2: (1, 2, 3), 1: (4, 5)}


def _row(layout: int, key: int, list_keys: tuple[int, ...]) -> bytes:
    head = struct.pack("<IIHIQ", key, key, _ISLIN, _PRESET, len(list_keys))
    tail = struct.pack("<B", 125) if layout == 1 else struct.pack("<IBB", 1, 150, 3)
    return head + struct.pack(f"<{len(list_keys)}I", *list_keys) + tail


def _table(layout: int) -> bytes:
    return _U32.pack(len(_KEYS)) + b"".join(_row(layout, key, list_keys) for key, list_keys in _KEYS.items())


def _index(layout: int) -> bytes:
    entries, offset = b"", 4
    for key, list_keys in _KEYS.items():
        size = len(_row(layout, key, list_keys))
        entries += struct.pack("<III", key, offset + _U32.size, size - _U32.size)
        offset += size
    return _U32.pack(len(_KEYS)) + entries


@pytest.mark.parametrize("layout", (1, 2))
def test_the_shared_fields_read_in_both_layouts(layout: int) -> None:
    records = parse_yachtnpcdiceinfo_dbss_records(_table(layout))

    assert [record["npc_dice_info_key"] for record in records] == list(_KEYS)
    for record in records:
        assert record["npc_dice_info_key_dup"] == record["npc_dice_info_key"]
        assert (record["npc_key"], record["dice_preset_key"]) == (_ISLIN, _PRESET)
        assert record["deck_limit"] == (125 if layout == 1 else 150)


def test_layout_2_lists_hand_ranks() -> None:
    record = parse_yachtnpcdiceinfo_dbss_records(_table(2))[0]

    assert (record["hand_rank_keys"], record["knowledge_key"], record["roll_count_max"]) == ([1, 2, 3], 1, 3)
    assert (record["unknown_0e"], record["unknown_16"]) == (None, [])


def test_the_list_of_layout_1_is_not_read_as_hand_ranks() -> None:
    record = parse_yachtnpcdiceinfo_dbss_records(_table(1))[0]

    assert (record["unknown_0e"], record["unknown_16"]) == (3, [1, 2, 3])
    assert (record["hand_rank_keys"], record["knowledge_key"], record["roll_count_max"]) == ([], None, None)


@pytest.mark.parametrize("layout", (1, 2))
def test_the_index_points_at_every_row(layout: int) -> None:
    rows = parse_bare_u32_offset_rows(_index(layout))

    assert offset_row_problems(_table(layout), rows, _U32, lead=_U32.size) == []


@pytest.mark.parametrize("layout", (1, 2))
def test_a_truncated_file_names_every_layout(layout: int) -> None:
    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 2: .*; Layout 1: "):
        parse_yachtnpcdiceinfo_dbss_records(_table(layout)[:-1])


@pytest.mark.parametrize("layout", (1, 2))
def test_the_handler_renders_both_layouts(layout: int) -> None:
    handler = YachtNpcDiceInfoDbssHandler()
    handler.lang = "en"
    records = handler.read_records(_table(layout), {})

    assert str(_ISLIN) in handler.render_records_page(records, 0, len(records))
