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
its table is in each layout. The field notes come from the loader of client
1784, which reads Layout 18. A chart that was not built again keeps the layout
of the client it came with, so one client's folder holds charts of several
layouts.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                                              | Bytes       | Records                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Row bytes               |
| ------ | -------------- | ----------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------- |
| 27     | 3561 and later | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,071       | 2 Animation, 2 Mesh Part, 42 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Float Item, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 1                       |
| 27     | 3561 and later | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 8,158,767   | 2,453 Animation, 60 U32 List, 60 U64 List, 169 Animation Event, 8 List Pair, 15 List Entry, 14 List Weight, 4 List Group, 264 Mesh Part, 1,615 Effect Attachment, 1,630 Effect Data, 1,630 Effect, 246 Unknown Row, 42 Slot Entry, 26,424 Branch Row, 2,175 Branch, 62,247 Action Row B, 23,466 Action Data, 23,466 Element Link, 23,466 Action, 140 Package, 578 Key Pair, 5,815 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 27     | 3561 and later | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 8,129,313   | 2,504 Animation, 61 U32 List, 61 U64 List, 130 Animation Event, 10 List Pair, 17 List Entry, 15 List Weight, 5 List Group, 272 Mesh Part, 1,615 Effect Attachment, 1,630 Effect Data, 1,630 Effect, 246 Unknown Row, 42 Slot Entry, 56,295 Action Row B, 22,506 Action Data, 22,506 Element Link, 22,506 Action, 140 Package, 832 Key Pair, 2,052 Branch, 26,200 Branch Row, 11,129 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 22                      |
| 27     | 3561 and later | `pc_actionchartpackagepcraw.paac`                                 | 135,515,156 | 538,443 Extra Condition, 424,360 Wide List, 692,500 Condition Set, 102,529 Condition Record, 112,088 U16 List, 2,181 Name Data Fields, 328,523 Frame Event, 330 Lua Event Fields, 1,061 Weapon Fields, 3,309 Switch Fields, 268 Switch Chain Fields, 2,652 Mesh Fields, 1,173 Weapon Mesh Fields, 522 Battle FX Fields, 135,769 Effect Attachment, 129,037 Effect Data, 128,831 Effect Fields, 27,519 Sound Fields, 7,333 Camera Fields, 32,105 Data Fields, 68 Sound Kill Fields, 902 Order Fields, 113 Model Animation Fields, 12,987 Two Value Fields, 2,886 Value Fields, 45 Camera Motion Fields, 75,968 Attack Skill Fields, 561 Attack Fields, 206 Effect Ground Fields, 683 Jump Fields, 68 Byte Fields, 19,165 Attack Arrow Skill Fields, 65 Two Byte Fields, 1,106 Sword Trail Fields, 44 Bubble Fields, 17 Casting Fields, 10 Switch Target Fields, 595 Light Fields, 2 Grenade Path Fields, 493 Attack Arrow Fields, 1,010 Decal Fields, 136 Attack Catch Fields, 57 Attack Throw Fields, 30 Glitter Fields, 1,325 Client Attack Fields, 9 Play Animation Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 17 Name Fields, 48,169 Element Item, 189,847 Element Float Item, 103,097 Element Parameters, 103,097 Element, 3,347 Element Group, 440,013 Element Record | 8 to 304, 27 on average |
| 26     | 3454 to 3537   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,071       | 2 Animation, 2 Mesh Part, 42 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Float Item, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 1                       |
| 26     | 3454 to 3537   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 8,103,834   | 2,452 Animation, 60 U32 List, 60 U64 List, 168 Animation Event, 8 List Pair, 15 List Entry, 14 List Weight, 4 List Group, 264 Mesh Part, 1,589 Effect Attachment, 1,604 Effect Data, 1,604 Effect, 245 Unknown Row, 42 Slot Entry, 26,040 Branch Row, 2,163 Branch, 61,993 Action Row B, 23,399 Action Data, 23,399 Element Link, 23,399 Action, 140 Package, 578 Key Pair, 5,737 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 26     | 3483 to 3537   | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 8,066,228   | 2,503 Animation, 61 U32 List, 61 U64 List, 129 Animation Event, 10 List Pair, 17 List Entry, 15 List Weight, 5 List Group, 272 Mesh Part, 1,589 Effect Attachment, 1,604 Effect Data, 1,604 Effect, 245 Unknown Row, 42 Slot Entry, 56,041 Action Row B, 22,439 Action Data, 22,439 Element Link, 22,439 Action, 140 Package, 832 Key Pair, 2,040 Branch, 25,816 Branch Row, 11,051 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 22                      |
| 26     | 3454 to 3537   | `pc_actionchartpackagepcraw.paac`                                 | 134,919,848 | 534,217 Extra Condition, 420,761 Wide List, 687,554 Condition Set, 102,055 Condition Record, 111,598 U16 List, 2,179 Name Data Fields, 327,266 Frame Event, 330 Lua Event Fields, 1,058 Weapon Fields, 3,242 Switch Fields, 268 Switch Chain Fields, 2,652 Mesh Fields, 1,163 Weapon Mesh Fields, 494 Battle FX Fields, 135,277 Effect Attachment, 128,546 Effect Data, 128,341 Effect Fields, 27,358 Sound Fields, 7,311 Camera Fields, 32,130 Data Fields, 66 Sound Kill Fields, 902 Order Fields, 108 Model Animation Fields, 12,949 Two Value Fields, 2,884 Value Fields, 45 Camera Motion Fields, 75,547 Attack Skill Fields, 561 Attack Fields, 205 Effect Ground Fields, 680 Jump Fields, 68 Byte Fields, 19,158 Attack Arrow Skill Fields, 65 Two Byte Fields, 1,106 Sword Trail Fields, 44 Bubble Fields, 17 Casting Fields, 10 Switch Target Fields, 595 Light Fields, 2 Grenade Path Fields, 493 Attack Arrow Fields, 1,010 Decal Fields, 136 Attack Catch Fields, 57 Attack Throw Fields, 30 Glitter Fields, 1,306 Client Attack Fields, 9 Play Animation Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 17 Name Fields, 47,890 Element Item, 188,960 Element Float Item, 102,748 Element Parameters, 102,748 Element, 3,347 Element Group, 436,193 Element Record | 8 to 304, 27 on average |
| 25     | 3169 to 3381   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,067       | 2 Animation, 2 Mesh Part, 42 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Float Item, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 25     | 3169 to 3381   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,906,382   | 2,443 Animation, 56 U32 List, 56 U64 List, 162 Animation Event, 8 List Pair, 15 List Entry, 14 List Weight, 4 List Group, 256 Mesh Part, 1,533 Effect Attachment, 1,548 Effect Data, 1,548 Effect, 236 Unknown Row, 42 Slot Entry, 25,040 Branch Row, 2,101 Branch, 60,540 Action Row B, 22,992 Action Data, 22,992 Element Link, 22,992 Action, 138 Package, 572 Key Pair, 5,019 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 25     | 3258           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 7,813,238   | 2,433 Animation, 57 U32 List, 57 U64 List, 122 Animation Event, 10 List Pair, 17 List Entry, 15 List Weight, 5 List Group, 264 Mesh Part, 1,520 Effect Attachment, 1,535 Effect Data, 1,535 Effect, 235 Unknown Row, 42 Slot Entry, 54,288 Action Row B, 21,974 Action Data, 21,974 Element Link, 21,974 Action, 137 Package, 818 Key Pair, 1,972 Branch, 24,754 Branch Row, 10,309 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 22                      |
| 25     | 3169 to 3381   | `pc_actionchartpackagepcraw.paac`                                 | 132,163,403 | 523,113 Extra Condition, 411,896 Wide List, 674,550 Condition Set, 101,363 Condition Record, 110,831 U16 List, 2,157 Name Data Fields, 321,411 Frame Event, 330 Lua Event Fields, 1,046 Weapon Fields, 3,135 Switch Fields, 267 Switch Chain Fields, 2,681 Mesh Fields, 1,091 Weapon Mesh Fields, 444 Battle FX Fields, 133,911 Effect Attachment, 127,211 Effect Data, 127,006 Effect Fields, 58,778 Data Fields, 7,205 Camera Fields, 66 Sound Kill Fields, 872 Order Fields, 110 Model Animation Fields, 12,730 Two Value Fields, 2,824 Value Fields, 45 Camera Motion Fields, 74,216 Attack Skill Fields, 990 Attack Fields, 205 Effect Ground Fields, 672 Jump Fields, 68 Byte Fields, 16,993 Attack Arrow Skill Fields, 69 Two Byte Fields, 1,095 Sword Trail Fields, 44 Bubble Fields, 15 Casting Fields, 10 Switch Target Fields, 590 Light Fields, 2 Grenade Path Fields, 508 Attack Arrow Fields, 987 Decal Fields, 92 Attack Catch Fields, 52 Attack Throw Fields, 30 Glitter Fields, 1,294 Client Attack Fields, 9 Play Animation Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 17 Name Fields, 47,449 Element Item, 187,324 Element Float Item, 102,092 Element, 3,341 Element Group, 429,619 Element Record                                                     | 8 to 304, 27 on average |
| 24     | 2834 to 2923   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,058       | 2 Animation, 2 Mesh Part, 42 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Float Item, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 1                       |
| 24     | 2834 to 2923   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,585,334   | 2,370 Animation, 56 U32 List, 56 U64 List, 140 Animation Event, 8 List Pair, 15 List Entry, 14 List Weight, 4 List Group, 254 Mesh Part, 1,430 Effect Attachment, 1,445 Effect Data, 1,445 Effect, 232 Unknown Row, 42 Slot Entry, 24,259 Branch Row, 2,080 Branch, 58,576 Action Row B, 22,380 Action Data, 22,380 Element Link, 22,380 Action, 136 Package, 563 Key Pair, 4,597 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 24     | 2919           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 7,507,495   | 2,421 Animation, 57 U32 List, 57 U64 List, 109 Animation Event, 10 List Pair, 17 List Entry, 15 List Weight, 5 List Group, 262 Mesh Part, 1,429 Effect Attachment, 1,444 Effect Data, 1,444 Effect, 232 Unknown Row, 42 Slot Entry, 52,535 Action Row B, 21,351 Action Data, 21,351 Element Link, 21,351 Action, 136 Package, 813 Key Pair, 1,956 Branch, 24,078 Branch Row, 10,159 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 22                      |
| 24     | 2834 to 2923   | `pc_actionchartpackagepcraw.paac`                                 | 124,886,403 | 459,513 Extra Condition, 362,002 Wide List, 609,605 Condition Set, 96,858 Condition Record, 104,219 U16 List, 1,966 Name Data Fields, 309,843 Frame Event, 326 Lua Event Fields, 998 Weapon Fields, 4,748 Switch Fields, 431 Switch Chain Fields, 2,548 Mesh Fields, 1,024 Weapon Mesh Fields, 401 Battle FX Fields, 127,632 Effect Attachment, 121,425 Effect Data, 121,220 Effect Fields, 56,435 Data Fields, 6,877 Camera Fields, 64 Sound Kill Fields, 836 Order Fields, 12,292 Two Value Fields, 2,746 Value Fields, 45 Camera Motion Fields, 71,419 Attack Skill Fields, 1,026 Attack Fields, 205 Effect Ground Fields, 508 Jump Fields, 66 Byte Fields, 16,338 Attack Arrow Skill Fields, 61 Two Byte Fields, 1,085 Sword Trail Fields, 72 Model Animation Fields, 44 Bubble Fields, 17 Switch Target Fields, 581 Light Fields, 2 Grenade Path Fields, 509 Attack Arrow Fields, 968 Decal Fields, 87 Attack Catch Fields, 50 Attack Throw Fields, 30 Glitter Fields, 1,238 Client Attack Fields, 9 Play Animation Fields, 2,371 Cannon Predict Fields, 20 Wave Fields, 17 Name Fields, 44,641 Element Item, 175,150 Element Float Item, 97,419 Element Parameters, 97,419 Element, 3,311 Element Group, 379,320 Element Record                                                | 8 to 304, 27 on average |
| 23     | 1991 to 2358   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,780       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 23     | 1991 to 2358   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,616,119   | 2,274 Animation, 55 U32 List, 55 U64 List, 106 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 232 Mesh Part, 1,251 Effect Attachment, 1,266 Effect Data, 1,266 Effect, 219 Unknown Row, 32 Slot Entry, 722 Key Pair, 23,434 Branch Row, 2,181 Branch, 60,120 Action Row B, 23,146 Action Data, 23,146 Element Link, 23,146 Action, 164 Package, 5,099 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 22                      |
| 23     | 2335           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 7,331,550   | 2,316 Animation, 56 U32 List, 56 U64 List, 79 Animation Event, 6 List Pair, 5 List Entry, 3 List Weight, 3 List Group, 237 Mesh Part, 1,224 Effect Attachment, 1,239 Effect Data, 1,239 Effect, 219 Unknown Row, 32 Slot Entry, 1,077 Key Pair, 23,594 Branch Row, 2,035 Branch, 51,916 Action Row B, 21,849 Action Data, 21,849 Element Link, 21,849 Action, 163 Package, 10,096 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 22                      |
| 23     | 1991 to 2358   | `pc_actionchartpackagepcraw.paac`                                 | 131,333,188 | 466,081 Extra Condition, 366,879 Wide List, 593,796 Condition Set, 94,817 Condition Record, 105,744 U16 List, 773 Order Fields, 339,161 Frame Event, 418 Jump Fields, 121,191 Effect Attachment, 115,883 Effect Data, 115,680 Effect Fields, 55,237 Data Fields, 4,301 Switch Fields, 904 Weapon Fields, 845 Weapon Mesh Fields, 2,238 Mesh Fields, 11,778 Two Value Fields, 1,904 Name Data Fields, 5,552 Camera Fields, 108,755 Attack Skill Fields, 436 Switch Chain Fields, 2,459 Value Fields, 19,196 Attack Arrow Skill Fields, 203 Effect Ground Fields, 54 Two Byte Fields, 320 Lua Event Fields, 75 Sound Kill Fields, 86 Battle FX Fields, 44 Bubble Fields, 1,131 Attack Fields, 16 Switch Target Fields, 530 Light Fields, 2 Grenade Path Fields, 53 Camera Motion Fields, 1,156 Sword Trail Fields, 69 Byte Fields, 975 Decal Fields, 63 Model Animation Fields, 85 Attack Catch Fields, 46 Attack Throw Fields, 26 Glitter Fields, 1,123 Client Attack Fields, 9 Play Animation Fields, 1,891 Cannon Predict Fields, 20 Wave Fields, 20 Name Fields, 520 Attack Arrow Fields, 94,069 Element Parameters, 94,069 Element, 3,305 Element Group, 342,876 Element Record                                                                                                   | 8 to 250, 28 on average |
| 22     | 1985           | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,780       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 22     | 1985           | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,891,024   | 1,946 Animation, 54 U32 List, 54 U64 List, 95 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 122 Mesh Part, 918 Effect Attachment, 933 Effect Data, 933 Effect, 206 Unknown Row, 32 Slot Entry, 678 Key Pair, 20,928 Branch Row, 2,058 Branch, 56,278 Action Row B, 21,901 Action Data, 21,901 Element Link, 21,901 Action, 155 Package, 4,987 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 22     | 1985           | `pc_actionchartpackagepcraw.paac`                                 | 126,915,395 | 464,670 Extra Condition, 369,730 Wide List, 590,059 Condition Set, 90,687 Condition Record, 100,637 U16 List, 560 Order Fields, 317,655 Frame Event, 393 Jump Fields, 103,125 Effect Attachment, 99,917 Effect Data, 99,715 Effect Fields, 54,111 Data Fields, 3,292 Switch Fields, 871 Weapon Fields, 795 Weapon Mesh Fields, 1,694 Mesh Fields, 10,960 Two Value Fields, 1,819 Name Data Fields, 4,846 Camera Fields, 107,284 Attack Skill Fields, 506 Switch Chain Fields, 2,176 Value Fields, 19,916 Attack Arrow Skill Fields, 202 Effect Ground Fields, 56 Two Byte Fields, 311 Lua Event Fields, 81 Sound Kill Fields, 85 Battle FX Fields, 43 Bubble Fields, 1,222 Attack Fields, 18 Switch Target Fields, 507 Light Fields, 2 Grenade Path Fields, 51 Camera Motion Fields, 1,175 Sword Trail Fields, 974 Decal Fields, 54 Model Animation Fields, 93 Attack Catch Fields, 46 Attack Throw Fields, 27 Glitter Fields, 1,026 Client Attack Fields, 70 Byte Fields, 9 Play Animation Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 21 Name Fields, 664 Attack Arrow Fields, 94,298 Element Parameters, 94,298 Element, 2,031 Element Group, 332,853 Element Record                                                                                                     | 8 to 268, 28 on average |
| 21     | 1937 to 1980   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,780       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 21     | 1937 to 1980   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,891,000   | 1,946 Animation, 54 U32 List, 54 U64 List, 95 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 122 Mesh Part, 918 Effect Attachment, 933 Effect Data, 933 Effect, 206 Unknown Row, 32 Slot Entry, 678 Key Pair, 20,928 Branch Row, 2,058 Branch, 56,278 Action Row B, 21,901 Action Data, 21,901 Element Link, 21,901 Action, 155 Package, 4,987 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 21     | 1937 to 1980   | `pc_actionchartpackagepcraw.paac`                                 | 126,901,730 | 464,603 Extra Condition, 369,683 Wide List, 589,998 Condition Set, 90,672 Condition Record, 100,627 U16 List, 560 Order Fields, 317,582 Frame Event, 392 Jump Fields, 103,113 Effect Attachment, 99,905 Effect Data, 99,703 Effect Fields, 54,186 Data Fields, 3,265 Switch Fields, 871 Weapon Fields, 795 Weapon Mesh Fields, 1,692 Mesh Fields, 10,960 Two Value Fields, 1,819 Name Data Fields, 4,842 Camera Fields, 107,274 Attack Skill Fields, 497 Switch Chain Fields, 2,174 Value Fields, 19,916 Attack Arrow Skill Fields, 202 Effect Ground Fields, 56 Two Byte Fields, 311 Lua Event Fields, 85 Battle FX Fields, 43 Bubble Fields, 1,222 Attack Fields, 18 Switch Target Fields, 507 Light Fields, 2 Grenade Path Fields, 51 Camera Motion Fields, 1,175 Sword Trail Fields, 974 Decal Fields, 54 Model Animation Fields, 93 Attack Catch Fields, 46 Attack Throw Fields, 27 Glitter Fields, 1,026 Client Attack Fields, 70 Byte Fields, 9 Play Animation Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 21 Name Fields, 664 Attack Arrow Fields, 94,291 Element Parameters, 94,291 Element, 2,031 Element Group, 332,826 Element Record                                                                                                                           | 8 to 268, 28 on average |
| 20     | 1933           | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,780       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 20     | 1933           | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,693,806   | 1,933 Animation, 54 U32 List, 54 U64 List, 92 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 122 Mesh Part, 905 Effect Attachment, 920 Effect Data, 920 Effect, 205 Unknown Row, 32 Slot Entry, 596 Key Pair, 19,541 Branch Row, 1,944 Branch, 55,020 Action Row B, 21,011 Action Data, 21,011 Element Link, 21,011 Action, 132 Package, 4,987 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 20     | 1933           | `pc_actionchartpackagepcraw.paac`                                 | 124,550,530 | 456,493 Extra Condition, 363,074 Wide List, 578,772 Condition Set, 88,863 Condition Record, 98,853 U16 List, 554 Name Fields, 312,410 Frame Event, 378 Jump Fields, 100,883 Effect Attachment, 97,849 Effect Data, 97,647 Effect Fields, 53,435 Data Fields, 3,261 Switch Fields, 867 Weapon Fields, 788 Weapon Mesh Fields, 1,576 Mesh Fields, 10,640 Two Value Fields, 1,787 Name Data Fields, 4,720 Camera Fields, 105,689 Attack Skill Fields, 507 Switch Chain Fields, 2,133 Value Fields, 19,890 Attack Arrow Skill Fields, 202 Effect Ground Fields, 55 Two Byte Fields, 297 Lua Event Fields, 85 Battle FX Fields, 43 Bubble Fields, 1,216 Attack Fields, 17 Switch Target Fields, 502 Light Fields, 2 Grenade Path Fields, 51 Camera Motion Fields, 1,161 Sword Trail Fields, 973 Decal Fields, 48 Model Animation Fields, 92 Attack Catch Fields, 45 Attack Throw Fields, 27 Glitter Fields, 1,008 Client Attack Fields, 70 Byte Fields, 9 Play Animation Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 661 Attack Arrow Fields, 91,679 Element Parameters, 91,679 Element, 1,981 Element Group, 324,664 Element Record                                                                                                                                             | 8 to 250, 28 on average |
| 19     | 1818 to 1927   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,820       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 19     | 1818 to 1927   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,640,619   | 1,926 Animation, 54 U32 List, 54 U64 List, 92 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 122 Mesh Part, 905 Effect Attachment, 920 Effect Data, 920 Effect, 205 Unknown Row, 32 Slot Entry, 561 Key Pair, 19,226 Branch Row, 1,920 Branch, 54,523 Action Row B, 20,831 Action Data, 20,831 Element Link, 20,831 Action, 128 Package, 4,987 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 19     | 1818 to 1927   | `pc_actionchartpackagepcraw.paac`                                 | 124,554,281 | 456,028 Extra Condition, 362,695 Wide List, 577,888 Condition Set, 88,715 Condition Record, 98,708 U16 List, 553 Name Fields, 311,536 Frame Event, 372 Jump Fields, 100,584 Effect Attachment, 97,571 Effect Data, 97,369 Effect Fields, 53,403 Data Fields, 3,232 Switch Fields, 867 Weapon Fields, 788 Weapon Mesh Fields, 1,565 Mesh Fields, 10,607 Two Value Fields, 1,781 Name Data Fields, 4,695 Camera Fields, 105,248 Attack Skill Fields, 499 Switch Chain Fields, 2,129 Value Fields, 19,890 Attack Arrow Skill Fields, 202 Effect Ground Fields, 55 Two Byte Fields, 297 Lua Event Fields, 85 Battle FX Fields, 43 Bubble Fields, 1,216 Attack Fields, 18 Switch Target Fields, 502 Light Fields, 2 Grenade Path Fields, 51 Camera Motion Fields, 1,161 Sword Trail Fields, 972 Decal Fields, 48 Model Animation Fields, 92 Attack Catch Fields, 45 Attack Throw Fields, 27 Glitter Fields, 1,008 Client Attack Fields, 70 Byte Fields, 9 Play Animation Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 661 Attack Arrow Fields, 91,306 Element Parameters, 91,306 Element, 1,873 Element Group, 324,360 Element Record                                                                                                                                             | 8 to 250, 28 on average |
| 18     | 1754 to 1804   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,810       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 18     | 1754 to 1804   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,534,447   | 1,882 Animation, 54 U32 List, 54 U64 List, 91 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 120 Mesh Part, 885 Effect Attachment, 900 Effect Data, 900 Effect, 195 Unknown Row, 32 Slot Entry, 558 Key Pair, 19,155 Branch Row, 1,913 Branch, 53,320 Action Row B, 20,199 Action Data, 20,199 Element Link, 20,199 Action, 128 Package, 5,172 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 18     | 1784           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 6,239,372   | 1,919 Animation, 55 U32 List, 55 U64 List, 64 Animation Event, 6 List Pair, 5 List Entry, 3 List Weight, 3 List Group, 129 Mesh Part, 870 Effect Attachment, 885 Effect Data, 885 Effect, 195 Unknown Row, 32 Slot Entry, 776 Key Pair, 18,794 Branch Row, 1,742 Branch, 45,362 Action Row B, 18,925 Action Data, 18,925 Element Link, 18,925 Action, 127 Package, 10,935 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 22                      |
| 18     | 1754 to 1804   | `pc_actionchartpackagepcraw.paac`                                 | 127,578,397 | 97,871 U16 List, 559,668 Condition Set, 87,907 Condition Record, 444,436 Extra Condition, 351,095 Wide List, 3,165 Switch Fields, 301,933 Frame Event, 502 Switch Chain Fields, 1,468 Mesh Fields, 1,732 Name Data Fields, 52,795 Data Fields, 771 Weapon Mesh Fields, 96,956 Effect Attachment, 94,066 Effect Data, 93,867 Effect Fields, 292 Lua Event Fields, 85 Battle FX Fields, 10,416 Two Value Fields, 776 Weapon Fields, 4,506 Camera Fields, 199 Effect Ground Fields, 2,048 Value Fields, 100,651 Attack Skill Fields, 535 Name Fields, 356 Jump Fields, 43 Bubble Fields, 1,063 Attack Fields, 55 Two Byte Fields, 20,058 Attack Arrow Skill Fields, 17 Switch Target Fields, 486 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,146 Sword Trail Fields, 69 Byte Fields, 962 Decal Fields, 27 Glitter Fields, 48 Model Animation Fields, 974 Client Attack Fields, 9 Play Animation Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 686 Attack Arrow Fields, 88 Attack Catch Fields, 42 Attack Throw Fields, 80,778 Element Parameters, 80,778 Element, 313,266 Element Record, 597 Element Group                                                                                                                                                  | 8 to 256, 28 on average |
| 17     | 1674 to 1749   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,810       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 17     | 1674 to 1749   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,344,740   | 1,821 Animation, 50 U32 List, 50 U64 List, 89 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 117 Mesh Part, 861 Effect Attachment, 876 Effect Data, 876 Effect, 194 Unknown Row, 32 Slot Entry, 552 Key Pair, 18,923 Branch Row, 1,847 Branch, 49,863 Action Row B, 19,817 Action Data, 19,817 Element Link, 19,817 Action, 127 Package, 4,652 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 17     | 1674 to 1749   | `pc_actionchartpackagepcraw.paac`                                 | 122,083,103 | 97,353 U16 List, 542,287 Condition Set, 87,089 Condition Record, 438,442 Extra Condition, 342,570 Wide List, 3,100 Switch Fields, 291,716 Frame Event, 492 Switch Chain Fields, 1,427 Mesh Fields, 1,695 Name Data Fields, 52,142 Data Fields, 749 Weapon Mesh Fields, 92,792 Effect Attachment, 89,908 Effect Data, 89,709 Effect Fields, 285 Lua Event Fields, 85 Battle FX Fields, 10,285 Two Value Fields, 758 Weapon Fields, 4,385 Camera Fields, 199 Effect Ground Fields, 1,963 Value Fields, 96,136 Attack Skill Fields, 518 Name Fields, 336 Jump Fields, 43 Bubble Fields, 1,073 Attack Fields, 54 Two Byte Fields, 19,909 Attack Arrow Skill Fields, 18 Switch Target Fields, 484 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,131 Sword Trail Fields, 68 Byte Fields, 850 Decal Fields, 27 Glitter Fields, 48 Model Animation Fields, 975 Client Attack Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 666 Attack Arrow Fields, 73 Attack Catch Fields, 41 Attack Throw Fields, 74,845 Element Parameters, 74,845 Element, 302,242 Element Record, 583 Element Group                                                                                                                                                                            | 8 to 256, 28 on average |
| 16     | 1565 to 1668   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,770       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                       |
| 16     | 1565 to 1668   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,218,749   | 1,814 Animation, 50 U32 List, 50 U64 List, 87 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 116 Mesh Part, 793 Effect Attachment, 808 Effect Data, 808 Effect, 184 Unknown Row, 32 Slot Entry, 511 Key Pair, 18,015 Branch Row, 1,771 Branch, 49,220 Action Row B, 19,440 Action Data, 19,440 Element Link, 19,440 Action, 117 Package, 4,606 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 16     | 1565 to 1668   | `pc_actionchartpackagepcraw.paac`                                 | 119,246,014 | 96,532 U16 List, 531,755 Condition Set, 86,344 Condition Record, 435,396 Extra Condition, 339,671 Wide List, 3,033 Switch Fields, 290,452 Frame Event, 490 Switch Chain Fields, 1,414 Mesh Fields, 1,677 Name Data Fields, 51,814 Data Fields, 747 Weapon Mesh Fields, 92,330 Effect Attachment, 89,444 Effect Data, 89,245 Effect Fields, 283 Lua Event Fields, 85 Battle FX Fields, 10,259 Two Value Fields, 756 Weapon Fields, 4,373 Camera Fields, 199 Effect Ground Fields, 1,960 Value Fields, 96,075 Attack Skill Fields, 529 Name Fields, 324 Jump Fields, 43 Bubble Fields, 1,071 Attack Fields, 49 Two Byte Fields, 19,735 Attack Arrow Skill Fields, 18 Switch Target Fields, 484 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,133 Sword Trail Fields, 68 Byte Fields, 850 Decal Fields, 27 Glitter Fields, 48 Model Animation Fields, 973 Client Attack Fields, 1,727 Cannon Predict Fields, 11 Wave Fields, 667 Attack Arrow Fields, 73 Attack Catch Fields, 41 Attack Throw Fields, 71,439 Element Parameters, 71,439 Element, 292,976 Element Record, 535 Element Group                                                                                                                                                                            | 8 to 256, 28 on average |
| 15     | 1519 to 1559   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,660       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 330, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 15     | 1519 to 1559   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,952,571   | 1,805 Animation, 50 U32 List, 50 U64 List, 83 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 115 Mesh Part, 669 Effect Attachment, 684 Effect Data, 684 Effect, 172 Unknown Row, 32 Slot Entry, 481 Key Pair, 17,026 Branch Row, 1,749 Branch, 47,884 Action Row B, 18,951 Action Data, 18,951 Element Link, 18,951 Action, 114 Package, 4,378 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 15     | 1519 to 1559   | `pc_actionchartpackagepcraw.paac`                                 | 111,945,596 | 91,773 U16 List, 501,379 Condition Set, 82,304 Condition Record, 411,399 Extra Condition, 319,219 Wide List, 2,848 Switch Fields, 274,199 Frame Event, 384 Switch Chain Fields, 1,241 Mesh Fields, 1,585 Name Data Fields, 50,053 Data Fields, 671 Weapon Mesh Fields, 87,537 Effect Attachment, 85,128 Effect Data, 84,934 Effect Fields, 283 Lua Event Fields, 55 Battle FX Fields, 10,002 Two Value Fields, 731 Weapon Fields, 4,005 Camera Fields, 194 Effect Ground Fields, 88,444 Attack Skill Fields, 442 Name Fields, 1,849 Value Fields, 295 Jump Fields, 43 Bubble Fields, 1,052 Attack Fields, 43 Two Byte Fields, 18,989 Attack Arrow Skill Fields, 18 Switch Target Fields, 483 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,133 Sword Trail Fields, 61 Byte Fields, 841 Decal Fields, 27 Glitter Fields, 45 Model Animation Fields, 922 Client Attack Fields, 1,616 Cannon Predict Fields, 11 Wave Fields, 633 Attack Arrow Fields, 64 Attack Catch Fields, 36 Attack Throw Fields, 275,567 Element Record, 70,477 Element Parameters 330, 70,477 Element, 885 Element Group                                                                                                                                                                        | 8 to 256, 28 on average |
| 14     | 1504 to 1509   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,550       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 323, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 14     | 1504 to 1509   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,902,136   | 1,805 Animation, 50 U32 List, 50 U64 List, 65 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 115 Mesh Part, 652 Effect Attachment, 667 Effect Data, 667 Effect, 171 Unknown Row, 32 Slot Entry, 478 Key Pair, 17,483 Branch Row, 1,760 Branch, 47,517 Action Row B, 18,860 Action Data, 18,860 Element Link, 18,860 Action, 113 Package, 4,366 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 14     | 1504 to 1509   | `pc_actionchartpackagepcraw.paac`                                 | 107,572,462 | 89,980 U16 List, 493,833 Condition Set, 80,726 Condition Record, 405,715 Extra Condition, 314,980 Wide List, 2,811 Switch Fields, 267,327 Frame Event, 385 Switch Chain Fields, 1,101 Mesh Fields, 1,511 Name Data Fields, 48,887 Data Fields, 646 Weapon Mesh Fields, 84,990 Effect Attachment, 82,616 Effect Data, 82,422 Effect Fields, 283 Lua Event Fields, 60 Battle FX Fields, 9,839 Two Value Fields, 693 Weapon Fields, 3,911 Camera Fields, 194 Effect Ground Fields, 86,735 Attack Skill Fields, 422 Name Fields, 1,801 Value Fields, 295 Jump Fields, 43 Bubble Fields, 1,001 Attack Fields, 43 Two Byte Fields, 18,219 Attack Arrow Skill Fields, 18 Switch Target Fields, 485 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,135 Sword Trail Fields, 60 Byte Fields, 838 Decal Fields, 27 Glitter Fields, 45 Model Animation Fields, 896 Client Attack Fields, 1,616 Cannon Predict Fields, 11 Wave Fields, 633 Attack Arrow Fields, 63 Attack Catch Fields, 35 Attack Throw Fields, 271,190 Element Record, 69,523 Element Parameters 323, 69,523 Element, 883 Element Group                                                                                                                                                                         | 8 to 256, 28 on average |
| 13     | 1474 to 1500   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,550       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 323, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 13     | 1474 to 1500   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,098,829   | 1,805 Animation, 50 U32 List, 50 U64 List, 65 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 115 Mesh Part, 651 Effect Attachment, 666 Effect Data, 666 Effect, 171 Unknown Row, 32 Slot Entry, 487 Key Pair, 17,649 Branch Row, 1,779 Branch, 48,421 Action Row B, 19,344 Action Data, 19,344 Element Link, 19,344 Action, 114 Package, 5,117 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 13     | 1474 to 1500   | `pc_actionchartpackagepcraw.paac`                                 | 109,346,100 | 90,015 U16 List, 505,689 Condition Set, 80,665 Condition Record, 410,313 Extra Condition, 319,170 Wide List, 2,806 Switch Fields, 268,008 Frame Event, 382 Switch Chain Fields, 1,017 Mesh Fields, 1,516 Name Data Fields, 48,994 Data Fields, 643 Weapon Mesh Fields, 85,661 Effect Attachment, 83,250 Effect Data, 83,056 Effect Fields, 283 Lua Event Fields, 60 Battle FX Fields, 9,833 Two Value Fields, 693 Weapon Fields, 3,932 Camera Fields, 194 Effect Ground Fields, 86,799 Attack Skill Fields, 463 Name Fields, 1,806 Value Fields, 295 Jump Fields, 1,017 Attack Fields, 43 Two Byte Fields, 18,118 Attack Arrow Skill Fields, 18 Switch Target Fields, 509 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,144 Sword Trail Fields, 60 Byte Fields, 840 Decal Fields, 27 Glitter Fields, 45 Model Animation Fields, 896 Client Attack Fields, 1,616 Cannon Predict Fields, 11 Wave Fields, 633 Attack Arrow Fields, 63 Attack Catch Fields, 35 Attack Throw Fields, 284,958 Element Record, 72,753 Element Parameters 323, 72,753 Element, 904 Element Group                                                                                                                                                                                           | 8 to 256, 28 on average |
| 12     | 1439 to 1466   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,550       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 323, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 12     | 1439 to 1466   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,876,493   | 1,805 Animation, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 115 Mesh Part, 639 Effect Attachment, 654 Effect Data, 654 Effect, 165 Unknown Row, 32 Slot Entry, 473 Key Pair, 17,321 Branch Row, 1,754 Branch, 47,437 Action Row B, 18,798 Action Data, 18,798 Element Link, 18,798 Action, 112 Package, 4,330 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 12     | 1439 to 1466   | `pc_actionchartpackagepcraw.paac`                                 | 105,147,841 | 85,764 U16 List, 479,499 Condition Set, 77,089 Condition Record, 390,150 Extra Condition, 304,686 Wide List, 2,795 Switch Fields, 260,921 Frame Event, 384 Switch Chain Fields, 959 Mesh Fields, 1,515 Name Data Fields, 47,788 Data Fields, 630 Weapon Mesh Fields, 81,224 Effect Attachment, 79,076 Effect Data, 78,882 Effect Fields, 283 Lua Event Fields, 59 Battle FX Fields, 9,768 Two Value Fields, 686 Weapon Fields, 3,909 Camera Fields, 194 Effect Ground Fields, 85,566 Attack Skill Fields, 338 Name Fields, 1,797 Value Fields, 291 Jump Fields, 915 Attack Fields, 41 Two Byte Fields, 18,091 Attack Arrow Skill Fields, 18 Switch Target Fields, 517 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,134 Sword Trail Fields, 60 Byte Fields, 832 Decal Fields, 27 Glitter Fields, 45 Model Animation Fields, 893 Client Attack Fields, 1,616 Cannon Predict Fields, 11 Wave Fields, 633 Attack Arrow Fields, 49 Attack Catch Fields, 35 Attack Throw Fields, 266,143 Element Record, 68,338 Element Parameters 323, 68,338 Element, 855 Element Group                                                                                                                                                                                               | 8 to 256, 28 on average |
| 11     | 1433           | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,350       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 303, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 11     | 1433           | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,738,129   | 1,797 Animation, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 115 Mesh Part, 635 Effect Attachment, 650 Effect Data, 650 Effect, 165 Unknown Row, 32 Slot Entry, 466 Key Pair, 16,017 Branch Row, 1,696 Branch, 46,761 Action Row B, 18,440 Action Data, 18,440 Element Link, 18,440 Action, 108 Package, 4,243 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 11     | 1433           | `pc_actionchartpackagepcraw.paac`                                 | 99,418,073  | 82,874 U16 List, 462,139 Condition Set, 74,409 Condition Record, 372,304 Extra Condition, 291,727 Wide List, 2,784 Switch Fields, 248,671 Frame Event, 389 Switch Chain Fields, 858 Mesh Fields, 1,481 Name Data Fields, 46,114 Data Fields, 612 Weapon Mesh Fields, 74,977 Effect Attachment, 73,084 Effect Data, 72,890 Effect Fields, 277 Lua Event Fields, 54 Battle FX Fields, 9,584 Two Value Fields, 672 Weapon Fields, 3,796 Camera Fields, 194 Effect Ground Fields, 82,030 Attack Skill Fields, 277 Name Fields, 1,758 Value Fields, 288 Jump Fields, 891 Attack Fields, 41 Two Byte Fields, 17,953 Attack Arrow Skill Fields, 18 Switch Target Fields, 472 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,116 Sword Trail Fields, 59 Byte Fields, 803 Decal Fields, 27 Glitter Fields, 45 Model Animation Fields, 895 Client Attack Fields, 1,394 Cannon Predict Fields, 11 Wave Fields, 637 Attack Arrow Fields, 14 Value Byte Fields, 39 Attack Catch Fields, 38 Attack Throw Fields, 257,721 Element Record, 66,893 Element Parameters 303, 66,893 Element, 846 Element Group                                                                                                                                                                         | 8 to 256, 28 on average |
| 10     | 1421 to 1430   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,350       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 303, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 10     | 1421 to 1430   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,730,013   | 1,797 Animation, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 115 Mesh Part, 635 Effect Attachment, 650 Effect Data, 650 Effect, 165 Unknown Row, 32 Slot Entry, 461 Key Pair, 15,948 Branch Row, 1,691 Branch, 46,714 Action Row B, 18,402 Action Data, 18,402 Element Link, 18,402 Action, 107 Package, 4,243 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 10     | 1421 to 1430   | `pc_actionchartpackagepcraw.paac`                                 | 99,182,171  | 82,835 U16 List, 461,904 Condition Set, 74,376 Condition Record, 372,290 Extra Condition, 291,590 Wide List, 2,844 Switch Fields, 247,864 Frame Event, 379 Switch Chain Fields, 858 Mesh Fields, 1,479 Name Data Fields, 45,997 Data Fields, 608 Weapon Mesh Fields, 74,591 Effect Attachment, 72,728 Effect Data, 72,534 Effect Fields, 277 Lua Event Fields, 54 Battle FX Fields, 9,563 Two Value Fields, 672 Weapon Fields, 3,792 Camera Fields, 194 Effect Ground Fields, 81,780 Attack Skill Fields, 273 Name Fields, 1,772 Value Fields, 288 Jump Fields, 890 Attack Fields, 41 Two Byte Fields, 17,867 Attack Arrow Skill Fields, 17 Switch Target Fields, 470 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,113 Sword Trail Fields, 59 Byte Fields, 798 Decal Fields, 27 Glitter Fields, 45 Model Animation Fields, 895 Client Attack Fields, 1,394 Cannon Predict Fields, 11 Wave Fields, 636 Attack Arrow Fields, 39 Attack Catch Fields, 38 Attack Throw Fields, 257,640 Element Record, 66,839 Element Parameters 303, 66,839 Element, 845 Element Group                                                                                                                                                                                               | 8 to 256, 28 on average |
| 9      | 1386 to 1417   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,190       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 287, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 9      | 1386 to 1417   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,691,179   | 1,797 Animation, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 115 Mesh Part, 634 Effect Attachment, 649 Effect Data, 649 Effect, 165 Unknown Row, 32 Slot Entry, 460 Key Pair, 15,948 Branch Row, 1,691 Branch, 46,395 Action Row B, 18,242 Action Data, 18,242 Element Link, 18,242 Action, 107 Package, 4,203 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 9      | 1386 to 1417   | `pc_actionchartpackagepcraw.paac`                                 | 96,362,693  | 81,359 U16 List, 451,915 Condition Set, 72,836 Condition Record, 366,086 Extra Condition, 286,169 Wide List, 2,770 Switch Fields, 243,791 Frame Event, 390 Switch Chain Fields, 858 Mesh Fields, 1,477 Name Data Fields, 45,594 Data Fields, 607 Weapon Mesh Fields, 73,578 Effect Attachment, 71,840 Effect Data, 71,646 Effect Fields, 277 Lua Event Fields, 54 Battle FX Fields, 9,173 Two Value Fields, 672 Weapon Fields, 3,762 Camera Fields, 194 Effect Ground Fields, 79,794 Attack Skill Fields, 271 Name Fields, 1,747 Value Fields, 277 Jump Fields, 851 Attack Fields, 41 Two Byte Fields, 17,757 Attack Arrow Skill Fields, 18 Switch Target Fields, 465 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,102 Sword Trail Fields, 59 Byte Fields, 776 Decal Fields, 27 Glitter Fields, 45 Model Animation Fields, 864 Client Attack Fields, 1,394 Cannon Predict Fields, 11 Wave Fields, 582 Attack Arrow Fields, 39 Attack Catch Fields, 38 Attack Throw Fields, 250,956 Element Record, 65,713 Element Parameters 287, 65,713 Element, 845 Element Group                                                                                                                                                                                               | 8 to 256, 28 on average |
| 8      | 1286 to 1381   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,150       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 283, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 8      | 1286 to 1381   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,633,486   | 1,795 Animation, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 114 Mesh Part, 618 Effect Attachment, 633 Effect Data, 633 Effect, 160 Unknown Row, 32 Slot Entry, 451 Key Pair, 15,800 Branch Row, 1,679 Branch, 46,031 Action Row B, 18,116 Action Data, 18,116 Element Link, 18,116 Action, 105 Package, 4,203 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 8      | 1286 to 1381   | `pc_actionchartpackagepcraw.paac`                                 | 94,685,818  | 79,777 U16 List, 443,712 Condition Set, 71,178 Condition Record, 359,990 Extra Condition, 281,590 Wide List, 2,710 Switch Fields, 240,036 Frame Event, 392 Switch Chain Fields, 829 Mesh Fields, 1,458 Name Data Fields, 596 Weapon Mesh Fields, 72,701 Effect Attachment, 70,974 Effect Data, 70,780 Effect Fields, 277 Lua Event Fields, 54 Battle FX Fields, 45,116 Data Fields, 8,927 Two Value Fields, 663 Weapon Fields, 3,688 Camera Fields, 194 Effect Ground Fields, 78,011 Attack Skill Fields, 265 Name Fields, 1,706 Value Fields, 267 Jump Fields, 811 Attack Fields, 41 Two Byte Fields, 17,710 Attack Arrow Skill Fields, 18 Switch Target Fields, 465 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,094 Sword Trail Fields, 59 Byte Fields, 776 Decal Fields, 27 Glitter Fields, 45 Model Animation Fields, 844 Client Attack Fields, 1,394 Cannon Predict Fields, 11 Wave Fields, 582 Attack Arrow Fields, 33 Attack Catch Fields, 34 Attack Throw Fields, 245,891 Element Record, 65,015 Element Parameters 283, 65,015 Element, 840 Element Group                                                                                                                                                                                               | 8 to 256, 28 on average |
| 7      | 1335 to 1341   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,110       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 279, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 7      | 1335 to 1341   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,507,847   | 1,735 Animation, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 102 Mesh Part, 606 Effect Attachment, 621 Effect Data, 621 Effect, 157 Unknown Row, 32 Slot Entry, 439 Key Pair, 15,758 Branch Row, 1,662 Branch, 45,145 Action Row B, 17,709 Action Data, 17,709 Element Link, 17,709 Action, 101 Package, 4,203 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 7      | 1335 to 1341   | `pc_actionchartpackagepcraw.paac`                                 | 90,568,546  | 76,948 U16 List, 426,715 Condition Set, 68,450 Condition Record, 349,773 Extra Condition, 272,828 Wide List, 2,624 Switch Fields, 231,824 Frame Event, 384 Switch Chain Fields, 801 Mesh Fields, 1,436 Name Data Fields, 577 Weapon Mesh Fields, 70,876 Effect Attachment, 69,196 Effect Data, 69,002 Effect Fields, 277 Lua Event Fields, 54 Battle FX Fields, 43,843 Data Fields, 8,666 Two Value Fields, 640 Weapon Fields, 3,521 Camera Fields, 194 Effect Ground Fields, 74,023 Attack Skill Fields, 255 Name Fields, 1,653 Value Fields, 249 Jump Fields, 713 Attack Fields, 39 Two Byte Fields, 17,486 Attack Arrow Skill Fields, 17 Switch Target Fields, 464 Light Fields, 2 Grenade Path Fields, 26 Camera Motion Fields, 1,046 Sword Trail Fields, 58 Byte Fields, 776 Decal Fields, 27 Glitter Fields, 44 Model Animation Fields, 773 Client Attack Fields, 1,374 Cannon Predict Fields, 11 Wave Fields, 582 Attack Arrow Fields, 32 Attack Catch Fields, 33 Attack Throw Fields, 236,086 Element Record, 61,417 Element Parameters 279, 61,417 Element, 785 Element Group                                                                                                                                                                                               | 8 to 256, 28 on average |
| 6      | 1187 to 1280   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,110       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 279, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 6      | 1187 to 1280   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,122,389   | 1,733 Animation, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 102 Mesh Part, 570 Effect Attachment, 585 Effect Data, 585 Effect, 146 Unknown Row, 32 Slot Entry, 377 Key Pair, 13,682 Branch Row, 1,528 Branch, 41,792 Action Row B, 16,776 Action Data, 16,776 Element Link, 16,776 Action, 87 Package, 4,110 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 22                      |
| 6      | 1187 to 1280   | `pc_actionchartpackagepcraw.paac`                                 | 81,081,616  | 69,231 U16 List, 393,522 Condition Set, 62,925 Condition Record, 318,656 Extra Condition, 250,320 Wide List, 2,488 Switch Fields, 207,556 Frame Event, 370 Switch Chain Fields, 690 Mesh Fields, 1,383 Name Data Fields, 548 Weapon Mesh Fields, 61,471 Effect Attachment, 59,940 Effect Data, 59,747 Effect Fields, 154 Lua Event Fields, 7 Battle FX Fields, 40,968 Data Fields, 8,225 Two Value Fields, 613 Weapon Fields, 3,342 Camera Fields, 193 Effect Ground Fields, 254 Name Fields, 1,563 Value Fields, 218 Jump Fields, 65,084 Attack Skill Fields, 627 Attack Fields, 39 Two Byte Fields, 16,221 Attack Arrow Skill Fields, 18 Switch Target Fields, 455 Light Fields, 2 Grenade Path Fields, 25 Camera Motion Fields, 1,038 Sword Trail Fields, 55 Byte Fields, 688 Decal Fields, 27 Glitter Fields, 44 Model Animation Fields, 579 Client Attack Fields, 1,128 Cannon Predict Fields, 11 Wave Fields, 30 Attack Catch Fields, 30 Attack Throw Fields, 571 Attack Arrow Fields, 219,412 Element Record, 56,644 Element Parameters 279, 56,644 Element, 725 Element Group                                                                                                                                                                                                | 8 to 256, 28 on average |
| 5      | 1118 to 1183   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,070       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 275, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 5      | 1118 to 1183   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,798,460   | 1,727 Animation, 50 U32 List, 50 U64 List, 35 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 102 Mesh Part, 499 Effect Attachment, 514 Effect Data, 514 Effect, 138 Unknown Row, 32 Slot Entry, 350 Key Pair, 12,708 Branch Row, 1,386 Branch, 38,583 Action Row B, 15,574 Action Data, 15,574 Element Link, 15,574 Action, 83 Package, 3,181 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 22                      |
| 5      | 1118 to 1183   | `pc_actionchartpackagepcraw.paac`                                 | 71,066,894  | 64,352 U16 List, 342,641 Condition Set, 58,125 Condition Record, 271,430 Extra Condition, 213,167 Wide List, 7 Battle FX Fields, 182,320 Frame Event, 1,732 Switch Fields, 318 Switch Chain Fields, 667 Mesh Fields, 1,109 Name Data Fields, 501 Weapon Mesh Fields, 54,362 Effect Attachment, 53,096 Effect Data, 52,902 Effect Fields, 139 Lua Event Fields, 35,597 Data Fields, 7,881 Two Value Fields, 568 Weapon Fields, 215 Name Fields, 1,435 Value Fields, 201 Jump Fields, 194 Effect Ground Fields, 59,148 Attack Skill Fields, 636 Attack Fields, 51 Two Byte Fields, 3,011 Camera Fields, 11,711 Attack Arrow Skill Fields, 17 Switch Target Fields, 427 Light Fields, 2 Grenade Path Fields, 23 Camera Motion Fields, 982 Sword Trail Fields, 51 Byte Fields, 590 Decal Fields, 27 Glitter Fields, 44 Model Animation Fields, 364 Client Attack Fields, 1,017 Cannon Predict Fields, 9 Wave Fields, 29 Attack Catch Fields, 30 Attack Throw Fields, 566 Attack Arrow Fields, 199,300 Element Record, 51,903 Element Parameters 275, 51,903 Element, 680 Element Group                                                                                                                                                                                                   | 8 to 210, 28 on average |
| 4      | 1096 to 1114   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,990       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 267, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 4      | 1096 to 1114   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,453,355   | 1,702 Animation, 46 U32 List, 46 U64 List, 35 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 102 Mesh Part, 484 Effect Attachment, 499 Effect Data, 499 Effect, 127 Unknown Row, 32 Slot Entry, 340 Key Pair, 10,764 Branch Row, 1,284 Branch, 35,761 Action Row B, 14,695 Action Data, 14,695 Element Link, 14,695 Action, 77 Package, 2,835 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 22                      |
| 4      | 1096 to 1114   | `pc_actionchartpackagepcraw.paac`                                 | 63,999,806  | 65,916 U16 List, 309,065 Condition Set, 59,482 Condition Record, 257,430 Extra Condition, 194,664 Wide List, 949 Switch Fields, 170,226 Frame Event, 162 Switch Chain Fields, 649 Mesh Fields, 971 Name Data Fields, 487 Weapon Mesh Fields, 52,486 Effect Attachment, 51,244 Effect Data, 51,053 Effect Fields, 136 Lua Event Fields, 33,872 Data Fields, 7,574 Two Value Fields, 562 Weapon Fields, 211 Name Fields, 1,389 Value Fields, 192 Jump Fields, 191 Effect Ground Fields, 53,754 Attack Skill Fields, 569 Attack Fields, 41 Two Byte Fields, 2,949 Camera Fields, 10,305 Attack Arrow Skill Fields, 9 Switch Target Fields, 417 Light Fields, 2 Grenade Path Fields, 23 Camera Motion Fields, 977 Sword Trail Fields, 50 Byte Fields, 592 Decal Fields, 27 Glitter Fields, 44 Model Animation Fields, 308 Client Attack Fields, 944 Cannon Predict Fields, 9 Wave Fields, 26 Attack Catch Fields, 30 Attack Throw Fields, 637 Attack Arrow Fields, 174,395 Element Record, 44,028 Element Parameters 267, 44,028 Element, 611 Element Group                                                                                                                                                                                                                              | 8 to 194, 29 on average |
| 3      | 1081 to 1088   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,990       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 267, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 3      | 1081 to 1088   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,418,072   | 1,702 Animation, 46 U32 List, 46 U64 List, 35 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 102 Mesh Part, 484 Effect Attachment, 499 Effect Data, 499 Effect, 127 Unknown Row, 32 Slot Entry, 332 Key Pair, 9,565 Branch Row, 1,153 Branch, 40,540 Action Row B, 15,898 Action Data, 15,898 Element Link, 15,898 Action, 75 Package, 2,902 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 3      | 1081 to 1088   | `pc_actionchartpackagepcraw.paac`                                 | 64,021,228  | 67,100 U16 List, 306,596 Condition Set, 60,537 Condition Record, 258,379 Extra Condition, 192,971 Wide List, 972 Switch Fields, 174,548 Frame Event, 162 Switch Chain Fields, 662 Mesh Fields, 963 Name Data Fields, 485 Weapon Mesh Fields, 48,062 Effect Attachment, 47,954 Effect Data, 47,763 Effect Fields, 131 Lua Event Fields, 7,509 Two Value Fields, 41,555 Data Fields, 560 Weapon Fields, 3,088 Camera Fields, 191 Effect Ground Fields, 208 Name Fields, 1,383 Value Fields, 192 Jump Fields, 53,929 Attack Skill Fields, 417 Attack Fields, 39 Two Byte Fields, 10,420 Attack Arrow Skill Fields, 9 Switch Target Fields, 400 Light Fields, 2 Grenade Path Fields, 23 Camera Motion Fields, 824 Sword Trail Fields, 50 Byte Fields, 27 Glitter Fields, 44 Model Animation Fields, 944 Cannon Predict Fields, 549 Decal Fields, 9 Wave Fields, 26 Attack Catch Fields, 29 Attack Throw Fields, 373 Client Attack Fields, 499 Attack Arrow Fields, 45,382 Element Parameters 267, 45,382 Element, 171,709 Element Record, 614 Element Group                                                                                                                                                                                                                              | 8 to 194, 29 on average |
| 2      | 979 to 1076    | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,989       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 267, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 2      | 979 to 1076    | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,319,081   | 1,702 Animation, 46 U32 List, 46 U64 List, 35 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 102 Mesh Part, 408 Effect Attachment, 423 Effect Data, 423 Effect, 127 Unknown Row, 32 Slot Entry, 320 Key Pair, 9,133 Branch Row, 1,146 Branch, 39,906 Action Row B, 15,569 Action Data, 15,569 Element Link, 15,569 Action, 73 Package, 3,732 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 2      | 979 to 1076    | `pc_actionchartpackagepcraw.paac`                                 | 63,643,639  | 66,854 U16 List, 304,602 Condition Set, 60,292 Condition Record, 256,191 Extra Condition, 191,305 Wide List, 972 Switch Fields, 173,428 Frame Event, 162 Switch Chain Fields, 662 Mesh Fields, 958 Name Data Fields, 485 Weapon Mesh Fields, 48,064 Effect Attachment, 47,956 Effect Data, 47,765 Effect Fields, 131 Lua Event Fields, 7,472 Two Value Fields, 40,273 Data Fields, 560 Weapon Fields, 3,090 Camera Fields, 191 Effect Ground Fields, 207 Name Fields, 1,383 Value Fields, 194 Jump Fields, 53,978 Attack Skill Fields, 406 Attack Fields, 39 Two Byte Fields, 10,400 Attack Arrow Skill Fields, 9 Switch Target Fields, 400 Light Fields, 2 Grenade Path Fields, 23 Camera Motion Fields, 824 Sword Trail Fields, 50 Byte Fields, 27 Glitter Fields, 44 Model Animation Fields, 944 Cannon Predict Fields, 549 Decal Fields, 9 Wave Fields, 26 Attack Catch Fields, 29 Attack Throw Fields, 554 Client Attack Fields, 499 Attack Arrow Fields, 45,139 Element Parameters 267, 45,139 Element, 171,412 Element Record, 612 Element Group                                                                                                                                                                                                                              | 8 to 194, 29 on average |
| 1      | 1026 to 1036   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,989       | 2 Animation, 2 Mesh Part, 32 Slot Entry, 3 U16 List, 3 Condition Set, 3 Condition Record, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Action, 10 Element Parameters 267, 10 Element, 10 Action With Element                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1                       |
| 1      | 1026 to 1036   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,143,117   | 1,686 Animation, 46 U32 List, 46 U64 List, 35 Animation Event, 4 List Pair, 3 List Entry, 2 List Weight, 2 List Group, 102 Mesh Part, 404 Effect Attachment, 419 Effect Data, 419 Effect, 127 Unknown Row, 32 Slot Entry, 236 Key Pair, 8,337 Branch Row, 1,076 Branch, 37,456 Action Row B, 14,618 Action Data, 14,618 Element Link, 14,618 Action, 63 Package, 3,752 Action Row A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 1      | 1026 to 1036   | `pc_actionchartpackagepcraw.paac`                                 | 58,796,344  | 64,457 U16 List, 275,806 Condition Set, 57,999 Condition Record, 238,892 Extra Condition, 174,897 Wide List, 950 Switch Fields, 166,380 Frame Event, 162 Switch Chain Fields, 601 Mesh Fields, 911 Name Data Fields, 463 Weapon Mesh Fields, 46,863 Effect Attachment, 46,755 Effect Data, 46,564 Effect Fields, 129 Lua Event Fields, 7,272 Two Value Fields, 39,830 Data Fields, 535 Weapon Fields, 3,019 Camera Fields, 191 Effect Ground Fields, 204 Name Fields, 1,356 Value Fields, 184 Jump Fields, 49,988 Attack Skill Fields, 348 Attack Fields, 39 Two Byte Fields, 9,840 Attack Arrow Skill Fields, 9 Switch Target Fields, 397 Light Fields, 2 Grenade Fields, 23 Camera Motion Fields, 791 Sword Trail Fields, 47 Byte Fields, 27 Glitter Fields, 41 Model Animation Fields, 936 Cannon Predict Fields, 548 Decal Fields, 9 Wave Fields, 25 Attack Catch Fields, 29 Attack Throw Fields, 465 Attack Arrow Fields, 336 Client Attack Fields, 39,231 Element Parameters 267, 39,231 Element, 150,435 Element Record, 569 Element Group                                                                                                                                                                                                                                    | 8 to 194, 30 on average |

