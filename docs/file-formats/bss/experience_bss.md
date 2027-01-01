# `experience.bss` Format

## Purpose

Character level rules per class and level: one record for every
class slot and every character level from 0 to 130. Two kinds of field
change with level: `require_exp`, the EXP from a level to the next, and the
one-time AP and DP bonuses: DP `+1` from level 56 and AP `+1` from level 60,
which the level-up window shows on those two levels. The file holds no HP, MP
or weight growth.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes     | Records                                                                              | Row bytes |
| ------ | -------------- | ---------------- | --------- | ------------------------------------------------------------------------------------ | --------- |
| 11     | 3561 and later | `experience.bss` | 1,551,979 | 97 Class Group, 6,157 Level Record, 6,157 Stat Body, 18,471 Attack, 18,471 Defense   | 8         |
| 10     | 3464 to 3537   | `experience.bss` | 1,453,467 | 6,157 Stat Body, 18,471 Attack, 18,471 Defense, 6,157 Level Record, 97 Class Group   | 8         |
| 9      | 3326 to 3458   | `experience.bss` | 1,404,211 | 6,157 Stat Body, 18,471 Attack, 18,471 Defense, 6,157 Level Record, 97 Class Group   | 8         |
| 8      | 3030 to 3321   | `experience.bss` | 1,086,103 | 4,847 Stat Body, 14,541 Attack, 14,541 Defense, 4,847 Level Record, 87 Class Group   | 8         |
| 7      | 2919 to 3021   | `experience.bss` | 1,144,267 | 4,847 Stat Body, 14,541 Attack, 14,541 Defense, 4,847 Level Record, 87 Class Group   | 8         |
| 6      | 2900 to 2907   | `experience.bss` | 1,386,622 | 4,847 Stat Body, 14,541 Attack, 14,541 Defense, 4,847 Level Record, 87 Class Group   | 8         |
| 5      | 2243 to 2891   | `experience.bss` | 1,444,786 | 4,847 Stat Body, 14,541 Attack, 14,541 Defense, 4,847 Level Record, 87 Class Group   | 8         |
| 4      | 1519 to 2235   | `experience.bss` | 3,201,476 | 10,742 Stat Body, 32,226 Attack, 32,226 Defense, 10,742 Level Record, 82 Class Group | 8         |
| 3      | 1064 to 1509   | `experience.bss` | 3,072,572 | 10,742 Stat Body, 32,226 Attack, 32,226 Defense, 10,742 Level Record, 82 Class Group | 8         |
| 2      | 1036 to 1058   | `experience.bss` | 898,656   | 3,232 Stat Body, 9,696 Attack, 9,696 Defense, 3,232 Level Record, 32 Class Group     | 8         |
| 1      | 814 to 1026    | `experience.bss` | 885,728   | 3,232 Stat Body, 9,696 Attack, 9,696 Defense, 3,232 Level Record, 32 Class Group     | 8         |

