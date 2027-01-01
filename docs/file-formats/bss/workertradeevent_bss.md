# `workertradeevent.bss` Format

## Purpose

What can happen to a worker trade company of older clients on the road: goods
break, prices or speed change, or the company finds an item. Each event has a
chance, an effect and a Korean sentence for the log.
[`workertradeeventnode.bss`](workertradeeventnode_bss.md) says at which node
an event can happen.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                   | Bytes | Records | Row bytes                 |
| ------ | ------------- | ---------------------- | ----- | ------- | ------------------------- |
| 2      | 805 and later | `workertradeevent.bss` | 7,630 | 81 Row  | 52                        |
| 1      | 435 to 794    | `workertradeevent.bss` | 8,550 | 81 Row  | 78 to 128, 106 on average |

| Layout | File                   | Known            | Unknown    |
| ------ | ---------------------- | ---------------- | ---------- |
| 2      | `workertradeevent.bss` | 7,630 B (100.0%) | 0 B (0.0%) |
| 1      | `workertradeevent.bss` | 8,550 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `6c0c1e00b59b`  |
| 3561   | No file  | `6c0c1e00b59b`  |
| 3537   | No file  | `6c0c1e00b59b`  |
| 3483   | No file  | `6c0c1e00b59b`  |
| 3482   | No file  | `6c0c1e00b59b`  |
| 3474   | No file  | `6c0c1e00b59b`  |
| 3473   | No file  | `6c0c1e00b59b`  |
| 3464   | No file  | `6c0c1e00b59b`  |
| 3458   | No file  | `6c0c1e00b59b`  |
| 3454   | No file  | `6c0c1e00b59b`  |
| 3444   | No file  | `6c0c1e00b59b`  |
| 3435   | No file  | `6c0c1e00b59b`  |
| 3426   | No file  | `6c0c1e00b59b`  |
| 3418   | No file  | `6c0c1e00b59b`  |
| 3412   | No file  | `6c0c1e00b59b`  |
| 3402   | No file  | `6c0c1e00b59b`  |
| 3396   | No file  | `6c0c1e00b59b`  |
| 3387   | No file  | `6c0c1e00b59b`  |
| 3381   | No file  | `6c0c1e00b59b`  |
| 3373   | No file  | `6c0c1e00b59b`  |
| 3364   | No file  | `6c0c1e00b59b`  |
| 3356   | No file  | `6c0c1e00b59b`  |
| 3349   | No file  | `6c0c1e00b59b`  |
| 3342   | No file  | `6c0c1e00b59b`  |
| 3335   | No file  | `6c0c1e00b59b`  |
| 3326   | No file  | `6c0c1e00b59b`  |
| 3321   | No file  | `6c0c1e00b59b`  |
| 3314   | No file  | `6c0c1e00b59b`  |
| 3303   | No file  | `6c0c1e00b59b`  |
| 3302   | No file  | `6c0c1e00b59b`  |
| 3293   | No file  | `6c0c1e00b59b`  |
| 3283   | No file  | `6c0c1e00b59b`  |
| 3275   | No file  | `6c0c1e00b59b`  |
| 3267   | No file  | `6c0c1e00b59b`  |
| 3258   | No file  | `6c0c1e00b59b`  |
| 3251   | No file  | `6c0c1e00b59b`  |
| 3242   | No file  | `6c0c1e00b59b`  |
| 3235   | No file  | `6c0c1e00b59b`  |
| 3229   | No file  | `6c0c1e00b59b`  |
| 3212   | No file  | `6c0c1e00b59b`  |
| 3203   | No file  | `6c0c1e00b59b`  |
| 3193   | No file  | `6c0c1e00b59b`  |
| 3186   | No file  | `6c0c1e00b59b`  |
| 3177   | No file  | `6c0c1e00b59b`  |
| 3169   | No file  | `6c0c1e00b59b`  |
| 3158   | No file  | `6c0c1e00b59b`  |
| 3151   | No file  | `6c0c1e00b59b`  |
| 3144   | Layout 2 | `6c0c1e00b59b`  |
| 3133   | Layout 2 | `6c0c1e00b59b`  |
| 3125   | Layout 2 | `6c0c1e00b59b`  |
| 3118   | Layout 2 | `6c0c1e00b59b`  |
| 3111   | Layout 2 | `6c0c1e00b59b`  |
| 3103   | Layout 2 | `6c0c1e00b59b`  |
| 3095   | Layout 2 | `6c0c1e00b59b`  |
| 3086   | Layout 2 | `6c0c1e00b59b`  |
| 3072   | Layout 2 | `6c0c1e00b59b`  |
| 3062   | Layout 2 | `6c0c1e00b59b`  |
| 3052   | Layout 2 | `6c0c1e00b59b`  |
| 3045   | Layout 2 | `6c0c1e00b59b`  |
| 3037   | Layout 2 | `6c0c1e00b59b`  |
| 3030   | Layout 2 | `6c0c1e00b59b`  |
| 3021   | Layout 2 | `6c0c1e00b59b`  |
| 3012   | Layout 2 | `6c0c1e00b59b`  |
| 3002   | Layout 2 | `6c0c1e00b59b`  |
| 2995   | Layout 2 | `6c0c1e00b59b`  |
| 2987   | Layout 2 | `6c0c1e00b59b`  |
| 2978   | Layout 2 | `6c0c1e00b59b`  |
| 2970   | Layout 2 | `6c0c1e00b59b`  |
| 2959   | Layout 2 | `6c0c1e00b59b`  |
| 2951   | Layout 2 | `6c0c1e00b59b`  |
| 2942   | Layout 2 | `6c0c1e00b59b`  |
| 2935   | Layout 2 | `6c0c1e00b59b`  |
| 2932   | Layout 2 | `6c0c1e00b59b`  |
| 2923   | Layout 2 | `6c0c1e00b59b`  |
| 2919   | Layout 2 | `6c0c1e00b59b`  |
| 2907   | Layout 2 | `6c0c1e00b59b`  |
| 2900   | Layout 2 | `6c0c1e00b59b`  |
| 2891   | Layout 2 | `6c0c1e00b59b`  |
| 2882   | Layout 2 | `6c0c1e00b59b`  |
| 2872   | Layout 2 | `6c0c1e00b59b`  |
| 2863   | Layout 2 | `6c0c1e00b59b`  |
| 2855   | Layout 2 | `6c0c1e00b59b`  |
| 2849   | Layout 2 | `6c0c1e00b59b`  |
| 2844   | Layout 2 | `6c0c1e00b59b`  |
| 2834   | Layout 2 | `6c0c1e00b59b`  |
| 2825   | Layout 2 | `6c0c1e00b59b`  |
| 2819   | Layout 2 | `6c0c1e00b59b`  |
| 2811   | Layout 2 | `6c0c1e00b59b`  |
| 2803   | Layout 2 | `6c0c1e00b59b`  |
| 2794   | Layout 2 | `6c0c1e00b59b`  |
| 2783   | Layout 2 | `6c0c1e00b59b`  |
| 2774   | Layout 2 | `6c0c1e00b59b`  |
| 2765   | Layout 2 | `6c0c1e00b59b`  |
| 2756   | Layout 2 | `6c0c1e00b59b`  |
| 2750   | Layout 2 | `6c0c1e00b59b`  |
| 2743   | Layout 2 | `6c0c1e00b59b`  |
| 2736   | Layout 2 | `6c0c1e00b59b`  |
| 2726   | Layout 2 | `6c0c1e00b59b`  |
| 2717   | Layout 2 | `6c0c1e00b59b`  |
| 2709   | Layout 2 | `6c0c1e00b59b`  |
| 2703   | Layout 2 | `6c0c1e00b59b`  |
| 2695   | Layout 2 | `6c0c1e00b59b`  |
| 2684   | Layout 2 | `6c0c1e00b59b`  |
| 2672   | Layout 2 | `6c0c1e00b59b`  |
| 2665   | Layout 2 | `6c0c1e00b59b`  |
| 2657   | Layout 2 | `6c0c1e00b59b`  |
| 2649   | Layout 2 | `6c0c1e00b59b`  |
| 2644   | Layout 2 | `6c0c1e00b59b`  |
| 2637   | Layout 2 | `6c0c1e00b59b`  |
| 2629   | Layout 2 | `6c0c1e00b59b`  |
| 2619   | Layout 2 | `6c0c1e00b59b`  |
| 2612   | Layout 2 | `6c0c1e00b59b`  |
| 2606   | Layout 2 | `6c0c1e00b59b`  |
| 2602   | Layout 2 | `6c0c1e00b59b`  |
| 2601   | Layout 2 | `6c0c1e00b59b`  |
| 2592   | Layout 2 | `6c0c1e00b59b`  |
| 2583   | Layout 2 | `6c0c1e00b59b`  |
| 2575   | Layout 2 | `6c0c1e00b59b`  |
| 2567   | Layout 2 | `6c0c1e00b59b`  |
| 2560   | Layout 2 | `6c0c1e00b59b`  |
| 2553   | Layout 2 | `6c0c1e00b59b`  |
| 2545   | Layout 2 | `6c0c1e00b59b`  |
| 2538   | Layout 2 | `6c0c1e00b59b`  |
| 2529   | Layout 2 | `6c0c1e00b59b`  |
| 2519   | Layout 2 | `6c0c1e00b59b`  |
| 2513   | Layout 2 | `6c0c1e00b59b`  |
| 2510   | Layout 2 | `6c0c1e00b59b`  |
| 2507   | Layout 2 | `6c0c1e00b59b`  |
| 2503   | Layout 2 | `6c0c1e00b59b`  |
| 2498   | Layout 2 | `6c0c1e00b59b`  |
| 2492   | Layout 2 | `6c0c1e00b59b`  |
| 2487   | Layout 2 | `6c0c1e00b59b`  |
| 2480   | Layout 2 | `6c0c1e00b59b`  |
| 2474   | Layout 2 | `6c0c1e00b59b`  |
| 2468   | Layout 2 | `6c0c1e00b59b`  |
| 2460   | Layout 2 | `6c0c1e00b59b`  |
| 2453   | Layout 2 | `6c0c1e00b59b`  |
| 2444   | Layout 2 | `6c0c1e00b59b`  |
| 2438   | Layout 2 | `6c0c1e00b59b`  |
| 2434   | Layout 2 | `6c0c1e00b59b`  |
| 2429   | Layout 2 | `6c0c1e00b59b`  |
| 2421   | Layout 2 | `6c0c1e00b59b`  |
| 2414   | Layout 2 | `6c0c1e00b59b`  |
| 2407   | Layout 2 | `6c0c1e00b59b`  |
| 2401   | Layout 2 | `6c0c1e00b59b`  |
| 2397   | Layout 2 | `6c0c1e00b59b`  |
| 2393   | Layout 2 | `6c0c1e00b59b`  |
| 2384   | Layout 2 | `6c0c1e00b59b`  |
| 2378   | Layout 2 | `6c0c1e00b59b`  |
| 2372   | Layout 2 | `6c0c1e00b59b`  |
| 2358   | Layout 2 | `6c0c1e00b59b`  |
| 2352   | Layout 2 | `6c0c1e00b59b`  |
| 2347   | Layout 2 | `6c0c1e00b59b`  |
| 2343   | Layout 2 | `6c0c1e00b59b`  |
| 2335   | Layout 2 | `6c0c1e00b59b`  |
| 2327   | Layout 2 | `6c0c1e00b59b`  |
| 2324   | Layout 2 | `6c0c1e00b59b`  |
| 2319   | Layout 2 | `6c0c1e00b59b`  |
| 2313   | Layout 2 | `6c0c1e00b59b`  |
| 2308   | Layout 2 | `6c0c1e00b59b`  |
| 2302   | Layout 2 | `6c0c1e00b59b`  |
| 2295   | Layout 2 | `6c0c1e00b59b`  |
| 2290   | Layout 2 | `6c0c1e00b59b`  |
| 2284   | Layout 2 | `6c0c1e00b59b`  |
| 2276   | Layout 2 | `6c0c1e00b59b`  |
| 2269   | Layout 2 | `6c0c1e00b59b`  |
| 2259   | Layout 2 | `6c0c1e00b59b`  |
| 2250   | Layout 2 | `6c0c1e00b59b`  |
| 2243   | Layout 2 | `6c0c1e00b59b`  |
| 2235   | Layout 2 | `6c0c1e00b59b`  |
| 2229   | Layout 2 | `6c0c1e00b59b`  |
| 2224   | Layout 2 | `6c0c1e00b59b`  |
| 2218   | Layout 2 | `6c0c1e00b59b`  |
| 2215   | Layout 2 | `6c0c1e00b59b`  |
| 2207   | Layout 2 | `6c0c1e00b59b`  |
| 2203   | Layout 2 | `6c0c1e00b59b`  |
| 2196   | Layout 2 | `6c0c1e00b59b`  |
| 2192   | Layout 2 | `6c0c1e00b59b`  |
| 2189   | Layout 2 | `6c0c1e00b59b`  |
| 2183   | Layout 2 | `6c0c1e00b59b`  |
| 2179   | Layout 2 | `6c0c1e00b59b`  |
| 2171   | Layout 2 | `6c0c1e00b59b`  |
| 2163   | Layout 2 | `6c0c1e00b59b`  |
| 2156   | Layout 2 | `6c0c1e00b59b`  |
| 2151   | Layout 2 | `6c0c1e00b59b`  |
| 2147   | Layout 2 | `6c0c1e00b59b`  |
| 2142   | Layout 2 | `6c0c1e00b59b`  |
| 2138   | Layout 2 | `6c0c1e00b59b`  |
| 2134   | Layout 2 | `6c0c1e00b59b`  |
| 2130   | Layout 2 | `6c0c1e00b59b`  |
| 2122   | Layout 2 | `6c0c1e00b59b`  |
| 2107   | Layout 2 | `6c0c1e00b59b`  |
| 2098   | Layout 2 | `6c0c1e00b59b`  |
| 2089   | Layout 2 | `6c0c1e00b59b`  |
| 2081   | Layout 2 | `6c0c1e00b59b`  |
| 2073   | Layout 2 | `6c0c1e00b59b`  |
| 2067   | Layout 2 | `6c0c1e00b59b`  |
| 2063   | Layout 2 | `6c0c1e00b59b`  |
| 2059   | Layout 2 | `6c0c1e00b59b`  |
| 2052   | Layout 2 | `6c0c1e00b59b`  |
| 2044   | Layout 2 | `6c0c1e00b59b`  |
| 2039   | Layout 2 | `6c0c1e00b59b`  |
| 2032   | Layout 2 | `6c0c1e00b59b`  |
| 2025   | Layout 2 | `6c0c1e00b59b`  |
| 2011   | Layout 2 | `6c0c1e00b59b`  |
| 2005   | Layout 2 | `6c0c1e00b59b`  |
| 2000   | Layout 2 | `6c0c1e00b59b`  |
| 1996   | Layout 2 | `6c0c1e00b59b`  |
| 1991   | Layout 2 | `6c0c1e00b59b`  |
| 1985   | Layout 2 | `6c0c1e00b59b`  |
| 1980   | Layout 2 | `6c0c1e00b59b`  |
| 1969   | Layout 2 | `6c0c1e00b59b`  |
| 1964   | Layout 2 | `6c0c1e00b59b`  |
| 1958   | Layout 2 | `6c0c1e00b59b`  |
| 1950   | Layout 2 | `6c0c1e00b59b`  |
| 1945   | Layout 2 | `6c0c1e00b59b`  |
| 1937   | Layout 2 | `6c0c1e00b59b`  |
| 1933   | Layout 2 | `6c0c1e00b59b`  |
| 1927   | Layout 2 | `6c0c1e00b59b`  |
| 1921   | Layout 2 | `6c0c1e00b59b`  |
| 1914   | Layout 2 | `6c0c1e00b59b`  |
| 1908   | Layout 2 | `6c0c1e00b59b`  |
| 1897   | Layout 2 | `6c0c1e00b59b`  |
| 1892   | Layout 2 | `6c0c1e00b59b`  |
| 1886   | Layout 2 | `6c0c1e00b59b`  |
| 1881   | Layout 2 | `6c0c1e00b59b`  |
| 1871   | Layout 2 | `6c0c1e00b59b`  |
| 1866   | Layout 2 | `6c0c1e00b59b`  |
| 1862   | Layout 2 | `6c0c1e00b59b`  |
| 1854   | Layout 2 | `6c0c1e00b59b`  |
| 1846   | Layout 2 | `6c0c1e00b59b`  |
| 1838   | Layout 2 | `6c0c1e00b59b`  |
| 1832   | Layout 2 | `6c0c1e00b59b`  |
| 1826   | Layout 2 | `6c0c1e00b59b`  |
| 1822   | Layout 2 | `6c0c1e00b59b`  |
| 1818   | Layout 2 | `6c0c1e00b59b`  |
| 1804   | Layout 2 | `6c0c1e00b59b`  |
| 1794   | Layout 2 | `6c0c1e00b59b`  |
| 1790   | Layout 2 | `6c0c1e00b59b`  |
| 1784   | Layout 2 | `6c0c1e00b59b`  |
| 1774   | Layout 2 | `6c0c1e00b59b`  |
| 1771   | Layout 2 | `6c0c1e00b59b`  |
| 1762   | Layout 2 | `6c0c1e00b59b`  |
| 1759   | Layout 2 | `6c0c1e00b59b`  |
| 1754   | Layout 2 | `6c0c1e00b59b`  |
| 1749   | Layout 2 | `6c0c1e00b59b`  |
| 1743   | Layout 2 | `6c0c1e00b59b`  |
| 1737   | Layout 2 | `6c0c1e00b59b`  |
| 1731   | Layout 2 | `6c0c1e00b59b`  |
| 1725   | Layout 2 | `6c0c1e00b59b`  |
| 1717   | Layout 2 | `6c0c1e00b59b`  |
| 1710   | Layout 2 | `6c0c1e00b59b`  |
| 1704   | Layout 2 | `6c0c1e00b59b`  |
| 1698   | Layout 2 | `6c0c1e00b59b`  |
| 1690   | Layout 2 | `6c0c1e00b59b`  |
| 1685   | Layout 2 | `6c0c1e00b59b`  |
| 1680   | Layout 2 | `6c0c1e00b59b`  |
| 1674   | Layout 2 | `6c0c1e00b59b`  |
| 1668   | Layout 2 | `6c0c1e00b59b`  |
| 1659   | Layout 2 | `6c0c1e00b59b`  |
| 1649   | Layout 2 | `6c0c1e00b59b`  |
| 1642   | Layout 2 | `6c0c1e00b59b`  |
| 1636   | Layout 2 | `6c0c1e00b59b`  |
| 1628   | Layout 2 | `6c0c1e00b59b`  |
| 1622   | Layout 2 | `6c0c1e00b59b`  |
| 1614   | Layout 2 | `6c0c1e00b59b`  |
| 1608   | Layout 2 | `6c0c1e00b59b`  |
| 1602   | Layout 2 | `6c0c1e00b59b`  |
| 1598   | Layout 2 | `6c0c1e00b59b`  |
| 1594   | Layout 2 | `6c0c1e00b59b`  |
| 1590   | Layout 2 | `6c0c1e00b59b`  |
| 1587   | Layout 2 | `6c0c1e00b59b`  |
| 1584   | Layout 2 | `6c0c1e00b59b`  |
| 1579   | Layout 2 | `6c0c1e00b59b`  |
| 1572   | Layout 2 | `6c0c1e00b59b`  |
| 1565   | Layout 2 | `6c0c1e00b59b`  |
| 1559   | Layout 2 | `6c0c1e00b59b`  |
| 1554   | Layout 2 | `6c0c1e00b59b`  |
| 1547   | Layout 2 | `6c0c1e00b59b`  |
| 1537   | Layout 2 | `6c0c1e00b59b`  |
| 1529   | Layout 2 | `6c0c1e00b59b`  |
| 1524   | Layout 2 | `6c0c1e00b59b`  |
| 1519   | Layout 2 | `6c0c1e00b59b`  |
| 1509   | Layout 2 | `6c0c1e00b59b`  |
| 1506   | Layout 2 | `6c0c1e00b59b`  |
| 1504   | Layout 2 | `6c0c1e00b59b`  |
| 1500   | Layout 2 | `6c0c1e00b59b`  |
| 1493   | Layout 2 | `6c0c1e00b59b`  |
| 1489   | Layout 2 | `6c0c1e00b59b`  |
| 1485   | Layout 2 | `6c0c1e00b59b`  |
| 1481   | Layout 2 | `6c0c1e00b59b`  |
| 1474   | Layout 2 | `6c0c1e00b59b`  |
| 1466   | Layout 2 | `6c0c1e00b59b`  |
| 1462   | Layout 2 | `6c0c1e00b59b`  |
| 1459   | Layout 2 | `6c0c1e00b59b`  |
| 1453   | Layout 2 | `6c0c1e00b59b`  |
| 1450   | Layout 2 | `6c0c1e00b59b`  |
| 1445   | Layout 2 | `6c0c1e00b59b`  |
| 1439   | Layout 2 | `6c0c1e00b59b`  |
| 1433   | Layout 2 | `6c0c1e00b59b`  |
| 1430   | Layout 2 | `6c0c1e00b59b`  |
| 1426   | Layout 2 | `6c0c1e00b59b`  |
| 1421   | Layout 2 | `6c0c1e00b59b`  |
| 1417   | Layout 2 | `6c0c1e00b59b`  |
| 1416   | Layout 2 | `6c0c1e00b59b`  |
| 1409   | Layout 2 | `6c0c1e00b59b`  |
| 1405   | Layout 2 | `6c0c1e00b59b`  |
| 1401   | Layout 2 | `6c0c1e00b59b`  |
| 1396   | Layout 2 | `6c0c1e00b59b`  |
| 1391   | Layout 2 | `6c0c1e00b59b`  |
| 1390   | Layout 2 | `6c0c1e00b59b`  |
| 1386   | Layout 2 | `6c0c1e00b59b`  |
| 1381   | Layout 2 | `6c0c1e00b59b`  |
| 1379   | Layout 2 | `6c0c1e00b59b`  |
| 1372   | Layout 2 | `6c0c1e00b59b`  |
| 1366   | Layout 2 | `6c0c1e00b59b`  |
| 1364   | Layout 2 | `6c0c1e00b59b`  |
| 1363   | Layout 2 | `6c0c1e00b59b`  |
| 1360   | Layout 2 | `6c0c1e00b59b`  |
| 1358   | Layout 2 | `6c0c1e00b59b`  |
| 1355   | Layout 2 | `6c0c1e00b59b`  |
| 1351   | Layout 2 | `6c0c1e00b59b`  |
| 1348   | Layout 2 | `6c0c1e00b59b`  |
| 1346   | Layout 2 | `6c0c1e00b59b`  |
| 1341   | Layout 2 | `6c0c1e00b59b`  |
| 1340   | Layout 2 | `6c0c1e00b59b`  |
| 1338   | Layout 2 | `6c0c1e00b59b`  |
| 1335   | Layout 2 | `6c0c1e00b59b`  |
| 1333   | Layout 2 | `6c0c1e00b59b`  |
| 1329   | Layout 2 | `6c0c1e00b59b`  |
| 1327   | Layout 2 | `6c0c1e00b59b`  |
| 1324   | Layout 2 | `6c0c1e00b59b`  |
| 1321   | Layout 2 | `6c0c1e00b59b`  |
| 1319   | Layout 2 | `6c0c1e00b59b`  |
| 1318   | Layout 2 | `6c0c1e00b59b`  |
| 1316   | Layout 2 | `6c0c1e00b59b`  |
| 1313   | Layout 2 | `6c0c1e00b59b`  |
| 1311   | Layout 2 | `6c0c1e00b59b`  |
| 1309   | Layout 2 | `6c0c1e00b59b`  |
| 1304   | Layout 2 | `6c0c1e00b59b`  |
| 1292   | Layout 2 | `6c0c1e00b59b`  |
| 1286   | Layout 2 | `6c0c1e00b59b`  |
| 1280   | Layout 2 | `6c0c1e00b59b`  |
| 1276   | Layout 2 | `6c0c1e00b59b`  |
| 1267   | Layout 2 | `6c0c1e00b59b`  |
| 1261   | Layout 2 | `6c0c1e00b59b`  |
| 1256   | Layout 2 | `6c0c1e00b59b`  |
| 1250   | Layout 2 | `6c0c1e00b59b`  |
| 1246   | Layout 2 | `6c0c1e00b59b`  |
| 1239   | Layout 2 | `6c0c1e00b59b`  |
| 1230   | Layout 2 | `6c0c1e00b59b`  |
| 1226   | Layout 2 | `6c0c1e00b59b`  |
| 1220   | Layout 2 | `6c0c1e00b59b`  |
| 1217   | Layout 2 | `6c0c1e00b59b`  |
| 1211   | Layout 2 | `6c0c1e00b59b`  |
| 1210   | Layout 2 | `6c0c1e00b59b`  |
| 1208   | Layout 2 | `6c0c1e00b59b`  |
| 1203   | Layout 2 | `6c0c1e00b59b`  |
| 1197   | Layout 2 | `6c0c1e00b59b`  |
| 1194   | Layout 2 | `6c0c1e00b59b`  |
| 1192   | Layout 2 | `6c0c1e00b59b`  |
| 1187   | Layout 2 | `6c0c1e00b59b`  |
| 1183   | Layout 2 | `6c0c1e00b59b`  |
| 1177   | Layout 2 | `6c0c1e00b59b`  |
| 1173   | Layout 2 | `6c0c1e00b59b`  |
| 1167   | Layout 2 | `6c0c1e00b59b`  |
| 1164   | Layout 2 | `6c0c1e00b59b`  |
| 1156   | Layout 2 | `6c0c1e00b59b`  |
| 1149   | Layout 2 | `6c0c1e00b59b`  |
| 1144   | Layout 2 | `6c0c1e00b59b`  |
| 1137   | Layout 2 | `6c0c1e00b59b`  |
| 1132   | Layout 2 | `6c0c1e00b59b`  |
| 1127   | Layout 2 | `6c0c1e00b59b`  |
| 1122   | Layout 2 | `6c0c1e00b59b`  |
| 1118   | Layout 2 | `6c0c1e00b59b`  |
| 1114   | Layout 2 | `6c0c1e00b59b`  |
| 1109   | Layout 2 | `6c0c1e00b59b`  |
| 1102   | Layout 2 | `6c0c1e00b59b`  |
| 1096   | Layout 2 | `6c0c1e00b59b`  |
| 1088   | Layout 2 | `6c0c1e00b59b`  |
| 1081   | Layout 2 | `6c0c1e00b59b`  |
| 1076   | Layout 2 | `6c0c1e00b59b`  |
| 1069   | Layout 2 | `6c0c1e00b59b`  |
| 1064   | Layout 2 | `6c0c1e00b59b`  |
| 1058   | Layout 2 | `6c0c1e00b59b`  |
| 1051   | Layout 2 | `6c0c1e00b59b`  |
| 1044   | Layout 2 | `6c0c1e00b59b`  |
| 1036   | Layout 2 | `6c0c1e00b59b`  |
| 1026   | Layout 2 | `6c0c1e00b59b`  |
| 1016   | Layout 2 | `6c0c1e00b59b`  |
| 1009   | Layout 2 | `6c0c1e00b59b`  |
| 1005   | Layout 2 | `6c0c1e00b59b`  |
| 1000   | Layout 2 | `6c0c1e00b59b`  |
| 998    | Layout 2 | `6c0c1e00b59b`  |
| 990    | Layout 2 | `6c0c1e00b59b`  |
| 979    | Layout 2 | `6c0c1e00b59b`  |
| 972    | Layout 2 | `6c0c1e00b59b`  |
| 963    | Layout 2 | `6c0c1e00b59b`  |
| 955    | Layout 2 | `6c0c1e00b59b`  |
| 946    | Layout 2 | `6c0c1e00b59b`  |
| 938    | Layout 2 | `6c0c1e00b59b`  |
| 927    | Layout 2 | `6c0c1e00b59b`  |
| 911    | Layout 2 | `6c0c1e00b59b`  |
| 904    | Layout 2 | `6c0c1e00b59b`  |
| 899    | Layout 2 | `6c0c1e00b59b`  |
| 894    | Layout 2 | `6c0c1e00b59b`  |
| 885    | Layout 2 | `6c0c1e00b59b`  |
| 879    | Layout 2 | `6c0c1e00b59b`  |
| 872    | Layout 2 | `6c0c1e00b59b`  |
| 864    | Layout 2 | `6c0c1e00b59b`  |
| 855    | Layout 2 | `6c0c1e00b59b`  |
| 853    | Layout 2 | `6c0c1e00b59b`  |
| 845    | Layout 2 | `6c0c1e00b59b`  |
| 837    | Layout 2 | `6c0c1e00b59b`  |
| 829    | Layout 2 | `6c0c1e00b59b`  |
| 822    | Layout 2 | `6c0c1e00b59b`  |
| 814    | Layout 2 | `6c0c1e00b59b`  |
| 805    | Layout 2 | `6c0c1e00b59b`  |
| 794    | Layout 1 | `6c0c1e00b59b`  |
| 787    | Layout 1 | `6c0c1e00b59b`  |
| 780    | Layout 1 | `6c0c1e00b59b`  |
| 771    | Layout 1 | `6c0c1e00b59b`  |
| 760    | Layout 1 | `6c0c1e00b59b`  |
| 748    | Layout 1 | `6c0c1e00b59b`  |
| 741    | Layout 1 | `6c0c1e00b59b`  |
| 736    | Layout 1 | `6c0c1e00b59b`  |
| 731    | Layout 1 | `6c0c1e00b59b`  |
| 723    | Layout 1 | `6c0c1e00b59b`  |
| 711    | Layout 1 | `6c0c1e00b59b`  |
| 707    | Layout 1 | `6c0c1e00b59b`  |
| 697    | Layout 1 | `6c0c1e00b59b`  |
| 689    | Layout 1 | `6c0c1e00b59b`  |
| 683    | Layout 1 | `6c0c1e00b59b`  |
| 678    | Layout 1 | `6c0c1e00b59b`  |
| 670    | Layout 1 | `6c0c1e00b59b`  |
| 661    | Layout 1 | `6c0c1e00b59b`  |
| 656    | Layout 1 | `6c0c1e00b59b`  |
| 652    | Layout 1 | `6c0c1e00b59b`  |
| 643    | Layout 1 | `6c0c1e00b59b`  |
| 637    | Layout 1 | `6c0c1e00b59b`  |
| 630    | Layout 1 | `6c0c1e00b59b`  |
| 627    | Layout 1 | `6c0c1e00b59b`  |
| 621    | Layout 1 | `6c0c1e00b59b`  |
| 617    | Layout 1 | `6c0c1e00b59b`  |
| 615    | Layout 1 | `6c0c1e00b59b`  |
| 606    | Layout 1 | `6c0c1e00b59b`  |
| 599    | Layout 1 | `6c0c1e00b59b`  |
| 592    | Layout 1 | `6c0c1e00b59b`  |
| 586    | Layout 1 | `6c0c1e00b59b`  |
| 577    | Layout 1 | `6c0c1e00b59b`  |
| 569    | Layout 1 | `6c0c1e00b59b`  |
| 561    | Layout 1 | `6c0c1e00b59b`  |
| 554    | Layout 1 | `6c0c1e00b59b`  |
| 542    | Layout 1 | `6c0c1e00b59b`  |
| 532    | Layout 1 | `6c0c1e00b59b`  |
| 531    | Layout 1 | `6c0c1e00b59b`  |
| 526    | Layout 1 | `6c0c1e00b59b`  |
| 521    | Layout 1 | `6c0c1e00b59b`  |
| 517    | Layout 1 | `6c0c1e00b59b`  |
| 510    | Layout 1 | `6c0c1e00b59b`  |
| 508    | Layout 1 | `6c0c1e00b59b`  |
| 504    | Layout 1 | `6c0c1e00b59b`  |
| 497    | Layout 1 | `6c0c1e00b59b`  |
| 491    | Layout 1 | `6c0c1e00b59b`  |
| 485    | Layout 1 | `6c0c1e00b59b`  |
| 478    | Layout 1 | `6c0c1e00b59b`  |
| 472    | Layout 1 | `6c0c1e00b59b`  |
| 466    | Layout 1 | `6c0c1e00b59b`  |
| 457    | Layout 1 | `6c0c1e00b59b`  |
| 452    | Layout 1 | `6c0c1e00b59b`  |
| 449    | Layout 1 | `6c0c1e00b59b`  |
| 435    | Layout 1 | `6c0c1e00b59b`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type         | Field              | Notes                             |
| ------------------- | ------------ | ------------------ | --------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                      |
| `+0x04`             | u32          | count              | Number of events                  |
| `+0x08`             | Row[count]   | rows               | See Row                           |
| `rows+0x00`         | String Table | string_table       | See String Table                  |
| `string_table+0x00` | u32          | string_table_start | Absolute offset of `string_count` |
| `string_table+0x04` | u32          | zero               | Always `0`                        |

