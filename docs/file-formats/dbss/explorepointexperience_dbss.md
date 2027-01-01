# `explorepointexperience.dbss` Format

## Purpose

Contribution EXP per territory: the EXP one more contribution point takes,
stepped by the contribution points already held. Only Balenos (key 0) has a
full curve. Client 2583 replaced the table with
[`explorepointexperiencenew.bss`](../bss/explorepointexperiencenew_bss.md),
which has no territories.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records              | Row bytes |
| ------ | -------------- | ----------------------------------- | ----- | -------------------- | --------- |
| 6      | 1346 and later | `explorepointexperience.dbss`       | 4,158 | 240 Level, 12 Record | 16        |
| 6      | 1346 and later | `explorepointexperienceoffset.dbss` | 124   | 12 Offset Row        | 10        |
| 5      | 1276 to 1341   | `explorepointexperience.dbss`       | 3,104 | 180 Level, 9 Record  | 16        |
| 5      | 1276 to 1341   | `explorepointexperienceoffset.dbss` | 94    | 9 Offset Row         | 10        |
| 4      | 1250 to 1267   | `explorepointexperience.dbss`       | 3,068 | 180 Level, 9 Record  | 16        |
| 4      | 1250 to 1267   | `explorepointexperienceoffset.dbss` | 94    | 9 Offset Row         | 10        |
| 3      | 805 to 1246    | `explorepointexperience.bss`        | 3,111 | 180 Level, 9 Record  | 16        |
| 2      | 478 to 794     | `explorepointexperience.bss`        | 2,898 | 160 Level, 8 Record  | 16        |
| 1      | 435 to 472     | `explorepointexperience.bss`        | 1,568 | 140 Level, 7 Record  | 10        |

