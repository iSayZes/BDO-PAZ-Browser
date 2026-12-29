# `panel_dialog_simple_all_1.luac`

## Purpose

The controls and the opening of the small dialog window
(`PaGlobal_Dialog_Simple_All`), with the NPC portrait of a remote dialog.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call                   | What the script does with it | Format doc field | Client |
| ---------------------- | ---------------------------- | ---------------- | ------ |
| `Dialog_getPortrait()` | `updatePortrait` draws it as the NPC portrait with `ChangeTextureInfoTextureIDAsync`. It takes `Combine_Etc_DialogueNpc_01_04` for `nil`, and always `Combine_Etc_DialogueNpc_01_05` for the remote quest list | [`detail_dialog.dbss`](../dbss/detail_dialog_dbss.md) `portrait` | 3561 |

The portrait is drawn only while `_ContentsGroup_RemoteQuest` is on and
`ToClient_CheckRemoteQuestDialog()` returns true.

## Versions

Client 2089 already ships the script. The client 3537 script has no
`Dialog_getPortrait()`, the one of client 3561 has it, and `portrait` is first
stored on client 3561.