### Row (52 bytes)

| Offset  | Type | Field           | Notes                                   |
| ------- | ---- | --------------- | --------------------------------------- |
| `+0x00` | u32  | event_key       | `1` to `85` with gaps (client 1784)     |
| `+0x04` | u32  | event_type      | `1` to `7`, see Event Types             |
| `+0x08` | u32  | event_rate      | Chance of the event, `1,000,000` = 100% |
| `+0x0C` | i64  | event_value_1   | Depends on `event_type`                 |
| `+0x14` | i64  | event_value_2   | Set for types `1` and `7` only          |
| `+0x1C` | i64  | event_value_3   | `0` on every row (client 1784)          |
| `+0x24` | i64  | event_value_4   | `0` on every row (client 1784)          |
| `+0x2C` | u32  | description_ref | String table index of the Korean text   |
| `+0x30` | u32  | event_key_dup   | Equals `event_key`                      |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes             |
| ------- | ------------------ | ------------ | ----------------- |
| `+0x00` | u32                | string_count | Number of strings |
| `+0x04` | pstr[string_count] | strings      | The descriptions  |

## Layout 1

Only the framing and the way a text is stored differ from Layout 2: the rows start
after the count, and each text is written into its row.

### File Layout

No `PABR` magic, no string table and no trailer.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 56 bytes + description)

