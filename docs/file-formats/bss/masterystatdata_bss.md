# `{alchemy,collecting,cooking,fishing,hunting,sail,training}statdata.bss` and `manufacturingstat.bss` Format

## Purpose

The life skill mastery tables: for each mastery step, the bonuses that the
Life Skill tab tooltips show. Eight files share the layout and differ only
in the fields after the mastery value and in the number of row groups:

| File                     | Life skill | Row groups      | Row size | Fields after mastery |
| ------------------------ | ---------- | --------------- | -------- | -------------------- |
| `fishingstatdata.bss`    | Fishing    | 1               | 8        | 1                    |
| `cookingstatdata.bss`    | Cooking    | 1               | 24       | 5                    |
| `huntingstatdata.bss`    | Hunting    | 1               | 36       | 8                    |
| `alchemystatdata.bss`    | Alchemy    | 1               | 40       | 9                    |
| `sailstatdata.bss`       | Sailing    | 1               | 44       | 2 and 8 listed       |
| `trainingstatdata.bss`   | Training   | 1               | 16       | 3                    |
| `collectingstatdata.bss` | Gathering  | one per type    | 36       | 8                    |
| `manufacturingstat.bss`  | Processing | one per type    | 16       | 2                    |

The six single-group files step by 50 mastery from 3000 down to 0. The
gathering table does the same once per gathering type; the processing table
runs up from 1 to 2999 once per processing type.

The Gathering and Processing mastery that life levels give is in
[`commonlifestatdata.bss`](commonlifestatdata_bss.md), which has its own
layout.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes  | Records                                | Row bytes |
| ------ | -------------- | ------------------------ | ------ | -------------------------------------- | --------- |
| 2      | 2726 and later | `alchemystatdata.bss`    | 2,460  | 61 Alchemy Row                         | 40        |
| 2      | 2726 and later | `collectingstatdata.bss` | 15,464 | 19 Gathering Group, 427 Gathering Row  | 36        |
| 2      | 2726 and later | `cookingstatdata.bss`    | 1,484  | 61 Cooking Row                         | 24        |
| 2      | 2726 and later | `fishingstatdata.bss`    | 508    | 61 Fishing Row                         | 8         |
| 2      | 2726 and later | `huntingstatdata.bss`    | 2,216  | 61 Hunting Row                         | 36        |
| 2      | 2726 and later | `manufacturingstat.bss`  | 7,340  | 7 Processing Group, 456 Processing Row | 16        |
| 2      | 2726 and later | `sailstatdata.bss`       | 2,704  | 61 Sailing Row                         | 44        |
| 2      | 2726 and later | `trainingstatdata.bss`   | 996    | 61 Training Row                        | 16        |
| 1      | 946 to 2717    | `alchemystatdata.bss`    | 1,414  | 41 Alchemy Row                         | 34        |
| 1      | 946 to 2717    | `collectingstatdata.bss` | 10,412 | 16 Gathering Group, 287 Gathering Row  | 36        |
| 1      | 946 to 2717    | `cookingstatdata.bss`    | 1,004  | 41 Cooking Row                         | 24        |
| 1      | 946 to 2717    | `fishingstatdata.bss`    | 348    | 41 Fishing Row                         | 8         |
| 1      | 946 to 2717    | `huntingstatdata.bss`    | 1,496  | 41 Hunting Row                         | 36        |
| 1      | 946 to 2717    | `manufacturingstat.bss`  | 6,380  | 7 Processing Group, 396 Processing Row | 16        |
| 1      | 946 to 2717    | `sailstatdata.bss`       | 1,824  | 41 Sailing Row                         | 44        |
| 1      | 946 to 2717    | `trainingstatdata.bss`   | 676    | 41 Training Row                        | 16        |

