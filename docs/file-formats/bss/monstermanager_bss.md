# `monstermanager.bss` Format

## Purpose

A PABR list of monster characters, each with two radii: how far it looks for
its target monsters and for players. On client 3482 it holds six rows: three
`Black Spirit's Energy` characters (`21246`, `20900`, `20899`) and three
characters named `Test` (`20885` to `20883`). The second value is the first
plus `1000` to `3000` on every row.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `monstermanager.bss` | 92    | 6 Row   | 12        |
| 1      | 1937 to 3537   | `monstermanager.bss` | 80    | 6 Row   | 10        |

| Layout | File                 | Known         | Unknown    |
| ------ | -------------------- | ------------- | ---------- |
| 2      | `monstermanager.bss` | 92 B (100.0%) | 0 B (0.0%) |
| 1      | `monstermanager.bss` | 80 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `bf19d9e36b8b`  |
| 3561   | Layout 2 | `bf19d9e36b8b`  |
| 3537   | Layout 1 | `bf19d9e36b8b`  |
| 3483   | Layout 1 | `bf19d9e36b8b`  |
| 3482   | Layout 1 | `bf19d9e36b8b`  |
| 3474   | Layout 1 | `bf19d9e36b8b`  |
| 3473   | Layout 1 | `bf19d9e36b8b`  |
| 3464   | Layout 1 | `bf19d9e36b8b`  |
| 3458   | Layout 1 | `bf19d9e36b8b`  |
| 3454   | Layout 1 | `bf19d9e36b8b`  |
| 3444   | Layout 1 | `bf19d9e36b8b`  |
| 3435   | Layout 1 | `bf19d9e36b8b`  |
| 3426   | Layout 1 | `bf19d9e36b8b`  |
| 3418   | Layout 1 | `bf19d9e36b8b`  |
| 3412   | Layout 1 | `bf19d9e36b8b`  |
| 3402   | Layout 1 | `bf19d9e36b8b`  |
| 3396   | Layout 1 | `bf19d9e36b8b`  |
| 3387   | Layout 1 | `bf19d9e36b8b`  |
| 3381   | Layout 1 | `bf19d9e36b8b`  |
| 3373   | Layout 1 | `bf19d9e36b8b`  |
| 3364   | Layout 1 | `bf19d9e36b8b`  |
| 3356   | Layout 1 | `bf19d9e36b8b`  |
| 3349   | Layout 1 | `bf19d9e36b8b`  |
| 3342   | Layout 1 | `bf19d9e36b8b`  |
| 3335   | Layout 1 | `bf19d9e36b8b`  |
| 3326   | Layout 1 | `bf19d9e36b8b`  |
| 3321   | Layout 1 | `bf19d9e36b8b`  |
| 3314   | Layout 1 | `bf19d9e36b8b`  |
| 3303   | Layout 1 | `bf19d9e36b8b`  |
| 3302   | Layout 1 | `bf19d9e36b8b`  |
| 3293   | Layout 1 | `bf19d9e36b8b`  |
| 3283   | Layout 1 | `bf19d9e36b8b`  |
| 3275   | Layout 1 | `bf19d9e36b8b`  |
| 3267   | Layout 1 | `bf19d9e36b8b`  |
| 3258   | Layout 1 | `bf19d9e36b8b`  |
| 3251   | Layout 1 | `bf19d9e36b8b`  |
| 3242   | Layout 1 | `bf19d9e36b8b`  |
| 3235   | Layout 1 | `bf19d9e36b8b`  |
| 3229   | Layout 1 | `bf19d9e36b8b`  |
| 3212   | Layout 1 | `bf19d9e36b8b`  |
| 3203   | Layout 1 | `bf19d9e36b8b`  |
| 3193   | Layout 1 | `bf19d9e36b8b`  |
| 3186   | Layout 1 | `bf19d9e36b8b`  |
| 3177   | Layout 1 | `bf19d9e36b8b`  |
| 3169   | Layout 1 | `bf19d9e36b8b`  |
| 3158   | Layout 1 | `bf19d9e36b8b`  |
| 3151   | Layout 1 | `bf19d9e36b8b`  |
| 3144   | Layout 1 | `bf19d9e36b8b`  |
| 3133   | Layout 1 | `bf19d9e36b8b`  |
| 3125   | Layout 1 | `bf19d9e36b8b`  |
| 3118   | Layout 1 | `bf19d9e36b8b`  |
| 3111   | Layout 1 | `bf19d9e36b8b`  |
| 3103   | Layout 1 | `bf19d9e36b8b`  |
| 3095   | Layout 1 | `bf19d9e36b8b`  |
| 3086   | Layout 1 | `bf19d9e36b8b`  |
| 3072   | Layout 1 | `bf19d9e36b8b`  |
| 3062   | Layout 1 | `bf19d9e36b8b`  |
| 3052   | Layout 1 | `bf19d9e36b8b`  |
| 3045   | Layout 1 | `bf19d9e36b8b`  |
| 3037   | Layout 1 | `bf19d9e36b8b`  |
| 3030   | Layout 1 | `bf19d9e36b8b`  |
| 3021   | Layout 1 | `bf19d9e36b8b`  |
| 3012   | Layout 1 | `bf19d9e36b8b`  |
| 3002   | Layout 1 | `bf19d9e36b8b`  |
| 2995   | Layout 1 | `bf19d9e36b8b`  |
| 2987   | Layout 1 | `bf19d9e36b8b`  |
| 2978   | Layout 1 | `bf19d9e36b8b`  |
| 2970   | Layout 1 | `bf19d9e36b8b`  |
| 2959   | Layout 1 | `bf19d9e36b8b`  |
| 2951   | Layout 1 | `bf19d9e36b8b`  |
| 2942   | Layout 1 | `bf19d9e36b8b`  |
| 2935   | Layout 1 | `bf19d9e36b8b`  |
| 2932   | Layout 1 | `bf19d9e36b8b`  |
| 2923   | Layout 1 | `bf19d9e36b8b`  |
| 2919   | Layout 1 | `bf19d9e36b8b`  |
| 2907   | Layout 1 | `bf19d9e36b8b`  |
| 2900   | Layout 1 | `bf19d9e36b8b`  |
| 2891   | Layout 1 | `bf19d9e36b8b`  |
| 2882   | Layout 1 | `bf19d9e36b8b`  |
| 2872   | Layout 1 | `bf19d9e36b8b`  |
| 2863   | Layout 1 | `bf19d9e36b8b`  |
| 2855   | Layout 1 | `bf19d9e36b8b`  |
| 2849   | Layout 1 | `bf19d9e36b8b`  |
| 2844   | Layout 1 | `bf19d9e36b8b`  |
| 2834   | Layout 1 | `bf19d9e36b8b`  |
| 2825   | Layout 1 | `bf19d9e36b8b`  |
| 2819   | Layout 1 | `bf19d9e36b8b`  |
| 2811   | Layout 1 | `bf19d9e36b8b`  |
| 2803   | Layout 1 | `bf19d9e36b8b`  |
| 2794   | Layout 1 | `bf19d9e36b8b`  |
| 2783   | Layout 1 | `bf19d9e36b8b`  |
| 2774   | Layout 1 | `bf19d9e36b8b`  |
| 2765   | Layout 1 | `bf19d9e36b8b`  |
| 2756   | Layout 1 | `bf19d9e36b8b`  |
| 2750   | Layout 1 | `bf19d9e36b8b`  |
| 2743   | Layout 1 | `bf19d9e36b8b`  |
| 2736   | Layout 1 | `bf19d9e36b8b`  |
| 2726   | Layout 1 | `bf19d9e36b8b`  |
| 2717   | Layout 1 | `bf19d9e36b8b`  |
| 2709   | Layout 1 | `bf19d9e36b8b`  |
| 2703   | Layout 1 | `bf19d9e36b8b`  |
| 2695   | Layout 1 | `bf19d9e36b8b`  |
| 2684   | Layout 1 | `bf19d9e36b8b`  |
| 2672   | Layout 1 | `bf19d9e36b8b`  |
| 2665   | Layout 1 | `bf19d9e36b8b`  |
| 2657   | Layout 1 | `bf19d9e36b8b`  |
| 2649   | Layout 1 | `bf19d9e36b8b`  |
| 2644   | Layout 1 | `bf19d9e36b8b`  |
| 2637   | Layout 1 | `bf19d9e36b8b`  |
| 2629   | Layout 1 | `bf19d9e36b8b`  |
| 2619   | Layout 1 | `bf19d9e36b8b`  |
| 2612   | Layout 1 | `bf19d9e36b8b`  |
| 2606   | Layout 1 | `bf19d9e36b8b`  |
| 2602   | Layout 1 | `bf19d9e36b8b`  |
| 2601   | Layout 1 | `bf19d9e36b8b`  |
| 2592   | Layout 1 | `bf19d9e36b8b`  |
| 2583   | Layout 1 | `bf19d9e36b8b`  |
| 2575   | Layout 1 | `bf19d9e36b8b`  |
| 2567   | Layout 1 | `bf19d9e36b8b`  |
| 2560   | Layout 1 | `bf19d9e36b8b`  |
| 2553   | Layout 1 | `bf19d9e36b8b`  |
| 2545   | Layout 1 | `bf19d9e36b8b`  |
| 2538   | Layout 1 | `bf19d9e36b8b`  |
| 2529   | Layout 1 | `bf19d9e36b8b`  |
| 2519   | Layout 1 | `bf19d9e36b8b`  |
| 2513   | Layout 1 | `bf19d9e36b8b`  |
| 2510   | Layout 1 | `bf19d9e36b8b`  |
| 2507   | Layout 1 | `bf19d9e36b8b`  |
| 2503   | Layout 1 | `bf19d9e36b8b`  |
| 2498   | Layout 1 | `bf19d9e36b8b`  |
| 2492   | Layout 1 | `bf19d9e36b8b`  |
| 2487   | Layout 1 | `bf19d9e36b8b`  |
| 2480   | Layout 1 | `bf19d9e36b8b`  |
| 2474   | Layout 1 | `bf19d9e36b8b`  |
| 2468   | Layout 1 | `bf19d9e36b8b`  |
| 2460   | Layout 1 | `bf19d9e36b8b`  |
| 2453   | Layout 1 | `bf19d9e36b8b`  |
| 2444   | Layout 1 | `bf19d9e36b8b`  |
| 2438   | Layout 1 | `bf19d9e36b8b`  |
| 2434   | Layout 1 | `bf19d9e36b8b`  |
| 2429   | Layout 1 | `bf19d9e36b8b`  |
| 2421   | Layout 1 | `bf19d9e36b8b`  |
| 2414   | Layout 1 | `bf19d9e36b8b`  |
| 2407   | Layout 1 | `bf19d9e36b8b`  |
| 2401   | Layout 1 | `bf19d9e36b8b`  |
| 2397   | Layout 1 | `bf19d9e36b8b`  |
| 2393   | Layout 1 | `bf19d9e36b8b`  |
| 2384   | Layout 1 | `bf19d9e36b8b`  |
| 2378   | Layout 1 | `bf19d9e36b8b`  |
| 2372   | Layout 1 | `bf19d9e36b8b`  |
| 2358   | Layout 1 | `bf19d9e36b8b`  |
| 2352   | Layout 1 | `bf19d9e36b8b`  |
| 2347   | Layout 1 | `bf19d9e36b8b`  |
| 2343   | Layout 1 | `bf19d9e36b8b`  |
| 2335   | Layout 1 | `bf19d9e36b8b`  |
| 2327   | Layout 1 | `bf19d9e36b8b`  |
| 2324   | Layout 1 | `bf19d9e36b8b`  |
| 2319   | Layout 1 | `bf19d9e36b8b`  |
| 2313   | Layout 1 | `bf19d9e36b8b`  |
| 2308   | Layout 1 | `bf19d9e36b8b`  |
| 2302   | Layout 1 | `bf19d9e36b8b`  |
| 2295   | Layout 1 | `bf19d9e36b8b`  |
| 2290   | Layout 1 | `bf19d9e36b8b`  |
| 2284   | Layout 1 | `bf19d9e36b8b`  |
| 2276   | Layout 1 | `bf19d9e36b8b`  |
| 2269   | Layout 1 | `bf19d9e36b8b`  |
| 2259   | Layout 1 | `bf19d9e36b8b`  |
| 2250   | Layout 1 | `bf19d9e36b8b`  |
| 2243   | Layout 1 | `bf19d9e36b8b`  |
| 2235   | Layout 1 | `bf19d9e36b8b`  |
| 2229   | Layout 1 | `bf19d9e36b8b`  |
| 2224   | Layout 1 | `bf19d9e36b8b`  |
| 2218   | Layout 1 | `bf19d9e36b8b`  |
| 2215   | Layout 1 | `bf19d9e36b8b`  |
| 2207   | Layout 1 | `bf19d9e36b8b`  |
| 2203   | Layout 1 | `bf19d9e36b8b`  |
| 2196   | Layout 1 | `bf19d9e36b8b`  |
| 2192   | Layout 1 | `bf19d9e36b8b`  |
| 2189   | Layout 1 | `bf19d9e36b8b`  |
| 2183   | Layout 1 | `bf19d9e36b8b`  |
| 2179   | Layout 1 | `bf19d9e36b8b`  |
| 2171   | Layout 1 | `bf19d9e36b8b`  |
| 2163   | Layout 1 | `bf19d9e36b8b`  |
| 2156   | Layout 1 | `bf19d9e36b8b`  |
| 2151   | Layout 1 | `bf19d9e36b8b`  |
| 2147   | Layout 1 | `bf19d9e36b8b`  |
| 2142   | Layout 1 | `bf19d9e36b8b`  |
| 2138   | Layout 1 | `bf19d9e36b8b`  |
| 2134   | Layout 1 | `bf19d9e36b8b`  |
| 2130   | Layout 1 | `bf19d9e36b8b`  |
| 2122   | Layout 1 | `bf19d9e36b8b`  |
| 2107   | Layout 1 | `bf19d9e36b8b`  |
| 2098   | Layout 1 | `bf19d9e36b8b`  |
| 2089   | Layout 1 | `bf19d9e36b8b`  |
| 2081   | Layout 1 | `bf19d9e36b8b`  |
| 2073   | Layout 1 | `bf19d9e36b8b`  |
| 2067   | Layout 1 | `bf19d9e36b8b`  |
| 2063   | Layout 1 | `bf19d9e36b8b`  |
| 2059   | Layout 1 | `bf19d9e36b8b`  |
| 2052   | Layout 1 | `bf19d9e36b8b`  |
| 2044   | Layout 1 | `bf19d9e36b8b`  |
| 2039   | Layout 1 | `bf19d9e36b8b`  |
| 2032   | Layout 1 | `bf19d9e36b8b`  |
| 2025   | Layout 1 | `bf19d9e36b8b`  |
| 2011   | Layout 1 | `bf19d9e36b8b`  |
| 2005   | Layout 1 | `bf19d9e36b8b`  |
| 2000   | Layout 1 | `bf19d9e36b8b`  |
| 1996   | Layout 1 | `bf19d9e36b8b`  |
| 1991   | Layout 1 | `bf19d9e36b8b`  |
| 1985   | Layout 1 | `bf19d9e36b8b`  |
| 1980   | Layout 1 | `bf19d9e36b8b`  |
| 1969   | Layout 1 | `bf19d9e36b8b`  |
| 1964   | Layout 1 | `bf19d9e36b8b`  |
| 1958   | Layout 1 | `bf19d9e36b8b`  |
| 1950   | Layout 1 | `bf19d9e36b8b`  |
| 1945   | Layout 1 | `bf19d9e36b8b`  |
| 1937   | Layout 1 | `bf19d9e36b8b`  |
| 1933   | No file  | `bf19d9e36b8b`  |
| 1927   | No file  | `bf19d9e36b8b`  |
| 1921   | No file  | `bf19d9e36b8b`  |
| 1914   | No file  | `bf19d9e36b8b`  |
| 1908   | No file  | `bf19d9e36b8b`  |
| 1897   | No file  | `bf19d9e36b8b`  |
| 1892   | No file  | `bf19d9e36b8b`  |
| 1886   | No file  | `bf19d9e36b8b`  |
| 1881   | No file  | `bf19d9e36b8b`  |
| 1871   | No file  | `bf19d9e36b8b`  |
| 1866   | No file  | `bf19d9e36b8b`  |
| 1862   | No file  | `bf19d9e36b8b`  |
| 1854   | No file  | `bf19d9e36b8b`  |
| 1846   | No file  | `bf19d9e36b8b`  |
| 1838   | No file  | `bf19d9e36b8b`  |
| 1832   | No file  | `bf19d9e36b8b`  |
| 1826   | No file  | `bf19d9e36b8b`  |
| 1822   | No file  | `bf19d9e36b8b`  |
| 1818   | No file  | `bf19d9e36b8b`  |
| 1804   | No file  | `bf19d9e36b8b`  |
| 1794   | No file  | `bf19d9e36b8b`  |
| 1790   | No file  | `bf19d9e36b8b`  |
| 1784   | No file  | `bf19d9e36b8b`  |
| 1774   | No file  | `bf19d9e36b8b`  |
| 1771   | No file  | `bf19d9e36b8b`  |
| 1762   | No file  | `bf19d9e36b8b`  |
| 1759   | No file  | `bf19d9e36b8b`  |
| 1754   | No file  | `bf19d9e36b8b`  |
| 1749   | No file  | `bf19d9e36b8b`  |
| 1743   | No file  | `bf19d9e36b8b`  |
| 1737   | No file  | `bf19d9e36b8b`  |
| 1731   | No file  | `bf19d9e36b8b`  |
| 1725   | No file  | `bf19d9e36b8b`  |
| 1717   | No file  | `bf19d9e36b8b`  |
| 1710   | No file  | `bf19d9e36b8b`  |
| 1704   | No file  | `bf19d9e36b8b`  |
| 1698   | No file  | `bf19d9e36b8b`  |
| 1690   | No file  | `bf19d9e36b8b`  |
| 1685   | No file  | `bf19d9e36b8b`  |
| 1680   | No file  | `bf19d9e36b8b`  |
| 1674   | No file  | `bf19d9e36b8b`  |
| 1668   | No file  | `bf19d9e36b8b`  |
| 1659   | No file  | `bf19d9e36b8b`  |
| 1649   | No file  | `bf19d9e36b8b`  |
| 1642   | No file  | `bf19d9e36b8b`  |
| 1636   | No file  | `bf19d9e36b8b`  |
| 1628   | No file  | `bf19d9e36b8b`  |
| 1622   | No file  | `bf19d9e36b8b`  |
| 1614   | No file  | `bf19d9e36b8b`  |
| 1608   | No file  | `bf19d9e36b8b`  |
| 1602   | No file  | `bf19d9e36b8b`  |
| 1598   | No file  | `bf19d9e36b8b`  |
| 1594   | No file  | `bf19d9e36b8b`  |
| 1590   | No file  | `bf19d9e36b8b`  |
| 1587   | No file  | `bf19d9e36b8b`  |
| 1584   | No file  | `bf19d9e36b8b`  |
| 1579   | No file  | `bf19d9e36b8b`  |
| 1572   | No file  | `bf19d9e36b8b`  |
| 1565   | No file  | `bf19d9e36b8b`  |
| 1559   | No file  | `bf19d9e36b8b`  |
| 1554   | No file  | `bf19d9e36b8b`  |
| 1547   | No file  | `bf19d9e36b8b`  |
| 1537   | No file  | `bf19d9e36b8b`  |
| 1529   | No file  | `bf19d9e36b8b`  |
| 1524   | No file  | `bf19d9e36b8b`  |
| 1519   | No file  | `bf19d9e36b8b`  |
| 1509   | No file  | `bf19d9e36b8b`  |
| 1506   | No file  | `bf19d9e36b8b`  |
| 1504   | No file  | `bf19d9e36b8b`  |
| 1500   | No file  | `bf19d9e36b8b`  |
| 1493   | No file  | `bf19d9e36b8b`  |
| 1489   | No file  | `bf19d9e36b8b`  |
| 1485   | No file  | `bf19d9e36b8b`  |
| 1481   | No file  | `bf19d9e36b8b`  |
| 1474   | No file  | `bf19d9e36b8b`  |
| 1466   | No file  | `bf19d9e36b8b`  |
| 1462   | No file  | `bf19d9e36b8b`  |
| 1459   | No file  | `bf19d9e36b8b`  |
| 1453   | No file  | `bf19d9e36b8b`  |
| 1450   | No file  | `bf19d9e36b8b`  |
| 1445   | No file  | `bf19d9e36b8b`  |
| 1439   | No file  | `bf19d9e36b8b`  |
| 1433   | No file  | `bf19d9e36b8b`  |
| 1430   | No file  | `bf19d9e36b8b`  |
| 1426   | No file  | `bf19d9e36b8b`  |
| 1421   | No file  | `bf19d9e36b8b`  |
| 1417   | No file  | `bf19d9e36b8b`  |
| 1416   | No file  | `bf19d9e36b8b`  |
| 1409   | No file  | `bf19d9e36b8b`  |
| 1405   | No file  | `bf19d9e36b8b`  |
| 1401   | No file  | `bf19d9e36b8b`  |
| 1396   | No file  | `bf19d9e36b8b`  |
| 1391   | No file  | `bf19d9e36b8b`  |
| 1390   | No file  | `bf19d9e36b8b`  |
| 1386   | No file  | `bf19d9e36b8b`  |
| 1381   | No file  | `bf19d9e36b8b`  |
| 1379   | No file  | `bf19d9e36b8b`  |
| 1372   | No file  | `bf19d9e36b8b`  |
| 1366   | No file  | `bf19d9e36b8b`  |
| 1364   | No file  | `bf19d9e36b8b`  |
| 1363   | No file  | `bf19d9e36b8b`  |
| 1360   | No file  | `bf19d9e36b8b`  |
| 1358   | No file  | `bf19d9e36b8b`  |
| 1355   | No file  | `bf19d9e36b8b`  |
| 1351   | No file  | `bf19d9e36b8b`  |
| 1348   | No file  | `bf19d9e36b8b`  |
| 1346   | No file  | `bf19d9e36b8b`  |
| 1341   | No file  | `bf19d9e36b8b`  |
| 1340   | No file  | `bf19d9e36b8b`  |
| 1338   | No file  | `bf19d9e36b8b`  |
| 1335   | No file  | `bf19d9e36b8b`  |
| 1333   | No file  | `bf19d9e36b8b`  |
| 1329   | No file  | `bf19d9e36b8b`  |
| 1327   | No file  | `bf19d9e36b8b`  |
| 1324   | No file  | `bf19d9e36b8b`  |
| 1321   | No file  | `bf19d9e36b8b`  |
| 1319   | No file  | `bf19d9e36b8b`  |
| 1318   | No file  | `bf19d9e36b8b`  |
| 1316   | No file  | `bf19d9e36b8b`  |
| 1313   | No file  | `bf19d9e36b8b`  |
| 1311   | No file  | `bf19d9e36b8b`  |
| 1309   | No file  | `bf19d9e36b8b`  |
| 1304   | No file  | `bf19d9e36b8b`  |
| 1292   | No file  | `bf19d9e36b8b`  |
| 1286   | No file  | `bf19d9e36b8b`  |
| 1280   | No file  | `bf19d9e36b8b`  |
| 1276   | No file  | `bf19d9e36b8b`  |
| 1267   | No file  | `bf19d9e36b8b`  |
| 1261   | No file  | `bf19d9e36b8b`  |
| 1256   | No file  | `bf19d9e36b8b`  |
| 1250   | No file  | `bf19d9e36b8b`  |
| 1246   | No file  | `bf19d9e36b8b`  |
| 1239   | No file  | `bf19d9e36b8b`  |
| 1230   | No file  | `bf19d9e36b8b`  |
| 1226   | No file  | `bf19d9e36b8b`  |
| 1220   | No file  | `bf19d9e36b8b`  |
| 1217   | No file  | `bf19d9e36b8b`  |
| 1211   | No file  | `bf19d9e36b8b`  |
| 1210   | No file  | `bf19d9e36b8b`  |
| 1208   | No file  | `bf19d9e36b8b`  |
| 1203   | No file  | `bf19d9e36b8b`  |
| 1197   | No file  | `bf19d9e36b8b`  |
| 1194   | No file  | `bf19d9e36b8b`  |
| 1192   | No file  | `bf19d9e36b8b`  |
| 1187   | No file  | `bf19d9e36b8b`  |
| 1183   | No file  | `bf19d9e36b8b`  |
| 1177   | No file  | `bf19d9e36b8b`  |
| 1173   | No file  | `bf19d9e36b8b`  |
| 1167   | No file  | `bf19d9e36b8b`  |
| 1164   | No file  | `bf19d9e36b8b`  |
| 1156   | No file  | `bf19d9e36b8b`  |
| 1149   | No file  | `bf19d9e36b8b`  |
| 1144   | No file  | `bf19d9e36b8b`  |
| 1137   | No file  | `bf19d9e36b8b`  |
| 1132   | No file  | `bf19d9e36b8b`  |
| 1127   | No file  | `bf19d9e36b8b`  |
| 1122   | No file  | `bf19d9e36b8b`  |
| 1118   | No file  | `bf19d9e36b8b`  |
| 1114   | No file  | `bf19d9e36b8b`  |
| 1109   | No file  | `bf19d9e36b8b`  |
| 1102   | No file  | `bf19d9e36b8b`  |
| 1096   | No file  | `bf19d9e36b8b`  |
| 1088   | No file  | `bf19d9e36b8b`  |
| 1081   | No file  | `bf19d9e36b8b`  |
| 1076   | No file  | `bf19d9e36b8b`  |
| 1069   | No file  | `bf19d9e36b8b`  |
| 1064   | No file  | `bf19d9e36b8b`  |
| 1058   | No file  | `bf19d9e36b8b`  |
| 1051   | No file  | `bf19d9e36b8b`  |
| 1044   | No file  | `bf19d9e36b8b`  |
| 1036   | No file  | `bf19d9e36b8b`  |
| 1026   | No file  | `bf19d9e36b8b`  |
| 1016   | No file  | `bf19d9e36b8b`  |
| 1009   | No file  | `bf19d9e36b8b`  |
| 1005   | No file  | `bf19d9e36b8b`  |
| 1000   | No file  | `bf19d9e36b8b`  |
| 998    | No file  | `bf19d9e36b8b`  |
| 990    | No file  | `bf19d9e36b8b`  |
| 979    | No file  | `bf19d9e36b8b`  |
| 972    | No file  | `bf19d9e36b8b`  |
| 963    | No file  | `bf19d9e36b8b`  |
| 955    | No file  | `bf19d9e36b8b`  |
| 946    | No file  | `bf19d9e36b8b`  |
| 938    | No file  | `bf19d9e36b8b`  |
| 927    | No file  | `bf19d9e36b8b`  |
| 911    | No file  | `bf19d9e36b8b`  |
| 904    | No file  | `bf19d9e36b8b`  |
| 899    | No file  | `bf19d9e36b8b`  |
| 894    | No file  | `bf19d9e36b8b`  |
| 885    | No file  | `bf19d9e36b8b`  |
| 879    | No file  | `bf19d9e36b8b`  |
| 872    | No file  | `bf19d9e36b8b`  |
| 864    | No file  | `bf19d9e36b8b`  |
| 855    | No file  | `bf19d9e36b8b`  |
| 853    | No file  | `bf19d9e36b8b`  |
| 845    | No file  | `bf19d9e36b8b`  |
| 837    | No file  | `bf19d9e36b8b`  |
| 829    | No file  | `bf19d9e36b8b`  |
| 822    | No file  | `bf19d9e36b8b`  |
| 814    | No file  | `bf19d9e36b8b`  |
| 805    | No file  | `bf19d9e36b8b`  |
| 794    | No file  | `bf19d9e36b8b`  |
| 787    | No file  | `bf19d9e36b8b`  |
| 780    | No file  | `bf19d9e36b8b`  |
| 771    | No file  | `bf19d9e36b8b`  |
| 760    | No file  | `bf19d9e36b8b`  |
| 748    | No file  | `bf19d9e36b8b`  |
| 741    | No file  | `bf19d9e36b8b`  |
| 736    | No file  | `bf19d9e36b8b`  |
| 731    | No file  | `bf19d9e36b8b`  |
| 723    | No file  | `bf19d9e36b8b`  |
| 711    | No file  | `bf19d9e36b8b`  |
| 707    | No file  | `bf19d9e36b8b`  |
| 697    | No file  | `bf19d9e36b8b`  |
| 689    | No file  | `bf19d9e36b8b`  |
| 683    | No file  | `bf19d9e36b8b`  |
| 678    | No file  | `bf19d9e36b8b`  |
| 670    | No file  | `bf19d9e36b8b`  |
| 661    | No file  | `bf19d9e36b8b`  |
| 656    | No file  | `bf19d9e36b8b`  |
| 652    | No file  | `bf19d9e36b8b`  |
| 643    | No file  | `bf19d9e36b8b`  |
| 637    | No file  | `bf19d9e36b8b`  |
| 630    | No file  | `bf19d9e36b8b`  |
| 627    | No file  | `bf19d9e36b8b`  |
| 621    | No file  | `bf19d9e36b8b`  |
| 617    | No file  | `bf19d9e36b8b`  |
| 615    | No file  | `bf19d9e36b8b`  |
| 606    | No file  | `bf19d9e36b8b`  |
| 599    | No file  | `bf19d9e36b8b`  |
| 592    | No file  | `bf19d9e36b8b`  |
| 586    | No file  | `bf19d9e36b8b`  |
| 577    | No file  | `bf19d9e36b8b`  |
| 569    | No file  | `bf19d9e36b8b`  |
| 561    | No file  | `bf19d9e36b8b`  |
| 554    | No file  | `bf19d9e36b8b`  |
| 542    | No file  | `bf19d9e36b8b`  |
| 532    | No file  | `bf19d9e36b8b`  |
| 531    | No file  | `bf19d9e36b8b`  |
| 526    | No file  | `bf19d9e36b8b`  |
| 521    | No file  | `bf19d9e36b8b`  |
| 517    | No file  | `bf19d9e36b8b`  |
| 510    | No file  | `bf19d9e36b8b`  |
| 508    | No file  | `bf19d9e36b8b`  |
| 504    | No file  | `bf19d9e36b8b`  |
| 497    | No file  | `bf19d9e36b8b`  |
| 491    | No file  | `bf19d9e36b8b`  |
| 485    | No file  | `bf19d9e36b8b`  |
| 478    | No file  | `bf19d9e36b8b`  |
| 472    | No file  | `bf19d9e36b8b`  |
| 466    | No file  | `bf19d9e36b8b`  |
| 457    | No file  | `bf19d9e36b8b`  |
| 452    | No file  | `bf19d9e36b8b`  |
| 449    | No file  | `bf19d9e36b8b`  |
| 435    | No file  | `bf19d9e36b8b`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                        |
| --------------------- | -------- | --------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6 |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                     |
| ------------------- | -------------- | ------------ | ----------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                              |
| `+0x04`             | u32            | row_count    | Number of rows                            |
| `+0x08`             | Row[row_count] | rows         | See Row                                   |
| `rows+0x00`         | String Table   | string_table | See String Table                          |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                |

