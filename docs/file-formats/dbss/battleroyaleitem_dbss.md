# `battleroyaleitem.dbss` Format

## Purpose

The items of the battle royale (Shadow Arena) shop: price, type, starting
count and slot. Clients 1774 to 2538 ship both files with a count of `0`, and
they are gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records       | Row bytes |
| ------ | -------------- | ----------------------------- | ----- | ------------- | --------- |
| 2      | 1346 and later | `battleroyaleitem.dbss`       | 4     | -             | -         |
| 2      | 1346 and later | `battleroyaleitemoffset.dbss` | 4     | -             | -         |
| 1      | 1261 to 1341   | `battleroyaleitem.dbss`       | 235   | 11 Row        | 21        |
| 1      | 1261 to 1341   | `battleroyaleitemoffset.dbss` | 136   | 11 Offset Row | 12        |

| Layout | File                          | Known          | Unknown    |
| ------ | ----------------------------- | -------------- | ---------- |
| 2      | `battleroyaleitem.dbss`       | 4 B (100.0%)   | 0 B (0.0%) |
| 2      | `battleroyaleitemoffset.dbss` | 4 B (100.0%)   | 0 B (0.0%) |
| 1      | `battleroyaleitem.dbss`       | 235 B (100.0%) | 0 B (0.0%) |
| 1      | `battleroyaleitemoffset.dbss` | 136 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `5b738f50da4a`  |
| 3561   | No file  | `5b738f50da4a`  |
| 3537   | No file  | `5b738f50da4a`  |
| 3483   | No file  | `5b738f50da4a`  |
| 3482   | No file  | `5b738f50da4a`  |
| 3474   | No file  | `5b738f50da4a`  |
| 3473   | No file  | `5b738f50da4a`  |
| 3464   | No file  | `5b738f50da4a`  |
| 3458   | No file  | `5b738f50da4a`  |
| 3454   | No file  | `5b738f50da4a`  |
| 3444   | No file  | `5b738f50da4a`  |
| 3435   | No file  | `5b738f50da4a`  |
| 3426   | No file  | `5b738f50da4a`  |
| 3418   | No file  | `5b738f50da4a`  |
| 3412   | No file  | `5b738f50da4a`  |
| 3402   | No file  | `5b738f50da4a`  |
| 3396   | No file  | `5b738f50da4a`  |
| 3387   | No file  | `5b738f50da4a`  |
| 3381   | No file  | `5b738f50da4a`  |
| 3373   | No file  | `5b738f50da4a`  |
| 3364   | No file  | `5b738f50da4a`  |
| 3356   | No file  | `5b738f50da4a`  |
| 3349   | No file  | `5b738f50da4a`  |
| 3342   | No file  | `5b738f50da4a`  |
| 3335   | No file  | `5b738f50da4a`  |
| 3326   | No file  | `5b738f50da4a`  |
| 3321   | No file  | `5b738f50da4a`  |
| 3314   | No file  | `5b738f50da4a`  |
| 3303   | No file  | `5b738f50da4a`  |
| 3302   | No file  | `5b738f50da4a`  |
| 3293   | No file  | `5b738f50da4a`  |
| 3283   | No file  | `5b738f50da4a`  |
| 3275   | No file  | `5b738f50da4a`  |
| 3267   | No file  | `5b738f50da4a`  |
| 3258   | No file  | `5b738f50da4a`  |
| 3251   | No file  | `5b738f50da4a`  |
| 3242   | No file  | `5b738f50da4a`  |
| 3235   | No file  | `5b738f50da4a`  |
| 3229   | No file  | `5b738f50da4a`  |
| 3212   | No file  | `5b738f50da4a`  |
| 3203   | No file  | `5b738f50da4a`  |
| 3193   | No file  | `5b738f50da4a`  |
| 3186   | No file  | `5b738f50da4a`  |
| 3177   | No file  | `5b738f50da4a`  |
| 3169   | No file  | `5b738f50da4a`  |
| 3158   | No file  | `5b738f50da4a`  |
| 3151   | No file  | `5b738f50da4a`  |
| 3144   | No file  | `5b738f50da4a`  |
| 3133   | No file  | `5b738f50da4a`  |
| 3125   | No file  | `5b738f50da4a`  |
| 3118   | No file  | `5b738f50da4a`  |
| 3111   | No file  | `5b738f50da4a`  |
| 3103   | No file  | `5b738f50da4a`  |
| 3095   | No file  | `5b738f50da4a`  |
| 3086   | No file  | `5b738f50da4a`  |
| 3072   | No file  | `5b738f50da4a`  |
| 3062   | No file  | `5b738f50da4a`  |
| 3052   | No file  | `5b738f50da4a`  |
| 3045   | No file  | `5b738f50da4a`  |
| 3037   | No file  | `5b738f50da4a`  |
| 3030   | No file  | `5b738f50da4a`  |
| 3021   | No file  | `5b738f50da4a`  |
| 3012   | No file  | `5b738f50da4a`  |
| 3002   | No file  | `5b738f50da4a`  |
| 2995   | No file  | `5b738f50da4a`  |
| 2987   | No file  | `5b738f50da4a`  |
| 2978   | No file  | `5b738f50da4a`  |
| 2970   | No file  | `5b738f50da4a`  |
| 2959   | No file  | `5b738f50da4a`  |
| 2951   | No file  | `5b738f50da4a`  |
| 2942   | No file  | `5b738f50da4a`  |
| 2935   | No file  | `5b738f50da4a`  |
| 2932   | No file  | `5b738f50da4a`  |
| 2923   | No file  | `5b738f50da4a`  |
| 2919   | No file  | `5b738f50da4a`  |
| 2907   | No file  | `5b738f50da4a`  |
| 2900   | No file  | `5b738f50da4a`  |
| 2891   | No file  | `5b738f50da4a`  |
| 2882   | No file  | `5b738f50da4a`  |
| 2872   | No file  | `5b738f50da4a`  |
| 2863   | No file  | `5b738f50da4a`  |
| 2855   | No file  | `5b738f50da4a`  |
| 2849   | No file  | `5b738f50da4a`  |
| 2844   | No file  | `5b738f50da4a`  |
| 2834   | No file  | `5b738f50da4a`  |
| 2825   | No file  | `5b738f50da4a`  |
| 2819   | No file  | `5b738f50da4a`  |
| 2811   | No file  | `5b738f50da4a`  |
| 2803   | No file  | `5b738f50da4a`  |
| 2794   | No file  | `5b738f50da4a`  |
| 2783   | No file  | `5b738f50da4a`  |
| 2774   | No file  | `5b738f50da4a`  |
| 2765   | No file  | `5b738f50da4a`  |
| 2756   | No file  | `5b738f50da4a`  |
| 2750   | No file  | `5b738f50da4a`  |
| 2743   | No file  | `5b738f50da4a`  |
| 2736   | No file  | `5b738f50da4a`  |
| 2726   | No file  | `5b738f50da4a`  |
| 2717   | No file  | `5b738f50da4a`  |
| 2709   | No file  | `5b738f50da4a`  |
| 2703   | No file  | `5b738f50da4a`  |
| 2695   | No file  | `5b738f50da4a`  |
| 2684   | No file  | `5b738f50da4a`  |
| 2672   | No file  | `5b738f50da4a`  |
| 2665   | No file  | `5b738f50da4a`  |
| 2657   | No file  | `5b738f50da4a`  |
| 2649   | No file  | `5b738f50da4a`  |
| 2644   | No file  | `5b738f50da4a`  |
| 2637   | No file  | `5b738f50da4a`  |
| 2629   | No file  | `5b738f50da4a`  |
| 2619   | No file  | `5b738f50da4a`  |
| 2612   | No file  | `5b738f50da4a`  |
| 2606   | No file  | `5b738f50da4a`  |
| 2602   | No file  | `5b738f50da4a`  |
| 2601   | No file  | `5b738f50da4a`  |
| 2592   | No file  | `5b738f50da4a`  |
| 2583   | No file  | `5b738f50da4a`  |
| 2575   | No file  | `5b738f50da4a`  |
| 2567   | No file  | `5b738f50da4a`  |
| 2560   | No file  | `5b738f50da4a`  |
| 2553   | No file  | `5b738f50da4a`  |
| 2545   | No file  | `5b738f50da4a`  |
| 2538   | Layout 2 | `5b738f50da4a`  |
| 2529   | Layout 2 | `5b738f50da4a`  |
| 2519   | Layout 2 | `5b738f50da4a`  |
| 2513   | Layout 2 | `5b738f50da4a`  |
| 2510   | Layout 2 | `5b738f50da4a`  |
| 2507   | Layout 2 | `5b738f50da4a`  |
| 2503   | Layout 2 | `5b738f50da4a`  |
| 2498   | Layout 2 | `5b738f50da4a`  |
| 2492   | Layout 2 | `5b738f50da4a`  |
| 2487   | Layout 2 | `5b738f50da4a`  |
| 2480   | Layout 2 | `5b738f50da4a`  |
| 2474   | Layout 2 | `5b738f50da4a`  |
| 2468   | Layout 2 | `5b738f50da4a`  |
| 2460   | Layout 2 | `5b738f50da4a`  |
| 2453   | Layout 2 | `5b738f50da4a`  |
| 2444   | Layout 2 | `5b738f50da4a`  |
| 2438   | Layout 2 | `5b738f50da4a`  |
| 2434   | Layout 2 | `5b738f50da4a`  |
| 2429   | Layout 2 | `5b738f50da4a`  |
| 2421   | Layout 2 | `5b738f50da4a`  |
| 2414   | Layout 2 | `5b738f50da4a`  |
| 2407   | Layout 2 | `5b738f50da4a`  |
| 2401   | Layout 2 | `5b738f50da4a`  |
| 2397   | Layout 2 | `5b738f50da4a`  |
| 2393   | Layout 2 | `5b738f50da4a`  |
| 2384   | Layout 2 | `5b738f50da4a`  |
| 2378   | Layout 2 | `5b738f50da4a`  |
| 2372   | Layout 2 | `5b738f50da4a`  |
| 2358   | Layout 2 | `5b738f50da4a`  |
| 2352   | Layout 2 | `5b738f50da4a`  |
| 2347   | Layout 2 | `5b738f50da4a`  |
| 2343   | Layout 2 | `5b738f50da4a`  |
| 2335   | Layout 2 | `5b738f50da4a`  |
| 2327   | Layout 2 | `5b738f50da4a`  |
| 2324   | Layout 2 | `5b738f50da4a`  |
| 2319   | Layout 2 | `5b738f50da4a`  |
| 2313   | Layout 2 | `5b738f50da4a`  |
| 2308   | Layout 2 | `5b738f50da4a`  |
| 2302   | Layout 2 | `5b738f50da4a`  |
| 2295   | Layout 2 | `5b738f50da4a`  |
| 2290   | Layout 2 | `5b738f50da4a`  |
| 2284   | Layout 2 | `5b738f50da4a`  |
| 2276   | Layout 2 | `5b738f50da4a`  |
| 2269   | Layout 2 | `5b738f50da4a`  |
| 2259   | Layout 2 | `5b738f50da4a`  |
| 2250   | Layout 2 | `5b738f50da4a`  |
| 2243   | Layout 2 | `5b738f50da4a`  |
| 2235   | Layout 2 | `5b738f50da4a`  |
| 2229   | Layout 2 | `5b738f50da4a`  |
| 2224   | Layout 2 | `5b738f50da4a`  |
| 2218   | Layout 2 | `5b738f50da4a`  |
| 2215   | Layout 2 | `5b738f50da4a`  |
| 2207   | Layout 2 | `5b738f50da4a`  |
| 2203   | Layout 2 | `5b738f50da4a`  |
| 2196   | Layout 2 | `5b738f50da4a`  |
| 2192   | Layout 2 | `5b738f50da4a`  |
| 2189   | Layout 2 | `5b738f50da4a`  |
| 2183   | Layout 2 | `5b738f50da4a`  |
| 2179   | Layout 2 | `5b738f50da4a`  |
| 2171   | Layout 2 | `5b738f50da4a`  |
| 2163   | Layout 2 | `5b738f50da4a`  |
| 2156   | Layout 2 | `5b738f50da4a`  |
| 2151   | Layout 2 | `5b738f50da4a`  |
| 2147   | Layout 2 | `5b738f50da4a`  |
| 2142   | Layout 2 | `5b738f50da4a`  |
| 2138   | Layout 2 | `5b738f50da4a`  |
| 2134   | Layout 2 | `5b738f50da4a`  |
| 2130   | Layout 2 | `5b738f50da4a`  |
| 2122   | Layout 2 | `5b738f50da4a`  |
| 2107   | Layout 2 | `5b738f50da4a`  |
| 2098   | Layout 2 | `5b738f50da4a`  |
| 2089   | Layout 2 | `5b738f50da4a`  |
| 2081   | Layout 2 | `5b738f50da4a`  |
| 2073   | Layout 2 | `5b738f50da4a`  |
| 2067   | Layout 2 | `5b738f50da4a`  |
| 2063   | Layout 2 | `5b738f50da4a`  |
| 2059   | Layout 2 | `5b738f50da4a`  |
| 2052   | Layout 2 | `5b738f50da4a`  |
| 2044   | Layout 2 | `5b738f50da4a`  |
| 2039   | Layout 2 | `5b738f50da4a`  |
| 2032   | Layout 2 | `5b738f50da4a`  |
| 2025   | Layout 2 | `5b738f50da4a`  |
| 2011   | Layout 2 | `5b738f50da4a`  |
| 2005   | Layout 2 | `5b738f50da4a`  |
| 2000   | Layout 2 | `5b738f50da4a`  |
| 1996   | Layout 2 | `5b738f50da4a`  |
| 1991   | Layout 2 | `5b738f50da4a`  |
| 1985   | Layout 2 | `5b738f50da4a`  |
| 1980   | Layout 2 | `5b738f50da4a`  |
| 1969   | Layout 2 | `5b738f50da4a`  |
| 1964   | Layout 2 | `5b738f50da4a`  |
| 1958   | Layout 2 | `5b738f50da4a`  |
| 1950   | Layout 2 | `5b738f50da4a`  |
| 1945   | Layout 2 | `5b738f50da4a`  |
| 1937   | Layout 2 | `5b738f50da4a`  |
| 1933   | Layout 2 | `5b738f50da4a`  |
| 1927   | Layout 2 | `5b738f50da4a`  |
| 1921   | Layout 2 | `5b738f50da4a`  |
| 1914   | Layout 2 | `5b738f50da4a`  |
| 1908   | Layout 2 | `5b738f50da4a`  |
| 1897   | Layout 2 | `5b738f50da4a`  |
| 1892   | Layout 2 | `5b738f50da4a`  |
| 1886   | Layout 2 | `5b738f50da4a`  |
| 1881   | Layout 2 | `5b738f50da4a`  |
| 1871   | Layout 2 | `5b738f50da4a`  |
| 1866   | Layout 2 | `5b738f50da4a`  |
| 1862   | Layout 2 | `5b738f50da4a`  |
| 1854   | Layout 2 | `5b738f50da4a`  |
| 1846   | Layout 2 | `5b738f50da4a`  |
| 1838   | Layout 2 | `5b738f50da4a`  |
| 1832   | Layout 2 | `5b738f50da4a`  |
| 1826   | Layout 2 | `5b738f50da4a`  |
| 1822   | Layout 2 | `5b738f50da4a`  |
| 1818   | Layout 2 | `5b738f50da4a`  |
| 1804   | Layout 2 | `5b738f50da4a`  |
| 1794   | Layout 2 | `5b738f50da4a`  |
| 1790   | Layout 2 | `5b738f50da4a`  |
| 1784   | Layout 2 | `5b738f50da4a`  |
| 1774   | Layout 2 | `5b738f50da4a`  |
| 1771   | Layout 2 | `5b738f50da4a`  |
| 1762   | Layout 2 | `5b738f50da4a`  |
| 1759   | Layout 2 | `5b738f50da4a`  |
| 1754   | Layout 2 | `5b738f50da4a`  |
| 1749   | Layout 2 | `5b738f50da4a`  |
| 1743   | Layout 2 | `5b738f50da4a`  |
| 1737   | Layout 2 | `5b738f50da4a`  |
| 1731   | Layout 2 | `5b738f50da4a`  |
| 1725   | Layout 2 | `5b738f50da4a`  |
| 1717   | Layout 2 | `5b738f50da4a`  |
| 1710   | Layout 2 | `5b738f50da4a`  |
| 1704   | Layout 2 | `5b738f50da4a`  |
| 1698   | Layout 2 | `5b738f50da4a`  |
| 1690   | Layout 2 | `5b738f50da4a`  |
| 1685   | Layout 2 | `5b738f50da4a`  |
| 1680   | Layout 2 | `5b738f50da4a`  |
| 1674   | Layout 2 | `5b738f50da4a`  |
| 1668   | Layout 2 | `5b738f50da4a`  |
| 1659   | Layout 2 | `5b738f50da4a`  |
| 1649   | Layout 2 | `5b738f50da4a`  |
| 1642   | Layout 2 | `5b738f50da4a`  |
| 1636   | Layout 2 | `5b738f50da4a`  |
| 1628   | Layout 2 | `5b738f50da4a`  |
| 1622   | Layout 2 | `5b738f50da4a`  |
| 1614   | Layout 2 | `5b738f50da4a`  |
| 1608   | Layout 2 | `5b738f50da4a`  |
| 1602   | Layout 2 | `5b738f50da4a`  |
| 1598   | Layout 2 | `5b738f50da4a`  |
| 1594   | Layout 2 | `5b738f50da4a`  |
| 1590   | Layout 2 | `5b738f50da4a`  |
| 1587   | Layout 2 | `5b738f50da4a`  |
| 1584   | Layout 2 | `5b738f50da4a`  |
| 1579   | Layout 2 | `5b738f50da4a`  |
| 1572   | Layout 2 | `5b738f50da4a`  |
| 1565   | Layout 2 | `5b738f50da4a`  |
| 1559   | Layout 2 | `5b738f50da4a`  |
| 1554   | Layout 2 | `5b738f50da4a`  |
| 1547   | Layout 2 | `5b738f50da4a`  |
| 1537   | Layout 2 | `5b738f50da4a`  |
| 1529   | Layout 2 | `5b738f50da4a`  |
| 1524   | Layout 2 | `5b738f50da4a`  |
| 1519   | Layout 2 | `5b738f50da4a`  |
| 1509   | Layout 2 | `5b738f50da4a`  |
| 1506   | Layout 2 | `5b738f50da4a`  |
| 1504   | Layout 2 | `5b738f50da4a`  |
| 1500   | Layout 2 | `5b738f50da4a`  |
| 1493   | Layout 2 | `5b738f50da4a`  |
| 1489   | Layout 2 | `5b738f50da4a`  |
| 1485   | Layout 2 | `5b738f50da4a`  |
| 1481   | Layout 2 | `5b738f50da4a`  |
| 1474   | Layout 2 | `5b738f50da4a`  |
| 1466   | Layout 2 | `5b738f50da4a`  |
| 1462   | Layout 2 | `5b738f50da4a`  |
| 1459   | Layout 2 | `5b738f50da4a`  |
| 1453   | Layout 2 | `5b738f50da4a`  |
| 1450   | Layout 2 | `5b738f50da4a`  |
| 1445   | Layout 2 | `5b738f50da4a`  |
| 1439   | Layout 2 | `5b738f50da4a`  |
| 1433   | Layout 2 | `5b738f50da4a`  |
| 1430   | Layout 2 | `5b738f50da4a`  |
| 1426   | Layout 2 | `5b738f50da4a`  |
| 1421   | Layout 2 | `5b738f50da4a`  |
| 1417   | Layout 2 | `5b738f50da4a`  |
| 1416   | Layout 2 | `5b738f50da4a`  |
| 1409   | Layout 2 | `5b738f50da4a`  |
| 1405   | Layout 2 | `5b738f50da4a`  |
| 1401   | Layout 2 | `5b738f50da4a`  |
| 1396   | Layout 2 | `5b738f50da4a`  |
| 1391   | Layout 2 | `5b738f50da4a`  |
| 1390   | Layout 2 | `5b738f50da4a`  |
| 1386   | Layout 2 | `5b738f50da4a`  |
| 1381   | Layout 2 | `5b738f50da4a`  |
| 1379   | Layout 2 | `5b738f50da4a`  |
| 1372   | Layout 2 | `5b738f50da4a`  |
| 1366   | Layout 2 | `5b738f50da4a`  |
| 1364   | Layout 2 | `5b738f50da4a`  |
| 1363   | Layout 2 | `5b738f50da4a`  |
| 1360   | Layout 2 | `5b738f50da4a`  |
| 1358   | Layout 2 | `5b738f50da4a`  |
| 1355   | Layout 2 | `5b738f50da4a`  |
| 1351   | Layout 2 | `5b738f50da4a`  |
| 1348   | Layout 2 | `5b738f50da4a`  |
| 1346   | Layout 2 | `5b738f50da4a`  |
| 1341   | Layout 1 | `5b738f50da4a`  |
| 1340   | Layout 1 | `5b738f50da4a`  |
| 1338   | Layout 1 | `5b738f50da4a`  |
| 1335   | Layout 1 | `5b738f50da4a`  |
| 1333   | Layout 1 | `5b738f50da4a`  |
| 1329   | Layout 1 | `5b738f50da4a`  |
| 1327   | Layout 1 | `5b738f50da4a`  |
| 1324   | Layout 1 | `5b738f50da4a`  |
| 1321   | Layout 1 | `5b738f50da4a`  |
| 1319   | Layout 1 | `5b738f50da4a`  |
| 1318   | Layout 1 | `5b738f50da4a`  |
| 1316   | Layout 1 | `5b738f50da4a`  |
| 1313   | Layout 1 | `5b738f50da4a`  |
| 1311   | Layout 1 | `5b738f50da4a`  |
| 1309   | Layout 1 | `5b738f50da4a`  |
| 1304   | Layout 1 | `5b738f50da4a`  |
| 1292   | Layout 1 | `5b738f50da4a`  |
| 1286   | Layout 1 | `5b738f50da4a`  |
| 1280   | Layout 1 | `5b738f50da4a`  |
| 1276   | Layout 1 | `5b738f50da4a`  |
| 1267   | Layout 1 | `5b738f50da4a`  |
| 1261   | Layout 1 | `5b738f50da4a`  |
| 1256   | No file  | `5b738f50da4a`  |
| 1250   | No file  | `5b738f50da4a`  |
| 1246   | No file  | `5b738f50da4a`  |
| 1239   | No file  | `5b738f50da4a`  |
| 1230   | No file  | `5b738f50da4a`  |
| 1226   | No file  | `5b738f50da4a`  |
| 1220   | No file  | `5b738f50da4a`  |
| 1217   | No file  | `5b738f50da4a`  |
| 1211   | No file  | `5b738f50da4a`  |
| 1210   | No file  | `5b738f50da4a`  |
| 1208   | No file  | `5b738f50da4a`  |
| 1203   | No file  | `5b738f50da4a`  |
| 1197   | No file  | `5b738f50da4a`  |
| 1194   | No file  | `5b738f50da4a`  |
| 1192   | No file  | `5b738f50da4a`  |
| 1187   | No file  | `5b738f50da4a`  |
| 1183   | No file  | `5b738f50da4a`  |
| 1177   | No file  | `5b738f50da4a`  |
| 1173   | No file  | `5b738f50da4a`  |
| 1167   | No file  | `5b738f50da4a`  |
| 1164   | No file  | `5b738f50da4a`  |
| 1156   | No file  | `5b738f50da4a`  |
| 1149   | No file  | `5b738f50da4a`  |
| 1144   | No file  | `5b738f50da4a`  |
| 1137   | No file  | `5b738f50da4a`  |
| 1132   | No file  | `5b738f50da4a`  |
| 1127   | No file  | `5b738f50da4a`  |
| 1122   | No file  | `5b738f50da4a`  |
| 1118   | No file  | `5b738f50da4a`  |
| 1114   | No file  | `5b738f50da4a`  |
| 1109   | No file  | `5b738f50da4a`  |
| 1102   | No file  | `5b738f50da4a`  |
| 1096   | No file  | `5b738f50da4a`  |
| 1088   | No file  | `5b738f50da4a`  |
| 1081   | No file  | `5b738f50da4a`  |
| 1076   | No file  | `5b738f50da4a`  |
| 1069   | No file  | `5b738f50da4a`  |
| 1064   | No file  | `5b738f50da4a`  |
| 1058   | No file  | `5b738f50da4a`  |
| 1051   | No file  | `5b738f50da4a`  |
| 1044   | No file  | `5b738f50da4a`  |
| 1036   | No file  | `5b738f50da4a`  |
| 1026   | No file  | `5b738f50da4a`  |
| 1016   | No file  | `5b738f50da4a`  |
| 1009   | No file  | `5b738f50da4a`  |
| 1005   | No file  | `5b738f50da4a`  |
| 1000   | No file  | `5b738f50da4a`  |
| 998    | No file  | `5b738f50da4a`  |
| 990    | No file  | `5b738f50da4a`  |
| 979    | No file  | `5b738f50da4a`  |
| 972    | No file  | `5b738f50da4a`  |
| 963    | No file  | `5b738f50da4a`  |
| 955    | No file  | `5b738f50da4a`  |
| 946    | No file  | `5b738f50da4a`  |
| 938    | No file  | `5b738f50da4a`  |
| 927    | No file  | `5b738f50da4a`  |
| 911    | No file  | `5b738f50da4a`  |
| 904    | No file  | `5b738f50da4a`  |
| 899    | No file  | `5b738f50da4a`  |
| 894    | No file  | `5b738f50da4a`  |
| 885    | No file  | `5b738f50da4a`  |
| 879    | No file  | `5b738f50da4a`  |
| 872    | No file  | `5b738f50da4a`  |
| 864    | No file  | `5b738f50da4a`  |
| 855    | No file  | `5b738f50da4a`  |
| 853    | No file  | `5b738f50da4a`  |
| 845    | No file  | `5b738f50da4a`  |
| 837    | No file  | `5b738f50da4a`  |
| 829    | No file  | `5b738f50da4a`  |
| 822    | No file  | `5b738f50da4a`  |
| 814    | No file  | `5b738f50da4a`  |
| 805    | No file  | `5b738f50da4a`  |
| 794    | No file  | `5b738f50da4a`  |
| 787    | No file  | `5b738f50da4a`  |
| 780    | No file  | `5b738f50da4a`  |
| 771    | No file  | `5b738f50da4a`  |
| 760    | No file  | `5b738f50da4a`  |
| 748    | No file  | `5b738f50da4a`  |
| 741    | No file  | `5b738f50da4a`  |
| 736    | No file  | `5b738f50da4a`  |
| 731    | No file  | `5b738f50da4a`  |
| 723    | No file  | `5b738f50da4a`  |
| 711    | No file  | `5b738f50da4a`  |
| 707    | No file  | `5b738f50da4a`  |
| 697    | No file  | `5b738f50da4a`  |
| 689    | No file  | `5b738f50da4a`  |
| 683    | No file  | `5b738f50da4a`  |
| 678    | No file  | `5b738f50da4a`  |
| 670    | No file  | `5b738f50da4a`  |
| 661    | No file  | `5b738f50da4a`  |
| 656    | No file  | `5b738f50da4a`  |
| 652    | No file  | `5b738f50da4a`  |
| 643    | No file  | `5b738f50da4a`  |
| 637    | No file  | `5b738f50da4a`  |
| 630    | No file  | `5b738f50da4a`  |
| 627    | No file  | `5b738f50da4a`  |
| 621    | No file  | `5b738f50da4a`  |
| 617    | No file  | `5b738f50da4a`  |
| 615    | No file  | `5b738f50da4a`  |
| 606    | No file  | `5b738f50da4a`  |
| 599    | No file  | `5b738f50da4a`  |
| 592    | No file  | `5b738f50da4a`  |
| 586    | No file  | `5b738f50da4a`  |
| 577    | No file  | `5b738f50da4a`  |
| 569    | No file  | `5b738f50da4a`  |
| 561    | No file  | `5b738f50da4a`  |
| 554    | No file  | `5b738f50da4a`  |
| 542    | No file  | `5b738f50da4a`  |
| 532    | No file  | `5b738f50da4a`  |
| 531    | No file  | `5b738f50da4a`  |
| 526    | No file  | `5b738f50da4a`  |
| 521    | No file  | `5b738f50da4a`  |
| 517    | No file  | `5b738f50da4a`  |
| 510    | No file  | `5b738f50da4a`  |
| 508    | No file  | `5b738f50da4a`  |
| 504    | No file  | `5b738f50da4a`  |
| 497    | No file  | `5b738f50da4a`  |
| 491    | No file  | `5b738f50da4a`  |
| 485    | No file  | `5b738f50da4a`  |
| 478    | No file  | `5b738f50da4a`  |
| 472    | No file  | `5b738f50da4a`  |
| 466    | No file  | `5b738f50da4a`  |
| 457    | No file  | `5b738f50da4a`  |
| 452    | No file  | `5b738f50da4a`  |
| 449    | No file  | `5b738f50da4a`  |
| 435    | No file  | `5b738f50da4a`  |