| Layout | File                     | Known             | Unknown    |
| ------ | ------------------------ | ----------------- | ---------- |
| 2      | `alchemystatdata.bss`    | 2,460 B (100.0%)  | 0 B (0.0%) |
| 2      | `collectingstatdata.bss` | 15,464 B (100.0%) | 0 B (0.0%) |
| 2      | `cookingstatdata.bss`    | 1,484 B (100.0%)  | 0 B (0.0%) |
| 2      | `fishingstatdata.bss`    | 508 B (100.0%)    | 0 B (0.0%) |
| 2      | `huntingstatdata.bss`    | 2,216 B (100.0%)  | 0 B (0.0%) |
| 2      | `manufacturingstat.bss`  | 7,340 B (100.0%)  | 0 B (0.0%) |
| 2      | `sailstatdata.bss`       | 2,704 B (100.0%)  | 0 B (0.0%) |
| 2      | `trainingstatdata.bss`   | 996 B (100.0%)    | 0 B (0.0%) |
| 1      | `alchemystatdata.bss`    | 1,414 B (100.0%)  | 0 B (0.0%) |
| 1      | `collectingstatdata.bss` | 10,412 B (100.0%) | 0 B (0.0%) |
| 1      | `cookingstatdata.bss`    | 1,004 B (100.0%)  | 0 B (0.0%) |
| 1      | `fishingstatdata.bss`    | 348 B (100.0%)    | 0 B (0.0%) |
| 1      | `huntingstatdata.bss`    | 1,496 B (100.0%)  | 0 B (0.0%) |
| 1      | `manufacturingstat.bss`  | 6,380 B (100.0%)  | 0 B (0.0%) |
| 1      | `sailstatdata.bss`       | 1,824 B (100.0%)  | 0 B (0.0%) |
| 1      | `trainingstatdata.bss`   | 676 B (100.0%)    | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `7e12a7659233`  |
| 3561   | Layout 2             | `7e12a7659233`  |
| 3537   | Layout 2             | `7e12a7659233`  |
| 3483   | Layout 2             | `7e12a7659233`  |
| 3482   | Layout 2             | `7e12a7659233`  |
| 3474   | Layout 2             | `7e12a7659233`  |
| 3473   | Layout 2             | `7e12a7659233`  |
| 3464   | Layout 2             | `7e12a7659233`  |
| 3458   | Layout 2             | `7e12a7659233`  |
| 3454   | Layout 2             | `7e12a7659233`  |
| 3444   | Layout 2             | `7e12a7659233`  |
| 3435   | Layout 2             | `7e12a7659233`  |
| 3426   | Layout 2             | `7e12a7659233`  |
| 3418   | Layout 2             | `7e12a7659233`  |
| 3412   | Layout 2             | `7e12a7659233`  |
| 3402   | Layout 2             | `7e12a7659233`  |
| 3396   | Layout 2             | `7e12a7659233`  |
| 3387   | Layout 2             | `7e12a7659233`  |
| 3381   | Layout 2             | `7e12a7659233`  |
| 3373   | Layout 2             | `7e12a7659233`  |
| 3364   | Layout 2             | `7e12a7659233`  |
| 3356   | Layout 2             | `7e12a7659233`  |
| 3349   | Layout 2             | `7e12a7659233`  |
| 3342   | Layout 2             | `7e12a7659233`  |
| 3335   | Layout 2             | `7e12a7659233`  |
| 3326   | Layout 2             | `7e12a7659233`  |
| 3321   | Layout 2             | `7e12a7659233`  |
| 3314   | Layout 2             | `7e12a7659233`  |
| 3303   | Layout 2             | `7e12a7659233`  |
| 3302   | Layout 2             | `7e12a7659233`  |
| 3293   | Layout 2             | `7e12a7659233`  |
| 3283   | Layout 2             | `7e12a7659233`  |
| 3275   | Layout 2             | `7e12a7659233`  |
| 3267   | Layout 2             | `7e12a7659233`  |
| 3258   | Layout 2             | `7e12a7659233`  |
| 3251   | Layout 2             | `7e12a7659233`  |
| 3242   | Layout 2             | `7e12a7659233`  |
| 3235   | Layout 2             | `7e12a7659233`  |
| 3229   | Layout 2             | `7e12a7659233`  |
| 3212   | Layout 2             | `7e12a7659233`  |
| 3203   | Layout 2             | `7e12a7659233`  |
| 3193   | Layout 2             | `7e12a7659233`  |
| 3186   | Layout 2             | `7e12a7659233`  |
| 3177   | Layout 2             | `7e12a7659233`  |
| 3169   | Layout 2             | `7e12a7659233`  |
| 3158   | Layout 2             | `7e12a7659233`  |
| 3151   | Layout 2             | `7e12a7659233`  |
| 3144   | Layout 2             | `7e12a7659233`  |
| 3133   | Layout 2             | `7e12a7659233`  |
| 3125   | Layout 2             | `7e12a7659233`  |
| 3118   | Layout 2             | `7e12a7659233`  |
| 3111   | Layout 2             | `7e12a7659233`  |
| 3103   | Layout 2             | `7e12a7659233`  |
| 3095   | Layout 2             | `7e12a7659233`  |
| 3086   | Layout 2             | `7e12a7659233`  |
| 3072   | Layout 2             | `7e12a7659233`  |
| 3062   | Layout 2             | `7e12a7659233`  |
| 3052   | Layout 2             | `7e12a7659233`  |
| 3045   | Layout 2             | `7e12a7659233`  |
| 3037   | Layout 2             | `7e12a7659233`  |
| 3030   | Layout 2             | `7e12a7659233`  |
| 3021   | Layout 2             | `7e12a7659233`  |
| 3012   | Layout 2             | `7e12a7659233`  |
| 3002   | Layout 2             | `7e12a7659233`  |
| 2995   | Layout 2             | `7e12a7659233`  |
| 2987   | Layout 2             | `7e12a7659233`  |
| 2978   | Layout 2             | `7e12a7659233`  |
| 2970   | Layout 2             | `7e12a7659233`  |
| 2959   | Layout 2             | `7e12a7659233`  |
| 2951   | Layout 2             | `7e12a7659233`  |
| 2942   | Layout 2             | `7e12a7659233`  |
| 2935   | Layout 2             | `7e12a7659233`  |
| 2932   | Layout 2             | `7e12a7659233`  |
| 2923   | Layout 2             | `7e12a7659233`  |
| 2919   | Layout 2             | `7e12a7659233`  |
| 2907   | Layout 2             | `7e12a7659233`  |
| 2900   | Layout 2             | `7e12a7659233`  |
| 2891   | Layout 2             | `7e12a7659233`  |
| 2882   | Layout 2             | `7e12a7659233`  |
| 2872   | Layout 2             | `7e12a7659233`  |
| 2863   | Layout 2             | `7e12a7659233`  |
| 2855   | Layout 2             | `7e12a7659233`  |
| 2849   | Layout 2             | `7e12a7659233`  |
| 2844   | Layout 2             | `7e12a7659233`  |
| 2834   | Layout 2             | `7e12a7659233`  |
| 2825   | Layout 2             | `7e12a7659233`  |
| 2819   | Layout 2             | `7e12a7659233`  |
| 2811   | Layout 2             | `7e12a7659233`  |
| 2803   | Layout 2             | `7e12a7659233`  |
| 2794   | Layout 2             | `7e12a7659233`  |
| 2783   | Layout 2             | `7e12a7659233`  |
| 2774   | Layout 2             | `7e12a7659233`  |
| 2765   | Layout 2             | `7e12a7659233`  |
| 2756   | Layout 2             | `7e12a7659233`  |
| 2750   | Layout 2             | `7e12a7659233`  |
| 2743   | Layout 2             | `7e12a7659233`  |
| 2736   | Layout 2             | `7e12a7659233`  |
| 2726   | Layout 2             | `7e12a7659233`  |
| 2717   | Layout 1             | `7e12a7659233`  |
| 2709   | Layout 1             | `7e12a7659233`  |
| 2703   | Layout 1             | `7e12a7659233`  |
| 2695   | Layout 1             | `7e12a7659233`  |
| 2684   | Layout 1             | `7e12a7659233`  |
| 2672   | Layout 1             | `7e12a7659233`  |
| 2665   | Layout 1             | `7e12a7659233`  |
| 2657   | Layout 1             | `7e12a7659233`  |
| 2649   | Layout 1             | `7e12a7659233`  |
| 2644   | Layout 1             | `7e12a7659233`  |
| 2637   | Layout 1             | `7e12a7659233`  |
| 2629   | Layout 1             | `7e12a7659233`  |
| 2619   | Layout 1             | `7e12a7659233`  |
| 2612   | Layout 1             | `7e12a7659233`  |
| 2606   | Layout 1             | `7e12a7659233`  |
| 2602   | Layout 1             | `7e12a7659233`  |
| 2601   | Layout 1             | `7e12a7659233`  |
| 2592   | Layout 1             | `7e12a7659233`  |
| 2583   | Layout 1             | `7e12a7659233`  |
| 2575   | Layout 1             | `7e12a7659233`  |
| 2567   | Layout 1             | `7e12a7659233`  |
| 2560   | Layout 1             | `7e12a7659233`  |
| 2553   | Layout 1             | `7e12a7659233`  |
| 2545   | Layout 1             | `7e12a7659233`  |
| 2538   | Layout 1             | `7e12a7659233`  |
| 2529   | Layout 1             | `7e12a7659233`  |
| 2519   | Layout 1             | `7e12a7659233`  |
| 2513   | Layout 1             | `7e12a7659233`  |
| 2510   | Layout 1             | `7e12a7659233`  |
| 2507   | Layout 1             | `7e12a7659233`  |
| 2503   | Layout 1             | `7e12a7659233`  |
| 2498   | Layout 1             | `7e12a7659233`  |
| 2492   | Layout 1             | `7e12a7659233`  |
| 2487   | Layout 1             | `7e12a7659233`  |
| 2480   | Layout 1             | `7e12a7659233`  |
| 2474   | Layout 1             | `7e12a7659233`  |
| 2468   | Layout 1             | `7e12a7659233`  |
| 2460   | Layout 1             | `7e12a7659233`  |
| 2453   | Layout 1             | `7e12a7659233`  |
| 2444   | Layout 1             | `7e12a7659233`  |
| 2438   | Layout 1             | `7e12a7659233`  |
| 2434   | Layout 1             | `7e12a7659233`  |
| 2429   | Layout 1             | `7e12a7659233`  |
| 2421   | Layout 1             | `7e12a7659233`  |
| 2414   | Layout 1             | `7e12a7659233`  |
| 2407   | Layout 1             | `7e12a7659233`  |
| 2401   | Layout 1             | `7e12a7659233`  |
| 2397   | Layout 1             | `7e12a7659233`  |
| 2393   | Layout 1             | `7e12a7659233`  |
| 2384   | Layout 1             | `7e12a7659233`  |
| 2378   | Layout 1             | `7e12a7659233`  |
| 2372   | Layout 1             | `7e12a7659233`  |
| 2358   | Layout 1             | `7e12a7659233`  |
| 2352   | Layout 1             | `7e12a7659233`  |
| 2347   | Layout 1             | `7e12a7659233`  |
| 2343   | Layout 1             | `7e12a7659233`  |
| 2335   | Layout 1             | `7e12a7659233`  |
| 2327   | Layout 1             | `7e12a7659233`  |
| 2324   | Layout 1             | `7e12a7659233`  |
| 2319   | Layout 1             | `7e12a7659233`  |
| 2313   | Layout 1             | `7e12a7659233`  |
| 2308   | Layout 1             | `7e12a7659233`  |
| 2302   | Layout 1             | `7e12a7659233`  |
| 2295   | Layout 1             | `7e12a7659233`  |
| 2290   | Layout 1             | `7e12a7659233`  |
| 2284   | Layout 1             | `7e12a7659233`  |
| 2276   | Layout 1             | `7e12a7659233`  |
| 2269   | Layout 1             | `7e12a7659233`  |
| 2259   | Layout 1             | `7e12a7659233`  |
| 2250   | Layout 1             | `7e12a7659233`  |
| 2243   | Layout 1             | `7e12a7659233`  |
| 2235   | Layout 1             | `7e12a7659233`  |
| 2229   | Layout 1             | `7e12a7659233`  |
| 2224   | Layout 1             | `7e12a7659233`  |
| 2218   | Layout 1             | `7e12a7659233`  |
| 2215   | Layout 1             | `7e12a7659233`  |
| 2207   | Layout 1             | `7e12a7659233`  |
| 2203   | Layout 1             | `7e12a7659233`  |
| 2196   | Layout 1             | `7e12a7659233`  |
| 2192   | Layout 1             | `7e12a7659233`  |
| 2189   | Layout 1             | `7e12a7659233`  |
| 2183   | Layout 1             | `7e12a7659233`  |
| 2179   | Layout 1             | `7e12a7659233`  |
| 2171   | Layout 1             | `7e12a7659233`  |
| 2163   | Layout 1             | `7e12a7659233`  |
| 2156   | Layout 1             | `7e12a7659233`  |
| 2151   | Layout 1             | `7e12a7659233`  |
| 2147   | Layout 1             | `7e12a7659233`  |
| 2142   | Layout 1             | `7e12a7659233`  |
| 2138   | Layout 1             | `7e12a7659233`  |
| 2134   | Layout 1             | `7e12a7659233`  |
| 2130   | Layout 1             | `7e12a7659233`  |
| 2122   | Layout 1             | `7e12a7659233`  |
| 2107   | Layout 1             | `7e12a7659233`  |
| 2098   | Layout 1             | `7e12a7659233`  |
| 2089   | Layout 1             | `7e12a7659233`  |
| 2081   | Layout 1             | `7e12a7659233`  |
| 2073   | Layout 1             | `7e12a7659233`  |
| 2067   | Layout 1             | `7e12a7659233`  |
| 2063   | Layout 1             | `7e12a7659233`  |
| 2059   | Layout 1             | `7e12a7659233`  |
| 2052   | Layout 1             | `7e12a7659233`  |
| 2044   | Layout 1             | `7e12a7659233`  |
| 2039   | Layout 1             | `7e12a7659233`  |
| 2032   | Layout 1             | `7e12a7659233`  |
| 2025   | Layout 1             | `7e12a7659233`  |
| 2011   | Layout 1             | `7e12a7659233`  |
| 2005   | Layout 1             | `7e12a7659233`  |
| 2000   | Layout 1             | `7e12a7659233`  |
| 1996   | Layout 1             | `7e12a7659233`  |
| 1991   | Layout 1             | `7e12a7659233`  |
| 1985   | Layout 1             | `7e12a7659233`  |
| 1980   | Layout 1             | `7e12a7659233`  |
| 1969   | Layout 1             | `7e12a7659233`  |
| 1964   | Layout 1             | `7e12a7659233`  |
| 1958   | Layout 1             | `7e12a7659233`  |
| 1950   | Layout 1             | `7e12a7659233`  |
| 1945   | Layout 1             | `7e12a7659233`  |
| 1937   | Layout 1             | `7e12a7659233`  |
| 1933   | Layout 1             | `7e12a7659233`  |
| 1927   | Layout 1             | `7e12a7659233`  |
| 1921   | Layout 1             | `7e12a7659233`  |
| 1914   | Layout 1             | `7e12a7659233`  |
| 1908   | Layout 1             | `7e12a7659233`  |
| 1897   | Layout 1             | `7e12a7659233`  |
| 1892   | Layout 1             | `7e12a7659233`  |
| 1886   | Layout 1             | `7e12a7659233`  |
| 1881   | Layout 1             | `7e12a7659233`  |
| 1871   | Layout 1             | `7e12a7659233`  |
| 1866   | Layout 1             | `7e12a7659233`  |
| 1862   | Layout 1             | `7e12a7659233`  |
| 1854   | Layout 1             | `7e12a7659233`  |
| 1846   | Layout 1             | `7e12a7659233`  |
| 1838   | Layout 1             | `7e12a7659233`  |
| 1832   | Layout 1             | `7e12a7659233`  |
| 1826   | Layout 1             | `7e12a7659233`  |
| 1822   | Layout 1             | `7e12a7659233`  |
| 1818   | Layout 1             | `7e12a7659233`  |
| 1804   | Layout 1             | `7e12a7659233`  |
| 1794   | Layout 1             | `7e12a7659233`  |
| 1790   | Layout 1             | `7e12a7659233`  |
| 1784   | Layout 1             | `7e12a7659233`  |
| 1774   | Layout 1             | `7e12a7659233`  |
| 1771   | Layout 1             | `7e12a7659233`  |
| 1762   | Layout 1             | `7e12a7659233`  |
| 1759   | Layout 1             | `7e12a7659233`  |
| 1754   | Layout 1             | `7e12a7659233`  |
| 1749   | Layout 1             | `7e12a7659233`  |
| 1743   | Layout 1             | `7e12a7659233`  |
| 1737   | Layout 1             | `7e12a7659233`  |
| 1731   | Layout 1             | `7e12a7659233`  |
| 1725   | Layout 1             | `7e12a7659233`  |
| 1717   | Layout 1             | `7e12a7659233`  |
| 1710   | Layout 1             | `7e12a7659233`  |
| 1704   | Layout 1             | `7e12a7659233`  |
| 1698   | Layout 1             | `7e12a7659233`  |
| 1690   | Layout 1             | `7e12a7659233`  |
| 1685   | Layout 1             | `7e12a7659233`  |
| 1680   | Layout 1             | `7e12a7659233`  |
| 1674   | Layout 1             | `7e12a7659233`  |
| 1668   | Layout 1             | `7e12a7659233`  |
| 1659   | Layout 1             | `7e12a7659233`  |
| 1649   | Layout 1             | `7e12a7659233`  |
| 1642   | Layout 1             | `7e12a7659233`  |
| 1636   | Layout 1             | `7e12a7659233`  |
| 1628   | Layout 1             | `7e12a7659233`  |
| 1622   | Layout 1             | `7e12a7659233`  |
| 1614   | Layout 1             | `7e12a7659233`  |
| 1608   | Layout 1             | `7e12a7659233`  |
| 1602   | Layout 1             | `7e12a7659233`  |
| 1598   | Layout 1             | `7e12a7659233`  |
| 1594   | Layout 1             | `7e12a7659233`  |
| 1590   | Layout 1             | `7e12a7659233`  |
| 1587   | Layout 1             | `7e12a7659233`  |
| 1584   | Layout 1             | `7e12a7659233`  |
| 1579   | Layout 1             | `7e12a7659233`  |
| 1572   | Layout 1             | `7e12a7659233`  |
| 1565   | Layout 1             | `7e12a7659233`  |
| 1559   | Layout 1             | `7e12a7659233`  |
| 1554   | Layout 1             | `7e12a7659233`  |
| 1547   | Layout 1             | `7e12a7659233`  |
| 1537   | Layout 1             | `7e12a7659233`  |
| 1529   | Layout 1             | `7e12a7659233`  |
| 1524   | Layout 1             | `7e12a7659233`  |
| 1519   | Layout 1             | `7e12a7659233`  |
| 1509   | Layout 1             | `7e12a7659233`  |
| 1506   | Layout 1             | `7e12a7659233`  |
| 1504   | Layout 1             | `7e12a7659233`  |
| 1500   | Layout 1             | `7e12a7659233`  |
| 1493   | Layout 1             | `7e12a7659233`  |
| 1489   | Layout 1             | `7e12a7659233`  |
| 1485   | Layout 1             | `7e12a7659233`  |
| 1481   | Layout 1             | `7e12a7659233`  |
| 1474   | Layout 1             | `7e12a7659233`  |
| 1466   | Layout 1             | `7e12a7659233`  |
| 1462   | Layout 1             | `7e12a7659233`  |
| 1459   | Layout 1             | `7e12a7659233`  |
| 1453   | Layout 1             | `7e12a7659233`  |
| 1450   | Layout 1             | `7e12a7659233`  |
| 1445   | Layout 1             | `7e12a7659233`  |
| 1439   | Layout 1             | `7e12a7659233`  |
| 1433   | Layout 1             | `7e12a7659233`  |
| 1430   | Layout 1             | `7e12a7659233`  |
| 1426   | Layout 1             | `7e12a7659233`  |
| 1421   | Layout 1             | `7e12a7659233`  |
| 1417   | Layout 1             | `7e12a7659233`  |
| 1416   | Layout 1             | `7e12a7659233`  |
| 1409   | Layout 1             | `7e12a7659233`  |
| 1405   | Layout 1             | `7e12a7659233`  |
| 1401   | Layout 1             | `7e12a7659233`  |
| 1396   | Layout 1             | `7e12a7659233`  |
| 1391   | Layout 1             | `7e12a7659233`  |
| 1390   | Layout 1             | `7e12a7659233`  |
| 1386   | Layout 1             | `7e12a7659233`  |
| 1381   | Layout 1             | `7e12a7659233`  |
| 1379   | Layout 1             | `7e12a7659233`  |
| 1372   | Layout 1             | `7e12a7659233`  |
| 1366   | Layout 1             | `7e12a7659233`  |
| 1364   | Layout 1             | `7e12a7659233`  |
| 1363   | Layout 1             | `7e12a7659233`  |
| 1360   | Layout 1             | `7e12a7659233`  |
| 1358   | Layout 1             | `7e12a7659233`  |
| 1355   | Layout 1             | `7e12a7659233`  |
| 1351   | Layout 1             | `7e12a7659233`  |
| 1348   | Layout 1             | `7e12a7659233`  |
| 1346   | Layout 1             | `7e12a7659233`  |
| 1341   | Layout 1             | `7e12a7659233`  |
| 1340   | Layout 1             | `7e12a7659233`  |
| 1338   | Layout 1             | `7e12a7659233`  |
| 1335   | Layout 1             | `7e12a7659233`  |
| 1333   | Layout 1             | `7e12a7659233`  |
| 1329   | Layout 1             | `7e12a7659233`  |
| 1327   | Layout 1             | `7e12a7659233`  |
| 1324   | Layout 1             | `7e12a7659233`  |
| 1321   | Layout 1             | `7e12a7659233`  |
| 1319   | Layout 1             | `7e12a7659233`  |
| 1318   | Layout 1             | `7e12a7659233`  |
| 1316   | Layout 1             | `7e12a7659233`  |
| 1313   | Layout 1             | `7e12a7659233`  |
| 1311   | Layout 1             | `7e12a7659233`  |
| 1309   | Layout 1             | `7e12a7659233`  |
| 1304   | Layout 1             | `7e12a7659233`  |
| 1292   | Layout 1             | `7e12a7659233`  |
| 1286   | Layout 1             | `7e12a7659233`  |
| 1280   | Layout 1             | `7e12a7659233`  |
| 1276   | Layout 1             | `7e12a7659233`  |
| 1267   | Layout 1             | `7e12a7659233`  |
| 1261   | Layout 1             | `7e12a7659233`  |
| 1256   | Layout 1             | `7e12a7659233`  |
| 1250   | Layout 1             | `7e12a7659233`  |
| 1246   | Layout 1             | `7e12a7659233`  |
| 1239   | Layout 1             | `7e12a7659233`  |
| 1230   | Layout 1             | `7e12a7659233`  |
| 1226   | Layout 1             | `7e12a7659233`  |
| 1220   | Layout 1             | `7e12a7659233`  |
| 1217   | Layout 1             | `7e12a7659233`  |
| 1211   | Layout 1             | `7e12a7659233`  |
| 1210   | Layout 1             | `7e12a7659233`  |
| 1208   | Layout 1             | `7e12a7659233`  |
| 1203   | Layout 1             | `7e12a7659233`  |
| 1197   | Layout 1             | `7e12a7659233`  |
| 1194   | Layout 1             | `7e12a7659233`  |
| 1192   | Layout 1             | `7e12a7659233`  |
| 1187   | Layout 1             | `7e12a7659233`  |
| 1183   | Layout 1             | `7e12a7659233`  |
| 1177   | Layout 1             | `7e12a7659233`  |
| 1173   | Layout 1             | `7e12a7659233`  |
| 1167   | Layout 1             | `7e12a7659233`  |
| 1164   | Layout 1             | `7e12a7659233`  |
| 1156   | Layout 1             | `7e12a7659233`  |
| 1149   | Layout 1             | `7e12a7659233`  |
| 1144   | Layout 1             | `7e12a7659233`  |
| 1137   | Layout 1             | `7e12a7659233`  |
| 1132   | Layout 1             | `7e12a7659233`  |
| 1127   | Layout 1             | `7e12a7659233`  |
| 1122   | Layout 1             | `7e12a7659233`  |
| 1118   | Layout 1             | `7e12a7659233`  |
| 1114   | Layout 1             | `7e12a7659233`  |
| 1109   | Layout 1             | `7e12a7659233`  |
| 1102   | Layout 1             | `7e12a7659233`  |
| 1096   | Layout 1             | `7e12a7659233`  |
| 1088   | Layout 1             | `7e12a7659233`  |
| 1081   | Layout 1             | `7e12a7659233`  |
| 1076   | Layout 1             | `7e12a7659233`  |
| 1069   | Layout 1             | `7e12a7659233`  |
| 1064   | Layout 1             | `7e12a7659233`  |
| 1058   | Layout 1             | `7e12a7659233`  |
| 1051   | Layout 1             | `7e12a7659233`  |
| 1044   | Layout 1             | `7e12a7659233`  |
| 1036   | Layout 1             | `7e12a7659233`  |
| 1026   | Layout 1             | `7e12a7659233`  |
| 1016   | Layout 1             | `7e12a7659233`  |
| 1009   | Layout 1             | `7e12a7659233`  |
| 1005   | Layout 1             | `7e12a7659233`  |
| 1000   | Layout 1             | `7e12a7659233`  |
| 998    | Layout 1             | `7e12a7659233`  |
| 990    | Layout 1             | `7e12a7659233`  |
| 979    | Layout 1             | `7e12a7659233`  |
| 972    | Layout 1             | `7e12a7659233`  |
| 963    | Layout 1             | `7e12a7659233`  |
| 955    | Layout 1             | `7e12a7659233`  |
| 946    | Layout 1             | `7e12a7659233`  |
| 938    | No documented layout | `7e12a7659233`  |
| 927    | No documented layout | `7e12a7659233`  |
| 911    | No documented layout | `7e12a7659233`  |
| 904    | No documented layout | `7e12a7659233`  |
| 899    | No documented layout | `7e12a7659233`  |
| 894    | No documented layout | `7e12a7659233`  |
| 885    | No documented layout | `7e12a7659233`  |
| 879    | No documented layout | `7e12a7659233`  |
| 872    | No documented layout | `7e12a7659233`  |
| 864    | No documented layout | `7e12a7659233`  |
| 855    | No documented layout | `7e12a7659233`  |
| 853    | No documented layout | `7e12a7659233`  |
| 845    | No documented layout | `7e12a7659233`  |
| 837    | No documented layout | `7e12a7659233`  |
| 829    | No documented layout | `7e12a7659233`  |
| 822    | No documented layout | `7e12a7659233`  |
| 814    | No documented layout | `7e12a7659233`  |
| 805    | No documented layout | `7e12a7659233`  |
| 794    | No documented layout | `7e12a7659233`  |
| 787    | No documented layout | `7e12a7659233`  |
| 780    | No documented layout | `7e12a7659233`  |
| 771    | No documented layout | `7e12a7659233`  |
| 760    | No documented layout | `7e12a7659233`  |
| 748    | No documented layout | `7e12a7659233`  |
| 741    | No documented layout | `7e12a7659233`  |
| 736    | No documented layout | `7e12a7659233`  |
| 731    | No documented layout | `7e12a7659233`  |
| 723    | No documented layout | `7e12a7659233`  |
| 711    | No documented layout | `7e12a7659233`  |
| 707    | No documented layout | `7e12a7659233`  |
| 697    | No documented layout | `7e12a7659233`  |
| 689    | No documented layout | `7e12a7659233`  |
| 683    | No documented layout | `7e12a7659233`  |
| 678    | No file              | `7e12a7659233`  |
| 670    | No file              | `7e12a7659233`  |
| 661    | No file              | `7e12a7659233`  |
| 656    | No file              | `7e12a7659233`  |
| 652    | No file              | `7e12a7659233`  |
| 643    | No file              | `7e12a7659233`  |
| 637    | No file              | `7e12a7659233`  |
| 630    | No file              | `7e12a7659233`  |
| 627    | No file              | `7e12a7659233`  |
| 621    | No file              | `7e12a7659233`  |
| 617    | No file              | `7e12a7659233`  |
| 615    | No file              | `7e12a7659233`  |
| 606    | No file              | `7e12a7659233`  |
| 599    | No file              | `7e12a7659233`  |
| 592    | No file              | `7e12a7659233`  |
| 586    | No file              | `7e12a7659233`  |
| 577    | No file              | `7e12a7659233`  |
| 569    | No file              | `7e12a7659233`  |
| 561    | No file              | `7e12a7659233`  |
| 554    | No file              | `7e12a7659233`  |
| 542    | No file              | `7e12a7659233`  |
| 532    | No file              | `7e12a7659233`  |
| 531    | No file              | `7e12a7659233`  |
| 526    | No file              | `7e12a7659233`  |
| 521    | No file              | `7e12a7659233`  |
| 517    | No file              | `7e12a7659233`  |
| 510    | No file              | `7e12a7659233`  |
| 508    | No file              | `7e12a7659233`  |
| 504    | No file              | `7e12a7659233`  |
| 497    | No file              | `7e12a7659233`  |
| 491    | No file              | `7e12a7659233`  |
| 485    | No file              | `7e12a7659233`  |
| 478    | No file              | `7e12a7659233`  |
| 472    | No file              | `7e12a7659233`  |
| 466    | No file              | `7e12a7659233`  |
| 457    | No file              | `7e12a7659233`  |
| 452    | No file              | `7e12a7659233`  |
| 449    | No file              | `7e12a7659233`  |
| 435    | No file              | `7e12a7659233`  |

