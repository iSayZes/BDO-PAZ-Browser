# `growthpasscategory.dbss` Format

## Purpose

The tabs of the Growth Pass window (`panel_window_growthpass*.luac`): per category a key, a Korean name, an icon texture key and the quest chain its grid holds.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes | Records                                  | Row bytes                 |
| ------ | -------------- | ------------------------------- | ----- | ---------------------------------------- | ------------------------- |
| 6      | 3561 and later | `growthpasscategory.dbss`       | 548   | 5 Record, 5 Record Body                  | 92 to 157, 109 on average |
| 6      | 3561 and later | `growthpasscategoryoffset.dbss` | 64    | 5 Offset Row                             | 12                        |
| 5      | 3418 to 3537   | `growthpasscategory.dbss`       | 251   | 2 Record Body, 2 Record                  | 87 to 152, 120 on average |
| 5      | 3418 to 3537   | `growthpasscategoryoffset.dbss` | 28    | 2 Offset Row                             | 12                        |
| 4      | 2923 to 3412   | `growthpasscategory.dbss`       | 8,009 | 40 Reward Entry, 8 Record Body, 8 Record | 178                       |
| 4      | 2923 to 3412   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |
| 3      | 2583 to 2919   | `growthpasscategory.dbss`       | 8,169 | 40 Reward Entry, 8 Record Body, 8 Record | 182                       |
| 3      | 2583 to 2919   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |
| 2      | 2553 to 2575   | `growthpasscategory.dbss`       | 8,329 | 40 Reward Entry, 8 Record Body, 8 Record | 186                       |
| 2      | 2553 to 2575   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |
| 1      | 1680 to 2545   | `growthpasscategory.dbss`       | 8,409 | 40 Reward Entry, 8 Record Body, 8 Record | 188                       |
| 1      | 1680 to 2545   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |

| Layout | File                            | Known            | Unknown       |
| ------ | ------------------------------- | ---------------- | ------------- |
| 6      | `growthpasscategory.dbss`       | 443 B (80.8%)    | 105 B (19.2%) |
| 6      | `growthpasscategoryoffset.dbss` | 64 B (100.0%)    | 0 B (0.0%)    |
| 5      | `growthpasscategory.dbss`       | 211 B (84.1%)    | 40 B (15.9%)  |
| 5      | `growthpasscategoryoffset.dbss` | 28 B (100.0%)    | 0 B (0.0%)    |
| 4      | `growthpasscategory.dbss`       | 8,009 B (100.0%) | 0 B (0.0%)    |
| 4      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)    |
| 3      | `growthpasscategory.dbss`       | 8,169 B (100.0%) | 0 B (0.0%)    |
| 3      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)    |
| 2      | `growthpasscategory.dbss`       | 8,329 B (100.0%) | 0 B (0.0%)    |
| 2      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)    |
| 1      | `growthpasscategory.dbss`       | 8,409 B (100.0%) | 0 B (0.0%)    |
| 1      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 6 | `012998d63ac4`  |
| 3561   | Layout 6 | `012998d63ac4`  |
| 3537   | Layout 5 | `012998d63ac4`  |
| 3483   | Layout 5 | `012998d63ac4`  |
| 3482   | Layout 5 | `012998d63ac4`  |
| 3474   | Layout 5 | `012998d63ac4`  |
| 3473   | Layout 5 | `012998d63ac4`  |
| 3464   | Layout 5 | `012998d63ac4`  |
| 3458   | Layout 5 | `012998d63ac4`  |
| 3454   | Layout 5 | `012998d63ac4`  |
| 3444   | Layout 5 | `012998d63ac4`  |
| 3435   | Layout 5 | `012998d63ac4`  |
| 3426   | Layout 5 | `012998d63ac4`  |
| 3418   | Layout 5 | `012998d63ac4`  |
| 3412   | Layout 4 | `012998d63ac4`  |
| 3402   | Layout 4 | `012998d63ac4`  |
| 3396   | Layout 4 | `012998d63ac4`  |
| 3387   | Layout 4 | `012998d63ac4`  |
| 3381   | Layout 4 | `012998d63ac4`  |
| 3373   | Layout 4 | `012998d63ac4`  |
| 3364   | Layout 4 | `012998d63ac4`  |
| 3356   | Layout 4 | `012998d63ac4`  |
| 3349   | Layout 4 | `012998d63ac4`  |
| 3342   | Layout 4 | `012998d63ac4`  |
| 3335   | Layout 4 | `012998d63ac4`  |
| 3326   | Layout 4 | `012998d63ac4`  |
| 3321   | Layout 4 | `012998d63ac4`  |
| 3314   | Layout 4 | `012998d63ac4`  |
| 3303   | Layout 4 | `012998d63ac4`  |
| 3302   | Layout 4 | `012998d63ac4`  |
| 3293   | Layout 4 | `012998d63ac4`  |
| 3283   | Layout 4 | `012998d63ac4`  |
| 3275   | Layout 4 | `012998d63ac4`  |
| 3267   | Layout 4 | `012998d63ac4`  |
| 3258   | Layout 4 | `012998d63ac4`  |
| 3251   | Layout 4 | `012998d63ac4`  |
| 3242   | Layout 4 | `012998d63ac4`  |
| 3235   | Layout 4 | `012998d63ac4`  |
| 3229   | Layout 4 | `012998d63ac4`  |
| 3212   | Layout 4 | `012998d63ac4`  |
| 3203   | Layout 4 | `012998d63ac4`  |
| 3193   | Layout 4 | `012998d63ac4`  |
| 3186   | Layout 4 | `012998d63ac4`  |
| 3177   | Layout 4 | `012998d63ac4`  |
| 3169   | Layout 4 | `012998d63ac4`  |
| 3158   | Layout 4 | `012998d63ac4`  |
| 3151   | Layout 4 | `012998d63ac4`  |
| 3144   | Layout 4 | `012998d63ac4`  |
| 3133   | Layout 4 | `012998d63ac4`  |
| 3125   | Layout 4 | `012998d63ac4`  |
| 3118   | Layout 4 | `012998d63ac4`  |
| 3111   | Layout 4 | `012998d63ac4`  |
| 3103   | Layout 4 | `012998d63ac4`  |
| 3095   | Layout 4 | `012998d63ac4`  |
| 3086   | Layout 4 | `012998d63ac4`  |
| 3072   | Layout 4 | `012998d63ac4`  |
| 3062   | Layout 4 | `012998d63ac4`  |
| 3052   | Layout 4 | `012998d63ac4`  |
| 3045   | Layout 4 | `012998d63ac4`  |
| 3037   | Layout 4 | `012998d63ac4`  |
| 3030   | Layout 4 | `012998d63ac4`  |
| 3021   | Layout 4 | `012998d63ac4`  |
| 3012   | Layout 4 | `012998d63ac4`  |
| 3002   | Layout 4 | `012998d63ac4`  |
| 2995   | Layout 4 | `012998d63ac4`  |
| 2987   | Layout 4 | `012998d63ac4`  |
| 2978   | Layout 4 | `012998d63ac4`  |
| 2970   | Layout 4 | `012998d63ac4`  |
| 2959   | Layout 4 | `012998d63ac4`  |
| 2951   | Layout 4 | `012998d63ac4`  |
| 2942   | Layout 4 | `012998d63ac4`  |
| 2935   | Layout 4 | `012998d63ac4`  |
| 2932   | Layout 4 | `012998d63ac4`  |
| 2923   | Layout 4 | `012998d63ac4`  |
| 2919   | Layout 3 | `012998d63ac4`  |
| 2907   | Layout 3 | `012998d63ac4`  |
| 2900   | Layout 3 | `012998d63ac4`  |
| 2891   | Layout 3 | `012998d63ac4`  |
| 2882   | Layout 3 | `012998d63ac4`  |
| 2872   | Layout 3 | `012998d63ac4`  |
| 2863   | Layout 3 | `012998d63ac4`  |
| 2855   | Layout 3 | `012998d63ac4`  |
| 2849   | Layout 3 | `012998d63ac4`  |
| 2844   | Layout 3 | `012998d63ac4`  |
| 2834   | Layout 3 | `012998d63ac4`  |
| 2825   | Layout 3 | `012998d63ac4`  |
| 2819   | Layout 3 | `012998d63ac4`  |
| 2811   | Layout 3 | `012998d63ac4`  |
| 2803   | Layout 3 | `012998d63ac4`  |
| 2794   | Layout 3 | `012998d63ac4`  |
| 2783   | Layout 3 | `012998d63ac4`  |
| 2774   | Layout 3 | `012998d63ac4`  |
| 2765   | Layout 3 | `012998d63ac4`  |
| 2756   | Layout 3 | `012998d63ac4`  |
| 2750   | Layout 3 | `012998d63ac4`  |
| 2743   | Layout 3 | `012998d63ac4`  |
| 2736   | Layout 3 | `012998d63ac4`  |
| 2726   | Layout 3 | `012998d63ac4`  |
| 2717   | Layout 3 | `012998d63ac4`  |
| 2709   | Layout 3 | `012998d63ac4`  |
| 2703   | Layout 3 | `012998d63ac4`  |
| 2695   | Layout 3 | `012998d63ac4`  |
| 2684   | Layout 3 | `012998d63ac4`  |
| 2672   | Layout 3 | `012998d63ac4`  |
| 2665   | Layout 3 | `012998d63ac4`  |
| 2657   | Layout 3 | `012998d63ac4`  |
| 2649   | Layout 3 | `012998d63ac4`  |
| 2644   | Layout 3 | `012998d63ac4`  |
| 2637   | Layout 3 | `012998d63ac4`  |
| 2629   | Layout 3 | `012998d63ac4`  |
| 2619   | Layout 3 | `012998d63ac4`  |
| 2612   | Layout 3 | `012998d63ac4`  |
| 2606   | Layout 3 | `012998d63ac4`  |
| 2602   | Layout 3 | `012998d63ac4`  |
| 2601   | Layout 3 | `012998d63ac4`  |
| 2592   | Layout 3 | `012998d63ac4`  |
| 2583   | Layout 3 | `012998d63ac4`  |
| 2575   | Layout 2 | `012998d63ac4`  |
| 2567   | Layout 2 | `012998d63ac4`  |
| 2560   | Layout 2 | `012998d63ac4`  |
| 2553   | Layout 2 | `012998d63ac4`  |
| 2545   | Layout 1 | `012998d63ac4`  |
| 2538   | Layout 1 | `012998d63ac4`  |
| 2529   | Layout 1 | `012998d63ac4`  |
| 2519   | Layout 1 | `012998d63ac4`  |
| 2513   | Layout 1 | `012998d63ac4`  |
| 2510   | Layout 1 | `012998d63ac4`  |
| 2507   | Layout 1 | `012998d63ac4`  |
| 2503   | Layout 1 | `012998d63ac4`  |
| 2498   | Layout 1 | `012998d63ac4`  |
| 2492   | Layout 1 | `012998d63ac4`  |
| 2487   | Layout 1 | `012998d63ac4`  |
| 2480   | Layout 1 | `012998d63ac4`  |
| 2474   | Layout 1 | `012998d63ac4`  |
| 2468   | Layout 1 | `012998d63ac4`  |
| 2460   | Layout 1 | `012998d63ac4`  |
| 2453   | Layout 1 | `012998d63ac4`  |
| 2444   | Layout 1 | `012998d63ac4`  |
| 2438   | Layout 1 | `012998d63ac4`  |
| 2434   | Layout 1 | `012998d63ac4`  |
| 2429   | Layout 1 | `012998d63ac4`  |
| 2421   | Layout 1 | `012998d63ac4`  |
| 2414   | Layout 1 | `012998d63ac4`  |
| 2407   | Layout 1 | `012998d63ac4`  |
| 2401   | Layout 1 | `012998d63ac4`  |
| 2397   | Layout 1 | `012998d63ac4`  |
| 2393   | Layout 1 | `012998d63ac4`  |
| 2384   | Layout 1 | `012998d63ac4`  |
| 2378   | Layout 1 | `012998d63ac4`  |
| 2372   | Layout 1 | `012998d63ac4`  |
| 2358   | Layout 1 | `012998d63ac4`  |
| 2352   | Layout 1 | `012998d63ac4`  |
| 2347   | Layout 1 | `012998d63ac4`  |
| 2343   | Layout 1 | `012998d63ac4`  |
| 2335   | Layout 1 | `012998d63ac4`  |
| 2327   | Layout 1 | `012998d63ac4`  |
| 2324   | Layout 1 | `012998d63ac4`  |
| 2319   | Layout 1 | `012998d63ac4`  |
| 2313   | Layout 1 | `012998d63ac4`  |
| 2308   | Layout 1 | `012998d63ac4`  |
| 2302   | Layout 1 | `012998d63ac4`  |
| 2295   | Layout 1 | `012998d63ac4`  |
| 2290   | Layout 1 | `012998d63ac4`  |
| 2284   | Layout 1 | `012998d63ac4`  |
| 2276   | Layout 1 | `012998d63ac4`  |
| 2269   | Layout 1 | `012998d63ac4`  |
| 2259   | Layout 1 | `012998d63ac4`  |
| 2250   | Layout 1 | `012998d63ac4`  |
| 2243   | Layout 1 | `012998d63ac4`  |
| 2235   | Layout 1 | `012998d63ac4`  |
| 2229   | Layout 1 | `012998d63ac4`  |
| 2224   | Layout 1 | `012998d63ac4`  |
| 2218   | Layout 1 | `012998d63ac4`  |
| 2215   | Layout 1 | `012998d63ac4`  |
| 2207   | Layout 1 | `012998d63ac4`  |
| 2203   | Layout 1 | `012998d63ac4`  |
| 2196   | Layout 1 | `012998d63ac4`  |
| 2192   | Layout 1 | `012998d63ac4`  |
| 2189   | Layout 1 | `012998d63ac4`  |
| 2183   | Layout 1 | `012998d63ac4`  |
| 2179   | Layout 1 | `012998d63ac4`  |
| 2171   | Layout 1 | `012998d63ac4`  |
| 2163   | Layout 1 | `012998d63ac4`  |
| 2156   | Layout 1 | `012998d63ac4`  |
| 2151   | Layout 1 | `012998d63ac4`  |
| 2147   | Layout 1 | `012998d63ac4`  |
| 2142   | Layout 1 | `012998d63ac4`  |
| 2138   | Layout 1 | `012998d63ac4`  |
| 2134   | Layout 1 | `012998d63ac4`  |
| 2130   | Layout 1 | `012998d63ac4`  |
| 2122   | Layout 1 | `012998d63ac4`  |
| 2107   | Layout 1 | `012998d63ac4`  |
| 2098   | Layout 1 | `012998d63ac4`  |
| 2089   | Layout 1 | `012998d63ac4`  |
| 2081   | Layout 1 | `012998d63ac4`  |
| 2073   | Layout 1 | `012998d63ac4`  |
| 2067   | Layout 1 | `012998d63ac4`  |
| 2063   | Layout 1 | `012998d63ac4`  |
| 2059   | Layout 1 | `012998d63ac4`  |
| 2052   | Layout 1 | `012998d63ac4`  |
| 2044   | Layout 1 | `012998d63ac4`  |
| 2039   | Layout 1 | `012998d63ac4`  |
| 2032   | Layout 1 | `012998d63ac4`  |
| 2025   | Layout 1 | `012998d63ac4`  |
| 2011   | Layout 1 | `012998d63ac4`  |
| 2005   | Layout 1 | `012998d63ac4`  |
| 2000   | Layout 1 | `012998d63ac4`  |
| 1996   | Layout 1 | `012998d63ac4`  |
| 1991   | Layout 1 | `012998d63ac4`  |
| 1985   | Layout 1 | `012998d63ac4`  |
| 1980   | Layout 1 | `012998d63ac4`  |
| 1969   | Layout 1 | `012998d63ac4`  |
| 1964   | Layout 1 | `012998d63ac4`  |
| 1958   | Layout 1 | `012998d63ac4`  |
| 1950   | Layout 1 | `012998d63ac4`  |
| 1945   | Layout 1 | `012998d63ac4`  |
| 1937   | Layout 1 | `012998d63ac4`  |
| 1933   | Layout 1 | `012998d63ac4`  |
| 1927   | Layout 1 | `012998d63ac4`  |
| 1921   | Layout 1 | `012998d63ac4`  |
| 1914   | Layout 1 | `012998d63ac4`  |
| 1908   | Layout 1 | `012998d63ac4`  |
| 1897   | Layout 1 | `012998d63ac4`  |
| 1892   | Layout 1 | `012998d63ac4`  |
| 1886   | Layout 1 | `012998d63ac4`  |
| 1881   | Layout 1 | `012998d63ac4`  |
| 1871   | Layout 1 | `012998d63ac4`  |
| 1866   | Layout 1 | `012998d63ac4`  |
| 1862   | Layout 1 | `012998d63ac4`  |
| 1854   | Layout 1 | `012998d63ac4`  |
| 1846   | Layout 1 | `012998d63ac4`  |
| 1838   | Layout 1 | `012998d63ac4`  |
| 1832   | Layout 1 | `012998d63ac4`  |
| 1826   | Layout 1 | `012998d63ac4`  |
| 1822   | Layout 1 | `012998d63ac4`  |
| 1818   | Layout 1 | `012998d63ac4`  |
| 1804   | Layout 1 | `012998d63ac4`  |
| 1794   | Layout 1 | `012998d63ac4`  |
| 1790   | Layout 1 | `012998d63ac4`  |
| 1784   | Layout 1 | `012998d63ac4`  |
| 1774   | Layout 1 | `012998d63ac4`  |
| 1771   | Layout 1 | `012998d63ac4`  |
| 1762   | Layout 1 | `012998d63ac4`  |
| 1759   | Layout 1 | `012998d63ac4`  |
| 1754   | Layout 1 | `012998d63ac4`  |
| 1749   | Layout 1 | `012998d63ac4`  |
| 1743   | Layout 1 | `012998d63ac4`  |
| 1737   | Layout 1 | `012998d63ac4`  |
| 1731   | Layout 1 | `012998d63ac4`  |
| 1725   | Layout 1 | `012998d63ac4`  |
| 1717   | Layout 1 | `012998d63ac4`  |
| 1710   | No file  | `012998d63ac4`  |
| 1704   | No file  | `012998d63ac4`  |
| 1698   | Layout 1 | `012998d63ac4`  |
| 1690   | Layout 1 | `012998d63ac4`  |
| 1685   | Layout 1 | `012998d63ac4`  |
| 1680   | Layout 1 | `012998d63ac4`  |
| 1674   | No file  | `012998d63ac4`  |
| 1668   | No file  | `012998d63ac4`  |
| 1659   | No file  | `012998d63ac4`  |
| 1649   | No file  | `012998d63ac4`  |
| 1642   | No file  | `012998d63ac4`  |
| 1636   | No file  | `012998d63ac4`  |
| 1628   | No file  | `012998d63ac4`  |
| 1622   | No file  | `012998d63ac4`  |
| 1614   | No file  | `012998d63ac4`  |
| 1608   | No file  | `012998d63ac4`  |
| 1602   | No file  | `012998d63ac4`  |
| 1598   | No file  | `012998d63ac4`  |
| 1594   | No file  | `012998d63ac4`  |
| 1590   | No file  | `012998d63ac4`  |
| 1587   | No file  | `012998d63ac4`  |
| 1584   | No file  | `012998d63ac4`  |
| 1579   | No file  | `012998d63ac4`  |
| 1572   | No file  | `012998d63ac4`  |
| 1565   | No file  | `012998d63ac4`  |
| 1559   | No file  | `012998d63ac4`  |
| 1554   | No file  | `012998d63ac4`  |
| 1547   | No file  | `012998d63ac4`  |
| 1537   | No file  | `012998d63ac4`  |
| 1529   | No file  | `012998d63ac4`  |
| 1524   | No file  | `012998d63ac4`  |
| 1519   | No file  | `012998d63ac4`  |
| 1509   | No file  | `012998d63ac4`  |
| 1506   | No file  | `012998d63ac4`  |
| 1504   | No file  | `012998d63ac4`  |
| 1500   | No file  | `012998d63ac4`  |
| 1493   | No file  | `012998d63ac4`  |
| 1489   | No file  | `012998d63ac4`  |
| 1485   | No file  | `012998d63ac4`  |
| 1481   | No file  | `012998d63ac4`  |
| 1474   | No file  | `012998d63ac4`  |
| 1466   | No file  | `012998d63ac4`  |
| 1462   | No file  | `012998d63ac4`  |
| 1459   | No file  | `012998d63ac4`  |
| 1453   | No file  | `012998d63ac4`  |
| 1450   | No file  | `012998d63ac4`  |
| 1445   | No file  | `012998d63ac4`  |
| 1439   | No file  | `012998d63ac4`  |
| 1433   | No file  | `012998d63ac4`  |
| 1430   | No file  | `012998d63ac4`  |
| 1426   | No file  | `012998d63ac4`  |
| 1421   | No file  | `012998d63ac4`  |
| 1417   | No file  | `012998d63ac4`  |
| 1416   | No file  | `012998d63ac4`  |
| 1409   | No file  | `012998d63ac4`  |
| 1405   | No file  | `012998d63ac4`  |
| 1401   | No file  | `012998d63ac4`  |
| 1396   | No file  | `012998d63ac4`  |
| 1391   | No file  | `012998d63ac4`  |
| 1390   | No file  | `012998d63ac4`  |
| 1386   | No file  | `012998d63ac4`  |
| 1381   | No file  | `012998d63ac4`  |
| 1379   | No file  | `012998d63ac4`  |
| 1372   | No file  | `012998d63ac4`  |
| 1366   | No file  | `012998d63ac4`  |
| 1364   | No file  | `012998d63ac4`  |
| 1363   | No file  | `012998d63ac4`  |
| 1360   | No file  | `012998d63ac4`  |
| 1358   | No file  | `012998d63ac4`  |
| 1355   | No file  | `012998d63ac4`  |
| 1351   | No file  | `012998d63ac4`  |
| 1348   | No file  | `012998d63ac4`  |
| 1346   | No file  | `012998d63ac4`  |
| 1341   | No file  | `012998d63ac4`  |
| 1340   | No file  | `012998d63ac4`  |
| 1338   | No file  | `012998d63ac4`  |
| 1335   | No file  | `012998d63ac4`  |
| 1333   | No file  | `012998d63ac4`  |
| 1329   | No file  | `012998d63ac4`  |
| 1327   | No file  | `012998d63ac4`  |
| 1324   | No file  | `012998d63ac4`  |
| 1321   | No file  | `012998d63ac4`  |
| 1319   | No file  | `012998d63ac4`  |
| 1318   | No file  | `012998d63ac4`  |
| 1316   | No file  | `012998d63ac4`  |
| 1313   | No file  | `012998d63ac4`  |
| 1311   | No file  | `012998d63ac4`  |
| 1309   | No file  | `012998d63ac4`  |
| 1304   | No file  | `012998d63ac4`  |
| 1292   | No file  | `012998d63ac4`  |
| 1286   | No file  | `012998d63ac4`  |
| 1280   | No file  | `012998d63ac4`  |
| 1276   | No file  | `012998d63ac4`  |
| 1267   | No file  | `012998d63ac4`  |
| 1261   | No file  | `012998d63ac4`  |
| 1256   | No file  | `012998d63ac4`  |
| 1250   | No file  | `012998d63ac4`  |
| 1246   | No file  | `012998d63ac4`  |
| 1239   | No file  | `012998d63ac4`  |
| 1230   | No file  | `012998d63ac4`  |
| 1226   | No file  | `012998d63ac4`  |
| 1220   | No file  | `012998d63ac4`  |
| 1217   | No file  | `012998d63ac4`  |
| 1211   | No file  | `012998d63ac4`  |
| 1210   | No file  | `012998d63ac4`  |
| 1208   | No file  | `012998d63ac4`  |
| 1203   | No file  | `012998d63ac4`  |
| 1197   | No file  | `012998d63ac4`  |
| 1194   | No file  | `012998d63ac4`  |
| 1192   | No file  | `012998d63ac4`  |
| 1187   | No file  | `012998d63ac4`  |
| 1183   | No file  | `012998d63ac4`  |
| 1177   | No file  | `012998d63ac4`  |
| 1173   | No file  | `012998d63ac4`  |
| 1167   | No file  | `012998d63ac4`  |
| 1164   | No file  | `012998d63ac4`  |
| 1156   | No file  | `012998d63ac4`  |
| 1149   | No file  | `012998d63ac4`  |
| 1144   | No file  | `012998d63ac4`  |
| 1137   | No file  | `012998d63ac4`  |
| 1132   | No file  | `012998d63ac4`  |
| 1127   | No file  | `012998d63ac4`  |
| 1122   | No file  | `012998d63ac4`  |
| 1118   | No file  | `012998d63ac4`  |
| 1114   | No file  | `012998d63ac4`  |
| 1109   | No file  | `012998d63ac4`  |
| 1102   | No file  | `012998d63ac4`  |
| 1096   | No file  | `012998d63ac4`  |
| 1088   | No file  | `012998d63ac4`  |
| 1081   | No file  | `012998d63ac4`  |
| 1076   | No file  | `012998d63ac4`  |
| 1069   | No file  | `012998d63ac4`  |
| 1064   | No file  | `012998d63ac4`  |
| 1058   | No file  | `012998d63ac4`  |
| 1051   | No file  | `012998d63ac4`  |
| 1044   | No file  | `012998d63ac4`  |
| 1036   | No file  | `012998d63ac4`  |
| 1026   | No file  | `012998d63ac4`  |
| 1016   | No file  | `012998d63ac4`  |
| 1009   | No file  | `012998d63ac4`  |
| 1005   | No file  | `012998d63ac4`  |
| 1000   | No file  | `012998d63ac4`  |
| 998    | No file  | `012998d63ac4`  |
| 990    | No file  | `012998d63ac4`  |
| 979    | No file  | `012998d63ac4`  |
| 972    | No file  | `012998d63ac4`  |
| 963    | No file  | `012998d63ac4`  |
| 955    | No file  | `012998d63ac4`  |
| 946    | No file  | `012998d63ac4`  |
| 938    | No file  | `012998d63ac4`  |
| 927    | No file  | `012998d63ac4`  |
| 911    | No file  | `012998d63ac4`  |
| 904    | No file  | `012998d63ac4`  |
| 899    | No file  | `012998d63ac4`  |
| 894    | No file  | `012998d63ac4`  |
| 885    | No file  | `012998d63ac4`  |
| 879    | No file  | `012998d63ac4`  |
| 872    | No file  | `012998d63ac4`  |
| 864    | No file  | `012998d63ac4`  |
| 855    | No file  | `012998d63ac4`  |
| 853    | No file  | `012998d63ac4`  |
| 845    | No file  | `012998d63ac4`  |
| 837    | No file  | `012998d63ac4`  |
| 829    | No file  | `012998d63ac4`  |
| 822    | No file  | `012998d63ac4`  |
| 814    | No file  | `012998d63ac4`  |
| 805    | No file  | `012998d63ac4`  |
| 794    | No file  | `012998d63ac4`  |
| 787    | No file  | `012998d63ac4`  |
| 780    | No file  | `012998d63ac4`  |
| 771    | No file  | `012998d63ac4`  |
| 760    | No file  | `012998d63ac4`  |
| 748    | No file  | `012998d63ac4`  |
| 741    | No file  | `012998d63ac4`  |
| 736    | No file  | `012998d63ac4`  |
| 731    | No file  | `012998d63ac4`  |
| 723    | No file  | `012998d63ac4`  |
| 711    | No file  | `012998d63ac4`  |
| 707    | No file  | `012998d63ac4`  |
| 697    | No file  | `012998d63ac4`  |
| 689    | No file  | `012998d63ac4`  |
| 683    | No file  | `012998d63ac4`  |
| 678    | No file  | `012998d63ac4`  |
| 670    | No file  | `012998d63ac4`  |
| 661    | No file  | `012998d63ac4`  |
| 656    | No file  | `012998d63ac4`  |
| 652    | No file  | `012998d63ac4`  |
| 643    | No file  | `012998d63ac4`  |
| 637    | No file  | `012998d63ac4`  |
| 630    | No file  | `012998d63ac4`  |
| 627    | No file  | `012998d63ac4`  |
| 621    | No file  | `012998d63ac4`  |
| 617    | No file  | `012998d63ac4`  |
| 615    | No file  | `012998d63ac4`  |
| 606    | No file  | `012998d63ac4`  |
| 599    | No file  | `012998d63ac4`  |
| 592    | No file  | `012998d63ac4`  |
| 586    | No file  | `012998d63ac4`  |
| 577    | No file  | `012998d63ac4`  |
| 569    | No file  | `012998d63ac4`  |
| 561    | No file  | `012998d63ac4`  |
| 554    | No file  | `012998d63ac4`  |
| 542    | No file  | `012998d63ac4`  |
| 532    | No file  | `012998d63ac4`  |
| 531    | No file  | `012998d63ac4`  |
| 526    | No file  | `012998d63ac4`  |
| 521    | No file  | `012998d63ac4`  |
| 517    | No file  | `012998d63ac4`  |
| 510    | No file  | `012998d63ac4`  |
| 508    | No file  | `012998d63ac4`  |
| 504    | No file  | `012998d63ac4`  |
| 497    | No file  | `012998d63ac4`  |
| 491    | No file  | `012998d63ac4`  |
| 485    | No file  | `012998d63ac4`  |
| 478    | No file  | `012998d63ac4`  |
| 472    | No file  | `012998d63ac4`  |
| 466    | No file  | `012998d63ac4`  |
| 457    | No file  | `012998d63ac4`  |
| 452    | No file  | `012998d63ac4`  |
| 449    | No file  | `012998d63ac4`  |
| 435    | No file  | `012998d63ac4`  |

