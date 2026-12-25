"""`monsterbuffzonegroup.bss`: per region the structure monsters and their listed characters.

    u32 count | count x Row
    Row:   u16 region_key | u32 unknown_02 | u8 unknown_06 | u32 entry_count | entry_count x Entry
    Entry: character_key | u8 unknown_02 | character_key_dup | u16 unknown_05
           | u32 character_count | character_keys[character_count]

The character keys are u32 in Layout 2 (client 3561 on) and u16 in Layout 1.
Layouts in docs/file-formats/bss/monsterbuffzonegroup_bss.md.
"""

from __future__ import annotations

import struct
from typing import Any

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "monsterbuffzonegroup.bss"

LAYOUTS = character_key_layouts(2, first_client=2243)

_ROW_HEAD = struct.Struct("<HIBI")
_ENTRY_FIELDS = ("character_key", "unknown_02", "character_key_dup", "unknown_05", "character_count")


def _read_entry(reader: RecordReader, key: str) -> dict:
    """One entry, whose character keys are of the struct code `key`."""
    head = struct.Struct(f"<{key}B{key}HI")
    entry: dict[str, Any] = dict(zip(_ENTRY_FIELDS, reader.unpack(head), strict=True))
    entry["character_keys"] = list(reader.unpack(struct.Struct(f"<{entry['character_count']}{key}")))
    return entry


def _read_row(reader: RecordReader, key: str) -> dict:
    region_key, unknown_02, unknown_06, entry_count = reader.unpack(_ROW_HEAD)
    return {
        "region_key": region_key,
        "unknown_02": unknown_02,
        "unknown_06": unknown_06,
        "entry_count": entry_count,
        "entries": [_read_entry(reader, key) for _ in range(entry_count)],
    }


def parse_monsterbuffzonegroup_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order,
    whose rows end at the last byte. Raises ValueError when neither does."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout.code), FILE_NAME),
    )