<!-- versions:end -->

## Companion Files

None. The files are self-contained. All multi-byte values are little-endian.

## Layout 2

Each of the eight files has its own top-level table: `### File Layout` is
`fishingstatdata.bss`, and the other seven files have a table under their
own name.

Every row opens with `mastery`, the f32 mastery threshold: `3000.0` down to
`0.0` in steps of 50 on client 3464; `1.0` up to `2999.0` in
`manufacturingstat.bss`. The fields after it are u32 rates unless noted,
with `1,000,000` = 100%. `PaGlobalFunc_GlobalUtil_RoundRateToSecondPoint` in
`global_util_ui.luac` turns a rate into the tooltip percent:
floor((rate + 50) / 100) / 100, two decimals.

The field names are the members the Life Skill tab script reads,
`HandleEventOnOut_CharInfoLife_All_LifeType_Tooltip` in
`panel_characterinfo_life_all_2.luac` (decompiled with unluac), from the
`ToClient_get*StatStaticStatus()` wrapper of each skill. The tooltip text
is the LOC type 37 row of the `LUA_CHARACTERINFO_LIFE_*_DESC*` key in
`stringtable.bss`.

### File Layout

The PABR layout of [`blizzardregioninfo.bss`](blizzardregioninfo_bss.md):
fixed rows, an empty string table and the 8-byte trailer. The rows come in
groups, each with its own row count; a single-group file is the plain PABR
table. The six single-group files (`fishingstatdata.bss` here, and
`cookingstatdata.bss`, `huntingstatdata.bss`, `alchemystatdata.bss`,
`sailstatdata.bss`, `trainingstatdata.bss` below) differ only in the row
type.

