# `siegeterritorypoint.bss` Format

## Purpose

The siege policy points of each territory. Every client ships it empty: both
lists have the count `0` and every other field is `0`. Client 2474 and later
do not ship it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records        | Row bytes |
| ------ | -------------- | ------------------------- | ----- | -------------- | --------- |
| 2      | 1584 and later | `siegeterritorypoint.bss` | 52    | 1 String Table | 4         |
| 1      | 1579           | `siegeterritorypoint.bss` | 20    | 1 String Table | 4         |

| Layout | File                      | Known         | Unknown    |
| ------ | ------------------------- | ------------- | ---------- |
| 2      | `siegeterritorypoint.bss` | 48 B (92.3%)  | 4 B (7.7%) |
| 1      | `siegeterritorypoint.bss` | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `c9fa3d2bbe6b`  |
| 3561   | No file  | `c9fa3d2bbe6b`  |
| 3537   | No file  | `c9fa3d2bbe6b`  |
| 3483   | No file  | `c9fa3d2bbe6b`  |
| 3482   | No file  | `c9fa3d2bbe6b`  |
| 3474   | No file  | `c9fa3d2bbe6b`  |
| 3473   | No file  | `c9fa3d2bbe6b`  |
| 3464   | No file  | `c9fa3d2bbe6b`  |
| 3458   | No file  | `c9fa3d2bbe6b`  |
| 3454   | No file  | `c9fa3d2bbe6b`  |
| 3444   | No file  | `c9fa3d2bbe6b`  |
| 3435   | No file  | `c9fa3d2bbe6b`  |
| 3426   | No file  | `c9fa3d2bbe6b`  |
| 3418   | No file  | `c9fa3d2bbe6b`  |
| 3412   | No file  | `c9fa3d2bbe6b`  |
| 3402   | No file  | `c9fa3d2bbe6b`  |
| 3396   | No file  | `c9fa3d2bbe6b`  |
| 3387   | No file  | `c9fa3d2bbe6b`  |
| 3381   | No file  | `c9fa3d2bbe6b`  |
| 3373   | No file  | `c9fa3d2bbe6b`  |
| 3364   | No file  | `c9fa3d2bbe6b`  |
| 3356   | No file  | `c9fa3d2bbe6b`  |
| 3349   | No file  | `c9fa3d2bbe6b`  |
| 3342   | No file  | `c9fa3d2bbe6b`  |
| 3335   | No file  | `c9fa3d2bbe6b`  |
| 3326   | No file  | `c9fa3d2bbe6b`  |
| 3321   | No file  | `c9fa3d2bbe6b`  |
| 3314   | No file  | `c9fa3d2bbe6b`  |
| 3303   | No file  | `c9fa3d2bbe6b`  |
| 3302   | No file  | `c9fa3d2bbe6b`  |
| 3293   | No file  | `c9fa3d2bbe6b`  |
| 3283   | No file  | `c9fa3d2bbe6b`  |
| 3275   | No file  | `c9fa3d2bbe6b`  |
| 3267   | No file  | `c9fa3d2bbe6b`  |
| 3258   | No file  | `c9fa3d2bbe6b`  |
| 3251   | No file  | `c9fa3d2bbe6b`  |
| 3242   | No file  | `c9fa3d2bbe6b`  |
| 3235   | No file  | `c9fa3d2bbe6b`  |
| 3229   | No file  | `c9fa3d2bbe6b`  |
| 3212   | No file  | `c9fa3d2bbe6b`  |
| 3203   | No file  | `c9fa3d2bbe6b`  |
| 3193   | No file  | `c9fa3d2bbe6b`  |
| 3186   | No file  | `c9fa3d2bbe6b`  |
| 3177   | No file  | `c9fa3d2bbe6b`  |
| 3169   | No file  | `c9fa3d2bbe6b`  |
| 3158   | No file  | `c9fa3d2bbe6b`  |
| 3151   | No file  | `c9fa3d2bbe6b`  |
| 3144   | No file  | `c9fa3d2bbe6b`  |
| 3133   | No file  | `c9fa3d2bbe6b`  |
| 3125   | No file  | `c9fa3d2bbe6b`  |
| 3118   | No file  | `c9fa3d2bbe6b`  |
| 3111   | No file  | `c9fa3d2bbe6b`  |
| 3103   | No file  | `c9fa3d2bbe6b`  |
| 3095   | No file  | `c9fa3d2bbe6b`  |
| 3086   | No file  | `c9fa3d2bbe6b`  |
| 3072   | No file  | `c9fa3d2bbe6b`  |
| 3062   | No file  | `c9fa3d2bbe6b`  |
| 3052   | No file  | `c9fa3d2bbe6b`  |
| 3045   | No file  | `c9fa3d2bbe6b`  |
| 3037   | No file  | `c9fa3d2bbe6b`  |
| 3030   | No file  | `c9fa3d2bbe6b`  |
| 3021   | No file  | `c9fa3d2bbe6b`  |
| 3012   | No file  | `c9fa3d2bbe6b`  |
| 3002   | No file  | `c9fa3d2bbe6b`  |
| 2995   | No file  | `c9fa3d2bbe6b`  |
| 2987   | No file  | `c9fa3d2bbe6b`  |
| 2978   | No file  | `c9fa3d2bbe6b`  |
| 2970   | No file  | `c9fa3d2bbe6b`  |
| 2959   | No file  | `c9fa3d2bbe6b`  |
| 2951   | No file  | `c9fa3d2bbe6b`  |
| 2942   | No file  | `c9fa3d2bbe6b`  |
| 2935   | No file  | `c9fa3d2bbe6b`  |
| 2932   | No file  | `c9fa3d2bbe6b`  |
| 2923   | No file  | `c9fa3d2bbe6b`  |
| 2919   | No file  | `c9fa3d2bbe6b`  |
| 2907   | No file  | `c9fa3d2bbe6b`  |
| 2900   | No file  | `c9fa3d2bbe6b`  |
| 2891   | No file  | `c9fa3d2bbe6b`  |
| 2882   | No file  | `c9fa3d2bbe6b`  |
| 2872   | No file  | `c9fa3d2bbe6b`  |
| 2863   | No file  | `c9fa3d2bbe6b`  |
| 2855   | No file  | `c9fa3d2bbe6b`  |
| 2849   | No file  | `c9fa3d2bbe6b`  |
| 2844   | No file  | `c9fa3d2bbe6b`  |
| 2834   | No file  | `c9fa3d2bbe6b`  |
| 2825   | No file  | `c9fa3d2bbe6b`  |
| 2819   | No file  | `c9fa3d2bbe6b`  |
| 2811   | No file  | `c9fa3d2bbe6b`  |
| 2803   | No file  | `c9fa3d2bbe6b`  |
| 2794   | No file  | `c9fa3d2bbe6b`  |
| 2783   | No file  | `c9fa3d2bbe6b`  |
| 2774   | No file  | `c9fa3d2bbe6b`  |
| 2765   | No file  | `c9fa3d2bbe6b`  |
| 2756   | No file  | `c9fa3d2bbe6b`  |
| 2750   | No file  | `c9fa3d2bbe6b`  |
| 2743   | No file  | `c9fa3d2bbe6b`  |
| 2736   | No file  | `c9fa3d2bbe6b`  |
| 2726   | No file  | `c9fa3d2bbe6b`  |
| 2717   | No file  | `c9fa3d2bbe6b`  |
| 2709   | No file  | `c9fa3d2bbe6b`  |
| 2703   | No file  | `c9fa3d2bbe6b`  |
| 2695   | No file  | `c9fa3d2bbe6b`  |
| 2684   | No file  | `c9fa3d2bbe6b`  |
| 2672   | No file  | `c9fa3d2bbe6b`  |
| 2665   | No file  | `c9fa3d2bbe6b`  |
| 2657   | No file  | `c9fa3d2bbe6b`  |
| 2649   | No file  | `c9fa3d2bbe6b`  |
| 2644   | No file  | `c9fa3d2bbe6b`  |
| 2637   | No file  | `c9fa3d2bbe6b`  |
| 2629   | No file  | `c9fa3d2bbe6b`  |
| 2619   | No file  | `c9fa3d2bbe6b`  |
| 2612   | No file  | `c9fa3d2bbe6b`  |
| 2606   | No file  | `c9fa3d2bbe6b`  |
| 2602   | No file  | `c9fa3d2bbe6b`  |
| 2601   | No file  | `c9fa3d2bbe6b`  |
| 2592   | No file  | `c9fa3d2bbe6b`  |
| 2583   | No file  | `c9fa3d2bbe6b`  |
| 2575   | No file  | `c9fa3d2bbe6b`  |
| 2567   | No file  | `c9fa3d2bbe6b`  |
| 2560   | No file  | `c9fa3d2bbe6b`  |
| 2553   | No file  | `c9fa3d2bbe6b`  |
| 2545   | No file  | `c9fa3d2bbe6b`  |
| 2538   | No file  | `c9fa3d2bbe6b`  |
| 2529   | No file  | `c9fa3d2bbe6b`  |
| 2519   | No file  | `c9fa3d2bbe6b`  |
| 2513   | No file  | `c9fa3d2bbe6b`  |
| 2510   | No file  | `c9fa3d2bbe6b`  |
| 2507   | No file  | `c9fa3d2bbe6b`  |
| 2503   | No file  | `c9fa3d2bbe6b`  |
| 2498   | No file  | `c9fa3d2bbe6b`  |
| 2492   | No file  | `c9fa3d2bbe6b`  |
| 2487   | No file  | `c9fa3d2bbe6b`  |
| 2480   | No file  | `c9fa3d2bbe6b`  |
| 2474   | No file  | `c9fa3d2bbe6b`  |
| 2468   | Layout 2 | `c9fa3d2bbe6b`  |
| 2460   | Layout 2 | `c9fa3d2bbe6b`  |
| 2453   | Layout 2 | `c9fa3d2bbe6b`  |
| 2444   | Layout 2 | `c9fa3d2bbe6b`  |
| 2438   | Layout 2 | `c9fa3d2bbe6b`  |
| 2434   | Layout 2 | `c9fa3d2bbe6b`  |
| 2429   | Layout 2 | `c9fa3d2bbe6b`  |
| 2421   | Layout 2 | `c9fa3d2bbe6b`  |
| 2414   | Layout 2 | `c9fa3d2bbe6b`  |
| 2407   | Layout 2 | `c9fa3d2bbe6b`  |
| 2401   | Layout 2 | `c9fa3d2bbe6b`  |
| 2397   | Layout 2 | `c9fa3d2bbe6b`  |
| 2393   | Layout 2 | `c9fa3d2bbe6b`  |
| 2384   | Layout 2 | `c9fa3d2bbe6b`  |
| 2378   | Layout 2 | `c9fa3d2bbe6b`  |
| 2372   | Layout 2 | `c9fa3d2bbe6b`  |
| 2358   | Layout 2 | `c9fa3d2bbe6b`  |
| 2352   | Layout 2 | `c9fa3d2bbe6b`  |
| 2347   | Layout 2 | `c9fa3d2bbe6b`  |
| 2343   | Layout 2 | `c9fa3d2bbe6b`  |
| 2335   | Layout 2 | `c9fa3d2bbe6b`  |
| 2327   | Layout 2 | `c9fa3d2bbe6b`  |
| 2324   | Layout 2 | `c9fa3d2bbe6b`  |
| 2319   | Layout 2 | `c9fa3d2bbe6b`  |
| 2313   | Layout 2 | `c9fa3d2bbe6b`  |
| 2308   | Layout 2 | `c9fa3d2bbe6b`  |
| 2302   | Layout 2 | `c9fa3d2bbe6b`  |
| 2295   | Layout 2 | `c9fa3d2bbe6b`  |
| 2290   | Layout 2 | `c9fa3d2bbe6b`  |
| 2284   | Layout 2 | `c9fa3d2bbe6b`  |
| 2276   | Layout 2 | `c9fa3d2bbe6b`  |
| 2269   | Layout 2 | `c9fa3d2bbe6b`  |
| 2259   | Layout 2 | `c9fa3d2bbe6b`  |
| 2250   | Layout 2 | `c9fa3d2bbe6b`  |
| 2243   | Layout 2 | `c9fa3d2bbe6b`  |
| 2235   | Layout 2 | `c9fa3d2bbe6b`  |
| 2229   | Layout 2 | `c9fa3d2bbe6b`  |
| 2224   | Layout 2 | `c9fa3d2bbe6b`  |
| 2218   | Layout 2 | `c9fa3d2bbe6b`  |
| 2215   | Layout 2 | `c9fa3d2bbe6b`  |
| 2207   | Layout 2 | `c9fa3d2bbe6b`  |
| 2203   | Layout 2 | `c9fa3d2bbe6b`  |
| 2196   | Layout 2 | `c9fa3d2bbe6b`  |
| 2192   | Layout 2 | `c9fa3d2bbe6b`  |
| 2189   | Layout 2 | `c9fa3d2bbe6b`  |
| 2183   | Layout 2 | `c9fa3d2bbe6b`  |
| 2179   | Layout 2 | `c9fa3d2bbe6b`  |
| 2171   | Layout 2 | `c9fa3d2bbe6b`  |
| 2163   | Layout 2 | `c9fa3d2bbe6b`  |
| 2156   | Layout 2 | `c9fa3d2bbe6b`  |
| 2151   | Layout 2 | `c9fa3d2bbe6b`  |
| 2147   | Layout 2 | `c9fa3d2bbe6b`  |
| 2142   | Layout 2 | `c9fa3d2bbe6b`  |
| 2138   | Layout 2 | `c9fa3d2bbe6b`  |
| 2134   | Layout 2 | `c9fa3d2bbe6b`  |
| 2130   | Layout 2 | `c9fa3d2bbe6b`  |
| 2122   | Layout 2 | `c9fa3d2bbe6b`  |
| 2107   | Layout 2 | `c9fa3d2bbe6b`  |
| 2098   | Layout 2 | `c9fa3d2bbe6b`  |
| 2089   | Layout 2 | `c9fa3d2bbe6b`  |
| 2081   | Layout 2 | `c9fa3d2bbe6b`  |
| 2073   | Layout 2 | `c9fa3d2bbe6b`  |
| 2067   | Layout 2 | `c9fa3d2bbe6b`  |
| 2063   | Layout 2 | `c9fa3d2bbe6b`  |
| 2059   | Layout 2 | `c9fa3d2bbe6b`  |
| 2052   | Layout 2 | `c9fa3d2bbe6b`  |
| 2044   | Layout 2 | `c9fa3d2bbe6b`  |
| 2039   | Layout 2 | `c9fa3d2bbe6b`  |
| 2032   | Layout 2 | `c9fa3d2bbe6b`  |
| 2025   | Layout 2 | `c9fa3d2bbe6b`  |
| 2011   | Layout 2 | `c9fa3d2bbe6b`  |
| 2005   | Layout 2 | `c9fa3d2bbe6b`  |
| 2000   | Layout 2 | `c9fa3d2bbe6b`  |
| 1996   | Layout 2 | `c9fa3d2bbe6b`  |
| 1991   | Layout 2 | `c9fa3d2bbe6b`  |
| 1985   | Layout 2 | `c9fa3d2bbe6b`  |
| 1980   | Layout 2 | `c9fa3d2bbe6b`  |
| 1969   | Layout 2 | `c9fa3d2bbe6b`  |
| 1964   | Layout 2 | `c9fa3d2bbe6b`  |
| 1958   | Layout 2 | `c9fa3d2bbe6b`  |
| 1950   | Layout 2 | `c9fa3d2bbe6b`  |
| 1945   | Layout 2 | `c9fa3d2bbe6b`  |
| 1937   | Layout 2 | `c9fa3d2bbe6b`  |
| 1933   | Layout 2 | `c9fa3d2bbe6b`  |
| 1927   | Layout 2 | `c9fa3d2bbe6b`  |
| 1921   | Layout 2 | `c9fa3d2bbe6b`  |
| 1914   | Layout 2 | `c9fa3d2bbe6b`  |
| 1908   | Layout 2 | `c9fa3d2bbe6b`  |
| 1897   | Layout 2 | `c9fa3d2bbe6b`  |
| 1892   | Layout 2 | `c9fa3d2bbe6b`  |
| 1886   | Layout 2 | `c9fa3d2bbe6b`  |
| 1881   | Layout 2 | `c9fa3d2bbe6b`  |
| 1871   | Layout 2 | `c9fa3d2bbe6b`  |
| 1866   | Layout 2 | `c9fa3d2bbe6b`  |
| 1862   | Layout 2 | `c9fa3d2bbe6b`  |
| 1854   | Layout 2 | `c9fa3d2bbe6b`  |
| 1846   | Layout 2 | `c9fa3d2bbe6b`  |
| 1838   | Layout 2 | `c9fa3d2bbe6b`  |
| 1832   | Layout 2 | `c9fa3d2bbe6b`  |
| 1826   | Layout 2 | `c9fa3d2bbe6b`  |
| 1822   | Layout 2 | `c9fa3d2bbe6b`  |
| 1818   | Layout 2 | `c9fa3d2bbe6b`  |
| 1804   | Layout 2 | `c9fa3d2bbe6b`  |
| 1794   | Layout 2 | `c9fa3d2bbe6b`  |
| 1790   | Layout 2 | `c9fa3d2bbe6b`  |
| 1784   | Layout 2 | `c9fa3d2bbe6b`  |
| 1774   | Layout 2 | `c9fa3d2bbe6b`  |
| 1771   | Layout 2 | `c9fa3d2bbe6b`  |
| 1762   | Layout 2 | `c9fa3d2bbe6b`  |
| 1759   | Layout 2 | `c9fa3d2bbe6b`  |
| 1754   | Layout 2 | `c9fa3d2bbe6b`  |
| 1749   | Layout 2 | `c9fa3d2bbe6b`  |
| 1743   | Layout 2 | `c9fa3d2bbe6b`  |
| 1737   | Layout 2 | `c9fa3d2bbe6b`  |
| 1731   | Layout 2 | `c9fa3d2bbe6b`  |
| 1725   | Layout 2 | `c9fa3d2bbe6b`  |
| 1717   | Layout 2 | `c9fa3d2bbe6b`  |
| 1710   | Layout 2 | `c9fa3d2bbe6b`  |
| 1704   | Layout 2 | `c9fa3d2bbe6b`  |
| 1698   | Layout 2 | `c9fa3d2bbe6b`  |
| 1690   | Layout 2 | `c9fa3d2bbe6b`  |
| 1685   | Layout 2 | `c9fa3d2bbe6b`  |
| 1680   | Layout 2 | `c9fa3d2bbe6b`  |
| 1674   | Layout 2 | `c9fa3d2bbe6b`  |
| 1668   | Layout 2 | `c9fa3d2bbe6b`  |
| 1659   | Layout 2 | `c9fa3d2bbe6b`  |
| 1649   | Layout 2 | `c9fa3d2bbe6b`  |
| 1642   | Layout 2 | `c9fa3d2bbe6b`  |
| 1636   | Layout 2 | `c9fa3d2bbe6b`  |
| 1628   | Layout 2 | `c9fa3d2bbe6b`  |
| 1622   | Layout 2 | `c9fa3d2bbe6b`  |
| 1614   | Layout 2 | `c9fa3d2bbe6b`  |
| 1608   | Layout 2 | `c9fa3d2bbe6b`  |
| 1602   | Layout 2 | `c9fa3d2bbe6b`  |
| 1598   | Layout 2 | `c9fa3d2bbe6b`  |
| 1594   | Layout 2 | `c9fa3d2bbe6b`  |
| 1590   | Layout 2 | `c9fa3d2bbe6b`  |
| 1587   | Layout 2 | `c9fa3d2bbe6b`  |
| 1584   | Layout 2 | `c9fa3d2bbe6b`  |
| 1579   | Layout 1 | `c9fa3d2bbe6b`  |
| 1572   | No file  | `c9fa3d2bbe6b`  |
| 1565   | No file  | `c9fa3d2bbe6b`  |
| 1559   | No file  | `c9fa3d2bbe6b`  |
| 1554   | No file  | `c9fa3d2bbe6b`  |
| 1547   | No file  | `c9fa3d2bbe6b`  |
| 1537   | No file  | `c9fa3d2bbe6b`  |
| 1529   | No file  | `c9fa3d2bbe6b`  |
| 1524   | No file  | `c9fa3d2bbe6b`  |
| 1519   | No file  | `c9fa3d2bbe6b`  |
| 1509   | No file  | `c9fa3d2bbe6b`  |
| 1506   | No file  | `c9fa3d2bbe6b`  |
| 1504   | No file  | `c9fa3d2bbe6b`  |
| 1500   | No file  | `c9fa3d2bbe6b`  |
| 1493   | No file  | `c9fa3d2bbe6b`  |
| 1489   | No file  | `c9fa3d2bbe6b`  |
| 1485   | No file  | `c9fa3d2bbe6b`  |
| 1481   | No file  | `c9fa3d2bbe6b`  |
| 1474   | No file  | `c9fa3d2bbe6b`  |
| 1466   | No file  | `c9fa3d2bbe6b`  |
| 1462   | No file  | `c9fa3d2bbe6b`  |
| 1459   | No file  | `c9fa3d2bbe6b`  |
| 1453   | No file  | `c9fa3d2bbe6b`  |
| 1450   | No file  | `c9fa3d2bbe6b`  |
| 1445   | No file  | `c9fa3d2bbe6b`  |
| 1439   | No file  | `c9fa3d2bbe6b`  |
| 1433   | No file  | `c9fa3d2bbe6b`  |
| 1430   | No file  | `c9fa3d2bbe6b`  |
| 1426   | No file  | `c9fa3d2bbe6b`  |
| 1421   | No file  | `c9fa3d2bbe6b`  |
| 1417   | No file  | `c9fa3d2bbe6b`  |
| 1416   | No file  | `c9fa3d2bbe6b`  |
| 1409   | No file  | `c9fa3d2bbe6b`  |
| 1405   | No file  | `c9fa3d2bbe6b`  |
| 1401   | No file  | `c9fa3d2bbe6b`  |
| 1396   | No file  | `c9fa3d2bbe6b`  |
| 1391   | No file  | `c9fa3d2bbe6b`  |
| 1390   | No file  | `c9fa3d2bbe6b`  |
| 1386   | No file  | `c9fa3d2bbe6b`  |
| 1381   | No file  | `c9fa3d2bbe6b`  |
| 1379   | No file  | `c9fa3d2bbe6b`  |
| 1372   | No file  | `c9fa3d2bbe6b`  |
| 1366   | No file  | `c9fa3d2bbe6b`  |
| 1364   | No file  | `c9fa3d2bbe6b`  |
| 1363   | No file  | `c9fa3d2bbe6b`  |
| 1360   | No file  | `c9fa3d2bbe6b`  |
| 1358   | No file  | `c9fa3d2bbe6b`  |
| 1355   | No file  | `c9fa3d2bbe6b`  |
| 1351   | No file  | `c9fa3d2bbe6b`  |
| 1348   | No file  | `c9fa3d2bbe6b`  |
| 1346   | No file  | `c9fa3d2bbe6b`  |
| 1341   | No file  | `c9fa3d2bbe6b`  |
| 1340   | No file  | `c9fa3d2bbe6b`  |
| 1338   | No file  | `c9fa3d2bbe6b`  |
| 1335   | No file  | `c9fa3d2bbe6b`  |
| 1333   | No file  | `c9fa3d2bbe6b`  |
| 1329   | No file  | `c9fa3d2bbe6b`  |
| 1327   | No file  | `c9fa3d2bbe6b`  |
| 1324   | No file  | `c9fa3d2bbe6b`  |
| 1321   | No file  | `c9fa3d2bbe6b`  |
| 1319   | No file  | `c9fa3d2bbe6b`  |
| 1318   | No file  | `c9fa3d2bbe6b`  |
| 1316   | No file  | `c9fa3d2bbe6b`  |
| 1313   | No file  | `c9fa3d2bbe6b`  |
| 1311   | No file  | `c9fa3d2bbe6b`  |
| 1309   | No file  | `c9fa3d2bbe6b`  |
| 1304   | No file  | `c9fa3d2bbe6b`  |
| 1292   | No file  | `c9fa3d2bbe6b`  |
| 1286   | No file  | `c9fa3d2bbe6b`  |
| 1280   | No file  | `c9fa3d2bbe6b`  |
| 1276   | No file  | `c9fa3d2bbe6b`  |
| 1267   | No file  | `c9fa3d2bbe6b`  |
| 1261   | No file  | `c9fa3d2bbe6b`  |
| 1256   | No file  | `c9fa3d2bbe6b`  |
| 1250   | No file  | `c9fa3d2bbe6b`  |
| 1246   | No file  | `c9fa3d2bbe6b`  |
| 1239   | No file  | `c9fa3d2bbe6b`  |
| 1230   | No file  | `c9fa3d2bbe6b`  |
| 1226   | No file  | `c9fa3d2bbe6b`  |
| 1220   | No file  | `c9fa3d2bbe6b`  |
| 1217   | No file  | `c9fa3d2bbe6b`  |
| 1211   | No file  | `c9fa3d2bbe6b`  |
| 1210   | No file  | `c9fa3d2bbe6b`  |
| 1208   | No file  | `c9fa3d2bbe6b`  |
| 1203   | No file  | `c9fa3d2bbe6b`  |
| 1197   | No file  | `c9fa3d2bbe6b`  |
| 1194   | No file  | `c9fa3d2bbe6b`  |
| 1192   | No file  | `c9fa3d2bbe6b`  |
| 1187   | No file  | `c9fa3d2bbe6b`  |
| 1183   | No file  | `c9fa3d2bbe6b`  |
| 1177   | No file  | `c9fa3d2bbe6b`  |
| 1173   | No file  | `c9fa3d2bbe6b`  |
| 1167   | No file  | `c9fa3d2bbe6b`  |
| 1164   | No file  | `c9fa3d2bbe6b`  |
| 1156   | No file  | `c9fa3d2bbe6b`  |
| 1149   | No file  | `c9fa3d2bbe6b`  |
| 1144   | No file  | `c9fa3d2bbe6b`  |
| 1137   | No file  | `c9fa3d2bbe6b`  |
| 1132   | No file  | `c9fa3d2bbe6b`  |
| 1127   | No file  | `c9fa3d2bbe6b`  |
| 1122   | No file  | `c9fa3d2bbe6b`  |
| 1118   | No file  | `c9fa3d2bbe6b`  |
| 1114   | No file  | `c9fa3d2bbe6b`  |
| 1109   | No file  | `c9fa3d2bbe6b`  |
| 1102   | No file  | `c9fa3d2bbe6b`  |
| 1096   | No file  | `c9fa3d2bbe6b`  |
| 1088   | No file  | `c9fa3d2bbe6b`  |
| 1081   | No file  | `c9fa3d2bbe6b`  |
| 1076   | No file  | `c9fa3d2bbe6b`  |
| 1069   | No file  | `c9fa3d2bbe6b`  |
| 1064   | No file  | `c9fa3d2bbe6b`  |
| 1058   | No file  | `c9fa3d2bbe6b`  |
| 1051   | No file  | `c9fa3d2bbe6b`  |
| 1044   | No file  | `c9fa3d2bbe6b`  |
| 1036   | No file  | `c9fa3d2bbe6b`  |
| 1026   | No file  | `c9fa3d2bbe6b`  |
| 1016   | No file  | `c9fa3d2bbe6b`  |
| 1009   | No file  | `c9fa3d2bbe6b`  |
| 1005   | No file  | `c9fa3d2bbe6b`  |
| 1000   | No file  | `c9fa3d2bbe6b`  |
| 998    | No file  | `c9fa3d2bbe6b`  |
| 990    | No file  | `c9fa3d2bbe6b`  |
| 979    | No file  | `c9fa3d2bbe6b`  |
| 972    | No file  | `c9fa3d2bbe6b`  |
| 963    | No file  | `c9fa3d2bbe6b`  |
| 955    | No file  | `c9fa3d2bbe6b`  |
| 946    | No file  | `c9fa3d2bbe6b`  |
| 938    | No file  | `c9fa3d2bbe6b`  |
| 927    | No file  | `c9fa3d2bbe6b`  |
| 911    | No file  | `c9fa3d2bbe6b`  |
| 904    | No file  | `c9fa3d2bbe6b`  |
| 899    | No file  | `c9fa3d2bbe6b`  |
| 894    | No file  | `c9fa3d2bbe6b`  |
| 885    | No file  | `c9fa3d2bbe6b`  |
| 879    | No file  | `c9fa3d2bbe6b`  |
| 872    | No file  | `c9fa3d2bbe6b`  |
| 864    | No file  | `c9fa3d2bbe6b`  |
| 855    | No file  | `c9fa3d2bbe6b`  |
| 853    | No file  | `c9fa3d2bbe6b`  |
| 845    | No file  | `c9fa3d2bbe6b`  |
| 837    | No file  | `c9fa3d2bbe6b`  |
| 829    | No file  | `c9fa3d2bbe6b`  |
| 822    | No file  | `c9fa3d2bbe6b`  |
| 814    | No file  | `c9fa3d2bbe6b`  |
| 805    | No file  | `c9fa3d2bbe6b`  |
| 794    | No file  | `c9fa3d2bbe6b`  |
| 787    | No file  | `c9fa3d2bbe6b`  |
| 780    | No file  | `c9fa3d2bbe6b`  |
| 771    | No file  | `c9fa3d2bbe6b`  |
| 760    | No file  | `c9fa3d2bbe6b`  |
| 748    | No file  | `c9fa3d2bbe6b`  |
| 741    | No file  | `c9fa3d2bbe6b`  |
| 736    | No file  | `c9fa3d2bbe6b`  |
| 731    | No file  | `c9fa3d2bbe6b`  |
| 723    | No file  | `c9fa3d2bbe6b`  |
| 711    | No file  | `c9fa3d2bbe6b`  |
| 707    | No file  | `c9fa3d2bbe6b`  |
| 697    | No file  | `c9fa3d2bbe6b`  |
| 689    | No file  | `c9fa3d2bbe6b`  |
| 683    | No file  | `c9fa3d2bbe6b`  |
| 678    | No file  | `c9fa3d2bbe6b`  |
| 670    | No file  | `c9fa3d2bbe6b`  |
| 661    | No file  | `c9fa3d2bbe6b`  |
| 656    | No file  | `c9fa3d2bbe6b`  |
| 652    | No file  | `c9fa3d2bbe6b`  |
| 643    | No file  | `c9fa3d2bbe6b`  |
| 637    | No file  | `c9fa3d2bbe6b`  |
| 630    | No file  | `c9fa3d2bbe6b`  |
| 627    | No file  | `c9fa3d2bbe6b`  |
| 621    | No file  | `c9fa3d2bbe6b`  |
| 617    | No file  | `c9fa3d2bbe6b`  |
| 615    | No file  | `c9fa3d2bbe6b`  |
| 606    | No file  | `c9fa3d2bbe6b`  |
| 599    | No file  | `c9fa3d2bbe6b`  |
| 592    | No file  | `c9fa3d2bbe6b`  |
| 586    | No file  | `c9fa3d2bbe6b`  |
| 577    | No file  | `c9fa3d2bbe6b`  |
| 569    | No file  | `c9fa3d2bbe6b`  |
| 561    | No file  | `c9fa3d2bbe6b`  |
| 554    | No file  | `c9fa3d2bbe6b`  |
| 542    | No file  | `c9fa3d2bbe6b`  |
| 532    | No file  | `c9fa3d2bbe6b`  |
| 531    | No file  | `c9fa3d2bbe6b`  |
| 526    | No file  | `c9fa3d2bbe6b`  |
| 521    | No file  | `c9fa3d2bbe6b`  |
| 517    | No file  | `c9fa3d2bbe6b`  |
| 510    | No file  | `c9fa3d2bbe6b`  |
| 508    | No file  | `c9fa3d2bbe6b`  |
| 504    | No file  | `c9fa3d2bbe6b`  |
| 497    | No file  | `c9fa3d2bbe6b`  |
| 491    | No file  | `c9fa3d2bbe6b`  |
| 485    | No file  | `c9fa3d2bbe6b`  |
| 478    | No file  | `c9fa3d2bbe6b`  |
| 472    | No file  | `c9fa3d2bbe6b`  |
| 466    | No file  | `c9fa3d2bbe6b`  |
| 457    | No file  | `c9fa3d2bbe6b`  |
| 452    | No file  | `c9fa3d2bbe6b`  |
| 449    | No file  | `c9fa3d2bbe6b`  |
| 435    | No file  | `c9fa3d2bbe6b`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                         |
| --------------------- | -------- | ---------------------------- |
| `languagedata_en.loc` | Optional | Territory names, LOC type 12 |

