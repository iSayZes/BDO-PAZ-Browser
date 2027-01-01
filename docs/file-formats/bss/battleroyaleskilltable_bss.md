# `battleroyaleskilltable.bss` Format

## Purpose

What a Shadow Arena hero starts with: per class type its skills, its items and
the camera, lock-on and restricted sight values. Clients 1774 to 2538 ship the
file with no rows, and it is gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                         | Bytes | Records               | Row bytes |
| ------ | -------------- | ---------------------------- | ----- | --------------------- | --------- |
| 6      | 1504 and later | `battleroyaleskilltable.bss` | 20    | 1 String Table        | 4         |
| 5      | 1500           | `battleroyaleskilltable.bss` | 2,438 | 54 Basic Item, 18 Row | 8         |
| 4      | 1493           | `battleroyaleskilltable.bss` | 2,366 | 54 Basic Item, 18 Row | 8         |
| 3      | 1329 to 1489   | `battleroyaleskilltable.bss` | 2,150 | 54 Basic Item, 18 Row | 8         |
| 2      | 1319 to 1327   | `battleroyaleskilltable.bss` | 326   | 18 Row                | 17        |
| 1      | 1016 to 1318   | `battleroyaleskilltable.bss` | 182   | 18 Row                | 9         |

| Layout | File                         | Known            | Unknown    |
| ------ | ---------------------------- | ---------------- | ---------- |
| 6      | `battleroyaleskilltable.bss` | 20 B (100.0%)    | 0 B (0.0%) |
| 5      | `battleroyaleskilltable.bss` | 2,438 B (100.0%) | 0 B (0.0%) |
| 4      | `battleroyaleskilltable.bss` | 2,366 B (100.0%) | 0 B (0.0%) |
| 3      | `battleroyaleskilltable.bss` | 2,150 B (100.0%) | 0 B (0.0%) |
| 2      | `battleroyaleskilltable.bss` | 326 B (100.0%)   | 0 B (0.0%) |
| 1      | `battleroyaleskilltable.bss` | 182 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `f5129f7c75f1`  |
| 3561   | No file  | `f5129f7c75f1`  |
| 3537   | No file  | `f5129f7c75f1`  |
| 3483   | No file  | `f5129f7c75f1`  |
| 3482   | No file  | `f5129f7c75f1`  |
| 3474   | No file  | `f5129f7c75f1`  |
| 3473   | No file  | `f5129f7c75f1`  |
| 3464   | No file  | `f5129f7c75f1`  |
| 3458   | No file  | `f5129f7c75f1`  |
| 3454   | No file  | `f5129f7c75f1`  |
| 3444   | No file  | `f5129f7c75f1`  |
| 3435   | No file  | `f5129f7c75f1`  |
| 3426   | No file  | `f5129f7c75f1`  |
| 3418   | No file  | `f5129f7c75f1`  |
| 3412   | No file  | `f5129f7c75f1`  |
| 3402   | No file  | `f5129f7c75f1`  |
| 3396   | No file  | `f5129f7c75f1`  |
| 3387   | No file  | `f5129f7c75f1`  |
| 3381   | No file  | `f5129f7c75f1`  |
| 3373   | No file  | `f5129f7c75f1`  |
| 3364   | No file  | `f5129f7c75f1`  |
| 3356   | No file  | `f5129f7c75f1`  |
| 3349   | No file  | `f5129f7c75f1`  |
| 3342   | No file  | `f5129f7c75f1`  |
| 3335   | No file  | `f5129f7c75f1`  |
| 3326   | No file  | `f5129f7c75f1`  |
| 3321   | No file  | `f5129f7c75f1`  |
| 3314   | No file  | `f5129f7c75f1`  |
| 3303   | No file  | `f5129f7c75f1`  |
| 3302   | No file  | `f5129f7c75f1`  |
| 3293   | No file  | `f5129f7c75f1`  |
| 3283   | No file  | `f5129f7c75f1`  |
| 3275   | No file  | `f5129f7c75f1`  |
| 3267   | No file  | `f5129f7c75f1`  |
| 3258   | No file  | `f5129f7c75f1`  |
| 3251   | No file  | `f5129f7c75f1`  |
| 3242   | No file  | `f5129f7c75f1`  |
| 3235   | No file  | `f5129f7c75f1`  |
| 3229   | No file  | `f5129f7c75f1`  |
| 3212   | No file  | `f5129f7c75f1`  |
| 3203   | No file  | `f5129f7c75f1`  |
| 3193   | No file  | `f5129f7c75f1`  |
| 3186   | No file  | `f5129f7c75f1`  |
| 3177   | No file  | `f5129f7c75f1`  |
| 3169   | No file  | `f5129f7c75f1`  |
| 3158   | No file  | `f5129f7c75f1`  |
| 3151   | No file  | `f5129f7c75f1`  |
| 3144   | No file  | `f5129f7c75f1`  |
| 3133   | No file  | `f5129f7c75f1`  |
| 3125   | No file  | `f5129f7c75f1`  |
| 3118   | No file  | `f5129f7c75f1`  |
| 3111   | No file  | `f5129f7c75f1`  |
| 3103   | No file  | `f5129f7c75f1`  |
| 3095   | No file  | `f5129f7c75f1`  |
| 3086   | No file  | `f5129f7c75f1`  |
| 3072   | No file  | `f5129f7c75f1`  |
| 3062   | No file  | `f5129f7c75f1`  |
| 3052   | No file  | `f5129f7c75f1`  |
| 3045   | No file  | `f5129f7c75f1`  |
| 3037   | No file  | `f5129f7c75f1`  |
| 3030   | No file  | `f5129f7c75f1`  |
| 3021   | No file  | `f5129f7c75f1`  |
| 3012   | No file  | `f5129f7c75f1`  |
| 3002   | No file  | `f5129f7c75f1`  |
| 2995   | No file  | `f5129f7c75f1`  |
| 2987   | No file  | `f5129f7c75f1`  |
| 2978   | No file  | `f5129f7c75f1`  |
| 2970   | No file  | `f5129f7c75f1`  |
| 2959   | No file  | `f5129f7c75f1`  |
| 2951   | No file  | `f5129f7c75f1`  |
| 2942   | No file  | `f5129f7c75f1`  |
| 2935   | No file  | `f5129f7c75f1`  |
| 2932   | No file  | `f5129f7c75f1`  |
| 2923   | No file  | `f5129f7c75f1`  |
| 2919   | No file  | `f5129f7c75f1`  |
| 2907   | No file  | `f5129f7c75f1`  |
| 2900   | No file  | `f5129f7c75f1`  |
| 2891   | No file  | `f5129f7c75f1`  |
| 2882   | No file  | `f5129f7c75f1`  |
| 2872   | No file  | `f5129f7c75f1`  |
| 2863   | No file  | `f5129f7c75f1`  |
| 2855   | No file  | `f5129f7c75f1`  |
| 2849   | No file  | `f5129f7c75f1`  |
| 2844   | No file  | `f5129f7c75f1`  |
| 2834   | No file  | `f5129f7c75f1`  |
| 2825   | No file  | `f5129f7c75f1`  |
| 2819   | No file  | `f5129f7c75f1`  |
| 2811   | No file  | `f5129f7c75f1`  |
| 2803   | No file  | `f5129f7c75f1`  |
| 2794   | No file  | `f5129f7c75f1`  |
| 2783   | No file  | `f5129f7c75f1`  |
| 2774   | No file  | `f5129f7c75f1`  |
| 2765   | No file  | `f5129f7c75f1`  |
| 2756   | No file  | `f5129f7c75f1`  |
| 2750   | No file  | `f5129f7c75f1`  |
| 2743   | No file  | `f5129f7c75f1`  |
| 2736   | No file  | `f5129f7c75f1`  |
| 2726   | No file  | `f5129f7c75f1`  |
| 2717   | No file  | `f5129f7c75f1`  |
| 2709   | No file  | `f5129f7c75f1`  |
| 2703   | No file  | `f5129f7c75f1`  |
| 2695   | No file  | `f5129f7c75f1`  |
| 2684   | No file  | `f5129f7c75f1`  |
| 2672   | No file  | `f5129f7c75f1`  |
| 2665   | No file  | `f5129f7c75f1`  |
| 2657   | No file  | `f5129f7c75f1`  |
| 2649   | No file  | `f5129f7c75f1`  |
| 2644   | No file  | `f5129f7c75f1`  |
| 2637   | No file  | `f5129f7c75f1`  |
| 2629   | No file  | `f5129f7c75f1`  |
| 2619   | No file  | `f5129f7c75f1`  |
| 2612   | No file  | `f5129f7c75f1`  |
| 2606   | No file  | `f5129f7c75f1`  |
| 2602   | No file  | `f5129f7c75f1`  |
| 2601   | No file  | `f5129f7c75f1`  |
| 2592   | No file  | `f5129f7c75f1`  |
| 2583   | No file  | `f5129f7c75f1`  |
| 2575   | No file  | `f5129f7c75f1`  |
| 2567   | No file  | `f5129f7c75f1`  |
| 2560   | No file  | `f5129f7c75f1`  |
| 2553   | No file  | `f5129f7c75f1`  |
| 2545   | No file  | `f5129f7c75f1`  |
| 2538   | Layout 6 | `f5129f7c75f1`  |
| 2529   | Layout 6 | `f5129f7c75f1`  |
| 2519   | Layout 6 | `f5129f7c75f1`  |
| 2513   | Layout 6 | `f5129f7c75f1`  |
| 2510   | Layout 6 | `f5129f7c75f1`  |
| 2507   | Layout 6 | `f5129f7c75f1`  |
| 2503   | Layout 6 | `f5129f7c75f1`  |
| 2498   | Layout 6 | `f5129f7c75f1`  |
| 2492   | Layout 6 | `f5129f7c75f1`  |
| 2487   | Layout 6 | `f5129f7c75f1`  |
| 2480   | Layout 6 | `f5129f7c75f1`  |
| 2474   | Layout 6 | `f5129f7c75f1`  |
| 2468   | Layout 6 | `f5129f7c75f1`  |
| 2460   | Layout 6 | `f5129f7c75f1`  |
| 2453   | Layout 6 | `f5129f7c75f1`  |
| 2444   | Layout 6 | `f5129f7c75f1`  |
| 2438   | Layout 6 | `f5129f7c75f1`  |
| 2434   | Layout 6 | `f5129f7c75f1`  |
| 2429   | Layout 6 | `f5129f7c75f1`  |
| 2421   | Layout 6 | `f5129f7c75f1`  |
| 2414   | Layout 6 | `f5129f7c75f1`  |
| 2407   | Layout 6 | `f5129f7c75f1`  |
| 2401   | Layout 6 | `f5129f7c75f1`  |
| 2397   | Layout 6 | `f5129f7c75f1`  |
| 2393   | Layout 6 | `f5129f7c75f1`  |
| 2384   | Layout 6 | `f5129f7c75f1`  |
| 2378   | Layout 6 | `f5129f7c75f1`  |
| 2372   | Layout 6 | `f5129f7c75f1`  |
| 2358   | Layout 6 | `f5129f7c75f1`  |
| 2352   | Layout 6 | `f5129f7c75f1`  |
| 2347   | Layout 6 | `f5129f7c75f1`  |
| 2343   | Layout 6 | `f5129f7c75f1`  |
| 2335   | Layout 6 | `f5129f7c75f1`  |
| 2327   | Layout 6 | `f5129f7c75f1`  |
| 2324   | Layout 6 | `f5129f7c75f1`  |
| 2319   | Layout 6 | `f5129f7c75f1`  |
| 2313   | Layout 6 | `f5129f7c75f1`  |
| 2308   | Layout 6 | `f5129f7c75f1`  |
| 2302   | Layout 6 | `f5129f7c75f1`  |
| 2295   | Layout 6 | `f5129f7c75f1`  |
| 2290   | Layout 6 | `f5129f7c75f1`  |
| 2284   | Layout 6 | `f5129f7c75f1`  |
| 2276   | Layout 6 | `f5129f7c75f1`  |
| 2269   | Layout 6 | `f5129f7c75f1`  |
| 2259   | Layout 6 | `f5129f7c75f1`  |
| 2250   | Layout 6 | `f5129f7c75f1`  |
| 2243   | Layout 6 | `f5129f7c75f1`  |
| 2235   | Layout 6 | `f5129f7c75f1`  |
| 2229   | Layout 6 | `f5129f7c75f1`  |
| 2224   | Layout 6 | `f5129f7c75f1`  |
| 2218   | Layout 6 | `f5129f7c75f1`  |
| 2215   | Layout 6 | `f5129f7c75f1`  |
| 2207   | Layout 6 | `f5129f7c75f1`  |
| 2203   | Layout 6 | `f5129f7c75f1`  |
| 2196   | Layout 6 | `f5129f7c75f1`  |
| 2192   | Layout 6 | `f5129f7c75f1`  |
| 2189   | Layout 6 | `f5129f7c75f1`  |
| 2183   | Layout 6 | `f5129f7c75f1`  |
| 2179   | Layout 6 | `f5129f7c75f1`  |
| 2171   | Layout 6 | `f5129f7c75f1`  |
| 2163   | Layout 6 | `f5129f7c75f1`  |
| 2156   | Layout 6 | `f5129f7c75f1`  |
| 2151   | Layout 6 | `f5129f7c75f1`  |
| 2147   | Layout 6 | `f5129f7c75f1`  |
| 2142   | Layout 6 | `f5129f7c75f1`  |
| 2138   | Layout 6 | `f5129f7c75f1`  |
| 2134   | Layout 6 | `f5129f7c75f1`  |
| 2130   | Layout 6 | `f5129f7c75f1`  |
| 2122   | Layout 6 | `f5129f7c75f1`  |
| 2107   | Layout 6 | `f5129f7c75f1`  |
| 2098   | Layout 6 | `f5129f7c75f1`  |
| 2089   | Layout 6 | `f5129f7c75f1`  |
| 2081   | Layout 6 | `f5129f7c75f1`  |
| 2073   | Layout 6 | `f5129f7c75f1`  |
| 2067   | Layout 6 | `f5129f7c75f1`  |
| 2063   | Layout 6 | `f5129f7c75f1`  |
| 2059   | Layout 6 | `f5129f7c75f1`  |
| 2052   | Layout 6 | `f5129f7c75f1`  |
| 2044   | Layout 6 | `f5129f7c75f1`  |
| 2039   | Layout 6 | `f5129f7c75f1`  |
| 2032   | Layout 6 | `f5129f7c75f1`  |
| 2025   | Layout 6 | `f5129f7c75f1`  |
| 2011   | Layout 6 | `f5129f7c75f1`  |
| 2005   | Layout 6 | `f5129f7c75f1`  |
| 2000   | Layout 6 | `f5129f7c75f1`  |
| 1996   | Layout 6 | `f5129f7c75f1`  |
| 1991   | Layout 6 | `f5129f7c75f1`  |
| 1985   | Layout 6 | `f5129f7c75f1`  |
| 1980   | Layout 6 | `f5129f7c75f1`  |
| 1969   | Layout 6 | `f5129f7c75f1`  |
| 1964   | Layout 6 | `f5129f7c75f1`  |
| 1958   | Layout 6 | `f5129f7c75f1`  |
| 1950   | Layout 6 | `f5129f7c75f1`  |
| 1945   | Layout 6 | `f5129f7c75f1`  |
| 1937   | Layout 6 | `f5129f7c75f1`  |
| 1933   | Layout 6 | `f5129f7c75f1`  |
| 1927   | Layout 6 | `f5129f7c75f1`  |
| 1921   | Layout 6 | `f5129f7c75f1`  |
| 1914   | Layout 6 | `f5129f7c75f1`  |
| 1908   | Layout 6 | `f5129f7c75f1`  |
| 1897   | Layout 6 | `f5129f7c75f1`  |
| 1892   | Layout 6 | `f5129f7c75f1`  |
| 1886   | Layout 6 | `f5129f7c75f1`  |
| 1881   | Layout 6 | `f5129f7c75f1`  |
| 1871   | Layout 6 | `f5129f7c75f1`  |
| 1866   | Layout 6 | `f5129f7c75f1`  |
| 1862   | Layout 6 | `f5129f7c75f1`  |
| 1854   | Layout 6 | `f5129f7c75f1`  |
| 1846   | Layout 6 | `f5129f7c75f1`  |
| 1838   | Layout 6 | `f5129f7c75f1`  |
| 1832   | Layout 6 | `f5129f7c75f1`  |
| 1826   | Layout 6 | `f5129f7c75f1`  |
| 1822   | Layout 6 | `f5129f7c75f1`  |
| 1818   | Layout 6 | `f5129f7c75f1`  |
| 1804   | Layout 6 | `f5129f7c75f1`  |
| 1794   | Layout 6 | `f5129f7c75f1`  |
| 1790   | Layout 6 | `f5129f7c75f1`  |
| 1784   | Layout 6 | `f5129f7c75f1`  |
| 1774   | Layout 6 | `f5129f7c75f1`  |
| 1771   | Layout 6 | `f5129f7c75f1`  |
| 1762   | Layout 6 | `f5129f7c75f1`  |
| 1759   | Layout 6 | `f5129f7c75f1`  |
| 1754   | Layout 6 | `f5129f7c75f1`  |
| 1749   | Layout 6 | `f5129f7c75f1`  |
| 1743   | Layout 6 | `f5129f7c75f1`  |
| 1737   | Layout 6 | `f5129f7c75f1`  |
| 1731   | Layout 6 | `f5129f7c75f1`  |
| 1725   | Layout 6 | `f5129f7c75f1`  |
| 1717   | Layout 6 | `f5129f7c75f1`  |
| 1710   | Layout 6 | `f5129f7c75f1`  |
| 1704   | Layout 6 | `f5129f7c75f1`  |
| 1698   | Layout 6 | `f5129f7c75f1`  |
| 1690   | Layout 6 | `f5129f7c75f1`  |
| 1685   | Layout 6 | `f5129f7c75f1`  |
| 1680   | Layout 6 | `f5129f7c75f1`  |
| 1674   | Layout 6 | `f5129f7c75f1`  |
| 1668   | Layout 6 | `f5129f7c75f1`  |
| 1659   | Layout 6 | `f5129f7c75f1`  |
| 1649   | Layout 6 | `f5129f7c75f1`  |
| 1642   | Layout 6 | `f5129f7c75f1`  |
| 1636   | Layout 6 | `f5129f7c75f1`  |
| 1628   | Layout 6 | `f5129f7c75f1`  |
| 1622   | Layout 6 | `f5129f7c75f1`  |
| 1614   | Layout 6 | `f5129f7c75f1`  |
| 1608   | Layout 6 | `f5129f7c75f1`  |
| 1602   | Layout 6 | `f5129f7c75f1`  |
| 1598   | Layout 6 | `f5129f7c75f1`  |
| 1594   | Layout 6 | `f5129f7c75f1`  |
| 1590   | Layout 6 | `f5129f7c75f1`  |
| 1587   | Layout 6 | `f5129f7c75f1`  |
| 1584   | Layout 6 | `f5129f7c75f1`  |
| 1579   | Layout 6 | `f5129f7c75f1`  |
| 1572   | Layout 6 | `f5129f7c75f1`  |
| 1565   | Layout 6 | `f5129f7c75f1`  |
| 1559   | Layout 6 | `f5129f7c75f1`  |
| 1554   | Layout 6 | `f5129f7c75f1`  |
| 1547   | Layout 6 | `f5129f7c75f1`  |
| 1537   | Layout 6 | `f5129f7c75f1`  |
| 1529   | Layout 6 | `f5129f7c75f1`  |
| 1524   | Layout 6 | `f5129f7c75f1`  |
| 1519   | Layout 6 | `f5129f7c75f1`  |
| 1509   | Layout 6 | `f5129f7c75f1`  |
| 1506   | Layout 6 | `f5129f7c75f1`  |
| 1504   | Layout 6 | `f5129f7c75f1`  |
| 1500   | Layout 5 | `f5129f7c75f1`  |
| 1493   | Layout 4 | `f5129f7c75f1`  |
| 1489   | Layout 3 | `f5129f7c75f1`  |
| 1485   | Layout 3 | `f5129f7c75f1`  |
| 1481   | Layout 3 | `f5129f7c75f1`  |
| 1474   | Layout 3 | `f5129f7c75f1`  |
| 1466   | Layout 3 | `f5129f7c75f1`  |
| 1462   | Layout 3 | `f5129f7c75f1`  |
| 1459   | Layout 3 | `f5129f7c75f1`  |
| 1453   | Layout 3 | `f5129f7c75f1`  |
| 1450   | Layout 3 | `f5129f7c75f1`  |
| 1445   | Layout 3 | `f5129f7c75f1`  |
| 1439   | Layout 3 | `f5129f7c75f1`  |
| 1433   | Layout 3 | `f5129f7c75f1`  |
| 1430   | Layout 3 | `f5129f7c75f1`  |
| 1426   | Layout 3 | `f5129f7c75f1`  |
| 1421   | Layout 3 | `f5129f7c75f1`  |
| 1417   | Layout 3 | `f5129f7c75f1`  |
| 1416   | Layout 3 | `f5129f7c75f1`  |
| 1409   | Layout 3 | `f5129f7c75f1`  |
| 1405   | Layout 3 | `f5129f7c75f1`  |
| 1401   | Layout 3 | `f5129f7c75f1`  |
| 1396   | Layout 3 | `f5129f7c75f1`  |
| 1391   | Layout 3 | `f5129f7c75f1`  |
| 1390   | Layout 3 | `f5129f7c75f1`  |
| 1386   | Layout 3 | `f5129f7c75f1`  |
| 1381   | Layout 3 | `f5129f7c75f1`  |
| 1379   | Layout 3 | `f5129f7c75f1`  |
| 1372   | Layout 3 | `f5129f7c75f1`  |
| 1366   | Layout 3 | `f5129f7c75f1`  |
| 1364   | Layout 3 | `f5129f7c75f1`  |
| 1363   | Layout 3 | `f5129f7c75f1`  |
| 1360   | Layout 3 | `f5129f7c75f1`  |
| 1358   | Layout 3 | `f5129f7c75f1`  |
| 1355   | Layout 3 | `f5129f7c75f1`  |
| 1351   | Layout 3 | `f5129f7c75f1`  |
| 1348   | Layout 3 | `f5129f7c75f1`  |
| 1346   | Layout 3 | `f5129f7c75f1`  |
| 1341   | Layout 3 | `f5129f7c75f1`  |
| 1340   | Layout 3 | `f5129f7c75f1`  |
| 1338   | Layout 3 | `f5129f7c75f1`  |
| 1335   | Layout 3 | `f5129f7c75f1`  |
| 1333   | Layout 3 | `f5129f7c75f1`  |
| 1329   | Layout 3 | `f5129f7c75f1`  |
| 1327   | Layout 2 | `f5129f7c75f1`  |
| 1324   | Layout 2 | `f5129f7c75f1`  |
| 1321   | Layout 2 | `f5129f7c75f1`  |
| 1319   | Layout 2 | `f5129f7c75f1`  |
| 1318   | Layout 1 | `f5129f7c75f1`  |
| 1316   | Layout 1 | `f5129f7c75f1`  |
| 1313   | Layout 1 | `f5129f7c75f1`  |
| 1311   | Layout 1 | `f5129f7c75f1`  |
| 1309   | Layout 1 | `f5129f7c75f1`  |
| 1304   | Layout 1 | `f5129f7c75f1`  |
| 1292   | Layout 1 | `f5129f7c75f1`  |
| 1286   | Layout 1 | `f5129f7c75f1`  |
| 1280   | Layout 1 | `f5129f7c75f1`  |
| 1276   | Layout 1 | `f5129f7c75f1`  |
| 1267   | Layout 1 | `f5129f7c75f1`  |
| 1261   | Layout 1 | `f5129f7c75f1`  |
| 1256   | Layout 1 | `f5129f7c75f1`  |
| 1250   | Layout 1 | `f5129f7c75f1`  |
| 1246   | Layout 1 | `f5129f7c75f1`  |
| 1239   | Layout 1 | `f5129f7c75f1`  |
| 1230   | Layout 1 | `f5129f7c75f1`  |
| 1226   | Layout 1 | `f5129f7c75f1`  |
| 1220   | Layout 1 | `f5129f7c75f1`  |
| 1217   | Layout 1 | `f5129f7c75f1`  |
| 1211   | Layout 1 | `f5129f7c75f1`  |
| 1210   | Layout 1 | `f5129f7c75f1`  |
| 1208   | Layout 1 | `f5129f7c75f1`  |
| 1203   | Layout 1 | `f5129f7c75f1`  |
| 1197   | Layout 1 | `f5129f7c75f1`  |
| 1194   | Layout 1 | `f5129f7c75f1`  |
| 1192   | Layout 1 | `f5129f7c75f1`  |
| 1187   | Layout 1 | `f5129f7c75f1`  |
| 1183   | Layout 1 | `f5129f7c75f1`  |
| 1177   | Layout 1 | `f5129f7c75f1`  |
| 1173   | Layout 1 | `f5129f7c75f1`  |
| 1167   | Layout 1 | `f5129f7c75f1`  |
| 1164   | Layout 1 | `f5129f7c75f1`  |
| 1156   | Layout 1 | `f5129f7c75f1`  |
| 1149   | Layout 1 | `f5129f7c75f1`  |
| 1144   | Layout 1 | `f5129f7c75f1`  |
| 1137   | Layout 1 | `f5129f7c75f1`  |
| 1132   | Layout 1 | `f5129f7c75f1`  |
| 1127   | Layout 1 | `f5129f7c75f1`  |
| 1122   | Layout 1 | `f5129f7c75f1`  |
| 1118   | Layout 1 | `f5129f7c75f1`  |
| 1114   | Layout 1 | `f5129f7c75f1`  |
| 1109   | Layout 1 | `f5129f7c75f1`  |
| 1102   | Layout 1 | `f5129f7c75f1`  |
| 1096   | Layout 1 | `f5129f7c75f1`  |
| 1088   | Layout 1 | `f5129f7c75f1`  |
| 1081   | Layout 1 | `f5129f7c75f1`  |
| 1076   | Layout 1 | `f5129f7c75f1`  |
| 1069   | Layout 1 | `f5129f7c75f1`  |
| 1064   | Layout 1 | `f5129f7c75f1`  |
| 1058   | Layout 1 | `f5129f7c75f1`  |
| 1051   | Layout 1 | `f5129f7c75f1`  |
| 1044   | Layout 1 | `f5129f7c75f1`  |
| 1036   | Layout 1 | `f5129f7c75f1`  |
| 1026   | Layout 1 | `f5129f7c75f1`  |
| 1016   | Layout 1 | `f5129f7c75f1`  |
| 1009   | No file  | `f5129f7c75f1`  |
| 1005   | No file  | `f5129f7c75f1`  |
| 1000   | No file  | `f5129f7c75f1`  |
| 998    | No file  | `f5129f7c75f1`  |
| 990    | No file  | `f5129f7c75f1`  |
| 979    | No file  | `f5129f7c75f1`  |
| 972    | No file  | `f5129f7c75f1`  |
| 963    | No file  | `f5129f7c75f1`  |
| 955    | No file  | `f5129f7c75f1`  |
| 946    | No file  | `f5129f7c75f1`  |
| 938    | No file  | `f5129f7c75f1`  |
| 927    | No file  | `f5129f7c75f1`  |
| 911    | No file  | `f5129f7c75f1`  |
| 904    | No file  | `f5129f7c75f1`  |
| 899    | No file  | `f5129f7c75f1`  |
| 894    | No file  | `f5129f7c75f1`  |
| 885    | No file  | `f5129f7c75f1`  |
| 879    | No file  | `f5129f7c75f1`  |
| 872    | No file  | `f5129f7c75f1`  |
| 864    | No file  | `f5129f7c75f1`  |
| 855    | No file  | `f5129f7c75f1`  |
| 853    | No file  | `f5129f7c75f1`  |
| 845    | No file  | `f5129f7c75f1`  |
| 837    | No file  | `f5129f7c75f1`  |
| 829    | No file  | `f5129f7c75f1`  |
| 822    | No file  | `f5129f7c75f1`  |
| 814    | No file  | `f5129f7c75f1`  |
| 805    | No file  | `f5129f7c75f1`  |
| 794    | No file  | `f5129f7c75f1`  |
| 787    | No file  | `f5129f7c75f1`  |
| 780    | No file  | `f5129f7c75f1`  |
| 771    | No file  | `f5129f7c75f1`  |
| 760    | No file  | `f5129f7c75f1`  |
| 748    | No file  | `f5129f7c75f1`  |
| 741    | No file  | `f5129f7c75f1`  |
| 736    | No file  | `f5129f7c75f1`  |
| 731    | No file  | `f5129f7c75f1`  |
| 723    | No file  | `f5129f7c75f1`  |
| 711    | No file  | `f5129f7c75f1`  |
| 707    | No file  | `f5129f7c75f1`  |
| 697    | No file  | `f5129f7c75f1`  |
| 689    | No file  | `f5129f7c75f1`  |
| 683    | No file  | `f5129f7c75f1`  |
| 678    | No file  | `f5129f7c75f1`  |
| 670    | No file  | `f5129f7c75f1`  |
| 661    | No file  | `f5129f7c75f1`  |
| 656    | No file  | `f5129f7c75f1`  |
| 652    | No file  | `f5129f7c75f1`  |
| 643    | No file  | `f5129f7c75f1`  |
| 637    | No file  | `f5129f7c75f1`  |
| 630    | No file  | `f5129f7c75f1`  |
| 627    | No file  | `f5129f7c75f1`  |
| 621    | No file  | `f5129f7c75f1`  |
| 617    | No file  | `f5129f7c75f1`  |
| 615    | No file  | `f5129f7c75f1`  |
| 606    | No file  | `f5129f7c75f1`  |
| 599    | No file  | `f5129f7c75f1`  |
| 592    | No file  | `f5129f7c75f1`  |
| 586    | No file  | `f5129f7c75f1`  |
| 577    | No file  | `f5129f7c75f1`  |
| 569    | No file  | `f5129f7c75f1`  |
| 561    | No file  | `f5129f7c75f1`  |
| 554    | No file  | `f5129f7c75f1`  |
| 542    | No file  | `f5129f7c75f1`  |
| 532    | No file  | `f5129f7c75f1`  |
| 531    | No file  | `f5129f7c75f1`  |
| 526    | No file  | `f5129f7c75f1`  |
| 521    | No file  | `f5129f7c75f1`  |
| 517    | No file  | `f5129f7c75f1`  |
| 510    | No file  | `f5129f7c75f1`  |
| 508    | No file  | `f5129f7c75f1`  |
| 504    | No file  | `f5129f7c75f1`  |
| 497    | No file  | `f5129f7c75f1`  |
| 491    | No file  | `f5129f7c75f1`  |
| 485    | No file  | `f5129f7c75f1`  |
| 478    | No file  | `f5129f7c75f1`  |
| 472    | No file  | `f5129f7c75f1`  |
| 466    | No file  | `f5129f7c75f1`  |
| 457    | No file  | `f5129f7c75f1`  |
| 452    | No file  | `f5129f7c75f1`  |
| 449    | No file  | `f5129f7c75f1`  |
| 435    | No file  | `f5129f7c75f1`  |