| Offset         | Type               | Field        | Notes                                           |
| -------------- | ------------------ | ------------ | ----------------------------------------------- |
| `+0x00`        | char[4]            | magic        | ASCII `PABR`                                    |
| `+0x04`        | u32                | count        | Number of rows; `61` on client 3464             |
| `+0x08`        | Fishing Row[count] | rows         | See Fishing Row                                 |
| `rows+0x00`    | u32                | string_count | Always `0`                                      |
| `rows+0x04`    | u32                | table_start  | Offset of `string_count`, where the rows end    |
| `rows+0x08`    | u32                | zero         | Always `0`                                      |

### Fishing Row (8 bytes)

| Offset  | Type | Field   | Notes                                                    |
| ------- | ---- | ------- | -------------------------------------------------------- |
| `+0x00` | f32  | mastery | Mastery threshold                                        |
| `+0x04` | u32  | rate    | `_rate`, "Prize Catch Fish Rate" (`LUA_CHARACTERINFO_LIFE_FISHINGSTAT_DESC`) |

### `cookingstatdata.bss`

| Offset         | Type               | Field        | Notes                                           |
| -------------- | ------------------ | ------------ | ----------------------------------------------- |
| `+0x00`        | char[4]            | magic        | ASCII `PABR`                                    |
| `+0x04`        | u32                | count        | Number of rows; `61` on client 3464             |
| `+0x08`        | Cooking Row[count] | rows         | See Cooking Row                                 |
| `rows+0x00`    | u32                | string_count | Always `0`                                      |
| `rows+0x04`    | u32                | table_start  | Offset of `string_count`, where the rows end    |
| `rows+0x08`    | u32                | zero         | Always `0`                                      |

