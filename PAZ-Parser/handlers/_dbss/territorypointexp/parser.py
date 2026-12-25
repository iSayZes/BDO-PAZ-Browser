"""`explorepointexperience.dbss` and `supportpointexperience.dbss`: the EXP a territory's points need, level by level.

    u32 record_count | record_count x Record
    Record: u16 territory_key | u16 territory_key_dup | str16 territory_name
            | level_count x Level | u32 unknown_end
    Level: u16 points | bytes[6] padding (explore only) | i64 exp

Both tables went through the same six layouts and differ in the Level alone:
20 contribution point levels, or 10 support point levels. Client 2583 replaced
the explore table with `explorepointexperiencenew.bss`.

    Layout 6 (clients 1346 to 2575)  the Record above
    Layout 5 (1276 to 1341)          no territory_key_dup
    Layout 4 (1250 to 1267)          no unknown_end either
    Layout 3 (805 to 1246)           a PABR `.bss`: the name is a u32 index into the
                                     string table, territory_key_dup but no last u32
    Layout 2 (up to 794)             a `.bss` with no magic and the name inline
    Layout 1                         Layout 2 with another Level: no padding in the
                                     explore table (435 to 472), a u32 item_key at
                                     the end in the support table (435 to 736)

The `*offset.dbss` files (u32 count, then u16 key, offset and size per row)
point at the last copy of the key. Full layouts in
docs/file-formats/dbss/explorepointexperience_dbss.md and
supportpointexperience_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.pabr_strings import checked_string_table_start, read_pabr_records, read_string_table, string_at
from _common.record_reader import RecordReader


KEY_FIELD = "territory_key"
TAIL_FIELD = "unknown_end"
EXP_FIELD = "exp"
ITEM_FIELD = "item_key"

_KEY = struct.Struct("<H")
_NAME_REF = struct.Struct("<I")
_TAIL = struct.Struct("<I")

_POINT_EXP = struct.Struct("<Hq")
_PADDED_POINT_EXP = struct.Struct("<H6xq")
_POINT_EXP_ITEM = struct.Struct("<HqI")


@dataclass(frozen=True)
class PointExpLayout:
    """One documented Record shape. `number` is its Layout N in the doc."""

    number: int
    # u16 points | i64 exp, then the u32 item_key when the struct has one.
    level: struct.Struct
    is_pabr: bool
    has_key_dup: bool
    has_tail: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


@dataclass(frozen=True)
class PointExpTable:
    """One of the two tables: its files, the name of its points field, its Level count and its layouts."""

    file_name: str
    old_file_name: str
    offset_file: str
    points_field: str
    level_count: int
    layouts: tuple[PointExpLayout, ...]


def _dbss_layouts(level: struct.Struct) -> tuple[PointExpLayout, ...]:
    """Layouts 6 to 3, whose clients are the same for both tables."""
    return (
        PointExpLayout(6, level, False, has_key_dup=True, has_tail=True, clients=(ClientRange(1346, 2575),)),
        PointExpLayout(5, level, False, has_key_dup=False, has_tail=True, clients=(ClientRange(1276, 1341),)),
        PointExpLayout(4, level, False, has_key_dup=False, has_tail=False, clients=(ClientRange(1250, 1267),)),
        PointExpLayout(3, level, True, has_key_dup=True, has_tail=False, clients=(ClientRange(805, 1246),)),
    )


def _bare_bss_layout(number: int, level: struct.Struct, first: int, last: int) -> PointExpLayout:
    return PointExpLayout(number, level, False, has_key_dup=True, has_tail=False, clients=(ClientRange(first, last),))


# Layouts newest first.
EXPLORE_POINT = PointExpTable(
    "explorepointexperience.dbss",
    "explorepointexperience.bss",
    "explorepointexperienceoffset.dbss",
    "contribution_points",
    level_count=20,
    layouts=(
        *_dbss_layouts(_PADDED_POINT_EXP),
        _bare_bss_layout(2, _PADDED_POINT_EXP, 478, 794),
        _bare_bss_layout(1, _POINT_EXP, 435, 472),
    ),
)
SUPPORT_POINT = PointExpTable(
    "supportpointexperience.dbss",
    "supportpointexperience.bss",
    "supportpointexperienceoffset.dbss",
    "support_points",
    level_count=10,
    layouts=(
        *_dbss_layouts(_POINT_EXP),
        _bare_bss_layout(2, _POINT_EXP, 741, 794),
        _bare_bss_layout(1, _POINT_EXP_ITEM, 435, 736),
    ),
)


def _read_level(reader: RecordReader, table: PointExpTable, layout: PointExpLayout) -> dict:
    points, exp, *item_keys = reader.unpack(layout.level)
    return {
        table.points_field: points,
        EXP_FIELD: exp,
        ITEM_FIELD: item_keys[0] if item_keys else None,
    }


def _read_record(reader: RecordReader, table: PointExpTable, layout: PointExpLayout, strings: list[str]) -> dict:
    """One record. `strings` is the string table of a PABR file."""
    (territory_key,) = reader.unpack(_KEY)
    if layout.has_key_dup and reader.unpack(_KEY) != (territory_key,):
        raise ValueError(f"territory {territory_key}: its second key differs")
    if layout.is_pabr:
        (name_ref,) = reader.unpack(_NAME_REF)
        territory_name = string_at(strings, name_ref)
    else:
        territory_name = reader.text(wide=True)
    levels = [_read_level(reader, table, layout) for _ in range(table.level_count)]
    (tail,) = reader.unpack(_TAIL) if layout.has_tail else (None,)
    return {KEY_FIELD: territory_key, "territory_name": territory_name, "levels": levels, TAIL_FIELD: tail}


def _read_file(data: bytes, table: PointExpTable, layout: PointExpLayout) -> list[dict]:
    if not layout.is_pabr:
        return read_counted_records(data, lambda reader: _read_record(reader, table, layout, []), table.file_name)
    checked_string_table_start(data, table.file_name)
    strings = read_string_table(data)
    return read_pabr_records(data, lambda reader: _read_record(reader, table, layout, strings), table.file_name)


def parse_point_exp_records(data: bytes, table: PointExpTable) -> list[dict]:
    """Every record in file order, read with the first layout (in client order)
    whose records end where the file or its string table says.

    A field a layout lacks is None. Raises ValueError, naming where each
    layout broke, when none fits.
    """
    return parse_with_layouts(table.layouts, table.file_name, lambda layout: _read_file(data, table, layout))


def parse_point_exp_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
