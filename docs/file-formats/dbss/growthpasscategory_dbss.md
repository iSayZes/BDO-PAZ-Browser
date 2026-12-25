# `growthpasscategory.dbss` Format

## Purpose

The tabs of the Growth Pass window (`panel_window_growthpass*.luac`): per category a key, a Korean name, an icon texture key and the quest chain its grid holds.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes | Records                                  | Row bytes                 |
| ------ | -------------- | ------------------------------- | ----- | ---------------------------------------- | ------------------------- |
| 5      | 1680 and later | `growthpasscategory.dbss`       | 251   | 2 Record Body, 2 Record                  | 87 to 152, 120 on average |
| 5      | 1680 and later | `growthpasscategoryoffset.dbss` | 28    | 2 Offset Row                             | 12                        |
| 4      | 2923 to 3412   | `growthpasscategory.dbss`       | 8,009 | 40 Reward Entry, 8 Record Body, 8 Record | 178                       |
| 4      | 2923 to 3412   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |
| 3      | 2583 to 2919   | `growthpasscategory.dbss`       | 8,169 | 40 Reward Entry, 8 Record Body, 8 Record | 182                       |
| 3      | 2583 to 2919   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |
| 2      | 2553 to 2575   | `growthpasscategory.dbss`       | 8,329 | 40 Reward Entry, 8 Record Body, 8 Record | 186                       |
| 2      | 2553 to 2575   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |
| 1      | 1717 to 2545   | `growthpasscategory.dbss`       | 8,409 | 40 Reward Entry, 8 Record Body, 8 Record | 188                       |
| 1      | 1717 to 2545   | `growthpasscategoryoffset.dbss` | 100   | 8 Offset Row                             | 12                        |

