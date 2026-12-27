"""NPC spawn points from `gamecommondata/regionclientdata_en_.xml`, for the `DIALOG_SPAWN` lookup index.

The file lists every NPC spawn per region:
`<SpawnInfo key="50533" dialogIndex="1" position="{-440717,-5598.03,89556.6}" .../>`.
There is one copy per service. The copies of the current services differ in a
few hundred spawns on client 3561, so the `_en_` one serves every client. It
holds NPCs only, no monsters.
"""

from __future__ import annotations

import re

from _common.quest.dialog_key import dialog_key, pabr_dialog_offset_rows

_MAX_NPC_ID = 0xFFFF
_SPAWN = re.compile(rb'<SpawnInfo key="(\d+)" dialogIndex="(\d+)" position="\{([^,}]+),[^,}]+,([^,}]+)\}"')


def build_dialog_spawn_index(xml: bytes, dialog_offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Dialog key -> flat `(x, z, ...)` of the NPC's spawns with that dialog, in whole world cm.

    Spawns without a dialog (birds, hares, passers-by) are left out.
    """
    dialogs = {row.entry_id for row in pabr_dialog_offset_rows(dialog_offset_data)[1]}
    spots: dict[int, dict[tuple[int, int], None]] = {}
    for npc_id, dialog_index, x, z in _SPAWN.findall(xml):
        if int(npc_id) > _MAX_NPC_ID:
            continue
        key = dialog_key(int(npc_id), int(dialog_index))
        if key in dialogs:
            spots.setdefault(key, {})[(round(float(x)), round(float(z)))] = None
    return {key: tuple(axis for spot in found for axis in spot) for key, found in spots.items()}
