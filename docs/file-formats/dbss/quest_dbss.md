# `quest.dbss` Format

## Purpose

The quest table. One record per quest holds its accept and completion scripts,
the Korean title, description, objective and NPC lines, the quest type, repeat
and time limits, the guide positions, three counted lists of reward entries
(the base rewards, among them permanent Family stats, the rewards the player
picks one of, and the season rewards) and the icon paths. Clients up to 2059
also have `questoffset.dbss`, which lists where every record sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes      | Records                                                                                                                                                             | Row bytes |
| ------ | -------------- | ------------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- |
| 19     | 3561 and later | `quest.dbss`       | 34,687,451 | 18,663 Record, 18,663 Quest Start, 18,663 Quest Head, 18,663 Quest Body, 18,663 Quest End, 480 Text, 42,074 Reward Entry, 23,033 Position, 42,074 Family Stat Union | 180       |
| 18     | 3537           | `quest.dbss`       | 34,132,290 | 18,523 Quest Start, 18,523 Quest Head, 41,637 Family Stat Union, 41,637 Reward Entry, 22,966 Position, 18,523 Quest Body, 18,523 Quest End, 18,523 Record, 476 Text | 53        |
| 17     | 3095 to 3483   | `quest.dbss`       | 34,905,968 | 18,991 Quest Start, 18,991 Quest Head, 43,377 Family Stat Union, 43,377 Reward Entry, 23,970 Position, 18,991 Quest Body, 18,991 Quest End, 18,991 Record, 436 Text | 53        |
| 16     | 2935 to 3086   | `quest.dbss`       | 39,497,093 | 20,566 Quest Start, 20,566 Quest Head, 46,047 Family Stat Union, 46,047 Reward Entry, 26,458 Position, 20,566 Quest Body, 20,566 Quest End, 20,566 Record, 170 Text | 53        |
| 15     | 2923 to 2932   | `quest.dbss`       | 38,662,637 | 19,965 Quest Start, 19,965 Quest Head, 45,061 Family Stat Union, 45,061 Reward Entry, 25,525 Position, 19,965 Quest Body, 19,965 Quest End, 19,965 Record, 208 Text | 53        |
| 14     | 2872 to 2919   | `quest.dbss`       | 38,815,776 | 19,954 Quest Start, 19,954 Quest Head, 45,046 Reward Entry, 25,510 Position, 19,954 Quest Body, 19,954 Quest End, 19,954 Record, 111 Text                           | 182       |
| 13     | 2794 to 2863   | `quest.dbss`       | 38,646,978 | 19,919 Quest Start, 19,919 Quest Head, 44,882 Reward Entry, 19,919 Quest Body, 19,919 Quest End, 19,919 Record, 25,495 Position, 76 Text                            | 182       |
| 12     | 2583 to 2783   | `quest.dbss`       | 38,340,031 | 19,796 Quest Start, 19,796 Quest Head, 44,649 Reward Entry, 25,235 Position, 19,796 Quest Body, 19,796 Quest End, 19,796 Record, 76 Text                            | 182       |
| 11     | 2575           | `quest.dbss`       | 36,445,092 | 18,588 Quest Start, 18,588 Quest Head, 42,720 Reward Entry, 23,355 Position, 18,588 Quest Body, 18,588 Quest End, 18,588 Record                                     | 186       |
| 10     | 2553 to 2567   | `quest.dbss`       | 36,007,652 | 18,588 Quest Start, 18,588 Quest Head, 42,720 Reward Entry, 23,355 Position, 18,588 Quest Body, 18,588 Quest End, 18,588 Record                                     | 186       |
| 9      | 2498 to 2545   | `quest.dbss`       | 35,530,558 | 18,216 Quest Start, 18,216 Quest Head, 42,303 Reward Entry, 22,596 Position, 18,216 Quest Body, 18,216 Quest End, 18,216 Record                                     | 188       |
| 8      | 2421 to 2492   | `quest.dbss`       | 35,630,113 | 18,179 Quest Start, 18,179 Quest Head, 42,346 Reward Entry, 22,563 Position, 18,179 Quest Body, 18,179 Quest End, 18,179 Record                                     | 188       |
| 7      | 2352 to 2414   | `quest.dbss`       | 35,482,472 | 18,029 Quest Start, 18,029 Quest Head, 42,535 Reward Entry, 22,404 Position, 18,029 Quest Body, 18,029 Quest End, 18,029 Record                                     | 188       |
| 6      | 2259 to 2347   | `quest.dbss`       | 32,959,680 | 17,072 Quest Start, 17,072 Quest Head, 41,479 Reward Entry, 20,660 Position, 17,072 Quest Body, 17,072 Quest End, 17,072 Record                                     | 188       |
| 5      | 2073 to 2250   | `quest.dbss`       | 32,715,835 | 16,772 Quest Start, 16,772 Quest Head, 40,976 Reward Entry, 20,431 Position, 16,772 Quest Body, 16,772 Quest End, 16,772 Record                                     | 188       |
| 4      | 2063 to 2067   | `quest.dbss`       | 29,287,403 | 15,040 Quest Start, 15,040 Quest Head, 37,570 Reward Entry, 15,040 Quest Body, 15,040 Quest End, 15,040 Record, 15,793 Position                                     | 188       |
| 3      | 2059           | `quest.dbss`       | 29,245,743 | 37,391 Reward Entry, 14,947 Record, 15,733 Position                                                                                                                 | 188       |
| 3      | 2059           | `questoffset.dbss` | 179,384    | 14,947 Offset Row                                                                                                                                                   | 12        |
| 2      | 2005 to 2052   | `quest.dbss`       | 29,211,039 | 37,355 Reward Entry, 14,931 Record, 15,714 Position, 51 Link, 51 Link Group                                                                                         | 188       |
| 2      | 2005 to 2052   | `questoffset.dbss` | 179,192    | 14,931 Offset Row                                                                                                                                                   | 12        |
| 1      | 1717 to 2000   | `quest.dbss`       | 27,738,057 | 36,318 Reward Entry, 14,254 Record, 15,062 Position, 51 Link, 51 Link Group                                                                                         | 188       |
| 1      | 1717 to 2000   | `questoffset.dbss` | 171,068    | 14,254 Offset Row                                                                                                                                                   | 12        |

