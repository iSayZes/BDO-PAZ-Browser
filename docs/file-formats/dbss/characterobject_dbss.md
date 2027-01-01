# `characterobject.dbss` Format

## Purpose

Per-character world-object records for placeable objects: house furniture and crafting tools, crops, houses and other buildings, tents, barricades and guild siege towers. Each record carries the object's kind, its model path and, for most records, an inline icon path. Names come from LOC type `6`, the same table `characterstatic.dbss` uses.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                         | Bytes     | Records                                                                                         | Row bytes |
| ------ | -------------- | ---------------------------- | --------- | ----------------------------------------------------------------------------------------------- | --------- |
| 4      | 3561 and later | `characterobject.dbss`       | 6,181,613 | 5,140 Record, 1,080 Hull Layer, 5,140 Placement Block, 5,140 Use Block, 2,322 Hull, 28,214 Face | 68        |
| 4      | 3561 and later | `characterobjectoffset.dbss` | 61,700    | 5,140 Index Row                                                                                 | 12        |
| 3      | 3537           | `characterobject.dbss`       | 6,160,276 | 28,214 Face, 2,322 Hull, 1,080 Hull Layer, 5,139 Placement Block, 5,139 Use Block, 5,139 Record | 68        |
| 3      | 3537           | `characterobjectoffset.dbss` | 51,410    | 5,139 Index Row                                                                                 | 10        |
| 2      | 3302 to 3483   | `characterobject.dbss`       | 8,183,741 | 28,202 Face, 2,321 Hull, 1,079 Hull Layer, 5,131 Placement Block, 5,131 Use Block, 5,131 Record | 140       |
| 2      | 3302 to 3483   | `characterobjectoffset.dbss` | 51,330    | 5,131 Index Row                                                                                 | 10        |
| 1      | 1762 to 2243   | `characterobject.dbss`       | 6,959,048 | 26,090 Face, 2,147 Hull, 1,009 Hull Layer, 4,232 Placement Block, 4,232 Use Block, 4,232 Record | 140       |
| 1      | 1762 to 2243   | `characterobjectoffset.dbss` | 42,340    | 4,232 Index Row                                                                                 | 10        |