| Layout | File                                | Known            | Unknown     |
| ------ | ----------------------------------- | ---------------- | ----------- |
| 6      | `explorepointexperience.dbss`       | 4,110 B (98.8%)  | 48 B (1.2%) |
| 6      | `explorepointexperienceoffset.dbss` | 124 B (100.0%)   | 0 B (0.0%)  |
| 5      | `explorepointexperience.dbss`       | 3,068 B (98.8%)  | 36 B (1.2%) |
| 5      | `explorepointexperienceoffset.dbss` | 94 B (100.0%)    | 0 B (0.0%)  |
| 4      | `explorepointexperience.dbss`       | 3,068 B (100.0%) | 0 B (0.0%)  |
| 4      | `explorepointexperienceoffset.dbss` | 94 B (100.0%)    | 0 B (0.0%)  |
| 3      | `explorepointexperience.bss`        | 3,111 B (100.0%) | 0 B (0.0%)  |
| 2      | `explorepointexperience.bss`        | 2,898 B (100.0%) | 0 B (0.0%)  |
| 1      | `explorepointexperience.bss`        | 1,568 B (100.0%) | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `d62ba4d46862`  |
| 3561   | No file  | `d62ba4d46862`  |
| 3537   | No file  | `d62ba4d46862`  |
| 3483   | No file  | `d62ba4d46862`  |
| 3482   | No file  | `d62ba4d46862`  |
| 3474   | No file  | `d62ba4d46862`  |
| 3473   | No file  | `d62ba4d46862`  |
| 3464   | No file  | `d62ba4d46862`  |
| 3458   | No file  | `d62ba4d46862`  |
| 3454   | No file  | `d62ba4d46862`  |
| 3444   | No file  | `d62ba4d46862`  |
| 3435   | No file  | `d62ba4d46862`  |
| 3426   | No file  | `d62ba4d46862`  |
| 3418   | No file  | `d62ba4d46862`  |
| 3412   | No file  | `d62ba4d46862`  |
| 3402   | No file  | `d62ba4d46862`  |
| 3396   | No file  | `d62ba4d46862`  |
| 3387   | No file  | `d62ba4d46862`  |
| 3381   | No file  | `d62ba4d46862`  |
| 3373   | No file  | `d62ba4d46862`  |
| 3364   | No file  | `d62ba4d46862`  |
| 3356   | No file  | `d62ba4d46862`  |
| 3349   | No file  | `d62ba4d46862`  |
| 3342   | No file  | `d62ba4d46862`  |
| 3335   | No file  | `d62ba4d46862`  |
| 3326   | No file  | `d62ba4d46862`  |
| 3321   | No file  | `d62ba4d46862`  |
| 3314   | No file  | `d62ba4d46862`  |
| 3303   | No file  | `d62ba4d46862`  |
| 3302   | No file  | `d62ba4d46862`  |
| 3293   | No file  | `d62ba4d46862`  |
| 3283   | No file  | `d62ba4d46862`  |
| 3275   | No file  | `d62ba4d46862`  |
| 3267   | No file  | `d62ba4d46862`  |
| 3258   | No file  | `d62ba4d46862`  |
| 3251   | No file  | `d62ba4d46862`  |
| 3242   | No file  | `d62ba4d46862`  |
| 3235   | No file  | `d62ba4d46862`  |
| 3229   | No file  | `d62ba4d46862`  |
| 3212   | No file  | `d62ba4d46862`  |
| 3203   | No file  | `d62ba4d46862`  |
| 3193   | No file  | `d62ba4d46862`  |
| 3186   | No file  | `d62ba4d46862`  |
| 3177   | No file  | `d62ba4d46862`  |
| 3169   | No file  | `d62ba4d46862`  |
| 3158   | No file  | `d62ba4d46862`  |
| 3151   | No file  | `d62ba4d46862`  |
| 3144   | No file  | `d62ba4d46862`  |
| 3133   | No file  | `d62ba4d46862`  |
| 3125   | No file  | `d62ba4d46862`  |
| 3118   | No file  | `d62ba4d46862`  |
| 3111   | No file  | `d62ba4d46862`  |
| 3103   | No file  | `d62ba4d46862`  |
| 3095   | No file  | `d62ba4d46862`  |
| 3086   | No file  | `d62ba4d46862`  |
| 3072   | No file  | `d62ba4d46862`  |
| 3062   | No file  | `d62ba4d46862`  |
| 3052   | No file  | `d62ba4d46862`  |
| 3045   | No file  | `d62ba4d46862`  |
| 3037   | No file  | `d62ba4d46862`  |
| 3030   | No file  | `d62ba4d46862`  |
| 3021   | No file  | `d62ba4d46862`  |
| 3012   | No file  | `d62ba4d46862`  |
| 3002   | No file  | `d62ba4d46862`  |
| 2995   | No file  | `d62ba4d46862`  |
| 2987   | No file  | `d62ba4d46862`  |
| 2978   | No file  | `d62ba4d46862`  |
| 2970   | No file  | `d62ba4d46862`  |
| 2959   | No file  | `d62ba4d46862`  |
| 2951   | No file  | `d62ba4d46862`  |
| 2942   | No file  | `d62ba4d46862`  |
| 2935   | No file  | `d62ba4d46862`  |
| 2932   | No file  | `d62ba4d46862`  |
| 2923   | No file  | `d62ba4d46862`  |
| 2919   | No file  | `d62ba4d46862`  |
| 2907   | No file  | `d62ba4d46862`  |
| 2900   | No file  | `d62ba4d46862`  |
| 2891   | No file  | `d62ba4d46862`  |
| 2882   | No file  | `d62ba4d46862`  |
| 2872   | No file  | `d62ba4d46862`  |
| 2863   | No file  | `d62ba4d46862`  |
| 2855   | No file  | `d62ba4d46862`  |
| 2849   | No file  | `d62ba4d46862`  |
| 2844   | No file  | `d62ba4d46862`  |
| 2834   | No file  | `d62ba4d46862`  |
| 2825   | No file  | `d62ba4d46862`  |
| 2819   | No file  | `d62ba4d46862`  |
| 2811   | No file  | `d62ba4d46862`  |
| 2803   | No file  | `d62ba4d46862`  |
| 2794   | No file  | `d62ba4d46862`  |
| 2783   | No file  | `d62ba4d46862`  |
| 2774   | No file  | `d62ba4d46862`  |
| 2765   | No file  | `d62ba4d46862`  |
| 2756   | No file  | `d62ba4d46862`  |
| 2750   | No file  | `d62ba4d46862`  |
| 2743   | No file  | `d62ba4d46862`  |
| 2736   | No file  | `d62ba4d46862`  |
| 2726   | No file  | `d62ba4d46862`  |
| 2717   | No file  | `d62ba4d46862`  |
| 2709   | No file  | `d62ba4d46862`  |
| 2703   | No file  | `d62ba4d46862`  |
| 2695   | No file  | `d62ba4d46862`  |
| 2684   | No file  | `d62ba4d46862`  |
| 2672   | No file  | `d62ba4d46862`  |
| 2665   | No file  | `d62ba4d46862`  |
| 2657   | No file  | `d62ba4d46862`  |
| 2649   | No file  | `d62ba4d46862`  |
| 2644   | No file  | `d62ba4d46862`  |
| 2637   | No file  | `d62ba4d46862`  |
| 2629   | No file  | `d62ba4d46862`  |
| 2619   | No file  | `d62ba4d46862`  |
| 2612   | No file  | `d62ba4d46862`  |
| 2606   | No file  | `d62ba4d46862`  |
| 2602   | No file  | `d62ba4d46862`  |
| 2601   | No file  | `d62ba4d46862`  |
| 2592   | No file  | `d62ba4d46862`  |
| 2583   | No file  | `d62ba4d46862`  |
| 2575   | Layout 6 | `d62ba4d46862`  |
| 2567   | Layout 6 | `d62ba4d46862`  |
| 2560   | Layout 6 | `d62ba4d46862`  |
| 2553   | Layout 6 | `d62ba4d46862`  |
| 2545   | Layout 6 | `d62ba4d46862`  |
| 2538   | Layout 6 | `d62ba4d46862`  |
| 2529   | Layout 6 | `d62ba4d46862`  |
| 2519   | Layout 6 | `d62ba4d46862`  |
| 2513   | Layout 6 | `d62ba4d46862`  |
| 2510   | Layout 6 | `d62ba4d46862`  |
| 2507   | Layout 6 | `d62ba4d46862`  |
| 2503   | Layout 6 | `d62ba4d46862`  |
| 2498   | Layout 6 | `d62ba4d46862`  |
| 2492   | Layout 6 | `d62ba4d46862`  |
| 2487   | Layout 6 | `d62ba4d46862`  |
| 2480   | Layout 6 | `d62ba4d46862`  |
| 2474   | Layout 6 | `d62ba4d46862`  |
| 2468   | Layout 6 | `d62ba4d46862`  |
| 2460   | Layout 6 | `d62ba4d46862`  |
| 2453   | Layout 6 | `d62ba4d46862`  |
| 2444   | Layout 6 | `d62ba4d46862`  |
| 2438   | Layout 6 | `d62ba4d46862`  |
| 2434   | Layout 6 | `d62ba4d46862`  |
| 2429   | Layout 6 | `d62ba4d46862`  |
| 2421   | Layout 6 | `d62ba4d46862`  |
| 2414   | Layout 6 | `d62ba4d46862`  |
| 2407   | Layout 6 | `d62ba4d46862`  |
| 2401   | Layout 6 | `d62ba4d46862`  |
| 2397   | Layout 6 | `d62ba4d46862`  |
| 2393   | Layout 6 | `d62ba4d46862`  |
| 2384   | Layout 6 | `d62ba4d46862`  |
| 2378   | Layout 6 | `d62ba4d46862`  |
| 2372   | Layout 6 | `d62ba4d46862`  |
| 2358   | Layout 6 | `d62ba4d46862`  |
| 2352   | Layout 6 | `d62ba4d46862`  |
| 2347   | Layout 6 | `d62ba4d46862`  |
| 2343   | Layout 6 | `d62ba4d46862`  |
| 2335   | Layout 6 | `d62ba4d46862`  |
| 2327   | Layout 6 | `d62ba4d46862`  |
| 2324   | Layout 6 | `d62ba4d46862`  |
| 2319   | Layout 6 | `d62ba4d46862`  |
| 2313   | Layout 6 | `d62ba4d46862`  |
| 2308   | Layout 6 | `d62ba4d46862`  |
| 2302   | Layout 6 | `d62ba4d46862`  |
| 2295   | Layout 6 | `d62ba4d46862`  |
| 2290   | Layout 6 | `d62ba4d46862`  |
| 2284   | Layout 6 | `d62ba4d46862`  |
| 2276   | Layout 6 | `d62ba4d46862`  |
| 2269   | Layout 6 | `d62ba4d46862`  |
| 2259   | Layout 6 | `d62ba4d46862`  |
| 2250   | Layout 6 | `d62ba4d46862`  |
| 2243   | Layout 6 | `d62ba4d46862`  |
| 2235   | Layout 6 | `d62ba4d46862`  |
| 2229   | Layout 6 | `d62ba4d46862`  |
| 2224   | Layout 6 | `d62ba4d46862`  |
| 2218   | Layout 6 | `d62ba4d46862`  |
| 2215   | Layout 6 | `d62ba4d46862`  |
| 2207   | Layout 6 | `d62ba4d46862`  |
| 2203   | Layout 6 | `d62ba4d46862`  |
| 2196   | Layout 6 | `d62ba4d46862`  |
| 2192   | Layout 6 | `d62ba4d46862`  |
| 2189   | Layout 6 | `d62ba4d46862`  |
| 2183   | Layout 6 | `d62ba4d46862`  |
| 2179   | Layout 6 | `d62ba4d46862`  |
| 2171   | Layout 6 | `d62ba4d46862`  |
| 2163   | Layout 6 | `d62ba4d46862`  |
| 2156   | Layout 6 | `d62ba4d46862`  |
| 2151   | Layout 6 | `d62ba4d46862`  |
| 2147   | Layout 6 | `d62ba4d46862`  |
| 2142   | Layout 6 | `d62ba4d46862`  |
| 2138   | Layout 6 | `d62ba4d46862`  |
| 2134   | Layout 6 | `d62ba4d46862`  |
| 2130   | Layout 6 | `d62ba4d46862`  |
| 2122   | Layout 6 | `d62ba4d46862`  |
| 2107   | Layout 6 | `d62ba4d46862`  |
| 2098   | Layout 6 | `d62ba4d46862`  |
| 2089   | Layout 6 | `d62ba4d46862`  |
| 2081   | Layout 6 | `d62ba4d46862`  |
| 2073   | Layout 6 | `d62ba4d46862`  |
| 2067   | Layout 6 | `d62ba4d46862`  |
| 2063   | Layout 6 | `d62ba4d46862`  |
| 2059   | Layout 6 | `d62ba4d46862`  |
| 2052   | Layout 6 | `d62ba4d46862`  |
| 2044   | Layout 6 | `d62ba4d46862`  |
| 2039   | Layout 6 | `d62ba4d46862`  |
| 2032   | Layout 6 | `d62ba4d46862`  |
| 2025   | Layout 6 | `d62ba4d46862`  |
| 2011   | Layout 6 | `d62ba4d46862`  |
| 2005   | Layout 6 | `d62ba4d46862`  |
| 2000   | Layout 6 | `d62ba4d46862`  |
| 1996   | Layout 6 | `d62ba4d46862`  |
| 1991   | Layout 6 | `d62ba4d46862`  |
| 1985   | Layout 6 | `d62ba4d46862`  |
| 1980   | Layout 6 | `d62ba4d46862`  |
| 1969   | Layout 6 | `d62ba4d46862`  |
| 1964   | Layout 6 | `d62ba4d46862`  |
| 1958   | Layout 6 | `d62ba4d46862`  |
| 1950   | Layout 6 | `d62ba4d46862`  |
| 1945   | Layout 6 | `d62ba4d46862`  |
| 1937   | Layout 6 | `d62ba4d46862`  |
| 1933   | Layout 6 | `d62ba4d46862`  |
| 1927   | Layout 6 | `d62ba4d46862`  |
| 1921   | Layout 6 | `d62ba4d46862`  |
| 1914   | Layout 6 | `d62ba4d46862`  |
| 1908   | Layout 6 | `d62ba4d46862`  |
| 1897   | Layout 6 | `d62ba4d46862`  |
| 1892   | Layout 6 | `d62ba4d46862`  |
| 1886   | Layout 6 | `d62ba4d46862`  |
| 1881   | Layout 6 | `d62ba4d46862`  |
| 1871   | Layout 6 | `d62ba4d46862`  |
| 1866   | Layout 6 | `d62ba4d46862`  |
| 1862   | Layout 6 | `d62ba4d46862`  |
| 1854   | Layout 6 | `d62ba4d46862`  |
| 1846   | Layout 6 | `d62ba4d46862`  |
| 1838   | Layout 6 | `d62ba4d46862`  |
| 1832   | Layout 6 | `d62ba4d46862`  |
| 1826   | Layout 6 | `d62ba4d46862`  |
| 1822   | Layout 6 | `d62ba4d46862`  |
| 1818   | Layout 6 | `d62ba4d46862`  |
| 1804   | Layout 6 | `d62ba4d46862`  |
| 1794   | Layout 6 | `d62ba4d46862`  |
| 1790   | Layout 6 | `d62ba4d46862`  |
| 1784   | Layout 6 | `d62ba4d46862`  |
| 1774   | Layout 6 | `d62ba4d46862`  |
| 1771   | Layout 6 | `d62ba4d46862`  |
| 1762   | Layout 6 | `d62ba4d46862`  |
| 1759   | Layout 6 | `d62ba4d46862`  |
| 1754   | Layout 6 | `d62ba4d46862`  |
| 1749   | Layout 6 | `d62ba4d46862`  |
| 1743   | Layout 6 | `d62ba4d46862`  |
| 1737   | Layout 6 | `d62ba4d46862`  |
| 1731   | Layout 6 | `d62ba4d46862`  |
| 1725   | Layout 6 | `d62ba4d46862`  |
| 1717   | Layout 6 | `d62ba4d46862`  |
| 1710   | Layout 6 | `d62ba4d46862`  |
| 1704   | Layout 6 | `d62ba4d46862`  |
| 1698   | Layout 6 | `d62ba4d46862`  |
| 1690   | Layout 6 | `d62ba4d46862`  |
| 1685   | Layout 6 | `d62ba4d46862`  |
| 1680   | Layout 6 | `d62ba4d46862`  |
| 1674   | Layout 6 | `d62ba4d46862`  |
| 1668   | Layout 6 | `d62ba4d46862`  |
| 1659   | Layout 6 | `d62ba4d46862`  |
| 1649   | Layout 6 | `d62ba4d46862`  |
| 1642   | Layout 6 | `d62ba4d46862`  |
| 1636   | Layout 6 | `d62ba4d46862`  |
| 1628   | Layout 6 | `d62ba4d46862`  |
| 1622   | Layout 6 | `d62ba4d46862`  |
| 1614   | Layout 6 | `d62ba4d46862`  |
| 1608   | Layout 6 | `d62ba4d46862`  |
| 1602   | Layout 6 | `d62ba4d46862`  |
| 1598   | Layout 6 | `d62ba4d46862`  |
| 1594   | Layout 6 | `d62ba4d46862`  |
| 1590   | Layout 6 | `d62ba4d46862`  |
| 1587   | Layout 6 | `d62ba4d46862`  |
| 1584   | Layout 6 | `d62ba4d46862`  |
| 1579   | Layout 6 | `d62ba4d46862`  |
| 1572   | Layout 6 | `d62ba4d46862`  |
| 1565   | Layout 6 | `d62ba4d46862`  |
| 1559   | Layout 6 | `d62ba4d46862`  |
| 1554   | Layout 6 | `d62ba4d46862`  |
| 1547   | Layout 6 | `d62ba4d46862`  |
| 1537   | Layout 6 | `d62ba4d46862`  |
| 1529   | Layout 6 | `d62ba4d46862`  |
| 1524   | Layout 6 | `d62ba4d46862`  |
| 1519   | Layout 6 | `d62ba4d46862`  |
| 1509   | Layout 6 | `d62ba4d46862`  |
| 1506   | Layout 6 | `d62ba4d46862`  |
| 1504   | Layout 6 | `d62ba4d46862`  |
| 1500   | Layout 6 | `d62ba4d46862`  |
| 1493   | Layout 6 | `d62ba4d46862`  |
| 1489   | Layout 6 | `d62ba4d46862`  |
| 1485   | Layout 6 | `d62ba4d46862`  |
| 1481   | Layout 6 | `d62ba4d46862`  |
| 1474   | Layout 6 | `d62ba4d46862`  |
| 1466   | Layout 6 | `d62ba4d46862`  |
| 1462   | Layout 6 | `d62ba4d46862`  |
| 1459   | Layout 6 | `d62ba4d46862`  |
| 1453   | Layout 6 | `d62ba4d46862`  |
| 1450   | Layout 6 | `d62ba4d46862`  |
| 1445   | Layout 6 | `d62ba4d46862`  |
| 1439   | Layout 6 | `d62ba4d46862`  |
| 1433   | Layout 6 | `d62ba4d46862`  |
| 1430   | Layout 6 | `d62ba4d46862`  |
| 1426   | Layout 6 | `d62ba4d46862`  |
| 1421   | Layout 6 | `d62ba4d46862`  |
| 1417   | Layout 6 | `d62ba4d46862`  |
| 1416   | Layout 6 | `d62ba4d46862`  |
| 1409   | Layout 6 | `d62ba4d46862`  |
| 1405   | Layout 6 | `d62ba4d46862`  |
| 1401   | Layout 6 | `d62ba4d46862`  |
| 1396   | Layout 6 | `d62ba4d46862`  |
| 1391   | Layout 6 | `d62ba4d46862`  |
| 1390   | Layout 6 | `d62ba4d46862`  |
| 1386   | Layout 6 | `d62ba4d46862`  |
| 1381   | Layout 6 | `d62ba4d46862`  |
| 1379   | Layout 6 | `d62ba4d46862`  |
| 1372   | Layout 6 | `d62ba4d46862`  |
| 1366   | Layout 6 | `d62ba4d46862`  |
| 1364   | Layout 6 | `d62ba4d46862`  |
| 1363   | Layout 6 | `d62ba4d46862`  |
| 1360   | Layout 6 | `d62ba4d46862`  |
| 1358   | Layout 6 | `d62ba4d46862`  |
| 1355   | Layout 6 | `d62ba4d46862`  |
| 1351   | Layout 6 | `d62ba4d46862`  |
| 1348   | Layout 6 | `d62ba4d46862`  |
| 1346   | Layout 6 | `d62ba4d46862`  |
| 1341   | Layout 5 | `d62ba4d46862`  |
| 1340   | Layout 5 | `d62ba4d46862`  |
| 1338   | Layout 5 | `d62ba4d46862`  |
| 1335   | Layout 5 | `d62ba4d46862`  |
| 1333   | Layout 5 | `d62ba4d46862`  |
| 1329   | Layout 5 | `d62ba4d46862`  |
| 1327   | Layout 5 | `d62ba4d46862`  |
| 1324   | Layout 5 | `d62ba4d46862`  |
| 1321   | Layout 5 | `d62ba4d46862`  |
| 1319   | Layout 5 | `d62ba4d46862`  |
| 1318   | Layout 5 | `d62ba4d46862`  |
| 1316   | Layout 5 | `d62ba4d46862`  |
| 1313   | Layout 5 | `d62ba4d46862`  |
| 1311   | Layout 5 | `d62ba4d46862`  |
| 1309   | Layout 5 | `d62ba4d46862`  |
| 1304   | Layout 5 | `d62ba4d46862`  |
| 1292   | Layout 5 | `d62ba4d46862`  |
| 1286   | Layout 5 | `d62ba4d46862`  |
| 1280   | Layout 5 | `d62ba4d46862`  |
| 1276   | Layout 5 | `d62ba4d46862`  |
| 1267   | Layout 4 | `d62ba4d46862`  |
| 1261   | Layout 4 | `d62ba4d46862`  |
| 1256   | Layout 4 | `d62ba4d46862`  |
| 1250   | Layout 4 | `d62ba4d46862`  |
| 1246   | Layout 3 | `d62ba4d46862`  |
| 1239   | Layout 3 | `d62ba4d46862`  |
| 1230   | Layout 3 | `d62ba4d46862`  |
| 1226   | Layout 3 | `d62ba4d46862`  |
| 1220   | Layout 3 | `d62ba4d46862`  |
| 1217   | Layout 3 | `d62ba4d46862`  |
| 1211   | Layout 3 | `d62ba4d46862`  |
| 1210   | Layout 3 | `d62ba4d46862`  |
| 1208   | Layout 3 | `d62ba4d46862`  |
| 1203   | Layout 3 | `d62ba4d46862`  |
| 1197   | Layout 3 | `d62ba4d46862`  |
| 1194   | Layout 3 | `d62ba4d46862`  |
| 1192   | Layout 3 | `d62ba4d46862`  |
| 1187   | Layout 3 | `d62ba4d46862`  |
| 1183   | Layout 3 | `d62ba4d46862`  |
| 1177   | Layout 3 | `d62ba4d46862`  |
| 1173   | Layout 3 | `d62ba4d46862`  |
| 1167   | Layout 3 | `d62ba4d46862`  |
| 1164   | Layout 3 | `d62ba4d46862`  |
| 1156   | Layout 3 | `d62ba4d46862`  |
| 1149   | Layout 3 | `d62ba4d46862`  |
| 1144   | Layout 3 | `d62ba4d46862`  |
| 1137   | Layout 3 | `d62ba4d46862`  |
| 1132   | Layout 3 | `d62ba4d46862`  |
| 1127   | Layout 3 | `d62ba4d46862`  |
| 1122   | Layout 3 | `d62ba4d46862`  |
| 1118   | Layout 3 | `d62ba4d46862`  |
| 1114   | Layout 3 | `d62ba4d46862`  |
| 1109   | Layout 3 | `d62ba4d46862`  |
| 1102   | Layout 3 | `d62ba4d46862`  |
| 1096   | Layout 3 | `d62ba4d46862`  |
| 1088   | Layout 3 | `d62ba4d46862`  |
| 1081   | Layout 3 | `d62ba4d46862`  |
| 1076   | Layout 3 | `d62ba4d46862`  |
| 1069   | Layout 3 | `d62ba4d46862`  |
| 1064   | Layout 3 | `d62ba4d46862`  |
| 1058   | Layout 3 | `d62ba4d46862`  |
| 1051   | Layout 3 | `d62ba4d46862`  |
| 1044   | Layout 3 | `d62ba4d46862`  |
| 1036   | Layout 3 | `d62ba4d46862`  |
| 1026   | Layout 3 | `d62ba4d46862`  |
| 1016   | Layout 3 | `d62ba4d46862`  |
| 1009   | Layout 3 | `d62ba4d46862`  |
| 1005   | Layout 3 | `d62ba4d46862`  |
| 1000   | Layout 3 | `d62ba4d46862`  |
| 998    | Layout 3 | `d62ba4d46862`  |
| 990    | Layout 3 | `d62ba4d46862`  |
| 979    | Layout 3 | `d62ba4d46862`  |
| 972    | Layout 3 | `d62ba4d46862`  |
| 963    | Layout 3 | `d62ba4d46862`  |
| 955    | Layout 3 | `d62ba4d46862`  |
| 946    | Layout 3 | `d62ba4d46862`  |
| 938    | Layout 3 | `d62ba4d46862`  |
| 927    | Layout 3 | `d62ba4d46862`  |
| 911    | Layout 3 | `d62ba4d46862`  |
| 904    | Layout 3 | `d62ba4d46862`  |
| 899    | Layout 3 | `d62ba4d46862`  |
| 894    | Layout 3 | `d62ba4d46862`  |
| 885    | Layout 3 | `d62ba4d46862`  |
| 879    | Layout 3 | `d62ba4d46862`  |
| 872    | Layout 3 | `d62ba4d46862`  |
| 864    | Layout 3 | `d62ba4d46862`  |
| 855    | Layout 3 | `d62ba4d46862`  |
| 853    | Layout 3 | `d62ba4d46862`  |
| 845    | Layout 3 | `d62ba4d46862`  |
| 837    | Layout 3 | `d62ba4d46862`  |
| 829    | Layout 3 | `d62ba4d46862`  |
| 822    | Layout 3 | `d62ba4d46862`  |
| 814    | Layout 3 | `d62ba4d46862`  |
| 805    | Layout 3 | `d62ba4d46862`  |
| 794    | Layout 2 | `d62ba4d46862`  |
| 787    | Layout 2 | `d62ba4d46862`  |
| 780    | Layout 2 | `d62ba4d46862`  |
| 771    | Layout 2 | `d62ba4d46862`  |
| 760    | Layout 2 | `d62ba4d46862`  |
| 748    | Layout 2 | `d62ba4d46862`  |
| 741    | Layout 2 | `d62ba4d46862`  |
| 736    | Layout 2 | `d62ba4d46862`  |
| 731    | Layout 2 | `d62ba4d46862`  |
| 723    | Layout 2 | `d62ba4d46862`  |
| 711    | Layout 2 | `d62ba4d46862`  |
| 707    | Layout 2 | `d62ba4d46862`  |
| 697    | Layout 2 | `d62ba4d46862`  |
| 689    | Layout 2 | `d62ba4d46862`  |
| 683    | Layout 2 | `d62ba4d46862`  |
| 678    | Layout 2 | `d62ba4d46862`  |
| 670    | Layout 2 | `d62ba4d46862`  |
| 661    | Layout 2 | `d62ba4d46862`  |
| 656    | Layout 2 | `d62ba4d46862`  |
| 652    | Layout 2 | `d62ba4d46862`  |
| 643    | Layout 2 | `d62ba4d46862`  |
| 637    | Layout 2 | `d62ba4d46862`  |
| 630    | Layout 2 | `d62ba4d46862`  |
| 627    | Layout 2 | `d62ba4d46862`  |
| 621    | Layout 2 | `d62ba4d46862`  |
| 617    | Layout 2 | `d62ba4d46862`  |
| 615    | Layout 2 | `d62ba4d46862`  |
| 606    | Layout 2 | `d62ba4d46862`  |
| 599    | Layout 2 | `d62ba4d46862`  |
| 592    | Layout 2 | `d62ba4d46862`  |
| 586    | Layout 2 | `d62ba4d46862`  |
| 577    | Layout 2 | `d62ba4d46862`  |
| 569    | Layout 2 | `d62ba4d46862`  |
| 561    | Layout 2 | `d62ba4d46862`  |
| 554    | Layout 2 | `d62ba4d46862`  |
| 542    | Layout 2 | `d62ba4d46862`  |
| 532    | Layout 2 | `d62ba4d46862`  |
| 531    | Layout 2 | `d62ba4d46862`  |
| 526    | Layout 2 | `d62ba4d46862`  |
| 521    | Layout 2 | `d62ba4d46862`  |
| 517    | Layout 2 | `d62ba4d46862`  |
| 510    | Layout 2 | `d62ba4d46862`  |
| 508    | Layout 2 | `d62ba4d46862`  |
| 504    | Layout 2 | `d62ba4d46862`  |
| 497    | Layout 2 | `d62ba4d46862`  |
| 491    | Layout 2 | `d62ba4d46862`  |
| 485    | Layout 2 | `d62ba4d46862`  |
| 478    | Layout 2 | `d62ba4d46862`  |
| 472    | Layout 1 | `d62ba4d46862`  |
| 466    | Layout 1 | `d62ba4d46862`  |
| 457    | Layout 1 | `d62ba4d46862`  |
| 452    | Layout 1 | `d62ba4d46862`  |
| 449    | Layout 1 | `d62ba4d46862`  |
| 435    | Layout 1 | `d62ba4d46862`  |