<!-- versions:end -->

## Companion Files

None. The handler names the class types (LOC type 21), skills (type 10) and
items (type 0) from `languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 6

### File Layout

| Offset              | Type           | Field        | Notes                                                                |
| ------------------- | -------------- | ------------ | -------------------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                         |
| `+0x04`             | u32            | row_count    | Number of rows: `11` to `23` up to client 1771, `0` from client 1774 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                              |
| `rows+0x00`         | String Table   | string_table | See String Table                                                     |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends                        |
| `string_table+0x04` | u32            | zero         | Always `0`                                                           |

### Row (variable: 53 bytes + skills and basic items)

| Offset             | Type                         | Field                     | Notes                                                                        |
| ------------------ | ---------------------------- | ------------------------- | ---------------------------------------------------------------------------- |
| `+0x00`            | u8                           | class_type                | `ClassType`, LOC type 21 names it, unique: `51` (Cliff) to `70`              |
| `+0x01`            | f32                          | cam_max_distance          | `CamMaxDistance`: `900`, but `300` or `400` up to client 1489                |
| `+0x05`            | f32                          | fov                       | `Fov`: `70`                                                                  |
| `+0x09`            | f32                          | lock_on_cam_distance      | `LockOnCamDistance`: `400`                                                   |
| `+0x0D`            | f32                          | lock_on_fov               | `LockOnFov`: `50`                                                            |
| `+0x11`            | f32                          | restricted_sight_distance | `RestrictedSightDistance`: `2500`                                            |
| `+0x15`            | f32                          | restricted_sight_angle    | `RestrictedSightAngle` in radians: `2.094395`, the sheet holds `120` degrees |
| `+0x19`            | f32                          | restricted_sight_position | `RestrictedSightPosition`: `-200`                                            |
| `+0x1D`            | f32                          | restricted_sight_basic    | `RestrictedSightBasic`: `500`                                                |
| `+0x21`            | u32                          | skill_count               | `33` to `35`                                                                 |
| `+0x25`            | u16[skill_count]             | skill_nos                 | `SkillNo`, the skills the class starts with                                  |
| `skill_nos+0x00`   | u32                          | basic_item_count          | `3` in every row                                                             |
| `skill_nos+0x04`   | Basic Item[basic_item_count] | basic_items               | `BasicItem`, see Basic Item                                                  |
| `basic_items+0x00` | f32                          | cam_default_distance      | `CamDefaultDistance`: `500`                                                  |
| `basic_items+0x04` | f32                          | cam_default_pos_x         | `CamDefaultPosX`: `0`                                                        |
| `basic_items+0x08` | f32                          | cam_default_pos_y         | `CamDefaultPosY`: `80`                                                       |

### Basic Item (8 bytes)

| Offset  | Type | Field      | Notes                                      |
| ------- | ---- | ---------- | ------------------------------------------ |
| `+0x00` | u32  | item_key   | `723154` in every row, with two more items |
| `+0x04` | u32  | item_count | `2` for item `723154`, else `1`            |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 5

Of the restricted sight values, only the distance.

### Row (variable: 41 bytes + skills and basic items)

| Offset             | Type                         | Field                     | Notes |
| ------------------ | ---------------------------- | ------------------------- | ----- |
| `+0x00`            | u8                           | class_type                |       |
| `+0x01`            | f32                          | cam_max_distance          |       |
| `+0x05`            | f32                          | fov                       |       |
| `+0x09`            | f32                          | lock_on_cam_distance      |       |
| `+0x0D`            | f32                          | lock_on_fov               |       |
| `+0x11`            | f32                          | restricted_sight_distance |       |
| `+0x15`            | u32                          | skill_count               |       |
| `+0x19`            | u16[skill_count]             | skill_nos                 |       |
| `skill_nos+0x00`   | u32                          | basic_item_count          |       |
| `skill_nos+0x04`   | Basic Item[basic_item_count] | basic_items               |       |
| `basic_items+0x00` | f32                          | cam_default_distance      |       |
| `basic_items+0x04` | f32                          | cam_default_pos_x         |       |
| `basic_items+0x08` | f32                          | cam_default_pos_y         |       |

## Layout 4

No restricted sight values.

### Row (variable: 37 bytes + skills and basic items)

| Offset             | Type                         | Field                | Notes |
| ------------------ | ---------------------------- | -------------------- | ----- |
| `+0x00`            | u8                           | class_type           |       |
| `+0x01`            | f32                          | cam_max_distance     |       |
| `+0x05`            | f32                          | fov                  |       |
| `+0x09`            | f32                          | lock_on_cam_distance |       |
| `+0x0D`            | f32                          | lock_on_fov          |       |
| `+0x11`            | u32                          | skill_count          |       |
| `+0x15`            | u16[skill_count]             | skill_nos            |       |
| `skill_nos+0x00`   | u32                          | basic_item_count     |       |
| `skill_nos+0x04`   | Basic Item[basic_item_count] | basic_items          |       |
| `basic_items+0x00` | f32                          | cam_default_distance |       |
| `basic_items+0x04` | f32                          | cam_default_pos_x    |       |
| `basic_items+0x08` | f32                          | cam_default_pos_y    |       |

## Layout 3

The row ends at `basic_items`.

### Row (variable: 25 bytes + skills and basic items)

| Offset           | Type                         | Field                | Notes |
| ---------------- | ---------------------------- | -------------------- | ----- |
| `+0x00`          | u8                           | class_type           |       |
| `+0x01`          | f32                          | cam_max_distance     |       |
| `+0x05`          | f32                          | fov                  |       |
| `+0x09`          | f32                          | lock_on_cam_distance |       |
| `+0x0D`          | f32                          | lock_on_fov          |       |
| `+0x11`          | u32                          | skill_count          |       |
| `+0x15`          | u16[skill_count]             | skill_nos            |       |
| `skill_nos+0x00` | u32                          | basic_item_count     |       |
| `skill_nos+0x04` | Basic Item[basic_item_count] | basic_items          |       |

## Layout 2

The row ends at `lock_on_fov`.

### Row (17 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u8   | class_type           |       |
| `+0x01` | f32  | cam_max_distance     |       |
| `+0x05` | f32  | fov                  |       |
| `+0x09` | f32  | lock_on_cam_distance |       |
| `+0x0D` | f32  | lock_on_fov          |       |

## Layout 1

The row ends at `fov`.

### Row (9 bytes)

| Offset  | Type | Field            | Notes |
| ------- | ---- | ---------------- | ----- |
| `+0x00` | u8   | class_type       |       |
| `+0x01` | f32  | cam_max_distance |       |
| `+0x05` | f32  | fov              |       |

## Field Names

The names are the columns of the `BasicLearnedSkill_Table` sheet of the
version 1784 server datasheets. The values of client 1771 are the sheet's.
Every number is the same in all rows, so the order was checked in the game
code of client 1784: the sheet loader stores each column where the file reader
stores the field. The sheet's `GroupNo` and `QuestNo` are not in the file.

## Notes

- Clients 1016 to 1246 ship the file as `#na#battleroyaleskilltable.bss`.
- A file with no rows fits every layout. The doc check and the parser read it
  with Layout 6.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_bss/pabr_values/battleroyale_tables.py`.
