"""NPC spawn points from `gamecommondata/regionclientdata_en_.xml`, for the `DIALOG_SPAWN`,
`KNOWLEDGE_QUEST_SPAWN` and `CHARACTER_SPAWN` lookup indexes.

The file lists every NPC spawn per region:
`<SpawnInfo key="50533" dialogIndex="1" position="{-440717,-5598.03,89556.6}" .../>`.
There is one copy per service, and the client reads its own one only (docs/file-formats/
other/regionclientdata_xml.md). The copies of the current services differ in a
few hundred spawns on client 3561, so the `_en_` one serves every client. It
holds NPCs only, no monsters.
"""

from __future__ import annotations

import re
from collections.abc import Set
from typing import NamedTuple

from _common.html import e, text_list_cell
from _common.lookup_index import IndexKind, lookup
from _common.quest.dialog_key import dialog_key, pabr_dialog_offset_rows
from _common.town import town_name
from _dbss.quest.indexes import hand_in_dialog_keys

_MAX_NPC_ID = 0xFFFF
_MAX_SHOWN_REGIONS = 3
_EMPTY = "-"
_SPAWN = re.compile(rb'<SpawnInfo key="(\d+)" dialogIndex="(\d+)" position="\{([^,}]+),[^,}]+,([^,}]+)\}"')
_REGION_OR_SPAWN = re.compile(
    rb'<RegionInfo Key="(\d+)">|<SpawnInfo key="(\d+)" dialogIndex="[^"]*" position="\{([^,}]+),[^,}]+,([^,}]+)\}"'
)


class CharacterSpawns(NamedTuple):
    """Where a character stands: its regions in file order, its number of spawns and the first one's x and z."""

    region_keys: tuple[int, ...]
    spawn_count: int
    x: int
    z: int


def build_character_spawn_index(xml: bytes) -> dict[int, tuple[int, ...]]:
    """Character ID -> `(count, x, z, region key, ...)`: its spawns, the first one in whole world cm and its regions."""
    regions: dict[int, dict[int, None]] = {}
    counts: dict[int, int] = {}
    first: dict[int, tuple[int, int]] = {}
    region_key = 0
    for region, character, x, z in _REGION_OR_SPAWN.findall(xml):
        if region:
            region_key = int(region)
            continue
        character_id = int(character)
        counts[character_id] = counts.get(character_id, 0) + 1
        regions.setdefault(character_id, {})[region_key] = None
        if character_id not in first:
            first[character_id] = (round(float(x)), round(float(z)))
    return {character_id: (count, *first[character_id], *regions[character_id]) for character_id, count in counts.items()}


def character_spawns(character_id: int) -> CharacterSpawns | None:
    """The spawns of a character from the `CHARACTER_SPAWN` index, None when it has none."""
    found = lookup(IndexKind.CHARACTER_SPAWN, character_id)
    if not isinstance(found, tuple):
        return None
    count, x, z, *region_keys = found
    return CharacterSpawns(tuple(region_keys), count, x, z)


def spawn_fields(character_id: int) -> dict:
    """The record fields the NPC tables show of a character's spawns; None without one, so it sorts last."""
    spawns = character_spawns(character_id)
    if spawns is None:
        return {"spawn_regions": None, "_spawn_regions": [], "spawn_count": None, "spawn_x": None, "spawn_z": None}
    names = list(dict.fromkeys(town_name(key) or str(key) for key in spawns.region_keys))
    return {
        "spawn_regions": ", ".join(names),
        "_spawn_regions": names,
        "spawn_count": spawns.spawn_count,
        "spawn_x": spawns.x,
        "spawn_z": spawns.z,
    }


def spawn_cells(record: dict) -> list[str]:
    """The Spawn Regions and Spawns cells of a record with `spawn_fields()`; a character can stand in hundreds of regions."""
    return [
        text_list_cell(record["_spawn_regions"], _MAX_SHOWN_REGIONS) or _EMPTY,
        e(_EMPTY if record["spawn_count"] is None else record["spawn_count"]),
    ]


def build_dialog_spawn_index(xml: bytes, dialog_offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Dialog key -> flat `(x, z, ...)` of the NPC's spawns with that dialog, in whole world cm.

    Spawns without a dialog (birds, hares, passers-by) are left out.
    """
    return _spawns_of({row.entry_id for row in pabr_dialog_offset_rows(dialog_offset_data)[1]}, xml)


def build_knowledge_quest_spawn_index(xml: bytes, quest_data: bytes) -> dict[int, tuple[int, ...]]:
    """The same for the NPCs that take a quest which gives a knowledge card.

    Some of their dialogs are not in `detail_dialog.dbss`, such as the Memory
    Fragment of "[Calpheon] The Final Battle" (NPC 59725, dialog 519), so
    `DIALOG_SPAWN` lacks them.
    """
    return _spawns_of(hand_in_dialog_keys(quest_data), xml)


def _spawns_of(dialogs: Set[int], xml: bytes) -> dict[int, tuple[int, ...]]:
    spots: dict[int, dict[tuple[int, int], None]] = {}
    for npc_id, dialog_index, x, z in _SPAWN.findall(xml):
        if int(npc_id) > _MAX_NPC_ID:
            continue
        key = dialog_key(int(npc_id), int(dialog_index))
        if key in dialogs:
            spots.setdefault(key, {})[(round(float(x)), round(float(z)))] = None
    return {key: tuple(axis for spot in found for axis in spot) for key, found in spots.items()}