| Layout | File             | Known                | Unknown           |
| ------ | ---------------- | -------------------- | ----------------- |
| 11     | `experience.bss` | 1,281,071 B (82.5%)  | 270,908 B (17.5%) |
| 10     | `experience.bss` | 1,281,071 B (88.1%)  | 172,396 B (11.9%) |
| 9      | `experience.bss` | 1,379,583 B (98.2%)  | 24,628 B (1.8%)   |
| 8      | `experience.bss` | 1,086,103 B (100.0%) | 0 B (0.0%)        |
| 7      | `experience.bss` | 1,144,267 B (100.0%) | 0 B (0.0%)        |
| 6      | `experience.bss` | 1,386,622 B (100.0%) | 0 B (0.0%)        |
| 5      | `experience.bss` | 1,444,786 B (100.0%) | 0 B (0.0%)        |
| 4      | `experience.bss` | 3,201,476 B (100.0%) | 0 B (0.0%)        |
| 3      | `experience.bss` | 3,072,572 B (100.0%) | 0 B (0.0%)        |
| 2      | `experience.bss` | 898,656 B (100.0%)   | 0 B (0.0%)        |
| 1      | `experience.bss` | 885,728 B (100.0%)   | 0 B (0.0%)        |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 11            | `924c9292a4cc`  |
| 3561   | Layout 11            | `924c9292a4cc`  |
| 3537   | Layout 10            | `924c9292a4cc`  |
| 3483   | Layout 10            | `924c9292a4cc`  |
| 3482   | Layout 10            | `924c9292a4cc`  |
| 3474   | Layout 10            | `924c9292a4cc`  |
| 3473   | Layout 10            | `924c9292a4cc`  |
| 3464   | Layout 10            | `924c9292a4cc`  |
| 3458   | Layout 9             | `924c9292a4cc`  |
| 3454   | Layout 9             | `924c9292a4cc`  |
| 3444   | Layout 9             | `924c9292a4cc`  |
| 3435   | Layout 9             | `924c9292a4cc`  |
| 3426   | Layout 9             | `924c9292a4cc`  |
| 3418   | Layout 9             | `924c9292a4cc`  |
| 3412   | Layout 9             | `924c9292a4cc`  |
| 3402   | Layout 9             | `924c9292a4cc`  |
| 3396   | Layout 9             | `924c9292a4cc`  |
| 3387   | Layout 9             | `924c9292a4cc`  |
| 3381   | Layout 9             | `924c9292a4cc`  |
| 3373   | Layout 9             | `924c9292a4cc`  |
| 3364   | Layout 9             | `924c9292a4cc`  |
| 3356   | Layout 9             | `924c9292a4cc`  |
| 3349   | Layout 9             | `924c9292a4cc`  |
| 3342   | Layout 9             | `924c9292a4cc`  |
| 3335   | Layout 9             | `924c9292a4cc`  |
| 3326   | Layout 9             | `924c9292a4cc`  |
| 3321   | Layout 8             | `924c9292a4cc`  |
| 3314   | Layout 8             | `924c9292a4cc`  |
| 3303   | Layout 8             | `924c9292a4cc`  |
| 3302   | Layout 8             | `924c9292a4cc`  |
| 3293   | Layout 8             | `924c9292a4cc`  |
| 3283   | Layout 8             | `924c9292a4cc`  |
| 3275   | Layout 8             | `924c9292a4cc`  |
| 3267   | Layout 8             | `924c9292a4cc`  |
| 3258   | Layout 8             | `924c9292a4cc`  |
| 3251   | Layout 8             | `924c9292a4cc`  |
| 3242   | Layout 8             | `924c9292a4cc`  |
| 3235   | Layout 8             | `924c9292a4cc`  |
| 3229   | Layout 8             | `924c9292a4cc`  |
| 3212   | Layout 8             | `924c9292a4cc`  |
| 3203   | Layout 8             | `924c9292a4cc`  |
| 3193   | Layout 8             | `924c9292a4cc`  |
| 3186   | Layout 8             | `924c9292a4cc`  |
| 3177   | Layout 8             | `924c9292a4cc`  |
| 3169   | Layout 8             | `924c9292a4cc`  |
| 3158   | Layout 8             | `924c9292a4cc`  |
| 3151   | Layout 8             | `924c9292a4cc`  |
| 3144   | Layout 8             | `924c9292a4cc`  |
| 3133   | Layout 8             | `924c9292a4cc`  |
| 3125   | Layout 8             | `924c9292a4cc`  |
| 3118   | Layout 8             | `924c9292a4cc`  |
| 3111   | Layout 8             | `924c9292a4cc`  |
| 3103   | Layout 8             | `924c9292a4cc`  |
| 3095   | Layout 8             | `924c9292a4cc`  |
| 3086   | Layout 8             | `924c9292a4cc`  |
| 3072   | Layout 8             | `924c9292a4cc`  |
| 3062   | Layout 8             | `924c9292a4cc`  |
| 3052   | Layout 8             | `924c9292a4cc`  |
| 3045   | Layout 8             | `924c9292a4cc`  |
| 3037   | Layout 8             | `924c9292a4cc`  |
| 3030   | Layout 8             | `924c9292a4cc`  |
| 3021   | Layout 7             | `924c9292a4cc`  |
| 3012   | Layout 7             | `924c9292a4cc`  |
| 3002   | Layout 7             | `924c9292a4cc`  |
| 2995   | Layout 7             | `924c9292a4cc`  |
| 2987   | Layout 7             | `924c9292a4cc`  |
| 2978   | Layout 7             | `924c9292a4cc`  |
| 2970   | Layout 7             | `924c9292a4cc`  |
| 2959   | Layout 7             | `924c9292a4cc`  |
| 2951   | Layout 7             | `924c9292a4cc`  |
| 2942   | Layout 7             | `924c9292a4cc`  |
| 2935   | Layout 7             | `924c9292a4cc`  |
| 2932   | Layout 7             | `924c9292a4cc`  |
| 2923   | Layout 7             | `924c9292a4cc`  |
| 2919   | Layout 7             | `924c9292a4cc`  |
| 2907   | Layout 6             | `924c9292a4cc`  |
| 2900   | Layout 6             | `924c9292a4cc`  |
| 2891   | Layout 5             | `924c9292a4cc`  |
| 2882   | Layout 5             | `924c9292a4cc`  |
| 2872   | Layout 5             | `924c9292a4cc`  |
| 2863   | Layout 5             | `924c9292a4cc`  |
| 2855   | Layout 5             | `924c9292a4cc`  |
| 2849   | Layout 5             | `924c9292a4cc`  |
| 2844   | Layout 5             | `924c9292a4cc`  |
| 2834   | Layout 5             | `924c9292a4cc`  |
| 2825   | Layout 5             | `924c9292a4cc`  |
| 2819   | Layout 5             | `924c9292a4cc`  |
| 2811   | Layout 5             | `924c9292a4cc`  |
| 2803   | Layout 5             | `924c9292a4cc`  |
| 2794   | Layout 5             | `924c9292a4cc`  |
| 2783   | Layout 5             | `924c9292a4cc`  |
| 2774   | Layout 5             | `924c9292a4cc`  |
| 2765   | Layout 5             | `924c9292a4cc`  |
| 2756   | Layout 5             | `924c9292a4cc`  |
| 2750   | Layout 5             | `924c9292a4cc`  |
| 2743   | Layout 5             | `924c9292a4cc`  |
| 2736   | Layout 5             | `924c9292a4cc`  |
| 2726   | Layout 5             | `924c9292a4cc`  |
| 2717   | Layout 5             | `924c9292a4cc`  |
| 2709   | Layout 5             | `924c9292a4cc`  |
| 2703   | Layout 5             | `924c9292a4cc`  |
| 2695   | Layout 5             | `924c9292a4cc`  |
| 2684   | Layout 5             | `924c9292a4cc`  |
| 2672   | Layout 5             | `924c9292a4cc`  |
| 2665   | Layout 5             | `924c9292a4cc`  |
| 2657   | Layout 5             | `924c9292a4cc`  |
| 2649   | Layout 5             | `924c9292a4cc`  |
| 2644   | Layout 5             | `924c9292a4cc`  |
| 2637   | Layout 5             | `924c9292a4cc`  |
| 2629   | Layout 5             | `924c9292a4cc`  |
| 2619   | Layout 5             | `924c9292a4cc`  |
| 2612   | Layout 5             | `924c9292a4cc`  |
| 2606   | Layout 5             | `924c9292a4cc`  |
| 2602   | Layout 5             | `924c9292a4cc`  |
| 2601   | Layout 5             | `924c9292a4cc`  |
| 2592   | Layout 5             | `924c9292a4cc`  |
| 2583   | Layout 5             | `924c9292a4cc`  |
| 2575   | Layout 5             | `924c9292a4cc`  |
| 2567   | Layout 5             | `924c9292a4cc`  |
| 2560   | Layout 5             | `924c9292a4cc`  |
| 2553   | Layout 5             | `924c9292a4cc`  |
| 2545   | Layout 5             | `924c9292a4cc`  |
| 2538   | Layout 5             | `924c9292a4cc`  |
| 2529   | Layout 5             | `924c9292a4cc`  |
| 2519   | Layout 5             | `924c9292a4cc`  |
| 2513   | Layout 5             | `924c9292a4cc`  |
| 2510   | Layout 5             | `924c9292a4cc`  |
| 2507   | Layout 5             | `924c9292a4cc`  |
| 2503   | Layout 5             | `924c9292a4cc`  |
| 2498   | Layout 5             | `924c9292a4cc`  |
| 2492   | Layout 5             | `924c9292a4cc`  |
| 2487   | Layout 5             | `924c9292a4cc`  |
| 2480   | Layout 5             | `924c9292a4cc`  |
| 2474   | Layout 5             | `924c9292a4cc`  |
| 2468   | Layout 5             | `924c9292a4cc`  |
| 2460   | Layout 5             | `924c9292a4cc`  |
| 2453   | Layout 5             | `924c9292a4cc`  |
| 2444   | Layout 5             | `924c9292a4cc`  |
| 2438   | Layout 5             | `924c9292a4cc`  |
| 2434   | Layout 5             | `924c9292a4cc`  |
| 2429   | Layout 5             | `924c9292a4cc`  |
| 2421   | Layout 5             | `924c9292a4cc`  |
| 2414   | Layout 5             | `924c9292a4cc`  |
| 2407   | Layout 5             | `924c9292a4cc`  |
| 2401   | Layout 5             | `924c9292a4cc`  |
| 2397   | Layout 5             | `924c9292a4cc`  |
| 2393   | Layout 5             | `924c9292a4cc`  |
| 2384   | Layout 5             | `924c9292a4cc`  |
| 2378   | Layout 5             | `924c9292a4cc`  |
| 2372   | Layout 5             | `924c9292a4cc`  |
| 2358   | Layout 5             | `924c9292a4cc`  |
| 2352   | Layout 5             | `924c9292a4cc`  |
| 2347   | Layout 5             | `924c9292a4cc`  |
| 2343   | Layout 5             | `924c9292a4cc`  |
| 2335   | Layout 5             | `924c9292a4cc`  |
| 2327   | Layout 5             | `924c9292a4cc`  |
| 2324   | Layout 5             | `924c9292a4cc`  |
| 2319   | Layout 5             | `924c9292a4cc`  |
| 2313   | Layout 5             | `924c9292a4cc`  |
| 2308   | Layout 5             | `924c9292a4cc`  |
| 2302   | Layout 5             | `924c9292a4cc`  |
| 2295   | Layout 5             | `924c9292a4cc`  |
| 2290   | Layout 5             | `924c9292a4cc`  |
| 2284   | Layout 5             | `924c9292a4cc`  |
| 2276   | Layout 5             | `924c9292a4cc`  |
| 2269   | Layout 5             | `924c9292a4cc`  |
| 2259   | Layout 5             | `924c9292a4cc`  |
| 2250   | Layout 5             | `924c9292a4cc`  |
| 2243   | Layout 5             | `924c9292a4cc`  |
| 2235   | Layout 4             | `924c9292a4cc`  |
| 2229   | Layout 4             | `924c9292a4cc`  |
| 2224   | Layout 4             | `924c9292a4cc`  |
| 2218   | Layout 4             | `924c9292a4cc`  |
| 2215   | Layout 4             | `924c9292a4cc`  |
| 2207   | Layout 4             | `924c9292a4cc`  |
| 2203   | Layout 4             | `924c9292a4cc`  |
| 2196   | Layout 4             | `924c9292a4cc`  |
| 2192   | Layout 4             | `924c9292a4cc`  |
| 2189   | Layout 4             | `924c9292a4cc`  |
| 2183   | Layout 4             | `924c9292a4cc`  |
| 2179   | Layout 4             | `924c9292a4cc`  |
| 2171   | Layout 4             | `924c9292a4cc`  |
| 2163   | Layout 4             | `924c9292a4cc`  |
| 2156   | Layout 4             | `924c9292a4cc`  |
| 2151   | Layout 4             | `924c9292a4cc`  |
| 2147   | Layout 4             | `924c9292a4cc`  |
| 2142   | Layout 4             | `924c9292a4cc`  |
| 2138   | Layout 4             | `924c9292a4cc`  |
| 2134   | Layout 4             | `924c9292a4cc`  |
| 2130   | Layout 4             | `924c9292a4cc`  |
| 2122   | Layout 4             | `924c9292a4cc`  |
| 2107   | Layout 4             | `924c9292a4cc`  |
| 2098   | Layout 4             | `924c9292a4cc`  |
| 2089   | Layout 4             | `924c9292a4cc`  |
| 2081   | Layout 4             | `924c9292a4cc`  |
| 2073   | Layout 4             | `924c9292a4cc`  |
| 2067   | Layout 4             | `924c9292a4cc`  |
| 2063   | Layout 4             | `924c9292a4cc`  |
| 2059   | Layout 4             | `924c9292a4cc`  |
| 2052   | Layout 4             | `924c9292a4cc`  |
| 2044   | Layout 4             | `924c9292a4cc`  |
| 2039   | Layout 4             | `924c9292a4cc`  |
| 2032   | Layout 4             | `924c9292a4cc`  |
| 2025   | Layout 4             | `924c9292a4cc`  |
| 2011   | Layout 4             | `924c9292a4cc`  |
| 2005   | Layout 4             | `924c9292a4cc`  |
| 2000   | Layout 4             | `924c9292a4cc`  |
| 1996   | Layout 4             | `924c9292a4cc`  |
| 1991   | Layout 4             | `924c9292a4cc`  |
| 1985   | Layout 4             | `924c9292a4cc`  |
| 1980   | Layout 4             | `924c9292a4cc`  |
| 1969   | Layout 4             | `924c9292a4cc`  |
| 1964   | Layout 4             | `924c9292a4cc`  |
| 1958   | Layout 4             | `924c9292a4cc`  |
| 1950   | Layout 4             | `924c9292a4cc`  |
| 1945   | Layout 4             | `924c9292a4cc`  |
| 1937   | Layout 4             | `924c9292a4cc`  |
| 1933   | Layout 4             | `924c9292a4cc`  |
| 1927   | Layout 4             | `924c9292a4cc`  |
| 1921   | Layout 4             | `924c9292a4cc`  |
| 1914   | Layout 4             | `924c9292a4cc`  |
| 1908   | Layout 4             | `924c9292a4cc`  |
| 1897   | Layout 4             | `924c9292a4cc`  |
| 1892   | Layout 4             | `924c9292a4cc`  |
| 1886   | Layout 4             | `924c9292a4cc`  |
| 1881   | Layout 4             | `924c9292a4cc`  |
| 1871   | Layout 4             | `924c9292a4cc`  |
| 1866   | Layout 4             | `924c9292a4cc`  |
| 1862   | Layout 4             | `924c9292a4cc`  |
| 1854   | Layout 4             | `924c9292a4cc`  |
| 1846   | Layout 4             | `924c9292a4cc`  |
| 1838   | Layout 4             | `924c9292a4cc`  |
| 1832   | Layout 4             | `924c9292a4cc`  |
| 1826   | Layout 4             | `924c9292a4cc`  |
| 1822   | Layout 4             | `924c9292a4cc`  |
| 1818   | Layout 4             | `924c9292a4cc`  |
| 1804   | Layout 4             | `924c9292a4cc`  |
| 1794   | Layout 4             | `924c9292a4cc`  |
| 1790   | Layout 4             | `924c9292a4cc`  |
| 1784   | Layout 4             | `924c9292a4cc`  |
| 1774   | Layout 4             | `924c9292a4cc`  |
| 1771   | Layout 4             | `924c9292a4cc`  |
| 1762   | Layout 4             | `924c9292a4cc`  |
| 1759   | Layout 4             | `924c9292a4cc`  |
| 1754   | Layout 4             | `924c9292a4cc`  |
| 1749   | Layout 4             | `924c9292a4cc`  |
| 1743   | Layout 4             | `924c9292a4cc`  |
| 1737   | Layout 4             | `924c9292a4cc`  |
| 1731   | Layout 4             | `924c9292a4cc`  |
| 1725   | Layout 4             | `924c9292a4cc`  |
| 1717   | Layout 4             | `924c9292a4cc`  |
| 1710   | Layout 4             | `924c9292a4cc`  |
| 1704   | Layout 4             | `924c9292a4cc`  |
| 1698   | Layout 4             | `924c9292a4cc`  |
| 1690   | Layout 4             | `924c9292a4cc`  |
| 1685   | Layout 4             | `924c9292a4cc`  |
| 1680   | Layout 4             | `924c9292a4cc`  |
| 1674   | Layout 4             | `924c9292a4cc`  |
| 1668   | Layout 4             | `924c9292a4cc`  |
| 1659   | Layout 4             | `924c9292a4cc`  |
| 1649   | Layout 4             | `924c9292a4cc`  |
| 1642   | Layout 4             | `924c9292a4cc`  |
| 1636   | Layout 4             | `924c9292a4cc`  |
| 1628   | Layout 4             | `924c9292a4cc`  |
| 1622   | Layout 4             | `924c9292a4cc`  |
| 1614   | Layout 4             | `924c9292a4cc`  |
| 1608   | Layout 4             | `924c9292a4cc`  |
| 1602   | Layout 4             | `924c9292a4cc`  |
| 1598   | Layout 4             | `924c9292a4cc`  |
| 1594   | Layout 4             | `924c9292a4cc`  |
| 1590   | Layout 4             | `924c9292a4cc`  |
| 1587   | Layout 4             | `924c9292a4cc`  |
| 1584   | Layout 4             | `924c9292a4cc`  |
| 1579   | Layout 4             | `924c9292a4cc`  |
| 1572   | Layout 4             | `924c9292a4cc`  |
| 1565   | Layout 4             | `924c9292a4cc`  |
| 1559   | Layout 4             | `924c9292a4cc`  |
| 1554   | Layout 4             | `924c9292a4cc`  |
| 1547   | Layout 4             | `924c9292a4cc`  |
| 1537   | Layout 4             | `924c9292a4cc`  |
| 1529   | Layout 4             | `924c9292a4cc`  |
| 1524   | Layout 4             | `924c9292a4cc`  |
| 1519   | Layout 4             | `924c9292a4cc`  |
| 1509   | Layout 3             | `924c9292a4cc`  |
| 1506   | Layout 3             | `924c9292a4cc`  |
| 1504   | Layout 3             | `924c9292a4cc`  |
| 1500   | Layout 3             | `924c9292a4cc`  |
| 1493   | Layout 3             | `924c9292a4cc`  |
| 1489   | Layout 3             | `924c9292a4cc`  |
| 1485   | Layout 3             | `924c9292a4cc`  |
| 1481   | Layout 3             | `924c9292a4cc`  |
| 1474   | Layout 3             | `924c9292a4cc`  |
| 1466   | Layout 3             | `924c9292a4cc`  |
| 1462   | Layout 3             | `924c9292a4cc`  |
| 1459   | Layout 3             | `924c9292a4cc`  |
| 1453   | Layout 3             | `924c9292a4cc`  |
| 1450   | Layout 3             | `924c9292a4cc`  |
| 1445   | Layout 3             | `924c9292a4cc`  |
| 1439   | Layout 3             | `924c9292a4cc`  |
| 1433   | Layout 3             | `924c9292a4cc`  |
| 1430   | Layout 3             | `924c9292a4cc`  |
| 1426   | Layout 3             | `924c9292a4cc`  |
| 1421   | Layout 3             | `924c9292a4cc`  |
| 1417   | Layout 3             | `924c9292a4cc`  |
| 1416   | Layout 3             | `924c9292a4cc`  |
| 1409   | Layout 3             | `924c9292a4cc`  |
| 1405   | Layout 3             | `924c9292a4cc`  |
| 1401   | Layout 3             | `924c9292a4cc`  |
| 1396   | Layout 3             | `924c9292a4cc`  |
| 1391   | Layout 3             | `924c9292a4cc`  |
| 1390   | Layout 3             | `924c9292a4cc`  |
| 1386   | Layout 3             | `924c9292a4cc`  |
| 1381   | Layout 3             | `924c9292a4cc`  |
| 1379   | Layout 3             | `924c9292a4cc`  |
| 1372   | Layout 3             | `924c9292a4cc`  |
| 1366   | Layout 3             | `924c9292a4cc`  |
| 1364   | Layout 3             | `924c9292a4cc`  |
| 1363   | Layout 3             | `924c9292a4cc`  |
| 1360   | Layout 3             | `924c9292a4cc`  |
| 1358   | Layout 3             | `924c9292a4cc`  |
| 1355   | Layout 3             | `924c9292a4cc`  |
| 1351   | Layout 3             | `924c9292a4cc`  |
| 1348   | Layout 3             | `924c9292a4cc`  |
| 1346   | Layout 3             | `924c9292a4cc`  |
| 1341   | Layout 3             | `924c9292a4cc`  |
| 1340   | Layout 3             | `924c9292a4cc`  |
| 1338   | Layout 3             | `924c9292a4cc`  |
| 1335   | Layout 3             | `924c9292a4cc`  |
| 1333   | Layout 3             | `924c9292a4cc`  |
| 1329   | Layout 3             | `924c9292a4cc`  |
| 1327   | Layout 3             | `924c9292a4cc`  |
| 1324   | Layout 3             | `924c9292a4cc`  |
| 1321   | Layout 3             | `924c9292a4cc`  |
| 1319   | Layout 3             | `924c9292a4cc`  |
| 1318   | Layout 3             | `924c9292a4cc`  |
| 1316   | Layout 3             | `924c9292a4cc`  |
| 1313   | Layout 3             | `924c9292a4cc`  |
| 1311   | Layout 3             | `924c9292a4cc`  |
| 1309   | Layout 3             | `924c9292a4cc`  |
| 1304   | Layout 3             | `924c9292a4cc`  |
| 1292   | Layout 3             | `924c9292a4cc`  |
| 1286   | Layout 3             | `924c9292a4cc`  |
| 1280   | Layout 3             | `924c9292a4cc`  |
| 1276   | Layout 3             | `924c9292a4cc`  |
| 1267   | Layout 3             | `924c9292a4cc`  |
| 1261   | Layout 3             | `924c9292a4cc`  |
| 1256   | Layout 3             | `924c9292a4cc`  |
| 1250   | Layout 3             | `924c9292a4cc`  |
| 1246   | Layout 3             | `924c9292a4cc`  |
| 1239   | Layout 3             | `924c9292a4cc`  |
| 1230   | Layout 3             | `924c9292a4cc`  |
| 1226   | Layout 3             | `924c9292a4cc`  |
| 1220   | Layout 3             | `924c9292a4cc`  |
| 1217   | Layout 3             | `924c9292a4cc`  |
| 1211   | Layout 3             | `924c9292a4cc`  |
| 1210   | Layout 3             | `924c9292a4cc`  |
| 1208   | Layout 3             | `924c9292a4cc`  |
| 1203   | Layout 3             | `924c9292a4cc`  |
| 1197   | Layout 3             | `924c9292a4cc`  |
| 1194   | Layout 3             | `924c9292a4cc`  |
| 1192   | Layout 3             | `924c9292a4cc`  |
| 1187   | Layout 3             | `924c9292a4cc`  |
| 1183   | Layout 3             | `924c9292a4cc`  |
| 1177   | Layout 3             | `924c9292a4cc`  |
| 1173   | Layout 3             | `924c9292a4cc`  |
| 1167   | Layout 3             | `924c9292a4cc`  |
| 1164   | Layout 3             | `924c9292a4cc`  |
| 1156   | Layout 3             | `924c9292a4cc`  |
| 1149   | Layout 3             | `924c9292a4cc`  |
| 1144   | Layout 3             | `924c9292a4cc`  |
| 1137   | Layout 3             | `924c9292a4cc`  |
| 1132   | Layout 3             | `924c9292a4cc`  |
| 1127   | Layout 3             | `924c9292a4cc`  |
| 1122   | Layout 3             | `924c9292a4cc`  |
| 1118   | Layout 3             | `924c9292a4cc`  |
| 1114   | Layout 3             | `924c9292a4cc`  |
| 1109   | Layout 3             | `924c9292a4cc`  |
| 1102   | Layout 3             | `924c9292a4cc`  |
| 1096   | Layout 3             | `924c9292a4cc`  |
| 1088   | Layout 3             | `924c9292a4cc`  |
| 1081   | Layout 3             | `924c9292a4cc`  |
| 1076   | Layout 3             | `924c9292a4cc`  |
| 1069   | Layout 3             | `924c9292a4cc`  |
| 1064   | Layout 3             | `924c9292a4cc`  |
| 1058   | Layout 2             | `924c9292a4cc`  |
| 1051   | Layout 2             | `924c9292a4cc`  |
| 1044   | Layout 2             | `924c9292a4cc`  |
| 1036   | Layout 2             | `924c9292a4cc`  |
| 1026   | Layout 1             | `924c9292a4cc`  |
| 1016   | Layout 1             | `924c9292a4cc`  |
| 1009   | Layout 1             | `924c9292a4cc`  |
| 1005   | Layout 1             | `924c9292a4cc`  |
| 1000   | Layout 1             | `924c9292a4cc`  |
| 998    | Layout 1             | `924c9292a4cc`  |
| 990    | Layout 1             | `924c9292a4cc`  |
| 979    | Layout 1             | `924c9292a4cc`  |
| 972    | Layout 1             | `924c9292a4cc`  |
| 963    | Layout 1             | `924c9292a4cc`  |
| 955    | Layout 1             | `924c9292a4cc`  |
| 946    | Layout 1             | `924c9292a4cc`  |
| 938    | Layout 1             | `924c9292a4cc`  |
| 927    | Layout 1             | `924c9292a4cc`  |
| 911    | Layout 1             | `924c9292a4cc`  |
| 904    | Layout 1             | `924c9292a4cc`  |
| 899    | Layout 1             | `924c9292a4cc`  |
| 894    | Layout 1             | `924c9292a4cc`  |
| 885    | Layout 1             | `924c9292a4cc`  |
| 879    | Layout 1             | `924c9292a4cc`  |
| 872    | Layout 1             | `924c9292a4cc`  |
| 864    | Layout 1             | `924c9292a4cc`  |
| 855    | Layout 1             | `924c9292a4cc`  |
| 853    | Layout 1             | `924c9292a4cc`  |
| 845    | Layout 1             | `924c9292a4cc`  |
| 837    | Layout 1             | `924c9292a4cc`  |
| 829    | Layout 1             | `924c9292a4cc`  |
| 822    | Layout 1             | `924c9292a4cc`  |
| 814    | Layout 1             | `924c9292a4cc`  |
| 805    | No documented layout | `924c9292a4cc`  |
| 794    | No documented layout | `924c9292a4cc`  |
| 787    | No documented layout | `924c9292a4cc`  |
| 780    | No documented layout | `924c9292a4cc`  |
| 771    | No documented layout | `924c9292a4cc`  |
| 760    | No documented layout | `924c9292a4cc`  |
| 748    | No documented layout | `924c9292a4cc`  |
| 741    | No documented layout | `924c9292a4cc`  |
| 736    | No documented layout | `924c9292a4cc`  |
| 731    | No documented layout | `924c9292a4cc`  |
| 723    | No documented layout | `924c9292a4cc`  |
| 711    | No documented layout | `924c9292a4cc`  |
| 707    | No documented layout | `924c9292a4cc`  |
| 697    | No documented layout | `924c9292a4cc`  |
| 689    | No documented layout | `924c9292a4cc`  |
| 683    | No documented layout | `924c9292a4cc`  |
| 678    | No documented layout | `924c9292a4cc`  |
| 670    | No documented layout | `924c9292a4cc`  |
| 661    | No documented layout | `924c9292a4cc`  |
| 656    | No documented layout | `924c9292a4cc`  |
| 652    | No documented layout | `924c9292a4cc`  |
| 643    | No documented layout | `924c9292a4cc`  |
| 637    | No documented layout | `924c9292a4cc`  |
| 630    | No documented layout | `924c9292a4cc`  |
| 627    | No documented layout | `924c9292a4cc`  |
| 621    | No documented layout | `924c9292a4cc`  |
| 617    | No documented layout | `924c9292a4cc`  |
| 615    | No documented layout | `924c9292a4cc`  |
| 606    | No documented layout | `924c9292a4cc`  |
| 599    | No documented layout | `924c9292a4cc`  |
| 592    | No documented layout | `924c9292a4cc`  |
| 586    | No documented layout | `924c9292a4cc`  |
| 577    | No documented layout | `924c9292a4cc`  |
| 569    | No documented layout | `924c9292a4cc`  |
| 561    | No documented layout | `924c9292a4cc`  |
| 554    | No documented layout | `924c9292a4cc`  |
| 542    | No documented layout | `924c9292a4cc`  |
| 532    | No documented layout | `924c9292a4cc`  |
| 531    | No documented layout | `924c9292a4cc`  |
| 526    | No documented layout | `924c9292a4cc`  |
| 521    | No documented layout | `924c9292a4cc`  |
| 517    | No documented layout | `924c9292a4cc`  |
| 510    | No documented layout | `924c9292a4cc`  |
| 508    | No documented layout | `924c9292a4cc`  |
| 504    | No documented layout | `924c9292a4cc`  |
| 497    | No documented layout | `924c9292a4cc`  |
| 491    | No documented layout | `924c9292a4cc`  |
| 485    | No documented layout | `924c9292a4cc`  |
| 478    | No documented layout | `924c9292a4cc`  |
| 472    | No documented layout | `924c9292a4cc`  |
| 466    | No documented layout | `924c9292a4cc`  |
| 457    | No documented layout | `924c9292a4cc`  |
| 452    | No documented layout | `924c9292a4cc`  |
| 449    | No documented layout | `924c9292a4cc`  |
| 435    | No documented layout | `924c9292a4cc`  |

