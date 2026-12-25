"""`carriagechar.bss`: the world map model of each warehouse transport carrier.

    PABR | u32 unknown_04 | rows up to table_start: (character_key | u32 object_name_index)
    | u32 count | count x pstr | u32 table_start | u32 0

`unknown_04` is one less than the rows on every client checked, so the rows
are counted from the trailer. `character_key` is a u32 in Layout 2 (client 3561
on) and a u16 in Layout 1. Layouts in docs/file-formats/bss/carriagechar_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, checked_string_table_start, read_string_table, string_at


FILE_NAME = "carriagechar.bss"

LAYOUTS = character_key_layouts(2, first_client=1194)


def parse_carriagechar_records(data: bytes) -> list[dict]:
    """Every row in file order, with its model path resolved from the string table,
    read with the first layout, in client order, that fits.

    Raises ValueError on a missing magic or a trailer outside the file, or when
    under both layouts the rows do not fill the space before the string table
    or point past its strings.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, struct.Struct(f"<{layout.code}I")))


def _read_rows(data: bytes, row: struct.Struct) -> list[dict]:
    rows_end = checked_string_table_start(data, FILE_NAME)
    rows_size = rows_end - HEADER_SIZE
    if rows_size % row.size:
        raise ValueError(f"{FILE_NAME} rows take {rows_size} bytes, not a multiple of {row.size}")

    strings = read_string_table(data)
    records: list[dict] = []
    for pos in range(HEADER_SIZE, rows_end, row.size):
        character_key, object_name_index = row.unpack_from(data, pos)
        if object_name_index >= len(strings):
            raise ValueError(f"{FILE_NAME} row at 0x{pos:X} points at string {object_name_index}, past the string table")
        records.append(
            {
                "character_key": character_key,
                "object_name_index": object_name_index,
                "object_name": string_at(strings, object_name_index),
            }
        )
    return records
