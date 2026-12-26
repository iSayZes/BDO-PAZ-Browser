# `*.paac` Format

## Purpose

An action chart under `character/binaryactionchart/` describes how one
character, mount, monster or object moves: its animations (`.paa` clips),
skeleton (`.pab`), mesh parts (`.pac`), effects, hit parts, condition
records, frame events and, last, its packages of actions. Client 3483 has
8,031 `.paac` files. The game server does not read them; it loads its own
per-weapon summaries.

Each class folder under `pc/` has one chart, `<class>action_noweapon.paac`
(`13_pnw` has two; 33 charts in 32 folders on client 3483), and that chart
holds every package of the class: weapon, vehicle and cutscene packages included. The packages
are the ones [`pcactionpackagename.bss`](../bss/pcactionpackagename_bss.md)
names: on client 3483, 4,449 of its 4,594 package hashes are package keys of
a class chart, and the 145 others belong to classes with no chart yet
(`pc/26_pbm/...`). On client 3483, 30 of the 33 class charts have 139 or 140
packages (`elfaction_noweapon.paac`: 139 packages, 23,211 actions);
`shytribeaction_noweaponmain_w.paac` has 135 and
`bladewomen2action_noweapon.paac` 4.

`pc/pc_actionchartpackagepcraw.paac` holds the condition records, frame
events and elements the class charts share (the class charts have
`uses_shared_tables` set and no records, events or elements of their own);
its table is in each layout. Layout 1 is client 1784, the build of the
client loader the field notes come from; Layouts 2, 3 and 4 are clients 2335,
2919 and 3258, Layout 5 clients 3483 to 3537, and Layout 6 the current one.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                                              | Bytes       | Records                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Row bytes               |
| ------ | -------------- | ----------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------- |
| 6      | 3561 and later | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,071       | 2 Animation, 2 Mesh Part, 42 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Float Item, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 1                       |
| 6      | 3561 and later | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 8,158,767   | 2,453 Animation, 60 U32 List, 60 U64 List, 169 Animation Event, 8 List Pair, 15 List Entry, 14 List Weight, 4 List Group, 264 Mesh Part, 1,615 Effect Attachment, 1,630 Effect Data, 1,630 Effect, 246 Unknown Row, 42 Slot Entry, 26,424 Branch Row, 2,175 Branch, 62,247 Action Row B, 23,466 Action Data, 23,466 Element Link, 23,466 Action, 140 Package, 578 Key Pair, 5,815 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 6      | 3561 and later | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 8,129,313   | 2,504 Animation, 61 U32 List, 61 U64 List, 130 Animation Event, 10 List Pair, 17 List Entry, 15 List Weight, 5 List Group, 272 Mesh Part, 1,615 Effect Attachment, 1,630 Effect Data, 1,630 Effect, 246 Unknown Row, 42 Slot Entry, 56,295 Action Row B, 22,506 Action Data, 22,506 Element Link, 22,506 Action, 140 Package, 832 Key Pair, 2,052 Branch, 26,200 Branch Row, 11,129 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 22                      |
| 6      | 3561 and later | `pc_actionchartpackagepcraw.paac`                                 | 135,515,156 | 538,443 Extra Condition, 424,360 Wide List, 692,500 Condition Set, 102,529 Condition Record, 112,088 U16 List, 2,181 Name Data Fields, 328,523 Frame Event, 330 Lua Event Fields, 1,061 Weapon Fields, 3,309 Switch Fields, 268 Switch Chain Fields, 2,652 Mesh Fields, 1,173 Weapon Mesh Fields, 522 Battle FX Fields, 135,769 Effect Attachment, 129,037 Effect Data, 128,831 Effect Fields, 27,519 Sound Fields, 7,333 Camera Fields, 32,105 Data Fields, 68 Sound Kill Fields, 902 Order Fields, 113 Model Animation Fields, 12,987 Two Value Fields, 2,886 Value Fields, 45 Camera Motion Fields, 75,968 Attack Skill Fields, 561 Attack Fields, 206 Effect Ground Fields, 683 Jump Fields, 68 Byte Fields, 19,165 Attack Arrow Skill Fields, 65 Two Byte Fields, 1,106 Sword Trail Fields, 44 Bubble Fields, 17 Casting Fields, 10 Switch Target Fields, 595 Light Fields, 2 Grenade Path Fields, 493 Attack Arrow Fields, 1,010 Decal Fields, 136 Attack Catch Fields, 57 Attack Throw Fields, 30 Glitter Fields, 1,325 Client Attack Fields, 9 Play Animation Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 17 Name Fields, 48,169 Element Item, 189,847 Element Float Item, 103,097 Element Parameters, 103,097 Element, 3,347 Element Group, 440,013 Element Record | 8 to 304, 27 on average |
| 5      | 3454 to 3537   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,071       | 2 Animation, 2 Mesh Part, 42 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Float Item, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 1                       |
| 5      | 3454 to 3537   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 8,103,834   | 2,452 Animation, 60 U32 List, 60 U64 List, 168 Animation Event, 8 List Pair, 15 List Entry, 14 List Weight, 4 List Group, 264 Mesh Part, 1,589 Effect Attachment, 1,604 Effect Data, 1,604 Effect, 245 Unknown Row, 42 Slot Entry, 26,040 Branch Row, 2,163 Branch, 61,993 Action Row B, 23,399 Action Data, 23,399 Element Link, 23,399 Action, 140 Package, 578 Key Pair, 5,737 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 5      | 3483 to 3537   | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 8,066,228   | 2,503 Animation, 61 U32 List, 61 U64 List, 129 Animation Event, 10 List Pair, 17 List Entry, 15 List Weight, 5 List Group, 272 Mesh Part, 1,589 Effect Attachment, 1,604 Effect Data, 1,604 Effect, 245 Unknown Row, 42 Slot Entry, 56,041 Action Row B, 22,439 Action Data, 22,439 Element Link, 22,439 Action, 140 Package, 832 Key Pair, 2,040 Branch, 25,816 Branch Row, 11,051 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 22                      |
| 5      | 3454 to 3537   | `pc_actionchartpackagepcraw.paac`                                 | 134,919,848 | 534,217 Extra Condition, 420,761 Wide List, 687,554 Condition Set, 102,055 Condition Record, 111,598 U16 List, 2,179 Name Data Fields, 327,266 Frame Event, 330 Lua Event Fields, 1,058 Weapon Fields, 3,242 Switch Fields, 268 Switch Chain Fields, 2,652 Mesh Fields, 1,163 Weapon Mesh Fields, 494 Battle FX Fields, 135,277 Effect Attachment, 128,546 Effect Data, 128,341 Effect Fields, 27,358 Sound Fields, 7,311 Camera Fields, 32,130 Data Fields, 66 Sound Kill Fields, 902 Order Fields, 108 Model Animation Fields, 12,949 Two Value Fields, 2,884 Value Fields, 45 Camera Motion Fields, 75,547 Attack Skill Fields, 561 Attack Fields, 205 Effect Ground Fields, 680 Jump Fields, 68 Byte Fields, 19,158 Attack Arrow Skill Fields, 65 Two Byte Fields, 1,106 Sword Trail Fields, 44 Bubble Fields, 17 Casting Fields, 10 Switch Target Fields, 595 Light Fields, 2 Grenade Path Fields, 493 Attack Arrow Fields, 1,010 Decal Fields, 136 Attack Catch Fields, 57 Attack Throw Fields, 30 Glitter Fields, 1,306 Client Attack Fields, 9 Play Animation Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 17 Name Fields, 47,890 Element Item, 188,960 Element Float Item, 102,748 Element Parameters, 102,748 Element, 3,347 Element Group, 436,193 Element Record | 8 to 304, 27 on average |
| 4      | 2932 to 3381   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,067       | 2 Animation, 2 Mesh Part, 42 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Float Item, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 4      | 2932 to 3381   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,906,382   | 2,443 Animation, 56 U32 List, 56 U64 List, 162 Animation Event, 8 List Pair, 15 List Entry, 14 List Weight, 4 List Group, 256 Mesh Part, 1,533 Effect Attachment, 1,548 Effect Data, 1,548 Effect, 236 Unknown Row, 42 Slot Entry, 25,040 Branch Row, 2,101 Branch, 60,540 Action Row B, 22,992 Action Data, 22,992 Element Link, 22,992 Action, 138 Package, 572 Key Pair, 5,019 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 4      | 3258           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 7,813,238   | 2,433 Animation, 57 U32 List, 57 U64 List, 122 Animation Event, 10 List Pair, 17 List Entry, 15 List Weight, 5 List Group, 264 Mesh Part, 1,520 Effect Attachment, 1,535 Effect Data, 1,535 Effect, 235 Unknown Row, 42 Slot Entry, 54,288 Action Row B, 21,974 Action Data, 21,974 Element Link, 21,974 Action, 137 Package, 818 Key Pair, 1,972 Branch, 24,754 Branch Row, 10,309 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 22                      |
| 4      | 3258 to 3381   | `pc_actionchartpackagepcraw.paac`                                 | 132,163,403 | 523,113 Extra Condition, 411,896 Wide List, 674,550 Condition Set, 101,363 Condition Record, 110,831 U16 List, 2,157 Name Data Fields, 321,411 Frame Event, 330 Lua Event Fields, 1,046 Weapon Fields, 3,135 Switch Fields, 267 Switch Chain Fields, 2,681 Mesh Fields, 1,091 Weapon Mesh Fields, 444 Battle FX Fields, 133,911 Effect Attachment, 127,211 Effect Data, 127,006 Effect Fields, 58,778 Data Fields, 7,205 Camera Fields, 66 Sound Kill Fields, 872 Order Fields, 110 Model Animation Fields, 12,730 Two Value Fields, 2,824 Value Fields, 45 Camera Motion Fields, 74,216 Attack Skill Fields, 990 Attack Fields, 205 Effect Ground Fields, 672 Jump Fields, 68 Byte Fields, 16,993 Attack Arrow Skill Fields, 69 Two Byte Fields, 1,095 Sword Trail Fields, 44 Bubble Fields, 15 Casting Fields, 10 Switch Target Fields, 590 Light Fields, 2 Grenade Path Fields, 508 Attack Arrow Fields, 987 Decal Fields, 92 Attack Catch Fields, 52 Attack Throw Fields, 30 Glitter Fields, 1,294 Client Attack Fields, 9 Play Animation Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 17 Name Fields, 47,449 Element Item, 187,324 Element Float Item, 102,092 Element, 3,341 Element Group, 429,619 Element Record                                                     | 8 to 304, 27 on average |
| 3      | 2629 to 2923   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,058       | 2 Animation, 2 Mesh Part, 42 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Float Item, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 1                       |
| 3      | 2629 to 2923   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,585,334   | 2,370 Animation, 56 U32 List, 56 U64 List, 140 Animation Event, 8 List Pair, 15 List Entry, 14 List Weight, 4 List Group, 254 Mesh Part, 1,430 Effect Attachment, 1,445 Effect Data, 1,445 Effect, 232 Unknown Row, 42 Slot Entry, 24,259 Branch Row, 2,080 Branch, 58,576 Action Row B, 22,380 Action Data, 22,380 Element Link, 22,380 Action, 136 Package, 563 Key Pair, 4,597 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 3      | 2919           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 7,507,495   | 2,421 Animation, 57 U32 List, 57 U64 List, 109 Animation Event, 10 List Pair, 17 List Entry, 15 List Weight, 5 List Group, 262 Mesh Part, 1,429 Effect Attachment, 1,444 Effect Data, 1,444 Effect, 232 Unknown Row, 42 Slot Entry, 52,535 Action Row B, 21,351 Action Data, 21,351 Element Link, 21,351 Action, 136 Package, 813 Key Pair, 1,956 Branch, 24,078 Branch Row, 10,159 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 22                      |
| 3      | 2919           | `pc_actionchartpackagepcraw.paac`                                 | 124,827,249 | 458,938 Extra Condition, 361,522 Wide List, 608,819 Condition Set, 96,766 Condition Record, 104,138 U16 List, 1,966 Name Data Fields, 309,769 Frame Event, 326 Lua Event Fields, 998 Weapon Fields, 4,723 Switch Fields, 430 Switch Chain Fields, 2,549 Mesh Fields, 1,023 Weapon Mesh Fields, 401 Battle FX Fields, 127,616 Effect Attachment, 121,409 Effect Data, 121,204 Effect Fields, 56,416 Data Fields, 6,877 Camera Fields, 64 Sound Kill Fields, 840 Order Fields, 12,286 Two Value Fields, 2,745 Value Fields, 45 Camera Motion Fields, 71,413 Attack Skill Fields, 1,026 Attack Fields, 205 Effect Ground Fields, 501 Jump Fields, 66 Byte Fields, 16,338 Attack Arrow Skill Fields, 61 Two Byte Fields, 1,085 Sword Trail Fields, 72 Model Animation Fields, 44 Bubble Fields, 20 Switch Target Fields, 581 Light Fields, 2 Grenade Path Fields, 509 Attack Arrow Fields, 968 Decal Fields, 87 Attack Catch Fields, 50 Attack Throw Fields, 30 Glitter Fields, 1,238 Client Attack Fields, 9 Play Animation Fields, 2,371 Cannon Predict Fields, 20 Wave Fields, 17 Name Fields, 44,518 Element Item, 175,052 Element Float Item, 97,374 Element Parameters, 97,374 Element, 3,311 Element Group, 378,639 Element Record                                                | 8 to 304, 27 on average |
| 2      | 1991 to 2372   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,820       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 1                       |
| 2      | 1991 to 2372   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,769,151   | 2,274 Animation, 55 U32 List, 55 U64 List, 106 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 232 Mesh Part, 1,253 Effect Attachment, 1,268 Effect Data, 1,268 Effect, 219 Unknown Row, 32 Slot Entry, 722 Key Pair, 23,438 Branch Row, 2,181 Branch, 61,382 Action Row B, 23,774 Action Data, 23,774 Element Link, 23,774 Action, 164 Package, 5,099 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 22                      |
| 2      | 2335           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 7,331,550   | 2,316 Animation, 56 U32 List, 56 U64 List, 79 Animation Event, 6 List Pair, 5 List Entry, 3 List Weight, 3 List Group, 237 Mesh Part, 1,224 Effect Attachment, 1,239 Effect Data, 1,239 Effect, 219 Unknown Row, 32 Slot Entry, 1,077 Key Pair, 23,594 Branch Row, 2,035 Branch, 51,916 Action Row B, 21,849 Action Data, 21,849 Element Link, 21,849 Action, 163 Package, 10,096 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 2      | 2335           | `pc_actionchartpackagepcraw.paac`                                 | 131,414,437 | 466,462 Extra Condition, 367,472 Wide List, 595,838 Condition Set, 94,325 Condition Record, 105,396 U16 List, 767 Order Fields, 337,784 Frame Event, 416 Jump Fields, 120,843 Effect Attachment, 115,592 Effect Data, 115,389 Effect Fields, 54,910 Data Fields, 4,171 Switch Fields, 904 Weapon Fields, 840 Weapon Mesh Fields, 2,223 Mesh Fields, 11,509 Two Value Fields, 1,875 Name Data Fields, 5,476 Camera Fields, 108,188 Attack Skill Fields, 440 Switch Chain Fields, 2,425 Value Fields, 19,575 Attack Arrow Skill Fields, 203 Effect Ground Fields, 54 Two Byte Fields, 320 Lua Event Fields, 75 Sound Kill Fields, 86 Battle FX Fields, 44 Bubble Fields, 1,131 Attack Fields, 16 Switch Target Fields, 530 Light Fields, 2 Grenade Path Fields, 53 Camera Motion Fields, 1,155 Sword Trail Fields, 69 Byte Fields, 972 Decal Fields, 63 Model Animation Fields, 85 Attack Catch Fields, 46 Attack Throw Fields, 26 Glitter Fields, 1,123 Client Attack Fields, 9 Play Animation Fields, 1,891 Cannon Predict Fields, 15 Wave Fields, 20 Name Fields, 520 Attack Arrow Fields, 94,469 Element Parameters, 94,469 Element, 3,304 Element Group, 346,337 Element Record                                                                                                   | 8 to 250, 28 on average |
| 1      | 1704 to 1804   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,810       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 1      | 1704 to 1804   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,534,447   | 1,882 Animation, 54 U32 List, 54 U64 List, 91 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 120 Mesh Part, 885 Effect Attachment, 900 Effect Data, 900 Effect, 195 Unknown Row, 32 Slot Entry, 558 Key Pair, 19,155 Branch Row, 1,913 Branch, 53,320 Action Row B, 20,199 Action Data, 20,199 Element Link, 20,199 Action, 128 Package, 5,172 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 1      | 1784           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 6,239,372   | 1,919 Animation, 55 U32 List, 55 U64 List, 64 Animation Event, 6 List Pair, 5 List Entry, 3 List Weight, 3 List Group, 129 Mesh Part, 870 Effect Attachment, 885 Effect Data, 885 Effect, 195 Unknown Row, 32 Slot Entry, 776 Key Pair, 18,794 Branch Row, 1,742 Branch, 45,362 Action Row B, 18,925 Action Data, 18,925 Element Link, 18,925 Action, 127 Package, 10,935 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 22                      |
| 1      | 1784           | `pc_actionchartpackagepcraw.paac`                                 | 125,206,586 | 97,419 U16 List, 551,095 Condition Set, 87,411 Condition Record, 441,532 Extra Condition, 348,729 Wide List, 3,100 Switch Fields, 299,518 Frame Event, 498 Switch Chain Fields, 1,456 Mesh Fields, 1,725 Name Data Fields, 52,727 Data Fields, 763 Weapon Mesh Fields, 96,747 Effect Attachment, 93,857 Effect Data, 93,658 Effect Fields, 291 Lua Event Fields, 85 Battle FX Fields, 10,419 Two Value Fields, 762 Weapon Fields, 4,501 Camera Fields, 199 Effect Ground Fields, 2,022 Value Fields, 98,088 Attack Skill Fields, 533 Name Fields, 355 Jump Fields, 43 Bubble Fields, 1,082 Attack Fields, 55 Two Byte Fields, 20,606 Attack Arrow Skill Fields, 18 Switch Target Fields, 486 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,146 Sword Trail Fields, 69 Byte Fields, 960 Decal Fields, 27 Glitter Fields, 48 Model Animation Fields, 976 Client Attack Fields, 9 Play Animation Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 686 Attack Arrow Fields, 88 Attack Catch Fields, 42 Attack Throw Fields, 76,993 Element Parameters, 76,993 Element, 307,067 Element Record, 585 Element Group                                                                                                                                                   | 8 to 256, 28 on average |

