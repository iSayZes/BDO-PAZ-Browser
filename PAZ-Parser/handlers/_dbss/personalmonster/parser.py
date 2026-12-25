"""`personalmonster.dbss`: the Dark Rift bosses.

    u32 count | count x Row
    Row: character_key | str16 description_kr | u32 difficulty
         | str8 monster_image | u32 drop_item_count | u32 drop_item_keys[drop_item_count]
         | u32 unknown_drop_item_keys_00

`personalmonsteroffset.dbss` (u32 count, then key, offset and size per
row) points at each row start. The keys of both files are u32 in Layout 2 (client
3561 on) and u16 in Layout 1. Layouts in
docs/file-formats/dbss/personalmonster_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "personalmonster.dbss"
OFFSET_FILE = "personalmonsteroffset.dbss"
KEY_FIELD = "character_key"

LAYOUTS = character_key_layouts(2, first_client=1280)

_U32 = struct.Struct("<I")


def _read_row(reader: RecordReader, key: struct.Struct) -> dict:
    (character_key,) = reader.unpack(key)
    description_kr = reader.text(wide=True)
    (difficulty,) = reader.unpack(_U32)
    monster_image = reader.text(wide=False)
    (drop_item_count,) = reader.unpack(_U32)
    drop_item_keys = [reader.unpack(_U32)[0] for _ in range(drop_item_count)]
    (unknown_drop_item_keys_00,) = reader.unpack(_U32)
    return {
        KEY_FIELD: character_key,
        "description_kr": description_kr,
        "difficulty": difficulty,
        "monster_image": monster_image,
        "drop_item_count": drop_item_count,
        "drop_item_keys": drop_item_keys,
        "unknown_drop_item_keys_00": unknown_drop_item_keys_00,
    }


def parse_personalmonster_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order, that fits.

    Raises ValueError when under both layouts a row runs past the file or the
    rows do not end at its last byte.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, struct.Struct(f"<{layout.code}")))


def _read_rows(data: bytes, key: struct.Struct) -> list[dict]:
    return read_counted_records(data, lambda reader: _read_row(reader, key), FILE_NAME)


def parse_personalmonsteroffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