<!-- versions:end -->

## Companion Files

| File                            | Required | Role                                                             |
| ------------------------------- | -------- | ---------------------------------------------------------------- |
| `growthpasscategoryoffset.dbss` | Required | `category_key -> (offset, size)` of each record body             |
| `texturestring_combine.xml`     | Optional | Sprite sheet and rectangle of `icon_texture`                     |
| `languagedata_en.loc`           | Optional | Category name, LOC type 107 `str_id1 = category_key`             |

The grid of each category is in [`uigrowthpasslayout.bss`](../bss/uigrowthpasslayout_bss.md), keyed by the same `category_key`.

All multi-byte values are little-endian.

## Layout 6

Client 3561 added a u8 at the end of the Record Body.

### File Layout

| Offset  | Type                 | Field        | Notes              |
| ------- | -------------------- | ------------ | ------------------ |
| `+0x00` | u32                  | record_count | `5` on client 3561 |
| `+0x04` | Record[record_count] | records      | See Record         |

### Record (variable: 4 bytes + body)

| Offset  | Type        | Field | Notes                               |
| ------- | ----------- | ----- | ----------------------------------- |
| `+0x00` | u32         | key   | Copy of the record's key            |
| `+0x04` | Record Body | body  | The offset row points at this field |

### Record Body (variable: 43 bytes + name and icon text)

