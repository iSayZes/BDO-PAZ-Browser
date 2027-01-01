# `regioninfo_linkandcheckvalid2.bss` Format

## Purpose

Lists, per world region, the town regions a character can be sent to from it by PC delivery (Field Names). It has one record for every [`regioninfo.bss`](regioninfo_bss.md) region, and each list is the same list that `regioninfo.bss` stores as `pc_delivery_region_keys`, so this file is a stand-alone copy of those link lists. 58 regions (all of them `MainTown` or `MinorTown`) have a list; the other 1536 have none.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                                | Bytes  | Records                  | Row bytes               |
| ------ | ------------- | ----------------------------------- | ------ | ------------------------ | ----------------------- |
| 1      | 805 and later | `regioninfo_linkandcheckvalid2.bss` | 19,574 | 1,595 Region Link Record | 10 to 98, 12 on average |

| Layout | File                                | Known             | Unknown    |
| ------ | ----------------------------------- | ----------------- | ---------- |
| 1      | `regioninfo_linkandcheckvalid2.bss` | 19,574 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `0c30b02f2247`  |
| 3561   | Layout 1             | `0c30b02f2247`  |
| 3537   | Layout 1             | `0c30b02f2247`  |
| 3483   | Layout 1             | `0c30b02f2247`  |
| 3482   | Layout 1             | `0c30b02f2247`  |
| 3474   | Layout 1             | `0c30b02f2247`  |
| 3473   | Layout 1             | `0c30b02f2247`  |
| 3464   | Layout 1             | `0c30b02f2247`  |
| 3458   | Layout 1             | `0c30b02f2247`  |
| 3454   | Layout 1             | `0c30b02f2247`  |
| 3444   | Layout 1             | `0c30b02f2247`  |
| 3435   | Layout 1             | `0c30b02f2247`  |
| 3426   | Layout 1             | `0c30b02f2247`  |
| 3418   | Layout 1             | `0c30b02f2247`  |
| 3412   | Layout 1             | `0c30b02f2247`  |
| 3402   | Layout 1             | `0c30b02f2247`  |
| 3396   | Layout 1             | `0c30b02f2247`  |
| 3387   | Layout 1             | `0c30b02f2247`  |
| 3381   | Layout 1             | `0c30b02f2247`  |
| 3373   | Layout 1             | `0c30b02f2247`  |
| 3364   | No file              | `0c30b02f2247`  |
| 3356   | Layout 1             | `0c30b02f2247`  |
| 3349   | Layout 1             | `0c30b02f2247`  |
| 3342   | Layout 1             | `0c30b02f2247`  |
| 3335   | Layout 1             | `0c30b02f2247`  |
| 3326   | Layout 1             | `0c30b02f2247`  |
| 3321   | Layout 1             | `0c30b02f2247`  |
| 3314   | Layout 1             | `0c30b02f2247`  |
| 3303   | Layout 1             | `0c30b02f2247`  |
| 3302   | Layout 1             | `0c30b02f2247`  |
| 3293   | Layout 1             | `0c30b02f2247`  |
| 3283   | Layout 1             | `0c30b02f2247`  |
| 3275   | Layout 1             | `0c30b02f2247`  |
| 3267   | Layout 1             | `0c30b02f2247`  |
| 3258   | Layout 1             | `0c30b02f2247`  |
| 3251   | Layout 1             | `0c30b02f2247`  |
| 3242   | Layout 1             | `0c30b02f2247`  |
| 3235   | Layout 1             | `0c30b02f2247`  |
| 3229   | Layout 1             | `0c30b02f2247`  |
| 3212   | Layout 1             | `0c30b02f2247`  |
| 3203   | Layout 1             | `0c30b02f2247`  |
| 3193   | Layout 1             | `0c30b02f2247`  |
| 3186   | Layout 1             | `0c30b02f2247`  |
| 3177   | Layout 1             | `0c30b02f2247`  |
| 3169   | Layout 1             | `0c30b02f2247`  |
| 3158   | Layout 1             | `0c30b02f2247`  |
| 3151   | Layout 1             | `0c30b02f2247`  |
| 3144   | Layout 1             | `0c30b02f2247`  |
| 3133   | Layout 1             | `0c30b02f2247`  |
| 3125   | Layout 1             | `0c30b02f2247`  |
| 3118   | Layout 1             | `0c30b02f2247`  |
| 3111   | Layout 1             | `0c30b02f2247`  |
| 3103   | Layout 1             | `0c30b02f2247`  |
| 3095   | Layout 1             | `0c30b02f2247`  |
| 3086   | Layout 1             | `0c30b02f2247`  |
| 3072   | Layout 1             | `0c30b02f2247`  |
| 3062   | Layout 1             | `0c30b02f2247`  |
| 3052   | Layout 1             | `0c30b02f2247`  |
| 3045   | Layout 1             | `0c30b02f2247`  |
| 3037   | Layout 1             | `0c30b02f2247`  |
| 3030   | Layout 1             | `0c30b02f2247`  |
| 3021   | Layout 1             | `0c30b02f2247`  |
| 3012   | Layout 1             | `0c30b02f2247`  |
| 3002   | Layout 1             | `0c30b02f2247`  |
| 2995   | Layout 1             | `0c30b02f2247`  |
| 2987   | Layout 1             | `0c30b02f2247`  |
| 2978   | Layout 1             | `0c30b02f2247`  |
| 2970   | Layout 1             | `0c30b02f2247`  |
| 2959   | Layout 1             | `0c30b02f2247`  |
| 2951   | Layout 1             | `0c30b02f2247`  |
| 2942   | Layout 1             | `0c30b02f2247`  |
| 2935   | Layout 1             | `0c30b02f2247`  |
| 2932   | Layout 1             | `0c30b02f2247`  |
| 2923   | Layout 1             | `0c30b02f2247`  |
| 2919   | Layout 1             | `0c30b02f2247`  |
| 2907   | Layout 1             | `0c30b02f2247`  |
| 2900   | Layout 1             | `0c30b02f2247`  |
| 2891   | Layout 1             | `0c30b02f2247`  |
| 2882   | Layout 1             | `0c30b02f2247`  |
| 2872   | Layout 1             | `0c30b02f2247`  |
| 2863   | Layout 1             | `0c30b02f2247`  |
| 2855   | Layout 1             | `0c30b02f2247`  |
| 2849   | Layout 1             | `0c30b02f2247`  |
| 2844   | Layout 1             | `0c30b02f2247`  |
| 2834   | Layout 1             | `0c30b02f2247`  |
| 2825   | Layout 1             | `0c30b02f2247`  |
| 2819   | Layout 1             | `0c30b02f2247`  |
| 2811   | Layout 1             | `0c30b02f2247`  |
| 2803   | Layout 1             | `0c30b02f2247`  |
| 2794   | Layout 1             | `0c30b02f2247`  |
| 2783   | Layout 1             | `0c30b02f2247`  |
| 2774   | Layout 1             | `0c30b02f2247`  |
| 2765   | Layout 1             | `0c30b02f2247`  |
| 2756   | Layout 1             | `0c30b02f2247`  |
| 2750   | Layout 1             | `0c30b02f2247`  |
| 2743   | Layout 1             | `0c30b02f2247`  |
| 2736   | Layout 1             | `0c30b02f2247`  |
| 2726   | Layout 1             | `0c30b02f2247`  |
| 2717   | Layout 1             | `0c30b02f2247`  |
| 2709   | Layout 1             | `0c30b02f2247`  |
| 2703   | Layout 1             | `0c30b02f2247`  |
| 2695   | Layout 1             | `0c30b02f2247`  |
| 2684   | Layout 1             | `0c30b02f2247`  |
| 2672   | Layout 1             | `0c30b02f2247`  |
| 2665   | Layout 1             | `0c30b02f2247`  |
| 2657   | Layout 1             | `0c30b02f2247`  |
| 2649   | Layout 1             | `0c30b02f2247`  |
| 2644   | Layout 1             | `0c30b02f2247`  |
| 2637   | Layout 1             | `0c30b02f2247`  |
| 2629   | Layout 1             | `0c30b02f2247`  |
| 2619   | Layout 1             | `0c30b02f2247`  |
| 2612   | Layout 1             | `0c30b02f2247`  |
| 2606   | Layout 1             | `0c30b02f2247`  |
| 2602   | Layout 1             | `0c30b02f2247`  |
| 2601   | Layout 1             | `0c30b02f2247`  |
| 2592   | Layout 1             | `0c30b02f2247`  |
| 2583   | Layout 1             | `0c30b02f2247`  |
| 2575   | Layout 1             | `0c30b02f2247`  |
| 2567   | Layout 1             | `0c30b02f2247`  |
| 2560   | Layout 1             | `0c30b02f2247`  |
| 2553   | Layout 1             | `0c30b02f2247`  |
| 2545   | Layout 1             | `0c30b02f2247`  |
| 2538   | Layout 1             | `0c30b02f2247`  |
| 2529   | Layout 1             | `0c30b02f2247`  |
| 2519   | Layout 1             | `0c30b02f2247`  |
| 2513   | Layout 1             | `0c30b02f2247`  |
| 2510   | Layout 1             | `0c30b02f2247`  |
| 2507   | Layout 1             | `0c30b02f2247`  |
| 2503   | Layout 1             | `0c30b02f2247`  |
| 2498   | Layout 1             | `0c30b02f2247`  |
| 2492   | Layout 1             | `0c30b02f2247`  |
| 2487   | Layout 1             | `0c30b02f2247`  |
| 2480   | Layout 1             | `0c30b02f2247`  |
| 2474   | Layout 1             | `0c30b02f2247`  |
| 2468   | Layout 1             | `0c30b02f2247`  |
| 2460   | Layout 1             | `0c30b02f2247`  |
| 2453   | Layout 1             | `0c30b02f2247`  |
| 2444   | Layout 1             | `0c30b02f2247`  |
| 2438   | Layout 1             | `0c30b02f2247`  |
| 2434   | Layout 1             | `0c30b02f2247`  |
| 2429   | Layout 1             | `0c30b02f2247`  |
| 2421   | Layout 1             | `0c30b02f2247`  |
| 2414   | Layout 1             | `0c30b02f2247`  |
| 2407   | Layout 1             | `0c30b02f2247`  |
| 2401   | Layout 1             | `0c30b02f2247`  |
| 2397   | Layout 1             | `0c30b02f2247`  |
| 2393   | Layout 1             | `0c30b02f2247`  |
| 2384   | Layout 1             | `0c30b02f2247`  |
| 2378   | Layout 1             | `0c30b02f2247`  |
| 2372   | Layout 1             | `0c30b02f2247`  |
| 2358   | Layout 1             | `0c30b02f2247`  |
| 2352   | Layout 1             | `0c30b02f2247`  |
| 2347   | Layout 1             | `0c30b02f2247`  |
| 2343   | Layout 1             | `0c30b02f2247`  |
| 2335   | Layout 1             | `0c30b02f2247`  |
| 2327   | Layout 1             | `0c30b02f2247`  |
| 2324   | Layout 1             | `0c30b02f2247`  |
| 2319   | Layout 1             | `0c30b02f2247`  |
| 2313   | Layout 1             | `0c30b02f2247`  |
| 2308   | Layout 1             | `0c30b02f2247`  |
| 2302   | Layout 1             | `0c30b02f2247`  |
| 2295   | Layout 1             | `0c30b02f2247`  |
| 2290   | Layout 1             | `0c30b02f2247`  |
| 2284   | Layout 1             | `0c30b02f2247`  |
| 2276   | Layout 1             | `0c30b02f2247`  |
| 2269   | Layout 1             | `0c30b02f2247`  |
| 2259   | Layout 1             | `0c30b02f2247`  |
| 2250   | Layout 1             | `0c30b02f2247`  |
| 2243   | Layout 1             | `0c30b02f2247`  |
| 2235   | Layout 1             | `0c30b02f2247`  |
| 2229   | Layout 1             | `0c30b02f2247`  |
| 2224   | Layout 1             | `0c30b02f2247`  |
| 2218   | Layout 1             | `0c30b02f2247`  |
| 2215   | Layout 1             | `0c30b02f2247`  |
| 2207   | Layout 1             | `0c30b02f2247`  |
| 2203   | Layout 1             | `0c30b02f2247`  |
| 2196   | Layout 1             | `0c30b02f2247`  |
| 2192   | Layout 1             | `0c30b02f2247`  |
| 2189   | Layout 1             | `0c30b02f2247`  |
| 2183   | Layout 1             | `0c30b02f2247`  |
| 2179   | Layout 1             | `0c30b02f2247`  |
| 2171   | Layout 1             | `0c30b02f2247`  |
| 2163   | Layout 1             | `0c30b02f2247`  |
| 2156   | Layout 1             | `0c30b02f2247`  |
| 2151   | Layout 1             | `0c30b02f2247`  |
| 2147   | Layout 1             | `0c30b02f2247`  |
| 2142   | Layout 1             | `0c30b02f2247`  |
| 2138   | Layout 1             | `0c30b02f2247`  |
| 2134   | Layout 1             | `0c30b02f2247`  |
| 2130   | Layout 1             | `0c30b02f2247`  |
| 2122   | Layout 1             | `0c30b02f2247`  |
| 2107   | Layout 1             | `0c30b02f2247`  |
| 2098   | Layout 1             | `0c30b02f2247`  |
| 2089   | Layout 1             | `0c30b02f2247`  |
| 2081   | Layout 1             | `0c30b02f2247`  |
| 2073   | Layout 1             | `0c30b02f2247`  |
| 2067   | Layout 1             | `0c30b02f2247`  |
| 2063   | Layout 1             | `0c30b02f2247`  |
| 2059   | Layout 1             | `0c30b02f2247`  |
| 2052   | Layout 1             | `0c30b02f2247`  |
| 2044   | Layout 1             | `0c30b02f2247`  |
| 2039   | Layout 1             | `0c30b02f2247`  |
| 2032   | Layout 1             | `0c30b02f2247`  |
| 2025   | Layout 1             | `0c30b02f2247`  |
| 2011   | Layout 1             | `0c30b02f2247`  |
| 2005   | Layout 1             | `0c30b02f2247`  |
| 2000   | Layout 1             | `0c30b02f2247`  |
| 1996   | Layout 1             | `0c30b02f2247`  |
| 1991   | Layout 1             | `0c30b02f2247`  |
| 1985   | Layout 1             | `0c30b02f2247`  |
| 1980   | Layout 1             | `0c30b02f2247`  |
| 1969   | Layout 1             | `0c30b02f2247`  |
| 1964   | Layout 1             | `0c30b02f2247`  |
| 1958   | Layout 1             | `0c30b02f2247`  |
| 1950   | Layout 1             | `0c30b02f2247`  |
| 1945   | Layout 1             | `0c30b02f2247`  |
| 1937   | Layout 1             | `0c30b02f2247`  |
| 1933   | Layout 1             | `0c30b02f2247`  |
| 1927   | Layout 1             | `0c30b02f2247`  |
| 1921   | Layout 1             | `0c30b02f2247`  |
| 1914   | Layout 1             | `0c30b02f2247`  |
| 1908   | Layout 1             | `0c30b02f2247`  |
| 1897   | Layout 1             | `0c30b02f2247`  |
| 1892   | Layout 1             | `0c30b02f2247`  |
| 1886   | Layout 1             | `0c30b02f2247`  |
| 1881   | Layout 1             | `0c30b02f2247`  |
| 1871   | Layout 1             | `0c30b02f2247`  |
| 1866   | Layout 1             | `0c30b02f2247`  |
| 1862   | Layout 1             | `0c30b02f2247`  |
| 1854   | Layout 1             | `0c30b02f2247`  |
| 1846   | Layout 1             | `0c30b02f2247`  |
| 1838   | Layout 1             | `0c30b02f2247`  |
| 1832   | Layout 1             | `0c30b02f2247`  |
| 1826   | Layout 1             | `0c30b02f2247`  |
| 1822   | Layout 1             | `0c30b02f2247`  |
| 1818   | Layout 1             | `0c30b02f2247`  |
| 1804   | Layout 1             | `0c30b02f2247`  |
| 1794   | Layout 1             | `0c30b02f2247`  |
| 1790   | Layout 1             | `0c30b02f2247`  |
| 1784   | Layout 1             | `0c30b02f2247`  |
| 1774   | Layout 1             | `0c30b02f2247`  |
| 1771   | Layout 1             | `0c30b02f2247`  |
| 1762   | Layout 1             | `0c30b02f2247`  |
| 1759   | Layout 1             | `0c30b02f2247`  |
| 1754   | Layout 1             | `0c30b02f2247`  |
| 1749   | Layout 1             | `0c30b02f2247`  |
| 1743   | Layout 1             | `0c30b02f2247`  |
| 1737   | Layout 1             | `0c30b02f2247`  |
| 1731   | Layout 1             | `0c30b02f2247`  |
| 1725   | Layout 1             | `0c30b02f2247`  |
| 1717   | Layout 1             | `0c30b02f2247`  |
| 1710   | Layout 1             | `0c30b02f2247`  |
| 1704   | Layout 1             | `0c30b02f2247`  |
| 1698   | Layout 1             | `0c30b02f2247`  |
| 1690   | Layout 1             | `0c30b02f2247`  |
| 1685   | Layout 1             | `0c30b02f2247`  |
| 1680   | Layout 1             | `0c30b02f2247`  |
| 1674   | Layout 1             | `0c30b02f2247`  |
| 1668   | Layout 1             | `0c30b02f2247`  |
| 1659   | Layout 1             | `0c30b02f2247`  |
| 1649   | Layout 1             | `0c30b02f2247`  |
| 1642   | Layout 1             | `0c30b02f2247`  |
| 1636   | Layout 1             | `0c30b02f2247`  |
| 1628   | Layout 1             | `0c30b02f2247`  |
| 1622   | Layout 1             | `0c30b02f2247`  |
| 1614   | Layout 1             | `0c30b02f2247`  |
| 1608   | Layout 1             | `0c30b02f2247`  |
| 1602   | Layout 1             | `0c30b02f2247`  |
| 1598   | Layout 1             | `0c30b02f2247`  |
| 1594   | Layout 1             | `0c30b02f2247`  |
| 1590   | Layout 1             | `0c30b02f2247`  |
| 1587   | Layout 1             | `0c30b02f2247`  |
| 1584   | Layout 1             | `0c30b02f2247`  |
| 1579   | Layout 1             | `0c30b02f2247`  |
| 1572   | Layout 1             | `0c30b02f2247`  |
| 1565   | Layout 1             | `0c30b02f2247`  |
| 1559   | Layout 1             | `0c30b02f2247`  |
| 1554   | Layout 1             | `0c30b02f2247`  |
| 1547   | Layout 1             | `0c30b02f2247`  |
| 1537   | Layout 1             | `0c30b02f2247`  |
| 1529   | Layout 1             | `0c30b02f2247`  |
| 1524   | Layout 1             | `0c30b02f2247`  |
| 1519   | Layout 1             | `0c30b02f2247`  |
| 1509   | Layout 1             | `0c30b02f2247`  |
| 1506   | Layout 1             | `0c30b02f2247`  |
| 1504   | Layout 1             | `0c30b02f2247`  |
| 1500   | Layout 1             | `0c30b02f2247`  |
| 1493   | Layout 1             | `0c30b02f2247`  |
| 1489   | Layout 1             | `0c30b02f2247`  |
| 1485   | Layout 1             | `0c30b02f2247`  |
| 1481   | Layout 1             | `0c30b02f2247`  |
| 1474   | Layout 1             | `0c30b02f2247`  |
| 1466   | Layout 1             | `0c30b02f2247`  |
| 1462   | Layout 1             | `0c30b02f2247`  |
| 1459   | Layout 1             | `0c30b02f2247`  |
| 1453   | Layout 1             | `0c30b02f2247`  |
| 1450   | Layout 1             | `0c30b02f2247`  |
| 1445   | Layout 1             | `0c30b02f2247`  |
| 1439   | Layout 1             | `0c30b02f2247`  |
| 1433   | Layout 1             | `0c30b02f2247`  |
| 1430   | Layout 1             | `0c30b02f2247`  |
| 1426   | Layout 1             | `0c30b02f2247`  |
| 1421   | Layout 1             | `0c30b02f2247`  |
| 1417   | Layout 1             | `0c30b02f2247`  |
| 1416   | Layout 1             | `0c30b02f2247`  |
| 1409   | Layout 1             | `0c30b02f2247`  |
| 1405   | Layout 1             | `0c30b02f2247`  |
| 1401   | Layout 1             | `0c30b02f2247`  |
| 1396   | Layout 1             | `0c30b02f2247`  |
| 1391   | Layout 1             | `0c30b02f2247`  |
| 1390   | Layout 1             | `0c30b02f2247`  |
| 1386   | Layout 1             | `0c30b02f2247`  |
| 1381   | Layout 1             | `0c30b02f2247`  |
| 1379   | Layout 1             | `0c30b02f2247`  |
| 1372   | Layout 1             | `0c30b02f2247`  |
| 1366   | Layout 1             | `0c30b02f2247`  |
| 1364   | Layout 1             | `0c30b02f2247`  |
| 1363   | Layout 1             | `0c30b02f2247`  |
| 1360   | Layout 1             | `0c30b02f2247`  |
| 1358   | Layout 1             | `0c30b02f2247`  |
| 1355   | Layout 1             | `0c30b02f2247`  |
| 1351   | Layout 1             | `0c30b02f2247`  |
| 1348   | Layout 1             | `0c30b02f2247`  |
| 1346   | Layout 1             | `0c30b02f2247`  |
| 1341   | Layout 1             | `0c30b02f2247`  |
| 1340   | Layout 1             | `0c30b02f2247`  |
| 1338   | Layout 1             | `0c30b02f2247`  |
| 1335   | Layout 1             | `0c30b02f2247`  |
| 1333   | Layout 1             | `0c30b02f2247`  |
| 1329   | Layout 1             | `0c30b02f2247`  |
| 1327   | Layout 1             | `0c30b02f2247`  |
| 1324   | Layout 1             | `0c30b02f2247`  |
| 1321   | Layout 1             | `0c30b02f2247`  |
| 1319   | Layout 1             | `0c30b02f2247`  |
| 1318   | Layout 1             | `0c30b02f2247`  |
| 1316   | Layout 1             | `0c30b02f2247`  |
| 1313   | Layout 1             | `0c30b02f2247`  |
| 1311   | Layout 1             | `0c30b02f2247`  |
| 1309   | Layout 1             | `0c30b02f2247`  |
| 1304   | Layout 1             | `0c30b02f2247`  |
| 1292   | Layout 1             | `0c30b02f2247`  |
| 1286   | Layout 1             | `0c30b02f2247`  |
| 1280   | Layout 1             | `0c30b02f2247`  |
| 1276   | Layout 1             | `0c30b02f2247`  |
| 1267   | Layout 1             | `0c30b02f2247`  |
| 1261   | Layout 1             | `0c30b02f2247`  |
| 1256   | Layout 1             | `0c30b02f2247`  |
| 1250   | Layout 1             | `0c30b02f2247`  |
| 1246   | Layout 1             | `0c30b02f2247`  |
| 1239   | Layout 1             | `0c30b02f2247`  |
| 1230   | Layout 1             | `0c30b02f2247`  |
| 1226   | Layout 1             | `0c30b02f2247`  |
| 1220   | Layout 1             | `0c30b02f2247`  |
| 1217   | Layout 1             | `0c30b02f2247`  |
| 1211   | Layout 1             | `0c30b02f2247`  |
| 1210   | Layout 1             | `0c30b02f2247`  |
| 1208   | Layout 1             | `0c30b02f2247`  |
| 1203   | Layout 1             | `0c30b02f2247`  |
| 1197   | Layout 1             | `0c30b02f2247`  |
| 1194   | Layout 1             | `0c30b02f2247`  |
| 1192   | Layout 1             | `0c30b02f2247`  |
| 1187   | Layout 1             | `0c30b02f2247`  |
| 1183   | Layout 1             | `0c30b02f2247`  |
| 1177   | Layout 1             | `0c30b02f2247`  |
| 1173   | Layout 1             | `0c30b02f2247`  |
| 1167   | Layout 1             | `0c30b02f2247`  |
| 1164   | Layout 1             | `0c30b02f2247`  |
| 1156   | Layout 1             | `0c30b02f2247`  |
| 1149   | Layout 1             | `0c30b02f2247`  |
| 1144   | Layout 1             | `0c30b02f2247`  |
| 1137   | Layout 1             | `0c30b02f2247`  |
| 1132   | Layout 1             | `0c30b02f2247`  |
| 1127   | Layout 1             | `0c30b02f2247`  |
| 1122   | Layout 1             | `0c30b02f2247`  |
| 1118   | Layout 1             | `0c30b02f2247`  |
| 1114   | Layout 1             | `0c30b02f2247`  |
| 1109   | Layout 1             | `0c30b02f2247`  |
| 1102   | Layout 1             | `0c30b02f2247`  |
| 1096   | Layout 1             | `0c30b02f2247`  |
| 1088   | Layout 1             | `0c30b02f2247`  |
| 1081   | Layout 1             | `0c30b02f2247`  |
| 1076   | Layout 1             | `0c30b02f2247`  |
| 1069   | Layout 1             | `0c30b02f2247`  |
| 1064   | Layout 1             | `0c30b02f2247`  |
| 1058   | Layout 1             | `0c30b02f2247`  |
| 1051   | Layout 1             | `0c30b02f2247`  |
| 1044   | Layout 1             | `0c30b02f2247`  |
| 1036   | Layout 1             | `0c30b02f2247`  |
| 1026   | Layout 1             | `0c30b02f2247`  |
| 1016   | Layout 1             | `0c30b02f2247`  |
| 1009   | Layout 1             | `0c30b02f2247`  |
| 1005   | Layout 1             | `0c30b02f2247`  |
| 1000   | Layout 1             | `0c30b02f2247`  |
| 998    | Layout 1             | `0c30b02f2247`  |
| 990    | Layout 1             | `0c30b02f2247`  |
| 979    | Layout 1             | `0c30b02f2247`  |
| 972    | Layout 1             | `0c30b02f2247`  |
| 963    | Layout 1             | `0c30b02f2247`  |
| 955    | Layout 1             | `0c30b02f2247`  |
| 946    | Layout 1             | `0c30b02f2247`  |
| 938    | Layout 1             | `0c30b02f2247`  |
| 927    | Layout 1             | `0c30b02f2247`  |
| 911    | Layout 1             | `0c30b02f2247`  |
| 904    | Layout 1             | `0c30b02f2247`  |
| 899    | Layout 1             | `0c30b02f2247`  |
| 894    | Layout 1             | `0c30b02f2247`  |
| 885    | Layout 1             | `0c30b02f2247`  |
| 879    | Layout 1             | `0c30b02f2247`  |
| 872    | Layout 1             | `0c30b02f2247`  |
| 864    | Layout 1             | `0c30b02f2247`  |
| 855    | Layout 1             | `0c30b02f2247`  |
| 853    | Layout 1             | `0c30b02f2247`  |
| 845    | Layout 1             | `0c30b02f2247`  |
| 837    | Layout 1             | `0c30b02f2247`  |
| 829    | Layout 1             | `0c30b02f2247`  |
| 822    | Layout 1             | `0c30b02f2247`  |
| 814    | Layout 1             | `0c30b02f2247`  |
| 805    | Layout 1             | `0c30b02f2247`  |
| 794    | No documented layout | `0c30b02f2247`  |
| 787    | No documented layout | `0c30b02f2247`  |
| 780    | No documented layout | `0c30b02f2247`  |
| 771    | No documented layout | `0c30b02f2247`  |
| 760    | No documented layout | `0c30b02f2247`  |
| 748    | No documented layout | `0c30b02f2247`  |
| 741    | No documented layout | `0c30b02f2247`  |
| 736    | No documented layout | `0c30b02f2247`  |
| 731    | No documented layout | `0c30b02f2247`  |
| 723    | No documented layout | `0c30b02f2247`  |
| 711    | No documented layout | `0c30b02f2247`  |
| 707    | No documented layout | `0c30b02f2247`  |
| 697    | No documented layout | `0c30b02f2247`  |
| 689    | No documented layout | `0c30b02f2247`  |
| 683    | No documented layout | `0c30b02f2247`  |
| 678    | No documented layout | `0c30b02f2247`  |
| 670    | No documented layout | `0c30b02f2247`  |
| 661    | No documented layout | `0c30b02f2247`  |
| 656    | No documented layout | `0c30b02f2247`  |
| 652    | No documented layout | `0c30b02f2247`  |
| 643    | No documented layout | `0c30b02f2247`  |
| 637    | No documented layout | `0c30b02f2247`  |
| 630    | No documented layout | `0c30b02f2247`  |
| 627    | No documented layout | `0c30b02f2247`  |
| 621    | No documented layout | `0c30b02f2247`  |
| 617    | No documented layout | `0c30b02f2247`  |
| 615    | No documented layout | `0c30b02f2247`  |
| 606    | No documented layout | `0c30b02f2247`  |
| 599    | No documented layout | `0c30b02f2247`  |
| 592    | No documented layout | `0c30b02f2247`  |
| 586    | No documented layout | `0c30b02f2247`  |
| 577    | No documented layout | `0c30b02f2247`  |
| 569    | No documented layout | `0c30b02f2247`  |
| 561    | No documented layout | `0c30b02f2247`  |
| 554    | No documented layout | `0c30b02f2247`  |
| 542    | No documented layout | `0c30b02f2247`  |
| 532    | No documented layout | `0c30b02f2247`  |
| 531    | No documented layout | `0c30b02f2247`  |
| 526    | No documented layout | `0c30b02f2247`  |
| 521    | No documented layout | `0c30b02f2247`  |
| 517    | No documented layout | `0c30b02f2247`  |
| 510    | No documented layout | `0c30b02f2247`  |
| 508    | No documented layout | `0c30b02f2247`  |
| 504    | No documented layout | `0c30b02f2247`  |
| 497    | No documented layout | `0c30b02f2247`  |
| 491    | No documented layout | `0c30b02f2247`  |
| 485    | No documented layout | `0c30b02f2247`  |
| 478    | No documented layout | `0c30b02f2247`  |
| 472    | No documented layout | `0c30b02f2247`  |
| 466    | No documented layout | `0c30b02f2247`  |
| 457    | No file              | `0c30b02f2247`  |
| 452    | No file              | `0c30b02f2247`  |
| 449    | No file              | `0c30b02f2247`  |
| 435    | No file              | `0c30b02f2247`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                  |
| --------------------- | -------- | ----------------------------------------------------- |
| `languagedata_en.loc` | Optional | Region names (LOC type 17, `str_id1 = region_key`)    |

