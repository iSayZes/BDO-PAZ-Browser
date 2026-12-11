"""`yachtgameboardinfo.bss`: the game boards (modes) of a Yar! match between two players.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

    row: u32 game_board_key | u64 hand_rank_count | hand_rank_count x u32 hand_rank_key
         | u8 roll_count_max | u32 desc_kr_index | u32 icon_texture_index
         | u32 big_texture_index | u32 level | u8 is_use_matching

The three indexes point into the string table. That is Layout 2 (client 2855
on). Layout 1 (clients 1762 to 2849) rows end after `level`, with no
`is_use_matching`, which then reads as None. Nothing in the file names its
layout, so it is read with the first layout, in client order, whose rows end
where the string table starts. Layouts in
docs/file-formats/bss/yachtgameboardinfo_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start, read_string_table, string_at


FILE_NAME = "yachtgameboardinfo.bss"

# u32 game_board_key | u64 hand_rank_count
_ROW_HEAD = struct.Struct("<IQ")
_HAND_RANK_KEY_SIZE = 4
_TAIL_FIELDS = ("roll_count_max", "desc_kr_index", "icon_texture_index", "big_texture_index", "level", "is_use_matching")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # The fields after the hand rank keys, in file order: the first ones of `_TAIL_FIELDS`.
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2855 added is_use_matching.
LAYOUTS = (
    RowLayout(2, struct.Struct("<BIIIIB"), (ClientRange(2855),)),
    RowLayout(1, struct.Struct("<BIIII"), (ClientRange(1762, 2849),)),
)


def parse_yachtgameboardinfo_records(data: bytes) -> list[dict]:
    """Every game board in file order, its strings read from the string table,
    read with the first layout (in client order) whose rows end where the
    string table starts.

    Raises ValueError, naming where each layout broke, when none fits, and
    on a bad magic or a string that runs past the table.
    """
    end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, end, strings, layout))


def _read_rows(data: bytes, end: int, strings: list[str], layout: RowLayout) -> list[dict]:
    count = u32(data, 4)
    pos = HEADER_SIZE
    records: list[dict] = []
    for index in range(count):
        if pos + _ROW_HEAD.size > end:
            raise ValueError(f"{FILE_NAME} row {index} at 0x{pos:X} runs past the string table")
        key, hand_rank_count = _ROW_HEAD.unpack_from(data, pos)
        keys_start = pos + _ROW_HEAD.size
        tail_start = keys_start + hand_rank_count * _HAND_RANK_KEY_SIZE
        pos = tail_start + layout.tail.size
        if pos > end:
            raise ValueError(f"{FILE_NAME} row {key} lists {hand_rank_count} hand ranks past the string table")
        tail = {**dict.fromkeys(_TAIL_FIELDS), **dict(zip(_TAIL_FIELDS, layout.tail.unpack_from(data, tail_start)))}
        records.append({
            "game_board_key": key,
            "hand_rank_count": hand_rank_count,
            "hand_rank_keys": list(struct.unpack_from(f"<{hand_rank_count}I", data, keys_start)),
            **tail,
            "desc_kr": string_at(strings, tail["desc_kr_index"]),
            "icon_texture": string_at(strings, tail["icon_texture_index"]),
            "big_texture": string_at(strings, tail["big_texture_index"]),
        })
    check_rows_end(data, pos, f"{FILE_NAME} rows")
    return records
