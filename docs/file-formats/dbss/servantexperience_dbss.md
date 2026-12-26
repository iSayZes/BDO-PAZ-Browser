# `servantexperience.dbss` Format

## Purpose

Level table of the mounts and ships (servants): one record per servant
character and level, with the EXP to the next level, max HP, stamina and
weight, the four movement stats and the dice that add a random bonus on each
level-up. Each record holds
the stat body of [experience.bss](../bss/experience_bss.md) in its middle. On client
3464 the file has 20,885 records for 418 servants.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes     | Records                                                              | Row bytes |
| ------ | -------------- | ------------------------------ | --------- | -------------------------------------------------------------------- | --------- |
| 6      | 3561 and later | `servantexperience.dbss`       | 8,996,326 | 21,495 Stat Body, 64,485 Attack, 64,485 Defense, 21,495 Level Record | 18        |
| 6      | 3561 and later | `servantexperienceoffset.dbss` | 343,924   | 21,495 Index Row                                                     | 16        |
| 5      | 3326 to 3537   | `servantexperience.dbss`       | 8,360,280 | 20,885 Stat Body, 62,655 Attack, 62,655 Defense, 20,885 Level Record | 18        |
| 5      | 3326 to 3537   | `servantexperienceoffset.dbss` | 250,624   | 20,885 Index Row                                                     | 12        |
| 4      | 3030 to 3321   | `servantexperience.dbss`       | 8,276,740 | 20,885 Stat Body, 62,655 Attack, 62,655 Defense, 20,885 Level Record | 18        |
| 4      | 3030 to 3321   | `servantexperienceoffset.dbss` | 250,624   | 20,885 Index Row                                                     | 12        |
| 3      | 2919 to 3021   | `servantexperience.dbss`       | 7,563,508 | 18,556 Stat Body, 55,668 Attack, 55,668 Defense, 18,556 Level Record | 18        |
| 3      | 2919 to 3021   | `servantexperienceoffset.dbss` | 222,676   | 18,556 Index Row                                                     | 12        |
| 2      | 1338 to 2907   | `servantexperience.dbss`       | 7,631,446 | 18,453 Stat Body, 55,359 Attack, 55,359 Defense, 18,453 Level Record | 18        |
| 2      | 1338 to 2907   | `servantexperienceoffset.dbss` | 221,440   | 18,453 Index Row                                                     | 12        |
| 1      | 1256 to 1335   | `servantexperience.dbss`       | 2,509,078 | 7,113 Stat Body, 21,339 Attack, 21,339 Defense, 7,113 Level Record   | 18        |
| 1      | 1256 to 1335   | `servantexperienceoffset.dbss` | 85,360    | 7,113 Index Row                                                      | 12        |

