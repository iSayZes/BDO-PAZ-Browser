"""`innstaticstatus.dbss`: the inns and the house characters that are rooms of each.

    u32 count | count x row
    row: u16 inn_key | u32 room_count | room_count x room key

`innstaticstatusoffset.dbss` (u32 count, then u16 inn key, offset and size per
row) points 2 bytes into a row, at `room_count`. A
room key is a character key, a u32 in Layout 2 (client 3561 on) and a u16 in
Layout 1. Layouts in
docs/file-formats/dbss/innstaticstatus_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "innstaticstatus.dbss"
OFFSET_FILE = "innstaticstatusoffset.dbss"
KEY_FIELD = "inn_key"

LAYOUTS = character_key_layouts(2, first_client=1346)

_HEAD = struct.Struct("<HI")


def _read_row(reader: RecordReader, key_code: str) -> dict:
    inn_key, room_count = reader.unpack(_HEAD)
    if room_count * struct.calcsize(f"<{key_code}") > reader.remaining():
        raise ValueError(f"{FILE_NAME}: inn {inn_key} lists {room_count:,} rooms, more than the file holds")
    return {KEY_FIELD: inn_key, "room_keys": list(reader.unpack(struct.Struct(f"<{room_count}{key_code}")))}


def parse_innstaticstatus_records(data: bytes) -> list[dict]:
    """Every inn in file order. Raises ValueError when in neither layout the rows end where the file does."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout.code), FILE_NAME),
    )


def parse_innstaticstatusoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