| Layout | File                                                              | Known                | Unknown               |
| ------ | ----------------------------------------------------------------- | -------------------- | --------------------- |
| 6      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,381 B (39.2%)      | 3,690 B (60.8%)       |
| 6      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,123,773 B (38.3%)  | 5,034,994 B (61.7%)   |
| 6      | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 3,023,981 B (37.2%)  | 5,105,332 B (62.8%)   |
| 6      | `pc_actionchartpackagepcraw.paac`                                 | 29,414,346 B (21.7%) | 106,100,810 B (78.3%) |
| 5      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,381 B (39.2%)      | 3,690 B (60.8%)       |
| 5      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,114,020 B (38.4%)  | 4,989,814 B (61.6%)   |
| 5      | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 3,014,228 B (37.4%)  | 5,052,000 B (62.6%)   |
| 5      | `pc_actionchartpackagepcraw.paac`                                 | 29,257,242 B (21.7%) | 105,662,606 B (78.3%) |
| 4      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,221 B (36.6%)      | 3,846 B (63.4%)       |
| 4      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,066,696 B (38.8%)  | 4,839,686 B (61.2%)   |
| 4      | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 2,948,471 B (37.7%)  | 4,864,767 B (62.3%)   |
| 4      | `pc_actionchartpackagepcraw.paac`                                 | 27,154,751 B (20.5%) | 105,008,652 B (79.5%) |
| 3      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,381 B (39.3%)      | 3,677 B (60.7%)       |
| 3      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,952,049 B (38.9%)  | 4,633,285 B (61.1%)   |
| 3      | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 2,844,340 B (37.9%)  | 4,663,155 B (62.1%)   |
| 3      | `pc_actionchartpackagepcraw.paac`                                 | 26,793,005 B (21.5%) | 98,034,244 B (78.5%)  |
| 2      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,079 B (35.7%)      | 3,741 B (64.3%)       |
| 2      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,106,775 B (40.0%)  | 4,662,376 B (60.0%)   |
| 2      | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 2,886,581 B (39.4%)  | 4,444,969 B (60.6%)   |
| 2      | `pc_actionchartpackagepcraw.paac`                                 | 26,071,591 B (19.8%) | 105,342,846 B (80.2%) |
| 1      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,419 B (35.5%)      | 4,391 B (64.5%)       |
| 1      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,620,538 B (40.1%)  | 3,913,909 B (59.9%)   |
| 1      | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 2,485,277 B (39.8%)  | 3,754,095 B (60.2%)   |
| 1      | `pc_actionchartpackagepcraw.paac`                                 | 24,735,937 B (19.8%) | 100,470,649 B (80.2%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 6             | `2e992221911f`  |
| 3537   | Layout 5             | `2e992221911f`  |
| 3483   | Layout 5             | `2e992221911f`  |
| 3482   | Layout 5             | `2e992221911f`  |
| 3474   | Layout 5             | `2e992221911f`  |
| 3473   | Layout 5             | `2e992221911f`  |
| 3464   | Layout 5             | `2e992221911f`  |
| 3458   | Layout 5             | `2e992221911f`  |
| 3454   | Layout 5             | `2e992221911f`  |
| 3444   | No documented layout | `2e992221911f`  |
| 3435   | No documented layout | `2e992221911f`  |
| 3426   | No documented layout | `2e992221911f`  |
| 3418   | No documented layout | `2e992221911f`  |
| 3412   | No documented layout | `2e992221911f`  |
| 3402   | No documented layout | `2e992221911f`  |
| 3396   | No documented layout | `2e992221911f`  |
| 3387   | No documented layout | `2e992221911f`  |
| 3381   | Layout 4             | `2e992221911f`  |
| 3373   | Layout 4             | `2e992221911f`  |
| 3364   | Layout 4             | `2e992221911f`  |
| 3356   | Layout 4             | `2e992221911f`  |
| 3349   | Layout 4             | `2e992221911f`  |
| 3342   | Layout 4             | `2e992221911f`  |
| 3335   | Layout 4             | `2e992221911f`  |
| 3326   | Layout 4             | `2e992221911f`  |
| 3321   | Layout 4             | `2e992221911f`  |
| 3314   | Layout 4             | `2e992221911f`  |
| 3303   | Layout 4             | `2e992221911f`  |
| 3302   | Layout 4             | `2e992221911f`  |
| 3293   | Layout 4             | `2e992221911f`  |
| 3283   | Layout 4             | `2e992221911f`  |
| 3275   | Layout 4             | `2e992221911f`  |
| 3267   | Layout 4             | `2e992221911f`  |
| 3258   | Layout 4             | `2e992221911f`  |
| 3251   | Layout 4             | `2e992221911f`  |
| 3242   | Layout 4             | `2e992221911f`  |
| 3235   | Layout 4             | `2e992221911f`  |
| 3229   | Layout 4             | `2e992221911f`  |
| 3212   | Layout 4             | `2e992221911f`  |
| 3203   | Layout 4             | `2e992221911f`  |
| 3193   | Layout 4             | `2e992221911f`  |
| 3186   | Layout 4             | `2e992221911f`  |
| 3177   | Layout 4             | `2e992221911f`  |
| 3169   | Layout 4             | `2e992221911f`  |
| 3158   | Layout 4             | `2e992221911f`  |
| 3151   | Layout 4             | `2e992221911f`  |
| 3144   | Layout 4             | `2e992221911f`  |
| 3133   | Layout 4             | `2e992221911f`  |
| 3125   | Layout 4             | `2e992221911f`  |
| 3118   | Layout 4             | `2e992221911f`  |
| 3111   | Layout 4             | `2e992221911f`  |
| 3103   | Layout 4             | `2e992221911f`  |
| 3095   | Layout 4             | `2e992221911f`  |
| 3086   | Layout 4             | `2e992221911f`  |
| 3072   | Layout 4             | `2e992221911f`  |
| 3062   | Layout 4             | `2e992221911f`  |
| 3052   | Layout 4             | `2e992221911f`  |
| 3045   | Layout 4             | `2e992221911f`  |
| 3037   | Layout 4             | `2e992221911f`  |
| 3030   | Layout 4             | `2e992221911f`  |
| 3021   | Layout 4             | `2e992221911f`  |
| 3012   | Layout 4             | `2e992221911f`  |
| 3002   | Layout 4             | `2e992221911f`  |
| 2995   | Layout 4             | `2e992221911f`  |
| 2987   | Layout 4             | `2e992221911f`  |
| 2978   | Layout 4             | `2e992221911f`  |
| 2970   | Layout 4             | `2e992221911f`  |
| 2959   | Layout 4             | `2e992221911f`  |
| 2951   | Layout 4             | `2e992221911f`  |
| 2942   | Layout 4             | `2e992221911f`  |
| 2935   | Layout 4             | `2e992221911f`  |
| 2932   | Layout 4             | `2e992221911f`  |
| 2923   | Layout 3             | `2e992221911f`  |
| 2919   | Layout 3             | `2e992221911f`  |
| 2907   | Layout 3             | `2e992221911f`  |
| 2900   | Layout 3             | `2e992221911f`  |
| 2891   | Layout 3             | `2e992221911f`  |
| 2882   | Layout 3             | `2e992221911f`  |
| 2872   | Layout 3             | `2e992221911f`  |
| 2863   | Layout 3             | `2e992221911f`  |
| 2855   | Layout 3             | `2e992221911f`  |
| 2849   | Layout 3             | `2e992221911f`  |
| 2844   | Layout 3             | `2e992221911f`  |
| 2834   | Layout 3             | `2e992221911f`  |
| 2825   | Layout 3             | `2e992221911f`  |
| 2819   | Layout 3             | `2e992221911f`  |
| 2811   | Layout 3             | `2e992221911f`  |
| 2803   | Layout 3             | `2e992221911f`  |
| 2794   | Layout 3             | `2e992221911f`  |
| 2783   | Layout 3             | `2e992221911f`  |
| 2774   | Layout 3             | `2e992221911f`  |
| 2765   | Layout 3             | `2e992221911f`  |
| 2756   | Layout 3             | `2e992221911f`  |
| 2750   | Layout 3             | `2e992221911f`  |
| 2743   | Layout 3             | `2e992221911f`  |
| 2736   | Layout 3             | `2e992221911f`  |
| 2726   | Layout 3             | `2e992221911f`  |
| 2717   | Layout 3             | `2e992221911f`  |
| 2709   | Layout 3             | `2e992221911f`  |
| 2703   | Layout 3             | `2e992221911f`  |
| 2695   | Layout 3             | `2e992221911f`  |
| 2684   | Layout 3             | `2e992221911f`  |
| 2672   | Layout 3             | `2e992221911f`  |
| 2665   | Layout 3             | `2e992221911f`  |
| 2657   | Layout 3             | `2e992221911f`  |
| 2649   | Layout 3             | `2e992221911f`  |
| 2644   | Layout 3             | `2e992221911f`  |
| 2637   | Layout 3             | `2e992221911f`  |
| 2629   | Layout 3             | `2e992221911f`  |
| 2619   | No documented layout | `2e992221911f`  |
| 2612   | No documented layout | `2e992221911f`  |
| 2606   | No documented layout | `2e992221911f`  |
| 2602   | No documented layout | `2e992221911f`  |
| 2601   | No documented layout | `2e992221911f`  |
| 2592   | No documented layout | `2e992221911f`  |
| 2583   | No documented layout | `2e992221911f`  |
| 2575   | No documented layout | `2e992221911f`  |
| 2567   | No documented layout | `2e992221911f`  |
| 2560   | No documented layout | `2e992221911f`  |
| 2553   | No documented layout | `2e992221911f`  |
| 2545   | No documented layout | `2e992221911f`  |
| 2538   | No documented layout | `2e992221911f`  |
| 2529   | No documented layout | `2e992221911f`  |
| 2519   | No documented layout | `2e992221911f`  |
| 2513   | No documented layout | `2e992221911f`  |
| 2510   | No documented layout | `2e992221911f`  |
| 2507   | No documented layout | `2e992221911f`  |
| 2503   | No documented layout | `2e992221911f`  |
| 2498   | No documented layout | `2e992221911f`  |
| 2492   | No documented layout | `2e992221911f`  |
| 2487   | No documented layout | `2e992221911f`  |
| 2480   | No documented layout | `2e992221911f`  |
| 2474   | No documented layout | `2e992221911f`  |
| 2468   | No documented layout | `2e992221911f`  |
| 2460   | No documented layout | `2e992221911f`  |
| 2453   | No documented layout | `2e992221911f`  |
| 2444   | No documented layout | `2e992221911f`  |
| 2438   | No documented layout | `2e992221911f`  |
| 2434   | No documented layout | `2e992221911f`  |
| 2429   | No documented layout | `2e992221911f`  |
| 2421   | No documented layout | `2e992221911f`  |
| 2414   | No documented layout | `2e992221911f`  |
| 2407   | No documented layout | `2e992221911f`  |
| 2401   | No documented layout | `2e992221911f`  |
| 2397   | No documented layout | `2e992221911f`  |
| 2393   | No documented layout | `2e992221911f`  |
| 2384   | No documented layout | `2e992221911f`  |
| 2378   | No documented layout | `2e992221911f`  |
| 2372   | Layout 2             | `2e992221911f`  |
| 2358   | Layout 2             | `2e992221911f`  |
| 2352   | Layout 2             | `2e992221911f`  |
| 2347   | Layout 2             | `2e992221911f`  |
| 2343   | Layout 2             | `2e992221911f`  |
| 2335   | Layout 2             | `2e992221911f`  |
| 2327   | Layout 2             | `2e992221911f`  |
| 2324   | Layout 2             | `2e992221911f`  |
| 2319   | Layout 2             | `2e992221911f`  |
| 2313   | Layout 2             | `2e992221911f`  |
| 2308   | Layout 2             | `2e992221911f`  |
| 2302   | Layout 2             | `2e992221911f`  |
| 2295   | Layout 2             | `2e992221911f`  |
| 2290   | Layout 2             | `2e992221911f`  |
| 2284   | Layout 2             | `2e992221911f`  |
| 2276   | Layout 2             | `2e992221911f`  |
| 2269   | Layout 2             | `2e992221911f`  |
| 2259   | Layout 2             | `2e992221911f`  |
| 2250   | Layout 2             | `2e992221911f`  |
| 2243   | Layout 2             | `2e992221911f`  |
| 2235   | Layout 2             | `2e992221911f`  |
| 2229   | Layout 2             | `2e992221911f`  |
| 2224   | Layout 2             | `2e992221911f`  |
| 2218   | Layout 2             | `2e992221911f`  |
| 2215   | Layout 2             | `2e992221911f`  |
| 2207   | Layout 2             | `2e992221911f`  |
| 2203   | Layout 2             | `2e992221911f`  |
| 2196   | Layout 2             | `2e992221911f`  |
| 2192   | Layout 2             | `2e992221911f`  |
| 2189   | Layout 2             | `2e992221911f`  |
| 2183   | Layout 2             | `2e992221911f`  |
| 2179   | Layout 2             | `2e992221911f`  |
| 2171   | Layout 2             | `2e992221911f`  |
| 2163   | Layout 2             | `2e992221911f`  |
| 2156   | Layout 2             | `2e992221911f`  |
| 2151   | Layout 2             | `2e992221911f`  |
| 2147   | Layout 2             | `2e992221911f`  |
| 2142   | Layout 2             | `2e992221911f`  |
| 2138   | Layout 2             | `2e992221911f`  |
| 2134   | Layout 2             | `2e992221911f`  |
| 2130   | Layout 2             | `2e992221911f`  |
| 2122   | Layout 2             | `2e992221911f`  |
| 2107   | Layout 2             | `2e992221911f`  |
| 2098   | Layout 2             | `2e992221911f`  |
| 2089   | Layout 2             | `2e992221911f`  |
| 2081   | Layout 2             | `2e992221911f`  |
| 2073   | Layout 2             | `2e992221911f`  |
| 2067   | Layout 2             | `2e992221911f`  |
| 2063   | Layout 2             | `2e992221911f`  |
| 2059   | Layout 2             | `2e992221911f`  |
| 2052   | Layout 2             | `2e992221911f`  |
| 2044   | Layout 2             | `2e992221911f`  |
| 2039   | Layout 2             | `2e992221911f`  |
| 2032   | Layout 2             | `2e992221911f`  |
| 2025   | Layout 2             | `2e992221911f`  |
| 2011   | Layout 2             | `2e992221911f`  |
| 2005   | Layout 2             | `2e992221911f`  |
| 2000   | Layout 2             | `2e992221911f`  |
| 1996   | Layout 2             | `2e992221911f`  |
| 1991   | Layout 2             | `2e992221911f`  |
| 1985   | No documented layout | `2e992221911f`  |
| 1980   | No documented layout | `2e992221911f`  |
| 1969   | No documented layout | `2e992221911f`  |
| 1964   | No documented layout | `2e992221911f`  |
| 1958   | No documented layout | `2e992221911f`  |
| 1950   | No documented layout | `2e992221911f`  |
| 1945   | No documented layout | `2e992221911f`  |
| 1937   | No documented layout | `2e992221911f`  |
| 1933   | No documented layout | `2e992221911f`  |
| 1927   | No documented layout | `2e992221911f`  |
| 1921   | No documented layout | `2e992221911f`  |
| 1914   | No documented layout | `2e992221911f`  |
| 1908   | No documented layout | `2e992221911f`  |
| 1897   | No documented layout | `2e992221911f`  |
| 1892   | No documented layout | `2e992221911f`  |
| 1886   | No documented layout | `2e992221911f`  |
| 1881   | No documented layout | `2e992221911f`  |
| 1871   | No documented layout | `2e992221911f`  |
| 1866   | No documented layout | `2e992221911f`  |
| 1862   | No documented layout | `2e992221911f`  |
| 1854   | No documented layout | `2e992221911f`  |
| 1846   | No documented layout | `2e992221911f`  |
| 1838   | No documented layout | `2e992221911f`  |
| 1832   | No documented layout | `2e992221911f`  |
| 1826   | No documented layout | `2e992221911f`  |
| 1822   | No documented layout | `2e992221911f`  |
| 1818   | No documented layout | `2e992221911f`  |
| 1804   | Layout 1             | `2e992221911f`  |
| 1794   | Layout 1             | `2e992221911f`  |
| 1790   | Layout 1             | `2e992221911f`  |
| 1784   | Layout 1             | `2e992221911f`  |
| 1774   | Layout 1             | `2e992221911f`  |
| 1771   | Layout 1             | `2e992221911f`  |
| 1762   | Layout 1             | `2e992221911f`  |
| 1759   | Layout 1             | `2e992221911f`  |
| 1754   | Layout 1             | `2e992221911f`  |
| 1749   | Layout 1             | `2e992221911f`  |
| 1743   | Layout 1             | `2e992221911f`  |
| 1737   | Layout 1             | `2e992221911f`  |
| 1731   | Layout 1             | `2e992221911f`  |
| 1725   | Layout 1             | `2e992221911f`  |
| 1717   | Layout 1             | `2e992221911f`  |
| 1710   | Layout 1             | `2e992221911f`  |
| 1704   | Layout 1             | `2e992221911f`  |
| 1698   | No documented layout | `2e992221911f`  |
| 1690   | No documented layout | `2e992221911f`  |
| 1685   | No documented layout | `2e992221911f`  |
| 1680   | No documented layout | `2e992221911f`  |
| 1674   | No documented layout | `2e992221911f`  |
| 1668   | No documented layout | `2e992221911f`  |
| 1659   | No documented layout | `2e992221911f`  |
| 1649   | No documented layout | `2e992221911f`  |
| 1642   | No documented layout | `2e992221911f`  |
| 1636   | No documented layout | `2e992221911f`  |
| 1628   | No documented layout | `2e992221911f`  |
| 1622   | No documented layout | `2e992221911f`  |
| 1614   | No documented layout | `2e992221911f`  |
| 1608   | No documented layout | `2e992221911f`  |
| 1602   | No documented layout | `2e992221911f`  |
| 1598   | No documented layout | `2e992221911f`  |
| 1594   | No documented layout | `2e992221911f`  |
| 1590   | No documented layout | `2e992221911f`  |
| 1587   | No documented layout | `2e992221911f`  |
| 1584   | No documented layout | `2e992221911f`  |
| 1579   | No documented layout | `2e992221911f`  |
| 1572   | No documented layout | `2e992221911f`  |
| 1565   | No documented layout | `2e992221911f`  |
| 1559   | No documented layout | `2e992221911f`  |
| 1554   | No documented layout | `2e992221911f`  |
| 1547   | No documented layout | `2e992221911f`  |
| 1537   | No documented layout | `2e992221911f`  |
| 1529   | No documented layout | `2e992221911f`  |
| 1524   | No documented layout | `2e992221911f`  |
| 1519   | No documented layout | `2e992221911f`  |
| 1509   | No documented layout | `2e992221911f`  |
| 1506   | No documented layout | `2e992221911f`  |
| 1504   | No documented layout | `2e992221911f`  |
| 1500   | No documented layout | `2e992221911f`  |
| 1493   | No documented layout | `2e992221911f`  |
| 1489   | No documented layout | `2e992221911f`  |
| 1485   | No documented layout | `2e992221911f`  |
| 1481   | No documented layout | `2e992221911f`  |
| 1474   | No documented layout | `2e992221911f`  |
| 1466   | No documented layout | `2e992221911f`  |
| 1462   | No documented layout | `2e992221911f`  |
| 1459   | No documented layout | `2e992221911f`  |
| 1453   | No documented layout | `2e992221911f`  |
| 1450   | No documented layout | `2e992221911f`  |
| 1445   | No documented layout | `2e992221911f`  |
| 1439   | No documented layout | `2e992221911f`  |
| 1433   | No documented layout | `2e992221911f`  |
| 1430   | No documented layout | `2e992221911f`  |
| 1426   | No documented layout | `2e992221911f`  |
| 1421   | No documented layout | `2e992221911f`  |
| 1417   | No documented layout | `2e992221911f`  |
| 1416   | No documented layout | `2e992221911f`  |
| 1409   | No documented layout | `2e992221911f`  |
| 1405   | No documented layout | `2e992221911f`  |
| 1401   | No documented layout | `2e992221911f`  |
| 1396   | No documented layout | `2e992221911f`  |
| 1391   | No documented layout | `2e992221911f`  |
| 1390   | No documented layout | `2e992221911f`  |
| 1386   | No documented layout | `2e992221911f`  |
| 1381   | No documented layout | `2e992221911f`  |
| 1379   | No documented layout | `2e992221911f`  |
| 1372   | No documented layout | `2e992221911f`  |
| 1366   | No documented layout | `2e992221911f`  |
| 1364   | No documented layout | `2e992221911f`  |
| 1363   | No documented layout | `2e992221911f`  |
| 1360   | No documented layout | `2e992221911f`  |
| 1358   | No documented layout | `2e992221911f`  |
| 1355   | No documented layout | `2e992221911f`  |
| 1351   | No documented layout | `2e992221911f`  |
| 1348   | No documented layout | `2e992221911f`  |
| 1346   | No documented layout | `2e992221911f`  |
| 1341   | No documented layout | `2e992221911f`  |
| 1340   | No documented layout | `2e992221911f`  |
| 1338   | No documented layout | `2e992221911f`  |
| 1335   | No documented layout | `2e992221911f`  |
| 1333   | No documented layout | `2e992221911f`  |
| 1329   | No documented layout | `2e992221911f`  |
| 1327   | No documented layout | `2e992221911f`  |
| 1324   | No documented layout | `2e992221911f`  |
| 1321   | No documented layout | `2e992221911f`  |
| 1319   | No documented layout | `2e992221911f`  |
| 1318   | No documented layout | `2e992221911f`  |
| 1316   | No documented layout | `2e992221911f`  |
| 1313   | No documented layout | `2e992221911f`  |
| 1311   | No documented layout | `2e992221911f`  |
| 1309   | No documented layout | `2e992221911f`  |
| 1304   | No documented layout | `2e992221911f`  |
| 1292   | No documented layout | `2e992221911f`  |
| 1286   | No documented layout | `2e992221911f`  |
| 1280   | No documented layout | `2e992221911f`  |
| 1276   | No documented layout | `2e992221911f`  |
| 1267   | No documented layout | `2e992221911f`  |
| 1261   | No documented layout | `2e992221911f`  |
| 1256   | No documented layout | `2e992221911f`  |
| 1250   | No documented layout | `2e992221911f`  |
| 1246   | No documented layout | `2e992221911f`  |
| 1239   | No documented layout | `2e992221911f`  |
| 1230   | No documented layout | `2e992221911f`  |
| 1226   | No documented layout | `2e992221911f`  |
| 1220   | No documented layout | `2e992221911f`  |
| 1217   | No documented layout | `2e992221911f`  |
| 1211   | No documented layout | `2e992221911f`  |
| 1210   | No documented layout | `2e992221911f`  |
| 1208   | No documented layout | `2e992221911f`  |
| 1203   | No documented layout | `2e992221911f`  |
| 1197   | No documented layout | `2e992221911f`  |
| 1194   | No documented layout | `2e992221911f`  |
| 1192   | No documented layout | `2e992221911f`  |
| 1187   | No documented layout | `2e992221911f`  |
| 1183   | No documented layout | `2e992221911f`  |
| 1177   | No documented layout | `2e992221911f`  |
| 1173   | No documented layout | `2e992221911f`  |
| 1167   | No documented layout | `2e992221911f`  |
| 1164   | No documented layout | `2e992221911f`  |
| 1156   | No documented layout | `2e992221911f`  |
| 1149   | No documented layout | `2e992221911f`  |
| 1144   | No documented layout | `2e992221911f`  |
| 1137   | No documented layout | `2e992221911f`  |
| 1132   | No documented layout | `2e992221911f`  |
| 1127   | No documented layout | `2e992221911f`  |
| 1122   | No documented layout | `2e992221911f`  |
| 1118   | No documented layout | `2e992221911f`  |
| 1114   | No documented layout | `2e992221911f`  |
| 1109   | No documented layout | `2e992221911f`  |
| 1102   | No documented layout | `2e992221911f`  |
| 1096   | No documented layout | `2e992221911f`  |
| 1088   | No documented layout | `2e992221911f`  |
| 1081   | No documented layout | `2e992221911f`  |
| 1076   | No documented layout | `2e992221911f`  |
| 1069   | No documented layout | `2e992221911f`  |
| 1064   | No documented layout | `2e992221911f`  |
| 1058   | No documented layout | `2e992221911f`  |
| 1051   | No documented layout | `2e992221911f`  |
| 1044   | No documented layout | `2e992221911f`  |
| 1036   | No documented layout | `2e992221911f`  |
| 1026   | No documented layout | `2e992221911f`  |
| 1016   | No documented layout | `2e992221911f`  |
| 1009   | No documented layout | `2e992221911f`  |
| 1005   | No documented layout | `2e992221911f`  |
| 1000   | No documented layout | `2e992221911f`  |
| 998    | No documented layout | `2e992221911f`  |
| 990    | No documented layout | `2e992221911f`  |
| 979    | No documented layout | `2e992221911f`  |
| 972    | No documented layout | `2e992221911f`  |
| 963    | No documented layout | `2e992221911f`  |
| 955    | No documented layout | `2e992221911f`  |
| 946    | No documented layout | `2e992221911f`  |
| 938    | No documented layout | `2e992221911f`  |
| 927    | No documented layout | `2e992221911f`  |
| 911    | No documented layout | `2e992221911f`  |
| 904    | No documented layout | `2e992221911f`  |
| 899    | No documented layout | `2e992221911f`  |
| 894    | No documented layout | `2e992221911f`  |
| 885    | No documented layout | `2e992221911f`  |
| 879    | No documented layout | `2e992221911f`  |
| 872    | No documented layout | `2e992221911f`  |
| 864    | No documented layout | `2e992221911f`  |
| 855    | No documented layout | `2e992221911f`  |
| 853    | No documented layout | `2e992221911f`  |
| 845    | No documented layout | `2e992221911f`  |
| 837    | No documented layout | `2e992221911f`  |
| 829    | No documented layout | `2e992221911f`  |
| 822    | No documented layout | `2e992221911f`  |
| 814    | No documented layout | `2e992221911f`  |
| 805    | No documented layout | `2e992221911f`  |
| 794    | No documented layout | `2e992221911f`  |
| 787    | No documented layout | `2e992221911f`  |
| 780    | No documented layout | `2e992221911f`  |
| 771    | No documented layout | `2e992221911f`  |
| 760    | No documented layout | `2e992221911f`  |
| 748    | No documented layout | `2e992221911f`  |
| 741    | No documented layout | `2e992221911f`  |
| 736    | No documented layout | `2e992221911f`  |
| 731    | No documented layout | `2e992221911f`  |
| 723    | No documented layout | `2e992221911f`  |
| 711    | No documented layout | `2e992221911f`  |
| 707    | No documented layout | `2e992221911f`  |
| 697    | No documented layout | `2e992221911f`  |
| 689    | No documented layout | `2e992221911f`  |
| 683    | No documented layout | `2e992221911f`  |
| 678    | No documented layout | `2e992221911f`  |
| 670    | No documented layout | `2e992221911f`  |
| 661    | No documented layout | `2e992221911f`  |
| 656    | No documented layout | `2e992221911f`  |
| 652    | No documented layout | `2e992221911f`  |
| 643    | No documented layout | `2e992221911f`  |
| 637    | No documented layout | `2e992221911f`  |
| 630    | No documented layout | `2e992221911f`  |
| 627    | No documented layout | `2e992221911f`  |
| 621    | No documented layout | `2e992221911f`  |
| 617    | No documented layout | `2e992221911f`  |
| 615    | No documented layout | `2e992221911f`  |
| 606    | No documented layout | `2e992221911f`  |
| 599    | No documented layout | `2e992221911f`  |
| 592    | No documented layout | `2e992221911f`  |
| 586    | No documented layout | `2e992221911f`  |
| 577    | No documented layout | `2e992221911f`  |
| 569    | No documented layout | `2e992221911f`  |
| 561    | No documented layout | `2e992221911f`  |
| 554    | No documented layout | `2e992221911f`  |
| 542    | No documented layout | `2e992221911f`  |
| 532    | No documented layout | `2e992221911f`  |
| 531    | No documented layout | `2e992221911f`  |
| 526    | No documented layout | `2e992221911f`  |
| 521    | No documented layout | `2e992221911f`  |
| 517    | No documented layout | `2e992221911f`  |
| 510    | No documented layout | `2e992221911f`  |
| 508    | No documented layout | `2e992221911f`  |
| 504    | No documented layout | `2e992221911f`  |
| 497    | No documented layout | `2e992221911f`  |
| 491    | No documented layout | `2e992221911f`  |
| 485    | No documented layout | `2e992221911f`  |
| 478    | No documented layout | `2e992221911f`  |
| 472    | No documented layout | `2e992221911f`  |
| 466    | No documented layout | `2e992221911f`  |
| 457    | No documented layout | `2e992221911f`  |
| 452    | No documented layout | `2e992221911f`  |
| 449    | No documented layout | `2e992221911f`  |
| 435    | No documented layout | `2e992221911f`  |

<!-- versions:end -->

## Companion Files

| File | Required | Role |
| --- | --- | --- |
| [`actionchartheader.paach`](actionchartheader_paach.md) | Optional | Flag bytes per chart, keyed by the chart's path hash |
| `pc/pc_actionchartpackagepcraw.paac` | Optional | Shared condition records, frame events and elements of the `pc/` charts |
| [`pcactionpackagename.bss`](../bss/pcactionpackagename_bss.md) | Optional | Names the packages of the class charts by the same path hash |

All multi-byte values are little-endian. A `_ref` field is a u32 index into
the PABR string table at the end of the file. Every hash here is lookup3
`hashlittle` with seed `810718` (`0xC5EDE`) over the ASCII text.

## Layout 6

Client 3561 widened the character keys of Order Fields, the only structure that
changed, to u32. On that client the PcRaw file reads to its last byte, and of
the 8,175 other charts all but the 9 in Open Questions read with one of the
layouts.

### File Layout

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | char[4] | magic | ASCII `PABR` |
| `+0x04` | u32 | version | `1`; the 1784 loader stops on any other value |
| `+0x08` | u8 | uses_shared_tables | `1` on every class chart. In the 1784 loader a chart whose path starts with `pc/` and has this set takes its condition records from `pc_actionchartpackagepcraw.paac` |
| `+0x09` | u64 | animation_count | |
| `+0x11` | Animation[animation_count] | animations | See Animation |
| `animations+0x00` | List Block | unknown_list_block | See List Block |
| `unknown_list_block+0x00` | u64 | skeleton_count | `1` on every chart checked |
| `unknown_list_block+0x08` | Skeleton[skeleton_count] | skeletons | See Skeleton |
| `skeletons+0x00` | u64 | unknown_pair_count | `0` on every chart checked |
| `skeletons+0x08` | String Pair[unknown_pair_count] | unknown_pairs | See String Pair |
| `unknown_pairs+0x00` | u64 | mesh_group_count | |
| `unknown_pairs+0x08` | Mesh Group[mesh_group_count] | mesh_groups | See Mesh Group |
| `mesh_groups+0x00` | u64 | effect_count | |
| `mesh_groups+0x08` | Effect[effect_count] | effects | See Effect |
| `effects+0x00` | u64 | unknown_entry_count | |
| `effects+0x08` | Keyed Entry[unknown_entry_count] | unknown_entries | See Keyed Entry |
| `unknown_entries+0x00` | u64 | unknown_row_count | |
| `unknown_entries+0x08` | Unknown Row[unknown_row_count] | unknown_rows | See Unknown Row |
| `unknown_rows+0x00` | u32 | unknown_str_ref | A name such as `PC_FX_2_Ranger` or `Object_Script_CashShop` |
| `unknown_rows+0x04` | u32 | unknown_rows_04 | |
| `unknown_rows+0x08` | u8 | str_ref_count | |
| `unknown_rows+0x09` | u32[str_ref_count] | unknown_str_refs | |
| `unknown_str_refs+0x00` | u32 | unknown_str_refs_00 | |
| `unknown_str_refs+0x04` | Slot Entry[42] | slots | Always 42 entries; the 1784 loader reads 32. See Slot Entry |
| `slots+0x00` | u8 | has_hit_parts | |
| `slots+0x01` | Hit Parts if has_hit_parts = 1 | hit_parts | See Hit Parts |
| `hit_parts+0x00` | u64 | condition_count | `0` on the class charts, which use the shared records |
| `hit_parts+0x08` | Condition Record[condition_count] | conditions | See Condition Record |
| `conditions+0x00` | u32 | event_count | `0` on the class charts |
| `conditions+0x04` | Frame Event[event_count] | events | See Frame Event |
| `events+0x00` | u64 | package_count | 139 or 140 on a class chart, `1` on the other charts checked |
| `events+0x08` | Package[package_count] | packages | See Package |
| `packages+0x00` | u32 | version_end | `1`; the 1784 loader checks it like `version` |
| `packages+0x04` | String Table | string_table | See String Table |
| `EOF-0x08` | u32 | table_start | Offset of the string table |
| `EOF-0x04` | u32 | zero | Always `0` |

### `pc_actionchartpackagepcraw.paac`

`character/binaryactionchart/pc/pc_actionchartpackagepcraw.paac`, the shared
tables of the class charts (1784 loader `0x1417d3200`). It reads to its last
byte with the structures of its client's layout. On client 3537 it holds
102,055 condition records, 327,266 frame events and 102,748 elements in 3,347
groups (134,919,848 bytes); client 3483's copy reads the same way (101,452
records, 325,134 events, 102,434 elements in 3,346 groups). On client 1784 it
holds 87,411 condition records, 299,518 frame events and 76,993 elements in
585 groups (125,206,586 bytes).

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | char[4] | magic | ASCII `PABR` |
| `+0x04` | u32 | version | `1` |
| `+0x08` | u64 | condition_count | The records a class chart's Branch `condition_indexes` point at |
| `+0x10` | Condition Record[condition_count] | conditions | |
| `conditions+0x00` | u32 | event_count | |
| `conditions+0x04` | Frame Event[event_count] | events | |
| `events+0x00` | u64 | element_group_count | |
| `events+0x08` | Element Group[element_group_count] | element_groups | |
| `element_groups+0x00` | u32 | version_end | `1` |
| `element_groups+0x04` | String Table | string_table | |
| `EOF-0x08` | u32 | table_start | Offset of the string table |
| `EOF-0x04` | u32 | zero | Always `0` |