| Layout | File                         | Known               | Unknown         |
| ------ | ---------------------------- | ------------------- | --------------- |
| 4      | `characterobject.dbss`       | 6,171,333 B (99.8%) | 10,280 B (0.2%) |
| 4      | `characterobjectoffset.dbss` | 61,700 B (100.0%)   | 0 B (0.0%)      |
| 3      | `characterobject.dbss`       | 6,149,998 B (99.8%) | 10,278 B (0.2%) |
| 3      | `characterobjectoffset.dbss` | 51,410 B (100.0%)   | 0 B (0.0%)      |
| 2      | `characterobject.dbss`       | 8,173,479 B (99.9%) | 10,262 B (0.1%) |
| 2      | `characterobjectoffset.dbss` | 51,330 B (100.0%)   | 0 B (0.0%)      |
| 1      | `characterobject.dbss`       | 6,950,584 B (99.9%) | 8,464 B (0.1%)  |
| 1      | `characterobjectoffset.dbss` | 42,340 B (100.0%)   | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 4             | `c1c75e216fc6`  |
| 3561   | Layout 4             | `c1c75e216fc6`  |
| 3537   | Layout 3             | `c1c75e216fc6`  |
| 3483   | Layout 2             | `c1c75e216fc6`  |
| 3482   | Layout 2             | `c1c75e216fc6`  |
| 3474   | Layout 2             | `c1c75e216fc6`  |
| 3473   | Layout 2             | `c1c75e216fc6`  |
| 3464   | Layout 2             | `c1c75e216fc6`  |
| 3458   | Layout 2             | `c1c75e216fc6`  |
| 3454   | Layout 2             | `c1c75e216fc6`  |
| 3444   | Layout 2             | `c1c75e216fc6`  |
| 3435   | Layout 2             | `c1c75e216fc6`  |
| 3426   | Layout 2             | `c1c75e216fc6`  |
| 3418   | Layout 2             | `c1c75e216fc6`  |
| 3412   | Layout 2             | `c1c75e216fc6`  |
| 3402   | Layout 2             | `c1c75e216fc6`  |
| 3396   | Layout 2             | `c1c75e216fc6`  |
| 3387   | Layout 2             | `c1c75e216fc6`  |
| 3381   | Layout 2             | `c1c75e216fc6`  |
| 3373   | Layout 2             | `c1c75e216fc6`  |
| 3364   | Layout 2             | `c1c75e216fc6`  |
| 3356   | Layout 2             | `c1c75e216fc6`  |
| 3349   | Layout 2             | `c1c75e216fc6`  |
| 3342   | Layout 2             | `c1c75e216fc6`  |
| 3335   | Layout 2             | `c1c75e216fc6`  |
| 3326   | Layout 2             | `c1c75e216fc6`  |
| 3321   | Layout 2             | `c1c75e216fc6`  |
| 3314   | Layout 2             | `c1c75e216fc6`  |
| 3303   | Layout 2             | `c1c75e216fc6`  |
| 3302   | Layout 2             | `c1c75e216fc6`  |
| 3293   | No documented layout | `c1c75e216fc6`  |
| 3283   | No documented layout | `c1c75e216fc6`  |
| 3275   | No documented layout | `c1c75e216fc6`  |
| 3267   | No documented layout | `c1c75e216fc6`  |
| 3258   | No documented layout | `c1c75e216fc6`  |
| 3251   | No documented layout | `c1c75e216fc6`  |
| 3242   | No documented layout | `c1c75e216fc6`  |
| 3235   | No documented layout | `c1c75e216fc6`  |
| 3229   | No documented layout | `c1c75e216fc6`  |
| 3212   | No documented layout | `c1c75e216fc6`  |
| 3203   | No documented layout | `c1c75e216fc6`  |
| 3193   | No documented layout | `c1c75e216fc6`  |
| 3186   | No documented layout | `c1c75e216fc6`  |
| 3177   | No documented layout | `c1c75e216fc6`  |
| 3169   | No documented layout | `c1c75e216fc6`  |
| 3158   | No documented layout | `c1c75e216fc6`  |
| 3151   | No documented layout | `c1c75e216fc6`  |
| 3144   | No documented layout | `c1c75e216fc6`  |
| 3133   | No documented layout | `c1c75e216fc6`  |
| 3125   | No documented layout | `c1c75e216fc6`  |
| 3118   | No documented layout | `c1c75e216fc6`  |
| 3111   | No documented layout | `c1c75e216fc6`  |
| 3103   | No documented layout | `c1c75e216fc6`  |
| 3095   | No documented layout | `c1c75e216fc6`  |
| 3086   | No documented layout | `c1c75e216fc6`  |
| 3072   | No documented layout | `c1c75e216fc6`  |
| 3062   | No documented layout | `c1c75e216fc6`  |
| 3052   | No documented layout | `c1c75e216fc6`  |
| 3045   | No documented layout | `c1c75e216fc6`  |
| 3037   | No documented layout | `c1c75e216fc6`  |
| 3030   | No documented layout | `c1c75e216fc6`  |
| 3021   | No documented layout | `c1c75e216fc6`  |
| 3012   | No documented layout | `c1c75e216fc6`  |
| 3002   | No documented layout | `c1c75e216fc6`  |
| 2995   | No documented layout | `c1c75e216fc6`  |
| 2987   | No documented layout | `c1c75e216fc6`  |
| 2978   | No documented layout | `c1c75e216fc6`  |
| 2970   | No documented layout | `c1c75e216fc6`  |
| 2959   | No documented layout | `c1c75e216fc6`  |
| 2951   | No documented layout | `c1c75e216fc6`  |
| 2942   | No documented layout | `c1c75e216fc6`  |
| 2935   | No documented layout | `c1c75e216fc6`  |
| 2932   | No documented layout | `c1c75e216fc6`  |
| 2923   | No documented layout | `c1c75e216fc6`  |
| 2919   | No documented layout | `c1c75e216fc6`  |
| 2907   | No documented layout | `c1c75e216fc6`  |
| 2900   | No documented layout | `c1c75e216fc6`  |
| 2891   | No documented layout | `c1c75e216fc6`  |
| 2882   | No documented layout | `c1c75e216fc6`  |
| 2872   | No documented layout | `c1c75e216fc6`  |
| 2863   | No documented layout | `c1c75e216fc6`  |
| 2855   | No documented layout | `c1c75e216fc6`  |
| 2849   | No documented layout | `c1c75e216fc6`  |
| 2844   | No documented layout | `c1c75e216fc6`  |
| 2834   | No documented layout | `c1c75e216fc6`  |
| 2825   | No documented layout | `c1c75e216fc6`  |
| 2819   | No documented layout | `c1c75e216fc6`  |
| 2811   | No documented layout | `c1c75e216fc6`  |
| 2803   | No documented layout | `c1c75e216fc6`  |
| 2794   | No documented layout | `c1c75e216fc6`  |
| 2783   | No documented layout | `c1c75e216fc6`  |
| 2774   | No documented layout | `c1c75e216fc6`  |
| 2765   | No documented layout | `c1c75e216fc6`  |
| 2756   | No documented layout | `c1c75e216fc6`  |
| 2750   | No documented layout | `c1c75e216fc6`  |
| 2743   | No documented layout | `c1c75e216fc6`  |
| 2736   | No documented layout | `c1c75e216fc6`  |
| 2726   | No documented layout | `c1c75e216fc6`  |
| 2717   | No documented layout | `c1c75e216fc6`  |
| 2709   | No documented layout | `c1c75e216fc6`  |
| 2703   | No documented layout | `c1c75e216fc6`  |
| 2695   | No documented layout | `c1c75e216fc6`  |
| 2684   | No documented layout | `c1c75e216fc6`  |
| 2672   | No documented layout | `c1c75e216fc6`  |
| 2665   | No documented layout | `c1c75e216fc6`  |
| 2657   | No documented layout | `c1c75e216fc6`  |
| 2649   | No documented layout | `c1c75e216fc6`  |
| 2644   | No documented layout | `c1c75e216fc6`  |
| 2637   | No documented layout | `c1c75e216fc6`  |
| 2629   | No documented layout | `c1c75e216fc6`  |
| 2619   | No documented layout | `c1c75e216fc6`  |
| 2612   | No documented layout | `c1c75e216fc6`  |
| 2606   | No documented layout | `c1c75e216fc6`  |
| 2602   | No documented layout | `c1c75e216fc6`  |
| 2601   | No documented layout | `c1c75e216fc6`  |
| 2592   | No documented layout | `c1c75e216fc6`  |
| 2583   | No documented layout | `c1c75e216fc6`  |
| 2575   | No documented layout | `c1c75e216fc6`  |
| 2567   | No documented layout | `c1c75e216fc6`  |
| 2560   | No documented layout | `c1c75e216fc6`  |
| 2553   | No documented layout | `c1c75e216fc6`  |
| 2545   | No documented layout | `c1c75e216fc6`  |
| 2538   | No documented layout | `c1c75e216fc6`  |
| 2529   | No documented layout | `c1c75e216fc6`  |
| 2519   | No documented layout | `c1c75e216fc6`  |
| 2513   | No documented layout | `c1c75e216fc6`  |
| 2510   | No documented layout | `c1c75e216fc6`  |
| 2507   | No documented layout | `c1c75e216fc6`  |
| 2503   | No documented layout | `c1c75e216fc6`  |
| 2498   | No documented layout | `c1c75e216fc6`  |
| 2492   | No documented layout | `c1c75e216fc6`  |
| 2487   | No documented layout | `c1c75e216fc6`  |
| 2480   | No documented layout | `c1c75e216fc6`  |
| 2474   | No documented layout | `c1c75e216fc6`  |
| 2468   | No documented layout | `c1c75e216fc6`  |
| 2460   | No documented layout | `c1c75e216fc6`  |
| 2453   | No documented layout | `c1c75e216fc6`  |
| 2444   | No documented layout | `c1c75e216fc6`  |
| 2438   | No documented layout | `c1c75e216fc6`  |
| 2434   | No documented layout | `c1c75e216fc6`  |
| 2429   | No documented layout | `c1c75e216fc6`  |
| 2421   | No documented layout | `c1c75e216fc6`  |
| 2414   | No documented layout | `c1c75e216fc6`  |
| 2407   | No documented layout | `c1c75e216fc6`  |
| 2401   | No documented layout | `c1c75e216fc6`  |
| 2397   | No documented layout | `c1c75e216fc6`  |
| 2393   | No documented layout | `c1c75e216fc6`  |
| 2384   | No documented layout | `c1c75e216fc6`  |
| 2378   | No documented layout | `c1c75e216fc6`  |
| 2372   | No documented layout | `c1c75e216fc6`  |
| 2358   | No documented layout | `c1c75e216fc6`  |
| 2352   | No documented layout | `c1c75e216fc6`  |
| 2347   | No documented layout | `c1c75e216fc6`  |
| 2343   | No documented layout | `c1c75e216fc6`  |
| 2335   | No documented layout | `c1c75e216fc6`  |
| 2327   | No documented layout | `c1c75e216fc6`  |
| 2324   | No documented layout | `c1c75e216fc6`  |
| 2319   | No documented layout | `c1c75e216fc6`  |
| 2313   | No documented layout | `c1c75e216fc6`  |
| 2308   | No documented layout | `c1c75e216fc6`  |
| 2302   | No documented layout | `c1c75e216fc6`  |
| 2295   | No documented layout | `c1c75e216fc6`  |
| 2290   | No documented layout | `c1c75e216fc6`  |
| 2284   | No documented layout | `c1c75e216fc6`  |
| 2276   | No documented layout | `c1c75e216fc6`  |
| 2269   | No documented layout | `c1c75e216fc6`  |
| 2259   | No documented layout | `c1c75e216fc6`  |
| 2250   | No documented layout | `c1c75e216fc6`  |
| 2243   | Layout 1             | `c1c75e216fc6`  |
| 2235   | Layout 1             | `c1c75e216fc6`  |
| 2229   | Layout 1             | `c1c75e216fc6`  |
| 2224   | Layout 1             | `c1c75e216fc6`  |
| 2218   | Layout 1             | `c1c75e216fc6`  |
| 2215   | Layout 1             | `c1c75e216fc6`  |
| 2207   | Layout 1             | `c1c75e216fc6`  |
| 2203   | Layout 1             | `c1c75e216fc6`  |
| 2196   | Layout 1             | `c1c75e216fc6`  |
| 2192   | Layout 1             | `c1c75e216fc6`  |
| 2189   | Layout 1             | `c1c75e216fc6`  |
| 2183   | Layout 1             | `c1c75e216fc6`  |
| 2179   | Layout 1             | `c1c75e216fc6`  |
| 2171   | Layout 1             | `c1c75e216fc6`  |
| 2163   | Layout 1             | `c1c75e216fc6`  |
| 2156   | Layout 1             | `c1c75e216fc6`  |
| 2151   | Layout 1             | `c1c75e216fc6`  |
| 2147   | Layout 1             | `c1c75e216fc6`  |
| 2142   | Layout 1             | `c1c75e216fc6`  |
| 2138   | Layout 1             | `c1c75e216fc6`  |
| 2134   | Layout 1             | `c1c75e216fc6`  |
| 2130   | Layout 1             | `c1c75e216fc6`  |
| 2122   | Layout 1             | `c1c75e216fc6`  |
| 2107   | Layout 1             | `c1c75e216fc6`  |
| 2098   | Layout 1             | `c1c75e216fc6`  |
| 2089   | Layout 1             | `c1c75e216fc6`  |
| 2081   | Layout 1             | `c1c75e216fc6`  |
| 2073   | Layout 1             | `c1c75e216fc6`  |
| 2067   | Layout 1             | `c1c75e216fc6`  |
| 2063   | Layout 1             | `c1c75e216fc6`  |
| 2059   | Layout 1             | `c1c75e216fc6`  |
| 2052   | Layout 1             | `c1c75e216fc6`  |
| 2044   | Layout 1             | `c1c75e216fc6`  |
| 2039   | Layout 1             | `c1c75e216fc6`  |
| 2032   | Layout 1             | `c1c75e216fc6`  |
| 2025   | Layout 1             | `c1c75e216fc6`  |
| 2011   | Layout 1             | `c1c75e216fc6`  |
| 2005   | Layout 1             | `c1c75e216fc6`  |
| 2000   | Layout 1             | `c1c75e216fc6`  |
| 1996   | Layout 1             | `c1c75e216fc6`  |
| 1991   | Layout 1             | `c1c75e216fc6`  |
| 1985   | Layout 1             | `c1c75e216fc6`  |
| 1980   | Layout 1             | `c1c75e216fc6`  |
| 1969   | Layout 1             | `c1c75e216fc6`  |
| 1964   | Layout 1             | `c1c75e216fc6`  |
| 1958   | Layout 1             | `c1c75e216fc6`  |
| 1950   | Layout 1             | `c1c75e216fc6`  |
| 1945   | Layout 1             | `c1c75e216fc6`  |
| 1937   | Layout 1             | `c1c75e216fc6`  |
| 1933   | Layout 1             | `c1c75e216fc6`  |
| 1927   | Layout 1             | `c1c75e216fc6`  |
| 1921   | Layout 1             | `c1c75e216fc6`  |
| 1914   | Layout 1             | `c1c75e216fc6`  |
| 1908   | Layout 1             | `c1c75e216fc6`  |
| 1897   | Layout 1             | `c1c75e216fc6`  |
| 1892   | Layout 1             | `c1c75e216fc6`  |
| 1886   | Layout 1             | `c1c75e216fc6`  |
| 1881   | Layout 1             | `c1c75e216fc6`  |
| 1871   | Layout 1             | `c1c75e216fc6`  |
| 1866   | Layout 1             | `c1c75e216fc6`  |
| 1862   | Layout 1             | `c1c75e216fc6`  |
| 1854   | Layout 1             | `c1c75e216fc6`  |
| 1846   | Layout 1             | `c1c75e216fc6`  |
| 1838   | Layout 1             | `c1c75e216fc6`  |
| 1832   | Layout 1             | `c1c75e216fc6`  |
| 1826   | Layout 1             | `c1c75e216fc6`  |
| 1822   | Layout 1             | `c1c75e216fc6`  |
| 1818   | Layout 1             | `c1c75e216fc6`  |
| 1804   | Layout 1             | `c1c75e216fc6`  |
| 1794   | Layout 1             | `c1c75e216fc6`  |
| 1790   | Layout 1             | `c1c75e216fc6`  |
| 1784   | Layout 1             | `c1c75e216fc6`  |
| 1774   | Layout 1             | `c1c75e216fc6`  |
| 1771   | Layout 1             | `c1c75e216fc6`  |
| 1762   | Layout 1             | `c1c75e216fc6`  |
| 1759   | No documented layout | `c1c75e216fc6`  |
| 1754   | No documented layout | `c1c75e216fc6`  |
| 1749   | No documented layout | `c1c75e216fc6`  |
| 1743   | No documented layout | `c1c75e216fc6`  |
| 1737   | No documented layout | `c1c75e216fc6`  |
| 1731   | No documented layout | `c1c75e216fc6`  |
| 1725   | No documented layout | `c1c75e216fc6`  |
| 1717   | No documented layout | `c1c75e216fc6`  |
| 1710   | No documented layout | `c1c75e216fc6`  |
| 1704   | No documented layout | `c1c75e216fc6`  |
| 1698   | No documented layout | `c1c75e216fc6`  |
| 1690   | No documented layout | `c1c75e216fc6`  |
| 1685   | No documented layout | `c1c75e216fc6`  |
| 1680   | No documented layout | `c1c75e216fc6`  |
| 1674   | No documented layout | `c1c75e216fc6`  |
| 1668   | No documented layout | `c1c75e216fc6`  |
| 1659   | No documented layout | `c1c75e216fc6`  |
| 1649   | No documented layout | `c1c75e216fc6`  |
| 1642   | No documented layout | `c1c75e216fc6`  |
| 1636   | No documented layout | `c1c75e216fc6`  |
| 1628   | No documented layout | `c1c75e216fc6`  |
| 1622   | No documented layout | `c1c75e216fc6`  |
| 1614   | No documented layout | `c1c75e216fc6`  |
| 1608   | No documented layout | `c1c75e216fc6`  |
| 1602   | No documented layout | `c1c75e216fc6`  |
| 1598   | No documented layout | `c1c75e216fc6`  |
| 1594   | No documented layout | `c1c75e216fc6`  |
| 1590   | No documented layout | `c1c75e216fc6`  |
| 1587   | No documented layout | `c1c75e216fc6`  |
| 1584   | No documented layout | `c1c75e216fc6`  |
| 1579   | No documented layout | `c1c75e216fc6`  |
| 1572   | No documented layout | `c1c75e216fc6`  |
| 1565   | No documented layout | `c1c75e216fc6`  |
| 1559   | No documented layout | `c1c75e216fc6`  |
| 1554   | No documented layout | `c1c75e216fc6`  |
| 1547   | No documented layout | `c1c75e216fc6`  |
| 1537   | No documented layout | `c1c75e216fc6`  |
| 1529   | No documented layout | `c1c75e216fc6`  |
| 1524   | No documented layout | `c1c75e216fc6`  |
| 1519   | No documented layout | `c1c75e216fc6`  |
| 1509   | No documented layout | `c1c75e216fc6`  |
| 1506   | No documented layout | `c1c75e216fc6`  |
| 1504   | No documented layout | `c1c75e216fc6`  |
| 1500   | No documented layout | `c1c75e216fc6`  |
| 1493   | No documented layout | `c1c75e216fc6`  |
| 1489   | No documented layout | `c1c75e216fc6`  |
| 1485   | No documented layout | `c1c75e216fc6`  |
| 1481   | No documented layout | `c1c75e216fc6`  |
| 1474   | No documented layout | `c1c75e216fc6`  |
| 1466   | No documented layout | `c1c75e216fc6`  |
| 1462   | No documented layout | `c1c75e216fc6`  |
| 1459   | No documented layout | `c1c75e216fc6`  |
| 1453   | No documented layout | `c1c75e216fc6`  |
| 1450   | No documented layout | `c1c75e216fc6`  |
| 1445   | No documented layout | `c1c75e216fc6`  |
| 1439   | No documented layout | `c1c75e216fc6`  |
| 1433   | No documented layout | `c1c75e216fc6`  |
| 1430   | No documented layout | `c1c75e216fc6`  |
| 1426   | No documented layout | `c1c75e216fc6`  |
| 1421   | No documented layout | `c1c75e216fc6`  |
| 1417   | No documented layout | `c1c75e216fc6`  |
| 1416   | No documented layout | `c1c75e216fc6`  |
| 1409   | No documented layout | `c1c75e216fc6`  |
| 1405   | No documented layout | `c1c75e216fc6`  |
| 1401   | No documented layout | `c1c75e216fc6`  |
| 1396   | No documented layout | `c1c75e216fc6`  |
| 1391   | No documented layout | `c1c75e216fc6`  |
| 1390   | No documented layout | `c1c75e216fc6`  |
| 1386   | No documented layout | `c1c75e216fc6`  |
| 1381   | No documented layout | `c1c75e216fc6`  |
| 1379   | No documented layout | `c1c75e216fc6`  |
| 1372   | No documented layout | `c1c75e216fc6`  |
| 1366   | No documented layout | `c1c75e216fc6`  |
| 1364   | No documented layout | `c1c75e216fc6`  |
| 1363   | No documented layout | `c1c75e216fc6`  |
| 1360   | No documented layout | `c1c75e216fc6`  |
| 1358   | No documented layout | `c1c75e216fc6`  |
| 1355   | No documented layout | `c1c75e216fc6`  |
| 1351   | No documented layout | `c1c75e216fc6`  |
| 1348   | No documented layout | `c1c75e216fc6`  |
| 1346   | No documented layout | `c1c75e216fc6`  |
| 1341   | No documented layout | `c1c75e216fc6`  |
| 1340   | No documented layout | `c1c75e216fc6`  |
| 1338   | No documented layout | `c1c75e216fc6`  |
| 1335   | No documented layout | `c1c75e216fc6`  |
| 1333   | No documented layout | `c1c75e216fc6`  |
| 1329   | No documented layout | `c1c75e216fc6`  |
| 1327   | No documented layout | `c1c75e216fc6`  |
| 1324   | No documented layout | `c1c75e216fc6`  |
| 1321   | No documented layout | `c1c75e216fc6`  |
| 1319   | No documented layout | `c1c75e216fc6`  |
| 1318   | No documented layout | `c1c75e216fc6`  |
| 1316   | No documented layout | `c1c75e216fc6`  |
| 1313   | No documented layout | `c1c75e216fc6`  |
| 1311   | No documented layout | `c1c75e216fc6`  |
| 1309   | No documented layout | `c1c75e216fc6`  |
| 1304   | No documented layout | `c1c75e216fc6`  |
| 1292   | No documented layout | `c1c75e216fc6`  |
| 1286   | No documented layout | `c1c75e216fc6`  |
| 1280   | No documented layout | `c1c75e216fc6`  |
| 1276   | No documented layout | `c1c75e216fc6`  |
| 1267   | No documented layout | `c1c75e216fc6`  |
| 1261   | No documented layout | `c1c75e216fc6`  |
| 1256   | No documented layout | `c1c75e216fc6`  |
| 1250   | No documented layout | `c1c75e216fc6`  |
| 1246   | No documented layout | `c1c75e216fc6`  |
| 1239   | No documented layout | `c1c75e216fc6`  |
| 1230   | No documented layout | `c1c75e216fc6`  |
| 1226   | No documented layout | `c1c75e216fc6`  |
| 1220   | No documented layout | `c1c75e216fc6`  |
| 1217   | No documented layout | `c1c75e216fc6`  |
| 1211   | No documented layout | `c1c75e216fc6`  |
| 1210   | No documented layout | `c1c75e216fc6`  |
| 1208   | No documented layout | `c1c75e216fc6`  |
| 1203   | No file              | `c1c75e216fc6`  |
| 1197   | No file              | `c1c75e216fc6`  |
| 1194   | No file              | `c1c75e216fc6`  |
| 1192   | No file              | `c1c75e216fc6`  |
| 1187   | No file              | `c1c75e216fc6`  |
| 1183   | No file              | `c1c75e216fc6`  |
| 1177   | No file              | `c1c75e216fc6`  |
| 1173   | No file              | `c1c75e216fc6`  |
| 1167   | No file              | `c1c75e216fc6`  |
| 1164   | No file              | `c1c75e216fc6`  |
| 1156   | No file              | `c1c75e216fc6`  |
| 1149   | No file              | `c1c75e216fc6`  |
| 1144   | No file              | `c1c75e216fc6`  |
| 1137   | No file              | `c1c75e216fc6`  |
| 1132   | No file              | `c1c75e216fc6`  |
| 1127   | No file              | `c1c75e216fc6`  |
| 1122   | No file              | `c1c75e216fc6`  |
| 1118   | No file              | `c1c75e216fc6`  |
| 1114   | No file              | `c1c75e216fc6`  |
| 1109   | No file              | `c1c75e216fc6`  |
| 1102   | No file              | `c1c75e216fc6`  |
| 1096   | No file              | `c1c75e216fc6`  |
| 1088   | No file              | `c1c75e216fc6`  |
| 1081   | No file              | `c1c75e216fc6`  |
| 1076   | No file              | `c1c75e216fc6`  |
| 1069   | No file              | `c1c75e216fc6`  |
| 1064   | No file              | `c1c75e216fc6`  |
| 1058   | No file              | `c1c75e216fc6`  |
| 1051   | No file              | `c1c75e216fc6`  |
| 1044   | No file              | `c1c75e216fc6`  |
| 1036   | No file              | `c1c75e216fc6`  |
| 1026   | No file              | `c1c75e216fc6`  |
| 1016   | No file              | `c1c75e216fc6`  |
| 1009   | No file              | `c1c75e216fc6`  |
| 1005   | No file              | `c1c75e216fc6`  |
| 1000   | No file              | `c1c75e216fc6`  |
| 998    | No file              | `c1c75e216fc6`  |
| 990    | No file              | `c1c75e216fc6`  |
| 979    | No file              | `c1c75e216fc6`  |
| 972    | No file              | `c1c75e216fc6`  |
| 963    | No file              | `c1c75e216fc6`  |
| 955    | No file              | `c1c75e216fc6`  |
| 946    | No file              | `c1c75e216fc6`  |
| 938    | No file              | `c1c75e216fc6`  |
| 927    | No file              | `c1c75e216fc6`  |
| 911    | No file              | `c1c75e216fc6`  |
| 904    | No file              | `c1c75e216fc6`  |
| 899    | No file              | `c1c75e216fc6`  |
| 894    | No file              | `c1c75e216fc6`  |
| 885    | No file              | `c1c75e216fc6`  |
| 879    | No file              | `c1c75e216fc6`  |
| 872    | No file              | `c1c75e216fc6`  |
| 864    | No file              | `c1c75e216fc6`  |
| 855    | No file              | `c1c75e216fc6`  |
| 853    | No file              | `c1c75e216fc6`  |
| 845    | No file              | `c1c75e216fc6`  |
| 837    | No file              | `c1c75e216fc6`  |
| 829    | No file              | `c1c75e216fc6`  |
| 822    | No file              | `c1c75e216fc6`  |
| 814    | No file              | `c1c75e216fc6`  |
| 805    | No file              | `c1c75e216fc6`  |
| 794    | No file              | `c1c75e216fc6`  |
| 787    | No file              | `c1c75e216fc6`  |
| 780    | No file              | `c1c75e216fc6`  |
| 771    | No file              | `c1c75e216fc6`  |
| 760    | No file              | `c1c75e216fc6`  |
| 748    | No file              | `c1c75e216fc6`  |
| 741    | No file              | `c1c75e216fc6`  |
| 736    | No file              | `c1c75e216fc6`  |
| 731    | No file              | `c1c75e216fc6`  |
| 723    | No file              | `c1c75e216fc6`  |
| 711    | No file              | `c1c75e216fc6`  |
| 707    | No file              | `c1c75e216fc6`  |
| 697    | No file              | `c1c75e216fc6`  |
| 689    | No file              | `c1c75e216fc6`  |
| 683    | No file              | `c1c75e216fc6`  |
| 678    | No file              | `c1c75e216fc6`  |
| 670    | No file              | `c1c75e216fc6`  |
| 661    | No file              | `c1c75e216fc6`  |
| 656    | No file              | `c1c75e216fc6`  |
| 652    | No file              | `c1c75e216fc6`  |
| 643    | No file              | `c1c75e216fc6`  |
| 637    | No file              | `c1c75e216fc6`  |
| 630    | No file              | `c1c75e216fc6`  |
| 627    | No file              | `c1c75e216fc6`  |
| 621    | No file              | `c1c75e216fc6`  |
| 617    | No file              | `c1c75e216fc6`  |
| 615    | No file              | `c1c75e216fc6`  |
| 606    | No file              | `c1c75e216fc6`  |
| 599    | No file              | `c1c75e216fc6`  |
| 592    | No file              | `c1c75e216fc6`  |
| 586    | No file              | `c1c75e216fc6`  |
| 577    | No file              | `c1c75e216fc6`  |
| 569    | No file              | `c1c75e216fc6`  |
| 561    | No file              | `c1c75e216fc6`  |
| 554    | No file              | `c1c75e216fc6`  |
| 542    | No file              | `c1c75e216fc6`  |
| 532    | No file              | `c1c75e216fc6`  |
| 531    | No file              | `c1c75e216fc6`  |
| 526    | No file              | `c1c75e216fc6`  |
| 521    | No file              | `c1c75e216fc6`  |
| 517    | No file              | `c1c75e216fc6`  |
| 510    | No file              | `c1c75e216fc6`  |
| 508    | No file              | `c1c75e216fc6`  |
| 504    | No file              | `c1c75e216fc6`  |
| 497    | No file              | `c1c75e216fc6`  |
| 491    | No file              | `c1c75e216fc6`  |
| 485    | No file              | `c1c75e216fc6`  |
| 478    | No file              | `c1c75e216fc6`  |
| 472    | No file              | `c1c75e216fc6`  |
| 466    | No file              | `c1c75e216fc6`  |
| 457    | No file              | `c1c75e216fc6`  |
| 452    | No file              | `c1c75e216fc6`  |
| 449    | No file              | `c1c75e216fc6`  |
| 435    | No file              | `c1c75e216fc6`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                  |
| ---------------------------- | -------- | ----------------------------------------------------- |
| `characterobjectoffset.dbss` | Required | Maps `character_id` to byte offset and size of record |
| `languagedata_en.loc`        | Optional | Object names via type `6`                             |

