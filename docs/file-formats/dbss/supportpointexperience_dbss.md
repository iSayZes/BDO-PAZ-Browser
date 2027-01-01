# `supportpointexperience.dbss` Format

## Purpose

Support point EXP per territory: the EXP that takes a territory from one
support point to the next, over ten levels. The name comes from the 2016
client PDB, whose struct `gc::SupportPointExperienceStaticStatus` holds the
table. Client 2575 is the last one with the file.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records              | Row bytes |
| ------ | -------------- | ----------------------------------- | ----- | -------------------- | --------- |
| 6      | 1346 and later | `supportpointexperience.dbss`       | 1,518 | 120 Level, 12 Record | 10        |
| 6      | 1346 and later | `supportpointexperienceoffset.dbss` | 124   | 12 Offset Row        | 10        |
| 5      | 1276 to 1341   | `supportpointexperience.dbss`       | 1,124 | 90 Level, 9 Record   | 10        |
| 5      | 1276 to 1341   | `supportpointexperienceoffset.dbss` | 94    | 9 Offset Row         | 10        |
| 4      | 1250 to 1267   | `supportpointexperience.dbss`       | 1,088 | 90 Level, 9 Record   | 10        |
| 4      | 1250 to 1267   | `supportpointexperienceoffset.dbss` | 94    | 9 Offset Row         | 10        |
| 3      | 805 to 1246    | `supportpointexperience.bss`        | 1,131 | 90 Level, 9 Record   | 10        |
| 2      | 741 to 794     | `supportpointexperience.bss`        | 1,126 | 80 Level, 8 Record   | 10        |
| 1      | 435 to 736     | `supportpointexperience.bss`        | 1,446 | 80 Level, 8 Record   | 14        |