<!-- versions:end -->

## Companion Files

The file is self-contained. The handler reads class names through the shared
LOC lookup:

| File                  | Required | Role                                   |
| --------------------- | -------- | -------------------------------------- |
| `languagedata_en.loc` | Optional | Class names (LOC type 21, `str_id1` = class type) |

All multi-byte values are little-endian.

## Layout 11

Client 3561 added 16 bytes to the Stat Body: 8 zero bytes after
`varied_speed_rate` and 8 after `max_varied_speed`. Without them, all 6,157
level records are the same on clients 3537 and 3561.

### File Layout

A PABR file with no row count after the magic: the class groups start at
`+0x04`, and each group opens with its own level count. After the groups come
50 empty groups (200 zero bytes), then a PABR string table with the layout of
`employeeexp.bss`.

| Offset                      | Type                                  | Field                | Notes                                                             |
| --------------------------- | ------------------------------------- | -------------------- | ----------------------------------------------------------------- |
| `+0x00`                     | char[4]                               | magic                | ASCII `PABR`                                                      |
| `+0x04`                     | Class Group[while level_count != 0]   | class_groups         | One group per class slot, 47 groups (class types 0 to 46) on client 3464; they end at the first `level_count` of `0`, the start of `empty_class_groups` |
| `class_groups+0x00`         | Class Group[50]                       | empty_class_groups   | Class types 51 to 100, each a `level_count` of `0`, see Empty Class Groups |
| `empty_class_groups+0x00`   | String Table                          | string_table         | See String Table                                                  |
| `string_table+0x00`         | u32                                   | table_start          | Offset of the string table                                        |
| `string_table+0x04`         | u32                                   | zero                 | Always 0                                                          |

