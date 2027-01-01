# `regiondropitemsortedregionkey.bss` Format

## Purpose

The row keys of [`regiondropitem.dbss`](../dbss/regiondropitem_dbss.md) in
display order: one region key per hunting ground, sorted by the row's
`index`. Client 2970 and later do not ship it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records | Row bytes |
| ------ | -------------- | ----------------------------------- | ----- | ------- | --------- |
| 1      | 1239 and later | `regiondropitemsortedregionkey.bss` | 140   | 68 Row  | 2         |

| Layout | File                                | Known          | Unknown    |
| ------ | ----------------------------------- | -------------- | ---------- |
| 1      | `regiondropitemsortedregionkey.bss` | 140 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `b31dc5573e9a`  |
| 3561   | No file  | `b31dc5573e9a`  |
| 3537   | No file  | `b31dc5573e9a`  |
| 3483   | No file  | `b31dc5573e9a`  |
| 3482   | No file  | `b31dc5573e9a`  |
| 3474   | No file  | `b31dc5573e9a`  |
| 3473   | No file  | `b31dc5573e9a`  |
| 3464   | No file  | `b31dc5573e9a`  |
| 3458   | No file  | `b31dc5573e9a`  |
| 3454   | No file  | `b31dc5573e9a`  |
| 3444   | No file  | `b31dc5573e9a`  |
| 3435   | No file  | `b31dc5573e9a`  |
| 3426   | No file  | `b31dc5573e9a`  |
| 3418   | No file  | `b31dc5573e9a`  |
| 3412   | No file  | `b31dc5573e9a`  |
| 3402   | No file  | `b31dc5573e9a`  |
| 3396   | No file  | `b31dc5573e9a`  |
| 3387   | No file  | `b31dc5573e9a`  |
| 3381   | No file  | `b31dc5573e9a`  |
| 3373   | No file  | `b31dc5573e9a`  |
| 3364   | No file  | `b31dc5573e9a`  |
| 3356   | No file  | `b31dc5573e9a`  |
| 3349   | No file  | `b31dc5573e9a`  |
| 3342   | No file  | `b31dc5573e9a`  |
| 3335   | No file  | `b31dc5573e9a`  |
| 3326   | No file  | `b31dc5573e9a`  |
| 3321   | No file  | `b31dc5573e9a`  |
| 3314   | No file  | `b31dc5573e9a`  |
| 3303   | No file  | `b31dc5573e9a`  |
| 3302   | No file  | `b31dc5573e9a`  |
| 3293   | No file  | `b31dc5573e9a`  |
| 3283   | No file  | `b31dc5573e9a`  |
| 3275   | No file  | `b31dc5573e9a`  |
| 3267   | No file  | `b31dc5573e9a`  |
| 3258   | No file  | `b31dc5573e9a`  |
| 3251   | No file  | `b31dc5573e9a`  |
| 3242   | No file  | `b31dc5573e9a`  |
| 3235   | No file  | `b31dc5573e9a`  |
| 3229   | No file  | `b31dc5573e9a`  |
| 3212   | No file  | `b31dc5573e9a`  |
| 3203   | No file  | `b31dc5573e9a`  |
| 3193   | No file  | `b31dc5573e9a`  |
| 3186   | No file  | `b31dc5573e9a`  |
| 3177   | No file  | `b31dc5573e9a`  |
| 3169   | No file  | `b31dc5573e9a`  |
| 3158   | No file  | `b31dc5573e9a`  |
| 3151   | No file  | `b31dc5573e9a`  |
| 3144   | No file  | `b31dc5573e9a`  |
| 3133   | No file  | `b31dc5573e9a`  |
| 3125   | No file  | `b31dc5573e9a`  |
| 3118   | No file  | `b31dc5573e9a`  |
| 3111   | No file  | `b31dc5573e9a`  |
| 3103   | No file  | `b31dc5573e9a`  |
| 3095   | No file  | `b31dc5573e9a`  |
| 3086   | No file  | `b31dc5573e9a`  |
| 3072   | No file  | `b31dc5573e9a`  |
| 3062   | No file  | `b31dc5573e9a`  |
| 3052   | No file  | `b31dc5573e9a`  |
| 3045   | No file  | `b31dc5573e9a`  |
| 3037   | No file  | `b31dc5573e9a`  |
| 3030   | No file  | `b31dc5573e9a`  |
| 3021   | No file  | `b31dc5573e9a`  |
| 3012   | No file  | `b31dc5573e9a`  |
| 3002   | No file  | `b31dc5573e9a`  |
| 2995   | No file  | `b31dc5573e9a`  |
| 2987   | No file  | `b31dc5573e9a`  |
| 2978   | No file  | `b31dc5573e9a`  |
| 2970   | No file  | `b31dc5573e9a`  |
| 2959   | Layout 1 | `b31dc5573e9a`  |
| 2951   | Layout 1 | `b31dc5573e9a`  |
| 2942   | Layout 1 | `b31dc5573e9a`  |
| 2935   | Layout 1 | `b31dc5573e9a`  |
| 2932   | Layout 1 | `b31dc5573e9a`  |
| 2923   | Layout 1 | `b31dc5573e9a`  |
| 2919   | Layout 1 | `b31dc5573e9a`  |
| 2907   | Layout 1 | `b31dc5573e9a`  |
| 2900   | Layout 1 | `b31dc5573e9a`  |
| 2891   | Layout 1 | `b31dc5573e9a`  |
| 2882   | Layout 1 | `b31dc5573e9a`  |
| 2872   | Layout 1 | `b31dc5573e9a`  |
| 2863   | Layout 1 | `b31dc5573e9a`  |
| 2855   | Layout 1 | `b31dc5573e9a`  |
| 2849   | Layout 1 | `b31dc5573e9a`  |
| 2844   | Layout 1 | `b31dc5573e9a`  |
| 2834   | Layout 1 | `b31dc5573e9a`  |
| 2825   | Layout 1 | `b31dc5573e9a`  |
| 2819   | Layout 1 | `b31dc5573e9a`  |
| 2811   | Layout 1 | `b31dc5573e9a`  |
| 2803   | Layout 1 | `b31dc5573e9a`  |
| 2794   | Layout 1 | `b31dc5573e9a`  |
| 2783   | Layout 1 | `b31dc5573e9a`  |
| 2774   | Layout 1 | `b31dc5573e9a`  |
| 2765   | Layout 1 | `b31dc5573e9a`  |
| 2756   | Layout 1 | `b31dc5573e9a`  |
| 2750   | Layout 1 | `b31dc5573e9a`  |
| 2743   | Layout 1 | `b31dc5573e9a`  |
| 2736   | Layout 1 | `b31dc5573e9a`  |
| 2726   | Layout 1 | `b31dc5573e9a`  |
| 2717   | Layout 1 | `b31dc5573e9a`  |
| 2709   | Layout 1 | `b31dc5573e9a`  |
| 2703   | Layout 1 | `b31dc5573e9a`  |
| 2695   | Layout 1 | `b31dc5573e9a`  |
| 2684   | Layout 1 | `b31dc5573e9a`  |
| 2672   | Layout 1 | `b31dc5573e9a`  |
| 2665   | Layout 1 | `b31dc5573e9a`  |
| 2657   | Layout 1 | `b31dc5573e9a`  |
| 2649   | Layout 1 | `b31dc5573e9a`  |
| 2644   | Layout 1 | `b31dc5573e9a`  |
| 2637   | Layout 1 | `b31dc5573e9a`  |
| 2629   | Layout 1 | `b31dc5573e9a`  |
| 2619   | Layout 1 | `b31dc5573e9a`  |
| 2612   | Layout 1 | `b31dc5573e9a`  |
| 2606   | Layout 1 | `b31dc5573e9a`  |
| 2602   | Layout 1 | `b31dc5573e9a`  |
| 2601   | Layout 1 | `b31dc5573e9a`  |
| 2592   | Layout 1 | `b31dc5573e9a`  |
| 2583   | Layout 1 | `b31dc5573e9a`  |
| 2575   | Layout 1 | `b31dc5573e9a`  |
| 2567   | Layout 1 | `b31dc5573e9a`  |
| 2560   | Layout 1 | `b31dc5573e9a`  |
| 2553   | Layout 1 | `b31dc5573e9a`  |
| 2545   | Layout 1 | `b31dc5573e9a`  |
| 2538   | Layout 1 | `b31dc5573e9a`  |
| 2529   | Layout 1 | `b31dc5573e9a`  |
| 2519   | Layout 1 | `b31dc5573e9a`  |
| 2513   | Layout 1 | `b31dc5573e9a`  |
| 2510   | Layout 1 | `b31dc5573e9a`  |
| 2507   | Layout 1 | `b31dc5573e9a`  |
| 2503   | Layout 1 | `b31dc5573e9a`  |
| 2498   | Layout 1 | `b31dc5573e9a`  |
| 2492   | Layout 1 | `b31dc5573e9a`  |
| 2487   | Layout 1 | `b31dc5573e9a`  |
| 2480   | Layout 1 | `b31dc5573e9a`  |
| 2474   | Layout 1 | `b31dc5573e9a`  |
| 2468   | Layout 1 | `b31dc5573e9a`  |
| 2460   | Layout 1 | `b31dc5573e9a`  |
| 2453   | Layout 1 | `b31dc5573e9a`  |
| 2444   | Layout 1 | `b31dc5573e9a`  |
| 2438   | Layout 1 | `b31dc5573e9a`  |
| 2434   | Layout 1 | `b31dc5573e9a`  |
| 2429   | Layout 1 | `b31dc5573e9a`  |
| 2421   | Layout 1 | `b31dc5573e9a`  |
| 2414   | Layout 1 | `b31dc5573e9a`  |
| 2407   | Layout 1 | `b31dc5573e9a`  |
| 2401   | Layout 1 | `b31dc5573e9a`  |
| 2397   | Layout 1 | `b31dc5573e9a`  |
| 2393   | Layout 1 | `b31dc5573e9a`  |
| 2384   | Layout 1 | `b31dc5573e9a`  |
| 2378   | Layout 1 | `b31dc5573e9a`  |
| 2372   | Layout 1 | `b31dc5573e9a`  |
| 2358   | Layout 1 | `b31dc5573e9a`  |
| 2352   | Layout 1 | `b31dc5573e9a`  |
| 2347   | Layout 1 | `b31dc5573e9a`  |
| 2343   | Layout 1 | `b31dc5573e9a`  |
| 2335   | Layout 1 | `b31dc5573e9a`  |
| 2327   | Layout 1 | `b31dc5573e9a`  |
| 2324   | Layout 1 | `b31dc5573e9a`  |
| 2319   | Layout 1 | `b31dc5573e9a`  |
| 2313   | Layout 1 | `b31dc5573e9a`  |
| 2308   | Layout 1 | `b31dc5573e9a`  |
| 2302   | Layout 1 | `b31dc5573e9a`  |
| 2295   | Layout 1 | `b31dc5573e9a`  |
| 2290   | Layout 1 | `b31dc5573e9a`  |
| 2284   | Layout 1 | `b31dc5573e9a`  |
| 2276   | Layout 1 | `b31dc5573e9a`  |
| 2269   | Layout 1 | `b31dc5573e9a`  |
| 2259   | Layout 1 | `b31dc5573e9a`  |
| 2250   | Layout 1 | `b31dc5573e9a`  |
| 2243   | Layout 1 | `b31dc5573e9a`  |
| 2235   | Layout 1 | `b31dc5573e9a`  |
| 2229   | Layout 1 | `b31dc5573e9a`  |
| 2224   | Layout 1 | `b31dc5573e9a`  |
| 2218   | Layout 1 | `b31dc5573e9a`  |
| 2215   | Layout 1 | `b31dc5573e9a`  |
| 2207   | Layout 1 | `b31dc5573e9a`  |
| 2203   | Layout 1 | `b31dc5573e9a`  |
| 2196   | Layout 1 | `b31dc5573e9a`  |
| 2192   | Layout 1 | `b31dc5573e9a`  |
| 2189   | Layout 1 | `b31dc5573e9a`  |
| 2183   | Layout 1 | `b31dc5573e9a`  |
| 2179   | Layout 1 | `b31dc5573e9a`  |
| 2171   | Layout 1 | `b31dc5573e9a`  |
| 2163   | Layout 1 | `b31dc5573e9a`  |
| 2156   | Layout 1 | `b31dc5573e9a`  |
| 2151   | Layout 1 | `b31dc5573e9a`  |
| 2147   | Layout 1 | `b31dc5573e9a`  |
| 2142   | Layout 1 | `b31dc5573e9a`  |
| 2138   | Layout 1 | `b31dc5573e9a`  |
| 2134   | Layout 1 | `b31dc5573e9a`  |
| 2130   | Layout 1 | `b31dc5573e9a`  |
| 2122   | Layout 1 | `b31dc5573e9a`  |
| 2107   | Layout 1 | `b31dc5573e9a`  |
| 2098   | Layout 1 | `b31dc5573e9a`  |
| 2089   | Layout 1 | `b31dc5573e9a`  |
| 2081   | Layout 1 | `b31dc5573e9a`  |
| 2073   | Layout 1 | `b31dc5573e9a`  |
| 2067   | Layout 1 | `b31dc5573e9a`  |
| 2063   | Layout 1 | `b31dc5573e9a`  |
| 2059   | Layout 1 | `b31dc5573e9a`  |
| 2052   | Layout 1 | `b31dc5573e9a`  |
| 2044   | Layout 1 | `b31dc5573e9a`  |
| 2039   | Layout 1 | `b31dc5573e9a`  |
| 2032   | Layout 1 | `b31dc5573e9a`  |
| 2025   | Layout 1 | `b31dc5573e9a`  |
| 2011   | Layout 1 | `b31dc5573e9a`  |
| 2005   | Layout 1 | `b31dc5573e9a`  |
| 2000   | Layout 1 | `b31dc5573e9a`  |
| 1996   | Layout 1 | `b31dc5573e9a`  |
| 1991   | Layout 1 | `b31dc5573e9a`  |
| 1985   | Layout 1 | `b31dc5573e9a`  |
| 1980   | Layout 1 | `b31dc5573e9a`  |
| 1969   | Layout 1 | `b31dc5573e9a`  |
| 1964   | Layout 1 | `b31dc5573e9a`  |
| 1958   | Layout 1 | `b31dc5573e9a`  |
| 1950   | Layout 1 | `b31dc5573e9a`  |
| 1945   | Layout 1 | `b31dc5573e9a`  |
| 1937   | Layout 1 | `b31dc5573e9a`  |
| 1933   | Layout 1 | `b31dc5573e9a`  |
| 1927   | Layout 1 | `b31dc5573e9a`  |
| 1921   | Layout 1 | `b31dc5573e9a`  |
| 1914   | Layout 1 | `b31dc5573e9a`  |
| 1908   | Layout 1 | `b31dc5573e9a`  |
| 1897   | Layout 1 | `b31dc5573e9a`  |
| 1892   | Layout 1 | `b31dc5573e9a`  |
| 1886   | Layout 1 | `b31dc5573e9a`  |
| 1881   | Layout 1 | `b31dc5573e9a`  |
| 1871   | Layout 1 | `b31dc5573e9a`  |
| 1866   | Layout 1 | `b31dc5573e9a`  |
| 1862   | Layout 1 | `b31dc5573e9a`  |
| 1854   | Layout 1 | `b31dc5573e9a`  |
| 1846   | Layout 1 | `b31dc5573e9a`  |
| 1838   | Layout 1 | `b31dc5573e9a`  |
| 1832   | Layout 1 | `b31dc5573e9a`  |
| 1826   | Layout 1 | `b31dc5573e9a`  |
| 1822   | Layout 1 | `b31dc5573e9a`  |
| 1818   | Layout 1 | `b31dc5573e9a`  |
| 1804   | Layout 1 | `b31dc5573e9a`  |
| 1794   | Layout 1 | `b31dc5573e9a`  |
| 1790   | Layout 1 | `b31dc5573e9a`  |
| 1784   | Layout 1 | `b31dc5573e9a`  |
| 1774   | Layout 1 | `b31dc5573e9a`  |
| 1771   | Layout 1 | `b31dc5573e9a`  |
| 1762   | Layout 1 | `b31dc5573e9a`  |
| 1759   | Layout 1 | `b31dc5573e9a`  |
| 1754   | Layout 1 | `b31dc5573e9a`  |
| 1749   | Layout 1 | `b31dc5573e9a`  |
| 1743   | Layout 1 | `b31dc5573e9a`  |
| 1737   | Layout 1 | `b31dc5573e9a`  |
| 1731   | Layout 1 | `b31dc5573e9a`  |
| 1725   | Layout 1 | `b31dc5573e9a`  |
| 1717   | Layout 1 | `b31dc5573e9a`  |
| 1710   | Layout 1 | `b31dc5573e9a`  |
| 1704   | Layout 1 | `b31dc5573e9a`  |
| 1698   | Layout 1 | `b31dc5573e9a`  |
| 1690   | Layout 1 | `b31dc5573e9a`  |
| 1685   | Layout 1 | `b31dc5573e9a`  |
| 1680   | Layout 1 | `b31dc5573e9a`  |
| 1674   | Layout 1 | `b31dc5573e9a`  |
| 1668   | Layout 1 | `b31dc5573e9a`  |
| 1659   | Layout 1 | `b31dc5573e9a`  |
| 1649   | Layout 1 | `b31dc5573e9a`  |
| 1642   | Layout 1 | `b31dc5573e9a`  |
| 1636   | Layout 1 | `b31dc5573e9a`  |
| 1628   | Layout 1 | `b31dc5573e9a`  |
| 1622   | Layout 1 | `b31dc5573e9a`  |
| 1614   | Layout 1 | `b31dc5573e9a`  |
| 1608   | Layout 1 | `b31dc5573e9a`  |
| 1602   | Layout 1 | `b31dc5573e9a`  |
| 1598   | Layout 1 | `b31dc5573e9a`  |
| 1594   | Layout 1 | `b31dc5573e9a`  |
| 1590   | Layout 1 | `b31dc5573e9a`  |
| 1587   | Layout 1 | `b31dc5573e9a`  |
| 1584   | Layout 1 | `b31dc5573e9a`  |
| 1579   | Layout 1 | `b31dc5573e9a`  |
| 1572   | Layout 1 | `b31dc5573e9a`  |
| 1565   | Layout 1 | `b31dc5573e9a`  |
| 1559   | Layout 1 | `b31dc5573e9a`  |
| 1554   | Layout 1 | `b31dc5573e9a`  |
| 1547   | Layout 1 | `b31dc5573e9a`  |
| 1537   | Layout 1 | `b31dc5573e9a`  |
| 1529   | Layout 1 | `b31dc5573e9a`  |
| 1524   | Layout 1 | `b31dc5573e9a`  |
| 1519   | Layout 1 | `b31dc5573e9a`  |
| 1509   | Layout 1 | `b31dc5573e9a`  |
| 1506   | Layout 1 | `b31dc5573e9a`  |
| 1504   | Layout 1 | `b31dc5573e9a`  |
| 1500   | Layout 1 | `b31dc5573e9a`  |
| 1493   | Layout 1 | `b31dc5573e9a`  |
| 1489   | Layout 1 | `b31dc5573e9a`  |
| 1485   | Layout 1 | `b31dc5573e9a`  |
| 1481   | Layout 1 | `b31dc5573e9a`  |
| 1474   | Layout 1 | `b31dc5573e9a`  |
| 1466   | Layout 1 | `b31dc5573e9a`  |
| 1462   | Layout 1 | `b31dc5573e9a`  |
| 1459   | Layout 1 | `b31dc5573e9a`  |
| 1453   | Layout 1 | `b31dc5573e9a`  |
| 1450   | Layout 1 | `b31dc5573e9a`  |
| 1445   | Layout 1 | `b31dc5573e9a`  |
| 1439   | Layout 1 | `b31dc5573e9a`  |
| 1433   | Layout 1 | `b31dc5573e9a`  |
| 1430   | Layout 1 | `b31dc5573e9a`  |
| 1426   | Layout 1 | `b31dc5573e9a`  |
| 1421   | Layout 1 | `b31dc5573e9a`  |
| 1417   | Layout 1 | `b31dc5573e9a`  |
| 1416   | Layout 1 | `b31dc5573e9a`  |
| 1409   | Layout 1 | `b31dc5573e9a`  |
| 1405   | Layout 1 | `b31dc5573e9a`  |
| 1401   | Layout 1 | `b31dc5573e9a`  |
| 1396   | Layout 1 | `b31dc5573e9a`  |
| 1391   | Layout 1 | `b31dc5573e9a`  |
| 1390   | Layout 1 | `b31dc5573e9a`  |
| 1386   | Layout 1 | `b31dc5573e9a`  |
| 1381   | Layout 1 | `b31dc5573e9a`  |
| 1379   | Layout 1 | `b31dc5573e9a`  |
| 1372   | Layout 1 | `b31dc5573e9a`  |
| 1366   | Layout 1 | `b31dc5573e9a`  |
| 1364   | Layout 1 | `b31dc5573e9a`  |
| 1363   | Layout 1 | `b31dc5573e9a`  |
| 1360   | Layout 1 | `b31dc5573e9a`  |
| 1358   | Layout 1 | `b31dc5573e9a`  |
| 1355   | Layout 1 | `b31dc5573e9a`  |
| 1351   | Layout 1 | `b31dc5573e9a`  |
| 1348   | Layout 1 | `b31dc5573e9a`  |
| 1346   | Layout 1 | `b31dc5573e9a`  |
| 1341   | Layout 1 | `b31dc5573e9a`  |
| 1340   | Layout 1 | `b31dc5573e9a`  |
| 1338   | Layout 1 | `b31dc5573e9a`  |
| 1335   | Layout 1 | `b31dc5573e9a`  |
| 1333   | Layout 1 | `b31dc5573e9a`  |
| 1329   | Layout 1 | `b31dc5573e9a`  |
| 1327   | Layout 1 | `b31dc5573e9a`  |
| 1324   | Layout 1 | `b31dc5573e9a`  |
| 1321   | Layout 1 | `b31dc5573e9a`  |
| 1319   | Layout 1 | `b31dc5573e9a`  |
| 1318   | Layout 1 | `b31dc5573e9a`  |
| 1316   | Layout 1 | `b31dc5573e9a`  |
| 1313   | Layout 1 | `b31dc5573e9a`  |
| 1311   | Layout 1 | `b31dc5573e9a`  |
| 1309   | Layout 1 | `b31dc5573e9a`  |
| 1304   | Layout 1 | `b31dc5573e9a`  |
| 1292   | Layout 1 | `b31dc5573e9a`  |
| 1286   | Layout 1 | `b31dc5573e9a`  |
| 1280   | Layout 1 | `b31dc5573e9a`  |
| 1276   | Layout 1 | `b31dc5573e9a`  |
| 1267   | Layout 1 | `b31dc5573e9a`  |
| 1261   | Layout 1 | `b31dc5573e9a`  |
| 1256   | Layout 1 | `b31dc5573e9a`  |
| 1250   | Layout 1 | `b31dc5573e9a`  |
| 1246   | Layout 1 | `b31dc5573e9a`  |
| 1239   | Layout 1 | `b31dc5573e9a`  |
| 1230   | No file  | `b31dc5573e9a`  |
| 1226   | No file  | `b31dc5573e9a`  |
| 1220   | No file  | `b31dc5573e9a`  |
| 1217   | No file  | `b31dc5573e9a`  |
| 1211   | No file  | `b31dc5573e9a`  |
| 1210   | No file  | `b31dc5573e9a`  |
| 1208   | No file  | `b31dc5573e9a`  |
| 1203   | No file  | `b31dc5573e9a`  |
| 1197   | No file  | `b31dc5573e9a`  |
| 1194   | No file  | `b31dc5573e9a`  |
| 1192   | No file  | `b31dc5573e9a`  |
| 1187   | No file  | `b31dc5573e9a`  |
| 1183   | No file  | `b31dc5573e9a`  |
| 1177   | No file  | `b31dc5573e9a`  |
| 1173   | No file  | `b31dc5573e9a`  |
| 1167   | No file  | `b31dc5573e9a`  |
| 1164   | No file  | `b31dc5573e9a`  |
| 1156   | No file  | `b31dc5573e9a`  |
| 1149   | No file  | `b31dc5573e9a`  |
| 1144   | No file  | `b31dc5573e9a`  |
| 1137   | No file  | `b31dc5573e9a`  |
| 1132   | No file  | `b31dc5573e9a`  |
| 1127   | No file  | `b31dc5573e9a`  |
| 1122   | No file  | `b31dc5573e9a`  |
| 1118   | No file  | `b31dc5573e9a`  |
| 1114   | No file  | `b31dc5573e9a`  |
| 1109   | No file  | `b31dc5573e9a`  |
| 1102   | No file  | `b31dc5573e9a`  |
| 1096   | No file  | `b31dc5573e9a`  |
| 1088   | No file  | `b31dc5573e9a`  |
| 1081   | No file  | `b31dc5573e9a`  |
| 1076   | No file  | `b31dc5573e9a`  |
| 1069   | No file  | `b31dc5573e9a`  |
| 1064   | No file  | `b31dc5573e9a`  |
| 1058   | No file  | `b31dc5573e9a`  |
| 1051   | No file  | `b31dc5573e9a`  |
| 1044   | No file  | `b31dc5573e9a`  |
| 1036   | No file  | `b31dc5573e9a`  |
| 1026   | No file  | `b31dc5573e9a`  |
| 1016   | No file  | `b31dc5573e9a`  |
| 1009   | No file  | `b31dc5573e9a`  |
| 1005   | No file  | `b31dc5573e9a`  |
| 1000   | No file  | `b31dc5573e9a`  |
| 998    | No file  | `b31dc5573e9a`  |
| 990    | No file  | `b31dc5573e9a`  |
| 979    | No file  | `b31dc5573e9a`  |
| 972    | No file  | `b31dc5573e9a`  |
| 963    | No file  | `b31dc5573e9a`  |
| 955    | No file  | `b31dc5573e9a`  |
| 946    | No file  | `b31dc5573e9a`  |
| 938    | No file  | `b31dc5573e9a`  |
| 927    | No file  | `b31dc5573e9a`  |
| 911    | No file  | `b31dc5573e9a`  |
| 904    | No file  | `b31dc5573e9a`  |
| 899    | No file  | `b31dc5573e9a`  |
| 894    | No file  | `b31dc5573e9a`  |
| 885    | No file  | `b31dc5573e9a`  |
| 879    | No file  | `b31dc5573e9a`  |
| 872    | No file  | `b31dc5573e9a`  |
| 864    | No file  | `b31dc5573e9a`  |
| 855    | No file  | `b31dc5573e9a`  |
| 853    | No file  | `b31dc5573e9a`  |
| 845    | No file  | `b31dc5573e9a`  |
| 837    | No file  | `b31dc5573e9a`  |
| 829    | No file  | `b31dc5573e9a`  |
| 822    | No file  | `b31dc5573e9a`  |
| 814    | No file  | `b31dc5573e9a`  |
| 805    | No file  | `b31dc5573e9a`  |
| 794    | No file  | `b31dc5573e9a`  |
| 787    | No file  | `b31dc5573e9a`  |
| 780    | No file  | `b31dc5573e9a`  |
| 771    | No file  | `b31dc5573e9a`  |
| 760    | No file  | `b31dc5573e9a`  |
| 748    | No file  | `b31dc5573e9a`  |
| 741    | No file  | `b31dc5573e9a`  |
| 736    | No file  | `b31dc5573e9a`  |
| 731    | No file  | `b31dc5573e9a`  |
| 723    | No file  | `b31dc5573e9a`  |
| 711    | No file  | `b31dc5573e9a`  |
| 707    | No file  | `b31dc5573e9a`  |
| 697    | No file  | `b31dc5573e9a`  |
| 689    | No file  | `b31dc5573e9a`  |
| 683    | No file  | `b31dc5573e9a`  |
| 678    | No file  | `b31dc5573e9a`  |
| 670    | No file  | `b31dc5573e9a`  |
| 661    | No file  | `b31dc5573e9a`  |
| 656    | No file  | `b31dc5573e9a`  |
| 652    | No file  | `b31dc5573e9a`  |
| 643    | No file  | `b31dc5573e9a`  |
| 637    | No file  | `b31dc5573e9a`  |
| 630    | No file  | `b31dc5573e9a`  |
| 627    | No file  | `b31dc5573e9a`  |
| 621    | No file  | `b31dc5573e9a`  |
| 617    | No file  | `b31dc5573e9a`  |
| 615    | No file  | `b31dc5573e9a`  |
| 606    | No file  | `b31dc5573e9a`  |
| 599    | No file  | `b31dc5573e9a`  |
| 592    | No file  | `b31dc5573e9a`  |
| 586    | No file  | `b31dc5573e9a`  |
| 577    | No file  | `b31dc5573e9a`  |
| 569    | No file  | `b31dc5573e9a`  |
| 561    | No file  | `b31dc5573e9a`  |
| 554    | No file  | `b31dc5573e9a`  |
| 542    | No file  | `b31dc5573e9a`  |
| 532    | No file  | `b31dc5573e9a`  |
| 531    | No file  | `b31dc5573e9a`  |
| 526    | No file  | `b31dc5573e9a`  |
| 521    | No file  | `b31dc5573e9a`  |
| 517    | No file  | `b31dc5573e9a`  |
| 510    | No file  | `b31dc5573e9a`  |
| 508    | No file  | `b31dc5573e9a`  |
| 504    | No file  | `b31dc5573e9a`  |
| 497    | No file  | `b31dc5573e9a`  |
| 491    | No file  | `b31dc5573e9a`  |
| 485    | No file  | `b31dc5573e9a`  |
| 478    | No file  | `b31dc5573e9a`  |
| 472    | No file  | `b31dc5573e9a`  |
| 466    | No file  | `b31dc5573e9a`  |
| 457    | No file  | `b31dc5573e9a`  |
| 452    | No file  | `b31dc5573e9a`  |
| 449    | No file  | `b31dc5573e9a`  |
| 435    | No file  | `b31dc5573e9a`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                       |
| --------------------- | -------- | -------------------------- |
| `languagedata_en.loc` | Optional | Region names, LOC type 17  |

All multi-byte values are little-endian.

## Layout 1

### File Layout

No `PABR` magic and no string table: a row count, then the rows back to
back to the end of the file.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (2 bytes)

| Offset  | Type | Field      | Notes                                                                                    |
| ------- | ---- | ---------- | ---------------------------------------------------------------------------------------- |
| `+0x00` | u16  | region_key | `region_key` of the `regiondropitem.dbss` row with the next higher `index`               |

## Notes

- On every client that ships both files, the list equals the
  `regiondropitem.dbss` keys sorted by `index`.
- The file has the `.bss` name but none of the PABR parts: no magic, no string
  table.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/scene_tables.py`.