### Cooking Row (24 bytes)

| Offset  | Type | Field                      | Notes                                         |
| ------- | ---- | -------------------------- | --------------------------------------------- |
| `+0x00` | f32  | mastery                    | Mastery threshold                             |
| `+0x04` | u32  | speed_cook_rate            | `_speedCookRate`, "Chance of mass cooking activating" |
| `+0x08` | u32  | basic_max_drop_rate        | `_basicMaxDropRate`, "Chance of max dishes"   |
| `+0x0C` | u32  | add_critical_drop_rate     | `_addCriticalDropRate`, "Chance of cooking higher grade dish" |
| `+0x10` | u32  | add_critical_max_drop_rate | `_addCriticalMaxDropRate`, "Chance of cooking max higher grade dishes" |
| `+0x14` | u32  | add_royal_trade_bonus      | `_addRoyalTradeBonus`, Imperial Delivery "Extra Profit" |

The tooltip reads the five members in this order and fills `rate1` to `rate4`
of `LUA_CHARACTERINFO_LIFE_COOK_DESC_1` and `rate1` of `_DESC_2` with them.
Two facts from the data fit the order: `+0x08` and `+0x10`, the two "max"
fields, hold the same value in every row on client 3464, and `+0x14` equals
the Alchemy `add_royal_trade_bonus` in every row. The in-game tooltip at
Cooking Mastery 595 shows 21.16%, 6.76%, 2.25%, 6.76% and 24.60%, the
mastery 550 row in this order (client 3464).

### `huntingstatdata.bss`

| Offset         | Type               | Field        | Notes                                           |
| -------------- | ------------------ | ------------ | ----------------------------------------------- |
| `+0x00`        | char[4]            | magic        | ASCII `PABR`                                    |
| `+0x04`        | u32                | count        | Number of rows; `61` on client 3464             |
| `+0x08`        | Hunting Row[count] | rows         | See Hunting Row                                 |
| `rows+0x00`    | u32                | string_count | Always `0`                                      |
| `rows+0x04`    | u32                | table_start  | Offset of `string_count`, where the rows end    |
| `rows+0x08`    | u32                | zero         | Always `0`                                      |