<!-- versions:end -->

## Companion Files

| File                                | Required | Role                                                 |
| ----------------------------------- | -------- | ---------------------------------------------------- |
| `explorepointexperienceoffset.dbss` | Optional | `territory_key -> (offset, size)` of each record     |
| `languagedata_en.loc`               | Optional | Territory name, LOC type 4 `str_id1 = territory_key` |

All multi-byte values are little-endian.

## Layout 6

### File Layout

| Offset  | Type                 | Field        | Notes             |
| ------- | -------------------- | ------------ | ----------------- |
| `+0x00` | u32                  | record_count | Number of records |
| `+0x04` | Record[record_count] | records      | See Record        |

### Record (variable: 336 bytes + name)

| Offset                 | Type      | Field             | Notes                                                          |
| ---------------------- | --------- | ----------------- | -------------------------------------------------------------- |
| `+0x00`                | u16       | territory_key     | `TerritoryKey` in the sheet                                    |
| `+0x02`                | u16       | territory_key_dup | Equal to `territory_key` on every record                       |
| `+0x04`                | str16     | territory_name    | Korean, or English or Chinese in the NA files of older clients |
| `territory_name+0x00`  | Level[20] | levels            | See Level                                                      |
| `territory_name+0x140` | u32       | unknown_end       | `0` on every record                                            |

