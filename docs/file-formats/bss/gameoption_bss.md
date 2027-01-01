# `gameoption.bss` Format

## Purpose

The client's copy of the game option values in one PABR record. The record
holds the option sheets one after another: the `BattleOption` columns in the
head, then the stat bonus sheets, the `ServantOption`, `MovementVerifyOption`
and `EtcOption` columns, the class and stat sheets, `GuildOption`,
`LocalMarketPrice` and `ItemMarket`, a row of short tables, the
`LocalizingOption` columns with the contents group lists in the middle of
them, and at the end the later columns of `EtcOption`, `GuildOption` and
`BattleOption` between more short tables. Clients 1685 to 1980 and 3464 and
later are read to the last byte, with a few unknown fields left. On clients
2384 to 3454 the record is read up to the `MovementVerifyOption` columns (see
Runs Past the Head and Open Questions).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes   | Records                                                                                                                                                                                                                                                                                                                                                                                                                                           | Row bytes |
| ------ | -------------- | ---------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- |
| 26     | 3569 and later | `gameoption.bss` | 124,509 | 12 Int Float Pair, 18 Market Category, 235 Choice List, 2 Siege Nation, 510 Enchant Fail Count, 20 Enchant Fail Stack, 6 Prison Buff, 2 Item Count, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 18 Extraction, 58 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 14 Key List, 2 Incentive Tax, 11 Horse Race Reward, 222 Character Group, 3 Title Key List, 7 Tool Item, 14 Siege Day                  | 16        |
| 25     | 3561           | `gameoption.bss` | 124,525 | 12 Int Float Pair, 18 Market Category, 235 Choice List, 14 Siege Day, 2 Siege Nation, 510 Enchant Fail Count, 20 Enchant Fail Stack, 6 Prison Buff, 2 Item Count, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 18 Extraction, 58 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 14 Key List, 2 Incentive Tax, 11 Horse Race Reward, 222 Character Group, 3 Title Key List, 7 Tool Item                  | 16        |
| 24     | 3537           | `gameoption.bss` | 123,987 | 12 Int Float Pair, 18 Market Category, 235 Choice List, 14 Siege Day, 2 Siege Nation, 510 Enchant Fail Count, 20 Enchant Fail Stack, 6 Prison Buff, 2 Item Count, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 18 Extraction, 58 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 14 Key List, 2 Incentive Tax, 11 Horse Race Reward, 218 Character Group, 3 Title Key List, 7 Tool Item                  | 16        |
| 23     | 3464 to 3483   | `gameoption.bss` | 123,989 | 12 Int Float Pair, 18 Market Category, 235 Choice List, 14 Siege Day, 2 Siege Nation, 510 Enchant Fail Count, 20 Enchant Fail Stack, 6 Prison Buff, 2 Item Count, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 18 Extraction, 58 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 14 Key List, 2 Incentive Tax, 11 Horse Race Reward, 212 Character Group, 3 Title Key List, 7 Tool Item                  | 16        |
| 22     | 3435 to 3454   | `gameoption.bss` | 124,109 | 1 Servant Option, 1 Movement Verify Option, 1 String Table                                                                                                                                                                                                                                                                                                                                                                                        | 430       |
| 21     | 3002           | `gameoption.bss` | 241,041 | 1 Stat Bonuses, 1 Servant Option, 1 Movement Verify Option, 1 String Table                                                                                                                                                                                                                                                                                                                                                                        | 56,000    |
| 20     | 2736           | `gameoption.bss` | 343,627 | 1 Stat Bonuses, 1 Servant Option, 1 Movement Verify Option, 1 String Table                                                                                                                                                                                                                                                                                                                                                                        | 56,000    |
| 19     | 2414           | `gameoption.bss` | 340,961 | 1 Stat Bonuses, 1 Servant Option, 1 Movement Verify Option, 1 String Table                                                                                                                                                                                                                                                                                                                                                                        | 56,000    |
| 18     | 1980           | `gameoption.bss` | 331,133 | 18 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,649 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 35 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 148 Character Group, 3 Title Key List | 16        |
| 17     | 1958 to 1969   | `gameoption.bss` | 331,042 | 18 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,648 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 35 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 147 Character Group, 3 Title Key List | 16        |
| 16     | 1950           | `gameoption.bss` | 330,663 | 18 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,639 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 35 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 147 Character Group, 3 Title Key List | 16        |
| 15     | 1945           | `gameoption.bss` | 331,491 | 18 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,638 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 147 Character Group, 3 Title Key List | 16        |
| 14     | 1908 to 1937   | `gameoption.bss` | 331,368 | 18 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,633 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 147 Character Group, 3 Title Key List | 16        |
| 13     | 1881 to 1897   | `gameoption.bss` | 330,963 | 18 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,617 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 147 Character Group, 3 Title Key List | 16        |
| 12     | 1854 to 1871   | `gameoption.bss` | 330,542 | 18 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,600 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 147 Character Group, 3 Title Key List | 16        |
| 11     | 1826 to 1846   | `gameoption.bss` | 330,230 | 18 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,592 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 147 Character Group, 3 Title Key List | 16        |
| 10     | 1804 to 1822   | `gameoption.bss` | 329,869 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,579 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 144 Character Group, 3 Title Key List | 16        |
| 9      | 1794           | `gameoption.bss` | 329,574 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,566 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 143 Character Group, 3 Title Key List | 16        |
| 8      | 1784 to 1790   | `gameoption.bss` | 329,532 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,564 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 143 Character Group, 3 Title Key List | 16        |
| 7      | 1774           | `gameoption.bss` | 329,363 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,557 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 143 Character Group, 3 Title Key List | 16        |
| 6      | 1759 to 1771   | `gameoption.bss` | 329,217 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,553 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 143 Character Group, 3 Title Key List | 16        |
| 5      | 1754           | `gameoption.bss` | 328,879 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,539 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 143 Character Group, 3 Title Key List | 16        |
| 4      | 1749           | `gameoption.bss` | 328,693 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,531 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 143 Character Group, 3 Title Key List | 16        |
| 3      | 1717 to 1743   | `gameoption.bss` | 328,551 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,525 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 143 Character Group, 3 Title Key List | 16        |
| 2      | 1710           | `gameoption.bss` | 327,257 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,509 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 56 Character Group, 3 Title Key List  | 16        |
| 1      | 1685 to 1704   | `gameoption.bss` | 326,822 | 17 Market Category, 54 Extract List, 10 Party Monster Stat, 160 Choice List, 14 Siege Day, 2 Siege Nation, 500 Enchant Fail Count, 10 Enchant Fail Stack, 11 Item Count, 5 Prison Buff, 1,506 Contents Group, 3 Box Key, 3 Contribution Benefit, 100 Auto Level Up, 7 Extraction, 90 Point Reward, 2,001 Auto Skill Point Up, 2 Fairy Debuff Item, 20 Fairy Lantern, 2 Incentive Tax, 11 Horse Race Reward, 56 Character Group, 3 Title Key List  | 16        |

| Layout | File             | Known              | Unknown           |
| ------ | ---------------- | ------------------ | ----------------- |
| 26     | `gameoption.bss` | 107,363 B (86.2%)  | 17,146 B (13.8%)  |
| 25     | `gameoption.bss` | 107,379 B (86.2%)  | 17,146 B (13.8%)  |
| 24     | `gameoption.bss` | 106,853 B (86.2%)  | 17,134 B (13.8%)  |
| 23     | `gameoption.bss` | 106,855 B (86.2%)  | 17,134 B (13.8%)  |
| 22     | `gameoption.bss` | 34,233 B (27.6%)   | 89,876 B (72.4%)  |
| 21     | `gameoption.bss` | 119,746 B (49.7%)  | 121,295 B (50.3%) |
| 20     | `gameoption.bss` | 82,006 B (23.9%)   | 261,621 B (76.1%) |
| 19     | `gameoption.bss` | 80,659 B (23.7%)   | 260,302 B (76.3%) |
| 18     | `gameoption.bss` | 331,008 B (100.0%) | 125 B (0.0%)      |
| 17     | `gameoption.bss` | 330,921 B (100.0%) | 121 B (0.0%)      |
| 16     | `gameoption.bss` | 330,542 B (100.0%) | 121 B (0.0%)      |
| 15     | `gameoption.bss` | 331,370 B (100.0%) | 121 B (0.0%)      |
| 14     | `gameoption.bss` | 331,247 B (100.0%) | 121 B (0.0%)      |
| 13     | `gameoption.bss` | 330,842 B (100.0%) | 121 B (0.0%)      |
| 12     | `gameoption.bss` | 330,421 B (100.0%) | 121 B (0.0%)      |
| 11     | `gameoption.bss` | 330,109 B (100.0%) | 121 B (0.0%)      |
| 10     | `gameoption.bss` | 329,748 B (100.0%) | 121 B (0.0%)      |
| 9      | `gameoption.bss` | 329,453 B (100.0%) | 121 B (0.0%)      |
| 8      | `gameoption.bss` | 329,411 B (100.0%) | 121 B (0.0%)      |
| 7      | `gameoption.bss` | 329,242 B (100.0%) | 121 B (0.0%)      |
| 6      | `gameoption.bss` | 329,096 B (100.0%) | 121 B (0.0%)      |
| 5      | `gameoption.bss` | 328,758 B (100.0%) | 121 B (0.0%)      |
| 4      | `gameoption.bss` | 328,572 B (100.0%) | 121 B (0.0%)      |
| 3      | `gameoption.bss` | 328,430 B (100.0%) | 121 B (0.0%)      |
| 2      | `gameoption.bss` | 327,136 B (100.0%) | 121 B (0.0%)      |
| 1      | `gameoption.bss` | 326,701 B (100.0%) | 121 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 26            | `134420ec51b1`  |
| 3561   | Layout 25            | `134420ec51b1`  |
| 3537   | Layout 24            | `134420ec51b1`  |
| 3483   | Layout 23            | `134420ec51b1`  |
| 3482   | Layout 23            | `134420ec51b1`  |
| 3474   | Layout 23            | `134420ec51b1`  |
| 3473   | Layout 23            | `134420ec51b1`  |
| 3464   | Layout 23            | `134420ec51b1`  |
| 3458   | No documented layout | `134420ec51b1`  |
| 3454   | Layout 22            | `134420ec51b1`  |
| 3444   | Layout 22            | `134420ec51b1`  |
| 3435   | Layout 22            | `134420ec51b1`  |
| 3426   | No documented layout | `134420ec51b1`  |
| 3418   | No documented layout | `134420ec51b1`  |
| 3412   | No documented layout | `134420ec51b1`  |
| 3402   | No documented layout | `134420ec51b1`  |
| 3396   | No documented layout | `134420ec51b1`  |
| 3387   | No documented layout | `134420ec51b1`  |
| 3381   | No documented layout | `134420ec51b1`  |
| 3373   | No documented layout | `134420ec51b1`  |
| 3364   | No documented layout | `134420ec51b1`  |
| 3356   | No documented layout | `134420ec51b1`  |
| 3349   | No documented layout | `134420ec51b1`  |
| 3342   | No documented layout | `134420ec51b1`  |
| 3335   | No documented layout | `134420ec51b1`  |
| 3326   | No documented layout | `134420ec51b1`  |
| 3321   | No documented layout | `134420ec51b1`  |
| 3314   | No documented layout | `134420ec51b1`  |
| 3303   | No documented layout | `134420ec51b1`  |
| 3302   | No documented layout | `134420ec51b1`  |
| 3293   | No documented layout | `134420ec51b1`  |
| 3283   | No documented layout | `134420ec51b1`  |
| 3275   | No documented layout | `134420ec51b1`  |
| 3267   | No documented layout | `134420ec51b1`  |
| 3258   | No documented layout | `134420ec51b1`  |
| 3251   | No documented layout | `134420ec51b1`  |
| 3242   | No documented layout | `134420ec51b1`  |
| 3235   | No documented layout | `134420ec51b1`  |
| 3229   | No documented layout | `134420ec51b1`  |
| 3212   | No documented layout | `134420ec51b1`  |
| 3203   | No documented layout | `134420ec51b1`  |
| 3193   | No documented layout | `134420ec51b1`  |
| 3186   | No documented layout | `134420ec51b1`  |
| 3177   | No documented layout | `134420ec51b1`  |
| 3169   | No documented layout | `134420ec51b1`  |
| 3158   | No documented layout | `134420ec51b1`  |
| 3151   | No documented layout | `134420ec51b1`  |
| 3144   | No documented layout | `134420ec51b1`  |
| 3133   | No documented layout | `134420ec51b1`  |
| 3125   | No documented layout | `134420ec51b1`  |
| 3118   | No documented layout | `134420ec51b1`  |
| 3111   | No documented layout | `134420ec51b1`  |
| 3103   | No documented layout | `134420ec51b1`  |
| 3095   | No documented layout | `134420ec51b1`  |
| 3086   | No documented layout | `134420ec51b1`  |
| 3072   | No documented layout | `134420ec51b1`  |
| 3062   | No documented layout | `134420ec51b1`  |
| 3052   | No documented layout | `134420ec51b1`  |
| 3045   | No documented layout | `134420ec51b1`  |
| 3037   | No documented layout | `134420ec51b1`  |
| 3030   | No documented layout | `134420ec51b1`  |
| 3021   | No documented layout | `134420ec51b1`  |
| 3012   | No documented layout | `134420ec51b1`  |
| 3002   | Layout 21            | `134420ec51b1`  |
| 2995   | No documented layout | `134420ec51b1`  |
| 2987   | No documented layout | `134420ec51b1`  |
| 2978   | No documented layout | `134420ec51b1`  |
| 2970   | No documented layout | `134420ec51b1`  |
| 2959   | No documented layout | `134420ec51b1`  |
| 2951   | No documented layout | `134420ec51b1`  |
| 2942   | No documented layout | `134420ec51b1`  |
| 2935   | No documented layout | `134420ec51b1`  |
| 2932   | No documented layout | `134420ec51b1`  |
| 2923   | No documented layout | `134420ec51b1`  |
| 2919   | No documented layout | `134420ec51b1`  |
| 2907   | No documented layout | `134420ec51b1`  |
| 2900   | No documented layout | `134420ec51b1`  |
| 2891   | No documented layout | `134420ec51b1`  |
| 2882   | No documented layout | `134420ec51b1`  |
| 2872   | No documented layout | `134420ec51b1`  |
| 2863   | No documented layout | `134420ec51b1`  |
| 2855   | No documented layout | `134420ec51b1`  |
| 2849   | No documented layout | `134420ec51b1`  |
| 2844   | No documented layout | `134420ec51b1`  |
| 2834   | No documented layout | `134420ec51b1`  |
| 2825   | No documented layout | `134420ec51b1`  |
| 2819   | No documented layout | `134420ec51b1`  |
| 2811   | No documented layout | `134420ec51b1`  |
| 2803   | No documented layout | `134420ec51b1`  |
| 2794   | No documented layout | `134420ec51b1`  |
| 2783   | No documented layout | `134420ec51b1`  |
| 2774   | No documented layout | `134420ec51b1`  |
| 2765   | No documented layout | `134420ec51b1`  |
| 2756   | No documented layout | `134420ec51b1`  |
| 2750   | No documented layout | `134420ec51b1`  |
| 2743   | No documented layout | `134420ec51b1`  |
| 2736   | Layout 20            | `134420ec51b1`  |
| 2726   | No documented layout | `134420ec51b1`  |
| 2717   | No documented layout | `134420ec51b1`  |
| 2709   | No documented layout | `134420ec51b1`  |
| 2703   | No documented layout | `134420ec51b1`  |
| 2695   | No documented layout | `134420ec51b1`  |
| 2684   | No documented layout | `134420ec51b1`  |
| 2672   | No documented layout | `134420ec51b1`  |
| 2665   | No documented layout | `134420ec51b1`  |
| 2657   | No documented layout | `134420ec51b1`  |
| 2649   | No documented layout | `134420ec51b1`  |
| 2644   | No documented layout | `134420ec51b1`  |
| 2637   | No documented layout | `134420ec51b1`  |
| 2629   | No documented layout | `134420ec51b1`  |
| 2619   | No documented layout | `134420ec51b1`  |
| 2612   | No documented layout | `134420ec51b1`  |
| 2606   | No documented layout | `134420ec51b1`  |
| 2602   | No documented layout | `134420ec51b1`  |
| 2601   | No documented layout | `134420ec51b1`  |
| 2592   | No documented layout | `134420ec51b1`  |
| 2583   | No documented layout | `134420ec51b1`  |
| 2575   | No documented layout | `134420ec51b1`  |
| 2567   | No documented layout | `134420ec51b1`  |
| 2560   | No documented layout | `134420ec51b1`  |
| 2553   | No documented layout | `134420ec51b1`  |
| 2545   | No documented layout | `134420ec51b1`  |
| 2538   | No documented layout | `134420ec51b1`  |
| 2529   | No documented layout | `134420ec51b1`  |
| 2519   | No documented layout | `134420ec51b1`  |
| 2513   | No documented layout | `134420ec51b1`  |
| 2510   | No documented layout | `134420ec51b1`  |
| 2507   | No documented layout | `134420ec51b1`  |
| 2503   | No documented layout | `134420ec51b1`  |
| 2498   | No documented layout | `134420ec51b1`  |
| 2492   | No documented layout | `134420ec51b1`  |
| 2487   | No documented layout | `134420ec51b1`  |
| 2480   | No documented layout | `134420ec51b1`  |
| 2474   | No documented layout | `134420ec51b1`  |
| 2468   | No documented layout | `134420ec51b1`  |
| 2460   | No documented layout | `134420ec51b1`  |
| 2453   | No documented layout | `134420ec51b1`  |
| 2444   | No documented layout | `134420ec51b1`  |
| 2438   | No documented layout | `134420ec51b1`  |
| 2434   | No documented layout | `134420ec51b1`  |
| 2429   | No documented layout | `134420ec51b1`  |
| 2421   | No documented layout | `134420ec51b1`  |
| 2414   | Layout 19            | `134420ec51b1`  |
| 2407   | No documented layout | `134420ec51b1`  |
| 2401   | No documented layout | `134420ec51b1`  |
| 2397   | No documented layout | `134420ec51b1`  |
| 2393   | No documented layout | `134420ec51b1`  |
| 2384   | No documented layout | `134420ec51b1`  |
| 2378   | No documented layout | `134420ec51b1`  |
| 2372   | No documented layout | `134420ec51b1`  |
| 2358   | No documented layout | `134420ec51b1`  |
| 2352   | No documented layout | `134420ec51b1`  |
| 2347   | No documented layout | `134420ec51b1`  |
| 2343   | No documented layout | `134420ec51b1`  |
| 2335   | No documented layout | `134420ec51b1`  |
| 2327   | No documented layout | `134420ec51b1`  |
| 2324   | No documented layout | `134420ec51b1`  |
| 2319   | No documented layout | `134420ec51b1`  |
| 2313   | No documented layout | `134420ec51b1`  |
| 2308   | No documented layout | `134420ec51b1`  |
| 2302   | No documented layout | `134420ec51b1`  |
| 2295   | No documented layout | `134420ec51b1`  |
| 2290   | No documented layout | `134420ec51b1`  |
| 2284   | No documented layout | `134420ec51b1`  |
| 2276   | No documented layout | `134420ec51b1`  |
| 2269   | No documented layout | `134420ec51b1`  |
| 2259   | No documented layout | `134420ec51b1`  |
| 2250   | No documented layout | `134420ec51b1`  |
| 2243   | No documented layout | `134420ec51b1`  |
| 2235   | No documented layout | `134420ec51b1`  |
| 2229   | No documented layout | `134420ec51b1`  |
| 2224   | No documented layout | `134420ec51b1`  |
| 2218   | No documented layout | `134420ec51b1`  |
| 2215   | No documented layout | `134420ec51b1`  |
| 2207   | No documented layout | `134420ec51b1`  |
| 2203   | No documented layout | `134420ec51b1`  |
| 2196   | No documented layout | `134420ec51b1`  |
| 2192   | No documented layout | `134420ec51b1`  |
| 2189   | No documented layout | `134420ec51b1`  |
| 2183   | No documented layout | `134420ec51b1`  |
| 2179   | No documented layout | `134420ec51b1`  |
| 2171   | No documented layout | `134420ec51b1`  |
| 2163   | No documented layout | `134420ec51b1`  |
| 2156   | No documented layout | `134420ec51b1`  |
| 2151   | No documented layout | `134420ec51b1`  |
| 2147   | No documented layout | `134420ec51b1`  |
| 2142   | No documented layout | `134420ec51b1`  |
| 2138   | No documented layout | `134420ec51b1`  |
| 2134   | No documented layout | `134420ec51b1`  |
| 2130   | No documented layout | `134420ec51b1`  |
| 2122   | No documented layout | `134420ec51b1`  |
| 2107   | No documented layout | `134420ec51b1`  |
| 2098   | No documented layout | `134420ec51b1`  |
| 2089   | No documented layout | `134420ec51b1`  |
| 2081   | No documented layout | `134420ec51b1`  |
| 2073   | No documented layout | `134420ec51b1`  |
| 2067   | No documented layout | `134420ec51b1`  |
| 2063   | No documented layout | `134420ec51b1`  |
| 2059   | No documented layout | `134420ec51b1`  |
| 2052   | No documented layout | `134420ec51b1`  |
| 2044   | No documented layout | `134420ec51b1`  |
| 2039   | No documented layout | `134420ec51b1`  |
| 2032   | No documented layout | `134420ec51b1`  |
| 2025   | No documented layout | `134420ec51b1`  |
| 2011   | No documented layout | `134420ec51b1`  |
| 2005   | No documented layout | `134420ec51b1`  |
| 2000   | No documented layout | `134420ec51b1`  |
| 1996   | No documented layout | `134420ec51b1`  |
| 1991   | No documented layout | `134420ec51b1`  |
| 1985   | No documented layout | `134420ec51b1`  |
| 1980   | Layout 18            | `134420ec51b1`  |
| 1969   | Layout 17            | `134420ec51b1`  |
| 1964   | Layout 17            | `134420ec51b1`  |
| 1958   | Layout 17            | `134420ec51b1`  |
| 1950   | Layout 16            | `134420ec51b1`  |
| 1945   | Layout 15            | `134420ec51b1`  |
| 1937   | Layout 14            | `134420ec51b1`  |
| 1933   | Layout 14            | `134420ec51b1`  |
| 1927   | Layout 14            | `134420ec51b1`  |
| 1921   | Layout 14            | `134420ec51b1`  |
| 1914   | Layout 14            | `134420ec51b1`  |
| 1908   | Layout 14            | `134420ec51b1`  |
| 1897   | Layout 13            | `134420ec51b1`  |
| 1892   | Layout 13            | `134420ec51b1`  |
| 1886   | Layout 13            | `134420ec51b1`  |
| 1881   | Layout 13            | `134420ec51b1`  |
| 1871   | Layout 12            | `134420ec51b1`  |
| 1866   | Layout 12            | `134420ec51b1`  |
| 1862   | Layout 12            | `134420ec51b1`  |
| 1854   | Layout 12            | `134420ec51b1`  |
| 1846   | Layout 11            | `134420ec51b1`  |
| 1838   | Layout 11            | `134420ec51b1`  |
| 1832   | Layout 11            | `134420ec51b1`  |
| 1826   | Layout 11            | `134420ec51b1`  |
| 1822   | Layout 10            | `134420ec51b1`  |
| 1818   | Layout 10            | `134420ec51b1`  |
| 1804   | Layout 10            | `134420ec51b1`  |
| 1794   | Layout 9             | `134420ec51b1`  |
| 1790   | Layout 8             | `134420ec51b1`  |
| 1784   | Layout 8             | `134420ec51b1`  |
| 1774   | Layout 7             | `134420ec51b1`  |
| 1771   | Layout 6             | `134420ec51b1`  |
| 1762   | Layout 6             | `134420ec51b1`  |
| 1759   | Layout 6             | `134420ec51b1`  |
| 1754   | Layout 5             | `134420ec51b1`  |
| 1749   | Layout 4             | `134420ec51b1`  |
| 1743   | Layout 3             | `134420ec51b1`  |
| 1737   | Layout 3             | `134420ec51b1`  |
| 1731   | Layout 3             | `134420ec51b1`  |
| 1725   | Layout 3             | `134420ec51b1`  |
| 1717   | Layout 3             | `134420ec51b1`  |
| 1710   | Layout 2             | `134420ec51b1`  |
| 1704   | Layout 1             | `134420ec51b1`  |
| 1698   | Layout 1             | `134420ec51b1`  |
| 1690   | Layout 1             | `134420ec51b1`  |
| 1685   | Layout 1             | `134420ec51b1`  |
| 1680   | No documented layout | `134420ec51b1`  |
| 1674   | No documented layout | `134420ec51b1`  |
| 1668   | No documented layout | `134420ec51b1`  |
| 1659   | No documented layout | `134420ec51b1`  |
| 1649   | No documented layout | `134420ec51b1`  |
| 1642   | No documented layout | `134420ec51b1`  |
| 1636   | No documented layout | `134420ec51b1`  |
| 1628   | No documented layout | `134420ec51b1`  |
| 1622   | No documented layout | `134420ec51b1`  |
| 1614   | No documented layout | `134420ec51b1`  |
| 1608   | No documented layout | `134420ec51b1`  |
| 1602   | No documented layout | `134420ec51b1`  |
| 1598   | No documented layout | `134420ec51b1`  |
| 1594   | No documented layout | `134420ec51b1`  |
| 1590   | No documented layout | `134420ec51b1`  |
| 1587   | No documented layout | `134420ec51b1`  |
| 1584   | No documented layout | `134420ec51b1`  |
| 1579   | No documented layout | `134420ec51b1`  |
| 1572   | No documented layout | `134420ec51b1`  |
| 1565   | No documented layout | `134420ec51b1`  |
| 1559   | No documented layout | `134420ec51b1`  |
| 1554   | No documented layout | `134420ec51b1`  |
| 1547   | No documented layout | `134420ec51b1`  |
| 1537   | No documented layout | `134420ec51b1`  |
| 1529   | No documented layout | `134420ec51b1`  |
| 1524   | No documented layout | `134420ec51b1`  |
| 1519   | No documented layout | `134420ec51b1`  |
| 1509   | No documented layout | `134420ec51b1`  |
| 1506   | No documented layout | `134420ec51b1`  |
| 1504   | No documented layout | `134420ec51b1`  |
| 1500   | No documented layout | `134420ec51b1`  |
| 1493   | No documented layout | `134420ec51b1`  |
| 1489   | No documented layout | `134420ec51b1`  |
| 1485   | No documented layout | `134420ec51b1`  |
| 1481   | No documented layout | `134420ec51b1`  |
| 1474   | No documented layout | `134420ec51b1`  |
| 1466   | No documented layout | `134420ec51b1`  |
| 1462   | No documented layout | `134420ec51b1`  |
| 1459   | No documented layout | `134420ec51b1`  |
| 1453   | No documented layout | `134420ec51b1`  |
| 1450   | No documented layout | `134420ec51b1`  |
| 1445   | No documented layout | `134420ec51b1`  |
| 1439   | No documented layout | `134420ec51b1`  |
| 1433   | No documented layout | `134420ec51b1`  |
| 1430   | No documented layout | `134420ec51b1`  |
| 1426   | No documented layout | `134420ec51b1`  |
| 1421   | No documented layout | `134420ec51b1`  |
| 1417   | No documented layout | `134420ec51b1`  |
| 1416   | No documented layout | `134420ec51b1`  |
| 1409   | No documented layout | `134420ec51b1`  |
| 1405   | No documented layout | `134420ec51b1`  |
| 1401   | No documented layout | `134420ec51b1`  |
| 1396   | No documented layout | `134420ec51b1`  |
| 1391   | No documented layout | `134420ec51b1`  |
| 1390   | No documented layout | `134420ec51b1`  |
| 1386   | No documented layout | `134420ec51b1`  |
| 1381   | No documented layout | `134420ec51b1`  |
| 1379   | No documented layout | `134420ec51b1`  |
| 1372   | No documented layout | `134420ec51b1`  |
| 1366   | No documented layout | `134420ec51b1`  |
| 1364   | No documented layout | `134420ec51b1`  |
| 1363   | No documented layout | `134420ec51b1`  |
| 1360   | No documented layout | `134420ec51b1`  |
| 1358   | No documented layout | `134420ec51b1`  |
| 1355   | No documented layout | `134420ec51b1`  |
| 1351   | No documented layout | `134420ec51b1`  |
| 1348   | No documented layout | `134420ec51b1`  |
| 1346   | No documented layout | `134420ec51b1`  |
| 1341   | No documented layout | `134420ec51b1`  |
| 1340   | No documented layout | `134420ec51b1`  |
| 1338   | No documented layout | `134420ec51b1`  |
| 1335   | No documented layout | `134420ec51b1`  |
| 1333   | No documented layout | `134420ec51b1`  |
| 1329   | No documented layout | `134420ec51b1`  |
| 1327   | No documented layout | `134420ec51b1`  |
| 1324   | No documented layout | `134420ec51b1`  |
| 1321   | No documented layout | `134420ec51b1`  |
| 1319   | No documented layout | `134420ec51b1`  |
| 1318   | No documented layout | `134420ec51b1`  |
| 1316   | No documented layout | `134420ec51b1`  |
| 1313   | No documented layout | `134420ec51b1`  |
| 1311   | No documented layout | `134420ec51b1`  |
| 1309   | No documented layout | `134420ec51b1`  |
| 1304   | No documented layout | `134420ec51b1`  |
| 1292   | No documented layout | `134420ec51b1`  |
| 1286   | No documented layout | `134420ec51b1`  |
| 1280   | No documented layout | `134420ec51b1`  |
| 1276   | No documented layout | `134420ec51b1`  |
| 1267   | No documented layout | `134420ec51b1`  |
| 1261   | No documented layout | `134420ec51b1`  |
| 1256   | No documented layout | `134420ec51b1`  |
| 1250   | No documented layout | `134420ec51b1`  |
| 1246   | No documented layout | `134420ec51b1`  |
| 1239   | No documented layout | `134420ec51b1`  |
| 1230   | No documented layout | `134420ec51b1`  |
| 1226   | No documented layout | `134420ec51b1`  |
| 1220   | No documented layout | `134420ec51b1`  |
| 1217   | No documented layout | `134420ec51b1`  |
| 1211   | No documented layout | `134420ec51b1`  |
| 1210   | No documented layout | `134420ec51b1`  |
| 1208   | No documented layout | `134420ec51b1`  |
| 1203   | No documented layout | `134420ec51b1`  |
| 1197   | No documented layout | `134420ec51b1`  |
| 1194   | No documented layout | `134420ec51b1`  |
| 1192   | No documented layout | `134420ec51b1`  |
| 1187   | No documented layout | `134420ec51b1`  |
| 1183   | No documented layout | `134420ec51b1`  |
| 1177   | No documented layout | `134420ec51b1`  |
| 1173   | No documented layout | `134420ec51b1`  |
| 1167   | No documented layout | `134420ec51b1`  |
| 1164   | No documented layout | `134420ec51b1`  |
| 1156   | No documented layout | `134420ec51b1`  |
| 1149   | No documented layout | `134420ec51b1`  |
| 1144   | No documented layout | `134420ec51b1`  |
| 1137   | No documented layout | `134420ec51b1`  |
| 1132   | No documented layout | `134420ec51b1`  |
| 1127   | No documented layout | `134420ec51b1`  |
| 1122   | No documented layout | `134420ec51b1`  |
| 1118   | No documented layout | `134420ec51b1`  |
| 1114   | No documented layout | `134420ec51b1`  |
| 1109   | No documented layout | `134420ec51b1`  |
| 1102   | No documented layout | `134420ec51b1`  |
| 1096   | No documented layout | `134420ec51b1`  |
| 1088   | No documented layout | `134420ec51b1`  |
| 1081   | No documented layout | `134420ec51b1`  |
| 1076   | No documented layout | `134420ec51b1`  |
| 1069   | No documented layout | `134420ec51b1`  |
| 1064   | No documented layout | `134420ec51b1`  |
| 1058   | No documented layout | `134420ec51b1`  |
| 1051   | No documented layout | `134420ec51b1`  |
| 1044   | No documented layout | `134420ec51b1`  |
| 1036   | No documented layout | `134420ec51b1`  |
| 1026   | No documented layout | `134420ec51b1`  |
| 1016   | No documented layout | `134420ec51b1`  |
| 1009   | No documented layout | `134420ec51b1`  |
| 1005   | No documented layout | `134420ec51b1`  |
| 1000   | No documented layout | `134420ec51b1`  |
| 998    | No documented layout | `134420ec51b1`  |
| 990    | No documented layout | `134420ec51b1`  |
| 979    | No documented layout | `134420ec51b1`  |
| 972    | No documented layout | `134420ec51b1`  |
| 963    | No documented layout | `134420ec51b1`  |
| 955    | No documented layout | `134420ec51b1`  |
| 946    | No documented layout | `134420ec51b1`  |
| 938    | No documented layout | `134420ec51b1`  |
| 927    | No documented layout | `134420ec51b1`  |
| 911    | No documented layout | `134420ec51b1`  |
| 904    | No documented layout | `134420ec51b1`  |
| 899    | No documented layout | `134420ec51b1`  |
| 894    | No documented layout | `134420ec51b1`  |
| 885    | No documented layout | `134420ec51b1`  |
| 879    | No documented layout | `134420ec51b1`  |
| 872    | No documented layout | `134420ec51b1`  |
| 864    | No documented layout | `134420ec51b1`  |
| 855    | No documented layout | `134420ec51b1`  |
| 853    | No documented layout | `134420ec51b1`  |
| 845    | No documented layout | `134420ec51b1`  |
| 837    | No documented layout | `134420ec51b1`  |
| 829    | No documented layout | `134420ec51b1`  |
| 822    | No documented layout | `134420ec51b1`  |
| 814    | No documented layout | `134420ec51b1`  |
| 805    | No documented layout | `134420ec51b1`  |
| 794    | No documented layout | `134420ec51b1`  |
| 787    | No documented layout | `134420ec51b1`  |
| 780    | No documented layout | `134420ec51b1`  |
| 771    | No documented layout | `134420ec51b1`  |
| 760    | No documented layout | `134420ec51b1`  |
| 748    | No documented layout | `134420ec51b1`  |
| 741    | No documented layout | `134420ec51b1`  |
| 736    | No documented layout | `134420ec51b1`  |
| 731    | No documented layout | `134420ec51b1`  |
| 723    | No documented layout | `134420ec51b1`  |
| 711    | No documented layout | `134420ec51b1`  |
| 707    | No documented layout | `134420ec51b1`  |
| 697    | No documented layout | `134420ec51b1`  |
| 689    | No documented layout | `134420ec51b1`  |
| 683    | No documented layout | `134420ec51b1`  |
| 678    | No documented layout | `134420ec51b1`  |
| 670    | No documented layout | `134420ec51b1`  |
| 661    | No documented layout | `134420ec51b1`  |
| 656    | No documented layout | `134420ec51b1`  |
| 652    | No documented layout | `134420ec51b1`  |
| 643    | No documented layout | `134420ec51b1`  |
| 637    | No documented layout | `134420ec51b1`  |
| 630    | No documented layout | `134420ec51b1`  |
| 627    | No documented layout | `134420ec51b1`  |
| 621    | No documented layout | `134420ec51b1`  |
| 617    | No documented layout | `134420ec51b1`  |
| 615    | No documented layout | `134420ec51b1`  |
| 606    | No documented layout | `134420ec51b1`  |
| 599    | No documented layout | `134420ec51b1`  |
| 592    | No documented layout | `134420ec51b1`  |
| 586    | No documented layout | `134420ec51b1`  |
| 577    | No documented layout | `134420ec51b1`  |
| 569    | No documented layout | `134420ec51b1`  |
| 561    | No documented layout | `134420ec51b1`  |
| 554    | No documented layout | `134420ec51b1`  |
| 542    | No documented layout | `134420ec51b1`  |
| 532    | No documented layout | `134420ec51b1`  |
| 531    | No documented layout | `134420ec51b1`  |
| 526    | No documented layout | `134420ec51b1`  |
| 521    | No documented layout | `134420ec51b1`  |
| 517    | No documented layout | `134420ec51b1`  |
| 510    | No documented layout | `134420ec51b1`  |
| 508    | No documented layout | `134420ec51b1`  |
| 504    | No documented layout | `134420ec51b1`  |
| 497    | No documented layout | `134420ec51b1`  |
| 491    | No documented layout | `134420ec51b1`  |
| 485    | No documented layout | `134420ec51b1`  |
| 478    | No documented layout | `134420ec51b1`  |
| 472    | No documented layout | `134420ec51b1`  |
| 466    | No documented layout | `134420ec51b1`  |
| 457    | No documented layout | `134420ec51b1`  |
| 452    | No documented layout | `134420ec51b1`  |
| 449    | No documented layout | `134420ec51b1`  |
| 435    | No documented layout | `134420ec51b1`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 26

Client 3569 took the item of the Mythical horse exchange out of the Servant
Option, `fantasy_upgrade_need_item_key` and `fantasy_upgrade_item_max_count`, and
the i32 `fantasy_upgrade_max_success_rate`. See Field Names for where the item
went.

### File Layout

| Offset                    | Type                   | Field                                     | Notes                                                   |
| ------------------------- | ---------------------- | ----------------------------------------- | ------------------------------------------------------- |
| `+0x00`                   | char[4]                | magic                                     | ASCII `PABR`                                            |
| `+0x04`                   | bytes[36]              | unknown_04                                | All `0` on client 3482. See Open Questions              |
| `+0x28`                   | i64                    | inn_rental_time                           | `216000` on client 3482: the sheet's `3600` times 60    |
| `+0x30`                   | i16                    | inn_room_service_time                     | `1` on client 3482                                      |
| `+0x32`                   | bytes[10]              | unknown_32                                | All `0` on client 3482. See Open Questions              |
| `+0x3C`                   | u32                    | summon_monster_count_limit                | `10` on client 3482                                     |
| `+0x40`                   | f32                    | max_decreasable_hp_by_damage_rate_module  | `2000` on client 3482                                   |
| `+0x44`                   | i32                    | max_decreasable_mp_by_damage_rate_module  | `1500` on client 3482                                   |
| `+0x48`                   | i32                    | monster_power_in_night                    | `0` on client 3561                                      |
| `+0x4C`                   | i32                    | monster_experience_in_night               | `1500000` on client 3561                                |
| `+0x50`                   | i32                    | monster_drop_rate_in_night                | `100000` on client 3561                                 |
| `+0x54`                   | u8                     | use_channel_instance                      | `0` on client 3561                                      |
| `+0x55`                   | u64                    | saving_buff_time                          | `10000` on client 3482                                  |
| `+0x5D`                   | u64                    | saving_cool_time                          | `60000` on client 3482                                  |
| `+0x65`                   | i64                    | trade_summary_interval                    | `0` on client 3561                                      |
| `+0x6D`                   | i32                    | collect_spawn_percent_in_server_beginning | `0` on client 3561                                      |
| `+0x71`                   | i64                    | collect_awake_delay                       | `0` on client 3561                                      |
| `+0x79`                   | i32                    | collect_spawn_percent_for_delay           | `0` on client 3561                                      |
| `+0x7D`                   | u8                     | authentic_password_limit                  | `3` on client 3482                                      |
| `+0x7E`                   | u8                     | password_length_min                       | `6` on client 3482                                      |
| `+0x7F`                   | u8                     | password_length_max                       | `12` on client 3482                                     |
| `+0x80`                   | u32                    | revival_product_no                        | `5017` on client 3482                                   |
| `+0x84`                   | u64                    | rescue_cool_time                          | `1800000` on client 3482                                |
| `+0x8C`                   | u32                    | final_level_up_condition_ref              | Index into `strings`, string `0` (`"0"`) on client 3482 |
| `+0x90`                   | u64                    | mail_remain_time                          | `864000` on client 3482                                 |
| `+0x98`                   | u64                    | unknown_98                                | `259200` on client 3482. See Open Questions             |
| `+0xA0`                   | i64                    | reset_awakening_need_exp                  | `31000000` on client 3482                               |
| `+0xA8`                   | u8                     | expired_tent_check_day                    | `28` on client 3482, `14` on client 3283                |
| `+0xA9`                   | i32                    | random_pv_rate                            | `0` on client 3561                                      |
| `+0xAD`                   | i32                    | pvp_pv_rate                               | `0` on client 3561                                      |
| `+0xB1`                   | i32                    | pvp_dv_rate_for_test_server               | `0` on client 3561                                      |
| `+0xB5`                   | i32                    | pvp_class_balance_rate                    | `0` on client 3561                                      |
| `+0xB9`                   | i32                    | random_add_damage_rate                    | `0` on client 3561                                      |
| `+0xBD`                   | i32                    | attack_to_servant_rate                    | `100000` on client 3482                                 |
| `+0xC1`                   | u32                    | re_awakening_item_key                     | Item key, `44195` (Memory Fragment) on client 3482      |
| `+0xC5`                   | f32[2000]              | reboot_bonus_dd_from_stat                 | By AP, `0` to `347` on client 3561                      |
| `+0x2005`                 | f32[2000]              | reboot_bonus_mon_dd_from_stat             | By AP against monsters, `0` to `2328` on client 3561    |
| `+0x3F45`                 | f32[2000]              | reboot_bonus_pv_from_stat                 | By DP, `0` to `154` on client 3561                      |
| `+0x5E85`                 | f32[2000]              | unknown_5e85                              | All `0` on client 3561. See Open Questions              |
| `+0x7DC5`                 | f32[2000]              | unknown_7dc5                              | All `0` on client 3561. See Open Questions              |
| `+0x9D05`                 | i32[2000]              | reboot_bonus_damage_resistance            | By DP, in millionths, `0` to `300000` on client 3561    |
| `+0xBC45`                 | Unknown Lists          | unknown_lists                             | See Unknown Lists                                       |
| `unknown_lists+0x00`      | Servant Option         | servant_option                            | See Servant Option                                      |
| `servant_option+0x00`     | Movement Verify Option | movement_verify_option                    | See Movement Verify Option                              |
| `servant_option+0x72`     | Etc Option             | etc_option                                | See Etc Option                                          |
| `etc_option+0x00`         | Translate Stat         | translate_stat                            | See Translate Stat                                      |
| `etc_option+0xAF0`        | Guild Option           | guild_option                              | See Guild Option                                        |
| `guild_option+0x00`       | Local Market Price     | local_market_price                        | See Local Market Price                                  |
| `local_market_price+0x00` | Item Market            | item_market                               | See Item Market                                         |
| `local_market_price+0x53` | Balance Lists          | balance_lists                             | See Balance Lists                                       |
| `balance_lists+0x00`      | Rate Options           | rate_options                              | See Rate Options                                        |
| `balance_lists+0x90`      | Localizing Option      | localizing_option                         | See Localizing Option                                   |
| `localizing_option+0x00`  | Service Options        | service_options                           | See Service Options                                     |
| `service_options+0x00`    | Class Options          | class_options                             | See Class Options                                       |
| `class_options+0x00`      | Penalty Lists          | penalty_lists                             | See Penalty Lists                                       |
| `penalty_lists+0x00`      | Guild Duel             | guild_duel                                | See Guild Duel                                          |
| `guild_duel+0x00`         | Special Character      | special_character                         | See Special Character                                   |
| `special_character+0x00`  | Drop Buffs             | drop_buffs                                | See Drop Buffs                                          |
| `drop_buffs+0x00`         | Siege Options          | siege_options                             | See Siege Options                                       |
| `siege_options+0x00`      | Arena                  | arena                                     | See Arena                                               |
| `arena+0x00`              | Horse Race             | horse_race                                | See Horse Race                                          |
| `horse_race+0x00`         | Character Groups       | character_groups                          | See Character Groups                                    |
| `character_groups+0x00`   | Guide Quests           | guide_quests                              | See Guide Quests                                        |
| `guide_quests+0x00`       | Item Lists             | item_lists                                | See Item Lists                                          |
| `item_lists+0x00`         | Record End             | record_end                                | See Record End                                          |
| `record_end+0x00`         | String Table           | string_table                              | See String Table                                        |
| `EOF-0x08`                | u32                    | table_start                               | Offset of the string table                              |
| `EOF-0x04`                | u32                    | zero                                      | Always `0`                                              |

### Unknown Lists (variable: 20 bytes + entries)

| Offset                  | Type                          | Field               | Notes                                                                    |
| ----------------------- | ----------------------------- | ------------------- | ------------------------------------------------------------------------ |
| `+0x00`                 | u32                           | unknown_00          | Number of `unknown_04`, `6` on client 3482                               |
| `+0x04`                 | Int Float Pair[unknown_00]    | unknown_04          | `(70, 3), (71, 6), (72, 9), (73, 12), (74, 15), (75, 18)` on client 3482 |
| `unknown_04+0x00`       | u32                           | unknown_04_00       | Number of `unknown_04_04`, `6` on client 3482                            |
| `unknown_04+0x04`       | Int Float Pair[unknown_04_00] | unknown_04_04       | `(70, 3), (71, 6), (72, 9), (73, 12), (74, 15), (75, 18)` on client 3482 |
| `unknown_04_04+0x00`    | u32                           | unknown_04_04_00    | Number of `unknown_04_04_04`, `4` on client 3482                         |
| `unknown_04_04+0x04`    | f32[unknown_04_04_00]         | unknown_04_04_04    | `9, 6, 3, 0` on client 3482                                              |
| `unknown_04_04_04+0x00` | i32                           | unknown_04_04_04_00 | `-3` on client 3482                                                      |
| `unknown_04_04_04+0x04` | i32                           | unknown_04_04_04_04 | `0` on client 3482                                                       |

### Int Float Pair (8 bytes)

| Offset  | Type | Field      | Notes                                      |
| ------- | ---- | ---------- | ------------------------------------------ |
| `+0x00` | u32  | unknown_00 | `70` to `75` on client 3482                |
| `+0x04` | f32  | unknown_04 | `3` to `18` in steps of `3` on client 3482 |

### Servant Option (variable: 334 bytes + revive costs)

| Offset              | Type                   | Field                                               | Notes                                                                                |
| ------------------- | ---------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`             | u64                    | mating_time                                         | `8640` on client 3482, the sheet's `8640000` divided by 1000                         |
| `+0x08`             | u64                    | mating_regist_time                                  | `43200000` on client 3482                                                            |
| `+0x10`             | i32                    | taming_rate                                         | `300000` on client 3482                                                              |
| `+0x14`             | i32                    | taming_value                                        | `1000000` on client 3482, `200000` on client 1784                                    |
| `+0x18`             | u32                    | elephant_taming_item_key                            | Item key, `54019` ([Guild] Desert Peanut) on client 3482                             |
| `+0x1C`             | i32                    | elephant_taming_value                               | `100000` on client 3482                                                              |
| `+0x20`             | i32                    | elephant_taming_rate                                | `50000` on client 3482                                                               |
| `+0x24`             | i32                    | elephant_taming_fail_rate                           | `150000` on client 3482                                                              |
| `+0x28`             | i32                    | taming_max_level                                    | `20` on client 3482, `10` on client 1784                                             |
| `+0x2C`             | u64                    | market_regist_time                                  | `0` on client 3482                                                                   |
| `+0x34`             | i64                    | vehicle_seal_cost                                   | `1000` on client 3482                                                                |
| `+0x3C`             | i64                    | vehicle_recovery_cost                               | `500` on client 3482                                                                 |
| `+0x44`             | i32                    | vehicle_mating_mp                                   | `1000000` on client 3482                                                             |
| `+0x48`             | i64                    | vehicle_sell_cost                                   | `20` on client 3482                                                                  |
| `+0x50`             | i64                    | vehicle_emission_experience                         | `255` on client 3482                                                                 |
| `+0x58`             | i16                    | stable_slot_limit                                   | `3` on client 3482                                                                   |
| `+0x5A`             | i32                    | discount_percent_for_servant_mating_place           | `700000` on client 3482                                                              |
| `+0x5E`             | i32                    | discount_percent_for_servant_imprint                | `300000` on client 3482                                                              |
| `+0x62`             | i64                    | taming_life_experience                              | `15300` on client 3482                                                               |
| `+0x6A`             | i64                    | vehicle_level_up_life_experience                    | `17` on client 3482                                                                  |
| `+0x72`             | i64                    | register_delay_from_mating                          | `0` on client 3482                                                                   |
| `+0x7A`             | i64                    | register_delay_from_market                          | `0` on client 3482                                                                   |
| `+0x82`             | i64                    | vehicle_self_mating_price                           | `35000` on client 3482                                                               |
| `+0x8A`             | f32                    | vehicle_add_exp_by_training                         | `1.5` on client 3482                                                                 |
| `+0x8E`             | i32                    | vehicle_add_taming_by_training                      | `3000` on client 3482                                                                |
| `+0x92`             | i32                    | vehicle_learn_skill_add_rate_from_imprint           | `100000` on client 3482                                                              |
| `+0x96`             | f32                    | vehicle_seal_distance                               | `3000` on client 3482                                                                |
| `+0x9A`             | f32                    | idle_vehicle_seal_distance                          | `4000` on client 3482                                                                |
| `+0x9E`             | i64                    | idle_vehicle_seal_time                              | `3600` on client 3482, `7200` on client 1784                                         |
| `+0xA6`             | i32                    | vehicle_decrease_cost_by_mating_count               | `250000` on client 3482                                                              |
| `+0xAA`             | i32                    | vehicle_decrease_cost_by_mating_clear               | `150000` on client 3482                                                              |
| `+0xAE`             | i32                    | vehicle_decrease_cost_by_dead_clear                 | `50000` on client 3482                                                               |
| `+0xB2`             | i32                    | vehicle_learn_skill_by_level                        | `0` on client 3482, `50000` on client 1784                                           |
| `+0xB6`             | i32                    | vehicle_skill_change_value                          | `250000` on client 3482                                                              |
| `+0xBA`             | i32                    | vehicle_min_price                                   | `0` on client 3482                                                                   |
| `+0xBE`             | i32                    | vehicle_max_price                                   | `0` on client 3482                                                                   |
| `+0xC2`             | i32                    | vehicle_change_form_with_skill_rate                 | `300000` on client 3482                                                              |
| `+0xC6`             | i64                    | vehicle_change_form_with_skill_vary_experience      | `200000` on client 3482                                                              |
| `+0xCE`             | i32                    | vehicle_register_price_rate                         | `300000` on client 3482                                                              |
| `+0xD2`             | i64                    | skill_exp_training_time                             | `0` on client 3482, `3600` on client 1784 (the sheet's `3600000` divided by 1000)    |
| `+0xDA`             | i64                    | stallion_skill_exp_training_time                    | `0` on client 3482                                                                   |
| `+0xE2`             | u32                    | exchange_elephant_item                              | Item key, `9916` ([Guild] Baby Elephant) on client 3482                              |
| `+0xE6`             | i32                    | down_grade_from_dead_count                          | `5000` on client 3482                                                                |
| `+0xEA`             | u64                    | unseal_delay_time                                   | `300000` on client 3482                                                              |
| `+0xF2`             | f32                    | pc_room_whistle_distance                            | `30000` on client 3482                                                               |
| `+0xF6`             | i32                    | pc_room_whistle_type                                | `15` on client 3482                                                                  |
| `+0xFA`             | i32                    | add_percent_for_stallion_market_price               | `1700000` on client 3482, `2600000` on client 1784                                   |
| `+0xFE`             | i32                    | add_percent_for_stallion_mating_market_price        | `1700000` on client 3482, `2600000` on client 1784                                   |
| `+0x102`            | i32                    | stallion_child_base_skill_add_rate                  | `500000` on client 3482                                                              |
| `+0x106`            | i32                    | stallion_training_complete_required_experience      | `60000` on client 3482                                                               |
| `+0x10A`            | i32                    | nine_tier_horse_acquisition_rate                    | `0` on client 3482                                                                   |
| `+0x10E`            | i32                    | stallion_training_skill_default_rate                | `300000` on client 3482                                                              |
| `+0x112`            | i32                    | stallion_training_skill_add_rate                    | `100000` on client 3482                                                              |
| `+0x116`            | u32                    | stallion_training_complete_required_item            | Item key, `50801` (Krogdalo's Origin Stone) on client 3482                           |
| `+0x11A`            | i64                    | stallion_training_complete_required_item_count      | `1` on client 3482                                                                   |
| `+0x122`            | u32                    | prevent_stallion_training_skill_exp_down_item       | Item key, `16080` (Cron Stone) on client 3482                                        |
| `+0x126`            | i64                    | prevent_stallion_training_skill_exp_down_item_count | `100` on client 3482                                                                 |
| `+0x12E`            | i32                    | prevent_stallion_training_skill_exp_down_item_rate  | `500000` on client 3482                                                              |
| `+0x132`            | u64                    | revive_cost_count                                   | Number of `revive_costs`, `10` on client 3482                                        |
| `+0x13A`            | i64[revive_cost_count] | revive_costs                                        | `100000, 2000, 4000, 7000, 10000, 15000, 20000, 25000, 35000, 100000` on client 3482 |
| `revive_costs+0x00` | i64                    | clear_guild_servant_dead_count_cost                 | `100000000` on client 3482                                                           |
| `revive_costs+0x08` | u64                    | unknown_revive_costs_08                             | `300000000` on client 3482, not on client 1784                                       |
| `revive_costs+0x10` | i32                    | fantasy_upgrade_item_success_rate                   | `3` on client 3569                                                                   |

### Movement Verify Option (114 bytes)

| Offset  | Type | Field                          | Notes                   |
| ------- | ---- | ------------------------------ | ----------------------- |
| `+0x00` | f32  | pc_move_tr_send_term           | `0.8` on client 3482    |
| `+0x04` | f32  | pc_rotation_tr_send_term       | `0.2` on client 3482    |
| `+0x08` | i32  | send_direction_threshold       | `150` on client 3482    |
| `+0x0C` | f32  | movement_limit                 | `0` on client 3482      |
| `+0x10` | f32  | movement_limit_on_vehicle      | `0` on client 3482      |
| `+0x14` | f32  | once_rate                      | `0` on client 3482      |
| `+0x18` | f32  | once_tolerance                 | `0` on client 3482      |
| `+0x1C` | u64  | once_tick_tolerance            | `0` on client 3482      |
| `+0x24` | i32  | term_skip_count                | `0` on client 3482      |
| `+0x28` | f32  | term_rate                      | `0` on client 3482      |
| `+0x2C` | f32  | term_tolerance                 | `0` on client 3482      |
| `+0x30` | u64  | term_tick_tolerance            | `0` on client 3482      |
| `+0x38` | u64  | action_verify_count            | `100` on client 3482    |
| `+0x40` | f32  | action_verify_fast_value       | `1000` on client 3482   |
| `+0x44` | f32  | action_verify_slow_value       | `60000` on client 3482  |
| `+0x48` | i32  | action_verify_once             | `3000` on client 3482   |
| `+0x4C` | u64  | action_verify_stun_time        | `5000` on client 3482   |
| `+0x54` | u8   | buff_speed_verify_active_check | `1` on client 3482      |
| `+0x55` | u64  | buff_speed_verify_check_tick   | `600000` on client 3482 |
| `+0x5D` | u8   | is_rough_check_to_attack       | `1` on client 3482      |
| `+0x5E` | i32  | tolerance_to_attack_front_rate | `300000` on client 3482 |
| `+0x62` | f32  | tolerance_to_attack_back_value | `200` on client 3482    |
| `+0x66` | i32  | speed_hack_check_count         | `0` on client 3482      |
| `+0x6A` | i64  | client_version                 | `51` on client 3482     |

### Etc Option (variable: 459 bytes + keys and values)

| Offset                                      | Type                                           | Field                                          | Notes                                                                                                                                                        |
| ------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `+0x00`                                     | u64                                            | house_auction_sale_time                        | `86400000` on client 3482                                                                                                                                    |
| `+0x08`                                     | u32                                            | tutorial_condition_ref                         | Index into `strings`, `1` on client 3482, string `getLevel()<5`                                                                                              |
| `+0x0C`                                     | i32                                            | delivery_price_per_distance                    | `100` on client 3482                                                                                                                                         |
| `+0x10`                                     | i32                                            | delivery_link_node_penalty                     | `3000000` on client 3482                                                                                                                                     |
| `+0x14`                                     | i32                                            | delivery_trade_penalty                         | `3` on client 3482                                                                                                                                           |
| `+0x18`                                     | i32                                            | delivery_packing_weight                        | `500000` on client 3482                                                                                                                                      |
| `+0x1C`                                     | f32                                            | trade_distance_vehicle                         | `3000` on client 3482                                                                                                                                        |
| `+0x20`                                     | f32                                            | trade_distance_ship                            | `30000` on client 3482                                                                                                                                       |
| `+0x24`                                     | i32                                            | working_base_work_time                         | `600000` on client 3482                                                                                                                                      |
| `+0x28`                                     | i32                                            | working_base_work_time_for_house               | `300000` on client 3482                                                                                                                                      |
| `+0x2C`                                     | i32                                            | npc_upgrade_time                               | `28800000` on client 3482, `86400000` on client 1784                                                                                                         |
| `+0x30`                                     | i32                                            | npc_house_party_time                           | `600000` on client 3482                                                                                                                                      |
| `+0x34`                                     | i64                                            | npc_working_exp                                | `10` on client 3482, `0` on client 1784                                                                                                                      |
| `+0x3C`                                     | i64                                            | npc_working_time_exp                           | `1` on client 3482, `0` on client 1784                                                                                                                       |
| `+0x44`                                     | i64                                            | npc_working_time_rate                          | `50` on client 3482, `0` on client 1784                                                                                                                      |
| `+0x4C`                                     | i64                                            | npc_working_harvesting_exp                     | `3` on client 3482, `0` on client 1784                                                                                                                       |
| `+0x54`                                     | i32                                            | npc_worker_min_max_price_percent               | `0` on client 3482                                                                                                                                           |
| `+0x58`                                     | i64                                            | npc_worker_upgrade_point_price                 | `300000` on client 3482                                                                                                                                      |
| `+0x60`                                     | u64                                            | npc_worker_auction_expire_time                 | `86400000` on client 3482                                                                                                                                    |
| `+0x68`                                     | i32                                            | guild_house_craft_max_working_count            | `200` on client 3482                                                                                                                                         |
| `+0x6C`                                     | u32                                            | working_trash_exchange_keys_count              | Number of `working_trash_exchange_keys`, `0` on client 3561                                                                                                  |
| `+0x70`                                     | u16[working_trash_exchange_keys_count]         | working_trash_exchange_keys                    | Empty on client 3561                                                                                                                                         |
| `working_trash_exchange_keys+0x00`          | i32                                            | weaken_item_rate_in_siege                      | `330000` on client 3561                                                                                                                                      |
| `working_trash_exchange_keys+0x04`          | i64                                            | detect_player_price                            | `10000` on client 3482                                                                                                                                       |
| `working_trash_exchange_keys+0x0C`          | i32                                            | tendency_from_seal                             | `-2000` on client 3482                                                                                                                                       |
| `working_trash_exchange_keys+0x10`          | i32                                            | tendency_from_trade                            | `-5000` on client 3482                                                                                                                                       |
| `working_trash_exchange_keys+0x14`          | u8                                             | is_check_for_operation                         | `0` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x15`          | u8                                             | is_calculate_interior_point_all                | `0` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x16`          | i16                                            | limited_bid_count_for_house_auction            | `3` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x18`          | f32                                            | add_hit_by_knowledge                           | `6` on client 3482, `0` on client 1784                                                                                                                       |
| `working_trash_exchange_keys+0x1C`          | f32                                            | guard_pvp_rate                                 | `2.4` on client 3482, `0` on client 1784                                                                                                                     |
| `working_trash_exchange_keys+0x20`          | f32                                            | guard_rate                                     | `1` on client 3482, `0` on client 1784                                                                                                                       |
| `working_trash_exchange_keys+0x24`          | f32                                            | guard_pvp_rate_in_battle_royal                 | `2` on client 3482, `0` on client 1784                                                                                                                       |
| `working_trash_exchange_keys+0x28`          | i16                                            | collect_consume_wp                             | `1` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x2A`          | f32                                            | quote_view_consume_wp                          | `1500000` on client 3482                                                                                                                                     |
| `working_trash_exchange_keys+0x2E`          | i32                                            | unknown_working_trash_exchange_keys_2e         | `1000000` on client 3482, not on client 1784                                                                                                                 |
| `working_trash_exchange_keys+0x32`          | i32                                            | unknown_working_trash_exchange_keys_32         | `500000` on client 3482, not on client 1784                                                                                                                  |
| `working_trash_exchange_keys+0x36`          | i32                                            | world_chat_condition                           | `99` on client 3482                                                                                                                                          |
| `working_trash_exchange_keys+0x3A`          | i32                                            | max_endurance_increase_rate                    | `100000` on client 3482, `0` on client 1784                                                                                                                  |
| `working_trash_exchange_keys+0x3E`          | i32                                            | trade_bonus_exp_percent                        | `200` on client 3482                                                                                                                                         |
| `working_trash_exchange_keys+0x42`          | i32                                            | trade_bonus_gold_percent                       | `68` on client 3482                                                                                                                                          |
| `working_trash_exchange_keys+0x46`          | i32                                            | max_distance_bonus                             | `1500000` on client 3482                                                                                                                                     |
| `working_trash_exchange_keys+0x4A`          | u64                                            | catch_resistance_time                          | `12000` on client 3482                                                                                                                                       |
| `working_trash_exchange_keys+0x52`          | i32                                            | catch_resistance_rate                          | `30000` on client 3482                                                                                                                                       |
| `working_trash_exchange_keys+0x56`          | i32                                            | catch_resistance_extra_rate                    | `5000000` on client 3482                                                                                                                                     |
| `working_trash_exchange_keys+0x5A`          | i32                                            | reduce_repair_price_for_seal                   | `670000` on client 3482                                                                                                                                      |
| `working_trash_exchange_keys+0x5E`          | i32                                            | endurance_decrease_percent_equip_item_for_seal | `500000` on client 3482                                                                                                                                      |
| `working_trash_exchange_keys+0x62`          | u16                                            | worker_shop_consume_wp                         | `5` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x64`          | u16                                            | world_item_market_consume_wp                   | `1` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x66`          | i32                                            | trade_game_bonus_percent                       | `50000` on client 3482                                                                                                                                       |
| `working_trash_exchange_keys+0x6A`          | u16                                            | trade_game_consume_wp                          | `5` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x6C`          | i32                                            | trade_game_try_count                           | `3` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x70`          | i32                                            | trade_game_goal_interval                       | `3` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x74`          | u16                                            | other_region_trade_graph_show_wp               | `1` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x76`          | i32                                            | territory_supply_max_sell_rate                 | `2500000` on client 3482                                                                                                                                     |
| `working_trash_exchange_keys+0x7A`          | i32                                            | trade_supply_max_sell_rate                     | `2500000` on client 3482                                                                                                                                     |
| `working_trash_exchange_keys+0x7E`          | u32                                            | dyeing_combine_item                            | Item key, `17030` (Unknown Dye Box) on client 3482                                                                                                           |
| `working_trash_exchange_keys+0x82`          | f32                                            | camp_bottom_scale                              | `-0.4` on client 3561                                                                                                                                        |
| `working_trash_exchange_keys+0x86`          | f32                                            | camp_slope_limit                               | `120` on client 3561                                                                                                                                         |
| `working_trash_exchange_keys+0x8A`          | f32                                            | camp_area_scale                                | `1.8` on client 3561                                                                                                                                         |
| `working_trash_exchange_keys+0x8E`          | f32                                            | tent_slope_limit                               | `100` on client 3482, not on client 1784                                                                                                                     |
| `working_trash_exchange_keys+0x92`          | u16                                            | day_random_shop_consume_wp                     | `10` on client 3482                                                                                                                                          |
| `working_trash_exchange_keys+0x94`          | i32                                            | free_revival_level                             | `20` on client 3482                                                                                                                                          |
| `working_trash_exchange_keys+0x98`          | f32                                            | fishing_add_rate                               | `2.5` on client 3482                                                                                                                                         |
| `working_trash_exchange_keys+0x9C`          | i32                                            | fishing_decrease_endurance_rate                | `900000` on client 3482                                                                                                                                      |
| `working_trash_exchange_keys+0xA0`          | i32                                            | fishing_decrease_endurance_rate_add_per_level  | `5000` on client 3482                                                                                                                                        |
| `working_trash_exchange_keys+0xA4`          | i32                                            | fishing_minimum_decrease_endurance_rate        | `400000` on client 3482                                                                                                                                      |
| `working_trash_exchange_keys+0xA8`          | u32                                            | alchemy_residue_item_key                       | Item key, `9725` (Burnt Reagent) on client 3482                                                                                                              |
| `working_trash_exchange_keys+0xAC`          | i32                                            | alchemy_residue_error_count                    | `3` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0xB0`          | u32                                            | cook_residue_item_key                          | Item key, `9724` (Failed Dish) on client 3482                                                                                                                |
| `working_trash_exchange_keys+0xB4`          | i32                                            | cook_residue_error_count                       | `3` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0xB8`          | i32                                            | node_increase_item_drop_percent                | `50000` on client 3482                                                                                                                                       |
| `working_trash_exchange_keys+0xBC`          | i32                                            | unknown_working_trash_exchange_keys_bc         | `5000` on client 3482, not on client 1784                                                                                                                    |
| `working_trash_exchange_keys+0xC0`          | i32                                            | unknown_working_trash_exchange_keys_c0         | `2000000` on client 3482, not on client 1784                                                                                                                 |
| `working_trash_exchange_keys+0xC4`          | i16                                            | supply_shop_interval                           | `3` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0xC6`          | i32                                            | supply_shop_refresh_percent                    | `100` on client 3482                                                                                                                                         |
| `working_trash_exchange_keys+0xCA`          | i16                                            | territory_supply_shop_interval                 | `4` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0xCC`          | i32[8]                                         | alchemy_stone_up_grade_rate                    | `3000, 1000, 750, 2000, 800, 700, 500, 0` on client 3482, `3000, 1000, 750, 250, 65, 13, 2, 0` on client 1784, see Field Names                               |
| `working_trash_exchange_keys+0xEC`          | u32                                            | pruning                                        | `57965` on client 3482                                                                                                                                       |
| `working_trash_exchange_keys+0xF0`          | u32                                            | catchbug                                       | `57966` on client 3482                                                                                                                                       |
| `working_trash_exchange_keys+0xF4`          | u32                                            | prevent_downgrade_item_key                     | Item key, `16080` (Cron Stone) on client 3482                                                                                                                |
| `working_trash_exchange_keys+0xF8`          | u32                                            | promotion_enchant_item_key                     | Item key, `721003` (Caphras Stone) on client 3482                                                                                                            |
| `working_trash_exchange_keys+0xFC`          | i32                                            | accessory_broken_rate                          | `400000` on client 3482                                                                                                                                      |
| `working_trash_exchange_keys+0x100`         | i32                                            | min_random_price                               | `1000000` on client 3482                                                                                                                                     |
| `working_trash_exchange_keys+0x104`         | i32                                            | added_pet_collect_drop_rate                    | `-700000` on client 3482                                                                                                                                     |
| `working_trash_exchange_keys+0x108`         | u8                                             | commerce_type_for_trade_game                   | `7` on client 3482                                                                                                                                           |
| `working_trash_exchange_keys+0x109`         | i32                                            | commerce_type_for_trade_game_percent           | `2000000` on client 3482                                                                                                                                     |
| `working_trash_exchange_keys+0x10D`         | u64                                            | world_chat_item_key_count                      | Number of `world_chat_item_keys`, `2` on client 3482                                                                                                         |
| `working_trash_exchange_keys+0x115`         | u32[world_chat_item_key_count]                 | world_chat_item_keys                           | `17645, 18851` on client 3482, item keys ([Event] Megaphone, Megaphone)                                                                                      |
| `world_chat_item_keys+0x00`                 | u64                                            | desert_storm_shielder_character_key_count      | Number of `desert_storm_shielder_character_keys`, `1` on client 3482                                                                                         |
| `world_chat_item_keys+0x08`                 | u32[desert_storm_shielder_character_key_count] | desert_storm_shielder_character_keys           | `910` on client 3482, character keys                                                                                                                         |
| `desert_storm_shielder_character_keys+0x00` | u32                                            | resist_desert_count                            | Number of `resist_desert`, `6` on client 3482, `5` on client 1784                                                                                            |
| `desert_storm_shielder_character_keys+0x04` | u32[resist_desert_count]                       | resist_desert                                  | `16012, 16016, 18858, 608814, 750567, 751503` on client 3482, `16012, 16016, 18858, 750567, 751503` on client 1784, item keys (compasses) in ascending order |
| `resist_desert+0x00`                        | u64                                            | add_resist_value_count                         | Number of `add_resist_values`, `6` on client 3482                                                                                                            |
| `resist_desert+0x08`                        | i32[add_resist_value_count]                    | add_resist_values                              | `1, 1, 1, 1, 1, 1` on client 3482                                                                                                                            |
| `add_resist_values+0x00`                    | u64                                            | keep_resist_time                               | `5000` on client 3482, see Field Names                                                                                                                       |
| `add_resist_values+0x08`                    | u64                                            | ignore_resist_overlap_time                     | `1000` on client 3482                                                                                                                                        |
| `add_resist_values+0x10`                    | i32                                            | comeback_standard_time                         | `720` on client 3482, `0` on client 1784                                                                                                                     |
| `add_resist_values+0x14`                    | i32                                            | manufacture_cook_validity_time                 | `20` on client 3482                                                                                                                                          |
| `add_resist_values+0x18`                    | i32                                            | manufacture_cook_add_exp                       | `20` on client 3482                                                                                                                                          |
| `add_resist_values+0x1C`                    | i32                                            | item_upgrade_need_count_percent                | `200000` on client 3482                                                                                                                                      |
| `add_resist_values+0x20`                    | i32                                            | vehicle_transport_price                        | Sheet `ServantOption`, `100000` on client 3561                                                                                                               |
| `add_resist_values+0x24`                    | i32                                            | vehicle_transport_time                         | Sheet `ServantOption`, `180` on client 3561                                                                                                                  |
| `add_resist_values+0x28`                    | i16                                            | decrease_max_endurance_to_upgrade_item         | `0` on client 3561                                                                                                                                           |
| `add_resist_values+0x2A`                    | i64                                            | keep_random_item_time                          | `900` on client 3482                                                                                                                                         |

### Translate Stat (2800 bytes)

The sheet `TranslateStat`: what each point of a stat gives. The array index is the point.

| Offset   | Type     | Field                | Notes                          |
| -------- | -------- | -------------------- | ------------------------------ |
| `+0x00`  | i32[100] | movespeed_percent    | `0` to `200000` on client 3561 |
| `+0x190` | i32[100] | attackspeed_percent  | `0` to `200000` on client 3561 |
| `+0x320` | i32[100] | castingspeed_percent | `0` to `200000` on client 3561 |
| `+0x4B0` | i32[100] | critical_percent     | `0` to `180000` on client 3561 |
| `+0x640` | i32[100] | drop_item_percent    | `0` to `125000` on client 3561 |
| `+0x7D0` | i32[100] | fishing_percent      | `0` to `500000` on client 3561 |
| `+0x960` | i32[100] | collection_percent   | `0` to `750000` on client 3561 |

### Guild Option (variable: 118 bytes + percents)

| Offset                                   | Type                                        | Field                                        | Notes                                                                                                                                                |
| ---------------------------------------- | ------------------------------------------- | -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                                  | u64                                         | king_or_lord_tent_attack_message_cycle       | `30000` on client 3482, `60000` on client 1784                                                                                                       |
| `+0x08`                                  | u64                                         | king_or_lord_tent_attack_percent_count       | Number of `king_or_lord_tent_attack_percents`, `2` on client 3482                                                                                    |
| `+0x10`                                  | i32[king_or_lord_tent_attack_percent_count] | king_or_lord_tent_attack_percents            | `300000, 600000` on client 3482                                                                                                                      |
| `king_or_lord_tent_attack_percents+0x00` | i64                                         | guild_first_level_comporate_tax              | `0` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x08` | i64                                         | guild_second_level_comporate_tax             | `100000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x10` | i64                                         | guild_third_level_comporate_tax              | `250000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x18` | i64                                         | guild_fourth_level_comporate_tax             | `500000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x20` | u64                                         | next_guild_joinable_time                     | `86400` on client 3482                                                                                                                               |
| `king_or_lord_tent_attack_percents+0x28` | u64                                         | unknown_king_or_lord_tent_attack_percents_28 | `1` on client 3482, not on client 1784                                                                                                               |
| `king_or_lord_tent_attack_percents+0x30` | i32                                         | guild_tendency_convert_percent_for_explore   | `100000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x34` | i32                                         | guild_tendency_convert_percent_for_player    | `0` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x38` | i32                                         | guild_tendency_convert_percent_for_guild_war | `0` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x3C` | i32                                         | consume_guild_tendency_for_guild_war         | `100000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x40` | i64                                         | increase_exp_member_level_up                 | `1` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x48` | i16                                         | increase_activity_member_level_up            | `3` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x4A` | u32[5]                                      | cheer_guild_buffs                            | `4262264833, 4262330369, 4262395905, 4262461441, 4262526977` on client 3482, buff keys `65037` to `65041`, each stored as the key times 65536 plus 1 |
| `king_or_lord_tent_attack_percents+0x5E` | i64                                         | reservation_arsha_price                      | `10000000` on client 3482                                                                                                                            |

### Local Market Price (variable: 4 bytes + entries)

The sheet `LocalMarketPrice`.

| Offset  | Type                                         | Field                       | Notes                                                  |
| ------- | -------------------------------------------- | --------------------------- | ------------------------------------------------------ |
| `+0x00` | u32                                          | market_category_ticks_count | Number of `market_category_ticks`, `18` on client 3561 |
| `+0x04` | Market Category[market_category_ticks_count] | market_category_ticks       | See Market Category                                    |

### Market Category (5 bytes)

| Offset  | Type | Field                | Notes                           |
| ------- | ---- | -------------------- | ------------------------------- |
| `+0x00` | u8   | market_category      | The column `MarketCategory1`    |
| `+0x01` | u32  | need_tick_for_update | The column `NeedTickForUpdate1` |

### Item Market (83 bytes)

| Offset  | Type | Field                                                      | Notes               |
| ------- | ---- | ---------------------------------------------------------- | ------------------- |
| `+0x00` | i32  | item_market_trade_fee_percent                              | `0` on client 3482  |
| `+0x04` | i32  | item_market_refund_percent_for_pc_room                     | `0` on client 3482  |
| `+0x08` | i32  | item_market_refund_percent_for_premium_package             | `0` on client 3482  |
| `+0x0C` | i32  | item_market_refund_percent_for_pc_room_and_premium_package | `0` on client 3482  |
| `+0x10` | u64  | item_market_register_waiting_tick                          | `0` on client 3482  |
| `+0x18` | u64  | item_market_register_random_tick                           | `0` on client 3482  |
| `+0x20` | u64  | item_market_display_tick                                   | `0` on client 3482  |
| `+0x28` | i16  | item_market_register_count_per_user                        | `30` on client 3482 |
| `+0x2A` | i64  | item_market_price_update_tick                              | `0` on client 3561  |
| `+0x32` | i64  | item_market_broadcasting_price                             | `0` on client 3561  |
| `+0x3A` | i64  | item_market_unregister_restricted_tick                     | `0` on client 3561  |
| `+0x42` | i32  | item_market_varied_percent_as_no_traded                    | `0` on client 3561  |
| `+0x46` | i32  | item_market_add_bidding_percent_per_one_fail               | `0` on client 3561  |
| `+0x4A` | i32  | displayable_price                                          | `0` on client 3561  |
| `+0x4E` | i32  | item_market_lowest_buy_percent                             | `0` on client 3561  |
| `+0x52` | u8   | is_load_master_from_repository                             | `0` on client 3561  |

### Balance Lists (variable: 500 bytes + entries)

Short tables of other sheets. Notes name the sheet of each.

| Offset                            | Type                                                 | Field                            | Notes                                                                                                      |
| --------------------------------- | ---------------------------------------------------- | -------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `+0x00`                           | u32                                                  | price_rate_each_expiration_count | Number of `price_rate_each_expiration`, `11` on client 3561                                                |
| `+0x04`                           | i32[price_rate_each_expiration_count][2]             | price_rate_each_expiration       | Pairs of `ExpirationRate` and `PriceRateExpiration`, `(1000000, 1000000)` first on client 3561             |
| `price_rate_each_expiration+0x00` | u32                                                  | trade_game_intimacy_areas_count  | Number of `trade_game_intimacy_areas`, `11` on client 3561                                                 |
| `price_rate_each_expiration+0x04` | i32[trade_game_intimacy_areas_count][2]              | trade_game_intimacy_areas        | Pairs of `Intimacy` and `SuccessAreaPlusValue`, all `0` on client 3561                                     |
| `trade_game_intimacy_areas+0x00`  | u64                                                  | trade_game_dice_count            | Number of `trade_game_dice`, `3` on client 3561                                                            |
| `trade_game_intimacy_areas+0x08`  | i32[trade_game_dice_count][3]                        | trade_game_dice                  | `DiceType`, `MinValue` and `MaxValue`, all `0` on client 3561                                              |
| `trade_game_dice+0x00`            | i64[33]                                              | respawn_wait_times               | `WaitTime` by respawn type, all `0` on client 3561                                                         |
| `trade_game_dice+0x108`           | Choice List[47]                                      | customizing_hairs                | Sheet `CustomizingHairOption`. See Choice List                                                             |
| `customizing_hairs+0x00`          | Choice List[47]                                      | customizing_faces                | Sheet `CustomizingFaceOption`. See Choice List                                                             |
| `customizing_faces+0x00`          | Choice List[47]                                      | customizing_voices               | Sheet `CustomizingVoiceOption`. See Choice List                                                            |
| `customizing_voices+0x00`         | Choice List[47]                                      | customizing_face_tattoos         | Sheet `CustomizingFaceTattoOption`. See Choice List                                                        |
| `customizing_face_tattoos+0x00`   | Choice List[47]                                      | customizing_body_tattoos         | Sheet `CustomizingBodyTattoOption`. See Choice List                                                        |
| `customizing_body_tattoos+0x00`   | u32[47]                                              | customizing_clothes              | One value per class, `0` or `3` on client 3561                                                             |
| `customizing_body_tattoos+0xBC`   | u32                                                  | use_wp_for_buffs_count           | Number of `use_wp_for_buffs`, `5` on client 3561                                                           |
| `customizing_body_tattoos+0xC0`   | u16[use_wp_for_buffs_count][2]                       | use_wp_for_buffs                 | Pairs of `UseWp` and `SkillNo`, `(50, 0)` first on client 3561                                             |
| `use_wp_for_buffs+0x00`           | u32                                                  | trade_supply_price_rates_count   | Number of `trade_supply_price_rates`, `10` on client 3561                                                  |
| `use_wp_for_buffs+0x04`           | i32[trade_supply_price_rates_count][2]               | trade_supply_price_rates         | Pairs of `TradeSupply_LeftCountPerRate` and `TradeSupply_PriceRate`, `(100, 2500000)` first on client 3561 |
| `trade_supply_price_rates+0x00`   | u32                                                  | siege_days_count                 | Number of `siege_days`, `2` on client 3561                                                                 |
| `trade_supply_price_rates+0x04`   | Siege Nation[siege_days_count]                       | siege_days                       | See Siege Nation                                                                                           |
| `siege_days+0x00`                 | u32                                                  | enchant_fail_counts_count        | Number of `enchant_fail_counts`, `510` on client 3561                                                      |
| `siege_days+0x04`                 | Enchant Fail Count[enchant_fail_counts_count]        | enchant_fail_counts              | Sheet `EnchantFailCountOption`. See Enchant Fail Count                                                     |
| `enchant_fail_counts+0x00`        | i32                                                  | min_enchant_fail_count           | The smallest `enchant_fail_count`, set by the loader, `1` on client 3561                                   |
| `enchant_fail_counts+0x04`        | i32                                                  | max_enchant_fail_count           | The largest `enchant_fail_count`, set by the loader, `510` on client 3561                                  |
| `enchant_fail_counts+0x08`        | u32                                                  | enchant_fail_stacks_type_0_count | Number of `enchant_fail_stacks_type_0`, `10` on client 3561                                                |
| `enchant_fail_counts+0x0C`        | Enchant Fail Stack[enchant_fail_stacks_type_0_count] | enchant_fail_stacks_type_0       | Sheet `EnchantFailStackOption`. See Enchant Fail Stack                                                     |
| `enchant_fail_stacks_type_0+0x00` | u32                                                  | enchant_fail_stacks_type_1_count | Number of `enchant_fail_stacks_type_1`, `10` on client 3561                                                |
| `enchant_fail_stacks_type_0+0x04` | Enchant Fail Stack[enchant_fail_stacks_type_1_count] | enchant_fail_stacks_type_1       | Sheet `EnchantFailStackOption`. See Enchant Fail Stack                                                     |

### Choice List (variable: 4 bytes + entries)

The choices of one class in a `Customizing...Option` sheet.

| Offset  | Type              | Field        | Notes                    |
| ------- | ----------------- | ------------ | ------------------------ |
| `+0x00` | u32               | choice_count | Number of `choices`      |
| `+0x04` | u32[choice_count] | choices      | `0` and up in steps of 1 |

### Siege Nation (variable: 5 bytes + entries)

One entry per nation of the sheet `SiegeDayOption`.

| Offset  | Type                 | Field     | Notes                                |
| ------- | -------------------- | --------- | ------------------------------------ |
| `+0x00` | u8                   | nation    | `0` on client 1784                   |
| `+0x01` | u32                  | day_count | Number of `days`, `7` on client 1784 |
| `+0x05` | Siege Day[day_count] | days      | See Siege Day                        |

### Siege Day (36 bytes)

A day of the siege week. The hours count from the start of the week. See Siege
Hours.

| Offset  | Type | Field                  | Notes                                                        |
| ------- | ---- | ---------------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | day                    | `0` to `6`                                                   |
| `+0x04` | i32  | start_hour             | `26` for day 0 on client 1784                                |
| `+0x08` | i32  | end_hour               | `28` for day 0 on client 1784                                |
| `+0x0C` | i32  | today_siege_start_hour | One hour after the end of the previous siege day: `0` for day 0 |
| `+0x10` | i32  | today_siege_end_hour   | One hour after `end_hour`: `0` for day 0                     |
| `+0x14` | i32  | restrict_start_hour    | One hour before `start_hour`: `0` for day 0                  |
| `+0x18` | i32  | restrict_end_hour      | One hour after `end_hour`: `0` for day 0                     |
| `+0x1C` | i32  | guild_join_block_hour  | Two hours before `start_hour`: `0` for day 0                 |
| `+0x20` | i32  | unknown_20             | `28` for day 0 on client 3561, one more than `end_hour`      |

### Enchant Fail Count (8 bytes)

| Offset  | Type | Field              | Notes                                          |
| ------- | ---- | ------------------ | ---------------------------------------------- |
| `+0x00` | u32  | item_key           | Item key, the enchant level counts from bit 24 |
| `+0x04` | i32  | enchant_fail_count |                                                |

### Enchant Fail Stack (5 bytes)

| Offset  | Type | Field              | Notes |
| ------- | ---- | ------------------ | ----- |
| `+0x00` | u8   | enchant_fail_level |       |
| `+0x01` | i32  | varied_stack       |       |

### Rate Options (144 bytes)

The rate columns of `LocalizingOption`. The arrays go by life type: collect,
fishing, hunting, cook, alchemy, manufacture, vehicle training and trading at
index 0 to 7. No column fills index 8 to 14.

| Offset  | Type    | Field                                   | Notes                                                    |
| ------- | ------- | --------------------------------------- | -------------------------------------------------------- |
| `+0x00` | i32     | aquire_item_drop_rate                   | `0` on client 3561                                       |
| `+0x04` | i32     | aquire_experience_rate                  | `0` on client 3561                                       |
| `+0x08` | i32     | aquire_experience_rate_using_item       | `0` on client 3561                                       |
| `+0x0C` | i32     | aquire_experience_rate_by_life_activity | `0` on client 3561                                       |
| `+0x10` | i32     | aquire_skill_experience_rate            | `0` on client 3561                                       |
| `+0x14` | i32     | aquire_vehicle_experience_rate          | `0` on client 3561                                       |
| `+0x18` | i32[15] | life_exp_rates                          | `0` at index 0 to 7, `1000000` at 8 to 14 on client 3561 |
| `+0x54` | i32[15] | life_exp_rates_for_quest                | The same for quests                                      |

### Localizing Option (variable: 569 bytes + classes and region groups)

The middle columns of `LocalizingOption`.

| Offset                                | Type                                             | Field                                        | Notes                                                                                |
| ------------------------------------- | ------------------------------------------------ | -------------------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`                               | i32                                              | item_market_rate                             | `40000` on client 3482                                                               |
| `+0x04`                               | i32                                              | item_market_price                            | `750000` on client 3482                                                              |
| `+0x08`                               | u64                                              | special_stock_tic                            | `600000` on client 3482                                                              |
| `+0x10`                               | i32                                              | special_stock_down_rate                      | `30000` on client 3482                                                               |
| `+0x14`                               | i32                                              | item_market_reservation_rate                 | `450000` on client 3482                                                              |
| `+0x18`                               | i32                                              | item_market_reservation_count                | `1` on client 3482                                                                   |
| `+0x1C`                               | u64                                              | item_market_reservation_reset_time           | `43200` on client 3482                                                               |
| `+0x24`                               | i32                                              | item_market_reservation_bonus                | `200000` on client 3482                                                              |
| `+0x28`                               | i32                                              | cash_item_restriction_day                    | `3` on client 3482                                                                   |
| `+0x2C`                               | u8                                               | like_name_filter                             | `0` on client 3561                                                                   |
| `+0x2D`                               | i16                                              | trade_supply_count_shop                      | `2` on client 3482                                                                   |
| `+0x2F`                               | i32                                              | growth_channel_level_limit                   | `62` on client 3482                                                                  |
| `+0x33`                               | i32                                              | skill_free_reset_level_limit                 | `57` on client 3482                                                                  |
| `+0x37`                               | u8                                               | contents_service_type                        | `0` on client 3561                                                                   |
| `+0x38`                               | u32                                              | possible_class_count                         | Number of `possible_classes`, `32` on client 3482, `23` on client 1784               |
| `+0x3C`                               | u8[possible_class_count]                         | possible_classes                             | The sheet's 23 class types on client 1784                                            |
| `possible_classes+0x00`               | u32                                              | customize_only_class_count                   | Number of `customize_only_classes`, `0` on client 3561                               |
| `possible_classes+0x04`               | u8[customize_only_class_count]                   | customize_only_classes                       | Class types, empty on client 3561                                                    |
| `customize_only_classes+0x00`         | u32                                              | accessible_region_group_key_count            | Number of `accessible_region_group_keys`, `246` on client 3482, `149` on client 1784 |
| `customize_only_classes+0x04`         | u16[accessible_region_group_key_count]           | accessible_region_group_keys                 | The sheet's 149 region group keys on client 1784, in ascending order                 |
| `accessible_region_group_keys+0x00`   | u8                                               | use_password                                 | `0` on client 3482, the sheet holds `1`                                              |
| `accessible_region_group_keys+0x01`   | u8                                               | use_pc_exchange                              | `1` on client 3482                                                                   |
| `accessible_region_group_keys+0x02`   | u8                                               | use_wp_at_life_activity                      | `0` on client 3482                                                                   |
| `accessible_region_group_keys+0x03`   | u8                                               | use_wp_at_life_activity_manufacture          | `0` on client 3482                                                                   |
| `accessible_region_group_keys+0x04`   | i32                                              | none_decrease_wp_percent_life_level          | `10000` on client 3482                                                               |
| `accessible_region_group_keys+0x08`   | i32                                              | none_decrease_wp_max_percent                 | `330000` on client 3482, `300000` on client 1784                                     |
| `accessible_region_group_keys+0x0C`   | u64                                              | pc_loot_authority_time                       | `90000` on client 3482                                                               |
| `accessible_region_group_keys+0x14`   | u8                                               | pop_up_toggle                                | `1` on client 3482                                                                   |
| `accessible_region_group_keys+0x15`   | i16                                              | max_contribute                               | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x17`   | i32                                              | character_max_level                          | `76` on client 3561                                                                  |
| `accessible_region_group_keys+0x1B`   | i32                                              | character_exp_reduce_rate                    | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x1F`   | i32                                              | character_remove_time_check_level            | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x23`   | i64                                              | low_level_character_remove_time              | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x2B`   | i64                                              | character_remove_time                        | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x33`   | i64                                              | season_character_remove_time                 | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x3B`   | i64                                              | name_remove_time                             | `180` on client 3561                                                                 |
| `accessible_region_group_keys+0x43`   | bytes[10]                                        | unknown_accessible_region_group_keys_43      | All `0` on client 3561. See Open Questions                                           |
| `accessible_region_group_keys+0x4D`   | u32                                              | character_remove_except_date_ref             | Index into `strings`: `2016-11-30 19:00:00` on client 3561                           |
| `accessible_region_group_keys+0x51`   | i64                                              | character_remove_except_time                 | `600` on client 3561                                                                 |
| `accessible_region_group_keys+0x59`   | bytes[5]                                         | unknown_accessible_region_group_keys_59      | All `0` on client 3561. See Open Questions                                           |
| `accessible_region_group_keys+0x5E`   | i64                                              | base_price_correction_value_for_cash_item    | `1` on client 3561                                                                   |
| `accessible_region_group_keys+0x66`   | u8                                               | can_register_pearl_item_on_market            | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x67`   | u8                                               | guild_war_type                               | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x68`   | u8                                               | can_make_guild                               | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x69`   | i16                                              | vehicle_grade_value                          | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x6B`   | u32                                              | adrenalin_condition_ref                      | Index into `strings`, `0` on client 3561                                             |
| `accessible_region_group_keys+0x6F`   | i32                                              | awakening_level                              | `47` on client 3482                                                                  |
| `accessible_region_group_keys+0x73`   | i32                                              | reset_awakening_level                        | `49` on client 3482                                                                  |
| `accessible_region_group_keys+0x77`   | u32                                              | pvp_condition_ref                            | Index into `strings`, `0` on client 3482, string `0`                                 |
| `accessible_region_group_keys+0x7B`   | u8                                               | default_character_slot                       | `6` on client 3482                                                                   |
| `accessible_region_group_keys+0x7C`   | u8                                               | character_slot_limit                         | `47` on client 3482, `26` on client 1784                                             |
| `accessible_region_group_keys+0x7D`   | u8                                               | default_special_character_slot               | `3` on client 3482                                                                   |
| `accessible_region_group_keys+0x7E`   | u8                                               | special_character_slot_limit                 | `5` on client 3482                                                                   |
| `accessible_region_group_keys+0x7F`   | u8[3]                                            | unknown_accessible_region_group_keys_7f      | `1, 1, 1` on client 3482, `1` on client 1784                                         |
| `accessible_region_group_keys+0x82`   | i32                                              | penalty_index                                | `3` on client 3482                                                                   |
| `accessible_region_group_keys+0x86`   | i32                                              | penalty_index_in_desert                      | `2` on client 3482                                                                   |
| `accessible_region_group_keys+0x8A`   | i32                                              | preemptive_attack_tendency                   | `-3000` on client 3482, the sheet holds `0`                                          |
| `accessible_region_group_keys+0x8E`   | i32                                              | preemptive_attack_ocean_tendency             | `-50000` on client 3482                                                              |
| `accessible_region_group_keys+0x92`   | i32                                              | pk_tendency_penalty                          | `-1000` on client 3482                                                               |
| `accessible_region_group_keys+0x96`   | u64                                              | preemptive_strike_keeping_time               | `30000` on client 3482                                                               |
| `accessible_region_group_keys+0x9E`   | i64                                              | consume_guild_money_for_guild_war            | `0` on client 3482, `150000` on client 1784                                          |
| `accessible_region_group_keys+0xA6`   | i64                                              | penalty_time_for_guild_war                   | `0` on client 3482                                                                   |
| `accessible_region_group_keys+0xAE`   | i64                                              | absence_time_for_change_guild_master         | `1296000` on client 3482                                                             |
| `accessible_region_group_keys+0xB6`   | i32                                              | commission_rate_for_guild_duel               | `200000` on client 3482                                                              |
| `accessible_region_group_keys+0xBA`   | u16                                              | daily_available_count_for_guild_duel         | `1` on client 3482                                                                   |
| `accessible_region_group_keys+0xBC`   | bytes[90]                                        | unknown_accessible_region_group_keys_bc      | See Open Questions                                                                   |
| `accessible_region_group_keys+0x116`  | u8                                               | channel_move_only_safety_area                | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x117`  | u8                                               | support_loop_navigation_guide                | `1` on client 3561                                                                   |
| `accessible_region_group_keys+0x118`  | i64                                              | log_out_waiting_time                         | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x120`  | u8                                               | pet_use_count                                | `5` on client 3561                                                                   |
| `accessible_region_group_keys+0x121`  | u8                                               | pet_use_count_pc_room                        | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x122`  | i32[3]                                           | pet_hungry_decrease_value                    | `-1, -2, -6` on client 3561                                                          |
| `accessible_region_group_keys+0x12E`  | i16                                              | available_register_day_guild_mark            | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x130`  | i16                                              | valks_seal_usable_count                      | `10` on client 3561                                                                  |
| `accessible_region_group_keys+0x132`  | i64                                              | auto_fishing_time                            | `180000` on client 3561                                                              |
| `accessible_region_group_keys+0x13A`  | u8                                               | has_pc_exchange_limit                        | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x13B`  | i64                                              | pc_exchange_limit                            | `0` on client 3561                                                                   |
| `accessible_region_group_keys+0x143`  | i16                                              | chat_consume_wp                              | `1` on client 3537                                                                   |
| `accessible_region_group_keys+0x145`  | i16                                              | chat_guild_advertising                       | `50` on client 3537                                                                  |
| `accessible_region_group_keys+0x147`  | f32                                              | installable_siege_tent_range_limit           | `20000` on client 3537                                                               |
| `accessible_region_group_keys+0x14B`  | i32                                              | installable_minor_siege_tent_limit_count     | `100` on client 3537                                                                 |
| `accessible_region_group_keys+0x14F`  | u32                                              | prison_buffs_count                           | Number of `prison_buffs`, `6` on client 3561                                         |
| `accessible_region_group_keys+0x153`  | Prison Buff[prison_buffs_count]                  | prison_buffs                                 | See Prison Buff                                                                      |
| `prison_buffs+0x00`                   | u8                                               | can_register_cash_item_to_item_market_at_p2p | `0` on client 3561                                                                   |
| `prison_buffs+0x01`                   | i64                                              | murderer_state_time                          | `1800` on client 3561                                                                |
| `prison_buffs+0x09`                   | u8                                               | opened_desert_pk                             | `1` on client 3561                                                                   |
| `prison_buffs+0x0A`                   | i32                                              | normal_busy_state_percent                    | `123000` on client 3561                                                              |
| `prison_buffs+0x0E`                   | i32                                              | very_busy_state_percent                      | `254000` on client 3561                                                              |
| `prison_buffs+0x12`                   | i64                                              | channel_move_waiting_time                    | `300000` on client 3561                                                              |
| `prison_buffs+0x1A`                   | i32                                              | channel_move_playerable_user_count           | `10` on client 3561                                                                  |
| `prison_buffs+0x1E`                   | i16                                              | chat_block_by_user_consume_wp                | `999` on client 3537                                                                 |
| `prison_buffs+0x20`                   | i16                                              | chat_block_wp_rate                           | `1` on client 3537                                                                   |
| `prison_buffs+0x22`                   | i64                                              | chat_block_wp_rate_reset_time                | `0` on client 3537                                                                   |
| `prison_buffs+0x2A`                   | i16                                              | chat_block_by_user_point                     | `0` on client 3537. This and the next are server-only columns                        |
| `prison_buffs+0x2C`                   | i16                                              | chat_block_by_user_second                    | `0` on client 3537                                                                   |
| `prison_buffs+0x2E`                   | i16                                              | chat_block_by_guild_master_second            | `1800` on client 3537                                                                |
| `prison_buffs+0x30`                   | i64                                              | chat_block_by_guild_money                    | `10000000` on client 3537                                                            |
| `prison_buffs+0x38`                   | i32                                              | max_pet_skill_rate                           | `500000` on client 3537                                                              |
| `prison_buffs+0x3C`                   | i16                                              | siege_tent_installable_guild_member_count    | `10` on client 3537                                                                  |
| `prison_buffs+0x3E`                   | u8                                               | is_able_to_expand_major_siege                | `0` on client 3561                                                                   |
| `prison_buffs+0x3F`                   | u8                                               | is_able_to_major_siege_tax_by_week           | `1` on client 3561                                                                   |
| `prison_buffs+0x40`                   | f32                                              | siege_min_dd                                 | `200` on client 3561                                                                 |
| `prison_buffs+0x44`                   | f32                                              | siege_min_pv                                 | `130` on client 3561                                                                 |
| `prison_buffs+0x48`                   | f32                                              | siege_min_hit                                | `580` on client 3561                                                                 |
| `prison_buffs+0x4C`                   | f32                                              | siege_add_hp                                 | `500` on client 3561                                                                 |
| `prison_buffs+0x50`                   | i32                                              | siege_modify_limite_stat                     | `450` on client 3561                                                                 |
| `prison_buffs+0x54`                   | i16                                              | notify_world_servant_tier                    | `8` on client 3561                                                                   |
| `prison_buffs+0x56`                   | i16                                              | drop_balance_level                           | `0` on client 3561                                                                   |
| `prison_buffs+0x58`                   | u8                                               | cash_shop_gift                               | `1` on client 3561                                                                   |
| `prison_buffs+0x59`                   | i16                                              | cash_shop_gift_friend_only_period            | `0` on client 3561                                                                   |
| `prison_buffs+0x5B`                   | i16                                              | cash_shop_gift_guild_only_period             | `0` on client 3561                                                                   |
| `prison_buffs+0x5D`                   | i32                                              | cash_shop_gift_limit_level                   | `60` on client 3561                                                                  |
| `prison_buffs+0x61`                   | i64                                              | cash_shop_with_guild_reward                  | `604800` on client 3561                                                              |
| `prison_buffs+0x69`                   | u32                                              | personal_battle_winner_rewards_count         | Number of `personal_battle_winner_rewards`, `1` on client 3561                       |
| `prison_buffs+0x6D`                   | Item Count[personal_battle_winner_rewards_count] | personal_battle_winner_rewards               | See Item Count                                                                       |
| `personal_battle_winner_rewards+0x00` | u32                                              | personal_battle_loser_rewards_count          | Number of `personal_battle_loser_rewards`, `1` on client 3561                        |
| `personal_battle_winner_rewards+0x04` | Item Count[personal_battle_loser_rewards_count]  | personal_battle_loser_rewards                | See Item Count                                                                       |
| `personal_battle_loser_rewards+0x00`  | i64                                              | vehicle_movement_experience                  | `41` on client 3561                                                                  |
| `personal_battle_loser_rewards+0x08`  | i16                                              | speed_server_accessible_period               | `60` on client 3561                                                                  |
| `personal_battle_loser_rewards+0x0A`  | i16                                              | return_speed_server_accessible_period        | `30` on client 3561                                                                  |
| `personal_battle_loser_rewards+0x0C`  | i32                                              | guest_account_limited_level                  | `76` on client 3561                                                                  |
| `personal_battle_loser_rewards+0x10`  | i64                                              | ocean_life_level_experience                  | `44` on client 3561                                                                  |
| `personal_battle_loser_rewards+0x18`  | i64                                              | unknown_personal_battle_loser_rewards_18     | `11` on client 3561                                                                  |
| `personal_battle_loser_rewards+0x20`  | u8                                               | family_point                                 | `1` on client 3561                                                                   |
| `personal_battle_loser_rewards+0x21`  | i64                                              | waiting_time_for_attendance                  | `10` on client 3561                                                                  |
| `personal_battle_loser_rewards+0x29`  | i64                                              | default_account_expiration_time              | `-2` on client 3561                                                                  |

### Prison Buff (8 bytes)

| Offset  | Type | Field    | Notes                                                                     |
| ------- | ---- | -------- | ------------------------------------------------------------------------- |
| `+0x00` | i32  | tendency | The column `PrisonBuffTendency`                                           |
| `+0x04` | u32  | buff     | The column `PrisonBuff`: the buff key times 65536 plus 1, `1` for no buff |

### Item Count (12 bytes)

| Offset  | Type | Field      | Notes    |
| ------- | ---- | ---------- | -------- |
| `+0x00` | u32  | item_key   | Item key |
| `+0x04` | i64  | item_count |          |

### Service Options (variable: 456 bytes + entries)

The `LocalizingOption` columns after the contents group lists.

| Offset                                        | Type                                                               | Field                                              | Notes                                                                                                                                 |
| --------------------------------------------- | ------------------------------------------------------------------ | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                                       | i16                                                                | servant_auction_broadcasting_tier                  | `8` on client 3561                                                                                                                    |
| `+0x02`                                       | u8                                                                 | random_channel                                     | `1` on client 3561                                                                                                                    |
| `+0x03`                                       | u8                                                                 | worker_auction_broadcasting_condtion               | `4` on client 3561                                                                                                                    |
| `+0x04`                                       | i64                                                                | pc_room_user_home_buff_limit_time                  | `-2` on client 3561                                                                                                                   |
| `+0x0C`                                       | f32                                                                | vehicle_resurrection_distance                      | `10000` on client 3561                                                                                                                |
| `+0x10`                                       | i64                                                                | time_zone                                          | `0` on client 3561                                                                                                                    |
| `+0x18`                                       | u32                                                                | url_regex_ref                                      | Index into `strings`, `3` on client 3561                                                                                              |
| `+0x1C`                                       | u32                                                                | allowed_url_regex_ref                              | Index into `strings`: a regular expression of the web addresses the client opens. The client builds it, no column does                |
| `+0x20`                                       | i64                                                                | siege_volunteer_reward                             | `0` on client 3561                                                                                                                    |
| `+0x28`                                       | i32                                                                | unknown_28                                         | `1000` on client 3561                                                                                                                 |
| `+0x2C`                                       | i64                                                                | unknown_2c                                         | `1000000` on client 3561                                                                                                              |
| `+0x34`                                       | u64                                                                | possible_special_character_classes_count           | Number of `possible_special_character_classes`, `32` on client 3561                                                                   |
| `+0x3C`                                       | u8[possible_special_character_classes_count]                       | possible_special_character_classes                 | `0` to `35` on client 3561                                                                                                            |
| `possible_special_character_classes+0x00`     | u8                                                                 | data_streaming                                     | `0` on client 3561                                                                                                                    |
| `possible_special_character_classes+0x01`     | i32                                                                | siege_nation_balance                               | `0` on client 3561                                                                                                                    |
| `possible_special_character_classes+0x05`     | i32                                                                | world_boss_nation_balance                          | `1250000` on client 3561                                                                                                              |
| `possible_special_character_classes+0x09`     | i32                                                                | max_random_price                                   | `3000000` on client 3561                                                                                                              |
| `possible_special_character_classes+0x0D`     | i16                                                                | random_shop_consume_wp                             | `50` on client 3561                                                                                                                   |
| `possible_special_character_classes+0x0F`     | i32                                                                | guild_battle_season                                | `0` on client 3561                                                                                                                    |
| `possible_special_character_classes+0x13`     | i32                                                                | harvest_grow_rate_perharvest_level                 | `1000` on client 3561                                                                                                                 |
| `possible_special_character_classes+0x17`     | i32                                                                | possessby_black_spirit_condition_max_lv            | `1` on client 3561                                                                                                                    |
| `possible_special_character_classes+0x1B`     | u16[2]                                                             | possessby_black_spirit_condition_check_start_quest | `650, 3` on client 3561                                                                                                               |
| `possible_special_character_classes+0x1F`     | i64                                                                | weaken_enchant_price                               | `100000` on client 3561                                                                                                               |
| `possible_special_character_classes+0x27`     | i64[8]                                                             | unknown_possible_special_character_classes_27      | `10000, 30000, 60000, 60000, 60000, 60000, 10000, 60000` on client 3561                                                               |
| `possible_special_character_classes+0x67`     | i32[8]                                                             | tier_by_stat                                       | `554, 536, 451, 381, 291, 201, 101, 0` on client 3561                                                                                 |
| `possible_special_character_classes+0x87`     | i32[3]                                                             | high_tier_by_stat                                  | `603, 558, 555` on client 3561                                                                                                        |
| `possible_special_character_classes+0x93`     | u32                                                                | pet_only_one_count                                 | Number of `pet_only_one`, `6` on client 3561                                                                                          |
| `possible_special_character_classes+0x97`     | u8[pet_only_one_count]                                             | pet_only_one                                       | `4, 21, 39, 40, 46, 49` on client 3561                                                                                                |
| `pet_only_one+0x00`                           | i32                                                                | dont_pvp_channelitem_drop_buff                     | `500000` on client 3561                                                                                                               |
| `pet_only_one+0x04`                           | i64                                                                | caphras_extraction_price                           | `100000` on client 3561                                                                                                               |
| `pet_only_one+0x0C`                           | i32                                                                | caphras_extraction_rata                            | `950000` on client 3561                                                                                                               |
| `pet_only_one+0x10`                           | i32                                                                | pvp_damage_balance_rate                            | `1000000` on client 3561                                                                                                              |
| `pet_only_one+0x14`                           | i32                                                                | basic_varied_weight                                | `0` on client 3561                                                                                                                    |
| `pet_only_one+0x18`                           | u8                                                                 | inventory_slot_default                             | `18` on client 3537                                                                                                                   |
| `pet_only_one+0x19`                           | u8                                                                 | storage_slot_default                               | `9` on client 3537                                                                                                                    |
| `pet_only_one+0x1A`                           | u8                                                                 | family_inventory_slot_default                      | `2` on client 3537                                                                                                                    |
| `pet_only_one+0x1B`                           | i32                                                                | family_inventory_weight_default                    | `1000000` on client 3537                                                                                                              |
| `pet_only_one+0x1F`                           | u8                                                                 | family_inventory_slot_max                          | `194` on client 3537                                                                                                                  |
| `pet_only_one+0x20`                           | i32                                                                | family_inventory_weight_max                        | `20000000` on client 3537                                                                                                             |
| `pet_only_one+0x24`                           | i32                                                                | guild_quest_count_limit                            | `10` on client 3561                                                                                                                   |
| `pet_only_one+0x28`                           | i32                                                                | unknown_pet_only_one_28                            | `10` on client 3561                                                                                                                   |
| `pet_only_one+0x2C`                           | i32                                                                | unknown_pet_only_one_2c                            | `30` on client 3561                                                                                                                   |
| `pet_only_one+0x30`                           | i32                                                                | growth_equip_rate                                  | `100000` on client 3561                                                                                                               |
| `pet_only_one+0x34`                           | i64                                                                | mount_trainer_time                                 | `604800` on client 3561                                                                                                               |
| `pet_only_one+0x3C`                           | i32                                                                | mount_trainer_min_lv                               | `8` on client 3561                                                                                                                    |
| `pet_only_one+0x40`                           | i32                                                                | mount_trainer_reward                               | `200000` on client 3561                                                                                                               |
| `pet_only_one+0x44`                           | i64                                                                | mount_trainer_fee                                  | `100000` on client 3561                                                                                                               |
| `pet_only_one+0x4C`                           | i64                                                                | training_period                                    | `604800` on client 3561                                                                                                               |
| `pet_only_one+0x54`                           | u32                                                                | box_openable_gold_keys_count                       | Number of `box_openable_gold_keys`, `3` on client 3561                                                                                |
| `pet_only_one+0x58`                           | Box Key[box_openable_gold_keys_count]                              | box_openable_gold_keys                             | See Box Key                                                                                                                           |
| `box_openable_gold_keys+0x00`                 | f32                                                                | major_siege_add_hp                                 | `1000` on client 3561                                                                                                                 |
| `box_openable_gold_keys+0x04`                 | i32                                                                | monster_spawn_delay_time_rate                      | `1000000` on client 3561                                                                                                              |
| `box_openable_gold_keys+0x08`                 | u8                                                                 | season_type                                        | `2` on client 3561                                                                                                                    |
| `box_openable_gold_keys+0x09`                 | u32                                                                | seasonpass_ui_ref                                  | Index into `strings`, column `Seasonpass_UI` of `SeasonCheckPeriod`, `2021-12-22 09:00` on client 1784                                |
| `box_openable_gold_keys+0x0D`                 | u32                                                                | seasonpass_period_ref                              | Index into `strings`, column `Seasonpass_Period` of `SeasonCheckPeriod`, `2022-03-02 08:00` on client 1784                            |
| `box_openable_gold_keys+0x11`                 | u32[7]                                                             | web_link_pattern_refs                              | Indexes into `strings`: the patterns of the web pages, such as `/Question/Detail?questionNo=%s`. The client sets them, no column does |
| `box_openable_gold_keys+0x2D`                 | i32                                                                | skill_slot_max_limit                               | `5` on client 3561                                                                                                                    |
| `box_openable_gold_keys+0x31`                 | i32                                                                | skill_slot_cash_use_limit                          | `3` on client 3561                                                                                                                    |
| `box_openable_gold_keys+0x35`                 | i32                                                                | unknown_box_openable_gold_keys_35                  | `143189` on client 3561                                                                                                               |
| `box_openable_gold_keys+0x39`                 | u8                                                                 | sha_free_season                                    | `0` on client 3561                                                                                                                    |
| `box_openable_gold_keys+0x3A`                 | f32                                                                | pc_move_tr_send_term_for_match                     | `0.2` on client 3561                                                                                                                  |
| `box_openable_gold_keys+0x3E`                 | f32                                                                | pc_rotation_tr_send_term_for_match                 | `0.1` on client 3561                                                                                                                  |
| `box_openable_gold_keys+0x42`                 | f32                                                                | unknown_box_openable_gold_keys_42                  | `0.2` on client 3561                                                                                                                  |
| `box_openable_gold_keys+0x46`                 | f32                                                                | unknown_box_openable_gold_keys_46                  | `0.1` on client 3561                                                                                                                  |
| `box_openable_gold_keys+0x4A`                 | f32                                                                | pc_move_tr_send_term_for_race_horse                | `0.05` on client 3561                                                                                                                 |
| `box_openable_gold_keys+0x4E`                 | f32                                                                | pc_rotation_tr_send_term_for_race_horse            | `0.05` on client 3561                                                                                                                 |
| `box_openable_gold_keys+0x52`                 | Transfer Event Buff                                                | transfer_event_buff                                | See Transfer Event Buff                                                                                                               |
| `box_openable_gold_keys+0x72`                 | i32                                                                | limit_caphras_enchant                              | `20` on client 3561                                                                                                                   |
| `box_openable_gold_keys+0x76`                 | u8                                                                 | not_allow_season_class                             | `101` on client 3561                                                                                                                  |
| `box_openable_gold_keys+0x77`                 | u32                                                                | new_olvia_server_life_benefits_count               | Number of `new_olvia_server_life_benefits`, `1` on client 3561                                                                        |
| `box_openable_gold_keys+0x7B`                 | i32[new_olvia_server_life_benefits_count][2]                       | new_olvia_server_life_benefits                     | Pairs of a level and a percentage, `(41, 1000000)` on client 3561                                                                     |
| `new_olvia_server_life_benefits+0x00`         | u32                                                                | new_olvia_server_contribution_benefits_count       | Number of `new_olvia_server_contribution_benefits`, `3` on client 3561                                                                |
| `new_olvia_server_life_benefits+0x04`         | Contribution Benefit[new_olvia_server_contribution_benefits_count] | new_olvia_server_contribution_benefits             | See Contribution Benefit                                                                                                              |
| `new_olvia_server_contribution_benefits+0x00` | u8                                                                 | life_benefit_apply_server                          | `2` on client 3561                                                                                                                    |
| `new_olvia_server_contribution_benefits+0x01` | u8                                                                 | contribution_benefit_apply_server                  | `2` on client 3561                                                                                                                    |
| `new_olvia_server_contribution_benefits+0x02` | i32                                                                | max_cheer_up_count                                 | `1000` on client 3561                                                                                                                 |
| `new_olvia_server_contribution_benefits+0x06` | i64                                                                | trade_wait_item_price                              | `20000000000` on client 3561                                                                                                          |
| `new_olvia_server_contribution_benefits+0x0E` | i64                                                                | yarr_limit_time                                    | `45` on client 3561                                                                                                                   |
| `new_olvia_server_contribution_benefits+0x16` | i64                                                                | yarr_npc_limit_time                                | `20` on client 3561                                                                                                                   |

### Box Key (variable: 8 bytes + entries)

An entry of `BoxOpenableGoldKey`.

| Offset  | Type                | Field          | Notes                     |
| ------- | ------------------- | -------------- | ------------------------- |
| `+0x00` | u32                 | box_item_key   | Item key of the box       |
| `+0x04` | u32                 | key_item_count | Number of `key_item_keys` |
| `+0x08` | u32[key_item_count] | key_item_keys  | Item keys that open it    |

### Transfer Event Buff (32 bytes)

The eight values of the column `TransferEventBuff`.

| Offset  | Type | Field      | Notes                   |
| ------- | ---- | ---------- | ----------------------- |
| `+0x00` | f32  | unknown_00 | `1` on client 1784      |
| `+0x04` | f32  | unknown_04 | `1` on client 1784      |
| `+0x08` | f32  | unknown_08 | `30` on client 1784     |
| `+0x0C` | i32  | unknown_0c | `10` on client 1784     |
| `+0x10` | i32  | unknown_10 | `20` on client 1784     |
| `+0x14` | i32  | unknown_14 | `200000` on client 1784 |
| `+0x18` | f32  | unknown_18 | `4` on client 1784      |
| `+0x1C` | f32  | unknown_1c | `4` on client 1784      |

### Contribution Benefit (6 bytes)

| Offset  | Type | Field   | Notes |
| ------- | ---- | ------- | ----- |
| `+0x00` | u16  | level   |       |
| `+0x02` | i32  | percent |       |

### Class Options (variable: 98 bytes + entries)

The last `LocalizingOption` columns.

| Offset                                  | Type                                               | Field                               | Notes                                                                                                                                                                       |
| --------------------------------------- | -------------------------------------------------- | ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                                 | u32                                                | main_and_arousal_rates_count        | Number of `main_and_arousal_rates`, `1` on client 3561                                                                                                                      |
| `+0x04`                                 | u8[main_and_arousal_rates_count]                   | main_and_arousal_rates              | All `0` on client 3561                                                                                                                                                      |
| `main_and_arousal_rates+0x00`           | f32                                                | otp_add_attack                      | `2` on client 3561                                                                                                                                                          |
| `main_and_arousal_rates+0x04`           | f32                                                | otp_add_defense                     | `2` on client 3561                                                                                                                                                          |
| `main_and_arousal_rates+0x08`           | u32                                                | cash_item_weight_keys_count         | Number of `cash_item_weight_keys`, `8` on client 3561                                                                                                                       |
| `main_and_arousal_rates+0x0C`           | u32[cash_item_weight_keys_count]                   | cash_item_weight_keys               | Item keys, `17553, 17554, 17597, 17670, 17324, 450108, 450125, 450126` on client 3561                                                                                       |
| `cash_item_weight_keys+0x00`            | u8                                                 | arena_season                        | `10` on client 3561                                                                                                                                                         |
| `cash_item_weight_keys+0x01`            | i32[2]                                             | item_probability_max_groups         | `3000000, 2000000` on client 3561                                                                                                                                           |
| `cash_item_weight_keys+0x09`            | i32                                                | artifact_inventory_count            | `30` on client 3561                                                                                                                                                         |
| `cash_item_weight_keys+0x0D`            | i32                                                | artifact_set_count                  | `10` on client 3561                                                                                                                                                         |
| `cash_item_weight_keys+0x11`            | u8                                                 | unknown_cash_item_weight_keys_11    | `6` on client 3561                                                                                                                                                          |
| `cash_item_weight_keys+0x12`            | u32[4]                                             | later_web_link_pattern_refs         | Indexes into `strings`: four more patterns, `/NewsDetail?_boardNo=%s`, `/Wiki?masterWikiNo=%s`, `/QnaList?_questionNo=%s` and `/CommunityDetail?_topicNo=%s` on client 3561 |
| `cash_item_weight_keys+0x22`            | u16[2]                                             | unknown_cash_item_weight_keys_22    | `3990, 3995` on client 3561                                                                                                                                                 |
| `cash_item_weight_keys+0x26`            | u32                                                | unknown_cash_item_weight_keys_26    | Number of `unknown_cash_item_weight_keys_2a`, `1` on client 3561                                                                                                            |
| `cash_item_weight_keys+0x2A`            | Class Option Row[unknown_cash_item_weight_keys_26] | unknown_cash_item_weight_keys_2a    | `-100000, 1800, 3600, 3600` on client 3561                                                                                                                                  |
| `unknown_cash_item_weight_keys_2a+0x00` | u32                                                | unknown_cash_item_weight_keys_2a_00 | `64` on client 3561                                                                                                                                                         |
| `unknown_cash_item_weight_keys_2a+0x04` | u32                                                | unknown_cash_item_weight_keys_2a_04 | `10` on client 3561                                                                                                                                                         |
| `unknown_cash_item_weight_keys_2a+0x08` | u32                                                | possible_class_ref                  | Index into `strings`, `16` on client 3561                                                                                                                                   |
| `unknown_cash_item_weight_keys_2a+0x0C` | u32                                                | customize_only_class_ref            | Index into `strings`, `17` on client 3561                                                                                                                                   |
| `unknown_cash_item_weight_keys_2a+0x10` | u32                                                | drop_event_condition_ref            | Index into `strings`, `18` on client 3561                                                                                                                                   |
| `unknown_cash_item_weight_keys_2a+0x14` | u32                                                | drop_event_main_group_key           | `55944` on client 3561                                                                                                                                                      |
| `unknown_cash_item_weight_keys_2a+0x18` | u32                                                | collect_drop_event_condition_ref    | Index into `strings`, `19` on client 3561                                                                                                                                   |
| `unknown_cash_item_weight_keys_2a+0x1C` | u32                                                | collect_drop_event_main_group_key   | `55945` on client 3561                                                                                                                                                      |
| `unknown_cash_item_weight_keys_2a+0x20` | u32                                                | fishing_drop_event_condition_ref    | Index into `strings`, `19` on client 3561                                                                                                                                   |
| `unknown_cash_item_weight_keys_2a+0x24` | u32                                                | fishing_drop_event_main_group_key   | `55946` on client 3561                                                                                                                                                      |

### Class Option Row (28 bytes)

| Offset  | Type | Field      | Notes                    |
| ------- | ---- | ---------- | ------------------------ |
| `+0x00` | i32  | unknown_00 | `-100000` on client 3482 |
| `+0x04` | i64  | unknown_04 | `1800` on client 3482    |
| `+0x0C` | i64  | unknown_0c | `3600` on client 3482    |
| `+0x14` | i64  | unknown_14 | `3600` on client 3482    |

### Penalty Lists (variable: 172 bytes + entries)

The per-user buffs, the party rates, what a death costs by tendency and the auto level table.

| Offset                                   | Type                                            | Field                                   | Notes                                                                                                                                     |
| ---------------------------------------- | ----------------------------------------------- | --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                                  | u64                                             | tax_percent_by_week_count               | Number of `tax_percent_by_week`, `10` on client 3561                                                                                      |
| `+0x08`                                  | i32[tax_percent_by_week_count]                  | tax_percent_by_week                     | Sheet `MajorSiegeTaxPercentByWeek`, `500000, 600000, 700000, 900000, 1000000, 1000000, 1000000, 1000000, 1000000, 1000000` on client 3561 |
| `tax_percent_by_week+0x00`               | u32[26]                                         | user_charge_buffs                       | By charge type, the buff key times 65536 plus 1, `1` or `0` for no buff. Filled at index 15 and up on client 3561                         |
| `tax_percent_by_week+0x68`               | u32                                             | party_experience_options_count          | Number of `party_experience_options`, `4` on client 3561                                                                                  |
| `tax_percent_by_week+0x6C`               | i32[party_experience_options_count][2]          | party_experience_options                | Pairs of `MemberCount` and a percentage, `(2, 1200000), (3, 1500000), (4, 2000000), (5, 2500000)` on client 3561                          |
| `party_experience_options+0x00`          | u64                                             | broken_socket_penalties_count           | Number of `broken_socket_penalties`, `4` on client 3561                                                                                   |
| `party_experience_options+0x08`          | i32[broken_socket_penalties_count][5]           | broken_socket_penalties                 | Sheet `BrokenSocket`, rows of type `PenaltyIndex`: tendency, `minCount`, `maxCount` and the same two by monster                           |
| `broken_socket_penalties+0x00`           | u64                                             | broken_socket_penalties_in_desert_count | Number of `broken_socket_penalties_in_desert`, `5` on client 3561                                                                         |
| `broken_socket_penalties+0x08`           | i32[broken_socket_penalties_in_desert_count][5] | broken_socket_penalties_in_desert       | Sheet `BrokenSocket`, rows of type `PenaltyIndexInDesert`                                                                                 |
| `broken_socket_penalties_in_desert+0x00` | u64                                             | weaken_item_penalties_count             | Number of `weaken_item_penalties`, `4` on client 3561                                                                                     |
| `broken_socket_penalties_in_desert+0x08` | i32[weaken_item_penalties_count][5]             | weaken_item_penalties                   | Sheet `WeakenItem`, rows of type `PenaltyIndex`: tendency, `minCount`, `maxCount` and the same two by monster                             |
| `weaken_item_penalties+0x00`             | u64                                             | weaken_item_penalties_in_desert_count   | Number of `weaken_item_penalties_in_desert`, `6` on client 3561                                                                           |
| `weaken_item_penalties+0x08`             | i32[weaken_item_penalties_in_desert_count][5]   | weaken_item_penalties_in_desert         | Sheet `WeakenItem`, rows of type `PenaltyIndexInDesert`                                                                                   |
| `weaken_item_penalties_in_desert+0x00`   | u64                                             | exp_down_penalties_count                | Number of `exp_down_penalties`, `4` on client 3561                                                                                        |
| `weaken_item_penalties_in_desert+0x08`   | i32[exp_down_penalties_count][5]                | exp_down_penalties                      | Sheet `ExpDown`, rows of type `PenaltyIndex`: tendency, `minDownRate`, `maxDownRate` and the same two by monster                          |
| `exp_down_penalties+0x00`                | u64                                             | exp_down_penalties_in_desert_count      | Number of `exp_down_penalties_in_desert`, `2` on client 3561                                                                              |
| `exp_down_penalties+0x08`                | i32[exp_down_penalties_in_desert_count][5]      | exp_down_penalties_in_desert            | Sheet `ExpDown`, rows of type `PenaltyIndexInDesert`                                                                                      |
| `exp_down_penalties_in_desert+0x00`      | u64                                             | auto_level_ups_count                    | Number of `auto_level_ups`, `100` on client 3561                                                                                          |
| `exp_down_penalties_in_desert+0x08`      | Auto Level Up[auto_level_ups_count]             | auto_level_ups                          | Sheet `AutoLevelUp`. See Auto Level Up                                                                                                    |

### Auto Level Up (24 bytes)

A row of the sheet `AutoLevelUp`.

| Offset  | Type     | Field           | Notes                                                 |
| ------- | -------- | --------------- | ----------------------------------------------------- |
| `+0x00` | i32      | level           |                                                       |
| `+0x04` | bytes[4] | padding_04      | Alignment before an i64, holds whatever was in memory |
| `+0x08` | i64      | increase_rate   |                                                       |
| `+0x10` | i32      | max_exp_percent |                                                       |
| `+0x14` | bytes[4] | padding_14      | Alignment of the row, holds whatever was in memory    |

### Guild Duel (variable: 61 bytes + entries)

The sheet `GuildDuel` and the tables after it.

| Offset                            | Type                                                 | Field                                                   | Notes                                                            |
| --------------------------------- | ---------------------------------------------------- | ------------------------------------------------------- | ---------------------------------------------------------------- |
| `+0x00`                           | u64                                                  | target_kill_counts_count                                | Number of `target_kill_counts`, `3` on client 3561               |
| `+0x08`                           | i32[target_kill_counts_count]                        | target_kill_counts                                      | `300, 600, 1000` on client 3561                                  |
| `target_kill_counts+0x00`         | u64                                                  | bettings_count                                          | Number of `bettings`, `5` on client 3561                         |
| `target_kill_counts+0x08`         | i32[bettings_count]                                  | bettings                                                | `3000000, 6000000, 10000000, 50000000, 100000000` on client 3561 |
| `bettings+0x00`                   | i32                                                  | min_target_kill_count                                   | `300` on client 3561, the smallest of `target_kill_counts`       |
| `bettings+0x04`                   | i32                                                  | max_betting                                             | `100000000` on client 3561, the largest of `bettings`            |
| `bettings+0x08`                   | u32                                                  | main_channel_spawn_options_count                        | Number of `main_channel_spawn_options`, `0` on client 3561       |
| `bettings+0x0C`                   | Main Channel Spawn[main_channel_spawn_options_count] | main_channel_spawn_options                              | Empty on client 3561                                             |
| `main_channel_spawn_options+0x00` | u32                                                  | extractions_count                                       | Number of `extractions`, `18` on client 3561                     |
| `main_channel_spawn_options+0x04` | Extraction[extractions_count]                        | extractions                                             | Sheet `Extraction`. See Extraction                               |
| `extractions+0x00`                | i16                                                  | item_market_cahs_item_sale_able_count_per_user          | Sheet `ItemMarketCashItemSaleOption`, `5` on client 3561         |
| `extractions+0x02`                | u8                                                   | item_market_cash_item_sale_able_count_reset_day_of_week | Sheet `ItemMarketCashItemSaleOption`, `6` on client 3561         |
| `extractions+0x03`                | i16                                                  | item_market_cash_item_sale_able_count_reset_hour        | Sheet `ItemMarketCashItemSaleOption`, `22` on client 3561        |
| `extractions+0x05`                | u64                                                  | battle_point_rewards_count                              | Number of `battle_point_rewards`, `24` on client 3561            |
| `extractions+0x0D`                | Point Reward[battle_point_rewards_count]             | battle_point_rewards                                    | Sheet `FamilyPointReward`. See Point Reward                      |
| `battle_point_rewards+0x00`       | u64                                                  | life_point_rewards_count                                | Number of `life_point_rewards`, `16` on client 3561              |
| `battle_point_rewards+0x08`       | Point Reward[life_point_rewards_count]               | life_point_rewards                                      | Sheet `FamilyPointReward`. See Point Reward                      |
| `life_point_rewards+0x00`         | u64                                                  | etc_point_rewards_count                                 | Number of `etc_point_rewards`, `18` on client 3561               |
| `life_point_rewards+0x08`         | Point Reward[etc_point_rewards_count]                | etc_point_rewards                                       | Sheet `FamilyPointReward`. See Point Reward                      |

### Main Channel Spawn (10 bytes)

A row of the sheet `MainChannelSpawnOption`. The list is empty on clients 1784 and 3561, so the u16
key is not confirmed for client 3561, which widened the other character keys.

| Offset  | Type | Field           | Notes         |
| ------- | ---- | --------------- | ------------- |
| `+0x00` | u16  | character_key   | Character key |
| `+0x02` | i32  | spawn_min_count |               |
| `+0x06` | i32  | spawn_max_count |               |

### Extraction (10 bytes)

A row of the sheet `Extraction`.

| Offset  | Type | Field      | Notes                                         |
| ------- | ---- | ---------- | --------------------------------------------- |
| `+0x00` | u8   | unknown_00 | `0` to `3` on client 3561. See Open Questions |
| `+0x01` | u8   | equip_type |                                               |
| `+0x02` | i64  | unknown_01 | `21` to `114` on client 3561                  |

### Point Reward (16 bytes)

A row of the sheet `FamilyPointReward`.

| Offset  | Type     | Field      | Notes                                                 |
| ------- | -------- | ---------- | ----------------------------------------------------- |
| `+0x00` | i32      | point      |                                                       |
| `+0x04` | bytes[4] | padding_04 | Alignment before an i64, holds whatever was in memory |
| `+0x08` | i64      | reward     |                                                       |

### Special Character (variable: 51 bytes + entries)

`EtcOption` columns, then the fairy and knowledge tables.

| Offset                      | Type                                            | Field                            | Notes                                                                                                                                                                                                                                                                                                         |
| --------------------------- | ----------------------------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                     | i64                                             | max_family_point_reward_money    | `10000000000` on client 3561, `1000000000` on client 1980                                                                                                                                                                                                                                                     |
| `+0x08`                     | i32                                             | special_character_level          | `62` on client 3561                                                                                                                                                                                                                                                                                           |
| `+0x0C`                     | i16                                             | special_character_skill_point    | `4000` on client 3561                                                                                                                                                                                                                                                                                         |
| `+0x0E`                     | i64                                             | special_character_support_silver | `100` on client 3561                                                                                                                                                                                                                                                                                          |
| `+0x16`                     | i32                                             | limit_fusion_skill_level         | `56` on client 3561                                                                                                                                                                                                                                                                                           |
| `+0x1A`                     | u8                                              | notify_packet_optimize           | `0` on client 3561                                                                                                                                                                                                                                                                                            |
| `+0x1B`                     | u64                                             | auto_skill_point_ups_count       | Number of `auto_skill_point_ups`, `2001` on client 3561                                                                                                                                                                                                                                                       |
| `+0x23`                     | Auto Skill Point Up[auto_skill_point_ups_count] | auto_skill_point_ups             | Sheet `AutoSkillPointUp`. See Auto Skill Point Up                                                                                                                                                                                                                                                             |
| `auto_skill_point_ups+0x00` | i32                                             | check_member_count               | `3` on client 3561                                                                                                                                                                                                                                                                                            |
| `auto_skill_point_ups+0x04` | u32                                             | fairy_debuff_items_count         | Number of `fairy_debuff_items`, `2` on client 3561                                                                                                                                                                                                                                                            |
| `auto_skill_point_ups+0x08` | Fairy Debuff Item[fairy_debuff_items_count]     | fairy_debuff_items               | Sheet `Fairy_UseItem_ByDebuff_Table`. See Fairy Debuff Item                                                                                                                                                                                                                                                   |
| `fairy_debuff_items+0x00`   | u32                                             | fairy_lanterns_count             | Number of `fairy_lanterns`, `20` on client 3561                                                                                                                                                                                                                                                               |
| `fairy_debuff_items+0x04`   | Fairy Lantern[fairy_lanterns_count]             | fairy_lanterns                   | Sheet `Fairy_Lantern_Table`. See Fairy Lantern                                                                                                                                                                                                                                                                |
| `fairy_lanterns+0x00`       | u32                                             | knowledge_point_buffs_count      | Number of `knowledge_point_buffs`, `12` on client 3561                                                                                                                                                                                                                                                        |
| `fairy_lanterns+0x04`       | i32[knowledge_point_buffs_count][3]             | knowledge_point_buffs            | `KnowledgePoint`, `BattleExpPercent` and `DropItemPercent`, `(10000, 0, 300000), (9000, 0, 270000), (8000, 0, 250000), (7000, 0, 230000), (6000, 0, 200000), (5000, 0, 180000), (4000, 0, 160000), (3000, 0, 140000), (2000, 0, 120000), (1500, 0, 100000), (1000, 0, 70000), (500, 0, 50000)` on client 3561 |

### Auto Skill Point Up (16 bytes)

A row of the sheet `AutoSkillPointUp`.

| Offset  | Type     | Field              | Notes                                                 |
| ------- | -------- | ------------------ | ----------------------------------------------------- |
| `+0x00` | i32      | index              | `0` to `2000`, the row number                         |
| `+0x04` | bytes[4] | padding_04         | Alignment before an i64, holds whatever was in memory |
| `+0x08` | i64      | increase_skill_exp | The column `IncreaseSkillEXP`                         |

### Fairy Debuff Item (8 bytes)

A row of the sheet `Fairy_UseItem_ByDebuff_Table`.

| Offset  | Type | Field    | Notes    |
| ------- | ---- | -------- | -------- |
| `+0x00` | u32  | buff_key | Buff key |
| `+0x04` | u32  | item_key | Item key |

### Fairy Lantern (6 bytes)

A row of the sheet `Fairy_Lantern_Table`.

| Offset  | Type | Field         | Notes                                                                                                                        |
| ------- | ---- | ------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `+0x00` | u32  | character_key | Character key, `55205` to `55240`, all of them characters named 테이 (client 3561)                                             |
| `+0x04` | u16  | pallete_index | The column `PalleteIndex`, one value per name: `0` 명랑한 테이, `1` 차분한 테이, `2` 새침한 테이, `3` 차가운 테이 and `4` plain 테이 (client 3561) |

### Drop Buffs (variable: 116 bytes + entries)

A list no loader names, the sheet `DropBuffByOccupySiege`, then 14 lists.

| Offset            | Type                        | Field                        | Notes                                                                                                                            |
| ----------------- | --------------------------- | ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`           | u32                         | unknown_00                   | Number of `unknown_04`, `0` on client 3561                                                                                       |
| `+0x04`           | Guild Incentive[unknown_00] | unknown_04                   | Empty on client 3561                                                                                                             |
| `unknown_04+0x00` | u32[14]                     | occupy_siege_item_drop_buffs | Sheet `DropBuffByOccupySiege`, `0, 500000, 500000, 500000, 500000, 0, 500000, 500000, 500000, 500000, 0, 0, 0, 0` on client 3561 |
| `unknown_04+0x38` | u32[14]                     | occupy_siege_etc_drop_buffs  | Sheet `DropBuffByOccupySiege`. All `0` on client 3561                                                                            |
| `unknown_04+0x70` | Key List[14]                | unknown_04_70                | Only entries 2 to 4 hold keys: `2, 6`, then `3, 8, 9`, then `1, 4, 7` (client 3561). See Open Questions                          |

### Guild Incentive (12 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | i64  | unknown_00 |       |
| `+0x08` | i32  | unknown_08 |       |

### Key List (variable: 8 bytes + keys)

One of the 14 lists at the end of the Drop Buffs.

| Offset  | Type            | Field      | Notes                                             |
| ------- | --------------- | ---------- | ------------------------------------------------- |
| `+0x00` | u64             | unknown_00 | Number of `unknown_08`, `0` to `3` on client 3561 |
| `+0x08` | u16[unknown_00] | unknown_08 | `1` to `9` on client 3561, no number in two lists |

### Siege Options (variable: 170 bytes + entries)

Columns of `SiegeOption`, `GuildOption`, `LocalizingOption` and `EtcOption`.

| Offset                   | Type                         | Field                                         | Notes                                                         |
| ------------------------ | ---------------------------- | --------------------------------------------- | ------------------------------------------------------------- |
| `+0x00`                  | i32                          | major_siege_attack_guild_reward_minimum       | `0` on client 3561                                            |
| `+0x04`                  | i32                          | major_siege_attack_guild_reward_maximum       | `200000` on client 3561                                       |
| `+0x08`                  | i32                          | major_siege_attack_guild_reward_rate_per_tick | `20000` on client 3561                                        |
| `+0x0C`                  | i64                          | major_siege_attack_guild_reward_tick_time     | `600` on client 3561                                          |
| `+0x14`                  | i64                          | siege_max_resource                            | `500` on client 3561                                          |
| `+0x1C`                  | u32                          | siege_keep_counts_count                       | Number of `siege_keep_counts`, `5` on client 3561             |
| `+0x20`                  | i32[siege_keep_counts_count] | siege_keep_counts                             | `0, 20000, 40000, 60000, 100000` on client 3561               |
| `siege_keep_counts+0x00` | i32                          | tutorial_level                                | Sheet `EtcOption`, `15` on client 3561                        |
| `siege_keep_counts+0x04` | Incentive Tax                | guild_incentive_tax_low                       | Sheet `GuildOption`. See Incentive Tax                        |
| `siege_keep_counts+0x10` | Incentive Tax                | guild_incentive_tax_high                      | Sheet `GuildOption`. See Incentive Tax                        |
| `siege_keep_counts+0x1C` | u8                           | guild_ware_house_slot_default                 | Sheet `BattleOption`, `9` on client 3561                      |
| `siege_keep_counts+0x1D` | f32                          | limit_defence_point                           | Sheet `EtcOption`, `0` on client 3561                         |
| `siege_keep_counts+0x21` | i64                          | main_link_class                               | A bit per class type, `32` on client 3561                     |
| `siege_keep_counts+0x29` | i32                          | main_link_character_exp_rate                  | Sheet `LocalizingOption`, `1000000` on client 3561            |
| `siege_keep_counts+0x2D` | i32                          | main_link_character_skill_exp_rate            | Sheet `LocalizingOption`, `1000000` on client 3561            |
| `siege_keep_counts+0x31` | i32                          | sub_link_character_level                      | Sheet `LocalizingOption`, `60` on client 3561                 |
| `siege_keep_counts+0x35` | i32                          | sub_link_character_exp_rate                   | Sheet `LocalizingOption`, `1000000` on client 3561            |
| `siege_keep_counts+0x39` | i32                          | sub_link_character_skill_exp_rate             | Sheet `LocalizingOption`, `1000000` on client 3561            |
| `siege_keep_counts+0x3D` | i64                          | max_volunteer_contract_amount                 | Sheet `GuildOption`, `10000000` on client 3561                |
| `siege_keep_counts+0x45` | i64                          | max_volunteer_contract_benefit                | Sheet `GuildOption`, `20000000` on client 3561                |
| `siege_keep_counts+0x4D` | i32                          | item_auction_minimum_bid_percent              | Sheet `EtcOption`, `10000` on client 3561                     |
| `siege_keep_counts+0x51` | i32                          | sail_folding_wind                             | Sheet `ServantOption`, `0` on client 3561                     |
| `siege_keep_counts+0x55` | i32                          | unknown_siege_keep_counts_55                  | `200000` on client 3561. See Open Questions                   |
| `siege_keep_counts+0x59` | i32                          | unknown_siege_keep_counts_59                  | `350` on client 3561. See Open Questions                      |
| `siege_keep_counts+0x5D` | i32                          | unknown_siege_keep_counts_5d                  | `200` on client 3561. See Open Questions                      |
| `siege_keep_counts+0x61` | i32                          | unknown_siege_keep_counts_61                  | `0` on client 3561. See Open Questions                        |
| `siege_keep_counts+0x65` | i32                          | unknown_siege_keep_counts_65                  | `100` on client 3561. See Open Questions                      |
| `siege_keep_counts+0x69` | i64                          | unknown_siege_keep_counts_69                  | `30000` on client 3561. See Open Questions                    |
| `siege_keep_counts+0x71` | u8                           | default_item_access_level                     | Sheet `BattleOption`, `0` on client 3561                      |
| `siege_keep_counts+0x72` | i32                          | guild_join_request_limit                      | Sheet `GuildOption`, `5` on client 3561                       |
| `siege_keep_counts+0x76` | i32                          | guild_advertise_reset_seconds                 | `guild_advertise_reset_time` times 60, `10800` on client 3561 |
| `siege_keep_counts+0x7A` | i32                          | guild_advertise_reset_time                    | Sheet `GuildOption`, `180` on client 3561                     |
| `siege_keep_counts+0x7E` | i32                          | fever_time_description                        | The column `FeverTime.Description`, `1000000` on client 3561  |
| `siege_keep_counts+0x82` | i32                          | unknown_siege_keep_counts_82                  | `0` on client 3561. See Open Questions                        |
| `siege_keep_counts+0x86` | i32                          | unknown_siege_keep_counts_86                  | `2000000` on client 3561. See Open Questions                  |

### Incentive Tax (12 bytes)

The two values of `GuildIncentiveTaxLow` or `GuildIncentiveTaxHigh`.

| Offset  | Type | Field                         | Notes                                       |
| ------- | ---- | ----------------------------- | ------------------------------------------- |
| `+0x00` | i64  | max_family_point_reward_money | `500000000` and `1000000000` on client 1784 |
| `+0x08` | i32  | unknown_08                    | `500000` and `700000` on client 1784        |

### Arena (variable: 68 bytes + region keys)

| Offset                                    | Type                                         | Field                                   | Notes                                                                                    |
| ----------------------------------------- | -------------------------------------------- | --------------------------------------- | ---------------------------------------------------------------------------------------- |
| `+0x00`                                   | i16                                          | pve_arena_limited_quest_group           | `3722` on client 3482                                                                    |
| `+0x02`                                   | i16                                          | pve_arena_limited_quest_id              | `26` on client 3482                                                                      |
| `+0x04`                                   | u32                                          | pve_arena_can_teleport_region_key_count | Number of `pve_arena_can_teleport_region_keys`, `19` on client 3482, `11` on client 1784 |
| `+0x08`                                   | u16[pve_arena_can_teleport_region_key_count] | pve_arena_can_teleport_region_keys      | Region keys, `5` to `1444` on client 3482, the sheet's 11 keys on client 1784            |
| `pve_arena_can_teleport_region_keys+0x00` | u32                                          | pve_arena_region_key_count              | Number of `pve_arena_region_keys`, `2` on client 3482                                    |
| `pve_arena_can_teleport_region_keys+0x04` | u16[pve_arena_region_key_count]              | pve_arena_region_keys                   | `950, 1070` on client 3482, region keys                                                  |
| `pve_arena_region_keys+0x00`              | f32[3]                                       | pvp_arena_return_position               | `140974, -763, 347416` on client 3482                                                    |
| `pve_arena_region_keys+0x0C`              | u64                                          | pvp_arena_battle_time                   | `180000` on client 3482                                                                  |
| `pve_arena_region_keys+0x14`              | f32[3]                                       | play_ground_enter_position              | `138476, 357, 337361` on client 3482                                                     |
| `pve_arena_region_keys+0x20`              | f32[3]                                       | pvp_arena_champion_position             | `137989, -1003, 345971` on client 3482                                                   |
| `pve_arena_region_keys+0x2C`              | f32[3]                                       | pvp_arena_challenger_position           | `137800, -1000, 347949` on client 3482                                                   |

### Horse Race (variable: 102 bytes + entries)

`EtcOption` columns, then the sheets `HorseRace_Setting` and `HorseRace_Reward`.

| Offset                      | Type                                        | Field                          | Notes                                                                                                                                   |
| --------------------------- | ------------------------------------------- | ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                     | u8                                          | shelter_count                  | Sheet `EtcOption`, `5` on client 3561                                                                                                   |
| `+0x01`                     | u8                                          | shelter_max_count              | Sheet `EtcOption`, `10` on client 3561                                                                                                  |
| `+0x02`                     | i64                                         | item_drop_increase_point_limit | Sheet `EtcOption`, `36000` on client 3561                                                                                               |
| `+0x0A`                     | i64                                         | item_drop_increase_cool_time   | Sheet `EtcOption`, `300` on client 3561                                                                                                 |
| `+0x12`                     | i64                                         | item_drop_increase_warning     | Sheet `EtcOption`, `60` on client 3561                                                                                                  |
| `+0x1A`                     | u32                                         | auto_life_level_up_count       | Number of `AutoLifeLevelUp` rows, a life level and rates by life type, `0` on clients 1784 and 3561, so the row layout is not confirmed |
| `+0x1E`                     | u32                                         | horse_speed_by_ranks_count     | Number of `horse_speed_by_ranks`, `10` on client 3561                                                                                   |
| `+0x22`                     | f32[horse_speed_by_ranks_count]             | horse_speed_by_ranks           | `0, 0, 0, 0, 0, 50, 75, 100, 125, 150` on client 3561, `0, 135, 225, 315` and on to `855` on client 1784                                |
| `horse_speed_by_ranks+0x00` | i64                                         | horse_race_end_time            | `600000` on client 3561                                                                                                                 |
| `horse_speed_by_ranks+0x08` | i64                                         | horse_race_wait_time           | `180000` on client 3561                                                                                                                 |
| `horse_speed_by_ranks+0x10` | i64                                         | horse_race_prepare_time        | `60000` on client 3561                                                                                                                  |
| `horse_speed_by_ranks+0x18` | i64                                         | horse_race_penalty_add_time    | `600000` on client 3561                                                                                                                 |
| `horse_speed_by_ranks+0x20` | i64                                         | horse_race_penalty_limit_time  | `3600000` on client 3561                                                                                                                |
| `horse_speed_by_ranks+0x28` | u32                                         | horse_race_rewards_count       | Number of `horse_race_rewards`, `11` on client 3561                                                                                     |
| `horse_speed_by_ranks+0x2C` | Horse Race Reward[horse_race_rewards_count] | horse_race_rewards             | Sheet `HorseRace_Reward`. See Horse Race Reward                                                                                         |
| `horse_race_rewards+0x00`   | i64                                         | back_on_track_cool_time        | `5000` on client 3561                                                                                                                   |
| `horse_race_rewards+0x08`   | i64                                         | vehicle_back_transport_price   | Sheet `ServantOption`, `100000` on client 3561                                                                                          |
| `horse_race_rewards+0x10`   | i64                                         | vehicle_back_transport_time    | Sheet `ServantOption`, `180` on client 3561                                                                                             |

### Horse Race Reward (16 bytes)

A row of the sheet `HorseRace_Reward`.

| Offset  | Type | Field      | Notes    |
| ------- | ---- | ---------- | -------- |
| `+0x00` | i32  | rank       |          |
| `+0x04` | u32  | item_key   | Item key |
| `+0x08` | i64  | item_count |          |

### Character Groups (variable: 4 bytes + entries)

The sheet `CharacterGroup`, turned around: one entry per character with its groups.

| Offset  | Type                                    | Field                  | Notes                                              |
| ------- | --------------------------------------- | ---------------------- | -------------------------------------------------- |
| `+0x00` | u32                                     | character_groups_count | Number of `character_groups`, `222` on client 3561 |
| `+0x04` | Character Group[character_groups_count] | character_groups       | See Character Group                                |

### Character Group (variable: 8 bytes + entries)

A character and the groups it belongs to in the sheet `CharacterGroup`.

| Offset  | Type             | Field         | Notes                                                                    |
| ------- | ---------------- | ------------- | ------------------------------------------------------------------------ |
| `+0x00` | u32              | character_key | Character key, unique in the list                                        |
| `+0x04` | u32              | group_count   | Number of `group_numbers`, `1` to `8` on client 3537                     |
| `+0x08` | u32[group_count] | group_numbers | `1, 4, 7` for character `9` on client 1784, `1000` alone on most entries |

### Guide Quests (variable: 32 bytes + entries)

`EtcOption` columns, `InteractionTitleKey` and `EtcQuestOption`.

| Offset                        | Type                                         | Field                             | Notes                                                                               |
| ----------------------------- | -------------------------------------------- | --------------------------------- | ----------------------------------------------------------------------------------- |
| `+0x00`                       | u32                                          | boss_alert_check_times_count      | Number of `boss_alert_check_times`, `4` on client 3561                              |
| `+0x04`                       | i32[boss_alert_check_times_count]            | boss_alert_check_times            | `0, 5, 15, 30` on client 3561                                                       |
| `boss_alert_check_times+0x00` | i32                                          | main_channel_set_cool_time        | Sheet `GuildOption`, `2592000` on client 3561                                       |
| `boss_alert_check_times+0x04` | i64                                          | unknown_boss_alert_check_times_04 | `300` on client 3561. See Open Questions                                            |
| `boss_alert_check_times+0x0C` | u32                                          | interaction_title_keys_count      | Number of `interaction_title_keys`, `3` on client 3561                              |
| `boss_alert_check_times+0x10` | Title Key List[interaction_title_keys_count] | interaction_title_keys            | See Title Key List                                                                  |
| `interaction_title_keys+0x00` | u32                                          | awaken_guide_quests_count         | Number of `awaken_guide_quests`, `3` on client 3561                                 |
| `interaction_title_keys+0x04` | u16[awaken_guide_quests_count][2]            | awaken_guide_quests               | Pairs of a quest group and a quest: `(368, 37), (369, 27), (371, 6)` on client 3561 |
| `awaken_guide_quests+0x00`    | u16[2]                                       | winter_mountain_start_quest_no    | Sheet `EtcQuestOption`. All `0` on client 3561                                      |
| `awaken_guide_quests+0x04`    | u16[2]                                       | winter_mountain_end_quest_no      | Sheet `EtcQuestOption`. All `0` on client 3561                                      |

### Title Key List (variable: 5 bytes + entries)

A row of the sheet `InteractionTitleKey`.

| Offset  | Type                 | Field           | Notes                  |
| ------- | -------------------- | --------------- | ---------------------- |
| `+0x00` | u8                   | title_type      |                        |
| `+0x01` | u32                  | title_key_count | Number of `title_keys` |
| `+0x05` | u32[title_key_count] | title_keys      |                        |

### Item Lists (variable: 39 bytes + entries)

The last `EtcOption` and `BattleOption` columns.

| Offset                        | Type                              | Field                        | Notes                                                                                |
| ----------------------------- | --------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`                       | f32[3]                            | quiz_teleport                | `183490.2, -5066.12, 404629.8` on client 3561                                        |
| `+0x0C`                       | i16                               | quiz_region                  | `433` on client 3561                                                                 |
| `+0x0E`                       | u32                               | vehicle_add_stat_items_count | Number of `vehicle_add_stat_items`, `5` on client 3561                               |
| `+0x12`                       | u32[vehicle_add_stat_items_count] | vehicle_add_stat_items       | Sheet `ServantOption`, Item keys, `50823, 50824, 50825, 50826, 50827` on client 3561 |
| `vehicle_add_stat_items+0x00` | u32                               | safe_zone_clock_items_count  | Number of `safe_zone_clock_items`, `0` on client 3561                                |
| `vehicle_add_stat_items+0x04` | u32[safe_zone_clock_items_count]  | safe_zone_clock_items        | Sheet `IsOnlySafeZoneClock`, Item keys. Empty on client 3561                         |
| `safe_zone_clock_items+0x00`  | u32                               | sp_change_items_count        | Number of `sp_change_items`, `115` on client 3561                                    |
| `safe_zone_clock_items+0x04`  | u32[sp_change_items_count]        | sp_change_items              | Sheet `SpChangeItemList`, Item keys, `19020` to `606080` on client 3561              |
| `sp_change_items+0x00`        | u8                                | unknown_sp_change_items_00   | `0` on client 3561. See Open Questions                                               |
| `sp_change_items+0x01`        | i32                               | fight_level_limit            | Sheet `BattleOption`, `20` on client 3561                                            |
| `sp_change_items+0x05`        | i32                               | dont_aggro_monster_lv_limit  | `30` on client 3561                                                                  |
| `sp_change_items+0x09`        | i32                               | pvp_resist_rate              | Sheet `BattleOption`, `800000` on client 3561                                        |

### Record End (variable: 255 bytes + entries)

Columns that came after client 1784, most of them from `EtcOption`. See Field Names and Open Questions.

| Offset                  | Type                        | Field                          | Notes                                                                                                                                                                                      |
| ----------------------- | --------------------------- | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `+0x00`                 | i64[2]                      | agris_field_max_times          | `3900000, 1000` on client 3561: the sheet's two values times 1000                                                                                                                          |
| `+0x10`                 | u16[2]                      | marny_wave_condition           | A quest group and a quest, `7548, 2` on client 3561                                                                                                                                        |
| `+0x14`                 | i16                         | hadum_field_enter_action_delay | `10` on client 3561                                                                                                                                                                        |
| `+0x16`                 | u32                         | exchange_light_stone_item_key  | Item key, `766042` (Purified Lightstone) on client 3561, what the lightstone exchange gives                                                                                          |
| `+0x1A`                 | u32[4][2]                   | purify_light_stone_item_keys   | Item keys: an Imperfect Lightstone and the one it is purified to, for Fire, Earth, Wind and Flora, `(766104, 766001), (766105, 766011), (766106, 766021), (766107, 766031)` on client 3561 |
| `+0x3A`                 | i64                         | unknown_3a                     | `3000` on client 3561. See Open Questions                                                                                                                                                  |
| `+0x42`                 | i64                         | unknown_42                     | `8000` on client 3561. See Open Questions                                                                                                                                                  |
| `+0x4A`                 | u8[3]                       | unknown_4a                     | `15, 175, 0` on client 3561. See Open Questions                                                                                                                                            |
| `+0x4D`                 | u16[11]                     | unknown_4d                     | `1, 999, 999, 999, 999, 999, 1, 999, 1, 3, 999` on client 3561. See Open Questions                                                                                                         |
| `+0x63`                 | u8                          | unknown_63                     | `22` on client 3561. See Open Questions                                                                                                                                                    |
| `+0x64`                 | i32                         | unknown_64                     | `200000` on client 3561. See Open Questions                                                                                                                                                |
| `+0x68`                 | u32                         | unknown_68                     | Number of `unknown_6c`, `1` on client 3561                                                                                                                                                 |
| `+0x6C`                 | u16[unknown_68][2]          | unknown_6c                     | `(181, 182)` on client 3561. See Open Questions                                                                                                                                            |
| `unknown_6c+0x00`       | i32[7]                      | unknown_6c_00                  | `11548, 170000, 410000, 1000000, 200, 482, 1176` on client 3561. See Open Questions                                                                                                        |
| `unknown_6c+0x1C`       | u32                         | unknown_6c_1c                  | Item key, `820905` (Dehkia's Light) on client 3561                                                                                                                                         |
| `unknown_6c+0x20`       | i64[3]                      | unknown_6c_20                  | `60, 5000, 5000` on client 3561. See Open Questions                                                                                                                                        |
| `unknown_6c+0x38`       | i32                         | unknown_6c_38                  | `5` on client 3561. See Open Questions                                                                                                                                                     |
| `unknown_6c+0x3C`       | i64                         | unknown_6c_3c                  | `2000000000` on client 3561. See Open Questions                                                                                                                                            |
| `unknown_6c+0x44`       | u32                         | unknown_6c_44                  | Number of `unknown_6c_48`, `1` on client 3561                                                                                                                                              |
| `unknown_6c+0x48`       | Tool Item[unknown_6c_44]    | unknown_6c_48                  | See Tool Item, `(40, 16141)` on client 3561                                                                                                                                                |
| `unknown_6c_48+0x00`    | u32                         | unknown_6c_48_00               | Number of `unknown_6c_48_04`, `6` on client 3561                                                                                                                                           |
| `unknown_6c_48+0x04`    | Tool Item[unknown_6c_48_00] | unknown_6c_48_04               | See Tool Item, `(0, 16133), (1, 16134), (2, 16135), (3, 16136), (4, 16137), (5, 16138)` on client 3561                                                                                     |
| `unknown_6c_48_04+0x00` | u32                         | unknown_6c_48_04_00            | `56284` on client 3561. See Open Questions                                                                                                                                                 |
| `unknown_6c_48_04+0x04` | u16                         | unknown_6c_48_04_04            | `44775` on client 3561. See Open Questions                                                                                                                                                 |
| `unknown_6c_48_04+0x06` | i32[2]                      | unknown_6c_48_04_06            | `1000000, 900000` on client 3561. See Open Questions                                                                                                                                       |
| `unknown_6c_48_04+0x0E` | u8                          | unknown_6c_48_04_0e            | `0` on client 3561. See Open Questions                                                                                                                                                     |
| `unknown_6c_48_04+0x0F` | i32[2]                      | unknown_6c_48_04_0f            | `30, 30` on client 3561. See Open Questions                                                                                                                                                |
| `unknown_6c_48_04+0x17` | i64[2]                      | unknown_6c_48_04_17            | `5000000, 1200` on client 3561. See Open Questions                                                                                                                                         |
| `unknown_6c_48_04+0x27` | f32                         | unknown_6c_48_04_27            | `0.085` on client 3561. See Open Questions                                                                                                                                                 |
| `unknown_6c_48_04+0x2B` | i32                         | unknown_6c_48_04_2b            | `200000` on client 3561. See Open Questions                                                                                                                                                |
| `unknown_6c_48_04+0x2F` | i64                         | unknown_6c_48_04_2f            | `25000000` on client 3561. See Open Questions                                                                                                                                              |
| `unknown_6c_48_04+0x37` | i32                         | unknown_6c_48_04_37            | `20` on client 3561. See Open Questions                                                                                                                                                    |
| `unknown_6c_48_04+0x3B` | f32[3]                      | unknown_6c_48_04_3b            | `3400, 3200, -800` on client 3561. See Open Questions                                                                                                                                      |

### Tool Item (5 bytes)

A number and an item. The first list holds only the Fishing Rod, the second the six gathering tools.

| Offset  | Type | Field      | Notes                                                                                                         |
| ------- | ---- | ---------- | ------------------------------------------------------------------------------------------------------------- |
| `+0x00` | u8   | unknown_00 | `40` in the first list, `0` to `5` in the second (client 3561)                                                |
| `+0x01` | u32  | unknown_01 | Item key, `16141` in the first list, `16133` (Lumbering Axe) to `16138` (Pickaxe) in the second (client 3561) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                         |
| ------- | ------------------ | ------------ | ------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `21` on client 3482, `1579` on client 1784 |
| `+0x04` | pstr[string_count] | strings      | Every `*_ref` field is an index into `strings`                |

## Layout 25

Client 3561 widened the character keys to u32:
`desert_storm_shielder_character_keys` in the Etc Option and the keys of the
Fairy Lantern and Character Group lists. An i32 comes right before the Arena
and an i64 near the end of the record.

### Servant Option (variable: 350 bytes + revive costs)

| Offset              | Type                   | Field                                               | Notes                                                                                |
| ------------------- | ---------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`             | u64                    | mating_time                                         |                                                                                      |
| `+0x08`             | u64                    | mating_regist_time                                  |                                                                                      |
| `+0x10`             | i32                    | taming_rate                                         |                                                                                      |
| `+0x14`             | i32                    | taming_value                                        |                                                                                      |
| `+0x18`             | u32                    | elephant_taming_item_key                            |                                                                                      |
| `+0x1C`             | i32                    | elephant_taming_value                               |                                                                                      |
| `+0x20`             | i32                    | elephant_taming_rate                                |                                                                                      |
| `+0x24`             | i32                    | elephant_taming_fail_rate                           |                                                                                      |
| `+0x28`             | i32                    | taming_max_level                                    |                                                                                      |
| `+0x2C`             | u64                    | market_regist_time                                  |                                                                                      |
| `+0x34`             | i64                    | vehicle_seal_cost                                   |                                                                                      |
| `+0x3C`             | i64                    | vehicle_recovery_cost                               |                                                                                      |
| `+0x44`             | i32                    | vehicle_mating_mp                                   |                                                                                      |
| `+0x48`             | i64                    | vehicle_sell_cost                                   |                                                                                      |
| `+0x50`             | i64                    | vehicle_emission_experience                         |                                                                                      |
| `+0x58`             | i16                    | stable_slot_limit                                   |                                                                                      |
| `+0x5A`             | i32                    | discount_percent_for_servant_mating_place           |                                                                                      |
| `+0x5E`             | i32                    | discount_percent_for_servant_imprint                |                                                                                      |
| `+0x62`             | i64                    | taming_life_experience                              |                                                                                      |
| `+0x6A`             | i64                    | vehicle_level_up_life_experience                    |                                                                                      |
| `+0x72`             | i64                    | register_delay_from_mating                          |                                                                                      |
| `+0x7A`             | i64                    | register_delay_from_market                          |                                                                                      |
| `+0x82`             | i64                    | vehicle_self_mating_price                           |                                                                                      |
| `+0x8A`             | f32                    | vehicle_add_exp_by_training                         |                                                                                      |
| `+0x8E`             | i32                    | vehicle_add_taming_by_training                      |                                                                                      |
| `+0x92`             | i32                    | vehicle_learn_skill_add_rate_from_imprint           |                                                                                      |
| `+0x96`             | f32                    | vehicle_seal_distance                               |                                                                                      |
| `+0x9A`             | f32                    | idle_vehicle_seal_distance                          |                                                                                      |
| `+0x9E`             | i64                    | idle_vehicle_seal_time                              |                                                                                      |
| `+0xA6`             | i32                    | vehicle_decrease_cost_by_mating_count               |                                                                                      |
| `+0xAA`             | i32                    | vehicle_decrease_cost_by_mating_clear               |                                                                                      |
| `+0xAE`             | i32                    | vehicle_decrease_cost_by_dead_clear                 |                                                                                      |
| `+0xB2`             | i32                    | vehicle_learn_skill_by_level                        |                                                                                      |
| `+0xB6`             | i32                    | vehicle_skill_change_value                          |                                                                                      |
| `+0xBA`             | i32                    | vehicle_min_price                                   |                                                                                      |
| `+0xBE`             | i32                    | vehicle_max_price                                   |                                                                                      |
| `+0xC2`             | i32                    | vehicle_change_form_with_skill_rate                 |                                                                                      |
| `+0xC6`             | i64                    | vehicle_change_form_with_skill_vary_experience      |                                                                                      |
| `+0xCE`             | i32                    | vehicle_register_price_rate                         |                                                                                      |
| `+0xD2`             | i64                    | skill_exp_training_time                             |                                                                                      |
| `+0xDA`             | i64                    | stallion_skill_exp_training_time                    |                                                                                      |
| `+0xE2`             | u32                    | exchange_elephant_item                              |                                                                                      |
| `+0xE6`             | i32                    | down_grade_from_dead_count                          |                                                                                      |
| `+0xEA`             | u64                    | unseal_delay_time                                   |                                                                                      |
| `+0xF2`             | f32                    | pc_room_whistle_distance                            |                                                                                      |
| `+0xF6`             | i32                    | pc_room_whistle_type                                |                                                                                      |
| `+0xFA`             | i32                    | add_percent_for_stallion_market_price               |                                                                                      |
| `+0xFE`             | i32                    | add_percent_for_stallion_mating_market_price        |                                                                                      |
| `+0x102`            | i32                    | stallion_child_base_skill_add_rate                  |                                                                                      |
| `+0x106`            | i32                    | stallion_training_complete_required_experience      |                                                                                      |
| `+0x10A`            | i32                    | nine_tier_horse_acquisition_rate                    |                                                                                      |
| `+0x10E`            | i32                    | stallion_training_skill_default_rate                |                                                                                      |
| `+0x112`            | i32                    | stallion_training_skill_add_rate                    |                                                                                      |
| `+0x116`            | u32                    | stallion_training_complete_required_item            |                                                                                      |
| `+0x11A`            | i64                    | stallion_training_complete_required_item_count      |                                                                                      |
| `+0x122`            | u32                    | prevent_stallion_training_skill_exp_down_item       |                                                                                      |
| `+0x126`            | i64                    | prevent_stallion_training_skill_exp_down_item_count |                                                                                      |
| `+0x12E`            | i32                    | prevent_stallion_training_skill_exp_down_item_rate  |                                                                                      |
| `+0x132`            | u64                    | revive_cost_count                                   |                                                                                      |
| `+0x13A`            | i64[revive_cost_count] | revive_costs                                        |                                                                                      |
| `revive_costs+0x00` | i64                    | clear_guild_servant_dead_count_cost                 |                                                                                      |
| `revive_costs+0x08` | u64                    | unknown_revive_costs_08                             |                                                                                      |
| `revive_costs+0x10` | u32                    | fantasy_upgrade_need_item_key                       | Item key, `757008` (Mythical Censer) on client 3482                                  |
| `revive_costs+0x14` | i64                    | fantasy_upgrade_item_max_count                      | `1` on client 3482                                                                   |
| `revive_costs+0x1C` | i32                    | fantasy_upgrade_item_success_rate                   | `3` on client 3482                                                                   |
| `revive_costs+0x20` | i32                    | fantasy_upgrade_max_success_rate                    | `30000` on client 3482                                                               |

## Layout 24

The character keys are u16. The i32 before the Arena and the i64 near the end
of the record are not there.

### File Layout

| Offset                    | Type                   | Field                                     | Notes                                                |
| ------------------------- | ---------------------- | ----------------------------------------- | ---------------------------------------------------- |
| `+0x00`                   | char[4]                | magic                                     | ASCII `PABR`                                         |
| `+0x04`                   | bytes[36]              | unknown_04                                | All `0` on client 3537. See Open Questions           |
| `+0x28`                   | i64                    | inn_rental_time                           | `216000` on client 3537                              |
| `+0x30`                   | i16                    | inn_room_service_time                     | `1` on client 3537                                   |
| `+0x32`                   | bytes[10]              | unknown_32                                | All `0` on client 3537. See Open Questions           |
| `+0x3C`                   | u32                    | summon_monster_count_limit                | `10` on client 3537                                  |
| `+0x40`                   | f32                    | max_decreasable_hp_by_damage_rate_module  | `2000` on client 3537                                |
| `+0x44`                   | i32                    | max_decreasable_mp_by_damage_rate_module  | `1500` on client 3537                                |
| `+0x48`                   | i32                    | monster_power_in_night                    | `0` on client 3537                                   |
| `+0x4C`                   | i32                    | monster_experience_in_night               | `1500000` on client 3537                             |
| `+0x50`                   | i32                    | monster_drop_rate_in_night                | `100000` on client 3537                              |
| `+0x54`                   | u8                     | use_channel_instance                      | `0` on client 3537                                   |
| `+0x55`                   | u64                    | saving_buff_time                          | `10000` on client 3537                               |
| `+0x5D`                   | u64                    | saving_cool_time                          | `60000` on client 3537                               |
| `+0x65`                   | i64                    | trade_summary_interval                    | `0` on client 3537                                   |
| `+0x6D`                   | i32                    | collect_spawn_percent_in_server_beginning | `0` on client 3537                                   |
| `+0x71`                   | i64                    | collect_awake_delay                       | `0` on client 3537                                   |
| `+0x79`                   | i32                    | collect_spawn_percent_for_delay           | `0` on client 3537                                   |
| `+0x7D`                   | u8                     | authentic_password_limit                  | `3` on client 3537                                   |
| `+0x7E`                   | u8                     | password_length_min                       | `6` on client 3537                                   |
| `+0x7F`                   | u8                     | password_length_max                       | `12` on client 3537                                  |
| `+0x80`                   | u32                    | revival_product_no                        | `5017` on client 3537                                |
| `+0x84`                   | u64                    | rescue_cool_time                          | `1800000` on client 3537                             |
| `+0x8C`                   | u32                    | final_level_up_condition_ref              | Index into `strings`, `0` on client 3537             |
| `+0x90`                   | u64                    | mail_remain_time                          | `864000` on client 3537                              |
| `+0x98`                   | u64                    | unknown_98                                | `259200` on client 3537                              |
| `+0xA0`                   | i64                    | reset_awakening_need_exp                  | `31000000` on client 3537                            |
| `+0xA8`                   | u8                     | expired_tent_check_day                    | `28` on client 3537                                  |
| `+0xA9`                   | i32                    | random_pv_rate                            | `0` on client 3537                                   |
| `+0xAD`                   | i32                    | pvp_pv_rate                               | `0` on client 3537                                   |
| `+0xB1`                   | i32                    | pvp_dv_rate_for_test_server               | `0` on client 3537                                   |
| `+0xB5`                   | i32                    | pvp_class_balance_rate                    | `0` on client 3537                                   |
| `+0xB9`                   | i32                    | random_add_damage_rate                    | `0` on client 3537                                   |
| `+0xBD`                   | i32                    | attack_to_servant_rate                    | `100000` on client 3537                              |
| `+0xC1`                   | u32                    | re_awakening_item_key                     | Item key, `44195` on client 3537                     |
| `+0xC5`                   | f32[2000]              | reboot_bonus_dd_from_stat                 | By AP, `0` to `347` on client 3537                   |
| `+0x2005`                 | f32[2000]              | reboot_bonus_mon_dd_from_stat             | By AP against monsters, `0` to `2328` on client 3537 |
| `+0x3F45`                 | f32[2000]              | reboot_bonus_pv_from_stat                 | By DP, `0` to `154` on client 3537                   |
| `+0x5E85`                 | f32[2000]              | unknown_5e85                              | All `0` on client 3537. See Open Questions           |
| `+0x7DC5`                 | f32[2000]              | unknown_7dc5                              | All `0` on client 3537. See Open Questions           |
| `+0x9D05`                 | i32[2000]              | reboot_bonus_damage_resistance            | By DP, in millionths, `0` to `300000` on client 3537 |
| `+0xBC45`                 | Unknown Lists          | unknown_lists                             | See Unknown Lists                                    |
| `unknown_lists+0x00`      | Servant Option         | servant_option                            | See Servant Option                                   |
| `servant_option+0x00`     | Movement Verify Option | movement_verify_option                    | See Movement Verify Option                           |
| `servant_option+0x72`     | Etc Option             | etc_option                                | See Etc Option                                       |
| `etc_option+0x00`         | Translate Stat         | translate_stat                            | See Translate Stat                                   |
| `etc_option+0xAF0`        | Guild Option           | guild_option                              | See Guild Option                                     |
| `guild_option+0x00`       | Local Market Price     | local_market_price                        | See Local Market Price                               |
| `local_market_price+0x00` | Item Market            | item_market                               | See Item Market                                      |
| `local_market_price+0x53` | Balance Lists          | balance_lists                             | See Balance Lists                                    |
| `balance_lists+0x00`      | Rate Options           | rate_options                              | See Rate Options                                     |
| `balance_lists+0x90`      | Localizing Option      | localizing_option                         | See Localizing Option                                |
| `localizing_option+0x00`  | Service Options        | service_options                           | See Service Options                                  |
| `service_options+0x00`    | Class Options          | class_options                             | See Class Options                                    |
| `class_options+0x00`      | Penalty Lists          | penalty_lists                             | See Penalty Lists                                    |
| `penalty_lists+0x00`      | Guild Duel             | guild_duel                                | See Guild Duel                                       |
| `guild_duel+0x00`         | Special Character      | special_character                         | See Special Character                                |
| `special_character+0x00`  | Drop Buffs             | drop_buffs                                | See Drop Buffs                                       |
| `drop_buffs+0x00`         | Siege Options          | siege_options                             | See Siege Options                                    |
| `siege_options+0x00`      | Arena                  | arena                                     | See Arena                                            |
| `arena+0x00`              | Horse Race             | horse_race                                | See Horse Race                                       |
| `horse_race+0x00`         | Character Groups       | character_groups                          | See Character Groups                                 |
| `character_groups+0x00`   | Guide Quests           | guide_quests                              | See Guide Quests                                     |
| `guide_quests+0x00`       | Item Lists             | item_lists                                | See Item Lists                                       |
| `item_lists+0x00`         | Record End             | record_end                                | See Record End                                       |
| `record_end+0x00`         | String Table           | string_table                              | See String Table                                     |
| `EOF-0x08`                | u32                    | table_start                               | Offset of the string table                           |
| `EOF-0x04`                | u32                    | zero                                      | Always `0`                                           |

### Etc Option (variable: 459 bytes + keys and values)

| Offset                                      | Type                                           | Field                                          | Notes                                                                   |
| ------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- | ----------------------------------------------------------------------- |
| `+0x00`                                     | u64                                            | house_auction_sale_time                        | `86400000` on client 3537                                               |
| `+0x08`                                     | u32                                            | tutorial_condition_ref                         | Index into `strings`, `1` on client 3537                                |
| `+0x0C`                                     | i32                                            | delivery_price_per_distance                    | `100` on client 3537                                                    |
| `+0x10`                                     | i32                                            | delivery_link_node_penalty                     | `3000000` on client 3537                                                |
| `+0x14`                                     | i32                                            | delivery_trade_penalty                         | `3` on client 3537                                                      |
| `+0x18`                                     | i32                                            | delivery_packing_weight                        | `500000` on client 3537                                                 |
| `+0x1C`                                     | f32                                            | trade_distance_vehicle                         | `3000` on client 3537                                                   |
| `+0x20`                                     | f32                                            | trade_distance_ship                            | `30000` on client 3537                                                  |
| `+0x24`                                     | i32                                            | working_base_work_time                         | `600000` on client 3537                                                 |
| `+0x28`                                     | i32                                            | working_base_work_time_for_house               | `300000` on client 3537                                                 |
| `+0x2C`                                     | i32                                            | npc_upgrade_time                               | `28800000` on client 3537                                               |
| `+0x30`                                     | i32                                            | npc_house_party_time                           | `600000` on client 3537                                                 |
| `+0x34`                                     | i64                                            | npc_working_exp                                | `10` on client 3537                                                     |
| `+0x3C`                                     | i64                                            | npc_working_time_exp                           | `1` on client 3537                                                      |
| `+0x44`                                     | i64                                            | npc_working_time_rate                          | `50` on client 3537                                                     |
| `+0x4C`                                     | i64                                            | npc_working_harvesting_exp                     | `3` on client 3537                                                      |
| `+0x54`                                     | i32                                            | npc_worker_min_max_price_percent               | `0` on client 3537                                                      |
| `+0x58`                                     | i64                                            | npc_worker_upgrade_point_price                 | `300000` on client 3537                                                 |
| `+0x60`                                     | u64                                            | npc_worker_auction_expire_time                 | `86400000` on client 3537                                               |
| `+0x68`                                     | i32                                            | guild_house_craft_max_working_count            | `200` on client 3537                                                    |
| `+0x6C`                                     | u32                                            | working_trash_exchange_keys_count              | Number of `working_trash_exchange_keys`, `0` on client 3537             |
| `+0x70`                                     | u16[working_trash_exchange_keys_count]         | working_trash_exchange_keys                    | Empty on client 3537                                                    |
| `working_trash_exchange_keys+0x00`          | i32                                            | weaken_item_rate_in_siege                      | `330000` on client 3537                                                 |
| `working_trash_exchange_keys+0x04`          | i64                                            | detect_player_price                            | `10000` on client 3537                                                  |
| `working_trash_exchange_keys+0x0C`          | i32                                            | tendency_from_seal                             | `-2000` on client 3537                                                  |
| `working_trash_exchange_keys+0x10`          | i32                                            | tendency_from_trade                            | `-5000` on client 3537                                                  |
| `working_trash_exchange_keys+0x14`          | u8                                             | is_check_for_operation                         | `0` on client 3537                                                      |
| `working_trash_exchange_keys+0x15`          | u8                                             | is_calculate_interior_point_all                | `0` on client 3537                                                      |
| `working_trash_exchange_keys+0x16`          | i16                                            | limited_bid_count_for_house_auction            | `3` on client 3537                                                      |
| `working_trash_exchange_keys+0x18`          | f32                                            | add_hit_by_knowledge                           | `6` on client 3537                                                      |
| `working_trash_exchange_keys+0x1C`          | f32                                            | guard_pvp_rate                                 | `2.4` on client 3537                                                    |
| `working_trash_exchange_keys+0x20`          | f32                                            | guard_rate                                     | `1` on client 3537                                                      |
| `working_trash_exchange_keys+0x24`          | f32                                            | guard_pvp_rate_in_battle_royal                 | `2` on client 3537                                                      |
| `working_trash_exchange_keys+0x28`          | i16                                            | collect_consume_wp                             | `1` on client 3537                                                      |
| `working_trash_exchange_keys+0x2A`          | f32                                            | quote_view_consume_wp                          | `1500000` on client 3537                                                |
| `working_trash_exchange_keys+0x2E`          | i32                                            | unknown_working_trash_exchange_keys_2e         | `1000000` on client 3537                                                |
| `working_trash_exchange_keys+0x32`          | i32                                            | unknown_working_trash_exchange_keys_32         | `500000` on client 3537                                                 |
| `working_trash_exchange_keys+0x36`          | i32                                            | world_chat_condition                           | `99` on client 3537                                                     |
| `working_trash_exchange_keys+0x3A`          | i32                                            | max_endurance_increase_rate                    | `100000` on client 3537                                                 |
| `working_trash_exchange_keys+0x3E`          | i32                                            | trade_bonus_exp_percent                        | `200` on client 3537                                                    |
| `working_trash_exchange_keys+0x42`          | i32                                            | trade_bonus_gold_percent                       | `68` on client 3537                                                     |
| `working_trash_exchange_keys+0x46`          | i32                                            | max_distance_bonus                             | `1500000` on client 3537                                                |
| `working_trash_exchange_keys+0x4A`          | u64                                            | catch_resistance_time                          | `12000` on client 3537                                                  |
| `working_trash_exchange_keys+0x52`          | i32                                            | catch_resistance_rate                          | `30000` on client 3537                                                  |
| `working_trash_exchange_keys+0x56`          | i32                                            | catch_resistance_extra_rate                    | `5000000` on client 3537                                                |
| `working_trash_exchange_keys+0x5A`          | i32                                            | reduce_repair_price_for_seal                   | `670000` on client 3537                                                 |
| `working_trash_exchange_keys+0x5E`          | i32                                            | endurance_decrease_percent_equip_item_for_seal | `500000` on client 3537                                                 |
| `working_trash_exchange_keys+0x62`          | u16                                            | worker_shop_consume_wp                         | `5` on client 3537                                                      |
| `working_trash_exchange_keys+0x64`          | u16                                            | world_item_market_consume_wp                   | `1` on client 3537                                                      |
| `working_trash_exchange_keys+0x66`          | i32                                            | trade_game_bonus_percent                       | `50000` on client 3537                                                  |
| `working_trash_exchange_keys+0x6A`          | u16                                            | trade_game_consume_wp                          | `5` on client 3537                                                      |
| `working_trash_exchange_keys+0x6C`          | i32                                            | trade_game_try_count                           | `3` on client 3537                                                      |
| `working_trash_exchange_keys+0x70`          | i32                                            | trade_game_goal_interval                       | `3` on client 3537                                                      |
| `working_trash_exchange_keys+0x74`          | u16                                            | other_region_trade_graph_show_wp               | `1` on client 3537                                                      |
| `working_trash_exchange_keys+0x76`          | i32                                            | territory_supply_max_sell_rate                 | `2500000` on client 3537                                                |
| `working_trash_exchange_keys+0x7A`          | i32                                            | trade_supply_max_sell_rate                     | `2500000` on client 3537                                                |
| `working_trash_exchange_keys+0x7E`          | u32                                            | dyeing_combine_item                            | Item key, `17030` on client 3537                                        |
| `working_trash_exchange_keys+0x82`          | f32                                            | camp_bottom_scale                              | `-0.4` on client 3537                                                   |
| `working_trash_exchange_keys+0x86`          | f32                                            | camp_slope_limit                               | `120` on client 3537                                                    |
| `working_trash_exchange_keys+0x8A`          | f32                                            | camp_area_scale                                | `1.8` on client 3537                                                    |
| `working_trash_exchange_keys+0x8E`          | f32                                            | tent_slope_limit                               | `100` on client 3537                                                    |
| `working_trash_exchange_keys+0x92`          | u16                                            | day_random_shop_consume_wp                     | `10` on client 3537                                                     |
| `working_trash_exchange_keys+0x94`          | i32                                            | free_revival_level                             | `20` on client 3537                                                     |
| `working_trash_exchange_keys+0x98`          | f32                                            | fishing_add_rate                               | `2.5` on client 3537                                                    |
| `working_trash_exchange_keys+0x9C`          | i32                                            | fishing_decrease_endurance_rate                | `900000` on client 3537                                                 |
| `working_trash_exchange_keys+0xA0`          | i32                                            | fishing_decrease_endurance_rate_add_per_level  | `5000` on client 3537                                                   |
| `working_trash_exchange_keys+0xA4`          | i32                                            | fishing_minimum_decrease_endurance_rate        | `400000` on client 3537                                                 |
| `working_trash_exchange_keys+0xA8`          | u32                                            | alchemy_residue_item_key                       | Item key, `9725` on client 3537                                         |
| `working_trash_exchange_keys+0xAC`          | i32                                            | alchemy_residue_error_count                    | `3` on client 3537                                                      |
| `working_trash_exchange_keys+0xB0`          | u32                                            | cook_residue_item_key                          | Item key, `9724` on client 3537                                         |
| `working_trash_exchange_keys+0xB4`          | i32                                            | cook_residue_error_count                       | `3` on client 3537                                                      |
| `working_trash_exchange_keys+0xB8`          | i32                                            | node_increase_item_drop_percent                | `50000` on client 3537                                                  |
| `working_trash_exchange_keys+0xBC`          | i32                                            | unknown_working_trash_exchange_keys_bc         | `5000` on client 3537                                                   |
| `working_trash_exchange_keys+0xC0`          | i32                                            | unknown_working_trash_exchange_keys_c0         | `2000000` on client 3537                                                |
| `working_trash_exchange_keys+0xC4`          | i16                                            | supply_shop_interval                           | `3` on client 3537                                                      |
| `working_trash_exchange_keys+0xC6`          | i32                                            | supply_shop_refresh_percent                    | `100` on client 3537                                                    |
| `working_trash_exchange_keys+0xCA`          | i16                                            | territory_supply_shop_interval                 | `4` on client 3537                                                      |
| `working_trash_exchange_keys+0xCC`          | i32[8]                                         | alchemy_stone_up_grade_rate                    | `3000, 1000, 750, 2000, 800, 700, 500, 0` on client 3537                |
| `working_trash_exchange_keys+0xEC`          | u32                                            | pruning                                        | `57965` on client 3537                                                  |
| `working_trash_exchange_keys+0xF0`          | u32                                            | catchbug                                       | `57966` on client 3537                                                  |
| `working_trash_exchange_keys+0xF4`          | u32                                            | prevent_downgrade_item_key                     | Item key, `16080` on client 3537                                        |
| `working_trash_exchange_keys+0xF8`          | u32                                            | promotion_enchant_item_key                     | Item key, `721003` on client 3537                                       |
| `working_trash_exchange_keys+0xFC`          | i32                                            | accessory_broken_rate                          | `400000` on client 3537                                                 |
| `working_trash_exchange_keys+0x100`         | i32                                            | min_random_price                               | `1000000` on client 3537                                                |
| `working_trash_exchange_keys+0x104`         | i32                                            | added_pet_collect_drop_rate                    | `-700000` on client 3537                                                |
| `working_trash_exchange_keys+0x108`         | u8                                             | commerce_type_for_trade_game                   | `7` on client 3537                                                      |
| `working_trash_exchange_keys+0x109`         | i32                                            | commerce_type_for_trade_game_percent           | `2000000` on client 3537                                                |
| `working_trash_exchange_keys+0x10D`         | u64                                            | world_chat_item_key_count                      | Number of `world_chat_item_keys`, `2` on client 3537                    |
| `working_trash_exchange_keys+0x115`         | u32[world_chat_item_key_count]                 | world_chat_item_keys                           | Item keys, `17645, 18851` on client 3537                                |
| `world_chat_item_keys+0x00`                 | u64                                            | desert_storm_shielder_character_key_count      | Number of `desert_storm_shielder_character_keys`, `1` on client 3537    |
| `world_chat_item_keys+0x08`                 | u16[desert_storm_shielder_character_key_count] | desert_storm_shielder_character_keys           | `910` on client 3537                                                    |
| `desert_storm_shielder_character_keys+0x00` | u32                                            | resist_desert_count                            | Number of `resist_desert`, `6` on client 3537                           |
| `desert_storm_shielder_character_keys+0x04` | u32[resist_desert_count]                       | resist_desert                                  | Item keys, `16012, 16016, 18858, 608814, 750567, 751503` on client 3537 |
| `resist_desert+0x00`                        | u64                                            | add_resist_value_count                         | Number of `add_resist_values`, `6` on client 3537                       |
| `resist_desert+0x08`                        | i32[add_resist_value_count]                    | add_resist_values                              | `1, 1, 1, 1, 1, 1` on client 3537                                       |
| `add_resist_values+0x00`                    | u64                                            | keep_resist_time                               | `5000` on client 3537                                                   |
| `add_resist_values+0x08`                    | u64                                            | ignore_resist_overlap_time                     | `1000` on client 3537                                                   |
| `add_resist_values+0x10`                    | i32                                            | comeback_standard_time                         | `720` on client 3537                                                    |
| `add_resist_values+0x14`                    | i32                                            | manufacture_cook_validity_time                 | `20` on client 3537                                                     |
| `add_resist_values+0x18`                    | i32                                            | manufacture_cook_add_exp                       | `20` on client 3537                                                     |
| `add_resist_values+0x1C`                    | i32                                            | item_upgrade_need_count_percent                | `200000` on client 3537                                                 |
| `add_resist_values+0x20`                    | i32                                            | vehicle_transport_price                        | Sheet `ServantOption`, `100000` on client 3537                          |
| `add_resist_values+0x24`                    | i32                                            | vehicle_transport_time                         | Sheet `ServantOption`, `180` on client 3537                             |
| `add_resist_values+0x28`                    | i16                                            | decrease_max_endurance_to_upgrade_item         | `0` on client 3537                                                      |
| `add_resist_values+0x2A`                    | i64                                            | keep_random_item_time                          | `900` on client 3537                                                    |

### Fairy Lantern (4 bytes)

A row of the sheet `Fairy_Lantern_Table`.

| Offset  | Type | Field         | Notes                                                                                                                        |
| ------- | ---- | ------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | Character key, `55205` to `55240`, all of them characters named 테이 (client 3561)                                             |
| `+0x02` | u16  | pallete_index | The column `PalleteIndex`, one value per name: `0` 명랑한 테이, `1` 차분한 테이, `2` 새침한 테이, `3` 차가운 테이 and `4` plain 테이 (client 3561) |

### Character Group (variable: 6 bytes + entries)

A character and the groups it belongs to in the sheet `CharacterGroup`.

| Offset  | Type             | Field         | Notes                                                                    |
| ------- | ---------------- | ------------- | ------------------------------------------------------------------------ |
| `+0x00` | u16              | character_key | Character key, unique in the list                                        |
| `+0x02` | u32              | group_count   | Number of `group_numbers`, `1` to `8` on client 3537                     |
| `+0x06` | u32[group_count] | group_numbers | `1, 4, 7` for character `9` on client 1784, `1000` alone on most entries |

### Siege Options (variable: 166 bytes + entries)

Columns of `SiegeOption`, `GuildOption`, `LocalizingOption` and `EtcOption`.

| Offset                   | Type                         | Field                                         | Notes                                                         |
| ------------------------ | ---------------------------- | --------------------------------------------- | ------------------------------------------------------------- |
| `+0x00`                  | i32                          | major_siege_attack_guild_reward_minimum       | `0` on client 3537                                            |
| `+0x04`                  | i32                          | major_siege_attack_guild_reward_maximum       | `200000` on client 3537                                       |
| `+0x08`                  | i32                          | major_siege_attack_guild_reward_rate_per_tick | `20000` on client 3537                                        |
| `+0x0C`                  | i64                          | major_siege_attack_guild_reward_tick_time     | `600` on client 3537                                          |
| `+0x14`                  | i64                          | siege_max_resource                            | `500` on client 3537                                          |
| `+0x1C`                  | u32                          | siege_keep_counts_count                       | Number of `siege_keep_counts`, `5` on client 3537             |
| `+0x20`                  | i32[siege_keep_counts_count] | siege_keep_counts                             | `0, 20000, 40000, 60000, 100000` on client 3537               |
| `siege_keep_counts+0x00` | i32                          | tutorial_level                                | Sheet `EtcOption`, `15` on client 3537                        |
| `siege_keep_counts+0x04` | Incentive Tax                | guild_incentive_tax_low                       | Sheet `GuildOption`. See Incentive Tax                        |
| `siege_keep_counts+0x10` | Incentive Tax                | guild_incentive_tax_high                      | Sheet `GuildOption`. See Incentive Tax                        |
| `siege_keep_counts+0x1C` | u8                           | guild_ware_house_slot_default                 | Sheet `BattleOption`, `9` on client 3537                      |
| `siege_keep_counts+0x1D` | f32                          | limit_defence_point                           | Sheet `EtcOption`, `0` on client 3537                         |
| `siege_keep_counts+0x21` | i64                          | main_link_class                               | A bit per class type, `32` on client 3537                     |
| `siege_keep_counts+0x29` | i32                          | main_link_character_exp_rate                  | Sheet `LocalizingOption`, `1000000` on client 3537            |
| `siege_keep_counts+0x2D` | i32                          | main_link_character_skill_exp_rate            | Sheet `LocalizingOption`, `1000000` on client 3537            |
| `siege_keep_counts+0x31` | i32                          | sub_link_character_level                      | Sheet `LocalizingOption`, `60` on client 3537                 |
| `siege_keep_counts+0x35` | i32                          | sub_link_character_exp_rate                   | Sheet `LocalizingOption`, `1000000` on client 3537            |
| `siege_keep_counts+0x39` | i32                          | sub_link_character_skill_exp_rate             | Sheet `LocalizingOption`, `1000000` on client 3537            |
| `siege_keep_counts+0x3D` | i64                          | max_volunteer_contract_amount                 | Sheet `GuildOption`, `10000000` on client 3537                |
| `siege_keep_counts+0x45` | i64                          | max_volunteer_contract_benefit                | Sheet `GuildOption`, `20000000` on client 3537                |
| `siege_keep_counts+0x4D` | i32                          | item_auction_minimum_bid_percent              | Sheet `EtcOption`, `10000` on client 3537                     |
| `siege_keep_counts+0x51` | i32                          | sail_folding_wind                             | Sheet `ServantOption`, `0` on client 3537                     |
| `siege_keep_counts+0x55` | i32                          | unknown_siege_keep_counts_55                  | `200000` on client 3537. See Open Questions                   |
| `siege_keep_counts+0x59` | i32                          | unknown_siege_keep_counts_59                  | `350` on client 3537. See Open Questions                      |
| `siege_keep_counts+0x5D` | i32                          | unknown_siege_keep_counts_5d                  | `200` on client 3537. See Open Questions                      |
| `siege_keep_counts+0x61` | i32                          | unknown_siege_keep_counts_61                  | `0` on client 3537. See Open Questions                        |
| `siege_keep_counts+0x65` | i32                          | unknown_siege_keep_counts_65                  | `100` on client 3537. See Open Questions                      |
| `siege_keep_counts+0x69` | i64                          | unknown_siege_keep_counts_69                  | `30000` on client 3537. See Open Questions                    |
| `siege_keep_counts+0x71` | u8                           | default_item_access_level                     | Sheet `BattleOption`, `0` on client 3537                      |
| `siege_keep_counts+0x72` | i32                          | guild_join_request_limit                      | Sheet `GuildOption`, `5` on client 3537                       |
| `siege_keep_counts+0x76` | i32                          | guild_advertise_reset_seconds                 | `guild_advertise_reset_time` times 60, `10800` on client 3537 |
| `siege_keep_counts+0x7A` | i32                          | guild_advertise_reset_time                    | Sheet `GuildOption`, `180` on client 3537                     |
| `siege_keep_counts+0x7E` | i32                          | fever_time_description                        | The column `FeverTime.Description`, `500000` on client 3537   |
| `siege_keep_counts+0x82` | i32                          | unknown_siege_keep_counts_82                  | `0` on client 3537. See Open Questions                        |

### Record End (variable: 247 bytes + entries)

Columns that came after client 1784, most of them from `EtcOption`. See Field Names and Open Questions.

| Offset                  | Type                        | Field                          | Notes                                                                                                                                                                                      |
| ----------------------- | --------------------------- | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `+0x00`                 | i64[2]                      | agris_field_max_times          | `3900000, 1000` on client 3537: the sheet's two values times 1000                                                                                                                          |
| `+0x10`                 | u16[2]                      | marny_wave_condition           | A quest group and a quest, `7548, 2` on client 3537                                                                                                                                        |
| `+0x14`                 | i16                         | hadum_field_enter_action_delay | `10` on client 3537                                                                                                                                                                        |
| `+0x16`                 | u32                         | exchange_light_stone_item_key  | Item key, `766042` (Purified Lightstone) on client 3537, what the lightstone exchange gives                                                                                          |
| `+0x1A`                 | u32[4][2]                   | purify_light_stone_item_keys   | Item keys: an Imperfect Lightstone and the one it is purified to, for Fire, Earth, Wind and Flora, `(766104, 766001), (766105, 766011), (766106, 766021), (766107, 766031)` on client 3537 |
| `+0x3A`                 | i64                         | unknown_3a                     | `3000` on client 3537. See Open Questions                                                                                                                                                  |
| `+0x42`                 | i64                         | unknown_42                     | `8000` on client 3537. See Open Questions                                                                                                                                                  |
| `+0x4A`                 | u8[3]                       | unknown_4a                     | `15, 175, 0` on client 3537. See Open Questions                                                                                                                                            |
| `+0x4D`                 | u16[11]                     | unknown_4d                     | `1, 999, 999, 999, 999, 999, 1, 999, 1, 3, 999` on client 3537. See Open Questions                                                                                                         |
| `+0x63`                 | u8                          | unknown_63                     | `22` on client 3537. See Open Questions                                                                                                                                                    |
| `+0x64`                 | i32                         | unknown_64                     | `200000` on client 3537. See Open Questions                                                                                                                                                |
| `+0x68`                 | u32                         | unknown_68                     | Number of `unknown_6c`, `1` on client 3537                                                                                                                                                 |
| `+0x6C`                 | u16[unknown_68][2]          | unknown_6c                     | `(181, 182)` on client 3537. See Open Questions                                                                                                                                            |
| `unknown_6c+0x00`       | i32[7]                      | unknown_6c_00                  | `11548, 170000, 410000, 1000000, 200, 482, 1176` on client 3537. See Open Questions                                                                                                        |
| `unknown_6c+0x1C`       | u32                         | unknown_6c_1c                  | Item key, `820905` (Dehkia's Light) on client 3537                                                                                                                                         |
| `unknown_6c+0x20`       | i64[3]                      | unknown_6c_20                  | `60, 5000, 5000` on client 3537. See Open Questions                                                                                                                                        |
| `unknown_6c+0x38`       | i32                         | unknown_6c_38                  | `5` on client 3537. See Open Questions                                                                                                                                                     |
| `unknown_6c+0x3C`       | i64                         | unknown_6c_3c                  | `2000000000` on client 3537. See Open Questions                                                                                                                                            |
| `unknown_6c+0x44`       | u32                         | unknown_6c_44                  | Number of `unknown_6c_48`, `1` on client 3537                                                                                                                                              |
| `unknown_6c+0x48`       | Tool Item[unknown_6c_44]    | unknown_6c_48                  | See Tool Item, `(40, 16141)` on client 3537                                                                                                                                                |
| `unknown_6c_48+0x00`    | u32                         | unknown_6c_48_00               | Number of `unknown_6c_48_04`, `6` on client 3537                                                                                                                                           |
| `unknown_6c_48+0x04`    | Tool Item[unknown_6c_48_00] | unknown_6c_48_04               | See Tool Item, `(0, 16133), (1, 16134), (2, 16135), (3, 16136), (4, 16137), (5, 16138)` on client 3537                                                                                     |
| `unknown_6c_48_04+0x00` | u32                         | unknown_6c_48_04_00            | `56284` on client 3537. See Open Questions                                                                                                                                                 |
| `unknown_6c_48_04+0x04` | u16                         | unknown_6c_48_04_04            | `44775` on client 3537. See Open Questions                                                                                                                                                 |
| `unknown_6c_48_04+0x06` | i32[2]                      | unknown_6c_48_04_06            | `1000000, 900000` on client 3537. See Open Questions                                                                                                                                       |
| `unknown_6c_48_04+0x0E` | u8                          | unknown_6c_48_04_0e            | `0` on client 3537. See Open Questions                                                                                                                                                     |
| `unknown_6c_48_04+0x0F` | i32[2]                      | unknown_6c_48_04_0f            | `30, 30` on client 3537. See Open Questions                                                                                                                                                |
| `unknown_6c_48_04+0x17` | i64[2]                      | unknown_6c_48_04_17            | `5000000, 1200` on client 3537. See Open Questions                                                                                                                                         |
| `unknown_6c_48_04+0x27` | f32                         | unknown_6c_48_04_27            | `0.085` on client 3537. See Open Questions                                                                                                                                                 |
| `unknown_6c_48_04+0x2B` | i32                         | unknown_6c_48_04_2b            | `200000` on client 3537. See Open Questions                                                                                                                                                |
| `unknown_6c_48_04+0x2F` | i32                         | unknown_6c_48_04_37            | `20` on client 3537. See Open Questions                                                                                                                                                    |
| `unknown_6c_48_04+0x33` | f32[3]                      | unknown_6c_48_04_3b            | `3400, 3200, -800` on client 3537. See Open Questions                                                                                                                                      |

## Layout 23

Layout 24 with the region keys of the sheet `ExceptionWay` in the Record End.
They are on clients 3464 to 3483. Client 3537 is the first one I have without
them.

### File Layout

| Offset                    | Type                   | Field                                     | Notes                                                   |
| ------------------------- | ---------------------- | ----------------------------------------- | ------------------------------------------------------- |
| `+0x00`                   | char[4]                | magic                                     | ASCII `PABR`                                            |
| `+0x04`                   | bytes[36]              | unknown_04                                | All `0` on client 3482. See Open Questions              |
| `+0x28`                   | i64                    | inn_rental_time                           | `216000` on client 3482: the sheet's `3600` times 60    |
| `+0x30`                   | i16                    | inn_room_service_time                     | `1` on client 3482                                      |
| `+0x32`                   | bytes[10]              | unknown_32                                | All `0` on client 3482. See Open Questions              |
| `+0x3C`                   | u32                    | summon_monster_count_limit                | `10` on client 3482                                     |
| `+0x40`                   | f32                    | max_decreasable_hp_by_damage_rate_module  | `2000` on client 3482                                   |
| `+0x44`                   | i32                    | max_decreasable_mp_by_damage_rate_module  | `1500` on client 3482                                   |
| `+0x48`                   | i32                    | monster_power_in_night                    | `0` on client 3482                                      |
| `+0x4C`                   | i32                    | monster_experience_in_night               | `1500000` on client 3482                                |
| `+0x50`                   | i32                    | monster_drop_rate_in_night                | `100000` on client 3482                                 |
| `+0x54`                   | u8                     | use_channel_instance                      | `0` on client 3482                                      |
| `+0x55`                   | u64                    | saving_buff_time                          | `10000` on client 3482                                  |
| `+0x5D`                   | u64                    | saving_cool_time                          | `60000` on client 3482                                  |
| `+0x65`                   | i64                    | trade_summary_interval                    | `0` on client 3482                                      |
| `+0x6D`                   | i32                    | collect_spawn_percent_in_server_beginning | `0` on client 3482                                      |
| `+0x71`                   | i64                    | collect_awake_delay                       | `0` on client 3482                                      |
| `+0x79`                   | i32                    | collect_spawn_percent_for_delay           | `0` on client 3482                                      |
| `+0x7D`                   | u8                     | authentic_password_limit                  | `3` on client 3482                                      |
| `+0x7E`                   | u8                     | password_length_min                       | `6` on client 3482                                      |
| `+0x7F`                   | u8                     | password_length_max                       | `12` on client 3482                                     |
| `+0x80`                   | u32                    | revival_product_no                        | `5017` on client 3482                                   |
| `+0x84`                   | u64                    | rescue_cool_time                          | `1800000` on client 3482                                |
| `+0x8C`                   | u32                    | final_level_up_condition_ref              | Index into `strings`, string `0` (`"0"`) on client 3482 |
| `+0x90`                   | u64                    | mail_remain_time                          | `864000` on client 3482                                 |
| `+0x98`                   | u64                    | unknown_98                                | `259200` on client 3482. See Open Questions             |
| `+0xA0`                   | i64                    | reset_awakening_need_exp                  | `31000000` on client 3482                               |
| `+0xA8`                   | u8                     | expired_tent_check_day                    | `28` on client 3482, `14` on client 3283                |
| `+0xA9`                   | i32                    | random_pv_rate                            | `0` on client 3482                                      |
| `+0xAD`                   | i32                    | pvp_pv_rate                               | `0` on client 3482                                      |
| `+0xB1`                   | i32                    | pvp_dv_rate_for_test_server               | `0` on client 3482                                      |
| `+0xB5`                   | i32                    | pvp_class_balance_rate                    | `0` on client 3482                                      |
| `+0xB9`                   | i32                    | random_add_damage_rate                    | `0` on client 3482                                      |
| `+0xBD`                   | i32                    | attack_to_servant_rate                    | `100000` on client 3482                                 |
| `+0xC1`                   | u32                    | re_awakening_item_key                     | Item key, `44195` (Memory Fragment) on client 3482      |
| `+0xC5`                   | f32[2000]              | reboot_bonus_dd_from_stat                 | By AP, `0` to `347` on client 3482                      |
| `+0x2005`                 | f32[2000]              | reboot_bonus_mon_dd_from_stat             | By AP against monsters, `0` to `2328` on client 3482    |
| `+0x3F45`                 | f32[2000]              | reboot_bonus_pv_from_stat                 | By DP, `0` to `154` on client 3482                      |
| `+0x5E85`                 | f32[2000]              | unknown_5e85                              | All `0` on client 3482. See Open Questions              |
| `+0x7DC5`                 | f32[2000]              | unknown_7dc5                              | All `0` on client 3482. See Open Questions              |
| `+0x9D05`                 | i32[2000]              | reboot_bonus_damage_resistance            | By DP, in millionths, `0` to `300000` on client 3482    |
| `+0xBC45`                 | Unknown Lists          | unknown_lists                             | See Unknown Lists                                       |
| `unknown_lists+0x00`      | Servant Option         | servant_option                            | See Servant Option                                      |
| `servant_option+0x00`     | Movement Verify Option | movement_verify_option                    | See Movement Verify Option                              |
| `servant_option+0x72`     | Etc Option             | etc_option                                | See Etc Option                                          |
| `etc_option+0x00`         | Translate Stat         | translate_stat                            | See Translate Stat                                      |
| `etc_option+0xAF0`        | Guild Option           | guild_option                              | See Guild Option                                        |
| `guild_option+0x00`       | Local Market Price     | local_market_price                        | See Local Market Price                                  |
| `local_market_price+0x00` | Item Market            | item_market                               | See Item Market                                         |
| `local_market_price+0x53` | Balance Lists          | balance_lists                             | See Balance Lists                                       |
| `balance_lists+0x00`      | Rate Options           | rate_options                              | See Rate Options                                        |
| `balance_lists+0x90`      | Localizing Option      | localizing_option                         | See Localizing Option                                   |
| `localizing_option+0x00`  | Service Options        | service_options                           | See Service Options                                     |
| `service_options+0x00`    | Class Options          | class_options                             | See Class Options                                       |
| `class_options+0x00`      | Penalty Lists          | penalty_lists                             | See Penalty Lists                                       |
| `penalty_lists+0x00`      | Guild Duel             | guild_duel                                | See Guild Duel                                          |
| `guild_duel+0x00`         | Special Character      | special_character                         | See Special Character                                   |
| `special_character+0x00`  | Drop Buffs             | drop_buffs                                | See Drop Buffs                                          |
| `drop_buffs+0x00`         | Siege Options          | siege_options                             | See Siege Options                                       |
| `siege_options+0x00`      | Arena                  | arena                                     | See Arena                                               |
| `arena+0x00`              | Horse Race             | horse_race                                | See Horse Race                                          |
| `horse_race+0x00`         | Character Groups       | character_groups                          | See Character Groups                                    |
| `character_groups+0x00`   | Guide Quests           | guide_quests                              | See Guide Quests                                        |
| `guide_quests+0x00`       | Item Lists             | item_lists                                | See Item Lists                                          |
| `item_lists+0x00`         | Record End             | record_end                                | See Record End                                          |
| `record_end+0x00`         | String Table           | string_table                              | See String Table                                        |
| `EOF-0x08`                | u32                    | table_start                               | Offset of the string table                              |
| `EOF-0x04`                | u32                    | zero                                      | Always `0`                                              |

### Record End (variable: 251 bytes + entries)

Columns that came after client 1784, most of them from `EtcOption`. See Field Names and Open Questions.

| Offset                           | Type                                 | Field                           | Notes                                                                                                                                                                                      |
| -------------------------------- | ------------------------------------ | ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `+0x00`                          | i64[2]                               | agris_field_max_times           | `3900000, 1000` on client 3482: the sheet's two values times 1000                                                                                                                          |
| `+0x10`                          | u16[2]                               | marny_wave_condition            | A quest group and a quest, `7548, 2` on client 3482                                                                                                                                        |
| `+0x14`                          | u32                                  | exception_way_region_keys_count | Number of `exception_way_region_keys`, `29` on client 3482                                                                                                                                 |
| `+0x18`                          | u16[exception_way_region_keys_count] | exception_way_region_keys       | Sheet `ExceptionWay`, region keys in ascending order, `433` to `1103` on client 3482                                                                                                       |
| `exception_way_region_keys+0x00` | i16                                  | hadum_field_enter_action_delay  | `10` on client 3482                                                                                                                                                                        |
| `exception_way_region_keys+0x02` | u32                                  | exchange_light_stone_item_key   | Item key, `766042` (Purified Lightstone) on client 3482, what the lightstone exchange gives                                                                                          |
| `exception_way_region_keys+0x06` | u32[4][2]                            | purify_light_stone_item_keys    | Item keys: an Imperfect Lightstone and the one it is purified to, for Fire, Earth, Wind and Flora, `(766104, 766001), (766105, 766011), (766106, 766021), (766107, 766031)` on client 3482 |
| `exception_way_region_keys+0x26` | i64                                  | unknown_3a                      | `3000` on client 3482. See Open Questions                                                                                                                                                  |
| `exception_way_region_keys+0x2E` | i64                                  | unknown_42                      | `8000` on client 3482. See Open Questions                                                                                                                                                  |
| `exception_way_region_keys+0x36` | u8[3]                                | unknown_4a                      | `15, 175, 0` on client 3482. See Open Questions                                                                                                                                            |
| `exception_way_region_keys+0x39` | u16[11]                              | unknown_4d                      | `1, 999, 999, 999, 999, 999, 1, 999, 1, 3, 999` on client 3482. See Open Questions                                                                                                         |
| `exception_way_region_keys+0x4F` | u8                                   | unknown_63                      | `22` on client 3482. See Open Questions                                                                                                                                                    |
| `exception_way_region_keys+0x50` | i32                                  | unknown_64                      | `200000` on client 3482. See Open Questions                                                                                                                                                |
| `exception_way_region_keys+0x54` | u32                                  | unknown_68                      | Number of `unknown_6c`, `1` on client 3482                                                                                                                                                 |
| `exception_way_region_keys+0x58` | u16[unknown_68][2]                   | unknown_6c                      | `(181, 182)` on client 3482. See Open Questions                                                                                                                                            |
| `unknown_6c+0x00`                | i32[7]                               | unknown_6c_00                   | `11548, 170000, 410000, 1000000, 200, 482, 1176` on client 3482. See Open Questions                                                                                                        |
| `unknown_6c+0x1C`                | u32                                  | unknown_6c_1c                   | Item key, `820905` (Dehkia's Light) on client 3482                                                                                                                                         |
| `unknown_6c+0x20`                | i64[3]                               | unknown_6c_20                   | `60, 5000, 5000` on client 3482. See Open Questions                                                                                                                                        |
| `unknown_6c+0x38`                | i32                                  | unknown_6c_38                   | `5` on client 3482. See Open Questions                                                                                                                                                     |
| `unknown_6c+0x3C`                | i64                                  | unknown_6c_3c                   | `2000000000` on client 3482. See Open Questions                                                                                                                                            |
| `unknown_6c+0x44`                | u32                                  | unknown_6c_44                   | Number of `unknown_6c_48`, `1` on client 3482                                                                                                                                              |
| `unknown_6c+0x48`                | Tool Item[unknown_6c_44]             | unknown_6c_48                   | See Tool Item, `(40, 16141)` on client 3482                                                                                                                                                |
| `unknown_6c_48+0x00`             | u32                                  | unknown_6c_48_00                | Number of `unknown_6c_48_04`, `6` on client 3482                                                                                                                                           |
| `unknown_6c_48+0x04`             | Tool Item[unknown_6c_48_00]          | unknown_6c_48_04                | See Tool Item, `(0, 16133), (1, 16134), (2, 16135), (3, 16136), (4, 16137), (5, 16138)` on client 3482                                                                                     |
| `unknown_6c_48_04+0x00`          | u32                                  | unknown_6c_48_04_00             | `56284` on client 3482. See Open Questions                                                                                                                                                 |
| `unknown_6c_48_04+0x04`          | u16                                  | unknown_6c_48_04_04             | `44775` on client 3482. See Open Questions                                                                                                                                                 |
| `unknown_6c_48_04+0x06`          | i32[2]                               | unknown_6c_48_04_06             | `1000000, 900000` on client 3482. See Open Questions                                                                                                                                       |
| `unknown_6c_48_04+0x0E`          | u8                                   | unknown_6c_48_04_0e             | `0` on client 3482. See Open Questions                                                                                                                                                     |
| `unknown_6c_48_04+0x0F`          | i32[2]                               | unknown_6c_48_04_0f             | `30, 30` on client 3482. See Open Questions                                                                                                                                                |
| `unknown_6c_48_04+0x17`          | i64[2]                               | unknown_6c_48_04_17             | `5000000, 1200` on client 3482. See Open Questions                                                                                                                                         |
| `unknown_6c_48_04+0x27`          | f32                                  | unknown_6c_48_04_27             | `0.085` on client 3482. See Open Questions                                                                                                                                                 |
| `unknown_6c_48_04+0x2B`          | i32                                  | unknown_6c_48_04_2b             | `200000` on client 3482. See Open Questions                                                                                                                                                |
| `unknown_6c_48_04+0x2F`          | i32                                  | unknown_6c_48_04_37             | `20` on client 3482. See Open Questions                                                                                                                                                    |
| `unknown_6c_48_04+0x33`          | f32[3]                               | unknown_6c_48_04_3b             | `3400, 3200, -800` on client 3482. See Open Questions                                                                                                                                      |

## Layout 22

The Layout 24 head and runs without the Unknown Lists block. The record past
the `MovementVerifyOption` run is one byte run here.

### File Layout

| Offset                   | Type                   | Field                                     | Notes                                                                 |
| ------------------------ | ---------------------- | ----------------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                  | char[4]                | magic                                     | ASCII `PABR`                                                          |
| `+0x04`                  | bytes[36]              | unknown_04                                | All `0` on client 3454                                                |
| `+0x28`                  | i64                    | inn_rental_time                           | `216000` on client 3454                                               |
| `+0x30`                  | i16                    | inn_room_service_time                     | `1` on client 3454                                                    |
| `+0x32`                  | bytes[10]              | unknown_32                                | All `0` on client 3454                                                |
| `+0x3C`                  | u32                    | summon_monster_count_limit                | `10` on client 3454                                                   |
| `+0x40`                  | f32                    | max_decreasable_hp_by_damage_rate_module  | `2000` on client 3454                                                 |
| `+0x44`                  | i32                    | max_decreasable_mp_by_damage_rate_module  | `1500` on client 3454                                                 |
| `+0x48`                  | i32                    | monster_power_in_night                    | `0` on client 3454                                                    |
| `+0x4C`                  | i32                    | monster_experience_in_night               | `1500000` on client 3454                                              |
| `+0x50`                  | i32                    | monster_drop_rate_in_night                | `100000` on client 3454                                               |
| `+0x54`                  | u8                     | use_channel_instance                      | `0` on client 3454                                                    |
| `+0x55`                  | u64                    | saving_buff_time                          | `10000` on client 3454                                                |
| `+0x5D`                  | u64                    | saving_cool_time                          | `60000` on client 3454                                                |
| `+0x65`                  | i64                    | trade_summary_interval                    | `0` on client 3454                                                    |
| `+0x6D`                  | i32                    | collect_spawn_percent_in_server_beginning | `0` on client 3454                                                    |
| `+0x71`                  | i64                    | collect_awake_delay                       | `0` on client 3454                                                    |
| `+0x79`                  | i32                    | collect_spawn_percent_for_delay           | `0` on client 3454                                                    |
| `+0x7D`                  | u8                     | authentic_password_limit                  | `3` on client 3454                                                    |
| `+0x7E`                  | u8                     | password_length_min                       | `6` on client 3454                                                    |
| `+0x7F`                  | u8                     | password_length_max                       | `12` on client 3454                                                   |
| `+0x80`                  | u32                    | revival_product_no                        | `5017` on client 3454                                                 |
| `+0x84`                  | u64                    | rescue_cool_time                          | `1800000` on client 3454                                              |
| `+0x8C`                  | u32                    | final_level_up_condition_ref              | Index into `strings`                                                  |
| `+0x90`                  | u64                    | mail_remain_time                          | `864000` on client 3454                                               |
| `+0x98`                  | u64                    | unknown_98                                | `259200` on client 3454                                               |
| `+0xA0`                  | i64                    | reset_awakening_need_exp                  | `31000000` on client 3454                                             |
| `+0xA8`                  | u8                     | expired_tent_check_day                    | `28` on client 3454                                                   |
| `+0xA9`                  | i32                    | random_pv_rate                            | `0` on client 3454                                                    |
| `+0xAD`                  | i32                    | pvp_pv_rate                               | `0` on client 3454                                                    |
| `+0xB1`                  | i32                    | pvp_dv_rate_for_test_server               | `0` on client 3454                                                    |
| `+0xB5`                  | i32                    | pvp_class_balance_rate                    | `0` on client 3454                                                    |
| `+0xB9`                  | i32                    | random_add_damage_rate                    | `0` on client 3454                                                    |
| `+0xBD`                  | i32                    | attack_to_servant_rate                    | `100000` on client 3454                                               |
| `+0xC1`                  | u32                    | re_awakening_item_key                     | Item key, `44195` on client 3454                                      |
| `+0xC5`                  | f32[2000]              | reboot_bonus_dd_from_stat                 | By AP, `0` to `347` on client 3454                                    |
| `+0x2005`                | f32[2000]              | reboot_bonus_mon_dd_from_stat             | By AP against monsters, `0` to `2328` on client 3454                  |
| `+0x3F45`                | f32[2000]              | reboot_bonus_pv_from_stat                 | By DP, `0` to `154` on client 3454                                    |
| `+0x5E85`                | f32[2000]              | unknown_5e85                              | All `0` on client 3454. See Open Questions                            |
| `+0x7DC5`                | f32[2000]              | unknown_7dc5                              | All `0` on client 3454. See Open Questions                            |
| `+0x9D05`                | i32[2000]              | reboot_bonus_damage_resistance            | By DP, in millionths, `0` to `300000` on client 3454                  |
| `+0xBC45`                | Servant Option         | servant_option                            | See Servant Option                                                    |
| `servant_option+0x00`    | Movement Verify Option | movement_verify_option                    | See Movement Verify Option                                            |
| `servant_option+0x72`    | bytes[73814]           | unknown_servant_option_72                 | The rest of the record up to the string table, see Runs Past the Head |
| `servant_option+0x120C8` | String Table           | string_table                              | See String Table                                                      |
| `EOF-0x08`               | u32                    | table_start                               | Offset of the string table                                            |
| `EOF-0x04`               | u32                    | zero                                      | Always `0`                                                            |

## Layout 21

The Layout 22 head with `percent_damage_pv_rate` after
`summon_monster_count_limit`, and the stat bonus sheets of the older clients in
front of the six arrays that replace them.

### File Layout

| Offset                   | Type                   | Field                                     | Notes                                                                 |
| ------------------------ | ---------------------- | ----------------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                  | char[4]                | magic                                     | ASCII `PABR`                                                          |
| `+0x04`                  | bytes[36]              | unknown_04                                | All `0` on client 3002                                                |
| `+0x28`                  | i64                    | inn_rental_time                           | `216000` on client 3002                                               |
| `+0x30`                  | i16                    | inn_room_service_time                     | `1` on client 3002                                                    |
| `+0x32`                  | bytes[10]              | unknown_32                                | All `0` on client 3002                                                |
| `+0x3C`                  | u32                    | summon_monster_count_limit                | `10` on client 3002                                                   |
| `+0x40`                  | i32                    | percent_damage_pv_rate                    | `3200` on client 3002                                                 |
| `+0x44`                  | f32                    | max_decreasable_hp_by_damage_rate_module  | `2000` on client 3002                                                 |
| `+0x48`                  | i32                    | max_decreasable_mp_by_damage_rate_module  | `1500` on client 3002                                                 |
| `+0x4C`                  | i32                    | monster_power_in_night                    | `0` on client 3002                                                    |
| `+0x50`                  | i32                    | monster_experience_in_night               | `0` on client 3002                                                    |
| `+0x54`                  | i32                    | monster_drop_rate_in_night                | `100000` on client 3002                                               |
| `+0x58`                  | u8                     | use_channel_instance                      | `0` on client 3002                                                    |
| `+0x59`                  | u64                    | saving_buff_time                          | `10000` on client 3002                                                |
| `+0x61`                  | u64                    | saving_cool_time                          | `60000` on client 3002                                                |
| `+0x69`                  | i64                    | trade_summary_interval                    | `0` on client 3002                                                    |
| `+0x71`                  | i32                    | collect_spawn_percent_in_server_beginning | `0` on client 3002                                                    |
| `+0x75`                  | i64                    | collect_awake_delay                       | `0` on client 3002                                                    |
| `+0x7D`                  | i32                    | collect_spawn_percent_for_delay           | `0` on client 3002                                                    |
| `+0x81`                  | u8                     | authentic_password_limit                  | `3` on client 3002                                                    |
| `+0x82`                  | u8                     | password_length_min                       | `6` on client 3002                                                    |
| `+0x83`                  | u8                     | password_length_max                       | `12` on client 3002                                                   |
| `+0x84`                  | u32                    | revival_product_no                        | `5017` on client 3002                                                 |
| `+0x88`                  | u64                    | rescue_cool_time                          | `1800000` on client 3002                                              |
| `+0x90`                  | u32                    | final_level_up_condition_ref              | Index into `strings`                                                  |
| `+0x94`                  | u64                    | mail_remain_time                          | `864000` on client 3002                                               |
| `+0x9C`                  | u64                    | unknown_98                                | `259200` on client 3002                                               |
| `+0xA4`                  | i64                    | reset_awakening_need_exp                  | `31000000` on client 3002                                             |
| `+0xAC`                  | u8                     | expired_tent_check_day                    | `14` on client 3002                                                   |
| `+0xAD`                  | i32                    | random_pv_rate                            | `0` on client 3002                                                    |
| `+0xB1`                  | i32                    | pvp_pv_rate                               | `0` on client 3002                                                    |
| `+0xB5`                  | i32                    | pvp_dv_rate_for_test_server               | `0` on client 3002                                                    |
| `+0xB9`                  | i32                    | pvp_class_balance_rate                    | `0` on client 3002                                                    |
| `+0xBD`                  | i32                    | random_add_damage_rate                    | `0` on client 3002                                                    |
| `+0xC1`                  | i32                    | attack_to_servant_rate                    | `100000` on client 3002                                               |
| `+0xC5`                  | u32                    | re_awakening_item_key                     | Item key, `44195` on client 3002                                      |
| `+0xC9`                  | Stat Bonuses           | stat_bonuses                              | See Stat Bonuses                                                      |
| `+0xDB89`                | f32[2000]              | reboot_bonus_dd_from_stat                 | By AP, `0` to `260` on client 3002                                    |
| `+0xFAC9`                | f32[2000]              | reboot_bonus_mon_dd_from_stat             | By AP against monsters, `0` to `1520` on client 3002                  |
| `+0x11A09`               | f32[2000]              | reboot_bonus_pv_from_stat                 | By DP, `0` to `130` on client 3002                                    |
| `+0x13949`               | f32[2000]              | unknown_5e85                              | All `0` on client 3002. See Open Questions                            |
| `+0x15889`               | f32[2000]              | unknown_7dc5                              | All `0` on client 3002. See Open Questions                            |
| `+0x177C9`               | i32[2000]              | reboot_bonus_damage_resistance            | By DP, in millionths, `0` to `300000` on client 3002                  |
| `+0x19709`               | Servant Option         | servant_option                            | See Servant Option                                                    |
| `servant_option+0x00`    | Movement Verify Option | movement_verify_option                    | See Movement Verify Option                                            |
| `servant_option+0x72`    | bytes[105233]          | unknown_servant_option_72                 | The rest of the record up to the string table, see Runs Past the Head |
| `servant_option+0x19B83` | String Table           | string_table                              | See String Table                                                      |
| `EOF-0x08`               | u32                    | table_start                               | Offset of the string table                                            |
| `EOF-0x04`               | u32                    | zero                                      | Always `0`                                                            |

### Stat Bonuses (56000 bytes)

The stat bonus sheets. The array index is the stat's value.

| Offset    | Type      | Field                       | Notes                                                  |
| --------- | --------- | --------------------------- | ------------------------------------------------------ |
| `+0x00`   | f32[500]  | dd_bonus_damage             | Sheet `DDBonus`, `0` to `245` on client 2736           |
| `+0x7D0`  | i32[500]  | dd_bonus_defence            | Sheet `DDBonus`, `0` to `300000` on client 2736        |
| `+0xFA0`  | f32[500]  | monster_dd_bonus_damage     | Sheet `MonsterDDBonus`, `0` to `200` on client 2736    |
| `+0x1770` | i32[500]  | monster_dd_bonus_defence    | Sheet `MonsterDDBonus`, `0` to `200000` on client 2736 |
| `+0x1F40` | f32[2000] | dd_bonus_from_stat_at_field | Sheet `BattleStatBonus`. All `0` on client 2736        |
| `+0x3E80` | f32[2000] | pv_bonus_from_stat_at_field | Sheet `BattleStatBonus`, `0` to `120` on client 2736   |
| `+0x5DC0` | f32[2000] | dv_bonus_from_stat_at_field | Sheet `BattleStatBonus`. All `0` on client 2736        |
| `+0x7D00` | f32[2000] | dd_bonus_from_stat_at_siege | Sheet `BattleStatBonus`. All `0` on client 2736        |
| `+0x9C40` | f32[2000] | pv_bonus_from_stat_at_siege | Sheet `BattleStatBonus`, `0` to `120` on client 2736   |
| `+0xBB80` | f32[2000] | dv_bonus_from_stat_at_siege | Sheet `BattleStatBonus`. All `0` on client 2736        |

## Layout 20

The Layout 18 head with `unknown_98` after `mail_remain_time` and without
`siege_bonus_damage_rate`. The stat bonus sheets fill the bytes before the
`ServantOption` run, as on client 1784, and that run has `taming_item_key`.

### File Layout

| Offset                       | Type                           | Field                                     | Notes                                                                 |
| ---------------------------- | ------------------------------ | ----------------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                      | char[4]                        | magic                                     | ASCII `PABR`                                                          |
| `+0x04`                      | i32                            | back_attack_damage_rate                   | `0` on client 2736                                                    |
| `+0x08`                      | i32                            | counter_attack_damage_rate                | `0` on client 2736                                                    |
| `+0x0C`                      | i32                            | down_attack_damage_rate                   | `0` on client 2736                                                    |
| `+0x10`                      | i32                            | air_attack_damage_rate                    | `0` on client 2736                                                    |
| `+0x14`                      | i32                            | speed_attack_damage_rate                  | `0` on client 2736                                                    |
| `+0x18`                      | i64                            | action_restriction_remain_tick            | `0` on client 2736                                                    |
| `+0x20`                      | i64                            | inn_rental_time                           | `216000` on client 2736                                               |
| `+0x28`                      | i16                            | inn_room_service_time                     | `1` on client 2736                                                    |
| `+0x2A`                      | u64                            | decrease_drop_rates_count                 | Number of `decrease_drop_rates`, `1` on client 2736                   |
| `+0x32`                      | u32[decrease_drop_rates_count] | decrease_drop_rates                       | `0` on client 2736                                                    |
| `decrease_drop_rates+0x00`   | u32                            | summon_monster_count_limit                | `10` on client 2736                                                   |
| `decrease_drop_rates+0x04`   | i32                            | percent_damage_pv_rate                    | `3200` on client 2736                                                 |
| `decrease_drop_rates+0x08`   | f32                            | max_decreasable_hp_by_damage_rate_module  | `2000` on client 2736                                                 |
| `decrease_drop_rates+0x0C`   | i32                            | max_decreasable_mp_by_damage_rate_module  | `1500` on client 2736                                                 |
| `decrease_drop_rates+0x10`   | i32                            | max_local_war_player                      | `30` on client 2736                                                   |
| `decrease_drop_rates+0x14`   | i32                            | monster_power_in_night                    | `0` on client 2736                                                    |
| `decrease_drop_rates+0x18`   | i32                            | monster_experience_in_night               | `0` on client 2736                                                    |
| `decrease_drop_rates+0x1C`   | i32                            | monster_drop_rate_in_night                | `100000` on client 2736                                               |
| `decrease_drop_rates+0x20`   | u8                             | use_channel_instance                      | `0` on client 2736                                                    |
| `decrease_drop_rates+0x21`   | u64                            | saving_buff_time                          | `10000` on client 2736                                                |
| `decrease_drop_rates+0x29`   | u64                            | saving_cool_time                          | `60000` on client 2736                                                |
| `decrease_drop_rates+0x31`   | i64                            | trade_summary_interval                    | `0` on client 2736                                                    |
| `decrease_drop_rates+0x39`   | i32                            | collect_spawn_percent_in_server_beginning | `0` on client 2736                                                    |
| `decrease_drop_rates+0x3D`   | i64                            | collect_awake_delay                       | `0` on client 2736                                                    |
| `decrease_drop_rates+0x45`   | i32                            | collect_spawn_percent_for_delay           | `0` on client 2736                                                    |
| `decrease_drop_rates+0x49`   | u8                             | authentic_password_limit                  | `3` on client 2736                                                    |
| `decrease_drop_rates+0x4A`   | u8                             | password_length_min                       | `6` on client 2736                                                    |
| `decrease_drop_rates+0x4B`   | u8                             | password_length_max                       | `12` on client 2736                                                   |
| `decrease_drop_rates+0x4C`   | u32                            | revival_product_no                        | `5017` on client 2736                                                 |
| `decrease_drop_rates+0x50`   | u64                            | rescue_cool_time                          | `1800000` on client 2736                                              |
| `decrease_drop_rates+0x58`   | u32                            | final_level_up_condition_ref              | Index into `strings`                                                  |
| `decrease_drop_rates+0x5C`   | u64                            | mail_remain_time                          | `864000` on client 2736                                               |
| `decrease_drop_rates+0x64`   | u64                            | unknown_98                                | `259200` on client 2736                                               |
| `decrease_drop_rates+0x6C`   | i64                            | reset_awakening_need_exp                  | `31000000` on client 2736                                             |
| `decrease_drop_rates+0x74`   | i32                            | super_skill_base_rate                     | `0` on client 2736                                                    |
| `decrease_drop_rates+0x78`   | u8                             | expired_tent_check_day                    | `14` on client 2736                                                   |
| `decrease_drop_rates+0x79`   | i32                            | random_pv_rate                            | `0` on client 2736                                                    |
| `decrease_drop_rates+0x7D`   | i32                            | pvp_pv_rate                               | `0` on client 2736                                                    |
| `decrease_drop_rates+0x81`   | i32                            | pvp_dv_rate_for_test_server               | `0` on client 2736                                                    |
| `decrease_drop_rates+0x85`   | i32                            | pvp_class_balance_rate                    | `0` on client 2736                                                    |
| `decrease_drop_rates+0x89`   | i32                            | random_add_damage_rate                    | `0` on client 2736                                                    |
| `decrease_drop_rates+0x8D`   | i32                            | attack_to_servant_rate                    | `100000` on client 2736                                               |
| `decrease_drop_rates+0x91`   | u32                            | re_awakening_item_key                     | Item key, `44195` on client 2736                                      |
| `decrease_drop_rates+0x95`   | Stat Bonuses                   | stat_bonuses                              | See Stat Bonuses                                                      |
| `decrease_drop_rates+0xDB55` | Servant Option                 | servant_option                            | See Servant Option                                                    |
| `servant_option+0x00`        | Movement Verify Option         | movement_verify_option                    | See Movement Verify Option                                            |
| `servant_option+0x72`        | bytes[261605]                  | unknown_servant_option_72                 | The rest of the record up to the string table, see Runs Past the Head |
| `servant_option+0x3FE57`     | String Table                   | string_table                              | See String Table                                                      |
| `EOF-0x08`                   | u32                            | table_start                               | Offset of the string table                                            |
| `EOF-0x04`                   | u32                            | zero                                      | Always `0`                                                            |

### Servant Option (variable: 354 bytes + revive costs)

| Offset              | Type                   | Field                                               | Notes                                                                                |
| ------------------- | ---------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`             | u64                    | mating_time                                         | `8640` on client 2736, the sheet's `8640000` divided by 1000                         |
| `+0x08`             | u64                    | mating_regist_time                                  | `43200000` on client 2736                                                            |
| `+0x10`             | i32                    | taming_rate                                         | `300000` on client 2736                                                              |
| `+0x14`             | i32                    | taming_value                                        | `1000000` on client 2736                                                             |
| `+0x18`             | u32                    | taming_item_key                                     | Item key, `54003` (Lump of Raw Sugar) on client 2736                                 |
| `+0x1C`             | u32                    | elephant_taming_item_key                            | Item key, `54019` ([Guild] Desert Peanut) on client 2736                             |
| `+0x20`             | i32                    | elephant_taming_value                               | `100000` on client 2736                                                              |
| `+0x24`             | i32                    | elephant_taming_rate                                | `50000` on client 2736                                                               |
| `+0x28`             | i32                    | elephant_taming_fail_rate                           | `150000` on client 2736                                                              |
| `+0x2C`             | i32                    | taming_max_level                                    | `10` on client 2736                                                                  |
| `+0x30`             | u64                    | market_regist_time                                  | `0` on client 2736                                                                   |
| `+0x38`             | i64                    | vehicle_seal_cost                                   | `1000` on client 2736                                                                |
| `+0x40`             | i64                    | vehicle_recovery_cost                               | `500` on client 2736                                                                 |
| `+0x48`             | i32                    | vehicle_mating_mp                                   | `1000000` on client 2736                                                             |
| `+0x4C`             | i64                    | vehicle_sell_cost                                   | `20` on client 2736                                                                  |
| `+0x54`             | i64                    | vehicle_emission_experience                         | `255` on client 2736                                                                 |
| `+0x5C`             | i16                    | stable_slot_limit                                   | `3` on client 2736                                                                   |
| `+0x5E`             | i32                    | discount_percent_for_servant_mating_place           | `700000` on client 2736                                                              |
| `+0x62`             | i32                    | discount_percent_for_servant_imprint                | `300000` on client 2736                                                              |
| `+0x66`             | i64                    | taming_life_experience                              | `15300` on client 2736                                                               |
| `+0x6E`             | i64                    | vehicle_level_up_life_experience                    | `17` on client 2736                                                                  |
| `+0x76`             | i64                    | register_delay_from_mating                          | `0` on client 2736                                                                   |
| `+0x7E`             | i64                    | register_delay_from_market                          | `0` on client 2736                                                                   |
| `+0x86`             | i64                    | vehicle_self_mating_price                           | `35000` on client 2736                                                               |
| `+0x8E`             | f32                    | vehicle_add_exp_by_training                         | `1.5` on client 2736                                                                 |
| `+0x92`             | i32                    | vehicle_add_taming_by_training                      | `3000` on client 2736                                                                |
| `+0x96`             | i32                    | vehicle_learn_skill_add_rate_from_imprint           | `100000` on client 2736                                                              |
| `+0x9A`             | f32                    | vehicle_seal_distance                               | `3000` on client 2736                                                                |
| `+0x9E`             | f32                    | idle_vehicle_seal_distance                          | `4000` on client 2736                                                                |
| `+0xA2`             | i64                    | idle_vehicle_seal_time                              | `3600` on client 2736                                                                |
| `+0xAA`             | i32                    | vehicle_decrease_cost_by_mating_count               | `250000` on client 2736                                                              |
| `+0xAE`             | i32                    | vehicle_decrease_cost_by_mating_clear               | `150000` on client 2736                                                              |
| `+0xB2`             | i32                    | vehicle_decrease_cost_by_dead_clear                 | `50000` on client 2736                                                               |
| `+0xB6`             | i32                    | vehicle_learn_skill_by_level                        | `0` on client 2736                                                                   |
| `+0xBA`             | i32                    | vehicle_skill_change_value                          | `250000` on client 2736                                                              |
| `+0xBE`             | i32                    | vehicle_min_price                                   | `0` on client 2736                                                                   |
| `+0xC2`             | i32                    | vehicle_max_price                                   | `0` on client 2736                                                                   |
| `+0xC6`             | i32                    | vehicle_change_form_with_skill_rate                 | `300000` on client 2736                                                              |
| `+0xCA`             | i64                    | vehicle_change_form_with_skill_vary_experience      | `200000` on client 2736                                                              |
| `+0xD2`             | i32                    | vehicle_register_price_rate                         | `300000` on client 2736                                                              |
| `+0xD6`             | i64                    | skill_exp_training_time                             | `3600` on client 2736 (the sheet's `3600000` divided by 1000)                        |
| `+0xDE`             | i64                    | stallion_skill_exp_training_time                    | `0` on client 2736                                                                   |
| `+0xE6`             | u32                    | exchange_elephant_item                              | Item key, `9916` ([Guild] Baby Elephant) on client 2736                              |
| `+0xEA`             | i32                    | down_grade_from_dead_count                          | `5000` on client 2736                                                                |
| `+0xEE`             | u64                    | unseal_delay_time                                   | `300000` on client 2736                                                              |
| `+0xF6`             | f32                    | pc_room_whistle_distance                            | `30000` on client 2736                                                               |
| `+0xFA`             | i32                    | pc_room_whistle_type                                | `15` on client 2736                                                                  |
| `+0xFE`             | i32                    | add_percent_for_stallion_market_price               | `1700000` on client 2736                                                             |
| `+0x102`            | i32                    | add_percent_for_stallion_mating_market_price        | `1700000` on client 2736                                                             |
| `+0x106`            | i32                    | stallion_child_base_skill_add_rate                  | `500000` on client 2736                                                              |
| `+0x10A`            | i32                    | stallion_training_complete_required_experience      | `60000` on client 2736                                                               |
| `+0x10E`            | i32                    | nine_tier_horse_acquisition_rate                    | `0` on client 2736                                                                   |
| `+0x112`            | i32                    | stallion_training_skill_default_rate                | `300000` on client 2736                                                              |
| `+0x116`            | i32                    | stallion_training_skill_add_rate                    | `100000` on client 2736                                                              |
| `+0x11A`            | u32                    | stallion_training_complete_required_item            | Item key, `50801` (Krogdalo's Origin Stone) on client 2736                           |
| `+0x11E`            | i64                    | stallion_training_complete_required_item_count      | `1` on client 2736                                                                   |
| `+0x126`            | u32                    | prevent_stallion_training_skill_exp_down_item       | Item key, `16080` (Cron Stone) on client 2736                                        |
| `+0x12A`            | i64                    | prevent_stallion_training_skill_exp_down_item_count | `100` on client 2736                                                                 |
| `+0x132`            | i32                    | prevent_stallion_training_skill_exp_down_item_rate  | `500000` on client 2736                                                              |
| `+0x136`            | u64                    | revive_cost_count                                   | Number of `revive_costs`, `10` on client 2736                                        |
| `+0x13E`            | i64[revive_cost_count] | revive_costs                                        | `100000, 2000, 4000, 7000, 10000, 15000, 20000, 25000, 35000, 100000` on client 2736 |
| `revive_costs+0x00` | i64                    | clear_guild_servant_dead_count_cost                 | `100000000` on client 2736                                                           |
| `revive_costs+0x08` | u64                    | unknown_revive_costs_08                             | `300000000` on client 2736                                                           |
| `revive_costs+0x10` | u32                    | fantasy_upgrade_need_item_key                       | Item key, `757008` (Mythical Censer) on client 2736                                  |
| `revive_costs+0x14` | i64                    | fantasy_upgrade_item_max_count                      | `1` on client 2736                                                                   |
| `revive_costs+0x1C` | i32                    | fantasy_upgrade_item_success_rate                   | `3` on client 2736                                                                   |
| `revive_costs+0x20` | i32                    | fantasy_upgrade_max_success_rate                    | `30000` on client 2736                                                               |

## Layout 19

The Layout 20 head with `siege_bonus_damage_rate` still between
`pvp_dv_rate_for_test_server` and `pvp_class_balance_rate`, as in Layout 18.

### File Layout

| Offset                       | Type                           | Field                                     | Notes                                                                 |
| ---------------------------- | ------------------------------ | ----------------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                      | char[4]                        | magic                                     | ASCII `PABR`                                                          |
| `+0x04`                      | i32                            | back_attack_damage_rate                   | `0` on client 2414                                                    |
| `+0x08`                      | i32                            | counter_attack_damage_rate                | `0` on client 2414                                                    |
| `+0x0C`                      | i32                            | down_attack_damage_rate                   | `0` on client 2414                                                    |
| `+0x10`                      | i32                            | air_attack_damage_rate                    | `0` on client 2414                                                    |
| `+0x14`                      | i32                            | speed_attack_damage_rate                  | `0` on client 2414                                                    |
| `+0x18`                      | i64                            | action_restriction_remain_tick            | `0` on client 2414                                                    |
| `+0x20`                      | i64                            | inn_rental_time                           | `216000` on client 2414                                               |
| `+0x28`                      | i16                            | inn_room_service_time                     | `1` on client 2414                                                    |
| `+0x2A`                      | u64                            | decrease_drop_rates_count                 | Number of `decrease_drop_rates`, `1` on client 2414                   |
| `+0x32`                      | u32[decrease_drop_rates_count] | decrease_drop_rates                       | `0` on client 2414                                                    |
| `decrease_drop_rates+0x00`   | u32                            | summon_monster_count_limit                | `10` on client 2414                                                   |
| `decrease_drop_rates+0x04`   | i32                            | percent_damage_pv_rate                    | `3200` on client 2414                                                 |
| `decrease_drop_rates+0x08`   | f32                            | max_decreasable_hp_by_damage_rate_module  | `2000` on client 2414                                                 |
| `decrease_drop_rates+0x0C`   | i32                            | max_decreasable_mp_by_damage_rate_module  | `1500` on client 2414                                                 |
| `decrease_drop_rates+0x10`   | i32                            | max_local_war_player                      | `30` on client 2414                                                   |
| `decrease_drop_rates+0x14`   | i32                            | monster_power_in_night                    | `0` on client 2414                                                    |
| `decrease_drop_rates+0x18`   | i32                            | monster_experience_in_night               | `0` on client 2414                                                    |
| `decrease_drop_rates+0x1C`   | i32                            | monster_drop_rate_in_night                | `100000` on client 2414                                               |
| `decrease_drop_rates+0x20`   | u8                             | use_channel_instance                      | `0` on client 2414                                                    |
| `decrease_drop_rates+0x21`   | u64                            | saving_buff_time                          | `10000` on client 2414                                                |
| `decrease_drop_rates+0x29`   | u64                            | saving_cool_time                          | `60000` on client 2414                                                |
| `decrease_drop_rates+0x31`   | i64                            | trade_summary_interval                    | `0` on client 2414                                                    |
| `decrease_drop_rates+0x39`   | i32                            | collect_spawn_percent_in_server_beginning | `0` on client 2414                                                    |
| `decrease_drop_rates+0x3D`   | i64                            | collect_awake_delay                       | `0` on client 2414                                                    |
| `decrease_drop_rates+0x45`   | i32                            | collect_spawn_percent_for_delay           | `0` on client 2414                                                    |
| `decrease_drop_rates+0x49`   | u8                             | authentic_password_limit                  | `3` on client 2414                                                    |
| `decrease_drop_rates+0x4A`   | u8                             | password_length_min                       | `6` on client 2414                                                    |
| `decrease_drop_rates+0x4B`   | u8                             | password_length_max                       | `12` on client 2414                                                   |
| `decrease_drop_rates+0x4C`   | u32                            | revival_product_no                        | `5017` on client 2414                                                 |
| `decrease_drop_rates+0x50`   | u64                            | rescue_cool_time                          | `1800000` on client 2414                                              |
| `decrease_drop_rates+0x58`   | u32                            | final_level_up_condition_ref              | Index into `strings`                                                  |
| `decrease_drop_rates+0x5C`   | u64                            | mail_remain_time                          | `864000` on client 2414                                               |
| `decrease_drop_rates+0x64`   | u64                            | unknown_98                                | `259200` on client 2414                                               |
| `decrease_drop_rates+0x6C`   | i64                            | reset_awakening_need_exp                  | `31000000` on client 2414                                             |
| `decrease_drop_rates+0x74`   | i32                            | super_skill_base_rate                     | `0` on client 2414                                                    |
| `decrease_drop_rates+0x78`   | u8                             | expired_tent_check_day                    | `14` on client 2414                                                   |
| `decrease_drop_rates+0x79`   | i32                            | random_pv_rate                            | `0` on client 2414                                                    |
| `decrease_drop_rates+0x7D`   | i32                            | pvp_pv_rate                               | `0` on client 2414                                                    |
| `decrease_drop_rates+0x81`   | i32                            | pvp_dv_rate_for_test_server               | `0` on client 2414                                                    |
| `decrease_drop_rates+0x85`   | i32                            | siege_bonus_damage_rate                   | `500000` on client 2414                                               |
| `decrease_drop_rates+0x89`   | i32                            | pvp_class_balance_rate                    | `0` on client 2414                                                    |
| `decrease_drop_rates+0x8D`   | i32                            | random_add_damage_rate                    | `0` on client 2414                                                    |
| `decrease_drop_rates+0x91`   | i32                            | attack_to_servant_rate                    | `100000` on client 2414                                               |
| `decrease_drop_rates+0x95`   | u32                            | re_awakening_item_key                     | Item key, `44195` on client 2414                                      |
| `decrease_drop_rates+0x99`   | Stat Bonuses                   | stat_bonuses                              | See Stat Bonuses                                                      |
| `decrease_drop_rates+0xDB59` | Servant Option                 | servant_option                            | See Servant Option                                                    |
| `servant_option+0x00`        | Movement Verify Option         | movement_verify_option                    | See Movement Verify Option                                            |
| `servant_option+0x72`        | bytes[260286]                  | unknown_servant_option_72                 | The rest of the record up to the string table, see Runs Past the Head |
| `servant_option+0x3F930`     | String Table                   | string_table                              | See String Table                                                      |
| `EOF-0x08`                   | u32                            | table_start                               | Offset of the string table                                            |
| `EOF-0x04`                   | u32                            | zero                                      | Always `0`                                                            |

## Layout 18

The newest layout before client 3464 that is read to its last byte, from client 1980. The head has
no `unknown_98`, and every run after it has a table of its own. Layouts 1 to 17
differ from it by a few fields each. Client 1980 is the one test client with
`unknown_after_cash_item_weight_keys`.

### File Layout

| Offset                       | Type                           | Field                                     | Notes                                               |
| ---------------------------- | ------------------------------ | ----------------------------------------- | --------------------------------------------------- |
| `+0x00`                      | char[4]                        | magic                                     | ASCII `PABR`                                        |
| `+0x04`                      | i32                            | back_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x08`                      | i32                            | counter_attack_damage_rate                | `0` on client 1784                                  |
| `+0x0C`                      | i32                            | down_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x10`                      | i32                            | air_attack_damage_rate                    | `0` on client 1784                                  |
| `+0x14`                      | i32                            | speed_attack_damage_rate                  | `0` on client 1784                                  |
| `+0x18`                      | i64                            | action_restriction_remain_tick            | `0` on client 1784                                  |
| `+0x20`                      | i64                            | inn_rental_time                           | `216000` on client 1784                             |
| `+0x28`                      | i16                            | inn_room_service_time                     | `1` on client 1784                                  |
| `+0x2A`                      | u64                            | decrease_drop_rates_count                 | Number of `decrease_drop_rates`, `1` on client 1784 |
| `+0x32`                      | u32[decrease_drop_rates_count] | decrease_drop_rates                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x00`   | u32                            | summon_monster_count_limit                | `10` on client 1784                                 |
| `decrease_drop_rates+0x04`   | i32                            | percent_damage_pv_rate                    | `3200` on client 1784                               |
| `decrease_drop_rates+0x08`   | f32                            | max_decreasable_hp_by_damage_rate_module  | `2000` on client 1784                               |
| `decrease_drop_rates+0x0C`   | i32                            | max_decreasable_mp_by_damage_rate_module  | `1500` on client 1784                               |
| `decrease_drop_rates+0x10`   | i32                            | max_local_war_player                      | `30` on client 1784                                 |
| `decrease_drop_rates+0x14`   | i32                            | monster_power_in_night                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x18`   | i32                            | monster_experience_in_night               | `0` on client 1784                                  |
| `decrease_drop_rates+0x1C`   | i32                            | monster_drop_rate_in_night                | `0` on client 1784                                  |
| `decrease_drop_rates+0x20`   | u8                             | use_channel_instance                      | `0` on client 1784                                  |
| `decrease_drop_rates+0x21`   | u64                            | saving_buff_time                          | `10000` on client 1784                              |
| `decrease_drop_rates+0x29`   | u64                            | saving_cool_time                          | `60000` on client 1784                              |
| `decrease_drop_rates+0x31`   | i64                            | trade_summary_interval                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x39`   | i32                            | collect_spawn_percent_in_server_beginning | `0` on client 1784                                  |
| `decrease_drop_rates+0x3D`   | i64                            | collect_awake_delay                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x45`   | i32                            | collect_spawn_percent_for_delay           | `0` on client 1784                                  |
| `decrease_drop_rates+0x49`   | u8                             | authentic_password_limit                  | `3` on client 1784                                  |
| `decrease_drop_rates+0x4A`   | u8                             | password_length_min                       | `6` on client 1784                                  |
| `decrease_drop_rates+0x4B`   | u8                             | password_length_max                       | `12` on client 1784                                 |
| `decrease_drop_rates+0x4C`   | u32                            | revival_product_no                        | `5017` on client 1784                               |
| `decrease_drop_rates+0x50`   | u64                            | rescue_cool_time                          | `1800000` on client 1784                            |
| `decrease_drop_rates+0x58`   | u32                            | final_level_up_condition_ref              | String `0` (`"0"`) on client 1784                   |
| `decrease_drop_rates+0x5C`   | u64                            | mail_remain_time                          | `864000` on client 1784                             |
| `decrease_drop_rates+0x64`   | i64                            | reset_awakening_need_exp                  | `31000000` on client 1784                           |
| `decrease_drop_rates+0x6C`   | i32                            | super_skill_base_rate                     | `0` on client 1784                                  |
| `decrease_drop_rates+0x70`   | u8                             | expired_tent_check_day                    | `7` on client 1784                                  |
| `decrease_drop_rates+0x71`   | i32                            | random_pv_rate                            | `0` on client 1784                                  |
| `decrease_drop_rates+0x75`   | i32                            | pvp_pv_rate                               | `0` on client 1784                                  |
| `decrease_drop_rates+0x79`   | i32                            | pvp_dv_rate_for_test_server               | `0` on client 1784                                  |
| `decrease_drop_rates+0x7D`   | i32                            | siege_bonus_damage_rate                   | `500000` on client 1784                             |
| `decrease_drop_rates+0x81`   | i32                            | pvp_class_balance_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x85`   | i32                            | random_add_damage_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x89`   | i32                            | attack_to_servant_rate                    | `100000` on client 1784                             |
| `decrease_drop_rates+0x8D`   | u32                            | re_awakening_item_key                     | `44195` on client 1784                              |
| `decrease_drop_rates+0x91`   | Stat Bonuses                   | stat_bonuses                              | See Stat Bonuses                                    |
| `decrease_drop_rates+0xDB51` | Servant Option                 | servant_option                            | See Servant Option                                  |
| `servant_option+0x00`        | Movement Verify Option         | movement_verify_option                    | See Movement Verify Option                          |
| `servant_option+0x72`        | Etc Option                     | etc_option                                | See Etc Option                                      |
| `etc_option+0x00`            | Class Balance                  | class_balance                             | See Class Balance                                   |
| `etc_option+0x28100`         | Translate Stat                 | translate_stat                            | See Translate Stat                                  |
| `etc_option+0x28BF0`         | Guild Option                   | guild_option                              | See Guild Option                                    |
| `guild_option+0x00`          | Local Market Price             | local_market_price                        | See Local Market Price                              |
| `local_market_price+0x00`    | Item Market                    | item_market                               | See Item Market                                     |
| `local_market_price+0x53`    | Balance Lists                  | balance_lists                             | See Balance Lists                                   |
| `balance_lists+0x00`         | Rate Options                   | rate_options                              | See Rate Options                                    |
| `balance_lists+0x90`         | Localizing Option              | localizing_option                         | See Localizing Option                               |
| `localizing_option+0x00`     | Contents Group Lists           | contents_group_lists                      | See Contents Group Lists                            |
| `contents_group_lists+0x00`  | Service Options                | service_options                           | See Service Options                                 |
| `service_options+0x00`       | Class Options                  | class_options                             | See Class Options                                   |
| `class_options+0x00`         | Penalty Lists                  | penalty_lists                             | See Penalty Lists                                   |
| `penalty_lists+0x00`         | Guild Duel                     | guild_duel                                | See Guild Duel                                      |
| `guild_duel+0x00`            | Special Character              | special_character                         | See Special Character                               |
| `special_character+0x00`     | Drop Buffs                     | drop_buffs                                | See Drop Buffs                                      |
| `drop_buffs+0x00`            | Siege Options                  | siege_options                             | See Siege Options                                   |
| `siege_options+0x00`         | Arena                          | arena                                     | See Arena                                           |
| `arena+0x00`                 | Horse Race                     | horse_race                                | See Horse Race                                      |
| `horse_race+0x00`            | Character Groups               | character_groups                          | See Character Groups                                |
| `character_groups+0x00`      | Guide Quests                   | guide_quests                              | See Guide Quests                                    |
| `guide_quests+0x00`          | Killer Hunt                    | killer_hunt                               | See Killer Hunt                                     |
| `guide_quests+0x54`          | Item Lists                     | item_lists                                | See Item Lists                                      |
| `item_lists+0x00`            | Record End                     | record_end                                | See Record End                                      |
| `record_end+0x00`            | String Table                   | string_table                              | See String Table                                    |
| `EOF-0x08`                   | u32                            | table_start                               | Offset of the string table                          |
| `EOF-0x04`                   | u32                            | zero                                      | Always `0`                                          |

### Servant Option (variable: 346 bytes + revive costs)

| Offset              | Type                   | Field                                               | Notes                                                                                |
| ------------------- | ---------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`             | u64                    | mating_time                                         | `8640` on client 1784, the sheet's `8640000` divided by 1000                         |
| `+0x08`             | u64                    | mating_regist_time                                  | `43200000` on client 1784                                                            |
| `+0x10`             | i32                    | taming_rate                                         | `300000` on client 1784                                                              |
| `+0x14`             | i32                    | taming_value                                        | `200000` on client 1784                                                              |
| `+0x18`             | u32                    | taming_item_key                                     | Item key, `54003` (Lump of Raw Sugar) on client 1784                                 |
| `+0x1C`             | u32                    | elephant_taming_item_key                            | Item key, `54019` ([Guild] Desert Peanut) on client 1784                             |
| `+0x20`             | i32                    | elephant_taming_value                               | `100000` on client 1784                                                              |
| `+0x24`             | i32                    | elephant_taming_rate                                | `50000` on client 1784                                                               |
| `+0x28`             | i32                    | elephant_taming_fail_rate                           | `150000` on client 1784                                                              |
| `+0x2C`             | i32                    | taming_max_level                                    | `10` on client 1784                                                                  |
| `+0x30`             | u64                    | market_regist_time                                  | `0` on client 1784                                                                   |
| `+0x38`             | i64                    | vehicle_seal_cost                                   | `1000` on client 1784                                                                |
| `+0x40`             | i64                    | vehicle_recovery_cost                               | `500` on client 1784                                                                 |
| `+0x48`             | i32                    | vehicle_mating_mp                                   | `1000000` on client 1784                                                             |
| `+0x4C`             | i64                    | vehicle_sell_cost                                   | `20` on client 1784                                                                  |
| `+0x54`             | i64                    | vehicle_emission_experience                         | `255` on client 1784                                                                 |
| `+0x5C`             | i16                    | stable_slot_limit                                   | `3` on client 1784                                                                   |
| `+0x5E`             | i32                    | discount_percent_for_servant_mating_place           | `700000` on client 1784                                                              |
| `+0x62`             | i32                    | discount_percent_for_servant_imprint                | `300000` on client 1784                                                              |
| `+0x66`             | i64                    | taming_life_experience                              | `15300` on client 1784                                                               |
| `+0x6E`             | i64                    | vehicle_level_up_life_experience                    | `17` on client 1784                                                                  |
| `+0x76`             | i64                    | register_delay_from_mating                          | `0` on client 1784                                                                   |
| `+0x7E`             | i64                    | register_delay_from_market                          | `0` on client 1784                                                                   |
| `+0x86`             | i64                    | vehicle_self_mating_price                           | `35000` on client 1784                                                               |
| `+0x8E`             | f32                    | vehicle_add_exp_by_training                         | `1.5` on client 1784                                                                 |
| `+0x92`             | i32                    | vehicle_add_taming_by_training                      | `3000` on client 1784                                                                |
| `+0x96`             | i32                    | vehicle_learn_skill_add_rate_from_imprint           | `100000` on client 1784                                                              |
| `+0x9A`             | f32                    | vehicle_seal_distance                               | `3000` on client 1784                                                                |
| `+0x9E`             | f32                    | idle_vehicle_seal_distance                          | `4000` on client 1784                                                                |
| `+0xA2`             | i64                    | idle_vehicle_seal_time                              | `7200` on client 1784                                                                |
| `+0xAA`             | i32                    | vehicle_decrease_cost_by_mating_count               | `250000` on client 1784                                                              |
| `+0xAE`             | i32                    | vehicle_decrease_cost_by_mating_clear               | `150000` on client 1784                                                              |
| `+0xB2`             | i32                    | vehicle_decrease_cost_by_dead_clear                 | `50000` on client 1784                                                               |
| `+0xB6`             | i32                    | vehicle_learn_skill_by_level                        | `50000` on client 1784                                                               |
| `+0xBA`             | i32                    | vehicle_skill_change_value                          | `250000` on client 1784                                                              |
| `+0xBE`             | i32                    | vehicle_min_price                                   | `0` on client 1784                                                                   |
| `+0xC2`             | i32                    | vehicle_max_price                                   | `0` on client 1784                                                                   |
| `+0xC6`             | i32                    | vehicle_change_form_with_skill_rate                 | `300000` on client 1784                                                              |
| `+0xCA`             | i64                    | vehicle_change_form_with_skill_vary_experience      | `200000` on client 1784                                                              |
| `+0xD2`             | i32                    | vehicle_register_price_rate                         | `300000` on client 1784                                                              |
| `+0xD6`             | i64                    | skill_exp_training_time                             | `3600` on client 1784 (the sheet's `3600000` divided by 1000)                        |
| `+0xDE`             | i64                    | stallion_skill_exp_training_time                    | `0` on client 1784                                                                   |
| `+0xE6`             | u32                    | exchange_elephant_item                              | Item key, `9916` ([Guild] Baby Elephant) on client 1784                              |
| `+0xEA`             | i32                    | down_grade_from_dead_count                          | `5000` on client 1784                                                                |
| `+0xEE`             | u64                    | unseal_delay_time                                   | `300000` on client 1784                                                              |
| `+0xF6`             | f32                    | pc_room_whistle_distance                            | `30000` on client 1784                                                               |
| `+0xFA`             | i32                    | pc_room_whistle_type                                | `15` on client 1784                                                                  |
| `+0xFE`             | i32                    | add_percent_for_stallion_market_price               | `2600000` on client 1784                                                             |
| `+0x102`            | i32                    | add_percent_for_stallion_mating_market_price        | `2600000` on client 1784                                                             |
| `+0x106`            | i32                    | stallion_child_base_skill_add_rate                  | `500000` on client 1784                                                              |
| `+0x10A`            | i32                    | stallion_training_complete_required_experience      | `60000` on client 1784                                                               |
| `+0x10E`            | i32                    | nine_tier_horse_acquisition_rate                    | `0` on client 1784                                                                   |
| `+0x112`            | i32                    | stallion_training_skill_default_rate                | `300000` on client 1784                                                              |
| `+0x116`            | i32                    | stallion_training_skill_add_rate                    | `100000` on client 1784                                                              |
| `+0x11A`            | u32                    | stallion_training_complete_required_item            | Item key, `50801` (Krogdalo's Origin Stone) on client 1784                           |
| `+0x11E`            | i64                    | stallion_training_complete_required_item_count      | `1` on client 1784                                                                   |
| `+0x126`            | u32                    | prevent_stallion_training_skill_exp_down_item       | Item key, `16080` (Cron Stone) on client 1784                                        |
| `+0x12A`            | i64                    | prevent_stallion_training_skill_exp_down_item_count | `100` on client 1784                                                                 |
| `+0x132`            | i32                    | prevent_stallion_training_skill_exp_down_item_rate  | `500000` on client 1784                                                              |
| `+0x136`            | u64                    | revive_cost_count                                   | Number of `revive_costs`, `10` on client 1784                                        |
| `+0x13E`            | i64[revive_cost_count] | revive_costs                                        | `100000, 2000, 4000, 7000, 10000, 15000, 20000, 25000, 35000, 100000` on client 1784 |
| `revive_costs+0x00` | i64                    | clear_guild_servant_dead_count_cost                 | `100000000` on client 1784                                                           |
| `revive_costs+0x08` | u32                    | fantasy_upgrade_need_item_key                       | Item key, `757008` (Mythical Censer) on client 1784                                  |
| `revive_costs+0x0C` | i64                    | fantasy_upgrade_item_max_count                      | `1` on client 1784                                                                   |
| `revive_costs+0x14` | i32                    | fantasy_upgrade_item_success_rate                   | `3` on client 1784                                                                   |
| `revive_costs+0x18` | i32                    | fantasy_upgrade_max_success_rate                    | `30000` on client 1784                                                               |

### Etc Option (variable: 485 bytes + keys and values)

| Offset                                      | Type                                           | Field                                          | Notes                                                                |
| ------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- | -------------------------------------------------------------------- |
| `+0x00`                                     | u64                                            | house_auction_sale_time                        | `86400000` on client 1784                                            |
| `+0x08`                                     | u32                                            | tutorial_condition_ref                         | Index into `strings`, `1` on client 1784, string `getLevel()<5`      |
| `+0x0C`                                     | i32                                            | delivery_price_per_distance                    | `100` on client 1784                                                 |
| `+0x10`                                     | i32                                            | delivery_link_node_penalty                     | `3000000` on client 1784                                             |
| `+0x14`                                     | i32                                            | delivery_trade_penalty                         | `3` on client 1784                                                   |
| `+0x18`                                     | i32                                            | delivery_packing_weight                        | `500000` on client 1784                                              |
| `+0x1C`                                     | f32                                            | trade_distance_vehicle                         | `3000` on client 1784                                                |
| `+0x20`                                     | f32                                            | trade_distance_ship                            | `30000` on client 1784                                               |
| `+0x24`                                     | i32                                            | working_base_work_time                         | `600000` on client 1784                                              |
| `+0x28`                                     | i32                                            | working_base_work_time_for_house               | `300000` on client 1784                                              |
| `+0x2C`                                     | i32                                            | npc_upgrade_time                               | `86400000` on client 1784                                            |
| `+0x30`                                     | i32                                            | npc_house_party_time                           | `600000` on client 1784                                              |
| `+0x34`                                     | i64                                            | npc_working_exp                                | `0` on client 1784                                                   |
| `+0x3C`                                     | i64                                            | npc_working_time_exp                           | `0` on client 1784                                                   |
| `+0x44`                                     | i64                                            | npc_working_time_rate                          | `0` on client 1784                                                   |
| `+0x4C`                                     | i64                                            | npc_working_harvesting_exp                     | `0` on client 1784                                                   |
| `+0x54`                                     | i32                                            | npc_worker_min_max_price_percent               | `0` on client 1784                                                   |
| `+0x58`                                     | i64                                            | npc_worker_upgrade_point_price                 | `300000` on client 1784                                              |
| `+0x60`                                     | u64                                            | npc_worker_auction_expire_time                 | `86400000` on client 1784                                            |
| `+0x68`                                     | i32                                            | guild_house_craft_max_working_count            | `200` on client 1784                                                 |
| `+0x6C`                                     | u32                                            | working_trash_exchange_keys_count              | Number of `working_trash_exchange_keys`, `0` on client 1784          |
| `+0x70`                                     | u16[working_trash_exchange_keys_count]         | working_trash_exchange_keys                    | Empty on client 1784                                                 |
| `working_trash_exchange_keys+0x00`          | i32                                            | weaken_item_rate_in_siege                      | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x04`          | i64                                            | detect_player_price                            | `10000` on client 1784                                               |
| `working_trash_exchange_keys+0x0C`          | i32                                            | tendency_from_seal                             | `-2000` on client 1784                                               |
| `working_trash_exchange_keys+0x10`          | i32                                            | tendency_from_trade                            | `-5000` on client 1784                                               |
| `working_trash_exchange_keys+0x14`          | u64                                            | territory_trade_authority_auction_sale_time    | `86400000` on client 1784                                            |
| `working_trash_exchange_keys+0x1C`          | u8                                             | is_check_for_operation                         | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x1D`          | u8                                             | is_calculate_interior_point_all                | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x1E`          | i16                                            | limited_bid_count_for_house_auction            | `3` on client 1784                                                   |
| `working_trash_exchange_keys+0x20`          | f32                                            | add_hit_by_knowledge                           | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x24`          | f32                                            | guard_pvp_rate                                 | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x28`          | f32                                            | guard_rate                                     | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x2C`          | f32                                            | guard_pvp_rate_in_battle_royal                 | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x30`          | i16                                            | collect_consume_wp                             | `1` on client 1784                                                   |
| `working_trash_exchange_keys+0x32`          | f32                                            | quote_view_consume_wp                          | `1.5e+06` on client 1784                                             |
| `working_trash_exchange_keys+0x36`          | i32                                            | normal_trade_drop_rate                         | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x3A`          | i32                                            | smuggling_trade_drop_rate                      | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x3E`          | i32                                            | territory_trade_drop_rate                      | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x42`          | i16                                            | territory_trade_authority_bidder_count         | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x44`          | i32                                            | world_chat_condition                           | `99` on client 1784                                                  |
| `working_trash_exchange_keys+0x48`          | i32                                            | max_endurance_increase_rate                    | `0` on client 1784                                                   |
| `working_trash_exchange_keys+0x4C`          | i32                                            | trade_bonus_exp_percent                        | `200` on client 1784                                                 |
| `working_trash_exchange_keys+0x50`          | i32                                            | trade_bonus_gold_percent                       | `68` on client 1784                                                  |
| `working_trash_exchange_keys+0x54`          | i32                                            | max_distance_bonus                             | `1500000` on client 1784                                             |
| `working_trash_exchange_keys+0x58`          | u64                                            | catch_resistance_time                          | `12000` on client 1784                                               |
| `working_trash_exchange_keys+0x60`          | i32                                            | catch_resistance_rate                          | `30000` on client 1784                                               |
| `working_trash_exchange_keys+0x64`          | i32                                            | catch_resistance_extra_rate                    | `5000000` on client 1784                                             |
| `working_trash_exchange_keys+0x68`          | i32                                            | reduce_repair_price_for_seal                   | `670000` on client 1784                                              |
| `working_trash_exchange_keys+0x6C`          | i32                                            | endurance_decrease_percent_equip_item_for_seal | `500000` on client 1784                                              |
| `working_trash_exchange_keys+0x70`          | u16                                            | worker_shop_consume_wp                         | `5` on client 1784                                                   |
| `working_trash_exchange_keys+0x72`          | u16                                            | world_item_market_consume_wp                   | `1` on client 1784                                                   |
| `working_trash_exchange_keys+0x74`          | i32                                            | trade_game_bonus_percent                       | `50000` on client 1784                                               |
| `working_trash_exchange_keys+0x78`          | u16                                            | trade_game_consume_wp                          | `5` on client 1784                                                   |
| `working_trash_exchange_keys+0x7A`          | i32                                            | trade_game_try_count                           | `3` on client 1784                                                   |
| `working_trash_exchange_keys+0x7E`          | i32                                            | trade_game_goal_interval                       | `3` on client 1784                                                   |
| `working_trash_exchange_keys+0x82`          | u16                                            | other_region_trade_graph_show_wp               | `1` on client 1784                                                   |
| `working_trash_exchange_keys+0x84`          | i32                                            | territory_supply_max_sell_rate                 | `2500000` on client 1784                                             |
| `working_trash_exchange_keys+0x88`          | i32                                            | trade_supply_max_sell_rate                     | `2500000` on client 1784                                             |
| `working_trash_exchange_keys+0x8C`          | u32                                            | dyeing_combine_item                            | Item key, `17030` (Unknown Dye Box) on client 1784                   |
| `working_trash_exchange_keys+0x90`          | f32                                            | camp_bottom_scale                              | `-0.4` on client 1784                                                |
| `working_trash_exchange_keys+0x94`          | f32                                            | camp_slope_limit                               | `120` on client 1784                                                 |
| `working_trash_exchange_keys+0x98`          | f32                                            | camp_area_scale                                | `1.8` on client 1784                                                 |
| `working_trash_exchange_keys+0x9C`          | u16                                            | day_random_shop_consume_wp                     | `10` on client 1784                                                  |
| `working_trash_exchange_keys+0x9E`          | i32                                            | free_revival_level                             | `20` on client 1784                                                  |
| `working_trash_exchange_keys+0xA2`          | f32                                            | fishing_add_rate                               | `2.5` on client 1784                                                 |
| `working_trash_exchange_keys+0xA6`          | i32                                            | fishing_decrease_endurance_rate                | `900000` on client 1784                                              |
| `working_trash_exchange_keys+0xAA`          | i32                                            | fishing_decrease_endurance_rate_add_per_level  | `5000` on client 1784                                                |
| `working_trash_exchange_keys+0xAE`          | i32                                            | fishing_minimum_decrease_endurance_rate        | `400000` on client 1784                                              |
| `working_trash_exchange_keys+0xB2`          | u32                                            | alchemy_residue_item_key                       | Item key, `9725` (Burnt Reagent) on client 1784                      |
| `working_trash_exchange_keys+0xB6`          | i32                                            | alchemy_residue_error_count                    | `3` on client 1784                                                   |
| `working_trash_exchange_keys+0xBA`          | u32                                            | cook_residue_item_key                          | Item key, `9724` (Failed Dish) on client 1784                        |
| `working_trash_exchange_keys+0xBE`          | i32                                            | cook_residue_error_count                       | `3` on client 1784                                                   |
| `working_trash_exchange_keys+0xC2`          | i32                                            | node_increase_item_drop_percent                | `50000` on client 1784                                               |
| `working_trash_exchange_keys+0xC6`          | i16                                            | supply_shop_interval                           | `3` on client 1784                                                   |
| `working_trash_exchange_keys+0xC8`          | i32                                            | supply_shop_refresh_percent                    | `100` on client 1784                                                 |
| `working_trash_exchange_keys+0xCC`          | i16                                            | territory_supply_shop_interval                 | `4` on client 1784                                                   |
| `working_trash_exchange_keys+0xCE`          | i32[8]                                         | alchemy_stone_up_grade_rate                    | `3000, 1000, 750, 250, 65, 13, 2, 0` on client 1784                  |
| `working_trash_exchange_keys+0xEE`          | u16                                            | pruning                                        | `57965` on client 1784                                               |
| `working_trash_exchange_keys+0xF0`          | u16                                            | catchbug                                       | `57966` on client 1784                                               |
| `working_trash_exchange_keys+0xF2`          | i32                                            | localwar_item_rate                             | `750000` on client 1784                                              |
| `working_trash_exchange_keys+0xF6`          | u32                                            | localwar_item_key                              | Item key, `450` (Red Seal) on client 1784                            |
| `working_trash_exchange_keys+0xFA`          | u32                                            | horserace_item_key                             | Item key, `1001` (Horse Race Seal) on client 1784                    |
| `working_trash_exchange_keys+0xFE`          | u32                                            | prevent_downgrade_item_key                     | Item key, `16080` (Cron Stone) on client 1784                        |
| `working_trash_exchange_keys+0x102`         | u32                                            | promotion_enchant_item_key                     | Item key, `721003` (Caphras Stone) on client 1784                    |
| `working_trash_exchange_keys+0x106`         | i32                                            | accessory_broken_rate                          | `400000` on client 1784                                              |
| `working_trash_exchange_keys+0x10A`         | i32                                            | min_random_price                               | `1000000` on client 1784                                             |
| `working_trash_exchange_keys+0x10E`         | i32                                            | added_pet_collect_drop_rate                    | `-700000` on client 1784                                             |
| `working_trash_exchange_keys+0x112`         | u8                                             | commerce_type_for_trade_game                   | `7` on client 1784                                                   |
| `working_trash_exchange_keys+0x113`         | i32                                            | commerce_type_for_trade_game_percent           | `2000000` on client 1784                                             |
| `working_trash_exchange_keys+0x117`         | u64                                            | world_chat_item_key_count                      | Number of `world_chat_item_keys`, `2` on client 1784                 |
| `working_trash_exchange_keys+0x11F`         | u32[world_chat_item_key_count]                 | world_chat_item_keys                           | Item keys, `17645, 18851` on client 1784                             |
| `world_chat_item_keys+0x00`                 | u32                                            | user_chat_block_with_item                      | Item key, `65208` (Deputy Token) on client 1784                      |
| `world_chat_item_keys+0x04`                 | u64                                            | desert_storm_shielder_character_key_count      | Number of `desert_storm_shielder_character_keys`, `1` on client 1784 |
| `world_chat_item_keys+0x0C`                 | u16[desert_storm_shielder_character_key_count] | desert_storm_shielder_character_keys           | `910` on client 1784                                                 |
| `desert_storm_shielder_character_keys+0x00` | u32                                            | resist_desert_count                            | Number of `resist_desert`, `5` on client 1784                        |
| `desert_storm_shielder_character_keys+0x04` | u32[resist_desert_count]                       | resist_desert                                  | Item keys, `16012, 16016, 18858, 750567, 751503` on client 1784      |
| `resist_desert+0x00`                        | u64                                            | add_resist_value_count                         | Number of `add_resist_values`, `6` on client 1784                    |
| `resist_desert+0x08`                        | i32[add_resist_value_count]                    | add_resist_values                              | `1, 1, 1, 1, 1, 1` on client 1784                                    |
| `add_resist_values+0x00`                    | u64                                            | keep_resist_time                               | `5000` on client 1784                                                |
| `add_resist_values+0x08`                    | u64                                            | ignore_resist_overlap_time                     | `1000` on client 1784                                                |
| `add_resist_values+0x10`                    | i32                                            | defence_pose_decrease_guard_rate               | `500000` on client 1784                                              |
| `add_resist_values+0x14`                    | i32                                            | defence_pose_decrease_damage_rate              | `800000` on client 1784                                              |
| `add_resist_values+0x18`                    | i32                                            | balance_channel_decrease_damage_rate           | `1000000` on client 1784                                             |
| `add_resist_values+0x1C`                    | i32                                            | comeback_standard_time                         | `0` on client 1784                                                   |
| `add_resist_values+0x20`                    | i32                                            | manufacture_cook_validity_time                 | `20` on client 1784                                                  |
| `add_resist_values+0x24`                    | i32                                            | manufacture_cook_add_exp                       | `20` on client 1784                                                  |
| `add_resist_values+0x28`                    | i32                                            | item_upgrade_need_count_percent                | `200000` on client 1784                                              |
| `add_resist_values+0x2C`                    | i32                                            | vehicle_transport_price                        | Sheet `ServantOption`, `100000` on client 1784                       |
| `add_resist_values+0x30`                    | i32                                            | vehicle_transport_time                         | Sheet `ServantOption`, `600` on client 1784                          |
| `add_resist_values+0x34`                    | i16                                            | decrease_max_endurance_to_upgrade_item         | `0` on client 1784                                                   |
| `add_resist_values+0x36`                    | i64                                            | keep_random_item_time                          | `900` on client 1784                                                 |

### Class Balance (164096 bytes)

The sheets `ClassBalance` and `PropertiesBalance`.

| Offset    | Type          | Field              | Notes                                                                   |
| --------- | ------------- | ------------------ | ----------------------------------------------------------------------- |
| `+0x00`   | i32[32][32]   | class_balance      | One row per class, a value per class type in it, all `0` on client 1784 |
| `+0x1000` | i32[200][200] | properties_balance | All `0` on client 1784                                                  |

### Guild Option (variable: 110 bytes + percents)

| Offset                                   | Type                                        | Field                                        | Notes                                                                                                                                                |
| ---------------------------------------- | ------------------------------------------- | -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                                  | u64                                         | king_or_lord_tent_attack_message_cycle       | `60000` on client 1784                                                                                                                               |
| `+0x08`                                  | u64                                         | king_or_lord_tent_attack_percent_count       | Number of `king_or_lord_tent_attack_percents`, `2` on client 1784                                                                                    |
| `+0x10`                                  | i32[king_or_lord_tent_attack_percent_count] | king_or_lord_tent_attack_percents            | `300000, 600000` on client 1784                                                                                                                      |
| `king_or_lord_tent_attack_percents+0x00` | i64                                         | guild_first_level_comporate_tax              | `0` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x08` | i64                                         | guild_second_level_comporate_tax             | `100000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x10` | i64                                         | guild_third_level_comporate_tax              | `250000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x18` | i64                                         | guild_fourth_level_comporate_tax             | `500000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x20` | u64                                         | next_guild_joinable_time                     | `86400` on client 1784                                                                                                                               |
| `king_or_lord_tent_attack_percents+0x28` | i32                                         | guild_tendency_convert_percent_for_explore   | `100000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x2C` | i32                                         | guild_tendency_convert_percent_for_player    | `0` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x30` | i32                                         | guild_tendency_convert_percent_for_guild_war | `0` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x34` | i32                                         | consume_guild_tendency_for_guild_war         | `100000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x38` | i64                                         | increase_exp_member_level_up                 | `1` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x40` | i16                                         | increase_activity_member_level_up            | `3` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x42` | u32[5]                                      | cheer_guild_buffs                            | `4262264833, 4262330369, 4262395905, 4262461441, 4262526977` on client 1784, buff keys `65037` to `65041`, each stored as the key times 65536 plus 1 |
| `king_or_lord_tent_attack_percents+0x56` | i64                                         | reservation_arsha_price                      | `10000000` on client 1784                                                                                                                            |

### Balance Lists (variable: 984 bytes + entries)

Short tables of other sheets. Notes name the sheet of each.

| Offset                            | Type                                                 | Field                            | Notes                                                                                                      |
| --------------------------------- | ---------------------------------------------------- | -------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `+0x00`                           | u32                                                  | price_rate_each_expiration_count | Number of `price_rate_each_expiration`, `11` on client 1784                                                |
| `+0x04`                           | i32[price_rate_each_expiration_count][2]             | price_rate_each_expiration       | Pairs of `ExpirationRate` and `PriceRateExpiration`, `(1000000, 1000000)` first on client 1784             |
| `price_rate_each_expiration+0x00` | Extract List[24]                                     | extract_weapon_rates             | Weapons: enchant level 8 to 15 for difficulty 1, then for 2 and 3                                          |
| `extract_weapon_rates+0x00`       | Extract List[30]                                     | extract_armor_rates              | Armor: enchant level 6 to 15 for difficulty 1, then for 2 and 3                                            |
| `extract_armor_rates+0x00`        | i32[3]                                               | extract_max_rates                | The last `Rate` of each difficulty, `10000, 20000, 30000` on client 1784                                   |
| `extract_armor_rates+0x0C`        | u32                                                  | trade_game_intimacy_areas_count  | Number of `trade_game_intimacy_areas`, `11` on client 1784                                                 |
| `extract_armor_rates+0x10`        | i32[trade_game_intimacy_areas_count][2]              | trade_game_intimacy_areas        | Pairs of `Intimacy` and `SuccessAreaPlusValue`, all `0` on client 1784                                     |
| `trade_game_intimacy_areas+0x00`  | u64                                                  | trade_game_dice_count            | Number of `trade_game_dice`, `3` on client 1784                                                            |
| `trade_game_intimacy_areas+0x08`  | i32[trade_game_dice_count][3]                        | trade_game_dice                  | `DiceType`, `MinValue` and `MaxValue`, all `0` on client 1784                                              |
| `trade_game_dice+0x00`            | i64[27]                                              | respawn_wait_times               | `WaitTime` by respawn type, all `0` on client 1784                                                         |
| `trade_game_dice+0xD8`            | Party Monster Stat[10]                               | party_monster_stats              | See Party Monster Stat                                                                                     |
| `trade_game_dice+0x31C`           | Choice List[32]                                      | customizing_hairs                | Sheet `CustomizingHairOption`. See Choice List                                                             |
| `customizing_hairs+0x00`          | Choice List[32]                                      | customizing_faces                | Sheet `CustomizingFaceOption`. See Choice List                                                             |
| `customizing_faces+0x00`          | Choice List[32]                                      | customizing_voices               | Sheet `CustomizingVoiceOption`. See Choice List                                                            |
| `customizing_voices+0x00`         | Choice List[32]                                      | customizing_face_tattoos         | Sheet `CustomizingFaceTattoOption`. See Choice List                                                        |
| `customizing_face_tattoos+0x00`   | Choice List[32]                                      | customizing_body_tattoos         | Sheet `CustomizingBodyTattoOption`. See Choice List                                                        |
| `customizing_body_tattoos+0x00`   | u32[32]                                              | customizing_clothes              | One value per class, `0` or `3` on client 1784                                                             |
| `customizing_body_tattoos+0x80`   | u32                                                  | use_wp_for_buffs_count           | Number of `use_wp_for_buffs`, `5` on client 1784                                                           |
| `customizing_body_tattoos+0x84`   | u16[use_wp_for_buffs_count][2]                       | use_wp_for_buffs                 | Pairs of `UseWp` and `SkillNo`, `(50, 0)` first on client 1784                                             |
| `use_wp_for_buffs+0x00`           | u32                                                  | trade_supply_price_rates_count   | Number of `trade_supply_price_rates`, `10` on client 1784                                                  |
| `use_wp_for_buffs+0x04`           | i32[trade_supply_price_rates_count][2]               | trade_supply_price_rates         | Pairs of `TradeSupply_LeftCountPerRate` and `TradeSupply_PriceRate`, `(100, 2500000)` first on client 1784 |
| `trade_supply_price_rates+0x00`   | u32                                                  | siege_days_count                 | Number of `siege_days`, `2` on client 1784                                                                 |
| `trade_supply_price_rates+0x04`   | Siege Nation[siege_days_count]                       | siege_days                       | See Siege Nation                                                                                           |
| `siege_days+0x00`                 | u32                                                  | enchant_fail_counts_count        | Number of `enchant_fail_counts`, `500` on client 1784                                                      |
| `siege_days+0x04`                 | Enchant Fail Count[enchant_fail_counts_count]        | enchant_fail_counts              | Sheet `EnchantFailCountOption`. See Enchant Fail Count                                                     |
| `enchant_fail_counts+0x00`        | i32                                                  | min_enchant_fail_count           | The smallest `enchant_fail_count`, set by the loader, `1` on client 1784                                   |
| `enchant_fail_counts+0x04`        | i32                                                  | max_enchant_fail_count           | The largest `enchant_fail_count`, set by the loader, `500` on client 1784                                  |
| `enchant_fail_counts+0x08`        | u32                                                  | enchant_fail_stacks_type_0_count | Number of `enchant_fail_stacks_type_0`, `5` on client 1784                                                 |
| `enchant_fail_counts+0x0C`        | Enchant Fail Stack[enchant_fail_stacks_type_0_count] | enchant_fail_stacks_type_0       | Sheet `EnchantFailStackOption`. See Enchant Fail Stack                                                     |
| `enchant_fail_stacks_type_0+0x00` | u32                                                  | enchant_fail_stacks_type_1_count | Number of `enchant_fail_stacks_type_1`, `5` on client 1784                                                 |
| `enchant_fail_stacks_type_0+0x04` | Enchant Fail Stack[enchant_fail_stacks_type_1_count] | enchant_fail_stacks_type_1       | Sheet `EnchantFailStackOption`. See Enchant Fail Stack                                                     |

### Extract List (variable: 4 bytes + entries)

One enchant level of the sheet `ExtractBlackStone`.

| Offset  | Type               | Field      | Notes                                  |
| ------- | ------------------ | ---------- | -------------------------------------- |
| `+0x00` | u32                | rate_count | Number of `rates`                      |
| `+0x04` | i32[rate_count][2] | rates      | Pairs of `Rate` and the value it gives |

### Party Monster Stat (58 bytes)

A row of the sheet `PartyMonsterStat`.

| Offset  | Type   | Field          | Notes                                                                                |
| ------- | ------ | -------------- | ------------------------------------------------------------------------------------ |
| `+0x00` | f32    | add_dd         |                                                                                      |
| `+0x04` | f32    | add_hit        |                                                                                      |
| `+0x08` | f32    | add_dv         |                                                                                      |
| `+0x0C` | f32    | add_pv         |                                                                                      |
| `+0x10` | f32    | add_hp         |                                                                                      |
| `+0x14` | f32[3] | color          | Red, green and blue, each divided by 255: the sheet's `252, 29, 12` in the first row |
| `+0x20` | i64    | stun_time      |                                                                                      |
| `+0x28` | i32    | knockback_rate |                                                                                      |
| `+0x2C` | i32    | knockdown_rate |                                                                                      |
| `+0x30` | i32    | stun_rate      |                                                                                      |
| `+0x34` | i32    | rigid_rate     |                                                                                      |
| `+0x38` | u16    | drop_group     |                                                                                      |

### Siege Day (32 bytes)

A day of the siege week. The hours count from the start of the week. See Siege
Hours.

| Offset  | Type | Field                  | Notes                                                        |
| ------- | ---- | ---------------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | day                    | `0` to `6`                                                   |
| `+0x04` | i32  | start_hour             | `26` for day 0 on client 1784                                |
| `+0x08` | i32  | end_hour               | `28` for day 0 on client 1784                                |
| `+0x0C` | i32  | today_siege_start_hour | One hour after the end of the previous siege day: `7` for day 0 |
| `+0x10` | i32  | today_siege_end_hour   | One hour after `end_hour`: `29` for day 0                    |
| `+0x14` | i32  | restrict_start_hour    | One hour before `start_hour`: `25` for day 0                 |
| `+0x18` | i32  | restrict_end_hour      | One hour after `end_hour`: `29` for day 0                    |
| `+0x1C` | i32  | guild_join_block_hour  | Two hours before `start_hour`: `24` for day 0                |

### Localizing Option (variable: 771 bytes + classes and region groups)

The middle columns of `LocalizingOption`.

| Offset                                | Type                                             | Field                                                            | Notes                                                                         |
| ------------------------------------- | ------------------------------------------------ | ---------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| `+0x00`                               | i32                                              | item_market_rate                                                 | `40000` on client 1784                                                        |
| `+0x04`                               | i32                                              | item_market_price                                                | `750000` on client 1784                                                       |
| `+0x08`                               | u64                                              | special_stock_tic                                                | `600000` on client 1784                                                       |
| `+0x10`                               | i32                                              | special_stock_down_rate                                          | `30000` on client 1784                                                        |
| `+0x14`                               | i32                                              | item_market_reservation_rate                                     | `450000` on client 1784                                                       |
| `+0x18`                               | i32                                              | item_market_reservation_count                                    | `1` on client 1784                                                            |
| `+0x1C`                               | u64                                              | item_market_reservation_reset_time                               | `43200` on client 1784                                                        |
| `+0x24`                               | i32                                              | item_market_reservation_bonus                                    | `200000` on client 1784                                                       |
| `+0x28`                               | i32                                              | cash_item_restriction_day                                        | `3` on client 1784                                                            |
| `+0x2C`                               | u8                                               | like_name_filter                                                 | `0` on client 1784                                                            |
| `+0x2D`                               | i32                                              | bonus_dd_type                                                    | `1` on client 1784                                                            |
| `+0x31`                               | i16                                              | trade_supply_count_shop                                          | `2` on client 1784                                                            |
| `+0x33`                               | i32                                              | growth_channel_level_limit                                       | `62` on client 1784                                                           |
| `+0x37`                               | i32                                              | skill_free_reset_level_limit                                     | `57` on client 1784                                                           |
| `+0x3B`                               | u8                                               | contents_service_type                                            | `0` on client 1784                                                            |
| `+0x3C`                               | u32                                              | possible_class_count                                             | Number of `possible_classes`, `23` on client 1784                             |
| `+0x40`                               | u8[possible_class_count]                         | possible_classes                                                 | The sheet's 23 class types on client 1784                                     |
| `possible_classes+0x00`               | u32                                              | customize_only_class_count                                       | Number of `customize_only_classes`, `0` on client 1784                        |
| `possible_classes+0x04`               | u8[customize_only_class_count]                   | customize_only_classes                                           | Class types, empty on client 1784                                             |
| `customize_only_classes+0x00`         | u32                                              | accessible_region_group_key_count                                | Number of `accessible_region_group_keys`, `149` on client 1784                |
| `customize_only_classes+0x04`         | u16[accessible_region_group_key_count]           | accessible_region_group_keys                                     | The sheet's 149 region group keys on client 1784, in ascending order          |
| `accessible_region_group_keys+0x00`   | u8                                               | use_password                                                     | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x01`   | u8                                               | use_pc_exchange                                                  | `1` on client 1784                                                            |
| `accessible_region_group_keys+0x02`   | u8                                               | use_wp_at_life_activity                                          | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x03`   | u8                                               | use_wp_at_life_activity_manufacture                              | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x04`   | i32                                              | none_decrease_wp_percent_life_level                              | `10000` on client 1784                                                        |
| `accessible_region_group_keys+0x08`   | i32                                              | none_decrease_wp_max_percent                                     | `300000` on client 1784                                                       |
| `accessible_region_group_keys+0x0C`   | u64                                              | pc_loot_authority_time                                           | `90000` on client 1784                                                        |
| `accessible_region_group_keys+0x14`   | u8                                               | pop_up_toggle                                                    | `1` on client 1784                                                            |
| `accessible_region_group_keys+0x15`   | i16                                              | max_contribute                                                   | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x17`   | i32                                              | character_max_level                                              | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x1B`   | i32                                              | character_exp_reduce_rate                                        | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x1F`   | i32                                              | character_remove_time_check_level                                | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x23`   | i64                                              | low_level_character_remove_time                                  | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x2B`   | i64                                              | character_remove_time                                            | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x33`   | i64                                              | season_character_remove_time                                     | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x3B`   | i64                                              | name_remove_time                                                 | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x43`   | i16                                              | character_remove_except_world_no                                 | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x45`   | u32                                              | character_remove_except_date_ref                                 | Index into `strings`: `2016-11-30 19:00:00` on client 1784                    |
| `accessible_region_group_keys+0x49`   | i64                                              | character_remove_except_time                                     | `600` on client 1784                                                          |
| `accessible_region_group_keys+0x51`   | u8                                               | check_unique_name                                                | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x52`   | i32                                              | price_balance_level                                              | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x56`   | i32                                              | monster_balance_level                                            | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x5A`   | i64                                              | base_price_correction_value_for_cash_item                        | `1` on client 1784                                                            |
| `accessible_region_group_keys+0x62`   | u8                                               | can_register_pearl_item_on_market                                | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x63`   | u8                                               | guild_war_type                                                   | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x64`   | u8                                               | can_make_guild                                                   | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x65`   | i16                                              | vehicle_grade_value                                              | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x67`   | u32                                              | adrenalin_condition_ref                                          | Index into `strings`, `0` on client 1784                                      |
| `accessible_region_group_keys+0x6B`   | i32                                              | awakening_level                                                  | `47` on client 1784                                                           |
| `accessible_region_group_keys+0x6F`   | i32                                              | reset_awakening_level                                            | `49` on client 1784                                                           |
| `accessible_region_group_keys+0x73`   | u32                                              | pvp_condition_ref                                                | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x77`   | u8                                               | default_character_slot                                           | `6` on client 1784                                                            |
| `accessible_region_group_keys+0x78`   | u8                                               | character_slot_limit                                             | `26` on client 1784                                                           |
| `accessible_region_group_keys+0x79`   | u8                                               | default_special_character_slot                                   | `3` on client 1784                                                            |
| `accessible_region_group_keys+0x7A`   | u8                                               | special_character_slot_limit                                     | `5` on client 1784                                                            |
| `accessible_region_group_keys+0x7B`   | u8                                               | death_penalty_type                                               | `1` on client 1784                                                            |
| `accessible_region_group_keys+0x7C`   | i32                                              | penalty_index                                                    | `3` on client 1784                                                            |
| `accessible_region_group_keys+0x80`   | i32                                              | penalty_index_in_desert                                          | `2` on client 1784                                                            |
| `accessible_region_group_keys+0x84`   | i32                                              | preemptive_attack_tendency                                       | `-3000` on client 1784                                                        |
| `accessible_region_group_keys+0x88`   | i32                                              | preemptive_attack_ocean_tendency                                 | `-50000` on client 1784                                                       |
| `accessible_region_group_keys+0x8C`   | i32                                              | pk_tendency_penalty                                              | `-1000` on client 1784                                                        |
| `accessible_region_group_keys+0x90`   | u64                                              | preemptive_strike_keeping_time                                   | `30000` on client 1784                                                        |
| `accessible_region_group_keys+0x98`   | i64                                              | consume_guild_money_for_guild_war                                | `150000` on client 1784                                                       |
| `accessible_region_group_keys+0xA0`   | i64                                              | penalty_time_for_guild_war                                       | `0` on client 1784                                                            |
| `accessible_region_group_keys+0xA8`   | i64                                              | absence_time_for_change_guild_master                             | `1296000` on client 1784                                                      |
| `accessible_region_group_keys+0xB0`   | i32                                              | commission_rate_for_guild_duel                                   | `200000` on client 1784                                                       |
| `accessible_region_group_keys+0xB4`   | u16                                              | daily_available_count_for_guild_duel                             | `1` on client 1784                                                            |
| `accessible_region_group_keys+0xB6`   | i16                                              | installable_siege_tent_count                                     | `0` on client 1784                                                            |
| `accessible_region_group_keys+0xB8`   | i64                                              | consume_guild_money_for_guild_war_continue                       | `0` on client 1784                                                            |
| `accessible_region_group_keys+0xC0`   | i32                                              | percent_guild_money_for_guild_war_continue                       | `5000` on client 1784                                                         |
| `accessible_region_group_keys+0xC4`   | i32                                              | max_percent_guild_money_for_guild_war_continue                   | `30000` on client 1784                                                        |
| `accessible_region_group_keys+0xC8`   | i64                                              | percent_penalty_time_for_guild_war                               | `86400` on client 1784                                                        |
| `accessible_region_group_keys+0xD0`   | i64                                              | guild_war_retry_time                                             | `259200` on client 1784                                                       |
| `accessible_region_group_keys+0xD8`   | i32                                              | protect_guild_member_rate                                        | `0` on client 1784                                                            |
| `accessible_region_group_keys+0xDC`   | i32                                              | max_protect_guild_member_rate                                    | `0` on client 1784                                                            |
| `accessible_region_group_keys+0xE0`   | u32                                              | pc_room_buff                                                     | The buff key times 65536 plus 1, `1` for no buff, `1` on client 1784          |
| `accessible_region_group_keys+0xE4`   | u32                                              | premium_package_buff                                             | The buff key times 65536 plus 1, `1` for no buff, `1` on client 1784          |
| `accessible_region_group_keys+0xE8`   | u32                                              | starter_package_buff                                             | The buff key times 65536 plus 1, `1` for no buff, `1` on client 1784          |
| `accessible_region_group_keys+0xEC`   | u32                                              | pearl_package_buff                                               | The buff key times 65536 plus 1, `1` for no buff, `1` on client 1784          |
| `accessible_region_group_keys+0xF0`   | u32                                              | once_package_buff                                                | The buff key times 65536 plus 1, `1` for no buff, `1` on client 1784          |
| `accessible_region_group_keys+0xF4`   | i32                                              | localizing_market_refund_percent_for_pc_room                     | `0` on client 1784                                                            |
| `accessible_region_group_keys+0xF8`   | i32                                              | localizing_market_refund_percent_for_premium_package             | `0` on client 1784                                                            |
| `accessible_region_group_keys+0xFC`   | i32                                              | localizing_market_refund_percent_for_pc_room_and_premium_package | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x100`  | i64                                              | bidding_wait_time                                                | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x108`  | i32                                              | bidding_succes_rate                                              | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x10C`  | i64                                              | bidding_time                                                     | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x114`  | i64                                              | bidding_join_time                                                | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x11C`  | i32                                              | cpu_busy_rate                                                    | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x120`  | u8                                               | channel_move_only_safety_area                                    | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x121`  | u8                                               | support_loop_navigation_guide                                    | `1` on client 1784                                                            |
| `accessible_region_group_keys+0x122`  | i64                                              | log_out_waiting_time                                             | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x12A`  | i32                                              | first_connect                                                    | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x12E`  | u8                                               | pet_use_count                                                    | `5` on client 1784                                                            |
| `accessible_region_group_keys+0x12F`  | u8                                               | pet_use_count_pc_room                                            | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x130`  | i32[3]                                           | pet_hungry_decrease_value                                        | `-1, -2, -6` on client 1784                                                   |
| `accessible_region_group_keys+0x13C`  | i16                                              | available_register_day_guild_mark                                | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x13E`  | i16                                              | valks_seal_usable_count                                          | `10` on client 1784                                                           |
| `accessible_region_group_keys+0x140`  | i64                                              | auto_fishing_time                                                | `180000` on client 1784                                                       |
| `accessible_region_group_keys+0x148`  | u8                                               | has_pc_exchange_limit                                            | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x149`  | i64                                              | pc_exchange_limit                                                | `0` on client 1784                                                            |
| `accessible_region_group_keys+0x151`  | i16                                              | chat_consume_wp                                                  | `1` on client 1784                                                            |
| `accessible_region_group_keys+0x153`  | i16                                              | chat_guild_advertising                                           | `50` on client 1784                                                           |
| `accessible_region_group_keys+0x155`  | f32                                              | installable_siege_tent_range_limit                               | `20000` on client 1784                                                        |
| `accessible_region_group_keys+0x159`  | i32                                              | installable_minor_siege_tent_limit_count                         | `100` on client 1784                                                          |
| `accessible_region_group_keys+0x15D`  | u32                                              | adventure_start_date_ref                                         | Index into `strings`, `3` on client 1784                                      |
| `accessible_region_group_keys+0x161`  | i16                                              | adventure_period                                                 | `14` on client 1784                                                           |
| `accessible_region_group_keys+0x163`  | i32[20]                                          | adventure_grade_values                                           | `1` to `100` on client 1784                                                   |
| `accessible_region_group_keys+0x1B3`  | Item Count[5]                                    | adventure_reward_items                                           | See Item Count                                                                |
| `accessible_region_group_keys+0x1EF`  | u32                                              | prison_buffs_count                                               | Number of `prison_buffs`, `5` on client 1784                                  |
| `accessible_region_group_keys+0x1F3`  | Prison Buff[prison_buffs_count]                  | prison_buffs                                                     | See Prison Buff                                                               |
| `prison_buffs+0x00`                   | u8                                               | can_register_cash_item_to_item_market_at_p2p                     | `0` on client 1784                                                            |
| `prison_buffs+0x01`                   | i64                                              | murderer_state_time                                              | `1800` on client 1784                                                         |
| `prison_buffs+0x09`                   | u8                                               | opened_desert_pk                                                 | `1` on client 1784                                                            |
| `prison_buffs+0x0A`                   | i32                                              | normal_busy_state_percent                                        | `171000` on client 1784                                                       |
| `prison_buffs+0x0E`                   | i32                                              | very_busy_state_percent                                          | `352000` on client 1784                                                       |
| `prison_buffs+0x12`                   | i64                                              | channel_move_waiting_time                                        | `600000` on client 1784                                                       |
| `prison_buffs+0x1A`                   | i32                                              | channel_move_playerable_user_count                               | `10` on client 1784                                                           |
| `prison_buffs+0x1E`                   | i16                                              | chat_block_by_user_consume_wp                                    | `999` on client 1784                                                          |
| `prison_buffs+0x20`                   | i16                                              | chat_block_wp_rate                                               | `1` on client 1784                                                            |
| `prison_buffs+0x22`                   | i64                                              | chat_block_wp_rate_reset_time                                    | `0` on client 1784                                                            |
| `prison_buffs+0x2A`                   | i16                                              | chat_block_by_user_point                                         | `0` on client 1784. This and the next are server-only columns                 |
| `prison_buffs+0x2C`                   | i16                                              | chat_block_by_user_second                                        | `0` on client 1784                                                            |
| `prison_buffs+0x2E`                   | i16                                              | chat_block_by_guild_master_second                                | `1800` on client 1784                                                         |
| `prison_buffs+0x30`                   | i64                                              | chat_block_by_guild_money                                        | `10000000` on client 1784                                                     |
| `prison_buffs+0x38`                   | i32                                              | max_pet_skill_rate                                               | `500000` on client 1784                                                       |
| `prison_buffs+0x3C`                   | i16                                              | siege_tent_installable_guild_member_count                        | `10` on client 1784                                                           |
| `prison_buffs+0x3E`                   | u8                                               | is_able_to_expand_major_siege                                    | `0` on client 1784                                                            |
| `prison_buffs+0x3F`                   | u8                                               | is_able_to_major_siege_tax_by_week                               | `1` on client 1784                                                            |
| `prison_buffs+0x40`                   | u32                                              | localwar_kill_buff                                               | The buff key times 65536 plus 1, `1` for no buff, buff `15324` on client 1784 |
| `prison_buffs+0x44`                   | u32                                              | localwar_start_buff                                              | The buff key times 65536 plus 1, `1` for no buff, buff `15322` on client 1784 |
| `prison_buffs+0x48`                   | f32                                              | localwar_min_dd                                                  | `130` on client 1784                                                          |
| `prison_buffs+0x4C`                   | f32                                              | localwar_min_pv                                                  | `70` on client 1784                                                           |
| `prison_buffs+0x50`                   | f32                                              | localwar_min_hit                                                 | `380` on client 1784                                                          |
| `prison_buffs+0x54`                   | i16                                              | localwar_start_min_count                                         | `2` on client 1784                                                            |
| `prison_buffs+0x56`                   | f32                                              | siege_min_dd                                                     | `200` on client 1784                                                          |
| `prison_buffs+0x5A`                   | f32                                              | siege_min_pv                                                     | `130` on client 1784                                                          |
| `prison_buffs+0x5E`                   | f32                                              | siege_min_hit                                                    | `580` on client 1784                                                          |
| `prison_buffs+0x62`                   | f32                                              | siege_add_hp                                                     | `500` on client 1784                                                          |
| `prison_buffs+0x66`                   | i32                                              | siege_modify_limite_stat                                         | `450` on client 1784                                                          |
| `prison_buffs+0x6A`                   | i16                                              | notify_world_servant_tier                                        | `8` on client 1784                                                            |
| `prison_buffs+0x6C`                   | i16                                              | drop_balance_level                                               | `0` on client 1784                                                            |
| `prison_buffs+0x6E`                   | u8                                               | cash_shop_gift                                                   | `1` on client 1784                                                            |
| `prison_buffs+0x6F`                   | i16                                              | cash_shop_gift_friend_only_period                                | `0` on client 1784                                                            |
| `prison_buffs+0x71`                   | i16                                              | cash_shop_gift_guild_only_period                                 | `0` on client 1784                                                            |
| `prison_buffs+0x73`                   | i32                                              | cash_shop_gift_limit_level                                       | `60` on client 1784                                                           |
| `prison_buffs+0x77`                   | i64                                              | cash_shop_with_guild_reward                                      | `604800` on client 1784                                                       |
| `prison_buffs+0x7F`                   | i32                                              | local_war_limited_level                                          | `100` on client 1784                                                          |
| `prison_buffs+0x83`                   | f32                                              | local_war_limited_attack                                         | `999` on client 1784                                                          |
| `prison_buffs+0x87`                   | f32                                              | local_war_limited_defense                                        | `999` on client 1784                                                          |
| `prison_buffs+0x8B`                   | f32                                              | local_war_limited_ad_summary                                     | `999` on client 1784                                                          |
| `prison_buffs+0x8F`                   | u32                                              | local_war_winner_rewards_count                                   | Number of `local_war_winner_rewards`, `2` on client 1784                      |
| `prison_buffs+0x93`                   | Item Count[local_war_winner_rewards_count]       | local_war_winner_rewards                                         | See Item Count                                                                |
| `local_war_winner_rewards+0x00`       | u32                                              | local_war_loser_rewards_count                                    | Number of `local_war_loser_rewards`, `2` on client 1784                       |
| `local_war_winner_rewards+0x04`       | Item Count[local_war_loser_rewards_count]        | local_war_loser_rewards                                          | See Item Count                                                                |
| `local_war_loser_rewards+0x00`        | u32                                              | personal_battle_winner_rewards_count                             | Number of `personal_battle_winner_rewards`, `1` on client 1784                |
| `local_war_loser_rewards+0x04`        | Item Count[personal_battle_winner_rewards_count] | personal_battle_winner_rewards                                   | See Item Count                                                                |
| `personal_battle_winner_rewards+0x00` | u32                                              | personal_battle_loser_rewards_count                              | Number of `personal_battle_loser_rewards`, `1` on client 1784                 |
| `personal_battle_winner_rewards+0x04` | Item Count[personal_battle_loser_rewards_count]  | personal_battle_loser_rewards                                    | See Item Count                                                                |
| `personal_battle_loser_rewards+0x00`  | i64                                              | vehicle_movement_experience                                      | `32` on client 1784                                                           |
| `personal_battle_loser_rewards+0x08`  | i16                                              | speed_server_accessible_period                                   | `60` on client 1784                                                           |
| `personal_battle_loser_rewards+0x0A`  | i16                                              | return_speed_server_accessible_period                            | `30` on client 1784                                                           |
| `personal_battle_loser_rewards+0x0C`  | i32                                              | guest_account_limited_level                                      | `99` on client 1784                                                           |
| `personal_battle_loser_rewards+0x10`  | i64                                              | ocean_life_level_experience                                      | `44` on client 1784                                                           |
| `personal_battle_loser_rewards+0x18`  | u8                                               | family_point                                                     | `1` on client 1784                                                            |
| `personal_battle_loser_rewards+0x19`  | i64                                              | waiting_time_for_attendance                                      | `10` on client 1784                                                           |
| `personal_battle_loser_rewards+0x21`  | i64                                              | default_account_expiration_time                                  | `-2` on client 1784                                                           |

### Contents Group Lists (variable: 8 bytes + entries)

See Contents Groups for what the lists hold.

| Offset                 | Type                                 | Field                          | Notes                                                            |
| ---------------------- | ------------------------------------ | ------------------------------ | ---------------------------------------------------------------- |
| `+0x00`                | u32                                  | contents_group_count           | Number of `contents_groups`, `1561` on client 1784               |
| `+0x04`                | Contents Group[contents_group_count] | contents_groups                | See Contents Group                                               |
| `contents_groups+0x00` | u32                                  | open_contents_group_count      | Number of `open_contents_group_key_hashes`, `979` on client 1784 |
| `contents_groups+0x04` | u32[open_contents_group_count]       | open_contents_group_key_hashes | `key_hash` of each open group, ascending. See Contents Groups    |

### Contents Group (8 bytes)

| Offset  | Type | Field                  | Notes                                                                      |
| ------- | ---- | ---------------------- | -------------------------------------------------------------------------- |
| `+0x00` | u32  | key_hash               | Hash of the string `contents_group_key_ref` points at, see Contents Groups |
| `+0x04` | u32  | contents_group_key_ref | Index into `strings`: the decimal group key (`"49"` first on client 1784)  |

### Service Options (variable: 476 bytes + entries)

The `LocalizingOption` columns after the contents group lists.

| Offset                                        | Type                                                               | Field                                              | Notes                                                                                                                                 |
| --------------------------------------------- | ------------------------------------------------------------------ | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                                       | i16                                                                | servant_auction_broadcasting_tier                  | `8` on client 1784                                                                                                                    |
| `+0x02`                                       | u8                                                                 | random_channel                                     | `1` on client 1784                                                                                                                    |
| `+0x03`                                       | u8                                                                 | worker_auction_broadcasting_condtion               | `4` on client 1784                                                                                                                    |
| `+0x04`                                       | i64                                                                | pc_room_user_home_buff_limit_time                  | `-2` on client 1784                                                                                                                   |
| `+0x0C`                                       | f32                                                                | vehicle_resurrection_distance                      | `10000` on client 1784                                                                                                                |
| `+0x10`                                       | i64                                                                | time_zone                                          | `0` on client 1784                                                                                                                    |
| `+0x18`                                       | u32                                                                | url_regex_ref                                      | Index into `strings`, `1564` on client 1784                                                                                           |
| `+0x1C`                                       | u32                                                                | allowed_url_regex_ref                              | Index into `strings`: a regular expression of the web addresses the client opens. The client builds it, no column does                |
| `+0x20`                                       | i64                                                                | siege_volunteer_reward                             | `0` on client 1784                                                                                                                    |
| `+0x28`                                       | i32                                                                | unknown_28                                         | `1000` on client 1784                                                                                                                 |
| `+0x2C`                                       | i64                                                                | unknown_2c                                         | `1000000` on client 1784                                                                                                              |
| `+0x34`                                       | i32                                                                | limited_ap_type                                    | `0` on client 1784                                                                                                                    |
| `+0x38`                                       | u64                                                                | possible_special_character_classes_count           | Number of `possible_special_character_classes`, `23` on client 1784                                                                   |
| `+0x40`                                       | u8[possible_special_character_classes_count]                       | possible_special_character_classes                 | `0` to `31` on client 1784                                                                                                            |
| `possible_special_character_classes+0x00`     | u8                                                                 | data_streaming                                     | `0` on client 1784                                                                                                                    |
| `possible_special_character_classes+0x01`     | i32                                                                | siege_nation_balance                               | `0` on client 1784                                                                                                                    |
| `possible_special_character_classes+0x05`     | i32                                                                | world_boss_nation_balance                          | `1250000` on client 1784                                                                                                              |
| `possible_special_character_classes+0x09`     | i32                                                                | max_random_price                                   | `3000000` on client 1784                                                                                                              |
| `possible_special_character_classes+0x0D`     | i16                                                                | random_shop_consume_wp                             | `50` on client 1784                                                                                                                   |
| `possible_special_character_classes+0x0F`     | i32                                                                | guild_battle_season                                | `0` on client 1784                                                                                                                    |
| `possible_special_character_classes+0x13`     | i32                                                                | harvest_grow_rate_perharvest_level                 | `1000` on client 1784                                                                                                                 |
| `possible_special_character_classes+0x17`     | i32                                                                | possessby_black_spirit_condition_max_lv            | `1` on client 1784                                                                                                                    |
| `possible_special_character_classes+0x1B`     | u16[2]                                                             | possessby_black_spirit_condition_check_start_quest | `650, 3` on client 1784                                                                                                               |
| `possible_special_character_classes+0x1F`     | i64                                                                | use_pearl_per_stamp_standard                       | `400` on client 1784                                                                                                                  |
| `possible_special_character_classes+0x27`     | i64                                                                | weaken_enchant_price                               | `100000` on client 1784                                                                                                               |
| `possible_special_character_classes+0x2F`     | i64                                                                | minor_siege_respawn_wait_min_time                  | `10000` on client 1784                                                                                                                |
| `possible_special_character_classes+0x37`     | i64                                                                | minor_siege_respawn_wait_max_time                  | `60000` on client 1784                                                                                                                |
| `possible_special_character_classes+0x3F`     | i64                                                                | major_siege_respawn_wait_min_time                  | `10000` on client 1784                                                                                                                |
| `possible_special_character_classes+0x47`     | i64                                                                | major_siege_respawn_wait_max_time                  | `60000` on client 1784                                                                                                                |
| `possible_special_character_classes+0x4F`     | i32[8]                                                             | tier_by_stat                                       | `554, 536, 451, 381, 291, 201, 101, 0` on client 1784                                                                                 |
| `possible_special_character_classes+0x6F`     | i32[3]                                                             | high_tier_by_stat                                  | `603, 558, 555` on client 1784                                                                                                        |
| `possible_special_character_classes+0x7B`     | u32                                                                | pet_only_one_count                                 | Number of `pet_only_one`, `6` on client 1784                                                                                          |
| `possible_special_character_classes+0x7F`     | u8[pet_only_one_count]                                             | pet_only_one                                       | `4, 21, 39, 40, 46, 49` on client 1784                                                                                                |
| `pet_only_one+0x00`                           | i32                                                                | dont_pvp_channelitem_drop_buff                     | `500000` on client 1784                                                                                                               |
| `pet_only_one+0x04`                           | i64                                                                | caphras_extraction_price                           | `1` on client 1784                                                                                                                    |
| `pet_only_one+0x0C`                           | i32                                                                | caphras_extraction_rata                            | `1000000` on client 1784                                                                                                              |
| `pet_only_one+0x10`                           | i32                                                                | pvp_damage_balance_rate                            | `1000000` on client 1784                                                                                                              |
| `pet_only_one+0x14`                           | i32                                                                | basic_varied_weight                                | `0` on client 1784                                                                                                                    |
| `pet_only_one+0x18`                           | u8                                                                 | inventory_slot_default                             | `18` on client 1784                                                                                                                   |
| `pet_only_one+0x19`                           | u8                                                                 | storage_slot_default                               | `9` on client 1784                                                                                                                    |
| `pet_only_one+0x1A`                           | u8                                                                 | family_inventory_slot_default                      | `2` on client 1784                                                                                                                    |
| `pet_only_one+0x1B`                           | i32                                                                | family_inventory_weight_default                    | `1000000` on client 1784                                                                                                              |
| `pet_only_one+0x1F`                           | u8                                                                 | family_inventory_slot_max                          | `54` on client 1784                                                                                                                   |
| `pet_only_one+0x20`                           | i32                                                                | family_inventory_weight_max                        | `10000000` on client 1784                                                                                                             |
| `pet_only_one+0x24`                           | i32                                                                | guild_quest_count_limit                            | `10` on client 1784                                                                                                                   |
| `pet_only_one+0x28`                           | i32                                                                | guild_quest_balance                                | `1000000` on client 1784                                                                                                              |
| `pet_only_one+0x2C`                           | i32                                                                | growth_equip_rate                                  | `100000` on client 1784                                                                                                               |
| `pet_only_one+0x30`                           | i32                                                                | shadow_arena_season                                | `3` on client 1784                                                                                                                    |
| `pet_only_one+0x34`                           | i64                                                                | mount_trainer_time                                 | `604800` on client 1784                                                                                                               |
| `pet_only_one+0x3C`                           | i32                                                                | mount_trainer_min_lv                               | `8` on client 1784                                                                                                                    |
| `pet_only_one+0x40`                           | i32                                                                | mount_trainer_reward                               | `200000` on client 1784                                                                                                               |
| `pet_only_one+0x44`                           | i64                                                                | mount_trainer_fee                                  | `100000` on client 1784                                                                                                               |
| `pet_only_one+0x4C`                           | i64                                                                | training_period                                    | `1209600` on client 1784                                                                                                              |
| `pet_only_one+0x54`                           | u32                                                                | box_openable_gold_keys_count                       | Number of `box_openable_gold_keys`, `3` on client 1784                                                                                |
| `pet_only_one+0x58`                           | Box Key[box_openable_gold_keys_count]                              | box_openable_gold_keys                             | See Box Key                                                                                                                           |
| `box_openable_gold_keys+0x00`                 | f32                                                                | major_siege_add_hp                                 | `1000` on client 1784                                                                                                                 |
| `box_openable_gold_keys+0x04`                 | f32                                                                | major_siege_add_hp_decrease                        | `0` on client 1784                                                                                                                    |
| `box_openable_gold_keys+0x08`                 | i32                                                                | monster_spawn_delay_time_rate                      | `1000000` on client 1784                                                                                                              |
| `box_openable_gold_keys+0x0C`                 | u8                                                                 | season_type                                        | `2` on client 1784                                                                                                                    |
| `box_openable_gold_keys+0x0D`                 | u32                                                                | seasonpass_ui_ref                                  | Index into `strings`, column `Seasonpass_UI` of `SeasonCheckPeriod`, `2021-12-22 09:00` on client 1784                                |
| `box_openable_gold_keys+0x11`                 | u32                                                                | seasonpass_period_ref                              | Index into `strings`, column `Seasonpass_Period` of `SeasonCheckPeriod`, `2022-03-02 08:00` on client 1784                            |
| `box_openable_gold_keys+0x15`                 | u32[7]                                                             | web_link_pattern_refs                              | Indexes into `strings`: the patterns of the web pages, such as `/Question/Detail?questionNo=%s`. The client sets them, no column does |
| `box_openable_gold_keys+0x31`                 | i32                                                                | skill_slot_max_limit                               | `5` on client 1784                                                                                                                    |
| `box_openable_gold_keys+0x35`                 | i32                                                                | skill_slot_cash_use_limit                          | `3` on client 1784                                                                                                                    |
| `box_openable_gold_keys+0x39`                 | u16[2]                                                             | quest_for_copy                                     | `21418, 5` on client 1784                                                                                                             |
| `box_openable_gold_keys+0x3D`                 | u32                                                                | need_item_for_copy                                 | Item key, `45026` on client 1784                                                                                                      |
| `box_openable_gold_keys+0x41`                 | i32                                                                | market_reflection_ratio                            | `30000` on client 1784                                                                                                                |
| `box_openable_gold_keys+0x45`                 | i64                                                                | min_price_for_copy                                 | `200000000` on client 1784                                                                                                            |
| `box_openable_gold_keys+0x4D`                 | i64                                                                | max_price_for_copy                                 | `0` on client 1784                                                                                                                    |
| `box_openable_gold_keys+0x55`                 | i64                                                                | caphras_price_for_copy                             | `43000` on client 1784                                                                                                                |
| `box_openable_gold_keys+0x5D`                 | u8                                                                 | sha_free_season                                    | `0` on client 1784                                                                                                                    |
| `box_openable_gold_keys+0x5E`                 | f32                                                                | pc_move_tr_send_term_for_match                     | `0.1` on client 1784                                                                                                                  |
| `box_openable_gold_keys+0x62`                 | f32                                                                | pc_rotation_tr_send_term_for_match                 | `0.1` on client 1784                                                                                                                  |
| `box_openable_gold_keys+0x66`                 | f32                                                                | unknown_box_openable_gold_keys_42                  | `0.2` on client 1784                                                                                                                  |
| `box_openable_gold_keys+0x6A`                 | f32                                                                | unknown_box_openable_gold_keys_46                  | `0.1` on client 1784                                                                                                                  |
| `box_openable_gold_keys+0x6E`                 | f32                                                                | pc_move_tr_send_term_for_race_horse                | `0.05` on client 1784                                                                                                                 |
| `box_openable_gold_keys+0x72`                 | f32                                                                | pc_rotation_tr_send_term_for_race_horse            | `0.05` on client 1784                                                                                                                 |
| `box_openable_gold_keys+0x76`                 | u32                                                                | need_item_for_individual_copy                      | Item key, `320157` on client 1784                                                                                                     |
| `box_openable_gold_keys+0x7A`                 | Transfer Event Buff                                                | transfer_event_buff                                | See Transfer Event Buff                                                                                                               |
| `box_openable_gold_keys+0x9A`                 | i32                                                                | limit_caphras_enchant                              | `20` on client 1784                                                                                                                   |
| `box_openable_gold_keys+0x9E`                 | u8                                                                 | not_allow_season_class                             | `101` on client 1784                                                                                                                  |
| `box_openable_gold_keys+0x9F`                 | u32                                                                | new_olvia_server_life_benefits_count               | Number of `new_olvia_server_life_benefits`, `1` on client 1784                                                                        |
| `box_openable_gold_keys+0xA3`                 | i32[new_olvia_server_life_benefits_count][2]                       | new_olvia_server_life_benefits                     | Pairs of a level and a percentage, `(41, 1000000)` on client 1784                                                                     |
| `new_olvia_server_life_benefits+0x00`         | u32                                                                | new_olvia_server_contribution_benefits_count       | Number of `new_olvia_server_contribution_benefits`, `3` on client 1784                                                                |
| `new_olvia_server_life_benefits+0x04`         | Contribution Benefit[new_olvia_server_contribution_benefits_count] | new_olvia_server_contribution_benefits             | See Contribution Benefit                                                                                                              |
| `new_olvia_server_contribution_benefits+0x00` | u8                                                                 | life_benefit_apply_server                          | `1` on client 1784                                                                                                                    |
| `new_olvia_server_contribution_benefits+0x01` | u8                                                                 | contribution_benefit_apply_server                  | `1` on client 1784                                                                                                                    |
| `new_olvia_server_contribution_benefits+0x02` | i32                                                                | max_cheer_up_count                                 | `1000` on client 1784                                                                                                                 |
| `new_olvia_server_contribution_benefits+0x06` | i64                                                                | trade_wait_item_price                              | `20000000000` on client 1784                                                                                                          |
| `new_olvia_server_contribution_benefits+0x0E` | i64                                                                | yarr_limit_time                                    | `45` on client 1784                                                                                                                   |
| `new_olvia_server_contribution_benefits+0x16` | i64                                                                | yarr_npc_limit_time                                | `20` on client 1784                                                                                                                   |

### Class Options (variable: 63 bytes + entries)

The last `LocalizingOption` columns.

| Offset                        | Type                             | Field                               | Notes                                                                 |
| ----------------------------- | -------------------------------- | ----------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                       | u32                              | main_and_arousal_rates_count        | Number of `main_and_arousal_rates`, `0` on client 1784                |
| `+0x04`                       | u8[main_and_arousal_rates_count] | main_and_arousal_rates              | Empty on client 1784                                                  |
| `main_and_arousal_rates+0x00` | f32                              | otp_add_attack                      | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x04` | f32                              | otp_add_defense                     | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x08` | u32                              | cash_item_weight_keys_count         | Number of `cash_item_weight_keys`, `6` on client 1784                 |
| `main_and_arousal_rates+0x0C` | u32[cash_item_weight_keys_count] | cash_item_weight_keys               | Item keys, `17553, 17554, 17597, 17670, 17324, 450108` on client 1784 |
| `cash_item_weight_keys+0x00`  | u8                               | arena_season                        | `2` on client 1980                                                    |
| `cash_item_weight_keys+0x01`  | i32[2]                           | item_probability_max_groups         | `3000000, 1000000` on client 1980                                     |
| `cash_item_weight_keys+0x09`  | i32                              | artifact_inventory_count            | `30` on client 1980                                                   |
| `cash_item_weight_keys+0x0D`  | i32                              | artifact_set_count                  | `10` on client 1980                                                   |
| `cash_item_weight_keys+0x11`  | u32                              | unknown_after_cash_item_weight_keys | `230` on client 1980                                                  |
| `cash_item_weight_keys+0x15`  | u32                              | possible_class_ref                  | Index into `strings`, `1575` on client 1784                           |
| `cash_item_weight_keys+0x19`  | u32                              | customize_only_class_ref            | Index into `strings`, `1576` on client 1784                           |
| `cash_item_weight_keys+0x1D`  | u32                              | drop_event_condition_ref            | Index into `strings`, `1577` on client 1784                           |
| `cash_item_weight_keys+0x21`  | u16                              | drop_event_main_group_key           | `55944` on client 1784                                                |
| `cash_item_weight_keys+0x23`  | u32                              | collect_drop_event_condition_ref    | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x27`  | u16                              | collect_drop_event_main_group_key   | `55945` on client 1784                                                |
| `cash_item_weight_keys+0x29`  | u32                              | fishing_drop_event_condition_ref    | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x2D`  | u16                              | fishing_drop_event_main_group_key   | `55946` on client 1784                                                |

### Penalty Lists (variable: 168 bytes + entries)

The per-user buffs, the party rates, what a death costs by tendency and the auto level table.

| Offset                                   | Type                                            | Field                                   | Notes                                                                                                                                     |
| ---------------------------------------- | ----------------------------------------------- | --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                                  | u64                                             | tax_percent_by_week_count               | Number of `tax_percent_by_week`, `10` on client 1784                                                                                      |
| `+0x08`                                  | i32[tax_percent_by_week_count]                  | tax_percent_by_week                     | Sheet `MajorSiegeTaxPercentByWeek`, `500000, 600000, 700000, 900000, 1000000, 1000000, 1000000, 1000000, 1000000, 1000000` on client 1784 |
| `tax_percent_by_week+0x00`               | u32[20]                                         | user_charge_buffs                       | By charge type, the buff key times 65536 plus 1, `1` for no buff. Buffs `59815` and `52505` at index 15 and 16 on client 1784             |
| `tax_percent_by_week+0x50`               | u32                                             | party_experience_options_count          | Number of `party_experience_options`, `4` on client 1784                                                                                  |
| `tax_percent_by_week+0x54`               | i32[party_experience_options_count][2]          | party_experience_options                | Pairs of `MemberCount` and a percentage, `(2, 1200000)` first on client 1784                                                              |
| `party_experience_options+0x00`          | u64                                             | broken_socket_penalties_count           | Number of `broken_socket_penalties`, `4` on client 1784                                                                                   |
| `party_experience_options+0x08`          | i32[broken_socket_penalties_count][5]           | broken_socket_penalties                 | Sheet `BrokenSocket`, rows of type `PenaltyIndex`: tendency, `minCount`, `maxCount` and the same two by monster                           |
| `broken_socket_penalties+0x00`           | u64                                             | broken_socket_penalties_in_desert_count | Number of `broken_socket_penalties_in_desert`, `5` on client 1784                                                                         |
| `broken_socket_penalties+0x08`           | i32[broken_socket_penalties_in_desert_count][5] | broken_socket_penalties_in_desert       | Sheet `BrokenSocket`, rows of type `PenaltyIndexInDesert`                                                                                 |
| `broken_socket_penalties_in_desert+0x00` | u64                                             | weaken_item_penalties_count             | Number of `weaken_item_penalties`, `4` on client 1784                                                                                     |
| `broken_socket_penalties_in_desert+0x08` | i32[weaken_item_penalties_count][5]             | weaken_item_penalties                   | Sheet `WeakenItem`, rows of type `PenaltyIndex`: tendency, `minCount`, `maxCount` and the same two by monster                             |
| `weaken_item_penalties+0x00`             | u64                                             | weaken_item_penalties_in_desert_count   | Number of `weaken_item_penalties_in_desert`, `6` on client 1784                                                                           |
| `weaken_item_penalties+0x08`             | i32[weaken_item_penalties_in_desert_count][5]   | weaken_item_penalties_in_desert         | Sheet `WeakenItem`, rows of type `PenaltyIndexInDesert`                                                                                   |
| `weaken_item_penalties_in_desert+0x00`   | u64                                             | item_drop_penalties_count               | Number of `item_drop_penalties`, `6` on client 1784                                                                                       |
| `weaken_item_penalties_in_desert+0x08`   | i32[item_drop_penalties_count][5]               | item_drop_penalties                     | Sheet `ItemDrop`, rows of type `PenaltyIndex`: tendency, `minCount`, `maxCount` and the same two by monster                               |
| `item_drop_penalties+0x00`               | u64                                             | item_drop_penalties_in_desert_count     | Number of `item_drop_penalties_in_desert`, `6` on client 1784                                                                             |
| `item_drop_penalties+0x08`               | i32[item_drop_penalties_in_desert_count][5]     | item_drop_penalties_in_desert           | Sheet `ItemDrop`, rows of type `PenaltyIndexInDesert`                                                                                     |
| `item_drop_penalties_in_desert+0x00`     | u64                                             | exp_down_penalties_count                | Number of `exp_down_penalties`, `4` on client 1784                                                                                        |
| `item_drop_penalties_in_desert+0x08`     | i32[exp_down_penalties_count][5]                | exp_down_penalties                      | Sheet `ExpDown`, rows of type `PenaltyIndex`: tendency, `minDownRate`, `maxDownRate` and the same two by monster                          |
| `exp_down_penalties+0x00`                | u64                                             | exp_down_penalties_in_desert_count      | Number of `exp_down_penalties_in_desert`, `2` on client 1784                                                                              |
| `exp_down_penalties+0x08`                | i32[exp_down_penalties_in_desert_count][5]      | exp_down_penalties_in_desert            | Sheet `ExpDown`, rows of type `PenaltyIndexInDesert`                                                                                      |
| `exp_down_penalties_in_desert+0x00`      | u32                                             | monster_balances_count                  | Number of `monster_balances`, `0` on client 1784                                                                                          |
| `exp_down_penalties_in_desert+0x04`      | Monster Balance[monster_balances_count]         | monster_balances                        | Empty on client 1784                                                                                                                      |
| `monster_balances+0x00`                  | u64                                             | auto_level_ups_count                    | Number of `auto_level_ups`, `100` on client 1784                                                                                          |
| `monster_balances+0x08`                  | Auto Level Up[auto_level_ups_count]             | auto_level_ups                          | Sheet `AutoLevelUp`. See Auto Level Up                                                                                                    |

### Monster Balance (34 bytes)

A row of the sheet `MonsterBalance`.

| Offset  | Type   | Field         | Notes                              |
| ------- | ------ | ------------- | ---------------------------------- |
| `+0x00` | u16    | character_key | Character key                      |
| `+0x02` | i32[8] | vary_percents | The eight `Vary...Percent` columns |

### Guild Duel (variable: 65 bytes + entries)

The sheet `GuildDuel` and the tables after it.

| Offset                            | Type                                                 | Field                                                   | Notes                                                        |
| --------------------------------- | ---------------------------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------ |
| `+0x00`                           | u64                                                  | target_kill_counts_count                                | Number of `target_kill_counts`, `3` on client 1784           |
| `+0x08`                           | i32[target_kill_counts_count]                        | target_kill_counts                                      | `300, 600, 1000` on client 1784                              |
| `target_kill_counts+0x00`         | u64                                                  | bettings_count                                          | Number of `bettings`, `5` on client 1784                     |
| `target_kill_counts+0x08`         | i32[bettings_count]                                  | bettings                                                | `3000000, 6000000, 10000000, 50000000, 100000000` on client 1784 |
| `bettings+0x00`                   | i32                                                  | min_target_kill_count                                   | `300` on client 1784, the smallest of `target_kill_counts`   |
| `bettings+0x04`                   | i32                                                  | max_betting                                             | `100000000` on client 1784, the largest of `bettings`        |
| `bettings+0x08`                   | u32                                                  | main_channel_spawn_options_count                        | Number of `main_channel_spawn_options`, `0` on client 1784   |
| `bettings+0x0C`                   | Main Channel Spawn[main_channel_spawn_options_count] | main_channel_spawn_options                              | Empty on client 1784                                         |
| `main_channel_spawn_options+0x00` | u32                                                  | extractions_count                                       | Number of `extractions`, `7` on client 1784                  |
| `main_channel_spawn_options+0x04` | Extraction[extractions_count]                        | extractions                                             | Sheet `Extraction`. See Extraction                           |
| `extractions+0x00`                | i32                                                  | siege_valunteer_max_count                               | Sheet `EtcOption`, `50` on client 1784                       |
| `extractions+0x04`                | i16                                                  | item_market_cahs_item_sale_able_count_per_user          | Sheet `ItemMarketCashItemSaleOption`, `5` on client 1784     |
| `extractions+0x06`                | u8                                                   | item_market_cash_item_sale_able_count_reset_day_of_week | Sheet `ItemMarketCashItemSaleOption`, `0` on client 1784     |
| `extractions+0x07`                | i16                                                  | item_market_cash_item_sale_able_count_reset_hour        | Sheet `ItemMarketCashItemSaleOption`, `4` on client 1784     |
| `extractions+0x09`                | u64                                                  | battle_point_rewards_count                              | Number of `battle_point_rewards`, `30` on client 1784        |
| `extractions+0x11`                | Point Reward[battle_point_rewards_count]             | battle_point_rewards                                    | Sheet `FamilyPointReward`. See Point Reward                  |
| `battle_point_rewards+0x00`       | u64                                                  | life_point_rewards_count                                | Number of `life_point_rewards`, `30` on client 1784          |
| `battle_point_rewards+0x08`       | Point Reward[life_point_rewards_count]               | life_point_rewards                                      | Sheet `FamilyPointReward`. See Point Reward                  |
| `life_point_rewards+0x00`         | u64                                                  | etc_point_rewards_count                                 | Number of `etc_point_rewards`, `30` on client 1784           |
| `life_point_rewards+0x08`         | Point Reward[etc_point_rewards_count]                | etc_point_rewards                                       | Sheet `FamilyPointReward`. See Point Reward                  |

### Extraction (9 bytes)

A row of the sheet `Extraction`.

| Offset  | Type | Field      | Notes                       |
| ------- | ---- | ---------- | --------------------------- |
| `+0x00` | u8   | equip_type |                             |
| `+0x01` | i64  | unknown_01 | `13` to `34` on client 1784 |

### Special Character (variable: 51 bytes + entries)

`EtcOption` columns, then the fairy and knowledge tables.

| Offset                      | Type                                            | Field                            | Notes                                                                                                |
| --------------------------- | ----------------------------------------------- | -------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `+0x00`                     | i64                                             | max_family_point_reward_money    | `1000000000` on client 1980                                                                          |
| `+0x08`                     | i32                                             | special_character_level          | `60` on client 1784                                                                                  |
| `+0x0C`                     | i16                                             | special_character_skill_point    | `4000` on client 1784                                                                                |
| `+0x0E`                     | i64                                             | special_character_support_silver | `100000` on client 1784                                                                              |
| `+0x16`                     | i32                                             | limit_fusion_skill_level         | `56` on client 1784                                                                                  |
| `+0x1A`                     | u8                                              | notify_packet_optimize           | `0` on client 1784                                                                                   |
| `+0x1B`                     | u64                                             | auto_skill_point_ups_count       | Number of `auto_skill_point_ups`, `2001` on client 1784                                              |
| `+0x23`                     | Auto Skill Point Up[auto_skill_point_ups_count] | auto_skill_point_ups             | Sheet `AutoSkillPointUp`. See Auto Skill Point Up                                                    |
| `auto_skill_point_ups+0x00` | i32                                             | check_member_count               | `3` on client 1784                                                                                   |
| `auto_skill_point_ups+0x04` | u32                                             | fairy_debuff_items_count         | Number of `fairy_debuff_items`, `2` on client 1784                                                   |
| `auto_skill_point_ups+0x08` | Fairy Debuff Item[fairy_debuff_items_count]     | fairy_debuff_items               | Sheet `Fairy_UseItem_ByDebuff_Table`. See Fairy Debuff Item                                          |
| `fairy_debuff_items+0x00`   | u32                                             | fairy_lanterns_count             | Number of `fairy_lanterns`, `20` on client 1784                                                      |
| `fairy_debuff_items+0x04`   | Fairy Lantern[fairy_lanterns_count]             | fairy_lanterns                   | Sheet `Fairy_Lantern_Table`. See Fairy Lantern                                                       |
| `fairy_lanterns+0x00`       | u32                                             | knowledge_point_buffs_count      | Number of `knowledge_point_buffs`, `10` on client 1784                                               |
| `fairy_lanterns+0x04`       | i32[knowledge_point_buffs_count][3]             | knowledge_point_buffs            | `KnowledgePoint`, `BattleExpPercent` and `DropItemPercent`, `(8000, 0, 200000)` first on client 1784 |

### Fairy Debuff Item (6 bytes)

A row of the sheet `Fairy_UseItem_ByDebuff_Table`.

| Offset  | Type | Field    | Notes    |
| ------- | ---- | -------- | -------- |
| `+0x00` | u16  | buff_key | Buff key |
| `+0x02` | u32  | item_key | Item key |

### Drop Buffs (variable: 124 bytes + entries)

A list no loader names, then the sheets `DropBuffByOccupySiege` and `SupportPointBonusStat`.

| Offset            | Type                        | Field                        | Notes                                                                                                 |
| ----------------- | --------------------------- | ---------------------------- | ----------------------------------------------------------------------------------------------------- |
| `+0x00`           | u32                         | unknown_00                   | Number of `unknown_04`, `0` on client 1784                                                            |
| `+0x04`           | Guild Incentive[unknown_00] | unknown_04                   | Empty on client 1784                                                                                  |
| `unknown_04+0x00` | u32[10]                     | occupy_siege_item_drop_buffs | Sheet `DropBuffByOccupySiege`, `0, 0, 500000, 500000, 500000, 0, 500000, 500000, 0, 0` on client 1980 |
| `unknown_04+0x28` | u32[10]                     | occupy_siege_etc_drop_buffs  | Sheet `DropBuffByOccupySiege`. All `0` on client 1980                                                 |
| `unknown_04+0x50` | f32[10]                     | support_point_bonus_stats    | Sheet `SupportPointBonusStat`, `0, 1, 2, 3, 5, 5, 5, 5, 5, 5` on client 1784                          |

### Siege Options (variable: 154 bytes + entries)

Columns of `SiegeOption`, `GuildOption`, `LocalizingOption` and `EtcOption`.

| Offset                   | Type                         | Field                                         | Notes                                                         |
| ------------------------ | ---------------------------- | --------------------------------------------- | ------------------------------------------------------------- |
| `+0x00`                  | i32                          | major_siege_attack_guild_reward_minimum       | `0` on client 1784                                            |
| `+0x04`                  | i32                          | major_siege_attack_guild_reward_maximum       | `200000` on client 1784                                       |
| `+0x08`                  | i32                          | major_siege_attack_guild_reward_rate_per_tick | `20000` on client 1784                                        |
| `+0x0C`                  | i64                          | major_siege_attack_guild_reward_tick_time     | `600` on client 1784                                          |
| `+0x14`                  | i64                          | siege_max_resource                            | `500` on client 1784                                          |
| `+0x1C`                  | u32                          | siege_keep_counts_count                       | Number of `siege_keep_counts`, `5` on client 1784             |
| `+0x20`                  | i32[siege_keep_counts_count] | siege_keep_counts                             | `0, 20000, 40000, 60000, 100000` on client 1784               |
| `siege_keep_counts+0x00` | i32                          | tutorial_level                                | Sheet `EtcOption`, `15` on client 1784                        |
| `siege_keep_counts+0x04` | Incentive Tax                | guild_incentive_tax_low                       | Sheet `GuildOption`. See Incentive Tax                        |
| `siege_keep_counts+0x10` | Incentive Tax                | guild_incentive_tax_high                      | Sheet `GuildOption`. See Incentive Tax                        |
| `siege_keep_counts+0x1C` | u8                           | guild_ware_house_slot_default                 | Sheet `BattleOption`, `9` on client 1784                      |
| `siege_keep_counts+0x1D` | f32                          | limit_defence_point                           | Sheet `EtcOption`, `0` on client 1784                         |
| `siege_keep_counts+0x21` | i64                          | main_link_class                               | A bit per class type, `32` on client 1784                     |
| `siege_keep_counts+0x29` | i32                          | main_link_character_exp_rate                  | Sheet `LocalizingOption`, `1000000` on client 1784            |
| `siege_keep_counts+0x2D` | i32                          | main_link_character_skill_exp_rate            | Sheet `LocalizingOption`, `1000000` on client 1784            |
| `siege_keep_counts+0x31` | i32                          | sub_link_character_level                      | Sheet `LocalizingOption`, `60` on client 1784                 |
| `siege_keep_counts+0x35` | i32                          | sub_link_character_exp_rate                   | Sheet `LocalizingOption`, `1000000` on client 1784            |
| `siege_keep_counts+0x39` | i32                          | sub_link_character_skill_exp_rate             | Sheet `LocalizingOption`, `1000000` on client 1784            |
| `siege_keep_counts+0x3D` | i64                          | max_volunteer_contract_amount                 | Sheet `GuildOption`, `10000000` on client 1784                |
| `siege_keep_counts+0x45` | i64                          | max_volunteer_contract_benefit                | Sheet `GuildOption`, `20000000` on client 1784                |
| `siege_keep_counts+0x4D` | i64                          | guild_vacation_return_time                    | Sheet `GuildOption`, `14400` on client 1784                   |
| `siege_keep_counts+0x55` | i32                          | item_auction_minimum_bid_percent              | Sheet `EtcOption`, `10000` on client 1784                     |
| `siege_keep_counts+0x59` | i32                          | sail_folding_wind                             | Sheet `ServantOption`, `0` on client 1784                     |
| `siege_keep_counts+0x5D` | u8                           | default_item_access_level                     | Sheet `BattleOption`, `0` on client 1784                      |
| `siege_keep_counts+0x5E` | i32                          | guild_join_request_limit                      | Sheet `GuildOption`, `5` on client 1784                       |
| `siege_keep_counts+0x62` | i32                          | guild_advertise_reset_seconds                 | `guild_advertise_reset_time` times 60, `10800` on client 1784 |
| `siege_keep_counts+0x66` | i32                          | guild_advertise_reset_time                    | Sheet `GuildOption`, `180` on client 1784                     |
| `siege_keep_counts+0x6A` | i32                          | fever_time_description                        | The column `FeverTime.Description`, `500000` on client 1784   |
| `siege_keep_counts+0x6E` | i32                          | delivery_seal_silver_rate                     | Sheet `DeliverySealRate`, `500000` on client 1784             |
| `siege_keep_counts+0x72` | i32                          | delivery_seal_shell_rate                      | Sheet `DeliverySealRate`, `50000` on client 1784              |
| `siege_keep_counts+0x76` | u32                          | tp_item_key                                   | Sheet `EtcOption`, Item key, `16001` on client 1784           |

### Guide Quests (variable: 24 bytes + entries)

`EtcOption` columns, `InteractionTitleKey` and `EtcQuestOption`.

| Offset                        | Type                                         | Field                          | Notes                                                                     |
| ----------------------------- | -------------------------------------------- | ------------------------------ | ------------------------------------------------------------------------- |
| `+0x00`                       | u32                                          | boss_alert_check_times_count   | Number of `boss_alert_check_times`, `4` on client 1784                    |
| `+0x04`                       | i32[boss_alert_check_times_count]            | boss_alert_check_times         | `0, 5, 15, 30` on client 1784                                             |
| `boss_alert_check_times+0x00` | i32                                          | main_channel_set_cool_time     | Sheet `GuildOption`, `2592000` on client 1784                             |
| `boss_alert_check_times+0x04` | u32                                          | interaction_title_keys_count   | Number of `interaction_title_keys`, `3` on client 1784                    |
| `boss_alert_check_times+0x08` | Title Key List[interaction_title_keys_count] | interaction_title_keys         | See Title Key List                                                        |
| `interaction_title_keys+0x00` | u32                                          | awaken_guide_quests_count      | Number of `awaken_guide_quests`, `2` on client 1784                       |
| `interaction_title_keys+0x04` | u16[awaken_guide_quests_count][2]            | awaken_guide_quests            | Pairs of a quest group and a quest: `(368, 37), (369, 27)` on client 1784 |
| `awaken_guide_quests+0x00`    | u16[2]                                       | winter_mountain_start_quest_no | Sheet `EtcQuestOption`, `7500, 1` on client 1784                          |
| `awaken_guide_quests+0x04`    | u16[2]                                       | winter_mountain_end_quest_no   | Sheet `EtcQuestOption`, `7500, 120` on client 1784                        |

### Killer Hunt (84 bytes)

The sheet `KillerHunt`.

| Offset  | Type | Field                              | Notes              |
| ------- | ---- | ---------------------------------- | ------------------ |
| `+0x00` | i32  | killer_hunt_season                 | `0` on client 1784 |
| `+0x04` | i64  | evil_reputation_increase_time      | `0` on client 1784 |
| `+0x0C` | i32  | max_evil_reputation                | `0` on client 1784 |
| `+0x10` | i32  | attack_evil_reputation             | `0` on client 1784 |
| `+0x14` | i32  | evil_reputation_constant           | `0` on client 1784 |
| `+0x18` | i32  | evil_reputation_decrease           | `0` on client 1784 |
| `+0x1C` | i32  | reputation_increase                | `0` on client 1784 |
| `+0x20` | i32  | evil_reputation_decrease_cost      | `0` on client 1784 |
| `+0x24` | i32  | reputation_bonus_standard          | `0` on client 1784 |
| `+0x28` | i32  | reputation_bonus                   | `0` on client 1784 |
| `+0x2C` | i32  | max_wanted_count                   | `0` on client 1784 |
| `+0x30` | i64  | max_wanted_cost                    | `0` on client 1784 |
| `+0x38` | i64  | min_wanted_cost                    | `0` on client 1784 |
| `+0x40` | i32  | reputation_increase_cool_time      | `0` on client 1784 |
| `+0x44` | i32  | evil_reputation_decrease_cool_time | `0` on client 1784 |
| `+0x48` | i32  | declaration_cool_time              | `0` on client 1784 |
| `+0x4C` | i32  | evil_reputation_minimum_value      | `0` on client 1784 |
| `+0x50` | i32  | evil_reputation_maximum_value      | `0` on client 1784 |

### Item Lists (variable: 43 bytes + entries)

The last `EtcOption` and `BattleOption` columns.

| Offset                        | Type                              | Field                        | Notes                                                                         |
| ----------------------------- | --------------------------------- | ---------------------------- | ----------------------------------------------------------------------------- |
| `+0x00`                       | f32[3]                            | quiz_teleport                | `183490.2, -5066.12, 404629.8` on client 1784                                 |
| `+0x0C`                       | i16                               | quiz_region                  | `433` on client 1784                                                          |
| `+0x0E`                       | i32                               | dealer_check_limit_distance  | `1000` on client 1784                                                         |
| `+0x12`                       | u32                               | vehicle_add_stat_items_count | Number of `vehicle_add_stat_items`, `4` on client 1784                        |
| `+0x16`                       | u32[vehicle_add_stat_items_count] | vehicle_add_stat_items       | Sheet `ServantOption`, Item keys, `50823, 50824, 50825, 50826` on client 1784 |
| `vehicle_add_stat_items+0x00` | u32                               | safe_zone_clock_items_count  | Number of `safe_zone_clock_items`, `57` on client 1784                        |
| `vehicle_add_stat_items+0x04` | u32[safe_zone_clock_items_count]  | safe_zone_clock_items        | Sheet `IsOnlySafeZoneClock`, Item keys, `606087` to `606226` on client 1784   |
| `safe_zone_clock_items+0x00`  | u32                               | sp_change_items_count        | Number of `sp_change_items`, `115` on client 1784                             |
| `safe_zone_clock_items+0x04`  | u32[sp_change_items_count]        | sp_change_items              | Sheet `SpChangeItemList`, Item keys, `19020` to `606080` on client 1784       |
| `sp_change_items+0x00`        | u8                                | unknown_sp_change_items_00   | `0` on client 1784. See Open Questions                                        |
| `sp_change_items+0x01`        | i32                               | fight_level_limit            | Sheet `BattleOption`, `20` on client 1784                                     |
| `sp_change_items+0x05`        | i32                               | dont_aggro_monster_lv_limit  | `30` on client 1784                                                           |
| `sp_change_items+0x09`        | i32                               | pvp_resist_rate              | Sheet `BattleOption`, `800000` on client 1784                                 |

### Record End (variable: 28 bytes + entries)

Columns added patch by patch after client 1784. See Field Names.

| Offset  | Type                                 | Field                           | Notes                                                                                |
| ------- | ------------------------------------ | ------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00` | u32                                  | moon_stone_item_key             | Item key, `757562` on client 1980                                                    |
| `+0x04` | i64[2]                               | agris_field_max_times           | `3900000, 1000` on client 1980                                                       |
| `+0x14` | u16[2]                               | marny_wave_condition            | A quest group and a quest, `7548, 2` on client 1980                                  |
| `+0x18` | u32                                  | exception_way_region_keys_count | Number of `exception_way_region_keys`, `29` on client 1980                           |
| `+0x1C` | u16[exception_way_region_keys_count] | exception_way_region_keys       | Sheet `ExceptionWay`, region keys in ascending order, `433` to `1103` on client 1980 |

## Layout 17

Layout 18 without the u32 `230` before `possible_class_ref`.

### Class Options (variable: 59 bytes + entries)

The last `LocalizingOption` columns.

| Offset                        | Type                             | Field                             | Notes                                                                 |
| ----------------------------- | -------------------------------- | --------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                       | u32                              | main_and_arousal_rates_count      | Number of `main_and_arousal_rates`, `0` on client 1784                |
| `+0x04`                       | u8[main_and_arousal_rates_count] | main_and_arousal_rates            | Empty on client 1784                                                  |
| `main_and_arousal_rates+0x00` | f32                              | otp_add_attack                    | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x04` | f32                              | otp_add_defense                   | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x08` | u32                              | cash_item_weight_keys_count       | Number of `cash_item_weight_keys`, `6` on client 1784                 |
| `main_and_arousal_rates+0x0C` | u32[cash_item_weight_keys_count] | cash_item_weight_keys             | Item keys, `17553, 17554, 17597, 17670, 17324, 450108` on client 1784 |
| `cash_item_weight_keys+0x00`  | u8                               | arena_season                      | `2` on client 1969                                                    |
| `cash_item_weight_keys+0x01`  | i32[2]                           | item_probability_max_groups       | `3000000, 1000000` on client 1969                                     |
| `cash_item_weight_keys+0x09`  | i32                              | artifact_inventory_count          | `30` on client 1969                                                   |
| `cash_item_weight_keys+0x0D`  | i32                              | artifact_set_count                | `10` on client 1969                                                   |
| `cash_item_weight_keys+0x11`  | u32                              | possible_class_ref                | Index into `strings`, `1575` on client 1784                           |
| `cash_item_weight_keys+0x15`  | u32                              | customize_only_class_ref          | Index into `strings`, `1576` on client 1784                           |
| `cash_item_weight_keys+0x19`  | u32                              | drop_event_condition_ref          | Index into `strings`, `1577` on client 1784                           |
| `cash_item_weight_keys+0x1D`  | u16                              | drop_event_main_group_key         | `55944` on client 1784                                                |
| `cash_item_weight_keys+0x1F`  | u32                              | collect_drop_event_condition_ref  | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x23`  | u16                              | collect_drop_event_main_group_key | `55945` on client 1784                                                |
| `cash_item_weight_keys+0x25`  | u32                              | fishing_drop_event_condition_ref  | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x29`  | u16                              | fishing_drop_event_main_group_key | `55946` on client 1784                                                |

## Layout 16

Layout 17 without the `ExceptionWay` region keys at the end of the record.

### File Layout

| Offset                       | Type                           | Field                                     | Notes                                               |
| ---------------------------- | ------------------------------ | ----------------------------------------- | --------------------------------------------------- |
| `+0x00`                      | char[4]                        | magic                                     | ASCII `PABR`                                        |
| `+0x04`                      | i32                            | back_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x08`                      | i32                            | counter_attack_damage_rate                | `0` on client 1784                                  |
| `+0x0C`                      | i32                            | down_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x10`                      | i32                            | air_attack_damage_rate                    | `0` on client 1784                                  |
| `+0x14`                      | i32                            | speed_attack_damage_rate                  | `0` on client 1784                                  |
| `+0x18`                      | i64                            | action_restriction_remain_tick            | `0` on client 1784                                  |
| `+0x20`                      | i64                            | inn_rental_time                           | `216000` on client 1784                             |
| `+0x28`                      | i16                            | inn_room_service_time                     | `1` on client 1784                                  |
| `+0x2A`                      | u64                            | decrease_drop_rates_count                 | Number of `decrease_drop_rates`, `1` on client 1784 |
| `+0x32`                      | u32[decrease_drop_rates_count] | decrease_drop_rates                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x00`   | u32                            | summon_monster_count_limit                | `10` on client 1784                                 |
| `decrease_drop_rates+0x04`   | i32                            | percent_damage_pv_rate                    | `3200` on client 1784                               |
| `decrease_drop_rates+0x08`   | f32                            | max_decreasable_hp_by_damage_rate_module  | `2000` on client 1784                               |
| `decrease_drop_rates+0x0C`   | i32                            | max_decreasable_mp_by_damage_rate_module  | `1500` on client 1784                               |
| `decrease_drop_rates+0x10`   | i32                            | max_local_war_player                      | `30` on client 1784                                 |
| `decrease_drop_rates+0x14`   | i32                            | monster_power_in_night                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x18`   | i32                            | monster_experience_in_night               | `0` on client 1784                                  |
| `decrease_drop_rates+0x1C`   | i32                            | monster_drop_rate_in_night                | `0` on client 1784                                  |
| `decrease_drop_rates+0x20`   | u8                             | use_channel_instance                      | `0` on client 1784                                  |
| `decrease_drop_rates+0x21`   | u64                            | saving_buff_time                          | `10000` on client 1784                              |
| `decrease_drop_rates+0x29`   | u64                            | saving_cool_time                          | `60000` on client 1784                              |
| `decrease_drop_rates+0x31`   | i64                            | trade_summary_interval                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x39`   | i32                            | collect_spawn_percent_in_server_beginning | `0` on client 1784                                  |
| `decrease_drop_rates+0x3D`   | i64                            | collect_awake_delay                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x45`   | i32                            | collect_spawn_percent_for_delay           | `0` on client 1784                                  |
| `decrease_drop_rates+0x49`   | u8                             | authentic_password_limit                  | `3` on client 1784                                  |
| `decrease_drop_rates+0x4A`   | u8                             | password_length_min                       | `6` on client 1784                                  |
| `decrease_drop_rates+0x4B`   | u8                             | password_length_max                       | `12` on client 1784                                 |
| `decrease_drop_rates+0x4C`   | u32                            | revival_product_no                        | `5017` on client 1784                               |
| `decrease_drop_rates+0x50`   | u64                            | rescue_cool_time                          | `1800000` on client 1784                            |
| `decrease_drop_rates+0x58`   | u32                            | final_level_up_condition_ref              | String `0` (`"0"`) on client 1784                   |
| `decrease_drop_rates+0x5C`   | u64                            | mail_remain_time                          | `864000` on client 1784                             |
| `decrease_drop_rates+0x64`   | i64                            | reset_awakening_need_exp                  | `31000000` on client 1784                           |
| `decrease_drop_rates+0x6C`   | i32                            | super_skill_base_rate                     | `0` on client 1784                                  |
| `decrease_drop_rates+0x70`   | u8                             | expired_tent_check_day                    | `7` on client 1784                                  |
| `decrease_drop_rates+0x71`   | i32                            | random_pv_rate                            | `0` on client 1784                                  |
| `decrease_drop_rates+0x75`   | i32                            | pvp_pv_rate                               | `0` on client 1784                                  |
| `decrease_drop_rates+0x79`   | i32                            | pvp_dv_rate_for_test_server               | `0` on client 1784                                  |
| `decrease_drop_rates+0x7D`   | i32                            | siege_bonus_damage_rate                   | `500000` on client 1784                             |
| `decrease_drop_rates+0x81`   | i32                            | pvp_class_balance_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x85`   | i32                            | random_add_damage_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x89`   | i32                            | attack_to_servant_rate                    | `100000` on client 1784                             |
| `decrease_drop_rates+0x8D`   | u32                            | re_awakening_item_key                     | `44195` on client 1784                              |
| `decrease_drop_rates+0x91`   | Stat Bonuses                   | stat_bonuses                              | See Stat Bonuses                                    |
| `decrease_drop_rates+0xDB51` | Servant Option                 | servant_option                            | See Servant Option                                  |
| `servant_option+0x00`        | Movement Verify Option         | movement_verify_option                    | See Movement Verify Option                          |
| `servant_option+0x72`        | Etc Option                     | etc_option                                | See Etc Option                                      |
| `etc_option+0x00`            | Class Balance                  | class_balance                             | See Class Balance                                   |
| `etc_option+0x28100`         | Translate Stat                 | translate_stat                            | See Translate Stat                                  |
| `etc_option+0x28BF0`         | Guild Option                   | guild_option                              | See Guild Option                                    |
| `guild_option+0x00`          | Local Market Price             | local_market_price                        | See Local Market Price                              |
| `local_market_price+0x00`    | Item Market                    | item_market                               | See Item Market                                     |
| `local_market_price+0x53`    | Balance Lists                  | balance_lists                             | See Balance Lists                                   |
| `balance_lists+0x00`         | Rate Options                   | rate_options                              | See Rate Options                                    |
| `balance_lists+0x90`         | Localizing Option              | localizing_option                         | See Localizing Option                               |
| `localizing_option+0x00`     | Contents Group Lists           | contents_group_lists                      | See Contents Group Lists                            |
| `contents_group_lists+0x00`  | Service Options                | service_options                           | See Service Options                                 |
| `service_options+0x00`       | Class Options                  | class_options                             | See Class Options                                   |
| `class_options+0x00`         | Penalty Lists                  | penalty_lists                             | See Penalty Lists                                   |
| `penalty_lists+0x00`         | Guild Duel                     | guild_duel                                | See Guild Duel                                      |
| `guild_duel+0x00`            | Special Character              | special_character                         | See Special Character                               |
| `special_character+0x00`     | Drop Buffs                     | drop_buffs                                | See Drop Buffs                                      |
| `drop_buffs+0x00`            | Siege Options                  | siege_options                             | See Siege Options                                   |
| `siege_options+0x00`         | Arena                          | arena                                     | See Arena                                           |
| `arena+0x00`                 | Horse Race                     | horse_race                                | See Horse Race                                      |
| `horse_race+0x00`            | Character Groups               | character_groups                          | See Character Groups                                |
| `character_groups+0x00`      | Guide Quests                   | guide_quests                              | See Guide Quests                                    |
| `guide_quests+0x00`          | Killer Hunt                    | killer_hunt                               | See Killer Hunt                                     |
| `guide_quests+0x54`          | Item Lists                     | item_lists                                | See Item Lists                                      |
| `item_lists+0x00`            | Record End                     | record_end                                | See Record End                                      |
| `item_lists+0x18`            | String Table                   | string_table                              | See String Table                                    |
| `EOF-0x08`                   | u32                            | table_start                               | Offset of the string table                          |
| `EOF-0x04`                   | u32                            | zero                                      | Always `0`                                          |

### Record End (24 bytes)

Columns added patch by patch after client 1784. See Field Names.

| Offset  | Type   | Field                 | Notes                                               |
| ------- | ------ | --------------------- | --------------------------------------------------- |
| `+0x00` | u32    | moon_stone_item_key   | Item key, `757562` on client 1950                   |
| `+0x04` | i64[2] | agris_field_max_times | `3900000, 1000` on client 1950                      |
| `+0x14` | u16[2] | marny_wave_condition  | A quest group and a quest, `7548, 2` on client 1950 |

## Layout 15

Layout 16 without `max_family_point_reward_money`.

### Special Character (variable: 43 bytes + entries)

`EtcOption` columns, then the fairy and knowledge tables.

| Offset                      | Type                                            | Field                            | Notes                                                                                                |
| --------------------------- | ----------------------------------------------- | -------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `+0x00`                     | i32                                             | special_character_level          | `60` on client 1784                                                                                  |
| `+0x04`                     | i16                                             | special_character_skill_point    | `4000` on client 1784                                                                                |
| `+0x06`                     | i64                                             | special_character_support_silver | `100000` on client 1784                                                                              |
| `+0x0E`                     | i32                                             | limit_fusion_skill_level         | `56` on client 1784                                                                                  |
| `+0x12`                     | u8                                              | notify_packet_optimize           | `0` on client 1784                                                                                   |
| `+0x13`                     | u64                                             | auto_skill_point_ups_count       | Number of `auto_skill_point_ups`, `2001` on client 1784                                              |
| `+0x1B`                     | Auto Skill Point Up[auto_skill_point_ups_count] | auto_skill_point_ups             | Sheet `AutoSkillPointUp`. See Auto Skill Point Up                                                    |
| `auto_skill_point_ups+0x00` | i32                                             | check_member_count               | `3` on client 1784                                                                                   |
| `auto_skill_point_ups+0x04` | u32                                             | fairy_debuff_items_count         | Number of `fairy_debuff_items`, `2` on client 1784                                                   |
| `auto_skill_point_ups+0x08` | Fairy Debuff Item[fairy_debuff_items_count]     | fairy_debuff_items               | Sheet `Fairy_UseItem_ByDebuff_Table`. See Fairy Debuff Item                                          |
| `fairy_debuff_items+0x00`   | u32                                             | fairy_lanterns_count             | Number of `fairy_lanterns`, `20` on client 1784                                                      |
| `fairy_debuff_items+0x04`   | Fairy Lantern[fairy_lanterns_count]             | fairy_lanterns                   | Sheet `Fairy_Lantern_Table`. See Fairy Lantern                                                       |
| `fairy_lanterns+0x00`       | u32                                             | knowledge_point_buffs_count      | Number of `knowledge_point_buffs`, `10` on client 1784                                               |
| `fairy_lanterns+0x04`       | i32[knowledge_point_buffs_count][3]             | knowledge_point_buffs            | `KnowledgePoint`, `BattleExpPercent` and `DropItemPercent`, `(8000, 0, 200000)` first on client 1784 |

## Layout 14

Layout 15 without `marny_wave_condition`.

### File Layout

| Offset                       | Type                           | Field                                     | Notes                                               |
| ---------------------------- | ------------------------------ | ----------------------------------------- | --------------------------------------------------- |
| `+0x00`                      | char[4]                        | magic                                     | ASCII `PABR`                                        |
| `+0x04`                      | i32                            | back_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x08`                      | i32                            | counter_attack_damage_rate                | `0` on client 1784                                  |
| `+0x0C`                      | i32                            | down_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x10`                      | i32                            | air_attack_damage_rate                    | `0` on client 1784                                  |
| `+0x14`                      | i32                            | speed_attack_damage_rate                  | `0` on client 1784                                  |
| `+0x18`                      | i64                            | action_restriction_remain_tick            | `0` on client 1784                                  |
| `+0x20`                      | i64                            | inn_rental_time                           | `216000` on client 1784                             |
| `+0x28`                      | i16                            | inn_room_service_time                     | `1` on client 1784                                  |
| `+0x2A`                      | u64                            | decrease_drop_rates_count                 | Number of `decrease_drop_rates`, `1` on client 1784 |
| `+0x32`                      | u32[decrease_drop_rates_count] | decrease_drop_rates                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x00`   | u32                            | summon_monster_count_limit                | `10` on client 1784                                 |
| `decrease_drop_rates+0x04`   | i32                            | percent_damage_pv_rate                    | `3200` on client 1784                               |
| `decrease_drop_rates+0x08`   | f32                            | max_decreasable_hp_by_damage_rate_module  | `2000` on client 1784                               |
| `decrease_drop_rates+0x0C`   | i32                            | max_decreasable_mp_by_damage_rate_module  | `1500` on client 1784                               |
| `decrease_drop_rates+0x10`   | i32                            | max_local_war_player                      | `30` on client 1784                                 |
| `decrease_drop_rates+0x14`   | i32                            | monster_power_in_night                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x18`   | i32                            | monster_experience_in_night               | `0` on client 1784                                  |
| `decrease_drop_rates+0x1C`   | i32                            | monster_drop_rate_in_night                | `0` on client 1784                                  |
| `decrease_drop_rates+0x20`   | u8                             | use_channel_instance                      | `0` on client 1784                                  |
| `decrease_drop_rates+0x21`   | u64                            | saving_buff_time                          | `10000` on client 1784                              |
| `decrease_drop_rates+0x29`   | u64                            | saving_cool_time                          | `60000` on client 1784                              |
| `decrease_drop_rates+0x31`   | i64                            | trade_summary_interval                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x39`   | i32                            | collect_spawn_percent_in_server_beginning | `0` on client 1784                                  |
| `decrease_drop_rates+0x3D`   | i64                            | collect_awake_delay                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x45`   | i32                            | collect_spawn_percent_for_delay           | `0` on client 1784                                  |
| `decrease_drop_rates+0x49`   | u8                             | authentic_password_limit                  | `3` on client 1784                                  |
| `decrease_drop_rates+0x4A`   | u8                             | password_length_min                       | `6` on client 1784                                  |
| `decrease_drop_rates+0x4B`   | u8                             | password_length_max                       | `12` on client 1784                                 |
| `decrease_drop_rates+0x4C`   | u32                            | revival_product_no                        | `5017` on client 1784                               |
| `decrease_drop_rates+0x50`   | u64                            | rescue_cool_time                          | `1800000` on client 1784                            |
| `decrease_drop_rates+0x58`   | u32                            | final_level_up_condition_ref              | String `0` (`"0"`) on client 1784                   |
| `decrease_drop_rates+0x5C`   | u64                            | mail_remain_time                          | `864000` on client 1784                             |
| `decrease_drop_rates+0x64`   | i64                            | reset_awakening_need_exp                  | `31000000` on client 1784                           |
| `decrease_drop_rates+0x6C`   | i32                            | super_skill_base_rate                     | `0` on client 1784                                  |
| `decrease_drop_rates+0x70`   | u8                             | expired_tent_check_day                    | `7` on client 1784                                  |
| `decrease_drop_rates+0x71`   | i32                            | random_pv_rate                            | `0` on client 1784                                  |
| `decrease_drop_rates+0x75`   | i32                            | pvp_pv_rate                               | `0` on client 1784                                  |
| `decrease_drop_rates+0x79`   | i32                            | pvp_dv_rate_for_test_server               | `0` on client 1784                                  |
| `decrease_drop_rates+0x7D`   | i32                            | siege_bonus_damage_rate                   | `500000` on client 1784                             |
| `decrease_drop_rates+0x81`   | i32                            | pvp_class_balance_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x85`   | i32                            | random_add_damage_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x89`   | i32                            | attack_to_servant_rate                    | `100000` on client 1784                             |
| `decrease_drop_rates+0x8D`   | u32                            | re_awakening_item_key                     | `44195` on client 1784                              |
| `decrease_drop_rates+0x91`   | Stat Bonuses                   | stat_bonuses                              | See Stat Bonuses                                    |
| `decrease_drop_rates+0xDB51` | Servant Option                 | servant_option                            | See Servant Option                                  |
| `servant_option+0x00`        | Movement Verify Option         | movement_verify_option                    | See Movement Verify Option                          |
| `servant_option+0x72`        | Etc Option                     | etc_option                                | See Etc Option                                      |
| `etc_option+0x00`            | Class Balance                  | class_balance                             | See Class Balance                                   |
| `etc_option+0x28100`         | Translate Stat                 | translate_stat                            | See Translate Stat                                  |
| `etc_option+0x28BF0`         | Guild Option                   | guild_option                              | See Guild Option                                    |
| `guild_option+0x00`          | Local Market Price             | local_market_price                        | See Local Market Price                              |
| `local_market_price+0x00`    | Item Market                    | item_market                               | See Item Market                                     |
| `local_market_price+0x53`    | Balance Lists                  | balance_lists                             | See Balance Lists                                   |
| `balance_lists+0x00`         | Rate Options                   | rate_options                              | See Rate Options                                    |
| `balance_lists+0x90`         | Localizing Option              | localizing_option                         | See Localizing Option                               |
| `localizing_option+0x00`     | Contents Group Lists           | contents_group_lists                      | See Contents Group Lists                            |
| `contents_group_lists+0x00`  | Service Options                | service_options                           | See Service Options                                 |
| `service_options+0x00`       | Class Options                  | class_options                             | See Class Options                                   |
| `class_options+0x00`         | Penalty Lists                  | penalty_lists                             | See Penalty Lists                                   |
| `penalty_lists+0x00`         | Guild Duel                     | guild_duel                                | See Guild Duel                                      |
| `guild_duel+0x00`            | Special Character              | special_character                         | See Special Character                               |
| `special_character+0x00`     | Drop Buffs                     | drop_buffs                                | See Drop Buffs                                      |
| `drop_buffs+0x00`            | Siege Options                  | siege_options                             | See Siege Options                                   |
| `siege_options+0x00`         | Arena                          | arena                                     | See Arena                                           |
| `arena+0x00`                 | Horse Race                     | horse_race                                | See Horse Race                                      |
| `horse_race+0x00`            | Character Groups               | character_groups                          | See Character Groups                                |
| `character_groups+0x00`      | Guide Quests                   | guide_quests                              | See Guide Quests                                    |
| `guide_quests+0x00`          | Killer Hunt                    | killer_hunt                               | See Killer Hunt                                     |
| `guide_quests+0x54`          | Item Lists                     | item_lists                                | See Item Lists                                      |
| `item_lists+0x00`            | Record End                     | record_end                                | See Record End                                      |
| `item_lists+0x14`            | String Table                   | string_table                              | See String Table                                    |
| `EOF-0x08`                   | u32                            | table_start                               | Offset of the string table                          |
| `EOF-0x04`                   | u32                            | zero                                      | Always `0`                                          |

### Record End (20 bytes)

Columns added patch by patch after client 1784. See Field Names.

| Offset  | Type   | Field                 | Notes                             |
| ------- | ------ | --------------------- | --------------------------------- |
| `+0x00` | u32    | moon_stone_item_key   | Item key, `757562` on client 1937 |
| `+0x04` | i64[2] | agris_field_max_times | `3900000, 1000` on client 1937    |

## Layout 13

Layout 14 without `item_probability_max_groups`.

### Class Options (variable: 51 bytes + entries)

The last `LocalizingOption` columns.

| Offset                        | Type                             | Field                             | Notes                                                                 |
| ----------------------------- | -------------------------------- | --------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                       | u32                              | main_and_arousal_rates_count      | Number of `main_and_arousal_rates`, `0` on client 1784                |
| `+0x04`                       | u8[main_and_arousal_rates_count] | main_and_arousal_rates            | Empty on client 1784                                                  |
| `main_and_arousal_rates+0x00` | f32                              | otp_add_attack                    | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x04` | f32                              | otp_add_defense                   | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x08` | u32                              | cash_item_weight_keys_count       | Number of `cash_item_weight_keys`, `6` on client 1784                 |
| `main_and_arousal_rates+0x0C` | u32[cash_item_weight_keys_count] | cash_item_weight_keys             | Item keys, `17553, 17554, 17597, 17670, 17324, 450108` on client 1784 |
| `cash_item_weight_keys+0x00`  | u8                               | arena_season                      | `0` on client 1897                                                    |
| `cash_item_weight_keys+0x01`  | i32                              | artifact_inventory_count          | `30` on client 1897                                                   |
| `cash_item_weight_keys+0x05`  | i32                              | artifact_set_count                | `10` on client 1897                                                   |
| `cash_item_weight_keys+0x09`  | u32                              | possible_class_ref                | Index into `strings`, `1575` on client 1784                           |
| `cash_item_weight_keys+0x0D`  | u32                              | customize_only_class_ref          | Index into `strings`, `1576` on client 1784                           |
| `cash_item_weight_keys+0x11`  | u32                              | drop_event_condition_ref          | Index into `strings`, `1577` on client 1784                           |
| `cash_item_weight_keys+0x15`  | u16                              | drop_event_main_group_key         | `55944` on client 1784                                                |
| `cash_item_weight_keys+0x17`  | u32                              | collect_drop_event_condition_ref  | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x1B`  | u16                              | collect_drop_event_main_group_key | `55945` on client 1784                                                |
| `cash_item_weight_keys+0x1D`  | u32                              | fishing_drop_event_condition_ref  | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x21`  | u16                              | fishing_drop_event_main_group_key | `55946` on client 1784                                                |

## Layout 12

Layout 13 without the two artifact counts in the Class Options.

### Class Options (variable: 43 bytes + entries)

The last `LocalizingOption` columns.

| Offset                        | Type                             | Field                             | Notes                                                                 |
| ----------------------------- | -------------------------------- | --------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                       | u32                              | main_and_arousal_rates_count      | Number of `main_and_arousal_rates`, `0` on client 1784                |
| `+0x04`                       | u8[main_and_arousal_rates_count] | main_and_arousal_rates            | Empty on client 1784                                                  |
| `main_and_arousal_rates+0x00` | f32                              | otp_add_attack                    | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x04` | f32                              | otp_add_defense                   | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x08` | u32                              | cash_item_weight_keys_count       | Number of `cash_item_weight_keys`, `6` on client 1784                 |
| `main_and_arousal_rates+0x0C` | u32[cash_item_weight_keys_count] | cash_item_weight_keys             | Item keys, `17553, 17554, 17597, 17670, 17324, 450108` on client 1784 |
| `cash_item_weight_keys+0x00`  | u8                               | arena_season                      | `0` on client 1871                                                    |
| `cash_item_weight_keys+0x01`  | u32                              | possible_class_ref                | Index into `strings`, `1575` on client 1784                           |
| `cash_item_weight_keys+0x05`  | u32                              | customize_only_class_ref          | Index into `strings`, `1576` on client 1784                           |
| `cash_item_weight_keys+0x09`  | u32                              | drop_event_condition_ref          | Index into `strings`, `1577` on client 1784                           |
| `cash_item_weight_keys+0x0D`  | u16                              | drop_event_main_group_key         | `55944` on client 1784                                                |
| `cash_item_weight_keys+0x0F`  | u32                              | collect_drop_event_condition_ref  | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x13`  | u16                              | collect_drop_event_main_group_key | `55945` on client 1784                                                |
| `cash_item_weight_keys+0x15`  | u32                              | fishing_drop_event_condition_ref  | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x19`  | u16                              | fishing_drop_event_main_group_key | `55946` on client 1784                                                |

## Layout 11

Layout 12 without `agris_field_max_times`.

### File Layout

| Offset                       | Type                           | Field                                     | Notes                                               |
| ---------------------------- | ------------------------------ | ----------------------------------------- | --------------------------------------------------- |
| `+0x00`                      | char[4]                        | magic                                     | ASCII `PABR`                                        |
| `+0x04`                      | i32                            | back_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x08`                      | i32                            | counter_attack_damage_rate                | `0` on client 1784                                  |
| `+0x0C`                      | i32                            | down_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x10`                      | i32                            | air_attack_damage_rate                    | `0` on client 1784                                  |
| `+0x14`                      | i32                            | speed_attack_damage_rate                  | `0` on client 1784                                  |
| `+0x18`                      | i64                            | action_restriction_remain_tick            | `0` on client 1784                                  |
| `+0x20`                      | i64                            | inn_rental_time                           | `216000` on client 1784                             |
| `+0x28`                      | i16                            | inn_room_service_time                     | `1` on client 1784                                  |
| `+0x2A`                      | u64                            | decrease_drop_rates_count                 | Number of `decrease_drop_rates`, `1` on client 1784 |
| `+0x32`                      | u32[decrease_drop_rates_count] | decrease_drop_rates                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x00`   | u32                            | summon_monster_count_limit                | `10` on client 1784                                 |
| `decrease_drop_rates+0x04`   | i32                            | percent_damage_pv_rate                    | `3200` on client 1784                               |
| `decrease_drop_rates+0x08`   | f32                            | max_decreasable_hp_by_damage_rate_module  | `2000` on client 1784                               |
| `decrease_drop_rates+0x0C`   | i32                            | max_decreasable_mp_by_damage_rate_module  | `1500` on client 1784                               |
| `decrease_drop_rates+0x10`   | i32                            | max_local_war_player                      | `30` on client 1784                                 |
| `decrease_drop_rates+0x14`   | i32                            | monster_power_in_night                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x18`   | i32                            | monster_experience_in_night               | `0` on client 1784                                  |
| `decrease_drop_rates+0x1C`   | i32                            | monster_drop_rate_in_night                | `0` on client 1784                                  |
| `decrease_drop_rates+0x20`   | u8                             | use_channel_instance                      | `0` on client 1784                                  |
| `decrease_drop_rates+0x21`   | u64                            | saving_buff_time                          | `10000` on client 1784                              |
| `decrease_drop_rates+0x29`   | u64                            | saving_cool_time                          | `60000` on client 1784                              |
| `decrease_drop_rates+0x31`   | i64                            | trade_summary_interval                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x39`   | i32                            | collect_spawn_percent_in_server_beginning | `0` on client 1784                                  |
| `decrease_drop_rates+0x3D`   | i64                            | collect_awake_delay                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x45`   | i32                            | collect_spawn_percent_for_delay           | `0` on client 1784                                  |
| `decrease_drop_rates+0x49`   | u8                             | authentic_password_limit                  | `3` on client 1784                                  |
| `decrease_drop_rates+0x4A`   | u8                             | password_length_min                       | `6` on client 1784                                  |
| `decrease_drop_rates+0x4B`   | u8                             | password_length_max                       | `12` on client 1784                                 |
| `decrease_drop_rates+0x4C`   | u32                            | revival_product_no                        | `5017` on client 1784                               |
| `decrease_drop_rates+0x50`   | u64                            | rescue_cool_time                          | `1800000` on client 1784                            |
| `decrease_drop_rates+0x58`   | u32                            | final_level_up_condition_ref              | String `0` (`"0"`) on client 1784                   |
| `decrease_drop_rates+0x5C`   | u64                            | mail_remain_time                          | `864000` on client 1784                             |
| `decrease_drop_rates+0x64`   | i64                            | reset_awakening_need_exp                  | `31000000` on client 1784                           |
| `decrease_drop_rates+0x6C`   | i32                            | super_skill_base_rate                     | `0` on client 1784                                  |
| `decrease_drop_rates+0x70`   | u8                             | expired_tent_check_day                    | `7` on client 1784                                  |
| `decrease_drop_rates+0x71`   | i32                            | random_pv_rate                            | `0` on client 1784                                  |
| `decrease_drop_rates+0x75`   | i32                            | pvp_pv_rate                               | `0` on client 1784                                  |
| `decrease_drop_rates+0x79`   | i32                            | pvp_dv_rate_for_test_server               | `0` on client 1784                                  |
| `decrease_drop_rates+0x7D`   | i32                            | siege_bonus_damage_rate                   | `500000` on client 1784                             |
| `decrease_drop_rates+0x81`   | i32                            | pvp_class_balance_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x85`   | i32                            | random_add_damage_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x89`   | i32                            | attack_to_servant_rate                    | `100000` on client 1784                             |
| `decrease_drop_rates+0x8D`   | u32                            | re_awakening_item_key                     | `44195` on client 1784                              |
| `decrease_drop_rates+0x91`   | Stat Bonuses                   | stat_bonuses                              | See Stat Bonuses                                    |
| `decrease_drop_rates+0xDB51` | Servant Option                 | servant_option                            | See Servant Option                                  |
| `servant_option+0x00`        | Movement Verify Option         | movement_verify_option                    | See Movement Verify Option                          |
| `servant_option+0x72`        | Etc Option                     | etc_option                                | See Etc Option                                      |
| `etc_option+0x00`            | Class Balance                  | class_balance                             | See Class Balance                                   |
| `etc_option+0x28100`         | Translate Stat                 | translate_stat                            | See Translate Stat                                  |
| `etc_option+0x28BF0`         | Guild Option                   | guild_option                              | See Guild Option                                    |
| `guild_option+0x00`          | Local Market Price             | local_market_price                        | See Local Market Price                              |
| `local_market_price+0x00`    | Item Market                    | item_market                               | See Item Market                                     |
| `local_market_price+0x53`    | Balance Lists                  | balance_lists                             | See Balance Lists                                   |
| `balance_lists+0x00`         | Rate Options                   | rate_options                              | See Rate Options                                    |
| `balance_lists+0x90`         | Localizing Option              | localizing_option                         | See Localizing Option                               |
| `localizing_option+0x00`     | Contents Group Lists           | contents_group_lists                      | See Contents Group Lists                            |
| `contents_group_lists+0x00`  | Service Options                | service_options                           | See Service Options                                 |
| `service_options+0x00`       | Class Options                  | class_options                             | See Class Options                                   |
| `class_options+0x00`         | Penalty Lists                  | penalty_lists                             | See Penalty Lists                                   |
| `penalty_lists+0x00`         | Guild Duel                     | guild_duel                                | See Guild Duel                                      |
| `guild_duel+0x00`            | Special Character              | special_character                         | See Special Character                               |
| `special_character+0x00`     | Drop Buffs                     | drop_buffs                                | See Drop Buffs                                      |
| `drop_buffs+0x00`            | Siege Options                  | siege_options                             | See Siege Options                                   |
| `siege_options+0x00`         | Arena                          | arena                                     | See Arena                                           |
| `arena+0x00`                 | Horse Race                     | horse_race                                | See Horse Race                                      |
| `horse_race+0x00`            | Character Groups               | character_groups                          | See Character Groups                                |
| `character_groups+0x00`      | Guide Quests                   | guide_quests                              | See Guide Quests                                    |
| `guide_quests+0x00`          | Killer Hunt                    | killer_hunt                               | See Killer Hunt                                     |
| `guide_quests+0x54`          | Item Lists                     | item_lists                                | See Item Lists                                      |
| `item_lists+0x00`            | Record End                     | record_end                                | See Record End                                      |
| `item_lists+0x04`            | String Table                   | string_table                              | See String Table                                    |
| `EOF-0x08`                   | u32                            | table_start                               | Offset of the string table                          |
| `EOF-0x04`                   | u32                            | zero                                      | Always `0`                                          |

### Record End (4 bytes)

Columns added patch by patch after client 1784. See Field Names.

| Offset  | Type | Field               | Notes                             |
| ------- | ---- | ------------------- | --------------------------------- |
| `+0x00` | u32  | moon_stone_item_key | Item key, `757562` on client 1846 |

## Layout 10

Layout 11 without `arena_season`.

### Class Options (variable: 42 bytes + entries)

The last `LocalizingOption` columns.

| Offset                        | Type                             | Field                             | Notes                                                                 |
| ----------------------------- | -------------------------------- | --------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                       | u32                              | main_and_arousal_rates_count      | Number of `main_and_arousal_rates`, `0` on client 1784                |
| `+0x04`                       | u8[main_and_arousal_rates_count] | main_and_arousal_rates            | Empty on client 1784                                                  |
| `main_and_arousal_rates+0x00` | f32                              | otp_add_attack                    | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x04` | f32                              | otp_add_defense                   | `2` on client 1784                                                    |
| `main_and_arousal_rates+0x08` | u32                              | cash_item_weight_keys_count       | Number of `cash_item_weight_keys`, `6` on client 1784                 |
| `main_and_arousal_rates+0x0C` | u32[cash_item_weight_keys_count] | cash_item_weight_keys             | Item keys, `17553, 17554, 17597, 17670, 17324, 450108` on client 1784 |
| `cash_item_weight_keys+0x00`  | u32                              | possible_class_ref                | Index into `strings`, `1575` on client 1784                           |
| `cash_item_weight_keys+0x04`  | u32                              | customize_only_class_ref          | Index into `strings`, `1576` on client 1784                           |
| `cash_item_weight_keys+0x08`  | u32                              | drop_event_condition_ref          | Index into `strings`, `1577` on client 1784                           |
| `cash_item_weight_keys+0x0C`  | u16                              | drop_event_main_group_key         | `55944` on client 1784                                                |
| `cash_item_weight_keys+0x0E`  | u32                              | collect_drop_event_condition_ref  | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x12`  | u16                              | collect_drop_event_main_group_key | `55945` on client 1784                                                |
| `cash_item_weight_keys+0x14`  | u32                              | fishing_drop_event_condition_ref  | Index into `strings`, `1578` on client 1784                           |
| `cash_item_weight_keys+0x18`  | u16                              | fishing_drop_event_main_group_key | `55946` on client 1784                                                |

## Layout 9

Layout 10 with `need_tick_for_update`, 18 u32 that are gone from client 1804
on, and with 9 values in each array of `DropBuffByOccupySiege`, which holds 10
from there on.

### Local Market Price (variable: 76 bytes + entries)

The sheet `LocalMarketPrice`.

| Offset  | Type                                         | Field                       | Notes                                                  |
| ------- | -------------------------------------------- | --------------------------- | ------------------------------------------------------ |
| `+0x00` | u32[18]                                      | need_tick_for_update        | `1` to `1` on client 1784                              |
| `+0x48` | u32                                          | market_category_ticks_count | Number of `market_category_ticks`, `17` on client 1784 |
| `+0x4C` | Market Category[market_category_ticks_count] | market_category_ticks       | See Market Category                                    |

### Drop Buffs (variable: 116 bytes + entries)

A list no loader names, then the sheets `DropBuffByOccupySiege` and `SupportPointBonusStat`.

| Offset            | Type                        | Field                        | Notes                                                                                              |
| ----------------- | --------------------------- | ---------------------------- | -------------------------------------------------------------------------------------------------- |
| `+0x00`           | u32                         | unknown_00                   | Number of `unknown_04`, `0` on client 1784                                                         |
| `+0x04`           | Guild Incentive[unknown_00] | unknown_04                   | Empty on client 1784                                                                               |
| `unknown_04+0x00` | u32[9]                      | occupy_siege_item_drop_buffs | Sheet `DropBuffByOccupySiege`, `0, 0, 500000, 500000, 500000, 0, 500000, 500000, 0` on client 1784 |
| `unknown_04+0x24` | u32[9]                      | occupy_siege_etc_drop_buffs  | Sheet `DropBuffByOccupySiege`. All `0` on client 1784                                              |
| `unknown_04+0x48` | f32[10]                     | support_point_bonus_stats    | Sheet `SupportPointBonusStat`, `0, 1, 2, 3, 5, 5, 5, 5, 5, 5` on client 1784                       |

## Layout 8

Clients 1784 and 1790: Layout 9 without the Record End. The names of every
layout were matched against client 1784.

### File Layout

| Offset                       | Type                           | Field                                     | Notes                                               |
| ---------------------------- | ------------------------------ | ----------------------------------------- | --------------------------------------------------- |
| `+0x00`                      | char[4]                        | magic                                     | ASCII `PABR`                                        |
| `+0x04`                      | i32                            | back_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x08`                      | i32                            | counter_attack_damage_rate                | `0` on client 1784                                  |
| `+0x0C`                      | i32                            | down_attack_damage_rate                   | `0` on client 1784                                  |
| `+0x10`                      | i32                            | air_attack_damage_rate                    | `0` on client 1784                                  |
| `+0x14`                      | i32                            | speed_attack_damage_rate                  | `0` on client 1784                                  |
| `+0x18`                      | i64                            | action_restriction_remain_tick            | `0` on client 1784                                  |
| `+0x20`                      | i64                            | inn_rental_time                           | `216000` on client 1784                             |
| `+0x28`                      | i16                            | inn_room_service_time                     | `1` on client 1784                                  |
| `+0x2A`                      | u64                            | decrease_drop_rates_count                 | Number of `decrease_drop_rates`, `1` on client 1784 |
| `+0x32`                      | u32[decrease_drop_rates_count] | decrease_drop_rates                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x00`   | u32                            | summon_monster_count_limit                | `10` on client 1784                                 |
| `decrease_drop_rates+0x04`   | i32                            | percent_damage_pv_rate                    | `3200` on client 1784                               |
| `decrease_drop_rates+0x08`   | f32                            | max_decreasable_hp_by_damage_rate_module  | `2000` on client 1784                               |
| `decrease_drop_rates+0x0C`   | i32                            | max_decreasable_mp_by_damage_rate_module  | `1500` on client 1784                               |
| `decrease_drop_rates+0x10`   | i32                            | max_local_war_player                      | `30` on client 1784                                 |
| `decrease_drop_rates+0x14`   | i32                            | monster_power_in_night                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x18`   | i32                            | monster_experience_in_night               | `0` on client 1784                                  |
| `decrease_drop_rates+0x1C`   | i32                            | monster_drop_rate_in_night                | `0` on client 1784                                  |
| `decrease_drop_rates+0x20`   | u8                             | use_channel_instance                      | `0` on client 1784                                  |
| `decrease_drop_rates+0x21`   | u64                            | saving_buff_time                          | `10000` on client 1784                              |
| `decrease_drop_rates+0x29`   | u64                            | saving_cool_time                          | `60000` on client 1784                              |
| `decrease_drop_rates+0x31`   | i64                            | trade_summary_interval                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x39`   | i32                            | collect_spawn_percent_in_server_beginning | `0` on client 1784                                  |
| `decrease_drop_rates+0x3D`   | i64                            | collect_awake_delay                       | `0` on client 1784                                  |
| `decrease_drop_rates+0x45`   | i32                            | collect_spawn_percent_for_delay           | `0` on client 1784                                  |
| `decrease_drop_rates+0x49`   | u8                             | authentic_password_limit                  | `3` on client 1784                                  |
| `decrease_drop_rates+0x4A`   | u8                             | password_length_min                       | `6` on client 1784                                  |
| `decrease_drop_rates+0x4B`   | u8                             | password_length_max                       | `12` on client 1784                                 |
| `decrease_drop_rates+0x4C`   | u32                            | revival_product_no                        | `5017` on client 1784                               |
| `decrease_drop_rates+0x50`   | u64                            | rescue_cool_time                          | `1800000` on client 1784                            |
| `decrease_drop_rates+0x58`   | u32                            | final_level_up_condition_ref              | String `0` (`"0"`) on client 1784                   |
| `decrease_drop_rates+0x5C`   | u64                            | mail_remain_time                          | `864000` on client 1784                             |
| `decrease_drop_rates+0x64`   | i64                            | reset_awakening_need_exp                  | `31000000` on client 1784                           |
| `decrease_drop_rates+0x6C`   | i32                            | super_skill_base_rate                     | `0` on client 1784                                  |
| `decrease_drop_rates+0x70`   | u8                             | expired_tent_check_day                    | `7` on client 1784                                  |
| `decrease_drop_rates+0x71`   | i32                            | random_pv_rate                            | `0` on client 1784                                  |
| `decrease_drop_rates+0x75`   | i32                            | pvp_pv_rate                               | `0` on client 1784                                  |
| `decrease_drop_rates+0x79`   | i32                            | pvp_dv_rate_for_test_server               | `0` on client 1784                                  |
| `decrease_drop_rates+0x7D`   | i32                            | siege_bonus_damage_rate                   | `500000` on client 1784                             |
| `decrease_drop_rates+0x81`   | i32                            | pvp_class_balance_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x85`   | i32                            | random_add_damage_rate                    | `0` on client 1784                                  |
| `decrease_drop_rates+0x89`   | i32                            | attack_to_servant_rate                    | `100000` on client 1784                             |
| `decrease_drop_rates+0x8D`   | u32                            | re_awakening_item_key                     | `44195` on client 1784                              |
| `decrease_drop_rates+0x91`   | Stat Bonuses                   | stat_bonuses                              | See Stat Bonuses                                    |
| `decrease_drop_rates+0xDB51` | Servant Option                 | servant_option                            | See Servant Option                                  |
| `servant_option+0x00`        | Movement Verify Option         | movement_verify_option                    | See Movement Verify Option                          |
| `servant_option+0x72`        | Etc Option                     | etc_option                                | See Etc Option                                      |
| `etc_option+0x00`            | Class Balance                  | class_balance                             | See Class Balance                                   |
| `etc_option+0x28100`         | Translate Stat                 | translate_stat                            | See Translate Stat                                  |
| `etc_option+0x28BF0`         | Guild Option                   | guild_option                              | See Guild Option                                    |
| `guild_option+0x00`          | Local Market Price             | local_market_price                        | See Local Market Price                              |
| `local_market_price+0x00`    | Item Market                    | item_market                               | See Item Market                                     |
| `local_market_price+0x53`    | Balance Lists                  | balance_lists                             | See Balance Lists                                   |
| `balance_lists+0x00`         | Rate Options                   | rate_options                              | See Rate Options                                    |
| `balance_lists+0x90`         | Localizing Option              | localizing_option                         | See Localizing Option                               |
| `localizing_option+0x00`     | Contents Group Lists           | contents_group_lists                      | See Contents Group Lists                            |
| `contents_group_lists+0x00`  | Service Options                | service_options                           | See Service Options                                 |
| `service_options+0x00`       | Class Options                  | class_options                             | See Class Options                                   |
| `class_options+0x00`         | Penalty Lists                  | penalty_lists                             | See Penalty Lists                                   |
| `penalty_lists+0x00`         | Guild Duel                     | guild_duel                                | See Guild Duel                                      |
| `guild_duel+0x00`            | Special Character              | special_character                         | See Special Character                               |
| `special_character+0x00`     | Drop Buffs                     | drop_buffs                                | See Drop Buffs                                      |
| `drop_buffs+0x00`            | Siege Options                  | siege_options                             | See Siege Options                                   |
| `siege_options+0x00`         | Arena                          | arena                                     | See Arena                                           |
| `arena+0x00`                 | Horse Race                     | horse_race                                | See Horse Race                                      |
| `horse_race+0x00`            | Character Groups               | character_groups                          | See Character Groups                                |
| `character_groups+0x00`      | Guide Quests                   | guide_quests                              | See Guide Quests                                    |
| `guide_quests+0x00`          | Killer Hunt                    | killer_hunt                               | See Killer Hunt                                     |
| `guide_quests+0x54`          | Item Lists                     | item_lists                                | See Item Lists                                      |
| `item_lists+0x00`            | String Table                   | string_table                              | See String Table                                    |
| `EOF-0x08`                   | u32                            | table_start                               | Offset of the string table                          |
| `EOF-0x04`                   | u32                            | zero                                      | Always `0`                                          |

## Layout 7

Layout 8 without the two quests of `EtcQuestOption`.

### Guide Quests (variable: 16 bytes + entries)

`EtcOption` columns, `InteractionTitleKey` and `EtcQuestOption`.

| Offset                        | Type                                         | Field                        | Notes                                                                     |
| ----------------------------- | -------------------------------------------- | ---------------------------- | ------------------------------------------------------------------------- |
| `+0x00`                       | u32                                          | boss_alert_check_times_count | Number of `boss_alert_check_times`, `4` on client 1774                    |
| `+0x04`                       | i32[boss_alert_check_times_count]            | boss_alert_check_times       | `0, 5, 15, 30` on client 1774                                             |
| `boss_alert_check_times+0x00` | i32                                          | main_channel_set_cool_time   | Sheet `GuildOption`, `2592000` on client 1774                             |
| `boss_alert_check_times+0x04` | u32                                          | interaction_title_keys_count | Number of `interaction_title_keys`, `3` on client 1774                    |
| `boss_alert_check_times+0x08` | Title Key List[interaction_title_keys_count] | interaction_title_keys       | See Title Key List                                                        |
| `interaction_title_keys+0x00` | u32                                          | awaken_guide_quests_count    | Number of `awaken_guide_quests`, `2` on client 1774                       |
| `interaction_title_keys+0x04` | u16[awaken_guide_quests_count][2]            | awaken_guide_quests          | Pairs of a quest group and a quest: `(368, 37), (369, 27)` on client 1774 |

## Layout 6

Layout 7 without `cash_item_weight_keys`.

### Class Options (variable: 38 bytes + entries)

The last `LocalizingOption` columns.

| Offset                        | Type                             | Field                             | Notes                                                  |
| ----------------------------- | -------------------------------- | --------------------------------- | ------------------------------------------------------ |
| `+0x00`                       | u32                              | main_and_arousal_rates_count      | Number of `main_and_arousal_rates`, `0` on client 1771 |
| `+0x04`                       | u8[main_and_arousal_rates_count] | main_and_arousal_rates            | Empty on client 1771                                   |
| `main_and_arousal_rates+0x00` | f32                              | otp_add_attack                    | `2` on client 1771                                     |
| `main_and_arousal_rates+0x04` | f32                              | otp_add_defense                   | `2` on client 1771                                     |
| `main_and_arousal_rates+0x08` | u32                              | possible_class_ref                | Index into `strings`, `1567` on client 1771            |
| `main_and_arousal_rates+0x0C` | u32                              | customize_only_class_ref          | Index into `strings`, `1568` on client 1771            |
| `main_and_arousal_rates+0x10` | u32                              | drop_event_condition_ref          | Index into `strings`, `1569` on client 1771            |
| `main_and_arousal_rates+0x14` | u16                              | drop_event_main_group_key         | `55944` on client 1771                                 |
| `main_and_arousal_rates+0x16` | u32                              | collect_drop_event_condition_ref  | Index into `strings`, `1570` on client 1771            |
| `main_and_arousal_rates+0x1A` | u16                              | collect_drop_event_main_group_key | `55945` on client 1771                                 |
| `main_and_arousal_rates+0x1C` | u32                              | fishing_drop_event_condition_ref  | Index into `strings`, `1570` on client 1771            |
| `main_and_arousal_rates+0x20` | u16                              | fishing_drop_event_main_group_key | `55946` on client 1771                                 |

## Layout 5

Layout 6 without `pvp_resist_rate`.

### Item Lists (variable: 39 bytes + entries)

The last `EtcOption` and `BattleOption` columns.

| Offset                        | Type                              | Field                        | Notes                                                                         |
| ----------------------------- | --------------------------------- | ---------------------------- | ----------------------------------------------------------------------------- |
| `+0x00`                       | f32[3]                            | quiz_teleport                | `183490.2, -5066.12, 404629.8` on client 1754                                 |
| `+0x0C`                       | i16                               | quiz_region                  | `433` on client 1754                                                          |
| `+0x0E`                       | i32                               | dealer_check_limit_distance  | `1000` on client 1754                                                         |
| `+0x12`                       | u32                               | vehicle_add_stat_items_count | Number of `vehicle_add_stat_items`, `4` on client 1754                        |
| `+0x16`                       | u32[vehicle_add_stat_items_count] | vehicle_add_stat_items       | Sheet `ServantOption`, Item keys, `50823, 50824, 50825, 50826` on client 1754 |
| `vehicle_add_stat_items+0x00` | u32                               | safe_zone_clock_items_count  | Number of `safe_zone_clock_items`, `57` on client 1754                        |
| `vehicle_add_stat_items+0x04` | u32[safe_zone_clock_items_count]  | safe_zone_clock_items        | Sheet `IsOnlySafeZoneClock`, Item keys, `606087` to `606226` on client 1754   |
| `safe_zone_clock_items+0x00`  | u32                               | sp_change_items_count        | Number of `sp_change_items`, `115` on client 1754                             |
| `safe_zone_clock_items+0x04`  | u32[sp_change_items_count]        | sp_change_items              | Sheet `SpChangeItemList`, Item keys, `19020` to `606080` on client 1754       |
| `sp_change_items+0x00`        | u8                                | unknown_sp_change_items_00   | `0` on client 1754. See Open Questions                                        |
| `sp_change_items+0x01`        | i32                               | fight_level_limit            | Sheet `BattleOption`, `20` on client 1754                                     |
| `sp_change_items+0x05`        | i32                               | dont_aggro_monster_lv_limit  | `30` on client 1754                                                           |

## Layout 4

Layout 5 without `otp_add_attack` and `otp_add_defense`.

### Class Options (variable: 30 bytes + entries)

The last `LocalizingOption` columns.

| Offset                        | Type                             | Field                             | Notes                                                  |
| ----------------------------- | -------------------------------- | --------------------------------- | ------------------------------------------------------ |
| `+0x00`                       | u32                              | main_and_arousal_rates_count      | Number of `main_and_arousal_rates`, `0` on client 1749 |
| `+0x04`                       | u8[main_and_arousal_rates_count] | main_and_arousal_rates            | Empty on client 1749                                   |
| `main_and_arousal_rates+0x00` | u32                              | possible_class_ref                | Index into `strings`, `1545` on client 1749            |
| `main_and_arousal_rates+0x04` | u32                              | customize_only_class_ref          | Index into `strings`, `1546` on client 1749            |
| `main_and_arousal_rates+0x08` | u32                              | drop_event_condition_ref          | Index into `strings`, `1547` on client 1749            |
| `main_and_arousal_rates+0x0C` | u16                              | drop_event_main_group_key         | `55944` on client 1749                                 |
| `main_and_arousal_rates+0x0E` | u32                              | collect_drop_event_condition_ref  | Index into `strings`, `1548` on client 1749            |
| `main_and_arousal_rates+0x12` | u16                              | collect_drop_event_main_group_key | `55945` on client 1749                                 |
| `main_and_arousal_rates+0x14` | u32                              | fishing_drop_event_condition_ref  | Index into `strings`, `1548` on client 1749            |
| `main_and_arousal_rates+0x18` | u16                              | fishing_drop_event_main_group_key | `55946` on client 1749                                 |

## Layout 3

Layout 4 without `dont_aggro_monster_lv_limit`.

### Item Lists (variable: 35 bytes + entries)

The last `EtcOption` and `BattleOption` columns.

| Offset                        | Type                              | Field                        | Notes                                                                         |
| ----------------------------- | --------------------------------- | ---------------------------- | ----------------------------------------------------------------------------- |
| `+0x00`                       | f32[3]                            | quiz_teleport                | `183490.2, -5066.12, 404629.8` on client 1743                                 |
| `+0x0C`                       | i16                               | quiz_region                  | `433` on client 1743                                                          |
| `+0x0E`                       | i32                               | dealer_check_limit_distance  | `1000` on client 1743                                                         |
| `+0x12`                       | u32                               | vehicle_add_stat_items_count | Number of `vehicle_add_stat_items`, `4` on client 1743                        |
| `+0x16`                       | u32[vehicle_add_stat_items_count] | vehicle_add_stat_items       | Sheet `ServantOption`, Item keys, `50823, 50824, 50825, 50826` on client 1743 |
| `vehicle_add_stat_items+0x00` | u32                               | safe_zone_clock_items_count  | Number of `safe_zone_clock_items`, `57` on client 1743                        |
| `vehicle_add_stat_items+0x04` | u32[safe_zone_clock_items_count]  | safe_zone_clock_items        | Sheet `IsOnlySafeZoneClock`, Item keys, `606087` to `606226` on client 1743   |
| `safe_zone_clock_items+0x00`  | u32                               | sp_change_items_count        | Number of `sp_change_items`, `115` on client 1743                             |
| `safe_zone_clock_items+0x04`  | u32[sp_change_items_count]        | sp_change_items              | Sheet `SpChangeItemList`, Item keys, `19020` to `606080` on client 1743       |
| `sp_change_items+0x00`        | u8                                | unknown_sp_change_items_00   | `0` on client 1743. See Open Questions                                        |
| `sp_change_items+0x01`        | i32                               | fight_level_limit            | Sheet `BattleOption`, `20` on client 1743                                     |

## Layout 2

Layout 3 without `fight_level_limit`.

### Item Lists (variable: 31 bytes + entries)

The last `EtcOption` and `BattleOption` columns.

| Offset                        | Type                              | Field                        | Notes                                                                         |
| ----------------------------- | --------------------------------- | ---------------------------- | ----------------------------------------------------------------------------- |
| `+0x00`                       | f32[3]                            | quiz_teleport                | `183490.2, -5066.12, 404629.8` on client 1710                                 |
| `+0x0C`                       | i16                               | quiz_region                  | `433` on client 1710                                                          |
| `+0x0E`                       | i32                               | dealer_check_limit_distance  | `1000` on client 1710                                                         |
| `+0x12`                       | u32                               | vehicle_add_stat_items_count | Number of `vehicle_add_stat_items`, `4` on client 1710                        |
| `+0x16`                       | u32[vehicle_add_stat_items_count] | vehicle_add_stat_items       | Sheet `ServantOption`, Item keys, `50823, 50824, 50825, 50826` on client 1710 |
| `vehicle_add_stat_items+0x00` | u32                               | safe_zone_clock_items_count  | Number of `safe_zone_clock_items`, `57` on client 1710                        |
| `vehicle_add_stat_items+0x04` | u32[safe_zone_clock_items_count]  | safe_zone_clock_items        | Sheet `IsOnlySafeZoneClock`, Item keys, `606087` to `606226` on client 1710   |
| `safe_zone_clock_items+0x00`  | u32                               | sp_change_items_count        | Number of `sp_change_items`, `115` on client 1710                             |
| `safe_zone_clock_items+0x04`  | u32[sp_change_items_count]        | sp_change_items              | Sheet `SpChangeItemList`, Item keys, `19020` to `606080` on client 1710       |
| `sp_change_items+0x00`        | u8                                | unknown_sp_change_items_00   | `0` on client 1710. See Open Questions                                        |

## Layout 1

Layout 2 without `main_and_arousal_rates`. The group numbers of a character
are u8.

### File Layout

| Offset                       | Type                           | Field                                     | Notes                                               |
| ---------------------------- | ------------------------------ | ----------------------------------------- | --------------------------------------------------- |
| `+0x00`                      | char[4]                        | magic                                     | ASCII `PABR`                                        |
| `+0x04`                      | i32                            | back_attack_damage_rate                   | `0` on client 1704                                  |
| `+0x08`                      | i32                            | counter_attack_damage_rate                | `0` on client 1704                                  |
| `+0x0C`                      | i32                            | down_attack_damage_rate                   | `0` on client 1704                                  |
| `+0x10`                      | i32                            | air_attack_damage_rate                    | `0` on client 1704                                  |
| `+0x14`                      | i32                            | speed_attack_damage_rate                  | `0` on client 1704                                  |
| `+0x18`                      | i64                            | action_restriction_remain_tick            | `0` on client 1704                                  |
| `+0x20`                      | i64                            | inn_rental_time                           | `216000` on client 1784                             |
| `+0x28`                      | i16                            | inn_room_service_time                     | `1` on client 1784                                  |
| `+0x2A`                      | u64                            | decrease_drop_rates_count                 | Number of `decrease_drop_rates`, `1` on client 1704 |
| `+0x32`                      | u32[decrease_drop_rates_count] | decrease_drop_rates                       | `0` on client 1704                                  |
| `decrease_drop_rates+0x00`   | u32                            | summon_monster_count_limit                | `10` on client 1784                                 |
| `decrease_drop_rates+0x04`   | i32                            | percent_damage_pv_rate                    | `3200` on client 1784                               |
| `decrease_drop_rates+0x08`   | f32                            | max_decreasable_hp_by_damage_rate_module  | `2000` on client 1784                               |
| `decrease_drop_rates+0x0C`   | i32                            | max_decreasable_mp_by_damage_rate_module  | `1500` on client 1784                               |
| `decrease_drop_rates+0x10`   | i32                            | max_local_war_player                      | `30` on client 1784                                 |
| `decrease_drop_rates+0x14`   | i32                            | monster_power_in_night                    | `0` on client 1704                                  |
| `decrease_drop_rates+0x18`   | i32                            | monster_experience_in_night               | `0` on client 1704                                  |
| `decrease_drop_rates+0x1C`   | i32                            | monster_drop_rate_in_night                | `0` on client 1704                                  |
| `decrease_drop_rates+0x20`   | u8                             | use_channel_instance                      | `0` on client 1704                                  |
| `decrease_drop_rates+0x21`   | u64                            | saving_buff_time                          | `10000` on client 1784                              |
| `decrease_drop_rates+0x29`   | u64                            | saving_cool_time                          | `60000` on client 1784                              |
| `decrease_drop_rates+0x31`   | i64                            | trade_summary_interval                    | `0` on client 1704                                  |
| `decrease_drop_rates+0x39`   | i32                            | collect_spawn_percent_in_server_beginning | `0` on client 1704                                  |
| `decrease_drop_rates+0x3D`   | i64                            | collect_awake_delay                       | `0` on client 1704                                  |
| `decrease_drop_rates+0x45`   | i32                            | collect_spawn_percent_for_delay           | `0` on client 1704                                  |
| `decrease_drop_rates+0x49`   | u8                             | authentic_password_limit                  | `3` on client 1784                                  |
| `decrease_drop_rates+0x4A`   | u8                             | password_length_min                       | `6` on client 1784                                  |
| `decrease_drop_rates+0x4B`   | u8                             | password_length_max                       | `12` on client 1784                                 |
| `decrease_drop_rates+0x4C`   | u32                            | revival_product_no                        | `5017` on client 1784                               |
| `decrease_drop_rates+0x50`   | u64                            | rescue_cool_time                          | `1800000` on client 1784                            |
| `decrease_drop_rates+0x58`   | u32                            | final_level_up_condition_ref              | String `0` (`"0"`) on client 1784                   |
| `decrease_drop_rates+0x5C`   | u64                            | mail_remain_time                          | `864000` on client 1784                             |
| `decrease_drop_rates+0x64`   | i64                            | reset_awakening_need_exp                  | `31000000` on client 1784                           |
| `decrease_drop_rates+0x6C`   | i32                            | super_skill_base_rate                     | `0` on client 1704                                  |
| `decrease_drop_rates+0x70`   | u8                             | expired_tent_check_day                    | `7` on client 1784                                  |
| `decrease_drop_rates+0x71`   | i32                            | random_pv_rate                            | `0` on client 1704                                  |
| `decrease_drop_rates+0x75`   | i32                            | pvp_pv_rate                               | `0` on client 1704                                  |
| `decrease_drop_rates+0x79`   | i32                            | pvp_dv_rate_for_test_server               | `0` on client 1704                                  |
| `decrease_drop_rates+0x7D`   | i32                            | siege_bonus_damage_rate                   | `500000` on client 1784                             |
| `decrease_drop_rates+0x81`   | i32                            | pvp_class_balance_rate                    | `0` on client 1704                                  |
| `decrease_drop_rates+0x85`   | i32                            | random_add_damage_rate                    | `0` on client 1704                                  |
| `decrease_drop_rates+0x89`   | i32                            | attack_to_servant_rate                    | `100000` on client 1784                             |
| `decrease_drop_rates+0x8D`   | u32                            | re_awakening_item_key                     | `44195` on client 1784                              |
| `decrease_drop_rates+0x91`   | Stat Bonuses                   | stat_bonuses                              | See Stat Bonuses                                    |
| `decrease_drop_rates+0xDB51` | Servant Option                 | servant_option                            | See Servant Option                                  |
| `servant_option+0x00`        | Movement Verify Option         | movement_verify_option                    | See Movement Verify Option                          |
| `servant_option+0x72`        | Etc Option                     | etc_option                                | See Etc Option                                      |
| `etc_option+0x00`            | Class Balance                  | class_balance                             | See Class Balance                                   |
| `etc_option+0x28100`         | Translate Stat                 | translate_stat                            | See Translate Stat                                  |
| `etc_option+0x28BF0`         | Guild Option                   | guild_option                              | See Guild Option                                    |
| `guild_option+0x00`          | Local Market Price             | local_market_price                        | See Local Market Price                              |
| `local_market_price+0x00`    | Item Market                    | item_market                               | See Item Market                                     |
| `local_market_price+0x53`    | Balance Lists                  | balance_lists                             | See Balance Lists                                   |
| `balance_lists+0x00`         | Rate Options                   | rate_options                              | See Rate Options                                    |
| `balance_lists+0x90`         | Localizing Option              | localizing_option                         | See Localizing Option                               |
| `localizing_option+0x00`     | Contents Group Lists           | contents_group_lists                      | See Contents Group Lists                            |
| `contents_group_lists+0x00`  | Service Options                | service_options                           | See Service Options                                 |
| `service_options+0x00`       | Class Options                  | class_options                             | See Class Options                                   |
| `service_options+0x1A`       | Penalty Lists                  | penalty_lists                             | See Penalty Lists                                   |
| `penalty_lists+0x00`         | Guild Duel                     | guild_duel                                | See Guild Duel                                      |
| `guild_duel+0x00`            | Special Character              | special_character                         | See Special Character                               |
| `special_character+0x00`     | Drop Buffs                     | drop_buffs                                | See Drop Buffs                                      |
| `drop_buffs+0x00`            | Siege Options                  | siege_options                             | See Siege Options                                   |
| `siege_options+0x00`         | Arena                          | arena                                     | See Arena                                           |
| `arena+0x00`                 | Horse Race                     | horse_race                                | See Horse Race                                      |
| `horse_race+0x00`            | Character Groups               | character_groups                          | See Character Groups                                |
| `character_groups+0x00`      | Guide Quests                   | guide_quests                              | See Guide Quests                                    |
| `guide_quests+0x00`          | Killer Hunt                    | killer_hunt                               | See Killer Hunt                                     |
| `guide_quests+0x54`          | Item Lists                     | item_lists                                | See Item Lists                                      |
| `item_lists+0x00`            | String Table                   | string_table                              | See String Table                                    |
| `EOF-0x08`                   | u32                            | table_start                               | Offset of the string table                          |
| `EOF-0x04`                   | u32                            | zero                                      | Always `0`                                          |

### Class Options (26 bytes)

The last `LocalizingOption` columns.

| Offset  | Type | Field                             | Notes                                       |
| ------- | ---- | --------------------------------- | ------------------------------------------- |
| `+0x00` | u32  | possible_class_ref                | Index into `strings`, `1520` on client 1704 |
| `+0x04` | u32  | customize_only_class_ref          | Index into `strings`, `1521` on client 1704 |
| `+0x08` | u32  | drop_event_condition_ref          | Index into `strings`, `1522` on client 1704 |
| `+0x0C` | u16  | drop_event_main_group_key         | `55944` on client 1704                      |
| `+0x0E` | u32  | collect_drop_event_condition_ref  | Index into `strings`, `1523` on client 1704 |
| `+0x12` | u16  | collect_drop_event_main_group_key | `55945` on client 1704                      |
| `+0x14` | u32  | fishing_drop_event_condition_ref  | Index into `strings`, `1523` on client 1704 |
| `+0x18` | u16  | fishing_drop_event_main_group_key | `55946` on client 1704                      |

### Character Group (variable: 6 bytes + entries)

A character and the groups it belongs to in the sheet `CharacterGroup`.

| Offset  | Type            | Field         | Notes                                                                    |
| ------- | --------------- | ------------- | ------------------------------------------------------------------------ |
| `+0x00` | u16             | character_key | Character key, unique in the list                                        |
| `+0x02` | u32             | group_count   | Number of `group_numbers`, `1` to `8` on client 3537                     |
| `+0x06` | u8[group_count] | group_numbers | `1, 4, 7` for character `9` on client 1784, `1000` alone on most entries |

## Runs Past the Head

Where the structures start on clients 3537 and 1784. The starts of client
3537 hold on clients 3464 to 3483 too.

| Structure              | Sheet                                                 | Client 3537 | Client 1784 |
| ---------------------- | ----------------------------------------------------- | ----------- | ----------- |
| Reboot bonus arrays    | -                                                     | `0xC5`      | -           |
| Unknown Lists          | -                                                     | `0xBC45`    | -           |
| Stat Bonuses           | `DDBonus`, `MonsterDDBonus`, `BattleStatBonus`        | -           | `0xC7`      |
| Servant Option         | `ServantOption`                                       | `0xBCC9`    | `0xDB87`    |
| Movement Verify Option | `MovementVerifyOption`                                | `0xBE77`    | `0xDD31`    |
| Etc Option             | `EtcOption`                                           | `0xBEE9`    | `0xDDA3`    |
| Class Balance          | `ClassBalance`, `PropertiesBalance`                   | -           | `0xDFBE`    |
| Translate Stat         | `TranslateStat`                                       | `0xC0EE`    | `0x360BE`   |
| Guild Option           | `GuildOption`                                         | `0xCBDE`    | `0x36BAE`   |
| Local Market Price     | `LocalMarketPrice`                                    | `0xCC5C`    | `0x36C24`   |
| Item Market            | `ItemMarket`                                          | `0xCCBA`    | `0x36CC5`   |
| Balance Lists          | `PriceRateEachExpiration` to `EnchantFailStackOption` | `0xCD0D`    | `0x36D18`   |
| Rate Options           | `LocalizingOption`                                    | `0x13477`   | `0x3D360`   |
| Localizing Option      | `LocalizingOption`                                    | `0x13507`   | `0x3D3F0`   |
| Contents Group Lists   | -                                                     | -           | `0x3D8A4`   |
| Service Options        | `LocalizingOption`                                    | `0x13994`   | `0x418C0`   |
| Class Options          | `LocalizingOption`                                    | `0x13BC4`   | `0x41AF7`   |
| Penalty Lists          | `MajorSiegeTaxPercentByWeek` to `AutoLevelUp`         | `0x13C63`   | `0x41B39`   |
| Guild Duel             | `GuildDuel` to `FamilyPointReward`                    | `0x148AB`   | `0x4286D`   |
| Special Character      | `EtcOption` to `KnowledgePointBuff_Table`             | `0x14D5C`   | `0x42EAD`   |
| Drop Buffs             | `DropBuffByOccupySiege`, `SupportPointBonusStat`      | `0x1CB8F`   | `0x4ACBC`   |
| Siege Options          | `SiegeOption` to `DeliverySealRate`                   | `0x1CC83`   | `0x4AD30`   |
| Arena                  | `EtcOption`, `BattleOption`                           | `0x1CD3D`   | `0x4ADDE`   |
| Horse Race             | `HorseRace_Setting`                                   | `0x1CDAB`   | `0x4AE3C`   |
| Character Groups       | `CharacterGroup`                                      | `0x1CEE9`   | `0x4AF7A`   |
| Guide Quests           | `EtcOption`, `EtcQuestOption`                         | `0x1DABD`   | `0x4B5DC`   |
| Killer Hunt            | `KillerHunt`                                          | -           | `0x4B62F`   |
| Item Lists             | `EtcOption`                                           | `0x1DB1C`   | `0x4B683`   |
| Record End             | `EtcOption`, `ExceptionWay`                           | `0x1DD23`   | -           |

The handler reads clients 1474 to 1680 as Layout 1 up to the end of the Item
Market run. The rest of their record has another shape (see Open Questions),
so no layout covers them. The clients of Layouts 1 to 18 and 23 to 26 are the
test clients that end at the string table with no byte left over, one layout
each.

## Contents Groups

Up to client 3062 two lists sit in the middle of the `LocalizingOption` columns, checked in the
game code of client 1784. The client's `gameoption.bss` reader reads
`contents_group_count` pairs of a hash and a string into a map from hash to
group key, then `open_contents_group_count` hashes into a sorted set.
`ToClient_IsContentsGroupOpen("<key>")` hashes its argument and returns
whether that set holds the hash. On later clients
`contentsgroupoptionstaticstatusmanager.bss` holds the same two lists.

- `key_hash` is the client's string-key hash (`_common/string_hash.py`):
  lookup3 `hashlittle` over the UTF-16LE bytes of the decimal key, without a
  terminator, with seed `0xC5EDE`. Key `"203"` hashes to `0x9C275B47`, which
  client 1784 holds at `0x41270`, and key `"84"` to `0x4957EC9B`.
- `contents_group_key_ref` is an index into `strings`. On client 1784 each of
  the 1,561 groups points at a decimal string whose `key_hash` is the
  group's `key_hash`, and each of the 979 open hashes is the `key_hash` of
  one group.
- `open_contents_group_key_hashes` is sorted ascending, so a lookup can
  binary-search it. The groups are in neither key nor hash order.

Which clients hold the lists in this file:

| Layout   | Clients      | Where the lists are                               |
| -------- | ------------ | ------------------------------------------------- |
| -        | 1474 to 1680 | `gameoption.bss`                                  |
| 1 to 18  | 1685 to 1980 | `gameoption.bss`, at `0x3D8A4` on client 1784     |
| 19       | 2384 to 2560 | `gameoption.bss`, at `0x3E7E3` on client 2414     |
| 20       | 2567 to 2794 | `gameoption.bss`, at `0x3E74E` on client 2736     |
| 21       | 2978 to 3021 | `gameoption.bss`, at `0x22F80` on client 3002     |
| 22       | 3037 to 3062 | `gameoption.bss`, at `0x154B0` on client 3037     |
| 22       | 3072 to 3454 | `contentsgroupoptionstaticstatusmanager.bss` only |
| 23 to 25 | 3464 and on  | `contentsgroupoptionstaticstatusmanager.bss` only |

In Layouts 19 to 22 they are inside `unknown_servant_option_72`. The test
clients from 805 to 1466 whose file has a readable string table hold them too.
Where no layout reads up to the lists, the handler finds them by their shape:
the first count followed by that many groups whose `key_hash` is the hash of
the decimal string they point at, then an ascending open list. It finds them on
each test client from 805 to 3062 with a readable string table, where every
open hash names a group, and on no client from 3072 on. It shows one row per
open group with its key, in file order, and an open hash no group has as hex.

Client 3062 is the one test client with both files, and their open lists differ: 1,356 groups are
open in both, 27 only in `gameoption.bss` and 30 only in
`contentsgroupoptionstaticstatusmanager.bss`.

## Field Names

The names are the columns of the one-row option sheets and of the short tables
between them. The order of the file and the column behind each field are
checked in the game code of client 1784, and the values against the version
1784 server datasheets (`BattleOption`, `ServantOption`,
`MovementVerifyOption`, `EtcOption`, `GuildOption`, `ItemMarket`,
`SiegeOption` and the `LocalizingOption` rows with `PA_GAME_SERVICE_TYPE` `8`
and `12` (`NA_REAL`)). The sheet's values were edited later, so only the
column names carry over. The file has its own order, which is not the column
order of the sheets.

Some values differ from the sheet's in a fixed way:

- `inn_rental_time` is `InnRentalTime` times 60 (`3600` in the sheet, `216000`
  in the file).
- `mating_time` and `skill_exp_training_time` hold the sheet's milliseconds
  divided by 1000 (`8640000` and `3600000` on client 1784).
- `main_channel_set_cool_time` is the column in hours times 3600.
- Every buff column (`cheer_guild_buffs`, `user_charge_buffs`,
  `pc_room_buff` to `once_package_buff`, `localwar_kill_buff`,
  `localwar_start_buff` and the `buff` of a Prison Buff) holds the buff key
  times 65536 plus 1, and `1` for an empty column.
- `resist_desert` and `accessible_region_group_keys` hold the sheet's keys in
  ascending order.
- `alchemy_stone_up_grade_rate` holds the sheet's seven numbers of
  `AlchemyStoneUpGradeRate_1` and a `0`.
- `keep_resist_time` comes from a column the loader picks at run time. The
  sheet's `KeepResistTime` and `KeepResistTime_GT` both hold `5000`, the
  file's value.
- `CharacterGroup` lists the characters of a group. The file lists the groups
  of a character.
- `percent_damage_pv_rate` is the column `PersentDamegePvRate`, and
  `vehicle_transport_price` and `vehicle_transport_time` are `ServantOption`
  columns the file keeps in the Etc Option.

The `LocalizingOption` row of the client is a mix of the sheet's rows `8` and
`12`: `penalty_index` (`3`) and `chat_block_by_user_consume_wp` (`999`) are
the values of row `12`, where row `8` holds `1` and `20`, and
`chat_consume_wp` (`1`), `siege_tent_installable_guild_member_count` (`10`),
`family_inventory_slot_max` (`54`) and `family_inventory_weight_max`
(`10000000`) are those of row `8`, where row `12` is edited. The sheet marks
`chat_block_by_user_point` and `chat_block_by_user_second` as server-only, and
the file holds `0`.

On clients from 2384 on a field keeps its name where the bytes around it line
up with the client 1784 file.

The columns that came after client 1784 are named from the server sheets of
about client 2052, where the file has the sheet's values in the same place
among its neighbours on that client:

| Field                          | Sheet column                                      | First client | Value of client 2052                                       |
| ------------------------------ | ------------------------------------------------- | ------------ | ---------------------------------------------------------- |
| moon_stone_item_key            | `EtcOption.MoonStoneItemKey`                      | 1794         | `757562`, gone from client 2498 on                         |
| arena_season                   | `LocalizingOption.ArenaSeason`                    | 1826         | `2`                                                        |
| agris_field_max_times          | `EtcOption.AgrisFieldMaxTime`                     | 1854         | `3900,1`, times 1000 in the file                           |
| artifact_inventory_count       | `LocalizingOption.ArtifactInventoryCount`         | 1881         | `30`                                                       |
| artifact_set_count             | `LocalizingOption.ArtifactSetCount`               | 1881         | `10`                                                       |
| item_probability_max_groups    | `LocalizingOption.ItemProbabilityMaxGroup_0`, `_1` | 1908         | `3000000`, `1000000`                                       |
| marny_wave_condition           | `EtcOption.MarnyWaveCondition`                    | 1945         | `7548,2`                                                   |
| max_family_point_reward_money  | `EtcOption.MaxFamilyPointRewardMoney`             | 1950         | `1000000000`                                               |
| exception_way_region_keys      | `ExceptionWay.RegionKey`                          | 1958         | The sheet's 29 keys, sorted, gone from client 3537 on      |
| tent_slope_limit               | `EtcOption.TentSlopeLimit`                        | 1985         | `100`                                                      |
| hadum_field_enter_action_delay | `EtcOption.HadumFieldEnterActionDelay`            | 2005         | `10`                                                       |

Two groups have their names from client Lua:

- The six arrays from `reboot_bonus_dd_from_stat` on have those of the
  `ToClient_getRebootBonus...` calls in
  [`panel_window_characterstat_all.luac`](../lua/panel_window_characterstat_all_luac.md).
  Clients 2978 and 3021 hold them next to the arrays they replaced: the first
  equals `dd_bonus_damage` for AP `0` to `400`, the third
  `pv_bonus_from_stat_at_field` for DP `0` to `700`, and the last
  `dd_bonus_defence` on all of its 500 values. The second starts to rise at AP
  `310` and stops at `500` like the first, which leaves it the monster AP bonus.
- `exchange_light_stone_item_key` and `purify_light_stone_item_keys` are in the
  order of `getArtifactItemStaticStatusWrapper(isExchange, type, index)` in
  [`panel_window_artifacts_exchange_all_1.luac`](../lua/panel_window_artifacts_exchange_all_1_luac.md),
  and the item names (Imperfect and Purified Lightstone of each element) agree.
  Client 2052 is the first with both the items and the script.

`fantasy_upgrade_need_item_key` and `fantasy_upgrade_item_max_count` (Layout 25
and older) moved with client 3569 to
[`servantfantasymix.bss`](servantfantasymix_bss.md), where each horse pair has
its own `need_item_key` and `need_item_max_count`. The 12 bytes are the same:
`757008` (Mythical Censer) and the i64 `1`. Every other field of the record
holds the same value on clients 3561 and 3569.

## Notes

- Each of Layouts 19 to 22 gives its last run the size of the client it was
  written from: Layout 22 client 3454, Layout 21 client 3002, Layout 20 client
  2736 and Layout 19 client 2414. That run changes size with most patches, so
  such a layout fits few clients. A last run up to `table_start` instead walks
  the zero bytes of other clients' records: with it the doc check put clients
  805 to 3454 in the newest layouts, whatever their head.
- The handler (`_bss/gameoption/`) shows one row per named head and run
  field, with the sheet each comes from, item names for item keys, the
  strings of the `*_ref` fields and the buff keys, then one row per open
  contents group (see Contents Groups), then one row per string. A long
  array is cut in the table. The fields in `zero_fields.py` hold `0` on every
  test client from 1474 to 3569 and stay hidden until one holds a value.
  Count fields, `unknown_*` fields, the contents group list and the rest of
  the record are only counted.
- The handler reads Layouts 1 to 18 and 23 to 26 whole and Layouts 19 to 22 up
  to the end of the Movement Verify Option. When a patch moves a field past the Item Market run, it falls back
  to the runs up to there.
- Nothing in the file names its layout, and a wrong one can walk to its end:
  the live runs up to the Item Market walk clients 805 to 2970 and 3030 and
  give wrong values. The handler takes a layout only when the values make
  sense (`checks.py`): `unknown_04` is all `0`, `inn_rental_time`,
  `re_awakening_item_key`, `mating_time` and four other fields are not `0`,
  flags are `0` or `1`, and floats have a plausible size. Layouts 1 to 18 and
  23 to 26 also have to end at the string table. Each test client from 1474 to 3569 that
  passes does so under one layout: 1474 to 1980, 2384 to 2794, 2978 to 3021,
  3037 to 3454, and 3464 and later.
- On clients 1985 to 2378, 3030 and 3458 only the head fits a layout. The
  handler shows the head and says where the walk stopped. On clients 805 to
  1466 and 2803 to 2970 the head does not fit either, and the handler shows
  an error.
- On client 3482, string `1` is `getLevel()<5`, the text of
  `EtcOption.TutorialCondition` (`tutorial_condition_ref`).

## Siege Hours

The sheet `SiegeDayOption` has only the start and end hour of a day. The client
works out the other five, modulo the 168 hours of a week (game code of client
1784, uses from the decompiled version 1784 server code). They are `0` on
clients 1980 and 3561.

| Field                                        | Use                                                          |
| -------------------------------------------- | ------------------------------------------------------------ |
| today_siege_start_hour, today_siege_end_hour | The hours that count as this siege day                       |
| restrict_start_hour, restrict_end_hour       | A siege tent cannot be taken down between them               |
| guild_join_block_hour                        | From here to the start, a guild that joined today's siege takes no new members |

The first four names are from the client's error texts. The last one is mine.

## Open Questions

### The Two Zero Reboot Arrays

`unknown_5e85` and `unknown_7dc5` (8,000 bytes each) are `0` on every client
from 2978 to 3561. The character stats script also calls `ToClient_getRebootBonusMonPVFromStat`,
so one of them should be the monster DP bonus. No call in that script fits the
other.

### Where the Highest Mythical Success Rate Went

`fantasy_upgrade_max_success_rate` (`30000`) is gone from client 3569. The
exchange window shows `ToClient_getFantasyMixMaxRate()` divided by 10,000 on
client 3561 and `ToClient_getFantasyMixRate()`, undivided and without an argument,
on client 3569. `servantfantasymix.bss` has no field with the value, and I don't
know where the new call reads it from.

### The Unknown Lists

Unknown Lists, first on client 3464, holds two equal lists of the numbers `70`
to `75` with the f32 `3` to `18`, the f32 `9`, `6`, `3`, `0`, then `-3` and `0`.
[`panel_window_statdetail_all_1.luac`](../lua/panel_window_statdetail_all_1_luac.md)
takes a monster AP and a monster DP bonus of high levels off the shown stats,
which would explain two lists by level. Which one is which I don't know, since
both hold the same values.

### The 14 Lists of the Drop Buffs

`unknown_04_70` comes first on client 2122. The two arrays before it hold a
value per occupied territory and also have 14 entries, and the numbers of the
lists (`2, 6`, `3, 8, 9` and `1, 4, 7`) are in the range of the territory keys.
No sheet of client 2052 has them.

### Other Fields Added After Client 1784

- Client 1980 alone holds a `230` in the Class Options.
- `unknown_revive_costs_08` (`300000000`) came with client 2384.
- `unknown_king_or_lord_tent_attack_percents_28` is `1`, and the Etc Option has
  `1000000`, `500000`, `5000` and `2000000`.
- The Siege Options got five i32 (`200000`, `350`, `200`, `0`, `100`) with
  client 2378 and an i64 `30000` with client 2401.
- `unknown_boss_alert_check_times_04` (`300`) came with client 2192.
- The first byte of an Extraction row is `0` to `3`. Client 1784 has one row per
  `equip_type`. Client 3561 repeats the types under each value of this byte.
- Client 3561 added the i32 `2000000` right before the Arena and the i64
  `25000000` in the Record End. `fever_time_description`, 8 bytes before the
  first one, went from `500000` to `1000000` with it.

### The Rest of the Record End

No sheet I have goes past client 2052. `unknown_3a` came with client 2044
and `unknown_42` with client 2067 as `2000`, then `15000`, now `8000`.
The client asks for a purify price with `ToClient_GetLightStonePurifyPrice`,
but `unknown_3a` (`3000`) is not it: the official wiki gives 20,000,000 Silver.
`unknown_6c_1c` is Dehkia's Light, with `60`, `5000` and `5000` behind it.
The Tool Item lists pair `40` with the Fishing Rod and `0` to `5` with the
gathering tools.

### The Unknown Fields of the Localizing and Service Options

The live client dropped several fields of client 1784 and holds others in
their place: 10 and 5 bytes around `character_remove_except_date_ref`, three
u8 `1` where `death_penalty_type` was, 90 bytes before
`channel_move_only_safety_area`, eight i64 waits (`10000`, `30000`, `60000`)
where the four `...SiegeRespawnWait...` columns were, and `10`, `30` and
`143186` further on. No sheet of that client is at hand.

### Fields No Column Names

On client 1784 the i32 `1000` and the i64 `1000000` in front of
`possible_special_character_classes`, two f32 between the send terms of a match
and of a horse race (`0.2` and `0.1`, send terms too), the u8 before
`fight_level_limit` and the counted list at the start of the Drop Buffs, which
is empty. No sheet loader in the game code of client 1784 writes them from a
column.

### The Sixth Extra Hour of a Siege Day

`unknown_20` came after client 1980. It is one more than `end_hour`, and no code of
those clients is at hand.

### Clients 1474 to 1680 and 1985 to 2378

The record of clients 1474 to 1594 leaves Layout 1 at the Siege Nation list,
that of clients 1602 to 1680 in the Localizing Option. Client 1985 leaves
Layout 18 in the Etc Option, at `world_chat_item_key_count`. The shapes past
those points are not worked out.

### The Two Open Lists of Client 3062

Client 3062 holds the contents group lists in `gameoption.bss` and in
`contentsgroupoptionstaticstatusmanager.bss`, with 57 groups open in only one
of them (see Contents Groups). Which list that client's
`ToClient_IsContentsGroupOpen` reads is open.

### `unknown_98`

A u64 `259200` between `mail_remain_time` and `reset_awakening_need_exp`,
from Layout 19 on. No `BattleOption` or `EtcOption` column holds that value.
`LocalizingOption.GuildWarRetryTime` does (`259200` on client 1784), and the
`LocalizingOption` run of client 1784 holds it too.

### The Two Zero Blocks of the Head

`unknown_04` (36 bytes) and `unknown_32` (10 bytes) are `0` on client 3482.
Layout 18 has the five attack rates and `action_restriction_remain_tick` in 28
bytes where the first one sits, so 8 bytes were inserted in it. It has the
counted list `decrease_drop_rates` where the second one sits, which a u64
count of `0` and two more bytes would explain.
