"""`guildhouseinfo.dbss`: the guild houses, their town, node and uses.

    u32 count | count x row
    row: u16 affiliated_town | u32 parent_node_key | u32 craft_count
         | craft_count x (u32 receipe_key, u32 level)
         | character_key | u16 unknown_crafts_02

The row key sits after the crafts. `guildhouseinfooffset.dbss` (u32 count,
then character key, offset and size per row) points at the row start.
`character_key` is a u32 in Layout 3 (client 3561 on) and a u16 in the older ones.
Layout 1 (clients 1292 to 1341) has a u64 count.
Layouts in docs/file-formats/dbss/guildhouseinfo_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import character_key_layouts
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "guildhouseinfo.dbss"
OFFSET_FILE = "guildhouseinfooffset.dbss"
KEY_FIELD = "character_key"

_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")


@dataclass(frozen=True)
class HouseLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    count: struct.Struct
    # character_key | u16 unknown_crafts_02
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    *(HouseLayout(keys.number, _U32, struct.Struct(f"<{keys.code}H"), keys.clients)
      for keys in character_key_layouts(3, first_client=1346)),
    HouseLayout(1, _U64, struct.Struct("<HH"), (ClientRange(1292, 1341),)),
)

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
    """Every row in file order. Raises ValueError when in no layout the rows end where the file does."""
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: HouseLayout) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (count,) = reader.unpack(layout.count)
    if count * (_HEAD.size + layout.tail.size) > reader.remaining():
        raise ValueError(f"{FILE_NAME} is too short for its {count:,} rows")
    rows = [_read_row(reader, layout.tail) for _ in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} rows end at 0x{reader.pos:X}, the file at 0x{len(data):X}")
    return rows


def parse_guildhouseinfooffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
