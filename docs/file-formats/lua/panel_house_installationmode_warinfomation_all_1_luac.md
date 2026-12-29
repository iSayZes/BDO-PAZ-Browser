# `panel_house_installationmode_warinfomation_all_1.luac`

## Purpose

The siege object list shown while a guild places objects in its tent: per
object its name, the number placed, the maximum, the space it takes up and the
resources it costs, then the space left in the tent. The bytes follow
[`luascript_luac.md`](luascript_luac.md). On client 3561 the script is
23,367 bytes.

## Calls Into Client Data

The script reads two `characterobject.dbss` records: the tent, and the object
of each list row, which `ToClient_getObjectStaticStatusByObjectKindbyIndex`
returns.

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `getObjectKind()` | The object kind of the list row, passed to the two count calls | [`characterobject.dbss`](../dbss/characterobject_dbss.md) `object_kind` | 3561 |
| `getMaxCountByObjectKind(objectKind, regionKey)` | On the tent, the maximum of that kind. `regionKey` is `getBuildingRegionKey()` of the tent | [`characterobject.dbss`](../dbss/characterobject_dbss.md) `siege_object_max_counts` | 3561 |
| `getInnerObjectSize()` | On the object, the space it takes up. On the tent, the total space, from which the script subtracts size times count of every placed object | [`characterobject.dbss`](../dbss/characterobject_dbss.md) `installation_max_count` | 3561 |
| `getSiegeResource()` | On the object, the resources it costs | [`characterobject.dbss`](../dbss/characterobject_dbss.md) `siege_resources` | 3561 |

## Enums Used

None for client data. The list walks the indexes from `0` to
`ToClient_getSiegeObjectKindCount() - 1`.

## Versions

Clients 1784, 2243 and 3062 call `getMaxCountByObjectKind(objectKind)` without a
region. Clients 3303, 3482, 3537 and 3561 pass the region key as well. The
`characterobject.dbss` layouts split the same way: Layout 1 (to client 2243) has
one maximum per kind, Layout 2 (from client 3302) has two.

## Open Questions

Which of the two maximums a region key selects is open, since the choice is made
in the game code behind `getMaxCountByObjectKind`.
