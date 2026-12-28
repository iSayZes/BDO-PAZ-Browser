# `panel_window_statdetail_all_1.luac`

## Purpose

The detail list of the character window: attack, defence and resistance stats
with their titles. Its `source` is
`window\characterinfo\newui\panel_window_statdetail_all_1.lua`. The bytes follow
[`luascript_luac.md`](luascript_luac.md). On client 3561 the script is
18,858 bytes.

## Calls Into Client Data

Both calls only run when `_ContentsGroup_CombatLevelRenew` is open.

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `ToClient_getHighLevelMonsterDDBonus()` | Takes it off `ToClient_getMonsterDDWithBonus()` before it shows the additional AP against monsters | [`gameoption.bss`](../bss/gameoption_bss.md) `unknown_lists`? | 3561 |
| `ToClient_getHighLevelMonsterPvBonus()` | Takes it off `ToClient_getMonsterPvWithBonus()` before it shows the damage reduction against monsters | [`gameoption.bss`](../bss/gameoption_bss.md) `unknown_lists`? | 3561 |

## Versions

I read the script of client 3561 only.

## Open Questions

Whether the two bonuses are the first two lists of `unknown_lists`. Both lists
go from `3` at level `70` to `18` at level `75` (client 3561), so the file does
not tell them apart.
