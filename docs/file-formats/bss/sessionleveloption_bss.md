# `sessionleveloption.bss` Format

## Purpose

The three Shadow Arena session levels, the rooms players are sorted into by
rank points: the added rank point rate, the share of players that enter and
the players a level needs, for solo and duo matches. The file is gone from
client 2923.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------ | ----- | ------- | --------- |
| 5      | 1348 and later | `sessionleveloption.bss` | 102   | 6 Level | 13        |
| 4      | 1333 to 1346   | `sessionleveloption.bss` | 59    | 3 Level | 13        |
| 3      | 1318 to 1329   | `sessionleveloption.bss` | 56    | 3 Level | 12        |
| 2      | 1311 to 1316   | `sessionleveloption.bss` | 140   | 3 Level | 40        |
| 1      | 1304 to 1309   | `sessionleveloption.bss` | 44    | 3 Level | 8         |

| Layout | File                     | Known          | Unknown      |
| ------ | ------------------------ | -------------- | ------------ |
| 5      | `sessionleveloption.bss` | 102 B (100.0%) | 0 B (0.0%)   |
| 4      | `sessionleveloption.bss` | 59 B (100.0%)  | 0 B (0.0%)   |
| 3      | `sessionleveloption.bss` | 56 B (100.0%)  | 0 B (0.0%)   |
| 2      | `sessionleveloption.bss` | 56 B (40.0%)   | 84 B (60.0%) |
| 1      | `sessionleveloption.bss` | 44 B (100.0%)  | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `bef9b6750e69`  |
| 3561   | No file  | `bef9b6750e69`  |
| 3537   | No file  | `bef9b6750e69`  |
| 3483   | No file  | `bef9b6750e69`  |
| 3482   | No file  | `bef9b6750e69`  |
| 3474   | No file  | `bef9b6750e69`  |
| 3473   | No file  | `bef9b6750e69`  |
| 3464   | No file  | `bef9b6750e69`  |
| 3458   | No file  | `bef9b6750e69`  |
| 3454   | No file  | `bef9b6750e69`  |
| 3444   | No file  | `bef9b6750e69`  |
| 3435   | No file  | `bef9b6750e69`  |
| 3426   | No file  | `bef9b6750e69`  |
| 3418   | No file  | `bef9b6750e69`  |
| 3412   | No file  | `bef9b6750e69`  |
| 3402   | No file  | `bef9b6750e69`  |
| 3396   | No file  | `bef9b6750e69`  |
| 3387   | No file  | `bef9b6750e69`  |
| 3381   | No file  | `bef9b6750e69`  |
| 3373   | No file  | `bef9b6750e69`  |
| 3364   | No file  | `bef9b6750e69`  |
| 3356   | No file  | `bef9b6750e69`  |
| 3349   | No file  | `bef9b6750e69`  |
| 3342   | No file  | `bef9b6750e69`  |
| 3335   | No file  | `bef9b6750e69`  |
| 3326   | No file  | `bef9b6750e69`  |
| 3321   | No file  | `bef9b6750e69`  |
| 3314   | No file  | `bef9b6750e69`  |
| 3303   | No file  | `bef9b6750e69`  |
| 3302   | No file  | `bef9b6750e69`  |
| 3293   | No file  | `bef9b6750e69`  |
| 3283   | No file  | `bef9b6750e69`  |
| 3275   | No file  | `bef9b6750e69`  |
| 3267   | No file  | `bef9b6750e69`  |
| 3258   | No file  | `bef9b6750e69`  |
| 3251   | No file  | `bef9b6750e69`  |
| 3242   | No file  | `bef9b6750e69`  |
| 3235   | No file  | `bef9b6750e69`  |
| 3229   | No file  | `bef9b6750e69`  |
| 3212   | No file  | `bef9b6750e69`  |
| 3203   | No file  | `bef9b6750e69`  |
| 3193   | No file  | `bef9b6750e69`  |
| 3186   | No file  | `bef9b6750e69`  |
| 3177   | No file  | `bef9b6750e69`  |
| 3169   | No file  | `bef9b6750e69`  |
| 3158   | No file  | `bef9b6750e69`  |
| 3151   | No file  | `bef9b6750e69`  |
| 3144   | No file  | `bef9b6750e69`  |
| 3133   | No file  | `bef9b6750e69`  |
| 3125   | No file  | `bef9b6750e69`  |
| 3118   | No file  | `bef9b6750e69`  |
| 3111   | No file  | `bef9b6750e69`  |
| 3103   | No file  | `bef9b6750e69`  |
| 3095   | No file  | `bef9b6750e69`  |
| 3086   | No file  | `bef9b6750e69`  |
| 3072   | No file  | `bef9b6750e69`  |
| 3062   | No file  | `bef9b6750e69`  |
| 3052   | No file  | `bef9b6750e69`  |
| 3045   | No file  | `bef9b6750e69`  |
| 3037   | No file  | `bef9b6750e69`  |
| 3030   | No file  | `bef9b6750e69`  |
| 3021   | No file  | `bef9b6750e69`  |
| 3012   | No file  | `bef9b6750e69`  |
| 3002   | No file  | `bef9b6750e69`  |
| 2995   | No file  | `bef9b6750e69`  |
| 2987   | No file  | `bef9b6750e69`  |
| 2978   | No file  | `bef9b6750e69`  |
| 2970   | No file  | `bef9b6750e69`  |
| 2959   | No file  | `bef9b6750e69`  |
| 2951   | No file  | `bef9b6750e69`  |
| 2942   | No file  | `bef9b6750e69`  |
| 2935   | No file  | `bef9b6750e69`  |
| 2932   | No file  | `bef9b6750e69`  |
| 2923   | No file  | `bef9b6750e69`  |
| 2919   | Layout 5 | `bef9b6750e69`  |
| 2907   | Layout 5 | `bef9b6750e69`  |
| 2900   | Layout 5 | `bef9b6750e69`  |
| 2891   | Layout 5 | `bef9b6750e69`  |
| 2882   | Layout 5 | `bef9b6750e69`  |
| 2872   | Layout 5 | `bef9b6750e69`  |
| 2863   | Layout 5 | `bef9b6750e69`  |
| 2855   | Layout 5 | `bef9b6750e69`  |
| 2849   | Layout 5 | `bef9b6750e69`  |
| 2844   | Layout 5 | `bef9b6750e69`  |
| 2834   | Layout 5 | `bef9b6750e69`  |
| 2825   | Layout 5 | `bef9b6750e69`  |
| 2819   | Layout 5 | `bef9b6750e69`  |
| 2811   | Layout 5 | `bef9b6750e69`  |
| 2803   | Layout 5 | `bef9b6750e69`  |
| 2794   | Layout 5 | `bef9b6750e69`  |
| 2783   | Layout 5 | `bef9b6750e69`  |
| 2774   | Layout 5 | `bef9b6750e69`  |
| 2765   | Layout 5 | `bef9b6750e69`  |
| 2756   | Layout 5 | `bef9b6750e69`  |
| 2750   | Layout 5 | `bef9b6750e69`  |
| 2743   | Layout 5 | `bef9b6750e69`  |
| 2736   | Layout 5 | `bef9b6750e69`  |
| 2726   | Layout 5 | `bef9b6750e69`  |
| 2717   | Layout 5 | `bef9b6750e69`  |
| 2709   | Layout 5 | `bef9b6750e69`  |
| 2703   | Layout 5 | `bef9b6750e69`  |
| 2695   | Layout 5 | `bef9b6750e69`  |
| 2684   | Layout 5 | `bef9b6750e69`  |
| 2672   | Layout 5 | `bef9b6750e69`  |
| 2665   | Layout 5 | `bef9b6750e69`  |
| 2657   | Layout 5 | `bef9b6750e69`  |
| 2649   | Layout 5 | `bef9b6750e69`  |
| 2644   | Layout 5 | `bef9b6750e69`  |
| 2637   | Layout 5 | `bef9b6750e69`  |
| 2629   | Layout 5 | `bef9b6750e69`  |
| 2619   | Layout 5 | `bef9b6750e69`  |
| 2612   | Layout 5 | `bef9b6750e69`  |
| 2606   | Layout 5 | `bef9b6750e69`  |
| 2602   | Layout 5 | `bef9b6750e69`  |
| 2601   | Layout 5 | `bef9b6750e69`  |
| 2592   | Layout 5 | `bef9b6750e69`  |
| 2583   | Layout 5 | `bef9b6750e69`  |
| 2575   | Layout 5 | `bef9b6750e69`  |
| 2567   | Layout 5 | `bef9b6750e69`  |
| 2560   | Layout 5 | `bef9b6750e69`  |
| 2553   | Layout 5 | `bef9b6750e69`  |
| 2545   | Layout 5 | `bef9b6750e69`  |
| 2538   | Layout 5 | `bef9b6750e69`  |
| 2529   | Layout 5 | `bef9b6750e69`  |
| 2519   | Layout 5 | `bef9b6750e69`  |
| 2513   | Layout 5 | `bef9b6750e69`  |
| 2510   | Layout 5 | `bef9b6750e69`  |
| 2507   | Layout 5 | `bef9b6750e69`  |
| 2503   | Layout 5 | `bef9b6750e69`  |
| 2498   | Layout 5 | `bef9b6750e69`  |
| 2492   | Layout 5 | `bef9b6750e69`  |
| 2487   | Layout 5 | `bef9b6750e69`  |
| 2480   | Layout 5 | `bef9b6750e69`  |
| 2474   | Layout 5 | `bef9b6750e69`  |
| 2468   | Layout 5 | `bef9b6750e69`  |
| 2460   | Layout 5 | `bef9b6750e69`  |
| 2453   | Layout 5 | `bef9b6750e69`  |
| 2444   | Layout 5 | `bef9b6750e69`  |
| 2438   | Layout 5 | `bef9b6750e69`  |
| 2434   | Layout 5 | `bef9b6750e69`  |
| 2429   | Layout 5 | `bef9b6750e69`  |
| 2421   | Layout 5 | `bef9b6750e69`  |
| 2414   | Layout 5 | `bef9b6750e69`  |
| 2407   | Layout 5 | `bef9b6750e69`  |
| 2401   | Layout 5 | `bef9b6750e69`  |
| 2397   | Layout 5 | `bef9b6750e69`  |
| 2393   | Layout 5 | `bef9b6750e69`  |
| 2384   | Layout 5 | `bef9b6750e69`  |
| 2378   | Layout 5 | `bef9b6750e69`  |
| 2372   | Layout 5 | `bef9b6750e69`  |
| 2358   | Layout 5 | `bef9b6750e69`  |
| 2352   | Layout 5 | `bef9b6750e69`  |
| 2347   | Layout 5 | `bef9b6750e69`  |
| 2343   | Layout 5 | `bef9b6750e69`  |
| 2335   | Layout 5 | `bef9b6750e69`  |
| 2327   | Layout 5 | `bef9b6750e69`  |
| 2324   | Layout 5 | `bef9b6750e69`  |
| 2319   | Layout 5 | `bef9b6750e69`  |
| 2313   | Layout 5 | `bef9b6750e69`  |
| 2308   | Layout 5 | `bef9b6750e69`  |
| 2302   | Layout 5 | `bef9b6750e69`  |
| 2295   | Layout 5 | `bef9b6750e69`  |
| 2290   | Layout 5 | `bef9b6750e69`  |
| 2284   | Layout 5 | `bef9b6750e69`  |
| 2276   | Layout 5 | `bef9b6750e69`  |
| 2269   | Layout 5 | `bef9b6750e69`  |
| 2259   | Layout 5 | `bef9b6750e69`  |
| 2250   | Layout 5 | `bef9b6750e69`  |
| 2243   | Layout 5 | `bef9b6750e69`  |
| 2235   | Layout 5 | `bef9b6750e69`  |
| 2229   | Layout 5 | `bef9b6750e69`  |
| 2224   | Layout 5 | `bef9b6750e69`  |
| 2218   | Layout 5 | `bef9b6750e69`  |
| 2215   | Layout 5 | `bef9b6750e69`  |
| 2207   | Layout 5 | `bef9b6750e69`  |
| 2203   | Layout 5 | `bef9b6750e69`  |
| 2196   | Layout 5 | `bef9b6750e69`  |
| 2192   | Layout 5 | `bef9b6750e69`  |
| 2189   | Layout 5 | `bef9b6750e69`  |
| 2183   | Layout 5 | `bef9b6750e69`  |
| 2179   | Layout 5 | `bef9b6750e69`  |
| 2171   | Layout 5 | `bef9b6750e69`  |
| 2163   | Layout 5 | `bef9b6750e69`  |
| 2156   | Layout 5 | `bef9b6750e69`  |
| 2151   | Layout 5 | `bef9b6750e69`  |
| 2147   | Layout 5 | `bef9b6750e69`  |
| 2142   | Layout 5 | `bef9b6750e69`  |
| 2138   | Layout 5 | `bef9b6750e69`  |
| 2134   | Layout 5 | `bef9b6750e69`  |
| 2130   | Layout 5 | `bef9b6750e69`  |
| 2122   | Layout 5 | `bef9b6750e69`  |
| 2107   | Layout 5 | `bef9b6750e69`  |
| 2098   | Layout 5 | `bef9b6750e69`  |
| 2089   | Layout 5 | `bef9b6750e69`  |
| 2081   | Layout 5 | `bef9b6750e69`  |
| 2073   | Layout 5 | `bef9b6750e69`  |
| 2067   | Layout 5 | `bef9b6750e69`  |
| 2063   | Layout 5 | `bef9b6750e69`  |
| 2059   | Layout 5 | `bef9b6750e69`  |
| 2052   | Layout 5 | `bef9b6750e69`  |
| 2044   | Layout 5 | `bef9b6750e69`  |
| 2039   | Layout 5 | `bef9b6750e69`  |
| 2032   | Layout 5 | `bef9b6750e69`  |
| 2025   | Layout 5 | `bef9b6750e69`  |
| 2011   | Layout 5 | `bef9b6750e69`  |
| 2005   | Layout 5 | `bef9b6750e69`  |
| 2000   | Layout 5 | `bef9b6750e69`  |
| 1996   | Layout 5 | `bef9b6750e69`  |
| 1991   | Layout 5 | `bef9b6750e69`  |
| 1985   | Layout 5 | `bef9b6750e69`  |
| 1980   | Layout 5 | `bef9b6750e69`  |
| 1969   | Layout 5 | `bef9b6750e69`  |
| 1964   | Layout 5 | `bef9b6750e69`  |
| 1958   | Layout 5 | `bef9b6750e69`  |
| 1950   | Layout 5 | `bef9b6750e69`  |
| 1945   | Layout 5 | `bef9b6750e69`  |
| 1937   | Layout 5 | `bef9b6750e69`  |
| 1933   | Layout 5 | `bef9b6750e69`  |
| 1927   | Layout 5 | `bef9b6750e69`  |
| 1921   | Layout 5 | `bef9b6750e69`  |
| 1914   | Layout 5 | `bef9b6750e69`  |
| 1908   | Layout 5 | `bef9b6750e69`  |
| 1897   | Layout 5 | `bef9b6750e69`  |
| 1892   | Layout 5 | `bef9b6750e69`  |
| 1886   | Layout 5 | `bef9b6750e69`  |
| 1881   | Layout 5 | `bef9b6750e69`  |
| 1871   | Layout 5 | `bef9b6750e69`  |
| 1866   | Layout 5 | `bef9b6750e69`  |
| 1862   | Layout 5 | `bef9b6750e69`  |
| 1854   | Layout 5 | `bef9b6750e69`  |
| 1846   | Layout 5 | `bef9b6750e69`  |
| 1838   | Layout 5 | `bef9b6750e69`  |
| 1832   | Layout 5 | `bef9b6750e69`  |
| 1826   | Layout 5 | `bef9b6750e69`  |
| 1822   | Layout 5 | `bef9b6750e69`  |
| 1818   | Layout 5 | `bef9b6750e69`  |
| 1804   | Layout 5 | `bef9b6750e69`  |
| 1794   | Layout 5 | `bef9b6750e69`  |
| 1790   | Layout 5 | `bef9b6750e69`  |
| 1784   | Layout 5 | `bef9b6750e69`  |
| 1774   | Layout 5 | `bef9b6750e69`  |
| 1771   | Layout 5 | `bef9b6750e69`  |
| 1762   | Layout 5 | `bef9b6750e69`  |
| 1759   | Layout 5 | `bef9b6750e69`  |
| 1754   | Layout 5 | `bef9b6750e69`  |
| 1749   | Layout 5 | `bef9b6750e69`  |
| 1743   | Layout 5 | `bef9b6750e69`  |
| 1737   | Layout 5 | `bef9b6750e69`  |
| 1731   | Layout 5 | `bef9b6750e69`  |
| 1725   | Layout 5 | `bef9b6750e69`  |
| 1717   | Layout 5 | `bef9b6750e69`  |
| 1710   | Layout 5 | `bef9b6750e69`  |
| 1704   | Layout 5 | `bef9b6750e69`  |
| 1698   | Layout 5 | `bef9b6750e69`  |
| 1690   | Layout 5 | `bef9b6750e69`  |
| 1685   | Layout 5 | `bef9b6750e69`  |
| 1680   | Layout 5 | `bef9b6750e69`  |
| 1674   | Layout 5 | `bef9b6750e69`  |
| 1668   | Layout 5 | `bef9b6750e69`  |
| 1659   | Layout 5 | `bef9b6750e69`  |
| 1649   | Layout 5 | `bef9b6750e69`  |
| 1642   | Layout 5 | `bef9b6750e69`  |
| 1636   | Layout 5 | `bef9b6750e69`  |
| 1628   | Layout 5 | `bef9b6750e69`  |
| 1622   | Layout 5 | `bef9b6750e69`  |
| 1614   | Layout 5 | `bef9b6750e69`  |
| 1608   | Layout 5 | `bef9b6750e69`  |
| 1602   | Layout 5 | `bef9b6750e69`  |
| 1598   | Layout 5 | `bef9b6750e69`  |
| 1594   | Layout 5 | `bef9b6750e69`  |
| 1590   | Layout 5 | `bef9b6750e69`  |
| 1587   | Layout 5 | `bef9b6750e69`  |
| 1584   | Layout 5 | `bef9b6750e69`  |
| 1579   | Layout 5 | `bef9b6750e69`  |
| 1572   | Layout 5 | `bef9b6750e69`  |
| 1565   | Layout 5 | `bef9b6750e69`  |
| 1559   | Layout 5 | `bef9b6750e69`  |
| 1554   | Layout 5 | `bef9b6750e69`  |
| 1547   | Layout 5 | `bef9b6750e69`  |
| 1537   | Layout 5 | `bef9b6750e69`  |
| 1529   | Layout 5 | `bef9b6750e69`  |
| 1524   | Layout 5 | `bef9b6750e69`  |
| 1519   | Layout 5 | `bef9b6750e69`  |
| 1509   | Layout 5 | `bef9b6750e69`  |
| 1506   | Layout 5 | `bef9b6750e69`  |
| 1504   | Layout 5 | `bef9b6750e69`  |
| 1500   | Layout 5 | `bef9b6750e69`  |
| 1493   | Layout 5 | `bef9b6750e69`  |
| 1489   | Layout 5 | `bef9b6750e69`  |
| 1485   | Layout 5 | `bef9b6750e69`  |
| 1481   | Layout 5 | `bef9b6750e69`  |
| 1474   | Layout 5 | `bef9b6750e69`  |
| 1466   | Layout 5 | `bef9b6750e69`  |
| 1462   | Layout 5 | `bef9b6750e69`  |
| 1459   | Layout 5 | `bef9b6750e69`  |
| 1453   | Layout 5 | `bef9b6750e69`  |
| 1450   | Layout 5 | `bef9b6750e69`  |
| 1445   | Layout 5 | `bef9b6750e69`  |
| 1439   | Layout 5 | `bef9b6750e69`  |
| 1433   | Layout 5 | `bef9b6750e69`  |
| 1430   | Layout 5 | `bef9b6750e69`  |
| 1426   | Layout 5 | `bef9b6750e69`  |
| 1421   | Layout 5 | `bef9b6750e69`  |
| 1417   | Layout 5 | `bef9b6750e69`  |
| 1416   | Layout 5 | `bef9b6750e69`  |
| 1409   | Layout 5 | `bef9b6750e69`  |
| 1405   | Layout 5 | `bef9b6750e69`  |
| 1401   | Layout 5 | `bef9b6750e69`  |
| 1396   | Layout 5 | `bef9b6750e69`  |
| 1391   | Layout 5 | `bef9b6750e69`  |
| 1390   | Layout 5 | `bef9b6750e69`  |
| 1386   | Layout 5 | `bef9b6750e69`  |
| 1381   | Layout 5 | `bef9b6750e69`  |
| 1379   | Layout 5 | `bef9b6750e69`  |
| 1372   | Layout 5 | `bef9b6750e69`  |
| 1366   | Layout 5 | `bef9b6750e69`  |
| 1364   | Layout 5 | `bef9b6750e69`  |
| 1363   | Layout 5 | `bef9b6750e69`  |
| 1360   | Layout 5 | `bef9b6750e69`  |
| 1358   | Layout 5 | `bef9b6750e69`  |
| 1355   | Layout 5 | `bef9b6750e69`  |
| 1351   | Layout 5 | `bef9b6750e69`  |
| 1348   | Layout 5 | `bef9b6750e69`  |
| 1346   | Layout 4 | `bef9b6750e69`  |
| 1341   | Layout 4 | `bef9b6750e69`  |
| 1340   | Layout 4 | `bef9b6750e69`  |
| 1338   | Layout 4 | `bef9b6750e69`  |
| 1335   | Layout 4 | `bef9b6750e69`  |
| 1333   | Layout 4 | `bef9b6750e69`  |
| 1329   | Layout 3 | `bef9b6750e69`  |
| 1327   | Layout 3 | `bef9b6750e69`  |
| 1324   | Layout 3 | `bef9b6750e69`  |
| 1321   | Layout 3 | `bef9b6750e69`  |
| 1319   | Layout 3 | `bef9b6750e69`  |
| 1318   | Layout 3 | `bef9b6750e69`  |
| 1316   | Layout 2 | `bef9b6750e69`  |
| 1313   | Layout 2 | `bef9b6750e69`  |
| 1311   | Layout 2 | `bef9b6750e69`  |
| 1309   | Layout 1 | `bef9b6750e69`  |
| 1304   | Layout 1 | `bef9b6750e69`  |
| 1292   | No file  | `bef9b6750e69`  |
| 1286   | No file  | `bef9b6750e69`  |
| 1280   | No file  | `bef9b6750e69`  |
| 1276   | No file  | `bef9b6750e69`  |
| 1267   | No file  | `bef9b6750e69`  |
| 1261   | No file  | `bef9b6750e69`  |
| 1256   | No file  | `bef9b6750e69`  |
| 1250   | No file  | `bef9b6750e69`  |
| 1246   | No file  | `bef9b6750e69`  |
| 1239   | No file  | `bef9b6750e69`  |
| 1230   | No file  | `bef9b6750e69`  |
| 1226   | No file  | `bef9b6750e69`  |
| 1220   | No file  | `bef9b6750e69`  |
| 1217   | No file  | `bef9b6750e69`  |
| 1211   | No file  | `bef9b6750e69`  |
| 1210   | No file  | `bef9b6750e69`  |
| 1208   | No file  | `bef9b6750e69`  |
| 1203   | No file  | `bef9b6750e69`  |
| 1197   | No file  | `bef9b6750e69`  |
| 1194   | No file  | `bef9b6750e69`  |
| 1192   | No file  | `bef9b6750e69`  |
| 1187   | No file  | `bef9b6750e69`  |
| 1183   | No file  | `bef9b6750e69`  |
| 1177   | No file  | `bef9b6750e69`  |
| 1173   | No file  | `bef9b6750e69`  |
| 1167   | No file  | `bef9b6750e69`  |
| 1164   | No file  | `bef9b6750e69`  |
| 1156   | No file  | `bef9b6750e69`  |
| 1149   | No file  | `bef9b6750e69`  |
| 1144   | No file  | `bef9b6750e69`  |
| 1137   | No file  | `bef9b6750e69`  |
| 1132   | No file  | `bef9b6750e69`  |
| 1127   | No file  | `bef9b6750e69`  |
| 1122   | No file  | `bef9b6750e69`  |
| 1118   | No file  | `bef9b6750e69`  |
| 1114   | No file  | `bef9b6750e69`  |
| 1109   | No file  | `bef9b6750e69`  |
| 1102   | No file  | `bef9b6750e69`  |
| 1096   | No file  | `bef9b6750e69`  |
| 1088   | No file  | `bef9b6750e69`  |
| 1081   | No file  | `bef9b6750e69`  |
| 1076   | No file  | `bef9b6750e69`  |
| 1069   | No file  | `bef9b6750e69`  |
| 1064   | No file  | `bef9b6750e69`  |
| 1058   | No file  | `bef9b6750e69`  |
| 1051   | No file  | `bef9b6750e69`  |
| 1044   | No file  | `bef9b6750e69`  |
| 1036   | No file  | `bef9b6750e69`  |
| 1026   | No file  | `bef9b6750e69`  |
| 1016   | No file  | `bef9b6750e69`  |
| 1009   | No file  | `bef9b6750e69`  |
| 1005   | No file  | `bef9b6750e69`  |
| 1000   | No file  | `bef9b6750e69`  |
| 998    | No file  | `bef9b6750e69`  |
| 990    | No file  | `bef9b6750e69`  |
| 979    | No file  | `bef9b6750e69`  |
| 972    | No file  | `bef9b6750e69`  |
| 963    | No file  | `bef9b6750e69`  |
| 955    | No file  | `bef9b6750e69`  |
| 946    | No file  | `bef9b6750e69`  |
| 938    | No file  | `bef9b6750e69`  |
| 927    | No file  | `bef9b6750e69`  |
| 911    | No file  | `bef9b6750e69`  |
| 904    | No file  | `bef9b6750e69`  |
| 899    | No file  | `bef9b6750e69`  |
| 894    | No file  | `bef9b6750e69`  |
| 885    | No file  | `bef9b6750e69`  |
| 879    | No file  | `bef9b6750e69`  |
| 872    | No file  | `bef9b6750e69`  |
| 864    | No file  | `bef9b6750e69`  |
| 855    | No file  | `bef9b6750e69`  |
| 853    | No file  | `bef9b6750e69`  |
| 845    | No file  | `bef9b6750e69`  |
| 837    | No file  | `bef9b6750e69`  |
| 829    | No file  | `bef9b6750e69`  |
| 822    | No file  | `bef9b6750e69`  |
| 814    | No file  | `bef9b6750e69`  |
| 805    | No file  | `bef9b6750e69`  |
| 794    | No file  | `bef9b6750e69`  |
| 787    | No file  | `bef9b6750e69`  |
| 780    | No file  | `bef9b6750e69`  |
| 771    | No file  | `bef9b6750e69`  |
| 760    | No file  | `bef9b6750e69`  |
| 748    | No file  | `bef9b6750e69`  |
| 741    | No file  | `bef9b6750e69`  |
| 736    | No file  | `bef9b6750e69`  |
| 731    | No file  | `bef9b6750e69`  |
| 723    | No file  | `bef9b6750e69`  |
| 711    | No file  | `bef9b6750e69`  |
| 707    | No file  | `bef9b6750e69`  |
| 697    | No file  | `bef9b6750e69`  |
| 689    | No file  | `bef9b6750e69`  |
| 683    | No file  | `bef9b6750e69`  |
| 678    | No file  | `bef9b6750e69`  |
| 670    | No file  | `bef9b6750e69`  |
| 661    | No file  | `bef9b6750e69`  |
| 656    | No file  | `bef9b6750e69`  |
| 652    | No file  | `bef9b6750e69`  |
| 643    | No file  | `bef9b6750e69`  |
| 637    | No file  | `bef9b6750e69`  |
| 630    | No file  | `bef9b6750e69`  |
| 627    | No file  | `bef9b6750e69`  |
| 621    | No file  | `bef9b6750e69`  |
| 617    | No file  | `bef9b6750e69`  |
| 615    | No file  | `bef9b6750e69`  |
| 606    | No file  | `bef9b6750e69`  |
| 599    | No file  | `bef9b6750e69`  |
| 592    | No file  | `bef9b6750e69`  |
| 586    | No file  | `bef9b6750e69`  |
| 577    | No file  | `bef9b6750e69`  |
| 569    | No file  | `bef9b6750e69`  |
| 561    | No file  | `bef9b6750e69`  |
| 554    | No file  | `bef9b6750e69`  |
| 542    | No file  | `bef9b6750e69`  |
| 532    | No file  | `bef9b6750e69`  |
| 531    | No file  | `bef9b6750e69`  |
| 526    | No file  | `bef9b6750e69`  |
| 521    | No file  | `bef9b6750e69`  |
| 517    | No file  | `bef9b6750e69`  |
| 510    | No file  | `bef9b6750e69`  |
| 508    | No file  | `bef9b6750e69`  |
| 504    | No file  | `bef9b6750e69`  |
| 497    | No file  | `bef9b6750e69`  |
| 491    | No file  | `bef9b6750e69`  |
| 485    | No file  | `bef9b6750e69`  |
| 478    | No file  | `bef9b6750e69`  |
| 472    | No file  | `bef9b6750e69`  |
| 466    | No file  | `bef9b6750e69`  |
| 457    | No file  | `bef9b6750e69`  |
| 452    | No file  | `bef9b6750e69`  |
| 449    | No file  | `bef9b6750e69`  |
| 435    | No file  | `bef9b6750e69`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 5

