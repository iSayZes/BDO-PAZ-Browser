# `global_contentsoptions.luac`

## Purpose

Asks the client once for each contents group the UI scripts depend on and keeps
the answer in a `_ContentsGroup_<Name>` global. The bytes follow
[`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `ToClient_IsContentsGroupOpen("1300")` | Sets `_ContentsGroup_BlackStarWeapon` | [`itemimprovement.dbss`](../dbss/itemimprovement_dbss.md) `contents_group_keys`, [`contentsgroupoptionstaticstatusmanager.bss`](../bss/contentsgroupoptionstaticstatusmanager_bss.md) | 3537 |

## Versions

The script first ships on client 2872. Client 2863 does not have it.
