# `cashproductcachedata.bss` Format

## Purpose

A fixed-size digest of every Pearl Shop product: per product its price type
and price, its three category paths, offer group, display order, the first
item it grants, the class mask and the purchase condition. The client reads
it next to [`cashproduct.dbss`](../dbss/cashproduct_dbss.md), whose blocks
hold the names, descriptions and icons. On client 1784 it holds one row for
each of the 11,517 products of `cashproduct.dbss`. The live client ships the
file with no rows.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes     | Records                            | Row bytes |
| ------ | -------------- | -------------------------- | --------- | ---------------------------------- | --------- |
| 2      | 2352 and later | `cashproductcachedata.bss` | 20        | 1 String Table                     | 4         |
| 1      | 1602 to 1945   | `cashproductcachedata.bss` | 1,648,656 | 37,737 Coupon Category, 12,579 Row | 10        |

| Layout | File                       | Known             | Unknown           |
| ------ | -------------------------- | ----------------- | ----------------- |
| 2      | `cashproductcachedata.bss` | 20 B (100.0%)     | 0 B (0.0%)        |
| 1      | `cashproductcachedata.bss` | 944,232 B (57.3%) | 704,424 B (42.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `5c0eccbec2df`  |
| 3537   | Layout 2             | `5c0eccbec2df`  |
| 3483   | Layout 2             | `5c0eccbec2df`  |
| 3482   | Layout 2             | `5c0eccbec2df`  |
| 3474   | Layout 2             | `5c0eccbec2df`  |
| 3473   | Layout 2             | `5c0eccbec2df`  |
| 3464   | Layout 2             | `5c0eccbec2df`  |
| 3458   | Layout 2             | `5c0eccbec2df`  |
| 3454   | Layout 2             | `5c0eccbec2df`  |
| 3444   | Layout 2             | `5c0eccbec2df`  |
| 3435   | Layout 2             | `5c0eccbec2df`  |
| 3426   | Layout 2             | `5c0eccbec2df`  |
| 3418   | Layout 2             | `5c0eccbec2df`  |
| 3412   | Layout 2             | `5c0eccbec2df`  |
| 3402   | Layout 2             | `5c0eccbec2df`  |
| 3396   | Layout 2             | `5c0eccbec2df`  |
| 3387   | Layout 2             | `5c0eccbec2df`  |
| 3381   | Layout 2             | `5c0eccbec2df`  |
| 3373   | Layout 2             | `5c0eccbec2df`  |
| 3364   | Layout 2             | `5c0eccbec2df`  |
| 3356   | Layout 2             | `5c0eccbec2df`  |
| 3349   | Layout 2             | `5c0eccbec2df`  |
| 3342   | Layout 2             | `5c0eccbec2df`  |
| 3335   | Layout 2             | `5c0eccbec2df`  |
| 3326   | Layout 2             | `5c0eccbec2df`  |
| 3321   | Layout 2             | `5c0eccbec2df`  |
| 3314   | Layout 2             | `5c0eccbec2df`  |
| 3303   | Layout 2             | `5c0eccbec2df`  |
| 3302   | Layout 2             | `5c0eccbec2df`  |
| 3293   | Layout 2             | `5c0eccbec2df`  |
| 3283   | Layout 2             | `5c0eccbec2df`  |
| 3275   | Layout 2             | `5c0eccbec2df`  |
| 3267   | Layout 2             | `5c0eccbec2df`  |
| 3258   | Layout 2             | `5c0eccbec2df`  |
| 3251   | Layout 2             | `5c0eccbec2df`  |
| 3242   | Layout 2             | `5c0eccbec2df`  |
| 3235   | Layout 2             | `5c0eccbec2df`  |
| 3229   | Layout 2             | `5c0eccbec2df`  |
| 3212   | Layout 2             | `5c0eccbec2df`  |
| 3203   | Layout 2             | `5c0eccbec2df`  |
| 3193   | Layout 2             | `5c0eccbec2df`  |
| 3186   | Layout 2             | `5c0eccbec2df`  |
| 3177   | Layout 2             | `5c0eccbec2df`  |
| 3169   | Layout 2             | `5c0eccbec2df`  |
| 3158   | Layout 2             | `5c0eccbec2df`  |
| 3151   | Layout 2             | `5c0eccbec2df`  |
| 3144   | Layout 2             | `5c0eccbec2df`  |
| 3133   | Layout 2             | `5c0eccbec2df`  |
| 3125   | Layout 2             | `5c0eccbec2df`  |
| 3118   | Layout 2             | `5c0eccbec2df`  |
| 3111   | Layout 2             | `5c0eccbec2df`  |
| 3103   | Layout 2             | `5c0eccbec2df`  |
| 3095   | Layout 2             | `5c0eccbec2df`  |
| 3086   | Layout 2             | `5c0eccbec2df`  |
| 3072   | Layout 2             | `5c0eccbec2df`  |
| 3062   | Layout 2             | `5c0eccbec2df`  |
| 3052   | Layout 2             | `5c0eccbec2df`  |
| 3045   | Layout 2             | `5c0eccbec2df`  |
| 3037   | Layout 2             | `5c0eccbec2df`  |
| 3030   | Layout 2             | `5c0eccbec2df`  |
| 3021   | Layout 2             | `5c0eccbec2df`  |
| 3012   | Layout 2             | `5c0eccbec2df`  |
| 3002   | Layout 2             | `5c0eccbec2df`  |
| 2995   | Layout 2             | `5c0eccbec2df`  |
| 2987   | Layout 2             | `5c0eccbec2df`  |
| 2978   | Layout 2             | `5c0eccbec2df`  |
| 2970   | Layout 2             | `5c0eccbec2df`  |
| 2959   | Layout 2             | `5c0eccbec2df`  |
| 2951   | Layout 2             | `5c0eccbec2df`  |
| 2942   | Layout 2             | `5c0eccbec2df`  |
| 2935   | Layout 2             | `5c0eccbec2df`  |
| 2932   | Layout 2             | `5c0eccbec2df`  |
| 2923   | Layout 2             | `5c0eccbec2df`  |
| 2919   | Layout 2             | `5c0eccbec2df`  |
| 2907   | Layout 2             | `5c0eccbec2df`  |
| 2900   | Layout 2             | `5c0eccbec2df`  |
| 2891   | Layout 2             | `5c0eccbec2df`  |
| 2882   | Layout 2             | `5c0eccbec2df`  |
| 2872   | Layout 2             | `5c0eccbec2df`  |
| 2863   | Layout 2             | `5c0eccbec2df`  |
| 2855   | Layout 2             | `5c0eccbec2df`  |
| 2849   | Layout 2             | `5c0eccbec2df`  |
| 2844   | Layout 2             | `5c0eccbec2df`  |
| 2834   | Layout 2             | `5c0eccbec2df`  |
| 2825   | Layout 2             | `5c0eccbec2df`  |
| 2819   | Layout 2             | `5c0eccbec2df`  |
| 2811   | Layout 2             | `5c0eccbec2df`  |
| 2803   | Layout 2             | `5c0eccbec2df`  |
| 2794   | Layout 2             | `5c0eccbec2df`  |
| 2783   | Layout 2             | `5c0eccbec2df`  |
| 2774   | Layout 2             | `5c0eccbec2df`  |
| 2765   | Layout 2             | `5c0eccbec2df`  |
| 2756   | Layout 2             | `5c0eccbec2df`  |
| 2750   | Layout 2             | `5c0eccbec2df`  |
| 2743   | Layout 2             | `5c0eccbec2df`  |
| 2736   | Layout 2             | `5c0eccbec2df`  |
| 2726   | Layout 2             | `5c0eccbec2df`  |
| 2717   | Layout 2             | `5c0eccbec2df`  |
| 2709   | Layout 2             | `5c0eccbec2df`  |
| 2703   | Layout 2             | `5c0eccbec2df`  |
| 2695   | Layout 2             | `5c0eccbec2df`  |
| 2684   | Layout 2             | `5c0eccbec2df`  |
| 2672   | Layout 2             | `5c0eccbec2df`  |
| 2665   | Layout 2             | `5c0eccbec2df`  |
| 2657   | Layout 2             | `5c0eccbec2df`  |
| 2649   | Layout 2             | `5c0eccbec2df`  |
| 2644   | Layout 2             | `5c0eccbec2df`  |
| 2637   | Layout 2             | `5c0eccbec2df`  |
| 2629   | Layout 2             | `5c0eccbec2df`  |
| 2619   | Layout 2             | `5c0eccbec2df`  |
| 2612   | Layout 2             | `5c0eccbec2df`  |
| 2606   | Layout 2             | `5c0eccbec2df`  |
| 2602   | Layout 2             | `5c0eccbec2df`  |
| 2601   | Layout 2             | `5c0eccbec2df`  |
| 2592   | Layout 2             | `5c0eccbec2df`  |
| 2583   | Layout 2             | `5c0eccbec2df`  |
| 2575   | Layout 2             | `5c0eccbec2df`  |
| 2567   | Layout 2             | `5c0eccbec2df`  |
| 2560   | Layout 2             | `5c0eccbec2df`  |
| 2553   | Layout 2             | `5c0eccbec2df`  |
| 2545   | Layout 2             | `5c0eccbec2df`  |
| 2538   | Layout 2             | `5c0eccbec2df`  |
| 2529   | Layout 2             | `5c0eccbec2df`  |
| 2519   | Layout 2             | `5c0eccbec2df`  |
| 2513   | Layout 2             | `5c0eccbec2df`  |
| 2510   | Layout 2             | `5c0eccbec2df`  |
| 2507   | Layout 2             | `5c0eccbec2df`  |
| 2503   | Layout 2             | `5c0eccbec2df`  |
| 2498   | Layout 2             | `5c0eccbec2df`  |
| 2492   | Layout 2             | `5c0eccbec2df`  |
| 2487   | Layout 2             | `5c0eccbec2df`  |
| 2480   | Layout 2             | `5c0eccbec2df`  |
| 2474   | Layout 2             | `5c0eccbec2df`  |
| 2468   | Layout 2             | `5c0eccbec2df`  |
| 2460   | Layout 2             | `5c0eccbec2df`  |
| 2453   | Layout 2             | `5c0eccbec2df`  |
| 2444   | Layout 2             | `5c0eccbec2df`  |
| 2438   | Layout 2             | `5c0eccbec2df`  |
| 2434   | Layout 2             | `5c0eccbec2df`  |
| 2429   | Layout 2             | `5c0eccbec2df`  |
| 2421   | Layout 2             | `5c0eccbec2df`  |
| 2414   | Layout 2             | `5c0eccbec2df`  |
| 2407   | Layout 2             | `5c0eccbec2df`  |
| 2401   | Layout 2             | `5c0eccbec2df`  |
| 2397   | Layout 2             | `5c0eccbec2df`  |
| 2393   | Layout 2             | `5c0eccbec2df`  |
| 2384   | Layout 2             | `5c0eccbec2df`  |
| 2378   | Layout 2             | `5c0eccbec2df`  |
| 2372   | Layout 2             | `5c0eccbec2df`  |
| 2358   | Layout 2             | `5c0eccbec2df`  |
| 2352   | Layout 2             | `5c0eccbec2df`  |
| 2347   | No documented layout | `5c0eccbec2df`  |
| 2343   | No documented layout | `5c0eccbec2df`  |
| 2335   | No documented layout | `5c0eccbec2df`  |
| 2327   | No documented layout | `5c0eccbec2df`  |
| 2324   | No documented layout | `5c0eccbec2df`  |
| 2319   | No documented layout | `5c0eccbec2df`  |
| 2313   | No documented layout | `5c0eccbec2df`  |
| 2308   | No documented layout | `5c0eccbec2df`  |
| 2302   | No documented layout | `5c0eccbec2df`  |
| 2295   | No documented layout | `5c0eccbec2df`  |
| 2290   | No documented layout | `5c0eccbec2df`  |
| 2284   | No documented layout | `5c0eccbec2df`  |
| 2276   | No documented layout | `5c0eccbec2df`  |
| 2269   | No documented layout | `5c0eccbec2df`  |
| 2259   | No documented layout | `5c0eccbec2df`  |
| 2250   | No documented layout | `5c0eccbec2df`  |
| 2243   | No documented layout | `5c0eccbec2df`  |
| 2235   | No documented layout | `5c0eccbec2df`  |
| 2229   | No documented layout | `5c0eccbec2df`  |
| 2224   | No documented layout | `5c0eccbec2df`  |
| 2218   | No documented layout | `5c0eccbec2df`  |
| 2215   | No documented layout | `5c0eccbec2df`  |
| 2207   | No documented layout | `5c0eccbec2df`  |
| 2203   | No documented layout | `5c0eccbec2df`  |
| 2196   | No documented layout | `5c0eccbec2df`  |
| 2192   | No documented layout | `5c0eccbec2df`  |
| 2189   | No documented layout | `5c0eccbec2df`  |
| 2183   | No documented layout | `5c0eccbec2df`  |
| 2179   | No documented layout | `5c0eccbec2df`  |
| 2171   | No documented layout | `5c0eccbec2df`  |
| 2163   | No documented layout | `5c0eccbec2df`  |
| 2156   | No documented layout | `5c0eccbec2df`  |
| 2151   | No documented layout | `5c0eccbec2df`  |
| 2147   | No documented layout | `5c0eccbec2df`  |
| 2142   | No documented layout | `5c0eccbec2df`  |
| 2138   | No documented layout | `5c0eccbec2df`  |
| 2134   | No documented layout | `5c0eccbec2df`  |
| 2130   | No documented layout | `5c0eccbec2df`  |
| 2122   | No documented layout | `5c0eccbec2df`  |
| 2107   | No documented layout | `5c0eccbec2df`  |
| 2098   | No documented layout | `5c0eccbec2df`  |
| 2089   | No documented layout | `5c0eccbec2df`  |
| 2081   | No documented layout | `5c0eccbec2df`  |
| 2073   | No documented layout | `5c0eccbec2df`  |
| 2067   | No documented layout | `5c0eccbec2df`  |
| 2063   | No documented layout | `5c0eccbec2df`  |
| 2059   | No documented layout | `5c0eccbec2df`  |
| 2052   | No documented layout | `5c0eccbec2df`  |
| 2044   | No documented layout | `5c0eccbec2df`  |
| 2039   | No documented layout | `5c0eccbec2df`  |
| 2032   | No documented layout | `5c0eccbec2df`  |
| 2025   | No documented layout | `5c0eccbec2df`  |
| 2011   | No documented layout | `5c0eccbec2df`  |
| 2005   | No documented layout | `5c0eccbec2df`  |
| 2000   | No documented layout | `5c0eccbec2df`  |
| 1996   | No documented layout | `5c0eccbec2df`  |
| 1991   | No documented layout | `5c0eccbec2df`  |
| 1985   | No documented layout | `5c0eccbec2df`  |
| 1980   | No documented layout | `5c0eccbec2df`  |
| 1969   | No documented layout | `5c0eccbec2df`  |
| 1964   | No documented layout | `5c0eccbec2df`  |
| 1958   | No documented layout | `5c0eccbec2df`  |
| 1950   | No documented layout | `5c0eccbec2df`  |
| 1945   | Layout 1             | `5c0eccbec2df`  |
| 1937   | Layout 1             | `5c0eccbec2df`  |
| 1933   | Layout 1             | `5c0eccbec2df`  |
| 1927   | Layout 1             | `5c0eccbec2df`  |
| 1921   | Layout 1             | `5c0eccbec2df`  |
| 1914   | Layout 1             | `5c0eccbec2df`  |
| 1908   | Layout 1             | `5c0eccbec2df`  |
| 1897   | Layout 1             | `5c0eccbec2df`  |
| 1892   | Layout 1             | `5c0eccbec2df`  |
| 1886   | Layout 1             | `5c0eccbec2df`  |
| 1881   | Layout 1             | `5c0eccbec2df`  |
| 1871   | Layout 1             | `5c0eccbec2df`  |
| 1866   | Layout 1             | `5c0eccbec2df`  |
| 1862   | Layout 1             | `5c0eccbec2df`  |
| 1854   | Layout 1             | `5c0eccbec2df`  |
| 1846   | Layout 1             | `5c0eccbec2df`  |
| 1838   | Layout 1             | `5c0eccbec2df`  |
| 1832   | Layout 1             | `5c0eccbec2df`  |
| 1826   | Layout 1             | `5c0eccbec2df`  |
| 1822   | Layout 1             | `5c0eccbec2df`  |
| 1818   | Layout 1             | `5c0eccbec2df`  |
| 1804   | Layout 1             | `5c0eccbec2df`  |
| 1794   | Layout 1             | `5c0eccbec2df`  |
| 1790   | Layout 1             | `5c0eccbec2df`  |
| 1784   | Layout 1             | `5c0eccbec2df`  |
| 1774   | Layout 1             | `5c0eccbec2df`  |
| 1771   | Layout 1             | `5c0eccbec2df`  |
| 1762   | Layout 1             | `5c0eccbec2df`  |
| 1759   | Layout 1             | `5c0eccbec2df`  |
| 1754   | Layout 1             | `5c0eccbec2df`  |
| 1749   | Layout 1             | `5c0eccbec2df`  |
| 1743   | Layout 1             | `5c0eccbec2df`  |
| 1737   | Layout 1             | `5c0eccbec2df`  |
| 1731   | Layout 1             | `5c0eccbec2df`  |
| 1725   | Layout 1             | `5c0eccbec2df`  |
| 1717   | Layout 1             | `5c0eccbec2df`  |
| 1710   | Layout 1             | `5c0eccbec2df`  |
| 1704   | Layout 1             | `5c0eccbec2df`  |
| 1698   | Layout 1             | `5c0eccbec2df`  |
| 1690   | Layout 1             | `5c0eccbec2df`  |
| 1685   | Layout 1             | `5c0eccbec2df`  |
| 1680   | Layout 1             | `5c0eccbec2df`  |
| 1674   | Layout 1             | `5c0eccbec2df`  |
| 1668   | Layout 1             | `5c0eccbec2df`  |
| 1659   | Layout 1             | `5c0eccbec2df`  |
| 1649   | Layout 1             | `5c0eccbec2df`  |
| 1642   | Layout 1             | `5c0eccbec2df`  |
| 1636   | Layout 1             | `5c0eccbec2df`  |
| 1628   | Layout 1             | `5c0eccbec2df`  |
| 1622   | Layout 1             | `5c0eccbec2df`  |
| 1614   | Layout 1             | `5c0eccbec2df`  |
| 1608   | Layout 1             | `5c0eccbec2df`  |
| 1602   | Layout 1             | `5c0eccbec2df`  |
| 1598   | No documented layout | `5c0eccbec2df`  |
| 1594   | No documented layout | `5c0eccbec2df`  |
| 1590   | No documented layout | `5c0eccbec2df`  |
| 1587   | No documented layout | `5c0eccbec2df`  |
| 1584   | No documented layout | `5c0eccbec2df`  |
| 1579   | No documented layout | `5c0eccbec2df`  |
| 1572   | No documented layout | `5c0eccbec2df`  |
| 1565   | No documented layout | `5c0eccbec2df`  |
| 1559   | No documented layout | `5c0eccbec2df`  |
| 1554   | No documented layout | `5c0eccbec2df`  |
| 1547   | No documented layout | `5c0eccbec2df`  |
| 1537   | No documented layout | `5c0eccbec2df`  |
| 1529   | No documented layout | `5c0eccbec2df`  |
| 1524   | No documented layout | `5c0eccbec2df`  |
| 1519   | No documented layout | `5c0eccbec2df`  |
| 1509   | No documented layout | `5c0eccbec2df`  |
| 1506   | No documented layout | `5c0eccbec2df`  |
| 1504   | No documented layout | `5c0eccbec2df`  |
| 1500   | No documented layout | `5c0eccbec2df`  |
| 1493   | No documented layout | `5c0eccbec2df`  |
| 1489   | No documented layout | `5c0eccbec2df`  |
| 1485   | No documented layout | `5c0eccbec2df`  |
| 1481   | No documented layout | `5c0eccbec2df`  |
| 1474   | No documented layout | `5c0eccbec2df`  |
| 1466   | No documented layout | `5c0eccbec2df`  |
| 1462   | No documented layout | `5c0eccbec2df`  |
| 1459   | No documented layout | `5c0eccbec2df`  |
| 1453   | No documented layout | `5c0eccbec2df`  |
| 1450   | No documented layout | `5c0eccbec2df`  |
| 1445   | No documented layout | `5c0eccbec2df`  |
| 1439   | No documented layout | `5c0eccbec2df`  |
| 1433   | No documented layout | `5c0eccbec2df`  |
| 1430   | No documented layout | `5c0eccbec2df`  |
| 1426   | No documented layout | `5c0eccbec2df`  |
| 1421   | No documented layout | `5c0eccbec2df`  |
| 1417   | No documented layout | `5c0eccbec2df`  |
| 1416   | No documented layout | `5c0eccbec2df`  |
| 1409   | No documented layout | `5c0eccbec2df`  |
| 1405   | No documented layout | `5c0eccbec2df`  |
| 1401   | No documented layout | `5c0eccbec2df`  |
| 1396   | No documented layout | `5c0eccbec2df`  |
| 1391   | No documented layout | `5c0eccbec2df`  |
| 1390   | No documented layout | `5c0eccbec2df`  |
| 1386   | No documented layout | `5c0eccbec2df`  |
| 1381   | No documented layout | `5c0eccbec2df`  |
| 1379   | No documented layout | `5c0eccbec2df`  |
| 1372   | No documented layout | `5c0eccbec2df`  |
| 1366   | No documented layout | `5c0eccbec2df`  |
| 1364   | No documented layout | `5c0eccbec2df`  |
| 1363   | No documented layout | `5c0eccbec2df`  |
| 1360   | No documented layout | `5c0eccbec2df`  |
| 1358   | No documented layout | `5c0eccbec2df`  |
| 1355   | No documented layout | `5c0eccbec2df`  |
| 1351   | No documented layout | `5c0eccbec2df`  |
| 1348   | No documented layout | `5c0eccbec2df`  |
| 1346   | No documented layout | `5c0eccbec2df`  |
| 1341   | No documented layout | `5c0eccbec2df`  |
| 1340   | No documented layout | `5c0eccbec2df`  |
| 1338   | No documented layout | `5c0eccbec2df`  |
| 1335   | No documented layout | `5c0eccbec2df`  |
| 1333   | No documented layout | `5c0eccbec2df`  |
| 1329   | No documented layout | `5c0eccbec2df`  |
| 1327   | No documented layout | `5c0eccbec2df`  |
| 1324   | No documented layout | `5c0eccbec2df`  |
| 1321   | No documented layout | `5c0eccbec2df`  |
| 1319   | No documented layout | `5c0eccbec2df`  |
| 1318   | No documented layout | `5c0eccbec2df`  |
| 1316   | No documented layout | `5c0eccbec2df`  |
| 1313   | No documented layout | `5c0eccbec2df`  |
| 1311   | No documented layout | `5c0eccbec2df`  |
| 1309   | No documented layout | `5c0eccbec2df`  |
| 1304   | No documented layout | `5c0eccbec2df`  |
| 1292   | No documented layout | `5c0eccbec2df`  |
| 1286   | No documented layout | `5c0eccbec2df`  |
| 1280   | No file              | `5c0eccbec2df`  |
| 1276   | No file              | `5c0eccbec2df`  |
| 1267   | No file              | `5c0eccbec2df`  |
| 1261   | No file              | `5c0eccbec2df`  |
| 1256   | No file              | `5c0eccbec2df`  |
| 1250   | No file              | `5c0eccbec2df`  |
| 1246   | No file              | `5c0eccbec2df`  |
| 1239   | No file              | `5c0eccbec2df`  |
| 1230   | No file              | `5c0eccbec2df`  |
| 1226   | No file              | `5c0eccbec2df`  |
| 1220   | No file              | `5c0eccbec2df`  |
| 1217   | No file              | `5c0eccbec2df`  |
| 1211   | No file              | `5c0eccbec2df`  |
| 1210   | No file              | `5c0eccbec2df`  |
| 1208   | No file              | `5c0eccbec2df`  |
| 1203   | No file              | `5c0eccbec2df`  |
| 1197   | No file              | `5c0eccbec2df`  |
| 1194   | No file              | `5c0eccbec2df`  |
| 1192   | No file              | `5c0eccbec2df`  |
| 1187   | No file              | `5c0eccbec2df`  |
| 1183   | No file              | `5c0eccbec2df`  |
| 1177   | No file              | `5c0eccbec2df`  |
| 1173   | No file              | `5c0eccbec2df`  |
| 1167   | No file              | `5c0eccbec2df`  |
| 1164   | No file              | `5c0eccbec2df`  |
| 1156   | No file              | `5c0eccbec2df`  |
| 1149   | No file              | `5c0eccbec2df`  |
| 1144   | No file              | `5c0eccbec2df`  |
| 1137   | No file              | `5c0eccbec2df`  |
| 1132   | No file              | `5c0eccbec2df`  |
| 1127   | No file              | `5c0eccbec2df`  |
| 1122   | No file              | `5c0eccbec2df`  |
| 1118   | No file              | `5c0eccbec2df`  |
| 1114   | No file              | `5c0eccbec2df`  |
| 1109   | No file              | `5c0eccbec2df`  |
| 1102   | No file              | `5c0eccbec2df`  |
| 1096   | No file              | `5c0eccbec2df`  |
| 1088   | No file              | `5c0eccbec2df`  |
| 1081   | No file              | `5c0eccbec2df`  |
| 1076   | No file              | `5c0eccbec2df`  |
| 1069   | No file              | `5c0eccbec2df`  |
| 1064   | No file              | `5c0eccbec2df`  |
| 1058   | No file              | `5c0eccbec2df`  |
| 1051   | No file              | `5c0eccbec2df`  |
| 1044   | No file              | `5c0eccbec2df`  |
| 1036   | No file              | `5c0eccbec2df`  |
| 1026   | No file              | `5c0eccbec2df`  |
| 1016   | No file              | `5c0eccbec2df`  |
| 1009   | No file              | `5c0eccbec2df`  |
| 1005   | No file              | `5c0eccbec2df`  |
| 1000   | No file              | `5c0eccbec2df`  |
| 998    | No file              | `5c0eccbec2df`  |
| 990    | No file              | `5c0eccbec2df`  |
| 979    | No file              | `5c0eccbec2df`  |
| 972    | No file              | `5c0eccbec2df`  |
| 963    | No file              | `5c0eccbec2df`  |
| 955    | No file              | `5c0eccbec2df`  |
| 946    | No file              | `5c0eccbec2df`  |
| 938    | No file              | `5c0eccbec2df`  |
| 927    | No file              | `5c0eccbec2df`  |
| 911    | No file              | `5c0eccbec2df`  |
| 904    | No file              | `5c0eccbec2df`  |
| 899    | No file              | `5c0eccbec2df`  |
| 894    | No file              | `5c0eccbec2df`  |
| 885    | No file              | `5c0eccbec2df`  |
| 879    | No file              | `5c0eccbec2df`  |
| 872    | No file              | `5c0eccbec2df`  |
| 864    | No file              | `5c0eccbec2df`  |
| 855    | No file              | `5c0eccbec2df`  |
| 853    | No file              | `5c0eccbec2df`  |
| 845    | No file              | `5c0eccbec2df`  |
| 837    | No file              | `5c0eccbec2df`  |
| 829    | No file              | `5c0eccbec2df`  |
| 822    | No file              | `5c0eccbec2df`  |
| 814    | No file              | `5c0eccbec2df`  |
| 805    | No file              | `5c0eccbec2df`  |
| 794    | No file              | `5c0eccbec2df`  |
| 787    | No file              | `5c0eccbec2df`  |
| 780    | No file              | `5c0eccbec2df`  |
| 771    | No file              | `5c0eccbec2df`  |
| 760    | No file              | `5c0eccbec2df`  |
| 748    | No file              | `5c0eccbec2df`  |
| 741    | No file              | `5c0eccbec2df`  |
| 736    | No file              | `5c0eccbec2df`  |
| 731    | No file              | `5c0eccbec2df`  |
| 723    | No file              | `5c0eccbec2df`  |
| 711    | No file              | `5c0eccbec2df`  |
| 707    | No file              | `5c0eccbec2df`  |
| 697    | No file              | `5c0eccbec2df`  |
| 689    | No file              | `5c0eccbec2df`  |
| 683    | No file              | `5c0eccbec2df`  |
| 678    | No file              | `5c0eccbec2df`  |
| 670    | No file              | `5c0eccbec2df`  |
| 661    | No file              | `5c0eccbec2df`  |
| 656    | No file              | `5c0eccbec2df`  |
| 652    | No file              | `5c0eccbec2df`  |
| 643    | No file              | `5c0eccbec2df`  |
| 637    | No file              | `5c0eccbec2df`  |
| 630    | No file              | `5c0eccbec2df`  |
| 627    | No file              | `5c0eccbec2df`  |
| 621    | No file              | `5c0eccbec2df`  |
| 617    | No file              | `5c0eccbec2df`  |
| 615    | No file              | `5c0eccbec2df`  |
| 606    | No file              | `5c0eccbec2df`  |
| 599    | No file              | `5c0eccbec2df`  |
| 592    | No file              | `5c0eccbec2df`  |
| 586    | No file              | `5c0eccbec2df`  |
| 577    | No file              | `5c0eccbec2df`  |
| 569    | No file              | `5c0eccbec2df`  |
| 561    | No file              | `5c0eccbec2df`  |
| 554    | No file              | `5c0eccbec2df`  |
| 542    | No file              | `5c0eccbec2df`  |
| 532    | No file              | `5c0eccbec2df`  |
| 531    | No file              | `5c0eccbec2df`  |
| 526    | No file              | `5c0eccbec2df`  |
| 521    | No file              | `5c0eccbec2df`  |
| 517    | No file              | `5c0eccbec2df`  |
| 510    | No file              | `5c0eccbec2df`  |
| 508    | No file              | `5c0eccbec2df`  |
| 504    | No file              | `5c0eccbec2df`  |
| 497    | No file              | `5c0eccbec2df`  |
| 491    | No file              | `5c0eccbec2df`  |
| 485    | No file              | `5c0eccbec2df`  |
| 478    | No file              | `5c0eccbec2df`  |
| 472    | No file              | `5c0eccbec2df`  |
| 466    | No file              | `5c0eccbec2df`  |
| 457    | No file              | `5c0eccbec2df`  |
| 452    | No file              | `5c0eccbec2df`  |
| 449    | No file              | `5c0eccbec2df`  |
| 435    | No file              | `5c0eccbec2df`  |

<!-- versions:end -->

## Companion Files

| File                             | Required | Role                                                                     |
| -------------------------------- | -------- | ------------------------------------------------------------------------ |
| `languagedata_en.loc`            | Optional | Product names (LOC type 50), category names (type 51), item names (type 0) |

All multi-byte values are little-endian.

## Layout 2

The live client ships the table with no rows: the PABR header, a count of
`0`, an empty string table and the trailer, the 20 bytes of the
[empty tables](empty_bss.md).

### File Layout

| Offset              | Type         | Field        | Notes                                            |
| ------------------- | ------------ | ------------ | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                     |
| `+0x04`             | u32          | count        | Number of rows. `0`                              |
| `+0x08`             | String Table | string_table | See String Table                                 |
| `string_table+0x00` | u32          | table_start  | Offset of the string table. `0x08`               |
| `string_table+0x04` | u32          | zero         | Always `0`                                       |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                           |
| ------- | ------------------ | ------------ | --------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings. `0` on the live client                       |
| `+0x04` | pstr[string_count] | strings      | The purchase conditions `buy_condition_index` points at, UTF-8 |

## Layout 1

The older clients fill the table: `count` rows of 131 bytes sit between
the count and the string table (11,517 rows on client 1784). The String
Table is the same as in Layout 2.

### File Layout

| Offset              | Type         | Field        | Notes                                         |
| ------------------- | ------------ | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32          | count        | Number of rows                                |
| `+0x08`             | Row[count]   | rows         | See Row                                       |
| `rows+0x00`         | String Table | string_table | See String Table                              |
| `string_table+0x00` | u32          | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32          | zero         | Always `0`                                    |

### Row (131 bytes)

The map key, then the client's product record in read order (see Field
Names). Value counts are from client 1784.

