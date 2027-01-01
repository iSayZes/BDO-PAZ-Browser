# `enchantstaticstatus.dbss` Format

## Purpose

The enhancement table: one variable-length block per (enchant key, level),
keyed through a required offset companion. Block `level` holds the stats of an
item at that level (AP, accuracy, evasion, durability, the effect script) and
what the attempt to reach that level costs (material and count, success
chance, durability lost on failure, perfect enhancement).

The enchant key is not an item ID. It is the u32 that
[itemenchant.dbss](itemenchant_dbss.md) stores just before an item's Korean
name, and many items share one key (Pearl Shop outfits put up to 3,498 items
on one).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes      | Records                                                                                  | Row bytes               |
| ------ | -------------- | -------------------------------- | ---------- | ---------------------------------------------------------------------------------------- | ----------------------- |
| 11     | 3561 and later | `enchantstaticstatus.dbss`       | 24,142,723 | 33,659 Block, 33,659 Level Stats, 100,977 Lane Dice, 33,659 Block Tail, 33,659 Block End | 18 to 28, 22 on average |
| 11     | 3561 and later | `enchantstaticstatusoffset.dbss` | 403,928    | 33,659 Offset Row                                                                        | 12                      |
| 10     | 3356 to 3537   | `enchantstaticstatus.dbss`       | 23,793,371 | 33,533 Level Stats, 100,599 Lane Dice, 33,533 Block End, 33,533 Block Tail, 33,533 Block | 18 to 28, 22 on average |
| 10     | 3356 to 3537   | `enchantstaticstatusoffset.dbss` | 402,416    | 33,533 Offset Row                                                                        | 12                      |
| 9      | 3012 to 3349   | `enchantstaticstatus.dbss`       | 23,676,252 | 33,364 Level Stats, 100,092 Lane Dice, 33,364 Block End, 33,364 Block Tail, 33,364 Block | 18 to 28, 22 on average |
| 9      | 3012 to 3349   | `enchantstaticstatusoffset.dbss` | 400,388    | 33,364 Offset Row                                                                        | 12                      |
| 8      | 2919 to 3002   | `enchantstaticstatus.dbss`       | 23,386,824 | 33,399 Level Stats, 100,197 Lane Dice, 33,399 Block End, 33,399 Block Tail, 33,399 Block | 18 to 28, 22 on average |
| 8      | 2919 to 3002   | `enchantstaticstatusoffset.dbss` | 400,808    | 33,399 Offset Row                                                                        | 12                      |
| 7      | 2794 to 2907   | `enchantstaticstatus.dbss`       | 23,500,982 | 33,263 Level Stats, 99,789 Lane Dice, 33,263 Block End, 33,263 Block Tail, 33,263 Block  | 18 to 28, 22 on average |
| 7      | 2794 to 2907   | `enchantstaticstatusoffset.dbss` | 399,176    | 33,263 Offset Row                                                                        | 12                      |
| 6      | 1642 to 2783   | `enchantstaticstatus.dbss`       | 23,346,536 | 33,031 Level Stats, 99,093 Lane Dice, 33,031 Block End, 33,031 Block Tail, 33,031 Block  | 18 to 28, 22 on average |
| 6      | 1642 to 2783   | `enchantstaticstatusoffset.dbss` | 396,392    | 33,031 Offset Row                                                                        | 12                      |
| 5      | 1547 to 1636   | `enchantstaticstatus.dbss`       | 14,071,684 | 21,076 Level Stats, 63,228 Lane Dice, 21,076 Block End, 21,076 Block Tail, 21,076 Block  | 18 to 28, 22 on average |
| 5      | 1547 to 1636   | `enchantstaticstatusoffset.dbss` | 252,932    | 21,076 Offset Row                                                                        | 12                      |
| 4      | 1466 to 1537   | `enchantstaticstatus.dbss`       | 13,637,650 | 20,402 Level Stats, 61,206 Lane Dice, 20,402 Block End, 20,402 Block Tail, 20,402 Block  | 18 to 28, 22 on average |
| 4      | 1466 to 1537   | `enchantstaticstatusoffset.dbss` | 244,844    | 20,402 Offset Row                                                                        | 12                      |
| 3      | 1340 to 1462   | `enchantstaticstatus.dbss`       | 13,270,815 | 20,063 Level Stats, 60,189 Lane Dice, 20,063 Block End, 20,063 Block Tail, 20,063 Block  | 18 to 28, 22 on average |
| 3      | 1340 to 1462   | `enchantstaticstatusoffset.dbss` | 240,776    | 20,063 Offset Row                                                                        | 12                      |
| 2      | 1309 to 1338   | `enchantstaticstatus.dbss`       | 11,385,574 | 17,546 Level Stats, 52,638 Lane Dice, 17,546 Block End, 17,546 Block Tail, 17,546 Block  | 18 to 28, 22 on average |
| 2      | 1309 to 1338   | `enchantstaticstatusoffset.dbss` | 210,572    | 17,546 Offset Row                                                                        | 12                      |
| 1      | 1210 to 1304   | `enchantstaticstatus.dbss`       | 10,639,204 | 16,592 Level Stats, 49,776 Lane Dice, 16,592 Block End, 16,592 Block Tail, 16,592 Block  | 18 to 28, 22 on average |
| 1      | 1210 to 1304   | `enchantstaticstatusoffset.dbss` | 199,124    | 16,592 Offset Row                                                                        | 12                      |

