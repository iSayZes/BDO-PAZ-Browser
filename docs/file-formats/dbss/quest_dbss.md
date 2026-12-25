# `quest.dbss` Format

## Purpose

Quest definition table. Each record stores the quest's accept and completion scripts, Korean objective text, a quest category, the packed quest ID, two counted lists of 178-byte reward entries (the base rewards, among them permanent Family stats, and the rewards the player picks one of), rich text payloads, the quest icon path, and a trailing ID echo.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients      | File         | Bytes      | Records                                                                     | Row bytes |
| ------ | ------------ | ------------ | ---------- | --------------------------------------------------------------------------- | --------- |
| 1      | 1717 to 2000 | `quest.dbss` | 27,738,057 | 36,318 Reward Entry, 14,254 Record, 15,062 Position, 51 Link, 51 Link Group | 188       |

| Layout | File         | Known               | Unknown              |
| ------ | ------------ | ------------------- | -------------------- |
| 1      | `quest.dbss` | 9,593,154 B (34.6%) | 18,144,903 B (65.4%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 2052   | No documented layout | `3f81ca617c38`  |
| 2044   | No documented layout | `3f81ca617c38`  |
| 2039   | No documented layout | `3f81ca617c38`  |
| 2032   | No documented layout | `3f81ca617c38`  |
| 2025   | No documented layout | `3f81ca617c38`  |
| 2011   | No documented layout | `3f81ca617c38`  |
| 2005   | No documented layout | `3f81ca617c38`  |
| 2000   | Layout 1             | `3f81ca617c38`  |
| 1996   | Layout 1             | `3f81ca617c38`  |
| 1991   | Layout 1             | `3f81ca617c38`  |
| 1985   | Layout 1             | `3f81ca617c38`  |
| 1980   | Layout 1             | `3f81ca617c38`  |
| 1969   | Layout 1             | `3f81ca617c38`  |
| 1964   | Layout 1             | `3f81ca617c38`  |
| 1958   | Layout 1             | `3f81ca617c38`  |
| 1950   | Layout 1             | `3f81ca617c38`  |
| 1945   | Layout 1             | `3f81ca617c38`  |
| 1937   | Layout 1             | `3f81ca617c38`  |
| 1933   | Layout 1             | `3f81ca617c38`  |
| 1927   | Layout 1             | `3f81ca617c38`  |
| 1921   | Layout 1             | `3f81ca617c38`  |
| 1914   | Layout 1             | `3f81ca617c38`  |
| 1908   | Layout 1             | `3f81ca617c38`  |
| 1897   | Layout 1             | `3f81ca617c38`  |
| 1892   | Layout 1             | `3f81ca617c38`  |
| 1886   | Layout 1             | `3f81ca617c38`  |
| 1881   | Layout 1             | `3f81ca617c38`  |
| 1871   | Layout 1             | `3f81ca617c38`  |
| 1866   | Layout 1             | `3f81ca617c38`  |
| 1862   | Layout 1             | `3f81ca617c38`  |
| 1854   | Layout 1             | `3f81ca617c38`  |
| 1846   | Layout 1             | `3f81ca617c38`  |
| 1838   | Layout 1             | `3f81ca617c38`  |
| 1832   | Layout 1             | `3f81ca617c38`  |
| 1826   | Layout 1             | `3f81ca617c38`  |
| 1822   | Layout 1             | `3f81ca617c38`  |
| 1818   | Layout 1             | `3f81ca617c38`  |
| 1804   | Layout 1             | `3f81ca617c38`  |
| 1794   | Layout 1             | `3f81ca617c38`  |
| 1790   | Layout 1             | `3f81ca617c38`  |
| 1784   | Layout 1             | `3f81ca617c38`  |
| 1774   | Layout 1             | `3f81ca617c38`  |
| 1771   | Layout 1             | `3f81ca617c38`  |
| 1762   | Layout 1             | `3f81ca617c38`  |
| 1759   | Layout 1             | `3f81ca617c38`  |
| 1754   | Layout 1             | `3f81ca617c38`  |
| 1749   | Layout 1             | `3f81ca617c38`  |
| 1743   | Layout 1             | `3f81ca617c38`  |
| 1737   | Layout 1             | `3f81ca617c38`  |
| 1731   | Layout 1             | `3f81ca617c38`  |
| 1725   | Layout 1             | `3f81ca617c38`  |
| 1717   | Layout 1             | `3f81ca617c38`  |
| 1710   | No documented layout | `3f81ca617c38`  |
| 1704   | No documented layout | `3f81ca617c38`  |
| 1698   | No documented layout | `3f81ca617c38`  |
| 1690   | No documented layout | `3f81ca617c38`  |
| 1685   | No documented layout | `3f81ca617c38`  |
| 1680   | No documented layout | `3f81ca617c38`  |
| 1674   | No documented layout | `3f81ca617c38`  |
| 1668   | No documented layout | `3f81ca617c38`  |
| 1659   | No documented layout | `3f81ca617c38`  |
| 1649   | No documented layout | `3f81ca617c38`  |
| 1642   | No documented layout | `3f81ca617c38`  |
| 1636   | No documented layout | `3f81ca617c38`  |
| 1628   | No documented layout | `3f81ca617c38`  |
| 1622   | No documented layout | `3f81ca617c38`  |
| 1614   | No documented layout | `3f81ca617c38`  |
| 1608   | No documented layout | `3f81ca617c38`  |
| 1602   | No documented layout | `3f81ca617c38`  |
| 1598   | No documented layout | `3f81ca617c38`  |
| 1594   | No documented layout | `3f81ca617c38`  |
| 1590   | No documented layout | `3f81ca617c38`  |
| 1587   | No documented layout | `3f81ca617c38`  |
| 1584   | No documented layout | `3f81ca617c38`  |
| 1579   | No documented layout | `3f81ca617c38`  |
| 1572   | No documented layout | `3f81ca617c38`  |
| 1565   | No documented layout | `3f81ca617c38`  |
| 1559   | No documented layout | `3f81ca617c38`  |
| 1554   | No documented layout | `3f81ca617c38`  |
| 1547   | No documented layout | `3f81ca617c38`  |
| 1537   | No documented layout | `3f81ca617c38`  |
| 1529   | No documented layout | `3f81ca617c38`  |
| 1524   | No documented layout | `3f81ca617c38`  |
| 1519   | No documented layout | `3f81ca617c38`  |
| 1509   | No documented layout | `3f81ca617c38`  |
| 1506   | No documented layout | `3f81ca617c38`  |
| 1504   | No documented layout | `3f81ca617c38`  |
| 1500   | No documented layout | `3f81ca617c38`  |
| 1493   | No documented layout | `3f81ca617c38`  |
| 1489   | No documented layout | `3f81ca617c38`  |
| 1485   | No documented layout | `3f81ca617c38`  |
| 1481   | No documented layout | `3f81ca617c38`  |
| 1474   | No documented layout | `3f81ca617c38`  |
| 1466   | No documented layout | `3f81ca617c38`  |
| 1462   | No documented layout | `3f81ca617c38`  |
| 1459   | No documented layout | `3f81ca617c38`  |
| 1453   | No documented layout | `3f81ca617c38`  |
| 1450   | No documented layout | `3f81ca617c38`  |
| 1445   | No documented layout | `3f81ca617c38`  |
| 1439   | No documented layout | `3f81ca617c38`  |
| 1433   | No documented layout | `3f81ca617c38`  |
| 1430   | No documented layout | `3f81ca617c38`  |
| 1426   | No documented layout | `3f81ca617c38`  |
| 1421   | No documented layout | `3f81ca617c38`  |
| 1417   | No documented layout | `3f81ca617c38`  |
| 1416   | No documented layout | `3f81ca617c38`  |
| 1409   | No documented layout | `3f81ca617c38`  |
| 1405   | No documented layout | `3f81ca617c38`  |
| 1401   | No documented layout | `3f81ca617c38`  |
| 1396   | No documented layout | `3f81ca617c38`  |
| 1391   | No documented layout | `3f81ca617c38`  |
| 1390   | No documented layout | `3f81ca617c38`  |
| 1386   | No documented layout | `3f81ca617c38`  |
| 1381   | No documented layout | `3f81ca617c38`  |
| 1379   | No documented layout | `3f81ca617c38`  |
| 1372   | No documented layout | `3f81ca617c38`  |
| 1366   | No documented layout | `3f81ca617c38`  |
| 1364   | No documented layout | `3f81ca617c38`  |
| 1363   | No documented layout | `3f81ca617c38`  |
| 1360   | No documented layout | `3f81ca617c38`  |
| 1358   | No documented layout | `3f81ca617c38`  |
| 1355   | No documented layout | `3f81ca617c38`  |
| 1351   | No documented layout | `3f81ca617c38`  |
| 1348   | No documented layout | `3f81ca617c38`  |
| 1346   | No documented layout | `3f81ca617c38`  |
| 1341   | No documented layout | `3f81ca617c38`  |
| 1340   | No documented layout | `3f81ca617c38`  |
| 1338   | No documented layout | `3f81ca617c38`  |
| 1335   | No documented layout | `3f81ca617c38`  |
| 1333   | No documented layout | `3f81ca617c38`  |
| 1329   | No documented layout | `3f81ca617c38`  |
| 1327   | No documented layout | `3f81ca617c38`  |
| 1324   | No documented layout | `3f81ca617c38`  |
| 1321   | No documented layout | `3f81ca617c38`  |
| 1319   | No documented layout | `3f81ca617c38`  |
| 1318   | No documented layout | `3f81ca617c38`  |
| 1316   | No documented layout | `3f81ca617c38`  |
| 1313   | No documented layout | `3f81ca617c38`  |
| 1311   | No documented layout | `3f81ca617c38`  |
| 1309   | No documented layout | `3f81ca617c38`  |
| 1304   | No documented layout | `3f81ca617c38`  |
| 1292   | No documented layout | `3f81ca617c38`  |
| 1286   | No documented layout | `3f81ca617c38`  |
| 1280   | No documented layout | `3f81ca617c38`  |
| 1276   | No documented layout | `3f81ca617c38`  |
| 1267   | No documented layout | `3f81ca617c38`  |
| 1261   | No documented layout | `3f81ca617c38`  |
| 1256   | No documented layout | `3f81ca617c38`  |
| 1250   | No documented layout | `3f81ca617c38`  |
| 1246   | No documented layout | `3f81ca617c38`  |
| 1239   | No documented layout | `3f81ca617c38`  |
| 1230   | No documented layout | `3f81ca617c38`  |
| 1226   | No documented layout | `3f81ca617c38`  |
| 1220   | No documented layout | `3f81ca617c38`  |
| 1217   | No file              | `3f81ca617c38`  |
| 1211   | No file              | `3f81ca617c38`  |
| 1210   | No file              | `3f81ca617c38`  |
| 1208   | No file              | `3f81ca617c38`  |
| 1203   | No file              | `3f81ca617c38`  |
| 1197   | No file              | `3f81ca617c38`  |
| 1194   | No file              | `3f81ca617c38`  |
| 1192   | No file              | `3f81ca617c38`  |
| 1187   | No file              | `3f81ca617c38`  |
| 1183   | No file              | `3f81ca617c38`  |
| 1177   | No file              | `3f81ca617c38`  |
| 1173   | No file              | `3f81ca617c38`  |
| 1167   | No file              | `3f81ca617c38`  |
| 1164   | No file              | `3f81ca617c38`  |
| 1156   | No file              | `3f81ca617c38`  |
| 1149   | No file              | `3f81ca617c38`  |
| 1144   | No file              | `3f81ca617c38`  |
| 1137   | No file              | `3f81ca617c38`  |
| 1132   | No file              | `3f81ca617c38`  |
| 1127   | No file              | `3f81ca617c38`  |
| 1122   | No file              | `3f81ca617c38`  |
| 1118   | No file              | `3f81ca617c38`  |
| 1114   | No file              | `3f81ca617c38`  |
| 1109   | No file              | `3f81ca617c38`  |
| 1102   | No file              | `3f81ca617c38`  |
| 1096   | No file              | `3f81ca617c38`  |
| 1088   | No file              | `3f81ca617c38`  |
| 1081   | No file              | `3f81ca617c38`  |
| 1076   | No file              | `3f81ca617c38`  |
| 1069   | No file              | `3f81ca617c38`  |
| 1064   | No file              | `3f81ca617c38`  |
| 1058   | No file              | `3f81ca617c38`  |
| 1051   | No file              | `3f81ca617c38`  |
| 1044   | No file              | `3f81ca617c38`  |
| 1036   | No file              | `3f81ca617c38`  |
| 1026   | No file              | `3f81ca617c38`  |
| 1016   | No file              | `3f81ca617c38`  |
| 1009   | No file              | `3f81ca617c38`  |
| 1005   | No file              | `3f81ca617c38`  |
| 1000   | No file              | `3f81ca617c38`  |
| 998    | No file              | `3f81ca617c38`  |
| 990    | No file              | `3f81ca617c38`  |
| 979    | No file              | `3f81ca617c38`  |
| 972    | No file              | `3f81ca617c38`  |
| 963    | No file              | `3f81ca617c38`  |
| 955    | No file              | `3f81ca617c38`  |
| 946    | No file              | `3f81ca617c38`  |
| 938    | No file              | `3f81ca617c38`  |
| 927    | No file              | `3f81ca617c38`  |
| 911    | No file              | `3f81ca617c38`  |
| 904    | No file              | `3f81ca617c38`  |
| 899    | No file              | `3f81ca617c38`  |
| 894    | No file              | `3f81ca617c38`  |
| 885    | No file              | `3f81ca617c38`  |
| 879    | No file              | `3f81ca617c38`  |
| 872    | No file              | `3f81ca617c38`  |
| 864    | No file              | `3f81ca617c38`  |
| 855    | No file              | `3f81ca617c38`  |
| 853    | No file              | `3f81ca617c38`  |
| 845    | No file              | `3f81ca617c38`  |
| 837    | No file              | `3f81ca617c38`  |
| 829    | No file              | `3f81ca617c38`  |
| 822    | No file              | `3f81ca617c38`  |
| 814    | No file              | `3f81ca617c38`  |
| 805    | No file              | `3f81ca617c38`  |
| 794    | No file              | `3f81ca617c38`  |
| 787    | No file              | `3f81ca617c38`  |
| 780    | No file              | `3f81ca617c38`  |
| 771    | No file              | `3f81ca617c38`  |
| 760    | No file              | `3f81ca617c38`  |
| 748    | No file              | `3f81ca617c38`  |
| 741    | No file              | `3f81ca617c38`  |
| 736    | No file              | `3f81ca617c38`  |
| 731    | No file              | `3f81ca617c38`  |
| 723    | No file              | `3f81ca617c38`  |
| 711    | No file              | `3f81ca617c38`  |
| 707    | No file              | `3f81ca617c38`  |
| 697    | No file              | `3f81ca617c38`  |
| 689    | No file              | `3f81ca617c38`  |
| 683    | No file              | `3f81ca617c38`  |
| 678    | No file              | `3f81ca617c38`  |
| 670    | No file              | `3f81ca617c38`  |
| 661    | No file              | `3f81ca617c38`  |
| 656    | No file              | `3f81ca617c38`  |
| 652    | No file              | `3f81ca617c38`  |
| 643    | No file              | `3f81ca617c38`  |
| 637    | No file              | `3f81ca617c38`  |
| 630    | No file              | `3f81ca617c38`  |
| 627    | No file              | `3f81ca617c38`  |
| 621    | No file              | `3f81ca617c38`  |
| 617    | No file              | `3f81ca617c38`  |
| 615    | No file              | `3f81ca617c38`  |
| 606    | No file              | `3f81ca617c38`  |
| 599    | No file              | `3f81ca617c38`  |
| 592    | No file              | `3f81ca617c38`  |
| 586    | No file              | `3f81ca617c38`  |
| 577    | No file              | `3f81ca617c38`  |
| 569    | No file              | `3f81ca617c38`  |
| 561    | No file              | `3f81ca617c38`  |
| 554    | No file              | `3f81ca617c38`  |
| 542    | No file              | `3f81ca617c38`  |
| 532    | No file              | `3f81ca617c38`  |
| 531    | No file              | `3f81ca617c38`  |
| 526    | No file              | `3f81ca617c38`  |
| 521    | No file              | `3f81ca617c38`  |
| 517    | No file              | `3f81ca617c38`  |
| 510    | No file              | `3f81ca617c38`  |
| 508    | No file              | `3f81ca617c38`  |
| 504    | No file              | `3f81ca617c38`  |
| 497    | No file              | `3f81ca617c38`  |
| 491    | No file              | `3f81ca617c38`  |
| 485    | No file              | `3f81ca617c38`  |
| 478    | No file              | `3f81ca617c38`  |
| 472    | No file              | `3f81ca617c38`  |
| 466    | No file              | `3f81ca617c38`  |
| 457    | No file              | `3f81ca617c38`  |
| 452    | No file              | `3f81ca617c38`  |
| 449    | No file              | `3f81ca617c38`  |
| 435    | No file              | `3f81ca617c38`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                 |
| --------------------- | -------- | -------------------------------------------------------------------- |
| `allquestlist.bss`    | Required | Packed quest ID of every record, in record order; the walk needs it  |
| `languagedata_en.loc` | Optional | English quest strings; raw `quest.dbss` stores Korean objective text |
| `questgroup.dbss`     | Optional | Quest chain/group metadata; links group names to child quest IDs     |
| `journalquest.dbss`   | Optional | Adventure-journal books whose pages are quest IDs of this file       |
| `stringtable.bss`     | Optional | GAME sheet key hashes of the Quest Type names (see [Quest Category](#quest-category)) |

All multi-byte values are little-endian.

## Layout 13

Layouts 2 to 13 share one Record. They differ in its Quest Head (the fields around `packed_quest_id`), its Record End (from the icon path to the next record) and the Reward Entry size; each older layout lists only the structures that differ from the layout above it. The doc check cannot walk these layouts (`bytes[scan]`), so their clients come from the parser's walk over every NAEU test client: each client reads by one layout only, and at each boundary every field holds the same value in both clients for all the quests they share, unless the layout says otherwise.

Layout 13 moved three fields from the Record End to the Quest Head, after `block_kind`: `unknown_list_0b` (the 8 bytes before the echo in Layout 12), `unknown_list_09` and `reset_limit_time` (Record End bytes after the echo). For all 18,239 quests clients 3482 and 3537 share, the three fields and the rest of the Record End hold the same values in both files.

### File Layout

| Offset  | Type          | Field   | Notes                                                        |
| ------- | ------------- | ------- | ------------------------------------------------------------ |
| `+0x00` | u32           | count   | Number of quest records; `18,523` on client 3537             |
| `+0x04` | Record[count] | records | See Record                                                   |

Records are stored back to back with no offset table and no padding. Record 0 starts at `+0x04`; every later record starts immediately after the previous Record End. Record `i` belongs to packed quest ID `allquestlist[i]`.

A sequential walk (read the strings, find the packed ID of `allquestlist[i]` right after the objective, then the ID echo and the rest of the Record End) consumes every byte of the file: on client 3537 it reads `18,523` of `18,523` records, and the last record ends exactly at end of file. Record sizes range from `512` to `11,651` bytes. The first three records start at `0x00000004`, `0x00000475` and `0x00000BDA`.

### Record (variable: 64 bytes + text, lists and scanned parts)

Strings are a u64 character count (equivalently a u32 count plus a u32 zero) followed by UTF-16LE (`str16`) or ASCII (`str8`) code units, with no terminator. Counts in the Notes column are from client 3537 unless they name another client.

| Offset                       | Type                              | Field                     | Notes |
| ---------------------------- | --------------------------------- | ------------------------- | ----- |
| `+0x00`                      | u32                               | accept_dialog_key         | `dialog_index << 16 \| npc_id` of the NPC dialog that gives the quest (`detail_dialog.dbss` key); `acceptquest.bss` row of the quest. `0` or `0x10000` without an NPC |
| `+0x04`                      | u32                               | complete_dialog_key       | The same for the dialog that takes the quest; `completequest.bss` row of the quest |
| `+0x08`                      | u32                               | unknown_08                | `0` in 18,450 of 18,523 |
| `+0x0C`                      | str16                             | condition_script          | Accept/prerequisite expression, e.g. `getLevel()>30;<or>clearquest(654,4);` |
| `condition_script+0x00`      | str16                             | action_script             | Completion expression, e.g. `killmonster(20007,10);`, `meet(npc_id,dialog_index)` |
| `action_script+0x00`         | bytes[scan]                       | unknown_objective_gap     | 24 zero bytes in 17,650 records; up to 382 bytes in the other 873 (content not decoded). The parser finds its end as the lowest u64 count whose UTF-16 text ends exactly at the Quest Head, after finding `packed_quest_id` by searching for `allquestlist[i]`; see Notes |
| `unknown_objective_gap+0x00` | str16                             | objective_text_kr         | Korean objective text shown in the quest UI; line breaks are stored as `\n` (28 on client 3458) and decoded by the parser |
| `objective_text_kr+0x00`     | Quest Head                        | quest_head                | See Quest Head |
| `quest_head+0x00`            | u32                               | base_reward_count         | `0` to `12` |
| `quest_head+0x04`            | Reward Entry[base_reward_count]   | base_rewards              | See Reward Entry |
| `base_rewards+0x00`          | u32                               | select_reward_count       | `0` in 17,157 records, up to `7` in the other 1,366 |
| `base_rewards+0x04`          | Reward Entry[select_reward_count] | select_rewards            | The rewards the player picks one of; all 3,629 are items (`reward_type` `3`) |
| `select_rewards+0x00`        | u32                               | unknown_select_rewards_00 | `0` in 18,487 records, `1` in 36. A count: in those 36 records one Reward Entry (an item) follows it, which puts `unknown_select_rewards_04` 178 bytes later; see Layout 1 `unknown_reward_count` |
| `select_rewards+0x04`        | i64                               | unknown_select_rewards_04 | `0` in 13,590 records; also `13,500`, `100,000`, `200,000`, `300,000`, `1,000,000` and 942 more values |
| `select_rewards+0x0C`        | bytes[scan]                       | unknown_payload           | Rich text (PAColor markup), more length-prefixed Korean strings, numeric config. Ends at the u64 count of `icon_path`, which the parser finds by scanning back from the echo; see Record End |
| `unknown_payload+0x00`       | str8                              | icon_path                 | Quest icon path such as `Icon/Quest/Hadum08.dds`. 18,520 of 18,523 records have one; the other three store zero bytes here. See Notes |
| `icon_path+0x00`             | Record End                        | record_end                | See Record End |

### Quest Head (variable: 35 bytes + list)

`unknown_q04` to `unknown_q07` count from `packed_quest_id`, the position the doc calls `Q`.

| Offset              | Type                    | Field              | Notes |
| ------------------- | ----------------------- | ------------------ | ----- |
| `+0x00`             | u32                     | quest_category     | Formerly `link_type`; see [Quest Category](#quest-category) |
| `+0x04`             | u32                     | packed_quest_id    | `(quest_id << 16) \| quest_chain_id`; equals `allquestlist[i]` for every record |
| `+0x08`             | u8                      | unknown_q04        | `0` in 12,597 records, `1` in 5,926 |
| `+0x09`             | u8                      | unknown_q05        | `0` in 14,744 records, `1` in 3,779 |
| `+0x0A`             | u8                      | unknown_q06        | `1` in 18,010 records, `0` in 513 |
| `+0x0B`             | u8                      | unknown_q07        | `0` in 18,501 records, `1` in 22 |
| `+0x0C`             | u32                     | unknown_list_count | `0` in 18,333 records, `1` in 164, `2` in 11, `3` in 15 |
| `+0x10`             | u16[unknown_list_count] | unknown_list       | e.g. `0x069C, 0x06BC, 0x06DB` in `74860`; see Open Questions |
| `unknown_list+0x00` | u32                     | unknown_list_00    | `0` in every record |
| `unknown_list+0x04` | u32                     | unknown_list_04    | `0` in 16,186 records; also `24` (1,598), `9999` (627), `22`, `168`, `72`, `1`, `25`; see Open Questions |
| `unknown_list+0x08` | u8                      | block_kind         | `7` in 17,792 records, `4` in 731 |
| `unknown_list+0x09` | u8                      | unknown_list_09    | `1` in 9,938 records, `0` in 8,585. Layout 1's field after `block_kind` holds the same value for 9,994 of the 10,085 quests clients 1784 and 3537 both have; see Open Questions |
| `unknown_list+0x0A` | u8                      | reset_limit_time   | `1` in 29 records, the 29 with a non-zero `unknown_list_0b`; see [Field Names](#field-names) |
| `unknown_list+0x0B` | u64                     | unknown_list_0b    | `0` in 18,494 records; `120` to `3,600` in the other 29, each a multiple of 60; see Open Questions |

### Record End (variable: 15 bytes + scanned part)

| Offset                   | Type        | Field                | Notes |
| ------------------------ | ----------- | -------------------- | ----- |
| `+0x00`                  | bytes[scan] | unknown_post_icon    | 8 bytes in 18,296 records, 0 in 224. Ends at the echo, the next occurrence of `packed_quest_id` after which the next record parses. The parser finds `icon_path` as the highest u64 count whose ASCII text ends 8, then 0, bytes before the echo in `.dds`. Layout 1 stores a second icon path after `icon_path` (`unknown_old_icon_path_00`); see Open Questions |
| `unknown_post_icon+0x00` | u32         | packed_quest_id_echo | Repeats `packed_quest_id` |
| `unknown_post_icon+0x04` | u32         | quest_region         | Per value `0` to `17`, the record counts equal the values of client 3537's [`totalquestcountregion.bss`](../bss/totalquestcountregion_bss.md); 38 records hold `18`, past the file's 18 values. Layout 1's `quest_region` |
| `unknown_post_icon+0x08` | u32         | unknown_end_08       | `0` in 18,224 records. Layout 1's field, the `AcceptPushItem` column of the client 1784 `Quest_Table`; it equals that column in 9,972 of the 9,997 quests the sheet and client 3537 share, 178 of the 195 non-zero values included |
| `unknown_post_icon+0x0C` | u8          | unknown_end_0c       | `0` in 18,059 records, `2` in 455, `1` in 9 |
| `unknown_post_icon+0x0D` | u8          | is_escort_quest      | `1` in 50 records, `0` in the others; see [Field Names](#field-names) |
| `unknown_post_icon+0x0E` | u8          | is_hide_quest_count  | `1` in 2,441 records, `0` in the others; see [Field Names](#field-names); record ends here |

Earlier versions of this doc called `accept_dialog_key` and `complete_dialog_key` `unknown_00` and `unknown_04`, and before that, with `unknown_08`, `lead_a`, `lead_b` and `lead_zero` (and `packed_quest_id_a` and `packed_quest_id_b`); `unknown_q08` was `reserved_q08`. `unknown_objective_gap` was `objective_gap`. `unknown_list_count`, `unknown_list` and `unknown_list_00` were one `bytes[8]` field `unknown_q08`, `unknown_list_04` was `unknown_q10`, and `base_reward_count` and `base_rewards` were `reward_entry_count` and `reward_entries`. That reading put `block_kind` at `Q+0x14` and found `0` there in the 191 records with `unknown_list`; their block starts 2, 4 or 6 bytes later. `unknown_q04` to `unknown_q07` were one u32 `unknown_q04`, and `quest_region`, `unknown_end_08` and `unknown_end_0c` were the 9-byte `unknown_trailer` (`trailer` before that).

The split between the Record End and the next record's 12-byte lead is inferred from record 0 (12 bytes before its first string at `+0x0C`) and from the last record (11 bytes after its echo to end of file). [bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor) groups `packed_quest_id_echo`, the trailer and the next record's lead, scripts and objective into one "condition tail" of the earlier quest; our data shows those scripts belong to the next quest: on client 3474, in 8,107 of the 11,610 such blocks with a `clearquest` call it names the previous step of the next quest, versus 181 for the earlier quest.

### Reward Entry (178 bytes)

The same entry as in [`guildquest.dbss`](guildquest_dbss.md#reward-entry-178-bytes): the `gc::QuestRewardElement` members of the 2016 client in their order, byte-packed with the `_item` pointer dropped, then the members of the reward types the 2016 enum does not have, among them the Family Stat Union. `reward_type` picks the members that hold the reward; see [Reward Types](#reward-types) for how the later members were placed. Counts from client 3474, base and select rewards together (43,342 entries).

| Offset  | Type              | Field                | Notes |
| ------- | ----------------- | -------------------- | ----- |
| `+0x00` | u32               | reward_type          | `gc::RewardType`; see Reward Types |
| `+0x04` | i64               | experience           | Combat EXP of type `0`; `0` in every other entry |
| `+0x0C` | i32               | skill_experience     | Skill EXP of type `1`; `0` in every other entry |
| `+0x10` | i32               | product_experience   | `0` in every entry |
| `+0x14` | u8                | life_experience_type | Life skill of type `2` (`CppEnums.LifeExperienceType`, as in [`lifeexp.dbss`](lifeexp_dbss.md)); `15` (`Type_Count`) in every other entry |
| `+0x15` | i32               | life_experience      | Life skill EXP of type `2`; `0` in every other entry |
| `+0x19` | u32               | item_key             | Item of type `3`, packed as `enchant_level << 24 \| item_id`; `0` in every other entry |
| `+0x1D` | i64               | item_count           | Amount of `item_key` |
| `+0x25` | u16               | intimacy_character   | NPC character key of type `4` (Amity) |
| `+0x27` | i32               | intimacy_value       | Amity points of type `4` |
| `+0x2B` | i32               | mental_card_key      | Knowledge of type `5`, a [`mentalcard.dbss`](mentalcard_dbss.md) card ID (all 1,660); `0` in every other entry |
| `+0x2F` | u16               | coupon               | Coupon number of a type `6` reward. `0` on every entry |
| `+0x31` | u8                | exp_grade            | `expgrade()` argument of type `7`; `0` in every other entry |
| `+0x32` | u32               | instance_contents_point | Points of a type `10` reward. `0` on every entry |
| `+0x36` | bytes[49]         | character_stat       | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](#reward-types). `16`, then zeros, on every entry |
| `+0x67` | Family Stat Union | family_stat          | See Family Stat Union |
| `+0x9C` | i32               | unknown_9c           | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open. `0` on every entry |
| `+0xA0` | u32               | max_fever_point      | Agris Fever max points of type `17`; `0` in every other entry; see Open Questions |
| `+0xA4` | u32               | add_fever_point      | Agris Fever daily recovery points of type `17`; `0` in every other entry |
| `+0xA8` | u8                | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0. `1` in the entry of `328514` ("Book of Margahan Chapter 5") |
| `+0xA9` | u8                | season_no            | Season of type `18`; `0` in every other entry |
| `+0xAA` | i64               | explore_exp          | Contribution EXP of type `9`; `0` in every other entry; ends the entry |

### Family Stat Union (53 bytes)

Offsets relative to the union start `U`, `family_stat` of a base reward entry. Field names from [bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor). The union is byte-packed (`inventory` is one byte), so later fields are unaligned.

| Offset  | Type | Field              | Notes                                           |
| ------- | ---- | ------------------ | ----------------------------------------------- |
| `+0x00` | u32  | family_stat_type   | Selects the populated field; `16` = no reward   |
| `+0x04` | f32  | offence            | Type `0`, All AP                                |
| `+0x08` | f32  | defence            | Type `1`; the Garmoth gear planner shows each +1 as +1 DP and +1 DR |
| `+0x0C` | f32  | hp                 | Type `2`, Max HP                                |
| `+0x10` | f32  | mp                 | Type `3`, Max MP (not observed)                 |
| `+0x14` | i32  | stamina            | Type `4`, Max Stamina                           |
| `+0x18` | i32  | weight             | Type `5`, divide by 10,000 for LT               |
| `+0x1C` | u8   | inventory          | Type `6`, inventory slots                       |
| `+0x1D` | f32  | accuracy           | Type `7`                                        |
| `+0x21` | f32  | evasion            | Type `8`                                        |
| `+0x25` | i32  | enhancement_chance | Type `9`                                        |
| `+0x29` | i32  | valks_limit        | Type `10`, additional enhancement chance limit  |
| `+0x2D` | i32  | stack_limit        | Type `11`, enhancement chance stack limit (not observed) |
| `+0x31` | u16  | contribution       | Type `12`, only in test quests (chain `1627`); width unconfirmed |
| `+0x33` | u16  | energy             | Type `13`, only in test quests (chain `1627`); width unconfirmed |

## Layout 12

The three fields Layout 13 keeps after `block_kind` sit in the Record End: `unknown_list_0b` right before the echo, `unknown_list_09` and `reset_limit_time` around `is_escort_quest` and `is_hide_quest_count`. The base rewards start right after `block_kind`. Counts are from client 3474.

### Quest Head (variable: 25 bytes + list)

| Offset              | Type                    | Field              | Notes |
| ------------------- | ----------------------- | ------------------ | ----- |
| `+0x00`             | u32                     | quest_category     | |
| `+0x04`             | u32                     | packed_quest_id    | |
| `+0x08`             | u8                      | unknown_q04        | |
| `+0x09`             | u8                      | unknown_q05        | |
| `+0x0A`             | u8                      | unknown_q06        | |
| `+0x0B`             | u8                      | unknown_q07        | |
| `+0x0C`             | u32                     | unknown_list_count | `0` in 18,800 records, `1` in 166, `2` in 10, `3` in 15 |
| `+0x10`             | u16[unknown_list_count] | unknown_list       | |
| `unknown_list+0x00` | u32                     | unknown_list_00    | `0` in every record |
| `unknown_list+0x04` | u32                     | unknown_list_04    | `0` in 16,643 records; also `24` (1,599), `9999` (635), `22`, `168`, `72`, `1`, `25` |
| `unknown_list+0x08` | u8                      | block_kind         | `7` in 18,285 records, `4` in 706 |

### Record End (variable: 25 bytes + scanned part)

| Offset                   | Type        | Field                | Notes |
| ------------------------ | ----------- | -------------------- | ----- |
| `+0x00`                  | bytes[scan] | unknown_post_icon    | 8 bytes in 18,764 records, 0 in 224. The parser finds `icon_path` 16, then 8, bytes before the echo |
| `unknown_post_icon+0x00` | u64         | unknown_list_0b      | `0` in 18,962 records |
| `unknown_post_icon+0x08` | u32         | packed_quest_id_echo | |
| `unknown_post_icon+0x0C` | u32         | quest_region         | |
| `unknown_post_icon+0x10` | u32         | unknown_end_08       | |
| `unknown_post_icon+0x14` | u8          | unknown_end_0c       | |
| `unknown_post_icon+0x15` | u8          | unknown_list_09      | `1` in 9,682 records, `0` in 9,309 |
| `unknown_post_icon+0x16` | u8          | is_escort_quest      | `1` in 51 records |
| `unknown_post_icon+0x17` | u8          | is_hide_quest_count  | `1` in 2,422 records |
| `unknown_post_icon+0x18` | u8          | reset_limit_time     | `1` in 29 records; record ends here |

## Layout 11

`unknown_list` is one u16 with no count: `0` where Layout 12 has an empty list, else the first value of Layout 12's list (20,560 of the 20,566 quests clients 3086 and 3095 share hold the same value).

### Quest Head (23 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u32  | quest_category  | |
| `+0x04` | u32  | packed_quest_id | |
| `+0x08` | u8   | unknown_q04     | |
| `+0x09` | u8   | unknown_q05     | |
| `+0x0A` | u8   | unknown_q06     | |
| `+0x0B` | u8   | unknown_q07     | |
| `+0x0C` | u16  | unknown_list    | |
| `+0x0E` | u32  | unknown_list_00 | |
| `+0x12` | u32  | unknown_list_04 | |
| `+0x16` | u8   | block_kind      | |

## Layout 10

The Reward Entry is 182 bytes: Layout 13's entry with `battle_pass_point` after `season_no`, which moves `explore_exp` to `+0xAE`. On client 2919 the type `17` and `18` entries fill `+0xA0` to `+0xA9`, the type `9` entries `+0xAE`.

### Reward Entry (182 bytes)

| Offset  | Type      | Field                   | Notes |
| ------- | --------- | ----------------------- | ----- |
| `+0x00` | u32       | reward_type             | |
| `+0x04` | i64       | experience              | |
| `+0x0C` | i32       | skill_experience        | |
| `+0x10` | i32       | product_experience      | |
| `+0x14` | u8        | life_experience_type    | |
| `+0x15` | i32       | life_experience         | |
| `+0x19` | u32       | item_key                | |
| `+0x1D` | i64       | item_count              | |
| `+0x25` | u16       | intimacy_character      | |
| `+0x27` | i32       | intimacy_value          | |
| `+0x2B` | i32       | mental_card_key         | |
| `+0x2F` | u16       | coupon                  | Coupon number of a type `6` reward |
| `+0x31` | u8        | exp_grade               | |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward |
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See Family Stat Union |
| `+0x9C` | i32       | unknown_9c              | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open |
| `+0xA0` | u32       | max_fever_point         | |
| `+0xA4` | u32       | add_fever_point         | |
| `+0xA8` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xA9` | u8        | season_no               | |
| `+0xAA` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xAE` | i64       | explore_exp             | |

## Layout 9

The Quest Head has no `unknown_q07`.

### Quest Head (22 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u32  | quest_category  | |
| `+0x04` | u32  | packed_quest_id | |
| `+0x08` | u8   | unknown_q04     | |
| `+0x09` | u8   | unknown_q05     | |
| `+0x0A` | u8   | unknown_q06     | |
| `+0x0B` | u16  | unknown_list    | |
| `+0x0D` | u32  | unknown_list_00 | |
| `+0x11` | u32  | unknown_list_04 | |
| `+0x15` | u8   | block_kind      | |

## Layout 8

The Reward Entry is 186 bytes: it has `family_stat_point` and `bonus_money_rate` in place of `unknown_9c`, which moves the fever and season members 4 bytes later and `explore_exp` to `+0xB2`. On client 2575 the type `17` entries fill `+0xA4` to `+0xAC`, the type `18` entries `+0xAD`, the type `9` entries `+0xB2`.

### Reward Entry (186 bytes)

| Offset  | Type      | Field                   | Notes |
| ------- | --------- | ----------------------- | ----- |
| `+0x00` | u32       | reward_type             | |
| `+0x04` | i64       | experience              | |
| `+0x0C` | i32       | skill_experience        | |
| `+0x10` | i32       | product_experience      | |
| `+0x14` | u8        | life_experience_type    | |
| `+0x15` | i32       | life_experience         | |
| `+0x19` | u32       | item_key                | |
| `+0x1D` | i64       | item_count              | |
| `+0x25` | u16       | intimacy_character      | |
| `+0x27` | i32       | intimacy_value          | |
| `+0x2B` | i32       | mental_card_key         | |
| `+0x2F` | u16       | coupon                  | Coupon number of a type `6` reward |
| `+0x31` | u8        | exp_grade               | |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward |
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See Family Stat Union |
| `+0x9C` | i32       | family_stat_point       | Points of a type `13` reward |
| `+0xA0` | i32       | bonus_money_rate        | Rate of a type `15` reward |
| `+0xA4` | u32       | max_fever_point         | |
| `+0xA8` | u32       | add_fever_point         | |
| `+0xAC` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xAD` | u8        | season_no               | |
| `+0xAE` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xB2` | i64       | explore_exp             | |

## Layout 7

The Reward Entry is 188 bytes, the entry of Layout 1, with `edan_pass_open` after `bonus_money_rate`. On client 2545 the type `17` entries fill `+0xA6` to `+0xAE`, the type `18` entries `+0xAF`, the type `9` entries `+0xB4`.

### Reward Entry (188 bytes)

| Offset  | Type      | Field                   | Notes |
| ------- | --------- | ----------------------- | ----- |
| `+0x00` | u32       | reward_type             | |
| `+0x04` | i64       | experience              | |
| `+0x0C` | i32       | skill_experience        | |
| `+0x10` | i32       | product_experience      | |
| `+0x14` | u8        | life_experience_type    | |
| `+0x15` | i32       | life_experience         | |
| `+0x19` | u32       | item_key                | |
| `+0x1D` | i64       | item_count              | |
| `+0x25` | u16       | intimacy_character      | |
| `+0x27` | i32       | intimacy_value          | |
| `+0x2B` | i32       | mental_card_key         | |
| `+0x2F` | u16       | coupon                  | Coupon number of a type `6` reward |
| `+0x31` | u8        | exp_grade               | |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward |
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See Family Stat Union |
| `+0x9C` | i32       | family_stat_point       | Points of a type `13` reward |
| `+0xA0` | i32       | bonus_money_rate        | Rate of a type `15` reward |
| `+0xA4` | u16       | edan_pass_open          | Argument of a type `16` reward |
| `+0xA6` | u32       | max_fever_point         | |
| `+0xAA` | u32       | add_fever_point         | |
| `+0xAE` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xAF` | u8        | season_no               | |
| `+0xB0` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xB4` | i64       | explore_exp             | |

## Layout 6

The Quest Head holds `unknown_old_texts_b_0e` between `quest_category` and `packed_quest_id`, and `quest_category` counts in `CppEnums.QuestType` (see [Quest Category](#quest-category)): only 3,824 of the 18,179 quests clients 2492 and 2498 share keep its value. The parser finds the objective 8 bytes before `packed_quest_id`.

### Quest Head (26 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | quest_category         | |
| `+0x04` | u32  | unknown_old_texts_b_0e | Layout 1's field (`SelectType`): the same value for 14,254 of the 14,254 quests clients 2000 and 2063 share, and in every layout from 6 down to 2 |
| `+0x08` | u32  | packed_quest_id        | |
| `+0x0C` | u8   | unknown_q04            | |
| `+0x0D` | u8   | unknown_q05            | |
| `+0x0E` | u8   | unknown_q06            | |
| `+0x0F` | u16  | unknown_list           | |
| `+0x11` | u32  | unknown_list_00        | |
| `+0x15` | u32  | unknown_list_04        | |
| `+0x19` | u8   | block_kind             | |

## Layout 5

`unknown_list_04` and `block_kind` sit in the Record End; the Quest Head ends with `unknown_list_00`.

### Quest Head (21 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | quest_category         | |
| `+0x04` | u32  | unknown_old_texts_b_0e | |
| `+0x08` | u32  | packed_quest_id        | |
| `+0x0C` | u8   | unknown_q04            | |
| `+0x0D` | u8   | unknown_q05            | |
| `+0x0E` | u8   | unknown_q06            | |
| `+0x0F` | u16  | unknown_list           | |
| `+0x11` | u32  | unknown_list_00        | |

### Record End (variable: 30 bytes + scanned part)

| Offset                   | Type        | Field                | Notes |
| ------------------------ | ----------- | -------------------- | ----- |
| `+0x00`                  | bytes[scan] | unknown_post_icon    | Ends at the echo, as in Layout 13 |
| `unknown_post_icon+0x00` | u64         | unknown_list_0b      | |
| `unknown_post_icon+0x08` | u32         | packed_quest_id_echo | |
| `unknown_post_icon+0x0C` | u32         | unknown_list_04      | |
| `unknown_post_icon+0x10` | u32         | quest_region         | |
| `unknown_post_icon+0x14` | u32         | unknown_end_08       | |
| `unknown_post_icon+0x18` | u8          | block_kind           | |
| `unknown_post_icon+0x19` | u8          | unknown_end_0c       | |
| `unknown_post_icon+0x1A` | u8          | unknown_list_09      | |
| `unknown_post_icon+0x1B` | u8          | is_escort_quest      | |
| `unknown_post_icon+0x1C` | u8          | is_hide_quest_count  | |
| `unknown_post_icon+0x1D` | u8          | reset_limit_time     | |

## Layout 4

The Record End has no `unknown_end_0c`.

### Record End (variable: 29 bytes + scanned part)

| Offset                   | Type        | Field                | Notes |
| ------------------------ | ----------- | -------------------- | ----- |
| `+0x00`                  | bytes[scan] | unknown_post_icon    | Ends at the echo, as in Layout 13 |
| `unknown_post_icon+0x00` | u64         | unknown_list_0b      | |
| `unknown_post_icon+0x08` | u32         | packed_quest_id_echo | |
| `unknown_post_icon+0x0C` | u32         | unknown_list_04      | |
| `unknown_post_icon+0x10` | u32         | quest_region         | |
| `unknown_post_icon+0x14` | u32         | unknown_end_08       | |
| `unknown_post_icon+0x18` | u8          | block_kind           | |
| `unknown_post_icon+0x19` | u8          | unknown_list_09      | |
| `unknown_post_icon+0x1A` | u8          | is_escort_quest      | |
| `unknown_post_icon+0x1B` | u8          | is_hide_quest_count  | |
| `unknown_post_icon+0x1C` | u8          | reset_limit_time     | |

## Layout 3

The Record End holds `unknown_old_rewards_08` before `unknown_list_0b`, `unknown_old_08_00` after `unknown_list_04`, and a byte before `reset_limit_time`. The parser finds `icon_path` 24, then 16, bytes before the echo. `quest_category` keeps its value for 16,769 of the 16,772 quests clients 2250 and 2259 share, `quest_region` and `unknown_end_08` for 16,771.

### Record End (variable: 42 bytes + scanned part)

| Offset                   | Type        | Field                           | Notes |
| ------------------------ | ----------- | ------------------------------- | ----- |
| `+0x00`                  | bytes[scan] | unknown_post_icon               | Ends at the echo, as in Layout 13 |
| `unknown_post_icon+0x00` | u64         | unknown_old_rewards_08          | Layout 1's field (`ExpectedPrice`): the same value for 14,254 of the 14,254 quests clients 2000 and 2063 share. `2,000` in 5,554 of the 16,772 quests clients 2250 and 2259 share |
| `unknown_post_icon+0x08` | u64         | unknown_list_0b                 | |
| `unknown_post_icon+0x10` | u32         | packed_quest_id_echo            | |
| `unknown_post_icon+0x14` | u32         | unknown_list_04                 | |
| `unknown_post_icon+0x18` | u32         | unknown_old_08_00               | Layout 1's field (`RecommendLevel`): the same value for 14,254 of the 14,254 quests clients 2000 and 2063 share |
| `unknown_post_icon+0x1C` | u32         | quest_region                    | |
| `unknown_post_icon+0x20` | u32         | unknown_end_08                  | |
| `unknown_post_icon+0x24` | u8          | block_kind                      | |
| `unknown_post_icon+0x25` | u8          | unknown_list_09                 | |
| `unknown_post_icon+0x26` | u8          | is_escort_quest                 | |
| `unknown_post_icon+0x27` | u8          | is_hide_quest_count             | |
| `unknown_post_icon+0x28` | u8          | unknown_before_reset_limit_time | `0` in every record of client 2250 |
| `unknown_post_icon+0x29` | u8          | reset_limit_time                | |

## Layout 2

The Quest Head holds `unknown_q04` alone of the `unknown_q` bytes and no `unknown_old_texts_b_0e`; the Record End holds `unknown_q05`, `unknown_q06` and `unknown_old_texts_b_0e`. The parser finds the objective 4 bytes before `packed_quest_id`.

### Quest Head (15 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u32  | quest_category  | |
| `+0x04` | u32  | packed_quest_id | |
| `+0x08` | u8   | unknown_q04     | |
| `+0x09` | u16  | unknown_list    | |
| `+0x0B` | u32  | unknown_list_00 | |

### Record End (variable: 48 bytes + scanned part)

| Offset                   | Type        | Field                           | Notes |
| ------------------------ | ----------- | ------------------------------- | ----- |
| `+0x00`                  | bytes[scan] | unknown_post_icon               | Ends at the echo, as in Layout 13 |
| `unknown_post_icon+0x00` | u64         | unknown_old_rewards_08          | |
| `unknown_post_icon+0x08` | u64         | unknown_list_0b                 | |
| `unknown_post_icon+0x10` | u32         | packed_quest_id_echo            | |
| `unknown_post_icon+0x14` | u32         | unknown_list_04                 | |
| `unknown_post_icon+0x18` | u32         | unknown_old_08_00               | |
| `unknown_post_icon+0x1C` | u32         | quest_region                    | Layout 1's field: the same value for 14,254 of the 14,254 quests clients 2000 and 2063 share |
| `unknown_post_icon+0x20` | u32         | unknown_old_texts_b_0e          | |
| `unknown_post_icon+0x24` | u32         | unknown_end_08                  | |
| `unknown_post_icon+0x28` | u8          | block_kind                      | |
| `unknown_post_icon+0x29` | u8          | unknown_list_09                 | |
| `unknown_post_icon+0x2A` | u8          | is_escort_quest                 | |
| `unknown_post_icon+0x2B` | u8          | is_hide_quest_count             | |
| `unknown_post_icon+0x2C` | u8          | unknown_q06                     | |
| `unknown_post_icon+0x2D` | u8          | unknown_before_reset_limit_time | |
| `unknown_post_icon+0x2E` | u8          | unknown_q05                     | |
| `unknown_post_icon+0x2F` | u8          | reset_limit_time                | |

## Layout 1

On client 1784 every field has a fixed place in the read order: a record
holds no scanned part, stores `packed_quest_id` once (near the end, with no
echo), and its reward entries are 188 bytes. The parser reads it field by
field. The order is that of the `quest.dbss` record reader of a private
server's server executable on client 1784, and a read in that order takes
12,361 of the 12,361 records of client 1784 (the `allquestlist.bss` count),
gives each record its `allquestlist[i]` as `packed_quest_id` and ends at the
last byte of the file. The first three records start at `0x00000004`,
`0x00000BD1` and `0x000015C6`; records are 569 to 8,615 bytes long.

The Notes name the column of `Quest_Table` in a private server's
`DataSheets.bexcel` on client 1784 that holds the same value. The sheet has
12,050 of the 12,361 quests; "every record" means all 12,050. Counts in
this section are from client 1784.

### Record (variable: 159 bytes + texts and lists)

| Offset                                 | Type                                     | Field                         | Notes |
| -------------------------------------- | ---------------------------------------- | ----------------------------- | ----- |
| `+0x00`                                | u32                                      | accept_dialog_key             | |
| `+0x04`                                | u32                                      | complete_dialog_key           | |
| `+0x08`                                | str16                                    | unknown_old_08                | Korean NPC name, e.g. `푸가르` in record 0; `CompleteDisplay` in 11,731 records |
| `unknown_old_08+0x00`                  | u32                                      | unknown_old_08_00             | `0` in 10,838 records; `RecommendLevel` on every record |
| `unknown_old_08+0x04`                  | str16                                    | condition_script              | `AcceptConditions` in 11,952 records |
| `condition_script+0x00`                | str16                                    | action_script                 | `CompleteCondition` in 11,670 records |
| `action_script+0x00`                   | str16                                    | objective_text_kr             | `CompleteConditionText` in 9,668 records |
| `objective_text_kr+0x00`               | str16                                    | unknown_old_objective_00      | Empty in 12,004 records, a script in the others, e.g. `getLifeLevel(4)>20;clearquest(1200,130);`; `DoGuide` on every record |
| `unknown_old_objective_00+0x00`        | u8                                       | is_escort_quest               | `0` in 12,309 records, `1` in 52; `IsEscortQuest` on every record. Layout 13's field for 10,085 of the 10,085 quests clients 1784 and 3537 both have |
| `unknown_old_objective_00+0x01`        | u32                                      | base_reward_count             | `0` to `10` |
| `unknown_old_objective_00+0x05`        | Reward Entry[base_reward_count]          | base_rewards                  | 188-byte entries; see Reward Entry below |
| `base_rewards+0x00`                    | u32                                      | select_reward_count           | `0` in 10,784 records, up to `7` in the other 1,577 |
| `base_rewards+0x04`                    | Reward Entry[select_reward_count]        | select_rewards                | |
| `select_rewards+0x00`                  | u32                                      | unknown_reward_count          | `0` in 12,334 records, `1` in 27 |
| `select_rewards+0x04`                  | Reward Entry[unknown_reward_count]       | unknown_rewards               | An item in all 27; `SeasonReward` on every record |
| `unknown_rewards+0x00`                 | i64                                      | unknown_rewards_00            | Layout 12's `unknown_select_rewards_04` holds the same value for 9,823 of the 10,815 quests both clients have |
| `unknown_rewards+0x08`                 | u64                                      | unknown_old_rewards_08        | `3000` in 3,911 records, `2000` in 3,540; `ExpectedPrice` on every record |
| `unknown_rewards+0x10`                 | u32                                      | unknown_end_08                | `0` in 12,090 records; `AcceptPushItem` on every record. Layout 2's field for 14,253 of the 14,254 quests clients 2000 and 2063 share |
| `unknown_rewards+0x14`                 | u32                                      | unknown_old_rewards_14        | `0` in 12,300 records |
| `unknown_rewards+0x18`                 | u8                                       | unknown_old_rewards_18        | `1` in 12,038 records, `0` in 323; `GuideAutoErase` on every record |
| `unknown_rewards+0x19`                 | str16[2]                                 | unknown_old_texts_a           | Korean quest title and description; `Title` and `Desc` on every record |
| `unknown_old_texts_a+0x00`             | u32                                      | unknown_old_position_count    | `0` in 3,187 records |
| `unknown_old_texts_a+0x04`             | Position[unknown_old_position_count]     | unknown_old_positions         | See Position; `PositionAndRadius` on every record |
| `unknown_old_positions+0x00`           | str8                                     | icon_path                     | Empty in 214 records; `QuestIcon` on every record |
| `icon_path+0x00`                       | str8                                     | unknown_old_icon_path_00      | Another `.dds` path in 211 records, e.g. `Icon/Quest/GrowthPass_Gather_20.dds`, empty in the others |
| `unknown_old_icon_path_00+0x00`        | u32                                      | unknown_old_link_group_count  | `0` in 12,335 records |
| `unknown_old_icon_path_00+0x04`        | Link Group[unknown_old_link_group_count] | unknown_old_link_groups       | See Link Group |
| `unknown_old_link_groups+0x00`         | str16[4]                                 | unknown_old_texts_b           | Korean NPC lines; `AcceptDialog`, `NotAcceptDialog`, `CompleteDialog` and `ProgressDialog` on every record |
| `unknown_old_texts_b+0x00`             | u32                                      | unknown_list_04               | The Layout 12 field: the same value for 10,704 of the 10,815 quests both clients have; `RepeatTime` in 12,037 records |
| `unknown_old_texts_b+0x04`             | u8                                       | block_kind                    | `7` in 12,228 records, `4` in 133; the Layout 12 value for 10,769 of the 10,815 shared quests |
| `unknown_old_texts_b+0x05`             | u8                                       | unknown_list_09               | `0` or `1`; `isUserBaseQuest` on every record. Layout 13's field for 9,994 of the 10,085 quests clients 1784 and 3537 both have |
| `unknown_old_texts_b+0x06`             | u32                                      | quest_region                  | `0` in 6,706 records. The quest region: per value, the record counts equal the values of that client's [`totalquestcountregion.bss`](../bss/totalquestcountregion_bss.md). `Region` on every record |
| `unknown_old_texts_b+0x0A`             | u32                                      | quest_category                | The quest type: per value, the record counts equal the values of that client's `totalquestcounttype.bss`. `QuestType` on every record. Numbered as `CppEnums.QuestType` of the client 1784 `global_define_cpp_enum.luac`, not as Layout 12's `__eQuestType`: only 2,765 of the 10,815 quests both clients have keep their value. The handler names these records by that enum; see [`totalquestcounttype.bss`](../bss/totalquestcountregion_bss.md#quest-types-before-client-2498) |
| `unknown_old_texts_b+0x0E`             | u32                                      | unknown_old_texts_b_0e        | `0` in 7,702 records; `SelectType` on every record |
| `unknown_old_texts_b+0x12`             | u32                                      | packed_quest_id               | Equals `allquestlist[i]` for every record |
| `unknown_old_texts_b+0x16`             | u8                                       | unknown_old_texts_b_16              | `0` or `1`; Layout 12's `unknown_q04` for 10,591 of the 10,815 shared quests |
| `unknown_old_texts_b+0x17`             | u16                                      | unknown_old_texts_b_17              | `0` in 12,247 records; the first key of `RegionKey` on every record, and Layout 12's first `unknown_list` value for 10,802 of the 10,815 shared quests |
| `unknown_old_texts_b+0x19`             | u8                                       | unknown_old_texts_b_19              | `0` in every record |
| `unknown_old_texts_b+0x1A`             | u8                                       | unknown_old_texts_b_1a              | `0` or `1`; Layout 12's `unknown_q05` for 10,624 of the 10,815 shared quests |
| `unknown_old_texts_b+0x1B`             | u32                                      | contents_group_count          | `1` to `7` |
| `unknown_old_texts_b+0x1F`             | u32[contents_group_count]                | contents_group_hashes         | Each value is the key hash of a contents group key's decimal text, as in [`characterstatic.dbss`](characterstatic_dbss.md); all values of the 12,361 records resolve. `ContentsGroupKey` on every record |
| `contents_group_hashes+0x00`           | u64                                      | unknown_list_0b               | `0` in 12,333 records; `LimitTime` times 60 on every record. Layout 13's field for 10,073 of the 10,085 quests clients 1784 and 3537 both have |
| `contents_group_hashes+0x08`           | u8                                       | reset_limit_time              | `0` in 12,333 records, `1` in 28; `ResetLimitTime` on every record. Layout 13's field for 10,085 of the 10,085 quests clients 1784 and 3537 both have |
| `contents_group_hashes+0x09`           | u32                                      | unknown_old_contents_09       | `0` in every record |
| `contents_group_hashes+0x0D`           | u8                                       | is_hide_quest_count           | `0` in 11,574 records, `1` in 787; `isHideQuestCount` on every record. Layout 13's field for 10,084 of the 10,085 quests clients 1784 and 3537 both have; record ends here |

`unknown_reward_count` is the u32 Layout 12 calls `unknown_select_rewards_00`,
with the same value for 10,812 of the 10,815 quests both clients have. On
client 3483 the 36 Layout 12 records where it is `1` also hold one Reward
Entry after it, an item.

### Position (16 bytes)

The values of one `PositionAndRadius` entry, in its order.

| Offset  | Type | Field              | Notes |
| ------- | ---- | ------------------ | ----- |
| `+0x00` | f32  | unknown_00         | |
| `+0x04` | f32  | unknown_04         | |
| `+0x08` | f32  | unknown_08         | |
| `+0x0C` | f32  | unknown_0c         | `300.0` in 3,233 of the 13,194 entries |

### Link Group (variable: 5 bytes + links)

| Offset  | Type             | Field      | Notes |
| ------- | ---------------- | ---------- | ----- |
| `+0x00` | u8               | unknown_00 | `7`, `6`, `18` or `2` in the 51 groups |
| `+0x01` | u32              | link_count | `1` in every group |
| `+0x05` | Link[link_count] | links      | See Link |

### Link (variable: 16 bytes + text)

| Offset          | Type  | Field   | Notes |
| --------------- | ----- | ------- | ----- |
| `+0x00`         | str8  | url     | An official site Adventurer Notes page, e.g. `https://www.naeu.playblackdesert.com/de-DE/InGame/AdventurerNotes/CommunityDetail?_topicNo=72` |
| `url+0x00`      | str16 | unknown_url_00 | The page's authors in the groups seen, e.g. `MissFox, Ragrador` |

### Reward Entry (188 bytes)

The [`guildquest.dbss`](guildquest_dbss.md#reward-entry-188-bytes) Layout 1
entry. Members `+0x00` to `+0x9B` are those of the 178-byte entry; the 10
extra bytes lie after the Family Stat Union: `family_stat_point`,
`bonus_money_rate` and `edan_pass_open` take 10 bytes in place of the 4 of
`unknown_9c`, which moves `max_fever_point`, `add_fever_point`,
`has_add_fever_drop_rate` and `season_no` to `+0xA6` to `+0xAF`, and
`battle_pass_point` follows `season_no`, which puts `explore_exp` at `+0xB4`. The Family Stat Union is the same, so
the parser reads Family stats from both entry sizes.

| Offset  | Type      | Field                   | Notes |
| ------- | --------- | ----------------------- | ----- |
| `+0x00` | u32       | reward_type             | |
| `+0x04` | i64       | experience              | |
| `+0x0C` | i32       | skill_experience        | |
| `+0x10` | i32       | product_experience      | |
| `+0x14` | u8        | life_experience_type    | |
| `+0x15` | i32       | life_experience         | |
| `+0x19` | u32       | item_key                | |
| `+0x1D` | i64       | item_count              | |
| `+0x25` | u16       | intimacy_character      | |
| `+0x27` | i32       | intimacy_value          | |
| `+0x2B` | i32       | mental_card_key         | |
| `+0x2F` | u16       | coupon                  | Coupon number of a type `6` reward |
| `+0x31` | u8        | exp_grade               | |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward |
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See Family Stat Union |
| `+0x9C` | i32       | family_stat_point       | Points of a type `13` reward |
| `+0xA0` | i32       | bonus_money_rate        | Rate of a type `15` reward |
| `+0xA4` | u16       | edan_pass_open          | Argument of a type `16` reward |
| `+0xA6` | u32       | max_fever_point         | |
| `+0xAA` | u32       | add_fever_point         | |
| `+0xAE` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xAF` | u8        | season_no               | |
| `+0xB0` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xB4` | i64       | explore_exp             | |

## Reward Types

`reward_type` values `0` to `4` are the 2016 `gc::RewardType` (`eRewardCount` = `5`). On clients 1784 and 3474 each of these types holds its value in its own members of the Reward Entry and leaves every other member unset, so the member sizes of the 2016 struct place every offset of `+0x00` to `+0x2A`.

The later types are not in the 2016 enum, and the 2016 `gc::QuestRewardElement` ends at `_intimacyValue`. Their script calls in the table are those of the `Quest_Table` `BaseReward` and `SelectReward` columns of a private server's `DataSheets.bexcel` on client 1784: there, on the 12,013 records whose `BaseReward` lists as many calls as the file has base entries and the 12,050 whose `SelectReward` does the same for the select entries, each entry type pairs with one call name, and the item, EXP, Skill EXP, Life EXP and Amity members equal the call arguments in every entry but 39 items. The exception is type `12`: 159 of its 171 entries pair with an `item` call, where the sheet lists an item in place of the Family stat the client file holds (`328511`: HP in the file, `item(17854,0,1)` in the sheet). Entries from client 3474, base and select rewards together:

| Value | `gc::RewardType`  | Client Lua               | Script call     | Members                            | Entries (client 3474) |
| ----: | ----------------- | ------------------------ | --------------- | ---------------------------------- | --------------------: |
| `0`   | `eRewardExp`      | `__eRewardExp`           | `exp`           | `experience`                       | 936    |
| `1`   | `eRewardSkillExp` | `__eRewardSkillExp`      | `skillexp`      | `skill_experience`                 | 432    |
| `2`   | `eRewardLifeExp`  | `__eRewardLifeExp`       | `lifeexp`       | `life_experience_type`, `life_experience` | 121 |
| `3`   | `eRewardItem`     | `__eRewardItem`          | `item`          | `item_key`, `item_count`           | 21,716 |
| `4`   | `eRewardIntimacy` | `__eRewardIntimacy`      | `intimacy`      | `intimacy_character`, `intimacy_value` | 1,599 |
| `5`   |                   | `__eRewardKnowledge`     | `knowledge`     | `mental_card_key`                  | 1,660  |
| `6`   |                   |                          | `coupon`        | `coupon`                           | 0      |
| `7`   |                   | `__eRewardExpGrade`      | `expgrade`      | `exp_grade`                        | 3,016  |
| `8`   |                   | `__eRewardSkillExpGrade` | `skillexpgrade` | none                               | 360    |
| `9`   |                   | `__eRewardExploreExp`    | `exploreexp`    | `explore_exp`                      | 13,383 |
| `10`  |                   |                          | `instancecontentspoint` | `instance_contents_point`          | 0      |
| `11`  |                   | `__eRewardCharacterStat` | `characterstat` | `character_stat`                   | 0      |
| `12`  |                   | `__eRewardFamilyStat`    | `familystat`    | `family_stat`                      | 104    |
| `13`  |                   |                          | `familystatpoint` | `family_stat_point`                | 0      |
| `14`  |                   |                          | `growstep`      | none                               | 0      |
| `15`  |                   |                          | `bonusmoneyrate` | `bonus_money_rate`                 | 0      |
| `16`  |                   |                          | `edanpassopen`  | `edan_pass_open`                   | 0      |
| `17`  |                   | `__eeRewardFeverPoint`   | `feverpoint`    | `max_fever_point`, `add_fever_point`, `has_add_fever_drop_rate` | 10 |
| `18`  |                   | `__eRewardSeasonReward`  | `seasonreward`  | `season_no`                        | 5      |
| `19`  |                   |                          | `battlepasspoint` | `battle_pass_point`                | 0      |

Types `6`, `10`, `11`, `13`, `15`, `16` and `19` occur in no quest of clients 1784 and 3474. Their members come from the game code of client 1784: the reader of the entry reads the widths of the 188-byte entry in this order, and the parser of the reward scripts stores each call's argument in the member of its row. `coupon` is also confirmed by [`challenge.dbss`](challenge_dbss.md#field-names), whose nine coupon entries on client 1784 hold the sheet's `coupon(n)` numbers.

`character_stat` has the shape of the Family Stat Union without its last two u16: a u32 stat type, six 4-byte values, a u8 for the slots and five 4-byte values.

Type `14` occurs on client 1784 only. The type `12` entries are exactly the entries whose Family Stat Union holds a stat (`family_stat_type` other than `16`). Each type sets only its own members; every other member holds `0` (`15` for `life_experience_type`, `16` for `family_stat_type`) in every entry of client 3474 and in the 31,498 entries of client 1784 that pair with a sheet call.

The tail members were placed on client 1784, where each equals the call argument of its entry: `knowledge(key)` at `+0x2B` in 730 of 730 entries, `expgrade(n)` at `+0x31` in 2,852 of 2,852, `exploreexp(n)` at `+0xB4` in 9,226 of 9,226, `feverpoint(a,b,c)` at `+0xA6`, `+0xAA` and `+0xAE` in 10 of 10 and `seasonreward(n)` at `+0xAF` in 6 of 6. On client 3474 the same types fill `+0x2B` and `+0x31`, the fever and season members 6 bytes earlier and `explore_exp` 10 bytes earlier (the last 8 bytes of both entry sizes). `skillexpgrade(n)` and `growstep(n)` leave all 188 bytes at their unset values. The widths follow the spacing: `explore_exp` is the last 8 bytes, `season_no` sits between `unknown_a8` and `explore_exp`, and the 2016 `gc::MentalCard` key is a `KeyType<int>`.

The member names come from the client Lua. `panel_widget_questrewarditem.luac`, `panel_window_questinfo_all_1.luac` and `panel_dialog_quest_all_1.luac` branch on the `__eReward*` globals of the table and read `getMentalCardKey()` for `__eRewardKnowledge` (passed to `ToClinet_getMentalCardStaticStatus()`; every type `5` key of client 3474 is a `mentalcard.dbss` card), `_exploreExp` and `getExploreExperience()` (an int64) for `__eRewardExploreExp`, `_season` and `getSeasonNo()` for `__eRewardSeasonReward`, and `getMaxFeverPoint()`, `getAddFeverPoint()` and `getAddFeverDropRate()` for `__eeRewardFeverPoint`. They read no value for `__eRewardExpGrade` and `__eRewardSkillExpGrade`. The getters do not say which fever member is which; the Agris Fever tooltip does. It starts a family at 3,000 recovery points a day up to 10,000 (`TEXTBIND_PANEL_FEVERPOINT_ICON`, client 3474), and the ten "Book of Margahan" entries of client 3474 add 50,000 at `+0xA0` and 5,000 at `+0xA4`. Read the other way round, a family would recover 53,000 points a day toward a cap of 15,000. The Lua holds no numbers for the globals; the values pair with them through the call names and the members their getters read.

In the game code of client 1784 `getMaxFeverPoint()` returns the first `feverpoint()` argument and `getAddFeverPoint()` the second, which confirms the order of the two members. The third argument is stored as a flag, `1` when it is above 0. `getAddFeverDropRate()` returns a rate of the game options when the flag is set, so the `1` is not a rate of 0.0001%.

## Reward Group Value

The three reward lists (base, select and season rewards) end with an i64, called `unknown_select_rewards_04` in the scanned layouts here, `unknown_rewards_00` in Layout 1 and `reward_sell_price` in [`challenge.dbss`](challenge_dbss.md), [`guildquest.dbss`](guildquest_dbss.md) and [`growthpasscategory.dbss`](growthpasscategory_dbss.md). It is what a vendor pays for the reward items:

```
sum over the base rewards of item_count * sell_price
+ sum over the select rewards of item_count * sell_price / number of select rewards, rounded down
```

`sell_price` is the field of [`itemenchant.dbss`](itemenchant_dbss.md) in the same client. An enchanted reward counts with the price of the unenchanted item, so the enchant level in the top byte of `item_key` is dropped first. Rewards that are no item count as 0. In the 2016 `gc::QuestRewardGroup` the i64 in this place is `_expectedPrice`. The sheet column `ExpectedPrice` is another field.

The first two lists are the sheet's `BaseReward` and `SelectReward`. The third is `SeasonReward`, read by the same function in the game code of client 1784.

## Quest Category

The first u32 of the Quest Head. It is the quest type, `__eQuestType` of the client Lua: on client 3474 the per-category record counts below equal, value for value, the 20 totals of [`totalquestcounttype.bss`](../bss/totalquestcountregion_bss.md#quest-types), whose value N is quest type N. The enum names follow the `__eQuestType_*` order of `panel_window_quest_all.luac`, and the quest window names are the English LOC of its `_typeString` keys (none for the three Olvia Academy types). Counts from client 3474:

| quest_category | Count | Quest type | Quest window name | Same quests as |
| -------------: | ----: | ---------- | ----------------- | -------------- |
| `0` | 458 | `BlackSpirit` | Black Spirit |  |
| `1` | 3,872 | `Main` | Main |  |
| `2` | 5,890 | `Sub` | General |  |
| `3` | 2,229 | `Repeat` | Recurring |  |
| `4` | 473 | `Adventure` | Adventure |  |
| `5` | 609 | `BaseLife` | Life |  |
| `6` | 162 | `OceanLife` | Sailing |  |
| `7` | 331 | `CraftLife` | Production |  |
| `8` | 627 | `Contents` | Content |  |
| `9` | 1,977 | `Event` | Event |  |
| `10` | 1 | `Guild` | Guild |  |
| `11` | 896 | `DirectAccept` | Adventurer's Tome | The 896 page quests of the 118 books in `journalquest.dbss`, and the 896 quests of [`specialquestlist.bss`](../bss/specialquestlist_bss.md) in the same order |
| `12` | 180 | `Sudden` | Region Bonus | The 180 quests of [`regionmonsterkillquestlist.bss`](../bss/regionmonsterkillquestlist_bss.md), in the same order |
| `13` | 410 | `SeasonPass` | Season Pass |  |
| `14` | 224 | `GrowthPass` | Progression Pass |  |
| `15` | 219 | `DirectClear` | Etc. |  |
| `16` | 0 | `Journal` | Journal | No record on client 3474 |
| `17` | 180 | `OlviaAcademyPass` | none | The 180 quests of [`olviaacademypassquestlist.bss`](../bss/olviaacademyquestlist_bss.md), in the same order |
| `18` | 85 | `OlviaAcademyReward` | none | The 85 quests of [`olviaacademyrewardquestlist.bss`](../bss/olviaacademyquestlist_bss.md), in the same order |
| `19` | 168 | `OlviaAcademyCurriculum` | none | The 168 quests of [`olviaacademycurriculumquestlist.bss`](../bss/olviaacademyquestlist_bss.md), in the same order |

The category `11`, `12` and `17` to `19` records are also exactly the quests of the lists in the last column.

Layouts 6 to 2 (clients 2063 to 2492) number the quest type in `CppEnums.QuestType`, as Layout 1 does; see Layout 6.

## Former "Canonical Link" Sub-record

The earlier "magic marker `0x003BAE30`" is not a marker: `30 AE 3B 00` is the UTF-16LE text `기;` (U+AE30, `;`), the usual ending of a Korean objective such as `…처치하기;`. The following `link_type` and `canonical_quest_id` are `quest_category` and `packed_quest_id` of the same record. 16,570 of 18,991 objectives on client 3474 end in `기;`, which is why the scan finds only about 87% of records.

## Family-Stat Union

The layout is in [Family Stat Union](#family-stat-union-53-bytes).

Client 3474, base reward entries: type `16` in 39,515 entries; 98 entries in 98 quests carry a real Family stat, each with only the selected field non-zero. 91 are journal pages (all in entry 0) and 7 are ordinary quests in entries 1 to 4, for example `72350` "A Gift for Papu" (DP +1, entry 1) and `329740` "[Elvia] Kzarka: Barrier of Infestation IV" (HP +20, entry 4). Summed: AP +10, DP +10, HP +1,000, Stamina +438, Weight +50 LT, Inventory +6, Accuracy +29, Evasion +8, Enhancement Chance +5, Valks limit +3. The game shows no total.

I checked this against the [Garmoth](https://garmoth.com) gear planner (2026-09-27), which covers Igor Bartali's Adventure Log and a list of quests: every covered stat matches exactly.

| Source | Garmoth | This file |
| --- | --- | --- |
| Igor Bartali's Adventures (journal 1) | HP 877, Stamina 438, AP 6, All Accuracy 29, Inventory 4, DP 6, DR 6, Evasion 8, Weight 28 | HP 877, Stamina 438, AP 6, Accuracy 29, Inventory 4, defence 6, Evasion 8, Weight 28 |
| Quests: Barrier of Infestation III to V, A Gift for Papu, Mother's Warning, Ruler of Taebaek, Dokkebi's Gift, 10th Anniversary | AP 4, DP 4, DR 4, HP 123 | `264204` / `329740` / `395276` (defence 1, HP 20, AP 1), `72350` (defence 1), `139191` (AP 1), `74052` (AP 1), `598334` (defence 1), journal 6 book 10 "10th Anniversary Event Logs" (HP 103, defence 1, AP 1): AP 4, defence 4, HP 123 |

Garmoth leaves out four journals that also grant stats, which is why its Inventory (4) and Weight (28) are lower: journal 2 Shakatu Merchants' Archive (Weight 2), 3 Storybook - Morning Bosses (Weight 10), 5 Crow Merchants' Records (Weight 8, Inventory 2, Enhancement Chance 5) and 9 Old Moon Logs (Weight 2, Valks limit 3). Garmoth calls `139191` "Mother's Warning"; its LOC type 18 title is "Tungrad School".

## Observed Records

The first three records of client 3474:

| File Offset  | `accept_dialog_key` | Packed Quest ID | Condition                            | Action                                          | Objective KR                                   | Icon                                            |
| ------------ | ------------------- | --------------- | ------------------------------------ | ----------------------------------------------- | ---------------------------------------------- | ----------------------------------------------- |
| `0x00000004` | `10617774`          | `138172`        | `getLifeLevel(0)>1;getLevel()>19;`   | `gatheritem(4657,0,5); exchangeItem(4657,0,5);` | `소나무 널빤지 만들기;소나무 널빤지 건네주기;` | `Icon/Quest/himute_002.dds`                     |
| `0x000006EB` | `65536`             | `795132`        | (empty)                              | `collectknowledge(11733);`                      | `무당령전 지식 얻기;`                          | `Icon/Quest/8700_12.dds`                        |
| `0x00000C81` | `0`                 | `196891`        | `clearquest(283,2);`                 | `havegamepoint(2, 100);`                        | `공헌도 100 달성하기;`                         | `Icon/Quest/Icon_Real_ETC_ETC_00044053.dds`     |

## Field Names

`reset_limit_time`, `is_escort_quest` and `is_hide_quest_count` are the
`ResetLimitTime`, `IsEscortQuest` and `isHideQuestCount` columns of the
`Quest_Table` sheet of a private server's `DataSheets.bexcel` on client 1784,
matched by value against client 3537. The sheet and client 3537 share 9,997
quests (keyed on `QuestGroup` and `QuestID`):

| Field                 | Column             | Same value (client 3537) | `1` values matched |
| --------------------- | ------------------ | ------------------------ | ------------------ |
| `reset_limit_time`    | `ResetLimitTime`   | 9,997 of 9,997           | 28 of 28           |
| `is_escort_quest`     | `IsEscortQuest`    | 9,997 of 9,997           | 49 of 49           |
| `is_hide_quest_count` | `isHideQuestCount` | 9,996 of 9,997           | 286 of 287         |

The one `is_hide_quest_count` miss is a quest that holds `1` on client 3537
where the sheet holds `0`. Layout 1 stores the same three fields; see its
Notes column. `unknown_list_09` and `unknown_list_0b` moved with them and
match a column only in part; see Open Questions.

## Localization

Quest title/text strings appear in LOC `str_type=18`. This type uses
`str_id1=quest_chain_id`, `str_id2=quest_id`, and `str_id4` for text role.
The DBSS packed ID stores `(quest_id << 16) | quest_chain_id`.

Example matches from `languagedata_en.loc`:

| Chain ID | Quest ID | LOC Type | id4 | Example English Text |
| -------: | -------: | -------- | --: | -------------------- |
| `41067`  | `1`      | `18`     | `0` | `[Godr-Ayed and Blackstar] PEN (V) Earthshaking Blackstar Shield` |
| `41067`  | `1`      | `18`     | `2` | `Merindora` |
| `41067`  | `1`      | `18`     | `3` | `Hand over Scorching Sun Crystal to Merindora;...` |
| `3500`   | `310`    | `18`     | `0` | `[Alchemy] A Small Favor` |
| `3500`   | `311`    | `18`     | `0` | `[Alchemy] A Kid's Wisdom` |

`id4=3` is the translated counterpart of `objective_text_kr` (e.g. `138172`: `소나무 널빤지 만들기;소나무 널빤지 건네주기;` and `Make pine planks;Give pine planks;`). The scripts are client DSL and have no LOC counterpart.

Quest IDs can collide with other LOC domains. For example, `65536` also matches
item LOC `str_type=0`. Previous research also matched `str_type=39`, but that
type appears to be voice/dialogue text and can produce misleading preview
titles/objectives.

## Notes

- On client 3474 the file is `34,900,081` bytes with `18,991` records, on client 3537 `34,132,290` bytes with `18,523` records; the test fixture is the client 3537 file.
- Parsed preview is a lazy handler: the walk builds a small index on open and each page parses only its own rows.
- The parser walks the records in `allquestlist.bss` order, so that file is a required companion (and the second source of the `QUEST_ICON` lookup index). For each record it reads the two scripts, finds the record's own packed ID after them (the objective string must end at the `quest_category` right before it), then takes the next occurrence of that ID as the echo; the next record must parse right after the Record End, or end the file. A walk keeps a layout only when the reward lists of every record fit its Quest Head and Reward Entry size, each entry with `character_stat` opening on u32 `16`: Layouts 7 to 12 walk the same way and differ only there. Over the NAEU test clients each client reads by one layout: 2063 to 2067 by Layout 2, 2073 to 2250 by 3, 2259 to 2347 by 4, 2352 to 2414 by 5, 2421 to 2492 by 6, 2498 to 2545 by 7, 2553 to 2575 by 8, 2583 to 2783 by 9, 2794 to 2919 by 10, 2923 to 3086 by 11, 3095 to 3482 by 12 and 3537 by 13. With no client known, the parser tries Layout 13 first and takes up to 0.6 s to reach an older one. The walk takes about 0.35 s and reads every script: 18,991 of 18,991 records on client 3474. The earlier scan anchored rows on icon paths and on the `기;` pattern and decoded only 8,085 script rows.
- The icon path is read through its u64 prefix, not a pattern match. That recovers paths the old `Icon/[A-Za-z0-9_./ -]+` pattern cut short or missed: `Icon/Quest/O'dylilta_820115.dds`, `UI_Artwork/IC_01245.dds`, and `New_Icon/03_ETC/...`, which the pattern read as `Icon/03_ETC/...`. Three records store no icon at all: `69183`, `69175` and `8456145`. The old scan-based icon index had given them, and about a hundred other quests (mostly O'dyllita and Sherekhan ones), a neighbouring record's icon or a truncated path.
- The Quest Type column names `quest_category` with the quest window's label for that type (GAME sheet key via `stringtable.bss` and LOC type 37), else the enum name (the three Olvia Academy types), else nothing for a value past `19`. The names follow the client 3474 enum; the handler names Layout 13 to 7 records by it, and Layout 6 to 1 records by `CppEnums.QuestType` (see [Quest Category](#quest-category)).
- The Family Stat column lists the non-`16` unions of the base reward entries. On client 3474 that is 104 entries: the 98 real Family stats plus six entries of Family stat type `12` or `13` in the chain `1627` test quests, shown by type number only.
- The Rewards and Selectable Rewards columns show `base_rewards` and `select_rewards` the way `panel_widget_questrewarditem.luac` names them, with the `GAME` sheet texts of its keys: `LUA_QUESTREWARD_SIMPLE_TOOLTIP_EXP`, `_SKILLEXP`, `_PRODUCTEXP` (with the life skill) and `_INTIMACY` (after the NPC name), items with their icon, name and count, a knowledge reward as `LUA_REWARDITEM_KNOWLEDGE` with the card's LOC type 34 name (`[Knowledge] Pet - Dog`), `LUA_QUESTREWARD_EXPLOREEXP` with `explore_exp`, `LUA_ACHIEVEMENT_REWARD_TYPE_MAXFEVERPOINT` or, without max points, `_ADDFEVERPOINT` for type `17`, and the labels `LUA_QUESTREWARD_SIMPLE_TOOLTIP_EXP_GRADE` ("Combat EXP"), `_SKILLEXP_GRADE` and `_COMPLETE_SEASON` alone, as the widget shows them; `exp_grade` and `season_no` stay on the record. A type `17` entry with neither fever member set and the Family stat type `12` have no text; the Family Stat column covers type `12`. The entry is read in `_common/quest/reward_entry.py`, shared with `guildquest.dbss`, and its text in `_common/quest/reward_text.py`.
- `(file_size - 4) / count` is not integral, confirming variable-length records.
- There is no step/canonical record split: `accept_dialog_key`/`complete_dialog_key` are not quest IDs, and the record's own ID is `packed_quest_id` in the fixed block.
- `accept_dialog_key` and `complete_dialog_key` equal `dialog_index << 16 | npc_id` of the quest's `acceptquest.bss` and `completequest.bss` rows in all 19,267 quests of client 3464; those two files index the same values grouped by NPC. The two are equal in 11,519 quests. Quest `795132` (record 1 on client 3474) holds `65536` (`0x10000`): no NPC, dialog index `1`.
- Some decoded rows have no direct LOC type 18 title (27 of 18,991 IDs on client 3474). In those cases the scripts may still reference localized display quests through `clearquest(chain,id)`.
- No `questoffset.dbss` was found. `guildquestoffset.dbss` and `journalquestoffset.dbss` exist for related formats, but not for the main quest table.
- Scripts use semicolon-separated calls and comparisons, `!` negation and markers such as `<or>`: `getLevel()>30`, `clearquest(group,id)`, `killmonster(id,count)`, `gatheritem(item_id,?,count)`, `meet(npc_id,dialog_index)`, `collectknowledge(id)`. The first argument of `checkequipitemgroup(group,min,max)` and `checkinventoryitemgroup(group,min,max)` is a group key in [itemequipgroup.bss](../bss/itemequipgroup_bss.md). The argument of `alreadyclearspecialquest(group)` (action scripts only) is a group key in [specialquestinfo.bss](../bss/specialquestinfo_bss.md). The first argument of `killMonsterGroup(group,count)` is a `character_group` key of [characterstatic.dbss](characterstatic_dbss.md#character-group), not a [monstergroup.dbss](monstergroup_dbss.md) key.
- The Kill Groups column lists the `killMonsterGroup(group,count)` calls of the condition and action scripts, one line per call: the group key, the kill count and the distinct names of the group's characters from the `CHARACTER_GROUP_MEMBERS` lookup index (`70 (x10): Khala Commanding Officer, ...`), LOC names first, then Korean. The cell shows three names and a hoverable `... (+N)`; `kill_groups` keeps every name for search and CSV export. Scripts spell the call in any case (`KillMonsterGroup`), and 11 of the 878 calls on client 3474 put a space after the comma. All 878 are in action scripts.
- [questprogressgroup.bss](../bss/questprogressgroup_bss.md) groups quest chains (the Land of the Morning Light quest boards, the `[Bonus] Skill Up` chains) and names the quest that finishes each chain's story; its IDs are `quest_chain_id`/`quest_id` pairs of this file.
- [multiplequest.bss](../bss/multiplequest_bss.md) gives quest chains a range of quest IDs whose quests are versions of one quest (`[Beginner]` to `[Guru]`, one per contribution point band); no `condition_script` names a quest of its own range.
- The second `meet()` argument is a dialog index of the NPC (`dialog_index << 16 | npc_id` is a `detail_dialog.dbss` key), not a count. On client 3464 the action scripts hold 15,948 `meet()` calls: 889 pass only the NPC key, and of the 3,929 two-argument calls whose NPC has `detail_dialog.dbss` records, 3,906 name one of its dialogs. Where the NPC has more than one dialog that is 1,973 of 1,977 calls, against 196 if the argument were always the NPC's lowest index. The 11,130 calls whose NPC has no dialog record pass `1` in 11,084 cases.
- Journal-page records (`quest_category = 11`) all have `block_kind = 7`, an empty `unknown_list` and zero `unknown_list_04`; the 91 pages with a Family stat use base reward entry 0.

## Open Questions

### `unknown_list` Values

On client 3474, 191 records hold one to three u16 values in `unknown_list`, for example `0x025F` in `3550966` and `0x0625, 0x0628` in `140194`. What they key is not checked. The 2016 `gc::QuestStaticStatus` has one list of u16 keys, `_contentsGroupKey` (`gc::ContentsGroupKeyList`).

### `unknown_list_09` and `unknown_list_0b`

`unknown_list_0b` equals the `LimitTime` column of the client 1784 `Quest_Table` times 60 in 9,985 of the 9,997 quests the sheet and client 3537 share. The 12 others are 12 of the 28 non-zero values (`360` where the sheet has `5` in `131867`, `300` where it has `10` in `590619`), so a time limit in seconds is not confirmed; `reset_limit_time` is `1` in exactly the 29 records of client 3537 with a non-zero value. `unknown_list_09` equals the `isUserBaseQuest` column in 9,898 of the 9,997 quests and Layout 1's field in 9,994 of the 10,085 quests clients 1784 and 3537 share; the misses are not checked.

The client 3537 Lua names neither. The quest widgets (`panel_widget_checkedquest.luac`, `panel_widget_latestquest.luac`) count a timed quest down from `uiQuestInfo:getEndTime()`, an end time in server UTC seconds, and listen for `FromClient_ResetTimeAttackQuest`; they read no static limit. `panel_window_quest_all_2.luac` calls `getFamilyClearedUserBaseQuestCount()` on special quest info, which counts quests but reads no per-quest flag.

### Clients 2005 to 2059

No layout reads the files of clients 2005 to 2059. Client 2059 stores the record in an order between Layout 1 and Layout 2: `icon_path` and a second, empty path right after `objective_text_kr`, then `quest_category`, a u8, `unknown_list_04` and `block_kind` before `packed_quest_id`, and what reads as the Layout 1 contents group count and hashes after it; the echo is still there. Clients 2005 to 2052 store the Layout 1 Korean NPC name and its u32 after the dialog keys, but Layout 1 breaks at `0xD8` in record 0. Neither is decoded field by field.

### Second Icon Path

Layout 1 stores a second `str8` path after `icon_path` (`unknown_old_icon_path_00`, a path in 211 records of client 1784). In the scanned layouts `unknown_post_icon` is 8 zero bytes in most records, which fits an empty `str8` there; in the 224 records of client 3537 where it is 0 bytes long, the path the parser reads as `icon_path` may be that second path. Not checked.

### `unknown_list_04`

The values `24`, `168`, `72`, `22`, `1`, `25` and `9999` read as hours. On client 1784 the `Quest_Table` `RepeatTime` column of a private server's `DataSheets.bexcel` holds the same values, and the 2016 `gc::QuestStaticStatus` has `_resetHour`. The field is not located in the Layout 1 record, so the column is not matched row by row.

### Which Member the 182-byte Entry Dropped

`family_stat_point` and `bonus_money_rate` are two i32 in the 188 and 186-byte entries, and the 182-byte entry of client 2583 has one i32 left in their place (`unknown_9c`). Both are `0` in every entry, so the files cannot tell which one went. That `edan_pass_open` went on client 2553 and `battle_pass_point` on client 2923 is read from the sizes, since these are `0` everywhere too.

### Contribution and Energy Union Types

Family stat types `12` and `13` occur only in chain `1627` "Contribution Point Reward Test" quests. The values sit at `U+0x31` and `U+0x33`, but their widths and whether real quests use them are unknown.

### Unknown Payload After the Rewards

The bytes between `unknown_select_rewards_04` and `icon_path` contain rich text, further length-prefixed Korean strings (e.g. `아이템`) and numeric config. Field boundaries are not yet decoded.

### `unknown_objective_gap` Content

The gap between `action_script` and `objective_text_kr` is 24 zero bytes in most records but longer (up to 382 bytes) in 851 on client 3474. bdo-data-extractor mentions a "short counted section" here; it is not decoded.

On client 3473, 18,603 of 18,991 gaps read as three u64-counted UTF-16 strings, which are empty in the 24-zero-byte case. Other gaps hold u32-counted lists of such strings (`01 00 00 00`, then a count and `checkclass(1);`), and one holds a count of `2` followed by two values that read as Unix timestamps. Whether the gap is a fixed series of string lists is not checked.

### LOC Row Semantics

`quest_chain_id` + `quest_id` resolve to multiple LOC type 18 rows with
different `id4` values: `id4=0` title, `id4=1` summary/description, `id4=2`
NPC/giver, `id4=3` objective. bdo-data-extractor uses the same four roles.
Whether higher `id4` values exist for some quests is unconfirmed. LOC type 39
still has many quest-adjacent strings, but is not reliable as the main quest
title/objective source.

### `questgroup.dbss` Coverage

`questgroup.dbss` confirms one relationship to this file: each child link is a `(group_id, quest_no)` pair whose raw 4 bytes equal a `quest.dbss` packed quest ID. It does not explain the remaining variable-length payload fields in `quest.dbss`.