All multi-byte values are little-endian.

## Layout 2

The rows and the fields after them come from the game code of client 1784.
No file holds a row to check them against.

### File Layout

| Offset              | Type                           | Field                    | Notes                                                        |
| ------------------- | ------------------------------ | ------------------------ | ------------------------------------------------------------ |
| `+0x00`             | char[4]                        | magic                    | ASCII `PABR`                                                 |
| `+0x04`             | u32                            | count                    | Number of rows, `0` on every client                          |
| `+0x08`             | Row[count]                     | rows                     | See Row                                                      |
| `rows+0x00`         | u32                            | unknown_row_count        | Number of `unknown_rows`, `0` on every client                |
| `rows+0x04`         | Unknown Row[unknown_row_count] | unknown_rows             | See Unknown Row                                              |
| `unknown_rows+0x00` | u32                            | reduce_tax_rate          | `ReduceTaxRate`: tax the ruling guild gives up, in millionths. `0` on every client |
| `unknown_rows+0x04` | i64                            | policy_possible_time     | `PolicyPossibleTime`: seconds after the start of the Conquest War in which policies can be set, `0` |
| `unknown_rows+0x0C` | i64                            | vote_possible_time_start | First number of `VotePossibleTime`: seconds after that start until voting opens, `0` |
| `unknown_rows+0x14` | i64                            | vote_possible_time_end   | Second number of `VotePossibleTime`: seconds before the next war when voting closes, `0` |
| `unknown_rows+0x1C` | String Table                   | string_table             | See String Table                                             |
| `string_table+0x00` | u32                            | table_start              | Offset of the string table                                   |
| `string_table+0x04` | u32                            | zero                     | Always `0`                                                   |

