"""`pet.dbss` and `petoffset.dbss`: one record per pet.

    u32 count | count x (pet_id | header | icon path | footer)
    header = pet_id | 30 bytes, the last 8 the length of the icon path
    footer = 90 bytes | f32 bone_scale

`pet_id` is a character key: a u32 from client 3561 on (Layout 4), a u16
before (Layout 3). Layout 2 (clients 1346 to 1680) has no `bone_scale`, and
Layout 1 (clients 1261 to 1341) no `pet_id` in front of the header either.
Full layouts in docs/file-formats/dbss/pet_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, check_payloads_fill_file, parse_bare_offset_rows
from .grade_parser import build_petgrade_map


_FILE_NAME = "pet.dbss"
_COUNT_SIZE = 4
_U32_KEY = struct.Struct("<I")
_U16_KEY = struct.Struct("<H")
# The header after pet_id: variant to is_valid, then max_level to icon_path_len.
_PET_HEADER = struct.Struct("<BBBBBiiHBIHQ")
# The market fields to base_skill_id, the ten action rates, then pet_type to pc_room_type.
_PET_FOOTER = struct.Struct("<qqqiiIHI10iBHHBBB")
_ACTION_COUNT = 10
_BONE_SCALE = struct.Struct("<f")


@dataclass(frozen=True)
class PetLayout:
    """One documented record. `number` is its Layout N in the doc."""

    number: int
    pet_id: struct.Struct
    # A copy of pet_id sits in front of the payload.
    has_key_prefix: bool
    has_bone_scale: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]

    @property
    def prefix_size(self) -> int:
        return self.pet_id.size if self.has_key_prefix else 0

    @property
    def header_size(self) -> int:
        return self.pet_id.size + _PET_HEADER.size

    @property
    def footer_size(self) -> int:
        return _PET_FOOTER.size + (_BONE_SCALE.size if self.has_bone_scale else 0)


# Newest first.
PET_LAYOUTS = (
    PetLayout(4, _U32_KEY, True, True, (ClientRange(3561),)),
    PetLayout(3, _U16_KEY, True, True, (ClientRange(1685, 3537),)),
    PetLayout(2, _U16_KEY, True, False, (ClientRange(1346, 1680),)),
    PetLayout(1, _U16_KEY, False, False, (ClientRange(1261, 1341),)),
)


def parse_petoffset_records(data: bytes) -> list[dict]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return [
        {"pet_id": row.entry_id, "data_offset": row.offset, "data_size": row.size}
        for row in parse_bare_offset_rows(data)
    ]


def _parse_pet_header(block: bytes, layout: PetLayout) -> dict:
    """The fields before the icon path; names follow the Pet_Table sheet (see the doc)."""
    (pet_id,) = layout.pet_id.unpack_from(block, 0)
    (
        variant, species, padding_04, tier, is_valid,
        max_level, max_hunger, exp_key, is_indexed, default_action_index, change_look_key, icon_path_len,
    ) = _PET_HEADER.unpack_from(block, layout.pet_id.size)
    return {
        "pet_id": pet_id,
        "pet_id_hex": f"0x{pet_id:04X}",
        "variant": variant,
        "species": species,
        "padding_04": padding_04,
        "tier": tier,
        "is_valid": bool(is_valid),
        "max_level": max_level,
        "max_hunger": max_hunger,
        "exp_key": exp_key,
        "is_indexed": bool(is_indexed),
        "default_action_index": default_action_index,
        "change_look_key": change_look_key,
        "icon_path_len": icon_path_len,
    }


def _parse_pet_footer(footer: bytes, layout: PetLayout) -> dict:
    """The fields after the icon path; names follow the Pet_Table sheet (see the doc)."""
    (
        base_price, min_price, max_price, minest_percent, maxest_percent, skill_max_count,
        acquire_type_id, base_skill_id, *action_rates,
        pet_type, loot_skill_id, race_skill_id, can_summon_several, is_joker_pet_use, pc_room_type,
    ) = _PET_FOOTER.unpack_from(footer, 0)
    assert len(action_rates) == _ACTION_COUNT
    bone_scale = _BONE_SCALE.unpack_from(footer, _PET_FOOTER.size)[0] if layout.has_bone_scale else None
    return {
        "base_price_for_pet_market": base_price,
        "min_price_for_pet_market": min_price,
        "max_price_for_pet_market": max_price,
        "minest_percent_for_pet_market": minest_percent,
        "maxest_percent_for_pet_market": maxest_percent,
        "skill_max_count": skill_max_count,
        "acquire_type_id": acquire_type_id,
        "base_skill_id": base_skill_id,
        "action_rates": action_rates,
        "pet_type": pet_type,
        "loot_skill_id": loot_skill_id,
        "race_skill_id": race_skill_id,
        "can_summon_several": bool(can_summon_several),
        "is_joker_pet_use": bool(is_joker_pet_use),
        "pc_room_type": pc_room_type,
        "bone_scale": bone_scale,
    }


def _parse_pet_payload(
    row: int, offset_row: PabrOffsetRow, block: bytes, grade_map: dict[tuple[int, int], int], layout: PetLayout
) -> dict:
    if len(block) < layout.header_size + layout.footer_size:
        raise ValueError(f"pet record {row} is too small")

    header = _parse_pet_header(block, layout)
    footer_start = layout.header_size + header["icon_path_len"]
    if footer_start + layout.footer_size != len(block):
        raise ValueError(f"pet record {row} has {len(block)} bytes, its icon path needs {footer_start + layout.footer_size}")

    return {
        "row": row,
        **header,
        "icon_path": block[layout.header_size:footer_start].decode("ascii", errors="replace"),
        **_parse_pet_footer(block[footer_start:], layout),
        "grade": grade_map.get((header["species"], header["variant"])),
        "offset": offset_row.offset,
        "size": offset_row.size,
    }


def parse_pet_records(data: bytes, offset_data: bytes, grade_data: bytes | None = None) -> list[dict]:
    """Every pet by ID, read with the first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when none does.
    """
    rows = parse_bare_offset_rows(offset_data)
    grade_map = build_petgrade_map(grade_data)
    records = parse_with_layouts(PET_LAYOUTS, _FILE_NAME, lambda layout: _parse_pets(data, rows, grade_map, layout))
    return sorted(records, key=lambda record: record["pet_id"])


def _parse_pets(
    data: bytes, rows: list[PabrOffsetRow], grade_map: dict[tuple[int, int], int], layout: PetLayout
) -> list[dict]:
    check_payloads_fill_file(rows, data, _FILE_NAME, header_size=_COUNT_SIZE, prefix_size=layout.prefix_size)
    records: list[dict] = []
    for row, offset_row in enumerate(rows):
        prefix_offset = offset_row.offset - layout.prefix_size
        if prefix_offset < _COUNT_SIZE or offset_row.offset + offset_row.size > len(data):
            raise ValueError(f"pet record {row} exceeds file size")

        # Without a key prefix this reads pet_id itself.
        (prefix_pet_id,) = layout.pet_id.unpack_from(data, prefix_offset)
        block = data[offset_row.offset : offset_row.offset + offset_row.size]
        record = _parse_pet_payload(row, offset_row, block, grade_map, layout)
        if prefix_pet_id != record["pet_id"]:
            raise ValueError(f"pet record {row} has key prefix {prefix_pet_id} and pet_id {record['pet_id']}")
        records.append({
            **record,
            "prefix_pet_id": prefix_pet_id if layout.has_key_prefix else None,
            "pet_id_match": record["pet_id"] == offset_row.entry_id,
        })
    return records
