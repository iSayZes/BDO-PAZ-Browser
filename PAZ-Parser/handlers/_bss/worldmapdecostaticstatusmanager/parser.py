"""`worldmapdecostaticstatusmanager.bss`: the decoration models of the world map.

    u32 count | count x row
    row: u16 deco_index | str8 world_map_object_file | f32 location_x | f32 location_y
         | f32 location_z | f32 scale | f32 rotation | u16 unknown_world_map_object_file_14

No PABR magic and no string table. Layout 1 in
docs/file-formats/bss/worldmapdecostaticstatusmanager_bss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "worldmapdecostaticstatusmanager.bss"
KEY_FIELD = "deco_index"

_KEY = struct.Struct("<H")
_PLACEMENT = struct.Struct("<5f")
_PLACEMENT_FIELDS = ("location_x", "location_y", "location_z", "scale", "rotation")
_TAIL = struct.Struct("<H")
TAIL_FIELD = "unknown_world_map_object_file_14"


def read_deco_model(reader: RecordReader) -> dict:
    """The model name and its placement, which `worldmapdeco.dbss` rows hold too."""
    world_map_object_file = reader.text(wide=False)
    return {
        "world_map_object_file": world_map_object_file,
        **dict(zip(_PLACEMENT_FIELDS, reader.unpack(_PLACEMENT), strict=True)),
    }


def read_deco_tail(reader: RecordReader) -> int:
    """The u16 `TAIL_FIELD` after the placement."""
    (tail,) = reader.unpack(_TAIL)
    return tail


def _read_row(reader: RecordReader) -> dict:
    (deco_index,) = reader.unpack(_KEY)
    return {KEY_FIELD: deco_index, **read_deco_model(reader), TAIL_FIELD: read_deco_tail(reader)}


def parse_worldmapdeco_records(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when a row runs past the file or the rows end before it."""
    return read_counted_records(data, _read_row, FILE_NAME)