| Layout | File                             | Known                 | Unknown             |
| ------ | -------------------------------- | --------------------- | ------------------- |
| 11     | `enchantstaticstatus.dbss`       | 21,315,367 B (88.3%)  | 2,827,356 B (11.7%) |
| 11     | `enchantstaticstatusoffset.dbss` | 403,928 B (100.0%)    | 0 B (0.0%)          |
| 10     | `enchantstaticstatus.dbss`       | 21,244,863 B (89.3%)  | 2,548,508 B (10.7%) |
| 10     | `enchantstaticstatusoffset.dbss` | 402,416 B (100.0%)    | 0 B (0.0%)          |
| 9      | `enchantstaticstatus.dbss`       | 21,140,588 B (89.3%)  | 2,535,664 B (10.7%) |
| 9      | `enchantstaticstatusoffset.dbss` | 400,388 B (100.0%)    | 0 B (0.0%)          |
| 8      | `enchantstaticstatus.dbss`       | 23,386,824 B (100.0%) | 0 B (0.0%)          |
| 8      | `enchantstaticstatusoffset.dbss` | 400,808 B (100.0%)    | 0 B (0.0%)          |
| 7      | `enchantstaticstatus.dbss`       | 23,500,982 B (100.0%) | 0 B (0.0%)          |
| 7      | `enchantstaticstatusoffset.dbss` | 399,176 B (100.0%)    | 0 B (0.0%)          |
| 6      | `enchantstaticstatus.dbss`       | 23,346,536 B (100.0%) | 0 B (0.0%)          |
| 6      | `enchantstaticstatusoffset.dbss` | 396,392 B (100.0%)    | 0 B (0.0%)          |
| 5      | `enchantstaticstatus.dbss`       | 14,071,684 B (100.0%) | 0 B (0.0%)          |
| 5      | `enchantstaticstatusoffset.dbss` | 252,932 B (100.0%)    | 0 B (0.0%)          |
| 4      | `enchantstaticstatus.dbss`       | 13,637,650 B (100.0%) | 0 B (0.0%)          |
| 4      | `enchantstaticstatusoffset.dbss` | 244,844 B (100.0%)    | 0 B (0.0%)          |
| 3      | `enchantstaticstatus.dbss`       | 13,270,815 B (100.0%) | 0 B (0.0%)          |
| 3      | `enchantstaticstatusoffset.dbss` | 240,776 B (100.0%)    | 0 B (0.0%)          |
| 2      | `enchantstaticstatus.dbss`       | 11,385,574 B (100.0%) | 0 B (0.0%)          |
| 2      | `enchantstaticstatusoffset.dbss` | 210,572 B (100.0%)    | 0 B (0.0%)          |
| 1      | `enchantstaticstatus.dbss`       | 10,639,204 B (100.0%) | 0 B (0.0%)          |
| 1      | `enchantstaticstatusoffset.dbss` | 199,124 B (100.0%)    | 0 B (0.0%)          |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 11            | `ad3f18e8fdd7`  |
| 3561   | Layout 11            | `ad3f18e8fdd7`  |
| 3537   | Layout 10            | `ad3f18e8fdd7`  |
| 3483   | Layout 10            | `ad3f18e8fdd7`  |
| 3482   | Layout 10            | `ad3f18e8fdd7`  |
| 3474   | Layout 10            | `ad3f18e8fdd7`  |
| 3473   | Layout 10            | `ad3f18e8fdd7`  |
| 3464   | Layout 10            | `ad3f18e8fdd7`  |
| 3458   | Layout 10            | `ad3f18e8fdd7`  |
| 3454   | Layout 10            | `ad3f18e8fdd7`  |
| 3444   | Layout 10            | `ad3f18e8fdd7`  |
| 3435   | Layout 10            | `ad3f18e8fdd7`  |
| 3426   | Layout 10            | `ad3f18e8fdd7`  |
| 3418   | Layout 10            | `ad3f18e8fdd7`  |
| 3412   | Layout 10            | `ad3f18e8fdd7`  |
| 3402   | Layout 10            | `ad3f18e8fdd7`  |
| 3396   | Layout 10            | `ad3f18e8fdd7`  |
| 3387   | Layout 10            | `ad3f18e8fdd7`  |
| 3381   | Layout 10            | `ad3f18e8fdd7`  |
| 3373   | Layout 10            | `ad3f18e8fdd7`  |
| 3364   | Layout 10            | `ad3f18e8fdd7`  |
| 3356   | Layout 10            | `ad3f18e8fdd7`  |
| 3349   | Layout 9             | `ad3f18e8fdd7`  |
| 3342   | Layout 9             | `ad3f18e8fdd7`  |
| 3335   | Layout 9             | `ad3f18e8fdd7`  |
| 3326   | Layout 9             | `ad3f18e8fdd7`  |
| 3321   | Layout 9             | `ad3f18e8fdd7`  |
| 3314   | Layout 9             | `ad3f18e8fdd7`  |
| 3303   | Layout 9             | `ad3f18e8fdd7`  |
| 3302   | Layout 9             | `ad3f18e8fdd7`  |
| 3293   | Layout 9             | `ad3f18e8fdd7`  |
| 3283   | Layout 9             | `ad3f18e8fdd7`  |
| 3275   | Layout 9             | `ad3f18e8fdd7`  |
| 3267   | Layout 9             | `ad3f18e8fdd7`  |
| 3258   | Layout 9             | `ad3f18e8fdd7`  |
| 3251   | Layout 9             | `ad3f18e8fdd7`  |
| 3242   | Layout 9             | `ad3f18e8fdd7`  |
| 3235   | Layout 9             | `ad3f18e8fdd7`  |
| 3229   | Layout 9             | `ad3f18e8fdd7`  |
| 3212   | Layout 9             | `ad3f18e8fdd7`  |
| 3203   | Layout 9             | `ad3f18e8fdd7`  |
| 3193   | Layout 9             | `ad3f18e8fdd7`  |
| 3186   | Layout 9             | `ad3f18e8fdd7`  |
| 3177   | Layout 9             | `ad3f18e8fdd7`  |
| 3169   | Layout 9             | `ad3f18e8fdd7`  |
| 3158   | Layout 9             | `ad3f18e8fdd7`  |
| 3151   | Layout 9             | `ad3f18e8fdd7`  |
| 3144   | Layout 9             | `ad3f18e8fdd7`  |
| 3133   | Layout 9             | `ad3f18e8fdd7`  |
| 3125   | Layout 9             | `ad3f18e8fdd7`  |
| 3118   | Layout 9             | `ad3f18e8fdd7`  |
| 3111   | Layout 9             | `ad3f18e8fdd7`  |
| 3103   | Layout 9             | `ad3f18e8fdd7`  |
| 3095   | Layout 9             | `ad3f18e8fdd7`  |
| 3086   | Layout 9             | `ad3f18e8fdd7`  |
| 3072   | Layout 9             | `ad3f18e8fdd7`  |
| 3062   | Layout 9             | `ad3f18e8fdd7`  |
| 3052   | Layout 9             | `ad3f18e8fdd7`  |
| 3045   | Layout 9             | `ad3f18e8fdd7`  |
| 3037   | Layout 9             | `ad3f18e8fdd7`  |
| 3030   | Layout 9             | `ad3f18e8fdd7`  |
| 3021   | Layout 9             | `ad3f18e8fdd7`  |
| 3012   | Layout 9             | `ad3f18e8fdd7`  |
| 3002   | Layout 8             | `ad3f18e8fdd7`  |
| 2995   | Layout 8             | `ad3f18e8fdd7`  |
| 2987   | Layout 8             | `ad3f18e8fdd7`  |
| 2978   | Layout 8             | `ad3f18e8fdd7`  |
| 2970   | Layout 8             | `ad3f18e8fdd7`  |
| 2959   | Layout 8             | `ad3f18e8fdd7`  |
| 2951   | Layout 8             | `ad3f18e8fdd7`  |
| 2942   | Layout 8             | `ad3f18e8fdd7`  |
| 2935   | Layout 8             | `ad3f18e8fdd7`  |
| 2932   | Layout 8             | `ad3f18e8fdd7`  |
| 2923   | Layout 8             | `ad3f18e8fdd7`  |
| 2919   | Layout 8             | `ad3f18e8fdd7`  |
| 2907   | Layout 7             | `ad3f18e8fdd7`  |
| 2900   | Layout 7             | `ad3f18e8fdd7`  |
| 2891   | Layout 7             | `ad3f18e8fdd7`  |
| 2882   | Layout 7             | `ad3f18e8fdd7`  |
| 2872   | Layout 7             | `ad3f18e8fdd7`  |
| 2863   | Layout 7             | `ad3f18e8fdd7`  |
| 2855   | Layout 7             | `ad3f18e8fdd7`  |
| 2849   | Layout 7             | `ad3f18e8fdd7`  |
| 2844   | Layout 7             | `ad3f18e8fdd7`  |
| 2834   | Layout 7             | `ad3f18e8fdd7`  |
| 2825   | Layout 7             | `ad3f18e8fdd7`  |
| 2819   | Layout 7             | `ad3f18e8fdd7`  |
| 2811   | Layout 7             | `ad3f18e8fdd7`  |
| 2803   | Layout 7             | `ad3f18e8fdd7`  |
| 2794   | Layout 7             | `ad3f18e8fdd7`  |
| 2783   | Layout 6             | `ad3f18e8fdd7`  |
| 2774   | Layout 6             | `ad3f18e8fdd7`  |
| 2765   | Layout 6             | `ad3f18e8fdd7`  |
| 2756   | Layout 6             | `ad3f18e8fdd7`  |
| 2750   | Layout 6             | `ad3f18e8fdd7`  |
| 2743   | Layout 6             | `ad3f18e8fdd7`  |
| 2736   | Layout 6             | `ad3f18e8fdd7`  |
| 2726   | Layout 6             | `ad3f18e8fdd7`  |
| 2717   | Layout 6             | `ad3f18e8fdd7`  |
| 2709   | Layout 6             | `ad3f18e8fdd7`  |
| 2703   | Layout 6             | `ad3f18e8fdd7`  |
| 2695   | Layout 6             | `ad3f18e8fdd7`  |
| 2684   | Layout 6             | `ad3f18e8fdd7`  |
| 2672   | Layout 6             | `ad3f18e8fdd7`  |
| 2665   | Layout 6             | `ad3f18e8fdd7`  |
| 2657   | Layout 6             | `ad3f18e8fdd7`  |
| 2649   | Layout 6             | `ad3f18e8fdd7`  |
| 2644   | Layout 6             | `ad3f18e8fdd7`  |
| 2637   | Layout 6             | `ad3f18e8fdd7`  |
| 2629   | Layout 6             | `ad3f18e8fdd7`  |
| 2619   | Layout 6             | `ad3f18e8fdd7`  |
| 2612   | Layout 6             | `ad3f18e8fdd7`  |
| 2606   | Layout 6             | `ad3f18e8fdd7`  |
| 2602   | Layout 6             | `ad3f18e8fdd7`  |
| 2601   | Layout 6             | `ad3f18e8fdd7`  |
| 2592   | Layout 6             | `ad3f18e8fdd7`  |
| 2583   | Layout 6             | `ad3f18e8fdd7`  |
| 2575   | Layout 6             | `ad3f18e8fdd7`  |
| 2567   | Layout 6             | `ad3f18e8fdd7`  |
| 2560   | Layout 6             | `ad3f18e8fdd7`  |
| 2553   | Layout 6             | `ad3f18e8fdd7`  |
| 2545   | Layout 6             | `ad3f18e8fdd7`  |
| 2538   | Layout 6             | `ad3f18e8fdd7`  |
| 2529   | Layout 6             | `ad3f18e8fdd7`  |
| 2519   | Layout 6             | `ad3f18e8fdd7`  |
| 2513   | Layout 6             | `ad3f18e8fdd7`  |
| 2510   | Layout 6             | `ad3f18e8fdd7`  |
| 2507   | Layout 6             | `ad3f18e8fdd7`  |
| 2503   | Layout 6             | `ad3f18e8fdd7`  |
| 2498   | Layout 6             | `ad3f18e8fdd7`  |
| 2492   | Layout 6             | `ad3f18e8fdd7`  |
| 2487   | Layout 6             | `ad3f18e8fdd7`  |
| 2480   | Layout 6             | `ad3f18e8fdd7`  |
| 2474   | Layout 6             | `ad3f18e8fdd7`  |
| 2468   | Layout 6             | `ad3f18e8fdd7`  |
| 2460   | Layout 6             | `ad3f18e8fdd7`  |
| 2453   | Layout 6             | `ad3f18e8fdd7`  |
| 2444   | Layout 6             | `ad3f18e8fdd7`  |
| 2438   | Layout 6             | `ad3f18e8fdd7`  |
| 2434   | Layout 6             | `ad3f18e8fdd7`  |
| 2429   | Layout 6             | `ad3f18e8fdd7`  |
| 2421   | Layout 6             | `ad3f18e8fdd7`  |
| 2414   | Layout 6             | `ad3f18e8fdd7`  |
| 2407   | Layout 6             | `ad3f18e8fdd7`  |
| 2401   | Layout 6             | `ad3f18e8fdd7`  |
| 2397   | Layout 6             | `ad3f18e8fdd7`  |
| 2393   | Layout 6             | `ad3f18e8fdd7`  |
| 2384   | Layout 6             | `ad3f18e8fdd7`  |
| 2378   | Layout 6             | `ad3f18e8fdd7`  |
| 2372   | Layout 6             | `ad3f18e8fdd7`  |
| 2358   | Layout 6             | `ad3f18e8fdd7`  |
| 2352   | Layout 6             | `ad3f18e8fdd7`  |
| 2347   | Layout 6             | `ad3f18e8fdd7`  |
| 2343   | Layout 6             | `ad3f18e8fdd7`  |
| 2335   | Layout 6             | `ad3f18e8fdd7`  |
| 2327   | Layout 6             | `ad3f18e8fdd7`  |
| 2324   | Layout 6             | `ad3f18e8fdd7`  |
| 2319   | Layout 6             | `ad3f18e8fdd7`  |
| 2313   | Layout 6             | `ad3f18e8fdd7`  |
| 2308   | Layout 6             | `ad3f18e8fdd7`  |
| 2302   | Layout 6             | `ad3f18e8fdd7`  |
| 2295   | Layout 6             | `ad3f18e8fdd7`  |
| 2290   | Layout 6             | `ad3f18e8fdd7`  |
| 2284   | Layout 6             | `ad3f18e8fdd7`  |
| 2276   | Layout 6             | `ad3f18e8fdd7`  |
| 2269   | Layout 6             | `ad3f18e8fdd7`  |
| 2259   | Layout 6             | `ad3f18e8fdd7`  |
| 2250   | Layout 6             | `ad3f18e8fdd7`  |
| 2243   | Layout 6             | `ad3f18e8fdd7`  |
| 2235   | Layout 6             | `ad3f18e8fdd7`  |
| 2229   | Layout 6             | `ad3f18e8fdd7`  |
| 2224   | Layout 6             | `ad3f18e8fdd7`  |
| 2218   | Layout 6             | `ad3f18e8fdd7`  |
| 2215   | Layout 6             | `ad3f18e8fdd7`  |
| 2207   | Layout 6             | `ad3f18e8fdd7`  |
| 2203   | Layout 6             | `ad3f18e8fdd7`  |
| 2196   | Layout 6             | `ad3f18e8fdd7`  |
| 2192   | Layout 6             | `ad3f18e8fdd7`  |
| 2189   | Layout 6             | `ad3f18e8fdd7`  |
| 2183   | Layout 6             | `ad3f18e8fdd7`  |
| 2179   | Layout 6             | `ad3f18e8fdd7`  |
| 2171   | Layout 6             | `ad3f18e8fdd7`  |
| 2163   | Layout 6             | `ad3f18e8fdd7`  |
| 2156   | Layout 6             | `ad3f18e8fdd7`  |
| 2151   | Layout 6             | `ad3f18e8fdd7`  |
| 2147   | Layout 6             | `ad3f18e8fdd7`  |
| 2142   | Layout 6             | `ad3f18e8fdd7`  |
| 2138   | Layout 6             | `ad3f18e8fdd7`  |
| 2134   | Layout 6             | `ad3f18e8fdd7`  |
| 2130   | Layout 6             | `ad3f18e8fdd7`  |
| 2122   | Layout 6             | `ad3f18e8fdd7`  |
| 2107   | Layout 6             | `ad3f18e8fdd7`  |
| 2098   | Layout 6             | `ad3f18e8fdd7`  |
| 2089   | Layout 6             | `ad3f18e8fdd7`  |
| 2081   | Layout 6             | `ad3f18e8fdd7`  |
| 2073   | Layout 6             | `ad3f18e8fdd7`  |
| 2067   | Layout 6             | `ad3f18e8fdd7`  |
| 2063   | Layout 6             | `ad3f18e8fdd7`  |
| 2059   | Layout 6             | `ad3f18e8fdd7`  |
| 2052   | Layout 6             | `ad3f18e8fdd7`  |
| 2044   | Layout 6             | `ad3f18e8fdd7`  |
| 2039   | Layout 6             | `ad3f18e8fdd7`  |
| 2032   | Layout 6             | `ad3f18e8fdd7`  |
| 2025   | Layout 6             | `ad3f18e8fdd7`  |
| 2011   | Layout 6             | `ad3f18e8fdd7`  |
| 2005   | Layout 6             | `ad3f18e8fdd7`  |
| 2000   | Layout 6             | `ad3f18e8fdd7`  |
| 1996   | Layout 6             | `ad3f18e8fdd7`  |
| 1991   | Layout 6             | `ad3f18e8fdd7`  |
| 1985   | Layout 6             | `ad3f18e8fdd7`  |
| 1980   | Layout 6             | `ad3f18e8fdd7`  |
| 1969   | Layout 6             | `ad3f18e8fdd7`  |
| 1964   | Layout 6             | `ad3f18e8fdd7`  |
| 1958   | Layout 6             | `ad3f18e8fdd7`  |
| 1950   | Layout 6             | `ad3f18e8fdd7`  |
| 1945   | Layout 6             | `ad3f18e8fdd7`  |
| 1937   | Layout 6             | `ad3f18e8fdd7`  |
| 1933   | Layout 6             | `ad3f18e8fdd7`  |
| 1927   | Layout 6             | `ad3f18e8fdd7`  |
| 1921   | Layout 6             | `ad3f18e8fdd7`  |
| 1914   | Layout 6             | `ad3f18e8fdd7`  |
| 1908   | Layout 6             | `ad3f18e8fdd7`  |
| 1897   | Layout 6             | `ad3f18e8fdd7`  |
| 1892   | Layout 6             | `ad3f18e8fdd7`  |
| 1886   | Layout 6             | `ad3f18e8fdd7`  |
| 1881   | Layout 6             | `ad3f18e8fdd7`  |
| 1871   | Layout 6             | `ad3f18e8fdd7`  |
| 1866   | Layout 6             | `ad3f18e8fdd7`  |
| 1862   | Layout 6             | `ad3f18e8fdd7`  |
| 1854   | Layout 6             | `ad3f18e8fdd7`  |
| 1846   | Layout 6             | `ad3f18e8fdd7`  |
| 1838   | Layout 6             | `ad3f18e8fdd7`  |
| 1832   | Layout 6             | `ad3f18e8fdd7`  |
| 1826   | Layout 6             | `ad3f18e8fdd7`  |
| 1822   | Layout 6             | `ad3f18e8fdd7`  |
| 1818   | Layout 6             | `ad3f18e8fdd7`  |
| 1804   | Layout 6             | `ad3f18e8fdd7`  |
| 1794   | Layout 6             | `ad3f18e8fdd7`  |
| 1790   | Layout 6             | `ad3f18e8fdd7`  |
| 1784   | Layout 6             | `ad3f18e8fdd7`  |
| 1774   | Layout 6             | `ad3f18e8fdd7`  |
| 1771   | Layout 6             | `ad3f18e8fdd7`  |
| 1762   | Layout 6             | `ad3f18e8fdd7`  |
| 1759   | Layout 6             | `ad3f18e8fdd7`  |
| 1754   | Layout 6             | `ad3f18e8fdd7`  |
| 1749   | Layout 6             | `ad3f18e8fdd7`  |
| 1743   | Layout 6             | `ad3f18e8fdd7`  |
| 1737   | Layout 6             | `ad3f18e8fdd7`  |
| 1731   | Layout 6             | `ad3f18e8fdd7`  |
| 1725   | Layout 6             | `ad3f18e8fdd7`  |
| 1717   | Layout 6             | `ad3f18e8fdd7`  |
| 1710   | Layout 6             | `ad3f18e8fdd7`  |
| 1704   | Layout 6             | `ad3f18e8fdd7`  |
| 1698   | Layout 6             | `ad3f18e8fdd7`  |
| 1690   | Layout 6             | `ad3f18e8fdd7`  |
| 1685   | Layout 6             | `ad3f18e8fdd7`  |
| 1680   | Layout 6             | `ad3f18e8fdd7`  |
| 1674   | Layout 6             | `ad3f18e8fdd7`  |
| 1668   | Layout 6             | `ad3f18e8fdd7`  |
| 1659   | Layout 6             | `ad3f18e8fdd7`  |
| 1649   | Layout 6             | `ad3f18e8fdd7`  |
| 1642   | Layout 6             | `ad3f18e8fdd7`  |
| 1636   | Layout 5             | `ad3f18e8fdd7`  |
| 1628   | Layout 5             | `ad3f18e8fdd7`  |
| 1622   | Layout 5             | `ad3f18e8fdd7`  |
| 1614   | Layout 5             | `ad3f18e8fdd7`  |
| 1608   | Layout 5             | `ad3f18e8fdd7`  |
| 1602   | Layout 5             | `ad3f18e8fdd7`  |
| 1598   | Layout 5             | `ad3f18e8fdd7`  |
| 1594   | Layout 5             | `ad3f18e8fdd7`  |
| 1590   | Layout 5             | `ad3f18e8fdd7`  |
| 1587   | Layout 5             | `ad3f18e8fdd7`  |
| 1584   | Layout 5             | `ad3f18e8fdd7`  |
| 1579   | Layout 5             | `ad3f18e8fdd7`  |
| 1572   | Layout 5             | `ad3f18e8fdd7`  |
| 1565   | Layout 5             | `ad3f18e8fdd7`  |
| 1559   | Layout 5             | `ad3f18e8fdd7`  |
| 1554   | Layout 5             | `ad3f18e8fdd7`  |
| 1547   | Layout 5             | `ad3f18e8fdd7`  |
| 1537   | Layout 4             | `ad3f18e8fdd7`  |
| 1529   | Layout 4             | `ad3f18e8fdd7`  |
| 1524   | Layout 4             | `ad3f18e8fdd7`  |
| 1519   | Layout 4             | `ad3f18e8fdd7`  |
| 1509   | Layout 4             | `ad3f18e8fdd7`  |
| 1506   | Layout 4             | `ad3f18e8fdd7`  |
| 1504   | Layout 4             | `ad3f18e8fdd7`  |
| 1500   | Layout 4             | `ad3f18e8fdd7`  |
| 1493   | Layout 4             | `ad3f18e8fdd7`  |
| 1489   | Layout 4             | `ad3f18e8fdd7`  |
| 1485   | Layout 4             | `ad3f18e8fdd7`  |
| 1481   | Layout 4             | `ad3f18e8fdd7`  |
| 1474   | Layout 4             | `ad3f18e8fdd7`  |
| 1466   | Layout 4             | `ad3f18e8fdd7`  |
| 1462   | Layout 3             | `ad3f18e8fdd7`  |
| 1459   | Layout 3             | `ad3f18e8fdd7`  |
| 1453   | Layout 3             | `ad3f18e8fdd7`  |
| 1450   | Layout 3             | `ad3f18e8fdd7`  |
| 1445   | Layout 3             | `ad3f18e8fdd7`  |
| 1439   | Layout 3             | `ad3f18e8fdd7`  |
| 1433   | Layout 3             | `ad3f18e8fdd7`  |
| 1430   | Layout 3             | `ad3f18e8fdd7`  |
| 1426   | Layout 3             | `ad3f18e8fdd7`  |
| 1421   | Layout 3             | `ad3f18e8fdd7`  |
| 1417   | Layout 3             | `ad3f18e8fdd7`  |
| 1416   | Layout 3             | `ad3f18e8fdd7`  |
| 1409   | Layout 3             | `ad3f18e8fdd7`  |
| 1405   | Layout 3             | `ad3f18e8fdd7`  |
| 1401   | Layout 3             | `ad3f18e8fdd7`  |
| 1396   | Layout 3             | `ad3f18e8fdd7`  |
| 1391   | Layout 3             | `ad3f18e8fdd7`  |
| 1390   | Layout 3             | `ad3f18e8fdd7`  |
| 1386   | Layout 3             | `ad3f18e8fdd7`  |
| 1381   | Layout 3             | `ad3f18e8fdd7`  |
| 1379   | Layout 3             | `ad3f18e8fdd7`  |
| 1372   | Layout 3             | `ad3f18e8fdd7`  |
| 1366   | Layout 3             | `ad3f18e8fdd7`  |
| 1364   | Layout 3             | `ad3f18e8fdd7`  |
| 1363   | Layout 3             | `ad3f18e8fdd7`  |
| 1360   | Layout 3             | `ad3f18e8fdd7`  |
| 1358   | Layout 3             | `ad3f18e8fdd7`  |
| 1355   | Layout 3             | `ad3f18e8fdd7`  |
| 1351   | Layout 3             | `ad3f18e8fdd7`  |
| 1348   | Layout 3             | `ad3f18e8fdd7`  |
| 1346   | Layout 3             | `ad3f18e8fdd7`  |
| 1341   | Layout 3             | `ad3f18e8fdd7`  |
| 1340   | Layout 3             | `ad3f18e8fdd7`  |
| 1338   | Layout 2             | `ad3f18e8fdd7`  |
| 1335   | Layout 2             | `ad3f18e8fdd7`  |
| 1333   | Layout 2             | `ad3f18e8fdd7`  |
| 1329   | Layout 2             | `ad3f18e8fdd7`  |
| 1327   | Layout 2             | `ad3f18e8fdd7`  |
| 1324   | Layout 2             | `ad3f18e8fdd7`  |
| 1321   | Layout 2             | `ad3f18e8fdd7`  |
| 1319   | Layout 2             | `ad3f18e8fdd7`  |
| 1318   | Layout 2             | `ad3f18e8fdd7`  |
| 1316   | Layout 2             | `ad3f18e8fdd7`  |
| 1313   | Layout 2             | `ad3f18e8fdd7`  |
| 1311   | Layout 2             | `ad3f18e8fdd7`  |
| 1309   | Layout 2             | `ad3f18e8fdd7`  |
| 1304   | Layout 1             | `ad3f18e8fdd7`  |
| 1292   | Layout 1             | `ad3f18e8fdd7`  |
| 1286   | Layout 1             | `ad3f18e8fdd7`  |
| 1280   | Layout 1             | `ad3f18e8fdd7`  |
| 1276   | Layout 1             | `ad3f18e8fdd7`  |
| 1267   | Layout 1             | `ad3f18e8fdd7`  |
| 1261   | Layout 1             | `ad3f18e8fdd7`  |
| 1256   | Layout 1             | `ad3f18e8fdd7`  |
| 1250   | Layout 1             | `ad3f18e8fdd7`  |
| 1246   | Layout 1             | `ad3f18e8fdd7`  |
| 1239   | Layout 1             | `ad3f18e8fdd7`  |
| 1230   | Layout 1             | `ad3f18e8fdd7`  |
| 1226   | Layout 1             | `ad3f18e8fdd7`  |
| 1220   | Layout 1             | `ad3f18e8fdd7`  |
| 1217   | Layout 1             | `ad3f18e8fdd7`  |
| 1211   | Layout 1             | `ad3f18e8fdd7`  |
| 1210   | Layout 1             | `ad3f18e8fdd7`  |
| 1208   | No documented layout | `ad3f18e8fdd7`  |
| 1203   | No documented layout | `ad3f18e8fdd7`  |
| 1197   | No documented layout | `ad3f18e8fdd7`  |
| 1194   | No documented layout | `ad3f18e8fdd7`  |
| 1192   | No documented layout | `ad3f18e8fdd7`  |
| 1187   | No documented layout | `ad3f18e8fdd7`  |
| 1183   | No documented layout | `ad3f18e8fdd7`  |
| 1177   | No file              | `ad3f18e8fdd7`  |
| 1173   | No file              | `ad3f18e8fdd7`  |
| 1167   | No file              | `ad3f18e8fdd7`  |
| 1164   | No file              | `ad3f18e8fdd7`  |
| 1156   | No file              | `ad3f18e8fdd7`  |
| 1149   | No file              | `ad3f18e8fdd7`  |
| 1144   | No file              | `ad3f18e8fdd7`  |
| 1137   | No file              | `ad3f18e8fdd7`  |
| 1132   | No file              | `ad3f18e8fdd7`  |
| 1127   | No file              | `ad3f18e8fdd7`  |
| 1122   | No file              | `ad3f18e8fdd7`  |
| 1118   | No file              | `ad3f18e8fdd7`  |
| 1114   | No file              | `ad3f18e8fdd7`  |
| 1109   | No file              | `ad3f18e8fdd7`  |
| 1102   | No file              | `ad3f18e8fdd7`  |
| 1096   | No file              | `ad3f18e8fdd7`  |
| 1088   | No file              | `ad3f18e8fdd7`  |
| 1081   | No file              | `ad3f18e8fdd7`  |
| 1076   | No file              | `ad3f18e8fdd7`  |
| 1069   | No file              | `ad3f18e8fdd7`  |
| 1064   | No file              | `ad3f18e8fdd7`  |
| 1058   | No file              | `ad3f18e8fdd7`  |
| 1051   | No file              | `ad3f18e8fdd7`  |
| 1044   | No file              | `ad3f18e8fdd7`  |
| 1036   | No file              | `ad3f18e8fdd7`  |
| 1026   | No file              | `ad3f18e8fdd7`  |
| 1016   | No file              | `ad3f18e8fdd7`  |
| 1009   | No file              | `ad3f18e8fdd7`  |
| 1005   | No file              | `ad3f18e8fdd7`  |
| 1000   | No file              | `ad3f18e8fdd7`  |
| 998    | No file              | `ad3f18e8fdd7`  |
| 990    | No file              | `ad3f18e8fdd7`  |
| 979    | No file              | `ad3f18e8fdd7`  |
| 972    | No file              | `ad3f18e8fdd7`  |
| 963    | No file              | `ad3f18e8fdd7`  |
| 955    | No file              | `ad3f18e8fdd7`  |
| 946    | No file              | `ad3f18e8fdd7`  |
| 938    | No file              | `ad3f18e8fdd7`  |
| 927    | No file              | `ad3f18e8fdd7`  |
| 911    | No file              | `ad3f18e8fdd7`  |
| 904    | No file              | `ad3f18e8fdd7`  |
| 899    | No file              | `ad3f18e8fdd7`  |
| 894    | No file              | `ad3f18e8fdd7`  |
| 885    | No file              | `ad3f18e8fdd7`  |
| 879    | No file              | `ad3f18e8fdd7`  |
| 872    | No file              | `ad3f18e8fdd7`  |
| 864    | No file              | `ad3f18e8fdd7`  |
| 855    | No file              | `ad3f18e8fdd7`  |
| 853    | No file              | `ad3f18e8fdd7`  |
| 845    | No file              | `ad3f18e8fdd7`  |
| 837    | No file              | `ad3f18e8fdd7`  |
| 829    | No file              | `ad3f18e8fdd7`  |
| 822    | No file              | `ad3f18e8fdd7`  |
| 814    | No file              | `ad3f18e8fdd7`  |
| 805    | No file              | `ad3f18e8fdd7`  |
| 794    | No file              | `ad3f18e8fdd7`  |
| 787    | No file              | `ad3f18e8fdd7`  |
| 780    | No file              | `ad3f18e8fdd7`  |
| 771    | No file              | `ad3f18e8fdd7`  |
| 760    | No file              | `ad3f18e8fdd7`  |
| 748    | No file              | `ad3f18e8fdd7`  |
| 741    | No file              | `ad3f18e8fdd7`  |
| 736    | No file              | `ad3f18e8fdd7`  |
| 731    | No file              | `ad3f18e8fdd7`  |
| 723    | No file              | `ad3f18e8fdd7`  |
| 711    | No file              | `ad3f18e8fdd7`  |
| 707    | No file              | `ad3f18e8fdd7`  |
| 697    | No file              | `ad3f18e8fdd7`  |
| 689    | No file              | `ad3f18e8fdd7`  |
| 683    | No file              | `ad3f18e8fdd7`  |
| 678    | No file              | `ad3f18e8fdd7`  |
| 670    | No file              | `ad3f18e8fdd7`  |
| 661    | No file              | `ad3f18e8fdd7`  |
| 656    | No file              | `ad3f18e8fdd7`  |
| 652    | No file              | `ad3f18e8fdd7`  |
| 643    | No file              | `ad3f18e8fdd7`  |
| 637    | No file              | `ad3f18e8fdd7`  |
| 630    | No file              | `ad3f18e8fdd7`  |
| 627    | No file              | `ad3f18e8fdd7`  |
| 621    | No file              | `ad3f18e8fdd7`  |
| 617    | No file              | `ad3f18e8fdd7`  |
| 615    | No file              | `ad3f18e8fdd7`  |
| 606    | No file              | `ad3f18e8fdd7`  |
| 599    | No file              | `ad3f18e8fdd7`  |
| 592    | No file              | `ad3f18e8fdd7`  |
| 586    | No file              | `ad3f18e8fdd7`  |
| 577    | No file              | `ad3f18e8fdd7`  |
| 569    | No file              | `ad3f18e8fdd7`  |
| 561    | No file              | `ad3f18e8fdd7`  |
| 554    | No file              | `ad3f18e8fdd7`  |
| 542    | No file              | `ad3f18e8fdd7`  |
| 532    | No file              | `ad3f18e8fdd7`  |
| 531    | No file              | `ad3f18e8fdd7`  |
| 526    | No file              | `ad3f18e8fdd7`  |
| 521    | No file              | `ad3f18e8fdd7`  |
| 517    | No file              | `ad3f18e8fdd7`  |
| 510    | No file              | `ad3f18e8fdd7`  |
| 508    | No file              | `ad3f18e8fdd7`  |
| 504    | No file              | `ad3f18e8fdd7`  |
| 497    | No file              | `ad3f18e8fdd7`  |
| 491    | No file              | `ad3f18e8fdd7`  |
| 485    | No file              | `ad3f18e8fdd7`  |
| 478    | No file              | `ad3f18e8fdd7`  |
| 472    | No file              | `ad3f18e8fdd7`  |
| 466    | No file              | `ad3f18e8fdd7`  |
| 457    | No file              | `ad3f18e8fdd7`  |
| 452    | No file              | `ad3f18e8fdd7`  |
| 449    | No file              | `ad3f18e8fdd7`  |
| 435    | No file              | `ad3f18e8fdd7`  |

