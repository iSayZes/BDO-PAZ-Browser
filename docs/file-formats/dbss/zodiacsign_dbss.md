# `zodiacsign.dbss` Format

## Purpose

Defines the 12 BDO horoscope (zodiac) signs. Each record stores star-position coordinates, constellation-edge pairs, a Korean constellation name and personality-trait text, two texture-asset paths and the dates the sign runs from and to.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records       | Row bytes                  |
| ------ | -------------- | ----------------------- | ----- | ------------- | -------------------------- |
| 2      | 1346 and later | `zodiacsign.dbss`       | 4,810 | 12 Record     | 360 to 434, 400 on average |
| 2      | 1346 and later | `zodiacsignoffset.dbss` | 112   | 12 Offset Row | 9                          |
| 1      | 1250 to 1341   | `zodiacsign.dbss`       | 5,158 | 12 Record     | 389 to 463, 430 on average |
| 1      | 1250 to 1341   | `zodiacsignoffset.dbss` | 112   | 12 Offset Row | 9                          |

| Layout | File                    | Known           | Unknown     |
| ------ | ----------------------- | --------------- | ----------- |
| 2      | `zodiacsign.dbss`       | 4,762 B (99.0%) | 48 B (1.0%) |
| 2      | `zodiacsignoffset.dbss` | 112 B (100.0%)  | 0 B (0.0%)  |
| 1      | `zodiacsign.dbss`       | 5,110 B (99.1%) | 48 B (0.9%) |
| 1      | `zodiacsignoffset.dbss` | 112 B (100.0%)  | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `3dfdccf86210`  |
| 3561   | Layout 2 | `3dfdccf86210`  |
| 3537   | Layout 2 | `3dfdccf86210`  |
| 3483   | Layout 2 | `3dfdccf86210`  |
| 3482   | Layout 2 | `3dfdccf86210`  |
| 3474   | Layout 2 | `3dfdccf86210`  |
| 3473   | Layout 2 | `3dfdccf86210`  |
| 3464   | Layout 2 | `3dfdccf86210`  |
| 3458   | Layout 2 | `3dfdccf86210`  |
| 3454   | Layout 2 | `3dfdccf86210`  |
| 3444   | Layout 2 | `3dfdccf86210`  |
| 3435   | Layout 2 | `3dfdccf86210`  |
| 3426   | Layout 2 | `3dfdccf86210`  |
| 3418   | Layout 2 | `3dfdccf86210`  |
| 3412   | Layout 2 | `3dfdccf86210`  |
| 3402   | Layout 2 | `3dfdccf86210`  |
| 3396   | Layout 2 | `3dfdccf86210`  |
| 3387   | Layout 2 | `3dfdccf86210`  |
| 3381   | Layout 2 | `3dfdccf86210`  |
| 3373   | Layout 2 | `3dfdccf86210`  |
| 3364   | Layout 2 | `3dfdccf86210`  |
| 3356   | Layout 2 | `3dfdccf86210`  |
| 3349   | Layout 2 | `3dfdccf86210`  |
| 3342   | Layout 2 | `3dfdccf86210`  |
| 3335   | Layout 2 | `3dfdccf86210`  |
| 3326   | Layout 2 | `3dfdccf86210`  |
| 3321   | Layout 2 | `3dfdccf86210`  |
| 3314   | Layout 2 | `3dfdccf86210`  |
| 3303   | Layout 2 | `3dfdccf86210`  |
| 3302   | Layout 2 | `3dfdccf86210`  |
| 3293   | Layout 2 | `3dfdccf86210`  |
| 3283   | Layout 2 | `3dfdccf86210`  |
| 3275   | Layout 2 | `3dfdccf86210`  |
| 3267   | Layout 2 | `3dfdccf86210`  |
| 3258   | Layout 2 | `3dfdccf86210`  |
| 3251   | Layout 2 | `3dfdccf86210`  |
| 3242   | Layout 2 | `3dfdccf86210`  |
| 3235   | Layout 2 | `3dfdccf86210`  |
| 3229   | Layout 2 | `3dfdccf86210`  |
| 3212   | Layout 2 | `3dfdccf86210`  |
| 3203   | Layout 2 | `3dfdccf86210`  |
| 3193   | Layout 2 | `3dfdccf86210`  |
| 3186   | Layout 2 | `3dfdccf86210`  |
| 3177   | Layout 2 | `3dfdccf86210`  |
| 3169   | Layout 2 | `3dfdccf86210`  |
| 3158   | Layout 2 | `3dfdccf86210`  |
| 3151   | Layout 2 | `3dfdccf86210`  |
| 3144   | Layout 2 | `3dfdccf86210`  |
| 3133   | Layout 2 | `3dfdccf86210`  |
| 3125   | Layout 2 | `3dfdccf86210`  |
| 3118   | Layout 2 | `3dfdccf86210`  |
| 3111   | Layout 2 | `3dfdccf86210`  |
| 3103   | Layout 2 | `3dfdccf86210`  |
| 3095   | Layout 2 | `3dfdccf86210`  |
| 3086   | Layout 2 | `3dfdccf86210`  |
| 3072   | Layout 2 | `3dfdccf86210`  |
| 3062   | Layout 2 | `3dfdccf86210`  |
| 3052   | Layout 2 | `3dfdccf86210`  |
| 3045   | Layout 2 | `3dfdccf86210`  |
| 3037   | Layout 2 | `3dfdccf86210`  |
| 3030   | Layout 2 | `3dfdccf86210`  |
| 3021   | Layout 2 | `3dfdccf86210`  |
| 3012   | Layout 2 | `3dfdccf86210`  |
| 3002   | Layout 2 | `3dfdccf86210`  |
| 2995   | Layout 2 | `3dfdccf86210`  |
| 2987   | Layout 2 | `3dfdccf86210`  |
| 2978   | Layout 2 | `3dfdccf86210`  |
| 2970   | Layout 2 | `3dfdccf86210`  |
| 2959   | Layout 2 | `3dfdccf86210`  |
| 2951   | Layout 2 | `3dfdccf86210`  |
| 2942   | Layout 2 | `3dfdccf86210`  |
| 2935   | Layout 2 | `3dfdccf86210`  |
| 2932   | Layout 2 | `3dfdccf86210`  |
| 2923   | Layout 2 | `3dfdccf86210`  |
| 2919   | Layout 2 | `3dfdccf86210`  |
| 2907   | Layout 2 | `3dfdccf86210`  |
| 2900   | Layout 2 | `3dfdccf86210`  |
| 2891   | Layout 2 | `3dfdccf86210`  |
| 2882   | Layout 2 | `3dfdccf86210`  |
| 2872   | Layout 2 | `3dfdccf86210`  |
| 2863   | Layout 2 | `3dfdccf86210`  |
| 2855   | Layout 2 | `3dfdccf86210`  |
| 2849   | Layout 2 | `3dfdccf86210`  |
| 2844   | Layout 2 | `3dfdccf86210`  |
| 2834   | Layout 2 | `3dfdccf86210`  |
| 2825   | Layout 2 | `3dfdccf86210`  |
| 2819   | Layout 2 | `3dfdccf86210`  |
| 2811   | Layout 2 | `3dfdccf86210`  |
| 2803   | Layout 2 | `3dfdccf86210`  |
| 2794   | Layout 2 | `3dfdccf86210`  |
| 2783   | Layout 2 | `3dfdccf86210`  |
| 2774   | Layout 2 | `3dfdccf86210`  |
| 2765   | Layout 2 | `3dfdccf86210`  |
| 2756   | Layout 2 | `3dfdccf86210`  |
| 2750   | Layout 2 | `3dfdccf86210`  |
| 2743   | Layout 2 | `3dfdccf86210`  |
| 2736   | Layout 2 | `3dfdccf86210`  |
| 2726   | Layout 2 | `3dfdccf86210`  |
| 2717   | Layout 2 | `3dfdccf86210`  |
| 2709   | Layout 2 | `3dfdccf86210`  |
| 2703   | Layout 2 | `3dfdccf86210`  |
| 2695   | Layout 2 | `3dfdccf86210`  |
| 2684   | Layout 2 | `3dfdccf86210`  |
| 2672   | Layout 2 | `3dfdccf86210`  |
| 2665   | Layout 2 | `3dfdccf86210`  |
| 2657   | Layout 2 | `3dfdccf86210`  |
| 2649   | Layout 2 | `3dfdccf86210`  |
| 2644   | Layout 2 | `3dfdccf86210`  |
| 2637   | Layout 2 | `3dfdccf86210`  |
| 2629   | Layout 2 | `3dfdccf86210`  |
| 2619   | Layout 2 | `3dfdccf86210`  |
| 2612   | Layout 2 | `3dfdccf86210`  |
| 2606   | Layout 2 | `3dfdccf86210`  |
| 2602   | Layout 2 | `3dfdccf86210`  |
| 2601   | Layout 2 | `3dfdccf86210`  |
| 2592   | Layout 2 | `3dfdccf86210`  |
| 2583   | Layout 2 | `3dfdccf86210`  |
| 2575   | Layout 2 | `3dfdccf86210`  |
| 2567   | Layout 2 | `3dfdccf86210`  |
| 2560   | Layout 2 | `3dfdccf86210`  |
| 2553   | Layout 2 | `3dfdccf86210`  |
| 2545   | Layout 2 | `3dfdccf86210`  |
| 2538   | Layout 2 | `3dfdccf86210`  |
| 2529   | Layout 2 | `3dfdccf86210`  |
| 2519   | Layout 2 | `3dfdccf86210`  |
| 2513   | Layout 2 | `3dfdccf86210`  |
| 2510   | Layout 2 | `3dfdccf86210`  |
| 2507   | Layout 2 | `3dfdccf86210`  |
| 2503   | Layout 2 | `3dfdccf86210`  |
| 2498   | Layout 2 | `3dfdccf86210`  |
| 2492   | Layout 2 | `3dfdccf86210`  |
| 2487   | Layout 2 | `3dfdccf86210`  |
| 2480   | Layout 2 | `3dfdccf86210`  |
| 2474   | Layout 2 | `3dfdccf86210`  |
| 2468   | Layout 2 | `3dfdccf86210`  |
| 2460   | Layout 2 | `3dfdccf86210`  |
| 2453   | Layout 2 | `3dfdccf86210`  |
| 2444   | Layout 2 | `3dfdccf86210`  |
| 2438   | Layout 2 | `3dfdccf86210`  |
| 2434   | Layout 2 | `3dfdccf86210`  |
| 2429   | Layout 2 | `3dfdccf86210`  |
| 2421   | Layout 2 | `3dfdccf86210`  |
| 2414   | Layout 2 | `3dfdccf86210`  |
| 2407   | Layout 2 | `3dfdccf86210`  |
| 2401   | Layout 2 | `3dfdccf86210`  |
| 2397   | Layout 2 | `3dfdccf86210`  |
| 2393   | Layout 2 | `3dfdccf86210`  |
| 2384   | Layout 2 | `3dfdccf86210`  |
| 2378   | Layout 2 | `3dfdccf86210`  |
| 2372   | Layout 2 | `3dfdccf86210`  |
| 2358   | Layout 2 | `3dfdccf86210`  |
| 2352   | Layout 2 | `3dfdccf86210`  |
| 2347   | Layout 2 | `3dfdccf86210`  |
| 2343   | Layout 2 | `3dfdccf86210`  |
| 2335   | Layout 2 | `3dfdccf86210`  |
| 2327   | Layout 2 | `3dfdccf86210`  |
| 2324   | Layout 2 | `3dfdccf86210`  |
| 2319   | Layout 2 | `3dfdccf86210`  |
| 2313   | Layout 2 | `3dfdccf86210`  |
| 2308   | Layout 2 | `3dfdccf86210`  |
| 2302   | Layout 2 | `3dfdccf86210`  |
| 2295   | Layout 2 | `3dfdccf86210`  |
| 2290   | Layout 2 | `3dfdccf86210`  |
| 2284   | Layout 2 | `3dfdccf86210`  |
| 2276   | Layout 2 | `3dfdccf86210`  |
| 2269   | Layout 2 | `3dfdccf86210`  |
| 2259   | Layout 2 | `3dfdccf86210`  |
| 2250   | Layout 2 | `3dfdccf86210`  |
| 2243   | Layout 2 | `3dfdccf86210`  |
| 2235   | Layout 2 | `3dfdccf86210`  |
| 2229   | Layout 2 | `3dfdccf86210`  |
| 2224   | Layout 2 | `3dfdccf86210`  |
| 2218   | Layout 2 | `3dfdccf86210`  |
| 2215   | Layout 2 | `3dfdccf86210`  |
| 2207   | Layout 2 | `3dfdccf86210`  |
| 2203   | Layout 2 | `3dfdccf86210`  |
| 2196   | Layout 2 | `3dfdccf86210`  |
| 2192   | Layout 2 | `3dfdccf86210`  |
| 2189   | Layout 2 | `3dfdccf86210`  |
| 2183   | Layout 2 | `3dfdccf86210`  |
| 2179   | Layout 2 | `3dfdccf86210`  |
| 2171   | Layout 2 | `3dfdccf86210`  |
| 2163   | Layout 2 | `3dfdccf86210`  |
| 2156   | Layout 2 | `3dfdccf86210`  |
| 2151   | Layout 2 | `3dfdccf86210`  |
| 2147   | Layout 2 | `3dfdccf86210`  |
| 2142   | Layout 2 | `3dfdccf86210`  |
| 2138   | Layout 2 | `3dfdccf86210`  |
| 2134   | Layout 2 | `3dfdccf86210`  |
| 2130   | Layout 2 | `3dfdccf86210`  |
| 2122   | Layout 2 | `3dfdccf86210`  |
| 2107   | Layout 2 | `3dfdccf86210`  |
| 2098   | Layout 2 | `3dfdccf86210`  |
| 2089   | Layout 2 | `3dfdccf86210`  |
| 2081   | Layout 2 | `3dfdccf86210`  |
| 2073   | Layout 2 | `3dfdccf86210`  |
| 2067   | Layout 2 | `3dfdccf86210`  |
| 2063   | Layout 2 | `3dfdccf86210`  |
| 2059   | Layout 2 | `3dfdccf86210`  |
| 2052   | Layout 2 | `3dfdccf86210`  |
| 2044   | Layout 2 | `3dfdccf86210`  |
| 2039   | Layout 2 | `3dfdccf86210`  |
| 2032   | Layout 2 | `3dfdccf86210`  |
| 2025   | Layout 2 | `3dfdccf86210`  |
| 2011   | Layout 2 | `3dfdccf86210`  |
| 2005   | Layout 2 | `3dfdccf86210`  |
| 2000   | Layout 2 | `3dfdccf86210`  |
| 1996   | Layout 2 | `3dfdccf86210`  |
| 1991   | Layout 2 | `3dfdccf86210`  |
| 1985   | Layout 2 | `3dfdccf86210`  |
| 1980   | Layout 2 | `3dfdccf86210`  |
| 1969   | Layout 2 | `3dfdccf86210`  |
| 1964   | Layout 2 | `3dfdccf86210`  |
| 1958   | Layout 2 | `3dfdccf86210`  |
| 1950   | Layout 2 | `3dfdccf86210`  |
| 1945   | Layout 2 | `3dfdccf86210`  |
| 1937   | Layout 2 | `3dfdccf86210`  |
| 1933   | Layout 2 | `3dfdccf86210`  |
| 1927   | Layout 2 | `3dfdccf86210`  |
| 1921   | Layout 2 | `3dfdccf86210`  |
| 1914   | Layout 2 | `3dfdccf86210`  |
| 1908   | Layout 2 | `3dfdccf86210`  |
| 1897   | Layout 2 | `3dfdccf86210`  |
| 1892   | Layout 2 | `3dfdccf86210`  |
| 1886   | Layout 2 | `3dfdccf86210`  |
| 1881   | Layout 2 | `3dfdccf86210`  |
| 1871   | Layout 2 | `3dfdccf86210`  |
| 1866   | Layout 2 | `3dfdccf86210`  |
| 1862   | Layout 2 | `3dfdccf86210`  |
| 1854   | Layout 2 | `3dfdccf86210`  |
| 1846   | Layout 2 | `3dfdccf86210`  |
| 1838   | Layout 2 | `3dfdccf86210`  |
| 1832   | Layout 2 | `3dfdccf86210`  |
| 1826   | Layout 2 | `3dfdccf86210`  |
| 1822   | Layout 2 | `3dfdccf86210`  |
| 1818   | Layout 2 | `3dfdccf86210`  |
| 1804   | Layout 2 | `3dfdccf86210`  |
| 1794   | Layout 2 | `3dfdccf86210`  |
| 1790   | Layout 2 | `3dfdccf86210`  |
| 1784   | Layout 2 | `3dfdccf86210`  |
| 1774   | Layout 2 | `3dfdccf86210`  |
| 1771   | Layout 2 | `3dfdccf86210`  |
| 1762   | Layout 2 | `3dfdccf86210`  |
| 1759   | Layout 2 | `3dfdccf86210`  |
| 1754   | Layout 2 | `3dfdccf86210`  |
| 1749   | Layout 2 | `3dfdccf86210`  |
| 1743   | Layout 2 | `3dfdccf86210`  |
| 1737   | Layout 2 | `3dfdccf86210`  |
| 1731   | Layout 2 | `3dfdccf86210`  |
| 1725   | Layout 2 | `3dfdccf86210`  |
| 1717   | Layout 2 | `3dfdccf86210`  |
| 1710   | Layout 2 | `3dfdccf86210`  |
| 1704   | Layout 2 | `3dfdccf86210`  |
| 1698   | Layout 2 | `3dfdccf86210`  |
| 1690   | Layout 2 | `3dfdccf86210`  |
| 1685   | Layout 2 | `3dfdccf86210`  |
| 1680   | Layout 2 | `3dfdccf86210`  |
| 1674   | Layout 2 | `3dfdccf86210`  |
| 1668   | Layout 2 | `3dfdccf86210`  |
| 1659   | Layout 2 | `3dfdccf86210`  |
| 1649   | Layout 2 | `3dfdccf86210`  |
| 1642   | Layout 2 | `3dfdccf86210`  |
| 1636   | Layout 2 | `3dfdccf86210`  |
| 1628   | Layout 2 | `3dfdccf86210`  |
| 1622   | Layout 2 | `3dfdccf86210`  |
| 1614   | Layout 2 | `3dfdccf86210`  |
| 1608   | Layout 2 | `3dfdccf86210`  |
| 1602   | Layout 2 | `3dfdccf86210`  |
| 1598   | Layout 2 | `3dfdccf86210`  |
| 1594   | Layout 2 | `3dfdccf86210`  |
| 1590   | Layout 2 | `3dfdccf86210`  |
| 1587   | Layout 2 | `3dfdccf86210`  |
| 1584   | Layout 2 | `3dfdccf86210`  |
| 1579   | Layout 2 | `3dfdccf86210`  |
| 1572   | Layout 2 | `3dfdccf86210`  |
| 1565   | Layout 2 | `3dfdccf86210`  |
| 1559   | Layout 2 | `3dfdccf86210`  |
| 1554   | Layout 2 | `3dfdccf86210`  |
| 1547   | Layout 2 | `3dfdccf86210`  |
| 1537   | Layout 2 | `3dfdccf86210`  |
| 1529   | Layout 2 | `3dfdccf86210`  |
| 1524   | Layout 2 | `3dfdccf86210`  |
| 1519   | Layout 2 | `3dfdccf86210`  |
| 1509   | Layout 2 | `3dfdccf86210`  |
| 1506   | Layout 2 | `3dfdccf86210`  |
| 1504   | Layout 2 | `3dfdccf86210`  |
| 1500   | Layout 2 | `3dfdccf86210`  |
| 1493   | Layout 2 | `3dfdccf86210`  |
| 1489   | Layout 2 | `3dfdccf86210`  |
| 1485   | Layout 2 | `3dfdccf86210`  |
| 1481   | Layout 2 | `3dfdccf86210`  |
| 1474   | Layout 2 | `3dfdccf86210`  |
| 1466   | Layout 2 | `3dfdccf86210`  |
| 1462   | Layout 2 | `3dfdccf86210`  |
| 1459   | Layout 2 | `3dfdccf86210`  |
| 1453   | Layout 2 | `3dfdccf86210`  |
| 1450   | Layout 2 | `3dfdccf86210`  |
| 1445   | Layout 2 | `3dfdccf86210`  |
| 1439   | Layout 2 | `3dfdccf86210`  |
| 1433   | Layout 2 | `3dfdccf86210`  |
| 1430   | Layout 2 | `3dfdccf86210`  |
| 1426   | Layout 2 | `3dfdccf86210`  |
| 1421   | Layout 2 | `3dfdccf86210`  |
| 1417   | Layout 2 | `3dfdccf86210`  |
| 1416   | Layout 2 | `3dfdccf86210`  |
| 1409   | Layout 2 | `3dfdccf86210`  |
| 1405   | Layout 2 | `3dfdccf86210`  |
| 1401   | Layout 2 | `3dfdccf86210`  |
| 1396   | Layout 2 | `3dfdccf86210`  |
| 1391   | Layout 2 | `3dfdccf86210`  |
| 1390   | Layout 2 | `3dfdccf86210`  |
| 1386   | Layout 2 | `3dfdccf86210`  |
| 1381   | Layout 2 | `3dfdccf86210`  |
| 1379   | Layout 2 | `3dfdccf86210`  |
| 1372   | Layout 2 | `3dfdccf86210`  |
| 1366   | Layout 2 | `3dfdccf86210`  |
| 1364   | Layout 2 | `3dfdccf86210`  |
| 1363   | Layout 2 | `3dfdccf86210`  |
| 1360   | Layout 2 | `3dfdccf86210`  |
| 1358   | Layout 2 | `3dfdccf86210`  |
| 1355   | Layout 2 | `3dfdccf86210`  |
| 1351   | Layout 2 | `3dfdccf86210`  |
| 1348   | Layout 2 | `3dfdccf86210`  |
| 1346   | Layout 2 | `3dfdccf86210`  |
| 1341   | Layout 1 | `3dfdccf86210`  |
| 1340   | Layout 1 | `3dfdccf86210`  |
| 1338   | Layout 1 | `3dfdccf86210`  |
| 1335   | Layout 1 | `3dfdccf86210`  |
| 1333   | Layout 1 | `3dfdccf86210`  |
| 1329   | Layout 1 | `3dfdccf86210`  |
| 1327   | Layout 1 | `3dfdccf86210`  |
| 1324   | Layout 1 | `3dfdccf86210`  |
| 1321   | Layout 1 | `3dfdccf86210`  |
| 1319   | Layout 1 | `3dfdccf86210`  |
| 1318   | Layout 1 | `3dfdccf86210`  |
| 1316   | Layout 1 | `3dfdccf86210`  |
| 1313   | Layout 1 | `3dfdccf86210`  |
| 1311   | Layout 1 | `3dfdccf86210`  |
| 1309   | Layout 1 | `3dfdccf86210`  |
| 1304   | Layout 1 | `3dfdccf86210`  |
| 1292   | Layout 1 | `3dfdccf86210`  |
| 1286   | Layout 1 | `3dfdccf86210`  |
| 1280   | Layout 1 | `3dfdccf86210`  |
| 1276   | Layout 1 | `3dfdccf86210`  |
| 1267   | Layout 1 | `3dfdccf86210`  |
| 1261   | Layout 1 | `3dfdccf86210`  |
| 1256   | Layout 1 | `3dfdccf86210`  |
| 1250   | Layout 1 | `3dfdccf86210`  |
| 1246   | No file  | `3dfdccf86210`  |
| 1239   | No file  | `3dfdccf86210`  |
| 1230   | No file  | `3dfdccf86210`  |
| 1226   | No file  | `3dfdccf86210`  |
| 1220   | No file  | `3dfdccf86210`  |
| 1217   | No file  | `3dfdccf86210`  |
| 1211   | No file  | `3dfdccf86210`  |
| 1210   | No file  | `3dfdccf86210`  |
| 1208   | No file  | `3dfdccf86210`  |
| 1203   | No file  | `3dfdccf86210`  |
| 1197   | No file  | `3dfdccf86210`  |
| 1194   | No file  | `3dfdccf86210`  |
| 1192   | No file  | `3dfdccf86210`  |
| 1187   | No file  | `3dfdccf86210`  |
| 1183   | No file  | `3dfdccf86210`  |
| 1177   | No file  | `3dfdccf86210`  |
| 1173   | No file  | `3dfdccf86210`  |
| 1167   | No file  | `3dfdccf86210`  |
| 1164   | No file  | `3dfdccf86210`  |
| 1156   | No file  | `3dfdccf86210`  |
| 1149   | No file  | `3dfdccf86210`  |
| 1144   | No file  | `3dfdccf86210`  |
| 1137   | No file  | `3dfdccf86210`  |
| 1132   | No file  | `3dfdccf86210`  |
| 1127   | No file  | `3dfdccf86210`  |
| 1122   | No file  | `3dfdccf86210`  |
| 1118   | No file  | `3dfdccf86210`  |
| 1114   | No file  | `3dfdccf86210`  |
| 1109   | No file  | `3dfdccf86210`  |
| 1102   | No file  | `3dfdccf86210`  |
| 1096   | No file  | `3dfdccf86210`  |
| 1088   | No file  | `3dfdccf86210`  |
| 1081   | No file  | `3dfdccf86210`  |
| 1076   | No file  | `3dfdccf86210`  |
| 1069   | No file  | `3dfdccf86210`  |
| 1064   | No file  | `3dfdccf86210`  |
| 1058   | No file  | `3dfdccf86210`  |
| 1051   | No file  | `3dfdccf86210`  |
| 1044   | No file  | `3dfdccf86210`  |
| 1036   | No file  | `3dfdccf86210`  |
| 1026   | No file  | `3dfdccf86210`  |
| 1016   | No file  | `3dfdccf86210`  |
| 1009   | No file  | `3dfdccf86210`  |
| 1005   | No file  | `3dfdccf86210`  |
| 1000   | No file  | `3dfdccf86210`  |
| 998    | No file  | `3dfdccf86210`  |
| 990    | No file  | `3dfdccf86210`  |
| 979    | No file  | `3dfdccf86210`  |
| 972    | No file  | `3dfdccf86210`  |
| 963    | No file  | `3dfdccf86210`  |
| 955    | No file  | `3dfdccf86210`  |
| 946    | No file  | `3dfdccf86210`  |
| 938    | No file  | `3dfdccf86210`  |
| 927    | No file  | `3dfdccf86210`  |
| 911    | No file  | `3dfdccf86210`  |
| 904    | No file  | `3dfdccf86210`  |
| 899    | No file  | `3dfdccf86210`  |
| 894    | No file  | `3dfdccf86210`  |
| 885    | No file  | `3dfdccf86210`  |
| 879    | No file  | `3dfdccf86210`  |
| 872    | No file  | `3dfdccf86210`  |
| 864    | No file  | `3dfdccf86210`  |
| 855    | No file  | `3dfdccf86210`  |
| 853    | No file  | `3dfdccf86210`  |
| 845    | No file  | `3dfdccf86210`  |
| 837    | No file  | `3dfdccf86210`  |
| 829    | No file  | `3dfdccf86210`  |
| 822    | No file  | `3dfdccf86210`  |
| 814    | No file  | `3dfdccf86210`  |
| 805    | No file  | `3dfdccf86210`  |
| 794    | No file  | `3dfdccf86210`  |
| 787    | No file  | `3dfdccf86210`  |
| 780    | No file  | `3dfdccf86210`  |
| 771    | No file  | `3dfdccf86210`  |
| 760    | No file  | `3dfdccf86210`  |
| 748    | No file  | `3dfdccf86210`  |
| 741    | No file  | `3dfdccf86210`  |
| 736    | No file  | `3dfdccf86210`  |
| 731    | No file  | `3dfdccf86210`  |
| 723    | No file  | `3dfdccf86210`  |
| 711    | No file  | `3dfdccf86210`  |
| 707    | No file  | `3dfdccf86210`  |
| 697    | No file  | `3dfdccf86210`  |
| 689    | No file  | `3dfdccf86210`  |
| 683    | No file  | `3dfdccf86210`  |
| 678    | No file  | `3dfdccf86210`  |
| 670    | No file  | `3dfdccf86210`  |
| 661    | No file  | `3dfdccf86210`  |
| 656    | No file  | `3dfdccf86210`  |
| 652    | No file  | `3dfdccf86210`  |
| 643    | No file  | `3dfdccf86210`  |
| 637    | No file  | `3dfdccf86210`  |
| 630    | No file  | `3dfdccf86210`  |
| 627    | No file  | `3dfdccf86210`  |
| 621    | No file  | `3dfdccf86210`  |
| 617    | No file  | `3dfdccf86210`  |
| 615    | No file  | `3dfdccf86210`  |
| 606    | No file  | `3dfdccf86210`  |
| 599    | No file  | `3dfdccf86210`  |
| 592    | No file  | `3dfdccf86210`  |
| 586    | No file  | `3dfdccf86210`  |
| 577    | No file  | `3dfdccf86210`  |
| 569    | No file  | `3dfdccf86210`  |
| 561    | No file  | `3dfdccf86210`  |
| 554    | No file  | `3dfdccf86210`  |
| 542    | No file  | `3dfdccf86210`  |
| 532    | No file  | `3dfdccf86210`  |
| 531    | No file  | `3dfdccf86210`  |
| 526    | No file  | `3dfdccf86210`  |
| 521    | No file  | `3dfdccf86210`  |
| 517    | No file  | `3dfdccf86210`  |
| 510    | No file  | `3dfdccf86210`  |
| 508    | No file  | `3dfdccf86210`  |
| 504    | No file  | `3dfdccf86210`  |
| 497    | No file  | `3dfdccf86210`  |
| 491    | No file  | `3dfdccf86210`  |
| 485    | No file  | `3dfdccf86210`  |
| 478    | No file  | `3dfdccf86210`  |
| 472    | No file  | `3dfdccf86210`  |
| 466    | No file  | `3dfdccf86210`  |
| 457    | No file  | `3dfdccf86210`  |
| 452    | No file  | `3dfdccf86210`  |
| 449    | No file  | `3dfdccf86210`  |
| 435    | No file  | `3dfdccf86210`  |

