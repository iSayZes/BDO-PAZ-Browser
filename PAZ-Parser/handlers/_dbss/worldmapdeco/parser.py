"""`worldmapdeco.dbss`: the decoration models of the world map, up to client 2978.

    u32 count | count x row
    row: u16 deco_index | u16 deco_index_dup | str8 world_map_object_file
         | f32 location_x | f32 location_y | f32 location_z | f32 scale
         | f32 rotation | u16 unknown_world_map_object_file_14

That is Layout 3 (clients 2138 to 2978). Layout 2 (1346 to 2134) has no
trailing u16, and Layout 1 (1256 to 1341) stores the key once as well.
`worldmapdecooffset.dbss` (u32 count, then u16 key, offset and size per row)
points at the last copy of the key. Client 2987 ships the table as
`worldmapdecostaticstatusmanager.bss`, whose parser reads the shared fields.
Full layouts in docs/file-formats/dbss/worldmapdeco_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _bss.worldmapdecostaticstatusmanager.parser import KEY_FIELD, TAIL_FIELD, read_deco_model, read_deco_tail
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "worldmapdeco.dbss"
OFFSET_FILE = "worldmapdecooffset.dbss"

_KEY = struct.Struct("<H")


@dataclass(frozen=True)
class DecoLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    has_key_dup: bool
    has_tail: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    DecoLayout(3, has_key_dup=True, has_tail=True, clients=(ClientRange(2138, 2978),)),
    DecoLayout(2, has_key_dup=True, has_tail=False, clients=(ClientRange(1346, 2134),)),
    DecoLayout(1, has_key_dup=False, has_tail=False, clients=(ClientRange(1256, 1341),)),
)


def _read_row(reader: RecordReader, layout: DecoLayout) -> dict:
    (deco_index,) = reader.unpack(_KEY)
    (deco_index_dup,) = reader.unpack(_KEY) if layout.has_key_dup else (None,)
    return {
        KEY_FIELD: deco_index,
        f"{KEY_FIELD}_dup": deco_index_dup,
        **read_deco_model(reader),
        TAIL_FIELD: read_deco_tail(reader) if layout.has_tail else None,
    }


def parse_worldmapdeco_dbss_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    A field an older layout lacks is None. Raises ValueError, naming where
    each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_worldmapdecooffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
