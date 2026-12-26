from __future__ import annotations

from typing import TypedDict


class NpcGiftFlatRecord(TypedDict):
    npc_id: int
    npc_name: str
    item_id: int
    item_name: str
    intimacy_min: int
    intimacy_max: int


class NpcGiftDataRecord(TypedDict):
    npc_id: int
    npc_name: str
    money_rate: int
    dialogue: str
    dialogue_source: str