### Element Group (variable: 12 bytes + elements)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | key | 64 of the 585 keys are `pcactionpackagename.bss` package hashes (client 1784); a class chart Action's `element_group_key` |
| `+0x04` | u64 | element_count | |
| `+0x0C` | Element[element_count] | elements | |

### Animation (variable: 24 bytes + lists and events)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | name_hash | Hash of the text at `name_ref` (`Ani_Start` is `0x137D2BFB`) |
| `+0x04` | u32 | unknown_str_ref_04 | `DEFAULT` on the entries checked |
| `+0x08` | u32 | name_ref | Animation name, such as `Ani_Att_Shoot` |
| `+0x0C` | u32 | clip_ref | `.paa` clip path, such as `1_PC/3_PEW/PEW_00_01_BS_Att_Shoot_00.paa` |
| `+0x10` | u16 | unknown_10 | |
| `+0x12` | bytes[24] if unknown_10 != 0 | unknown_12 | Starts with `name_hash` on the entries checked |
| `unknown_12+0x00` | u8 | has_u32_list | |
| `unknown_12+0x01` | U32 List if has_u32_list = 1 | unknown_u32_list | Starts with `name_hash` on the entries checked |
| `unknown_u32_list+0x00` | u8 | has_u64_list | |
| `unknown_u32_list+0x01` | U64 List if has_u64_list = 1 | unknown_u64_list | |
| `unknown_u64_list+0x00` | u32 | event_count | |
| `unknown_u64_list+0x04` | Animation Event[event_count] | events | See Animation Event |

### U32 List (variable: 8 bytes + values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | value_count | |
| `+0x08` | u32[value_count] | values | |

### U64 List (variable: 8 bytes + values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | value_count | |
| `+0x08` | u64[value_count] | values | `0` on the entries checked |

### Animation Event (36 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u16 | unknown_08 | |
| `+0x0A` | u16 | unknown_0a | |
| `+0x0C` | u16 | unknown_0c | |
| `+0x0E` | u32 | mesh_ref | A `.pac` path, such as `1_pc/3_pew/armor/9_upperbody/pew_10_ub_0009.pac` |
| `+0x12` | u16 | unknown_12 | |
| `+0x14` | u32 | unknown_14 | `0xFFFFFFFF` on the entries checked |
| `+0x18` | u32 | unknown_18 | `0xFFFFFFFF` on the entries checked |
| `+0x1C` | bytes[8] | unknown_1c | `0`; not in the 1784 loader |

### List Block (variable: 12 bytes + lists)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | first_count | |
| `+0x04` | List Pair[first_count] | first_pairs | |
| `first_pairs+0x00` | u32 | second_count | |
| `first_pairs+0x04` | List Pair[second_count] | second_pairs | |
| `second_pairs+0x00` | u32 | group_count | |
| `second_pairs+0x04` | List Group[group_count] | groups | |

### List Pair (8 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_04 | |

### List Group (variable: 12 bytes + entries and weights)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | entry_count | |
| `+0x08` | List Entry[entry_count] | entries | |
| `entries+0x00` | u32 | weight_count | |
| `entries+0x04` | List Weight[weight_count] | weights | |

### List Entry (12 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u16 | unknown_08 | |
| `+0x0A` | u16 | unknown_0a | |

### List Weight (8 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | f32 | unknown_04 | |

### Skeleton (variable: 32 bytes + rows and parameters)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | `0` on the charts checked |
| `+0x04` | u32 | unknown_str_ref_04 | `DEFAULT` on the charts checked |
| `+0x08` | u32 | skeleton_ref | `.pab` skeleton path, such as `12_Cash/C0000_Pearl/C0000_01.pab` |
| `+0x0C` | u32 | unknown_str_ref_0c | Empty text on the charts checked |
| `+0x10` | u64 | row_count | |
| `+0x18` | Skeleton Row[row_count] | rows | |
| `rows+0x00` | u64 | parameter_size | `30` on the charts checked |
| `rows+0x08` | bytes[parameter_size] | unknown_parameters | Starts with f32 `0.3`, `1.0`, `1.0`, `-1.0`, `-1.0` on the cash chart |

### Skeleton Row (54 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[54] | unknown_00 | |

### String Pair (12 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |

### Mesh Group (variable: 24 bytes + parts and parameters)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | `0` on the charts checked |
| `+0x04` | u32 | unknown_str_ref_04 | `DEFAULT` on the charts checked |
| `+0x08` | u64 | part_count | |
| `+0x10` | Mesh Part[part_count] | parts | |
| `parts+0x00` | u64 | parameter_size | |
| `parts+0x08` | bytes[parameter_size] | unknown_parameters | |

### Mesh Part (variable: 16 bytes + parameters)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | part_name_ref | A part name, such as `base_body` |
| `+0x04` | u32 | mesh_ref | The part's `.pac` path |
| `+0x08` | u64 | parameter_size | `18` on the parts checked |
| `+0x10` | bytes[parameter_size] | unknown_parameters | Starts with three `FF FF FF 00` words on the parts checked |

### Effect (variable: 4 bytes + effect)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | Effect Data | data | |

### Effect Data (variable: 132 bytes + attachments)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | effect_name_ref | Such as `ChainLightning01_PPM` |
| `+0x04` | u32 | unknown_str_ref_04 | Such as `CO_Empty` or `M_Sea_Summon_WaterBall_01` |
| `+0x08` | u64 | parameter_size | `116` on every effect read (93,857 effect events of the 1784 PcRaw file included), except four leftover charts of client 1784 with `106` (see Notes); the loader copies the bytes over a fixed block of the effect object |
| `+0x10` | bytes[112] | unknown_10 | Starts with f32 `1.0`, `1.0`, `1.0` |
| `+0x80` | u8 | attachment_count | Byte `0x70` of the parameters; the loader reads this many attachments |
| `+0x81` | bytes[3] | unknown_81 | |
| `+0x84` | Effect Attachment[attachment_count] | attachments | |

### Effect Attachment (56 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[48] | unknown_00 | Four groups of 12 bytes in the 1784 loader; f32 values |
| `+0x30` | u32 | bone_ref | A bone name, such as `Bip01` or `Bip01 Spine1`, or empty |
| `+0x34` | u32 | unknown_34 | f32 `1.0` on the attachments checked |

### Keyed Entry (variable: 4 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | i32 | key | |
| `+0x04` | Keyed Data if key != -1 | data | |

### Keyed Data (22 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32[4] | unknown_04 | |
| `+0x14` | u8 | unknown_14 | |
| `+0x15` | u8 | unknown_15 | |

### Unknown Row (20 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[20] | unknown_00 | Two u32 hashes then zeros on many rows |

### Slot Entry (variable: 1 byte + slot)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | has_slot | |
| `+0x01` | Slot if has_slot = 1 | slot | |

### Slot (120 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32[8] | unknown_00 | Read as eight u32; f32 `20.0`, `10.0` and `2.0` in some |
| `+0x20` | u8[42] | unknown_20 | One byte per slot index; 32 bytes in the 1784 loader |
| `+0x4A` | u8[42] | unknown_4a | One byte per slot index; 32 bytes in the 1784 loader |
| `+0x74` | u8[4] | unknown_74 | |

### Hit Parts (variable: 16 bytes + groups and bones)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | group_count | |
| `+0x08` | Hit Part Group[group_count] | groups | |
| `groups+0x00` | u64 | bone_count | |
| `groups+0x08` | u32[bone_count] | bone_refs | Every bone the groups name, sorted by name |