| Layout | File                                                              | Known                | Unknown               |
| ------ | ----------------------------------------------------------------- | -------------------- | --------------------- |
| 27     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,381 B (39.2%)      | 3,690 B (60.8%)       |
| 27     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,123,773 B (38.3%)  | 5,034,994 B (61.7%)   |
| 27     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 3,023,981 B (37.2%)  | 5,105,332 B (62.8%)   |
| 27     | `pc_actionchartpackagepcraw.paac`                                 | 29,414,346 B (21.7%) | 106,100,810 B (78.3%) |
| 26     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,381 B (39.2%)      | 3,690 B (60.8%)       |
| 26     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,114,020 B (38.4%)  | 4,989,814 B (61.6%)   |
| 26     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 3,014,228 B (37.4%)  | 5,052,000 B (62.6%)   |
| 26     | `pc_actionchartpackagepcraw.paac`                                 | 29,257,242 B (21.7%) | 105,662,606 B (78.3%) |
| 25     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,221 B (36.6%)      | 3,846 B (63.4%)       |
| 25     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,066,696 B (38.8%)  | 4,839,686 B (61.2%)   |
| 25     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 2,948,471 B (37.7%)  | 4,864,767 B (62.3%)   |
| 25     | `pc_actionchartpackagepcraw.paac`                                 | 27,154,751 B (20.5%) | 105,008,652 B (79.5%) |
| 24     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,381 B (39.3%)      | 3,677 B (60.7%)       |
| 24     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,952,049 B (38.9%)  | 4,633,285 B (61.1%)   |
| 24     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 2,844,340 B (37.9%)  | 4,663,155 B (62.1%)   |
| 24     | `pc_actionchartpackagepcraw.paac`                                 | 26,813,435 B (21.5%) | 98,072,968 B (78.5%)  |
| 23     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,239 B (38.7%)      | 3,541 B (61.3%)       |
| 23     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,025,665 B (39.7%)  | 4,590,454 B (60.3%)   |
| 23     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 2,886,581 B (39.4%)  | 4,444,969 B (60.6%)   |
| 23     | `pc_actionchartpackagepcraw.paac`                                 | 26,096,552 B (19.9%) | 105,236,636 B (80.1%) |
| 22     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,239 B (38.7%)      | 3,541 B (61.3%)       |
| 22     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,807,465 B (40.7%)  | 4,083,559 B (59.3%)   |
| 22     | `pc_actionchartpackagepcraw.paac`                                 | 25,197,224 B (19.9%) | 101,718,171 B (80.1%) |
| 21     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,239 B (38.7%)      | 3,541 B (61.3%)       |
| 21     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,807,465 B (40.7%)  | 4,083,535 B (59.3%)   |
| 21     | `pc_actionchartpackagepcraw.paac`                                 | 25,194,060 B (19.9%) | 101,707,670 B (80.1%) |
| 20     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,239 B (38.7%)      | 3,541 B (61.3%)       |
| 20     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,702,117 B (40.4%)  | 3,991,689 B (59.6%)   |
| 20     | `pc_actionchartpackagepcraw.paac`                                 | 24,707,874 B (19.8%) | 99,842,656 B (80.2%)  |
| 19     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,239 B (38.5%)      | 3,581 B (61.5%)       |
| 19     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,680,008 B (40.4%)  | 3,960,611 B (59.6%)   |
| 19     | `pc_actionchartpackagepcraw.paac`                                 | 24,648,694 B (19.8%) | 99,905,587 B (80.2%)  |
| 18     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,419 B (35.5%)      | 4,391 B (64.5%)       |
| 18     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,620,538 B (40.1%)  | 3,913,909 B (59.9%)   |
| 18     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 2,485,277 B (39.8%)  | 3,754,095 B (60.2%)   |
| 18     | `pc_actionchartpackagepcraw.paac`                                 | 25,089,164 B (19.7%) | 102,489,233 B (80.3%) |
| 17     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,419 B (35.5%)      | 4,391 B (64.5%)       |
| 17     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,571,608 B (40.5%)  | 3,773,132 B (59.5%)   |
| 17     | `pc_actionchartpackagepcraw.paac`                                 | 24,248,536 B (19.9%) | 97,834,567 B (80.1%)  |
| 16     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,419 B (35.7%)      | 4,351 B (64.3%)       |
| 16     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,522,234 B (40.6%)  | 3,696,515 B (59.4%)   |
| 16     | `pc_actionchartpackagepcraw.paac`                                 | 23,928,734 B (20.1%) | 95,317,280 B (79.9%)  |
| 15     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (35.7%)      | 4,281 B (64.3%)       |
| 15     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,452,078 B (41.2%)  | 3,500,493 B (58.8%)   |
| 15     | `pc_actionchartpackagepcraw.paac`                                 | 22,458,333 B (20.1%) | 89,487,263 B (79.9%)  |
| 14     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (36.3%)      | 4,171 B (63.7%)       |
| 14     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,440,280 B (41.3%)  | 3,461,856 B (58.7%)   |
| 14     | `pc_actionchartpackagepcraw.paac`                                 | 22,050,915 B (20.5%) | 85,521,547 B (79.5%)  |
| 13     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (36.3%)      | 4,171 B (63.7%)       |
| 13     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,540,015 B (41.6%)  | 3,558,814 B (58.4%)   |
| 13     | `pc_actionchartpackagepcraw.paac`                                 | 22,356,854 B (20.4%) | 86,989,246 B (79.6%)  |
| 12     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (36.3%)      | 4,171 B (63.7%)       |
| 12     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,431,351 B (41.4%)  | 3,445,142 B (58.6%)   |
| 12     | `pc_actionchartpackagepcraw.paac`                                 | 21,439,224 B (20.4%) | 83,708,617 B (79.6%)  |
| 11     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (37.5%)      | 3,971 B (62.5%)       |
| 11     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,385,517 B (41.6%)  | 3,352,612 B (58.4%)   |
| 11     | `pc_actionchartpackagepcraw.paac`                                 | 20,543,952 B (20.7%) | 78,874,121 B (79.3%)  |
| 10     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (37.5%)      | 3,971 B (62.5%)       |
| 10     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,381,354 B (41.6%)  | 3,348,659 B (58.4%)   |
| 10     | `pc_actionchartpackagepcraw.paac`                                 | 20,510,128 B (20.7%) | 78,672,043 B (79.3%)  |
| 9      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (38.4%)      | 3,811 B (61.6%)       |
| 9      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,366,221 B (41.6%)  | 3,324,958 B (58.4%)   |
| 9      | `pc_actionchartpackagepcraw.paac`                                 | 20,145,448 B (20.9%) | 76,217,245 B (79.1%)  |
| 8      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (38.7%)      | 3,771 B (61.3%)       |
| 8      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,350,928 B (41.7%)  | 3,282,558 B (58.3%)   |
| 8      | `pc_actionchartpackagepcraw.paac`                                 | 19,835,175 B (20.9%) | 74,850,643 B (79.1%)  |
| 7      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (38.9%)      | 3,731 B (61.1%)       |
| 7      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,296,394 B (41.7%)  | 3,211,453 B (58.3%)   |
| 7      | `pc_actionchartpackagepcraw.paac`                                 | 19,088,553 B (21.1%) | 71,479,993 B (78.9%)  |
| 6      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (38.9%)      | 3,731 B (61.1%)       |
| 6      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,189,757 B (42.7%)  | 2,932,632 B (57.3%)   |
| 6      | `pc_actionchartpackagepcraw.paac`                                 | 17,292,181 B (21.3%) | 63,789,435 B (78.7%)  |
| 5      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (39.2%)      | 3,691 B (60.8%)       |
| 5      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,119,853 B (44.2%)  | 2,678,607 B (55.8%)   |
| 5      | `pc_actionchartpackagepcraw.paac`                                 | 15,162,425 B (21.3%) | 55,904,469 B (78.7%)  |
| 4      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (39.7%)      | 3,611 B (60.3%)       |
| 4      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,008,624 B (45.1%)  | 2,444,731 B (54.9%)   |
| 4      | `pc_actionchartpackagepcraw.paac`                                 | 14,055,384 B (22.0%) | 49,944,422 B (78.0%)  |
| 3      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (39.7%)      | 3,611 B (60.3%)       |
| 3      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,147,704 B (39.6%)  | 3,270,368 B (60.4%)   |
| 3      | `pc_actionchartpackagepcraw.paac`                                 | 14,136,751 B (22.1%) | 49,884,477 B (77.9%)  |
| 2      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (39.7%)      | 3,610 B (60.3%)       |
| 2      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,104,518 B (39.6%)  | 3,214,563 B (60.4%)   |
| 2      | `pc_actionchartpackagepcraw.paac`                                 | 14,058,755 B (22.1%) | 49,584,884 B (77.9%)  |
| 1      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 2,379 B (39.7%)      | 3,610 B (60.3%)       |
| 1      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 1,999,489 B (38.9%)  | 3,143,628 B (61.1%)   |
| 1      | `pc_actionchartpackagepcraw.paac`                                 | 13,099,471 B (22.3%) | 45,696,873 B (77.7%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 27            | `d2311b067c52`  |
| 3537   | Layout 26            | `d2311b067c52`  |
| 3483   | Layout 26            | `d2311b067c52`  |
| 3482   | Layout 26            | `d2311b067c52`  |
| 3474   | Layout 26            | `d2311b067c52`  |
| 3473   | Layout 26            | `d2311b067c52`  |
| 3464   | Layout 26            | `d2311b067c52`  |
| 3458   | Layout 26            | `d2311b067c52`  |
| 3454   | Layout 26            | `d2311b067c52`  |
| 3444   | No documented layout | `d2311b067c52`  |
| 3435   | No documented layout | `d2311b067c52`  |
| 3426   | No documented layout | `d2311b067c52`  |
| 3418   | No documented layout | `d2311b067c52`  |
| 3412   | No documented layout | `d2311b067c52`  |
| 3402   | No documented layout | `d2311b067c52`  |
| 3396   | No documented layout | `d2311b067c52`  |
| 3387   | No documented layout | `d2311b067c52`  |
| 3381   | Layout 25            | `d2311b067c52`  |
| 3373   | Layout 25            | `d2311b067c52`  |
| 3364   | Layout 25            | `d2311b067c52`  |
| 3356   | Layout 25            | `d2311b067c52`  |
| 3349   | Layout 25            | `d2311b067c52`  |
| 3342   | Layout 25            | `d2311b067c52`  |
| 3335   | Layout 25            | `d2311b067c52`  |
| 3326   | Layout 25            | `d2311b067c52`  |
| 3321   | Layout 25            | `d2311b067c52`  |
| 3314   | Layout 25            | `d2311b067c52`  |
| 3303   | Layout 25            | `d2311b067c52`  |
| 3302   | Layout 25            | `d2311b067c52`  |
| 3293   | Layout 25            | `d2311b067c52`  |
| 3283   | Layout 25            | `d2311b067c52`  |
| 3275   | Layout 25            | `d2311b067c52`  |
| 3267   | Layout 25            | `d2311b067c52`  |
| 3258   | Layout 25            | `d2311b067c52`  |
| 3251   | Layout 25            | `d2311b067c52`  |
| 3242   | Layout 25            | `d2311b067c52`  |
| 3235   | Layout 25            | `d2311b067c52`  |
| 3229   | Layout 25            | `d2311b067c52`  |
| 3212   | Layout 25            | `d2311b067c52`  |
| 3203   | Layout 25            | `d2311b067c52`  |
| 3193   | Layout 25            | `d2311b067c52`  |
| 3186   | Layout 25            | `d2311b067c52`  |
| 3177   | Layout 25            | `d2311b067c52`  |
| 3169   | Layout 25            | `d2311b067c52`  |
| 3158   | No documented layout | `d2311b067c52`  |
| 3151   | No documented layout | `d2311b067c52`  |
| 3144   | No documented layout | `d2311b067c52`  |
| 3133   | No documented layout | `d2311b067c52`  |
| 3125   | No documented layout | `d2311b067c52`  |
| 3118   | No documented layout | `d2311b067c52`  |
| 3111   | No documented layout | `d2311b067c52`  |
| 3103   | No documented layout | `d2311b067c52`  |
| 3095   | No documented layout | `d2311b067c52`  |
| 3086   | No documented layout | `d2311b067c52`  |
| 3072   | No documented layout | `d2311b067c52`  |
| 3062   | No documented layout | `d2311b067c52`  |
| 3052   | No documented layout | `d2311b067c52`  |
| 3045   | No documented layout | `d2311b067c52`  |
| 3037   | No documented layout | `d2311b067c52`  |
| 3030   | No documented layout | `d2311b067c52`  |
| 3021   | No documented layout | `d2311b067c52`  |
| 3012   | No documented layout | `d2311b067c52`  |
| 3002   | No documented layout | `d2311b067c52`  |
| 2995   | No documented layout | `d2311b067c52`  |
| 2987   | No documented layout | `d2311b067c52`  |
| 2978   | No documented layout | `d2311b067c52`  |
| 2970   | No documented layout | `d2311b067c52`  |
| 2959   | No documented layout | `d2311b067c52`  |
| 2951   | No documented layout | `d2311b067c52`  |
| 2942   | No documented layout | `d2311b067c52`  |
| 2935   | No documented layout | `d2311b067c52`  |
| 2932   | No documented layout | `d2311b067c52`  |
| 2923   | Layout 24            | `d2311b067c52`  |
| 2919   | Layout 24            | `d2311b067c52`  |
| 2907   | Layout 24            | `d2311b067c52`  |
| 2900   | Layout 24            | `d2311b067c52`  |
| 2891   | Layout 24            | `d2311b067c52`  |
| 2882   | Layout 24            | `d2311b067c52`  |
| 2872   | Layout 24            | `d2311b067c52`  |
| 2863   | Layout 24            | `d2311b067c52`  |
| 2855   | Layout 24            | `d2311b067c52`  |
| 2849   | Layout 24            | `d2311b067c52`  |
| 2844   | Layout 24            | `d2311b067c52`  |
| 2834   | Layout 24            | `d2311b067c52`  |
| 2825   | No documented layout | `d2311b067c52`  |
| 2819   | No documented layout | `d2311b067c52`  |
| 2811   | No documented layout | `d2311b067c52`  |
| 2803   | No documented layout | `d2311b067c52`  |
| 2794   | No documented layout | `d2311b067c52`  |
| 2783   | No documented layout | `d2311b067c52`  |
| 2774   | No documented layout | `d2311b067c52`  |
| 2765   | No documented layout | `d2311b067c52`  |
| 2756   | No documented layout | `d2311b067c52`  |
| 2750   | No documented layout | `d2311b067c52`  |
| 2743   | No documented layout | `d2311b067c52`  |
| 2736   | No documented layout | `d2311b067c52`  |
| 2726   | No documented layout | `d2311b067c52`  |
| 2717   | No documented layout | `d2311b067c52`  |
| 2709   | No documented layout | `d2311b067c52`  |
| 2703   | No documented layout | `d2311b067c52`  |
| 2695   | No documented layout | `d2311b067c52`  |
| 2684   | No documented layout | `d2311b067c52`  |
| 2672   | No documented layout | `d2311b067c52`  |
| 2665   | No documented layout | `d2311b067c52`  |
| 2657   | No documented layout | `d2311b067c52`  |
| 2649   | No documented layout | `d2311b067c52`  |
| 2644   | No documented layout | `d2311b067c52`  |
| 2637   | No documented layout | `d2311b067c52`  |
| 2629   | No documented layout | `d2311b067c52`  |
| 2619   | No documented layout | `d2311b067c52`  |
| 2612   | No documented layout | `d2311b067c52`  |
| 2606   | No documented layout | `d2311b067c52`  |
| 2602   | No documented layout | `d2311b067c52`  |
| 2601   | No documented layout | `d2311b067c52`  |
| 2592   | No documented layout | `d2311b067c52`  |
| 2583   | No documented layout | `d2311b067c52`  |
| 2575   | No documented layout | `d2311b067c52`  |
| 2567   | No documented layout | `d2311b067c52`  |
| 2560   | No documented layout | `d2311b067c52`  |
| 2553   | No documented layout | `d2311b067c52`  |
| 2545   | No documented layout | `d2311b067c52`  |
| 2538   | No documented layout | `d2311b067c52`  |
| 2529   | No documented layout | `d2311b067c52`  |
| 2519   | No documented layout | `d2311b067c52`  |
| 2513   | No documented layout | `d2311b067c52`  |
| 2510   | No documented layout | `d2311b067c52`  |
| 2507   | No documented layout | `d2311b067c52`  |
| 2503   | No documented layout | `d2311b067c52`  |
| 2498   | No documented layout | `d2311b067c52`  |
| 2492   | No documented layout | `d2311b067c52`  |
| 2487   | No documented layout | `d2311b067c52`  |
| 2480   | No documented layout | `d2311b067c52`  |
| 2474   | No documented layout | `d2311b067c52`  |
| 2468   | No documented layout | `d2311b067c52`  |
| 2460   | No documented layout | `d2311b067c52`  |
| 2453   | No documented layout | `d2311b067c52`  |
| 2444   | No documented layout | `d2311b067c52`  |
| 2438   | No documented layout | `d2311b067c52`  |
| 2434   | No documented layout | `d2311b067c52`  |
| 2429   | No documented layout | `d2311b067c52`  |
| 2421   | No documented layout | `d2311b067c52`  |
| 2414   | No documented layout | `d2311b067c52`  |
| 2407   | No documented layout | `d2311b067c52`  |
| 2401   | No documented layout | `d2311b067c52`  |
| 2397   | No documented layout | `d2311b067c52`  |
| 2393   | No documented layout | `d2311b067c52`  |
| 2384   | No documented layout | `d2311b067c52`  |
| 2378   | No documented layout | `d2311b067c52`  |
| 2372   | No documented layout | `d2311b067c52`  |
| 2358   | Layout 23            | `d2311b067c52`  |
| 2352   | Layout 23            | `d2311b067c52`  |
| 2347   | Layout 23            | `d2311b067c52`  |
| 2343   | Layout 23            | `d2311b067c52`  |
| 2335   | Layout 23            | `d2311b067c52`  |
| 2327   | Layout 23            | `d2311b067c52`  |
| 2324   | Layout 23            | `d2311b067c52`  |
| 2319   | Layout 23            | `d2311b067c52`  |
| 2313   | Layout 23            | `d2311b067c52`  |
| 2308   | Layout 23            | `d2311b067c52`  |
| 2302   | Layout 23            | `d2311b067c52`  |
| 2295   | Layout 23            | `d2311b067c52`  |
| 2290   | Layout 23            | `d2311b067c52`  |
| 2284   | Layout 23            | `d2311b067c52`  |
| 2276   | Layout 23            | `d2311b067c52`  |
| 2269   | Layout 23            | `d2311b067c52`  |
| 2259   | Layout 23            | `d2311b067c52`  |
| 2250   | Layout 23            | `d2311b067c52`  |
| 2243   | Layout 23            | `d2311b067c52`  |
| 2235   | Layout 23            | `d2311b067c52`  |
| 2229   | Layout 23            | `d2311b067c52`  |
| 2224   | Layout 23            | `d2311b067c52`  |
| 2218   | Layout 23            | `d2311b067c52`  |
| 2215   | Layout 23            | `d2311b067c52`  |
| 2207   | Layout 23            | `d2311b067c52`  |
| 2203   | Layout 23            | `d2311b067c52`  |
| 2196   | Layout 23            | `d2311b067c52`  |
| 2192   | Layout 23            | `d2311b067c52`  |
| 2189   | Layout 23            | `d2311b067c52`  |
| 2183   | Layout 23            | `d2311b067c52`  |
| 2179   | Layout 23            | `d2311b067c52`  |
| 2171   | Layout 23            | `d2311b067c52`  |
| 2163   | Layout 23            | `d2311b067c52`  |
| 2156   | Layout 23            | `d2311b067c52`  |
| 2151   | Layout 23            | `d2311b067c52`  |
| 2147   | Layout 23            | `d2311b067c52`  |
| 2142   | Layout 23            | `d2311b067c52`  |
| 2138   | Layout 23            | `d2311b067c52`  |
| 2134   | Layout 23            | `d2311b067c52`  |
| 2130   | Layout 23            | `d2311b067c52`  |
| 2122   | Layout 23            | `d2311b067c52`  |
| 2107   | Layout 23            | `d2311b067c52`  |
| 2098   | Layout 23            | `d2311b067c52`  |
| 2089   | Layout 23            | `d2311b067c52`  |
| 2081   | Layout 23            | `d2311b067c52`  |
| 2073   | Layout 23            | `d2311b067c52`  |
| 2067   | Layout 23            | `d2311b067c52`  |
| 2063   | Layout 23            | `d2311b067c52`  |
| 2059   | Layout 23            | `d2311b067c52`  |
| 2052   | Layout 23            | `d2311b067c52`  |
| 2044   | Layout 23            | `d2311b067c52`  |
| 2039   | Layout 23            | `d2311b067c52`  |
| 2032   | Layout 23            | `d2311b067c52`  |
| 2025   | Layout 23            | `d2311b067c52`  |
| 2011   | Layout 23            | `d2311b067c52`  |
| 2005   | Layout 23            | `d2311b067c52`  |
| 2000   | Layout 23            | `d2311b067c52`  |
| 1996   | Layout 23            | `d2311b067c52`  |
| 1991   | Layout 23            | `d2311b067c52`  |
| 1985   | Layout 22            | `d2311b067c52`  |
| 1980   | Layout 21            | `d2311b067c52`  |
| 1969   | Layout 21            | `d2311b067c52`  |
| 1964   | Layout 21            | `d2311b067c52`  |
| 1958   | Layout 21            | `d2311b067c52`  |
| 1950   | Layout 21            | `d2311b067c52`  |
| 1945   | Layout 21            | `d2311b067c52`  |
| 1937   | Layout 21            | `d2311b067c52`  |
| 1933   | Layout 20            | `d2311b067c52`  |
| 1927   | Layout 19            | `d2311b067c52`  |
| 1921   | Layout 19            | `d2311b067c52`  |
| 1914   | Layout 19            | `d2311b067c52`  |
| 1908   | Layout 19            | `d2311b067c52`  |
| 1897   | Layout 19            | `d2311b067c52`  |
| 1892   | Layout 19            | `d2311b067c52`  |
| 1886   | Layout 19            | `d2311b067c52`  |
| 1881   | Layout 19            | `d2311b067c52`  |
| 1871   | Layout 19            | `d2311b067c52`  |
| 1866   | Layout 19            | `d2311b067c52`  |
| 1862   | Layout 19            | `d2311b067c52`  |
| 1854   | Layout 19            | `d2311b067c52`  |
| 1846   | Layout 19            | `d2311b067c52`  |
| 1838   | Layout 19            | `d2311b067c52`  |
| 1832   | Layout 19            | `d2311b067c52`  |
| 1826   | Layout 19            | `d2311b067c52`  |
| 1822   | Layout 19            | `d2311b067c52`  |
| 1818   | Layout 19            | `d2311b067c52`  |
| 1804   | Layout 18            | `d2311b067c52`  |
| 1794   | Layout 18            | `d2311b067c52`  |
| 1790   | Layout 18            | `d2311b067c52`  |
| 1784   | Layout 18            | `d2311b067c52`  |
| 1774   | Layout 18            | `d2311b067c52`  |
| 1771   | Layout 18            | `d2311b067c52`  |
| 1762   | Layout 18            | `d2311b067c52`  |
| 1759   | Layout 18            | `d2311b067c52`  |
| 1754   | Layout 18            | `d2311b067c52`  |
| 1749   | Layout 17            | `d2311b067c52`  |
| 1743   | Layout 17            | `d2311b067c52`  |
| 1737   | Layout 17            | `d2311b067c52`  |
| 1731   | Layout 17            | `d2311b067c52`  |
| 1725   | Layout 17            | `d2311b067c52`  |
| 1717   | Layout 17            | `d2311b067c52`  |
| 1710   | Layout 17            | `d2311b067c52`  |
| 1704   | Layout 17            | `d2311b067c52`  |
| 1698   | Layout 17            | `d2311b067c52`  |
| 1690   | Layout 17            | `d2311b067c52`  |
| 1685   | Layout 17            | `d2311b067c52`  |
| 1680   | Layout 17            | `d2311b067c52`  |
| 1674   | Layout 17            | `d2311b067c52`  |
| 1668   | Layout 16            | `d2311b067c52`  |
| 1659   | Layout 16            | `d2311b067c52`  |
| 1649   | Layout 16            | `d2311b067c52`  |
| 1642   | Layout 16            | `d2311b067c52`  |
| 1636   | Layout 16            | `d2311b067c52`  |
| 1628   | Layout 16            | `d2311b067c52`  |
| 1622   | Layout 16            | `d2311b067c52`  |
| 1614   | Layout 16            | `d2311b067c52`  |
| 1608   | Layout 16            | `d2311b067c52`  |
| 1602   | Layout 16            | `d2311b067c52`  |
| 1598   | Layout 16            | `d2311b067c52`  |
| 1594   | Layout 16            | `d2311b067c52`  |
| 1590   | Layout 16            | `d2311b067c52`  |
| 1587   | Layout 16            | `d2311b067c52`  |
| 1584   | Layout 16            | `d2311b067c52`  |
| 1579   | Layout 16            | `d2311b067c52`  |
| 1572   | Layout 16            | `d2311b067c52`  |
| 1565   | Layout 16            | `d2311b067c52`  |
| 1559   | Layout 15            | `d2311b067c52`  |
| 1554   | Layout 15            | `d2311b067c52`  |
| 1547   | Layout 15            | `d2311b067c52`  |
| 1537   | Layout 15            | `d2311b067c52`  |
| 1529   | Layout 15            | `d2311b067c52`  |
| 1524   | Layout 15            | `d2311b067c52`  |
| 1519   | Layout 15            | `d2311b067c52`  |
| 1509   | Layout 14            | `d2311b067c52`  |
| 1506   | Layout 14            | `d2311b067c52`  |
| 1504   | Layout 14            | `d2311b067c52`  |
| 1500   | Layout 13            | `d2311b067c52`  |
| 1493   | Layout 13            | `d2311b067c52`  |
| 1489   | Layout 13            | `d2311b067c52`  |
| 1485   | Layout 13            | `d2311b067c52`  |
| 1481   | Layout 13            | `d2311b067c52`  |
| 1474   | Layout 13            | `d2311b067c52`  |
| 1466   | Layout 12            | `d2311b067c52`  |
| 1462   | Layout 12            | `d2311b067c52`  |
| 1459   | Layout 12            | `d2311b067c52`  |
| 1453   | Layout 12            | `d2311b067c52`  |
| 1450   | Layout 12            | `d2311b067c52`  |
| 1445   | Layout 12            | `d2311b067c52`  |
| 1439   | Layout 12            | `d2311b067c52`  |
| 1433   | Layout 11            | `d2311b067c52`  |
| 1430   | Layout 10            | `d2311b067c52`  |
| 1426   | Layout 10            | `d2311b067c52`  |
| 1421   | Layout 10            | `d2311b067c52`  |
| 1417   | Layout 9             | `d2311b067c52`  |
| 1416   | Layout 9             | `d2311b067c52`  |
| 1409   | Layout 9             | `d2311b067c52`  |
| 1405   | Layout 9             | `d2311b067c52`  |
| 1401   | Layout 9             | `d2311b067c52`  |
| 1396   | Layout 9             | `d2311b067c52`  |
| 1391   | Layout 9             | `d2311b067c52`  |
| 1390   | Layout 9             | `d2311b067c52`  |
| 1386   | Layout 9             | `d2311b067c52`  |
| 1381   | Layout 8             | `d2311b067c52`  |
| 1379   | Layout 8             | `d2311b067c52`  |
| 1372   | Layout 8             | `d2311b067c52`  |
| 1366   | Layout 8             | `d2311b067c52`  |
| 1364   | Layout 8             | `d2311b067c52`  |
| 1363   | Layout 8             | `d2311b067c52`  |
| 1360   | Layout 8             | `d2311b067c52`  |
| 1358   | Layout 8             | `d2311b067c52`  |
| 1355   | Layout 8             | `d2311b067c52`  |
| 1351   | Layout 8             | `d2311b067c52`  |
| 1348   | Layout 8             | `d2311b067c52`  |
| 1346   | Layout 8             | `d2311b067c52`  |
| 1341   | Layout 7             | `d2311b067c52`  |
| 1340   | Layout 7             | `d2311b067c52`  |
| 1338   | Layout 7             | `d2311b067c52`  |
| 1335   | Layout 7             | `d2311b067c52`  |
| 1333   | Layout 8             | `d2311b067c52`  |
| 1329   | Layout 8             | `d2311b067c52`  |
| 1327   | Layout 8             | `d2311b067c52`  |
| 1324   | Layout 8             | `d2311b067c52`  |
| 1321   | Layout 8             | `d2311b067c52`  |
| 1319   | Layout 8             | `d2311b067c52`  |
| 1318   | Layout 8             | `d2311b067c52`  |
| 1316   | Layout 8             | `d2311b067c52`  |
| 1313   | Layout 8             | `d2311b067c52`  |
| 1311   | Layout 8             | `d2311b067c52`  |
| 1309   | Layout 8             | `d2311b067c52`  |
| 1304   | Layout 8             | `d2311b067c52`  |
| 1292   | Layout 8             | `d2311b067c52`  |
| 1286   | Layout 8             | `d2311b067c52`  |
| 1280   | Layout 6             | `d2311b067c52`  |
| 1276   | Layout 6             | `d2311b067c52`  |
| 1267   | Layout 6             | `d2311b067c52`  |
| 1261   | Layout 6             | `d2311b067c52`  |
| 1256   | Layout 6             | `d2311b067c52`  |
| 1250   | Layout 6             | `d2311b067c52`  |
| 1246   | Layout 6             | `d2311b067c52`  |
| 1239   | Layout 6             | `d2311b067c52`  |
| 1230   | Layout 6             | `d2311b067c52`  |
| 1226   | Layout 6             | `d2311b067c52`  |
| 1220   | Layout 6             | `d2311b067c52`  |
| 1217   | Layout 6             | `d2311b067c52`  |
| 1211   | Layout 6             | `d2311b067c52`  |
| 1210   | Layout 6             | `d2311b067c52`  |
| 1208   | Layout 6             | `d2311b067c52`  |
| 1203   | Layout 6             | `d2311b067c52`  |
| 1197   | Layout 6             | `d2311b067c52`  |
| 1194   | Layout 6             | `d2311b067c52`  |
| 1192   | Layout 6             | `d2311b067c52`  |
| 1187   | Layout 6             | `d2311b067c52`  |
| 1183   | Layout 5             | `d2311b067c52`  |
| 1177   | Layout 5             | `d2311b067c52`  |
| 1173   | Layout 5             | `d2311b067c52`  |
| 1167   | Layout 5             | `d2311b067c52`  |
| 1164   | Layout 5             | `d2311b067c52`  |
| 1156   | Layout 5             | `d2311b067c52`  |
| 1149   | Layout 5             | `d2311b067c52`  |
| 1144   | Layout 5             | `d2311b067c52`  |
| 1137   | Layout 5             | `d2311b067c52`  |
| 1132   | Layout 5             | `d2311b067c52`  |
| 1127   | Layout 5             | `d2311b067c52`  |
| 1122   | Layout 5             | `d2311b067c52`  |
| 1118   | Layout 5             | `d2311b067c52`  |
| 1114   | Layout 4             | `d2311b067c52`  |
| 1109   | Layout 4             | `d2311b067c52`  |
| 1102   | Layout 4             | `d2311b067c52`  |
| 1096   | Layout 4             | `d2311b067c52`  |
| 1088   | Layout 3             | `d2311b067c52`  |
| 1081   | Layout 3             | `d2311b067c52`  |
| 1076   | Layout 2             | `d2311b067c52`  |
| 1069   | Layout 2             | `d2311b067c52`  |
| 1064   | Layout 2             | `d2311b067c52`  |
| 1058   | Layout 2             | `d2311b067c52`  |
| 1051   | Layout 2             | `d2311b067c52`  |
| 1044   | Layout 2             | `d2311b067c52`  |
| 1036   | Layout 1             | `d2311b067c52`  |
| 1026   | Layout 1             | `d2311b067c52`  |
| 1016   | Layout 2             | `d2311b067c52`  |
| 1009   | Layout 2             | `d2311b067c52`  |
| 1005   | Layout 2             | `d2311b067c52`  |
| 1000   | Layout 2             | `d2311b067c52`  |
| 998    | Layout 2             | `d2311b067c52`  |
| 990    | Layout 2             | `d2311b067c52`  |
| 979    | Layout 2             | `d2311b067c52`  |
| 972    | No documented layout | `d2311b067c52`  |
| 963    | No documented layout | `d2311b067c52`  |
| 955    | No documented layout | `d2311b067c52`  |
| 946    | No documented layout | `d2311b067c52`  |
| 938    | No documented layout | `d2311b067c52`  |
| 927    | No documented layout | `d2311b067c52`  |
| 911    | No documented layout | `d2311b067c52`  |
| 904    | No documented layout | `d2311b067c52`  |
| 899    | No documented layout | `d2311b067c52`  |
| 894    | No documented layout | `d2311b067c52`  |
| 885    | No documented layout | `d2311b067c52`  |
| 879    | No documented layout | `d2311b067c52`  |
| 872    | No documented layout | `d2311b067c52`  |
| 864    | No documented layout | `d2311b067c52`  |
| 855    | No documented layout | `d2311b067c52`  |
| 853    | No documented layout | `d2311b067c52`  |
| 845    | No documented layout | `d2311b067c52`  |
| 837    | No documented layout | `d2311b067c52`  |
| 829    | No documented layout | `d2311b067c52`  |
| 822    | No documented layout | `d2311b067c52`  |
| 814    | No documented layout | `d2311b067c52`  |
| 805    | No documented layout | `d2311b067c52`  |
| 794    | No documented layout | `d2311b067c52`  |
| 787    | No documented layout | `d2311b067c52`  |
| 780    | No documented layout | `d2311b067c52`  |
| 771    | No documented layout | `d2311b067c52`  |
| 760    | No documented layout | `d2311b067c52`  |
| 748    | No documented layout | `d2311b067c52`  |
| 741    | No documented layout | `d2311b067c52`  |
| 736    | No documented layout | `d2311b067c52`  |
| 731    | No documented layout | `d2311b067c52`  |
| 723    | No documented layout | `d2311b067c52`  |
| 711    | No documented layout | `d2311b067c52`  |
| 707    | No documented layout | `d2311b067c52`  |
| 697    | No documented layout | `d2311b067c52`  |
| 689    | No documented layout | `d2311b067c52`  |
| 683    | No documented layout | `d2311b067c52`  |
| 678    | No documented layout | `d2311b067c52`  |
| 670    | No documented layout | `d2311b067c52`  |
| 661    | No documented layout | `d2311b067c52`  |
| 656    | No documented layout | `d2311b067c52`  |
| 652    | No documented layout | `d2311b067c52`  |
| 643    | No documented layout | `d2311b067c52`  |
| 637    | No documented layout | `d2311b067c52`  |
| 630    | No documented layout | `d2311b067c52`  |
| 627    | No documented layout | `d2311b067c52`  |
| 621    | No documented layout | `d2311b067c52`  |
| 617    | No documented layout | `d2311b067c52`  |
| 615    | No documented layout | `d2311b067c52`  |
| 606    | No documented layout | `d2311b067c52`  |
| 599    | No documented layout | `d2311b067c52`  |
| 592    | No documented layout | `d2311b067c52`  |
| 586    | No documented layout | `d2311b067c52`  |
| 577    | No documented layout | `d2311b067c52`  |
| 569    | No documented layout | `d2311b067c52`  |
| 561    | No documented layout | `d2311b067c52`  |
| 554    | No documented layout | `d2311b067c52`  |
| 542    | No documented layout | `d2311b067c52`  |
| 532    | No documented layout | `d2311b067c52`  |
| 531    | No documented layout | `d2311b067c52`  |
| 526    | No documented layout | `d2311b067c52`  |
| 521    | No documented layout | `d2311b067c52`  |
| 517    | No documented layout | `d2311b067c52`  |
| 510    | No documented layout | `d2311b067c52`  |
| 508    | No documented layout | `d2311b067c52`  |
| 504    | No documented layout | `d2311b067c52`  |
| 497    | No documented layout | `d2311b067c52`  |
| 491    | No documented layout | `d2311b067c52`  |
| 485    | No documented layout | `d2311b067c52`  |
| 478    | No documented layout | `d2311b067c52`  |
| 472    | No documented layout | `d2311b067c52`  |
| 466    | No documented layout | `d2311b067c52`  |
| 457    | No documented layout | `d2311b067c52`  |
| 452    | No documented layout | `d2311b067c52`  |
| 449    | No documented layout | `d2311b067c52`  |
| 435    | No documented layout | `d2311b067c52`  |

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

## Layout 27

The character keys of Order Fields are u32, the only change from Layout 26.
On client 3561 the PcRaw file reads to its last byte, and of the 8,175 other
charts all but the 9 in Open Questions read with one of the layouts.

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
| `+0x08` | u64 | parameter_size | `116` on every effect read (93,857 effect events of the 1784 PcRaw file included); `106` and `115` in Layout 17. The loader copies the bytes over a fixed block of the effect object |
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
| `+0x05` | u64 | base_size | `7` on every event read; `6` in Layouts 1 and 2 |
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
| `unknown_first_data+0x02` | u64 | second_data_size | `18` on every class chart action (client 3483); `19` in Layouts 18 to 24 |
| `unknown_first_data+0x0A` | Element Link if second_data_size = 18 | element_link | |
| `element_link+0x00` | bytes[second_data_size] if second_data_size != 18 | unknown_second_data | |

### Action Data (16 bytes)

The same in every layout. On client 3537, the 4,811 actions `elfaction_noweapon.paac`
shares with client 1784 (same package path and action hash) keep their client
1784 values: `move_speed` on 4,772 of them, `frame_count` on 4,636.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | f32 | move_speed | The summary's `MoveSpeed` on 439 of 492 / 458 of 509 (client 1784, see Layout 18) |
| `+0x04` | f32 | move_speed_dup | Same value as `move_speed` on all 38,937 actions of the two client 1784 charts and all 23,399 of `elfaction_noweapon.paac` (client 3537) |
| `+0x08` | f32 | frame_count | The action's length in frames at 30 fps: `frame_count * 1000 / 30` is the summary's `TotalFrame` in ms, within 1, on 4,038 of 4,126 / 4,901 of 5,046 (client 1784) |
| `+0x0C` | u32 | unknown_0c | `0` on 20,476 of the 38,937 (client 1784) |

### Element Link (18 bytes)

The Layout 18 Element Link with one byte less at its end. On client 3537 every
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

Layout 18's Element without the two strings at `+0x38`, with three item lists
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
| `unknown_third_items+0x00` | u64 | parameter_size | `247` on all 102,748 (client 3537 PcRaw file); 242, 245 and 246 in Layouts 23 to 25 |
| `unknown_third_items+0x08` | Element Parameters if parameter_size = 247 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 247 | unknown_parameters | |

### Element Record (variable: 9 bytes + set and values)

Layout 18's Element Record without its `unknown_set_00`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | A name such as `PC_Common_Func` or `Basic_UnderWater_Func` |
| `+0x04` | u32 | unknown_str_ref_04 | Empty text on the records checked |
| `+0x08` | Condition Set | set | |
| `set+0x00` | u8 | value_count | |
| `set+0x01` | u8[value_count] | values | |

### Element Parameters (247 bytes)

The Layout 18 Element Parameters, rearranged. The fields were placed by value: the PcRaw files of clients 1784 and 3537 share 27,509 elements by action name and animation (where the pair names one element in each file), and each field's Notes count the elements on which it holds the Layout 18 field's value. `start_frame`, `end_frame` and `animation_speed` have no place found: the bytes after `rotation` hold one value on every element. The field meanings are Layout 18's.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | rotation | Same value as on client 1784 on 27,501 |
| `+0x0C` | bytes[80] | unknown_0c | |
| `+0x5C` | u16 | skill_no | Same value as on client 1784 on 27,379; a u16 here, an i32 in Layout 18. All 19,075 non-zero values of the 102,748 elements of the client 3537 PcRaw file are keys of that client's skill table |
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

## Layout 26

Clients 3483 to 3537: Layout 27 with u16 character keys in Order Fields.

### Order Fields (variable: 6 bytes + values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u16 | value_count | |
| `+0x06` | u16[value_count] | character_keys | |

## Layout 25

Client 3258: Layout 26 with the Layout 18 readers of two frame event kinds,
Attack Catch (`0x04`) and the sound types `0x31` to `0x41` (Sound External
`0x34` aside), which are Data Fields, and one parameter byte less. Every
other structure is Layout 26's. On client 3258, 936 of the 938 charts
extracted from it and its PcRaw file read with it to their last byte.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 26's table with the sound types as Data Fields.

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

Layout 26's Element with 246-byte parameters.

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
| `unknown_third_items+0x00` | u64 | parameter_size | `247` on all 102,748 (client 3537 PcRaw file); 242, 245 and 246 in Layouts 23 to 25 |
| `unknown_third_items+0x08` | Element Parameters if parameter_size = 246 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 246 | unknown_parameters | |

### Element Parameters (246 bytes)

Layout 26's Element Parameters one byte shorter: the byte Layout 26 has at `0xEF` is not there. Between the client 1784 and 3258 PcRaw files (27,777 elements shared), each named field holds the Layout 18 value on 26,385 (`navigation_type`) to 27,769 (`rotation`) of them.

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

## Layout 24

Client 2919: Layout 25 with three u8 in the Package head, a 19-byte Element
Link, the Layout 18 readers of Effect, Effect Ground and StartCasting, and one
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

The fields after the sets depend on `type`; see Frame Event Types. Layout 25's table with StartCasting (`0x6C`) as Value Fields.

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

Layout 26's Element with 245-byte parameters.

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
| `unknown_third_items+0x00` | u64 | parameter_size | `247` on all 102,748 (client 3537 PcRaw file); 242, 245 and 246 in Layouts 23 to 25 |
| `unknown_third_items+0x08` | Element Parameters if parameter_size = 245 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 245 | unknown_parameters | |

### Element Parameters (245 bytes)

Layout 25's Element Parameters one byte shorter, at `0xEE`. Between the client 1784 and 2919 PcRaw files (27,995 elements shared), each named field holds the Layout 18 value on 27,074 (`apply_speed_buff_type`) to 27,988 (`rotation`) of them.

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

## Layout 23

Client 2335: Layout 24 without the `DEFAULT` group strings, with 32 Slot
Entries, the Layout 18 readers of every frame event but the Order and Sound
Kill types and the types after `0xAB`, an Element without item lists and
242-byte parameters. On client 2335, 885 of the 887 charts extracted from it
and its PcRaw file read with it to their last byte.

### File Layout

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | char[4] | magic | ASCII `PABR` |
| `+0x04` | u32 | version | `1`; the 1784 loader stops on any other value |
| `+0x08` | u8 | uses_shared_tables | See Layout 27 |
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

The fields after the sets depend on `type`; see Frame Event Types. Layout 24's table with Attack Bounds (`0x86`) as Data Fields.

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

Layout 26's Element without the three item lists, with 242-byte parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `247` on all 102,748 (client 3537 PcRaw file); 242, 245 and 246 in Layouts 23 to 25 |
| `records+0x08` | Element Parameters if parameter_size = 242 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 242 | unknown_parameters | |

### Element Parameters (242 bytes)

Layout 24's Element Parameters with four bytes less inside `unknown_66` and two more inside `unknown_b0`. Between the client 1784 and 2335 PcRaw files (30,139 elements shared), each named field holds the Layout 18 value on 29,182 (`item_access_level`) to 30,137 (`rotation`) of them.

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

## Layout 22

Animation Events and Hit Parts are eight bytes shorter than in Layout 23.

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

## Layout 21

Sound Kill (`0x30`) is a data block.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 22's table with Sound Kill as Data Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 165 or type = 166 or type = 167 or type = 182 | data_fields | |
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
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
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

## Layout 20

The three Order types (`0x14` to `0x16`) have no character keys.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 21's table with the Order types as Name Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 165 or type = 166 or type = 167 or type = 182 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 74 or type = 179 | name_fields | |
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
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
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

## Layout 19

An Element has two strings before its records instead of one. Its parameters
are 238 bytes up to client 1826 and 242 bytes from client 1832 on.

### Element (variable: 76 bytes + records and parameters)

Layout 20's Element with a second string.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32[2] | unknown_str_refs_38 | |
| `+0x3C` | u64 | record_count | |
| `+0x44` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `242` or `238` |
| `records+0x08` | Element Parameters if parameter_size = 242 | parameters | |
| `parameters+0x00` | Element Parameters 238 if parameter_size = 238 | parameters_238 | |

### Element Parameters 238 (238 bytes)

Layout 20's 242-byte Element Parameters with two bytes less inside `unknown_66` and two less inside `unknown_b5`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | bytes[80] | unknown_0c | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | bytes[4] | unknown_5e | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | bytes[65] | unknown_66 | |
| `+0xA7` | u8 | action_type | |
| `+0xA8` | u8 | move_direction | |
| `+0xA9` | u8 | sp_use_type | |
| `+0xAA` | bytes[6] | unknown_b0 | |
| `+0xB0` | u8 | apply_speed_buff_type | |
| `+0xB1` | bytes[23] | unknown_b5 | |
| `+0xC8` | u8 | navigation_type | |
| `+0xC9` | bytes[11] | unknown_d1 | |
| `+0xD4` | u8 | item_access_level | |
| `+0xD5` | bytes[25] | unknown_dd | |

## Layout 18

An Element has a u32 before its two strings, an Element Record a u32 after its
Condition Set, and the parameters are the 337 bytes the 1784 loader reads. The
1784 client knows no event type after `0xAB`. The charts of clients 1790 to
1804 have them.

A class chart Action has no element of its own: its Element Link names the
element in `pc_actionchartpackagepcraw.paac`. The named fields of the Action
Data (Layout 27), Element Link (Layout 24) and Element Parameters were matched against a private
server's per-weapon summaries for client 1784, joined by action name, on
`elfmanaction_noweapon.paac` (Archer, 4,126 actions with a summary entry) and
`elfaction_noweapon.paac` (Ranger, 5,046). The counts in their Notes are
"Archer / Ranger" and come from client 1784.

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

## Layout 17

CallLuaEvent (`0x6F`) has a u32 less, no event has a type after `0xAB`, and the
Effect Data has three sizes.

### Effect Data (variable: 122 bytes + parameters and attachments)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | effect_name_ref | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u64 | parameter_size | `106` on the charts up to client 1608, `115` from client 1614 to 1698 and `116` from client 1704 on |
| `+0x10` | bytes[103] | unknown_10 | |
| `+0x77` | bytes[9] if parameter_size != 106 | unknown_77 | |
| `unknown_77+0x00` | u8 | attachment_count | Byte `0x67` of 106-byte parameters, byte `0x70` of the longer ones |
| `unknown_77+0x01` | bytes[2] | unknown_81 | |
| `unknown_77+0x03` | u8 if parameter_size = 116 | unknown_83 | |
| `unknown_83+0x00` | Effect Attachment[attachment_count] | attachments | |

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 18's table without the types after `0xAB`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | |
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

### Lua Event Fields (10 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u8 | unknown_0c | |
| `+0x09` | u8 | unknown_0d | |

## Layout 16

An Element has no u32 before its strings. The parameters are 329 bytes up to
client 1572 and 337 bytes from client 1579 on.

### Element (variable: 76 bytes + records and parameters)

Layout 17's Element without `unknown_34`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32[2] | unknown_str_refs_38 | |
| `+0x3C` | u64 | record_count | |
| `+0x44` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `337` or `329` |
| `records+0x08` | Element Parameters if parameter_size = 337 | parameters | |
| `parameters+0x00` | Element Parameters 329 if parameter_size = 329 | parameters_329 | |

### Element Parameters 329 (329 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[192] | unknown_20 | |
| `+0xE0` | i32 | skill_no | |
| `+0xE4` | bytes[8] | unknown_ec | |
| `+0xEC` | i32 | apply_sp | |
| `+0xF0` | bytes[28] | unknown_f8 | |
| `+0x10C` | u8 | action_type | |
| `+0x10D` | u8 | move_direction | |
| `+0x10E` | u8 | sp_use_type | |
| `+0x10F` | bytes[6] | unknown_117 | |
| `+0x115` | u8 | apply_speed_buff_type | |
| `+0x116` | bytes[23] | unknown_11e | |
| `+0x12D` | u8 | navigation_type | |
| `+0x12E` | bytes[11] | unknown_136 | |
| `+0x139` | u8 | item_access_level | |
| `+0x13A` | bytes[15] | unknown_142 | |

## Layout 15

An Element has one string, and the frame event types from `0x99` on have a
number three higher than in Layout 16: ResetUpper is `0x9C` and PlayAnimation
`0xAE`. The types `0x99` to `0x9B` between are on no chart read. The parameters
are 323 bytes on client 1519 and 330 bytes from client 1524 on.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. A type from `0x9C` on is the type three lower of that table.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 158 | attack_fields | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 168 or type = 169 or type = 170 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 74 | name_fields | |
| `name_fields+0x00` | Bubble Fields if type = 23 | bubble_fields | |
| `bubble_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 161 or type = 162 or type = 171 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 167 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 160 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 165 | two_byte_fields | |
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
| `client_attack_fields+0x00` | Grenade Fields if type = 157 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 159 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 164 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 172 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 174 | play_animation_fields | |

### Element (variable: 72 bytes + records and parameters)

Layout 16's Element with one string.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | |
| `+0x38` | u64 | record_count | |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `330` or `323` |
| `records+0x08` | Element Parameters 330 if parameter_size = 330 | parameters | |
| `parameters+0x00` | Element Parameters 323 if parameter_size = 323 | parameters_323 | |

### Element Parameters 330 (330 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[192] | unknown_20 | |
| `+0xE0` | i32 | skill_no | |
| `+0xE4` | bytes[8] | unknown_ec | |
| `+0xEC` | i32 | apply_sp | |
| `+0xF0` | bytes[28] | unknown_f8 | |
| `+0x10C` | u8 | action_type | |
| `+0x10D` | u8 | move_direction | |
| `+0x10E` | u8 | sp_use_type | |
| `+0x10F` | bytes[6] | unknown_117 | |
| `+0x115` | u8 | apply_speed_buff_type | |
| `+0x116` | bytes[23] | unknown_11e | |
| `+0x12D` | u8 | navigation_type | |
| `+0x12E` | bytes[11] | unknown_136 | |
| `+0x139` | u8 | item_access_level | |
| `+0x13A` | bytes[16] | unknown_142 | |

### Element Parameters 323 (323 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[186] | unknown_20 | |
| `+0xDA` | i32 | skill_no | |
| `+0xDE` | bytes[8] | unknown_ec | |
| `+0xE6` | i32 | apply_sp | |
| `+0xEA` | bytes[28] | unknown_f8 | |
| `+0x106` | u8 | action_type | |
| `+0x107` | u8 | move_direction | |
| `+0x108` | u8 | sp_use_type | |
| `+0x109` | bytes[6] | unknown_117 | |
| `+0x10F` | u8 | apply_speed_buff_type | |
| `+0x110` | bytes[23] | unknown_11e | |
| `+0x127` | u8 | navigation_type | |
| `+0x128` | bytes[1] | unknown_136 | |
| `+0x129` | u8 = 2 | unknown_137 | `2` on every element read |
| `+0x12A` | bytes[9] | unknown_138 | |
| `+0x133` | u8 | item_access_level | |
| `+0x134` | bytes[15] | unknown_142 | |

## Layout 14

An Element has no string between its names and its records.

### Element (variable: 68 bytes + records and parameters)

Layout 15's Element without `unknown_str_ref_34`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u64 | record_count | |
| `+0x3C` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `323` |
| `records+0x08` | Element Parameters 323 if parameter_size = 323 | parameters | |

## Layout 13

ShowBubbleBox (`0x17`) is its string alone.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 14's table with ShowBubbleBox as Name Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 158 | attack_fields | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 168 or type = 169 or type = 170 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 23 or type = 74 | name_fields | |
| `name_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 161 or type = 162 or type = 171 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 167 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 160 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 165 | two_byte_fields | |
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
| `client_attack_fields+0x00` | Grenade Fields if type = 157 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 159 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 164 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 172 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 174 | play_animation_fields | |

## Layout 12

The parameters are 321 bytes up to client 1462 and 323 bytes on client 1466.
The 323 bytes are not those of Layout 13, which has one byte more before
`apply_speed_buff_type` and one less at the end.

### Element (variable: 68 bytes + records and parameters)

Layout 13's Element with other parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u64 | record_count | |
| `+0x3C` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `323` or `321` |
| `records+0x08` | Element Parameters 323 if parameter_size = 323 | parameters | |
| `parameters+0x00` | Element Parameters 321 if parameter_size = 321 | parameters_321 | |

### Element Parameters 323 (323 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[186] | unknown_20 | |
| `+0xDA` | i32 | skill_no | |
| `+0xDE` | bytes[8] | unknown_ec | |
| `+0xE6` | i32 | apply_sp | |
| `+0xEA` | bytes[28] | unknown_f8 | |
| `+0x106` | u8 | action_type | |
| `+0x107` | u8 | move_direction | |
| `+0x108` | u8 | sp_use_type | |
| `+0x109` | bytes[5] | unknown_117 | |
| `+0x10E` | u8 | apply_speed_buff_type | |
| `+0x10F` | bytes[23] | unknown_11e | |
| `+0x126` | u8 | navigation_type | |
| `+0x127` | bytes[1] | unknown_136 | |
| `+0x128` | u8 = 2 | unknown_137 | `2` on every element read |
| `+0x129` | bytes[9] | unknown_138 | |
| `+0x132` | u8 | item_access_level | |
| `+0x133` | bytes[16] | unknown_142 | |

### Element Parameters 321 (321 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[186] | unknown_20 | |
| `+0xDA` | i32 | skill_no | |
| `+0xDE` | bytes[8] | unknown_ec | |
| `+0xE6` | i32 | apply_sp | |
| `+0xEA` | bytes[28] | unknown_f8 | |
| `+0x106` | u8 | action_type | |
| `+0x107` | u8 | move_direction | |
| `+0x108` | u8 | sp_use_type | |
| `+0x109` | bytes[5] | unknown_117 | |
| `+0x10E` | u8 | apply_speed_buff_type | |
| `+0x10F` | bytes[23] | unknown_11e | |
| `+0x126` | u8 | navigation_type | |
| `+0x127` | bytes[11] | unknown_136 | |
| `+0x132` | u8 | item_access_level | |
| `+0x133` | bytes[14] | unknown_142 | |

## Layout 11

DecreaseSubResourcePoint (`0xAA`) is a u32 and a u8, and the parameters are 303
bytes.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 12's table with type `0xAA` as Value Byte Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 158 | attack_fields | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 168 or type = 169 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 23 or type = 74 | name_fields | |
| `name_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 161 or type = 162 or type = 171 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 167 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 160 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 165 | two_byte_fields | |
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
| `client_attack_fields+0x00` | Grenade Fields if type = 157 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 159 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 164 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 172 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 174 | play_animation_fields | |
| `play_animation_fields+0x00` | Value Byte Fields if type = 170 | value_byte_fields | |

### Value Byte Fields (5 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_00 | |
| `+0x04` | u8 | unknown_04 | |

### Element (variable: 68 bytes + records and parameters)

Layout 12's Element with 303-byte parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u64 | record_count | |
| `+0x3C` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `303` |
| `records+0x08` | Element Parameters 303 if parameter_size = 303 | parameters | |

### Element Parameters 303 (303 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[168] | unknown_20 | |
| `+0xC8` | i32 | skill_no | |
| `+0xCC` | bytes[8] | unknown_ec | |
| `+0xD4` | i32 | apply_sp | |
| `+0xD8` | bytes[28] | unknown_f8 | |
| `+0xF4` | u8 | action_type | |
| `+0xF5` | u8 | move_direction | |
| `+0xF6` | u8 | sp_use_type | |
| `+0xF7` | bytes[5] | unknown_117 | |
| `+0xFC` | u8 | apply_speed_buff_type | |
| `+0xFD` | bytes[23] | unknown_11e | |
| `+0x114` | u8 | navigation_type | |
| `+0x115` | bytes[11] | unknown_136 | |
| `+0x120` | u8 | item_access_level | |
| `+0x121` | bytes[14] | unknown_142 | |

## Layout 10

DecreaseSubResourcePoint (`0xAA`) is a u32.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 11's table with type `0xAA` as Value Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 158 | attack_fields | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 168 or type = 169 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 23 or type = 74 | name_fields | |
| `name_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 161 or type = 162 or type = 170 or type = 171 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 167 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 160 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 165 | two_byte_fields | |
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
| `client_attack_fields+0x00` | Grenade Fields if type = 157 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 159 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 164 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 172 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 174 | play_animation_fields | |

## Layout 9

DecreaseSubResourcePoint (`0xAA`) is a data block, as in Layout 12. The
parameters are 283 bytes up to client 1391 and 287 bytes from client 1396 on.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. The table of Layout 12.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 158 | attack_fields | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 168 or type = 169 or type = 170 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 23 or type = 74 | name_fields | |
| `name_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 161 or type = 162 or type = 171 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 or type = 167 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 160 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 165 | two_byte_fields | |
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
| `client_attack_fields+0x00` | Grenade Fields if type = 157 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 159 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 164 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 172 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 174 | play_animation_fields | |

### Element (variable: 68 bytes + records and parameters)

Layout 10's Element with other parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u64 | record_count | |
| `+0x3C` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `287` or `283` |
| `records+0x08` | Element Parameters 287 if parameter_size = 287 | parameters | |
| `parameters+0x00` | Element Parameters 283 if parameter_size = 283 | parameters_283 | |

### Element Parameters 287 (287 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[152] | unknown_20 | |
| `+0xB8` | i32 | skill_no | |
| `+0xBC` | bytes[8] | unknown_ec | |
| `+0xC4` | i32 | apply_sp | |
| `+0xC8` | bytes[28] | unknown_f8 | |
| `+0xE4` | u8 | action_type | |
| `+0xE5` | u8 | move_direction | |
| `+0xE6` | u8 | sp_use_type | |
| `+0xE7` | bytes[5] | unknown_117 | |
| `+0xEC` | u8 | apply_speed_buff_type | |
| `+0xED` | bytes[23] | unknown_11e | |
| `+0x104` | u8 | navigation_type | |
| `+0x105` | bytes[11] | unknown_136 | |
| `+0x110` | u8 | item_access_level | |
| `+0x111` | bytes[14] | unknown_142 | |

### Element Parameters 283 (283 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[148] | unknown_20 | |
| `+0xB4` | i32 | skill_no | |
| `+0xB8` | bytes[8] | unknown_ec | |
| `+0xC0` | i32 | apply_sp | |
| `+0xC4` | bytes[28] | unknown_f8 | |
| `+0xE0` | u8 | action_type | |
| `+0xE1` | u8 | move_direction | |
| `+0xE2` | u8 | sp_use_type | |
| `+0xE3` | bytes[5] | unknown_117 | |
| `+0xE8` | u8 | apply_speed_buff_type | |
| `+0xE9` | bytes[23] | unknown_11e | |
| `+0x100` | u8 | navigation_type | |
| `+0x101` | bytes[11] | unknown_136 | |
| `+0x10C` | u8 | item_access_level | |
| `+0x10D` | bytes[14] | unknown_142 | |

## Layout 8

Attack Catch (`0x04`) has no u8 at its end. The parameters are 279 or 283 bytes.

### Attack Catch Fields (variable: 32 bytes + data)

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

### Element (variable: 68 bytes + records and parameters)

Layout 9's Element with other parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u64 | record_count | |
| `+0x3C` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `283` or `279` |
| `records+0x08` | Element Parameters 283 if parameter_size = 283 | parameters | |
| `parameters+0x00` | Element Parameters 279 if parameter_size = 279 | parameters_279 | |

### Element Parameters 279 (279 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[144] | unknown_20 | |
| `+0xB0` | i32 | skill_no | |
| `+0xB4` | bytes[8] | unknown_ec | |
| `+0xBC` | i32 | apply_sp | |
| `+0xC0` | bytes[28] | unknown_f8 | |
| `+0xDC` | u8 | action_type | |
| `+0xDD` | u8 | move_direction | |
| `+0xDE` | u8 | sp_use_type | |
| `+0xDF` | bytes[5] | unknown_117 | |
| `+0xE4` | u8 | apply_speed_buff_type | |
| `+0xE5` | bytes[23] | unknown_11e | |
| `+0xFC` | u8 | navigation_type | |
| `+0xFD` | bytes[11] | unknown_136 | |
| `+0x108` | u8 | item_access_level | |
| `+0x109` | bytes[14] | unknown_142 | |

## Layout 7

CannonAttackBounds (`0xA7`) is a data block without a string, and the
parameters are 279 bytes. Clients 1286 to 1333 have no event of that type, so
their files also read with Layout 8 and Versions lists them there.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 8's table with type `0xA7` as Data Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `7` on every event read |
| `+0x0D` | f32 | unknown_0d | |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | unknown_12 | |
| `+0x13` | u8 | set_count | |
| `+0x14` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 158 | attack_fields | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 167 or type = 168 or type = 169 or type = 170 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 23 or type = 74 | name_fields | |
| `name_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 161 or type = 162 or type = 171 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 160 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 165 | two_byte_fields | |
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
| `client_attack_fields+0x00` | Grenade Fields if type = 157 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 159 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 164 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 172 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 174 | play_animation_fields | |

### Element (variable: 68 bytes + records and parameters)

Layout 8's Element with 279-byte parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u64 | record_count | |
| `+0x3C` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `279` |
| `records+0x08` | Element Parameters 279 if parameter_size = 279 | parameters | |

## Layout 6

PredictCannonAtkPos (`0x87`) has 37 fixed bytes after its strings instead of a
data block. The parameters are 275 or 279 bytes.

### Cannon Predict Fields (49 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | bytes[36] | unknown_after_unknown_str_ref_08 | |
| `+0x30` | u8 | unknown_30 | |

### Element (variable: 68 bytes + records and parameters)

Layout 7's Element with other parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u64 | record_count | |
| `+0x3C` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `279` or `275` |
| `records+0x08` | Element Parameters 279 if parameter_size = 279 | parameters | |
| `parameters+0x00` | Element Parameters 275 if parameter_size = 275 | parameters_275 | |

### Element Parameters 275 (275 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[144] | unknown_20 | |
| `+0xB0` | i32 | skill_no | |
| `+0xB4` | bytes[8] | unknown_ec | |
| `+0xBC` | i32 | apply_sp | |
| `+0xC0` | bytes[26] | unknown_f8 | |
| `+0xDA` | u8 | action_type | |
| `+0xDB` | u8 | move_direction | |
| `+0xDC` | u8 | sp_use_type | |
| `+0xDD` | bytes[5] | unknown_117 | |
| `+0xE2` | u8 | apply_speed_buff_type | |
| `+0xE3` | bytes[21] | unknown_11e | |
| `+0xF8` | u8 | navigation_type | |
| `+0xF9` | bytes[11] | unknown_136 | |
| `+0x104` | u8 | item_access_level | |
| `+0x105` | bytes[14] | unknown_142 | |

## Layout 5

AttackArrowSkill (`0x03`) ends with one u8. The parameters are 267 bytes up to
client 1132, 271 bytes on clients 1137 to 1156 and 275 bytes after them.

### Attack Arrow Skill Fields (variable: 69 bytes + data)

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

### Element (variable: 68 bytes + records and parameters)

Layout 6's Element with other parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u64 | record_count | |
| `+0x3C` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `275` or `271` or `267` |
| `records+0x08` | Element Parameters 275 if parameter_size = 275 | parameters | |
| `parameters+0x00` | Element Parameters 271 if parameter_size = 271 | parameters_271 | |
| `parameters_271+0x00` | Element Parameters 267 if parameter_size = 267 | parameters_267 | |

### Element Parameters 271 (271 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[8] | unknown_00 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | bytes[8] | unknown_14 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | bytes[144] | unknown_20 | |
| `+0xB0` | i32 | skill_no | |
| `+0xB4` | bytes[8] | unknown_ec | |
| `+0xBC` | i32 | apply_sp | |
| `+0xC0` | bytes[24] | unknown_f8 | |
| `+0xD8` | u8 | action_type | |
| `+0xD9` | u8 | move_direction | |
| `+0xDA` | u8 | sp_use_type | |
| `+0xDB` | bytes[5] | unknown_117 | |
| `+0xE0` | u8 | apply_speed_buff_type | |
| `+0xE1` | bytes[19] | unknown_11e | |
| `+0xF4` | u8 | navigation_type | |
| `+0xF5` | bytes[11] | unknown_136 | |
| `+0x100` | u8 | item_access_level | |
| `+0x101` | bytes[14] | unknown_142 | |

### Element Parameters 267 (267 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | bytes[4] | unknown_00 | |
| `+0x04` | f32 | start_frame | |
| `+0x08` | f32 | end_frame | |
| `+0x0C` | f32 | animation_speed | |
| `+0x10` | bytes[8] | unknown_14 | |
| `+0x18` | f32 | rotation | |
| `+0x1C` | bytes[144] | unknown_20 | |
| `+0xAC` | i32 | skill_no | |
| `+0xB0` | bytes[8] | unknown_ec | |
| `+0xB8` | i32 | apply_sp | |
| `+0xBC` | bytes[24] | unknown_f8 | |
| `+0xD4` | u8 | action_type | |
| `+0xD5` | u8 | move_direction | |
| `+0xD6` | u8 | sp_use_type | |
| `+0xD7` | bytes[5] | unknown_117 | |
| `+0xDC` | u8 | apply_speed_buff_type | |
| `+0xDD` | bytes[19] | unknown_11e | |
| `+0xF0` | u8 | navigation_type | |
| `+0xF1` | bytes[11] | unknown_136 | |
| `+0xFC` | u8 | item_access_level | |
| `+0xFD` | bytes[14] | unknown_142 | |

## Layout 4

Effect and EffectGround have three u8 after the Effect Data, and the parameters
are 267 bytes.

### Effect Fields (variable: 3 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | unknown_effect_00 | |
| `effect+0x01` | u8 | unknown_effect_01 | |
| `effect+0x02` | u8 | unknown_after_unknown_effect_01 | |

### Effect Ground Fields (variable: 11 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | unknown_effect_00 | |
| `effect+0x01` | u8 | unknown_effect_01 | |
| `effect+0x02` | u8 | unknown_after_unknown_effect_01 | |
| `effect+0x03` | u32 | unknown_effect_02 | |
| `effect+0x07` | u32 | unknown_effect_06 | |

### Element (variable: 68 bytes + records and parameters)

Layout 5's Element with 267-byte parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u64 | record_count | |
| `+0x3C` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `267` |
| `records+0x08` | Element Parameters 267 if parameter_size = 267 | parameters | |

## Layout 3

Action Row A has no u32.

### Action Row A (4 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u16 | unknown_00 | |
| `+0x02` | u16 | unknown_02 | |

## Layout 2

A Frame Event's base is 6 bytes.

### Frame Event (variable: 19 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 3's table with a base one byte shorter.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `6` on every event read |
| `+0x0D` | f32 | unknown_0d | |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | set_count | |
| `+0x13` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 or type = 158 | attack_fields | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 167 or type = 168 or type = 169 or type = 170 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 23 or type = 74 | name_fields | |
| `name_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 161 or type = 162 or type = 171 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 160 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 165 | two_byte_fields | |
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
| `client_attack_fields+0x00` | Grenade Fields if type = 157 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 159 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 164 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 172 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 174 | play_animation_fields | |

## Layout 1

UnsafenGrenade (`0x9E`) is a u32, and PredGrenadePath (`0x9F`) has no u8 at its
end. Clients 979 to 1016 have no event of these types, so their files also read
with Layout 2 and Versions lists them there.

### Frame Event (variable: 19 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 2's table with type `0x9E` as Value Fields.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | type | See Frame Event Types |
| `+0x01` | u32 | unknown_str_ref_01 | |
| `+0x05` | u64 | base_size | `6` on every event read |
| `+0x0D` | f32 | unknown_0d | |
| `+0x11` | u8 | unknown_11 | |
| `+0x12` | u8 | set_count | |
| `+0x13` | Condition Set[set_count] | sets | |
| `sets+0x00` | Attack Fields if type = 0 | attack_fields | |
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
| `switch_change_fields+0x00` | Data Fields if type = 14 or type = 15 or type = 16 or type = 17 or type = 27 or type = 40 or type = 41 or type = 42 or type = 43 or type = 44 or type = 45 or type = 48 or type = 49 or type = 50 or type = 51 or type = 53 or type = 54 or type = 55 or type = 56 or type = 57 or type = 58 or type = 59 or type = 60 or type = 61 or type = 62 or type = 63 or type = 64 or type = 65 or type = 75 or type = 76 or type = 85 or type = 87 or type = 88 or type = 89 or type = 90 or type = 92 or type = 93 or type = 94 or type = 125 or type = 130 or type = 134 or type = 144 or type = 167 or type = 168 or type = 169 or type = 170 | data_fields | |
| `data_fields+0x00` | Camera Motion Fields if type = 18 | camera_motion_fields | |
| `camera_motion_fields+0x00` | Camera Pulse Fields if type = 19 | camera_pulse_fields | |
| `camera_pulse_fields+0x00` | Name Fields if type = 20 or type = 21 or type = 22 or type = 23 or type = 74 | name_fields | |
| `name_fields+0x00` | Value Fields if type = 24 or type = 30 or type = 31 or type = 77 or type = 79 or type = 81 or type = 99 or type = 100 or type = 108 or type = 115 or type = 117 or type = 118 or type = 158 or type = 161 or type = 162 or type = 171 | value_fields | |
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 | two_value_fields | |
| `two_value_fields+0x00` | Name Data Fields if type = 28 or type = 47 or type = 66 or type = 67 | name_data_fields | |
| `name_data_fields+0x00` | Sword Trail Fields if type = 29 | sword_trail_fields | |
| `sword_trail_fields+0x00` | Mesh Fields if type = 33 or type = 34 | mesh_fields | |
| `mesh_fields+0x00` | Jump Fields if type = 35 | jump_fields | |
| `jump_fields+0x00` | Weapon Fields if type = 36 or type = 37 | weapon_fields | |
| `weapon_fields+0x00` | Weapon Mesh Fields if type = 38 or type = 39 | weapon_mesh_fields | |
| `weapon_mesh_fields+0x00` | Glitter Fields if type = 46 | glitter_fields | |
| `glitter_fields+0x00` | Sound External Fields if type = 52 | sound_external_fields | |
| `sound_external_fields+0x00` | Camera Fields if type = 78 or type = 80 | camera_fields | |
| `camera_fields+0x00` | Byte Fields if type = 82 or type = 84 or type = 116 or type = 124 or type = 128 or type = 160 | byte_fields | |
| `byte_fields+0x00` | Additive Fields if type = 83 | additive_fields | |
| `additive_fields+0x00` | Two Byte Fields if type = 101 or type = 165 | two_byte_fields | |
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
| `client_attack_fields+0x00` | Grenade Fields if type = 157 | grenade_fields | |
| `grenade_fields+0x00` | Grenade Path Fields if type = 159 | grenade_path_fields | |
| `grenade_path_fields+0x00` | Battle FX Fields if type = 164 | battle_fx_fields | |
| `battle_fx_fields+0x00` | Cutscene Fields if type = 172 | cutscene_fields | |
| `cutscene_fields+0x00` | Play Animation Fields if type = 174 | play_animation_fields | |

### Grenade Path Fields (28 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_04 | |
| `+0x08` | u32 | unknown_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | bytes[12] | unknown_10 | |

## Frame Event Types

The type picks the event's class and the fields after the condition sets.
The 1784 client names the classes (`ge::ActionChart_FrameEvent_*`, 172
types from `0x00` to `0xAB`). Client 3483 uses the same ids: on 312 charts
whose event lists have the same length on both clients, every event of
client 3483 starts with the type of the event at the same place on client
1784. Layout 26 changed ten readers (Attack Catch, Effect, Effect Ground,
the three Order types, Sound Kill, the sound types, StartCasting, Attack
Bounds, Model Animation and Set Battle FX) and added twelve types after
`0xAB`, which have no 1784 class name. The other types with events in the
last column have the 1784 fields; a type with no events there is not checked
in Layout 26. The layouts between took the changes in steps:

| Layout | Readers changed from the next older layout |
| --- | --- |
| 27 | u32 character keys in the Order types |
| 26 | Attack Catch, the sound types |
| 25 | Effect, Effect Ground, StartCasting |
| 24 | Attack Bounds, Model Animation, Set Battle FX |
| 22 | Sound Kill |
| 21 | The Order types |
| 18 | CallLuaEvent, and the types after `0xAB` |
| 16 | Every type from `0x99` on moved down by three |
| 14 | ShowBubbleBox |
| 12 | DecreaseSubResourcePoint |
| 11 | DecreaseSubResourcePoint |
| 10 | DecreaseSubResourcePoint |
| 9 | Attack Catch |
| 8 | CannonAttackBounds |
| 7 | PredictCannonAtkPos |
| 6 | AttackArrowSkill |
| 5 | Effect, Effect Ground |
| 3 | The Frame Event base |
| 2 | UnsafenGrenade, PredGrenadePath |

In Layouts 1 to 15 the types from `0x99` of the table below on have a number
three higher.

The Layout 18 fields are the 1784 loader's, and the 1784 PcRaw file and all
728 class and object charts of that client read to their last byte. The
Layout 26 fields read the client 3537 PcRaw file and 8,088 of the 8,104 charts
of that client to their last byte. The last column counts the events of those
files.

| Type | Class (1784 client) | Layout 18 fields | Layout 26 and 27 fields | Events in the 1784 PcRaw file | Events on client 3537 |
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
| `0xAC` | not in the 1784 client | Value Fields | Value Fields | 0 | 13 |
| `0xAD` | not in the 1784 client | Two Value Fields | Two Value Fields | 0 | 2 |
| `0xAE` | not in the 1784 client | none | none | 0 | 1 |
| `0xAF` | not in the 1784 client | Wave Fields | Wave Fields | 0 | 10 |
| `0xB0` | not in the 1784 client | Two Value Fields | Two Value Fields | 0 | 10 |
| `0xB1` | not in the 1784 client | Two Value Fields | Two Value Fields | 0 | 1 |
| `0xB2` | not in the 1784 client | Value Fields | Value Fields | 0 | 5 |
| `0xB3` | not in the 1784 client | Name Fields | Name Fields | 0 | 4 |
| `0xB4` | not in the 1784 client | Two Value Fields | Two Value Fields | 0 | 15 |
| `0xB5` | not in the 1784 client | Byte Fields | Byte Fields | 0 | 2 |
| `0xB6` | not in the 1784 client | Data Fields | Data Fields | 0 | 1 |
| `0xB7` | not in the 1784 client | none | none | 0 | 1 |

## Notes

- On client 3537, 8,088 of the 8,104 charts (`pc_actionchartpackagepcraw.paac`
  aside) and the PcRaw file read with Layout 26 to their last byte, the 33
  class charts among them. Seven more read with an older layout:
  `cash/c0040_customizing_ceiling_crio_3_active.paac` and
  `npc/npc_atoraxionknowledge_normal.paac` with Layout 25,
  `npc/npc_social_pedu_moving.paac`, `_stand1`, `_stand2` and
  `riding/monster/ridingmonster_desertogre_thorn_common.paac` with Layout 24,
  and `pc_summon/wblanket_normal.paac` with Layout 23. The thorn chart is the
  same file as on clients 2919 and 3258. The other 9 are in Open Questions.
  No version field tells the layouts apart.
- Client 3483 has no test client here. Its PcRaw file and 12 of 13 charts
  extracted from it read with Layout 26 to their last byte; the other one is
  `object/t0050_characterselect_pnym_normal.paac`, the same file as on
  clients 2919, 3258 and 3537. The client 3483 row of Versions comes from
  these copies of the three sample files.
- On client 1784, 724 of the 728 charts in the archives of the doc's sample
  files read with Layout 18 to their last byte, together with the PcRaw file.
  The other four have 106-byte effect parameters, whose attachment count sits
  at byte `0x67`. `pc/10_pjw/kunoichiaction_noweapon.paac`, its `_simple` copy
  and `pc/14_plw/shytribeaction_noweaponmain_m.paac` differ from Layout 18 in
  nothing else. `infinitydefence/monster/24/m0150_valstoneorc_f_named.paac`
  reads with Layout 5. The four are not in that client's
  `actionchartheader.paach`, and its loader reads the count at byte `0x70`,
  past the end of their parameters.
- On clients 979 to 1996, every chart with an archive in the test client and
  the PcRaw file read to their last byte, 204 files on client 979 and 470 on
  client 1754. Every element name hashes to its Action's `action_hash`, and
  every transition index names a Condition Record of its chart. Client 1226
  also has 408 `.paac` files under `character/binaryactionchartcheck/`, which
  are not PABR and do not read.
- The named Element Parameters of Layouts 1 to 19 were placed by comparing the
  elements neighboring clients share in their PcRaw files. Each named field
  holds the same value on more than 95% of them.
- The PABR charts of clients up to 972 read with no layout. Up to client 794
  the files have another container.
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
reads with no layout is among them, as are the four charts of client 1784
with 106-byte effect parameters (see Notes). The ancient bird thorn chart and the pnym chart are
the same files as on client 2919, where they do not read either.

They look like charts saved by clients between the test clients, none of
which has `.paac` archives here. The first three read to their last byte
with Layout 24 and the Layout 25 Package head (two u8), the pnym and abyssone
charts with Layout 23 and 42 Slot Entries, and the gate and fence charts
with 42 Slot Entries and three item lists of 9-byte items. No layout is written for these shapes: no client file shows
them, and the client header does not list the charts.

### Element Items in Layouts 24 to 27

The Layout 24 to 27 Element keeps the Element Records of Layout 23 but has
three item lists after them. An Element Item looks like a range (`0` to
`0x7FFFFFFFFFFFFFFF` on most) and an Element Float Item like the same with
f32 bounds (`0` to 2^63 on most), each with a u8 in front; what they limit
is not known.

### Where start_frame, end_frame and animation_speed Went

The Element Parameters of Layout 19 and later hold the other named Layout 18 fields,
but no place matches `start_frame`, `end_frame` or `animation_speed`: on
the 27,509 elements the client 1784 and 3537 PcRaw files share, the bytes
`0x14` to `0x27` of the Layout 26 parameters are the same on every element
(the f32 at `0x24` is `1.0` on all of them), where Layout 18's three fields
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
other summary fields have their place in Layout 18 (Action Data and Element
Parameters), but on client 1784 every Archer and Ranger action with a
summary entry has `StaminaSpeed` `1`, so a match cannot place it. A client
whose summaries have other values, together with its own Layout 18 charts,
would answer it.