All multi-byte values are little-endian unless noted otherwise.

## Layout 1

### File Layout

| Offset              | Type                             | Field              | Notes |
| ------------------- | -------------------------------- | ------------------ | ----- |
| `+0x00`             | char[4]                          | magic              | `PABR` (ASCII) |
| `+0x04`             | u32                              | record_count       | Observed `1594`, the same as `regioninfo.bss` |
| `+0x08`             | Region Link Record[record_count] | records            | Variable records packed back-to-back with no alignment |
| `records+0x00`      | String Table                     | string_table       | Shared `pabr_strings` layout; always empty here (`u32 count = 0`) |
| `string_table+0x00` | u32                              | string_table_start | Absolute file offset of `string_table.count`; the record walk ends exactly there |
| `string_table+0x04` | u32                              | zero               | Observed `0` |

### Region Link Record (variable: 10 bytes + links)

A record is `10 + 2 * link_count` bytes.

| Offset  | Type                | Field              | Notes |
| ------- | ------------------- | ------------------ | ----- |
| `+0x00` | u16                 | region_key         | `regioninfo.bss` region key; unique, and the key set equals that file's |
| `+0x02` | u64                 | link_count         | Number of keys that follow, `0` on 1536 records |
| `+0x0A` | u16[link_count]     | pc_delivery_region_keys | Region keys, in the same order as `regioninfo.bss` `pc_delivery_region_keys` for this region |

