# `fusion.dbss` Format

## Purpose

The items a campfire of older clients can burn: per item what comes out of it
and the handler that changes the fire. On client 1784 the 79 items are
elixirs, resistance enhancers and paste baits. Companion `fusionoffset.dbss`
lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                | Bytes | Records       | Row bytes               |
| ------ | -------------- | ------------------- | ----- | ------------- | ----------------------- |
| 1      | 1276 and later | `fusion.dbss`       | 4,326 | 77 Row        | 52 to 64, 56 on average |
| 1      | 1276 and later | `fusionoffset.dbss` | 1,236 | 77 Offset Row | 16                      |

| Layout | File                | Known            | Unknown    |
| ------ | ------------------- | ---------------- | ---------- |
| 1      | `fusion.dbss`       | 4,326 B (100.0%) | 0 B (0.0%) |
| 1      | `fusionoffset.dbss` | 1,236 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `d1ad1ebec4a2`  |
| 3561   | No file  | `d1ad1ebec4a2`  |
| 3537   | No file  | `d1ad1ebec4a2`  |
| 3483   | No file  | `d1ad1ebec4a2`  |
| 3482   | No file  | `d1ad1ebec4a2`  |
| 3474   | No file  | `d1ad1ebec4a2`  |
| 3473   | No file  | `d1ad1ebec4a2`  |
| 3464   | No file  | `d1ad1ebec4a2`  |
| 3458   | No file  | `d1ad1ebec4a2`  |
| 3454   | No file  | `d1ad1ebec4a2`  |
| 3444   | No file  | `d1ad1ebec4a2`  |
| 3435   | No file  | `d1ad1ebec4a2`  |
| 3426   | No file  | `d1ad1ebec4a2`  |
| 3418   | No file  | `d1ad1ebec4a2`  |
| 3412   | No file  | `d1ad1ebec4a2`  |
| 3402   | No file  | `d1ad1ebec4a2`  |
| 3396   | No file  | `d1ad1ebec4a2`  |
| 3387   | No file  | `d1ad1ebec4a2`  |
| 3381   | No file  | `d1ad1ebec4a2`  |
| 3373   | No file  | `d1ad1ebec4a2`  |
| 3364   | No file  | `d1ad1ebec4a2`  |
| 3356   | No file  | `d1ad1ebec4a2`  |
| 3349   | No file  | `d1ad1ebec4a2`  |
| 3342   | No file  | `d1ad1ebec4a2`  |
| 3335   | No file  | `d1ad1ebec4a2`  |
| 3326   | No file  | `d1ad1ebec4a2`  |
| 3321   | No file  | `d1ad1ebec4a2`  |
| 3314   | No file  | `d1ad1ebec4a2`  |
| 3303   | No file  | `d1ad1ebec4a2`  |
| 3302   | No file  | `d1ad1ebec4a2`  |
| 3293   | No file  | `d1ad1ebec4a2`  |
| 3283   | No file  | `d1ad1ebec4a2`  |
| 3275   | No file  | `d1ad1ebec4a2`  |
| 3267   | No file  | `d1ad1ebec4a2`  |
| 3258   | No file  | `d1ad1ebec4a2`  |
| 3251   | No file  | `d1ad1ebec4a2`  |
| 3242   | No file  | `d1ad1ebec4a2`  |
| 3235   | No file  | `d1ad1ebec4a2`  |
| 3229   | No file  | `d1ad1ebec4a2`  |
| 3212   | No file  | `d1ad1ebec4a2`  |
| 3203   | No file  | `d1ad1ebec4a2`  |
| 3193   | No file  | `d1ad1ebec4a2`  |
| 3186   | No file  | `d1ad1ebec4a2`  |
| 3177   | No file  | `d1ad1ebec4a2`  |
| 3169   | No file  | `d1ad1ebec4a2`  |
| 3158   | No file  | `d1ad1ebec4a2`  |
| 3151   | No file  | `d1ad1ebec4a2`  |
| 3144   | No file  | `d1ad1ebec4a2`  |
| 3133   | No file  | `d1ad1ebec4a2`  |
| 3125   | No file  | `d1ad1ebec4a2`  |
| 3118   | No file  | `d1ad1ebec4a2`  |
| 3111   | No file  | `d1ad1ebec4a2`  |
| 3103   | No file  | `d1ad1ebec4a2`  |
| 3095   | No file  | `d1ad1ebec4a2`  |
| 3086   | No file  | `d1ad1ebec4a2`  |
| 3072   | No file  | `d1ad1ebec4a2`  |
| 3062   | No file  | `d1ad1ebec4a2`  |
| 3052   | No file  | `d1ad1ebec4a2`  |
| 3045   | No file  | `d1ad1ebec4a2`  |
| 3037   | No file  | `d1ad1ebec4a2`  |
| 3030   | No file  | `d1ad1ebec4a2`  |
| 3021   | No file  | `d1ad1ebec4a2`  |
| 3012   | No file  | `d1ad1ebec4a2`  |
| 3002   | No file  | `d1ad1ebec4a2`  |
| 2995   | No file  | `d1ad1ebec4a2`  |
| 2987   | No file  | `d1ad1ebec4a2`  |
| 2978   | No file  | `d1ad1ebec4a2`  |
| 2970   | No file  | `d1ad1ebec4a2`  |
| 2959   | No file  | `d1ad1ebec4a2`  |
| 2951   | No file  | `d1ad1ebec4a2`  |
| 2942   | No file  | `d1ad1ebec4a2`  |
| 2935   | No file  | `d1ad1ebec4a2`  |
| 2932   | No file  | `d1ad1ebec4a2`  |
| 2923   | No file  | `d1ad1ebec4a2`  |
| 2919   | No file  | `d1ad1ebec4a2`  |
| 2907   | No file  | `d1ad1ebec4a2`  |
| 2900   | No file  | `d1ad1ebec4a2`  |
| 2891   | No file  | `d1ad1ebec4a2`  |
| 2882   | No file  | `d1ad1ebec4a2`  |
| 2872   | No file  | `d1ad1ebec4a2`  |
| 2863   | No file  | `d1ad1ebec4a2`  |
| 2855   | No file  | `d1ad1ebec4a2`  |
| 2849   | No file  | `d1ad1ebec4a2`  |
| 2844   | No file  | `d1ad1ebec4a2`  |
| 2834   | No file  | `d1ad1ebec4a2`  |
| 2825   | No file  | `d1ad1ebec4a2`  |
| 2819   | No file  | `d1ad1ebec4a2`  |
| 2811   | No file  | `d1ad1ebec4a2`  |
| 2803   | No file  | `d1ad1ebec4a2`  |
| 2794   | No file  | `d1ad1ebec4a2`  |
| 2783   | No file  | `d1ad1ebec4a2`  |
| 2774   | No file  | `d1ad1ebec4a2`  |
| 2765   | No file  | `d1ad1ebec4a2`  |
| 2756   | No file  | `d1ad1ebec4a2`  |
| 2750   | No file  | `d1ad1ebec4a2`  |
| 2743   | No file  | `d1ad1ebec4a2`  |
| 2736   | No file  | `d1ad1ebec4a2`  |
| 2726   | No file  | `d1ad1ebec4a2`  |
| 2717   | No file  | `d1ad1ebec4a2`  |
| 2709   | No file  | `d1ad1ebec4a2`  |
| 2703   | No file  | `d1ad1ebec4a2`  |
| 2695   | No file  | `d1ad1ebec4a2`  |
| 2684   | No file  | `d1ad1ebec4a2`  |
| 2672   | No file  | `d1ad1ebec4a2`  |
| 2665   | No file  | `d1ad1ebec4a2`  |
| 2657   | No file  | `d1ad1ebec4a2`  |
| 2649   | No file  | `d1ad1ebec4a2`  |
| 2644   | No file  | `d1ad1ebec4a2`  |
| 2637   | No file  | `d1ad1ebec4a2`  |
| 2629   | No file  | `d1ad1ebec4a2`  |
| 2619   | No file  | `d1ad1ebec4a2`  |
| 2612   | No file  | `d1ad1ebec4a2`  |
| 2606   | No file  | `d1ad1ebec4a2`  |
| 2602   | No file  | `d1ad1ebec4a2`  |
| 2601   | No file  | `d1ad1ebec4a2`  |
| 2592   | No file  | `d1ad1ebec4a2`  |
| 2583   | No file  | `d1ad1ebec4a2`  |
| 2575   | No file  | `d1ad1ebec4a2`  |
| 2567   | No file  | `d1ad1ebec4a2`  |
| 2560   | No file  | `d1ad1ebec4a2`  |
| 2553   | No file  | `d1ad1ebec4a2`  |
| 2545   | No file  | `d1ad1ebec4a2`  |
| 2538   | No file  | `d1ad1ebec4a2`  |
| 2529   | No file  | `d1ad1ebec4a2`  |
| 2519   | No file  | `d1ad1ebec4a2`  |
| 2513   | No file  | `d1ad1ebec4a2`  |
| 2510   | No file  | `d1ad1ebec4a2`  |
| 2507   | Layout 1 | `d1ad1ebec4a2`  |
| 2503   | Layout 1 | `d1ad1ebec4a2`  |
| 2498   | Layout 1 | `d1ad1ebec4a2`  |
| 2492   | Layout 1 | `d1ad1ebec4a2`  |
| 2487   | Layout 1 | `d1ad1ebec4a2`  |
| 2480   | Layout 1 | `d1ad1ebec4a2`  |
| 2474   | Layout 1 | `d1ad1ebec4a2`  |
| 2468   | Layout 1 | `d1ad1ebec4a2`  |
| 2460   | Layout 1 | `d1ad1ebec4a2`  |
| 2453   | Layout 1 | `d1ad1ebec4a2`  |
| 2444   | Layout 1 | `d1ad1ebec4a2`  |
| 2438   | Layout 1 | `d1ad1ebec4a2`  |
| 2434   | Layout 1 | `d1ad1ebec4a2`  |
| 2429   | Layout 1 | `d1ad1ebec4a2`  |
| 2421   | Layout 1 | `d1ad1ebec4a2`  |
| 2414   | Layout 1 | `d1ad1ebec4a2`  |
| 2407   | Layout 1 | `d1ad1ebec4a2`  |
| 2401   | Layout 1 | `d1ad1ebec4a2`  |
| 2397   | Layout 1 | `d1ad1ebec4a2`  |
| 2393   | Layout 1 | `d1ad1ebec4a2`  |
| 2384   | Layout 1 | `d1ad1ebec4a2`  |
| 2378   | Layout 1 | `d1ad1ebec4a2`  |
| 2372   | Layout 1 | `d1ad1ebec4a2`  |
| 2358   | Layout 1 | `d1ad1ebec4a2`  |
| 2352   | Layout 1 | `d1ad1ebec4a2`  |
| 2347   | Layout 1 | `d1ad1ebec4a2`  |
| 2343   | Layout 1 | `d1ad1ebec4a2`  |
| 2335   | Layout 1 | `d1ad1ebec4a2`  |
| 2327   | Layout 1 | `d1ad1ebec4a2`  |
| 2324   | Layout 1 | `d1ad1ebec4a2`  |
| 2319   | Layout 1 | `d1ad1ebec4a2`  |
| 2313   | Layout 1 | `d1ad1ebec4a2`  |
| 2308   | Layout 1 | `d1ad1ebec4a2`  |
| 2302   | Layout 1 | `d1ad1ebec4a2`  |
| 2295   | Layout 1 | `d1ad1ebec4a2`  |
| 2290   | Layout 1 | `d1ad1ebec4a2`  |
| 2284   | Layout 1 | `d1ad1ebec4a2`  |
| 2276   | Layout 1 | `d1ad1ebec4a2`  |
| 2269   | Layout 1 | `d1ad1ebec4a2`  |
| 2259   | Layout 1 | `d1ad1ebec4a2`  |
| 2250   | Layout 1 | `d1ad1ebec4a2`  |
| 2243   | Layout 1 | `d1ad1ebec4a2`  |
| 2235   | Layout 1 | `d1ad1ebec4a2`  |
| 2229   | Layout 1 | `d1ad1ebec4a2`  |
| 2224   | Layout 1 | `d1ad1ebec4a2`  |
| 2218   | Layout 1 | `d1ad1ebec4a2`  |
| 2215   | Layout 1 | `d1ad1ebec4a2`  |
| 2207   | Layout 1 | `d1ad1ebec4a2`  |
| 2203   | Layout 1 | `d1ad1ebec4a2`  |
| 2196   | Layout 1 | `d1ad1ebec4a2`  |
| 2192   | Layout 1 | `d1ad1ebec4a2`  |
| 2189   | Layout 1 | `d1ad1ebec4a2`  |
| 2183   | Layout 1 | `d1ad1ebec4a2`  |
| 2179   | Layout 1 | `d1ad1ebec4a2`  |
| 2171   | Layout 1 | `d1ad1ebec4a2`  |
| 2163   | Layout 1 | `d1ad1ebec4a2`  |
| 2156   | Layout 1 | `d1ad1ebec4a2`  |
| 2151   | Layout 1 | `d1ad1ebec4a2`  |
| 2147   | Layout 1 | `d1ad1ebec4a2`  |
| 2142   | Layout 1 | `d1ad1ebec4a2`  |
| 2138   | Layout 1 | `d1ad1ebec4a2`  |
| 2134   | Layout 1 | `d1ad1ebec4a2`  |
| 2130   | Layout 1 | `d1ad1ebec4a2`  |
| 2122   | Layout 1 | `d1ad1ebec4a2`  |
| 2107   | Layout 1 | `d1ad1ebec4a2`  |
| 2098   | Layout 1 | `d1ad1ebec4a2`  |
| 2089   | Layout 1 | `d1ad1ebec4a2`  |
| 2081   | Layout 1 | `d1ad1ebec4a2`  |
| 2073   | Layout 1 | `d1ad1ebec4a2`  |
| 2067   | Layout 1 | `d1ad1ebec4a2`  |
| 2063   | Layout 1 | `d1ad1ebec4a2`  |
| 2059   | Layout 1 | `d1ad1ebec4a2`  |
| 2052   | Layout 1 | `d1ad1ebec4a2`  |
| 2044   | Layout 1 | `d1ad1ebec4a2`  |
| 2039   | Layout 1 | `d1ad1ebec4a2`  |
| 2032   | Layout 1 | `d1ad1ebec4a2`  |
| 2025   | Layout 1 | `d1ad1ebec4a2`  |
| 2011   | Layout 1 | `d1ad1ebec4a2`  |
| 2005   | Layout 1 | `d1ad1ebec4a2`  |
| 2000   | Layout 1 | `d1ad1ebec4a2`  |
| 1996   | Layout 1 | `d1ad1ebec4a2`  |
| 1991   | Layout 1 | `d1ad1ebec4a2`  |
| 1985   | Layout 1 | `d1ad1ebec4a2`  |
| 1980   | Layout 1 | `d1ad1ebec4a2`  |
| 1969   | Layout 1 | `d1ad1ebec4a2`  |
| 1964   | Layout 1 | `d1ad1ebec4a2`  |
| 1958   | Layout 1 | `d1ad1ebec4a2`  |
| 1950   | Layout 1 | `d1ad1ebec4a2`  |
| 1945   | Layout 1 | `d1ad1ebec4a2`  |
| 1937   | Layout 1 | `d1ad1ebec4a2`  |
| 1933   | Layout 1 | `d1ad1ebec4a2`  |
| 1927   | Layout 1 | `d1ad1ebec4a2`  |
| 1921   | Layout 1 | `d1ad1ebec4a2`  |
| 1914   | Layout 1 | `d1ad1ebec4a2`  |
| 1908   | Layout 1 | `d1ad1ebec4a2`  |
| 1897   | Layout 1 | `d1ad1ebec4a2`  |
| 1892   | Layout 1 | `d1ad1ebec4a2`  |
| 1886   | Layout 1 | `d1ad1ebec4a2`  |
| 1881   | Layout 1 | `d1ad1ebec4a2`  |
| 1871   | Layout 1 | `d1ad1ebec4a2`  |
| 1866   | Layout 1 | `d1ad1ebec4a2`  |
| 1862   | Layout 1 | `d1ad1ebec4a2`  |
| 1854   | Layout 1 | `d1ad1ebec4a2`  |
| 1846   | Layout 1 | `d1ad1ebec4a2`  |
| 1838   | Layout 1 | `d1ad1ebec4a2`  |
| 1832   | Layout 1 | `d1ad1ebec4a2`  |
| 1826   | Layout 1 | `d1ad1ebec4a2`  |
| 1822   | Layout 1 | `d1ad1ebec4a2`  |
| 1818   | Layout 1 | `d1ad1ebec4a2`  |
| 1804   | Layout 1 | `d1ad1ebec4a2`  |
| 1794   | Layout 1 | `d1ad1ebec4a2`  |
| 1790   | Layout 1 | `d1ad1ebec4a2`  |
| 1784   | Layout 1 | `d1ad1ebec4a2`  |
| 1774   | Layout 1 | `d1ad1ebec4a2`  |
| 1771   | Layout 1 | `d1ad1ebec4a2`  |
| 1762   | Layout 1 | `d1ad1ebec4a2`  |
| 1759   | Layout 1 | `d1ad1ebec4a2`  |
| 1754   | Layout 1 | `d1ad1ebec4a2`  |
| 1749   | Layout 1 | `d1ad1ebec4a2`  |
| 1743   | Layout 1 | `d1ad1ebec4a2`  |
| 1737   | Layout 1 | `d1ad1ebec4a2`  |
| 1731   | Layout 1 | `d1ad1ebec4a2`  |
| 1725   | Layout 1 | `d1ad1ebec4a2`  |
| 1717   | Layout 1 | `d1ad1ebec4a2`  |
| 1710   | Layout 1 | `d1ad1ebec4a2`  |
| 1704   | Layout 1 | `d1ad1ebec4a2`  |
| 1698   | Layout 1 | `d1ad1ebec4a2`  |
| 1690   | Layout 1 | `d1ad1ebec4a2`  |
| 1685   | Layout 1 | `d1ad1ebec4a2`  |
| 1680   | Layout 1 | `d1ad1ebec4a2`  |
| 1674   | Layout 1 | `d1ad1ebec4a2`  |
| 1668   | Layout 1 | `d1ad1ebec4a2`  |
| 1659   | Layout 1 | `d1ad1ebec4a2`  |
| 1649   | Layout 1 | `d1ad1ebec4a2`  |
| 1642   | Layout 1 | `d1ad1ebec4a2`  |
| 1636   | Layout 1 | `d1ad1ebec4a2`  |
| 1628   | Layout 1 | `d1ad1ebec4a2`  |
| 1622   | Layout 1 | `d1ad1ebec4a2`  |
| 1614   | Layout 1 | `d1ad1ebec4a2`  |
| 1608   | Layout 1 | `d1ad1ebec4a2`  |
| 1602   | Layout 1 | `d1ad1ebec4a2`  |
| 1598   | Layout 1 | `d1ad1ebec4a2`  |
| 1594   | Layout 1 | `d1ad1ebec4a2`  |
| 1590   | Layout 1 | `d1ad1ebec4a2`  |
| 1587   | Layout 1 | `d1ad1ebec4a2`  |
| 1584   | Layout 1 | `d1ad1ebec4a2`  |
| 1579   | Layout 1 | `d1ad1ebec4a2`  |
| 1572   | Layout 1 | `d1ad1ebec4a2`  |
| 1565   | Layout 1 | `d1ad1ebec4a2`  |
| 1559   | Layout 1 | `d1ad1ebec4a2`  |
| 1554   | Layout 1 | `d1ad1ebec4a2`  |
| 1547   | Layout 1 | `d1ad1ebec4a2`  |
| 1537   | Layout 1 | `d1ad1ebec4a2`  |
| 1529   | Layout 1 | `d1ad1ebec4a2`  |
| 1524   | Layout 1 | `d1ad1ebec4a2`  |
| 1519   | Layout 1 | `d1ad1ebec4a2`  |
| 1509   | Layout 1 | `d1ad1ebec4a2`  |
| 1506   | Layout 1 | `d1ad1ebec4a2`  |
| 1504   | Layout 1 | `d1ad1ebec4a2`  |
| 1500   | Layout 1 | `d1ad1ebec4a2`  |
| 1493   | Layout 1 | `d1ad1ebec4a2`  |
| 1489   | Layout 1 | `d1ad1ebec4a2`  |
| 1485   | Layout 1 | `d1ad1ebec4a2`  |
| 1481   | Layout 1 | `d1ad1ebec4a2`  |
| 1474   | Layout 1 | `d1ad1ebec4a2`  |
| 1466   | Layout 1 | `d1ad1ebec4a2`  |
| 1462   | Layout 1 | `d1ad1ebec4a2`  |
| 1459   | Layout 1 | `d1ad1ebec4a2`  |
| 1453   | Layout 1 | `d1ad1ebec4a2`  |
| 1450   | Layout 1 | `d1ad1ebec4a2`  |
| 1445   | Layout 1 | `d1ad1ebec4a2`  |
| 1439   | Layout 1 | `d1ad1ebec4a2`  |
| 1433   | Layout 1 | `d1ad1ebec4a2`  |
| 1430   | Layout 1 | `d1ad1ebec4a2`  |
| 1426   | Layout 1 | `d1ad1ebec4a2`  |
| 1421   | Layout 1 | `d1ad1ebec4a2`  |
| 1417   | Layout 1 | `d1ad1ebec4a2`  |
| 1416   | Layout 1 | `d1ad1ebec4a2`  |
| 1409   | Layout 1 | `d1ad1ebec4a2`  |
| 1405   | Layout 1 | `d1ad1ebec4a2`  |
| 1401   | Layout 1 | `d1ad1ebec4a2`  |
| 1396   | Layout 1 | `d1ad1ebec4a2`  |
| 1391   | Layout 1 | `d1ad1ebec4a2`  |
| 1390   | Layout 1 | `d1ad1ebec4a2`  |
| 1386   | Layout 1 | `d1ad1ebec4a2`  |
| 1381   | Layout 1 | `d1ad1ebec4a2`  |
| 1379   | Layout 1 | `d1ad1ebec4a2`  |
| 1372   | Layout 1 | `d1ad1ebec4a2`  |
| 1366   | Layout 1 | `d1ad1ebec4a2`  |
| 1364   | Layout 1 | `d1ad1ebec4a2`  |
| 1363   | Layout 1 | `d1ad1ebec4a2`  |
| 1360   | Layout 1 | `d1ad1ebec4a2`  |
| 1358   | Layout 1 | `d1ad1ebec4a2`  |
| 1355   | Layout 1 | `d1ad1ebec4a2`  |
| 1351   | Layout 1 | `d1ad1ebec4a2`  |
| 1348   | Layout 1 | `d1ad1ebec4a2`  |
| 1346   | Layout 1 | `d1ad1ebec4a2`  |
| 1341   | Layout 1 | `d1ad1ebec4a2`  |
| 1340   | Layout 1 | `d1ad1ebec4a2`  |
| 1338   | Layout 1 | `d1ad1ebec4a2`  |
| 1335   | Layout 1 | `d1ad1ebec4a2`  |
| 1333   | Layout 1 | `d1ad1ebec4a2`  |
| 1329   | Layout 1 | `d1ad1ebec4a2`  |
| 1327   | Layout 1 | `d1ad1ebec4a2`  |
| 1324   | Layout 1 | `d1ad1ebec4a2`  |
| 1321   | Layout 1 | `d1ad1ebec4a2`  |
| 1319   | Layout 1 | `d1ad1ebec4a2`  |
| 1318   | Layout 1 | `d1ad1ebec4a2`  |
| 1316   | Layout 1 | `d1ad1ebec4a2`  |
| 1313   | Layout 1 | `d1ad1ebec4a2`  |
| 1311   | Layout 1 | `d1ad1ebec4a2`  |
| 1309   | Layout 1 | `d1ad1ebec4a2`  |
| 1304   | Layout 1 | `d1ad1ebec4a2`  |
| 1292   | Layout 1 | `d1ad1ebec4a2`  |
| 1286   | Layout 1 | `d1ad1ebec4a2`  |
| 1280   | Layout 1 | `d1ad1ebec4a2`  |
| 1276   | Layout 1 | `d1ad1ebec4a2`  |
| 1267   | No file  | `d1ad1ebec4a2`  |
| 1261   | No file  | `d1ad1ebec4a2`  |
| 1256   | No file  | `d1ad1ebec4a2`  |
| 1250   | No file  | `d1ad1ebec4a2`  |
| 1246   | No file  | `d1ad1ebec4a2`  |
| 1239   | No file  | `d1ad1ebec4a2`  |
| 1230   | No file  | `d1ad1ebec4a2`  |
| 1226   | No file  | `d1ad1ebec4a2`  |
| 1220   | No file  | `d1ad1ebec4a2`  |
| 1217   | No file  | `d1ad1ebec4a2`  |
| 1211   | No file  | `d1ad1ebec4a2`  |
| 1210   | No file  | `d1ad1ebec4a2`  |
| 1208   | No file  | `d1ad1ebec4a2`  |
| 1203   | No file  | `d1ad1ebec4a2`  |
| 1197   | No file  | `d1ad1ebec4a2`  |
| 1194   | No file  | `d1ad1ebec4a2`  |
| 1192   | No file  | `d1ad1ebec4a2`  |
| 1187   | No file  | `d1ad1ebec4a2`  |
| 1183   | No file  | `d1ad1ebec4a2`  |
| 1177   | No file  | `d1ad1ebec4a2`  |
| 1173   | No file  | `d1ad1ebec4a2`  |
| 1167   | No file  | `d1ad1ebec4a2`  |
| 1164   | No file  | `d1ad1ebec4a2`  |
| 1156   | No file  | `d1ad1ebec4a2`  |
| 1149   | No file  | `d1ad1ebec4a2`  |
| 1144   | No file  | `d1ad1ebec4a2`  |
| 1137   | No file  | `d1ad1ebec4a2`  |
| 1132   | No file  | `d1ad1ebec4a2`  |
| 1127   | No file  | `d1ad1ebec4a2`  |
| 1122   | No file  | `d1ad1ebec4a2`  |
| 1118   | No file  | `d1ad1ebec4a2`  |
| 1114   | No file  | `d1ad1ebec4a2`  |
| 1109   | No file  | `d1ad1ebec4a2`  |
| 1102   | No file  | `d1ad1ebec4a2`  |
| 1096   | No file  | `d1ad1ebec4a2`  |
| 1088   | No file  | `d1ad1ebec4a2`  |
| 1081   | No file  | `d1ad1ebec4a2`  |
| 1076   | No file  | `d1ad1ebec4a2`  |
| 1069   | No file  | `d1ad1ebec4a2`  |
| 1064   | No file  | `d1ad1ebec4a2`  |
| 1058   | No file  | `d1ad1ebec4a2`  |
| 1051   | No file  | `d1ad1ebec4a2`  |
| 1044   | No file  | `d1ad1ebec4a2`  |
| 1036   | No file  | `d1ad1ebec4a2`  |
| 1026   | No file  | `d1ad1ebec4a2`  |
| 1016   | No file  | `d1ad1ebec4a2`  |
| 1009   | No file  | `d1ad1ebec4a2`  |
| 1005   | No file  | `d1ad1ebec4a2`  |
| 1000   | No file  | `d1ad1ebec4a2`  |
| 998    | No file  | `d1ad1ebec4a2`  |
| 990    | No file  | `d1ad1ebec4a2`  |
| 979    | No file  | `d1ad1ebec4a2`  |
| 972    | No file  | `d1ad1ebec4a2`  |
| 963    | No file  | `d1ad1ebec4a2`  |
| 955    | No file  | `d1ad1ebec4a2`  |
| 946    | No file  | `d1ad1ebec4a2`  |
| 938    | No file  | `d1ad1ebec4a2`  |
| 927    | No file  | `d1ad1ebec4a2`  |
| 911    | No file  | `d1ad1ebec4a2`  |
| 904    | No file  | `d1ad1ebec4a2`  |
| 899    | No file  | `d1ad1ebec4a2`  |
| 894    | No file  | `d1ad1ebec4a2`  |
| 885    | No file  | `d1ad1ebec4a2`  |
| 879    | No file  | `d1ad1ebec4a2`  |
| 872    | No file  | `d1ad1ebec4a2`  |
| 864    | No file  | `d1ad1ebec4a2`  |
| 855    | No file  | `d1ad1ebec4a2`  |
| 853    | No file  | `d1ad1ebec4a2`  |
| 845    | No file  | `d1ad1ebec4a2`  |
| 837    | No file  | `d1ad1ebec4a2`  |
| 829    | No file  | `d1ad1ebec4a2`  |
| 822    | No file  | `d1ad1ebec4a2`  |
| 814    | No file  | `d1ad1ebec4a2`  |
| 805    | No file  | `d1ad1ebec4a2`  |
| 794    | No file  | `d1ad1ebec4a2`  |
| 787    | No file  | `d1ad1ebec4a2`  |
| 780    | No file  | `d1ad1ebec4a2`  |
| 771    | No file  | `d1ad1ebec4a2`  |
| 760    | No file  | `d1ad1ebec4a2`  |
| 748    | No file  | `d1ad1ebec4a2`  |
| 741    | No file  | `d1ad1ebec4a2`  |
| 736    | No file  | `d1ad1ebec4a2`  |
| 731    | No file  | `d1ad1ebec4a2`  |
| 723    | No file  | `d1ad1ebec4a2`  |
| 711    | No file  | `d1ad1ebec4a2`  |
| 707    | No file  | `d1ad1ebec4a2`  |
| 697    | No file  | `d1ad1ebec4a2`  |
| 689    | No file  | `d1ad1ebec4a2`  |
| 683    | No file  | `d1ad1ebec4a2`  |
| 678    | No file  | `d1ad1ebec4a2`  |
| 670    | No file  | `d1ad1ebec4a2`  |
| 661    | No file  | `d1ad1ebec4a2`  |
| 656    | No file  | `d1ad1ebec4a2`  |
| 652    | No file  | `d1ad1ebec4a2`  |
| 643    | No file  | `d1ad1ebec4a2`  |
| 637    | No file  | `d1ad1ebec4a2`  |
| 630    | No file  | `d1ad1ebec4a2`  |
| 627    | No file  | `d1ad1ebec4a2`  |
| 621    | No file  | `d1ad1ebec4a2`  |
| 617    | No file  | `d1ad1ebec4a2`  |
| 615    | No file  | `d1ad1ebec4a2`  |
| 606    | No file  | `d1ad1ebec4a2`  |
| 599    | No file  | `d1ad1ebec4a2`  |
| 592    | No file  | `d1ad1ebec4a2`  |
| 586    | No file  | `d1ad1ebec4a2`  |
| 577    | No file  | `d1ad1ebec4a2`  |
| 569    | No file  | `d1ad1ebec4a2`  |
| 561    | No file  | `d1ad1ebec4a2`  |
| 554    | No file  | `d1ad1ebec4a2`  |
| 542    | No file  | `d1ad1ebec4a2`  |
| 532    | No file  | `d1ad1ebec4a2`  |
| 531    | No file  | `d1ad1ebec4a2`  |
| 526    | No file  | `d1ad1ebec4a2`  |
| 521    | No file  | `d1ad1ebec4a2`  |
| 517    | No file  | `d1ad1ebec4a2`  |
| 510    | No file  | `d1ad1ebec4a2`  |
| 508    | No file  | `d1ad1ebec4a2`  |
| 504    | No file  | `d1ad1ebec4a2`  |
| 497    | No file  | `d1ad1ebec4a2`  |
| 491    | No file  | `d1ad1ebec4a2`  |
| 485    | No file  | `d1ad1ebec4a2`  |
| 478    | No file  | `d1ad1ebec4a2`  |
| 472    | No file  | `d1ad1ebec4a2`  |
| 466    | No file  | `d1ad1ebec4a2`  |
| 457    | No file  | `d1ad1ebec4a2`  |
| 452    | No file  | `d1ad1ebec4a2`  |
| 449    | No file  | `d1ad1ebec4a2`  |
| 435    | No file  | `d1ad1ebec4a2`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                                                    |
| --------------------- | -------- | ------------------------------------------------------------------------------------------------------- |
| `fusionoffset.dbss`   | Optional | `(fusion_item_key, fusion_group) -> (data_offset, data_size)` of every row. The parser works without it |
| `languagedata_en.loc` | Optional | Item names                                                                                              |

