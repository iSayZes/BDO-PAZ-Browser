# `growthpasspointshop.dbss` Format

## Purpose

A keyed table whose name points at a Growth Pass point shop. On client 3473
the file holds no records: it is a u32 count of `0`, and so is its offset
file. On client 1784 it holds 15 fixed-size 28-byte records: the item, its count,
its price and how often a family can buy it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes | Records              | Row bytes |
| ------ | -------------- | -------------------------------- | ----- | -------------------- | --------- |
| 2      | 3418 and later | `growthpasspointshop.dbss`       | 4     | -                    | -         |
| 2      | 3418 and later | `growthpasspointshopoffset.dbss` | 4     | -                    | -         |
| 1      | 1717 to 3412   | `growthpasspointshop.dbss`       | 424   | 15 Point Shop Record | 28        |
| 1      | 1717 to 3412   | `growthpasspointshopoffset.dbss` | 184   | 15 Index Row         | 12        |

| Layout | File                             | Known          | Unknown      |
| ------ | -------------------------------- | -------------- | ------------ |
| 2      | `growthpasspointshop.dbss`       | 4 B (100.0%)   | 0 B (0.0%)   |
| 2      | `growthpasspointshopoffset.dbss` | 4 B (100.0%)   | 0 B (0.0%)   |
| 1      | `growthpasspointshop.dbss`       | 364 B (85.8%)  | 60 B (14.2%) |
| 1      | `growthpasspointshopoffset.dbss` | 184 B (100.0%) | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `dfb7b9772464`  |
| 3561   | Layout 2 | `dfb7b9772464`  |
| 3537   | Layout 2 | `dfb7b9772464`  |
| 3483   | Layout 2 | `dfb7b9772464`  |
| 3482   | Layout 2 | `dfb7b9772464`  |
| 3474   | Layout 2 | `dfb7b9772464`  |
| 3473   | Layout 2 | `dfb7b9772464`  |
| 3464   | Layout 2 | `dfb7b9772464`  |
| 3458   | Layout 2 | `dfb7b9772464`  |
| 3454   | Layout 2 | `dfb7b9772464`  |
| 3444   | Layout 2 | `dfb7b9772464`  |
| 3435   | Layout 2 | `dfb7b9772464`  |
| 3426   | Layout 2 | `dfb7b9772464`  |
| 3418   | Layout 2 | `dfb7b9772464`  |
| 3412   | Layout 1 | `dfb7b9772464`  |
| 3402   | Layout 1 | `dfb7b9772464`  |
| 3396   | Layout 1 | `dfb7b9772464`  |
| 3387   | Layout 1 | `dfb7b9772464`  |
| 3381   | Layout 1 | `dfb7b9772464`  |
| 3373   | Layout 1 | `dfb7b9772464`  |
| 3364   | Layout 1 | `dfb7b9772464`  |
| 3356   | Layout 1 | `dfb7b9772464`  |
| 3349   | Layout 1 | `dfb7b9772464`  |
| 3342   | Layout 1 | `dfb7b9772464`  |
| 3335   | Layout 1 | `dfb7b9772464`  |
| 3326   | Layout 1 | `dfb7b9772464`  |
| 3321   | Layout 1 | `dfb7b9772464`  |
| 3314   | Layout 1 | `dfb7b9772464`  |
| 3303   | Layout 1 | `dfb7b9772464`  |
| 3302   | Layout 1 | `dfb7b9772464`  |
| 3293   | Layout 1 | `dfb7b9772464`  |
| 3283   | Layout 1 | `dfb7b9772464`  |
| 3275   | Layout 1 | `dfb7b9772464`  |
| 3267   | Layout 1 | `dfb7b9772464`  |
| 3258   | Layout 1 | `dfb7b9772464`  |
| 3251   | Layout 1 | `dfb7b9772464`  |
| 3242   | Layout 1 | `dfb7b9772464`  |
| 3235   | Layout 1 | `dfb7b9772464`  |
| 3229   | Layout 1 | `dfb7b9772464`  |
| 3212   | Layout 1 | `dfb7b9772464`  |
| 3203   | Layout 1 | `dfb7b9772464`  |
| 3193   | Layout 1 | `dfb7b9772464`  |
| 3186   | Layout 1 | `dfb7b9772464`  |
| 3177   | Layout 1 | `dfb7b9772464`  |
| 3169   | Layout 1 | `dfb7b9772464`  |
| 3158   | Layout 1 | `dfb7b9772464`  |
| 3151   | Layout 1 | `dfb7b9772464`  |
| 3144   | Layout 1 | `dfb7b9772464`  |
| 3133   | Layout 1 | `dfb7b9772464`  |
| 3125   | Layout 1 | `dfb7b9772464`  |
| 3118   | Layout 1 | `dfb7b9772464`  |
| 3111   | Layout 1 | `dfb7b9772464`  |
| 3103   | Layout 1 | `dfb7b9772464`  |
| 3095   | Layout 1 | `dfb7b9772464`  |
| 3086   | Layout 1 | `dfb7b9772464`  |
| 3072   | Layout 1 | `dfb7b9772464`  |
| 3062   | Layout 1 | `dfb7b9772464`  |
| 3052   | Layout 1 | `dfb7b9772464`  |
| 3045   | Layout 1 | `dfb7b9772464`  |
| 3037   | Layout 1 | `dfb7b9772464`  |
| 3030   | Layout 1 | `dfb7b9772464`  |
| 3021   | Layout 1 | `dfb7b9772464`  |
| 3012   | Layout 1 | `dfb7b9772464`  |
| 3002   | Layout 1 | `dfb7b9772464`  |
| 2995   | Layout 1 | `dfb7b9772464`  |
| 2987   | Layout 1 | `dfb7b9772464`  |
| 2978   | Layout 1 | `dfb7b9772464`  |
| 2970   | Layout 1 | `dfb7b9772464`  |
| 2959   | Layout 1 | `dfb7b9772464`  |
| 2951   | Layout 1 | `dfb7b9772464`  |
| 2942   | Layout 1 | `dfb7b9772464`  |
| 2935   | Layout 1 | `dfb7b9772464`  |
| 2932   | Layout 1 | `dfb7b9772464`  |
| 2923   | Layout 1 | `dfb7b9772464`  |
| 2919   | Layout 1 | `dfb7b9772464`  |
| 2907   | Layout 1 | `dfb7b9772464`  |
| 2900   | Layout 1 | `dfb7b9772464`  |
| 2891   | Layout 1 | `dfb7b9772464`  |
| 2882   | Layout 1 | `dfb7b9772464`  |
| 2872   | Layout 1 | `dfb7b9772464`  |
| 2863   | Layout 1 | `dfb7b9772464`  |
| 2855   | Layout 1 | `dfb7b9772464`  |
| 2849   | Layout 1 | `dfb7b9772464`  |
| 2844   | Layout 1 | `dfb7b9772464`  |
| 2834   | Layout 1 | `dfb7b9772464`  |
| 2825   | Layout 1 | `dfb7b9772464`  |
| 2819   | Layout 1 | `dfb7b9772464`  |
| 2811   | Layout 1 | `dfb7b9772464`  |
| 2803   | Layout 1 | `dfb7b9772464`  |
| 2794   | Layout 1 | `dfb7b9772464`  |
| 2783   | Layout 1 | `dfb7b9772464`  |
| 2774   | Layout 1 | `dfb7b9772464`  |
| 2765   | Layout 1 | `dfb7b9772464`  |
| 2756   | Layout 1 | `dfb7b9772464`  |
| 2750   | Layout 1 | `dfb7b9772464`  |
| 2743   | Layout 1 | `dfb7b9772464`  |
| 2736   | Layout 1 | `dfb7b9772464`  |
| 2726   | Layout 1 | `dfb7b9772464`  |
| 2717   | Layout 1 | `dfb7b9772464`  |
| 2709   | Layout 1 | `dfb7b9772464`  |
| 2703   | Layout 1 | `dfb7b9772464`  |
| 2695   | Layout 1 | `dfb7b9772464`  |
| 2684   | Layout 1 | `dfb7b9772464`  |
| 2672   | Layout 1 | `dfb7b9772464`  |
| 2665   | Layout 1 | `dfb7b9772464`  |
| 2657   | Layout 1 | `dfb7b9772464`  |
| 2649   | Layout 1 | `dfb7b9772464`  |
| 2644   | Layout 1 | `dfb7b9772464`  |
| 2637   | Layout 1 | `dfb7b9772464`  |
| 2629   | Layout 1 | `dfb7b9772464`  |
| 2619   | Layout 1 | `dfb7b9772464`  |
| 2612   | Layout 1 | `dfb7b9772464`  |
| 2606   | Layout 1 | `dfb7b9772464`  |
| 2602   | Layout 1 | `dfb7b9772464`  |
| 2601   | Layout 1 | `dfb7b9772464`  |
| 2592   | Layout 1 | `dfb7b9772464`  |
| 2583   | Layout 1 | `dfb7b9772464`  |
| 2575   | Layout 1 | `dfb7b9772464`  |
| 2567   | Layout 1 | `dfb7b9772464`  |
| 2560   | Layout 1 | `dfb7b9772464`  |
| 2553   | Layout 1 | `dfb7b9772464`  |
| 2545   | Layout 1 | `dfb7b9772464`  |
| 2538   | Layout 1 | `dfb7b9772464`  |
| 2529   | Layout 1 | `dfb7b9772464`  |
| 2519   | Layout 1 | `dfb7b9772464`  |
| 2513   | Layout 1 | `dfb7b9772464`  |
| 2510   | Layout 1 | `dfb7b9772464`  |
| 2507   | Layout 1 | `dfb7b9772464`  |
| 2503   | Layout 1 | `dfb7b9772464`  |
| 2498   | Layout 1 | `dfb7b9772464`  |
| 2492   | Layout 1 | `dfb7b9772464`  |
| 2487   | Layout 1 | `dfb7b9772464`  |
| 2480   | Layout 1 | `dfb7b9772464`  |
| 2474   | Layout 1 | `dfb7b9772464`  |
| 2468   | Layout 1 | `dfb7b9772464`  |
| 2460   | Layout 1 | `dfb7b9772464`  |
| 2453   | Layout 1 | `dfb7b9772464`  |
| 2444   | Layout 1 | `dfb7b9772464`  |
| 2438   | Layout 1 | `dfb7b9772464`  |
| 2434   | Layout 1 | `dfb7b9772464`  |
| 2429   | Layout 1 | `dfb7b9772464`  |
| 2421   | Layout 1 | `dfb7b9772464`  |
| 2414   | Layout 1 | `dfb7b9772464`  |
| 2407   | Layout 1 | `dfb7b9772464`  |
| 2401   | Layout 1 | `dfb7b9772464`  |
| 2397   | Layout 1 | `dfb7b9772464`  |
| 2393   | Layout 1 | `dfb7b9772464`  |
| 2384   | Layout 1 | `dfb7b9772464`  |
| 2378   | Layout 1 | `dfb7b9772464`  |
| 2372   | Layout 1 | `dfb7b9772464`  |
| 2358   | Layout 1 | `dfb7b9772464`  |
| 2352   | Layout 1 | `dfb7b9772464`  |
| 2347   | Layout 1 | `dfb7b9772464`  |
| 2343   | Layout 1 | `dfb7b9772464`  |
| 2335   | Layout 1 | `dfb7b9772464`  |
| 2327   | Layout 1 | `dfb7b9772464`  |
| 2324   | Layout 1 | `dfb7b9772464`  |
| 2319   | Layout 1 | `dfb7b9772464`  |
| 2313   | Layout 1 | `dfb7b9772464`  |
| 2308   | Layout 1 | `dfb7b9772464`  |
| 2302   | Layout 1 | `dfb7b9772464`  |
| 2295   | Layout 1 | `dfb7b9772464`  |
| 2290   | Layout 1 | `dfb7b9772464`  |
| 2284   | Layout 1 | `dfb7b9772464`  |
| 2276   | Layout 1 | `dfb7b9772464`  |
| 2269   | Layout 1 | `dfb7b9772464`  |
| 2259   | Layout 1 | `dfb7b9772464`  |
| 2250   | Layout 1 | `dfb7b9772464`  |
| 2243   | Layout 1 | `dfb7b9772464`  |
| 2235   | Layout 1 | `dfb7b9772464`  |
| 2229   | Layout 1 | `dfb7b9772464`  |
| 2224   | Layout 1 | `dfb7b9772464`  |
| 2218   | Layout 1 | `dfb7b9772464`  |
| 2215   | Layout 1 | `dfb7b9772464`  |
| 2207   | Layout 1 | `dfb7b9772464`  |
| 2203   | Layout 1 | `dfb7b9772464`  |
| 2196   | Layout 1 | `dfb7b9772464`  |
| 2192   | Layout 1 | `dfb7b9772464`  |
| 2189   | Layout 1 | `dfb7b9772464`  |
| 2183   | Layout 1 | `dfb7b9772464`  |
| 2179   | Layout 1 | `dfb7b9772464`  |
| 2171   | Layout 1 | `dfb7b9772464`  |
| 2163   | Layout 1 | `dfb7b9772464`  |
| 2156   | Layout 1 | `dfb7b9772464`  |
| 2151   | Layout 1 | `dfb7b9772464`  |
| 2147   | Layout 1 | `dfb7b9772464`  |
| 2142   | Layout 1 | `dfb7b9772464`  |
| 2138   | Layout 1 | `dfb7b9772464`  |
| 2134   | Layout 1 | `dfb7b9772464`  |
| 2130   | Layout 1 | `dfb7b9772464`  |
| 2122   | Layout 1 | `dfb7b9772464`  |
| 2107   | Layout 1 | `dfb7b9772464`  |
| 2098   | Layout 1 | `dfb7b9772464`  |
| 2089   | Layout 1 | `dfb7b9772464`  |
| 2081   | Layout 1 | `dfb7b9772464`  |
| 2073   | Layout 1 | `dfb7b9772464`  |
| 2067   | Layout 1 | `dfb7b9772464`  |
| 2063   | Layout 1 | `dfb7b9772464`  |
| 2059   | Layout 1 | `dfb7b9772464`  |
| 2052   | Layout 1 | `dfb7b9772464`  |
| 2044   | Layout 1 | `dfb7b9772464`  |
| 2039   | Layout 1 | `dfb7b9772464`  |
| 2032   | Layout 1 | `dfb7b9772464`  |
| 2025   | Layout 1 | `dfb7b9772464`  |
| 2011   | Layout 1 | `dfb7b9772464`  |
| 2005   | Layout 1 | `dfb7b9772464`  |
| 2000   | Layout 1 | `dfb7b9772464`  |
| 1996   | Layout 1 | `dfb7b9772464`  |
| 1991   | Layout 1 | `dfb7b9772464`  |
| 1985   | Layout 1 | `dfb7b9772464`  |
| 1980   | Layout 1 | `dfb7b9772464`  |
| 1969   | Layout 1 | `dfb7b9772464`  |
| 1964   | Layout 1 | `dfb7b9772464`  |
| 1958   | Layout 1 | `dfb7b9772464`  |
| 1950   | Layout 1 | `dfb7b9772464`  |
| 1945   | Layout 1 | `dfb7b9772464`  |
| 1937   | Layout 1 | `dfb7b9772464`  |
| 1933   | Layout 1 | `dfb7b9772464`  |
| 1927   | Layout 1 | `dfb7b9772464`  |
| 1921   | Layout 1 | `dfb7b9772464`  |
| 1914   | Layout 1 | `dfb7b9772464`  |
| 1908   | Layout 1 | `dfb7b9772464`  |
| 1897   | Layout 1 | `dfb7b9772464`  |
| 1892   | Layout 1 | `dfb7b9772464`  |
| 1886   | Layout 1 | `dfb7b9772464`  |
| 1881   | Layout 1 | `dfb7b9772464`  |
| 1871   | Layout 1 | `dfb7b9772464`  |
| 1866   | Layout 1 | `dfb7b9772464`  |
| 1862   | Layout 1 | `dfb7b9772464`  |
| 1854   | Layout 1 | `dfb7b9772464`  |
| 1846   | Layout 1 | `dfb7b9772464`  |
| 1838   | Layout 1 | `dfb7b9772464`  |
| 1832   | Layout 1 | `dfb7b9772464`  |
| 1826   | Layout 1 | `dfb7b9772464`  |
| 1822   | Layout 1 | `dfb7b9772464`  |
| 1818   | Layout 1 | `dfb7b9772464`  |
| 1804   | Layout 1 | `dfb7b9772464`  |
| 1794   | Layout 1 | `dfb7b9772464`  |
| 1790   | Layout 1 | `dfb7b9772464`  |
| 1784   | Layout 1 | `dfb7b9772464`  |
| 1774   | Layout 1 | `dfb7b9772464`  |
| 1771   | Layout 1 | `dfb7b9772464`  |
| 1762   | Layout 1 | `dfb7b9772464`  |
| 1759   | Layout 1 | `dfb7b9772464`  |
| 1754   | Layout 1 | `dfb7b9772464`  |
| 1749   | Layout 1 | `dfb7b9772464`  |
| 1743   | Layout 1 | `dfb7b9772464`  |
| 1737   | Layout 1 | `dfb7b9772464`  |
| 1731   | Layout 1 | `dfb7b9772464`  |
| 1725   | Layout 1 | `dfb7b9772464`  |
| 1717   | Layout 1 | `dfb7b9772464`  |
| 1710   | No file  | `dfb7b9772464`  |
| 1704   | No file  | `dfb7b9772464`  |
| 1698   | No file  | `dfb7b9772464`  |
| 1690   | No file  | `dfb7b9772464`  |
| 1685   | No file  | `dfb7b9772464`  |
| 1680   | No file  | `dfb7b9772464`  |
| 1674   | No file  | `dfb7b9772464`  |
| 1668   | No file  | `dfb7b9772464`  |
| 1659   | No file  | `dfb7b9772464`  |
| 1649   | No file  | `dfb7b9772464`  |
| 1642   | No file  | `dfb7b9772464`  |
| 1636   | No file  | `dfb7b9772464`  |
| 1628   | No file  | `dfb7b9772464`  |
| 1622   | No file  | `dfb7b9772464`  |
| 1614   | No file  | `dfb7b9772464`  |
| 1608   | No file  | `dfb7b9772464`  |
| 1602   | No file  | `dfb7b9772464`  |
| 1598   | No file  | `dfb7b9772464`  |
| 1594   | No file  | `dfb7b9772464`  |
| 1590   | No file  | `dfb7b9772464`  |
| 1587   | No file  | `dfb7b9772464`  |
| 1584   | No file  | `dfb7b9772464`  |
| 1579   | No file  | `dfb7b9772464`  |
| 1572   | No file  | `dfb7b9772464`  |
| 1565   | No file  | `dfb7b9772464`  |
| 1559   | No file  | `dfb7b9772464`  |
| 1554   | No file  | `dfb7b9772464`  |
| 1547   | No file  | `dfb7b9772464`  |
| 1537   | No file  | `dfb7b9772464`  |
| 1529   | No file  | `dfb7b9772464`  |
| 1524   | No file  | `dfb7b9772464`  |
| 1519   | No file  | `dfb7b9772464`  |
| 1509   | No file  | `dfb7b9772464`  |
| 1506   | No file  | `dfb7b9772464`  |
| 1504   | No file  | `dfb7b9772464`  |
| 1500   | No file  | `dfb7b9772464`  |
| 1493   | No file  | `dfb7b9772464`  |
| 1489   | No file  | `dfb7b9772464`  |
| 1485   | No file  | `dfb7b9772464`  |
| 1481   | No file  | `dfb7b9772464`  |
| 1474   | No file  | `dfb7b9772464`  |
| 1466   | No file  | `dfb7b9772464`  |
| 1462   | No file  | `dfb7b9772464`  |
| 1459   | No file  | `dfb7b9772464`  |
| 1453   | No file  | `dfb7b9772464`  |
| 1450   | No file  | `dfb7b9772464`  |
| 1445   | No file  | `dfb7b9772464`  |
| 1439   | No file  | `dfb7b9772464`  |
| 1433   | No file  | `dfb7b9772464`  |
| 1430   | No file  | `dfb7b9772464`  |
| 1426   | No file  | `dfb7b9772464`  |
| 1421   | No file  | `dfb7b9772464`  |
| 1417   | No file  | `dfb7b9772464`  |
| 1416   | No file  | `dfb7b9772464`  |
| 1409   | No file  | `dfb7b9772464`  |
| 1405   | No file  | `dfb7b9772464`  |
| 1401   | No file  | `dfb7b9772464`  |
| 1396   | No file  | `dfb7b9772464`  |
| 1391   | No file  | `dfb7b9772464`  |
| 1390   | No file  | `dfb7b9772464`  |
| 1386   | No file  | `dfb7b9772464`  |
| 1381   | No file  | `dfb7b9772464`  |
| 1379   | No file  | `dfb7b9772464`  |
| 1372   | No file  | `dfb7b9772464`  |
| 1366   | No file  | `dfb7b9772464`  |
| 1364   | No file  | `dfb7b9772464`  |
| 1363   | No file  | `dfb7b9772464`  |
| 1360   | No file  | `dfb7b9772464`  |
| 1358   | No file  | `dfb7b9772464`  |
| 1355   | No file  | `dfb7b9772464`  |
| 1351   | No file  | `dfb7b9772464`  |
| 1348   | No file  | `dfb7b9772464`  |
| 1346   | No file  | `dfb7b9772464`  |
| 1341   | No file  | `dfb7b9772464`  |
| 1340   | No file  | `dfb7b9772464`  |
| 1338   | No file  | `dfb7b9772464`  |
| 1335   | No file  | `dfb7b9772464`  |
| 1333   | No file  | `dfb7b9772464`  |
| 1329   | No file  | `dfb7b9772464`  |
| 1327   | No file  | `dfb7b9772464`  |
| 1324   | No file  | `dfb7b9772464`  |
| 1321   | No file  | `dfb7b9772464`  |
| 1319   | No file  | `dfb7b9772464`  |
| 1318   | No file  | `dfb7b9772464`  |
| 1316   | No file  | `dfb7b9772464`  |
| 1313   | No file  | `dfb7b9772464`  |
| 1311   | No file  | `dfb7b9772464`  |
| 1309   | No file  | `dfb7b9772464`  |
| 1304   | No file  | `dfb7b9772464`  |
| 1292   | No file  | `dfb7b9772464`  |
| 1286   | No file  | `dfb7b9772464`  |
| 1280   | No file  | `dfb7b9772464`  |
| 1276   | No file  | `dfb7b9772464`  |
| 1267   | No file  | `dfb7b9772464`  |
| 1261   | No file  | `dfb7b9772464`  |
| 1256   | No file  | `dfb7b9772464`  |
| 1250   | No file  | `dfb7b9772464`  |
| 1246   | No file  | `dfb7b9772464`  |
| 1239   | No file  | `dfb7b9772464`  |
| 1230   | No file  | `dfb7b9772464`  |
| 1226   | No file  | `dfb7b9772464`  |
| 1220   | No file  | `dfb7b9772464`  |
| 1217   | No file  | `dfb7b9772464`  |
| 1211   | No file  | `dfb7b9772464`  |
| 1210   | No file  | `dfb7b9772464`  |
| 1208   | No file  | `dfb7b9772464`  |
| 1203   | No file  | `dfb7b9772464`  |
| 1197   | No file  | `dfb7b9772464`  |
| 1194   | No file  | `dfb7b9772464`  |
| 1192   | No file  | `dfb7b9772464`  |
| 1187   | No file  | `dfb7b9772464`  |
| 1183   | No file  | `dfb7b9772464`  |
| 1177   | No file  | `dfb7b9772464`  |
| 1173   | No file  | `dfb7b9772464`  |
| 1167   | No file  | `dfb7b9772464`  |
| 1164   | No file  | `dfb7b9772464`  |
| 1156   | No file  | `dfb7b9772464`  |
| 1149   | No file  | `dfb7b9772464`  |
| 1144   | No file  | `dfb7b9772464`  |
| 1137   | No file  | `dfb7b9772464`  |
| 1132   | No file  | `dfb7b9772464`  |
| 1127   | No file  | `dfb7b9772464`  |
| 1122   | No file  | `dfb7b9772464`  |
| 1118   | No file  | `dfb7b9772464`  |
| 1114   | No file  | `dfb7b9772464`  |
| 1109   | No file  | `dfb7b9772464`  |
| 1102   | No file  | `dfb7b9772464`  |
| 1096   | No file  | `dfb7b9772464`  |
| 1088   | No file  | `dfb7b9772464`  |
| 1081   | No file  | `dfb7b9772464`  |
| 1076   | No file  | `dfb7b9772464`  |
| 1069   | No file  | `dfb7b9772464`  |
| 1064   | No file  | `dfb7b9772464`  |
| 1058   | No file  | `dfb7b9772464`  |
| 1051   | No file  | `dfb7b9772464`  |
| 1044   | No file  | `dfb7b9772464`  |
| 1036   | No file  | `dfb7b9772464`  |
| 1026   | No file  | `dfb7b9772464`  |
| 1016   | No file  | `dfb7b9772464`  |
| 1009   | No file  | `dfb7b9772464`  |
| 1005   | No file  | `dfb7b9772464`  |
| 1000   | No file  | `dfb7b9772464`  |
| 998    | No file  | `dfb7b9772464`  |
| 990    | No file  | `dfb7b9772464`  |
| 979    | No file  | `dfb7b9772464`  |
| 972    | No file  | `dfb7b9772464`  |
| 963    | No file  | `dfb7b9772464`  |
| 955    | No file  | `dfb7b9772464`  |
| 946    | No file  | `dfb7b9772464`  |
| 938    | No file  | `dfb7b9772464`  |
| 927    | No file  | `dfb7b9772464`  |
| 911    | No file  | `dfb7b9772464`  |
| 904    | No file  | `dfb7b9772464`  |
| 899    | No file  | `dfb7b9772464`  |
| 894    | No file  | `dfb7b9772464`  |
| 885    | No file  | `dfb7b9772464`  |
| 879    | No file  | `dfb7b9772464`  |
| 872    | No file  | `dfb7b9772464`  |
| 864    | No file  | `dfb7b9772464`  |
| 855    | No file  | `dfb7b9772464`  |
| 853    | No file  | `dfb7b9772464`  |
| 845    | No file  | `dfb7b9772464`  |
| 837    | No file  | `dfb7b9772464`  |
| 829    | No file  | `dfb7b9772464`  |
| 822    | No file  | `dfb7b9772464`  |
| 814    | No file  | `dfb7b9772464`  |
| 805    | No file  | `dfb7b9772464`  |
| 794    | No file  | `dfb7b9772464`  |
| 787    | No file  | `dfb7b9772464`  |
| 780    | No file  | `dfb7b9772464`  |
| 771    | No file  | `dfb7b9772464`  |
| 760    | No file  | `dfb7b9772464`  |
| 748    | No file  | `dfb7b9772464`  |
| 741    | No file  | `dfb7b9772464`  |
| 736    | No file  | `dfb7b9772464`  |
| 731    | No file  | `dfb7b9772464`  |
| 723    | No file  | `dfb7b9772464`  |
| 711    | No file  | `dfb7b9772464`  |
| 707    | No file  | `dfb7b9772464`  |
| 697    | No file  | `dfb7b9772464`  |
| 689    | No file  | `dfb7b9772464`  |
| 683    | No file  | `dfb7b9772464`  |
| 678    | No file  | `dfb7b9772464`  |
| 670    | No file  | `dfb7b9772464`  |
| 661    | No file  | `dfb7b9772464`  |
| 656    | No file  | `dfb7b9772464`  |
| 652    | No file  | `dfb7b9772464`  |
| 643    | No file  | `dfb7b9772464`  |
| 637    | No file  | `dfb7b9772464`  |
| 630    | No file  | `dfb7b9772464`  |
| 627    | No file  | `dfb7b9772464`  |
| 621    | No file  | `dfb7b9772464`  |
| 617    | No file  | `dfb7b9772464`  |
| 615    | No file  | `dfb7b9772464`  |
| 606    | No file  | `dfb7b9772464`  |
| 599    | No file  | `dfb7b9772464`  |
| 592    | No file  | `dfb7b9772464`  |
| 586    | No file  | `dfb7b9772464`  |
| 577    | No file  | `dfb7b9772464`  |
| 569    | No file  | `dfb7b9772464`  |
| 561    | No file  | `dfb7b9772464`  |
| 554    | No file  | `dfb7b9772464`  |
| 542    | No file  | `dfb7b9772464`  |
| 532    | No file  | `dfb7b9772464`  |
| 531    | No file  | `dfb7b9772464`  |
| 526    | No file  | `dfb7b9772464`  |
| 521    | No file  | `dfb7b9772464`  |
| 517    | No file  | `dfb7b9772464`  |
| 510    | No file  | `dfb7b9772464`  |
| 508    | No file  | `dfb7b9772464`  |
| 504    | No file  | `dfb7b9772464`  |
| 497    | No file  | `dfb7b9772464`  |
| 491    | No file  | `dfb7b9772464`  |
| 485    | No file  | `dfb7b9772464`  |
| 478    | No file  | `dfb7b9772464`  |
| 472    | No file  | `dfb7b9772464`  |
| 466    | No file  | `dfb7b9772464`  |
| 457    | No file  | `dfb7b9772464`  |
| 452    | No file  | `dfb7b9772464`  |
| 449    | No file  | `dfb7b9772464`  |
| 435    | No file  | `dfb7b9772464`  |

