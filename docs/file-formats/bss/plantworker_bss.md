# `plantworker.bss` Format

## Purpose

Worker definition table. The file stores one record per worker type and grade: worker IDs, the next grade, the default skill, the garden exchanges, the basic stats, the icon, and per level the sell price, the experience needed and the upgrade chance.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes  | Records           | Row bytes                  |
| ------ | -------------- | ----------------- | ------ | ----------------- | -------------------------- |
| 8      | 3561 and later | `plantworker.bss` | 99,908 | 106 Worker Record | 916                        |
| 7      | 2726 to 3537   | `plantworker.bss` | 99,484 | 106 Worker Record | 912                        |
| 6      | 2215 to 2717   | `plantworker.bss` | 99,060 | 106 Worker Record | 908                        |
| 5      | 2142 to 2207   | `plantworker.bss` | 76,302 | 104 Worker Record | 708                        |
| 4      | 805 to 2138    | `plantworker.bss` | 66,794 | 91 Worker Record  | 707                        |
| 3      | 526 to 794     | `plantworker.bss` | 49,748 | 64 Worker Record  | 776 to 778, 777 on average |
| 2      | 478 to 521     | `plantworker.bss` | 49,876 | 64 Worker Record  | 778 to 780, 779 on average |
| 1      | 435 to 472     | `plantworker.bss` | 49,889 | 64 Worker Record  | 779 to 780, 779 on average |

