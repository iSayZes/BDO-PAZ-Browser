# `autochessexperience.dbss` Format

## Purpose

The experience each level of the auto chess minigame needs, `100` at level 1
to `4000` at level 10. Clients 1286 to 1360 ship the file empty, and it is
gone from client 2567.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes | Records       | Row bytes |
| ------ | -------------- | -------------------------------- | ----- | ------------- | --------- |
| 1      | 1286 and later | `autochessexperience.dbss`       | 124   | 10 Row        | 12        |
| 1      | 1286 and later | `autochessexperienceoffset.dbss` | 124   | 10 Offset Row | 12        |

| Layout | File                             | Known          | Unknown    |
| ------ | -------------------------------- | -------------- | ---------- |
| 1      | `autochessexperience.dbss`       | 124 B (100.0%) | 0 B (0.0%) |
| 1      | `autochessexperienceoffset.dbss` | 124 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `03df8b5166c2`  |
| 3561   | No file  | `03df8b5166c2`  |
| 3537   | No file  | `03df8b5166c2`  |
| 3483   | No file  | `03df8b5166c2`  |
| 3482   | No file  | `03df8b5166c2`  |
| 3474   | No file  | `03df8b5166c2`  |
| 3473   | No file  | `03df8b5166c2`  |
| 3464   | No file  | `03df8b5166c2`  |
| 3458   | No file  | `03df8b5166c2`  |
| 3454   | No file  | `03df8b5166c2`  |
| 3444   | No file  | `03df8b5166c2`  |
| 3435   | No file  | `03df8b5166c2`  |
| 3426   | No file  | `03df8b5166c2`  |
| 3418   | No file  | `03df8b5166c2`  |
| 3412   | No file  | `03df8b5166c2`  |
| 3402   | No file  | `03df8b5166c2`  |
| 3396   | No file  | `03df8b5166c2`  |
| 3387   | No file  | `03df8b5166c2`  |
| 3381   | No file  | `03df8b5166c2`  |
| 3373   | No file  | `03df8b5166c2`  |
| 3364   | No file  | `03df8b5166c2`  |
| 3356   | No file  | `03df8b5166c2`  |
| 3349   | No file  | `03df8b5166c2`  |
| 3342   | No file  | `03df8b5166c2`  |
| 3335   | No file  | `03df8b5166c2`  |
| 3326   | No file  | `03df8b5166c2`  |
| 3321   | No file  | `03df8b5166c2`  |
| 3314   | No file  | `03df8b5166c2`  |
| 3303   | No file  | `03df8b5166c2`  |
| 3302   | No file  | `03df8b5166c2`  |
| 3293   | No file  | `03df8b5166c2`  |
| 3283   | No file  | `03df8b5166c2`  |
| 3275   | No file  | `03df8b5166c2`  |
| 3267   | No file  | `03df8b5166c2`  |
| 3258   | No file  | `03df8b5166c2`  |
| 3251   | No file  | `03df8b5166c2`  |
| 3242   | No file  | `03df8b5166c2`  |
| 3235   | No file  | `03df8b5166c2`  |
| 3229   | No file  | `03df8b5166c2`  |
| 3212   | No file  | `03df8b5166c2`  |
| 3203   | No file  | `03df8b5166c2`  |
| 3193   | No file  | `03df8b5166c2`  |
| 3186   | No file  | `03df8b5166c2`  |
| 3177   | No file  | `03df8b5166c2`  |
| 3169   | No file  | `03df8b5166c2`  |
| 3158   | No file  | `03df8b5166c2`  |
| 3151   | No file  | `03df8b5166c2`  |
| 3144   | No file  | `03df8b5166c2`  |
| 3133   | No file  | `03df8b5166c2`  |
| 3125   | No file  | `03df8b5166c2`  |
| 3118   | No file  | `03df8b5166c2`  |
| 3111   | No file  | `03df8b5166c2`  |
| 3103   | No file  | `03df8b5166c2`  |
| 3095   | No file  | `03df8b5166c2`  |
| 3086   | No file  | `03df8b5166c2`  |
| 3072   | No file  | `03df8b5166c2`  |
| 3062   | No file  | `03df8b5166c2`  |
| 3052   | No file  | `03df8b5166c2`  |
| 3045   | No file  | `03df8b5166c2`  |
| 3037   | No file  | `03df8b5166c2`  |
| 3030   | No file  | `03df8b5166c2`  |
| 3021   | No file  | `03df8b5166c2`  |
| 3012   | No file  | `03df8b5166c2`  |
| 3002   | No file  | `03df8b5166c2`  |
| 2995   | No file  | `03df8b5166c2`  |
| 2987   | No file  | `03df8b5166c2`  |
| 2978   | No file  | `03df8b5166c2`  |
| 2970   | No file  | `03df8b5166c2`  |
| 2959   | No file  | `03df8b5166c2`  |
| 2951   | No file  | `03df8b5166c2`  |
| 2942   | No file  | `03df8b5166c2`  |
| 2935   | No file  | `03df8b5166c2`  |
| 2932   | No file  | `03df8b5166c2`  |
| 2923   | No file  | `03df8b5166c2`  |
| 2919   | No file  | `03df8b5166c2`  |
| 2907   | No file  | `03df8b5166c2`  |
| 2900   | No file  | `03df8b5166c2`  |
| 2891   | No file  | `03df8b5166c2`  |
| 2882   | No file  | `03df8b5166c2`  |
| 2872   | No file  | `03df8b5166c2`  |
| 2863   | No file  | `03df8b5166c2`  |
| 2855   | No file  | `03df8b5166c2`  |
| 2849   | No file  | `03df8b5166c2`  |
| 2844   | No file  | `03df8b5166c2`  |
| 2834   | No file  | `03df8b5166c2`  |
| 2825   | No file  | `03df8b5166c2`  |
| 2819   | No file  | `03df8b5166c2`  |
| 2811   | No file  | `03df8b5166c2`  |
| 2803   | No file  | `03df8b5166c2`  |
| 2794   | No file  | `03df8b5166c2`  |
| 2783   | No file  | `03df8b5166c2`  |
| 2774   | No file  | `03df8b5166c2`  |
| 2765   | No file  | `03df8b5166c2`  |
| 2756   | No file  | `03df8b5166c2`  |
| 2750   | No file  | `03df8b5166c2`  |
| 2743   | No file  | `03df8b5166c2`  |
| 2736   | No file  | `03df8b5166c2`  |
| 2726   | No file  | `03df8b5166c2`  |
| 2717   | No file  | `03df8b5166c2`  |
| 2709   | No file  | `03df8b5166c2`  |
| 2703   | No file  | `03df8b5166c2`  |
| 2695   | No file  | `03df8b5166c2`  |
| 2684   | No file  | `03df8b5166c2`  |
| 2672   | No file  | `03df8b5166c2`  |
| 2665   | No file  | `03df8b5166c2`  |
| 2657   | No file  | `03df8b5166c2`  |
| 2649   | No file  | `03df8b5166c2`  |
| 2644   | No file  | `03df8b5166c2`  |
| 2637   | No file  | `03df8b5166c2`  |
| 2629   | No file  | `03df8b5166c2`  |
| 2619   | No file  | `03df8b5166c2`  |
| 2612   | No file  | `03df8b5166c2`  |
| 2606   | No file  | `03df8b5166c2`  |
| 2602   | No file  | `03df8b5166c2`  |
| 2601   | No file  | `03df8b5166c2`  |
| 2592   | No file  | `03df8b5166c2`  |
| 2583   | No file  | `03df8b5166c2`  |
| 2575   | No file  | `03df8b5166c2`  |
| 2567   | No file  | `03df8b5166c2`  |
| 2560   | Layout 1 | `03df8b5166c2`  |
| 2553   | Layout 1 | `03df8b5166c2`  |
| 2545   | Layout 1 | `03df8b5166c2`  |
| 2538   | Layout 1 | `03df8b5166c2`  |
| 2529   | Layout 1 | `03df8b5166c2`  |
| 2519   | Layout 1 | `03df8b5166c2`  |
| 2513   | Layout 1 | `03df8b5166c2`  |
| 2510   | Layout 1 | `03df8b5166c2`  |
| 2507   | Layout 1 | `03df8b5166c2`  |
| 2503   | Layout 1 | `03df8b5166c2`  |
| 2498   | Layout 1 | `03df8b5166c2`  |
| 2492   | Layout 1 | `03df8b5166c2`  |
| 2487   | Layout 1 | `03df8b5166c2`  |
| 2480   | Layout 1 | `03df8b5166c2`  |
| 2474   | Layout 1 | `03df8b5166c2`  |
| 2468   | Layout 1 | `03df8b5166c2`  |
| 2460   | Layout 1 | `03df8b5166c2`  |
| 2453   | Layout 1 | `03df8b5166c2`  |
| 2444   | Layout 1 | `03df8b5166c2`  |
| 2438   | Layout 1 | `03df8b5166c2`  |
| 2434   | Layout 1 | `03df8b5166c2`  |
| 2429   | Layout 1 | `03df8b5166c2`  |
| 2421   | Layout 1 | `03df8b5166c2`  |
| 2414   | Layout 1 | `03df8b5166c2`  |
| 2407   | Layout 1 | `03df8b5166c2`  |
| 2401   | Layout 1 | `03df8b5166c2`  |
| 2397   | Layout 1 | `03df8b5166c2`  |
| 2393   | Layout 1 | `03df8b5166c2`  |
| 2384   | Layout 1 | `03df8b5166c2`  |
| 2378   | Layout 1 | `03df8b5166c2`  |
| 2372   | Layout 1 | `03df8b5166c2`  |
| 2358   | Layout 1 | `03df8b5166c2`  |
| 2352   | Layout 1 | `03df8b5166c2`  |
| 2347   | Layout 1 | `03df8b5166c2`  |
| 2343   | Layout 1 | `03df8b5166c2`  |
| 2335   | Layout 1 | `03df8b5166c2`  |
| 2327   | Layout 1 | `03df8b5166c2`  |
| 2324   | Layout 1 | `03df8b5166c2`  |
| 2319   | Layout 1 | `03df8b5166c2`  |
| 2313   | Layout 1 | `03df8b5166c2`  |
| 2308   | Layout 1 | `03df8b5166c2`  |
| 2302   | Layout 1 | `03df8b5166c2`  |
| 2295   | Layout 1 | `03df8b5166c2`  |
| 2290   | Layout 1 | `03df8b5166c2`  |
| 2284   | Layout 1 | `03df8b5166c2`  |
| 2276   | Layout 1 | `03df8b5166c2`  |
| 2269   | Layout 1 | `03df8b5166c2`  |
| 2259   | Layout 1 | `03df8b5166c2`  |
| 2250   | Layout 1 | `03df8b5166c2`  |
| 2243   | Layout 1 | `03df8b5166c2`  |
| 2235   | Layout 1 | `03df8b5166c2`  |
| 2229   | Layout 1 | `03df8b5166c2`  |
| 2224   | Layout 1 | `03df8b5166c2`  |
| 2218   | Layout 1 | `03df8b5166c2`  |
| 2215   | Layout 1 | `03df8b5166c2`  |
| 2207   | Layout 1 | `03df8b5166c2`  |
| 2203   | Layout 1 | `03df8b5166c2`  |
| 2196   | Layout 1 | `03df8b5166c2`  |
| 2192   | Layout 1 | `03df8b5166c2`  |
| 2189   | Layout 1 | `03df8b5166c2`  |
| 2183   | Layout 1 | `03df8b5166c2`  |
| 2179   | Layout 1 | `03df8b5166c2`  |
| 2171   | Layout 1 | `03df8b5166c2`  |
| 2163   | Layout 1 | `03df8b5166c2`  |
| 2156   | Layout 1 | `03df8b5166c2`  |
| 2151   | Layout 1 | `03df8b5166c2`  |
| 2147   | Layout 1 | `03df8b5166c2`  |
| 2142   | Layout 1 | `03df8b5166c2`  |
| 2138   | Layout 1 | `03df8b5166c2`  |
| 2134   | Layout 1 | `03df8b5166c2`  |
| 2130   | Layout 1 | `03df8b5166c2`  |
| 2122   | Layout 1 | `03df8b5166c2`  |
| 2107   | Layout 1 | `03df8b5166c2`  |
| 2098   | Layout 1 | `03df8b5166c2`  |
| 2089   | Layout 1 | `03df8b5166c2`  |
| 2081   | Layout 1 | `03df8b5166c2`  |
| 2073   | Layout 1 | `03df8b5166c2`  |
| 2067   | Layout 1 | `03df8b5166c2`  |
| 2063   | Layout 1 | `03df8b5166c2`  |
| 2059   | Layout 1 | `03df8b5166c2`  |
| 2052   | Layout 1 | `03df8b5166c2`  |
| 2044   | Layout 1 | `03df8b5166c2`  |
| 2039   | Layout 1 | `03df8b5166c2`  |
| 2032   | Layout 1 | `03df8b5166c2`  |
| 2025   | Layout 1 | `03df8b5166c2`  |
| 2011   | Layout 1 | `03df8b5166c2`  |
| 2005   | Layout 1 | `03df8b5166c2`  |
| 2000   | Layout 1 | `03df8b5166c2`  |
| 1996   | Layout 1 | `03df8b5166c2`  |
| 1991   | Layout 1 | `03df8b5166c2`  |
| 1985   | Layout 1 | `03df8b5166c2`  |
| 1980   | Layout 1 | `03df8b5166c2`  |
| 1969   | Layout 1 | `03df8b5166c2`  |
| 1964   | Layout 1 | `03df8b5166c2`  |
| 1958   | Layout 1 | `03df8b5166c2`  |
| 1950   | Layout 1 | `03df8b5166c2`  |
| 1945   | Layout 1 | `03df8b5166c2`  |
| 1937   | Layout 1 | `03df8b5166c2`  |
| 1933   | Layout 1 | `03df8b5166c2`  |
| 1927   | Layout 1 | `03df8b5166c2`  |
| 1921   | Layout 1 | `03df8b5166c2`  |
| 1914   | Layout 1 | `03df8b5166c2`  |
| 1908   | Layout 1 | `03df8b5166c2`  |
| 1897   | Layout 1 | `03df8b5166c2`  |
| 1892   | Layout 1 | `03df8b5166c2`  |
| 1886   | Layout 1 | `03df8b5166c2`  |
| 1881   | Layout 1 | `03df8b5166c2`  |
| 1871   | Layout 1 | `03df8b5166c2`  |
| 1866   | Layout 1 | `03df8b5166c2`  |
| 1862   | Layout 1 | `03df8b5166c2`  |
| 1854   | Layout 1 | `03df8b5166c2`  |
| 1846   | Layout 1 | `03df8b5166c2`  |
| 1838   | Layout 1 | `03df8b5166c2`  |
| 1832   | Layout 1 | `03df8b5166c2`  |
| 1826   | Layout 1 | `03df8b5166c2`  |
| 1822   | Layout 1 | `03df8b5166c2`  |
| 1818   | Layout 1 | `03df8b5166c2`  |
| 1804   | Layout 1 | `03df8b5166c2`  |
| 1794   | Layout 1 | `03df8b5166c2`  |
| 1790   | Layout 1 | `03df8b5166c2`  |
| 1784   | Layout 1 | `03df8b5166c2`  |
| 1774   | Layout 1 | `03df8b5166c2`  |
| 1771   | Layout 1 | `03df8b5166c2`  |
| 1762   | Layout 1 | `03df8b5166c2`  |
| 1759   | Layout 1 | `03df8b5166c2`  |
| 1754   | Layout 1 | `03df8b5166c2`  |
| 1749   | Layout 1 | `03df8b5166c2`  |
| 1743   | Layout 1 | `03df8b5166c2`  |
| 1737   | Layout 1 | `03df8b5166c2`  |
| 1731   | Layout 1 | `03df8b5166c2`  |
| 1725   | Layout 1 | `03df8b5166c2`  |
| 1717   | Layout 1 | `03df8b5166c2`  |
| 1710   | Layout 1 | `03df8b5166c2`  |
| 1704   | Layout 1 | `03df8b5166c2`  |
| 1698   | Layout 1 | `03df8b5166c2`  |
| 1690   | Layout 1 | `03df8b5166c2`  |
| 1685   | Layout 1 | `03df8b5166c2`  |
| 1680   | Layout 1 | `03df8b5166c2`  |
| 1674   | Layout 1 | `03df8b5166c2`  |
| 1668   | Layout 1 | `03df8b5166c2`  |
| 1659   | Layout 1 | `03df8b5166c2`  |
| 1649   | Layout 1 | `03df8b5166c2`  |
| 1642   | Layout 1 | `03df8b5166c2`  |
| 1636   | Layout 1 | `03df8b5166c2`  |
| 1628   | Layout 1 | `03df8b5166c2`  |
| 1622   | Layout 1 | `03df8b5166c2`  |
| 1614   | Layout 1 | `03df8b5166c2`  |
| 1608   | Layout 1 | `03df8b5166c2`  |
| 1602   | Layout 1 | `03df8b5166c2`  |
| 1598   | Layout 1 | `03df8b5166c2`  |
| 1594   | Layout 1 | `03df8b5166c2`  |
| 1590   | Layout 1 | `03df8b5166c2`  |
| 1587   | Layout 1 | `03df8b5166c2`  |
| 1584   | Layout 1 | `03df8b5166c2`  |
| 1579   | Layout 1 | `03df8b5166c2`  |
| 1572   | Layout 1 | `03df8b5166c2`  |
| 1565   | Layout 1 | `03df8b5166c2`  |
| 1559   | Layout 1 | `03df8b5166c2`  |
| 1554   | Layout 1 | `03df8b5166c2`  |
| 1547   | Layout 1 | `03df8b5166c2`  |
| 1537   | Layout 1 | `03df8b5166c2`  |
| 1529   | Layout 1 | `03df8b5166c2`  |
| 1524   | Layout 1 | `03df8b5166c2`  |
| 1519   | Layout 1 | `03df8b5166c2`  |
| 1509   | Layout 1 | `03df8b5166c2`  |
| 1506   | Layout 1 | `03df8b5166c2`  |
| 1504   | Layout 1 | `03df8b5166c2`  |
| 1500   | Layout 1 | `03df8b5166c2`  |
| 1493   | Layout 1 | `03df8b5166c2`  |
| 1489   | Layout 1 | `03df8b5166c2`  |
| 1485   | Layout 1 | `03df8b5166c2`  |
| 1481   | Layout 1 | `03df8b5166c2`  |
| 1474   | Layout 1 | `03df8b5166c2`  |
| 1466   | Layout 1 | `03df8b5166c2`  |
| 1462   | Layout 1 | `03df8b5166c2`  |
| 1459   | Layout 1 | `03df8b5166c2`  |
| 1453   | Layout 1 | `03df8b5166c2`  |
| 1450   | Layout 1 | `03df8b5166c2`  |
| 1445   | Layout 1 | `03df8b5166c2`  |
| 1439   | Layout 1 | `03df8b5166c2`  |
| 1433   | Layout 1 | `03df8b5166c2`  |
| 1430   | Layout 1 | `03df8b5166c2`  |
| 1426   | Layout 1 | `03df8b5166c2`  |
| 1421   | Layout 1 | `03df8b5166c2`  |
| 1417   | Layout 1 | `03df8b5166c2`  |
| 1416   | Layout 1 | `03df8b5166c2`  |
| 1409   | Layout 1 | `03df8b5166c2`  |
| 1405   | Layout 1 | `03df8b5166c2`  |
| 1401   | Layout 1 | `03df8b5166c2`  |
| 1396   | Layout 1 | `03df8b5166c2`  |
| 1391   | Layout 1 | `03df8b5166c2`  |
| 1390   | Layout 1 | `03df8b5166c2`  |
| 1386   | Layout 1 | `03df8b5166c2`  |
| 1381   | Layout 1 | `03df8b5166c2`  |
| 1379   | Layout 1 | `03df8b5166c2`  |
| 1372   | Layout 1 | `03df8b5166c2`  |
| 1366   | Layout 1 | `03df8b5166c2`  |
| 1364   | Layout 1 | `03df8b5166c2`  |
| 1363   | Layout 1 | `03df8b5166c2`  |
| 1360   | Layout 1 | `03df8b5166c2`  |
| 1358   | Layout 1 | `03df8b5166c2`  |
| 1355   | Layout 1 | `03df8b5166c2`  |
| 1351   | Layout 1 | `03df8b5166c2`  |
| 1348   | Layout 1 | `03df8b5166c2`  |
| 1346   | Layout 1 | `03df8b5166c2`  |
| 1341   | Layout 1 | `03df8b5166c2`  |
| 1340   | Layout 1 | `03df8b5166c2`  |
| 1338   | Layout 1 | `03df8b5166c2`  |
| 1335   | Layout 1 | `03df8b5166c2`  |
| 1333   | Layout 1 | `03df8b5166c2`  |
| 1329   | Layout 1 | `03df8b5166c2`  |
| 1327   | Layout 1 | `03df8b5166c2`  |
| 1324   | Layout 1 | `03df8b5166c2`  |
| 1321   | Layout 1 | `03df8b5166c2`  |
| 1319   | Layout 1 | `03df8b5166c2`  |
| 1318   | Layout 1 | `03df8b5166c2`  |
| 1316   | Layout 1 | `03df8b5166c2`  |
| 1313   | Layout 1 | `03df8b5166c2`  |
| 1311   | Layout 1 | `03df8b5166c2`  |
| 1309   | Layout 1 | `03df8b5166c2`  |
| 1304   | Layout 1 | `03df8b5166c2`  |
| 1292   | Layout 1 | `03df8b5166c2`  |
| 1286   | Layout 1 | `03df8b5166c2`  |
| 1280   | No file  | `03df8b5166c2`  |
| 1276   | No file  | `03df8b5166c2`  |
| 1267   | No file  | `03df8b5166c2`  |
| 1261   | No file  | `03df8b5166c2`  |
| 1256   | No file  | `03df8b5166c2`  |
| 1250   | No file  | `03df8b5166c2`  |
| 1246   | No file  | `03df8b5166c2`  |
| 1239   | No file  | `03df8b5166c2`  |
| 1230   | No file  | `03df8b5166c2`  |
| 1226   | No file  | `03df8b5166c2`  |
| 1220   | No file  | `03df8b5166c2`  |
| 1217   | No file  | `03df8b5166c2`  |
| 1211   | No file  | `03df8b5166c2`  |
| 1210   | No file  | `03df8b5166c2`  |
| 1208   | No file  | `03df8b5166c2`  |
| 1203   | No file  | `03df8b5166c2`  |
| 1197   | No file  | `03df8b5166c2`  |
| 1194   | No file  | `03df8b5166c2`  |
| 1192   | No file  | `03df8b5166c2`  |
| 1187   | No file  | `03df8b5166c2`  |
| 1183   | No file  | `03df8b5166c2`  |
| 1177   | No file  | `03df8b5166c2`  |
| 1173   | No file  | `03df8b5166c2`  |
| 1167   | No file  | `03df8b5166c2`  |
| 1164   | No file  | `03df8b5166c2`  |
| 1156   | No file  | `03df8b5166c2`  |
| 1149   | No file  | `03df8b5166c2`  |
| 1144   | No file  | `03df8b5166c2`  |
| 1137   | No file  | `03df8b5166c2`  |
| 1132   | No file  | `03df8b5166c2`  |
| 1127   | No file  | `03df8b5166c2`  |
| 1122   | No file  | `03df8b5166c2`  |
| 1118   | No file  | `03df8b5166c2`  |
| 1114   | No file  | `03df8b5166c2`  |
| 1109   | No file  | `03df8b5166c2`  |
| 1102   | No file  | `03df8b5166c2`  |
| 1096   | No file  | `03df8b5166c2`  |
| 1088   | No file  | `03df8b5166c2`  |
| 1081   | No file  | `03df8b5166c2`  |
| 1076   | No file  | `03df8b5166c2`  |
| 1069   | No file  | `03df8b5166c2`  |
| 1064   | No file  | `03df8b5166c2`  |
| 1058   | No file  | `03df8b5166c2`  |
| 1051   | No file  | `03df8b5166c2`  |
| 1044   | No file  | `03df8b5166c2`  |
| 1036   | No file  | `03df8b5166c2`  |
| 1026   | No file  | `03df8b5166c2`  |
| 1016   | No file  | `03df8b5166c2`  |
| 1009   | No file  | `03df8b5166c2`  |
| 1005   | No file  | `03df8b5166c2`  |
| 1000   | No file  | `03df8b5166c2`  |
| 998    | No file  | `03df8b5166c2`  |
| 990    | No file  | `03df8b5166c2`  |
| 979    | No file  | `03df8b5166c2`  |
| 972    | No file  | `03df8b5166c2`  |
| 963    | No file  | `03df8b5166c2`  |
| 955    | No file  | `03df8b5166c2`  |
| 946    | No file  | `03df8b5166c2`  |
| 938    | No file  | `03df8b5166c2`  |
| 927    | No file  | `03df8b5166c2`  |
| 911    | No file  | `03df8b5166c2`  |
| 904    | No file  | `03df8b5166c2`  |
| 899    | No file  | `03df8b5166c2`  |
| 894    | No file  | `03df8b5166c2`  |
| 885    | No file  | `03df8b5166c2`  |
| 879    | No file  | `03df8b5166c2`  |
| 872    | No file  | `03df8b5166c2`  |
| 864    | No file  | `03df8b5166c2`  |
| 855    | No file  | `03df8b5166c2`  |
| 853    | No file  | `03df8b5166c2`  |
| 845    | No file  | `03df8b5166c2`  |
| 837    | No file  | `03df8b5166c2`  |
| 829    | No file  | `03df8b5166c2`  |
| 822    | No file  | `03df8b5166c2`  |
| 814    | No file  | `03df8b5166c2`  |
| 805    | No file  | `03df8b5166c2`  |
| 794    | No file  | `03df8b5166c2`  |
| 787    | No file  | `03df8b5166c2`  |
| 780    | No file  | `03df8b5166c2`  |
| 771    | No file  | `03df8b5166c2`  |
| 760    | No file  | `03df8b5166c2`  |
| 748    | No file  | `03df8b5166c2`  |
| 741    | No file  | `03df8b5166c2`  |
| 736    | No file  | `03df8b5166c2`  |
| 731    | No file  | `03df8b5166c2`  |
| 723    | No file  | `03df8b5166c2`  |
| 711    | No file  | `03df8b5166c2`  |
| 707    | No file  | `03df8b5166c2`  |
| 697    | No file  | `03df8b5166c2`  |
| 689    | No file  | `03df8b5166c2`  |
| 683    | No file  | `03df8b5166c2`  |
| 678    | No file  | `03df8b5166c2`  |
| 670    | No file  | `03df8b5166c2`  |
| 661    | No file  | `03df8b5166c2`  |
| 656    | No file  | `03df8b5166c2`  |
| 652    | No file  | `03df8b5166c2`  |
| 643    | No file  | `03df8b5166c2`  |
| 637    | No file  | `03df8b5166c2`  |
| 630    | No file  | `03df8b5166c2`  |
| 627    | No file  | `03df8b5166c2`  |
| 621    | No file  | `03df8b5166c2`  |
| 617    | No file  | `03df8b5166c2`  |
| 615    | No file  | `03df8b5166c2`  |
| 606    | No file  | `03df8b5166c2`  |
| 599    | No file  | `03df8b5166c2`  |
| 592    | No file  | `03df8b5166c2`  |
| 586    | No file  | `03df8b5166c2`  |
| 577    | No file  | `03df8b5166c2`  |
| 569    | No file  | `03df8b5166c2`  |
| 561    | No file  | `03df8b5166c2`  |
| 554    | No file  | `03df8b5166c2`  |
| 542    | No file  | `03df8b5166c2`  |
| 532    | No file  | `03df8b5166c2`  |
| 531    | No file  | `03df8b5166c2`  |
| 526    | No file  | `03df8b5166c2`  |
| 521    | No file  | `03df8b5166c2`  |
| 517    | No file  | `03df8b5166c2`  |
| 510    | No file  | `03df8b5166c2`  |
| 508    | No file  | `03df8b5166c2`  |
| 504    | No file  | `03df8b5166c2`  |
| 497    | No file  | `03df8b5166c2`  |
| 491    | No file  | `03df8b5166c2`  |
| 485    | No file  | `03df8b5166c2`  |
| 478    | No file  | `03df8b5166c2`  |
| 472    | No file  | `03df8b5166c2`  |
| 466    | No file  | `03df8b5166c2`  |
| 457    | No file  | `03df8b5166c2`  |
| 452    | No file  | `03df8b5166c2`  |
| 449    | No file  | `03df8b5166c2`  |
| 435    | No file  | `03df8b5166c2`  |

