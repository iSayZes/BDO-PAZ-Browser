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

| Layout | File                      | Known         | Unknown      |
| ------ | ------------------------- | ------------- | ------------ |
| 2      | `siegeterritorypoint.bss` | 20 B (38.5%)  | 32 B (61.5%) |
| 1      | `siegeterritorypoint.bss` | 20 B (100.0%) | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | No file  | `dfb7af9e8c0b`  |
| 3537   | No file  | `dfb7af9e8c0b`  |
| 3483   | No file  | `dfb7af9e8c0b`  |
| 3482   | No file  | `dfb7af9e8c0b`  |
| 3474   | No file  | `dfb7af9e8c0b`  |
| 3473   | No file  | `dfb7af9e8c0b`  |
| 3464   | No file  | `dfb7af9e8c0b`  |
| 3458   | No file  | `dfb7af9e8c0b`  |
| 3454   | No file  | `dfb7af9e8c0b`  |
| 3444   | No file  | `dfb7af9e8c0b`  |
| 3435   | No file  | `dfb7af9e8c0b`  |
| 3426   | No file  | `dfb7af9e8c0b`  |
| 3418   | No file  | `dfb7af9e8c0b`  |
| 3412   | No file  | `dfb7af9e8c0b`  |
| 3402   | No file  | `dfb7af9e8c0b`  |
| 3396   | No file  | `dfb7af9e8c0b`  |
| 3387   | No file  | `dfb7af9e8c0b`  |
| 3381   | No file  | `dfb7af9e8c0b`  |
| 3373   | No file  | `dfb7af9e8c0b`  |
| 3364   | No file  | `dfb7af9e8c0b`  |
| 3356   | No file  | `dfb7af9e8c0b`  |
| 3349   | No file  | `dfb7af9e8c0b`  |
| 3342   | No file  | `dfb7af9e8c0b`  |
| 3335   | No file  | `dfb7af9e8c0b`  |
| 3326   | No file  | `dfb7af9e8c0b`  |
| 3321   | No file  | `dfb7af9e8c0b`  |
| 3314   | No file  | `dfb7af9e8c0b`  |
| 3303   | No file  | `dfb7af9e8c0b`  |
| 3302   | No file  | `dfb7af9e8c0b`  |
| 3293   | No file  | `dfb7af9e8c0b`  |
| 3283   | No file  | `dfb7af9e8c0b`  |
| 3275   | No file  | `dfb7af9e8c0b`  |
| 3267   | No file  | `dfb7af9e8c0b`  |
| 3258   | No file  | `dfb7af9e8c0b`  |
| 3251   | No file  | `dfb7af9e8c0b`  |
| 3242   | No file  | `dfb7af9e8c0b`  |
| 3235   | No file  | `dfb7af9e8c0b`  |
| 3229   | No file  | `dfb7af9e8c0b`  |
| 3212   | No file  | `dfb7af9e8c0b`  |
| 3203   | No file  | `dfb7af9e8c0b`  |
| 3193   | No file  | `dfb7af9e8c0b`  |
| 3186   | No file  | `dfb7af9e8c0b`  |
| 3177   | No file  | `dfb7af9e8c0b`  |
| 3169   | No file  | `dfb7af9e8c0b`  |
| 3158   | No file  | `dfb7af9e8c0b`  |
| 3151   | No file  | `dfb7af9e8c0b`  |
| 3144   | No file  | `dfb7af9e8c0b`  |
| 3133   | No file  | `dfb7af9e8c0b`  |
| 3125   | No file  | `dfb7af9e8c0b`  |
| 3118   | No file  | `dfb7af9e8c0b`  |
| 3111   | No file  | `dfb7af9e8c0b`  |
| 3103   | No file  | `dfb7af9e8c0b`  |
| 3095   | No file  | `dfb7af9e8c0b`  |
| 3086   | No file  | `dfb7af9e8c0b`  |
| 3072   | No file  | `dfb7af9e8c0b`  |
| 3062   | No file  | `dfb7af9e8c0b`  |
| 3052   | No file  | `dfb7af9e8c0b`  |
| 3045   | No file  | `dfb7af9e8c0b`  |
| 3037   | No file  | `dfb7af9e8c0b`  |
| 3030   | No file  | `dfb7af9e8c0b`  |
| 3021   | No file  | `dfb7af9e8c0b`  |
| 3012   | No file  | `dfb7af9e8c0b`  |
| 3002   | No file  | `dfb7af9e8c0b`  |
| 2995   | No file  | `dfb7af9e8c0b`  |
| 2987   | No file  | `dfb7af9e8c0b`  |
| 2978   | No file  | `dfb7af9e8c0b`  |
| 2970   | No file  | `dfb7af9e8c0b`  |
| 2959   | No file  | `dfb7af9e8c0b`  |
| 2951   | No file  | `dfb7af9e8c0b`  |
| 2942   | No file  | `dfb7af9e8c0b`  |
| 2935   | No file  | `dfb7af9e8c0b`  |
| 2932   | No file  | `dfb7af9e8c0b`  |
| 2923   | No file  | `dfb7af9e8c0b`  |
| 2919   | No file  | `dfb7af9e8c0b`  |
| 2907   | No file  | `dfb7af9e8c0b`  |
| 2900   | No file  | `dfb7af9e8c0b`  |
| 2891   | No file  | `dfb7af9e8c0b`  |
| 2882   | No file  | `dfb7af9e8c0b`  |
| 2872   | No file  | `dfb7af9e8c0b`  |
| 2863   | No file  | `dfb7af9e8c0b`  |
| 2855   | No file  | `dfb7af9e8c0b`  |
| 2849   | No file  | `dfb7af9e8c0b`  |
| 2844   | No file  | `dfb7af9e8c0b`  |
| 2834   | No file  | `dfb7af9e8c0b`  |
| 2825   | No file  | `dfb7af9e8c0b`  |
| 2819   | No file  | `dfb7af9e8c0b`  |
| 2811   | No file  | `dfb7af9e8c0b`  |
| 2803   | No file  | `dfb7af9e8c0b`  |
| 2794   | No file  | `dfb7af9e8c0b`  |
| 2783   | No file  | `dfb7af9e8c0b`  |
| 2774   | No file  | `dfb7af9e8c0b`  |
| 2765   | No file  | `dfb7af9e8c0b`  |
| 2756   | No file  | `dfb7af9e8c0b`  |
| 2750   | No file  | `dfb7af9e8c0b`  |
| 2743   | No file  | `dfb7af9e8c0b`  |
| 2736   | No file  | `dfb7af9e8c0b`  |
| 2726   | No file  | `dfb7af9e8c0b`  |
| 2717   | No file  | `dfb7af9e8c0b`  |
| 2709   | No file  | `dfb7af9e8c0b`  |
| 2703   | No file  | `dfb7af9e8c0b`  |
| 2695   | No file  | `dfb7af9e8c0b`  |
| 2684   | No file  | `dfb7af9e8c0b`  |
| 2672   | No file  | `dfb7af9e8c0b`  |
| 2665   | No file  | `dfb7af9e8c0b`  |
| 2657   | No file  | `dfb7af9e8c0b`  |
| 2649   | No file  | `dfb7af9e8c0b`  |
| 2644   | No file  | `dfb7af9e8c0b`  |
| 2637   | No file  | `dfb7af9e8c0b`  |
| 2629   | No file  | `dfb7af9e8c0b`  |
| 2619   | No file  | `dfb7af9e8c0b`  |
| 2612   | No file  | `dfb7af9e8c0b`  |
| 2606   | No file  | `dfb7af9e8c0b`  |
| 2602   | No file  | `dfb7af9e8c0b`  |
| 2601   | No file  | `dfb7af9e8c0b`  |
| 2592   | No file  | `dfb7af9e8c0b`  |
| 2583   | No file  | `dfb7af9e8c0b`  |
| 2575   | No file  | `dfb7af9e8c0b`  |
| 2567   | No file  | `dfb7af9e8c0b`  |
| 2560   | No file  | `dfb7af9e8c0b`  |
| 2553   | No file  | `dfb7af9e8c0b`  |
| 2545   | No file  | `dfb7af9e8c0b`  |
| 2538   | No file  | `dfb7af9e8c0b`  |
| 2529   | No file  | `dfb7af9e8c0b`  |
| 2519   | No file  | `dfb7af9e8c0b`  |
| 2513   | No file  | `dfb7af9e8c0b`  |
| 2510   | No file  | `dfb7af9e8c0b`  |
| 2507   | No file  | `dfb7af9e8c0b`  |
| 2503   | No file  | `dfb7af9e8c0b`  |
| 2498   | No file  | `dfb7af9e8c0b`  |
| 2492   | No file  | `dfb7af9e8c0b`  |
| 2487   | No file  | `dfb7af9e8c0b`  |
| 2480   | No file  | `dfb7af9e8c0b`  |
| 2474   | No file  | `dfb7af9e8c0b`  |
| 2468   | Layout 2 | `dfb7af9e8c0b`  |
| 2460   | Layout 2 | `dfb7af9e8c0b`  |
| 2453   | Layout 2 | `dfb7af9e8c0b`  |
| 2444   | Layout 2 | `dfb7af9e8c0b`  |
| 2438   | Layout 2 | `dfb7af9e8c0b`  |
| 2434   | Layout 2 | `dfb7af9e8c0b`  |
| 2429   | Layout 2 | `dfb7af9e8c0b`  |
| 2421   | Layout 2 | `dfb7af9e8c0b`  |
| 2414   | Layout 2 | `dfb7af9e8c0b`  |
| 2407   | Layout 2 | `dfb7af9e8c0b`  |
| 2401   | Layout 2 | `dfb7af9e8c0b`  |
| 2397   | Layout 2 | `dfb7af9e8c0b`  |
| 2393   | Layout 2 | `dfb7af9e8c0b`  |
| 2384   | Layout 2 | `dfb7af9e8c0b`  |
| 2378   | Layout 2 | `dfb7af9e8c0b`  |
| 2372   | Layout 2 | `dfb7af9e8c0b`  |
| 2358   | Layout 2 | `dfb7af9e8c0b`  |
| 2352   | Layout 2 | `dfb7af9e8c0b`  |
| 2347   | Layout 2 | `dfb7af9e8c0b`  |
| 2343   | Layout 2 | `dfb7af9e8c0b`  |
| 2335   | Layout 2 | `dfb7af9e8c0b`  |
| 2327   | Layout 2 | `dfb7af9e8c0b`  |
| 2324   | Layout 2 | `dfb7af9e8c0b`  |
| 2319   | Layout 2 | `dfb7af9e8c0b`  |
| 2313   | Layout 2 | `dfb7af9e8c0b`  |
| 2308   | Layout 2 | `dfb7af9e8c0b`  |
| 2302   | Layout 2 | `dfb7af9e8c0b`  |
| 2295   | Layout 2 | `dfb7af9e8c0b`  |
| 2290   | Layout 2 | `dfb7af9e8c0b`  |
| 2284   | Layout 2 | `dfb7af9e8c0b`  |
| 2276   | Layout 2 | `dfb7af9e8c0b`  |
| 2269   | Layout 2 | `dfb7af9e8c0b`  |
| 2259   | Layout 2 | `dfb7af9e8c0b`  |
| 2250   | Layout 2 | `dfb7af9e8c0b`  |
| 2243   | Layout 2 | `dfb7af9e8c0b`  |
| 2235   | Layout 2 | `dfb7af9e8c0b`  |
| 2229   | Layout 2 | `dfb7af9e8c0b`  |
| 2224   | Layout 2 | `dfb7af9e8c0b`  |
| 2218   | Layout 2 | `dfb7af9e8c0b`  |
| 2215   | Layout 2 | `dfb7af9e8c0b`  |
| 2207   | Layout 2 | `dfb7af9e8c0b`  |
| 2203   | Layout 2 | `dfb7af9e8c0b`  |
| 2196   | Layout 2 | `dfb7af9e8c0b`  |
| 2192   | Layout 2 | `dfb7af9e8c0b`  |
| 2189   | Layout 2 | `dfb7af9e8c0b`  |
| 2183   | Layout 2 | `dfb7af9e8c0b`  |
| 2179   | Layout 2 | `dfb7af9e8c0b`  |
| 2171   | Layout 2 | `dfb7af9e8c0b`  |
| 2163   | Layout 2 | `dfb7af9e8c0b`  |
| 2156   | Layout 2 | `dfb7af9e8c0b`  |
| 2151   | Layout 2 | `dfb7af9e8c0b`  |
| 2147   | Layout 2 | `dfb7af9e8c0b`  |
| 2142   | Layout 2 | `dfb7af9e8c0b`  |
| 2138   | Layout 2 | `dfb7af9e8c0b`  |
| 2134   | Layout 2 | `dfb7af9e8c0b`  |
| 2130   | Layout 2 | `dfb7af9e8c0b`  |
| 2122   | Layout 2 | `dfb7af9e8c0b`  |
| 2107   | Layout 2 | `dfb7af9e8c0b`  |
| 2098   | Layout 2 | `dfb7af9e8c0b`  |
| 2089   | Layout 2 | `dfb7af9e8c0b`  |
| 2081   | Layout 2 | `dfb7af9e8c0b`  |
| 2073   | Layout 2 | `dfb7af9e8c0b`  |
| 2067   | Layout 2 | `dfb7af9e8c0b`  |
| 2063   | Layout 2 | `dfb7af9e8c0b`  |
| 2059   | Layout 2 | `dfb7af9e8c0b`  |
| 2052   | Layout 2 | `dfb7af9e8c0b`  |
| 2044   | Layout 2 | `dfb7af9e8c0b`  |
| 2039   | Layout 2 | `dfb7af9e8c0b`  |
| 2032   | Layout 2 | `dfb7af9e8c0b`  |
| 2025   | Layout 2 | `dfb7af9e8c0b`  |
| 2011   | Layout 2 | `dfb7af9e8c0b`  |
| 2005   | Layout 2 | `dfb7af9e8c0b`  |
| 2000   | Layout 2 | `dfb7af9e8c0b`  |
| 1996   | Layout 2 | `dfb7af9e8c0b`  |
| 1991   | Layout 2 | `dfb7af9e8c0b`  |
| 1985   | Layout 2 | `dfb7af9e8c0b`  |
| 1980   | Layout 2 | `dfb7af9e8c0b`  |
| 1969   | Layout 2 | `dfb7af9e8c0b`  |
| 1964   | Layout 2 | `dfb7af9e8c0b`  |
| 1958   | Layout 2 | `dfb7af9e8c0b`  |
| 1950   | Layout 2 | `dfb7af9e8c0b`  |
| 1945   | Layout 2 | `dfb7af9e8c0b`  |
| 1937   | Layout 2 | `dfb7af9e8c0b`  |
| 1933   | Layout 2 | `dfb7af9e8c0b`  |
| 1927   | Layout 2 | `dfb7af9e8c0b`  |
| 1921   | Layout 2 | `dfb7af9e8c0b`  |
| 1914   | Layout 2 | `dfb7af9e8c0b`  |
| 1908   | Layout 2 | `dfb7af9e8c0b`  |
| 1897   | Layout 2 | `dfb7af9e8c0b`  |
| 1892   | Layout 2 | `dfb7af9e8c0b`  |
| 1886   | Layout 2 | `dfb7af9e8c0b`  |
| 1881   | Layout 2 | `dfb7af9e8c0b`  |
| 1871   | Layout 2 | `dfb7af9e8c0b`  |
| 1866   | Layout 2 | `dfb7af9e8c0b`  |
| 1862   | Layout 2 | `dfb7af9e8c0b`  |
| 1854   | Layout 2 | `dfb7af9e8c0b`  |
| 1846   | Layout 2 | `dfb7af9e8c0b`  |
| 1838   | Layout 2 | `dfb7af9e8c0b`  |
| 1832   | Layout 2 | `dfb7af9e8c0b`  |
| 1826   | Layout 2 | `dfb7af9e8c0b`  |
| 1822   | Layout 2 | `dfb7af9e8c0b`  |
| 1818   | Layout 2 | `dfb7af9e8c0b`  |
| 1804   | Layout 2 | `dfb7af9e8c0b`  |
| 1794   | Layout 2 | `dfb7af9e8c0b`  |
| 1790   | Layout 2 | `dfb7af9e8c0b`  |
| 1784   | Layout 2 | `dfb7af9e8c0b`  |
| 1774   | Layout 2 | `dfb7af9e8c0b`  |
| 1771   | Layout 2 | `dfb7af9e8c0b`  |
| 1762   | Layout 2 | `dfb7af9e8c0b`  |
| 1759   | Layout 2 | `dfb7af9e8c0b`  |
| 1754   | Layout 2 | `dfb7af9e8c0b`  |
| 1749   | Layout 2 | `dfb7af9e8c0b`  |
| 1743   | Layout 2 | `dfb7af9e8c0b`  |
| 1737   | Layout 2 | `dfb7af9e8c0b`  |
| 1731   | Layout 2 | `dfb7af9e8c0b`  |
| 1725   | Layout 2 | `dfb7af9e8c0b`  |
| 1717   | Layout 2 | `dfb7af9e8c0b`  |
| 1710   | Layout 2 | `dfb7af9e8c0b`  |
| 1704   | Layout 2 | `dfb7af9e8c0b`  |
| 1698   | Layout 2 | `dfb7af9e8c0b`  |
| 1690   | Layout 2 | `dfb7af9e8c0b`  |
| 1685   | Layout 2 | `dfb7af9e8c0b`  |
| 1680   | Layout 2 | `dfb7af9e8c0b`  |
| 1674   | Layout 2 | `dfb7af9e8c0b`  |
| 1668   | Layout 2 | `dfb7af9e8c0b`  |
| 1659   | Layout 2 | `dfb7af9e8c0b`  |
| 1649   | Layout 2 | `dfb7af9e8c0b`  |
| 1642   | Layout 2 | `dfb7af9e8c0b`  |
| 1636   | Layout 2 | `dfb7af9e8c0b`  |
| 1628   | Layout 2 | `dfb7af9e8c0b`  |
| 1622   | Layout 2 | `dfb7af9e8c0b`  |
| 1614   | Layout 2 | `dfb7af9e8c0b`  |
| 1608   | Layout 2 | `dfb7af9e8c0b`  |
| 1602   | Layout 2 | `dfb7af9e8c0b`  |
| 1598   | Layout 2 | `dfb7af9e8c0b`  |
| 1594   | Layout 2 | `dfb7af9e8c0b`  |
| 1590   | Layout 2 | `dfb7af9e8c0b`  |
| 1587   | Layout 2 | `dfb7af9e8c0b`  |
| 1584   | Layout 2 | `dfb7af9e8c0b`  |
| 1579   | Layout 1 | `dfb7af9e8c0b`  |
| 1572   | No file  | `dfb7af9e8c0b`  |
| 1565   | No file  | `dfb7af9e8c0b`  |
| 1559   | No file  | `dfb7af9e8c0b`  |
| 1554   | No file  | `dfb7af9e8c0b`  |
| 1547   | No file  | `dfb7af9e8c0b`  |
| 1537   | No file  | `dfb7af9e8c0b`  |
| 1529   | No file  | `dfb7af9e8c0b`  |
| 1524   | No file  | `dfb7af9e8c0b`  |
| 1519   | No file  | `dfb7af9e8c0b`  |
| 1509   | No file  | `dfb7af9e8c0b`  |
| 1506   | No file  | `dfb7af9e8c0b`  |
| 1504   | No file  | `dfb7af9e8c0b`  |
| 1500   | No file  | `dfb7af9e8c0b`  |
| 1493   | No file  | `dfb7af9e8c0b`  |
| 1489   | No file  | `dfb7af9e8c0b`  |
| 1485   | No file  | `dfb7af9e8c0b`  |
| 1481   | No file  | `dfb7af9e8c0b`  |
| 1474   | No file  | `dfb7af9e8c0b`  |
| 1466   | No file  | `dfb7af9e8c0b`  |
| 1462   | No file  | `dfb7af9e8c0b`  |
| 1459   | No file  | `dfb7af9e8c0b`  |
| 1453   | No file  | `dfb7af9e8c0b`  |
| 1450   | No file  | `dfb7af9e8c0b`  |
| 1445   | No file  | `dfb7af9e8c0b`  |
| 1439   | No file  | `dfb7af9e8c0b`  |
| 1433   | No file  | `dfb7af9e8c0b`  |
| 1430   | No file  | `dfb7af9e8c0b`  |
| 1426   | No file  | `dfb7af9e8c0b`  |
| 1421   | No file  | `dfb7af9e8c0b`  |
| 1417   | No file  | `dfb7af9e8c0b`  |
| 1416   | No file  | `dfb7af9e8c0b`  |
| 1409   | No file  | `dfb7af9e8c0b`  |
| 1405   | No file  | `dfb7af9e8c0b`  |
| 1401   | No file  | `dfb7af9e8c0b`  |
| 1396   | No file  | `dfb7af9e8c0b`  |
| 1391   | No file  | `dfb7af9e8c0b`  |
| 1390   | No file  | `dfb7af9e8c0b`  |
| 1386   | No file  | `dfb7af9e8c0b`  |
| 1381   | No file  | `dfb7af9e8c0b`  |
| 1379   | No file  | `dfb7af9e8c0b`  |
| 1372   | No file  | `dfb7af9e8c0b`  |
| 1366   | No file  | `dfb7af9e8c0b`  |
| 1364   | No file  | `dfb7af9e8c0b`  |
| 1363   | No file  | `dfb7af9e8c0b`  |
| 1360   | No file  | `dfb7af9e8c0b`  |
| 1358   | No file  | `dfb7af9e8c0b`  |
| 1355   | No file  | `dfb7af9e8c0b`  |
| 1351   | No file  | `dfb7af9e8c0b`  |
| 1348   | No file  | `dfb7af9e8c0b`  |
| 1346   | No file  | `dfb7af9e8c0b`  |
| 1341   | No file  | `dfb7af9e8c0b`  |
| 1340   | No file  | `dfb7af9e8c0b`  |
| 1338   | No file  | `dfb7af9e8c0b`  |
| 1335   | No file  | `dfb7af9e8c0b`  |
| 1333   | No file  | `dfb7af9e8c0b`  |
| 1329   | No file  | `dfb7af9e8c0b`  |
| 1327   | No file  | `dfb7af9e8c0b`  |
| 1324   | No file  | `dfb7af9e8c0b`  |
| 1321   | No file  | `dfb7af9e8c0b`  |
| 1319   | No file  | `dfb7af9e8c0b`  |
| 1318   | No file  | `dfb7af9e8c0b`  |
| 1316   | No file  | `dfb7af9e8c0b`  |
| 1313   | No file  | `dfb7af9e8c0b`  |
| 1311   | No file  | `dfb7af9e8c0b`  |
| 1309   | No file  | `dfb7af9e8c0b`  |
| 1304   | No file  | `dfb7af9e8c0b`  |
| 1292   | No file  | `dfb7af9e8c0b`  |
| 1286   | No file  | `dfb7af9e8c0b`  |
| 1280   | No file  | `dfb7af9e8c0b`  |
| 1276   | No file  | `dfb7af9e8c0b`  |
| 1267   | No file  | `dfb7af9e8c0b`  |
| 1261   | No file  | `dfb7af9e8c0b`  |
| 1256   | No file  | `dfb7af9e8c0b`  |
| 1250   | No file  | `dfb7af9e8c0b`  |
| 1246   | No file  | `dfb7af9e8c0b`  |
| 1239   | No file  | `dfb7af9e8c0b`  |
| 1230   | No file  | `dfb7af9e8c0b`  |
| 1226   | No file  | `dfb7af9e8c0b`  |
| 1220   | No file  | `dfb7af9e8c0b`  |
| 1217   | No file  | `dfb7af9e8c0b`  |
| 1211   | No file  | `dfb7af9e8c0b`  |
| 1210   | No file  | `dfb7af9e8c0b`  |
| 1208   | No file  | `dfb7af9e8c0b`  |
| 1203   | No file  | `dfb7af9e8c0b`  |
| 1197   | No file  | `dfb7af9e8c0b`  |
| 1194   | No file  | `dfb7af9e8c0b`  |
| 1192   | No file  | `dfb7af9e8c0b`  |
| 1187   | No file  | `dfb7af9e8c0b`  |
| 1183   | No file  | `dfb7af9e8c0b`  |
| 1177   | No file  | `dfb7af9e8c0b`  |
| 1173   | No file  | `dfb7af9e8c0b`  |
| 1167   | No file  | `dfb7af9e8c0b`  |
| 1164   | No file  | `dfb7af9e8c0b`  |
| 1156   | No file  | `dfb7af9e8c0b`  |
| 1149   | No file  | `dfb7af9e8c0b`  |
| 1144   | No file  | `dfb7af9e8c0b`  |
| 1137   | No file  | `dfb7af9e8c0b`  |
| 1132   | No file  | `dfb7af9e8c0b`  |
| 1127   | No file  | `dfb7af9e8c0b`  |
| 1122   | No file  | `dfb7af9e8c0b`  |
| 1118   | No file  | `dfb7af9e8c0b`  |
| 1114   | No file  | `dfb7af9e8c0b`  |
| 1109   | No file  | `dfb7af9e8c0b`  |
| 1102   | No file  | `dfb7af9e8c0b`  |
| 1096   | No file  | `dfb7af9e8c0b`  |
| 1088   | No file  | `dfb7af9e8c0b`  |
| 1081   | No file  | `dfb7af9e8c0b`  |
| 1076   | No file  | `dfb7af9e8c0b`  |
| 1069   | No file  | `dfb7af9e8c0b`  |
| 1064   | No file  | `dfb7af9e8c0b`  |
| 1058   | No file  | `dfb7af9e8c0b`  |
| 1051   | No file  | `dfb7af9e8c0b`  |
| 1044   | No file  | `dfb7af9e8c0b`  |
| 1036   | No file  | `dfb7af9e8c0b`  |
| 1026   | No file  | `dfb7af9e8c0b`  |
| 1016   | No file  | `dfb7af9e8c0b`  |
| 1009   | No file  | `dfb7af9e8c0b`  |
| 1005   | No file  | `dfb7af9e8c0b`  |
| 1000   | No file  | `dfb7af9e8c0b`  |
| 998    | No file  | `dfb7af9e8c0b`  |
| 990    | No file  | `dfb7af9e8c0b`  |
| 979    | No file  | `dfb7af9e8c0b`  |
| 972    | No file  | `dfb7af9e8c0b`  |
| 963    | No file  | `dfb7af9e8c0b`  |
| 955    | No file  | `dfb7af9e8c0b`  |
| 946    | No file  | `dfb7af9e8c0b`  |
| 938    | No file  | `dfb7af9e8c0b`  |
| 927    | No file  | `dfb7af9e8c0b`  |
| 911    | No file  | `dfb7af9e8c0b`  |
| 904    | No file  | `dfb7af9e8c0b`  |
| 899    | No file  | `dfb7af9e8c0b`  |
| 894    | No file  | `dfb7af9e8c0b`  |
| 885    | No file  | `dfb7af9e8c0b`  |
| 879    | No file  | `dfb7af9e8c0b`  |
| 872    | No file  | `dfb7af9e8c0b`  |
| 864    | No file  | `dfb7af9e8c0b`  |
| 855    | No file  | `dfb7af9e8c0b`  |
| 853    | No file  | `dfb7af9e8c0b`  |
| 845    | No file  | `dfb7af9e8c0b`  |
| 837    | No file  | `dfb7af9e8c0b`  |
| 829    | No file  | `dfb7af9e8c0b`  |
| 822    | No file  | `dfb7af9e8c0b`  |
| 814    | No file  | `dfb7af9e8c0b`  |
| 805    | No file  | `dfb7af9e8c0b`  |
| 794    | No file  | `dfb7af9e8c0b`  |
| 787    | No file  | `dfb7af9e8c0b`  |
| 780    | No file  | `dfb7af9e8c0b`  |
| 771    | No file  | `dfb7af9e8c0b`  |
| 760    | No file  | `dfb7af9e8c0b`  |
| 748    | No file  | `dfb7af9e8c0b`  |
| 741    | No file  | `dfb7af9e8c0b`  |
| 736    | No file  | `dfb7af9e8c0b`  |
| 731    | No file  | `dfb7af9e8c0b`  |
| 723    | No file  | `dfb7af9e8c0b`  |
| 711    | No file  | `dfb7af9e8c0b`  |
| 707    | No file  | `dfb7af9e8c0b`  |
| 697    | No file  | `dfb7af9e8c0b`  |
| 689    | No file  | `dfb7af9e8c0b`  |
| 683    | No file  | `dfb7af9e8c0b`  |
| 678    | No file  | `dfb7af9e8c0b`  |
| 670    | No file  | `dfb7af9e8c0b`  |
| 661    | No file  | `dfb7af9e8c0b`  |
| 656    | No file  | `dfb7af9e8c0b`  |
| 652    | No file  | `dfb7af9e8c0b`  |
| 643    | No file  | `dfb7af9e8c0b`  |
| 637    | No file  | `dfb7af9e8c0b`  |
| 630    | No file  | `dfb7af9e8c0b`  |
| 627    | No file  | `dfb7af9e8c0b`  |
| 621    | No file  | `dfb7af9e8c0b`  |
| 617    | No file  | `dfb7af9e8c0b`  |
| 615    | No file  | `dfb7af9e8c0b`  |
| 606    | No file  | `dfb7af9e8c0b`  |
| 599    | No file  | `dfb7af9e8c0b`  |
| 592    | No file  | `dfb7af9e8c0b`  |
| 586    | No file  | `dfb7af9e8c0b`  |
| 577    | No file  | `dfb7af9e8c0b`  |
| 569    | No file  | `dfb7af9e8c0b`  |
| 561    | No file  | `dfb7af9e8c0b`  |
| 554    | No file  | `dfb7af9e8c0b`  |
| 542    | No file  | `dfb7af9e8c0b`  |
| 532    | No file  | `dfb7af9e8c0b`  |
| 531    | No file  | `dfb7af9e8c0b`  |
| 526    | No file  | `dfb7af9e8c0b`  |
| 521    | No file  | `dfb7af9e8c0b`  |
| 517    | No file  | `dfb7af9e8c0b`  |
| 510    | No file  | `dfb7af9e8c0b`  |
| 508    | No file  | `dfb7af9e8c0b`  |
| 504    | No file  | `dfb7af9e8c0b`  |
| 497    | No file  | `dfb7af9e8c0b`  |
| 491    | No file  | `dfb7af9e8c0b`  |
| 485    | No file  | `dfb7af9e8c0b`  |
| 478    | No file  | `dfb7af9e8c0b`  |
| 472    | No file  | `dfb7af9e8c0b`  |
| 466    | No file  | `dfb7af9e8c0b`  |
| 457    | No file  | `dfb7af9e8c0b`  |
| 452    | No file  | `dfb7af9e8c0b`  |
| 449    | No file  | `dfb7af9e8c0b`  |
| 435    | No file  | `dfb7af9e8c0b`  |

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