### Hunting Row (36 bytes)

| Offset  | Type | Field                 | Notes                                                               |
| ------- | ---- | --------------------- | ------------------------------------------------------------------- |
| `+0x00` | f32  | mastery               | Mastery threshold                                                   |
| `+0x04` | u32  | add_drop_rate_0       | `0` on every row from client 911 on                                 |
| `+0x08` | u32  | hunting_rate          | "Chance of butchering more items", the sheet's `AddDropCountRate_0` |
| `+0x0C` | u32  | add_drop_rate_1       | `0` on every row from client 911 on                                 |
| `+0x10` | u32  | add_drop_count_rate_1 | `0` on every row from client 911 on                                 |
| `+0x14` | u32  | add_drop_rate_2       | `0` on every row from client 911 on                                 |
| `+0x18` | u32  | add_drop_count_rate_2 | `0` on every row from client 911 on                                 |
| `+0x1C` | u32  | add_drop_rate_3       | `0` on every row from client 911 on                                 |
| `+0x20` | u32  | add_drop_count_rate_3 | `0` on every row from client 911 on                                 |

The hunting tooltip shows one mastery value, `ToClient_getHuntingRate()`, in
`LUA_CHARACTERINFO_LIFE_HUNTING_DESC`; there is no hunting static status
wrapper in the Lua. `+0x08` is the only field that is not 0 from client 911
on, so it takes the getter's name. The row holds four (drop rate, quantity)
pairs like the Gathering Row. Clients 853 to 885 fill all four, clients 894
to 904 the first. The in-game tooltip at Hunting Mastery 405 shows
"Chance of butchering more items: +43.91%", the mastery 400 row's `439,091`
(client 3464).

### `alchemystatdata.bss`

| Offset         | Type               | Field        | Notes                                           |
| -------------- | ------------------ | ------------ | ----------------------------------------------- |
| `+0x00`        | char[4]            | magic        | ASCII `PABR`                                    |
| `+0x04`        | u32                | count        | Number of rows; `61` on client 3464             |
| `+0x08`        | Alchemy Row[count] | rows         | See Alchemy Row                                 |
| `rows+0x00`    | u32                | string_count | Always `0`                                      |
| `rows+0x04`    | u32                | table_start  | Offset of `string_count`, where the rows end    |
| `rows+0x08`    | u32                | zero         | Always `0`                                      |

### Alchemy Row (40 bytes)

| Offset  | Type | Field                 | Notes                                                    |
| ------- | ---- | --------------------- | -------------------------------------------------------- |
| `+0x00` | f32  | mastery               | Mastery threshold                                        |
| `+0x04` | u32  | basic_max_drop_rate   | `_basicMaxDropRate`, "Chance of max products"            |
| `+0x08` | u32  | add_royal_trade_bonus | `_addRoyalTradeBonus`, Imperial Delivery "Extra Profit"  |
| `+0x0C` | u32  | event_drop_key_1      | `15690` in every row of every client, see Open Questions |
| `+0x10` | u32  | event_drop_rate_0     | `getEventDropRateForTooltip(0)`. `1,000,000` in every row on client 3464. The sheet's `SelectRate1` |
| `+0x14` | u32  | event_drop_key_2      | `15691` in every row of every client, see Open Questions |
| `+0x18` | u32  | event_drop_rate_1     | `getEventDropRateForTooltip(1)`, special item share. The sheet's `SelectRate2` |
| `+0x1C` | u32  | event_drop_key_3      | `15692` in every row of every client, see Open Questions |
| `+0x20` | u32  | event_drop_rate_2     | `getEventDropRateForTooltip(2)`, rare item share. The sheet's `SelectRate3` |
| `+0x24` | u32  | event_drop_rate       | `_eventDropRate`, chance of an extra item                |

The tooltip splits `event_drop_rate` into the three "Chance of extra ...
items" lines of `LUA_CHARACTERINFO_LIFE_ALCHEMY_DESC_1`:

```text
basic   = event_drop_rate * (1 - share_2) * (1 - share_1)
special = event_drop_rate * (1 - share_2) * share_1
rare    = event_drop_rate * share_2
```

and rounds them with `PaGlobalFunc_GlobalUtil_RoundRateToThridPoint`
(floor((rate + 5) / 10) / 1000, three decimals). Share 0 is read but not
used. The handler stores the three results as `extra_basic_item_rate`,
`extra_special_item_rate` and `extra_rare_item_rate`.

The tooltip reads `_basicMaxDropRate` first and `_addRoyalTradeBonus` last,
so the read order does not match the file here. `+0x08` is the royal trade
bonus because it equals the Cooking `add_royal_trade_bonus` in every row; the
Lua describes both as the Imperial Delivery "Extra Profit". Of `+0x04` and
`+0x24`, `+0x04` is 0 at mastery 0 and has the shape and size of the Cooking
`basic_max_drop_rate` (`500,000` against `611,524` at mastery 2000), while
`+0x24` is `3,000` at mastery 0 like the event shares, which are not 0 there
either (`150,000` and `20,000`).

### `sailstatdata.bss`

| Offset         | Type               | Field        | Notes                                           |
| -------------- | ------------------ | ------------ | ----------------------------------------------- |
| `+0x00`        | char[4]            | magic        | ASCII `PABR`                                    |
| `+0x04`        | u32                | count        | Number of rows; `61` on client 3464             |
| `+0x08`        | Sailing Row[count] | rows         | See Sailing Row                                 |
| `rows+0x00`    | u32                | string_count | Always `0`                                      |
| `rows+0x04`    | u32                | table_start  | Offset of `string_count`, where the rows end    |
| `rows+0x08`    | u32                | zero         | Always `0`                                      |

### Sailing Row (variable: 12 bytes + values)

| Offset  | Type | Field   | Notes                                                    |
| ------- | ---- | ------- | -------------------------------------------------------- |
| `+0x00` | f32  | mastery | Mastery threshold                                        |
| `+0x04` | f32  | add_pv  | Mastery / 50 on every client (`60.0` at 3000). No Lua reads it |
| `+0x08` | u32  | value_count | `8` from client 1338 on, `4` before                      |
| `+0x0C` | u32[value_count] | varied_stats | One value per `CppEnums.ServantStatType`, see below      |

The handler stores each value under its own name:

| Index | Field              | Notes                                                       |
| ----- | ------------------ | ----------------------------------------------------------- |
| 0     | `acceleration`     | `getVariedStatByIndex(0)`, "Accel."                         |
| 1     | `max_move_speed`   | `getVariedStatByIndex(1)`, "Speed"                          |
| 2     | `cornering_speed`  | `getVariedStatByIndex(2)`, "Turn"                           |
| 3     | `brake_speed`      | `getVariedStatByIndex(3)`, "Brake"                          |
| 4     | `cannon_cool_time` | Mastery / 50 on client 3464, not a rate                     |
| 5     | `cannon_accuracy`  | The same as `cannon_cool_time` on every row of every client |
| 6     | `max_length`       | Same values as `cannon_cool_time` on client 3464            |
| 7     | `max_angle`        | Same values as `cannon_cool_time` on client 3464            |

The eight values follow `CppEnums.ServantStatType` in
`global_define_cpp_enum.luac`: `Type_Acceleration` 0, `Type_MaxMoveSpeed` 1,
`Type_CorneringSpeed` 2, `Type_BrakeSpeed` 3, `Type_CannonCoolTime` 4,
`Type_CannonAccuracy` 5, `Type_MaxLength` 6, `Type_MaxAngle` 7. The Life
Skill tab and `panel_window_shipinfo_all_1.luac` /
`panel_window_shipinfo_renewal_all_1.luac` read index 0 as acceleration and
1 as speed, the enum order. `PaGlobal_SailStatToolTip` in
`panel_window_servantinfo_workership.luac` reads index 0 for speed and 1 for
acceleration. All four are equal in every row on client 3464, so the shown
values do not depend on it. No Lua reads indices 4 to 7. The cannon code uses
the values by index: it shortens the reload time by index 4 and divides the
spread of a shot by index 5, checked in the game code of client 1784.