<!-- versions:end -->

## Companion Files

| File                              | Required | Role                                                  |
| --------------------------------- | -------- | ----------------------------------------------------- |
| `enchantstaticstatusoffset.dbss`  | Required | Maps the packed key to a block offset and size        |
| `languagedata_en.loc`             | Optional | Names of the material and aid items (`str_type=0`)    |

All multi-byte values are little-endian.

## Layout 11

Client 3561 added 8 zero bytes to `unknown_4e`. On the 33,533
blocks clients 3537 and 3561 share, 33,511 are the same byte for byte without
them, and the other 22 only list one more aid item.

### File Layout

| Offset  | Type         | Field  | Notes                                                      |
| ------- | ------------ | ------ | ---------------------------------------------------------- |
| `+0x00` | u32          | count  | Block count, matching the companion; 33,503 on client 3458 |
| `+0x04` | Block[count] | blocks | Variable-length blocks, contiguous; see Block              |

The first block starts at byte `4` and the last ends at end of file
(23,775,679 bytes on client 3458), with no gaps. Blocks are not in key order.

### Block (variable: 21 bytes + stats, strings and tail)

A block is one sequential stream: the stats of the level, the effect script,
the dice and the tail. Every block reads to its exact end.

| Offset               | Type         | Field                   | Notes                                                        |
| -------------------- | ------------ | ----------------------- | ------------------------------------------------------------ |
| `+0x00`              | Level Stats  | stats                   | See Level Stats                                              |
| `stats+0x00`         | str16        | effects                 | The effect script, one `NAME(args);` per line: `ITEM_EFFECT();`, `PLAYER_DAM_ADD(10);`, `ALL_AP_INCRE();` |
| `effects+0x00`       | u8           | is_notify_world         | `1` on 4,363 blocks                                          |
| `effects+0x01`       | u8           | fail_result             | The sheet's `EnchantType`, see Failure Results               |
| `effects+0x02`       | u32          | item_market_added_price | Millionths: 1,000,000, or 1,150,000 on 395 blocks            |
| `effects+0x06`       | u32          | success_rate_soft_cap   | 700,000 on 32,646 blocks, else 200,000 to 550,000, see Soft Cap |
| `effects+0x0A`       | u8           | market_filter_1         | 22 values                                                    |
| `effects+0x0B`       | u8           | market_filter_2         | `0`, `2`, `3` or `4`                                         |
| `effects+0x0C`       | u8           | enchant_stack_only_one  | The `EnchantStackOnlyOne` column. `0` in every block         |
| `effects+0x0D`       | Lane Dice[3] | dice_accuracy           | Per lane: the AP roll as dice text (`1D5+85` is 86 to 90, `1D1-1` is none), then the accuracy, see Lane Dice |
| `dice_accuracy+0x00` | Block Tail   | tail                    | See Block Tail                                               |