### Row (12 bytes)

| Offset  | Type | Field                     | Notes                                                        |
| ------- | ---- | ------------------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | character_key             | `characterstatic.dbss` key; the handler shows its LOC type 6 name |
| `+0x04` | u32  | target_monster_max_radius | `3000`, `5000` or `7000` on client 3482                      |
| `+0x08` | u32  | find_player_max_radius    | `4000` to `10000` on client 3482; greater than `target_monster_max_radius` on every row |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (10 bytes)

| Offset  | Type | Field                     | Notes |
| ------- | ---- | ------------------------- | ----- |
| `+0x00` | u16  | character_key             |       |
| `+0x02` | u32  | target_monster_max_radius |       |
| `+0x06` | u32  | find_player_max_radius    |       |

## Rows

Client 3482, in file order.

| `character_key` | Name (LOC type 6)     | `target_monster_max_radius` | `find_player_max_radius` |
| --------------- | --------------------- | --------------------------- | ------------------------ |
| `21246`         | Black Spirit's Energy | `7000`                      | `10000`                  |
| `20900`         | Black Spirit's Energy | `5000`                      | `8000`                   |
| `20899`         | Black Spirit's Energy | `3000`                      | `6000`                   |
| `20885`         | Test                  | `7000`                      | `8000`                   |
| `20884`         | Test                  | `5000`                      | `6000`                   |
| `20883`         | Test                  | `3000`                      | `4000`                   |

## Field Names

Every key resolves to a LOC type 6 character name, so `character_key` names
the meaning. The two radii are the columns `TargetMonsterMaxRadius` and
`FindPlayerMaxRadius` of the `ManagerControl` sheet of a set of server sheets from
about client 2052, equal on all six rows of that client. Client 1784 has no such
file.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/world_tables.py`: the
  character key and name per row.