Clients 904 to 1335 store four values, so their row is 28 bytes. On client
1338 the values 4, 5 and 7 are rates (`200,000` at 2000) and value 6 is the
mastery itself.

The four rates match `LUA_CHARACTERINFO_LIFE_SAILSTAT_DESC_1`: +0.5% per 50
mastery up to 2000 and +0.25% per 50 above, `250,000` (25%) at 3000.

### `trainingstatdata.bss`

| Offset         | Type                | Field        | Notes                                           |
| -------------- | ------------------- | ------------ | ----------------------------------------------- |
| `+0x00`        | char[4]             | magic        | ASCII `PABR`                                    |
| `+0x04`        | u32                 | count        | Number of rows; `61` on client 3464             |
| `+0x08`        | Training Row[count] | rows         | See Training Row                                |
| `rows+0x00`    | u32                 | string_count | Always `0`                                      |
| `rows+0x04`    | u32                 | table_start  | Offset of `string_count`, where the rows end    |
| `rows+0x08`    | u32                 | zero         | Always `0`                                      |

### Training Row (16 bytes)

| Offset  | Type | Field                        | Notes                                                       |
| ------- | ---- | ---------------------------- | ----------------------------------------------------------- |
| `+0x00` | f32  | mastery                      | Mastery threshold                                           |
| `+0x04` | u32  | add_horse_capture_rate       | `_addHorseCaptureRate`, "Horse Capture Rate"; `437,500` at 3000 (client 3464) |
| `+0x08` | u32  | add_mating_rate              | `_addMatingRate`, "Chance of getting a higher tier horse from breeding or exchange"; rises by `10,000` every 200 mastery |
| `+0x0C` | u32  | add_vehicle_experience_rate  | `_addVehicleExperienceRate`, "Mount EXP"; `937,500` at 3000 |

The tooltip (`LUA_CHARACTERINFO_LIFE_TRAINING_DESC_1`) fills `rate1` to
`rate3` with capture rate, mount EXP and higher tier chance. The in-game
tooltip at Training Mastery 385 shows 3.84%, 5.62% and 2.00%: the mastery 350
row's `+0x04`, `+0x0C` and `+0x08` (client 3464).

### `collectingstatdata.bss`

| Offset     | Type                   | Field        | Notes                                           |
| ---------- | ---------------------- | ------------ | ----------------------------------------------- |
| `+0x00`    | char[4]                | magic        | ASCII `PABR`                                    |
| `+0x04`    | Gathering Group[..table_start] | groups       | Groups back to back until `table_start`         |
| `EOF-0x0C` | u32                    | string_count | Always `0`                                      |
| `EOF-0x08` | u32                    | table_start  | Offset of `string_count`, where the groups end  |
| `EOF-0x04` | u32                    | zero         | Always `0`                                      |

### Gathering Group (variable: 4 bytes + rows)

| Offset  | Type                 | Field | Notes                         |
| ------- | -------------------- | ----- | ----------------------------- |
| `+0x00` | u32                  | count | Number of rows in the group   |
| `+0x04` | Gathering Row[count] | rows  | `count` rows                  |

