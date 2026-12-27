"""`plantzone.dbss`: worker production zones, located through `plantzoneoffset.dbss`.

    u32 record_id | u8 plant_object_kind | u16 max_level | u8 is_random_recipe_level
    | u32 workable_count | u16 upgrade_resource | u8 work_ani_type
    | u16 productivity_upgrade_group_index | u16 luck_productivity_upgrade_group_index
    | u32 production_count | (u16 production_key | u16 max_capacity_level)[production_count]
    | u32 species_count | u8[species_count] worker_species

That is Layout 2 (client 2142 on). Layout 1 (clients 1261 to 2138) ends after
`max_capacity_level`, a 27-byte record with no species list. Nothing in the
file names its layout, so it is read with the first layout, in client order,
under which every record ends at its offset row's size. Layouts in
docs/file-formats/dbss/plantzone_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import parse_bare_u32_offset_rows

# plant_object_kind, max_level, is_random_recipe_level, workable_count, upgrade_resource
_ZONE_HEAD = struct.Struct("<BHBIH")
_ZONE_HEAD_FIELDS = (
    "plant_object_kind", "max_level", "is_random_recipe_level", "workable_count", "upgrade_resource",
)
# Record field offsets; the last five are unaligned.
_ZONE_HEAD_AT = 0x04
_WORK_ANI_TYPE = 0x0E
_PRODUCTION_COUNT = 0x13
_PRODUCTION_KEY = 0x17
_MAX_CAPACITY_LEVEL = 0x19
_SPECIES_COUNT = 0x1B
_SPECIES = 0x1F

FILE_NAME = "plantzone.dbss"


@dataclass(frozen=True)
class RecordLayout:
    """One documented Plant Zone Record shape. `number` is its Layout N in the doc."""

    number: int
    has_species: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2142 appended the worker species list.
LAYOUTS = (
    RecordLayout(2, has_species=True, clients=(ClientRange(2142),)),
    RecordLayout(1, has_species=False, clients=(ClientRange(1261, 2138),)),
)

# Every zone on clients 1784 and 3464 lists one production; the fixed offsets
# above assume it.
_PRODUCTIONS_PER_ZONE = 1


def parse_offset_records(data: bytes) -> list[dict]:
    """The offset rows; the u16 record ID and the zero u16 after it read as one u32."""
    return [
        {"record_id": row.entry_id, "data_offset": row.offset, "data_size": row.size}
        for row in parse_bare_u32_offset_rows(data)
    ]


def parse_plantzone_records(data: bytes, offset_data: bytes) -> list[dict]:
    """One zone per offset row, in offset-file order, read with the first
    layout (in client order) under which every record fits its row's size.

    `worker_species` is None under Layout 1, which has no species list.
    Raises ValueError, naming where each layout broke, when none fits: a row
    that points past the file, lists other than one production, or does not
    end at its row's size would misread every later field.
    """
    offsets = parse_offset_records(offset_data)
    return parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: [_read_record(data, off, layout) for off in offsets]
    )


def _read_record(data: bytes, off: dict, layout: RecordLayout) -> dict:
    """The zone `off` points at, under `layout`. Raises ValueError where the layout breaks."""
    start = off["data_offset"]
    size = off["data_size"]
    record_id = off["record_id"]
    fixed_size = _SPECIES if layout.has_species else _SPECIES_COUNT
    if start + size > len(data) or size < fixed_size:
        raise ValueError(f"plantzone record {record_id} runs past the end of plantzone.dbss")

    payload = data[start : start + size]
    production_count = struct.unpack_from("<I", payload, _PRODUCTION_COUNT)[0]
    if production_count != _PRODUCTIONS_PER_ZONE:
        raise ValueError(f"plantzone record {record_id} lists {production_count} productions, not 1")

    return {
        "record_id": struct.unpack_from("<I", payload, 0x00)[0],
        **dict(zip(_ZONE_HEAD_FIELDS, _ZONE_HEAD.unpack_from(payload, _ZONE_HEAD_AT), strict=True)),
        "work_ani_type": payload[_WORK_ANI_TYPE],
        "production_key": struct.unpack_from("<H", payload, _PRODUCTION_KEY)[0],
        "max_capacity_level": struct.unpack_from("<H", payload, _MAX_CAPACITY_LEVEL)[0],
        "worker_species": _worker_species(payload, record_id, layout),
        "data_size": size,
    }


def _worker_species(payload: bytes, record_id: int, layout: RecordLayout) -> list[int] | None:
    """The species list that ends the record, or None in a layout without one.

    Raises ValueError when the record does not end where the layout says.
    """
    if not layout.has_species:
        if len(payload) != _SPECIES_COUNT:
            raise ValueError(f"plantzone record {record_id} is {len(payload)} bytes, not {_SPECIES_COUNT}")
        return None
    species_count = struct.unpack_from("<I", payload, _SPECIES_COUNT)[0]
    if _SPECIES + species_count != len(payload):
        raise ValueError(f"plantzone record {record_id} lists {species_count} species in {len(payload)} bytes")
    return list(payload[_SPECIES:])
