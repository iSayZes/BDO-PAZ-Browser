# `panel_dialog_simple_all_2.luac`

## Purpose

The small dialog window, which also shows the remote quest list and the dialog
of a remote quest.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call                        | What the script does with it             | Format doc field                                                                    | Client |
| --------------------------- | ---------------------------------------- | ----------------------------------------------------------------------------------- | ------ |
| `questInfo:isRemoteQuest()` | A quest without it gets no remote dialog | [`remotequestlist.bss`](../bss/remotequestlist_bss.md) `quest_chain_id`, `quest_id`, and [`quest.dbss`](../dbss/quest_dbss.md) `is_remote_quest` | 3561 |

## Versions

Client 3412 ships a script of this name, and `remotequestlist.bss` first ships
on client 3561. The call above is that of client 3561.