<!-- versions:end -->

## Companion Files

None. `growthpasspointshopoffset.dbss` is the offset file of this table; the
PAZ Browser reads both with the Layout 1 records, so client 3473 shows an
empty table and client 1784 its 15 records.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type | Field | Notes                                 |
| ------- | ---- | ----- | ------------------------------------- |
| `+0x00` | u32  | count | Number of records; `0` on client 3473 |

### `growthpasspointshopoffset.dbss`

| Offset  | Type | Field | Notes                                       |
| ------- | ---- | ----- | ------------------------------------------- |
| `+0x00` | u32  | count | Equals the `growthpasspointshop.dbss` count |

## Layout 1

On client 1784 the table holds 15 records, each with an index row in
`growthpasspointshopoffset.dbss`.

### File Layout

| Offset  | Type                     | Field   | Notes                 |
| ------- | ------------------------ | ------- | --------------------- |
| `+0x00` | u32                      | count   | `15` on client 1784   |
| `+0x04` | Point Shop Record[count] | records | See Point Shop Record |

### Point Shop Record (28 bytes)

| Offset  | Type | Field      | Notes                                                    |
| ------- | ---- | ---------- | -------------------------------------------------------- |
| `+0x00` | u32  | key        | Record key, `15` down to `1`; equals the index row key   |
| `+0x04` | u32  | key_dup    | Repeats `key` on every record                            |
| `+0x08` | u32  | item_key   | The item (LOC type 0). `750367` on every record (client 1784) |
| `+0x0C` | u32  | item_count | `2` on every record (client 1784) |
| `+0x10` | u32  | unknown_10 | `0` on every record of clients 1717 to 3412, see Open Questions |
| `+0x14` | u32  | item_price | `1` to `100`. `10` on 10 of the 15 records (client 1784) |
| `+0x18` | u32  | family_purchase_count_limit | Purchases per family: `1`, `2`, `5` or `10` (client 1784) |

