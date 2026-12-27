"""`limiteditemsubgroup.bss`: the purchase limits of the shop items in an item subgroup.

    PABR | u32 row_count | row_count x row | string table
    | u32 table_start | u32 0
    row: u32 entry_count | entry_count x entry
    entry: u32 subgroup_key | u32 item_key | u8 purchase_subject
    | u32 purchase_count_limit | u8 reset_type | f32 ad_summary

Every entry of one row holds the same `subgroup_key`. Layout 3 (client 3537
on) stores it as a u32, an 18-byte entry. Layout 2 (clients 1594 to 3483) as a
u16, a 16-byte entry. Layout 1 (clients 1327 to 1590) has no `ad_summary`, a
12-byte entry. A file is read with the first layout, in client order, whose rows
end where the string table starts. Full layout in
docs/file-formats/bss/limiteditemsubgroup_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "limiteditemsubgroup.bss"
KEY_FIELD = "subgroup_key"

_U32 = struct.Struct("<I")
# subgroup_key is a u32 or a u16, then item_key | purchase_subject
# | purchase_count_limit | reset_type, and from Layout 2 on ad_summary.
_ENTRY_FIELDS = (
    KEY_FIELD,
    "item_key",
    "purchase_subject",
    "purchase_count_limit",
    "reset_type",
)
_ENTRY_FIELDS_WITH_SUMMARY = (*_ENTRY_FIELDS, "ad_summary")


@dataclass(frozen=True)
class EntryLayout:
    """One documented Entry shape. `number` is its Layout N in the doc."""

    number: int
    entry: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 1594 added ad_summary, client 3537 widened subgroup_key
# from u16 to u32.
LAYOUTS = (
    EntryLayout(3, struct.Struct("<IIBIBf"), _ENTRY_FIELDS_WITH_SUMMARY, (ClientRange(3537),)),
    EntryLayout(2, struct.Struct("<HIBIBf"), _ENTRY_FIELDS_WITH_SUMMARY, (ClientRange(1594, 3483),)),
    EntryLayout(1, struct.Struct("<HIBIB"), _ENTRY_FIELDS, (ClientRange(1327, 1590),)),
)
assert [layout.entry.size for layout in LAYOUTS] == [18, 16, 12]


def parse_limiteditemsubgroup_records(data: bytes) -> list[dict]:
    """One record per entry, in file order, read with the first layout (in client order) that fits.

    Raises ValueError on a bad magic or trailer, or when in no layout the rows
    end where the string table starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, end, layout))


def _read_rows(data: bytes, end: int, layout: EntryLayout) -> list[dict]:
    """Every entry under `layout`. `ad_summary` is None where it stores none. Raises ValueError where it breaks."""
    reader = RecordReader(data, HEADER_SIZE - _U32.size, end, FILE_NAME)
    (row_count,) = reader.unpack(_U32)
    records = [
        {"ad_summary": None, **entry}
        for row in range(row_count)
        for entry in read_counted_structs(reader, layout.entry, layout.fields, f"{FILE_NAME} row {row}")
    ]
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return records