| Offset  | Type             | Field                | Notes                                                                                                   |
| ------- | ---------------- | -------------------- | ------------------------------------------------------------------------------------------------------- |
| `+0x00` | u32              | product_no           | Map key: the [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) product ID |
| `+0x04` | u32              | product_no_dup       | The record's own product number. Equals `product_no` in every row                                       |
| `+0x08` | u64              | unknown_08           | `0` in every row                                                                                        |
| `+0x10` | i64              | unknown_10           | `-2` in every row                                                                                       |
| `+0x18` | i64              | unknown_18           | `-2` in every row                                                                                       |
| `+0x20` | i64              | unknown_20           | `-2` in every row                                                                                       |
| `+0x28` | i64              | unknown_28           | `-2` in every row                                                                                       |
| `+0x30` | u8               | is_mall_display      | `1` on 7,856 rows, `0` on 3,661                                                                         |
| `+0x31` | u8               | price_type           | See Price Types                                                                                         |
| `+0x32` | u64              | price                | Price in the `price_type` currency, `1` to `100000000`                                                 |
| `+0x3A` | u8               | unknown_3a           | `0` in every row                                                                                        |
| `+0x3B` | u8[7]            | unknown_3b           | `0` in every row                                                                                        |
| `+0x42` | u8               | policy_able          | `1` on 11,468 rows, `0` on 49                                                                           |
| `+0x43` | u8               | unknown_43           | `0` on 5,972 rows, `1` on 5,545                                                                         |
| `+0x44` | Coupon Category  | coupon_category      | The product's category path                                                                             |
| `+0x4E` | Coupon Category  | coupon_category_sub1 | A second category path. `main` `-1` (none) on 11,290 rows                                               |
| `+0x58` | Coupon Category  | coupon_category_sub2 | A third category path. `main` `-1` (none) on 5,815 rows                                                 |
| `+0x62` | u8               | unknown_62           | `coupon_category_sub2` `middle` where that is not `-1`, else `0`, in every row                          |
| `+0x63` | u32              | offer_group          | The `offer_group` of [`cashproduct_grouplist.bss`](cashproduct_grouplist_bss.md). `0` (none) on 4,606 rows |
| `+0x67` | u32              | display_order        | Sort position in the shop list                                                                          |
| `+0x6B` | u16              | display_filter       | `0` to `16`, and `16681` on product 82217                                                               |
| `+0x6D` | u32              | product_item_count   | How many items the product grants, `0` to `10`                                                          |
| `+0x71` | u32              | product_item_key0    | The first item the product grants (LOC type 0). `0` on the 345 rows with `product_item_count` `0`        |
| `+0x75` | u8               | is_random_box        | `1` on 192 rows                                                                                         |
| `+0x76` | u8               | adult                | `1` on 10,846 rows, `0` on 671                                                                          |
| `+0x77` | u64              | class_mask           | Bit `n` is class type `n`. The upper half repeats bit 31 (577 rows have it). `0` on 3,704 rows           |
| `+0x7F` | u32              | buy_condition_index  | Index into `strings`: the purchase condition. String `0` is empty, the value on 11,426 rows             |

