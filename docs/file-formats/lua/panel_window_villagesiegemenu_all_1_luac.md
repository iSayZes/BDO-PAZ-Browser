# `panel_window_villagesiegemenu_all_1.luac`

## Purpose

The Node War menu: the map of the territory groups with their two
territory flags and icons, each group's participant limit per day and
stat limit, and the apply and cancel buttons. Its `source` is
`window\siege\panel_window_villagesiegemenu_all_1.lua`. The bytes follow
[`luascript_luac.md`](luascript_luac.md); on client 3537 the script is
86,073 bytes.

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `ToClient_GetSiegeTerritoryOptionStaticStatusWrapperByMinorSiegeTier(minorSiegeTier)` | Fetches the row of each tier from `__eMinorSiegeTierType_Tier1` to `_Count - 1` and draws tier N's two flags with `Static_Flag_N_1` and `Static_Flag_N_2`; a missing row fails an assert | [`siegeterritoryoptionstaticstatus.bss`](../bss/siegeterritoryoptionstaticstatus_bss.md) `minor_siege_tier` | 3537 |
| `ToClient_GetSiegeTerritoryOptionStaticStatusWrapper(groupNo)` | Fetches a row by group number for the icons and the apply buttons | [`siegeterritoryoptionstaticstatus.bss`](../bss/siegeterritoryoptionstaticstatus_bss.md) `unknown_50`? | 3537 |
| `siegeOptionStatic._groupNo` | Picks the row's `Static_Territory_<groupNo>` control and icon pair | [`siegeterritoryoptionstaticstatus.bss`](../bss/siegeterritoryoptionstaticstatus_bss.md) `unknown_50`? | 3537 |
| `getTerritoryKey1Raw()`, `getTerritoryKey2Raw()` | The flag texture and icon of each territory of the group | [`siegeterritoryoptionstaticstatus.bss`](../bss/siegeterritoryoptionstaticstatus_bss.md) `territory_key_1`, `territory_key_2` | 3537 |
| `getConsoleTerritoryKeyRaw()` | On console, hides the flag and icon of the other territory | [`siegeterritoryoptionstaticstatus.bss`](../bss/siegeterritoryoptionstaticstatus_bss.md) `console_territory_key` | 3537 |
| `getLimitMemberCount(day)` | The participant limit line `LUA_VILLAGESIEGE_MAXMEMBER` | [`siegeterritoryoptionstaticstatus.bss`](../bss/siegeterritoryoptionstaticstatus_bss.md) `limit_member_count_sunday` to `_friday` | 3537 |
| `_siegeMaxDDForUI`, `_siegeMaxPVForUI` | Added up for the AP+DP limit line `LUA_VILLAGESIEGE_LIMITVALUE` | [`siegeterritoryoptionstaticstatus.bss`](../bss/siegeterritoryoptionstaticstatus_bss.md) `unknown_14`, `unknown_18` | 3537 |
| `_territory1IconPos.x`, `.y`, `_territory2IconPos.x`, `.y` | `SetPosXY` of the two territory icons on the map | [`siegeterritoryoptionstaticstatus.bss`](../bss/siegeterritoryoptionstaticstatus_bss.md) `territory_1_icon_x` to `territory_2_icon_y` | 3537 |

## Enums Used

The globals `__eMinorSiegeTierType_Tier1`, `_Tier2` and `_Unlimited` select
the flag controls `Static_Flag_0_*`, `Static_Flag_1_*` and `Static_Flag_2_*`,
and the script asserts that `__eMinorSiegeTierType_Count` equals its three
icon pairs. `CppEnums.SiegeTerritoryName` names each territory under its
icon.

## Versions

Client 1784 does not ship the script; client 2709 does. Client 3537 adds
`ToClient_GetSiegeTerritoryOptionStaticStatusWrapperByMinorSiegeTier`, the
`__eMinorSiegeTierType_*` globals and `_groupNo`, and drops the
`_eTerritoryGroupType` table (`BEGINNER = 0`, `ADVANCED = 1`,
`INTERMEDIATE = 2`) by which the client 3482 script walked the rows. On the
same client `siegeterritoryoptionstaticstatus.bss` gains
`minor_siege_tier` (its Layout 3).

## Open Questions

### Whether `_groupNo` Is `unknown_50`

`unknown_50` equals the row index on every client checked from 2709 to
3537 (14 clients, listed in the table doc's u16 Block question).
`ToClient_GetSiegeTerritoryOptionStaticStatusWrapper(groupNo)` and
`_groupNo` could both use either the row index or that field.