The walk over the groups ends 200 bytes before the stored `table_start`. The string table holds one wide string,
`1D1`. The parser ends the groups at the first `level_count` of `0` or at
`table_start`, whichever comes first, and then needs exactly 200 zero bytes
before `table_start`.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                |
| ------- | ------------------ | ------------ | ------------------------------------ |
| `+0x00` | u32                | string_count | `1` on client 3464                   |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries                  |

### Class Group (variable: 4 bytes + levels)

`4 + 252 x level_count` bytes.

| Offset  | Type                      | Field       | Notes |
| ------- | ------------------------- | ----------- | ----- |
| `+0x00` | u32                       | level_count | `131` in every group on client 3561 (levels 0 to 130) |
| `+0x04` | Level Record[level_count] | levels      | `level_count` level records, level 0 first |

### Level Record (252 bytes)

| Offset  | Type       | Field       | Notes |
| ------- | ---------- | ----------- | ----- |
| `+0x00` | u32        | class_type  | Equals the group index; the class type `getClassType()` returns |
| `+0x04` | i32        | level       | Equals the record index in the group |
| `+0x08` | i64        | require_exp | EXP from `level` to the next, the same in every group (EXP to the Next Level) |
| `+0x10` | bytes[24]  | unknown_10  | Always 0. `require_exp_limit` and `contents_require_exp_limit` of Layout 9 and the 8 bytes client 3464 added, in an order the zeros do not tell |
| `+0x28` | Stat Body  | stats       | See Stat Body |
| `+0xB4` | Attack[3]  | attacks     | Direct, ranged and magic attack, see Attack |
| `+0xCC` | Defense[3] | defenses    | Against direct, ranged and magic attacks, see Defense |

