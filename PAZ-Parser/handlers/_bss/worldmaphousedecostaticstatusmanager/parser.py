"""`worldmaphousedecostaticstatusmanager.bss`: the world map models of the guild siege buildings.

    u32 count | count x row
    row: character_key | character_key_dup | str8 world_map_object_file
         | u32 object_change_level

No PABR magic and no string table. The two keys are u32 in Layout 2 (client
3561 on) and u16 in Layout 1. Layouts in
docs/file-formats/bss/worldmaphousedecostaticstatusmanager_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "worldmaphousedecostaticstatusmanager.bss"
KEY_FIELD = "character_key"

LAYOUTS = character_key_layouts(2, first_client=3002)

_NARROW_KEYS = struct.Struct("<HH")
_LEVEL = struct.Struct("<I")


def read_house_model(reader: RecordReader) -> dict:
    """The fields after the key, which every layout of `worldmaphousedeco.dbss` shares."""
    world_map_object_file = reader.text(wide=False)
    (object_change_level,) = reader.unpack(_LEVEL)
    return {"world_map_object_file": world_map_object_file, "object_change_level": object_change_level}


def read_house_row(reader: RecordReader, keys: struct.Struct = _NARROW_KEYS) -> dict:
    """One row with its key stored twice, by default as u16, which is also Layout 2 of `worldmaphousedeco.dbss`."""
    character_key, character_key_dup = reader.unpack(keys)
    return {KEY_FIELD: character_key, "character_key_dup": character_key_dup, **read_house_model(reader)}


def parse_worldmaphousedeco_records(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when in neither layout the rows end where the file does."""
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, struct.Struct(f"<2{layout.code}")))


def _read_rows(data: bytes, keys: struct.Struct) -> list[dict]:
    return read_counted_records(data, lambda reader: read_house_row(reader, keys), FILE_NAME)