| Layout | File                           | Known               | Unknown          |
| ------ | ------------------------------ | ------------------- | ---------------- |
| 6      | `servantexperience.dbss`       | 8,222,506 B (91.4%) | 773,820 B (8.6%) |
| 6      | `servantexperienceoffset.dbss` | 343,924 B (100.0%)  | 0 B (0.0%)       |
| 5      | `servantexperience.dbss`       | 7,942,580 B (95.0%) | 417,700 B (5.0%) |
| 5      | `servantexperienceoffset.dbss` | 250,624 B (100.0%)  | 0 B (0.0%)       |
| 4      | `servantexperience.dbss`       | 7,942,580 B (96.0%) | 334,160 B (4.0%) |
| 4      | `servantexperienceoffset.dbss` | 250,624 B (100.0%)  | 0 B (0.0%)       |
| 3      | `servantexperience.dbss`       | 7,266,612 B (96.1%) | 296,896 B (3.9%) |
| 3      | `servantexperienceoffset.dbss` | 222,676 B (100.0%)  | 0 B (0.0%)       |
| 2      | `servantexperience.dbss`       | 7,336,198 B (96.1%) | 295,248 B (3.9%) |
| 2      | `servantexperienceoffset.dbss` | 221,440 B (100.0%)  | 0 B (0.0%)       |
| 1      | `servantexperience.dbss`       | 2,395,270 B (95.5%) | 113,808 B (4.5%) |
| 1      | `servantexperienceoffset.dbss` | 85,360 B (100.0%)   | 0 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 6 | `89f30ed2dc95`  |
| 3537   | Layout 5 | `89f30ed2dc95`  |
| 3483   | Layout 5 | `89f30ed2dc95`  |
| 3482   | Layout 5 | `89f30ed2dc95`  |
| 3474   | Layout 5 | `89f30ed2dc95`  |
| 3473   | Layout 5 | `89f30ed2dc95`  |
| 3464   | Layout 5 | `89f30ed2dc95`  |
| 3458   | Layout 5 | `89f30ed2dc95`  |
| 3454   | Layout 5 | `89f30ed2dc95`  |
| 3444   | Layout 5 | `89f30ed2dc95`  |
| 3435   | Layout 5 | `89f30ed2dc95`  |
| 3426   | Layout 5 | `89f30ed2dc95`  |
| 3418   | Layout 5 | `89f30ed2dc95`  |
| 3412   | Layout 5 | `89f30ed2dc95`  |
| 3402   | Layout 5 | `89f30ed2dc95`  |
| 3396   | Layout 5 | `89f30ed2dc95`  |
| 3387   | Layout 5 | `89f30ed2dc95`  |
| 3381   | Layout 5 | `89f30ed2dc95`  |
| 3373   | Layout 5 | `89f30ed2dc95`  |
| 3364   | Layout 5 | `89f30ed2dc95`  |
| 3356   | Layout 5 | `89f30ed2dc95`  |
| 3349   | Layout 5 | `89f30ed2dc95`  |
| 3342   | Layout 5 | `89f30ed2dc95`  |
| 3335   | Layout 5 | `89f30ed2dc95`  |
| 3326   | Layout 5 | `89f30ed2dc95`  |
| 3321   | Layout 4 | `89f30ed2dc95`  |
| 3314   | Layout 4 | `89f30ed2dc95`  |
| 3303   | Layout 4 | `89f30ed2dc95`  |
| 3302   | Layout 4 | `89f30ed2dc95`  |
| 3293   | Layout 4 | `89f30ed2dc95`  |
| 3283   | Layout 4 | `89f30ed2dc95`  |
| 3275   | Layout 4 | `89f30ed2dc95`  |
| 3267   | Layout 4 | `89f30ed2dc95`  |
| 3258   | Layout 4 | `89f30ed2dc95`  |
| 3251   | Layout 4 | `89f30ed2dc95`  |
| 3242   | Layout 4 | `89f30ed2dc95`  |
| 3235   | Layout 4 | `89f30ed2dc95`  |
| 3229   | Layout 4 | `89f30ed2dc95`  |
| 3212   | Layout 4 | `89f30ed2dc95`  |
| 3203   | Layout 4 | `89f30ed2dc95`  |
| 3193   | Layout 4 | `89f30ed2dc95`  |
| 3186   | Layout 4 | `89f30ed2dc95`  |
| 3177   | Layout 4 | `89f30ed2dc95`  |
| 3169   | Layout 4 | `89f30ed2dc95`  |
| 3158   | Layout 4 | `89f30ed2dc95`  |
| 3151   | Layout 4 | `89f30ed2dc95`  |
| 3144   | Layout 4 | `89f30ed2dc95`  |
| 3133   | Layout 4 | `89f30ed2dc95`  |
| 3125   | Layout 4 | `89f30ed2dc95`  |
| 3118   | Layout 4 | `89f30ed2dc95`  |
| 3111   | Layout 4 | `89f30ed2dc95`  |
| 3103   | Layout 4 | `89f30ed2dc95`  |
| 3095   | Layout 4 | `89f30ed2dc95`  |
| 3086   | Layout 4 | `89f30ed2dc95`  |
| 3072   | Layout 4 | `89f30ed2dc95`  |
| 3062   | Layout 4 | `89f30ed2dc95`  |
| 3052   | Layout 4 | `89f30ed2dc95`  |
| 3045   | Layout 4 | `89f30ed2dc95`  |
| 3037   | Layout 4 | `89f30ed2dc95`  |
| 3030   | Layout 4 | `89f30ed2dc95`  |
| 3021   | Layout 3 | `89f30ed2dc95`  |
| 3012   | Layout 3 | `89f30ed2dc95`  |
| 3002   | Layout 3 | `89f30ed2dc95`  |
| 2995   | Layout 3 | `89f30ed2dc95`  |
| 2987   | Layout 3 | `89f30ed2dc95`  |
| 2978   | Layout 3 | `89f30ed2dc95`  |
| 2970   | Layout 3 | `89f30ed2dc95`  |
| 2959   | Layout 3 | `89f30ed2dc95`  |
| 2951   | Layout 3 | `89f30ed2dc95`  |
| 2942   | Layout 3 | `89f30ed2dc95`  |
| 2935   | Layout 3 | `89f30ed2dc95`  |
| 2932   | Layout 3 | `89f30ed2dc95`  |
| 2923   | Layout 3 | `89f30ed2dc95`  |
| 2919   | Layout 3 | `89f30ed2dc95`  |
| 2907   | Layout 2 | `89f30ed2dc95`  |
| 2900   | Layout 2 | `89f30ed2dc95`  |
| 2891   | Layout 2 | `89f30ed2dc95`  |
| 2882   | Layout 2 | `89f30ed2dc95`  |
| 2872   | Layout 2 | `89f30ed2dc95`  |
| 2863   | Layout 2 | `89f30ed2dc95`  |
| 2855   | Layout 2 | `89f30ed2dc95`  |
| 2849   | Layout 2 | `89f30ed2dc95`  |
| 2844   | Layout 2 | `89f30ed2dc95`  |
| 2834   | Layout 2 | `89f30ed2dc95`  |
| 2825   | Layout 2 | `89f30ed2dc95`  |
| 2819   | Layout 2 | `89f30ed2dc95`  |
| 2811   | Layout 2 | `89f30ed2dc95`  |
| 2803   | Layout 2 | `89f30ed2dc95`  |
| 2794   | Layout 2 | `89f30ed2dc95`  |
| 2783   | Layout 2 | `89f30ed2dc95`  |
| 2774   | Layout 2 | `89f30ed2dc95`  |
| 2765   | Layout 2 | `89f30ed2dc95`  |
| 2756   | Layout 2 | `89f30ed2dc95`  |
| 2750   | Layout 2 | `89f30ed2dc95`  |
| 2743   | Layout 2 | `89f30ed2dc95`  |
| 2736   | Layout 2 | `89f30ed2dc95`  |
| 2726   | Layout 2 | `89f30ed2dc95`  |
| 2717   | Layout 2 | `89f30ed2dc95`  |
| 2709   | Layout 2 | `89f30ed2dc95`  |
| 2703   | Layout 2 | `89f30ed2dc95`  |
| 2695   | Layout 2 | `89f30ed2dc95`  |
| 2684   | Layout 2 | `89f30ed2dc95`  |
| 2672   | Layout 2 | `89f30ed2dc95`  |
| 2665   | Layout 2 | `89f30ed2dc95`  |
| 2657   | Layout 2 | `89f30ed2dc95`  |
| 2649   | Layout 2 | `89f30ed2dc95`  |
| 2644   | Layout 2 | `89f30ed2dc95`  |
| 2637   | Layout 2 | `89f30ed2dc95`  |
| 2629   | Layout 2 | `89f30ed2dc95`  |
| 2619   | Layout 2 | `89f30ed2dc95`  |
| 2612   | Layout 2 | `89f30ed2dc95`  |
| 2606   | Layout 2 | `89f30ed2dc95`  |
| 2602   | Layout 2 | `89f30ed2dc95`  |
| 2601   | Layout 2 | `89f30ed2dc95`  |
| 2592   | Layout 2 | `89f30ed2dc95`  |
| 2583   | Layout 2 | `89f30ed2dc95`  |
| 2575   | Layout 2 | `89f30ed2dc95`  |
| 2567   | Layout 2 | `89f30ed2dc95`  |
| 2560   | Layout 2 | `89f30ed2dc95`  |
| 2553   | Layout 2 | `89f30ed2dc95`  |
| 2545   | Layout 2 | `89f30ed2dc95`  |
| 2538   | Layout 2 | `89f30ed2dc95`  |
| 2529   | Layout 2 | `89f30ed2dc95`  |
| 2519   | Layout 2 | `89f30ed2dc95`  |
| 2513   | Layout 2 | `89f30ed2dc95`  |
| 2510   | Layout 2 | `89f30ed2dc95`  |
| 2507   | Layout 2 | `89f30ed2dc95`  |
| 2503   | Layout 2 | `89f30ed2dc95`  |
| 2498   | Layout 2 | `89f30ed2dc95`  |
| 2492   | Layout 2 | `89f30ed2dc95`  |
| 2487   | Layout 2 | `89f30ed2dc95`  |
| 2480   | Layout 2 | `89f30ed2dc95`  |
| 2474   | Layout 2 | `89f30ed2dc95`  |
| 2468   | Layout 2 | `89f30ed2dc95`  |
| 2460   | Layout 2 | `89f30ed2dc95`  |
| 2453   | Layout 2 | `89f30ed2dc95`  |
| 2444   | Layout 2 | `89f30ed2dc95`  |
| 2438   | Layout 2 | `89f30ed2dc95`  |
| 2434   | Layout 2 | `89f30ed2dc95`  |
| 2429   | Layout 2 | `89f30ed2dc95`  |
| 2421   | Layout 2 | `89f30ed2dc95`  |
| 2414   | Layout 2 | `89f30ed2dc95`  |
| 2407   | Layout 2 | `89f30ed2dc95`  |
| 2401   | Layout 2 | `89f30ed2dc95`  |
| 2397   | Layout 2 | `89f30ed2dc95`  |
| 2393   | Layout 2 | `89f30ed2dc95`  |
| 2384   | Layout 2 | `89f30ed2dc95`  |
| 2378   | Layout 2 | `89f30ed2dc95`  |
| 2372   | Layout 2 | `89f30ed2dc95`  |
| 2358   | Layout 2 | `89f30ed2dc95`  |
| 2352   | Layout 2 | `89f30ed2dc95`  |
| 2347   | Layout 2 | `89f30ed2dc95`  |
| 2343   | Layout 2 | `89f30ed2dc95`  |
| 2335   | Layout 2 | `89f30ed2dc95`  |
| 2327   | Layout 2 | `89f30ed2dc95`  |
| 2324   | Layout 2 | `89f30ed2dc95`  |
| 2319   | Layout 2 | `89f30ed2dc95`  |
| 2313   | Layout 2 | `89f30ed2dc95`  |
| 2308   | Layout 2 | `89f30ed2dc95`  |
| 2302   | Layout 2 | `89f30ed2dc95`  |
| 2295   | Layout 2 | `89f30ed2dc95`  |
| 2290   | Layout 2 | `89f30ed2dc95`  |
| 2284   | Layout 2 | `89f30ed2dc95`  |
| 2276   | Layout 2 | `89f30ed2dc95`  |
| 2269   | Layout 2 | `89f30ed2dc95`  |
| 2259   | Layout 2 | `89f30ed2dc95`  |
| 2250   | Layout 2 | `89f30ed2dc95`  |
| 2243   | Layout 2 | `89f30ed2dc95`  |
| 2235   | Layout 2 | `89f30ed2dc95`  |
| 2229   | Layout 2 | `89f30ed2dc95`  |
| 2224   | Layout 2 | `89f30ed2dc95`  |
| 2218   | Layout 2 | `89f30ed2dc95`  |
| 2215   | Layout 2 | `89f30ed2dc95`  |
| 2207   | Layout 2 | `89f30ed2dc95`  |
| 2203   | Layout 2 | `89f30ed2dc95`  |
| 2196   | Layout 2 | `89f30ed2dc95`  |
| 2192   | Layout 2 | `89f30ed2dc95`  |
| 2189   | Layout 2 | `89f30ed2dc95`  |
| 2183   | Layout 2 | `89f30ed2dc95`  |
| 2179   | Layout 2 | `89f30ed2dc95`  |
| 2171   | Layout 2 | `89f30ed2dc95`  |
| 2163   | Layout 2 | `89f30ed2dc95`  |
| 2156   | Layout 2 | `89f30ed2dc95`  |
| 2151   | Layout 2 | `89f30ed2dc95`  |
| 2147   | Layout 2 | `89f30ed2dc95`  |
| 2142   | Layout 2 | `89f30ed2dc95`  |
| 2138   | Layout 2 | `89f30ed2dc95`  |
| 2134   | Layout 2 | `89f30ed2dc95`  |
| 2130   | Layout 2 | `89f30ed2dc95`  |
| 2122   | Layout 2 | `89f30ed2dc95`  |
| 2107   | Layout 2 | `89f30ed2dc95`  |
| 2098   | Layout 2 | `89f30ed2dc95`  |
| 2089   | Layout 2 | `89f30ed2dc95`  |
| 2081   | Layout 2 | `89f30ed2dc95`  |
| 2073   | Layout 2 | `89f30ed2dc95`  |
| 2067   | Layout 2 | `89f30ed2dc95`  |
| 2063   | Layout 2 | `89f30ed2dc95`  |
| 2059   | Layout 2 | `89f30ed2dc95`  |
| 2052   | Layout 2 | `89f30ed2dc95`  |
| 2044   | Layout 2 | `89f30ed2dc95`  |
| 2039   | Layout 2 | `89f30ed2dc95`  |
| 2032   | Layout 2 | `89f30ed2dc95`  |
| 2025   | Layout 2 | `89f30ed2dc95`  |
| 2011   | Layout 2 | `89f30ed2dc95`  |
| 2005   | Layout 2 | `89f30ed2dc95`  |
| 2000   | Layout 2 | `89f30ed2dc95`  |
| 1996   | Layout 2 | `89f30ed2dc95`  |
| 1991   | Layout 2 | `89f30ed2dc95`  |
| 1985   | Layout 2 | `89f30ed2dc95`  |
| 1980   | Layout 2 | `89f30ed2dc95`  |
| 1969   | Layout 2 | `89f30ed2dc95`  |
| 1964   | Layout 2 | `89f30ed2dc95`  |
| 1958   | Layout 2 | `89f30ed2dc95`  |
| 1950   | Layout 2 | `89f30ed2dc95`  |
| 1945   | Layout 2 | `89f30ed2dc95`  |
| 1937   | Layout 2 | `89f30ed2dc95`  |
| 1933   | Layout 2 | `89f30ed2dc95`  |
| 1927   | Layout 2 | `89f30ed2dc95`  |
| 1921   | Layout 2 | `89f30ed2dc95`  |
| 1914   | Layout 2 | `89f30ed2dc95`  |
| 1908   | Layout 2 | `89f30ed2dc95`  |
| 1897   | Layout 2 | `89f30ed2dc95`  |
| 1892   | Layout 2 | `89f30ed2dc95`  |
| 1886   | Layout 2 | `89f30ed2dc95`  |
| 1881   | Layout 2 | `89f30ed2dc95`  |
| 1871   | Layout 2 | `89f30ed2dc95`  |
| 1866   | Layout 2 | `89f30ed2dc95`  |
| 1862   | Layout 2 | `89f30ed2dc95`  |
| 1854   | Layout 2 | `89f30ed2dc95`  |
| 1846   | Layout 2 | `89f30ed2dc95`  |
| 1838   | Layout 2 | `89f30ed2dc95`  |
| 1832   | Layout 2 | `89f30ed2dc95`  |
| 1826   | Layout 2 | `89f30ed2dc95`  |
| 1822   | Layout 2 | `89f30ed2dc95`  |
| 1818   | Layout 2 | `89f30ed2dc95`  |
| 1804   | Layout 2 | `89f30ed2dc95`  |
| 1794   | Layout 2 | `89f30ed2dc95`  |
| 1790   | Layout 2 | `89f30ed2dc95`  |
| 1784   | Layout 2 | `89f30ed2dc95`  |
| 1774   | Layout 2 | `89f30ed2dc95`  |
| 1771   | Layout 2 | `89f30ed2dc95`  |
| 1762   | Layout 2 | `89f30ed2dc95`  |
| 1759   | Layout 2 | `89f30ed2dc95`  |
| 1754   | Layout 2 | `89f30ed2dc95`  |
| 1749   | Layout 2 | `89f30ed2dc95`  |
| 1743   | Layout 2 | `89f30ed2dc95`  |
| 1737   | Layout 2 | `89f30ed2dc95`  |
| 1731   | Layout 2 | `89f30ed2dc95`  |
| 1725   | Layout 2 | `89f30ed2dc95`  |
| 1717   | Layout 2 | `89f30ed2dc95`  |
| 1710   | Layout 2 | `89f30ed2dc95`  |
| 1704   | Layout 2 | `89f30ed2dc95`  |
| 1698   | Layout 2 | `89f30ed2dc95`  |
| 1690   | Layout 2 | `89f30ed2dc95`  |
| 1685   | Layout 2 | `89f30ed2dc95`  |
| 1680   | Layout 2 | `89f30ed2dc95`  |
| 1674   | Layout 2 | `89f30ed2dc95`  |
| 1668   | Layout 2 | `89f30ed2dc95`  |
| 1659   | Layout 2 | `89f30ed2dc95`  |
| 1649   | Layout 2 | `89f30ed2dc95`  |
| 1642   | Layout 2 | `89f30ed2dc95`  |
| 1636   | Layout 2 | `89f30ed2dc95`  |
| 1628   | Layout 2 | `89f30ed2dc95`  |
| 1622   | Layout 2 | `89f30ed2dc95`  |
| 1614   | Layout 2 | `89f30ed2dc95`  |
| 1608   | Layout 2 | `89f30ed2dc95`  |
| 1602   | Layout 2 | `89f30ed2dc95`  |
| 1598   | Layout 2 | `89f30ed2dc95`  |
| 1594   | Layout 2 | `89f30ed2dc95`  |
| 1590   | Layout 2 | `89f30ed2dc95`  |
| 1587   | Layout 2 | `89f30ed2dc95`  |
| 1584   | Layout 2 | `89f30ed2dc95`  |
| 1579   | Layout 2 | `89f30ed2dc95`  |
| 1572   | Layout 2 | `89f30ed2dc95`  |
| 1565   | Layout 2 | `89f30ed2dc95`  |
| 1559   | Layout 2 | `89f30ed2dc95`  |
| 1554   | Layout 2 | `89f30ed2dc95`  |
| 1547   | Layout 2 | `89f30ed2dc95`  |
| 1537   | Layout 2 | `89f30ed2dc95`  |
| 1529   | Layout 2 | `89f30ed2dc95`  |
| 1524   | Layout 2 | `89f30ed2dc95`  |
| 1519   | Layout 2 | `89f30ed2dc95`  |
| 1509   | Layout 2 | `89f30ed2dc95`  |
| 1506   | Layout 2 | `89f30ed2dc95`  |
| 1504   | Layout 2 | `89f30ed2dc95`  |
| 1500   | Layout 2 | `89f30ed2dc95`  |
| 1493   | Layout 2 | `89f30ed2dc95`  |
| 1489   | Layout 2 | `89f30ed2dc95`  |
| 1485   | Layout 2 | `89f30ed2dc95`  |
| 1481   | Layout 2 | `89f30ed2dc95`  |
| 1474   | Layout 2 | `89f30ed2dc95`  |
| 1466   | Layout 2 | `89f30ed2dc95`  |
| 1462   | Layout 2 | `89f30ed2dc95`  |
| 1459   | Layout 2 | `89f30ed2dc95`  |
| 1453   | Layout 2 | `89f30ed2dc95`  |
| 1450   | Layout 2 | `89f30ed2dc95`  |
| 1445   | Layout 2 | `89f30ed2dc95`  |
| 1439   | Layout 2 | `89f30ed2dc95`  |
| 1433   | Layout 2 | `89f30ed2dc95`  |
| 1430   | Layout 2 | `89f30ed2dc95`  |
| 1426   | Layout 2 | `89f30ed2dc95`  |
| 1421   | Layout 2 | `89f30ed2dc95`  |
| 1417   | Layout 2 | `89f30ed2dc95`  |
| 1416   | Layout 2 | `89f30ed2dc95`  |
| 1409   | Layout 2 | `89f30ed2dc95`  |
| 1405   | Layout 2 | `89f30ed2dc95`  |
| 1401   | Layout 2 | `89f30ed2dc95`  |
| 1396   | Layout 2 | `89f30ed2dc95`  |
| 1391   | Layout 2 | `89f30ed2dc95`  |
| 1390   | Layout 2 | `89f30ed2dc95`  |
| 1386   | Layout 2 | `89f30ed2dc95`  |
| 1381   | Layout 2 | `89f30ed2dc95`  |
| 1379   | Layout 2 | `89f30ed2dc95`  |
| 1372   | Layout 2 | `89f30ed2dc95`  |
| 1366   | Layout 2 | `89f30ed2dc95`  |
| 1364   | Layout 2 | `89f30ed2dc95`  |
| 1363   | Layout 2 | `89f30ed2dc95`  |
| 1360   | Layout 2 | `89f30ed2dc95`  |
| 1358   | Layout 2 | `89f30ed2dc95`  |
| 1355   | Layout 2 | `89f30ed2dc95`  |
| 1351   | Layout 2 | `89f30ed2dc95`  |
| 1348   | Layout 2 | `89f30ed2dc95`  |
| 1346   | Layout 2 | `89f30ed2dc95`  |
| 1341   | Layout 2 | `89f30ed2dc95`  |
| 1340   | Layout 2 | `89f30ed2dc95`  |
| 1338   | Layout 2 | `89f30ed2dc95`  |
| 1335   | Layout 1 | `89f30ed2dc95`  |
| 1333   | Layout 1 | `89f30ed2dc95`  |
| 1329   | Layout 1 | `89f30ed2dc95`  |
| 1327   | Layout 1 | `89f30ed2dc95`  |
| 1324   | Layout 1 | `89f30ed2dc95`  |
| 1321   | Layout 1 | `89f30ed2dc95`  |
| 1319   | Layout 1 | `89f30ed2dc95`  |
| 1318   | Layout 1 | `89f30ed2dc95`  |
| 1316   | Layout 1 | `89f30ed2dc95`  |
| 1313   | Layout 1 | `89f30ed2dc95`  |
| 1311   | Layout 1 | `89f30ed2dc95`  |
| 1309   | Layout 1 | `89f30ed2dc95`  |
| 1304   | Layout 1 | `89f30ed2dc95`  |
| 1292   | Layout 1 | `89f30ed2dc95`  |
| 1286   | Layout 1 | `89f30ed2dc95`  |
| 1280   | Layout 1 | `89f30ed2dc95`  |
| 1276   | Layout 1 | `89f30ed2dc95`  |
| 1267   | No file  | `89f30ed2dc95`  |
| 1261   | No file  | `89f30ed2dc95`  |
| 1256   | Layout 1 | `89f30ed2dc95`  |
| 1250   | No file  | `89f30ed2dc95`  |
| 1246   | No file  | `89f30ed2dc95`  |
| 1239   | No file  | `89f30ed2dc95`  |
| 1230   | No file  | `89f30ed2dc95`  |
| 1226   | No file  | `89f30ed2dc95`  |
| 1220   | No file  | `89f30ed2dc95`  |
| 1217   | No file  | `89f30ed2dc95`  |
| 1211   | No file  | `89f30ed2dc95`  |
| 1210   | No file  | `89f30ed2dc95`  |
| 1208   | No file  | `89f30ed2dc95`  |
| 1203   | No file  | `89f30ed2dc95`  |
| 1197   | No file  | `89f30ed2dc95`  |
| 1194   | No file  | `89f30ed2dc95`  |
| 1192   | No file  | `89f30ed2dc95`  |
| 1187   | No file  | `89f30ed2dc95`  |
| 1183   | No file  | `89f30ed2dc95`  |
| 1177   | No file  | `89f30ed2dc95`  |
| 1173   | No file  | `89f30ed2dc95`  |
| 1167   | No file  | `89f30ed2dc95`  |
| 1164   | No file  | `89f30ed2dc95`  |
| 1156   | No file  | `89f30ed2dc95`  |
| 1149   | No file  | `89f30ed2dc95`  |
| 1144   | No file  | `89f30ed2dc95`  |
| 1137   | No file  | `89f30ed2dc95`  |
| 1132   | No file  | `89f30ed2dc95`  |
| 1127   | No file  | `89f30ed2dc95`  |
| 1122   | No file  | `89f30ed2dc95`  |
| 1118   | No file  | `89f30ed2dc95`  |
| 1114   | No file  | `89f30ed2dc95`  |
| 1109   | No file  | `89f30ed2dc95`  |
| 1102   | No file  | `89f30ed2dc95`  |
| 1096   | No file  | `89f30ed2dc95`  |
| 1088   | No file  | `89f30ed2dc95`  |
| 1081   | No file  | `89f30ed2dc95`  |
| 1076   | No file  | `89f30ed2dc95`  |
| 1069   | No file  | `89f30ed2dc95`  |
| 1064   | No file  | `89f30ed2dc95`  |
| 1058   | No file  | `89f30ed2dc95`  |
| 1051   | No file  | `89f30ed2dc95`  |
| 1044   | No file  | `89f30ed2dc95`  |
| 1036   | No file  | `89f30ed2dc95`  |
| 1026   | No file  | `89f30ed2dc95`  |
| 1016   | No file  | `89f30ed2dc95`  |
| 1009   | No file  | `89f30ed2dc95`  |
| 1005   | No file  | `89f30ed2dc95`  |
| 1000   | No file  | `89f30ed2dc95`  |
| 998    | No file  | `89f30ed2dc95`  |
| 990    | No file  | `89f30ed2dc95`  |
| 979    | No file  | `89f30ed2dc95`  |
| 972    | No file  | `89f30ed2dc95`  |
| 963    | No file  | `89f30ed2dc95`  |
| 955    | No file  | `89f30ed2dc95`  |
| 946    | No file  | `89f30ed2dc95`  |
| 938    | No file  | `89f30ed2dc95`  |
| 927    | No file  | `89f30ed2dc95`  |
| 911    | No file  | `89f30ed2dc95`  |
| 904    | No file  | `89f30ed2dc95`  |
| 899    | No file  | `89f30ed2dc95`  |
| 894    | No file  | `89f30ed2dc95`  |
| 885    | No file  | `89f30ed2dc95`  |
| 879    | No file  | `89f30ed2dc95`  |
| 872    | No file  | `89f30ed2dc95`  |
| 864    | No file  | `89f30ed2dc95`  |
| 855    | No file  | `89f30ed2dc95`  |
| 853    | No file  | `89f30ed2dc95`  |
| 845    | No file  | `89f30ed2dc95`  |
| 837    | No file  | `89f30ed2dc95`  |
| 829    | No file  | `89f30ed2dc95`  |
| 822    | No file  | `89f30ed2dc95`  |
| 814    | No file  | `89f30ed2dc95`  |
| 805    | No file  | `89f30ed2dc95`  |
| 794    | No file  | `89f30ed2dc95`  |
| 787    | No file  | `89f30ed2dc95`  |
| 780    | No file  | `89f30ed2dc95`  |
| 771    | No file  | `89f30ed2dc95`  |
| 760    | No file  | `89f30ed2dc95`  |
| 748    | No file  | `89f30ed2dc95`  |
| 741    | No file  | `89f30ed2dc95`  |
| 736    | No file  | `89f30ed2dc95`  |
| 731    | No file  | `89f30ed2dc95`  |
| 723    | No file  | `89f30ed2dc95`  |
| 711    | No file  | `89f30ed2dc95`  |
| 707    | No file  | `89f30ed2dc95`  |
| 697    | No file  | `89f30ed2dc95`  |
| 689    | No file  | `89f30ed2dc95`  |
| 683    | No file  | `89f30ed2dc95`  |
| 678    | No file  | `89f30ed2dc95`  |
| 670    | No file  | `89f30ed2dc95`  |
| 661    | No file  | `89f30ed2dc95`  |
| 656    | No file  | `89f30ed2dc95`  |
| 652    | No file  | `89f30ed2dc95`  |
| 643    | No file  | `89f30ed2dc95`  |
| 637    | No file  | `89f30ed2dc95`  |
| 630    | No file  | `89f30ed2dc95`  |
| 627    | No file  | `89f30ed2dc95`  |
| 621    | No file  | `89f30ed2dc95`  |
| 617    | No file  | `89f30ed2dc95`  |
| 615    | No file  | `89f30ed2dc95`  |
| 606    | No file  | `89f30ed2dc95`  |
| 599    | No file  | `89f30ed2dc95`  |
| 592    | No file  | `89f30ed2dc95`  |
| 586    | No file  | `89f30ed2dc95`  |
| 577    | No file  | `89f30ed2dc95`  |
| 569    | No file  | `89f30ed2dc95`  |
| 561    | No file  | `89f30ed2dc95`  |
| 554    | No file  | `89f30ed2dc95`  |
| 542    | No file  | `89f30ed2dc95`  |
| 532    | No file  | `89f30ed2dc95`  |
| 531    | No file  | `89f30ed2dc95`  |
| 526    | No file  | `89f30ed2dc95`  |
| 521    | No file  | `89f30ed2dc95`  |
| 517    | No file  | `89f30ed2dc95`  |
| 510    | No file  | `89f30ed2dc95`  |
| 508    | No file  | `89f30ed2dc95`  |
| 504    | No file  | `89f30ed2dc95`  |
| 497    | No file  | `89f30ed2dc95`  |
| 491    | No file  | `89f30ed2dc95`  |
| 485    | No file  | `89f30ed2dc95`  |
| 478    | No file  | `89f30ed2dc95`  |
| 472    | No file  | `89f30ed2dc95`  |
| 466    | No file  | `89f30ed2dc95`  |
| 457    | No file  | `89f30ed2dc95`  |
| 452    | No file  | `89f30ed2dc95`  |
| 449    | No file  | `89f30ed2dc95`  |
| 435    | No file  | `89f30ed2dc95`  |

