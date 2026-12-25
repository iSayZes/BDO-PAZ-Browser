"""`itemmesh.dbss`: the older form of the item mesh table `itemmeshstaticstatus.bss`.

    Layout 2 (client 1197 on): u32 row_count | row_count x Row
    Layout 1 (up to client 1194): PABR | u32 row_count | row_count x Row (15 bytes)
                                  | string table | u32 table_start | u32 0
    Row: u16 mesh_key | mesh_file | u8 weapon_material | u8 weapon_material_convert_key
    | u8 armor_material | effect_file | u8 adult | u8 effects_change_type

`mesh_file` and `effect_file` are inline str8 in Layout 2 and u32 indexes into
the string table in Layout 1. `itemmeshoffset.dbss` is a `PABR` index (u16 mesh
key, offset and size per row) that points at the row start. Field names follow
`_bss/itemmeshstaticstatus/`. Full layout in docs/file-formats/dbss/itemmesh_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _bss.itemmeshstaticstatus.parser import KEY_FIELD
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "itemmesh.dbss"
OFFSET_FILE = "itemmeshoffset.dbss"

_KEY = struct.Struct("<H")
_MATERIALS = struct.Struct("<3B")
_FLAGS = struct.Struct("<2B")
# mesh_key, mesh_file index, the three materials, effect_file index, the two flags.
_REF_ROW = struct.Struct("<HI3BI2B")

_FIELDS = (
    KEY_FIELD,
    "mesh_file",
    "weapon_material",
    "weapon_material_convert_key",
    "armor_material",
    "effect_file",
    "adult",
    "effects_change_type",
)


def _read_inline_row(reader: RecordReader) -> dict:
    (mesh_key,) = reader.unpack(_KEY)
    mesh_file = reader.text(wide=False)
    materials = reader.unpack(_MATERIALS)
    effect_file = reader.text(wide=False)
    values = (mesh_key, mesh_file, *materials, effect_file, *reader.unpack(_FLAGS))
    return dict(zip(_FIELDS, values, strict=True))


def _read_inline_rows(data: bytes) -> list[dict]:
    return read_counted_records(data, _read_inline_row, FILE_NAME)


def _read_ref_rows(data: bytes) -> list[dict]:
    starts = fixed_row_offsets(data, _REF_ROW.size, FILE_NAME)
    strings = read_string_table(data)
    rows = (dict(zip(_FIELDS, _REF_ROW.unpack_from(data, start), strict=True)) for start in starts)
    return [
        {
            **row,
            "mesh_file": string_at(strings, row["mesh_file"]),
            "effect_file": string_at(strings, row["effect_file"]),
        }
        for row in rows
    ]


@dataclass(frozen=True)
class MeshLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    read: Callable[[bytes], list[dict]]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    MeshLayout(2, _read_inline_rows, (ClientRange(1197),)),
    MeshLayout(1, _read_ref_rows, (ClientRange(1109, 1194),)),
)


def parse_itemmesh_dbss_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order) that fits the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: layout.read(data))