### Level (16 bytes)

| Offset  | Type     | Field               | Notes                                                                                 |
| ------- | -------- | ------------------- | ------------------------------------------------------------------------------------- |
| `+0x00` | u16      | contribution_points | Points from which the level applies, `ExplorePoint1` to `ExplorePoint20` in the sheet |
| `+0x02` | bytes[6] | padding_02          | Aligns the i64 to 8 bytes. Uninitialised memory, not `0`                              |
| `+0x08` | i64      | exp                 | EXP for the next point, `RequireEXP1` to `RequireEXP20` in the sheet                  |

### `explorepointexperienceoffset.dbss`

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

### Record (variable: 334 bytes + name)

| Offset                 | Type      | Field          | Notes |
| ---------------------- | --------- | -------------- | ----- |
| `+0x00`                | u16       | territory_key  |       |
| `+0x02`                | str16     | territory_name |       |
| `territory_name+0x00`  | Level[20] | levels         |       |
| `territory_name+0x140` | u32       | unknown_end    |       |

## Layout 4

The record ends at its levels.

### Record (variable: 330 bytes + name)

| Offset                | Type      | Field          | Notes |
| --------------------- | --------- | -------------- | ----- |
| `+0x00`               | u16       | territory_key  |       |
| `+0x02`               | str16     | territory_name |       |
| `territory_name+0x00` | Level[20] | levels         |       |

