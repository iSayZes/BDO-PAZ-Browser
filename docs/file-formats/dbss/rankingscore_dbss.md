# `rankingscore.dbss` Format

## Purpose

The rank points a Shadow Arena player gets per final rank, alone and in a
team. Clients 1774 to 2919 ship both files with a count of `0`, and they are
gone from client 2923.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records       | Row bytes |
| ------ | -------------- | ------------------------- | ----- | ------------- | --------- |
| 4      | 1346 and later | `rankingscore.dbss`       | 4     | -             | -         |
| 4      | 1346 and later | `rankingscoreoffset.dbss` | 4     | -             | -         |
| 3      | 1329 to 1341   | `rankingscore.dbss`       | 804   | 50 Row        | 16        |
| 3      | 1329 to 1341   | `rankingscoreoffset.dbss` | 604   | 50 Offset Row | 12        |
| 2      | 1318 to 1327   | `rankingscore.dbss`       | 604   | 50 Row        | 12        |
| 2      | 1318 to 1327   | `rankingscoreoffset.dbss` | 604   | 50 Offset Row | 12        |
| 1      | 1304 to 1316   | `rankingscore.dbss`       | 404   | 50 Row        | 8         |
| 1      | 1304 to 1316   | `rankingscoreoffset.dbss` | 604   | 50 Offset Row | 12        |

