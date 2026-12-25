"""`collectresourcename.dbss`: gathering models and the Collect character each stands for.

A u32 record count, then records back to back to the end of the file: the
u32 hash of the model name, the same hash again, the name as a u64-prefixed
ASCII string and the character key, a u32 in Layout 2 (client 3561 on) and a
u16 in Layout 1. `collectresourcenameoffset.dbss` points
4 bytes into a record, at the second hash, so the walk from the start needs
no index. Layouts in docs/file-formats/dbss/collectresourcename_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "collectresourcename.dbss"
OFFSET_FILE = "collectresourcenameoffset.dbss"

LAYOUTS = character_key_layouts(2, first_client=1346)

_HASHES = struct.Struct("<II")  # name_hash, name_hash_dup


def parse_collectresourcename_records(data: bytes) -> list[dict]:
    """Every model record, in file order.

    Raises ValueError when in neither layout the records end where the file does.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_records(data, struct.Struct(f"<{layout.code}")))


def _read_records(data: bytes, character_key_struct: struct.Struct) -> list[dict]:
    return read_counted_records(data, lambda reader: _read_record(reader, character_key_struct), FILE_NAME)


def _read_record(reader: RecordReader, character_key_struct: struct.Struct) -> dict:
    name_hash, name_hash_dup = reader.unpack(_HASHES)
    resource_file_name = reader.text(wide=False)
    (character_key,) = reader.unpack(character_key_struct)
    return {
        "name_hash": name_hash,
        "resource_file_name": resource_file_name,
        "character_key": character_key,
        "name_hash_dup": name_hash_dup,
    }