<!-- versions:end -->

## Companion Files

| File                    | Required | Role                                       |
| ----------------------- | -------- | ------------------------------------------ |
| `zodiacsignoffset.dbss` | Required | ID-keyed index (same count, same order)    |
| `languagedata_en.loc`   | Optional | English names and trait text (str_type=7)  |

[`zodiacsignorder.dbss`](zodiacsignorder_dbss.md) holds the order the stars
light up per personality type, and
[`zodiacsignindex.bss`](../bss/zodiacsignindex_bss.md) the display order of the 12
signs.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type          | Field   | Notes                    |
| ------- | ------------- | ------- | ------------------------ |
| `+0x00` | u32           | count   | Number of records (= 12) |
| `+0x04` | Record[count] | records | See Record               |

### Record (variable: 54 bytes + stars and text)

All four strings are `str16`: a u64 count of UTF-16 code units (a u32 count
and a u32 `0`), then UTF-16LE text with no terminator.

| Offset                  | Type                     | Field              | Notes                                                          |
| ----------------------- | ------------------------ | ------------------ | -------------------------------------------------------------- |
| `+0x00`                 | u8                       | zodiac_id          | 1–12. Equals the record's place in the file from client 1366 on     |
| `+0x01`                 | u32                      | float_count        | Number of constellation star positions (slots); range 4–8      |
| `+0x05`                 | f32[float_count][3]      | star_positions     | `float_count` triples (x, y, 1.0); third element is always 1.0 |
| `star_positions+0x00`   | u32                      | pairs_count        | Number of star-connection pairs; usually equals `float_count`  |
| `star_positions+0x04`   | u16[pairs_count][2]      | star_pairs         | `pairs_count` pairs of (u16 a, u16 b); star connectivity data. Both are zero-based indices into `star_positions`; the first pair is `(0, 1)` on every sign |
| `star_pairs+0x00`       | str16                    | name_kr            | Korean constellation name ending in 자리, e.g. `망치자리`      |
| `name_kr+0x00` | str16                  | trait_text         | Korean personality traits                                      |
| `trait_text+0x00`       | str16                    | icon_small         | Path to small icon DDS                                         |
| `icon_small+0x00`       | str16                    | icon_large         | Path to large icon DDS                                         |
| `icon_large+0x00`       | u8                       | zodiac_id_dup      | Duplicate of `zodiac_id`                                       |
| `icon_large+0x01`       | u16                      | month_begin        | Month the sign starts in. Equals `zodiac_id`                   |
| `icon_large+0x03`       | u16                      | month_end          | Month the sign ends in: the next one, `1` for sign 12          |
| `icon_large+0x05`       | u16                      | day_begin          | `1` on every sign                                              |
| `icon_large+0x07`       | u16                      | day_end            | `1` on every sign                                              |
| `icon_large+0x09`       | u32                      | unknown_end        | Always `0`. No sheet column fills it                           |