All multi-byte values are little-endian.

## Layout 1

### File Layout

No `PABR` magic and no string table. The file ends after the last row.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 40 bytes + handler name)

| Offset  | Type | Field                | Notes                                                                                  |
| ------- | ---- | -------------------- | -------------------------------------------------------------------------------------- |
| `+0x00` | u32  | fusion_item_key      | Item ID of the item to burn                                                            |
| `+0x04` | u32  | fusion_group         | `1` on every row (client 1784), see Notes                                              |
| `+0x08` | u32  | fusion_group_dup     | Equals `fusion_group`                                                                  |
| `+0x0C` | u32  | fusion_item_key_dup  | Equals `fusion_item_key`                                                               |
| `+0x10` | u32  | result_item_key      | Item ID of the result, `1` (Silver) on every row (client 1784)                         |
| `+0x14` | u32  | apply_item_key       | `0` on every row (client 1784)                                                         |
| `+0x18` | u32  | result_need_point    | Points needed for the result, `150` on 44 rows (client 1784)                           |
| `+0x1C` | u32  | apply_point          | `0` on every row (client 1784)                                                         |
| `+0x20` | str8 | incineration_handler | Name of the action the fire takes, e.g. `HandleSlayerLv2` for Elixir of Brutal Carnage |

### `fusionoffset.dbss`

