# `majorseigereleaseobjectpoint.bss` Format

## Purpose

The Conquest War (major siege) liberation points per siege object: rows
of a `characterstatic.dbss` character key and its point value. On client
3482 the 71 rows cover the guild siege buildings: command posts, field
HQs and forts are worth `150`, the Barricade and the Defense Tower `1`.
The file name keeps the client's spelling `seige`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes | Records | Row bytes |
| ------ | -------------- | ---------------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `majorseigereleaseobjectpoint.bss` | 588   | 71 Row  | 8         |
| 1      | 1690 to 3537   | `majorseigereleaseobjectpoint.bss` | 446   | 71 Row  | 6         |

| Layout | File                               | Known          | Unknown    |
| ------ | ---------------------------------- | -------------- | ---------- |
| 2      | `majorseigereleaseobjectpoint.bss` | 588 B (100.0%) | 0 B (0.0%) |
| 1      | `majorseigereleaseobjectpoint.bss` | 446 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `e928f524c0e0`  |
| 3561   | Layout 2 | `e928f524c0e0`  |
| 3537   | Layout 1 | `e928f524c0e0`  |
| 3483   | Layout 1 | `e928f524c0e0`  |
| 3482   | Layout 1 | `e928f524c0e0`  |
| 3474   | Layout 1 | `e928f524c0e0`  |
| 3473   | Layout 1 | `e928f524c0e0`  |
| 3464   | Layout 1 | `e928f524c0e0`  |
| 3458   | Layout 1 | `e928f524c0e0`  |
| 3454   | Layout 1 | `e928f524c0e0`  |
| 3444   | Layout 1 | `e928f524c0e0`  |
| 3435   | Layout 1 | `e928f524c0e0`  |
| 3426   | Layout 1 | `e928f524c0e0`  |
| 3418   | Layout 1 | `e928f524c0e0`  |
| 3412   | Layout 1 | `e928f524c0e0`  |
| 3402   | Layout 1 | `e928f524c0e0`  |
| 3396   | Layout 1 | `e928f524c0e0`  |
| 3387   | Layout 1 | `e928f524c0e0`  |
| 3381   | Layout 1 | `e928f524c0e0`  |
| 3373   | Layout 1 | `e928f524c0e0`  |
| 3364   | Layout 1 | `e928f524c0e0`  |
| 3356   | Layout 1 | `e928f524c0e0`  |
| 3349   | Layout 1 | `e928f524c0e0`  |
| 3342   | Layout 1 | `e928f524c0e0`  |
| 3335   | Layout 1 | `e928f524c0e0`  |
| 3326   | Layout 1 | `e928f524c0e0`  |
| 3321   | Layout 1 | `e928f524c0e0`  |
| 3314   | Layout 1 | `e928f524c0e0`  |
| 3303   | Layout 1 | `e928f524c0e0`  |
| 3302   | Layout 1 | `e928f524c0e0`  |
| 3293   | Layout 1 | `e928f524c0e0`  |
| 3283   | Layout 1 | `e928f524c0e0`  |
| 3275   | Layout 1 | `e928f524c0e0`  |
| 3267   | Layout 1 | `e928f524c0e0`  |
| 3258   | Layout 1 | `e928f524c0e0`  |
| 3251   | Layout 1 | `e928f524c0e0`  |
| 3242   | Layout 1 | `e928f524c0e0`  |
| 3235   | Layout 1 | `e928f524c0e0`  |
| 3229   | Layout 1 | `e928f524c0e0`  |
| 3212   | Layout 1 | `e928f524c0e0`  |
| 3203   | Layout 1 | `e928f524c0e0`  |
| 3193   | Layout 1 | `e928f524c0e0`  |
| 3186   | Layout 1 | `e928f524c0e0`  |
| 3177   | Layout 1 | `e928f524c0e0`  |
| 3169   | Layout 1 | `e928f524c0e0`  |
| 3158   | Layout 1 | `e928f524c0e0`  |
| 3151   | Layout 1 | `e928f524c0e0`  |
| 3144   | Layout 1 | `e928f524c0e0`  |
| 3133   | Layout 1 | `e928f524c0e0`  |
| 3125   | Layout 1 | `e928f524c0e0`  |
| 3118   | Layout 1 | `e928f524c0e0`  |
| 3111   | Layout 1 | `e928f524c0e0`  |
| 3103   | Layout 1 | `e928f524c0e0`  |
| 3095   | Layout 1 | `e928f524c0e0`  |
| 3086   | Layout 1 | `e928f524c0e0`  |
| 3072   | Layout 1 | `e928f524c0e0`  |
| 3062   | Layout 1 | `e928f524c0e0`  |
| 3052   | Layout 1 | `e928f524c0e0`  |
| 3045   | Layout 1 | `e928f524c0e0`  |
| 3037   | Layout 1 | `e928f524c0e0`  |
| 3030   | Layout 1 | `e928f524c0e0`  |
| 3021   | Layout 1 | `e928f524c0e0`  |
| 3012   | Layout 1 | `e928f524c0e0`  |
| 3002   | Layout 1 | `e928f524c0e0`  |
| 2995   | Layout 1 | `e928f524c0e0`  |
| 2987   | Layout 1 | `e928f524c0e0`  |
| 2978   | Layout 1 | `e928f524c0e0`  |
| 2970   | Layout 1 | `e928f524c0e0`  |
| 2959   | Layout 1 | `e928f524c0e0`  |
| 2951   | Layout 1 | `e928f524c0e0`  |
| 2942   | Layout 1 | `e928f524c0e0`  |
| 2935   | Layout 1 | `e928f524c0e0`  |
| 2932   | Layout 1 | `e928f524c0e0`  |
| 2923   | Layout 1 | `e928f524c0e0`  |
| 2919   | Layout 1 | `e928f524c0e0`  |
| 2907   | Layout 1 | `e928f524c0e0`  |
| 2900   | Layout 1 | `e928f524c0e0`  |
| 2891   | Layout 1 | `e928f524c0e0`  |
| 2882   | Layout 1 | `e928f524c0e0`  |
| 2872   | Layout 1 | `e928f524c0e0`  |
| 2863   | Layout 1 | `e928f524c0e0`  |
| 2855   | Layout 1 | `e928f524c0e0`  |
| 2849   | Layout 1 | `e928f524c0e0`  |
| 2844   | Layout 1 | `e928f524c0e0`  |
| 2834   | Layout 1 | `e928f524c0e0`  |
| 2825   | Layout 1 | `e928f524c0e0`  |
| 2819   | Layout 1 | `e928f524c0e0`  |
| 2811   | Layout 1 | `e928f524c0e0`  |
| 2803   | Layout 1 | `e928f524c0e0`  |
| 2794   | Layout 1 | `e928f524c0e0`  |
| 2783   | Layout 1 | `e928f524c0e0`  |
| 2774   | Layout 1 | `e928f524c0e0`  |
| 2765   | Layout 1 | `e928f524c0e0`  |
| 2756   | Layout 1 | `e928f524c0e0`  |
| 2750   | Layout 1 | `e928f524c0e0`  |
| 2743   | Layout 1 | `e928f524c0e0`  |
| 2736   | Layout 1 | `e928f524c0e0`  |
| 2726   | Layout 1 | `e928f524c0e0`  |
| 2717   | Layout 1 | `e928f524c0e0`  |
| 2709   | Layout 1 | `e928f524c0e0`  |
| 2703   | Layout 1 | `e928f524c0e0`  |
| 2695   | Layout 1 | `e928f524c0e0`  |
| 2684   | Layout 1 | `e928f524c0e0`  |
| 2672   | Layout 1 | `e928f524c0e0`  |
| 2665   | Layout 1 | `e928f524c0e0`  |
| 2657   | Layout 1 | `e928f524c0e0`  |
| 2649   | Layout 1 | `e928f524c0e0`  |
| 2644   | Layout 1 | `e928f524c0e0`  |
| 2637   | Layout 1 | `e928f524c0e0`  |
| 2629   | Layout 1 | `e928f524c0e0`  |
| 2619   | Layout 1 | `e928f524c0e0`  |
| 2612   | Layout 1 | `e928f524c0e0`  |
| 2606   | Layout 1 | `e928f524c0e0`  |
| 2602   | Layout 1 | `e928f524c0e0`  |
| 2601   | Layout 1 | `e928f524c0e0`  |
| 2592   | Layout 1 | `e928f524c0e0`  |
| 2583   | Layout 1 | `e928f524c0e0`  |
| 2575   | Layout 1 | `e928f524c0e0`  |
| 2567   | Layout 1 | `e928f524c0e0`  |
| 2560   | Layout 1 | `e928f524c0e0`  |
| 2553   | Layout 1 | `e928f524c0e0`  |
| 2545   | Layout 1 | `e928f524c0e0`  |
| 2538   | Layout 1 | `e928f524c0e0`  |
| 2529   | Layout 1 | `e928f524c0e0`  |
| 2519   | Layout 1 | `e928f524c0e0`  |
| 2513   | Layout 1 | `e928f524c0e0`  |
| 2510   | Layout 1 | `e928f524c0e0`  |
| 2507   | Layout 1 | `e928f524c0e0`  |
| 2503   | Layout 1 | `e928f524c0e0`  |
| 2498   | Layout 1 | `e928f524c0e0`  |
| 2492   | Layout 1 | `e928f524c0e0`  |
| 2487   | Layout 1 | `e928f524c0e0`  |
| 2480   | Layout 1 | `e928f524c0e0`  |
| 2474   | Layout 1 | `e928f524c0e0`  |
| 2468   | Layout 1 | `e928f524c0e0`  |
| 2460   | Layout 1 | `e928f524c0e0`  |
| 2453   | Layout 1 | `e928f524c0e0`  |
| 2444   | Layout 1 | `e928f524c0e0`  |
| 2438   | Layout 1 | `e928f524c0e0`  |
| 2434   | Layout 1 | `e928f524c0e0`  |
| 2429   | Layout 1 | `e928f524c0e0`  |
| 2421   | Layout 1 | `e928f524c0e0`  |
| 2414   | Layout 1 | `e928f524c0e0`  |
| 2407   | Layout 1 | `e928f524c0e0`  |
| 2401   | Layout 1 | `e928f524c0e0`  |
| 2397   | Layout 1 | `e928f524c0e0`  |
| 2393   | Layout 1 | `e928f524c0e0`  |
| 2384   | Layout 1 | `e928f524c0e0`  |
| 2378   | Layout 1 | `e928f524c0e0`  |
| 2372   | Layout 1 | `e928f524c0e0`  |
| 2358   | Layout 1 | `e928f524c0e0`  |
| 2352   | Layout 1 | `e928f524c0e0`  |
| 2347   | Layout 1 | `e928f524c0e0`  |
| 2343   | Layout 1 | `e928f524c0e0`  |
| 2335   | Layout 1 | `e928f524c0e0`  |
| 2327   | Layout 1 | `e928f524c0e0`  |
| 2324   | Layout 1 | `e928f524c0e0`  |
| 2319   | Layout 1 | `e928f524c0e0`  |
| 2313   | Layout 1 | `e928f524c0e0`  |
| 2308   | Layout 1 | `e928f524c0e0`  |
| 2302   | Layout 1 | `e928f524c0e0`  |
| 2295   | Layout 1 | `e928f524c0e0`  |
| 2290   | Layout 1 | `e928f524c0e0`  |
| 2284   | Layout 1 | `e928f524c0e0`  |
| 2276   | Layout 1 | `e928f524c0e0`  |
| 2269   | Layout 1 | `e928f524c0e0`  |
| 2259   | Layout 1 | `e928f524c0e0`  |
| 2250   | Layout 1 | `e928f524c0e0`  |
| 2243   | Layout 1 | `e928f524c0e0`  |
| 2235   | Layout 1 | `e928f524c0e0`  |
| 2229   | Layout 1 | `e928f524c0e0`  |
| 2224   | Layout 1 | `e928f524c0e0`  |
| 2218   | Layout 1 | `e928f524c0e0`  |
| 2215   | Layout 1 | `e928f524c0e0`  |
| 2207   | Layout 1 | `e928f524c0e0`  |
| 2203   | Layout 1 | `e928f524c0e0`  |
| 2196   | Layout 1 | `e928f524c0e0`  |
| 2192   | Layout 1 | `e928f524c0e0`  |
| 2189   | Layout 1 | `e928f524c0e0`  |
| 2183   | Layout 1 | `e928f524c0e0`  |
| 2179   | Layout 1 | `e928f524c0e0`  |
| 2171   | Layout 1 | `e928f524c0e0`  |
| 2163   | Layout 1 | `e928f524c0e0`  |
| 2156   | Layout 1 | `e928f524c0e0`  |
| 2151   | Layout 1 | `e928f524c0e0`  |
| 2147   | Layout 1 | `e928f524c0e0`  |
| 2142   | Layout 1 | `e928f524c0e0`  |
| 2138   | Layout 1 | `e928f524c0e0`  |
| 2134   | Layout 1 | `e928f524c0e0`  |
| 2130   | Layout 1 | `e928f524c0e0`  |
| 2122   | Layout 1 | `e928f524c0e0`  |
| 2107   | Layout 1 | `e928f524c0e0`  |
| 2098   | Layout 1 | `e928f524c0e0`  |
| 2089   | Layout 1 | `e928f524c0e0`  |
| 2081   | Layout 1 | `e928f524c0e0`  |
| 2073   | Layout 1 | `e928f524c0e0`  |
| 2067   | Layout 1 | `e928f524c0e0`  |
| 2063   | Layout 1 | `e928f524c0e0`  |
| 2059   | Layout 1 | `e928f524c0e0`  |
| 2052   | Layout 1 | `e928f524c0e0`  |
| 2044   | Layout 1 | `e928f524c0e0`  |
| 2039   | Layout 1 | `e928f524c0e0`  |
| 2032   | Layout 1 | `e928f524c0e0`  |
| 2025   | Layout 1 | `e928f524c0e0`  |
| 2011   | Layout 1 | `e928f524c0e0`  |
| 2005   | Layout 1 | `e928f524c0e0`  |
| 2000   | Layout 1 | `e928f524c0e0`  |
| 1996   | Layout 1 | `e928f524c0e0`  |
| 1991   | Layout 1 | `e928f524c0e0`  |
| 1985   | Layout 1 | `e928f524c0e0`  |
| 1980   | Layout 1 | `e928f524c0e0`  |
| 1969   | Layout 1 | `e928f524c0e0`  |
| 1964   | Layout 1 | `e928f524c0e0`  |
| 1958   | Layout 1 | `e928f524c0e0`  |
| 1950   | Layout 1 | `e928f524c0e0`  |
| 1945   | Layout 1 | `e928f524c0e0`  |
| 1937   | Layout 1 | `e928f524c0e0`  |
| 1933   | Layout 1 | `e928f524c0e0`  |
| 1927   | Layout 1 | `e928f524c0e0`  |
| 1921   | Layout 1 | `e928f524c0e0`  |
| 1914   | Layout 1 | `e928f524c0e0`  |
| 1908   | Layout 1 | `e928f524c0e0`  |
| 1897   | Layout 1 | `e928f524c0e0`  |
| 1892   | Layout 1 | `e928f524c0e0`  |
| 1886   | Layout 1 | `e928f524c0e0`  |
| 1881   | Layout 1 | `e928f524c0e0`  |
| 1871   | Layout 1 | `e928f524c0e0`  |
| 1866   | Layout 1 | `e928f524c0e0`  |
| 1862   | Layout 1 | `e928f524c0e0`  |
| 1854   | Layout 1 | `e928f524c0e0`  |
| 1846   | Layout 1 | `e928f524c0e0`  |
| 1838   | Layout 1 | `e928f524c0e0`  |
| 1832   | Layout 1 | `e928f524c0e0`  |
| 1826   | Layout 1 | `e928f524c0e0`  |
| 1822   | Layout 1 | `e928f524c0e0`  |
| 1818   | Layout 1 | `e928f524c0e0`  |
| 1804   | Layout 1 | `e928f524c0e0`  |
| 1794   | Layout 1 | `e928f524c0e0`  |
| 1790   | Layout 1 | `e928f524c0e0`  |
| 1784   | Layout 1 | `e928f524c0e0`  |
| 1774   | Layout 1 | `e928f524c0e0`  |
| 1771   | Layout 1 | `e928f524c0e0`  |
| 1762   | Layout 1 | `e928f524c0e0`  |
| 1759   | Layout 1 | `e928f524c0e0`  |
| 1754   | Layout 1 | `e928f524c0e0`  |
| 1749   | Layout 1 | `e928f524c0e0`  |
| 1743   | Layout 1 | `e928f524c0e0`  |
| 1737   | Layout 1 | `e928f524c0e0`  |
| 1731   | Layout 1 | `e928f524c0e0`  |
| 1725   | Layout 1 | `e928f524c0e0`  |
| 1717   | Layout 1 | `e928f524c0e0`  |
| 1710   | Layout 1 | `e928f524c0e0`  |
| 1704   | Layout 1 | `e928f524c0e0`  |
| 1698   | Layout 1 | `e928f524c0e0`  |
| 1690   | Layout 1 | `e928f524c0e0`  |
| 1685   | No file  | `e928f524c0e0`  |
| 1680   | No file  | `e928f524c0e0`  |
| 1674   | No file  | `e928f524c0e0`  |
| 1668   | No file  | `e928f524c0e0`  |
| 1659   | No file  | `e928f524c0e0`  |
| 1649   | No file  | `e928f524c0e0`  |
| 1642   | No file  | `e928f524c0e0`  |
| 1636   | No file  | `e928f524c0e0`  |
| 1628   | No file  | `e928f524c0e0`  |
| 1622   | No file  | `e928f524c0e0`  |
| 1614   | No file  | `e928f524c0e0`  |
| 1608   | No file  | `e928f524c0e0`  |
| 1602   | No file  | `e928f524c0e0`  |
| 1598   | No file  | `e928f524c0e0`  |
| 1594   | No file  | `e928f524c0e0`  |
| 1590   | No file  | `e928f524c0e0`  |
| 1587   | No file  | `e928f524c0e0`  |
| 1584   | No file  | `e928f524c0e0`  |
| 1579   | No file  | `e928f524c0e0`  |
| 1572   | No file  | `e928f524c0e0`  |
| 1565   | No file  | `e928f524c0e0`  |
| 1559   | No file  | `e928f524c0e0`  |
| 1554   | No file  | `e928f524c0e0`  |
| 1547   | No file  | `e928f524c0e0`  |
| 1537   | No file  | `e928f524c0e0`  |
| 1529   | No file  | `e928f524c0e0`  |
| 1524   | No file  | `e928f524c0e0`  |
| 1519   | No file  | `e928f524c0e0`  |
| 1509   | No file  | `e928f524c0e0`  |
| 1506   | No file  | `e928f524c0e0`  |
| 1504   | No file  | `e928f524c0e0`  |
| 1500   | No file  | `e928f524c0e0`  |
| 1493   | No file  | `e928f524c0e0`  |
| 1489   | No file  | `e928f524c0e0`  |
| 1485   | No file  | `e928f524c0e0`  |
| 1481   | No file  | `e928f524c0e0`  |
| 1474   | No file  | `e928f524c0e0`  |
| 1466   | No file  | `e928f524c0e0`  |
| 1462   | No file  | `e928f524c0e0`  |
| 1459   | No file  | `e928f524c0e0`  |
| 1453   | No file  | `e928f524c0e0`  |
| 1450   | No file  | `e928f524c0e0`  |
| 1445   | No file  | `e928f524c0e0`  |
| 1439   | No file  | `e928f524c0e0`  |
| 1433   | No file  | `e928f524c0e0`  |
| 1430   | No file  | `e928f524c0e0`  |
| 1426   | No file  | `e928f524c0e0`  |
| 1421   | No file  | `e928f524c0e0`  |
| 1417   | No file  | `e928f524c0e0`  |
| 1416   | No file  | `e928f524c0e0`  |
| 1409   | No file  | `e928f524c0e0`  |
| 1405   | No file  | `e928f524c0e0`  |
| 1401   | No file  | `e928f524c0e0`  |
| 1396   | No file  | `e928f524c0e0`  |
| 1391   | No file  | `e928f524c0e0`  |
| 1390   | No file  | `e928f524c0e0`  |
| 1386   | No file  | `e928f524c0e0`  |
| 1381   | No file  | `e928f524c0e0`  |
| 1379   | No file  | `e928f524c0e0`  |
| 1372   | No file  | `e928f524c0e0`  |
| 1366   | No file  | `e928f524c0e0`  |
| 1364   | No file  | `e928f524c0e0`  |
| 1363   | No file  | `e928f524c0e0`  |
| 1360   | No file  | `e928f524c0e0`  |
| 1358   | No file  | `e928f524c0e0`  |
| 1355   | No file  | `e928f524c0e0`  |
| 1351   | No file  | `e928f524c0e0`  |
| 1348   | No file  | `e928f524c0e0`  |
| 1346   | No file  | `e928f524c0e0`  |
| 1341   | No file  | `e928f524c0e0`  |
| 1340   | No file  | `e928f524c0e0`  |
| 1338   | No file  | `e928f524c0e0`  |
| 1335   | No file  | `e928f524c0e0`  |
| 1333   | No file  | `e928f524c0e0`  |
| 1329   | No file  | `e928f524c0e0`  |
| 1327   | No file  | `e928f524c0e0`  |
| 1324   | No file  | `e928f524c0e0`  |
| 1321   | No file  | `e928f524c0e0`  |
| 1319   | No file  | `e928f524c0e0`  |
| 1318   | No file  | `e928f524c0e0`  |
| 1316   | No file  | `e928f524c0e0`  |
| 1313   | No file  | `e928f524c0e0`  |
| 1311   | No file  | `e928f524c0e0`  |
| 1309   | No file  | `e928f524c0e0`  |
| 1304   | No file  | `e928f524c0e0`  |
| 1292   | No file  | `e928f524c0e0`  |
| 1286   | No file  | `e928f524c0e0`  |
| 1280   | No file  | `e928f524c0e0`  |
| 1276   | No file  | `e928f524c0e0`  |
| 1267   | No file  | `e928f524c0e0`  |
| 1261   | No file  | `e928f524c0e0`  |
| 1256   | No file  | `e928f524c0e0`  |
| 1250   | No file  | `e928f524c0e0`  |
| 1246   | No file  | `e928f524c0e0`  |
| 1239   | No file  | `e928f524c0e0`  |
| 1230   | No file  | `e928f524c0e0`  |
| 1226   | No file  | `e928f524c0e0`  |
| 1220   | No file  | `e928f524c0e0`  |
| 1217   | No file  | `e928f524c0e0`  |
| 1211   | No file  | `e928f524c0e0`  |
| 1210   | No file  | `e928f524c0e0`  |
| 1208   | No file  | `e928f524c0e0`  |
| 1203   | No file  | `e928f524c0e0`  |
| 1197   | No file  | `e928f524c0e0`  |
| 1194   | No file  | `e928f524c0e0`  |
| 1192   | No file  | `e928f524c0e0`  |
| 1187   | No file  | `e928f524c0e0`  |
| 1183   | No file  | `e928f524c0e0`  |
| 1177   | No file  | `e928f524c0e0`  |
| 1173   | No file  | `e928f524c0e0`  |
| 1167   | No file  | `e928f524c0e0`  |
| 1164   | No file  | `e928f524c0e0`  |
| 1156   | No file  | `e928f524c0e0`  |
| 1149   | No file  | `e928f524c0e0`  |
| 1144   | No file  | `e928f524c0e0`  |
| 1137   | No file  | `e928f524c0e0`  |
| 1132   | No file  | `e928f524c0e0`  |
| 1127   | No file  | `e928f524c0e0`  |
| 1122   | No file  | `e928f524c0e0`  |
| 1118   | No file  | `e928f524c0e0`  |
| 1114   | No file  | `e928f524c0e0`  |
| 1109   | No file  | `e928f524c0e0`  |
| 1102   | No file  | `e928f524c0e0`  |
| 1096   | No file  | `e928f524c0e0`  |
| 1088   | No file  | `e928f524c0e0`  |
| 1081   | No file  | `e928f524c0e0`  |
| 1076   | No file  | `e928f524c0e0`  |
| 1069   | No file  | `e928f524c0e0`  |
| 1064   | No file  | `e928f524c0e0`  |
| 1058   | No file  | `e928f524c0e0`  |
| 1051   | No file  | `e928f524c0e0`  |
| 1044   | No file  | `e928f524c0e0`  |
| 1036   | No file  | `e928f524c0e0`  |
| 1026   | No file  | `e928f524c0e0`  |
| 1016   | No file  | `e928f524c0e0`  |
| 1009   | No file  | `e928f524c0e0`  |
| 1005   | No file  | `e928f524c0e0`  |
| 1000   | No file  | `e928f524c0e0`  |
| 998    | No file  | `e928f524c0e0`  |
| 990    | No file  | `e928f524c0e0`  |
| 979    | No file  | `e928f524c0e0`  |
| 972    | No file  | `e928f524c0e0`  |
| 963    | No file  | `e928f524c0e0`  |
| 955    | No file  | `e928f524c0e0`  |
| 946    | No file  | `e928f524c0e0`  |
| 938    | No file  | `e928f524c0e0`  |
| 927    | No file  | `e928f524c0e0`  |
| 911    | No file  | `e928f524c0e0`  |
| 904    | No file  | `e928f524c0e0`  |
| 899    | No file  | `e928f524c0e0`  |
| 894    | No file  | `e928f524c0e0`  |
| 885    | No file  | `e928f524c0e0`  |
| 879    | No file  | `e928f524c0e0`  |
| 872    | No file  | `e928f524c0e0`  |
| 864    | No file  | `e928f524c0e0`  |
| 855    | No file  | `e928f524c0e0`  |
| 853    | No file  | `e928f524c0e0`  |
| 845    | No file  | `e928f524c0e0`  |
| 837    | No file  | `e928f524c0e0`  |
| 829    | No file  | `e928f524c0e0`  |
| 822    | No file  | `e928f524c0e0`  |
| 814    | No file  | `e928f524c0e0`  |
| 805    | No file  | `e928f524c0e0`  |
| 794    | No file  | `e928f524c0e0`  |
| 787    | No file  | `e928f524c0e0`  |
| 780    | No file  | `e928f524c0e0`  |
| 771    | No file  | `e928f524c0e0`  |
| 760    | No file  | `e928f524c0e0`  |
| 748    | No file  | `e928f524c0e0`  |
| 741    | No file  | `e928f524c0e0`  |
| 736    | No file  | `e928f524c0e0`  |
| 731    | No file  | `e928f524c0e0`  |
| 723    | No file  | `e928f524c0e0`  |
| 711    | No file  | `e928f524c0e0`  |
| 707    | No file  | `e928f524c0e0`  |
| 697    | No file  | `e928f524c0e0`  |
| 689    | No file  | `e928f524c0e0`  |
| 683    | No file  | `e928f524c0e0`  |
| 678    | No file  | `e928f524c0e0`  |
| 670    | No file  | `e928f524c0e0`  |
| 661    | No file  | `e928f524c0e0`  |
| 656    | No file  | `e928f524c0e0`  |
| 652    | No file  | `e928f524c0e0`  |
| 643    | No file  | `e928f524c0e0`  |
| 637    | No file  | `e928f524c0e0`  |
| 630    | No file  | `e928f524c0e0`  |
| 627    | No file  | `e928f524c0e0`  |
| 621    | No file  | `e928f524c0e0`  |
| 617    | No file  | `e928f524c0e0`  |
| 615    | No file  | `e928f524c0e0`  |
| 606    | No file  | `e928f524c0e0`  |
| 599    | No file  | `e928f524c0e0`  |
| 592    | No file  | `e928f524c0e0`  |
| 586    | No file  | `e928f524c0e0`  |
| 577    | No file  | `e928f524c0e0`  |
| 569    | No file  | `e928f524c0e0`  |
| 561    | No file  | `e928f524c0e0`  |
| 554    | No file  | `e928f524c0e0`  |
| 542    | No file  | `e928f524c0e0`  |
| 532    | No file  | `e928f524c0e0`  |
| 531    | No file  | `e928f524c0e0`  |
| 526    | No file  | `e928f524c0e0`  |
| 521    | No file  | `e928f524c0e0`  |
| 517    | No file  | `e928f524c0e0`  |
| 510    | No file  | `e928f524c0e0`  |
| 508    | No file  | `e928f524c0e0`  |
| 504    | No file  | `e928f524c0e0`  |
| 497    | No file  | `e928f524c0e0`  |
| 491    | No file  | `e928f524c0e0`  |
| 485    | No file  | `e928f524c0e0`  |
| 478    | No file  | `e928f524c0e0`  |
| 472    | No file  | `e928f524c0e0`  |
| 466    | No file  | `e928f524c0e0`  |
| 457    | No file  | `e928f524c0e0`  |
| 452    | No file  | `e928f524c0e0`  |
| 449    | No file  | `e928f524c0e0`  |
| 435    | No file  | `e928f524c0e0`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                        |
| --------------------- | -------- | --------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6 |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (8 bytes)

