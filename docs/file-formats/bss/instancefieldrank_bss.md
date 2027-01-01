# `instancefieldrank.bss` Format

## Purpose

The ranked play tables of the Shadow Arena, four lists in a row: options
per mode, the points of each placement, the points a tier adds or takes
away, and the tiers with their names and icons (`브론즈 2티어`, Bronze
Tier 2, to `다이아몬드 1티어`, Diamond Tier 1). From client 2122 on all four
lists are empty, and the last client with the file is 2919.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes  | Records                                                                             | Row bytes |
| ------ | -------------- | ----------------------- | ------ | ----------------------------------------------------------------------------------- | --------- |
| 11     | 1743 and later | `instancefieldrank.bss` | 32     | 1 String Table                                                                      | 4         |
| 10     | 1685 to 1737   | `instancefieldrank.bss` | 12,573 | 3 Mode Option, 100 Tier Point, 4 Point Group, 54 Tier Check, 2 Check Group, 27 Tier | 41        |
| 9      | 1636 to 1680   | `instancefieldrank.bss` | 12,549 | 3 Mode Option, 100 Tier Point, 4 Point Group, 54 Tier Check, 2 Check Group, 27 Tier | 41        |
| 8      | 1554 to 1628   | `instancefieldrank.bss` | 12,525 | 3 Mode Option, 100 Tier Point, 4 Point Group, 54 Tier Check, 2 Check Group, 27 Tier | 41        |
| 7      | 1474 to 1547   | `instancefieldrank.bss` | 12,477 | 3 Mode Option, 100 Tier Point, 4 Point Group, 54 Tier Check, 2 Check Group, 27 Tier | 41        |
| 6      | 1453 to 1466   | `instancefieldrank.bss` | 11,481 | 3 Mode Option, 84 Tier Point, 3 Point Group, 54 Tier Check, 2 Check Group, 27 Tier  | 37        |
| 5      | 1421 to 1450   | `instancefieldrank.bss` | 11,433 | 3 Mode Option, 84 Tier Point, 3 Point Group, 54 Tier Check, 2 Check Group, 27 Tier  | 37        |
| 4      | 1405 to 1417   | `instancefieldrank.bss` | 10,701 | 3 Mode Option, 84 Tier Point, 3 Point Group, 54 Tier Check, 2 Check Group, 27 Tier  | 29        |
| 3      | 1401           | `instancefieldrank.bss` | 8,411  | 3 Mode Option, 84 Tier Point, 3 Point Group, 54 Tier Check, 2 Check Group, 27 Tier  | 29        |
| 2      | 1390 to 1396   | `instancefieldrank.bss` | 8,195  | 3 Mode Option, 84 Tier Point, 3 Point Group, 54 Tier Check, 2 Check Group, 27 Tier  | 29        |
| 1      | 1381 to 1386   | `instancefieldrank.bss` | 16     | 1 String Table                                                                      | 4         |

