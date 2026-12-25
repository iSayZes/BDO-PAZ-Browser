"""`pet.dbss`, `petgrade.dbss` and their offset companions.

    pet.dbss: u32 count | count x (pet_id | header | icon path | 94-byte footer)
    header = pet_id | 30 bytes, the last 8 the length of the icon path

`pet_id` is a character key: a u32 from client 3561 on (Layout 2), a u16
before (Layout 1). Full layouts in docs/file-formats/dbss/pet_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import parse_bare_offset_rows, parse_bare_u32_offset_rows


_FILE_NAME = "pet.dbss"
# The header after pet_id: variant to unknown_06, then max_level to icon_path_len.
_PET_HEADER = struct.Struct("<BBBBBiiHBIHQ")
_PET_FOOTER_SIZE = 94
_PETGRADE_HEADER_SIZE = 4
_PETGRADE_RECORD_SIZE = 12


@dataclass(frozen=True)
class PetLayout:
    """One documented record. `number` is its Layout N in the doc."""

    number: int
    pet_id: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]

    @property
    def header_size(self) -> int:
        return self.pet_id.size + _PET_HEADER.size


# Newest first.
PET_LAYOUTS = (
    PetLayout(2, struct.Struct("<I"), (ClientRange(3561),)),
    PetLayout(1, struct.Struct("<H"), (ClientRange(1685, 3537),)),
)

# Each petgrade.dbss offset points past the record's 4-byte key prefix.
_PETGRADE_KEY_PREFIX_SIZE = 4


def parse_petoffset_records(data: bytes) -> list[dict]:
    """The offset rows; before client 3561 the u16 size and the zero u16 after it read as one u32."""
    return [
        {"pet_id": row.entry_id, "data_offset": row.offset, "data_size": row.size}
        for row in parse_bare_offset_rows(data)
    ]


def parse_petgrade_records(data: bytes) -> list[dict]:
    if len(data) < _PETGRADE_HEADER_SIZE:
        return []

    (count,) = struct.unpack_from("<I", data, 0)
    records: list[dict] = []

    for index in range(count):
        pos = _PETGRADE_HEADER_SIZE + index * _PETGRADE_RECORD_SIZE
        if pos + _PETGRADE_RECORD_SIZE > len(data):
            break

        key, unknown_02, key_dup, unknown_06, grade = struct.unpack_from("<HHHHI", data, pos)
        variant = key & 0xFF
        species = key >> 8
        records.append({
            "key": key,
            "variant": variant,
            "species": species,
            "key_dup": key_dup,
            "grade": grade,
            "unknown_02": unknown_02,
            "unknown_06": unknown_06,
        })

    return records


def parse_petgradeoffset_records(data: bytes) -> list[dict]:
    """The offset rows; the u16 key and the zero u16 after it read as one u32."""
    return [
        {
            "key": row.entry_id,
            "variant": row.entry_id & 0xFF,
            "species": row.entry_id >> 8,
            "data_offset": row.offset,
            "data_size": row.size,
            "record_start": row.offset - _PETGRADE_KEY_PREFIX_SIZE,
        }
        for row in parse_bare_u32_offset_rows(data)
    ]


def parse_petgrade_records_with_offsets(data: bytes, offset_data: bytes) -> list[dict]:
    records: list[dict] = []
    offsets = parse_petgradeoffset_records(offset_data)

    for row, offset_record in enumerate(offsets):
        record_start = offset_record["record_start"]
        data_offset = offset_record["data_offset"]
        data_size = offset_record["data_size"]
        if record_start < _PETGRADE_HEADER_SIZE or data_offset + data_size > len(data):
            raise ValueError(f"pet grade record {row} exceeds file size")

        key, unknown_02, key_dup, unknown_06, grade = struct.unpack_from("<HHHHI", data, record_start)
        variant = key & 0xFF
        species = key >> 8
        records.append({
            "key": key,
            "variant": variant,
            "species": species,
            "key_dup": key_dup,
            "grade": grade,
            "data_offset": data_offset,
            "data_size": data_size,
            "record_start": record_start,
            "offset_key": offset_record["key"],
            "key_match": key == key_dup == offset_record["key"],
            "unknown_02": unknown_02,
            "unknown_06": unknown_06,
        })

    return records


def build_petgrade_map(data: bytes | None) -> dict[tuple[int, int], int]:
    if data is None:
        return {}

    return {
        (record["species"], record["variant"]): record["grade"]
        for record in parse_petgrade_records(data)
    }


def _read_icon_path(block: bytes, start: int, icon_len: int) -> str:
    end = start + icon_len
    if end > len(block):
        raise ValueError("pet record icon path exceeds record size")
    return block[start:end].decode("ascii", errors="replace")


def _parse_pet_header(block: bytes, layout: PetLayout) -> dict:
    """The fields before the icon path; names follow the Pet_Table sheet (see the doc)."""
    (pet_id,) = layout.pet_id.unpack_from(block, 0)
    (
        variant, species, unknown_04, tier, unknown_06,
        max_level, max_hunger, exp_key, is_indexed, default_action_index, change_look_key, icon_path_len,
    ) = _PET_HEADER.unpack_from(block, layout.pet_id.size)
    return {
        "pet_id": pet_id,
        "pet_id_hex": f"0x{pet_id:04X}",
        "variant": variant,
        "species": species,
        "tier": tier,
        "max_level": max_level,
        "max_hunger": max_hunger,
        "exp_key": exp_key,
        "is_indexed": bool(is_indexed),
        "default_action_index": default_action_index,
        "change_look_key": change_look_key,
        "icon_path_len": icon_path_len,
        "unknown_04": unknown_04,
        "unknown_06": unknown_06,
    }


def _parse_pet_footer(footer: bytes) -> dict:
    """The 94 bytes after the icon path; names follow the Pet_Table sheet (see the doc)."""
    base_price, min_price, max_price, minest_percent, maxest_percent, skill_max_count = (
        struct.unpack_from("<qqqiiI", footer, 0x00)
    )
    acquire_type_id, base_skill_id = struct.unpack_from("<HH", footer, 0x24)
    pet_type, loot_skill_id, race_skill_id, unknown_57, is_joker_pet_use, pc_room_type = (
        struct.unpack_from("<BHHBBB", footer, 0x52)
    )
    return {
        "base_price_for_pet_market": base_price,
        "min_price_for_pet_market": min_price,
        "max_price_for_pet_market": max_price,
        "minest_percent_for_pet_market": minest_percent,
        "maxest_percent_for_pet_market": maxest_percent,
        "skill_max_count": skill_max_count,
        "acquire_type_id": acquire_type_id,
        "base_skill_id": base_skill_id,
        "action_rates": list(struct.unpack_from("<10i", footer, 0x2A)),
        "pet_type": pet_type,
        "loot_skill_id": loot_skill_id,
        "race_skill_id": race_skill_id,
        "unknown_57": unknown_57,
        "is_joker_pet_use": bool(is_joker_pet_use),
        "pc_room_type": pc_room_type,
    }


def _parse_pet_payload(
    row: int, offset_record: dict, block: bytes, grade_map: dict[tuple[int, int], int], layout: PetLayout
) -> dict:
    if len(block) < layout.header_size + _PET_FOOTER_SIZE:
        raise ValueError(f"pet record {row} is too small")

    header = _parse_pet_header(block, layout)
    icon_path_len = header["icon_path_len"]
    icon_path = _read_icon_path(block, layout.header_size, icon_path_len)
    footer_start = layout.header_size + icon_path_len
    footer_end = footer_start + _PET_FOOTER_SIZE
    if footer_end > len(block):
        raise ValueError(f"pet record {row} footer exceeds record size")

    return {
        "row": row,
        **header,
        "icon_path": icon_path,
        **_parse_pet_footer(block[footer_start:footer_end]),
        "grade": grade_map.get((header["species"], header["variant"])),
        "offset": offset_record["data_offset"],
        "size": offset_record["data_size"],
    }


def parse_pet_records(data: bytes, offset_data: bytes, grade_data: bytes | None = None) -> list[dict]:
    """Every pet by ID, read with the first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when none does.
    """
    return parse_with_layouts(
        PET_LAYOUTS, _FILE_NAME, lambda layout: _parse_pets(data, offset_data, grade_data, layout)
    )


def _parse_pets(data: bytes, offset_data: bytes, grade_data: bytes | None, layout: PetLayout) -> list[dict]:
    records: list[dict] = []
    offsets = parse_petoffset_records(offset_data)
    grade_map = build_petgrade_map(grade_data)

    for row, offset_record in enumerate(offsets):
        data_offset = offset_record["data_offset"]
        data_size = offset_record["data_size"]
        prefix_offset = data_offset - layout.pet_id.size
        if prefix_offset < 0 or data_offset + data_size > len(data):
            raise ValueError(f"pet record {row} exceeds file size")

        (prefix_pet_id,) = layout.pet_id.unpack_from(data, prefix_offset)
        block = data[data_offset:data_offset + data_size]
        record = _parse_pet_payload(row, offset_record, block, grade_map, layout)
        if prefix_pet_id != record["pet_id"]:
            raise ValueError(f"pet record {row} has key prefix {prefix_pet_id} and pet_id {record['pet_id']}")
        record["prefix_pet_id"] = prefix_pet_id
        record["pet_id_match"] = prefix_pet_id == record["pet_id"] == offset_record["pet_id"]
        records.append(record)

    return sorted(records, key=lambda record: record["pet_id"])
