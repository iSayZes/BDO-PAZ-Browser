# `itemscore.dbss` Format

## Purpose

The items that add Shadow Arena rank points, as a fixed number of points or
as a rate. The file has 6 rows on client 1784, items 725501 to 725506, and
is gone from client 2923.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records      | Row bytes |
| ------ | -------------- | ---------------------- | ----- | ------------ | --------- |
| 2      | 1346 and later | `itemscore.dbss`       | 100   | 6 Row        | 16        |
| 2      | 1346 and later | `itemscoreoffset.dbss` | 76    | 6 Offset Row | 12        |
| 1      | 1304 to 1341   | `itemscore.dbss`       | 76    | 6 Row        | 12        |
| 1      | 1304 to 1341   | `itemscoreoffset.dbss` | 76    | 6 Offset Row | 12        |

| Layout | File                   | Known          | Unknown    |
| ------ | ---------------------- | -------------- | ---------- |
| 2      | `itemscore.dbss`       | 100 B (100.0%) | 0 B (0.0%) |
| 2      | `itemscoreoffset.dbss` | 76 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemscore.dbss`       | 76 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemscoreoffset.dbss` | 76 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `0db978f57dbf`  |
| 3561   | No file  | `0db978f57dbf`  |
| 3537   | No file  | `0db978f57dbf`  |
| 3483   | No file  | `0db978f57dbf`  |
| 3482   | No file  | `0db978f57dbf`  |
| 3474   | No file  | `0db978f57dbf`  |
| 3473   | No file  | `0db978f57dbf`  |
| 3464   | No file  | `0db978f57dbf`  |
| 3458   | No file  | `0db978f57dbf`  |
| 3454   | No file  | `0db978f57dbf`  |
| 3444   | No file  | `0db978f57dbf`  |
| 3435   | No file  | `0db978f57dbf`  |
| 3426   | No file  | `0db978f57dbf`  |
| 3418   | No file  | `0db978f57dbf`  |
| 3412   | No file  | `0db978f57dbf`  |
| 3402   | No file  | `0db978f57dbf`  |
| 3396   | No file  | `0db978f57dbf`  |
| 3387   | No file  | `0db978f57dbf`  |
| 3381   | No file  | `0db978f57dbf`  |
| 3373   | No file  | `0db978f57dbf`  |
| 3364   | No file  | `0db978f57dbf`  |
| 3356   | No file  | `0db978f57dbf`  |
| 3349   | No file  | `0db978f57dbf`  |
| 3342   | No file  | `0db978f57dbf`  |
| 3335   | No file  | `0db978f57dbf`  |
| 3326   | No file  | `0db978f57dbf`  |
| 3321   | No file  | `0db978f57dbf`  |
| 3314   | No file  | `0db978f57dbf`  |
| 3303   | No file  | `0db978f57dbf`  |
| 3302   | No file  | `0db978f57dbf`  |
| 3293   | No file  | `0db978f57dbf`  |
| 3283   | No file  | `0db978f57dbf`  |
| 3275   | No file  | `0db978f57dbf`  |
| 3267   | No file  | `0db978f57dbf`  |
| 3258   | No file  | `0db978f57dbf`  |
| 3251   | No file  | `0db978f57dbf`  |
| 3242   | No file  | `0db978f57dbf`  |
| 3235   | No file  | `0db978f57dbf`  |
| 3229   | No file  | `0db978f57dbf`  |
| 3212   | No file  | `0db978f57dbf`  |
| 3203   | No file  | `0db978f57dbf`  |
| 3193   | No file  | `0db978f57dbf`  |
| 3186   | No file  | `0db978f57dbf`  |
| 3177   | No file  | `0db978f57dbf`  |
| 3169   | No file  | `0db978f57dbf`  |
| 3158   | No file  | `0db978f57dbf`  |
| 3151   | No file  | `0db978f57dbf`  |
| 3144   | No file  | `0db978f57dbf`  |
| 3133   | No file  | `0db978f57dbf`  |
| 3125   | No file  | `0db978f57dbf`  |
| 3118   | No file  | `0db978f57dbf`  |
| 3111   | No file  | `0db978f57dbf`  |
| 3103   | No file  | `0db978f57dbf`  |
| 3095   | No file  | `0db978f57dbf`  |
| 3086   | No file  | `0db978f57dbf`  |
| 3072   | No file  | `0db978f57dbf`  |
| 3062   | No file  | `0db978f57dbf`  |
| 3052   | No file  | `0db978f57dbf`  |
| 3045   | No file  | `0db978f57dbf`  |
| 3037   | No file  | `0db978f57dbf`  |
| 3030   | No file  | `0db978f57dbf`  |
| 3021   | No file  | `0db978f57dbf`  |
| 3012   | No file  | `0db978f57dbf`  |
| 3002   | No file  | `0db978f57dbf`  |
| 2995   | No file  | `0db978f57dbf`  |
| 2987   | No file  | `0db978f57dbf`  |
| 2978   | No file  | `0db978f57dbf`  |
| 2970   | No file  | `0db978f57dbf`  |
| 2959   | No file  | `0db978f57dbf`  |
| 2951   | No file  | `0db978f57dbf`  |
| 2942   | No file  | `0db978f57dbf`  |
| 2935   | No file  | `0db978f57dbf`  |
| 2932   | No file  | `0db978f57dbf`  |
| 2923   | No file  | `0db978f57dbf`  |
| 2919   | Layout 2 | `0db978f57dbf`  |
| 2907   | Layout 2 | `0db978f57dbf`  |
| 2900   | Layout 2 | `0db978f57dbf`  |
| 2891   | Layout 2 | `0db978f57dbf`  |
| 2882   | Layout 2 | `0db978f57dbf`  |
| 2872   | Layout 2 | `0db978f57dbf`  |
| 2863   | Layout 2 | `0db978f57dbf`  |
| 2855   | Layout 2 | `0db978f57dbf`  |
| 2849   | Layout 2 | `0db978f57dbf`  |
| 2844   | Layout 2 | `0db978f57dbf`  |
| 2834   | Layout 2 | `0db978f57dbf`  |
| 2825   | Layout 2 | `0db978f57dbf`  |
| 2819   | Layout 2 | `0db978f57dbf`  |
| 2811   | Layout 2 | `0db978f57dbf`  |
| 2803   | Layout 2 | `0db978f57dbf`  |
| 2794   | Layout 2 | `0db978f57dbf`  |
| 2783   | Layout 2 | `0db978f57dbf`  |
| 2774   | Layout 2 | `0db978f57dbf`  |
| 2765   | Layout 2 | `0db978f57dbf`  |
| 2756   | Layout 2 | `0db978f57dbf`  |
| 2750   | Layout 2 | `0db978f57dbf`  |
| 2743   | Layout 2 | `0db978f57dbf`  |
| 2736   | Layout 2 | `0db978f57dbf`  |
| 2726   | Layout 2 | `0db978f57dbf`  |
| 2717   | Layout 2 | `0db978f57dbf`  |
| 2709   | Layout 2 | `0db978f57dbf`  |
| 2703   | Layout 2 | `0db978f57dbf`  |
| 2695   | Layout 2 | `0db978f57dbf`  |
| 2684   | Layout 2 | `0db978f57dbf`  |
| 2672   | Layout 2 | `0db978f57dbf`  |
| 2665   | Layout 2 | `0db978f57dbf`  |
| 2657   | Layout 2 | `0db978f57dbf`  |
| 2649   | Layout 2 | `0db978f57dbf`  |
| 2644   | Layout 2 | `0db978f57dbf`  |
| 2637   | Layout 2 | `0db978f57dbf`  |
| 2629   | Layout 2 | `0db978f57dbf`  |
| 2619   | Layout 2 | `0db978f57dbf`  |
| 2612   | Layout 2 | `0db978f57dbf`  |
| 2606   | Layout 2 | `0db978f57dbf`  |
| 2602   | Layout 2 | `0db978f57dbf`  |
| 2601   | Layout 2 | `0db978f57dbf`  |
| 2592   | Layout 2 | `0db978f57dbf`  |
| 2583   | Layout 2 | `0db978f57dbf`  |
| 2575   | Layout 2 | `0db978f57dbf`  |
| 2567   | Layout 2 | `0db978f57dbf`  |
| 2560   | Layout 2 | `0db978f57dbf`  |
| 2553   | Layout 2 | `0db978f57dbf`  |
| 2545   | Layout 2 | `0db978f57dbf`  |
| 2538   | Layout 2 | `0db978f57dbf`  |
| 2529   | Layout 2 | `0db978f57dbf`  |
| 2519   | Layout 2 | `0db978f57dbf`  |
| 2513   | Layout 2 | `0db978f57dbf`  |
| 2510   | Layout 2 | `0db978f57dbf`  |
| 2507   | Layout 2 | `0db978f57dbf`  |
| 2503   | Layout 2 | `0db978f57dbf`  |
| 2498   | Layout 2 | `0db978f57dbf`  |
| 2492   | Layout 2 | `0db978f57dbf`  |
| 2487   | Layout 2 | `0db978f57dbf`  |
| 2480   | Layout 2 | `0db978f57dbf`  |
| 2474   | Layout 2 | `0db978f57dbf`  |
| 2468   | Layout 2 | `0db978f57dbf`  |
| 2460   | Layout 2 | `0db978f57dbf`  |
| 2453   | Layout 2 | `0db978f57dbf`  |
| 2444   | Layout 2 | `0db978f57dbf`  |
| 2438   | Layout 2 | `0db978f57dbf`  |
| 2434   | Layout 2 | `0db978f57dbf`  |
| 2429   | Layout 2 | `0db978f57dbf`  |
| 2421   | Layout 2 | `0db978f57dbf`  |
| 2414   | Layout 2 | `0db978f57dbf`  |
| 2407   | Layout 2 | `0db978f57dbf`  |
| 2401   | Layout 2 | `0db978f57dbf`  |
| 2397   | Layout 2 | `0db978f57dbf`  |
| 2393   | Layout 2 | `0db978f57dbf`  |
| 2384   | Layout 2 | `0db978f57dbf`  |
| 2378   | Layout 2 | `0db978f57dbf`  |
| 2372   | Layout 2 | `0db978f57dbf`  |
| 2358   | Layout 2 | `0db978f57dbf`  |
| 2352   | Layout 2 | `0db978f57dbf`  |
| 2347   | Layout 2 | `0db978f57dbf`  |
| 2343   | Layout 2 | `0db978f57dbf`  |
| 2335   | Layout 2 | `0db978f57dbf`  |
| 2327   | Layout 2 | `0db978f57dbf`  |
| 2324   | Layout 2 | `0db978f57dbf`  |
| 2319   | Layout 2 | `0db978f57dbf`  |
| 2313   | Layout 2 | `0db978f57dbf`  |
| 2308   | Layout 2 | `0db978f57dbf`  |
| 2302   | Layout 2 | `0db978f57dbf`  |
| 2295   | Layout 2 | `0db978f57dbf`  |
| 2290   | Layout 2 | `0db978f57dbf`  |
| 2284   | Layout 2 | `0db978f57dbf`  |
| 2276   | Layout 2 | `0db978f57dbf`  |
| 2269   | Layout 2 | `0db978f57dbf`  |
| 2259   | Layout 2 | `0db978f57dbf`  |
| 2250   | Layout 2 | `0db978f57dbf`  |
| 2243   | Layout 2 | `0db978f57dbf`  |
| 2235   | Layout 2 | `0db978f57dbf`  |
| 2229   | Layout 2 | `0db978f57dbf`  |
| 2224   | Layout 2 | `0db978f57dbf`  |
| 2218   | Layout 2 | `0db978f57dbf`  |
| 2215   | Layout 2 | `0db978f57dbf`  |
| 2207   | Layout 2 | `0db978f57dbf`  |
| 2203   | Layout 2 | `0db978f57dbf`  |
| 2196   | Layout 2 | `0db978f57dbf`  |
| 2192   | Layout 2 | `0db978f57dbf`  |
| 2189   | Layout 2 | `0db978f57dbf`  |
| 2183   | Layout 2 | `0db978f57dbf`  |
| 2179   | Layout 2 | `0db978f57dbf`  |
| 2171   | Layout 2 | `0db978f57dbf`  |
| 2163   | Layout 2 | `0db978f57dbf`  |
| 2156   | Layout 2 | `0db978f57dbf`  |
| 2151   | Layout 2 | `0db978f57dbf`  |
| 2147   | Layout 2 | `0db978f57dbf`  |
| 2142   | Layout 2 | `0db978f57dbf`  |
| 2138   | Layout 2 | `0db978f57dbf`  |
| 2134   | Layout 2 | `0db978f57dbf`  |
| 2130   | Layout 2 | `0db978f57dbf`  |
| 2122   | Layout 2 | `0db978f57dbf`  |
| 2107   | Layout 2 | `0db978f57dbf`  |
| 2098   | Layout 2 | `0db978f57dbf`  |
| 2089   | Layout 2 | `0db978f57dbf`  |
| 2081   | Layout 2 | `0db978f57dbf`  |
| 2073   | Layout 2 | `0db978f57dbf`  |
| 2067   | Layout 2 | `0db978f57dbf`  |
| 2063   | Layout 2 | `0db978f57dbf`  |
| 2059   | Layout 2 | `0db978f57dbf`  |
| 2052   | Layout 2 | `0db978f57dbf`  |
| 2044   | Layout 2 | `0db978f57dbf`  |
| 2039   | Layout 2 | `0db978f57dbf`  |
| 2032   | Layout 2 | `0db978f57dbf`  |
| 2025   | Layout 2 | `0db978f57dbf`  |
| 2011   | Layout 2 | `0db978f57dbf`  |
| 2005   | Layout 2 | `0db978f57dbf`  |
| 2000   | Layout 2 | `0db978f57dbf`  |
| 1996   | Layout 2 | `0db978f57dbf`  |
| 1991   | Layout 2 | `0db978f57dbf`  |
| 1985   | Layout 2 | `0db978f57dbf`  |
| 1980   | Layout 2 | `0db978f57dbf`  |
| 1969   | Layout 2 | `0db978f57dbf`  |
| 1964   | Layout 2 | `0db978f57dbf`  |
| 1958   | Layout 2 | `0db978f57dbf`  |
| 1950   | Layout 2 | `0db978f57dbf`  |
| 1945   | Layout 2 | `0db978f57dbf`  |
| 1937   | Layout 2 | `0db978f57dbf`  |
| 1933   | Layout 2 | `0db978f57dbf`  |
| 1927   | Layout 2 | `0db978f57dbf`  |
| 1921   | Layout 2 | `0db978f57dbf`  |
| 1914   | Layout 2 | `0db978f57dbf`  |
| 1908   | Layout 2 | `0db978f57dbf`  |
| 1897   | Layout 2 | `0db978f57dbf`  |
| 1892   | Layout 2 | `0db978f57dbf`  |
| 1886   | Layout 2 | `0db978f57dbf`  |
| 1881   | Layout 2 | `0db978f57dbf`  |
| 1871   | Layout 2 | `0db978f57dbf`  |
| 1866   | Layout 2 | `0db978f57dbf`  |
| 1862   | Layout 2 | `0db978f57dbf`  |
| 1854   | Layout 2 | `0db978f57dbf`  |
| 1846   | Layout 2 | `0db978f57dbf`  |
| 1838   | Layout 2 | `0db978f57dbf`  |
| 1832   | Layout 2 | `0db978f57dbf`  |
| 1826   | Layout 2 | `0db978f57dbf`  |
| 1822   | Layout 2 | `0db978f57dbf`  |
| 1818   | Layout 2 | `0db978f57dbf`  |
| 1804   | Layout 2 | `0db978f57dbf`  |
| 1794   | Layout 2 | `0db978f57dbf`  |
| 1790   | Layout 2 | `0db978f57dbf`  |
| 1784   | Layout 2 | `0db978f57dbf`  |
| 1774   | Layout 2 | `0db978f57dbf`  |
| 1771   | Layout 2 | `0db978f57dbf`  |
| 1762   | Layout 2 | `0db978f57dbf`  |
| 1759   | Layout 2 | `0db978f57dbf`  |
| 1754   | Layout 2 | `0db978f57dbf`  |
| 1749   | Layout 2 | `0db978f57dbf`  |
| 1743   | Layout 2 | `0db978f57dbf`  |
| 1737   | Layout 2 | `0db978f57dbf`  |
| 1731   | Layout 2 | `0db978f57dbf`  |
| 1725   | Layout 2 | `0db978f57dbf`  |
| 1717   | Layout 2 | `0db978f57dbf`  |
| 1710   | Layout 2 | `0db978f57dbf`  |
| 1704   | Layout 2 | `0db978f57dbf`  |
| 1698   | Layout 2 | `0db978f57dbf`  |
| 1690   | Layout 2 | `0db978f57dbf`  |
| 1685   | Layout 2 | `0db978f57dbf`  |
| 1680   | Layout 2 | `0db978f57dbf`  |
| 1674   | Layout 2 | `0db978f57dbf`  |
| 1668   | Layout 2 | `0db978f57dbf`  |
| 1659   | Layout 2 | `0db978f57dbf`  |
| 1649   | Layout 2 | `0db978f57dbf`  |
| 1642   | Layout 2 | `0db978f57dbf`  |
| 1636   | Layout 2 | `0db978f57dbf`  |
| 1628   | Layout 2 | `0db978f57dbf`  |
| 1622   | Layout 2 | `0db978f57dbf`  |
| 1614   | Layout 2 | `0db978f57dbf`  |
| 1608   | Layout 2 | `0db978f57dbf`  |
| 1602   | Layout 2 | `0db978f57dbf`  |
| 1598   | Layout 2 | `0db978f57dbf`  |
| 1594   | Layout 2 | `0db978f57dbf`  |
| 1590   | Layout 2 | `0db978f57dbf`  |
| 1587   | Layout 2 | `0db978f57dbf`  |
| 1584   | Layout 2 | `0db978f57dbf`  |
| 1579   | Layout 2 | `0db978f57dbf`  |
| 1572   | Layout 2 | `0db978f57dbf`  |
| 1565   | Layout 2 | `0db978f57dbf`  |
| 1559   | Layout 2 | `0db978f57dbf`  |
| 1554   | Layout 2 | `0db978f57dbf`  |
| 1547   | Layout 2 | `0db978f57dbf`  |
| 1537   | Layout 2 | `0db978f57dbf`  |
| 1529   | Layout 2 | `0db978f57dbf`  |
| 1524   | Layout 2 | `0db978f57dbf`  |
| 1519   | Layout 2 | `0db978f57dbf`  |
| 1509   | Layout 2 | `0db978f57dbf`  |
| 1506   | Layout 2 | `0db978f57dbf`  |
| 1504   | Layout 2 | `0db978f57dbf`  |
| 1500   | Layout 2 | `0db978f57dbf`  |
| 1493   | Layout 2 | `0db978f57dbf`  |
| 1489   | Layout 2 | `0db978f57dbf`  |
| 1485   | Layout 2 | `0db978f57dbf`  |
| 1481   | Layout 2 | `0db978f57dbf`  |
| 1474   | Layout 2 | `0db978f57dbf`  |
| 1466   | Layout 2 | `0db978f57dbf`  |
| 1462   | Layout 2 | `0db978f57dbf`  |
| 1459   | Layout 2 | `0db978f57dbf`  |
| 1453   | Layout 2 | `0db978f57dbf`  |
| 1450   | Layout 2 | `0db978f57dbf`  |
| 1445   | Layout 2 | `0db978f57dbf`  |
| 1439   | Layout 2 | `0db978f57dbf`  |
| 1433   | Layout 2 | `0db978f57dbf`  |
| 1430   | Layout 2 | `0db978f57dbf`  |
| 1426   | Layout 2 | `0db978f57dbf`  |
| 1421   | Layout 2 | `0db978f57dbf`  |
| 1417   | Layout 2 | `0db978f57dbf`  |
| 1416   | Layout 2 | `0db978f57dbf`  |
| 1409   | Layout 2 | `0db978f57dbf`  |
| 1405   | Layout 2 | `0db978f57dbf`  |
| 1401   | Layout 2 | `0db978f57dbf`  |
| 1396   | Layout 2 | `0db978f57dbf`  |
| 1391   | Layout 2 | `0db978f57dbf`  |
| 1390   | Layout 2 | `0db978f57dbf`  |
| 1386   | Layout 2 | `0db978f57dbf`  |
| 1381   | Layout 2 | `0db978f57dbf`  |
| 1379   | Layout 2 | `0db978f57dbf`  |
| 1372   | Layout 2 | `0db978f57dbf`  |
| 1366   | Layout 2 | `0db978f57dbf`  |
| 1364   | Layout 2 | `0db978f57dbf`  |
| 1363   | Layout 2 | `0db978f57dbf`  |
| 1360   | Layout 2 | `0db978f57dbf`  |
| 1358   | Layout 2 | `0db978f57dbf`  |
| 1355   | Layout 2 | `0db978f57dbf`  |
| 1351   | Layout 2 | `0db978f57dbf`  |
| 1348   | Layout 2 | `0db978f57dbf`  |
| 1346   | Layout 2 | `0db978f57dbf`  |
| 1341   | Layout 1 | `0db978f57dbf`  |
| 1340   | Layout 1 | `0db978f57dbf`  |
| 1338   | Layout 1 | `0db978f57dbf`  |
| 1335   | Layout 1 | `0db978f57dbf`  |
| 1333   | Layout 1 | `0db978f57dbf`  |
| 1329   | Layout 1 | `0db978f57dbf`  |
| 1327   | Layout 1 | `0db978f57dbf`  |
| 1324   | Layout 1 | `0db978f57dbf`  |
| 1321   | Layout 1 | `0db978f57dbf`  |
| 1319   | Layout 1 | `0db978f57dbf`  |
| 1318   | Layout 1 | `0db978f57dbf`  |
| 1316   | Layout 1 | `0db978f57dbf`  |
| 1313   | Layout 1 | `0db978f57dbf`  |
| 1311   | Layout 1 | `0db978f57dbf`  |
| 1309   | Layout 1 | `0db978f57dbf`  |
| 1304   | Layout 1 | `0db978f57dbf`  |
| 1292   | No file  | `0db978f57dbf`  |
| 1286   | No file  | `0db978f57dbf`  |
| 1280   | No file  | `0db978f57dbf`  |
| 1276   | No file  | `0db978f57dbf`  |
| 1267   | No file  | `0db978f57dbf`  |
| 1261   | No file  | `0db978f57dbf`  |
| 1256   | No file  | `0db978f57dbf`  |
| 1250   | No file  | `0db978f57dbf`  |
| 1246   | No file  | `0db978f57dbf`  |
| 1239   | No file  | `0db978f57dbf`  |
| 1230   | No file  | `0db978f57dbf`  |
| 1226   | No file  | `0db978f57dbf`  |
| 1220   | No file  | `0db978f57dbf`  |
| 1217   | No file  | `0db978f57dbf`  |
| 1211   | No file  | `0db978f57dbf`  |
| 1210   | No file  | `0db978f57dbf`  |
| 1208   | No file  | `0db978f57dbf`  |
| 1203   | No file  | `0db978f57dbf`  |
| 1197   | No file  | `0db978f57dbf`  |
| 1194   | No file  | `0db978f57dbf`  |
| 1192   | No file  | `0db978f57dbf`  |
| 1187   | No file  | `0db978f57dbf`  |
| 1183   | No file  | `0db978f57dbf`  |
| 1177   | No file  | `0db978f57dbf`  |
| 1173   | No file  | `0db978f57dbf`  |
| 1167   | No file  | `0db978f57dbf`  |
| 1164   | No file  | `0db978f57dbf`  |
| 1156   | No file  | `0db978f57dbf`  |
| 1149   | No file  | `0db978f57dbf`  |
| 1144   | No file  | `0db978f57dbf`  |
| 1137   | No file  | `0db978f57dbf`  |
| 1132   | No file  | `0db978f57dbf`  |
| 1127   | No file  | `0db978f57dbf`  |
| 1122   | No file  | `0db978f57dbf`  |
| 1118   | No file  | `0db978f57dbf`  |
| 1114   | No file  | `0db978f57dbf`  |
| 1109   | No file  | `0db978f57dbf`  |
| 1102   | No file  | `0db978f57dbf`  |
| 1096   | No file  | `0db978f57dbf`  |
| 1088   | No file  | `0db978f57dbf`  |
| 1081   | No file  | `0db978f57dbf`  |
| 1076   | No file  | `0db978f57dbf`  |
| 1069   | No file  | `0db978f57dbf`  |
| 1064   | No file  | `0db978f57dbf`  |
| 1058   | No file  | `0db978f57dbf`  |
| 1051   | No file  | `0db978f57dbf`  |
| 1044   | No file  | `0db978f57dbf`  |
| 1036   | No file  | `0db978f57dbf`  |
| 1026   | No file  | `0db978f57dbf`  |
| 1016   | No file  | `0db978f57dbf`  |
| 1009   | No file  | `0db978f57dbf`  |
| 1005   | No file  | `0db978f57dbf`  |
| 1000   | No file  | `0db978f57dbf`  |
| 998    | No file  | `0db978f57dbf`  |
| 990    | No file  | `0db978f57dbf`  |
| 979    | No file  | `0db978f57dbf`  |
| 972    | No file  | `0db978f57dbf`  |
| 963    | No file  | `0db978f57dbf`  |
| 955    | No file  | `0db978f57dbf`  |
| 946    | No file  | `0db978f57dbf`  |
| 938    | No file  | `0db978f57dbf`  |
| 927    | No file  | `0db978f57dbf`  |
| 911    | No file  | `0db978f57dbf`  |
| 904    | No file  | `0db978f57dbf`  |
| 899    | No file  | `0db978f57dbf`  |
| 894    | No file  | `0db978f57dbf`  |
| 885    | No file  | `0db978f57dbf`  |
| 879    | No file  | `0db978f57dbf`  |
| 872    | No file  | `0db978f57dbf`  |
| 864    | No file  | `0db978f57dbf`  |
| 855    | No file  | `0db978f57dbf`  |
| 853    | No file  | `0db978f57dbf`  |
| 845    | No file  | `0db978f57dbf`  |
| 837    | No file  | `0db978f57dbf`  |
| 829    | No file  | `0db978f57dbf`  |
| 822    | No file  | `0db978f57dbf`  |
| 814    | No file  | `0db978f57dbf`  |
| 805    | No file  | `0db978f57dbf`  |
| 794    | No file  | `0db978f57dbf`  |
| 787    | No file  | `0db978f57dbf`  |
| 780    | No file  | `0db978f57dbf`  |
| 771    | No file  | `0db978f57dbf`  |
| 760    | No file  | `0db978f57dbf`  |
| 748    | No file  | `0db978f57dbf`  |
| 741    | No file  | `0db978f57dbf`  |
| 736    | No file  | `0db978f57dbf`  |
| 731    | No file  | `0db978f57dbf`  |
| 723    | No file  | `0db978f57dbf`  |
| 711    | No file  | `0db978f57dbf`  |
| 707    | No file  | `0db978f57dbf`  |
| 697    | No file  | `0db978f57dbf`  |
| 689    | No file  | `0db978f57dbf`  |
| 683    | No file  | `0db978f57dbf`  |
| 678    | No file  | `0db978f57dbf`  |
| 670    | No file  | `0db978f57dbf`  |
| 661    | No file  | `0db978f57dbf`  |
| 656    | No file  | `0db978f57dbf`  |
| 652    | No file  | `0db978f57dbf`  |
| 643    | No file  | `0db978f57dbf`  |
| 637    | No file  | `0db978f57dbf`  |
| 630    | No file  | `0db978f57dbf`  |
| 627    | No file  | `0db978f57dbf`  |
| 621    | No file  | `0db978f57dbf`  |
| 617    | No file  | `0db978f57dbf`  |
| 615    | No file  | `0db978f57dbf`  |
| 606    | No file  | `0db978f57dbf`  |
| 599    | No file  | `0db978f57dbf`  |
| 592    | No file  | `0db978f57dbf`  |
| 586    | No file  | `0db978f57dbf`  |
| 577    | No file  | `0db978f57dbf`  |
| 569    | No file  | `0db978f57dbf`  |
| 561    | No file  | `0db978f57dbf`  |
| 554    | No file  | `0db978f57dbf`  |
| 542    | No file  | `0db978f57dbf`  |
| 532    | No file  | `0db978f57dbf`  |
| 531    | No file  | `0db978f57dbf`  |
| 526    | No file  | `0db978f57dbf`  |
| 521    | No file  | `0db978f57dbf`  |
| 517    | No file  | `0db978f57dbf`  |
| 510    | No file  | `0db978f57dbf`  |
| 508    | No file  | `0db978f57dbf`  |
| 504    | No file  | `0db978f57dbf`  |
| 497    | No file  | `0db978f57dbf`  |
| 491    | No file  | `0db978f57dbf`  |
| 485    | No file  | `0db978f57dbf`  |
| 478    | No file  | `0db978f57dbf`  |
| 472    | No file  | `0db978f57dbf`  |
| 466    | No file  | `0db978f57dbf`  |
| 457    | No file  | `0db978f57dbf`  |
| 452    | No file  | `0db978f57dbf`  |
| 449    | No file  | `0db978f57dbf`  |
| 435    | No file  | `0db978f57dbf`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                                                                                 |
| ---------------------- | -------- | ---------------------------------------------------------------------------------------------------- |
| `itemscoreoffset.dbss` | Optional | `item_key -> (data_offset, data_size)` of every row. The rows are fixed size and are read without it |
| `languagedata_en.loc`  | Optional | Item names (type 0)                                                                                  |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type       | Field | Notes                              |
| ------- | ---------- | ----- | ---------------------------------- |
| `+0x00` | u32        | count | Number of rows: `6` on client 1784 |
| `+0x04` | Row[count] | rows  | See Row                            |

