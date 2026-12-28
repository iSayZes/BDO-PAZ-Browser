"""`characterobject.dbss` records, located through `characterobjectoffset.dbss`.

Every object kind has the same record, which opens with

    character_id | u8 object_kind | u8 x3 | model_path

`character_id` is a u32 in Layout 4 (client 3561 on) and a u16 before it.
Only this prefix is parsed here. The icon path follows strings and hulls of
variable size, so the icon index scans for it instead of walking the record: the scan
also drops the stray `?` three stored paths end with. Full layout in
docs/file-formats/dbss/characterobject_dbss.md; test_record_walk.py walks it.

Unlike `itemenchant.dbss`, blocks are not stored in key order, so offsets jump
around the file and a contiguity check on consecutive rows fails.
"""

from __future__ import annotations

import re
import struct
from dataclasses import dataclass

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_pabr_offset_rows
from _common.prefixed_string import read_prefixed_at
from _common.ui_texture import UI_TEXTURE_ICON_ROOT, UI_TEXTURE_ROOT


# Most stored paths start at "Icon/", so they hang off ui_texture. About 200
# start one level lower at "New_Icon/", which lives under ui_texture/icon/.
_NEW_ICON_PREFIX = "new_icon/"

# The optional "New_" keeps a "New_Icon/..." path whole; without it the match
# starts at the inner "Icon/" and drops a folder level.
_ICON_RE = re.compile(rb"(?i)(?:new_)?icon/[ -~]{3,120}?\.(?:dds|png)")

# gc::ObjectKind member names of the 2016 client (ObjectKind_ prefix dropped).
# Kinds 10 and up came later: names from the client's Lua getters (isHealingTower),
# 30 to 33 and 35 from the server sheet columns SiegeObjectType_*. Kind 37 has no name.
OBJECT_KIND_NAMES: tuple[str, ...] = (
    "PersonalTent", "FixedHouse", "Installation", "Barricade", "KingTent",
    "InnRoom", "LordTent", "Trap", "VillageTent", "Villa",
    "HealingTower", "Observatory", "ElephantBarn", "RepairingTower", "MineFactory",
    "BombFactory", "TankFactory", "CatapultFactory", "FlameFactory", "Distributor",
    "BarricadeGate", "WoodenFenceBase", "DefenceTower", "SiegeTower", "LargeSiegeTower",
    "AdvancedBase", "AdvancedBaseTower", "SavageDefenceObject", "SavageDefenceObject", "BallistaFactory",
    "ResourceFactory", "PlayerUpgradeBuilding", "SiegeSkillBuilding", "OgreBuilding", "WoodenFenceBaseShy",
    "AutoFlameBuilding", "MansionLand",
)

FILE_NAME = "characterobject.dbss"

# Layouts 3, 2 and 1 share the record prefix, so the u16 one covers their clients.
LAYOUTS = character_key_layouts(4, first_client=1762)

# object_kind and model_path, from the end of character_id.
_KIND = 0x00
_MODEL_PATH = 0x04


@dataclass(frozen=True)
class CharacterObjectRecord:
    character_id: int
    object_kind: int
    model_path: str


def parse_characterobject_records(
    data: bytes,
    rows: list[PabrOffsetRow],
) -> list[CharacterObjectRecord]:
    """Parse every record prefix, in offset-table order.

    Raises ValueError when in neither key width every row stays in the file and
    its record opens with the row's own ID, since the prefix would then be misread.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: [_parse_record(data, row, struct.Struct(f"<{layout.code}")) for row in rows],
    )


def _parse_record(data: bytes, row: PabrOffsetRow, key: struct.Struct) -> CharacterObjectRecord:
    start = row.offset
    end = start + row.size
    if end > len(data):
        raise ValueError(f"character {row.entry_id} runs past the end of {FILE_NAME}")

    (character_id,) = key.unpack_from(data, start)
    if character_id != row.entry_id:
        raise ValueError(
            f"record at 0x{start:X} holds character {character_id}, "
            f"but the offset table says {row.entry_id}"
        )

    prefix = start + key.size
    model_path, _ = read_prefixed_at(data, prefix + _MODEL_PATH, end, wide=False)
    return CharacterObjectRecord(
        character_id=character_id,
        object_kind=data[prefix + _KIND],
        model_path=model_path,
    )


def build_character_icon_index(data: bytes, offset_data: bytes) -> dict[int, str]:
    """Map character ID to icon path."""
    icons: dict[int, str] = {}

    for row in parse_pabr_offset_rows(offset_data):
        start = row.offset
        end = start + row.size
        if end > len(data):
            continue

        match = _ICON_RE.search(data, start, end)
        if match:
            icons[row.entry_id] = _icon_paz_path(match.group())

    return icons


def _icon_paz_path(stored: bytes) -> str:
    """PAZ path for a stored icon path."""
    path = stored.decode("ascii").lower()
    root = UI_TEXTURE_ICON_ROOT if path.startswith(_NEW_ICON_PREFIX) else UI_TEXTURE_ROOT
    return f"{root}{path}"
