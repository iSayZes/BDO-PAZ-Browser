# `autochessbuff.dbss` Format

## Purpose

The team effects of the auto chess minigame of Crios and Papus: three
characters that meet a condition give the team a skill. The file has 3 rows
on every client from 1363. Clients 1286 to 1360 ship it empty, and it is
gone from client 2567.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records      | Row bytes                  |
| ------ | -------------- | -------------------------- | ----- | ------------ | -------------------------- |
| 1      | 1286 and later | `autochessbuff.dbss`       | 470   | 3 Row        | 126 to 208, 155 on average |
| 1      | 1286 and later | `autochessbuffoffset.dbss` | 40    | 3 Offset Row | 12                         |

| Layout | File                       | Known          | Unknown    |
| ------ | -------------------------- | -------------- | ---------- |
| 1      | `autochessbuff.dbss`       | 470 B (100.0%) | 0 B (0.0%) |
| 1      | `autochessbuffoffset.dbss` | 40 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `af9e5788ead6`  |
| 3561   | No file  | `af9e5788ead6`  |
| 3537   | No file  | `af9e5788ead6`  |
| 3483   | No file  | `af9e5788ead6`  |
| 3482   | No file  | `af9e5788ead6`  |
| 3474   | No file  | `af9e5788ead6`  |
| 3473   | No file  | `af9e5788ead6`  |
| 3464   | No file  | `af9e5788ead6`  |
| 3458   | No file  | `af9e5788ead6`  |
| 3454   | No file  | `af9e5788ead6`  |
| 3444   | No file  | `af9e5788ead6`  |
| 3435   | No file  | `af9e5788ead6`  |
| 3426   | No file  | `af9e5788ead6`  |
| 3418   | No file  | `af9e5788ead6`  |
| 3412   | No file  | `af9e5788ead6`  |
| 3402   | No file  | `af9e5788ead6`  |
| 3396   | No file  | `af9e5788ead6`  |
| 3387   | No file  | `af9e5788ead6`  |
| 3381   | No file  | `af9e5788ead6`  |
| 3373   | No file  | `af9e5788ead6`  |
| 3364   | No file  | `af9e5788ead6`  |
| 3356   | No file  | `af9e5788ead6`  |
| 3349   | No file  | `af9e5788ead6`  |
| 3342   | No file  | `af9e5788ead6`  |
| 3335   | No file  | `af9e5788ead6`  |
| 3326   | No file  | `af9e5788ead6`  |
| 3321   | No file  | `af9e5788ead6`  |
| 3314   | No file  | `af9e5788ead6`  |
| 3303   | No file  | `af9e5788ead6`  |
| 3302   | No file  | `af9e5788ead6`  |
| 3293   | No file  | `af9e5788ead6`  |
| 3283   | No file  | `af9e5788ead6`  |
| 3275   | No file  | `af9e5788ead6`  |
| 3267   | No file  | `af9e5788ead6`  |
| 3258   | No file  | `af9e5788ead6`  |
| 3251   | No file  | `af9e5788ead6`  |
| 3242   | No file  | `af9e5788ead6`  |
| 3235   | No file  | `af9e5788ead6`  |
| 3229   | No file  | `af9e5788ead6`  |
| 3212   | No file  | `af9e5788ead6`  |
| 3203   | No file  | `af9e5788ead6`  |
| 3193   | No file  | `af9e5788ead6`  |
| 3186   | No file  | `af9e5788ead6`  |
| 3177   | No file  | `af9e5788ead6`  |
| 3169   | No file  | `af9e5788ead6`  |
| 3158   | No file  | `af9e5788ead6`  |
| 3151   | No file  | `af9e5788ead6`  |
| 3144   | No file  | `af9e5788ead6`  |
| 3133   | No file  | `af9e5788ead6`  |
| 3125   | No file  | `af9e5788ead6`  |
| 3118   | No file  | `af9e5788ead6`  |
| 3111   | No file  | `af9e5788ead6`  |
| 3103   | No file  | `af9e5788ead6`  |
| 3095   | No file  | `af9e5788ead6`  |
| 3086   | No file  | `af9e5788ead6`  |
| 3072   | No file  | `af9e5788ead6`  |
| 3062   | No file  | `af9e5788ead6`  |
| 3052   | No file  | `af9e5788ead6`  |
| 3045   | No file  | `af9e5788ead6`  |
| 3037   | No file  | `af9e5788ead6`  |
| 3030   | No file  | `af9e5788ead6`  |
| 3021   | No file  | `af9e5788ead6`  |
| 3012   | No file  | `af9e5788ead6`  |
| 3002   | No file  | `af9e5788ead6`  |
| 2995   | No file  | `af9e5788ead6`  |
| 2987   | No file  | `af9e5788ead6`  |
| 2978   | No file  | `af9e5788ead6`  |
| 2970   | No file  | `af9e5788ead6`  |
| 2959   | No file  | `af9e5788ead6`  |
| 2951   | No file  | `af9e5788ead6`  |
| 2942   | No file  | `af9e5788ead6`  |
| 2935   | No file  | `af9e5788ead6`  |
| 2932   | No file  | `af9e5788ead6`  |
| 2923   | No file  | `af9e5788ead6`  |
| 2919   | No file  | `af9e5788ead6`  |
| 2907   | No file  | `af9e5788ead6`  |
| 2900   | No file  | `af9e5788ead6`  |
| 2891   | No file  | `af9e5788ead6`  |
| 2882   | No file  | `af9e5788ead6`  |
| 2872   | No file  | `af9e5788ead6`  |
| 2863   | No file  | `af9e5788ead6`  |
| 2855   | No file  | `af9e5788ead6`  |
| 2849   | No file  | `af9e5788ead6`  |
| 2844   | No file  | `af9e5788ead6`  |
| 2834   | No file  | `af9e5788ead6`  |
| 2825   | No file  | `af9e5788ead6`  |
| 2819   | No file  | `af9e5788ead6`  |
| 2811   | No file  | `af9e5788ead6`  |
| 2803   | No file  | `af9e5788ead6`  |
| 2794   | No file  | `af9e5788ead6`  |
| 2783   | No file  | `af9e5788ead6`  |
| 2774   | No file  | `af9e5788ead6`  |
| 2765   | No file  | `af9e5788ead6`  |
| 2756   | No file  | `af9e5788ead6`  |
| 2750   | No file  | `af9e5788ead6`  |
| 2743   | No file  | `af9e5788ead6`  |
| 2736   | No file  | `af9e5788ead6`  |
| 2726   | No file  | `af9e5788ead6`  |
| 2717   | No file  | `af9e5788ead6`  |
| 2709   | No file  | `af9e5788ead6`  |
| 2703   | No file  | `af9e5788ead6`  |
| 2695   | No file  | `af9e5788ead6`  |
| 2684   | No file  | `af9e5788ead6`  |
| 2672   | No file  | `af9e5788ead6`  |
| 2665   | No file  | `af9e5788ead6`  |
| 2657   | No file  | `af9e5788ead6`  |
| 2649   | No file  | `af9e5788ead6`  |
| 2644   | No file  | `af9e5788ead6`  |
| 2637   | No file  | `af9e5788ead6`  |
| 2629   | No file  | `af9e5788ead6`  |
| 2619   | No file  | `af9e5788ead6`  |
| 2612   | No file  | `af9e5788ead6`  |
| 2606   | No file  | `af9e5788ead6`  |
| 2602   | No file  | `af9e5788ead6`  |
| 2601   | No file  | `af9e5788ead6`  |
| 2592   | No file  | `af9e5788ead6`  |
| 2583   | No file  | `af9e5788ead6`  |
| 2575   | No file  | `af9e5788ead6`  |
| 2567   | No file  | `af9e5788ead6`  |
| 2560   | Layout 1 | `af9e5788ead6`  |
| 2553   | Layout 1 | `af9e5788ead6`  |
| 2545   | Layout 1 | `af9e5788ead6`  |
| 2538   | Layout 1 | `af9e5788ead6`  |
| 2529   | Layout 1 | `af9e5788ead6`  |
| 2519   | Layout 1 | `af9e5788ead6`  |
| 2513   | Layout 1 | `af9e5788ead6`  |
| 2510   | Layout 1 | `af9e5788ead6`  |
| 2507   | Layout 1 | `af9e5788ead6`  |
| 2503   | Layout 1 | `af9e5788ead6`  |
| 2498   | Layout 1 | `af9e5788ead6`  |
| 2492   | Layout 1 | `af9e5788ead6`  |
| 2487   | Layout 1 | `af9e5788ead6`  |
| 2480   | Layout 1 | `af9e5788ead6`  |
| 2474   | Layout 1 | `af9e5788ead6`  |
| 2468   | Layout 1 | `af9e5788ead6`  |
| 2460   | Layout 1 | `af9e5788ead6`  |
| 2453   | Layout 1 | `af9e5788ead6`  |
| 2444   | Layout 1 | `af9e5788ead6`  |
| 2438   | Layout 1 | `af9e5788ead6`  |
| 2434   | Layout 1 | `af9e5788ead6`  |
| 2429   | Layout 1 | `af9e5788ead6`  |
| 2421   | Layout 1 | `af9e5788ead6`  |
| 2414   | Layout 1 | `af9e5788ead6`  |
| 2407   | Layout 1 | `af9e5788ead6`  |
| 2401   | Layout 1 | `af9e5788ead6`  |
| 2397   | Layout 1 | `af9e5788ead6`  |
| 2393   | Layout 1 | `af9e5788ead6`  |
| 2384   | Layout 1 | `af9e5788ead6`  |
| 2378   | Layout 1 | `af9e5788ead6`  |
| 2372   | Layout 1 | `af9e5788ead6`  |
| 2358   | Layout 1 | `af9e5788ead6`  |
| 2352   | Layout 1 | `af9e5788ead6`  |
| 2347   | Layout 1 | `af9e5788ead6`  |
| 2343   | Layout 1 | `af9e5788ead6`  |
| 2335   | Layout 1 | `af9e5788ead6`  |
| 2327   | Layout 1 | `af9e5788ead6`  |
| 2324   | Layout 1 | `af9e5788ead6`  |
| 2319   | Layout 1 | `af9e5788ead6`  |
| 2313   | Layout 1 | `af9e5788ead6`  |
| 2308   | Layout 1 | `af9e5788ead6`  |
| 2302   | Layout 1 | `af9e5788ead6`  |
| 2295   | Layout 1 | `af9e5788ead6`  |
| 2290   | Layout 1 | `af9e5788ead6`  |
| 2284   | Layout 1 | `af9e5788ead6`  |
| 2276   | Layout 1 | `af9e5788ead6`  |
| 2269   | Layout 1 | `af9e5788ead6`  |
| 2259   | Layout 1 | `af9e5788ead6`  |
| 2250   | Layout 1 | `af9e5788ead6`  |
| 2243   | Layout 1 | `af9e5788ead6`  |
| 2235   | Layout 1 | `af9e5788ead6`  |
| 2229   | Layout 1 | `af9e5788ead6`  |
| 2224   | Layout 1 | `af9e5788ead6`  |
| 2218   | Layout 1 | `af9e5788ead6`  |
| 2215   | Layout 1 | `af9e5788ead6`  |
| 2207   | Layout 1 | `af9e5788ead6`  |
| 2203   | Layout 1 | `af9e5788ead6`  |
| 2196   | Layout 1 | `af9e5788ead6`  |
| 2192   | Layout 1 | `af9e5788ead6`  |
| 2189   | Layout 1 | `af9e5788ead6`  |
| 2183   | Layout 1 | `af9e5788ead6`  |
| 2179   | Layout 1 | `af9e5788ead6`  |
| 2171   | Layout 1 | `af9e5788ead6`  |
| 2163   | Layout 1 | `af9e5788ead6`  |
| 2156   | Layout 1 | `af9e5788ead6`  |
| 2151   | Layout 1 | `af9e5788ead6`  |
| 2147   | Layout 1 | `af9e5788ead6`  |
| 2142   | Layout 1 | `af9e5788ead6`  |
| 2138   | Layout 1 | `af9e5788ead6`  |
| 2134   | Layout 1 | `af9e5788ead6`  |
| 2130   | Layout 1 | `af9e5788ead6`  |
| 2122   | Layout 1 | `af9e5788ead6`  |
| 2107   | Layout 1 | `af9e5788ead6`  |
| 2098   | Layout 1 | `af9e5788ead6`  |
| 2089   | Layout 1 | `af9e5788ead6`  |
| 2081   | Layout 1 | `af9e5788ead6`  |
| 2073   | Layout 1 | `af9e5788ead6`  |
| 2067   | Layout 1 | `af9e5788ead6`  |
| 2063   | Layout 1 | `af9e5788ead6`  |
| 2059   | Layout 1 | `af9e5788ead6`  |
| 2052   | Layout 1 | `af9e5788ead6`  |
| 2044   | Layout 1 | `af9e5788ead6`  |
| 2039   | Layout 1 | `af9e5788ead6`  |
| 2032   | Layout 1 | `af9e5788ead6`  |
| 2025   | Layout 1 | `af9e5788ead6`  |
| 2011   | Layout 1 | `af9e5788ead6`  |
| 2005   | Layout 1 | `af9e5788ead6`  |
| 2000   | Layout 1 | `af9e5788ead6`  |
| 1996   | Layout 1 | `af9e5788ead6`  |
| 1991   | Layout 1 | `af9e5788ead6`  |
| 1985   | Layout 1 | `af9e5788ead6`  |
| 1980   | Layout 1 | `af9e5788ead6`  |
| 1969   | Layout 1 | `af9e5788ead6`  |
| 1964   | Layout 1 | `af9e5788ead6`  |
| 1958   | Layout 1 | `af9e5788ead6`  |
| 1950   | Layout 1 | `af9e5788ead6`  |
| 1945   | Layout 1 | `af9e5788ead6`  |
| 1937   | Layout 1 | `af9e5788ead6`  |
| 1933   | Layout 1 | `af9e5788ead6`  |
| 1927   | Layout 1 | `af9e5788ead6`  |
| 1921   | Layout 1 | `af9e5788ead6`  |
| 1914   | Layout 1 | `af9e5788ead6`  |
| 1908   | Layout 1 | `af9e5788ead6`  |
| 1897   | Layout 1 | `af9e5788ead6`  |
| 1892   | Layout 1 | `af9e5788ead6`  |
| 1886   | Layout 1 | `af9e5788ead6`  |
| 1881   | Layout 1 | `af9e5788ead6`  |
| 1871   | Layout 1 | `af9e5788ead6`  |
| 1866   | Layout 1 | `af9e5788ead6`  |
| 1862   | Layout 1 | `af9e5788ead6`  |
| 1854   | Layout 1 | `af9e5788ead6`  |
| 1846   | Layout 1 | `af9e5788ead6`  |
| 1838   | Layout 1 | `af9e5788ead6`  |
| 1832   | Layout 1 | `af9e5788ead6`  |
| 1826   | Layout 1 | `af9e5788ead6`  |
| 1822   | Layout 1 | `af9e5788ead6`  |
| 1818   | Layout 1 | `af9e5788ead6`  |
| 1804   | Layout 1 | `af9e5788ead6`  |
| 1794   | Layout 1 | `af9e5788ead6`  |
| 1790   | Layout 1 | `af9e5788ead6`  |
| 1784   | Layout 1 | `af9e5788ead6`  |
| 1774   | Layout 1 | `af9e5788ead6`  |
| 1771   | Layout 1 | `af9e5788ead6`  |
| 1762   | Layout 1 | `af9e5788ead6`  |
| 1759   | Layout 1 | `af9e5788ead6`  |
| 1754   | Layout 1 | `af9e5788ead6`  |
| 1749   | Layout 1 | `af9e5788ead6`  |
| 1743   | Layout 1 | `af9e5788ead6`  |
| 1737   | Layout 1 | `af9e5788ead6`  |
| 1731   | Layout 1 | `af9e5788ead6`  |
| 1725   | Layout 1 | `af9e5788ead6`  |
| 1717   | Layout 1 | `af9e5788ead6`  |
| 1710   | Layout 1 | `af9e5788ead6`  |
| 1704   | Layout 1 | `af9e5788ead6`  |
| 1698   | Layout 1 | `af9e5788ead6`  |
| 1690   | Layout 1 | `af9e5788ead6`  |
| 1685   | Layout 1 | `af9e5788ead6`  |
| 1680   | Layout 1 | `af9e5788ead6`  |
| 1674   | Layout 1 | `af9e5788ead6`  |
| 1668   | Layout 1 | `af9e5788ead6`  |
| 1659   | Layout 1 | `af9e5788ead6`  |
| 1649   | Layout 1 | `af9e5788ead6`  |
| 1642   | Layout 1 | `af9e5788ead6`  |
| 1636   | Layout 1 | `af9e5788ead6`  |
| 1628   | Layout 1 | `af9e5788ead6`  |
| 1622   | Layout 1 | `af9e5788ead6`  |
| 1614   | Layout 1 | `af9e5788ead6`  |
| 1608   | Layout 1 | `af9e5788ead6`  |
| 1602   | Layout 1 | `af9e5788ead6`  |
| 1598   | Layout 1 | `af9e5788ead6`  |
| 1594   | Layout 1 | `af9e5788ead6`  |
| 1590   | Layout 1 | `af9e5788ead6`  |
| 1587   | Layout 1 | `af9e5788ead6`  |
| 1584   | Layout 1 | `af9e5788ead6`  |
| 1579   | Layout 1 | `af9e5788ead6`  |
| 1572   | Layout 1 | `af9e5788ead6`  |
| 1565   | Layout 1 | `af9e5788ead6`  |
| 1559   | Layout 1 | `af9e5788ead6`  |
| 1554   | Layout 1 | `af9e5788ead6`  |
| 1547   | Layout 1 | `af9e5788ead6`  |
| 1537   | Layout 1 | `af9e5788ead6`  |
| 1529   | Layout 1 | `af9e5788ead6`  |
| 1524   | Layout 1 | `af9e5788ead6`  |
| 1519   | Layout 1 | `af9e5788ead6`  |
| 1509   | Layout 1 | `af9e5788ead6`  |
| 1506   | Layout 1 | `af9e5788ead6`  |
| 1504   | Layout 1 | `af9e5788ead6`  |
| 1500   | Layout 1 | `af9e5788ead6`  |
| 1493   | Layout 1 | `af9e5788ead6`  |
| 1489   | Layout 1 | `af9e5788ead6`  |
| 1485   | Layout 1 | `af9e5788ead6`  |
| 1481   | Layout 1 | `af9e5788ead6`  |
| 1474   | Layout 1 | `af9e5788ead6`  |
| 1466   | Layout 1 | `af9e5788ead6`  |
| 1462   | Layout 1 | `af9e5788ead6`  |
| 1459   | Layout 1 | `af9e5788ead6`  |
| 1453   | Layout 1 | `af9e5788ead6`  |
| 1450   | Layout 1 | `af9e5788ead6`  |
| 1445   | Layout 1 | `af9e5788ead6`  |
| 1439   | Layout 1 | `af9e5788ead6`  |
| 1433   | Layout 1 | `af9e5788ead6`  |
| 1430   | Layout 1 | `af9e5788ead6`  |
| 1426   | Layout 1 | `af9e5788ead6`  |
| 1421   | Layout 1 | `af9e5788ead6`  |
| 1417   | Layout 1 | `af9e5788ead6`  |
| 1416   | Layout 1 | `af9e5788ead6`  |
| 1409   | Layout 1 | `af9e5788ead6`  |
| 1405   | Layout 1 | `af9e5788ead6`  |
| 1401   | Layout 1 | `af9e5788ead6`  |
| 1396   | Layout 1 | `af9e5788ead6`  |
| 1391   | Layout 1 | `af9e5788ead6`  |
| 1390   | Layout 1 | `af9e5788ead6`  |
| 1386   | Layout 1 | `af9e5788ead6`  |
| 1381   | Layout 1 | `af9e5788ead6`  |
| 1379   | Layout 1 | `af9e5788ead6`  |
| 1372   | Layout 1 | `af9e5788ead6`  |
| 1366   | Layout 1 | `af9e5788ead6`  |
| 1364   | Layout 1 | `af9e5788ead6`  |
| 1363   | Layout 1 | `af9e5788ead6`  |
| 1360   | Layout 1 | `af9e5788ead6`  |
| 1358   | Layout 1 | `af9e5788ead6`  |
| 1355   | Layout 1 | `af9e5788ead6`  |
| 1351   | Layout 1 | `af9e5788ead6`  |
| 1348   | Layout 1 | `af9e5788ead6`  |
| 1346   | Layout 1 | `af9e5788ead6`  |
| 1341   | Layout 1 | `af9e5788ead6`  |
| 1340   | Layout 1 | `af9e5788ead6`  |
| 1338   | Layout 1 | `af9e5788ead6`  |
| 1335   | Layout 1 | `af9e5788ead6`  |
| 1333   | Layout 1 | `af9e5788ead6`  |
| 1329   | Layout 1 | `af9e5788ead6`  |
| 1327   | Layout 1 | `af9e5788ead6`  |
| 1324   | Layout 1 | `af9e5788ead6`  |
| 1321   | Layout 1 | `af9e5788ead6`  |
| 1319   | Layout 1 | `af9e5788ead6`  |
| 1318   | Layout 1 | `af9e5788ead6`  |
| 1316   | Layout 1 | `af9e5788ead6`  |
| 1313   | Layout 1 | `af9e5788ead6`  |
| 1311   | Layout 1 | `af9e5788ead6`  |
| 1309   | Layout 1 | `af9e5788ead6`  |
| 1304   | Layout 1 | `af9e5788ead6`  |
| 1292   | Layout 1 | `af9e5788ead6`  |
| 1286   | Layout 1 | `af9e5788ead6`  |
| 1280   | No file  | `af9e5788ead6`  |
| 1276   | No file  | `af9e5788ead6`  |
| 1267   | No file  | `af9e5788ead6`  |
| 1261   | No file  | `af9e5788ead6`  |
| 1256   | No file  | `af9e5788ead6`  |
| 1250   | No file  | `af9e5788ead6`  |
| 1246   | No file  | `af9e5788ead6`  |
| 1239   | No file  | `af9e5788ead6`  |
| 1230   | No file  | `af9e5788ead6`  |
| 1226   | No file  | `af9e5788ead6`  |
| 1220   | No file  | `af9e5788ead6`  |
| 1217   | No file  | `af9e5788ead6`  |
| 1211   | No file  | `af9e5788ead6`  |
| 1210   | No file  | `af9e5788ead6`  |
| 1208   | No file  | `af9e5788ead6`  |
| 1203   | No file  | `af9e5788ead6`  |
| 1197   | No file  | `af9e5788ead6`  |
| 1194   | No file  | `af9e5788ead6`  |
| 1192   | No file  | `af9e5788ead6`  |
| 1187   | No file  | `af9e5788ead6`  |
| 1183   | No file  | `af9e5788ead6`  |
| 1177   | No file  | `af9e5788ead6`  |
| 1173   | No file  | `af9e5788ead6`  |
| 1167   | No file  | `af9e5788ead6`  |
| 1164   | No file  | `af9e5788ead6`  |
| 1156   | No file  | `af9e5788ead6`  |
| 1149   | No file  | `af9e5788ead6`  |
| 1144   | No file  | `af9e5788ead6`  |
| 1137   | No file  | `af9e5788ead6`  |
| 1132   | No file  | `af9e5788ead6`  |
| 1127   | No file  | `af9e5788ead6`  |
| 1122   | No file  | `af9e5788ead6`  |
| 1118   | No file  | `af9e5788ead6`  |
| 1114   | No file  | `af9e5788ead6`  |
| 1109   | No file  | `af9e5788ead6`  |
| 1102   | No file  | `af9e5788ead6`  |
| 1096   | No file  | `af9e5788ead6`  |
| 1088   | No file  | `af9e5788ead6`  |
| 1081   | No file  | `af9e5788ead6`  |
| 1076   | No file  | `af9e5788ead6`  |
| 1069   | No file  | `af9e5788ead6`  |
| 1064   | No file  | `af9e5788ead6`  |
| 1058   | No file  | `af9e5788ead6`  |
| 1051   | No file  | `af9e5788ead6`  |
| 1044   | No file  | `af9e5788ead6`  |
| 1036   | No file  | `af9e5788ead6`  |
| 1026   | No file  | `af9e5788ead6`  |
| 1016   | No file  | `af9e5788ead6`  |
| 1009   | No file  | `af9e5788ead6`  |
| 1005   | No file  | `af9e5788ead6`  |
| 1000   | No file  | `af9e5788ead6`  |
| 998    | No file  | `af9e5788ead6`  |
| 990    | No file  | `af9e5788ead6`  |
| 979    | No file  | `af9e5788ead6`  |
| 972    | No file  | `af9e5788ead6`  |
| 963    | No file  | `af9e5788ead6`  |
| 955    | No file  | `af9e5788ead6`  |
| 946    | No file  | `af9e5788ead6`  |
| 938    | No file  | `af9e5788ead6`  |
| 927    | No file  | `af9e5788ead6`  |
| 911    | No file  | `af9e5788ead6`  |
| 904    | No file  | `af9e5788ead6`  |
| 899    | No file  | `af9e5788ead6`  |
| 894    | No file  | `af9e5788ead6`  |
| 885    | No file  | `af9e5788ead6`  |
| 879    | No file  | `af9e5788ead6`  |
| 872    | No file  | `af9e5788ead6`  |
| 864    | No file  | `af9e5788ead6`  |
| 855    | No file  | `af9e5788ead6`  |
| 853    | No file  | `af9e5788ead6`  |
| 845    | No file  | `af9e5788ead6`  |
| 837    | No file  | `af9e5788ead6`  |
| 829    | No file  | `af9e5788ead6`  |
| 822    | No file  | `af9e5788ead6`  |
| 814    | No file  | `af9e5788ead6`  |
| 805    | No file  | `af9e5788ead6`  |
| 794    | No file  | `af9e5788ead6`  |
| 787    | No file  | `af9e5788ead6`  |
| 780    | No file  | `af9e5788ead6`  |
| 771    | No file  | `af9e5788ead6`  |
| 760    | No file  | `af9e5788ead6`  |
| 748    | No file  | `af9e5788ead6`  |
| 741    | No file  | `af9e5788ead6`  |
| 736    | No file  | `af9e5788ead6`  |
| 731    | No file  | `af9e5788ead6`  |
| 723    | No file  | `af9e5788ead6`  |
| 711    | No file  | `af9e5788ead6`  |
| 707    | No file  | `af9e5788ead6`  |
| 697    | No file  | `af9e5788ead6`  |
| 689    | No file  | `af9e5788ead6`  |
| 683    | No file  | `af9e5788ead6`  |
| 678    | No file  | `af9e5788ead6`  |
| 670    | No file  | `af9e5788ead6`  |
| 661    | No file  | `af9e5788ead6`  |
| 656    | No file  | `af9e5788ead6`  |
| 652    | No file  | `af9e5788ead6`  |
| 643    | No file  | `af9e5788ead6`  |
| 637    | No file  | `af9e5788ead6`  |
| 630    | No file  | `af9e5788ead6`  |
| 627    | No file  | `af9e5788ead6`  |
| 621    | No file  | `af9e5788ead6`  |
| 617    | No file  | `af9e5788ead6`  |
| 615    | No file  | `af9e5788ead6`  |
| 606    | No file  | `af9e5788ead6`  |
| 599    | No file  | `af9e5788ead6`  |
| 592    | No file  | `af9e5788ead6`  |
| 586    | No file  | `af9e5788ead6`  |
| 577    | No file  | `af9e5788ead6`  |
| 569    | No file  | `af9e5788ead6`  |
| 561    | No file  | `af9e5788ead6`  |
| 554    | No file  | `af9e5788ead6`  |
| 542    | No file  | `af9e5788ead6`  |
| 532    | No file  | `af9e5788ead6`  |
| 531    | No file  | `af9e5788ead6`  |
| 526    | No file  | `af9e5788ead6`  |
| 521    | No file  | `af9e5788ead6`  |
| 517    | No file  | `af9e5788ead6`  |
| 510    | No file  | `af9e5788ead6`  |
| 508    | No file  | `af9e5788ead6`  |
| 504    | No file  | `af9e5788ead6`  |
| 497    | No file  | `af9e5788ead6`  |
| 491    | No file  | `af9e5788ead6`  |
| 485    | No file  | `af9e5788ead6`  |
| 478    | No file  | `af9e5788ead6`  |
| 472    | No file  | `af9e5788ead6`  |
| 466    | No file  | `af9e5788ead6`  |
| 457    | No file  | `af9e5788ead6`  |
| 452    | No file  | `af9e5788ead6`  |
| 449    | No file  | `af9e5788ead6`  |
| 435    | No file  | `af9e5788ead6`  |

