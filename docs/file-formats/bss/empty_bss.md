# Empty BSS Tables Format

## Purpose

PABR `.bss` tables the client ships with no records. Each is 20 bytes: the
`PABR` magic, a record count of `0`, a string table with no strings and the
8-byte PABR trailer. Every file of the first list is that on client 3474. On
the two older clients checked it is the same 20 bytes, not in the archive, or
(one file) a table with records that this doc does not cover:

| File                                  | Client 1784 | Client 1485 |
| ------------------------------------- | ----------- | ----------- |
| `audiorenewal.bss`                    | empty       | empty       |
| `beginnerroadmaplinkurldata.bss`      | absent      | absent      |
| `cashproduct_discountperiodcheck.bss` | empty       | empty       |
| `commonskill.bss`                     | empty       | empty       |
| `dropuiurlinfo.bss`                   | absent      | absent      |
| `enchantlightstone.bss`               | absent      | absent      |
| `fishinginfo.bss`                     | empty       | empty       |
| `instancefieldenteroption.bss`        | empty       | absent      |
| `instancefieldmanagement.bss`         | empty       | empty       |
| `itembundle.bss`                      | empty       | empty       |
| `lightstoneenchantgroup.bss`          | absent      | absent      |
| `naktype.bss`                         | empty       | records     |
| `normalgroupquest.bss`                | empty       | empty       |
| `openuiwhennak.bss`                   | absent      | absent      |
| `preloadpcactioncharacter.bss`        | empty       | empty       |
| `shadowarenalist.bss`                 | empty       | empty       |
| `skillselectuiinfo.bss`               | absent      | absent      |
| `spawngroup.bss`                      | empty       | empty       |
| `tempcashstaticstatus.bss`            | absent      | absent      |