<!-- versions:end -->

## Companion Files

| File                            | Required | Role                                                                          |
| ------------------------------- | -------- | ----------------------------------------------------------------------------- |
| `servantexperienceoffset.dbss`  | Required | Key to `(offset, size)` index of the records                                  |
| `languagedata_en.loc`           | Optional | Servant names (LOC type 6, `str_id1` = `character_id`)                        |

[servantexperiencemaxlevel.bss](../bss/servantexperiencemaxlevel_bss.md) holds each
servant's top level; the handler does not need it, since the records give the
same number.

All multi-byte values are little-endian.

## Layout 6

Client 3561 widened `character_id` to a u32 and split the index key into two
u32, `character_id` and `level`. The Stat Body has 8 more zero bytes after
`varied_speed_rate` and 8 after `max_varied_speed`, so a record is 18 bytes
longer than in Layout 5.

### File Layout

| Offset  | Type                | Field   | Notes                                         |
| ------- | ------------------- | ------- | --------------------------------------------- |
| `+0x00` | u32                 | count   | 21,495 on client 3561; equals the index count |
| `+0x04` | Level Record[count] | records | Back to back, variable size                   |

The record sizes sum to the file size minus 4.

### Level Record (variable: 236 bytes + strings)

370 to 430 bytes on client 3561. The record size is 370 plus twice the
characters of the first six dice strings.