### Hit Part Group (variable: 16 bytes + parts)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | `0xFF00FFFF`, `0xFFFFFFFF`, `0xFFFF0000` or `0xFF00FF00`, colour-like |
| `+0x04` | u32 | unknown_04 | f32 such as `0.4` or `0.05`, or `0` |
| `+0x08` | u64 | part_count | |
| `+0x10` | Hit Part[part_count] | parts | |

### Hit Part (33 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | bone_ref | Such as `Bip01 Spine1` or `B_Mouth_UL` |
| `+0x04` | f32 | unknown_04 | `400.0`, `100.0`, `10.0` |
| `+0x08` | bytes[12] | unknown_08 | |
| `+0x14` | u32 | unknown_14 | Index of `bone_ref` in `bone_refs` on the charts checked |
| `+0x18` | u8 | unknown_18 | `0` to `3` |
| `+0x19` | u32 | unknown_19 | `1000000`, `15000000`, `45000000`, `120000000`; not in the 1784 loader |
| `+0x1D` | u32 | unknown_1d | `0`, `10` or `30`; not in the 1784 loader |

### Condition Record (variable: 19 bytes + sets and data)

A Condition Record is one transition of an action: an Action's
`transition_indexes` name the records the client tries for it, and the
record's `target_action` is the action it leads to when its Condition Sets
hold (checked in the game code of client 1784). On client 3537 and client
1784, every index of the `npc/` charts names a record of the same chart, and
every `target_action` names an action of that chart (see Notes).

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | has_byte_sets | |
| `+0x01` | Byte Sets if has_byte_sets = 1 | byte_sets | |
| `byte_sets+0x00` | u8 | set_count | |
| `byte_sets+0x01` | Condition Set[set_count] | sets | |
| `sets+0x00` | u32 | target_action | The action the transition leads to, by its base name (`WAIT`, `APPEAR`, `HIDE`, `CLEAR`) or by its full name (`HIDE_Idx20`). A chart with `<name>_Idx<n>` actions leads `X_Idx<n>` to `<target_action>_Idx<n>` (see Notes) |
| `sets+0x04` | u32 | unknown_str_ref_b | An action name or empty text |
| `sets+0x08` | u8 | has_unknown_extra | |
| `sets+0x09` | bytes[12] if has_unknown_extra = 1 | unknown_extra | |
| `unknown_extra+0x00` | u64 | data_size | `23` on the records checked |
| `unknown_extra+0x08` | bytes[data_size] | unknown_data | |

### Byte Sets (variable: 8 bytes + lists)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | Byte List if unknown_00 != 0 | first_list | |
| `first_list+0x00` | u32 | unknown_first_list_00 | |
| `first_list+0x04` | Byte List if unknown_first_list_00 != 0 | second_list | |

### Byte List (variable: 8 bytes + values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | value_count | |
| `+0x08` | u8[value_count] | values | |

### Condition Set (variable: 8 bytes + lists)

The 1784 client's `ge::ActionConditionSet_Client`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | U16 List if unknown_00 != 0 | condition_list | `RFBConArr` in the 1784 loader |
| `condition_list+0x00` | Wide List if unknown_04 != 0 | extra_condition_list | `RFBConExArr` in the 1784 loader |

### U16 List (variable: 8 bytes + values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | value_count | |
| `+0x08` | u16[value_count] | values | |

### Wide List (variable: 8 bytes + values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | value_count | |
| `+0x08` | Extra Condition[value_count] | values | See Extra Condition |

### Extra Condition (16 bytes)

One condition of a Condition Set's `extra_condition_list`. The client
reads the fields after `kind` by kind. The field names are those of kind
`0x61`, which compares the value `operand` names with `value` by `operator`
(checked in the game code of client 1784).

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | kind | See the kinds below |
| `+0x01` | bytes[3] | unknown_01 | `0` on every entry of the `npc/` charts that read on clients 1784 and 3537 |
| `+0x04` | u32 | operand | Kind `0x61` and `0x62`: a packed quest key, quest << 16 \| quest chain, as `packed_quest_id` in [`allquestlist.bss`](../bss/allquestlist_bss.md). `86653` (`0x0001527D`) is quest chain 21117, quest 1 |
| `+0x08` | u8 | operator | Kind `0x61`: `0` `==`, `1` `!=`, `2` `>`, `3` `<`, `4` `>=`, `5` `<=`. Some other kinds compare by the same operators with the operator at `+0x04` and the value at `+0x08` (checked in the game code of client 1784) |
| `+0x09` | bytes[3] | unknown_09 | `0` on every kind `0x61` entry of the `npc/` charts that read on clients 1784 and 3537 |
| `+0x0C` | u32 | value | Kind `0x61`: a quest state, see below |

| Kind | Meaning |
| --- | --- |
| `0x61` | The player's state of the quest `operand` names, compared with `value` by `operator` |
| `0x62` | The player has the quest `operand` names in progress (state `2` or `3`). `operator` and `value` are not read |

The quest state is a number from `0` to `4`. `0` is a quest the player has
not taken, `2` one in progress and `4` a cleared one (checked in the game
code of client 1784). `1` is a quest that is neither cleared nor in progress
and whose accept condition holds, and `3` a quest in progress that passes
one more check than state `2`. Neither has a name yet, see Open Questions.
The other kinds are not known.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Every type with events in the last column of that table is checked on client 3537; the others are read as on client 1784.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | `1.0`, `12.0`, `20.0` |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 155 | attack_fields | |
| `attack_fields+0x00` | Attack Skill Fields if type = 1 | attack_skill_fields | |
| `attack_skill_fields+0x00` | Attack Arrow Fields if type = 2 | attack_arrow_fields | |
| `attack_arrow_fields+0x00` | Attack Arrow Skill Fields if type = 3 | attack_arrow_skill_fields | |
| `attack_arrow_skill_fields+0x00` | Attack Catch Fields if type = 4 | attack_catch_fields | |
| `attack_catch_fields+0x00` | Attack Throw Fields if type = 5 | attack_throw_fields | |
| `attack_throw_fields+0x00` | Effect Fields if type = 6 | effect_fields | |
| `effect_fields+0x00` | Effect Ground Fields if type = 7 | effect_ground_fields | |
| `effect_ground_fields+0x00` | Switch Fields if type = 8 | switch_fields | |
| `switch_fields+0x00` | Switch Chain Fields if type = 9 | switch_chain_fields | |
| `switch_chain_fields+0x00` | Switch Target Fields if type = 10 | switch_target_fields | |
| `switch_target_fields+0x00` | Switch Change Fields if type = 12 | switch_change_fields | |
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 144 or type = 165 or type = 166 or type = 167 or type = 182 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Order Fields if type = 20 or type = 21 or type = 22 | order_fields | |
| `order_fields+0x00` | Name Fields if type = 74 or type = 179 | name_fields | |
| `name_fields+0x00` | Bubble Fields if type = 23 | bubble_fields | |
| `bubble_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 115 or type = 117 or type = 118 or type = 158 or type = 159 or type = 168 or type = 172 or type = 178 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 or type = 173 or type = 176 or type = 177 or type = 180 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 164 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound Kill Fields if type = 48 | sound_kill_fields | |
| `sound_kill_fields+0x00` | Sound Fields if type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 | sound_fields | |
| `sound_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 157 or type = 181 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 162 | two_byte_fields | |
| `two_byte_fields+0x00` | Lua Event Fields if type = 111 | lua_event_fields | |
| `lua_event_fields+0x00` | Decal Fields if type = 112 | decal_fields | |
| `decal_fields+0x00` | Light Fields if type = 120 or type = 123 or type = 142 | light_fields | |
| `light_fields+0x00` | Weather Fields if type = 121 | weather_fields | |
| `weather_fields+0x00` | Pose Fields if type = 129 | pose_fields | |
| `pose_fields+0x00` | Attack Bounds Fields if type = 134 | attack_bounds_fields | |
| `attack_bounds_fields+0x00` | Cannon Predict Fields if type = 135 | cannon_predict_fields | |
| `cannon_predict_fields+0x00` | Wave Fields if type = 137 or type = 175 | wave_fields | |
| `wave_fields+0x00` | Model Animation Fields if type = 140 | model_animation_fields | |
| `model_animation_fields+0x00` | Attack Skill Simple Fields if type = 145 | attack_skill_simple_fields | |
| `attack_skill_simple_fields+0x00` | Attack Arrow Skill Simple Fields if type = 146 | attack_arrow_skill_simple_fields | |
| `attack_arrow_skill_simple_fields+0x00` | Client Attack Fields if type = 152 | client_attack_fields | |
| `client_attack_fields+0x00` | Grenade Fields if type = 154 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 156 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 161 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 169 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 171 | play_animation_fields | |
| `play_animation_fields+0x00` | Casting Fields if type = 108 | casting_fields | |

### Client Attack Fields (38 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | unknown_00 | |
| `+0x01` | u32 | unknown_01 | |
| `+0x05` | bytes[24] | unknown_05 | |
| `+0x1D` | bytes[8] | unknown_1d | |
| `+0x25` | u8 | unknown_25 | |

### Attack Fields (variable: 24 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | bytes[first_data_size] | unknown_first_data | |

### Attack Arrow Fields (variable: 60 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |
| `unknown_first_data+0x04` | u32 | unknown_unknown_first_data_04 | |
| `unknown_first_data+0x08` | u32 | unknown_unknown_first_data_08 | |
| `unknown_first_data+0x0C` | u32 | unknown_unknown_first_data_0c | |
| `unknown_first_data+0x10` | u32 | unknown_unknown_first_data_10 | |
| `unknown_first_data+0x14` | u32 | unknown_unknown_first_data_14 | |
| `unknown_first_data+0x18` | u32 | unknown_unknown_first_data_18 | |
| `unknown_first_data+0x1C` | u64 | second_data_size | |
| `unknown_first_data+0x24` | bytes[second_data_size] | unknown_second_data | |

### Attack Arrow Skill Fields (variable: 70 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |
| `unknown_first_data+0x04` | u32 | unknown_unknown_first_data_04 | |
| `unknown_first_data+0x08` | u32 | unknown_unknown_first_data_08 | |
| `unknown_first_data+0x0C` | u32 | unknown_unknown_first_data_0c | |
| `unknown_first_data+0x10` | u32 | unknown_unknown_first_data_10 | |
| `unknown_first_data+0x14` | u32 | unknown_unknown_first_data_14 | |
| `unknown_first_data+0x18` | u32 | unknown_unknown_first_data_18 | |
| `unknown_first_data+0x1C` | u64 | second_data_size | |
| `unknown_first_data+0x24` | bytes[second_data_size] | unknown_second_data | |
| `unknown_second_data+0x00` | u64 | third_data_size | |
| `unknown_second_data+0x08` | bytes[third_data_size] | unknown_third_data | |
| `unknown_third_data+0x00` | u8 | unknown_unknown_third_data_00 | |
| `unknown_third_data+0x01` | u8 | unknown_unknown_third_data_01 | |

### Attack Arrow Skill Simple Fields (variable: 76 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |
| `unknown_first_data+0x04` | u32 | unknown_unknown_first_data_04 | |
| `unknown_first_data+0x08` | u32 | unknown_unknown_first_data_08 | |
| `unknown_first_data+0x0C` | u32 | unknown_unknown_first_data_0c | |
| `unknown_first_data+0x10` | u32 | unknown_unknown_first_data_10 | |
| `unknown_first_data+0x14` | u32 | unknown_unknown_first_data_14 | |
| `unknown_first_data+0x18` | u32 | unknown_unknown_first_data_18 | |
| `unknown_first_data+0x1C` | u64 | second_data_size | |
| `unknown_first_data+0x24` | bytes[second_data_size] | unknown_second_data | |
| `unknown_second_data+0x00` | u64 | third_data_size | |
| `unknown_second_data+0x08` | bytes[third_data_size] | unknown_third_data | |
| `unknown_third_data+0x00` | u64 | list_count | |
| `unknown_third_data+0x08` | U32 List[list_count] | unknown_lists | |

### Attack Catch Fields (variable: 35 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |
| `unknown_first_data+0x04` | u32 | unknown_unknown_first_data_04 | |
| `unknown_first_data+0x08` | u8 | unknown_unknown_first_data_08 | |
| `unknown_first_data+0x09` | u16 | unknown_unknown_first_data_09 | Values such as `0x16F5`; a u16 the 1784 reader does not have |

### Attack Skill Fields (variable: 33 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u64 | second_data_size | |
| `unknown_first_data+0x08` | bytes[second_data_size] | unknown_second_data | |
| `unknown_second_data+0x00` | u8 | unknown_unknown_second_data_00 | |

### Attack Skill Simple Fields (variable: 40 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u64 | second_data_size | |
| `unknown_first_data+0x08` | bytes[second_data_size] | unknown_second_data | |
| `unknown_second_data+0x00` | u64 | list_count | |
| `unknown_second_data+0x08` | U32 List[list_count] | unknown_lists | |

### Attack Throw Fields (10 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u16 | unknown_00 | |
| `+0x02` | u16 | unknown_02 | |
| `+0x04` | u16 | unknown_04 | |
| `+0x06` | u16 | unknown_06 | |
| `+0x08` | u16 | unknown_08 | |

### Battle FX Fields (20 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[12] | unknown_00 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | f32 | unknown_10 | `0.5` on 328 of the 494 events of the client 3537 PcRaw file; not in the 1784 reader |

### Data Fields (variable: 8 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | first_data_size | |
| `+0x08` | bytes[first_data_size] | unknown_first_data | |

### Camera Fields (variable: 9 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | first_data_size | |
| `+0x08` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u8 | unknown_unknown_first_data_00 | |

### Bubble Fields (5 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u8 | unknown_04 | |

### Cannon Predict Fields (variable: 41 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u8 | unknown_0c | |
| `+0x0D` | bytes[16] | unknown_0d | |
| `+0x1D` | u32 | unknown_1d | |
| `+0x21` | u64 | first_data_size | |
| `+0x29` | bytes[first_data_size] | unknown_first_data | |

### Cutscene Fields (9 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | unknown_00 | |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u32 | unknown_05 | |

### Decal Fields (variable: 13 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u64 | first_data_size | |
| `+0x0C` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u8 | unknown_unknown_first_data_00 | |

### Switch Fields (variable: 3 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | name_count | |
| `+0x01` | u32[name_count] | unknown_str_refs | |
| `unknown_str_refs+0x00` | u8 | unknown_unknown_str_refs_00 | |
| `unknown_str_refs+0x01` | u8 | unknown_unknown_str_refs_01 | |

### Switch Chain Fields (variable: 24 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | name_count | |
| `+0x01` | u32[name_count] | unknown_str_refs | |
| `unknown_str_refs+0x00` | u8 | unknown_unknown_str_refs_00 | |
| `unknown_str_refs+0x01` | u8 | unknown_unknown_str_refs_01 | |
| `unknown_str_refs+0x02` | u32 | unknown_unknown_str_refs_02 | |
| `unknown_str_refs+0x06` | u32 | unknown_unknown_str_refs_06 | |
| `unknown_str_refs+0x0A` | u32 | unknown_unknown_str_refs_0a | |
| `unknown_str_refs+0x0E` | u64 | first_data_size | |
| `unknown_str_refs+0x16` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u8 | unknown_unknown_first_data_00 | |

### Switch Change Fields (10 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u8 | unknown_08 | |
| `+0x09` | u8 | unknown_09 | |

### Switch Target Fields (variable: 4 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | name_count | |
| `+0x01` | u32[name_count] | unknown_str_refs | |
| `unknown_str_refs+0x00` | u8 | unknown_unknown_str_refs_00 | |
| `unknown_str_refs+0x01` | u8 | unknown_unknown_str_refs_01 | |
| `unknown_str_refs+0x02` | u8 | unknown_unknown_str_refs_02 | |

### Glitter Fields (17 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[12] | unknown_00 | |
| `+0x0C` | u32 | unknown_str_ref_0c | |
| `+0x10` | u8 | unknown_10 | |

### Grenade Fields (48 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | bytes[12] | unknown_04 | |
| `+0x10` | u32 | unknown_10 | |
| `+0x14` | u32 | unknown_14 | |
| `+0x18` | u32 | unknown_18 | |
| `+0x1C` | bytes[12] | unknown_1c | |
| `+0x28` | u32 | unknown_28 | |
| `+0x2C` | u32 | unknown_2c | |

### Jump Fields (5 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u8 | unknown_04 | |

### Light Fields (21 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[12] | unknown_00 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u32 | unknown_str_ref_10 | |
| `+0x14` | u8 | unknown_14 | |

### Lua Event Fields (14 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u32 | unknown_08 | |
| `+0x0C` | u8 | unknown_0c | |
| `+0x0D` | u8 | unknown_0d | |

### Mesh Fields (variable: 6 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | name_count | |
| `+0x01` | u32[name_count] | unknown_str_refs | |
| `unknown_str_refs+0x00` | u32 | unknown_unknown_str_refs_00 | |
| `unknown_str_refs+0x04` | u8 | unknown_unknown_str_refs_04 | |

### Model Animation Fields (29 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u32 | unknown_10 | |
| `+0x14` | u32 | unknown_14 | |
| `+0x18` | u32 | unknown_18 | |
| `+0x1C` | u8 | unknown_1c | `0` or `1`; not in the 1784 reader |

### Play Animation Fields (20 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u32 | unknown_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u32 | unknown_10 | |

### Pose Fields (25 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u32 | unknown_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u32 | unknown_10 | |
| `+0x14` | u32 | unknown_14 | |
| `+0x18` | u8 | unknown_18 | |

### Grenade Path Fields (29 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u32 | unknown_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | bytes[12] | unknown_10 | |
| `+0x1C` | u8 | unknown_1c | |

### Camera Motion Fields (12 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[12] | unknown_00 | |

### Camera Pulse Fields (84 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[84] | unknown_00 | |

### Sound External Fields (variable: 12 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | first_data_size | |
| `+0x08` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |

### Order Fields (variable: 6 bytes + values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | The 1784 reader stops here (Name Fields) |
| `+0x04` | u16 | value_count | `0` on 582 of the 837 OrderToSummon events of the client 3537 PcRaw file, up to `11` |
| `+0x06` | u32[value_count] | character_keys | All 51 different keys of the client 3561 PcRaw file are `charactersimply.bss` characters |

### Casting Fields (9 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | f32 | unknown_00 | Such as `0.5`, `3.0` or `30.0`; the 1784 reader has only this field (Value Fields) |
| `+0x04` | f32 | unknown_04 | `0` on all but one of the 17 events of the client 3537 PcRaw file |
| `+0x08` | u8 | unknown_08 | `0` or `1` |

### Name Fields (4 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |

### Name Data Fields (variable: 12 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u64 | first_data_size | |
| `+0x0C` | bytes[first_data_size] | unknown_first_data | |

### Additive Fields (8 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_04 | |

### Sword Trail Fields (variable: 24 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u64 | first_data_size | |
| `+0x10` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u64 | second_data_size | |
| `unknown_first_data+0x08` | bytes[second_data_size] | unknown_second_data | |

### Value Fields (4 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |

### Two Value Fields (8 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_04 | |

### Byte Fields (1 byte)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | unknown_00 | |

### Two Byte Fields (2 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | unknown_00 | |
| `+0x01` | u8 | unknown_01 | |

### Wave Fields (24 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u32 | unknown_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u32 | unknown_10 | |
| `+0x14` | u32 | unknown_14 | |

### Weapon Fields (variable: 1 byte + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | value_count | |
| `+0x01` | u8[value_count] | unknown_values | |

### Weapon Mesh Fields (variable: 2 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | value_count | |
| `+0x01` | u8[value_count] | unknown_values | |
| `unknown_values+0x00` | u8 | unknown_unknown_values_00 | |

### Weather Fields (20 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[16] | unknown_00 | |
| `+0x10` | u32 | unknown_10 | |

### Attack Bounds Fields (variable: 41 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | first_data_size | |
| `+0x08` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | bytes[33] | unknown_unknown_first_data_00 | |

### Effect Fields (variable: 3 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | unknown_effect_00 | |
| `effect+0x01` | u8 | unknown_effect_01 | |
| `effect+0x02` | u8 | unknown_effect_02 | |