| Layout | File                                | Known            | Unknown     |
| ------ | ----------------------------------- | ---------------- | ----------- |
| 6      | `supportpointexperience.dbss`       | 1,470 B (96.8%)  | 48 B (3.2%) |
| 6      | `supportpointexperienceoffset.dbss` | 124 B (100.0%)   | 0 B (0.0%)  |
| 5      | `supportpointexperience.dbss`       | 1,088 B (96.8%)  | 36 B (3.2%) |
| 5      | `supportpointexperienceoffset.dbss` | 94 B (100.0%)    | 0 B (0.0%)  |
| 4      | `supportpointexperience.dbss`       | 1,088 B (100.0%) | 0 B (0.0%)  |
| 4      | `supportpointexperienceoffset.dbss` | 94 B (100.0%)    | 0 B (0.0%)  |
| 3      | `supportpointexperience.bss`        | 1,131 B (100.0%) | 0 B (0.0%)  |
| 2      | `supportpointexperience.bss`        | 1,126 B (100.0%) | 0 B (0.0%)  |
| 1      | `supportpointexperience.bss`        | 1,446 B (100.0%) | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `ca915d9bd7c5`  |
| 3561   | No file  | `ca915d9bd7c5`  |
| 3537   | No file  | `ca915d9bd7c5`  |
| 3483   | No file  | `ca915d9bd7c5`  |
| 3482   | No file  | `ca915d9bd7c5`  |
| 3474   | No file  | `ca915d9bd7c5`  |
| 3473   | No file  | `ca915d9bd7c5`  |
| 3464   | No file  | `ca915d9bd7c5`  |
| 3458   | No file  | `ca915d9bd7c5`  |
| 3454   | No file  | `ca915d9bd7c5`  |
| 3444   | No file  | `ca915d9bd7c5`  |
| 3435   | No file  | `ca915d9bd7c5`  |
| 3426   | No file  | `ca915d9bd7c5`  |
| 3418   | No file  | `ca915d9bd7c5`  |
| 3412   | No file  | `ca915d9bd7c5`  |
| 3402   | No file  | `ca915d9bd7c5`  |
| 3396   | No file  | `ca915d9bd7c5`  |
| 3387   | No file  | `ca915d9bd7c5`  |
| 3381   | No file  | `ca915d9bd7c5`  |
| 3373   | No file  | `ca915d9bd7c5`  |
| 3364   | No file  | `ca915d9bd7c5`  |
| 3356   | No file  | `ca915d9bd7c5`  |
| 3349   | No file  | `ca915d9bd7c5`  |
| 3342   | No file  | `ca915d9bd7c5`  |
| 3335   | No file  | `ca915d9bd7c5`  |
| 3326   | No file  | `ca915d9bd7c5`  |
| 3321   | No file  | `ca915d9bd7c5`  |
| 3314   | No file  | `ca915d9bd7c5`  |
| 3303   | No file  | `ca915d9bd7c5`  |
| 3302   | No file  | `ca915d9bd7c5`  |
| 3293   | No file  | `ca915d9bd7c5`  |
| 3283   | No file  | `ca915d9bd7c5`  |
| 3275   | No file  | `ca915d9bd7c5`  |
| 3267   | No file  | `ca915d9bd7c5`  |
| 3258   | No file  | `ca915d9bd7c5`  |
| 3251   | No file  | `ca915d9bd7c5`  |
| 3242   | No file  | `ca915d9bd7c5`  |
| 3235   | No file  | `ca915d9bd7c5`  |
| 3229   | No file  | `ca915d9bd7c5`  |
| 3212   | No file  | `ca915d9bd7c5`  |
| 3203   | No file  | `ca915d9bd7c5`  |
| 3193   | No file  | `ca915d9bd7c5`  |
| 3186   | No file  | `ca915d9bd7c5`  |
| 3177   | No file  | `ca915d9bd7c5`  |
| 3169   | No file  | `ca915d9bd7c5`  |
| 3158   | No file  | `ca915d9bd7c5`  |
| 3151   | No file  | `ca915d9bd7c5`  |
| 3144   | No file  | `ca915d9bd7c5`  |
| 3133   | No file  | `ca915d9bd7c5`  |
| 3125   | No file  | `ca915d9bd7c5`  |
| 3118   | No file  | `ca915d9bd7c5`  |
| 3111   | No file  | `ca915d9bd7c5`  |
| 3103   | No file  | `ca915d9bd7c5`  |
| 3095   | No file  | `ca915d9bd7c5`  |
| 3086   | No file  | `ca915d9bd7c5`  |
| 3072   | No file  | `ca915d9bd7c5`  |
| 3062   | No file  | `ca915d9bd7c5`  |
| 3052   | No file  | `ca915d9bd7c5`  |
| 3045   | No file  | `ca915d9bd7c5`  |
| 3037   | No file  | `ca915d9bd7c5`  |
| 3030   | No file  | `ca915d9bd7c5`  |
| 3021   | No file  | `ca915d9bd7c5`  |
| 3012   | No file  | `ca915d9bd7c5`  |
| 3002   | No file  | `ca915d9bd7c5`  |
| 2995   | No file  | `ca915d9bd7c5`  |
| 2987   | No file  | `ca915d9bd7c5`  |
| 2978   | No file  | `ca915d9bd7c5`  |
| 2970   | No file  | `ca915d9bd7c5`  |
| 2959   | No file  | `ca915d9bd7c5`  |
| 2951   | No file  | `ca915d9bd7c5`  |
| 2942   | No file  | `ca915d9bd7c5`  |
| 2935   | No file  | `ca915d9bd7c5`  |
| 2932   | No file  | `ca915d9bd7c5`  |
| 2923   | No file  | `ca915d9bd7c5`  |
| 2919   | No file  | `ca915d9bd7c5`  |
| 2907   | No file  | `ca915d9bd7c5`  |
| 2900   | No file  | `ca915d9bd7c5`  |
| 2891   | No file  | `ca915d9bd7c5`  |
| 2882   | No file  | `ca915d9bd7c5`  |
| 2872   | No file  | `ca915d9bd7c5`  |
| 2863   | No file  | `ca915d9bd7c5`  |
| 2855   | No file  | `ca915d9bd7c5`  |
| 2849   | No file  | `ca915d9bd7c5`  |
| 2844   | No file  | `ca915d9bd7c5`  |
| 2834   | No file  | `ca915d9bd7c5`  |
| 2825   | No file  | `ca915d9bd7c5`  |
| 2819   | No file  | `ca915d9bd7c5`  |
| 2811   | No file  | `ca915d9bd7c5`  |
| 2803   | No file  | `ca915d9bd7c5`  |
| 2794   | No file  | `ca915d9bd7c5`  |
| 2783   | No file  | `ca915d9bd7c5`  |
| 2774   | No file  | `ca915d9bd7c5`  |
| 2765   | No file  | `ca915d9bd7c5`  |
| 2756   | No file  | `ca915d9bd7c5`  |
| 2750   | No file  | `ca915d9bd7c5`  |
| 2743   | No file  | `ca915d9bd7c5`  |
| 2736   | No file  | `ca915d9bd7c5`  |
| 2726   | No file  | `ca915d9bd7c5`  |
| 2717   | No file  | `ca915d9bd7c5`  |
| 2709   | No file  | `ca915d9bd7c5`  |
| 2703   | No file  | `ca915d9bd7c5`  |
| 2695   | No file  | `ca915d9bd7c5`  |
| 2684   | No file  | `ca915d9bd7c5`  |
| 2672   | No file  | `ca915d9bd7c5`  |
| 2665   | No file  | `ca915d9bd7c5`  |
| 2657   | No file  | `ca915d9bd7c5`  |
| 2649   | No file  | `ca915d9bd7c5`  |
| 2644   | No file  | `ca915d9bd7c5`  |
| 2637   | No file  | `ca915d9bd7c5`  |
| 2629   | No file  | `ca915d9bd7c5`  |
| 2619   | No file  | `ca915d9bd7c5`  |
| 2612   | No file  | `ca915d9bd7c5`  |
| 2606   | No file  | `ca915d9bd7c5`  |
| 2602   | No file  | `ca915d9bd7c5`  |
| 2601   | No file  | `ca915d9bd7c5`  |
| 2592   | No file  | `ca915d9bd7c5`  |
| 2583   | No file  | `ca915d9bd7c5`  |
| 2575   | Layout 6 | `ca915d9bd7c5`  |
| 2567   | Layout 6 | `ca915d9bd7c5`  |
| 2560   | Layout 6 | `ca915d9bd7c5`  |
| 2553   | Layout 6 | `ca915d9bd7c5`  |
| 2545   | Layout 6 | `ca915d9bd7c5`  |
| 2538   | Layout 6 | `ca915d9bd7c5`  |
| 2529   | Layout 6 | `ca915d9bd7c5`  |
| 2519   | Layout 6 | `ca915d9bd7c5`  |
| 2513   | Layout 6 | `ca915d9bd7c5`  |
| 2510   | Layout 6 | `ca915d9bd7c5`  |
| 2507   | Layout 6 | `ca915d9bd7c5`  |
| 2503   | Layout 6 | `ca915d9bd7c5`  |
| 2498   | Layout 6 | `ca915d9bd7c5`  |
| 2492   | Layout 6 | `ca915d9bd7c5`  |
| 2487   | Layout 6 | `ca915d9bd7c5`  |
| 2480   | Layout 6 | `ca915d9bd7c5`  |
| 2474   | Layout 6 | `ca915d9bd7c5`  |
| 2468   | Layout 6 | `ca915d9bd7c5`  |
| 2460   | Layout 6 | `ca915d9bd7c5`  |
| 2453   | Layout 6 | `ca915d9bd7c5`  |
| 2444   | Layout 6 | `ca915d9bd7c5`  |
| 2438   | Layout 6 | `ca915d9bd7c5`  |
| 2434   | Layout 6 | `ca915d9bd7c5`  |
| 2429   | Layout 6 | `ca915d9bd7c5`  |
| 2421   | Layout 6 | `ca915d9bd7c5`  |
| 2414   | Layout 6 | `ca915d9bd7c5`  |
| 2407   | Layout 6 | `ca915d9bd7c5`  |
| 2401   | Layout 6 | `ca915d9bd7c5`  |
| 2397   | Layout 6 | `ca915d9bd7c5`  |
| 2393   | Layout 6 | `ca915d9bd7c5`  |
| 2384   | Layout 6 | `ca915d9bd7c5`  |
| 2378   | Layout 6 | `ca915d9bd7c5`  |
| 2372   | Layout 6 | `ca915d9bd7c5`  |
| 2358   | Layout 6 | `ca915d9bd7c5`  |
| 2352   | Layout 6 | `ca915d9bd7c5`  |
| 2347   | Layout 6 | `ca915d9bd7c5`  |
| 2343   | Layout 6 | `ca915d9bd7c5`  |
| 2335   | Layout 6 | `ca915d9bd7c5`  |
| 2327   | Layout 6 | `ca915d9bd7c5`  |
| 2324   | Layout 6 | `ca915d9bd7c5`  |
| 2319   | Layout 6 | `ca915d9bd7c5`  |
| 2313   | Layout 6 | `ca915d9bd7c5`  |
| 2308   | Layout 6 | `ca915d9bd7c5`  |
| 2302   | Layout 6 | `ca915d9bd7c5`  |
| 2295   | Layout 6 | `ca915d9bd7c5`  |
| 2290   | Layout 6 | `ca915d9bd7c5`  |
| 2284   | Layout 6 | `ca915d9bd7c5`  |
| 2276   | Layout 6 | `ca915d9bd7c5`  |
| 2269   | Layout 6 | `ca915d9bd7c5`  |
| 2259   | Layout 6 | `ca915d9bd7c5`  |
| 2250   | Layout 6 | `ca915d9bd7c5`  |
| 2243   | Layout 6 | `ca915d9bd7c5`  |
| 2235   | Layout 6 | `ca915d9bd7c5`  |
| 2229   | Layout 6 | `ca915d9bd7c5`  |
| 2224   | Layout 6 | `ca915d9bd7c5`  |
| 2218   | Layout 6 | `ca915d9bd7c5`  |
| 2215   | Layout 6 | `ca915d9bd7c5`  |
| 2207   | Layout 6 | `ca915d9bd7c5`  |
| 2203   | Layout 6 | `ca915d9bd7c5`  |
| 2196   | Layout 6 | `ca915d9bd7c5`  |
| 2192   | Layout 6 | `ca915d9bd7c5`  |
| 2189   | Layout 6 | `ca915d9bd7c5`  |
| 2183   | Layout 6 | `ca915d9bd7c5`  |
| 2179   | Layout 6 | `ca915d9bd7c5`  |
| 2171   | Layout 6 | `ca915d9bd7c5`  |
| 2163   | Layout 6 | `ca915d9bd7c5`  |
| 2156   | Layout 6 | `ca915d9bd7c5`  |
| 2151   | Layout 6 | `ca915d9bd7c5`  |
| 2147   | Layout 6 | `ca915d9bd7c5`  |
| 2142   | Layout 6 | `ca915d9bd7c5`  |
| 2138   | Layout 6 | `ca915d9bd7c5`  |
| 2134   | Layout 6 | `ca915d9bd7c5`  |
| 2130   | Layout 6 | `ca915d9bd7c5`  |
| 2122   | Layout 6 | `ca915d9bd7c5`  |
| 2107   | Layout 6 | `ca915d9bd7c5`  |
| 2098   | Layout 6 | `ca915d9bd7c5`  |
| 2089   | Layout 6 | `ca915d9bd7c5`  |
| 2081   | Layout 6 | `ca915d9bd7c5`  |
| 2073   | Layout 6 | `ca915d9bd7c5`  |
| 2067   | Layout 6 | `ca915d9bd7c5`  |
| 2063   | Layout 6 | `ca915d9bd7c5`  |
| 2059   | Layout 6 | `ca915d9bd7c5`  |
| 2052   | Layout 6 | `ca915d9bd7c5`  |
| 2044   | Layout 6 | `ca915d9bd7c5`  |
| 2039   | Layout 6 | `ca915d9bd7c5`  |
| 2032   | Layout 6 | `ca915d9bd7c5`  |
| 2025   | Layout 6 | `ca915d9bd7c5`  |
| 2011   | Layout 6 | `ca915d9bd7c5`  |
| 2005   | Layout 6 | `ca915d9bd7c5`  |
| 2000   | Layout 6 | `ca915d9bd7c5`  |
| 1996   | Layout 6 | `ca915d9bd7c5`  |
| 1991   | Layout 6 | `ca915d9bd7c5`  |
| 1985   | Layout 6 | `ca915d9bd7c5`  |
| 1980   | Layout 6 | `ca915d9bd7c5`  |
| 1969   | Layout 6 | `ca915d9bd7c5`  |
| 1964   | Layout 6 | `ca915d9bd7c5`  |
| 1958   | Layout 6 | `ca915d9bd7c5`  |
| 1950   | Layout 6 | `ca915d9bd7c5`  |
| 1945   | Layout 6 | `ca915d9bd7c5`  |
| 1937   | Layout 6 | `ca915d9bd7c5`  |
| 1933   | Layout 6 | `ca915d9bd7c5`  |
| 1927   | Layout 6 | `ca915d9bd7c5`  |
| 1921   | Layout 6 | `ca915d9bd7c5`  |
| 1914   | Layout 6 | `ca915d9bd7c5`  |
| 1908   | Layout 6 | `ca915d9bd7c5`  |
| 1897   | Layout 6 | `ca915d9bd7c5`  |
| 1892   | Layout 6 | `ca915d9bd7c5`  |
| 1886   | Layout 6 | `ca915d9bd7c5`  |
| 1881   | Layout 6 | `ca915d9bd7c5`  |
| 1871   | Layout 6 | `ca915d9bd7c5`  |
| 1866   | Layout 6 | `ca915d9bd7c5`  |
| 1862   | Layout 6 | `ca915d9bd7c5`  |
| 1854   | Layout 6 | `ca915d9bd7c5`  |
| 1846   | Layout 6 | `ca915d9bd7c5`  |
| 1838   | Layout 6 | `ca915d9bd7c5`  |
| 1832   | Layout 6 | `ca915d9bd7c5`  |
| 1826   | Layout 6 | `ca915d9bd7c5`  |
| 1822   | Layout 6 | `ca915d9bd7c5`  |
| 1818   | Layout 6 | `ca915d9bd7c5`  |
| 1804   | Layout 6 | `ca915d9bd7c5`  |
| 1794   | Layout 6 | `ca915d9bd7c5`  |
| 1790   | Layout 6 | `ca915d9bd7c5`  |
| 1784   | Layout 6 | `ca915d9bd7c5`  |
| 1774   | Layout 6 | `ca915d9bd7c5`  |
| 1771   | Layout 6 | `ca915d9bd7c5`  |
| 1762   | Layout 6 | `ca915d9bd7c5`  |
| 1759   | Layout 6 | `ca915d9bd7c5`  |
| 1754   | Layout 6 | `ca915d9bd7c5`  |
| 1749   | Layout 6 | `ca915d9bd7c5`  |
| 1743   | Layout 6 | `ca915d9bd7c5`  |
| 1737   | Layout 6 | `ca915d9bd7c5`  |
| 1731   | Layout 6 | `ca915d9bd7c5`  |
| 1725   | Layout 6 | `ca915d9bd7c5`  |
| 1717   | Layout 6 | `ca915d9bd7c5`  |
| 1710   | Layout 6 | `ca915d9bd7c5`  |
| 1704   | Layout 6 | `ca915d9bd7c5`  |
| 1698   | Layout 6 | `ca915d9bd7c5`  |
| 1690   | Layout 6 | `ca915d9bd7c5`  |
| 1685   | Layout 6 | `ca915d9bd7c5`  |
| 1680   | Layout 6 | `ca915d9bd7c5`  |
| 1674   | Layout 6 | `ca915d9bd7c5`  |
| 1668   | Layout 6 | `ca915d9bd7c5`  |
| 1659   | Layout 6 | `ca915d9bd7c5`  |
| 1649   | Layout 6 | `ca915d9bd7c5`  |
| 1642   | Layout 6 | `ca915d9bd7c5`  |
| 1636   | Layout 6 | `ca915d9bd7c5`  |
| 1628   | Layout 6 | `ca915d9bd7c5`  |
| 1622   | Layout 6 | `ca915d9bd7c5`  |
| 1614   | Layout 6 | `ca915d9bd7c5`  |
| 1608   | Layout 6 | `ca915d9bd7c5`  |
| 1602   | Layout 6 | `ca915d9bd7c5`  |
| 1598   | Layout 6 | `ca915d9bd7c5`  |
| 1594   | Layout 6 | `ca915d9bd7c5`  |
| 1590   | Layout 6 | `ca915d9bd7c5`  |
| 1587   | Layout 6 | `ca915d9bd7c5`  |
| 1584   | Layout 6 | `ca915d9bd7c5`  |
| 1579   | Layout 6 | `ca915d9bd7c5`  |
| 1572   | Layout 6 | `ca915d9bd7c5`  |
| 1565   | Layout 6 | `ca915d9bd7c5`  |
| 1559   | Layout 6 | `ca915d9bd7c5`  |
| 1554   | Layout 6 | `ca915d9bd7c5`  |
| 1547   | Layout 6 | `ca915d9bd7c5`  |
| 1537   | Layout 6 | `ca915d9bd7c5`  |
| 1529   | Layout 6 | `ca915d9bd7c5`  |
| 1524   | Layout 6 | `ca915d9bd7c5`  |
| 1519   | Layout 6 | `ca915d9bd7c5`  |
| 1509   | Layout 6 | `ca915d9bd7c5`  |
| 1506   | Layout 6 | `ca915d9bd7c5`  |
| 1504   | Layout 6 | `ca915d9bd7c5`  |
| 1500   | Layout 6 | `ca915d9bd7c5`  |
| 1493   | Layout 6 | `ca915d9bd7c5`  |
| 1489   | Layout 6 | `ca915d9bd7c5`  |
| 1485   | Layout 6 | `ca915d9bd7c5`  |
| 1481   | Layout 6 | `ca915d9bd7c5`  |
| 1474   | Layout 6 | `ca915d9bd7c5`  |
| 1466   | Layout 6 | `ca915d9bd7c5`  |
| 1462   | Layout 6 | `ca915d9bd7c5`  |
| 1459   | Layout 6 | `ca915d9bd7c5`  |
| 1453   | Layout 6 | `ca915d9bd7c5`  |
| 1450   | Layout 6 | `ca915d9bd7c5`  |
| 1445   | Layout 6 | `ca915d9bd7c5`  |
| 1439   | Layout 6 | `ca915d9bd7c5`  |
| 1433   | Layout 6 | `ca915d9bd7c5`  |
| 1430   | Layout 6 | `ca915d9bd7c5`  |
| 1426   | Layout 6 | `ca915d9bd7c5`  |
| 1421   | Layout 6 | `ca915d9bd7c5`  |
| 1417   | Layout 6 | `ca915d9bd7c5`  |
| 1416   | Layout 6 | `ca915d9bd7c5`  |
| 1409   | Layout 6 | `ca915d9bd7c5`  |
| 1405   | Layout 6 | `ca915d9bd7c5`  |
| 1401   | Layout 6 | `ca915d9bd7c5`  |
| 1396   | Layout 6 | `ca915d9bd7c5`  |
| 1391   | Layout 6 | `ca915d9bd7c5`  |
| 1390   | Layout 6 | `ca915d9bd7c5`  |
| 1386   | Layout 6 | `ca915d9bd7c5`  |
| 1381   | Layout 6 | `ca915d9bd7c5`  |
| 1379   | Layout 6 | `ca915d9bd7c5`  |
| 1372   | Layout 6 | `ca915d9bd7c5`  |
| 1366   | Layout 6 | `ca915d9bd7c5`  |
| 1364   | Layout 6 | `ca915d9bd7c5`  |
| 1363   | Layout 6 | `ca915d9bd7c5`  |
| 1360   | Layout 6 | `ca915d9bd7c5`  |
| 1358   | Layout 6 | `ca915d9bd7c5`  |
| 1355   | Layout 6 | `ca915d9bd7c5`  |
| 1351   | Layout 6 | `ca915d9bd7c5`  |
| 1348   | Layout 6 | `ca915d9bd7c5`  |
| 1346   | Layout 6 | `ca915d9bd7c5`  |
| 1341   | Layout 5 | `ca915d9bd7c5`  |
| 1340   | Layout 5 | `ca915d9bd7c5`  |
| 1338   | Layout 5 | `ca915d9bd7c5`  |
| 1335   | Layout 5 | `ca915d9bd7c5`  |
| 1333   | Layout 5 | `ca915d9bd7c5`  |
| 1329   | Layout 5 | `ca915d9bd7c5`  |
| 1327   | Layout 5 | `ca915d9bd7c5`  |
| 1324   | Layout 5 | `ca915d9bd7c5`  |
| 1321   | Layout 5 | `ca915d9bd7c5`  |
| 1319   | Layout 5 | `ca915d9bd7c5`  |
| 1318   | Layout 5 | `ca915d9bd7c5`  |
| 1316   | Layout 5 | `ca915d9bd7c5`  |
| 1313   | Layout 5 | `ca915d9bd7c5`  |
| 1311   | Layout 5 | `ca915d9bd7c5`  |
| 1309   | Layout 5 | `ca915d9bd7c5`  |
| 1304   | Layout 5 | `ca915d9bd7c5`  |
| 1292   | Layout 5 | `ca915d9bd7c5`  |
| 1286   | Layout 5 | `ca915d9bd7c5`  |
| 1280   | Layout 5 | `ca915d9bd7c5`  |
| 1276   | Layout 5 | `ca915d9bd7c5`  |
| 1267   | Layout 4 | `ca915d9bd7c5`  |
| 1261   | Layout 4 | `ca915d9bd7c5`  |
| 1256   | Layout 4 | `ca915d9bd7c5`  |
| 1250   | Layout 4 | `ca915d9bd7c5`  |
| 1246   | Layout 3 | `ca915d9bd7c5`  |
| 1239   | Layout 3 | `ca915d9bd7c5`  |
| 1230   | Layout 3 | `ca915d9bd7c5`  |
| 1226   | Layout 3 | `ca915d9bd7c5`  |
| 1220   | Layout 3 | `ca915d9bd7c5`  |
| 1217   | Layout 3 | `ca915d9bd7c5`  |
| 1211   | Layout 3 | `ca915d9bd7c5`  |
| 1210   | Layout 3 | `ca915d9bd7c5`  |
| 1208   | Layout 3 | `ca915d9bd7c5`  |
| 1203   | Layout 3 | `ca915d9bd7c5`  |
| 1197   | Layout 3 | `ca915d9bd7c5`  |
| 1194   | Layout 3 | `ca915d9bd7c5`  |
| 1192   | Layout 3 | `ca915d9bd7c5`  |
| 1187   | Layout 3 | `ca915d9bd7c5`  |
| 1183   | Layout 3 | `ca915d9bd7c5`  |
| 1177   | Layout 3 | `ca915d9bd7c5`  |
| 1173   | Layout 3 | `ca915d9bd7c5`  |
| 1167   | Layout 3 | `ca915d9bd7c5`  |
| 1164   | Layout 3 | `ca915d9bd7c5`  |
| 1156   | Layout 3 | `ca915d9bd7c5`  |
| 1149   | Layout 3 | `ca915d9bd7c5`  |
| 1144   | Layout 3 | `ca915d9bd7c5`  |
| 1137   | Layout 3 | `ca915d9bd7c5`  |
| 1132   | Layout 3 | `ca915d9bd7c5`  |
| 1127   | Layout 3 | `ca915d9bd7c5`  |
| 1122   | Layout 3 | `ca915d9bd7c5`  |
| 1118   | Layout 3 | `ca915d9bd7c5`  |
| 1114   | Layout 3 | `ca915d9bd7c5`  |
| 1109   | Layout 3 | `ca915d9bd7c5`  |
| 1102   | Layout 3 | `ca915d9bd7c5`  |
| 1096   | Layout 3 | `ca915d9bd7c5`  |
| 1088   | Layout 3 | `ca915d9bd7c5`  |
| 1081   | Layout 3 | `ca915d9bd7c5`  |
| 1076   | Layout 3 | `ca915d9bd7c5`  |
| 1069   | Layout 3 | `ca915d9bd7c5`  |
| 1064   | Layout 3 | `ca915d9bd7c5`  |
| 1058   | Layout 3 | `ca915d9bd7c5`  |
| 1051   | Layout 3 | `ca915d9bd7c5`  |
| 1044   | Layout 3 | `ca915d9bd7c5`  |
| 1036   | Layout 3 | `ca915d9bd7c5`  |
| 1026   | Layout 3 | `ca915d9bd7c5`  |
| 1016   | Layout 3 | `ca915d9bd7c5`  |
| 1009   | Layout 3 | `ca915d9bd7c5`  |
| 1005   | Layout 3 | `ca915d9bd7c5`  |
| 1000   | Layout 3 | `ca915d9bd7c5`  |
| 998    | Layout 3 | `ca915d9bd7c5`  |
| 990    | Layout 3 | `ca915d9bd7c5`  |
| 979    | Layout 3 | `ca915d9bd7c5`  |
| 972    | Layout 3 | `ca915d9bd7c5`  |
| 963    | Layout 3 | `ca915d9bd7c5`  |
| 955    | Layout 3 | `ca915d9bd7c5`  |
| 946    | Layout 3 | `ca915d9bd7c5`  |
| 938    | Layout 3 | `ca915d9bd7c5`  |
| 927    | Layout 3 | `ca915d9bd7c5`  |
| 911    | Layout 3 | `ca915d9bd7c5`  |
| 904    | Layout 3 | `ca915d9bd7c5`  |
| 899    | Layout 3 | `ca915d9bd7c5`  |
| 894    | Layout 3 | `ca915d9bd7c5`  |
| 885    | Layout 3 | `ca915d9bd7c5`  |
| 879    | Layout 3 | `ca915d9bd7c5`  |
| 872    | Layout 3 | `ca915d9bd7c5`  |
| 864    | Layout 3 | `ca915d9bd7c5`  |
| 855    | Layout 3 | `ca915d9bd7c5`  |
| 853    | Layout 3 | `ca915d9bd7c5`  |
| 845    | Layout 3 | `ca915d9bd7c5`  |
| 837    | Layout 3 | `ca915d9bd7c5`  |
| 829    | Layout 3 | `ca915d9bd7c5`  |
| 822    | Layout 3 | `ca915d9bd7c5`  |
| 814    | Layout 3 | `ca915d9bd7c5`  |
| 805    | Layout 3 | `ca915d9bd7c5`  |
| 794    | Layout 2 | `ca915d9bd7c5`  |
| 787    | Layout 2 | `ca915d9bd7c5`  |
| 780    | Layout 2 | `ca915d9bd7c5`  |
| 771    | Layout 2 | `ca915d9bd7c5`  |
| 760    | Layout 2 | `ca915d9bd7c5`  |
| 748    | Layout 2 | `ca915d9bd7c5`  |
| 741    | Layout 2 | `ca915d9bd7c5`  |
| 736    | Layout 1 | `ca915d9bd7c5`  |
| 731    | Layout 1 | `ca915d9bd7c5`  |
| 723    | Layout 1 | `ca915d9bd7c5`  |
| 711    | Layout 1 | `ca915d9bd7c5`  |
| 707    | Layout 1 | `ca915d9bd7c5`  |
| 697    | Layout 1 | `ca915d9bd7c5`  |
| 689    | Layout 1 | `ca915d9bd7c5`  |
| 683    | Layout 1 | `ca915d9bd7c5`  |
| 678    | Layout 1 | `ca915d9bd7c5`  |
| 670    | Layout 1 | `ca915d9bd7c5`  |
| 661    | Layout 1 | `ca915d9bd7c5`  |
| 656    | Layout 1 | `ca915d9bd7c5`  |
| 652    | Layout 1 | `ca915d9bd7c5`  |
| 643    | Layout 1 | `ca915d9bd7c5`  |
| 637    | Layout 1 | `ca915d9bd7c5`  |
| 630    | Layout 1 | `ca915d9bd7c5`  |
| 627    | Layout 1 | `ca915d9bd7c5`  |
| 621    | Layout 1 | `ca915d9bd7c5`  |
| 617    | Layout 1 | `ca915d9bd7c5`  |
| 615    | Layout 1 | `ca915d9bd7c5`  |
| 606    | Layout 1 | `ca915d9bd7c5`  |
| 599    | Layout 1 | `ca915d9bd7c5`  |
| 592    | Layout 1 | `ca915d9bd7c5`  |
| 586    | Layout 1 | `ca915d9bd7c5`  |
| 577    | Layout 1 | `ca915d9bd7c5`  |
| 569    | Layout 1 | `ca915d9bd7c5`  |
| 561    | Layout 1 | `ca915d9bd7c5`  |
| 554    | Layout 1 | `ca915d9bd7c5`  |
| 542    | Layout 1 | `ca915d9bd7c5`  |
| 532    | Layout 1 | `ca915d9bd7c5`  |
| 531    | Layout 1 | `ca915d9bd7c5`  |
| 526    | Layout 1 | `ca915d9bd7c5`  |
| 521    | Layout 1 | `ca915d9bd7c5`  |
| 517    | Layout 1 | `ca915d9bd7c5`  |
| 510    | Layout 1 | `ca915d9bd7c5`  |
| 508    | Layout 1 | `ca915d9bd7c5`  |
| 504    | Layout 1 | `ca915d9bd7c5`  |
| 497    | Layout 1 | `ca915d9bd7c5`  |
| 491    | Layout 1 | `ca915d9bd7c5`  |
| 485    | Layout 1 | `ca915d9bd7c5`  |
| 478    | Layout 1 | `ca915d9bd7c5`  |
| 472    | Layout 1 | `ca915d9bd7c5`  |
| 466    | Layout 1 | `ca915d9bd7c5`  |
| 457    | Layout 1 | `ca915d9bd7c5`  |
| 452    | Layout 1 | `ca915d9bd7c5`  |
| 449    | Layout 1 | `ca915d9bd7c5`  |
| 435    | Layout 1 | `ca915d9bd7c5`  |