| Offset         | Type       | Field        | Notes |
| -------------- | ---------- | ------------ | ----- |
| `+0x00`        | u32        | character_id | Servant character, as in `characterstatic.dbss` |
| `+0x04`        | i32        | level        | 0 to the servant's top level |
| `+0x08`        | i64        | exp          | EXP from `level` to `level + 1` (Notes) |
| `+0x10`        | Stat Body  | body         | See Stat Body |
| `+0x9C`        | i32[8]     | stats        | By `ServantStatType` (Enum Values), percent x 10,000 |
| `+0xBC`        | Attack[3]  | attacks      | Direct, ranged and magic attack, see Attack |
| `attacks+0x00` | Defense[3] | defenses     | Against direct, ranged and magic attacks, see Defense |
| `attacks+0x30` | str16[10]  | growth_dice  | Level-up bonus dice: HP, stamina, then one per `ServantStatType` (Notes). The last four, the cannon stats, are always empty |

### Stat Body (140 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | Max HP, shown as is. `1.0` at level 0 |
| `+0x04` | i32       | max_mp                          | Max stamina (`getMaxMp()`), shown as is. 0 on ships. `1` at level 0 |
| `+0x08` | i32       | sub_resource_point              | Always 0 |
| `+0x0C` | bytes[16] | unknown_0c                      | Always 0 |
| `+0x1C` | f32       | hp_regen                        | `1.0` where `max_hp` is `1.0` (level 0), else 0 |
| `+0x20` | i32       | mp_regen                        | Always 0 |
| `+0x24` | i32       | ap_regen                        | Always 0 |
| `+0x28` | i32       | regen_sub_resource_point        | Always 0 |
| `+0x2C` | i32       | active_regen_sub_resource_point | Always 0 |
| `+0x30` | i32       | critical_rate                   | Always 0 |
| `+0x34` | i32       | max_critical_rate               | Always `5` |
| `+0x38` | i32       | max_drop_item_luck              | Always `5` |
| `+0x3C` | i32       | max_fishing_luck                | Always `5` |
| `+0x40` | i32       | max_collection_luck             | Always `5` |
| `+0x44` | i64       | max_weight                      | Max weight, LT x 10,000. 0 at level 0 |
| `+0x4C` | f32       | production_hit                  | Always `1.0` |
| `+0x50` | i32       | suspension                      | Always 0 |
| `+0x54` | i32[3]    | varied_speed_rate               | Attack, movement and casting speed, always 0 |
| `+0x60` | bytes[8]  | unknown_60                      | Always 0 |
| `+0x68` | i32[3]    | max_varied_speed                | Always `10, 10, 10`: attack, movement and casting speed limits |
| `+0x74` | bytes[8]  | unknown_74                      | Always 0 |
| `+0x7C` | f32       | injury_hp_regen                 | `1.0` where `max_hp` is `1.0` (level 0), else 0 |
| `+0x80` | f32       | ap_bonus                        | Always 0 |
| `+0x84` | f32       | dp_bonus                        | Always 0 |
| `+0x88` | bytes[4]  | unknown_88                      | Always 0 |