### Effect Ground Fields (variable: 12 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | unknown_effect_00 | |
| `effect+0x01` | u8 | unknown_effect_01 | |
| `effect+0x02` | u8 | unknown_effect_02 | |
| `effect+0x03` | u32 | unknown_effect_03 | |
| `effect+0x07` | u32 | unknown_effect_07 | |
| `effect+0x0B` | u8 | unknown_effect_0b | |

### Sound Fields (variable: 12 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u64 | first_data_size | |
| `+0x0C` | bytes[first_data_size] | unknown_first_data | |

### Sound Kill Fields (1 byte)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | unknown_00 | |

### Package (variable: 150 bytes + groups, branches and actions)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | package_hash | Hash of the `package_path_ref` text; the `package_hash` of [`pcactionpackagename.bss`](../bss/pcactionpackagename_bss.md) |
| `+0x04` | u8 | unknown_04 | `1` on every class chart package |
| `+0x05` | u8 | unknown_05 | `1` on every class chart package. When this and `unknown_04` are not 0, the actions carry no element |
| `+0x06` | u32 | package_path_ref | The package path, such as `pc/vehicle/riding_ground/horse/elfaction_ridinghorse`; its hash is the key |
| `+0x0A` | u32[10] | unknown_str_refs_0a | Action names, such as `WAIT` |
| `+0x32` | u16 | unknown_32 | Up to about `0x0F00` |
| `+0x34` | u8 | unknown_34 | `0` or `5` |
| `+0x35` | u8 | unknown_35 | `0` |
| `+0x36` | u32 | unknown_36 | `0`, `1` or `2`. The 1784 loader reads u16, three u8 and u32 here, one byte more |
| `+0x3A` | u64 | key_group_count | |
| `+0x42` | Key Group[key_group_count] | key_groups | |
| `key_groups+0x00` | u64 | pair_count | |
| `key_groups+0x08` | Key Pair[pair_count] | pairs | |
| `pairs+0x00` | u64 | branch_count | |
| `pairs+0x08` | Branch[branch_count] | branches | |
| `branches+0x00` | u64 | action_count | |
| `branches+0x08` | Action[action_count] if unknown_04 != 0 and unknown_05 != 0 | actions | See Action |
| `actions+0x00` | Action With Element[action_count] if unknown_04 = 0 or unknown_05 = 0 | element_actions | See Action With Element |
| `element_actions+0x00` | bytes[60] | unknown_tail | `0` on 4,353 of the 4,452 class chart packages (client 3483) |

### Key Group (variable: 12 bytes + entries)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | key | |
| `+0x04` | u64 | entry_count | |
| `+0x0C` | Key Entry[entry_count] | entries | |

### Key Entry (16 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | key | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |

### Key Pair (8 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | key | |
| `+0x04` | u32 | unknown_04 | |

### Branch (variable: 20 bytes + indexes and rows)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u64 | condition_count | |
| `+0x08` | i32[condition_count] | condition_indexes | Index of a Condition Record; into `pc_actionchartpackagepcraw.paac` when `uses_shared_tables` applies (1784 loader) |
| `condition_indexes+0x00` | u64 | row_count | |
| `condition_indexes+0x08` | Branch Row[row_count] | rows | |
| `rows+0x00` | u32 | unknown_str_ref_rows_00 | |

### Branch Row (10 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u16 | unknown_04 | |
| `+0x06` | u16 | unknown_06 | `0xFFFF` on many rows |
| `+0x08` | u16 | unknown_08 | `0xFFFF` on many rows |

### Action (variable: 78 bytes + lists and data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_hash | Hash of the action name (`WAIT` is `0x95E46D94`); the cash chart's 10 keys are the hashes of its 10 `CASHSHOP_*` and `WAIT` names |
| `+0x04` | u64 | transition_count | |
| `+0x0C` | i32[transition_count] | transition_indexes | Indexes of the chart's Condition Records, in the order the client tries them. The first record whose Condition Sets hold is taken (checked in the game code of client 1784) |
| `transition_indexes+0x00` | u64 | second_count | |
| `transition_indexes+0x08` | u32[second_count] | unknown_second_values | |
| `unknown_second_values+0x00` | u64 | third_count | |
| `unknown_second_values+0x08` | u16[third_count] | unknown_third_values | |
| `unknown_third_values+0x00` | u64 | fourth_count | |
| `unknown_third_values+0x08` | Action Row A[fourth_count] | unknown_fourth_rows | |
| `unknown_fourth_rows+0x00` | u64 | fifth_count | |
| `unknown_fourth_rows+0x08` | u16[fifth_count][2] | unknown_fifth_rows | |
| `unknown_fifth_rows+0x00` | u64 | sixth_count | |
| `unknown_fifth_rows+0x08` | Action Row B[sixth_count] | unknown_sixth_rows | |
| `unknown_sixth_rows+0x00` | u32 | unknown_sixth_rows_00 | |
| `unknown_sixth_rows+0x04` | u32 | unknown_sixth_rows_04 | |
| `unknown_sixth_rows+0x08` | u64 | first_data_size | `16` on every class chart action |
| `unknown_sixth_rows+0x10` | Action Data if first_data_size = 16 | action_data | |
| `action_data+0x00` | bytes[first_data_size] if first_data_size != 16 | unknown_first_data | |
| `unknown_first_data+0x00` | u16 | unknown_first_data_00 | |
| `unknown_first_data+0x02` | u64 | second_data_size | `18` on every class chart action (client 3483); `19` in Layouts 1 to 3 |
| `unknown_first_data+0x0A` | Element Link if second_data_size = 18 | element_link | |
| `element_link+0x00` | bytes[second_data_size] if second_data_size != 18 | unknown_second_data | |

### Action Data (16 bytes)

The same in every layout. On client 3537, the 4,811 actions `elfaction_noweapon.paac`
shares with client 1784 (same package path and action hash) keep their client
1784 values: `move_speed` on 4,772 of them, `frame_count` on 4,636.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | f32 | move_speed | The summary's `MoveSpeed` on 439 of 492 / 458 of 509 (client 1784, see Layout 1) |
| `+0x04` | f32 | move_speed_dup | Same value as `move_speed` on all 38,937 actions of the two client 1784 charts and all 23,399 of `elfaction_noweapon.paac` (client 3537) |
| `+0x08` | f32 | frame_count | The action's length in frames at 30 fps: `frame_count * 1000 / 30` is the summary's `TotalFrame` in ms, within 1, on 4,038 of 4,126 / 4,901 of 5,046 (client 1784) |
| `+0x0C` | u32 | unknown_0c | `0` on 20,476 of the 38,937 (client 1784) |

### Element Link (18 bytes)

The Layout 1 Element Link with one byte less at its end. On client 3537 every
one of the 23,399 actions of `elfaction_noweapon.paac` names an element of
the PcRaw file whose `action_name` hashes to the action's `action_hash`; on
client 3483 the same holds for all 23,211 and 22,251 actions of
`elfaction_noweapon.paac` and `elfmanaction_noweapon.paac`. On 829 charts
outside `pc/` (client 3537), all 91,051 actions with an element of their own
have `element_index` `0xFFFFFFFF`, and 75,156 of them their package hash as
`element_group_key`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | element_index | Index of the action's Element in its Element Group, counted in file order |
| `+0x04` | u32 | unknown_04 | `0` on all 23,399 (client 3537) |
| `+0x08` | u32 | weapon_type | Same value as on client 1784 for 4,728 of the 4,811 actions of `elfaction_noweapon.paac` both clients have under the same package and action hash |
| `+0x0C` | u32 | element_group_key | The `key` of the Element Group in `pc_actionchartpackagepcraw.paac` |
| `+0x10` | bytes[2] | unknown_10 | `0` on all 23,399 (client 3537) |

### Action Row A (8 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u16 | unknown_00 | |
| `+0x02` | u16 | unknown_02 | |
| `+0x04` | u32 | unknown_04 | |

### Action Row B (22 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | i32 | unknown_00 | |
| `+0x04` | u16 | unknown_04 | |
| `+0x06` | u16 | unknown_06 | |
| `+0x08` | u32 | unknown_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u16 | unknown_10 | |
| `+0x12` | u16 | unknown_12 | |
| `+0x14` | u16 | unknown_14 | |

### Action With Element (variable: 0 bytes + action and element)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Action | action | |
| `action+0x00` | Element | element | |

### Element (variable: 84 bytes + records, items and parameters)

Layout 1's Element without the two strings at `+0x38`, with three item lists
after the records. The 102,748 elements of the client 3537 PcRaw file and
those of every chart that reads whole read with it.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u32 | first_item_count | |
| `records+0x04` | Element Float Item[first_item_count] | unknown_first_items | |
| `unknown_first_items+0x00` | u32 | item_count | |
| `unknown_first_items+0x04` | Element Item[item_count] | unknown_items | |
| `unknown_items+0x00` | u32 | third_item_count | `1` on 102,732 of the 102,748 (client 3537 PcRaw file) |
| `unknown_items+0x04` | Element Float Item[third_item_count] | unknown_third_items | |
| `unknown_third_items+0x00` | u64 | parameter_size | `247` on all 102,748 (client 3537 PcRaw file); 337, 242, 245 and 246 in Layouts 1 to 4 |
| `unknown_third_items+0x08` | Element Parameters if parameter_size = 247 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 247 | unknown_parameters | |

### Element Record (variable: 9 bytes + set and values)

Layout 1's Element Record without its `unknown_set_00`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | A name such as `PC_Common_Func` or `Basic_UnderWater_Func` |
| `+0x04` | u32 | unknown_str_ref_04 | Empty text on the records checked |
| `+0x08` | Condition Set | set | |
| `set+0x00` | u8 | value_count | |
| `set+0x01` | u8[value_count] | values | |

### Element Parameters (247 bytes)

The Layout 1 Element Parameters, rearranged. The fields were placed by value: the PcRaw files of clients 1784 and 3537 share 27,509 elements by action name and animation (where the pair names one element in each file), and each field's Notes count the elements on which it holds the Layout 1 field's value. `start_frame`, `end_frame` and `animation_speed` have no place found: the bytes after `rotation` hold one value on every element. The field meanings are Layout 1's.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | rotation | Same value as on client 1784 on 27,501 |
| `+0x0C` | bytes[80] | unknown_0c | |
| `+0x5C` | u16 | skill_no | Same value as on client 1784 on 27,379; a u16 here, an i32 in Layout 1. All 19,075 non-zero values of the 102,748 elements of the client 3537 PcRaw file are keys of that client's skill table |
| `+0x5E` | bytes[4] | unknown_5e | |
| `+0x62` | i32 | apply_sp | Same value as on client 1784 on 26,694; 728 of the 815 others differ from it by a multiple of 50 (`200` to `150`) |
| `+0x66` | bytes[71] | unknown_66 | |
| `+0xAD` | u8 | action_type | Same value as on client 1784 on 27,112 |
| `+0xAE` | u8 | move_direction | Same value as on client 1784 on 27,444 |
| `+0xAF` | u8 | sp_use_type | Same value as on client 1784 on 26,685 |
| `+0xB0` | bytes[4] | unknown_b0 | |
| `+0xB4` | u8 | apply_speed_buff_type | Same value as on client 1784 on 26,409 |
| `+0xB5` | bytes[27] | unknown_b5 | |
| `+0xD0` | u8 | navigation_type | Same value as on client 1784 on 25,987 |
| `+0xD1` | bytes[11] | unknown_d1 | |
| `+0xDC` | u8 | item_access_level | Same value as on client 1784 on 26,604 |
| `+0xDD` | bytes[26] | unknown_dd | |

### Element Item (17 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | unknown_00 | `4`, `1` or `2` on most items |
| `+0x01` | i64 | unknown_01 | `0` on most items |
| `+0x09` | i64 | unknown_09 | `0x7FFFFFFFFFFFFFFF` on most items |

### Element Float Item (9 bytes)

The Element Item with f32 values.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | unknown_00 | `0` to `5` on most items |
| `+0x01` | f32 | unknown_01 | `0` on most items |
| `+0x05` | f32 | unknown_05 | `0x5F000000` (2^63 as f32) on most items |

### String Table (variable: 4 bytes + strings)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | string_count | |
| `+0x04` | pstr[string_count] | strings | Narrow (`is_wide` `0`) on the charts checked |

## Layout 5

Clients 3483 to 3537: Layout 6 with u16 character keys in Order Fields.

### Order Fields (variable: 6 bytes + values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u16 | value_count | |
| `+0x06` | u16[value_count] | character_keys | |

## Layout 4

Client 3258: Layout 5 with the Layout 1 readers of two frame event kinds,
Attack Catch (`0x04`) and the sound types `0x31` to `0x41` (Sound External
`0x34` aside), which are Data Fields, and one parameter byte less. Every
other structure is Layout 5's. On client 3258, 936 of the 938 charts
extracted from it and its PcRaw file read with it to their last byte.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 5's table with the sound types as Data Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | `1.0`, `12.0`, `20.0` |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 155 | attack_fields | |
| `attack_fields+0x00` | Attack Skill Fields if type = 1 | attack_skill_fields | |
| `attack_skill_fields+0x00` | Attack Arrow Fields if type = 2 | attack_arrow_fields | |
| `attack_arrow_fields+0x00` | Attack Arrow Skill Fields if type = 3 | attack_arrow_skill_fields | |
| `attack_arrow_skill_fields+0x00` | Attack Catch Fields if type = 4 | attack_catch_fields | |
| `attack_catch_fields+0x00` | Attack Throw Fields if type = 5 | attack_throw_fields | |
| `attack_throw_fields+0x00` | Effect Fields if type = 6 | effect_fields | |
| `effect_fields+0x00` | Effect Ground Fields if type = 7 | effect_ground_fields | |
| `effect_ground_fields+0x00` | Switch Fields if type = 8 | switch_fields | |
| `switch_fields+0x00` | Switch Chain Fields if type = 9 | switch_chain_fields | |
| `switch_chain_fields+0x00` | Switch Target Fields if type = 10 | switch_target_fields | |
| `switch_target_fields+0x00` | Switch Change Fields if type = 12 | switch_change_fields | |
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 144 or type = 165 or type = 166 or type = 167 or type = 182 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Order Fields if type = 20 or type = 21 or type = 22 | order_fields | |
| `order_fields+0x00` | Name Fields if type = 74 or type = 179 | name_fields | |
| `name_fields+0x00` | Bubble Fields if type = 23 | bubble_fields | |
| `bubble_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 115 or type = 117 or type = 118 or type = 158 or type = 159 or type = 168 or type = 172 or type = 178 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 or type = 173 or type = 176 or type = 177 or type = 180 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 164 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound Kill Fields if type = 48 | sound_kill_fields | |
| `sound_kill_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 157 or type = 181 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 162 | two_byte_fields | |
| `two_byte_fields+0x00` | Lua Event Fields if type = 111 | lua_event_fields | |
| `lua_event_fields+0x00` | Decal Fields if type = 112 | decal_fields | |
| `decal_fields+0x00` | Light Fields if type = 120 or type = 123 or type = 142 | light_fields | |
| `light_fields+0x00` | Weather Fields if type = 121 | weather_fields | |
| `weather_fields+0x00` | Pose Fields if type = 129 | pose_fields | |
| `pose_fields+0x00` | Attack Bounds Fields if type = 134 | attack_bounds_fields | |
| `attack_bounds_fields+0x00` | Cannon Predict Fields if type = 135 | cannon_predict_fields | |
| `cannon_predict_fields+0x00` | Wave Fields if type = 137 or type = 175 | wave_fields | |
| `wave_fields+0x00` | Model Animation Fields if type = 140 | model_animation_fields | |
| `model_animation_fields+0x00` | Attack Skill Simple Fields if type = 145 | attack_skill_simple_fields | |
| `attack_skill_simple_fields+0x00` | Attack Arrow Skill Simple Fields if type = 146 | attack_arrow_skill_simple_fields | |
| `attack_arrow_skill_simple_fields+0x00` | Client Attack Fields if type = 152 | client_attack_fields | |
| `client_attack_fields+0x00` | Grenade Fields if type = 154 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 156 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 161 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 169 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 171 | play_animation_fields | |
| `play_animation_fields+0x00` | Casting Fields if type = 108 | casting_fields | |

### Attack Catch Fields (variable: 33 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |
| `unknown_first_data+0x04` | u32 | unknown_unknown_first_data_04 | |
| `unknown_first_data+0x08` | u8 | unknown_unknown_first_data_08 | |

### Element (variable: 84 bytes + records, items and parameters)

Layout 5's Element with 246-byte parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u32 | first_item_count | |
| `records+0x04` | Element Float Item[first_item_count] | unknown_first_items | |
| `unknown_first_items+0x00` | u32 | item_count | |
| `unknown_first_items+0x04` | Element Item[item_count] | unknown_items | |
| `unknown_items+0x00` | u32 | third_item_count | `1` on 102,732 of the 102,748 (client 3537 PcRaw file) |
| `unknown_items+0x04` | Element Float Item[third_item_count] | unknown_third_items | |
| `unknown_third_items+0x00` | u64 | parameter_size | `247` on all 102,748 (client 3537 PcRaw file); 337, 242, 245 and 246 in Layouts 1 to 4 |
| `unknown_third_items+0x08` | Element Parameters if parameter_size = 246 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 246 | unknown_parameters | |

### Element Parameters (246 bytes)

Layout 5's Element Parameters one byte shorter: the byte Layout 5 has at `0xEF` is not there. Between the client 1784 and 3258 PcRaw files (27,777 elements shared), each named field holds the Layout 1 value on 26,385 (`navigation_type`) to 27,769 (`rotation`) of them.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | bytes[80] | unknown_0c | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | bytes[4] | unknown_5e | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | bytes[71] | unknown_66 | |
| `+0xAD` | u8 | action_type | |
| `+0xAE` | u8 | move_direction | |
| `+0xAF` | u8 | sp_use_type | |
| `+0xB0` | bytes[4] | unknown_b0 | |
| `+0xB4` | u8 | apply_speed_buff_type | |
| `+0xB5` | bytes[27] | unknown_b5 | |
| `+0xD0` | u8 | navigation_type | |
| `+0xD1` | bytes[11] | unknown_d1 | |
| `+0xDC` | u8 | item_access_level | |
| `+0xDD` | bytes[25] | unknown_dd | |

## Layout 3

Client 2919: Layout 4 with three u8 in the Package head, a 19-byte Element
Link, the Layout 1 readers of Effect, Effect Ground and StartCasting, and one
parameter byte less. On client 2919, 918 of the 920 charts extracted from it
and its PcRaw file read with it to their last byte.

### Package (variable: 151 bytes + groups, branches and actions)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | package_hash | |
| `+0x04` | u8 | unknown_04 | |
| `+0x05` | u8 | unknown_05 | |
| `+0x06` | u32 | package_path_ref | |
| `+0x0A` | u32[10] | unknown_str_refs_0a | |
| `+0x32` | u16 | unknown_32 | |
| `+0x34` | u8 | unknown_34 | |
| `+0x35` | u8 | unknown_35 | |
| `+0x36` | u8 | unknown_after_unknown_35 | One of the three u8 here is gone by client 3258; which one is not known |
| `+0x37` | u32 | unknown_36 | |
| `+0x3B` | u64 | key_group_count | |
| `+0x43` | Key Group[key_group_count] | key_groups | |
| `key_groups+0x00` | u64 | pair_count | |
| `key_groups+0x08` | Key Pair[pair_count] | pairs | |
| `pairs+0x00` | u64 | branch_count | |
| `pairs+0x08` | Branch[branch_count] | branches | |
| `branches+0x00` | u64 | action_count | |
| `branches+0x08` | Action[action_count] if unknown_04 != 0 and unknown_05 != 0 | actions | |
| `actions+0x00` | Action With Element[action_count] if unknown_04 = 0 or unknown_05 = 0 | element_actions | |
| `element_actions+0x00` | bytes[60] | unknown_tail | |