<!-- versions:end -->

## Companion Files

| File                                | Required | Role                                                  |
| ----------------------------------- | -------- | ----------------------------------------------------- |
| `supportpointexperienceoffset.dbss` | Optional | `territory_key -> (offset, size)` of each record      |
| `languagedata_en.loc`               | Optional | Territory name, LOC type 14 `str_id1 = territory_key` |

All multi-byte values are little-endian.

## Layout 6

### File Layout

| Offset  | Type                 | Field        | Notes             |
| ------- | -------------------- | ------------ | ----------------- |
| `+0x00` | u32                  | record_count | Number of records |
| `+0x04` | Record[record_count] | records      | See Record        |

### Record (variable: 116 bytes + name)

| Offset                | Type      | Field             | Notes                                                          |
| --------------------- | --------- | ----------------- | -------------------------------------------------------------- |
| `+0x00`               | u16       | territory_key     | `TerritoryKey` in the sheet                                    |
| `+0x02`               | u16       | territory_key_dup | Equal to `territory_key` on every record                       |
| `+0x04`               | str16     | territory_name    | Korean, or English or Chinese in the NA files of older clients |
| `territory_name+0x00` | Level[10] | levels            | See Level                                                      |
| `territory_name+0x64` | u32       | unknown_end       | `0` on every record                                            |

