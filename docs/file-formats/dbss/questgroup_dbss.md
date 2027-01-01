# `questgroup.dbss` Format

## Purpose

Quest grouping table. Each record names a quest chain/group in Korean and lists the `quest.dbss` quest IDs that belong to that group. Clients up to 2059 also have `questgroupoffset.dbss`, which lists where every record sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records                                | Row bytes |
| ------ | -------------- | ----------------------- | ----- | -------------------------------------- | --------- |
| 1      | 1220 and later | `questgroup.dbss`       | 5,918 | 110 Quest Group Record, 474 Quest Link | 4         |
| 1      | 1220 and later | `questgroupoffset.dbss` | 1,144 | 114 Offset Row                         | 10        |

| Layout | File                    | Known            | Unknown    |
| ------ | ----------------------- | ---------------- | ---------- |
| 1      | `questgroup.dbss`       | 5,918 B (100.0%) | 0 B (0.0%) |
| 1      | `questgroupoffset.dbss` | 1,144 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `4e1fcd368b59`  |
| 3561   | Layout 1 | `4e1fcd368b59`  |
| 3537   | Layout 1 | `4e1fcd368b59`  |
| 3483   | Layout 1 | `4e1fcd368b59`  |
| 3482   | Layout 1 | `4e1fcd368b59`  |
| 3474   | Layout 1 | `4e1fcd368b59`  |
| 3473   | Layout 1 | `4e1fcd368b59`  |
| 3464   | Layout 1 | `4e1fcd368b59`  |
| 3458   | Layout 1 | `4e1fcd368b59`  |
| 3454   | Layout 1 | `4e1fcd368b59`  |
| 3444   | Layout 1 | `4e1fcd368b59`  |
| 3435   | Layout 1 | `4e1fcd368b59`  |
| 3426   | Layout 1 | `4e1fcd368b59`  |
| 3418   | Layout 1 | `4e1fcd368b59`  |
| 3412   | Layout 1 | `4e1fcd368b59`  |
| 3402   | Layout 1 | `4e1fcd368b59`  |
| 3396   | Layout 1 | `4e1fcd368b59`  |
| 3387   | Layout 1 | `4e1fcd368b59`  |
| 3381   | Layout 1 | `4e1fcd368b59`  |
| 3373   | Layout 1 | `4e1fcd368b59`  |
| 3364   | Layout 1 | `4e1fcd368b59`  |
| 3356   | Layout 1 | `4e1fcd368b59`  |
| 3349   | Layout 1 | `4e1fcd368b59`  |
| 3342   | Layout 1 | `4e1fcd368b59`  |
| 3335   | Layout 1 | `4e1fcd368b59`  |
| 3326   | Layout 1 | `4e1fcd368b59`  |
| 3321   | Layout 1 | `4e1fcd368b59`  |
| 3314   | Layout 1 | `4e1fcd368b59`  |
| 3303   | Layout 1 | `4e1fcd368b59`  |
| 3302   | Layout 1 | `4e1fcd368b59`  |
| 3293   | Layout 1 | `4e1fcd368b59`  |
| 3283   | Layout 1 | `4e1fcd368b59`  |
| 3275   | Layout 1 | `4e1fcd368b59`  |
| 3267   | Layout 1 | `4e1fcd368b59`  |
| 3258   | Layout 1 | `4e1fcd368b59`  |
| 3251   | Layout 1 | `4e1fcd368b59`  |
| 3242   | Layout 1 | `4e1fcd368b59`  |
| 3235   | Layout 1 | `4e1fcd368b59`  |
| 3229   | Layout 1 | `4e1fcd368b59`  |
| 3212   | Layout 1 | `4e1fcd368b59`  |
| 3203   | Layout 1 | `4e1fcd368b59`  |
| 3193   | Layout 1 | `4e1fcd368b59`  |
| 3186   | Layout 1 | `4e1fcd368b59`  |
| 3177   | Layout 1 | `4e1fcd368b59`  |
| 3169   | Layout 1 | `4e1fcd368b59`  |
| 3158   | Layout 1 | `4e1fcd368b59`  |
| 3151   | Layout 1 | `4e1fcd368b59`  |
| 3144   | Layout 1 | `4e1fcd368b59`  |
| 3133   | Layout 1 | `4e1fcd368b59`  |
| 3125   | Layout 1 | `4e1fcd368b59`  |
| 3118   | Layout 1 | `4e1fcd368b59`  |
| 3111   | Layout 1 | `4e1fcd368b59`  |
| 3103   | Layout 1 | `4e1fcd368b59`  |
| 3095   | Layout 1 | `4e1fcd368b59`  |
| 3086   | Layout 1 | `4e1fcd368b59`  |
| 3072   | Layout 1 | `4e1fcd368b59`  |
| 3062   | Layout 1 | `4e1fcd368b59`  |
| 3052   | Layout 1 | `4e1fcd368b59`  |
| 3045   | Layout 1 | `4e1fcd368b59`  |
| 3037   | Layout 1 | `4e1fcd368b59`  |
| 3030   | Layout 1 | `4e1fcd368b59`  |
| 3021   | Layout 1 | `4e1fcd368b59`  |
| 3012   | Layout 1 | `4e1fcd368b59`  |
| 3002   | Layout 1 | `4e1fcd368b59`  |
| 2995   | Layout 1 | `4e1fcd368b59`  |
| 2987   | Layout 1 | `4e1fcd368b59`  |
| 2978   | Layout 1 | `4e1fcd368b59`  |
| 2970   | Layout 1 | `4e1fcd368b59`  |
| 2959   | Layout 1 | `4e1fcd368b59`  |
| 2951   | Layout 1 | `4e1fcd368b59`  |
| 2942   | Layout 1 | `4e1fcd368b59`  |
| 2935   | Layout 1 | `4e1fcd368b59`  |
| 2932   | Layout 1 | `4e1fcd368b59`  |
| 2923   | Layout 1 | `4e1fcd368b59`  |
| 2919   | Layout 1 | `4e1fcd368b59`  |
| 2907   | Layout 1 | `4e1fcd368b59`  |
| 2900   | Layout 1 | `4e1fcd368b59`  |
| 2891   | Layout 1 | `4e1fcd368b59`  |
| 2882   | Layout 1 | `4e1fcd368b59`  |
| 2872   | Layout 1 | `4e1fcd368b59`  |
| 2863   | Layout 1 | `4e1fcd368b59`  |
| 2855   | Layout 1 | `4e1fcd368b59`  |
| 2849   | Layout 1 | `4e1fcd368b59`  |
| 2844   | Layout 1 | `4e1fcd368b59`  |
| 2834   | Layout 1 | `4e1fcd368b59`  |
| 2825   | Layout 1 | `4e1fcd368b59`  |
| 2819   | Layout 1 | `4e1fcd368b59`  |
| 2811   | Layout 1 | `4e1fcd368b59`  |
| 2803   | Layout 1 | `4e1fcd368b59`  |
| 2794   | Layout 1 | `4e1fcd368b59`  |
| 2783   | Layout 1 | `4e1fcd368b59`  |
| 2774   | Layout 1 | `4e1fcd368b59`  |
| 2765   | Layout 1 | `4e1fcd368b59`  |
| 2756   | Layout 1 | `4e1fcd368b59`  |
| 2750   | Layout 1 | `4e1fcd368b59`  |
| 2743   | Layout 1 | `4e1fcd368b59`  |
| 2736   | Layout 1 | `4e1fcd368b59`  |
| 2726   | Layout 1 | `4e1fcd368b59`  |
| 2717   | Layout 1 | `4e1fcd368b59`  |
| 2709   | Layout 1 | `4e1fcd368b59`  |
| 2703   | Layout 1 | `4e1fcd368b59`  |
| 2695   | Layout 1 | `4e1fcd368b59`  |
| 2684   | Layout 1 | `4e1fcd368b59`  |
| 2672   | Layout 1 | `4e1fcd368b59`  |
| 2665   | Layout 1 | `4e1fcd368b59`  |
| 2657   | Layout 1 | `4e1fcd368b59`  |
| 2649   | Layout 1 | `4e1fcd368b59`  |
| 2644   | Layout 1 | `4e1fcd368b59`  |
| 2637   | Layout 1 | `4e1fcd368b59`  |
| 2629   | Layout 1 | `4e1fcd368b59`  |
| 2619   | Layout 1 | `4e1fcd368b59`  |
| 2612   | Layout 1 | `4e1fcd368b59`  |
| 2606   | Layout 1 | `4e1fcd368b59`  |
| 2602   | Layout 1 | `4e1fcd368b59`  |
| 2601   | Layout 1 | `4e1fcd368b59`  |
| 2592   | Layout 1 | `4e1fcd368b59`  |
| 2583   | Layout 1 | `4e1fcd368b59`  |
| 2575   | Layout 1 | `4e1fcd368b59`  |
| 2567   | Layout 1 | `4e1fcd368b59`  |
| 2560   | Layout 1 | `4e1fcd368b59`  |
| 2553   | Layout 1 | `4e1fcd368b59`  |
| 2545   | Layout 1 | `4e1fcd368b59`  |
| 2538   | Layout 1 | `4e1fcd368b59`  |
| 2529   | Layout 1 | `4e1fcd368b59`  |
| 2519   | Layout 1 | `4e1fcd368b59`  |
| 2513   | Layout 1 | `4e1fcd368b59`  |
| 2510   | Layout 1 | `4e1fcd368b59`  |
| 2507   | Layout 1 | `4e1fcd368b59`  |
| 2503   | Layout 1 | `4e1fcd368b59`  |
| 2498   | Layout 1 | `4e1fcd368b59`  |
| 2492   | Layout 1 | `4e1fcd368b59`  |
| 2487   | Layout 1 | `4e1fcd368b59`  |
| 2480   | Layout 1 | `4e1fcd368b59`  |
| 2474   | Layout 1 | `4e1fcd368b59`  |
| 2468   | Layout 1 | `4e1fcd368b59`  |
| 2460   | Layout 1 | `4e1fcd368b59`  |
| 2453   | Layout 1 | `4e1fcd368b59`  |
| 2444   | Layout 1 | `4e1fcd368b59`  |
| 2438   | Layout 1 | `4e1fcd368b59`  |
| 2434   | Layout 1 | `4e1fcd368b59`  |
| 2429   | Layout 1 | `4e1fcd368b59`  |
| 2421   | Layout 1 | `4e1fcd368b59`  |
| 2414   | Layout 1 | `4e1fcd368b59`  |
| 2407   | Layout 1 | `4e1fcd368b59`  |
| 2401   | Layout 1 | `4e1fcd368b59`  |
| 2397   | Layout 1 | `4e1fcd368b59`  |
| 2393   | Layout 1 | `4e1fcd368b59`  |
| 2384   | Layout 1 | `4e1fcd368b59`  |
| 2378   | Layout 1 | `4e1fcd368b59`  |
| 2372   | Layout 1 | `4e1fcd368b59`  |
| 2358   | Layout 1 | `4e1fcd368b59`  |
| 2352   | Layout 1 | `4e1fcd368b59`  |
| 2347   | Layout 1 | `4e1fcd368b59`  |
| 2343   | Layout 1 | `4e1fcd368b59`  |
| 2335   | Layout 1 | `4e1fcd368b59`  |
| 2327   | Layout 1 | `4e1fcd368b59`  |
| 2324   | Layout 1 | `4e1fcd368b59`  |
| 2319   | Layout 1 | `4e1fcd368b59`  |
| 2313   | Layout 1 | `4e1fcd368b59`  |
| 2308   | Layout 1 | `4e1fcd368b59`  |
| 2302   | Layout 1 | `4e1fcd368b59`  |
| 2295   | Layout 1 | `4e1fcd368b59`  |
| 2290   | Layout 1 | `4e1fcd368b59`  |
| 2284   | Layout 1 | `4e1fcd368b59`  |
| 2276   | Layout 1 | `4e1fcd368b59`  |
| 2269   | Layout 1 | `4e1fcd368b59`  |
| 2259   | Layout 1 | `4e1fcd368b59`  |
| 2250   | Layout 1 | `4e1fcd368b59`  |
| 2243   | Layout 1 | `4e1fcd368b59`  |
| 2235   | Layout 1 | `4e1fcd368b59`  |
| 2229   | Layout 1 | `4e1fcd368b59`  |
| 2224   | Layout 1 | `4e1fcd368b59`  |
| 2218   | Layout 1 | `4e1fcd368b59`  |
| 2215   | Layout 1 | `4e1fcd368b59`  |
| 2207   | Layout 1 | `4e1fcd368b59`  |
| 2203   | Layout 1 | `4e1fcd368b59`  |
| 2196   | Layout 1 | `4e1fcd368b59`  |
| 2192   | Layout 1 | `4e1fcd368b59`  |
| 2189   | Layout 1 | `4e1fcd368b59`  |
| 2183   | Layout 1 | `4e1fcd368b59`  |
| 2179   | Layout 1 | `4e1fcd368b59`  |
| 2171   | Layout 1 | `4e1fcd368b59`  |
| 2163   | Layout 1 | `4e1fcd368b59`  |
| 2156   | Layout 1 | `4e1fcd368b59`  |
| 2151   | Layout 1 | `4e1fcd368b59`  |
| 2147   | Layout 1 | `4e1fcd368b59`  |
| 2142   | Layout 1 | `4e1fcd368b59`  |
| 2138   | Layout 1 | `4e1fcd368b59`  |
| 2134   | Layout 1 | `4e1fcd368b59`  |
| 2130   | Layout 1 | `4e1fcd368b59`  |
| 2122   | Layout 1 | `4e1fcd368b59`  |
| 2107   | Layout 1 | `4e1fcd368b59`  |
| 2098   | Layout 1 | `4e1fcd368b59`  |
| 2089   | Layout 1 | `4e1fcd368b59`  |
| 2081   | Layout 1 | `4e1fcd368b59`  |
| 2073   | Layout 1 | `4e1fcd368b59`  |
| 2067   | Layout 1 | `4e1fcd368b59`  |
| 2063   | Layout 1 | `4e1fcd368b59`  |
| 2059   | Layout 1 | `4e1fcd368b59`  |
| 2052   | Layout 1 | `4e1fcd368b59`  |
| 2044   | Layout 1 | `4e1fcd368b59`  |
| 2039   | Layout 1 | `4e1fcd368b59`  |
| 2032   | Layout 1 | `4e1fcd368b59`  |
| 2025   | Layout 1 | `4e1fcd368b59`  |
| 2011   | Layout 1 | `4e1fcd368b59`  |
| 2005   | Layout 1 | `4e1fcd368b59`  |
| 2000   | Layout 1 | `4e1fcd368b59`  |
| 1996   | Layout 1 | `4e1fcd368b59`  |
| 1991   | Layout 1 | `4e1fcd368b59`  |
| 1985   | Layout 1 | `4e1fcd368b59`  |
| 1980   | Layout 1 | `4e1fcd368b59`  |
| 1969   | Layout 1 | `4e1fcd368b59`  |
| 1964   | Layout 1 | `4e1fcd368b59`  |
| 1958   | Layout 1 | `4e1fcd368b59`  |
| 1950   | Layout 1 | `4e1fcd368b59`  |
| 1945   | Layout 1 | `4e1fcd368b59`  |
| 1937   | Layout 1 | `4e1fcd368b59`  |
| 1933   | Layout 1 | `4e1fcd368b59`  |
| 1927   | Layout 1 | `4e1fcd368b59`  |
| 1921   | Layout 1 | `4e1fcd368b59`  |
| 1914   | Layout 1 | `4e1fcd368b59`  |
| 1908   | Layout 1 | `4e1fcd368b59`  |
| 1897   | Layout 1 | `4e1fcd368b59`  |
| 1892   | Layout 1 | `4e1fcd368b59`  |
| 1886   | Layout 1 | `4e1fcd368b59`  |
| 1881   | Layout 1 | `4e1fcd368b59`  |
| 1871   | Layout 1 | `4e1fcd368b59`  |
| 1866   | Layout 1 | `4e1fcd368b59`  |
| 1862   | Layout 1 | `4e1fcd368b59`  |
| 1854   | Layout 1 | `4e1fcd368b59`  |
| 1846   | Layout 1 | `4e1fcd368b59`  |
| 1838   | Layout 1 | `4e1fcd368b59`  |
| 1832   | Layout 1 | `4e1fcd368b59`  |
| 1826   | Layout 1 | `4e1fcd368b59`  |
| 1822   | Layout 1 | `4e1fcd368b59`  |
| 1818   | Layout 1 | `4e1fcd368b59`  |
| 1804   | Layout 1 | `4e1fcd368b59`  |
| 1794   | Layout 1 | `4e1fcd368b59`  |
| 1790   | Layout 1 | `4e1fcd368b59`  |
| 1784   | Layout 1 | `4e1fcd368b59`  |
| 1774   | Layout 1 | `4e1fcd368b59`  |
| 1771   | Layout 1 | `4e1fcd368b59`  |
| 1762   | Layout 1 | `4e1fcd368b59`  |
| 1759   | Layout 1 | `4e1fcd368b59`  |
| 1754   | Layout 1 | `4e1fcd368b59`  |
| 1749   | Layout 1 | `4e1fcd368b59`  |
| 1743   | Layout 1 | `4e1fcd368b59`  |
| 1737   | Layout 1 | `4e1fcd368b59`  |
| 1731   | Layout 1 | `4e1fcd368b59`  |
| 1725   | Layout 1 | `4e1fcd368b59`  |
| 1717   | Layout 1 | `4e1fcd368b59`  |
| 1710   | Layout 1 | `4e1fcd368b59`  |
| 1704   | Layout 1 | `4e1fcd368b59`  |
| 1698   | Layout 1 | `4e1fcd368b59`  |
| 1690   | Layout 1 | `4e1fcd368b59`  |
| 1685   | Layout 1 | `4e1fcd368b59`  |
| 1680   | Layout 1 | `4e1fcd368b59`  |
| 1674   | Layout 1 | `4e1fcd368b59`  |
| 1668   | Layout 1 | `4e1fcd368b59`  |
| 1659   | Layout 1 | `4e1fcd368b59`  |
| 1649   | Layout 1 | `4e1fcd368b59`  |
| 1642   | Layout 1 | `4e1fcd368b59`  |
| 1636   | Layout 1 | `4e1fcd368b59`  |
| 1628   | Layout 1 | `4e1fcd368b59`  |
| 1622   | Layout 1 | `4e1fcd368b59`  |
| 1614   | Layout 1 | `4e1fcd368b59`  |
| 1608   | Layout 1 | `4e1fcd368b59`  |
| 1602   | Layout 1 | `4e1fcd368b59`  |
| 1598   | Layout 1 | `4e1fcd368b59`  |
| 1594   | Layout 1 | `4e1fcd368b59`  |
| 1590   | Layout 1 | `4e1fcd368b59`  |
| 1587   | Layout 1 | `4e1fcd368b59`  |
| 1584   | Layout 1 | `4e1fcd368b59`  |
| 1579   | Layout 1 | `4e1fcd368b59`  |
| 1572   | Layout 1 | `4e1fcd368b59`  |
| 1565   | Layout 1 | `4e1fcd368b59`  |
| 1559   | Layout 1 | `4e1fcd368b59`  |
| 1554   | Layout 1 | `4e1fcd368b59`  |
| 1547   | Layout 1 | `4e1fcd368b59`  |
| 1537   | Layout 1 | `4e1fcd368b59`  |
| 1529   | Layout 1 | `4e1fcd368b59`  |
| 1524   | Layout 1 | `4e1fcd368b59`  |
| 1519   | Layout 1 | `4e1fcd368b59`  |
| 1509   | Layout 1 | `4e1fcd368b59`  |
| 1506   | Layout 1 | `4e1fcd368b59`  |
| 1504   | Layout 1 | `4e1fcd368b59`  |
| 1500   | Layout 1 | `4e1fcd368b59`  |
| 1493   | Layout 1 | `4e1fcd368b59`  |
| 1489   | Layout 1 | `4e1fcd368b59`  |
| 1485   | Layout 1 | `4e1fcd368b59`  |
| 1481   | Layout 1 | `4e1fcd368b59`  |
| 1474   | Layout 1 | `4e1fcd368b59`  |
| 1466   | Layout 1 | `4e1fcd368b59`  |
| 1462   | Layout 1 | `4e1fcd368b59`  |
| 1459   | Layout 1 | `4e1fcd368b59`  |
| 1453   | Layout 1 | `4e1fcd368b59`  |
| 1450   | Layout 1 | `4e1fcd368b59`  |
| 1445   | Layout 1 | `4e1fcd368b59`  |
| 1439   | Layout 1 | `4e1fcd368b59`  |
| 1433   | Layout 1 | `4e1fcd368b59`  |
| 1430   | Layout 1 | `4e1fcd368b59`  |
| 1426   | Layout 1 | `4e1fcd368b59`  |
| 1421   | Layout 1 | `4e1fcd368b59`  |
| 1417   | Layout 1 | `4e1fcd368b59`  |
| 1416   | Layout 1 | `4e1fcd368b59`  |
| 1409   | Layout 1 | `4e1fcd368b59`  |
| 1405   | Layout 1 | `4e1fcd368b59`  |
| 1401   | Layout 1 | `4e1fcd368b59`  |
| 1396   | Layout 1 | `4e1fcd368b59`  |
| 1391   | Layout 1 | `4e1fcd368b59`  |
| 1390   | Layout 1 | `4e1fcd368b59`  |
| 1386   | Layout 1 | `4e1fcd368b59`  |
| 1381   | Layout 1 | `4e1fcd368b59`  |
| 1379   | Layout 1 | `4e1fcd368b59`  |
| 1372   | Layout 1 | `4e1fcd368b59`  |
| 1366   | Layout 1 | `4e1fcd368b59`  |
| 1364   | Layout 1 | `4e1fcd368b59`  |
| 1363   | Layout 1 | `4e1fcd368b59`  |
| 1360   | Layout 1 | `4e1fcd368b59`  |
| 1358   | Layout 1 | `4e1fcd368b59`  |
| 1355   | Layout 1 | `4e1fcd368b59`  |
| 1351   | Layout 1 | `4e1fcd368b59`  |
| 1348   | Layout 1 | `4e1fcd368b59`  |
| 1346   | Layout 1 | `4e1fcd368b59`  |
| 1341   | Layout 1 | `4e1fcd368b59`  |
| 1340   | Layout 1 | `4e1fcd368b59`  |
| 1338   | Layout 1 | `4e1fcd368b59`  |
| 1335   | Layout 1 | `4e1fcd368b59`  |
| 1333   | Layout 1 | `4e1fcd368b59`  |
| 1329   | Layout 1 | `4e1fcd368b59`  |
| 1327   | Layout 1 | `4e1fcd368b59`  |
| 1324   | Layout 1 | `4e1fcd368b59`  |
| 1321   | Layout 1 | `4e1fcd368b59`  |
| 1319   | Layout 1 | `4e1fcd368b59`  |
| 1318   | Layout 1 | `4e1fcd368b59`  |
| 1316   | Layout 1 | `4e1fcd368b59`  |
| 1313   | Layout 1 | `4e1fcd368b59`  |
| 1311   | Layout 1 | `4e1fcd368b59`  |
| 1309   | Layout 1 | `4e1fcd368b59`  |
| 1304   | Layout 1 | `4e1fcd368b59`  |
| 1292   | Layout 1 | `4e1fcd368b59`  |
| 1286   | Layout 1 | `4e1fcd368b59`  |
| 1280   | Layout 1 | `4e1fcd368b59`  |
| 1276   | Layout 1 | `4e1fcd368b59`  |
| 1267   | Layout 1 | `4e1fcd368b59`  |
| 1261   | Layout 1 | `4e1fcd368b59`  |
| 1256   | Layout 1 | `4e1fcd368b59`  |
| 1250   | Layout 1 | `4e1fcd368b59`  |
| 1246   | Layout 1 | `4e1fcd368b59`  |
| 1239   | Layout 1 | `4e1fcd368b59`  |
| 1230   | Layout 1 | `4e1fcd368b59`  |
| 1226   | Layout 1 | `4e1fcd368b59`  |
| 1220   | Layout 1 | `4e1fcd368b59`  |
| 1217   | No file  | `4e1fcd368b59`  |
| 1211   | No file  | `4e1fcd368b59`  |
| 1210   | No file  | `4e1fcd368b59`  |
| 1208   | No file  | `4e1fcd368b59`  |
| 1203   | No file  | `4e1fcd368b59`  |
| 1197   | No file  | `4e1fcd368b59`  |
| 1194   | No file  | `4e1fcd368b59`  |
| 1192   | No file  | `4e1fcd368b59`  |
| 1187   | No file  | `4e1fcd368b59`  |
| 1183   | No file  | `4e1fcd368b59`  |
| 1177   | No file  | `4e1fcd368b59`  |
| 1173   | No file  | `4e1fcd368b59`  |
| 1167   | No file  | `4e1fcd368b59`  |
| 1164   | No file  | `4e1fcd368b59`  |
| 1156   | No file  | `4e1fcd368b59`  |
| 1149   | No file  | `4e1fcd368b59`  |
| 1144   | No file  | `4e1fcd368b59`  |
| 1137   | No file  | `4e1fcd368b59`  |
| 1132   | No file  | `4e1fcd368b59`  |
| 1127   | No file  | `4e1fcd368b59`  |
| 1122   | No file  | `4e1fcd368b59`  |
| 1118   | No file  | `4e1fcd368b59`  |
| 1114   | No file  | `4e1fcd368b59`  |
| 1109   | No file  | `4e1fcd368b59`  |
| 1102   | No file  | `4e1fcd368b59`  |
| 1096   | No file  | `4e1fcd368b59`  |
| 1088   | No file  | `4e1fcd368b59`  |
| 1081   | No file  | `4e1fcd368b59`  |
| 1076   | No file  | `4e1fcd368b59`  |
| 1069   | No file  | `4e1fcd368b59`  |
| 1064   | No file  | `4e1fcd368b59`  |
| 1058   | No file  | `4e1fcd368b59`  |
| 1051   | No file  | `4e1fcd368b59`  |
| 1044   | No file  | `4e1fcd368b59`  |
| 1036   | No file  | `4e1fcd368b59`  |
| 1026   | No file  | `4e1fcd368b59`  |
| 1016   | No file  | `4e1fcd368b59`  |
| 1009   | No file  | `4e1fcd368b59`  |
| 1005   | No file  | `4e1fcd368b59`  |
| 1000   | No file  | `4e1fcd368b59`  |
| 998    | No file  | `4e1fcd368b59`  |
| 990    | No file  | `4e1fcd368b59`  |
| 979    | No file  | `4e1fcd368b59`  |
| 972    | No file  | `4e1fcd368b59`  |
| 963    | No file  | `4e1fcd368b59`  |
| 955    | No file  | `4e1fcd368b59`  |
| 946    | No file  | `4e1fcd368b59`  |
| 938    | No file  | `4e1fcd368b59`  |
| 927    | No file  | `4e1fcd368b59`  |
| 911    | No file  | `4e1fcd368b59`  |
| 904    | No file  | `4e1fcd368b59`  |
| 899    | No file  | `4e1fcd368b59`  |
| 894    | No file  | `4e1fcd368b59`  |
| 885    | No file  | `4e1fcd368b59`  |
| 879    | No file  | `4e1fcd368b59`  |
| 872    | No file  | `4e1fcd368b59`  |
| 864    | No file  | `4e1fcd368b59`  |
| 855    | No file  | `4e1fcd368b59`  |
| 853    | No file  | `4e1fcd368b59`  |
| 845    | No file  | `4e1fcd368b59`  |
| 837    | No file  | `4e1fcd368b59`  |
| 829    | No file  | `4e1fcd368b59`  |
| 822    | No file  | `4e1fcd368b59`  |
| 814    | No file  | `4e1fcd368b59`  |
| 805    | No file  | `4e1fcd368b59`  |
| 794    | No file  | `4e1fcd368b59`  |
| 787    | No file  | `4e1fcd368b59`  |
| 780    | No file  | `4e1fcd368b59`  |
| 771    | No file  | `4e1fcd368b59`  |
| 760    | No file  | `4e1fcd368b59`  |
| 748    | No file  | `4e1fcd368b59`  |
| 741    | No file  | `4e1fcd368b59`  |
| 736    | No file  | `4e1fcd368b59`  |
| 731    | No file  | `4e1fcd368b59`  |
| 723    | No file  | `4e1fcd368b59`  |
| 711    | No file  | `4e1fcd368b59`  |
| 707    | No file  | `4e1fcd368b59`  |
| 697    | No file  | `4e1fcd368b59`  |
| 689    | No file  | `4e1fcd368b59`  |
| 683    | No file  | `4e1fcd368b59`  |
| 678    | No file  | `4e1fcd368b59`  |
| 670    | No file  | `4e1fcd368b59`  |
| 661    | No file  | `4e1fcd368b59`  |
| 656    | No file  | `4e1fcd368b59`  |
| 652    | No file  | `4e1fcd368b59`  |
| 643    | No file  | `4e1fcd368b59`  |
| 637    | No file  | `4e1fcd368b59`  |
| 630    | No file  | `4e1fcd368b59`  |
| 627    | No file  | `4e1fcd368b59`  |
| 621    | No file  | `4e1fcd368b59`  |
| 617    | No file  | `4e1fcd368b59`  |
| 615    | No file  | `4e1fcd368b59`  |
| 606    | No file  | `4e1fcd368b59`  |
| 599    | No file  | `4e1fcd368b59`  |
| 592    | No file  | `4e1fcd368b59`  |
| 586    | No file  | `4e1fcd368b59`  |
| 577    | No file  | `4e1fcd368b59`  |
| 569    | No file  | `4e1fcd368b59`  |
| 561    | No file  | `4e1fcd368b59`  |
| 554    | No file  | `4e1fcd368b59`  |
| 542    | No file  | `4e1fcd368b59`  |
| 532    | No file  | `4e1fcd368b59`  |
| 531    | No file  | `4e1fcd368b59`  |
| 526    | No file  | `4e1fcd368b59`  |
| 521    | No file  | `4e1fcd368b59`  |
| 517    | No file  | `4e1fcd368b59`  |
| 510    | No file  | `4e1fcd368b59`  |
| 508    | No file  | `4e1fcd368b59`  |
| 504    | No file  | `4e1fcd368b59`  |
| 497    | No file  | `4e1fcd368b59`  |
| 491    | No file  | `4e1fcd368b59`  |
| 485    | No file  | `4e1fcd368b59`  |
| 478    | No file  | `4e1fcd368b59`  |
| 472    | No file  | `4e1fcd368b59`  |
| 466    | No file  | `4e1fcd368b59`  |
| 457    | No file  | `4e1fcd368b59`  |
| 452    | No file  | `4e1fcd368b59`  |
| 449    | No file  | `4e1fcd368b59`  |
| 435    | No file  | `4e1fcd368b59`  |