## Layout 3

The table is a `.bss` with a string table, and there is no offset file.

### `explorepointexperience.bss`

| Offset              | Type                 | Field              | Notes                         |
| ------------------- | -------------------- | ------------------ | ----------------------------- |
| `+0x00`             | char[4]              | magic              | `PABR` (ASCII)                |
| `+0x04`             | u32                  | record_count       | Number of records             |
| `+0x08`             | Record[record_count] | records            | See Record                    |
| `records+0x00`      | String Table         | string_table       | The territory names           |
| `string_table+0x00` | u32                  | string_table_start | File offset of `string_table` |
| `string_table+0x04` | u32                  | zero               | Always `0`                    |

### Record (328 bytes)

| Offset  | Type      | Field             | Notes                                    |
| ------- | --------- | ----------------- | ---------------------------------------- |
| `+0x00` | u16       | territory_key     |                                          |
| `+0x02` | u16       | territory_key_dup |                                          |
| `+0x04` | u32       | string_index      | String table index of the territory name |
| `+0x08` | Level[20] | levels            |                                          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes           |
| ------- | ------------------ | ------------ | --------------- |
| `+0x00` | u32                | string_count | Number of names |
| `+0x04` | pstr[string_count] | strings      | Territory names |

## Layout 2

The `.bss` has no `PABR` magic and the name inline.