### Level (10 bytes)

| Offset  | Type | Field          | Notes                                                        |
| ------- | ---- | -------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | support_points | `_supportPoint` in the 2016 client PDB                       |
| `+0x02` | i64  | exp            | EXP for the next point, `_requireExp` in the 2016 client PDB |

### `supportpointexperienceoffset.dbss`

| Offset  | Type                  | Field     | Notes                       |
| ------- | --------------------- | --------- | --------------------------- |
| `+0x00` | u32                   | row_count | Equal to the `record_count` |
| `+0x04` | Offset Row[row_count] | rows      | See Offset Row              |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                      |
| ------- | ---- | ------------- | ------------------------------------------ |
| `+0x00` | u16  | territory_key |                                            |
| `+0x02` | u32  | offset        | Where the record's last copy of the key is |
| `+0x06` | u32  | size          | Size from there to the end of the record   |

## Layout 5

The record has its key once.

### Record (variable: 114 bytes + name)

| Offset                | Type      | Field          | Notes |
| --------------------- | --------- | -------------- | ----- |
| `+0x00`               | u16       | territory_key  |       |
| `+0x02`               | str16     | territory_name |       |
| `territory_name+0x00` | Level[10] | levels         |       |
| `territory_name+0x64` | u32       | unknown_end    |       |

