# `floatfishing.dbss` Format

## Purpose

The fish drop groups of the fishing points that float on open water (the
`Fishing Point` and `Clearwater Fishing Point` characters that
[`floatfishingpoint.dbss`](floatfishingpoint_dbss.md) spawns). Each row is
one fishing group: five drop slots (treasure, rare, large, general, junk),
each an item drop group and its chance. Companion `floatfishingoffset.dbss`
lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes  | Records        | Row bytes |
| ------ | -------------- | ------------------------- | ------ | -------------- | --------- |
| 2      | 2726 and later | `floatfishing.dbss`       | 29,264 | 418 Row        | 70        |
| 2      | 2726 and later | `floatfishingoffset.dbss` | 4,184  | 418 Offset Row | 10        |
| 1      | 1267 to 2717   | `floatfishing.dbss`       | 25,084 | 418 Row        | 60        |
| 1      | 1267 to 2717   | `floatfishingoffset.dbss` | 4,184  | 418 Offset Row | 10        |

| Layout | File                      | Known             | Unknown    |
| ------ | ------------------------- | ----------------- | ---------- |
| 2      | `floatfishing.dbss`       | 29,264 B (100.0%) | 0 B (0.0%) |
| 2      | `floatfishingoffset.dbss` | 4,184 B (100.0%)  | 0 B (0.0%) |
| 1      | `floatfishing.dbss`       | 25,084 B (100.0%) | 0 B (0.0%) |
| 1      | `floatfishingoffset.dbss` | 4,184 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `7bc8753439a5`  |
| 3561   | Layout 2 | `7bc8753439a5`  |
| 3537   | Layout 2 | `7bc8753439a5`  |
| 3483   | Layout 2 | `7bc8753439a5`  |
| 3482   | Layout 2 | `7bc8753439a5`  |
| 3474   | Layout 2 | `7bc8753439a5`  |
| 3473   | Layout 2 | `7bc8753439a5`  |
| 3464   | Layout 2 | `7bc8753439a5`  |
| 3458   | Layout 2 | `7bc8753439a5`  |
| 3454   | Layout 2 | `7bc8753439a5`  |
| 3444   | Layout 2 | `7bc8753439a5`  |
| 3435   | Layout 2 | `7bc8753439a5`  |
| 3426   | Layout 2 | `7bc8753439a5`  |
| 3418   | Layout 2 | `7bc8753439a5`  |
| 3412   | Layout 2 | `7bc8753439a5`  |
| 3402   | Layout 2 | `7bc8753439a5`  |
| 3396   | Layout 2 | `7bc8753439a5`  |
| 3387   | Layout 2 | `7bc8753439a5`  |
| 3381   | Layout 2 | `7bc8753439a5`  |
| 3373   | Layout 2 | `7bc8753439a5`  |
| 3364   | Layout 2 | `7bc8753439a5`  |
| 3356   | Layout 2 | `7bc8753439a5`  |
| 3349   | Layout 2 | `7bc8753439a5`  |
| 3342   | Layout 2 | `7bc8753439a5`  |
| 3335   | Layout 2 | `7bc8753439a5`  |
| 3326   | Layout 2 | `7bc8753439a5`  |
| 3321   | Layout 2 | `7bc8753439a5`  |
| 3314   | Layout 2 | `7bc8753439a5`  |
| 3303   | Layout 2 | `7bc8753439a5`  |
| 3302   | Layout 2 | `7bc8753439a5`  |
| 3293   | Layout 2 | `7bc8753439a5`  |
| 3283   | Layout 2 | `7bc8753439a5`  |
| 3275   | Layout 2 | `7bc8753439a5`  |
| 3267   | Layout 2 | `7bc8753439a5`  |
| 3258   | Layout 2 | `7bc8753439a5`  |
| 3251   | Layout 2 | `7bc8753439a5`  |
| 3242   | Layout 2 | `7bc8753439a5`  |
| 3235   | Layout 2 | `7bc8753439a5`  |
| 3229   | Layout 2 | `7bc8753439a5`  |
| 3212   | Layout 2 | `7bc8753439a5`  |
| 3203   | Layout 2 | `7bc8753439a5`  |
| 3193   | Layout 2 | `7bc8753439a5`  |
| 3186   | Layout 2 | `7bc8753439a5`  |
| 3177   | Layout 2 | `7bc8753439a5`  |
| 3169   | Layout 2 | `7bc8753439a5`  |
| 3158   | Layout 2 | `7bc8753439a5`  |
| 3151   | Layout 2 | `7bc8753439a5`  |
| 3144   | Layout 2 | `7bc8753439a5`  |
| 3133   | Layout 2 | `7bc8753439a5`  |
| 3125   | Layout 2 | `7bc8753439a5`  |
| 3118   | Layout 2 | `7bc8753439a5`  |
| 3111   | Layout 2 | `7bc8753439a5`  |
| 3103   | Layout 2 | `7bc8753439a5`  |
| 3095   | Layout 2 | `7bc8753439a5`  |
| 3086   | Layout 2 | `7bc8753439a5`  |
| 3072   | Layout 2 | `7bc8753439a5`  |
| 3062   | Layout 2 | `7bc8753439a5`  |
| 3052   | Layout 2 | `7bc8753439a5`  |
| 3045   | Layout 2 | `7bc8753439a5`  |
| 3037   | Layout 2 | `7bc8753439a5`  |
| 3030   | Layout 2 | `7bc8753439a5`  |
| 3021   | Layout 2 | `7bc8753439a5`  |
| 3012   | Layout 2 | `7bc8753439a5`  |
| 3002   | Layout 2 | `7bc8753439a5`  |
| 2995   | Layout 2 | `7bc8753439a5`  |
| 2987   | Layout 2 | `7bc8753439a5`  |
| 2978   | Layout 2 | `7bc8753439a5`  |
| 2970   | Layout 2 | `7bc8753439a5`  |
| 2959   | Layout 2 | `7bc8753439a5`  |
| 2951   | Layout 2 | `7bc8753439a5`  |
| 2942   | Layout 2 | `7bc8753439a5`  |
| 2935   | Layout 2 | `7bc8753439a5`  |
| 2932   | Layout 2 | `7bc8753439a5`  |
| 2923   | Layout 2 | `7bc8753439a5`  |
| 2919   | Layout 2 | `7bc8753439a5`  |
| 2907   | Layout 2 | `7bc8753439a5`  |
| 2900   | Layout 2 | `7bc8753439a5`  |
| 2891   | Layout 2 | `7bc8753439a5`  |
| 2882   | Layout 2 | `7bc8753439a5`  |
| 2872   | Layout 2 | `7bc8753439a5`  |
| 2863   | Layout 2 | `7bc8753439a5`  |
| 2855   | Layout 2 | `7bc8753439a5`  |
| 2849   | Layout 2 | `7bc8753439a5`  |
| 2844   | Layout 2 | `7bc8753439a5`  |
| 2834   | Layout 2 | `7bc8753439a5`  |
| 2825   | Layout 2 | `7bc8753439a5`  |
| 2819   | Layout 2 | `7bc8753439a5`  |
| 2811   | Layout 2 | `7bc8753439a5`  |
| 2803   | Layout 2 | `7bc8753439a5`  |
| 2794   | Layout 2 | `7bc8753439a5`  |
| 2783   | Layout 2 | `7bc8753439a5`  |
| 2774   | Layout 2 | `7bc8753439a5`  |
| 2765   | Layout 2 | `7bc8753439a5`  |
| 2756   | Layout 2 | `7bc8753439a5`  |
| 2750   | Layout 2 | `7bc8753439a5`  |
| 2743   | Layout 2 | `7bc8753439a5`  |
| 2736   | Layout 2 | `7bc8753439a5`  |
| 2726   | Layout 2 | `7bc8753439a5`  |
| 2717   | Layout 1 | `7bc8753439a5`  |
| 2709   | Layout 1 | `7bc8753439a5`  |
| 2703   | Layout 1 | `7bc8753439a5`  |
| 2695   | Layout 1 | `7bc8753439a5`  |
| 2684   | Layout 1 | `7bc8753439a5`  |
| 2672   | Layout 1 | `7bc8753439a5`  |
| 2665   | Layout 1 | `7bc8753439a5`  |
| 2657   | Layout 1 | `7bc8753439a5`  |
| 2649   | Layout 1 | `7bc8753439a5`  |
| 2644   | Layout 1 | `7bc8753439a5`  |
| 2637   | Layout 1 | `7bc8753439a5`  |
| 2629   | Layout 1 | `7bc8753439a5`  |
| 2619   | Layout 1 | `7bc8753439a5`  |
| 2612   | Layout 1 | `7bc8753439a5`  |
| 2606   | Layout 1 | `7bc8753439a5`  |
| 2602   | Layout 1 | `7bc8753439a5`  |
| 2601   | Layout 1 | `7bc8753439a5`  |
| 2592   | Layout 1 | `7bc8753439a5`  |
| 2583   | Layout 1 | `7bc8753439a5`  |
| 2575   | Layout 1 | `7bc8753439a5`  |
| 2567   | Layout 1 | `7bc8753439a5`  |
| 2560   | Layout 1 | `7bc8753439a5`  |
| 2553   | Layout 1 | `7bc8753439a5`  |
| 2545   | Layout 1 | `7bc8753439a5`  |
| 2538   | Layout 1 | `7bc8753439a5`  |
| 2529   | Layout 1 | `7bc8753439a5`  |
| 2519   | Layout 1 | `7bc8753439a5`  |
| 2513   | Layout 1 | `7bc8753439a5`  |
| 2510   | Layout 1 | `7bc8753439a5`  |
| 2507   | Layout 1 | `7bc8753439a5`  |
| 2503   | Layout 1 | `7bc8753439a5`  |
| 2498   | Layout 1 | `7bc8753439a5`  |
| 2492   | Layout 1 | `7bc8753439a5`  |
| 2487   | Layout 1 | `7bc8753439a5`  |
| 2480   | Layout 1 | `7bc8753439a5`  |
| 2474   | Layout 1 | `7bc8753439a5`  |
| 2468   | Layout 1 | `7bc8753439a5`  |
| 2460   | Layout 1 | `7bc8753439a5`  |
| 2453   | Layout 1 | `7bc8753439a5`  |
| 2444   | Layout 1 | `7bc8753439a5`  |
| 2438   | Layout 1 | `7bc8753439a5`  |
| 2434   | Layout 1 | `7bc8753439a5`  |
| 2429   | Layout 1 | `7bc8753439a5`  |
| 2421   | Layout 1 | `7bc8753439a5`  |
| 2414   | Layout 1 | `7bc8753439a5`  |
| 2407   | Layout 1 | `7bc8753439a5`  |
| 2401   | Layout 1 | `7bc8753439a5`  |
| 2397   | Layout 1 | `7bc8753439a5`  |
| 2393   | Layout 1 | `7bc8753439a5`  |
| 2384   | Layout 1 | `7bc8753439a5`  |
| 2378   | Layout 1 | `7bc8753439a5`  |
| 2372   | Layout 1 | `7bc8753439a5`  |
| 2358   | Layout 1 | `7bc8753439a5`  |
| 2352   | Layout 1 | `7bc8753439a5`  |
| 2347   | Layout 1 | `7bc8753439a5`  |
| 2343   | Layout 1 | `7bc8753439a5`  |
| 2335   | Layout 1 | `7bc8753439a5`  |
| 2327   | Layout 1 | `7bc8753439a5`  |
| 2324   | Layout 1 | `7bc8753439a5`  |
| 2319   | Layout 1 | `7bc8753439a5`  |
| 2313   | Layout 1 | `7bc8753439a5`  |
| 2308   | Layout 1 | `7bc8753439a5`  |
| 2302   | Layout 1 | `7bc8753439a5`  |
| 2295   | Layout 1 | `7bc8753439a5`  |
| 2290   | Layout 1 | `7bc8753439a5`  |
| 2284   | Layout 1 | `7bc8753439a5`  |
| 2276   | Layout 1 | `7bc8753439a5`  |
| 2269   | Layout 1 | `7bc8753439a5`  |
| 2259   | Layout 1 | `7bc8753439a5`  |
| 2250   | Layout 1 | `7bc8753439a5`  |
| 2243   | Layout 1 | `7bc8753439a5`  |
| 2235   | Layout 1 | `7bc8753439a5`  |
| 2229   | Layout 1 | `7bc8753439a5`  |
| 2224   | Layout 1 | `7bc8753439a5`  |
| 2218   | Layout 1 | `7bc8753439a5`  |
| 2215   | Layout 1 | `7bc8753439a5`  |
| 2207   | Layout 1 | `7bc8753439a5`  |
| 2203   | Layout 1 | `7bc8753439a5`  |
| 2196   | Layout 1 | `7bc8753439a5`  |
| 2192   | Layout 1 | `7bc8753439a5`  |
| 2189   | Layout 1 | `7bc8753439a5`  |
| 2183   | Layout 1 | `7bc8753439a5`  |
| 2179   | Layout 1 | `7bc8753439a5`  |
| 2171   | Layout 1 | `7bc8753439a5`  |
| 2163   | Layout 1 | `7bc8753439a5`  |
| 2156   | Layout 1 | `7bc8753439a5`  |
| 2151   | Layout 1 | `7bc8753439a5`  |
| 2147   | Layout 1 | `7bc8753439a5`  |
| 2142   | Layout 1 | `7bc8753439a5`  |
| 2138   | Layout 1 | `7bc8753439a5`  |
| 2134   | Layout 1 | `7bc8753439a5`  |
| 2130   | Layout 1 | `7bc8753439a5`  |
| 2122   | Layout 1 | `7bc8753439a5`  |
| 2107   | Layout 1 | `7bc8753439a5`  |
| 2098   | Layout 1 | `7bc8753439a5`  |
| 2089   | Layout 1 | `7bc8753439a5`  |
| 2081   | Layout 1 | `7bc8753439a5`  |
| 2073   | Layout 1 | `7bc8753439a5`  |
| 2067   | Layout 1 | `7bc8753439a5`  |
| 2063   | Layout 1 | `7bc8753439a5`  |
| 2059   | Layout 1 | `7bc8753439a5`  |
| 2052   | Layout 1 | `7bc8753439a5`  |
| 2044   | Layout 1 | `7bc8753439a5`  |
| 2039   | Layout 1 | `7bc8753439a5`  |
| 2032   | Layout 1 | `7bc8753439a5`  |
| 2025   | Layout 1 | `7bc8753439a5`  |
| 2011   | Layout 1 | `7bc8753439a5`  |
| 2005   | Layout 1 | `7bc8753439a5`  |
| 2000   | Layout 1 | `7bc8753439a5`  |
| 1996   | Layout 1 | `7bc8753439a5`  |
| 1991   | Layout 1 | `7bc8753439a5`  |
| 1985   | Layout 1 | `7bc8753439a5`  |
| 1980   | Layout 1 | `7bc8753439a5`  |
| 1969   | Layout 1 | `7bc8753439a5`  |
| 1964   | Layout 1 | `7bc8753439a5`  |
| 1958   | Layout 1 | `7bc8753439a5`  |
| 1950   | Layout 1 | `7bc8753439a5`  |
| 1945   | Layout 1 | `7bc8753439a5`  |
| 1937   | Layout 1 | `7bc8753439a5`  |
| 1933   | Layout 1 | `7bc8753439a5`  |
| 1927   | Layout 1 | `7bc8753439a5`  |
| 1921   | Layout 1 | `7bc8753439a5`  |
| 1914   | Layout 1 | `7bc8753439a5`  |
| 1908   | Layout 1 | `7bc8753439a5`  |
| 1897   | Layout 1 | `7bc8753439a5`  |
| 1892   | Layout 1 | `7bc8753439a5`  |
| 1886   | Layout 1 | `7bc8753439a5`  |
| 1881   | Layout 1 | `7bc8753439a5`  |
| 1871   | Layout 1 | `7bc8753439a5`  |
| 1866   | Layout 1 | `7bc8753439a5`  |
| 1862   | Layout 1 | `7bc8753439a5`  |
| 1854   | Layout 1 | `7bc8753439a5`  |
| 1846   | Layout 1 | `7bc8753439a5`  |
| 1838   | Layout 1 | `7bc8753439a5`  |
| 1832   | Layout 1 | `7bc8753439a5`  |
| 1826   | Layout 1 | `7bc8753439a5`  |
| 1822   | Layout 1 | `7bc8753439a5`  |
| 1818   | Layout 1 | `7bc8753439a5`  |
| 1804   | Layout 1 | `7bc8753439a5`  |
| 1794   | Layout 1 | `7bc8753439a5`  |
| 1790   | Layout 1 | `7bc8753439a5`  |
| 1784   | Layout 1 | `7bc8753439a5`  |
| 1774   | Layout 1 | `7bc8753439a5`  |
| 1771   | Layout 1 | `7bc8753439a5`  |
| 1762   | Layout 1 | `7bc8753439a5`  |
| 1759   | Layout 1 | `7bc8753439a5`  |
| 1754   | Layout 1 | `7bc8753439a5`  |
| 1749   | Layout 1 | `7bc8753439a5`  |
| 1743   | Layout 1 | `7bc8753439a5`  |
| 1737   | Layout 1 | `7bc8753439a5`  |
| 1731   | Layout 1 | `7bc8753439a5`  |
| 1725   | Layout 1 | `7bc8753439a5`  |
| 1717   | Layout 1 | `7bc8753439a5`  |
| 1710   | Layout 1 | `7bc8753439a5`  |
| 1704   | Layout 1 | `7bc8753439a5`  |
| 1698   | Layout 1 | `7bc8753439a5`  |
| 1690   | Layout 1 | `7bc8753439a5`  |
| 1685   | Layout 1 | `7bc8753439a5`  |
| 1680   | Layout 1 | `7bc8753439a5`  |
| 1674   | Layout 1 | `7bc8753439a5`  |
| 1668   | Layout 1 | `7bc8753439a5`  |
| 1659   | Layout 1 | `7bc8753439a5`  |
| 1649   | Layout 1 | `7bc8753439a5`  |
| 1642   | Layout 1 | `7bc8753439a5`  |
| 1636   | Layout 1 | `7bc8753439a5`  |
| 1628   | Layout 1 | `7bc8753439a5`  |
| 1622   | Layout 1 | `7bc8753439a5`  |
| 1614   | Layout 1 | `7bc8753439a5`  |
| 1608   | Layout 1 | `7bc8753439a5`  |
| 1602   | Layout 1 | `7bc8753439a5`  |
| 1598   | Layout 1 | `7bc8753439a5`  |
| 1594   | Layout 1 | `7bc8753439a5`  |
| 1590   | Layout 1 | `7bc8753439a5`  |
| 1587   | Layout 1 | `7bc8753439a5`  |
| 1584   | Layout 1 | `7bc8753439a5`  |
| 1579   | Layout 1 | `7bc8753439a5`  |
| 1572   | Layout 1 | `7bc8753439a5`  |
| 1565   | Layout 1 | `7bc8753439a5`  |
| 1559   | Layout 1 | `7bc8753439a5`  |
| 1554   | Layout 1 | `7bc8753439a5`  |
| 1547   | Layout 1 | `7bc8753439a5`  |
| 1537   | Layout 1 | `7bc8753439a5`  |
| 1529   | Layout 1 | `7bc8753439a5`  |
| 1524   | Layout 1 | `7bc8753439a5`  |
| 1519   | Layout 1 | `7bc8753439a5`  |
| 1509   | Layout 1 | `7bc8753439a5`  |
| 1506   | Layout 1 | `7bc8753439a5`  |
| 1504   | Layout 1 | `7bc8753439a5`  |
| 1500   | Layout 1 | `7bc8753439a5`  |
| 1493   | Layout 1 | `7bc8753439a5`  |
| 1489   | Layout 1 | `7bc8753439a5`  |
| 1485   | Layout 1 | `7bc8753439a5`  |
| 1481   | Layout 1 | `7bc8753439a5`  |
| 1474   | Layout 1 | `7bc8753439a5`  |
| 1466   | Layout 1 | `7bc8753439a5`  |
| 1462   | Layout 1 | `7bc8753439a5`  |
| 1459   | Layout 1 | `7bc8753439a5`  |
| 1453   | Layout 1 | `7bc8753439a5`  |
| 1450   | Layout 1 | `7bc8753439a5`  |
| 1445   | Layout 1 | `7bc8753439a5`  |
| 1439   | Layout 1 | `7bc8753439a5`  |
| 1433   | Layout 1 | `7bc8753439a5`  |
| 1430   | Layout 1 | `7bc8753439a5`  |
| 1426   | Layout 1 | `7bc8753439a5`  |
| 1421   | Layout 1 | `7bc8753439a5`  |
| 1417   | Layout 1 | `7bc8753439a5`  |
| 1416   | Layout 1 | `7bc8753439a5`  |
| 1409   | Layout 1 | `7bc8753439a5`  |
| 1405   | Layout 1 | `7bc8753439a5`  |
| 1401   | Layout 1 | `7bc8753439a5`  |
| 1396   | Layout 1 | `7bc8753439a5`  |
| 1391   | Layout 1 | `7bc8753439a5`  |
| 1390   | Layout 1 | `7bc8753439a5`  |
| 1386   | Layout 1 | `7bc8753439a5`  |
| 1381   | Layout 1 | `7bc8753439a5`  |
| 1379   | Layout 1 | `7bc8753439a5`  |
| 1372   | Layout 1 | `7bc8753439a5`  |
| 1366   | Layout 1 | `7bc8753439a5`  |
| 1364   | Layout 1 | `7bc8753439a5`  |
| 1363   | Layout 1 | `7bc8753439a5`  |
| 1360   | Layout 1 | `7bc8753439a5`  |
| 1358   | Layout 1 | `7bc8753439a5`  |
| 1355   | Layout 1 | `7bc8753439a5`  |
| 1351   | Layout 1 | `7bc8753439a5`  |
| 1348   | Layout 1 | `7bc8753439a5`  |
| 1346   | Layout 1 | `7bc8753439a5`  |
| 1341   | Layout 1 | `7bc8753439a5`  |
| 1340   | Layout 1 | `7bc8753439a5`  |
| 1338   | Layout 1 | `7bc8753439a5`  |
| 1335   | Layout 1 | `7bc8753439a5`  |
| 1333   | Layout 1 | `7bc8753439a5`  |
| 1329   | Layout 1 | `7bc8753439a5`  |
| 1327   | Layout 1 | `7bc8753439a5`  |
| 1324   | Layout 1 | `7bc8753439a5`  |
| 1321   | Layout 1 | `7bc8753439a5`  |
| 1319   | Layout 1 | `7bc8753439a5`  |
| 1318   | Layout 1 | `7bc8753439a5`  |
| 1316   | Layout 1 | `7bc8753439a5`  |
| 1313   | Layout 1 | `7bc8753439a5`  |
| 1311   | Layout 1 | `7bc8753439a5`  |
| 1309   | Layout 1 | `7bc8753439a5`  |
| 1304   | Layout 1 | `7bc8753439a5`  |
| 1292   | Layout 1 | `7bc8753439a5`  |
| 1286   | Layout 1 | `7bc8753439a5`  |
| 1280   | Layout 1 | `7bc8753439a5`  |
| 1276   | Layout 1 | `7bc8753439a5`  |
| 1267   | Layout 1 | `7bc8753439a5`  |
| 1261   | No file  | `7bc8753439a5`  |
| 1256   | No file  | `7bc8753439a5`  |
| 1250   | No file  | `7bc8753439a5`  |
| 1246   | No file  | `7bc8753439a5`  |
| 1239   | No file  | `7bc8753439a5`  |
| 1230   | No file  | `7bc8753439a5`  |
| 1226   | No file  | `7bc8753439a5`  |
| 1220   | No file  | `7bc8753439a5`  |
| 1217   | No file  | `7bc8753439a5`  |
| 1211   | No file  | `7bc8753439a5`  |
| 1210   | No file  | `7bc8753439a5`  |
| 1208   | No file  | `7bc8753439a5`  |
| 1203   | No file  | `7bc8753439a5`  |
| 1197   | No file  | `7bc8753439a5`  |
| 1194   | No file  | `7bc8753439a5`  |
| 1192   | No file  | `7bc8753439a5`  |
| 1187   | No file  | `7bc8753439a5`  |
| 1183   | No file  | `7bc8753439a5`  |
| 1177   | No file  | `7bc8753439a5`  |
| 1173   | No file  | `7bc8753439a5`  |
| 1167   | No file  | `7bc8753439a5`  |
| 1164   | No file  | `7bc8753439a5`  |
| 1156   | No file  | `7bc8753439a5`  |
| 1149   | No file  | `7bc8753439a5`  |
| 1144   | No file  | `7bc8753439a5`  |
| 1137   | No file  | `7bc8753439a5`  |
| 1132   | No file  | `7bc8753439a5`  |
| 1127   | No file  | `7bc8753439a5`  |
| 1122   | No file  | `7bc8753439a5`  |
| 1118   | No file  | `7bc8753439a5`  |
| 1114   | No file  | `7bc8753439a5`  |
| 1109   | No file  | `7bc8753439a5`  |
| 1102   | No file  | `7bc8753439a5`  |
| 1096   | No file  | `7bc8753439a5`  |
| 1088   | No file  | `7bc8753439a5`  |
| 1081   | No file  | `7bc8753439a5`  |
| 1076   | No file  | `7bc8753439a5`  |
| 1069   | No file  | `7bc8753439a5`  |
| 1064   | No file  | `7bc8753439a5`  |
| 1058   | No file  | `7bc8753439a5`  |
| 1051   | No file  | `7bc8753439a5`  |
| 1044   | No file  | `7bc8753439a5`  |
| 1036   | No file  | `7bc8753439a5`  |
| 1026   | No file  | `7bc8753439a5`  |
| 1016   | No file  | `7bc8753439a5`  |
| 1009   | No file  | `7bc8753439a5`  |
| 1005   | No file  | `7bc8753439a5`  |
| 1000   | No file  | `7bc8753439a5`  |
| 998    | No file  | `7bc8753439a5`  |
| 990    | No file  | `7bc8753439a5`  |
| 979    | No file  | `7bc8753439a5`  |
| 972    | No file  | `7bc8753439a5`  |
| 963    | No file  | `7bc8753439a5`  |
| 955    | No file  | `7bc8753439a5`  |
| 946    | No file  | `7bc8753439a5`  |
| 938    | No file  | `7bc8753439a5`  |
| 927    | No file  | `7bc8753439a5`  |
| 911    | No file  | `7bc8753439a5`  |
| 904    | No file  | `7bc8753439a5`  |
| 899    | No file  | `7bc8753439a5`  |
| 894    | No file  | `7bc8753439a5`  |
| 885    | No file  | `7bc8753439a5`  |
| 879    | No file  | `7bc8753439a5`  |
| 872    | No file  | `7bc8753439a5`  |
| 864    | No file  | `7bc8753439a5`  |
| 855    | No file  | `7bc8753439a5`  |
| 853    | No file  | `7bc8753439a5`  |
| 845    | No file  | `7bc8753439a5`  |
| 837    | No file  | `7bc8753439a5`  |
| 829    | No file  | `7bc8753439a5`  |
| 822    | No file  | `7bc8753439a5`  |
| 814    | No file  | `7bc8753439a5`  |
| 805    | No file  | `7bc8753439a5`  |
| 794    | No file  | `7bc8753439a5`  |
| 787    | No file  | `7bc8753439a5`  |
| 780    | No file  | `7bc8753439a5`  |
| 771    | No file  | `7bc8753439a5`  |
| 760    | No file  | `7bc8753439a5`  |
| 748    | No file  | `7bc8753439a5`  |
| 741    | No file  | `7bc8753439a5`  |
| 736    | No file  | `7bc8753439a5`  |
| 731    | No file  | `7bc8753439a5`  |
| 723    | No file  | `7bc8753439a5`  |
| 711    | No file  | `7bc8753439a5`  |
| 707    | No file  | `7bc8753439a5`  |
| 697    | No file  | `7bc8753439a5`  |
| 689    | No file  | `7bc8753439a5`  |
| 683    | No file  | `7bc8753439a5`  |
| 678    | No file  | `7bc8753439a5`  |
| 670    | No file  | `7bc8753439a5`  |
| 661    | No file  | `7bc8753439a5`  |
| 656    | No file  | `7bc8753439a5`  |
| 652    | No file  | `7bc8753439a5`  |
| 643    | No file  | `7bc8753439a5`  |
| 637    | No file  | `7bc8753439a5`  |
| 630    | No file  | `7bc8753439a5`  |
| 627    | No file  | `7bc8753439a5`  |
| 621    | No file  | `7bc8753439a5`  |
| 617    | No file  | `7bc8753439a5`  |
| 615    | No file  | `7bc8753439a5`  |
| 606    | No file  | `7bc8753439a5`  |
| 599    | No file  | `7bc8753439a5`  |
| 592    | No file  | `7bc8753439a5`  |
| 586    | No file  | `7bc8753439a5`  |
| 577    | No file  | `7bc8753439a5`  |
| 569    | No file  | `7bc8753439a5`  |
| 561    | No file  | `7bc8753439a5`  |
| 554    | No file  | `7bc8753439a5`  |
| 542    | No file  | `7bc8753439a5`  |
| 532    | No file  | `7bc8753439a5`  |
| 531    | No file  | `7bc8753439a5`  |
| 526    | No file  | `7bc8753439a5`  |
| 521    | No file  | `7bc8753439a5`  |
| 517    | No file  | `7bc8753439a5`  |
| 510    | No file  | `7bc8753439a5`  |
| 508    | No file  | `7bc8753439a5`  |
| 504    | No file  | `7bc8753439a5`  |
| 497    | No file  | `7bc8753439a5`  |
| 491    | No file  | `7bc8753439a5`  |
| 485    | No file  | `7bc8753439a5`  |
| 478    | No file  | `7bc8753439a5`  |
| 472    | No file  | `7bc8753439a5`  |
| 466    | No file  | `7bc8753439a5`  |
| 457    | No file  | `7bc8753439a5`  |
| 452    | No file  | `7bc8753439a5`  |
| 449    | No file  | `7bc8753439a5`  |
| 435    | No file  | `7bc8753439a5`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                                                   |
| ------------------------- | -------- | -------------------------------------------------------------------------------------- |
| `floatfishingoffset.dbss` | Optional | `fishing_group_key -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `floatfishingpoint.dbss`  | Optional | The fishing points that use each group, for the Points column                          |

All multi-byte values are little-endian.

## Layout 2

### File Layout

No `PABR` magic and no string table. A row count, then 70-byte rows; the
file ends after the last row.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

On client 3474 the file is 4 + 418 x 70 = 29,264 bytes.

### Row (70 bytes)

| Offset  | Type      | Field             | Notes                                                                                     |
| ------- | --------- | ----------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u16       | fishing_group_key | Unique; the `fishing_group_key` of a [`floatfishingpoint.dbss`](floatfishingpoint_dbss.md) row points here |
| `+0x02` | u32 | min_wait_time | `0` on every row of every client, see Field Names |
| `+0x06` | u32 | max_wait_time | `0` on every row of every client, see Field Names |
| `+0x0A` | u32 | point_remain_time | `0` on every row of every client, see Field Names |
| `+0x0E` | u32 | min_fish_count | `0` on every row of every client, see Field Names |
| `+0x12` | u32 | max_fish_count | `0` on every row of every client, see Field Names |
| `+0x16` | u32 | available_fishing_level | `0` on every row of every client, see Field Names |
| `+0x1A` | u32 | observe_fishing_level | `0` on every row of every client, see Field Names |
| `+0x1E` | u32[5]    | drop_ids          | Item drop group per slot, see Drop Slots; `0` for an empty slot                           |
| `+0x32` | u32[5]    | drop_rates        | Chance of each slot on the 1,000,000 = 100% scale; `0` for an empty slot                  |

The rows are not sorted by key; the file starts with `239`, `238`, `237`.

### `floatfishingoffset.dbss`

Bare offset table into `floatfishing.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                  |
| ------- | ----------------- | ----- | -------------------------------------- |
| `+0x00` | u32               | count | Equals the `floatfishing.dbss` count   |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                         |

