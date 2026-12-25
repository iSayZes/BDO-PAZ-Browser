"""`guildhouseinfo.dbss`: the guild houses, their town, node and uses.

    u32 count | count x row
    row: u16 affiliated_town | u32 parent_node_key | u32 craft_count
         | craft_count x (u32 receipe_key, u32 level)
         | character_key | u16 unknown_crafts_02

The row key sits after the crafts. `guildhouseinfooffset.dbss` (u32 count,
then character key, offset and size per row) points at the row start.
`character_key` is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1.
Layouts in docs/file-formats/dbss/guildhouseinfo_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "guildhouseinfo.dbss"
OFFSET_FILE = "guildhouseinfooffset.dbss"
KEY_FIELD = "character_key"

LAYOUTS = character_key_layouts(2, first_client=1346)

_HEAD = struct.Struct("<HII")
_CRAFT = struct.Struct("<II")


def _read_row(reader: RecordReader, tail: struct.Struct) -> dict:
    affiliated_town, parent_node_key, craft_count = reader.unpack(_HEAD)
    crafts = [dict(zip(("receipe_key", "level"), reader.unpack(_CRAFT))) for _ in range(craft_count)]
    character_key, unknown_crafts_02 = reader.unpack(tail)
    return {
        KEY_FIELD: character_key,
        "affiliated_town": affiliated_town,
        "parent_node_key": parent_node_key,
        "crafts": crafts,
        "unknown_crafts_02": unknown_crafts_02,
    }


def parse_guildhouseinfo_records(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when in neither layout the rows end where the file does."""
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, struct.Struct(f"<{layout.code}H")))


def _read_rows(data: bytes, tail: struct.Struct) -> list[dict]:
    return read_counted_records(data, lambda reader: _read_row(reader, tail), FILE_NAME)


def parse_guildhouseinfooffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