| Layout | File                            | Known            | Unknown      |
| ------ | ------------------------------- | ---------------- | ------------ |
| 5      | `growthpasscategory.dbss`       | 211 B (84.1%)    | 40 B (15.9%) |
| 5      | `growthpasscategoryoffset.dbss` | 28 B (100.0%)    | 0 B (0.0%)   |
| 4      | `growthpasscategory.dbss`       | 7,849 B (98.0%)  | 160 B (2.0%) |
| 4      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)   |
| 3      | `growthpasscategory.dbss`       | 8,009 B (98.0%)  | 160 B (2.0%) |
| 3      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)   |
| 2      | `growthpasscategory.dbss`       | 8,329 B (100.0%) | 0 B (0.0%)   |
| 2      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)   |
| 1      | `growthpasscategory.dbss`       | 8,409 B (100.0%) | 0 B (0.0%)   |
| 1      | `growthpasscategoryoffset.dbss` | 100 B (100.0%)   | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3537   | Layout 5 | `d44e28fdc2c6`  |
| 3483   | Layout 5 | `baa131892627`  |
| 3482   | Layout 5 | `d44e28fdc2c6`  |
| 3474   | Layout 5 | `d44e28fdc2c6`  |
| 3473   | Layout 5 | `d44e28fdc2c6`  |
| 3464   | Layout 5 | `d44e28fdc2c6`  |
| 3458   | Layout 5 | `d44e28fdc2c6`  |
| 3454   | Layout 5 | `d44e28fdc2c6`  |
| 3444   | Layout 5 | `d44e28fdc2c6`  |
| 3435   | Layout 5 | `d44e28fdc2c6`  |
| 3426   | Layout 5 | `d44e28fdc2c6`  |
| 3418   | Layout 5 | `d44e28fdc2c6`  |
| 3412   | Layout 4 | `d44e28fdc2c6`  |
| 3402   | Layout 4 | `d44e28fdc2c6`  |
| 3396   | Layout 4 | `d44e28fdc2c6`  |
| 3387   | Layout 4 | `d44e28fdc2c6`  |
| 3381   | Layout 4 | `d44e28fdc2c6`  |
| 3373   | Layout 4 | `d44e28fdc2c6`  |
| 3364   | Layout 4 | `d44e28fdc2c6`  |
| 3356   | Layout 4 | `d44e28fdc2c6`  |
| 3349   | Layout 4 | `d44e28fdc2c6`  |
| 3342   | Layout 4 | `d44e28fdc2c6`  |
| 3335   | Layout 4 | `d44e28fdc2c6`  |
| 3326   | Layout 4 | `d44e28fdc2c6`  |
| 3321   | Layout 4 | `d44e28fdc2c6`  |
| 3314   | Layout 4 | `d44e28fdc2c6`  |
| 3303   | Layout 4 | `d44e28fdc2c6`  |
| 3302   | Layout 4 | `d44e28fdc2c6`  |
| 3293   | Layout 4 | `d44e28fdc2c6`  |
| 3283   | Layout 4 | `d44e28fdc2c6`  |
| 3275   | Layout 4 | `d44e28fdc2c6`  |
| 3267   | Layout 4 | `d44e28fdc2c6`  |
| 3258   | Layout 4 | `d44e28fdc2c6`  |
| 3251   | Layout 4 | `d44e28fdc2c6`  |
| 3242   | Layout 4 | `d44e28fdc2c6`  |
| 3235   | Layout 4 | `d44e28fdc2c6`  |
| 3229   | Layout 4 | `d44e28fdc2c6`  |
| 3212   | Layout 4 | `d44e28fdc2c6`  |
| 3203   | Layout 4 | `d44e28fdc2c6`  |
| 3193   | Layout 4 | `d44e28fdc2c6`  |
| 3186   | Layout 4 | `d44e28fdc2c6`  |
| 3177   | Layout 4 | `d44e28fdc2c6`  |
| 3169   | Layout 4 | `d44e28fdc2c6`  |
| 3158   | Layout 4 | `d44e28fdc2c6`  |
| 3151   | Layout 4 | `d44e28fdc2c6`  |
| 3144   | Layout 4 | `d44e28fdc2c6`  |
| 3133   | Layout 4 | `d44e28fdc2c6`  |
| 3125   | Layout 4 | `d44e28fdc2c6`  |
| 3118   | Layout 4 | `d44e28fdc2c6`  |
| 3111   | Layout 4 | `d44e28fdc2c6`  |
| 3103   | Layout 4 | `d44e28fdc2c6`  |
| 3095   | Layout 4 | `d44e28fdc2c6`  |
| 3086   | Layout 4 | `d44e28fdc2c6`  |
| 3072   | Layout 4 | `d44e28fdc2c6`  |
| 3062   | Layout 4 | `d44e28fdc2c6`  |
| 3052   | Layout 4 | `d44e28fdc2c6`  |
| 3045   | Layout 4 | `d44e28fdc2c6`  |
| 3037   | Layout 4 | `d44e28fdc2c6`  |
| 3030   | Layout 4 | `d44e28fdc2c6`  |
| 3021   | Layout 4 | `d44e28fdc2c6`  |
| 3012   | Layout 4 | `d44e28fdc2c6`  |
| 3002   | Layout 4 | `d44e28fdc2c6`  |
| 2995   | Layout 4 | `d44e28fdc2c6`  |
| 2987   | Layout 4 | `d44e28fdc2c6`  |
| 2978   | Layout 4 | `d44e28fdc2c6`  |
| 2970   | Layout 4 | `d44e28fdc2c6`  |
| 2959   | Layout 4 | `d44e28fdc2c6`  |
| 2951   | Layout 4 | `d44e28fdc2c6`  |
| 2942   | Layout 4 | `d44e28fdc2c6`  |
| 2935   | Layout 4 | `d44e28fdc2c6`  |
| 2932   | Layout 4 | `d44e28fdc2c6`  |
| 2923   | Layout 4 | `d44e28fdc2c6`  |
| 2919   | Layout 3 | `d44e28fdc2c6`  |
| 2907   | Layout 3 | `d44e28fdc2c6`  |
| 2900   | Layout 3 | `d44e28fdc2c6`  |
| 2891   | Layout 3 | `d44e28fdc2c6`  |
| 2882   | Layout 3 | `d44e28fdc2c6`  |
| 2872   | Layout 3 | `d44e28fdc2c6`  |
| 2863   | Layout 3 | `d44e28fdc2c6`  |
| 2855   | Layout 3 | `d44e28fdc2c6`  |
| 2849   | Layout 3 | `d44e28fdc2c6`  |
| 2844   | Layout 3 | `d44e28fdc2c6`  |
| 2834   | Layout 3 | `d44e28fdc2c6`  |
| 2825   | Layout 3 | `d44e28fdc2c6`  |
| 2819   | Layout 3 | `d44e28fdc2c6`  |
| 2811   | Layout 3 | `d44e28fdc2c6`  |
| 2803   | Layout 3 | `d44e28fdc2c6`  |
| 2794   | Layout 3 | `d44e28fdc2c6`  |
| 2783   | Layout 3 | `d44e28fdc2c6`  |
| 2774   | Layout 3 | `d44e28fdc2c6`  |
| 2765   | Layout 3 | `d44e28fdc2c6`  |
| 2756   | Layout 3 | `d44e28fdc2c6`  |
| 2750   | Layout 3 | `d44e28fdc2c6`  |
| 2743   | Layout 3 | `d44e28fdc2c6`  |
| 2736   | Layout 3 | `d44e28fdc2c6`  |
| 2726   | Layout 3 | `d44e28fdc2c6`  |
| 2717   | Layout 3 | `d44e28fdc2c6`  |
| 2709   | Layout 3 | `d44e28fdc2c6`  |
| 2703   | Layout 3 | `d44e28fdc2c6`  |
| 2695   | Layout 3 | `d44e28fdc2c6`  |
| 2684   | Layout 3 | `d44e28fdc2c6`  |
| 2672   | Layout 3 | `d44e28fdc2c6`  |
| 2665   | Layout 3 | `d44e28fdc2c6`  |
| 2657   | Layout 3 | `d44e28fdc2c6`  |
| 2649   | Layout 3 | `d44e28fdc2c6`  |
| 2644   | Layout 3 | `d44e28fdc2c6`  |
| 2637   | Layout 3 | `d44e28fdc2c6`  |
| 2629   | Layout 3 | `d44e28fdc2c6`  |
| 2619   | Layout 3 | `d44e28fdc2c6`  |
| 2612   | Layout 3 | `d44e28fdc2c6`  |
| 2606   | Layout 3 | `d44e28fdc2c6`  |
| 2602   | Layout 3 | `d44e28fdc2c6`  |
| 2601   | Layout 3 | `d44e28fdc2c6`  |
| 2592   | Layout 3 | `d44e28fdc2c6`  |
| 2583   | Layout 3 | `d44e28fdc2c6`  |
| 2575   | Layout 2 | `d44e28fdc2c6`  |
| 2567   | Layout 2 | `d44e28fdc2c6`  |
| 2560   | Layout 2 | `d44e28fdc2c6`  |
| 2553   | Layout 2 | `d44e28fdc2c6`  |
| 2545   | Layout 1 | `d44e28fdc2c6`  |
| 2538   | Layout 1 | `d44e28fdc2c6`  |
| 2529   | Layout 1 | `d44e28fdc2c6`  |
| 2519   | Layout 1 | `d44e28fdc2c6`  |
| 2513   | Layout 1 | `d44e28fdc2c6`  |
| 2510   | Layout 1 | `d44e28fdc2c6`  |
| 2507   | Layout 1 | `d44e28fdc2c6`  |
| 2503   | Layout 1 | `d44e28fdc2c6`  |
| 2498   | Layout 1 | `d44e28fdc2c6`  |
| 2492   | Layout 1 | `d44e28fdc2c6`  |
| 2487   | Layout 1 | `d44e28fdc2c6`  |
| 2480   | Layout 1 | `d44e28fdc2c6`  |
| 2474   | Layout 1 | `d44e28fdc2c6`  |
| 2468   | Layout 1 | `d44e28fdc2c6`  |
| 2460   | Layout 1 | `d44e28fdc2c6`  |
| 2453   | Layout 1 | `d44e28fdc2c6`  |
| 2444   | Layout 1 | `d44e28fdc2c6`  |
| 2438   | Layout 1 | `d44e28fdc2c6`  |
| 2434   | Layout 1 | `d44e28fdc2c6`  |
| 2429   | Layout 1 | `d44e28fdc2c6`  |
| 2421   | Layout 1 | `d44e28fdc2c6`  |
| 2414   | Layout 1 | `d44e28fdc2c6`  |
| 2407   | Layout 1 | `d44e28fdc2c6`  |
| 2401   | Layout 1 | `d44e28fdc2c6`  |
| 2397   | Layout 1 | `d44e28fdc2c6`  |
| 2393   | Layout 1 | `d44e28fdc2c6`  |
| 2384   | Layout 1 | `d44e28fdc2c6`  |
| 2378   | Layout 1 | `d44e28fdc2c6`  |
| 2372   | Layout 1 | `d44e28fdc2c6`  |
| 2358   | Layout 1 | `d44e28fdc2c6`  |
| 2352   | Layout 1 | `d44e28fdc2c6`  |
| 2347   | Layout 1 | `d44e28fdc2c6`  |
| 2343   | Layout 1 | `d44e28fdc2c6`  |
| 2335   | Layout 1 | `d44e28fdc2c6`  |
| 2327   | Layout 1 | `d44e28fdc2c6`  |
| 2324   | Layout 1 | `d44e28fdc2c6`  |
| 2319   | Layout 1 | `d44e28fdc2c6`  |
| 2313   | Layout 1 | `d44e28fdc2c6`  |
| 2308   | Layout 1 | `d44e28fdc2c6`  |
| 2302   | Layout 1 | `d44e28fdc2c6`  |
| 2295   | Layout 1 | `d44e28fdc2c6`  |
| 2290   | Layout 1 | `d44e28fdc2c6`  |
| 2284   | Layout 1 | `d44e28fdc2c6`  |
| 2276   | Layout 1 | `d44e28fdc2c6`  |
| 2269   | Layout 1 | `d44e28fdc2c6`  |
| 2259   | Layout 1 | `d44e28fdc2c6`  |
| 2250   | Layout 1 | `d44e28fdc2c6`  |
| 2243   | Layout 1 | `d44e28fdc2c6`  |
| 2235   | Layout 1 | `d44e28fdc2c6`  |
| 2229   | Layout 1 | `d44e28fdc2c6`  |
| 2224   | Layout 1 | `d44e28fdc2c6`  |
| 2218   | Layout 1 | `d44e28fdc2c6`  |
| 2215   | Layout 1 | `d44e28fdc2c6`  |
| 2207   | Layout 1 | `d44e28fdc2c6`  |
| 2203   | Layout 1 | `d44e28fdc2c6`  |
| 2196   | Layout 1 | `d44e28fdc2c6`  |
| 2192   | Layout 1 | `d44e28fdc2c6`  |
| 2189   | Layout 1 | `d44e28fdc2c6`  |
| 2183   | Layout 1 | `d44e28fdc2c6`  |
| 2179   | Layout 1 | `d44e28fdc2c6`  |
| 2171   | Layout 1 | `d44e28fdc2c6`  |
| 2163   | Layout 1 | `d44e28fdc2c6`  |
| 2156   | Layout 1 | `d44e28fdc2c6`  |
| 2151   | Layout 1 | `d44e28fdc2c6`  |
| 2147   | Layout 1 | `d44e28fdc2c6`  |
| 2142   | Layout 1 | `d44e28fdc2c6`  |
| 2138   | Layout 1 | `d44e28fdc2c6`  |
| 2134   | Layout 1 | `d44e28fdc2c6`  |
| 2130   | Layout 1 | `d44e28fdc2c6`  |
| 2122   | Layout 1 | `d44e28fdc2c6`  |
| 2107   | Layout 1 | `d44e28fdc2c6`  |
| 2098   | Layout 1 | `d44e28fdc2c6`  |
| 2089   | Layout 1 | `d44e28fdc2c6`  |
| 2081   | Layout 1 | `d44e28fdc2c6`  |
| 2073   | Layout 1 | `d44e28fdc2c6`  |
| 2067   | Layout 1 | `d44e28fdc2c6`  |
| 2063   | Layout 1 | `d44e28fdc2c6`  |
| 2059   | Layout 1 | `d44e28fdc2c6`  |
| 2052   | Layout 1 | `d44e28fdc2c6`  |
| 2044   | Layout 1 | `d44e28fdc2c6`  |
| 2039   | Layout 1 | `d44e28fdc2c6`  |
| 2032   | Layout 1 | `d44e28fdc2c6`  |
| 2025   | Layout 1 | `d44e28fdc2c6`  |
| 2011   | Layout 1 | `d44e28fdc2c6`  |
| 2005   | Layout 1 | `d44e28fdc2c6`  |
| 2000   | Layout 1 | `d44e28fdc2c6`  |
| 1996   | Layout 1 | `d44e28fdc2c6`  |
| 1991   | Layout 1 | `d44e28fdc2c6`  |
| 1985   | Layout 1 | `d44e28fdc2c6`  |
| 1980   | Layout 1 | `d44e28fdc2c6`  |
| 1969   | Layout 1 | `d44e28fdc2c6`  |
| 1964   | Layout 1 | `d44e28fdc2c6`  |
| 1958   | Layout 1 | `d44e28fdc2c6`  |
| 1950   | Layout 1 | `d44e28fdc2c6`  |
| 1945   | Layout 1 | `d44e28fdc2c6`  |
| 1937   | Layout 1 | `d44e28fdc2c6`  |
| 1933   | Layout 1 | `d44e28fdc2c6`  |
| 1927   | Layout 1 | `d44e28fdc2c6`  |
| 1921   | Layout 1 | `d44e28fdc2c6`  |
| 1914   | Layout 1 | `d44e28fdc2c6`  |
| 1908   | Layout 1 | `d44e28fdc2c6`  |
| 1897   | Layout 1 | `d44e28fdc2c6`  |
| 1892   | Layout 1 | `d44e28fdc2c6`  |
| 1886   | Layout 1 | `d44e28fdc2c6`  |
| 1881   | Layout 1 | `d44e28fdc2c6`  |
| 1871   | Layout 1 | `d44e28fdc2c6`  |
| 1866   | Layout 1 | `d44e28fdc2c6`  |
| 1862   | Layout 1 | `d44e28fdc2c6`  |
| 1854   | Layout 1 | `d44e28fdc2c6`  |
| 1846   | Layout 1 | `d44e28fdc2c6`  |
| 1838   | Layout 1 | `d44e28fdc2c6`  |
| 1832   | Layout 1 | `d44e28fdc2c6`  |
| 1826   | Layout 1 | `d44e28fdc2c6`  |
| 1822   | Layout 1 | `d44e28fdc2c6`  |
| 1818   | Layout 1 | `d44e28fdc2c6`  |
| 1804   | Layout 1 | `d44e28fdc2c6`  |
| 1794   | Layout 1 | `d44e28fdc2c6`  |
| 1790   | Layout 1 | `d44e28fdc2c6`  |
| 1784   | Layout 1 | `d44e28fdc2c6`  |
| 1774   | Layout 1 | `d44e28fdc2c6`  |
| 1771   | Layout 1 | `d44e28fdc2c6`  |
| 1762   | Layout 1 | `d44e28fdc2c6`  |
| 1759   | Layout 1 | `d44e28fdc2c6`  |
| 1754   | Layout 1 | `d44e28fdc2c6`  |
| 1749   | Layout 1 | `d44e28fdc2c6`  |
| 1743   | Layout 1 | `d44e28fdc2c6`  |
| 1737   | Layout 1 | `d44e28fdc2c6`  |
| 1731   | Layout 1 | `d44e28fdc2c6`  |
| 1725   | Layout 1 | `d44e28fdc2c6`  |
| 1717   | Layout 1 | `d44e28fdc2c6`  |
| 1710   | No file  | `d44e28fdc2c6`  |
| 1704   | No file  | `d44e28fdc2c6`  |
| 1698   | Layout 5 | `d44e28fdc2c6`  |
| 1690   | Layout 5 | `d44e28fdc2c6`  |
| 1685   | Layout 5 | `d44e28fdc2c6`  |
| 1680   | Layout 5 | `d44e28fdc2c6`  |
| 1674   | No file  | `d44e28fdc2c6`  |
| 1668   | No file  | `d44e28fdc2c6`  |
| 1659   | No file  | `d44e28fdc2c6`  |
| 1649   | No file  | `d44e28fdc2c6`  |
| 1642   | No file  | `d44e28fdc2c6`  |
| 1636   | No file  | `d44e28fdc2c6`  |
| 1628   | No file  | `d44e28fdc2c6`  |
| 1622   | No file  | `d44e28fdc2c6`  |
| 1614   | No file  | `d44e28fdc2c6`  |
| 1608   | No file  | `d44e28fdc2c6`  |
| 1602   | No file  | `d44e28fdc2c6`  |
| 1598   | No file  | `d44e28fdc2c6`  |
| 1594   | No file  | `d44e28fdc2c6`  |
| 1590   | No file  | `d44e28fdc2c6`  |
| 1587   | No file  | `d44e28fdc2c6`  |
| 1584   | No file  | `d44e28fdc2c6`  |
| 1579   | No file  | `d44e28fdc2c6`  |
| 1572   | No file  | `d44e28fdc2c6`  |
| 1565   | No file  | `d44e28fdc2c6`  |
| 1559   | No file  | `d44e28fdc2c6`  |
| 1554   | No file  | `d44e28fdc2c6`  |
| 1547   | No file  | `d44e28fdc2c6`  |
| 1537   | No file  | `d44e28fdc2c6`  |
| 1529   | No file  | `d44e28fdc2c6`  |
| 1524   | No file  | `d44e28fdc2c6`  |
| 1519   | No file  | `d44e28fdc2c6`  |
| 1509   | No file  | `d44e28fdc2c6`  |
| 1506   | No file  | `d44e28fdc2c6`  |
| 1504   | No file  | `d44e28fdc2c6`  |
| 1500   | No file  | `d44e28fdc2c6`  |
| 1493   | No file  | `d44e28fdc2c6`  |
| 1489   | No file  | `d44e28fdc2c6`  |
| 1485   | No file  | `d44e28fdc2c6`  |
| 1481   | No file  | `d44e28fdc2c6`  |
| 1474   | No file  | `d44e28fdc2c6`  |
| 1466   | No file  | `d44e28fdc2c6`  |
| 1462   | No file  | `d44e28fdc2c6`  |
| 1459   | No file  | `d44e28fdc2c6`  |
| 1453   | No file  | `d44e28fdc2c6`  |
| 1450   | No file  | `d44e28fdc2c6`  |
| 1445   | No file  | `d44e28fdc2c6`  |
| 1439   | No file  | `d44e28fdc2c6`  |
| 1433   | No file  | `d44e28fdc2c6`  |
| 1430   | No file  | `d44e28fdc2c6`  |
| 1426   | No file  | `d44e28fdc2c6`  |
| 1421   | No file  | `d44e28fdc2c6`  |
| 1417   | No file  | `d44e28fdc2c6`  |
| 1416   | No file  | `d44e28fdc2c6`  |
| 1409   | No file  | `d44e28fdc2c6`  |
| 1405   | No file  | `d44e28fdc2c6`  |
| 1401   | No file  | `d44e28fdc2c6`  |
| 1396   | No file  | `d44e28fdc2c6`  |
| 1391   | No file  | `d44e28fdc2c6`  |
| 1390   | No file  | `d44e28fdc2c6`  |
| 1386   | No file  | `d44e28fdc2c6`  |
| 1381   | No file  | `d44e28fdc2c6`  |
| 1379   | No file  | `d44e28fdc2c6`  |
| 1372   | No file  | `d44e28fdc2c6`  |
| 1366   | No file  | `d44e28fdc2c6`  |
| 1364   | No file  | `d44e28fdc2c6`  |
| 1363   | No file  | `d44e28fdc2c6`  |
| 1360   | No file  | `d44e28fdc2c6`  |
| 1358   | No file  | `d44e28fdc2c6`  |
| 1355   | No file  | `d44e28fdc2c6`  |
| 1351   | No file  | `d44e28fdc2c6`  |
| 1348   | No file  | `d44e28fdc2c6`  |
| 1346   | No file  | `d44e28fdc2c6`  |
| 1341   | No file  | `d44e28fdc2c6`  |
| 1340   | No file  | `d44e28fdc2c6`  |
| 1338   | No file  | `d44e28fdc2c6`  |
| 1335   | No file  | `d44e28fdc2c6`  |
| 1333   | No file  | `d44e28fdc2c6`  |
| 1329   | No file  | `d44e28fdc2c6`  |
| 1327   | No file  | `d44e28fdc2c6`  |
| 1324   | No file  | `d44e28fdc2c6`  |
| 1321   | No file  | `d44e28fdc2c6`  |
| 1319   | No file  | `d44e28fdc2c6`  |
| 1318   | No file  | `d44e28fdc2c6`  |
| 1316   | No file  | `d44e28fdc2c6`  |
| 1313   | No file  | `d44e28fdc2c6`  |
| 1311   | No file  | `d44e28fdc2c6`  |
| 1309   | No file  | `d44e28fdc2c6`  |
| 1304   | No file  | `d44e28fdc2c6`  |
| 1292   | No file  | `d44e28fdc2c6`  |
| 1286   | No file  | `d44e28fdc2c6`  |
| 1280   | No file  | `d44e28fdc2c6`  |
| 1276   | No file  | `d44e28fdc2c6`  |
| 1267   | No file  | `d44e28fdc2c6`  |
| 1261   | No file  | `d44e28fdc2c6`  |
| 1256   | No file  | `d44e28fdc2c6`  |
| 1250   | No file  | `d44e28fdc2c6`  |
| 1246   | No file  | `d44e28fdc2c6`  |
| 1239   | No file  | `d44e28fdc2c6`  |
| 1230   | No file  | `d44e28fdc2c6`  |
| 1226   | No file  | `d44e28fdc2c6`  |
| 1220   | No file  | `d44e28fdc2c6`  |
| 1217   | No file  | `d44e28fdc2c6`  |
| 1211   | No file  | `d44e28fdc2c6`  |
| 1210   | No file  | `d44e28fdc2c6`  |
| 1208   | No file  | `d44e28fdc2c6`  |
| 1203   | No file  | `d44e28fdc2c6`  |
| 1197   | No file  | `d44e28fdc2c6`  |
| 1194   | No file  | `d44e28fdc2c6`  |
| 1192   | No file  | `d44e28fdc2c6`  |
| 1187   | No file  | `d44e28fdc2c6`  |
| 1183   | No file  | `d44e28fdc2c6`  |
| 1177   | No file  | `d44e28fdc2c6`  |
| 1173   | No file  | `d44e28fdc2c6`  |
| 1167   | No file  | `d44e28fdc2c6`  |
| 1164   | No file  | `d44e28fdc2c6`  |
| 1156   | No file  | `d44e28fdc2c6`  |
| 1149   | No file  | `d44e28fdc2c6`  |
| 1144   | No file  | `d44e28fdc2c6`  |
| 1137   | No file  | `d44e28fdc2c6`  |
| 1132   | No file  | `d44e28fdc2c6`  |
| 1127   | No file  | `d44e28fdc2c6`  |
| 1122   | No file  | `d44e28fdc2c6`  |
| 1118   | No file  | `d44e28fdc2c6`  |
| 1114   | No file  | `d44e28fdc2c6`  |
| 1109   | No file  | `d44e28fdc2c6`  |
| 1102   | No file  | `d44e28fdc2c6`  |
| 1096   | No file  | `d44e28fdc2c6`  |
| 1088   | No file  | `d44e28fdc2c6`  |
| 1081   | No file  | `d44e28fdc2c6`  |
| 1076   | No file  | `d44e28fdc2c6`  |
| 1069   | No file  | `d44e28fdc2c6`  |
| 1064   | No file  | `d44e28fdc2c6`  |
| 1058   | No file  | `d44e28fdc2c6`  |
| 1051   | No file  | `d44e28fdc2c6`  |
| 1044   | No file  | `d44e28fdc2c6`  |
| 1036   | No file  | `d44e28fdc2c6`  |
| 1026   | No file  | `d44e28fdc2c6`  |
| 1016   | No file  | `d44e28fdc2c6`  |
| 1009   | No file  | `d44e28fdc2c6`  |
| 1005   | No file  | `d44e28fdc2c6`  |
| 1000   | No file  | `d44e28fdc2c6`  |
| 998    | No file  | `d44e28fdc2c6`  |
| 990    | No file  | `d44e28fdc2c6`  |
| 979    | No file  | `d44e28fdc2c6`  |
| 972    | No file  | `d44e28fdc2c6`  |
| 963    | No file  | `d44e28fdc2c6`  |
| 955    | No file  | `d44e28fdc2c6`  |
| 946    | No file  | `d44e28fdc2c6`  |
| 938    | No file  | `d44e28fdc2c6`  |
| 927    | No file  | `d44e28fdc2c6`  |
| 911    | No file  | `d44e28fdc2c6`  |
| 904    | No file  | `d44e28fdc2c6`  |
| 899    | No file  | `d44e28fdc2c6`  |
| 894    | No file  | `d44e28fdc2c6`  |
| 885    | No file  | `d44e28fdc2c6`  |
| 879    | No file  | `d44e28fdc2c6`  |
| 872    | No file  | `d44e28fdc2c6`  |
| 864    | No file  | `d44e28fdc2c6`  |
| 855    | No file  | `d44e28fdc2c6`  |
| 853    | No file  | `d44e28fdc2c6`  |
| 845    | No file  | `d44e28fdc2c6`  |
| 837    | No file  | `d44e28fdc2c6`  |
| 829    | No file  | `d44e28fdc2c6`  |
| 822    | No file  | `d44e28fdc2c6`  |
| 814    | No file  | `d44e28fdc2c6`  |
| 805    | No file  | `d44e28fdc2c6`  |
| 794    | No file  | `d44e28fdc2c6`  |
| 787    | No file  | `d44e28fdc2c6`  |
| 780    | No file  | `d44e28fdc2c6`  |
| 771    | No file  | `d44e28fdc2c6`  |
| 760    | No file  | `d44e28fdc2c6`  |
| 748    | No file  | `d44e28fdc2c6`  |
| 741    | No file  | `d44e28fdc2c6`  |
| 736    | No file  | `d44e28fdc2c6`  |
| 731    | No file  | `d44e28fdc2c6`  |
| 723    | No file  | `d44e28fdc2c6`  |
| 711    | No file  | `d44e28fdc2c6`  |
| 707    | No file  | `d44e28fdc2c6`  |
| 697    | No file  | `d44e28fdc2c6`  |
| 689    | No file  | `d44e28fdc2c6`  |
| 683    | No file  | `d44e28fdc2c6`  |
| 678    | No file  | `d44e28fdc2c6`  |
| 670    | No file  | `d44e28fdc2c6`  |
| 661    | No file  | `d44e28fdc2c6`  |
| 656    | No file  | `d44e28fdc2c6`  |
| 652    | No file  | `d44e28fdc2c6`  |
| 643    | No file  | `d44e28fdc2c6`  |
| 637    | No file  | `d44e28fdc2c6`  |
| 630    | No file  | `d44e28fdc2c6`  |
| 627    | No file  | `d44e28fdc2c6`  |
| 621    | No file  | `d44e28fdc2c6`  |
| 617    | No file  | `d44e28fdc2c6`  |
| 615    | No file  | `d44e28fdc2c6`  |
| 606    | No file  | `d44e28fdc2c6`  |
| 599    | No file  | `d44e28fdc2c6`  |
| 592    | No file  | `d44e28fdc2c6`  |
| 586    | No file  | `d44e28fdc2c6`  |
| 577    | No file  | `d44e28fdc2c6`  |
| 569    | No file  | `d44e28fdc2c6`  |
| 561    | No file  | `d44e28fdc2c6`  |
| 554    | No file  | `d44e28fdc2c6`  |
| 542    | No file  | `d44e28fdc2c6`  |
| 532    | No file  | `d44e28fdc2c6`  |
| 531    | No file  | `d44e28fdc2c6`  |
| 526    | No file  | `d44e28fdc2c6`  |
| 521    | No file  | `d44e28fdc2c6`  |
| 517    | No file  | `d44e28fdc2c6`  |
| 510    | No file  | `d44e28fdc2c6`  |
| 508    | No file  | `d44e28fdc2c6`  |
| 504    | No file  | `d44e28fdc2c6`  |
| 497    | No file  | `d44e28fdc2c6`  |
| 491    | No file  | `d44e28fdc2c6`  |
| 485    | No file  | `d44e28fdc2c6`  |
| 478    | No file  | `d44e28fdc2c6`  |
| 472    | No file  | `d44e28fdc2c6`  |
| 466    | No file  | `d44e28fdc2c6`  |
| 457    | No file  | `d44e28fdc2c6`  |
| 452    | No file  | `d44e28fdc2c6`  |
| 449    | No file  | `d44e28fdc2c6`  |
| 435    | No file  | `d44e28fdc2c6`  |

