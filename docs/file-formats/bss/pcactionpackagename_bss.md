# `pcactionpackagename.bss` Format

## Purpose

The action chart package each player class loads for a held weapon, a
vehicle, a vehicle with a weapon and cutscenes. A package is a lower-case
path without extension, such as `pc/1_phm/fighteraction_onehandsword`
(Warrior, Longsword) or
`pc/vehicle/riding_ground/horse/fighteraction_ridinghorse` (Warrior on a
horse). On client 3483 the no-weapon packages of 33 classes are files
`character/binaryactionchart/<package>.paac`, such as
`character/binaryactionchart/pc/1_phm/fighteraction_noweapon.paac`; the
other packages have no file of their own. From client 1109 the file is a
plain PABR table with no row count: one block per class type, in class type
order, then (from client 2107) a short list keyed by class type, then the
PABR string table that holds every path and vehicle type name. Clients 435
to 829 store one array per section instead, then the same arrays of hashes;
see [Block Counts](#block-counts).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes   | Records                                                                                                | Row bytes              |
| ------ | -------------- | ------------------------- | ------- | ------------------------------------------------------------------------------------------------------ | ---------------------- |
| 40     | 3561 and later | `pcactionpackagename.bss` | 553,681 | 97 Class Block, 3 Class Package Row, 11,737 Package Cell, 5,489 Vehicle Row, 11,640 Equip Vehicle List | 8                      |
| 39     | 3381 to 3537   | `pcactionpackagename.bss` | 552,517 | 11,640 Package Cell, 5,489 Vehicle Row, 11,543 Equip Vehicle List, 97 Class Block, 3 Class Package Row | 8                      |
| 38     | 3177 to 3373   | `pcactionpackagename.bss` | 510,912 | 10,440 Package Cell, 4,579 Vehicle Row, 10,353 Equip Vehicle List, 87 Class Block, 3 Class Package Row | 8                      |
| 37     | 3012 to 3169   | `pcactionpackagename.bss` | 509,578 | 10,353 Package Cell, 4,645 Vehicle Row, 10,266 Equip Vehicle List, 87 Class Block, 3 Class Package Row | 8                      |
| 36     | 2825 to 3002   | `pcactionpackagename.bss` | 507,443 | 10,179 Package Cell, 4,645 Vehicle Row, 10,092 Equip Vehicle List, 87 Class Block, 2 Class Package Row | 8                      |
| 35     | 2794 to 2819   | `pcactionpackagename.bss` | 554,293 | 10,092 Package Cell, 5,474 Vehicle Row, 10,005 Equip Vehicle List, 87 Class Block, 2 Class Package Row | 8                      |
| 34     | 2644 to 2783   | `pcactionpackagename.bss` | 542,694 | 10,005 Package Cell, 5,474 Vehicle Row, 9,918 Equip Vehicle List, 87 Class Block, 2 Class Package Row  | 8                      |
| 33     | 2601 to 2637   | `pcactionpackagename.bss` | 522,022 | 9,831 Package Cell, 5,297 Vehicle Row, 9,744 Equip Vehicle List, 87 Class Block, 2 Class Package Row   | 8                      |
| 32     | 2429 to 2592   | `pcactionpackagename.bss` | 520,978 | 9,744 Package Cell, 5,297 Vehicle Row, 9,657 Equip Vehicle List, 87 Class Block, 2 Class Package Row   | 8                      |
| 31     | 2393 to 2421   | `pcactionpackagename.bss` | 507,606 | 9,570 Package Cell, 5,225 Vehicle Row, 9,483 Equip Vehicle List, 87 Class Block, 2 Class Package Row   | 8                      |
| 30     | 2302 to 2384   | `pcactionpackagename.bss` | 506,562 | 9,483 Package Cell, 5,225 Vehicle Row, 9,396 Equip Vehicle List, 87 Class Block, 2 Class Package Row   | 8                      |
| 29     | 2250 to 2295   | `pcactionpackagename.bss` | 497,777 | 8,961 Package Cell, 5,190 Vehicle Row, 8,874 Equip Vehicle List, 87 Class Block                        | 8                      |
| 28     | 2207 to 2243   | `pcactionpackagename.bss` | 506,186 | 8,364 Package Cell, 7,932 Vehicle Row, 8,282 Equip Vehicle List, 82 Class Block                        | 8                      |
| 27     | 2107 to 2203   | `pcactionpackagename.bss` | 502,161 | 8,282 Package Cell, 7,828 Vehicle Row, 8,200 Equip Vehicle List, 82 Class Block                        | 8                      |
| 26     | 2059 to 2098   | `pcactionpackagename.bss` | 492,651 | 8,282 Package Cell, 7,827 Vehicle Row, 8,200 Equip Vehicle List, 82 Class Block                        | 8                      |
| 25     | 1991 to 2052   | `pcactionpackagename.bss` | 490,625 | 8,118 Package Cell, 7,827 Vehicle Row, 8,036 Equip Vehicle List, 82 Class Block                        | 8                      |
| 24     | 1794 to 1985   | `pcactionpackagename.bss` | 450,061 | 7,872 Package Cell, 7,335 Vehicle Row, 7,790 Equip Vehicle List, 82 Class Block                        | 8                      |
| 23     | 1790           | `pcactionpackagename.bss` | 366,086 | 7,708 Package Cell, 5,887 Vehicle Row, 7,626 Equip Vehicle List, 82 Class Block                        | 8                      |
| 22     | 1774 to 1784   | `pcactionpackagename.bss` | 362,622 | 7,626 Package Cell, 5,839 Vehicle Row, 7,544 Equip Vehicle List, 82 Class Block                        | 8                      |
| 21     | 1743 to 1771   | `pcactionpackagename.bss` | 362,128 | 7,544 Package Cell, 5,884 Vehicle Row, 7,462 Equip Vehicle List, 82 Class Block                        | 8                      |
| 20     | 1608 to 1737   | `pcactionpackagename.bss` | 360,465 | 7,462 Package Cell, 5,884 Vehicle Row, 7,462 Equip Vehicle List, 82 Class Block                        | 8                      |
| 19     | 1565 to 1602   | `pcactionpackagename.bss` | 320,158 | 7,380 Package Cell, 5,143 Vehicle Row, 7,380 Equip Vehicle List, 82 Class Block                        | 8                      |
| 18     | 1500 to 1559   | `pcactionpackagename.bss` | 312,615 | 7,298 Package Cell, 5,042 Vehicle Row, 7,298 Equip Vehicle List, 82 Class Block                        | 8                      |
| 17     | 1358 to 1493   | `pcactionpackagename.bss` | 303,461 | 7,216 Package Cell, 4,931 Vehicle Row, 7,216 Equip Vehicle List, 82 Class Block                        | 8                      |
| 16     | 1167 to 1355   | `pcactionpackagename.bss` | 256,508 | 6,888 Package Cell, 4,152 Vehicle Row, 6,888 Equip Vehicle List, 82 Class Block                        | 8                      |
| 15     | 1064 to 1164   | `pcactionpackagename.bss` | 145,223 | 2,688 Package Cell, 2,201 Vehicle Row, 2,688 Equip Vehicle List, 32 Class Block                        | 8                      |
| 14     | 822 to 829     | `pcactionpackagename.bss` | 88,551  | 28 Vehicle Weapon Row, 32 Vehicle Weapon Map, 28 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 10, 9 on average  |
| 13     | 814            | `pcactionpackagename.bss` | 87,335  | 28 Vehicle Weapon Row, 32 Vehicle Weapon Map, 28 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 10, 9 on average  |
| 12     | 805            | `pcactionpackagename.bss` | 87,079  | 28 Vehicle Weapon Row, 32 Vehicle Weapon Map, 28 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 10, 9 on average  |
| 11     | 771 to 794     | `pcactionpackagename.bss` | 140,683 | 28 Vehicle Weapon Row, 32 Vehicle Weapon Map, 28 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 62 on average |
| 10     | 707 to 760     | `pcactionpackagename.bss` | 137,785 | 28 Vehicle Weapon Row, 32 Vehicle Weapon Map, 28 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 62 on average |
| 9      | 643 to 697     | `pcactionpackagename.bss` | 135,939 | 28 Vehicle Weapon Row, 32 Vehicle Weapon Map, 28 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 62 on average |
| 8      | 637            | `pcactionpackagename.bss` | 133,930 | 28 Vehicle Weapon Row, 32 Vehicle Weapon Map, 28 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 62 on average |
| 7      | 592 to 630     | `pcactionpackagename.bss` | 130,265 | 27 Vehicle Weapon Row, 32 Vehicle Weapon Map, 27 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 60 on average |
| 6      | 531 to 586     | `pcactionpackagename.bss` | 129,881 | 27 Vehicle Weapon Row, 32 Vehicle Weapon Map, 27 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 60 on average |
| 5      | 508 to 526     | `pcactionpackagename.bss` | 128,089 | 27 Vehicle Weapon Row, 32 Vehicle Weapon Map, 27 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 60 on average |
| 4      | 504            | `pcactionpackagename.bss` | 126,505 | 27 Vehicle Weapon Row, 32 Vehicle Weapon Map, 27 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 60 on average |
| 3      | 485 to 497     | `pcactionpackagename.bss` | 123,343 | 27 Vehicle Weapon Row, 32 Vehicle Weapon Map, 27 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 60 on average |
| 2      | 472 to 478     | `pcactionpackagename.bss` | 121,574 | 27 Vehicle Weapon Row, 32 Vehicle Weapon Map, 27 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 60 on average |
| 1      | 435 to 466     | `pcactionpackagename.bss` | 116,021 | 27 Vehicle Weapon Row, 32 Vehicle Weapon Map, 27 Vehicle Weapon Hash Row, 32 Vehicle Weapon Hash Map   | 4 to 78, 60 on average |

| Layout | File                      | Known              | Unknown    |
| ------ | ------------------------- | ------------------ | ---------- |
| 40     | `pcactionpackagename.bss` | 553,677 B (100.0%) | 4 B (0.0%) |
| 39     | `pcactionpackagename.bss` | 552,513 B (100.0%) | 4 B (0.0%) |
| 38     | `pcactionpackagename.bss` | 510,908 B (100.0%) | 4 B (0.0%) |
| 37     | `pcactionpackagename.bss` | 509,574 B (100.0%) | 4 B (0.0%) |
| 36     | `pcactionpackagename.bss` | 507,439 B (100.0%) | 4 B (0.0%) |
| 35     | `pcactionpackagename.bss` | 554,289 B (100.0%) | 4 B (0.0%) |
| 34     | `pcactionpackagename.bss` | 542,690 B (100.0%) | 4 B (0.0%) |
| 33     | `pcactionpackagename.bss` | 522,018 B (100.0%) | 4 B (0.0%) |
| 32     | `pcactionpackagename.bss` | 520,974 B (100.0%) | 4 B (0.0%) |
| 31     | `pcactionpackagename.bss` | 507,602 B (100.0%) | 4 B (0.0%) |
| 30     | `pcactionpackagename.bss` | 506,558 B (100.0%) | 4 B (0.0%) |
| 29     | `pcactionpackagename.bss` | 497,773 B (100.0%) | 4 B (0.0%) |
| 28     | `pcactionpackagename.bss` | 506,182 B (100.0%) | 4 B (0.0%) |
| 27     | `pcactionpackagename.bss` | 502,157 B (100.0%) | 4 B (0.0%) |
| 26     | `pcactionpackagename.bss` | 492,651 B (100.0%) | 0 B (0.0%) |
| 25     | `pcactionpackagename.bss` | 490,625 B (100.0%) | 0 B (0.0%) |
| 24     | `pcactionpackagename.bss` | 450,061 B (100.0%) | 0 B (0.0%) |
| 23     | `pcactionpackagename.bss` | 366,086 B (100.0%) | 0 B (0.0%) |
| 22     | `pcactionpackagename.bss` | 362,622 B (100.0%) | 0 B (0.0%) |
| 21     | `pcactionpackagename.bss` | 362,128 B (100.0%) | 0 B (0.0%) |
| 20     | `pcactionpackagename.bss` | 360,465 B (100.0%) | 0 B (0.0%) |
| 19     | `pcactionpackagename.bss` | 320,158 B (100.0%) | 0 B (0.0%) |
| 18     | `pcactionpackagename.bss` | 312,615 B (100.0%) | 0 B (0.0%) |
| 17     | `pcactionpackagename.bss` | 303,461 B (100.0%) | 0 B (0.0%) |
| 16     | `pcactionpackagename.bss` | 256,508 B (100.0%) | 0 B (0.0%) |
| 15     | `pcactionpackagename.bss` | 145,223 B (100.0%) | 0 B (0.0%) |
| 14     | `pcactionpackagename.bss` | 88,551 B (100.0%)  | 0 B (0.0%) |
| 13     | `pcactionpackagename.bss` | 87,335 B (100.0%)  | 0 B (0.0%) |
| 12     | `pcactionpackagename.bss` | 87,079 B (100.0%)  | 0 B (0.0%) |
| 11     | `pcactionpackagename.bss` | 140,683 B (100.0%) | 0 B (0.0%) |
| 10     | `pcactionpackagename.bss` | 137,785 B (100.0%) | 0 B (0.0%) |
| 9      | `pcactionpackagename.bss` | 135,939 B (100.0%) | 0 B (0.0%) |
| 8      | `pcactionpackagename.bss` | 133,930 B (100.0%) | 0 B (0.0%) |
| 7      | `pcactionpackagename.bss` | 130,265 B (100.0%) | 0 B (0.0%) |
| 6      | `pcactionpackagename.bss` | 129,881 B (100.0%) | 0 B (0.0%) |
| 5      | `pcactionpackagename.bss` | 128,089 B (100.0%) | 0 B (0.0%) |
| 4      | `pcactionpackagename.bss` | 126,505 B (100.0%) | 0 B (0.0%) |
| 3      | `pcactionpackagename.bss` | 123,343 B (100.0%) | 0 B (0.0%) |
| 2      | `pcactionpackagename.bss` | 121,574 B (100.0%) | 0 B (0.0%) |
| 1      | `pcactionpackagename.bss` | 116,021 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 40            | `c7c8b8490452`  |
| 3561   | Layout 40            | `c7c8b8490452`  |
| 3537   | Layout 39            | `c7c8b8490452`  |
| 3483   | Layout 39            | `c7c8b8490452`  |
| 3482   | Layout 39            | `c7c8b8490452`  |
| 3474   | Layout 39            | `c7c8b8490452`  |
| 3473   | Layout 39            | `c7c8b8490452`  |
| 3464   | Layout 39            | `c7c8b8490452`  |
| 3458   | Layout 39            | `c7c8b8490452`  |
| 3454   | Layout 39            | `c7c8b8490452`  |
| 3444   | Layout 39            | `c7c8b8490452`  |
| 3435   | Layout 39            | `c7c8b8490452`  |
| 3426   | Layout 39            | `c7c8b8490452`  |
| 3418   | Layout 39            | `c7c8b8490452`  |
| 3412   | Layout 39            | `c7c8b8490452`  |
| 3402   | Layout 39            | `c7c8b8490452`  |
| 3396   | Layout 39            | `c7c8b8490452`  |
| 3387   | Layout 39            | `c7c8b8490452`  |
| 3381   | Layout 39            | `c7c8b8490452`  |
| 3373   | Layout 38            | `c7c8b8490452`  |
| 3364   | Layout 38            | `c7c8b8490452`  |
| 3356   | Layout 38            | `c7c8b8490452`  |
| 3349   | Layout 38            | `c7c8b8490452`  |
| 3342   | Layout 38            | `c7c8b8490452`  |
| 3335   | Layout 38            | `c7c8b8490452`  |
| 3326   | Layout 38            | `c7c8b8490452`  |
| 3321   | Layout 38            | `c7c8b8490452`  |
| 3314   | Layout 38            | `c7c8b8490452`  |
| 3303   | Layout 38            | `c7c8b8490452`  |
| 3302   | Layout 38            | `c7c8b8490452`  |
| 3293   | Layout 38            | `c7c8b8490452`  |
| 3283   | Layout 38            | `c7c8b8490452`  |
| 3275   | Layout 38            | `c7c8b8490452`  |
| 3267   | Layout 38            | `c7c8b8490452`  |
| 3258   | Layout 38            | `c7c8b8490452`  |
| 3251   | Layout 38            | `c7c8b8490452`  |
| 3242   | Layout 38            | `c7c8b8490452`  |
| 3235   | Layout 38            | `c7c8b8490452`  |
| 3229   | Layout 38            | `c7c8b8490452`  |
| 3212   | Layout 38            | `c7c8b8490452`  |
| 3203   | Layout 38            | `c7c8b8490452`  |
| 3193   | Layout 38            | `c7c8b8490452`  |
| 3186   | Layout 38            | `c7c8b8490452`  |
| 3177   | Layout 38            | `c7c8b8490452`  |
| 3169   | Layout 37            | `c7c8b8490452`  |
| 3158   | Layout 37            | `c7c8b8490452`  |
| 3151   | Layout 37            | `c7c8b8490452`  |
| 3144   | Layout 37            | `c7c8b8490452`  |
| 3133   | Layout 37            | `c7c8b8490452`  |
| 3125   | Layout 37            | `c7c8b8490452`  |
| 3118   | Layout 37            | `c7c8b8490452`  |
| 3111   | Layout 37            | `c7c8b8490452`  |
| 3103   | Layout 37            | `c7c8b8490452`  |
| 3095   | Layout 37            | `c7c8b8490452`  |
| 3086   | Layout 37            | `c7c8b8490452`  |
| 3072   | Layout 37            | `c7c8b8490452`  |
| 3062   | Layout 37            | `c7c8b8490452`  |
| 3052   | Layout 37            | `c7c8b8490452`  |
| 3045   | Layout 37            | `c7c8b8490452`  |
| 3037   | Layout 37            | `c7c8b8490452`  |
| 3030   | Layout 37            | `c7c8b8490452`  |
| 3021   | Layout 37            | `c7c8b8490452`  |
| 3012   | Layout 37            | `c7c8b8490452`  |
| 3002   | Layout 36            | `c7c8b8490452`  |
| 2995   | Layout 36            | `c7c8b8490452`  |
| 2987   | Layout 36            | `c7c8b8490452`  |
| 2978   | Layout 36            | `c7c8b8490452`  |
| 2970   | Layout 36            | `c7c8b8490452`  |
| 2959   | Layout 36            | `c7c8b8490452`  |
| 2951   | Layout 36            | `c7c8b8490452`  |
| 2942   | Layout 36            | `c7c8b8490452`  |
| 2935   | Layout 36            | `c7c8b8490452`  |
| 2932   | Layout 36            | `c7c8b8490452`  |
| 2923   | Layout 36            | `c7c8b8490452`  |
| 2919   | Layout 36            | `c7c8b8490452`  |
| 2907   | Layout 36            | `c7c8b8490452`  |
| 2900   | Layout 36            | `c7c8b8490452`  |
| 2891   | Layout 36            | `c7c8b8490452`  |
| 2882   | Layout 36            | `c7c8b8490452`  |
| 2872   | Layout 36            | `c7c8b8490452`  |
| 2863   | Layout 36            | `c7c8b8490452`  |
| 2855   | Layout 36            | `c7c8b8490452`  |
| 2849   | Layout 36            | `c7c8b8490452`  |
| 2844   | Layout 36            | `c7c8b8490452`  |
| 2834   | Layout 36            | `c7c8b8490452`  |
| 2825   | Layout 36            | `c7c8b8490452`  |
| 2819   | Layout 35            | `c7c8b8490452`  |
| 2811   | Layout 35            | `c7c8b8490452`  |
| 2803   | Layout 35            | `c7c8b8490452`  |
| 2794   | Layout 35            | `c7c8b8490452`  |
| 2783   | Layout 34            | `c7c8b8490452`  |
| 2774   | Layout 34            | `c7c8b8490452`  |
| 2765   | Layout 34            | `c7c8b8490452`  |
| 2756   | Layout 34            | `c7c8b8490452`  |
| 2750   | Layout 34            | `c7c8b8490452`  |
| 2743   | Layout 34            | `c7c8b8490452`  |
| 2736   | Layout 34            | `c7c8b8490452`  |
| 2726   | Layout 34            | `c7c8b8490452`  |
| 2717   | Layout 34            | `c7c8b8490452`  |
| 2709   | Layout 34            | `c7c8b8490452`  |
| 2703   | Layout 34            | `c7c8b8490452`  |
| 2695   | Layout 34            | `c7c8b8490452`  |
| 2684   | Layout 34            | `c7c8b8490452`  |
| 2672   | Layout 34            | `c7c8b8490452`  |
| 2665   | Layout 34            | `c7c8b8490452`  |
| 2657   | Layout 34            | `c7c8b8490452`  |
| 2649   | Layout 34            | `c7c8b8490452`  |
| 2644   | Layout 34            | `c7c8b8490452`  |
| 2637   | Layout 33            | `c7c8b8490452`  |
| 2629   | Layout 33            | `c7c8b8490452`  |
| 2619   | Layout 33            | `c7c8b8490452`  |
| 2612   | Layout 33            | `c7c8b8490452`  |
| 2606   | Layout 33            | `c7c8b8490452`  |
| 2602   | Layout 33            | `c7c8b8490452`  |
| 2601   | Layout 33            | `c7c8b8490452`  |
| 2592   | Layout 32            | `c7c8b8490452`  |
| 2583   | Layout 32            | `c7c8b8490452`  |
| 2575   | Layout 32            | `c7c8b8490452`  |
| 2567   | Layout 32            | `c7c8b8490452`  |
| 2560   | Layout 32            | `c7c8b8490452`  |
| 2553   | Layout 32            | `c7c8b8490452`  |
| 2545   | Layout 32            | `c7c8b8490452`  |
| 2538   | Layout 32            | `c7c8b8490452`  |
| 2529   | Layout 32            | `c7c8b8490452`  |
| 2519   | Layout 32            | `c7c8b8490452`  |
| 2513   | Layout 32            | `c7c8b8490452`  |
| 2510   | Layout 32            | `c7c8b8490452`  |
| 2507   | Layout 32            | `c7c8b8490452`  |
| 2503   | Layout 32            | `c7c8b8490452`  |
| 2498   | Layout 32            | `c7c8b8490452`  |
| 2492   | Layout 32            | `c7c8b8490452`  |
| 2487   | Layout 32            | `c7c8b8490452`  |
| 2480   | Layout 32            | `c7c8b8490452`  |
| 2474   | Layout 32            | `c7c8b8490452`  |
| 2468   | Layout 32            | `c7c8b8490452`  |
| 2460   | Layout 32            | `c7c8b8490452`  |
| 2453   | Layout 32            | `c7c8b8490452`  |
| 2444   | Layout 32            | `c7c8b8490452`  |
| 2438   | Layout 32            | `c7c8b8490452`  |
| 2434   | Layout 32            | `c7c8b8490452`  |
| 2429   | Layout 32            | `c7c8b8490452`  |
| 2421   | Layout 31            | `c7c8b8490452`  |
| 2414   | Layout 31            | `c7c8b8490452`  |
| 2407   | Layout 31            | `c7c8b8490452`  |
| 2401   | Layout 31            | `c7c8b8490452`  |
| 2397   | Layout 31            | `c7c8b8490452`  |
| 2393   | Layout 31            | `c7c8b8490452`  |
| 2384   | Layout 30            | `c7c8b8490452`  |
| 2378   | Layout 30            | `c7c8b8490452`  |
| 2372   | Layout 30            | `c7c8b8490452`  |
| 2358   | Layout 30            | `c7c8b8490452`  |
| 2352   | Layout 30            | `c7c8b8490452`  |
| 2347   | Layout 30            | `c7c8b8490452`  |
| 2343   | Layout 30            | `c7c8b8490452`  |
| 2335   | Layout 30            | `c7c8b8490452`  |
| 2327   | Layout 30            | `c7c8b8490452`  |
| 2324   | Layout 30            | `c7c8b8490452`  |
| 2319   | Layout 30            | `c7c8b8490452`  |
| 2313   | Layout 30            | `c7c8b8490452`  |
| 2308   | Layout 30            | `c7c8b8490452`  |
| 2302   | Layout 30            | `c7c8b8490452`  |
| 2295   | Layout 29            | `c7c8b8490452`  |
| 2290   | Layout 29            | `c7c8b8490452`  |
| 2284   | Layout 29            | `c7c8b8490452`  |
| 2276   | Layout 29            | `c7c8b8490452`  |
| 2269   | Layout 29            | `c7c8b8490452`  |
| 2259   | Layout 29            | `c7c8b8490452`  |
| 2250   | Layout 29            | `c7c8b8490452`  |
| 2243   | Layout 28            | `c7c8b8490452`  |
| 2235   | Layout 28            | `c7c8b8490452`  |
| 2229   | Layout 28            | `c7c8b8490452`  |
| 2224   | Layout 28            | `c7c8b8490452`  |
| 2218   | Layout 28            | `c7c8b8490452`  |
| 2215   | Layout 28            | `c7c8b8490452`  |
| 2207   | Layout 28            | `c7c8b8490452`  |
| 2203   | Layout 27            | `c7c8b8490452`  |
| 2196   | Layout 27            | `c7c8b8490452`  |
| 2192   | Layout 27            | `c7c8b8490452`  |
| 2189   | Layout 27            | `c7c8b8490452`  |
| 2183   | Layout 27            | `c7c8b8490452`  |
| 2179   | Layout 27            | `c7c8b8490452`  |
| 2171   | Layout 27            | `c7c8b8490452`  |
| 2163   | Layout 27            | `c7c8b8490452`  |
| 2156   | Layout 27            | `c7c8b8490452`  |
| 2151   | Layout 27            | `c7c8b8490452`  |
| 2147   | Layout 27            | `c7c8b8490452`  |
| 2142   | Layout 27            | `c7c8b8490452`  |
| 2138   | Layout 27            | `c7c8b8490452`  |
| 2134   | Layout 27            | `c7c8b8490452`  |
| 2130   | Layout 27            | `c7c8b8490452`  |
| 2122   | Layout 27            | `c7c8b8490452`  |
| 2107   | Layout 27            | `c7c8b8490452`  |
| 2098   | Layout 26            | `c7c8b8490452`  |
| 2089   | Layout 26            | `c7c8b8490452`  |
| 2081   | Layout 26            | `c7c8b8490452`  |
| 2073   | Layout 26            | `c7c8b8490452`  |
| 2067   | Layout 26            | `c7c8b8490452`  |
| 2063   | Layout 26            | `c7c8b8490452`  |
| 2059   | Layout 26            | `c7c8b8490452`  |
| 2052   | Layout 25            | `c7c8b8490452`  |
| 2044   | Layout 25            | `c7c8b8490452`  |
| 2039   | Layout 25            | `c7c8b8490452`  |
| 2032   | Layout 25            | `c7c8b8490452`  |
| 2025   | Layout 25            | `c7c8b8490452`  |
| 2011   | Layout 25            | `c7c8b8490452`  |
| 2005   | Layout 25            | `c7c8b8490452`  |
| 2000   | Layout 25            | `c7c8b8490452`  |
| 1996   | Layout 25            | `c7c8b8490452`  |
| 1991   | Layout 25            | `c7c8b8490452`  |
| 1985   | Layout 24            | `c7c8b8490452`  |
| 1980   | Layout 24            | `c7c8b8490452`  |
| 1969   | Layout 24            | `c7c8b8490452`  |
| 1964   | Layout 24            | `c7c8b8490452`  |
| 1958   | Layout 24            | `c7c8b8490452`  |
| 1950   | Layout 24            | `c7c8b8490452`  |
| 1945   | Layout 24            | `c7c8b8490452`  |
| 1937   | Layout 24            | `c7c8b8490452`  |
| 1933   | Layout 24            | `c7c8b8490452`  |
| 1927   | Layout 24            | `c7c8b8490452`  |
| 1921   | Layout 24            | `c7c8b8490452`  |
| 1914   | Layout 24            | `c7c8b8490452`  |
| 1908   | Layout 24            | `c7c8b8490452`  |
| 1897   | Layout 24            | `c7c8b8490452`  |
| 1892   | Layout 24            | `c7c8b8490452`  |
| 1886   | Layout 24            | `c7c8b8490452`  |
| 1881   | Layout 24            | `c7c8b8490452`  |
| 1871   | Layout 24            | `c7c8b8490452`  |
| 1866   | Layout 24            | `c7c8b8490452`  |
| 1862   | Layout 24            | `c7c8b8490452`  |
| 1854   | Layout 24            | `c7c8b8490452`  |
| 1846   | Layout 24            | `c7c8b8490452`  |
| 1838   | Layout 24            | `c7c8b8490452`  |
| 1832   | Layout 24            | `c7c8b8490452`  |
| 1826   | Layout 24            | `c7c8b8490452`  |
| 1822   | Layout 24            | `c7c8b8490452`  |
| 1818   | Layout 24            | `c7c8b8490452`  |
| 1804   | Layout 24            | `c7c8b8490452`  |
| 1794   | Layout 24            | `c7c8b8490452`  |
| 1790   | Layout 23            | `c7c8b8490452`  |
| 1784   | Layout 22            | `c7c8b8490452`  |
| 1774   | Layout 22            | `c7c8b8490452`  |
| 1771   | Layout 21            | `c7c8b8490452`  |
| 1762   | Layout 21            | `c7c8b8490452`  |
| 1759   | Layout 21            | `c7c8b8490452`  |
| 1754   | Layout 21            | `c7c8b8490452`  |
| 1749   | Layout 21            | `c7c8b8490452`  |
| 1743   | Layout 21            | `c7c8b8490452`  |
| 1737   | Layout 20            | `c7c8b8490452`  |
| 1731   | Layout 20            | `c7c8b8490452`  |
| 1725   | Layout 20            | `c7c8b8490452`  |
| 1717   | Layout 20            | `c7c8b8490452`  |
| 1710   | Layout 20            | `c7c8b8490452`  |
| 1704   | Layout 20            | `c7c8b8490452`  |
| 1698   | Layout 20            | `c7c8b8490452`  |
| 1690   | Layout 20            | `c7c8b8490452`  |
| 1685   | Layout 20            | `c7c8b8490452`  |
| 1680   | Layout 20            | `c7c8b8490452`  |
| 1674   | Layout 20            | `c7c8b8490452`  |
| 1668   | Layout 20            | `c7c8b8490452`  |
| 1659   | Layout 20            | `c7c8b8490452`  |
| 1649   | Layout 20            | `c7c8b8490452`  |
| 1642   | Layout 20            | `c7c8b8490452`  |
| 1636   | Layout 20            | `c7c8b8490452`  |
| 1628   | Layout 20            | `c7c8b8490452`  |
| 1622   | Layout 20            | `c7c8b8490452`  |
| 1614   | Layout 20            | `c7c8b8490452`  |
| 1608   | Layout 20            | `c7c8b8490452`  |
| 1602   | Layout 19            | `c7c8b8490452`  |
| 1598   | Layout 19            | `c7c8b8490452`  |
| 1594   | Layout 19            | `c7c8b8490452`  |
| 1590   | Layout 19            | `c7c8b8490452`  |
| 1587   | Layout 19            | `c7c8b8490452`  |
| 1584   | Layout 19            | `c7c8b8490452`  |
| 1579   | Layout 19            | `c7c8b8490452`  |
| 1572   | Layout 19            | `c7c8b8490452`  |
| 1565   | Layout 19            | `c7c8b8490452`  |
| 1559   | Layout 18            | `c7c8b8490452`  |
| 1554   | Layout 18            | `c7c8b8490452`  |
| 1547   | Layout 18            | `c7c8b8490452`  |
| 1537   | Layout 18            | `c7c8b8490452`  |
| 1529   | Layout 18            | `c7c8b8490452`  |
| 1524   | Layout 18            | `c7c8b8490452`  |
| 1519   | Layout 18            | `c7c8b8490452`  |
| 1509   | Layout 18            | `c7c8b8490452`  |
| 1506   | Layout 18            | `c7c8b8490452`  |
| 1504   | Layout 18            | `c7c8b8490452`  |
| 1500   | Layout 18            | `c7c8b8490452`  |
| 1493   | Layout 17            | `c7c8b8490452`  |
| 1489   | Layout 17            | `c7c8b8490452`  |
| 1485   | Layout 17            | `c7c8b8490452`  |
| 1481   | Layout 17            | `c7c8b8490452`  |
| 1474   | Layout 17            | `c7c8b8490452`  |
| 1466   | Layout 17            | `c7c8b8490452`  |
| 1462   | Layout 17            | `c7c8b8490452`  |
| 1459   | Layout 17            | `c7c8b8490452`  |
| 1453   | Layout 17            | `c7c8b8490452`  |
| 1450   | Layout 17            | `c7c8b8490452`  |
| 1445   | Layout 17            | `c7c8b8490452`  |
| 1439   | Layout 17            | `c7c8b8490452`  |
| 1433   | Layout 17            | `c7c8b8490452`  |
| 1430   | Layout 17            | `c7c8b8490452`  |
| 1426   | Layout 17            | `c7c8b8490452`  |
| 1421   | Layout 17            | `c7c8b8490452`  |
| 1417   | Layout 17            | `c7c8b8490452`  |
| 1416   | Layout 17            | `c7c8b8490452`  |
| 1409   | Layout 17            | `c7c8b8490452`  |
| 1405   | Layout 17            | `c7c8b8490452`  |
| 1401   | Layout 17            | `c7c8b8490452`  |
| 1396   | Layout 17            | `c7c8b8490452`  |
| 1391   | Layout 17            | `c7c8b8490452`  |
| 1390   | Layout 17            | `c7c8b8490452`  |
| 1386   | Layout 17            | `c7c8b8490452`  |
| 1381   | Layout 17            | `c7c8b8490452`  |
| 1379   | Layout 17            | `c7c8b8490452`  |
| 1372   | Layout 17            | `c7c8b8490452`  |
| 1366   | Layout 17            | `c7c8b8490452`  |
| 1364   | Layout 17            | `c7c8b8490452`  |
| 1363   | Layout 17            | `c7c8b8490452`  |
| 1360   | Layout 17            | `c7c8b8490452`  |
| 1358   | Layout 17            | `c7c8b8490452`  |
| 1355   | Layout 16            | `c7c8b8490452`  |
| 1351   | Layout 16            | `c7c8b8490452`  |
| 1348   | Layout 16            | `c7c8b8490452`  |
| 1346   | Layout 16            | `c7c8b8490452`  |
| 1341   | Layout 16            | `c7c8b8490452`  |
| 1340   | Layout 16            | `c7c8b8490452`  |
| 1338   | Layout 16            | `c7c8b8490452`  |
| 1335   | Layout 16            | `c7c8b8490452`  |
| 1333   | Layout 16            | `c7c8b8490452`  |
| 1329   | Layout 16            | `c7c8b8490452`  |
| 1327   | Layout 16            | `c7c8b8490452`  |
| 1324   | Layout 16            | `c7c8b8490452`  |
| 1321   | Layout 16            | `c7c8b8490452`  |
| 1319   | Layout 16            | `c7c8b8490452`  |
| 1318   | Layout 16            | `c7c8b8490452`  |
| 1316   | Layout 16            | `c7c8b8490452`  |
| 1313   | Layout 16            | `c7c8b8490452`  |
| 1311   | Layout 16            | `c7c8b8490452`  |
| 1309   | Layout 16            | `c7c8b8490452`  |
| 1304   | Layout 16            | `c7c8b8490452`  |
| 1292   | Layout 16            | `c7c8b8490452`  |
| 1286   | Layout 16            | `c7c8b8490452`  |
| 1280   | Layout 16            | `c7c8b8490452`  |
| 1276   | Layout 16            | `c7c8b8490452`  |
| 1267   | Layout 16            | `c7c8b8490452`  |
| 1261   | Layout 16            | `c7c8b8490452`  |
| 1256   | Layout 16            | `c7c8b8490452`  |
| 1250   | Layout 16            | `c7c8b8490452`  |
| 1246   | Layout 16            | `c7c8b8490452`  |
| 1239   | Layout 16            | `c7c8b8490452`  |
| 1230   | Layout 16            | `c7c8b8490452`  |
| 1226   | Layout 16            | `c7c8b8490452`  |
| 1220   | Layout 16            | `c7c8b8490452`  |
| 1217   | Layout 16            | `c7c8b8490452`  |
| 1211   | Layout 16            | `c7c8b8490452`  |
| 1210   | Layout 16            | `c7c8b8490452`  |
| 1208   | Layout 16            | `c7c8b8490452`  |
| 1203   | Layout 16            | `c7c8b8490452`  |
| 1197   | Layout 16            | `c7c8b8490452`  |
| 1194   | Layout 16            | `c7c8b8490452`  |
| 1192   | Layout 16            | `c7c8b8490452`  |
| 1187   | Layout 16            | `c7c8b8490452`  |
| 1183   | Layout 16            | `c7c8b8490452`  |
| 1177   | Layout 16            | `c7c8b8490452`  |
| 1173   | Layout 16            | `c7c8b8490452`  |
| 1167   | Layout 16            | `c7c8b8490452`  |
| 1164   | Layout 15            | `c7c8b8490452`  |
| 1156   | Layout 15            | `c7c8b8490452`  |
| 1149   | Layout 15            | `c7c8b8490452`  |
| 1144   | Layout 15            | `c7c8b8490452`  |
| 1137   | Layout 15            | `c7c8b8490452`  |
| 1132   | Layout 15            | `c7c8b8490452`  |
| 1127   | Layout 15            | `c7c8b8490452`  |
| 1122   | Layout 15            | `c7c8b8490452`  |
| 1118   | Layout 15            | `c7c8b8490452`  |
| 1114   | Layout 15            | `c7c8b8490452`  |
| 1109   | Layout 15            | `c7c8b8490452`  |
| 1102   | Layout 15            | `c7c8b8490452`  |
| 1096   | Layout 15            | `c7c8b8490452`  |
| 1088   | Layout 15            | `c7c8b8490452`  |
| 1081   | Layout 15            | `c7c8b8490452`  |
| 1076   | Layout 15            | `c7c8b8490452`  |
| 1069   | Layout 15            | `c7c8b8490452`  |
| 1064   | Layout 15            | `c7c8b8490452`  |
| 1058   | No documented layout | `c7c8b8490452`  |
| 1051   | No documented layout | `c7c8b8490452`  |
| 1044   | No documented layout | `c7c8b8490452`  |
| 1036   | No documented layout | `c7c8b8490452`  |
| 1026   | No documented layout | `c7c8b8490452`  |
| 1016   | No documented layout | `c7c8b8490452`  |
| 1009   | No documented layout | `c7c8b8490452`  |
| 1005   | No documented layout | `c7c8b8490452`  |
| 1000   | No documented layout | `c7c8b8490452`  |
| 998    | No documented layout | `c7c8b8490452`  |
| 990    | No documented layout | `c7c8b8490452`  |
| 979    | No documented layout | `c7c8b8490452`  |
| 972    | No documented layout | `c7c8b8490452`  |
| 963    | No documented layout | `c7c8b8490452`  |
| 955    | No documented layout | `c7c8b8490452`  |
| 946    | No documented layout | `c7c8b8490452`  |
| 938    | No documented layout | `c7c8b8490452`  |
| 927    | No documented layout | `c7c8b8490452`  |
| 911    | No documented layout | `c7c8b8490452`  |
| 904    | No documented layout | `c7c8b8490452`  |
| 899    | No documented layout | `c7c8b8490452`  |
| 894    | No documented layout | `c7c8b8490452`  |
| 885    | No documented layout | `c7c8b8490452`  |
| 879    | No documented layout | `c7c8b8490452`  |
| 872    | No documented layout | `c7c8b8490452`  |
| 864    | No documented layout | `c7c8b8490452`  |
| 855    | No documented layout | `c7c8b8490452`  |
| 853    | No documented layout | `c7c8b8490452`  |
| 845    | No documented layout | `c7c8b8490452`  |
| 837    | No documented layout | `c7c8b8490452`  |
| 829    | Layout 14            | `c7c8b8490452`  |
| 822    | Layout 14            | `c7c8b8490452`  |
| 814    | Layout 13            | `c7c8b8490452`  |
| 805    | Layout 12            | `c7c8b8490452`  |
| 794    | Layout 11            | `c7c8b8490452`  |
| 787    | Layout 11            | `c7c8b8490452`  |
| 780    | Layout 11            | `c7c8b8490452`  |
| 771    | Layout 11            | `c7c8b8490452`  |
| 760    | Layout 10            | `c7c8b8490452`  |
| 748    | Layout 10            | `c7c8b8490452`  |
| 741    | Layout 10            | `c7c8b8490452`  |
| 736    | Layout 10            | `c7c8b8490452`  |
| 731    | Layout 10            | `c7c8b8490452`  |
| 723    | Layout 10            | `c7c8b8490452`  |
| 711    | Layout 10            | `c7c8b8490452`  |
| 707    | Layout 10            | `c7c8b8490452`  |
| 697    | Layout 9             | `c7c8b8490452`  |
| 689    | Layout 9             | `c7c8b8490452`  |
| 683    | Layout 9             | `c7c8b8490452`  |
| 678    | Layout 9             | `c7c8b8490452`  |
| 670    | Layout 9             | `c7c8b8490452`  |
| 661    | Layout 9             | `c7c8b8490452`  |
| 656    | Layout 9             | `c7c8b8490452`  |
| 652    | Layout 9             | `c7c8b8490452`  |
| 643    | Layout 9             | `c7c8b8490452`  |
| 637    | Layout 8             | `c7c8b8490452`  |
| 630    | Layout 7             | `c7c8b8490452`  |
| 627    | Layout 7             | `c7c8b8490452`  |
| 621    | Layout 7             | `c7c8b8490452`  |
| 617    | Layout 7             | `c7c8b8490452`  |
| 615    | Layout 7             | `c7c8b8490452`  |
| 606    | Layout 7             | `c7c8b8490452`  |
| 599    | Layout 7             | `c7c8b8490452`  |
| 592    | Layout 7             | `c7c8b8490452`  |
| 586    | Layout 6             | `c7c8b8490452`  |
| 577    | Layout 6             | `c7c8b8490452`  |
| 569    | Layout 6             | `c7c8b8490452`  |
| 561    | Layout 6             | `c7c8b8490452`  |
| 554    | Layout 6             | `c7c8b8490452`  |
| 542    | Layout 6             | `c7c8b8490452`  |
| 532    | Layout 6             | `c7c8b8490452`  |
| 531    | Layout 6             | `c7c8b8490452`  |
| 526    | Layout 5             | `c7c8b8490452`  |
| 521    | Layout 5             | `c7c8b8490452`  |
| 517    | Layout 5             | `c7c8b8490452`  |
| 510    | Layout 5             | `c7c8b8490452`  |
| 508    | Layout 5             | `c7c8b8490452`  |
| 504    | Layout 4             | `c7c8b8490452`  |
| 497    | Layout 3             | `c7c8b8490452`  |
| 491    | Layout 3             | `c7c8b8490452`  |
| 485    | Layout 3             | `c7c8b8490452`  |
| 478    | Layout 2             | `c7c8b8490452`  |
| 472    | Layout 2             | `c7c8b8490452`  |
| 466    | Layout 1             | `c7c8b8490452`  |
| 457    | Layout 1             | `c7c8b8490452`  |
| 452    | Layout 1             | `c7c8b8490452`  |
| 449    | Layout 1             | `c7c8b8490452`  |
| 435    | Layout 1             | `c7c8b8490452`  |

<!-- versions:end -->

## Companion Files

The handler reads no other file. Class names come from LOC type 21
(`languagedata_*.loc`) when LOC is loaded; equip type names are built into
the handler, see [Equip Types](#equip-types), and so are the vehicle type
names of clients 435 to 829 (`_common/vehicle_type.py`).

All multi-byte values are little-endian.

## Block Counts

No count is stored. From client 1109 the class type count is the number of
class blocks before the class package list (or the string table, where
there is no list), the equip type count the number of Package Cells at the
start of each block. Clients 435 to 829 have no blocks: 32 class rows of
weapon packages, 32 rows of vehicle packages and one vehicle with weapon map
per class, then the same three as hashes. Their equip and vehicle type
counts are the row lengths, and their vehicle types are row positions, where
the blocks name each vehicle row. Clients 435 to 794 write each path in
place as `str8` and have no magic and no string table; clients 805 to 829
write a string table index. The counts grow with the client, the cutscene
cell arrived on client 1743 and the class package list on client 2107, so
the layouts differ only in these:

| Layout | Storage                   | Class types | Equip types | Vehicle types | Cutscene cell | Class package list |
| ------ | ------------------------- | ----------- | ----------- | ------------- | ------------- | ------------------ |
| 40     | Class blocks              | 97          | 120         | by name       | yes           | yes                |
| 39     | Class blocks              | 97          | 119         | by name       | yes           | yes                |
| 38     | Class blocks              | 87          | 119         | by name       | yes           | yes                |
| 37     | Class blocks              | 87          | 118         | by name       | yes           | yes                |
| 36     | Class blocks              | 87          | 116         | by name       | yes           | yes                |
| 35     | Class blocks              | 87          | 115         | by name       | yes           | yes                |
| 34     | Class blocks              | 87          | 114         | by name       | yes           | yes                |
| 33     | Class blocks              | 87          | 112         | by name       | yes           | yes                |
| 32     | Class blocks              | 87          | 111         | by name       | yes           | yes                |
| 31     | Class blocks              | 87          | 109         | by name       | yes           | yes                |
| 30     | Class blocks              | 87          | 108         | by name       | yes           | yes                |
| 29     | Class blocks              | 87          | 102         | by name       | yes           | yes                |
| 28     | Class blocks              | 82          | 101         | by name       | yes           | yes                |
| 27     | Class blocks              | 82          | 100         | by name       | yes           | yes                |
| 26     | Class blocks              | 82          | 100         | by name       | yes           | no                 |
| 25     | Class blocks              | 82          | 98          | by name       | yes           | no                 |
| 24     | Class blocks              | 82          | 95          | by name       | yes           | no                 |
| 23     | Class blocks              | 82          | 93          | by name       | yes           | no                 |
| 22     | Class blocks              | 82          | 92          | by name       | yes           | no                 |
| 21     | Class blocks              | 82          | 91          | by name       | yes           | no                 |
| 20     | Class blocks              | 82          | 91          | by name       | no            | no                 |
| 19     | Class blocks              | 82          | 90          | by name       | no            | no                 |
| 18     | Class blocks              | 82          | 89          | by name       | no            | no                 |
| 17     | Class blocks              | 82          | 88          | by name       | no            | no                 |
| 16     | Class blocks              | 82          | 84          | by name       | no            | no                 |
| 15     | Class blocks              | 32          | 84          | by name       | no            | no                 |
| 14     | Arrays of string indices  | 32          | 77          | 56            | no            | no                 |
| 13     | Arrays of string indices  | 32          | 77          | 55            | no            | no                 |
| 12     | Arrays of string indices  | 32          | 76          | 55            | no            | no                 |
| 11     | Arrays of inline paths    | 32          | 76          | 55            | no            | no                 |
| 10     | Arrays of inline paths    | 32          | 76          | 54            | no            | no                 |
| 9      | Arrays of inline paths    | 32          | 75          | 54            | no            | no                 |
| 8      | Arrays of inline paths    | 32          | 75          | 53            | no            | no                 |
| 7      | Arrays of inline paths    | 32          | 73          | 53            | no            | no                 |
| 6      | Arrays of inline paths    | 32          | 72          | 53            | no            | no                 |
| 5      | Arrays of inline paths    | 32          | 72          | 52            | no            | no                 |
| 4      | Arrays of inline paths    | 32          | 72          | 51            | no            | no                 |
| 3      | Arrays of inline paths    | 32          | 72          | 49            | no            | no                 |
| 2      | Arrays of inline paths    | 32          | 72          | 48            | no            | no                 |
| 1      | Arrays of inline paths    | 32          | 68          | 48            | no            | no                 |

The handler finds the counts in the file. For class blocks, the equip type
count is the smallest one for which class block `0` holds a valid
[package hash](#package-hash) in every cell and row and the blocks then
reach `string_table_start`, tried with the cutscene cell first and then
without; the class blocks go on until the rest is nothing or exactly one
class package list (a u32 count and that many 9-byte rows). For arrays, the
row length (equip plus vehicle types) is the one whose hashes match every
path and whose last hash map ends the file or reaches `string_table_start`.
The weapon rows end at the first `pc/vehicle/` path, which on every client
from 435 to 829 is the first cell of a class row: the Warrior's (class type
`0`) `Horse` package. The doc check walks literal counts only (`T[N]` or
`T[field]` in [format-docs.md](../../format-docs.md#types)), so each count set
is a layout of its own here. An older layout lists only the structures that
differ from the next newer one.

## Layout 40

### File Layout

| Offset                        | Type                                            | Field                       | Notes                                                                      |
| ----------------------------- | ----------------------------------------------- | --------------------------- | -------------------------------------------------------------------------- |
| `+0x00`                       | char[4]                                         | magic                       | ASCII `PABR`; no row count follows                                         |
| `+0x04`                       | Class Block[97]                                 | classes                     | One block per class type, `0` to `96`; see Class Block                     |
| `classes+0x00`                | u32                                             | unknown_class_package_count | `3` on client 3483                                                         |
| `classes+0x04`                | Class Package Row[unknown_class_package_count]  | unknown_class_packages      | See Class Package Row and [Open Questions](#open-questions)                |
| `unknown_class_packages+0x00` | String Table                                    | string_table                | See String Table                                                           |
| `string_table+0x00`           | u32                                             | string_table_start          | Offset of `string_count`, where `unknown_class_packages` ends              |
| `string_table+0x04`           | u32                                             | zero                        | Always `0`                                                                 |

97 class types and 120 equip types (`0` to `119`), see
[Block Counts](#block-counts). On client 3561 no class has a package for
equip types `117` to `119`. Walking 97 blocks and the list ends exactly
at `string_table_start`.

### Class Block (variable: 972 bytes + vehicle rows)

| Offset                         | Type                         | Field                   | Notes                                                                  |
| ------------------------------ | ---------------------------- | ----------------------- | ---------------------------------------------------------------------- |
| `+0x00`                        | Package Cell[120]            | weapon_packages         | One cell per equip type; see [Equip Types](#equip-types)               |
| `+0x3C0`                       | u32                          | vehicle_count           | `0`, `66`, `137`, `140` or `141` (client 3483)                         |
| `+0x3C4`                       | Vehicle Row[vehicle_count]   | vehicle_packages        | One row per vehicle type name                                          |
| `vehicle_packages+0x00`        | Equip Vehicle List[120]      | vehicle_weapon_packages | One list per equip type: the package on a vehicle with that weapon     |
| `vehicle_weapon_packages+0x00` | Package Cell                 | cutscene_package        | The class's cutscene package, such as `pc/cutscene/fighteraction_cutscene` |

### Package Cell (8 bytes)

| Offset  | Type | Field         | Notes                                                                       |
| ------- | ---- | ------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32  | package_index | Index into the string table; an empty cell points at the empty string       |
| `+0x04` | u32  | package_hash  | Hash of the package path, see [Package Hash](#package-hash); `0` when empty |

### Vehicle Row (12 bytes)

| Offset  | Type | Field              | Notes                                                                   |
| ------- | ---- | ------------------ | ----------------------------------------------------------------------- |
| `+0x00` | u32  | vehicle_name_index | Index into the string table of a vehicle type name, such as `Horse`     |
| `+0x04` | u32  | package_index      | Index into the string table                                             |
| `+0x08` | u32  | package_hash       | Hash of the package path; never `0`                                     |

### Equip Vehicle List (variable: 4 bytes + vehicle rows)

| Offset  | Type                       | Field            | Notes                                                    |
| ------- | -------------------------- | ---------------- | -------------------------------------------------------- |
| `+0x00` | u32                        | vehicle_count    | `0` or `1` on client 3483                                |
| `+0x04` | Vehicle Row[vehicle_count] | vehicle_packages | Same row as the vehicle packages of the block            |

### Class Package Row (9 bytes)

| Offset  | Type | Field         | Notes                                                       |
| ------- | ---- | ------------- | ----------------------------------------------------------- |
| `+0x00` | u8   | class_type    | The class type of the block whose packages the path follows |
| `+0x01` | u32  | package_index | Index into the string table; unaligned                      |
| `+0x05` | u32  | package_hash  | Hash of the package path; unaligned                         |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `4,739` on client 3483      |
| `+0x04` | pstr[string_count] | strings      | `u8 is_wide`, `u32 byte_length`, then the text |

The string table has the shape `manufacture.bss` and `npcsimply.bss` use
(`_common/pabr_strings.py`). Every string is narrow (`is_wide = 0`). The
package paths are lower case; the vehicle type names keep their case
(`FrigateShip`). Index `2` is the empty string on clients 1784 and 3483.

## Layout 39

97 class types and 119 equip types (`0` to `118`, the `equip_type` range of
[`itemenchant.dbss`](../dbss/itemenchant_dbss.md#equip_type) on client 3483),
with the class package list.

### Class Block (variable: 964 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[119]          | weapon_packages         | One cell per equip type, `0` to `118` |
| `+0x3B8`                       | u32                        | vehicle_count           |                                       |
| `+0x3BC`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[119]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 38

87 class types and 119 equip types, with the class package list.

### File Layout

| Offset                        | Type                                           | Field                       | Notes                                 |
| ----------------------------- | ---------------------------------------------- | --------------------------- | ------------------------------------- |
| `+0x00`                       | char[4]                                        | magic                       | ASCII `PABR`                          |
| `+0x04`                       | Class Block[87]                                | classes                     | One block per class type, `0` to `86` |
| `classes+0x00`                | u32                                            | unknown_class_package_count |                                       |
| `classes+0x04`                | Class Package Row[unknown_class_package_count] | unknown_class_packages      |                                       |
| `unknown_class_packages+0x00` | String Table                                   | string_table                |                                       |
| `string_table+0x00`           | u32                                            | string_table_start          | Offset of `string_count`              |
| `string_table+0x04`           | u32                                            | zero                        | Always `0`                            |

## Layout 37

87 class types and 118 equip types, with the class package list.

### Class Block (variable: 956 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[118]          | weapon_packages         | One cell per equip type, `0` to `117` |
| `+0x3B0`                       | u32                        | vehicle_count           |                                       |
| `+0x3B4`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[118]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 36

87 class types and 116 equip types, with the class package list.

### Class Block (variable: 940 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[116]          | weapon_packages         | One cell per equip type, `0` to `115` |
| `+0x3A0`                       | u32                        | vehicle_count           |                                       |
| `+0x3A4`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[116]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 35

87 class types and 115 equip types, with the class package list.

### Class Block (variable: 932 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[115]          | weapon_packages         | One cell per equip type, `0` to `114` |
| `+0x398`                       | u32                        | vehicle_count           |                                       |
| `+0x39C`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[115]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 34

87 class types and 114 equip types, with the class package list.

### Class Block (variable: 924 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[114]          | weapon_packages         | One cell per equip type, `0` to `113` |
| `+0x390`                       | u32                        | vehicle_count           |                                       |
| `+0x394`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[114]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 33

87 class types and 112 equip types, with the class package list.

### Class Block (variable: 908 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[112]          | weapon_packages         | One cell per equip type, `0` to `111` |
| `+0x380`                       | u32                        | vehicle_count           |                                       |
| `+0x384`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[112]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 32

87 class types and 111 equip types, with the class package list.

### Class Block (variable: 900 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[111]          | weapon_packages         | One cell per equip type, `0` to `110` |
| `+0x378`                       | u32                        | vehicle_count           |                                       |
| `+0x37C`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[111]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 31

87 class types and 109 equip types, with the class package list.

### Class Block (variable: 884 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[109]          | weapon_packages         | One cell per equip type, `0` to `108` |
| `+0x368`                       | u32                        | vehicle_count           |                                       |
| `+0x36C`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[109]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 30

87 class types and 108 equip types, with the class package list.

### Class Block (variable: 876 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[108]          | weapon_packages         | One cell per equip type, `0` to `107` |
| `+0x360`                       | u32                        | vehicle_count           |                                       |
| `+0x364`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[108]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 29

87 class types and 102 equip types, with the class package list.

### Class Block (variable: 828 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[102]          | weapon_packages         | One cell per equip type, `0` to `101` |
| `+0x330`                       | u32                        | vehicle_count           |                                       |
| `+0x334`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[102]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 28

82 class types and 101 equip types, with the class package list.

### File Layout

| Offset                        | Type                                           | Field                       | Notes                                 |
| ----------------------------- | ---------------------------------------------- | --------------------------- | ------------------------------------- |
| `+0x00`                       | char[4]                                        | magic                       | ASCII `PABR`                          |
| `+0x04`                       | Class Block[82]                                | classes                     | One block per class type, `0` to `81` |
| `classes+0x00`                | u32                                            | unknown_class_package_count |                                       |
| `classes+0x04`                | Class Package Row[unknown_class_package_count] | unknown_class_packages      |                                       |
| `unknown_class_packages+0x00` | String Table                                   | string_table                |                                       |
| `string_table+0x00`           | u32                                            | string_table_start          | Offset of `string_count`              |
| `string_table+0x04`           | u32                                            | zero                        | Always `0`                            |

### Class Block (variable: 820 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                 |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------- |
| `+0x00`                        | Package Cell[101]          | weapon_packages         | One cell per equip type, `0` to `100` |
| `+0x328`                       | u32                        | vehicle_count           |                                       |
| `+0x32C`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                       |
| `vehicle_packages+0x00`        | Equip Vehicle List[101]    | vehicle_weapon_packages |                                       |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                       |

## Layout 27

82 class types and 100 equip types, with the class package list.

### Class Block (variable: 812 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                        | Package Cell[100]          | weapon_packages         | One cell per equip type, `0` to `99` |
| `+0x320`                       | u32                        | vehicle_count           |                                      |
| `+0x324`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00`        | Equip Vehicle List[100]    | vehicle_weapon_packages |                                      |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                      |

## Layout 26

82 class types and 100 equip types, without the class package list.

### File Layout

| Offset              | Type            | Field              | Notes                                 |
| ------------------- | --------------- | ------------------ | ------------------------------------- |
| `+0x00`             | char[4]         | magic              | ASCII `PABR`                          |
| `+0x04`             | Class Block[82] | classes            | One block per class type, `0` to `81` |
| `classes+0x00`      | String Table    | string_table       |                                       |
| `string_table+0x00` | u32             | string_table_start | Offset of `string_count`              |
| `string_table+0x04` | u32             | zero               | Always `0`                            |

## Layout 25

82 class types and 98 equip types, without the class package list.

### Class Block (variable: 796 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                        | Package Cell[98]           | weapon_packages         | One cell per equip type, `0` to `97` |
| `+0x310`                       | u32                        | vehicle_count           |                                      |
| `+0x314`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00`        | Equip Vehicle List[98]     | vehicle_weapon_packages |                                      |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                      |

## Layout 24

82 class types and 95 equip types, without the class package list.

### Class Block (variable: 772 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                        | Package Cell[95]           | weapon_packages         | One cell per equip type, `0` to `94` |
| `+0x2F8`                       | u32                        | vehicle_count           |                                      |
| `+0x2FC`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00`        | Equip Vehicle List[95]     | vehicle_weapon_packages |                                      |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                      |

## Layout 23

82 class types and 93 equip types, without the class package list.

### Class Block (variable: 756 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                        | Package Cell[93]           | weapon_packages         | One cell per equip type, `0` to `92` |
| `+0x2E8`                       | u32                        | vehicle_count           |                                      |
| `+0x2EC`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00`        | Equip Vehicle List[93]     | vehicle_weapon_packages |                                      |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                      |

## Layout 22

82 class types and 92 equip types, without the class package list.

### Class Block (variable: 748 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                        | Package Cell[92]           | weapon_packages         | One cell per equip type, `0` to `91` |
| `+0x2E0`                       | u32                        | vehicle_count           |                                      |
| `+0x2E4`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00`        | Equip Vehicle List[92]     | vehicle_weapon_packages |                                      |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                      |

## Layout 21

82 class types and 91 equip types, without the class package list.

### Class Block (variable: 740 bytes + vehicle rows)

| Offset                         | Type                       | Field                   | Notes                                |
| ------------------------------ | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                        | Package Cell[91]           | weapon_packages         | One cell per equip type, `0` to `90` |
| `+0x2D8`                       | u32                        | vehicle_count           |                                      |
| `+0x2DC`                       | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00`        | Equip Vehicle List[91]     | vehicle_weapon_packages |                                      |
| `vehicle_weapon_packages+0x00` | Package Cell               | cutscene_package        |                                      |

## Layout 20

82 class types and 91 equip types, without the cutscene cell and the class package list.

### Class Block (variable: 732 bytes + vehicle rows)

| Offset                  | Type                       | Field                   | Notes                                |
| ----------------------- | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                 | Package Cell[91]           | weapon_packages         | One cell per equip type, `0` to `90` |
| `+0x2D8`                | u32                        | vehicle_count           |                                      |
| `+0x2DC`                | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00` | Equip Vehicle List[91]     | vehicle_weapon_packages | No `cutscene_package` follows        |

## Layout 19

82 class types and 90 equip types, without the cutscene cell and the class package list.

### Class Block (variable: 724 bytes + vehicle rows)

| Offset                  | Type                       | Field                   | Notes                                |
| ----------------------- | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                 | Package Cell[90]           | weapon_packages         | One cell per equip type, `0` to `89` |
| `+0x2D0`                | u32                        | vehicle_count           |                                      |
| `+0x2D4`                | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00` | Equip Vehicle List[90]     | vehicle_weapon_packages | No `cutscene_package` follows        |

## Layout 18

82 class types and 89 equip types, without the cutscene cell and the class package list.

### Class Block (variable: 716 bytes + vehicle rows)

| Offset                  | Type                       | Field                   | Notes                                |
| ----------------------- | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                 | Package Cell[89]           | weapon_packages         | One cell per equip type, `0` to `88` |
| `+0x2C8`                | u32                        | vehicle_count           |                                      |
| `+0x2CC`                | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00` | Equip Vehicle List[89]     | vehicle_weapon_packages | No `cutscene_package` follows        |

## Layout 17

82 class types and 88 equip types, without the cutscene cell and the class package list.

### Class Block (variable: 708 bytes + vehicle rows)

| Offset                  | Type                       | Field                   | Notes                                |
| ----------------------- | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                 | Package Cell[88]           | weapon_packages         | One cell per equip type, `0` to `87` |
| `+0x2C0`                | u32                        | vehicle_count           |                                      |
| `+0x2C4`                | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00` | Equip Vehicle List[88]     | vehicle_weapon_packages | No `cutscene_package` follows        |

## Layout 16

82 class types and 84 equip types, without the cutscene cell and the class package list.

### Class Block (variable: 676 bytes + vehicle rows)

| Offset                  | Type                       | Field                   | Notes                                |
| ----------------------- | -------------------------- | ----------------------- | ------------------------------------ |
| `+0x00`                 | Package Cell[84]           | weapon_packages         | One cell per equip type, `0` to `83` |
| `+0x2A0`                | u32                        | vehicle_count           |                                      |
| `+0x2A4`                | Vehicle Row[vehicle_count] | vehicle_packages        |                                      |
| `vehicle_packages+0x00` | Equip Vehicle List[84]     | vehicle_weapon_packages | No `cutscene_package` follows        |

## Layout 15

32 class types and 84 equip types, without the cutscene cell and the class package list.

### File Layout

| Offset              | Type            | Field              | Notes                                 |
| ------------------- | --------------- | ------------------ | ------------------------------------- |
| `+0x00`             | char[4]         | magic              | ASCII `PABR`                          |
| `+0x04`             | Class Block[32] | classes            | One block per class type, `0` to `31` |
| `classes+0x00`      | String Table    | string_table       |                                       |
| `string_table+0x00` | u32             | string_table_start | Offset of `string_count`              |
| `string_table+0x04` | u32             | zero               | Always `0`                            |

## Layout 14

32 class types, 77 equip types and 56 vehicle types, as arrays of string indices.

### File Layout

| Offset                               | Type                        | Field                         | Notes                                                           |
| ------------------------------------ | --------------------------- | ----------------------------- | --------------------------------------------------------------- |
| `+0x00`                              | char[4]                     | magic                         | ASCII `PABR`                                                    |
| `+0x04`                              | u32[32][77]                 | weapon_package_indices        | One row per class type, one string index per equip type         |
| `+0x2684`                            | u32[32][56]                 | vehicle_package_indices       | One row per class type, one string index per vehicle type       |
| `+0x4284`                            | Vehicle Weapon Map[32]      | vehicle_weapon_packages       | One map per class type                                          |
| `vehicle_weapon_packages+0x00`       | u32[32][77]                 | weapon_package_hashes         | Hash of each weapon package, same order; `0` when empty         |
| `vehicle_weapon_packages+0x2680`     | u32[32][56]                 | vehicle_package_hashes        | Hash of each vehicle package, same order                        |
| `vehicle_weapon_packages+0x4280`     | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes | One map per class type, the hashes of `vehicle_weapon_packages` |
| `vehicle_weapon_package_hashes+0x00` | String Table                | string_table                  |                                                                 |
| `string_table+0x00`                  | u32                         | string_table_start            | Offset of `string_count`                                        |
| `string_table+0x04`                  | u32                         | zero                          | Always `0`                                                      |

### Vehicle Weapon Map (variable: 4 bytes + rows)

| Offset  | Type                          | Field     | Notes                              |
| ------- | ----------------------------- | --------- | ---------------------------------- |
| `+0x00` | u32                           | row_count | `0` or `1`; `2` on client 643 only |
| `+0x04` | Vehicle Weapon Row[row_count] | rows      |                                    |

### Vehicle Weapon Row (6 bytes)

| Offset  | Type | Field         | Notes                                     |
| ------- | ---- | ------------- | ----------------------------------------- |
| `+0x00` | u8   | vehicle_type  | `CppEnums.VehicleType`, such as `0` Horse |
| `+0x01` | u8   | equip_type    | Such as `53` HuntRifle                    |
| `+0x02` | u32  | package_index | Index into the string table; unaligned    |

### Vehicle Weapon Hash Map (variable: 4 bytes + rows)

| Offset  | Type                               | Field     | Notes                        |
| ------- | ---------------------------------- | --------- | ---------------------------- |
| `+0x00` | u32                                | row_count | Same as the map of the class |
| `+0x04` | Vehicle Weapon Hash Row[row_count] | rows      |                              |

### Vehicle Weapon Hash Row (6 bytes)

| Offset  | Type | Field        | Notes                                    |
| ------- | ---- | ------------ | ---------------------------------------- |
| `+0x00` | u8   | vehicle_type | Same as the map row                      |
| `+0x01` | u8   | equip_type   | Same as the map row                      |
| `+0x02` | u32  | package_hash | Hash of the map row's package; unaligned |

## Layout 13

32 class types, 77 equip types and 55 vehicle types, as arrays of string indices.

### File Layout

| Offset                               | Type                        | Field                         | Notes |
| ------------------------------------ | --------------------------- | ----------------------------- | ----- |
| `+0x00`                              | char[4]                     | magic                         |       |
| `+0x04`                              | u32[32][77]                 | weapon_package_indices        |       |
| `+0x2684`                            | u32[32][55]                 | vehicle_package_indices       |       |
| `+0x4204`                            | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |       |
| `vehicle_weapon_packages+0x00`       | u32[32][77]                 | weapon_package_hashes         |       |
| `vehicle_weapon_packages+0x2680`     | u32[32][55]                 | vehicle_package_hashes        |       |
| `vehicle_weapon_packages+0x4200`     | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |       |
| `vehicle_weapon_package_hashes+0x00` | String Table                | string_table                  |       |
| `string_table+0x00`                  | u32                         | string_table_start            |       |
| `string_table+0x04`                  | u32                         | zero                          |       |

## Layout 12

32 class types, 76 equip types and 55 vehicle types, as arrays of string indices.

### File Layout

| Offset                               | Type                        | Field                         | Notes |
| ------------------------------------ | --------------------------- | ----------------------------- | ----- |
| `+0x00`                              | char[4]                     | magic                         |       |
| `+0x04`                              | u32[32][76]                 | weapon_package_indices        |       |
| `+0x2604`                            | u32[32][55]                 | vehicle_package_indices       |       |
| `+0x4184`                            | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |       |
| `vehicle_weapon_packages+0x00`       | u32[32][76]                 | weapon_package_hashes         |       |
| `vehicle_weapon_packages+0x2600`     | u32[32][55]                 | vehicle_package_hashes        |       |
| `vehicle_weapon_packages+0x4180`     | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |       |
| `vehicle_weapon_package_hashes+0x00` | String Table                | string_table                  |       |
| `string_table+0x00`                  | u32                         | string_table_start            |       |
| `string_table+0x04`                  | u32                         | zero                          |       |

## Layout 11

32 class types, 76 equip types and 55 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                                                                    |
| -------------------------------- | --------------------------- | ----------------------------- | ------------------------------------------------------------------------ |
| `+0x00`                          | str8[2432]                  | weapon_packages               | No magic; 32 rows of 76: one row per class type, one path per equip type |
| `weapon_packages+0x00`           | str8[1760]                  | vehicle_packages              | 32 rows of 55: one row per class type, one path per vehicle type         |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       | One map per class type                                                   |
| `vehicle_weapon_packages+0x00`   | u32[32][76]                 | weapon_package_hashes         | Hash of each weapon package, same order; `0` when empty                  |
| `vehicle_weapon_packages+0x2600` | u32[32][55]                 | vehicle_package_hashes        | Hash of each vehicle package, same order                                 |
| `vehicle_weapon_packages+0x4180` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes | One map per class type, the hashes of `vehicle_weapon_packages`          |

### Vehicle Weapon Row (variable: 10 bytes + package text)

| Offset  | Type | Field        | Notes    |
| ------- | ---- | ------------ | -------- |
| `+0x00` | u8   | vehicle_type |          |
| `+0x01` | u8   | equip_type   |          |
| `+0x02` | str8 | package      | The path |

## Layout 10

32 class types, 76 equip types and 54 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2432]                  | weapon_packages               | No magic; 32 rows of 76 |
| `weapon_packages+0x00`           | str8[1728]                  | vehicle_packages              | 32 rows of 54           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][76]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2600` | u32[32][54]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x4100` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Layout 9

32 class types, 75 equip types and 54 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2400]                  | weapon_packages               | No magic; 32 rows of 75 |
| `weapon_packages+0x00`           | str8[1728]                  | vehicle_packages              | 32 rows of 54           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][75]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2580` | u32[32][54]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x4080` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Layout 8

32 class types, 75 equip types and 53 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2400]                  | weapon_packages               | No magic; 32 rows of 75 |
| `weapon_packages+0x00`           | str8[1696]                  | vehicle_packages              | 32 rows of 53           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][75]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2580` | u32[32][53]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x4000` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Layout 7

32 class types, 73 equip types and 53 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2336]                  | weapon_packages               | No magic; 32 rows of 73 |
| `weapon_packages+0x00`           | str8[1696]                  | vehicle_packages              | 32 rows of 53           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][73]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2480` | u32[32][53]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x3F00` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Layout 6

32 class types, 72 equip types and 53 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2304]                  | weapon_packages               | No magic; 32 rows of 72 |
| `weapon_packages+0x00`           | str8[1696]                  | vehicle_packages              | 32 rows of 53           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][72]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2400` | u32[32][53]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x3E80` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Layout 5

