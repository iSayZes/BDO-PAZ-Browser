# `floatfishingpoint.dbss` Format

## Purpose

The fishing points that float on open water: per point its size, a start
and an end position, the fish drop group of
[`floatfishing.dbss`](floatfishing_dbss.md) it uses, and the character it
spawns there (`917` Fishing Point or `915` Clearwater Fishing Point) with an
action index. Companion `floatfishingpointoffset.dbss` lists where every row
sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes  | Records        | Row bytes |
| ------ | -------------- | ------------------------------ | ------ | -------------- | --------- |
| 2      | 3561 and later | `floatfishingpoint.dbss`       | 17,692 | 402 Row        | 44        |
| 2      | 3561 and later | `floatfishingpointoffset.dbss` | 4,024  | 402 Offset Row | 10        |
| 1      | 1267 to 3537   | `floatfishingpoint.dbss`       | 16,888 | 402 Row        | 42        |
| 1      | 1267 to 3537   | `floatfishingpointoffset.dbss` | 4,024  | 402 Offset Row | 10        |

| Layout | File                           | Known            | Unknown         |
| ------ | ------------------------------ | ---------------- | --------------- |
| 2      | `floatfishingpoint.dbss`       | 13,270 B (75.0%) | 4,422 B (25.0%) |
| 2      | `floatfishingpointoffset.dbss` | 4,024 B (100.0%) | 0 B (0.0%)      |
| 1      | `floatfishingpoint.dbss`       | 12,466 B (73.8%) | 4,422 B (26.2%) |
| 1      | `floatfishingpointoffset.dbss` | 4,024 B (100.0%) | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `06bde35026f0`  |
| 3537   | Layout 1 | `06bde35026f0`  |
| 3483   | Layout 1 | `06bde35026f0`  |
| 3482   | Layout 1 | `06bde35026f0`  |
| 3474   | Layout 1 | `06bde35026f0`  |
| 3473   | Layout 1 | `06bde35026f0`  |
| 3464   | Layout 1 | `06bde35026f0`  |
| 3458   | Layout 1 | `06bde35026f0`  |
| 3454   | Layout 1 | `06bde35026f0`  |
| 3444   | Layout 1 | `06bde35026f0`  |
| 3435   | Layout 1 | `06bde35026f0`  |
| 3426   | Layout 1 | `06bde35026f0`  |
| 3418   | Layout 1 | `06bde35026f0`  |
| 3412   | Layout 1 | `06bde35026f0`  |
| 3402   | Layout 1 | `06bde35026f0`  |
| 3396   | Layout 1 | `06bde35026f0`  |
| 3387   | Layout 1 | `06bde35026f0`  |
| 3381   | Layout 1 | `06bde35026f0`  |
| 3373   | Layout 1 | `06bde35026f0`  |
| 3364   | Layout 1 | `06bde35026f0`  |
| 3356   | Layout 1 | `06bde35026f0`  |
| 3349   | Layout 1 | `06bde35026f0`  |
| 3342   | Layout 1 | `06bde35026f0`  |
| 3335   | Layout 1 | `06bde35026f0`  |
| 3326   | Layout 1 | `06bde35026f0`  |
| 3321   | Layout 1 | `06bde35026f0`  |
| 3314   | Layout 1 | `06bde35026f0`  |
| 3303   | Layout 1 | `06bde35026f0`  |
| 3302   | Layout 1 | `06bde35026f0`  |
| 3293   | Layout 1 | `06bde35026f0`  |
| 3283   | Layout 1 | `06bde35026f0`  |
| 3275   | Layout 1 | `06bde35026f0`  |
| 3267   | Layout 1 | `06bde35026f0`  |
| 3258   | Layout 1 | `06bde35026f0`  |
| 3251   | Layout 1 | `06bde35026f0`  |
| 3242   | Layout 1 | `06bde35026f0`  |
| 3235   | Layout 1 | `06bde35026f0`  |
| 3229   | Layout 1 | `06bde35026f0`  |
| 3212   | Layout 1 | `06bde35026f0`  |
| 3203   | Layout 1 | `06bde35026f0`  |
| 3193   | Layout 1 | `06bde35026f0`  |
| 3186   | Layout 1 | `06bde35026f0`  |
| 3177   | Layout 1 | `06bde35026f0`  |
| 3169   | Layout 1 | `06bde35026f0`  |
| 3158   | Layout 1 | `06bde35026f0`  |
| 3151   | Layout 1 | `06bde35026f0`  |
| 3144   | Layout 1 | `06bde35026f0`  |
| 3133   | Layout 1 | `06bde35026f0`  |
| 3125   | Layout 1 | `06bde35026f0`  |
| 3118   | Layout 1 | `06bde35026f0`  |
| 3111   | Layout 1 | `06bde35026f0`  |
| 3103   | Layout 1 | `06bde35026f0`  |
| 3095   | Layout 1 | `06bde35026f0`  |
| 3086   | Layout 1 | `06bde35026f0`  |
| 3072   | Layout 1 | `06bde35026f0`  |
| 3062   | Layout 1 | `06bde35026f0`  |
| 3052   | Layout 1 | `06bde35026f0`  |
| 3045   | Layout 1 | `06bde35026f0`  |
| 3037   | Layout 1 | `06bde35026f0`  |
| 3030   | Layout 1 | `06bde35026f0`  |
| 3021   | Layout 1 | `06bde35026f0`  |
| 3012   | Layout 1 | `06bde35026f0`  |
| 3002   | Layout 1 | `06bde35026f0`  |
| 2995   | Layout 1 | `06bde35026f0`  |
| 2987   | Layout 1 | `06bde35026f0`  |
| 2978   | Layout 1 | `06bde35026f0`  |
| 2970   | Layout 1 | `06bde35026f0`  |
| 2959   | Layout 1 | `06bde35026f0`  |
| 2951   | Layout 1 | `06bde35026f0`  |
| 2942   | Layout 1 | `06bde35026f0`  |
| 2935   | Layout 1 | `06bde35026f0`  |
| 2932   | Layout 1 | `06bde35026f0`  |
| 2923   | Layout 1 | `06bde35026f0`  |
| 2919   | Layout 1 | `06bde35026f0`  |
| 2907   | Layout 1 | `06bde35026f0`  |
| 2900   | Layout 1 | `06bde35026f0`  |
| 2891   | Layout 1 | `06bde35026f0`  |
| 2882   | Layout 1 | `06bde35026f0`  |
| 2872   | Layout 1 | `06bde35026f0`  |
| 2863   | Layout 1 | `06bde35026f0`  |
| 2855   | Layout 1 | `06bde35026f0`  |
| 2849   | Layout 1 | `06bde35026f0`  |
| 2844   | Layout 1 | `06bde35026f0`  |
| 2834   | Layout 1 | `06bde35026f0`  |
| 2825   | Layout 1 | `06bde35026f0`  |
| 2819   | Layout 1 | `06bde35026f0`  |
| 2811   | Layout 1 | `06bde35026f0`  |
| 2803   | Layout 1 | `06bde35026f0`  |
| 2794   | Layout 1 | `06bde35026f0`  |
| 2783   | Layout 1 | `06bde35026f0`  |
| 2774   | Layout 1 | `06bde35026f0`  |
| 2765   | Layout 1 | `06bde35026f0`  |
| 2756   | Layout 1 | `06bde35026f0`  |
| 2750   | Layout 1 | `06bde35026f0`  |
| 2743   | Layout 1 | `06bde35026f0`  |
| 2736   | Layout 1 | `06bde35026f0`  |
| 2726   | Layout 1 | `06bde35026f0`  |
| 2717   | Layout 1 | `06bde35026f0`  |
| 2709   | Layout 1 | `06bde35026f0`  |
| 2703   | Layout 1 | `06bde35026f0`  |
| 2695   | Layout 1 | `06bde35026f0`  |
| 2684   | Layout 1 | `06bde35026f0`  |
| 2672   | Layout 1 | `06bde35026f0`  |
| 2665   | Layout 1 | `06bde35026f0`  |
| 2657   | Layout 1 | `06bde35026f0`  |
| 2649   | Layout 1 | `06bde35026f0`  |
| 2644   | Layout 1 | `06bde35026f0`  |
| 2637   | Layout 1 | `06bde35026f0`  |
| 2629   | Layout 1 | `06bde35026f0`  |
| 2619   | Layout 1 | `06bde35026f0`  |
| 2612   | Layout 1 | `06bde35026f0`  |
| 2606   | Layout 1 | `06bde35026f0`  |
| 2602   | Layout 1 | `06bde35026f0`  |
| 2601   | Layout 1 | `06bde35026f0`  |
| 2592   | Layout 1 | `06bde35026f0`  |
| 2583   | Layout 1 | `06bde35026f0`  |
| 2575   | Layout 1 | `06bde35026f0`  |
| 2567   | Layout 1 | `06bde35026f0`  |
| 2560   | Layout 1 | `06bde35026f0`  |
| 2553   | Layout 1 | `06bde35026f0`  |
| 2545   | Layout 1 | `06bde35026f0`  |
| 2538   | Layout 1 | `06bde35026f0`  |
| 2529   | Layout 1 | `06bde35026f0`  |
| 2519   | Layout 1 | `06bde35026f0`  |
| 2513   | Layout 1 | `06bde35026f0`  |
| 2510   | Layout 1 | `06bde35026f0`  |
| 2507   | Layout 1 | `06bde35026f0`  |
| 2503   | Layout 1 | `06bde35026f0`  |
| 2498   | Layout 1 | `06bde35026f0`  |
| 2492   | Layout 1 | `06bde35026f0`  |
| 2487   | Layout 1 | `06bde35026f0`  |
| 2480   | Layout 1 | `06bde35026f0`  |
| 2474   | Layout 1 | `06bde35026f0`  |
| 2468   | Layout 1 | `06bde35026f0`  |
| 2460   | Layout 1 | `06bde35026f0`  |
| 2453   | Layout 1 | `06bde35026f0`  |
| 2444   | Layout 1 | `06bde35026f0`  |
| 2438   | Layout 1 | `06bde35026f0`  |
| 2434   | Layout 1 | `06bde35026f0`  |
| 2429   | Layout 1 | `06bde35026f0`  |
| 2421   | Layout 1 | `06bde35026f0`  |
| 2414   | Layout 1 | `06bde35026f0`  |
| 2407   | Layout 1 | `06bde35026f0`  |
| 2401   | Layout 1 | `06bde35026f0`  |
| 2397   | Layout 1 | `06bde35026f0`  |
| 2393   | Layout 1 | `06bde35026f0`  |
| 2384   | Layout 1 | `06bde35026f0`  |
| 2378   | Layout 1 | `06bde35026f0`  |
| 2372   | Layout 1 | `06bde35026f0`  |
| 2358   | Layout 1 | `06bde35026f0`  |
| 2352   | Layout 1 | `06bde35026f0`  |
| 2347   | Layout 1 | `06bde35026f0`  |
| 2343   | Layout 1 | `06bde35026f0`  |
| 2335   | Layout 1 | `06bde35026f0`  |
| 2327   | Layout 1 | `06bde35026f0`  |
| 2324   | Layout 1 | `06bde35026f0`  |
| 2319   | Layout 1 | `06bde35026f0`  |
| 2313   | Layout 1 | `06bde35026f0`  |
| 2308   | Layout 1 | `06bde35026f0`  |
| 2302   | Layout 1 | `06bde35026f0`  |
| 2295   | Layout 1 | `06bde35026f0`  |
| 2290   | Layout 1 | `06bde35026f0`  |
| 2284   | Layout 1 | `06bde35026f0`  |
| 2276   | Layout 1 | `06bde35026f0`  |
| 2269   | Layout 1 | `06bde35026f0`  |
| 2259   | Layout 1 | `06bde35026f0`  |
| 2250   | Layout 1 | `06bde35026f0`  |
| 2243   | Layout 1 | `06bde35026f0`  |
| 2235   | Layout 1 | `06bde35026f0`  |
| 2229   | Layout 1 | `06bde35026f0`  |
| 2224   | Layout 1 | `06bde35026f0`  |
| 2218   | Layout 1 | `06bde35026f0`  |
| 2215   | Layout 1 | `06bde35026f0`  |
| 2207   | Layout 1 | `06bde35026f0`  |
| 2203   | Layout 1 | `06bde35026f0`  |
| 2196   | Layout 1 | `06bde35026f0`  |
| 2192   | Layout 1 | `06bde35026f0`  |
| 2189   | Layout 1 | `06bde35026f0`  |
| 2183   | Layout 1 | `06bde35026f0`  |
| 2179   | Layout 1 | `06bde35026f0`  |
| 2171   | Layout 1 | `06bde35026f0`  |
| 2163   | Layout 1 | `06bde35026f0`  |
| 2156   | Layout 1 | `06bde35026f0`  |
| 2151   | Layout 1 | `06bde35026f0`  |
| 2147   | Layout 1 | `06bde35026f0`  |
| 2142   | Layout 1 | `06bde35026f0`  |
| 2138   | Layout 1 | `06bde35026f0`  |
| 2134   | Layout 1 | `06bde35026f0`  |
| 2130   | Layout 1 | `06bde35026f0`  |
| 2122   | Layout 1 | `06bde35026f0`  |
| 2107   | Layout 1 | `06bde35026f0`  |
| 2098   | Layout 1 | `06bde35026f0`  |
| 2089   | Layout 1 | `06bde35026f0`  |
| 2081   | Layout 1 | `06bde35026f0`  |
| 2073   | Layout 1 | `06bde35026f0`  |
| 2067   | Layout 1 | `06bde35026f0`  |
| 2063   | Layout 1 | `06bde35026f0`  |
| 2059   | Layout 1 | `06bde35026f0`  |
| 2052   | Layout 1 | `06bde35026f0`  |
| 2044   | Layout 1 | `06bde35026f0`  |
| 2039   | Layout 1 | `06bde35026f0`  |
| 2032   | Layout 1 | `06bde35026f0`  |
| 2025   | Layout 1 | `06bde35026f0`  |
| 2011   | Layout 1 | `06bde35026f0`  |
| 2005   | Layout 1 | `06bde35026f0`  |
| 2000   | Layout 1 | `06bde35026f0`  |
| 1996   | Layout 1 | `06bde35026f0`  |
| 1991   | Layout 1 | `06bde35026f0`  |
| 1985   | Layout 1 | `06bde35026f0`  |
| 1980   | Layout 1 | `06bde35026f0`  |
| 1969   | Layout 1 | `06bde35026f0`  |
| 1964   | Layout 1 | `06bde35026f0`  |
| 1958   | Layout 1 | `06bde35026f0`  |
| 1950   | Layout 1 | `06bde35026f0`  |
| 1945   | Layout 1 | `06bde35026f0`  |
| 1937   | Layout 1 | `06bde35026f0`  |
| 1933   | Layout 1 | `06bde35026f0`  |
| 1927   | Layout 1 | `06bde35026f0`  |
| 1921   | Layout 1 | `06bde35026f0`  |
| 1914   | Layout 1 | `06bde35026f0`  |
| 1908   | Layout 1 | `06bde35026f0`  |
| 1897   | Layout 1 | `06bde35026f0`  |
| 1892   | Layout 1 | `06bde35026f0`  |
| 1886   | Layout 1 | `06bde35026f0`  |
| 1881   | Layout 1 | `06bde35026f0`  |
| 1871   | Layout 1 | `06bde35026f0`  |
| 1866   | Layout 1 | `06bde35026f0`  |
| 1862   | Layout 1 | `06bde35026f0`  |
| 1854   | Layout 1 | `06bde35026f0`  |
| 1846   | Layout 1 | `06bde35026f0`  |
| 1838   | Layout 1 | `06bde35026f0`  |
| 1832   | Layout 1 | `06bde35026f0`  |
| 1826   | Layout 1 | `06bde35026f0`  |
| 1822   | Layout 1 | `06bde35026f0`  |
| 1818   | Layout 1 | `06bde35026f0`  |
| 1804   | Layout 1 | `06bde35026f0`  |
| 1794   | Layout 1 | `06bde35026f0`  |
| 1790   | Layout 1 | `06bde35026f0`  |
| 1784   | Layout 1 | `06bde35026f0`  |
| 1774   | Layout 1 | `06bde35026f0`  |
| 1771   | Layout 1 | `06bde35026f0`  |
| 1762   | Layout 1 | `06bde35026f0`  |
| 1759   | Layout 1 | `06bde35026f0`  |
| 1754   | Layout 1 | `06bde35026f0`  |
| 1749   | Layout 1 | `06bde35026f0`  |
| 1743   | Layout 1 | `06bde35026f0`  |
| 1737   | Layout 1 | `06bde35026f0`  |
| 1731   | Layout 1 | `06bde35026f0`  |
| 1725   | Layout 1 | `06bde35026f0`  |
| 1717   | Layout 1 | `06bde35026f0`  |
| 1710   | Layout 1 | `06bde35026f0`  |
| 1704   | Layout 1 | `06bde35026f0`  |
| 1698   | Layout 1 | `06bde35026f0`  |
| 1690   | Layout 1 | `06bde35026f0`  |
| 1685   | Layout 1 | `06bde35026f0`  |
| 1680   | Layout 1 | `06bde35026f0`  |
| 1674   | Layout 1 | `06bde35026f0`  |
| 1668   | Layout 1 | `06bde35026f0`  |
| 1659   | Layout 1 | `06bde35026f0`  |
| 1649   | Layout 1 | `06bde35026f0`  |
| 1642   | Layout 1 | `06bde35026f0`  |
| 1636   | Layout 1 | `06bde35026f0`  |
| 1628   | Layout 1 | `06bde35026f0`  |
| 1622   | Layout 1 | `06bde35026f0`  |
| 1614   | Layout 1 | `06bde35026f0`  |
| 1608   | Layout 1 | `06bde35026f0`  |
| 1602   | Layout 1 | `06bde35026f0`  |
| 1598   | Layout 1 | `06bde35026f0`  |
| 1594   | Layout 1 | `06bde35026f0`  |
| 1590   | Layout 1 | `06bde35026f0`  |
| 1587   | Layout 1 | `06bde35026f0`  |
| 1584   | Layout 1 | `06bde35026f0`  |
| 1579   | Layout 1 | `06bde35026f0`  |
| 1572   | Layout 1 | `06bde35026f0`  |
| 1565   | Layout 1 | `06bde35026f0`  |
| 1559   | Layout 1 | `06bde35026f0`  |
| 1554   | Layout 1 | `06bde35026f0`  |
| 1547   | Layout 1 | `06bde35026f0`  |
| 1537   | Layout 1 | `06bde35026f0`  |
| 1529   | Layout 1 | `06bde35026f0`  |
| 1524   | Layout 1 | `06bde35026f0`  |
| 1519   | Layout 1 | `06bde35026f0`  |
| 1509   | Layout 1 | `06bde35026f0`  |
| 1506   | Layout 1 | `06bde35026f0`  |
| 1504   | Layout 1 | `06bde35026f0`  |
| 1500   | Layout 1 | `06bde35026f0`  |
| 1493   | Layout 1 | `06bde35026f0`  |
| 1489   | Layout 1 | `06bde35026f0`  |
| 1485   | Layout 1 | `06bde35026f0`  |
| 1481   | Layout 1 | `06bde35026f0`  |
| 1474   | Layout 1 | `06bde35026f0`  |
| 1466   | Layout 1 | `06bde35026f0`  |
| 1462   | Layout 1 | `06bde35026f0`  |
| 1459   | Layout 1 | `06bde35026f0`  |
| 1453   | Layout 1 | `06bde35026f0`  |
| 1450   | Layout 1 | `06bde35026f0`  |
| 1445   | Layout 1 | `06bde35026f0`  |
| 1439   | Layout 1 | `06bde35026f0`  |
| 1433   | Layout 1 | `06bde35026f0`  |
| 1430   | Layout 1 | `06bde35026f0`  |
| 1426   | Layout 1 | `06bde35026f0`  |
| 1421   | Layout 1 | `06bde35026f0`  |
| 1417   | Layout 1 | `06bde35026f0`  |
| 1416   | Layout 1 | `06bde35026f0`  |
| 1409   | Layout 1 | `06bde35026f0`  |
| 1405   | Layout 1 | `06bde35026f0`  |
| 1401   | Layout 1 | `06bde35026f0`  |
| 1396   | Layout 1 | `06bde35026f0`  |
| 1391   | Layout 1 | `06bde35026f0`  |
| 1390   | Layout 1 | `06bde35026f0`  |
| 1386   | Layout 1 | `06bde35026f0`  |
| 1381   | Layout 1 | `06bde35026f0`  |
| 1379   | Layout 1 | `06bde35026f0`  |
| 1372   | Layout 1 | `06bde35026f0`  |
| 1366   | Layout 1 | `06bde35026f0`  |
| 1364   | Layout 1 | `06bde35026f0`  |
| 1363   | Layout 1 | `06bde35026f0`  |
| 1360   | Layout 1 | `06bde35026f0`  |
| 1358   | Layout 1 | `06bde35026f0`  |
| 1355   | Layout 1 | `06bde35026f0`  |
| 1351   | Layout 1 | `06bde35026f0`  |
| 1348   | Layout 1 | `06bde35026f0`  |
| 1346   | Layout 1 | `06bde35026f0`  |
| 1341   | Layout 1 | `06bde35026f0`  |
| 1340   | Layout 1 | `06bde35026f0`  |
| 1338   | Layout 1 | `06bde35026f0`  |
| 1335   | Layout 1 | `06bde35026f0`  |
| 1333   | Layout 1 | `06bde35026f0`  |
| 1329   | Layout 1 | `06bde35026f0`  |
| 1327   | Layout 1 | `06bde35026f0`  |
| 1324   | Layout 1 | `06bde35026f0`  |
| 1321   | Layout 1 | `06bde35026f0`  |
| 1319   | Layout 1 | `06bde35026f0`  |
| 1318   | Layout 1 | `06bde35026f0`  |
| 1316   | Layout 1 | `06bde35026f0`  |
| 1313   | Layout 1 | `06bde35026f0`  |
| 1311   | Layout 1 | `06bde35026f0`  |
| 1309   | Layout 1 | `06bde35026f0`  |
| 1304   | Layout 1 | `06bde35026f0`  |
| 1292   | Layout 1 | `06bde35026f0`  |
| 1286   | Layout 1 | `06bde35026f0`  |
| 1280   | Layout 1 | `06bde35026f0`  |
| 1276   | Layout 1 | `06bde35026f0`  |
| 1267   | Layout 1 | `06bde35026f0`  |
| 1261   | No file  | `06bde35026f0`  |
| 1256   | No file  | `06bde35026f0`  |
| 1250   | No file  | `06bde35026f0`  |
| 1246   | No file  | `06bde35026f0`  |
| 1239   | No file  | `06bde35026f0`  |
| 1230   | No file  | `06bde35026f0`  |
| 1226   | No file  | `06bde35026f0`  |
| 1220   | No file  | `06bde35026f0`  |
| 1217   | No file  | `06bde35026f0`  |
| 1211   | No file  | `06bde35026f0`  |
| 1210   | No file  | `06bde35026f0`  |
| 1208   | No file  | `06bde35026f0`  |
| 1203   | No file  | `06bde35026f0`  |
| 1197   | No file  | `06bde35026f0`  |
| 1194   | No file  | `06bde35026f0`  |
| 1192   | No file  | `06bde35026f0`  |
| 1187   | No file  | `06bde35026f0`  |
| 1183   | No file  | `06bde35026f0`  |
| 1177   | No file  | `06bde35026f0`  |
| 1173   | No file  | `06bde35026f0`  |
| 1167   | No file  | `06bde35026f0`  |
| 1164   | No file  | `06bde35026f0`  |
| 1156   | No file  | `06bde35026f0`  |
| 1149   | No file  | `06bde35026f0`  |
| 1144   | No file  | `06bde35026f0`  |
| 1137   | No file  | `06bde35026f0`  |
| 1132   | No file  | `06bde35026f0`  |
| 1127   | No file  | `06bde35026f0`  |
| 1122   | No file  | `06bde35026f0`  |
| 1118   | No file  | `06bde35026f0`  |
| 1114   | No file  | `06bde35026f0`  |
| 1109   | No file  | `06bde35026f0`  |
| 1102   | No file  | `06bde35026f0`  |
| 1096   | No file  | `06bde35026f0`  |
| 1088   | No file  | `06bde35026f0`  |
| 1081   | No file  | `06bde35026f0`  |
| 1076   | No file  | `06bde35026f0`  |
| 1069   | No file  | `06bde35026f0`  |
| 1064   | No file  | `06bde35026f0`  |
| 1058   | No file  | `06bde35026f0`  |
| 1051   | No file  | `06bde35026f0`  |
| 1044   | No file  | `06bde35026f0`  |
| 1036   | No file  | `06bde35026f0`  |
| 1026   | No file  | `06bde35026f0`  |
| 1016   | No file  | `06bde35026f0`  |
| 1009   | No file  | `06bde35026f0`  |
| 1005   | No file  | `06bde35026f0`  |
| 1000   | No file  | `06bde35026f0`  |
| 998    | No file  | `06bde35026f0`  |
| 990    | No file  | `06bde35026f0`  |
| 979    | No file  | `06bde35026f0`  |
| 972    | No file  | `06bde35026f0`  |
| 963    | No file  | `06bde35026f0`  |
| 955    | No file  | `06bde35026f0`  |
| 946    | No file  | `06bde35026f0`  |
| 938    | No file  | `06bde35026f0`  |
| 927    | No file  | `06bde35026f0`  |
| 911    | No file  | `06bde35026f0`  |
| 904    | No file  | `06bde35026f0`  |
| 899    | No file  | `06bde35026f0`  |
| 894    | No file  | `06bde35026f0`  |
| 885    | No file  | `06bde35026f0`  |
| 879    | No file  | `06bde35026f0`  |
| 872    | No file  | `06bde35026f0`  |
| 864    | No file  | `06bde35026f0`  |
| 855    | No file  | `06bde35026f0`  |
| 853    | No file  | `06bde35026f0`  |
| 845    | No file  | `06bde35026f0`  |
| 837    | No file  | `06bde35026f0`  |
| 829    | No file  | `06bde35026f0`  |
| 822    | No file  | `06bde35026f0`  |
| 814    | No file  | `06bde35026f0`  |
| 805    | No file  | `06bde35026f0`  |
| 794    | No file  | `06bde35026f0`  |
| 787    | No file  | `06bde35026f0`  |
| 780    | No file  | `06bde35026f0`  |
| 771    | No file  | `06bde35026f0`  |
| 760    | No file  | `06bde35026f0`  |
| 748    | No file  | `06bde35026f0`  |
| 741    | No file  | `06bde35026f0`  |
| 736    | No file  | `06bde35026f0`  |
| 731    | No file  | `06bde35026f0`  |
| 723    | No file  | `06bde35026f0`  |
| 711    | No file  | `06bde35026f0`  |
| 707    | No file  | `06bde35026f0`  |
| 697    | No file  | `06bde35026f0`  |
| 689    | No file  | `06bde35026f0`  |
| 683    | No file  | `06bde35026f0`  |
| 678    | No file  | `06bde35026f0`  |
| 670    | No file  | `06bde35026f0`  |
| 661    | No file  | `06bde35026f0`  |
| 656    | No file  | `06bde35026f0`  |
| 652    | No file  | `06bde35026f0`  |
| 643    | No file  | `06bde35026f0`  |
| 637    | No file  | `06bde35026f0`  |
| 630    | No file  | `06bde35026f0`  |
| 627    | No file  | `06bde35026f0`  |
| 621    | No file  | `06bde35026f0`  |
| 617    | No file  | `06bde35026f0`  |
| 615    | No file  | `06bde35026f0`  |
| 606    | No file  | `06bde35026f0`  |
| 599    | No file  | `06bde35026f0`  |
| 592    | No file  | `06bde35026f0`  |
| 586    | No file  | `06bde35026f0`  |
| 577    | No file  | `06bde35026f0`  |
| 569    | No file  | `06bde35026f0`  |
| 561    | No file  | `06bde35026f0`  |
| 554    | No file  | `06bde35026f0`  |
| 542    | No file  | `06bde35026f0`  |
| 532    | No file  | `06bde35026f0`  |
| 531    | No file  | `06bde35026f0`  |
| 526    | No file  | `06bde35026f0`  |
| 521    | No file  | `06bde35026f0`  |
| 517    | No file  | `06bde35026f0`  |
| 510    | No file  | `06bde35026f0`  |
| 508    | No file  | `06bde35026f0`  |
| 504    | No file  | `06bde35026f0`  |
| 497    | No file  | `06bde35026f0`  |
| 491    | No file  | `06bde35026f0`  |
| 485    | No file  | `06bde35026f0`  |
| 478    | No file  | `06bde35026f0`  |
| 472    | No file  | `06bde35026f0`  |
| 466    | No file  | `06bde35026f0`  |
| 457    | No file  | `06bde35026f0`  |
| 452    | No file  | `06bde35026f0`  |
| 449    | No file  | `06bde35026f0`  |
| 435    | No file  | `06bde35026f0`  |