## Layout 4

The record ends at its levels.

### Record (variable: 110 bytes + name)

| Offset                | Type      | Field          | Notes |
| --------------------- | --------- | -------------- | ----- |
| `+0x00`               | u16       | territory_key  |       |
| `+0x02`               | str16     | territory_name |       |
| `territory_name+0x00` | Level[10] | levels         |       |

## Layout 3

The table is a `.bss` with a string table, and there is no offset file.

### `supportpointexperience.bss`

| Offset              | Type                 | Field              | Notes                         |
| ------------------- | -------------------- | ------------------ | ----------------------------- |
| `+0x00`             | char[4]              | magic              | `PABR` (ASCII)                |
| `+0x04`             | u32                  | record_count       | Number of records             |
| `+0x08`             | Record[record_count] | records            | See Record                    |
| `records+0x00`      | String Table         | string_table       | The territory names           |
| `string_table+0x00` | u32                  | string_table_start | File offset of `string_table` |
| `string_table+0x04` | u32                  | zero               | Always `0`                    |

### Record (108 bytes)

| Offset  | Type      | Field             | Notes                                    |
| ------- | --------- | ----------------- | ---------------------------------------- |
| `+0x00` | u16       | territory_key     |                                          |
| `+0x02` | u16       | territory_key_dup |                                          |
| `+0x04` | u32       | string_index      | String table index of the territory name |
| `+0x08` | Level[10] | levels            |                                          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes           |
| ------- | ------------------ | ------------ | --------------- |
| `+0x00` | u32                | string_count | Number of names |
| `+0x04` | pstr[string_count] | strings      | Territory names |

