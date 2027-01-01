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

| Layout | Clients        | File                                                              | Bytes       | Records                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Row bytes               |
| ------ | -------------- | ----------------------------------------------------------------- | ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
| 39     | 3561 and later | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,071       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 1                       |
| 39     | 3561 and later | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 8,158,755   | 2,453 Animation, 1,630 Effect, 246 Buff Effect Row, 42 Slot Entry, 140 Package, 60 U32 List, 60 U64 List, 169 Animation Event, 8 List Pair, 4 List Group, 264 Mesh Part, 1,630 Effect Data, 578 Key Pair, 2,175 Branch, 23,466 Action, 15 List Entry, 14 List Weight, 1,630 Effect Ray, 1,615 Effect Attachment, 26,424 Branch Row, 5,815 Action Row A, 62,247 Action Row B, 23,466 Action Data, 23,466 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 39     | 3561 and later | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 8,129,301   | 2,504 Animation, 1,630 Effect, 246 Buff Effect Row, 42 Slot Entry, 140 Package, 61 U32 List, 61 U64 List, 130 Animation Event, 10 List Pair, 5 List Group, 272 Mesh Part, 1,630 Effect Data, 832 Key Pair, 2,052 Branch, 22,506 Action, 17 List Entry, 15 List Weight, 1,630 Effect Ray, 1,615 Effect Attachment, 26,200 Branch Row, 11,129 Action Row A, 56,295 Action Row B, 22,506 Action Data, 22,506 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 39     | 3561 and later | `pc_actionchartpackagepcraw.paac`                                 | 135,524,852 | 102,610 Condition Record, 328,546 Frame Event, 3,347 Element Group, 692,554 Condition Set, 561 Attack Fields, 75,969 Attack Skill Fields, 493 Attack Arrow Fields, 19,165 Attack Arrow Skill Fields, 136 Attack Catch Fields, 57 Attack Throw Fields, 128,844 Effect Fields, 206 Effect Ground Fields, 3,309 Switch Fields, 268 Switch Chain Fields, 10 Switch Target Fields, 32,106 Data Fields, 45 Camera Motion Fields, 902 Order Fields, 17 Name Fields, 44 Bubble Fields, 2,887 Value Fields, 12,994 Two Value Fields, 2,183 Name Data Fields, 1,106 Sword Trail Fields, 2,652 Mesh Fields, 683 Jump Fields, 1,061 Weapon Fields, 1,173 Weapon Mesh Fields, 30 Glitter Fields, 68 Sound Kill Fields, 27,516 Sound Fields, 7,333 Camera Fields, 68 Byte Fields, 65 Two Byte Fields, 330 Lua Event Fields, 1,011 Decal Fields, 595 Light Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 113 Model Animation Fields, 1,325 Client Attack Fields, 2 Grenade Path Fields, 522 Battle FX Fields, 9 Play Animation Fields, 17 Casting Fields, 103,095 Element, 112,161 U16 List, 424,425 Wide List, 96,324 Attack Parameters, 95,134 Attack Skill Parameters, 19,658 Attack Arrow Parameters, 129,050 Effect Data, 439,986 Element Record, 86,727 Camera Rotation Item, 48,168 Guard Item, 103,117 Frame Item, 103,095 Element Parameters, 538,583 Extra Condition, 129,050 Effect Ray, 135,782 Effect Attachment | 8 to 304, 27 on average |
| 38     | 3454 to 3537   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,071       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 1                       |
| 38     | 3454 to 3537   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 8,103,834   | 2,452 Animation, 1,604 Effect, 245 Buff Effect Row, 42 Slot Entry, 140 Package, 60 U32 List, 60 U64 List, 168 Animation Event, 8 List Pair, 4 List Group, 264 Mesh Part, 1,604 Effect Data, 578 Key Pair, 2,163 Branch, 23,399 Action, 15 List Entry, 14 List Weight, 1,604 Effect Ray, 1,589 Effect Attachment, 26,040 Branch Row, 5,737 Action Row A, 61,993 Action Row B, 23,399 Action Data, 23,399 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 38     | 3483 to 3537   | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 8,066,228   | 2,503 Animation, 1,604 Effect, 245 Buff Effect Row, 42 Slot Entry, 140 Package, 61 U32 List, 61 U64 List, 129 Animation Event, 10 List Pair, 5 List Group, 272 Mesh Part, 1,604 Effect Data, 832 Key Pair, 2,040 Branch, 22,439 Action, 17 List Entry, 15 List Weight, 1,604 Effect Ray, 1,589 Effect Attachment, 25,816 Branch Row, 11,051 Action Row A, 56,041 Action Row B, 22,439 Action Data, 22,439 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 38     | 3454 to 3537   | `pc_actionchartpackagepcraw.paac`                                 | 134,919,848 | 102,055 Condition Record, 327,266 Frame Event, 3,347 Element Group, 687,554 Condition Set, 561 Attack Fields, 75,547 Attack Skill Fields, 493 Attack Arrow Fields, 19,158 Attack Arrow Skill Fields, 136 Attack Catch Fields, 57 Attack Throw Fields, 128,341 Effect Fields, 205 Effect Ground Fields, 3,242 Switch Fields, 268 Switch Chain Fields, 10 Switch Target Fields, 32,130 Data Fields, 45 Camera Motion Fields, 902 Order Fields, 17 Name Fields, 44 Bubble Fields, 2,884 Value Fields, 12,949 Two Value Fields, 2,179 Name Data Fields, 1,106 Sword Trail Fields, 2,652 Mesh Fields, 680 Jump Fields, 1,058 Weapon Fields, 1,163 Weapon Mesh Fields, 30 Glitter Fields, 66 Sound Kill Fields, 27,358 Sound Fields, 7,311 Camera Fields, 68 Byte Fields, 65 Two Byte Fields, 330 Lua Event Fields, 1,010 Decal Fields, 595 Light Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 108 Model Animation Fields, 1,306 Client Attack Fields, 2 Grenade Path Fields, 494 Battle FX Fields, 9 Play Animation Fields, 17 Casting Fields, 102,748 Element, 111,598 U16 List, 420,761 Wide List, 95,895 Attack Parameters, 94,705 Attack Skill Parameters, 19,651 Attack Arrow Parameters, 128,546 Effect Data, 436,193 Element Record, 86,190 Camera Rotation Item, 47,890 Guard Item, 102,770 Frame Item, 102,748 Element Parameters, 534,217 Extra Condition, 128,546 Effect Ray, 135,277 Effect Attachment | 8 to 304, 27 on average |
| 37     | 3387 to 3444   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,071       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 1                       |
| 37     | 3387 to 3444   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,938,419   | 2,448 Animation, 1,562 Effect, 240 Buff Effect Row, 42 Slot Entry, 138 Package, 60 U32 List, 60 U64 List, 164 Animation Event, 8 List Pair, 4 List Group, 256 Mesh Part, 1,562 Effect Data, 572 Key Pair, 2,129 Branch, 23,096 Action, 15 List Entry, 14 List Weight, 1,562 Effect Ray, 1,547 Effect Attachment, 25,010 Branch Row, 5,019 Action Row A, 60,832 Action Row B, 23,096 Action Data, 23,096 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 37     | 3387 to 3444   | `pc_actionchartpackagepcraw.paac`                                 | 133,451,781 | 102,082 Condition Record, 323,877 Frame Event, 3,345 Element Group, 681,754 Condition Set, 561 Attack Fields, 75,870 Attack Skill Fields, 493 Attack Arrow Fields, 17,248 Attack Arrow Skill Fields, 132 Attack Catch Fields, 56 Attack Throw Fields, 127,448 Effect Fields, 205 Effect Ground Fields, 3,154 Switch Fields, 267 Switch Chain Fields, 10 Switch Target Fields, 31,831 Data Fields, 45 Camera Motion Fields, 895 Order Fields, 17 Name Fields, 44 Bubble Fields, 2,830 Value Fields, 12,768 Two Value Fields, 2,173 Name Data Fields, 1,097 Sword Trail Fields, 2,607 Mesh Fields, 676 Jump Fields, 1,055 Weapon Fields, 1,111 Weapon Mesh Fields, 30 Glitter Fields, 68 Sound Kill Fields, 27,329 Sound Fields, 7,245 Camera Fields, 68 Byte Fields, 69 Two Byte Fields, 330 Lua Event Fields, 999 Decal Fields, 589 Light Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 108 Model Animation Fields, 1,305 Client Attack Fields, 2 Grenade Path Fields, 447 Battle FX Fields, 9 Play Animation Fields, 16 Casting Fields, 102,534 Element, 111,590 U16 List, 417,915 Wide List, 94,304 Attack Parameters, 93,118 Attack Skill Parameters, 17,741 Attack Arrow Parameters, 127,653 Effect Data, 432,594 Element Record, 85,851 Camera Rotation Item, 47,765 Guard Item, 102,556 Frame Item, 102,534 Element Parameters, 531,036 Extra Condition, 127,653 Effect Ray, 134,355 Effect Attachment   | 8 to 304, 27 on average |
| 36     | 3169 to 3381   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,067       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 1                       |
| 36     | 3169 to 3381   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,906,382   | 2,443 Animation, 1,548 Effect, 236 Buff Effect Row, 42 Slot Entry, 138 Package, 56 U32 List, 56 U64 List, 162 Animation Event, 8 List Pair, 4 List Group, 256 Mesh Part, 1,548 Effect Data, 572 Key Pair, 2,101 Branch, 22,992 Action, 15 List Entry, 14 List Weight, 1,548 Effect Ray, 1,533 Effect Attachment, 25,040 Branch Row, 5,019 Action Row A, 60,540 Action Row B, 22,992 Action Data, 22,992 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 36     | 3258           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 7,813,238   | 2,433 Animation, 1,535 Effect, 235 Buff Effect Row, 42 Slot Entry, 137 Package, 57 U32 List, 57 U64 List, 122 Animation Event, 10 List Pair, 5 List Group, 264 Mesh Part, 1,535 Effect Data, 818 Key Pair, 1,972 Branch, 21,974 Action, 17 List Entry, 15 List Weight, 1,535 Effect Ray, 1,520 Effect Attachment, 24,754 Branch Row, 10,309 Action Row A, 54,288 Action Row B, 21,974 Action Data, 21,974 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 36     | 3169 to 3381   | `pc_actionchartpackagepcraw.paac`                                 | 132,163,403 | 101,363 Condition Record, 321,411 Frame Event, 3,341 Element Group, 674,550 Condition Set, 990 Attack Fields, 74,216 Attack Skill Fields, 508 Attack Arrow Fields, 16,993 Attack Arrow Skill Fields, 92 Attack Catch Fields, 52 Attack Throw Fields, 127,006 Effect Fields, 205 Effect Ground Fields, 3,135 Switch Fields, 267 Switch Chain Fields, 10 Switch Target Fields, 58,778 Data Fields, 45 Camera Motion Fields, 872 Order Fields, 17 Name Fields, 44 Bubble Fields, 2,824 Value Fields, 12,730 Two Value Fields, 2,157 Name Data Fields, 1,095 Sword Trail Fields, 2,681 Mesh Fields, 672 Jump Fields, 1,046 Weapon Fields, 1,091 Weapon Mesh Fields, 30 Glitter Fields, 66 Sound Kill Fields, 7,205 Camera Fields, 68 Byte Fields, 69 Two Byte Fields, 330 Lua Event Fields, 987 Decal Fields, 590 Light Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 110 Model Animation Fields, 1,294 Client Attack Fields, 2 Grenade Path Fields, 444 Battle FX Fields, 9 Play Animation Fields, 15 Casting Fields, 102,092 Element, 110,831 U16 List, 411,896 Wide List, 92,799 Attack Parameters, 91,209 Attack Skill Parameters, 17,501 Attack Arrow Parameters, 127,211 Effect Data, 429,619 Element Record, 85,210 Camera Rotation Item, 47,449 Guard Item, 102,114 Frame Item, 102,092 Element Parameters, 523,113 Extra Condition, 127,211 Effect Ray, 133,911 Effect Attachment                         | 8 to 304, 27 on average |
| 35     | 3133 to 3158   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,057       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters 246                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                       |
| 35     | 3133 to 3158   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,799,570   | 2,373 Animation, 1,476 Effect, 235 Buff Effect Row, 42 Slot Entry, 137 Package, 56 U32 List, 56 U64 List, 154 Animation Event, 8 List Pair, 4 List Group, 255 Mesh Part, 1,476 Effect Data, 568 Key Pair, 2,098 Branch, 22,860 Action, 15 List Entry, 14 List Weight, 1,476 Effect Ray, 1,461 Effect Attachment, 24,919 Branch Row, 4,933 Action Row A, 60,085 Action Row B, 22,860 Action Data, 22,860 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 35     | 3133 to 3158   | `pc_actionchartpackagepcraw.paac`                                 | 127,943,471 | 100,463 Condition Record, 317,183 Frame Event, 3,315 Element Group, 637,921 Condition Set, 1,001 Attack Fields, 73,013 Attack Skill Fields, 505 Attack Arrow Fields, 16,879 Attack Arrow Skill Fields, 89 Attack Catch Fields, 52 Attack Throw Fields, 123,521 Effect Fields, 205 Effect Ground Fields, 4,837 Switch Fields, 435 Switch Chain Fields, 18 Switch Target Fields, 58,000 Data Fields, 45 Camera Motion Fields, 843 Order Fields, 17 Name Fields, 44 Bubble Fields, 2,784 Value Fields, 12,561 Two Value Fields, 2,035 Name Data Fields, 1,095 Sword Trail Fields, 2,663 Mesh Fields, 666 Jump Fields, 1,044 Weapon Fields, 1,087 Weapon Mesh Fields, 30 Glitter Fields, 65 Sound Kill Fields, 7,098 Camera Fields, 66 Byte Fields, 69 Two Byte Fields, 330 Lua Event Fields, 969 Decal Fields, 586 Light Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 110 Model Animation Fields, 1,291 Client Attack Fields, 2 Grenade Path Fields, 443 Battle FX Fields, 9 Play Animation Fields, 11 Casting Fields, 97,807 Element, 109,954 U16 List, 388,598 Wide List, 91,487 Attack Parameters, 89,892 Attack Skill Parameters, 17,384 Attack Arrow Parameters, 123,726 Effect Data, 395,636 Element Record, 79,816 Camera Rotation Item, 45,268 Guard Item, 97,818 Frame Item, 97,807 Element Parameters 246, 497,812 Extra Condition, 123,726 Effect Ray, 129,983 Effect Attachment                      | 8 to 304, 27 on average |
| 34     | 2932 to 3125   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,057       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters 246                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                       |
| 34     | 2932 to 3125   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,762,833   | 2,371 Animation, 1,474 Effect, 234 Buff Effect Row, 42 Slot Entry, 137 Package, 56 U32 List, 56 U64 List, 152 Animation Event, 8 List Pair, 4 List Group, 254 Mesh Part, 1,474 Effect Data, 568 Key Pair, 2,086 Branch, 22,842 Action, 15 List Entry, 14 List Weight, 1,474 Effect Ray, 1,459 Effect Attachment, 24,889 Branch Row, 4,933 Action Row A, 59,839 Action Row B, 22,842 Action Data, 22,842 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 34     | 2932 to 3125   | `pc_actionchartpackagepcraw.paac`                                 | 127,336,107 | 99,864 Condition Record, 315,448 Frame Event, 3,314 Element Group, 633,939 Condition Set, 1,001 Attack Fields, 72,520 Attack Skill Fields, 505 Attack Arrow Fields, 16,879 Attack Arrow Skill Fields, 89 Attack Catch Fields, 52 Attack Throw Fields, 123,090 Effect Fields, 205 Effect Ground Fields, 4,774 Switch Fields, 442 Switch Chain Fields, 17 Switch Target Fields, 57,585 Data Fields, 45 Camera Motion Fields, 843 Order Fields, 17 Name Fields, 44 Bubble Fields, 2,788 Value Fields, 12,492 Two Value Fields, 1,971 Name Data Fields, 1,095 Sword Trail Fields, 2,591 Mesh Fields, 663 Jump Fields, 1,022 Weapon Fields, 1,050 Weapon Mesh Fields, 30 Glitter Fields, 64 Sound Kill Fields, 7,091 Camera Fields, 66 Byte Fields, 69 Two Byte Fields, 330 Lua Event Fields, 969 Decal Fields, 585 Light Fields, 2,481 Cannon Predict Fields, 21 Wave Fields, 84 Model Animation Fields, 1,264 Client Attack Fields, 2 Grenade Path Fields, 440 Battle FX Fields, 9 Play Animation Fields, 97,430 Element, 109,398 U16 List, 385,852 Wide List, 90,994 Attack Parameters, 89,399 Attack Skill Parameters, 17,384 Attack Arrow Parameters, 123,295 Effect Data, 393,282 Element Record, 79,176 Camera Rotation Item, 44,802 Guard Item, 97,441 Frame Item, 97,430 Element Parameters 246, 494,256 Extra Condition, 123,295 Effect Ray, 129,551 Effect Attachment                                           | 8 to 304, 27 on average |
| 33     | 2834 to 2923   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,058       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters 245                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                       |
| 33     | 2834 to 2923   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,585,334   | 2,370 Animation, 1,445 Effect, 232 Buff Effect Row, 42 Slot Entry, 136 Package, 56 U32 List, 56 U64 List, 140 Animation Event, 8 List Pair, 4 List Group, 254 Mesh Part, 1,445 Effect Data, 563 Key Pair, 2,080 Branch, 22,380 Action, 15 List Entry, 14 List Weight, 1,445 Effect Ray, 1,430 Effect Attachment, 24,259 Branch Row, 4,597 Action Row A, 58,576 Action Row B, 22,380 Action Data, 22,380 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 33     | 2919           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 7,507,495   | 2,421 Animation, 1,444 Effect, 232 Buff Effect Row, 42 Slot Entry, 136 Package, 57 U32 List, 57 U64 List, 109 Animation Event, 10 List Pair, 5 List Group, 262 Mesh Part, 1,444 Effect Data, 813 Key Pair, 1,956 Branch, 21,351 Action, 17 List Entry, 15 List Weight, 1,444 Effect Ray, 1,429 Effect Attachment, 24,078 Branch Row, 10,159 Action Row A, 52,535 Action Row B, 21,351 Action Data, 21,351 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 22                      |
| 33     | 2834 to 2923   | `pc_actionchartpackagepcraw.paac`                                 | 124,886,403 | 96,858 Condition Record, 309,843 Frame Event, 3,311 Element Group, 609,605 Condition Set, 1,026 Attack Fields, 71,419 Attack Skill Fields, 509 Attack Arrow Fields, 16,338 Attack Arrow Skill Fields, 87 Attack Catch Fields, 50 Attack Throw Fields, 121,220 Effect Fields, 205 Effect Ground Fields, 4,748 Switch Fields, 431 Switch Chain Fields, 17 Switch Target Fields, 56,435 Data Fields, 45 Camera Motion Fields, 836 Order Fields, 17 Name Fields, 44 Bubble Fields, 2,746 Value Fields, 12,292 Two Value Fields, 1,966 Name Data Fields, 1,085 Sword Trail Fields, 2,548 Mesh Fields, 508 Jump Fields, 998 Weapon Fields, 1,024 Weapon Mesh Fields, 30 Glitter Fields, 64 Sound Kill Fields, 6,877 Camera Fields, 66 Byte Fields, 61 Two Byte Fields, 326 Lua Event Fields, 968 Decal Fields, 581 Light Fields, 2,371 Cannon Predict Fields, 20 Wave Fields, 72 Model Animation Fields, 1,238 Client Attack Fields, 2 Grenade Path Fields, 401 Battle FX Fields, 9 Play Animation Fields, 97,419 Element, 104,219 U16 List, 362,002 Wide List, 89,379 Attack Parameters 222, 87,757 Attack Skill Parameters, 16,847 Attack Arrow Parameters, 121,425 Effect Data, 379,320 Element Record, 77,720 Camera Rotation Item, 44,641 Guard Item, 97,430 Frame Item, 97,419 Element Parameters 245, 459,513 Extra Condition, 121,425 Effect Ray, 127,632 Effect Attachment                                         | 8 to 304, 27 on average |
| 32     | 2703 to 2825   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,058       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters 245                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                       |
| 32     | 2703 to 2825   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,813,278   | 2,361 Animation, 1,459 Effect, 230 Buff Effect Row, 42 Slot Entry, 161 Package, 56 U32 List, 56 U64 List, 137 Animation Event, 8 List Pair, 4 List Group, 249 Mesh Part, 1,459 Effect Data, 706 Key Pair, 2,250 Branch, 23,394 Action, 15 List Entry, 14 List Weight, 1,459 Effect Ray, 1,444 Effect Attachment, 25,702 Branch Row, 4,714 Action Row A, 60,011 Action Row B, 23,394 Action Data, 23,394 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 32     | 2703 to 2825   | `pc_actionchartpackagepcraw.paac`                                 | 124,858,974 | 97,810 Condition Record, 311,544 Frame Event, 3,333 Element Group, 597,856 Condition Set, 1,064 Attack Fields, 72,436 Attack Skill Fields, 514 Attack Arrow Fields, 16,670 Attack Arrow Skill Fields, 87 Attack Catch Fields, 50 Attack Throw Fields, 120,365 Effect Fields, 205 Effect Ground Fields, 5,020 Switch Fields, 481 Switch Chain Fields, 19 Switch Target Fields, 57,339 Data Fields, 45 Camera Motion Fields, 826 Order Fields, 19 Name Fields, 44 Bubble Fields, 2,767 Value Fields, 12,338 Two Value Fields, 1,994 Name Data Fields, 1,084 Sword Trail Fields, 2,572 Mesh Fields, 507 Jump Fields, 991 Weapon Fields, 1,016 Weapon Mesh Fields, 30 Glitter Fields, 64 Sound Kill Fields, 6,991 Camera Fields, 67 Byte Fields, 64 Two Byte Fields, 328 Lua Event Fields, 968 Decal Fields, 579 Light Fields, 2,131 Cannon Predict Fields, 20 Wave Fields, 70 Model Animation Fields, 1,241 Client Attack Fields, 2 Grenade Path Fields, 362 Battle FX Fields, 9 Play Animation Fields, 97,276 Element, 105,293 U16 List, 354,484 Wide List, 90,771 Attack Parameters 222, 89,106 Attack Skill Parameters, 17,184 Attack Arrow Parameters, 120,570 Effect Data, 365,689 Element Record, 76,980 Camera Rotation Item, 44,206 Guard Item, 97,287 Frame Item, 97,276 Element Parameters 245, 451,626 Extra Condition, 120,570 Effect Ray, 126,761 Effect Attachment                                         | 8 to 304, 27 on average |
| 31     | 2629 to 2695   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,058       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters 245                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                       |
| 31     | 2629 to 2695   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,881,978   | 2,353 Animation, 1,365 Effect, 229 Buff Effect Row, 42 Slot Entry, 167 Package, 55 U32 List, 55 U64 List, 132 Animation Event, 4 List Pair, 2 List Group, 242 Mesh Part, 1,365 Effect Data, 729 Key Pair, 2,200 Branch, 24,109 Action, 3 List Entry, 2 List Weight, 1,365 Effect Ray, 1,350 Effect Attachment, 24,752 Branch Row, 4,657 Action Row A, 60,268 Action Row B, 24,109 Action Data, 24,109 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 22                      |
| 31     | 2629 to 2695   | `pc_actionchartpackagepcraw.paac`                                 | 124,497,116 | 96,156 Condition Record, 309,144 Frame Event, 3,333 Element Group, 593,760 Condition Set, 1,164 Attack Fields, 71,719 Attack Skill Fields, 501 Attack Arrow Fields, 15,940 Attack Arrow Skill Fields, 86 Attack Catch Fields, 50 Attack Throw Fields, 121,467 Effect Fields, 204 Effect Ground Fields, 4,826 Switch Fields, 473 Switch Chain Fields, 15 Switch Target Fields, 56,224 Data Fields, 46 Camera Motion Fields, 823 Order Fields, 22 Name Fields, 44 Bubble Fields, 2,736 Value Fields, 12,102 Two Value Fields, 1,942 Name Data Fields, 1,178 Sword Trail Fields, 2,396 Mesh Fields, 475 Jump Fields, 927 Weapon Fields, 908 Weapon Mesh Fields, 30 Glitter Fields, 80 Sound Kill Fields, 6,780 Camera Fields, 66 Byte Fields, 63 Two Byte Fields, 326 Lua Event Fields, 978 Decal Fields, 585 Light Fields, 2,251 Cannon Predict Fields, 20 Wave Fields, 66 Model Animation Fields, 1,235 Client Attack Fields, 2 Grenade Path Fields, 217 Battle FX Fields, 9 Play Animation Fields, 98,538 Element, 103,874 U16 List, 350,906 Wide List, 89,410 Attack Parameters 222, 87,659 Attack Skill Parameters, 16,441 Attack Arrow Parameters 216, 121,671 Effect Data, 367,202 Element Record, 77,710 Camera Rotation Item, 44,782 Guard Item, 98,549 Frame Item, 98,538 Element Parameters 245, 446,990 Extra Condition, 121,671 Effect Ray, 127,733 Effect Attachment                                       | 8 to 304, 27 on average |
| 30     | 2612 to 2619   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,030       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters 245                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                       |
| 30     | 2612 to 2619   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,823,806   | 2,350 Animation, 1,317 Effect, 223 Buff Effect Row, 42 Slot Entry, 164 Package, 55 U32 List, 55 U64 List, 128 Animation Event, 4 List Pair, 2 List Group, 238 Mesh Part, 1,317 Effect Data, 714 Key Pair, 2,187 Branch, 23,957 Action, 3 List Entry, 2 List Weight, 1,317 Effect Ray, 1,302 Effect Attachment, 24,472 Branch Row, 4,657 Action Row A, 60,221 Action Row B, 23,957 Action Data, 23,957 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 22                      |
| 30     | 2612 to 2619   | `pc_actionchartpackagepcraw.paac`                                 | 122,408,066 | 95,797 Condition Record, 305,544 Frame Event, 3,321 Element Group, 577,935 Condition Set, 1,156 Attack Fields, 71,103 Attack Skill Fields, 501 Attack Arrow Fields, 15,865 Attack Arrow Skill Fields, 86 Attack Catch Fields, 50 Attack Throw Fields, 119,854 Effect Fields, 203 Effect Ground Fields, 4,700 Switch Fields, 464 Switch Chain Fields, 16 Switch Target Fields, 55,512 Data Fields, 46 Camera Motion Fields, 787 Order Fields, 22 Name Fields, 44 Bubble Fields, 2,679 Value Fields, 12,048 Two Value Fields, 1,919 Name Data Fields, 1,164 Sword Trail Fields, 2,343 Mesh Fields, 455 Jump Fields, 923 Weapon Fields, 907 Weapon Mesh Fields, 30 Glitter Fields, 80 Sound Kill Fields, 6,682 Camera Fields, 66 Byte Fields, 60 Two Byte Fields, 325 Lua Event Fields, 978 Decal Fields, 554 Light Fields, 2,251 Cannon Predict Fields, 20 Wave Fields, 64 Model Animation Fields, 1,193 Client Attack Fields, 2 Grenade Path Fields, 215 Battle FX Fields, 9 Play Animation Fields, 95,901 Element, 103,400 U16 List, 343,619 Wide List, 88,711 Attack Parameters 222, 86,968 Attack Skill Parameters, 16,366 Attack Arrow Parameters 216, 120,057 Effect Data, 352,526 Element Record, 75,065 Camera Rotation Item, 43,686 Guard Item, 95,901 Frame Item, 95,901 Element Parameters 245, 438,968 Extra Condition, 120,057 Effect Ray, 126,048 Effect Attachment                                       | 8 to 250, 27 on average |
| 29     | 2513 to 2606   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,030       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters 245                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                       |
| 29     | 2513 to 2606   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,822,138   | 2,350 Animation, 1,305 Effect, 223 Buff Effect Row, 42 Slot Entry, 164 Package, 55 U32 List, 55 U64 List, 128 Animation Event, 4 List Pair, 2 List Group, 238 Mesh Part, 1,305 Effect Data, 714 Key Pair, 2,184 Branch, 23,961 Action, 3 List Entry, 2 List Weight, 1,305 Effect Ray, 1,290 Effect Attachment, 24,449 Branch Row, 4,677 Action Row A, 60,226 Action Row B, 23,961 Action Data, 23,961 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 22                      |
| 29     | 2513 to 2606   | `pc_actionchartpackagepcraw.paac`                                 | 121,918,282 | 95,802 Condition Record, 304,676 Frame Event, 3,321 Element Group, 577,780 Condition Set, 1,156 Attack Fields, 71,249 Attack Skill Fields, 501 Attack Arrow Fields, 15,869 Attack Arrow Skill Fields, 86 Attack Catch Fields, 50 Attack Throw Fields, 119,167 Effect Fields, 203 Effect Ground Fields, 4,664 Switch Fields, 464 Switch Chain Fields, 15 Switch Target Fields, 55,382 Data Fields, 46 Camera Motion Fields, 789 Order Fields, 22 Name Fields, 44 Bubble Fields, 2,672 Value Fields, 12,011 Two Value Fields, 1,920 Name Data Fields, 1,164 Sword Trail Fields, 2,343 Mesh Fields, 452 Jump Fields, 923 Weapon Fields, 909 Weapon Mesh Fields, 30 Glitter Fields, 80 Sound Kill Fields, 6,590 Camera Fields, 66 Byte Fields, 60 Two Byte Fields, 325 Lua Event Fields, 978 Decal Fields, 549 Light Fields, 2,251 Cannon Predict Fields, 20 Wave Fields, 64 Model Animation Fields, 1,173 Client Attack Fields, 2 Grenade Path Fields, 210 Battle FX Fields, 9 Play Animation Fields, 95,928 Element, 103,357 U16 List, 343,448 Wide List, 88,861 Attack Parameters 222, 87,118 Attack Skill Parameters, 16,370 Attack Arrow Parameters 216, 119,370 Effect Data, 352,190 Element Record, 75,044 Camera Rotation Item, 43,732 Guard Item, 95,928 Frame Item, 95,928 Element Parameters 245, 438,927 Extra Condition, 119,370 Effect Ray, 125,091 Effect Attachment                                       | 8 to 266, 27 on average |
| 28     | 2507 to 2510   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,990       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Frame Item, 10 Element Parameters 245                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                       |
| 28     | 2507 to 2510   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,902,314   | 2,349 Animation, 1,283 Effect, 221 Buff Effect Row, 42 Slot Entry, 165 Package, 55 U32 List, 55 U64 List, 113 Animation Event, 4 List Pair, 2 List Group, 238 Mesh Part, 1,283 Effect Data, 713 Key Pair, 2,180 Branch, 24,042 Action, 3 List Entry, 2 List Weight, 1,283 Effect Ray, 1,268 Effect Attachment, 24,372 Branch Row, 5,078 Action Row A, 62,119 Action Row B, 24,042 Action Data, 24,042 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 22                      |
| 28     | 2507 to 2510   | `pc_actionchartpackagepcraw.paac`                                 | 135,721,444 | 96,454 Condition Record, 344,787 Frame Event, 3,321 Element Group, 605,781 Condition Set, 1,142 Attack Fields, 108,785 Attack Skill Fields, 496 Attack Arrow Fields, 19,557 Attack Arrow Skill Fields, 87 Attack Catch Fields, 48 Attack Throw Fields, 117,100 Effect Fields, 203 Effect Ground Fields, 4,410 Switch Fields, 470 Switch Chain Fields, 15 Switch Target Fields, 56,967 Data Fields, 50 Camera Motion Fields, 759 Order Fields, 21 Name Fields, 44 Bubble Fields, 2,635 Value Fields, 12,002 Two Value Fields, 1,903 Name Data Fields, 1,150 Sword Trail Fields, 2,339 Mesh Fields, 438 Jump Fields, 912 Weapon Fields, 858 Weapon Mesh Fields, 26 Glitter Fields, 76 Sound Kill Fields, 6,498 Camera Fields, 65 Byte Fields, 54 Two Byte Fields, 325 Lua Event Fields, 964 Decal Fields, 535 Light Fields, 2,251 Cannon Predict Fields, 20 Wave Fields, 63 Model Animation Fields, 1,142 Client Attack Fields, 2 Grenade Path Fields, 195 Battle FX Fields, 9 Play Animation Fields, 95,986 Element, 106,635 U16 List, 369,764 Wide List, 130,067 Attack Parameters 222, 128,342 Attack Skill Parameters, 20,053 Attack Arrow Parameters 216, 117,303 Effect Data, 351,068 Element Record, 74,500 Camera Rotation Item, 95,986 Frame Item, 95,986 Element Parameters 245, 472,465 Extra Condition, 117,303 Effect Ray, 122,863 Effect Attachment                                                       | 8 to 250, 27 on average |
| 27     | 2492 to 2503   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,840       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 245                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 27     | 2492 to 2503   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,901,586   | 2,349 Animation, 1,283 Effect, 221 Buff Effect Row, 42 Slot Entry, 165 Package, 55 U32 List, 55 U64 List, 113 Animation Event, 4 List Pair, 2 List Group, 238 Mesh Part, 1,283 Effect Data, 713 Key Pair, 2,180 Branch, 24,042 Action, 3 List Entry, 2 List Weight, 1,283 Effect Ray, 1,268 Effect Attachment, 24,372 Branch Row, 5,078 Action Row A, 62,119 Action Row B, 24,042 Action Data, 24,042 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 22                      |
| 27     | 2492 to 2503   | `pc_actionchartpackagepcraw.paac`                                 | 134,273,391 | 96,438 Condition Record, 344,807 Frame Event, 3,321 Element Group, 605,657 Condition Set, 1,142 Attack Fields, 108,785 Attack Skill Fields, 496 Attack Arrow Fields, 19,557 Attack Arrow Skill Fields, 87 Attack Catch Fields, 48 Attack Throw Fields, 117,095 Effect Fields, 203 Effect Ground Fields, 4,434 Switch Fields, 471 Switch Chain Fields, 15 Switch Target Fields, 56,967 Data Fields, 50 Camera Motion Fields, 759 Order Fields, 21 Name Fields, 44 Bubble Fields, 2,635 Value Fields, 12,002 Two Value Fields, 1,903 Name Data Fields, 1,150 Sword Trail Fields, 2,339 Mesh Fields, 438 Jump Fields, 912 Weapon Fields, 858 Weapon Mesh Fields, 26 Glitter Fields, 76 Sound Kill Fields, 6,498 Camera Fields, 65 Byte Fields, 54 Two Byte Fields, 325 Lua Event Fields, 964 Decal Fields, 535 Light Fields, 2,251 Cannon Predict Fields, 20 Wave Fields, 63 Model Animation Fields, 1,142 Client Attack Fields, 2 Grenade Path Fields, 195 Battle FX Fields, 9 Play Animation Fields, 95,972 Element, 106,621 U16 List, 369,753 Wide List, 130,067 Attack Parameters 222, 128,342 Attack Skill Parameters, 20,053 Attack Arrow Parameters 216, 117,298 Effect Data, 350,953 Element Record, 74,486 Camera Rotation Item, 95,972 Element Parameters 245, 472,448 Extra Condition, 117,298 Effect Ray, 122,858 Effect Attachment                                                                          | 8 to 250, 27 on average |
| 26     | 2407 to 2487   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,830       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 246                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 26     | 2407 to 2487   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,872,189   | 2,312 Animation, 1,281 Effect, 221 Buff Effect Row, 42 Slot Entry, 164 Package, 55 U32 List, 55 U64 List, 111 Animation Event, 4 List Pair, 2 List Group, 235 Mesh Part, 1,281 Effect Data, 713 Key Pair, 2,177 Branch, 23,994 Action, 3 List Entry, 2 List Weight, 1,281 Effect Ray, 1,266 Effect Attachment, 24,360 Branch Row, 5,078 Action Row A, 61,903 Action Row B, 23,994 Action Data, 23,994 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 22                      |
| 26     | 2407 to 2487   | `pc_actionchartpackagepcraw.paac`                                 | 133,285,506 | 96,366 Condition Record, 343,926 Frame Event, 3,320 Element Group, 604,920 Condition Set, 1,142 Attack Fields, 108,718 Attack Skill Fields, 496 Attack Arrow Fields, 19,555 Attack Arrow Skill Fields, 87 Attack Catch Fields, 48 Attack Throw Fields, 116,636 Effect Fields, 203 Effect Ground Fields, 4,390 Switch Fields, 465 Switch Chain Fields, 16 Switch Target Fields, 56,745 Data Fields, 50 Camera Motion Fields, 757 Order Fields, 21 Name Fields, 44 Bubble Fields, 2,623 Value Fields, 12,011 Two Value Fields, 1,900 Name Data Fields, 1,127 Sword Trail Fields, 2,325 Mesh Fields, 437 Jump Fields, 912 Weapon Fields, 858 Weapon Mesh Fields, 26 Glitter Fields, 76 Sound Kill Fields, 6,489 Camera Fields, 65 Byte Fields, 54 Two Byte Fields, 325 Lua Event Fields, 958 Decal Fields, 532 Light Fields, 2,251 Cannon Predict Fields, 20 Wave Fields, 63 Model Animation Fields, 1,142 Client Attack Fields, 2 Grenade Path Fields, 177 Battle FX Fields, 9 Play Animation Fields, 95,813 Element, 106,544 U16 List, 369,581 Wide List, 129,998 Attack Parameters 222, 128,273 Attack Skill Parameters, 20,051 Attack Arrow Parameters 216, 116,839 Effect Data, 350,408 Element Record, 95,813 Element Parameters 246, 472,243 Extra Condition, 116,839 Effect Ray, 122,363 Effect Attachment                                                                                                       | 8 to 250, 27 on average |
| 25     | 2378 to 2401   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,830       | 2 Animation, 42 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 246                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 25     | 2378 to 2401   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,857,509   | 2,310 Animation, 1,275 Effect, 220 Buff Effect Row, 42 Slot Entry, 164 Package, 55 U32 List, 55 U64 List, 109 Animation Event, 4 List Pair, 2 List Group, 234 Mesh Part, 1,275 Effect Data, 713 Key Pair, 2,175 Branch, 23,989 Action, 3 List Entry, 2 List Weight, 1,275 Effect Ray, 1,260 Effect Attachment, 24,106 Branch Row, 5,099 Action Row A, 61,768 Action Row B, 23,989 Action Data, 23,989 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 22                      |
| 25     | 2378 to 2401   | `pc_actionchartpackagepcraw.paac`                                 | 133,410,461 | 96,112 Condition Record, 343,645 Frame Event, 3,306 Element Group, 600,932 Condition Set, 1,144 Attack Fields, 109,698 Attack Skill Fields, 520 Attack Arrow Fields, 19,595 Attack Arrow Skill Fields, 87 Attack Catch Fields, 48 Attack Throw Fields, 117,348 Effect Fields, 203 Effect Ground Fields, 4,394 Switch Fields, 447 Switch Chain Fields, 15 Switch Target Fields, 55,781 Data Fields, 52 Camera Motion Fields, 771 Order Fields, 20 Name Fields, 44 Bubble Fields, 2,495 Value Fields, 11,917 Two Value Fields, 1,889 Name Data Fields, 1,156 Sword Trail Fields, 2,316 Mesh Fields, 434 Jump Fields, 914 Weapon Fields, 858 Weapon Mesh Fields, 26 Glitter Fields, 76 Sound Kill Fields, 5,642 Camera Fields, 65 Byte Fields, 54 Two Byte Fields, 325 Lua Event Fields, 982 Decal Fields, 531 Light Fields, 2,251 Cannon Predict Fields, 18 Wave Fields, 63 Model Animation Fields, 1,137 Client Attack Fields, 2 Grenade Path Fields, 145 Battle FX Fields, 9 Play Animation Fields, 95,096 Element, 107,278 U16 List, 371,404 Wide List, 131,044 Attack Parameters 222, 129,293 Attack Skill Parameters, 20,115 Attack Arrow Parameters 216, 117,551 Effect Data, 345,920 Element Record, 95,096 Element Parameters 246, 474,112 Extra Condition, 117,551 Effect Ray, 123,050 Effect Attachment                                                                                                       | 8 to 250, 28 on average |
| 24     | 2372           | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,820       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 246                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 24     | 2372           | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,769,151   | 2,274 Animation, 1,268 Effect, 219 Buff Effect Row, 32 Slot Entry, 164 Package, 55 U32 List, 55 U64 List, 106 Animation Event, 4 List Pair, 2 List Group, 232 Mesh Part, 1,268 Effect Data, 722 Key Pair, 2,181 Branch, 23,774 Action, 3 List Entry, 2 List Weight, 1,268 Effect Ray, 1,253 Effect Attachment, 23,438 Branch Row, 5,099 Action Row A, 61,382 Action Row B, 23,774 Action Data, 23,774 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 22                      |
| 24     | 2372           | `pc_actionchartpackagepcraw.paac`                                 | 132,139,121 | 95,230 Condition Record, 340,014 Frame Event, 3,305 Element Group, 595,162 Condition Set, 1,131 Attack Fields, 108,686 Attack Skill Fields, 520 Attack Arrow Fields, 19,312 Attack Arrow Skill Fields, 85 Attack Catch Fields, 46 Attack Throw Fields, 116,299 Effect Fields, 203 Effect Ground Fields, 4,280 Switch Fields, 438 Switch Chain Fields, 16 Switch Target Fields, 55,302 Data Fields, 53 Camera Motion Fields, 773 Order Fields, 20 Name Fields, 44 Bubble Fields, 2,473 Value Fields, 11,854 Two Value Fields, 1,903 Name Data Fields, 1,156 Sword Trail Fields, 2,245 Mesh Fields, 418 Jump Fields, 904 Weapon Fields, 846 Weapon Mesh Fields, 26 Glitter Fields, 75 Sound Kill Fields, 5,571 Camera Fields, 69 Byte Fields, 54 Two Byte Fields, 320 Lua Event Fields, 982 Decal Fields, 530 Light Fields, 1,891 Cannon Predict Fields, 23 Wave Fields, 63 Model Animation Fields, 1,122 Client Attack Fields, 2 Grenade Path Fields, 102 Battle FX Fields, 9 Play Animation Fields, 94,562 Element, 106,139 U16 List, 367,138 Wide List, 129,734 Attack Parameters 222, 127,998 Attack Skill Parameters, 19,832 Attack Arrow Parameters 216, 116,502 Effect Data, 343,917 Element Record, 94,562 Element Parameters 246, 467,717 Extra Condition, 116,502 Effect Ray, 121,844 Effect Attachment                                                                                                       | 8 to 250, 28 on average |
| 23     | 1991 to 2358   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,780       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1                       |
| 23     | 1991 to 2358   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 7,616,119   | 2,274 Animation, 1,266 Effect, 219 Buff Effect Row, 32 Slot Entry, 164 Package, 55 U32 List, 55 U64 List, 106 Animation Event, 4 List Pair, 2 List Group, 232 Mesh Part, 1,266 Effect Data, 722 Key Pair, 2,181 Branch, 23,146 Action, 3 List Entry, 2 List Weight, 1,266 Effect Ray, 1,251 Effect Attachment, 23,434 Branch Row, 5,099 Action Row A, 60,120 Action Row B, 23,146 Action Data, 23,146 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 22                      |
| 23     | 2335           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 7,331,550   | 2,316 Animation, 1,239 Effect, 219 Buff Effect Row, 32 Slot Entry, 163 Package, 56 U32 List, 56 U64 List, 79 Animation Event, 6 List Pair, 3 List Group, 237 Mesh Part, 1,239 Effect Data, 1,077 Key Pair, 2,035 Branch, 21,849 Action, 5 List Entry, 3 List Weight, 1,239 Effect Ray, 1,224 Effect Attachment, 23,594 Branch Row, 10,096 Action Row A, 51,916 Action Row B, 21,849 Action Data, 21,849 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 22                      |
| 23     | 1991 to 2358   | `pc_actionchartpackagepcraw.paac`                                 | 131,333,188 | 94,817 Condition Record, 339,161 Frame Event, 3,305 Element Group, 593,796 Condition Set, 1,131 Attack Fields, 108,755 Attack Skill Fields, 520 Attack Arrow Fields, 19,196 Attack Arrow Skill Fields, 85 Attack Catch Fields, 46 Attack Throw Fields, 115,680 Effect Fields, 203 Effect Ground Fields, 4,301 Switch Fields, 436 Switch Chain Fields, 16 Switch Target Fields, 55,237 Data Fields, 53 Camera Motion Fields, 773 Order Fields, 20 Name Fields, 44 Bubble Fields, 2,459 Value Fields, 11,778 Two Value Fields, 1,904 Name Data Fields, 1,156 Sword Trail Fields, 2,238 Mesh Fields, 418 Jump Fields, 904 Weapon Fields, 845 Weapon Mesh Fields, 26 Glitter Fields, 75 Sound Kill Fields, 5,552 Camera Fields, 69 Byte Fields, 54 Two Byte Fields, 320 Lua Event Fields, 975 Decal Fields, 530 Light Fields, 1,891 Cannon Predict Fields, 20 Wave Fields, 63 Model Animation Fields, 1,123 Client Attack Fields, 2 Grenade Path Fields, 86 Battle FX Fields, 9 Play Animation Fields, 94,069 Element, 105,744 U16 List, 366,879 Wide List, 129,687 Attack Parameters 222, 127,951 Attack Skill Parameters, 19,716 Attack Arrow Parameters 216, 115,883 Effect Data, 342,876 Element Record, 94,069 Element Parameters, 466,081 Extra Condition, 115,883 Effect Ray, 121,191 Effect Attachment                                                                                                            | 8 to 250, 28 on average |
| 22     | 1985           | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,780       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1                       |
| 22     | 1985           | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,891,024   | 1,946 Animation, 933 Effect, 206 Buff Effect Row, 32 Slot Entry, 155 Package, 54 U32 List, 54 U64 List, 95 Animation Event, 4 List Pair, 2 List Group, 122 Mesh Part, 933 Effect Data, 678 Key Pair, 2,058 Branch, 21,901 Action, 3 List Entry, 2 List Weight, 933 Effect Ray, 918 Effect Attachment, 20,928 Branch Row, 4,987 Action Row A, 56,278 Action Row B, 21,901 Action Data, 21,901 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 22     | 1985           | `pc_actionchartpackagepcraw.paac`                                 | 126,915,395 | 90,687 Condition Record, 317,655 Frame Event, 2,031 Element Group, 590,059 Condition Set, 1,222 Attack Fields, 107,284 Attack Skill Fields, 664 Attack Arrow Fields, 19,916 Attack Arrow Skill Fields, 93 Attack Catch Fields, 46 Attack Throw Fields, 99,715 Effect Fields, 202 Effect Ground Fields, 3,292 Switch Fields, 506 Switch Chain Fields, 18 Switch Target Fields, 54,111 Data Fields, 51 Camera Motion Fields, 560 Order Fields, 21 Name Fields, 43 Bubble Fields, 2,176 Value Fields, 10,960 Two Value Fields, 1,819 Name Data Fields, 1,175 Sword Trail Fields, 1,694 Mesh Fields, 393 Jump Fields, 871 Weapon Fields, 795 Weapon Mesh Fields, 27 Glitter Fields, 81 Sound Kill Fields, 4,846 Camera Fields, 70 Byte Fields, 56 Two Byte Fields, 311 Lua Event Fields, 974 Decal Fields, 507 Light Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 54 Model Animation Fields, 1,026 Client Attack Fields, 2 Grenade Path Fields, 85 Battle FX Fields, 9 Play Animation Fields, 94,298 Element, 100,637 U16 List, 369,730 Wide List, 129,179 Attack Parameters 222, 127,200 Attack Skill Parameters 40, 20,580 Attack Arrow Parameters 216, 99,917 Effect Data, 332,853 Element Record, 94,298 Element Parameters, 464,670 Extra Condition, 99,917 Effect Ray, 103,125 Effect Attachment                                                                                                            | 8 to 268, 28 on average |
| 21     | 1937 to 1980   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,780       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1                       |
| 21     | 1937 to 1980   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,891,000   | 1,946 Animation, 933 Effect, 206 Buff Effect Row, 32 Slot Entry, 155 Package, 54 U32 List, 54 U64 List, 95 Animation Event, 4 List Pair, 2 List Group, 122 Mesh Part, 933 Effect Data, 678 Key Pair, 2,058 Branch, 21,901 Action, 3 List Entry, 2 List Weight, 933 Effect Ray, 918 Effect Attachment, 20,928 Branch Row, 4,987 Action Row A, 56,278 Action Row B, 21,901 Action Data, 21,901 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 21     | 1937 to 1980   | `pc_actionchartpackagepcraw.paac`                                 | 126,901,730 | 90,672 Condition Record, 317,582 Frame Event, 2,031 Element Group, 589,998 Condition Set, 1,222 Attack Fields, 107,274 Attack Skill Fields, 664 Attack Arrow Fields, 19,916 Attack Arrow Skill Fields, 93 Attack Catch Fields, 46 Attack Throw Fields, 99,703 Effect Fields, 202 Effect Ground Fields, 3,265 Switch Fields, 497 Switch Chain Fields, 18 Switch Target Fields, 54,186 Data Fields, 51 Camera Motion Fields, 560 Order Fields, 21 Name Fields, 43 Bubble Fields, 2,174 Value Fields, 10,960 Two Value Fields, 1,819 Name Data Fields, 1,175 Sword Trail Fields, 1,692 Mesh Fields, 392 Jump Fields, 871 Weapon Fields, 795 Weapon Mesh Fields, 27 Glitter Fields, 4,842 Camera Fields, 70 Byte Fields, 56 Two Byte Fields, 311 Lua Event Fields, 974 Decal Fields, 507 Light Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 54 Model Animation Fields, 1,026 Client Attack Fields, 2 Grenade Path Fields, 85 Battle FX Fields, 9 Play Animation Fields, 94,291 Element, 100,627 U16 List, 369,683 Wide List, 129,169 Attack Parameters 222, 127,190 Attack Skill Parameters 40, 20,580 Attack Arrow Parameters 216, 99,905 Effect Data, 332,826 Element Record, 94,291 Element Parameters, 464,603 Extra Condition, 99,905 Effect Ray, 103,113 Effect Attachment                                                                                                                                  | 8 to 268, 28 on average |
| 20     | 1933           | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,780       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1                       |
| 20     | 1933           | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,693,806   | 1,933 Animation, 920 Effect, 205 Buff Effect Row, 32 Slot Entry, 132 Package, 54 U32 List, 54 U64 List, 92 Animation Event, 4 List Pair, 2 List Group, 122 Mesh Part, 920 Effect Data, 596 Key Pair, 1,944 Branch, 21,011 Action, 3 List Entry, 2 List Weight, 920 Effect Ray, 905 Effect Attachment, 19,541 Branch Row, 4,987 Action Row A, 55,020 Action Row B, 21,011 Action Data, 21,011 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 20     | 1933           | `pc_actionchartpackagepcraw.paac`                                 | 124,550,530 | 88,863 Condition Record, 312,410 Frame Event, 1,981 Element Group, 578,772 Condition Set, 1,216 Attack Fields, 105,689 Attack Skill Fields, 661 Attack Arrow Fields, 19,890 Attack Arrow Skill Fields, 92 Attack Catch Fields, 45 Attack Throw Fields, 97,647 Effect Fields, 202 Effect Ground Fields, 3,261 Switch Fields, 507 Switch Chain Fields, 17 Switch Target Fields, 53,435 Data Fields, 51 Camera Motion Fields, 554 Name Fields, 43 Bubble Fields, 2,133 Value Fields, 10,640 Two Value Fields, 1,787 Name Data Fields, 1,161 Sword Trail Fields, 1,576 Mesh Fields, 378 Jump Fields, 867 Weapon Fields, 788 Weapon Mesh Fields, 27 Glitter Fields, 4,720 Camera Fields, 70 Byte Fields, 55 Two Byte Fields, 297 Lua Event Fields, 973 Decal Fields, 502 Light Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 48 Model Animation Fields, 1,008 Client Attack Fields, 2 Grenade Path Fields, 85 Battle FX Fields, 9 Play Animation Fields, 91,679 Element, 98,853 U16 List, 363,074 Wide List, 127,548 Attack Parameters 222, 125,579 Attack Skill Parameters 40, 20,551 Attack Arrow Parameters 216, 97,849 Effect Data, 324,664 Element Record, 91,679 Element Parameters, 456,493 Extra Condition, 97,849 Effect Ray, 100,883 Effect Attachment                                                                                                                                                    | 8 to 250, 28 on average |
| 19     | 1818 to 1927   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,820       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1                       |
| 19     | 1818 to 1927   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,640,619   | 1,926 Animation, 920 Effect, 205 Buff Effect Row, 32 Slot Entry, 128 Package, 54 U32 List, 54 U64 List, 92 Animation Event, 4 List Pair, 2 List Group, 122 Mesh Part, 920 Effect Data, 561 Key Pair, 1,920 Branch, 20,831 Action, 3 List Entry, 2 List Weight, 920 Effect Ray, 905 Effect Attachment, 19,226 Branch Row, 4,987 Action Row A, 54,523 Action Row B, 20,831 Action Data, 20,831 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 19     | 1818 to 1927   | `pc_actionchartpackagepcraw.paac`                                 | 124,554,281 | 88,715 Condition Record, 311,536 Frame Event, 1,873 Element Group, 577,888 Condition Set, 1,216 Attack Fields, 105,248 Attack Skill Fields, 661 Attack Arrow Fields, 19,890 Attack Arrow Skill Fields, 92 Attack Catch Fields, 45 Attack Throw Fields, 97,369 Effect Fields, 202 Effect Ground Fields, 3,232 Switch Fields, 499 Switch Chain Fields, 18 Switch Target Fields, 53,403 Data Fields, 51 Camera Motion Fields, 553 Name Fields, 43 Bubble Fields, 2,129 Value Fields, 10,607 Two Value Fields, 1,781 Name Data Fields, 1,161 Sword Trail Fields, 1,565 Mesh Fields, 372 Jump Fields, 867 Weapon Fields, 788 Weapon Mesh Fields, 27 Glitter Fields, 4,695 Camera Fields, 70 Byte Fields, 55 Two Byte Fields, 297 Lua Event Fields, 972 Decal Fields, 502 Light Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 48 Model Animation Fields, 1,008 Client Attack Fields, 2 Grenade Path Fields, 85 Battle FX Fields, 9 Play Animation Fields, 91,306 Element, 98,708 U16 List, 362,695 Wide List, 127,107 Attack Parameters 222, 125,138 Attack Skill Parameters 40, 20,551 Attack Arrow Parameters 216, 97,571 Effect Data, 324,360 Element Record, 91,306 Element Parameters, 456,028 Extra Condition, 97,571 Effect Ray, 100,584 Effect Attachment                                                                                                                                                    | 8 to 250, 28 on average |
| 18     | 1754 to 1804   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,810       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1                       |
| 18     | 1754 to 1804   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,534,447   | 1,882 Animation, 900 Effect, 195 Buff Effect Row, 32 Slot Entry, 128 Package, 54 U32 List, 54 U64 List, 91 Animation Event, 4 List Pair, 2 List Group, 120 Mesh Part, 900 Effect Data, 558 Key Pair, 1,913 Branch, 20,199 Action, 3 List Entry, 2 List Weight, 900 Effect Ray, 885 Effect Attachment, 19,155 Branch Row, 5,172 Action Row A, 53,320 Action Row B, 20,199 Action Data, 20,199 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 18     | 1784           | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 6,239,372   | 1,919 Animation, 885 Effect, 195 Buff Effect Row, 32 Slot Entry, 127 Package, 55 U32 List, 55 U64 List, 64 Animation Event, 6 List Pair, 3 List Group, 129 Mesh Part, 885 Effect Data, 776 Key Pair, 1,742 Branch, 18,925 Action, 5 List Entry, 3 List Weight, 885 Effect Ray, 870 Effect Attachment, 18,794 Branch Row, 10,935 Action Row A, 45,362 Action Row B, 18,925 Action Data, 18,925 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 22                      |
| 18     | 1754 to 1804   | `pc_actionchartpackagepcraw.paac`                                 | 127,578,397 | 87,907 Condition Record, 301,933 Frame Event, 597 Element Group, 559,668 Condition Set, 1,063 Attack Fields, 100,651 Attack Skill Fields, 686 Attack Arrow Fields, 20,058 Attack Arrow Skill Fields, 88 Attack Catch Fields, 42 Attack Throw Fields, 93,867 Effect Fields, 199 Effect Ground Fields, 3,165 Switch Fields, 502 Switch Chain Fields, 17 Switch Target Fields, 52,795 Data Fields, 26 Camera Motion Fields, 535 Name Fields, 43 Bubble Fields, 2,048 Value Fields, 10,416 Two Value Fields, 1,732 Name Data Fields, 1,146 Sword Trail Fields, 1,468 Mesh Fields, 356 Jump Fields, 776 Weapon Fields, 771 Weapon Mesh Fields, 27 Glitter Fields, 4,506 Camera Fields, 69 Byte Fields, 55 Two Byte Fields, 292 Lua Event Fields, 962 Decal Fields, 486 Light Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 48 Model Animation Fields, 974 Client Attack Fields, 2 Grenade Path Fields, 85 Battle FX Fields, 9 Play Animation Fields, 80,778 Element, 97,871 U16 List, 351,095 Wide List, 122,546 Attack Parameters 222, 120,709 Attack Skill Parameters 40, 20,744 Attack Arrow Parameters 216, 94,066 Effect Data, 313,266 Element Record, 80,778 Element Parameters, 444,436 Extra Condition, 94,066 Effect Ray, 96,956 Effect Attachment                                                                                                                                                         | 8 to 256, 28 on average |
| 17     | 1674 to 1749   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,810       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1                       |
| 17     | 1674 to 1749   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,344,740   | 1,821 Animation, 876 Effect, 194 Buff Effect Row, 32 Slot Entry, 127 Package, 50 U32 List, 50 U64 List, 89 Animation Event, 4 List Pair, 2 List Group, 117 Mesh Part, 876 Effect Data, 552 Key Pair, 1,847 Branch, 19,817 Action, 3 List Entry, 2 List Weight, 876 Effect Ray, 861 Effect Attachment, 18,923 Branch Row, 4,652 Action Row A, 49,863 Action Row B, 19,817 Action Data, 19,817 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 17     | 1674 to 1749   | `pc_actionchartpackagepcraw.paac`                                 | 122,083,103 | 87,089 Condition Record, 291,716 Frame Event, 583 Element Group, 542,287 Condition Set, 1,073 Attack Fields, 96,136 Attack Skill Fields, 666 Attack Arrow Fields, 19,909 Attack Arrow Skill Fields, 73 Attack Catch Fields, 41 Attack Throw Fields, 89,709 Effect Fields, 199 Effect Ground Fields, 3,100 Switch Fields, 492 Switch Chain Fields, 18 Switch Target Fields, 52,142 Data Fields, 26 Camera Motion Fields, 518 Name Fields, 43 Bubble Fields, 1,963 Value Fields, 10,285 Two Value Fields, 1,695 Name Data Fields, 1,131 Sword Trail Fields, 1,427 Mesh Fields, 336 Jump Fields, 758 Weapon Fields, 749 Weapon Mesh Fields, 27 Glitter Fields, 4,385 Camera Fields, 68 Byte Fields, 54 Two Byte Fields, 285 Lua Event Fields, 850 Decal Fields, 484 Light Fields, 1,808 Cannon Predict Fields, 11 Wave Fields, 48 Model Animation Fields, 975 Client Attack Fields, 2 Grenade Path Fields, 85 Battle FX Fields, 74,845 Element, 97,353 U16 List, 342,570 Wide List, 117,857 Attack Parameters 222, 116,045 Attack Skill Parameters 40, 20,575 Attack Arrow Parameters 216, 89,908 Effect Data, 302,242 Element Record, 74,845 Element Parameters, 438,442 Extra Condition, 89,908 Effect Ray, 92,792 Effect Attachment                                                                                                                                                                                   | 8 to 256, 28 on average |
| 16     | 1565 to 1668   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,770       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1                       |
| 16     | 1565 to 1668   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,218,749   | 1,814 Animation, 808 Effect, 184 Buff Effect Row, 32 Slot Entry, 117 Package, 50 U32 List, 50 U64 List, 87 Animation Event, 4 List Pair, 2 List Group, 116 Mesh Part, 808 Effect Data, 511 Key Pair, 1,771 Branch, 19,440 Action, 3 List Entry, 2 List Weight, 808 Effect Ray, 793 Effect Attachment, 18,015 Branch Row, 4,606 Action Row A, 49,220 Action Row B, 19,440 Action Data, 19,440 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 16     | 1565 to 1668   | `pc_actionchartpackagepcraw.paac`                                 | 119,246,014 | 86,344 Condition Record, 290,452 Frame Event, 535 Element Group, 531,755 Condition Set, 1,071 Attack Fields, 96,075 Attack Skill Fields, 667 Attack Arrow Fields, 19,735 Attack Arrow Skill Fields, 73 Attack Catch Fields, 41 Attack Throw Fields, 89,245 Effect Fields, 199 Effect Ground Fields, 3,033 Switch Fields, 490 Switch Chain Fields, 18 Switch Target Fields, 51,814 Data Fields, 26 Camera Motion Fields, 529 Name Fields, 43 Bubble Fields, 1,960 Value Fields, 10,259 Two Value Fields, 1,677 Name Data Fields, 1,133 Sword Trail Fields, 1,414 Mesh Fields, 324 Jump Fields, 756 Weapon Fields, 747 Weapon Mesh Fields, 27 Glitter Fields, 4,373 Camera Fields, 68 Byte Fields, 49 Two Byte Fields, 283 Lua Event Fields, 850 Decal Fields, 484 Light Fields, 1,727 Cannon Predict Fields, 11 Wave Fields, 48 Model Animation Fields, 973 Client Attack Fields, 2 Grenade Path Fields, 85 Battle FX Fields, 71,439 Element, 96,532 U16 List, 339,671 Wide List, 115,810 Attack Skill Parameters 40, 20,402 Attack Arrow Parameters 216, 89,444 Effect Data, 292,976 Element Record, 71,439 Element Parameters, 435,396 Extra Condition, 89,444 Effect Ray, 92,330 Effect Attachment                                                                                                                                                                                                                  | 8 to 256, 28 on average |
| 15     | 1519 to 1559   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,660       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 330                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 15     | 1519 to 1559   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,952,571   | 1,805 Animation, 684 Effect, 172 Buff Effect Row, 32 Slot Entry, 114 Package, 50 U32 List, 50 U64 List, 83 Animation Event, 4 List Pair, 2 List Group, 115 Mesh Part, 684 Effect Data, 481 Key Pair, 1,749 Branch, 18,951 Action, 3 List Entry, 2 List Weight, 669 Effect Attachment, 17,026 Branch Row, 4,378 Action Row A, 47,884 Action Row B, 18,951 Action Data, 18,951 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 15     | 1519 to 1559   | `pc_actionchartpackagepcraw.paac`                                 | 111,945,596 | 82,304 Condition Record, 274,199 Frame Event, 885 Element Group, 501,379 Condition Set, 1,052 Attack Fields, 88,444 Attack Skill Fields, 633 Attack Arrow Fields, 18,989 Attack Arrow Skill Fields, 64 Attack Catch Fields, 36 Attack Throw Fields, 84,934 Effect Fields, 194 Effect Ground Fields, 2,848 Switch Fields, 384 Switch Chain Fields, 18 Switch Target Fields, 50,053 Data Fields, 26 Camera Motion Fields, 442 Name Fields, 43 Bubble Fields, 1,849 Value Fields, 10,002 Two Value Fields, 1,585 Name Data Fields, 1,133 Sword Trail Fields, 1,241 Mesh Fields, 295 Jump Fields, 731 Weapon Fields, 671 Weapon Mesh Fields, 27 Glitter Fields, 4,005 Camera Fields, 61 Byte Fields, 43 Two Byte Fields, 283 Lua Event Fields, 841 Decal Fields, 483 Light Fields, 1,616 Cannon Predict Fields, 11 Wave Fields, 45 Model Animation Fields, 922 Client Attack Fields, 2 Grenade Path Fields, 55 Battle FX Fields, 70,477 Element, 91,773 U16 List, 319,219 Wide List, 107,433 Attack Skill Parameters 40, 85,128 Effect Data, 275,567 Element Record, 70,477 Element Parameters 330, 411,399 Extra Condition, 87,537 Effect Attachment                                                                                                                                                                                                                                                                     | 8 to 256, 28 on average |
| 14     | 1504 to 1509   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,550       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 323                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 14     | 1504 to 1509   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,902,136   | 1,805 Animation, 667 Effect, 171 Buff Effect Row, 32 Slot Entry, 113 Package, 50 U32 List, 50 U64 List, 65 Animation Event, 4 List Pair, 2 List Group, 115 Mesh Part, 667 Effect Data, 478 Key Pair, 1,760 Branch, 18,860 Action, 3 List Entry, 2 List Weight, 652 Effect Attachment, 17,483 Branch Row, 4,366 Action Row A, 47,517 Action Row B, 18,860 Action Data, 18,860 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 14     | 1504 to 1509   | `pc_actionchartpackagepcraw.paac`                                 | 107,572,462 | 80,726 Condition Record, 267,327 Frame Event, 883 Element Group, 493,833 Condition Set, 1,001 Attack Fields, 86,735 Attack Skill Fields, 633 Attack Arrow Fields, 18,219 Attack Arrow Skill Fields, 63 Attack Catch Fields, 35 Attack Throw Fields, 82,422 Effect Fields, 194 Effect Ground Fields, 2,811 Switch Fields, 385 Switch Chain Fields, 18 Switch Target Fields, 48,887 Data Fields, 26 Camera Motion Fields, 422 Name Fields, 43 Bubble Fields, 1,801 Value Fields, 9,839 Two Value Fields, 1,511 Name Data Fields, 1,135 Sword Trail Fields, 1,101 Mesh Fields, 295 Jump Fields, 693 Weapon Fields, 646 Weapon Mesh Fields, 27 Glitter Fields, 3,911 Camera Fields, 60 Byte Fields, 43 Two Byte Fields, 283 Lua Event Fields, 838 Decal Fields, 485 Light Fields, 1,616 Cannon Predict Fields, 11 Wave Fields, 45 Model Animation Fields, 896 Client Attack Fields, 2 Grenade Path Fields, 60 Battle FX Fields, 69,523 Element, 89,980 U16 List, 314,980 Wide List, 104,954 Attack Skill Parameters 40, 82,616 Effect Data, 271,190 Element Record, 69,523 Element Parameters 323, 405,715 Extra Condition, 84,990 Effect Attachment                                                                                                                                                                                                                                                                      | 8 to 256, 28 on average |
| 13     | 1474 to 1500   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,550       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 323                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 13     | 1474 to 1500   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 6,098,829   | 1,805 Animation, 666 Effect, 171 Buff Effect Row, 32 Slot Entry, 114 Package, 50 U32 List, 50 U64 List, 65 Animation Event, 4 List Pair, 2 List Group, 115 Mesh Part, 666 Effect Data, 487 Key Pair, 1,779 Branch, 19,344 Action, 3 List Entry, 2 List Weight, 651 Effect Attachment, 17,649 Branch Row, 5,117 Action Row A, 48,421 Action Row B, 19,344 Action Data, 19,344 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 13     | 1474 to 1500   | `pc_actionchartpackagepcraw.paac`                                 | 109,346,100 | 80,665 Condition Record, 268,008 Frame Event, 904 Element Group, 505,689 Condition Set, 1,017 Attack Fields, 86,799 Attack Skill Fields, 633 Attack Arrow Fields, 18,118 Attack Arrow Skill Fields, 63 Attack Catch Fields, 35 Attack Throw Fields, 83,056 Effect Fields, 194 Effect Ground Fields, 2,806 Switch Fields, 382 Switch Chain Fields, 18 Switch Target Fields, 48,994 Data Fields, 26 Camera Motion Fields, 463 Name Fields, 1,806 Value Fields, 9,833 Two Value Fields, 1,516 Name Data Fields, 1,144 Sword Trail Fields, 1,017 Mesh Fields, 295 Jump Fields, 693 Weapon Fields, 643 Weapon Mesh Fields, 27 Glitter Fields, 3,932 Camera Fields, 60 Byte Fields, 43 Two Byte Fields, 283 Lua Event Fields, 840 Decal Fields, 509 Light Fields, 1,616 Cannon Predict Fields, 11 Wave Fields, 45 Model Animation Fields, 896 Client Attack Fields, 2 Grenade Path Fields, 60 Battle FX Fields, 72,753 Element, 90,015 U16 List, 319,170 Wide List, 104,917 Attack Skill Parameters 40, 83,250 Effect Data, 284,958 Element Record, 72,753 Element Parameters 323, 410,313 Extra Condition, 85,661 Effect Attachment                                                                                                                                                                                                                                                                                        | 8 to 256, 28 on average |
| 12     | 1439 to 1466   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,550       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 323                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 12     | 1439 to 1466   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,876,493   | 1,805 Animation, 654 Effect, 165 Buff Effect Row, 32 Slot Entry, 112 Package, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 2 List Group, 115 Mesh Part, 654 Effect Data, 473 Key Pair, 1,754 Branch, 18,798 Action, 3 List Entry, 2 List Weight, 639 Effect Attachment, 17,321 Branch Row, 4,330 Action Row A, 47,437 Action Row B, 18,798 Action Data, 18,798 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 12     | 1439 to 1466   | `pc_actionchartpackagepcraw.paac`                                 | 105,147,841 | 77,089 Condition Record, 260,921 Frame Event, 855 Element Group, 479,499 Condition Set, 915 Attack Fields, 85,566 Attack Skill Fields, 633 Attack Arrow Fields, 18,091 Attack Arrow Skill Fields, 49 Attack Catch Fields, 35 Attack Throw Fields, 78,882 Effect Fields, 194 Effect Ground Fields, 2,795 Switch Fields, 384 Switch Chain Fields, 18 Switch Target Fields, 47,788 Data Fields, 26 Camera Motion Fields, 338 Name Fields, 1,797 Value Fields, 9,768 Two Value Fields, 1,515 Name Data Fields, 1,134 Sword Trail Fields, 959 Mesh Fields, 291 Jump Fields, 686 Weapon Fields, 630 Weapon Mesh Fields, 27 Glitter Fields, 3,909 Camera Fields, 60 Byte Fields, 41 Two Byte Fields, 283 Lua Event Fields, 832 Decal Fields, 517 Light Fields, 1,616 Cannon Predict Fields, 11 Wave Fields, 45 Model Animation Fields, 893 Client Attack Fields, 2 Grenade Path Fields, 59 Battle FX Fields, 68,338 Element, 85,764 U16 List, 304,686 Wide List, 103,657 Attack Skill Parameters 40, 79,076 Effect Data, 266,143 Element Record, 68,338 Element Parameters 323, 390,150 Extra Condition, 81,224 Effect Attachment                                                                                                                                                                                                                                                                                            | 8 to 256, 28 on average |
| 11     | 1433           | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,350       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 303                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 11     | 1433           | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,738,129   | 1,797 Animation, 650 Effect, 165 Buff Effect Row, 32 Slot Entry, 108 Package, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 2 List Group, 115 Mesh Part, 650 Effect Data, 466 Key Pair, 1,696 Branch, 18,440 Action, 3 List Entry, 2 List Weight, 635 Effect Attachment, 16,017 Branch Row, 4,243 Action Row A, 46,761 Action Row B, 18,440 Action Data, 18,440 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 11     | 1433           | `pc_actionchartpackagepcraw.paac`                                 | 99,418,073  | 74,409 Condition Record, 248,671 Frame Event, 846 Element Group, 462,139 Condition Set, 891 Attack Fields, 82,030 Attack Skill Fields, 637 Attack Arrow Fields, 17,953 Attack Arrow Skill Fields, 39 Attack Catch Fields, 38 Attack Throw Fields, 72,890 Effect Fields, 194 Effect Ground Fields, 2,784 Switch Fields, 389 Switch Chain Fields, 18 Switch Target Fields, 46,114 Data Fields, 26 Camera Motion Fields, 277 Name Fields, 1,758 Value Fields, 9,584 Two Value Fields, 1,481 Name Data Fields, 1,116 Sword Trail Fields, 858 Mesh Fields, 288 Jump Fields, 672 Weapon Fields, 612 Weapon Mesh Fields, 27 Glitter Fields, 3,796 Camera Fields, 59 Byte Fields, 41 Two Byte Fields, 277 Lua Event Fields, 803 Decal Fields, 472 Light Fields, 1,394 Cannon Predict Fields, 11 Wave Fields, 45 Model Animation Fields, 895 Client Attack Fields, 2 Grenade Path Fields, 54 Battle FX Fields, 14 Value Byte Fields, 66,893 Element, 82,874 U16 List, 291,727 Wide List, 99,983 Attack Skill Parameters 40, 73,084 Effect Data, 257,721 Element Record, 66,893 Element Parameters 303, 372,304 Extra Condition, 74,977 Effect Attachment                                                                                                                                                                                                                                                                       | 8 to 256, 28 on average |
| 10     | 1421 to 1430   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,350       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 303                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 10     | 1421 to 1430   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,730,013   | 1,797 Animation, 650 Effect, 165 Buff Effect Row, 32 Slot Entry, 107 Package, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 2 List Group, 115 Mesh Part, 650 Effect Data, 461 Key Pair, 1,691 Branch, 18,402 Action, 3 List Entry, 2 List Weight, 635 Effect Attachment, 15,948 Branch Row, 4,243 Action Row A, 46,714 Action Row B, 18,402 Action Data, 18,402 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 10     | 1421 to 1430   | `pc_actionchartpackagepcraw.paac`                                 | 99,182,171  | 74,376 Condition Record, 247,864 Frame Event, 845 Element Group, 461,904 Condition Set, 890 Attack Fields, 81,780 Attack Skill Fields, 636 Attack Arrow Fields, 17,867 Attack Arrow Skill Fields, 39 Attack Catch Fields, 38 Attack Throw Fields, 72,534 Effect Fields, 194 Effect Ground Fields, 2,844 Switch Fields, 379 Switch Chain Fields, 17 Switch Target Fields, 45,997 Data Fields, 26 Camera Motion Fields, 273 Name Fields, 1,772 Value Fields, 9,563 Two Value Fields, 1,479 Name Data Fields, 1,113 Sword Trail Fields, 858 Mesh Fields, 288 Jump Fields, 672 Weapon Fields, 608 Weapon Mesh Fields, 27 Glitter Fields, 3,792 Camera Fields, 59 Byte Fields, 41 Two Byte Fields, 277 Lua Event Fields, 798 Decal Fields, 470 Light Fields, 1,394 Cannon Predict Fields, 11 Wave Fields, 45 Model Animation Fields, 895 Client Attack Fields, 2 Grenade Path Fields, 54 Battle FX Fields, 66,839 Element, 82,835 U16 List, 291,590 Wide List, 99,647 Attack Skill Parameters 40, 72,728 Effect Data, 257,640 Element Record, 66,839 Element Parameters 303, 372,290 Extra Condition, 74,591 Effect Attachment                                                                                                                                                                                                                                                                                             | 8 to 256, 28 on average |
| 9      | 1386 to 1417   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,190       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 287                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 9      | 1386 to 1417   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,691,179   | 1,797 Animation, 649 Effect, 165 Buff Effect Row, 32 Slot Entry, 107 Package, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 2 List Group, 115 Mesh Part, 649 Effect Data, 460 Key Pair, 1,691 Branch, 18,242 Action, 3 List Entry, 2 List Weight, 634 Effect Attachment, 15,948 Branch Row, 4,203 Action Row A, 46,395 Action Row B, 18,242 Action Data, 18,242 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 9      | 1386 to 1417   | `pc_actionchartpackagepcraw.paac`                                 | 96,362,693  | 72,836 Condition Record, 243,791 Frame Event, 845 Element Group, 451,915 Condition Set, 851 Attack Fields, 79,794 Attack Skill Fields, 582 Attack Arrow Fields, 17,757 Attack Arrow Skill Fields, 39 Attack Catch Fields, 38 Attack Throw Fields, 71,646 Effect Fields, 194 Effect Ground Fields, 2,770 Switch Fields, 390 Switch Chain Fields, 18 Switch Target Fields, 45,594 Data Fields, 26 Camera Motion Fields, 271 Name Fields, 1,747 Value Fields, 9,173 Two Value Fields, 1,477 Name Data Fields, 1,102 Sword Trail Fields, 858 Mesh Fields, 277 Jump Fields, 672 Weapon Fields, 607 Weapon Mesh Fields, 27 Glitter Fields, 3,762 Camera Fields, 59 Byte Fields, 41 Two Byte Fields, 277 Lua Event Fields, 776 Decal Fields, 465 Light Fields, 1,394 Cannon Predict Fields, 11 Wave Fields, 45 Model Animation Fields, 864 Client Attack Fields, 2 Grenade Path Fields, 54 Battle FX Fields, 65,713 Element, 81,359 U16 List, 286,169 Wide List, 97,551 Attack Skill Parameters 40, 71,840 Effect Data, 250,956 Element Record, 65,713 Element Parameters 287, 366,086 Extra Condition, 73,578 Effect Attachment                                                                                                                                                                                                                                                                                             | 8 to 256, 28 on average |
| 8      | 1286 to 1381   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,150       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 283                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 8      | 1286 to 1381   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,633,486   | 1,795 Animation, 633 Effect, 160 Buff Effect Row, 32 Slot Entry, 105 Package, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 2 List Group, 114 Mesh Part, 633 Effect Data, 451 Key Pair, 1,679 Branch, 18,116 Action, 3 List Entry, 2 List Weight, 618 Effect Attachment, 15,800 Branch Row, 4,203 Action Row A, 46,031 Action Row B, 18,116 Action Data, 18,116 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 8      | 1286 to 1381   | `pc_actionchartpackagepcraw.paac`                                 | 94,685,818  | 71,178 Condition Record, 240,036 Frame Event, 840 Element Group, 443,712 Condition Set, 811 Attack Fields, 78,011 Attack Skill Fields, 582 Attack Arrow Fields, 17,710 Attack Arrow Skill Fields, 33 Attack Catch Fields, 34 Attack Throw Fields, 70,780 Effect Fields, 194 Effect Ground Fields, 2,710 Switch Fields, 392 Switch Chain Fields, 18 Switch Target Fields, 45,116 Data Fields, 26 Camera Motion Fields, 265 Name Fields, 1,706 Value Fields, 8,927 Two Value Fields, 1,458 Name Data Fields, 1,094 Sword Trail Fields, 829 Mesh Fields, 267 Jump Fields, 663 Weapon Fields, 596 Weapon Mesh Fields, 27 Glitter Fields, 3,688 Camera Fields, 59 Byte Fields, 41 Two Byte Fields, 277 Lua Event Fields, 776 Decal Fields, 465 Light Fields, 1,394 Cannon Predict Fields, 11 Wave Fields, 45 Model Animation Fields, 844 Client Attack Fields, 2 Grenade Path Fields, 54 Battle FX Fields, 65,015 Element, 79,777 U16 List, 281,590 Wide List, 95,721 Attack Skill Parameters 40, 70,974 Effect Data, 245,891 Element Record, 65,015 Element Parameters 283, 359,990 Extra Condition, 72,701 Effect Attachment                                                                                                                                                                                                                                                                                             | 8 to 256, 28 on average |
| 7      | 1335 to 1341   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,110       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 279                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 7      | 1335 to 1341   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,507,847   | 1,735 Animation, 621 Effect, 157 Buff Effect Row, 32 Slot Entry, 101 Package, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 2 List Group, 102 Mesh Part, 621 Effect Data, 439 Key Pair, 1,662 Branch, 17,709 Action, 3 List Entry, 2 List Weight, 606 Effect Attachment, 15,758 Branch Row, 4,203 Action Row A, 45,145 Action Row B, 17,709 Action Data, 17,709 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 22                      |
| 7      | 1335 to 1341   | `pc_actionchartpackagepcraw.paac`                                 | 90,568,546  | 68,450 Condition Record, 231,824 Frame Event, 785 Element Group, 426,715 Condition Set, 713 Attack Fields, 74,023 Attack Skill Fields, 582 Attack Arrow Fields, 17,486 Attack Arrow Skill Fields, 32 Attack Catch Fields, 33 Attack Throw Fields, 69,002 Effect Fields, 194 Effect Ground Fields, 2,624 Switch Fields, 384 Switch Chain Fields, 17 Switch Target Fields, 43,843 Data Fields, 26 Camera Motion Fields, 255 Name Fields, 1,653 Value Fields, 8,666 Two Value Fields, 1,436 Name Data Fields, 1,046 Sword Trail Fields, 801 Mesh Fields, 249 Jump Fields, 640 Weapon Fields, 577 Weapon Mesh Fields, 27 Glitter Fields, 3,521 Camera Fields, 58 Byte Fields, 39 Two Byte Fields, 277 Lua Event Fields, 776 Decal Fields, 464 Light Fields, 1,374 Cannon Predict Fields, 11 Wave Fields, 44 Model Animation Fields, 773 Client Attack Fields, 2 Grenade Path Fields, 54 Battle FX Fields, 61,417 Element, 76,948 U16 List, 272,828 Wide List, 91,509 Attack Skill Parameters 40, 69,196 Effect Data, 236,086 Element Record, 61,417 Element Parameters 279, 349,773 Extra Condition, 70,876 Effect Attachment                                                                                                                                                                                                                                                                                             | 8 to 256, 28 on average |
| 6      | 1187 to 1280   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,110       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 279                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 6      | 1187 to 1280   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,122,389   | 1,733 Animation, 585 Effect, 146 Buff Effect Row, 32 Slot Entry, 87 Package, 50 U32 List, 50 U64 List, 36 Animation Event, 4 List Pair, 2 List Group, 102 Mesh Part, 585 Effect Data, 377 Key Pair, 1,528 Branch, 16,776 Action, 3 List Entry, 2 List Weight, 570 Effect Attachment, 13,682 Branch Row, 4,110 Action Row A, 41,792 Action Row B, 16,776 Action Data, 16,776 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 22                      |
| 6      | 1187 to 1280   | `pc_actionchartpackagepcraw.paac`                                 | 81,081,616  | 62,925 Condition Record, 207,556 Frame Event, 725 Element Group, 393,522 Condition Set, 627 Attack Fields, 65,084 Attack Skill Fields, 571 Attack Arrow Fields, 16,221 Attack Arrow Skill Fields, 30 Attack Catch Fields, 30 Attack Throw Fields, 59,747 Effect Fields, 193 Effect Ground Fields, 2,488 Switch Fields, 370 Switch Chain Fields, 18 Switch Target Fields, 40,968 Data Fields, 25 Camera Motion Fields, 254 Name Fields, 1,563 Value Fields, 8,225 Two Value Fields, 1,383 Name Data Fields, 1,038 Sword Trail Fields, 690 Mesh Fields, 218 Jump Fields, 613 Weapon Fields, 548 Weapon Mesh Fields, 27 Glitter Fields, 3,342 Camera Fields, 55 Byte Fields, 39 Two Byte Fields, 154 Lua Event Fields, 688 Decal Fields, 455 Light Fields, 1,128 Cannon Predict Fields, 11 Wave Fields, 44 Model Animation Fields, 579 Client Attack Fields, 2 Grenade Path Fields, 7 Battle FX Fields, 56,644 Element, 69,231 U16 List, 250,320 Wide List, 59,940 Effect Data, 219,412 Element Record, 56,644 Element Parameters 279, 318,656 Extra Condition, 61,471 Effect Attachment                                                                                                                                                                                                                                                                                                                                 | 8 to 256, 28 on average |
| 5      | 1118 to 1183   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 6,070       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 275                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 5      | 1118 to 1183   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,798,460   | 1,727 Animation, 514 Effect, 138 Buff Effect Row, 32 Slot Entry, 83 Package, 50 U32 List, 50 U64 List, 35 Animation Event, 4 List Pair, 2 List Group, 102 Mesh Part, 514 Effect Data, 350 Key Pair, 1,386 Branch, 15,574 Action, 3 List Entry, 2 List Weight, 499 Effect Attachment, 12,708 Branch Row, 3,181 Action Row A, 38,583 Action Row B, 15,574 Action Data, 15,574 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 22                      |
| 5      | 1118 to 1183   | `pc_actionchartpackagepcraw.paac`                                 | 71,066,894  | 58,125 Condition Record, 182,320 Frame Event, 680 Element Group, 342,641 Condition Set, 636 Attack Fields, 59,148 Attack Skill Fields, 566 Attack Arrow Fields, 11,711 Attack Arrow Skill Fields, 29 Attack Catch Fields, 30 Attack Throw Fields, 52,902 Effect Fields, 194 Effect Ground Fields, 1,732 Switch Fields, 318 Switch Chain Fields, 17 Switch Target Fields, 35,597 Data Fields, 23 Camera Motion Fields, 215 Name Fields, 1,435 Value Fields, 7,881 Two Value Fields, 1,109 Name Data Fields, 982 Sword Trail Fields, 667 Mesh Fields, 201 Jump Fields, 568 Weapon Fields, 501 Weapon Mesh Fields, 27 Glitter Fields, 3,011 Camera Fields, 51 Byte Fields, 51 Two Byte Fields, 139 Lua Event Fields, 590 Decal Fields, 427 Light Fields, 1,017 Cannon Predict Fields, 9 Wave Fields, 44 Model Animation Fields, 364 Client Attack Fields, 2 Grenade Path Fields, 7 Battle FX Fields, 51,903 Element, 64,352 U16 List, 213,167 Wide List, 53,096 Effect Data, 199,300 Element Record, 51,903 Element Parameters 275, 271,430 Extra Condition, 54,362 Effect Attachment                                                                                                                                                                                                                                                                                                                                    | 8 to 210, 28 on average |
| 4      | 1096 to 1114   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,990       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 267                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 4      | 1096 to 1114   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,453,355   | 1,702 Animation, 499 Effect, 127 Buff Effect Row, 32 Slot Entry, 77 Package, 46 U32 List, 46 U64 List, 35 Animation Event, 4 List Pair, 2 List Group, 102 Mesh Part, 499 Effect Data, 340 Key Pair, 1,284 Branch, 14,695 Action, 3 List Entry, 2 List Weight, 484 Effect Attachment, 10,764 Branch Row, 2,835 Action Row A, 35,761 Action Row B, 14,695 Action Data, 14,695 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 22                      |
| 4      | 1096 to 1114   | `pc_actionchartpackagepcraw.paac`                                 | 63,999,806  | 59,482 Condition Record, 170,226 Frame Event, 611 Element Group, 309,065 Condition Set, 569 Attack Fields, 53,754 Attack Skill Fields, 637 Attack Arrow Fields, 10,305 Attack Arrow Skill Fields, 26 Attack Catch Fields, 30 Attack Throw Fields, 51,053 Effect Fields, 191 Effect Ground Fields, 949 Switch Fields, 162 Switch Chain Fields, 9 Switch Target Fields, 33,872 Data Fields, 23 Camera Motion Fields, 211 Name Fields, 1,389 Value Fields, 7,574 Two Value Fields, 971 Name Data Fields, 977 Sword Trail Fields, 649 Mesh Fields, 192 Jump Fields, 562 Weapon Fields, 487 Weapon Mesh Fields, 27 Glitter Fields, 2,949 Camera Fields, 50 Byte Fields, 41 Two Byte Fields, 136 Lua Event Fields, 592 Decal Fields, 417 Light Fields, 944 Cannon Predict Fields, 9 Wave Fields, 44 Model Animation Fields, 308 Client Attack Fields, 2 Grenade Path Fields, 44,028 Element, 65,916 U16 List, 194,664 Wide List, 51,244 Effect Data, 174,395 Element Record, 44,028 Element Parameters 267, 257,430 Extra Condition, 52,486 Effect Attachment                                                                                                                                                                                                                                                                                                                                                               | 8 to 194, 29 on average |
| 3      | 1081 to 1088   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,990       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 267                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 3      | 1081 to 1088   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,418,072   | 1,702 Animation, 499 Effect, 127 Buff Effect Row, 32 Slot Entry, 75 Package, 46 U32 List, 46 U64 List, 35 Animation Event, 4 List Pair, 2 List Group, 102 Mesh Part, 499 Effect Data, 332 Key Pair, 1,153 Branch, 15,898 Action, 3 List Entry, 2 List Weight, 484 Effect Attachment, 9,565 Branch Row, 2,902 Action Row A, 40,540 Action Row B, 15,898 Action Data, 15,898 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 22                      |
| 3      | 1081 to 1088   | `pc_actionchartpackagepcraw.paac`                                 | 64,021,228  | 60,537 Condition Record, 174,548 Frame Event, 614 Element Group, 306,596 Condition Set, 417 Attack Fields, 53,929 Attack Skill Fields, 499 Attack Arrow Fields, 10,420 Attack Arrow Skill Fields, 26 Attack Catch Fields, 29 Attack Throw Fields, 47,763 Effect Fields, 191 Effect Ground Fields, 972 Switch Fields, 162 Switch Chain Fields, 9 Switch Target Fields, 41,555 Data Fields, 23 Camera Motion Fields, 208 Name Fields, 1,383 Value Fields, 7,509 Two Value Fields, 963 Name Data Fields, 824 Sword Trail Fields, 662 Mesh Fields, 192 Jump Fields, 560 Weapon Fields, 485 Weapon Mesh Fields, 27 Glitter Fields, 3,088 Camera Fields, 50 Byte Fields, 39 Two Byte Fields, 131 Lua Event Fields, 549 Decal Fields, 400 Light Fields, 944 Cannon Predict Fields, 9 Wave Fields, 44 Model Animation Fields, 373 Client Attack Fields, 2 Grenade Path Fields, 45,382 Element, 67,100 U16 List, 192,971 Wide List, 47,954 Effect Data, 171,709 Element Record, 45,382 Element Parameters 267, 258,379 Extra Condition, 48,062 Effect Attachment                                                                                                                                                                                                                                                                                                                                                               | 8 to 194, 29 on average |
| 2      | 979 to 1076    | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,989       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 267                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 2      | 979 to 1076    | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,319,081   | 1,702 Animation, 423 Effect, 127 Buff Effect Row, 32 Slot Entry, 73 Package, 46 U32 List, 46 U64 List, 35 Animation Event, 4 List Pair, 2 List Group, 102 Mesh Part, 423 Effect Data, 320 Key Pair, 1,146 Branch, 15,569 Action, 3 List Entry, 2 List Weight, 408 Effect Attachment, 9,133 Branch Row, 3,732 Action Row A, 39,906 Action Row B, 15,569 Action Data, 15,569 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 22                      |
| 2      | 979 to 1076    | `pc_actionchartpackagepcraw.paac`                                 | 63,643,639  | 60,292 Condition Record, 173,428 Frame Event, 612 Element Group, 304,602 Condition Set, 406 Attack Fields, 53,978 Attack Skill Fields, 499 Attack Arrow Fields, 10,400 Attack Arrow Skill Fields, 26 Attack Catch Fields, 29 Attack Throw Fields, 47,765 Effect Fields, 191 Effect Ground Fields, 972 Switch Fields, 162 Switch Chain Fields, 9 Switch Target Fields, 40,273 Data Fields, 23 Camera Motion Fields, 207 Name Fields, 1,383 Value Fields, 7,472 Two Value Fields, 958 Name Data Fields, 824 Sword Trail Fields, 662 Mesh Fields, 194 Jump Fields, 560 Weapon Fields, 485 Weapon Mesh Fields, 27 Glitter Fields, 3,090 Camera Fields, 50 Byte Fields, 39 Two Byte Fields, 131 Lua Event Fields, 549 Decal Fields, 400 Light Fields, 944 Cannon Predict Fields, 9 Wave Fields, 44 Model Animation Fields, 554 Client Attack Fields, 2 Grenade Path Fields, 45,139 Element, 66,854 U16 List, 191,305 Wide List, 47,956 Effect Data, 171,412 Element Record, 45,139 Element Parameters 267, 256,191 Extra Condition, 48,064 Effect Attachment                                                                                                                                                                                                                                                                                                                                                               | 8 to 194, 29 on average |
| 1      | 1026 to 1036   | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 5,989       | 2 Animation, 32 Slot Entry, 3 Condition Record, 2 Mesh Part, 3 Condition Set, 10 Action, 10 Action With Element, 3 U16 List, 10 Action Row B, 10 Action Data, 10 Element Link, 10 Element, 10 Element Parameters 267                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                       |
| 1      | 1026 to 1036   | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 5,143,117   | 1,686 Animation, 419 Effect, 127 Buff Effect Row, 32 Slot Entry, 63 Package, 46 U32 List, 46 U64 List, 35 Animation Event, 4 List Pair, 2 List Group, 102 Mesh Part, 419 Effect Data, 236 Key Pair, 1,076 Branch, 14,618 Action, 3 List Entry, 2 List Weight, 404 Effect Attachment, 8,337 Branch Row, 3,752 Action Row A, 37,456 Action Row B, 14,618 Action Data, 14,618 Element Link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 22                      |
| 1      | 1026 to 1036   | `pc_actionchartpackagepcraw.paac`                                 | 58,796,344  | 57,999 Condition Record, 166,380 Frame Event, 569 Element Group, 275,806 Condition Set, 348 Attack Fields, 49,988 Attack Skill Fields, 465 Attack Arrow Fields, 9,840 Attack Arrow Skill Fields, 25 Attack Catch Fields, 29 Attack Throw Fields, 46,564 Effect Fields, 191 Effect Ground Fields, 950 Switch Fields, 162 Switch Chain Fields, 9 Switch Target Fields, 39,830 Data Fields, 23 Camera Motion Fields, 204 Name Fields, 1,356 Value Fields, 7,272 Two Value Fields, 911 Name Data Fields, 791 Sword Trail Fields, 601 Mesh Fields, 184 Jump Fields, 535 Weapon Fields, 463 Weapon Mesh Fields, 27 Glitter Fields, 3,019 Camera Fields, 47 Byte Fields, 39 Two Byte Fields, 129 Lua Event Fields, 548 Decal Fields, 397 Light Fields, 936 Cannon Predict Fields, 9 Wave Fields, 41 Model Animation Fields, 336 Client Attack Fields, 2 Grenade Fields, 39,231 Element, 64,457 U16 List, 174,897 Wide List, 46,755 Effect Data, 150,435 Element Record, 39,231 Element Parameters 267, 238,892 Extra Condition, 46,863 Effect Attachment                                                                                                                                                                                                                                                                                                                                                                     | 8 to 194, 30 on average |

