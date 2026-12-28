"""`sequencedatatable.bss`: where and when each cutscene starts, and what it runs.

    PABR | u32 row_count | row_count x row | String Table
    | u32 string_table_start | u32 0
    row: u16 region_key | u32 file_name_hash | u32 cutscene_file_name
         | u32 start_condition | u32 start_execute | u32 end_execute
         | u32 skip_key | u8 is_reserved_cut_scene

The four text fields are indexes into the string table
(`_bss/sequence_scripts/reader.py`). Layout 2 (client 2011 on) has 27-byte rows,
Layout 1 (clients 1927 to 2005) 26-byte rows without `is_reserved_cut_scene`. See
docs/file-formats/bss/sequencedatatable_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _bss.sequence_scripts.reader import SCRIPT_FIELDS, check_rows_end, open_table, read_string_refs
from _common.client_versions import ClientRange, parse_with_layouts


FILE_NAME = "sequencedatatable.bss"

_HEAD = struct.Struct("<HI")
_TEXT_FIELDS = ("cutscene_file_name", *SCRIPT_FIELDS)


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # `skip_key`, then `is_reserved_cut_scene` where the layout has it.
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    RowLayout(2, struct.Struct("<IB"), (ClientRange(2011),)),
    RowLayout(1, struct.Struct("<I"), (ClientRange(1927, 2005),)),
)


def parse_sequencedatatable_records(data: bytes) -> list[dict]:
    """Every row in file order, its text fields resolved.

    Raises ValueError on a bad magic, or when no layout has valid string
    indexes and rows that end where the string table starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    """Every row under `layout`. Raises ValueError when they do not fill the file."""
    table = open_table(data, FILE_NAME)
    records: list[dict] = []
    for index in range(table.row_count):
        region_key, file_name_hash = table.reader.unpack(_HEAD)
        texts = read_string_refs(table, _TEXT_FIELDS, f"{FILE_NAME} row {index}")
        skip_key, *reserved = table.reader.unpack(layout.tail)
        records.append({
            "region_key": region_key,
            "file_name_hash": file_name_hash,
            **texts,
            "skip_key": skip_key,
            "is_reserved_cut_scene": reserved[0] if reserved else None,
        })
    check_rows_end(table, FILE_NAME)
    return records