<!-- versions:end -->

## Companion Files

| File                       | Required | Role                                                                                        |
| -------------------------- | -------- | ------------------------------------------------------------------------------------------- |
| `autochessbuffoffset.dbss` | Optional | `index -> (data_offset, data_size)` of every row. The parser walks the main file without it |
| `languagedata_en.loc`      | Optional | Skill names (type 10)                                                                       |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type       | Field | Notes                              |
| ------- | ---------- | ----- | ---------------------------------- |
| `+0x00` | u32        | count | Number of rows: `3` on client 1784 |
| `+0x04` | Row[count] | rows  | See Row                            |

### Row (variable: 30 bytes + text)

| Offset                | Type  | Field          | Notes                                                                                                                                             |
| --------------------- | ----- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`               | u32   | index          | Row key: `0` to `2`                                                                                                                               |
| `+0x04`               | str16 | effect_name_kr | `EffectName`: `전사 삼총사`, `노랑이` and `우리는 한살터울`                                                                                                      |
| `effect_name_kr+0x00` | str16 | description_kr | `Desc`, a Korean sentence                                                                                                                         |
| `description_kr+0x00` | str16 | condition      | `Condition`, a script: `BattleCheckClass(1,3);`, `BattleCheckGrade(3,3);` or `BattleCheckLevel(1,1);BattleCheckLevel(2,1);BattleCheckLevel(3,1);` |
| `condition+0x00`      | u16   | skill_no       | `SkillNo`, a `skill.dbss` skill: `41150` to `41152`                                                                                               |

### `autochessbuffoffset.dbss`

Bare offset table into `autochessbuff.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                 |
| ------- | ----------------- | ----- | ------------------------------------- |
| `+0x00` | u32               | count | Equals the `autochessbuff.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                        |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                |
| ------- | ---- | ----------- | ---------------------------------------------------- |
| `+0x00` | u32  | index       | Key of the row it points at                          |
| `+0x04` | u32  | data_offset | Offset of the row, at `index`                        |
| `+0x08` | u32  | data_size   | The whole row: `132`, `126` and `208` on client 1784 |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`.

## Field Names

The names are the columns of the `SetEffectOption` sheet of the version 1784
server datasheets. All 3 rows equal the sheet in every column. The sheet has
`SkillNo` before `Condition` and `Desc`.

## Notes

- The effect names and descriptions are only in Korean. LOC type 10 names
  the skills.
- The handler (`_dbss/autochessbuff/`) shows one row per effect with its
  skill linked to `skill.dbss`.