The offset table points at the body, past the key copy.

| Offset              | Type      | Field           | Notes                                                                |
| ------------------- | --------- | --------------- | -------------------------------------------------------------------- |
| `+0x00`             | u32       | category_key    | Same as the key copy before it and the offset row key                |
| `+0x04`             | str16     | name_kr         | Length in characters, then the text; keeps `<PAColor>` tags          |
| `name_kr+0x00`      | str8      | icon_texture    | Length in bytes, then a `texturestring_combine.xml` texture ID       |
| `icon_texture+0x00` | u16       | quest_chain_id  | The quest chain of this category's grid                              |
| `icon_texture+0x02` | bytes[20] | unknown_tail_02 | Zero on every record |
| `icon_texture+0x16` | u8 | unknown_layout_6_icon_texture_16 | `0` on key 7, `1` on keys 10 to 13 (client 3561); see Open Questions |

Both strings carry a u64 length prefix, read with `RecordReader.text`.

### `growthpasscategoryoffset.dbss`

No `PABR` magic and no trailer: a u32 row count, then rows of u32 `category_key`, u32 `offset`, u32 `size`, read by `parse_bare_u32_offset_rows`. Sorted by offset, the key copies and bodies fill the file after the count.

| Offset  | Type                  | Field     | Notes                 |
| ------- | --------------------- | --------- | --------------------- |
| `+0x00` | u32                   | row_count | Number of offset rows |
| `+0x04` | Offset Row[row_count] | rows      | See Offset Row        |

