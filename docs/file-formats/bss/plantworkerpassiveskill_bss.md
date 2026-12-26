# `plantworkerpassiveskill.bss` Format

## Purpose

Worker passive skill table. The file stores passive skill IDs, inline Korean fallback strings, DDS icon paths, and effect parameter fields used by worker skill UI rows. User-facing names and descriptions should prefer LOC type `22` when available.


## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes  | Records                    | Row bytes                  |
| ------ | -------------- | ----------------------------- | ------ | -------------------------- | -------------------------- |
| 4      | 1280 and later | `plantworkerpassiveskill.bss` | 7,469  | 43 Effect, 42 Skill Record | 16                         |
| 3      | 805 to 1276    | `plantworkerpassiveskill.bss` | 12,750 | 72 Effect, 71 Skill Record | 16                         |
| 2      | 554 to 794     | `plantworkerpassiveskill.bss` | 19,036 | 72 Effect, 71 Skill Record | 16                         |
| 1      | 435 to 542     | `plantworkerpassiveskill.bss` | 17,068 | 71 Skill Record            | 168 to 314, 240 on average |

| Layout | File                          | Known            | Unknown      |
| ------ | ----------------------------- | ---------------- | ------------ |
| 4      | `plantworkerpassiveskill.bss` | 7,133 B (95.5%)  | 336 B (4.5%) |
| 3      | `plantworkerpassiveskill.bss` | 12,466 B (97.8%) | 284 B (2.2%) |
| 2      | `plantworkerpassiveskill.bss` | 18,752 B (98.5%) | 284 B (1.5%) |
| 1      | `plantworkerpassiveskill.bss` | 16,784 B (98.3%) | 284 B (1.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 4 | `e5ae84b77ce8`  |
| 3537   | Layout 4 | `e5ae84b77ce8`  |
| 3483   | Layout 4 | `e5ae84b77ce8`  |
| 3482   | Layout 4 | `e5ae84b77ce8`  |
| 3474   | Layout 4 | `e5ae84b77ce8`  |
| 3473   | Layout 4 | `e5ae84b77ce8`  |
| 3464   | Layout 4 | `e5ae84b77ce8`  |
| 3458   | Layout 4 | `e5ae84b77ce8`  |
| 3454   | Layout 4 | `e5ae84b77ce8`  |
| 3444   | Layout 4 | `e5ae84b77ce8`  |
| 3435   | Layout 4 | `e5ae84b77ce8`  |
| 3426   | Layout 4 | `e5ae84b77ce8`  |
| 3418   | Layout 4 | `e5ae84b77ce8`  |
| 3412   | Layout 4 | `e5ae84b77ce8`  |
| 3402   | Layout 4 | `e5ae84b77ce8`  |
| 3396   | Layout 4 | `e5ae84b77ce8`  |
| 3387   | Layout 4 | `e5ae84b77ce8`  |
| 3381   | Layout 4 | `e5ae84b77ce8`  |
| 3373   | Layout 4 | `e5ae84b77ce8`  |
| 3364   | Layout 4 | `e5ae84b77ce8`  |
| 3356   | Layout 4 | `e5ae84b77ce8`  |
| 3349   | Layout 4 | `e5ae84b77ce8`  |
| 3342   | Layout 4 | `e5ae84b77ce8`  |
| 3335   | Layout 4 | `e5ae84b77ce8`  |
| 3326   | Layout 4 | `e5ae84b77ce8`  |
| 3321   | Layout 4 | `e5ae84b77ce8`  |
| 3314   | Layout 4 | `e5ae84b77ce8`  |
| 3303   | Layout 4 | `e5ae84b77ce8`  |
| 3302   | Layout 4 | `e5ae84b77ce8`  |
| 3293   | Layout 4 | `e5ae84b77ce8`  |
| 3283   | Layout 4 | `e5ae84b77ce8`  |
| 3275   | Layout 4 | `e5ae84b77ce8`  |
| 3267   | Layout 4 | `e5ae84b77ce8`  |
| 3258   | Layout 4 | `e5ae84b77ce8`  |
| 3251   | Layout 4 | `e5ae84b77ce8`  |
| 3242   | Layout 4 | `e5ae84b77ce8`  |
| 3235   | Layout 4 | `e5ae84b77ce8`  |
| 3229   | Layout 4 | `e5ae84b77ce8`  |
| 3212   | Layout 4 | `e5ae84b77ce8`  |
| 3203   | Layout 4 | `e5ae84b77ce8`  |
| 3193   | Layout 4 | `e5ae84b77ce8`  |
| 3186   | Layout 4 | `e5ae84b77ce8`  |
| 3177   | Layout 4 | `e5ae84b77ce8`  |
| 3169   | Layout 4 | `e5ae84b77ce8`  |
| 3158   | Layout 4 | `e5ae84b77ce8`  |
| 3151   | Layout 4 | `e5ae84b77ce8`  |
| 3144   | Layout 4 | `e5ae84b77ce8`  |
| 3133   | Layout 4 | `e5ae84b77ce8`  |
| 3125   | Layout 4 | `e5ae84b77ce8`  |
| 3118   | Layout 4 | `e5ae84b77ce8`  |
| 3111   | Layout 4 | `e5ae84b77ce8`  |
| 3103   | Layout 4 | `e5ae84b77ce8`  |
| 3095   | Layout 4 | `e5ae84b77ce8`  |
| 3086   | Layout 4 | `e5ae84b77ce8`  |
| 3072   | Layout 4 | `e5ae84b77ce8`  |
| 3062   | Layout 4 | `e5ae84b77ce8`  |
| 3052   | Layout 4 | `e5ae84b77ce8`  |
| 3045   | Layout 4 | `e5ae84b77ce8`  |
| 3037   | Layout 4 | `e5ae84b77ce8`  |
| 3030   | Layout 4 | `e5ae84b77ce8`  |
| 3021   | Layout 4 | `e5ae84b77ce8`  |
| 3012   | Layout 4 | `e5ae84b77ce8`  |
| 3002   | Layout 4 | `e5ae84b77ce8`  |
| 2995   | Layout 4 | `e5ae84b77ce8`  |
| 2987   | Layout 4 | `e5ae84b77ce8`  |
| 2978   | Layout 4 | `e5ae84b77ce8`  |
| 2970   | Layout 4 | `e5ae84b77ce8`  |
| 2959   | Layout 4 | `e5ae84b77ce8`  |
| 2951   | Layout 4 | `e5ae84b77ce8`  |
| 2942   | Layout 4 | `e5ae84b77ce8`  |
| 2935   | Layout 4 | `e5ae84b77ce8`  |
| 2932   | Layout 4 | `e5ae84b77ce8`  |
| 2923   | Layout 4 | `e5ae84b77ce8`  |
| 2919   | Layout 4 | `e5ae84b77ce8`  |
| 2907   | Layout 4 | `e5ae84b77ce8`  |
| 2900   | Layout 4 | `e5ae84b77ce8`  |
| 2891   | Layout 4 | `e5ae84b77ce8`  |
| 2882   | Layout 4 | `e5ae84b77ce8`  |
| 2872   | Layout 4 | `e5ae84b77ce8`  |
| 2863   | Layout 4 | `e5ae84b77ce8`  |
| 2855   | Layout 4 | `e5ae84b77ce8`  |
| 2849   | Layout 4 | `e5ae84b77ce8`  |
| 2844   | Layout 4 | `e5ae84b77ce8`  |
| 2834   | Layout 4 | `e5ae84b77ce8`  |
| 2825   | Layout 4 | `e5ae84b77ce8`  |
| 2819   | Layout 4 | `e5ae84b77ce8`  |
| 2811   | Layout 4 | `e5ae84b77ce8`  |
| 2803   | Layout 4 | `e5ae84b77ce8`  |
| 2794   | Layout 4 | `e5ae84b77ce8`  |
| 2783   | Layout 4 | `e5ae84b77ce8`  |
| 2774   | Layout 4 | `e5ae84b77ce8`  |
| 2765   | Layout 4 | `e5ae84b77ce8`  |
| 2756   | Layout 4 | `e5ae84b77ce8`  |
| 2750   | Layout 4 | `e5ae84b77ce8`  |
| 2743   | Layout 4 | `e5ae84b77ce8`  |
| 2736   | Layout 4 | `e5ae84b77ce8`  |
| 2726   | Layout 4 | `e5ae84b77ce8`  |
| 2717   | Layout 4 | `e5ae84b77ce8`  |
| 2709   | Layout 4 | `e5ae84b77ce8`  |
| 2703   | Layout 4 | `e5ae84b77ce8`  |
| 2695   | Layout 4 | `e5ae84b77ce8`  |
| 2684   | Layout 4 | `e5ae84b77ce8`  |
| 2672   | Layout 4 | `e5ae84b77ce8`  |
| 2665   | Layout 4 | `e5ae84b77ce8`  |
| 2657   | Layout 4 | `e5ae84b77ce8`  |
| 2649   | Layout 4 | `e5ae84b77ce8`  |
| 2644   | Layout 4 | `e5ae84b77ce8`  |
| 2637   | Layout 4 | `e5ae84b77ce8`  |
| 2629   | Layout 4 | `e5ae84b77ce8`  |
| 2619   | Layout 4 | `e5ae84b77ce8`  |
| 2612   | Layout 4 | `e5ae84b77ce8`  |
| 2606   | Layout 4 | `e5ae84b77ce8`  |
| 2602   | Layout 4 | `e5ae84b77ce8`  |
| 2601   | Layout 4 | `e5ae84b77ce8`  |
| 2592   | Layout 4 | `e5ae84b77ce8`  |
| 2583   | Layout 4 | `e5ae84b77ce8`  |
| 2575   | Layout 4 | `e5ae84b77ce8`  |
| 2567   | Layout 4 | `e5ae84b77ce8`  |
| 2560   | Layout 4 | `e5ae84b77ce8`  |
| 2553   | Layout 4 | `e5ae84b77ce8`  |
| 2545   | Layout 4 | `e5ae84b77ce8`  |
| 2538   | Layout 4 | `e5ae84b77ce8`  |
| 2529   | Layout 4 | `e5ae84b77ce8`  |
| 2519   | Layout 4 | `e5ae84b77ce8`  |
| 2513   | Layout 4 | `e5ae84b77ce8`  |
| 2510   | Layout 4 | `e5ae84b77ce8`  |
| 2507   | Layout 4 | `e5ae84b77ce8`  |
| 2503   | Layout 4 | `e5ae84b77ce8`  |
| 2498   | Layout 4 | `e5ae84b77ce8`  |
| 2492   | Layout 4 | `e5ae84b77ce8`  |
| 2487   | Layout 4 | `e5ae84b77ce8`  |
| 2480   | Layout 4 | `e5ae84b77ce8`  |
| 2474   | Layout 4 | `e5ae84b77ce8`  |
| 2468   | Layout 4 | `e5ae84b77ce8`  |
| 2460   | Layout 4 | `e5ae84b77ce8`  |
| 2453   | Layout 4 | `e5ae84b77ce8`  |
| 2444   | Layout 4 | `e5ae84b77ce8`  |
| 2438   | Layout 4 | `e5ae84b77ce8`  |
| 2434   | Layout 4 | `e5ae84b77ce8`  |
| 2429   | Layout 4 | `e5ae84b77ce8`  |
| 2421   | Layout 4 | `e5ae84b77ce8`  |
| 2414   | Layout 4 | `e5ae84b77ce8`  |
| 2407   | Layout 4 | `e5ae84b77ce8`  |
| 2401   | Layout 4 | `e5ae84b77ce8`  |
| 2397   | Layout 4 | `e5ae84b77ce8`  |
| 2393   | Layout 4 | `e5ae84b77ce8`  |
| 2384   | Layout 4 | `e5ae84b77ce8`  |
| 2378   | Layout 4 | `e5ae84b77ce8`  |
| 2372   | Layout 4 | `e5ae84b77ce8`  |
| 2358   | Layout 4 | `e5ae84b77ce8`  |
| 2352   | Layout 4 | `e5ae84b77ce8`  |
| 2347   | Layout 4 | `e5ae84b77ce8`  |
| 2343   | Layout 4 | `e5ae84b77ce8`  |
| 2335   | Layout 4 | `e5ae84b77ce8`  |
| 2327   | Layout 4 | `e5ae84b77ce8`  |
| 2324   | Layout 4 | `e5ae84b77ce8`  |
| 2319   | Layout 4 | `e5ae84b77ce8`  |
| 2313   | Layout 4 | `e5ae84b77ce8`  |
| 2308   | Layout 4 | `e5ae84b77ce8`  |
| 2302   | Layout 4 | `e5ae84b77ce8`  |
| 2295   | Layout 4 | `e5ae84b77ce8`  |
| 2290   | Layout 4 | `e5ae84b77ce8`  |
| 2284   | Layout 4 | `e5ae84b77ce8`  |
| 2276   | Layout 4 | `e5ae84b77ce8`  |
| 2269   | Layout 4 | `e5ae84b77ce8`  |
| 2259   | Layout 4 | `e5ae84b77ce8`  |
| 2250   | Layout 4 | `e5ae84b77ce8`  |
| 2243   | Layout 4 | `e5ae84b77ce8`  |
| 2235   | Layout 4 | `e5ae84b77ce8`  |
| 2229   | Layout 4 | `e5ae84b77ce8`  |
| 2224   | Layout 4 | `e5ae84b77ce8`  |
| 2218   | Layout 4 | `e5ae84b77ce8`  |
| 2215   | Layout 4 | `e5ae84b77ce8`  |
| 2207   | Layout 4 | `e5ae84b77ce8`  |
| 2203   | Layout 4 | `e5ae84b77ce8`  |
| 2196   | Layout 4 | `e5ae84b77ce8`  |
| 2192   | Layout 4 | `e5ae84b77ce8`  |
| 2189   | Layout 4 | `e5ae84b77ce8`  |
| 2183   | Layout 4 | `e5ae84b77ce8`  |
| 2179   | Layout 4 | `e5ae84b77ce8`  |
| 2171   | Layout 4 | `e5ae84b77ce8`  |
| 2163   | Layout 4 | `e5ae84b77ce8`  |
| 2156   | Layout 4 | `e5ae84b77ce8`  |
| 2151   | Layout 4 | `e5ae84b77ce8`  |
| 2147   | Layout 4 | `e5ae84b77ce8`  |
| 2142   | Layout 4 | `e5ae84b77ce8`  |
| 2138   | Layout 4 | `e5ae84b77ce8`  |
| 2134   | Layout 4 | `e5ae84b77ce8`  |
| 2130   | Layout 4 | `e5ae84b77ce8`  |
| 2122   | Layout 4 | `e5ae84b77ce8`  |
| 2107   | Layout 4 | `e5ae84b77ce8`  |
| 2098   | Layout 4 | `e5ae84b77ce8`  |
| 2089   | Layout 4 | `e5ae84b77ce8`  |
| 2081   | Layout 4 | `e5ae84b77ce8`  |
| 2073   | Layout 4 | `e5ae84b77ce8`  |
| 2067   | Layout 4 | `e5ae84b77ce8`  |
| 2063   | Layout 4 | `e5ae84b77ce8`  |
| 2059   | Layout 4 | `e5ae84b77ce8`  |
| 2052   | Layout 4 | `e5ae84b77ce8`  |
| 2044   | Layout 4 | `e5ae84b77ce8`  |
| 2039   | Layout 4 | `e5ae84b77ce8`  |
| 2032   | Layout 4 | `e5ae84b77ce8`  |
| 2025   | Layout 4 | `e5ae84b77ce8`  |
| 2011   | Layout 4 | `e5ae84b77ce8`  |
| 2005   | Layout 4 | `e5ae84b77ce8`  |
| 2000   | Layout 4 | `e5ae84b77ce8`  |
| 1996   | Layout 4 | `e5ae84b77ce8`  |
| 1991   | Layout 4 | `e5ae84b77ce8`  |
| 1985   | Layout 4 | `e5ae84b77ce8`  |
| 1980   | Layout 4 | `e5ae84b77ce8`  |
| 1969   | Layout 4 | `e5ae84b77ce8`  |
| 1964   | Layout 4 | `e5ae84b77ce8`  |
| 1958   | Layout 4 | `e5ae84b77ce8`  |
| 1950   | Layout 4 | `e5ae84b77ce8`  |
| 1945   | Layout 4 | `e5ae84b77ce8`  |
| 1937   | Layout 4 | `e5ae84b77ce8`  |
| 1933   | Layout 4 | `e5ae84b77ce8`  |
| 1927   | Layout 4 | `e5ae84b77ce8`  |
| 1921   | Layout 4 | `e5ae84b77ce8`  |
| 1914   | Layout 4 | `e5ae84b77ce8`  |
| 1908   | Layout 4 | `e5ae84b77ce8`  |
| 1897   | Layout 4 | `e5ae84b77ce8`  |
| 1892   | Layout 4 | `e5ae84b77ce8`  |
| 1886   | Layout 4 | `e5ae84b77ce8`  |
| 1881   | Layout 4 | `e5ae84b77ce8`  |
| 1871   | Layout 4 | `e5ae84b77ce8`  |
| 1866   | Layout 4 | `e5ae84b77ce8`  |
| 1862   | Layout 4 | `e5ae84b77ce8`  |
| 1854   | Layout 4 | `e5ae84b77ce8`  |
| 1846   | Layout 4 | `e5ae84b77ce8`  |
| 1838   | Layout 4 | `e5ae84b77ce8`  |
| 1832   | Layout 4 | `e5ae84b77ce8`  |
| 1826   | Layout 4 | `e5ae84b77ce8`  |
| 1822   | Layout 4 | `e5ae84b77ce8`  |
| 1818   | Layout 4 | `e5ae84b77ce8`  |
| 1804   | Layout 4 | `e5ae84b77ce8`  |
| 1794   | Layout 4 | `e5ae84b77ce8`  |
| 1790   | Layout 4 | `e5ae84b77ce8`  |
| 1784   | Layout 4 | `e5ae84b77ce8`  |
| 1774   | Layout 4 | `e5ae84b77ce8`  |
| 1771   | Layout 4 | `e5ae84b77ce8`  |
| 1762   | Layout 4 | `e5ae84b77ce8`  |
| 1759   | Layout 4 | `e5ae84b77ce8`  |
| 1754   | Layout 4 | `e5ae84b77ce8`  |
| 1749   | Layout 4 | `e5ae84b77ce8`  |
| 1743   | Layout 4 | `e5ae84b77ce8`  |
| 1737   | Layout 4 | `e5ae84b77ce8`  |
| 1731   | Layout 4 | `e5ae84b77ce8`  |
| 1725   | Layout 4 | `e5ae84b77ce8`  |
| 1717   | Layout 4 | `e5ae84b77ce8`  |
| 1710   | Layout 4 | `e5ae84b77ce8`  |
| 1704   | Layout 4 | `e5ae84b77ce8`  |
| 1698   | Layout 4 | `e5ae84b77ce8`  |
| 1690   | Layout 4 | `e5ae84b77ce8`  |
| 1685   | Layout 4 | `e5ae84b77ce8`  |
| 1680   | Layout 4 | `e5ae84b77ce8`  |
| 1674   | Layout 4 | `e5ae84b77ce8`  |
| 1668   | Layout 4 | `e5ae84b77ce8`  |
| 1659   | Layout 4 | `e5ae84b77ce8`  |
| 1649   | Layout 4 | `e5ae84b77ce8`  |
| 1642   | Layout 4 | `e5ae84b77ce8`  |
| 1636   | Layout 4 | `e5ae84b77ce8`  |
| 1628   | Layout 4 | `e5ae84b77ce8`  |
| 1622   | Layout 4 | `e5ae84b77ce8`  |
| 1614   | Layout 4 | `e5ae84b77ce8`  |
| 1608   | Layout 4 | `e5ae84b77ce8`  |
| 1602   | Layout 4 | `e5ae84b77ce8`  |
| 1598   | Layout 4 | `e5ae84b77ce8`  |
| 1594   | Layout 4 | `e5ae84b77ce8`  |
| 1590   | Layout 4 | `e5ae84b77ce8`  |
| 1587   | Layout 4 | `e5ae84b77ce8`  |
| 1584   | Layout 4 | `e5ae84b77ce8`  |
| 1579   | Layout 4 | `e5ae84b77ce8`  |
| 1572   | Layout 4 | `e5ae84b77ce8`  |
| 1565   | Layout 4 | `e5ae84b77ce8`  |
| 1559   | Layout 4 | `e5ae84b77ce8`  |
| 1554   | Layout 4 | `e5ae84b77ce8`  |
| 1547   | Layout 4 | `e5ae84b77ce8`  |
| 1537   | Layout 4 | `e5ae84b77ce8`  |
| 1529   | Layout 4 | `e5ae84b77ce8`  |
| 1524   | Layout 4 | `e5ae84b77ce8`  |
| 1519   | Layout 4 | `e5ae84b77ce8`  |
| 1509   | Layout 4 | `e5ae84b77ce8`  |
| 1506   | Layout 4 | `e5ae84b77ce8`  |
| 1504   | Layout 4 | `e5ae84b77ce8`  |
| 1500   | Layout 4 | `e5ae84b77ce8`  |
| 1493   | Layout 4 | `e5ae84b77ce8`  |
| 1489   | Layout 4 | `e5ae84b77ce8`  |
| 1485   | Layout 4 | `e5ae84b77ce8`  |
| 1481   | Layout 4 | `e5ae84b77ce8`  |
| 1474   | Layout 4 | `e5ae84b77ce8`  |
| 1466   | Layout 4 | `e5ae84b77ce8`  |
| 1462   | Layout 4 | `e5ae84b77ce8`  |
| 1459   | Layout 4 | `e5ae84b77ce8`  |
| 1453   | Layout 4 | `e5ae84b77ce8`  |
| 1450   | Layout 4 | `e5ae84b77ce8`  |
| 1445   | Layout 4 | `e5ae84b77ce8`  |
| 1439   | Layout 4 | `e5ae84b77ce8`  |
| 1433   | Layout 4 | `e5ae84b77ce8`  |
| 1430   | Layout 4 | `e5ae84b77ce8`  |
| 1426   | Layout 4 | `e5ae84b77ce8`  |
| 1421   | Layout 4 | `e5ae84b77ce8`  |
| 1417   | Layout 4 | `e5ae84b77ce8`  |
| 1416   | Layout 4 | `e5ae84b77ce8`  |
| 1409   | Layout 4 | `e5ae84b77ce8`  |
| 1405   | Layout 4 | `e5ae84b77ce8`  |
| 1401   | Layout 4 | `e5ae84b77ce8`  |
| 1396   | Layout 4 | `e5ae84b77ce8`  |
| 1391   | Layout 4 | `e5ae84b77ce8`  |
| 1390   | Layout 4 | `e5ae84b77ce8`  |
| 1386   | Layout 4 | `e5ae84b77ce8`  |
| 1381   | Layout 4 | `e5ae84b77ce8`  |
| 1379   | Layout 4 | `e5ae84b77ce8`  |
| 1372   | Layout 4 | `e5ae84b77ce8`  |
| 1366   | Layout 4 | `e5ae84b77ce8`  |
| 1364   | Layout 4 | `e5ae84b77ce8`  |
| 1363   | Layout 4 | `e5ae84b77ce8`  |
| 1360   | Layout 4 | `e5ae84b77ce8`  |
| 1358   | Layout 4 | `e5ae84b77ce8`  |
| 1355   | Layout 4 | `e5ae84b77ce8`  |
| 1351   | Layout 4 | `e5ae84b77ce8`  |
| 1348   | Layout 4 | `e5ae84b77ce8`  |
| 1346   | Layout 4 | `e5ae84b77ce8`  |
| 1341   | Layout 4 | `e5ae84b77ce8`  |
| 1340   | Layout 4 | `e5ae84b77ce8`  |
| 1338   | Layout 4 | `e5ae84b77ce8`  |
| 1335   | Layout 4 | `e5ae84b77ce8`  |
| 1333   | Layout 4 | `e5ae84b77ce8`  |
| 1329   | Layout 4 | `e5ae84b77ce8`  |
| 1327   | Layout 4 | `e5ae84b77ce8`  |
| 1324   | Layout 4 | `e5ae84b77ce8`  |
| 1321   | Layout 4 | `e5ae84b77ce8`  |
| 1319   | Layout 4 | `e5ae84b77ce8`  |
| 1318   | Layout 4 | `e5ae84b77ce8`  |
| 1316   | Layout 4 | `e5ae84b77ce8`  |
| 1313   | Layout 4 | `e5ae84b77ce8`  |
| 1311   | Layout 4 | `e5ae84b77ce8`  |
| 1309   | Layout 4 | `e5ae84b77ce8`  |
| 1304   | Layout 4 | `e5ae84b77ce8`  |
| 1292   | Layout 4 | `e5ae84b77ce8`  |
| 1286   | Layout 4 | `e5ae84b77ce8`  |
| 1280   | Layout 4 | `e5ae84b77ce8`  |
| 1276   | Layout 3 | `e5ae84b77ce8`  |
| 1267   | Layout 3 | `e5ae84b77ce8`  |
| 1261   | Layout 3 | `e5ae84b77ce8`  |
| 1256   | Layout 3 | `e5ae84b77ce8`  |
| 1250   | Layout 3 | `e5ae84b77ce8`  |
| 1246   | Layout 3 | `e5ae84b77ce8`  |
| 1239   | Layout 3 | `e5ae84b77ce8`  |
| 1230   | Layout 3 | `e5ae84b77ce8`  |
| 1226   | Layout 3 | `e5ae84b77ce8`  |
| 1220   | Layout 3 | `e5ae84b77ce8`  |
| 1217   | Layout 3 | `e5ae84b77ce8`  |
| 1211   | Layout 3 | `e5ae84b77ce8`  |
| 1210   | Layout 3 | `e5ae84b77ce8`  |
| 1208   | Layout 3 | `e5ae84b77ce8`  |
| 1203   | Layout 3 | `e5ae84b77ce8`  |
| 1197   | Layout 3 | `e5ae84b77ce8`  |
| 1194   | Layout 3 | `e5ae84b77ce8`  |
| 1192   | Layout 3 | `e5ae84b77ce8`  |
| 1187   | Layout 3 | `e5ae84b77ce8`  |
| 1183   | Layout 3 | `e5ae84b77ce8`  |
| 1177   | Layout 3 | `e5ae84b77ce8`  |
| 1173   | Layout 3 | `e5ae84b77ce8`  |
| 1167   | Layout 3 | `e5ae84b77ce8`  |
| 1164   | Layout 3 | `e5ae84b77ce8`  |
| 1156   | Layout 3 | `e5ae84b77ce8`  |
| 1149   | Layout 3 | `e5ae84b77ce8`  |
| 1144   | Layout 3 | `e5ae84b77ce8`  |
| 1137   | Layout 3 | `e5ae84b77ce8`  |
| 1132   | Layout 3 | `e5ae84b77ce8`  |
| 1127   | Layout 3 | `e5ae84b77ce8`  |
| 1122   | Layout 3 | `e5ae84b77ce8`  |
| 1118   | Layout 3 | `e5ae84b77ce8`  |
| 1114   | Layout 3 | `e5ae84b77ce8`  |
| 1109   | Layout 3 | `e5ae84b77ce8`  |
| 1102   | Layout 3 | `e5ae84b77ce8`  |
| 1096   | Layout 3 | `e5ae84b77ce8`  |
| 1088   | Layout 3 | `e5ae84b77ce8`  |
| 1081   | Layout 3 | `e5ae84b77ce8`  |
| 1076   | Layout 3 | `e5ae84b77ce8`  |
| 1069   | Layout 3 | `e5ae84b77ce8`  |
| 1064   | Layout 3 | `e5ae84b77ce8`  |
| 1058   | Layout 3 | `e5ae84b77ce8`  |
| 1051   | Layout 3 | `e5ae84b77ce8`  |
| 1044   | Layout 3 | `e5ae84b77ce8`  |
| 1036   | Layout 3 | `e5ae84b77ce8`  |
| 1026   | Layout 3 | `e5ae84b77ce8`  |
| 1016   | Layout 3 | `e5ae84b77ce8`  |
| 1009   | Layout 3 | `e5ae84b77ce8`  |
| 1005   | Layout 3 | `e5ae84b77ce8`  |
| 1000   | Layout 3 | `e5ae84b77ce8`  |
| 998    | Layout 3 | `e5ae84b77ce8`  |
| 990    | Layout 3 | `e5ae84b77ce8`  |
| 979    | Layout 3 | `e5ae84b77ce8`  |
| 972    | Layout 3 | `e5ae84b77ce8`  |
| 963    | Layout 3 | `e5ae84b77ce8`  |
| 955    | Layout 3 | `e5ae84b77ce8`  |
| 946    | Layout 3 | `e5ae84b77ce8`  |
| 938    | Layout 3 | `e5ae84b77ce8`  |
| 927    | Layout 3 | `e5ae84b77ce8`  |
| 911    | Layout 3 | `e5ae84b77ce8`  |
| 904    | Layout 3 | `e5ae84b77ce8`  |
| 899    | Layout 3 | `e5ae84b77ce8`  |
| 894    | Layout 3 | `e5ae84b77ce8`  |
| 885    | Layout 3 | `e5ae84b77ce8`  |
| 879    | Layout 3 | `e5ae84b77ce8`  |
| 872    | Layout 3 | `e5ae84b77ce8`  |
| 864    | Layout 3 | `e5ae84b77ce8`  |
| 855    | Layout 3 | `e5ae84b77ce8`  |
| 853    | Layout 3 | `e5ae84b77ce8`  |
| 845    | Layout 3 | `e5ae84b77ce8`  |
| 837    | Layout 3 | `e5ae84b77ce8`  |
| 829    | Layout 3 | `e5ae84b77ce8`  |
| 822    | Layout 3 | `e5ae84b77ce8`  |
| 814    | Layout 3 | `e5ae84b77ce8`  |
| 805    | Layout 3 | `e5ae84b77ce8`  |
| 794    | Layout 2 | `e5ae84b77ce8`  |
| 787    | Layout 2 | `e5ae84b77ce8`  |
| 780    | Layout 2 | `e5ae84b77ce8`  |
| 771    | Layout 2 | `e5ae84b77ce8`  |
| 760    | Layout 2 | `e5ae84b77ce8`  |
| 748    | Layout 2 | `e5ae84b77ce8`  |
| 741    | Layout 2 | `e5ae84b77ce8`  |
| 736    | Layout 2 | `e5ae84b77ce8`  |
| 731    | Layout 2 | `e5ae84b77ce8`  |
| 723    | Layout 2 | `e5ae84b77ce8`  |
| 711    | Layout 2 | `e5ae84b77ce8`  |
| 707    | Layout 2 | `e5ae84b77ce8`  |
| 697    | Layout 2 | `e5ae84b77ce8`  |
| 689    | Layout 2 | `e5ae84b77ce8`  |
| 683    | Layout 2 | `e5ae84b77ce8`  |
| 678    | Layout 2 | `e5ae84b77ce8`  |
| 670    | Layout 2 | `e5ae84b77ce8`  |
| 661    | Layout 2 | `e5ae84b77ce8`  |
| 656    | Layout 2 | `e5ae84b77ce8`  |
| 652    | Layout 2 | `e5ae84b77ce8`  |
| 643    | Layout 2 | `e5ae84b77ce8`  |
| 637    | Layout 2 | `e5ae84b77ce8`  |
| 630    | Layout 2 | `e5ae84b77ce8`  |
| 627    | Layout 2 | `e5ae84b77ce8`  |
| 621    | Layout 2 | `e5ae84b77ce8`  |
| 617    | Layout 2 | `e5ae84b77ce8`  |
| 615    | Layout 2 | `e5ae84b77ce8`  |
| 606    | Layout 2 | `e5ae84b77ce8`  |
| 599    | Layout 2 | `e5ae84b77ce8`  |
| 592    | Layout 2 | `e5ae84b77ce8`  |
| 586    | Layout 2 | `e5ae84b77ce8`  |
| 577    | Layout 2 | `e5ae84b77ce8`  |
| 569    | Layout 2 | `e5ae84b77ce8`  |
| 561    | Layout 2 | `e5ae84b77ce8`  |
| 554    | Layout 2 | `e5ae84b77ce8`  |
| 542    | Layout 1 | `e5ae84b77ce8`  |
| 532    | Layout 1 | `e5ae84b77ce8`  |
| 531    | Layout 1 | `e5ae84b77ce8`  |
| 526    | Layout 1 | `e5ae84b77ce8`  |
| 521    | Layout 1 | `e5ae84b77ce8`  |
| 517    | Layout 1 | `e5ae84b77ce8`  |
| 510    | Layout 1 | `e5ae84b77ce8`  |
| 508    | Layout 1 | `e5ae84b77ce8`  |
| 504    | Layout 1 | `e5ae84b77ce8`  |
| 497    | Layout 1 | `e5ae84b77ce8`  |
| 491    | Layout 1 | `e5ae84b77ce8`  |
| 485    | Layout 1 | `e5ae84b77ce8`  |
| 478    | Layout 1 | `e5ae84b77ce8`  |
| 472    | Layout 1 | `e5ae84b77ce8`  |
| 466    | Layout 1 | `e5ae84b77ce8`  |
| 457    | Layout 1 | `e5ae84b77ce8`  |
| 452    | Layout 1 | `e5ae84b77ce8`  |
| 449    | Layout 1 | `e5ae84b77ce8`  |
| 435    | Layout 1 | `e5ae84b77ce8`  |

<!-- versions:end -->

## Companion Files

No companion file is required to parse the file. Names and descriptions are stored inline as UTF-16LE Korean fallback strings. For user-facing display, `languagedata_en.loc` is optional and should be preferred when a matching LOC type `22` row exists.

| File                  | Required | Role                                                |
| --------------------- | -------- | --------------------------------------------------- |
| `languagedata_en.loc` | Optional | Provides localized skill names and descriptions via LOC type `22` |

All multi-byte values are little-endian unless noted otherwise.

## Layout 4

### File Layout

| Offset              | Type                             | Field              | Notes                                                   |
| ------------------- | -------------------------------- | ------------------ | ------------------------------------------------------- |
| `+0x00`             | char[4]                          | magic              | `PABR` (ASCII)                                          |
| `+0x04`             | u32                              | skill_record_count | Number of skill records; observed `72` (also in the 2026-09-27 client) |
| `+0x08`             | Skill Record[skill_record_count] | skill_records      | 56 bytes each, 16 more per extra buff |
| `skill_records+0x00` | String Table                    | string_table       | Length-prefixed UTF-16LE strings                        |
| `string_table+0x00` | u32                              | string_table_start | Absolute file offset of `string_count`; observed `0xFD8` |
| `string_table+0x04` | u32                              | zero               | Observed `0`                                            |

The skill-record block begins at `0x08` and the string table starts at `0xFD8` in the observed file. Skill records reference string table entries by zero-based index.

### Skill Record (variable: 40 bytes + effects)

56 bytes with one effect, 72 with two.

| Offset               | Type                              | Field              | Notes                                                   |
| -------------------- | --------------------------------- | ------------------ | ------------------------------------------------------- |
| `+0x00`              | u16                               | skill_id           | Passive worker skill ID                                 |
| `+0x02`              | u16                               | duplicate_skill_id | Always matches `skill_id` in observed records           |
| `+0x04`              | u32                               | name_index         | Index into `string_table`: Korean skill name            |
| `+0x08`              | u32                               | icon_index         | Index into `string_table`: DDS path                     |
| `+0x0C`              | u32                               | description_index  | Index into `string_table`: Korean effect description    |
| `+0x10`              | u32                               | acquisition_weight | Observed values: `1000`, `1050`, `1400`, `2100`, `2500`, `2800`, see Notes |
| `+0x14`              | u32                               | unknown_14         | Always observed as `0`                                  |
| `+0x18`              | u32                               | effect_type        | `0` flat stats, `1` full refund, `2` stats per level up, `6` extra work, `7` no effect, see Effect Types |
| `+0x1C`              | u32                               | second_effect_type | Type of the second effect, `7` on every skill but `1012` |
| `+0x20`              | u32                               | third_effect_type  | Type of the third effect, `7` on every skill            |
| `+0x24`              | Effect if effect_type != 7        | effect             | See Effect                                              |
| `effect+0x00`        | Effect if second_effect_type != 7 | second_effect      | Only on `1012`                                          |
| `second_effect+0x00` | Effect if third_effect_type != 7  | third_effect       | On no skill                                             |
| `third_effect+0x00`  | u32                               | unknown_third_effect_00 | Always observed as `0`                             |

The three types come first, then one Effect for each type that is not `7`.

### Effect (16 bytes)

| Offset  | Type | Field          | Notes                                                   |
| ------- | ---- | -------------- | ------------------------------------------------------- |
| `+0x00` | u32  | effect_type    | Repeats the type the Skill Record gives for this effect |
| `+0x04` | u32  | effect_target  | Stat/category/chance target, depending on `effect_type` |
| `+0x08` | u32  | effect_value_a | Primary scaled effect value                             |
| `+0x0C` | u32  | effect_value_b | Secondary scaled effect value for some rows             |

### String Table (variable: 4 bytes + strings)

The string table is a flat pool, not grouped records. Skill records choose any string indices; several records reuse icon/name/description entries. Each entry is a `pstr`: the `is_wide` byte (earlier versions of this doc called it `present`) is always observed as `1`, then the UTF-16LE byte length with no alignment, then the UTF-16LE text.

| Offset  | Type               | Field        | Notes                                    |
| ------- | ------------------ | ------------ | ---------------------------------------- |
| `+0x00` | u32                | string_count | Number of string entries; observed `174` |
| `+0x04` | pstr[string_count] | strings      | Repeated `string_count` times            |

Derived fields:

```text
inline_name = string_table[name_index]
icon_path = string_table[icon_index]
inline_description = string_table[description_index]
display_name = LOC type 22, str_id1=skill_id, str_id4=0; fallback inline_name
display_description = LOC type 22, str_id1=skill_id, str_id4=1; fallback inline_description
```

## Layout 3

The Skill Record ends after its effects.

### Skill Record (variable: 36 bytes + effects)

| Offset               | Type                              | Field              | Notes |
| -------------------- | --------------------------------- | ------------------ | ----- |
| `+0x00`              | u16                               | skill_id           |       |
| `+0x02`              | u16                               | duplicate_skill_id |       |
| `+0x04`              | u32                               | name_index         |       |
| `+0x08`              | u32                               | icon_index         |       |
| `+0x0C`              | u32                               | description_index  |       |
| `+0x10`              | u32                               | acquisition_weight |       |
| `+0x14`              | u32                               | unknown_14         |       |
| `+0x18`              | u32                               | effect_type        |       |
| `+0x1C`              | u32                               | second_effect_type |       |
| `+0x20`              | u32                               | third_effect_type  |       |
| `+0x24`              | Effect if effect_type != 7        | effect             |       |
| `effect+0x00`        | Effect if second_effect_type != 7 | second_effect      |       |
| `second_effect+0x00` | Effect if third_effect_type != 7  | third_effect       |       |

## Layout 2

The file has no `PABR` frame and no string table. Each record holds its three
texts, in Korean, Chinese or English depending on the client.

### File Layout

| Offset  | Type                             | Field              | Notes                   |
| ------- | -------------------------------- | ------------------ | ----------------------- |
| `+0x00` | u32                              | skill_record_count | Number of skill records |
| `+0x04` | Skill Record[skill_record_count] | skill_records      | See Skill Record        |

### Skill Record (variable: 48 bytes + texts and effects)

| Offset               | Type                              | Field              | Notes              |
| -------------------- | --------------------------------- | ------------------ | ------------------ |
| `+0x00`              | u16                               | skill_id           |                    |
| `+0x02`              | u16                               | duplicate_skill_id |                    |
| `+0x04`              | str16                             | name               | Skill name         |
| `name+0x00`          | str16                             | icon_path          | DDS path           |
| `icon_path+0x00`     | str16                             | description        | Effect description |
| `description+0x00`   | u32                               | acquisition_weight |                    |
| `description+0x04`   | u32                               | unknown_14         |                    |
| `description+0x08`   | u32                               | effect_type        |                    |
| `description+0x0C`   | u32                               | second_effect_type |                    |
| `description+0x10`   | u32                               | third_effect_type  |                    |
| `description+0x14`   | Effect if effect_type != 7        | effect             |                    |
| `effect+0x00`        | Effect if second_effect_type != 7 | second_effect      |                    |
| `second_effect+0x00` | Effect if third_effect_type != 7  | third_effect       |                    |

## Layout 1

The Skill Record holds no effect fields.

### Skill Record (variable: 36 bytes + texts)

| Offset             | Type  | Field              | Notes |
| ------------------ | ----- | ------------------ | ----- |
| `+0x00`            | u16   | skill_id           |       |
| `+0x02`            | u16   | duplicate_skill_id |       |
| `+0x04`            | str16 | name               |       |
| `name+0x00`        | str16 | icon_path          |       |
| `icon_path+0x00`   | str16 | description        |       |
| `description+0x00` | u32   | acquisition_weight |       |
| `description+0x04` | u32   | unknown_14         |       |

## Field Names

The `PlantWorkerPassiveSkill_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784 has `BuffType0` to `BuffType2`, each with
`BuffValue0` to `BuffValue2` (`Type0_BuffValue0` and so on). `BuffType0` to
`BuffType2` equal the three type fields on 71 of 71 skills, where an empty cell
is `7` in the file. The three values equal `effect_target`, `effect_value_a`
and `effect_value_b` on 71 of 71. Skill `1012` is the only one with a
`BuffType1`: values `0`, `2000000` and `1`. I also checked the columns in the
game code of client 1784.

## Effect Types

The 2016 client (build of 2016-01-11) ships with debug symbols. Its
`gc::PlantWorkerPassiveSkillBuff::PassiveBuffType` numbers the effect types
`0` WorkEfficience, `1` ReturnItem, `2` LevelStatAdditional, `3`
AddActionPoint, `4` WorkEfficiencePercent, `5` WorkEfficienceStatic and `6`
RepeatWorking, which fit the four types this file uses. Each type has its own
`ApplyTypeIndex` enum that names its parameters in the order `effect_target`,
`effect_value_a`, `effect_value_b`:

| `effect_type` | `effect_target` | `effect_value_a` | `effect_value_b` |
| ------------- | --------------- | ---------------- | ---------------- |
| `0` WorkEfficience | WorkingType | ApplyValue | ApplyTargetType (`0` MoveSpeed, `1` WorkEfficience, `2` Luck) |
| `1` ReturnItem | ReturnPercents | ReturnCountPercentsMin | ReturnCountPercentsMax |
| `2` LevelStatAdditional | AdditionalType (`0` MoveSpeed, `1` WorkEfficience, `2` Luck) | AdditionalValue | |
| `6` RepeatWorking | WorkingGroup | ApplyValue | |

### `effect_type = 0` - Flat Stats

Direct stat and work-speed effects. `effect_target` is `0` for generic stat modifiers such as movement speed, work speed, and luck. For named work-speed knowledge skills, `effect_target` identifies the work category.

The work category is a `CppEnums.ApplyWorkingType` value
(`global_define_cpp_enum.luac`, the same members as the 2016 enum), and each
member fits the skills that store it.

| Effect Target | `ApplyWorkingType` | Meaning | Example Skill |
| ------------- | ------------------ | ------- | ------------- |
| `0` | All | Generic stat modifier | `1603` [Wings C](https://bdocodex.com/us/sskill/1603/), `1103` [Simple C](https://bdocodex.com/us/sskill/1103/), `1503` [Lucky Guy C](https://bdocodex.com/us/sskill/1503/) |
| `1` | Cutting | Jeweler work speed | `1001` [Polishing Knowledge](https://bdocodex.com/us/sskill/1001/) |
| `2` | LargeCraft | Mass production work speed | `1002` [Mass Production Knowledge](https://bdocodex.com/us/sskill/1002/) |
| `3` | WorkShop | Weapon/armor workshop speed | `1003` [Workshop Knowledge](https://bdocodex.com/us/sskill/1003/) |
| `4` | Tools | Tool workshop speed | `1004` [Tool Knowledge](https://bdocodex.com/us/sskill/1004/) |
| `5` | Furniture | Furniture workshop speed | `1005` [Furniture Knowledge](https://bdocodex.com/us/sskill/1005/) |
| `7` | Wardrobe | Costume workshop speed | `1007` [Costume Knowledge](https://bdocodex.com/us/sskill/1007/) |
| `8` | Normal | Refinery/specialty work speed | `1008` [General Knowledge](https://bdocodex.com/us/sskill/1008/) |
| `9` | SiegeWeapons | Cannon/siege weapon work speed | `1009` [Siege Knowledge](https://bdocodex.com/us/sskill/1009/) |
| `10` | WagonParts | Ship/wagon/horse gear work speed | `1010` [Mount Knowledge](https://bdocodex.com/us/sskill/1010/) |
| `11` | Zone | Node/farm work speed | `1011` [Farm Knowledge](https://bdocodex.com/us/sskill/1011/) |
| `13` | Monopoly | Specialty node work speed | `1013` [Specialty Node Knowledge](https://bdocodex.com/us/sskill/1013/) |

Observed scaling:

| Description Pattern | Value Field | Scaling |
| ------------------- | ----------- | ------- |
| Movement Speed +N% | `effect_value_a` | `N * 10000` |
| Work Speed +N | `effect_value_a` | `N * 1000000` |
| Luck +N | `effect_value_a` | `N * 10000` |

`effect_value_b` selects the stat for every `effect_type = 0` record: `0` movement speed, `1` work speed, `2` luck (the same codes `effect_type = 2` uses in `effect_target`). The named work-speed skills (targets `1` to `13`) all store `1`. This holds for every record and matches every English description in the 2026-09-27 client.

`skill_id=1012` combines two generic direct effects: `effect` stores Movement Speed +7% and `second_effect` stores Work Speed +2.

### `effect_type = 1` - Full Refund

Material refund effects. `effect_target` is the chance scaled by `1,000,000`. `effect_value_a` is the share of the material refunded, on the same scale (`1000000` is a full refund). `effect_value_b` equals `effect_value_a` on every refund record in both clients (`100000` before the 2026-09-27 update, when the text read "10% of 1 Crafting Material", `1000000` after), so it is shown on the same scale. The 2016 names (ReturnCountPercentsMin and ReturnCountPercentsMax) read them as the low and high end of the refunded share, which are equal on every record.

| Example Skill | Effect Target | Meaning | Effect Values |
| ------------- | ------------- | ------- | ------------- |
| `1203` [Thrifty C](https://bdocodex.com/us/sskill/1203/) | `50000` | 5% chance | `100000`, `100000` |
| `1202` [Thrifty B](https://bdocodex.com/us/sskill/1202/) | `70000` | 7% chance | `100000`, `100000` |
| `1201` [Thrifty A](https://bdocodex.com/us/sskill/1201/) | `100000` | 10% chance | `100000`, `100000` |
| `2003` [Unexpected Luck C](https://bdocodex.com/us/sskill/2003/) | `1000` | Extremely low chance | `1000000`, `1000000` |
| `2002` [Unexpected Luck B](https://bdocodex.com/us/sskill/2002/) | `3000` | Very low chance | `1000000`, `1000000` |
| `2001` [Unexpected Luck A](https://bdocodex.com/us/sskill/2001/) | `5000` | Low chance | `1000000`, `1000000` |

### `effect_type = 2` - Stats per Level Up

Per-level stat growth effects. `effect_target` identifies the stat that grows on worker level-up.

| Effect Target | Meaning | Example Skill | Effect Value |
| ------------- | ------- | ------------- | ------------ |
| `0` | Movement speed | `1901` [Leg Work](https://bdocodex.com/us/sskill/1901/) | `5000` = Movement Speed +0.5% per level |
| `1` | Work speed | `1902` [Craftsmanship](https://bdocodex.com/us/sskill/1902/) | `200000` = Work Speed +0.2 per level |
| `2` | Luck | `1903` [Blessed Hand](https://bdocodex.com/us/sskill/1903/) | `2000` = Luck +0.2 per level |

### `effect_type = 6` - Extra Work

Extra-work effects. `effect_target` identifies the production category and `effect_value_a` is the extra work count.

| Effect Target | Meaning | Example Skill |
| ------------- | ------- | ------------- |
| `5001` | Weapon production | `1916` [Weapon Production](https://bdocodex.com/us/sskill/1916/) |
| `5002` | Armor production | `1917` [Armor Production](https://bdocodex.com/us/sskill/1917/) |
| `5003` | Life clothes production | `1918` [Life Clothes Production](https://bdocodex.com/us/sskill/1918/) |
| `5004` | Siege weapon production | `1922` [Siege Weapon Production](https://bdocodex.com/us/sskill/1922/) |
| `9001` | Produce packing | `1904` [Produce Packing](https://bdocodex.com/us/sskill/1904/) |
| `9002` | Herb packing | `1905` [Herb Packing](https://bdocodex.com/us/sskill/1905/) |
| `9003` | Mushroom packing | `1906` [Mushroom Packing](https://bdocodex.com/us/sskill/1906/) |
| `9004` | Fish packing | `1907` [Fish Packing](https://bdocodex.com/us/sskill/1907/) |
| `9005` | Timber packing | `1908` [Timber Packing](https://bdocodex.com/us/sskill/1908/) |
| `9006` | Ore packing | `1909` [Ore Packing](https://bdocodex.com/us/sskill/1909/) |

## Reference Rows

| Skill ID | Name | Icon | Description | Weight | Effect Values |
| -------- | ---- | ---- | ----------- | ------ | ------------- |
| `1603` | [Wings C](https://bdocodex.com/us/sskill/1603/) | `1303.dds` | Movement Speed +6% | `1000` | `60000`, `0` |
| `1602` | [Wings B](https://bdocodex.com/us/sskill/1602/) | `1302.dds` | Movement Speed +8% | `1050` | `80000`, `0` |
| `1601` | [Wings A](https://bdocodex.com/us/sskill/1601/) | `1301.dds` | Movement Speed +11% | `1400` | `110000`, `0` |
| `1923` | [Adv. Siege Weapon Production](https://bdocodex.com/us/sskill/1923/) | `1923.dds` | Extra Work (+3) Done for Siege Weapons | `2500` | `3`, `0` |
| `1203` | [Thrifty C](https://bdocodex.com/us/sskill/1203/) | `1203.dds` | 5% Chance to Return 10% of 1 Crafting Material | `1000` | `100000`, `100000` |
| `1012` | [Adept Worker](https://bdocodex.com/us/sskill/1012/) | `1012_N.dds` | Work Speed +2, Movement Speed +7% | `1050` | `70000`, `0` and `2000000`, `1` |

## Notes

- Observed file size is `13,090` bytes (2026-09-27 client: `13,294`).
- The 2026-09-27 client retunes the Thrifty skills: `effect_target` `50000`/`70000`/`100000` became `7000`/`10000`/`15000` for C/B/A, both effect values `100000` became `1000000`, and Thrifty C now reads "0.7% Chance to Fully Refund One Material, Selected with Equal Probability". The tables above show the pre-2026-09-27 values.
- BDO Codex lists every worker skill with Level `Naive` and Class `Warrior`. These look like the defaults for zero values (class `0` is Warrior), not data: no field in this record varies that way, and `unknown_14` and `unknown_third_effect_00` are `0` on every skill.
- `acquisition_weight` is most likely the weight for rolling the skill when a worker learns one, but the private server sheet on client 1784 calls the same numbers `Skill_Price` (equal on 71 of 71 skills). The game does not show the value, so it cannot be checked in game.
- The string table starts at `0xFD8`; the EOF trailer repeats this offset as `string_table_start`.
- The string table contains `174` entries: names, icon paths, and descriptions in one shared pool.
- Icon paths are UTF-16LE strings under `/New_UI_Common_forLua/Skill/WorkerSkill/`.
- Several records reuse string entries. For example, `1302` reuses the `1302.dds` icon entry from `1602`.
- LOC type `22` appears to carry worker skill localization. Use `str_id1=skill_id`, with `str_id4=0` for name and `str_id4=1` for description, when localized rows are available.

## Open Questions

### `effect_target` Is Not Fully Confirmed

`effect_target` means something different per `effect_type`, and not every reading is equally backed (2026-09-27 client):

| Reading | Evidence | Status |
| ------- | -------- | ------ |
| Refund chance (`effect_type = 1`) | All 6 refund skills match their text (`7000` is "0.7% Chance"), and the 2026-09-27 update changed value and text together (`50000`/`70000`/`100000` read 5/7/10% before, `7000`/`10000`/`15000` read 0.7/1/1.5% after) | Confirmed |
| Stat code (`effect_type = 2`) | `0`/`1`/`2` match the stat named in all 4 descriptions, with the same codes `effect_value_b` uses for `effect_type = 0` | Confirmed |
| Category key (`effect_type = 0` targets `1` to `13`) | The 2016 client names the slot WorkingType, and `CppEnums.ApplyWorkingType` names every stored value with a member that fits its skills (`1` Cutting on Polishing Knowledge, `13` Monopoly on Specialty Node Knowledge) | Confirmed |
| Category key (`effect_type = 6`) | The 2016 client names the slot WorkingGroup. Each value goes with exactly one category wording across its skills, and workermanjs applies the skills by the same categories (see In-Game Checks) | Very likely |
| Category names (`effect_type = 6`) | Taken from the descriptions; no client table names the `5001` to `9006` keys | Not confirmed |

## In-Game Checks

### Farm Knowledge Counts on Nodes Only

Needs worker: one with [Farm Knowledge](https://bdocodex.com/us/sskill/1011/) (`1011`, "Node Work Speed +5")

Whether the client reads `effect_target` to decide which work gets the bonus is not proven from the client files. [workermanjs](https://github.com/shrddr/workermanjs), a worker planner whose model is checked against observed yields, applies the skills with the same split (`src/stores/game.js`, `wspdBonus`, 2026-09-26): general work speed (target `0`) counts everywhere; target `11` (its `wspd_farm`, the skill now worded "Node Work Speed") counts on every node and in no workshop; a workshop adds only the skill of its own industry (`wspd_jewelry`, `wspd_weap` and so on, one per target `1` to `5`, `7` to `10` and `13`); and target `8` (`wspd_refine`, "Refinery/Specialty") also counts in the six packing workshops, which match the `effect_type = 6` targets `9001` to `9006` by name. Its hand-written skill list puts every skill ID in the same category as its `effect_target` here.

Put the worker on a node, then in a workshop of any industry, and compare the work time per cycle with the worker's base work speed. If the time matches work speed + 5 on the node and the base work speed in the workshop, the client applies the bonus by `effect_target` (`11`, node work) as read here. A +5 in the workshop too means the target does not limit it.