## Layout 2

The `.bss` has no `PABR` magic and the name inline.

### `supportpointexperience.bss`

| Offset  | Type                 | Field        | Notes             |
| ------- | -------------------- | ------------ | ----------------- |
| `+0x00` | u32                  | record_count | Number of records |
| `+0x04` | Record[record_count] | records      | See Record        |

### Record (variable: 112 bytes + name)

| Offset                | Type      | Field             | Notes |
| --------------------- | --------- | ----------------- | ----- |
| `+0x00`               | u16       | territory_key     |       |
| `+0x02`               | u16       | territory_key_dup |       |
| `+0x04`               | str16     | territory_name    |       |
| `territory_name+0x00` | Level[10] | levels            |       |

## Layout 1

Each level names an item.

### Level (14 bytes)

| Offset  | Type | Field          | Notes                                                                                                                                                              |
| ------- | ---- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `+0x00` | u16  | support_points |                                                                                                                                                                    |
| `+0x02` | i64  | exp            |                                                                                                                                                                    |
| `+0x0A` | u32  | item_key       | `_itemKey` in the 2016 client PDB. On client 435 `0` on level 1, `31`, `32` and `33` on levels 2 to 4 and `34` from level 5. `0` on every level from client 508 on |

### Record (variable: 152 bytes + name)

