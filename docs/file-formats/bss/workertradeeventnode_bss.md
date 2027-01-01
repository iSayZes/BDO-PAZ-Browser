# `workertradeeventnode.bss` Format

## Purpose

The events a worker trade company of older clients can meet at each node: one
row per node with its [`workertradeevent.bss`](workertradeevent_bss.md) keys.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                       | Bytes | Records | Row bytes |
| ------ | ------------- | -------------------------- | ----- | ------- | --------- |
| 3      | 805 and later | `workertradeeventnode.bss` | 7,676 | 174 Row | 44        |
| 2      | 485 to 794    | `workertradeeventnode.bss` | 7,660 | 174 Row | 44        |
| 1      | 435 to 478    | `workertradeeventnode.bss` | 6,964 | 174 Row | 40        |

| Layout | File                       | Known           | Unknown       |
| ------ | -------------------------- | --------------- | ------------- |
| 3      | `workertradeeventnode.bss` | 6,980 B (90.9%) | 696 B (9.1%)  |
| 2      | `workertradeeventnode.bss` | 6,964 B (90.9%) | 696 B (9.1%)  |
| 1      | `workertradeeventnode.bss` | 6,268 B (90.0%) | 696 B (10.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `437d8ce956c4`  |
| 3561   | No file  | `437d8ce956c4`  |
| 3537   | No file  | `437d8ce956c4`  |
| 3483   | No file  | `437d8ce956c4`  |
| 3482   | No file  | `437d8ce956c4`  |
| 3474   | No file  | `437d8ce956c4`  |
| 3473   | No file  | `437d8ce956c4`  |
| 3464   | No file  | `437d8ce956c4`  |
| 3458   | No file  | `437d8ce956c4`  |
| 3454   | No file  | `437d8ce956c4`  |
| 3444   | No file  | `437d8ce956c4`  |
| 3435   | No file  | `437d8ce956c4`  |
| 3426   | No file  | `437d8ce956c4`  |
| 3418   | No file  | `437d8ce956c4`  |
| 3412   | No file  | `437d8ce956c4`  |
| 3402   | No file  | `437d8ce956c4`  |
| 3396   | No file  | `437d8ce956c4`  |
| 3387   | No file  | `437d8ce956c4`  |
| 3381   | No file  | `437d8ce956c4`  |
| 3373   | No file  | `437d8ce956c4`  |
| 3364   | No file  | `437d8ce956c4`  |
| 3356   | No file  | `437d8ce956c4`  |
| 3349   | No file  | `437d8ce956c4`  |
| 3342   | No file  | `437d8ce956c4`  |
| 3335   | No file  | `437d8ce956c4`  |
| 3326   | No file  | `437d8ce956c4`  |
| 3321   | No file  | `437d8ce956c4`  |
| 3314   | No file  | `437d8ce956c4`  |
| 3303   | No file  | `437d8ce956c4`  |
| 3302   | No file  | `437d8ce956c4`  |
| 3293   | No file  | `437d8ce956c4`  |
| 3283   | No file  | `437d8ce956c4`  |
| 3275   | No file  | `437d8ce956c4`  |
| 3267   | No file  | `437d8ce956c4`  |
| 3258   | No file  | `437d8ce956c4`  |
| 3251   | No file  | `437d8ce956c4`  |
| 3242   | No file  | `437d8ce956c4`  |
| 3235   | No file  | `437d8ce956c4`  |
| 3229   | No file  | `437d8ce956c4`  |
| 3212   | No file  | `437d8ce956c4`  |
| 3203   | No file  | `437d8ce956c4`  |
| 3193   | No file  | `437d8ce956c4`  |
| 3186   | No file  | `437d8ce956c4`  |
| 3177   | No file  | `437d8ce956c4`  |
| 3169   | No file  | `437d8ce956c4`  |
| 3158   | No file  | `437d8ce956c4`  |
| 3151   | No file  | `437d8ce956c4`  |
| 3144   | Layout 3 | `437d8ce956c4`  |
| 3133   | Layout 3 | `437d8ce956c4`  |
| 3125   | Layout 3 | `437d8ce956c4`  |
| 3118   | Layout 3 | `437d8ce956c4`  |
| 3111   | Layout 3 | `437d8ce956c4`  |
| 3103   | Layout 3 | `437d8ce956c4`  |
| 3095   | Layout 3 | `437d8ce956c4`  |
| 3086   | Layout 3 | `437d8ce956c4`  |
| 3072   | Layout 3 | `437d8ce956c4`  |
| 3062   | Layout 3 | `437d8ce956c4`  |
| 3052   | Layout 3 | `437d8ce956c4`  |
| 3045   | Layout 3 | `437d8ce956c4`  |
| 3037   | Layout 3 | `437d8ce956c4`  |
| 3030   | Layout 3 | `437d8ce956c4`  |
| 3021   | Layout 3 | `437d8ce956c4`  |
| 3012   | Layout 3 | `437d8ce956c4`  |
| 3002   | Layout 3 | `437d8ce956c4`  |
| 2995   | Layout 3 | `437d8ce956c4`  |
| 2987   | Layout 3 | `437d8ce956c4`  |
| 2978   | Layout 3 | `437d8ce956c4`  |
| 2970   | Layout 3 | `437d8ce956c4`  |
| 2959   | Layout 3 | `437d8ce956c4`  |
| 2951   | Layout 3 | `437d8ce956c4`  |
| 2942   | Layout 3 | `437d8ce956c4`  |
| 2935   | Layout 3 | `437d8ce956c4`  |
| 2932   | Layout 3 | `437d8ce956c4`  |
| 2923   | Layout 3 | `437d8ce956c4`  |
| 2919   | Layout 3 | `437d8ce956c4`  |
| 2907   | Layout 3 | `437d8ce956c4`  |
| 2900   | Layout 3 | `437d8ce956c4`  |
| 2891   | Layout 3 | `437d8ce956c4`  |
| 2882   | Layout 3 | `437d8ce956c4`  |
| 2872   | Layout 3 | `437d8ce956c4`  |
| 2863   | Layout 3 | `437d8ce956c4`  |
| 2855   | Layout 3 | `437d8ce956c4`  |
| 2849   | Layout 3 | `437d8ce956c4`  |
| 2844   | Layout 3 | `437d8ce956c4`  |
| 2834   | Layout 3 | `437d8ce956c4`  |
| 2825   | Layout 3 | `437d8ce956c4`  |
| 2819   | Layout 3 | `437d8ce956c4`  |
| 2811   | Layout 3 | `437d8ce956c4`  |
| 2803   | Layout 3 | `437d8ce956c4`  |
| 2794   | Layout 3 | `437d8ce956c4`  |
| 2783   | Layout 3 | `437d8ce956c4`  |
| 2774   | Layout 3 | `437d8ce956c4`  |
| 2765   | Layout 3 | `437d8ce956c4`  |
| 2756   | Layout 3 | `437d8ce956c4`  |
| 2750   | Layout 3 | `437d8ce956c4`  |
| 2743   | Layout 3 | `437d8ce956c4`  |
| 2736   | Layout 3 | `437d8ce956c4`  |
| 2726   | Layout 3 | `437d8ce956c4`  |
| 2717   | Layout 3 | `437d8ce956c4`  |
| 2709   | Layout 3 | `437d8ce956c4`  |
| 2703   | Layout 3 | `437d8ce956c4`  |
| 2695   | Layout 3 | `437d8ce956c4`  |
| 2684   | Layout 3 | `437d8ce956c4`  |
| 2672   | Layout 3 | `437d8ce956c4`  |
| 2665   | Layout 3 | `437d8ce956c4`  |
| 2657   | Layout 3 | `437d8ce956c4`  |
| 2649   | Layout 3 | `437d8ce956c4`  |
| 2644   | Layout 3 | `437d8ce956c4`  |
| 2637   | Layout 3 | `437d8ce956c4`  |
| 2629   | Layout 3 | `437d8ce956c4`  |
| 2619   | Layout 3 | `437d8ce956c4`  |
| 2612   | Layout 3 | `437d8ce956c4`  |
| 2606   | Layout 3 | `437d8ce956c4`  |
| 2602   | Layout 3 | `437d8ce956c4`  |
| 2601   | Layout 3 | `437d8ce956c4`  |
| 2592   | Layout 3 | `437d8ce956c4`  |
| 2583   | Layout 3 | `437d8ce956c4`  |
| 2575   | Layout 3 | `437d8ce956c4`  |
| 2567   | Layout 3 | `437d8ce956c4`  |
| 2560   | Layout 3 | `437d8ce956c4`  |
| 2553   | Layout 3 | `437d8ce956c4`  |
| 2545   | Layout 3 | `437d8ce956c4`  |
| 2538   | Layout 3 | `437d8ce956c4`  |
| 2529   | Layout 3 | `437d8ce956c4`  |
| 2519   | Layout 3 | `437d8ce956c4`  |
| 2513   | Layout 3 | `437d8ce956c4`  |
| 2510   | Layout 3 | `437d8ce956c4`  |
| 2507   | Layout 3 | `437d8ce956c4`  |
| 2503   | Layout 3 | `437d8ce956c4`  |
| 2498   | Layout 3 | `437d8ce956c4`  |
| 2492   | Layout 3 | `437d8ce956c4`  |
| 2487   | Layout 3 | `437d8ce956c4`  |
| 2480   | Layout 3 | `437d8ce956c4`  |
| 2474   | Layout 3 | `437d8ce956c4`  |
| 2468   | Layout 3 | `437d8ce956c4`  |
| 2460   | Layout 3 | `437d8ce956c4`  |
| 2453   | Layout 3 | `437d8ce956c4`  |
| 2444   | Layout 3 | `437d8ce956c4`  |
| 2438   | Layout 3 | `437d8ce956c4`  |
| 2434   | Layout 3 | `437d8ce956c4`  |
| 2429   | Layout 3 | `437d8ce956c4`  |
| 2421   | Layout 3 | `437d8ce956c4`  |
| 2414   | Layout 3 | `437d8ce956c4`  |
| 2407   | Layout 3 | `437d8ce956c4`  |
| 2401   | Layout 3 | `437d8ce956c4`  |
| 2397   | Layout 3 | `437d8ce956c4`  |
| 2393   | Layout 3 | `437d8ce956c4`  |
| 2384   | Layout 3 | `437d8ce956c4`  |
| 2378   | Layout 3 | `437d8ce956c4`  |
| 2372   | Layout 3 | `437d8ce956c4`  |
| 2358   | Layout 3 | `437d8ce956c4`  |
| 2352   | Layout 3 | `437d8ce956c4`  |
| 2347   | Layout 3 | `437d8ce956c4`  |
| 2343   | Layout 3 | `437d8ce956c4`  |
| 2335   | Layout 3 | `437d8ce956c4`  |
| 2327   | Layout 3 | `437d8ce956c4`  |
| 2324   | Layout 3 | `437d8ce956c4`  |
| 2319   | Layout 3 | `437d8ce956c4`  |
| 2313   | Layout 3 | `437d8ce956c4`  |
| 2308   | Layout 3 | `437d8ce956c4`  |
| 2302   | Layout 3 | `437d8ce956c4`  |
| 2295   | Layout 3 | `437d8ce956c4`  |
| 2290   | Layout 3 | `437d8ce956c4`  |
| 2284   | Layout 3 | `437d8ce956c4`  |
| 2276   | Layout 3 | `437d8ce956c4`  |
| 2269   | Layout 3 | `437d8ce956c4`  |
| 2259   | Layout 3 | `437d8ce956c4`  |
| 2250   | Layout 3 | `437d8ce956c4`  |
| 2243   | Layout 3 | `437d8ce956c4`  |
| 2235   | Layout 3 | `437d8ce956c4`  |
| 2229   | Layout 3 | `437d8ce956c4`  |
| 2224   | Layout 3 | `437d8ce956c4`  |
| 2218   | Layout 3 | `437d8ce956c4`  |
| 2215   | Layout 3 | `437d8ce956c4`  |
| 2207   | Layout 3 | `437d8ce956c4`  |
| 2203   | Layout 3 | `437d8ce956c4`  |
| 2196   | Layout 3 | `437d8ce956c4`  |
| 2192   | Layout 3 | `437d8ce956c4`  |
| 2189   | Layout 3 | `437d8ce956c4`  |
| 2183   | Layout 3 | `437d8ce956c4`  |
| 2179   | Layout 3 | `437d8ce956c4`  |
| 2171   | Layout 3 | `437d8ce956c4`  |
| 2163   | Layout 3 | `437d8ce956c4`  |
| 2156   | Layout 3 | `437d8ce956c4`  |
| 2151   | Layout 3 | `437d8ce956c4`  |
| 2147   | Layout 3 | `437d8ce956c4`  |
| 2142   | Layout 3 | `437d8ce956c4`  |
| 2138   | Layout 3 | `437d8ce956c4`  |
| 2134   | Layout 3 | `437d8ce956c4`  |
| 2130   | Layout 3 | `437d8ce956c4`  |
| 2122   | Layout 3 | `437d8ce956c4`  |
| 2107   | Layout 3 | `437d8ce956c4`  |
| 2098   | Layout 3 | `437d8ce956c4`  |
| 2089   | Layout 3 | `437d8ce956c4`  |
| 2081   | Layout 3 | `437d8ce956c4`  |
| 2073   | Layout 3 | `437d8ce956c4`  |
| 2067   | Layout 3 | `437d8ce956c4`  |
| 2063   | Layout 3 | `437d8ce956c4`  |
| 2059   | Layout 3 | `437d8ce956c4`  |
| 2052   | Layout 3 | `437d8ce956c4`  |
| 2044   | Layout 3 | `437d8ce956c4`  |
| 2039   | Layout 3 | `437d8ce956c4`  |
| 2032   | Layout 3 | `437d8ce956c4`  |
| 2025   | Layout 3 | `437d8ce956c4`  |
| 2011   | Layout 3 | `437d8ce956c4`  |
| 2005   | Layout 3 | `437d8ce956c4`  |
| 2000   | Layout 3 | `437d8ce956c4`  |
| 1996   | Layout 3 | `437d8ce956c4`  |
| 1991   | Layout 3 | `437d8ce956c4`  |
| 1985   | Layout 3 | `437d8ce956c4`  |
| 1980   | Layout 3 | `437d8ce956c4`  |
| 1969   | Layout 3 | `437d8ce956c4`  |
| 1964   | Layout 3 | `437d8ce956c4`  |
| 1958   | Layout 3 | `437d8ce956c4`  |
| 1950   | Layout 3 | `437d8ce956c4`  |
| 1945   | Layout 3 | `437d8ce956c4`  |
| 1937   | Layout 3 | `437d8ce956c4`  |
| 1933   | Layout 3 | `437d8ce956c4`  |
| 1927   | Layout 3 | `437d8ce956c4`  |
| 1921   | Layout 3 | `437d8ce956c4`  |
| 1914   | Layout 3 | `437d8ce956c4`  |
| 1908   | Layout 3 | `437d8ce956c4`  |
| 1897   | Layout 3 | `437d8ce956c4`  |
| 1892   | Layout 3 | `437d8ce956c4`  |
| 1886   | Layout 3 | `437d8ce956c4`  |
| 1881   | Layout 3 | `437d8ce956c4`  |
| 1871   | Layout 3 | `437d8ce956c4`  |
| 1866   | Layout 3 | `437d8ce956c4`  |
| 1862   | Layout 3 | `437d8ce956c4`  |
| 1854   | Layout 3 | `437d8ce956c4`  |
| 1846   | Layout 3 | `437d8ce956c4`  |
| 1838   | Layout 3 | `437d8ce956c4`  |
| 1832   | Layout 3 | `437d8ce956c4`  |
| 1826   | Layout 3 | `437d8ce956c4`  |
| 1822   | Layout 3 | `437d8ce956c4`  |
| 1818   | Layout 3 | `437d8ce956c4`  |
| 1804   | Layout 3 | `437d8ce956c4`  |
| 1794   | Layout 3 | `437d8ce956c4`  |
| 1790   | Layout 3 | `437d8ce956c4`  |
| 1784   | Layout 3 | `437d8ce956c4`  |
| 1774   | Layout 3 | `437d8ce956c4`  |
| 1771   | Layout 3 | `437d8ce956c4`  |
| 1762   | Layout 3 | `437d8ce956c4`  |
| 1759   | Layout 3 | `437d8ce956c4`  |
| 1754   | Layout 3 | `437d8ce956c4`  |
| 1749   | Layout 3 | `437d8ce956c4`  |
| 1743   | Layout 3 | `437d8ce956c4`  |
| 1737   | Layout 3 | `437d8ce956c4`  |
| 1731   | Layout 3 | `437d8ce956c4`  |
| 1725   | Layout 3 | `437d8ce956c4`  |
| 1717   | Layout 3 | `437d8ce956c4`  |
| 1710   | Layout 3 | `437d8ce956c4`  |
| 1704   | Layout 3 | `437d8ce956c4`  |
| 1698   | Layout 3 | `437d8ce956c4`  |
| 1690   | Layout 3 | `437d8ce956c4`  |
| 1685   | Layout 3 | `437d8ce956c4`  |
| 1680   | Layout 3 | `437d8ce956c4`  |
| 1674   | Layout 3 | `437d8ce956c4`  |
| 1668   | Layout 3 | `437d8ce956c4`  |
| 1659   | Layout 3 | `437d8ce956c4`  |
| 1649   | Layout 3 | `437d8ce956c4`  |
| 1642   | Layout 3 | `437d8ce956c4`  |
| 1636   | Layout 3 | `437d8ce956c4`  |
| 1628   | Layout 3 | `437d8ce956c4`  |
| 1622   | Layout 3 | `437d8ce956c4`  |
| 1614   | Layout 3 | `437d8ce956c4`  |
| 1608   | Layout 3 | `437d8ce956c4`  |
| 1602   | Layout 3 | `437d8ce956c4`  |
| 1598   | Layout 3 | `437d8ce956c4`  |
| 1594   | Layout 3 | `437d8ce956c4`  |
| 1590   | Layout 3 | `437d8ce956c4`  |
| 1587   | Layout 3 | `437d8ce956c4`  |
| 1584   | Layout 3 | `437d8ce956c4`  |
| 1579   | Layout 3 | `437d8ce956c4`  |
| 1572   | Layout 3 | `437d8ce956c4`  |
| 1565   | Layout 3 | `437d8ce956c4`  |
| 1559   | Layout 3 | `437d8ce956c4`  |
| 1554   | Layout 3 | `437d8ce956c4`  |
| 1547   | Layout 3 | `437d8ce956c4`  |
| 1537   | Layout 3 | `437d8ce956c4`  |
| 1529   | Layout 3 | `437d8ce956c4`  |
| 1524   | Layout 3 | `437d8ce956c4`  |
| 1519   | Layout 3 | `437d8ce956c4`  |
| 1509   | Layout 3 | `437d8ce956c4`  |
| 1506   | Layout 3 | `437d8ce956c4`  |
| 1504   | Layout 3 | `437d8ce956c4`  |
| 1500   | Layout 3 | `437d8ce956c4`  |
| 1493   | Layout 3 | `437d8ce956c4`  |
| 1489   | Layout 3 | `437d8ce956c4`  |
| 1485   | Layout 3 | `437d8ce956c4`  |
| 1481   | Layout 3 | `437d8ce956c4`  |
| 1474   | Layout 3 | `437d8ce956c4`  |
| 1466   | Layout 3 | `437d8ce956c4`  |
| 1462   | Layout 3 | `437d8ce956c4`  |
| 1459   | Layout 3 | `437d8ce956c4`  |
| 1453   | Layout 3 | `437d8ce956c4`  |
| 1450   | Layout 3 | `437d8ce956c4`  |
| 1445   | Layout 3 | `437d8ce956c4`  |
| 1439   | Layout 3 | `437d8ce956c4`  |
| 1433   | Layout 3 | `437d8ce956c4`  |
| 1430   | Layout 3 | `437d8ce956c4`  |
| 1426   | Layout 3 | `437d8ce956c4`  |
| 1421   | Layout 3 | `437d8ce956c4`  |
| 1417   | Layout 3 | `437d8ce956c4`  |
| 1416   | Layout 3 | `437d8ce956c4`  |
| 1409   | Layout 3 | `437d8ce956c4`  |
| 1405   | Layout 3 | `437d8ce956c4`  |
| 1401   | Layout 3 | `437d8ce956c4`  |
| 1396   | Layout 3 | `437d8ce956c4`  |
| 1391   | Layout 3 | `437d8ce956c4`  |
| 1390   | Layout 3 | `437d8ce956c4`  |
| 1386   | Layout 3 | `437d8ce956c4`  |
| 1381   | Layout 3 | `437d8ce956c4`  |
| 1379   | Layout 3 | `437d8ce956c4`  |
| 1372   | Layout 3 | `437d8ce956c4`  |
| 1366   | Layout 3 | `437d8ce956c4`  |
| 1364   | Layout 3 | `437d8ce956c4`  |
| 1363   | Layout 3 | `437d8ce956c4`  |
| 1360   | Layout 3 | `437d8ce956c4`  |
| 1358   | Layout 3 | `437d8ce956c4`  |
| 1355   | Layout 3 | `437d8ce956c4`  |
| 1351   | Layout 3 | `437d8ce956c4`  |
| 1348   | Layout 3 | `437d8ce956c4`  |
| 1346   | Layout 3 | `437d8ce956c4`  |
| 1341   | Layout 3 | `437d8ce956c4`  |
| 1340   | Layout 3 | `437d8ce956c4`  |
| 1338   | Layout 3 | `437d8ce956c4`  |
| 1335   | Layout 3 | `437d8ce956c4`  |
| 1333   | Layout 3 | `437d8ce956c4`  |
| 1329   | Layout 3 | `437d8ce956c4`  |
| 1327   | Layout 3 | `437d8ce956c4`  |
| 1324   | Layout 3 | `437d8ce956c4`  |
| 1321   | Layout 3 | `437d8ce956c4`  |
| 1319   | Layout 3 | `437d8ce956c4`  |
| 1318   | Layout 3 | `437d8ce956c4`  |
| 1316   | Layout 3 | `437d8ce956c4`  |
| 1313   | Layout 3 | `437d8ce956c4`  |
| 1311   | Layout 3 | `437d8ce956c4`  |
| 1309   | Layout 3 | `437d8ce956c4`  |
| 1304   | Layout 3 | `437d8ce956c4`  |
| 1292   | Layout 3 | `437d8ce956c4`  |
| 1286   | Layout 3 | `437d8ce956c4`  |
| 1280   | Layout 3 | `437d8ce956c4`  |
| 1276   | Layout 3 | `437d8ce956c4`  |
| 1267   | Layout 3 | `437d8ce956c4`  |
| 1261   | Layout 3 | `437d8ce956c4`  |
| 1256   | Layout 3 | `437d8ce956c4`  |
| 1250   | Layout 3 | `437d8ce956c4`  |
| 1246   | Layout 3 | `437d8ce956c4`  |
| 1239   | Layout 3 | `437d8ce956c4`  |
| 1230   | Layout 3 | `437d8ce956c4`  |
| 1226   | Layout 3 | `437d8ce956c4`  |
| 1220   | Layout 3 | `437d8ce956c4`  |
| 1217   | Layout 3 | `437d8ce956c4`  |
| 1211   | Layout 3 | `437d8ce956c4`  |
| 1210   | Layout 3 | `437d8ce956c4`  |
| 1208   | Layout 3 | `437d8ce956c4`  |
| 1203   | Layout 3 | `437d8ce956c4`  |
| 1197   | Layout 3 | `437d8ce956c4`  |
| 1194   | Layout 3 | `437d8ce956c4`  |
| 1192   | Layout 3 | `437d8ce956c4`  |
| 1187   | Layout 3 | `437d8ce956c4`  |
| 1183   | Layout 3 | `437d8ce956c4`  |
| 1177   | Layout 3 | `437d8ce956c4`  |
| 1173   | Layout 3 | `437d8ce956c4`  |
| 1167   | Layout 3 | `437d8ce956c4`  |
| 1164   | Layout 3 | `437d8ce956c4`  |
| 1156   | Layout 3 | `437d8ce956c4`  |
| 1149   | Layout 3 | `437d8ce956c4`  |
| 1144   | Layout 3 | `437d8ce956c4`  |
| 1137   | Layout 3 | `437d8ce956c4`  |
| 1132   | Layout 3 | `437d8ce956c4`  |
| 1127   | Layout 3 | `437d8ce956c4`  |
| 1122   | Layout 3 | `437d8ce956c4`  |
| 1118   | Layout 3 | `437d8ce956c4`  |
| 1114   | Layout 3 | `437d8ce956c4`  |
| 1109   | Layout 3 | `437d8ce956c4`  |
| 1102   | Layout 3 | `437d8ce956c4`  |
| 1096   | Layout 3 | `437d8ce956c4`  |
| 1088   | Layout 3 | `437d8ce956c4`  |
| 1081   | Layout 3 | `437d8ce956c4`  |
| 1076   | Layout 3 | `437d8ce956c4`  |
| 1069   | Layout 3 | `437d8ce956c4`  |
| 1064   | Layout 3 | `437d8ce956c4`  |
| 1058   | Layout 3 | `437d8ce956c4`  |
| 1051   | Layout 3 | `437d8ce956c4`  |
| 1044   | Layout 3 | `437d8ce956c4`  |
| 1036   | Layout 3 | `437d8ce956c4`  |
| 1026   | Layout 3 | `437d8ce956c4`  |
| 1016   | Layout 3 | `437d8ce956c4`  |
| 1009   | Layout 3 | `437d8ce956c4`  |
| 1005   | Layout 3 | `437d8ce956c4`  |
| 1000   | Layout 3 | `437d8ce956c4`  |
| 998    | Layout 3 | `437d8ce956c4`  |
| 990    | Layout 3 | `437d8ce956c4`  |
| 979    | Layout 3 | `437d8ce956c4`  |
| 972    | Layout 3 | `437d8ce956c4`  |
| 963    | Layout 3 | `437d8ce956c4`  |
| 955    | Layout 3 | `437d8ce956c4`  |
| 946    | Layout 3 | `437d8ce956c4`  |
| 938    | Layout 3 | `437d8ce956c4`  |
| 927    | Layout 3 | `437d8ce956c4`  |
| 911    | Layout 3 | `437d8ce956c4`  |
| 904    | Layout 3 | `437d8ce956c4`  |
| 899    | Layout 3 | `437d8ce956c4`  |
| 894    | Layout 3 | `437d8ce956c4`  |
| 885    | Layout 3 | `437d8ce956c4`  |
| 879    | Layout 3 | `437d8ce956c4`  |
| 872    | Layout 3 | `437d8ce956c4`  |
| 864    | Layout 3 | `437d8ce956c4`  |
| 855    | Layout 3 | `437d8ce956c4`  |
| 853    | Layout 3 | `437d8ce956c4`  |
| 845    | Layout 3 | `437d8ce956c4`  |
| 837    | Layout 3 | `437d8ce956c4`  |
| 829    | Layout 3 | `437d8ce956c4`  |
| 822    | Layout 3 | `437d8ce956c4`  |
| 814    | Layout 3 | `437d8ce956c4`  |
| 805    | Layout 3 | `437d8ce956c4`  |
| 794    | Layout 2 | `437d8ce956c4`  |
| 787    | Layout 2 | `437d8ce956c4`  |
| 780    | Layout 2 | `437d8ce956c4`  |
| 771    | Layout 2 | `437d8ce956c4`  |
| 760    | Layout 2 | `437d8ce956c4`  |
| 748    | Layout 2 | `437d8ce956c4`  |
| 741    | Layout 2 | `437d8ce956c4`  |
| 736    | Layout 2 | `437d8ce956c4`  |
| 731    | Layout 2 | `437d8ce956c4`  |
| 723    | Layout 2 | `437d8ce956c4`  |
| 711    | Layout 2 | `437d8ce956c4`  |
| 707    | Layout 2 | `437d8ce956c4`  |
| 697    | Layout 2 | `437d8ce956c4`  |
| 689    | Layout 2 | `437d8ce956c4`  |
| 683    | Layout 2 | `437d8ce956c4`  |
| 678    | Layout 2 | `437d8ce956c4`  |
| 670    | Layout 2 | `437d8ce956c4`  |
| 661    | Layout 2 | `437d8ce956c4`  |
| 656    | Layout 2 | `437d8ce956c4`  |
| 652    | Layout 2 | `437d8ce956c4`  |
| 643    | Layout 2 | `437d8ce956c4`  |
| 637    | Layout 2 | `437d8ce956c4`  |
| 630    | Layout 2 | `437d8ce956c4`  |
| 627    | Layout 2 | `437d8ce956c4`  |
| 621    | Layout 2 | `437d8ce956c4`  |
| 617    | Layout 2 | `437d8ce956c4`  |
| 615    | Layout 2 | `437d8ce956c4`  |
| 606    | Layout 2 | `437d8ce956c4`  |
| 599    | Layout 2 | `437d8ce956c4`  |
| 592    | Layout 2 | `437d8ce956c4`  |
| 586    | Layout 2 | `437d8ce956c4`  |
| 577    | Layout 2 | `437d8ce956c4`  |
| 569    | Layout 2 | `437d8ce956c4`  |
| 561    | Layout 2 | `437d8ce956c4`  |
| 554    | Layout 2 | `437d8ce956c4`  |
| 542    | Layout 2 | `437d8ce956c4`  |
| 532    | Layout 2 | `437d8ce956c4`  |
| 531    | Layout 2 | `437d8ce956c4`  |
| 526    | Layout 2 | `437d8ce956c4`  |
| 521    | Layout 2 | `437d8ce956c4`  |
| 517    | Layout 2 | `437d8ce956c4`  |
| 510    | Layout 2 | `437d8ce956c4`  |
| 508    | Layout 2 | `437d8ce956c4`  |
| 504    | Layout 2 | `437d8ce956c4`  |
| 497    | Layout 2 | `437d8ce956c4`  |
| 491    | Layout 2 | `437d8ce956c4`  |
| 485    | Layout 2 | `437d8ce956c4`  |
| 478    | Layout 1 | `437d8ce956c4`  |
| 472    | Layout 1 | `437d8ce956c4`  |
| 466    | Layout 1 | `437d8ce956c4`  |
| 457    | Layout 1 | `437d8ce956c4`  |
| 452    | Layout 1 | `437d8ce956c4`  |
| 449    | Layout 1 | `437d8ce956c4`  |
| 435    | Layout 1 | `437d8ce956c4`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                          |
| ---------------------- | -------- | ----------------------------- |
| `workertradeevent.bss` | Optional | The Korean text of each event |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type         | Field              | Notes                             |
| ------------------- | ------------ | ------------------ | --------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                      |
| `+0x04`             | u32          | count              | Number of nodes                   |
| `+0x08`             | Row[count]   | rows               | See Row                           |
| `rows+0x00`         | String Table | string_table       | See String Table                  |
| `string_table+0x00` | u32          | string_table_start | Absolute offset of `string_count` |
| `string_table+0x04` | u32          | zero               | Always `0`                        |

### Row (variable: 20 bytes + event keys)

| Offset            | Type             | Field                 | Notes                                                  |
| ----------------- | ---------------- | --------------------- | ------------------------------------------------------ |
| `+0x00`           | u32              | waypoint_key          | Node key                                               |
| `+0x04`           | u64              | event_count           | `6` on every row (client 1784)                         |
| `+0x0C`           | u32[event_count] | event_keys            | [`workertradeevent.bss`](workertradeevent_bss.md) keys |
| `event_keys+0x00` | u32              | unknown_event_keys_00 | `0` on every row (client 1784)                         |
| `event_keys+0x04` | u32              | waypoint_key_dup      | Equals `waypoint_key`                                  |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 2

The same rows with no `PABR` magic, string table or trailer.

### File Layout

No `PABR` magic, no string table and no trailer.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

## Layout 1

The event count is a u32. Only the Row differs from Layout 2.

### Row (variable: 16 bytes + event keys)

| Offset            | Type             | Field                 | Notes                         |
| ----------------- | ---------------- | --------------------- | ----------------------------- |
| `+0x00`           | u32              | waypoint_key          |                               |
| `+0x04`           | u32              | event_count           | `6` on every row (client 478) |
| `+0x08`           | u32[event_count] | event_keys            |                               |
| `event_keys+0x00` | u32              | unknown_event_keys_00 | `0` on every row (client 478) |
| `event_keys+0x04` | u32              | waypoint_key_dup      |                               |

## Field Names

The names come from the `TradeEventNode_Table` sheet of the version 1784 server
datasheets (`Waypoint`, `EventKey` and `EventKey1` to `EventKey6`). On all 174
rows of client 1784 the list holds `EventKey1` to `EventKey6` in that order. The
value of the plain `EventKey` column is in the list of no row, so that column
does not reach the file.

## Open Questions

### What the u32 After the Events Holds

`unknown_event_keys_00` is `0` on every row, and no column of the sheet is
left for it except `EventKey`, whose values are not `0`.
