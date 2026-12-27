"""The documented layouts of pet.dbss and petgrade.dbss read back from small built files."""

from __future__ import annotations

import struct

import pytest

from .grade_parser import LAYOUTS, GradeLayout, parse_petgrade_records_with_offsets
from .parser import PET_LAYOUTS, PetLayout, parse_pet_records


_PET = 9101
_ICON = b"New_UI_Common_forLua\\Window\\Stable\\Pet\\Pet_Cat_0991.dds"
_SPECIES = 21
_VARIANT = 1
_TIER = 3
_BASE_SKILL = 18
_LOOT_SKILL = 11
_RACE_SKILL = 26
_COUNT_SIZE = 4
_BONE_SCALE = 1.5


def _payload(layout: PetLayout) -> bytes:
    return (
        layout.pet_id.pack(_PET)
        + struct.pack("<5B", _VARIANT, _SPECIES, 0, _TIER, 1)
        + struct.pack("<iiHBIH", 10, 400, 4, 0, 1, 0)
        + struct.pack("<Q", len(_ICON))
        + _ICON
        + struct.pack("<qqqiiI", 30_000, 15_000, 30_000, 500_000, 1_000_000, 2)
        + struct.pack("<HI", 301, _BASE_SKILL)
        + struct.pack("<10i", *[1_000_000] * 10)
        + struct.pack("<BHHBBB", 0, _LOOT_SKILL, _RACE_SKILL, 0, 1, 0)
        + (struct.pack("<f", _BONE_SCALE) if layout.has_bone_scale else b"")
    )


@pytest.mark.parametrize("layout", PET_LAYOUTS, ids=lambda layout: f"layout {layout.number}")
def test_every_pet_layout_is_read_back(layout: PetLayout) -> None:
    payload = _payload(layout)
    prefix = layout.pet_id.pack(_PET) if layout.has_key_prefix else b""
    data = struct.pack("<I", 1) + prefix + payload
    offsets = struct.pack("<I", 1) + layout.pet_id.pack(_PET) + struct.pack("<II", _COUNT_SIZE + len(prefix), len(payload))

    (record,) = parse_pet_records(data, offsets)

    assert (record["pet_id"], record["species"], record["tier"]) == (_PET, _SPECIES, _TIER)
    assert (record["base_skill_id"], record["loot_skill_id"], record["race_skill_id"]) == (
        _BASE_SKILL, _LOOT_SKILL, _RACE_SKILL,
    )
    assert record["can_summon_several"] is False
    assert record["bone_scale"] == (_BONE_SCALE if layout.has_bone_scale else None)
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_pet_records(data + b"\x00", offsets)


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
def test_every_grade_layout_is_read_back(layout: GradeLayout) -> None:
    key = _SPECIES << 8 | _VARIANT
    row = struct.pack("<III", key, key, 4) if layout.has_key_dup else struct.pack("<II", key, 4)
    offset = _COUNT_SIZE + (4 if layout.has_key_dup else 0)

    (record,) = parse_petgrade_records_with_offsets(
        struct.pack("<I", 1) + row, struct.pack("<IIII", 1, key, offset, 8)
    )

    assert (record["species"], record["variant"], record["grade"]) == (_SPECIES, _VARIANT, 4)
    assert record["key_match"]