The records are not sorted by key. The file starts with regions 513, 1025, 1 (all `1 mod 512`), then 514, 1026, 2 and so on, which looks like a hash map written out in iteration order. The handler keeps file order.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                       |
| ------- | ------------------ | ------------ | --------------------------- |
| `+0x00` | u32                | string_count | `0`; the table is always empty |
| `+0x04` | pstr[string_count] | strings      | None                        |

## Field Names

The 2016 client with debug symbols holds the list in `gc::RegionInfo` at
`+0x278` as `pa_vector<KeyType<u16>> _pcDeliveryRegionKeyList`. The decompiled
version 1784 server code builds the same member in its `RegionInfo`
link-and-check step, which opens `regionInfo_linkAndCheckValid2`: for every pair
of regions with a flag set (region byte `+0x2d`, not yet tied to a sheet column)
it searches a path over the waypoints, rejects a path through flagged waypoints,
and pushes the other region's key into this region's list, the region itself
included. The only reader of the list in that code is the PC delivery request
(`gm::TrReservePcDeliveryReqTroc`), which looks up the destination region in the
current region's list and refuses a request whose destination is missing; on
success it calls the function that holds `gm::PlayerActor::reservePcDelivery`.
So the list is the set of regions a character can be sent to from this region.
No sheet column feeds it.