### Row (16 bytes)

| Offset  | Type | Field               | Notes                                                                              |
| ------- | ---- | ------------------- | ---------------------------------------------------------------------------------- |
| `+0x00` | u32  | item_key            | `ItemKey`: `725501` to `725506`                                                    |
| `+0x04` | u32  | item_key_dup        | Equals `item_key` on every row                                                     |
| `+0x08` | u32  | add_rank_point      | `AddRankPoint`: `1`, `3`, `10`, `30`, `100`, and `0` on item 725506                |
| `+0x0C` | u32  | add_rank_point_rate | `AddRankPointRate`: `100000` on item 725506, `0` on the others, `1,000,000` = 100% |

### `itemscoreoffset.dbss`

Bare offset table into `itemscore.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                             |
| ------- | ----------------- | ----- | --------------------------------- |
| `+0x00` | u32               | count | Equals the `itemscore.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                    |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                               |
| ------- | ---- | ----------- | --------------------------------------------------- |
| `+0x00` | u32  | item_key    | Item of the row it points at                        |
| `+0x04` | u32  | data_offset | Offset of `item_key_dup`, past the first `item_key` |
| `+0x08` | u32  | data_size   | `12`, the row without its first `item_key`          |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`.

The index rows are in another order than the rows they point at.

## Layout 1

The row holds the item key once, so `data_offset` points at the row start.

### Row (12 bytes)

| Offset  | Type | Field               | Notes                                                                     |
| ------- | ---- | ------------------- | ------------------------------------------------------------------------- |
| `+0x00` | u32  | item_key            | `1` to `3` on clients 1304 to 1316, `725501` to `725506` from client 1318 |
| `+0x04` | u32  | add_rank_point      |                                                                           |
| `+0x08` | u32  | add_rank_point_rate |                                                                           |

## Field Names

The names are the columns of the `SA_RankPointItem_Table` sheet of the
version 1784 server datasheets. All 6 rows equal the sheet.

## Notes

- LOC type 0 of client 1784 has no name for the six items.
- The handler (`_dbss/itemscore/`) shows one row per item.
