# `itemsortprioritytype.bss` Format

## Purpose

The sort priority of each item type, a PABR table of 2-byte rows. On client 3483
it has 21 rows: the type counts `0` to `20` in row order and the priority holds
each of `0` to `20` once.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------------- | ----- | ------- | --------- |
| 1      | 1832 and later | `itemsortprioritytype.bss` | 62    | 21 Row  | 2         |

| Layout | File                       | Known         | Unknown    |
| ------ | -------------------------- | ------------- | ---------- |
| 1      | `itemsortprioritytype.bss` | 62 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `53e5bdc8c318`  |
| 3561   | Layout 1 | `53e5bdc8c318`  |
| 3537   | Layout 1 | `53e5bdc8c318`  |
| 3483   | Layout 1 | `53e5bdc8c318`  |
| 3482   | Layout 1 | `53e5bdc8c318`  |
| 3474   | Layout 1 | `53e5bdc8c318`  |
| 3473   | Layout 1 | `53e5bdc8c318`  |
| 3464   | Layout 1 | `53e5bdc8c318`  |
| 3458   | Layout 1 | `53e5bdc8c318`  |
| 3454   | Layout 1 | `53e5bdc8c318`  |
| 3444   | Layout 1 | `53e5bdc8c318`  |
| 3435   | Layout 1 | `53e5bdc8c318`  |
| 3426   | Layout 1 | `53e5bdc8c318`  |
| 3418   | Layout 1 | `53e5bdc8c318`  |
| 3412   | Layout 1 | `53e5bdc8c318`  |
| 3402   | Layout 1 | `53e5bdc8c318`  |
| 3396   | Layout 1 | `53e5bdc8c318`  |
| 3387   | Layout 1 | `53e5bdc8c318`  |
| 3381   | Layout 1 | `53e5bdc8c318`  |
| 3373   | Layout 1 | `53e5bdc8c318`  |
| 3364   | Layout 1 | `53e5bdc8c318`  |
| 3356   | Layout 1 | `53e5bdc8c318`  |
| 3349   | Layout 1 | `53e5bdc8c318`  |
| 3342   | Layout 1 | `53e5bdc8c318`  |
| 3335   | Layout 1 | `53e5bdc8c318`  |
| 3326   | Layout 1 | `53e5bdc8c318`  |
| 3321   | Layout 1 | `53e5bdc8c318`  |
| 3314   | Layout 1 | `53e5bdc8c318`  |
| 3303   | Layout 1 | `53e5bdc8c318`  |
| 3302   | Layout 1 | `53e5bdc8c318`  |
| 3293   | Layout 1 | `53e5bdc8c318`  |
| 3283   | Layout 1 | `53e5bdc8c318`  |
| 3275   | Layout 1 | `53e5bdc8c318`  |
| 3267   | Layout 1 | `53e5bdc8c318`  |
| 3258   | Layout 1 | `53e5bdc8c318`  |
| 3251   | Layout 1 | `53e5bdc8c318`  |
| 3242   | Layout 1 | `53e5bdc8c318`  |
| 3235   | Layout 1 | `53e5bdc8c318`  |
| 3229   | Layout 1 | `53e5bdc8c318`  |
| 3212   | Layout 1 | `53e5bdc8c318`  |
| 3203   | Layout 1 | `53e5bdc8c318`  |
| 3193   | Layout 1 | `53e5bdc8c318`  |
| 3186   | Layout 1 | `53e5bdc8c318`  |
| 3177   | Layout 1 | `53e5bdc8c318`  |
| 3169   | Layout 1 | `53e5bdc8c318`  |
| 3158   | Layout 1 | `53e5bdc8c318`  |
| 3151   | Layout 1 | `53e5bdc8c318`  |
| 3144   | Layout 1 | `53e5bdc8c318`  |
| 3133   | Layout 1 | `53e5bdc8c318`  |
| 3125   | Layout 1 | `53e5bdc8c318`  |
| 3118   | Layout 1 | `53e5bdc8c318`  |
| 3111   | Layout 1 | `53e5bdc8c318`  |
| 3103   | Layout 1 | `53e5bdc8c318`  |
| 3095   | Layout 1 | `53e5bdc8c318`  |
| 3086   | Layout 1 | `53e5bdc8c318`  |
| 3072   | Layout 1 | `53e5bdc8c318`  |
| 3062   | Layout 1 | `53e5bdc8c318`  |
| 3052   | Layout 1 | `53e5bdc8c318`  |
| 3045   | Layout 1 | `53e5bdc8c318`  |
| 3037   | Layout 1 | `53e5bdc8c318`  |
| 3030   | Layout 1 | `53e5bdc8c318`  |
| 3021   | Layout 1 | `53e5bdc8c318`  |
| 3012   | Layout 1 | `53e5bdc8c318`  |
| 3002   | Layout 1 | `53e5bdc8c318`  |
| 2995   | Layout 1 | `53e5bdc8c318`  |
| 2987   | Layout 1 | `53e5bdc8c318`  |
| 2978   | Layout 1 | `53e5bdc8c318`  |
| 2970   | Layout 1 | `53e5bdc8c318`  |
| 2959   | Layout 1 | `53e5bdc8c318`  |
| 2951   | Layout 1 | `53e5bdc8c318`  |
| 2942   | Layout 1 | `53e5bdc8c318`  |
| 2935   | Layout 1 | `53e5bdc8c318`  |
| 2932   | Layout 1 | `53e5bdc8c318`  |
| 2923   | Layout 1 | `53e5bdc8c318`  |
| 2919   | Layout 1 | `53e5bdc8c318`  |
| 2907   | Layout 1 | `53e5bdc8c318`  |
| 2900   | Layout 1 | `53e5bdc8c318`  |
| 2891   | Layout 1 | `53e5bdc8c318`  |
| 2882   | Layout 1 | `53e5bdc8c318`  |
| 2872   | Layout 1 | `53e5bdc8c318`  |
| 2863   | Layout 1 | `53e5bdc8c318`  |
| 2855   | Layout 1 | `53e5bdc8c318`  |
| 2849   | Layout 1 | `53e5bdc8c318`  |
| 2844   | Layout 1 | `53e5bdc8c318`  |
| 2834   | Layout 1 | `53e5bdc8c318`  |
| 2825   | Layout 1 | `53e5bdc8c318`  |
| 2819   | Layout 1 | `53e5bdc8c318`  |
| 2811   | Layout 1 | `53e5bdc8c318`  |
| 2803   | Layout 1 | `53e5bdc8c318`  |
| 2794   | Layout 1 | `53e5bdc8c318`  |
| 2783   | Layout 1 | `53e5bdc8c318`  |
| 2774   | Layout 1 | `53e5bdc8c318`  |
| 2765   | Layout 1 | `53e5bdc8c318`  |
| 2756   | Layout 1 | `53e5bdc8c318`  |
| 2750   | Layout 1 | `53e5bdc8c318`  |
| 2743   | Layout 1 | `53e5bdc8c318`  |
| 2736   | Layout 1 | `53e5bdc8c318`  |
| 2726   | Layout 1 | `53e5bdc8c318`  |
| 2717   | Layout 1 | `53e5bdc8c318`  |
| 2709   | Layout 1 | `53e5bdc8c318`  |
| 2703   | Layout 1 | `53e5bdc8c318`  |
| 2695   | Layout 1 | `53e5bdc8c318`  |
| 2684   | Layout 1 | `53e5bdc8c318`  |
| 2672   | Layout 1 | `53e5bdc8c318`  |
| 2665   | Layout 1 | `53e5bdc8c318`  |
| 2657   | Layout 1 | `53e5bdc8c318`  |
| 2649   | Layout 1 | `53e5bdc8c318`  |
| 2644   | Layout 1 | `53e5bdc8c318`  |
| 2637   | Layout 1 | `53e5bdc8c318`  |
| 2629   | Layout 1 | `53e5bdc8c318`  |
| 2619   | Layout 1 | `53e5bdc8c318`  |
| 2612   | Layout 1 | `53e5bdc8c318`  |
| 2606   | Layout 1 | `53e5bdc8c318`  |
| 2602   | Layout 1 | `53e5bdc8c318`  |
| 2601   | Layout 1 | `53e5bdc8c318`  |
| 2592   | Layout 1 | `53e5bdc8c318`  |
| 2583   | Layout 1 | `53e5bdc8c318`  |
| 2575   | Layout 1 | `53e5bdc8c318`  |
| 2567   | Layout 1 | `53e5bdc8c318`  |
| 2560   | Layout 1 | `53e5bdc8c318`  |
| 2553   | Layout 1 | `53e5bdc8c318`  |
| 2545   | Layout 1 | `53e5bdc8c318`  |
| 2538   | Layout 1 | `53e5bdc8c318`  |
| 2529   | Layout 1 | `53e5bdc8c318`  |
| 2519   | Layout 1 | `53e5bdc8c318`  |
| 2513   | Layout 1 | `53e5bdc8c318`  |
| 2510   | Layout 1 | `53e5bdc8c318`  |
| 2507   | Layout 1 | `53e5bdc8c318`  |
| 2503   | Layout 1 | `53e5bdc8c318`  |
| 2498   | Layout 1 | `53e5bdc8c318`  |
| 2492   | Layout 1 | `53e5bdc8c318`  |
| 2487   | Layout 1 | `53e5bdc8c318`  |
| 2480   | Layout 1 | `53e5bdc8c318`  |
| 2474   | Layout 1 | `53e5bdc8c318`  |
| 2468   | Layout 1 | `53e5bdc8c318`  |
| 2460   | Layout 1 | `53e5bdc8c318`  |
| 2453   | Layout 1 | `53e5bdc8c318`  |
| 2444   | Layout 1 | `53e5bdc8c318`  |
| 2438   | Layout 1 | `53e5bdc8c318`  |
| 2434   | Layout 1 | `53e5bdc8c318`  |
| 2429   | Layout 1 | `53e5bdc8c318`  |
| 2421   | Layout 1 | `53e5bdc8c318`  |
| 2414   | Layout 1 | `53e5bdc8c318`  |
| 2407   | Layout 1 | `53e5bdc8c318`  |
| 2401   | Layout 1 | `53e5bdc8c318`  |
| 2397   | Layout 1 | `53e5bdc8c318`  |
| 2393   | Layout 1 | `53e5bdc8c318`  |
| 2384   | Layout 1 | `53e5bdc8c318`  |
| 2378   | Layout 1 | `53e5bdc8c318`  |
| 2372   | Layout 1 | `53e5bdc8c318`  |
| 2358   | Layout 1 | `53e5bdc8c318`  |
| 2352   | Layout 1 | `53e5bdc8c318`  |
| 2347   | Layout 1 | `53e5bdc8c318`  |
| 2343   | Layout 1 | `53e5bdc8c318`  |
| 2335   | Layout 1 | `53e5bdc8c318`  |
| 2327   | Layout 1 | `53e5bdc8c318`  |
| 2324   | Layout 1 | `53e5bdc8c318`  |
| 2319   | Layout 1 | `53e5bdc8c318`  |
| 2313   | Layout 1 | `53e5bdc8c318`  |
| 2308   | Layout 1 | `53e5bdc8c318`  |
| 2302   | Layout 1 | `53e5bdc8c318`  |
| 2295   | Layout 1 | `53e5bdc8c318`  |
| 2290   | Layout 1 | `53e5bdc8c318`  |
| 2284   | Layout 1 | `53e5bdc8c318`  |
| 2276   | Layout 1 | `53e5bdc8c318`  |
| 2269   | Layout 1 | `53e5bdc8c318`  |
| 2259   | Layout 1 | `53e5bdc8c318`  |
| 2250   | Layout 1 | `53e5bdc8c318`  |
| 2243   | Layout 1 | `53e5bdc8c318`  |
| 2235   | Layout 1 | `53e5bdc8c318`  |
| 2229   | Layout 1 | `53e5bdc8c318`  |
| 2224   | Layout 1 | `53e5bdc8c318`  |
| 2218   | Layout 1 | `53e5bdc8c318`  |
| 2215   | Layout 1 | `53e5bdc8c318`  |
| 2207   | Layout 1 | `53e5bdc8c318`  |
| 2203   | Layout 1 | `53e5bdc8c318`  |
| 2196   | Layout 1 | `53e5bdc8c318`  |
| 2192   | Layout 1 | `53e5bdc8c318`  |
| 2189   | Layout 1 | `53e5bdc8c318`  |
| 2183   | Layout 1 | `53e5bdc8c318`  |
| 2179   | Layout 1 | `53e5bdc8c318`  |
| 2171   | Layout 1 | `53e5bdc8c318`  |
| 2163   | Layout 1 | `53e5bdc8c318`  |
| 2156   | Layout 1 | `53e5bdc8c318`  |
| 2151   | Layout 1 | `53e5bdc8c318`  |
| 2147   | Layout 1 | `53e5bdc8c318`  |
| 2142   | Layout 1 | `53e5bdc8c318`  |
| 2138   | Layout 1 | `53e5bdc8c318`  |
| 2134   | Layout 1 | `53e5bdc8c318`  |
| 2130   | Layout 1 | `53e5bdc8c318`  |
| 2122   | Layout 1 | `53e5bdc8c318`  |
| 2107   | Layout 1 | `53e5bdc8c318`  |
| 2098   | Layout 1 | `53e5bdc8c318`  |
| 2089   | Layout 1 | `53e5bdc8c318`  |
| 2081   | Layout 1 | `53e5bdc8c318`  |
| 2073   | Layout 1 | `53e5bdc8c318`  |
| 2067   | Layout 1 | `53e5bdc8c318`  |
| 2063   | Layout 1 | `53e5bdc8c318`  |
| 2059   | Layout 1 | `53e5bdc8c318`  |
| 2052   | Layout 1 | `53e5bdc8c318`  |
| 2044   | Layout 1 | `53e5bdc8c318`  |
| 2039   | Layout 1 | `53e5bdc8c318`  |
| 2032   | Layout 1 | `53e5bdc8c318`  |
| 2025   | Layout 1 | `53e5bdc8c318`  |
| 2011   | Layout 1 | `53e5bdc8c318`  |
| 2005   | Layout 1 | `53e5bdc8c318`  |
| 2000   | Layout 1 | `53e5bdc8c318`  |
| 1996   | Layout 1 | `53e5bdc8c318`  |
| 1991   | Layout 1 | `53e5bdc8c318`  |
| 1985   | Layout 1 | `53e5bdc8c318`  |
| 1980   | Layout 1 | `53e5bdc8c318`  |
| 1969   | Layout 1 | `53e5bdc8c318`  |
| 1964   | Layout 1 | `53e5bdc8c318`  |
| 1958   | Layout 1 | `53e5bdc8c318`  |
| 1950   | Layout 1 | `53e5bdc8c318`  |
| 1945   | Layout 1 | `53e5bdc8c318`  |
| 1937   | Layout 1 | `53e5bdc8c318`  |
| 1933   | Layout 1 | `53e5bdc8c318`  |
| 1927   | Layout 1 | `53e5bdc8c318`  |
| 1921   | Layout 1 | `53e5bdc8c318`  |
| 1914   | Layout 1 | `53e5bdc8c318`  |
| 1908   | Layout 1 | `53e5bdc8c318`  |
| 1897   | Layout 1 | `53e5bdc8c318`  |
| 1892   | Layout 1 | `53e5bdc8c318`  |
| 1886   | Layout 1 | `53e5bdc8c318`  |
| 1881   | Layout 1 | `53e5bdc8c318`  |
| 1871   | Layout 1 | `53e5bdc8c318`  |
| 1866   | Layout 1 | `53e5bdc8c318`  |
| 1862   | Layout 1 | `53e5bdc8c318`  |
| 1854   | Layout 1 | `53e5bdc8c318`  |
| 1846   | Layout 1 | `53e5bdc8c318`  |
| 1838   | Layout 1 | `53e5bdc8c318`  |
| 1832   | Layout 1 | `53e5bdc8c318`  |
| 1826   | No file  | `53e5bdc8c318`  |
| 1822   | No file  | `53e5bdc8c318`  |
| 1818   | No file  | `53e5bdc8c318`  |
| 1804   | No file  | `53e5bdc8c318`  |
| 1794   | No file  | `53e5bdc8c318`  |
| 1790   | No file  | `53e5bdc8c318`  |
| 1784   | No file  | `53e5bdc8c318`  |
| 1774   | No file  | `53e5bdc8c318`  |
| 1771   | No file  | `53e5bdc8c318`  |
| 1762   | No file  | `53e5bdc8c318`  |
| 1759   | No file  | `53e5bdc8c318`  |
| 1754   | No file  | `53e5bdc8c318`  |
| 1749   | No file  | `53e5bdc8c318`  |
| 1743   | No file  | `53e5bdc8c318`  |
| 1737   | No file  | `53e5bdc8c318`  |
| 1731   | No file  | `53e5bdc8c318`  |
| 1725   | No file  | `53e5bdc8c318`  |
| 1717   | No file  | `53e5bdc8c318`  |
| 1710   | No file  | `53e5bdc8c318`  |
| 1704   | No file  | `53e5bdc8c318`  |
| 1698   | No file  | `53e5bdc8c318`  |
| 1690   | No file  | `53e5bdc8c318`  |
| 1685   | No file  | `53e5bdc8c318`  |
| 1680   | No file  | `53e5bdc8c318`  |
| 1674   | No file  | `53e5bdc8c318`  |
| 1668   | No file  | `53e5bdc8c318`  |
| 1659   | No file  | `53e5bdc8c318`  |
| 1649   | No file  | `53e5bdc8c318`  |
| 1642   | No file  | `53e5bdc8c318`  |
| 1636   | No file  | `53e5bdc8c318`  |
| 1628   | No file  | `53e5bdc8c318`  |
| 1622   | No file  | `53e5bdc8c318`  |
| 1614   | No file  | `53e5bdc8c318`  |
| 1608   | No file  | `53e5bdc8c318`  |
| 1602   | No file  | `53e5bdc8c318`  |
| 1598   | No file  | `53e5bdc8c318`  |
| 1594   | No file  | `53e5bdc8c318`  |
| 1590   | No file  | `53e5bdc8c318`  |
| 1587   | No file  | `53e5bdc8c318`  |
| 1584   | No file  | `53e5bdc8c318`  |
| 1579   | No file  | `53e5bdc8c318`  |
| 1572   | No file  | `53e5bdc8c318`  |
| 1565   | No file  | `53e5bdc8c318`  |
| 1559   | No file  | `53e5bdc8c318`  |
| 1554   | No file  | `53e5bdc8c318`  |
| 1547   | No file  | `53e5bdc8c318`  |
| 1537   | No file  | `53e5bdc8c318`  |
| 1529   | No file  | `53e5bdc8c318`  |
| 1524   | No file  | `53e5bdc8c318`  |
| 1519   | No file  | `53e5bdc8c318`  |
| 1509   | No file  | `53e5bdc8c318`  |
| 1506   | No file  | `53e5bdc8c318`  |
| 1504   | No file  | `53e5bdc8c318`  |
| 1500   | No file  | `53e5bdc8c318`  |
| 1493   | No file  | `53e5bdc8c318`  |
| 1489   | No file  | `53e5bdc8c318`  |
| 1485   | No file  | `53e5bdc8c318`  |
| 1481   | No file  | `53e5bdc8c318`  |
| 1474   | No file  | `53e5bdc8c318`  |
| 1466   | No file  | `53e5bdc8c318`  |
| 1462   | No file  | `53e5bdc8c318`  |
| 1459   | No file  | `53e5bdc8c318`  |
| 1453   | No file  | `53e5bdc8c318`  |
| 1450   | No file  | `53e5bdc8c318`  |
| 1445   | No file  | `53e5bdc8c318`  |
| 1439   | No file  | `53e5bdc8c318`  |
| 1433   | No file  | `53e5bdc8c318`  |
| 1430   | No file  | `53e5bdc8c318`  |
| 1426   | No file  | `53e5bdc8c318`  |
| 1421   | No file  | `53e5bdc8c318`  |
| 1417   | No file  | `53e5bdc8c318`  |
| 1416   | No file  | `53e5bdc8c318`  |
| 1409   | No file  | `53e5bdc8c318`  |
| 1405   | No file  | `53e5bdc8c318`  |
| 1401   | No file  | `53e5bdc8c318`  |
| 1396   | No file  | `53e5bdc8c318`  |
| 1391   | No file  | `53e5bdc8c318`  |
| 1390   | No file  | `53e5bdc8c318`  |
| 1386   | No file  | `53e5bdc8c318`  |
| 1381   | No file  | `53e5bdc8c318`  |
| 1379   | No file  | `53e5bdc8c318`  |
| 1372   | No file  | `53e5bdc8c318`  |
| 1366   | No file  | `53e5bdc8c318`  |
| 1364   | No file  | `53e5bdc8c318`  |
| 1363   | No file  | `53e5bdc8c318`  |
| 1360   | No file  | `53e5bdc8c318`  |
| 1358   | No file  | `53e5bdc8c318`  |
| 1355   | No file  | `53e5bdc8c318`  |
| 1351   | No file  | `53e5bdc8c318`  |
| 1348   | No file  | `53e5bdc8c318`  |
| 1346   | No file  | `53e5bdc8c318`  |
| 1341   | No file  | `53e5bdc8c318`  |
| 1340   | No file  | `53e5bdc8c318`  |
| 1338   | No file  | `53e5bdc8c318`  |
| 1335   | No file  | `53e5bdc8c318`  |
| 1333   | No file  | `53e5bdc8c318`  |
| 1329   | No file  | `53e5bdc8c318`  |
| 1327   | No file  | `53e5bdc8c318`  |
| 1324   | No file  | `53e5bdc8c318`  |
| 1321   | No file  | `53e5bdc8c318`  |
| 1319   | No file  | `53e5bdc8c318`  |
| 1318   | No file  | `53e5bdc8c318`  |
| 1316   | No file  | `53e5bdc8c318`  |
| 1313   | No file  | `53e5bdc8c318`  |
| 1311   | No file  | `53e5bdc8c318`  |
| 1309   | No file  | `53e5bdc8c318`  |
| 1304   | No file  | `53e5bdc8c318`  |
| 1292   | No file  | `53e5bdc8c318`  |
| 1286   | No file  | `53e5bdc8c318`  |
| 1280   | No file  | `53e5bdc8c318`  |
| 1276   | No file  | `53e5bdc8c318`  |
| 1267   | No file  | `53e5bdc8c318`  |
| 1261   | No file  | `53e5bdc8c318`  |
| 1256   | No file  | `53e5bdc8c318`  |
| 1250   | No file  | `53e5bdc8c318`  |
| 1246   | No file  | `53e5bdc8c318`  |
| 1239   | No file  | `53e5bdc8c318`  |
| 1230   | No file  | `53e5bdc8c318`  |
| 1226   | No file  | `53e5bdc8c318`  |
| 1220   | No file  | `53e5bdc8c318`  |
| 1217   | No file  | `53e5bdc8c318`  |
| 1211   | No file  | `53e5bdc8c318`  |
| 1210   | No file  | `53e5bdc8c318`  |
| 1208   | No file  | `53e5bdc8c318`  |
| 1203   | No file  | `53e5bdc8c318`  |
| 1197   | No file  | `53e5bdc8c318`  |
| 1194   | No file  | `53e5bdc8c318`  |
| 1192   | No file  | `53e5bdc8c318`  |
| 1187   | No file  | `53e5bdc8c318`  |
| 1183   | No file  | `53e5bdc8c318`  |
| 1177   | No file  | `53e5bdc8c318`  |
| 1173   | No file  | `53e5bdc8c318`  |
| 1167   | No file  | `53e5bdc8c318`  |
| 1164   | No file  | `53e5bdc8c318`  |
| 1156   | No file  | `53e5bdc8c318`  |
| 1149   | No file  | `53e5bdc8c318`  |
| 1144   | No file  | `53e5bdc8c318`  |
| 1137   | No file  | `53e5bdc8c318`  |
| 1132   | No file  | `53e5bdc8c318`  |
| 1127   | No file  | `53e5bdc8c318`  |
| 1122   | No file  | `53e5bdc8c318`  |
| 1118   | No file  | `53e5bdc8c318`  |
| 1114   | No file  | `53e5bdc8c318`  |
| 1109   | No file  | `53e5bdc8c318`  |
| 1102   | No file  | `53e5bdc8c318`  |
| 1096   | No file  | `53e5bdc8c318`  |
| 1088   | No file  | `53e5bdc8c318`  |
| 1081   | No file  | `53e5bdc8c318`  |
| 1076   | No file  | `53e5bdc8c318`  |
| 1069   | No file  | `53e5bdc8c318`  |
| 1064   | No file  | `53e5bdc8c318`  |
| 1058   | No file  | `53e5bdc8c318`  |
| 1051   | No file  | `53e5bdc8c318`  |
| 1044   | No file  | `53e5bdc8c318`  |
| 1036   | No file  | `53e5bdc8c318`  |
| 1026   | No file  | `53e5bdc8c318`  |
| 1016   | No file  | `53e5bdc8c318`  |
| 1009   | No file  | `53e5bdc8c318`  |
| 1005   | No file  | `53e5bdc8c318`  |
| 1000   | No file  | `53e5bdc8c318`  |
| 998    | No file  | `53e5bdc8c318`  |
| 990    | No file  | `53e5bdc8c318`  |
| 979    | No file  | `53e5bdc8c318`  |
| 972    | No file  | `53e5bdc8c318`  |
| 963    | No file  | `53e5bdc8c318`  |
| 955    | No file  | `53e5bdc8c318`  |
| 946    | No file  | `53e5bdc8c318`  |
| 938    | No file  | `53e5bdc8c318`  |
| 927    | No file  | `53e5bdc8c318`  |
| 911    | No file  | `53e5bdc8c318`  |
| 904    | No file  | `53e5bdc8c318`  |
| 899    | No file  | `53e5bdc8c318`  |
| 894    | No file  | `53e5bdc8c318`  |
| 885    | No file  | `53e5bdc8c318`  |
| 879    | No file  | `53e5bdc8c318`  |
| 872    | No file  | `53e5bdc8c318`  |
| 864    | No file  | `53e5bdc8c318`  |
| 855    | No file  | `53e5bdc8c318`  |
| 853    | No file  | `53e5bdc8c318`  |
| 845    | No file  | `53e5bdc8c318`  |
| 837    | No file  | `53e5bdc8c318`  |
| 829    | No file  | `53e5bdc8c318`  |
| 822    | No file  | `53e5bdc8c318`  |
| 814    | No file  | `53e5bdc8c318`  |
| 805    | No file  | `53e5bdc8c318`  |
| 794    | No file  | `53e5bdc8c318`  |
| 787    | No file  | `53e5bdc8c318`  |
| 780    | No file  | `53e5bdc8c318`  |
| 771    | No file  | `53e5bdc8c318`  |
| 760    | No file  | `53e5bdc8c318`  |
| 748    | No file  | `53e5bdc8c318`  |
| 741    | No file  | `53e5bdc8c318`  |
| 736    | No file  | `53e5bdc8c318`  |
| 731    | No file  | `53e5bdc8c318`  |
| 723    | No file  | `53e5bdc8c318`  |
| 711    | No file  | `53e5bdc8c318`  |
| 707    | No file  | `53e5bdc8c318`  |
| 697    | No file  | `53e5bdc8c318`  |
| 689    | No file  | `53e5bdc8c318`  |
| 683    | No file  | `53e5bdc8c318`  |
| 678    | No file  | `53e5bdc8c318`  |
| 670    | No file  | `53e5bdc8c318`  |
| 661    | No file  | `53e5bdc8c318`  |
| 656    | No file  | `53e5bdc8c318`  |
| 652    | No file  | `53e5bdc8c318`  |
| 643    | No file  | `53e5bdc8c318`  |
| 637    | No file  | `53e5bdc8c318`  |
| 630    | No file  | `53e5bdc8c318`  |
| 627    | No file  | `53e5bdc8c318`  |
| 621    | No file  | `53e5bdc8c318`  |
| 617    | No file  | `53e5bdc8c318`  |
| 615    | No file  | `53e5bdc8c318`  |
| 606    | No file  | `53e5bdc8c318`  |
| 599    | No file  | `53e5bdc8c318`  |
| 592    | No file  | `53e5bdc8c318`  |
| 586    | No file  | `53e5bdc8c318`  |
| 577    | No file  | `53e5bdc8c318`  |
| 569    | No file  | `53e5bdc8c318`  |
| 561    | No file  | `53e5bdc8c318`  |
| 554    | No file  | `53e5bdc8c318`  |
| 542    | No file  | `53e5bdc8c318`  |
| 532    | No file  | `53e5bdc8c318`  |
| 531    | No file  | `53e5bdc8c318`  |
| 526    | No file  | `53e5bdc8c318`  |
| 521    | No file  | `53e5bdc8c318`  |
| 517    | No file  | `53e5bdc8c318`  |
| 510    | No file  | `53e5bdc8c318`  |
| 508    | No file  | `53e5bdc8c318`  |
| 504    | No file  | `53e5bdc8c318`  |
| 497    | No file  | `53e5bdc8c318`  |
| 491    | No file  | `53e5bdc8c318`  |
| 485    | No file  | `53e5bdc8c318`  |
| 478    | No file  | `53e5bdc8c318`  |
| 472    | No file  | `53e5bdc8c318`  |
| 466    | No file  | `53e5bdc8c318`  |
| 457    | No file  | `53e5bdc8c318`  |
| 452    | No file  | `53e5bdc8c318`  |
| 449    | No file  | `53e5bdc8c318`  |
| 435    | No file  | `53e5bdc8c318`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (2 bytes)