The body is the one of [experience.bss](../bss/experience_bss.md), whose Field
Names give the sheet columns.

### Attack (variable: 12 bytes + text)

| Offset      | Type  | Field    | Notes                               |
| ----------- | ----- | -------- | ----------------------------------- |
| `+0x00`     | str16 | dice     | Damage dice, always `1D1`           |
| `dice+0x00` | f32   | accuracy | Always 0                            |

### Defense (16 bytes)

| Offset  | Type | Field                   | Notes |
| ------- | ---- | ----------------------- | ----- |
| `+0x00` | f32  | evasion                 | Always `0` |
| `+0x04` | f32  | hidden_evasion          | Always `0` |
| `+0x08` | f32  | damage_reduction        | Always `0` |
| `+0x0C` | f32  | hidden_damage_reduction | Always `0` |

### `servantexperienceoffset.dbss`

| Offset  | Type             | Field   | Notes                                |
| ------- | ---------------- | ------- | ------------------------------------ |
| `+0x00` | u32              | count   | Number of entries                    |
| `+0x04` | Index Row[count] | entries | `count` entries of 16 bytes          |

### Index Row (16 bytes)

| Offset  | Type | Field        | Notes                                                 |
| ------- | ---- | ------------ | ----------------------------------------------------- |
| `+0x00` | u32  | character_id | The record's `character_id`                           |
| `+0x04` | u32  | level        | The record's `level`                                  |
| `+0x08` | u32  | offset       | Byte offset of the record in `servantexperience.dbss` |
| `+0x0C` | u32  | size         | Record size in bytes                                  |

