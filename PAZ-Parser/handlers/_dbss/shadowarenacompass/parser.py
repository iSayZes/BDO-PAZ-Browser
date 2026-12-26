"""`shadowarenacompass.dbss`: the compass icon of a Shadow Arena character.

    u32 count | count x row
    row: u16 character_key | str8 icon_path (u64 length, ASCII)

Only client 1261 has rows, and clients 1267 to 2538 ship a count of 0.
`shadowarenacompassoffset.dbss` (u32 count, then a u16 key, offset and size
per row) points at the row start.
Full layout in docs/file-formats/dbss/shadowarenacompass_dbss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "shadowarenacompass.dbss"
OFFSET_FILE = "shadowarenacompassoffset.dbss"
KEY_FIELD = "character_key"

_CHARACTER_KEY = struct.Struct("<H")


def _read_row(reader: RecordReader) -> dict:
    (character_key,) = reader.unpack(_CHARACTER_KEY)
    return {KEY_FIELD: character_key, "icon_path": reader.text(wide=False)}


def parse_shadowarenacompass_records(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when the rows do not end at the last byte."""
    return read_counted_records(data, _read_row, FILE_NAME)
