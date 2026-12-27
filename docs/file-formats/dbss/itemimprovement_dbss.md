# `itemimprovement.dbss` Format

## Purpose

Gear Reform (`LUA_IMPROVEMENT_TITLE` "Reform"): the Black Spirit window where
a piece of gear and a reform stone turn into the next grade of that gear. A
record names the result and the gear it is made from, and a reform group that
ties it to the stones of
[`itemimprovementsource.dbss`](itemimprovementsource_dbss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                         | Bytes   | Records         | Row bytes               |
| ------ | -------------- | ---------------------------- | ------- | --------------- | ----------------------- |
| 4      | 2507 and later | `itemimprovement.dbss`       | 176,285 | 3,949 Record    | 29 to 45, 45 on average |
| 4      | 2507 and later | `itemimprovementoffset.dbss` | 47,392  | 3,949 Index Row | 12                      |
| 3      | 1346 to 2498   | `itemimprovement.dbss`       | 121,142 | 3,274 Record    | 37                      |
| 3      | 1346 to 2498   | `itemimprovementoffset.dbss` | 39,292  | 3,274 Index Row | 12                      |
| 2      | 1396 to 1445   | `itemimprovement.dbss`       | 16,268  | 428 Record      | 38                      |
| 2      | 1396 to 1445   | `itemimprovementoffset.dbss` | 5,140   | 428 Index Row   | 12                      |
| 1      | 1280 to 1341   | `itemimprovement.dbss`       | 9,343   | 283 Record      | 33                      |
| 1      | 1280 to 1341   | `itemimprovementoffset.dbss` | 3,400   | 283 Index Row   | 12                      |

| Layout | File                         | Known             | Unknown          |
| ------ | ---------------------------- | ----------------- | ---------------- |
| 4      | `itemimprovement.dbss`       | 140,744 B (79.8%) | 35,541 B (20.2%) |
| 4      | `itemimprovementoffset.dbss` | 47,392 B (100.0%) | 0 B (0.0%)       |
| 3      | `itemimprovement.dbss`       | 117,868 B (97.3%) | 3,274 B (2.7%)   |
| 3      | `itemimprovementoffset.dbss` | 39,292 B (100.0%) | 0 B (0.0%)       |
| 2      | `itemimprovement.dbss`       | 15,412 B (94.7%)  | 856 B (5.3%)     |
| 2      | `itemimprovementoffset.dbss` | 5,140 B (100.0%)  | 0 B (0.0%)       |
| 1      | `itemimprovement.dbss`       | 9,060 B (97.0%)   | 283 B (3.0%)     |
| 1      | `itemimprovementoffset.dbss` | 3,400 B (100.0%)  | 0 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 4             | `f053f6b2aba9`  |
| 3537   | Layout 4             | `f053f6b2aba9`  |
| 3483   | Layout 4             | `f053f6b2aba9`  |
| 3482   | Layout 4             | `f053f6b2aba9`  |
| 3474   | Layout 4             | `f053f6b2aba9`  |
| 3473   | Layout 4             | `f053f6b2aba9`  |
| 3464   | Layout 4             | `f053f6b2aba9`  |
| 3458   | Layout 4             | `f053f6b2aba9`  |
| 3454   | Layout 4             | `f053f6b2aba9`  |
| 3444   | Layout 4             | `f053f6b2aba9`  |
| 3435   | Layout 4             | `f053f6b2aba9`  |
| 3426   | Layout 4             | `f053f6b2aba9`  |
| 3418   | Layout 4             | `f053f6b2aba9`  |
| 3412   | Layout 4             | `f053f6b2aba9`  |
| 3402   | Layout 4             | `f053f6b2aba9`  |
| 3396   | Layout 4             | `f053f6b2aba9`  |
| 3387   | Layout 4             | `f053f6b2aba9`  |
| 3381   | Layout 4             | `f053f6b2aba9`  |
| 3373   | Layout 4             | `f053f6b2aba9`  |
| 3364   | Layout 4             | `f053f6b2aba9`  |
| 3356   | Layout 4             | `f053f6b2aba9`  |
| 3349   | Layout 4             | `f053f6b2aba9`  |
| 3342   | Layout 4             | `f053f6b2aba9`  |
| 3335   | Layout 4             | `f053f6b2aba9`  |
| 3326   | Layout 4             | `f053f6b2aba9`  |
| 3321   | Layout 4             | `f053f6b2aba9`  |
| 3314   | Layout 4             | `f053f6b2aba9`  |
| 3303   | Layout 4             | `f053f6b2aba9`  |
| 3302   | Layout 4             | `f053f6b2aba9`  |
| 3293   | Layout 4             | `f053f6b2aba9`  |
| 3283   | Layout 4             | `f053f6b2aba9`  |
| 3275   | Layout 4             | `f053f6b2aba9`  |
| 3267   | Layout 4             | `f053f6b2aba9`  |
| 3258   | Layout 4             | `f053f6b2aba9`  |
| 3251   | Layout 4             | `f053f6b2aba9`  |
| 3242   | Layout 4             | `f053f6b2aba9`  |
| 3235   | Layout 4             | `f053f6b2aba9`  |
| 3229   | Layout 4             | `f053f6b2aba9`  |
| 3212   | Layout 4             | `f053f6b2aba9`  |
| 3203   | Layout 4             | `f053f6b2aba9`  |
| 3193   | Layout 4             | `f053f6b2aba9`  |
| 3186   | Layout 4             | `f053f6b2aba9`  |
| 3177   | Layout 4             | `f053f6b2aba9`  |
| 3169   | Layout 4             | `f053f6b2aba9`  |
| 3158   | Layout 4             | `f053f6b2aba9`  |
| 3151   | Layout 4             | `f053f6b2aba9`  |
| 3144   | Layout 4             | `f053f6b2aba9`  |
| 3133   | Layout 4             | `f053f6b2aba9`  |
| 3125   | Layout 4             | `f053f6b2aba9`  |
| 3118   | Layout 4             | `f053f6b2aba9`  |
| 3111   | Layout 4             | `f053f6b2aba9`  |
| 3103   | Layout 4             | `f053f6b2aba9`  |
| 3095   | Layout 4             | `f053f6b2aba9`  |
| 3086   | Layout 4             | `f053f6b2aba9`  |
| 3072   | Layout 4             | `f053f6b2aba9`  |
| 3062   | Layout 4             | `f053f6b2aba9`  |
| 3052   | Layout 4             | `f053f6b2aba9`  |
| 3045   | Layout 4             | `f053f6b2aba9`  |
| 3037   | Layout 4             | `f053f6b2aba9`  |
| 3030   | Layout 4             | `f053f6b2aba9`  |
| 3021   | Layout 4             | `f053f6b2aba9`  |
| 3012   | Layout 4             | `f053f6b2aba9`  |
| 3002   | Layout 4             | `f053f6b2aba9`  |
| 2995   | Layout 4             | `f053f6b2aba9`  |
| 2987   | Layout 4             | `f053f6b2aba9`  |
| 2978   | Layout 4             | `f053f6b2aba9`  |
| 2970   | Layout 4             | `f053f6b2aba9`  |
| 2959   | Layout 4             | `f053f6b2aba9`  |
| 2951   | Layout 4             | `f053f6b2aba9`  |
| 2942   | Layout 4             | `f053f6b2aba9`  |
| 2935   | Layout 4             | `f053f6b2aba9`  |
| 2932   | Layout 4             | `f053f6b2aba9`  |
| 2923   | Layout 4             | `f053f6b2aba9`  |
| 2919   | Layout 4             | `f053f6b2aba9`  |
| 2907   | Layout 4             | `f053f6b2aba9`  |
| 2900   | Layout 4             | `f053f6b2aba9`  |
| 2891   | Layout 4             | `f053f6b2aba9`  |
| 2882   | Layout 4             | `f053f6b2aba9`  |
| 2872   | Layout 4             | `f053f6b2aba9`  |
| 2863   | Layout 4             | `f053f6b2aba9`  |
| 2855   | Layout 4             | `f053f6b2aba9`  |
| 2849   | Layout 4             | `f053f6b2aba9`  |
| 2844   | Layout 4             | `f053f6b2aba9`  |
| 2834   | Layout 4             | `f053f6b2aba9`  |
| 2825   | Layout 4             | `f053f6b2aba9`  |
| 2819   | Layout 4             | `f053f6b2aba9`  |
| 2811   | Layout 4             | `f053f6b2aba9`  |
| 2803   | Layout 4             | `f053f6b2aba9`  |
| 2794   | Layout 4             | `f053f6b2aba9`  |
| 2783   | Layout 4             | `f053f6b2aba9`  |
| 2774   | Layout 4             | `f053f6b2aba9`  |
| 2765   | Layout 4             | `f053f6b2aba9`  |
| 2756   | Layout 4             | `f053f6b2aba9`  |
| 2750   | Layout 4             | `f053f6b2aba9`  |
| 2743   | Layout 4             | `f053f6b2aba9`  |
| 2736   | Layout 4             | `f053f6b2aba9`  |
| 2726   | Layout 4             | `f053f6b2aba9`  |
| 2717   | Layout 4             | `f053f6b2aba9`  |
| 2709   | Layout 4             | `f053f6b2aba9`  |
| 2703   | Layout 4             | `f053f6b2aba9`  |
| 2695   | Layout 4             | `f053f6b2aba9`  |
| 2684   | Layout 4             | `f053f6b2aba9`  |
| 2672   | Layout 4             | `f053f6b2aba9`  |
| 2665   | Layout 4             | `f053f6b2aba9`  |
| 2657   | Layout 4             | `f053f6b2aba9`  |
| 2649   | Layout 4             | `f053f6b2aba9`  |
| 2644   | Layout 4             | `f053f6b2aba9`  |
| 2637   | Layout 4             | `f053f6b2aba9`  |
| 2629   | Layout 4             | `f053f6b2aba9`  |
| 2619   | Layout 4             | `f053f6b2aba9`  |
| 2612   | Layout 4             | `f053f6b2aba9`  |
| 2606   | Layout 4             | `f053f6b2aba9`  |
| 2602   | Layout 4             | `f053f6b2aba9`  |
| 2601   | Layout 4             | `f053f6b2aba9`  |
| 2592   | Layout 4             | `f053f6b2aba9`  |
| 2583   | Layout 4             | `f053f6b2aba9`  |
| 2575   | Layout 4             | `f053f6b2aba9`  |
| 2567   | Layout 4             | `f053f6b2aba9`  |
| 2560   | Layout 4             | `f053f6b2aba9`  |
| 2553   | Layout 4             | `f053f6b2aba9`  |
| 2545   | Layout 4             | `f053f6b2aba9`  |
| 2538   | Layout 4             | `f053f6b2aba9`  |
| 2529   | Layout 4             | `f053f6b2aba9`  |
| 2519   | Layout 4             | `f053f6b2aba9`  |
| 2513   | Layout 4             | `f053f6b2aba9`  |
| 2510   | Layout 4             | `f053f6b2aba9`  |
| 2507   | Layout 4             | `f053f6b2aba9`  |
| 2503   | No documented layout | `f053f6b2aba9`  |
| 2498   | Layout 3             | `f053f6b2aba9`  |
| 2492   | Layout 3             | `f053f6b2aba9`  |
| 2487   | Layout 3             | `f053f6b2aba9`  |
| 2480   | Layout 3             | `f053f6b2aba9`  |
| 2474   | Layout 3             | `f053f6b2aba9`  |
| 2468   | Layout 3             | `f053f6b2aba9`  |
| 2460   | Layout 3             | `f053f6b2aba9`  |
| 2453   | Layout 3             | `f053f6b2aba9`  |
| 2444   | Layout 3             | `f053f6b2aba9`  |
| 2438   | Layout 3             | `f053f6b2aba9`  |
| 2434   | Layout 3             | `f053f6b2aba9`  |
| 2429   | Layout 3             | `f053f6b2aba9`  |
| 2421   | Layout 3             | `f053f6b2aba9`  |
| 2414   | Layout 3             | `f053f6b2aba9`  |
| 2407   | Layout 3             | `f053f6b2aba9`  |
| 2401   | Layout 3             | `f053f6b2aba9`  |
| 2397   | Layout 3             | `f053f6b2aba9`  |
| 2393   | Layout 3             | `f053f6b2aba9`  |
| 2384   | Layout 3             | `f053f6b2aba9`  |
| 2378   | Layout 3             | `f053f6b2aba9`  |
| 2372   | Layout 3             | `f053f6b2aba9`  |
| 2358   | Layout 3             | `f053f6b2aba9`  |
| 2352   | Layout 3             | `f053f6b2aba9`  |
| 2347   | Layout 3             | `f053f6b2aba9`  |
| 2343   | Layout 3             | `f053f6b2aba9`  |
| 2335   | Layout 3             | `f053f6b2aba9`  |
| 2327   | Layout 3             | `f053f6b2aba9`  |
| 2324   | Layout 3             | `f053f6b2aba9`  |
| 2319   | Layout 3             | `f053f6b2aba9`  |
| 2313   | Layout 3             | `f053f6b2aba9`  |
| 2308   | Layout 3             | `f053f6b2aba9`  |
| 2302   | Layout 3             | `f053f6b2aba9`  |
| 2295   | Layout 3             | `f053f6b2aba9`  |
| 2290   | Layout 3             | `f053f6b2aba9`  |
| 2284   | Layout 3             | `f053f6b2aba9`  |
| 2276   | Layout 3             | `f053f6b2aba9`  |
| 2269   | Layout 3             | `f053f6b2aba9`  |
| 2259   | Layout 3             | `f053f6b2aba9`  |
| 2250   | Layout 3             | `f053f6b2aba9`  |
| 2243   | Layout 3             | `f053f6b2aba9`  |
| 2235   | Layout 3             | `f053f6b2aba9`  |
| 2229   | Layout 3             | `f053f6b2aba9`  |
| 2224   | Layout 3             | `f053f6b2aba9`  |
| 2218   | Layout 3             | `f053f6b2aba9`  |
| 2215   | Layout 3             | `f053f6b2aba9`  |
| 2207   | Layout 3             | `f053f6b2aba9`  |
| 2203   | Layout 3             | `f053f6b2aba9`  |
| 2196   | Layout 3             | `f053f6b2aba9`  |
| 2192   | Layout 3             | `f053f6b2aba9`  |
| 2189   | Layout 3             | `f053f6b2aba9`  |
| 2183   | Layout 3             | `f053f6b2aba9`  |
| 2179   | Layout 3             | `f053f6b2aba9`  |
| 2171   | Layout 3             | `f053f6b2aba9`  |
| 2163   | Layout 3             | `f053f6b2aba9`  |
| 2156   | Layout 3             | `f053f6b2aba9`  |
| 2151   | Layout 3             | `f053f6b2aba9`  |
| 2147   | Layout 3             | `f053f6b2aba9`  |
| 2142   | Layout 3             | `f053f6b2aba9`  |
| 2138   | Layout 3             | `f053f6b2aba9`  |
| 2134   | Layout 3             | `f053f6b2aba9`  |
| 2130   | Layout 3             | `f053f6b2aba9`  |
| 2122   | Layout 3             | `f053f6b2aba9`  |
| 2107   | Layout 3             | `f053f6b2aba9`  |
| 2098   | Layout 3             | `f053f6b2aba9`  |
| 2089   | Layout 3             | `f053f6b2aba9`  |
| 2081   | Layout 3             | `f053f6b2aba9`  |
| 2073   | Layout 3             | `f053f6b2aba9`  |
| 2067   | Layout 3             | `f053f6b2aba9`  |
| 2063   | Layout 3             | `f053f6b2aba9`  |
| 2059   | Layout 3             | `f053f6b2aba9`  |
| 2052   | Layout 3             | `f053f6b2aba9`  |
| 2044   | Layout 3             | `f053f6b2aba9`  |
| 2039   | Layout 3             | `f053f6b2aba9`  |
| 2032   | Layout 3             | `f053f6b2aba9`  |
| 2025   | Layout 3             | `f053f6b2aba9`  |
| 2011   | Layout 3             | `f053f6b2aba9`  |
| 2005   | Layout 3             | `f053f6b2aba9`  |
| 2000   | Layout 3             | `f053f6b2aba9`  |
| 1996   | Layout 3             | `f053f6b2aba9`  |
| 1991   | Layout 3             | `f053f6b2aba9`  |
| 1985   | Layout 3             | `f053f6b2aba9`  |
| 1980   | Layout 3             | `f053f6b2aba9`  |
| 1969   | Layout 3             | `f053f6b2aba9`  |
| 1964   | Layout 3             | `f053f6b2aba9`  |
| 1958   | Layout 3             | `f053f6b2aba9`  |
| 1950   | Layout 3             | `f053f6b2aba9`  |
| 1945   | Layout 3             | `f053f6b2aba9`  |
| 1937   | Layout 3             | `f053f6b2aba9`  |
| 1933   | Layout 3             | `f053f6b2aba9`  |
| 1927   | Layout 3             | `f053f6b2aba9`  |
| 1921   | Layout 3             | `f053f6b2aba9`  |
| 1914   | Layout 3             | `f053f6b2aba9`  |
| 1908   | Layout 3             | `f053f6b2aba9`  |
| 1897   | Layout 3             | `f053f6b2aba9`  |
| 1892   | Layout 3             | `f053f6b2aba9`  |
| 1886   | Layout 3             | `f053f6b2aba9`  |
| 1881   | Layout 3             | `f053f6b2aba9`  |
| 1871   | Layout 3             | `f053f6b2aba9`  |
| 1866   | Layout 3             | `f053f6b2aba9`  |
| 1862   | Layout 3             | `f053f6b2aba9`  |
| 1854   | Layout 3             | `f053f6b2aba9`  |
| 1846   | Layout 3             | `f053f6b2aba9`  |
| 1838   | Layout 3             | `f053f6b2aba9`  |
| 1832   | Layout 3             | `f053f6b2aba9`  |
| 1826   | Layout 3             | `f053f6b2aba9`  |
| 1822   | Layout 3             | `f053f6b2aba9`  |
| 1818   | Layout 3             | `f053f6b2aba9`  |
| 1804   | Layout 3             | `f053f6b2aba9`  |
| 1794   | Layout 3             | `f053f6b2aba9`  |
| 1790   | Layout 3             | `f053f6b2aba9`  |
| 1784   | Layout 3             | `f053f6b2aba9`  |
| 1774   | Layout 3             | `f053f6b2aba9`  |
| 1771   | Layout 3             | `f053f6b2aba9`  |
| 1762   | Layout 3             | `f053f6b2aba9`  |
| 1759   | Layout 3             | `f053f6b2aba9`  |
| 1754   | Layout 3             | `f053f6b2aba9`  |
| 1749   | Layout 3             | `f053f6b2aba9`  |
| 1743   | Layout 3             | `f053f6b2aba9`  |
| 1737   | Layout 3             | `f053f6b2aba9`  |
| 1731   | Layout 3             | `f053f6b2aba9`  |
| 1725   | Layout 3             | `f053f6b2aba9`  |
| 1717   | Layout 3             | `f053f6b2aba9`  |
| 1710   | Layout 3             | `f053f6b2aba9`  |
| 1704   | Layout 3             | `f053f6b2aba9`  |
| 1698   | Layout 3             | `f053f6b2aba9`  |
| 1690   | Layout 3             | `f053f6b2aba9`  |
| 1685   | Layout 3             | `f053f6b2aba9`  |
| 1680   | Layout 3             | `f053f6b2aba9`  |
| 1674   | Layout 3             | `f053f6b2aba9`  |
| 1668   | Layout 3             | `f053f6b2aba9`  |
| 1659   | Layout 3             | `f053f6b2aba9`  |
| 1649   | Layout 3             | `f053f6b2aba9`  |
| 1642   | Layout 3             | `f053f6b2aba9`  |
| 1636   | Layout 3             | `f053f6b2aba9`  |
| 1628   | Layout 3             | `f053f6b2aba9`  |
| 1622   | Layout 3             | `f053f6b2aba9`  |
| 1614   | Layout 3             | `f053f6b2aba9`  |
| 1608   | Layout 3             | `f053f6b2aba9`  |
| 1602   | Layout 3             | `f053f6b2aba9`  |
| 1598   | Layout 3             | `f053f6b2aba9`  |
| 1594   | Layout 3             | `f053f6b2aba9`  |
| 1590   | Layout 3             | `f053f6b2aba9`  |
| 1587   | Layout 3             | `f053f6b2aba9`  |
| 1584   | Layout 3             | `f053f6b2aba9`  |
| 1579   | Layout 3             | `f053f6b2aba9`  |
| 1572   | Layout 3             | `f053f6b2aba9`  |
| 1565   | Layout 3             | `f053f6b2aba9`  |
| 1559   | Layout 3             | `f053f6b2aba9`  |
| 1554   | Layout 3             | `f053f6b2aba9`  |
| 1547   | Layout 3             | `f053f6b2aba9`  |
| 1537   | Layout 3             | `f053f6b2aba9`  |
| 1529   | Layout 3             | `f053f6b2aba9`  |
| 1524   | Layout 3             | `f053f6b2aba9`  |
| 1519   | Layout 3             | `f053f6b2aba9`  |
| 1509   | Layout 3             | `f053f6b2aba9`  |
| 1506   | Layout 3             | `f053f6b2aba9`  |
| 1504   | Layout 3             | `f053f6b2aba9`  |
| 1500   | Layout 3             | `f053f6b2aba9`  |
| 1493   | Layout 3             | `f053f6b2aba9`  |
| 1489   | Layout 3             | `f053f6b2aba9`  |
| 1485   | Layout 3             | `f053f6b2aba9`  |
| 1481   | Layout 3             | `f053f6b2aba9`  |
| 1474   | Layout 3             | `f053f6b2aba9`  |
| 1466   | Layout 3             | `f053f6b2aba9`  |
| 1462   | Layout 3             | `f053f6b2aba9`  |
| 1459   | Layout 3             | `f053f6b2aba9`  |
| 1453   | Layout 3             | `f053f6b2aba9`  |
| 1450   | Layout 3             | `f053f6b2aba9`  |
| 1445   | Layout 2             | `f053f6b2aba9`  |
| 1439   | Layout 2             | `f053f6b2aba9`  |
| 1433   | Layout 2             | `f053f6b2aba9`  |
| 1430   | Layout 2             | `f053f6b2aba9`  |
| 1426   | Layout 2             | `f053f6b2aba9`  |
| 1421   | Layout 2             | `f053f6b2aba9`  |
| 1417   | Layout 2             | `f053f6b2aba9`  |
| 1416   | Layout 2             | `f053f6b2aba9`  |
| 1409   | Layout 2             | `f053f6b2aba9`  |
| 1405   | Layout 2             | `f053f6b2aba9`  |
| 1401   | Layout 2             | `f053f6b2aba9`  |
| 1396   | Layout 2             | `f053f6b2aba9`  |
| 1391   | Layout 3             | `f053f6b2aba9`  |
| 1390   | Layout 3             | `f053f6b2aba9`  |
| 1386   | Layout 3             | `f053f6b2aba9`  |
| 1381   | Layout 3             | `f053f6b2aba9`  |
| 1379   | Layout 3             | `f053f6b2aba9`  |
| 1372   | Layout 3             | `f053f6b2aba9`  |
| 1366   | Layout 3             | `f053f6b2aba9`  |
| 1364   | Layout 3             | `f053f6b2aba9`  |
| 1363   | Layout 3             | `f053f6b2aba9`  |
| 1360   | Layout 3             | `f053f6b2aba9`  |
| 1358   | Layout 3             | `f053f6b2aba9`  |
| 1355   | Layout 3             | `f053f6b2aba9`  |
| 1351   | Layout 3             | `f053f6b2aba9`  |
| 1348   | Layout 3             | `f053f6b2aba9`  |
| 1346   | Layout 3             | `f053f6b2aba9`  |
| 1341   | Layout 1             | `f053f6b2aba9`  |
| 1340   | Layout 1             | `f053f6b2aba9`  |
| 1338   | Layout 1             | `f053f6b2aba9`  |
| 1335   | Layout 1             | `f053f6b2aba9`  |
| 1333   | Layout 1             | `f053f6b2aba9`  |
| 1329   | Layout 1             | `f053f6b2aba9`  |
| 1327   | Layout 1             | `f053f6b2aba9`  |
| 1324   | Layout 1             | `f053f6b2aba9`  |
| 1321   | Layout 1             | `f053f6b2aba9`  |
| 1319   | Layout 1             | `f053f6b2aba9`  |
| 1318   | Layout 1             | `f053f6b2aba9`  |
| 1316   | Layout 1             | `f053f6b2aba9`  |
| 1313   | Layout 1             | `f053f6b2aba9`  |
| 1311   | Layout 1             | `f053f6b2aba9`  |
| 1309   | Layout 1             | `f053f6b2aba9`  |
| 1304   | Layout 1             | `f053f6b2aba9`  |
| 1292   | Layout 1             | `f053f6b2aba9`  |
| 1286   | Layout 1             | `f053f6b2aba9`  |
| 1280   | Layout 1             | `f053f6b2aba9`  |
| 1276   | No file              | `f053f6b2aba9`  |
| 1267   | No file              | `f053f6b2aba9`  |
| 1261   | No file              | `f053f6b2aba9`  |
| 1256   | No file              | `f053f6b2aba9`  |
| 1250   | No file              | `f053f6b2aba9`  |
| 1246   | No file              | `f053f6b2aba9`  |
| 1239   | No file              | `f053f6b2aba9`  |
| 1230   | No file              | `f053f6b2aba9`  |
| 1226   | No file              | `f053f6b2aba9`  |
| 1220   | No file              | `f053f6b2aba9`  |
| 1217   | No file              | `f053f6b2aba9`  |
| 1211   | No file              | `f053f6b2aba9`  |
| 1210   | No file              | `f053f6b2aba9`  |
| 1208   | No file              | `f053f6b2aba9`  |
| 1203   | No file              | `f053f6b2aba9`  |
| 1197   | No file              | `f053f6b2aba9`  |
| 1194   | No file              | `f053f6b2aba9`  |
| 1192   | No file              | `f053f6b2aba9`  |
| 1187   | No file              | `f053f6b2aba9`  |
| 1183   | No file              | `f053f6b2aba9`  |
| 1177   | No file              | `f053f6b2aba9`  |
| 1173   | No file              | `f053f6b2aba9`  |
| 1167   | No file              | `f053f6b2aba9`  |
| 1164   | No file              | `f053f6b2aba9`  |
| 1156   | No file              | `f053f6b2aba9`  |
| 1149   | No file              | `f053f6b2aba9`  |
| 1144   | No file              | `f053f6b2aba9`  |
| 1137   | No file              | `f053f6b2aba9`  |
| 1132   | No file              | `f053f6b2aba9`  |
| 1127   | No file              | `f053f6b2aba9`  |
| 1122   | No file              | `f053f6b2aba9`  |
| 1118   | No file              | `f053f6b2aba9`  |
| 1114   | No file              | `f053f6b2aba9`  |
| 1109   | No file              | `f053f6b2aba9`  |
| 1102   | No file              | `f053f6b2aba9`  |
| 1096   | No file              | `f053f6b2aba9`  |
| 1088   | No file              | `f053f6b2aba9`  |
| 1081   | No file              | `f053f6b2aba9`  |
| 1076   | No file              | `f053f6b2aba9`  |
| 1069   | No file              | `f053f6b2aba9`  |
| 1064   | No file              | `f053f6b2aba9`  |
| 1058   | No file              | `f053f6b2aba9`  |
| 1051   | No file              | `f053f6b2aba9`  |
| 1044   | No file              | `f053f6b2aba9`  |
| 1036   | No file              | `f053f6b2aba9`  |
| 1026   | No file              | `f053f6b2aba9`  |
| 1016   | No file              | `f053f6b2aba9`  |
| 1009   | No file              | `f053f6b2aba9`  |
| 1005   | No file              | `f053f6b2aba9`  |
| 1000   | No file              | `f053f6b2aba9`  |
| 998    | No file              | `f053f6b2aba9`  |
| 990    | No file              | `f053f6b2aba9`  |
| 979    | No file              | `f053f6b2aba9`  |
| 972    | No file              | `f053f6b2aba9`  |
| 963    | No file              | `f053f6b2aba9`  |
| 955    | No file              | `f053f6b2aba9`  |
| 946    | No file              | `f053f6b2aba9`  |
| 938    | No file              | `f053f6b2aba9`  |
| 927    | No file              | `f053f6b2aba9`  |
| 911    | No file              | `f053f6b2aba9`  |
| 904    | No file              | `f053f6b2aba9`  |
| 899    | No file              | `f053f6b2aba9`  |
| 894    | No file              | `f053f6b2aba9`  |
| 885    | No file              | `f053f6b2aba9`  |
| 879    | No file              | `f053f6b2aba9`  |
| 872    | No file              | `f053f6b2aba9`  |
| 864    | No file              | `f053f6b2aba9`  |
| 855    | No file              | `f053f6b2aba9`  |
| 853    | No file              | `f053f6b2aba9`  |
| 845    | No file              | `f053f6b2aba9`  |
| 837    | No file              | `f053f6b2aba9`  |
| 829    | No file              | `f053f6b2aba9`  |
| 822    | No file              | `f053f6b2aba9`  |
| 814    | No file              | `f053f6b2aba9`  |
| 805    | No file              | `f053f6b2aba9`  |
| 794    | No file              | `f053f6b2aba9`  |
| 787    | No file              | `f053f6b2aba9`  |
| 780    | No file              | `f053f6b2aba9`  |
| 771    | No file              | `f053f6b2aba9`  |
| 760    | No file              | `f053f6b2aba9`  |
| 748    | No file              | `f053f6b2aba9`  |
| 741    | No file              | `f053f6b2aba9`  |
| 736    | No file              | `f053f6b2aba9`  |
| 731    | No file              | `f053f6b2aba9`  |
| 723    | No file              | `f053f6b2aba9`  |
| 711    | No file              | `f053f6b2aba9`  |
| 707    | No file              | `f053f6b2aba9`  |
| 697    | No file              | `f053f6b2aba9`  |
| 689    | No file              | `f053f6b2aba9`  |
| 683    | No file              | `f053f6b2aba9`  |
| 678    | No file              | `f053f6b2aba9`  |
| 670    | No file              | `f053f6b2aba9`  |
| 661    | No file              | `f053f6b2aba9`  |
| 656    | No file              | `f053f6b2aba9`  |
| 652    | No file              | `f053f6b2aba9`  |
| 643    | No file              | `f053f6b2aba9`  |
| 637    | No file              | `f053f6b2aba9`  |
| 630    | No file              | `f053f6b2aba9`  |
| 627    | No file              | `f053f6b2aba9`  |
| 621    | No file              | `f053f6b2aba9`  |
| 617    | No file              | `f053f6b2aba9`  |
| 615    | No file              | `f053f6b2aba9`  |
| 606    | No file              | `f053f6b2aba9`  |
| 599    | No file              | `f053f6b2aba9`  |
| 592    | No file              | `f053f6b2aba9`  |
| 586    | No file              | `f053f6b2aba9`  |
| 577    | No file              | `f053f6b2aba9`  |
| 569    | No file              | `f053f6b2aba9`  |
| 561    | No file              | `f053f6b2aba9`  |
| 554    | No file              | `f053f6b2aba9`  |
| 542    | No file              | `f053f6b2aba9`  |
| 532    | No file              | `f053f6b2aba9`  |
| 531    | No file              | `f053f6b2aba9`  |
| 526    | No file              | `f053f6b2aba9`  |
| 521    | No file              | `f053f6b2aba9`  |
| 517    | No file              | `f053f6b2aba9`  |
| 510    | No file              | `f053f6b2aba9`  |
| 508    | No file              | `f053f6b2aba9`  |
| 504    | No file              | `f053f6b2aba9`  |
| 497    | No file              | `f053f6b2aba9`  |
| 491    | No file              | `f053f6b2aba9`  |
| 485    | No file              | `f053f6b2aba9`  |
| 478    | No file              | `f053f6b2aba9`  |
| 472    | No file              | `f053f6b2aba9`  |
| 466    | No file              | `f053f6b2aba9`  |
| 457    | No file              | `f053f6b2aba9`  |
| 452    | No file              | `f053f6b2aba9`  |
| 449    | No file              | `f053f6b2aba9`  |
| 435    | No file              | `f053f6b2aba9`  |

<!-- versions:end -->

## Companion Files

| File                              | Required | Role                                                     |
| --------------------------------- | -------- | -------------------------------------------------------- |
| `itemimprovementoffset.dbss`      | Optional | `key -> (data_offset, data_size)` index, see below; the handler walks the records without it |
| `itemimprovementsource.dbss`      | Optional | The reform stones, see [`itemimprovementsource.dbss`](itemimprovementsource_dbss.md) |

Item names come from LOC type 0 and icons from the `ITEM_ICON` lookup index.

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset  | Type           | Field   | Notes                                                       |
| ------- | -------------- | ------- | ----------------------------------------------------------- |
| `+0x00` | u32            | count   | Number of records; `3,904` on client 3464                   |
| `+0x04` | Record[count]  | records | Back to back to the end of the file; see Record             |

### Record (variable: 25 bytes + item IDs)

| Offset           | Type             | Field          | Notes                                                    |
| ---------------- | ---------------- | -------------- | -------------------------------------------------------- |
| `+0x00`          | u32              | key            | Record key, `1` to `4,949` with gaps; the index's `data_offset` points past it |
| `+0x04`          | u64              | item_count     | `5` or `1`                                               |
| `+0x0C`          | u32[item_count]  | item_ids       | `item_count` item IDs, see below                         |
| `item_ids+0x00`  | u8               | unknown_tail_0 | `0` in every record, see Field Names                     |
| `item_ids+0x01`  | u32              | group          | Reform group, `1` to `37`. Matches `group` of the stones |
| `item_ids+0x05`  | u64              | unknown_list_count | `0` in every record of clients 3258 to 3561          |
| `item_ids+0x0D`  | u16[unknown_list_count] | unknown_list | See Open Questions                                  |

With 5 items, `item_ids[0]` is the result and `item_ids[1]` to `[4]` the input
gear, the same ID four times in all 3,816 such records (client 3464).
Kharazad Necklace (`11697`) to Dawnbound Kharazad Necklace (`11698`) is
stored as `[11698, 11697, 11697, 11697, 11697]`, and Kutum Clavis (`743327`)
to Earthshaking Kutum Clavis (`737423`) as `[737423, 743327 x4]`. The 88
records with 1 item hold 87 Tuvala items, mostly in groups 3, 4 and 5 (Tuvala
Clavis `695190` in groups 4 and 5); see Open Questions.

An item can be the input of several records with different groups and
results; 1,528 items are a result in one record and an input in another.

### `itemimprovementoffset.dbss`

| Offset  | Type             | Field | Notes                                      |
| ------- | ---------------- | ----- | ------------------------------------------ |
| `+0x00` | u32              | count | Equals the `itemimprovement.dbss` count    |
| `+0x04` | Index Row[count] | rows  | No magic, no trailer; see Index Row        |

### Index Row (12 bytes)

| Offset  | Type | Field       | Notes                                   |
| ------- | ---- | ----------- | --------------------------------------- |
| `+0x00` | u32  | key         | Record key                              |
| `+0x04` | u32  | data_offset | Record start + 4, past `key`            |
| `+0x08` | u32  | data_size   | Record size - 4: `41` or `25`           |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`. The rows
are not in file order; on client 3464 every row matches the record walked
from the start of the file.

## Layout 3

The record ends after `group`. Only the Record differs from Layout 4.

### Record (variable: 17 bytes + item IDs)

| Offset          | Type            | Field          | Notes                                       |
| --------------- | --------------- | -------------- | ------------------------------------------- |
| `+0x00`         | u32             | key            |                                             |
| `+0x04`         | u64             | item_count     | `5` in all 2,006 records on client 1784     |
| `+0x0C`         | u32[item_count] | item_ids       |                                             |
| `item_ids+0x00` | u8              | unknown_tail_0 |                                             |
| `item_ids+0x01` | u32             | group          |                                             |

## Layout 2

A u8 follows `group`. Only the Record differs from Layout 3.

### Record (variable: 18 bytes + item IDs)

| Offset          | Type            | Field          | Notes                                       |
| --------------- | --------------- | -------------- | ------------------------------------------- |
| `+0x00`         | u32             | key            |                                             |
| `+0x04`         | u64             | item_count     |                                             |
| `+0x0C`         | u32[item_count] | item_ids       |                                             |
| `item_ids+0x00` | u8              | unknown_tail_0 |                                             |
| `item_ids+0x01` | u32             | group          |                                             |
| `item_ids+0x05` | u8              | unknown_tail_5 | `1` on every record of groups 3 to 6 and on one record each of groups 1 and 2, else `0` |

## Layout 1

The record has no key, so the `data_offset` of an index row is the start of
the record. Only the Record differs from Layout 2.

### Record (variable: 13 bytes + item IDs)

| Offset          | Type            | Field          | Notes                                       |
| --------------- | --------------- | -------------- | ------------------------------------------- |
| `+0x00`         | u64             | item_count     | `0` on some records of clients 1280 to 1324, which name no item |
| `+0x08`         | u32[item_count] | item_ids       |                                             |
| `item_ids+0x00` | u8              | unknown_tail_0 |                                             |
| `item_ids+0x01` | u32             | group          |                                             |

## Field Names

`group` is the column `Grade` of the `Item_ImprovementResult_Table` sheet and
`item_ids` are its columns `groupItem0` to `groupItem4`, checked in the game
code of client 1784. `unknown_tail_0` has no column: the code that loads the
sheet sets it to `1` when a row has exactly two items, and no record has two.

## Notes

- The window is `panel_improvement_all` (`Panel_Window_Improvement_All`). It
  lists gear whose item static status says `isImprovable()`, and stones that
  `getImproveInformation():checkIsValidSubItem(slot)` accepts; both checks run
  in the client, so the Lua does not show how a stone is matched to gear.
- The window text: "You can use Reform Stones to level up gear to the next
  grade. The higher the grade of the Reform stone, the higher the chances of
  acquiring higher grade gear." (`LUA_IMPROVEMENT_DESC_RENEW`).
- [bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor)
  (`internal/tables/itemimprovement.go`) reads the record body as `u32 disc`,
  `u32 0`, result, four bases, a `flag` that is "always N x 256" and 9 zero
  bytes, and drops the 25-byte records. Its `disc` and `0` are the u64
  `item_count` (`5` or `1`, the number of IDs that follow), and its `flag` is
  `group` read as a u32 from one byte early: `0x2100` is group `33`.
- Client 2503 fits no layout: its records end in one more `0` byte than those
  of Layout 3.

## Open Questions

### Which Stone a Record Takes

Several stones share a `group`; they differ in `category` (see
[`itemimprovementsource.dbss`](itemimprovementsource_dbss.md)). Mapping the
input gear's `itemenchant.dbss` `category` byte (`+0x05`) to a stone category,
`1` and `2` (weapons) to `1`, `3` (armor) to `2`, `4` (accessories) to `3` and
`0` (alchemy stones) to `4`, every one of the 3,904 records (client 3464) has
a stone with its group and that category, and the names agree: Behelit's
Heart (`761877`, group 3) meets Crimson Behelit Alchemy Stone Appearance
(category 4, group 3). Whether the client matches by this pair, and what
stone category `5` (Flawless Herald's Crystal) takes, is open.

### Records With One Item

The 88 records with one item ID name Tuvala gear and no result. Groups 3, 4
and 5 are also the groups of the `[Season] Tuvala ... Conversion Stone`
items, so these may be conversions whose result is not one fixed item. What
the client does with them is open.

### What `unknown_list` Holds

The list has values on clients before 3258 only. On client 3251, 368 records
hold the two values `19` and `1300`, and 368 records of group 36 with the
result and the input of those swapped hold `5125`. From client 3258 on the
list is empty in every record.
