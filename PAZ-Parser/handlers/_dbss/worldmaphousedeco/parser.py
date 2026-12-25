"""`worldmaphousedeco.dbss`: the world map models of the guild siege buildings, up to client 2995.

    u32 count | count x row
    row: u16 character_key | u16 character_key_dup | str8 world_map_object_file
         | u32 object_change_level

That is Layout 2 (clients 1346 to 2995), the row of
`worldmaphousedecostaticstatusmanager.bss`, which replaces the file on client
3002. Layout 1 (1256 to 1341) stores the key once.
`worldmaphousedecooffset.dbss` (u32 count, then u16 key, offset and size per
row) points at the last copy of the key. Full layouts in
docs/file-formats/dbss/worldmaphousedeco_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _bss.worldmaphousedecostaticstatusmanager.parser import KEY_FIELD, read_house_model, read_house_row
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "worldmaphousedeco.dbss"
OFFSET_FILE = "worldmaphousedecooffset.dbss"

_KEY = struct.Struct("<H")


def _read_single_key_row(reader: RecordReader) -> dict:
    (character_key,) = reader.unpack(_KEY)
    return {KEY_FIELD: character_key, f"{KEY_FIELD}_dup": None, **read_house_model(reader)}


@dataclass(frozen=True)
class HouseLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    read_row: Callable[[RecordReader], dict]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    HouseLayout(2, read_house_row, (ClientRange(1346, 2995),)),
    HouseLayout(1, _read_single_key_row, (ClientRange(1256, 1341),)),
)


def parse_worldmaphousedeco_dbss_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    `character_key_dup` is None on Layout 1. Raises ValueError, naming where
    each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, layout.read_row, FILE_NAME),
    )


def parse_worldmaphousedecooffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