### Offset Row (10 bytes)

| Offset  | Type | Field             | Notes                                                            |
| ------- | ---- | ----------------- | ---------------------------------------------------------------- |
| `+0x00` | u16  | fishing_group_key | Key of the row it points at                                      |
| `+0x02` | u32  | data_offset       | Absolute offset of the row in `floatfishing.dbss`, at its key    |
| `+0x06` | u32  | data_size         | `70` on every row: the whole row                                 |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in file order, and on clients 1784 and 3474 every one points at
the row with its key.

## Layout 1

### Row (60 bytes)

The drop groups are u16; every other field is as in Layout 2.

| Offset  | Type      | Field             | Notes                                       |
| ------- | --------- | ----------------- | ------------------------------------------- |
| `+0x00` | u16       | fishing_group_key |                                             |
| `+0x02` | u32 | min_wait_time |  |
| `+0x06` | u32 | max_wait_time |  |
| `+0x0A` | u32 | point_remain_time |  |
| `+0x0E` | u32 | min_fish_count |  |
| `+0x12` | u32 | max_fish_count |  |
| `+0x16` | u32 | available_fishing_level |  |
| `+0x1A` | u32 | observe_fishing_level |  |
| `+0x1E` | u16[5]    | drop_ids          |                                             |
| `+0x28` | u32[5]    | drop_rates        |                                             |