### Action (variable: 78 bytes + lists and data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_hash | |
| `+0x04` | u64 | transition_count | |
| `+0x0C` | i32[transition_count] | transition_indexes | Indexes of the chart's Condition Records, in the order the client tries them. The first record whose Condition Sets hold is taken (checked in the game code of client 1784) |
| `transition_indexes+0x00` | u64 | second_count | |
| `transition_indexes+0x08` | u32[second_count] | unknown_second_values | |
| `unknown_second_values+0x00` | u64 | third_count | |
| `unknown_second_values+0x08` | u16[third_count] | unknown_third_values | |
| `unknown_third_values+0x00` | u64 | fourth_count | |
| `unknown_third_values+0x08` | Action Row A[fourth_count] | unknown_fourth_rows | |
| `unknown_fourth_rows+0x00` | u64 | fifth_count | |
| `unknown_fourth_rows+0x08` | u16[fifth_count][2] | unknown_fifth_rows | |
| `unknown_fifth_rows+0x00` | u64 | sixth_count | |
| `unknown_fifth_rows+0x08` | Action Row B[sixth_count] | unknown_sixth_rows | |
| `unknown_sixth_rows+0x00` | u32 | unknown_sixth_rows_00 | |
| `unknown_sixth_rows+0x04` | u32 | unknown_sixth_rows_04 | |
| `unknown_sixth_rows+0x08` | u64 | first_data_size | `16` on all 38,937 actions of the two charts |
| `unknown_sixth_rows+0x10` | Action Data if first_data_size = 16 | action_data | |
| `action_data+0x00` | bytes[first_data_size] if first_data_size != 16 | unknown_first_data | |
| `unknown_first_data+0x00` | u16 | unknown_first_data_00 | |
| `unknown_first_data+0x02` | u64 | second_data_size | `19` on all 38,937 |
| `unknown_first_data+0x0A` | Element Link if second_data_size = 19 | element_link | |
| `element_link+0x00` | bytes[second_data_size] if second_data_size != 19 | unknown_second_data | |

### Element Link (19 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | element_index | Index of the action's Element in its Element Group, counted in file order. The element's `action_name` is the action's name on every action of the five class charts checked (`1_phm`, `3_pew`, `8_pwm` both, `9_pem`: 18,925 to 20,012 each) |
| `+0x04` | u32 | unknown_04 | `0` on all 38,937 |
| `+0x08` | u32 | weapon_type | The summary's `WeaponType` on 1,333 of 1,333 / 2,224 of 2,224 |
| `+0x0C` | u32 | element_group_key | The `key` of the Element Group in `pc_actionchartpackagepcraw.paac` |
| `+0x10` | bytes[3] | unknown_10 | `0` on all 38,937 |

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 4's table with StartCasting (`0x6C`) as Value Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | `1.0`, `12.0`, `20.0` |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 155 | attack_fields | |
| `attack_fields+0x00` | Attack Skill Fields if type = 1 | attack_skill_fields | |
| `attack_skill_fields+0x00` | Attack Arrow Fields if type = 2 | attack_arrow_fields | |
| `attack_arrow_fields+0x00` | Attack Arrow Skill Fields if type = 3 | attack_arrow_skill_fields | |
| `attack_arrow_skill_fields+0x00` | Attack Catch Fields if type = 4 | attack_catch_fields | |
| `attack_catch_fields+0x00` | Attack Throw Fields if type = 5 | attack_throw_fields | |
| `attack_throw_fields+0x00` | Effect Fields if type = 6 | effect_fields | |
| `effect_fields+0x00` | Effect Ground Fields if type = 7 | effect_ground_fields | |
| `effect_ground_fields+0x00` | Switch Fields if type = 8 | switch_fields | |
| `switch_fields+0x00` | Switch Chain Fields if type = 9 | switch_chain_fields | |
| `switch_chain_fields+0x00` | Switch Target Fields if type = 10 | switch_target_fields | |
| `switch_target_fields+0x00` | Switch Change Fields if type = 12 | switch_change_fields | |
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 144 or type = 165 or type = 166 or type = 167 or type = 182 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Order Fields if type = 20 or type = 21 or type = 22 | order_fields | |
| `order_fields+0x00` | Name Fields if type = 74 or type = 179 | name_fields | |
| `name_fields+0x00` | Bubble Fields if type = 23 | bubble_fields | |
| `bubble_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 158 or type = 159 or type = 168 or type = 172 or type = 178 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 or type = 173 or type = 176 or type = 177 or type = 180 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 164 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound Kill Fields if type = 48 | sound_kill_fields | |
| `sound_kill_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 157 or type = 181 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 162 | two_byte_fields | |
| `two_byte_fields+0x00` | Lua Event Fields if type = 111 | lua_event_fields | |
| `lua_event_fields+0x00` | Decal Fields if type = 112 | decal_fields | |
| `decal_fields+0x00` | Light Fields if type = 120 or type = 123 or type = 142 | light_fields | |
| `light_fields+0x00` | Weather Fields if type = 121 | weather_fields | |
| `weather_fields+0x00` | Pose Fields if type = 129 | pose_fields | |
| `pose_fields+0x00` | Attack Bounds Fields if type = 134 | attack_bounds_fields | |
| `attack_bounds_fields+0x00` | Cannon Predict Fields if type = 135 | cannon_predict_fields | |
| `cannon_predict_fields+0x00` | Wave Fields if type = 137 or type = 175 | wave_fields | |
| `wave_fields+0x00` | Model Animation Fields if type = 140 | model_animation_fields | |
| `model_animation_fields+0x00` | Attack Skill Simple Fields if type = 145 | attack_skill_simple_fields | |
| `attack_skill_simple_fields+0x00` | Attack Arrow Skill Simple Fields if type = 146 | attack_arrow_skill_simple_fields | |
| `attack_arrow_skill_simple_fields+0x00` | Client Attack Fields if type = 152 | client_attack_fields | |
| `client_attack_fields+0x00` | Grenade Fields if type = 154 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 156 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 161 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 169 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 171 | play_animation_fields | |

### Effect Fields (variable: 2 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | unknown_effect_00 | |
| `effect+0x01` | u8 | unknown_effect_01 | |

### Effect Ground Fields (variable: 10 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | unknown_effect_00 | |
| `effect+0x01` | u8 | unknown_effect_01 | |
| `effect+0x02` | u32 | unknown_effect_02 | |
| `effect+0x06` | u32 | unknown_effect_06 | |

### Element (variable: 84 bytes + records, items and parameters)

Layout 5's Element with 245-byte parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u32 | first_item_count | |
| `records+0x04` | Element Float Item[first_item_count] | unknown_first_items | |
| `unknown_first_items+0x00` | u32 | item_count | |
| `unknown_first_items+0x04` | Element Item[item_count] | unknown_items | |
| `unknown_items+0x00` | u32 | third_item_count | `1` on 102,732 of the 102,748 (client 3537 PcRaw file) |
| `unknown_items+0x04` | Element Float Item[third_item_count] | unknown_third_items | |
| `unknown_third_items+0x00` | u64 | parameter_size | `247` on all 102,748 (client 3537 PcRaw file); 337, 242, 245 and 246 in Layouts 1 to 4 |
| `unknown_third_items+0x08` | Element Parameters if parameter_size = 245 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 245 | unknown_parameters | |

### Element Parameters (245 bytes)

Layout 4's Element Parameters one byte shorter, at `0xEE`. Between the client 1784 and 2919 PcRaw files (27,995 elements shared), each named field holds the Layout 1 value on 27,074 (`apply_speed_buff_type`) to 27,988 (`rotation`) of them.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | bytes[80] | unknown_0c | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | bytes[4] | unknown_5e | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | bytes[71] | unknown_66 | |
| `+0xAD` | u8 | action_type | |
| `+0xAE` | u8 | move_direction | |
| `+0xAF` | u8 | sp_use_type | |
| `+0xB0` | bytes[4] | unknown_b0 | |
| `+0xB4` | u8 | apply_speed_buff_type | |
| `+0xB5` | bytes[27] | unknown_b5 | |
| `+0xD0` | u8 | navigation_type | |
| `+0xD1` | bytes[11] | unknown_d1 | |
| `+0xDC` | u8 | item_access_level | |
| `+0xDD` | bytes[24] | unknown_dd | |

## Layout 2

Client 2335: Layout 3 without the `DEFAULT` group strings, with 32 Slot
Entries, the Layout 1 readers of every frame event but the Order and Sound
Kill types and the types after `0xAB`, an Element without item lists and
242-byte parameters. On client 2335, 885 of the 887 charts extracted from it
and its PcRaw file read with it to their last byte.

### File Layout

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | char[4] | magic | ASCII `PABR` |
| `+0x04` | u32 | version | `1`; the 1784 loader stops on any other value |
| `+0x08` | u8 | uses_shared_tables | See Layout 5 |
| `+0x09` | u64 | animation_count | |
| `+0x11` | Animation[animation_count] | animations | See Animation |
| `animations+0x00` | List Block | unknown_list_block | |
| `unknown_list_block+0x00` | u64 | skeleton_count | |
| `unknown_list_block+0x08` | Skeleton[skeleton_count] | skeletons | See Skeleton |
| `skeletons+0x00` | u64 | unknown_pair_count | |
| `skeletons+0x08` | String Pair[unknown_pair_count] | unknown_pairs | |
| `unknown_pairs+0x00` | u64 | mesh_group_count | |
| `unknown_pairs+0x08` | Mesh Group[mesh_group_count] | mesh_groups | See Mesh Group |
| `mesh_groups+0x00` | u64 | effect_count | |
| `mesh_groups+0x08` | Effect[effect_count] | effects | |
| `effects+0x00` | u64 | unknown_entry_count | |
| `effects+0x08` | Keyed Entry[unknown_entry_count] | unknown_entries | |
| `unknown_entries+0x00` | u64 | unknown_row_count | |
| `unknown_entries+0x08` | Unknown Row[unknown_row_count] | unknown_rows | |
| `unknown_rows+0x00` | u32 | unknown_str_ref | |
| `unknown_rows+0x04` | u32 | unknown_rows_04 | |
| `unknown_rows+0x08` | u8 | str_ref_count | |
| `unknown_rows+0x09` | u32[str_ref_count] | unknown_str_refs | |
| `unknown_str_refs+0x00` | u32 | unknown_str_refs_00 | |
| `unknown_str_refs+0x04` | Slot Entry[32] | slots | 32 entries on client 1784 |
| `slots+0x00` | u8 | has_hit_parts | |
| `slots+0x01` | Hit Parts if has_hit_parts = 1 | hit_parts | |
| `hit_parts+0x00` | u64 | condition_count | |
| `hit_parts+0x08` | Condition Record[condition_count] | conditions | |
| `conditions+0x00` | u32 | event_count | |
| `conditions+0x04` | Frame Event[event_count] | events | See Frame Event |
| `events+0x00` | u64 | package_count | |
| `events+0x08` | Package[package_count] | packages | See Package |
| `packages+0x00` | u32 | version_end | `1` |
| `packages+0x04` | String Table | string_table | |
| `EOF-0x08` | u32 | table_start | Offset of the string table |
| `EOF-0x04` | u32 | zero | Always `0` |

### Animation (variable: 20 bytes + lists and events)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | name_hash | |
| `+0x04` | u32 | name_ref | |
| `+0x08` | u32 | clip_ref | |
| `+0x0C` | u16 | unknown_10 | |
| `+0x0E` | bytes[24] if unknown_10 != 0 | unknown_12 | |
| `unknown_12+0x00` | u8 | has_u32_list | |
| `unknown_12+0x01` | U32 List if has_u32_list = 1 | unknown_u32_list | |
| `unknown_u32_list+0x00` | u8 | has_u64_list | |
| `unknown_u32_list+0x01` | U64 List if has_u64_list = 1 | unknown_u64_list | |
| `unknown_u64_list+0x00` | u32 | event_count | |
| `unknown_u64_list+0x04` | Animation Event[event_count] | events | |

### Skeleton (variable: 28 bytes + rows and parameters)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | skeleton_ref | |
| `+0x08` | u32 | unknown_str_ref_0c | |
| `+0x0C` | u64 | row_count | |
| `+0x14` | Skeleton Row[row_count] | rows | |
| `rows+0x00` | u64 | parameter_size | |
| `rows+0x08` | bytes[parameter_size] | unknown_parameters | |

### Mesh Group (variable: 20 bytes + parts and parameters)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u64 | part_count | |
| `+0x0C` | Mesh Part[part_count] | parts | |
| `parts+0x00` | u64 | parameter_size | |
| `parts+0x08` | bytes[parameter_size] | unknown_parameters | |

### Slot (100 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32[8] | unknown_00 | |
| `+0x20` | u8[32] | unknown_20 | |
| `+0x40` | u8[32] | unknown_4a | |
| `+0x60` | u8[4] | unknown_74 | |

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 3's table with Attack Bounds (`0x86`) as Data Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | `1.0`, `12.0`, `20.0` |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 155 | attack_fields | |
| `attack_fields+0x00` | Attack Skill Fields if type = 1 | attack_skill_fields | |
| `attack_skill_fields+0x00` | Attack Arrow Fields if type = 2 | attack_arrow_fields | |
| `attack_arrow_fields+0x00` | Attack Arrow Skill Fields if type = 3 | attack_arrow_skill_fields | |
| `attack_arrow_skill_fields+0x00` | Attack Catch Fields if type = 4 | attack_catch_fields | |
| `attack_catch_fields+0x00` | Attack Throw Fields if type = 5 | attack_throw_fields | |
| `attack_throw_fields+0x00` | Effect Fields if type = 6 | effect_fields | |
| `effect_fields+0x00` | Effect Ground Fields if type = 7 | effect_ground_fields | |
| `effect_ground_fields+0x00` | Switch Fields if type = 8 | switch_fields | |
| `switch_fields+0x00` | Switch Chain Fields if type = 9 | switch_chain_fields | |
| `switch_chain_fields+0x00` | Switch Target Fields if type = 10 | switch_target_fields | |
| `switch_target_fields+0x00` | Switch Change Fields if type = 12 | switch_change_fields | |
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 165 or type = 166 or type = 167 or type = 182 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Order Fields if type = 20 or type = 21 or type = 22 | order_fields | |
| `order_fields+0x00` | Name Fields if type = 74 or type = 179 | name_fields | |
| `name_fields+0x00` | Bubble Fields if type = 23 | bubble_fields | |
| `bubble_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 158 or type = 159 or type = 168 or type = 172 or type = 178 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 or type = 173 or type = 176 or type = 177 or type = 180 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 164 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound Kill Fields if type = 48 | sound_kill_fields | |
| `sound_kill_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 157 or type = 181 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 162 | two_byte_fields | |
| `two_byte_fields+0x00` | Lua Event Fields if type = 111 | lua_event_fields | |
| `lua_event_fields+0x00` | Decal Fields if type = 112 | decal_fields | |
| `decal_fields+0x00` | Light Fields if type = 120 or type = 123 or type = 142 | light_fields | |
| `light_fields+0x00` | Weather Fields if type = 121 | weather_fields | |
| `weather_fields+0x00` | Pose Fields if type = 129 | pose_fields | |
| `pose_fields+0x00` | Cannon Predict Fields if type = 135 | cannon_predict_fields | |
| `cannon_predict_fields+0x00` | Wave Fields if type = 137 or type = 175 | wave_fields | |
| `wave_fields+0x00` | Model Animation Fields if type = 140 | model_animation_fields | |
| `model_animation_fields+0x00` | Attack Skill Simple Fields if type = 145 | attack_skill_simple_fields | |
| `attack_skill_simple_fields+0x00` | Attack Arrow Skill Simple Fields if type = 146 | attack_arrow_skill_simple_fields | |
| `attack_arrow_skill_simple_fields+0x00` | Client Attack Fields if type = 152 | client_attack_fields | |
| `client_attack_fields+0x00` | Grenade Fields if type = 154 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 156 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 161 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 169 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 171 | play_animation_fields | |

### Battle FX Fields (16 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[12] | unknown_00 | |
| `+0x0C` | u32 | unknown_0c | |

### Model Animation Fields (28 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u32 | unknown_10 | |
| `+0x14` | u32 | unknown_14 | |
| `+0x18` | u32 | unknown_18 | |

### Element (variable: 72 bytes + records and parameters)

Layout 5's Element without the three item lists, with 242-byte parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `247` on all 102,748 (client 3537 PcRaw file); 337, 242, 245 and 246 in Layouts 1 to 4 |
| `records+0x08` | Element Parameters if parameter_size = 242 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 242 | unknown_parameters | |

### Element Parameters (242 bytes)

Layout 3's Element Parameters with four bytes less inside `unknown_66` and two more inside `unknown_b0`. Between the client 1784 and 2335 PcRaw files (30,139 elements shared), each named field holds the Layout 1 value on 29,182 (`item_access_level`) to 30,137 (`rotation`) of them.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | bytes[80] | unknown_0c | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | bytes[4] | unknown_5e | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | bytes[67] | unknown_66 | |
| `+0xA9` | u8 | action_type | |
| `+0xAA` | u8 | move_direction | |
| `+0xAB` | u8 | sp_use_type | |
| `+0xAC` | bytes[6] | unknown_b0 | |
| `+0xB2` | u8 | apply_speed_buff_type | |
| `+0xB3` | bytes[25] | unknown_b5 | |
| `+0xCC` | u8 | navigation_type | |
| `+0xCD` | bytes[11] | unknown_d1 | |
| `+0xD8` | u8 | item_access_level | |
| `+0xD9` | bytes[25] | unknown_dd | |

## Layout 1

Client 1784, the layout the 1784 loader reads. The structures below differ
from Layout 2; every other structure is the same.

A class chart Action has no element of its own: its Element Link names the
element in `pc_actionchartpackagepcraw.paac`. The named fields of the Action
Data (Layout 5), Element Link (Layout 3) and Element Parameters were matched against a private
server's per-weapon summaries for client 1784, joined by action name, on
`elfmanaction_noweapon.paac` (Archer, 4,126 actions with a summary entry) and
`elfaction_noweapon.paac` (Ranger, 5,046). The counts in their Notes are
"Archer / Ranger" and come from client 1784.

### Animation Event (28 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u16 | unknown_08 | |
| `+0x0A` | u16 | unknown_0a | |
| `+0x0C` | u16 | unknown_0c | |
| `+0x0E` | u32 | mesh_ref | |
| `+0x12` | u16 | unknown_12 | |
| `+0x14` | u32 | unknown_14 | |
| `+0x18` | u32 | unknown_18 | |

### Hit Part (25 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | bone_ref | |
| `+0x04` | f32 | unknown_04 | |
| `+0x08` | bytes[12] | unknown_08 | |
| `+0x14` | u32 | unknown_14 | |
| `+0x18` | u8 | unknown_18 | |

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | `1.0`, `12.0`, `20.0` |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 155 | attack_fields | |
| `attack_fields+0x00` | Attack Skill Fields if type = 1 | attack_skill_fields | |
| `attack_skill_fields+0x00` | Attack Arrow Fields if type = 2 | attack_arrow_fields | |
| `attack_arrow_fields+0x00` | Attack Arrow Skill Fields if type = 3 | attack_arrow_skill_fields | |
| `attack_arrow_skill_fields+0x00` | Attack Catch Fields if type = 4 | attack_catch_fields | |
| `attack_catch_fields+0x00` | Attack Throw Fields if type = 5 | attack_throw_fields | |
| `attack_throw_fields+0x00` | Effect Fields if type = 6 | effect_fields | |
| `effect_fields+0x00` | Effect Ground Fields if type = 7 | effect_ground_fields | |
| `effect_ground_fields+0x00` | Switch Fields if type = 8 | switch_fields | |
| `switch_fields+0x00` | Switch Chain Fields if type = 9 | switch_chain_fields | |
| `switch_chain_fields+0x00` | Switch Target Fields if type = 10 | switch_target_fields | |
| `switch_target_fields+0x00` | Switch Change Fields if type = 12 | switch_change_fields | |
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 165 or type = 166 or type = 167 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 74 | name_fields | |
| `name_fields+0x00` | Bubble Fields if type = 23 | bubble_fields | |
| `bubble_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 158 or type = 159 or type = 168 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 164 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 157 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 162 | two_byte_fields | |
| `two_byte_fields+0x00` | Lua Event Fields if type = 111 | lua_event_fields | |
| `lua_event_fields+0x00` | Decal Fields if type = 112 | decal_fields | |
| `decal_fields+0x00` | Light Fields if type = 120 or type = 123 or type = 142 | light_fields | |
| `light_fields+0x00` | Weather Fields if type = 121 | weather_fields | |
| `weather_fields+0x00` | Pose Fields if type = 129 | pose_fields | |
| `pose_fields+0x00` | Cannon Predict Fields if type = 135 | cannon_predict_fields | |
| `cannon_predict_fields+0x00` | Wave Fields if type = 137 | wave_fields | |
| `wave_fields+0x00` | Model Animation Fields if type = 140 | model_animation_fields | |
| `model_animation_fields+0x00` | Attack Skill Simple Fields if type = 145 | attack_skill_simple_fields | |
| `attack_skill_simple_fields+0x00` | Attack Arrow Skill Simple Fields if type = 146 | attack_arrow_skill_simple_fields | |
| `attack_arrow_skill_simple_fields+0x00` | Client Attack Fields if type = 152 | client_attack_fields | |
| `client_attack_fields+0x00` | Grenade Fields if type = 154 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 156 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 161 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 169 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 171 | play_animation_fields | |

### Element (variable: 80 bytes + records and parameters)

The 1784 loader `0x1417c7230`. On client 1784, 20,283 elements of the
class and object charts and the 76,993 of the PcRaw file read with it.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` on all 7,747 elements of 200 charts checked |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart on all 7,747 of them |
| `+0x08` | u32[11] | unknown_str_refs_08 | The loader stores the eighth before the seventh |
| `+0x34` | u32 | unknown_34 | |
| `+0x38` | u32[2] | unknown_str_refs_38 | |
| `+0x40` | u64 | record_count | |
| `+0x48` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | At most `0x158` in the loader; `337` on all 76,993 elements of the PcRaw file |
| `records+0x08` | Element Parameters if parameter_size = 337 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 337 | unknown_parameters | |