### Coupon Category (10 bytes)

A category path of [`cashproductcategory.dbss`](../dbss/cashproductcategory_dbss.md):
`(main, middle, small)` names one of its categories, `-1` ends the path.

| Offset  | Type | Field      | Notes                                                                                   |
| ------- | ---- | ---------- | --------------------------------------------------------------------------------------- |
| `+0x00` | i16  | main       | Main category key. `-1` for no path                                                     |
| `+0x02` | i16  | middle     | Middle category key, or `-1`                                                            |
| `+0x04` | i16  | small      | Small category key, or `-1`                                                             |
| `+0x06` | i16  | tiny       | `-1` on 11,401 rows of `coupon_category`, and in every row of the two others            |
| `+0x08` | u8   | unknown_08 | `0` in every row                                                                        |
| `+0x09` | u8   | unknown_09 | One value per path in every row: `0x00`, `0x5C` and `0x01` (client 1784), see Notes     |

## Price Types

`price_type` against the `PriceType` text of the client 1784 sheet (see
Field Names), the same four values as `price_type` of
[`cashproductcategory.dbss`](../dbss/cashproductcategory_dbss.md#price-types):

| Value | Sheet `PriceType` | Rows (client 1784) |
| ----- | ----------------- | ------------------ |
| 0     | `Silver`          | 136                |
| 1     | `Cash`            | 37                 |
| 2     | `Pearl`           | 10,974             |
| 3     | `Mileage`         | 370                |

## Purchase Conditions

The string table of client 1784 holds 12 strings, the empty one first. The
others are condition calls, such as `checkUserType(2)`,
`getlevel()>55;`, `!checkSteamUser()` and `getPearlUsedMonthly()>4999`. 91
rows point at one of them.

## Field Names

The client 1784 exe reads the file in
`gc::CashProductStaticStatusManager::readFromBinarybyDynamic` (VA
`0x140fe5600`, named by its own log text "cashproductCacheData Failed"),
after `cashproductoffset.dbss`: the u32 row count, then per row the u32
map key and a 0xC0-byte product record that VA `0x140fd0730` fills.
VA `0x141130dc0` reads the record's head first: a u32, a u64, four u64, two
u8, a u64, a u8, a loop of seven u8 and a u8 (`+0x04` to `+0x42` of the
row). `0x140fd0730` goes on with a u8, three 10-byte blocks (a u64 and a u16
each), a u8, two u32, a u16, two u32, two u8, a u64 and a string
(`BinaryStreamReadWString`: a u32 index into the PABR string table). The
record's default (set before each row) is `-2` in the four u64 at `+0x10`
to `+0x28`, the value every row stores.

The `CashProduct_Table` sheet of a private server's `DataSheets.bexcel` on
client 1784 holds 11,836 products, every key of the client 1784 file among
them. Sheet rows against the client 1784 file:

| Field                | Column                                                        | Same value (client 1784) |
| -------------------- | ------------------------------------------------------------- | ------------------------ |
| product_no           | `ProductNo`                                                   | 11,517 of 11,517         |
| is_mall_display      | `IsMallDisplay`                                               | 10,798 of 11,517         |
| price_type           | `PriceType`                                                   | 11,517 of 11,517         |
| price                | `Price`                                                       | 11,517 of 11,517         |
| policy_able          | `PolicyAble`                                                  | 11,517 of 11,517         |
| coupon_category      | `CouponCategory_Main`, `_Middle`, `_Small`, `_Tiny`           | 11,517 of 11,517         |
| coupon_category_sub1 | `CouponCategory_Sub1_Main`, `_Sub1_Middle`                    | 11,517 of 11,517         |
| coupon_category_sub2 | `CouponCategory_Sub2_Main`, `_Sub2_Middle`                    | 11,517 of 11,517         |
| offer_group          | `OfferGroup`                                                  | 11,517 of 11,517         |
| display_order        | `DisplayOrder`                                                | 11,515 of 11,517         |
| display_filter       | `DisplayFilter`                                               | 11,517 of 11,517         |
| product_item_count   | the filled `ProductItemKey0` to `ProductItemKey9`             | 11,517 of 11,517         |
| product_item_key0    | `ProductItemKey0`                                             | 11,517 of 11,517         |
| is_random_box        | `IsRandomBox`                                                 | 11,517 of 11,517         |
| adult                | `Adult`                                                       | 11,517 of 11,517         |
| class_mask           | the columns `0` to `31`, bit `n` set where column `n` is `1`  | 11,517 of 11,517         |
| buy_condition_index  | `BuyCondition`                                                | 11,517 of 11,517         |

An empty sheet cell matches `-1` in the category fields. `DisplayFilter` is
`82217` on product 82217, which the u16 holds as `16681`. The private
server's own compiled `cashproductcachedata.bss` (11,835 rows) matches
`IsMallDisplay` and `DisplayOrder` on every row: it differs from the client
1784 file in `is_mall_display` on exactly the 719 rows the sheet misses and
in `display_order` on the 2 (products 22067 and 22068), so those are the
private server's edits. Every row with a `DisplayClassType` (7,812) has that
class type's bit set in `class_mask`.

The sheet's other columns (names, descriptions, the icon, the other nine
items and their counts, the sale and discount periods, `PurchaseCountLimit`,
`ResetType`, `SalesdayOfWeek`) match no field. The four `-2` fields sit where
the read order and the sheet order put `SalesStartPeriod`, `SalesEndPeriod`,
`DiscountStartPeriod` and `DiscountEndPeriod`, but a constant gives no match.

