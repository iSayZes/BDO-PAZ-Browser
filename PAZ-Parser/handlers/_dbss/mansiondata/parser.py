"""`mansiondata.dbss`: the furniture characters that belong to the manor.

    u32 count | count x (character_key | character_key_dup
                         | u8 unknown_04 | u8 unknown_05)

`mansiondataoffset.dbss` (u32 count, then key, offset and size per
row) points at the `character_key_dup` of a row. The keys of both files are u32
in Layout 2 (client 3561 on) and u16 in Layout 1. Layouts in
docs/file-formats/dbss/mansiondata_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows


FILE_NAME = "mansiondata.dbss"
OFFSET_FILE = "mansiondataoffset.dbss"
KEY_FIELD = "character_key"

LAYOUTS = character_key_layouts(2, first_client=1537)

_FIELDS = (KEY_FIELD, "character_key_dup", "unknown_04", "unknown_05")


def parse_mansiondata_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order,
    whose rows fill the file. Raises ValueError when neither layout's rows do."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_counted_rows(data, struct.Struct(f"<2{layout.code}BB"), _FIELDS, FILE_NAME),
    )


def parse_mansiondataoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
