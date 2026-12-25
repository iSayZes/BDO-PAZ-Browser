"""`employeespawninfo.dbss`: hire data of the sailors in the port towns.

The main file is a u32 count and one variable-length row per sailor character:

    character_key | u32 employee_key | u32 spawn_count
    | u32 spawn_position_keys[spawn_count]
    | 44-byte hire block (unknown u32s, u32 respawn_time_s, u32 hire_item_key,
      u64 hire_item_count)
    | u64-prefixed UTF-16 accept_text_kr | u64-prefixed UTF-16 refuse_text_kr
    | u32 unknown_after_refuse_text_kr

`employeespawninfooffset.dbss` is a bare offset table of
[character_key][u32 offset][u32 size] rows. The character key is a u32 in
both files in Layout 2 (client 3561 on) and a u16 in Layout 1. Full layouts in
docs/file-formats/dbss/employeespawninfo_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_offset import parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "employeespawninfo.dbss"

LAYOUTS = character_key_layouts(2, first_client=1280)

_U32 = struct.Struct("<I")
# Seven u32 (unknown_00 to unknown_18, respawn_time_s at +0x10), u32 hire_item_key,
# u64 hire_item_count, u32 unknown_28.
_HIRE_BLOCK = struct.Struct("<7IIQI")
_HIRE_FIELDS = (
    "unknown_00", "unknown_04", "unknown_08", "unknown_0c", "respawn_time_s", "unknown_14", "unknown_18",
    "hire_item_key", "hire_item_count", "unknown_28",
)


def parse_employeespawninfooffset_records(data: bytes) -> list[dict]:
    return [
        {"character_key": row.entry_id, "data_offset": row.offset, "data_size": row.size}
        for row in parse_bare_offset_rows(data)
    ]


def _sailor_record(data: bytes, head: struct.Struct, offset_row: dict) -> dict:
    start = offset_row["data_offset"]
    label = f"sailor {offset_row['character_key']}"
    reader = RecordReader(data, start, start + offset_row["data_size"], label)

    character_key, employee_key, spawn_count = reader.unpack(head)
    if character_key != offset_row["character_key"]:
        raise ValueError(f"{label}: row holds key {character_key}")
    spawn_position_keys = [reader.unpack(_U32)[0] for _ in range(spawn_count)]
    hire = dict(zip(_HIRE_FIELDS, reader.unpack(_HIRE_BLOCK)))
    accept_text_kr = reader.text(wide=True)
    refuse_text_kr = reader.text(wide=True)
    (unknown_after_refuse_text_kr,) = reader.unpack(_U32)
    if not reader.at_end():
        raise ValueError(f"{label}: {reader.remaining()} bytes left after the row")

    return {
        "character_key": character_key,
        "employee_key": employee_key,
        "spawn_position_keys": spawn_position_keys,
        **hire,
        "accept_text_kr": accept_text_kr,
        "refuse_text_kr": refuse_text_kr,
        "unknown_after_refuse_text_kr": unknown_after_refuse_text_kr,
    }


def parse_employeespawninfo_records(data: bytes, offset_data: bytes) -> list[dict]:
    """Every sailor row the offset companion points at, in its order, read
    with the first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when none fits: a row
    lies outside the file, holds a key other than the offset row's, or does
    not end exactly at its recorded size.
    """
    offset_rows = parse_employeespawninfooffset_records(offset_data)

    def read_rows(head: struct.Struct) -> list[dict]:
        return [_sailor_record(data, head, row) for row in offset_rows]

    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: read_rows(struct.Struct(f"<{layout.code}II")))