Bare index into `fusion.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                          |
| ------- | ----------------- | ----- | ------------------------------ |
| `+0x00` | u32               | count | Equals the `fusion.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                 |

### Offset Row (16 bytes)

| Offset  | Type | Field           | Notes                                                                 |
| ------- | ---- | --------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | fusion_item_key | Key of the row it points at                                           |
| `+0x04` | u32  | fusion_group    | Group of the row it points at                                         |
| `+0x08` | u32  | data_offset     | Absolute offset of the row in `fusion.dbss`, at its `fusion_item_key` |
| `+0x0C` | u32  | data_size       | The whole row                                                         |

## Field Names

The names are the columns of the `Fusion_Table` sheet of the version 1784
server datasheets (`FusionItemKey`, `FusionGroup`, `ResultItemKey`,
`ResultNeedPoint`, `ApplyItemKey`, `ApplyPoint`, `IncinerationHandler`). All
79 rows of client 1784 equal the sheet in every column. Its developer comments
say that a row has either a result item with its points or an apply item with
its points, and that `IncinerationHandler` changes what the campfire does.

## Notes

- `fusion_group` is the group that a character names in the `fusion_group_key`
  of [`characterstatic.dbss`](characterstatic_dbss.md). On client 1784 only
  character `530` has one, group `1`.
- Client 2308 drops the Knockback/Floating Resistance Enhancer (`510`) and
  the Knockdown/Bound Resistance Enhancer (`511`), so 77 rows are left.
