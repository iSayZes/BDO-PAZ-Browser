# `panel_window_familyworkmanufacture_all_2.luac`

## Purpose

The material window of the processing works.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call                                                           | What the script does with it                   | Format doc field                                                            | Client |
| -------------------------------------------------------------- | ---------------------------------------------- | --------------------------------------------------------------------------- | ------ |
| `ToClient_GetManufacturFamilyWorkWaypointKey(workType, place)` | The node whose storage the materials come from | [`familyworkoption.bss`](../bss/familyworkoption_bss.md) `storage_node_key` | 3561 |

## Enums Used

`__eFamilyWorkType_Manufacture_Shake`, `_Grinding`, `_Firewood`, `_Dry`,
`_Thinning` and `_Heating`, the six processing works.

## Versions

Client 3537 ships the script first, with the first `familyworkoption.bss`.
