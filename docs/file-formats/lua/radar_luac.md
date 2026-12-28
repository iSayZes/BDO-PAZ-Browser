# `radar.luac`

## Purpose

The minimap, with its quest, NPC and monster icons.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `progressQuest:isHardCoreQuest()` | Hides the icon of a quest without it while `ToClient_HardCoreChannelWithContensOption()` returns true | [`quest.dbss`](../dbss/quest_dbss.md) `is_hard_core_quest` | 3561 |

## Versions

Client 2089 already ships the script. The client 2794 script has no
`isHardCoreQuest()`, though `is_hard_core_quest` is first stored on that client.
The call above is that of client 3561.
