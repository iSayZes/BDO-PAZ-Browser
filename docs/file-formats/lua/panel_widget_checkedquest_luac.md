# `panel_widget_checkedquest.luac`

## Purpose

The quest list at the side of the screen (`checkedQuestWidget`), and the path
guide a click on a quest starts.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `questInfo:getQuestPositionCount()`, `questInfo:getQuestPositionAt(i)` | Guides to the places of the quest. `_position` and `_radius` of each give the path and its weight in a random pick | [`quest.dbss`](../dbss/quest_dbss.md) `position_count`, `positions` | 3561 |
| `questInfo:getQuestPositionType()` | Picks which place the guide leads to when the quest has as many places as conditions | [`quest.dbss`](../dbss/quest_dbss.md) `quest_position_type` | 3561 |
| `questInfo:isRemoteQuest()` | Finds the topmost finished remote quest of the list | [`quest.dbss`](../dbss/quest_dbss.md) `is_remote_quest` | 3561 |

## Enums Used

`__eQuestPositionType_Random` leads to a random place whose condition is not met
yet. `__eQuestPositionType_InOrder` goes on to the next one with every start, and
`__eQuestPositionType_Unlock` always takes the first. With
`__eQuestPositionType_Count` a newly accepted quest starts no guide.

## Versions

Client 2089 already ships the script. `getQuestPositionType()` and the three
position types first appear on client 2352. Client 2347 has neither.
`isRemoteQuest()` is in the client 3561 script.

## Open Questions

### Numbers of the Position Types

The scripts name the types and give no number for them. `quest.dbss` holds `0`,
`1` and `2`.