### File Layout

| Offset              | Type              | Field        | Notes                                                                    |
| ------------------- | ----------------- | ------------ | ------------------------------------------------------------------------ |
| `+0x00`             | char[4]           | magic        | ASCII `PABR`                                                             |
| `+0x04`             | u32               | solo_count   | Number of `solo_levels`: `3`                                             |
| `+0x08`             | Level[solo_count] | solo_levels  | See Level                                                                |
| `solo_levels+0x00`  | u32               | duo_count    | Number of `duo_levels`: `3`                                              |
| `solo_levels+0x04`  | Level[duo_count]  | duo_levels   | The `AddRankPointRateDuo`, `EnterRatioDuo` and `MinUserCountDuo` columns |
| `duo_levels+0x00`   | String Table      | string_table | See String Table                                                         |
| `string_table+0x00` | u32               | table_start  | Offset of the string table, where `duo_levels` ends                      |
| `string_table+0x04` | u32               | zero         | Always `0`                                                               |

### Level (13 bytes)

| Offset  | Type | Field               | Notes                                                              |
| ------- | ---- | ------------------- | ------------------------------------------------------------------ |
| `+0x00` | u8   | session_level       | `SessionLevel`: `1` to `3`                                         |
| `+0x01` | u32  | add_rank_point_rate | `AddRankPointRate`: `0`, `100000` and `200000`, `1,000,000` = 100% |
| `+0x05` | u32  | enter_ratio         | `EnterRatio`: `4`, `4` and `2`                                     |
| `+0x09` | u32  | min_user_count      | `MinUserCount`: `0`, `300` and `500`                               |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 4

