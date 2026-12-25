"""`servanttransformdata.dbss`: the ship appearance changes offered at a wharf.

    u32 count | count x (u16 form_key | u16 form_key_dup | from_character_key | to_character_key)

`servanttransformdataoffset.dbss` points at each row's `form_key_dup`, so
the walk from the start needs no index. The two character keys are u32 in
Layout 2 (client 3561 on) and u16 in Layout 1. Layouts in
docs/file-formats/dbss/servanttransformdata_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "servanttransformdata.dbss"
OFFSET_FILE = "servanttransformdataoffset.dbss"

LAYOUTS = character_key_layouts(2, first_client=1346)
_FIELDS = ("form_key", "form_key_dup", "from_character_key", "to_character_key")


def parse_servanttransformdata_records(data: bytes) -> list[dict]:
    """Every row, in file order.

    Raises ValueError when under neither layout the file is the row count
    followed by exactly that many rows.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_counted_rows(data, struct.Struct(f"<HH2{layout.code}"), _FIELDS, FILE_NAME),
    )