<!-- versions:end -->

## Companion Files

| File                            | Required | Role                                                             |
| ------------------------------- | -------- | ---------------------------------------------------------------- |
| `growthpasscategoryoffset.dbss` | Required | `category_key -> (offset, size)` of each record body             |
| `texturestring_combine.xml`     | Optional | Sprite sheet and rectangle of `icon_texture`                     |
| `languagedata_en.loc`           | Optional | Category name, LOC type 107 `str_id1 = category_key`             |

The grid of each category is in [`uigrowthpasslayout.bss`](../bss/uigrowthpasslayout_bss.md), keyed by the same `category_key`.

All multi-byte values are little-endian.

## Layout 5

### File Layout

| Offset  | Type                 | Field        | Notes              |
| ------- | -------------------- | ------------ | ------------------ |
| `+0x00` | u32                  | record_count | `2` on client 3464 |
| `+0x04` | Record[record_count] | records      | See Record         |

### Record (variable: 4 bytes + body)

| Offset  | Type        | Field | Notes                               |
| ------- | ----------- | ----- | ----------------------------------- |
| `+0x00` | u32         | key   | Copy of the record's key            |
| `+0x04` | Record Body | body  | The offset row points at this field |

### Record Body (variable: 42 bytes + name and icon text)

The offset table points at the body, past the key copy.

