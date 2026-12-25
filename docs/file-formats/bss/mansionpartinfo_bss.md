# `mansionpartinfo.bss` Format

## Purpose

The part pictures of the manors whose parts can be changed in installation
mode: one fixed-size row per manor part with the manor's ID, the part index
and the picture path as a string table index. Each picture is a blueprint of
the whole building, an overhead cutaway render with that part highlighted in
magenta. The rows name buildings, not characters, although the manor ID is the
building's key in `characterstatic.dbss`, where houses are records like NPCs.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records          | Row bytes |
| ------ | -------------- | --------------------- | ----- | ---------------- | --------- |
| 3      | 3561 and later | `mansionpartinfo.bss` | 682   | 9 Manor Part Row | 14        |
| 2      | 1642 to 3537   | `mansionpartinfo.bss` | 664   | 9 Manor Part Row | 12        |
| 1      | 1737 to 2151   | `mansionpartinfo.bss` | 491   | 6 Manor Part Row | 16        |

| Layout | File                  | Known         | Unknown      |
| ------ | --------------------- | ------------- | ------------ |
| 3      | `mansionpartinfo.bss` | 637 B (93.4%) | 45 B (6.6%)  |
| 2      | `mansionpartinfo.bss` | 619 B (93.2%) | 45 B (6.8%)  |
| 1      | `mansionpartinfo.bss` | 437 B (89.0%) | 54 B (11.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `3a17c0873a04`  |
| 3537   | Layout 2 | `3a17c0873a04`  |
| 3483   | Layout 2 | `d0a188773fff`  |
| 3482   | Layout 2 | `3a17c0873a04`  |
| 3474   | Layout 2 | `3a17c0873a04`  |
| 3473   | Layout 2 | `3a17c0873a04`  |
| 3464   | Layout 2 | `3a17c0873a04`  |
| 3458   | Layout 2 | `3a17c0873a04`  |
| 3454   | Layout 2 | `3a17c0873a04`  |
| 3444   | Layout 2 | `3a17c0873a04`  |
| 3435   | Layout 2 | `3a17c0873a04`  |
| 3426   | Layout 2 | `3a17c0873a04`  |
| 3418   | Layout 2 | `3a17c0873a04`  |
| 3412   | Layout 2 | `3a17c0873a04`  |
| 3402   | Layout 2 | `3a17c0873a04`  |
| 3396   | Layout 2 | `3a17c0873a04`  |
| 3387   | Layout 2 | `3a17c0873a04`  |
| 3381   | Layout 2 | `3a17c0873a04`  |
| 3373   | Layout 2 | `3a17c0873a04`  |
| 3364   | Layout 2 | `3a17c0873a04`  |
| 3356   | Layout 2 | `3a17c0873a04`  |
| 3349   | Layout 2 | `3a17c0873a04`  |
| 3342   | Layout 2 | `3a17c0873a04`  |
| 3335   | Layout 2 | `3a17c0873a04`  |
| 3326   | Layout 2 | `3a17c0873a04`  |
| 3321   | Layout 2 | `3a17c0873a04`  |
| 3314   | Layout 2 | `3a17c0873a04`  |
| 3303   | Layout 2 | `3a17c0873a04`  |
| 3302   | Layout 2 | `3a17c0873a04`  |
| 3293   | Layout 2 | `3a17c0873a04`  |
| 3283   | Layout 2 | `3a17c0873a04`  |
| 3275   | Layout 2 | `3a17c0873a04`  |
| 3267   | Layout 2 | `3a17c0873a04`  |
| 3258   | Layout 2 | `3a17c0873a04`  |
| 3251   | Layout 2 | `3a17c0873a04`  |
| 3242   | Layout 2 | `3a17c0873a04`  |
| 3235   | Layout 2 | `3a17c0873a04`  |
| 3229   | Layout 2 | `3a17c0873a04`  |
| 3212   | Layout 2 | `3a17c0873a04`  |
| 3203   | Layout 2 | `3a17c0873a04`  |
| 3193   | Layout 2 | `3a17c0873a04`  |
| 3186   | Layout 2 | `3a17c0873a04`  |
| 3177   | Layout 2 | `3a17c0873a04`  |
| 3169   | Layout 2 | `3a17c0873a04`  |
| 3158   | Layout 2 | `3a17c0873a04`  |
| 3151   | Layout 2 | `3a17c0873a04`  |
| 3144   | Layout 2 | `3a17c0873a04`  |
| 3133   | Layout 2 | `3a17c0873a04`  |
| 3125   | Layout 2 | `3a17c0873a04`  |
| 3118   | Layout 2 | `3a17c0873a04`  |
| 3111   | Layout 2 | `3a17c0873a04`  |
| 3103   | Layout 2 | `3a17c0873a04`  |
| 3095   | Layout 2 | `3a17c0873a04`  |
| 3086   | Layout 2 | `3a17c0873a04`  |
| 3072   | Layout 2 | `3a17c0873a04`  |
| 3062   | Layout 2 | `3a17c0873a04`  |
| 3052   | Layout 2 | `3a17c0873a04`  |
| 3045   | Layout 2 | `3a17c0873a04`  |
| 3037   | Layout 2 | `3a17c0873a04`  |
| 3030   | Layout 2 | `3a17c0873a04`  |
| 3021   | Layout 2 | `3a17c0873a04`  |
| 3012   | Layout 2 | `3a17c0873a04`  |
| 3002   | Layout 2 | `3a17c0873a04`  |
| 2995   | Layout 2 | `3a17c0873a04`  |
| 2987   | Layout 2 | `3a17c0873a04`  |
| 2978   | Layout 2 | `3a17c0873a04`  |
| 2970   | Layout 2 | `3a17c0873a04`  |
| 2959   | Layout 2 | `3a17c0873a04`  |
| 2951   | Layout 2 | `3a17c0873a04`  |
| 2942   | Layout 2 | `3a17c0873a04`  |
| 2935   | Layout 2 | `3a17c0873a04`  |
| 2932   | Layout 2 | `3a17c0873a04`  |
| 2923   | Layout 2 | `3a17c0873a04`  |
| 2919   | Layout 2 | `3a17c0873a04`  |
| 2907   | Layout 2 | `3a17c0873a04`  |
| 2900   | Layout 2 | `3a17c0873a04`  |
| 2891   | Layout 2 | `3a17c0873a04`  |
| 2882   | Layout 2 | `3a17c0873a04`  |
| 2872   | Layout 2 | `3a17c0873a04`  |
| 2863   | Layout 2 | `3a17c0873a04`  |
| 2855   | Layout 2 | `3a17c0873a04`  |
| 2849   | Layout 2 | `3a17c0873a04`  |
| 2844   | Layout 2 | `3a17c0873a04`  |
| 2834   | Layout 2 | `3a17c0873a04`  |
| 2825   | Layout 2 | `3a17c0873a04`  |
| 2819   | Layout 2 | `3a17c0873a04`  |
| 2811   | Layout 2 | `3a17c0873a04`  |
| 2803   | Layout 2 | `3a17c0873a04`  |
| 2794   | Layout 2 | `3a17c0873a04`  |
| 2783   | Layout 2 | `3a17c0873a04`  |
| 2774   | Layout 2 | `3a17c0873a04`  |
| 2765   | Layout 2 | `3a17c0873a04`  |
| 2756   | Layout 2 | `3a17c0873a04`  |
| 2750   | Layout 2 | `3a17c0873a04`  |
| 2743   | Layout 2 | `3a17c0873a04`  |
| 2736   | Layout 2 | `3a17c0873a04`  |
| 2726   | Layout 2 | `3a17c0873a04`  |
| 2717   | Layout 2 | `3a17c0873a04`  |
| 2709   | Layout 2 | `3a17c0873a04`  |
| 2703   | Layout 2 | `3a17c0873a04`  |
| 2695   | Layout 2 | `3a17c0873a04`  |
| 2684   | Layout 2 | `3a17c0873a04`  |
| 2672   | Layout 2 | `3a17c0873a04`  |
| 2665   | Layout 2 | `3a17c0873a04`  |
| 2657   | Layout 2 | `3a17c0873a04`  |
| 2649   | Layout 2 | `3a17c0873a04`  |
| 2644   | Layout 2 | `3a17c0873a04`  |
| 2637   | Layout 2 | `3a17c0873a04`  |
| 2629   | Layout 2 | `3a17c0873a04`  |
| 2619   | Layout 2 | `3a17c0873a04`  |
| 2612   | Layout 2 | `3a17c0873a04`  |
| 2606   | Layout 2 | `3a17c0873a04`  |
| 2602   | Layout 2 | `3a17c0873a04`  |
| 2601   | Layout 2 | `3a17c0873a04`  |
| 2592   | Layout 2 | `3a17c0873a04`  |
| 2583   | Layout 2 | `3a17c0873a04`  |
| 2575   | Layout 2 | `3a17c0873a04`  |
| 2567   | Layout 2 | `3a17c0873a04`  |
| 2560   | Layout 2 | `3a17c0873a04`  |
| 2553   | Layout 2 | `3a17c0873a04`  |
| 2545   | Layout 2 | `3a17c0873a04`  |
| 2538   | Layout 2 | `3a17c0873a04`  |
| 2529   | Layout 2 | `3a17c0873a04`  |
| 2519   | Layout 2 | `3a17c0873a04`  |
| 2513   | Layout 2 | `3a17c0873a04`  |
| 2510   | Layout 2 | `3a17c0873a04`  |
| 2507   | Layout 2 | `3a17c0873a04`  |
| 2503   | Layout 2 | `3a17c0873a04`  |
| 2498   | Layout 2 | `3a17c0873a04`  |
| 2492   | Layout 2 | `3a17c0873a04`  |
| 2487   | Layout 2 | `3a17c0873a04`  |
| 2480   | Layout 2 | `3a17c0873a04`  |
| 2474   | Layout 2 | `3a17c0873a04`  |
| 2468   | Layout 2 | `3a17c0873a04`  |
| 2460   | Layout 2 | `3a17c0873a04`  |
| 2453   | Layout 2 | `3a17c0873a04`  |
| 2444   | Layout 2 | `3a17c0873a04`  |
| 2438   | Layout 2 | `3a17c0873a04`  |
| 2434   | Layout 2 | `3a17c0873a04`  |
| 2429   | Layout 2 | `3a17c0873a04`  |
| 2421   | Layout 2 | `3a17c0873a04`  |
| 2414   | Layout 2 | `3a17c0873a04`  |
| 2407   | Layout 2 | `3a17c0873a04`  |
| 2401   | Layout 2 | `3a17c0873a04`  |
| 2397   | Layout 2 | `3a17c0873a04`  |
| 2393   | Layout 2 | `3a17c0873a04`  |
| 2384   | Layout 2 | `3a17c0873a04`  |
| 2378   | Layout 2 | `3a17c0873a04`  |
| 2372   | Layout 2 | `3a17c0873a04`  |
| 2358   | Layout 2 | `3a17c0873a04`  |
| 2352   | Layout 2 | `3a17c0873a04`  |
| 2347   | Layout 2 | `3a17c0873a04`  |
| 2343   | Layout 2 | `3a17c0873a04`  |
| 2335   | Layout 2 | `3a17c0873a04`  |
| 2327   | Layout 2 | `3a17c0873a04`  |
| 2324   | Layout 2 | `3a17c0873a04`  |
| 2319   | Layout 2 | `3a17c0873a04`  |
| 2313   | Layout 2 | `3a17c0873a04`  |
| 2308   | Layout 2 | `3a17c0873a04`  |
| 2302   | Layout 2 | `3a17c0873a04`  |
| 2295   | Layout 2 | `3a17c0873a04`  |
| 2290   | Layout 2 | `3a17c0873a04`  |
| 2284   | Layout 2 | `3a17c0873a04`  |
| 2276   | Layout 2 | `3a17c0873a04`  |
| 2269   | Layout 2 | `3a17c0873a04`  |
| 2259   | Layout 2 | `3a17c0873a04`  |
| 2250   | Layout 2 | `3a17c0873a04`  |
| 2243   | Layout 2 | `3a17c0873a04`  |
| 2235   | Layout 2 | `3a17c0873a04`  |
| 2229   | Layout 2 | `3a17c0873a04`  |
| 2224   | Layout 2 | `3a17c0873a04`  |
| 2218   | Layout 2 | `3a17c0873a04`  |
| 2215   | Layout 2 | `3a17c0873a04`  |
| 2207   | Layout 2 | `3a17c0873a04`  |
| 2203   | Layout 2 | `3a17c0873a04`  |
| 2196   | Layout 2 | `3a17c0873a04`  |
| 2192   | Layout 2 | `3a17c0873a04`  |
| 2189   | Layout 2 | `3a17c0873a04`  |
| 2183   | Layout 2 | `3a17c0873a04`  |
| 2179   | Layout 2 | `3a17c0873a04`  |
| 2171   | Layout 2 | `3a17c0873a04`  |
| 2163   | Layout 2 | `3a17c0873a04`  |
| 2156   | Layout 2 | `3a17c0873a04`  |
| 2151   | Layout 1 | `3a17c0873a04`  |
| 2147   | Layout 1 | `3a17c0873a04`  |
| 2142   | Layout 1 | `3a17c0873a04`  |
| 2138   | Layout 1 | `3a17c0873a04`  |
| 2134   | Layout 1 | `3a17c0873a04`  |
| 2130   | Layout 1 | `3a17c0873a04`  |
| 2122   | Layout 1 | `3a17c0873a04`  |
| 2107   | Layout 1 | `3a17c0873a04`  |
| 2098   | Layout 1 | `3a17c0873a04`  |
| 2089   | Layout 1 | `3a17c0873a04`  |
| 2081   | Layout 1 | `3a17c0873a04`  |
| 2073   | Layout 1 | `3a17c0873a04`  |
| 2067   | Layout 1 | `3a17c0873a04`  |
| 2063   | Layout 1 | `3a17c0873a04`  |
| 2059   | Layout 1 | `3a17c0873a04`  |
| 2052   | Layout 1 | `3a17c0873a04`  |
| 2044   | Layout 1 | `3a17c0873a04`  |
| 2039   | Layout 1 | `3a17c0873a04`  |
| 2032   | Layout 1 | `3a17c0873a04`  |
| 2025   | Layout 1 | `3a17c0873a04`  |
| 2011   | Layout 1 | `3a17c0873a04`  |
| 2005   | Layout 1 | `3a17c0873a04`  |
| 2000   | Layout 1 | `3a17c0873a04`  |
| 1996   | Layout 1 | `3a17c0873a04`  |
| 1991   | Layout 1 | `3a17c0873a04`  |
| 1985   | Layout 1 | `3a17c0873a04`  |
| 1980   | Layout 1 | `3a17c0873a04`  |
| 1969   | Layout 1 | `3a17c0873a04`  |
| 1964   | Layout 1 | `3a17c0873a04`  |
| 1958   | Layout 1 | `3a17c0873a04`  |
| 1950   | Layout 1 | `3a17c0873a04`  |
| 1945   | Layout 1 | `3a17c0873a04`  |
| 1937   | Layout 1 | `3a17c0873a04`  |
| 1933   | Layout 1 | `3a17c0873a04`  |
| 1927   | Layout 1 | `3a17c0873a04`  |
| 1921   | Layout 1 | `3a17c0873a04`  |
| 1914   | Layout 1 | `3a17c0873a04`  |
| 1908   | Layout 1 | `3a17c0873a04`  |
| 1897   | Layout 1 | `3a17c0873a04`  |
| 1892   | Layout 1 | `3a17c0873a04`  |
| 1886   | Layout 1 | `3a17c0873a04`  |
| 1881   | Layout 1 | `3a17c0873a04`  |
| 1871   | Layout 1 | `3a17c0873a04`  |
| 1866   | Layout 1 | `3a17c0873a04`  |
| 1862   | Layout 1 | `3a17c0873a04`  |
| 1854   | Layout 1 | `3a17c0873a04`  |
| 1846   | Layout 1 | `3a17c0873a04`  |
| 1838   | Layout 1 | `3a17c0873a04`  |
| 1832   | Layout 1 | `3a17c0873a04`  |
| 1826   | Layout 1 | `3a17c0873a04`  |
| 1822   | Layout 1 | `3a17c0873a04`  |
| 1818   | Layout 1 | `3a17c0873a04`  |
| 1804   | Layout 1 | `3a17c0873a04`  |
| 1794   | Layout 1 | `3a17c0873a04`  |
| 1790   | Layout 1 | `3a17c0873a04`  |
| 1784   | Layout 1 | `3a17c0873a04`  |
| 1774   | Layout 1 | `3a17c0873a04`  |
| 1771   | Layout 1 | `3a17c0873a04`  |
| 1762   | Layout 1 | `3a17c0873a04`  |
| 1759   | Layout 1 | `3a17c0873a04`  |
| 1754   | Layout 1 | `3a17c0873a04`  |
| 1749   | Layout 1 | `3a17c0873a04`  |
| 1743   | Layout 1 | `3a17c0873a04`  |
| 1737   | Layout 1 | `3a17c0873a04`  |
| 1731   | Layout 2 | `3a17c0873a04`  |
| 1725   | Layout 2 | `3a17c0873a04`  |
| 1717   | Layout 2 | `3a17c0873a04`  |
| 1710   | Layout 2 | `3a17c0873a04`  |
| 1704   | Layout 2 | `3a17c0873a04`  |
| 1698   | Layout 2 | `3a17c0873a04`  |
| 1690   | Layout 2 | `3a17c0873a04`  |
| 1685   | Layout 2 | `3a17c0873a04`  |
| 1680   | Layout 2 | `3a17c0873a04`  |
| 1674   | Layout 2 | `3a17c0873a04`  |
| 1668   | Layout 2 | `3a17c0873a04`  |
| 1659   | Layout 2 | `3a17c0873a04`  |
| 1649   | Layout 2 | `3a17c0873a04`  |
| 1642   | Layout 2 | `3a17c0873a04`  |
| 1636   | No file  | `3a17c0873a04`  |
| 1628   | No file  | `3a17c0873a04`  |
| 1622   | No file  | `3a17c0873a04`  |
| 1614   | No file  | `3a17c0873a04`  |
| 1608   | No file  | `3a17c0873a04`  |
| 1602   | No file  | `3a17c0873a04`  |
| 1598   | No file  | `3a17c0873a04`  |
| 1594   | No file  | `3a17c0873a04`  |
| 1590   | No file  | `3a17c0873a04`  |
| 1587   | No file  | `3a17c0873a04`  |
| 1584   | No file  | `3a17c0873a04`  |
| 1579   | No file  | `3a17c0873a04`  |
| 1572   | No file  | `3a17c0873a04`  |
| 1565   | No file  | `3a17c0873a04`  |
| 1559   | No file  | `3a17c0873a04`  |
| 1554   | No file  | `3a17c0873a04`  |
| 1547   | No file  | `3a17c0873a04`  |
| 1537   | No file  | `3a17c0873a04`  |
| 1529   | No file  | `3a17c0873a04`  |
| 1524   | No file  | `3a17c0873a04`  |
| 1519   | No file  | `3a17c0873a04`  |
| 1509   | No file  | `3a17c0873a04`  |
| 1506   | No file  | `3a17c0873a04`  |
| 1504   | No file  | `3a17c0873a04`  |
| 1500   | No file  | `3a17c0873a04`  |
| 1493   | No file  | `3a17c0873a04`  |
| 1489   | No file  | `3a17c0873a04`  |
| 1485   | No file  | `3a17c0873a04`  |
| 1481   | No file  | `3a17c0873a04`  |
| 1474   | No file  | `3a17c0873a04`  |
| 1466   | No file  | `3a17c0873a04`  |
| 1462   | No file  | `3a17c0873a04`  |
| 1459   | No file  | `3a17c0873a04`  |
| 1453   | No file  | `3a17c0873a04`  |
| 1450   | No file  | `3a17c0873a04`  |
| 1445   | No file  | `3a17c0873a04`  |
| 1439   | No file  | `3a17c0873a04`  |
| 1433   | No file  | `3a17c0873a04`  |
| 1430   | No file  | `3a17c0873a04`  |
| 1426   | No file  | `3a17c0873a04`  |
| 1421   | No file  | `3a17c0873a04`  |
| 1417   | No file  | `3a17c0873a04`  |
| 1416   | No file  | `3a17c0873a04`  |
| 1409   | No file  | `3a17c0873a04`  |
| 1405   | No file  | `3a17c0873a04`  |
| 1401   | No file  | `3a17c0873a04`  |
| 1396   | No file  | `3a17c0873a04`  |
| 1391   | No file  | `3a17c0873a04`  |
| 1390   | No file  | `3a17c0873a04`  |
| 1386   | No file  | `3a17c0873a04`  |
| 1381   | No file  | `3a17c0873a04`  |
| 1379   | No file  | `3a17c0873a04`  |
| 1372   | No file  | `3a17c0873a04`  |
| 1366   | No file  | `3a17c0873a04`  |
| 1364   | No file  | `3a17c0873a04`  |
| 1363   | No file  | `3a17c0873a04`  |
| 1360   | No file  | `3a17c0873a04`  |
| 1358   | No file  | `3a17c0873a04`  |
| 1355   | No file  | `3a17c0873a04`  |
| 1351   | No file  | `3a17c0873a04`  |
| 1348   | No file  | `3a17c0873a04`  |
| 1346   | No file  | `3a17c0873a04`  |
| 1341   | No file  | `3a17c0873a04`  |
| 1340   | No file  | `3a17c0873a04`  |
| 1338   | No file  | `3a17c0873a04`  |
| 1335   | No file  | `3a17c0873a04`  |
| 1333   | No file  | `3a17c0873a04`  |
| 1329   | No file  | `3a17c0873a04`  |
| 1327   | No file  | `3a17c0873a04`  |
| 1324   | No file  | `3a17c0873a04`  |
| 1321   | No file  | `3a17c0873a04`  |
| 1319   | No file  | `3a17c0873a04`  |
| 1318   | No file  | `3a17c0873a04`  |
| 1316   | No file  | `3a17c0873a04`  |
| 1313   | No file  | `3a17c0873a04`  |
| 1311   | No file  | `3a17c0873a04`  |
| 1309   | No file  | `3a17c0873a04`  |
| 1304   | No file  | `3a17c0873a04`  |
| 1292   | No file  | `3a17c0873a04`  |
| 1286   | No file  | `3a17c0873a04`  |
| 1280   | No file  | `3a17c0873a04`  |
| 1276   | No file  | `3a17c0873a04`  |
| 1267   | No file  | `3a17c0873a04`  |
| 1261   | No file  | `3a17c0873a04`  |
| 1256   | No file  | `3a17c0873a04`  |
| 1250   | No file  | `3a17c0873a04`  |
| 1246   | No file  | `3a17c0873a04`  |
| 1239   | No file  | `3a17c0873a04`  |
| 1230   | No file  | `3a17c0873a04`  |
| 1226   | No file  | `3a17c0873a04`  |
| 1220   | No file  | `3a17c0873a04`  |
| 1217   | No file  | `3a17c0873a04`  |
| 1211   | No file  | `3a17c0873a04`  |
| 1210   | No file  | `3a17c0873a04`  |
| 1208   | No file  | `3a17c0873a04`  |
| 1203   | No file  | `3a17c0873a04`  |
| 1197   | No file  | `3a17c0873a04`  |
| 1194   | No file  | `3a17c0873a04`  |
| 1192   | No file  | `3a17c0873a04`  |
| 1187   | No file  | `3a17c0873a04`  |
| 1183   | No file  | `3a17c0873a04`  |
| 1177   | No file  | `3a17c0873a04`  |
| 1173   | No file  | `3a17c0873a04`  |
| 1167   | No file  | `3a17c0873a04`  |
| 1164   | No file  | `3a17c0873a04`  |
| 1156   | No file  | `3a17c0873a04`  |
| 1149   | No file  | `3a17c0873a04`  |
| 1144   | No file  | `3a17c0873a04`  |
| 1137   | No file  | `3a17c0873a04`  |
| 1132   | No file  | `3a17c0873a04`  |
| 1127   | No file  | `3a17c0873a04`  |
| 1122   | No file  | `3a17c0873a04`  |
| 1118   | No file  | `3a17c0873a04`  |
| 1114   | No file  | `3a17c0873a04`  |
| 1109   | No file  | `3a17c0873a04`  |
| 1102   | No file  | `3a17c0873a04`  |
| 1096   | No file  | `3a17c0873a04`  |
| 1088   | No file  | `3a17c0873a04`  |
| 1081   | No file  | `3a17c0873a04`  |
| 1076   | No file  | `3a17c0873a04`  |
| 1069   | No file  | `3a17c0873a04`  |
| 1064   | No file  | `3a17c0873a04`  |
| 1058   | No file  | `3a17c0873a04`  |
| 1051   | No file  | `3a17c0873a04`  |
| 1044   | No file  | `3a17c0873a04`  |
| 1036   | No file  | `3a17c0873a04`  |
| 1026   | No file  | `3a17c0873a04`  |
| 1016   | No file  | `3a17c0873a04`  |
| 1009   | No file  | `3a17c0873a04`  |
| 1005   | No file  | `3a17c0873a04`  |
| 1000   | No file  | `3a17c0873a04`  |
| 998    | No file  | `3a17c0873a04`  |
| 990    | No file  | `3a17c0873a04`  |
| 979    | No file  | `3a17c0873a04`  |
| 972    | No file  | `3a17c0873a04`  |
| 963    | No file  | `3a17c0873a04`  |
| 955    | No file  | `3a17c0873a04`  |
| 946    | No file  | `3a17c0873a04`  |
| 938    | No file  | `3a17c0873a04`  |
| 927    | No file  | `3a17c0873a04`  |
| 911    | No file  | `3a17c0873a04`  |
| 904    | No file  | `3a17c0873a04`  |
| 899    | No file  | `3a17c0873a04`  |
| 894    | No file  | `3a17c0873a04`  |
| 885    | No file  | `3a17c0873a04`  |
| 879    | No file  | `3a17c0873a04`  |
| 872    | No file  | `3a17c0873a04`  |
| 864    | No file  | `3a17c0873a04`  |
| 855    | No file  | `3a17c0873a04`  |
| 853    | No file  | `3a17c0873a04`  |
| 845    | No file  | `3a17c0873a04`  |
| 837    | No file  | `3a17c0873a04`  |
| 829    | No file  | `3a17c0873a04`  |
| 822    | No file  | `3a17c0873a04`  |
| 814    | No file  | `3a17c0873a04`  |
| 805    | No file  | `3a17c0873a04`  |
| 794    | No file  | `3a17c0873a04`  |
| 787    | No file  | `3a17c0873a04`  |
| 780    | No file  | `3a17c0873a04`  |
| 771    | No file  | `3a17c0873a04`  |
| 760    | No file  | `3a17c0873a04`  |
| 748    | No file  | `3a17c0873a04`  |
| 741    | No file  | `3a17c0873a04`  |
| 736    | No file  | `3a17c0873a04`  |
| 731    | No file  | `3a17c0873a04`  |
| 723    | No file  | `3a17c0873a04`  |
| 711    | No file  | `3a17c0873a04`  |
| 707    | No file  | `3a17c0873a04`  |
| 697    | No file  | `3a17c0873a04`  |
| 689    | No file  | `3a17c0873a04`  |
| 683    | No file  | `3a17c0873a04`  |
| 678    | No file  | `3a17c0873a04`  |
| 670    | No file  | `3a17c0873a04`  |
| 661    | No file  | `3a17c0873a04`  |
| 656    | No file  | `3a17c0873a04`  |
| 652    | No file  | `3a17c0873a04`  |
| 643    | No file  | `3a17c0873a04`  |
| 637    | No file  | `3a17c0873a04`  |
| 630    | No file  | `3a17c0873a04`  |
| 627    | No file  | `3a17c0873a04`  |
| 621    | No file  | `3a17c0873a04`  |
| 617    | No file  | `3a17c0873a04`  |
| 615    | No file  | `3a17c0873a04`  |
| 606    | No file  | `3a17c0873a04`  |
| 599    | No file  | `3a17c0873a04`  |
| 592    | No file  | `3a17c0873a04`  |
| 586    | No file  | `3a17c0873a04`  |
| 577    | No file  | `3a17c0873a04`  |
| 569    | No file  | `3a17c0873a04`  |
| 561    | No file  | `3a17c0873a04`  |
| 554    | No file  | `3a17c0873a04`  |
| 542    | No file  | `3a17c0873a04`  |
| 532    | No file  | `3a17c0873a04`  |
| 531    | No file  | `3a17c0873a04`  |
| 526    | No file  | `3a17c0873a04`  |
| 521    | No file  | `3a17c0873a04`  |
| 517    | No file  | `3a17c0873a04`  |
| 510    | No file  | `3a17c0873a04`  |
| 508    | No file  | `3a17c0873a04`  |
| 504    | No file  | `3a17c0873a04`  |
| 497    | No file  | `3a17c0873a04`  |
| 491    | No file  | `3a17c0873a04`  |
| 485    | No file  | `3a17c0873a04`  |
| 478    | No file  | `3a17c0873a04`  |
| 472    | No file  | `3a17c0873a04`  |
| 466    | No file  | `3a17c0873a04`  |
| 457    | No file  | `3a17c0873a04`  |
| 452    | No file  | `3a17c0873a04`  |
| 449    | No file  | `3a17c0873a04`  |
| 435    | No file  | `3a17c0873a04`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                  |
| --------------------- | -------- | ----------------------------------------------------- |
| `languagedata_en.loc` | Optional | Manor names, LOC type 6 keyed by `character_id`       |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_id`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 2.

### File Layout

The shared PABR string table layout of `buffsimply.bss` and
`specialenchantitem.bss` (`_common/pabr_strings.py`).

| Offset              | Type                  | Field        | Notes                                          |
| ------------------- | --------------------- | ------------ | ---------------------------------------------- |
| `+0x00`             | char[4]               | magic        | ASCII `PABR`                                   |
| `+0x04`             | u32                   | count        | Number of rows; 9 on client 3458               |
| `+0x08`             | Manor Part Row[count] | rows         | See Manor Part Row                             |
| `rows+0x00`         | String Table          | string_table | See String Table                               |
| `string_table+0x00` | u32                   | table_start  | Offset of the string table, where the rows end |
| `string_table+0x04` | u32                   | zero         | Always 0                                       |

Rows are sorted by `character_id`, then `part_index`.

### Manor Part Row (14 bytes)

| Offset  | Type | Field           | Notes                                                                 |
| ------- | ---- | --------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | character_id    | The manor building's key in `characterstatic.dbss` (its house record) |
| `+0x04` | u8   | unknown_02      | Always `1`                                                            |
| `+0x05` | u8   | part_index      | Sub-mesh part of the manor, from 0                                    |
| `+0x06` | u32  | icon_ref        | String table index of the part icon, relative to `ui_texture/`        |
| `+0x0A` | u32  | unknown_str_ref | String table index; always `1`, the empty string                      |

### String Table (variable: 4 bytes + strings)

10 strings on client 3458: the nine icon paths and, at index 1, an empty
string that every `unknown_str_ref` points at.

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries |

## Layout 2

`character_id` is a u16.

### Manor Part Row (12 bytes)

| Offset  | Type | Field           | Notes                                                                 |
| ------- | ---- | --------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u8   | unknown_02 | |
| `+0x03` | u8   | part_index | |
| `+0x04` | u32  | icon_ref | |
| `+0x08` | u32  | unknown_str_ref | |

## Layout 1

On client 1784 each row starts with a u32 `unknown_00` and every later field
sits 4 bytes later. Only the Manor Part Row differs from Layout 2. Field
names keep Layout 2's offsets, so `unknown_02` sits at `+0x06` here.

### Manor Part Row (16 bytes)

| Offset  | Type | Field           | Notes                                                                       |
| ------- | ---- | --------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32  | unknown_00      | 1, 2, 3, 4, 5, 5 in row order on client 1784                                |
| `+0x04` | u16  | character_id    |                                                                             |
| `+0x06` | u8   | unknown_02      | Always `1` on client 1784                                                   |
| `+0x07` | u8   | part_index      |                                                                             |
| `+0x08` | u32  | icon_ref        |                                                                             |
| `+0x0C` | u32  | unknown_str_ref | String table index; on client 1784 a material name such as `Mansion_STR_border_01`, or the empty string |

## Notes

- The installation mode list (`window/housing/panel_house_installationmode_list_all_1`)
  shows these icons on its "BaseMaterial" tab when the visited house is a
  manor: it reads the manor from `ToClient_VisitHouseHoldCharacterKey`, the
  number of parts from `ToClient_GetSubMeshCount`, and each part slot's icon
  from `ToClient_getPartIconPath(characterKey, partIndex)`.
- Client 3458 lists four manors: Blue Maned Lion's Manor (3815, parts 0 to 2,
  `Mantion_In1` to `Mantion_In3`) and the three Land of the Morning Light
  houses Shimhyangje (3842), Solbaram Neowa House (3844) and Hyeollokdang
  (3848), each with a wall and a floor picture. The part order is not fixed
  by kind: Shimhyangje's part 0 is its wall, the other two start with the
  floor. Blue Maned Lion's Manor highlights one wing per picture instead.
- All nine icons exist once resolved under `ui_texture/` and lowercased.
- The app indexes the part icons (`IndexKind.MANOR_PART_ICON`, read through
  `IconKind.MANOR_PART`) by `manor_part_key()`, `part_index << 32 |
  character_id`. They are blueprints of a part, so they never replace the
  manor's own `characterstatic.dbss` icon.

## Open Questions

### What do `unknown_02` and `unknown_str_ref` hold?

`unknown_02` is `1` and `unknown_str_ref` points at the empty string in all
nine rows. The string may be a part name the client never fills; with one
value each on the current client nothing tells their meaning apart.
