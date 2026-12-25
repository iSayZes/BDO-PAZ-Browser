"""`sessionleveloption.bss`: the Shadow Arena rank point rate and player counts per session level.

    PABR | solo list | duo list | string table | u32 string_table_start | u32 0
    list: u32 row_count | row_count x row
    row:  u8 session_level | u32 add_rank_point_rate | u32 enter_ratio | u32 min_user_count

That is Layout 5. Older layouts have the solo list alone:

    Layout 4: the same row
    Layout 3: u32 session_level | u32 add_rank_point_rate | u32 enter_rate
    Layout 2: u32 session_level | u32 add_rank_point_rate | u32 rate_count | rate_count x u32
    Layout 1: u32 session_level | u32 add_rank_point_rate

A record is one session level with the values of both lists, as the rows of the
source sheet. Layouts in docs/file-formats/bss/sessionleveloption_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_u32s
from _common.pabr_strings import U32_SIZE, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "sessionleveloption.bss"
LEVEL_FIELD = "session_level"

_COUNT = struct.Struct("<I")
_DUO_SUFFIX = "_duo"


@dataclass(frozen=True)
class SessionLayout:
    """One documented row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    # The row's fields after its session level.
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    has_duo: bool = False
    # A u32-counted list of u32 rates closes the row.
    has_rate_list: bool = False


_PLAYER_ROW = struct.Struct("<BIII")
_PLAYER_FIELDS = ("add_rank_point_rate", "enter_ratio", "min_user_count")

# Newest first.
LAYOUTS = (
    SessionLayout(5, _PLAYER_ROW, _PLAYER_FIELDS, (ClientRange(1348, 2919),), has_duo=True),
    SessionLayout(4, _PLAYER_ROW, _PLAYER_FIELDS, (ClientRange(1333, 1346),)),
    SessionLayout(3, struct.Struct("<III"), ("add_rank_point_rate", "enter_rate"), (ClientRange(1318, 1329),)),
    SessionLayout(2, struct.Struct("<II"), ("add_rank_point_rate",), (ClientRange(1311, 1316),), has_rate_list=True),
    SessionLayout(1, struct.Struct("<II"), ("add_rank_point_rate",), (ClientRange(1304, 1309),)),
)


def _read_row(reader: RecordReader, layout: SessionLayout, suffix: str) -> dict:
    level, *values = reader.unpack(layout.row)
    row = {LEVEL_FIELD: level, **{f"{field}{suffix}": value for field, value in zip(layout.fields, values, strict=True)}}
    return {**row, "unknown_rates": read_counted_u32s(reader, "unknown_rates")} if layout.has_rate_list else row


def _read_list(reader: RecordReader, layout: SessionLayout, suffix: str = "") -> list[dict]:
    (row_count,) = reader.unpack(_COUNT)
    return [_read_row(reader, layout, suffix) for _ in range(row_count)]


def _read_records(data: bytes, end: int, layout: SessionLayout) -> list[dict]:
    reader = RecordReader(data, U32_SIZE, end, FILE_NAME)
    solo = _read_list(reader, layout)
    duo = _read_list(reader, layout, _DUO_SUFFIX) if layout.has_duo else []
    if not reader.at_end():
        raise ValueError(f"rows end at 0x{reader.pos:X}, but the string table starts at 0x{end:X}")
    if duo and [row[LEVEL_FIELD] for row in duo] != [row[LEVEL_FIELD] for row in solo]:
        raise ValueError("the duo list holds other session levels than the solo list")
    return [{**row, **pair} for row, pair in zip(solo, duo, strict=True)] if duo else solo


def parse_sessionleveloption_records(data: bytes) -> list[dict]:
    """One record per session level, read with the first layout (in client order) that fits.

    A field an older layout lacks is missing from its records. Raises
    ValueError on a bad magic or trailer, or when no layout fits.
    """
    end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_records(data, end, layout))
