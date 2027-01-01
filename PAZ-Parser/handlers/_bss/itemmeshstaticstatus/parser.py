"""`itemmeshstaticstatus.bss`: the item mesh table, one row per mesh key.

    u32 row_count | row_count x Row
    Row: str8 mesh_file | str8 effect_file | u32 mesh_key | u8 weapon_material
    | u8 weapon_material_convert_key | u8 armor_material | u8 adult | u8 effects_change_type

No PABR magic and no string table. `mesh_key` is the `item_mesh_key` of
the itemenchant.dbss class entries, `mesh_file` a `.pac` path under
`character/model/`. Layout 2 (clients 3387 to 3561) has a u64 `last_used_tick`
before `mesh_key`. Layout 1 (clients 3052 to 3381) has it too, but no
`weapon_material` and no `weapon_material_convert_key`. A field the file's
layout does not have is None. Layouts in
docs/file-formats/bss/itemmeshstaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from functools import partial

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "itemmeshstaticstatus.bss"
KEY_FIELD = "mesh_key"

_TAIL_FIELDS = (
    KEY_FIELD,
    "weapon_material",
    "weapon_material_convert_key",
    "armor_material",
    "adult",
    "effects_change_type",
)
_TICK_FIELD = "last_used_tick"
_LAYOUT_2_TAIL_FIELDS = (_TICK_FIELD, *_TAIL_FIELDS)
_LAYOUT_1_TAIL_FIELDS = (_TICK_FIELD, KEY_FIELD, "armor_material", "adult", "effects_change_type")


@dataclass(frozen=True)
class MeshLayout:
    """One documented row. `number` is its Layout N in the doc."""

    number: int
    # The fields after effect_file.
    tail: struct.Struct
    tail_fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    MeshLayout(3, struct.Struct("<I5B"), _TAIL_FIELDS, (ClientRange(3569),)),
    MeshLayout(2, struct.Struct("<QI5B"), _LAYOUT_2_TAIL_FIELDS, (ClientRange(3387, 3561),)),
    MeshLayout(1, struct.Struct("<QI3B"), _LAYOUT_1_TAIL_FIELDS, (ClientRange(3052, 3381),)),
)


def _read_row(reader: RecordReader, layout: MeshLayout) -> dict:
    mesh_file = reader.text(wide=False)
    effect_file = reader.text(wide=False)
    return {
        "mesh_file": mesh_file,
        "effect_file": effect_file,
        **dict.fromkeys(_LAYOUT_2_TAIL_FIELDS),
        **dict(zip(layout.tail_fields, reader.unpack(layout.tail), strict=True)),
    }


def parse_itemmesh_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order, that fits.

    Raises ValueError when under every layout a row runs past the file or the
    rows end before it.
    """
    return parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: read_counted_records(data, partial(_read_row, layout=layout), FILE_NAME)
    )