### Level Stats (variable: 271 bytes + description text)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | u32                   | enchant_key | Repeats the key's low 24 bits, in every block |
| `+0x04`                 | u8                    | level | Repeats the key's level, in every block |
| `+0x05`                 | u32                   | material_item_id | Item consumed by the attempt to reach this level. `0` on every level-0 block |
| `+0x09`                 | u64                   | material_count | How many |
| `+0x11`                 | u64                   | perfect_count | Materials a perfect enhancement (100% chance) takes. `0` when it is not offered |
| `+0x19`                 | u64                   | black_count_for_item_market | Grows with the level, see Field Names |
| `+0x21`                 | i64                   | total_black_count_for_item_market | `0` in every block, the server fills it in, see Field Names |
| `+0x29`                 | u32                   | success_rate | Base chance of the attempt in millionths: 1,000,000 is 100% |
| `+0x2D`                 | u32                   | downgrade_rate | Chance that a failed attempt drops a level, in millionths: 1,000,000 (4,782 blocks on client 3464), 500,000 or 100,000 (22 each), `0` on the rest. Goes with `fail_result` 3, see Failure Results. `0` in every block before client 3326 |
| `+0x31`                 | u32                   | unknown_31 | `0` in every block, see Failure Rates |
| `+0x35`                 | u16                   | max_durability | Durability at this level |
| `+0x37`                 | u16                   | fail_durability_loss | Durability lost when the attempt fails |
| `+0x39`                 | u16                   | recover_max_endurance | `10` (28,823 blocks on client 3473), `0` (4,660) or `1` (21) |
| `+0x3B`                 | u8                    | do_not_cron_key | The `DoNotCronKey` column. `0` in every block |
| `+0x3C`                 | u16                   | perfect_durability_loss | Durability a perfect enhancement costs. Only meaningful when `perfect_count` is set |
| `+0x3E`                 | f32                   | max_hp | Max HP the item adds. Ships and wagons show it as Max Durability, their HP. See Checked on bdocodex |
| `+0x42`                 | i32                   | varied_max_mp | Max MP the item adds. Set on 1,540 blocks |
| `+0x46`                 | f32                   | varied_recov_hp | HP recovery the item adds |
| `+0x4A`                 | i32                   | varied_recov_mp | MP recovery the item adds |
| `+0x4E`                 | bytes[80]             | unknown_4e | `0` in every block. The 17 stats Layout 8 names, and 12 more bytes whose place is open, see Open Questions |
| `+0x9E`                 | i64                   | varied_possessable_weight | Weight limit the item adds, LT x 10,000. Set on 1,764 blocks |
| `+0xA6`                 | i32                   | varied_suspension | `0` in every block |
| `+0xAA`                 | i32                   | varied_swim_speed_rate | `0` in every block |
| `+0xAE`                 | u8                    | socket_count | Crystal sockets: `2` (14,804 blocks), `0` (14,468) or `1` (4,232) |
| `+0xAF`                 | f32[7][3]             | lane_stats | Seven stats, each for the melee, ranged and magic lanes, below |
| `+0x103`                | u32                   | skill_key | `skill_no << 16 \| level` as in [skill.dbss](skill_dbss.md). `0` when the item has no skill, level `1` on all 23,303 others |
| `+0x107`                | str16                 | description_kr | Korean text with `<PAColor>` tags. Empty in most blocks, set on ship equipment |