| Layout | File              | Known             | Unknown    |
| ------ | ----------------- | ----------------- | ---------- |
| 8      | `plantworker.bss` | 99,908 B (100.0%) | 0 B (0.0%) |
| 7      | `plantworker.bss` | 99,484 B (100.0%) | 0 B (0.0%) |
| 6      | `plantworker.bss` | 99,060 B (100.0%) | 0 B (0.0%) |
| 5      | `plantworker.bss` | 76,302 B (100.0%) | 0 B (0.0%) |
| 4      | `plantworker.bss` | 66,794 B (100.0%) | 0 B (0.0%) |
| 3      | `plantworker.bss` | 49,748 B (100.0%) | 0 B (0.0%) |
| 2      | `plantworker.bss` | 49,876 B (100.0%) | 0 B (0.0%) |
| 1      | `plantworker.bss` | 49,889 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 8 | `577c8069781f`  |
| 3561   | Layout 8 | `577c8069781f`  |
| 3537   | Layout 7 | `577c8069781f`  |
| 3483   | Layout 7 | `577c8069781f`  |
| 3482   | Layout 7 | `577c8069781f`  |
| 3474   | Layout 7 | `577c8069781f`  |
| 3473   | Layout 7 | `577c8069781f`  |
| 3464   | Layout 7 | `577c8069781f`  |
| 3458   | Layout 7 | `577c8069781f`  |
| 3454   | Layout 7 | `577c8069781f`  |
| 3444   | Layout 7 | `577c8069781f`  |
| 3435   | Layout 7 | `577c8069781f`  |
| 3426   | Layout 7 | `577c8069781f`  |
| 3418   | Layout 7 | `577c8069781f`  |
| 3412   | Layout 7 | `577c8069781f`  |
| 3402   | Layout 7 | `577c8069781f`  |
| 3396   | Layout 7 | `577c8069781f`  |
| 3387   | Layout 7 | `577c8069781f`  |
| 3381   | Layout 7 | `577c8069781f`  |
| 3373   | Layout 7 | `577c8069781f`  |
| 3364   | Layout 7 | `577c8069781f`  |
| 3356   | Layout 7 | `577c8069781f`  |
| 3349   | Layout 7 | `577c8069781f`  |
| 3342   | Layout 7 | `577c8069781f`  |
| 3335   | Layout 7 | `577c8069781f`  |
| 3326   | Layout 7 | `577c8069781f`  |
| 3321   | Layout 7 | `577c8069781f`  |
| 3314   | Layout 7 | `577c8069781f`  |
| 3303   | Layout 7 | `577c8069781f`  |
| 3302   | Layout 7 | `577c8069781f`  |
| 3293   | Layout 7 | `577c8069781f`  |
| 3283   | Layout 7 | `577c8069781f`  |
| 3275   | Layout 7 | `577c8069781f`  |
| 3267   | Layout 7 | `577c8069781f`  |
| 3258   | Layout 7 | `577c8069781f`  |
| 3251   | Layout 7 | `577c8069781f`  |
| 3242   | Layout 7 | `577c8069781f`  |
| 3235   | Layout 7 | `577c8069781f`  |
| 3229   | Layout 7 | `577c8069781f`  |
| 3212   | Layout 7 | `577c8069781f`  |
| 3203   | Layout 7 | `577c8069781f`  |
| 3193   | Layout 7 | `577c8069781f`  |
| 3186   | Layout 7 | `577c8069781f`  |
| 3177   | Layout 7 | `577c8069781f`  |
| 3169   | Layout 7 | `577c8069781f`  |
| 3158   | Layout 7 | `577c8069781f`  |
| 3151   | Layout 7 | `577c8069781f`  |
| 3144   | Layout 7 | `577c8069781f`  |
| 3133   | Layout 7 | `577c8069781f`  |
| 3125   | Layout 7 | `577c8069781f`  |
| 3118   | Layout 7 | `577c8069781f`  |
| 3111   | Layout 7 | `577c8069781f`  |
| 3103   | Layout 7 | `577c8069781f`  |
| 3095   | Layout 7 | `577c8069781f`  |
| 3086   | Layout 7 | `577c8069781f`  |
| 3072   | Layout 7 | `577c8069781f`  |
| 3062   | Layout 7 | `577c8069781f`  |
| 3052   | Layout 7 | `577c8069781f`  |
| 3045   | Layout 7 | `577c8069781f`  |
| 3037   | Layout 7 | `577c8069781f`  |
| 3030   | Layout 7 | `577c8069781f`  |
| 3021   | Layout 7 | `577c8069781f`  |
| 3012   | Layout 7 | `577c8069781f`  |
| 3002   | Layout 7 | `577c8069781f`  |
| 2995   | Layout 7 | `577c8069781f`  |
| 2987   | Layout 7 | `577c8069781f`  |
| 2978   | Layout 7 | `577c8069781f`  |
| 2970   | Layout 7 | `577c8069781f`  |
| 2959   | Layout 7 | `577c8069781f`  |
| 2951   | Layout 7 | `577c8069781f`  |
| 2942   | Layout 7 | `577c8069781f`  |
| 2935   | Layout 7 | `577c8069781f`  |
| 2932   | Layout 7 | `577c8069781f`  |
| 2923   | Layout 7 | `577c8069781f`  |
| 2919   | Layout 7 | `577c8069781f`  |
| 2907   | Layout 7 | `577c8069781f`  |
| 2900   | Layout 7 | `577c8069781f`  |
| 2891   | Layout 7 | `577c8069781f`  |
| 2882   | Layout 7 | `577c8069781f`  |
| 2872   | Layout 7 | `577c8069781f`  |
| 2863   | Layout 7 | `577c8069781f`  |
| 2855   | Layout 7 | `577c8069781f`  |
| 2849   | Layout 7 | `577c8069781f`  |
| 2844   | Layout 7 | `577c8069781f`  |
| 2834   | Layout 7 | `577c8069781f`  |
| 2825   | Layout 7 | `577c8069781f`  |
| 2819   | Layout 7 | `577c8069781f`  |
| 2811   | Layout 7 | `577c8069781f`  |
| 2803   | Layout 7 | `577c8069781f`  |
| 2794   | Layout 7 | `577c8069781f`  |
| 2783   | Layout 7 | `577c8069781f`  |
| 2774   | Layout 7 | `577c8069781f`  |
| 2765   | Layout 7 | `577c8069781f`  |
| 2756   | Layout 7 | `577c8069781f`  |
| 2750   | Layout 7 | `577c8069781f`  |
| 2743   | Layout 7 | `577c8069781f`  |
| 2736   | Layout 7 | `577c8069781f`  |
| 2726   | Layout 7 | `577c8069781f`  |
| 2717   | Layout 6 | `577c8069781f`  |
| 2709   | Layout 6 | `577c8069781f`  |
| 2703   | Layout 6 | `577c8069781f`  |
| 2695   | Layout 6 | `577c8069781f`  |
| 2684   | Layout 6 | `577c8069781f`  |
| 2672   | Layout 6 | `577c8069781f`  |
| 2665   | Layout 6 | `577c8069781f`  |
| 2657   | Layout 6 | `577c8069781f`  |
| 2649   | Layout 6 | `577c8069781f`  |
| 2644   | Layout 6 | `577c8069781f`  |
| 2637   | Layout 6 | `577c8069781f`  |
| 2629   | Layout 6 | `577c8069781f`  |
| 2619   | Layout 6 | `577c8069781f`  |
| 2612   | Layout 6 | `577c8069781f`  |
| 2606   | Layout 6 | `577c8069781f`  |
| 2602   | Layout 6 | `577c8069781f`  |
| 2601   | Layout 6 | `577c8069781f`  |
| 2592   | Layout 6 | `577c8069781f`  |
| 2583   | Layout 6 | `577c8069781f`  |
| 2575   | Layout 6 | `577c8069781f`  |
| 2567   | Layout 6 | `577c8069781f`  |
| 2560   | Layout 6 | `577c8069781f`  |
| 2553   | Layout 6 | `577c8069781f`  |
| 2545   | Layout 6 | `577c8069781f`  |
| 2538   | Layout 6 | `577c8069781f`  |
| 2529   | Layout 6 | `577c8069781f`  |
| 2519   | Layout 6 | `577c8069781f`  |
| 2513   | Layout 6 | `577c8069781f`  |
| 2510   | Layout 6 | `577c8069781f`  |
| 2507   | Layout 6 | `577c8069781f`  |
| 2503   | Layout 6 | `577c8069781f`  |
| 2498   | Layout 6 | `577c8069781f`  |
| 2492   | Layout 6 | `577c8069781f`  |
| 2487   | Layout 6 | `577c8069781f`  |
| 2480   | Layout 6 | `577c8069781f`  |
| 2474   | Layout 6 | `577c8069781f`  |
| 2468   | Layout 6 | `577c8069781f`  |
| 2460   | Layout 6 | `577c8069781f`  |
| 2453   | Layout 6 | `577c8069781f`  |
| 2444   | Layout 6 | `577c8069781f`  |
| 2438   | Layout 6 | `577c8069781f`  |
| 2434   | Layout 6 | `577c8069781f`  |
| 2429   | Layout 6 | `577c8069781f`  |
| 2421   | Layout 6 | `577c8069781f`  |
| 2414   | Layout 6 | `577c8069781f`  |
| 2407   | Layout 6 | `577c8069781f`  |
| 2401   | Layout 6 | `577c8069781f`  |
| 2397   | Layout 6 | `577c8069781f`  |
| 2393   | Layout 6 | `577c8069781f`  |
| 2384   | Layout 6 | `577c8069781f`  |
| 2378   | Layout 6 | `577c8069781f`  |
| 2372   | Layout 6 | `577c8069781f`  |
| 2358   | Layout 6 | `577c8069781f`  |
| 2352   | Layout 6 | `577c8069781f`  |
| 2347   | Layout 6 | `577c8069781f`  |
| 2343   | Layout 6 | `577c8069781f`  |
| 2335   | Layout 6 | `577c8069781f`  |
| 2327   | Layout 6 | `577c8069781f`  |
| 2324   | Layout 6 | `577c8069781f`  |
| 2319   | Layout 6 | `577c8069781f`  |
| 2313   | Layout 6 | `577c8069781f`  |
| 2308   | Layout 6 | `577c8069781f`  |
| 2302   | Layout 6 | `577c8069781f`  |
| 2295   | Layout 6 | `577c8069781f`  |
| 2290   | Layout 6 | `577c8069781f`  |
| 2284   | Layout 6 | `577c8069781f`  |
| 2276   | Layout 6 | `577c8069781f`  |
| 2269   | Layout 6 | `577c8069781f`  |
| 2259   | Layout 6 | `577c8069781f`  |
| 2250   | Layout 6 | `577c8069781f`  |
| 2243   | Layout 6 | `577c8069781f`  |
| 2235   | Layout 6 | `577c8069781f`  |
| 2229   | Layout 6 | `577c8069781f`  |
| 2224   | Layout 6 | `577c8069781f`  |
| 2218   | Layout 6 | `577c8069781f`  |
| 2215   | Layout 6 | `577c8069781f`  |
| 2207   | Layout 5 | `577c8069781f`  |
| 2203   | Layout 5 | `577c8069781f`  |
| 2196   | Layout 5 | `577c8069781f`  |
| 2192   | Layout 5 | `577c8069781f`  |
| 2189   | Layout 5 | `577c8069781f`  |
| 2183   | Layout 5 | `577c8069781f`  |
| 2179   | Layout 5 | `577c8069781f`  |
| 2171   | Layout 5 | `577c8069781f`  |
| 2163   | Layout 5 | `577c8069781f`  |
| 2156   | Layout 5 | `577c8069781f`  |
| 2151   | Layout 5 | `577c8069781f`  |
| 2147   | Layout 5 | `577c8069781f`  |
| 2142   | Layout 5 | `577c8069781f`  |
| 2138   | Layout 4 | `577c8069781f`  |
| 2134   | Layout 4 | `577c8069781f`  |
| 2130   | Layout 4 | `577c8069781f`  |
| 2122   | Layout 4 | `577c8069781f`  |
| 2107   | Layout 4 | `577c8069781f`  |
| 2098   | Layout 4 | `577c8069781f`  |
| 2089   | Layout 4 | `577c8069781f`  |
| 2081   | Layout 4 | `577c8069781f`  |
| 2073   | Layout 4 | `577c8069781f`  |
| 2067   | Layout 4 | `577c8069781f`  |
| 2063   | Layout 4 | `577c8069781f`  |
| 2059   | Layout 4 | `577c8069781f`  |
| 2052   | Layout 4 | `577c8069781f`  |
| 2044   | Layout 4 | `577c8069781f`  |
| 2039   | Layout 4 | `577c8069781f`  |
| 2032   | Layout 4 | `577c8069781f`  |
| 2025   | Layout 4 | `577c8069781f`  |
| 2011   | Layout 4 | `577c8069781f`  |
| 2005   | Layout 4 | `577c8069781f`  |
| 2000   | Layout 4 | `577c8069781f`  |
| 1996   | Layout 4 | `577c8069781f`  |
| 1991   | Layout 4 | `577c8069781f`  |
| 1985   | Layout 4 | `577c8069781f`  |
| 1980   | Layout 4 | `577c8069781f`  |
| 1969   | Layout 4 | `577c8069781f`  |
| 1964   | Layout 4 | `577c8069781f`  |
| 1958   | Layout 4 | `577c8069781f`  |
| 1950   | Layout 4 | `577c8069781f`  |
| 1945   | Layout 4 | `577c8069781f`  |
| 1937   | Layout 4 | `577c8069781f`  |
| 1933   | Layout 4 | `577c8069781f`  |
| 1927   | Layout 4 | `577c8069781f`  |
| 1921   | Layout 4 | `577c8069781f`  |
| 1914   | Layout 4 | `577c8069781f`  |
| 1908   | Layout 4 | `577c8069781f`  |
| 1897   | Layout 4 | `577c8069781f`  |
| 1892   | Layout 4 | `577c8069781f`  |
| 1886   | Layout 4 | `577c8069781f`  |
| 1881   | Layout 4 | `577c8069781f`  |
| 1871   | Layout 4 | `577c8069781f`  |
| 1866   | Layout 4 | `577c8069781f`  |
| 1862   | Layout 4 | `577c8069781f`  |
| 1854   | Layout 4 | `577c8069781f`  |
| 1846   | Layout 4 | `577c8069781f`  |
| 1838   | Layout 4 | `577c8069781f`  |
| 1832   | Layout 4 | `577c8069781f`  |
| 1826   | Layout 4 | `577c8069781f`  |
| 1822   | Layout 4 | `577c8069781f`  |
| 1818   | Layout 4 | `577c8069781f`  |
| 1804   | Layout 4 | `577c8069781f`  |
| 1794   | Layout 4 | `577c8069781f`  |
| 1790   | Layout 4 | `577c8069781f`  |
| 1784   | Layout 4 | `577c8069781f`  |
| 1774   | Layout 4 | `577c8069781f`  |
| 1771   | Layout 4 | `577c8069781f`  |
| 1762   | Layout 4 | `577c8069781f`  |
| 1759   | Layout 4 | `577c8069781f`  |
| 1754   | Layout 4 | `577c8069781f`  |
| 1749   | Layout 4 | `577c8069781f`  |
| 1743   | Layout 4 | `577c8069781f`  |
| 1737   | Layout 4 | `577c8069781f`  |
| 1731   | Layout 4 | `577c8069781f`  |
| 1725   | Layout 4 | `577c8069781f`  |
| 1717   | Layout 4 | `577c8069781f`  |
| 1710   | Layout 4 | `577c8069781f`  |
| 1704   | Layout 4 | `577c8069781f`  |
| 1698   | Layout 4 | `577c8069781f`  |
| 1690   | Layout 4 | `577c8069781f`  |
| 1685   | Layout 4 | `577c8069781f`  |
| 1680   | Layout 4 | `577c8069781f`  |
| 1674   | Layout 4 | `577c8069781f`  |
| 1668   | Layout 4 | `577c8069781f`  |
| 1659   | Layout 4 | `577c8069781f`  |
| 1649   | Layout 4 | `577c8069781f`  |
| 1642   | Layout 4 | `577c8069781f`  |
| 1636   | Layout 4 | `577c8069781f`  |
| 1628   | Layout 4 | `577c8069781f`  |
| 1622   | Layout 4 | `577c8069781f`  |
| 1614   | Layout 4 | `577c8069781f`  |
| 1608   | Layout 4 | `577c8069781f`  |
| 1602   | Layout 4 | `577c8069781f`  |
| 1598   | Layout 4 | `577c8069781f`  |
| 1594   | Layout 4 | `577c8069781f`  |
| 1590   | Layout 4 | `577c8069781f`  |
| 1587   | Layout 4 | `577c8069781f`  |
| 1584   | Layout 4 | `577c8069781f`  |
| 1579   | Layout 4 | `577c8069781f`  |
| 1572   | Layout 4 | `577c8069781f`  |
| 1565   | Layout 4 | `577c8069781f`  |
| 1559   | Layout 4 | `577c8069781f`  |
| 1554   | Layout 4 | `577c8069781f`  |
| 1547   | Layout 4 | `577c8069781f`  |
| 1537   | Layout 4 | `577c8069781f`  |
| 1529   | Layout 4 | `577c8069781f`  |
| 1524   | Layout 4 | `577c8069781f`  |
| 1519   | Layout 4 | `577c8069781f`  |
| 1509   | Layout 4 | `577c8069781f`  |
| 1506   | Layout 4 | `577c8069781f`  |
| 1504   | Layout 4 | `577c8069781f`  |
| 1500   | Layout 4 | `577c8069781f`  |
| 1493   | Layout 4 | `577c8069781f`  |
| 1489   | Layout 4 | `577c8069781f`  |
| 1485   | Layout 4 | `577c8069781f`  |
| 1481   | Layout 4 | `577c8069781f`  |
| 1474   | Layout 4 | `577c8069781f`  |
| 1466   | Layout 4 | `577c8069781f`  |
| 1462   | Layout 4 | `577c8069781f`  |
| 1459   | Layout 4 | `577c8069781f`  |
| 1453   | Layout 4 | `577c8069781f`  |
| 1450   | Layout 4 | `577c8069781f`  |
| 1445   | Layout 4 | `577c8069781f`  |
| 1439   | Layout 4 | `577c8069781f`  |
| 1433   | Layout 4 | `577c8069781f`  |
| 1430   | Layout 4 | `577c8069781f`  |
| 1426   | Layout 4 | `577c8069781f`  |
| 1421   | Layout 4 | `577c8069781f`  |
| 1417   | Layout 4 | `577c8069781f`  |
| 1416   | Layout 4 | `577c8069781f`  |
| 1409   | Layout 4 | `577c8069781f`  |
| 1405   | Layout 4 | `577c8069781f`  |
| 1401   | Layout 4 | `577c8069781f`  |
| 1396   | Layout 4 | `577c8069781f`  |
| 1391   | Layout 4 | `577c8069781f`  |
| 1390   | Layout 4 | `577c8069781f`  |
| 1386   | Layout 4 | `577c8069781f`  |
| 1381   | Layout 4 | `577c8069781f`  |
| 1379   | Layout 4 | `577c8069781f`  |
| 1372   | Layout 4 | `577c8069781f`  |
| 1366   | Layout 4 | `577c8069781f`  |
| 1364   | Layout 4 | `577c8069781f`  |
| 1363   | Layout 4 | `577c8069781f`  |
| 1360   | Layout 4 | `577c8069781f`  |
| 1358   | Layout 4 | `577c8069781f`  |
| 1355   | Layout 4 | `577c8069781f`  |
| 1351   | Layout 4 | `577c8069781f`  |
| 1348   | Layout 4 | `577c8069781f`  |
| 1346   | Layout 4 | `577c8069781f`  |
| 1341   | Layout 4 | `577c8069781f`  |
| 1340   | Layout 4 | `577c8069781f`  |
| 1338   | Layout 4 | `577c8069781f`  |
| 1335   | Layout 4 | `577c8069781f`  |
| 1333   | Layout 4 | `577c8069781f`  |
| 1329   | Layout 4 | `577c8069781f`  |
| 1327   | Layout 4 | `577c8069781f`  |
| 1324   | Layout 4 | `577c8069781f`  |
| 1321   | Layout 4 | `577c8069781f`  |
| 1319   | Layout 4 | `577c8069781f`  |
| 1318   | Layout 4 | `577c8069781f`  |
| 1316   | Layout 4 | `577c8069781f`  |
| 1313   | Layout 4 | `577c8069781f`  |
| 1311   | Layout 4 | `577c8069781f`  |
| 1309   | Layout 4 | `577c8069781f`  |
| 1304   | Layout 4 | `577c8069781f`  |
| 1292   | Layout 4 | `577c8069781f`  |
| 1286   | Layout 4 | `577c8069781f`  |
| 1280   | Layout 4 | `577c8069781f`  |
| 1276   | Layout 4 | `577c8069781f`  |
| 1267   | Layout 4 | `577c8069781f`  |
| 1261   | Layout 4 | `577c8069781f`  |
| 1256   | Layout 4 | `577c8069781f`  |
| 1250   | Layout 4 | `577c8069781f`  |
| 1246   | Layout 4 | `577c8069781f`  |
| 1239   | Layout 4 | `577c8069781f`  |
| 1230   | Layout 4 | `577c8069781f`  |
| 1226   | Layout 4 | `577c8069781f`  |
| 1220   | Layout 4 | `577c8069781f`  |
| 1217   | Layout 4 | `577c8069781f`  |
| 1211   | Layout 4 | `577c8069781f`  |
| 1210   | Layout 4 | `577c8069781f`  |
| 1208   | Layout 4 | `577c8069781f`  |
| 1203   | Layout 4 | `577c8069781f`  |
| 1197   | Layout 4 | `577c8069781f`  |
| 1194   | Layout 4 | `577c8069781f`  |
| 1192   | Layout 4 | `577c8069781f`  |
| 1187   | Layout 4 | `577c8069781f`  |
| 1183   | Layout 4 | `577c8069781f`  |
| 1177   | Layout 4 | `577c8069781f`  |
| 1173   | Layout 4 | `577c8069781f`  |
| 1167   | Layout 4 | `577c8069781f`  |
| 1164   | Layout 4 | `577c8069781f`  |
| 1156   | Layout 4 | `577c8069781f`  |
| 1149   | Layout 4 | `577c8069781f`  |
| 1144   | Layout 4 | `577c8069781f`  |
| 1137   | Layout 4 | `577c8069781f`  |
| 1132   | Layout 4 | `577c8069781f`  |
| 1127   | Layout 4 | `577c8069781f`  |
| 1122   | Layout 4 | `577c8069781f`  |
| 1118   | Layout 4 | `577c8069781f`  |
| 1114   | Layout 4 | `577c8069781f`  |
| 1109   | Layout 4 | `577c8069781f`  |
| 1102   | Layout 4 | `577c8069781f`  |
| 1096   | Layout 4 | `577c8069781f`  |
| 1088   | Layout 4 | `577c8069781f`  |
| 1081   | Layout 4 | `577c8069781f`  |
| 1076   | Layout 4 | `577c8069781f`  |
| 1069   | Layout 4 | `577c8069781f`  |
| 1064   | Layout 4 | `577c8069781f`  |
| 1058   | Layout 4 | `577c8069781f`  |
| 1051   | Layout 4 | `577c8069781f`  |
| 1044   | Layout 4 | `577c8069781f`  |
| 1036   | Layout 4 | `577c8069781f`  |
| 1026   | Layout 4 | `577c8069781f`  |
| 1016   | Layout 4 | `577c8069781f`  |
| 1009   | Layout 4 | `577c8069781f`  |
| 1005   | Layout 4 | `577c8069781f`  |
| 1000   | Layout 4 | `577c8069781f`  |
| 998    | Layout 4 | `577c8069781f`  |
| 990    | Layout 4 | `577c8069781f`  |
| 979    | Layout 4 | `577c8069781f`  |
| 972    | Layout 4 | `577c8069781f`  |
| 963    | Layout 4 | `577c8069781f`  |
| 955    | Layout 4 | `577c8069781f`  |
| 946    | Layout 4 | `577c8069781f`  |
| 938    | Layout 4 | `577c8069781f`  |
| 927    | Layout 4 | `577c8069781f`  |
| 911    | Layout 4 | `577c8069781f`  |
| 904    | Layout 4 | `577c8069781f`  |
| 899    | Layout 4 | `577c8069781f`  |
| 894    | Layout 4 | `577c8069781f`  |
| 885    | Layout 4 | `577c8069781f`  |
| 879    | Layout 4 | `577c8069781f`  |
| 872    | Layout 4 | `577c8069781f`  |
| 864    | Layout 4 | `577c8069781f`  |
| 855    | Layout 4 | `577c8069781f`  |
| 853    | Layout 4 | `577c8069781f`  |
| 845    | Layout 4 | `577c8069781f`  |
| 837    | Layout 4 | `577c8069781f`  |
| 829    | Layout 4 | `577c8069781f`  |
| 822    | Layout 4 | `577c8069781f`  |
| 814    | Layout 4 | `577c8069781f`  |
| 805    | Layout 4 | `577c8069781f`  |
| 794    | Layout 3 | `577c8069781f`  |
| 787    | Layout 3 | `577c8069781f`  |
| 780    | Layout 3 | `577c8069781f`  |
| 771    | Layout 3 | `577c8069781f`  |
| 760    | Layout 3 | `577c8069781f`  |
| 748    | Layout 3 | `577c8069781f`  |
| 741    | Layout 3 | `577c8069781f`  |
| 736    | Layout 3 | `577c8069781f`  |
| 731    | Layout 3 | `577c8069781f`  |
| 723    | Layout 3 | `577c8069781f`  |
| 711    | Layout 3 | `577c8069781f`  |
| 707    | Layout 3 | `577c8069781f`  |
| 697    | Layout 3 | `577c8069781f`  |
| 689    | Layout 3 | `577c8069781f`  |
| 683    | Layout 3 | `577c8069781f`  |
| 678    | Layout 3 | `577c8069781f`  |
| 670    | Layout 3 | `577c8069781f`  |
| 661    | Layout 3 | `577c8069781f`  |
| 656    | Layout 3 | `577c8069781f`  |
| 652    | Layout 3 | `577c8069781f`  |
| 643    | Layout 3 | `577c8069781f`  |
| 637    | Layout 3 | `577c8069781f`  |
| 630    | Layout 3 | `577c8069781f`  |
| 627    | Layout 3 | `577c8069781f`  |
| 621    | Layout 3 | `577c8069781f`  |
| 617    | Layout 3 | `577c8069781f`  |
| 615    | Layout 3 | `577c8069781f`  |
| 606    | Layout 3 | `577c8069781f`  |
| 599    | Layout 3 | `577c8069781f`  |
| 592    | Layout 3 | `577c8069781f`  |
| 586    | Layout 3 | `577c8069781f`  |
| 577    | Layout 3 | `577c8069781f`  |
| 569    | Layout 3 | `577c8069781f`  |
| 561    | Layout 3 | `577c8069781f`  |
| 554    | Layout 3 | `577c8069781f`  |
| 542    | Layout 3 | `577c8069781f`  |
| 532    | Layout 3 | `577c8069781f`  |
| 531    | Layout 3 | `577c8069781f`  |
| 526    | Layout 3 | `577c8069781f`  |
| 521    | Layout 2 | `577c8069781f`  |
| 517    | Layout 2 | `577c8069781f`  |
| 510    | Layout 2 | `577c8069781f`  |
| 508    | Layout 2 | `577c8069781f`  |
| 504    | Layout 2 | `577c8069781f`  |
| 497    | Layout 2 | `577c8069781f`  |
| 491    | Layout 2 | `577c8069781f`  |
| 485    | Layout 2 | `577c8069781f`  |
| 478    | Layout 2 | `577c8069781f`  |
| 472    | Layout 1 | `577c8069781f`  |
| 466    | Layout 1 | `577c8069781f`  |
| 457    | Layout 1 | `577c8069781f`  |
| 452    | Layout 1 | `577c8069781f`  |
| 449    | Layout 1 | `577c8069781f`  |
| 435    | Layout 1 | `577c8069781f`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                        |
| --------------------- | -------- | ----------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Provides worker display names via LOC type `6`, `str_id4=0` |