Sign `n` runs from day 1 of month `n` to day 1 of the next month.

Earlier versions of this doc called `zodiac_id_dup` `zodiac_id_tail`, and
read a u16 `unknown_after_pairs_count` after `pairs_count`, a `text_block` opening with a u32 `unknown_00` and a u16
`unknown_04`, and a `constellation_name` (now `name_kr`) with no length that
a reader found by scanning for the UTF-16LE bytes `90 C7 AC B9` ("자리").
Those 8 bytes are the first star index of `star_pairs` (always `0`) and the
top 6 bytes of the name's u64 count; the old reading shifted `star_pairs` by
2 bytes, so its last pair ended in the low half of that count. `star_pairs`
starts right after `pairs_count`, and the name is a `str16` like the other
three strings. Read this way the 12 records end exactly at end of file.

### `zodiacsignoffset.dbss`

Index file, one entry per zodiac record, stored in the same order as the main file.

| Offset  | Type              | Field   | Notes                              |
| ------- | ----------------- | ------- | ---------------------------------- |
| `+0x00` | u32               | count   | Must equal `zodiacsign.dbss` count |
| `+0x04` | Offset Row[count] | rows    | See Offset Row                     |

### Offset Row (9 bytes)

| Offset  | Type | Field       | Notes                                                            |
| ------- | ---- | ----------- | ---------------------------------------------------------------- |
| `+0x00` | u8   | zodiac_id   | Matches `zodiac_id` in main record                               |
| `+0x01` | u32  | data_offset | Byte offset into main file; 1 byte past the record start         |
| `+0x05` | u32  | data_size   | Byte count of record data (excluding the leading `zodiac_id` u8) |