<!-- versions:end -->

## Companion Files

| File                          | Required | Role                                                                                      |
| ----------------------------- | -------- | ----------------------------------------------------------------------------------------- |
| `battleroyaleitemoffset.dbss` | Optional | Where each row of `battleroyaleitem.dbss` sits. The parser walks the main file without it |

The handler names the items with LOC type 0 from `languagedata_*.loc` when it
is loaded.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type       | Field | Notes                                                        |
| ------- | ---------- | ----- | ------------------------------------------------------------ |
| `+0x00` | u32        | count | Number of rows: `11` up to client 1771, `0` from client 1774 |
| `+0x04` | Row[count] | rows  | See Row                                                      |

### Row (25 bytes)

| Offset  | Type | Field        | Notes                                             |
| ------- | ---- | ------------ | ------------------------------------------------- |
| `+0x00` | u32  | item_key     | `ItemKey`, unique: `723160` (Elixir of Swiftness) |
| `+0x04` | u32  | item_key_dup | Equals `item_key`                                 |
| `+0x08` | u32  | price        | `Price`: `1` to `4`                               |
| `+0x0C` | u8   | item_type    | `ItemType`: `0`, `1` and `2`                      |
| `+0x0D` | i64  | default_set  | `DefaultSet`: `10` for item `724501`, else `0`    |
| `+0x15` | i32  | slot_no      | `SlotNo`: `0` for item `724501`, else `-1`        |