32 class types, 72 equip types and 52 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2304]                  | weapon_packages               | No magic; 32 rows of 72 |
| `weapon_packages+0x00`           | str8[1664]                  | vehicle_packages              | 32 rows of 52           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][72]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2400` | u32[32][52]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x3E00` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Layout 4

32 class types, 72 equip types and 51 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2304]                  | weapon_packages               | No magic; 32 rows of 72 |
| `weapon_packages+0x00`           | str8[1632]                  | vehicle_packages              | 32 rows of 51           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][72]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2400` | u32[32][51]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x3D80` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Layout 3

32 class types, 72 equip types and 49 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2304]                  | weapon_packages               | No magic; 32 rows of 72 |
| `weapon_packages+0x00`           | str8[1568]                  | vehicle_packages              | 32 rows of 49           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][72]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2400` | u32[32][49]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x3C80` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Layout 2

32 class types, 72 equip types and 48 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2304]                  | weapon_packages               | No magic; 32 rows of 72 |
| `weapon_packages+0x00`           | str8[1536]                  | vehicle_packages              | 32 rows of 48           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][72]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2400` | u32[32][48]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x3C00` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Layout 1

32 class types, 68 equip types and 48 vehicle types, as arrays of inline paths.

### File Layout

| Offset                           | Type                        | Field                         | Notes                   |
| -------------------------------- | --------------------------- | ----------------------------- | ----------------------- |
| `+0x00`                          | str8[2176]                  | weapon_packages               | No magic; 32 rows of 68 |
| `weapon_packages+0x00`           | str8[1536]                  | vehicle_packages              | 32 rows of 48           |
| `vehicle_packages+0x00`          | Vehicle Weapon Map[32]      | vehicle_weapon_packages       |                         |
| `vehicle_weapon_packages+0x00`   | u32[32][68]                 | weapon_package_hashes         |                         |
| `vehicle_weapon_packages+0x2200` | u32[32][48]                 | vehicle_package_hashes        |                         |
| `vehicle_weapon_packages+0x3A00` | Vehicle Weapon Hash Map[32] | vehicle_weapon_package_hashes |                         |

