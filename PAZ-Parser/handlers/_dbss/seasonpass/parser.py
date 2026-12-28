"""`seasonpass.dbss`: the rows of the Black Spirit Pass (season pass) window.

    u32 count | count x row | u16 unknown_rows_00
    | u32 season_range_count | season_range_count x season range
    row: u32 pass_no | u32 base_reward_quest | u32 premium_reward_quest
         | u8 season_type | str16 changed_title_kr | str16 changed_desc_kr
         | u32 condition_quest | u32 unknown_changed_desc_kr_04
    season range: u16 unknown_00 | u16 first_quest_chain | u16 last_quest_chain

The quests are packed quest IDs (low u16 chain, high u16 quest). That is
Layout 3 (client 2319 on). Layout 2 ends the file after the rows, and Layout 1
also ends each row after `season_type`. Several clients from 1329 to 1614 ship
a file with no rows, which fits both. Layouts in
docs/file-formats/dbss/seasonpass_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import NamedTuple

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.pabr_offset import PabrOffsetRow, parse_bare_u32_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "seasonpass.dbss"
OFFSET_FILE = "seasonpassoffset.dbss"
KEY_FIELD = "pass_no"

_COUNT = struct.Struct("<I")
_HEAD = struct.Struct("<IIIB")
_TAIL = struct.Struct("<II")
_RANGE_HEAD = struct.Struct("<H")
_RANGE = struct.Struct("<HHH")
_RANGE_FIELDS = ("unknown_00", "first_quest_chain", "last_quest_chain")


@dataclass(frozen=True)
class FileLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # The changed texts, condition_quest and unknown_changed_desc_kr_04 of a row.
    has_changed_texts: bool = True
    has_season_ranges: bool = False


# Newest first.
LAYOUTS = (
    FileLayout(3, (ClientRange(2319),), has_season_ranges=True),
    FileLayout(
        2,
        (
            ClientRange(1329, 1358),
            ClientRange(1396, 1396),
            ClientRange(1459, 1466),
            ClientRange(1554, 1614),
            ClientRange(1628, 2313),
        ),
    ),
    FileLayout(
        1,
        (ClientRange(1360, 1391), ClientRange(1401, 1453), ClientRange(1474, 1547), ClientRange(1622, 1622)),
        has_changed_texts=False,
    ),
)


class SeasonPassFile(NamedTuple):
    rows: list[dict]
    # None for a layout that ends the file after the rows.
    unknown_rows_00: int | None
    season_ranges: list[dict]


def _read_row(reader: RecordReader, layout: FileLayout) -> dict:
    pass_no, base_quest, premium_quest, season_type = reader.unpack(_HEAD)
    changed_title_kr = reader.text(wide=True) if layout.has_changed_texts else None
    changed_desc_kr = reader.text(wide=True) if layout.has_changed_texts else None
    condition_quest, unknown_04 = reader.unpack(_TAIL) if layout.has_changed_texts else (None, None)
    return {
        KEY_FIELD: pass_no,
        "base_reward_quest": base_quest,
        "premium_reward_quest": premium_quest,
        "season_type": season_type,
        "changed_title_kr": changed_title_kr,
        "changed_desc_kr": changed_desc_kr,
        "condition_quest": condition_quest,
        "unknown_changed_desc_kr_04": unknown_04,
    }


def _read_ranges(reader: RecordReader) -> tuple[int, list[dict]]:
    (unknown_rows_00,) = reader.unpack(_RANGE_HEAD)
    return unknown_rows_00, read_counted_structs(reader, _RANGE, _RANGE_FIELDS, f"{FILE_NAME} season range")


def parse_seasonpass_file(data: bytes) -> SeasonPassFile:
    """The rows in file order and the season ranges after them.

    A row field its layout does not have is None. Raises ValueError when under
    every layout a row runs past the file or bytes are left over.
    """
    if len(data) < _COUNT.size:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_file(data, layout))


def _read_file(data: bytes, layout: FileLayout) -> SeasonPassFile:
    reader = RecordReader(data, _COUNT.size, len(data), FILE_NAME)
    rows = [_read_row(reader, layout) for _ in range(u32(data, 0))]
    unknown_rows_00, ranges = _read_ranges(reader) if layout.has_season_ranges else (None, [])
    if not reader.at_end():
        last_part = "season ranges" if layout.has_season_ranges else "rows"
        raise ValueError(f"{FILE_NAME} {last_part} end at 0x{reader.pos:X}, the file at 0x{len(data):X}")
    return SeasonPassFile(rows, unknown_rows_00, ranges)


def parse_seasonpassoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_u32_offset_rows(data)