The index is not in file order: the first entry is level 0 of character
31017, whose record sits after its level 1 record.

## Layout 5

`character_id` is a u16, and the index holds it in one u32 key with the level:
`level << 16 | character_id`, the first 4 bytes of the record.

### Level Record (variable: 218 bytes + strings)

| Offset         | Type       | Field        | Notes |
| -------------- | ---------- | ------------ | ----- |
| `+0x00`        | u16        | character_id | |
| `+0x02`        | i32        | level        | |
| `+0x06`        | i64        | exp          | |
| `+0x0E`        | Stat Body  | body         | |
| `+0x8A`        | i32[8]     | stats        | |
| `+0xAA`        | Attack[3]  | attacks      | |
| `attacks+0x00` | Defense[3] | defenses     | |
| `attacks+0x30` | str16[10]  | growth_dice  | |

### Stat Body (124 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i32       | sub_resource_point              | |
| `+0x0C` | bytes[16] | unknown_0c                      | |
| `+0x1C` | f32       | hp_regen                        | |
| `+0x20` | i32       | mp_regen                        | |
| `+0x24` | i32       | ap_regen                        | |
| `+0x28` | i32       | regen_sub_resource_point        | |
| `+0x2C` | i32       | active_regen_sub_resource_point | |
| `+0x30` | i32       | critical_rate                   | |
| `+0x34` | i32       | max_critical_rate               | |
| `+0x38` | i32       | max_drop_item_luck              | |
| `+0x3C` | i32       | max_fishing_luck                | |
| `+0x40` | i32       | max_collection_luck             | |
| `+0x44` | i64       | max_weight                      | |
| `+0x4C` | f32       | production_hit                  | |
| `+0x50` | i32       | suspension                      | |
| `+0x54` | i32[3]    | varied_speed_rate               | |
| `+0x60` | i32[3]    | max_varied_speed                | |
| `+0x6C` | f32       | injury_hp_regen                 | |
| `+0x70` | f32       | ap_bonus                        | |
| `+0x74` | f32       | dp_bonus                        | |
| `+0x78` | bytes[4]  | unknown_88                      | |

### Index Row (12 bytes)

| Offset  | Type | Field  | Notes |
| ------- | ---- | ------ | ----- |
| `+0x00` | u32  | key    | |
| `+0x04` | u32  | offset | |
| `+0x08` | u32  | size   | |

## Layout 4

No 4 bytes after `dp_bonus`.

### Level Record (variable: 214 bytes + strings)

| Offset         | Type       | Field        | Notes |
| -------------- | ---------- | ------------ | ----- |
| `+0x00`        | u16        | character_id | |
| `+0x02`        | i32        | level        | |
| `+0x06`        | i64        | exp          | |
| `+0x0E`        | Stat Body  | body         | |
| `+0x86`        | i32[8]     | stats        | |
| `+0xA6`        | Attack[3]  | attacks      | |
| `attacks+0x00` | Defense[3] | defenses     | |
| `attacks+0x30` | str16[10]  | growth_dice  | |

### Stat Body (120 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i32       | sub_resource_point              | |
| `+0x0C` | bytes[16] | unknown_0c                      | |
| `+0x1C` | f32       | hp_regen                        | |
| `+0x20` | i32       | mp_regen                        | |
| `+0x24` | i32       | ap_regen                        | |
| `+0x28` | i32       | regen_sub_resource_point        | |
| `+0x2C` | i32       | active_regen_sub_resource_point | |
| `+0x30` | i32       | critical_rate                   | |
| `+0x34` | i32       | max_critical_rate               | |
| `+0x38` | i32       | max_drop_item_luck              | |
| `+0x3C` | i32       | max_fishing_luck                | |
| `+0x40` | i32       | max_collection_luck             | |
| `+0x44` | i64       | max_weight                      | |
| `+0x4C` | f32       | production_hit                  | |
| `+0x50` | i32       | suspension                      | |
| `+0x54` | i32[3]    | varied_speed_rate               | |
| `+0x60` | i32[3]    | max_varied_speed                | |
| `+0x6C` | f32       | injury_hp_regen                 | |
| `+0x70` | f32       | ap_bonus                        | |
| `+0x74` | f32       | dp_bonus                        | |

## Layout 3

`damage_resistance` sits before `varied_speed_rate`.

### Level Record (variable: 226 bytes + strings)

| Offset         | Type       | Field        | Notes |
| -------------- | ---------- | ------------ | ----- |
| `+0x00`        | u16        | character_id | |
| `+0x02`        | i32        | level        | |
| `+0x06`        | i64        | exp          | |
| `+0x0E`        | Stat Body  | body         | |
| `+0x92`        | i32[8]     | stats        | |
| `+0xB2`        | Attack[3]  | attacks      | |
| `attacks+0x00` | Defense[3] | defenses     | |
| `attacks+0x30` | str16[10]  | growth_dice  | |

### Stat Body (132 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i32       | sub_resource_point              | |
| `+0x0C` | bytes[16] | unknown_0c                      | |
| `+0x1C` | f32       | hp_regen                        | |
| `+0x20` | i32       | mp_regen                        | |
| `+0x24` | i32       | ap_regen                        | |
| `+0x28` | i32       | regen_sub_resource_point        | |
| `+0x2C` | i32       | active_regen_sub_resource_point | |
| `+0x30` | i32       | critical_rate                   | |
| `+0x34` | i32       | max_critical_rate               | |
| `+0x38` | i32       | max_drop_item_luck              | |
| `+0x3C` | i32       | max_fishing_luck                | |
| `+0x40` | i32       | max_collection_luck             | |
| `+0x44` | i64       | max_weight                      | |
| `+0x4C` | f32       | production_hit                  | |
| `+0x50` | i32       | suspension                      | |
| `+0x54` | i32[3]    | damage_resistance               | Direct, ranged, magic: always 0 |
| `+0x60` | i32[3]    | varied_speed_rate               | |
| `+0x6C` | i32[3]    | max_varied_speed                | |
| `+0x78` | f32       | injury_hp_regen                 | |
| `+0x7C` | f32       | ap_bonus                        | |
| `+0x80` | f32       | dp_bonus                        | |