The group index, counted from 0, is the type `subType` that the Lua passes to
the table's getter (see [Gathering Row](#gathering-row-36-bytes) and
[Processing Row](#processing-row-16-bytes)). Group counts on client 3464:

| File                     | Groups | Group counts                           |
| ------------------------ | ------ | -------------------------------------- |
| six single-group files   | 1      | `61`                                   |
| `collectingstatdata.bss` | 19     | `0`, then `61` for groups 1 to 7, then `0` for groups 8 to 18 |
| `manufacturingstat.bss`  | 7      | `0`, then `76` for groups 1 to 6       |

The seven gathering groups are byte-identical on client 3464, and so are
the six processing groups.

### Gathering Row (36 bytes)

| Offset  | Type | Field                 | Notes                                                 |
| ------- | ---- | --------------------- | ----------------------------------------------------- |
| `+0x00` | f32  | mastery               | Mastery threshold                                     |
| `+0x04` | u32  | add_drop_rate_0       | `getCollectingStatAddDropRate(0)`, Basic Resources "Drop rate" |
| `+0x08` | u32  | add_drop_count_rate_0 | `getCollectingStatAddDropCountRate(0)`, Basic Resources "Quantity" |
| `+0x0C` | u32  | add_drop_rate_1       | Same getters with index 1, Special Resources          |
| `+0x10` | u32  | add_drop_count_rate_1 |                                                       |
| `+0x14` | u32  | add_drop_rate_2       | Same getters with index 2, Rare Resources             |
| `+0x18` | u32  | add_drop_count_rate_2 |                                                       |
| `+0x1C` | u32  | add_drop_rate_3       | The fourth pair, which the tooltip leaves out: `500,000` on every row from client 2134 on, other values on clients 837 to 2130 |
| `+0x20` | u32  | add_drop_count_rate_3 | `0` on every row from client 2134 on                  |

The gathering tooltip in `panel_characterinfo_life_all_2.luac` calls
`ToClient_LoadCollectingStatData(subType)` for the hovered gathering type,
then reads `ToClient_getCollectingStatAddDropRate(ii)` and
`ToClient_getCollectingStatAddDropCountRate(ii)` for `ii` = 0 to count - 2
into `LUA_COLLECTING_POWER_DESC_1` to `_3` ("Basic Resources", "Special
Resources", "Rare Resources", each with "Drop rate +{rate1}%" and "Quantity
+{rate2}%"). Three tiers read up to count - 2 leave a fourth entry, and the
32 bytes after the mastery hold four (drop rate, quantity) pairs.

The pairs read in row order, not as four drop rates followed by four
quantities. With pairs, all six tooltip values are 0 at mastery 0 and rise
with mastery, as `LUA_COLLECTING_POWER_DESC_MAIN` says ("Higher Gathering
Mastery increases the gathered drop rate and quantity of basic, special, and
rare resources"). Read as two arrays, the rare quantity would be `+0x1C`,
`500,000` (+50%) at every mastery including 0 (client 3464). The fourth pair
(`+0x1C`, `+0x20`) is constant and no Lua reads it. The in-game tooltips of
Lumbering, Fluid Collecting and Butchering at Gathering Mastery 440 show
Basic +80.00% / +50.49%, Special +25.25% / +12.62% and Rare +31.56% /
+10.52%, the mastery 400 row read as pairs (client 3464).

On client 3464 the basic drop rate is 0 at mastery 0 and 50 and `800,000`
(+80%) from 100 up; the other five values rise to 500%, 250%, 125%, 312.31%
and 105.80% at 3000.

The group index is the `subType`: the Life Skill tab names group `n` with
`_SUBLIFE_COLLECT_STRING[n]` in `panel_characterinfo_life_all.luac`, keys of
the `RESOURCE` sheet:

| Group | Key                                                  | Name (English LOC) |
| ----- | ---------------------------------------------------- | ------------------ |
| 1     | `PANEL_CHARACTERINFO_RENEW_WATERING_TITLE`            | Water Scooping     |
| 2     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_FELLING`      | Lumbering          |
| 3     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_SAP`          | Fluid Collecting   |
| 4     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_HOMMY`        | Hoe Gathering      |
| 5     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_SLAUGHTER`    | Butchering         |
| 6     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_TANNING`      | Tanning            |
| 7     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_MINING`       | Mining             |

The buff detail panel (`panel_characterinfo_buffdetail_all.luac`) passes
`__eCollectToolType_Axe` and the other tool types to the same
`ToClient_LoadCollectingStatData`, so the group index is also the
`CollectToolType`: `CppEnums.CollectToolTypeName` lists BareHands,
EmptyBottle, Axe, Syringe, Hoe, ButcheryKnife, SkinKnife and Pickax first,
and group 0 (bare hands) is empty. `LUA_COLLECTING_POWER_DESC_SUB_1` to `_7`
list the resources of each type ("Basic Resources: Timber, Plank, Log" for
group 2).

### `manufacturingstat.bss`

| Offset     | Type                    | Field        | Notes                                           |
| ---------- | ----------------------- | ------------ | ----------------------------------------------- |
| `+0x00`    | char[4]                 | magic        | ASCII `PABR`                                    |
| `+0x04`    | Processing Group[..table_start] | groups       | Groups back to back until `table_start`         |
| `EOF-0x0C` | u32                     | string_count | Always `0`                                      |
| `EOF-0x08` | u32                     | table_start  | Offset of `string_count`, where the groups end  |
| `EOF-0x04` | u32                     | zero         | Always `0`                                      |

### Processing Group (variable: 4 bytes + rows)

The same shape as the Gathering Group, with Processing Rows.

| Offset  | Type                  | Field | Notes                         |
| ------- | --------------------- | ----- | ----------------------------- |
| `+0x00` | u32                   | count | Number of rows in the group   |
| `+0x04` | Processing Row[count] | rows  | `count` rows                  |

### Processing Row (16 bytes)

| Offset  | Type | Field   | Notes                                                    |
| ------- | ---- | ------- | -------------------------------------------------------- |
| `+0x00` | f32  | mastery | Mastery threshold                                        |
| `+0x04` | u32  | reduction_time_rate | 1,000,000 x (1 - 10 / `count_rate`) in every row on client 3464, see Field Names |
| `+0x08` | i64  | count_rate | `ToClient_getManufacturingStatCountRate(subType)`, mass processing batches |

The processing tooltip fills `data2` of `LUA_MANUFACTURING_POWER_TOOLTIP_DESC`
("You can mass process {data2} batches of materials at once") with
`tostring(ToClient_getManufacturingStatCountRate(subType))`, and the
processing window (`panel_window_manufacture_all_2.luac`) puts the same
value in `LUA_MANUFACTURING_POWER_DESC` ("(Mass Process {count} times)").
`+0x08` is the only whole-number count in the row: `10` at mastery 1 up to
`315` at 2999 on client 3464. `+0x04` follows from it (`90,909` for 11
batches, `968,253` for 315), and no Lua reads a second processing value.

The rows run up: mastery `1.0`, then `19.0` to `779.0` in steps of 20, and
larger steps up to `2999.0` (client 3464). At Processing Mastery 480 every
type shows "(Mass Process 34 times)", the `479.0` row; the `499.0` row would
give 35, so the client takes the row at or below the mastery here too. The group index is the `subType`,
named by `_SUBLIFE_MANUFACTURE[n]`; the processing window passes its tab
index + 1:

| Group | Key                                                  | Name (English LOC) |
| ----- | ---------------------------------------------------- | ------------------ |
| 1     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_SHAKING`      | Shaking            |
| 2     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_GRIDING`      | Grinding           |
| 3     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_FIREWOOD`     | Chopping           |
| 4     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_DRYING`       | Drying             |
| 5     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_THINOUT`      | Filtering          |
| 6     | `PANEL_CHARACTERINFO_LIFEINFO_CRAFTTYPE_HEATING`      | Heating            |

## Layout 1

The three event drop keys of the Alchemy Row are u16, so the row is 34 bytes
and each later field sits 2, 4 or 6 bytes earlier. Only the Alchemy Row
differs from Layout 2.

### Alchemy Row (34 bytes)

| Offset  | Type | Field                 | Notes                                  |
| ------- | ---- | --------------------- | -------------------------------------- |
| `+0x00` | f32  | mastery               | Mastery threshold                      |
| `+0x04` | u32  | basic_max_drop_rate   |                                        |
| `+0x08` | u32  | add_royal_trade_bonus |                                        |
| `+0x0C` | u16  | event_drop_key_1      | `15690` in every row on client 1784    |
| `+0x0E` | u32  | event_drop_rate_0     |                                        |
| `+0x12` | u16  | event_drop_key_2      | `15691` in every row on client 1784    |
| `+0x14` | u32  | event_drop_rate_1     |                                        |
| `+0x18` | u16  | event_drop_key_3      | `15692` in every row on client 1784    |
| `+0x1A` | u32  | event_drop_rate_2     |                                        |
| `+0x1E` | u32  | event_drop_rate       |                                        |

## Field Names

The names the Lua does not give are sheet columns of the version 1784 server
datasheets. For the pairs of hunting and gathering they are `AddDropRate_0`
to `_3` and `AddDropCountRate_0` to `_3` of `HuntingStatData` and
`CollectingStatData`, for the alchemy keys `EventDropKey1` to `EventDropKey3`
of `AlchemyStatData`, and for processing `ReductionTimeRate` and `CountRate`
of `ManufacturingStatData`. The alchemy keys equal the sheet on 41 of 41 rows
and `CountRate` on 392 of 396. `ReductionTimeRate` equals it on 6 rows only,
so I checked that field in the game code of client 1784. `add_pv` is `AddPV`
of `SailStatData`, checked in the same way: the sheet holds three times the
file's value (`120` against `40.0` at 2000).

## Notes

- The handler is one class, `_bss/masterystatdata/handler.py`; the fields and
  columns of each file are a `MasteryTable` in `spec.py`. The two processing
  values are both columns. The type names
  resolve through the `stringtable.bss` key hashes stored in `sub_types.py`.
- The client takes the row at or below the player's mastery and does not
  interpolate: the in-game tooltips at Cooking 595, Hunting 405,
  Training 385, Gathering 440 and Processing 480 match the 550, 400, 350,
  400 and 479 rows exactly (client 3464); the 600 cooking row would give
  mass cooking 22.37% instead of 21.16%.
- Most curves change slope at mastery 2000: below it many values are perfect
  squares (Cooking `+0x0C` at 1200 is `78,400` = 280²), above it they rise by
  a fixed step per 50 mastery.
- The keys `15690`, `15691` and `15692` of the Alchemy rows are main groups of
  the `ItemMainGroup_Table` sheet that only the server has. The decompiled
  version 1784 server code rolls `EventDropRate`, then picks one group by the
  three rates and adds its items to the result. The sheet's comments call them
  the low, middle and high reward of a mini game: Black Stones and reagents,
  gold ingots and Cron Stones, and Caphras Stones with Sharp Black Crystal
  Shards. The client's `itemmaingroup.bss` holds none of the three (clients 1784
  and 3464).
- A gathering pair is for the sub group at the same place in the gathered
  object's main group (decompiled version 1784 server code). Pairs 0 to 2 are
  the basic, special and rare resources. The fourth is `ItemSubGroupKey3`, on
  that server a group of season items and a Pearl box, which the tooltip leaves
  out.
- bdo-data-extractor (`FORMATS.md`, "Life-skill mastery and level-effect
  tables") lists the eight shapes and the `1,000,000` = 100% scale, and calls
  the gathering pairs dropRate / quantityRate and the processing fields
  procRate / batchSize. The names here come from the client Lua instead.

- Clients before 946 have no layout here: `trainingstatdata.bss` has a
  24-byte row up to client 938, `manufacturingstat.bss` has no groups up to
  client 794, and `sailstatdata.bss` has a 32-byte row on clients 879 to 899.

## Open Questions

### What `add_pv` Adds

No Lua and no code I checked on client 1784 uses the value.

### The Gathering Groups 16 To 18

The group index is the tool type. Client 1784 has 15 groups and registers the
types 0 BareHands, 1 EmptyBottle, 2 Axe, 3 Syringe, 4 Hoe, 5 ButcheryKnife,
6 SkinKnife, 7 Pickax, 8 Tweezers, 9 Pray, 10 MagnifyingLens, 11 MassStone,
12 FishingChair, 13 Whip and 14 Oar. Clients 2134 and 2717 have 16 groups, which
fits the `Reserve` of the live client's `CppEnums.CollectToolTypeName`. The
types of the three groups after it are open.