| Offset              | Type      | Field           | Notes                                                                |
| ------------------- | --------- | --------------- | -------------------------------------------------------------------- |
| `+0x00`             | u32       | category_key    | Same as the key copy before it and the offset row key                |
| `+0x04`             | str16     | name_kr         | Length in characters, then the text; keeps `<PAColor>` tags          |
| `name_kr+0x00`      | str8      | icon_texture    | Length in bytes, then a `texturestring_combine.xml` texture ID       |
| `icon_texture+0x00` | u16       | quest_chain_id  | The quest chain of this category's grid                              |
| `icon_texture+0x02` | bytes[20] | unknown_tail_02 | Zero on both records                                                 |

Both strings carry a u64 length prefix, read with `RecordReader.text`.

### `growthpasscategoryoffset.dbss`

No `PABR` magic and no trailer: a u32 row count, then rows of u32 `category_key`, u32 `offset`, u32 `size`, read by `parse_bare_u32_offset_rows`. On client 3464: key 7 at `8`, 87 bytes; key 9 at `99`, 152 bytes. Sorted by offset, the key copies and bodies fill the file after the count.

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

LOC type 107 names keys 1 to 9 (`Quest/`, `PvE`, `Gathering`, `Farming/`, `Hunting/`, `Training`, `Game Tips`, `Guaranteed`, `HYPERBOOST`), but only 7 and 9 have a record on client 3464. `growthpassquestlist.bss` holds nine quest chains, 4464 to 4472; on client 3464 only 4470 and 4472 belong to a category.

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

The 20 bytes after `quest_chain_id` in Layout 5 are zero on every record. An
empty reward group (4 + 4 + 4 + 8 bytes) and five zero clear counts are both 20
bytes long, so the files cannot tell which of the two is left.
`ToClient_requestCategoryRewardItem(categoryKey, rewardIndex)` in
`panel_window_growthpass_2.luac` still claims a category reward.