No duo list. The Level is the one of Layout 5.

### File Layout

| Offset              | Type              | Field        | Notes                                                |
| ------------------- | ----------------- | ------------ | ---------------------------------------------------- |
| `+0x00`             | char[4]           | magic        | ASCII `PABR`                                         |
| `+0x04`             | u32               | solo_count   | Number of `solo_levels`: `3`                         |
| `+0x08`             | Level[solo_count] | solo_levels  | See Level                                            |
| `solo_levels+0x00`  | String Table      | string_table | See String Table                                     |
| `string_table+0x00` | u32               | table_start  | Offset of the string table, where `solo_levels` ends |
| `string_table+0x04` | u32               | zero         | Always `0`                                           |

## Layout 3

The level is a u32, and the row stores an enter rate.

### Level (12 bytes)

| Offset  | Type | Field               | Notes                                                            |
| ------- | ---- | ------------------- | ---------------------------------------------------------------- |
| `+0x00` | u32  | session_level       | `1` to `3`                                                       |
| `+0x04` | u32  | add_rank_point_rate | `0`, `100000` and `200000`                                       |
| `+0x08` | u32  | enter_rate          | `EnterRate`: `400000`, `300000` and `300000`, `1,000,000` = 100% |

## Layout 2

A counted list of rates in place of the enter rate.