| Layout | File                      | Known          | Unknown    |
| ------ | ------------------------- | -------------- | ---------- |
| 4      | `rankingscore.dbss`       | 4 B (100.0%)   | 0 B (0.0%) |
| 4      | `rankingscoreoffset.dbss` | 4 B (100.0%)   | 0 B (0.0%) |
| 3      | `rankingscore.dbss`       | 804 B (100.0%) | 0 B (0.0%) |
| 3      | `rankingscoreoffset.dbss` | 604 B (100.0%) | 0 B (0.0%) |
| 2      | `rankingscore.dbss`       | 604 B (100.0%) | 0 B (0.0%) |
| 2      | `rankingscoreoffset.dbss` | 604 B (100.0%) | 0 B (0.0%) |
| 1      | `rankingscore.dbss`       | 404 B (100.0%) | 0 B (0.0%) |
| 1      | `rankingscoreoffset.dbss` | 604 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `723b9ef07b26`  |
| 3561   | No file  | `723b9ef07b26`  |
| 3537   | No file  | `723b9ef07b26`  |
| 3483   | No file  | `723b9ef07b26`  |
| 3482   | No file  | `723b9ef07b26`  |
| 3474   | No file  | `723b9ef07b26`  |
| 3473   | No file  | `723b9ef07b26`  |
| 3464   | No file  | `723b9ef07b26`  |
| 3458   | No file  | `723b9ef07b26`  |
| 3454   | No file  | `723b9ef07b26`  |
| 3444   | No file  | `723b9ef07b26`  |
| 3435   | No file  | `723b9ef07b26`  |
| 3426   | No file  | `723b9ef07b26`  |
| 3418   | No file  | `723b9ef07b26`  |
| 3412   | No file  | `723b9ef07b26`  |
| 3402   | No file  | `723b9ef07b26`  |
| 3396   | No file  | `723b9ef07b26`  |
| 3387   | No file  | `723b9ef07b26`  |
| 3381   | No file  | `723b9ef07b26`  |
| 3373   | No file  | `723b9ef07b26`  |
| 3364   | No file  | `723b9ef07b26`  |
| 3356   | No file  | `723b9ef07b26`  |
| 3349   | No file  | `723b9ef07b26`  |
| 3342   | No file  | `723b9ef07b26`  |
| 3335   | No file  | `723b9ef07b26`  |
| 3326   | No file  | `723b9ef07b26`  |
| 3321   | No file  | `723b9ef07b26`  |
| 3314   | No file  | `723b9ef07b26`  |
| 3303   | No file  | `723b9ef07b26`  |
| 3302   | No file  | `723b9ef07b26`  |
| 3293   | No file  | `723b9ef07b26`  |
| 3283   | No file  | `723b9ef07b26`  |
| 3275   | No file  | `723b9ef07b26`  |
| 3267   | No file  | `723b9ef07b26`  |
| 3258   | No file  | `723b9ef07b26`  |
| 3251   | No file  | `723b9ef07b26`  |
| 3242   | No file  | `723b9ef07b26`  |
| 3235   | No file  | `723b9ef07b26`  |
| 3229   | No file  | `723b9ef07b26`  |
| 3212   | No file  | `723b9ef07b26`  |
| 3203   | No file  | `723b9ef07b26`  |
| 3193   | No file  | `723b9ef07b26`  |
| 3186   | No file  | `723b9ef07b26`  |
| 3177   | No file  | `723b9ef07b26`  |
| 3169   | No file  | `723b9ef07b26`  |
| 3158   | No file  | `723b9ef07b26`  |
| 3151   | No file  | `723b9ef07b26`  |
| 3144   | No file  | `723b9ef07b26`  |
| 3133   | No file  | `723b9ef07b26`  |
| 3125   | No file  | `723b9ef07b26`  |
| 3118   | No file  | `723b9ef07b26`  |
| 3111   | No file  | `723b9ef07b26`  |
| 3103   | No file  | `723b9ef07b26`  |
| 3095   | No file  | `723b9ef07b26`  |
| 3086   | No file  | `723b9ef07b26`  |
| 3072   | No file  | `723b9ef07b26`  |
| 3062   | No file  | `723b9ef07b26`  |
| 3052   | No file  | `723b9ef07b26`  |
| 3045   | No file  | `723b9ef07b26`  |
| 3037   | No file  | `723b9ef07b26`  |
| 3030   | No file  | `723b9ef07b26`  |
| 3021   | No file  | `723b9ef07b26`  |
| 3012   | No file  | `723b9ef07b26`  |
| 3002   | No file  | `723b9ef07b26`  |
| 2995   | No file  | `723b9ef07b26`  |
| 2987   | No file  | `723b9ef07b26`  |
| 2978   | No file  | `723b9ef07b26`  |
| 2970   | No file  | `723b9ef07b26`  |
| 2959   | No file  | `723b9ef07b26`  |
| 2951   | No file  | `723b9ef07b26`  |
| 2942   | No file  | `723b9ef07b26`  |
| 2935   | No file  | `723b9ef07b26`  |
| 2932   | No file  | `723b9ef07b26`  |
| 2923   | No file  | `723b9ef07b26`  |
| 2919   | Layout 4 | `723b9ef07b26`  |
| 2907   | Layout 4 | `723b9ef07b26`  |
| 2900   | Layout 4 | `723b9ef07b26`  |
| 2891   | Layout 4 | `723b9ef07b26`  |
| 2882   | Layout 4 | `723b9ef07b26`  |
| 2872   | Layout 4 | `723b9ef07b26`  |
| 2863   | Layout 4 | `723b9ef07b26`  |
| 2855   | Layout 4 | `723b9ef07b26`  |
| 2849   | Layout 4 | `723b9ef07b26`  |
| 2844   | Layout 4 | `723b9ef07b26`  |
| 2834   | Layout 4 | `723b9ef07b26`  |
| 2825   | Layout 4 | `723b9ef07b26`  |
| 2819   | Layout 4 | `723b9ef07b26`  |
| 2811   | Layout 4 | `723b9ef07b26`  |
| 2803   | Layout 4 | `723b9ef07b26`  |
| 2794   | Layout 4 | `723b9ef07b26`  |
| 2783   | Layout 4 | `723b9ef07b26`  |
| 2774   | Layout 4 | `723b9ef07b26`  |
| 2765   | Layout 4 | `723b9ef07b26`  |
| 2756   | Layout 4 | `723b9ef07b26`  |
| 2750   | Layout 4 | `723b9ef07b26`  |
| 2743   | Layout 4 | `723b9ef07b26`  |
| 2736   | Layout 4 | `723b9ef07b26`  |
| 2726   | Layout 4 | `723b9ef07b26`  |
| 2717   | Layout 4 | `723b9ef07b26`  |
| 2709   | Layout 4 | `723b9ef07b26`  |
| 2703   | Layout 4 | `723b9ef07b26`  |
| 2695   | Layout 4 | `723b9ef07b26`  |
| 2684   | Layout 4 | `723b9ef07b26`  |
| 2672   | Layout 4 | `723b9ef07b26`  |
| 2665   | Layout 4 | `723b9ef07b26`  |
| 2657   | Layout 4 | `723b9ef07b26`  |
| 2649   | Layout 4 | `723b9ef07b26`  |
| 2644   | Layout 4 | `723b9ef07b26`  |
| 2637   | Layout 4 | `723b9ef07b26`  |
| 2629   | Layout 4 | `723b9ef07b26`  |
| 2619   | Layout 4 | `723b9ef07b26`  |
| 2612   | Layout 4 | `723b9ef07b26`  |
| 2606   | Layout 4 | `723b9ef07b26`  |
| 2602   | Layout 4 | `723b9ef07b26`  |
| 2601   | Layout 4 | `723b9ef07b26`  |
| 2592   | Layout 4 | `723b9ef07b26`  |
| 2583   | Layout 4 | `723b9ef07b26`  |
| 2575   | Layout 4 | `723b9ef07b26`  |
| 2567   | Layout 4 | `723b9ef07b26`  |
| 2560   | Layout 4 | `723b9ef07b26`  |
| 2553   | Layout 4 | `723b9ef07b26`  |
| 2545   | Layout 4 | `723b9ef07b26`  |
| 2538   | Layout 4 | `723b9ef07b26`  |
| 2529   | Layout 4 | `723b9ef07b26`  |
| 2519   | Layout 4 | `723b9ef07b26`  |
| 2513   | Layout 4 | `723b9ef07b26`  |
| 2510   | Layout 4 | `723b9ef07b26`  |
| 2507   | Layout 4 | `723b9ef07b26`  |
| 2503   | Layout 4 | `723b9ef07b26`  |
| 2498   | Layout 4 | `723b9ef07b26`  |
| 2492   | Layout 4 | `723b9ef07b26`  |
| 2487   | Layout 4 | `723b9ef07b26`  |
| 2480   | Layout 4 | `723b9ef07b26`  |
| 2474   | Layout 4 | `723b9ef07b26`  |
| 2468   | Layout 4 | `723b9ef07b26`  |
| 2460   | Layout 4 | `723b9ef07b26`  |
| 2453   | Layout 4 | `723b9ef07b26`  |
| 2444   | Layout 4 | `723b9ef07b26`  |
| 2438   | Layout 4 | `723b9ef07b26`  |
| 2434   | Layout 4 | `723b9ef07b26`  |
| 2429   | Layout 4 | `723b9ef07b26`  |
| 2421   | Layout 4 | `723b9ef07b26`  |
| 2414   | Layout 4 | `723b9ef07b26`  |
| 2407   | Layout 4 | `723b9ef07b26`  |
| 2401   | Layout 4 | `723b9ef07b26`  |
| 2397   | Layout 4 | `723b9ef07b26`  |
| 2393   | Layout 4 | `723b9ef07b26`  |
| 2384   | Layout 4 | `723b9ef07b26`  |
| 2378   | Layout 4 | `723b9ef07b26`  |
| 2372   | Layout 4 | `723b9ef07b26`  |
| 2358   | Layout 4 | `723b9ef07b26`  |
| 2352   | Layout 4 | `723b9ef07b26`  |
| 2347   | Layout 4 | `723b9ef07b26`  |
| 2343   | Layout 4 | `723b9ef07b26`  |
| 2335   | Layout 4 | `723b9ef07b26`  |
| 2327   | Layout 4 | `723b9ef07b26`  |
| 2324   | Layout 4 | `723b9ef07b26`  |
| 2319   | Layout 4 | `723b9ef07b26`  |
| 2313   | Layout 4 | `723b9ef07b26`  |
| 2308   | Layout 4 | `723b9ef07b26`  |
| 2302   | Layout 4 | `723b9ef07b26`  |
| 2295   | Layout 4 | `723b9ef07b26`  |
| 2290   | Layout 4 | `723b9ef07b26`  |
| 2284   | Layout 4 | `723b9ef07b26`  |
| 2276   | Layout 4 | `723b9ef07b26`  |
| 2269   | Layout 4 | `723b9ef07b26`  |
| 2259   | Layout 4 | `723b9ef07b26`  |
| 2250   | Layout 4 | `723b9ef07b26`  |
| 2243   | Layout 4 | `723b9ef07b26`  |
| 2235   | Layout 4 | `723b9ef07b26`  |
| 2229   | Layout 4 | `723b9ef07b26`  |
| 2224   | Layout 4 | `723b9ef07b26`  |
| 2218   | Layout 4 | `723b9ef07b26`  |
| 2215   | Layout 4 | `723b9ef07b26`  |
| 2207   | Layout 4 | `723b9ef07b26`  |
| 2203   | Layout 4 | `723b9ef07b26`  |
| 2196   | Layout 4 | `723b9ef07b26`  |
| 2192   | Layout 4 | `723b9ef07b26`  |
| 2189   | Layout 4 | `723b9ef07b26`  |
| 2183   | Layout 4 | `723b9ef07b26`  |
| 2179   | Layout 4 | `723b9ef07b26`  |
| 2171   | Layout 4 | `723b9ef07b26`  |
| 2163   | Layout 4 | `723b9ef07b26`  |
| 2156   | Layout 4 | `723b9ef07b26`  |
| 2151   | Layout 4 | `723b9ef07b26`  |
| 2147   | Layout 4 | `723b9ef07b26`  |
| 2142   | Layout 4 | `723b9ef07b26`  |
| 2138   | Layout 4 | `723b9ef07b26`  |
| 2134   | Layout 4 | `723b9ef07b26`  |
| 2130   | Layout 4 | `723b9ef07b26`  |
| 2122   | Layout 4 | `723b9ef07b26`  |
| 2107   | Layout 4 | `723b9ef07b26`  |
| 2098   | Layout 4 | `723b9ef07b26`  |
| 2089   | Layout 4 | `723b9ef07b26`  |
| 2081   | Layout 4 | `723b9ef07b26`  |
| 2073   | Layout 4 | `723b9ef07b26`  |
| 2067   | Layout 4 | `723b9ef07b26`  |
| 2063   | Layout 4 | `723b9ef07b26`  |
| 2059   | Layout 4 | `723b9ef07b26`  |
| 2052   | Layout 4 | `723b9ef07b26`  |
| 2044   | Layout 4 | `723b9ef07b26`  |
| 2039   | Layout 4 | `723b9ef07b26`  |
| 2032   | Layout 4 | `723b9ef07b26`  |
| 2025   | Layout 4 | `723b9ef07b26`  |
| 2011   | Layout 4 | `723b9ef07b26`  |
| 2005   | Layout 4 | `723b9ef07b26`  |
| 2000   | Layout 4 | `723b9ef07b26`  |
| 1996   | Layout 4 | `723b9ef07b26`  |
| 1991   | Layout 4 | `723b9ef07b26`  |
| 1985   | Layout 4 | `723b9ef07b26`  |
| 1980   | Layout 4 | `723b9ef07b26`  |
| 1969   | Layout 4 | `723b9ef07b26`  |
| 1964   | Layout 4 | `723b9ef07b26`  |
| 1958   | Layout 4 | `723b9ef07b26`  |
| 1950   | Layout 4 | `723b9ef07b26`  |
| 1945   | Layout 4 | `723b9ef07b26`  |
| 1937   | Layout 4 | `723b9ef07b26`  |
| 1933   | Layout 4 | `723b9ef07b26`  |
| 1927   | Layout 4 | `723b9ef07b26`  |
| 1921   | Layout 4 | `723b9ef07b26`  |
| 1914   | Layout 4 | `723b9ef07b26`  |
| 1908   | Layout 4 | `723b9ef07b26`  |
| 1897   | Layout 4 | `723b9ef07b26`  |
| 1892   | Layout 4 | `723b9ef07b26`  |
| 1886   | Layout 4 | `723b9ef07b26`  |
| 1881   | Layout 4 | `723b9ef07b26`  |
| 1871   | Layout 4 | `723b9ef07b26`  |
| 1866   | Layout 4 | `723b9ef07b26`  |
| 1862   | Layout 4 | `723b9ef07b26`  |
| 1854   | Layout 4 | `723b9ef07b26`  |
| 1846   | Layout 4 | `723b9ef07b26`  |
| 1838   | Layout 4 | `723b9ef07b26`  |
| 1832   | Layout 4 | `723b9ef07b26`  |
| 1826   | Layout 4 | `723b9ef07b26`  |
| 1822   | Layout 4 | `723b9ef07b26`  |
| 1818   | Layout 4 | `723b9ef07b26`  |
| 1804   | Layout 4 | `723b9ef07b26`  |
| 1794   | Layout 4 | `723b9ef07b26`  |
| 1790   | Layout 4 | `723b9ef07b26`  |
| 1784   | Layout 4 | `723b9ef07b26`  |
| 1774   | Layout 4 | `723b9ef07b26`  |
| 1771   | Layout 4 | `723b9ef07b26`  |
| 1762   | Layout 4 | `723b9ef07b26`  |
| 1759   | Layout 4 | `723b9ef07b26`  |
| 1754   | Layout 4 | `723b9ef07b26`  |
| 1749   | Layout 4 | `723b9ef07b26`  |
| 1743   | Layout 4 | `723b9ef07b26`  |
| 1737   | Layout 4 | `723b9ef07b26`  |
| 1731   | Layout 4 | `723b9ef07b26`  |
| 1725   | Layout 4 | `723b9ef07b26`  |
| 1717   | Layout 4 | `723b9ef07b26`  |
| 1710   | Layout 4 | `723b9ef07b26`  |
| 1704   | Layout 4 | `723b9ef07b26`  |
| 1698   | Layout 4 | `723b9ef07b26`  |
| 1690   | Layout 4 | `723b9ef07b26`  |
| 1685   | Layout 4 | `723b9ef07b26`  |
| 1680   | Layout 4 | `723b9ef07b26`  |
| 1674   | Layout 4 | `723b9ef07b26`  |
| 1668   | Layout 4 | `723b9ef07b26`  |
| 1659   | Layout 4 | `723b9ef07b26`  |
| 1649   | Layout 4 | `723b9ef07b26`  |
| 1642   | Layout 4 | `723b9ef07b26`  |
| 1636   | Layout 4 | `723b9ef07b26`  |
| 1628   | Layout 4 | `723b9ef07b26`  |
| 1622   | Layout 4 | `723b9ef07b26`  |
| 1614   | Layout 4 | `723b9ef07b26`  |
| 1608   | Layout 4 | `723b9ef07b26`  |
| 1602   | Layout 4 | `723b9ef07b26`  |
| 1598   | Layout 4 | `723b9ef07b26`  |
| 1594   | Layout 4 | `723b9ef07b26`  |
| 1590   | Layout 4 | `723b9ef07b26`  |
| 1587   | Layout 4 | `723b9ef07b26`  |
| 1584   | Layout 4 | `723b9ef07b26`  |
| 1579   | Layout 4 | `723b9ef07b26`  |
| 1572   | Layout 4 | `723b9ef07b26`  |
| 1565   | Layout 4 | `723b9ef07b26`  |
| 1559   | Layout 4 | `723b9ef07b26`  |
| 1554   | Layout 4 | `723b9ef07b26`  |
| 1547   | Layout 4 | `723b9ef07b26`  |
| 1537   | Layout 4 | `723b9ef07b26`  |
| 1529   | Layout 4 | `723b9ef07b26`  |
| 1524   | Layout 4 | `723b9ef07b26`  |
| 1519   | Layout 4 | `723b9ef07b26`  |
| 1509   | Layout 4 | `723b9ef07b26`  |
| 1506   | Layout 4 | `723b9ef07b26`  |
| 1504   | Layout 4 | `723b9ef07b26`  |
| 1500   | Layout 4 | `723b9ef07b26`  |
| 1493   | Layout 4 | `723b9ef07b26`  |
| 1489   | Layout 4 | `723b9ef07b26`  |
| 1485   | Layout 4 | `723b9ef07b26`  |
| 1481   | Layout 4 | `723b9ef07b26`  |
| 1474   | Layout 4 | `723b9ef07b26`  |
| 1466   | Layout 4 | `723b9ef07b26`  |
| 1462   | Layout 4 | `723b9ef07b26`  |
| 1459   | Layout 4 | `723b9ef07b26`  |
| 1453   | Layout 4 | `723b9ef07b26`  |
| 1450   | Layout 4 | `723b9ef07b26`  |
| 1445   | Layout 4 | `723b9ef07b26`  |
| 1439   | Layout 4 | `723b9ef07b26`  |
| 1433   | Layout 4 | `723b9ef07b26`  |
| 1430   | Layout 4 | `723b9ef07b26`  |
| 1426   | Layout 4 | `723b9ef07b26`  |
| 1421   | Layout 4 | `723b9ef07b26`  |
| 1417   | Layout 4 | `723b9ef07b26`  |
| 1416   | Layout 4 | `723b9ef07b26`  |
| 1409   | Layout 4 | `723b9ef07b26`  |
| 1405   | Layout 4 | `723b9ef07b26`  |
| 1401   | Layout 4 | `723b9ef07b26`  |
| 1396   | Layout 4 | `723b9ef07b26`  |
| 1391   | Layout 4 | `723b9ef07b26`  |
| 1390   | Layout 4 | `723b9ef07b26`  |
| 1386   | Layout 4 | `723b9ef07b26`  |
| 1381   | Layout 4 | `723b9ef07b26`  |
| 1379   | Layout 4 | `723b9ef07b26`  |
| 1372   | Layout 4 | `723b9ef07b26`  |
| 1366   | Layout 4 | `723b9ef07b26`  |
| 1364   | Layout 4 | `723b9ef07b26`  |
| 1363   | Layout 4 | `723b9ef07b26`  |
| 1360   | Layout 4 | `723b9ef07b26`  |
| 1358   | Layout 4 | `723b9ef07b26`  |
| 1355   | Layout 4 | `723b9ef07b26`  |
| 1351   | Layout 4 | `723b9ef07b26`  |
| 1348   | Layout 4 | `723b9ef07b26`  |
| 1346   | Layout 4 | `723b9ef07b26`  |
| 1341   | Layout 3 | `723b9ef07b26`  |
| 1340   | Layout 3 | `723b9ef07b26`  |
| 1338   | Layout 3 | `723b9ef07b26`  |
| 1335   | Layout 3 | `723b9ef07b26`  |
| 1333   | Layout 3 | `723b9ef07b26`  |
| 1329   | Layout 3 | `723b9ef07b26`  |
| 1327   | Layout 2 | `723b9ef07b26`  |
| 1324   | Layout 2 | `723b9ef07b26`  |
| 1321   | Layout 2 | `723b9ef07b26`  |
| 1319   | Layout 2 | `723b9ef07b26`  |
| 1318   | Layout 2 | `723b9ef07b26`  |
| 1316   | Layout 1 | `723b9ef07b26`  |
| 1313   | Layout 1 | `723b9ef07b26`  |
| 1311   | Layout 1 | `723b9ef07b26`  |
| 1309   | Layout 1 | `723b9ef07b26`  |
| 1304   | Layout 1 | `723b9ef07b26`  |
| 1292   | No file  | `723b9ef07b26`  |
| 1286   | No file  | `723b9ef07b26`  |
| 1280   | No file  | `723b9ef07b26`  |
| 1276   | No file  | `723b9ef07b26`  |
| 1267   | No file  | `723b9ef07b26`  |
| 1261   | No file  | `723b9ef07b26`  |
| 1256   | No file  | `723b9ef07b26`  |
| 1250   | No file  | `723b9ef07b26`  |
| 1246   | No file  | `723b9ef07b26`  |
| 1239   | No file  | `723b9ef07b26`  |
| 1230   | No file  | `723b9ef07b26`  |
| 1226   | No file  | `723b9ef07b26`  |
| 1220   | No file  | `723b9ef07b26`  |
| 1217   | No file  | `723b9ef07b26`  |
| 1211   | No file  | `723b9ef07b26`  |
| 1210   | No file  | `723b9ef07b26`  |
| 1208   | No file  | `723b9ef07b26`  |
| 1203   | No file  | `723b9ef07b26`  |
| 1197   | No file  | `723b9ef07b26`  |
| 1194   | No file  | `723b9ef07b26`  |
| 1192   | No file  | `723b9ef07b26`  |
| 1187   | No file  | `723b9ef07b26`  |
| 1183   | No file  | `723b9ef07b26`  |
| 1177   | No file  | `723b9ef07b26`  |
| 1173   | No file  | `723b9ef07b26`  |
| 1167   | No file  | `723b9ef07b26`  |
| 1164   | No file  | `723b9ef07b26`  |
| 1156   | No file  | `723b9ef07b26`  |
| 1149   | No file  | `723b9ef07b26`  |
| 1144   | No file  | `723b9ef07b26`  |
| 1137   | No file  | `723b9ef07b26`  |
| 1132   | No file  | `723b9ef07b26`  |
| 1127   | No file  | `723b9ef07b26`  |
| 1122   | No file  | `723b9ef07b26`  |
| 1118   | No file  | `723b9ef07b26`  |
| 1114   | No file  | `723b9ef07b26`  |
| 1109   | No file  | `723b9ef07b26`  |
| 1102   | No file  | `723b9ef07b26`  |
| 1096   | No file  | `723b9ef07b26`  |
| 1088   | No file  | `723b9ef07b26`  |
| 1081   | No file  | `723b9ef07b26`  |
| 1076   | No file  | `723b9ef07b26`  |
| 1069   | No file  | `723b9ef07b26`  |
| 1064   | No file  | `723b9ef07b26`  |
| 1058   | No file  | `723b9ef07b26`  |
| 1051   | No file  | `723b9ef07b26`  |
| 1044   | No file  | `723b9ef07b26`  |
| 1036   | No file  | `723b9ef07b26`  |
| 1026   | No file  | `723b9ef07b26`  |
| 1016   | No file  | `723b9ef07b26`  |
| 1009   | No file  | `723b9ef07b26`  |
| 1005   | No file  | `723b9ef07b26`  |
| 1000   | No file  | `723b9ef07b26`  |
| 998    | No file  | `723b9ef07b26`  |
| 990    | No file  | `723b9ef07b26`  |
| 979    | No file  | `723b9ef07b26`  |
| 972    | No file  | `723b9ef07b26`  |
| 963    | No file  | `723b9ef07b26`  |
| 955    | No file  | `723b9ef07b26`  |
| 946    | No file  | `723b9ef07b26`  |
| 938    | No file  | `723b9ef07b26`  |
| 927    | No file  | `723b9ef07b26`  |
| 911    | No file  | `723b9ef07b26`  |
| 904    | No file  | `723b9ef07b26`  |
| 899    | No file  | `723b9ef07b26`  |
| 894    | No file  | `723b9ef07b26`  |
| 885    | No file  | `723b9ef07b26`  |
| 879    | No file  | `723b9ef07b26`  |
| 872    | No file  | `723b9ef07b26`  |
| 864    | No file  | `723b9ef07b26`  |
| 855    | No file  | `723b9ef07b26`  |
| 853    | No file  | `723b9ef07b26`  |
| 845    | No file  | `723b9ef07b26`  |
| 837    | No file  | `723b9ef07b26`  |
| 829    | No file  | `723b9ef07b26`  |
| 822    | No file  | `723b9ef07b26`  |
| 814    | No file  | `723b9ef07b26`  |
| 805    | No file  | `723b9ef07b26`  |
| 794    | No file  | `723b9ef07b26`  |
| 787    | No file  | `723b9ef07b26`  |
| 780    | No file  | `723b9ef07b26`  |
| 771    | No file  | `723b9ef07b26`  |
| 760    | No file  | `723b9ef07b26`  |
| 748    | No file  | `723b9ef07b26`  |
| 741    | No file  | `723b9ef07b26`  |
| 736    | No file  | `723b9ef07b26`  |
| 731    | No file  | `723b9ef07b26`  |
| 723    | No file  | `723b9ef07b26`  |
| 711    | No file  | `723b9ef07b26`  |
| 707    | No file  | `723b9ef07b26`  |
| 697    | No file  | `723b9ef07b26`  |
| 689    | No file  | `723b9ef07b26`  |
| 683    | No file  | `723b9ef07b26`  |
| 678    | No file  | `723b9ef07b26`  |
| 670    | No file  | `723b9ef07b26`  |
| 661    | No file  | `723b9ef07b26`  |
| 656    | No file  | `723b9ef07b26`  |
| 652    | No file  | `723b9ef07b26`  |
| 643    | No file  | `723b9ef07b26`  |
| 637    | No file  | `723b9ef07b26`  |
| 630    | No file  | `723b9ef07b26`  |
| 627    | No file  | `723b9ef07b26`  |
| 621    | No file  | `723b9ef07b26`  |
| 617    | No file  | `723b9ef07b26`  |
| 615    | No file  | `723b9ef07b26`  |
| 606    | No file  | `723b9ef07b26`  |
| 599    | No file  | `723b9ef07b26`  |
| 592    | No file  | `723b9ef07b26`  |
| 586    | No file  | `723b9ef07b26`  |
| 577    | No file  | `723b9ef07b26`  |
| 569    | No file  | `723b9ef07b26`  |
| 561    | No file  | `723b9ef07b26`  |
| 554    | No file  | `723b9ef07b26`  |
| 542    | No file  | `723b9ef07b26`  |
| 532    | No file  | `723b9ef07b26`  |
| 531    | No file  | `723b9ef07b26`  |
| 526    | No file  | `723b9ef07b26`  |
| 521    | No file  | `723b9ef07b26`  |
| 517    | No file  | `723b9ef07b26`  |
| 510    | No file  | `723b9ef07b26`  |
| 508    | No file  | `723b9ef07b26`  |
| 504    | No file  | `723b9ef07b26`  |
| 497    | No file  | `723b9ef07b26`  |
| 491    | No file  | `723b9ef07b26`  |
| 485    | No file  | `723b9ef07b26`  |
| 478    | No file  | `723b9ef07b26`  |
| 472    | No file  | `723b9ef07b26`  |
| 466    | No file  | `723b9ef07b26`  |
| 457    | No file  | `723b9ef07b26`  |
| 452    | No file  | `723b9ef07b26`  |
| 449    | No file  | `723b9ef07b26`  |
| 435    | No file  | `723b9ef07b26`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                                                  |
| ------------------------- | -------- | ------------------------------------------------------------------------------------- |
| `rankingscoreoffset.dbss` | Optional | Where each row of `rankingscore.dbss` sits. The parser walks the main file without it |

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset  | Type       | Field | Notes                                                        |
| ------- | ---------- | ----- | ------------------------------------------------------------ |
| `+0x00` | u32        | count | Number of rows: `50` up to client 1771, `0` from client 1774 |
| `+0x04` | Row[count] | rows  | See Row                                                      |