All multi-byte values are little-endian. Strings are a u64 length followed by ASCII (`str8`, length in bytes) or UTF-16-LE (`str16`, length in code units) text with no terminator; the high u32 of the length is always `0`.

## Layout 4

Client 3561 widened the character keys `character_id` and `summon_character`
to u32. Every object kind has the same record. The hex in an `unknown_<hex>`
name is the offset in Layout 3.

### File Layout

Records are contiguous: sorted by offset, each one ends exactly where the next begins, the first starts at `+0x04` and the last ends at end of file. They are **not** stored in key order, so walking the offset table row by row jumps around the file.

| Offset  | Type          | Field   | Notes                                                     |
| ------- | ------------- | ------- | --------------------------------------------------------- |
| `+0x00` | u32           | count   | Record count, equal to the offset count                   |
| `+0x04` | Record[count] | records | Variable-length records, back to back until end of file   |

### Record (variable: 642 bytes + paths, texts and hulls, size from `characterobjectoffset.dbss`)

| Offset                     | Type                                  | Field                | Notes                                                                                                                            |
| -------------------------- | ------------------------------------- | -------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                    | u32                                   | character_id         | Matches the offset-table key                                                                                                     |
| `+0x04`                    | u8                                    | object_kind          | See [Object Kinds](#object-kinds)                                                                                                |
| `+0x05`                    | u8                                    | is_siege_tent        | `1` on kinds 4, 6 and 8 (King, Lord and Village tent), else `0`                                                                  |
| `+0x06`                    | u8                                    | unknown_04           | `1` on 193 siege objects (client 3561), else `0`. See Open Questions                                                             |
| `+0x07`                    | u8                                    | unknown_05           | `0` on every record of clients 3483 and 3561                                                                                     |
| `+0x08`                    | str8                                  | model_path           | ASCII. See below                                                                                                                 |
| `model_path+0x00`          | str8                                  | household_mesh_path  | Mesh the hulls come from, the model path with a `_HH` or `_HH_NR` suffix. Empty on furniture                                     |
| `household_mesh_path+0x00` | str8                                  | household_name       | Empty when `layer_count` is `0`. Houses use `HH_<a>_<b>_<c>_<d>_<e>`, other objects a model name such as `Tower_AdBase_01_HH_NR` |
| `household_name+0x00`      | u8                                    | is_collision         | `0` or `1`                                                                                                                       |
| `household_name+0x01`      | u32                                   | floor_count          | Always equal to `layer_count`                                                                                                    |
| `household_name+0x05`      | u32                                   | layer_count          | Hull layers that follow, one per floor, `0` to `4`                                                                               |
| `household_name+0x09`      | Hull Layer[layer_count = floor_count] | layers               | See Hull Layer                                                                                                                   |
| `layers+0x00`              | Placement Block                       | placement            | See Placement Block                                                                                                              |
| `layers+0x14D`             | str8                                  | house_icon_path      | e.g. `Real_ETC/Material/Icon_Real_ETC_Material_Tent_N_00000000.dds`. Empty on furniture only                                     |
| `house_icon_path+0x00`     | u32                                   | item_drop_key        | Item main group of the inn room service. `0` on every record (client 3561)                                                       |
| `house_icon_path+0x04`     | u64                                   | using_time           | Milliseconds. Set on 139 records (client 3561)                                                                                   |
| `house_icon_path+0x0C`     | i32                                   | interior_point       | Interior points of the furniture                                                                                                 |
| `house_icon_path+0x10`     | str8                                  | desc_area            | Area of the house as ASCII digits. See below                                                                                     |
| `desc_area+0x00`           | str16                                 | desc_feature_1_kr    | Set on houses only. See House Texts                                                                                              |
| `desc_feature_1_kr+0x00`   | str16                                 | desc_feature_2_kr    | Set on houses only. See House Texts                                                                                              |
| `desc_feature_2_kr+0x00`   | Use Block                             | use                  | See Use Block                                                                                                                    |
| `desc_feature_2_kr+0x98`   | str8                                  | action_name          | Action of a character that uses the object: `OBJECT_BED_GoingToBed` (73) or `USE_BATHTUB_PREFARE` (3), else empty (client 3561)  |
| `action_name+0x00`         | u32                                   | action_hash          | Hash of `action_name`, `0` when it is empty                                                                                      |
| `action_name+0x04`         | str8                                  | icon_path            | Icon of the furniture or house, e.g. `Icon/New_Icon/03_ETC/06_Housing/2101-1.dds`                                                |
| `icon_path+0x00`           | str8                                  | icon_path_2          | Set in 17 house records, as `<id>-2.dds` or `<id>_2.dds` next to slot 1                                                          |
| `icon_path_2+0x00`         | str8                                  | icon_path_3          | Empty on every record (client 3561)                                                                                              |
| `icon_path_3+0x00`         | str8                                  | icon_path_4          | Empty on every record (client 3561)                                                                                              |
| `icon_path_4+0x00`         | i64                                   | siege_resources      | Resources a siege object costs. Set on 89 records (client 3561)                                                                  |
| `icon_path_4+0x08`         | i64                                   | production_resources | Set on 76 siege objects and tents (client 3561)                                                                                  |
| `icon_path_4+0x10`         | i32                                   | household_index      | Index in `hosueholdall.xml`, `-1` except on houses. Same value as in `baseobject.bss`                                            |
| `icon_path_4+0x14`         | u32                                   | repair_item          | Item ID of the tool's repair item. `0` except in 6 records (client 3561)                                                         |

`data_offset` points at the record's own ID, unlike `characterstatic.dbss`, where it points just past it.

`model_path` extensions: `.pam`, `.srt`, `.r3m` and `.pcm`. A few paths carry a stray trailing character (`"srt "`, `"pam?"`).

Furniture (`object_kind` `2`) leaves `household_mesh_path`, `household_name`,
`house_icon_path`, `desc_area` and both house texts empty and has no hull
layers. On client 3561, `layer_count` is `0` on 4,199 records (the 3,979
furniture records and 220 siege objects), `1` on 821, `2` on 102, `3` on 17
and `4` on 1. The records with two or more layers are houses (kinds `1`, `5`
and `9`).

`desc_area` is `10` on 1,136 records of client 3561. The 25 kind `1` records
hold 21 other values from `60` to `900`.

### Placement Block (333 bytes)

| Offset   | Type      | Field                        | Notes                                                                                                                                     |
| -------- | --------- | ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x000` | u32[40]   | installable_types            | Per [installation type](../bss/baseobject_bss.md#installation-types): `1` when an object of that type can be placed in this one, else `0` |
| `+0x0A0` | u32       | gate_key_item                | Item ID of the key to the house gate. `1101` to `1117` on the 17 Villa records, else `0` (client 3561)                                         |
| `+0x0A4` | u32       | installation_max_count       | Space for objects in a house or tent, space a siege object takes up in a tent                                                             |
| `+0x0A8` | u16       | inn_key                      | `1` on the 865 house records, else `0` (client 3561)                                                                                      |
| `+0x0AA` | u8[38][2] | siege_object_max_counts      | Siege objects a tent can hold, per [object kind](#object-kinds), two values each. See Siege Object Limits                                 |
| `+0x0F6` | u8[38]    | siege_object_upgrade_levels  | Per object kind: `0`, `1`, `3`, or `231` (999 cut to a u8)                                                                                   |
| `+0x11C` | u8        | installation_type            | `CppEnums.InstallationType`, see [Installation Types](../bss/baseobject_bss.md#installation-types)                                        |
| `+0x11D` | u8        | sub_installation_type        | A second installation type. `0` on every record (client 3561)                                                                             |
| `+0x11E` | u8        | reference_action_object_type | 11 values, mostly `0` (4,974) and `9` (145) on client 3561                                                                                          |
| `+0x11F` | u8        | is_inside                    | Place flag: where it can be placed, `0` or `1`                                                                                            |
| `+0x120` | u8        | is_outside                   | Place flag                                                                                                                                |
| `+0x121` | u8        | is_floor                     | Place flag                                                                                                                                |
| `+0x122` | u8        | is_wall                      | Place flag                                                                                                                                |
| `+0x123` | u8        | is_on_the_table              | Place flag                                                                                                                                |
| `+0x124` | u8        | is_carpet                    | Place flag                                                                                                                                |
| `+0x125` | u8[3]     | production_facility_flags    | `0` on every record (client 3561)                                                                                                         |
| `+0x128` | f32       | installation_effect_radius   | `300` on 9 records, else `0` (client 3561)                                                                                                |
| `+0x12C` | u8        | installation_effect_type     | `1` to `4` on the same 9 records, `0` on the other furniture and `5` on every other kind                                                  |
| `+0x12D` | u32       | added_unit_production        | `0` on every record (client 3561)                                                                                                         |
| `+0x131` | i64       | rental_fee                   | `10000` on 49 siege objects, else `0` (client 3561)                                                                                       |
| `+0x139` | i32       | product_mental_card_key      | `0` on every record (client 3561)                                                                                                         |
| `+0x13D` | u32       | product_recipe_key           | `57001` to `58000` on the 386 crop records, else `0` (client 3561)                                                                                 |
| `+0x141` | u32       | seed_recipe_key              | `57101` to `57999` on 349 of the same records                                                                                     |
| `+0x145` | i64       | explore_exp                  | `10` on the crop records, else `0`                                                                                                        |

### Use Block (152 bytes)

| Offset  | Type      | Field             | Notes                                                                                                                                            |
| ------- | --------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `+0x00` | f32[4][4] | parent_world_tm   | World transform of the house building, identity except on houses. Same value as in [`baseobject.bss`](../bss/baseobject_bss.md#house-transforms) |
| `+0x40` | f32[4][4] | child_world_tm    | World transform of the house interior. Same value as in `baseobject.bss`                                                                         |
| `+0x80` | u32       | audio_bank_no     | `0` except on 56 records (client 3561)                                                                                                           |
| `+0x84` | u8        | is_full_loaded    | `1` on the records with hull layers, else `0`                                                                                                    |
| `+0x85` | u8        | armor_material    | `100`, `0`, `4`, `6` or `7`. Same value as in `baseobject.bss`                                                                                   |
| `+0x86` | u32       | summon_character  | Character the object spawns, `0` when it spawns none. See Summoned Characters                                                                    |
| `+0x8A` | i16       | material_index    | Index of a wall paper or floor material, `-1` on every object that is no furniture                                                               |
| `+0x8C` | f32[3]    | relocate_position | Where the character stands to use the object                                                                                                     |

### Hull Layer (variable: 4 bytes + hulls)

| Offset  | Type             | Field      | Notes                            |
| ------- | ---------------- | ---------- | -------------------------------- |
| `+0x00` | u32              | hull_count | Hulls in this layer; `1` to `17` |
| `+0x04` | Hull[hull_count] | hulls      | See Hull                         |

On client 3464, 2,267 of the 2,321 hulls have 12 faces.

### Hull (variable: 4 bytes + faces)

| Offset  | Type             | Field      | Notes              |
| ------- | ---------------- | ---------- | ------------------ |
| `+0x00` | u32              | face_count | Faces in this hull |
| `+0x04` | Face[face_count] | faces      | See Face           |

### Face (68 bytes)

One bounding plane of a convex hull, the same 68-byte face as in
[`baseobject.bss`](../bss/baseobject_bss.md#face-68-bytes).

| Offset  | Type      | Field      | Notes                                                     |
| ------- | --------- | ---------- | --------------------------------------------------------- |
| `+0x00` | f32       | distance   | Plane distance: `-(normal . origin)` on every face        |
| `+0x04` | f32[3]    | normal     | Unit normal (x, y, z) of the plane                        |
| `+0x10` | f32[3]    | origin     | A point on the plane                                      |
| `+0x1C` | f32[3][3] | points     | Three points (x, y, z), all on the plane; the first equals `origin` |
| `+0x40` | i32       | neg_norm_bit_mask | `0` on every face, see [`baseobject.bss`](../bss/baseobject_bss.md#face-tail) |

On client 3537 every record walks to its `characterobjectoffset.dbss` size
with this face, and the hull layers of the structure records are byte for
byte the hull layers of the `baseobject.bss` row with the same
`character_id`. On client 3483 the same check held for all 1,160 object
records with the 140-byte face of Layout 2.

### `characterobjectoffset.dbss`

PABR index with a 12-byte row.

| Offset              | Type             | Field        | Notes                                                           |
| ------------------- | ---------------- | ------------ | --------------------------------------------------------------- |
| `+0x00`             | char[4]          | magic        | `PABR` (ASCII)                                                  |
| `+0x04`             | u32              | count        | Number of rows; observed `5,123` (2026-09-27 client: `5,127`)   |
| `+0x08`             | Index Row[count] | rows         | See Index Row                                                   |
| `rows+0x00`         | String Table     | string_table | Empty; observed zero                                            |
| `string_table+0x00` | u32              | end_of_rows  | Byte offset after rows; `8 + count * 12`; observed `51,238`     |
| `string_table+0x04` | u32              | zero         | Observed zero                                                   |

### Index Row (12 bytes)

| Offset  | Type | Field        | Notes                                                 |
| ------- | ---- | ------------ | ----------------------------------------------------- |
| `+0x00` | u32  | character_id | Unique; observed range `1001` to `19617`, unsorted    |
| `+0x04` | u32  | data_offset  | Absolute offset of the record in the main file        |
| `+0x08` | u32  | data_size    | Record size; observed `678` to `56,750`, median `786` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                          |
| ------- | ------------------ | ------------ | ------------------------------ |
| `+0x00` | u32                | string_count | `0`                            |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries; none here |

## Layout 3

`character_id` and `summon_character` are u16.

### Record (variable: 638 bytes + paths, texts and hulls, size from `characterobjectoffset.dbss`)

| Offset                     | Type                                  | Field                | Notes |
| -------------------------- | ------------------------------------- | -------------------- | ----- |
| `+0x00`                    | u16                                   | character_id         |       |
| `+0x02`                    | u8                                    | object_kind          |       |
| `+0x03`                    | u8                                    | is_siege_tent        |       |
| `+0x04`                    | u8                                    | unknown_04           |       |
| `+0x05`                    | u8                                    | unknown_05           |       |
| `+0x06`                    | str8                                  | model_path           |       |
| `model_path+0x00`          | str8                                  | household_mesh_path  |       |
| `household_mesh_path+0x00` | str8                                  | household_name       |       |
| `household_name+0x00`      | u8                                    | is_collision         |       |
| `household_name+0x01`      | u32                                   | floor_count          |       |
| `household_name+0x05`      | u32                                   | layer_count          |       |
| `household_name+0x09`      | Hull Layer[layer_count = floor_count] | layers               |       |
| `layers+0x00`              | Placement Block                       | placement            |       |
| `layers+0x14D`             | str8                                  | house_icon_path      |       |
| `house_icon_path+0x00`     | u32                                   | item_drop_key        |       |
| `house_icon_path+0x04`     | u64                                   | using_time           |       |
| `house_icon_path+0x0C`     | i32                                   | interior_point       |       |
| `house_icon_path+0x10`     | str8                                  | desc_area            |       |
| `desc_area+0x00`           | str16                                 | desc_feature_1_kr    |       |
| `desc_feature_1_kr+0x00`   | str16                                 | desc_feature_2_kr    |       |
| `desc_feature_2_kr+0x00`   | Use Block                             | use                  |       |
| `desc_feature_2_kr+0x96`   | str8                                  | action_name          |       |
| `action_name+0x00`         | u32                                   | action_hash          |       |
| `action_name+0x04`         | str8                                  | icon_path            |       |
| `icon_path+0x00`           | str8                                  | icon_path_2          |       |
| `icon_path_2+0x00`         | str8                                  | icon_path_3          |       |
| `icon_path_3+0x00`         | str8                                  | icon_path_4          |       |
| `icon_path_4+0x00`         | i64                                   | siege_resources      |       |
| `icon_path_4+0x08`         | i64                                   | production_resources |       |
| `icon_path_4+0x10`         | i32                                   | household_index      |       |
| `icon_path_4+0x14`         | u32                                   | repair_item          |       |

### Use Block (150 bytes)

| Offset  | Type      | Field             | Notes |
| ------- | --------- | ----------------- | ----- |
| `+0x00` | f32[4][4] | parent_world_tm   |       |
| `+0x40` | f32[4][4] | child_world_tm    |       |
| `+0x80` | u32       | audio_bank_no     |       |
| `+0x84` | u8        | is_full_loaded    |       |
| `+0x85` | u8        | armor_material    |       |
| `+0x86` | u16       | summon_character  |       |
| `+0x88` | i16       | material_index    |       |
| `+0x8A` | f32[3]    | relocate_position |       |

### Index Row (10 bytes)

| Offset  | Type | Field        | Notes                                                 |
| ------- | ---- | ------------ | ----------------------------------------------------- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Layout 2

A face stores its three points three times over, so it is 140 bytes. Every
other structure is the same as in Layout 3. Client 3537 dropped the two
copies, as in [`baseobject.bss`](../bss/baseobject_bss.md).

### Face (140 bytes)

| Offset  | Type      | Field             | Notes |
| ------- | --------- | ----------------- | ----- |
| `+0x00` | f32       | distance          |       |
| `+0x04` | f32[3]    | normal            |       |
| `+0x10` | f32[3]    | origin            |       |
| `+0x1C` | f32[3][3] | points            |       |
| `+0x40` | f32[3][3] | points_dup        | Same bytes as `points` on all 28,202 faces of client 3483 and 25,082 of client 1784 |
| `+0x64` | f32[3][3] | points_dup2       | Same check |
| `+0x88` | i32       | neg_norm_bit_mask |       |

## Layout 1

`installable_types` has 39 entries and no entry for installation type `39`.
The two siege arrays cover 37 object kinds, with one maximum per kind. The two
recipe keys and `item_drop_key` are u16.

### Record (variable: 588 bytes + paths, texts and hulls, size from `characterobjectoffset.dbss`)

| Offset                     | Type                                  | Field                | Notes |
| -------------------------- | ------------------------------------- | -------------------- | ----- |
| `+0x00`                    | u16                                   | character_id         |       |
| `+0x02`                    | u8                                    | object_kind          |       |
| `+0x03`                    | u8                                    | is_siege_tent        |       |
| `+0x04`                    | u8                                    | unknown_04           |       |
| `+0x05`                    | u8                                    | unknown_05           |       |
| `+0x06`                    | str8                                  | model_path           |       |
| `model_path+0x00`          | str8                                  | household_mesh_path  |       |
| `household_mesh_path+0x00` | str8                                  | household_name       |       |
| `household_name+0x00`      | u8                                    | is_collision         |       |
| `household_name+0x01`      | u32                                   | floor_count          |       |
| `household_name+0x05`      | u32                                   | layer_count          |       |
| `household_name+0x09`      | Hull Layer[layer_count = floor_count] | layers               |       |
| `layers+0x00`              | Placement Block                       | placement            |       |
| `layers+0x11D`             | str8                                  | house_icon_path      |       |
| `house_icon_path+0x00`     | u16                                   | item_drop_key        |       |
| `house_icon_path+0x02`     | u64                                   | using_time           |       |
| `house_icon_path+0x0A`     | i32                                   | interior_point       |       |
| `house_icon_path+0x0E`     | str8                                  | desc_area            |       |
| `desc_area+0x00`           | str16                                 | desc_feature_1_kr    |       |
| `desc_feature_1_kr+0x00`   | str16                                 | desc_feature_2_kr    |       |
| `desc_feature_2_kr+0x00`   | Use Block                             | use                  |       |
| `desc_feature_2_kr+0x96`   | str8                                  | action_name          |       |
| `action_name+0x00`         | u32                                   | action_hash          |       |
| `action_name+0x04`         | str8                                  | icon_path            |       |
| `icon_path+0x00`           | str8                                  | icon_path_2          |       |
| `icon_path_2+0x00`         | str8                                  | icon_path_3          |       |
| `icon_path_3+0x00`         | str8                                  | icon_path_4          |       |
| `icon_path_4+0x00`         | i64                                   | siege_resources      |       |
| `icon_path_4+0x08`         | i64                                   | production_resources |       |
| `icon_path_4+0x10`         | i32                                   | household_index      |       |
| `icon_path_4+0x14`         | u32                                   | repair_item          |       |

### Placement Block (285 bytes)

| Offset   | Type    | Field                        | Notes |
| -------- | ------- | ---------------------------- | ----- |
| `+0x000` | u32[39] | installable_types            |       |
| `+0x09C` | u32     | gate_key_item                |       |
| `+0x0A0` | u32     | installation_max_count       |       |
| `+0x0A4` | u16     | inn_key                      |       |
| `+0x0A6` | u8[37]  | siege_object_max_counts      |       |
| `+0x0CB` | u8[37]  | siege_object_upgrade_levels  |       |
| `+0x0F0` | u8      | installation_type            |       |
| `+0x0F1` | u8      | sub_installation_type        |       |
| `+0x0F2` | u8      | reference_action_object_type |       |
| `+0x0F3` | u8      | is_inside                    |       |
| `+0x0F4` | u8      | is_outside                   |       |
| `+0x0F5` | u8      | is_floor                     |       |
| `+0x0F6` | u8      | is_wall                      |       |
| `+0x0F7` | u8      | is_on_the_table              |       |
| `+0x0F8` | u8      | is_carpet                    |       |
| `+0x0F9` | u8[3]   | production_facility_flags    |       |
| `+0x0FC` | f32     | installation_effect_radius   |       |
| `+0x100` | u8      | installation_effect_type     |       |
| `+0x101` | u32     | added_unit_production        |       |
| `+0x105` | i64     | rental_fee                   |       |
| `+0x10D` | i32     | product_mental_card_key      |       |
| `+0x111` | u16     | product_recipe_key           |       |
| `+0x113` | u16     | seed_recipe_key              |       |
| `+0x115` | i64     | explore_exp                  |       |

## Icon Path

The icon index does not walk the record body. It scans each record for the first `icon/...(dds|png)` match. 4,817 of 5,123 records contain one, and 17 contain more than one. The index keeps the first. The `house_icon_path` values (`Real_ETC/Material/Icon_...`) have no `icon/` folder, so the scan skips them. On client 3464, the 17 records with two matches are the houses with an `icon_path_2`, and the first match is their `icon_path`.

The walked `icon_path` gives the same PAZ path as the scan for 5,124 of the 5,129 records of client 3464. On the other five the walked path names no file the client ships, so the index keeps the scan:

| Character | Stored `icon_path`                                       | Scan                                    |
| --------- | -------------------------------------------------------- | --------------------------------------- |
| 15267 to 15269 | `Icon/New_Icon/03_ETC/06_Housing/Rot_Island_OBJ_Deco_20.dds?` (`_21`, `_22`) | Drops the stray `?`; the `.dds` file exists |
| 15031     | `Icon/New_Icon/03_ETC/06_Housing/InHouse_Ber_DPFO_Jukebox_01.pam` | No match, so no own icon |
| 4758      | `Icon/New_Icon/03_ETC/06_Housing/Inhouse_Cash_View_035_SetBdds` | No match, so no own icon |

Two stored forms, which resolve to the same PAZ folder:

| Stored prefix | Records | PAZ path                         |
| ------------- | ------: | -------------------------------- |
| `Icon/`       |   4,622 | `ui_texture/` + stored path      |
| `New_Icon/`   |     195 | `ui_texture/icon/` + stored path |

Paths are lowercased to match PAZ entries. 87% of icons live under `icon/new_icon/03_etc/06_housing`, and most of the rest under `07_productmaterial`.

## Borrowed Item Icons

Many objects store no icon (fences, gardens and tents have only a `house_icon_path`) or one the client does not ship. The item that places the object usually has a working one, and `itemenchant.dbss` names the placed character at `+0xAA`. When the character icon index is built, a character without a working icon takes its item's icon, if that file exists. A working own icon always wins.

```text
character 2053 [Event] Fence  -> no icon stored
item 58011 [Event] Fence      -> places 2053, icon 06_housing/00058003.dds
character 2053 icon           -> ui_texture/icon/new_icon/03_etc/06_housing/00058003.dds
```

## Object Kinds

Kinds `0` to `9` are the members of `gc::ObjectKind` in the 2016 client. The
later names come from the client's own Lua getters, such as `isHealingTower`
and `isMansionLand`: the decompiled version 1784 game code compares
`object_kind` with one number in each. No getter tells `27` from `28`, both
are `isSavageDefenceObject`. Kinds `30` to `33` and `35` have no getter and take
their name from the `SiegeObjectType_*` columns of the version 1784 server
datasheets. The handler shows the name next to the number.

| Kind | Name                  | Records (client 3561) | Objects                                                   |
| ---- | --------------------- | --------------------: | --------------------------------------------------------- |
| `0`  | PersonalTent          | 17                    | Farming fences and gardens, two tents, a drilling facility                     |
| `1`  | FixedHouse            | 25                    | Houses                                                    |
| `2`  | Installation          | 3,979                 | Furniture, crafting tools and crops                       |
| `3`  | Barricade             | 36                    | Barricades                                                |
| `4`  | KingTent              | 7                     | Command Post, Field HQ                                    |
| `5`  | InnRoom               | 815                   | Town buildings and farms                                  |
| `6`  | LordTent              | 11                    | Field Command Post and forts                              |
| `7`  | Trap                  | 9                     | Traps on `Mine_01` to `Mine_04` models                    |
| `8`  | VillageTent           | 28                    | Node forts                                                |
| `9`  | Villa                 | 17                    | Villas of the Valencia desert                             |
| `10` | HealingTower          | 10                    | Recovery Center                                           |
| `11` | Observatory           | 11                    | Cannon Observatory                                        |
| `12` | ElephantBarn          | 13                    | Elephant Nursery                                          |
| `13` | RepairingTower        | 1                     | Fort Restoration Center                                   |
| `14` | MineFactory           | 1                     | Landmine Factory                                          |
| `15` | BombFactory           | 1                     | Bomb Factory                                              |
| `16` | TankFactory           | 0                     |                                                           |
| `17` | CatapultFactory       | 23                    | Hwacha, Big Hwacha                                        |
| `18` | FlameFactory          | 23                    | Flame Tower, Enhanced Flame Tower                         |
| `19` | Distributor           | 13                    | Supply Depot                                              |
| `20` | BarricadeGate         | 10                    | Wooden Fence Gate                                         |
| `21` | WoodenFenceBase       | 8                     | Wooden Fence                                              |
| `22` | DefenceTower          | 4                     | Defense Tower                                             |
| `23` | SiegeTower            | 4                     | Medium Siege Tower Factory                                |
| `24` | LargeSiegeTower       | 4                     | Large Siege Tower Factory                                 |
| `25` | AdvancedBase          | 13                    | Indomitable Flag                                          |
| `26` | AdvancedBaseTower     | 13                    | Indomitable Flag Factory                                  |
| `27` | SavageDefenceObject   | 7                     | Savage Siege Defense Tower, Savage traps, Savage Hwacha   |
| `28` | SavageDefenceObject   | 4                     | Savage barricades and wooden fences                       |
| `29` | BallistaFactory       | 4                     | Ballista Workshop                                         |
| `30` | ResourceFactory       | 0                     |                                                           |
| `31` | PlayerUpgradeBuilding | 0                     |                                                           |
| `32` | SiegeSkillBuilding    | 0                     |                                                           |
| `33` | OgreBuilding          | 0                     |                                                           |
| `34` | WoodenFenceBaseShy    | 4                     | Barrier                                                   |
| `35` | AutoFlameBuilding     | 1                     | `Tower_Guild_DefenceCannon_01.pam`                        |
| `36` | MansionLand           | 8                     | Manors, two records each                                  |
| `37` |                       | 16                    | Guild citadel models, no LOC name                         |

The LOC names of the characters in `siegeobjectkindlistcache.bss`, one per
kind, agree with the names here on client 3561.

## Siege Object Limits

`siege_object_max_counts` and `siege_object_upgrade_levels` are indexed by
object kind and set on tent records. On client 3561 character 2008 can hold 5
Healing Towers (kind `10`), 10 Observatories (`11`) and 3 Elephant Barns
(`12`). `231` is the sheet's 999 cut to a u8.

Layouts 2 and later keep two maximums per kind. The client's Lua asks for one
with `getMaxCountByObjectKind(objectKind, regionKey)`, where the region is the
one the tent stands in. The script passes no region on clients 1784, 2243 and
3062, and does on client 3303, the first of these with two maximums (see
[`panel_house_installationmode_warinfomation_all_1.luac`](../lua/panel_house_installationmode_warinfomation_all_1_luac.md)).
On client 3561 the two differ only on characters 2008, 2048, 12820 and 12821,
where the two Barricade (kind `3`) values are `50` and `0`.

## House Texts

`desc_feature_1_kr` is not the house name. On client 3561, 817 of the 865
houses store the same placeholder pair: `풋내기 대장장이의 집` ("Novice
Blacksmith's House") and a description of that house. Only these records carry
their own text:

| Records | `desc_feature_1_kr`                                  | `desc_feature_2_kr`          |
| ------: | ---------------------------------------------------- | ---------------------------- |
| 25      | Guild house names, e.g. `벨리아 길드 하우스`           | `{TextBind:GUILDHOUSE_01}` to `_25` |
| 17      | Annex lines, e.g. `<PAColor0xFFf3d900>알사비의 별채<PAOldColor>\n주문서 : 신체 강화법\n일일 의뢰 : 토벌` | The placeholder story |
| 6       | `대저택`                                              | `대저택`                      |

`icon_path` of a house names the record's own ID (`2101-1.dds`, `3823.dds`) in
800 records of client 3561. The rest use the icon of another house, such as the five
Radiant Lands, Angavu and Cheongsa Island houses 3874 to 3878 with `3873.dds`.

## Summoned Characters

On client 3561, 39 furniture records and 7 Savage Defence objects set
`summon_character`. Chicken Feed (1248) spawns Chicken (9099), Haystack (1245)
spawns Dairy Cow (9078), and the maid dolls 18951 to 18977 spawn the maid
characters 39801 to 39830 (18957 spawns 31511). The Savage Defence objects 2056
to 2060 hold their own ID, 2054 holds 31007 and 2055 holds 31008.

The 6 `repair_item` records are the crafting tools: Advanced Cooking Utensil
(1033) takes item 757406 Baermalo Hona's Advanced Cooking Repair Tool, and
Morning Light Traditional Alchemy Tool (1535) takes 757574 Morning Light
Traditional Alchemy Repair Tool.

## Notes

- This file stores icon paths for 4,817 of the 24,418 character IDs in `characterstaticoffset.dbss`; 4,608 of them exist in the PAZ. The rest of the IDs are NPCs, monsters and similar entries with no world-object record.
- Borrowing item icons raises the character index to 6,157 entries, 6,068 of them working (24.9% of all character IDs, up from 18.9%); pets gain icons this way too. 89 paths still point at icons the client does not ship; fix those with `icon_overrides.json`.
- Before the `New_Icon/` form was handled, those 195 records resolved to `ui_texture/icon/03_etc/...`, dropping the `new_icon/` level, and all of them pointed at files that do not exist.
- The `CHARACTER_ITEM` index (the item that places or summons the character, from `itemenchant.dbss` `+0xAA`) links 3,964 of the 5,127 records on client 3458.
- LOC type `6` names 5,020 of the 5,123 records; most of the rest are mansion props (`DecoPropMansion`).
- `product_recipe_key`/`seed_recipe_key` are not item IDs: item `57001` is a Striker costume, while character `1201` with `product_recipe_key = 57001` is Pepper Crop. The 2016 client points both at `gc::ItemExchangeSourceStaticStatus`, the item exchange recipes.

## Field Names

The decompiled version 1784 server code reads the record in the order of
Layout 1 with these widths, and fills the same fields from the `Object_Table`
sheet. The sheet and the client 1784 file share 3,480 character IDs. Every
column below holds the file's value on all of them, an empty cell counting as
`0` or an empty string, except where the last column says otherwise:

| Field                         | `Object_Table` column                | Set cells | Differences |
| ----------------------------- | ------------------------------------ | --------: | ----------- |
| object_kind                   | `ObjectKind`                         | 3,468     |             |
| model_path                    | `ObjectMesh`                         | 2,684     | Houses only: 796 have an empty cell and a path in the file, 5 differ |
| household_mesh_path           | `HouseHoldMesh`                      | 154       | The same 801 houses |
| is_collision                  | `IsCollision`                        | 3,123     |             |
| installable_types             | `Install_Carpenter` (`1`) to `Install_Curtain` (`27`), `Install_Maid` (`30`) | 801 or fewer each | Types without a column hold `1` on every record, except `32` (149 records) and `36` (801) |
| gate_key_item                 | `Key_ItemIndex`                      | 17        |             |
| installation_max_count        | `InstallationMaxCount`               | 1,201     | 6008 holds a stray text cell |
| inn_key                       | `InnID`                              | 801       |             |
| siege_object_max_counts       | `SiegeObjectType_*`, 24 columns      | 27 or fewer each |      |
| siege_object_upgrade_levels   | `Baricade_`, `Cannon_`, `Catapult_` and `Flame_UpgradeLevel` | 26 or fewer each | |
| installation_type             | `InstallationType`                   | 1,552     |             |
| sub_installation_type         | `SubInstallationType`                | 0         |             |
| reference_action_object_type  | `ReferenceActionObjectType`          | 138       |             |
| is_inside to is_carpet        | `IsInside`, `IsOutside`, `IsFloor`, `IsWall`, `IsOnTheTable`, `IsCarpet` | 1,970, 597, 2,128, 359, 827, 36 | |
| relocate_position             | `RelocatePosX`, `Y`, `Z`             | 0, 45, 11 |             |
| installation_effect_radius    | `Effect_Radius`                      | 9         |             |
| installation_effect_type      | `Effect_Type`                        | 9         | `5` on the 950 records that are no furniture |
| rental_fee                    | `RentalFee`                          | 61        |             |
| product_mental_card_key       | `ProductMentalCardKey`               | 0         |             |
| product_recipe_key            | `ProductRecipe`                      | 299       |             |
| seed_recipe_key               | `SeedRecipe`                         | 272       |             |
| explore_exp                   | `ExploreExp`                         | 299       |             |
| house_icon_path               | `HouseIconPath`                      | 950       |             |
| item_drop_key                 | `RoomServiceDropID`                  | 0         |             |
| using_time                    | `UsingTime`                          | 109       |             |
| interior_point                | `InteriorPoint`                      | 2,107     |             |
| desc_area                     | `Desc_Area`                          | 950       |             |
| desc_feature_1_kr, desc_feature_2_kr | `Desc_Feature1`, `Desc_Feature2` | 801 each | 17 annex lines differ in how the line break is written |
| audio_bank_no                 | `AudioBankNo`                        | 36        |             |
| armor_material                | `ArmorMaterial`                      | 157       | `100` for an empty cell. 8 house rows hold text there |
| summon_character              | `SummonCharacterKey`                 | 40        |             |
| material_index                | `MaterialIndex`                      | 103       | `-1` on the 950 records that are no furniture |
| action_name                   | `UsingAction`                        | 48        |             |
| icon_path to icon_path_4      | `HouseScreenShotPath_1` to `_4`      | 3,322, 17, 0, 0 |       |
| siege_resources               | `SiegeResources`                     | 56        |             |
| production_resources          | `ProductionResources`                | 52        |             |
| repair_item                   | `RepairToolItemKey`                  | 4         |             |

The other names come from the 2016 `gc::ObjectStaticStatus`, whose members
have the order of the record:

| Field                       | 2016 member                |
| --------------------------- | -------------------------- |
| is_siege_tent               | `_isSiegeTent`             |
| household_name              | `_householdName__`         |
| floor_count, layers         | `_numberFloor`, `_floorBound` |
| installable_types           | `_installableInstallationFlag` |
| gate_key_item               | `_fixedHouseGateKey`       |
| production_facility_flags   | `_productionFacilityFlag[3]` |
| added_unit_production       | `_addedUnitProduction`, the sheet's `AddedUnitProduction` (empty on every row) |
| item_drop_key               | `_itemDropKey`             |
| parent_world_tm, child_world_tm | `_matParentWorldTM`, `_matChildWorldTM` |
| is_full_loaded              | `_isFullLoadedFlag`        |
| action_hash                 | `_hashcodeUsingAction`     |

`parent_world_tm`, `child_world_tm`, `household_index`, `is_collision`,
`installation_type`, `armor_material`, `unknown_04` and the six place flags hold
the same value as in the `baseobject.bss` row of the same character on every
record of clients 1784, 3483 and 3561.

Four fields have a Lua getter that reads them in the version 1784 game code:
`getInnerObjectSize` (`installation_max_count`), `getUsingPrice`
(`rental_fee`), `getInteriorSensPoint` (`interior_point`) and
`checkInstallableForHouse` (`installable_types`).

## Open Questions

### Siege Object Flag

`unknown_04` is no sheet column: the decompiled version 1784 game code sets it
to `1` for the object kinds `3`, `7`, `10` to `24`, `26` and `29` to `35`, and
the rule holds on every record of clients 1784, 3483 and 3561. No source names
it. The 2016 member next to `_isSiegeTent` is `_isSiegeOrFortressTent`, and the
list leaves the tent kinds `4`, `6` and `8` out, so that name does not fit.
`unknown_0b` in [`charactersimply.bss`](../bss/charactersimply_bss.md) is a copy
of it.

### The Byte After It

`unknown_05` is `0` on every record of clients 3483 and 3561. On client 1784 it
holds 9 values without a pattern (`185` on 17 records, `255` on 8), so it looks
like memory the client never set before it wrote the file.

### Which Region Picks Which Maximum

Which of the two values in `siege_object_max_counts` a region gets is open.

### Kind `37`

No Lua getter and no sheet column names kind `37`. Its 16 records on client
3561 have no LOC name: 15 use guild citadel models, 13 of them with `Elf` in the
name, and 12706 uses `Tower_AdBase_01.pam`.