| Layout | File                                                              | Known                | Unknown              |
| ------ | ----------------------------------------------------------------- | -------------------- | -------------------- |
| 39     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,253 B (70.1%)      | 1,818 B (29.9%)      |
| 39     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,459,559 B (54.7%)  | 3,699,196 B (45.3%)  |
| 39     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 4,331,407 B (53.3%)  | 3,797,894 B (46.7%)  |
| 39     | `pc_actionchartpackagepcraw.paac`                                 | 83,194,212 B (61.4%) | 52,330,640 B (38.6%) |
| 38     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,253 B (70.1%)      | 1,818 B (29.9%)      |
| 38     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,440,560 B (54.8%)  | 3,663,274 B (45.2%)  |
| 38     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 4,312,392 B (53.5%)  | 3,753,836 B (46.5%)  |
| 38     | `pc_actionchartpackagepcraw.paac`                                 | 82,826,072 B (61.4%) | 52,093,776 B (38.6%) |
| 37     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,253 B (70.1%)      | 1,818 B (29.9%)      |
| 37     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,369,931 B (55.0%)  | 3,568,488 B (45.0%)  |
| 37     | `pc_actionchartpackagepcraw.paac`                                 | 82,245,566 B (61.6%) | 51,206,215 B (38.4%) |
| 36     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,253 B (70.1%)      | 1,814 B (29.9%)      |
| 36     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,349,588 B (55.0%)  | 3,556,794 B (45.0%)  |
| 36     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 4,199,088 B (53.7%)  | 3,614,150 B (46.3%)  |
| 36     | `pc_actionchartpackagepcraw.paac`                                 | 81,612,297 B (61.8%) | 50,551,106 B (38.2%) |
| 35     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,253 B (70.2%)      | 1,804 B (29.8%)      |
| 35     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,294,466 B (55.1%)  | 3,505,104 B (44.9%)  |
| 35     | `pc_actionchartpackagepcraw.paac`                                 | 79,082,797 B (61.8%) | 48,860,674 B (38.2%) |
| 34     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,253 B (70.2%)      | 1,804 B (29.8%)      |
| 34     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,279,793 B (55.1%)  | 3,483,040 B (44.9%)  |
| 34     | `pc_actionchartpackagepcraw.paac`                                 | 78,715,550 B (61.8%) | 48,620,557 B (38.2%) |
| 33     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,253 B (70.2%)      | 1,805 B (29.8%)      |
| 33     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,168,920 B (55.0%)  | 3,416,414 B (45.0%)  |
| 33     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 4,028,048 B (53.7%)  | 3,479,447 B (46.3%)  |
| 33     | `pc_actionchartpackagepcraw.paac`                                 | 77,458,429 B (62.0%) | 47,427,974 B (38.0%) |
| 32     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,253 B (70.2%)      | 1,805 B (29.8%)      |
| 32     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,304,101 B (55.1%)  | 3,509,177 B (44.9%)  |
| 32     | `pc_actionchartpackagepcraw.paac`                                 | 77,326,895 B (61.9%) | 47,532,079 B (38.1%) |
| 31     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,253 B (70.2%)      | 1,805 B (29.8%)      |
| 31     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,396,244 B (55.8%)  | 3,485,734 B (44.2%)  |
| 31     | `pc_actionchartpackagepcraw.paac`                                 | 77,410,313 B (62.2%) | 47,086,803 B (37.8%) |
| 30     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,241 B (70.3%)      | 1,789 B (29.7%)      |
| 30     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,364,141 B (55.8%)  | 3,459,665 B (44.2%)  |
| 30     | `pc_actionchartpackagepcraw.paac`                                 | 76,085,828 B (62.2%) | 46,322,238 B (37.8%) |
| 29     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,241 B (70.3%)      | 1,789 B (29.7%)      |
| 29     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,363,399 B (55.8%)  | 3,458,739 B (44.2%)  |
| 29     | `pc_actionchartpackagepcraw.paac`                                 | 75,584,265 B (62.0%) | 46,334,017 B (38.0%) |
| 28     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,201 B (70.1%)      | 1,789 B (29.9%)      |
| 28     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,386,161 B (55.5%)  | 3,516,153 B (44.5%)  |
| 28     | `pc_actionchartpackagepcraw.paac`                                 | 80,497,928 B (59.3%) | 55,223,516 B (40.7%) |
| 27     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,061 B (69.5%)      | 1,779 B (30.5%)      |
| 27     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,385,673 B (55.5%)  | 3,515,913 B (44.5%)  |
| 27     | `pc_actionchartpackagepcraw.paac`                                 | 79,149,391 B (58.9%) | 55,124,000 B (41.1%) |
| 26     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,051 B (69.5%)      | 1,779 B (30.5%)      |
| 26     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,374,661 B (55.6%)  | 3,497,528 B (44.4%)  |
| 26     | `pc_actionchartpackagepcraw.paac`                                 | 78,225,117 B (58.7%) | 55,060,389 B (41.3%) |
| 25     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,051 B (69.5%)      | 1,779 B (30.5%)      |
| 25     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,378,112 B (55.7%)  | 3,479,397 B (44.3%)  |
| 25     | `pc_actionchartpackagepcraw.paac`                                 | 78,325,185 B (58.7%) | 55,085,276 B (41.3%) |
| 24     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,041 B (69.4%)      | 1,779 B (30.6%)      |
| 24     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,334,451 B (55.8%)  | 3,434,700 B (44.2%)  |
| 24     | `pc_actionchartpackagepcraw.paac`                                 | 77,595,973 B (58.7%) | 54,543,148 B (41.3%) |
| 23     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,001 B (69.2%)      | 1,779 B (30.8%)      |
| 23     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 4,234,679 B (55.6%)  | 3,381,440 B (44.4%)  |
| 23     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 4,024,918 B (54.9%)  | 3,306,632 B (45.1%)  |
| 23     | `pc_actionchartpackagepcraw.paac`                                 | 76,927,162 B (58.6%) | 54,406,026 B (41.4%) |
| 22     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,001 B (69.2%)      | 1,779 B (30.8%)      |
| 22     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,866,444 B (56.1%)  | 3,024,580 B (43.9%)  |
| 22     | `pc_actionchartpackagepcraw.paac`                                 | 72,880,313 B (57.4%) | 54,035,082 B (42.6%) |
| 21     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,001 B (69.2%)      | 1,779 B (30.8%)      |
| 21     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,866,428 B (56.1%)  | 3,024,572 B (43.9%)  |
| 21     | `pc_actionchartpackagepcraw.paac`                                 | 72,872,280 B (57.4%) | 54,029,450 B (42.6%) |
| 20     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,001 B (69.2%)      | 1,779 B (30.8%)      |
| 20     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,742,821 B (55.9%)  | 2,950,985 B (44.1%)  |
| 20     | `pc_actionchartpackagepcraw.paac`                                 | 71,395,852 B (57.3%) | 53,154,678 B (42.7%) |
| 19     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,001 B (68.7%)      | 1,819 B (31.3%)      |
| 19     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,716,176 B (56.0%)  | 2,924,443 B (44.0%)  |
| 19     | `pc_actionchartpackagepcraw.paac`                                 | 71,175,967 B (57.1%) | 53,378,314 B (42.9%) |
| 18     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,521 B (66.4%)      | 2,289 B (33.6%)      |
| 18     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,657,522 B (56.0%)  | 2,876,925 B (44.0%)  |
| 18     | `character/binaryactionchart/pc/9_pem/elfmanaction_noweapon.paac` | 3,474,804 B (55.7%)  | 2,764,568 B (44.3%)  |
| 18     | `pc_actionchartpackagepcraw.paac`                                 | 71,440,782 B (56.0%) | 56,137,615 B (44.0%) |
| 17     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,521 B (66.4%)      | 2,289 B (33.6%)      |
| 17     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,606,436 B (56.8%)  | 2,738,304 B (43.2%)  |
| 17     | `pc_actionchartpackagepcraw.paac`                                 | 68,151,001 B (55.8%) | 53,932,102 B (44.2%) |
| 16     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,521 B (66.8%)      | 2,249 B (33.2%)      |
| 16     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,533,474 B (56.8%)  | 2,685,275 B (43.2%)  |
| 16     | `pc_actionchartpackagepcraw.paac`                                 | 59,158,607 B (49.6%) | 60,087,407 B (50.4%) |
| 15     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,481 B (67.3%)      | 2,179 B (32.7%)      |
| 15     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,390,666 B (57.0%)  | 2,561,905 B (43.0%)  |
| 15     | `pc_actionchartpackagepcraw.paac`                                 | 55,305,188 B (49.4%) | 56,640,408 B (50.6%) |
| 14     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,481 B (68.4%)      | 2,069 B (31.6%)      |
| 14     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,362,659 B (57.0%)  | 2,539,477 B (43.0%)  |
| 14     | `pc_actionchartpackagepcraw.paac`                                 | 54,192,298 B (50.4%) | 53,380,164 B (49.6%) |
| 13     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,481 B (68.4%)      | 2,069 B (31.6%)      |
| 13     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,496,369 B (57.3%)  | 2,602,460 B (42.7%)  |
| 13     | `pc_actionchartpackagepcraw.paac`                                 | 55,276,879 B (50.6%) | 54,069,221 B (49.4%) |
| 12     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,481 B (68.4%)      | 2,069 B (31.6%)      |
| 12     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,346,057 B (56.9%)  | 2,530,436 B (43.1%)  |
| 12     | `pc_actionchartpackagepcraw.paac`                                 | 52,694,698 B (50.1%) | 52,453,143 B (49.9%) |
| 11     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,231 B (66.6%)      | 2,119 B (33.4%)      |
| 11     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,280,167 B (57.2%)  | 2,457,962 B (42.8%)  |
| 11     | `pc_actionchartpackagepcraw.paac`                                 | 48,695,420 B (49.0%) | 50,722,653 B (51.0%) |
| 10     | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,231 B (66.6%)      | 2,119 B (33.4%)      |
| 10     | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,275,236 B (57.2%)  | 2,454,777 B (42.8%)  |
| 10     | `pc_actionchartpackagepcraw.paac`                                 | 48,579,354 B (49.0%) | 50,602,817 B (51.0%) |
| 9      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,231 B (68.4%)      | 1,959 B (31.6%)      |
| 9      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,254,050 B (57.2%)  | 2,437,129 B (42.8%)  |
| 9      | `pc_actionchartpackagepcraw.paac`                                 | 47,776,586 B (49.6%) | 48,586,107 B (50.4%) |
| 8      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,231 B (68.8%)      | 1,919 B (31.2%)      |
| 8      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,220,989 B (57.2%)  | 2,412,497 B (42.8%)  |
| 8      | `pc_actionchartpackagepcraw.paac`                                 | 47,125,775 B (49.8%) | 47,560,043 B (50.2%) |
| 7      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,231 B (69.2%)      | 1,879 B (30.8%)      |
| 7      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,145,531 B (57.1%)  | 2,362,316 B (42.9%)  |
| 7      | `pc_actionchartpackagepcraw.paac`                                 | 45,264,305 B (50.0%) | 45,304,241 B (50.0%) |
| 6      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,231 B (69.2%)      | 1,879 B (30.8%)      |
| 6      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,990,202 B (58.4%)  | 2,132,187 B (41.6%)  |
| 6      | `pc_actionchartpackagepcraw.paac`                                 | 37,594,789 B (46.4%) | 43,486,827 B (53.6%) |
| 5      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,191 B (69.0%)      | 1,879 B (31.0%)      |
| 5      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,863,519 B (59.7%)  | 1,934,941 B (40.3%)  |
| 5      | `pc_actionchartpackagepcraw.paac`                                 | 33,249,219 B (46.8%) | 37,817,675 B (53.2%) |
| 4      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,141 B (69.1%)      | 1,849 B (30.9%)      |
| 4      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 2,685,191 B (60.3%)  | 1,768,164 B (39.7%)  |
| 4      | `pc_actionchartpackagepcraw.paac`                                 | 30,190,784 B (47.2%) | 33,809,022 B (52.8%) |
| 3      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,141 B (69.1%)      | 1,849 B (30.9%)      |
| 3      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,295,407 B (60.8%)  | 2,122,665 B (39.2%)  |
| 3      | `pc_actionchartpackagepcraw.paac`                                 | 29,914,001 B (46.7%) | 34,107,227 B (53.3%) |
| 2      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,141 B (69.1%)      | 1,848 B (30.9%)      |
| 2      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,229,709 B (60.7%)  | 2,089,372 B (39.3%)  |
| 2      | `pc_actionchartpackagepcraw.paac`                                 | 29,793,806 B (46.8%) | 33,849,833 B (53.2%) |
| 1      | `character/binaryactionchart/cash/c0000_pearl_active.paac`        | 4,141 B (69.1%)      | 1,848 B (30.9%)      |
| 1      | `character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac`    | 3,147,648 B (61.2%)  | 1,995,469 B (38.8%)  |
| 1      | `pc_actionchartpackagepcraw.paac`                                 | 27,604,711 B (46.9%) | 31,191,633 B (53.1%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 39            | `3c4ffa55629f`  |
| 3561   | Layout 39            | `3c4ffa55629f`  |
| 3537   | Layout 38            | `3c4ffa55629f`  |
| 3483   | Layout 38            | `3c4ffa55629f`  |
| 3482   | Layout 38            | `3c4ffa55629f`  |
| 3474   | Layout 38            | `3c4ffa55629f`  |
| 3473   | Layout 38            | `3c4ffa55629f`  |
| 3464   | Layout 38            | `3c4ffa55629f`  |
| 3458   | Layout 38            | `3c4ffa55629f`  |
| 3454   | Layout 38            | `3c4ffa55629f`  |
| 3444   | Layout 37            | `3c4ffa55629f`  |
| 3435   | Layout 37            | `3c4ffa55629f`  |
| 3426   | Layout 37            | `3c4ffa55629f`  |
| 3418   | Layout 37            | `3c4ffa55629f`  |
| 3412   | Layout 37            | `3c4ffa55629f`  |
| 3402   | Layout 37            | `3c4ffa55629f`  |
| 3396   | Layout 37            | `3c4ffa55629f`  |
| 3387   | Layout 37            | `3c4ffa55629f`  |
| 3381   | Layout 36            | `3c4ffa55629f`  |
| 3373   | Layout 36            | `3c4ffa55629f`  |
| 3364   | Layout 36            | `3c4ffa55629f`  |
| 3356   | Layout 36            | `3c4ffa55629f`  |
| 3349   | Layout 36            | `3c4ffa55629f`  |
| 3342   | Layout 36            | `3c4ffa55629f`  |
| 3335   | Layout 36            | `3c4ffa55629f`  |
| 3326   | Layout 36            | `3c4ffa55629f`  |
| 3321   | Layout 36            | `3c4ffa55629f`  |
| 3314   | Layout 36            | `3c4ffa55629f`  |
| 3303   | Layout 36            | `3c4ffa55629f`  |
| 3302   | Layout 36            | `3c4ffa55629f`  |
| 3293   | Layout 36            | `3c4ffa55629f`  |
| 3283   | Layout 36            | `3c4ffa55629f`  |
| 3275   | Layout 36            | `3c4ffa55629f`  |
| 3267   | Layout 36            | `3c4ffa55629f`  |
| 3258   | Layout 36            | `3c4ffa55629f`  |
| 3251   | Layout 36            | `3c4ffa55629f`  |
| 3242   | Layout 36            | `3c4ffa55629f`  |
| 3235   | Layout 36            | `3c4ffa55629f`  |
| 3229   | Layout 36            | `3c4ffa55629f`  |
| 3212   | Layout 36            | `3c4ffa55629f`  |
| 3203   | Layout 36            | `3c4ffa55629f`  |
| 3193   | Layout 36            | `3c4ffa55629f`  |
| 3186   | Layout 36            | `3c4ffa55629f`  |
| 3177   | Layout 36            | `3c4ffa55629f`  |
| 3169   | Layout 36            | `3c4ffa55629f`  |
| 3158   | Layout 35            | `3c4ffa55629f`  |
| 3151   | Layout 35            | `3c4ffa55629f`  |
| 3144   | Layout 35            | `3c4ffa55629f`  |
| 3133   | Layout 35            | `3c4ffa55629f`  |
| 3125   | Layout 34            | `3c4ffa55629f`  |
| 3118   | Layout 34            | `3c4ffa55629f`  |
| 3111   | Layout 34            | `3c4ffa55629f`  |
| 3103   | Layout 34            | `3c4ffa55629f`  |
| 3095   | Layout 34            | `3c4ffa55629f`  |
| 3086   | Layout 34            | `3c4ffa55629f`  |
| 3072   | Layout 34            | `3c4ffa55629f`  |
| 3062   | Layout 34            | `3c4ffa55629f`  |
| 3052   | Layout 34            | `3c4ffa55629f`  |
| 3045   | Layout 34            | `3c4ffa55629f`  |
| 3037   | Layout 34            | `3c4ffa55629f`  |
| 3030   | Layout 34            | `3c4ffa55629f`  |
| 3021   | Layout 34            | `3c4ffa55629f`  |
| 3012   | Layout 34            | `3c4ffa55629f`  |
| 3002   | Layout 34            | `3c4ffa55629f`  |
| 2995   | Layout 34            | `3c4ffa55629f`  |
| 2987   | Layout 34            | `3c4ffa55629f`  |
| 2978   | Layout 34            | `3c4ffa55629f`  |
| 2970   | Layout 34            | `3c4ffa55629f`  |
| 2959   | Layout 34            | `3c4ffa55629f`  |
| 2951   | Layout 34            | `3c4ffa55629f`  |
| 2942   | Layout 34            | `3c4ffa55629f`  |
| 2935   | Layout 34            | `3c4ffa55629f`  |
| 2932   | Layout 34            | `3c4ffa55629f`  |
| 2923   | Layout 33            | `3c4ffa55629f`  |
| 2919   | Layout 33            | `3c4ffa55629f`  |
| 2907   | Layout 33            | `3c4ffa55629f`  |
| 2900   | Layout 33            | `3c4ffa55629f`  |
| 2891   | Layout 33            | `3c4ffa55629f`  |
| 2882   | Layout 33            | `3c4ffa55629f`  |
| 2872   | Layout 33            | `3c4ffa55629f`  |
| 2863   | Layout 33            | `3c4ffa55629f`  |
| 2855   | Layout 33            | `3c4ffa55629f`  |
| 2849   | Layout 33            | `3c4ffa55629f`  |
| 2844   | Layout 33            | `3c4ffa55629f`  |
| 2834   | Layout 33            | `3c4ffa55629f`  |
| 2825   | Layout 32            | `3c4ffa55629f`  |
| 2819   | Layout 32            | `3c4ffa55629f`  |
| 2811   | Layout 32            | `3c4ffa55629f`  |
| 2803   | Layout 32            | `3c4ffa55629f`  |
| 2794   | Layout 32            | `3c4ffa55629f`  |
| 2783   | Layout 32            | `3c4ffa55629f`  |
| 2774   | Layout 32            | `3c4ffa55629f`  |
| 2765   | Layout 32            | `3c4ffa55629f`  |
| 2756   | Layout 32            | `3c4ffa55629f`  |
| 2750   | Layout 32            | `3c4ffa55629f`  |
| 2743   | Layout 32            | `3c4ffa55629f`  |
| 2736   | Layout 32            | `3c4ffa55629f`  |
| 2726   | Layout 32            | `3c4ffa55629f`  |
| 2717   | Layout 32            | `3c4ffa55629f`  |
| 2709   | Layout 32            | `3c4ffa55629f`  |
| 2703   | Layout 32            | `3c4ffa55629f`  |
| 2695   | Layout 31            | `3c4ffa55629f`  |
| 2684   | Layout 31            | `3c4ffa55629f`  |
| 2672   | Layout 31            | `3c4ffa55629f`  |
| 2665   | Layout 31            | `3c4ffa55629f`  |
| 2657   | Layout 31            | `3c4ffa55629f`  |
| 2649   | Layout 31            | `3c4ffa55629f`  |
| 2644   | Layout 31            | `3c4ffa55629f`  |
| 2637   | Layout 31            | `3c4ffa55629f`  |
| 2629   | Layout 31            | `3c4ffa55629f`  |
| 2619   | Layout 30            | `3c4ffa55629f`  |
| 2612   | Layout 30            | `3c4ffa55629f`  |
| 2606   | Layout 29            | `3c4ffa55629f`  |
| 2602   | Layout 29            | `3c4ffa55629f`  |
| 2601   | Layout 29            | `3c4ffa55629f`  |
| 2592   | Layout 29            | `3c4ffa55629f`  |
| 2583   | Layout 29            | `3c4ffa55629f`  |
| 2575   | Layout 29            | `3c4ffa55629f`  |
| 2567   | Layout 29            | `3c4ffa55629f`  |
| 2560   | Layout 29            | `3c4ffa55629f`  |
| 2553   | Layout 29            | `3c4ffa55629f`  |
| 2545   | Layout 29            | `3c4ffa55629f`  |
| 2538   | Layout 29            | `3c4ffa55629f`  |
| 2529   | Layout 29            | `3c4ffa55629f`  |
| 2519   | Layout 29            | `3c4ffa55629f`  |
| 2513   | Layout 29            | `3c4ffa55629f`  |
| 2510   | Layout 28            | `3c4ffa55629f`  |
| 2507   | Layout 28            | `3c4ffa55629f`  |
| 2503   | Layout 27            | `3c4ffa55629f`  |
| 2498   | Layout 27            | `3c4ffa55629f`  |
| 2492   | Layout 27            | `3c4ffa55629f`  |
| 2487   | Layout 26            | `3c4ffa55629f`  |
| 2480   | Layout 26            | `3c4ffa55629f`  |
| 2474   | Layout 26            | `3c4ffa55629f`  |
| 2468   | Layout 26            | `3c4ffa55629f`  |
| 2460   | Layout 26            | `3c4ffa55629f`  |
| 2453   | Layout 26            | `3c4ffa55629f`  |
| 2444   | Layout 26            | `3c4ffa55629f`  |
| 2438   | Layout 26            | `3c4ffa55629f`  |
| 2434   | Layout 26            | `3c4ffa55629f`  |
| 2429   | Layout 26            | `3c4ffa55629f`  |
| 2421   | Layout 26            | `3c4ffa55629f`  |
| 2414   | Layout 26            | `3c4ffa55629f`  |
| 2407   | Layout 26            | `3c4ffa55629f`  |
| 2401   | Layout 25            | `3c4ffa55629f`  |
| 2397   | Layout 25            | `3c4ffa55629f`  |
| 2393   | Layout 25            | `3c4ffa55629f`  |
| 2384   | Layout 25            | `3c4ffa55629f`  |
| 2378   | Layout 25            | `3c4ffa55629f`  |
| 2372   | Layout 24            | `3c4ffa55629f`  |
| 2358   | Layout 23            | `3c4ffa55629f`  |
| 2352   | Layout 23            | `3c4ffa55629f`  |
| 2347   | Layout 23            | `3c4ffa55629f`  |
| 2343   | Layout 23            | `3c4ffa55629f`  |
| 2335   | Layout 23            | `3c4ffa55629f`  |
| 2327   | Layout 23            | `3c4ffa55629f`  |
| 2324   | Layout 23            | `3c4ffa55629f`  |
| 2319   | Layout 23            | `3c4ffa55629f`  |
| 2313   | Layout 23            | `3c4ffa55629f`  |
| 2308   | Layout 23            | `3c4ffa55629f`  |
| 2302   | Layout 23            | `3c4ffa55629f`  |
| 2295   | Layout 23            | `3c4ffa55629f`  |
| 2290   | Layout 23            | `3c4ffa55629f`  |
| 2284   | Layout 23            | `3c4ffa55629f`  |
| 2276   | Layout 23            | `3c4ffa55629f`  |
| 2269   | Layout 23            | `3c4ffa55629f`  |
| 2259   | Layout 23            | `3c4ffa55629f`  |
| 2250   | Layout 23            | `3c4ffa55629f`  |
| 2243   | Layout 23            | `3c4ffa55629f`  |
| 2235   | Layout 23            | `3c4ffa55629f`  |
| 2229   | Layout 23            | `3c4ffa55629f`  |
| 2224   | Layout 23            | `3c4ffa55629f`  |
| 2218   | Layout 23            | `3c4ffa55629f`  |
| 2215   | Layout 23            | `3c4ffa55629f`  |
| 2207   | Layout 23            | `3c4ffa55629f`  |
| 2203   | Layout 23            | `3c4ffa55629f`  |
| 2196   | Layout 23            | `3c4ffa55629f`  |
| 2192   | Layout 23            | `3c4ffa55629f`  |
| 2189   | Layout 23            | `3c4ffa55629f`  |
| 2183   | Layout 23            | `3c4ffa55629f`  |
| 2179   | Layout 23            | `3c4ffa55629f`  |
| 2171   | Layout 23            | `3c4ffa55629f`  |
| 2163   | Layout 23            | `3c4ffa55629f`  |
| 2156   | Layout 23            | `3c4ffa55629f`  |
| 2151   | Layout 23            | `3c4ffa55629f`  |
| 2147   | Layout 23            | `3c4ffa55629f`  |
| 2142   | Layout 23            | `3c4ffa55629f`  |
| 2138   | Layout 23            | `3c4ffa55629f`  |
| 2134   | Layout 23            | `3c4ffa55629f`  |
| 2130   | Layout 23            | `3c4ffa55629f`  |
| 2122   | Layout 23            | `3c4ffa55629f`  |
| 2107   | Layout 23            | `3c4ffa55629f`  |
| 2098   | Layout 23            | `3c4ffa55629f`  |
| 2089   | Layout 23            | `3c4ffa55629f`  |
| 2081   | Layout 23            | `3c4ffa55629f`  |
| 2073   | Layout 23            | `3c4ffa55629f`  |
| 2067   | Layout 23            | `3c4ffa55629f`  |
| 2063   | Layout 23            | `3c4ffa55629f`  |
| 2059   | Layout 23            | `3c4ffa55629f`  |
| 2052   | Layout 23            | `3c4ffa55629f`  |
| 2044   | Layout 23            | `3c4ffa55629f`  |
| 2039   | Layout 23            | `3c4ffa55629f`  |
| 2032   | Layout 23            | `3c4ffa55629f`  |
| 2025   | Layout 23            | `3c4ffa55629f`  |
| 2011   | Layout 23            | `3c4ffa55629f`  |
| 2005   | Layout 23            | `3c4ffa55629f`  |
| 2000   | Layout 23            | `3c4ffa55629f`  |
| 1996   | Layout 23            | `3c4ffa55629f`  |
| 1991   | Layout 23            | `3c4ffa55629f`  |
| 1985   | Layout 22            | `3c4ffa55629f`  |
| 1980   | Layout 21            | `3c4ffa55629f`  |
| 1969   | Layout 21            | `3c4ffa55629f`  |
| 1964   | Layout 21            | `3c4ffa55629f`  |
| 1958   | Layout 21            | `3c4ffa55629f`  |
| 1950   | Layout 21            | `3c4ffa55629f`  |
| 1945   | Layout 21            | `3c4ffa55629f`  |
| 1937   | Layout 21            | `3c4ffa55629f`  |
| 1933   | Layout 20            | `3c4ffa55629f`  |
| 1927   | Layout 19            | `3c4ffa55629f`  |
| 1921   | Layout 19            | `3c4ffa55629f`  |
| 1914   | Layout 19            | `3c4ffa55629f`  |
| 1908   | Layout 19            | `3c4ffa55629f`  |
| 1897   | Layout 19            | `3c4ffa55629f`  |
| 1892   | Layout 19            | `3c4ffa55629f`  |
| 1886   | Layout 19            | `3c4ffa55629f`  |
| 1881   | Layout 19            | `3c4ffa55629f`  |
| 1871   | Layout 19            | `3c4ffa55629f`  |
| 1866   | Layout 19            | `3c4ffa55629f`  |
| 1862   | Layout 19            | `3c4ffa55629f`  |
| 1854   | Layout 19            | `3c4ffa55629f`  |
| 1846   | Layout 19            | `3c4ffa55629f`  |
| 1838   | Layout 19            | `3c4ffa55629f`  |
| 1832   | Layout 19            | `3c4ffa55629f`  |
| 1826   | Layout 19            | `3c4ffa55629f`  |
| 1822   | Layout 19            | `3c4ffa55629f`  |
| 1818   | Layout 19            | `3c4ffa55629f`  |
| 1804   | Layout 18            | `3c4ffa55629f`  |
| 1794   | Layout 18            | `3c4ffa55629f`  |
| 1790   | Layout 18            | `3c4ffa55629f`  |
| 1784   | Layout 18            | `3c4ffa55629f`  |
| 1774   | Layout 18            | `3c4ffa55629f`  |
| 1771   | Layout 18            | `3c4ffa55629f`  |
| 1762   | Layout 18            | `3c4ffa55629f`  |
| 1759   | Layout 18            | `3c4ffa55629f`  |
| 1754   | Layout 18            | `3c4ffa55629f`  |
| 1749   | Layout 17            | `3c4ffa55629f`  |
| 1743   | Layout 17            | `3c4ffa55629f`  |
| 1737   | Layout 17            | `3c4ffa55629f`  |
| 1731   | Layout 17            | `3c4ffa55629f`  |
| 1725   | Layout 17            | `3c4ffa55629f`  |
| 1717   | Layout 17            | `3c4ffa55629f`  |
| 1710   | Layout 17            | `3c4ffa55629f`  |
| 1704   | Layout 17            | `3c4ffa55629f`  |
| 1698   | Layout 17            | `3c4ffa55629f`  |
| 1690   | Layout 17            | `3c4ffa55629f`  |
| 1685   | Layout 17            | `3c4ffa55629f`  |
| 1680   | Layout 17            | `3c4ffa55629f`  |
| 1674   | Layout 17            | `3c4ffa55629f`  |
| 1668   | Layout 16            | `3c4ffa55629f`  |
| 1659   | Layout 16            | `3c4ffa55629f`  |
| 1649   | Layout 16            | `3c4ffa55629f`  |
| 1642   | Layout 16            | `3c4ffa55629f`  |
| 1636   | Layout 16            | `3c4ffa55629f`  |
| 1628   | Layout 16            | `3c4ffa55629f`  |
| 1622   | Layout 16            | `3c4ffa55629f`  |
| 1614   | Layout 16            | `3c4ffa55629f`  |
| 1608   | Layout 16            | `3c4ffa55629f`  |
| 1602   | Layout 16            | `3c4ffa55629f`  |
| 1598   | Layout 16            | `3c4ffa55629f`  |
| 1594   | Layout 16            | `3c4ffa55629f`  |
| 1590   | Layout 16            | `3c4ffa55629f`  |
| 1587   | Layout 16            | `3c4ffa55629f`  |
| 1584   | Layout 16            | `3c4ffa55629f`  |
| 1579   | Layout 16            | `3c4ffa55629f`  |
| 1572   | Layout 16            | `3c4ffa55629f`  |
| 1565   | Layout 16            | `3c4ffa55629f`  |
| 1559   | Layout 15            | `3c4ffa55629f`  |
| 1554   | Layout 15            | `3c4ffa55629f`  |
| 1547   | Layout 15            | `3c4ffa55629f`  |
| 1537   | Layout 15            | `3c4ffa55629f`  |
| 1529   | Layout 15            | `3c4ffa55629f`  |
| 1524   | Layout 15            | `3c4ffa55629f`  |
| 1519   | Layout 15            | `3c4ffa55629f`  |
| 1509   | Layout 14            | `3c4ffa55629f`  |
| 1506   | Layout 14            | `3c4ffa55629f`  |
| 1504   | Layout 14            | `3c4ffa55629f`  |
| 1500   | Layout 13            | `3c4ffa55629f`  |
| 1493   | Layout 13            | `3c4ffa55629f`  |
| 1489   | Layout 13            | `3c4ffa55629f`  |
| 1485   | Layout 13            | `3c4ffa55629f`  |
| 1481   | Layout 13            | `3c4ffa55629f`  |
| 1474   | Layout 13            | `3c4ffa55629f`  |
| 1466   | Layout 12            | `3c4ffa55629f`  |
| 1462   | Layout 12            | `3c4ffa55629f`  |
| 1459   | Layout 12            | `3c4ffa55629f`  |
| 1453   | Layout 12            | `3c4ffa55629f`  |
| 1450   | Layout 12            | `3c4ffa55629f`  |
| 1445   | Layout 12            | `3c4ffa55629f`  |
| 1439   | Layout 12            | `3c4ffa55629f`  |
| 1433   | Layout 11            | `3c4ffa55629f`  |
| 1430   | Layout 10            | `3c4ffa55629f`  |
| 1426   | Layout 10            | `3c4ffa55629f`  |
| 1421   | Layout 10            | `3c4ffa55629f`  |
| 1417   | Layout 9             | `3c4ffa55629f`  |
| 1416   | Layout 9             | `3c4ffa55629f`  |
| 1409   | Layout 9             | `3c4ffa55629f`  |
| 1405   | Layout 9             | `3c4ffa55629f`  |
| 1401   | Layout 9             | `3c4ffa55629f`  |
| 1396   | Layout 9             | `3c4ffa55629f`  |
| 1391   | Layout 9             | `3c4ffa55629f`  |
| 1390   | Layout 9             | `3c4ffa55629f`  |
| 1386   | Layout 9             | `3c4ffa55629f`  |
| 1381   | Layout 8             | `3c4ffa55629f`  |
| 1379   | Layout 8             | `3c4ffa55629f`  |
| 1372   | Layout 8             | `3c4ffa55629f`  |
| 1366   | Layout 8             | `3c4ffa55629f`  |
| 1364   | Layout 8             | `3c4ffa55629f`  |
| 1363   | Layout 8             | `3c4ffa55629f`  |
| 1360   | Layout 8             | `3c4ffa55629f`  |
| 1358   | Layout 8             | `3c4ffa55629f`  |
| 1355   | Layout 8             | `3c4ffa55629f`  |
| 1351   | Layout 8             | `3c4ffa55629f`  |
| 1348   | Layout 8             | `3c4ffa55629f`  |
| 1346   | Layout 8             | `3c4ffa55629f`  |
| 1341   | Layout 7             | `3c4ffa55629f`  |
| 1340   | Layout 7             | `3c4ffa55629f`  |
| 1338   | Layout 7             | `3c4ffa55629f`  |
| 1335   | Layout 7             | `3c4ffa55629f`  |
| 1333   | Layout 8             | `3c4ffa55629f`  |
| 1329   | Layout 8             | `3c4ffa55629f`  |
| 1327   | Layout 8             | `3c4ffa55629f`  |
| 1324   | Layout 8             | `3c4ffa55629f`  |
| 1321   | Layout 8             | `3c4ffa55629f`  |
| 1319   | Layout 8             | `3c4ffa55629f`  |
| 1318   | Layout 8             | `3c4ffa55629f`  |
| 1316   | Layout 8             | `3c4ffa55629f`  |
| 1313   | Layout 8             | `3c4ffa55629f`  |
| 1311   | Layout 8             | `3c4ffa55629f`  |
| 1309   | Layout 8             | `3c4ffa55629f`  |
| 1304   | Layout 8             | `3c4ffa55629f`  |
| 1292   | Layout 8             | `3c4ffa55629f`  |
| 1286   | Layout 8             | `3c4ffa55629f`  |
| 1280   | Layout 6             | `3c4ffa55629f`  |
| 1276   | Layout 6             | `3c4ffa55629f`  |
| 1267   | Layout 6             | `3c4ffa55629f`  |
| 1261   | Layout 6             | `3c4ffa55629f`  |
| 1256   | Layout 6             | `3c4ffa55629f`  |
| 1250   | Layout 6             | `3c4ffa55629f`  |
| 1246   | Layout 6             | `3c4ffa55629f`  |
| 1239   | Layout 6             | `3c4ffa55629f`  |
| 1230   | Layout 6             | `3c4ffa55629f`  |
| 1226   | Layout 6             | `3c4ffa55629f`  |
| 1220   | Layout 6             | `3c4ffa55629f`  |
| 1217   | Layout 6             | `3c4ffa55629f`  |
| 1211   | Layout 6             | `3c4ffa55629f`  |
| 1210   | Layout 6             | `3c4ffa55629f`  |
| 1208   | Layout 6             | `3c4ffa55629f`  |
| 1203   | Layout 6             | `3c4ffa55629f`  |
| 1197   | Layout 6             | `3c4ffa55629f`  |
| 1194   | Layout 6             | `3c4ffa55629f`  |
| 1192   | Layout 6             | `3c4ffa55629f`  |
| 1187   | Layout 6             | `3c4ffa55629f`  |
| 1183   | Layout 5             | `3c4ffa55629f`  |
| 1177   | Layout 5             | `3c4ffa55629f`  |
| 1173   | Layout 5             | `3c4ffa55629f`  |
| 1167   | Layout 5             | `3c4ffa55629f`  |
| 1164   | Layout 5             | `3c4ffa55629f`  |
| 1156   | Layout 5             | `3c4ffa55629f`  |
| 1149   | Layout 5             | `3c4ffa55629f`  |
| 1144   | Layout 5             | `3c4ffa55629f`  |
| 1137   | Layout 5             | `3c4ffa55629f`  |
| 1132   | Layout 5             | `3c4ffa55629f`  |
| 1127   | Layout 5             | `3c4ffa55629f`  |
| 1122   | Layout 5             | `3c4ffa55629f`  |
| 1118   | Layout 5             | `3c4ffa55629f`  |
| 1114   | Layout 4             | `3c4ffa55629f`  |
| 1109   | Layout 4             | `3c4ffa55629f`  |
| 1102   | Layout 4             | `3c4ffa55629f`  |
| 1096   | Layout 4             | `3c4ffa55629f`  |
| 1088   | Layout 3             | `3c4ffa55629f`  |
| 1081   | Layout 3             | `3c4ffa55629f`  |
| 1076   | Layout 2             | `3c4ffa55629f`  |
| 1069   | Layout 2             | `3c4ffa55629f`  |
| 1064   | Layout 2             | `3c4ffa55629f`  |
| 1058   | Layout 2             | `3c4ffa55629f`  |
| 1051   | Layout 2             | `3c4ffa55629f`  |
| 1044   | Layout 2             | `3c4ffa55629f`  |
| 1036   | Layout 1             | `3c4ffa55629f`  |
| 1026   | Layout 1             | `3c4ffa55629f`  |
| 1016   | Layout 2             | `3c4ffa55629f`  |
| 1009   | Layout 2             | `3c4ffa55629f`  |
| 1005   | Layout 2             | `3c4ffa55629f`  |
| 1000   | Layout 2             | `3c4ffa55629f`  |
| 998    | Layout 2             | `3c4ffa55629f`  |
| 990    | Layout 2             | `3c4ffa55629f`  |
| 979    | Layout 2             | `3c4ffa55629f`  |
| 972    | No documented layout | `3c4ffa55629f`  |
| 963    | No documented layout | `3c4ffa55629f`  |
| 955    | No documented layout | `3c4ffa55629f`  |
| 946    | No documented layout | `3c4ffa55629f`  |
| 938    | No documented layout | `3c4ffa55629f`  |
| 927    | No documented layout | `3c4ffa55629f`  |
| 911    | No documented layout | `3c4ffa55629f`  |
| 904    | No documented layout | `3c4ffa55629f`  |
| 899    | No documented layout | `3c4ffa55629f`  |
| 894    | No documented layout | `3c4ffa55629f`  |
| 885    | No documented layout | `3c4ffa55629f`  |
| 879    | No documented layout | `3c4ffa55629f`  |
| 872    | No documented layout | `3c4ffa55629f`  |
| 864    | No documented layout | `3c4ffa55629f`  |
| 855    | No documented layout | `3c4ffa55629f`  |
| 853    | No documented layout | `3c4ffa55629f`  |
| 845    | No documented layout | `3c4ffa55629f`  |
| 837    | No documented layout | `3c4ffa55629f`  |
| 829    | No documented layout | `3c4ffa55629f`  |
| 822    | No documented layout | `3c4ffa55629f`  |
| 814    | No documented layout | `3c4ffa55629f`  |
| 805    | No documented layout | `3c4ffa55629f`  |
| 794    | No documented layout | `3c4ffa55629f`  |
| 787    | No documented layout | `3c4ffa55629f`  |
| 780    | No documented layout | `3c4ffa55629f`  |
| 771    | No documented layout | `3c4ffa55629f`  |
| 760    | No documented layout | `3c4ffa55629f`  |
| 748    | No documented layout | `3c4ffa55629f`  |
| 741    | No documented layout | `3c4ffa55629f`  |
| 736    | No documented layout | `3c4ffa55629f`  |
| 731    | No documented layout | `3c4ffa55629f`  |
| 723    | No documented layout | `3c4ffa55629f`  |
| 711    | No documented layout | `3c4ffa55629f`  |
| 707    | No documented layout | `3c4ffa55629f`  |
| 697    | No documented layout | `3c4ffa55629f`  |
| 689    | No documented layout | `3c4ffa55629f`  |
| 683    | No documented layout | `3c4ffa55629f`  |
| 678    | No documented layout | `3c4ffa55629f`  |
| 670    | No documented layout | `3c4ffa55629f`  |
| 661    | No documented layout | `3c4ffa55629f`  |
| 656    | No documented layout | `3c4ffa55629f`  |
| 652    | No documented layout | `3c4ffa55629f`  |
| 643    | No documented layout | `3c4ffa55629f`  |
| 637    | No documented layout | `3c4ffa55629f`  |
| 630    | No documented layout | `3c4ffa55629f`  |
| 627    | No documented layout | `3c4ffa55629f`  |
| 621    | No documented layout | `3c4ffa55629f`  |
| 617    | No documented layout | `3c4ffa55629f`  |
| 615    | No documented layout | `3c4ffa55629f`  |
| 606    | No documented layout | `3c4ffa55629f`  |
| 599    | No documented layout | `3c4ffa55629f`  |
| 592    | No documented layout | `3c4ffa55629f`  |
| 586    | No documented layout | `3c4ffa55629f`  |
| 577    | No documented layout | `3c4ffa55629f`  |
| 569    | No documented layout | `3c4ffa55629f`  |
| 561    | No documented layout | `3c4ffa55629f`  |
| 554    | No documented layout | `3c4ffa55629f`  |
| 542    | No documented layout | `3c4ffa55629f`  |
| 532    | No documented layout | `3c4ffa55629f`  |
| 531    | No documented layout | `3c4ffa55629f`  |
| 526    | No documented layout | `3c4ffa55629f`  |
| 521    | No documented layout | `3c4ffa55629f`  |
| 517    | No documented layout | `3c4ffa55629f`  |
| 510    | No documented layout | `3c4ffa55629f`  |
| 508    | No documented layout | `3c4ffa55629f`  |
| 504    | No documented layout | `3c4ffa55629f`  |
| 497    | No documented layout | `3c4ffa55629f`  |
| 491    | No documented layout | `3c4ffa55629f`  |
| 485    | No documented layout | `3c4ffa55629f`  |
| 478    | No documented layout | `3c4ffa55629f`  |
| 472    | No documented layout | `3c4ffa55629f`  |
| 466    | No documented layout | `3c4ffa55629f`  |
| 457    | No documented layout | `3c4ffa55629f`  |
| 452    | No documented layout | `3c4ffa55629f`  |
| 449    | No documented layout | `3c4ffa55629f`  |
| 435    | No documented layout | `3c4ffa55629f`  |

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

## Layout 39

Client 3561 and later. The character keys of Order Fields are u32, the only
change from Layout 38. On client 3561 all 8,175 charts and the PcRaw file read
to their last byte: 8,159 charts with this layout and 16 with an older one
(see Notes).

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
| `unknown_entries+0x00` | u64 | buff_effect_row_count | |
| `unknown_entries+0x08` | Buff Effect Row[buff_effect_row_count] | buff_effect_rows | See Buff Effect Row |
| `buff_effect_rows+0x00` | u32 | unknown_str_ref | A name such as `PC_FX_2_Ranger` or `Object_Script_CashShop` |
| `buff_effect_rows+0x04` | u32 | unknown_buff_effect_rows_04 | |
| `buff_effect_rows+0x08` | u8 | str_ref_count | |
| `buff_effect_rows+0x09` | u32[str_ref_count] | unknown_str_refs | |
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
tables of the class charts (read by the game code of client 1784). It reads to its last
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
| `+0x00` | u32 | effect_key | Unique in the chart; what the Buff Effect Rows point at |
| `+0x04` | Effect Data | data | |

### Effect Data (variable: 132 bytes + attachments)

What one effect shows. The field names are those of the 2016 client's debug
symbols, whose effect struct has the same members in the same order, and
the decompiled version 1784 game code uses the fields as named.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | switch_id_ref | The name the switch events turn the effect on and off by, such as `ChainLightning01_PPM`. Empty on all 129,037 effect events of the client 3561 PcRaw file |
| `+0x04` | u32 | effect_file_ref | One or more effect files, such as `CO_Empty`. See Effect File Names |
| `+0x08` | u64 | parameter_size | `116` on every effect read (93,857 effect events of the 1784 PcRaw file included); `106` and `115` in Layout 17. The loader copies the bytes over a fixed block of the effect object |
| `+0x10` | f32[3] | scale_random | `1.0`, `1.0`, `1.0` on every effect read |
| `+0x1C` | f32[3] | angle_random | Radians, `0` on all but one effect of the PcRaw files of clients 1784 and 3561, which has y `6.283` and is the only one with flag bit 8 |
| `+0x28` | f32[3] | rotation_adder | Radians |
| `+0x34` | f32[3] | init_rotation | Radians |
| `+0x40` | f32 | fresnel | `1.0` on every effect read |
| `+0x44` | f32 | distance_fade | `0` on most effects, `-10000` or `-8000` on most of the others |
| `+0x48` | f32 | soft_distance | `-1` when not set |
| `+0x4C` | f32 | light_intensity | The effect has a light when this is above `0`, and `-1` when it has none |
| `+0x50` | f32 | light_size | How far the light reaches, `-1` without a light |
| `+0x54` | f32 | light_near | The light's near distance, `1.0` on every effect read |
| `+0x58` | f32[3] | light_color | Red, green and blue from `0` to `1` |
| `+0x64` | f32 | light_lifetime | `100000000` without a light |
| `+0x68` | f32 | light_on_time | |
| `+0x6C` | f32 | light_off_time | |
| `+0x70` | f32 | opacity | `0` when not set |
| `+0x74` | Effect Ray | ray | |
| `+0x7D` | u8 | part_index | Equipment whose own effect file replaces `effect_file_ref`: `0` none, `2` the left hand weapon, only on the fishing rod effects |
| `+0x7E` | u8 | angle_type | `0` uses the attachment's angle, `1` none, `2` the character's. `0` on every effect read |
| `+0x7F` | u8 | bone_rotation_type | Whether the effect turns with its bone: `0` no, `1` yes, `2` once, at the start |
| `+0x80` | u8 | attachment_count | Byte `0x70` of the parameters; the loader reads this many attachments |
| `+0x81` | u8 | is_ignore | `1` keeps the effect when the player's options hide the effects of others |
| `+0x82` | u16 | flags | See Effect Flags |
| `+0x84` | Effect Attachment[attachment_count] | attachments | One copy of the effect each |

### Effect Ray (9 bytes)

Where a chain or rope effect ends when it has no target.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | f32 | length | The effect ends this far ahead of the character, or at the first obstacle |
| `+0x04` | f32 | height | Added to the character's height for the start of the ray |
| `+0x08` | u8 | is_used | `1` on the 34 effects of Ranger's client 3561 chart and the PcRaw file that have a length, such as `PFW_ARO_Grab` |

### Effect Attachment (56 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | f32[3] | scale | |
| `+0x0C` | f32[3] | position | Offset from the bone, or from the character without a bone |
| `+0x18` | f32[3] | angle | Radians |
| `+0x24` | f32[3] | distance | A second offset, applied before the angle, so it turns with it |
| `+0x30` | u32 | bone_ref | A bone name, such as `Bip01` or `Bip01 Spine1`, or empty |
| `+0x34` | f32 | speed | Playback speed, multiplied by the action's speed with flag bit 3 |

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

### Buff Effect Row (20 bytes)

The effects a buff shows on the character. The row number is the buff's
[`effect_name`](../dbss/buff_dbss.md#buff-effect-rows), and row `0` is empty.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32[5] | effect_keys | `effect_key` of up to five Effect entries of the same chart, `0` for an empty place. One or two keys per class chart have no Effect entry (clients 1319 to 3561) |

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

One condition of a Condition Set's `extra_condition_list`. The client reads the
fields after `kind` according to its value. The field names are those of kind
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
| `+0x18` | Attack Parameters if first_data_size = 220 | attack_parameters | |
| `attack_parameters+0x00` | Attack Parameters 222 if first_data_size = 222 | attack_parameters_222 | |
| `attack_parameters_222+0x00` | bytes[first_data_size] if first_data_size != 220 and first_data_size != 222 | unknown_first_data | |

### Attack Arrow Fields (variable: 60 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | Attack Parameters if first_data_size = 220 | attack_parameters | |
| `attack_parameters+0x00` | Attack Parameters 222 if first_data_size = 222 | attack_parameters_222 | |
| `attack_parameters_222+0x00` | bytes[first_data_size] if first_data_size != 220 and first_data_size != 222 | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |
| `unknown_first_data+0x04` | u32 | unknown_unknown_first_data_04 | |
| `unknown_first_data+0x08` | u32 | unknown_unknown_first_data_08 | |
| `unknown_first_data+0x0C` | u32 | unknown_unknown_first_data_0c | |
| `unknown_first_data+0x10` | u32 | unknown_unknown_first_data_10 | |
| `unknown_first_data+0x14` | u32 | unknown_unknown_first_data_14 | |
| `unknown_first_data+0x18` | u32 | unknown_unknown_first_data_18 | |
| `unknown_first_data+0x1C` | u64 | second_data_size | |
| `unknown_first_data+0x24` | Attack Arrow Parameters if second_data_size = 218 | arrow_parameters | |
| `arrow_parameters+0x00` | Attack Arrow Parameters 216 if second_data_size = 216 | arrow_parameters_216 | |
| `arrow_parameters_216+0x00` | bytes[second_data_size] if second_data_size != 218 and second_data_size != 216 | unknown_second_data | |

### Attack Arrow Skill Fields (variable: 70 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | Attack Parameters if first_data_size = 220 | attack_parameters | |
| `attack_parameters+0x00` | Attack Parameters 222 if first_data_size = 222 | attack_parameters_222 | |
| `attack_parameters_222+0x00` | bytes[first_data_size] if first_data_size != 220 and first_data_size != 222 | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |
| `unknown_first_data+0x04` | u32 | unknown_unknown_first_data_04 | |
| `unknown_first_data+0x08` | u32 | unknown_unknown_first_data_08 | |
| `unknown_first_data+0x0C` | u32 | unknown_unknown_first_data_0c | |
| `unknown_first_data+0x10` | u32 | unknown_unknown_first_data_10 | |
| `unknown_first_data+0x14` | u32 | unknown_unknown_first_data_14 | |
| `unknown_first_data+0x18` | u32 | unknown_unknown_first_data_18 | |
| `unknown_first_data+0x1C` | u64 | second_data_size | |
| `unknown_first_data+0x24` | Attack Arrow Parameters if second_data_size = 218 | arrow_parameters | |
| `arrow_parameters+0x00` | Attack Arrow Parameters 216 if second_data_size = 216 | arrow_parameters_216 | |
| `arrow_parameters_216+0x00` | bytes[second_data_size] if second_data_size != 218 and second_data_size != 216 | unknown_second_data | |
| `unknown_second_data+0x00` | u64 | third_data_size | |
| `unknown_second_data+0x08` | Attack Skill Parameters if third_data_size = 42 | skill_parameters | |
| `skill_parameters+0x00` | Attack Skill Parameters 40 if third_data_size = 40 | skill_parameters_40 | |
| `skill_parameters_40+0x00` | bytes[third_data_size] if third_data_size != 42 and third_data_size != 40 | unknown_third_data | |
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
| `+0x18` | Attack Parameters if first_data_size = 220 | attack_parameters | |
| `attack_parameters+0x00` | Attack Parameters 222 if first_data_size = 222 | attack_parameters_222 | |
| `attack_parameters_222+0x00` | bytes[first_data_size] if first_data_size != 220 and first_data_size != 222 | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |
| `unknown_first_data+0x04` | u32 | unknown_unknown_first_data_04 | |
| `unknown_first_data+0x08` | u32 | unknown_unknown_first_data_08 | |
| `unknown_first_data+0x0C` | u32 | unknown_unknown_first_data_0c | |
| `unknown_first_data+0x10` | u32 | unknown_unknown_first_data_10 | |
| `unknown_first_data+0x14` | u32 | unknown_unknown_first_data_14 | |
| `unknown_first_data+0x18` | u32 | unknown_unknown_first_data_18 | |
| `unknown_first_data+0x1C` | u64 | second_data_size | |
| `unknown_first_data+0x24` | Attack Arrow Parameters if second_data_size = 218 | arrow_parameters | |
| `arrow_parameters+0x00` | Attack Arrow Parameters 216 if second_data_size = 216 | arrow_parameters_216 | |
| `arrow_parameters_216+0x00` | bytes[second_data_size] if second_data_size != 218 and second_data_size != 216 | unknown_second_data | |
| `unknown_second_data+0x00` | u64 | third_data_size | |
| `unknown_second_data+0x08` | Attack Skill Parameters if third_data_size = 42 | skill_parameters | |
| `skill_parameters+0x00` | Attack Skill Parameters 40 if third_data_size = 40 | skill_parameters_40 | |
| `skill_parameters_40+0x00` | bytes[third_data_size] if third_data_size != 42 and third_data_size != 40 | unknown_third_data | |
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
| `+0x18` | Attack Parameters if first_data_size = 220 | attack_parameters | |
| `attack_parameters+0x00` | Attack Parameters 222 if first_data_size = 222 | attack_parameters_222 | |
| `attack_parameters_222+0x00` | bytes[first_data_size] if first_data_size != 220 and first_data_size != 222 | unknown_first_data | |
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
| `+0x18` | Attack Parameters if first_data_size = 220 | attack_parameters | |
| `attack_parameters+0x00` | Attack Parameters 222 if first_data_size = 222 | attack_parameters_222 | |
| `attack_parameters_222+0x00` | bytes[first_data_size] if first_data_size != 220 and first_data_size != 222 | unknown_first_data | |
| `unknown_first_data+0x00` | u64 | second_data_size | |
| `unknown_first_data+0x08` | Attack Skill Parameters if second_data_size = 42 | skill_parameters | |
| `skill_parameters+0x00` | Attack Skill Parameters 40 if second_data_size = 40 | skill_parameters_40 | |
| `skill_parameters_40+0x00` | bytes[second_data_size] if second_data_size != 42 and second_data_size != 40 | unknown_second_data | |
| `unknown_second_data+0x00` | u8 | unknown_unknown_second_data_00 | |

### Attack Skill Simple Fields (variable: 40 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | Attack Parameters if first_data_size = 220 | attack_parameters | |
| `attack_parameters+0x00` | Attack Parameters 222 if first_data_size = 222 | attack_parameters_222 | |
| `attack_parameters_222+0x00` | bytes[first_data_size] if first_data_size != 220 and first_data_size != 222 | unknown_first_data | |
| `unknown_first_data+0x00` | u64 | second_data_size | |
| `unknown_first_data+0x08` | Attack Skill Parameters if second_data_size = 42 | skill_parameters | |
| `skill_parameters+0x00` | Attack Skill Parameters 40 if second_data_size = 40 | skill_parameters_40 | |
| `skill_parameters_40+0x00` | bytes[second_data_size] if second_data_size != 42 and second_data_size != 40 | unknown_second_data | |
| `unknown_second_data+0x00` | u64 | list_count | |
| `unknown_second_data+0x08` | U32 List[list_count] | unknown_lists | |

### Attack Parameters (220 bytes)

Attack Parameters 222 without `stun_gauge`. The class charts of clients 1784
and 3561 share 14,381 attack events, paired by package path, action hash, event
type and condition text. Each field below that is not at its most common value
on client 1784 has the same value on client 3561 on at least 94% of them.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_type | See Attack Parameters 222 |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | attack_angle | See Attack Parameters 222 |
| `+0x0C` | bytes[4] | unknown_0c | |
| `+0x10` | f32[3] | attack_field | See Attack Parameters 222 |
| `+0x1C` | f32 | push_distance | See Attack Parameters 222 |
| `+0x20` | bytes[12] | unknown_20 | |
| `+0x2C` | f32 | push_angle | See Attack Parameters 222 |
| `+0x30` | u8 | push_direction_type | See Attack Parameters 222 |
| `+0x31` | bytes[3] | unknown_31 | |
| `+0x34` | f32 | turn_angle | See Attack Parameters 222 |
| `+0x38` | bytes[8] | unknown_38 | |
| `+0x40` | f32 | bomb_attack_angle | See Attack Parameters 222 |
| `+0x44` | i32 | damage_division_min_rate | See Attack Parameters 222 |
| `+0x48` | i32 | damage_division_dec_rate | See Attack Parameters 222 |
| `+0x4C` | u8 | damage_division_type | See Attack Parameters 222 |
| `+0x4D` | bytes[95] | unknown_4d | |
| `+0xAC` | f32 | bomb_attack_height | See Attack Parameters 222 |
| `+0xB0` | u16 | attack_length | See Attack Parameters 222 |
| `+0xB2` | u16 | bomb_attack_length | See Attack Parameters 222 |
| `+0xB4` | u16 | attack_length_min | See Attack Parameters 222 |
| `+0xB6` | bytes[2] | unknown_b6 | |
| `+0xB8` | i16 | attack_position_x | See Attack Parameters 222 |
| `+0xBA` | i16 | attack_position_z | See Attack Parameters 222 |
| `+0xBC` | bytes[20] | unknown_bc | |
| `+0xD0` | u8 | weapon_hand_type | See Attack Parameters 222 |
| `+0xD1` | u8 | attack_position_type | See Attack Parameters 222 |
| `+0xD2` | bytes[3] | unknown_d2 | |
| `+0xD5` | u8 | attackable_count | See Attack Parameters 222 |
| `+0xD6` | u8 | attackable_count_for_non_player | See Attack Parameters 222 |
| `+0xD7` | bytes[5] | unknown_d7 | |

### Attack Parameters 222 (222 bytes)

The parameters on clients 1710 to 2923. The fields were matched against the
summaries for client 1784 that Layout 18 describes. The attack events of an
action were paired with the attack entries of its summary by order, where count,
types and condition text agree: 52,218 different events. The Notes name the
summary attribute and count the events with it on which the field holds its value.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_type | `TargetType`, a bit mask: `0x01` Self, `0x02` Catchee, `0x10` Monster, `0x20` AllyPlayer, `0x40` AllyOtherPlayer, `0x80` NonAllyPlayer, `0x0200` Enemy, `0x4000` VehicleHorse, `0x80000000` NonAllyVehicle. EnemyLordOrKingsTent and EnemyBarricade always come together, as `0x100000` and `0x200000` |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | attack_angle | `AttackAngle` in radians on 30,905 of 31,010, pi without it on 20,977 of 21,208 |
| `+0x0C` | bytes[4] | unknown_0c | |
| `+0x10` | f32[3] | attack_field | `AttackField`, three lengths, on at least 762 of 831 each |
| `+0x1C` | f32 | push_distance | `PushDistance` on 12,846 of 12,909 |
| `+0x20` | bytes[12] | unknown_20 | |
| `+0x2C` | f32 | push_angle | `PushAngle` in radians on 1,184 of 1,206 |
| `+0x30` | u8 | push_direction_type | `PushDirectionType` on 3,231 of 3,233: `1` AttackerToAttackee, `2` Attacker |
| `+0x31` | bytes[3] | unknown_31 | |
| `+0x34` | f32 | turn_angle | `TurnAngle` in radians on 3,847 of 3,852 |
| `+0x38` | bytes[8] | unknown_38 | |
| `+0x40` | f32 | bomb_attack_angle | `BombAttackAngle` in radians on 489 of 527, pi without it |
| `+0x44` | i32 | damage_division_min_rate | `DamageDivisionMinRate` on all 2,169, in 1/10,000 of a percent: `700000` is 70 |
| `+0x48` | i32 | damage_division_dec_rate | `DamageDivisionDecRate` on all 2,169, as `damage_division_min_rate` |
| `+0x4C` | u8 | damage_division_type | `DamageDivisionType` on all 2,169: `1` Equal, `2` Decrease |
| `+0x4D` | bytes[95] | unknown_4d | |
| `+0xAC` | f32 | bomb_attack_height | `BombAttackHeight` on 340 of 360 |
| `+0xB0` | u16 | attack_length | `AttackLength` on 49,039 of 49,423, `200` on most events without it |
| `+0xB2` | u16 | bomb_attack_length | `BombAttackLength` on 19,142 of 19,593 |
| `+0xB4` | u16 | attack_length_min | `AttackLengthMin` on all 49 |
| `+0xB6` | bytes[2] | unknown_b6 | |
| `+0xB8` | i16 | attack_position_x | `AttackPositionX` on 4,003 of 4,066 |
| `+0xBA` | i16 | attack_position_z | `AttackPositionZ` on 18,512 of 18,774 |
| `+0xBC` | bytes[16] | unknown_bc | |
| `+0xCC` | u16 | stun_gauge | `StunGuage` on 546 of 547 |
| `+0xCE` | bytes[4] | unknown_ce | |
| `+0xD2` | u8 | weapon_hand_type | `WeaponHandType` on 52,195 of 52,218: `0` None, `1` Right, `2` Left, `4` Both, `5` AwakenAndLeft |
| `+0xD3` | u8 | attack_position_type | `AttackPositionType` on 52,111 of 52,218: `0` none, `1` TargetPosition, `2` SettedPosition, `4` FindedTarget |
| `+0xD4` | bytes[3] | unknown_d4 | |
| `+0xD7` | u8 | attackable_count | `AttackableCount` on 52,145 of 52,218 |
| `+0xD8` | u8 | attackable_count_for_non_player | `AttackableCountForNonPlayer` on 52,145 of 52,218. It differs from `attackable_count` on one event |
| `+0xD9` | bytes[5] | unknown_d9 | |

### Attack Skill Parameters (42 bytes)

The skill an attack applies and which of its buffs, on clients 2319 and later.
The four lists have the same order as in Attack Skill Parameters 40. On the
events clients 1784 and 3561 share, `skill_no` is the same on 98% and the first
two slots of `buff_list` and `buff_list_for_player` on 78 to 82% of the ones not
at their most common value.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | i16[3] | throw_position | See Attack Skill Parameters 40 |
| `+0x06` | u16 | skill_no | See Attack Skill Parameters 40 |
| `+0x08` | bytes[2] | unknown_08 | |
| `+0x0A` | u8[11] | buff_list | See Attack Skill Parameters 40 |
| `+0x15` | u8[11] | buff_list_for_player | See Attack Skill Parameters 40 |
| `+0x20` | u8[5] | buff_list_pve | See Attack Skill Parameters 40, one slot more |
| `+0x25` | u8[5] | buff_list_pvp | See Attack Skill Parameters 40, one slot more |

### Attack Skill Parameters 40 (40 bytes)

The parameters on clients 1346 to 2313, matched as Attack Parameters 222.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | i16[3] | throw_position | `ThrowPositionX`, `ThrowPositionY`, `ThrowPositionZ` on at least 250 of 253 each |
| `+0x06` | u16 | skill_no | `SkillNo` on 50,884 of 51,492 |
| `+0x08` | bytes[2] | unknown_08 | |
| `+0x0A` | u8[11] | buff_list | `BufList` on 43,465 of 46,945: slots of the skill's buffs, `0xFF` when unused |
| `+0x15` | u8[11] | buff_list_for_player | `BufListForPlayer` on 43,945 of 46,945, as `buff_list` |
| `+0x20` | u8[4] | buff_list_pve | `BufListPvE` on 6,573 of 8,699, empty on most of the others |
| `+0x24` | u8[4] | buff_list_pvp | `BufListPvP` on 6,582 of 8,720, empty on most of the others |

### Attack Arrow Parameters (218 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | f32 | arrow_height | See Attack Arrow Parameters 216 |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | arrow_move_distance | See Attack Arrow Parameters 216 |
| `+0x0C` | f32 | arrow_radius | See Attack Arrow Parameters 216 |
| `+0x10` | f32 | arrow_acc | See Attack Arrow Parameters 216 |
| `+0x14` | bytes[198] | unknown_14 | |

### Attack Arrow Parameters 216 (216 bytes)

The parameters on clients 1668 to 2743, matched as Attack Parameters 222.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | f32 | arrow_height | `ArrowHeight` on all 3,118 |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | arrow_move_distance | `ArrowMoveDistance` on 4,780 of 4,806 |
| `+0x0C` | f32 | arrow_radius | `ArrowRadius` on all 1,241, `150` without it |
| `+0x10` | f32 | arrow_acc | `ArrowAcc` on all 2,277 |
| `+0x14` | bytes[196] | unknown_14 | |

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
| `+0x01` | u32[name_count] | switch_id_refs | The `switch_id_ref` of effects of the chart |
| `switch_id_refs+0x00` | u8 | switch_type | See Effect Switch Types |
| `switch_id_refs+0x01` | u8 | switch_flags | Bit 0 shows the effect only to the player it belongs to, bit 1 is `_isAutoOff` in the 2016 client. Bit 3 is newer and not known |

### Switch Chain Fields (variable: 24 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | name_count | |
| `+0x01` | u32[name_count] | switch_id_refs | The `switch_id_ref` of effects of the chart |
| `switch_id_refs+0x00` | u8 | switch_type | See Effect Switch Types |
| `switch_id_refs+0x01` | u8 | switch_flags | Bit 0 shows the effect only to the player it belongs to, bit 1 is `_isAutoOff` in the 2016 client. Bit 3 is newer and not known |
| `switch_id_refs+0x02` | u32 | unknown_switch_id_refs_02 | |
| `switch_id_refs+0x06` | u32 | unknown_switch_id_refs_06 | |
| `switch_id_refs+0x0A` | u32 | unknown_switch_id_refs_0a | |
| `switch_id_refs+0x0E` | u64 | first_data_size | |
| `switch_id_refs+0x16` | bytes[first_data_size] | unknown_first_data | |
| `unknown_first_data+0x00` | u8 | unknown_unknown_first_data_00 | |

### Switch Change Fields (10 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | switch_id_ref | |
| `+0x04` | u32 | new_effect_file_ref | `_effectChangeName` in the 2016 client |
| `+0x08` | u8 | switch_type | See Effect Switch Types |
| `+0x09` | u8 | self_player_only | |

### Switch Target Fields (variable: 4 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | name_count | |
| `+0x01` | u32[name_count] | switch_id_refs | The `switch_id_ref` of effects of the chart |
| `switch_id_refs+0x00` | u8 | switch_type | See Effect Switch Types |
| `switch_id_refs+0x01` | u8 | switch_flags | Bit 0 shows the effect only to the player it belongs to, bit 1 is `_isAutoOff` in the 2016 client. Bit 3 is newer and not known |
| `switch_id_refs+0x02` | u8 | unknown_switch_id_refs_02 | |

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
| `effect+0x00` | u8 | self_player_only | `1` shows the effect only to the player it belongs to |
| `effect+0x01` | u8 | is_attach_ground | `1` moves the effect to the ground. `0` on every event read |
| `effect+0x02` | u8 | unknown_effect_02 | |

### Effect Ground Fields (variable: 12 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | self_player_only | `1` shows the effect only to the player it belongs to |
| `effect+0x01` | u8 | is_attach_ground | `1` moves the effect to the ground. `0` on every event read |
| `effect+0x02` | u8 | unknown_effect_02 | |
| `effect+0x03` | u32 | file_suffix_ref | The text the game adds to the ground type's effect name, such as `(T0~0~0)` |
| `effect+0x07` | u32 | ground_effect_column | Which of the five effect names of the ground type to use, `0` to `3` |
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
| `transition_indexes+0x00` | u64 | frame_event_count | |
| `transition_indexes+0x08` | u32[frame_event_count] | frame_event_indexes | Indexes of the action's Frame Events; into `pc_actionchartpackagepcraw.paac` for a class chart. All 4,166,775 in the class charts of client 1784 and all 8,327,347 of client 3561 are below that file's event count |
| `frame_event_indexes+0x00` | u64 | third_count | |
| `frame_event_indexes+0x08` | u16[third_count] | unknown_third_values | |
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
| `unknown_first_data+0x02` | u64 | second_data_size | `18` on every class chart action (client 3483); `19` in Layouts 18 to 33 |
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
those of every chart read with it.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u32 | camera_rotation_item_count | `0` to `4` |
| `records+0x04` | Camera Rotation Item[camera_rotation_item_count] | camera_rotation_items | |
| `camera_rotation_items+0x00` | u32 | guard_item_count | `0` on 55,089 of the 102,748, `1` on 47,433 (client 3537 PcRaw file) |
| `camera_rotation_items+0x04` | Guard Item[guard_item_count] | guard_items | |
| `guard_items+0x00` | u32 | third_item_count | `1` on 102,732 of the 102,748 (client 3537 PcRaw file) |
| `guard_items+0x04` | Frame Item[third_item_count] | unknown_third_items | |
| `unknown_third_items+0x00` | u64 | parameter_size | `247` on all 102,748 (client 3537 PcRaw file) |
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

The Layout 18 Element Parameters, rearranged and with smaller types. The fields were placed by value: the PcRaw files of clients 1784 and 3537 share 27,509 elements by action name and animation, and each field's Notes count the elements on which it holds the Layout 18 field's value. The frames and speeds were placed the same way between clients 1804 and 1818, where the block changed: `start_frame` holds the older value on 80,430 of the 80,450 elements both have. The other fields named after Layout 18's summary attributes were placed on clients 1818 to 2513 against client 1804 and here against client 2513: on the 42,848 elements clients 2513 and 3561 share, each value of the mount and ship fields, `sub_resource_type` and `battle_aimed_action_type` that is not the default is the same. The field meanings are Layout 18's.

The fields without a summary attribute take their names from the action struct in the 2016 client's debug symbols. Its members have the same order, and the values its constructor sets are the ones most elements hold. They were placed here by comparing the PcRaw files of clients 1784, 1818, 2335, 2372, 2510, 2513, 2919, 3258 and 3561 one after the other. Counts without a client number are the 103,097 elements of the client 3561 PcRaw file.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | Bits. `0x200` on all but 60 elements, which have `0x20` |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | rotation | Same value as on client 1784 on 27,501 |
| `+0x0C` | f32 | rotation_vertical | |
| `+0x10` | f32 | rotation_speed | Radians per second, `15.708` (900 degrees) by default. Same value as on client 1784 on 43,752 of 43,908 |
| `+0x14` | f32 | rotation_look | Radians, `0` on all but 6 |
| `+0x18` | f32[4] | attach_bone_offset | `0`, `0`, `0`, `1` on all 103,097 |
| `+0x28` | f32 | terminal_speed | The highest falling speed, `-1800` by default |
| `+0x2C` | f32 | time_to_terminal_speed | Seconds, `0.5` by default |
| `+0x30` | f32 | unknown_30 | `20` on 103,040 |
| `+0x34` | f32 | jump_height_scale | `-1` when not set |
| `+0x38` | u32 | action_time_bar_color | ARGB, `0xFFFFFFFF` by default |
| `+0x3C` | f32 | camera_yaw_lock_limit | Radians, pi by default |
| `+0x40` | f32 | camera_yaw_lock_offset | Radians |
| `+0x44` | u32 | remain_sound_id_bits | One bit per sound ID, on 860 elements |
| `+0x48` | f32 | unknown_48 | |
| `+0x4C` | f32 | unknown_4c | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | varied_speed_rate | |
| `+0x58` | bytes[4] | unknown_58 | |
| `+0x5C` | u16 | skill_no | Same value as on client 1784 on 27,379; a u16 here, an i32 in Layout 18. All 19,075 non-zero values of the 102,748 elements of the client 3537 PcRaw file are keys of that client's skill table |
| `+0x5E` | u16 | targeting_range | `2000` by default |
| `+0x60` | u16 | mouse_mode_targeting_range | `0` when not set |
| `+0x62` | i32 | apply_sp | Same value as on client 1784 on 26,694; 728 of the 815 others differ from it by a multiple of 50 (`200` to `150`) |
| `+0x66` | u16 | attack_absorb_amount | |
| `+0x68` | u16 | attack_absorb_second_amount | |
| `+0x6A` | u16[6] | attack_absorb_more_amounts | The amounts of `attack_absorb_types` 2 to 7 |
| `+0x76` | i32 | need_combine_wave_point | |
| `+0x7A` | bytes[2] | unknown_7a | |
| `+0x7C` | i16 | start_frame | Same value as on client 1784 on 26,744 of the 27,131 elements whose name and animation are on one element of each file |
| `+0x7E` | i16 | end_frame | Same value as on client 1784 on 25,995 of those 27,131. `-1` when the clip plays to its end |
| `+0x80` | i16 | start_avoid_time | `0` on the 2,246 elements with an `end_avoid_time`, `-1` on the others |
| `+0x82` | i16 | end_avoid_time | `300` to `3000` on most of the 2,246, `-1` without one |
| `+0x84` | bytes[4] | unknown_84 | |
| `+0x88` | i32 | vary_max_sp_by_vehicle | |
| `+0x8C` | bytes[2] | unknown_8c | |
| `+0x8E` | u16 | max_varied_speed | |
| `+0x90` | u16 | max_varied_speed_dup | Same value as `max_varied_speed` on every element read |
| `+0x92` | u16 | max_move_speed | |
| `+0x94` | u16 | base_varied_speed | |
| `+0x96` | bytes[4] | unknown_96 | |
| `+0x9A` | u16 | social_action_key | A u8 at the end of the block up to Layout 29 |
| `+0x9C` | u16 | animation_speed | A whole percentage: `120` is Layout 18's `1.2`. Same value as on client 1784 on 25,762 of the 27,131 |
| `+0x9E` | u16 | vehicle_rotation_rate | A whole percentage. Layout 18's value times 100 on all 43,908 |
| `+0xA0` | u16 | camera_reset_time | Hundredths of a second, `30` by default. Layout 18's value times 100 on all 43,908 |
| `+0xA2` | bytes[2] | unknown_a2 | |
| `+0xA4` | u16 | animation_speed_dup | Same value as `animation_speed` on all 102,748 elements of the client 3537 PcRaw file |
| `+0xA6` | bytes[1] | unknown_a6 | |
| `+0xA7` | u8 | aim_ik | A whole percentage. Layout 18's value times 100 on 43,902 of 43,908 |
| `+0xA8` | u8 | face_morph_weight | A whole percentage, `100` on all 103,097 |
| `+0xA9` | u8 | damage_rate | A whole percentage, as `animation_speed`. On client 3561, `90`, `85`, `80` and `75` on many attacks that hold `100` on client 2513 |
| `+0xAA` | bytes[1] | unknown_aa | |
| `+0xAB` | u8 | stamina_speed | A whole percentage, as `animation_speed`. Same value as on client 1784 on 27,106 of the 27,131 |
| `+0xAC` | u8 | varied_animation_speed | A whole percentage, as `animation_speed` |
| `+0xAD` | u8 | action_type | Same value as on client 1784 on 27,112 |
| `+0xAE` | u8 | move_direction | Same value as on client 1784 on 27,444 |
| `+0xAF` | u8 | sp_use_type | Same value as on client 1784 on 26,685 |
| `+0xB0` | bytes[1] | unknown_b0 | |
| `+0xB1` | u8[3] | reset_event_count_types | The event counters the action resets, `3` for none. `0`, `1`, `2` on 1,753 |
| `+0xB4` | u8 | apply_speed_buff_type | Same value as on client 1784 on 26,409 |
| `+0xB5` | u8 | need_buff_module | `202` on all 103,097, no buff module |
| `+0xB6` | u8 | blending_type | `5` for none |
| `+0xB7` | u8 | look_at_type | |
| `+0xB8` | u8 | tilt_type | |
| `+0xB9` | u8 | cross_hair_type | |
| `+0xBA` | u8 | camera_reset_type | |
| `+0xBB` | u8 | action_time_bar_type | |
| `+0xBC` | u8 | weight_level | `4` (none) on all 103,097 |
| `+0xBD` | u8[8] | attack_absorb_types | What each amount is taken from, `8` for none. No amount above `0` has type `8` |
| `+0xC5` | u8[8] | attack_absorb_count_types | |
| `+0xCD` | u8 | sub_resource_type | |
| `+0xCE` | u8 | damage_type_for_die_action | `15` (none) on all 103,097 |
| `+0xCF` | u8 | external_branch_type | |
| `+0xD0` | u8 | navigation_type | Same value as on client 1784 on 25,987 |
| `+0xD1` | u8 | interaction_type | |
| `+0xD2` | u8 | exp_give_to_vehicle_type | `2` (none) on all 103,097 |
| `+0xD3` | u8 | character_shape_type | `0` when standing, `6` on the `HUNKERDOWN` and swimming actions |
| `+0xD4` | u8 | vehicle_skill_key | |
| `+0xD5` | u8 | quick_time_event_type | `10` for none |
| `+0xD6` | u8 | battle_aimed_action_type | |
| `+0xD7` | bytes[1] | unknown_d7 | |
| `+0xD8` | u8 | skip_root_transition_blending | `2` on 691, most of them `RIDE_ON` and `RIDE_OFF` actions |
| `+0xD9` | u8 | idle_stance_ik | `1` on 20,367 |
| `+0xDA` | u8 | four_leg_stance_ik | `1` or `2` on 1,806 elements, most of them of mounts |
| `+0xDB` | u8 | attach_terrain_type | |
| `+0xDC` | u8 | item_access_level | Same value as on client 1784 on 26,604 |
| `+0xDD` | u8 | add_dv | `0` on all 103,097, as `add_pv` is on nearly all |
| `+0xDE` | u8 | add_pv | `0` on most elements of client 3561 that hold a value on client 2513 |
| `+0xDF` | u8 | aim_cannon | `1` or `2` on cannon and siege weapon actions |
| `+0xE0` | bytes[2] | unknown_e0 | |
| `+0xE2` | u8 | cur_servant_gear | |
| `+0xE3` | bytes[2] | unknown_e3 | |
| `+0xE5` | i8 | face_morph_index | `-1` for none |
| `+0xE6` | bytes[1] | unknown_e6 | |
| `+0xE7` | i8 | vary_wp | |
| `+0xE8` | i8 | vary_srp | |
| `+0xE9` | u8 | pet_attachable_level | `1` or `2` on idle actions of players and mounts, `3` on carriages |
| `+0xEA` | bytes[6] | unknown_ea | |
| `+0xF0` | u8[7] | action_flags | See Element Parameter Flags |

### Guard Item (17 bytes)

The guard type an action has between two frames. Up to Layout 28 it is one
byte of the parameters, for the whole action. The frames count the clip's
frames, as `start_frame` does: `BT_skill_GodSlayer_Jijoengta` plays frames 14
to 290 and has `Avoid` on 14 to 30, `Defence` on 31 to 275 and `Avoid` on 276
to 290 (client 3561). On all 226 elements with more than one item, each item
starts at the frame after the one before it (client 3537 PcRaw file).

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | guard_type | Layout 18's `guard_type` values |
| `+0x01` | i64 | start_frame | `0` on most items |
| `+0x09` | i64 | end_frame | `0x7FFFFFFFFFFFFFFF` on 44,008 of the 47,890 items (client 3537 PcRaw file): the whole action |

### Camera Rotation Item (9 bytes)

How the camera turns between two frames. Up to Layout 26 it is one byte of
the parameters, for the whole action. Of the 93,623 elements clients 2372 and
2510 share, 93,545 have the older byte as the value of their first item, or no
item where the byte is `0`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | camera_rotation | Layout 18's `camera_rotation` values, and `6` |
| `+0x01` | f32 | start_frame | `0` on most items |
| `+0x05` | f32 | end_frame | `0x5F000000` (2^63 as f32) on most items, `999.0` on the last of several |

### Frame Item (9 bytes)

A value that holds between two frames, as the Guard Item, with f32 frames.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | unknown_00 | `0` or `1` |
| `+0x01` | f32 | start_frame | `0` on most items |
| `+0x05` | f32 | end_frame | `0x5F000000` (2^63 as f32) on most items, `999.0` on the last of several |

### String Table (variable: 4 bytes + strings)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | string_count | |
| `+0x04` | pstr[string_count] | strings | Narrow (`is_wide` `0`) on the charts checked |

## Layout 38

Clients 3454 to 3537: Layout 39 with u16 character keys in Order Fields.

### Order Fields (variable: 6 bytes + values)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u16 | value_count | |
| `+0x06` | u16[value_count] | character_keys | |

## Layout 37

Clients 3387 to 3444: Layout 38 with the Layout 18 Attack Catch reader.

### Attack Catch Fields (variable: 33 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | unknown_str_ref_00 | |
| `+0x04` | u32 | unknown_str_ref_04 | |
| `+0x08` | u32 | unknown_str_ref_08 | |
| `+0x0C` | u32 | unknown_0c | |
| `+0x10` | u64 | first_data_size | |
| `+0x18` | Attack Parameters if first_data_size = 220 | attack_parameters | |
| `attack_parameters+0x00` | Attack Parameters 222 if first_data_size = 222 | attack_parameters_222 | |
| `attack_parameters_222+0x00` | bytes[first_data_size] if first_data_size != 220 and first_data_size != 222 | unknown_first_data | |
| `unknown_first_data+0x00` | u32 | unknown_unknown_first_data_00 | |
| `unknown_first_data+0x04` | u32 | unknown_unknown_first_data_04 | |
| `unknown_first_data+0x08` | u8 | unknown_unknown_first_data_08 | |

## Layout 36

Clients 3169 to 3381: Layout 37 with the sound types `0x31` to `0x41` (Sound
External `0x34` aside) as Data Fields, as in Layout 18. Clients 3169 to 3356
have 246-byte Element Parameters.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 39's table with the sound types as Data Fields.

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

### Element (variable: 84 bytes + records, items and parameters)

Layout 39's Element with two parameter sizes.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u32 | camera_rotation_item_count | |
| `records+0x04` | Camera Rotation Item[camera_rotation_item_count] | camera_rotation_items | |
| `camera_rotation_items+0x00` | u32 | guard_item_count | |
| `camera_rotation_items+0x04` | Guard Item[guard_item_count] | guard_items | |
| `guard_items+0x00` | u32 | third_item_count | |
| `guard_items+0x04` | Frame Item[third_item_count] | unknown_third_items | |
| `unknown_third_items+0x00` | u64 | parameter_size | `247` or `246` |
| `unknown_third_items+0x08` | Element Parameters if parameter_size = 247 | parameters | |
| `parameters+0x00` | Element Parameters 246 if parameter_size = 246 | parameters_246 | |
| `parameters_246+0x00` | bytes[parameter_size] if parameter_size != 247 and parameter_size != 246 | unknown_parameters | |

### Element Parameters 246 (246 bytes)

Layout 39's Element Parameters without the byte at `0xEF`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | f32 | rotation_vertical | |
| `+0x10` | f32 | rotation_speed | |
| `+0x14` | f32 | rotation_look | |
| `+0x18` | f32[4] | attach_bone_offset | |
| `+0x28` | f32 | terminal_speed | |
| `+0x2C` | f32 | time_to_terminal_speed | |
| `+0x30` | bytes[4] | unknown_30 | |
| `+0x34` | f32 | jump_height_scale | |
| `+0x38` | u32 | action_time_bar_color | |
| `+0x3C` | f32 | camera_yaw_lock_limit | |
| `+0x40` | f32 | camera_yaw_lock_offset | |
| `+0x44` | u32 | remain_sound_id_bits | |
| `+0x48` | bytes[12] | unknown_48 | |
| `+0x54` | f32 | varied_speed_rate | |
| `+0x58` | bytes[4] | unknown_58 | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | u16 | targeting_range | |
| `+0x60` | u16 | mouse_mode_targeting_range | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | u16 | attack_absorb_amount | |
| `+0x68` | u16 | attack_absorb_second_amount | |
| `+0x6A` | u16[6] | attack_absorb_more_amounts | |
| `+0x76` | i32 | need_combine_wave_point | |
| `+0x7A` | bytes[2] | unknown_7a | |
| `+0x7C` | i16 | start_frame | |
| `+0x7E` | i16 | end_frame | |
| `+0x80` | i16 | start_avoid_time | |
| `+0x82` | i16 | end_avoid_time | |
| `+0x84` | bytes[4] | unknown_84 | |
| `+0x88` | i32 | vary_max_sp_by_vehicle | |
| `+0x8C` | bytes[2] | unknown_8c | |
| `+0x8E` | u16 | max_varied_speed | |
| `+0x90` | u16 | max_varied_speed_dup | |
| `+0x92` | u16 | max_move_speed | |
| `+0x94` | u16 | base_varied_speed | |
| `+0x96` | bytes[4] | unknown_96 | |
| `+0x9A` | u16 | social_action_key | |
| `+0x9C` | u16 | animation_speed | |
| `+0x9E` | u16 | vehicle_rotation_rate | |
| `+0xA0` | u16 | camera_reset_time | |
| `+0xA2` | bytes[2] | unknown_a2 | |
| `+0xA4` | u16 | animation_speed_dup | |
| `+0xA6` | bytes[1] | unknown_a6 | |
| `+0xA7` | u8 | aim_ik | |
| `+0xA8` | u8 | face_morph_weight | |
| `+0xA9` | u8 | damage_rate | |
| `+0xAA` | bytes[1] | unknown_aa | |
| `+0xAB` | u8 | stamina_speed | |
| `+0xAC` | u8 | varied_animation_speed | |
| `+0xAD` | u8 | action_type | |
| `+0xAE` | u8 | move_direction | |
| `+0xAF` | u8 | sp_use_type | |
| `+0xB0` | bytes[1] | unknown_b0 | |
| `+0xB1` | u8[3] | reset_event_count_types | |
| `+0xB4` | u8 | apply_speed_buff_type | |
| `+0xB5` | u8 | need_buff_module | |
| `+0xB6` | u8 | blending_type | |
| `+0xB7` | u8 | look_at_type | |
| `+0xB8` | u8 | tilt_type | |
| `+0xB9` | u8 | cross_hair_type | |
| `+0xBA` | u8 | camera_reset_type | |
| `+0xBB` | u8 | action_time_bar_type | |
| `+0xBC` | u8 | weight_level | |
| `+0xBD` | u8[8] | attack_absorb_types | |
| `+0xC5` | u8[8] | attack_absorb_count_types | |
| `+0xCD` | u8 | sub_resource_type | |
| `+0xCE` | u8 | damage_type_for_die_action | |
| `+0xCF` | u8 | external_branch_type | |
| `+0xD0` | u8 | navigation_type | |
| `+0xD1` | u8 | interaction_type | |
| `+0xD2` | u8 | exp_give_to_vehicle_type | |
| `+0xD3` | u8 | character_shape_type | |
| `+0xD4` | u8 | vehicle_skill_key | |
| `+0xD5` | u8 | quick_time_event_type | |
| `+0xD6` | u8 | battle_aimed_action_type | |
| `+0xD7` | bytes[1] | unknown_d7 | |
| `+0xD8` | u8 | skip_root_transition_blending | |
| `+0xD9` | u8 | idle_stance_ik | |
| `+0xDA` | u8 | four_leg_stance_ik | |
| `+0xDB` | u8 | attach_terrain_type | |
| `+0xDC` | u8 | item_access_level | |
| `+0xDD` | u8 | add_dv | |
| `+0xDE` | u8 | add_pv | |
| `+0xDF` | u8 | aim_cannon | |
| `+0xE0` | bytes[2] | unknown_e0 | |
| `+0xE2` | u8 | cur_servant_gear | |
| `+0xE3` | bytes[2] | unknown_e3 | |
| `+0xE5` | i8 | face_morph_index | |
| `+0xE6` | bytes[1] | unknown_e6 | |
| `+0xE7` | i8 | vary_wp | |
| `+0xE8` | i8 | vary_srp | |
| `+0xE9` | u8 | pet_attachable_level | |
| `+0xEA` | bytes[5] | unknown_ea | |
| `+0xEF` | u8[7] | action_flags | |

## Layout 35

Clients 3133 to 3158: Layout 36 with the Layout 18 Effect and Effect Ground
readers.

### Effect Fields (variable: 2 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | self_player_only | `1` shows the effect only to the player it belongs to |
| `effect+0x01` | u8 | is_attach_ground | `1` moves the effect to the ground. `0` on every event read |

### Effect Ground Fields (variable: 10 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | self_player_only | `1` shows the effect only to the player it belongs to |
| `effect+0x01` | u8 | is_attach_ground | `1` moves the effect to the ground. `0` on every event read |
| `effect+0x02` | u32 | file_suffix_ref | The text the game adds to the ground type's effect name, such as `(T0~0~0)` |
| `effect+0x06` | u32 | ground_effect_column | Which of the five effect names of the ground type to use, `0` to `3` |

## Layout 34

Clients 2932 to 3125: Layout 35 with the Layout 18 StartCasting reader. Clients
2932 to 2970 have 245-byte Element Parameters.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 36's table with StartCasting (`0x6C`) as Value Fields.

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

### Element (variable: 84 bytes + records, items and parameters)

Layout 36's Element with other parameter sizes.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u32 | camera_rotation_item_count | |
| `records+0x04` | Camera Rotation Item[camera_rotation_item_count] | camera_rotation_items | |
| `camera_rotation_items+0x00` | u32 | guard_item_count | |
| `camera_rotation_items+0x04` | Guard Item[guard_item_count] | guard_items | |
| `guard_items+0x00` | u32 | third_item_count | |
| `guard_items+0x04` | Frame Item[third_item_count] | unknown_third_items | |
| `unknown_third_items+0x00` | u64 | parameter_size | `246` or `245` |
| `unknown_third_items+0x08` | Element Parameters 246 if parameter_size = 246 | parameters | |
| `parameters+0x00` | Element Parameters 245 if parameter_size = 245 | parameters_245 | |
| `parameters_245+0x00` | bytes[parameter_size] if parameter_size != 246 and parameter_size != 245 | unknown_parameters | |

### Element Parameters 245 (245 bytes)

Layout 36's 246-byte Element Parameters without the byte at `0xEE`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | f32 | rotation_vertical | |
| `+0x10` | f32 | rotation_speed | |
| `+0x14` | f32 | rotation_look | |
| `+0x18` | f32[4] | attach_bone_offset | |
| `+0x28` | f32 | terminal_speed | |
| `+0x2C` | f32 | time_to_terminal_speed | |
| `+0x30` | bytes[4] | unknown_30 | |
| `+0x34` | f32 | jump_height_scale | |
| `+0x38` | u32 | action_time_bar_color | |
| `+0x3C` | f32 | camera_yaw_lock_limit | |
| `+0x40` | f32 | camera_yaw_lock_offset | |
| `+0x44` | u32 | remain_sound_id_bits | |
| `+0x48` | bytes[12] | unknown_48 | |
| `+0x54` | f32 | varied_speed_rate | |
| `+0x58` | bytes[4] | unknown_58 | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | u16 | targeting_range | |
| `+0x60` | u16 | mouse_mode_targeting_range | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | u16 | attack_absorb_amount | |
| `+0x68` | u16 | attack_absorb_second_amount | |
| `+0x6A` | u16[6] | attack_absorb_more_amounts | |
| `+0x76` | i32 | need_combine_wave_point | |
| `+0x7A` | bytes[2] | unknown_7a | |
| `+0x7C` | i16 | start_frame | |
| `+0x7E` | i16 | end_frame | |
| `+0x80` | i16 | start_avoid_time | |
| `+0x82` | i16 | end_avoid_time | |
| `+0x84` | bytes[4] | unknown_84 | |
| `+0x88` | i32 | vary_max_sp_by_vehicle | |
| `+0x8C` | bytes[2] | unknown_8c | |
| `+0x8E` | u16 | max_varied_speed | |
| `+0x90` | u16 | max_varied_speed_dup | |
| `+0x92` | u16 | max_move_speed | |
| `+0x94` | u16 | base_varied_speed | |
| `+0x96` | bytes[4] | unknown_96 | |
| `+0x9A` | u16 | social_action_key | |
| `+0x9C` | u16 | animation_speed | |
| `+0x9E` | u16 | vehicle_rotation_rate | |
| `+0xA0` | u16 | camera_reset_time | |
| `+0xA2` | bytes[2] | unknown_a2 | |
| `+0xA4` | u16 | animation_speed_dup | |
| `+0xA6` | bytes[1] | unknown_a6 | |
| `+0xA7` | u8 | aim_ik | |
| `+0xA8` | u8 | face_morph_weight | |
| `+0xA9` | u8 | damage_rate | |
| `+0xAA` | bytes[1] | unknown_aa | |
| `+0xAB` | u8 | stamina_speed | |
| `+0xAC` | u8 | varied_animation_speed | |
| `+0xAD` | u8 | action_type | |
| `+0xAE` | u8 | move_direction | |
| `+0xAF` | u8 | sp_use_type | |
| `+0xB0` | bytes[1] | unknown_b0 | |
| `+0xB1` | u8[3] | reset_event_count_types | |
| `+0xB4` | u8 | apply_speed_buff_type | |
| `+0xB5` | u8 | need_buff_module | |
| `+0xB6` | u8 | blending_type | |
| `+0xB7` | u8 | look_at_type | |
| `+0xB8` | u8 | tilt_type | |
| `+0xB9` | u8 | cross_hair_type | |
| `+0xBA` | u8 | camera_reset_type | |
| `+0xBB` | u8 | action_time_bar_type | |
| `+0xBC` | u8 | weight_level | |
| `+0xBD` | u8[8] | attack_absorb_types | |
| `+0xC5` | u8[8] | attack_absorb_count_types | |
| `+0xCD` | u8 | sub_resource_type | |
| `+0xCE` | u8 | damage_type_for_die_action | |
| `+0xCF` | u8 | external_branch_type | |
| `+0xD0` | u8 | navigation_type | |
| `+0xD1` | u8 | interaction_type | |
| `+0xD2` | u8 | exp_give_to_vehicle_type | |
| `+0xD3` | u8 | character_shape_type | |
| `+0xD4` | u8 | vehicle_skill_key | |
| `+0xD5` | u8 | quick_time_event_type | |
| `+0xD6` | u8 | battle_aimed_action_type | |
| `+0xD7` | bytes[1] | unknown_d7 | |
| `+0xD8` | u8 | skip_root_transition_blending | |
| `+0xD9` | u8 | idle_stance_ik | |
| `+0xDA` | u8 | four_leg_stance_ik | |
| `+0xDB` | u8 | attach_terrain_type | |
| `+0xDC` | u8 | item_access_level | |
| `+0xDD` | u8 | add_dv | |
| `+0xDE` | u8 | add_pv | |
| `+0xDF` | u8 | aim_cannon | |
| `+0xE0` | bytes[2] | unknown_e0 | |
| `+0xE2` | u8 | cur_servant_gear | |
| `+0xE3` | bytes[2] | unknown_e3 | |
| `+0xE5` | i8 | face_morph_index | |
| `+0xE6` | bytes[1] | unknown_e6 | |
| `+0xE7` | i8 | vary_wp | |
| `+0xE8` | i8 | vary_srp | |
| `+0xE9` | u8 | pet_attachable_level | |
| `+0xEA` | bytes[4] | unknown_ea | |
| `+0xEE` | u8[7] | action_flags | |

## Layout 33

Clients 2834 to 2923: Layout 34 with three u8 in the Package head and a 19-byte
Element Link.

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
| `+0x36` | u8 | unknown_after_unknown_35 | One of the three u8 here is gone by client 2932; which one is not known |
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
| `transition_indexes+0x00` | u64 | frame_event_count | |
| `transition_indexes+0x08` | u32[frame_event_count] | frame_event_indexes | Indexes of the action's Frame Events; into `pc_actionchartpackagepcraw.paac` for a class chart. All 4,166,775 in the class charts of client 1784 and all 8,327,347 of client 3561 are below that file's event count |
| `frame_event_indexes+0x00` | u64 | third_count | |
| `frame_event_indexes+0x08` | u16[third_count] | unknown_third_values | |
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

### Element (variable: 84 bytes + records, items and parameters)

Layout 34's Element with one parameter size.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u32 | camera_rotation_item_count | |
| `records+0x04` | Camera Rotation Item[camera_rotation_item_count] | camera_rotation_items | |
| `camera_rotation_items+0x00` | u32 | guard_item_count | |
| `camera_rotation_items+0x04` | Guard Item[guard_item_count] | guard_items | |
| `guard_items+0x00` | u32 | third_item_count | |
| `guard_items+0x04` | Frame Item[third_item_count] | unknown_third_items | |
| `unknown_third_items+0x00` | u64 | parameter_size | `245` |
| `unknown_third_items+0x08` | Element Parameters 245 if parameter_size = 245 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 245 | unknown_parameters | |

## Layout 32

Clients 2703 to 2825: Layout 33 with the Layout 18 Attack Bounds reader.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 34's table with Attack Bounds (`0x86`) as Data Fields.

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

## Layout 31

Clients 2629 to 2695: Layout 32 with the Layout 18 Model Animation reader.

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

## Layout 30

Clients 2612 and 2619: Layout 31 without the `DEFAULT` group strings.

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

## Layout 29

Clients 2513 to 2606: Layout 30 with f32 frames in the Guard Items. Clients
2513 to 2575 have 244-byte Element Parameters.

### Element (variable: 84 bytes + records, items and parameters)

Layout 33's Element with two parameter sizes.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u32 | camera_rotation_item_count | |
| `records+0x04` | Camera Rotation Item[camera_rotation_item_count] | camera_rotation_items | |
| `camera_rotation_items+0x00` | u32 | guard_item_count | |
| `camera_rotation_items+0x04` | Guard Item[guard_item_count] | guard_items | |
| `guard_items+0x00` | u32 | third_item_count | |
| `guard_items+0x04` | Frame Item[third_item_count] | unknown_third_items | |
| `unknown_third_items+0x00` | u64 | parameter_size | `245` or `244` |
| `unknown_third_items+0x08` | Element Parameters 245 if parameter_size = 245 | parameters | |
| `parameters+0x00` | Element Parameters 244 if parameter_size = 244 | parameters_244 | |
| `parameters_244+0x00` | bytes[parameter_size] if parameter_size != 245 and parameter_size != 244 | unknown_parameters | |

### Element Parameters 244 (244 bytes)

The 245-byte Element Parameters with two bytes less before `animation_speed` and one more after `item_access_level`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | f32 | rotation_vertical | |
| `+0x10` | f32 | rotation_speed | |
| `+0x14` | f32 | rotation_look | |
| `+0x18` | f32[4] | attach_bone_offset | |
| `+0x28` | f32 | terminal_speed | |
| `+0x2C` | f32 | time_to_terminal_speed | |
| `+0x30` | bytes[4] | unknown_30 | |
| `+0x34` | f32 | jump_height_scale | |
| `+0x38` | u32 | action_time_bar_color | |
| `+0x3C` | f32 | camera_yaw_lock_limit | |
| `+0x40` | f32 | camera_yaw_lock_offset | |
| `+0x44` | u32 | remain_sound_id_bits | |
| `+0x48` | bytes[12] | unknown_48 | |
| `+0x54` | f32 | varied_speed_rate | |
| `+0x58` | bytes[4] | unknown_58 | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | u16 | targeting_range | |
| `+0x60` | u16 | mouse_mode_targeting_range | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | u16 | attack_absorb_amount | |
| `+0x68` | u16 | attack_absorb_second_amount | |
| `+0x6A` | u16[6] | attack_absorb_more_amounts | |
| `+0x76` | i32 | need_combine_wave_point | |
| `+0x7A` | bytes[2] | unknown_7a | |
| `+0x7C` | i16 | start_frame | |
| `+0x7E` | i16 | end_frame | |
| `+0x80` | i16 | start_avoid_time | |
| `+0x82` | i16 | end_avoid_time | |
| `+0x84` | bytes[4] | unknown_84 | |
| `+0x88` | i32 | vary_max_sp_by_vehicle | |
| `+0x8C` | bytes[2] | unknown_8c | |
| `+0x8E` | u16 | max_varied_speed | |
| `+0x90` | u16 | max_varied_speed_dup | |
| `+0x92` | u16 | max_move_speed | |
| `+0x94` | u16 | base_varied_speed | |
| `+0x96` | bytes[4] | unknown_96 | |
| `+0x9A` | u16 | animation_speed | |
| `+0x9C` | u16 | vehicle_rotation_rate | |
| `+0x9E` | u16 | camera_reset_time | |
| `+0xA0` | bytes[2] | unknown_a0 | |
| `+0xA2` | u16 | animation_speed_dup | |
| `+0xA4` | bytes[1] | unknown_a4 | |
| `+0xA5` | u8 | aim_ik | |
| `+0xA6` | u8 | face_morph_weight | |
| `+0xA7` | u8 | damage_rate | |
| `+0xA8` | bytes[1] | unknown_a8 | |
| `+0xA9` | u8 | stamina_speed | |
| `+0xAA` | u8 | varied_animation_speed | |
| `+0xAB` | u8 | action_type | |
| `+0xAC` | u8 | move_direction | |
| `+0xAD` | u8 | sp_use_type | |
| `+0xAE` | bytes[1] | unknown_ae | |
| `+0xAF` | u8[3] | reset_event_count_types | |
| `+0xB2` | u8 | apply_speed_buff_type | |
| `+0xB3` | u8 | need_buff_module | |
| `+0xB4` | u8 | blending_type | |
| `+0xB5` | u8 | look_at_type | |
| `+0xB6` | u8 | tilt_type | |
| `+0xB7` | u8 | cross_hair_type | |
| `+0xB8` | u8 | camera_reset_type | |
| `+0xB9` | u8 | action_time_bar_type | |
| `+0xBA` | u8 | weight_level | |
| `+0xBB` | u8[8] | attack_absorb_types | |
| `+0xC3` | u8[8] | attack_absorb_count_types | |
| `+0xCB` | u8 | sub_resource_type | |
| `+0xCC` | u8 | damage_type_for_die_action | |
| `+0xCD` | u8 | external_branch_type | |
| `+0xCE` | u8 | navigation_type | |
| `+0xCF` | u8 | interaction_type | |
| `+0xD0` | u8 | exp_give_to_vehicle_type | |
| `+0xD1` | u8 | character_shape_type | |
| `+0xD2` | u8 | vehicle_skill_key | |
| `+0xD3` | u8 | quick_time_event_type | |
| `+0xD4` | u8 | battle_aimed_action_type | |
| `+0xD5` | bytes[1] | unknown_d5 | |
| `+0xD6` | u8 | skip_root_transition_blending | |
| `+0xD7` | u8 | idle_stance_ik | |
| `+0xD8` | u8 | four_leg_stance_ik | |
| `+0xD9` | u8 | attach_terrain_type | |
| `+0xDA` | u8 | item_access_level | |
| `+0xDB` | u8 | add_dv | |
| `+0xDC` | u8 | add_pv | |
| `+0xDD` | u8 | aim_cannon | |
| `+0xDE` | bytes[2] | unknown_de | |
| `+0xE0` | u8 | cur_servant_gear | |
| `+0xE1` | bytes[2] | unknown_e1 | |
| `+0xE3` | i8 | face_morph_index | |
| `+0xE4` | bytes[1] | unknown_e4 | |
| `+0xE5` | i8 | vary_wp | |
| `+0xE6` | i8 | vary_srp | |
| `+0xE7` | u8 | pet_attachable_level | |
| `+0xE8` | bytes[3] | unknown_e8 | |
| `+0xEB` | u8 | social_action_key | |
| `+0xEC` | bytes[1] | unknown_ec | |
| `+0xED` | u8[7] | action_flags | |

### Guard Item (9 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u8 | guard_type | |
| `+0x01` | f32 | start_frame | |
| `+0x05` | f32 | end_frame | `999.0` on most items: the whole action |

## Layout 28

Clients 2507 and 2510: Layout 29 without the Guard Items. The guard type is a
byte of the parameters.

### Element (variable: 80 bytes + records, items and parameters)

Layout 29's Element without `guard_items`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u32 | camera_rotation_item_count | |
| `records+0x04` | Camera Rotation Item[camera_rotation_item_count] | camera_rotation_items | |
| `camera_rotation_items+0x00` | u32 | third_item_count | |
| `camera_rotation_items+0x04` | Frame Item[third_item_count] | unknown_third_items | |
| `unknown_third_items+0x00` | u64 | parameter_size | `245` |
| `unknown_third_items+0x08` | Element Parameters 245 if parameter_size = 245 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 245 | unknown_parameters | |

### Element Parameters 245 (245 bytes)

Layout 29's 244-byte Element Parameters with `guard_type`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | f32 | rotation_vertical | |
| `+0x10` | f32 | rotation_speed | |
| `+0x14` | f32 | rotation_look | |
| `+0x18` | f32[4] | attach_bone_offset | |
| `+0x28` | f32 | terminal_speed | |
| `+0x2C` | f32 | time_to_terminal_speed | |
| `+0x30` | bytes[4] | unknown_30 | |
| `+0x34` | f32 | jump_height_scale | |
| `+0x38` | u32 | action_time_bar_color | |
| `+0x3C` | f32 | camera_yaw_lock_limit | |
| `+0x40` | f32 | camera_yaw_lock_offset | |
| `+0x44` | u32 | remain_sound_id_bits | |
| `+0x48` | bytes[12] | unknown_48 | |
| `+0x54` | f32 | varied_speed_rate | |
| `+0x58` | bytes[4] | unknown_58 | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | u16 | targeting_range | |
| `+0x60` | u16 | mouse_mode_targeting_range | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | u16 | attack_absorb_amount | |
| `+0x68` | u16 | attack_absorb_second_amount | |
| `+0x6A` | u16[6] | attack_absorb_more_amounts | |
| `+0x76` | i32 | need_combine_wave_point | |
| `+0x7A` | bytes[2] | unknown_7a | |
| `+0x7C` | i16 | start_frame | |
| `+0x7E` | i16 | end_frame | |
| `+0x80` | i16 | start_avoid_time | |
| `+0x82` | i16 | end_avoid_time | |
| `+0x84` | bytes[4] | unknown_84 | |
| `+0x88` | i32 | vary_max_sp_by_vehicle | |
| `+0x8C` | bytes[2] | unknown_8c | |
| `+0x8E` | u16 | max_varied_speed | |
| `+0x90` | u16 | max_varied_speed_dup | |
| `+0x92` | u16 | max_move_speed | |
| `+0x94` | u16 | base_varied_speed | |
| `+0x96` | bytes[4] | unknown_96 | |
| `+0x9A` | u16 | animation_speed | |
| `+0x9C` | u16 | vehicle_rotation_rate | |
| `+0x9E` | u16 | camera_reset_time | |
| `+0xA0` | bytes[2] | unknown_a0 | |
| `+0xA2` | u16 | animation_speed_dup | |
| `+0xA4` | bytes[1] | unknown_a4 | |
| `+0xA5` | u8 | aim_ik | |
| `+0xA6` | u8 | face_morph_weight | |
| `+0xA7` | u8 | damage_rate | |
| `+0xA8` | bytes[1] | unknown_a8 | |
| `+0xA9` | u8 | stamina_speed | |
| `+0xAA` | u8 | varied_animation_speed | |
| `+0xAB` | u8 | action_type | |
| `+0xAC` | u8 | move_direction | |
| `+0xAD` | u8 | sp_use_type | |
| `+0xAE` | bytes[1] | unknown_ae | |
| `+0xAF` | u8[3] | reset_event_count_types | |
| `+0xB2` | u8 | guard_type | |
| `+0xB3` | u8 | apply_speed_buff_type | |
| `+0xB4` | u8 | need_buff_module | |
| `+0xB5` | u8 | blending_type | |
| `+0xB6` | u8 | look_at_type | |
| `+0xB7` | u8 | tilt_type | |
| `+0xB8` | u8 | cross_hair_type | |
| `+0xB9` | u8 | camera_reset_type | |
| `+0xBA` | u8 | action_time_bar_type | |
| `+0xBB` | u8 | weight_level | |
| `+0xBC` | u8[8] | attack_absorb_types | |
| `+0xC4` | u8[8] | attack_absorb_count_types | |
| `+0xCC` | u8 | sub_resource_type | |
| `+0xCD` | u8 | damage_type_for_die_action | |
| `+0xCE` | u8 | external_branch_type | |
| `+0xCF` | u8 | navigation_type | |
| `+0xD0` | u8 | interaction_type | |
| `+0xD1` | u8 | exp_give_to_vehicle_type | |
| `+0xD2` | u8 | character_shape_type | |
| `+0xD3` | u8 | vehicle_skill_key | |
| `+0xD4` | u8 | quick_time_event_type | |
| `+0xD5` | u8 | battle_aimed_action_type | |
| `+0xD6` | bytes[1] | unknown_d6 | |
| `+0xD7` | u8 | skip_root_transition_blending | |
| `+0xD8` | u8 | idle_stance_ik | |
| `+0xD9` | u8 | four_leg_stance_ik | |
| `+0xDA` | u8 | attach_terrain_type | |
| `+0xDB` | u8 | item_access_level | |
| `+0xDC` | u8 | add_dv | |
| `+0xDD` | u8 | add_pv | |
| `+0xDE` | u8 | aim_cannon | |
| `+0xDF` | bytes[2] | unknown_df | |
| `+0xE1` | u8 | cur_servant_gear | |
| `+0xE2` | bytes[2] | unknown_e2 | |
| `+0xE4` | i8 | face_morph_index | |
| `+0xE5` | bytes[1] | unknown_e5 | |
| `+0xE6` | i8 | vary_wp | |
| `+0xE7` | i8 | vary_srp | |
| `+0xE8` | u8 | pet_attachable_level | |
| `+0xE9` | bytes[3] | unknown_e9 | |
| `+0xEC` | u8 | social_action_key | |
| `+0xED` | bytes[1] | unknown_ed | |
| `+0xEE` | u8[7] | action_flags | |

## Layout 27

Clients 2492 to 2503: Layout 28 with one item list, whose count is a u16.

### Element (variable: 74 bytes + records, items and parameters)

Layout 28's Element without `unknown_third_items`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u16 | camera_rotation_item_count | |
| `records+0x02` | Camera Rotation Item[camera_rotation_item_count] | camera_rotation_items | |
| `camera_rotation_items+0x00` | u64 | parameter_size | `245` |
| `camera_rotation_items+0x08` | Element Parameters 245 if parameter_size = 245 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 245 | unknown_parameters | |

## Layout 26

Clients 2407 to 2487: Layout 27 without the item list. Its value is a byte of the
parameters.

### Element (variable: 72 bytes + records and parameters)

Layout 27's Element without `camera_rotation_items`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `246` |
| `records+0x08` | Element Parameters 246 if parameter_size = 246 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 246 | unknown_parameters | |

### Element Parameters 246 (246 bytes)

Layout 28's Element Parameters with the byte of `camera_rotation_items` at `0xAE`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | f32 | rotation_vertical | |
| `+0x10` | f32 | rotation_speed | |
| `+0x14` | f32 | rotation_look | |
| `+0x18` | f32[4] | attach_bone_offset | |
| `+0x28` | f32 | terminal_speed | |
| `+0x2C` | f32 | time_to_terminal_speed | |
| `+0x30` | bytes[4] | unknown_30 | |
| `+0x34` | f32 | jump_height_scale | |
| `+0x38` | u32 | action_time_bar_color | |
| `+0x3C` | f32 | camera_yaw_lock_limit | |
| `+0x40` | f32 | camera_yaw_lock_offset | |
| `+0x44` | u32 | remain_sound_id_bits | |
| `+0x48` | bytes[12] | unknown_48 | |
| `+0x54` | f32 | varied_speed_rate | |
| `+0x58` | bytes[4] | unknown_58 | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | u16 | targeting_range | |
| `+0x60` | u16 | mouse_mode_targeting_range | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | u16 | attack_absorb_amount | |
| `+0x68` | u16 | attack_absorb_second_amount | |
| `+0x6A` | u16[6] | attack_absorb_more_amounts | |
| `+0x76` | i32 | need_combine_wave_point | |
| `+0x7A` | bytes[2] | unknown_7a | |
| `+0x7C` | i16 | start_frame | |
| `+0x7E` | i16 | end_frame | |
| `+0x80` | i16 | start_avoid_time | |
| `+0x82` | i16 | end_avoid_time | |
| `+0x84` | bytes[4] | unknown_84 | |
| `+0x88` | i32 | vary_max_sp_by_vehicle | |
| `+0x8C` | bytes[2] | unknown_8c | |
| `+0x8E` | u16 | max_varied_speed | |
| `+0x90` | u16 | max_varied_speed_dup | |
| `+0x92` | u16 | max_move_speed | |
| `+0x94` | u16 | base_varied_speed | |
| `+0x96` | bytes[4] | unknown_96 | |
| `+0x9A` | u16 | animation_speed | |
| `+0x9C` | u16 | vehicle_rotation_rate | |
| `+0x9E` | u16 | camera_reset_time | |
| `+0xA0` | bytes[2] | unknown_a0 | |
| `+0xA2` | u16 | animation_speed_dup | |
| `+0xA4` | bytes[1] | unknown_a4 | |
| `+0xA5` | u8 | aim_ik | |
| `+0xA6` | u8 | face_morph_weight | |
| `+0xA7` | u8 | damage_rate | |
| `+0xA8` | bytes[1] | unknown_a8 | |
| `+0xA9` | u8 | stamina_speed | |
| `+0xAA` | u8 | varied_animation_speed | |
| `+0xAB` | u8 | action_type | |
| `+0xAC` | u8 | move_direction | |
| `+0xAD` | u8 | sp_use_type | |
| `+0xAE` | u8 | camera_rotation | |
| `+0xAF` | bytes[1] | unknown_af | |
| `+0xB0` | u8[3] | reset_event_count_types | |
| `+0xB3` | u8 | guard_type | |
| `+0xB4` | u8 | apply_speed_buff_type | |
| `+0xB5` | u8 | need_buff_module | |
| `+0xB6` | u8 | blending_type | |
| `+0xB7` | u8 | look_at_type | |
| `+0xB8` | u8 | tilt_type | |
| `+0xB9` | u8 | cross_hair_type | |
| `+0xBA` | u8 | camera_reset_type | |
| `+0xBB` | u8 | action_time_bar_type | |
| `+0xBC` | u8 | weight_level | |
| `+0xBD` | u8[8] | attack_absorb_types | |
| `+0xC5` | u8[8] | attack_absorb_count_types | |
| `+0xCD` | u8 | sub_resource_type | |
| `+0xCE` | u8 | damage_type_for_die_action | |
| `+0xCF` | u8 | external_branch_type | |
| `+0xD0` | u8 | navigation_type | |
| `+0xD1` | u8 | interaction_type | |
| `+0xD2` | u8 | exp_give_to_vehicle_type | |
| `+0xD3` | u8 | character_shape_type | |
| `+0xD4` | u8 | vehicle_skill_key | |
| `+0xD5` | u8 | quick_time_event_type | |
| `+0xD6` | u8 | battle_aimed_action_type | |
| `+0xD7` | bytes[1] | unknown_d7 | |
| `+0xD8` | u8 | skip_root_transition_blending | |
| `+0xD9` | u8 | idle_stance_ik | |
| `+0xDA` | u8 | four_leg_stance_ik | |
| `+0xDB` | u8 | attach_terrain_type | |
| `+0xDC` | u8 | item_access_level | |
| `+0xDD` | u8 | add_dv | |
| `+0xDE` | u8 | add_pv | |
| `+0xDF` | u8 | aim_cannon | |
| `+0xE0` | bytes[2] | unknown_e0 | |
| `+0xE2` | u8 | cur_servant_gear | |
| `+0xE3` | bytes[2] | unknown_e3 | |
| `+0xE5` | i8 | face_morph_index | |
| `+0xE6` | bytes[1] | unknown_e6 | |
| `+0xE7` | i8 | vary_wp | |
| `+0xE8` | i8 | vary_srp | |
| `+0xE9` | u8 | pet_attachable_level | |
| `+0xEA` | bytes[3] | unknown_ea | |
| `+0xED` | u8 | social_action_key | |
| `+0xEE` | bytes[1] | unknown_ee | |
| `+0xEF` | u8[7] | action_flags | |

## Layout 25

Clients 2378 to 2401: Layout 26 without fields in a `0xB4` event. Client 2378 has
one such event.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 32's table without fields for type `0xB4`.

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
| `value_fields+0x00` | Two Value Fields if type = 25 or type = 26 or type = 68 or type = 69 or type = 119 or type = 138 or type = 139 or type = 173 or type = 176 or type = 177 | two_value_fields | |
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

## Layout 24

Client 2372: Layout 25 with 32 Slot Entries.

### File Layout

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | char[4] | magic | ASCII `PABR` |
| `+0x04` | u32 | version | `1`; the 1784 loader stops on any other value |
| `+0x08` | u8 | uses_shared_tables | See Layout 39 |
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
| `unknown_entries+0x00` | u64 | buff_effect_row_count | |
| `unknown_entries+0x08` | Buff Effect Row[buff_effect_row_count] | buff_effect_rows | |
| `buff_effect_rows+0x00` | u32 | unknown_str_ref | |
| `buff_effect_rows+0x04` | u32 | unknown_buff_effect_rows_04 | |
| `buff_effect_rows+0x08` | u8 | str_ref_count | |
| `buff_effect_rows+0x09` | u32[str_ref_count] | unknown_str_refs | |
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

### Slot (100 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32[8] | unknown_00 | |
| `+0x20` | u8[32] | unknown_20 | |
| `+0x40` | u8[32] | unknown_4a | |
| `+0x60` | u8[4] | unknown_74 | |

## Layout 23

Clients 1991 to 2358: Layout 24 with the Layout 18 Set Battle FX reader, the two
fields of a `0xB4` event and 242-byte Element Parameters.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. Layout 32's table.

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

### Element (variable: 72 bytes + records and parameters)

Layout 26's Element with 242-byte parameters.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | action_name_ref | The action's name; its hash is the Action's `action_hash` |
| `+0x04` | u32 | animation_ref | The name of an Animation of the same chart |
| `+0x08` | u32[11] | unknown_str_refs_08 | |
| `+0x34` | u32 | unknown_str_ref_34 | Empty text on all 102,748 elements of the client 3537 PcRaw file |
| `+0x38` | u64 | record_count | `0` on 30,861 of the 102,748 (client 3537 PcRaw file) |
| `+0x40` | Element Record[record_count] | records | |
| `records+0x00` | u64 | parameter_size | `242` |
| `records+0x08` | Element Parameters if parameter_size = 242 | parameters | |
| `parameters+0x00` | bytes[parameter_size] if parameter_size != 242 | unknown_parameters | |

### Element Parameters (242 bytes)

Layout 26's Element Parameters with two bytes less before `start_frame`, two less after `apply_speed_buff_type`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | f32 | rotation_vertical | |
| `+0x10` | f32 | rotation_speed | |
| `+0x14` | f32 | rotation_look | |
| `+0x18` | f32[4] | attach_bone_offset | |
| `+0x28` | f32 | terminal_speed | |
| `+0x2C` | f32 | time_to_terminal_speed | |
| `+0x30` | bytes[4] | unknown_30 | |
| `+0x34` | f32 | jump_height_scale | |
| `+0x38` | u32 | action_time_bar_color | |
| `+0x3C` | f32 | camera_yaw_lock_limit | |
| `+0x40` | f32 | camera_yaw_lock_offset | |
| `+0x44` | u32 | remain_sound_id_bits | |
| `+0x48` | bytes[12] | unknown_48 | |
| `+0x54` | f32 | varied_speed_rate | |
| `+0x58` | bytes[4] | unknown_58 | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | u16 | targeting_range | |
| `+0x60` | u16 | mouse_mode_targeting_range | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | u16 | attack_absorb_amount | |
| `+0x68` | u16 | attack_absorb_second_amount | |
| `+0x6A` | u16[5] | attack_absorb_more_amounts | |
| `+0x74` | i32 | need_combine_wave_point | |
| `+0x78` | bytes[2] | unknown_78 | |
| `+0x7A` | i16 | start_frame | |
| `+0x7C` | i16 | end_frame | |
| `+0x7E` | i16 | start_avoid_time | |
| `+0x80` | i16 | end_avoid_time | |
| `+0x82` | bytes[4] | unknown_82 | |
| `+0x86` | i32 | vary_max_sp_by_vehicle | |
| `+0x8A` | bytes[2] | unknown_8a | |
| `+0x8C` | u16 | max_varied_speed | |
| `+0x8E` | u16 | max_varied_speed_dup | |
| `+0x90` | u16 | max_move_speed | |
| `+0x92` | u16 | base_varied_speed | |
| `+0x94` | bytes[4] | unknown_94 | |
| `+0x98` | u16 | animation_speed | |
| `+0x9A` | u16 | vehicle_rotation_rate | |
| `+0x9C` | u16 | camera_reset_time | |
| `+0x9E` | bytes[2] | unknown_9e | |
| `+0xA0` | u16 | animation_speed_dup | |
| `+0xA2` | bytes[1] | unknown_a2 | |
| `+0xA3` | u8 | aim_ik | |
| `+0xA4` | u8 | face_morph_weight | |
| `+0xA5` | u8 | damage_rate | |
| `+0xA6` | bytes[1] | unknown_a6 | |
| `+0xA7` | u8 | stamina_speed | |
| `+0xA8` | u8 | varied_animation_speed | |
| `+0xA9` | u8 | action_type | |
| `+0xAA` | u8 | move_direction | |
| `+0xAB` | u8 | sp_use_type | |
| `+0xAC` | u8 | camera_rotation | |
| `+0xAD` | bytes[1] | unknown_ad | |
| `+0xAE` | u8[3] | reset_event_count_types | |
| `+0xB1` | u8 | guard_type | |
| `+0xB2` | u8 | apply_speed_buff_type | |
| `+0xB3` | u8 | need_buff_module | |
| `+0xB4` | u8 | blending_type | |
| `+0xB5` | u8 | look_at_type | |
| `+0xB6` | u8 | tilt_type | |
| `+0xB7` | u8 | cross_hair_type | |
| `+0xB8` | u8 | camera_reset_type | |
| `+0xB9` | u8 | action_time_bar_type | |
| `+0xBA` | u8 | weight_level | |
| `+0xBB` | u8[7] | attack_absorb_types | |
| `+0xC2` | u8[7] | attack_absorb_count_types | |
| `+0xC9` | u8 | sub_resource_type | |
| `+0xCA` | u8 | damage_type_for_die_action | |
| `+0xCB` | u8 | external_branch_type | |
| `+0xCC` | u8 | navigation_type | |
| `+0xCD` | u8 | interaction_type | |
| `+0xCE` | u8 | exp_give_to_vehicle_type | |
| `+0xCF` | u8 | character_shape_type | |
| `+0xD0` | u8 | vehicle_skill_key | |
| `+0xD1` | u8 | quick_time_event_type | |
| `+0xD2` | u8 | battle_aimed_action_type | |
| `+0xD3` | bytes[1] | unknown_d3 | |
| `+0xD4` | u8 | skip_root_transition_blending | |
| `+0xD5` | u8 | idle_stance_ik | |
| `+0xD6` | u8 | four_leg_stance_ik | |
| `+0xD7` | u8 | attach_terrain_type | |
| `+0xD8` | u8 | item_access_level | |
| `+0xD9` | u8 | add_dv | |
| `+0xDA` | u8 | add_pv | |
| `+0xDB` | u8 | aim_cannon | |
| `+0xDC` | bytes[2] | unknown_dc | |
| `+0xDE` | u8 | cur_servant_gear | |
| `+0xDF` | bytes[2] | unknown_df | |
| `+0xE1` | i8 | face_morph_index | |
| `+0xE2` | bytes[1] | unknown_e2 | |
| `+0xE3` | i8 | vary_wp | |
| `+0xE4` | i8 | vary_srp | |
| `+0xE5` | u8 | pet_attachable_level | |
| `+0xE6` | bytes[3] | unknown_e6 | |
| `+0xE9` | u8 | social_action_key | |
| `+0xEA` | bytes[1] | unknown_ea | |
| `+0xEB` | u8[7] | action_flags | |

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

Layout 20's 242-byte Element Parameters with two bytes less before `start_frame` and two less after `apply_speed_buff_type`.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | rotation | |
| `+0x0C` | f32 | rotation_vertical | |
| `+0x10` | f32 | rotation_speed | |
| `+0x14` | f32 | rotation_look | |
| `+0x18` | f32[4] | attach_bone_offset | |
| `+0x28` | f32 | terminal_speed | |
| `+0x2C` | f32 | time_to_terminal_speed | |
| `+0x30` | bytes[4] | unknown_30 | |
| `+0x34` | f32 | jump_height_scale | |
| `+0x38` | u32 | action_time_bar_color | |
| `+0x3C` | f32 | camera_yaw_lock_limit | |
| `+0x40` | f32 | camera_yaw_lock_offset | |
| `+0x44` | u32 | remain_sound_id_bits | |
| `+0x48` | bytes[12] | unknown_48 | |
| `+0x54` | f32 | varied_speed_rate | |
| `+0x58` | bytes[4] | unknown_58 | |
| `+0x5C` | u16 | skill_no | |
| `+0x5E` | u16 | targeting_range | |
| `+0x60` | u16 | mouse_mode_targeting_range | |
| `+0x62` | i32 | apply_sp | |
| `+0x66` | u16 | attack_absorb_amount | |
| `+0x68` | u16 | attack_absorb_second_amount | |
| `+0x6A` | u16[4] | attack_absorb_more_amounts | |
| `+0x72` | i32 | need_combine_wave_point | |
| `+0x76` | bytes[2] | unknown_76 | |
| `+0x78` | i16 | start_frame | |
| `+0x7A` | i16 | end_frame | |
| `+0x7C` | i16 | start_avoid_time | |
| `+0x7E` | i16 | end_avoid_time | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | i32 | vary_max_sp_by_vehicle | |
| `+0x88` | bytes[2] | unknown_88 | |
| `+0x8A` | u16 | max_varied_speed | |
| `+0x8C` | u16 | max_varied_speed_dup | |
| `+0x8E` | u16 | max_move_speed | |
| `+0x90` | u16 | base_varied_speed | |
| `+0x92` | bytes[4] | unknown_92 | |
| `+0x96` | u16 | animation_speed | |
| `+0x98` | u16 | vehicle_rotation_rate | |
| `+0x9A` | u16 | camera_reset_time | |
| `+0x9C` | bytes[2] | unknown_9c | |
| `+0x9E` | u16 | animation_speed_dup | |
| `+0xA0` | bytes[1] | unknown_a0 | |
| `+0xA1` | u8 | aim_ik | |
| `+0xA2` | u8 | face_morph_weight | |
| `+0xA3` | u8 | damage_rate | |
| `+0xA4` | bytes[1] | unknown_a4 | |
| `+0xA5` | u8 | stamina_speed | |
| `+0xA6` | u8 | varied_animation_speed | |
| `+0xA7` | u8 | action_type | |
| `+0xA8` | u8 | move_direction | |
| `+0xA9` | u8 | sp_use_type | |
| `+0xAA` | u8 | camera_rotation | |
| `+0xAB` | bytes[1] | unknown_ab | |
| `+0xAC` | u8[3] | reset_event_count_types | |
| `+0xAF` | u8 | guard_type | |
| `+0xB0` | u8 | apply_speed_buff_type | |
| `+0xB1` | u8 | need_buff_module | |
| `+0xB2` | u8 | blending_type | |
| `+0xB3` | u8 | look_at_type | |
| `+0xB4` | u8 | tilt_type | |
| `+0xB5` | u8 | cross_hair_type | |
| `+0xB6` | u8 | camera_reset_type | |
| `+0xB7` | u8 | action_time_bar_type | |
| `+0xB8` | u8 | weight_level | |
| `+0xB9` | u8[6] | attack_absorb_types | |
| `+0xBF` | u8[6] | attack_absorb_count_types | |
| `+0xC5` | u8 | sub_resource_type | |
| `+0xC6` | u8 | damage_type_for_die_action | |
| `+0xC7` | u8 | external_branch_type | |
| `+0xC8` | u8 | navigation_type | |
| `+0xC9` | u8 | interaction_type | |
| `+0xCA` | u8 | exp_give_to_vehicle_type | |
| `+0xCB` | u8 | character_shape_type | |
| `+0xCC` | u8 | vehicle_skill_key | |
| `+0xCD` | u8 | quick_time_event_type | |
| `+0xCE` | u8 | battle_aimed_action_type | |
| `+0xCF` | bytes[1] | unknown_cf | |
| `+0xD0` | u8 | skip_root_transition_blending | |
| `+0xD1` | u8 | idle_stance_ik | |
| `+0xD2` | u8 | four_leg_stance_ik | |
| `+0xD3` | u8 | attach_terrain_type | |
| `+0xD4` | u8 | item_access_level | |
| `+0xD5` | u8 | add_dv | |
| `+0xD6` | u8 | add_pv | |
| `+0xD7` | u8 | aim_cannon | |
| `+0xD8` | bytes[2] | unknown_d8 | |
| `+0xDA` | u8 | cur_servant_gear | |
| `+0xDB` | bytes[2] | unknown_db | |
| `+0xDD` | i8 | face_morph_index | |
| `+0xDE` | bytes[1] | unknown_de | |
| `+0xDF` | i8 | vary_wp | |
| `+0xE0` | i8 | vary_srp | |
| `+0xE1` | u8 | pet_attachable_level | |
| `+0xE2` | bytes[3] | unknown_e2 | |
| `+0xE5` | u8 | social_action_key | |
| `+0xE6` | bytes[1] | unknown_e6 | |
| `+0xE7` | u8[7] | action_flags | |

## Layout 18

An Element has a u32 before its two strings, an Element Record a u32 after its
Condition Set, and the parameters are the 337 bytes the 1784 loader reads. The
1784 client knows no event type after `0xAB`. The charts of clients 1790 to 1804 have such types.

A class chart Action has no element of its own: its Element Link names the
element in `pc_actionchartpackagepcraw.paac`. The named fields of the Action
Data (Layout 39), Element Link (Layout 33) and Element Parameters were matched against a private
server's per-weapon summaries for client 1784, joined by action name, on
`elfmanaction_noweapon.paac` (Archer, 4,126 actions with a summary entry) and
`elfaction_noweapon.paac` (Ranger, 5,046). The counts in their Notes are
"Archer / Ranger" and come from client 1784.

### Element (variable: 80 bytes + records and parameters)

Checked in the game code of client 1784. On client 1784, 20,283 elements of the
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

The summary attribute each field matches is in its Notes. The enum values
are in the table after this one. The fields without a summary attribute take
their names from the action struct in the 2016 client's debug symbols, whose
members have the same order and whose defaults are the values most elements
hold.

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | Bits. `512` on 76,909, `32` on the other 84 |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | `StartFrame` on 687 of 697 / 922 of 925 |
| `+0x0C` | f32 | end_frame | `EndFrame` on 1,163 of 1,196 / 1,252 of 1,265; `-1` on 2,925 of the 2,930 / 3,777 of the 3,781 without one |
| `+0x10` | f32 | animation_speed | `AnimationSpeed` on 1,746 of 1,796 / 2,392 of 2,432 |
| `+0x14` | f32 | vehicle_rotation_rate | `1` by default |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | `Rotation` in minus radians (90 is `-pi/2`) on 574 of 575 / 640 of 640 |
| `+0x20` | f32 | rotation_vertical | `RotationVertical` in minus radians on all 3,465 actions with one (the six class charts of `stamina_speed`), `0` on all others |
| `+0x24` | f32 | rotation_speed | Radians per second, `15.708` (900 degrees) by default |
| `+0x28` | f32 | rotation_look | `0` on all 76,993 |
| `+0x2C` | f32[4] | attach_bone_offset | `0`, `0`, `0`, `1` on all 76,993 |
| `+0x3C` | f32 | terminal_speed | `-1800` by default |
| `+0x40` | f32 | time_to_terminal_speed | Seconds, `0.5` by default |
| `+0x44` | i32 | start_avoid_time | `-1` on 4,078 of the 4,082 / 4,769 of the 4,990 without a `StartAvoidTime` in the summary, but equal to it on only 18 of 44 / 45 of 56 |
| `+0x48` | i32 | end_avoid_time | `-1` on 4,078 of the 4,082 / 4,769 of the 4,990 without an `EndAvoidTime` in the summary, but equal to it on only 18 of 44 / 37 of 56 |
| `+0x4C` | f32 | aim_ik | `0` on 74,476, `1` on 2,354 |
| `+0x50` | f32 | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | `-1` when not set |
| `+0x58` | i32 | face_morph_index | `-1` for none |
| `+0x5C` | f32 | face_morph_weight | `1` on all 76,993 |
| `+0x60` | f32 | camera_reset_time | Seconds, `0.3` by default |
| `+0x64` | u32 | action_time_bar_color | ARGB, `0xFFFFFFFF` by default |
| `+0x68` | f32 | camera_yaw_lock_limit | Radians, pi by default |
| `+0x6C` | f32 | camera_yaw_lock_offset | Radians |
| `+0x70` | f32 | curve_force | `0` on all 76,993 |
| `+0x74` | u32 | remain_sound_id_bits | One bit per sound ID |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | `DamageRate` on all 186 actions with one (`0.2`), `1` on nearly all others |
| `+0x88` | bytes[8] | unknown_88 | |
| `+0x90` | f32 | unknown_90 | |
| `+0x94` | f32 | stamina_speed | `StaminaSpeed` on 91,803 of the 91,839 actions of six class charts with a summary entry, and on all 1,993 of them whose value is not `1` (`2`, `0.5`, `0.3`, `0.2`, `0.1` and `0.015`) |
| `+0x98` | i32 | vary_max_sp_by_vehicle | `VaryMaxSpByVehicle` on all 68 actions with one (`1000`), `0` on all others |
| `+0x9C` | bytes[8] | unknown_9c | |
| `+0xA4` | f32 | animation_speed_dup | Same value as `animation_speed` on all 76,993 elements of the PcRaw file |
| `+0xA8` | f32 | unknown_a8 | |
| `+0xAC` | bytes[12] | unknown_ac | |
| `+0xB8` | i32 | max_varied_speed | `MaxVariedSpeed` on all 78 actions with one (`100`, `300` and `500`), `0` on all others |
| `+0xBC` | i32 | max_varied_speed_dup | Same value as `max_varied_speed` on all 91,839 actions |
| `+0xC0` | i32 | max_move_speed | `MaxMoveSpeed` on all 1,014 actions with one, `0` on all others |
| `+0xC4` | f32 | varied_animation_speed | `VariedAnimationSpeed` on all 108 actions with one, `0` on all others |
| `+0xC8` | i32 | base_varied_speed | `BaseVariedSpeed` on all 54 actions with one, `0` on all others |
| `+0xCC` | f32 | varied_speed_rate | `VariedSpeedRate` on all 54 actions with one (`-1.25`, `-1.1` and `-0.8`), `0` on all others |
| `+0xD0` | bytes[8] | unknown_d0 | |
| `+0xD8` | u8 | cur_servant_gear | `CurServantGear` on all 1,008 actions with one, `0` on all others |
| `+0xD9` | bytes[15] | unknown_d9 | |
| `+0xE8` | i32 | skill_no | `SkillNo` on 313 of 314 / 477 of 477; `0` on 62,269 of the 76,993 elements |
| `+0xEC` | u16 | social_action_key | `SocialActionKey` on all 246 actions with one |
| `+0xEE` | u16 | targeting_range | `2000` by default |
| `+0xF0` | u16 | mouse_mode_targeting_range | |
| `+0xF2` | bytes[2] | unknown_f2 | |
| `+0xF4` | i32 | apply_sp | `ApplySp` on 334 of 334 / 440 of 531; `0` on all 3,792 Archer actions without one |
| `+0xF8` | bytes[2] | unknown_f8 | |
| `+0xFA` | u16 | attack_absorb_amount | First number of `AttackAbsorbAmount` on 2,436 of 2,457 actions with one (`20` of `20 1`), the amount of the first type in `AttackAbsorbType` |
| `+0xFC` | u16 | attack_absorb_second_amount | Second number of `AttackAbsorbAmount`, or `0` where it has one number, on 2,447 of the 2,457 |
| `+0xFE` | u16[4] | attack_absorb_more_amounts | `0` on all 76,993 |
| `+0x106` | i16 | vary_wp | |
| `+0x108` | bytes[2] | unknown_108 | |
| `+0x10A` | i32 | need_combine_wave_point | `NeedCombineWavePoint` on all 325 actions with one, `0` on all others |
| `+0x10E` | bytes[3] | unknown_10e | |
| `+0x111` | u8 | unknown_111 | `0` on 76,981 of the 76,993 |
| `+0x112` | u8 | unknown_112 | `10` on all 76,993, as `RandomNumberRange` is in every summary entry; a constant, so not named |
| `+0x113` | u8 | unknown_113 | `0` on all 76,993 |
| `+0x114` | u8 | action_type | `ActionType` on 4,108 of 4,126 / 5,028 of 5,046; the misses are the 14 `Slope` actions and 4 others |
| `+0x115` | u8 | move_direction | `MoveDirection` on 4,089 of 4,095 / 5,030 of 5,032 named values |
| `+0x116` | u8 | sp_use_type | `SpUseType` on 872 of 879 / 1,224 of 1,320 |
| `+0x117` | u8 | camera_rotation | |
| `+0x118` | bytes[1] | unknown_118 | |
| `+0x119` | u8[3] | reset_event_count_types | `3` for none |
| `+0x11C` | u8 | guard_type | `GuardType` on 24,969 of the 25,132 actions of those six charts that have one. `0` on 66,678 of the 66,707 without |
| `+0x11D` | u8 | apply_speed_buff_type | `ApplySpeedBuffType` on 1,151 of 1,170 / 2,152 of 2,158 |
| `+0x11E` | u8 | need_buff_module | `182` on all 76,993, no buff module |
| `+0x11F` | u8 | blending_type | `5` for none |
| `+0x120` | u8 | look_at_type | |
| `+0x121` | u8 | tilt_type | |
| `+0x122` | u8 | cross_hair_type | |
| `+0x123` | u8 | camera_reset_type | |
| `+0x124` | u8 | action_time_bar_type | |
| `+0x125` | u8 | weight_level | `4` (none) on all 76,993 |
| `+0x126` | u8[6] | attack_absorb_types | `6` for none |
| `+0x12C` | u8[6] | attack_absorb_count_types | |
| `+0x132` | u8 | sub_resource_type | `SubResourceType` on all 91,839 actions |
| `+0x133` | u8 | damage_type_for_die_action | `15` (none) on all 76,993 |
| `+0x134` | u8 | external_branch_type | |
| `+0x135` | u8 | navigation_type | Bit flags of `NavigationType` on 4,108 of 4,126 / 5,036 of 5,046 |
| `+0x136` | u8 | interaction_type | `InteractionType` on all 704 actions with one |
| `+0x137` | u8 | exp_give_to_vehicle_type | `2` (none) on all 76,993 |
| `+0x138` | u8 | character_shape_type | |
| `+0x139` | u8 | vehicle_skill_key | `VehicleSkillKey` on all 1,804 actions with one, `0` on all others |
| `+0x13A` | u8 | quick_time_event_type | `10` for none |
| `+0x13B` | u8 | battle_aimed_action_type | `BattleAimedActionType` on all 91,839 actions |
| `+0x13C` | bytes[1] | unknown_13c | |
| `+0x13D` | u8 | skip_root_transition_blending | |
| `+0x13E` | u8 | idle_stance_ik | |
| `+0x13F` | u8 | four_leg_stance_ik | |
| `+0x140` | u8 | attach_terrain_type | |
| `+0x141` | u8 | item_access_level | `ItemAccessLevel` on 587 of 587 / 702 of 702 |
| `+0x142` | u8 | add_dv | |
| `+0x143` | u8 | add_pv | `AddPv` on 2,678 of 2,680 actions with one |
| `+0x144` | u8 | aim_cannon | |
| `+0x145` | bytes[5] | unknown_145 | |
| `+0x14A` | u8[7] | action_flags | See Element Parameter Flags |

The enum values below are the ones the matched actions use, unless the row
names another source.

| Field | Values |
| --- | --- |
| `action_type` | `Move` 0, `ForcedMove` 1, `Attack` 2, `ArrowAttack` 3, `Skill` 4, `ArrowSkill` 5, `CombineWave` 6, `Defence` 7, `Misc` 8, `Catch` 9, `Collect` 10, `Product_Prepare` 11, `Product_Failed` 12, `Product_Start` 13, `Product_Wait` 14, `Product_Progress` 15, `Product_Finish` 16, `RideOn_Prepare` 17, `RideOn_Failed` 19, `RideOff_Do` 21, `Arrest_Target` 30, `Die` 31, `Build_Tent` 34, `TakeDown_Tent` 35, `MiniGame17` 53, `UseItem` 58, `Manufacture` 59, `ClimbWall1` 60, `ClimbWall2` 61, `ClimbWall3` 62, `RepairItem` 64, `Taming_Start` 65, `Taming_Step1` 66, `Taming_Step2` 67, `Taming_End` 68, `ReadBook` 69, `Campfire` 70, `SwimmingStep` 71, `CanntSwimmingStep` 72, `UseInstallation_Prepare` 73, `UseInstallation_Do` 74, `UseInstallation_Failed` 75, `UsingInstallation` 76, `FinishUseInstallation` 77, `WaitIdle` 78, `Takedown_Cannon` 81, `SummonCharacter` 82, `Alchemy` 83, `Commond_Repair` 84, `ActiveSkill` 85, `Building_Upgrade` 86, `Banquet` 91, `DefencePose` 94, `Training` 95, `GrenadePrepare` 101, `GrenadeStart` 103, `Build_Tent_Kit` 105, `IceFishingMiniGame` 106 |
| `move_direction` | `Foward` 0, `Foward_Direction` 2, `Backward_Direction` 3, `Foward_Direction_Fix` 4, `Backward_Direction_Fix` 5, `Foward_Camera_Direction` 8 (the server's spelling) |
| `sp_use_type` | `Once` 0, `Continue` 1, `Recover` 2, `Stop` 3, `Reset` 4, `None` 5, the order of the server code's `ESpUseType`. The matched actions use 0, 1 and 3; `Recover` 2 is on 3,247 of 3,247 / 3,698 of 3,726 actions whose entry has no `SpUseType` |
| `apply_speed_buff_type` | `Move` 0, `Attack` 1, `Cast` 2, `None` 3, the order of the server code's `EApplySpeedBuffType`. The matched actions use 0 and 1; `None` 3 is on all 2,956 / 2,888 actions whose entry has none. On client 3561 the value of an action without one is `5` |
| `guard_type` | `None` 0, `SuperArmor` 1, `Defence` 2, `DefenceAndRotate` 3, `Avoid` 4, `DamageImmune` 5, `SuperDefence` 6, `DontAggroMonster` 7, the order of the names in the decompiled version 1784 server code. The matched actions use 0, 1, 2, 4, 6 and 7. The client's words for three of them are Super Armor (1), Forward Guard (2) and Invincible (4): on client 3561, 16 of 16, 14 of 14 and 7 of 8 skills whose description names one have an action with that type |
| `sub_resource_type` | `Skill` 0, `Magazine` 1 |
| `interaction_type` | `Self` 4, `NoInterAction` 5 (the server's spelling), 6 on an action without one |
| `battle_aimed_action_type` | 0 on an action without one, `Crouch` 1, `Creep` 2 |
| `camera_rotation` | `FreeRotation` 0, `ForceRotation` 1, `SmoothForceRotation` 2, `CharacterRotation` 3, `SetAndFreeRotation` 4, `FixRotation` 5 (2016 client) |
| `reset_event_count_types` | `Attack` 0, `Damaged` 1, `Guard` 2, 3 for none (2016 client) |
| `blending_type` | `GroundSlope` 0, `Direction` 1, `Cloak` 2 (2016 client), 5 for none |
| `look_at_type` | `None` 0, `Target` 1, `Camera` 2 (2016 client) |
| `tilt_type` | `None` 0, `On` 1, `PitchOnly` 2 (2016 client) |
| `cross_hair_type` | `None` 0, `Arrow` 1 (2016 client) |
| `camera_reset_type` | `All` 0, `Fov` 1, `Pos` 2, `None` 3 (2016 client) |
| `action_time_bar_type` | `Hide` 0, `Show` 1, `Remain` 2 (2016 client) |
| `attack_absorb_types` | `HP` 0, `MP` 1, `SP` 2, `SubResourcePoint` 3 (2016 client), 6 for none and 8 for none on client 3561 |
| `attack_absorb_count_types` | `Once` 0, `PerHit` 1 (2016 client) |
| `external_branch_type` | `Immediately` 0, `End` 1, `No` 2 (2016 client) |
| `attach_terrain_type` | `Ground` 0, `Air` 1, `OnWater` 2, `UnderWater` 3 (2016 client). 6 and 7 are newer and not known, and 7 is only on `Rider` board actions |
| `navigation_type` | `air` 0x01, `wall` 0x02, `reserved0` 0x04, `reserved1` 0x08, `ground` 0x10, `under_ground` 0x20, `water` 0x40, `under_water` 0x80 |

## Layout 17

CallLuaEvent (`0x6F`) has a u32 less, no event has a type after `0xAB`, and the
Effect Data has three sizes.

### Effect Data (variable: 122 bytes + ray, parameters and attachments)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | switch_id_ref | |
| `+0x04` | u32 | effect_file_ref | |
| `+0x08` | u64 | parameter_size | `106` on the charts up to client 1608, `115` from client 1614 to 1698 and `116` from client 1704 on |
| `+0x10` | f32[3] | scale_random | |
| `+0x1C` | f32[3] | angle_random | |
| `+0x28` | f32[3] | rotation_adder | |
| `+0x34` | f32[3] | init_rotation | |
| `+0x40` | f32 | fresnel | |
| `+0x44` | f32 | distance_fade | |
| `+0x48` | f32 | soft_distance | |
| `+0x4C` | f32 | light_intensity | |
| `+0x50` | f32 | light_size | |
| `+0x54` | f32 | light_near | |
| `+0x58` | f32[3] | light_color | |
| `+0x64` | f32 | light_lifetime | |
| `+0x68` | f32 | light_on_time | |
| `+0x6C` | f32 | light_off_time | |
| `+0x70` | f32 | opacity | |
| `+0x74` | Effect Ray if parameter_size != 106 | ray | |
| `ray+0x00` | u8 | part_index | |
| `ray+0x01` | u8 | angle_type | |
| `ray+0x02` | u8 | bone_rotation_type | |
| `ray+0x03` | u8 | attachment_count | Byte `0x67` of 106-byte parameters, byte `0x70` of the longer ones |
| `ray+0x04` | u8 if parameter_size = 116 | is_ignore | |
| `is_ignore+0x00` | u16 | flags | See Effect Flags |
| `is_ignore+0x02` | Effect Attachment[attachment_count] | attachments | |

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
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[28] | unknown_9c | |
| `+0xB8` | i32 | max_varied_speed | |
| `+0xBC` | i32 | max_varied_speed_dup | |
| `+0xC0` | i32 | max_move_speed | |
| `+0xC4` | f32 | varied_animation_speed | |
| `+0xC8` | i32 | base_varied_speed | |
| `+0xCC` | f32 | varied_speed_rate | |
| `+0xD0` | bytes[8] | unknown_d0 | |
| `+0xD8` | u8 | cur_servant_gear | |
| `+0xD9` | bytes[7] | unknown_d9 | |
| `+0xE0` | i32 | skill_no | |
| `+0xE4` | u16 | social_action_key | |
| `+0xE6` | u16 | targeting_range | |
| `+0xE8` | u16 | mouse_mode_targeting_range | |
| `+0xEA` | bytes[2] | unknown_ea | |
| `+0xEC` | i32 | apply_sp | |
| `+0xF0` | bytes[2] | unknown_f0 | |
| `+0xF2` | u16 | attack_absorb_amount | |
| `+0xF4` | u16 | attack_absorb_second_amount | |
| `+0xF6` | u16[4] | attack_absorb_more_amounts | |
| `+0xFE` | i16 | vary_wp | |
| `+0x100` | bytes[2] | unknown_100 | |
| `+0x102` | i32 | need_combine_wave_point | |
| `+0x106` | bytes[6] | unknown_106 | |
| `+0x10C` | u8 | action_type | |
| `+0x10D` | u8 | move_direction | |
| `+0x10E` | u8 | sp_use_type | |
| `+0x10F` | u8 | camera_rotation | |
| `+0x110` | bytes[1] | unknown_110 | |
| `+0x111` | u8[3] | reset_event_count_types | |
| `+0x114` | u8 | guard_type | |
| `+0x115` | u8 | apply_speed_buff_type | |
| `+0x116` | u8 | need_buff_module | |
| `+0x117` | u8 | blending_type | |
| `+0x118` | u8 | look_at_type | |
| `+0x119` | u8 | tilt_type | |
| `+0x11A` | u8 | cross_hair_type | |
| `+0x11B` | u8 | camera_reset_type | |
| `+0x11C` | u8 | action_time_bar_type | |
| `+0x11D` | u8 | weight_level | |
| `+0x11E` | u8[6] | attack_absorb_types | |
| `+0x124` | u8[6] | attack_absorb_count_types | |
| `+0x12A` | u8 | sub_resource_type | |
| `+0x12B` | u8 | damage_type_for_die_action | |
| `+0x12C` | u8 | external_branch_type | |
| `+0x12D` | u8 | navigation_type | |
| `+0x12E` | u8 | interaction_type | |
| `+0x12F` | u8 | exp_give_to_vehicle_type | |
| `+0x130` | u8 | character_shape_type | |
| `+0x131` | u8 | vehicle_skill_key | |
| `+0x132` | u8 | quick_time_event_type | |
| `+0x133` | u8 | battle_aimed_action_type | |
| `+0x134` | bytes[1] | unknown_134 | |
| `+0x135` | u8 | skip_root_transition_blending | |
| `+0x136` | u8 | idle_stance_ik | |
| `+0x137` | u8 | four_leg_stance_ik | |
| `+0x138` | u8 | attach_terrain_type | |
| `+0x139` | u8 | item_access_level | |
| `+0x13A` | u8 | add_dv | |
| `+0x13B` | u8 | add_pv | |
| `+0x13C` | u8 | aim_cannon | |
| `+0x13D` | bytes[5] | unknown_13d | |
| `+0x142` | u8[7] | action_flags | |

## Layout 15

An Element has one string, and the frame event types from `0x99` on have a
number three higher than in Layout 16: ResetUpper is `0x9C` and PlayAnimation
`0xAE`. The types `0x99` to `0x9B` between are on no chart read. The parameters
are 323 bytes on client 1519 and 330 bytes from client 1524 on.

### Frame Event (variable: 20 bytes + sets and type fields)

The fields after the sets depend on `type`; see Frame Event Types. A type from `0x9C` on is the type
three lower in that table.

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
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[28] | unknown_9c | |
| `+0xB8` | i32 | max_varied_speed | |
| `+0xBC` | i32 | max_varied_speed_dup | |
| `+0xC0` | i32 | max_move_speed | |
| `+0xC4` | f32 | varied_animation_speed | |
| `+0xC8` | i32 | base_varied_speed | |
| `+0xCC` | f32 | varied_speed_rate | |
| `+0xD0` | bytes[8] | unknown_d0 | |
| `+0xD8` | u8 | cur_servant_gear | |
| `+0xD9` | bytes[7] | unknown_d9 | |
| `+0xE0` | i32 | skill_no | |
| `+0xE4` | u16 | social_action_key | |
| `+0xE6` | u16 | targeting_range | |
| `+0xE8` | u16 | mouse_mode_targeting_range | |
| `+0xEA` | bytes[2] | unknown_ea | |
| `+0xEC` | i32 | apply_sp | |
| `+0xF0` | bytes[2] | unknown_f0 | |
| `+0xF2` | u16 | attack_absorb_amount | |
| `+0xF4` | u16 | attack_absorb_second_amount | |
| `+0xF6` | u16[4] | attack_absorb_more_amounts | |
| `+0xFE` | i16 | vary_wp | |
| `+0x100` | bytes[2] | unknown_100 | |
| `+0x102` | i32 | need_combine_wave_point | |
| `+0x106` | bytes[6] | unknown_106 | |
| `+0x10C` | u8 | action_type | |
| `+0x10D` | u8 | move_direction | |
| `+0x10E` | u8 | sp_use_type | |
| `+0x10F` | u8 | camera_rotation | |
| `+0x110` | bytes[1] | unknown_110 | |
| `+0x111` | u8[3] | reset_event_count_types | |
| `+0x114` | u8 | guard_type | |
| `+0x115` | u8 | apply_speed_buff_type | |
| `+0x116` | u8 | need_buff_module | |
| `+0x117` | u8 | blending_type | |
| `+0x118` | u8 | look_at_type | |
| `+0x119` | u8 | tilt_type | |
| `+0x11A` | u8 | cross_hair_type | |
| `+0x11B` | u8 | camera_reset_type | |
| `+0x11C` | u8 | action_time_bar_type | |
| `+0x11D` | u8 | weight_level | |
| `+0x11E` | u8[6] | attack_absorb_types | |
| `+0x124` | u8[6] | attack_absorb_count_types | |
| `+0x12A` | u8 | sub_resource_type | |
| `+0x12B` | u8 | damage_type_for_die_action | |
| `+0x12C` | u8 | external_branch_type | |
| `+0x12D` | u8 | navigation_type | |
| `+0x12E` | u8 | interaction_type | |
| `+0x12F` | u8 | exp_give_to_vehicle_type | |
| `+0x130` | u8 | character_shape_type | |
| `+0x131` | u8 | vehicle_skill_key | |
| `+0x132` | u8 | quick_time_event_type | |
| `+0x133` | u8 | battle_aimed_action_type | |
| `+0x134` | bytes[1] | unknown_134 | |
| `+0x135` | u8 | skip_root_transition_blending | |
| `+0x136` | u8 | idle_stance_ik | |
| `+0x137` | u8 | four_leg_stance_ik | |
| `+0x138` | u8 | attach_terrain_type | |
| `+0x139` | u8 | item_access_level | |
| `+0x13A` | u8 | add_dv | |
| `+0x13B` | u8 | add_pv | |
| `+0x13C` | u8 | aim_cannon | |
| `+0x13D` | bytes[6] | unknown_13d | |
| `+0x143` | u8[7] | action_flags | |

### Element Parameters 323 (323 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[28] | unknown_9c | |
| `+0xB8` | i32 | max_varied_speed | |
| `+0xBC` | i32 | max_varied_speed_dup | |
| `+0xC0` | i32 | max_move_speed | |
| `+0xC4` | f32 | varied_animation_speed | |
| `+0xC8` | i32 | base_varied_speed | |
| `+0xCC` | f32 | varied_speed_rate | |
| `+0xD0` | bytes[8] | unknown_d0 | |
| `+0xD8` | u8 | cur_servant_gear | |
| `+0xD9` | bytes[1] | unknown_d9 | |
| `+0xDA` | i32 | skill_no | |
| `+0xDE` | u16 | social_action_key | |
| `+0xE0` | u16 | targeting_range | |
| `+0xE2` | u16 | mouse_mode_targeting_range | |
| `+0xE4` | bytes[2] | unknown_e4 | |
| `+0xE6` | i32 | apply_sp | |
| `+0xEA` | bytes[2] | unknown_ea | |
| `+0xEC` | u16 | attack_absorb_amount | |
| `+0xEE` | u16 | attack_absorb_second_amount | |
| `+0xF0` | u16[4] | attack_absorb_more_amounts | |
| `+0xF8` | i16 | vary_wp | |
| `+0xFA` | bytes[2] | unknown_fa | |
| `+0xFC` | i32 | need_combine_wave_point | |
| `+0x100` | bytes[6] | unknown_100 | |
| `+0x106` | u8 | action_type | |
| `+0x107` | u8 | move_direction | |
| `+0x108` | u8 | sp_use_type | |
| `+0x109` | u8 | camera_rotation | |
| `+0x10A` | bytes[1] | unknown_10a | |
| `+0x10B` | u8[3] | reset_event_count_types | |
| `+0x10E` | u8 | guard_type | |
| `+0x10F` | u8 | apply_speed_buff_type | |
| `+0x110` | u8 | need_buff_module | |
| `+0x111` | u8 | blending_type | |
| `+0x112` | u8 | look_at_type | |
| `+0x113` | u8 | tilt_type | |
| `+0x114` | u8 | cross_hair_type | |
| `+0x115` | u8 | camera_reset_type | |
| `+0x116` | u8 | action_time_bar_type | |
| `+0x117` | u8 | weight_level | |
| `+0x118` | u8[6] | attack_absorb_types | |
| `+0x11E` | u8[6] | attack_absorb_count_types | |
| `+0x124` | u8 | sub_resource_type | |
| `+0x125` | u8 | damage_type_for_die_action | |
| `+0x126` | u8 | external_branch_type | |
| `+0x127` | u8 | navigation_type | |
| `+0x128` | u8 | interaction_type | |
| `+0x129` | u8 = 2 | exp_give_to_vehicle_type | `2` on every element read |
| `+0x12A` | u8 | character_shape_type | |
| `+0x12B` | u8 | vehicle_skill_key | |
| `+0x12C` | u8 | quick_time_event_type | |
| `+0x12D` | u8 | battle_aimed_action_type | |
| `+0x12E` | bytes[1] | unknown_12e | |
| `+0x12F` | u8 | skip_root_transition_blending | |
| `+0x130` | u8 | idle_stance_ik | |
| `+0x131` | u8 | four_leg_stance_ik | |
| `+0x132` | u8 | attach_terrain_type | |
| `+0x133` | u8 | item_access_level | |
| `+0x134` | u8 | add_dv | |
| `+0x135` | u8 | add_pv | |
| `+0x136` | u8 | aim_cannon | |
| `+0x137` | bytes[5] | unknown_137 | |
| `+0x13C` | u8[7] | action_flags | |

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
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[28] | unknown_9c | |
| `+0xB8` | i32 | max_varied_speed | |
| `+0xBC` | i32 | max_varied_speed_dup | |
| `+0xC0` | i32 | max_move_speed | |
| `+0xC4` | f32 | varied_animation_speed | |
| `+0xC8` | i32 | base_varied_speed | |
| `+0xCC` | f32 | varied_speed_rate | |
| `+0xD0` | bytes[8] | unknown_d0 | |
| `+0xD8` | u8 | cur_servant_gear | |
| `+0xD9` | bytes[1] | unknown_d9 | |
| `+0xDA` | i32 | skill_no | |
| `+0xDE` | u16 | social_action_key | |
| `+0xE0` | u16 | targeting_range | |
| `+0xE2` | u16 | mouse_mode_targeting_range | |
| `+0xE4` | bytes[2] | unknown_e4 | |
| `+0xE6` | i32 | apply_sp | |
| `+0xEA` | bytes[2] | unknown_ea | |
| `+0xEC` | u16 | attack_absorb_amount | |
| `+0xEE` | u16 | attack_absorb_second_amount | |
| `+0xF0` | u16[4] | attack_absorb_more_amounts | |
| `+0xF8` | i16 | vary_wp | |
| `+0xFA` | bytes[2] | unknown_fa | |
| `+0xFC` | i32 | need_combine_wave_point | |
| `+0x100` | bytes[6] | unknown_100 | |
| `+0x106` | u8 | action_type | |
| `+0x107` | u8 | move_direction | |
| `+0x108` | u8 | sp_use_type | |
| `+0x109` | u8 | camera_rotation | |
| `+0x10A` | u8[3] | reset_event_count_types | |
| `+0x10D` | u8 | guard_type | |
| `+0x10E` | u8 | apply_speed_buff_type | |
| `+0x10F` | u8 | need_buff_module | |
| `+0x110` | u8 | blending_type | |
| `+0x111` | u8 | look_at_type | |
| `+0x112` | u8 | tilt_type | |
| `+0x113` | u8 | cross_hair_type | |
| `+0x114` | u8 | camera_reset_type | |
| `+0x115` | u8 | action_time_bar_type | |
| `+0x116` | u8 | weight_level | |
| `+0x117` | u8[6] | attack_absorb_types | |
| `+0x11D` | u8[6] | attack_absorb_count_types | |
| `+0x123` | u8 | sub_resource_type | |
| `+0x124` | u8 | damage_type_for_die_action | |
| `+0x125` | u8 | external_branch_type | |
| `+0x126` | u8 | navigation_type | |
| `+0x127` | u8 | interaction_type | |
| `+0x128` | u8 = 2 | exp_give_to_vehicle_type | `2` on every element read |
| `+0x129` | u8 | character_shape_type | |
| `+0x12A` | u8 | vehicle_skill_key | |
| `+0x12B` | u8 | quick_time_event_type | |
| `+0x12C` | u8 | battle_aimed_action_type | |
| `+0x12D` | bytes[1] | unknown_12d | |
| `+0x12E` | u8 | skip_root_transition_blending | |
| `+0x12F` | u8 | idle_stance_ik | |
| `+0x130` | u8 | four_leg_stance_ik | |
| `+0x131` | u8 | attach_terrain_type | |
| `+0x132` | u8 | item_access_level | |
| `+0x133` | u8 | add_dv | |
| `+0x134` | u8 | add_pv | |
| `+0x135` | u8 | aim_cannon | |
| `+0x136` | bytes[6] | unknown_136 | |
| `+0x13C` | u8[7] | action_flags | |

### Element Parameters 321 (321 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[28] | unknown_9c | |
| `+0xB8` | i32 | max_varied_speed | |
| `+0xBC` | i32 | max_varied_speed_dup | |
| `+0xC0` | i32 | max_move_speed | |
| `+0xC4` | f32 | varied_animation_speed | |
| `+0xC8` | i32 | base_varied_speed | |
| `+0xCC` | f32 | varied_speed_rate | |
| `+0xD0` | bytes[8] | unknown_d0 | |
| `+0xD8` | u8 | cur_servant_gear | |
| `+0xD9` | bytes[1] | unknown_d9 | |
| `+0xDA` | i32 | skill_no | |
| `+0xDE` | u16 | social_action_key | |
| `+0xE0` | u16 | targeting_range | |
| `+0xE2` | u16 | mouse_mode_targeting_range | |
| `+0xE4` | bytes[2] | unknown_e4 | |
| `+0xE6` | i32 | apply_sp | |
| `+0xEA` | bytes[2] | unknown_ea | |
| `+0xEC` | u16 | attack_absorb_amount | |
| `+0xEE` | u16 | attack_absorb_second_amount | |
| `+0xF0` | u16[4] | attack_absorb_more_amounts | |
| `+0xF8` | i16 | vary_wp | |
| `+0xFA` | bytes[2] | unknown_fa | |
| `+0xFC` | i32 | need_combine_wave_point | |
| `+0x100` | bytes[6] | unknown_100 | |
| `+0x106` | u8 | action_type | |
| `+0x107` | u8 | move_direction | |
| `+0x108` | u8 | sp_use_type | |
| `+0x109` | u8 | camera_rotation | |
| `+0x10A` | u8[3] | reset_event_count_types | |
| `+0x10D` | u8 | guard_type | |
| `+0x10E` | u8 | apply_speed_buff_type | |
| `+0x10F` | u8 | need_buff_module | |
| `+0x110` | u8 | blending_type | |
| `+0x111` | u8 | look_at_type | |
| `+0x112` | u8 | tilt_type | |
| `+0x113` | u8 | cross_hair_type | |
| `+0x114` | u8 | camera_reset_type | |
| `+0x115` | u8 | action_time_bar_type | |
| `+0x116` | u8 | weight_level | |
| `+0x117` | u8[6] | attack_absorb_types | |
| `+0x11D` | u8[6] | attack_absorb_count_types | |
| `+0x123` | u8 | sub_resource_type | |
| `+0x124` | u8 | damage_type_for_die_action | |
| `+0x125` | u8 | external_branch_type | |
| `+0x126` | u8 | navigation_type | |
| `+0x127` | u8 | interaction_type | |
| `+0x128` | u8 | exp_give_to_vehicle_type | |
| `+0x129` | u8 | character_shape_type | |
| `+0x12A` | u8 | vehicle_skill_key | |
| `+0x12B` | u8 | quick_time_event_type | |
| `+0x12C` | u8 | battle_aimed_action_type | |
| `+0x12D` | bytes[1] | unknown_12d | |
| `+0x12E` | u8 | skip_root_transition_blending | |
| `+0x12F` | u8 | idle_stance_ik | |
| `+0x130` | u8 | four_leg_stance_ik | |
| `+0x131` | u8 | attach_terrain_type | |
| `+0x132` | u8 | item_access_level | |
| `+0x133` | u8 | add_dv | |
| `+0x134` | u8 | add_pv | |
| `+0x135` | u8 | aim_cannon | |
| `+0x136` | bytes[4] | unknown_136 | |
| `+0x13A` | u8[7] | action_flags | |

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
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[44] | unknown_9c | |
| `+0xC8` | i32 | skill_no | |
| `+0xCC` | u16 | social_action_key | |
| `+0xCE` | u16 | targeting_range | |
| `+0xD0` | u16 | mouse_mode_targeting_range | |
| `+0xD2` | bytes[2] | unknown_d2 | |
| `+0xD4` | i32 | apply_sp | |
| `+0xD8` | bytes[2] | unknown_d8 | |
| `+0xDA` | u16 | attack_absorb_amount | |
| `+0xDC` | u16 | attack_absorb_second_amount | |
| `+0xDE` | u16[4] | attack_absorb_more_amounts | |
| `+0xE6` | i16 | vary_wp | |
| `+0xE8` | bytes[2] | unknown_e8 | |
| `+0xEA` | i32 | need_combine_wave_point | |
| `+0xEE` | bytes[6] | unknown_ee | |
| `+0xF4` | u8 | action_type | |
| `+0xF5` | u8 | move_direction | |
| `+0xF6` | u8 | sp_use_type | |
| `+0xF7` | u8 | camera_rotation | |
| `+0xF8` | u8[3] | reset_event_count_types | |
| `+0xFB` | u8 | guard_type | |
| `+0xFC` | u8 | apply_speed_buff_type | |
| `+0xFD` | u8 | need_buff_module | |
| `+0xFE` | u8 | blending_type | |
| `+0xFF` | u8 | look_at_type | |
| `+0x100` | u8 | tilt_type | |
| `+0x101` | u8 | cross_hair_type | |
| `+0x102` | u8 | camera_reset_type | |
| `+0x103` | u8 | action_time_bar_type | |
| `+0x104` | u8 | weight_level | |
| `+0x105` | u8[6] | attack_absorb_types | |
| `+0x10B` | u8[6] | attack_absorb_count_types | |
| `+0x111` | u8 | sub_resource_type | |
| `+0x112` | u8 | damage_type_for_die_action | |
| `+0x113` | u8 | external_branch_type | |
| `+0x114` | u8 | navigation_type | |
| `+0x115` | u8 | interaction_type | |
| `+0x116` | u8 | exp_give_to_vehicle_type | |
| `+0x117` | u8 | character_shape_type | |
| `+0x118` | u8 | vehicle_skill_key | |
| `+0x119` | u8 | quick_time_event_type | |
| `+0x11A` | u8 | battle_aimed_action_type | |
| `+0x11B` | bytes[1] | unknown_11b | |
| `+0x11C` | u8 | skip_root_transition_blending | |
| `+0x11D` | u8 | idle_stance_ik | |
| `+0x11E` | u8 | four_leg_stance_ik | |
| `+0x11F` | u8 | attach_terrain_type | |
| `+0x120` | u8 | item_access_level | |
| `+0x121` | u8 | add_dv | |
| `+0x122` | u8 | add_pv | |
| `+0x123` | u8 | aim_cannon | |
| `+0x124` | bytes[4] | unknown_124 | |
| `+0x128` | u8[7] | action_flags | |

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
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[28] | unknown_9c | |
| `+0xB8` | i32 | skill_no | |
| `+0xBC` | u16 | social_action_key | |
| `+0xBE` | u16 | targeting_range | |
| `+0xC0` | u16 | mouse_mode_targeting_range | |
| `+0xC2` | bytes[2] | unknown_c2 | |
| `+0xC4` | i32 | apply_sp | |
| `+0xC8` | bytes[2] | unknown_c8 | |
| `+0xCA` | u16 | attack_absorb_amount | |
| `+0xCC` | u16 | attack_absorb_second_amount | |
| `+0xCE` | u16[4] | attack_absorb_more_amounts | |
| `+0xD6` | i16 | vary_wp | |
| `+0xD8` | bytes[2] | unknown_d8 | |
| `+0xDA` | i32 | need_combine_wave_point | |
| `+0xDE` | bytes[6] | unknown_de | |
| `+0xE4` | u8 | action_type | |
| `+0xE5` | u8 | move_direction | |
| `+0xE6` | u8 | sp_use_type | |
| `+0xE7` | u8 | camera_rotation | |
| `+0xE8` | u8[3] | reset_event_count_types | |
| `+0xEB` | u8 | guard_type | |
| `+0xEC` | u8 | apply_speed_buff_type | |
| `+0xED` | u8 | need_buff_module | |
| `+0xEE` | u8 | blending_type | |
| `+0xEF` | u8 | look_at_type | |
| `+0xF0` | u8 | tilt_type | |
| `+0xF1` | u8 | cross_hair_type | |
| `+0xF2` | u8 | camera_reset_type | |
| `+0xF3` | u8 | action_time_bar_type | |
| `+0xF4` | u8 | weight_level | |
| `+0xF5` | u8[6] | attack_absorb_types | |
| `+0xFB` | u8[6] | attack_absorb_count_types | |
| `+0x101` | u8 | sub_resource_type | |
| `+0x102` | u8 | damage_type_for_die_action | |
| `+0x103` | u8 | external_branch_type | |
| `+0x104` | u8 | navigation_type | |
| `+0x105` | u8 | interaction_type | |
| `+0x106` | u8 | exp_give_to_vehicle_type | |
| `+0x107` | u8 | character_shape_type | |
| `+0x108` | u8 | vehicle_skill_key | |
| `+0x109` | u8 | quick_time_event_type | |
| `+0x10A` | u8 | battle_aimed_action_type | |
| `+0x10B` | bytes[1] | unknown_10b | |
| `+0x10C` | u8 | skip_root_transition_blending | |
| `+0x10D` | u8 | idle_stance_ik | |
| `+0x10E` | u8 | four_leg_stance_ik | |
| `+0x10F` | u8 | attach_terrain_type | |
| `+0x110` | u8 | item_access_level | |
| `+0x111` | u8 | add_dv | |
| `+0x112` | u8 | add_pv | |
| `+0x113` | u8 | aim_cannon | |
| `+0x114` | bytes[4] | unknown_114 | |
| `+0x118` | u8[7] | action_flags | |

### Element Parameters 283 (283 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[24] | unknown_9c | |
| `+0xB4` | i32 | skill_no | |
| `+0xB8` | u16 | social_action_key | |
| `+0xBA` | u16 | targeting_range | |
| `+0xBC` | u16 | mouse_mode_targeting_range | |
| `+0xBE` | bytes[2] | unknown_be | |
| `+0xC0` | i32 | apply_sp | |
| `+0xC4` | bytes[2] | unknown_c4 | |
| `+0xC6` | u16 | attack_absorb_amount | |
| `+0xC8` | u16 | attack_absorb_second_amount | |
| `+0xCA` | u16[4] | attack_absorb_more_amounts | |
| `+0xD2` | i16 | vary_wp | |
| `+0xD4` | bytes[2] | unknown_d4 | |
| `+0xD6` | i32 | need_combine_wave_point | |
| `+0xDA` | bytes[6] | unknown_da | |
| `+0xE0` | u8 | action_type | |
| `+0xE1` | u8 | move_direction | |
| `+0xE2` | u8 | sp_use_type | |
| `+0xE3` | u8 | camera_rotation | |
| `+0xE4` | u8[3] | reset_event_count_types | |
| `+0xE7` | u8 | guard_type | |
| `+0xE8` | u8 | apply_speed_buff_type | |
| `+0xE9` | u8 | need_buff_module | |
| `+0xEA` | u8 | blending_type | |
| `+0xEB` | u8 | look_at_type | |
| `+0xEC` | u8 | tilt_type | |
| `+0xED` | u8 | cross_hair_type | |
| `+0xEE` | u8 | camera_reset_type | |
| `+0xEF` | u8 | action_time_bar_type | |
| `+0xF0` | u8 | weight_level | |
| `+0xF1` | u8[6] | attack_absorb_types | |
| `+0xF7` | u8[6] | attack_absorb_count_types | |
| `+0xFD` | u8 | sub_resource_type | |
| `+0xFE` | u8 | damage_type_for_die_action | |
| `+0xFF` | u8 | external_branch_type | |
| `+0x100` | u8 | navigation_type | |
| `+0x101` | u8 | interaction_type | |
| `+0x102` | u8 | exp_give_to_vehicle_type | |
| `+0x103` | u8 | character_shape_type | |
| `+0x104` | u8 | vehicle_skill_key | |
| `+0x105` | u8 | quick_time_event_type | |
| `+0x106` | u8 | battle_aimed_action_type | |
| `+0x107` | bytes[1] | unknown_107 | |
| `+0x108` | u8 | skip_root_transition_blending | |
| `+0x109` | u8 | idle_stance_ik | |
| `+0x10A` | u8 | four_leg_stance_ik | |
| `+0x10B` | u8 | attach_terrain_type | |
| `+0x10C` | u8 | item_access_level | |
| `+0x10D` | u8 | add_dv | |
| `+0x10E` | u8 | add_pv | |
| `+0x10F` | u8 | aim_cannon | |
| `+0x110` | bytes[4] | unknown_110 | |
| `+0x114` | u8[7] | action_flags | |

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
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[20] | unknown_9c | |
| `+0xB0` | i32 | skill_no | |
| `+0xB4` | u16 | social_action_key | |
| `+0xB6` | u16 | targeting_range | |
| `+0xB8` | u16 | mouse_mode_targeting_range | |
| `+0xBA` | bytes[2] | unknown_ba | |
| `+0xBC` | i32 | apply_sp | |
| `+0xC0` | bytes[2] | unknown_c0 | |
| `+0xC2` | u16 | attack_absorb_amount | |
| `+0xC4` | u16 | attack_absorb_second_amount | |
| `+0xC6` | u16[4] | attack_absorb_more_amounts | |
| `+0xCE` | i16 | vary_wp | |
| `+0xD0` | bytes[2] | unknown_d0 | |
| `+0xD2` | i32 | need_combine_wave_point | |
| `+0xD6` | bytes[6] | unknown_d6 | |
| `+0xDC` | u8 | action_type | |
| `+0xDD` | u8 | move_direction | |
| `+0xDE` | u8 | sp_use_type | |
| `+0xDF` | u8 | camera_rotation | |
| `+0xE0` | u8[3] | reset_event_count_types | |
| `+0xE3` | u8 | guard_type | |
| `+0xE4` | u8 | apply_speed_buff_type | |
| `+0xE5` | u8 | need_buff_module | |
| `+0xE6` | u8 | blending_type | |
| `+0xE7` | u8 | look_at_type | |
| `+0xE8` | u8 | tilt_type | |
| `+0xE9` | u8 | cross_hair_type | |
| `+0xEA` | u8 | camera_reset_type | |
| `+0xEB` | u8 | action_time_bar_type | |
| `+0xEC` | u8 | weight_level | |
| `+0xED` | u8[6] | attack_absorb_types | |
| `+0xF3` | u8[6] | attack_absorb_count_types | |
| `+0xF9` | u8 | sub_resource_type | |
| `+0xFA` | u8 | damage_type_for_die_action | |
| `+0xFB` | u8 | external_branch_type | |
| `+0xFC` | u8 | navigation_type | |
| `+0xFD` | u8 | interaction_type | |
| `+0xFE` | u8 | exp_give_to_vehicle_type | |
| `+0xFF` | u8 | character_shape_type | |
| `+0x100` | u8 | vehicle_skill_key | |
| `+0x101` | u8 | quick_time_event_type | |
| `+0x102` | u8 | battle_aimed_action_type | |
| `+0x103` | bytes[1] | unknown_103 | |
| `+0x104` | u8 | skip_root_transition_blending | |
| `+0x105` | u8 | idle_stance_ik | |
| `+0x106` | u8 | four_leg_stance_ik | |
| `+0x107` | u8 | attach_terrain_type | |
| `+0x108` | u8 | item_access_level | |
| `+0x109` | u8 | add_dv | |
| `+0x10A` | u8 | add_pv | |
| `+0x10B` | u8 | aim_cannon | |
| `+0x10C` | bytes[4] | unknown_10c | |
| `+0x110` | u8[7] | action_flags | |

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
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[20] | unknown_9c | |
| `+0xB0` | i32 | skill_no | |
| `+0xB4` | u16 | social_action_key | |
| `+0xB6` | u16 | targeting_range | |
| `+0xB8` | u16 | mouse_mode_targeting_range | |
| `+0xBA` | bytes[2] | unknown_ba | |
| `+0xBC` | i32 | apply_sp | |
| `+0xC0` | bytes[2] | unknown_c0 | |
| `+0xC2` | u16 | attack_absorb_amount | |
| `+0xC4` | u16 | attack_absorb_second_amount | |
| `+0xC6` | u16[3] | attack_absorb_more_amounts | |
| `+0xCC` | i16 | vary_wp | |
| `+0xCE` | bytes[2] | unknown_ce | |
| `+0xD0` | i32 | need_combine_wave_point | |
| `+0xD4` | bytes[6] | unknown_d4 | |
| `+0xDA` | u8 | action_type | |
| `+0xDB` | u8 | move_direction | |
| `+0xDC` | u8 | sp_use_type | |
| `+0xDD` | u8 | camera_rotation | |
| `+0xDE` | u8[3] | reset_event_count_types | |
| `+0xE1` | u8 | guard_type | |
| `+0xE2` | u8 | apply_speed_buff_type | |
| `+0xE3` | u8 | need_buff_module | |
| `+0xE4` | u8 | blending_type | |
| `+0xE5` | u8 | look_at_type | |
| `+0xE6` | u8 | tilt_type | |
| `+0xE7` | u8 | cross_hair_type | |
| `+0xE8` | u8 | camera_reset_type | |
| `+0xE9` | u8 | action_time_bar_type | |
| `+0xEA` | u8 | weight_level | |
| `+0xEB` | u8[5] | attack_absorb_types | |
| `+0xF0` | u8[5] | attack_absorb_count_types | |
| `+0xF5` | u8 | sub_resource_type | |
| `+0xF6` | u8 | damage_type_for_die_action | |
| `+0xF7` | u8 | external_branch_type | |
| `+0xF8` | u8 | navigation_type | |
| `+0xF9` | u8 | interaction_type | |
| `+0xFA` | u8 | exp_give_to_vehicle_type | |
| `+0xFB` | u8 | character_shape_type | |
| `+0xFC` | u8 | vehicle_skill_key | |
| `+0xFD` | u8 | quick_time_event_type | |
| `+0xFE` | u8 | battle_aimed_action_type | |
| `+0xFF` | bytes[1] | unknown_ff | |
| `+0x100` | u8 | skip_root_transition_blending | |
| `+0x101` | u8 | idle_stance_ik | |
| `+0x102` | u8 | four_leg_stance_ik | |
| `+0x103` | u8 | attach_terrain_type | |
| `+0x104` | u8 | item_access_level | |
| `+0x105` | u8 | add_dv | |
| `+0x106` | u8 | add_pv | |
| `+0x107` | u8 | aim_cannon | |
| `+0x108` | bytes[4] | unknown_108 | |
| `+0x10C` | u8[7] | action_flags | |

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
| `+0x00` | u32 | target_types | |
| `+0x04` | bytes[4] | unknown_04 | |
| `+0x08` | f32 | start_frame | |
| `+0x0C` | f32 | end_frame | |
| `+0x10` | f32 | animation_speed | |
| `+0x14` | f32 | vehicle_rotation_rate | |
| `+0x18` | bytes[4] | unknown_18 | |
| `+0x1C` | f32 | rotation | |
| `+0x20` | f32 | rotation_vertical | |
| `+0x24` | f32 | rotation_speed | |
| `+0x28` | f32 | rotation_look | |
| `+0x2C` | f32[4] | attach_bone_offset | |
| `+0x3C` | f32 | terminal_speed | |
| `+0x40` | f32 | time_to_terminal_speed | |
| `+0x44` | i32 | start_avoid_time | |
| `+0x48` | i32 | end_avoid_time | |
| `+0x4C` | f32 | aim_ik | |
| `+0x50` | bytes[4] | unknown_50 | |
| `+0x54` | f32 | jump_height_scale | |
| `+0x58` | i32 | face_morph_index | |
| `+0x5C` | f32 | face_morph_weight | |
| `+0x60` | f32 | camera_reset_time | |
| `+0x64` | u32 | action_time_bar_color | |
| `+0x68` | f32 | camera_yaw_lock_limit | |
| `+0x6C` | f32 | camera_yaw_lock_offset | |
| `+0x70` | f32 | curve_force | |
| `+0x74` | u32 | remain_sound_id_bits | |
| `+0x78` | i32 | pet_attachable_level | |
| `+0x7C` | i32 | vary_srp | |
| `+0x80` | bytes[4] | unknown_80 | |
| `+0x84` | f32 | damage_rate | |
| `+0x88` | bytes[12] | unknown_88 | |
| `+0x94` | f32 | stamina_speed | |
| `+0x98` | i32 | vary_max_sp_by_vehicle | |
| `+0x9C` | bytes[20] | unknown_9c | |
| `+0xB0` | i32 | skill_no | |
| `+0xB4` | u16 | social_action_key | |
| `+0xB6` | u16 | targeting_range | |
| `+0xB8` | u16 | mouse_mode_targeting_range | |
| `+0xBA` | bytes[2] | unknown_ba | |
| `+0xBC` | i32 | apply_sp | |
| `+0xC0` | bytes[2] | unknown_c0 | |
| `+0xC2` | u16 | attack_absorb_amount | |
| `+0xC4` | u16 | attack_absorb_second_amount | |
| `+0xC6` | u16[2] | attack_absorb_more_amounts | |
| `+0xCA` | i16 | vary_wp | |
| `+0xCC` | bytes[2] | unknown_cc | |
| `+0xCE` | i32 | need_combine_wave_point | |
| `+0xD2` | bytes[6] | unknown_d2 | |
| `+0xD8` | u8 | action_type | |
| `+0xD9` | u8 | move_direction | |
| `+0xDA` | u8 | sp_use_type | |
| `+0xDB` | u8 | camera_rotation | |
| `+0xDC` | u8[3] | reset_event_count_types | |
| `+0xDF` | u8 | guard_type | |
| `+0xE0` | u8 | apply_speed_buff_type | |
| `+0xE1` | u8 | need_buff_module | |
| `+0xE2` | u8 | blending_type | |
| `+0xE3` | u8 | look_at_type | |
| `+0xE4` | u8 | tilt_type | |
| `+0xE5` | u8 | cross_hair_type | |
| `+0xE6` | u8 | camera_reset_type | |
| `+0xE7` | u8 | action_time_bar_type | |
| `+0xE8` | u8 | weight_level | |
| `+0xE9` | u8[4] | attack_absorb_types | |
| `+0xED` | u8[4] | attack_absorb_count_types | |
| `+0xF1` | u8 | sub_resource_type | |
| `+0xF2` | u8 | damage_type_for_die_action | |
| `+0xF3` | u8 | external_branch_type | |
| `+0xF4` | u8 | navigation_type | |
| `+0xF5` | u8 | interaction_type | |
| `+0xF6` | u8 | exp_give_to_vehicle_type | |
| `+0xF7` | u8 | character_shape_type | |
| `+0xF8` | u8 | vehicle_skill_key | |
| `+0xF9` | u8 | quick_time_event_type | |
| `+0xFA` | u8 | battle_aimed_action_type | |
| `+0xFB` | bytes[1] | unknown_fb | |
| `+0xFC` | u8 | skip_root_transition_blending | |
| `+0xFD` | u8 | idle_stance_ik | |
| `+0xFE` | u8 | four_leg_stance_ik | |
| `+0xFF` | u8 | attach_terrain_type | |
| `+0x100` | u8 | item_access_level | |
| `+0x101` | u8 | add_dv | |
| `+0x102` | u8 | add_pv | |
| `+0x103` | u8 | aim_cannon | |
| `+0x104` | bytes[4] | unknown_104 | |
| `+0x108` | u8[7] | action_flags | |

### Element Parameters 267 (267 bytes)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | u32 | target_types | |
| `+0x04` | f32 | start_frame | |
| `+0x08` | f32 | end_frame | |
| `+0x0C` | f32 | animation_speed | |
| `+0x10` | f32 | vehicle_rotation_rate | |
| `+0x14` | bytes[4] | unknown_14 | |
| `+0x18` | f32 | rotation | |
| `+0x1C` | f32 | rotation_vertical | |
| `+0x20` | f32 | rotation_speed | |
| `+0x24` | f32 | rotation_look | |
| `+0x28` | f32[4] | attach_bone_offset | |
| `+0x38` | f32 | terminal_speed | |
| `+0x3C` | f32 | time_to_terminal_speed | |
| `+0x40` | i32 | start_avoid_time | |
| `+0x44` | i32 | end_avoid_time | |
| `+0x48` | f32 | aim_ik | |
| `+0x4C` | bytes[4] | unknown_4c | |
| `+0x50` | f32 | jump_height_scale | |
| `+0x54` | i32 | face_morph_index | |
| `+0x58` | f32 | face_morph_weight | |
| `+0x5C` | f32 | camera_reset_time | |
| `+0x60` | u32 | action_time_bar_color | |
| `+0x64` | f32 | camera_yaw_lock_limit | |
| `+0x68` | f32 | camera_yaw_lock_offset | |
| `+0x6C` | f32 | curve_force | |
| `+0x70` | u32 | remain_sound_id_bits | |
| `+0x74` | i32 | pet_attachable_level | |
| `+0x78` | i32 | vary_srp | |
| `+0x7C` | bytes[4] | unknown_7c | |
| `+0x80` | f32 | damage_rate | |
| `+0x84` | bytes[12] | unknown_84 | |
| `+0x90` | f32 | stamina_speed | |
| `+0x94` | i32 | vary_max_sp_by_vehicle | |
| `+0x98` | bytes[20] | unknown_98 | |
| `+0xAC` | i32 | skill_no | |
| `+0xB0` | u16 | social_action_key | |
| `+0xB2` | u16 | targeting_range | |
| `+0xB4` | u16 | mouse_mode_targeting_range | |
| `+0xB6` | bytes[2] | unknown_b6 | |
| `+0xB8` | i32 | apply_sp | |
| `+0xBC` | bytes[2] | unknown_bc | |
| `+0xBE` | u16 | attack_absorb_amount | |
| `+0xC0` | u16 | attack_absorb_second_amount | |
| `+0xC2` | u16[2] | attack_absorb_more_amounts | |
| `+0xC6` | i16 | vary_wp | |
| `+0xC8` | bytes[2] | unknown_c8 | |
| `+0xCA` | i32 | need_combine_wave_point | |
| `+0xCE` | bytes[6] | unknown_ce | |
| `+0xD4` | u8 | action_type | |
| `+0xD5` | u8 | move_direction | |
| `+0xD6` | u8 | sp_use_type | |
| `+0xD7` | u8 | camera_rotation | |
| `+0xD8` | u8[3] | reset_event_count_types | |
| `+0xDB` | u8 | guard_type | |
| `+0xDC` | u8 | apply_speed_buff_type | |
| `+0xDD` | u8 | need_buff_module | |
| `+0xDE` | u8 | blending_type | |
| `+0xDF` | u8 | look_at_type | |
| `+0xE0` | u8 | tilt_type | |
| `+0xE1` | u8 | cross_hair_type | |
| `+0xE2` | u8 | camera_reset_type | |
| `+0xE3` | u8 | action_time_bar_type | |
| `+0xE4` | u8 | weight_level | |
| `+0xE5` | u8[4] | attack_absorb_types | |
| `+0xE9` | u8[4] | attack_absorb_count_types | |
| `+0xED` | bytes[1] | unknown_ed | |
| `+0xEE` | u8 | damage_type_for_die_action | |
| `+0xEF` | u8 | external_branch_type | |
| `+0xF0` | u8 | navigation_type | |
| `+0xF1` | u8 | interaction_type | |
| `+0xF2` | u8 | exp_give_to_vehicle_type | |
| `+0xF3` | u8 | character_shape_type | |
| `+0xF4` | u8 | vehicle_skill_key | |
| `+0xF5` | u8 | quick_time_event_type | |
| `+0xF6` | u8 | battle_aimed_action_type | |
| `+0xF7` | bytes[1] | unknown_f7 | |
| `+0xF8` | u8 | skip_root_transition_blending | |
| `+0xF9` | u8 | idle_stance_ik | |
| `+0xFA` | u8 | four_leg_stance_ik | |
| `+0xFB` | u8 | attach_terrain_type | |
| `+0xFC` | u8 | item_access_level | |
| `+0xFD` | u8 | add_dv | |
| `+0xFE` | u8 | add_pv | |
| `+0xFF` | u8 | aim_cannon | |
| `+0x100` | bytes[4] | unknown_100 | |
| `+0x104` | u8[7] | action_flags | |

## Layout 4

Effect and EffectGround have three u8 after the Effect Data, and the parameters
are 267 bytes.

### Effect Fields (variable: 3 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | self_player_only | `1` shows the effect only to the player it belongs to |
| `effect+0x01` | u8 | is_attach_ground | `1` moves the effect to the ground. `0` on every event read |
| `effect+0x02` | u8 | unknown_effect_02 | |

### Effect Ground Fields (variable: 11 bytes + data)

| Offset | Type | Field | Notes |
| --- | --- | --- | --- |
| `+0x00` | Effect Data | effect | |
| `effect+0x00` | u8 | self_player_only | `1` shows the effect only to the player it belongs to |
| `effect+0x01` | u8 | is_attach_ground | `1` moves the effect to the ground. `0` on every event read |
| `effect+0x02` | u8 | unknown_effect_02 | |
| `effect+0x03` | u32 | file_suffix_ref | |
| `effect+0x07` | u32 | ground_effect_column | |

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
1784. Layout 38 changed ten readers (Attack Catch, Effect, Effect Ground,
the three Order types, Sound Kill, the sound types, StartCasting, Attack
Bounds, Model Animation and Set Battle FX) and added twelve types after
`0xAB`, which have no 1784 class name. The other types with events in the
last column have the 1784 fields; a type with no events there is not checked
in Layout 38. The layouts between took the changes in steps:

| Layout | Readers changed from the next older layout |
| --- | --- |
| 39 | u32 character keys in the Order types |
| 38 | Attack Catch |
| 37 | The sound types |
| 36 | Effect, Effect Ground |
| 35 | StartCasting |
| 33 | Attack Bounds |
| 32 | Model Animation |
| 26 | Type `0xB4`, which had no fields |
| 24 | Set Battle FX |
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

In Layouts 1 to 15 the types from `0x99` on in the table below have a number three higher.

The Layout 18 fields are the 1784 loader's, and the 1784 PcRaw file and all
728 class and object charts of that client read to their last byte. The
Layout 38 fields read the client 3537 PcRaw file and 8,088 of the 8,104 charts
of that client to their last byte. The last column counts the events of those
files.

| Type | Class (1784 client) | Layout 18 fields | Layout 38 and 39 fields | Events in the 1784 PcRaw file | Events on client 3537 |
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

## Element Parameter Flags

The bits of `action_flags` in the Element Parameters. The names are those of
the 2016 client's debug symbols, whose six flag bytes hold the first 46 bits
in this order. The counts are the 103,097 elements of the client 3561 PcRaw
file.

| Byte | Bit | Name | Elements | Notes |
| --- | --- | --- | --- | --- |
| 0 | 0 | rotation_to_target | 255 | |
| 0 | 2 | is_start_frame_random | 5 | |
| 0 | 3 | is_clear_sword_trail | 88,110 | |
| 0 | 4 | is_ignore_blending | 198 | |
| 0 | 5 | is_not_be_targeted | 19,801 | |
| 0 | 6 | is_ignore_hit_reaction | 2,195 | |
| 0 | 7 | is_ignore_attackee_delay | 4,351 | |
| 1 | 0 | is_character_collision | 103,097 | |
| 1 | 1 | is_bone_volume_collision | 103,096 | |
| 1 | 2 | is_need_merge | 1,013 | |
| 1 | 3 | is_interactable | 11,678 | |
| 1 | 4 | is_keep_catching | 408 | Most are grab and catch actions |
| 1 | 5 | is_only_for_upper | 4,583 | |
| 1 | 6 | is_loop_action | 13 | |
| 1 | 7 | is_fixed_action | 18,513 | |
| 3 | 1 | is_enable_bump_reaction | 6,260 | |
| 3 | 2 | is_ignore_keep_aim | 159 | |
| 3 | 3 | is_keep_hidden | 3,385 | |
| 3 | 4 | is_cloak | 114 | Hiding actions. 84 of the 114 also have `hide_name` |
| 3 | 6 | hide_name | 1,309 | |
| 4 | 1 | ignore_action_restriction | 152 | |
| 4 | 2 | skip_branch_condition_check | 2,467 | |
| 4 | 3 | apply_material_speed_rate | 2,917 | |
| 4 | 4 | is_swimming_action | 158 | Swimming and diving actions |
| 4 | 7 | is_ignore_collision_only_other | 399 | |
| 5 | 0 | enable_physics | 103,096 | |
| 5 | 3 | is_cross_hair_for_attack | 103,017 | |
| 5 | 4 | is_evade_emergency | 85 | 83 of the 85 are `EMERGENCY` actions |
| 5 | 6 | unknown | 102,958 | Newer than 2016 |
| 5 | 7 | unknown | 1,132 | Newer than 2016. Most are `HUNKERDOWN` actions |
| 6 | 0 | unknown | 55,912 | Newer than 2016 |
| 6 | 2 | unknown | 103,097 | Newer than 2016 |
| 6 | 5 | unknown | 11,986 | Newer than 2016 |

The other names, as (byte, bit), are set on no element:
`use_move_dist_integrator` (0, 1), `is_enable_hit_part_obstacle` (2, 0),
`is_attack_able` (2, 1), `is_attack_arrow_able` (2, 2), `is_attack_skill_able`
(2, 3), `is_attack_skill_arrow_able` (2, 4), `is_parking_action` (2, 5),
`is_move_speed_change` (2, 6), `is_jump_action` (2, 7), `is_navi_move` (3, 0),
`need_combine_wave_loop` (3, 5), `is_super_skill` (3, 7), `is_merged` (4, 0),
`is_vehicle_attach_bone` (4, 5), `is_need_gravity_fall` (4, 6),
`is_ignore_attackee_lighten` (5, 1), `is_ignore_others_attack_effect` (5, 2),
`is_wheel_block` (5, 5).

## Effect Flags

`flags` of the Effect Data. Bits 0 to 10 have the names of the 2016 client's
debug symbols. The counts are the 130,667 effects of `elfaction_noweapon.paac`
and the PcRaw file on client 3561.

| Bit | Name | Effects | Notes |
| --- | --- | --- | --- |
| 0 | effect_loop | 1,433 | |
| 1 | effect_attach | 22,452 | The effect follows its bone |
| 2 | effect_tracking | 1,445 | |
| 3 | use_action_speed | 9,604 | `speed` is multiplied by the speed of the action |
| 4 | light_attach | 68 | The light follows the effect. Only on effects with a light |
| 5 | use_character_rotation | 130,595 | |
| 6 | check_delay | 1,622 | |
| 7 | is_character_part_effect | 818 | |
| 8 | random_rotation | 1 | The angle is random within `angle_random` |
| 9 | random_scale | 0 | The scale is random within `scale_random` |
| 10 | attach_vehicle | 0 | The effect sits on the mount |
| 11 | unknown | 74 | |
| 12 | unknown | 2,775 | |
| 13 | unknown | 2,433 | |
| 15 | unknown | 3 | |

## Effect Switch Types

What a switch event does with the effects it names. The values are those the
decompiled version 1784 game code handles, and the switch IDs keep the same
values on the clients from 979 to 3561. The events are those of the PcRaw file
on client 3561.

| Value | Name | Events | Notes |
| --- | --- | --- | --- |
| 0 | On | 1,491 | Starts the effect when it is not running |
| 1 | Off | 1,091 | |
| 2 | Off now | 832 | Off, with the `bImmidiateDelete` option of the 2016 client's delete command |
| 3 | Turn | 1 | On when the effect is off, off when it is on |
| 4 | Play | 0 | |
| 5 | Freeze | 0 | |
| 6 | Hide | 172 | |
| 7 | Visible | 0 | |

## Effect File Names

`effect_file_ref` names effect files without folder or extension, several of
them separated by a comma or a space. Values in brackets can follow each
name:
`P_PCM_RisingDragon_WindHelix_01D(R-30~-30~0)(r30~30~360)(S0.4~3~0.4)(s0.6~4~0.6)`.
`T` is the translation, `S` the scale and `R` the rotation as x, y and z. An
upper case letter holds the lowest values of a random range and the lower case
letter the highest. On client 3561, 102,216 of the 147,293 names of those
effects are the name of a `.pae`, `.pah` or `.paem` file. The others match no
file name.

## Notes

- On client 3561, 8,159 of the 8,175 charts (`pc_actionchartpackagepcraw.paac`
  aside) read with Layout 39 and the other 16 with the layout of an older
  client, all to their last byte. No version field tells the layouts apart.

  | Layout | Charts |
  | --- | --- |
  | 36 | `cash/c0040_customizing_ceiling_crio_3_active`, `npc/npc_atoraxionknowledge_normal` |
  | 35 | `summon/war_monster/m0002_ogre_war`, `summon/war_monster/m0119_cyclops_war`, `npc/terrmian_treasure_event` |
  | 33 | `npc/npc_social_pedu_moving`, `_stand1`, `_stand2`, `riding/monster/ridingmonster_desertogre_thorn_common` |
  | 32 | `riding/monster/ridingmonster_ancientbird_f_thorn_common` |
  | 30 | `pc_summon/m0075_shaitreedummer_f_normal` |
  | 29 | `summon/summon_generalwardoor`, `summon/summon_woodenfencefight` |
  | 26 | `object/t0050_characterselect_pnym_normal`, `npc/npc_abyssone_interaction` |
  | 24 | `pc_summon/wblanket_normal` |

- A chart with few frame events fits the layouts next to its own as well, and
  reads with the newest of them. `t0050_characterselect_psm_normal.paac` reads
  with Layout 39 and has 246-byte Element Parameters.
- On clients 1991 to 3458, every chart in the archives of the test clients and
  the PcRaw file read to their last byte.
- The bounds of the Frame Items, Camera Rotation Items and Guard Items count clip frames in every
  layout that has them.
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

### What the Frame Items Set

An Element's third item list gives a value to a range of clip frames, as the
Guard Items do for the guard type. The value is `1` for the whole action on
most elements, and has no byte in the older layouts.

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

### Effect Flag Bits 11 to 15

Bits 11, 12, 13 and 15 of the Effect Flags came after 2016 and have no name.
With bit 12 the game keeps the number of the running effect in a list on the
character. The third u8 of the Effect Fields (Layouts 1 to 4 and from 36 on)
is not known either.

### Other Condition Kinds

Kinds other than `0x61` and `0x62` are not named. On client 3537 the `npc/`
charts also use kinds `0x01`, `0x25`, `0x26`, `0x79` and `0xB0`, among
others. How the Condition Sets of a record with two or three sets combine,
and what the U16 List `condition_list` holds (`1` on every non-empty list
of `npc/quest/renewal/npc_main_quest.paac`, clients 1784 and 3537), is not
known either.
