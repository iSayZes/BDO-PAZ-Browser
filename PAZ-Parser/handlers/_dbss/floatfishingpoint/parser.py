"""`floatfishingpoint.dbss`: the fishing points that float on open water.

    u32 count | count x row:
    u16 point_key | u32 point_size | f32 start x, y, z | f32 end x, y, z |
    u16 fishing_group_key | u32 spawn_rate | spawn_character_key |
    u32 spawn_action_index

`fishing_group_key` is a `floatfishing.dbss` row. `floatfishingpointoffset.dbss`
(u32 count, then u16 key, u32 offset and u32 size per row) points at the row
start. `spawn_character_key` is a u32 in Layout 2 (client 3561 on, 44-byte rows)
and a u16 in Layout 1 (42-byte rows). Layouts in
docs/file-formats/dbss/floatfishingpoint_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows


FILE_NAME = "floatfishingpoint.dbss"
OFFSET_FILE = "floatfishingpointoffset.dbss"
KEY_FIELD = "point_key"

LAYOUTS = character_key_layouts(2, first_client=1267)

_FIELDS = (
    KEY_FIELD,
    "point_size",
    "start_position_x",
    "start_position_y",
    "start_position_z",
    "end_position_x",
    "end_position_y",
    "end_position_z",
    "fishing_group_key",
    "spawn_rate",
    "spawn_character_key",
    "spawn_action_index",
)


def parse_floatfishingpoint_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order,
    whose rows fill the file.

    Raises ValueError when neither layout's rows do.
    """
    return parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, struct.Struct(f"<HI6fHI{layout.code}I"))
    )


def _read_rows(data: bytes, row_struct: struct.Struct) -> list[dict]:
    return parse_counted_rows(data, row_struct, _FIELDS, FILE_NAME)


def parse_floatfishingpointoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