On client 1784 the file is 4 + 410 x 60 = 24,604 bytes, and the offset rows
give `60` as the size.

## Drop Slots

The slot names are the developer comments (`<주석>` row) of the
`FloatFishing_Table` sheet in the version 1784 server workbook
`datasheet_regiondatatable.xlsm`.

| Slot | `drop_ids` / `drop_rates` index | Sheet columns          | Comment          |
| ---- | ------------------------------- | ---------------------- | ---------------- |
| 1    | 0                               | `DropID1`, `DropRate1` | Treasure (`보물`) |
| 2    | 1                               | `DropID2`, `DropRate2` | Rare (`희귀`)     |
| 3    | 2                               | `DropID3`, `DropRate3` | Large (`대형`)    |
| 4    | 3                               | `DropID4`, `DropRate4` | General (`일반`)  |
| 5    | 4                               | `DropID5`, `DropRate5` | Junk (`잡템`)     |

On clients 1784 and 3474 every row fills slot 2 only, with rate
`1000000`. Client 3474 uses 20 drop groups there, `10916` to `10950`;
`10936` sits on 74 rows, `10935` on 44 and `10940` on 36. None of them is a
`group_id` of [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) or a subgroup of
`itemsubgroup.dbss`, so the client files do not say which fish they hold.

