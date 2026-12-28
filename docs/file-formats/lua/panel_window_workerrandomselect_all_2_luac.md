# `panel_window_workerrandomselect_all_2.luac`

## Purpose

The buttons of the worker hiring window: rolling a worker, hiring it and picking
the town to hire in.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `ToClient_GetPlantWorkerSelectStaticStatus(regionKeyRaw, characterKey)` | Gets the hiring entry of the rolled worker in the picked town, and stops without one | [`plantworkerselect.bss`](../bss/plantworkerselect_bss.md) `selection_id`, `worker_id` | 3561 |
| `getPrice()` of that entry | Shows it as silver and compares it with the 64-bit `getMoney_s64()` of the player before hiring | [`plantworkerselect.bss`](../bss/plantworkerselect_bss.md) `hire_cost` | 3561 |

## Versions

Clients 2243 to 2774 have the script without `ToClient_GetPlantWorkerSelectStaticStatus`
(checked on 2243, 2276, 2324, 2553 and 2774). The call is there on client 2783, the
first with `plantworkerselect.bss`, and on 3012, 3229 and 3561.