### Offset Row (12 bytes)

| Offset  | Type | Field        | Notes                              |
| ------- | ---- | ------------ | ---------------------------------- |
| `+0x00` | u32  | category_key | Record key                         |
| `+0x04` | u32  | offset       | Absolute offset of the record body |
| `+0x08` | u32  | size         | Size of the record body            |

## Layout 5

The Record Body ends after `unknown_tail_02`, and `unknown_tail_02` is zero on
every record.

### Record Body (variable: 42 bytes + name and icon text)

| Offset              | Type      | Field           | Notes                                                                |
| ------------------- | --------- | --------------- | -------------------------------------------------------------------- |
| `+0x00`             | u32       | category_key | |
| `+0x04`             | str16     | name_kr | |
| `name_kr+0x00`      | str8      | icon_texture | |
| `icon_texture+0x00` | u16       | quest_chain_id | |
| `icon_texture+0x02` | bytes[20] | unknown_tail_02 | |

## Layout 4

The category's rewards follow `quest_chain_id`, a reward group as in
[`challenge.dbss`](challenge_dbss.md) with the number of cleared quests each
reward takes. Only the Record Body differs from Layout 5.

### Record Body (variable: 62 bytes + name, icon text and rewards)

| Offset                    | Type                              | Field               | Notes |
| ------------------------- | --------------------------------- | ------------------- | ----- |
| `+0x00`                   | u32                               | category_key        |  |
| `+0x04`                   | str16                             | name_kr             |  |
| `name_kr+0x00`            | str8                              | icon_texture        |  |
| `icon_texture+0x00`       | u16                               | quest_chain_id      | 4464 to 4471 on the eight records |
| `icon_texture+0x02`       | u32                               | base_reward_count   | `5` on every record |
| `icon_texture+0x06`       | Reward Entry[base_reward_count]   | base_rewards        | One item per step, see Reward Entry |
| `base_rewards+0x00`       | u32                               | select_reward_count | `0` on every record |
| `base_rewards+0x04`       | Reward Entry[select_reward_count] | select_rewards      | Empty on every record |
| `select_rewards+0x00`     | u32                               | season_reward_count | `0` on every record |
| `select_rewards+0x04`     | Reward Entry[season_reward_count] | season_rewards      | Empty on every record |
| `season_rewards+0x00`     | i64                               | reward_sell_price   | What a vendor pays for the rewards, see [Reward Group Value](quest_dbss.md#reward-group-value) |
| `season_rewards+0x08`     | u32[5]                            | clear_counts        | Quests of the chain to complete for each base reward, `2`, `4`, `6`, `8`, `10` on key 8 of client 1784 |

### Reward Entry (178 bytes)

The entry of [`quest.dbss`](quest_dbss.md#reward-entry-178-bytes).

| Offset  | Type              | Field                | Notes |
| ------- | ----------------- | -------------------- | ----- |
| `+0x00` | u32               | reward_type          | |
| `+0x04` | i64               | experience           | |
| `+0x0C` | i32               | skill_experience     | |
| `+0x10` | i32               | product_experience   | |
| `+0x14` | u8                | life_experience_type | |
| `+0x15` | i32               | life_experience      | |
| `+0x19` | u32               | item_key             | |
| `+0x1D` | i64               | item_count           | |
| `+0x25` | u16               | intimacy_character   | |
| `+0x27` | i32               | intimacy_value       | |
| `+0x2B` | i32               | mental_card_key      | |
| `+0x2F` | u16               | coupon               | |
| `+0x31` | u8                | exp_grade            | |
| `+0x32` | u32               | instance_contents_point | |
| `+0x36` | bytes[49]         | character_stat       | |
| `+0x67` | bytes[53]         | family_stat          | |
| `+0x9C` | i32               | bonus_money_rate     | |
| `+0xA0` | u32               | max_fever_point      | |
| `+0xA4` | u32               | add_fever_point      | |
| `+0xA8` | u8                | has_add_fever_drop_rate | |
| `+0xA9` | u8                | season_no            | |
| `+0xAA` | i64               | explore_exp          | |

## Layout 3

The Reward Entry is 182 bytes: `battle_pass_point` follows `season_no`.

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
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes) |
| `+0x9C` | i32       | bonus_money_rate        | Rate of a type `15` reward, see [Field Names](quest_dbss.md#field-names) |
| `+0xA0` | u32       | max_fever_point         | |
| `+0xA4` | u32       | add_fever_point         | |
| `+0xA8` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xA9` | u8        | season_no               | |
| `+0xAA` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xAE` | i64       | explore_exp             | |

## Layout 2

The Reward Entry is 186 bytes: `family_stat_point`
stands before `bonus_money_rate`.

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
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes) |
| `+0x9C` | i32       | family_stat_point       | Points of a type `13` reward |
| `+0xA0` | i32       | bonus_money_rate        | Rate of a type `15` reward |
| `+0xA4` | u32       | max_fever_point         | |
| `+0xA8` | u32       | add_fever_point         | |
| `+0xAC` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xAD` | u8        | season_no               | |
| `+0xAE` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xB2` | i64       | explore_exp             | |

## Layout 1

The Reward Entry is 188 bytes: `edan_pass_open` follows `bonus_money_rate`.

### Reward Entry (188 bytes)

| Offset  | Type       | Field                   | Notes |
| ------- | ---------- | ----------------------- | ----- |
| `+0x00` | u32        | reward_type             | `3` on every entry |
| `+0x04` | i64        | experience              | |
| `+0x0C` | i32        | skill_experience        | |
| `+0x10` | i32        | product_experience      | |
| `+0x14` | u8         | life_experience_type    | `15` on every entry |
| `+0x15` | i32        | life_experience         | |
| `+0x19` | u32        | item_key                | |
| `+0x1D` | i64        | item_count              | |
| `+0x25` | u16        | intimacy_character      | |
| `+0x27` | i32        | intimacy_value          | |
| `+0x2B` | i32        | mental_card_key         | |
| `+0x2F` | u16        | coupon                  | Coupon number of a type `6` reward |
| `+0x31` | u8         | exp_grade               | |
| `+0x32` | u32        | instance_contents_point | Points of a type `10` reward |
| `+0x36` | bytes[49]  | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types). `0` on every entry |
| `+0x67` | bytes[53]  | family_stat             | `family_stat_type` `16` on every entry |
| `+0x9C` | i32        | family_stat_point       | Points of a type `13` reward. `0` on every entry |
| `+0xA0` | i32        | bonus_money_rate        | Rate of a type `15` reward. `0` on every entry |
| `+0xA4` | u16        | edan_pass_open          | Argument of a type `16` reward. `0` on every entry |
| `+0xA6` | u32        | max_fever_point         | |
| `+0xAA` | u32        | add_fever_point         | |
| `+0xAE` | u8         | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xAF` | u8         | season_no               | |
| `+0xB0` | i32        | battle_pass_point       | Points of a type `19` reward. `0` on every entry |
| `+0xB4` | i64        | explore_exp             | |

## Category Keys

`panel_window_growthpass.luac` sets `_hyperBoostCategoryKeyList = {9}`: the window sorts Hyper Boost categories first, then the rest in file order. It reads the name through `categoryWrapper:getCategoryName()` and the icon through `getIconTextureId()`.

LOC type 107 names keys 1 to 9 (`Quest/`, `PvE`, `Gathering`, `Farming/`, `Hunting/`, `Training`, `Game Tips`, `Guaranteed`, `HYPERBOOST`), but only 7 and 9 have a record on client 3464. Client 3561 has 7 and 10 to 13. Key 10 has the Korean name of key 9. `growthpassquestlist.bss` holds nine quest chains, 4464 to 4472; on client 3464 only 4470 and 4472 belong to a category.

## Notes

- Decompressed sizes on client 3464: `251` bytes, offset companion `28` bytes.
- calpheonlabs has no page for this table.
- `test_handler.py` checks that the records fill the file and that every icon key resolves; the layout tests check that each grid's quests are the chain its category names.

## Field Names

`base_rewards` and `clear_counts` are the columns `BaseReward_0` to
`BaseReward_4` and `ClearCount_0` to `ClearCount_4` of the
`GrowthPass_UI_Category` sheet of the version 1784 server datasheets. The
name, the icon, the items with their counts and the clear counts equal the
file on all 8 records. `quest_chain_id` is the sheet's
`Category_UseQuestGroup` cut to a u16: `70000` to `70007` in the sheet, `4464`
to `4471` in the file. `reward_sell_price` equals the rule in Reward Group
Value on all 8 records of client 1784.

## Open Questions

### Unknown Tail

The 20 bytes after `quest_chain_id` in Layouts 5 and 6 are zero on every record. An
empty reward group (4 + 4 + 4 + 8 bytes) and five zero clear counts are both 20
bytes long, so the files cannot tell which of the two is left.
`ToClient_requestCategoryRewardItem(categoryKey, rewardIndex)` in
`panel_window_growthpass_2.luac` still claims a category reward.

### Last Byte of Layout 6

`unknown_layout_6_icon_texture_16` is `0` on key 7 (Game Tips) and `1` on the
four records that are new on client 3561, keys 10 to 13. It could be a flag for
the categories of that update or a type. A client Lua function that reads it
would name it.