### Level (variable: 12 bytes + rates)

| Offset  | Type            | Field               | Notes                      |
| ------- | --------------- | ------------------- | -------------------------- |
| `+0x00` | u32             | session_level       | `1` to `3`                 |
| `+0x04` | u32             | add_rank_point_rate | `0`, `100000` and `200000` |
| `+0x08` | u32             | rate_count          | `7` on every row           |
| `+0x0C` | u32[rate_count] | unknown_rates       | See Open Questions         |

## Layout 1

### Level (8 bytes)

| Offset  | Type | Field               | Notes                      |
| ------- | ---- | ------------------- | -------------------------- |
| `+0x00` | u32  | session_level       | `1` to `3`                 |
| `+0x04` | u32  | add_rank_point_rate | `0`, `100000` and `200000` |

## Field Names

The names are the columns of the `SA_SessionLevelOption_Table` sheet of the
version 1784 server datasheets. Both lists of the client 1784 file equal
their columns on all 3 rows. The sheet's `EnterRate` is not in that file,
and it equals the third value of the Layout 3 rows (client 1329).

## Notes

- On client 1784 the solo and duo lists hold the same values.
- The handler (`_bss/sessionleveloption/`) shows one row per session level
  with the solo and duo values side by side, as the sheet does.

## Open Questions

### Rates of Layout 2

On clients 1311 to 1316 each level holds seven rates. For every one of the
seven positions the rates of the three levels add up to `1,000,000`, so a
position is one kind of player and its rates are the chances of the three
levels:

| Position | Level 1   | Level 2 | Level 3   |
| -------- | --------- | ------- | --------- |
| 0        | `0`       | `0`     | `1000000` |
| 1        | `1000000` | `0`     | `0`       |
| 2        | `1000000` | `0`     | `0`       |
| 3        | `500000`  | `500000` | `0`      |
| 4        | `0`       | `660000` | `340000` |
| 5        | `0`       | `340000` | `660000` |
| 6        | `0`       | `0`     | `1000000` |

What the seven positions are is unknown. Shadow Arena has seven tier icons
on client 1784 ([`battletier.dbss`](../dbss/battletier_dbss.md)).
