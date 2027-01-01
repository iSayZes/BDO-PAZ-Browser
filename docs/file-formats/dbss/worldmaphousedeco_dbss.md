# `worldmaphousedeco.dbss` Format

## Purpose

The world map models of the guild siege buildings: per building character
(the command post and the four fortresses, `2008` to `2012`) the model the
world map draws at its place and the object change level the model stands
for. From client 3002 on the table ships as
[`worldmaphousedecostaticstatusmanager.bss`](../bss/worldmaphousedecostaticstatusmanager_bss.md),
with the same row and no index file. `worldmaphousedecooffset.dbss` is the
index into this one.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes | Records      | Row bytes               |
| ------ | -------------- | ------------------------------ | ----- | ------------ | ----------------------- |
| 2      | 1346 and later | `worldmaphousedeco.dbss`       | 210   | 5 Row        | 37 to 49, 41 on average |
| 2      | 1346 and later | `worldmaphousedecooffset.dbss` | 54    | 5 Offset Row | 10                      |
| 1      | 1256 to 1341   | `worldmaphousedeco.dbss`       | 200   | 5 Row        | 35 to 47, 39 on average |
| 1      | 1256 to 1341   | `worldmaphousedecooffset.dbss` | 54    | 5 Offset Row | 10                      |

| Layout | File                           | Known          | Unknown    |
| ------ | ------------------------------ | -------------- | ---------- |
| 2      | `worldmaphousedeco.dbss`       | 210 B (100.0%) | 0 B (0.0%) |
| 2      | `worldmaphousedecooffset.dbss` | 54 B (100.0%)  | 0 B (0.0%) |
| 1      | `worldmaphousedeco.dbss`       | 200 B (100.0%) | 0 B (0.0%) |
| 1      | `worldmaphousedecooffset.dbss` | 54 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `4e39429fc67e`  |
| 3561   | No file  | `4e39429fc67e`  |
| 3537   | No file  | `4e39429fc67e`  |
| 3483   | No file  | `4e39429fc67e`  |
| 3482   | No file  | `4e39429fc67e`  |
| 3474   | No file  | `4e39429fc67e`  |
| 3473   | No file  | `4e39429fc67e`  |
| 3464   | No file  | `4e39429fc67e`  |
| 3458   | No file  | `4e39429fc67e`  |
| 3454   | No file  | `4e39429fc67e`  |
| 3444   | No file  | `4e39429fc67e`  |
| 3435   | No file  | `4e39429fc67e`  |
| 3426   | No file  | `4e39429fc67e`  |
| 3418   | No file  | `4e39429fc67e`  |
| 3412   | No file  | `4e39429fc67e`  |
| 3402   | No file  | `4e39429fc67e`  |
| 3396   | No file  | `4e39429fc67e`  |
| 3387   | No file  | `4e39429fc67e`  |
| 3381   | No file  | `4e39429fc67e`  |
| 3373   | No file  | `4e39429fc67e`  |
| 3364   | No file  | `4e39429fc67e`  |
| 3356   | No file  | `4e39429fc67e`  |
| 3349   | No file  | `4e39429fc67e`  |
| 3342   | No file  | `4e39429fc67e`  |
| 3335   | No file  | `4e39429fc67e`  |
| 3326   | No file  | `4e39429fc67e`  |
| 3321   | No file  | `4e39429fc67e`  |
| 3314   | No file  | `4e39429fc67e`  |
| 3303   | No file  | `4e39429fc67e`  |
| 3302   | No file  | `4e39429fc67e`  |
| 3293   | No file  | `4e39429fc67e`  |
| 3283   | No file  | `4e39429fc67e`  |
| 3275   | No file  | `4e39429fc67e`  |
| 3267   | No file  | `4e39429fc67e`  |
| 3258   | No file  | `4e39429fc67e`  |
| 3251   | No file  | `4e39429fc67e`  |
| 3242   | No file  | `4e39429fc67e`  |
| 3235   | No file  | `4e39429fc67e`  |
| 3229   | No file  | `4e39429fc67e`  |
| 3212   | No file  | `4e39429fc67e`  |
| 3203   | No file  | `4e39429fc67e`  |
| 3193   | No file  | `4e39429fc67e`  |
| 3186   | No file  | `4e39429fc67e`  |
| 3177   | No file  | `4e39429fc67e`  |
| 3169   | No file  | `4e39429fc67e`  |
| 3158   | No file  | `4e39429fc67e`  |
| 3151   | No file  | `4e39429fc67e`  |
| 3144   | No file  | `4e39429fc67e`  |
| 3133   | No file  | `4e39429fc67e`  |
| 3125   | No file  | `4e39429fc67e`  |
| 3118   | No file  | `4e39429fc67e`  |
| 3111   | No file  | `4e39429fc67e`  |
| 3103   | No file  | `4e39429fc67e`  |
| 3095   | No file  | `4e39429fc67e`  |
| 3086   | No file  | `4e39429fc67e`  |
| 3072   | No file  | `4e39429fc67e`  |
| 3062   | No file  | `4e39429fc67e`  |
| 3052   | No file  | `4e39429fc67e`  |
| 3045   | No file  | `4e39429fc67e`  |
| 3037   | No file  | `4e39429fc67e`  |
| 3030   | No file  | `4e39429fc67e`  |
| 3021   | No file  | `4e39429fc67e`  |
| 3012   | No file  | `4e39429fc67e`  |
| 3002   | No file  | `4e39429fc67e`  |
| 2995   | Layout 2 | `4e39429fc67e`  |
| 2987   | Layout 2 | `4e39429fc67e`  |
| 2978   | Layout 2 | `4e39429fc67e`  |
| 2970   | Layout 2 | `4e39429fc67e`  |
| 2959   | Layout 2 | `4e39429fc67e`  |
| 2951   | Layout 2 | `4e39429fc67e`  |
| 2942   | Layout 2 | `4e39429fc67e`  |
| 2935   | Layout 2 | `4e39429fc67e`  |
| 2932   | Layout 2 | `4e39429fc67e`  |
| 2923   | Layout 2 | `4e39429fc67e`  |
| 2919   | Layout 2 | `4e39429fc67e`  |
| 2907   | Layout 2 | `4e39429fc67e`  |
| 2900   | Layout 2 | `4e39429fc67e`  |
| 2891   | Layout 2 | `4e39429fc67e`  |
| 2882   | Layout 2 | `4e39429fc67e`  |
| 2872   | Layout 2 | `4e39429fc67e`  |
| 2863   | Layout 2 | `4e39429fc67e`  |
| 2855   | Layout 2 | `4e39429fc67e`  |
| 2849   | Layout 2 | `4e39429fc67e`  |
| 2844   | Layout 2 | `4e39429fc67e`  |
| 2834   | Layout 2 | `4e39429fc67e`  |
| 2825   | Layout 2 | `4e39429fc67e`  |
| 2819   | Layout 2 | `4e39429fc67e`  |
| 2811   | Layout 2 | `4e39429fc67e`  |
| 2803   | Layout 2 | `4e39429fc67e`  |
| 2794   | Layout 2 | `4e39429fc67e`  |
| 2783   | Layout 2 | `4e39429fc67e`  |
| 2774   | Layout 2 | `4e39429fc67e`  |
| 2765   | Layout 2 | `4e39429fc67e`  |
| 2756   | Layout 2 | `4e39429fc67e`  |
| 2750   | Layout 2 | `4e39429fc67e`  |
| 2743   | Layout 2 | `4e39429fc67e`  |
| 2736   | Layout 2 | `4e39429fc67e`  |
| 2726   | Layout 2 | `4e39429fc67e`  |
| 2717   | Layout 2 | `4e39429fc67e`  |
| 2709   | Layout 2 | `4e39429fc67e`  |
| 2703   | Layout 2 | `4e39429fc67e`  |
| 2695   | Layout 2 | `4e39429fc67e`  |
| 2684   | Layout 2 | `4e39429fc67e`  |
| 2672   | Layout 2 | `4e39429fc67e`  |
| 2665   | Layout 2 | `4e39429fc67e`  |
| 2657   | Layout 2 | `4e39429fc67e`  |
| 2649   | Layout 2 | `4e39429fc67e`  |
| 2644   | Layout 2 | `4e39429fc67e`  |
| 2637   | Layout 2 | `4e39429fc67e`  |
| 2629   | Layout 2 | `4e39429fc67e`  |
| 2619   | Layout 2 | `4e39429fc67e`  |
| 2612   | Layout 2 | `4e39429fc67e`  |
| 2606   | Layout 2 | `4e39429fc67e`  |
| 2602   | Layout 2 | `4e39429fc67e`  |
| 2601   | Layout 2 | `4e39429fc67e`  |
| 2592   | Layout 2 | `4e39429fc67e`  |
| 2583   | Layout 2 | `4e39429fc67e`  |
| 2575   | Layout 2 | `4e39429fc67e`  |
| 2567   | Layout 2 | `4e39429fc67e`  |
| 2560   | Layout 2 | `4e39429fc67e`  |
| 2553   | Layout 2 | `4e39429fc67e`  |
| 2545   | Layout 2 | `4e39429fc67e`  |
| 2538   | Layout 2 | `4e39429fc67e`  |
| 2529   | Layout 2 | `4e39429fc67e`  |
| 2519   | Layout 2 | `4e39429fc67e`  |
| 2513   | Layout 2 | `4e39429fc67e`  |
| 2510   | Layout 2 | `4e39429fc67e`  |
| 2507   | Layout 2 | `4e39429fc67e`  |
| 2503   | Layout 2 | `4e39429fc67e`  |
| 2498   | Layout 2 | `4e39429fc67e`  |
| 2492   | Layout 2 | `4e39429fc67e`  |
| 2487   | Layout 2 | `4e39429fc67e`  |
| 2480   | Layout 2 | `4e39429fc67e`  |
| 2474   | Layout 2 | `4e39429fc67e`  |
| 2468   | Layout 2 | `4e39429fc67e`  |
| 2460   | Layout 2 | `4e39429fc67e`  |
| 2453   | Layout 2 | `4e39429fc67e`  |
| 2444   | Layout 2 | `4e39429fc67e`  |
| 2438   | Layout 2 | `4e39429fc67e`  |
| 2434   | Layout 2 | `4e39429fc67e`  |
| 2429   | Layout 2 | `4e39429fc67e`  |
| 2421   | Layout 2 | `4e39429fc67e`  |
| 2414   | Layout 2 | `4e39429fc67e`  |
| 2407   | Layout 2 | `4e39429fc67e`  |
| 2401   | Layout 2 | `4e39429fc67e`  |
| 2397   | Layout 2 | `4e39429fc67e`  |
| 2393   | Layout 2 | `4e39429fc67e`  |
| 2384   | Layout 2 | `4e39429fc67e`  |
| 2378   | Layout 2 | `4e39429fc67e`  |
| 2372   | Layout 2 | `4e39429fc67e`  |
| 2358   | Layout 2 | `4e39429fc67e`  |
| 2352   | Layout 2 | `4e39429fc67e`  |
| 2347   | Layout 2 | `4e39429fc67e`  |
| 2343   | Layout 2 | `4e39429fc67e`  |
| 2335   | Layout 2 | `4e39429fc67e`  |
| 2327   | Layout 2 | `4e39429fc67e`  |
| 2324   | Layout 2 | `4e39429fc67e`  |
| 2319   | Layout 2 | `4e39429fc67e`  |
| 2313   | Layout 2 | `4e39429fc67e`  |
| 2308   | Layout 2 | `4e39429fc67e`  |
| 2302   | Layout 2 | `4e39429fc67e`  |
| 2295   | Layout 2 | `4e39429fc67e`  |
| 2290   | Layout 2 | `4e39429fc67e`  |
| 2284   | Layout 2 | `4e39429fc67e`  |
| 2276   | Layout 2 | `4e39429fc67e`  |
| 2269   | Layout 2 | `4e39429fc67e`  |
| 2259   | Layout 2 | `4e39429fc67e`  |
| 2250   | Layout 2 | `4e39429fc67e`  |
| 2243   | Layout 2 | `4e39429fc67e`  |
| 2235   | Layout 2 | `4e39429fc67e`  |
| 2229   | Layout 2 | `4e39429fc67e`  |
| 2224   | Layout 2 | `4e39429fc67e`  |
| 2218   | Layout 2 | `4e39429fc67e`  |
| 2215   | Layout 2 | `4e39429fc67e`  |
| 2207   | Layout 2 | `4e39429fc67e`  |
| 2203   | Layout 2 | `4e39429fc67e`  |
| 2196   | Layout 2 | `4e39429fc67e`  |
| 2192   | Layout 2 | `4e39429fc67e`  |
| 2189   | Layout 2 | `4e39429fc67e`  |
| 2183   | Layout 2 | `4e39429fc67e`  |
| 2179   | Layout 2 | `4e39429fc67e`  |
| 2171   | Layout 2 | `4e39429fc67e`  |
| 2163   | Layout 2 | `4e39429fc67e`  |
| 2156   | Layout 2 | `4e39429fc67e`  |
| 2151   | Layout 2 | `4e39429fc67e`  |
| 2147   | Layout 2 | `4e39429fc67e`  |
| 2142   | Layout 2 | `4e39429fc67e`  |
| 2138   | Layout 2 | `4e39429fc67e`  |
| 2134   | Layout 2 | `4e39429fc67e`  |
| 2130   | Layout 2 | `4e39429fc67e`  |
| 2122   | Layout 2 | `4e39429fc67e`  |
| 2107   | Layout 2 | `4e39429fc67e`  |
| 2098   | Layout 2 | `4e39429fc67e`  |
| 2089   | Layout 2 | `4e39429fc67e`  |
| 2081   | Layout 2 | `4e39429fc67e`  |
| 2073   | Layout 2 | `4e39429fc67e`  |
| 2067   | Layout 2 | `4e39429fc67e`  |
| 2063   | Layout 2 | `4e39429fc67e`  |
| 2059   | Layout 2 | `4e39429fc67e`  |
| 2052   | Layout 2 | `4e39429fc67e`  |
| 2044   | Layout 2 | `4e39429fc67e`  |
| 2039   | Layout 2 | `4e39429fc67e`  |
| 2032   | Layout 2 | `4e39429fc67e`  |
| 2025   | Layout 2 | `4e39429fc67e`  |
| 2011   | Layout 2 | `4e39429fc67e`  |
| 2005   | Layout 2 | `4e39429fc67e`  |
| 2000   | Layout 2 | `4e39429fc67e`  |
| 1996   | Layout 2 | `4e39429fc67e`  |
| 1991   | Layout 2 | `4e39429fc67e`  |
| 1985   | Layout 2 | `4e39429fc67e`  |
| 1980   | Layout 2 | `4e39429fc67e`  |
| 1969   | Layout 2 | `4e39429fc67e`  |
| 1964   | Layout 2 | `4e39429fc67e`  |
| 1958   | Layout 2 | `4e39429fc67e`  |
| 1950   | Layout 2 | `4e39429fc67e`  |
| 1945   | Layout 2 | `4e39429fc67e`  |
| 1937   | Layout 2 | `4e39429fc67e`  |
| 1933   | Layout 2 | `4e39429fc67e`  |
| 1927   | Layout 2 | `4e39429fc67e`  |
| 1921   | Layout 2 | `4e39429fc67e`  |
| 1914   | Layout 2 | `4e39429fc67e`  |
| 1908   | Layout 2 | `4e39429fc67e`  |
| 1897   | Layout 2 | `4e39429fc67e`  |
| 1892   | Layout 2 | `4e39429fc67e`  |
| 1886   | Layout 2 | `4e39429fc67e`  |
| 1881   | Layout 2 | `4e39429fc67e`  |
| 1871   | Layout 2 | `4e39429fc67e`  |
| 1866   | Layout 2 | `4e39429fc67e`  |
| 1862   | Layout 2 | `4e39429fc67e`  |
| 1854   | Layout 2 | `4e39429fc67e`  |
| 1846   | Layout 2 | `4e39429fc67e`  |
| 1838   | Layout 2 | `4e39429fc67e`  |
| 1832   | Layout 2 | `4e39429fc67e`  |
| 1826   | Layout 2 | `4e39429fc67e`  |
| 1822   | Layout 2 | `4e39429fc67e`  |
| 1818   | Layout 2 | `4e39429fc67e`  |
| 1804   | Layout 2 | `4e39429fc67e`  |
| 1794   | Layout 2 | `4e39429fc67e`  |
| 1790   | Layout 2 | `4e39429fc67e`  |
| 1784   | Layout 2 | `4e39429fc67e`  |
| 1774   | Layout 2 | `4e39429fc67e`  |
| 1771   | Layout 2 | `4e39429fc67e`  |
| 1762   | Layout 2 | `4e39429fc67e`  |
| 1759   | Layout 2 | `4e39429fc67e`  |
| 1754   | Layout 2 | `4e39429fc67e`  |
| 1749   | Layout 2 | `4e39429fc67e`  |
| 1743   | Layout 2 | `4e39429fc67e`  |
| 1737   | Layout 2 | `4e39429fc67e`  |
| 1731   | Layout 2 | `4e39429fc67e`  |
| 1725   | Layout 2 | `4e39429fc67e`  |
| 1717   | Layout 2 | `4e39429fc67e`  |
| 1710   | Layout 2 | `4e39429fc67e`  |
| 1704   | Layout 2 | `4e39429fc67e`  |
| 1698   | Layout 2 | `4e39429fc67e`  |
| 1690   | Layout 2 | `4e39429fc67e`  |
| 1685   | Layout 2 | `4e39429fc67e`  |
| 1680   | Layout 2 | `4e39429fc67e`  |
| 1674   | Layout 2 | `4e39429fc67e`  |
| 1668   | Layout 2 | `4e39429fc67e`  |
| 1659   | Layout 2 | `4e39429fc67e`  |
| 1649   | Layout 2 | `4e39429fc67e`  |
| 1642   | Layout 2 | `4e39429fc67e`  |
| 1636   | Layout 2 | `4e39429fc67e`  |
| 1628   | Layout 2 | `4e39429fc67e`  |
| 1622   | Layout 2 | `4e39429fc67e`  |
| 1614   | Layout 2 | `4e39429fc67e`  |
| 1608   | Layout 2 | `4e39429fc67e`  |
| 1602   | Layout 2 | `4e39429fc67e`  |
| 1598   | Layout 2 | `4e39429fc67e`  |
| 1594   | Layout 2 | `4e39429fc67e`  |
| 1590   | Layout 2 | `4e39429fc67e`  |
| 1587   | Layout 2 | `4e39429fc67e`  |
| 1584   | Layout 2 | `4e39429fc67e`  |
| 1579   | Layout 2 | `4e39429fc67e`  |
| 1572   | Layout 2 | `4e39429fc67e`  |
| 1565   | Layout 2 | `4e39429fc67e`  |
| 1559   | Layout 2 | `4e39429fc67e`  |
| 1554   | Layout 2 | `4e39429fc67e`  |
| 1547   | Layout 2 | `4e39429fc67e`  |
| 1537   | Layout 2 | `4e39429fc67e`  |
| 1529   | Layout 2 | `4e39429fc67e`  |
| 1524   | Layout 2 | `4e39429fc67e`  |
| 1519   | Layout 2 | `4e39429fc67e`  |
| 1509   | Layout 2 | `4e39429fc67e`  |
| 1506   | Layout 2 | `4e39429fc67e`  |
| 1504   | Layout 2 | `4e39429fc67e`  |
| 1500   | Layout 2 | `4e39429fc67e`  |
| 1493   | Layout 2 | `4e39429fc67e`  |
| 1489   | Layout 2 | `4e39429fc67e`  |
| 1485   | Layout 2 | `4e39429fc67e`  |
| 1481   | Layout 2 | `4e39429fc67e`  |
| 1474   | Layout 2 | `4e39429fc67e`  |
| 1466   | Layout 2 | `4e39429fc67e`  |
| 1462   | Layout 2 | `4e39429fc67e`  |
| 1459   | Layout 2 | `4e39429fc67e`  |
| 1453   | Layout 2 | `4e39429fc67e`  |
| 1450   | Layout 2 | `4e39429fc67e`  |
| 1445   | Layout 2 | `4e39429fc67e`  |
| 1439   | Layout 2 | `4e39429fc67e`  |
| 1433   | Layout 2 | `4e39429fc67e`  |
| 1430   | Layout 2 | `4e39429fc67e`  |
| 1426   | Layout 2 | `4e39429fc67e`  |
| 1421   | Layout 2 | `4e39429fc67e`  |
| 1417   | Layout 2 | `4e39429fc67e`  |
| 1416   | Layout 2 | `4e39429fc67e`  |
| 1409   | Layout 2 | `4e39429fc67e`  |
| 1405   | Layout 2 | `4e39429fc67e`  |
| 1401   | Layout 2 | `4e39429fc67e`  |
| 1396   | Layout 2 | `4e39429fc67e`  |
| 1391   | Layout 2 | `4e39429fc67e`  |
| 1390   | Layout 2 | `4e39429fc67e`  |
| 1386   | Layout 2 | `4e39429fc67e`  |
| 1381   | Layout 2 | `4e39429fc67e`  |
| 1379   | Layout 2 | `4e39429fc67e`  |
| 1372   | Layout 2 | `4e39429fc67e`  |
| 1366   | Layout 2 | `4e39429fc67e`  |
| 1364   | Layout 2 | `4e39429fc67e`  |
| 1363   | Layout 2 | `4e39429fc67e`  |
| 1360   | Layout 2 | `4e39429fc67e`  |
| 1358   | Layout 2 | `4e39429fc67e`  |
| 1355   | Layout 2 | `4e39429fc67e`  |
| 1351   | Layout 2 | `4e39429fc67e`  |
| 1348   | Layout 2 | `4e39429fc67e`  |
| 1346   | Layout 2 | `4e39429fc67e`  |
| 1341   | Layout 1 | `4e39429fc67e`  |
| 1340   | Layout 1 | `4e39429fc67e`  |
| 1338   | Layout 1 | `4e39429fc67e`  |
| 1335   | Layout 1 | `4e39429fc67e`  |
| 1333   | Layout 1 | `4e39429fc67e`  |
| 1329   | Layout 1 | `4e39429fc67e`  |
| 1327   | Layout 1 | `4e39429fc67e`  |
| 1324   | Layout 1 | `4e39429fc67e`  |
| 1321   | Layout 1 | `4e39429fc67e`  |
| 1319   | Layout 1 | `4e39429fc67e`  |
| 1318   | Layout 1 | `4e39429fc67e`  |
| 1316   | Layout 1 | `4e39429fc67e`  |
| 1313   | Layout 1 | `4e39429fc67e`  |
| 1311   | Layout 1 | `4e39429fc67e`  |
| 1309   | Layout 1 | `4e39429fc67e`  |
| 1304   | Layout 1 | `4e39429fc67e`  |
| 1292   | Layout 1 | `4e39429fc67e`  |
| 1286   | Layout 1 | `4e39429fc67e`  |
| 1280   | Layout 1 | `4e39429fc67e`  |
| 1276   | Layout 1 | `4e39429fc67e`  |
| 1267   | Layout 1 | `4e39429fc67e`  |
| 1261   | Layout 1 | `4e39429fc67e`  |
| 1256   | Layout 1 | `4e39429fc67e`  |
| 1250   | No file  | `4e39429fc67e`  |
| 1246   | No file  | `4e39429fc67e`  |
| 1239   | No file  | `4e39429fc67e`  |
| 1230   | No file  | `4e39429fc67e`  |
| 1226   | No file  | `4e39429fc67e`  |
| 1220   | No file  | `4e39429fc67e`  |
| 1217   | No file  | `4e39429fc67e`  |
| 1211   | No file  | `4e39429fc67e`  |
| 1210   | No file  | `4e39429fc67e`  |
| 1208   | No file  | `4e39429fc67e`  |
| 1203   | No file  | `4e39429fc67e`  |
| 1197   | No file  | `4e39429fc67e`  |
| 1194   | No file  | `4e39429fc67e`  |
| 1192   | No file  | `4e39429fc67e`  |
| 1187   | No file  | `4e39429fc67e`  |
| 1183   | No file  | `4e39429fc67e`  |
| 1177   | No file  | `4e39429fc67e`  |
| 1173   | No file  | `4e39429fc67e`  |
| 1167   | No file  | `4e39429fc67e`  |
| 1164   | No file  | `4e39429fc67e`  |
| 1156   | No file  | `4e39429fc67e`  |
| 1149   | No file  | `4e39429fc67e`  |
| 1144   | No file  | `4e39429fc67e`  |
| 1137   | No file  | `4e39429fc67e`  |
| 1132   | No file  | `4e39429fc67e`  |
| 1127   | No file  | `4e39429fc67e`  |
| 1122   | No file  | `4e39429fc67e`  |
| 1118   | No file  | `4e39429fc67e`  |
| 1114   | No file  | `4e39429fc67e`  |
| 1109   | No file  | `4e39429fc67e`  |
| 1102   | No file  | `4e39429fc67e`  |
| 1096   | No file  | `4e39429fc67e`  |
| 1088   | No file  | `4e39429fc67e`  |
| 1081   | No file  | `4e39429fc67e`  |
| 1076   | No file  | `4e39429fc67e`  |
| 1069   | No file  | `4e39429fc67e`  |
| 1064   | No file  | `4e39429fc67e`  |
| 1058   | No file  | `4e39429fc67e`  |
| 1051   | No file  | `4e39429fc67e`  |
| 1044   | No file  | `4e39429fc67e`  |
| 1036   | No file  | `4e39429fc67e`  |
| 1026   | No file  | `4e39429fc67e`  |
| 1016   | No file  | `4e39429fc67e`  |
| 1009   | No file  | `4e39429fc67e`  |
| 1005   | No file  | `4e39429fc67e`  |
| 1000   | No file  | `4e39429fc67e`  |
| 998    | No file  | `4e39429fc67e`  |
| 990    | No file  | `4e39429fc67e`  |
| 979    | No file  | `4e39429fc67e`  |
| 972    | No file  | `4e39429fc67e`  |
| 963    | No file  | `4e39429fc67e`  |
| 955    | No file  | `4e39429fc67e`  |
| 946    | No file  | `4e39429fc67e`  |
| 938    | No file  | `4e39429fc67e`  |
| 927    | No file  | `4e39429fc67e`  |
| 911    | No file  | `4e39429fc67e`  |
| 904    | No file  | `4e39429fc67e`  |
| 899    | No file  | `4e39429fc67e`  |
| 894    | No file  | `4e39429fc67e`  |
| 885    | No file  | `4e39429fc67e`  |
| 879    | No file  | `4e39429fc67e`  |
| 872    | No file  | `4e39429fc67e`  |
| 864    | No file  | `4e39429fc67e`  |
| 855    | No file  | `4e39429fc67e`  |
| 853    | No file  | `4e39429fc67e`  |
| 845    | No file  | `4e39429fc67e`  |
| 837    | No file  | `4e39429fc67e`  |
| 829    | No file  | `4e39429fc67e`  |
| 822    | No file  | `4e39429fc67e`  |
| 814    | No file  | `4e39429fc67e`  |
| 805    | No file  | `4e39429fc67e`  |
| 794    | No file  | `4e39429fc67e`  |
| 787    | No file  | `4e39429fc67e`  |
| 780    | No file  | `4e39429fc67e`  |
| 771    | No file  | `4e39429fc67e`  |
| 760    | No file  | `4e39429fc67e`  |
| 748    | No file  | `4e39429fc67e`  |
| 741    | No file  | `4e39429fc67e`  |
| 736    | No file  | `4e39429fc67e`  |
| 731    | No file  | `4e39429fc67e`  |
| 723    | No file  | `4e39429fc67e`  |
| 711    | No file  | `4e39429fc67e`  |
| 707    | No file  | `4e39429fc67e`  |
| 697    | No file  | `4e39429fc67e`  |
| 689    | No file  | `4e39429fc67e`  |
| 683    | No file  | `4e39429fc67e`  |
| 678    | No file  | `4e39429fc67e`  |
| 670    | No file  | `4e39429fc67e`  |
| 661    | No file  | `4e39429fc67e`  |
| 656    | No file  | `4e39429fc67e`  |
| 652    | No file  | `4e39429fc67e`  |
| 643    | No file  | `4e39429fc67e`  |
| 637    | No file  | `4e39429fc67e`  |
| 630    | No file  | `4e39429fc67e`  |
| 627    | No file  | `4e39429fc67e`  |
| 621    | No file  | `4e39429fc67e`  |
| 617    | No file  | `4e39429fc67e`  |
| 615    | No file  | `4e39429fc67e`  |
| 606    | No file  | `4e39429fc67e`  |
| 599    | No file  | `4e39429fc67e`  |
| 592    | No file  | `4e39429fc67e`  |
| 586    | No file  | `4e39429fc67e`  |
| 577    | No file  | `4e39429fc67e`  |
| 569    | No file  | `4e39429fc67e`  |
| 561    | No file  | `4e39429fc67e`  |
| 554    | No file  | `4e39429fc67e`  |
| 542    | No file  | `4e39429fc67e`  |
| 532    | No file  | `4e39429fc67e`  |
| 531    | No file  | `4e39429fc67e`  |
| 526    | No file  | `4e39429fc67e`  |
| 521    | No file  | `4e39429fc67e`  |
| 517    | No file  | `4e39429fc67e`  |
| 510    | No file  | `4e39429fc67e`  |
| 508    | No file  | `4e39429fc67e`  |
| 504    | No file  | `4e39429fc67e`  |
| 497    | No file  | `4e39429fc67e`  |
| 491    | No file  | `4e39429fc67e`  |
| 485    | No file  | `4e39429fc67e`  |
| 478    | No file  | `4e39429fc67e`  |
| 472    | No file  | `4e39429fc67e`  |
| 466    | No file  | `4e39429fc67e`  |
| 457    | No file  | `4e39429fc67e`  |
| 452    | No file  | `4e39429fc67e`  |
| 449    | No file  | `4e39429fc67e`  |
| 435    | No file  | `4e39429fc67e`  |