## Package Hash

`package_hash` is Bob Jenkins' lookup3 `hashlittle` of the path's ASCII
bytes with seed `0xC5EDE`, the hash `manufacture.bss` stores for its
action names (`ascii_key_hash` in `_common/string_hash.py`). It matches on
every non-empty cell and row of every client from 435 to 3483; clients 435
to 829 keep it in the hash arrays, at the position of the path in the name
arrays. Empty cells store `0`, not the hash of the empty string
(`0xDEBA1DCD`). Vehicle type names have no hash.

## Equip Types

The cell position in `weapon_packages` and the list position in
`vehicle_weapon_packages` is the item `equip_type` of
[`itemenchant.dbss`](../dbss/itemenchant_dbss.md#equip_type): Longsword `1` holds
`pc/1_phm/fighteraction_onehandsword` for the Warrior, matchlock `53` the
`commonchart_huntrifle` packages. An older layout has the same types up to
its count; in the array layouts the equip type is the position in a class
row of `weapon_packages` or `weapon_package_indices`, and the `equip_type`
of a Vehicle Weapon Row. On client 3483, 45 of the 119 equip types hold a
package for at least one class.

The Enum column is `gc::ItemEquipType::Type` of the 2016 client's debug
symbols (`BlackDesert64.pdb`), which names `0` to `62` and ends with
`TypeCount = 63`. The sheet column is the `PcActionWeapon_Table` column of
the version 1784 server datasheets whose cells match that position in the
client 1784 file, with the number of classes that match; types `93` and up
have no column there. Where both name a type they agree, and the enum
settles `Bow` (`4`) and `BowOneHanded` (`31`), which the sheet cannot tell
apart (see [Field Names](#field-names)). The browser's Equip Type Name
column shows the enum name, else the sheet column (`equip_types.py`), else
nothing.

| Equip type | Enum (2016)    | Sheet column (client 1784) | Classes (client 3483) | Example package (client 3483) |
| ---------- | -------------- | -------------------------- | --------------------- | ----------------------------- |
| 0   | `None`           | `None` (39)              | 47 | `pc/1_phm/fighteraction_noweapon` |
| 1   | `LongSword`      | `LongSword` (13)         | 2  | `pc/1_phm/fighteraction_onehandsword` |
| 2   | `ElBlade`        | `ElBlade` (3)            | 3  | `pc/5_pbw/tameraction_wavesword` |
| 3   | `Blade`          | `Blade` (3)              | 3  | `pc/6_pkm/blademasteraction_blade` |
| 4   | `Bow`            | `Bow`, `BowOneHanded` (1) | 1 | `pc/3_pew/elfaction_bow` |
| 6   | `Staff`          | `Staff` (3)              | 2  | `pc/8_pwmm/whitemageaction_weaponmain_m` |
| 28  | `EnchantArm`     | `EnchantArm` (1)         | 1  | `pc/2_phw/sorceressaction_enchantarm` |
| 29  | `DoubleAxe`      | `DoubleAxe` (1)          | 1  | `pc/4_pgm/giantaction_doubleaxe` |
| 31  | `BowOneHanded`   | `Bow`, `BowOneHanded` (1) | 1 | `pc/3_pew/elfaction_bow` |
| 43  | `Rifle`          | `Rifle` (25)             | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_rifle` |
| 44  | `FishingRod`     | `FishingRod` (25)        | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_fishingrod` |
| 45  | `Flute`          | `Flute` (25)             | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_flute` |
| 47  | `Cane`           | `Cane` (25)              | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_cane` |
| 48  | `FishingHarpoon` | `FishingHarpoon` (25)    | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_fishingharpoon` |
| 49  | `FishingNet`     | `FishingNet` (25)        | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_fishingnet` |
| 50  | `Drum`           | `Drum` (25)              | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_drum` |
| 53  | `HuntRifle`      | `HuntRifle` (25)         | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_huntrifle` |
| 60  | `Cymbals`        | `Cymbals` (25)           | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_cymbals` |
| 61  | `Guitar`         | `Guitar` (25)            | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_guitar` |
| 62  | `Trumpet`        | `Trumpet` (25)           | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_trumpet` |
| 63  |                  | `Kriegsmesser` (1)       | 1  | `pc/15_pdew/darkelfaction_blade` |
| 64  |                  | `SiegeRifle` (25)        | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_siegerifle` |
| 65  |                  | `Gauntlet` (2)           | 2  | `pc/16_pcm/combattantaction_gauntlet` |
| 67  |                  | `Sherry_Main` (1)        | 1  | `pc/17_psw/chineseaction_enchantarm` |
| 69  |                  | `SiegeAxe` (25)          | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_siegeaxe` |
| 71  |                  | `HandGrenade` (25)       | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_handgrenade` |
| 73  |                  | `CrossBow_Main` (1)      | 1  | `pc/9_pem/elfmanaction_crossbow` |
| 75  |                  | `WaterBomb` (25)         | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_waterbomb` |
| 77  |                  | `SniperRifle` (25)       | 44 | `pc/1_phm/common_weapon/fighteraction_commonchart_sniperrifle` |
| 78  |                  | `Boomerang` (1)          | 1  | `pc/14_plw/shytribeaction_weaponmain_w` |
| 80  |                  | `Scimitar` (1)           | 1  | `pc/18_pam/valenciafighteraction_weapon` |
| 82  |                  | `BroadSword` (1)         | 1  | `pc/19_prum/rutumaction_broadsword` |
| 83  |                  | `OneHandAxe` (1)         | 1  | `pc/11_pgw/giantwomenaction_onehandaxe` |
| 86  |                  | `Mace` (1)               | 1  | `pc/21_phwb/blackfighterwomenaction_mace` |
| 88  |                  | `PPM_Main` (1)           | 1  | `pc/23_ppm/ppmaction_weapon` |
| 89  |                  | `PFW_Main` (1)           | 1  | `pc/24_pfw/pfwaction_mainweapon` |
| 93  |                  |                          | 1  | `pc/25_pqw/pqwaction_weapon` |
| 95  |                  |                          | 1  | `pc/26_pbm/pbmaction_weapon` |
| 96  |                  |                          | 1  | `pc/27_pkow/pkowaction_weapon` |
| 97  |                  |                          | 6  | `pc/28_pmyf/pmyfaction_weapon` |
| 100 |                  |                          | 1  | `pc/29_pnyw/pnywaction_weapon` |
| 109 |                  |                          | 6  | `pc/31_prsa/prsaaction_weapon` |
| 112 |                  |                          | 2  | `pc/32_pwge/pwgeaction_weapon` |
| 114 |                  |                          | 1  | `pc/20_pjkd/pjkdaction_weapon` |
| 116 |                  |                          | 1  | `pc/30_pdkl/pdklaction_weapon` |

The only `vehicle_weapon_packages` entries on clients 435 to 3483 are
`Horse` under equip type `53`, the `horsehuntrifle` package of each class
(34 classes on client 3483), and on client 643 alone also vehicle type `53`
(`RaceHorse`) under `53`. The sheet's one `PcActionVehicleWithWeapon_Table`
row is `Horse` with `HuntRifle`.

## Vehicle Types

The class blocks name each vehicle row by a string, such as `Horse`. The
array layouts of clients 435 to 829 have no names: the position in a class
row of `vehicle_packages` or `vehicle_package_indices`, and the
`vehicle_type` of a Vehicle Weapon Row, is the `CppEnums.VehicleType` value
of `global_define_cpp_enum.luac` (`_common/vehicle_type.py`). Matching the
paths of client 829 against the named rows of client 1109 bears this out:
position `0` holds the packages client 1109 lists under `Horse`, `18` those
under `Boat`, `22` `Ballista`, `32` `MountainGoat`, `53` `RaceHorse` and
`55` `FastShip`, the enum's names for those values. The browser's Vehicle
Type column shows the enum name for these clients, or the bare number
where the enum has none.

## Field Names

The 2016 client's debug symbols (`BlackDesert64.pdb`) declare
`gc::PcActionPackageNameManager` with the members
`_packageNameArray_Weapon[32][63]`, `_packageNameArray_Vehicle[32][37]` and
`_packageNameMap_VehicleWithWeapon[32]`, a map keyed by
`(gc::VehicleType, gc::ItemEquipType::Type)`, each next to a matching
`_packageHash*` member of `unsigned int`. The outer index is the class type,
the inner `63` of the weapon array is `gc::ItemEquipType::TypeCount`.
Clients 435 to 829 store these members in that shape: the name arrays and
the maps, then the hash arrays and maps, with 68 to 77 equip types and 48 to
56 vehicle types per row. From client 1109 the file stores each name and
hash as one Package Cell; the vehicle array became rows keyed by the vehicle
type name, and the map one list per equip type.

The `PcActionPackage_Table` workbook of the version 1784 server datasheets
has the four sheets the decompiled version 1784 server code loads
with it: `PcActionWeapon_Table` (one row per class type, one column per
weapon), `PcActionVehicle_Table` (one row per `VehicleTypeName`, one column
per class type), `PcActionVehicleWithWeapon_Table` (`VehicleTypeName`,
`WeaponTypeName`, a column per class type) and `CutScenePcAction_Table`
(`classType`, `cutSceneAction`). The sheet's paths were edited later, so the
values match in part only: on client 1784, 32 of the 32 `cutSceneAction`
cells and 3,208 of the 5,565 filled `PcActionVehicle_Table` cells match the
file by file name (26 of 32 and 2,137 of 5,809 on client 3483). Each weapon
column that matches lands on one equip type, listed under [Equip
Types](#equip-types), except `Bow` and `BowOneHanded`: class type `4` holds
the same `elfaction_bow` package at `4` and `31`, so both columns match
both.

`class_type` in Class Package Row is named by value: rows `6`, `15` and
`32` (client 3483) hold `pc/29_pnyw/`, `pc/27_pkow/` and `pc/30_pdkl/`
paths, the folders of class blocks `6`, `15` and `32`.

## Notes

- On client 3483, class blocks `47` to `96` are empty: every cell points at
  the empty string and every count is `0`. Blocks `36` to `46` hold 66
  vehicle rows each and repeat the packages of other classes
  (`pc/35_pyfm/` and `pc/36_pyfw/` alternate from block `37`). Block `14`
  also holds 66, block `16` 141, block `17` 137 and the other filled blocks
  140.
- Blocks `18` and `22` have no vehicle rows on client 3483; block `18`
  repeats the Tamer's `pc/5_pbw/` weapon packages.
- On client 1784 each of the 82 blocks holds at least one weapon package;
  33 of them have no vehicle rows.
- Clients 1109 to 1164 hold 32 class blocks, the outer count of the 2016
  arrays and of the array layouts; client 1167 has 82.
- Clients 435 to 794 have no PABR trailer: their last 8 bytes are the end
  of the last hash map, so a PABR reader takes `0x35000000`
  (`0x3535FF60` on client 643) for `string_table_start`.
- Clients 837 to 1102 have no `pcactionpackagename.bss`.
- The packages are not files of their own: each class's
  `character/binaryactionchart/pc/<folder>/<class>action_noweapon.paac`
  holds them as packages keyed by `package_hash` (see
  [`*.paac`](../other/actionchart_paac.md)). On client 3483, 4,449 of the
  4,594 `pc/` paths in the string table are package keys of one of the 33
  class charts; the other 145 belong to classes with no chart yet
  (`pc/26_pbm/...`).

## Open Questions

### What the Class Package List Is For

`unknown_class_packages` holds paths named `*action_weapon_copy`, one per
class, and no class block cell or row points at them. The list first
appears on client 2107 with no rows (clients 2059 to 2098 end their class
blocks at `string_table_start`). Each class got its row some patches after
its `*action_weapon` package first appeared in the string table:

| Class type | Package                              | `*action_weapon` from client | Row from client |
| ---------- | ------------------------------------ | ---------------------------- | --------------- |
| 15         | `pc/27_pkow/pkowaction_weapon_copy`  | 1996                         | 2122            |
| 6          | `pc/29_pnyw/pnywaction_weapon_copy`  | 2313                         | 2335            |
| 32         | `pc/30_pdkl/pdklaction_weapon_copy`  | 2872                         | 3118            |

No 1784 sheet holds the names, the client 3483 PAZ index has no file whose
name holds `weapon_copy`, and which weapon state loads the copy package is
not in the file.