<!-- versions:end -->

## Companion Files

| File          | Required | Role                                             |
| ------------- | -------- | ------------------------------------------------ |
| `quest.dbss`  | Optional | Provides full quest records for listed quest IDs |
| `questgroupoffset.dbss` | Optional | `group_id -> (data_offset, data_size)` of every record, on clients up to 2059. The parser walks the main file without it |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type                      | Field   | Notes                                       |
| ------- | ------------------------- | ------- | ------------------------------------------- |
| `+0x00` | u32                       | count   | Number of quest group records; `110` in the pre-2026-09-27 fixture and in the 2026-09-27 client |
| `+0x04` | Quest Group Record[count] | records | See Quest Group Record                      |

Records start immediately after the header at `+0x04`. Records are variable length because each group name and child quest list can have different sizes.

### Quest Group Record (variable: 18 bytes + name and quest links)

| Offset         | Type                    | Field       | Notes                                                              |
| -------------- | ----------------------- | ----------- | ------------------------------------------------------------------ |
| `+0x00`        | u16                     | group_id    | Quest group identifier; also appears in child quest IDs            |
| `+0x02`        | str16                   | name_kr     | Korean quest group title, not NUL-terminated; see Field Names      |
| `name_kr+0x00` | u32                     | quest_count | Number of child quest IDs                                          |
| `name_kr+0x04` | Quest Link[quest_count] | quests      | `quest_count` child quest references                               |
| `quests+0x00`  | u32                     | text_no     | The row of the texts (LOC type `25`) in the split language file `Head_LanguageData_*.dbss`, `0` for none. `0` on every row of every client, see Field Names |