## Layout 2

The Stat Body has a `stun_gauge` after `max_mp`, and a damage rate precedes the
growth dice.

### Level Record (variable: 232 bytes + strings)

| Offset         | Type       | Field        | Notes |
| -------------- | ---------- | ------------ | ----- |
| `+0x00`        | u16        | character_id | |
| `+0x02`        | i32        | level        | |
| `+0x06`        | i64        | exp          | |
| `+0x0E`        | Stat Body  | body         | |
| `+0x94`        | i32[8]     | stats        | |
| `+0xB4`        | Attack[3]  | attacks      | |
| `attacks+0x00` | Defense[3] | defenses     | |
| `attacks+0x30` | i32        | damage_rate  | `1000000` on every record I checked: the rate of the damage dice in millionths |
| `attacks+0x34` | str16[10]  | growth_dice  | The first six are `1D1` on client 1784, empty on 272 records |

### Stat Body (134 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i16       | stun_gauge                      | `100` on every record I checked, the `StunGauge` of the sheet |
| `+0x0A` | i32       | sub_resource_point              | |
| `+0x0E` | bytes[16] | unknown_0c                      | |
| `+0x1E` | f32       | hp_regen                        | |
| `+0x22` | i32       | mp_regen                        | |
| `+0x26` | i32       | ap_regen                        | |
| `+0x2A` | i32       | regen_sub_resource_point        | |
| `+0x2E` | i32       | active_regen_sub_resource_point | |
| `+0x32` | i32       | critical_rate                   | |
| `+0x36` | i32       | max_critical_rate               | |
| `+0x3A` | i32       | max_drop_item_luck              | |
| `+0x3E` | i32       | max_fishing_luck                | |
| `+0x42` | i32       | max_collection_luck             | |
| `+0x46` | i64       | max_weight                      | |
| `+0x4E` | f32       | production_hit                  | |
| `+0x52` | i32       | suspension                      | |
| `+0x56` | i32[3]    | damage_resistance               | |
| `+0x62` | i32[3]    | varied_speed_rate               | |
| `+0x6E` | i32[3]    | max_varied_speed                | |
| `+0x7A` | f32       | injury_hp_regen                 | |
| `+0x7E` | f32       | ap_bonus                        | |
| `+0x82` | f32       | dp_bonus                        | |

On the 9,485 records client 1784 shares with client 3473 the fields from
`max_critical_rate` to `max_weight`, `max_varied_speed` and `stats` hold
the same values in both on all but 13 records. Client 1784 has 10,495
records for 332 servants.

## Layout 1

`stats` holds the four movement stats only, and `growth_dice` ends with the
brake die. The Stat Body is as in Layout 2.

### Level Record (variable: 216 bytes + strings)

| Offset         | Type       | Field        | Notes |
| -------------- | ---------- | ------------ | ----- |
| `+0x00`        | u16        | character_id | |
| `+0x02`        | i32        | level        | |
| `+0x06`        | i64        | exp          | |
| `+0x0E`        | Stat Body  | body         | |
| `+0x94`        | i32[4]     | stats        | |
| `+0xA4`        | Attack[3]  | attacks      | |
| `attacks+0x00` | Defense[3] | defenses     | |
| `attacks+0x30` | i32        | damage_rate  | |
| `attacks+0x34` | str16[6]   | growth_dice  | |

## Enum Values

`stats` follows `CppEnums.ServantStatType`, the order
[sailstatdata.bss](../bss/masterystatdata_bss.md) uses for its eight values. Offsets count from the start of `stats`:

| Index | Offset  | Name                  | Values on client 3464                  |
| ----- | ------- | --------------------- | -------------------------------------- |
| 0     | `+0x00` | `Type_Acceleration`   | 200,000 to 2,000,000                   |
| 1     | `+0x04` | `Type_MaxMoveSpeed`   | 200,000 to 2,000,000                   |
| 2     | `+0x08` | `Type_CorneringSpeed` | 200,000 to 2,000,000                   |
| 3     | `+0x0C` | `Type_BrakeSpeed`     | 200,000 to 2,000,000                   |
| 4     | `+0x10` | `Type_CannonCoolTime` | Always 0                               |
| 5     | `+0x14` | `Type_CannonAccuracy` | Always 0                               |
| 6     | `+0x18` | `Type_MaxLength`      | Always 0                               |
| 7     | `+0x1C` | `Type_MaxAngle`       | Always 0                               |

## Notes

- A servant's base HP and stamina in game are its level row plus the
  `max_hp` and `max_mp` of its own character record in
  [characterstatic.dbss](characterstatic_dbss.md): 500.0 and 1 on 309 of
  the horses in `servant.bss` (client 3474). Checked in game on client 3474
  (2026-10-20) in Horse Growth Info, each horse picked out by its Base
  Coat breed ([bdoservanttitless.bss](../bss/bdoservanttitless_bss.md)):

  | Horse | Level 1 row HP, stamina | Shown HP, stamina |
  | ----- | ----------------------- | ----------------- |
  | 9953 and 9915 (tier 6) | 1,630, 3,400 | 2,130, 3,401 |
  | 9890 (tier 8) | 1,792, 3,408 | 2,292, 3,409 |
  | 31619 (Mythical Arduanatt) | 2,140, 3,540 | 2,640, 3,541 |
  | 9909, 31529 or 31624 (tier 6 Breed 1) | 1,594, 3,240 | 2,094, 3,241 |

  The movement stats match the row without an offset, and the shown base
  does not change with mount level, Training level, Mount Brand or the
  Horse Gear Set. The maximums carry the same +500 and +1.
- The stable window (`panel_dialog_servantinfo_all_1.luac`, decompiled with
  unluac) shows the four speed stats as
  `servantInfo:getStat(CppEnums.ServantStatType.Type_*) / 10000` with one
  decimal and `%`, so `1375000` reads 137.5%. On every horse the first two
  values are equal and so are the last two; only eleven ships differ
  (Epheria Galleon, Improved Galley, Panokseon, the four Epheria Carracks and
  four rowboats). The bexcel `Servant_Table` settles the acceleration and
  speed order: on the 8 ships where its `AccelerationRate` and
  `MaxMoveSpeedRate` differ, `stats[0]` holds the first and `stats[1]` the second
  (see Field Names).
- On client 3464, 401 of the 418 servants keep the same `stats` on every
  level from 1, and `max_hp`, `max_mp` and `max_weight` grow from level 1 to
  level 30 (312 servants grow all three, 4 keep `max_mp`). On 159 of the 161
  servants with levels 0 to 100, levels 31 to 100 repeat the level 30 values
  of the three.
- I checked the HP, stamina, weight and dice readings on a level 30 Mythical
  Arduanatt (every Arduanatt and Mythical Arduanatt row holds the same values
  and `1D13` x 6, client 3464). The Detailed Stats window shows inherent
  weight 180 LT and current and max 209 LT, the level 1 and level 30
  `max_weight`. The last level-up added HP 1,145, stamina 547 and weight
  1 LT; the table steps from level 29 to 30 are 1,140, 540 and 1 LT, so HP
  and stamina got a roll of 5 and 7 on top and weight none. Speed, Accel.,
  Turn and Brake grew 1.0%, 1.3%, 1.0% and 1.2%, rolls of 10, 13, 10 and 12
  in 0.1% steps, while `stats` stays the same. The max column is the table
  plus 13 on each of the 29 level-ups: HP 36,077 is 35,200 + 500 + 377 and
  stamina 19,578 is 19,200 + 1 + 377, where 500 and 1 are this horse's
  inherent HP 2,640 and stamina 3,541 above the level 1 row; speed and accel
  175.2% and turn and brake 160.2% are 137.5% and 122.5% + 37.7%.