### Stat Body (140 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | Always `1.0` here, the value of an empty `HP` (Constant Fields). Mount HP in `servantexperience.dbss` |
| `+0x04` | i32       | max_mp                          | Always `1` here. Mount stamina in `servantexperience.dbss` |
| `+0x08` | i32[5]    | sub_resource_point              | One per sub resource kind, see Sub Resource Points. Always `0` |
| `+0x1C` | f32       | hp_regen                        | Always `1.0`, see Constant Fields |
| `+0x20` | i32       | mp_regen                        | Always `0` |
| `+0x24` | i32       | ap_regen                        | Always `0` |
| `+0x28` | i32       | regen_sub_resource_point        | Always `0` |
| `+0x2C` | i32       | active_regen_sub_resource_point | Always `0` |
| `+0x30` | i32       | critical_rate                   | Always `0`. `1` to `100` on 13 characters of `characterstatic.dbss` |
| `+0x34` | i32       | max_critical_rate               | Always `0`. `5` for mounts |
| `+0x38` | i32       | max_drop_item_luck              | `0` at level 0, `5` from level 1 |
| `+0x3C` | i32       | max_fishing_luck                | `0` at level 0, `5` from level 1 |
| `+0x40` | i32       | max_collection_luck             | `0` at level 0, `5` from level 1 |
| `+0x44` | i64       | max_weight                      | Always `0`. Set in `characterstatic.dbss` and `servantexperience.dbss`, LT x 10,000 |
| `+0x4C` | f32       | production_hit                  | Always `1.0`, see Constant Fields |
| `+0x50` | i32       | suspension                      | Always `0`. Set in `characterstatic.dbss` |
| `+0x54` | i32[3]    | varied_speed_rate               | Attack, movement and casting speed, always `0` |
| `+0x60` | bytes[8]  | unknown_60                      | Always `0` (client 3561) |
| `+0x68` | i32[3]    | max_varied_speed                | Attack, movement and casting speed limits. `0, 0, 0` at level 0, `5, 5, 5` from level 1 |
| `+0x74` | bytes[8]  | unknown_74                      | Always `0` (client 3561) |
| `+0x7C` | f32       | injury_hp_regen                 | Always `1.0`, see Constant Fields |
| `+0x80` | f32       | ap_bonus                        | `LVDD`. `0` below level 60, `1.0` from level 60 |
| `+0x84` | f32       | dp_bonus                        | `LVPV`. `0` below level 56, `1.0` from level 56 |
| `+0x88` | bytes[4]  | unknown_88                      | Always `0`, new in client 3326 |

