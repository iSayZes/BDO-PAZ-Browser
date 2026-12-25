"""`bossmonsterhpsyncstaticstatus.bss`: boss characters with a world sector box.

    PABR | u32 count | count x row | empty string table | u32 table_start | u32 0
    row: u16 key | character_id | i32 min_x | i32 min_z | i32 max_x | i32 max_z
         | u16 | u32

`character_id` is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1. One
sector is 12,800 world units. Full layouts in
docs/file-formats/bss/bossmonsterhpsyncstaticstatus_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "bossmonsterhpsyncstaticstatus.bss"

LAYOUTS = character_key_layouts(2, first_client=2284)


def parse_bossmonsterhpsync_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order,
    whose rows end where the string table starts.

    Raises ValueError on a bad magic or when neither layout fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, struct.Struct(f"<H{layout.code}4iHI")))


def _read_rows(data: bytes, row: struct.Struct) -> list[dict]:
    records: list[dict] = []
    for offset in fixed_row_offsets(data, row.size, FILE_NAME):
        key, character_id, min_x, min_z, max_x, max_z, unknown_14, unknown_16 = row.unpack_from(data, offset)
        records.append({
            "key": key,
            "character_id": character_id,
            "min_x": min_x,
            "min_z": min_z,
            "max_x": max_x,
            "max_z": max_z,
            "unknown_14": unknown_14,
            "unknown_16": unknown_16,
        })
    return records