<!-- versions:end -->

## Companion Files

| File                           | Required | Role                                                                             |
| ------------------------------ | -------- | -------------------------------------------------------------------------------- |
| `worldmaphousedecooffset.dbss` | Optional | `key -> (data_offset, data_size)` of every row. The rows can be walked without it |
| `languagedata_en.loc`          | Optional | Building names, LOC type 6                                                       |

All multi-byte values are little-endian.

## Layout 2

### File Layout

No `PABR` magic and no string table: a row count, then the rows back to
back to the end of the file.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 16 bytes + model name)

| Offset                       | Type | Field                 | Notes                                                                       |
| ---------------------------- | ---- | --------------------- | --------------------------------------------------------------------------- |
| `+0x00`                      | u16  | character_key         | Building character, each key once                                           |
| `+0x02`                      | u16  | character_key_dup     | Equals `character_key` on every row. The index file points here             |
| `+0x04`                      | str8 | world_map_object_file | World map model name without extension (`Worldmap_Guild_Citadel_C`)         |
| `world_map_object_file+0x00` | u32  | object_change_level   | `1` on every row                                                            |

### `worldmaphousedecooffset.dbss`

| Offset  | Type              | Field | Notes                                |
| ------- | ----------------- | ----- | ------------------------------------ |
| `+0x00` | u32               | count | Equals the `worldmaphousedeco.dbss` count |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer, see Offset Row |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes |
| ------- | ---- | ----------- | ----- |
| `+0x00` | u16  | key         | `character_key` of the row it points at |
| `+0x02` | u32  | data_offset | Row start + 2, at `character_key_dup` |
| `+0x06` | u32  | data_size   | The row without its leading key |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. Each index
row points at the row with its key.

## Layout 1

The key is stored once. `data_offset` of the index points at the row start
here, and `data_size` counts the key.

### Row (variable: 14 bytes + model name)

| Offset                       | Type | Field                 | Notes |
| ---------------------------- | ---- | --------------------- | ----- |
| `+0x00`                      | u16  | character_key         |       |
| `+0x02`                      | str8 | world_map_object_file |       |
| `world_map_object_file+0x00` | u32  | object_change_level   |       |

## Field Names

The names are those of the `.bss` form. The `WorlmapHouse_Table` sheet (sic)
of the version 1784 server datasheets has the columns `CharacterKey`,
`ObjectChangeLevel` and `WorldMapObjectFile`, and all five rows of the
client 1784 file equal it.