### `growthpasspointshopoffset.dbss`

| Offset  | Type             | Field | Notes                                       |
| ------- | ---------------- | ----- | ------------------------------------------- |
| `+0x00` | u32              | count | Equals the `growthpasspointshop.dbss` count |
| `+0x04` | Index Row[count] | rows  | See Index Row                               |

### Index Row (12 bytes)

| Offset  | Type | Field  | Notes                                                    |
| ------- | ---- | ------ | -------------------------------------------------------- |
| `+0x00` | u32  | key    | The record's `key`                                       |
| `+0x04` | u32  | offset | Start of the record in the main file plus 4, after `key` |
| `+0x08` | u32  | size   | Record length minus the 4-byte `key`                     |

## Field Names

The names come from the `GrowthPass_PointShop` sheet of the version 1784
server datasheets, whose 15 rows are the records of the client 1784 file:

| Field                         | Column                     | Same value (client 1784) |
| ----------------------------- | -------------------------- | ------------------------ |
| `item_key`, `item_count`      | `Item`                     | 15 of 15                 |
| `item_price`                  | `ItemPrice`                | 15 of 15                 |
| `family_purchase_count_limit` | `FamilyPurchaseCountLimit` | 15 of 15                 |

The `Item` cell is `Item(750367,0,2)` on every row. Clients 1717 to 1725 hold
other items: 18408 with a count of `10`, and 6399 and 56221 with a count of
`1`, which puts the count before `unknown_10`.

## Open Questions

### Current Record Layout

Client 3473 ships no records, so whether a filled table would still read
as the client 1784 Point Shop Record is unknown. The handler reads
a filled table as Layout 1 and raises an error when the bytes do not fit it.

### What `unknown_10` Holds

`unknown_10` is `0` on every record of clients 1717 to 3412. The middle number
of `Item(750367,0,2)` is `0` too, and in that position other sheets write the
enchant level. A record with another value would confirm it.