### Block Tail (variable: 101 bytes + block end)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | f32[3][4]             | defense | Per lane: evasion, hidden evasion, damage reduction, hidden damage reduction (the `DDV`, `HDDV`, `DPV` and `HDPV` columns and their `R` and `M` forms) |
| `+0x30`                 | i32 = -1              | reservation_extra_max_rate | The `ReservationExtraMaxRate` column. `-1` (an empty cell) in every block |
| `+0x34`                 | i32                   | reservation_extra_get_rate | The `ReservationExtraGetRate` column. `-1` in every block |
| `+0x38`                 | i32                   | reservation_sell_rate | The `ReservationSellRate` column. `-1` in every block |
| `+0x3C`                 | u8                    | life_main_type | `15` on 31,056 blocks |
| `+0x3D`                 | u8                    | life_sub_type | |
| `+0x3E`                 | f32                   | life_stat | Set on life skill gear rows of the sheet |
| `+0x42`                 | u8                    | group_level | 20 values |
| `+0x43`                 | u32                   | new_perfect_enchant_item_id | Item of the newer perfect enhancement. `0` on most blocks |
| `+0x47`                 | i64                   | new_perfect_enchant_item_count | How many |
| `+0x4F`                 | u16                   | new_perfect_enchant_durability_loss | `10`, `20` or `30` |
| `+0x51`                 | i64                   | prevent_cron_count | Set on 4,620 blocks |
| `+0x59`                 | f32                   | adjust_strength | Equals `adjust_speed` in every block |
| `+0x5D`                 | f32                   | adjust_speed | |
| `+0x61`                 | f32                   | adjust_health | `0` in every block |
| `+0x65`                 | Block End             | end | See Block End |

### Block End (variable: 34 bytes + aid items)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | i32                   | varied_max_food | Set on 548 blocks |
| `+0x04`                 | u32                   | text_no | Row number of the block's text in `Head_LanguageData_*.dbss` (LOC type 26). `0` in every block |
| `+0x08`                 | i32                   | varied_cannon_cool_time | `10000` (44 blocks) or `20000` (22) |
| `+0x0C`                 | i32                   | varied_cannon_accuracy | `0` in every block |
| `+0x10`                 | i32                   | varied_cannon_max_length | `0` in every block |
| `+0x14`                 | i32                   | varied_cannon_max_angle | `0` in every block |
| `+0x18`                 | u32                   | aid_item_count | 0 to 3 |
| `+0x1C`                 | u32[aid_item_count]   | aid_item_ids | Hammers and crystals, see Notes |
| `aid_item_ids+0x00`     | u8                    | is_cronable | `1` on 610 blocks |
| `aid_item_ids+0x01`     | u8                    | is_guild_rental | `1` on 1,197 blocks |
| `aid_item_ids+0x02`     | u32                   | need_perfect_enchant_stack | `300` on 7 blocks, else `0` |

Strings are a u64 UTF-16 code-unit count, then the text with no terminator.
Counts in the Block, Block Tail and Block End rows are blocks on client 3473.

The seven lane stats, in order:

| Index | Field         | Notes |
| ----: | ------------- | ----- |
| 0     | added_damage  | `AddedDDD`, `AddedRDD`, `AddedMDD`, added to the attack roll of that lane |
| 1     | hidden values | Three single values, not one per lane, see below |
| 2     | ap_min        | Lowest AP, computed from the dice, see Attack Lanes. No sheet column |
| 3     | ap_max        | Highest AP, computed from the dice, see Attack Lanes. No sheet column |
| 4     | ap_display    | `(ap_min + ap_max) / 2`, not rounded, in every lane of every block. The item's AP, which the game code adds to the player's AP |
| 5     | damage_reduction | Equals the `DPV` of `defense` (lane value 2) in every block |
| 6     | evasion       | Equals the `DDV` of `defense` (lane value 0) in every block. The game code adds lane stats 5 and 6 into the player's DP |

Lane stat 1 holds three f32 values that are not lanes:

| Slot | Field              | Column              | Notes |
| ---: | ------------------ | ------------------- | ----- |
| 0    | hidden_monster_ddd | `HiddenMonsterDDD`  | Extra damage on monsters |
| 1    | hidden_monster_dpv | `HiddenMonsterDPV`  | Extra damage reduction against monsters, for all three attack kinds |
| 2    | hidden_pc_ddd      | `HiddenPcDDD`       | Extra damage on players |

The client file stores `0` in all three in every block (33,533 blocks on
client 3537, 27,757 on client 1784): the hidden values are left out of the
client's copy. The parser reads them and the browser leaves them out of the
table.

A weapon fills the lanes it attacks with (Kzarka Gauntlet melee and magic, a
bow ranged); accessories fill all three alike. The table shows the highest
lane. The per-lane fields are under Attack Lanes and Defense Lanes.

### Lane Dice (variable: 12 bytes + dice text)

| Offset         | Type  | Field    | Notes |
| -------------- | ----- | -------- | ----- |
| `+0x00`        | str16 | dice     | The AP roll as dice text, rolled per hit: the `DDD`, `RDD` and `MDD` columns |
| `dice+0x00`    | f32   | accuracy | The lane's accuracy: the `DHIT`, `RHIT` and `MHIT` columns |

### `enchantstaticstatusoffset.dbss`

The shared PABR layout with u32 keys (`parse_pabr_u32_offset_rows`): `PABR`, a
u32 row count, `count` 12-byte rows, then the 12-byte trailer
`(0, 8 + count × 12, 0)`.

| Offset              | Type              | Field        | Notes |
| ------------------- | ----------------- | ------------ | ----- |
| `+0x00`             | char[4]           | magic        | ASCII `PABR` |
| `+0x04`             | u32               | count        | Number of rows |
| `+0x08`             | Offset Row[count] | rows         | See Offset Row |
| `rows+0x00`         | String Table      | string_table | See String Table |
| `string_table+0x00` | u32               | table_start  | `8 + count × 12`, where the rows end |
| `string_table+0x04` | u32               | zero         | Always `0` |