| Offset                | Type  | Field          | Notes       |
| --------------------- | ----- | -------------- | ----------- |
| `+0x00`               | u32   | event_key      |             |
| `+0x04`               | u32   | event_type     |             |
| `+0x08`               | u32   | event_rate     |             |
| `+0x0C`               | i64   | event_value_1  |             |
| `+0x14`               | i64   | event_value_2  |             |
| `+0x1C`               | i64   | event_value_3  |             |
| `+0x24`               | i64   | event_value_4  |             |
| `+0x2C`               | str16 | description_kr | Korean text |
| `description_kr+0x00` | u32   | event_key_dup  |             |

## Event Types

The meanings are the developer comments on the `EventType`, `EventValue1` and
`EventValue2` columns of the source sheet. Rates are on the
`1,000,000` = 100% scale.

| `event_type` | Rows (client 1784) | Meaning                   | event_value_1                                  | event_value_2                             |
| ------------ | ------------------ | ------------------------- | ---------------------------------------------- | ----------------------------------------- |
| `1`          | 16                 | Goods break               | Chance to break, rolled for every kind of item | Highest share of the count that can break |
| `2`          | 10                 | Trade item prices go up   | Rate                                           | `0`                                       |
| `3`          | 10                 | Speed goes up             | Rate                                           | `0`                                       |
| `4`          | 6                  | The company gets money    | Amount                                         | `0`                                       |
| `5`          | 10                 | Trade item prices go down | Rate                                           | `0`                                       |
| `6`          | 10                 | Speed goes down           | Rate                                           | `0`                                       |
| `7`          | 19                 | The company gains an item | Item ID                                        | Highest count gained                      |

## Field Names

The names are the columns of the `TradeEvent_Table` sheet of the version 1784
server datasheets. All 81 rows of client 1784 equal the sheet in every column.
Helper columns in the source sheet write the rates out: `EventRate` `350000` is
`0.35`, `EventValue1` `500000` is `0.5` and `EventValue2` `300000` is `0.3`.

## Notes

- The 19 events of type `7` give one Silver (item `1`) on client 1784. On
  clients up to 466 they give other items, `11607` for event `67`.
- I found no LOC type with the descriptions, so the handler shows the Korean
  ones.

## Open Questions

### What the Last Two Values Hold

`event_value_3` and `event_value_4` are `0` on every row of client 1784, and
the source sheet has no comment on them.