### Quest Link (4 bytes)

| Offset  | Type | Field    | Notes                                             |
| ------- | ---- | -------- | ------------------------------------------------- |
| `+0x00` | u16  | group_id | Child quest group ID; normally matches parent     |
| `+0x02` | u16  | quest_no | 1-based quest number within the group             |

The corresponding `quest.dbss` `quest_id` is the same 4 bytes interpreted as a little-endian `u32`:

```text
quest_id = (quest_no << 16) | group_id
```

### `questgroupoffset.dbss`

Bare offset table into `questgroup.dbss` (no PABR magic, no trailer), on clients
up to 2059.

| Offset  | Type              | Field | Notes                              |
| ------- | ----------------- | ----- | ---------------------------------- |
| `+0x00` | u32               | count | Equals the `questgroup.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                     |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                      |
| ------- | ---- | ----------- | ---------------------------------------------------------- |
| `+0x00` | u16  | group_id | Key of the record it points at |
| `+0x02` | u32  | data_offset | Absolute offset of the record in `questgroup.dbss`, at its `group_id` |
| `+0x06` | u32  | data_size   | The whole record |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. On clients
1220 to 2059 every index row points at the record of its `group_id`, and the
rows cover the main file from `+0x04` to its end.

## Observed Records

Pre-2026-09-27 fixture:

| File Offset | Group ID | Name KR                  | Quest Count | Quest IDs                         |
| ----------- | -------- | ------------------------ | ----------- | --------------------------------- |
| `0x000004`  | `1022`   | `소서러, 여정의 시작`    | `3`         | `66558`, `132094`, `197630`       |
| `0x000038`  | `1014`   | `워리어, 여정의 시작`    | `3`         | `66550`, `132086`, `197622`       |
| `0x00006C`  | `1055`   | `해적이 숨겨 놓은 보물`  | `6`         | `66591` .. `394271`               |
| `0x0000AE`  | `503`    | `소서러의 기술`          | `4`         | `66039`, `131575`, `197111`, `262647` |
| `0x0000DE`  | `3100`   | `칼페온의 레이트 가문`   | `4`         | `68636`, `134172`, `199708`, `265244` |

## Field Names

The record is the `Group_Quest` sheet of the version 1784 server datasheets
(`QuestGroup`, `GroupName`). `+0x02` to `+0x09` is the u64 code unit count of
`name_kr`, and the text starts at `+0x0A`. Earlier versions of this doc read
those 8 bytes as a u16 `name_len`, a u32 `unknown_04` and a u16 `unknown_08`.
The upper six bytes are `0` because no title has 65,536 code units. The quest
list holds `(group, 1)`, `(group, 2)`, ... for as long as the quest exists.

`text_no` is looked up under LOC type `25` when the game runs with split
language files, checked in the game code of client 1784. No sheet column
fills it. The [`newquest.bss`](../bss/newquest_bss.md) groups end in the same field.

The sheet and a private server's own file hold the same 114 groups with the
same names; client 3474 shares 110 of them, all with the same name.

## Notes

- Observed decompressed size is `6,038` bytes in the pre-2026-09-27 fixture and `5,918` in the 2026-09-27 client.
- `(file_size - 4) / count` is not integral, confirming variable-length records.
- All 504 child quest IDs were found as little-endian `u32` values in the extracted `quest.dbss` sample. All are `allquestlist.bss` entries: 504 of 504 in the pre-2026-09-27 fixture, 474 of 474 in the 2026-09-27 client.
- Child links are stored as `(group_id, quest_no)` pairs, not as standalone `u32` fields, but the byte representation is identical to the derived `quest_id`.
- `quest_count` ranges from `0` to `21` in both files. Two groups are empty in the fixture and nine in the 2026-09-27 client, which emptied group `1022` (Sorceress, Beginning of the Journey) among others.
- The `name_kr` count ranges from `3` to `15` UTF-16 code units.

## Open Questions

### Localization

Group names are stored inline as Korean UTF-16 text. LOC type `18` rows keyed by `str_id1=group_id` provide child quest titles, not group names. The handler reads English group names from LOC type `25` keyed by `str_id1=group_id` (group `1022` `소서러, 여정의 시작` is "Sorceress, Beginning of the Journey"); all 110 groups have one in both the pre-2026-09-27 fixture and the 2026-09-27 client.
