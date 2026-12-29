# `panel_widget_enemygauge_new.luac`

## Purpose

The target bar at the top of the screen: name, HP and type icon of the enemy
last hit. Its `source` is
`script\widget\enemygauge\panel_widget_enemygauge_new.lua`. The bytes follow
[`luascript_luac.md`](luascript_luac.md). On client 3561 the script is 37,637
bytes.

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `targetActor:isShowLevel()` | With `_ContentsGroup_CombatLevelRenew` on, puts `[Lv.N]` before the name | [`characterstatic.dbss`](../dbss/characterstatic_dbss.md) `unknown_contents_group_hashes_17`? | 3561 |
| `targetActorCharacterSS._isPowerUpInNight` | At 22, 0 and 1 o'clock in game, puts the effect `UI_Monster_Emergency` on the enemy type icon | [`characterstatic.dbss`](../dbss/characterstatic_dbss.md) `unknown_b8` or `unknown_b9`? | 3561 |

## Versions

`isShowLevel()` is in the scripts of clients 3464 and 3561 and in neither
client 1784 nor 3458. `_isPowerUpInNight` is in all four.

## Open Questions

### Which Byte Does `isShowLevel()` Read?

`unknown_contents_group_hashes_17` came with the same client. The
[in-game check](../dbss/characterstatic_dbss.md#in-game-checks) compares a
monster that has it set with one that does not.

### Which Byte Is `_isPowerUpInNight`?

Client 1784 has one byte for it, later clients have two in its place. See the
[Open Questions](../dbss/characterstatic_dbss.md#open-questions) of
`characterstatic.dbss`.