### `battleroyaleitemoffset.dbss`

Bare offset table into `battleroyaleitem.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                    |
| ------- | ----------------- | ----- | ---------------------------------------- |
| `+0x00` | u32               | count | Equals the `battleroyaleitem.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                           |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                            |
| ------- | ---- | ----------- | ------------------------------------------------ |
| `+0x00` | u32  | item_key    | Key of the row it points at                      |
| `+0x04` | u32  | data_offset | Absolute offset of `item_key_dup`                |
| `+0x08` | u32  | data_size   | `21` on every row: the row without the first key |

## Layout 1

No `item_key_dup`. `data_offset` points at `item_key`.

### Row (21 bytes)

| Offset  | Type | Field       | Notes |
| ------- | ---- | ----------- | ----- |
| `+0x00` | u32  | item_key    |       |
| `+0x04` | u32  | price       |       |
| `+0x08` | u8   | item_type   |       |
| `+0x09` | i64  | default_set |       |
| `+0x11` | i32  | slot_no     |       |

## Field Names

The names are the columns of the `BattleRoyaleItem_Table` sheet of the
version 1784 server datasheets. All 11 rows of client 1771 equal the sheet
in every column.

## Notes

- A file with no rows fits every layout. The doc check and the parser read it
  with Layout 2.
- The handler for the small option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_dbss/value_tables/tables.py`.
