# `racecourse.dbss` Format

## Purpose

The courses of the horse races: a start and a destination position and the
nodes the course passes. Companion `racecourseoffset.dbss` lists where each
course sits. [`horsemap.bss`](../bss/horsemap_bss.md) holds the speed colours
of the course bitmaps. The last client with the files is 2460.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records       | Row bytes               |
| ------ | -------------- | ----------------------- | ----- | ------------- | ----------------------- |
| 2      | 1346 and later | `racecourse.dbss`       | 740   | 13 Row        | 52 to 60, 57 on average |
| 2      | 1346 and later | `racecourseoffset.dbss` | 160   | 13 Offset Row | 12                      |
| 1      | 1256 to 1341   | `racecourse.dbss`       | 688   | 13 Row        | 48 to 56, 53 on average |
| 1      | 1256 to 1341   | `racecourseoffset.dbss` | 160   | 13 Offset Row | 12                      |

| Layout | File                    | Known          | Unknown    |
| ------ | ----------------------- | -------------- | ---------- |
| 2      | `racecourse.dbss`       | 740 B (100.0%) | 0 B (0.0%) |
| 2      | `racecourseoffset.dbss` | 160 B (100.0%) | 0 B (0.0%) |
| 1      | `racecourse.dbss`       | 688 B (100.0%) | 0 B (0.0%) |
| 1      | `racecourseoffset.dbss` | 160 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `f9b41c557c2d`  |
| 3561   | No file  | `f9b41c557c2d`  |
| 3537   | No file  | `f9b41c557c2d`  |
| 3483   | No file  | `f9b41c557c2d`  |
| 3482   | No file  | `f9b41c557c2d`  |
| 3474   | No file  | `f9b41c557c2d`  |
| 3473   | No file  | `f9b41c557c2d`  |
| 3464   | No file  | `f9b41c557c2d`  |
| 3458   | No file  | `f9b41c557c2d`  |
| 3454   | No file  | `f9b41c557c2d`  |
| 3444   | No file  | `f9b41c557c2d`  |
| 3435   | No file  | `f9b41c557c2d`  |
| 3426   | No file  | `f9b41c557c2d`  |
| 3418   | No file  | `f9b41c557c2d`  |
| 3412   | No file  | `f9b41c557c2d`  |
| 3402   | No file  | `f9b41c557c2d`  |
| 3396   | No file  | `f9b41c557c2d`  |
| 3387   | No file  | `f9b41c557c2d`  |
| 3381   | No file  | `f9b41c557c2d`  |
| 3373   | No file  | `f9b41c557c2d`  |
| 3364   | No file  | `f9b41c557c2d`  |
| 3356   | No file  | `f9b41c557c2d`  |
| 3349   | No file  | `f9b41c557c2d`  |
| 3342   | No file  | `f9b41c557c2d`  |
| 3335   | No file  | `f9b41c557c2d`  |
| 3326   | No file  | `f9b41c557c2d`  |
| 3321   | No file  | `f9b41c557c2d`  |
| 3314   | No file  | `f9b41c557c2d`  |
| 3303   | No file  | `f9b41c557c2d`  |
| 3302   | No file  | `f9b41c557c2d`  |
| 3293   | No file  | `f9b41c557c2d`  |
| 3283   | No file  | `f9b41c557c2d`  |
| 3275   | No file  | `f9b41c557c2d`  |
| 3267   | No file  | `f9b41c557c2d`  |
| 3258   | No file  | `f9b41c557c2d`  |
| 3251   | No file  | `f9b41c557c2d`  |
| 3242   | No file  | `f9b41c557c2d`  |
| 3235   | No file  | `f9b41c557c2d`  |
| 3229   | No file  | `f9b41c557c2d`  |
| 3212   | No file  | `f9b41c557c2d`  |
| 3203   | No file  | `f9b41c557c2d`  |
| 3193   | No file  | `f9b41c557c2d`  |
| 3186   | No file  | `f9b41c557c2d`  |
| 3177   | No file  | `f9b41c557c2d`  |
| 3169   | No file  | `f9b41c557c2d`  |
| 3158   | No file  | `f9b41c557c2d`  |
| 3151   | No file  | `f9b41c557c2d`  |
| 3144   | No file  | `f9b41c557c2d`  |
| 3133   | No file  | `f9b41c557c2d`  |
| 3125   | No file  | `f9b41c557c2d`  |
| 3118   | No file  | `f9b41c557c2d`  |
| 3111   | No file  | `f9b41c557c2d`  |
| 3103   | No file  | `f9b41c557c2d`  |
| 3095   | No file  | `f9b41c557c2d`  |
| 3086   | No file  | `f9b41c557c2d`  |
| 3072   | No file  | `f9b41c557c2d`  |
| 3062   | No file  | `f9b41c557c2d`  |
| 3052   | No file  | `f9b41c557c2d`  |
| 3045   | No file  | `f9b41c557c2d`  |
| 3037   | No file  | `f9b41c557c2d`  |
| 3030   | No file  | `f9b41c557c2d`  |
| 3021   | No file  | `f9b41c557c2d`  |
| 3012   | No file  | `f9b41c557c2d`  |
| 3002   | No file  | `f9b41c557c2d`  |
| 2995   | No file  | `f9b41c557c2d`  |
| 2987   | No file  | `f9b41c557c2d`  |
| 2978   | No file  | `f9b41c557c2d`  |
| 2970   | No file  | `f9b41c557c2d`  |
| 2959   | No file  | `f9b41c557c2d`  |
| 2951   | No file  | `f9b41c557c2d`  |
| 2942   | No file  | `f9b41c557c2d`  |
| 2935   | No file  | `f9b41c557c2d`  |
| 2932   | No file  | `f9b41c557c2d`  |
| 2923   | No file  | `f9b41c557c2d`  |
| 2919   | No file  | `f9b41c557c2d`  |
| 2907   | No file  | `f9b41c557c2d`  |
| 2900   | No file  | `f9b41c557c2d`  |
| 2891   | No file  | `f9b41c557c2d`  |
| 2882   | No file  | `f9b41c557c2d`  |
| 2872   | No file  | `f9b41c557c2d`  |
| 2863   | No file  | `f9b41c557c2d`  |
| 2855   | No file  | `f9b41c557c2d`  |
| 2849   | No file  | `f9b41c557c2d`  |
| 2844   | No file  | `f9b41c557c2d`  |
| 2834   | No file  | `f9b41c557c2d`  |
| 2825   | No file  | `f9b41c557c2d`  |
| 2819   | No file  | `f9b41c557c2d`  |
| 2811   | No file  | `f9b41c557c2d`  |
| 2803   | No file  | `f9b41c557c2d`  |
| 2794   | No file  | `f9b41c557c2d`  |
| 2783   | No file  | `f9b41c557c2d`  |
| 2774   | No file  | `f9b41c557c2d`  |
| 2765   | No file  | `f9b41c557c2d`  |
| 2756   | No file  | `f9b41c557c2d`  |
| 2750   | No file  | `f9b41c557c2d`  |
| 2743   | No file  | `f9b41c557c2d`  |
| 2736   | No file  | `f9b41c557c2d`  |
| 2726   | No file  | `f9b41c557c2d`  |
| 2717   | No file  | `f9b41c557c2d`  |
| 2709   | No file  | `f9b41c557c2d`  |
| 2703   | No file  | `f9b41c557c2d`  |
| 2695   | No file  | `f9b41c557c2d`  |
| 2684   | No file  | `f9b41c557c2d`  |
| 2672   | No file  | `f9b41c557c2d`  |
| 2665   | No file  | `f9b41c557c2d`  |
| 2657   | No file  | `f9b41c557c2d`  |
| 2649   | No file  | `f9b41c557c2d`  |
| 2644   | No file  | `f9b41c557c2d`  |
| 2637   | No file  | `f9b41c557c2d`  |
| 2629   | No file  | `f9b41c557c2d`  |
| 2619   | No file  | `f9b41c557c2d`  |
| 2612   | No file  | `f9b41c557c2d`  |
| 2606   | No file  | `f9b41c557c2d`  |
| 2602   | No file  | `f9b41c557c2d`  |
| 2601   | No file  | `f9b41c557c2d`  |
| 2592   | No file  | `f9b41c557c2d`  |
| 2583   | No file  | `f9b41c557c2d`  |
| 2575   | No file  | `f9b41c557c2d`  |
| 2567   | No file  | `f9b41c557c2d`  |
| 2560   | No file  | `f9b41c557c2d`  |
| 2553   | No file  | `f9b41c557c2d`  |
| 2545   | No file  | `f9b41c557c2d`  |
| 2538   | No file  | `f9b41c557c2d`  |
| 2529   | No file  | `f9b41c557c2d`  |
| 2519   | No file  | `f9b41c557c2d`  |
| 2513   | No file  | `f9b41c557c2d`  |
| 2510   | No file  | `f9b41c557c2d`  |
| 2507   | No file  | `f9b41c557c2d`  |
| 2503   | No file  | `f9b41c557c2d`  |
| 2498   | No file  | `f9b41c557c2d`  |
| 2492   | No file  | `f9b41c557c2d`  |
| 2487   | No file  | `f9b41c557c2d`  |
| 2480   | No file  | `f9b41c557c2d`  |
| 2474   | No file  | `f9b41c557c2d`  |
| 2468   | No file  | `f9b41c557c2d`  |
| 2460   | Layout 2 | `f9b41c557c2d`  |
| 2453   | Layout 2 | `f9b41c557c2d`  |
| 2444   | Layout 2 | `f9b41c557c2d`  |
| 2438   | Layout 2 | `f9b41c557c2d`  |
| 2434   | Layout 2 | `f9b41c557c2d`  |
| 2429   | Layout 2 | `f9b41c557c2d`  |
| 2421   | Layout 2 | `f9b41c557c2d`  |
| 2414   | Layout 2 | `f9b41c557c2d`  |
| 2407   | Layout 2 | `f9b41c557c2d`  |
| 2401   | Layout 2 | `f9b41c557c2d`  |
| 2397   | Layout 2 | `f9b41c557c2d`  |
| 2393   | Layout 2 | `f9b41c557c2d`  |
| 2384   | Layout 2 | `f9b41c557c2d`  |
| 2378   | Layout 2 | `f9b41c557c2d`  |
| 2372   | Layout 2 | `f9b41c557c2d`  |
| 2358   | Layout 2 | `f9b41c557c2d`  |
| 2352   | Layout 2 | `f9b41c557c2d`  |
| 2347   | Layout 2 | `f9b41c557c2d`  |
| 2343   | Layout 2 | `f9b41c557c2d`  |
| 2335   | Layout 2 | `f9b41c557c2d`  |
| 2327   | Layout 2 | `f9b41c557c2d`  |
| 2324   | Layout 2 | `f9b41c557c2d`  |
| 2319   | Layout 2 | `f9b41c557c2d`  |
| 2313   | Layout 2 | `f9b41c557c2d`  |
| 2308   | Layout 2 | `f9b41c557c2d`  |
| 2302   | Layout 2 | `f9b41c557c2d`  |
| 2295   | Layout 2 | `f9b41c557c2d`  |
| 2290   | Layout 2 | `f9b41c557c2d`  |
| 2284   | Layout 2 | `f9b41c557c2d`  |
| 2276   | Layout 2 | `f9b41c557c2d`  |
| 2269   | Layout 2 | `f9b41c557c2d`  |
| 2259   | Layout 2 | `f9b41c557c2d`  |
| 2250   | Layout 2 | `f9b41c557c2d`  |
| 2243   | Layout 2 | `f9b41c557c2d`  |
| 2235   | Layout 2 | `f9b41c557c2d`  |
| 2229   | Layout 2 | `f9b41c557c2d`  |
| 2224   | Layout 2 | `f9b41c557c2d`  |
| 2218   | Layout 2 | `f9b41c557c2d`  |
| 2215   | Layout 2 | `f9b41c557c2d`  |
| 2207   | Layout 2 | `f9b41c557c2d`  |
| 2203   | Layout 2 | `f9b41c557c2d`  |
| 2196   | Layout 2 | `f9b41c557c2d`  |
| 2192   | Layout 2 | `f9b41c557c2d`  |
| 2189   | Layout 2 | `f9b41c557c2d`  |
| 2183   | Layout 2 | `f9b41c557c2d`  |
| 2179   | Layout 2 | `f9b41c557c2d`  |
| 2171   | Layout 2 | `f9b41c557c2d`  |
| 2163   | Layout 2 | `f9b41c557c2d`  |
| 2156   | Layout 2 | `f9b41c557c2d`  |
| 2151   | Layout 2 | `f9b41c557c2d`  |
| 2147   | Layout 2 | `f9b41c557c2d`  |
| 2142   | Layout 2 | `f9b41c557c2d`  |
| 2138   | Layout 2 | `f9b41c557c2d`  |
| 2134   | Layout 2 | `f9b41c557c2d`  |
| 2130   | Layout 2 | `f9b41c557c2d`  |
| 2122   | Layout 2 | `f9b41c557c2d`  |
| 2107   | Layout 2 | `f9b41c557c2d`  |
| 2098   | Layout 2 | `f9b41c557c2d`  |
| 2089   | Layout 2 | `f9b41c557c2d`  |
| 2081   | Layout 2 | `f9b41c557c2d`  |
| 2073   | Layout 2 | `f9b41c557c2d`  |
| 2067   | Layout 2 | `f9b41c557c2d`  |
| 2063   | Layout 2 | `f9b41c557c2d`  |
| 2059   | Layout 2 | `f9b41c557c2d`  |
| 2052   | Layout 2 | `f9b41c557c2d`  |
| 2044   | Layout 2 | `f9b41c557c2d`  |
| 2039   | Layout 2 | `f9b41c557c2d`  |
| 2032   | Layout 2 | `f9b41c557c2d`  |
| 2025   | Layout 2 | `f9b41c557c2d`  |
| 2011   | Layout 2 | `f9b41c557c2d`  |
| 2005   | Layout 2 | `f9b41c557c2d`  |
| 2000   | Layout 2 | `f9b41c557c2d`  |
| 1996   | Layout 2 | `f9b41c557c2d`  |
| 1991   | Layout 2 | `f9b41c557c2d`  |
| 1985   | Layout 2 | `f9b41c557c2d`  |
| 1980   | Layout 2 | `f9b41c557c2d`  |
| 1969   | Layout 2 | `f9b41c557c2d`  |
| 1964   | Layout 2 | `f9b41c557c2d`  |
| 1958   | Layout 2 | `f9b41c557c2d`  |
| 1950   | Layout 2 | `f9b41c557c2d`  |
| 1945   | Layout 2 | `f9b41c557c2d`  |
| 1937   | Layout 2 | `f9b41c557c2d`  |
| 1933   | Layout 2 | `f9b41c557c2d`  |
| 1927   | Layout 2 | `f9b41c557c2d`  |
| 1921   | Layout 2 | `f9b41c557c2d`  |
| 1914   | Layout 2 | `f9b41c557c2d`  |
| 1908   | Layout 2 | `f9b41c557c2d`  |
| 1897   | Layout 2 | `f9b41c557c2d`  |
| 1892   | Layout 2 | `f9b41c557c2d`  |
| 1886   | Layout 2 | `f9b41c557c2d`  |
| 1881   | Layout 2 | `f9b41c557c2d`  |
| 1871   | Layout 2 | `f9b41c557c2d`  |
| 1866   | Layout 2 | `f9b41c557c2d`  |
| 1862   | Layout 2 | `f9b41c557c2d`  |
| 1854   | Layout 2 | `f9b41c557c2d`  |
| 1846   | Layout 2 | `f9b41c557c2d`  |
| 1838   | Layout 2 | `f9b41c557c2d`  |
| 1832   | Layout 2 | `f9b41c557c2d`  |
| 1826   | Layout 2 | `f9b41c557c2d`  |
| 1822   | Layout 2 | `f9b41c557c2d`  |
| 1818   | Layout 2 | `f9b41c557c2d`  |
| 1804   | Layout 2 | `f9b41c557c2d`  |
| 1794   | Layout 2 | `f9b41c557c2d`  |
| 1790   | Layout 2 | `f9b41c557c2d`  |
| 1784   | Layout 2 | `f9b41c557c2d`  |
| 1774   | Layout 2 | `f9b41c557c2d`  |
| 1771   | Layout 2 | `f9b41c557c2d`  |
| 1762   | Layout 2 | `f9b41c557c2d`  |
| 1759   | Layout 2 | `f9b41c557c2d`  |
| 1754   | Layout 2 | `f9b41c557c2d`  |
| 1749   | Layout 2 | `f9b41c557c2d`  |
| 1743   | Layout 2 | `f9b41c557c2d`  |
| 1737   | Layout 2 | `f9b41c557c2d`  |
| 1731   | Layout 2 | `f9b41c557c2d`  |
| 1725   | Layout 2 | `f9b41c557c2d`  |
| 1717   | Layout 2 | `f9b41c557c2d`  |
| 1710   | Layout 2 | `f9b41c557c2d`  |
| 1704   | Layout 2 | `f9b41c557c2d`  |
| 1698   | Layout 2 | `f9b41c557c2d`  |
| 1690   | Layout 2 | `f9b41c557c2d`  |
| 1685   | Layout 2 | `f9b41c557c2d`  |
| 1680   | Layout 2 | `f9b41c557c2d`  |
| 1674   | Layout 2 | `f9b41c557c2d`  |
| 1668   | Layout 2 | `f9b41c557c2d`  |
| 1659   | Layout 2 | `f9b41c557c2d`  |
| 1649   | Layout 2 | `f9b41c557c2d`  |
| 1642   | Layout 2 | `f9b41c557c2d`  |
| 1636   | Layout 2 | `f9b41c557c2d`  |
| 1628   | Layout 2 | `f9b41c557c2d`  |
| 1622   | Layout 2 | `f9b41c557c2d`  |
| 1614   | Layout 2 | `f9b41c557c2d`  |
| 1608   | Layout 2 | `f9b41c557c2d`  |
| 1602   | Layout 2 | `f9b41c557c2d`  |
| 1598   | Layout 2 | `f9b41c557c2d`  |
| 1594   | Layout 2 | `f9b41c557c2d`  |
| 1590   | Layout 2 | `f9b41c557c2d`  |
| 1587   | Layout 2 | `f9b41c557c2d`  |
| 1584   | Layout 2 | `f9b41c557c2d`  |
| 1579   | Layout 2 | `f9b41c557c2d`  |
| 1572   | Layout 2 | `f9b41c557c2d`  |
| 1565   | Layout 2 | `f9b41c557c2d`  |
| 1559   | Layout 2 | `f9b41c557c2d`  |
| 1554   | Layout 2 | `f9b41c557c2d`  |
| 1547   | Layout 2 | `f9b41c557c2d`  |
| 1537   | Layout 2 | `f9b41c557c2d`  |
| 1529   | Layout 2 | `f9b41c557c2d`  |
| 1524   | Layout 2 | `f9b41c557c2d`  |
| 1519   | Layout 2 | `f9b41c557c2d`  |
| 1509   | Layout 2 | `f9b41c557c2d`  |
| 1506   | Layout 2 | `f9b41c557c2d`  |
| 1504   | Layout 2 | `f9b41c557c2d`  |
| 1500   | Layout 2 | `f9b41c557c2d`  |
| 1493   | Layout 2 | `f9b41c557c2d`  |
| 1489   | Layout 2 | `f9b41c557c2d`  |
| 1485   | Layout 2 | `f9b41c557c2d`  |
| 1481   | Layout 2 | `f9b41c557c2d`  |
| 1474   | Layout 2 | `f9b41c557c2d`  |
| 1466   | Layout 2 | `f9b41c557c2d`  |
| 1462   | Layout 2 | `f9b41c557c2d`  |
| 1459   | Layout 2 | `f9b41c557c2d`  |
| 1453   | Layout 2 | `f9b41c557c2d`  |
| 1450   | Layout 2 | `f9b41c557c2d`  |
| 1445   | Layout 2 | `f9b41c557c2d`  |
| 1439   | Layout 2 | `f9b41c557c2d`  |
| 1433   | Layout 2 | `f9b41c557c2d`  |
| 1430   | Layout 2 | `f9b41c557c2d`  |
| 1426   | Layout 2 | `f9b41c557c2d`  |
| 1421   | Layout 2 | `f9b41c557c2d`  |
| 1417   | Layout 2 | `f9b41c557c2d`  |
| 1416   | Layout 2 | `f9b41c557c2d`  |
| 1409   | Layout 2 | `f9b41c557c2d`  |
| 1405   | Layout 2 | `f9b41c557c2d`  |
| 1401   | Layout 2 | `f9b41c557c2d`  |
| 1396   | Layout 2 | `f9b41c557c2d`  |
| 1391   | Layout 2 | `f9b41c557c2d`  |
| 1390   | Layout 2 | `f9b41c557c2d`  |
| 1386   | Layout 2 | `f9b41c557c2d`  |
| 1381   | Layout 2 | `f9b41c557c2d`  |
| 1379   | Layout 2 | `f9b41c557c2d`  |
| 1372   | Layout 2 | `f9b41c557c2d`  |
| 1366   | Layout 2 | `f9b41c557c2d`  |
| 1364   | Layout 2 | `f9b41c557c2d`  |
| 1363   | Layout 2 | `f9b41c557c2d`  |
| 1360   | Layout 2 | `f9b41c557c2d`  |
| 1358   | Layout 2 | `f9b41c557c2d`  |
| 1355   | Layout 2 | `f9b41c557c2d`  |
| 1351   | Layout 2 | `f9b41c557c2d`  |
| 1348   | Layout 2 | `f9b41c557c2d`  |
| 1346   | Layout 2 | `f9b41c557c2d`  |
| 1341   | Layout 1 | `f9b41c557c2d`  |
| 1340   | Layout 1 | `f9b41c557c2d`  |
| 1338   | Layout 1 | `f9b41c557c2d`  |
| 1335   | Layout 1 | `f9b41c557c2d`  |
| 1333   | Layout 1 | `f9b41c557c2d`  |
| 1329   | Layout 1 | `f9b41c557c2d`  |
| 1327   | Layout 1 | `f9b41c557c2d`  |
| 1324   | Layout 1 | `f9b41c557c2d`  |
| 1321   | Layout 1 | `f9b41c557c2d`  |
| 1319   | Layout 1 | `f9b41c557c2d`  |
| 1318   | Layout 1 | `f9b41c557c2d`  |
| 1316   | Layout 1 | `f9b41c557c2d`  |
| 1313   | Layout 1 | `f9b41c557c2d`  |
| 1311   | Layout 1 | `f9b41c557c2d`  |
| 1309   | Layout 1 | `f9b41c557c2d`  |
| 1304   | Layout 1 | `f9b41c557c2d`  |
| 1292   | Layout 1 | `f9b41c557c2d`  |
| 1286   | Layout 1 | `f9b41c557c2d`  |
| 1280   | Layout 1 | `f9b41c557c2d`  |
| 1276   | Layout 1 | `f9b41c557c2d`  |
| 1267   | No file  | `f9b41c557c2d`  |
| 1261   | No file  | `f9b41c557c2d`  |
| 1256   | Layout 1 | `f9b41c557c2d`  |
| 1250   | No file  | `f9b41c557c2d`  |
| 1246   | No file  | `f9b41c557c2d`  |
| 1239   | No file  | `f9b41c557c2d`  |
| 1230   | No file  | `f9b41c557c2d`  |
| 1226   | No file  | `f9b41c557c2d`  |
| 1220   | No file  | `f9b41c557c2d`  |
| 1217   | No file  | `f9b41c557c2d`  |
| 1211   | No file  | `f9b41c557c2d`  |
| 1210   | No file  | `f9b41c557c2d`  |
| 1208   | No file  | `f9b41c557c2d`  |
| 1203   | No file  | `f9b41c557c2d`  |
| 1197   | No file  | `f9b41c557c2d`  |
| 1194   | No file  | `f9b41c557c2d`  |
| 1192   | No file  | `f9b41c557c2d`  |
| 1187   | No file  | `f9b41c557c2d`  |
| 1183   | No file  | `f9b41c557c2d`  |
| 1177   | No file  | `f9b41c557c2d`  |
| 1173   | No file  | `f9b41c557c2d`  |
| 1167   | No file  | `f9b41c557c2d`  |
| 1164   | No file  | `f9b41c557c2d`  |
| 1156   | No file  | `f9b41c557c2d`  |
| 1149   | No file  | `f9b41c557c2d`  |
| 1144   | No file  | `f9b41c557c2d`  |
| 1137   | No file  | `f9b41c557c2d`  |
| 1132   | No file  | `f9b41c557c2d`  |
| 1127   | No file  | `f9b41c557c2d`  |
| 1122   | No file  | `f9b41c557c2d`  |
| 1118   | No file  | `f9b41c557c2d`  |
| 1114   | No file  | `f9b41c557c2d`  |
| 1109   | No file  | `f9b41c557c2d`  |
| 1102   | No file  | `f9b41c557c2d`  |
| 1096   | No file  | `f9b41c557c2d`  |
| 1088   | No file  | `f9b41c557c2d`  |
| 1081   | No file  | `f9b41c557c2d`  |
| 1076   | No file  | `f9b41c557c2d`  |
| 1069   | No file  | `f9b41c557c2d`  |
| 1064   | No file  | `f9b41c557c2d`  |
| 1058   | No file  | `f9b41c557c2d`  |
| 1051   | No file  | `f9b41c557c2d`  |
| 1044   | No file  | `f9b41c557c2d`  |
| 1036   | No file  | `f9b41c557c2d`  |
| 1026   | No file  | `f9b41c557c2d`  |
| 1016   | No file  | `f9b41c557c2d`  |
| 1009   | No file  | `f9b41c557c2d`  |
| 1005   | No file  | `f9b41c557c2d`  |
| 1000   | No file  | `f9b41c557c2d`  |
| 998    | No file  | `f9b41c557c2d`  |
| 990    | No file  | `f9b41c557c2d`  |
| 979    | No file  | `f9b41c557c2d`  |
| 972    | No file  | `f9b41c557c2d`  |
| 963    | No file  | `f9b41c557c2d`  |
| 955    | No file  | `f9b41c557c2d`  |
| 946    | No file  | `f9b41c557c2d`  |
| 938    | No file  | `f9b41c557c2d`  |
| 927    | No file  | `f9b41c557c2d`  |
| 911    | No file  | `f9b41c557c2d`  |
| 904    | No file  | `f9b41c557c2d`  |
| 899    | No file  | `f9b41c557c2d`  |
| 894    | No file  | `f9b41c557c2d`  |
| 885    | No file  | `f9b41c557c2d`  |
| 879    | No file  | `f9b41c557c2d`  |
| 872    | No file  | `f9b41c557c2d`  |
| 864    | No file  | `f9b41c557c2d`  |
| 855    | No file  | `f9b41c557c2d`  |
| 853    | No file  | `f9b41c557c2d`  |
| 845    | No file  | `f9b41c557c2d`  |
| 837    | No file  | `f9b41c557c2d`  |
| 829    | No file  | `f9b41c557c2d`  |
| 822    | No file  | `f9b41c557c2d`  |
| 814    | No file  | `f9b41c557c2d`  |
| 805    | No file  | `f9b41c557c2d`  |
| 794    | No file  | `f9b41c557c2d`  |
| 787    | No file  | `f9b41c557c2d`  |
| 780    | No file  | `f9b41c557c2d`  |
| 771    | No file  | `f9b41c557c2d`  |
| 760    | No file  | `f9b41c557c2d`  |
| 748    | No file  | `f9b41c557c2d`  |
| 741    | No file  | `f9b41c557c2d`  |
| 736    | No file  | `f9b41c557c2d`  |
| 731    | No file  | `f9b41c557c2d`  |
| 723    | No file  | `f9b41c557c2d`  |
| 711    | No file  | `f9b41c557c2d`  |
| 707    | No file  | `f9b41c557c2d`  |
| 697    | No file  | `f9b41c557c2d`  |
| 689    | No file  | `f9b41c557c2d`  |
| 683    | No file  | `f9b41c557c2d`  |
| 678    | No file  | `f9b41c557c2d`  |
| 670    | No file  | `f9b41c557c2d`  |
| 661    | No file  | `f9b41c557c2d`  |
| 656    | No file  | `f9b41c557c2d`  |
| 652    | No file  | `f9b41c557c2d`  |
| 643    | No file  | `f9b41c557c2d`  |
| 637    | No file  | `f9b41c557c2d`  |
| 630    | No file  | `f9b41c557c2d`  |
| 627    | No file  | `f9b41c557c2d`  |
| 621    | No file  | `f9b41c557c2d`  |
| 617    | No file  | `f9b41c557c2d`  |
| 615    | No file  | `f9b41c557c2d`  |
| 606    | No file  | `f9b41c557c2d`  |
| 599    | No file  | `f9b41c557c2d`  |
| 592    | No file  | `f9b41c557c2d`  |
| 586    | No file  | `f9b41c557c2d`  |
| 577    | No file  | `f9b41c557c2d`  |
| 569    | No file  | `f9b41c557c2d`  |
| 561    | No file  | `f9b41c557c2d`  |
| 554    | No file  | `f9b41c557c2d`  |
| 542    | No file  | `f9b41c557c2d`  |
| 532    | No file  | `f9b41c557c2d`  |
| 531    | No file  | `f9b41c557c2d`  |
| 526    | No file  | `f9b41c557c2d`  |
| 521    | No file  | `f9b41c557c2d`  |
| 517    | No file  | `f9b41c557c2d`  |
| 510    | No file  | `f9b41c557c2d`  |
| 508    | No file  | `f9b41c557c2d`  |
| 504    | No file  | `f9b41c557c2d`  |
| 497    | No file  | `f9b41c557c2d`  |
| 491    | No file  | `f9b41c557c2d`  |
| 485    | No file  | `f9b41c557c2d`  |
| 478    | No file  | `f9b41c557c2d`  |
| 472    | No file  | `f9b41c557c2d`  |
| 466    | No file  | `f9b41c557c2d`  |
| 457    | No file  | `f9b41c557c2d`  |
| 452    | No file  | `f9b41c557c2d`  |
| 449    | No file  | `f9b41c557c2d`  |
| 435    | No file  | `f9b41c557c2d`  |

