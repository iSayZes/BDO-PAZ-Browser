# `plantworker.bss` Format

## Purpose

Worker definition table. The file stores one fixed-size record per worker type/grade, with worker IDs, LOC-backed display names, basic worker stats, upgrade links, and a shared DDS icon path table.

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

| Layout | File              | Known           | Unknown          |
| ------ | ----------------- | --------------- | ---------------- |
| 8      | `plantworker.bss` | 6,734 B (6.7%)  | 93,174 B (93.3%) |
| 7      | `plantworker.bss` | 6,310 B (6.3%)  | 93,174 B (93.7%) |
| 6      | `plantworker.bss` | 5,886 B (5.9%)  | 93,174 B (94.1%) |
| 5      | `plantworker.bss` | 5,686 B (7.5%)  | 70,616 B (92.5%) |
| 4      | `plantworker.bss` | 5,005 B (7.5%)  | 61,789 B (92.5%) |
| 3      | `plantworker.bss` | 6,292 B (12.6%) | 43,456 B (87.4%) |
| 2      | `plantworker.bss` | 6,420 B (12.9%) | 43,456 B (87.1%) |
| 1      | `plantworker.bss` | 6,433 B (12.9%) | 43,456 B (87.1%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 8 | `5b66f5b18d9d`  |
| 3537   | Layout 7 | `5b66f5b18d9d`  |
| 3483   | Layout 7 | `5b66f5b18d9d`  |
| 3482   | Layout 7 | `5b66f5b18d9d`  |
| 3474   | Layout 7 | `5b66f5b18d9d`  |
| 3473   | Layout 7 | `5b66f5b18d9d`  |
| 3464   | Layout 7 | `5b66f5b18d9d`  |
| 3458   | Layout 7 | `5b66f5b18d9d`  |
| 3454   | Layout 7 | `5b66f5b18d9d`  |
| 3444   | Layout 7 | `5b66f5b18d9d`  |
| 3435   | Layout 7 | `5b66f5b18d9d`  |
| 3426   | Layout 7 | `5b66f5b18d9d`  |
| 3418   | Layout 7 | `5b66f5b18d9d`  |
| 3412   | Layout 7 | `5b66f5b18d9d`  |
| 3402   | Layout 7 | `5b66f5b18d9d`  |
| 3396   | Layout 7 | `5b66f5b18d9d`  |
| 3387   | Layout 7 | `5b66f5b18d9d`  |
| 3381   | Layout 7 | `5b66f5b18d9d`  |
| 3373   | Layout 7 | `5b66f5b18d9d`  |
| 3364   | Layout 7 | `5b66f5b18d9d`  |
| 3356   | Layout 7 | `5b66f5b18d9d`  |
| 3349   | Layout 7 | `5b66f5b18d9d`  |
| 3342   | Layout 7 | `5b66f5b18d9d`  |
| 3335   | Layout 7 | `5b66f5b18d9d`  |
| 3326   | Layout 7 | `5b66f5b18d9d`  |
| 3321   | Layout 7 | `5b66f5b18d9d`  |
| 3314   | Layout 7 | `5b66f5b18d9d`  |
| 3303   | Layout 7 | `5b66f5b18d9d`  |
| 3302   | Layout 7 | `5b66f5b18d9d`  |
| 3293   | Layout 7 | `5b66f5b18d9d`  |
| 3283   | Layout 7 | `5b66f5b18d9d`  |
| 3275   | Layout 7 | `5b66f5b18d9d`  |
| 3267   | Layout 7 | `5b66f5b18d9d`  |
| 3258   | Layout 7 | `5b66f5b18d9d`  |
| 3251   | Layout 7 | `5b66f5b18d9d`  |
| 3242   | Layout 7 | `5b66f5b18d9d`  |
| 3235   | Layout 7 | `5b66f5b18d9d`  |
| 3229   | Layout 7 | `5b66f5b18d9d`  |
| 3212   | Layout 7 | `5b66f5b18d9d`  |
| 3203   | Layout 7 | `5b66f5b18d9d`  |
| 3193   | Layout 7 | `5b66f5b18d9d`  |
| 3186   | Layout 7 | `5b66f5b18d9d`  |
| 3177   | Layout 7 | `5b66f5b18d9d`  |
| 3169   | Layout 7 | `5b66f5b18d9d`  |
| 3158   | Layout 7 | `5b66f5b18d9d`  |
| 3151   | Layout 7 | `5b66f5b18d9d`  |
| 3144   | Layout 7 | `5b66f5b18d9d`  |
| 3133   | Layout 7 | `5b66f5b18d9d`  |
| 3125   | Layout 7 | `5b66f5b18d9d`  |
| 3118   | Layout 7 | `5b66f5b18d9d`  |
| 3111   | Layout 7 | `5b66f5b18d9d`  |
| 3103   | Layout 7 | `5b66f5b18d9d`  |
| 3095   | Layout 7 | `5b66f5b18d9d`  |
| 3086   | Layout 7 | `5b66f5b18d9d`  |
| 3072   | Layout 7 | `5b66f5b18d9d`  |
| 3062   | Layout 7 | `5b66f5b18d9d`  |
| 3052   | Layout 7 | `5b66f5b18d9d`  |
| 3045   | Layout 7 | `5b66f5b18d9d`  |
| 3037   | Layout 7 | `5b66f5b18d9d`  |
| 3030   | Layout 7 | `5b66f5b18d9d`  |
| 3021   | Layout 7 | `5b66f5b18d9d`  |
| 3012   | Layout 7 | `5b66f5b18d9d`  |
| 3002   | Layout 7 | `5b66f5b18d9d`  |
| 2995   | Layout 7 | `5b66f5b18d9d`  |
| 2987   | Layout 7 | `5b66f5b18d9d`  |
| 2978   | Layout 7 | `5b66f5b18d9d`  |
| 2970   | Layout 7 | `5b66f5b18d9d`  |
| 2959   | Layout 7 | `5b66f5b18d9d`  |
| 2951   | Layout 7 | `5b66f5b18d9d`  |
| 2942   | Layout 7 | `5b66f5b18d9d`  |
| 2935   | Layout 7 | `5b66f5b18d9d`  |
| 2932   | Layout 7 | `5b66f5b18d9d`  |
| 2923   | Layout 7 | `5b66f5b18d9d`  |
| 2919   | Layout 7 | `5b66f5b18d9d`  |
| 2907   | Layout 7 | `5b66f5b18d9d`  |
| 2900   | Layout 7 | `5b66f5b18d9d`  |
| 2891   | Layout 7 | `5b66f5b18d9d`  |
| 2882   | Layout 7 | `5b66f5b18d9d`  |
| 2872   | Layout 7 | `5b66f5b18d9d`  |
| 2863   | Layout 7 | `5b66f5b18d9d`  |
| 2855   | Layout 7 | `5b66f5b18d9d`  |
| 2849   | Layout 7 | `5b66f5b18d9d`  |
| 2844   | Layout 7 | `5b66f5b18d9d`  |
| 2834   | Layout 7 | `5b66f5b18d9d`  |
| 2825   | Layout 7 | `5b66f5b18d9d`  |
| 2819   | Layout 7 | `5b66f5b18d9d`  |
| 2811   | Layout 7 | `5b66f5b18d9d`  |
| 2803   | Layout 7 | `5b66f5b18d9d`  |
| 2794   | Layout 7 | `5b66f5b18d9d`  |
| 2783   | Layout 7 | `5b66f5b18d9d`  |
| 2774   | Layout 7 | `5b66f5b18d9d`  |
| 2765   | Layout 7 | `5b66f5b18d9d`  |
| 2756   | Layout 7 | `5b66f5b18d9d`  |
| 2750   | Layout 7 | `5b66f5b18d9d`  |
| 2743   | Layout 7 | `5b66f5b18d9d`  |
| 2736   | Layout 7 | `5b66f5b18d9d`  |
| 2726   | Layout 7 | `5b66f5b18d9d`  |
| 2717   | Layout 6 | `5b66f5b18d9d`  |
| 2709   | Layout 6 | `5b66f5b18d9d`  |
| 2703   | Layout 6 | `5b66f5b18d9d`  |
| 2695   | Layout 6 | `5b66f5b18d9d`  |
| 2684   | Layout 6 | `5b66f5b18d9d`  |
| 2672   | Layout 6 | `5b66f5b18d9d`  |
| 2665   | Layout 6 | `5b66f5b18d9d`  |
| 2657   | Layout 6 | `5b66f5b18d9d`  |
| 2649   | Layout 6 | `5b66f5b18d9d`  |
| 2644   | Layout 6 | `5b66f5b18d9d`  |
| 2637   | Layout 6 | `5b66f5b18d9d`  |
| 2629   | Layout 6 | `5b66f5b18d9d`  |
| 2619   | Layout 6 | `5b66f5b18d9d`  |
| 2612   | Layout 6 | `5b66f5b18d9d`  |
| 2606   | Layout 6 | `5b66f5b18d9d`  |
| 2602   | Layout 6 | `5b66f5b18d9d`  |
| 2601   | Layout 6 | `5b66f5b18d9d`  |
| 2592   | Layout 6 | `5b66f5b18d9d`  |
| 2583   | Layout 6 | `5b66f5b18d9d`  |
| 2575   | Layout 6 | `5b66f5b18d9d`  |
| 2567   | Layout 6 | `5b66f5b18d9d`  |
| 2560   | Layout 6 | `5b66f5b18d9d`  |
| 2553   | Layout 6 | `5b66f5b18d9d`  |
| 2545   | Layout 6 | `5b66f5b18d9d`  |
| 2538   | Layout 6 | `5b66f5b18d9d`  |
| 2529   | Layout 6 | `5b66f5b18d9d`  |
| 2519   | Layout 6 | `5b66f5b18d9d`  |
| 2513   | Layout 6 | `5b66f5b18d9d`  |
| 2510   | Layout 6 | `5b66f5b18d9d`  |
| 2507   | Layout 6 | `5b66f5b18d9d`  |
| 2503   | Layout 6 | `5b66f5b18d9d`  |
| 2498   | Layout 6 | `5b66f5b18d9d`  |
| 2492   | Layout 6 | `5b66f5b18d9d`  |
| 2487   | Layout 6 | `5b66f5b18d9d`  |
| 2480   | Layout 6 | `5b66f5b18d9d`  |
| 2474   | Layout 6 | `5b66f5b18d9d`  |
| 2468   | Layout 6 | `5b66f5b18d9d`  |
| 2460   | Layout 6 | `5b66f5b18d9d`  |
| 2453   | Layout 6 | `5b66f5b18d9d`  |
| 2444   | Layout 6 | `5b66f5b18d9d`  |
| 2438   | Layout 6 | `5b66f5b18d9d`  |
| 2434   | Layout 6 | `5b66f5b18d9d`  |
| 2429   | Layout 6 | `5b66f5b18d9d`  |
| 2421   | Layout 6 | `5b66f5b18d9d`  |
| 2414   | Layout 6 | `5b66f5b18d9d`  |
| 2407   | Layout 6 | `5b66f5b18d9d`  |
| 2401   | Layout 6 | `5b66f5b18d9d`  |
| 2397   | Layout 6 | `5b66f5b18d9d`  |
| 2393   | Layout 6 | `5b66f5b18d9d`  |
| 2384   | Layout 6 | `5b66f5b18d9d`  |
| 2378   | Layout 6 | `5b66f5b18d9d`  |
| 2372   | Layout 6 | `5b66f5b18d9d`  |
| 2358   | Layout 6 | `5b66f5b18d9d`  |
| 2352   | Layout 6 | `5b66f5b18d9d`  |
| 2347   | Layout 6 | `5b66f5b18d9d`  |
| 2343   | Layout 6 | `5b66f5b18d9d`  |
| 2335   | Layout 6 | `5b66f5b18d9d`  |
| 2327   | Layout 6 | `5b66f5b18d9d`  |
| 2324   | Layout 6 | `5b66f5b18d9d`  |
| 2319   | Layout 6 | `5b66f5b18d9d`  |
| 2313   | Layout 6 | `5b66f5b18d9d`  |
| 2308   | Layout 6 | `5b66f5b18d9d`  |
| 2302   | Layout 6 | `5b66f5b18d9d`  |
| 2295   | Layout 6 | `5b66f5b18d9d`  |
| 2290   | Layout 6 | `5b66f5b18d9d`  |
| 2284   | Layout 6 | `5b66f5b18d9d`  |
| 2276   | Layout 6 | `5b66f5b18d9d`  |
| 2269   | Layout 6 | `5b66f5b18d9d`  |
| 2259   | Layout 6 | `5b66f5b18d9d`  |
| 2250   | Layout 6 | `5b66f5b18d9d`  |
| 2243   | Layout 6 | `5b66f5b18d9d`  |
| 2235   | Layout 6 | `5b66f5b18d9d`  |
| 2229   | Layout 6 | `5b66f5b18d9d`  |
| 2224   | Layout 6 | `5b66f5b18d9d`  |
| 2218   | Layout 6 | `5b66f5b18d9d`  |
| 2215   | Layout 6 | `5b66f5b18d9d`  |
| 2207   | Layout 5 | `5b66f5b18d9d`  |
| 2203   | Layout 5 | `5b66f5b18d9d`  |
| 2196   | Layout 5 | `5b66f5b18d9d`  |
| 2192   | Layout 5 | `5b66f5b18d9d`  |
| 2189   | Layout 5 | `5b66f5b18d9d`  |
| 2183   | Layout 5 | `5b66f5b18d9d`  |
| 2179   | Layout 5 | `5b66f5b18d9d`  |
| 2171   | Layout 5 | `5b66f5b18d9d`  |
| 2163   | Layout 5 | `5b66f5b18d9d`  |
| 2156   | Layout 5 | `5b66f5b18d9d`  |
| 2151   | Layout 5 | `5b66f5b18d9d`  |
| 2147   | Layout 5 | `5b66f5b18d9d`  |
| 2142   | Layout 5 | `5b66f5b18d9d`  |
| 2138   | Layout 4 | `5b66f5b18d9d`  |
| 2134   | Layout 4 | `5b66f5b18d9d`  |
| 2130   | Layout 4 | `5b66f5b18d9d`  |
| 2122   | Layout 4 | `5b66f5b18d9d`  |
| 2107   | Layout 4 | `5b66f5b18d9d`  |
| 2098   | Layout 4 | `5b66f5b18d9d`  |
| 2089   | Layout 4 | `5b66f5b18d9d`  |
| 2081   | Layout 4 | `5b66f5b18d9d`  |
| 2073   | Layout 4 | `5b66f5b18d9d`  |
| 2067   | Layout 4 | `5b66f5b18d9d`  |
| 2063   | Layout 4 | `5b66f5b18d9d`  |
| 2059   | Layout 4 | `5b66f5b18d9d`  |
| 2052   | Layout 4 | `5b66f5b18d9d`  |
| 2044   | Layout 4 | `5b66f5b18d9d`  |
| 2039   | Layout 4 | `5b66f5b18d9d`  |
| 2032   | Layout 4 | `5b66f5b18d9d`  |
| 2025   | Layout 4 | `5b66f5b18d9d`  |
| 2011   | Layout 4 | `5b66f5b18d9d`  |
| 2005   | Layout 4 | `5b66f5b18d9d`  |
| 2000   | Layout 4 | `5b66f5b18d9d`  |
| 1996   | Layout 4 | `5b66f5b18d9d`  |
| 1991   | Layout 4 | `5b66f5b18d9d`  |
| 1985   | Layout 4 | `5b66f5b18d9d`  |
| 1980   | Layout 4 | `5b66f5b18d9d`  |
| 1969   | Layout 4 | `5b66f5b18d9d`  |
| 1964   | Layout 4 | `5b66f5b18d9d`  |
| 1958   | Layout 4 | `5b66f5b18d9d`  |
| 1950   | Layout 4 | `5b66f5b18d9d`  |
| 1945   | Layout 4 | `5b66f5b18d9d`  |
| 1937   | Layout 4 | `5b66f5b18d9d`  |
| 1933   | Layout 4 | `5b66f5b18d9d`  |
| 1927   | Layout 4 | `5b66f5b18d9d`  |
| 1921   | Layout 4 | `5b66f5b18d9d`  |
| 1914   | Layout 4 | `5b66f5b18d9d`  |
| 1908   | Layout 4 | `5b66f5b18d9d`  |
| 1897   | Layout 4 | `5b66f5b18d9d`  |
| 1892   | Layout 4 | `5b66f5b18d9d`  |
| 1886   | Layout 4 | `5b66f5b18d9d`  |
| 1881   | Layout 4 | `5b66f5b18d9d`  |
| 1871   | Layout 4 | `5b66f5b18d9d`  |
| 1866   | Layout 4 | `5b66f5b18d9d`  |
| 1862   | Layout 4 | `5b66f5b18d9d`  |
| 1854   | Layout 4 | `5b66f5b18d9d`  |
| 1846   | Layout 4 | `5b66f5b18d9d`  |
| 1838   | Layout 4 | `5b66f5b18d9d`  |
| 1832   | Layout 4 | `5b66f5b18d9d`  |
| 1826   | Layout 4 | `5b66f5b18d9d`  |
| 1822   | Layout 4 | `5b66f5b18d9d`  |
| 1818   | Layout 4 | `5b66f5b18d9d`  |
| 1804   | Layout 4 | `5b66f5b18d9d`  |
| 1794   | Layout 4 | `5b66f5b18d9d`  |
| 1790   | Layout 4 | `5b66f5b18d9d`  |
| 1784   | Layout 4 | `5b66f5b18d9d`  |
| 1774   | Layout 4 | `5b66f5b18d9d`  |
| 1771   | Layout 4 | `5b66f5b18d9d`  |
| 1762   | Layout 4 | `5b66f5b18d9d`  |
| 1759   | Layout 4 | `5b66f5b18d9d`  |
| 1754   | Layout 4 | `5b66f5b18d9d`  |
| 1749   | Layout 4 | `5b66f5b18d9d`  |
| 1743   | Layout 4 | `5b66f5b18d9d`  |
| 1737   | Layout 4 | `5b66f5b18d9d`  |
| 1731   | Layout 4 | `5b66f5b18d9d`  |
| 1725   | Layout 4 | `5b66f5b18d9d`  |
| 1717   | Layout 4 | `5b66f5b18d9d`  |
| 1710   | Layout 4 | `5b66f5b18d9d`  |
| 1704   | Layout 4 | `5b66f5b18d9d`  |
| 1698   | Layout 4 | `5b66f5b18d9d`  |
| 1690   | Layout 4 | `5b66f5b18d9d`  |
| 1685   | Layout 4 | `5b66f5b18d9d`  |
| 1680   | Layout 4 | `5b66f5b18d9d`  |
| 1674   | Layout 4 | `5b66f5b18d9d`  |
| 1668   | Layout 4 | `5b66f5b18d9d`  |
| 1659   | Layout 4 | `5b66f5b18d9d`  |
| 1649   | Layout 4 | `5b66f5b18d9d`  |
| 1642   | Layout 4 | `5b66f5b18d9d`  |
| 1636   | Layout 4 | `5b66f5b18d9d`  |
| 1628   | Layout 4 | `5b66f5b18d9d`  |
| 1622   | Layout 4 | `5b66f5b18d9d`  |
| 1614   | Layout 4 | `5b66f5b18d9d`  |
| 1608   | Layout 4 | `5b66f5b18d9d`  |
| 1602   | Layout 4 | `5b66f5b18d9d`  |
| 1598   | Layout 4 | `5b66f5b18d9d`  |
| 1594   | Layout 4 | `5b66f5b18d9d`  |
| 1590   | Layout 4 | `5b66f5b18d9d`  |
| 1587   | Layout 4 | `5b66f5b18d9d`  |
| 1584   | Layout 4 | `5b66f5b18d9d`  |
| 1579   | Layout 4 | `5b66f5b18d9d`  |
| 1572   | Layout 4 | `5b66f5b18d9d`  |
| 1565   | Layout 4 | `5b66f5b18d9d`  |
| 1559   | Layout 4 | `5b66f5b18d9d`  |
| 1554   | Layout 4 | `5b66f5b18d9d`  |
| 1547   | Layout 4 | `5b66f5b18d9d`  |
| 1537   | Layout 4 | `5b66f5b18d9d`  |
| 1529   | Layout 4 | `5b66f5b18d9d`  |
| 1524   | Layout 4 | `5b66f5b18d9d`  |
| 1519   | Layout 4 | `5b66f5b18d9d`  |
| 1509   | Layout 4 | `5b66f5b18d9d`  |
| 1506   | Layout 4 | `5b66f5b18d9d`  |
| 1504   | Layout 4 | `5b66f5b18d9d`  |
| 1500   | Layout 4 | `5b66f5b18d9d`  |
| 1493   | Layout 4 | `5b66f5b18d9d`  |
| 1489   | Layout 4 | `5b66f5b18d9d`  |
| 1485   | Layout 4 | `5b66f5b18d9d`  |
| 1481   | Layout 4 | `5b66f5b18d9d`  |
| 1474   | Layout 4 | `5b66f5b18d9d`  |
| 1466   | Layout 4 | `5b66f5b18d9d`  |
| 1462   | Layout 4 | `5b66f5b18d9d`  |
| 1459   | Layout 4 | `5b66f5b18d9d`  |
| 1453   | Layout 4 | `5b66f5b18d9d`  |
| 1450   | Layout 4 | `5b66f5b18d9d`  |
| 1445   | Layout 4 | `5b66f5b18d9d`  |
| 1439   | Layout 4 | `5b66f5b18d9d`  |
| 1433   | Layout 4 | `5b66f5b18d9d`  |
| 1430   | Layout 4 | `5b66f5b18d9d`  |
| 1426   | Layout 4 | `5b66f5b18d9d`  |
| 1421   | Layout 4 | `5b66f5b18d9d`  |
| 1417   | Layout 4 | `5b66f5b18d9d`  |
| 1416   | Layout 4 | `5b66f5b18d9d`  |
| 1409   | Layout 4 | `5b66f5b18d9d`  |
| 1405   | Layout 4 | `5b66f5b18d9d`  |
| 1401   | Layout 4 | `5b66f5b18d9d`  |
| 1396   | Layout 4 | `5b66f5b18d9d`  |
| 1391   | Layout 4 | `5b66f5b18d9d`  |
| 1390   | Layout 4 | `5b66f5b18d9d`  |
| 1386   | Layout 4 | `5b66f5b18d9d`  |
| 1381   | Layout 4 | `5b66f5b18d9d`  |
| 1379   | Layout 4 | `5b66f5b18d9d`  |
| 1372   | Layout 4 | `5b66f5b18d9d`  |
| 1366   | Layout 4 | `5b66f5b18d9d`  |
| 1364   | Layout 4 | `5b66f5b18d9d`  |
| 1363   | Layout 4 | `5b66f5b18d9d`  |
| 1360   | Layout 4 | `5b66f5b18d9d`  |
| 1358   | Layout 4 | `5b66f5b18d9d`  |
| 1355   | Layout 4 | `5b66f5b18d9d`  |
| 1351   | Layout 4 | `5b66f5b18d9d`  |
| 1348   | Layout 4 | `5b66f5b18d9d`  |
| 1346   | Layout 4 | `5b66f5b18d9d`  |
| 1341   | Layout 4 | `5b66f5b18d9d`  |
| 1340   | Layout 4 | `5b66f5b18d9d`  |
| 1338   | Layout 4 | `5b66f5b18d9d`  |
| 1335   | Layout 4 | `5b66f5b18d9d`  |
| 1333   | Layout 4 | `5b66f5b18d9d`  |
| 1329   | Layout 4 | `5b66f5b18d9d`  |
| 1327   | Layout 4 | `5b66f5b18d9d`  |
| 1324   | Layout 4 | `5b66f5b18d9d`  |
| 1321   | Layout 4 | `5b66f5b18d9d`  |
| 1319   | Layout 4 | `5b66f5b18d9d`  |
| 1318   | Layout 4 | `5b66f5b18d9d`  |
| 1316   | Layout 4 | `5b66f5b18d9d`  |
| 1313   | Layout 4 | `5b66f5b18d9d`  |
| 1311   | Layout 4 | `5b66f5b18d9d`  |
| 1309   | Layout 4 | `5b66f5b18d9d`  |
| 1304   | Layout 4 | `5b66f5b18d9d`  |
| 1292   | Layout 4 | `5b66f5b18d9d`  |
| 1286   | Layout 4 | `5b66f5b18d9d`  |
| 1280   | Layout 4 | `5b66f5b18d9d`  |
| 1276   | Layout 4 | `5b66f5b18d9d`  |
| 1267   | Layout 4 | `5b66f5b18d9d`  |
| 1261   | Layout 4 | `5b66f5b18d9d`  |
| 1256   | Layout 4 | `5b66f5b18d9d`  |
| 1250   | Layout 4 | `5b66f5b18d9d`  |
| 1246   | Layout 4 | `5b66f5b18d9d`  |
| 1239   | Layout 4 | `5b66f5b18d9d`  |
| 1230   | Layout 4 | `5b66f5b18d9d`  |
| 1226   | Layout 4 | `5b66f5b18d9d`  |
| 1220   | Layout 4 | `5b66f5b18d9d`  |
| 1217   | Layout 4 | `5b66f5b18d9d`  |
| 1211   | Layout 4 | `5b66f5b18d9d`  |
| 1210   | Layout 4 | `5b66f5b18d9d`  |
| 1208   | Layout 4 | `5b66f5b18d9d`  |
| 1203   | Layout 4 | `5b66f5b18d9d`  |
| 1197   | Layout 4 | `5b66f5b18d9d`  |
| 1194   | Layout 4 | `5b66f5b18d9d`  |
| 1192   | Layout 4 | `5b66f5b18d9d`  |
| 1187   | Layout 4 | `5b66f5b18d9d`  |
| 1183   | Layout 4 | `5b66f5b18d9d`  |
| 1177   | Layout 4 | `5b66f5b18d9d`  |
| 1173   | Layout 4 | `5b66f5b18d9d`  |
| 1167   | Layout 4 | `5b66f5b18d9d`  |
| 1164   | Layout 4 | `5b66f5b18d9d`  |
| 1156   | Layout 4 | `5b66f5b18d9d`  |
| 1149   | Layout 4 | `5b66f5b18d9d`  |
| 1144   | Layout 4 | `5b66f5b18d9d`  |
| 1137   | Layout 4 | `5b66f5b18d9d`  |
| 1132   | Layout 4 | `5b66f5b18d9d`  |
| 1127   | Layout 4 | `5b66f5b18d9d`  |
| 1122   | Layout 4 | `5b66f5b18d9d`  |
| 1118   | Layout 4 | `5b66f5b18d9d`  |
| 1114   | Layout 4 | `5b66f5b18d9d`  |
| 1109   | Layout 4 | `5b66f5b18d9d`  |
| 1102   | Layout 4 | `5b66f5b18d9d`  |
| 1096   | Layout 4 | `5b66f5b18d9d`  |
| 1088   | Layout 4 | `5b66f5b18d9d`  |
| 1081   | Layout 4 | `5b66f5b18d9d`  |
| 1076   | Layout 4 | `5b66f5b18d9d`  |
| 1069   | Layout 4 | `5b66f5b18d9d`  |
| 1064   | Layout 4 | `5b66f5b18d9d`  |
| 1058   | Layout 4 | `5b66f5b18d9d`  |
| 1051   | Layout 4 | `5b66f5b18d9d`  |
| 1044   | Layout 4 | `5b66f5b18d9d`  |
| 1036   | Layout 4 | `5b66f5b18d9d`  |
| 1026   | Layout 4 | `5b66f5b18d9d`  |
| 1016   | Layout 4 | `5b66f5b18d9d`  |
| 1009   | Layout 4 | `5b66f5b18d9d`  |
| 1005   | Layout 4 | `5b66f5b18d9d`  |
| 1000   | Layout 4 | `5b66f5b18d9d`  |
| 998    | Layout 4 | `5b66f5b18d9d`  |
| 990    | Layout 4 | `5b66f5b18d9d`  |
| 979    | Layout 4 | `5b66f5b18d9d`  |
| 972    | Layout 4 | `5b66f5b18d9d`  |
| 963    | Layout 4 | `5b66f5b18d9d`  |
| 955    | Layout 4 | `5b66f5b18d9d`  |
| 946    | Layout 4 | `5b66f5b18d9d`  |
| 938    | Layout 4 | `5b66f5b18d9d`  |
| 927    | Layout 4 | `5b66f5b18d9d`  |
| 911    | Layout 4 | `5b66f5b18d9d`  |
| 904    | Layout 4 | `5b66f5b18d9d`  |
| 899    | Layout 4 | `5b66f5b18d9d`  |
| 894    | Layout 4 | `5b66f5b18d9d`  |
| 885    | Layout 4 | `5b66f5b18d9d`  |
| 879    | Layout 4 | `5b66f5b18d9d`  |
| 872    | Layout 4 | `5b66f5b18d9d`  |
| 864    | Layout 4 | `5b66f5b18d9d`  |
| 855    | Layout 4 | `5b66f5b18d9d`  |
| 853    | Layout 4 | `5b66f5b18d9d`  |
| 845    | Layout 4 | `5b66f5b18d9d`  |
| 837    | Layout 4 | `5b66f5b18d9d`  |
| 829    | Layout 4 | `5b66f5b18d9d`  |
| 822    | Layout 4 | `5b66f5b18d9d`  |
| 814    | Layout 4 | `5b66f5b18d9d`  |
| 805    | Layout 4 | `5b66f5b18d9d`  |
| 794    | Layout 3 | `5b66f5b18d9d`  |
| 787    | Layout 3 | `5b66f5b18d9d`  |
| 780    | Layout 3 | `5b66f5b18d9d`  |
| 771    | Layout 3 | `5b66f5b18d9d`  |
| 760    | Layout 3 | `5b66f5b18d9d`  |
| 748    | Layout 3 | `5b66f5b18d9d`  |
| 741    | Layout 3 | `5b66f5b18d9d`  |
| 736    | Layout 3 | `5b66f5b18d9d`  |
| 731    | Layout 3 | `5b66f5b18d9d`  |
| 723    | Layout 3 | `5b66f5b18d9d`  |
| 711    | Layout 3 | `5b66f5b18d9d`  |
| 707    | Layout 3 | `5b66f5b18d9d`  |
| 697    | Layout 3 | `5b66f5b18d9d`  |
| 689    | Layout 3 | `5b66f5b18d9d`  |
| 683    | Layout 3 | `5b66f5b18d9d`  |
| 678    | Layout 3 | `5b66f5b18d9d`  |
| 670    | Layout 3 | `5b66f5b18d9d`  |
| 661    | Layout 3 | `5b66f5b18d9d`  |
| 656    | Layout 3 | `5b66f5b18d9d`  |
| 652    | Layout 3 | `5b66f5b18d9d`  |
| 643    | Layout 3 | `5b66f5b18d9d`  |
| 637    | Layout 3 | `5b66f5b18d9d`  |
| 630    | Layout 3 | `5b66f5b18d9d`  |
| 627    | Layout 3 | `5b66f5b18d9d`  |
| 621    | Layout 3 | `5b66f5b18d9d`  |
| 617    | Layout 3 | `5b66f5b18d9d`  |
| 615    | Layout 3 | `5b66f5b18d9d`  |
| 606    | Layout 3 | `5b66f5b18d9d`  |
| 599    | Layout 3 | `5b66f5b18d9d`  |
| 592    | Layout 3 | `5b66f5b18d9d`  |
| 586    | Layout 3 | `5b66f5b18d9d`  |
| 577    | Layout 3 | `5b66f5b18d9d`  |
| 569    | Layout 3 | `5b66f5b18d9d`  |
| 561    | Layout 3 | `5b66f5b18d9d`  |
| 554    | Layout 3 | `5b66f5b18d9d`  |
| 542    | Layout 3 | `5b66f5b18d9d`  |
| 532    | Layout 3 | `5b66f5b18d9d`  |
| 531    | Layout 3 | `5b66f5b18d9d`  |
| 526    | Layout 3 | `5b66f5b18d9d`  |
| 521    | Layout 2 | `5b66f5b18d9d`  |
| 517    | Layout 2 | `5b66f5b18d9d`  |
| 510    | Layout 2 | `5b66f5b18d9d`  |
| 508    | Layout 2 | `5b66f5b18d9d`  |
| 504    | Layout 2 | `5b66f5b18d9d`  |
| 497    | Layout 2 | `5b66f5b18d9d`  |
| 491    | Layout 2 | `5b66f5b18d9d`  |
| 485    | Layout 2 | `5b66f5b18d9d`  |
| 478    | Layout 2 | `5b66f5b18d9d`  |
| 472    | Layout 1 | `5b66f5b18d9d`  |
| 466    | Layout 1 | `5b66f5b18d9d`  |
| 457    | Layout 1 | `5b66f5b18d9d`  |
| 452    | Layout 1 | `5b66f5b18d9d`  |
| 449    | Layout 1 | `5b66f5b18d9d`  |
| 435    | Layout 1 | `5b66f5b18d9d`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                        |
| --------------------- | -------- | ----------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Provides worker display names via LOC type `6`, `str_id4=0` |

All multi-byte values are little-endian.

## Layout 8

Client 3561 widened `worker_id` and `next_worker_id`, which are character keys,
to u32. The hex in an `unknown_<hex>` name is the offset in Layout 7.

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
| `+0x08`  | u16        | unknown_04      | Non-zero on 34 of 106 records on client 3473 (1011, 2001 to 2018), `0` on the rest |
| `+0x0A`  | u32        | lop_exchange_key | [`itemexchangesource.bss`](itemexchangesource_bss.md) key of the exchange the worker runs when pruning a garden, `28023` to `28027`, see Garden Exchanges |
| `+0x0E`  | u32        | pest_control_exchange_key | `itemexchangesource.bss` key of the exchange the worker runs when killing pests in a garden, `28028` to `28032` |
| `+0x12`  | u32        | move_speed      | Move speed × 100 (`200` is 2.00 in game)            |
| `+0x16`  | u32        | stamina         | Worker stamina                                     |
| `+0x1A`  | u32        | luck            | Luck × 10,000 (`50000` is 5.00 in game)             |
| `+0x1E`  | u8         | unknown_1a      |                                                    |
| `+0x1F`  | u32        | icon_index      | Zero-based index into the trailing icon path table |
| `+0x23`  | bytes[336] | unknown_1f      | See Open Questions                                 |
| `+0x173` | u32        | base_work_speed | Work speed × 1,000,000 (`30000000` is 30.00)        |
| `+0x177` | bytes[540] | unknown_173     | See Open Questions                                 |
| `+0x393` | u8         | worker_species  | `0` Goblin to `8` Shellfolk, see [`plantzone.dbss`](../dbss/plantzone_dbss.md#worker_species-values) |

Records are fixed-size `0x394` byte structs. Remaining bytes contain many stat/progression values that are not fully named yet.

## Layout 7

`worker_id` and `next_worker_id` are u16.

### Worker Record (912 bytes)

| Offset   | Type       | Field                     | Notes |
| -------- | ---------- | ------------------------- | ----- |
| `+0x00`  | u16        | worker_id                 |       |
| `+0x02`  | u16        | next_worker_id            |       |
| `+0x04`  | u16        | unknown_04                |       |
| `+0x06`  | u32        | lop_exchange_key          |       |
| `+0x0A`  | u32        | pest_control_exchange_key |       |
| `+0x0E`  | u32        | move_speed                |       |
| `+0x12`  | u32        | stamina                   |       |
| `+0x16`  | u32        | luck                      |       |
| `+0x1A`  | u8         | unknown_1a                |       |
| `+0x1B`  | u32        | icon_index                |       |
| `+0x1F`  | bytes[336] | unknown_1f                |       |
| `+0x16F` | u32        | base_work_speed           |       |
| `+0x173` | bytes[540] | unknown_173               |       |
| `+0x38F` | u8         | worker_species            |       |

## Layout 6

The two exchange keys are u16.

### Worker Record (908 bytes)

| Offset   | Type       | Field                     | Notes |
| -------- | ---------- | ------------------------- | ----- |
| `+0x00`  | u16        | worker_id                 |       |
| `+0x02`  | u16        | next_worker_id            |       |
| `+0x04`  | u16        | unknown_04                |       |
| `+0x06`  | u16        | lop_exchange_key          |       |
| `+0x08`  | u16        | pest_control_exchange_key |       |
| `+0x0A`  | u32        | move_speed                |       |
| `+0x0E`  | u32        | stamina                   |       |
| `+0x12`  | u32        | luck                      |       |
| `+0x16`  | u8         | unknown_1a                |       |
| `+0x17`  | u32        | icon_index                |       |
| `+0x1B`  | bytes[336] | unknown_1f                |       |
| `+0x16B` | u32        | base_work_speed           |       |
| `+0x16F` | bytes[540] | unknown_173               |       |
| `+0x38B` | u8         | worker_species            |       |

## Layout 5

The two unknown blocks are shorter, 256 and 420 bytes.

### Worker Record (708 bytes)

| Offset   | Type       | Field                     | Notes |
| -------- | ---------- | ------------------------- | ----- |
| `+0x00`  | u16        | worker_id                 |       |
| `+0x02`  | u16        | next_worker_id            |       |
| `+0x04`  | u16        | unknown_04                |       |
| `+0x06`  | u16        | lop_exchange_key          |       |
| `+0x08`  | u16        | pest_control_exchange_key |       |
| `+0x0A`  | u32        | move_speed                |       |
| `+0x0E`  | u32        | stamina                   |       |
| `+0x12`  | u32        | luck                      |       |
| `+0x16`  | u8         | unknown_1a                |       |
| `+0x17`  | u32        | icon_index                |       |
| `+0x1B`  | bytes[256] | unknown_1f                |       |
| `+0x11B` | u32        | base_work_speed           |       |
| `+0x11F` | bytes[420] | unknown_173               |       |
| `+0x2C3` | u8         | worker_species            |       |

## Layout 4

The record has no `worker_species`. On client 1784 the file holds 89 records.

### Worker Record (707 bytes)

| Offset   | Type       | Field                     | Notes |
| -------- | ---------- | ------------------------- | ----- |
| `+0x00`  | u16        | worker_id                 |       |
| `+0x02`  | u16        | next_worker_id            |       |
| `+0x04`  | u16        | unknown_04                |       |
| `+0x06`  | u16        | lop_exchange_key          |       |
| `+0x08`  | u16        | pest_control_exchange_key |       |
| `+0x0A`  | u32        | move_speed                |       |
| `+0x0E`  | u32        | stamina                   |       |
| `+0x12`  | u32        | luck                      |       |
| `+0x16`  | u8         | unknown_1a                |       |
| `+0x17`  | u32        | icon_index                |       |
| `+0x1B`  | bytes[256] | unknown_1f                |       |
| `+0x11B` | u32        | base_work_speed           |       |
| `+0x11F` | bytes[420] | unknown_173               |       |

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
| `+0x04`           | u16        | unknown_04                |                                 |
| `+0x06`           | u16        | lop_exchange_key          |                                 |
| `+0x08`           | u16        | pest_control_exchange_key |                                 |
| `+0x0A`           | u32        | move_speed                |                                 |
| `+0x0E`           | u32        | stamina                   |                                 |
| `+0x12`           | u32        | luck                      |                                 |
| `+0x16`           | u8         | unknown_1a                |                                 |
| `+0x17`           | str8       | icon_path                 | DDS path without a trailing NUL |
| `icon_path+0x00`  | bytes[256] | unknown_1f                |                                 |
| `icon_path+0x100` | u32        | base_work_speed           |                                 |
| `icon_path+0x104` | bytes[420] | unknown_173               |                                 |

## Layout 2

The record repeats `worker_id`.

### Worker Record (variable: 713 bytes + icon path)

| Offset            | Type       | Field                     | Notes                         |
| ----------------- | ---------- | ------------------------- | ----------------------------- |
| `+0x00`           | u16        | worker_id                 |                               |
| `+0x02`           | u16        | worker_id_dup             | Equals `worker_id` on every record |
| `+0x04`           | u16        | next_worker_id            |                               |
| `+0x06`           | u16        | unknown_04                |                               |
| `+0x08`           | u16        | lop_exchange_key          |                               |
| `+0x0A`           | u16        | pest_control_exchange_key |                               |
| `+0x0C`           | u32        | move_speed                |                               |
| `+0x10`           | u32        | stamina                   |                               |
| `+0x14`           | u32        | luck                      |                               |
| `+0x18`           | u8         | unknown_1a                |                               |
| `+0x19`           | str8       | icon_path                 |                               |
| `icon_path+0x00`  | bytes[256] | unknown_1f                |                               |
| `icon_path+0x100` | u32        | base_work_speed           |                               |
| `icon_path+0x104` | bytes[420] | unknown_173               |                               |

## Layout 1

The icon path sits inside the second unknown block.

### Worker Record (variable: 713 bytes + icon path)

| Offset           | Type       | Field                     | Notes                         |
| ---------------- | ---------- | ------------------------- | ----------------------------- |
| `+0x00`          | u16        | worker_id                 |                               |
| `+0x02`          | u16        | worker_id_dup             | Equals `worker_id` on every record |
| `+0x04`          | u16        | next_worker_id            |                               |
| `+0x06`          | u16        | unknown_04                |                               |
| `+0x08`          | u16        | lop_exchange_key          |                               |
| `+0x0A`          | u16        | pest_control_exchange_key |                               |
| `+0x0C`          | u32        | move_speed                |                               |
| `+0x10`          | u32        | stamina                   |                               |
| `+0x14`          | u32        | luck                      |                               |
| `+0x18`          | u8         | unknown_1a                |                               |
| `+0x19`          | bytes[256] | unknown_1f                |                               |
| `+0x119`         | u32        | base_work_speed           |                               |
| `+0x11D`         | bytes[272] | unknown_173               | The first 272 bytes of the block |
| `+0x22D`         | str8       | icon_path                 |                               |
| `icon_path+0x00` | bytes[148] | unknown_icon_path_00      | The rest of the block         |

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

## Open Questions

### Remaining Progression/Stat Arrays

The arrays `unknown_1f` and `unknown_173` are not fully identified.
