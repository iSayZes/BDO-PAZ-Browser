# `panel_personalicon_npcnavigation.luac`

## Purpose

The NPC search of the minimap icons: the NPCs of a region by role, with the
item each one leases and its cost in contribution points. Its `source` is
`script\widget\righttopicons\panel_personalicon_npcnavigation.lua`. The
bytes follow [`luascript_luac.md`](luascript_luac.md); on client 1784 the
script is 63,690 bytes.

## Calls Into Client Data

| Call                                                | What the script does with it                                                                  | Format doc field                                                  | Client |
| --------------------------------------------------- | --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- | ------ |
| `getNpcSpawnType(characterKeyRaw)`                  | Picks the role icon of an NPC                                                                 | [`npcsimply.bss`](../bss/npcsimply_bss.md) `kind`                 | 1784   |
| `npcData:getDialogIndex()`                          | Passed with the character key to find the NPC's lease                                         | [`npcsimply.bss`](../bss/npcsimply_bss.md) `dialog_index`         | 1784   |
| `getNpcItemKey(characterKeyRaw)`                    | Name, icon and description of the leased item                                                 | [`npcsimply.bss`](../bss/npcsimply_bss.md) `lease_item_id`        | 1784   |
| `isNeedAdditionalCondition(characterKeyRaw)`        | Whether the lease has a condition                                                             | [`npcsimply.bss`](../bss/npcsimply_bss.md) `has_lease_condition`  | 1784   |
| `getNpcNeedPoint(characterKeyRaw)`                  | Cost of the lease, shown after the item name                                                  | [`npcsimply.bss`](../bss/npcsimply_bss.md) `lease_cost`           | 1784   |
| `getNpcTerritoryKey(characterKeyRaw)`               | Passed to `ToClient_getExplorePointByTerritoryRaw`, whose points left are compared with the cost | [`npcsimply.bss`](../bss/npcsimply_bss.md) `territory_key`     | 1784   |

## Versions

Clients 435 to 1203 ship the script without `getNpcTerritoryKey`. Clients 1211
to 1950 call it, and client 1996 no longer has the script.
