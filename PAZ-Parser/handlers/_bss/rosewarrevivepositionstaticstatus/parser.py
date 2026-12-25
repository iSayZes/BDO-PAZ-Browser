"""`rosewarrevivepositionstaticstatus.bss`: where Rose War players revive.

    PABR | u32 team_count | team_count x Team Point
    | u32 sanctum_count | sanctum_count x Sanctum Point | string table
    | u32 table_start | u32 0
    Team Point: u8 respawn_position_type | Points
    Sanctum Point: fierce_battle_key | Points
    Points: u32 position_count | position_count x (f32 x, y, z) | f32 unknown_positions_00

`fierce_battle_key` is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1.
Full layouts in docs/file-formats/bss/rosewarrevivepositionstaticstatus_bss.md.
"""

from __future__ import annotations

import struct

from _common.binary import whole_float
from _common.character_key import KeyLayout, character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, checked_string_table_start, check_rows_end
from _common.record_reader import RecordReader


FILE_NAME = "rosewarrevivepositionstaticstatus.bss"

_COUNT = struct.Struct("<I")
_RESPAWN_POSITION_TYPE = struct.Struct("<B")
_POSITION = struct.Struct("<3f")
_UNKNOWN_FLOAT = struct.Struct("<f")

# The sanctum key is as wide as the character keys of its client.
LAYOUTS = character_key_layouts(2, first_client=2545)


def _read_points(reader: RecordReader) -> dict:
    """The positions of one revive point and the f32 after them."""
    (count,) = reader.unpack(_COUNT)
    if count * _POSITION.size > reader.remaining():
        raise ValueError(f"{FILE_NAME} position count {count:,} runs past the string table")
    positions = [list(reader.unpack(_POSITION)) for _ in range(count)]
    (unknown,) = reader.unpack(_UNKNOWN_FLOAT)
    return {"positions": positions, "unknown_positions_00": whole_float(unknown)}


def _read_group(reader: RecordReader, key: struct.Struct, field: str, other: str) -> list[dict]:
    """One counted group of revive points; `other` is the key field the group lacks."""
    (count,) = reader.unpack(_COUNT)
    records: list[dict] = []
    for _ in range(count):
        (value,) = reader.unpack(key)
        records.append({field: value, other: None, **_read_points(reader)})
    return records


def parse_revive_position_records(data: bytes) -> list[dict]:
    """The team revive points, then the sanctum revive points, in file order.

    A team point has `respawn_position_type` and `fierce_battle_key` None; a
    sanctum point the other way round. Read with the first layout, in client
    order, whose points end where the string table starts. Raises ValueError on
    a bad magic or trailer, or when neither layout fits.
    """
    end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_records(data, end, layout))


def _read_records(data: bytes, end: int, layout: KeyLayout) -> list[dict]:
    reader = RecordReader(data, HEADER_SIZE - _COUNT.size, end, FILE_NAME)
    records = _read_group(reader, _RESPAWN_POSITION_TYPE, "respawn_position_type", "fierce_battle_key")
    records += _read_group(reader, struct.Struct(f"<{layout.code}"), "fierce_battle_key", "respawn_position_type")
    check_rows_end(data, reader.pos, f"{FILE_NAME} revive points")
    return records