### `explorepointexperience.bss`

| Offset  | Type                 | Field        | Notes             |
| ------- | -------------------- | ------------ | ----------------- |
| `+0x00` | u32                  | record_count | Number of records |
| `+0x04` | Record[record_count] | records      | See Record        |

### Record (variable: 332 bytes + name)

| Offset                | Type      | Field             | Notes |
| --------------------- | --------- | ----------------- | ----- |
| `+0x00`               | u16       | territory_key     |       |
| `+0x02`               | u16       | territory_key_dup |       |
| `+0x04`               | str16     | territory_name    |       |
| `territory_name+0x00` | Level[20] | levels            |       |

## Layout 1

The level has no padding.

### Level (10 bytes)

| Offset  | Type | Field               | Notes |
| ------- | ---- | ------------------- | ----- |
| `+0x00` | u16  | contribution_points |       |
| `+0x02` | i64  | exp                 |       |

### Record (variable: 212 bytes + name)

| Offset                | Type      | Field             | Notes |
| --------------------- | --------- | ----------------- | ----- |
| `+0x00`               | u16       | territory_key     |       |
| `+0x02`               | u16       | territory_key_dup |       |
| `+0x04`               | str16     | territory_name    |       |
| `territory_name+0x00` | Level[20] | levels            |       |

