"""`employeejobslotstaticstatus.bss`: sailor preset job slots per ship, then an unnamed entry table.

    PABR | u32 record_count | record_count x Row | Entry up to table_start
    | u32 0 (empty string table) | u32 table_start | u32 0
    Row:   character_key | u16[8] job_slot_counts
    Entry: u16 unknown_00 | u8 unknown_02

No count gives the number of entries; they run up to the string table.
`character_key` is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1. Ten
entries take the bytes the 15 wider keys add, so both layouts fill the file, and
only the entry numbers, `0` up in order, tell them apart. Layouts in
docs/file-formats/bss/employeejobslotstaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from typing import NamedTuple

from _common.binary import u32
from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, checked_string_table_start


FILE_NAME = "employeejobslotstaticstatus.bss"
JOB_COUNT = 8

LAYOUTS = character_key_layouts(2, first_client=2825)

_COUNT_OFFSET = 4
_ENTRY = struct.Struct("<HB")


class JobSlotFile(NamedTuple):
    rows: list[dict]
    entries: list[dict]


def parse_employeejobslot_file(data: bytes) -> JobSlotFile:
    """The ship rows and the entries after them, read with the first layout, in client order, that fits.

    Raises ValueError on a bad magic or trailer, or when under both layouts
    the rows run past the string table, the entries do not fill the space up
    to it or are not numbered in order.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_file(data, struct.Struct(f"<{layout.code}{JOB_COUNT}H")))


def _read_file(data: bytes, row: struct.Struct) -> JobSlotFile:
    end = checked_string_table_start(data, FILE_NAME)
    rows_end = HEADER_SIZE + u32(data, _COUNT_OFFSET) * row.size
    if rows_end > end:
        raise ValueError(f"{FILE_NAME} rows end at 0x{rows_end:X}, past the string table at 0x{end:X}")
    if (end - rows_end) % _ENTRY.size:
        raise ValueError(f"{FILE_NAME} entries from 0x{rows_end:X} do not fill the space up to 0x{end:X}")

    rows = []
    for character_key, *counts in row.iter_unpack(data[HEADER_SIZE:rows_end]):
        rows.append({"character_key": character_key, "job_slot_counts": counts})
    entries = [
        {"unknown_00": unknown_00, "unknown_02": unknown_02}
        for unknown_00, unknown_02 in _ENTRY.iter_unpack(data[rows_end:end])
    ]
    if [entry["unknown_00"] for entry in entries] != list(range(len(entries))):
        raise ValueError(f"{FILE_NAME} entries from 0x{rows_end:X} are not numbered in order")
    return JobSlotFile(rows, entries)
