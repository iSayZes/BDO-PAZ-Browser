"""`sequentialqueststaticstatusmanager.bss`: sequential quest keys (client 3561 on).

    PABR | u32 row_count | row_count x Row (6 bytes)
         | empty string table | u32 table_start | u32 0
    Row: u32 key | u16 unknown_04

Full layout in docs/file-formats/bss/sequentialqueststaticstatusmanager_bss.md.
"""

from __future__ import annotations

import struct

from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "sequentialqueststaticstatusmanager.bss"
_ROW = struct.Struct("<IH")


def parse_sequentialquests(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when the rows do not fill the file."""
    rows = (_ROW.unpack_from(data, start) for start in fixed_row_offsets(data, _ROW.size, FILE_NAME))
    return [{"key": key, "unknown_04": unknown_04} for key, unknown_04 in rows]