- The Growth Calculator (`panel_dialog_servantsimulator_2.luac`) gives the
  same horse at levels 1, 5 and 10 an HP increase of 1,141 to 1,153 and a
  stamina increase of 541 to 553, 13 values at 7.6923% (1/13) each: the table
  step (1,140 and 540 on every Arduanatt level from 1 to 30) plus a uniform
  `1D13`. The four movement stats show 0.4% to 1.3% in ten steps of 10% with
  Training Artisan 7 selected. The top is the `1D13` maximum; the floor is a
  Training level bonus, since the Lua reads each movement minimum twice
  through `getVariedStat_MinMax(type, isMin, level + 1, applyBonus,
  lifeLevel)`, with and without the bonus, and the HP and stamina minimums
  stay at step + 1. The bonus is `add_servant_stat_rate` of
  [traininglevelskillstat.bss](../bss/traininglevelskillstat_bss.md) (Notes
  below).
- The movement floor rises with Training level and every value from the
  floor to the die maximum stays equally likely. The floor die value is
  `1 + round(die max x add_servant_stat_rate / 1,000,000)`. I checked it in
  the calculator on a `1D13` Mythical Arduanatt and a `1D10` tier 6 horse
  (`add_servant_stat_rate` from client 3464):

  | Horse         | Training  | Rate    | Die max x rate | Range shown           |
  | ------------- | --------- | ------- | -------------- | --------------------- |
  | `1D13`        | Artisan 2 | 192,000 | 2.496          | 0.3 to 1.3, 9.0909%   |
  | `1D13`        | Artisan 7 | 214,000 | 2.782          | 0.4 to 1.3, 10%       |
  | `1D13`        | Master 10 | 273,500 | 3.556          | 0.5 to 1.3, 11.1111%  |
  | `1D10`        | Artisan 7 | 214,000 | 2.14           | 0.3 to 1.0, 12.5%     |
  | `1D10`        | Master 10 | 273,500 | 2.735          | 0.4 to 1.0, 14.2857%  |

  Artisan 2 on the `1D13` horse sits just under a rounding boundary, which
  rules out rounding up; the `1D10` horse rules out a fixed 13.
- The tier 6 horse matches the tier 6 rows with 121% in all four movement
  stats (for example character 9815): HP steps of 630 and stamina steps of
  400, so the calculator's 631 to 640 and 401 to 410 are step + `1D10`.
- `growth_dice` slot 1 is stamina: Giorga Viento (9894) has `1D1-1` (0)
  there and a `max_mp` of 999 on every level. `1D1-1` x 6 is also the level 0
  value, and 93 level 0 rows hold six empty strings.
- The EXP bar is `getExp_s64() / getNeedExp_s64()`, so the EXP restarts on
  every level, as in [nodeexperience](../bss/nodeexperience_bss.md); `exp` reads as
  that need. It never falls with level on the 416 servants with all levels.
  Level 0 holds 100 or 1 and is a placeholder like `experience.bss` level 0.
- Level counts on client 3464: 161 servants with levels 0 to 100, 132 with
  0 to 30, 95 with 0 to 1, 20 with 0 to 15, 3 with 0 to 10, 2 with 0 to 20
  and 5 with level 0 only. Traveler's Horse (31560) and Doom's Shadow (31577)
  have only levels 0 and 30.
- The six dice are equal on most rows (`1D10` x 6 on 4,943 rows on client
  3464, Doom `1D13` x 6). Beginner's Brown Horse (9001) has
  `1D5, 1D5, 1D3, 1D3, 1D3, 1D3` and Giorga Viento (9894)
  `1D5, 1D1-1, 1D1, 1D1, 1D1, 1D1`. On 331 of the 413 servants with levels
  from 1 every level holds one dice set.
- The parser is `_dbss/servantexperience/parser.py`. It lists the layouts
  with their client ranges and reads the file with the first one, in client
  order, whose records all end at their index size. The handler splits
  `stats` into `acceleration`, `speed`, `turn`, `brake` and the four
  `cannon_stats`, and the offset table gives each entry's `character_id` and
  `level`.
- `hp_regen` and `injury_hp_regen` are `1.0` where `max_hp` is `1.0`, the fill
  for an empty HP cell, and `production_hit` is stored as at least `1.0`, see
  [experience.bss](../bss/experience_bss.md#constant-fields). `1D1` is the text of
  an empty dice cell.

## Field Names

The names follow the `Servant_Table` sheet of a private server's `DataSheets.bexcel` on client 1784 (9,893 (character, level) rows shared with client 3473) and the `Servant_Table` of a second private server on client 519 (7,241 rows), matched value by value at every offset of the fixed part:

| Column | Field | Equal (client 1784) | Equal (client 519) |
| ------ | ----- | -------------- | -------------- |
| `RequireEXP` | `exp` | 9,887 | 7,235 |
| `HP` | `max_hp` | 9,549 | 6,914 |
| `MP` | `max_mp` | 9,181 | |
| `possessableWeight` | `max_weight` (i64) | 9,879 | 7,225 |
| `AccelerationRate` | `stats[0]` | 9,891 | 7,148 |
| `MaxMoveSpeedRate` | `stats[1]` | 9,891 | 7,148 |
| `CorneringSpeedRate`, `BrakeSpeedRate` | `stats[2]`, `stats[3]` | 9,891 | 7,148 |

`AccelerationRate` equals `stats[1]` on 8 fewer rows than `stats[0]`, and `MaxMoveSpeedRate` the other way round: the 8 ships 9032, 9049, 9050 and 9075 (the four rowboats) and 31054 to 31057 (the four Epheria Carracks) have a lower acceleration than speed in both. `CorneringSpeedRate` and `BrakeSpeedRate` are equal on every row and keep the enum order.

The constants are placed by value: the sheet's only columns that hold `5` on every row are `MaxCriticalRate`, `MaxDropItemLuck`, `MaxFishingLuck` and `MaxCollectionLuck`, the four i32 from `max_critical_rate` on, and its only `10` columns are `MaxAttackSpeed`, `MaxMoveSpeed` and `MaxCastingSpeed`, the three of `max_varied_speed`. The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::CharacterStatStaticStatus` holds `_maxCriticalHitPoint`, `_maxDropItemPoint`, `_maxFishingPoint` and `_maxCollectionPoint` in that order, which splits the four `5`s, and `_maxVariedSpeedPoint` as one array of three. The order inside the array is attack, movement, casting, checked in the game code of client 1784.

`growth_dice` follows the sheet columns `VariedMaxHP`, `VariedMaxMP`, `VariedAccelerationRate`, `VariedMaxMoveSpeedRate`, `VariedCorneringSpeedRate` and `VariedBrakeSpeedRate`, and the 2016 `_variedMaxHp`, `_variedMaxMp` and `_variedStat[4]`, which the 2016 `LoadServantExperienceStaticInformation` reads from those columns in that order. The bexcel holds `0` in all six columns and the private server's own file `1D1`, so only the order ties the four movement slots to their stats; client 3473 rolls the same die in all four on every servant.

`stun_gauge` is the sheet's `StunGauge` (`100`), after `max_mp` as in the 2016 `_stunGauge`. Client 2919 dropped it together with `damage_rate`.

`level` is an i32, the 2016 `_level`. Its high half (earlier `unknown_04`) is 0 on every record.
