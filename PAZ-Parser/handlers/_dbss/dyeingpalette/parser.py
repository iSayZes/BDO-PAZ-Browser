"""`dyeingpalette.dbss`: the colours of every dye palette.

    u32 count | count x Row
    Row: u8 palette_type | u8 type | u64 color_count | Color[color_count]
    Color (12 bytes): u8 color_b | u8 color_g | u8 color_r | u8 color_a
                      | f32 environment | f32 specular

A colour's position in its row is the `palette_index` that
`itempalette.dbss` stores. `dyeingpaletteoffset.dbss` (u32 count, then u8
palette type, u32 offset, u32 size per row) points 1 byte into a row, at
`type`. That is Layout 2 (client 1346 on). A Layout 1 row (clients 1276 to
1341) starts at `type`, so only the offset table names its palette. Layouts in
docs/file-formats/dbss/dyeingpalette_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Mapping
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import parse_bare_u8_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "dyeingpalette.dbss"
OFFSET_FILE = "dyeingpaletteoffset.dbss"

COUNT_SIZE = 4
_PALETTE_TYPE = struct.Struct("<B")
# type, color_count
_HEAD = struct.Struct("<BQ")
_COLOR = struct.Struct("<4Bff")
COLOR_SIZE = _COLOR.size
_COLOR_FIELDS = ("color_b", "color_g", "color_r", "color_a", "environment", "specular")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    has_palette_type: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    RowLayout(2, True, (ClientRange(1346),)),
    RowLayout(1, False, (ClientRange(1276, 1341),)),
)


def _read_row(reader: RecordReader, layout: RowLayout, indexed_types: Mapping[int, int]) -> dict:
    if layout.has_palette_type:
        (palette_type,) = reader.unpack(_PALETTE_TYPE)
    else:
        palette_type = indexed_types.get(reader.pos)
    type_, color_count = reader.unpack(_HEAD)
    colors = [dict(zip(_COLOR_FIELDS, reader.unpack(_COLOR), strict=True)) for _ in range(color_count)]
    return {"palette_type": palette_type, "type": type_, "color_count": color_count, "colors": colors}


def _read_rows(data: bytes, layout: RowLayout, indexed_types: Mapping[int, int]) -> list[dict]:
    count = u32(data, 0)
    reader = RecordReader(data, COUNT_SIZE, len(data), FILE_NAME)
    rows = [_read_row(reader, layout, indexed_types) for _ in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} has {reader.remaining():,} bytes after its {count:,} rows")
    return rows


def parse_dyeingpalette_rows(data: bytes, offset_data: bytes | None = None) -> list[dict]:
    """Every palette in file order, its colours under `colors`.

    `offset_data` is `dyeingpaletteoffset.dbss`: a Layout 1 row takes its
    palette type from there, None without it. Raises ValueError when under
    both layouts a row runs past the file or the rows do not end at its last
    byte.
    """
    if len(data) < COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")
    indexed_types = {row.offset: row.entry_id for row in parse_bare_u8_offset_rows(offset_data)} if offset_data else {}
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout, indexed_types))