Levels run 0 to 25 with no gaps per key. There are 4,811 enchant keys
(1 to 62,304) on client 3458.

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                      |
| ------- | ---- | ----------- | ------------------------------------------ |
| `+0x00` | u32  | key         | `level << 24 \| enchant_key`               |
| `+0x04` | u32  | data_offset | Byte offset of the block                   |
| `+0x08` | u32  | data_size   | Block length in bytes                      |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0` |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 10

`unknown_4e` is 72 bytes. Only the Level Stats differ from Layout 11.

### Level Stats (variable: 263 bytes + description text)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | u32                   | enchant_key | |
| `+0x04`                 | u8                    | level | |
| `+0x05`                 | u32                   | material_item_id | |
| `+0x09`                 | u64                   | material_count | |
| `+0x11`                 | u64                   | perfect_count | |
| `+0x19`                 | u64                   | black_count_for_item_market | |
| `+0x21`                 | i64                   | total_black_count_for_item_market | |
| `+0x29`                 | u32                   | success_rate | |
| `+0x2D`                 | u32                   | downgrade_rate | |
| `+0x31`                 | u32                   | unknown_31 | |
| `+0x35`                 | u16                   | max_durability | |
| `+0x37`                 | u16                   | fail_durability_loss | |
| `+0x39`                 | u16                   | recover_max_endurance | |
| `+0x3B`                 | u8                    | do_not_cron_key | |
| `+0x3C`                 | u16                   | perfect_durability_loss | |
| `+0x3E`                 | f32                   | max_hp | |
| `+0x42`                 | i32                   | varied_max_mp | |
| `+0x46`                 | f32                   | varied_recov_hp | |
| `+0x4A`                 | i32                   | varied_recov_mp | |
| `+0x4E`                 | bytes[72]             | unknown_4e | |
| `+0x96`                 | i64                   | varied_possessable_weight | |
| `+0x9E`                 | i32                   | varied_suspension | |
| `+0xA2`                 | i32                   | varied_swim_speed_rate | |
| `+0xA6`                 | u8                    | socket_count | |
| `+0xA7`                 | f32[7][3]             | lane_stats | |
| `+0xFB`                 | u32                   | skill_key | |
| `+0xFF`                 | str16                 | description_kr | |

## Layout 9

No `is_cronable`. Only the Block End differs from Layout 10.

### Block End (variable: 33 bytes + aid items)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | i32                   | varied_max_food | |
| `+0x04`                 | u32                   | text_no | |
| `+0x08`                 | i32                   | varied_cannon_cool_time | |
| `+0x0C`                 | i32                   | varied_cannon_accuracy | |
| `+0x10`                 | i32                   | varied_cannon_max_length | |
| `+0x14`                 | i32                   | varied_cannon_max_angle | |
| `+0x18`                 | u32                   | aid_item_count | |
| `+0x1C`                 | u32[aid_item_count]   | aid_item_ids | |
| `aid_item_ids+0x00`     | u8                    | is_guild_rental | |
| `aid_item_ids+0x01`     | u32                   | need_perfect_enchant_stack | |

## Layout 8

The stats between `varied_recov_mp` and `varied_possessable_weight` are 68
bytes, and each has a name. The names of this layout and the older ones are
checked in the game code of client 1784. Only the Level Stats differ from
Layout 9.

### Level Stats (variable: 259 bytes + description text)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | u32                   | enchant_key | |
| `+0x04`                 | u8                    | level | |
| `+0x05`                 | u32                   | material_item_id | |
| `+0x09`                 | u64                   | material_count | |
| `+0x11`                 | u64                   | perfect_count | |
| `+0x19`                 | u64                   | black_count_for_item_market | |
| `+0x21`                 | i64                   | total_black_count_for_item_market | |
| `+0x29`                 | u32                   | success_rate | |
| `+0x2D`                 | u32                   | enchant_broken_rate | `0` in every block, see Failure Rates |
| `+0x31`                 | u32                   | enchant_down_rate | `0` in every block, see Failure Rates |
| `+0x35`                 | u16                   | max_durability | |
| `+0x37`                 | u16                   | fail_durability_loss | |
| `+0x39`                 | u16                   | recover_max_endurance | |
| `+0x3B`                 | u8                    | do_not_cron_key | |
| `+0x3C`                 | u16                   | perfect_durability_loss | |
| `+0x3E`                 | f32                   | max_hp | |
| `+0x42`                 | i32                   | varied_max_mp | |
| `+0x46`                 | f32                   | varied_recov_hp | |
| `+0x4A`                 | i32                   | varied_recov_mp | |
| `+0x4E`                 | f32[10]               | tribe | The columns `tribe0` to `tribe9`. This and the seven rates after it are `0` in every block |
| `+0x76`                 | i32                   | varied_critical_rate | |
| `+0x7A`                 | i32                   | varied_drop_item_rate | |
| `+0x7E`                 | i32                   | varied_fishing_speed_rate | |
| `+0x82`                 | i32                   | varied_collection_speed_rate | |
| `+0x86`                 | i32                   | varied_move_speed_rate | |
| `+0x8A`                 | i32                   | varied_attack_speed_rate | |
| `+0x8E`                 | i32                   | varied_casting_speed_rate | |
| `+0x92`                 | i64                   | varied_possessable_weight | |
| `+0x9A`                 | i32                   | varied_suspension | |
| `+0x9E`                 | i32                   | varied_swim_speed_rate | |
| `+0xA2`                 | u8                    | socket_count | |
| `+0xA3`                 | f32[7][3]             | lane_stats | |
| `+0xF7`                 | u32                   | skill_key | |
| `+0xFB`                 | str16                 | description_kr | |

## Layout 7

`damage_rate` follows `defense`. Only the Block Tail differs from Layout 8.

### Block Tail (variable: 105 bytes + block end)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | f32[3][4]             | defense | |
| `+0x30`                 | u32                   | damage_rate | 1,000,000 in every block, see Field Names |
| `+0x34`                 | i32 = -1              | reservation_extra_max_rate | |
| `+0x38`                 | i32                   | reservation_extra_get_rate | |
| `+0x3C`                 | i32                   | reservation_sell_rate | |
| `+0x40`                 | u8                    | life_main_type | |
| `+0x41`                 | u8                    | life_sub_type | |
| `+0x42`                 | f32                   | life_stat | |
| `+0x46`                 | u8                    | group_level | |
| `+0x47`                 | u32                   | new_perfect_enchant_item_id | |
| `+0x4B`                 | i64                   | new_perfect_enchant_item_count | |
| `+0x53`                 | u16                   | new_perfect_enchant_durability_loss | |
| `+0x55`                 | i64                   | prevent_cron_count | |
| `+0x5D`                 | f32                   | adjust_strength | |
| `+0x61`                 | f32                   | adjust_speed | |
| `+0x65`                 | f32                   | adjust_health | |
| `+0x69`                 | Block End             | end | |

## Layout 6

One aid item with no count. Only the Block End differs from Layout 7.

### Block End (33 bytes)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | i32                   | varied_max_food | |
| `+0x04`                 | u32                   | text_no | |
| `+0x08`                 | i32                   | varied_cannon_cool_time | |
| `+0x0C`                 | i32                   | varied_cannon_accuracy | |
| `+0x10`                 | i32                   | varied_cannon_max_length | |
| `+0x14`                 | i32                   | varied_cannon_max_angle | |
| `+0x18`                 | u32[1]                | aid_item_ids | One item or `0`. `45077` or `45078` on the 349 blocks that set it on client 1784 |
| `+0x1C`                 | u8                    | is_guild_rental | Matches Layout 10 on every block clients 1784 and 3537 share |
| `+0x1D`                 | u32                   | need_perfect_enchant_stack | |

## Layout 5

No `need_perfect_enchant_stack`. Only the Block End differs from Layout 6.

### Block End (29 bytes)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | i32                   | varied_max_food | |
| `+0x04`                 | u32                   | text_no | |
| `+0x08`                 | i32                   | varied_cannon_cool_time | |
| `+0x0C`                 | i32                   | varied_cannon_accuracy | |
| `+0x10`                 | i32                   | varied_cannon_max_length | |
| `+0x14`                 | i32                   | varied_cannon_max_angle | |
| `+0x18`                 | u32[1]                | aid_item_ids | |
| `+0x1C`                 | u8                    | is_guild_rental | |

## Layout 4

No `is_guild_rental`. Only the Block End differs from Layout 5.

### Block End (28 bytes)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | i32                   | varied_max_food | |
| `+0x04`                 | u32                   | text_no | |
| `+0x08`                 | i32                   | varied_cannon_cool_time | |
| `+0x0C`                 | i32                   | varied_cannon_accuracy | |
| `+0x10`                 | i32                   | varied_cannon_max_length | |
| `+0x14`                 | i32                   | varied_cannon_max_angle | |
| `+0x18`                 | u32[1]                | aid_item_ids | |

## Layout 3

No aid item. Only the Block End differs from Layout 4.

### Block End (24 bytes)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | i32                   | varied_max_food | |
| `+0x04`                 | u32                   | text_no | |
| `+0x08`                 | i32                   | varied_cannon_cool_time | |
| `+0x0C`                 | i32                   | varied_cannon_accuracy | |
| `+0x10`                 | i32                   | varied_cannon_max_length | |
| `+0x14`                 | i32                   | varied_cannon_max_angle | |

## Layout 2

No cannon values. Only the Block End differs from Layout 3.

### Block End (8 bytes)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | i32                   | varied_max_food | |
| `+0x04`                 | u32                   | text_no | |

## Layout 1

No `varied_swim_speed_rate`. Only the Level Stats differ from Layout 2.

### Level Stats (variable: 255 bytes + description text)

| Offset                  | Type                  | Field | Notes |
| ----------------------- | --------------------- | ----- | ----- |
| `+0x00`                 | u32                   | enchant_key | |
| `+0x04`                 | u8                    | level | |
| `+0x05`                 | u32                   | material_item_id | |
| `+0x09`                 | u64                   | material_count | |
| `+0x11`                 | u64                   | perfect_count | |
| `+0x19`                 | u64                   | black_count_for_item_market | |
| `+0x21`                 | i64                   | total_black_count_for_item_market | |
| `+0x29`                 | u32                   | success_rate | |
| `+0x2D`                 | u32                   | enchant_broken_rate | |
| `+0x31`                 | u32                   | enchant_down_rate | |
| `+0x35`                 | u16                   | max_durability | |
| `+0x37`                 | u16                   | fail_durability_loss | |
| `+0x39`                 | u16                   | recover_max_endurance | |
| `+0x3B`                 | u8                    | do_not_cron_key | |
| `+0x3C`                 | u16                   | perfect_durability_loss | |
| `+0x3E`                 | f32                   | max_hp | |
| `+0x42`                 | i32                   | varied_max_mp | |
| `+0x46`                 | f32                   | varied_recov_hp | |
| `+0x4A`                 | i32                   | varied_recov_mp | |
| `+0x4E`                 | f32[10]               | tribe | |
| `+0x76`                 | i32                   | varied_critical_rate | |
| `+0x7A`                 | i32                   | varied_drop_item_rate | |
| `+0x7E`                 | i32                   | varied_fishing_speed_rate | |
| `+0x82`                 | i32                   | varied_collection_speed_rate | |
| `+0x86`                 | i32                   | varied_move_speed_rate | |
| `+0x8A`                 | i32                   | varied_attack_speed_rate | |
| `+0x8E`                 | i32                   | varied_casting_speed_rate | |
| `+0x92`                 | i64                   | varied_possessable_weight | |
| `+0x9A`                 | i32                   | varied_suspension | `10` to `65` on 121 blocks, `5000` on one and `0` on the rest (client 1210) |
| `+0x9E`                 | u8                    | socket_count | |
| `+0x9F`                 | f32[7][3]             | lane_stats | |
| `+0xF3`                 | u32                   | skill_key | |
| `+0xF7`                 | str16                 | description_kr | |

## Attack Lanes

A hit uses the lane of its attack kind, so the highest lane is wrong for the
other kinds. Blocks where at least one lane is not 0:

| Value | Lanes differ, client 3537 | Lanes differ, client 1784 | Example (both clients), melee / ranged / magic |
| ----- | ------------------------- | ------------------------- | ---------------------------------------------- |
| added damage | 5,629 of 11,357 | 3,744 of 8,132 | enchant key 1001 level 0: 10 / 0 / 0 |
| AP min and AP max | 12,386 of 19,355 | 10,268 of 15,540 | enchant key 3488 level 20: 126 / 0 / 126 and 128 / 0 / 128 |
| accuracy | 7,492 of 12,582 | 6,061 of 9,856 | enchant key 1 level 0: 20 / 0 / 0 |

`ap_min` and `ap_max` follow from the lane's dice text `nDs+m` and its added
damage:

```
ap_min = n + m + added_damage
ap_max = n * s + m + added_damage
```

This holds in every lane of every block on clients 3537 (100,599 lanes) and
1784 (83,271 lanes). An empty lane has the dice `1D1-1`, which gives 0. The
game code of client 1784 rolls `nDs+m` as one whole number from `n` to
`n * s`, plus `m`. It does not add up `n` separate dice.

`ap_display` is the exact middle of the two. It ends in `.5` on 3,825 blocks of
client 3537 and 3,431 of client 1784 (enchant key 1 level 0: 26 and 33, stored
`29.5`). The game code of client 1784 adds up the stored values of the worn
items and cuts the total to a whole number, so rounding each item first gives a
wrong AP.

The parser returns every lane as stored, as `ap_min_melee`, `ap_min_ranged`,
`ap_min_magic` and the same three for `ap_max`, `ap_display`, `accuracy`,
`added_damage` and `dice`. The plain fields `ap_min`, `ap_max`, `accuracy` and
`added_damage` hold the highest lane, rounded. `ap_display` and `dice` have no
plain field.

## Defense Lanes

The game code of client 1784 adds each lane of `defense` to the stat of its
attack kind: lane 0 to melee, lane 1 to ranged, lane 2 to magic. Evasion and
hidden evasion go into the evasion a hit is rolled against, damage reduction
and hidden damage reduction into the defence. The DP is lane stats 5 and 6,
without the hidden values.

Most blocks store the same value in all three lanes, but not all. Blocks where
at least one lane is not 0:

| Value | Lanes differ, client 3537 | Lanes differ, client 1784 | Example (client 3537), melee / ranged / magic |
| ----- | ------------------------- | ------------------------- | --------------------------------------------- |
| evasion | 31 of 11,867 | 31 of 9,629 | enchant key 26506 level 10: 30 / 30 / 25 |
| hidden evasion | 153 of 10,948 | 153 of 8,911 | enchant key 5122 level 14: 55 / 51 / 51 |
| damage reduction | 50 of 14,970 | 46 of 12,163 | enchant key 26306 level 10: 90 / 90 / 70 |
| hidden damage reduction | 10 of 4,214 | 7 of 3,648 | enchant key 6158 level 24: 28 / 30 / 30 |

Damage reduction can be below 0 (37 blocks on client 3537, `-1` to `-15`: enchant keys
8590, 8595, 12175, 12192, 12207 and ten keys from 60020 to 60158) and can end in
`.5` (35 blocks, `33.5` on enchant key 25326 level 9). The other three values
are whole and not negative on both clients.

The parser returns every lane as stored, as `evasion_melee`,
`evasion_ranged`, `evasion_magic` and the same three for `hidden_evasion`,
`damage_reduction` and `hidden_damage_reduction`. The plain fields
(`evasion`, ...) and the table hold the highest lane, rounded, which is the
value of every kind only where the lanes are equal. With negative lanes it is
the least negative one.

## The Link From Items

`itemenchant.dbss` stores the enchant key in the u32 just before the u64
length of the Korean name. Combining an item block's level with that key
always finds a block here: all 130,297 item blocks with a non-zero key hit
one, none miss (client 3458). 3,729 of the 4,811 keys are used by an item;
40,025 base items store `0` and have no enhancement data. Every level of an
item stores the same key, so the base block is enough. The browser shows
the key as the `itemenchant.dbss` Enchant Key column, and the
`ENCHANT_KEY_ITEMS` lookup index turns it around for the Items column here.
On client 3464 the largest key, 21201, holds 3,503 items (Pearl Shop
outfits).

| Item                     | Item ID | Enchant key |
| ------------------------ | ------: | ----------: |
| Kzarka Gauntlet          | 11210   | 662         |
| Sicil's Necklace         | 11625   | 8017        |
| Kharazad Necklace        | 11697   | 12336       |
| Tuvala Helmet            | 695105  | 6130        |

## Failure Results

`fail_result`, byte 1 after the effect script and the sheet's `EnchantType`
column, says what a failed attempt does to the item. The client knows four danger types (`Safe`, `Gradedown`,
`Broken`, `DownAndBroken` in `panel_widget_enchant_main_all_1.luac`); their
numbers are set by the game code, so the values below come from the data.
Counts are blocks above level 0 on client 3464.

| Value | Meaning | Blocks | Evidence |
| ----: | ------- | -----: | -------- |
| 0     | The attempt cannot fail | 8,206 | 8,203 of them have a 100% success rate |
| 1     | Safe: a failure costs durability only | 14,537 | Griffon's Helmet up to DUO, Kharazad Necklace I |
| 2     | Destroyed: a failure deletes the item | 1,143 | Black Distortion Earring (`11853`, enchant key `8590`) and Sicil's Necklace on every level |
| 3     | Downgrade: a failure drops a level | 4,806 | Griffon's Helmet from TRI, Kharazad Necklace from II |

No block stores a fourth value for `DownAndBroken`. The window prints "{percent}%
chance for enhancement level to drop upon failure" for `Gradedown` from
`ToClient_GetTargetEnchantDownRate()`, which is `downgrade_rate`: 4,745 of
the 4,806 downgrade blocks store 1,000,000, so a failure past that level
always drops a level, as it does in game. [Hunting] Gauche Marni Sniper
Rifle (`56520`, enchant key 28303) is the exception with 10% for +8 and 50%
for +9. 61 downgrade blocks store `0` and 4 safe blocks a rate.

### Failure Rates

The client has two rates for a failed attempt, `EnchantBrokenRate` and
`EnchantDownRate`. In the game code of client 1784 the first is at `+0x2D` and
the second at `+0x31`, and both are `0` in every block up to client 3321. From
client 3326 on `+0x2D` has values and goes with the downgrade, so I name it
`downgrade_rate` from Layout 9 on. `+0x31` is still `0`, see Open Questions.

## Checked on bdocodex

bdocodex (2026-10-06, client 3458) embeds its per-level enhancement table in
the item page. Every field the browser shows matched on all 38 levels of
Kzarka Gauntlet (`662`, levels 0 to 20), Sicil's Necklace (`8017`, 0 to 5) and
Kharazad Necklace (`12336`, 0 to 10): AP min and max, accuracy, evasion,
hidden evasion, durability, and for the step to each level the material, its
count, the chance, the durability lost on failure, the perfect enhancement
count and its durability cost.

bdocodex lists the cost of level `n + 1` on row `n`; this file stores it in
block `n + 1`. So level 0 is the base item and pays nothing.

- Kzarka Gauntlet: +1 to +15 take a Black Stone (`16001`), PRI to PEN a
  Concentrated Magical Black Stone (`16004`). The chances read 100% for +1 to
  +7, then 90, 20.4081, 14.2857, 10, 6.6666, 4, 2.5 and 2% for +8 to +15, and
  11.7647, 7.6923, 6.25, 2 and 0.3% for PRI to PEN. Failure costs 5
  durability below PRI, 10 from PRI. Perfect enhancement exists for +8 to
  +15, taking 2, 3, 5, 7, 11, 17, 23 and 29 stones and 10 to 100 durability.
- Sicil's Necklace takes a copy of itself, loses 10 durability on failure,
  and its tail stores evasion 3 and hidden evasion 6 at level 0, as bdocodex
  shows.
- Kharazad Necklace has 200 durability, loses 20 on failure, and takes 1 to
  15 Essence of Dawn (`820979`) for I to IX and a Dawn Black Stone (`820984`)
  for X.

A second check (2026-10-11, client 3464) named the defense values and the
max HP:

- Dim Tree Spirit's Armor (`11017`, enchant key `5293`) at TRI: bdocodex
  shows "Evasion: 36 (+108)" and "Damage Reduction: 43 (+14)"; block 18
  stores 36, 108, 43 and 14 in each lane's defense values. bdocodex writes
  the hidden value in brackets.
- `max_hp`: bdocodex shows Max HP +200 on Dim Tree Spirit's Armor, which
  stores `200` on every level, and Max Durability 125,000 at +0 and 200,000
  at +10 on Panokseon: Cheongun's Enhanced Plating (`59472`), 10,000 and
  20,000 on Forest Path Wagon Cover (`53511`), the values blocks 0 and 10
  of their keys store. Item durability is the separate `max_durability`.
- bdocodex shows the chance of the next attempt on each level: Dandelion
  Lancia, Yuria Longsword and Dim Tree Spirit's Armor read 6.25%, 2% and
  0.3% at DUO, TRI and TET, the `success_rate` of blocks 18, 19 and 20.

## Notes

- The aid items are the enhancement hammers and crystals: J's Hammer of
  Loyalty (`45077`, 384 blocks, e.g. Kzarka Gauntlet TRI and TET), J's Hammer
  of Precision (`45078`), [Event] Fiery Crystal of Fate (`767176`), Primordial
  Hammer (`767130`), Causality Hammer (`790876`), Obsidian Hammer (`767291`)
  and Distorted Crystal of Origin (`761802`). What exactly each does at that
  level is not stored here.
- Durability rises with the level on some lines: Obsidian Blackstar armor
  (enchant keys 6146 to 6149) stores 100 up to +15, then 120, 140, 160, 180
  and 200 for PRI to PEN. 145 keys change durability across levels; Kzarka
  Gauntlet stays at 100.
- Cron Stones are not in this file, nor in any other table of
  `gamecommondata/binary`. bdocodex shows 34, 127 and 531 for Kzarka
  Gauntlet TRI, TET and PEN, and 40 / 146 / 611 (Dandelion Lancia), 19 / 37
  / 69 (Yuria Longsword) and 43 / 131 / 493 (Dim Tree Spirit's Armor) at
  DUO, TRI and TET. None of these is stored at a common position in the
  blocks of those levels (as u16, u32, u64 or f32), and a scan of all 772
  tables on client 3464 finds none of the three runs at any row spacing up
  to 200 bytes. The client
  reads them through `ToClient_GetCronStoneStaticStatus`, which suggests a
  table of its own. It is not `cronenchant.bss`: despite the name, that file
  is the Caphras enhancement table ([cronenchant](../bss/cronenchant_bss.md)).
- The client Lua (`window/enchant/panel_widget_enchant_main_all`) names the
  concepts this file feeds: `ToClient_GetNeedMaterialItemStaticStatus`,
  `ToClient_GetPerfectEnchantEndurancePenalty`,
  `ToClient_GetTargetReducedEnduranceWhenFail`,
  `ToClient_GetTargetEnchantDownRate` and the danger types `Safe`,
  `Gradedown`, `Broken` and `DownAndBroken`.
- The layout follows
  [bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor/blob/HEAD/FORMATS.md)
  (section 5, and `internal/tables/enchant.go`), checked against these files.
  The stream itself, the success rate at `+0x29`, the lane stats, the two
  strings, the tail and the aid items hold. Some claims do not:
  - It reads `+0x04` to `+0x17` as five u32 values. They are the level (u8),
    the material (u32), the material count (u64), the perfect count (u64) and
    `black_count_for_item_market` (u64).
  - It calls the 25 floats at `+0x42` AP per species. The sheet places max
    MP, HP and MP recovery, weight and the socket count there, and the rest
    is 0 in every block.
  - It says durability goes "base 100 → PRI 120 / DUO 140 / TRI 160 / TET 180
    / PEN 200". That holds only for some lines, see above.
  - It calls `+0x3E` max HP, "0 unless the DSL carries `HP_UP(n)`". Max HP
    holds (Checked on bdocodex), the `HP_UP` rule does not: 832 blocks have
    `HP_UP` in the script and store `0`, 865 store a value with no or a
    different `HP_UP`.
  - It calls the dice strings accuracy dice. The dice are the AP roll (Kzarka
    Gauntlet PRI `1D5+85`, AP 86 to 90); the f32 after each one is the
    accuracy.

## Field Names

The names follow the `Enchant_Weapon`, `Enchant_Armor`, `Enchant_Accessory`, `Enchant_Servant`, `Enchant_Cash`, `Enchant_LifeEquipment` and `Enchant_Equipment` sheets of the version 1784 server datasheets (one layout of 105 columns, keyed by `Index` and `Enchant`), which share 27,761 (key, level) blocks with client 3473. Matched value by value at every offset outside the strings:

| Column | Field | Equal (non-zero rows) |
| ------ | ----- | --------------------- |
| `BlackCountForItemMarket` | `black_count_for_item_market` | 22,365 of 22,561 |
| `RecoverMaxEndurance` | `recover_max_endurance` | 24,076 of 24,076 |
| `VariedMaxMP` | `varied_max_mp` | 1,224 of 1,257 |
| `VariedRecovHP` | `varied_recov_hp` | 332 of 332 |
| `VariedRecovMP` | `varied_recov_mp` | 61 of 61 |
| `VariedPossessableWeight` | `varied_possessable_weight` | 1,312 of 1,536 |
| `Socket` | `socket_count` | 12,927 of 15,917 |
| `AddedDDD`, `AddedRDD`, `AddedMDD` | lane stat 0, melee, ranged and magic | 6,536 of 6,751 (`AddedDDD`) |
| `SkillNo` | high half of `skill_key` | 16,569 of 16,569 |
| `IsNotifyWorld` | `is_notify_world` | 3,001 of 3,196 |
| `EnchantType` | `fail_result` | 16,373 of 17,132 |
| `ItemMarketAddedPrice` | `item_market_added_price` | 395 of 395 (`1150000`; empty rows store 1,000,000) |
| `MarketFilter1`, `MarketFilter2` | `market_filter_1`, `market_filter_2` | 20,022 of 20,023, 825 of 825 |
| `LifeMainType`, `LifeSubType`, `LifeStat` | the three life fields | 1,451 of 1,451, 1,778 of 1,778, 2,043 of 2,049 |
| `GroupLevel` | `group_level` | 14,345 of 14,362 |
| `NewPerfectEnchantItemKey`, `NewPerfectEnchantItemCount`, `NewPerfectEnchantDecraseMaxEndurance` | the three `new_perfect_enchant_*` fields | 2,005 of 2,005, 2,131 of 2,131, 2,178 of 2,178 |
| `PreventCronCount` | `prevent_cron_count` | 3,103 of 3,153 |
| `AdJustStrenght`, `AdJustSpeed` | `adjust_strength`, `adjust_speed` | 110 of 130 each |
| `VariedMaxFood` | `varied_max_food` | 466 of 513 |
| `VariedCannonCoolTime` | `varied_cannon_cool_time` | 44 of 44 |
| `Cronable`, `GuildRental` | `is_cronable`, `is_guild_rental` | 16 of 16, 991 of 991 |
| `NeedPerfectEnchantStack` | `need_perfect_enchant_stack` | 7 of 7 |

The rest of the gap between columns is later rebalancing; the file sets several flags on more blocks than the sheet (`is_cronable` on 610). `AdJustStrenght` and `AdJustSpeed` hold the same value on every row, so their order, and the all-zero `AdJustHealth` after them, follow the sheet's column order. The sheet's `ItemProtecter` (`45077` J's Hammer of Loyalty, `45078` J's Hammer of Precision and others) is one of the `aid_item_ids` on 401 of its 404 rows; the file lists up to three.

Against the client 1784 file the same sheets agree lane by lane. `DHIT`, `RHIT` and `MHIT` equal the accuracy on all 18,856 non-zero cells, and `AddedDDD`, `AddedRDD` and `AddedMDD` equal lane stat 0 on 17,585 of 17,639. The other 54 are enchant keys 12193 to 12195, levels 0 to 5, where the file is 1 lower. The dice agree everywhere, except that 512 lanes have a plain `0` in the sheet and `1D1` in the file, which gives AP 1.

Checked in the game code of client 1784: the loader of the `Enchant_*` sheets stores each column at a fixed place in the record, and the binary reader fills the same places in the order of Layout 6. That names lane stat 1 (`HiddenMonsterDDD`, `HiddenMonsterDPV`, `HiddenPcDDD`), the three reservation rates, the dice and accuracy columns of Lane Dice and the `defense` columns. Lane stats 2 to 6 have no sheet column and come from the file only. The newer layouts keep the same fields in the same order, so the names carry over.

The same check names the fields that are `0` in every block of client 1784: `do_not_cron_key` (`DoNotCronKey`), `tribe` and the seven rates after it, `varied_suspension` (`VariedSuspension`), `varied_swim_speed_rate` (`VariedSwimSpeedRate`), `enchant_stack_only_one` (`EnchantStackOnlyOne`) and the cannon columns `VariedCannonAccuracy`, `VariedCannonMaxLength` and `VariedCannonMaxAngle`. Three fields have no column:

- `total_black_count_for_item_market` (earlier `unknown_21`, my name) is filled in by the server after loading, with the running total of `BlackCountForItemMarket` over the levels, for the market price.
- `damage_rate` (earlier `unknown_old_30`) is the scale of the dice roll in millionths, 1,000,000 for 100%. The field of the same name after the defenses of [experience.bss](../bss/experience_bss.md) and [servantexperience.dbss](servantexperience_dbss.md) holds the same value in the same place.
- `text_no` is the row number the client looks the text up with.

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::EnchantStaticStatus` holds `_enchantNeedItemKey`, `_enchantNeedItemCount`, `_perfectEnchantNeedItemCount`, `_enchantNeedCountForItemMarket`, the success, broken and down rates, `_maxEndurance`, `_reduceMaxEnduranceAtFail`, `_recoverMaxEndurance`, `_reduceMaxEnduranceAtPerfectEnchant`, `_variedHp`, `_variedMp`, the regen values, the tribe, critical, luck and speed values, `_variedPossessableWeight`, `_variedSuspension`, `_socketCount`, the dice, the added damage, the min, max and average damage, `_pv`, `_dv`, `_skillKey`, `_description`, `_isNotifyWorld`, `_enchantType` and `_itemMarketAddedPricePercent`, in the order the fixed part and the bytes after the script store them.