`ap_bonus` and `dp_bonus` are the `lvdd` and `lvpv` values of the level-up
window. `PaGlobalFunc_Levelup_Info_All_SelfPlayerCurrentLevelInfo(...,
lvdd, lvpv)` in `panel_window_levelup_info_all_2.luac` (decompiled with
unluac) clears `lvpv` unless the player is level 56 and `lvdd` unless the
player is level 60, then shows `lvdd` on the Attack line and `lvpv` on the
Defense line. Those are the two levels where `dp_bonus` and `ap_bonus` change
from 0 to 1.

### Attack (8 bytes)

| Offset  | Type | Field    | Notes |
| ------- | ---- | -------- | ----- |
| `+0x00` | u32  | dice_ref | String index of the damage dice, `0` on every record |
| `+0x04` | f32  | accuracy | Always `0` |

### Defense (16 bytes)

| Offset  | Type | Field                   | Notes |
| ------- | ---- | ----------------------- | ----- |
| `+0x00` | f32  | evasion                 | Always `0` |
| `+0x04` | f32  | hidden_evasion          | Always `0` |
| `+0x08` | f32  | damage_reduction        | Always `0` |
| `+0x0C` | f32  | hidden_damage_reduction | Always `0` |

## Layout 10

The two runs around `max_varied_speed` do not exist, so the Stat Body is 124
bytes and a level record 236. Layout 7 has records of the same size, and
`max_mp` tells them apart.

### Level Record (236 bytes)

| Offset  | Type       | Field       | Notes |
| ------- | ---------- | ----------- | ----- |
| `+0x00` | u32        | class_type  | |
| `+0x04` | i32        | level       | |
| `+0x08` | i64        | require_exp | |
| `+0x10` | bytes[24]  | unknown_10  | |
| `+0x28` | Stat Body  | stats       | |
| `+0xA4` | Attack[3]  | attacks     | |
| `+0xBC` | Defense[3] | defenses    | |

### Stat Body (124 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32 = 1   | max_mp                          | `1` on every record. Tells the 236-byte records of Layouts 10 and 7 apart |
| `+0x08` | i32[5]    | sub_resource_point              | |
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

## Layout 9

8 bytes fewer before the Stat Body. A level record is 228 bytes.

### Level Record (228 bytes)

| Offset  | Type       | Field                      | Notes |
| ------- | ---------- | -------------------------- | ----- |
| `+0x00` | u32        | class_type                 | |
| `+0x04` | i32        | level                      | |
| `+0x08` | i64        | require_exp                | |
| `+0x10` | i64        | require_exp_limit          | Always 0 |
| `+0x18` | i64        | contents_require_exp_limit | Always 0 |
| `+0x20` | Stat Body  | stats                      | |
| `+0x9C` | Attack[3]  | attacks                    | |
| `+0xB4` | Defense[3] | defenses                   | |

### Stat Body (124 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i32[5]    | sub_resource_point              | |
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

## Layout 8

No 4 bytes after `dp_bonus`. A level record is 224 bytes.

### Level Record (224 bytes)

| Offset  | Type       | Field                      | Notes |
| ------- | ---------- | -------------------------- | ----- |
| `+0x00` | u32        | class_type                 | |
| `+0x04` | i32        | level                      | |
| `+0x08` | i64        | require_exp                | |
| `+0x10` | i64        | require_exp_limit          | |
| `+0x18` | i64        | contents_require_exp_limit | |
| `+0x20` | Stat Body  | stats                      | |
| `+0x98` | Attack[3]  | attacks                    | |
| `+0xB0` | Defense[3] | defenses                   | |

### Stat Body (120 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i32[5]    | sub_resource_point              | |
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

## Layout 7

`damage_resistance` sits before `varied_speed_rate`. A level record is 236
bytes, as in Layout 10, with the Stat Body 8 bytes earlier.

### Level Record (236 bytes)

| Offset  | Type       | Field                      | Notes |
| ------- | ---------- | -------------------------- | ----- |
| `+0x00` | u32        | class_type                 | |
| `+0x04` | i32        | level                      | |
| `+0x08` | i64        | require_exp                | |
| `+0x10` | i64        | require_exp_limit          | |
| `+0x18` | i64        | contents_require_exp_limit | |
| `+0x20` | Stat Body  | stats                      | |
| `+0xA4` | Attack[3]  | attacks                    | |
| `+0xBC` | Defense[3] | defenses                   | |

### Stat Body (132 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32 = 1   | max_mp                          | `1` on every record. Tells the 236-byte records of Layouts 10 and 7 apart |
| `+0x08` | i32[5]    | sub_resource_point              | |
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
| `+0x54` | i32[3]    | damage_resistance               | Direct, ranged, magic: always `0` |
| `+0x60` | i32[3]    | varied_speed_rate               | |
| `+0x6C` | i32[3]    | max_varied_speed                | |
| `+0x78` | f32       | injury_hp_regen                 | |
| `+0x7C` | f32       | ap_bonus                        | |
| `+0x80` | f32       | dp_bonus                        | |

## Layout 6

`class_type` is a u8, the Stat Body has a `stun_gauge`, and 48 bytes follow the
defenses: the damage rate and the string indexes of 11 more dice. A level
record is 286 bytes, as in Layout 3, whose file has no empty groups.

### Level Record (286 bytes)