| Offset  | Type | Field     | Notes                                                |
| ------- | ---- | --------- | ---------------------------------------------------- |
| `+0x00` | u8   | item_type | The row's position, `0` to `20` (client 3483)        |
| `+0x01` | u8   | priority  | Each of `0` to `20` once over the file (client 3483) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                   |
| ------- | ------------------ | ------------ | ----------------------- |
| `+0x00` | u32                | string_count | Number of strings       |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Values

The 21 rows of client 3483:

| `item_type` | `priority` | `item_type` | `priority` | `item_type` | `priority` |
| ----------- | ---------- | ----------- | ---------- | ----------- | ---------- |
| 0           | 4          | 7           | 7          | 14          | 12         |
| 1           | 0          | 8           | 14         | 15          | 17         |
| 2           | 2          | 9           | 16         | 16          | 5          |
| 3           | 9          | 10          | 3          | 17          | 15         |
| 4           | 6          | 11          | 8          | 18          | 18         |
| 5           | 1          | 12          | 10         | 19          | 19         |
| 6           | 11         | 13          | 13         | 20          | 20         |

## Field Names

The names come from the `ItemPrioritySort` sheet of a set of server sheets from about
client 2052. Its columns `ItemType` and `Priority` equal the first 18 rows of client
2052. The file has two more, `18` and `19`, each with its own number as priority.
Client 1784 has no `itemsortprioritytype.bss`.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/item_tables.py`.

## Open Questions

### Which Item Type Each Number Is

The sheet only has the numbers. The 21 values fit neither `CppEnums.ItemType` (12
members, `Normal` to `ToVehicle`) nor `CppEnums.ItemClassifyType` (18 members,
`Etc` to `DyeAmpule`) of the client 3482 `global_define_cpp_enum.luac`.
