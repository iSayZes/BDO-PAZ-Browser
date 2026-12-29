# `panel_window_characterstat_all.luac`

## Purpose

The tooltip with the full list of a character's combat stats. Its `source` is
`widget\tooltip\panel_window_characterstat_all.lua`. The bytes follow
[`luascript_luac.md`](luascript_luac.md). On client 3561 the script is
31,450 bytes.

## Calls Into Client Data

`dpOffence` is `ToClient_getAttackDisplayOffence(skillType, true)` (AP) and
`dpDefence` is `ToClient_getAttackDisplayDefence(skillType, true)` (DP).

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `ToClient_getRebootBonusDDFromStat(dpOffence)` | Prints the AP bonus in use | [`gameoption.bss`](../bss/gameoption_bss.md) `reboot_bonus_dd_from_stat` | 3561 |
| `ToClient_getRebootBonusMonDDFromStat(dpOffence)` | Prints the AP bonus against monsters | [`gameoption.bss`](../bss/gameoption_bss.md) `reboot_bonus_mon_dd_from_stat` | 3561 |
| `ToClient_getRebootBonusPVFromStat(dpDefence)` | Prints the damage reduction bonus | [`gameoption.bss`](../bss/gameoption_bss.md) `reboot_bonus_pv_from_stat` | 3561 |
| `ToClient_getRebootBonusMonPVFromStat(dpDefence)` | Prints the damage reduction bonus against monsters | [`gameoption.bss`](../bss/gameoption_bss.md) `unknown_5e85` or `unknown_7dc5` | 3561 |
| `ToClient_getRebootBonusDamageResistance(dpDefence)` | Prints the damage reduction rate, divided by `CppDefine.e1Percent` | [`gameoption.bss`](../bss/gameoption_bss.md) `reboot_bonus_damage_resistance` | 3561 |

## Versions

Of the clients I read, 2942 and 2951 do not have the calls, client 2959 has the
first two and clients 2970, 2978 and 3561 have all five.

## Open Questions

Which of the two arrays that are `0` belongs to
`ToClient_getRebootBonusMonPVFromStat`.