`record_start = data_offset - 1`

## Layout 1

The record has no leading `zodiac_id`, only the one after the icons, which
keeps its name `zodiac_id_dup`. An offset row's `data_offset` points at the
record start. Only the Record differs from Layout 2.

### Record (variable: 53 bytes + stars and text)

| Offset                  | Type                     | Field              | Notes |
| ----------------------- | ------------------------ | ------------------ | ----- |
| `+0x00`                 | u32                      | float_count        |       |
| `+0x04`                 | f32[float_count][3]      | star_positions     |       |
| `star_positions+0x00`   | u32                      | pairs_count        |       |
| `star_positions+0x04`   | u16[pairs_count][2]      | star_pairs         |       |
| `star_pairs+0x00`       | str16                    | name_kr            |       |
| `name_kr+0x00`          | str16                    | trait_text         |       |
| `trait_text+0x00`       | str16                    | icon_small         |       |
| `icon_small+0x00`       | str16                    | icon_large         |       |
| `icon_large+0x00`       | u8                       | zodiac_id_dup      |       |
| `icon_large+0x01`       | u16                      | month_begin        |       |
| `icon_large+0x03`       | u16                      | month_end          |       |
| `icon_large+0x05`       | u16                      | day_begin          |       |
| `icon_large+0x07`       | u16                      | day_end            |       |
| `icon_large+0x09`       | u32                      | unknown_end        |       |