<!-- versions:end -->

## Companion Files

| File | Required | Role |
| ---- | -------- | ---- |
| `racecourseoffset.dbss` | Optional | `course_key -> (data_offset, data_size)` of every row. The parser walks the main file without it |
| `languagedata_en.loc` | Optional | Node names (type 29) |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | count | Number of courses, `13` |
| `+0x04` | Row[count] | rows | See Row |

### Row (variable: 40 bytes + nodes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | course_key | Row key |
| `+0x04` | u32 | course_key_dup | Equals `course_key` |
| `+0x08` | f32[3] | start_position | World position x, y, z |
| `+0x14` | f32[3] | destination_position | World position x, y, z |
| `+0x20` | u64 | node_count | Number of `nodes`, up to `5` |
| `+0x28` | u32[node_count] | nodes | Node keys in course order, `1159` Ahto Farm to `1151` Sarma Outpost on course 13 |

### `racecourseoffset.dbss`

Bare offset table into `racecourse.dbss` (no PABR magic, no trailer).

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | count | Equals the `racecourse.dbss` count |
| `+0x04` | Offset Row[count] | rows | See Offset Row |

### Offset Row (12 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | course_key | |
| `+0x04` | u32 | data_offset | Absolute offset of the row's `course_key_dup` |
| `+0x08` | u32 | data_size | From `course_key_dup` to the end of the row |

On every client with the files each index row points at the course of its
key, and the rows cover the main file.

## Layout 1

A row stores its key once, and `data_offset` is the start of the row.

### Row (variable: 36 bytes + nodes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | course_key | |
| `+0x04` | f32[3] | start_position | |
| `+0x10` | f32[3] | destination_position | |
| `+0x1C` | u64 | node_count | |
| `+0x24` | u32[node_count] | nodes | |

## Field Names

The names are columns of the `HorseRaceCourse` sheet of the version 1784
server datasheets. All 13 rows equal the file in every column, the positions
as f32. The sheet has five node columns, `Node1` to `Node5`, and the file
leaves the empty ones out.

## Notes

- Client 1256 has both files, clients 1261 and 1267 have neither, and client
  1276 ships the files of client 1256 again.