## Notes

- Every `product_no` of client 1784 is a `cashproduct.dbss` product key
  there, and the two files hold the same 11,517 products.
- Every `(main, middle, small)` path of the three Coupon Category fields
  (17,446 paths with a `main`) is a category of `cashproductcategory.dbss`
  on client 1784.
- Each of the 939 offer groups of `cashproduct_grouplist.bss` on client
  1784 is the `offer_group` of at least one row.
- `unknown_09` is the only field that differs on all 11,517 rows between
  the client 1784 file and the private server's compiled file of the same
  build: `0x00`, `0x5C` and `0x01` in the three paths of the client 1784
  file, `0x50`, `0x00` and `0x00` in the private server's. It looks like
  the writer's uninitialized padding, but no struct confirms it.
- Clients 1286 to 1598 and 1950 to 2347 hold rows too, which neither
  layout reads: 130-byte rows on client 1485, 132-byte rows on clients 2000
  and 2347.
- The handler (`_bss/cashproductcachedata/`) shows one row per product: the
  product number and name, the category path, the price, the display order,
  the offer group, the first item, the classes and the purchase condition.

## Open Questions

### The Constant Fields

`unknown_08`, `unknown_3a` and `unknown_3b` are `0`, and `unknown_10` to
`unknown_28` are `-2`, in every row of client 1784. The four `-2` fields are
the record's defaults. Whether a client that sets a sale or discount period
writes it there is unknown.

### Unknown 43

`unknown_43` is `0` on 5,972 rows and `1` on 5,545, and matches no column of
the client 1784 sheet. The private server's compiled file differs from the
client 1784 file on 336 rows here.

### Unknown 62

`unknown_62` repeats `coupon_category_sub2.middle` (`0` for none) in every
row. Whether it is a copy the writer makes or a sheet column with the same
values is unknown.

### Older and Newer Row Sizes

Client 1485 stores 130-byte rows and clients 2000 and 2347 132-byte rows.
Which fields those clients add or drop is not worked out.