### Element Record (variable: 13 bytes + set and values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | Condition Set | set | |
| `set+0x00` | u32 | unknown_set_00 | |
| `set+0x04` | u8 | value_count | |
| `set+0x05` | u8[value_count] | values | |

### Element Parameters (337 bytes)

The summary attribute each field matches is in its Notes; the enum values
are in the table after this one.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | `StartFrame` on 687 of 697 / 922 of 925 |
| `+0x0C` | f32 | end_frame | `EndFrame` on 1,163 of 1,196 / 1,252 of 1,265; `-1` on 2,925 of the 2,930 / 3,777 of the 3,781 without one |
| `+0x10` | f32 | animation_speed | `AnimationSpeed` on 1,746 of 1,796 / 2,392 of 2,432 |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | `Rotation` in minus radians (90 is `-pi/2`) on 574 of 575 / 640 of 640 |
| `+0x20` | bytes[36] | unknown_20 | |
| `+0x44` | i32 | unknown_44 | `-1` on 4,078 of the 4,082 / 4,769 of the 4,990 without a `StartAvoidTime`, but equal to it on only 18 of 44 / 45 of 56 |
| `+0x48` | i32 | unknown_48 | `-1` on 4,078 of the 4,082 / 4,769 of the 4,990 without an `EndAvoidTime`, but equal to it on only 18 of 44 / 37 of 56 |
| `+0x4C` | bytes[88] | unknown_4c | |
| `+0xA4` | f32 | animation_speed_dup | Same value as `animation_speed` on all 76,993 elements of the PcRaw file |
| `+0xA8` | bytes[64] | unknown_a8 | |
| `+0xE8` | i32 | skill_no | `SkillNo` on 313 of 314 / 477 of 477; `0` on 62,269 of the 76,993 elements |
| `+0xEC` | bytes[8] | unknown_ec | |
| `+0xF4` | i32 | apply_sp | `ApplySp` on 334 of 334 / 440 of 531; `0` on all 3,792 Archer actions without one |
| `+0xF8` | bytes[25] | unknown_f8 | |
| `+0x111` | u8 | unknown_111 | `0` on 76,981 of the 76,993 |
| `+0x112` | u8 | unknown_112 | `10` on all 76,993, as `RandomNumberRange` is in every summary entry; a constant, so not named |
| `+0x113` | u8 | unknown_113 | `0` on all 76,993 |
| `+0x114` | u8 | action_type | `ActionType` on 4,108 of 4,126 / 5,028 of 5,046; the misses are the 14 `Slope` actions and 4 others |
| `+0x115` | u8 | move_direction | `MoveDirection` on 4,089 of 4,095 / 5,030 of 5,032 named values |
| `+0x116` | u8 | sp_use_type | `SpUseType` on 872 of 879 / 1,224 of 1,320 |
| `+0x117` | bytes[6] | unknown_117 | |
| `+0x11D` | u8 | apply_speed_buff_type | `ApplySpeedBuffType` on 1,151 of 1,170 / 2,152 of 2,158 |
| `+0x11E` | bytes[23] | unknown_11e | |
| `+0x135` | u8 | navigation_type | Bit flags of `NavigationType` on 4,108 of 4,126 / 5,036 of 5,046 |
| `+0x136` | bytes[11] | unknown_136 | |
| `+0x141` | u8 | item_access_level | `ItemAccessLevel` on 587 of 587 / 702 of 702 |
| `+0x142` | bytes[15] | unknown_142 | |

The enum values below are the ones the matched actions use, unless the row
names another source.