## Values

Balenos (key 0) had four EXP curves:

| Clients      | EXP from 0 points | Second level | EXP from 500 points |
| ------------ | ----------------- | ------------ | ------------------- |
| 1794 to 2575 | 95                | 238 from 50  | 571,594             |
| 1324 to 1790 | 100               | 250 from 50  | 571,594             |
| 683 to 1321  | 100               | 150 from 30  | 606,056             |
| 435 to 678   | 100               | 150 from 15  | no such level       |

The first curve ends at 606,056 EXP from 400 points. The last one is the start
of `explorepointexperiencenew.bss`: its 20 levels on client 2575 are the 20
rows of that file on client 2583, points and EXP alike.

Every other territory has the levels (0, 500) and (20, 0) and zeros after
them on every client.

## Notes

- The name and the 20 levels of the ten territories of client 1784 equal the
  `ContributionEXP_Table` sheet of the version 1784 server datasheets.
- `padding_02` holds what was in memory when the file was written. Read as a
  u32, some of the points turn into numbers such as `1548812388`.
- LOC type 4 calls key 1 `North Serendia Territory`. LOC type 14, which names
  the territories of [`supportpointexperience.dbss`](supportpointexperience_dbss.md),
  has `Serendia Territory` for the same Korean name.
- Client 435 has 7 territories. Drieghan came with client 615, O'dyllita with
  1026, Eilton with 1774, Land of the Morning Light with 2130 and Ulukita with
  2290.

## Open Questions

### `unknown_end`

The u32 after the levels came with client 1276 and is `0` on every record of
every client. No sheet column is left for it.
