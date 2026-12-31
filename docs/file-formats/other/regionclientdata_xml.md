# `regionclientdata*.xml` Region Spawn Format

## Purpose

The NPCs the client places itself, per region: character ID, position, first dialog and the hours the NPC is there. The files are XML text in `gamecommondata/`. On client 3561, `regionclientdata_en_.xml` holds 129,740 spawns of 4,522 characters in 1,337 regions. It has no monster spawns.

The client builds [`npcsimply.bss`](../bss/npcsimply_bss.md#dialog-index) from this file (checked in the game code of client 1784), and all 2,239 NPCs of that table have a spawn in the `_en_` copy (client 3561).

## Companion Files

None to read the file. The region key is a [`regioninfo.bss`](../bss/regioninfo_bss.md) key, named by LOC type `17`. The character ID is a [`characterstatic.dbss`](../dbss/characterstatic_dbss.md) key, named by LOC type `6`.

## Copies per Service

The client reads one copy, `regionclientdata_<code>_.xml`, with the code of its service type (checked in the game code of client 1784). It does not merge copies: neither `regionclientdata.xml` nor `_na_` is read on top of or below `_en_`.

| Code | In the game code of client 1784 | First client |
| ---- | ------- | ------------ |
| none | Every service type without a code | 435 |
| `dv` | Service type of the same code | 508 |
| `en` | Both North America service types | 508 |
| `jp`, `ru`, `sa`, `tr`, `tw` | Service types of the same codes | 508 |
| `ch`, `kr` | Service types of the same codes | 517 |
| `na`, `th` | `th` is a service type, `na` is not | 526 |
| `id` | Service type of the same code | 542 |
| `xb` | Service type of the same code | 678 |
| `gt` | Service type of the same code | 805 |
| `ps` | Service type of the same code | 911 |
| `lv` | Service type of the same code | 1114 |
| `cs` | Service type of the same code | 1246 |
| `asia` | Not there, the copy is newer | 2196 |

First client is the oldest of the clients I have that ships the copy. The code of client 1784 also knows `XX`, `FPS` and `SH`, for which no copy ships.

Some copies no longer change. `regionclientdata.xml` has the same 51,272 spawns on clients 508 to 3561, and `_na_` the same 60,962 on clients 1000, 1784 and 2583.

## File Layout

Text with CRLF line endings, no `<?xml ?>` declaration and no root element: the `<RegionInfo>` elements follow each other. A strict XML parser stops after the first one unless the text is wrapped in a root element. The attributes are the same on clients 435, 508, 1000, 1784, 2583 and 3561, except `hardCoreNpc`, which clients 435 to 2583 do not have.

```xml
<RegionInfo Key="4">
	<SpawnInfo key="30159" dialogIndex="0" position="{-30000,-4000,50000}" isUseCustomSpawnTimeData="False" spawnStartHourFromSpawn="-1" spawnEndHourFromSpawn="-1"/>
</RegionInfo>
```

The values in the example are made up.

### RegionInfo

| Attribute | Description |
| --------- | ----------- |
| `Key` | Region key. Each region is in the file once, with at least one spawn |

### SpawnInfo

| Attribute | Description |
| --------- | ----------- |
| `key` | Character ID |
| `dialogIndex` | Dialog number of this spawn: `dialogIndex << 16 \| key` is the [`base_dialog.dbss`](../dbss/base_dialog_dbss.md) key. 755 characters have spawns with different numbers (client 3561) |
| `position` | `{x,y,z}` in world centimetres, `y` is the height. Six digits at most, so values above 1,000,000 are in steps of 10 cm (`1.17546e+06`) |
| `isUseCustomSpawnTimeData` | `True` on a spawn with its own hours |
| `spawnStartHourFromSpawn`, `spawnEndHourFromSpawn` | The hours the NPC is there from and to, `-1` for none. The end can be past midnight (`22` to `2`) |
| `hardCoreNpc` | `True` on 22 spawns of clients 3458 to 3561, absent on every other spawn |

Spawn hours on client 3561 (`_en_`): 129,608 spawns have none, 119 have their own, and 13 have `isUseCustomSpawnTimeData` `True` with both hours `-1`.

| Hours | Spawns (client 3561) |
| ----- | -----: |
| 2 to 22 | 60 |
| 22 to 2 | 33 |
| 5 to 22 | 9 |
| 23 to 1 | 7 |
| 21 to 23 | 6 |
| 21 to 22 | 3 |
| 20 to 2 | 1 |

## Structured Export

`browser.py --records regionclientdata_en_.xml --json` gives one record per spawn, in file order. An hour of `-1` is `null` there. `x`, `y` and `z` keep the file's decimals, which the table rounds.

## Where the App Uses It

- `npcsimply.bss` and `characterspawntype.dbss` show the regions a character stands in and its number of spawns.
- The Knowledge view places cards at the spawns of the NPCs that give them.

Both read the `_en_` copy on every service.

## Open Questions

### Base File

Whether a live service still reads `regionclientdata.xml`. It has not changed since client 508.

### Spawn Hours

Whether the hours are in-game time, and what `isUseCustomSpawnTimeData` does on the 13 spawns without hours.