### Row (6 bytes)

| Offset  | Type | Field                        | Notes                                           |
| ------- | ---- | ---------------------------- | ----------------------------------------------- |
| `+0x00` | u16  | territory_key                | [`territoryinfo.bss`](territoryinfo_bss.md) key |
| `+0x02` | u32  | siege_territory_policy_point | Silver given up per policy point                |

### Unknown Row (20 bytes)

| Offset  | Type | Field      | Notes                    |
| ------- | ---- | ---------- | ------------------------ |
| `+0x00` | u32  | unknown_00 | Never seen with a value  |
| `+0x04` | i64  | unknown_04 | Never seen with a value  |
| `+0x0C` | i64  | unknown_0c | Never seen with a value  |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Layout 1

The file ends after the count.

### File Layout

| Offset              | Type         | Field        | Notes               |
| ------------------- | ------------ | ------------ | ------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`        |
| `+0x04`             | u32          | count        | `0` on every client |
| `+0x08`             | Row[count]   | rows         |                     |
| `rows+0x00`         | String Table | string_table |                     |
| `string_table+0x00` | u32          | table_start  |                     |
| `string_table+0x04` | u32          | zero         |                     |

## Field Names

`territory_key` and `siege_territory_policy_point` are the columns
`TerritoryKey` and `SiegeTerritoryPolicyPoint` of the `SiegeTerritoryPoint`
sheet in the version 1784 server datasheets. The sheet has nine rows, which
the client file leaves out. The four fields after the lists are the columns of
the `SiegeTerritoryPolicyEtc` sheet, tied to them by the game code of client
1784. The sheet holds `300000`, `18000` and `18000, 7180`, and its developer
comments give the meanings.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/siegeoption_tables.py`.

## Open Questions

### The Second List

`unknown_rows` is empty on every client, and no sheet column fills it.
