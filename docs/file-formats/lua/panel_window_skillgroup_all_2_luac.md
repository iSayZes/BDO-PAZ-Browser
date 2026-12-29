# `panel_window_skillgroup_all_2.luac`

## Purpose

Helper functions of the skill window that the client ships as
`panel_window_skillgroup_all`, in `luacscript/x64/window/skill/`.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `ToClient_IsActiveItemSkill(skillKey)` | `PaGlobalFunc_SkillGroup_All_IsActiveItemSkill` returns it, and `panel_window_skillgroup_all_1.luac` keeps the result as `_isActiveItemSkill` on each skill | [`skill.dbss`](../dbss/skill_dbss.md) `is_active_item_skill` | 3561 |
| `ToClient_IsActiveItemLearnSkillAutoLearn(skillKey)` | When it is true the same function returns false without asking `ToClient_IsActiveItemSkill` | `skill.dbss` `unknown_end`? | 3561 |

The field of the first call follows from the name and the data: the flag is
set on exactly the skills of
[`enchantactiveskillitem.bss`](../bss/enchantactiveskillitem_bss.md), which
the window lists as active item skills.

## Versions

Client 3125 is the first of my clients that ships the script. Client 3118 does
not have it. Both calls are in the scripts of clients 3482 and 3561.

## Open Questions

### Which Byte Does `ToClient_IsActiveItemLearnSkillAutoLearn` Read?

`unknown_end` of `skill.dbss` follows `is_active_item_skill` and
`unknown_0c` ends each row of `enchantactiveskillitem.bss`. Both are `0` on
every record, so the values cannot tell. The call could also read the
player's learned skills instead of a table.