### Row (20 bytes)

| Offset  | Type | Field                  | Notes                                   |
| ------- | ---- | ---------------------- | --------------------------------------- |
| `+0x00` | u32  | rank                   | `Rank`: `1` to `50`, unique             |
| `+0x04` | u32  | solo_rank_point        | `SoloRankPoint`: `500` for rank `1`     |
| `+0x08` | u32  | team_rank_point        | `TeamRankPoint`: `500` for rank `1`     |
| `+0x0C` | i64  | silver_reward_per_rank | `SilverRewardPerRank`: `0` on every row |

### `rankingscoreoffset.dbss`

Bare offset table into `rankingscore.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                |
| ------- | ----------------- | ----- | ------------------------------------ |
| `+0x00` | u32               | count | Equals the `rankingscore.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                       |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                       |
| ------- | ---- | ----------- | ------------------------------------------- |
| `+0x00` | u32  | rank        | Rank of the row it points at                |
| `+0x04` | u32  | data_offset | Absolute offset of `solo_rank_point`        |
| `+0x08` | u32  | data_size   | `16` on every row: the row without the rank |

## Layout 3

No `rank`: only the offset file holds it. `data_size` is `16`.

### Row (16 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | solo_rank_point        |       |
| `+0x04` | u32  | team_rank_point        |       |
| `+0x08` | i64  | silver_reward_per_rank |       |

## Layout 2

The silver is a u32. `data_size` is `12`.

### Row (12 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | solo_rank_point        |       |
| `+0x04` | u32  | team_rank_point        |       |
| `+0x08` | u32  | silver_reward_per_rank |       |

## Layout 1

No silver. `data_size` is `8`.

### Row (8 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u32  | solo_rank_point |       |
| `+0x04` | u32  | team_rank_point |       |

## Field Names

The names are the columns of the `SA_RankPoint_Table` sheet of the version
1784 server datasheets. All 50 rows of client 1771 equal the sheet in every
column.

## Notes

- A file with no rows fits every layout. The doc check and the parser read it
  with Layout 4.
- [`scoreoption.bss`](../bss/scoreoption_bss.md) holds the points for kills
  and survival time.
- The handler for the small option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_dbss/value_tables/tables.py`.