<!-- versions:end -->

## Companion Files

| File                           | Required | Role                                                                                 |
| ------------------------------ | -------- | ------------------------------------------------------------------------------------ |
| `floatfishingpointoffset.dbss` | Optional | `point_key -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `languagedata_en.loc`          | Optional | Names of the spawned characters (type `6`)                                           |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `spawn_character_key`, a character key, to a u32. The offset
file keeps its u16 `point_key`. The hex in an `unknown_<hex>` name is the offset
in Layout 1.

### File Layout

No `PABR` magic and no string table. A row count, then 44-byte rows; the
file ends after the last row.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

The file is 4 + 44 x `count` bytes.

### Row (44 bytes)

| Offset  | Type     | Field               | Notes                                                                              |
| ------- | -------- | ------------------- | ---------------------------------------------------------------------------------- |
| `+0x00` | u16      | point_key           | Unique; `1` to `426` on client 3474                                                |
| `+0x02` | u32      | point_size          | `2000` on the 229 rows that spawn `917`, `1000` on the 173 that spawn `915` (client 3474) |
| `+0x06` | f32      | start_position_x    | World position of one end of the point's line                                      |
| `+0x0A` | f32      | start_position_y    | Height; `-8241.4` to `4003.35` on client 3474                                      |
| `+0x0E` | f32      | start_position_z    |                                                                                    |
| `+0x12` | f32      | end_position_x      | World position of the other end                                                    |
| `+0x16` | bytes[4] | unknown_16          | `0` on every row of clients 1784 and 3474                                          |
| `+0x1A` | f32      | end_position_z      |                                                                                    |
| `+0x1E` | u16      | fishing_group_key   | Drop group in [`floatfishing.dbss`](floatfishing_dbss.md); equals `point_key` on every row of clients 1784 and 3474 |
| `+0x20` | bytes[4] | unknown_20          | `0` on every row of clients 1784 and 3474; see Open Questions                      |
| `+0x24` | u32      | spawn_character_key | Character spawned at the point: `917` Fishing Point or `915` Clearwater Fishing Point (LOC type 6) |
| `+0x28` | u8       | spawn_action_index  | `1` to `7` (no `6`); `1` on 203 rows (client 3474)                                 |
| `+0x29` | bytes[3] | unknown_27          | `0` on every row of clients 1784 and 3474                                          |

The rows are not sorted by key.

### `floatfishingpointoffset.dbss`

Bare offset table into `floatfishingpoint.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                     |
| ------- | ----------------- | ----- | ----------------------------------------- |
| `+0x00` | u32               | count | Equals the `floatfishingpoint.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                            |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                              |
| ------- | ---- | ----------- | ------------------------------------------------------------------ |
| `+0x00` | u16  | point_key   | Key of the row it points at                                        |
| `+0x02` | u32  | data_offset | Absolute offset of the row in `floatfishingpoint.dbss`, at its key |
| `+0x06` | u32  | data_size   | `44` on every row: the whole row                                   |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in file order, and on clients 1784 and 3474 every one points at
the row with its key.

## Layout 1

`spawn_character_key` is a u16, so a row and its `data_size` are 42 bytes.

### Row (42 bytes)

| Offset  | Type     | Field               | Notes                                                                              |
| ------- | -------- | ------------------- | ---------------------------------------------------------------------------------- |
| `+0x00` | u16      | point_key | |
| `+0x02` | u32      | point_size | |
| `+0x06` | f32      | start_position_x | |
| `+0x0A` | f32      | start_position_y | |
| `+0x0E` | f32      | start_position_z | |
| `+0x12` | f32      | end_position_x | |
| `+0x16` | bytes[4] | unknown_16 | |
| `+0x1A` | f32      | end_position_z | |
| `+0x1E` | u16      | fishing_group_key | |
| `+0x20` | bytes[4] | unknown_20 | |
| `+0x24` | u16      | spawn_character_key | |
| `+0x26` | u8       | spawn_action_index | |
| `+0x27` | bytes[3] | unknown_27 | |

## Field Names

The `FloatFishingPoint_Table` sheet of a private server's `DataSheets.bexcel`
on client 1784 has the columns `PointKey`, `PointSize`, `StartPositionX`,
`StartPositionY`, `StartPositionZ`, `EndPositionX`, `EndPositionZ`,
`FishingGroupKey`, `SpawnRate`, `SpawnCharacterKey`, `SpawnActionIndex` and
`ContentsGroupKey`, in the order of the named fields above. Its 402 rows with
`ContentsGroupKey` `0` match the 402 rows of client 1784 on the key and all
nine named values (the positions to 0.1), 402 of 402. The developer comments
in `datasheet_regiondatatable.xlsm` call `PointSize` the point size,
`FishingGroupKey` the fish drop group, `SpawnCharacterKey` the character to
spawn at the point and `SpawnActionIndex` its action index.

## Notes

- The sheet has no `EndPositionY` column; `unknown_16` sits where a Y would
  between `end_position_x` and `end_position_z`.
- The sheet's eight rows with `ContentsGroupKey` `1633` (points `432` to
  `439`) are not in the client file; their groups are in `floatfishing.dbss`.
- Client 3474 holds the same 402 rows as client 1784, byte for byte.

## Open Questions

### unknown_20

`0` on every row of clients 1784 and 3474. It sits where the sheet's
`SpawnRate` column falls in column order, which carries the `%`
(server-only) prefix in `datasheet_regiondatatable.xlsm` and is `220000` on
point 1 there; a client build writes server-only columns as `0`. With only
zeros the file cannot confirm it.