The decompiled version 1784 game code holds the routine that writes this file.
It writes the region key as 2 bytes, the size of the list as 8 bytes and then
the keys, which makes `link_count` a u64. Earlier versions of this doc read its
high half as `unknown_06`.

On client 1784 the 42 lists all hold their own region but are not all
mutual, since the path search runs once per ordered pair; on client 3474
the 58 lists are mutual. 5 of the 42 regions with a list on 1784 have the
same list on 3474; most grew (35 to 41 keys).

## Notes

- **The lists form groups.** Every list holds its own region, and the links are mutual: when A lists B, B lists A. There are 12 distinct lists in client 3458. 27 regions share Velia's 41-key list (the mainland towns from Velia to Muzgar and Velandir, plus town sub-regions such as Ossuary, Velia Beach and the three Calpheon trade zones); the seven Land of the Morning Light towns share one list; Valencia City and Ancado Inner Harbor list each other; Lema Island, Iliya Island, Arehaza and Oquilla's Eye list only themselves.
- **The groups overlap rather than partition.** Shakatu lists 18 towns (Glish, Eilton, Altinova ... Angavu Outpost) but not Velia, while Glish and Eilton list both Velia and Shakatu. Hakinza Sanctuary and Aal's Revelation list nine towns from Altinova to Angavu Outpost, and Angavu Outpost lists only Shakatu, Hakinza Sanctuary, Aal's Revelation and itself.
- The record walk was checked against client 3458: all 1594 records end exactly at `string_table_start`, and every list equals `regioninfo.bss` `pc_delivery_region_keys`, which [`regioninfo_bss.md`](regioninfo_bss.md) describes. The handler tests assert that equality, the mutual links and the self entry, so a patch that breaks any of them shows up.
- The file name says "link and check valid" and ends in `2`; no `regioninfo_linkandcheckvalid.bss` without the suffix exists in client 3458.

