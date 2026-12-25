# `growthpasscategory.dbss` Format

## Purpose

The tabs of the Growth Pass window (`panel_window_growthpass*.luac`): per category a key, a Korean name, an icon texture key and the quest chain its grid holds.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes | Records                                  | Row bytes                 |
| ------ | -------------- | ------------------------------- | ----- | ---------------------------------------- | ------------------------- |
| 6      | 3561 and later | `growthpasscategory.dbss`       | 548   | 5 Record Body, 5 Record                  | 88 to 153, 105 on average |
| 6      | 3561 and later | `growthpasscategoryoffset.dbss` | 64    | 5 Offset Row                             | 12                        |
| 5      | 1680 to 3537   | `growthpasscategory.dbss`       | 251   | 2 Record Body, 2 Record                  | 87 to 152, 120 on average |
| 5      | 1680 to 3537   | `growthpasscategoryoffset.dbss` | 28    | 2 Offset Row                             | 12                        |
| 4      | 2923 to 3412   | `growthpasscategory.dbss`       | 8,009 | 40 Reward Entry, 8 Record Body, 8 Record | 178                       |
| 4      | 2923 to 3412   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |
| 3      | 2583 to 2919   | `growthpasscategory.dbss`       | 8,169 | 40 Reward Entry, 8 Record Body, 8 Record | 182                       |
| 3      | 2583 to 2919   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |
| 2      | 2553 to 2575   | `growthpasscategory.dbss`       | 8,329 | 40 Reward Entry, 8 Record Body, 8 Record | 186                       |
| 2      | 2553 to 2575   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |
| 1      | 1717 to 2545   | `growthpasscategory.dbss`       | 8,409 | 40 Reward Entry, 8 Record Body, 8 Record | 188                       |
| 1      | 1717 to 2545   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |

| Layout | File                            | Known            | Unknown       |
| ------ | ------------------------------- | ---------------- | ------------- |
| 6      | `growthpasscategory.dbss`       | 443 B (80.8%)    | 105 B (19.2%) |
| 6      | `growthpasscategoryoffset.dbss` | 64 B (100.0%)    | 0 B (0.0%)    |
| 5      | `growthpasscategory.dbss`       | 211 B (84.1%)    | 40 B (15.9%)  |
| 5      | `growthpasscategoryoffset.dbss` | 28 B (100.0%)    | 0 B (0.0%)    |
| 4      | `growthpasscategory.dbss`       | 7,849 B (98.0%)  | 160 B (2.0%)  |
| 4      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)    |
| 3      | `growthpasscategory.dbss`       | 8,009 B (98.0%)  | 160 B (2.0%)  |
| 3      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)    |
| 2      | `growthpasscategory.dbss`       | 8,329 B (100.0%) | 0 B (0.0%)    |
| 2      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)    |
| 1      | `growthpasscategory.dbss`       | 8,409 B (100.0%) | 0 B (0.0%)    |
| 1      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 6 | `679f7efbd315`  |
| 3537   | Layout 5 | `679f7efbd315`  |
| 3483   | Layout 5 | `679f7efbd315`  |
| 3482   | Layout 5 | `679f7efbd315`  |
| 3474   | Layout 5 | `679f7efbd315`  |
| 3473   | Layout 5 | `679f7efbd315`  |
| 3464   | Layout 5 | `679f7efbd315`  |
| 3458   | Layout 5 | `679f7efbd315`  |
| 3454   | Layout 5 | `679f7efbd315`  |
| 3444   | Layout 5 | `679f7efbd315`  |
| 3435   | Layout 5 | `679f7efbd315`  |
| 3426   | Layout 5 | `679f7efbd315`  |
| 3418   | Layout 5 | `679f7efbd315`  |
| 3412   | Layout 4 | `679f7efbd315`  |
| 3402   | Layout 4 | `679f7efbd315`  |
| 3396   | Layout 4 | `679f7efbd315`  |
| 3387   | Layout 4 | `679f7efbd315`  |
| 3381   | Layout 4 | `679f7efbd315`  |
| 3373   | Layout 4 | `679f7efbd315`  |
| 3364   | Layout 4 | `679f7efbd315`  |
| 3356   | Layout 4 | `679f7efbd315`  |
| 3349   | Layout 4 | `679f7efbd315`  |
| 3342   | Layout 4 | `679f7efbd315`  |
| 3335   | Layout 4 | `679f7efbd315`  |
| 3326   | Layout 4 | `679f7efbd315`  |
| 3321   | Layout 4 | `679f7efbd315`  |
| 3314   | Layout 4 | `679f7efbd315`  |
| 3303   | Layout 4 | `679f7efbd315`  |
| 3302   | Layout 4 | `679f7efbd315`  |
| 3293   | Layout 4 | `679f7efbd315`  |
| 3283   | Layout 4 | `679f7efbd315`  |
| 3275   | Layout 4 | `679f7efbd315`  |
| 3267   | Layout 4 | `679f7efbd315`  |
| 3258   | Layout 4 | `679f7efbd315`  |
| 3251   | Layout 4 | `679f7efbd315`  |
| 3242   | Layout 4 | `679f7efbd315`  |
| 3235   | Layout 4 | `679f7efbd315`  |
| 3229   | Layout 4 | `679f7efbd315`  |
| 3212   | Layout 4 | `679f7efbd315`  |
| 3203   | Layout 4 | `679f7efbd315`  |
| 3193   | Layout 4 | `679f7efbd315`  |
| 3186   | Layout 4 | `679f7efbd315`  |
| 3177   | Layout 4 | `679f7efbd315`  |
| 3169   | Layout 4 | `679f7efbd315`  |
| 3158   | Layout 4 | `679f7efbd315`  |
| 3151   | Layout 4 | `679f7efbd315`  |
| 3144   | Layout 4 | `679f7efbd315`  |
| 3133   | Layout 4 | `679f7efbd315`  |
| 3125   | Layout 4 | `679f7efbd315`  |
| 3118   | Layout 4 | `679f7efbd315`  |
| 3111   | Layout 4 | `679f7efbd315`  |
| 3103   | Layout 4 | `679f7efbd315`  |
| 3095   | Layout 4 | `679f7efbd315`  |
| 3086   | Layout 4 | `679f7efbd315`  |
| 3072   | Layout 4 | `679f7efbd315`  |
| 3062   | Layout 4 | `679f7efbd315`  |
| 3052   | Layout 4 | `679f7efbd315`  |
| 3045   | Layout 4 | `679f7efbd315`  |
| 3037   | Layout 4 | `679f7efbd315`  |
| 3030   | Layout 4 | `679f7efbd315`  |
| 3021   | Layout 4 | `679f7efbd315`  |
| 3012   | Layout 4 | `679f7efbd315`  |
| 3002   | Layout 4 | `679f7efbd315`  |
| 2995   | Layout 4 | `679f7efbd315`  |
| 2987   | Layout 4 | `679f7efbd315`  |
| 2978   | Layout 4 | `679f7efbd315`  |
| 2970   | Layout 4 | `679f7efbd315`  |
| 2959   | Layout 4 | `679f7efbd315`  |
| 2951   | Layout 4 | `679f7efbd315`  |
| 2942   | Layout 4 | `679f7efbd315`  |
| 2935   | Layout 4 | `679f7efbd315`  |
| 2932   | Layout 4 | `679f7efbd315`  |
| 2923   | Layout 4 | `679f7efbd315`  |
| 2919   | Layout 3 | `679f7efbd315`  |
| 2907   | Layout 3 | `679f7efbd315`  |
| 2900   | Layout 3 | `679f7efbd315`  |
| 2891   | Layout 3 | `679f7efbd315`  |
| 2882   | Layout 3 | `679f7efbd315`  |
| 2872   | Layout 3 | `679f7efbd315`  |
| 2863   | Layout 3 | `679f7efbd315`  |
| 2855   | Layout 3 | `679f7efbd315`  |
| 2849   | Layout 3 | `679f7efbd315`  |
| 2844   | Layout 3 | `679f7efbd315`  |
| 2834   | Layout 3 | `679f7efbd315`  |
| 2825   | Layout 3 | `679f7efbd315`  |
| 2819   | Layout 3 | `679f7efbd315`  |
| 2811   | Layout 3 | `679f7efbd315`  |
| 2803   | Layout 3 | `679f7efbd315`  |
| 2794   | Layout 3 | `679f7efbd315`  |
| 2783   | Layout 3 | `679f7efbd315`  |
| 2774   | Layout 3 | `679f7efbd315`  |
| 2765   | Layout 3 | `679f7efbd315`  |
| 2756   | Layout 3 | `679f7efbd315`  |
| 2750   | Layout 3 | `679f7efbd315`  |
| 2743   | Layout 3 | `679f7efbd315`  |
| 2736   | Layout 3 | `679f7efbd315`  |
| 2726   | Layout 3 | `679f7efbd315`  |
| 2717   | Layout 3 | `679f7efbd315`  |
| 2709   | Layout 3 | `679f7efbd315`  |
| 2703   | Layout 3 | `679f7efbd315`  |
| 2695   | Layout 3 | `679f7efbd315`  |
| 2684   | Layout 3 | `679f7efbd315`  |
| 2672   | Layout 3 | `679f7efbd315`  |
| 2665   | Layout 3 | `679f7efbd315`  |
| 2657   | Layout 3 | `679f7efbd315`  |
| 2649   | Layout 3 | `679f7efbd315`  |
| 2644   | Layout 3 | `679f7efbd315`  |
| 2637   | Layout 3 | `679f7efbd315`  |
| 2629   | Layout 3 | `679f7efbd315`  |
| 2619   | Layout 3 | `679f7efbd315`  |
| 2612   | Layout 3 | `679f7efbd315`  |
| 2606   | Layout 3 | `679f7efbd315`  |
| 2602   | Layout 3 | `679f7efbd315`  |
| 2601   | Layout 3 | `679f7efbd315`  |
| 2592   | Layout 3 | `679f7efbd315`  |
| 2583   | Layout 3 | `679f7efbd315`  |
| 2575   | Layout 2 | `679f7efbd315`  |
| 2567   | Layout 2 | `679f7efbd315`  |
| 2560   | Layout 2 | `679f7efbd315`  |
| 2553   | Layout 2 | `679f7efbd315`  |
| 2545   | Layout 1 | `679f7efbd315`  |
| 2538   | Layout 1 | `679f7efbd315`  |
| 2529   | Layout 1 | `679f7efbd315`  |
| 2519   | Layout 1 | `679f7efbd315`  |
| 2513   | Layout 1 | `679f7efbd315`  |
| 2510   | Layout 1 | `679f7efbd315`  |
| 2507   | Layout 1 | `679f7efbd315`  |
| 2503   | Layout 1 | `679f7efbd315`  |
| 2498   | Layout 1 | `679f7efbd315`  |
| 2492   | Layout 1 | `679f7efbd315`  |
| 2487   | Layout 1 | `679f7efbd315`  |
| 2480   | Layout 1 | `679f7efbd315`  |
| 2474   | Layout 1 | `679f7efbd315`  |
| 2468   | Layout 1 | `679f7efbd315`  |
| 2460   | Layout 1 | `679f7efbd315`  |
| 2453   | Layout 1 | `679f7efbd315`  |
| 2444   | Layout 1 | `679f7efbd315`  |
| 2438   | Layout 1 | `679f7efbd315`  |
| 2434   | Layout 1 | `679f7efbd315`  |
| 2429   | Layout 1 | `679f7efbd315`  |
| 2421   | Layout 1 | `679f7efbd315`  |
| 2414   | Layout 1 | `679f7efbd315`  |
| 2407   | Layout 1 | `679f7efbd315`  |
| 2401   | Layout 1 | `679f7efbd315`  |
| 2397   | Layout 1 | `679f7efbd315`  |
| 2393   | Layout 1 | `679f7efbd315`  |
| 2384   | Layout 1 | `679f7efbd315`  |
| 2378   | Layout 1 | `679f7efbd315`  |
| 2372   | Layout 1 | `679f7efbd315`  |
| 2358   | Layout 1 | `679f7efbd315`  |
| 2352   | Layout 1 | `679f7efbd315`  |
| 2347   | Layout 1 | `679f7efbd315`  |
| 2343   | Layout 1 | `679f7efbd315`  |
| 2335   | Layout 1 | `679f7efbd315`  |
| 2327   | Layout 1 | `679f7efbd315`  |
| 2324   | Layout 1 | `679f7efbd315`  |
| 2319   | Layout 1 | `679f7efbd315`  |
| 2313   | Layout 1 | `679f7efbd315`  |
| 2308   | Layout 1 | `679f7efbd315`  |
| 2302   | Layout 1 | `679f7efbd315`  |
| 2295   | Layout 1 | `679f7efbd315`  |
| 2290   | Layout 1 | `679f7efbd315`  |
| 2284   | Layout 1 | `679f7efbd315`  |
| 2276   | Layout 1 | `679f7efbd315`  |
| 2269   | Layout 1 | `679f7efbd315`  |
| 2259   | Layout 1 | `679f7efbd315`  |
| 2250   | Layout 1 | `679f7efbd315`  |
| 2243   | Layout 1 | `679f7efbd315`  |
| 2235   | Layout 1 | `679f7efbd315`  |
| 2229   | Layout 1 | `679f7efbd315`  |
| 2224   | Layout 1 | `679f7efbd315`  |
| 2218   | Layout 1 | `679f7efbd315`  |
| 2215   | Layout 1 | `679f7efbd315`  |
| 2207   | Layout 1 | `679f7efbd315`  |
| 2203   | Layout 1 | `679f7efbd315`  |
| 2196   | Layout 1 | `679f7efbd315`  |
| 2192   | Layout 1 | `679f7efbd315`  |
| 2189   | Layout 1 | `679f7efbd315`  |
| 2183   | Layout 1 | `679f7efbd315`  |
| 2179   | Layout 1 | `679f7efbd315`  |
| 2171   | Layout 1 | `679f7efbd315`  |
| 2163   | Layout 1 | `679f7efbd315`  |
| 2156   | Layout 1 | `679f7efbd315`  |
| 2151   | Layout 1 | `679f7efbd315`  |
| 2147   | Layout 1 | `679f7efbd315`  |
| 2142   | Layout 1 | `679f7efbd315`  |
| 2138   | Layout 1 | `679f7efbd315`  |
| 2134   | Layout 1 | `679f7efbd315`  |
| 2130   | Layout 1 | `679f7efbd315`  |
| 2122   | Layout 1 | `679f7efbd315`  |
| 2107   | Layout 1 | `679f7efbd315`  |
| 2098   | Layout 1 | `679f7efbd315`  |
| 2089   | Layout 1 | `679f7efbd315`  |
| 2081   | Layout 1 | `679f7efbd315`  |
| 2073   | Layout 1 | `679f7efbd315`  |
| 2067   | Layout 1 | `679f7efbd315`  |
| 2063   | Layout 1 | `679f7efbd315`  |
| 2059   | Layout 1 | `679f7efbd315`  |
| 2052   | Layout 1 | `679f7efbd315`  |
| 2044   | Layout 1 | `679f7efbd315`  |
| 2039   | Layout 1 | `679f7efbd315`  |
| 2032   | Layout 1 | `679f7efbd315`  |
| 2025   | Layout 1 | `679f7efbd315`  |
| 2011   | Layout 1 | `679f7efbd315`  |
| 2005   | Layout 1 | `679f7efbd315`  |
| 2000   | Layout 1 | `679f7efbd315`  |
| 1996   | Layout 1 | `679f7efbd315`  |
| 1991   | Layout 1 | `679f7efbd315`  |
| 1985   | Layout 1 | `679f7efbd315`  |
| 1980   | Layout 1 | `679f7efbd315`  |
| 1969   | Layout 1 | `679f7efbd315`  |
| 1964   | Layout 1 | `679f7efbd315`  |
| 1958   | Layout 1 | `679f7efbd315`  |
| 1950   | Layout 1 | `679f7efbd315`  |
| 1945   | Layout 1 | `679f7efbd315`  |
| 1937   | Layout 1 | `679f7efbd315`  |
| 1933   | Layout 1 | `679f7efbd315`  |
| 1927   | Layout 1 | `679f7efbd315`  |
| 1921   | Layout 1 | `679f7efbd315`  |
| 1914   | Layout 1 | `679f7efbd315`  |
| 1908   | Layout 1 | `679f7efbd315`  |
| 1897   | Layout 1 | `679f7efbd315`  |
| 1892   | Layout 1 | `679f7efbd315`  |
| 1886   | Layout 1 | `679f7efbd315`  |
| 1881   | Layout 1 | `679f7efbd315`  |
| 1871   | Layout 1 | `679f7efbd315`  |
| 1866   | Layout 1 | `679f7efbd315`  |
| 1862   | Layout 1 | `679f7efbd315`  |
| 1854   | Layout 1 | `679f7efbd315`  |
| 1846   | Layout 1 | `679f7efbd315`  |
| 1838   | Layout 1 | `679f7efbd315`  |
| 1832   | Layout 1 | `679f7efbd315`  |
| 1826   | Layout 1 | `679f7efbd315`  |
| 1822   | Layout 1 | `679f7efbd315`  |
| 1818   | Layout 1 | `679f7efbd315`  |
| 1804   | Layout 1 | `679f7efbd315`  |
| 1794   | Layout 1 | `679f7efbd315`  |
| 1790   | Layout 1 | `679f7efbd315`  |
| 1784   | Layout 1 | `679f7efbd315`  |
| 1774   | Layout 1 | `679f7efbd315`  |
| 1771   | Layout 1 | `679f7efbd315`  |
| 1762   | Layout 1 | `679f7efbd315`  |
| 1759   | Layout 1 | `679f7efbd315`  |
| 1754   | Layout 1 | `679f7efbd315`  |
| 1749   | Layout 1 | `679f7efbd315`  |
| 1743   | Layout 1 | `679f7efbd315`  |
| 1737   | Layout 1 | `679f7efbd315`  |
| 1731   | Layout 1 | `679f7efbd315`  |
| 1725   | Layout 1 | `679f7efbd315`  |
| 1717   | Layout 1 | `679f7efbd315`  |
| 1710   | No file  | `679f7efbd315`  |
| 1704   | No file  | `679f7efbd315`  |
| 1698   | Layout 5 | `679f7efbd315`  |
| 1690   | Layout 5 | `679f7efbd315`  |
| 1685   | Layout 5 | `679f7efbd315`  |
| 1680   | Layout 5 | `679f7efbd315`  |
| 1674   | No file  | `679f7efbd315`  |
| 1668   | No file  | `679f7efbd315`  |
| 1659   | No file  | `679f7efbd315`  |
| 1649   | No file  | `679f7efbd315`  |
| 1642   | No file  | `679f7efbd315`  |
| 1636   | No file  | `679f7efbd315`  |
| 1628   | No file  | `679f7efbd315`  |
| 1622   | No file  | `679f7efbd315`  |
| 1614   | No file  | `679f7efbd315`  |
| 1608   | No file  | `679f7efbd315`  |
| 1602   | No file  | `679f7efbd315`  |
| 1598   | No file  | `679f7efbd315`  |
| 1594   | No file  | `679f7efbd315`  |
| 1590   | No file  | `679f7efbd315`  |
| 1587   | No file  | `679f7efbd315`  |
| 1584   | No file  | `679f7efbd315`  |
| 1579   | No file  | `679f7efbd315`  |
| 1572   | No file  | `679f7efbd315`  |
| 1565   | No file  | `679f7efbd315`  |
| 1559   | No file  | `679f7efbd315`  |
| 1554   | No file  | `679f7efbd315`  |
| 1547   | No file  | `679f7efbd315`  |
| 1537   | No file  | `679f7efbd315`  |
| 1529   | No file  | `679f7efbd315`  |
| 1524   | No file  | `679f7efbd315`  |
| 1519   | No file  | `679f7efbd315`  |
| 1509   | No file  | `679f7efbd315`  |
| 1506   | No file  | `679f7efbd315`  |
| 1504   | No file  | `679f7efbd315`  |
| 1500   | No file  | `679f7efbd315`  |
| 1493   | No file  | `679f7efbd315`  |
| 1489   | No file  | `679f7efbd315`  |
| 1485   | No file  | `679f7efbd315`  |
| 1481   | No file  | `679f7efbd315`  |
| 1474   | No file  | `679f7efbd315`  |
| 1466   | No file  | `679f7efbd315`  |
| 1462   | No file  | `679f7efbd315`  |
| 1459   | No file  | `679f7efbd315`  |
| 1453   | No file  | `679f7efbd315`  |
| 1450   | No file  | `679f7efbd315`  |
| 1445   | No file  | `679f7efbd315`  |
| 1439   | No file  | `679f7efbd315`  |
| 1433   | No file  | `679f7efbd315`  |
| 1430   | No file  | `679f7efbd315`  |
| 1426   | No file  | `679f7efbd315`  |
| 1421   | No file  | `679f7efbd315`  |
| 1417   | No file  | `679f7efbd315`  |
| 1416   | No file  | `679f7efbd315`  |
| 1409   | No file  | `679f7efbd315`  |
| 1405   | No file  | `679f7efbd315`  |
| 1401   | No file  | `679f7efbd315`  |
| 1396   | No file  | `679f7efbd315`  |
| 1391   | No file  | `679f7efbd315`  |
| 1390   | No file  | `679f7efbd315`  |
| 1386   | No file  | `679f7efbd315`  |
| 1381   | No file  | `679f7efbd315`  |
| 1379   | No file  | `679f7efbd315`  |
| 1372   | No file  | `679f7efbd315`  |
| 1366   | No file  | `679f7efbd315`  |
| 1364   | No file  | `679f7efbd315`  |
| 1363   | No file  | `679f7efbd315`  |
| 1360   | No file  | `679f7efbd315`  |
| 1358   | No file  | `679f7efbd315`  |
| 1355   | No file  | `679f7efbd315`  |
| 1351   | No file  | `679f7efbd315`  |
| 1348   | No file  | `679f7efbd315`  |
| 1346   | No file  | `679f7efbd315`  |
| 1341   | No file  | `679f7efbd315`  |
| 1340   | No file  | `679f7efbd315`  |
| 1338   | No file  | `679f7efbd315`  |
| 1335   | No file  | `679f7efbd315`  |
| 1333   | No file  | `679f7efbd315`  |
| 1329   | No file  | `679f7efbd315`  |
| 1327   | No file  | `679f7efbd315`  |
| 1324   | No file  | `679f7efbd315`  |
| 1321   | No file  | `679f7efbd315`  |
| 1319   | No file  | `679f7efbd315`  |
| 1318   | No file  | `679f7efbd315`  |
| 1316   | No file  | `679f7efbd315`  |
| 1313   | No file  | `679f7efbd315`  |
| 1311   | No file  | `679f7efbd315`  |
| 1309   | No file  | `679f7efbd315`  |
| 1304   | No file  | `679f7efbd315`  |
| 1292   | No file  | `679f7efbd315`  |
| 1286   | No file  | `679f7efbd315`  |
| 1280   | No file  | `679f7efbd315`  |
| 1276   | No file  | `679f7efbd315`  |
| 1267   | No file  | `679f7efbd315`  |
| 1261   | No file  | `679f7efbd315`  |
| 1256   | No file  | `679f7efbd315`  |
| 1250   | No file  | `679f7efbd315`  |
| 1246   | No file  | `679f7efbd315`  |
| 1239   | No file  | `679f7efbd315`  |
| 1230   | No file  | `679f7efbd315`  |
| 1226   | No file  | `679f7efbd315`  |
| 1220   | No file  | `679f7efbd315`  |
| 1217   | No file  | `679f7efbd315`  |
| 1211   | No file  | `679f7efbd315`  |
| 1210   | No file  | `679f7efbd315`  |
| 1208   | No file  | `679f7efbd315`  |
| 1203   | No file  | `679f7efbd315`  |
| 1197   | No file  | `679f7efbd315`  |
| 1194   | No file  | `679f7efbd315`  |
| 1192   | No file  | `679f7efbd315`  |
| 1187   | No file  | `679f7efbd315`  |
| 1183   | No file  | `679f7efbd315`  |
| 1177   | No file  | `679f7efbd315`  |
| 1173   | No file  | `679f7efbd315`  |
| 1167   | No file  | `679f7efbd315`  |
| 1164   | No file  | `679f7efbd315`  |
| 1156   | No file  | `679f7efbd315`  |
| 1149   | No file  | `679f7efbd315`  |
| 1144   | No file  | `679f7efbd315`  |
| 1137   | No file  | `679f7efbd315`  |
| 1132   | No file  | `679f7efbd315`  |
| 1127   | No file  | `679f7efbd315`  |
| 1122   | No file  | `679f7efbd315`  |
| 1118   | No file  | `679f7efbd315`  |
| 1114   | No file  | `679f7efbd315`  |
| 1109   | No file  | `679f7efbd315`  |
| 1102   | No file  | `679f7efbd315`  |
| 1096   | No file  | `679f7efbd315`  |
| 1088   | No file  | `679f7efbd315`  |
| 1081   | No file  | `679f7efbd315`  |
| 1076   | No file  | `679f7efbd315`  |
| 1069   | No file  | `679f7efbd315`  |
| 1064   | No file  | `679f7efbd315`  |
| 1058   | No file  | `679f7efbd315`  |
| 1051   | No file  | `679f7efbd315`  |
| 1044   | No file  | `679f7efbd315`  |
| 1036   | No file  | `679f7efbd315`  |
| 1026   | No file  | `679f7efbd315`  |
| 1016   | No file  | `679f7efbd315`  |
| 1009   | No file  | `679f7efbd315`  |
| 1005   | No file  | `679f7efbd315`  |
| 1000   | No file  | `679f7efbd315`  |
| 998    | No file  | `679f7efbd315`  |
| 990    | No file  | `679f7efbd315`  |
| 979    | No file  | `679f7efbd315`  |
| 972    | No file  | `679f7efbd315`  |
| 963    | No file  | `679f7efbd315`  |
| 955    | No file  | `679f7efbd315`  |
| 946    | No file  | `679f7efbd315`  |
| 938    | No file  | `679f7efbd315`  |
| 927    | No file  | `679f7efbd315`  |
| 911    | No file  | `679f7efbd315`  |
| 904    | No file  | `679f7efbd315`  |
| 899    | No file  | `679f7efbd315`  |
| 894    | No file  | `679f7efbd315`  |
| 885    | No file  | `679f7efbd315`  |
| 879    | No file  | `679f7efbd315`  |
| 872    | No file  | `679f7efbd315`  |
| 864    | No file  | `679f7efbd315`  |
| 855    | No file  | `679f7efbd315`  |
| 853    | No file  | `679f7efbd315`  |
| 845    | No file  | `679f7efbd315`  |
| 837    | No file  | `679f7efbd315`  |
| 829    | No file  | `679f7efbd315`  |
| 822    | No file  | `679f7efbd315`  |
| 814    | No file  | `679f7efbd315`  |
| 805    | No file  | `679f7efbd315`  |
| 794    | No file  | `679f7efbd315`  |
| 787    | No file  | `679f7efbd315`  |
| 780    | No file  | `679f7efbd315`  |
| 771    | No file  | `679f7efbd315`  |
| 760    | No file  | `679f7efbd315`  |
| 748    | No file  | `679f7efbd315`  |
| 741    | No file  | `679f7efbd315`  |
| 736    | No file  | `679f7efbd315`  |
| 731    | No file  | `679f7efbd315`  |
| 723    | No file  | `679f7efbd315`  |
| 711    | No file  | `679f7efbd315`  |
| 707    | No file  | `679f7efbd315`  |
| 697    | No file  | `679f7efbd315`  |
| 689    | No file  | `679f7efbd315`  |
| 683    | No file  | `679f7efbd315`  |
| 678    | No file  | `679f7efbd315`  |
| 670    | No file  | `679f7efbd315`  |
| 661    | No file  | `679f7efbd315`  |
| 656    | No file  | `679f7efbd315`  |
| 652    | No file  | `679f7efbd315`  |
| 643    | No file  | `679f7efbd315`  |
| 637    | No file  | `679f7efbd315`  |
| 630    | No file  | `679f7efbd315`  |
| 627    | No file  | `679f7efbd315`  |
| 621    | No file  | `679f7efbd315`  |
| 617    | No file  | `679f7efbd315`  |
| 615    | No file  | `679f7efbd315`  |
| 606    | No file  | `679f7efbd315`  |
| 599    | No file  | `679f7efbd315`  |
| 592    | No file  | `679f7efbd315`  |
| 586    | No file  | `679f7efbd315`  |
| 577    | No file  | `679f7efbd315`  |
| 569    | No file  | `679f7efbd315`  |
| 561    | No file  | `679f7efbd315`  |
| 554    | No file  | `679f7efbd315`  |
| 542    | No file  | `679f7efbd315`  |
| 532    | No file  | `679f7efbd315`  |
| 531    | No file  | `679f7efbd315`  |
| 526    | No file  | `679f7efbd315`  |
| 521    | No file  | `679f7efbd315`  |
| 517    | No file  | `679f7efbd315`  |
| 510    | No file  | `679f7efbd315`  |
| 508    | No file  | `679f7efbd315`  |
| 504    | No file  | `679f7efbd315`  |
| 497    | No file  | `679f7efbd315`  |
| 491    | No file  | `679f7efbd315`  |
| 485    | No file  | `679f7efbd315`  |
| 478    | No file  | `679f7efbd315`  |
| 472    | No file  | `679f7efbd315`  |
| 466    | No file  | `679f7efbd315`  |
| 457    | No file  | `679f7efbd315`  |
| 452    | No file  | `679f7efbd315`  |
| 449    | No file  | `679f7efbd315`  |
| 435    | No file  | `679f7efbd315`  |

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
| `+0x9C` | i32               | unknown_9c           | |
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
| `+0x9C` | i32       | unknown_9c              | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open |
| `+0xA0` | u32       | max_fever_point         | |
| `+0xA4` | u32       | add_fever_point         | |
| `+0xA8` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xA9` | u8        | season_no               | |
| `+0xAA` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xAE` | i64       | explore_exp             | |

## Layout 2

The Reward Entry is 186 bytes: it has `family_stat_point` and `bonus_money_rate`
in place of `unknown_9c`.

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
`GrowthPass_UI_Category` sheet of a private server's `DataSheets.bexcel` on
client 1784. The name, the icon, the items with their counts and the clear
counts equal the file on all 8 records. `quest_chain_id` is the sheet's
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
