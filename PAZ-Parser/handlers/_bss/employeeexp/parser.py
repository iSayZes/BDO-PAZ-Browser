"""`employeeexp.bss`: sailor EXP and level-up growth, one row per sailor and level.

    PABR | u32 count | count x 89-byte row | u32 0 | string table
    | u32 string_table_start | u32 0

Each row holds the EXP a sailor needs at that level and, per employee ability,
an index into the string table of dice expressions (`1D5+30`). That is Layout
3 (client 2743 on). Layout 2 (clients 1340 to 2736) has 17 ability slots, an
81-byte row, and no zero u32 before the string table. Layout 1 (clients 1239
to 1338) has 15 slots, a 73-byte row. Nothing in the file names its layout, so it is read with the first layout, in client order, whose
rows end where the string table starts. Layouts in
docs/file-formats/bss/employeeexp_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import (
    HEADER_SIZE,
    check_rows_end,
    checked_string_table_start,
    read_string_table,
    string_at,
)


FILE_NAME = "employeeexp.bss"

# unknown_after_rows: the u32 between the rows and the string table; 0 in every client seen so far.
_UNKNOWN_AFTER_ROWS_SIZE = 4

# Ability slots of the live layout.
ABILITY_COUNT = 19


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # u8 category | u16 level | u16 employee_key | i64 exp_to_next_level
    # | u32 growth_ref[ability slots]
    row: struct.Struct
    has_unknown_after_rows: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 1340 added ability slots 15 and 16, client 2743 slots 17 and 18 and the zero u32 after the rows.
LAYOUTS = (
    RowLayout(3, struct.Struct(f"<BHHq{ABILITY_COUNT}I"), True, (ClientRange(2743),)),
    RowLayout(2, struct.Struct("<BHHq17I"), False, (ClientRange(1340, 2736),)),
    RowLayout(1, struct.Struct("<BHHq15I"), False, (ClientRange(1239, 1338),)),
)
assert [layout.row.size for layout in LAYOUTS] == [89, 81, 73]


def parse_employeeexp_records(data: bytes) -> list[dict]:
    """Every row in file order, with its growth dice resolved, read with the
    first layout (in client order) whose rows end where the string table starts.

    Raises ValueError on a bad magic or trailer, or naming where each layout
    broke when none fits: then the row size has changed and every field is suspect.
    """
    table_start = checked_string_table_start(data, FILE_NAME)
    layout, rows = parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: (layout, _row_offsets(data, table_start, layout))
    )
    strings = read_string_table(data)
    return [_record(layout.row.unpack_from(data, offset), strings) for offset in rows]


def _row_offsets(data: bytes, table_start: int, layout: RowLayout) -> range:
    """Where each row starts under `layout`.

    Raises ValueError when the rows, and the zero unknown_after_rows if the
    layout has one, do not end where the string table starts.
    """
    rows_end = HEADER_SIZE + u32(data, 4) * layout.row.size
    if not layout.has_unknown_after_rows:
        check_rows_end(data, rows_end, f"{FILE_NAME} rows")
    elif rows_end + _UNKNOWN_AFTER_ROWS_SIZE != table_start or u32(data, rows_end) != 0:
        raise ValueError(
            f"{FILE_NAME} rows end at 0x{rows_end:X}, which does not leave the "
            f"4-byte unknown_after_rows (0) before its string table at 0x{table_start:X}"
        )
    return range(HEADER_SIZE, rows_end, layout.row.size)


def _record(fields: tuple[int, ...], strings: list[str]) -> dict:
    category, level, employee_key, exp_to_next_level, *growth_refs = fields
    return {
        "employee_key": employee_key,
        "level": level,
        "exp_to_next_level": exp_to_next_level,
        "category": category,
        "growth_refs": growth_refs,
        "growth_dice": [string_at(strings, ref) for ref in growth_refs],
    }
