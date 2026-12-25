"""`trainingvehicle.dbss`: the grade of each training dummy character.

    u32 count | count x (character_key | character_key_dup | i32 grade)

`trainingvehicleoffset.dbss` points at each row's `character_key_dup`, so
the walk from the start needs no index. The key and its copy are u32 in
Layout 2 (client 3561 on) and u16 in Layout 1. Layouts in
docs/file-formats/dbss/trainingvehicle_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "trainingvehicle.dbss"
OFFSET_FILE = "trainingvehicleoffset.dbss"

LAYOUTS = character_key_layouts(2, first_client=1346)
_FIELDS = ("character_key", "character_key_dup", "grade")


def parse_trainingvehicle_records(data: bytes) -> list[dict]:
    """Every row, in file order.

    Raises ValueError when under neither layout the file is the row count
    followed by exactly that many rows.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_counted_rows(data, struct.Struct(f"<2{layout.code}i"), _FIELDS, FILE_NAME),
    )