## Field Names

The `FloatFishing_Table` sheet of the version 1784 server datasheets has the
columns `FishingGroupKey`, `DropRate1`, `DropID1` to `DropRate5`, `DropID5`,
`MinWaitTime`, `MaxWaitTime`, `PointRemainTime`, `MinFishCount`,
`MaxFishCount`, `AvailableFishingLevel`, `ObserveFishingLevel` and
`ContentsGroupKey`. Its 410 rows match the 410 rows of client 1784 on the
key, all five `DropID` values and `DropRate2` (410 of 410). The sheet holds
`100` in the empty slots' `DropRate` columns; the client file holds `0`
there.

The seven u32 after the key follow the order of `MinWaitTime` to
`ObserveFishingLevel` in the sheet (checked in the game code of client 1784).
These columns carry the `%` (server-only) prefix in
`datasheet_regiondatatable.xlsm` and hold values there (`80830`, `110830`,
`1282211`, `1`, `1`, `11`, `21` on group 1), which a client build writes as
`0`.

## Notes

- Client 3474 holds the 410 groups of client 1784 unchanged and adds groups
  `440` to `447`.
- 16 groups have no fishing point in `floatfishingpoint.dbss` on client
  3474: `432` to `439`, the eight sheet rows with `ContentsGroupKey` `1633`
  whose points the client file leaves out, and the new `440` to `447`.
- The sheet's `ContentsGroupKey` column is not in the client file.
