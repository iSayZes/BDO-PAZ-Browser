# `global_define_cpp_enum.luac`

## Purpose

Defines the `CppEnums` tables, which give the client's C++ enums their names in
Lua. It drives no window. Its `source` is
`script\include\global_define_cpp_enum.lua`. The bytes follow
[`luascript_luac.md`](luascript_luac.md). On client 3561 the script is 175,527
bytes.

## Calls Into Client Data

The script calls nothing. Its tables name the values of these fields:

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `CppEnums.ServantType` | Sets `Type_Vehicle` 0, `Type_Ship` 1, `Type_Pet` 2, `Type_CampingTent` 3, `Type_OceanTent` 4, `Type_Count` 5 | [`characterstatic.dbss`](../dbss/characterstatic_dbss.md#bytes-derived-from-vehicle_type) `servant_type` | 1784 |
| `CppEnums.MiniGameType` | Sets `MiniGameType_0` 0 to `MiniGameType_20` 20 | [`characterstatic.dbss`](../dbss/characterstatic_dbss.md#read-by-the-game-code) and [`charactersimply.bss`](../bss/charactersimply_bss.md) `mini_game_type`, `21` for none | 1784, 3561 |

## Versions

`CppEnums.ServantType` is in the client 1784 script and gone from the client
3561 one, where other scripts compare against constants such as
`__eServantTypeFlyingVehicle`. `CppEnums.MiniGameType` is the same on both.