<!-- versions:end -->

## Companion Files

| File                             | Required | Role                                                                                              |
| -------------------------------- | -------- | ------------------------------------------------------------------------------------------------- |
| `autochessexperienceoffset.dbss` | Optional | `level -> (data_offset, data_size)` of every row. The rows are fixed size and are read without it |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type       | Field | Notes                               |
| ------- | ---------- | ----- | ----------------------------------- |
| `+0x00` | u32        | count | Number of rows: `10` on client 1784 |
| `+0x04` | Row[count] | rows  | See Row                             |

### Row (12 bytes)

| Offset  | Type | Field    | Notes                                                                                   |
| ------- | ---- | -------- | --------------------------------------------------------------------------------------- |
| `+0x00` | u32  | level    | `LEVEL`: `1` to `10`                                                                    |
| `+0x04` | i64  | need_exp | `NeedEXP`: `100`, `200`, `400`, `600`, `800`, `1200`, `1600`, `2000`, `3000` and `4000` |

### `autochessexperienceoffset.dbss`

Bare offset table into `autochessexperience.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                       |
| ------- | ----------------- | ----- | ------------------------------------------- |
| `+0x00` | u32               | count | Equals the `autochessexperience.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                              |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                         |
| ------- | ---- | ----------- | ----------------------------- |
| `+0x00` | u32  | level       | Level of the row it points at |
| `+0x04` | u32  | data_offset | Offset of the row, at `level` |
| `+0x08` | u32  | data_size   | `12`, the row size            |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`.

## Field Names

The names are the columns of the `LevelOption` sheet of the version 1784
server datasheets. All 10 rows equal the sheet.

## Notes

- The experience gained at once is `acquire_experience` (`100`) in
  [`autochessoption.bss`](../bss/autochessoption_bss.md).
- The handler (`_dbss/autochessexperience/`) shows one row per level.