`black_count_for_item_market` is the `BlackCountForItemMarket` column, the 2016 `_enchantNeedCountForItemMarket`. It is neither the Cron Stone count nor the Ancient Anvil count: Dim Tree Spirit's Armor needs 43, 131 and 493 Cron Stones at DUO, TRI and TET (bdocodex), and Garmoth's Ancient Anvil guide lists 15 for a TET Blackstar main weapon going to PEN, where Blackstar Longsword (enchant key 84) stores 3,670. The anvil counts are in [guaranteeenchantss.dbss](guaranteeenchantss_dbss.md). Kzarka Gauntlet stores 11, 12, 35, 182 and 1,330 for PRI to PEN.

## Soft Cap

`success_rate_soft_cap` is the success rate up to which a failstack counts in
full. In the game code of client 1784, behind `ToClient_getEnchantSuccessRate`:

1. The base is the smaller of the success rate and this value.
2. Each failstack adds 10% of the base until the rate reaches this value.
3. Each one after that adds 2% of the success rate, up to 900,000 (90%).

The default is 700,000 (70%). The same code lowers it by level on two kinds of
items:

| Items                                                   | Level 2 | Level 3 | Level 4 | Level 5 and up |
| ------------------------------------------------------- | ------- | ------- | ------- | -------------- |
| Enchanted with a copy of themselves, or on a fixed list | 500,000 | 400,000 | 300,000 | 200,000        |
| Season items                                            | 550,000 | 450,000 | 350,000 | 280,000        |

