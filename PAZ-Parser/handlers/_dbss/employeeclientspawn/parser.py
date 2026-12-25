"""`employeeclientspawn.dbss`: where the sailors stand on each ship.

    u32 count | count x (character_key | index
                         | f32 spawn_position_x, spawn_position_y, spawn_position_z
                         | f32 spawn_direction)

`employeeclientspawnoffset.dbss` (u32 count, then character key, index, u32
offset and u32 size per row) points at the row start. The character key and
the index are u32 in both files in Layout 2 (client 3561 on) and u16 in
Layout 1. Layouts in
docs/file-formats/dbss/employeeclientspawn_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "employeeclientspawn.dbss"
OFFSET_FILE = "employeeclientspawnoffset.dbss"

LAYOUTS = character_key_layouts(2, first_client=1267)

_FIELDS = (
    "character_key",
    "index",
    "spawn_position_x",
    "spawn_position_y",
    "spawn_position_z",
    "spawn_direction",
)
_OFFSET_FIELDS = ("character_key", "index", "data_offset", "data_size")


def parse_employeeclientspawn_records(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when the rows of neither layout fill the file."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_counted_rows(data, struct.Struct(f"<2{layout.code}4f"), _FIELDS, FILE_NAME),
    )


def parse_employeeclientspawnoffset_records(data: bytes) -> list[dict]:
    """Every index row in file order. Raises ValueError when the rows of neither layout fill the file."""
    return parse_with_layouts(
        LAYOUTS,
        OFFSET_FILE,
        lambda layout: parse_counted_rows(data, struct.Struct(f"<2{layout.code}II"), _OFFSET_FIELDS, OFFSET_FILE),
    )