| Field | Values |
| --- | --- |
| `action_type` | `Move` 0, `ForcedMove` 1, `Attack` 2, `ArrowAttack` 3, `Skill` 4, `ArrowSkill` 5, `CombineWave` 6, `Defence` 7, `Misc` 8, `Catch` 9, `Collect` 10, `Product_Prepare` 11, `Product_Failed` 12, `Product_Start` 13, `Product_Wait` 14, `Product_Progress` 15, `Product_Finish` 16, `RideOn_Prepare` 17, `RideOn_Failed` 19, `RideOff_Do` 21, `Arrest_Target` 30, `Die` 31, `Build_Tent` 34, `TakeDown_Tent` 35, `MiniGame17` 53, `UseItem` 58, `Manufacture` 59, `ClimbWall1` 60, `ClimbWall2` 61, `ClimbWall3` 62, `RepairItem` 64, `Taming_Start` 65, `Taming_Step1` 66, `Taming_Step2` 67, `Taming_End` 68, `ReadBook` 69, `Campfire` 70, `SwimmingStep` 71, `CanntSwimmingStep` 72, `UseInstallation_Prepare` 73, `UseInstallation_Do` 74, `UseInstallation_Failed` 75, `UsingInstallation` 76, `FinishUseInstallation` 77, `WaitIdle` 78, `Takedown_Cannon` 81, `SummonCharacter` 82, `Alchemy` 83, `Commond_Repair` 84, `ActiveSkill` 85, `Building_Upgrade` 86, `Banquet` 91, `DefencePose` 94, `Training` 95, `GrenadePrepare` 101, `GrenadeStart` 103, `Build_Tent_Kit` 105, `IceFishingMiniGame` 106 |
| `move_direction` | `Foward` 0, `Foward_Direction` 2, `Backward_Direction` 3, `Foward_Direction_Fix` 4, `Backward_Direction_Fix` 5, `Foward_Camera_Direction` 8 (the server's spelling) |
| `sp_use_type` | `Once` 0, `Continue` 1, `Recover` 2, `Stop` 3, `Reset` 4, `None` 5, the order of the server code's `ESpUseType`. The matched actions use 0, 1 and 3; `Recover` 2 is on 3,247 of 3,247 / 3,698 of 3,726 actions whose entry has no `SpUseType` |
| `apply_speed_buff_type` | `Move` 0, `Attack` 1, `Cast` 2, `None` 3, the order of the server code's `EApplySpeedBuffType`. The matched actions use 0 and 1; `None` 3 is on all 2,956 / 2,888 actions whose entry has none |
| `navigation_type` | `air` 0x01, `wall` 0x02, `reserved0` 0x04, `reserved1` 0x08, `ground` 0x10, `under_ground` 0x20, `water` 0x40, `under_water` 0x80 |

## Frame Event Types

The type picks the event's class and the fields after the condition sets.
The 1784 client names the classes (`ge::ActionChart_FrameEvent_*`, 172
types from `0x00` to `0xAB`). Client 3483 uses the same ids: on 312 charts
whose event lists have the same length on both clients, every event of
client 3483 starts with the type of the event at the same place on client
1784. Layout 5 changed ten readers (Attack Catch, Effect, Effect Ground,
the three Order types, Sound Kill, the sound types, StartCasting, Attack
Bounds, Model Animation and Set Battle FX) and added twelve types after
`0xAB`, which have no 1784 class name. The other types with events in the
last column have the 1784 fields; a type with no events there is not checked
in Layout 5. The layouts between took the changes in steps: Layout 2
(client 2335) has the Order and Sound Kill readers and the types after
`0xAB`, Layout 3 (client 2919) also Attack Bounds, Model Animation and Set
Battle FX, Layout 4 (client 3258) also Effect, Effect Ground and
StartCasting, and Layout 5 Attack Catch and the sound types. Layout 6
(client 3561) widened the character keys of the three Order types.

The Layout 1 fields are the 1784 loader's, and the 1784 PcRaw file and 724
of the 728 class and object charts of that client read with them to their
last byte (see Notes for the other four). The Layout 5 fields read the
client 3537 PcRaw file and 8,088 of the 8,104 charts of that client to their
last byte; the last column counts the events of those files.

| Type | Class (1784 client) | Layout 1 fields | Layout 5 and 6 fields | Events in the 1784 PcRaw file | Events on client 3537 |
| --- | --- | --- | --- | --- | --- |
| `0x00` | `ge::ActionChart_FrameEvent_Attack` | Attack Fields | Attack Fields | 1,081 | 4,055 |
| `0x01` | `ge::ActionChart_FrameEvent_AttackSkill` | Attack Skill Fields | Attack Skill Fields | 98,088 | 143,632 |
| `0x02` | `ge::ActionChart_FrameEvent_AttackArrow` | Attack Arrow Fields | Attack Arrow Fields | 686 | 1,228 |
| `0x03` | `ge::ActionChart_FrameEvent_AttackArrowSkill` | Attack Arrow Skill Fields | Attack Arrow Skill Fields | 20,606 | 26,984 |
| `0x04` | `ge::ActionChart_FrameEvent_AttackCatch` | Attack Catch Fields | Attack Catch Fields | 88 | 138 |
| `0x05` | `ge::ActionChart_FrameEvent_AttackThrow` | Attack Throw Fields | Attack Throw Fields | 42 | 67 |
| `0x06` | `ge::ActionChart_FrameEvent_Effect` | Effect Fields | Effect Fields | 93,658 | 727,789 |
| `0x07` | `ge::ActionChart_FrameEvent_EffectGround` | Effect Ground Fields | Effect Ground Fields | 199 | 3,474 |
| `0x08` | `ge::ActionChart_FrameEvent_EffectSwitch` | Switch Fields | Switch Fields | 3,100 | 93,741 |
| `0x09` | `ge::ActionChart_FrameEvent_EffectSwitchChain` | Switch Chain Fields | Switch Chain Fields | 498 | 356 |
| `0x0A` | `ge::ActionChart_FrameEvent_EffectSwitchTarget` | Switch Target Fields | Switch Target Fields | 18 | 16 |
| `0x0B` | `ge::ActionChart_FrameEvent_EffectSwitchTargetAllOff` | none | none | 3 | 13 |
| `0x0C` | `ge::ActionChart_FrameEvent_EffectSwitchChange` | Switch Change Fields | Switch Change Fields | 0 | 2 |
| `0x0D` | `ge::ActionChart_FrameEvent_EffectSwitchAllOff` | none | none | 1 | 37 |
| `0x0E` | `ge::ActionChart_FrameEvent_CharacterEffect` | Data Fields | Data Fields | 6,418 | 43,558 |
| `0x0F` | `ge::ActionChart_FrameEvent_GrassShake` | Data Fields | Data Fields | 102 | 1,360 |
| `0x10` | `ge::ActionChart_FrameEvent_CameraShake` | Data Fields | Data Fields | 6,073 | 53,124 |
| `0x11` | `ge::ActionChart_FrameEvent_CameraDirShake` | Data Fields | Data Fields | 44 | 738 |
| `0x12` | `ge::ActionChart_FrameEvent_CameraMotion` | Camera Motion Fields | Camera Motion Fields | 26 | 59 |
| `0x13` | `ge::ActionChart_FrameEvent_CameraPulse` | Camera Pulse Fields | Camera Pulse Fields | 0 | 0 |
| `0x14` | `ge::ActionChart_FrameEvent_OrderToSummon` | Name Fields | Order Fields | 471 | 889 |
| `0x15` | `ge::ActionChart_FrameEvent_OrderToHorse` | Name Fields | Order Fields | 3 | 6 |
| `0x16` | `ge::ActionChart_FrameEvent_OrderToRideVehicle` | Name Fields | Order Fields | 40 | 60 |
| `0x17` | `ge::ActionChart_FrameEvent_ShowBubbleBox` | Bubble Fields | Bubble Fields | 43 | 3,227 |
| `0x18` | `ge::ActionChart_FrameEvent_Delay` | Value Fields | Value Fields | 19 | 30 |
| `0x19` | `ge::ActionChart_FrameEvent_AnimationSpeed` | Two Value Fields | Two Value Fields | 2,378 | 49,126 |
| `0x1A` | `ge::ActionChart_FrameEvent_Speed` | Two Value Fields | Two Value Fields | 6,762 | 108,343 |
| `0x1B` | `ge::ActionChart_FrameEvent_Rotate` | Data Fields | Data Fields | 179 | 29,924 |
| `0x1C` | `ge::ActionChart_FrameEvent_Variable` | Name Data Fields | Name Data Fields | 961 | 1,766 |
| `0x1D` | `ge::ActionChart_FrameEvent_SwordTrail` | Sword Trail Fields | Sword Trail Fields | 1,146 | 8,779 |
| `0x1E` | `ge::ActionChart_FrameEvent_BounceBack` | Value Fields | Value Fields | 2 | 2 |
| `0x1F` | `ge::ActionChart_FrameEvent_PushBack` | Value Fields | Value Fields | 0 | 0 |
| `0x20` | `ge::ActionChart_FrameEvent_PickItemDropList` | none | none | 3 | 3 |
| `0x21` | `ge::ActionChart_FrameEvent_MeshOn` | Mesh Fields | Mesh Fields | 654 | 45,157 |
| `0x22` | `ge::ActionChart_FrameEvent_MeshOff` | Mesh Fields | Mesh Fields | 802 | 51,154 |
| `0x23` | `ge::ActionChart_FrameEvent_Jump` | Jump Fields | Jump Fields | 355 | 832 |
| `0x24` | `ge::ActionChart_FrameEvent_WeaponIn` | Weapon Fields | Weapon Fields | 403 | 2,624 |
| `0x25` | `ge::ActionChart_FrameEvent_WeaponOut` | Weapon Fields | Weapon Fields | 359 | 2,434 |
| `0x26` | `ge::ActionChart_FrameEvent_WeaponMeshOn` | Weapon Mesh Fields | Weapon Mesh Fields | 392 | 3,262 |
| `0x27` | `ge::ActionChart_FrameEvent_WeaponMeshOff` | Weapon Mesh Fields | Weapon Mesh Fields | 371 | 2,894 |
| `0x28` | `ge::ActionChart_FrameEvent_PointBlur` | Data Fields | Data Fields | 3,431 | 13,851 |
| `0x29` | `ge::ActionChart_FrameEvent_ChromaticBlur` | Data Fields | Data Fields | 204 | 418 |
| `0x2A` | `ge::ActionChart_FrameEvent_Blur` | Data Fields | Data Fields | 475 | 915 |
| `0x2B` | `ge::ActionChart_FrameEvent_SlowMotion` | Data Fields | Data Fields | 688 | 1,047 |
| `0x2C` | `ge::ActionChart_FrameEvent_ColorByPass` | Data Fields | Data Fields | 44 | 77 |
| `0x2D` | `ge::ActionChart_FrameEvent_ColorBalance` | Data Fields | Data Fields | 18 | 65 |
| `0x2E` | `ge::ActionChart_FrameEvent_Glitter` | Glitter Fields | Glitter Fields | 27 | 1,111 |
| `0x2F` | `ge::ActionChart_FrameEvent_BoneScale` | Name Data Fields | Name Data Fields | 28 | 491 |
| `0x30` | `ge::ActionChart_FrameEvent_SoundKill` | Data Fields | Sound Kill Fields | 76 | 768 |
| `0x31` | `ge::ActionChart_FrameEvent_SoundBase` | Data Fields | Sound Fields | 0 | 0 |
| `0x32` | `ge::ActionChart_FrameEvent_Sound` | Data Fields | Sound Fields | 7,814 | 228,656 |
| `0x33` | `ge::ActionChart_FrameEvent_Voice` | Data Fields | Sound Fields | 4,080 | 48,025 |
| `0x34` | `ge::ActionChart_FrameEvent_SoundExternal` | Sound External Fields | Sound External Fields | 0 | 0 |
| `0x35` | `ge::ActionChart_FrameEvent_SoundWeaponSwing` | Data Fields | Sound Fields | 566 | 5,355 |
| `0x36` | `ge::ActionChart_FrameEvent_SoundFootstep` | Data Fields | Sound Fields | 6,001 | 63,270 |
| `0x37` | `ge::ActionChart_FrameEvent_SoundJumpUp` | Data Fields | Sound Fields | 0 | 0 |
| `0x38` | `ge::ActionChart_FrameEvent_SoundJumpLand` | Data Fields | Sound Fields | 111 | 665 |
| `0x39` | `ge::ActionChart_FrameEvent_SoundMovement` | Data Fields | Sound Fields | 5,829 | 50,139 |
| `0x3A` | `ge::ActionChart_FrameEvent_SoundWeaponIn` | Data Fields | Sound Fields | 12 | 250 |
| `0x3B` | `ge::ActionChart_FrameEvent_SoundWeaponOut` | Data Fields | Sound Fields | 19 | 268 |
| `0x3C` | `ge::ActionChart_FrameEvent_SoundImpact` | Data Fields | Sound Fields | 0 | 512 |
| `0x3D` | `ge::ActionChart_FrameEvent_SoundCommon` | Data Fields | Sound Fields | 1,084 | 11,502 |
| `0x3E` | `ge::ActionChart_FrameEvent_SoundBodyfall` | Data Fields | Sound Fields | 69 | 6,452 |
| `0x3F` | `ge::ActionChart_FrameEvent_SoundMovementStop` | Data Fields | Sound Fields | 11 | 67 |
| `0x40` | `ge::ActionChart_FrameEvent_SoundWeaponReady` | Data Fields | Sound Fields | 35 | 175 |
| `0x41` | `ge::ActionChart_FrameEvent_SoundPassingGrass` | Data Fields | Sound Fields | 0 | 0 |
| `0x42` | `ge::ActionChart_FrameEvent_SoundEvent` | Name Data Fields | Name Data Fields | 0 | 0 |
| `0x43` | `ge::ActionChart_FrameEvent_FacialAnimation` | Name Data Fields | Name Data Fields | 726 | 10,780 |
| `0x44` | `ge::ActionChart_FrameEvent_FacialAnimationWeight` | Two Value Fields | Two Value Fields | 535 | 6,844 |
| `0x45` | `ge::ActionChart_FrameEvent_FaceMorphWeight` | Two Value Fields | Two Value Fields | 635 | 7,084 |
| `0x46` | `ge::ActionChart_FrameEvent_KeepAimOn` | none | none | 40 | 44 |
| `0x47` | `ge::ActionChart_FrameEvent_KeepAimOff` | none | none | 13 | 20 |
| `0x48` | `ge::ActionChart_FrameEvent_Collect` | none | none | 3 | 4 |
| `0x49` | `ge::ActionChart_FrameEvent_Product` | none | none | 1 | 1 |
| `0x4A` | `ge::ActionChart_FrameEvent_ReTargetPosition` | Name Fields | Name Fields | 19 | 1,270 |
| `0x4B` | `ge::ActionChart_FrameEvent_ChangeSpeedToTarget` | Data Fields | Data Fields | 114 | 181 |
| `0x4C` | `ge::ActionChart_FrameEvent_FindTarget` | Data Fields | Data Fields | 188 | 389 |
| `0x4D` | `ge::ActionChart_FrameEvent_SetFindedTarget` | Value Fields | Value Fields | 90 | 76 |
| `0x4E` | `ge::ActionChart_FrameEvent_SetCameraFov` | Camera Fields | Camera Fields | 2,721 | 5,668 |
| `0x4F` | `ge::ActionChart_FrameEvent_ResetCameraFov` | Value Fields | Value Fields | 942 | 1,908 |
| `0x50` | `ge::ActionChart_FrameEvent_SetCameraPos` | Camera Fields | Camera Fields | 1,780 | 4,017 |
| `0x51` | `ge::ActionChart_FrameEvent_ResetCameraPos` | Value Fields | Value Fields | 536 | 1,223 |
| `0x52` | `ge::ActionChart_FrameEvent_RiderIK` | Byte Fields | Byte Fields | 34 | 38 |
| `0x53` | `ge::ActionChart_FrameEvent_AdditiveAnimation` | Additive Fields | Additive Fields | 1 | 34 |
| `0x54` | `ge::ActionChart_FrameEvent_LookAt` | Byte Fields | Byte Fields | 24 | 60 |
| `0x55` | `ge::ActionChart_FrameEvent_StartCameraWave` | Data Fields | Data Fields | 0 | 4 |
| `0x56` | `ge::ActionChart_FrameEvent_StopCameraWave` | none | none | 1 | 1 |
| `0x57` | `ge::ActionChart_FrameEvent_MovePos` | Data Fields | Data Fields | 43 | 407 |
| `0x58` | `ge::ActionChart_FrameEvent_VaryStat` | Data Fields | Data Fields | 8,572 | 7,880 |
| `0x59` | `ge::ActionChart_FrameEvent_VaryVehicleStat` | Data Fields | Data Fields | 143 | 208 |
| `0x5A` | `ge::ActionChart_FrameEvent_TowerAim` | Data Fields | Data Fields | 0 | 47 |
| `0x5B` | `ge::ActionChart_FrameEvent_Fishing` | none | none | 1 | 33 |
| `0x5C` | `ge::ActionChart_FrameEvent_SetHitPartHp` | Data Fields | Data Fields | 0 | 68 |
| `0x5D` | `ge::ActionChart_FrameEvent_VaryHitPartHp` | Data Fields | Data Fields | 0 | 8 |
| `0x5E` | `ge::ActionChart_FrameEvent_SetHitPartAvoid` | Data Fields | Data Fields | 0 | 265 |
| `0x5F` | `ge::ActionChart_FrameEvent_BuildTent` | none | none | 1 | 1 |
| `0x60` | `ge::ActionChart_FrameEvent_TakeDownTent` | none | none | 1 | 1 |
| `0x61` | `ge::ActionChart_FrameEvent_RollRateDice` | none | none | 0 | 0 |
| `0x62` | `ge::ActionChart_FrameEvent_Manufacture` | none | none | 1 | 33 |
| `0x63` | `ge::ActionChart_FrameEvent_HideCharacter` | Value Fields | Value Fields | 129 | 6,355 |
| `0x64` | `ge::ActionChart_FrameEvent_RevealCharacter` | Value Fields | Value Fields | 124 | 4,345 |
| `0x65` | `ge::ActionChart_FrameEvent_HeadLineMessage` | Two Byte Fields | Two Byte Fields | 55 | 65 |
| `0x66` | `ge::ActionChart_FrameEvent_RepairItem` | none | none | 1 | 1 |
| `0x67` | `ge::ActionChart_FrameEvent_Campfire` | none | none | 1 | 1 |
| `0x68` | `ge::ActionChart_FrameEvent_StartSitDownIk` | none | none | 2 | 2 |
| `0x69` | `ge::ActionChart_FrameEvent_EndSitDownIk` | none | none | 1 | 1 |
| `0x6A` | `ge::ActionChart_FrameEvent_Greet` | none | none | 1 | 1 |
| `0x6B` | `ge::ActionChart_FrameEvent_Steal` | none | none | 1 | 1 |
| `0x6C` | `ge::ActionChart_FrameEvent_StartCasting` | Value Fields | Casting Fields | 10 | 17 |
| `0x6D` | `ge::ActionChart_FrameEvent_CancelCasting` | none | none | 0 | 1 |
| `0x6E` | `ge::ActionChart_FrameEvent_ReadBook` | none | none | 1 | 1 |
| `0x6F` | `ge::ActionChart_FrameEvent_CallLuaEvent` | Lua Event Fields | Lua Event Fields | 291 | 518 |
| `0x70` | `ge::ActionChart_FrameEvent_CreateDecal` | Decal Fields | Decal Fields | 960 | 3,480 |
| `0x71` | `ge::ActionChart_FrameEvent_RetryActionMoveReady` | none | none | 0 | 0 |
| `0x72` | `ge::ActionChart_FrameEvent_RetryActionMove` | none | none | 3 | 2,677 |
| `0x73` | `ge::ActionChart_FrameEvent_WeaponType` | Value Fields | Value Fields | 169 | 307 |
| `0x74` | `ge::ActionChart_FrameEvent_FishingFloatIK` | Byte Fields | Byte Fields | 3 | 67 |
| `0x75` | `ge::ActionChart_FrameEvent_AdditionalDamageType` | Value Fields | Value Fields | 0 | 0 |
| `0x76` | `ge::ActionChart_FrameEvent_UsePetSkill` | Value Fields | Value Fields | 0 | 0 |
| `0x77` | `ge::ActionChart_FrameEvent_FlashBang` | Two Value Fields | Two Value Fields | 3 | 2 |
| `0x78` | `ge::ActionChart_FrameEvent_Lighten` | Light Fields | Light Fields | 486 | 1,784 |
| `0x79` | `ge::ActionChart_FrameEvent_Weather` | Weather Fields | Weather Fields | 0 | 1 |
| `0x7A` | `ge::ActionChart_FrameEvent_Thunder` | none | none | 0 | 2 |
| `0x7B` | `ge::ActionChart_FrameEvent_CharacterParticle` | Light Fields | Light Fields | 0 | 0 |
| `0x7C` | `ge::ActionChart_FrameEvent_SetBerserk` | Byte Fields | Byte Fields | 2 | 74 |
| `0x7D` | `ge::ActionChart_FrameEvent_OperateCommonGauge` | Data Fields | Data Fields | 37 | 107 |
| `0x7E` | `ge::ActionChart_FrameEvent_TakeDownCannon` | none | none | 1 | 1 |
| `0x7F` | `ge::ActionChart_FrameEvent_SummonCharacter` | none | none | 6 | 7 |
| `0x80` | `ge::ActionChart_FrameEvent_CannonAngle` | Byte Fields | Byte Fields | 4 | 4 |
| `0x81` | `ge::ActionChart_FrameEvent_PoseFemale` | Pose Fields | Pose Fields | 0 | 0 |
| `0x82` | `ge::ActionChart_FrameEvent_CameraRotate` | Data Fields | Data Fields | 37 | 128 |
| `0x83` | `ge::ActionChart_FrameEvent_CommandRepair` | none | none | 1 | 1 |
| `0x84` | `ge::ActionChart_FrameEvent_ActiveSkill` | none | none | 2 | 2 |
| `0x85` | `ge::ActionChart_FrameEvent_BuildingUpgrade` | none | none | 1 | 1 |
| `0x86` | `ge::ActionChart_FrameEvent_AttackBounds` | Data Fields | Attack Bounds Fields | 3 | 4,423 |
| `0x87` | `ge::ActionChart_FrameEvent_PredictCannonAtkPos` | Cannon Predict Fields | Cannon Predict Fields | 1,808 | 2,481 |
| `0x88` | `ge::ActionChart_FrameEvent_Banquet` | none | none | 1 | 1 |
| `0x89` | `ge::ActionChart_FrameEvent_GenerateWave` | Wave Fields | Wave Fields | 11 | 216 |
| `0x8A` | `ge::ActionChart_FrameEvent_WeaponBoneFlag` | Two Value Fields | Two Value Fields | 98 | 209 |
| `0x8B` | `ge::ActionChart_FrameEvent_ActionTimer` | Two Value Fields | Two Value Fields | 8 | 16 |
| `0x8C` | `ge::ActionChart_FrameEvent_ModelAnimation` | Model Animation Fields | Model Animation Fields | 48 | 2,270 |
| `0x8D` | `ge::ActionChart_FrameEvent_Observer` | none | none | 25 | 25 |
| `0x8E` | `ge::ActionChart_FrameEvent_Texture` | Light Fields | Light Fields | 0 | 0 |
| `0x8F` | `ge::ActionChart_FrameEvent_ResetTargetList` | none | none | 23 | 34 |
| `0x90` | `ge::ActionChart_FrameEvent_SummonCharacters` | Data Fields | Data Fields | 172 | 4,658 |
| `0x91` | `ge::ActionChart_FrameEvent_AttackSkillSimple` | Attack Skill Simple Fields | Attack Skill Simple Fields | 0 | 1,538 |
| `0x92` | `ge::ActionChart_FrameEvent_AttackArrowSkillSimple` | Attack Arrow Skill Simple Fields | Attack Arrow Skill Simple Fields | 0 | 1 |
| `0x93` | `ge::ActionChart_FrameEvent_ResetGuard` | none | none | 1 | 1 |
| `0x94` | `ge::ActionChart_FrameEvent_BaseMeshOff` | none | none | 0 | 0 |
| `0x95` | `ge::ActionChart_FrameEvent_ControlApStack` | none | none | 0 | 0 |
| `0x96` | `ge::ActionChart_FrameEvent_Ragdollize` | none | none | 0 | 0 |
| `0x97` | `ge::ActionChart_FrameEvent_ReqGuildTeamBattle` | none | none | 3 | 0 |
| `0x98` | `ge::ActionChart_FrameEvent_AtackForClient` | Client Attack Fields | Client Attack Fields | 976 | 1,308 |
| `0x99` | `ge::ActionChart_FrameEvent_ResetUpper` | none | none | 0 | 0 |
| `0x9A` | `ge::ActionChart_FrameEvent_ThrowGrenade` | Grenade Fields | Grenade Fields | 1 | 1 |
| `0x9B` | `ge::ActionChart_FrameEvent_UnsafenGrenade` | Attack Fields | Attack Fields | 1 | 1 |
| `0x9C` | `ge::ActionChart_FrameEvent_PredGrenadePath` | Grenade Path Fields | Grenade Path Fields | 2 | 2 |
| `0x9D` | `ge::ActionChart_FrameEvent_MouseFocus` | Byte Fields | Byte Fields | 2 | 2 |
| `0x9E` | `ge::ActionChart_FrameEvent_SetIgnoreAggroFlag` | Value Fields | Value Fields | 0 | 2 |
| `0x9F` | `ge::ActionChart_FrameEvent_UVAnimationSpeed` | Value Fields | Value Fields | 0 | 0 |
| `0xA0` | `ge::ActionChart_FrameEvent_SpawnTotem` | none | none | 1 | 0 |
| `0xA1` | `ge::ActionChart_FrameEvent_SetBattleFX` | Battle FX Fields | Battle FX Fields | 85 | 700 |
| `0xA2` | `ge::ActionChart_FrameEvent_VehicleMeshOff` | Two Byte Fields | Two Byte Fields | 0 | 0 |
| `0xA3` | `ge::ActionChart_FrameEvent_ClearRestriction` | none | none | 0 | 0 |
| `0xA4` | `ge::ActionChart_FrameEvent_CannonAttackBounds` | Name Data Fields | Name Data Fields | 10 | 10 |
| `0xA5` | `ge::ActionChart_FrameEvent_ReturnToPos` | Data Fields | Data Fields | 11 | 12 |
| `0xA6` | `ge::ActionChart_FrameEvent_DecreaseSkillCoolTime` | Data Fields | Data Fields | 21 | 354 |
| `0xA7` | `ge::ActionChart_FrameEvent_DecreaseSubResourcePoint` | Data Fields | Data Fields | 3 | 3 |
| `0xA8` | `ge::ActionChart_FrameEvent_DecreaseAllSkillCoolTime` | Value Fields | Value Fields | 1 | 1 |
| `0xA9` | `ge::ActionChart_FrameEvent_PlayCutscene` | Cutscene Fields | Cutscene Fields | 0 | 0 |
| `0xAA` | `ge::ActionChart_FrameEvent_BuildTentKit` | none | none | 1 | 1 |
| `0xAB` | `ge::ActionChart_FrameEvent_PlayAnimation` | Play Animation Fields | Play Animation Fields | 9 | 54 |
| `0xAC` | not in the 1784 client | - | Value Fields | 0 | 13 |
| `0xAD` | not in the 1784 client | - | Two Value Fields | 0 | 2 |
| `0xAE` | not in the 1784 client | - | none | 0 | 1 |
| `0xAF` | not in the 1784 client | - | Wave Fields | 0 | 10 |
| `0xB0` | not in the 1784 client | - | Two Value Fields | 0 | 10 |
| `0xB1` | not in the 1784 client | - | Two Value Fields | 0 | 1 |
| `0xB2` | not in the 1784 client | - | Value Fields | 0 | 5 |
| `0xB3` | not in the 1784 client | - | Name Fields | 0 | 4 |
| `0xB4` | not in the 1784 client | - | Two Value Fields | 0 | 15 |
| `0xB5` | not in the 1784 client | - | Byte Fields | 0 | 2 |
| `0xB6` | not in the 1784 client | - | Data Fields | 0 | 1 |
| `0xB7` | not in the 1784 client | - | none | 0 | 1 |

## Notes

- On client 3537, 8,088 of the 8,104 charts (`pc_actionchartpackagepcraw.paac`
  aside) and the PcRaw file read with Layout 5 to their last byte, the 33
  class charts among them. Seven more read with an older layout:
  `cash/c0040_customizing_ceiling_crio_3_active.paac` and
  `npc/npc_atoraxionknowledge_normal.paac` with Layout 4,
  `npc/npc_social_pedu_moving.paac`, `_stand1`, `_stand2` and
  `riding/monster/ridingmonster_desertogre_thorn_common.paac` with Layout 3,
  and `pc_summon/wblanket_normal.paac` with Layout 2. The thorn chart is the
  same file as on clients 2919 and 3258. The other 9 are in Open Questions.
  No version field tells the layouts apart.
- Client 3483 has no test client here. Its PcRaw file and 12 of 13 charts
  extracted from it read with Layout 5 to their last byte; the other one is
  `object/t0050_characterselect_pnym_normal.paac`, the same file as on
  clients 2919, 3258 and 3537. The client 3483 row of Versions comes from
  these copies of the three sample files.
- On client 1784, 724 of the 728 charts in the archives of the doc's sample
  files read with Layout 1 to their last byte, together with the PcRaw file.
  The other four (`pc/10_pjw/kunoichiaction_noweapon.paac` and its
  `_simple` copy, `pc/14_plw/shytribeaction_noweaponmain_m.paac` and
  `infinitydefence/monster/24/m0150_valstoneorc_f_named.paac`) are not in
  that client's `actionchartheader.paach` and have 106-byte effect
  parameters. Their attachment count sits at byte `0x67` of those 106
  bytes; the 1784 loader reads byte `0x70`, past their end, so it cannot
  read these four either.
- Each class chart action links to an element of its client's PcRaw file
  whose name hashes to the action's `action_hash`: all 23,062 actions of
  `elfaction_noweapon.paac` on client 2335, 22,312 on client 2919 and
  22,949 on client 3258.
- A read past the end of the file leaves a field at its default in the
  client loader instead of failing, so a wrong layout reads on silently.
- On client 3537, the 917 `npc/` charts that read hold 130,693 transition
  indexes, and each names a Condition Record of its own chart. Each record's
  `target_action` names an action of the chart: for an action `X_Idx<n>` it
  is `<target_action>_Idx<n>` on 95,258 transitions and the full action name
  on 17,040. The 574 `npc/` charts of client 1784 that read show the same
  (50,862 indexes, 30,341 and 10,192 transitions).
- On client 1784, `WAIT_Idx67` of `npc/quest/renewal/npc_main_quest.paac`
  tries records 144 to 155, then record 12. Records 144 to 151 lead to `HIDE`
  or `APPEAR` by the state of quests (21117, 14) and (21117, 2), records 152
  to 155 to `APPEAR` by the state of quest (21117, 1), and record 12, with no
  Extra Condition, back to `WAIT`. All 320 Extra Conditions of that chart are
  kind `0x61` with operator `0` and states `1` to `4`.

## Open Questions

### Charts That Fit No Layout

On clients 3537 and 3561, the same 9 charts read with no layout:
`summon/war_monster/m0002_ogre_war.paac`,
`summon/war_monster/m0119_cyclops_war.paac`,
`npc/terrmian_treasure_event.paac`,
`riding/monster/ridingmonster_ancientbird_f_thorn_common.paac`,
`object/t0050_characterselect_pnym_normal.paac`,
`npc/npc_abyssone_interaction.paac`,
`pc_summon/m0075_shaitreedummer_f_normal.paac`,
`summon/summon_generalwardoor.paac` and
`summon/summon_woodenfencefight.paac`. None of them has an entry in the
client's [`actionchartheader.paach`](actionchartheader_paach.md); of the
8,105 `.paac` files of client 3537, 35 have none, and every chart that
reads with no layout is among them, as are the four unreadable charts of
client 1784 (see Notes). The ancient bird thorn chart and the pnym chart are
the same files as on client 2919, where they do not read either.

They look like charts saved by clients between the test clients, none of
which has `.paac` archives here. The first three read to their last byte
with Layout 3 and the Layout 5 Package head (two u8), the pnym and abyssone
charts with Layout 2 and 42 Slot Entries, and the gate and fence charts
with 42 Slot Entries and three item lists of 9-byte items. No layout is written for these shapes: no client file shows
them, and the client header does not list the charts.

### Element Items in Layouts 3 to 5

The Layout 3 to 5 Element keeps the Element Records of Layout 1 but has
three item lists after them. An Element Item looks like a range (`0` to
`0x7FFFFFFFFFFFFFFF` on most) and an Element Float Item like the same with
f32 bounds (`0` to 2^63 on most), each with a u8 in front; what they limit
is not known.

### Where start_frame, end_frame and animation_speed Went

The Layout 2 to 5 Element Parameters hold the other named Layout 1 fields,
but no place matches `start_frame`, `end_frame` or `animation_speed`: on
the 27,509 elements the client 1784 and 3537 PcRaw files share, the bytes
`0x14` to `0x27` of the Layout 5 parameters are the same on every element
(the f32 at `0x24` is `1.0` on all of them), where Layout 1's three fields
vary. The Element Float Items (an f32 pair with a u8 in front) are a lead for
the frame ranges.

### Which `_Idx<n>` an NPC Takes

A quest NPC's chart holds one copy of each action per `n` (`WAIT_Idx67`,
`HIDE_Idx67`), and an `X_Idx<n>` action leads to the `_Idx<n>` action of its
target. Which `n` an NPC starts in is not known. The lead is an action index
per NPC: Edan would be `67`.

### Quest States 1 and 3

The game code of client 1784 sets state `1` for a quest that is neither
cleared nor in progress and whose accept condition holds, and state `3` for
a quest in progress that passes one more check than state `2`. Whether these are
"can be accepted" and "objectives done" is not confirmed.

### Other Condition Kinds

Kinds other than `0x61` and `0x62` are not named. On client 3537 the `npc/`
charts also use kinds `0x01`, `0x25`, `0x26`, `0x79` and `0xB0`, among
others. How the Condition Sets of a record with two or three sets combine,
and what the U16 List `condition_list` holds (`1` on every non-empty list
of `npc/quest/renewal/npc_main_quest.paac`, clients 1784 and 3537), is not
known either.

### Which Field Holds StaminaSpeed

The server's per-weapon summaries give each action a `StaminaSpeed`. The
other summary fields have their place in Layout 1 (Action Data and Element
Parameters), but on client 1784 every Archer and Ranger action with a
summary entry has `StaminaSpeed` `1`, so a match cannot place it. A client
whose summaries have other values, together with its own Layout 1 charts,
would answer it.