| Layout | File                    | Known            | Unknown      |
| ------ | ----------------------- | ---------------- | ------------ |
| 11     | `instancefieldrank.bss` | 32 B (100.0%)    | 0 B (0.0%)   |
| 10     | `instancefieldrank.bss` | 12,365 B (98.3%) | 208 B (1.7%) |
| 9      | `instancefieldrank.bss` | 12,341 B (98.3%) | 208 B (1.7%) |
| 8      | `instancefieldrank.bss` | 12,317 B (98.3%) | 208 B (1.7%) |
| 7      | `instancefieldrank.bss` | 12,269 B (98.3%) | 208 B (1.7%) |
| 6      | `instancefieldrank.bss` | 11,289 B (98.3%) | 192 B (1.7%) |
| 5      | `instancefieldrank.bss` | 11,241 B (98.3%) | 192 B (1.7%) |
| 4      | `instancefieldrank.bss` | 10,509 B (98.2%) | 192 B (1.8%) |
| 3      | `instancefieldrank.bss` | 8,219 B (97.7%)  | 192 B (2.3%) |
| 2      | `instancefieldrank.bss` | 8,003 B (97.7%)  | 192 B (2.3%) |
| 1      | `instancefieldrank.bss` | 16 B (100.0%)    | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result    | Checked against |
| ------ | --------- | --------------- |
| 3569   | No file   | `db965f6d1815`  |
| 3561   | No file   | `db965f6d1815`  |
| 3537   | No file   | `db965f6d1815`  |
| 3483   | No file   | `db965f6d1815`  |
| 3482   | No file   | `db965f6d1815`  |
| 3474   | No file   | `db965f6d1815`  |
| 3473   | No file   | `db965f6d1815`  |
| 3464   | No file   | `db965f6d1815`  |
| 3458   | No file   | `db965f6d1815`  |
| 3454   | No file   | `db965f6d1815`  |
| 3444   | No file   | `db965f6d1815`  |
| 3435   | No file   | `db965f6d1815`  |
| 3426   | No file   | `db965f6d1815`  |
| 3418   | No file   | `db965f6d1815`  |
| 3412   | No file   | `db965f6d1815`  |
| 3402   | No file   | `db965f6d1815`  |
| 3396   | No file   | `db965f6d1815`  |
| 3387   | No file   | `db965f6d1815`  |
| 3381   | No file   | `db965f6d1815`  |
| 3373   | No file   | `db965f6d1815`  |
| 3364   | No file   | `db965f6d1815`  |
| 3356   | No file   | `db965f6d1815`  |
| 3349   | No file   | `db965f6d1815`  |
| 3342   | No file   | `db965f6d1815`  |
| 3335   | No file   | `db965f6d1815`  |
| 3326   | No file   | `db965f6d1815`  |
| 3321   | No file   | `db965f6d1815`  |
| 3314   | No file   | `db965f6d1815`  |
| 3303   | No file   | `db965f6d1815`  |
| 3302   | No file   | `db965f6d1815`  |
| 3293   | No file   | `db965f6d1815`  |
| 3283   | No file   | `db965f6d1815`  |
| 3275   | No file   | `db965f6d1815`  |
| 3267   | No file   | `db965f6d1815`  |
| 3258   | No file   | `db965f6d1815`  |
| 3251   | No file   | `db965f6d1815`  |
| 3242   | No file   | `db965f6d1815`  |
| 3235   | No file   | `db965f6d1815`  |
| 3229   | No file   | `db965f6d1815`  |
| 3212   | No file   | `db965f6d1815`  |
| 3203   | No file   | `db965f6d1815`  |
| 3193   | No file   | `db965f6d1815`  |
| 3186   | No file   | `db965f6d1815`  |
| 3177   | No file   | `db965f6d1815`  |
| 3169   | No file   | `db965f6d1815`  |
| 3158   | No file   | `db965f6d1815`  |
| 3151   | No file   | `db965f6d1815`  |
| 3144   | No file   | `db965f6d1815`  |
| 3133   | No file   | `db965f6d1815`  |
| 3125   | No file   | `db965f6d1815`  |
| 3118   | No file   | `db965f6d1815`  |
| 3111   | No file   | `db965f6d1815`  |
| 3103   | No file   | `db965f6d1815`  |
| 3095   | No file   | `db965f6d1815`  |
| 3086   | No file   | `db965f6d1815`  |
| 3072   | No file   | `db965f6d1815`  |
| 3062   | No file   | `db965f6d1815`  |
| 3052   | No file   | `db965f6d1815`  |
| 3045   | No file   | `db965f6d1815`  |
| 3037   | No file   | `db965f6d1815`  |
| 3030   | No file   | `db965f6d1815`  |
| 3021   | No file   | `db965f6d1815`  |
| 3012   | No file   | `db965f6d1815`  |
| 3002   | No file   | `db965f6d1815`  |
| 2995   | No file   | `db965f6d1815`  |
| 2987   | No file   | `db965f6d1815`  |
| 2978   | No file   | `db965f6d1815`  |
| 2970   | No file   | `db965f6d1815`  |
| 2959   | No file   | `db965f6d1815`  |
| 2951   | No file   | `db965f6d1815`  |
| 2942   | No file   | `db965f6d1815`  |
| 2935   | No file   | `db965f6d1815`  |
| 2932   | No file   | `db965f6d1815`  |
| 2923   | No file   | `db965f6d1815`  |
| 2919   | Layout 11 | `db965f6d1815`  |
| 2907   | Layout 11 | `db965f6d1815`  |
| 2900   | Layout 11 | `db965f6d1815`  |
| 2891   | Layout 11 | `db965f6d1815`  |
| 2882   | Layout 11 | `db965f6d1815`  |
| 2872   | Layout 11 | `db965f6d1815`  |
| 2863   | Layout 11 | `db965f6d1815`  |
| 2855   | Layout 11 | `db965f6d1815`  |
| 2849   | Layout 11 | `db965f6d1815`  |
| 2844   | Layout 11 | `db965f6d1815`  |
| 2834   | Layout 11 | `db965f6d1815`  |
| 2825   | Layout 11 | `db965f6d1815`  |
| 2819   | Layout 11 | `db965f6d1815`  |
| 2811   | Layout 11 | `db965f6d1815`  |
| 2803   | Layout 11 | `db965f6d1815`  |
| 2794   | Layout 11 | `db965f6d1815`  |
| 2783   | Layout 11 | `db965f6d1815`  |
| 2774   | Layout 11 | `db965f6d1815`  |
| 2765   | Layout 11 | `db965f6d1815`  |
| 2756   | Layout 11 | `db965f6d1815`  |
| 2750   | Layout 11 | `db965f6d1815`  |
| 2743   | Layout 11 | `db965f6d1815`  |
| 2736   | Layout 11 | `db965f6d1815`  |
| 2726   | Layout 11 | `db965f6d1815`  |
| 2717   | Layout 11 | `db965f6d1815`  |
| 2709   | Layout 11 | `db965f6d1815`  |
| 2703   | Layout 11 | `db965f6d1815`  |
| 2695   | Layout 11 | `db965f6d1815`  |
| 2684   | Layout 11 | `db965f6d1815`  |
| 2672   | Layout 11 | `db965f6d1815`  |
| 2665   | Layout 11 | `db965f6d1815`  |
| 2657   | Layout 11 | `db965f6d1815`  |
| 2649   | Layout 11 | `db965f6d1815`  |
| 2644   | Layout 11 | `db965f6d1815`  |
| 2637   | Layout 11 | `db965f6d1815`  |
| 2629   | Layout 11 | `db965f6d1815`  |
| 2619   | Layout 11 | `db965f6d1815`  |
| 2612   | Layout 11 | `db965f6d1815`  |
| 2606   | Layout 11 | `db965f6d1815`  |
| 2602   | Layout 11 | `db965f6d1815`  |
| 2601   | Layout 11 | `db965f6d1815`  |
| 2592   | Layout 11 | `db965f6d1815`  |
| 2583   | Layout 11 | `db965f6d1815`  |
| 2575   | Layout 11 | `db965f6d1815`  |
| 2567   | Layout 11 | `db965f6d1815`  |
| 2560   | Layout 11 | `db965f6d1815`  |
| 2553   | Layout 11 | `db965f6d1815`  |
| 2545   | Layout 11 | `db965f6d1815`  |
| 2538   | Layout 11 | `db965f6d1815`  |
| 2529   | Layout 11 | `db965f6d1815`  |
| 2519   | Layout 11 | `db965f6d1815`  |
| 2513   | Layout 11 | `db965f6d1815`  |
| 2510   | Layout 11 | `db965f6d1815`  |
| 2507   | Layout 11 | `db965f6d1815`  |
| 2503   | Layout 11 | `db965f6d1815`  |
| 2498   | Layout 11 | `db965f6d1815`  |
| 2492   | Layout 11 | `db965f6d1815`  |
| 2487   | Layout 11 | `db965f6d1815`  |
| 2480   | Layout 11 | `db965f6d1815`  |
| 2474   | Layout 11 | `db965f6d1815`  |
| 2468   | Layout 11 | `db965f6d1815`  |
| 2460   | Layout 11 | `db965f6d1815`  |
| 2453   | Layout 11 | `db965f6d1815`  |
| 2444   | Layout 11 | `db965f6d1815`  |
| 2438   | Layout 11 | `db965f6d1815`  |
| 2434   | Layout 11 | `db965f6d1815`  |
| 2429   | Layout 11 | `db965f6d1815`  |
| 2421   | Layout 11 | `db965f6d1815`  |
| 2414   | Layout 11 | `db965f6d1815`  |
| 2407   | Layout 11 | `db965f6d1815`  |
| 2401   | Layout 11 | `db965f6d1815`  |
| 2397   | Layout 11 | `db965f6d1815`  |
| 2393   | Layout 11 | `db965f6d1815`  |
| 2384   | Layout 11 | `db965f6d1815`  |
| 2378   | Layout 11 | `db965f6d1815`  |
| 2372   | Layout 11 | `db965f6d1815`  |
| 2358   | Layout 11 | `db965f6d1815`  |
| 2352   | Layout 11 | `db965f6d1815`  |
| 2347   | Layout 11 | `db965f6d1815`  |
| 2343   | Layout 11 | `db965f6d1815`  |
| 2335   | Layout 11 | `db965f6d1815`  |
| 2327   | Layout 11 | `db965f6d1815`  |
| 2324   | Layout 11 | `db965f6d1815`  |
| 2319   | Layout 11 | `db965f6d1815`  |
| 2313   | Layout 11 | `db965f6d1815`  |
| 2308   | Layout 11 | `db965f6d1815`  |
| 2302   | Layout 11 | `db965f6d1815`  |
| 2295   | Layout 11 | `db965f6d1815`  |
| 2290   | Layout 11 | `db965f6d1815`  |
| 2284   | Layout 11 | `db965f6d1815`  |
| 2276   | Layout 11 | `db965f6d1815`  |
| 2269   | Layout 11 | `db965f6d1815`  |
| 2259   | Layout 11 | `db965f6d1815`  |
| 2250   | Layout 11 | `db965f6d1815`  |
| 2243   | Layout 11 | `db965f6d1815`  |
| 2235   | Layout 11 | `db965f6d1815`  |
| 2229   | Layout 11 | `db965f6d1815`  |
| 2224   | Layout 11 | `db965f6d1815`  |
| 2218   | Layout 11 | `db965f6d1815`  |
| 2215   | Layout 11 | `db965f6d1815`  |
| 2207   | Layout 11 | `db965f6d1815`  |
| 2203   | Layout 11 | `db965f6d1815`  |
| 2196   | Layout 11 | `db965f6d1815`  |
| 2192   | Layout 11 | `db965f6d1815`  |
| 2189   | Layout 11 | `db965f6d1815`  |
| 2183   | Layout 11 | `db965f6d1815`  |
| 2179   | Layout 11 | `db965f6d1815`  |
| 2171   | Layout 11 | `db965f6d1815`  |
| 2163   | Layout 11 | `db965f6d1815`  |
| 2156   | Layout 11 | `db965f6d1815`  |
| 2151   | Layout 11 | `db965f6d1815`  |
| 2147   | Layout 11 | `db965f6d1815`  |
| 2142   | Layout 11 | `db965f6d1815`  |
| 2138   | Layout 11 | `db965f6d1815`  |
| 2134   | Layout 11 | `db965f6d1815`  |
| 2130   | Layout 11 | `db965f6d1815`  |
| 2122   | Layout 11 | `db965f6d1815`  |
| 2107   | Layout 11 | `db965f6d1815`  |
| 2098   | Layout 11 | `db965f6d1815`  |
| 2089   | Layout 11 | `db965f6d1815`  |
| 2081   | Layout 11 | `db965f6d1815`  |
| 2073   | Layout 11 | `db965f6d1815`  |
| 2067   | Layout 11 | `db965f6d1815`  |
| 2063   | Layout 11 | `db965f6d1815`  |
| 2059   | Layout 11 | `db965f6d1815`  |
| 2052   | Layout 11 | `db965f6d1815`  |
| 2044   | Layout 11 | `db965f6d1815`  |
| 2039   | Layout 11 | `db965f6d1815`  |
| 2032   | Layout 11 | `db965f6d1815`  |
| 2025   | Layout 11 | `db965f6d1815`  |
| 2011   | Layout 11 | `db965f6d1815`  |
| 2005   | Layout 11 | `db965f6d1815`  |
| 2000   | Layout 11 | `db965f6d1815`  |
| 1996   | Layout 11 | `db965f6d1815`  |
| 1991   | Layout 11 | `db965f6d1815`  |
| 1985   | Layout 11 | `db965f6d1815`  |
| 1980   | Layout 11 | `db965f6d1815`  |
| 1969   | Layout 11 | `db965f6d1815`  |
| 1964   | Layout 11 | `db965f6d1815`  |
| 1958   | Layout 11 | `db965f6d1815`  |
| 1950   | Layout 11 | `db965f6d1815`  |
| 1945   | Layout 11 | `db965f6d1815`  |
| 1937   | Layout 11 | `db965f6d1815`  |
| 1933   | Layout 11 | `db965f6d1815`  |
| 1927   | Layout 11 | `db965f6d1815`  |
| 1921   | Layout 11 | `db965f6d1815`  |
| 1914   | Layout 11 | `db965f6d1815`  |
| 1908   | Layout 11 | `db965f6d1815`  |
| 1897   | Layout 11 | `db965f6d1815`  |
| 1892   | Layout 11 | `db965f6d1815`  |
| 1886   | Layout 11 | `db965f6d1815`  |
| 1881   | Layout 11 | `db965f6d1815`  |
| 1871   | Layout 11 | `db965f6d1815`  |
| 1866   | Layout 11 | `db965f6d1815`  |
| 1862   | Layout 11 | `db965f6d1815`  |
| 1854   | Layout 11 | `db965f6d1815`  |
| 1846   | Layout 11 | `db965f6d1815`  |
| 1838   | Layout 11 | `db965f6d1815`  |
| 1832   | Layout 11 | `db965f6d1815`  |
| 1826   | Layout 11 | `db965f6d1815`  |
| 1822   | Layout 11 | `db965f6d1815`  |
| 1818   | Layout 11 | `db965f6d1815`  |
| 1804   | Layout 11 | `db965f6d1815`  |
| 1794   | Layout 11 | `db965f6d1815`  |
| 1790   | Layout 11 | `db965f6d1815`  |
| 1784   | Layout 11 | `db965f6d1815`  |
| 1774   | Layout 11 | `db965f6d1815`  |
| 1771   | Layout 11 | `db965f6d1815`  |
| 1762   | Layout 11 | `db965f6d1815`  |
| 1759   | Layout 11 | `db965f6d1815`  |
| 1754   | Layout 11 | `db965f6d1815`  |
| 1749   | Layout 11 | `db965f6d1815`  |
| 1743   | Layout 11 | `db965f6d1815`  |
| 1737   | Layout 10 | `db965f6d1815`  |
| 1731   | Layout 10 | `db965f6d1815`  |
| 1725   | Layout 10 | `db965f6d1815`  |
| 1717   | Layout 10 | `db965f6d1815`  |
| 1710   | Layout 10 | `db965f6d1815`  |
| 1704   | Layout 10 | `db965f6d1815`  |
| 1698   | Layout 10 | `db965f6d1815`  |
| 1690   | Layout 10 | `db965f6d1815`  |
| 1685   | Layout 10 | `db965f6d1815`  |
| 1680   | Layout 9  | `db965f6d1815`  |
| 1674   | Layout 9  | `db965f6d1815`  |
| 1668   | Layout 9  | `db965f6d1815`  |
| 1659   | Layout 9  | `db965f6d1815`  |
| 1649   | Layout 9  | `db965f6d1815`  |
| 1642   | Layout 9  | `db965f6d1815`  |
| 1636   | Layout 9  | `db965f6d1815`  |
| 1628   | Layout 8  | `db965f6d1815`  |
| 1622   | Layout 8  | `db965f6d1815`  |
| 1614   | Layout 8  | `db965f6d1815`  |
| 1608   | Layout 8  | `db965f6d1815`  |
| 1602   | Layout 8  | `db965f6d1815`  |
| 1598   | Layout 8  | `db965f6d1815`  |
| 1594   | Layout 8  | `db965f6d1815`  |
| 1590   | Layout 8  | `db965f6d1815`  |
| 1587   | Layout 8  | `db965f6d1815`  |
| 1584   | Layout 8  | `db965f6d1815`  |
| 1579   | Layout 8  | `db965f6d1815`  |
| 1572   | Layout 8  | `db965f6d1815`  |
| 1565   | Layout 8  | `db965f6d1815`  |
| 1559   | Layout 8  | `db965f6d1815`  |
| 1554   | Layout 8  | `db965f6d1815`  |
| 1547   | Layout 7  | `db965f6d1815`  |
| 1537   | Layout 7  | `db965f6d1815`  |
| 1529   | Layout 7  | `db965f6d1815`  |
| 1524   | Layout 7  | `db965f6d1815`  |
| 1519   | Layout 7  | `db965f6d1815`  |
| 1509   | Layout 7  | `db965f6d1815`  |
| 1506   | Layout 7  | `db965f6d1815`  |
| 1504   | Layout 7  | `db965f6d1815`  |
| 1500   | Layout 7  | `db965f6d1815`  |
| 1493   | Layout 7  | `db965f6d1815`  |
| 1489   | Layout 7  | `db965f6d1815`  |
| 1485   | Layout 7  | `db965f6d1815`  |
| 1481   | Layout 7  | `db965f6d1815`  |
| 1474   | Layout 7  | `db965f6d1815`  |
| 1466   | Layout 6  | `db965f6d1815`  |
| 1462   | Layout 6  | `db965f6d1815`  |
| 1459   | Layout 6  | `db965f6d1815`  |
| 1453   | Layout 6  | `db965f6d1815`  |
| 1450   | Layout 5  | `db965f6d1815`  |
| 1445   | Layout 5  | `db965f6d1815`  |
| 1439   | Layout 5  | `db965f6d1815`  |
| 1433   | Layout 5  | `db965f6d1815`  |
| 1430   | Layout 5  | `db965f6d1815`  |
| 1426   | Layout 5  | `db965f6d1815`  |
| 1421   | Layout 5  | `db965f6d1815`  |
| 1417   | Layout 4  | `db965f6d1815`  |
| 1416   | Layout 4  | `db965f6d1815`  |
| 1409   | Layout 4  | `db965f6d1815`  |
| 1405   | Layout 4  | `db965f6d1815`  |
| 1401   | Layout 3  | `db965f6d1815`  |
| 1396   | Layout 2  | `db965f6d1815`  |
| 1391   | Layout 2  | `db965f6d1815`  |
| 1390   | Layout 2  | `db965f6d1815`  |
| 1386   | Layout 1  | `db965f6d1815`  |
| 1381   | Layout 1  | `db965f6d1815`  |
| 1379   | No file   | `db965f6d1815`  |
| 1372   | No file   | `db965f6d1815`  |
| 1366   | No file   | `db965f6d1815`  |
| 1364   | No file   | `db965f6d1815`  |
| 1363   | No file   | `db965f6d1815`  |
| 1360   | No file   | `db965f6d1815`  |
| 1358   | No file   | `db965f6d1815`  |
| 1355   | No file   | `db965f6d1815`  |
| 1351   | No file   | `db965f6d1815`  |
| 1348   | No file   | `db965f6d1815`  |
| 1346   | No file   | `db965f6d1815`  |
| 1341   | No file   | `db965f6d1815`  |
| 1340   | No file   | `db965f6d1815`  |
| 1338   | No file   | `db965f6d1815`  |
| 1335   | No file   | `db965f6d1815`  |
| 1333   | No file   | `db965f6d1815`  |
| 1329   | No file   | `db965f6d1815`  |
| 1327   | No file   | `db965f6d1815`  |
| 1324   | No file   | `db965f6d1815`  |
| 1321   | No file   | `db965f6d1815`  |
| 1319   | No file   | `db965f6d1815`  |
| 1318   | No file   | `db965f6d1815`  |
| 1316   | No file   | `db965f6d1815`  |
| 1313   | No file   | `db965f6d1815`  |
| 1311   | No file   | `db965f6d1815`  |
| 1309   | No file   | `db965f6d1815`  |
| 1304   | No file   | `db965f6d1815`  |
| 1292   | No file   | `db965f6d1815`  |
| 1286   | No file   | `db965f6d1815`  |
| 1280   | No file   | `db965f6d1815`  |
| 1276   | No file   | `db965f6d1815`  |
| 1267   | No file   | `db965f6d1815`  |
| 1261   | No file   | `db965f6d1815`  |
| 1256   | No file   | `db965f6d1815`  |
| 1250   | No file   | `db965f6d1815`  |
| 1246   | No file   | `db965f6d1815`  |
| 1239   | No file   | `db965f6d1815`  |
| 1230   | No file   | `db965f6d1815`  |
| 1226   | No file   | `db965f6d1815`  |
| 1220   | No file   | `db965f6d1815`  |
| 1217   | No file   | `db965f6d1815`  |
| 1211   | No file   | `db965f6d1815`  |
| 1210   | No file   | `db965f6d1815`  |
| 1208   | No file   | `db965f6d1815`  |
| 1203   | No file   | `db965f6d1815`  |
| 1197   | No file   | `db965f6d1815`  |
| 1194   | No file   | `db965f6d1815`  |
| 1192   | No file   | `db965f6d1815`  |
| 1187   | No file   | `db965f6d1815`  |
| 1183   | No file   | `db965f6d1815`  |
| 1177   | No file   | `db965f6d1815`  |
| 1173   | No file   | `db965f6d1815`  |
| 1167   | No file   | `db965f6d1815`  |
| 1164   | No file   | `db965f6d1815`  |
| 1156   | No file   | `db965f6d1815`  |
| 1149   | No file   | `db965f6d1815`  |
| 1144   | No file   | `db965f6d1815`  |
| 1137   | No file   | `db965f6d1815`  |
| 1132   | No file   | `db965f6d1815`  |
| 1127   | No file   | `db965f6d1815`  |
| 1122   | No file   | `db965f6d1815`  |
| 1118   | No file   | `db965f6d1815`  |
| 1114   | No file   | `db965f6d1815`  |
| 1109   | No file   | `db965f6d1815`  |
| 1102   | No file   | `db965f6d1815`  |
| 1096   | No file   | `db965f6d1815`  |
| 1088   | No file   | `db965f6d1815`  |
| 1081   | No file   | `db965f6d1815`  |
| 1076   | No file   | `db965f6d1815`  |
| 1069   | No file   | `db965f6d1815`  |
| 1064   | No file   | `db965f6d1815`  |
| 1058   | No file   | `db965f6d1815`  |
| 1051   | No file   | `db965f6d1815`  |
| 1044   | No file   | `db965f6d1815`  |
| 1036   | No file   | `db965f6d1815`  |
| 1026   | No file   | `db965f6d1815`  |
| 1016   | No file   | `db965f6d1815`  |
| 1009   | No file   | `db965f6d1815`  |
| 1005   | No file   | `db965f6d1815`  |
| 1000   | No file   | `db965f6d1815`  |
| 998    | No file   | `db965f6d1815`  |
| 990    | No file   | `db965f6d1815`  |
| 979    | No file   | `db965f6d1815`  |
| 972    | No file   | `db965f6d1815`  |
| 963    | No file   | `db965f6d1815`  |
| 955    | No file   | `db965f6d1815`  |
| 946    | No file   | `db965f6d1815`  |
| 938    | No file   | `db965f6d1815`  |
| 927    | No file   | `db965f6d1815`  |
| 911    | No file   | `db965f6d1815`  |
| 904    | No file   | `db965f6d1815`  |
| 899    | No file   | `db965f6d1815`  |
| 894    | No file   | `db965f6d1815`  |
| 885    | No file   | `db965f6d1815`  |
| 879    | No file   | `db965f6d1815`  |
| 872    | No file   | `db965f6d1815`  |
| 864    | No file   | `db965f6d1815`  |
| 855    | No file   | `db965f6d1815`  |
| 853    | No file   | `db965f6d1815`  |
| 845    | No file   | `db965f6d1815`  |
| 837    | No file   | `db965f6d1815`  |
| 829    | No file   | `db965f6d1815`  |
| 822    | No file   | `db965f6d1815`  |
| 814    | No file   | `db965f6d1815`  |
| 805    | No file   | `db965f6d1815`  |
| 794    | No file   | `db965f6d1815`  |
| 787    | No file   | `db965f6d1815`  |
| 780    | No file   | `db965f6d1815`  |
| 771    | No file   | `db965f6d1815`  |
| 760    | No file   | `db965f6d1815`  |
| 748    | No file   | `db965f6d1815`  |
| 741    | No file   | `db965f6d1815`  |
| 736    | No file   | `db965f6d1815`  |
| 731    | No file   | `db965f6d1815`  |
| 723    | No file   | `db965f6d1815`  |
| 711    | No file   | `db965f6d1815`  |
| 707    | No file   | `db965f6d1815`  |
| 697    | No file   | `db965f6d1815`  |
| 689    | No file   | `db965f6d1815`  |
| 683    | No file   | `db965f6d1815`  |
| 678    | No file   | `db965f6d1815`  |
| 670    | No file   | `db965f6d1815`  |
| 661    | No file   | `db965f6d1815`  |
| 656    | No file   | `db965f6d1815`  |
| 652    | No file   | `db965f6d1815`  |
| 643    | No file   | `db965f6d1815`  |
| 637    | No file   | `db965f6d1815`  |
| 630    | No file   | `db965f6d1815`  |
| 627    | No file   | `db965f6d1815`  |
| 621    | No file   | `db965f6d1815`  |
| 617    | No file   | `db965f6d1815`  |
| 615    | No file   | `db965f6d1815`  |
| 606    | No file   | `db965f6d1815`  |
| 599    | No file   | `db965f6d1815`  |
| 592    | No file   | `db965f6d1815`  |
| 586    | No file   | `db965f6d1815`  |
| 577    | No file   | `db965f6d1815`  |
| 569    | No file   | `db965f6d1815`  |
| 561    | No file   | `db965f6d1815`  |
| 554    | No file   | `db965f6d1815`  |
| 542    | No file   | `db965f6d1815`  |
| 532    | No file   | `db965f6d1815`  |
| 531    | No file   | `db965f6d1815`  |
| 526    | No file   | `db965f6d1815`  |
| 521    | No file   | `db965f6d1815`  |
| 517    | No file   | `db965f6d1815`  |
| 510    | No file   | `db965f6d1815`  |
| 508    | No file   | `db965f6d1815`  |
| 504    | No file   | `db965f6d1815`  |
| 497    | No file   | `db965f6d1815`  |
| 491    | No file   | `db965f6d1815`  |
| 485    | No file   | `db965f6d1815`  |
| 478    | No file   | `db965f6d1815`  |
| 472    | No file   | `db965f6d1815`  |
| 466    | No file   | `db965f6d1815`  |
| 457    | No file   | `db965f6d1815`  |
| 452    | No file   | `db965f6d1815`  |
| 449    | No file   | `db965f6d1815`  |
| 435    | No file   | `db965f6d1815`  |