The files below are on older clients only, and the live client has none of
them. `productiondatatable.bss` holds records on clients 1559 to 1622, see
[productiondatatable.bss Records](#productiondatatablebss-records). The
others have no record on any client:

| File                                      | Clients      |
| ----------------------------------------- | ------------ |
| `autochessnpccard.bss`                    | 1183 to 2560 |
| `battleroyalehpbareffect.bss`             | 1636 to 2538 |
| `instancemission.bss`                     | 1246 to 2513 |
| `productiondatatable.bss`                 | 1559 to 1897 |
| `productionspawndatatable.bss`            | 1628 to 1897 |
| `shaauthority.bss`                        | 1698 to 2538 |
| `shaauthoritytype.bss`                    | 1698 to 2538 |
| `shadowarenaaccountreward.bss`            | 1466 to 2923 |
| `shadowarenaautogrowth.bss`               | 1614 to 2538 |
| `shadowarenadirectconsumeitem.bss`        | 1587 to 2923 |
| `shadowarenaitemcombinationindexlist.bss` | 1246 to 2538 |
| `shadowarenaprofileicon.bss`              | 1474 to 2923 |
| `shadowarenateamkillcount.bss`            | 1506 to 2538 |
| `shadowarenatutorial.bss`                 | 1338 to 2538 |
| `shadowarenatutorialquestno.bss`          | 1587 to 2538 |
| `shadowarenauseitemdata.bss`              | 1426 to 2923 |
| `siegeterritorypolicy.bss`                | 1579 to 2468 |
| `siegeterritorypolicyleveltable.bss`      | 1579 to 2468 |

`battleroyalehpbareffect.bss`, `shadowarenaaccountreward.bss` and
`shadowarenatutorialquestno.bss` have more than the one u32 count, so each has
a structure of its own below.

The Lightstone names point at Lightstone enhancement and Lightstone
enhancement groups, but no record, Lua function or reference source shows
what a row would hold. `normalgroupquest.bss` is the quest list of the
quest widget's group quest line, a feature the live client keeps off; see
[Normal Group Quests](#normal-group-quests).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                      | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------------------------------- | ----- | -------------- | --------- |
| 1      | 1327 and later | `audiorenewal.bss`                        | 20    | 1 String Table | 4         |
| 1      | 1327 and later | `autochessnpccard.bss`                    | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `battleroyalehpbareffect.bss`             | 24    | 2 List Count   | 4         |
| 1      | 1950 and later | `beginnerroadmaplinkurldata.bss`          | 20    | 1 String Table | 4         |
| 1      | 1327 and later | `cashproduct_discountperiodcheck.bss`     | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `commonskill.bss`                         | 20    | 1 String Table | 4         |
| 1      | 1914 and later | `dropuiurlinfo.bss`                       | 20    | 1 String Table | 4         |
| 1      | 1790 and later | `enchantlightstone.bss`                   | 20    | 1 String Table | 4         |
| 1      | 805 and later  | `fishinginfo.bss`                         | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `instancefieldenteroption.bss`            | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `instancefieldmanagement.bss`             | 20    | 1 String Table | 4         |
| 1      | 1327 and later | `instancemission.bss`                     | 20    | 1 String Table | 4         |
| 1      | 805 and later  | `itembundle.bss`                          | 20    | 1 String Table | 4         |
| 1      | 1790 and later | `lightstoneenchantgroup.bss`              | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `naktype.bss`                             | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `normalgroupquest.bss`                    | 20    | 1 String Table | 4         |
| 1      | 1854 and later | `openuiwhennak.bss`                       | 20    | 1 String Table | 4         |
| 1      | 1327 and later | `preloadpcactioncharacter.bss`            | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `productiondatatable.bss`                 | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `productionspawndatatable.bss`            | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `shaauthority.bss`                        | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `shaauthoritytype.bss`                    | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `shadowarenaaccountreward.bss`            | 24    | -              | -         |
| 1      | 1774 and later | `shadowarenaautogrowth.bss`               | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `shadowarenadirectconsumeitem.bss`        | 20    | 1 String Table | 4         |
| 1      | 1327 and later | `shadowarenaitemcombinationindexlist.bss` | 20    | 1 String Table | 4         |
| 1      | 1340 and later | `shadowarenalist.bss`                     | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `shadowarenaprofileicon.bss`              | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `shadowarenateamkillcount.bss`            | 20    | 1 String Table | 4         |
| 1      | 1338 and later | `shadowarenatutorial.bss`                 | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `shadowarenatutorialquestno.bss`          | 24    | -              | -         |
| 1      | 1426 and later | `shadowarenauseitemdata.bss`              | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `siegeterritorypolicy.bss`                | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `siegeterritorypolicyleveltable.bss`      | 20    | 1 String Table | 4         |
| 1      | 1818 and later | `skillselectuiinfo.bss`                   | 20    | 1 String Table | 4         |
| 1      | 805 and later  | `spawngroup.bss`                          | 20    | 1 String Table | 4         |
| 1      | 2151 and later | `tempcashstaticstatus.bss`                | 20    | 1 String Table | 4         |

| Layout | File                                      | Known         | Unknown    |
| ------ | ----------------------------------------- | ------------- | ---------- |
| 1      | `audiorenewal.bss`                        | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `autochessnpccard.bss`                    | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `battleroyalehpbareffect.bss`             | 24 B (100.0%) | 0 B (0.0%) |
| 1      | `beginnerroadmaplinkurldata.bss`          | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `cashproduct_discountperiodcheck.bss`     | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `commonskill.bss`                         | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `dropuiurlinfo.bss`                       | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `enchantlightstone.bss`                   | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `fishinginfo.bss`                         | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `instancefieldenteroption.bss`            | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `instancefieldmanagement.bss`             | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `instancemission.bss`                     | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `itembundle.bss`                          | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `lightstoneenchantgroup.bss`              | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `naktype.bss`                             | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `normalgroupquest.bss`                    | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `openuiwhennak.bss`                       | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `preloadpcactioncharacter.bss`            | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `productiondatatable.bss`                 | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `productionspawndatatable.bss`            | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shaauthority.bss`                        | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shaauthoritytype.bss`                    | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenaaccountreward.bss`            | 24 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenaautogrowth.bss`               | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenadirectconsumeitem.bss`        | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenaitemcombinationindexlist.bss` | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenalist.bss`                     | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenaprofileicon.bss`              | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenateamkillcount.bss`            | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenatutorial.bss`                 | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenatutorialquestno.bss`          | 24 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenauseitemdata.bss`              | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `siegeterritorypolicy.bss`                | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `siegeterritorypolicyleveltable.bss`      | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `skillselectuiinfo.bss`                   | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `spawngroup.bss`                          | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `tempcashstaticstatus.bss`                | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `112c2d32eced`  |
| 3561   | Layout 1             | `112c2d32eced`  |
| 3537   | Layout 1             | `112c2d32eced`  |
| 3483   | Layout 1             | `112c2d32eced`  |
| 3482   | Layout 1             | `112c2d32eced`  |
| 3474   | Layout 1             | `112c2d32eced`  |
| 3473   | Layout 1             | `112c2d32eced`  |
| 3464   | Layout 1             | `112c2d32eced`  |
| 3458   | Layout 1             | `112c2d32eced`  |
| 3454   | Layout 1             | `112c2d32eced`  |
| 3444   | Layout 1             | `112c2d32eced`  |
| 3435   | Layout 1             | `112c2d32eced`  |
| 3426   | Layout 1             | `112c2d32eced`  |
| 3418   | Layout 1             | `112c2d32eced`  |
| 3412   | Layout 1             | `112c2d32eced`  |
| 3402   | Layout 1             | `112c2d32eced`  |
| 3396   | Layout 1             | `112c2d32eced`  |
| 3387   | Layout 1             | `112c2d32eced`  |
| 3381   | Layout 1             | `112c2d32eced`  |
| 3373   | Layout 1             | `112c2d32eced`  |
| 3364   | Layout 1             | `112c2d32eced`  |
| 3356   | Layout 1             | `112c2d32eced`  |
| 3349   | Layout 1             | `112c2d32eced`  |
| 3342   | Layout 1             | `112c2d32eced`  |
| 3335   | Layout 1             | `112c2d32eced`  |
| 3326   | Layout 1             | `112c2d32eced`  |
| 3321   | Layout 1             | `112c2d32eced`  |
| 3314   | Layout 1             | `112c2d32eced`  |
| 3303   | Layout 1             | `112c2d32eced`  |
| 3302   | Layout 1             | `112c2d32eced`  |
| 3293   | Layout 1             | `112c2d32eced`  |
| 3283   | Layout 1             | `112c2d32eced`  |
| 3275   | Layout 1             | `112c2d32eced`  |
| 3267   | Layout 1             | `112c2d32eced`  |
| 3258   | Layout 1             | `112c2d32eced`  |
| 3251   | Layout 1             | `112c2d32eced`  |
| 3242   | Layout 1             | `112c2d32eced`  |
| 3235   | Layout 1             | `112c2d32eced`  |
| 3229   | Layout 1             | `112c2d32eced`  |
| 3212   | Layout 1             | `112c2d32eced`  |
| 3203   | Layout 1             | `112c2d32eced`  |
| 3193   | Layout 1             | `112c2d32eced`  |
| 3186   | Layout 1             | `112c2d32eced`  |
| 3177   | Layout 1             | `112c2d32eced`  |
| 3169   | Layout 1             | `112c2d32eced`  |
| 3158   | Layout 1             | `112c2d32eced`  |
| 3151   | Layout 1             | `112c2d32eced`  |
| 3144   | Layout 1             | `112c2d32eced`  |
| 3133   | Layout 1             | `112c2d32eced`  |
| 3125   | Layout 1             | `112c2d32eced`  |
| 3118   | Layout 1             | `112c2d32eced`  |
| 3111   | Layout 1             | `112c2d32eced`  |
| 3103   | Layout 1             | `112c2d32eced`  |
| 3095   | Layout 1             | `112c2d32eced`  |
| 3086   | Layout 1             | `112c2d32eced`  |
| 3072   | Layout 1             | `112c2d32eced`  |
| 3062   | Layout 1             | `112c2d32eced`  |
| 3052   | Layout 1             | `112c2d32eced`  |
| 3045   | Layout 1             | `112c2d32eced`  |
| 3037   | Layout 1             | `112c2d32eced`  |
| 3030   | Layout 1             | `112c2d32eced`  |
| 3021   | Layout 1             | `112c2d32eced`  |
| 3012   | Layout 1             | `112c2d32eced`  |
| 3002   | Layout 1             | `112c2d32eced`  |
| 2995   | Layout 1             | `112c2d32eced`  |
| 2987   | Layout 1             | `112c2d32eced`  |
| 2978   | Layout 1             | `112c2d32eced`  |
| 2970   | Layout 1             | `112c2d32eced`  |
| 2959   | Layout 1             | `112c2d32eced`  |
| 2951   | Layout 1             | `112c2d32eced`  |
| 2942   | Layout 1             | `112c2d32eced`  |
| 2935   | Layout 1             | `112c2d32eced`  |
| 2932   | Layout 1             | `112c2d32eced`  |
| 2923   | Layout 1             | `112c2d32eced`  |
| 2919   | Layout 1             | `112c2d32eced`  |
| 2907   | Layout 1             | `112c2d32eced`  |
| 2900   | Layout 1             | `112c2d32eced`  |
| 2891   | Layout 1             | `112c2d32eced`  |
| 2882   | Layout 1             | `112c2d32eced`  |
| 2872   | Layout 1             | `112c2d32eced`  |
| 2863   | Layout 1             | `112c2d32eced`  |
| 2855   | Layout 1             | `112c2d32eced`  |
| 2849   | Layout 1             | `112c2d32eced`  |
| 2844   | Layout 1             | `112c2d32eced`  |
| 2834   | Layout 1             | `112c2d32eced`  |
| 2825   | Layout 1             | `112c2d32eced`  |
| 2819   | Layout 1             | `112c2d32eced`  |
| 2811   | Layout 1             | `112c2d32eced`  |
| 2803   | Layout 1             | `112c2d32eced`  |
| 2794   | Layout 1             | `112c2d32eced`  |
| 2783   | Layout 1             | `112c2d32eced`  |
| 2774   | Layout 1             | `112c2d32eced`  |
| 2765   | Layout 1             | `112c2d32eced`  |
| 2756   | Layout 1             | `112c2d32eced`  |
| 2750   | Layout 1             | `112c2d32eced`  |
| 2743   | Layout 1             | `112c2d32eced`  |
| 2736   | Layout 1             | `112c2d32eced`  |
| 2726   | Layout 1             | `112c2d32eced`  |
| 2717   | Layout 1             | `112c2d32eced`  |
| 2709   | Layout 1             | `112c2d32eced`  |
| 2703   | Layout 1             | `112c2d32eced`  |
| 2695   | Layout 1             | `112c2d32eced`  |
| 2684   | Layout 1             | `112c2d32eced`  |
| 2672   | Layout 1             | `112c2d32eced`  |
| 2665   | Layout 1             | `112c2d32eced`  |
| 2657   | Layout 1             | `112c2d32eced`  |
| 2649   | Layout 1             | `112c2d32eced`  |
| 2644   | Layout 1             | `112c2d32eced`  |
| 2637   | Layout 1             | `112c2d32eced`  |
| 2629   | Layout 1             | `112c2d32eced`  |
| 2619   | Layout 1             | `112c2d32eced`  |
| 2612   | Layout 1             | `112c2d32eced`  |
| 2606   | Layout 1             | `112c2d32eced`  |
| 2602   | Layout 1             | `112c2d32eced`  |
| 2601   | Layout 1             | `112c2d32eced`  |
| 2592   | Layout 1             | `112c2d32eced`  |
| 2583   | Layout 1             | `112c2d32eced`  |
| 2575   | Layout 1             | `112c2d32eced`  |
| 2567   | Layout 1             | `112c2d32eced`  |
| 2560   | Layout 1             | `112c2d32eced`  |
| 2553   | Layout 1             | `112c2d32eced`  |
| 2545   | Layout 1             | `112c2d32eced`  |
| 2538   | Layout 1             | `112c2d32eced`  |
| 2529   | Layout 1             | `112c2d32eced`  |
| 2519   | Layout 1             | `112c2d32eced`  |
| 2513   | Layout 1             | `112c2d32eced`  |
| 2510   | Layout 1             | `112c2d32eced`  |
| 2507   | Layout 1             | `112c2d32eced`  |
| 2503   | Layout 1             | `112c2d32eced`  |
| 2498   | Layout 1             | `112c2d32eced`  |
| 2492   | Layout 1             | `112c2d32eced`  |
| 2487   | Layout 1             | `112c2d32eced`  |
| 2480   | Layout 1             | `112c2d32eced`  |
| 2474   | Layout 1             | `112c2d32eced`  |
| 2468   | Layout 1             | `112c2d32eced`  |
| 2460   | Layout 1             | `112c2d32eced`  |
| 2453   | Layout 1             | `112c2d32eced`  |
| 2444   | Layout 1             | `112c2d32eced`  |
| 2438   | Layout 1             | `112c2d32eced`  |
| 2434   | Layout 1             | `112c2d32eced`  |
| 2429   | Layout 1             | `112c2d32eced`  |
| 2421   | Layout 1             | `112c2d32eced`  |
| 2414   | Layout 1             | `112c2d32eced`  |
| 2407   | Layout 1             | `112c2d32eced`  |
| 2401   | Layout 1             | `112c2d32eced`  |
| 2397   | Layout 1             | `112c2d32eced`  |
| 2393   | Layout 1             | `112c2d32eced`  |
| 2384   | Layout 1             | `112c2d32eced`  |
| 2378   | Layout 1             | `112c2d32eced`  |
| 2372   | Layout 1             | `112c2d32eced`  |
| 2358   | Layout 1             | `112c2d32eced`  |
| 2352   | Layout 1             | `112c2d32eced`  |
| 2347   | Layout 1             | `112c2d32eced`  |
| 2343   | Layout 1             | `112c2d32eced`  |
| 2335   | Layout 1             | `112c2d32eced`  |
| 2327   | Layout 1             | `112c2d32eced`  |
| 2324   | Layout 1             | `112c2d32eced`  |
| 2319   | Layout 1             | `112c2d32eced`  |
| 2313   | Layout 1             | `112c2d32eced`  |
| 2308   | Layout 1             | `112c2d32eced`  |
| 2302   | Layout 1             | `112c2d32eced`  |
| 2295   | Layout 1             | `112c2d32eced`  |
| 2290   | Layout 1             | `112c2d32eced`  |
| 2284   | Layout 1             | `112c2d32eced`  |
| 2276   | Layout 1             | `112c2d32eced`  |
| 2269   | Layout 1             | `112c2d32eced`  |
| 2259   | Layout 1             | `112c2d32eced`  |
| 2250   | Layout 1             | `112c2d32eced`  |
| 2243   | Layout 1             | `112c2d32eced`  |
| 2235   | Layout 1             | `112c2d32eced`  |
| 2229   | Layout 1             | `112c2d32eced`  |
| 2224   | Layout 1             | `112c2d32eced`  |
| 2218   | Layout 1             | `112c2d32eced`  |
| 2215   | Layout 1             | `112c2d32eced`  |
| 2207   | Layout 1             | `112c2d32eced`  |
| 2203   | Layout 1             | `112c2d32eced`  |
| 2196   | Layout 1             | `112c2d32eced`  |
| 2192   | Layout 1             | `112c2d32eced`  |
| 2189   | Layout 1             | `112c2d32eced`  |
| 2183   | Layout 1             | `112c2d32eced`  |
| 2179   | Layout 1             | `112c2d32eced`  |
| 2171   | Layout 1             | `112c2d32eced`  |
| 2163   | Layout 1             | `112c2d32eced`  |
| 2156   | Layout 1             | `112c2d32eced`  |
| 2151   | Layout 1             | `112c2d32eced`  |
| 2147   | Layout 1             | `112c2d32eced`  |
| 2142   | Layout 1             | `112c2d32eced`  |
| 2138   | Layout 1             | `112c2d32eced`  |
| 2134   | Layout 1             | `112c2d32eced`  |
| 2130   | Layout 1             | `112c2d32eced`  |
| 2122   | Layout 1             | `112c2d32eced`  |
| 2107   | Layout 1             | `112c2d32eced`  |
| 2098   | Layout 1             | `112c2d32eced`  |
| 2089   | Layout 1             | `112c2d32eced`  |
| 2081   | Layout 1             | `112c2d32eced`  |
| 2073   | Layout 1             | `112c2d32eced`  |
| 2067   | Layout 1             | `112c2d32eced`  |
| 2063   | Layout 1             | `112c2d32eced`  |
| 2059   | Layout 1             | `112c2d32eced`  |
| 2052   | Layout 1             | `112c2d32eced`  |
| 2044   | Layout 1             | `112c2d32eced`  |
| 2039   | Layout 1             | `112c2d32eced`  |
| 2032   | Layout 1             | `112c2d32eced`  |
| 2025   | Layout 1             | `112c2d32eced`  |
| 2011   | Layout 1             | `112c2d32eced`  |
| 2005   | Layout 1             | `112c2d32eced`  |
| 2000   | Layout 1             | `112c2d32eced`  |
| 1996   | Layout 1             | `112c2d32eced`  |
| 1991   | Layout 1             | `112c2d32eced`  |
| 1985   | Layout 1             | `112c2d32eced`  |
| 1980   | Layout 1             | `112c2d32eced`  |
| 1969   | Layout 1             | `112c2d32eced`  |
| 1964   | Layout 1             | `112c2d32eced`  |
| 1958   | Layout 1             | `112c2d32eced`  |
| 1950   | Layout 1             | `112c2d32eced`  |
| 1945   | Layout 1             | `112c2d32eced`  |
| 1937   | Layout 1             | `112c2d32eced`  |
| 1933   | Layout 1             | `112c2d32eced`  |
| 1927   | Layout 1             | `112c2d32eced`  |
| 1921   | Layout 1             | `112c2d32eced`  |
| 1914   | Layout 1             | `112c2d32eced`  |
| 1908   | Layout 1             | `112c2d32eced`  |
| 1897   | Layout 1             | `112c2d32eced`  |
| 1892   | Layout 1             | `112c2d32eced`  |
| 1886   | Layout 1             | `112c2d32eced`  |
| 1881   | Layout 1             | `112c2d32eced`  |
| 1871   | Layout 1             | `112c2d32eced`  |
| 1866   | Layout 1             | `112c2d32eced`  |
| 1862   | Layout 1             | `112c2d32eced`  |
| 1854   | Layout 1             | `112c2d32eced`  |
| 1846   | Layout 1             | `112c2d32eced`  |
| 1838   | Layout 1             | `112c2d32eced`  |
| 1832   | Layout 1             | `112c2d32eced`  |
| 1826   | Layout 1             | `112c2d32eced`  |
| 1822   | Layout 1             | `112c2d32eced`  |
| 1818   | Layout 1             | `112c2d32eced`  |
| 1804   | Layout 1             | `112c2d32eced`  |
| 1794   | Layout 1             | `112c2d32eced`  |
| 1790   | Layout 1             | `112c2d32eced`  |
| 1784   | Layout 1             | `112c2d32eced`  |
| 1774   | Layout 1             | `112c2d32eced`  |
| 1771   | No documented layout | `112c2d32eced`  |
| 1762   | No documented layout | `112c2d32eced`  |
| 1759   | No documented layout | `112c2d32eced`  |
| 1754   | No documented layout | `112c2d32eced`  |
| 1749   | No documented layout | `112c2d32eced`  |
| 1743   | No documented layout | `112c2d32eced`  |
| 1737   | No documented layout | `112c2d32eced`  |
| 1731   | No documented layout | `112c2d32eced`  |
| 1725   | No documented layout | `112c2d32eced`  |
| 1717   | No documented layout | `112c2d32eced`  |
| 1710   | No documented layout | `112c2d32eced`  |
| 1704   | No documented layout | `112c2d32eced`  |
| 1698   | No documented layout | `112c2d32eced`  |
| 1690   | No documented layout | `112c2d32eced`  |
| 1685   | No documented layout | `112c2d32eced`  |
| 1680   | No documented layout | `112c2d32eced`  |
| 1674   | No documented layout | `112c2d32eced`  |
| 1668   | No documented layout | `112c2d32eced`  |
| 1659   | No documented layout | `112c2d32eced`  |
| 1649   | No documented layout | `112c2d32eced`  |
| 1642   | No documented layout | `112c2d32eced`  |
| 1636   | No documented layout | `112c2d32eced`  |
| 1628   | No documented layout | `112c2d32eced`  |
| 1622   | No documented layout | `112c2d32eced`  |
| 1614   | No documented layout | `112c2d32eced`  |
| 1608   | No documented layout | `112c2d32eced`  |
| 1602   | No documented layout | `112c2d32eced`  |
| 1598   | No documented layout | `112c2d32eced`  |
| 1594   | No documented layout | `112c2d32eced`  |
| 1590   | No documented layout | `112c2d32eced`  |
| 1587   | No documented layout | `112c2d32eced`  |
| 1584   | No documented layout | `112c2d32eced`  |
| 1579   | No documented layout | `112c2d32eced`  |
| 1572   | No documented layout | `112c2d32eced`  |
| 1565   | No documented layout | `112c2d32eced`  |
| 1559   | No documented layout | `112c2d32eced`  |
| 1554   | No documented layout | `112c2d32eced`  |
| 1547   | No documented layout | `112c2d32eced`  |
| 1537   | No documented layout | `112c2d32eced`  |
| 1529   | No documented layout | `112c2d32eced`  |
| 1524   | No documented layout | `112c2d32eced`  |
| 1519   | No documented layout | `112c2d32eced`  |
| 1509   | No documented layout | `112c2d32eced`  |
| 1506   | No documented layout | `112c2d32eced`  |
| 1504   | No documented layout | `112c2d32eced`  |
| 1500   | No documented layout | `112c2d32eced`  |
| 1493   | No documented layout | `112c2d32eced`  |
| 1489   | No documented layout | `112c2d32eced`  |
| 1485   | No documented layout | `112c2d32eced`  |
| 1481   | No documented layout | `112c2d32eced`  |
| 1474   | No documented layout | `112c2d32eced`  |
| 1466   | No documented layout | `112c2d32eced`  |
| 1462   | No documented layout | `112c2d32eced`  |
| 1459   | No documented layout | `112c2d32eced`  |
| 1453   | No documented layout | `112c2d32eced`  |
| 1450   | Layout 1             | `112c2d32eced`  |
| 1445   | Layout 1             | `112c2d32eced`  |
| 1439   | Layout 1             | `112c2d32eced`  |
| 1433   | Layout 1             | `112c2d32eced`  |
| 1430   | Layout 1             | `112c2d32eced`  |
| 1426   | Layout 1             | `112c2d32eced`  |
| 1421   | Layout 1             | `112c2d32eced`  |
| 1417   | Layout 1             | `112c2d32eced`  |
| 1416   | Layout 1             | `112c2d32eced`  |
| 1409   | Layout 1             | `112c2d32eced`  |
| 1405   | Layout 1             | `112c2d32eced`  |
| 1401   | Layout 1             | `112c2d32eced`  |
| 1396   | Layout 1             | `112c2d32eced`  |
| 1391   | Layout 1             | `112c2d32eced`  |
| 1390   | Layout 1             | `112c2d32eced`  |
| 1386   | Layout 1             | `112c2d32eced`  |
| 1381   | Layout 1             | `112c2d32eced`  |
| 1379   | Layout 1             | `112c2d32eced`  |
| 1372   | Layout 1             | `112c2d32eced`  |
| 1366   | Layout 1             | `112c2d32eced`  |
| 1364   | Layout 1             | `112c2d32eced`  |
| 1363   | Layout 1             | `112c2d32eced`  |
| 1360   | Layout 1             | `112c2d32eced`  |
| 1358   | Layout 1             | `112c2d32eced`  |
| 1355   | Layout 1             | `112c2d32eced`  |
| 1351   | Layout 1             | `112c2d32eced`  |
| 1348   | Layout 1             | `112c2d32eced`  |
| 1346   | Layout 1             | `112c2d32eced`  |
| 1341   | Layout 1             | `112c2d32eced`  |
| 1340   | Layout 1             | `112c2d32eced`  |
| 1338   | Layout 1             | `112c2d32eced`  |
| 1335   | Layout 1             | `112c2d32eced`  |
| 1333   | Layout 1             | `112c2d32eced`  |
| 1329   | Layout 1             | `112c2d32eced`  |
| 1327   | Layout 1             | `112c2d32eced`  |
| 1324   | No documented layout | `112c2d32eced`  |
| 1321   | No documented layout | `112c2d32eced`  |
| 1319   | No documented layout | `112c2d32eced`  |
| 1318   | No documented layout | `112c2d32eced`  |
| 1316   | No documented layout | `112c2d32eced`  |
| 1313   | No documented layout | `112c2d32eced`  |
| 1311   | No documented layout | `112c2d32eced`  |
| 1309   | No documented layout | `112c2d32eced`  |
| 1304   | No documented layout | `112c2d32eced`  |
| 1292   | No documented layout | `112c2d32eced`  |
| 1286   | No documented layout | `112c2d32eced`  |
| 1280   | No documented layout | `112c2d32eced`  |
| 1276   | No documented layout | `112c2d32eced`  |
| 1267   | No documented layout | `112c2d32eced`  |
| 1261   | No documented layout | `112c2d32eced`  |
| 1256   | No documented layout | `112c2d32eced`  |
| 1250   | No documented layout | `112c2d32eced`  |
| 1246   | No documented layout | `112c2d32eced`  |
| 1239   | No documented layout | `112c2d32eced`  |
| 1230   | No documented layout | `112c2d32eced`  |
| 1226   | No documented layout | `112c2d32eced`  |
| 1220   | No documented layout | `112c2d32eced`  |
| 1217   | No documented layout | `112c2d32eced`  |
| 1211   | No documented layout | `112c2d32eced`  |
| 1210   | No documented layout | `112c2d32eced`  |
| 1208   | No documented layout | `112c2d32eced`  |
| 1203   | No documented layout | `112c2d32eced`  |
| 1197   | No documented layout | `112c2d32eced`  |
| 1194   | No documented layout | `112c2d32eced`  |
| 1192   | No documented layout | `112c2d32eced`  |
| 1187   | No documented layout | `112c2d32eced`  |
| 1183   | No documented layout | `112c2d32eced`  |
| 1177   | No documented layout | `112c2d32eced`  |
| 1173   | No documented layout | `112c2d32eced`  |
| 1167   | No documented layout | `112c2d32eced`  |
| 1164   | No documented layout | `112c2d32eced`  |
| 1156   | No documented layout | `112c2d32eced`  |
| 1149   | No documented layout | `112c2d32eced`  |
| 1144   | No documented layout | `112c2d32eced`  |
| 1137   | No documented layout | `112c2d32eced`  |
| 1132   | No documented layout | `112c2d32eced`  |
| 1127   | No documented layout | `112c2d32eced`  |
| 1122   | No documented layout | `112c2d32eced`  |
| 1118   | No documented layout | `112c2d32eced`  |
| 1114   | No documented layout | `112c2d32eced`  |
| 1109   | No documented layout | `112c2d32eced`  |
| 1102   | No documented layout | `112c2d32eced`  |
| 1096   | No documented layout | `112c2d32eced`  |
| 1088   | No documented layout | `112c2d32eced`  |
| 1081   | No documented layout | `112c2d32eced`  |
| 1076   | No documented layout | `112c2d32eced`  |
| 1069   | No documented layout | `112c2d32eced`  |
| 1064   | No documented layout | `112c2d32eced`  |
| 1058   | No documented layout | `112c2d32eced`  |
| 1051   | No documented layout | `112c2d32eced`  |
| 1044   | No documented layout | `112c2d32eced`  |
| 1036   | No documented layout | `112c2d32eced`  |
| 1026   | No documented layout | `112c2d32eced`  |
| 1016   | No documented layout | `112c2d32eced`  |
| 1009   | No documented layout | `112c2d32eced`  |
| 1005   | No documented layout | `112c2d32eced`  |
| 1000   | No documented layout | `112c2d32eced`  |
| 998    | No documented layout | `112c2d32eced`  |
| 990    | No documented layout | `112c2d32eced`  |
| 979    | No documented layout | `112c2d32eced`  |
| 972    | No documented layout | `112c2d32eced`  |
| 963    | No documented layout | `112c2d32eced`  |
| 955    | No documented layout | `112c2d32eced`  |
| 946    | No documented layout | `112c2d32eced`  |
| 938    | No documented layout | `112c2d32eced`  |
| 927    | No documented layout | `112c2d32eced`  |
| 911    | Layout 1             | `112c2d32eced`  |
| 904    | Layout 1             | `112c2d32eced`  |
| 899    | Layout 1             | `112c2d32eced`  |
| 894    | Layout 1             | `112c2d32eced`  |
| 885    | Layout 1             | `112c2d32eced`  |
| 879    | Layout 1             | `112c2d32eced`  |
| 872    | Layout 1             | `112c2d32eced`  |
| 864    | Layout 1             | `112c2d32eced`  |
| 855    | Layout 1             | `112c2d32eced`  |
| 853    | Layout 1             | `112c2d32eced`  |
| 845    | Layout 1             | `112c2d32eced`  |
| 837    | Layout 1             | `112c2d32eced`  |
| 829    | Layout 1             | `112c2d32eced`  |
| 822    | Layout 1             | `112c2d32eced`  |
| 814    | Layout 1             | `112c2d32eced`  |
| 805    | Layout 1             | `112c2d32eced`  |
| 794    | No documented layout | `112c2d32eced`  |
| 787    | No documented layout | `112c2d32eced`  |
| 780    | No documented layout | `112c2d32eced`  |
| 771    | No documented layout | `112c2d32eced`  |
| 760    | No documented layout | `112c2d32eced`  |
| 748    | No documented layout | `112c2d32eced`  |
| 741    | No documented layout | `112c2d32eced`  |
| 736    | No documented layout | `112c2d32eced`  |
| 731    | No documented layout | `112c2d32eced`  |
| 723    | No documented layout | `112c2d32eced`  |
| 711    | No documented layout | `112c2d32eced`  |
| 707    | No documented layout | `112c2d32eced`  |
| 697    | No documented layout | `112c2d32eced`  |
| 689    | No documented layout | `112c2d32eced`  |
| 683    | No documented layout | `112c2d32eced`  |
| 678    | No documented layout | `112c2d32eced`  |
| 670    | No documented layout | `112c2d32eced`  |
| 661    | No documented layout | `112c2d32eced`  |
| 656    | No documented layout | `112c2d32eced`  |
| 652    | No documented layout | `112c2d32eced`  |
| 643    | No documented layout | `112c2d32eced`  |
| 637    | No documented layout | `112c2d32eced`  |
| 630    | No documented layout | `112c2d32eced`  |
| 627    | No documented layout | `112c2d32eced`  |
| 621    | No documented layout | `112c2d32eced`  |
| 617    | No documented layout | `112c2d32eced`  |
| 615    | No documented layout | `112c2d32eced`  |
| 606    | No documented layout | `112c2d32eced`  |
| 599    | No documented layout | `112c2d32eced`  |
| 592    | No documented layout | `112c2d32eced`  |
| 586    | No documented layout | `112c2d32eced`  |
| 577    | No documented layout | `112c2d32eced`  |
| 569    | No documented layout | `112c2d32eced`  |
| 561    | No documented layout | `112c2d32eced`  |
| 554    | No documented layout | `112c2d32eced`  |
| 542    | No documented layout | `112c2d32eced`  |
| 532    | No documented layout | `112c2d32eced`  |
| 531    | No documented layout | `112c2d32eced`  |
| 526    | No documented layout | `112c2d32eced`  |
| 521    | No documented layout | `112c2d32eced`  |
| 517    | No documented layout | `112c2d32eced`  |
| 510    | No documented layout | `112c2d32eced`  |
| 508    | No documented layout | `112c2d32eced`  |
| 504    | No documented layout | `112c2d32eced`  |
| 497    | No documented layout | `112c2d32eced`  |
| 491    | No documented layout | `112c2d32eced`  |
| 485    | No documented layout | `112c2d32eced`  |
| 478    | No documented layout | `112c2d32eced`  |
| 472    | No documented layout | `112c2d32eced`  |
| 466    | No documented layout | `112c2d32eced`  |
| 457    | No documented layout | `112c2d32eced`  |
| 452    | No documented layout | `112c2d32eced`  |
| 449    | No documented layout | `112c2d32eced`  |
| 435    | No documented layout | `112c2d32eced`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

The PABR string table layout of `buffsimply.bss` (`_common/pabr_strings.py`)
with no rows. No record structure can be inferred because the files hold no
records.

| Offset              | Type         | Field        | Notes                                              |
| ------------------- | ------------ | ------------ | -------------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                       |
| `+0x04`             | u32          | count        | Number of records; `0` in every file               |
| `+0x08`             | String Table | string_table | See String Table                                   |
| `string_table+0x00` | u32          | table_start  | Offset of the string table; `0x08` in every file   |
| `string_table+0x04` | u32          | zero         | Always 0                                           |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                |
| ------- | ------------------ | ------------ | -------------------- |
| `+0x00` | u32                | string_count | `0` in every file    |
| `+0x04` | pstr[string_count] | strings      | Empty                |

### `shadowarenaaccountreward.bss`

Two counted lists, both empty: 24 bytes.

| Offset     | Type    | Field        | Notes                               |
| ---------- | ------- | ------------ | ----------------------------------- |
| `+0x00`    | char[4] | magic        | ASCII `PABR`                        |
| `+0x04`    | u32     | count_04     | `0` in every file                   |
| `+0x08`    | u32     | count_08     | `0` in every file                   |
| `EOF-0x0C` | u32     | string_count | `0`, a string table with no strings |
| `EOF-0x08` | u32     | table_start  | Offset of `string_count`            |
| `EOF-0x04` | u32     | zero         | Always 0                            |

### `shadowarenatutorialquestno.bss`

One u64 count: 24 bytes.

| Offset     | Type    | Field        | Notes                               |
| ---------- | ------- | ------------ | ----------------------------------- |
| `+0x00`    | char[4] | magic        | ASCII `PABR`                        |
| `+0x04`    | u64     | count        | `0` in every file                   |
| `EOF-0x0C` | u32     | string_count | `0`, a string table with no strings |
| `EOF-0x08` | u32     | table_start  | Offset of `string_count`            |
| `EOF-0x04` | u32     | zero         | Always 0                            |

### `battleroyalehpbareffect.bss`

One count on clients 1636 to 1659 (20 bytes), two on clients 1668 to 2538
(24 bytes), one for damage and one for healing.

| Offset     | Type                   | Field        | Notes                               |
| ---------- | ---------------------- | ------------ | ----------------------------------- |
| `+0x00`    | char[4]                | magic        | ASCII `PABR`                        |
| `+0x04`    | List Count[..table_start] | list_counts  | See List Count                      |
| `EOF-0x0C` | u32                    | string_count | `0`, a string table with no strings |
| `EOF-0x08` | u32                    | table_start  | Offset of `string_count`            |
| `EOF-0x04` | u32                    | zero         | Always 0                            |

### List Count (4 bytes)

| Offset  | Type | Field | Notes             |
| ------- | ---- | ----- | ----------------- |
| `+0x00` | u32  | count | `0` in every file |

## Normal Group Quests

The client Lua on client 3474 reads `normalgroupquest.bss` through four
functions, all behind one switch: `global_contentsoptions.luac` sets
`_ContentsGroup_NormalGroupQuest = ToClient_IsContentsGroupOpen("1684")`,
and contents group `1684` is closed on client 3474
([`contentsgroupoptionstaticstatusmanager.bss`](contentsgroupoptionstaticstatusmanager_bss.md)).
The two quest widgets, `panel_widget_checkedquest.luac` and
`panel_widget_questlist_abyssone.luac`, use them the same way:

| Lua function                                 | Use in the quest widget                                                                                       |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `ToClient_GetNormalGroupQuestCount(group, quest)` | Quest count of the quest's group; the first recent quest with a count other than `0` becomes the group quest |
| `ToClient_GetNormalGroupQuestIndex(group, quest)` | The quest's position in its group, from `0`; shown as `index + 1` of the count                           |
| `ToClient_GetNormalGroupName(group, quest)`  | The group name in the `LUA_GROUPQUEST_WORDS_TITLE` line (`group_quest_name`, `group_quest_now`, `group_quest_total`) |
| `ToClient_GetGroupQuestInfo(group, quest)`   | On `FromClient_ClearNormalGroupQuestInformation`, the next quest of the group; `(0, 0)` ends the line         |

While a group quest is set, the widget shows the next quest under
`ToClient_GetGroupQuestTitle(group, quest)` as acceptable and hides it again
on `FromClient_AcceptNormalGroupQuestInformation` for that quest.

On client 1784 the source sheet and the struct name agree with that:

- The `New_Group_Quest` sheet of the version 1784 server workbook
  `DataSheet_QuestRecommendationTable.xlsm` has the columns `QuestGroupKey`,
  `GroupName`, `QuestGroup`, `QuestID` and `ContentsGroupKey`, the note
  columns `#~Title` and `#^E_Merge Index`, and no rows. The same sheet in
  its `DataSheets.bexcel` holds the five compiled columns and 0 rows, and
  its compiled `binary/normalgroupquest.bss` is the 20 bytes above. The
  loader's file list names the workbook, which also holds the sheets
  `NewQuest_Table`, `MainQuest_Table`, `RecommendationQuest_Table` and
  `RepetitionQuest_Table`.
- The decompiled version 1784 server code of that build has four load errors for
  `NormalGroupQuestStaticStatus`: quest `(%#, %#)` has no group name, has a
  wrong key, has a wrong `QuestNo(%#, %#)`, and has no data. A row so holds a
  group name and a quest number `(group, quest)`.
- The list of string sheet names in the same server code puts
  `NormalGroupQuestName` between `YachtDiceHandRank` and `SeasonPassQuickQuest`,
  then `SiegeBuildKit` and `YachtGameBoardString`. On client 3474 LOC type 105
  holds the Yar! hand names (`Straight Shot`, `Double Trouble`), 108 the
  Conquest War object descriptions and 109 the Yar! mode descriptions, which
  puts `NormalGroupQuestName` at type 106. The English LOC on client 3474 has no
  type 106 entry.

## Notes

- Raw bytes of every file of the first list on client 3474, and of every file
  marked empty on clients 1784 and 1485: `50 41 42 52 00 00 00 00 00 00 00 00
  08 00 00 00 00 00 00 00`.
- The list comes from a scan of every `.bss` under `gamecommondata/binary/`
  on client 3474 for files of at most 40 bytes. The spawn grid files under
  `mapdata_*/spawnplacementfieldgrid/` are left out.
- `naktype.bss` has these 20 bytes on client 3474 and holds records on an
  older client (empty on client 1784, 455 bytes and count 4 on client
  1485). The handler reads the live empty layout and rejects the older
  file. Its record layout waits for multi-version support. Three more,
  empty on client 3474 and with rows on client 1784, have their own docs:
  [cashproductcachedata](cashproductcachedata_bss.md) (11,517 rows),
  [equipitemchanage](equipitemchanage_bss.md) (37 rows) and
  [charactertrigger](charactertrigger_bss.md) (9 rows).
- Two 20-byte PABR files are not empty tables: `cashproduct_newbieproduct.bss`
  holds `0x18CAD` at `+0x04` and `petfeedcount.bss` holds `10` there, each
  with no row bytes before the string table, so the u32 is a single value.
  They have their own docs,
  [cashproduct_newbieproduct](cashproduct_newbieproduct_bss.md) and
  [petfeedcount](petfeedcount_bss.md).
- Neither Lightstone file is in the client 1784 archive. The 2016 PDB, the
  version 1784 server datasheets, `.xlsm` workbooks, compiled `binary/`
  folder and code hold no table, file, struct or loader with `LightStone` in
  its name. That `ContentsGroupOption` sheet has no key between `1795` and
  `2000`, so contents group `1801` (below) is newer than client 1784 too.
- The installed `BlackDesert64.exe` (client 3473) holds neither Lightstone
  file name as ASCII or UTF-16 text, so it does not show the loader or its
  struct.
- The client Lua on client 3473 (3,073 `.luac` files) names neither
  Lightstone file. `global_contentsoptions.luac` sets
  `_ContentsGroup_EnchantLightStone = ToClient_IsContentsGroupOpen("1801")`,
  and no other Lua file reads `_ContentsGroup_EnchantLightStone`. The
  Lightstone bag (`_ContentsGroup_LightStoneBag`, contents group `1815`) and
  the set lookups (`ToClient_getLightStoneSet`, read from
  [`lightstoneset.bss`](lightstoneset_bss.md)) are separate features.
- The 2016 PDB has no `NormalGroupQuest` type.
- calpheonlabs lists `normalgroupquest.bss` with a decoder but no field
  ledger, so it gives no layout to compare.
- One handler class (`EmptyTableHandler`, `_common/empty_table.py`) with the
  PABR reader in `_bss/empty_tables/parser.py` previews every file in
  `_bss/empty_tables/tables.py`. A file that declares a record or a string, or
  holds any byte other than `0` after its count, raises an error, so a client
  that fills one of these tables shows up as a parse error and in the tests.
- The two lists of `battleroyalehpbareffect.bss` are the damage and the heal
  effects of the `HPBarHitEffect_SHA_Table` sheet of the version 1784 server
  datasheets. Checked in the game code of client 1784, a row of both is a u8
  `HPType`, a u32 `HPRate` and two string indexes, `EffectFileName` and
  `EffectFileName2`.
- Checked in the game code of client 1784, the first list of
  `shadowarenaaccountreward.bss` has rows of a u32, two i64 and a u32, the
  second rows of a u32, an i64 and a u32.
- The zero-count `.dbss` tables have their own doc:
  [empty](../dbss/empty_dbss.md).

## Open Questions

### Record Layout

`naktype.bss`, `productiondatatable.bss` and `preloadpcactioncharacter.bss`
(112 bytes on client 1118) have records on an older client, the other files on
none checked. Only the rows of `productiondatatable.bss` are known, see
[below](#productiondatatablebss-records). When a client ships `count > 0`, the
file moves to its own doc and handler, with rows starting at `+0x08` and
ending at `table_start`. For `normalgroupquest.bss` the five compiled
`New_Group_Quest` columns are the lead (`QuestGroupKey`, `GroupName`,
`QuestGroup`, `QuestID`, `ContentsGroupKey`); their types and order in the
file are unknown. Whether the group names come from LOC type 106 keyed by
`QuestGroupKey`, as the group names of the four quest lists of
[`newquest.bss`](newquest_bss.md) come from their own LOC types, is open too.

### productiondatatable.bss Records

Clients 1559 to 1622 have records (146 bytes on client 1559, 476 on client
1622), clients 1628 to 1897 none. The sheet is `Directing_Upgrade` of the
version 1784 server datasheets. The handler rejects these files.

Every row starts with the name, `0x66` bytes of UTF-16. The bytes after the end
of the name are uninitialised. After it:

- Clients 1602 to 1622 have u16 `ProductionNo`, u16 `ProductionGroupNo`, f32[3]
  `EnterPos`, f32 `Radius`, u8 `CheckOnce`, u8 `PlayType` and f32[3]
  `EndMovePosition`, then zeros. A row has 140 bytes on client 1602, 148 on 1608
  and 152 on 1614 and 1622.
- Clients 1559 to 1594 have u32 `ProductionGroupNo`, a u32 `0`, f32[3] `EnterPos`
  and f32 `Radius`, and from client 1565 on one more u8 `1`. A row has 126 bytes
  on client 1559 and 127 from 1565 on.

The values equal the rows `Kzarka`, `CalpheonStart` and `CalpheonEnd` of the
cutscene workbook in the version 1784 server datasheets. Which columns the zeros
at the end of the longer rows are is open.

Client 1784 has no row, but its game code reads this order:

| Type      | Column                                                       | Notes                                                 |
| --------- | ------------------------------------------------------------ | ----------------------------------------------------- |
| u8[0x66]  | `ProductionName`                                             | UTF-16                                                |
| u16, u16  | `ProductionNo`, `ProductionGroupNo`                          |                                                       |
| f32[3]    | `EnterPos`                                                   |                                                       |
| f32       | `Radius`                                                     |                                                       |
| u8        | `CheckOnce`                                                  |                                                       |
| u8        | `ProductionType`                                             |                                                       |
| u8        | `PlayType`                                                   | `0` single, group: `1` enter, `2` progress, `3` leave |
| f32[3]    | `EndMovePosition`                                            |                                                       |
| f32       | `EndRotate`                                                  | Radians, degrees in the sheet                         |
| u8        | -                                                            | `1` when `EndRotate` is given                         |
| u32       | `EndGroupCamera`                                             |                                                       |
| u32       | `Skipkey`                                                    |                                                       |
| u32       | `ScriptKey`                                                  |                                                       |
| u16, u16  | `QuestGroupNo`, `QuestID`                                    |                                                       |
| str       | `MovieUrl`                                                   |                                                       |
| u32       | `SetAction`                                                  | Hash of the text                                      |
| u16       | `RegionKey`                                                  |                                                       |
| 5 strings | `StartCondition`, `ReadyExecute`, `StartExecute`, `PlayingExecute`, `EndExecute` | UTF-16                                                |

### Contents Group 1801

The Lua defines `_ContentsGroup_EnchantLightStone` for contents group `1801`
but never reads it. Whether that group gates whatever reads these two tables
is unknown.