| Offset              | Type                           | Field             | Notes                                          |
| ------------------- | ------------------------------ | ----------------- | ---------------------------------------------- |
| `+0x00`             | char[4]                        | magic             | ASCII `PABR`                                   |
| `+0x04`             | u32                            | count             | Number of rows, `0` on every client            |
| `+0x08`             | Row[count]                     | rows              | See Row                                        |
| `rows+0x00`         | u32                            | unknown_row_count | Number of `unknown_rows`, `0` on every client  |
| `rows+0x04`         | Unknown Row[unknown_row_count] | unknown_rows      | See Unknown Row                                |
| `unknown_rows+0x00` | u32                            | unknown_tail_00   | `0` on every client                            |
| `unknown_rows+0x04` | i64                            | unknown_tail_04   | `0`                                            |
| `unknown_rows+0x0C` | i64                            | unknown_tail_0c   | `0`                                            |
| `unknown_rows+0x14` | i64                            | unknown_tail_14   | `0`                                            |
| `unknown_rows+0x1C` | String Table                   | string_table      | See String Table                               |
| `string_table+0x00` | u32                            | table_start       | Offset of the string table                     |
| `string_table+0x04` | u32                            | zero              | Always `0`                                     |

### Row (6 bytes)

| Offset  | Type | Field                       | Notes                                                   |
| ------- | ---- | --------------------------- | ------------------------------------------------------- |
| `+0x00` | u16  | territory_key               | [`territoryinfo.bss`](territoryinfo_bss.md) key         |
| `+0x02` | u32  | siege_territory_policy_point | Policy points of the territory                          |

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
sheet in a private server's `DataSheets.bexcel` on client 1784. The sheet has
nine rows, which the client file leaves out.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/siegeoption_tables.py`.

## Open Questions

### The Second List and the Tail

`unknown_rows` and the four tail fields are empty on every client. The
`SiegeTerritoryPolicyEtc` sheet of the same private server has the columns
`ReduceTaxRate`, `PolicyPossibleTime` and `VotePossibleTime`, but nothing
ties them to the four tail fields. The game code that reads the loaded values
would name them.