- **The lists form rings around Edania.** Grouping the 58 regions by their list gives the 12 lists (client 3458), in nine rows here since the four one-region lists only hold their own region; each list is shared by every region that owns it:

  | Size | Owned by | Compared with Velia's list |
  | ---- | -------- | -------------------------- |
  | 44   | Altinova, Asparkan, Sand Grain Bazaar, Muzgar, Velandir | adds Shakatu, Hakinza Sanctuary, Aal's Revelation |
  | 42   | Glish, Eilton, Tarif, Duvencrune, Ahib Conflict Zone, Marcha Outpost, O'draxxia, Salanar Pond, Delmira Plantation | adds Shakatu |
  | 41   | Velia, Heidel, Calpheon City, Olvia, Keplan, Port Epheria, Grána, Old Wisdom Tree and 19 more | the mainland from Velia to Muzgar, without Shakatu, Valencia City or the Edania towns |
  | 18   | Shakatu | the Mediah, Drieghan and Ulukita towns plus Hakinza Sanctuary, Aal's Revelation, Angavu Outpost |
  | 9    | Hakinza Sanctuary, Aal's Revelation | Altinova, Asparkan, Shakatu, Sand Grain Bazaar, Muzgar, Velandir and the three Edania towns |
  | 7    | the Land of the Morning Light towns | each other |
  | 4    | Angavu Outpost | Shakatu, Hakinza Sanctuary, Aal's Revelation, itself |
  | 2    | Valencia City, Ancado Inner Harbor | each other |
  | 1    | Lema Island, Iliya Island, Arehaza, Oquilla's Eye | itself |

  The deeper a town sits toward Edania, the smaller its list: Angavu Outpost reaches only Shakatu and the Edania towns, the Mediah and Ulukita towns reach both the mainland and Edania, and Velia's group reaches the mainland only. Valencia City, the islands and the Land of the Morning Light stand apart.