<!-- versions:end -->

## Companion Files

| File | Required | Role |
| ---- | -------- | ---- |
| `languagedata_en.loc` | Optional | Item names of `reward_items` (type 0) |

All multi-byte values are little-endian.

## Layout 11

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | `PABR` |
| `+0x04` | u32 | mode_option_count | `3` on client 1784 |
| `+0x08` | Mode Option[mode_option_count] | mode_options | See Mode Option |
| `mode_options+0x00` | u32 | point_group_count | `4` on client 1784 |
| `mode_options+0x04` | Point Group[point_group_count] | point_groups | See Point Group |
| `point_groups+0x00` | u32 | check_group_count | `2` on client 1784 |
| `point_groups+0x04` | Check Group[check_group_count] | check_groups | See Check Group |
| `check_groups+0x00` | u32 | tier_count | `27` on client 1784 |
| `check_groups+0x04` | Tier[tier_count] | tiers | See Tier |
| `tiers+0x00` | String Table | string_table | See String Table |
| `string_table+0x00` | u32 | table_start | Offset of `string_count` |
| `string_table+0x04` | u32 | zero | `0` |

### Mode Option (133 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | Together with `instance_type` the instance field key, as in [`instancefieldcommon.bss`](instancefieldcommon_bss.md) |
| `+0x02` | u16 | instance_type | `6` or `1` on client 1784 |
| `+0x04` | u32[12] | tier_params | Sheet columns `TierParam1` to `TierParam12` |
| `+0x34` | u32[19] | session_params | Sheet columns `SessionParam1` to `SessionParam19` |
| `+0x80` | u8 | rival_tier_gap_cannot_promotion | `8` on type 1, `0` on type 6 (client 1784) |
| `+0x81` | u32 | tournament_kill_point | `10` on type 1, `0` on type 6 (client 1784) |