| Offset                | Type      | Field             | Notes |
| --------------------- | --------- | ----------------- | ----- |
| `+0x00`               | u16       | territory_key     |       |
| `+0x02`               | u16       | territory_key_dup |       |
| `+0x04`               | str16     | territory_name    |       |
| `territory_name+0x00` | Level[10] | levels            |       |

## Values

Every client has the same EXP: Balenos (key 0) needs 200, 1,000, 2,000, 6,000
and 20,000, every other territory 300, 1,500, 3,000, 9,000 and 30,000. Levels
6 to 10 hold `999999`. `support_points` counts up from 0 to 9.

## Notes

- The name and the ten levels of the ten territories of client 1784 equal the
  `SupportPointEXP_Table` sheet of the version 1784 server datasheets. The
  sheet's `BonusKey1` to `BonusKey10` are not in the file, and none of them
  holds a value.
- The members of the 2016 struct are `_supportPoint`, `_requireExp`,
  `_itemKey` and `_item` per level, and `_territoryKey` and `_territoryName`
  per record.
- LOC type 14 still names keys 0 to 11 on client 3537, long after the table
  left the client.

## Open Questions

### `unknown_end`

The u32 after the levels came with client 1276 and is `0` on every record of
every client. The sheet columns it could hold are the empty bonus keys.