| Offset   | Type       | Field                      | Notes |
| -------- | ---------- | -------------------------- | ----- |
| `+0x00`  | u8         | class_type                 | The class type of the group |
| `+0x01`  | bytes[3]   | padding_01                 | Alignment of `level`, written with the struct. Byte 0 is leftover memory: one value per file that changes from build to build (`0x7C` on client 1784, `0x95` on client 1594, `0x02` on client 2891) |
| `+0x04`  | i32        | level                      | |
| `+0x08`  | i64        | require_exp                | Always 0, see EXP to the Next Level |
| `+0x10`  | i64        | require_exp_limit          | Always 0 |
| `+0x18`  | i64        | contents_require_exp_limit | Always 0 |
| `+0x20`  | Stat Body  | stats                      | |
| `+0xA6`  | Attack[3]  | attacks                    | |
| `+0xBE`  | Defense[3] | defenses                   | |
| `+0xEE`  | i32        | damage_rate                | `1000000` on every record: the rate of the damage dice in millionths |
| `+0xF2`  | u32        | max_hp_dice_ref            | String index, always `0` |
| `+0xF6`  | u32        | max_mp_dice_ref            | String index, always `0` |
| `+0xFA`  | u32[3]     | accuracy_dice_refs         | Direct, ranged, magic: string index `1`, the empty string, on every record |
| `+0x106` | u32[3]     | evasion_dice_refs          | As `accuracy_dice_refs` |
| `+0x112` | u32[3]     | damage_reduction_dice_refs | As `accuracy_dice_refs` |

### Stat Body (134 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i16       | stun_gauge                      | `0` at level 0, `100` at level 1, then `+2` per level up to `298` at level 100 |
| `+0x0A` | i32[5]    | sub_resource_point              | |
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

## Layout 5

`penetration` ends the level record, 298 bytes. Client 2891 has 37 groups
(class types 0 to 36).

### Level Record (298 bytes)

| Offset   | Type       | Field                      | Notes |
| -------- | ---------- | -------------------------- | ----- |
| `+0x00`  | u8         | class_type                 | |
| `+0x01`  | bytes[3]   | padding_01                 | Alignment of `level` |
| `+0x04`  | i32        | level                      | |
| `+0x08`  | i64        | require_exp                | |
| `+0x10`  | i64        | require_exp_limit          | |
| `+0x18`  | i64        | contents_require_exp_limit | |
| `+0x20`  | Stat Body  | stats                      | |
| `+0xA6`  | Attack[3]  | attacks                    | |
| `+0xBE`  | Defense[3] | defenses                   | |
| `+0xEE`  | i32        | damage_rate                | |
| `+0xF2`  | u32        | max_hp_dice_ref            | |
| `+0xF6`  | u32        | max_mp_dice_ref            | |
| `+0xFA`  | u32[3]     | accuracy_dice_refs         | |
| `+0x106` | u32[3]     | evasion_dice_refs          | |
| `+0x112` | u32[3]     | damage_reduction_dice_refs | |
| `+0x11E` | i32[3]     | penetration                | |

## Layout 4

The groups run up to the string table with no empty groups between. Client 1784
has 82 groups (class types 0 to 31 and 51 to 100). Layout 5 empties the last 50.

### File Layout

| Offset              | Type                       | Field        | Notes |
| ------------------- | -------------------------- | ------------ | ----- |
| `+0x00`             | char[4]                    | magic        | ASCII `PABR` |
| `+0x04`             | Class Group[..table_start] | class_groups | Groups back to back until `table_start` |
| `class_groups+0x00` | String Table               | string_table | Two strings, `1D1` and an empty one |
| `EOF-0x08`          | u32                        | table_start  | Offset of the string table, where the groups end |
| `EOF-0x04`          | u32                        | zero         | Always 0 |

## Layout 3

No `penetration`, so a level record is 286 bytes. File Layout is as in Layout
4.

### Level Record (286 bytes)

| Offset   | Type       | Field                      | Notes |
| -------- | ---------- | -------------------------- | ----- |
| `+0x00`  | u8         | class_type                 | |
| `+0x01`  | bytes[3]   | padding_01                 | Alignment of `level` |
| `+0x04`  | i32        | level                      | |
| `+0x08`  | i64        | require_exp                | |
| `+0x10`  | i64        | require_exp_limit          | |
| `+0x18`  | i64        | contents_require_exp_limit | |
| `+0x20`  | Stat Body  | stats                      | |
| `+0xA6`  | Attack[3]  | attacks                    | |
| `+0xBE`  | Defense[3] | defenses                   | |
| `+0xEE`  | i32        | damage_rate                | |
| `+0xF2`  | u32        | max_hp_dice_ref            | |
| `+0xF6`  | u32        | max_mp_dice_ref            | |
| `+0xFA`  | u32[3]     | accuracy_dice_refs         | |
| `+0x106` | u32[3]     | evasion_dice_refs          | |
| `+0x112` | u32[3]     | damage_reduction_dice_refs | |

## Layout 2

The Stat Body ends with `injury_hp_regen`: no `ap_bonus` and no `dp_bonus`. A
level record is 278 bytes.

### Level Record (278 bytes)

| Offset   | Type       | Field                      | Notes |
| -------- | ---------- | -------------------------- | ----- |
| `+0x00`  | u8         | class_type                 | |
| `+0x01`  | bytes[3]   | padding_01                 | Alignment of `level` |
| `+0x04`  | i32        | level                      | |
| `+0x08`  | i64        | require_exp                | |
| `+0x10`  | i64        | require_exp_limit          | |
| `+0x18`  | i64        | contents_require_exp_limit | |
| `+0x20`  | Stat Body  | stats                      | |
| `+0x9E`  | Attack[3]  | attacks                    | |
| `+0xB6`  | Defense[3] | defenses                   | |
| `+0xE6`  | i32        | damage_rate                | |
| `+0xEA`  | u32        | max_hp_dice_ref            | |
| `+0xEE`  | u32        | max_mp_dice_ref            | |
| `+0xF2`  | u32[3]     | accuracy_dice_refs         | |
| `+0xFE`  | u32[3]     | evasion_dice_refs          | |
| `+0x10A` | u32[3]     | damage_reduction_dice_refs | |

### Stat Body (126 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i16       | stun_gauge                      | |
| `+0x0A` | i32[5]    | sub_resource_point              | |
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

## Layout 1

The Stat Body ends with `max_varied_speed`. A level record is 274 bytes.

### Level Record (274 bytes)

| Offset   | Type       | Field                      | Notes |
| -------- | ---------- | -------------------------- | ----- |
| `+0x00`  | u8         | class_type                 | |
| `+0x01`  | bytes[3]   | padding_01                 | Alignment of `level` |
| `+0x04`  | i32        | level                      | |
| `+0x08`  | i64        | require_exp                | |
| `+0x10`  | i64        | require_exp_limit          | |
| `+0x18`  | i64        | contents_require_exp_limit | |
| `+0x20`  | Stat Body  | stats                      | |
| `+0x9A`  | Attack[3]  | attacks                    | |
| `+0xB2`  | Defense[3] | defenses                   | |
| `+0xE2`  | i32        | damage_rate                | |
| `+0xE6`  | u32        | max_hp_dice_ref            | |
| `+0xEA`  | u32        | max_mp_dice_ref            | |
| `+0xEE`  | u32[3]     | accuracy_dice_refs         | |
| `+0xFA`  | u32[3]     | evasion_dice_refs          | |
| `+0x106` | u32[3]     | damage_reduction_dice_refs | |

### Stat Body (122 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i16       | stun_gauge                      | |
| `+0x0A` | i32[5]    | sub_resource_point              | |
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

## Notes