All multi-byte values are little-endian.

## Layout 8

Client 3561 widened `worker_id` and `next_worker_id`, which are character keys,
to u32.

### File Layout

The shared PABR string table layout (`_common/pabr_strings.py`): the header,
the fixed-size worker records, the icon path table and the 8-byte trailer.

| Offset             | Type                  | Field       | Notes                                                  |
| ------------------ | --------------------- | ----------- | ------------------------------------------------------ |
| `+0x00`            | char[4]               | magic       | `PABR` (ASCII)                                         |
| `+0x04`            | u32                   | count       | Number of worker records; observed `106`               |
| `+0x08`            | Worker Record[count]  | records     | See Worker Record                                      |
| `records+0x00`     | Icon Path Table       | icon_paths  | See Icon Path Table                                    |
| `icon_paths+0x00`  | u32                   | table_start | Offset of the icon path table, where the records end   |
| `icon_paths+0x04`  | u32                   | zero        | Always 0                                               |

The first record begins at offset `0x08`, immediately after the header.

### Icon Path Table (variable: 4 bytes + strings)

Follows the worker record block.

| Offset  | Type        | Field | Notes                                      |
| ------- | ----------- | ----- | ------------------------------------------ |
| `+0x00` | u32         | count | Number of icon path entries; observed `38` |
| `+0x04` | pstr[count] | paths | UTF-8/ASCII DDS paths                      |