No sheet column holds these values. The name is mine, no source has one.

## Open Questions

### Which Bytes `unknown_4e` Gained

Client 3012 added 4 zero bytes to the 68 of Layout 8 and client 3561 another 8. All are `0`, on every
client from 2171 to 3561, so the data does not show between which stats they sit.

The 8 bytes of client 3561 probably end the block of three speed rates, just
before `varied_possessable_weight`. The Stat Body of
[experience.bss](../bss/experience_bss.md#the-two-speeds-of-client-3561) stores two such
blocks, and that client added 8 bytes after each.

For the 4 bytes of client 3012, one lead is the mount skill learning rate:
clients 3002 and 3012 differ in the Lua getter
`getVehicleLearnSkillAddRateFromEquip`, which only the newer one calls. No block
stores a value there, so this is not confirmed.

### What `+0x31` Holds on Newer Clients

`+0x31` is `EnchantDownRate` on client 1784, but from client 3326 on the
downgrade rate is at `+0x2D`. Against the enchant sheets of the version 1784
server datasheets, 2,289 blocks of client 3464 hold 100% at `+0x2D` where
`EnchantDownRate` is 1,000,000, and none of the 86 blocks with an
`EnchantBrokenRate` has a value there. `+0x31` is `0` in every block, also on the
accessories that break, so the data does not show whether it is the broken rate
now.