- The stat body, `_common/stat_body.py`, is shared with
  [hardcorecharacterstatstaticstatus.bss](hardcorecharacterstatstaticstatus_bss.md)
  and [servantexperience.dbss](../dbss/servantexperience_dbss.md). The
  same fields in the same order are in
  [characterstatic.dbss](../dbss/characterstatic_dbss.md). The hex in an
  `unknown_<hex>` name is the offset in the newest layout.
- The parser reads the groups up to the first `level_count` of `0` or up to
  `table_start`, and then needs the 50 empty groups before `table_start`, or none
  up to Layout 4. It keeps a group's class type from its first record and
  needs every later record to hold the same class type and its own level,
  and the class types to rise from group to group.
- On client 3464 the 47 groups are byte-identical apart from `class_type`,
  and each group holds four distinct stat bodies: level 0, levels 1 to 55,
  levels 56 to 59 and levels 60 to 130. The unused class types (13, 14, 18,
  22 and those above the last class) have the same records as Warrior.
- Each row of `hardcorecharacterstatstaticstatus.bss` holds a stat body. On
  client 3464 every one equals the level 60 body here.
- `characterstatic.dbss` and `servantexperience.dbss` hold `5, 5, 5` in the
  three luck limits and `10, 10, 10` in `max_varied_speed`.
  `servantexperience.dbss` also holds `5` in `max_critical_rate`.
- String index 0 is `1D1`, one roll of a one-sided die, the text an empty dice
  cell gets. Up to client 2907 the string table has a second, empty string,
  which nine of the eleven dice indexes at the end of a record hold.
- The level-up window gets HP, MP, stun and weight gains from the same event
  (`hp, mp, stun, weight, lvdd, lvpv`), but no field of this file changes
  with them. `max_hp` and `max_mp` hold `1.0` and `1` on every level, so
  player HP and MP come from another table.

## Empty Class Groups

The 200 zero bytes after the groups are 50 more groups with a `level_count` of
`0`, one for each class type from 51 to 100. Clients 1167 to 2235 store these
50 groups filled, after the groups of class types 0 to 31. Client 2243 emptied
them and still has 82 groups. Later clients add class types in front (0 to 36
on client 2250, 0 to 46 on client 3381), and the last 50 groups stay empty.

## Sub Resource Points

`sub_resource_point` holds five values, one per sub resource kind. The
decompiled version 1784 server code reads the 20 bytes as one block, copies the
five values into five neighboring stats of the character, and limits each to
`9999` in a loop over the kinds 0 to 4. The packet that resets a character's
sub resource points carries the kind and the maximum of that kind.

The sheets have one `SubResourcePoint` column, which fills kind 0.

## Constant Fields

`max_hp`, `max_mp`, `hp_regen`, `production_hit` and `injury_hp_regen` hold `1`
on every record. I checked the fill in the game code of client 1784: where the
`HP` column is 0, it sets HP `1.0`, MP `1`, HPRegen `1.0` and InjuryHPRegen
`1.0`, and it stores `ProductionHit` as at least `1.0`. The columns are empty
for player classes. The same rule shows in the mount table: `hp_regen` and
`injury_hp_regen` are `1.0` exactly on the records whose `max_hp` is `1.0`.

## Field Names

The names follow the `Pc_Table` sheet of the version 1784 server datasheets,
which shares 4,192 (class, level) rows with client 3473, and the columns the
game code of client 1784 fills the fields from.

| Field                              | Column |
| ---------------------------------- | ------ |
| max_hp, max_mp                     | `HP`, `MP` |
| stun_gauge                         | `StunGauge` |
| hp_regen, injury_hp_regen          | `HPRegen`, `InjuryHPRegen` |
| sub_resource_point                 | `SubResourcePoint` (value 0) |
| max_critical_rate                  | `MaxCriticalRate` |
| max_drop_item_luck                 | `MaxDropItemLuck` |
| max_fishing_luck                   | `MaxFishingLuck` |
| max_collection_luck                | `MaxCollectionLuck` |
| production_hit                     | `ProductionHit` |
| max_varied_speed                   | `MaxAttackSpeed`, `MaxMoveSpeed`, `MaxCastingSpeed` |
| ap_bonus, dp_bonus                 | `LVDD`, `LVPV` |
| attacks                            | `DDD` and `DHIT`, `RDD` and `RHIT`, `MDD` and `MHIT` |
| penetration                        | `PenerationDPV`, `PenerationRPV`, `PenerationMPV` |

`LVDD` equals `ap_bonus` and `LVPV` equals `dp_bonus` on all 4,192 rows. The
six luck and speed limits are `0` on level 0 and `5` from level 1 in the sheet
and in the file, and `MaxCriticalRate` is `0` on every row, as is
`max_critical_rate`. [servantexperience.dbss](../dbss/servantexperience_dbss.md#field-names)
tells the limits apart: its `Servant_Table` holds `5` in the four critical and
luck columns and `10` in the three speed columns, and so does its body.

The order inside `varied_speed_rate` and `max_varied_speed` is attack, movement,
casting, checked in the game code of client 1784.

`stun_gauge` is in the file up to client 2907 and holds `100` on level 1,
rising by 2 per level, as the sheet does. `suspension` takes the `Suspension`
column in the character table only. `Pc_Table` has that column too, but it is not
read, and the field is 0 here.

`require_exp` is the `RequireEXP` column, which follows `Class` and `Level` in
the `Pc_Table` developer sheet of client 1784 as the i64 follows `class_type`
and `level` here.

## EXP to the Next Level

On client 3537 `require_exp` is the same in all 47 groups: 20 on levels 0 and 1, then 24, 28, 33, 39, 58 up to 14,313,752,948,579 on level 99, which levels 100 to 130 repeat. It never falls from one level to the next. Client 3473 holds the same values.

Client 1784 holds 0 on every record, as does every client I checked up to 3464, because its developer sheet has the column as `%RequireEXP`, and the sheet compiler leaves `%` columns out of the client's file. The sheet fills it on all 4,192 (class, level) rows: 5, 5, 6, 12, 46, 70, 94 from level 0 up, the same for every class up to level 70 (279,116,481,945,600). I checked its use in the game code of client 1784: while a character's EXP reaches the value of its level, the server subtracts it and raises the level by one, and it sends the current level's value to the client. The client Lua reads that one through `getNeedExp_s64()` for the bar in `panel_selfplayerexpgage.luac`.

The name on client 3537 rests on the place of the field and the shape of its curve: the values are lower than those of the 1784 sheet from level 4 up, so the two curves cannot be matched row by row.

## Open Questions

### Clients Before 814

Client 805 has level records of 270 bytes, one i32 fewer between `hp_regen` and
the luck limits than Layout 1. Which regeneration field is missing is open, as
all of them are 0. Clients 508 to 804 have other record sizes, and client 435 has
no `PABR` magic. The parser rejects them.

### The Two Speeds of Client 3561

`unknown_60` and `unknown_74` are 8 bytes after each block of three speeds.
[enchantstaticstatus.dbss](../dbss/enchantstaticstatus_dbss.md), which stores one
such block, grew by 8 bytes in the same client, so the speed blocks look like
they went from three values to five. The Lua of client 3561 also calls
`ToClient_getHuntingMoveSpeed` and `ToClient_getHuntingAttackSpeed`
(`panel_window_statnew_all_1.luac`), which the Lua of client 3537 does not. Every
value is `0`, so nothing ties the two getters to these bytes.

### The 8 Bytes Added at Client 3464

`unknown_10` grew from the two EXP limits, 16 bytes, to 24 bytes. All of it is 0,
so the data does not tell which of the three is new.