Each icon entry has one leading zero byte before the length (the `is_wide`
byte of a `pstr`, observed `0`). The length is the byte count including the
trailing NUL.

### Worker Record (916 bytes)

| Offset   | Type       | Field           | Notes                                              |
| -------- | ---------- | --------------- | -------------------------------------------------- |
| `+0x00`  | u32        | worker_id       | Worker/NPC ID; LOC type `6` name key               |
| `+0x04`  | u32        | next_worker_id  | Next-grade/linked worker ID, or `0`                |
| `+0x08`  | u16        | default_skill_key | Skill the worker always has, a [`plantworkerpassiveskill.bss`](plantworkerpassiveskill_bss.md) `skill_id`. `0` for none, set on 34 of 106 workers (client 3561) |
| `+0x0A`  | u32        | lop_exchange_key | [`itemexchangesource.bss`](itemexchangesource_bss.md) key of the exchange the worker runs when pruning a garden, `28023` to `28027`, see Garden Exchanges |
| `+0x0E`  | u32        | pest_control_exchange_key | `itemexchangesource.bss` key of the exchange the worker runs when killing pests in a garden, `28028` to `28032` |
| `+0x12`  | u32        | move_speed      | Move speed × 100 (`200` is 2.00 in game)            |
| `+0x16`  | u32        | stamina         | Worker stamina                                     |
| `+0x1A`  | u32        | luck            | Luck × 10,000 (`50000` is 5.00 in game)             |
| `+0x1E`  | u8         | is_sellable     | `1` on a worker that can be sold, 36 of 106 (client 3561) |
| `+0x1F`  | u32        | icon_index      | Zero-based index into the trailing icon path table |
| `+0x23`  | u64[41]    | sell_prices     | Silver a worker of level 0 to 40 sells for, `0` on every worker with `is_sellable` `0` |
| `+0x16B` | u32[9]     | work_speeds     | Work speed × 1,000,000 per product category, see Work Speeds |
| `+0x18F` | u64[41]    | level_exp       | Experience the worker needs at level 0 to 40, see Levels |
| `+0x2D7` | u32[6]     | skill_group_chances | Chance in millionths of each skill group, see Skill Groups |
| `+0x2EF` | u32[41]    | upgrade_chances | Chance in millionths that an upgrade at level 0 to 40 succeeds, see Levels |
| `+0x393` | u8         | worker_species  | `0` Goblin to `8` Shellfolk, see [`plantzone.dbss`](../dbss/plantzone_dbss.md#worker_species-values) |

Records are fixed-size `0x394` byte structs.

## Layout 7

`worker_id` and `next_worker_id` are u16.

### Worker Record (912 bytes)

| Offset   | Type       | Field                     | Notes |
| -------- | ---------- | ------------------------- | ----- |
| `+0x00`  | u16        | worker_id                 |       |
| `+0x02`  | u16        | next_worker_id            |       |
| `+0x04`  | u16        | default_skill_key         |       |
| `+0x06`  | u32        | lop_exchange_key          |       |
| `+0x0A`  | u32        | pest_control_exchange_key |       |
| `+0x0E`  | u32        | move_speed                |       |
| `+0x12`  | u32        | stamina                   |       |
| `+0x16`  | u32        | luck                      |       |
| `+0x1A`  | u8         | is_sellable               |       |
| `+0x1B`  | u32        | icon_index                |       |
| `+0x1F`  | u64[41]    | sell_prices               |       |
| `+0x167` | u32[9]     | work_speeds               |       |
| `+0x18B` | u64[41]    | level_exp                 |       |
| `+0x2D3` | u32[6]     | skill_group_chances       |       |
| `+0x2EB` | u32[41]    | upgrade_chances           |       |
| `+0x38F` | u8         | worker_species            |       |

## Layout 6

The two exchange keys are u16.

### Worker Record (908 bytes)

| Offset   | Type       | Field                     | Notes |
| -------- | ---------- | ------------------------- | ----- |
| `+0x00`  | u16        | worker_id                 |       |
| `+0x02`  | u16        | next_worker_id            |       |
| `+0x04`  | u16        | default_skill_key         |       |
| `+0x06`  | u16        | lop_exchange_key          |       |
| `+0x08`  | u16        | pest_control_exchange_key |       |
| `+0x0A`  | u32        | move_speed                |       |
| `+0x0E`  | u32        | stamina                   |       |
| `+0x12`  | u32        | luck                      |       |
| `+0x16`  | u8         | is_sellable               |       |
| `+0x17`  | u32        | icon_index                |       |
| `+0x1B`  | u64[41]    | sell_prices               |       |
| `+0x163` | u32[9]     | work_speeds               |       |
| `+0x187` | u64[41]    | level_exp                 |       |
| `+0x2CF` | u32[6]     | skill_group_chances       |       |
| `+0x2E7` | u32[41]    | upgrade_chances           |       |
| `+0x38B` | u8         | worker_species            |       |

## Layout 5

`sell_prices`, `level_exp` and `upgrade_chances` hold 31 levels, 0 to 30.

### Worker Record (708 bytes)

| Offset   | Type       | Field                     | Notes |
| -------- | ---------- | ------------------------- | ----- |
| `+0x00`  | u16        | worker_id                 |       |
| `+0x02`  | u16        | next_worker_id            |       |
| `+0x04`  | u16        | default_skill_key         |       |
| `+0x06`  | u16        | lop_exchange_key          |       |
| `+0x08`  | u16        | pest_control_exchange_key |       |
| `+0x0A`  | u32        | move_speed                |       |
| `+0x0E`  | u32        | stamina                   |       |
| `+0x12`  | u32        | luck                      |       |
| `+0x16`  | u8         | is_sellable               |       |
| `+0x17`  | u32        | icon_index                |       |
| `+0x1B`  | u64[31]    | sell_prices               |       |
| `+0x113` | u32[9]     | work_speeds               |       |
| `+0x137` | u64[31]    | level_exp                 |       |
| `+0x22F` | u32[6]     | skill_group_chances       |       |
| `+0x247` | u32[31]    | upgrade_chances           |       |
| `+0x2C3` | u8         | worker_species            |       |

## Layout 4

The record has no `worker_species`. On client 1784 the file holds 89 records.

### Worker Record (707 bytes)

| Offset   | Type       | Field                     | Notes |
| -------- | ---------- | ------------------------- | ----- |
| `+0x00`  | u16        | worker_id                 |       |
| `+0x02`  | u16        | next_worker_id            |       |
| `+0x04`  | u16        | default_skill_key         |       |
| `+0x06`  | u16        | lop_exchange_key          |       |
| `+0x08`  | u16        | pest_control_exchange_key |       |
| `+0x0A`  | u32        | move_speed                |       |
| `+0x0E`  | u32        | stamina                   |       |
| `+0x12`  | u32        | luck                      |       |
| `+0x16`  | u8         | is_sellable               |       |
| `+0x17`  | u32        | icon_index                |       |
| `+0x1B`  | u64[31]    | sell_prices               |       |
| `+0x113` | u32[9]     | work_speeds               |       |
| `+0x137` | u64[31]    | level_exp                 |       |
| `+0x22F` | u32[6]     | skill_group_chances       |       |
| `+0x247` | u32[31]    | upgrade_chances           |       |

## Layout 3

The file has no `PABR` frame and no icon path table. Each record holds its
icon path in place of `icon_index`.

### File Layout

| Offset  | Type                 | Field   | Notes                    |
| ------- | -------------------- | ------- | ------------------------ |
| `+0x00` | u32                  | count   | Number of worker records |
| `+0x04` | Worker Record[count] | records | See Worker Record        |

### Worker Record (variable: 711 bytes + icon path)

| Offset            | Type       | Field                     | Notes                           |
| ----------------- | ---------- | ------------------------- | ------------------------------- |
| `+0x00`           | u16        | worker_id                 |                                 |
| `+0x02`           | u16        | next_worker_id            |                                 |
| `+0x04`           | u16        | default_skill_key         |                                 |
| `+0x06`           | u16        | lop_exchange_key          |                                 |
| `+0x08`           | u16        | pest_control_exchange_key |                                 |
| `+0x0A`           | u32        | move_speed                |                                 |
| `+0x0E`           | u32        | stamina                   |                                 |
| `+0x12`           | u32        | luck                      |                                 |
| `+0x16`           | u8         | is_sellable               |                                 |
| `+0x17`           | str8       | icon_path                 | DDS path without a trailing NUL |
| `icon_path+0x00`  | u64[31]    | sell_prices               |                                 |
| `icon_path+0xF8`  | u32[9]     | work_speeds               |                                 |
| `icon_path+0x11C` | u64[31]    | level_exp                 |                                 |
| `icon_path+0x214` | u32[6]     | skill_group_chances       |                                 |
| `icon_path+0x22C` | u32[31]    | upgrade_chances           |                                 |

## Layout 2

The record repeats `worker_id`.

### Worker Record (variable: 713 bytes + icon path)

| Offset            | Type       | Field                     | Notes                         |
| ----------------- | ---------- | ------------------------- | ----------------------------- |
| `+0x00`           | u16        | worker_id                 |                               |
| `+0x02`           | u16        | worker_id_dup             | Equals `worker_id` on every record |
| `+0x04`           | u16        | next_worker_id            |                               |
| `+0x06`           | u16        | default_skill_key         |                               |
| `+0x08`           | u16        | lop_exchange_key          |                               |
| `+0x0A`           | u16        | pest_control_exchange_key |                               |
| `+0x0C`           | u32        | move_speed                |                               |
| `+0x10`           | u32        | stamina                   |                               |
| `+0x14`           | u32        | luck                      |                               |
| `+0x18`           | u8         | is_sellable               |                               |
| `+0x19`           | str8       | icon_path                 |                               |
| `icon_path+0x00`  | u64[31]    | sell_prices               |                               |
| `icon_path+0xF8`  | u32[9]     | work_speeds               |                               |
| `icon_path+0x11C` | u64[31]    | level_exp                 |                               |
| `icon_path+0x214` | u32[6]     | skill_group_chances       |                               |
| `icon_path+0x22C` | u32[31]    | upgrade_chances           |                               |

## Layout 1

The icon path sits between `level_exp` and `skill_group_chances`.

### Worker Record (variable: 713 bytes + icon path)

| Offset           | Type       | Field                     | Notes                         |
| ---------------- | ---------- | ------------------------- | ----------------------------- |
| `+0x00`          | u16        | worker_id                 |                               |
| `+0x02`          | u16        | worker_id_dup             | Equals `worker_id` on every record |
| `+0x04`          | u16        | next_worker_id            |                               |
| `+0x06`          | u16        | default_skill_key         |                               |
| `+0x08`          | u16        | lop_exchange_key          |                               |
| `+0x0A`          | u16        | pest_control_exchange_key |                               |
| `+0x0C`          | u32        | move_speed                |                               |
| `+0x10`          | u32        | stamina                   |                               |
| `+0x14`          | u32        | luck                      |                               |
| `+0x18`          | u8         | is_sellable               |                               |
| `+0x19`          | u64[31]    | sell_prices               |                               |
| `+0x111`         | u32[9]     | work_speeds               |                               |
| `+0x135`         | u64[31]    | level_exp                 |                               |
| `+0x22D`         | str8       | icon_path                 |                               |
| `icon_path+0x00` | u32[6]     | skill_group_chances       |                               |
| `icon_path+0x18` | u32[31]    | upgrade_chances           |                               |

## Garden Exchanges

`lop_exchange_key` and `pest_control_exchange_key` are keys of
[`itemexchangesource.bss`](itemexchangesource_bss.md). The ten exchanges `28023`
to `28032` are the only ones of `exchange_type` 10 (GardenManage) on clients
1784, 3474 and 3561. A worker who looks after a garden runs the first key when
the crop needs pruning and the second when it has pests, and the drop group of
the exchange gives the items (Monk's Branch and Weeds for `28023`). The second
key is the first plus 5 on every worker.

The names are the columns `LopExchangeKey` and `PestControlExchangeKey` of the
`PlantWorker_Table` sheet of the version 1784 server datasheets, equal on 89
of 89 workers and checked in the game code of client 1784.

## Work Speeds

`work_speeds` is indexed by product category (`CppEnums.ProductCategory`, see
[`itemexchangesource.bss`](itemexchangesource_bss.md)), so entry 2 is the speed
for Farm work, 5 for UseRecipe and 8 for LargeCraft. On client 3561, 103 of
106 workers store one speed under 2, 5, 6 and 8 and `0` under the rest. The
other three are dev workers: `7998` has a speed under 7 only, `7999` under 2
and 6 only, and `8000` has 7 as well. The handler shows entry 2 as Work Speed
(`base_work_speed` on the record): `30000000` is 30.00 in game.

## Levels

`sell_prices`, `level_exp` and `upgrade_chances` hold one value per worker level,
from level 0. Their length is the level range the client knows: 0 to 30 up to
client 2207 and 0 to 40 from client 2215 on.

- An Artisan Giant Worker (`7571`) sells for 5,000,000 at level 1 and
  100,000,000 at level 40 (client 3561). Only Skilled, Professional and Artisan
  workers have prices.
- `level_exp` starts at `10`, `15`, `21` on every worker but three dev workers.
  From level 11 on it depends on the grade. Levels 30 to 40 store one value,
  `6000` on base and Naive workers and `12000` on Artisan ones (client 3561).
- `upgrade_chances` starts at level 10. A base worker has `900000`, 90%, from
  level 10 on, and `0` below (client 3561). The dev workers `7996` and `7997`
  have 100% at every level.

## Skill Groups

`skill_group_chances` is the chance of each of the skill groups 0 to 5. The six
add up to `1000000` on all 106 workers of client 3561. Group 0 is `0` on every
worker. A base worker has 50%, 35% and 15% on groups 1 to 3. A Professional one
also has 7.5% or 10% on group 4, and an Artisan one the same share on group 5.

A group is a set of passive skills. The `GroupKey` column of the
`PlantWorkerPassiveSkill_Table` sheet puts 54 of its 71 skills in groups 1 to 5,
such as the packing skills `1904` to `1909` in group 4. The other 17, `2001` to
`2017`, have none. The default skills on client 3561 are `2001` to `2007`, `2012`,
`2018` and `2022`. No client file stores the group.

## Field Names

The names come from two sheets of the version 1784 server datasheets, matched
against the client 1784 file on all 89 workers:

| Field                 | Sheet column                                     | Equal    |
| --------------------- | ------------------------------------------------ | -------- |
| `default_skill_key`   | `PlantWorker_Table` `DefaultSkillKey`            | 89 of 89 |
| `is_sellable`         | `PlantWorker_Table` `IsSellable`                 | 89 of 89 |
| `sell_prices`         | `PlantWorker_Table` `SellPrice0` and up          | 89 of 89 |
| `level_exp`           | `PlantWorker_Table` `Lv0` to `Lv30`              | 89 of 89 |
| `skill_group_chances` | `PlantWorker_Table` `Group1` to `Group5`, from entry 1 | 89 of 89 |
| `upgrade_chances`     | `PlantWorker_Table` `Upgrade0` and up            | 89 of 89 |
| `work_speeds`         | `PlantWorkerSkill_Table` `WorkingEfficiency`, at `AvailablePlantObjectKind` | 89 of 89 |

The 2016 client's debug symbols list the same arrays in the same order in
`gc::PlantWorkerStaticStatus`: `_workerSkill` as 9 values,
`_workerNeedExperienceList`, `_skillGroupPercents` and `_upgradePercents`. The
decompiled version 1784 game code reads blocks of these sizes.

## Worker Species

The handler shows `worker_species` by name in the Worker Race column, the same
names as in [`plantzone.dbss`](../dbss/plantzone_dbss.md#worker_species-values).
Layouts 1 to 4 have no such field, so the column shows `-` there.

## Worker Grades

The file has no grade field. There is one pruning exchange per worker grade, so
the handler takes the name color from `lop_exchange_key` (checked against the
worker names in game on 2026-09-28):

| `lop_exchange_key` | Grade      | Color  | Workers (2026-09-27 client)                                      |
| ------------- | -------------- | ------ | ---------------------------------------------------------------- |
| `28023`       | Base or Naive  | green, white for Naive | 27: every plain `... Worker`, every `Naive ...` and the dev workers |
| `28024`       | Skilled        | blue   | 15, including `Demibeast Worker` (`8007`), which is white         |
| `28025`       | Professional   | yellow | 15                                                                |
| `28026`       | Artisan        | red    | 20, including the 115 WS Torres, Darifu, Zobadi and Afuaru        |
| `28027`       | Named          | yellow | 29 named workers such as Acher, Tirol and Tiny Nose               |

Naive and base workers share `28023`, and no other field in the record tells them apart, so on that key the handler checks the English name for `Naive`. The five dev workers (`7996` QA Worker: Time, `7997` QA Worker: Luck, `7998` Grand Chamberlain, `7999` Temporary Laborer, `8000` QA Super Worker) also hold `28023` but are white in game. `Demibeast Worker` (`8007`) holds `28024` but is white too: it is an unused worker with a goblin icon that upgrades into `Artisan Fadus Worker` (`8006`), per [BDO Codex](https://bdocodex.com/us/npc/8007/). The handler lists these six by ID.

Derived fields:

```text
name = LOC type 6, str_id1=worker_id, str_id4=0
icon_path = icon_paths[icon_index]
```

## Reference Rows

| Slot | Worker ID | Name           | Next Tier | Move | Stamina | Luck  | Icon Index | Base Work Speed |
| ---- | --------- | -------------- | --------- | ---- | ------- | ----- | ---------- | --------------- |
| 0    | `8047`    | Dokkebi Worker | `8048`    | 350  | 8       | 50000 | 0          | 60000000        |
| 100  | `7502`    | Giant Worker   | `7551`    | 200  | 25      | 50000 | 10         | 30000000        |
| 105  | `7504`    | Goblin Worker  | `7552`    | 350  | 8       | 50000 | 2          | 60000000        |

## Notes

- Observed decompressed size is `99,484` bytes, byte-identical in the pre-2026-09-27 fixture and the 2026-09-27 client.
- File size matches `8 + (106 * 0x390) + 4 + encoded icon path table`.
- The trailing icon table contains `38` DDS paths under `New_UI_Common_forLua/Widget/WorldMap/WorkerIcon/`.