| Offset  | Type | Field         | Notes                                                      |
| ------- | ---- | ------------- | ---------------------------------------------------------- |
| `+0x00` | u32  | character_key | `characterstatic.dbss` key of the siege object; one row each |
| `+0x04` | u32  | object_point  | Liberation points of the object; `1` to `150` on client 3482 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (6 bytes)

| Offset  | Type | Field         | Notes                                                      |
| ------- | ---- | ------------- | ---------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | object_point | |

## Field Names

The `MajorSiegeLiberationObjectPoint` sheet of the version 1784 server
datasheets has the columns `CharacterKey` and `MajorSiegeObjectPoint`, and
its 25 rows match the 25 rows of the client 1784 file by key and value (25
of 25). `object_point` is `MajorSiegeObjectPoint`; the sheet's
`#CharacterKeyName` note column names the keys `[길드] 점령전 바리케이드` ([Guild]
Conquest War barricade) and the other Conquest War buildings.

## Notes

- The rows are not sorted by key.
- Clients 1784 to 2765 have 25 rows (170 bytes); client 3002 and later have 71,
  adding keys in the `12797` to `12841` and `62403` to `62418` ranges
  that repeat the building names of the first 25. Client 3482 rates many objects lower than
  client 1784: the Medium Siege Tower Factory `2049` is worth `15`
  there and `50` on client 1784, the Big Hwacha `31078` `40` and `100`.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/majorsiege_tables.py`:
  the character key with its name, and the points.