## Field Names

`month_begin`, `day_begin`, `month_end` and `day_end` follow the columns
`MonthBegin`, `DayBegin`, `MonthEnd` and `DayEnd` of the `ZodiacSign_Table`
sheet of the version 1784 server datasheets: 12 of 12 signs match on all four.
The file stores both months before both days.

## Reference Tables

### Zodiac ID → Name

| ID  | English Name  | Korean Constellation |
| --- | ------------- | -------------------- |
| 1   | Hammer        | 망치자리             |
| 2   | Boat          | 배자리               |
| 3   | Shield        | 방패자리             |
| 4   | Giant         | 거인자리             |
| 5   | Camel         | 낙타자리             |
| 6   | Black Dragon  | 검은용자리           |
| 7   | Treant Owl    | 엔트부엉이자리       |
| 8   | Elephant      | 코끼리자리           |
| 9   | Key           | 열쇠자리             |
| 10  | Wagon         | 마차자리             |
| 11  | Sealing Stone | 봉인석자리           |
| 12  | Goblin        | 고블린자리           |

### Personality Traits by Zodiac

| ID  | Traits (Korean)                                    |
| --- | -------------------------------------------------- |
| 1   | 용맹한, 보수적인, 의리 있는, 협동하는. 다혈질인.   |
| 2   | 풍류를 즐기는, 낙천적인, 자유로운. 방랑자.         |
| 3   | 이성적, 자신에게 엄격한, 계획적인.                 |
| 4   | 몽상가, 큰 뜻을 지닌, 재빠른. 관찰자.              |
| 5   | 끈기와 인내, 온순한, 또는 재주꾼.                  |
| 6   | 재물과 명성, 고매한, 세심한, 예민한, 사교적인.     |
| 7   | 우직한, 진부한, 뛰어난 지식, 천재 또는 멍청이      |
| 8   | 명예, 믿음이 강한, 우둔한, 헌신하는, 신뢰 받는.    |
| 9   | 탁월한 집중력, 지식의 탐구, 느긋한, 결정력이 좋은. |
| 10  | 행동하는, 재물을 타고난, 귀한, 이해타산적인        |
| 11  | 신중한, 기이한, 비밀을 가진, 단명할.               |
| 12  | 언어 술사, 신념, 지적인, 물질적인, 뛰어난 처세술   |

### Localisation

Names and trait descriptions in the user's language are in the LOC file under `str_type=7`, keyed by `str_id1=zodiac_id`:

| str_id4 | Field             |
| ------- | ----------------- |
| 0       | Sign name         |
| 1       | Trait description |

## Notes

- `star_positions` (x, y) pairs are 2D coordinates on the zodiac constellation display (range roughly ±250). The third float of each triple is always 1.0 and can be ignored.
- `personality_type` in `npcpersonality.dbss` cross-references `zodiac_id` via `major = personality_type // 100`.