| Layout | File               | Known                 | Unknown    |
| ------ | ------------------ | --------------------- | ---------- |
| 19     | `quest.dbss`       | 34,687,451 B (100.0%) | 0 B (0.0%) |
| 18     | `quest.dbss`       | 34,132,290 B (100.0%) | 0 B (0.0%) |
| 17     | `quest.dbss`       | 34,905,968 B (100.0%) | 0 B (0.0%) |
| 16     | `quest.dbss`       | 39,497,093 B (100.0%) | 0 B (0.0%) |
| 15     | `quest.dbss`       | 38,662,637 B (100.0%) | 0 B (0.0%) |
| 14     | `quest.dbss`       | 38,815,776 B (100.0%) | 0 B (0.0%) |
| 13     | `quest.dbss`       | 38,646,978 B (100.0%) | 0 B (0.0%) |
| 12     | `quest.dbss`       | 38,340,031 B (100.0%) | 0 B (0.0%) |
| 11     | `quest.dbss`       | 36,445,092 B (100.0%) | 0 B (0.0%) |
| 10     | `quest.dbss`       | 36,007,652 B (100.0%) | 0 B (0.0%) |
| 9      | `quest.dbss`       | 35,530,558 B (100.0%) | 0 B (0.0%) |
| 8      | `quest.dbss`       | 35,630,113 B (100.0%) | 0 B (0.0%) |
| 7      | `quest.dbss`       | 35,482,472 B (100.0%) | 0 B (0.0%) |
| 6      | `quest.dbss`       | 32,959,680 B (100.0%) | 0 B (0.0%) |
| 5      | `quest.dbss`       | 32,715,835 B (100.0%) | 0 B (0.0%) |
| 4      | `quest.dbss`       | 29,287,403 B (100.0%) | 0 B (0.0%) |
| 3      | `quest.dbss`       | 29,245,743 B (100.0%) | 0 B (0.0%) |
| 3      | `questoffset.dbss` | 179,384 B (100.0%)    | 0 B (0.0%) |
| 2      | `quest.dbss`       | 29,211,039 B (100.0%) | 0 B (0.0%) |
| 2      | `questoffset.dbss` | 179,192 B (100.0%)    | 0 B (0.0%) |
| 1      | `quest.dbss`       | 27,738,057 B (100.0%) | 0 B (0.0%) |
| 1      | `questoffset.dbss` | 171,068 B (100.0%)    | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 19            | `8d6c4b8eed34`  |
| 3561   | Layout 19            | `8d6c4b8eed34`  |
| 3537   | Layout 18            | `8d6c4b8eed34`  |
| 3483   | Layout 17            | `8d6c4b8eed34`  |
| 3482   | Layout 17            | `8d6c4b8eed34`  |
| 3474   | Layout 17            | `8d6c4b8eed34`  |
| 3473   | Layout 17            | `8d6c4b8eed34`  |
| 3464   | Layout 17            | `8d6c4b8eed34`  |
| 3458   | Layout 17            | `8d6c4b8eed34`  |
| 3454   | Layout 17            | `8d6c4b8eed34`  |
| 3444   | Layout 17            | `8d6c4b8eed34`  |
| 3435   | Layout 17            | `8d6c4b8eed34`  |
| 3426   | Layout 17            | `8d6c4b8eed34`  |
| 3418   | Layout 17            | `8d6c4b8eed34`  |
| 3412   | Layout 17            | `8d6c4b8eed34`  |
| 3402   | Layout 17            | `8d6c4b8eed34`  |
| 3396   | Layout 17            | `8d6c4b8eed34`  |
| 3387   | Layout 17            | `8d6c4b8eed34`  |
| 3381   | Layout 17            | `8d6c4b8eed34`  |
| 3373   | Layout 17            | `8d6c4b8eed34`  |
| 3364   | Layout 17            | `8d6c4b8eed34`  |
| 3356   | Layout 17            | `8d6c4b8eed34`  |
| 3349   | Layout 17            | `8d6c4b8eed34`  |
| 3342   | Layout 17            | `8d6c4b8eed34`  |
| 3335   | Layout 17            | `8d6c4b8eed34`  |
| 3326   | Layout 17            | `8d6c4b8eed34`  |
| 3321   | Layout 17            | `8d6c4b8eed34`  |
| 3314   | Layout 17            | `8d6c4b8eed34`  |
| 3303   | Layout 17            | `8d6c4b8eed34`  |
| 3302   | Layout 17            | `8d6c4b8eed34`  |
| 3293   | Layout 17            | `8d6c4b8eed34`  |
| 3283   | Layout 17            | `8d6c4b8eed34`  |
| 3275   | Layout 17            | `8d6c4b8eed34`  |
| 3267   | Layout 17            | `8d6c4b8eed34`  |
| 3258   | Layout 17            | `8d6c4b8eed34`  |
| 3251   | Layout 17            | `8d6c4b8eed34`  |
| 3242   | Layout 17            | `8d6c4b8eed34`  |
| 3235   | Layout 17            | `8d6c4b8eed34`  |
| 3229   | Layout 17            | `8d6c4b8eed34`  |
| 3212   | Layout 17            | `8d6c4b8eed34`  |
| 3203   | Layout 17            | `8d6c4b8eed34`  |
| 3193   | Layout 17            | `8d6c4b8eed34`  |
| 3186   | Layout 17            | `8d6c4b8eed34`  |
| 3177   | Layout 17            | `8d6c4b8eed34`  |
| 3169   | Layout 17            | `8d6c4b8eed34`  |
| 3158   | Layout 17            | `8d6c4b8eed34`  |
| 3151   | Layout 17            | `8d6c4b8eed34`  |
| 3144   | Layout 17            | `8d6c4b8eed34`  |
| 3133   | Layout 17            | `8d6c4b8eed34`  |
| 3125   | Layout 17            | `8d6c4b8eed34`  |
| 3118   | Layout 17            | `8d6c4b8eed34`  |
| 3111   | Layout 17            | `8d6c4b8eed34`  |
| 3103   | Layout 17            | `8d6c4b8eed34`  |
| 3095   | Layout 17            | `8d6c4b8eed34`  |
| 3086   | Layout 16            | `8d6c4b8eed34`  |
| 3072   | Layout 16            | `8d6c4b8eed34`  |
| 3062   | Layout 16            | `8d6c4b8eed34`  |
| 3052   | Layout 16            | `8d6c4b8eed34`  |
| 3045   | Layout 16            | `8d6c4b8eed34`  |
| 3037   | Layout 16            | `8d6c4b8eed34`  |
| 3030   | Layout 16            | `8d6c4b8eed34`  |
| 3021   | Layout 16            | `8d6c4b8eed34`  |
| 3012   | Layout 16            | `8d6c4b8eed34`  |
| 3002   | Layout 16            | `8d6c4b8eed34`  |
| 2995   | Layout 16            | `8d6c4b8eed34`  |
| 2987   | Layout 16            | `8d6c4b8eed34`  |
| 2978   | Layout 16            | `8d6c4b8eed34`  |
| 2970   | Layout 16            | `8d6c4b8eed34`  |
| 2959   | Layout 16            | `8d6c4b8eed34`  |
| 2951   | Layout 16            | `8d6c4b8eed34`  |
| 2942   | Layout 16            | `8d6c4b8eed34`  |
| 2935   | Layout 16            | `8d6c4b8eed34`  |
| 2932   | Layout 15            | `8d6c4b8eed34`  |
| 2923   | Layout 15            | `8d6c4b8eed34`  |
| 2919   | Layout 14            | `8d6c4b8eed34`  |
| 2907   | Layout 14            | `8d6c4b8eed34`  |
| 2900   | Layout 14            | `8d6c4b8eed34`  |
| 2891   | Layout 14            | `8d6c4b8eed34`  |
| 2882   | Layout 14            | `8d6c4b8eed34`  |
| 2872   | Layout 14            | `8d6c4b8eed34`  |
| 2863   | Layout 13            | `8d6c4b8eed34`  |
| 2855   | Layout 13            | `8d6c4b8eed34`  |
| 2849   | Layout 13            | `8d6c4b8eed34`  |
| 2844   | Layout 13            | `8d6c4b8eed34`  |
| 2834   | Layout 13            | `8d6c4b8eed34`  |
| 2825   | Layout 13            | `8d6c4b8eed34`  |
| 2819   | Layout 13            | `8d6c4b8eed34`  |
| 2811   | Layout 13            | `8d6c4b8eed34`  |
| 2803   | Layout 13            | `8d6c4b8eed34`  |
| 2794   | Layout 13            | `8d6c4b8eed34`  |
| 2783   | Layout 12            | `8d6c4b8eed34`  |
| 2774   | Layout 12            | `8d6c4b8eed34`  |
| 2765   | Layout 12            | `8d6c4b8eed34`  |
| 2756   | Layout 12            | `8d6c4b8eed34`  |
| 2750   | Layout 12            | `8d6c4b8eed34`  |
| 2743   | Layout 12            | `8d6c4b8eed34`  |
| 2736   | Layout 12            | `8d6c4b8eed34`  |
| 2726   | Layout 12            | `8d6c4b8eed34`  |
| 2717   | Layout 12            | `8d6c4b8eed34`  |
| 2709   | Layout 12            | `8d6c4b8eed34`  |
| 2703   | Layout 12            | `8d6c4b8eed34`  |
| 2695   | Layout 12            | `8d6c4b8eed34`  |
| 2684   | Layout 12            | `8d6c4b8eed34`  |
| 2672   | Layout 12            | `8d6c4b8eed34`  |
| 2665   | Layout 12            | `8d6c4b8eed34`  |
| 2657   | Layout 12            | `8d6c4b8eed34`  |
| 2649   | Layout 12            | `8d6c4b8eed34`  |
| 2644   | Layout 12            | `8d6c4b8eed34`  |
| 2637   | Layout 12            | `8d6c4b8eed34`  |
| 2629   | Layout 12            | `8d6c4b8eed34`  |
| 2619   | Layout 12            | `8d6c4b8eed34`  |
| 2612   | Layout 12            | `8d6c4b8eed34`  |
| 2606   | Layout 12            | `8d6c4b8eed34`  |
| 2602   | Layout 12            | `8d6c4b8eed34`  |
| 2601   | Layout 12            | `8d6c4b8eed34`  |
| 2592   | Layout 12            | `8d6c4b8eed34`  |
| 2583   | Layout 12            | `8d6c4b8eed34`  |
| 2575   | Layout 11            | `8d6c4b8eed34`  |
| 2567   | Layout 10            | `8d6c4b8eed34`  |
| 2560   | Layout 10            | `8d6c4b8eed34`  |
| 2553   | Layout 10            | `8d6c4b8eed34`  |
| 2545   | Layout 9             | `8d6c4b8eed34`  |
| 2538   | Layout 9             | `8d6c4b8eed34`  |
| 2529   | Layout 9             | `8d6c4b8eed34`  |
| 2519   | Layout 9             | `8d6c4b8eed34`  |
| 2513   | Layout 9             | `8d6c4b8eed34`  |
| 2510   | Layout 9             | `8d6c4b8eed34`  |
| 2507   | Layout 9             | `8d6c4b8eed34`  |
| 2503   | Layout 9             | `8d6c4b8eed34`  |
| 2498   | Layout 9             | `8d6c4b8eed34`  |
| 2492   | Layout 8             | `8d6c4b8eed34`  |
| 2487   | Layout 8             | `8d6c4b8eed34`  |
| 2480   | Layout 8             | `8d6c4b8eed34`  |
| 2474   | Layout 8             | `8d6c4b8eed34`  |
| 2468   | Layout 8             | `8d6c4b8eed34`  |
| 2460   | Layout 8             | `8d6c4b8eed34`  |
| 2453   | Layout 8             | `8d6c4b8eed34`  |
| 2444   | Layout 8             | `8d6c4b8eed34`  |
| 2438   | Layout 8             | `8d6c4b8eed34`  |
| 2434   | Layout 8             | `8d6c4b8eed34`  |
| 2429   | Layout 8             | `8d6c4b8eed34`  |
| 2421   | Layout 8             | `8d6c4b8eed34`  |
| 2414   | Layout 7             | `8d6c4b8eed34`  |
| 2407   | Layout 7             | `8d6c4b8eed34`  |
| 2401   | Layout 7             | `8d6c4b8eed34`  |
| 2397   | Layout 7             | `8d6c4b8eed34`  |
| 2393   | Layout 7             | `8d6c4b8eed34`  |
| 2384   | Layout 7             | `8d6c4b8eed34`  |
| 2378   | Layout 7             | `8d6c4b8eed34`  |
| 2372   | Layout 7             | `8d6c4b8eed34`  |
| 2358   | Layout 7             | `8d6c4b8eed34`  |
| 2352   | Layout 7             | `8d6c4b8eed34`  |
| 2347   | Layout 6             | `8d6c4b8eed34`  |
| 2343   | Layout 6             | `8d6c4b8eed34`  |
| 2335   | Layout 6             | `8d6c4b8eed34`  |
| 2327   | Layout 6             | `8d6c4b8eed34`  |
| 2324   | Layout 6             | `8d6c4b8eed34`  |
| 2319   | Layout 6             | `8d6c4b8eed34`  |
| 2313   | Layout 6             | `8d6c4b8eed34`  |
| 2308   | Layout 6             | `8d6c4b8eed34`  |
| 2302   | Layout 6             | `8d6c4b8eed34`  |
| 2295   | Layout 6             | `8d6c4b8eed34`  |
| 2290   | Layout 6             | `8d6c4b8eed34`  |
| 2284   | Layout 6             | `8d6c4b8eed34`  |
| 2276   | Layout 6             | `8d6c4b8eed34`  |
| 2269   | Layout 6             | `8d6c4b8eed34`  |
| 2259   | Layout 6             | `8d6c4b8eed34`  |
| 2250   | Layout 5             | `8d6c4b8eed34`  |
| 2243   | Layout 5             | `8d6c4b8eed34`  |
| 2235   | Layout 5             | `8d6c4b8eed34`  |
| 2229   | Layout 5             | `8d6c4b8eed34`  |
| 2224   | Layout 5             | `8d6c4b8eed34`  |
| 2218   | Layout 5             | `8d6c4b8eed34`  |
| 2215   | Layout 5             | `8d6c4b8eed34`  |
| 2207   | Layout 5             | `8d6c4b8eed34`  |
| 2203   | Layout 5             | `8d6c4b8eed34`  |
| 2196   | Layout 5             | `8d6c4b8eed34`  |
| 2192   | Layout 5             | `8d6c4b8eed34`  |
| 2189   | Layout 5             | `8d6c4b8eed34`  |
| 2183   | Layout 5             | `8d6c4b8eed34`  |
| 2179   | Layout 5             | `8d6c4b8eed34`  |
| 2171   | Layout 5             | `8d6c4b8eed34`  |
| 2163   | Layout 5             | `8d6c4b8eed34`  |
| 2156   | Layout 5             | `8d6c4b8eed34`  |
| 2151   | Layout 5             | `8d6c4b8eed34`  |
| 2147   | Layout 5             | `8d6c4b8eed34`  |
| 2142   | Layout 5             | `8d6c4b8eed34`  |
| 2138   | Layout 5             | `8d6c4b8eed34`  |
| 2134   | Layout 5             | `8d6c4b8eed34`  |
| 2130   | Layout 5             | `8d6c4b8eed34`  |
| 2122   | Layout 5             | `8d6c4b8eed34`  |
| 2107   | Layout 5             | `8d6c4b8eed34`  |
| 2098   | Layout 5             | `8d6c4b8eed34`  |
| 2089   | Layout 5             | `8d6c4b8eed34`  |
| 2081   | Layout 5             | `8d6c4b8eed34`  |
| 2073   | Layout 5             | `8d6c4b8eed34`  |
| 2067   | Layout 4             | `8d6c4b8eed34`  |
| 2063   | Layout 4             | `8d6c4b8eed34`  |
| 2059   | Layout 3             | `8d6c4b8eed34`  |
| 2052   | Layout 2             | `8d6c4b8eed34`  |
| 2044   | Layout 2             | `8d6c4b8eed34`  |
| 2039   | Layout 2             | `8d6c4b8eed34`  |
| 2032   | Layout 2             | `8d6c4b8eed34`  |
| 2025   | Layout 2             | `8d6c4b8eed34`  |
| 2011   | Layout 2             | `8d6c4b8eed34`  |
| 2005   | Layout 2             | `8d6c4b8eed34`  |
| 2000   | Layout 1             | `8d6c4b8eed34`  |
| 1996   | Layout 1             | `8d6c4b8eed34`  |
| 1991   | Layout 1             | `8d6c4b8eed34`  |
| 1985   | Layout 1             | `8d6c4b8eed34`  |
| 1980   | Layout 1             | `8d6c4b8eed34`  |
| 1969   | Layout 1             | `8d6c4b8eed34`  |
| 1964   | Layout 1             | `8d6c4b8eed34`  |
| 1958   | Layout 1             | `8d6c4b8eed34`  |
| 1950   | Layout 1             | `8d6c4b8eed34`  |
| 1945   | Layout 1             | `8d6c4b8eed34`  |
| 1937   | Layout 1             | `8d6c4b8eed34`  |
| 1933   | Layout 1             | `8d6c4b8eed34`  |
| 1927   | Layout 1             | `8d6c4b8eed34`  |
| 1921   | Layout 1             | `8d6c4b8eed34`  |
| 1914   | Layout 1             | `8d6c4b8eed34`  |
| 1908   | Layout 1             | `8d6c4b8eed34`  |
| 1897   | Layout 1             | `8d6c4b8eed34`  |
| 1892   | Layout 1             | `8d6c4b8eed34`  |
| 1886   | Layout 1             | `8d6c4b8eed34`  |
| 1881   | Layout 1             | `8d6c4b8eed34`  |
| 1871   | Layout 1             | `8d6c4b8eed34`  |
| 1866   | Layout 1             | `8d6c4b8eed34`  |
| 1862   | Layout 1             | `8d6c4b8eed34`  |
| 1854   | Layout 1             | `8d6c4b8eed34`  |
| 1846   | Layout 1             | `8d6c4b8eed34`  |
| 1838   | Layout 1             | `8d6c4b8eed34`  |
| 1832   | Layout 1             | `8d6c4b8eed34`  |
| 1826   | Layout 1             | `8d6c4b8eed34`  |
| 1822   | Layout 1             | `8d6c4b8eed34`  |
| 1818   | Layout 1             | `8d6c4b8eed34`  |
| 1804   | Layout 1             | `8d6c4b8eed34`  |
| 1794   | Layout 1             | `8d6c4b8eed34`  |
| 1790   | Layout 1             | `8d6c4b8eed34`  |
| 1784   | Layout 1             | `8d6c4b8eed34`  |
| 1774   | Layout 1             | `8d6c4b8eed34`  |
| 1771   | Layout 1             | `8d6c4b8eed34`  |
| 1762   | Layout 1             | `8d6c4b8eed34`  |
| 1759   | Layout 1             | `8d6c4b8eed34`  |
| 1754   | Layout 1             | `8d6c4b8eed34`  |
| 1749   | Layout 1             | `8d6c4b8eed34`  |
| 1743   | Layout 1             | `8d6c4b8eed34`  |
| 1737   | Layout 1             | `8d6c4b8eed34`  |
| 1731   | Layout 1             | `8d6c4b8eed34`  |
| 1725   | Layout 1             | `8d6c4b8eed34`  |
| 1717   | Layout 1             | `8d6c4b8eed34`  |
| 1710   | No documented layout | `8d6c4b8eed34`  |
| 1704   | No documented layout | `8d6c4b8eed34`  |
| 1698   | No documented layout | `8d6c4b8eed34`  |
| 1690   | No documented layout | `8d6c4b8eed34`  |
| 1685   | No documented layout | `8d6c4b8eed34`  |
| 1680   | No documented layout | `8d6c4b8eed34`  |
| 1674   | No documented layout | `8d6c4b8eed34`  |
| 1668   | No documented layout | `8d6c4b8eed34`  |
| 1659   | No documented layout | `8d6c4b8eed34`  |
| 1649   | No documented layout | `8d6c4b8eed34`  |
| 1642   | No documented layout | `8d6c4b8eed34`  |
| 1636   | No documented layout | `8d6c4b8eed34`  |
| 1628   | No documented layout | `8d6c4b8eed34`  |
| 1622   | No documented layout | `8d6c4b8eed34`  |
| 1614   | No documented layout | `8d6c4b8eed34`  |
| 1608   | No documented layout | `8d6c4b8eed34`  |
| 1602   | No documented layout | `8d6c4b8eed34`  |
| 1598   | No documented layout | `8d6c4b8eed34`  |
| 1594   | No documented layout | `8d6c4b8eed34`  |
| 1590   | No documented layout | `8d6c4b8eed34`  |
| 1587   | No documented layout | `8d6c4b8eed34`  |
| 1584   | No documented layout | `8d6c4b8eed34`  |
| 1579   | No documented layout | `8d6c4b8eed34`  |
| 1572   | No documented layout | `8d6c4b8eed34`  |
| 1565   | No documented layout | `8d6c4b8eed34`  |
| 1559   | No documented layout | `8d6c4b8eed34`  |
| 1554   | No documented layout | `8d6c4b8eed34`  |
| 1547   | No documented layout | `8d6c4b8eed34`  |
| 1537   | No documented layout | `8d6c4b8eed34`  |
| 1529   | No documented layout | `8d6c4b8eed34`  |
| 1524   | No documented layout | `8d6c4b8eed34`  |
| 1519   | No documented layout | `8d6c4b8eed34`  |
| 1509   | No documented layout | `8d6c4b8eed34`  |
| 1506   | No documented layout | `8d6c4b8eed34`  |
| 1504   | No documented layout | `8d6c4b8eed34`  |
| 1500   | No documented layout | `8d6c4b8eed34`  |
| 1493   | No documented layout | `8d6c4b8eed34`  |
| 1489   | No documented layout | `8d6c4b8eed34`  |
| 1485   | No documented layout | `8d6c4b8eed34`  |
| 1481   | No documented layout | `8d6c4b8eed34`  |
| 1474   | No documented layout | `8d6c4b8eed34`  |
| 1466   | No documented layout | `8d6c4b8eed34`  |
| 1462   | No documented layout | `8d6c4b8eed34`  |
| 1459   | No documented layout | `8d6c4b8eed34`  |
| 1453   | No documented layout | `8d6c4b8eed34`  |
| 1450   | No documented layout | `8d6c4b8eed34`  |
| 1445   | No documented layout | `8d6c4b8eed34`  |
| 1439   | No documented layout | `8d6c4b8eed34`  |
| 1433   | No documented layout | `8d6c4b8eed34`  |
| 1430   | No documented layout | `8d6c4b8eed34`  |
| 1426   | No documented layout | `8d6c4b8eed34`  |
| 1421   | No documented layout | `8d6c4b8eed34`  |
| 1417   | No documented layout | `8d6c4b8eed34`  |
| 1416   | No documented layout | `8d6c4b8eed34`  |
| 1409   | No documented layout | `8d6c4b8eed34`  |
| 1405   | No documented layout | `8d6c4b8eed34`  |
| 1401   | No documented layout | `8d6c4b8eed34`  |
| 1396   | No documented layout | `8d6c4b8eed34`  |
| 1391   | No documented layout | `8d6c4b8eed34`  |
| 1390   | No documented layout | `8d6c4b8eed34`  |
| 1386   | No documented layout | `8d6c4b8eed34`  |
| 1381   | No documented layout | `8d6c4b8eed34`  |
| 1379   | No documented layout | `8d6c4b8eed34`  |
| 1372   | No documented layout | `8d6c4b8eed34`  |
| 1366   | No documented layout | `8d6c4b8eed34`  |
| 1364   | No documented layout | `8d6c4b8eed34`  |
| 1363   | No documented layout | `8d6c4b8eed34`  |
| 1360   | No documented layout | `8d6c4b8eed34`  |
| 1358   | No documented layout | `8d6c4b8eed34`  |
| 1355   | No documented layout | `8d6c4b8eed34`  |
| 1351   | No documented layout | `8d6c4b8eed34`  |
| 1348   | No documented layout | `8d6c4b8eed34`  |
| 1346   | No documented layout | `8d6c4b8eed34`  |
| 1341   | No documented layout | `8d6c4b8eed34`  |
| 1340   | No documented layout | `8d6c4b8eed34`  |
| 1338   | No documented layout | `8d6c4b8eed34`  |
| 1335   | No documented layout | `8d6c4b8eed34`  |
| 1333   | No documented layout | `8d6c4b8eed34`  |
| 1329   | No documented layout | `8d6c4b8eed34`  |
| 1327   | No documented layout | `8d6c4b8eed34`  |
| 1324   | No documented layout | `8d6c4b8eed34`  |
| 1321   | No documented layout | `8d6c4b8eed34`  |
| 1319   | No documented layout | `8d6c4b8eed34`  |
| 1318   | No documented layout | `8d6c4b8eed34`  |
| 1316   | No documented layout | `8d6c4b8eed34`  |
| 1313   | No documented layout | `8d6c4b8eed34`  |
| 1311   | No documented layout | `8d6c4b8eed34`  |
| 1309   | No documented layout | `8d6c4b8eed34`  |
| 1304   | No documented layout | `8d6c4b8eed34`  |
| 1292   | No documented layout | `8d6c4b8eed34`  |
| 1286   | No documented layout | `8d6c4b8eed34`  |
| 1280   | No documented layout | `8d6c4b8eed34`  |
| 1276   | No documented layout | `8d6c4b8eed34`  |
| 1267   | No documented layout | `8d6c4b8eed34`  |
| 1261   | No documented layout | `8d6c4b8eed34`  |
| 1256   | No documented layout | `8d6c4b8eed34`  |
| 1250   | No documented layout | `8d6c4b8eed34`  |
| 1246   | No documented layout | `8d6c4b8eed34`  |
| 1239   | No documented layout | `8d6c4b8eed34`  |
| 1230   | No documented layout | `8d6c4b8eed34`  |
| 1226   | No documented layout | `8d6c4b8eed34`  |
| 1220   | No documented layout | `8d6c4b8eed34`  |
| 1217   | No file              | `8d6c4b8eed34`  |
| 1211   | No file              | `8d6c4b8eed34`  |
| 1210   | No file              | `8d6c4b8eed34`  |
| 1208   | No file              | `8d6c4b8eed34`  |
| 1203   | No file              | `8d6c4b8eed34`  |
| 1197   | No file              | `8d6c4b8eed34`  |
| 1194   | No file              | `8d6c4b8eed34`  |
| 1192   | No file              | `8d6c4b8eed34`  |
| 1187   | No file              | `8d6c4b8eed34`  |
| 1183   | No file              | `8d6c4b8eed34`  |
| 1177   | No file              | `8d6c4b8eed34`  |
| 1173   | No file              | `8d6c4b8eed34`  |
| 1167   | No file              | `8d6c4b8eed34`  |
| 1164   | No file              | `8d6c4b8eed34`  |
| 1156   | No file              | `8d6c4b8eed34`  |
| 1149   | No file              | `8d6c4b8eed34`  |
| 1144   | No file              | `8d6c4b8eed34`  |
| 1137   | No file              | `8d6c4b8eed34`  |
| 1132   | No file              | `8d6c4b8eed34`  |
| 1127   | No file              | `8d6c4b8eed34`  |
| 1122   | No file              | `8d6c4b8eed34`  |
| 1118   | No file              | `8d6c4b8eed34`  |
| 1114   | No file              | `8d6c4b8eed34`  |
| 1109   | No file              | `8d6c4b8eed34`  |
| 1102   | No file              | `8d6c4b8eed34`  |
| 1096   | No file              | `8d6c4b8eed34`  |
| 1088   | No file              | `8d6c4b8eed34`  |
| 1081   | No file              | `8d6c4b8eed34`  |
| 1076   | No file              | `8d6c4b8eed34`  |
| 1069   | No file              | `8d6c4b8eed34`  |
| 1064   | No file              | `8d6c4b8eed34`  |
| 1058   | No file              | `8d6c4b8eed34`  |
| 1051   | No file              | `8d6c4b8eed34`  |
| 1044   | No file              | `8d6c4b8eed34`  |
| 1036   | No file              | `8d6c4b8eed34`  |
| 1026   | No file              | `8d6c4b8eed34`  |
| 1016   | No file              | `8d6c4b8eed34`  |
| 1009   | No file              | `8d6c4b8eed34`  |
| 1005   | No file              | `8d6c4b8eed34`  |
| 1000   | No file              | `8d6c4b8eed34`  |
| 998    | No file              | `8d6c4b8eed34`  |
| 990    | No file              | `8d6c4b8eed34`  |
| 979    | No file              | `8d6c4b8eed34`  |
| 972    | No file              | `8d6c4b8eed34`  |
| 963    | No file              | `8d6c4b8eed34`  |
| 955    | No file              | `8d6c4b8eed34`  |
| 946    | No file              | `8d6c4b8eed34`  |
| 938    | No file              | `8d6c4b8eed34`  |
| 927    | No file              | `8d6c4b8eed34`  |
| 911    | No file              | `8d6c4b8eed34`  |
| 904    | No file              | `8d6c4b8eed34`  |
| 899    | No file              | `8d6c4b8eed34`  |
| 894    | No file              | `8d6c4b8eed34`  |
| 885    | No file              | `8d6c4b8eed34`  |
| 879    | No file              | `8d6c4b8eed34`  |
| 872    | No file              | `8d6c4b8eed34`  |
| 864    | No file              | `8d6c4b8eed34`  |
| 855    | No file              | `8d6c4b8eed34`  |
| 853    | No file              | `8d6c4b8eed34`  |
| 845    | No file              | `8d6c4b8eed34`  |
| 837    | No file              | `8d6c4b8eed34`  |
| 829    | No file              | `8d6c4b8eed34`  |
| 822    | No file              | `8d6c4b8eed34`  |
| 814    | No file              | `8d6c4b8eed34`  |
| 805    | No file              | `8d6c4b8eed34`  |
| 794    | No file              | `8d6c4b8eed34`  |
| 787    | No file              | `8d6c4b8eed34`  |
| 780    | No file              | `8d6c4b8eed34`  |
| 771    | No file              | `8d6c4b8eed34`  |
| 760    | No file              | `8d6c4b8eed34`  |
| 748    | No file              | `8d6c4b8eed34`  |
| 741    | No file              | `8d6c4b8eed34`  |
| 736    | No file              | `8d6c4b8eed34`  |
| 731    | No file              | `8d6c4b8eed34`  |
| 723    | No file              | `8d6c4b8eed34`  |
| 711    | No file              | `8d6c4b8eed34`  |
| 707    | No file              | `8d6c4b8eed34`  |
| 697    | No file              | `8d6c4b8eed34`  |
| 689    | No file              | `8d6c4b8eed34`  |
| 683    | No file              | `8d6c4b8eed34`  |
| 678    | No file              | `8d6c4b8eed34`  |
| 670    | No file              | `8d6c4b8eed34`  |
| 661    | No file              | `8d6c4b8eed34`  |
| 656    | No file              | `8d6c4b8eed34`  |
| 652    | No file              | `8d6c4b8eed34`  |
| 643    | No file              | `8d6c4b8eed34`  |
| 637    | No file              | `8d6c4b8eed34`  |
| 630    | No file              | `8d6c4b8eed34`  |
| 627    | No file              | `8d6c4b8eed34`  |
| 621    | No file              | `8d6c4b8eed34`  |
| 617    | No file              | `8d6c4b8eed34`  |
| 615    | No file              | `8d6c4b8eed34`  |
| 606    | No file              | `8d6c4b8eed34`  |
| 599    | No file              | `8d6c4b8eed34`  |
| 592    | No file              | `8d6c4b8eed34`  |
| 586    | No file              | `8d6c4b8eed34`  |
| 577    | No file              | `8d6c4b8eed34`  |
| 569    | No file              | `8d6c4b8eed34`  |
| 561    | No file              | `8d6c4b8eed34`  |
| 554    | No file              | `8d6c4b8eed34`  |
| 542    | No file              | `8d6c4b8eed34`  |
| 532    | No file              | `8d6c4b8eed34`  |
| 531    | No file              | `8d6c4b8eed34`  |
| 526    | No file              | `8d6c4b8eed34`  |
| 521    | No file              | `8d6c4b8eed34`  |
| 517    | No file              | `8d6c4b8eed34`  |
| 510    | No file              | `8d6c4b8eed34`  |
| 508    | No file              | `8d6c4b8eed34`  |
| 504    | No file              | `8d6c4b8eed34`  |
| 497    | No file              | `8d6c4b8eed34`  |
| 491    | No file              | `8d6c4b8eed34`  |
| 485    | No file              | `8d6c4b8eed34`  |
| 478    | No file              | `8d6c4b8eed34`  |
| 472    | No file              | `8d6c4b8eed34`  |
| 466    | No file              | `8d6c4b8eed34`  |
| 457    | No file              | `8d6c4b8eed34`  |
| 452    | No file              | `8d6c4b8eed34`  |
| 449    | No file              | `8d6c4b8eed34`  |
| 435    | No file              | `8d6c4b8eed34`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                 |
| --------------------- | -------- | -------------------------------------------------------------------- |
| `questoffset.dbss`    | Optional | `packed_quest_id -> (data_offset, data_size)` of every record, on clients up to 2059; the records can be read without it |
| `allquestlist.bss`    | Optional | Packed quest ID of every record, in record order; not needed to read the file |
| `languagedata_en.loc` | Optional | English quest strings; raw `quest.dbss` stores Korean objective text |
| `questgroup.dbss`     | Optional | Quest chain/group metadata; links group names to child quest IDs     |
| `journalquest.dbss`   | Optional | Adventure-journal books whose pages are quest IDs of this file       |
| `stringtable.bss`     | Optional | GAME sheet key hashes of the Quest Type names (see [Quest Category](#quest-category)) |

All multi-byte values are little-endian.

## Layout 19

Client 3561 widened the character key to a u32. The two dialogs in the Quest
Start are an NPC ID and a dialog index, where Layout 18 packs both into one u32,
and `intimacy_character` of a Reward Entry is a u32. The Quest Head has three
more fields after `limit_time`.

The parser packs an NPC ID and a dialog index into the `detail_dialog.dbss` key
of Layout 18, which LOC type 39 of client 3561 still uses.

Layouts 19 to 4 share one Record. They differ in its Quest Head (the fields
around `packed_quest_id`), its Quest End (after the icons), the Reward Entry
size, and the dialog variants and the period, which newer clients added. Each older
layout lists only the structures that differ from the layout above it, with
notes only where the values say something new.

### File Layout

| Offset  | Type          | Field   | Notes                                                        |
| ------- | ------------- | ------- | ------------------------------------------------------------ |
| `+0x00` | u32           | count   | Number of quest records; `18,523` on client 3537             |
| `+0x04` | Record[count] | records | See Record                                                   |

Records are stored back to back with no offset table and no padding, in the
order of `allquestlist.bss`. A read of every field in order takes `18,523` of
`18,523` records on client 3537 and ends at the last byte of the file. Record
sizes range from `512` to `11,651` bytes there.

### Record (variable: 15 bytes + texts and lists)

Strings are a u64 character count followed by UTF-16LE (`str16`) or ASCII
(`str8`) code units, with no terminator. Counts in the Notes column are from
client 3537 unless they name another client.

| Offset             | Type        | Field       | Notes |
| ------------------ | ----------- | ----------- | ----- |
| `+0x00`            | Quest Start | quest_start | See Quest Start |
| `quest_start+0x00` | Quest Head  | quest_head  | See Quest Head |
| `quest_head+0x00`  | Quest Body  | quest_body  | See Quest Body |
| `quest_body+0x00`  | Quest End   | quest_end   | See Quest End |

### Quest Start (variable: 64 bytes + texts and lists)

| Offset                            | Type                                  | Field                           | Notes |
| --------------------------------- | ------------------------------------- | ------------------------------- | ----- |
| `+0x00`                           | u32                                   | accept_npc_id                   | NPC of the dialog that gives the quest |
| `+0x04` | u16 | accept_dialog_index | The dialog of that NPC |
| `+0x06`                           | u32                                   | complete_npc_id                 | NPC of the dialog that takes the quest |
| `+0x0A` | u16 | complete_dialog_index |  |
| `+0x0C`                           | u32                                   | remove_quest                    | Packed ID of a quest this one removes; `0` in 18,450 records |
| `+0x10`                           | str16                                 | condition_script                | Accept expression, e.g. `getLevel()>30;<or>clearquest(654,4);` |
| `condition_script+0x00`           | str16                                 | action_script                   | Completion expression, e.g. `killmonster(20007,10);`, `meet(npc_id,dialog_index)` |
| `action_script+0x00`              | u32                                   | accept_dialog_condition_count   | |
| `action_script+0x04`              | Text[accept_dialog_condition_count]   | accept_dialog_conditions        | Conditions for the texts of `accept_dialog_texts_kr`, e.g. `checkclass(7);`; see [Dialog Variants](#dialog-variants) |
| `accept_dialog_conditions+0x00`   | u32                                   | progress_dialog_condition_count | |
| `accept_dialog_conditions+0x04`   | Text[progress_dialog_condition_count] | progress_dialog_conditions      | Conditions for the texts of `progress_dialog_texts_kr`, e.g. `checkclass(7);`; see [Dialog Variants](#dialog-variants) |
| `progress_dialog_conditions+0x00` | u32                                   | complete_dialog_condition_count | |
| `progress_dialog_conditions+0x04` | Text[complete_dialog_condition_count] | complete_dialog_conditions      | Conditions for the texts of `complete_dialog_texts_kr`, e.g. `checkclass(7);`; see [Dialog Variants](#dialog-variants) |
| `complete_dialog_conditions+0x00` | u32                                   | period_count                    | `0` or `2` |
| `complete_dialog_conditions+0x04` | i64[period_count]                     | period                          | Unix times in UTC, the first and the last moment the quest can be taken. `0` entries in 18,244 records, `2` in 279 |
| `period+0x00`                     | str16                                 | do_guide                        | Empty in 18,020 records, else a script or `0` |
| `do_guide+0x00`                   | str16                                 | objective_text_kr               | Korean objective text shown in the quest UI; line breaks are stored as `\n` and decoded by the parser |

### Quest Head (variable: 42 bytes + lists)

| Offset             | Type                  | Field                  | Notes |
| ------------------ | --------------------- | ---------------------- | ----- |
| `+0x00`            | u32                   | quest_category         | The quest type; see [Quest Category](#quest-category) |
| `+0x04`            | u32                   | packed_quest_id        | `(quest_id << 16) \| quest_chain_id`; equals `allquestlist[i]` for every record |
| `+0x08`            | u8                    | guide_force            | `1` in 5,926 records |
| `+0x09`            | u8                    | is_main_quest          | `1` in 3,779 records |
| `+0x0A`            | u8                    | guide_auto_erase       | `1` in 18,010 records |
| `+0x0B`            | u8                    | is_hard_core_quest     | `1` in 22 records, all of the chains `5901` and `5911`. See [Field Names](#field-names) |
| `+0x0C`            | u32                   | region_key_count       | `0` in 18,333 records, `1` in 164, `2` in 11, `3` in 15 |
| `+0x10`            | u16[region_key_count] | region_keys            | Region keys, e.g. `1692, 1724, 1755` in `74860` |
| `region_keys+0x00` | u32                   | text_no                | The row of the texts (LOC type `18`) in the split language file `Head_LanguageData_*.dbss`, `0` for none. `0` in every record, see Field Names |
| `region_keys+0x04` | u32                   | repeat_time            | Hours until the quest can be taken again: `24` (1,598), `9999` (627), `22`, `168`, `72`, `1`, `25`; `0` in 16,186 records |
| `region_keys+0x08` | u8                    | repeat_day             | Day of the week the quest resets on; `7` (no day) in 17,792 records, `4` in 731 |
| `region_keys+0x09` | u8                    | is_user_base_quest     | `1` in 9,938 records |
| `region_keys+0x0A` | u8                    | reset_limit_time       | `1` in the 29 records with a `limit_time` |
| `region_keys+0x0B` | u64                   | limit_time             | Time limit in seconds, `120` to `3,600`; `0` in 18,494 records |
| `region_keys+0x13` | u8 | is_remote_quest       | `1` in 43 quests of client 3561, the rows of its [`remotequestlist.bss`](../bss/remotequestlist_bss.md) |
| `region_keys+0x14` | u32 | sequential_quest_key  | Key of the sequence in [`sequentialqueststaticstatusmanager.bss`](../bss/sequentialqueststaticstatusmanager_bss.md) the quest belongs to, `0` for none. Set on 14 quests of client 3561 |
| `region_keys+0x18` | u16 | sequential_quest_order | Place of the quest in that sequence, from `1` up |

### Quest Body (variable: 104 bytes + texts and lists)

| Offset                          | Type                              | Field                      | Notes |
| ------------------------------- | --------------------------------- | -------------------------- | ----- |
| `+0x00`                         | u32                               | base_reward_count          | `0` to `12` |
| `+0x04`                         | Reward Entry[base_reward_count]   | base_rewards               | See Reward Entry |
| `base_rewards+0x00`             | u32                               | select_reward_count        | `0` in 17,157 records, up to `7` in the other 1,366 |
| `base_rewards+0x04`             | Reward Entry[select_reward_count] | select_rewards             | The rewards the player picks one of; all items (`reward_type` `3`) |
| `select_rewards+0x00`           | u32                               | season_reward_count        | `0` in 18,487 records, `1` in 36 |
| `select_rewards+0x04`           | Reward Entry[season_reward_count] | season_rewards             | An item in every filled record; `SeasonReward` on every record of client 1784 |
| `season_rewards+0x00`           | i64                               | reward_sell_price          | Vendor value of the rewards; see [Reward Group Value](#reward-group-value) |
| `season_rewards+0x08`           | u32                               | complete_remove_item_count | |
| `season_rewards+0x0C`           | Item[complete_remove_item_count]  | complete_remove_items      | Items removed on completion, by the column name. One entry in one record. See [Field Names](#field-names) |
| `complete_remove_items+0x00`            | u32                               | position_count             | `0` in 5,592 records |
| `complete_remove_items+0x04`            | Position[position_count]          | positions                  | Where the quest guide points. `0` to `12` entries |
| `positions+0x00`                | str16                             | complete_display_kr        | Korean name of the NPC who takes the quest |
| `complete_display_kr+0x00`      | str16                             | title_kr                   | Korean title |
| `title_kr+0x00`                 | str16                             | description_kr             | Korean description |
| `description_kr+0x00`           | str16                             | complete_dialog_kr         | NPC line when the quest is handed in |
| `complete_dialog_kr+0x00`       | str16                             | accept_dialog_kr           | NPC line when it is accepted |
| `accept_dialog_kr+0x00`         | str16                             | progress_dialog_kr         | NPC line while it runs |
| `progress_dialog_kr+0x00`       | u32                               | accept_dialog_text_count   | |
| `progress_dialog_kr+0x04`       | Text[accept_dialog_text_count]    | accept_dialog_texts_kr     | Shown in place of `accept_dialog_kr` when the condition with the same index holds |
| `accept_dialog_texts_kr+0x00`   | u32                               | progress_dialog_text_count | |
| `accept_dialog_texts_kr+0x04`   | Text[progress_dialog_text_count]  | progress_dialog_texts_kr   | Shown in place of `progress_dialog_kr` when the condition with the same index holds |
| `progress_dialog_texts_kr+0x00` | u32                               | complete_dialog_text_count | |
| `progress_dialog_texts_kr+0x04` | Text[complete_dialog_text_count]  | complete_dialog_texts_kr   | Shown in place of `complete_dialog_kr` when the condition with the same index holds |
| `complete_dialog_texts_kr+0x00` | str8                              | icon_path                  | Quest icon such as `Icon/Quest/Hadum08.dds`; empty in 227 records |
| `icon_path+0x00`                | str8                              | growth_pass_icon_path      | Icon of a Progression Pass quest, e.g. `Icon/Quest/GrowthPass_Cook_20.dds`, in 224 records without an `icon_path` |

### Quest End (15 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u32  | packed_quest_id_echo | Repeats `packed_quest_id` |
| `+0x04` | u32  | quest_region         | Per value `0` to `17`, the record counts equal the values of client 3537's [`totalquestcountregion.bss`](../bss/totalquestcountregion_bss.md); 38 records hold `18`, past the file's 18 values |
| `+0x08` | u32  | accept_push_item     | `0` in 18,224 records; see [Field Names](#field-names) |
| `+0x0C` | u8   | quest_position_type  | How the quest guide picks one of `positions`: `2` in 455 records, `1` in 9. See [Quest Position Type](#quest-position-type) |
| `+0x0D` | u8   | is_escort_quest      | `1` in 50 records |
| `+0x0E` | u8   | is_hide_quest_count  | `1` in 2,441 records |

### Text (variable: 8 bytes + text)

| Offset  | Type  | Field | Notes |
| ------- | ----- | ----- | ----- |
| `+0x00` | str16 | text  | |

### Item (12 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u32  | item_key   | `9260` |
| `+0x04` | i64  | item_count | `1` |

### Position (16 bytes)

The values of one `PositionAndRadius` entry of the client 1784 `Quest_Table`, in
its order.

| Offset  | Type | Field  | Notes |
| ------- | ---- | ------ | ----- |
| `+0x00` | f32  | x      | World position |
| `+0x04` | f32  | y      | |
| `+0x08` | f32  | z      | |
| `+0x0C` | f32  | radius | `700.0` in the first record |

### Reward Entry (180 bytes)

The same entry as in [`guildquest.dbss`](guildquest_dbss.md#reward-entry-180-bytes): the `gc::QuestRewardElement` members of the 2016 client in their order, byte-packed with the `_item` pointer dropped, then the members of the reward types the 2016 enum does not have, among them the Family Stat Union. `reward_type` picks the members that hold the reward; see [Reward Types](#reward-types) for how the later members were placed. Counts from client 3474, base and select rewards together (43,342 entries).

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
| `+0x25` | u32               | intimacy_character   | NPC character key of type `4` (Amity) |
| `+0x29` | i32               | intimacy_value       | Amity points of type `4` |
| `+0x2D` | i32               | mental_card_key      | Knowledge of type `5`, a [`mentalcard.dbss`](mentalcard_dbss.md) card ID (all 1,660); `0` in every other entry |
| `+0x31` | u16               | coupon               | Coupon number of a type `6` reward. `0` on every entry |
| `+0x33` | u8                | exp_grade            | `expgrade()` argument of type `7`; `0` in every other entry |
| `+0x34` | u32               | instance_contents_point | Points of a type `10` reward. `0` on every entry |
| `+0x38` | bytes[49]         | character_stat       | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](#reward-types). `16`, then zeros, on every entry |
| `+0x69` | Family Stat Union | family_stat          | See Family Stat Union |
| `+0x9E` | i32               | bonus_money_rate     | Rate of a type `15` reward, see [Field Names](#field-names). `0` on every entry |
| `+0xA2` | u32               | max_fever_point      | Agris Fever max points of type `17`; `0` in every other entry; see Open Questions |
| `+0xA6` | u32               | add_fever_point      | Agris Fever daily recovery points of type `17`; `0` in every other entry |
| `+0xAA` | u8                | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0. `1` in the entry of `328514` ("Book of Margahan Chapter 5") |
| `+0xAB` | u8                | season_no            | Season of type `18`; `0` in every other entry |
| `+0xAC` | i64               | explore_exp          | Contribution EXP of type `9`; `0` in every other entry; ends the entry |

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

## Layout 18

Layout 18 moved `is_user_base_quest`, `reset_limit_time` and `limit_time` from
the Quest End to the Quest Head. For all 18,239 quests clients 3482 and 3537
share, the three fields and the rest of the Quest End hold the same values.

### Quest Start (variable: 60 bytes + texts and lists)

| Offset                            | Type                                  | Field                           | Notes |
| --------------------------------- | ------------------------------------- | ------------------------------- | ----- |
| `+0x00`                           | u32                                   | accept_dialog_key | |
| `+0x04`                           | u32                                   | complete_dialog_key | |
| `+0x08`                           | u32                                   | remove_quest | |
| `+0x0C`                           | str16                                 | condition_script | |
| `condition_script+0x00`           | str16                                 | action_script | |
| `action_script+0x00`              | u32                                   | accept_dialog_condition_count | |
| `action_script+0x04`              | Text[accept_dialog_condition_count]   | accept_dialog_conditions | |
| `accept_dialog_conditions+0x00`   | u32                                   | progress_dialog_condition_count | |
| `accept_dialog_conditions+0x04`   | Text[progress_dialog_condition_count] | progress_dialog_conditions | |
| `progress_dialog_conditions+0x00` | u32                                   | complete_dialog_condition_count | |
| `progress_dialog_conditions+0x04` | Text[complete_dialog_condition_count] | complete_dialog_conditions | |
| `complete_dialog_conditions+0x00` | u32                                   | period_count | |
| `complete_dialog_conditions+0x04` | i64[period_count]                     | period | |
| `period+0x00`                     | str16                                 | do_guide | |
| `do_guide+0x00`                   | str16                                 | objective_text_kr | |

### Quest Head (variable: 35 bytes + lists)

| Offset             | Type                  | Field                  | Notes |
| ------------------ | --------------------- | ---------------------- | ----- |
| `+0x00`            | u32                   | quest_category | |
| `+0x04`            | u32                   | packed_quest_id | |
| `+0x08`            | u8                    | guide_force | |
| `+0x09`            | u8                    | is_main_quest | |
| `+0x0A`            | u8                    | guide_auto_erase | |
| `+0x0B`            | u8                    | is_hard_core_quest | |
| `+0x0C`            | u32                   | region_key_count | |
| `+0x10`            | u16[region_key_count] | region_keys | |
| `region_keys+0x00` | u32                   | text_no                |       |
| `region_keys+0x04` | u32                   | repeat_time | |
| `region_keys+0x08` | u8                    | repeat_day | |
| `region_keys+0x09` | u8                    | is_user_base_quest | |
| `region_keys+0x0A` | u8                    | reset_limit_time | |
| `region_keys+0x0B` | u64                   | limit_time | |

### Reward Entry (178 bytes)

| Offset  | Type              | Field                | Notes |
| ------- | ----------------- | -------------------- | ----- |
| `+0x00` | u32               | reward_type | |
| `+0x04` | i64               | experience | |
| `+0x0C` | i32               | skill_experience | |
| `+0x10` | i32               | product_experience | |
| `+0x14` | u8                | life_experience_type | |
| `+0x15` | i32               | life_experience | |
| `+0x19` | u32               | item_key | |
| `+0x1D` | i64               | item_count | |
| `+0x25` | u16               | intimacy_character | |
| `+0x27` | i32               | intimacy_value | |
| `+0x2B` | i32               | mental_card_key | |
| `+0x2F` | u16               | coupon | |
| `+0x31` | u8                | exp_grade | |
| `+0x32` | u32               | instance_contents_point | |
| `+0x36` | bytes[49]         | character_stat | |
| `+0x67` | Family Stat Union | family_stat | |
| `+0x9C` | i32               | bonus_money_rate | |
| `+0xA0` | u32               | max_fever_point | |
| `+0xA4` | u32               | add_fever_point | |
| `+0xA8` | u8                | has_add_fever_drop_rate | |
| `+0xA9` | u8                | season_no | |
| `+0xAA` | i64               | explore_exp | |

## Layout 17

`is_user_base_quest`, `reset_limit_time` and `limit_time` sit in the Quest End, and the base rewards start right after `repeat_day`.

### Record (variable: 25 bytes + texts and lists)

| Offset             | Type        | Field       | Notes |
| ------------------ | ----------- | ----------- | ----- |
| `+0x00`            | Quest Start | quest_start | See Quest Start |
| `quest_start+0x00` | Quest Head  | quest_head  | See Quest Head |
| `quest_head+0x00`  | Quest Body  | quest_body  | See Quest Body |
| `quest_body+0x00`  | Quest End   | quest_end   | See Quest End |

### Quest Head (variable: 25 bytes + lists)

| Offset             | Type                  | Field                  | Notes |
| ------------------ | --------------------- | ---------------------- | ----- |
| `+0x00`            | u32                   | quest_category | |
| `+0x04`            | u32                   | packed_quest_id | |
| `+0x08`            | u8                    | guide_force | |
| `+0x09`            | u8                    | is_main_quest | |
| `+0x0A`            | u8                    | guide_auto_erase | |
| `+0x0B`            | u8                    | is_hard_core_quest | |
| `+0x0C`            | u32                   | region_key_count | |
| `+0x10`            | u16[region_key_count] | region_keys | |
| `region_keys+0x00` | u32                   | text_no                |       |
| `region_keys+0x04` | u32                   | repeat_time | |
| `region_keys+0x08` | u8                    | repeat_day | |

### Quest End (25 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u64  | limit_time           | |
| `+0x08` | u32  | packed_quest_id_echo | |
| `+0x0C` | u32  | quest_region         | |
| `+0x10` | u32  | accept_push_item     | |
| `+0x14` | u8   | quest_position_type  | |
| `+0x15` | u8   | is_user_base_quest   | |
| `+0x16` | u8   | is_escort_quest      | |
| `+0x17` | u8   | is_hide_quest_count  | |
| `+0x18` | u8   | reset_limit_time     | |

## Layout 16

`region_key` is one u16 with no count: `0` where Layout 17 has an empty list, else the first value of its list (20,560 of the 20,566 quests clients 3086 and 3095 share hold the same value).

Client 2935 has no quest with a period, so its file reads as Layout 15 too.

### Record (variable: 48 bytes + texts and lists)

| Offset             | Type        | Field       | Notes |
| ------------------ | ----------- | ----------- | ----- |
| `+0x00`            | Quest Start | quest_start | See Quest Start |
| `quest_start+0x00` | Quest Head  | quest_head  | See Quest Head |
| `quest_start+0x17` | Quest Body  | quest_body  | See Quest Body |
| `quest_body+0x00`  | Quest End   | quest_end   | See Quest End |

### Quest Head (23 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | quest_category         | |
| `+0x04` | u32  | packed_quest_id        | |
| `+0x08` | u8   | guide_force            | |
| `+0x09` | u8   | is_main_quest          | |
| `+0x0A` | u8   | guide_auto_erase       | |
| `+0x0B` | u8   | is_hard_core_quest     | |
| `+0x0C` | u16  | region_key             | |
| `+0x0E` | u32  | text_no                |       |
| `+0x12` | u32  | repeat_time            | |
| `+0x16` | u8   | repeat_day             | |

## Layout 15

The period is a list of texts, one per service region, instead of two Unix times. The 12 quests with a period on client 2932 hold the UTC times of its `NAEU` text on client 2942.

### Quest Start (variable: 60 bytes + texts and lists)

| Offset                            | Type                                  | Field                           | Notes |
| --------------------------------- | ------------------------------------- | ------------------------------- | ----- |
| `+0x00`                           | u32                                   | accept_dialog_key               | |
| `+0x04`                           | u32                                   | complete_dialog_key             | |
| `+0x08`                           | u32                                   | remove_quest                    | |
| `+0x0C`                           | str16                                 | condition_script                | |
| `condition_script+0x00`           | str16                                 | action_script                   | |
| `action_script+0x00`              | u32                                   | accept_dialog_condition_count   | |
| `action_script+0x04`              | Text[accept_dialog_condition_count]   | accept_dialog_conditions        | |
| `accept_dialog_conditions+0x00`   | u32                                   | progress_dialog_condition_count | |
| `accept_dialog_conditions+0x04`   | Text[progress_dialog_condition_count] | progress_dialog_conditions      | |
| `progress_dialog_conditions+0x00` | u32                                   | complete_dialog_condition_count | |
| `progress_dialog_conditions+0x04` | Text[complete_dialog_condition_count] | complete_dialog_conditions      | |
| `complete_dialog_conditions+0x00` | u32                                   | period_text_count               | |
| `complete_dialog_conditions+0x04` | Text[period_text_count]               | period_texts                    | |
| `period_texts+0x00`               | str16                                 | do_guide                        | |
| `do_guide+0x00`                   | str16                                 | objective_text_kr               | |

## Layout 14

The Reward Entry is 182 bytes: Layout 18's entry with `battle_pass_point` after `season_no`, which moves `explore_exp` to `+0xAE`. On client 2919 the type `17` and `18` entries fill `+0xA0` to `+0xA9`, the type `9` entries `+0xAE`.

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
| `+0x9C` | i32       | bonus_money_rate        | Rate of a type `15` reward, see [Field Names](#field-names) |
| `+0xA0` | u32       | max_fever_point         | |
| `+0xA4` | u32       | add_fever_point         | |
| `+0xA8` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xA9` | u8        | season_no               | |
| `+0xAA` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xAE` | i64       | explore_exp             | |

## Layout 13

The Record has no period.

### Quest Start (variable: 56 bytes + texts and lists)

| Offset                            | Type                                  | Field                           | Notes |
| --------------------------------- | ------------------------------------- | ------------------------------- | ----- |
| `+0x00`                           | u32                                   | accept_dialog_key               | |
| `+0x04`                           | u32                                   | complete_dialog_key             | |
| `+0x08`                           | u32                                   | remove_quest                    | |
| `+0x0C`                           | str16                                 | condition_script                | |
| `condition_script+0x00`           | str16                                 | action_script                   | |
| `action_script+0x00`              | u32                                   | accept_dialog_condition_count   | |
| `action_script+0x04`              | Text[accept_dialog_condition_count]   | accept_dialog_conditions        | |
| `accept_dialog_conditions+0x00`   | u32                                   | progress_dialog_condition_count | |
| `accept_dialog_conditions+0x04`   | Text[progress_dialog_condition_count] | progress_dialog_conditions      | |
| `progress_dialog_conditions+0x00` | u32                                   | complete_dialog_condition_count | |
| `progress_dialog_conditions+0x04` | Text[complete_dialog_condition_count] | complete_dialog_conditions      | |
| `complete_dialog_conditions+0x00` | str16                                 | do_guide                        | |
| `do_guide+0x00`                   | str16                                 | objective_text_kr               | |

## Layout 12

The Quest Head has no `is_hard_core_quest`.

### Record (variable: 47 bytes + texts and lists)

| Offset             | Type        | Field       | Notes |
| ------------------ | ----------- | ----------- | ----- |
| `+0x00`            | Quest Start | quest_start | See Quest Start |
| `quest_start+0x00` | Quest Head  | quest_head  | See Quest Head |
| `quest_start+0x16` | Quest Body  | quest_body  | See Quest Body |
| `quest_body+0x00`  | Quest End   | quest_end   | See Quest End |

### Quest Head (22 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | quest_category         | |
| `+0x04` | u32  | packed_quest_id        | |
| `+0x08` | u8   | guide_force            | |
| `+0x09` | u8   | is_main_quest          | |
| `+0x0A` | u8   | guide_auto_erase       | |
| `+0x0B` | u16  | region_key             | |
| `+0x0D` | u32  | text_no                |       |
| `+0x11` | u32  | repeat_time            | |
| `+0x15` | u8   | repeat_day             | |

## Layout 11

The Reward Entry is 186 bytes: `family_stat_point` stands before `bonus_money_rate`, which moves the fever and season members 4 bytes later and `explore_exp` to `+0xB2`. On client 2575 the type `17` entries fill `+0xA4` to `+0xAC`, the type `18` entries `+0xAD`, the type `9` entries `+0xB2`.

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

## Layout 10

The Record has no dialog variants: neither the three condition lists nor the three text lists.

### Quest Start (variable: 44 bytes + texts)

| Offset                  | Type  | Field               | Notes |
| ----------------------- | ----- | ------------------- | ----- |
| `+0x00`                 | u32   | accept_dialog_key   | |
| `+0x04`                 | u32   | complete_dialog_key | |
| `+0x08`                 | u32   | remove_quest        | |
| `+0x0C`                 | str16 | condition_script    | |
| `condition_script+0x00` | str16 | action_script       | |
| `action_script+0x00`    | str16 | do_guide            | |
| `do_guide+0x00`         | str16 | objective_text_kr   | |

### Quest Body (variable: 92 bytes + texts and lists)

| Offset                     | Type                              | Field                 | Notes |
| -------------------------- | --------------------------------- | --------------------- | ----- |
| `+0x00`                    | u32                               | base_reward_count     | |
| `+0x04`                    | Reward Entry[base_reward_count]   | base_rewards          | |
| `base_rewards+0x00`        | u32                               | select_reward_count   | |
| `base_rewards+0x04`        | Reward Entry[select_reward_count] | select_rewards        | |
| `select_rewards+0x00`      | u32                               | season_reward_count   | |
| `select_rewards+0x04`      | Reward Entry[season_reward_count] | season_rewards        | |
| `season_rewards+0x00`      | i64                               | reward_sell_price     | |
| `season_rewards+0x08`      | u32                               | complete_remove_item_count | |
| `season_rewards+0x0C`      | Item[complete_remove_item_count]  | complete_remove_items | |
| `complete_remove_items+0x00`       | u32                               | position_count        | |
| `complete_remove_items+0x04`       | Position[position_count]          | positions             | |
| `positions+0x00`           | str16                             | complete_display_kr   | |
| `complete_display_kr+0x00` | str16                             | title_kr              | |
| `title_kr+0x00`            | str16                             | description_kr        | |
| `description_kr+0x00`      | str16                             | complete_dialog_kr    | |
| `complete_dialog_kr+0x00`  | str16                             | accept_dialog_kr      | |
| `accept_dialog_kr+0x00`    | str16                             | progress_dialog_kr    | |
| `progress_dialog_kr+0x00`  | str8                              | icon_path             | |
| `icon_path+0x00`           | str8                              | growth_pass_icon_path | |

## Layout 9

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

## Layout 8

The Quest Head holds `select_type` between `quest_category` and `packed_quest_id`, and `quest_category` counts in `CppEnums.QuestType` (see [Quest Category](#quest-category)): only 3,824 of the 18,179 quests clients 2492 and 2498 share keep its value.

### Record (variable: 51 bytes + texts and lists)

| Offset             | Type        | Field       | Notes |
| ------------------ | ----------- | ----------- | ----- |
| `+0x00`            | Quest Start | quest_start | See Quest Start |
| `quest_start+0x00` | Quest Head  | quest_head  | See Quest Head |
| `quest_start+0x1A` | Quest Body  | quest_body  | See Quest Body |
| `quest_body+0x00`  | Quest End   | quest_end   | See Quest End |

### Quest Head (26 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | quest_category         | |
| `+0x04` | u32  | select_type            | The same value as Layout 1's field for 12,342 of the 12,344 quests clients 1784 and 2063 share |
| `+0x08` | u32  | packed_quest_id        | |
| `+0x0C` | u8   | guide_force            | |
| `+0x0D` | u8   | is_main_quest          | |
| `+0x0E` | u8   | guide_auto_erase       | |
| `+0x0F` | u16  | region_key             | |
| `+0x11` | u32  | text_no                |       |
| `+0x15` | u32  | repeat_time            | |
| `+0x19` | u8   | repeat_day             | |

## Layout 7

`repeat_time` and `repeat_day` sit in the Quest End.

### Record (variable: 51 bytes + texts and lists)

| Offset             | Type        | Field       | Notes |
| ------------------ | ----------- | ----------- | ----- |
| `+0x00`            | Quest Start | quest_start | See Quest Start |
| `quest_start+0x00` | Quest Head  | quest_head  | See Quest Head |
| `quest_start+0x15` | Quest Body  | quest_body  | See Quest Body |
| `quest_body+0x00`  | Quest End   | quest_end   | See Quest End |

### Quest Head (21 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | quest_category         | |
| `+0x04` | u32  | select_type            | |
| `+0x08` | u32  | packed_quest_id        | |
| `+0x0C` | u8   | guide_force            | |
| `+0x0D` | u8   | is_main_quest          | |
| `+0x0E` | u8   | guide_auto_erase       | |
| `+0x0F` | u16  | region_key             | |
| `+0x11` | u32  | text_no                |       |

### Quest End (30 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u64  | limit_time           | |
| `+0x08` | u32  | packed_quest_id_echo | |
| `+0x0C` | u32  | repeat_time          | |
| `+0x10` | u32  | quest_region         | |
| `+0x14` | u32  | accept_push_item     | |
| `+0x18` | u8   | repeat_day           | |
| `+0x19` | u8   | quest_position_type  | |
| `+0x1A` | u8   | is_user_base_quest   | |
| `+0x1B` | u8   | is_escort_quest      | |
| `+0x1C` | u8   | is_hide_quest_count  | |
| `+0x1D` | u8   | reset_limit_time     | |

## Layout 6

The Quest End has no `quest_position_type`.

### Record (variable: 50 bytes + texts and lists)

| Offset             | Type        | Field       | Notes |
| ------------------ | ----------- | ----------- | ----- |
| `+0x00`            | Quest Start | quest_start | See Quest Start |
| `quest_start+0x00` | Quest Head  | quest_head  | See Quest Head |
| `quest_start+0x15` | Quest Body  | quest_body  | See Quest Body |
| `quest_body+0x00`  | Quest End   | quest_end   | See Quest End |

### Quest End (29 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u64  | limit_time           | |
| `+0x08` | u32  | packed_quest_id_echo | |
| `+0x0C` | u32  | repeat_time          | |
| `+0x10` | u32  | quest_region         | |
| `+0x14` | u32  | accept_push_item     | |
| `+0x18` | u8   | repeat_day           | |
| `+0x19` | u8   | is_user_base_quest   | |
| `+0x1A` | u8   | is_escort_quest      | |
| `+0x1B` | u8   | is_hide_quest_count  | |
| `+0x1C` | u8   | reset_limit_time     | |

## Layout 5

The Record holds `not_accept_dialog_kr` before the icons, and the Quest End `expected_price`, `recommend_level` and `is_hidden_ui`.

### Record (variable: 63 bytes + texts and lists)

| Offset             | Type        | Field       | Notes |
| ------------------ | ----------- | ----------- | ----- |
| `+0x00`            | Quest Start | quest_start | See Quest Start |
| `quest_start+0x00` | Quest Head  | quest_head  | See Quest Head |
| `quest_start+0x15` | Quest Body  | quest_body  | See Quest Body |
| `quest_body+0x00`  | Quest End   | quest_end   | See Quest End |

### Quest Body (variable: 100 bytes + texts and lists)

| Offset                      | Type                              | Field                 | Notes |
| --------------------------- | --------------------------------- | --------------------- | ----- |
| `+0x00`                     | u32                               | base_reward_count     | |
| `+0x04`                     | Reward Entry[base_reward_count]   | base_rewards          | See Reward Entry |
| `base_rewards+0x00`         | u32                               | select_reward_count   | |
| `base_rewards+0x04`         | Reward Entry[select_reward_count] | select_rewards        | The rewards the player picks one of; all items (`reward_type` `3`) |
| `select_rewards+0x00`       | u32                               | season_reward_count   | |
| `select_rewards+0x04`       | Reward Entry[season_reward_count] | season_rewards        | An item in every filled record; `SeasonReward` on every record of client 1784 |
| `season_rewards+0x00`       | i64                               | reward_sell_price     | Vendor value of the rewards; see [Reward Group Value](#reward-group-value) |
| `season_rewards+0x08`       | u32                               | complete_remove_item_count | |
| `season_rewards+0x0C`       | Item[complete_remove_item_count]  | complete_remove_items | Items removed on completion, by the column name. One entry in one record. See [Field Names](#field-names) |
| `complete_remove_items+0x00`        | u32                               | position_count        | |
| `complete_remove_items+0x04`        | Position[position_count]          | positions             | Where the quest guide points. `0` to `12` entries |
| `positions+0x00`            | str16                             | complete_display_kr   | |
| `complete_display_kr+0x00`  | str16                             | title_kr              | |
| `title_kr+0x00`             | str16                             | description_kr        | |
| `description_kr+0x00`       | str16                             | complete_dialog_kr    | |
| `complete_dialog_kr+0x00`   | str16                             | accept_dialog_kr      | |
| `accept_dialog_kr+0x00`     | str16                             | progress_dialog_kr    | |
| `progress_dialog_kr+0x00`   | str16                             | not_accept_dialog_kr  | NPC line when it is turned down |
| `not_accept_dialog_kr+0x00` | str8                              | icon_path             | |
| `icon_path+0x00`            | str8                              | growth_pass_icon_path | |

### Quest End (42 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u64  | expected_price       | The same value as Layout 1's field for all 12,344 quests clients 1784 and 2063 share |
| `+0x08` | u64  | limit_time           | |
| `+0x10` | u32  | packed_quest_id_echo | |
| `+0x14` | u32  | repeat_time          | |
| `+0x18` | u32  | recommend_level      | The same value as Layout 1's field for all 12,344 quests clients 1784 and 2063 share |
| `+0x1C` | u32  | quest_region         | |
| `+0x20` | u32  | accept_push_item     | |
| `+0x24` | u8   | repeat_day           | |
| `+0x25` | u8   | is_user_base_quest   | |
| `+0x26` | u8   | is_escort_quest      | |
| `+0x27` | u8   | is_hide_quest_count  | |
| `+0x28` | u8   | is_hidden_ui         | `0` in every record |
| `+0x29` | u8   | reset_limit_time     | |

## Layout 4

The Quest Head holds `guide_force` alone of the guide and main quest flags and no `select_type`; the Quest End holds `is_main_quest`, `guide_auto_erase` and `select_type`.

### Record (variable: 63 bytes + texts and lists)

| Offset             | Type        | Field       | Notes |
| ------------------ | ----------- | ----------- | ----- |
| `+0x00`            | Quest Start | quest_start | See Quest Start |
| `quest_start+0x00` | Quest Head  | quest_head  | See Quest Head |
| `quest_start+0x0F` | Quest Body  | quest_body  | See Quest Body |
| `quest_body+0x00`  | Quest End   | quest_end   | See Quest End |

### Quest Head (15 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | quest_category         | |
| `+0x04` | u32  | packed_quest_id        | |
| `+0x08` | u8   | guide_force            | |
| `+0x09` | u16  | region_key             | |
| `+0x0B` | u32  | text_no                |       |

### Quest End (48 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u64  | expected_price       | |
| `+0x08` | u64  | limit_time           | |
| `+0x10` | u32  | packed_quest_id_echo | |
| `+0x14` | u32  | repeat_time          | |
| `+0x18` | u32  | recommend_level      | |
| `+0x1C` | u32  | quest_region         | |
| `+0x20` | u32  | select_type          | The same value as Layout 1's field for 12,342 of the 12,344 quests clients 1784 and 2063 share |
| `+0x24` | u32  | accept_push_item     | |
| `+0x28` | u8   | repeat_day           | |
| `+0x29` | u8   | is_user_base_quest   | |
| `+0x2A` | u8   | is_escort_quest      | |
| `+0x2B` | u8   | is_hide_quest_count  | |
| `+0x2C` | u8   | guide_auto_erase     | |
| `+0x2D` | u8   | is_hidden_ui         | |
| `+0x2E` | u8   | is_main_quest        | |
| `+0x2F` | u8   | reset_limit_time     | |

## Layout 3

Client 2059 has an order of its own, between Layouts 2 and 4: both icons and the repeat fields come before `packed_quest_id`, and the contents groups of Layout 1 follow it. The Reward Entry is that of Layout 9.

### Record (variable: 211 bytes + texts and lists)

| Offset                       | Type                              | Field                  | Notes |
| ---------------------------- | --------------------------------- | ---------------------- | ----- |
| `+0x00`                      | u32                               | accept_dialog_key      | |
| `+0x04`                      | u32                               | complete_dialog_key    | |
| `+0x08`                      | u32                               | remove_quest           | |
| `+0x0C`                      | str16                             | condition_script       | |
| `condition_script+0x00`      | str16                             | action_script          | |
| `action_script+0x00`         | str16                             | do_guide               | |
| `do_guide+0x00`              | str16                             | objective_text_kr      | |
| `objective_text_kr+0x00`     | str8                              | icon_path              | |
| `icon_path+0x00`             | str8                              | growth_pass_icon_path  | |
| `growth_pass_icon_path+0x00` | u32                               | quest_category         | |
| `growth_pass_icon_path+0x04` | u8                                | is_user_base_quest     | |
| `growth_pass_icon_path+0x05` | u32                               | repeat_time            | |
| `growth_pass_icon_path+0x09` | u8                                | repeat_day             | |
| `growth_pass_icon_path+0x0A` | u32                               | packed_quest_id        | |
| `growth_pass_icon_path+0x0E` | u8                                | guide_force            | |
| `growth_pass_icon_path+0x0F` | u16                               | region_key             | |
| `growth_pass_icon_path+0x11` | u32                               | contents_group_count   | |
| `growth_pass_icon_path+0x15` | u32[contents_group_count]         | contents_group_hashes  | |
| `contents_group_hashes+0x00` | u32                               | text_no                |       |
| `contents_group_hashes+0x04` | u32                               | base_reward_count      | |
| `contents_group_hashes+0x08` | Reward Entry[base_reward_count]   | base_rewards           | |
| `base_rewards+0x00`          | u32                               | select_reward_count    | |
| `base_rewards+0x04`          | Reward Entry[select_reward_count] | select_rewards         | |
| `select_rewards+0x00`        | u32                               | season_reward_count    | |
| `select_rewards+0x04`        | Reward Entry[season_reward_count] | season_rewards         | |
| `season_rewards+0x00`        | i64                               | reward_sell_price      | |
| `season_rewards+0x08`        | u32                               | complete_remove_item_count | |
| `season_rewards+0x0C`        | Item[complete_remove_item_count]  | complete_remove_items  | |
| `complete_remove_items+0x00`         | u32                               | position_count         | |
| `complete_remove_items+0x04`         | Position[position_count]          | positions              | |
| `positions+0x00`             | str16                             | complete_display_kr    | |
| `complete_display_kr+0x00`   | str16                             | title_kr               | |
| `title_kr+0x00`              | str16                             | description_kr         | |
| `description_kr+0x00`        | str16                             | complete_dialog_kr     | |
| `complete_dialog_kr+0x00`    | str16                             | accept_dialog_kr       | |
| `accept_dialog_kr+0x00`      | str16                             | progress_dialog_kr     | |
| `progress_dialog_kr+0x00`    | str16                             | not_accept_dialog_kr   | |
| `not_accept_dialog_kr+0x00`  | u64                               | expected_price         | |
| `not_accept_dialog_kr+0x08`  | u64                               | limit_time             | |
| `not_accept_dialog_kr+0x10`  | u32                               | packed_quest_id_echo   | |
| `not_accept_dialog_kr+0x14`  | u32                               | recommend_level        | |
| `not_accept_dialog_kr+0x18`  | u32                               | quest_region           | |
| `not_accept_dialog_kr+0x1C`  | u32                               | select_type            | |
| `not_accept_dialog_kr+0x20`  | u32                               | accept_push_item       | |
| `not_accept_dialog_kr+0x24`  | u8                                | is_escort_quest        | |
| `not_accept_dialog_kr+0x25`  | u8                                | is_hide_quest_count    | |
| `not_accept_dialog_kr+0x26`  | u8                                | guide_auto_erase       | |
| `not_accept_dialog_kr+0x27`  | u8                                | is_hidden_ui           | |
| `not_accept_dialog_kr+0x28`  | u8                                | is_main_quest          | |
| `not_accept_dialog_kr+0x29`  | u8                                | reset_limit_time       | |

### `questoffset.dbss`

One row per quest, not in record order. The rows cover `quest.dbss` from byte
4 to its end without a gap on clients 1717, 1784, 2000, 2005, 2052 and 2059,
and each equals the start and size the sequential read gives. The parser does
not need the file. Clients from 2063 on do not ship it.

| Offset    | Type              | Field        | Notes |
| --------- | ----------------- | ------------ | ----- |
| `+0x00`   | char[4]           | magic        | `PABR` |
| `+0x04`   | u32               | row_count    | `12,361` on client 1784, the `count` of `quest.dbss` |
| `+0x08`   | Offset Row[row_count] | rows     | See Offset Row |
| `rows+0x00` | u32             | string_count | `0`; the PABR string table is empty |
| `rows+0x04` | u32             | table_start  | Offset of `string_count` |
| `rows+0x08` | u32             | zero         | |

### Offset Row (12 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u32  | packed_quest_id | |
| `+0x04` | u32  | data_offset     | Start of the record in `quest.dbss` |
| `+0x08` | u32  | data_size       | Its length |

## Layout 2

Layout 1 with `complete_remove_items` after `action_script`. No record of clients 2005 and 2052 fills the list.

### Record (variable: 211 bytes + texts and lists)

| Offset                       | Type                                    | Field                            | Notes |
| ---------------------------- | --------------------------------------- | -------------------------------- | ----- |
| `+0x00`                      | u32                                     | accept_dialog_key                | |
| `+0x04`                      | u32                                     | complete_dialog_key              | |
| `+0x08`                      | str16                                   | complete_display_kr              | |
| `complete_display_kr+0x00`   | u32                                     | recommend_level                  | |
| `complete_display_kr+0x04`   | str16                                   | condition_script                 | |
| `condition_script+0x00`      | str16                                   | action_script                    | |
| `action_script+0x00`         | u32                                     | complete_remove_item_count       | |
| `action_script+0x04`         | Item[complete_remove_item_count]        | complete_remove_items            | |
| `complete_remove_items+0x00`         | str16                                   | objective_text_kr                | |
| `objective_text_kr+0x00`     | str16                                   | do_guide                         | |
| `do_guide+0x00`              | u8                                      | is_escort_quest                  | |
| `do_guide+0x01`              | u32                                     | base_reward_count                | |
| `do_guide+0x05`              | Reward Entry[base_reward_count]         | base_rewards                     | |
| `base_rewards+0x00`          | u32                                     | select_reward_count              | |
| `base_rewards+0x04`          | Reward Entry[select_reward_count]       | select_rewards                   | |
| `select_rewards+0x00`        | u32                                     | season_reward_count              | |
| `select_rewards+0x04`        | Reward Entry[season_reward_count]       | season_rewards                   | |
| `season_rewards+0x00`        | i64                                     | reward_sell_price                | |
| `season_rewards+0x08`        | u64                                     | expected_price                   | |
| `season_rewards+0x10`        | u32                                     | accept_push_item                 | |
| `season_rewards+0x14`        | u32                                     | remove_quest                     | |
| `season_rewards+0x18`        | u8                                      | guide_auto_erase                 | |
| `season_rewards+0x19`        | str16                                   | title_kr                         | |
| `title_kr+0x00`              | str16                                   | description_kr                   | |
| `description_kr+0x00`        | u32                                     | position_count                   | |
| `description_kr+0x04`        | Position[position_count]                | positions                        | |
| `positions+0x00`             | str8                                    | icon_path                        | |
| `icon_path+0x00`             | str8                                    | growth_pass_icon_path            | |
| `growth_pass_icon_path+0x00` | u32                                     | adventurer_note_group_count      | |
| `growth_pass_icon_path+0x04` | Link Group[adventurer_note_group_count] | adventurer_notes                 | |
| `adventurer_notes+0x00`      | str16                                   | accept_dialog_kr                 | |
| `accept_dialog_kr+0x00`      | str16                                   | not_accept_dialog_kr             | |
| `not_accept_dialog_kr+0x00`  | str16                                   | complete_dialog_kr               | |
| `complete_dialog_kr+0x00`    | str16                                   | progress_dialog_kr               | |
| `progress_dialog_kr+0x00`    | u32                                     | repeat_time                      | |
| `progress_dialog_kr+0x04`    | u8                                      | repeat_day                       | |
| `progress_dialog_kr+0x05`    | u8                                      | is_user_base_quest               | |
| `progress_dialog_kr+0x06`    | u32                                     | quest_region                     | |
| `progress_dialog_kr+0x0A`    | u32                                     | quest_category                   | |
| `progress_dialog_kr+0x0E`    | u32                                     | select_type                      | |
| `progress_dialog_kr+0x12`    | u32                                     | packed_quest_id                  | |
| `progress_dialog_kr+0x16`    | u8                                      | guide_force                      | |
| `progress_dialog_kr+0x17`    | u16                                     | region_key                       | |
| `progress_dialog_kr+0x19`    | u8                                      | is_hidden_ui                     | |
| `progress_dialog_kr+0x1A`    | u8                                      | is_main_quest                    | |
| `progress_dialog_kr+0x1B`    | u32                                     | contents_group_count             | |
| `progress_dialog_kr+0x1F`    | u32[contents_group_count]               | contents_group_hashes            | |
| `contents_group_hashes+0x00` | u64                                     | limit_time                       | |
| `contents_group_hashes+0x08` | u8                                      | reset_limit_time                 | |
| `contents_group_hashes+0x09` | u32                                     | text_no                          |       |
| `contents_group_hashes+0x0D` | u8                                      | is_hide_quest_count              | |

### Link Group (variable: 5 bytes + links)

| Offset  | Type             | Field                 | Notes |
| ------- | ---------------- | --------------------- | ----- |
| `+0x00` | u8               | service_resource_type | The language the links are for; `7`, `6`, `18` or `2` in the 51 groups. `PA_SERVICE_RESOURCE_TYPE` of the sheet `GrowthPass_Link` |
| `+0x01` | u32              | link_count            | `1` in every group |
| `+0x05` | Link[link_count] | links                 | See Link |

### Link (variable: 16 bytes + text)

| Offset     | Type  | Field  | Notes |
| ---------- | ----- | ------ | ----- |
| `+0x00`    | str8  | url    | An official site Adventurer Notes page, e.g. `https://www.naeu.playblackdesert.com/de-DE/InGame/AdventurerNotes/CommunityDetail?_topicNo=72` |
| `url+0x00` | str16 | author | The page's authors, e.g. `MissFox, Ragrador` |

## Layout 1

The order is that of the record reader in the game code of client 1784. The
record stores `packed_quest_id` once, and a read takes 12,361 of the 12,361
records of client 1784 and ends at the last byte of the file. The first three
records start at `0x00000004`, `0x00000BD1` and `0x000015C6`; records are 569
to 8,615 bytes long.

The Notes name the column of `Quest_Table` in the version 1784 server
datasheets that holds the same value. The sheet has 12,050 of the 12,361
quests, the sheets `GrowthPass_Data` and `Seasonpass_Data` hold the other 211
and 100. "Every record" means all 12,050. Counts in this section are from
client 1784.

### Record (variable: 207 bytes + texts and lists)

| Offset                       | Type                                    | Field                            | Notes |
| ---------------------------- | --------------------------------------- | -------------------------------- | ----- |
| `+0x00`                      | u32                                     | accept_dialog_key                | |
| `+0x04`                      | u32                                     | complete_dialog_key              | |
| `+0x08`                      | str16                                   | complete_display_kr              | Korean NPC name, e.g. `푸가르` in record 0; `CompleteDisplay` in 11,731 records |
| `complete_display_kr+0x00`   | u32                                     | recommend_level                  | `0` in 10,838 records; `RecommendLevel` on every record |
| `complete_display_kr+0x04`   | str16                                   | condition_script                 | `AcceptConditions` in 11,952 records |
| `condition_script+0x00`      | str16                                   | action_script                    | `CompleteCondition` in 11,670 records |
| `action_script+0x00`         | str16                                   | objective_text_kr                | `CompleteConditionText` in 9,668 records |
| `objective_text_kr+0x00`     | str16                                   | do_guide                         | Empty in 12,004 records, a script in the others, e.g. `getLifeLevel(4)>20;clearquest(1200,130);`; `DoGuide` on every record |
| `do_guide+0x00`              | u8                                      | is_escort_quest                  | `1` in 52 records; `IsEscortQuest` on every record |
| `do_guide+0x01`              | u32                                     | base_reward_count                | `0` to `10` |
| `do_guide+0x05`              | Reward Entry[base_reward_count]         | base_rewards                     | See Reward Entry |
| `base_rewards+0x00`          | u32                                     | select_reward_count              | |
| `base_rewards+0x04`          | Reward Entry[select_reward_count]       | select_rewards                   | The rewards the player picks one of; all items (`reward_type` `3`) |
| `select_rewards+0x00`        | u32                                     | season_reward_count              | `0` in 12,334 records, `1` in 27 |
| `select_rewards+0x04`        | Reward Entry[season_reward_count]       | season_rewards                   | An item in every filled record; `SeasonReward` on every record of client 1784 |
| `season_rewards+0x00`        | i64                                     | reward_sell_price                | Vendor value of the rewards; see [Reward Group Value](#reward-group-value) |
| `season_rewards+0x08`        | u64                                     | expected_price                   | `3000` in 3,911 records, `2000` in 3,540; `ExpectedPrice` on every record |
| `season_rewards+0x10`        | u32                                     | accept_push_item                 | `0` in 12,090 records; `AcceptPushItem` on every record |
| `season_rewards+0x14`        | u32                                     | remove_quest                     | `0` in 12,300 records; the other 61 are the 61 filled `RemoveQuest` cells (`1001,56` is quest 56 of chain 1001) |
| `season_rewards+0x18`        | u8                                      | guide_auto_erase                 | `1` in 12,038 records; `GuideAutoErase` on every record |
| `season_rewards+0x19`        | str16                                   | title_kr                         | `Title` on every record |
| `title_kr+0x00`              | str16                                   | description_kr                   | `Desc` on every record |
| `description_kr+0x00`        | u32                                     | position_count                   | |
| `description_kr+0x04`        | Position[position_count]                | positions                        | Where the quest guide points. `0` to `12` entries |
| `positions+0x00`             | str8                                    | icon_path                        | Empty in 214 records; `QuestIcon` on every record |
| `icon_path+0x00`             | str8                                    | growth_pass_icon_path            | In 211 records, e.g. `Icon/Quest/GrowthPass_Gather_20.dds`; the `QuestIcon_GrowthPass` column of the sheet `GrowthPass_Data` on all 211 |
| `growth_pass_icon_path+0x00` | u32                                     | adventurer_note_group_count      | |
| `growth_pass_icon_path+0x04` | Link Group[adventurer_note_group_count] | adventurer_notes                 | See Link Group; `0` in 12,335 records |
| `adventurer_notes+0x00`      | str16                                   | accept_dialog_kr                 | `AcceptDialog` on every record |
| `accept_dialog_kr+0x00`      | str16                                   | not_accept_dialog_kr             | `NotAcceptDialog` on every record; filled in 9 |
| `not_accept_dialog_kr+0x00`  | str16                                   | complete_dialog_kr               | `CompleteDialog` on every record |
| `complete_dialog_kr+0x00`    | str16                                   | progress_dialog_kr               | `ProgressDialog` on every record |
| `progress_dialog_kr+0x00`    | u32                                     | repeat_time                      | `RepeatTime` in 12,037 records |
| `progress_dialog_kr+0x04`    | u8                                      | repeat_day                       | `7` in 12,228 records, `4` in 133; `RepeatDay`, `7` for an empty cell |
| `progress_dialog_kr+0x05`    | u8                                      | is_user_base_quest               | `isUserBaseQuest` on every record |
| `progress_dialog_kr+0x06`    | u32                                     | quest_region                     | `0` in 6,706 records. Per value, the record counts equal the values of that client's [`totalquestcountregion.bss`](../bss/totalquestcountregion_bss.md). `Region` on every record |
| `progress_dialog_kr+0x0A`    | u32                                     | quest_category                   | Per value, the record counts equal the values of that client's `totalquestcounttype.bss`. `QuestType` on every record. Numbered as `CppEnums.QuestType`; see [Quest Category](#quest-category) |
| `progress_dialog_kr+0x0E`    | u32                                     | select_type                      | `0` in 7,702 records; `SelectType` on every record |
| `progress_dialog_kr+0x12`    | u32                                     | packed_quest_id                  | Equals `allquestlist[i]` for every record |
| `progress_dialog_kr+0x16`    | u8                                      | guide_force                      | `GuideForce` in 11,874 records |
| `progress_dialog_kr+0x17`    | u16                                     | region_key                       | `0` in 12,247 records; the first key of `RegionKey` on every record |
| `progress_dialog_kr+0x19`    | u8                                      | is_hidden_ui                     | `0` in every record; `IsHiddenUI`, read from its place in the game code of client 1784 |
| `progress_dialog_kr+0x1A`    | u8                                      | is_main_quest                    | `1` in 2,657 records, the rows whose `IsMainQuest` cell is filled |
| `progress_dialog_kr+0x1B`    | u32                                     | contents_group_count             | |
| `progress_dialog_kr+0x1F`    | u32[contents_group_count]               | contents_group_hashes            | Each value is the key hash of a contents group key's decimal text, as in [`characterstatic.dbss`](characterstatic_dbss.md). `ContentsGroupKey` on every record of client 1784 |
| `contents_group_hashes+0x00` | u64                                     | limit_time                       | `0` in 12,333 records; `LimitTime` times 60 on every record |
| `contents_group_hashes+0x08` | u8                                      | reset_limit_time                 | `1` in 28 records; `ResetLimitTime` on every record |
| `contents_group_hashes+0x09` | u32                                     | text_no                          | `0` in every record |
| `contents_group_hashes+0x0D` | u8                                      | is_hide_quest_count              | `1` in 787 records; `isHideQuestCount` on every record |

### Reward Entry (188 bytes)

The [`guildquest.dbss`](guildquest_dbss.md#reward-entry-188-bytes) Layout 1
entry. Members `+0x00` to `+0x9B` are those of the 178-byte entry; the 10
extra bytes lie after the Family Stat Union: `family_stat_point`,
`bonus_money_rate` and `edan_pass_open` take 10 bytes in place of the 4 of
`bonus_money_rate` alone, which moves `max_fever_point`, `add_fever_point`,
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

The later types are not in the 2016 enum, and the 2016 `gc::QuestRewardElement` ends at `_intimacyValue`. Their script calls in the table are those of the `Quest_Table` `BaseReward` and `SelectReward` columns of the version 1784 server datasheets: there, on the 12,013 records whose `BaseReward` lists as many calls as the file has base entries and the 12,050 whose `SelectReward` does the same for the select entries, each entry type pairs with one call name, and the item, EXP, Skill EXP, Life EXP and Amity members equal the call arguments in every entry but 39 items. The exception is type `12`: 159 of its 171 entries pair with an `item` call, where the sheet lists an item in place of the Family stat the client file holds (`328511`: HP in the file, `item(17854,0,1)` in the sheet). Entries from client 3474, base and select rewards together:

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

The three reward lists (base, select and season rewards) end with an i64, called `reward_sell_price` here and in [`challenge.dbss`](challenge_dbss.md), [`guildquest.dbss`](guildquest_dbss.md) and [`growthpasscategory.dbss`](growthpasscategory_dbss.md). It is what a vendor pays for the reward items:

```
sum over the base rewards of item_count * sell_price
+ sum over the select rewards of item_count * sell_price / number of select rewards, rounded down
```

`sell_price` is the field of [`itemenchant.dbss`](itemenchant_dbss.md) in the same client. An enchanted reward counts with the price of the unenchanted item, so the enchant level in the top byte of `item_key` is dropped first. Rewards that are no item count as 0. In the 2016 `gc::QuestRewardGroup` the i64 in this place is `_expectedPrice`. The sheet column `ExpectedPrice` is another field.

The first two lists are the sheet's `BaseReward` and `SelectReward`. The third is `SeasonReward`, read by the same function in the game code of client 1784.

## Quest Category

`quest_category` is the quest type, `__eQuestType` of the client Lua: on client 3474 the per-category record counts below equal, value for value, the 20 totals of [`totalquestcounttype.bss`](../bss/totalquestcountregion_bss.md#quest-types), whose value N is quest type N. The enum names follow the `__eQuestType_*` order of `panel_window_quest_all.luac`, and the quest window names are the English LOC of its `_typeString` keys (none for the three Olvia Academy types). Counts from client 3474:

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

Layouts 8 to 1 (clients up to 2492) number the quest type in `CppEnums.QuestType`; see [Quest Types Before Client 2498](../bss/totalquestcountregion_bss.md#quest-types-before-client-2498).

## Quest Position Type

[`panel_widget_checkedquest.luac`](../lua/panel_widget_checkedquest_luac.md)
reads `quest_position_type` with `getQuestPositionType()` when the player starts
the guide of a quest that has as many `positions` as conditions. It then picks
one of the positions whose condition is not met yet:

| Enum                           | Position the guide leads to                       |
| ------------------------------ | ------------------------------------------------- |
| `__eQuestPositionType_Random`  | A random one                                      |
| `__eQuestPositionType_InOrder` | The first one, then the next with every new start |
| `__eQuestPositionType_Unlock`  | Always the first one                              |

The scripts name no number for the three. On client 3561 the field is `0` in
18,197 records, `1` in 9 and `2` in 457. 451 of the 457 have as many conditions
as positions.

## Dialog Variants

From client 2575 on a quest can hold other texts for its NPC lines. Entry i of
`accept_dialog_conditions` is a condition such as `checkclass(7);` or
`clearquest(9303,217);`, and entry i of `accept_dialog_texts_kr` the text for
it. The progress and complete lists pair up the same way. Each pair has the
same number of entries in every record of client 3537, where 145 quests use
them.

Which list belongs to which line is read from the texts of client 3537: 107 of
the 110 texts of the first list are closest to the quest's `accept_dialog_kr`,
and 94 of the 97 of the third to its `complete_dialog_kr`. The second list is
the one left, and the weakest: 19 of its 31 texts are closest to
`progress_dialog_kr`, 11 to `accept_dialog_kr`.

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

The names come from the columns of `Quest_Table` in the version 1784 server
datasheets (Notes of Layout 1). Layouts 2 to 18 keep the values. Of the
quests a client shares with client 1784, this many hold the same value:

| Field                 | Client 2063 (12,344 shared) | Client 3537 (10,085 shared) |
| --------------------- | --------------------------- | --------------------------- |
| `remove_quest`        | 12,344 | 10,080 |
| `do_guide`            | 12,344 | 10,073 |
| `guide_force`         | 12,344 | 9,861  |
| `is_main_quest`       | 12,344 | 9,939  |
| `guide_auto_erase`    | 12,344 | 10,085 |
| `region_key`, or the first of `region_keys` | 12,341 | 10,072 |
| `repeat_time`         | 12,341 | 9,974  |
| `repeat_day`          | 12,341 | 10,038 |
| `is_user_base_quest`  | 12,344 | 9,994  |
| `limit_time`          | 12,341 | 10,073 |
| `reset_limit_time`    | 12,344 | 10,085 |
| `accept_push_item`    | 12,340 | 10,074 |
| `is_escort_quest`     | 12,344 | 10,085 |
| `is_hide_quest_count` | 12,343 | 10,084 |

`is_hidden_ui` is `0` in every record, so on Layouts 3 to 5 only its place next
to `is_main_quest` and `reset_limit_time` names it.

That sheet does not name these fields:

- `complete_remove_items` is the column `CompleteRemoveItem` of the quest sheet
  in the server sheets of about client 2052 (November 2022). The sheet of client
  1784 does not have it. It stands right after `SeasonReward`, as the list does
  in the file, and a filled cell is a list of items with a count
  (`item(766042,0,1);item(733811,19,1);`). The list came with client 2005. On
  client 3561 one quest fills it: `134517` holds item `9260` with count `1`, and
  its `action_script` starts with `gatheritem(9260,0,1);`.
- `is_hard_core_quest` came with client 2794, the first whose Lua loads
  `Panel_Widget_Quest_HardCore`. 17 of the 22 quests with `1` test
  `gethardcorerankpoint()` in `condition_script`. On a hardcore channel
  [`radar.luac`](../lua/radar_luac.md) shows the icons of quests with
  `isHardCoreQuest()` only.
- `quest_position_type` came with client 2352, the first whose Lua calls
  `getQuestPositionType()`. See [Quest Position Type](#quest-position-type).
- `is_remote_quest` is `1` on the 43 quests of `remotequestlist.bss` and on no
  other (client 3561).
  [`panel_dialog_simple_all_2.luac`](../lua/panel_dialog_simple_all_2_luac.md)
  reads it with `isRemoteQuest()`.
- `sequential_quest_key` and `sequential_quest_order` name the quests of the
  three sequences in `sequentialqueststaticstatusmanager.bss`: every sequence
  counts from `1` up to the `quest_count` of its row (client 3561).
- `bonus_money_rate` is the member the 182-byte Reward Entry of client 2583 kept
  of the two i32 `family_stat_point` and `bonus_money_rate`. Both are `0` in
  every entry, so the client Lua decides it: up to client 2575 the quest windows
  name a reward `__eRewardFamilyStatPoint`, and client 2583 dropped that reward
  type from every script together with the Family skill window. That
  `edan_pass_open` went on client 2553 and `battle_pass_point` on client 2923 is
  read from the sizes, since these are `0` everywhere too.

Earlier versions of this doc called them `unknown_items`, `unknown_q07`,
`unknown_end_0c`, `unknown_limit_time_08`, `unknown_limit_time_09` with
`unknown_limit_time_0b` (split at another byte) and `unknown_9c`.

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
- The preview is a lazy handler: opening the file walks it once for the record starts (0.2 to 0.3 s), and each page parses only its own rows.
- The parser reads every field in order and keeps the first layout whose records end at the last byte of the file and hold the same ID in `packed_quest_id` and `packed_quest_id_echo`. It tries the layout of the known client first. Each client of the Versions table reads by one layout, except client 2935 (Layouts 16 and 15).
- The Icon column and the `QUEST_ICON` lookup index use `icon_path`, else `growth_pass_icon_path`. No record of client 3537 holds both, and three hold neither: `69183`, `69175` and `8456145`.
- The Quest Type column names `quest_category` with the quest window's label for that type (GAME sheet key via `stringtable.bss` and LOC type 37), else the enum name (the three Olvia Academy types), else nothing for a value past `19`. The names follow the client 3474 enum; the handler names Layout 18 to 9 records by it, and Layout 8 to 1 records by `CppEnums.QuestType` (see [Quest Category](#quest-category)).
- The Period column shows `period` as UTC dates. On Layouts 15 and 14 it shows the first entry of `period_texts` as stored, with its region, and the other regions on hover.
- The Family Stat column lists the non-`16` unions of the base reward entries. On client 3474 that is 104 entries: the 98 real Family stats plus six entries of Family stat type `12` or `13` in the chain `1627` test quests, shown by type number only.
- The Rewards and Selectable Rewards columns show `base_rewards` and `select_rewards` the way `panel_widget_questrewarditem.luac` names them, with the `GAME` sheet texts of its keys: `LUA_QUESTREWARD_SIMPLE_TOOLTIP_EXP`, `_SKILLEXP`, `_PRODUCTEXP` (with the life skill) and `_INTIMACY` (after the NPC name), items with their icon, name and count, a knowledge reward as `LUA_REWARDITEM_KNOWLEDGE` with the card's LOC type 34 name (`[Knowledge] Pet - Dog`), `LUA_QUESTREWARD_EXPLOREEXP` with `explore_exp`, `LUA_ACHIEVEMENT_REWARD_TYPE_MAXFEVERPOINT` or, without max points, `_ADDFEVERPOINT` for type `17`, and the labels `LUA_QUESTREWARD_SIMPLE_TOOLTIP_EXP_GRADE` ("Combat EXP"), `_SKILLEXP_GRADE` and `_COMPLETE_SEASON` alone, as the widget shows them; `exp_grade` and `season_no` stay on the record. A type `17` entry with neither fever member set and the Family stat type `12` have no text; the Family Stat column covers type `12`. The entry is read in `_common/quest/reward_entry.py`, shared with `guildquest.dbss`, and its text in `_common/quest/reward_text.py`.
- `accept_dialog_key` and `complete_dialog_key` equal `dialog_index << 16 | npc_id` of the quest's `acceptquest.bss` and `completequest.bss` rows in all 19,267 quests of client 3464; those two files index the same values grouped by NPC. The two are equal in 11,519 quests. Quest `795132` (record 1 on client 3474) holds `65536` (`0x10000`): no NPC, dialog index `1`.
- 27 of 18,991 quests on client 3474 have no LOC type 18 title. The Title column shows `title_kr` for them.
- Scripts use semicolon-separated calls and comparisons, `!` negation and markers such as `<or>`: `getLevel()>30`, `clearquest(group,id)`, `killmonster(id,count)`, `gatheritem(item_id,?,count)`, `meet(npc_id,dialog_index)`, `collectknowledge(id)`. The first argument of `checkequipitemgroup(group,min,max)` and `checkinventoryitemgroup(group,min,max)` is a group key in [itemequipgroup.bss](../bss/itemequipgroup_bss.md). The argument of `alreadyclearspecialquest(group)` (action scripts only) is a group key in [specialquestinfo.bss](../bss/specialquestinfo_bss.md). The first argument of `killMonsterGroup(group,count)` is a `character_group` key of [characterstatic.dbss](characterstatic_dbss.md#character-group), not a [monstergroup.dbss](monstergroup_dbss.md) key.
- The Kill Groups column lists the `killMonsterGroup(group,count)` calls of the condition and action scripts, one line per call: the group key, the kill count and the distinct names of the group's characters from the `CHARACTER_GROUP_MEMBERS` lookup index (`70 (x10): Khala Commanding Officer, ...`), LOC names first, then Korean. The cell shows three names and a hoverable `... (+N)`; `kill_groups` keeps every name for search and CSV export. Scripts spell the call in any case (`KillMonsterGroup`), and 11 of the 878 calls on client 3474 put a space after the comma. All 878 are in action scripts.
- [questprogressgroup.bss](../bss/questprogressgroup_bss.md) groups quest chains (the Land of the Morning Light quest boards, the `[Bonus] Skill Up` chains) and names the quest that finishes each chain's story; its IDs are `quest_chain_id`/`quest_id` pairs of this file.
- [multiplequest.bss](../bss/multiplequest_bss.md) gives quest chains a range of quest IDs whose quests are versions of one quest (`[Beginner]` to `[Guru]`, one per contribution point band); no `condition_script` names a quest of its own range.
- The second `meet()` argument is a dialog index of the NPC (`dialog_index << 16 | npc_id` is a `detail_dialog.dbss` key), not a count. On client 3464 the action scripts hold 15,948 `meet()` calls: 889 pass only the NPC key, and of the 3,929 two-argument calls whose NPC has `detail_dialog.dbss` records, 3,906 name one of its dialogs. Where the NPC has more than one dialog that is 1,973 of 1,977 calls, against 196 if the argument were always the NPC's lowest index. The 11,130 calls whose NPC has no dialog record pass `1` in 11,084 cases.
- Journal-page records (`quest_category = 11`) all have `repeat_day = 7`, no `region_keys` and `repeat_time = 0`; the 91 pages with a Family stat use base reward entry 0.

`text_no` is the row the client opens when it runs with split language files,
checked in the game code of client 1784 for Layout 1. No sheet column fills
it. The later layouts keep a u32 after the region keys and lose the one of
Layout 1, so I read it as the same field.

## Open Questions

### Numbers of the Quest Position Types

The values `0`, `1` and `2` most likely follow the order in which the script
tests them: Random, InOrder, Unlock. No script or data of client 3561 confirms
it.

### `limit_time` of Client 3537

`limit_time` is the `LimitTime` column (minutes) times 60 on client 1784. On
client 3537, 12 of the 28 limited quests both clients share hold another
value, `360` where the sheet has `5` in `131867`. The client Lua reads no
static limit: the quest widgets count down from `uiQuestInfo:getEndTime()`.

### Contribution and Energy Union Types

Family stat types `12` and `13` occur only in chain `1627` "Contribution Point Reward Test" quests. The values sit at `U+0x31` and `U+0x33`, but their widths and whether real quests use them are unknown.

### LOC Row Semantics

`quest_chain_id` + `quest_id` resolve to multiple LOC type 18 rows with
different `id4` values: `id4=0` title, `id4=1` summary/description, `id4=2`
NPC/giver, `id4=3` objective. bdo-data-extractor uses the same four roles.
Whether higher `id4` values exist for some quests is unconfirmed. LOC type 39
still has many quest-adjacent strings, but is not reliable as the main quest
title/objective source.

### `questgroup.dbss` Coverage

`questgroup.dbss` confirms one relationship to this file: each child link is a `(group_id, quest_no)` pair whose raw 4 bytes equal a `quest.dbss` packed quest ID.