### Point Group (variable: 4 bytes + rows)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | row_count | Number of `rows` |
| `+0x04` | Tier Point[row_count] | rows | One instance field key per group. See Tier Point |

### Tier Point (variable: 41 bytes + reward items)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32 | ranking | Placement in the match. Every group starts with an all-zero row for `0` |
| `+0x08` | i32 | tier_point | Points the placement gives, below 0 for the lower places |
| `+0x0C` | i32 | session_point | |
| `+0x10` | i64 | reward_silver | `60` on type 6 mode 0 ranking 1, `0` on every other row (client 1784) |
| `+0x18` | u8 | unknown_18 | See [unknown_18](#unknown_18) |
| `+0x19` | u32 | reward_item_count | `0` on every row (client 1784) |
| `+0x1D` | Reward Item[reward_item_count] | reward_items | See Reward Item |
| `reward_items+0x00` | i32 | tournament_win_point | |
| `reward_items+0x04` | i32 | restore_bonus_point | |
| `reward_items+0x08` | i32 | champion_point | |

### Reward Item (12 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | item_key | |
| `+0x04` | i64 | item_count | |

### Check Group (variable: 4 bytes + rows)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | row_count | Number of `rows` |
| `+0x04` | Tier Check[row_count] | rows | One instance field key per group. See Tier Check |

### Tier Check (21 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u8 | tier | `tier` of a Tier row |
| `+0x05` | u32 | mission_key | `0` on every row (client 1784) |
| `+0x09` | i32 | add_tier_point | Below 0 for the high tiers |
| `+0x0D` | i32 | rival_win_point | |
| `+0x11` | i32 | rival_direct_kill_point | |

### Tier (51 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | tier | `0` to `26`, the row key |
| `+0x01` | u32 | unknown_01 | See [unknown_01](#unknown_01) |
| `+0x05` | i64 | rank_point | Rises with `tier` |
| `+0x0D` | u16 | profile_frame_index | `0` on every row (client 1784) |
| `+0x0F` | u32 | tier_name_ref | Index into `strings`: the Korean tier name |
| `+0x13` | u32 | tier_icon_path_ref | Index into `strings` |
| `+0x17` | u32 | tier_bg_path_ref | Index into `strings` |
| `+0x1B` | u32 | tier_effect_path_ref | Index into `strings` |
| `+0x1F` | u32 | tier_effect_bg_path_ref | Index into `strings` |
| `+0x23` | u32 | upgrade_tier_effect_path_ref | Index into `strings` |
| `+0x27` | u32 | upgrade_tier_effect_bg_path_ref | Index into `strings` |
| `+0x2B` | u32 | small_icon_ref | Index into `strings`. The sheet spells it `SamllIcon` |
| `+0x2F` | u32 | mid_icon_ref | Index into `strings` |

### String Table (variable: 4 bytes + strings)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | string_count | `135` on client 1784, `0` from client 2122 on |
| `+0x04` | pstr[string_count] | strings | Tier names and texture paths |

## Layout 10

A tier has no `profile_frame_index`.

### Tier (49 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | tier | |
| `+0x01` | u32 | unknown_01 | |
| `+0x05` | i64 | rank_point | |
| `+0x0D` | u32 | tier_name_ref | |
| `+0x11` | u32 | tier_icon_path_ref | |
| `+0x15` | u32 | tier_bg_path_ref | |
| `+0x19` | u32 | tier_effect_path_ref | |
| `+0x1D` | u32 | tier_effect_bg_path_ref | |
| `+0x21` | u32 | upgrade_tier_effect_path_ref | |
| `+0x25` | u32 | upgrade_tier_effect_bg_path_ref | |
| `+0x29` | u32 | small_icon_ref | |
| `+0x2D` | u32 | mid_icon_ref | |

## Layout 9

11 tier and 18 session parameters.

### Mode Option (125 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32[11] | tier_params | |
| `+0x30` | u32[18] | session_params | |
| `+0x78` | u8 | rival_tier_gap_cannot_promotion | |
| `+0x79` | u32 | tournament_kill_point | |

## Layout 8

9 tier parameters.

### Mode Option (117 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32[9] | tier_params | |
| `+0x28` | u32[18] | session_params | |
| `+0x70` | u8 | rival_tier_gap_cannot_promotion | |
| `+0x71` | u32 | tournament_kill_point | |

## Layout 7

5 tier parameters.

### Mode Option (101 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32[5] | tier_params | |
| `+0x18` | u32[18] | session_params | |
| `+0x60` | u8 | rival_tier_gap_cannot_promotion | |
| `+0x61` | u32 | tournament_kill_point | |

## Layout 6

A tier point row has no `champion_point`.

### Tier Point (variable: 37 bytes + reward items)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32 | ranking | |
| `+0x08` | i32 | tier_point | |
| `+0x0C` | i32 | session_point | |
| `+0x10` | i64 | reward_silver | |
| `+0x18` | u8 | unknown_18 | |
| `+0x19` | u32 | reward_item_count | |
| `+0x1D` | Reward Item[reward_item_count] | reward_items | |
| `reward_items+0x00` | i32 | tournament_win_point | |
| `reward_items+0x04` | i32 | restore_bonus_point | |

## Layout 5

2 tier and 17 session parameters.

### Mode Option (85 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32[2] | tier_params | |
| `+0x0C` | u32[17] | session_params | |
| `+0x50` | u8 | rival_tier_gap_cannot_promotion | |
| `+0x51` | u32 | tournament_kill_point | |

## Layout 4

13 session parameters, no `tournament_kill_point`, and a tier point row
ends after its reward items.

### Mode Option (65 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32[2] | tier_params | |
| `+0x0C` | u32[13] | session_params | |
| `+0x40` | u8 | rival_tier_gap_cannot_promotion | |

### Tier Point (variable: 29 bytes + reward items)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32 | ranking | |
| `+0x08` | i32 | tier_point | |
| `+0x0C` | i32 | session_point | |
| `+0x10` | i64 | reward_silver | |
| `+0x18` | u8 | unknown_18 | |
| `+0x19` | u32 | reward_item_count | |
| `+0x1D` | Reward Item[reward_item_count] | reward_items | |

## Layout 3

No `rival_tier_gap_cannot_promotion`, no `rival_direct_kill_point`, and a
tier has neither a name nor a middle icon.

### Mode Option (64 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32[2] | tier_params | |
| `+0x0C` | u32[13] | session_params | |

### Tier Check (17 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u8 | tier | |
| `+0x05` | u32 | mission_key | |
| `+0x09` | i32 | add_tier_point | |
| `+0x0D` | i32 | rival_win_point | |

### Tier (41 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | tier | |
| `+0x01` | u32 | unknown_01 | |
| `+0x05` | i64 | rank_point | |
| `+0x0D` | u32 | tier_icon_path_ref | |
| `+0x11` | u32 | tier_bg_path_ref | |
| `+0x15` | u32 | tier_effect_path_ref | |
| `+0x19` | u32 | tier_effect_bg_path_ref | |
| `+0x1D` | u32 | upgrade_tier_effect_path_ref | |
| `+0x21` | u32 | upgrade_tier_effect_bg_path_ref | |
| `+0x25` | u32 | small_icon_ref | |

## Layout 2

No `rival_win_point`.

### Tier Check (13 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u8 | tier | |
| `+0x05` | u32 | mission_key | |
| `+0x09` | i32 | add_tier_point | |

## Layout 1

The file has no lists, not even their counts.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | `PABR` |
| `+0x04` | String Table | string_table | Empty |
| `string_table+0x00` | u32 | table_start | Offset of `string_count` |
| `string_table+0x04` | u32 | zero | `0` |

## Field Names

The names are the columns of four sheets of the version 1784 server
datasheets. The table counts the rows whose every value equals the file of
client 1784.

| List | Sheet | Equal rows |
| ---- | ----- | ---------- |
| Mode Option | `SHA_RankModeOption_Table` | 3 of 3 |
| Tier Point | `SHA_TierPoint_Table` | 96 of 96 |
| Tier Check | `SHA_RankTierCheck_Table` | 54 of 54 |
| Tier | `SHA_RankTierData_Table` | 27 of 27 |

The four Tier Point rows the sheet lacks are the all-zero `ranking` 0 rows,
one per group. The game code of client 1784 adds them when it builds the
file.

## Notes

- Nothing in the file names its layout. The handler tries the layout of the
  loaded client first and takes the first whose tiers end where the string
  table starts.
- The handler shows the four lists as one table, with the list name in the
  first column. `mission_key`, `profile_frame_index` and the background and
  effect paths are on the records only.
- The sheet columns `TeamPointRate1` to `TeamPointRate5`,
  `RankApplyGameCount`, `RankPointEnteringLowestRoom`,
  `RankPointEnteringLowestRoomConstant` and `SessionLevelTierGuarantee` are
  not in the file.

## Open Questions

### unknown_18

`1` on type 6 mode 0 ranking 1 and `0` on the other 99 rows (client 1784).
The sheet has no column for it.

### unknown_01

`0` on every tier of client 1784. The sheet has no column for it.
