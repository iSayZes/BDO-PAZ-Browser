# `greatseaoption.bss` Format

## Purpose

One record of Great Ocean and island barter options: food use, the
explore cooldown, the ship management and barter ranges, barter exchange
and reset counts, discount values and two EXP values. The fields are the
client side of the `IslandExplore_Option` sheet (see Field Names).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records        | Row bytes |
| ------ | -------------- | -------------------- | ----- | -------------- | --------- |
| 5      | 2717 and later | `greatseaoption.bss` | 88    | 1 String Table | 4         |
| 4      | 1313 to 2709   | `greatseaoption.bss` | 86    | 1 String Table | 4         |
| 3      | 1304 to 1311   | `greatseaoption.bss` | 82    | 1 String Table | 4         |
| 2      | 1267 to 1292   | `greatseaoption.bss` | 54    | 1 String Table | 4         |
| 1      | 1239 to 1261   | `greatseaoption.bss` | 42    | 1 String Table | 4         |

| Layout | File                 | Known         | Unknown    |
| ------ | -------------------- | ------------- | ---------- |
| 5      | `greatseaoption.bss` | 88 B (100.0%) | 0 B (0.0%) |
| 4      | `greatseaoption.bss` | 86 B (100.0%) | 0 B (0.0%) |
| 3      | `greatseaoption.bss` | 82 B (100.0%) | 0 B (0.0%) |
| 2      | `greatseaoption.bss` | 54 B (100.0%) | 0 B (0.0%) |
| 1      | `greatseaoption.bss` | 42 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 5 | `38512f334c0b`  |
| 3561   | Layout 5 | `38512f334c0b`  |
| 3537   | Layout 5 | `38512f334c0b`  |
| 3483   | Layout 5 | `38512f334c0b`  |
| 3482   | Layout 5 | `38512f334c0b`  |
| 3474   | Layout 5 | `38512f334c0b`  |
| 3473   | Layout 5 | `38512f334c0b`  |
| 3464   | Layout 5 | `38512f334c0b`  |
| 3458   | Layout 5 | `38512f334c0b`  |
| 3454   | Layout 5 | `38512f334c0b`  |
| 3444   | Layout 5 | `38512f334c0b`  |
| 3435   | Layout 5 | `38512f334c0b`  |
| 3426   | Layout 5 | `38512f334c0b`  |
| 3418   | Layout 5 | `38512f334c0b`  |
| 3412   | Layout 5 | `38512f334c0b`  |
| 3402   | Layout 5 | `38512f334c0b`  |
| 3396   | Layout 5 | `38512f334c0b`  |
| 3387   | Layout 5 | `38512f334c0b`  |
| 3381   | Layout 5 | `38512f334c0b`  |
| 3373   | Layout 5 | `38512f334c0b`  |
| 3364   | Layout 5 | `38512f334c0b`  |
| 3356   | Layout 5 | `38512f334c0b`  |
| 3349   | Layout 5 | `38512f334c0b`  |
| 3342   | Layout 5 | `38512f334c0b`  |
| 3335   | Layout 5 | `38512f334c0b`  |
| 3326   | Layout 5 | `38512f334c0b`  |
| 3321   | Layout 5 | `38512f334c0b`  |
| 3314   | Layout 5 | `38512f334c0b`  |
| 3303   | Layout 5 | `38512f334c0b`  |
| 3302   | Layout 5 | `38512f334c0b`  |
| 3293   | Layout 5 | `38512f334c0b`  |
| 3283   | Layout 5 | `38512f334c0b`  |
| 3275   | Layout 5 | `38512f334c0b`  |
| 3267   | Layout 5 | `38512f334c0b`  |
| 3258   | Layout 5 | `38512f334c0b`  |
| 3251   | Layout 5 | `38512f334c0b`  |
| 3242   | Layout 5 | `38512f334c0b`  |
| 3235   | Layout 5 | `38512f334c0b`  |
| 3229   | Layout 5 | `38512f334c0b`  |
| 3212   | Layout 5 | `38512f334c0b`  |
| 3203   | Layout 5 | `38512f334c0b`  |
| 3193   | Layout 5 | `38512f334c0b`  |
| 3186   | Layout 5 | `38512f334c0b`  |
| 3177   | Layout 5 | `38512f334c0b`  |
| 3169   | Layout 5 | `38512f334c0b`  |
| 3158   | Layout 5 | `38512f334c0b`  |
| 3151   | Layout 5 | `38512f334c0b`  |
| 3144   | Layout 5 | `38512f334c0b`  |
| 3133   | Layout 5 | `38512f334c0b`  |
| 3125   | Layout 5 | `38512f334c0b`  |
| 3118   | Layout 5 | `38512f334c0b`  |
| 3111   | Layout 5 | `38512f334c0b`  |
| 3103   | Layout 5 | `38512f334c0b`  |
| 3095   | Layout 5 | `38512f334c0b`  |
| 3086   | Layout 5 | `38512f334c0b`  |
| 3072   | Layout 5 | `38512f334c0b`  |
| 3062   | Layout 5 | `38512f334c0b`  |
| 3052   | Layout 5 | `38512f334c0b`  |
| 3045   | Layout 5 | `38512f334c0b`  |
| 3037   | Layout 5 | `38512f334c0b`  |
| 3030   | Layout 5 | `38512f334c0b`  |
| 3021   | Layout 5 | `38512f334c0b`  |
| 3012   | Layout 5 | `38512f334c0b`  |
| 3002   | Layout 5 | `38512f334c0b`  |
| 2995   | Layout 5 | `38512f334c0b`  |
| 2987   | Layout 5 | `38512f334c0b`  |
| 2978   | Layout 5 | `38512f334c0b`  |
| 2970   | Layout 5 | `38512f334c0b`  |
| 2959   | Layout 5 | `38512f334c0b`  |
| 2951   | Layout 5 | `38512f334c0b`  |
| 2942   | Layout 5 | `38512f334c0b`  |
| 2935   | Layout 5 | `38512f334c0b`  |
| 2932   | Layout 5 | `38512f334c0b`  |
| 2923   | Layout 5 | `38512f334c0b`  |
| 2919   | Layout 5 | `38512f334c0b`  |
| 2907   | Layout 5 | `38512f334c0b`  |
| 2900   | Layout 5 | `38512f334c0b`  |
| 2891   | Layout 5 | `38512f334c0b`  |
| 2882   | Layout 5 | `38512f334c0b`  |
| 2872   | Layout 5 | `38512f334c0b`  |
| 2863   | Layout 5 | `38512f334c0b`  |
| 2855   | Layout 5 | `38512f334c0b`  |
| 2849   | Layout 5 | `38512f334c0b`  |
| 2844   | Layout 5 | `38512f334c0b`  |
| 2834   | Layout 5 | `38512f334c0b`  |
| 2825   | Layout 5 | `38512f334c0b`  |
| 2819   | Layout 5 | `38512f334c0b`  |
| 2811   | Layout 5 | `38512f334c0b`  |
| 2803   | Layout 5 | `38512f334c0b`  |
| 2794   | Layout 5 | `38512f334c0b`  |
| 2783   | Layout 5 | `38512f334c0b`  |
| 2774   | Layout 5 | `38512f334c0b`  |
| 2765   | Layout 5 | `38512f334c0b`  |
| 2756   | Layout 5 | `38512f334c0b`  |
| 2750   | Layout 5 | `38512f334c0b`  |
| 2743   | Layout 5 | `38512f334c0b`  |
| 2736   | Layout 5 | `38512f334c0b`  |
| 2726   | Layout 5 | `38512f334c0b`  |
| 2717   | Layout 5 | `38512f334c0b`  |
| 2709   | Layout 4 | `38512f334c0b`  |
| 2703   | Layout 4 | `38512f334c0b`  |
| 2695   | Layout 4 | `38512f334c0b`  |
| 2684   | Layout 4 | `38512f334c0b`  |
| 2672   | Layout 4 | `38512f334c0b`  |
| 2665   | Layout 4 | `38512f334c0b`  |
| 2657   | Layout 4 | `38512f334c0b`  |
| 2649   | Layout 4 | `38512f334c0b`  |
| 2644   | Layout 4 | `38512f334c0b`  |
| 2637   | Layout 4 | `38512f334c0b`  |
| 2629   | Layout 4 | `38512f334c0b`  |
| 2619   | Layout 4 | `38512f334c0b`  |
| 2612   | Layout 4 | `38512f334c0b`  |
| 2606   | Layout 4 | `38512f334c0b`  |
| 2602   | Layout 4 | `38512f334c0b`  |
| 2601   | Layout 4 | `38512f334c0b`  |
| 2592   | Layout 4 | `38512f334c0b`  |
| 2583   | Layout 4 | `38512f334c0b`  |
| 2575   | Layout 4 | `38512f334c0b`  |
| 2567   | Layout 4 | `38512f334c0b`  |
| 2560   | Layout 4 | `38512f334c0b`  |
| 2553   | Layout 4 | `38512f334c0b`  |
| 2545   | Layout 4 | `38512f334c0b`  |
| 2538   | Layout 4 | `38512f334c0b`  |
| 2529   | Layout 4 | `38512f334c0b`  |
| 2519   | Layout 4 | `38512f334c0b`  |
| 2513   | Layout 4 | `38512f334c0b`  |
| 2510   | Layout 4 | `38512f334c0b`  |
| 2507   | Layout 4 | `38512f334c0b`  |
| 2503   | Layout 4 | `38512f334c0b`  |
| 2498   | Layout 4 | `38512f334c0b`  |
| 2492   | Layout 4 | `38512f334c0b`  |
| 2487   | Layout 4 | `38512f334c0b`  |
| 2480   | Layout 4 | `38512f334c0b`  |
| 2474   | Layout 4 | `38512f334c0b`  |
| 2468   | Layout 4 | `38512f334c0b`  |
| 2460   | Layout 4 | `38512f334c0b`  |
| 2453   | Layout 4 | `38512f334c0b`  |
| 2444   | Layout 4 | `38512f334c0b`  |
| 2438   | Layout 4 | `38512f334c0b`  |
| 2434   | Layout 4 | `38512f334c0b`  |
| 2429   | Layout 4 | `38512f334c0b`  |
| 2421   | Layout 4 | `38512f334c0b`  |
| 2414   | Layout 4 | `38512f334c0b`  |
| 2407   | Layout 4 | `38512f334c0b`  |
| 2401   | Layout 4 | `38512f334c0b`  |
| 2397   | Layout 4 | `38512f334c0b`  |
| 2393   | Layout 4 | `38512f334c0b`  |
| 2384   | Layout 4 | `38512f334c0b`  |
| 2378   | Layout 4 | `38512f334c0b`  |
| 2372   | Layout 4 | `38512f334c0b`  |
| 2358   | Layout 4 | `38512f334c0b`  |
| 2352   | Layout 4 | `38512f334c0b`  |
| 2347   | Layout 4 | `38512f334c0b`  |
| 2343   | Layout 4 | `38512f334c0b`  |
| 2335   | Layout 4 | `38512f334c0b`  |
| 2327   | Layout 4 | `38512f334c0b`  |
| 2324   | Layout 4 | `38512f334c0b`  |
| 2319   | Layout 4 | `38512f334c0b`  |
| 2313   | Layout 4 | `38512f334c0b`  |
| 2308   | Layout 4 | `38512f334c0b`  |
| 2302   | Layout 4 | `38512f334c0b`  |
| 2295   | Layout 4 | `38512f334c0b`  |
| 2290   | Layout 4 | `38512f334c0b`  |
| 2284   | Layout 4 | `38512f334c0b`  |
| 2276   | Layout 4 | `38512f334c0b`  |
| 2269   | Layout 4 | `38512f334c0b`  |
| 2259   | Layout 4 | `38512f334c0b`  |
| 2250   | Layout 4 | `38512f334c0b`  |
| 2243   | Layout 4 | `38512f334c0b`  |
| 2235   | Layout 4 | `38512f334c0b`  |
| 2229   | Layout 4 | `38512f334c0b`  |
| 2224   | Layout 4 | `38512f334c0b`  |
| 2218   | Layout 4 | `38512f334c0b`  |
| 2215   | Layout 4 | `38512f334c0b`  |
| 2207   | Layout 4 | `38512f334c0b`  |
| 2203   | Layout 4 | `38512f334c0b`  |
| 2196   | Layout 4 | `38512f334c0b`  |
| 2192   | Layout 4 | `38512f334c0b`  |
| 2189   | Layout 4 | `38512f334c0b`  |
| 2183   | Layout 4 | `38512f334c0b`  |
| 2179   | Layout 4 | `38512f334c0b`  |
| 2171   | Layout 4 | `38512f334c0b`  |
| 2163   | Layout 4 | `38512f334c0b`  |
| 2156   | Layout 4 | `38512f334c0b`  |
| 2151   | Layout 4 | `38512f334c0b`  |
| 2147   | Layout 4 | `38512f334c0b`  |
| 2142   | Layout 4 | `38512f334c0b`  |
| 2138   | Layout 4 | `38512f334c0b`  |
| 2134   | Layout 4 | `38512f334c0b`  |
| 2130   | Layout 4 | `38512f334c0b`  |
| 2122   | Layout 4 | `38512f334c0b`  |
| 2107   | Layout 4 | `38512f334c0b`  |
| 2098   | Layout 4 | `38512f334c0b`  |
| 2089   | Layout 4 | `38512f334c0b`  |
| 2081   | Layout 4 | `38512f334c0b`  |
| 2073   | Layout 4 | `38512f334c0b`  |
| 2067   | Layout 4 | `38512f334c0b`  |
| 2063   | Layout 4 | `38512f334c0b`  |
| 2059   | Layout 4 | `38512f334c0b`  |
| 2052   | Layout 4 | `38512f334c0b`  |
| 2044   | Layout 4 | `38512f334c0b`  |
| 2039   | Layout 4 | `38512f334c0b`  |
| 2032   | Layout 4 | `38512f334c0b`  |
| 2025   | Layout 4 | `38512f334c0b`  |
| 2011   | Layout 4 | `38512f334c0b`  |
| 2005   | Layout 4 | `38512f334c0b`  |
| 2000   | Layout 4 | `38512f334c0b`  |
| 1996   | Layout 4 | `38512f334c0b`  |
| 1991   | Layout 4 | `38512f334c0b`  |
| 1985   | Layout 4 | `38512f334c0b`  |
| 1980   | Layout 4 | `38512f334c0b`  |
| 1969   | Layout 4 | `38512f334c0b`  |
| 1964   | Layout 4 | `38512f334c0b`  |
| 1958   | Layout 4 | `38512f334c0b`  |
| 1950   | Layout 4 | `38512f334c0b`  |
| 1945   | Layout 4 | `38512f334c0b`  |
| 1937   | Layout 4 | `38512f334c0b`  |
| 1933   | Layout 4 | `38512f334c0b`  |
| 1927   | Layout 4 | `38512f334c0b`  |
| 1921   | Layout 4 | `38512f334c0b`  |
| 1914   | Layout 4 | `38512f334c0b`  |
| 1908   | Layout 4 | `38512f334c0b`  |
| 1897   | Layout 4 | `38512f334c0b`  |
| 1892   | Layout 4 | `38512f334c0b`  |
| 1886   | Layout 4 | `38512f334c0b`  |
| 1881   | Layout 4 | `38512f334c0b`  |
| 1871   | Layout 4 | `38512f334c0b`  |
| 1866   | Layout 4 | `38512f334c0b`  |
| 1862   | Layout 4 | `38512f334c0b`  |
| 1854   | Layout 4 | `38512f334c0b`  |
| 1846   | Layout 4 | `38512f334c0b`  |
| 1838   | Layout 4 | `38512f334c0b`  |
| 1832   | Layout 4 | `38512f334c0b`  |
| 1826   | Layout 4 | `38512f334c0b`  |
| 1822   | Layout 4 | `38512f334c0b`  |
| 1818   | Layout 4 | `38512f334c0b`  |
| 1804   | Layout 4 | `38512f334c0b`  |
| 1794   | Layout 4 | `38512f334c0b`  |
| 1790   | Layout 4 | `38512f334c0b`  |
| 1784   | Layout 4 | `38512f334c0b`  |
| 1774   | Layout 4 | `38512f334c0b`  |
| 1771   | Layout 4 | `38512f334c0b`  |
| 1762   | Layout 4 | `38512f334c0b`  |
| 1759   | Layout 4 | `38512f334c0b`  |
| 1754   | Layout 4 | `38512f334c0b`  |
| 1749   | Layout 4 | `38512f334c0b`  |
| 1743   | Layout 4 | `38512f334c0b`  |
| 1737   | Layout 4 | `38512f334c0b`  |
| 1731   | Layout 4 | `38512f334c0b`  |
| 1725   | Layout 4 | `38512f334c0b`  |
| 1717   | Layout 4 | `38512f334c0b`  |
| 1710   | Layout 4 | `38512f334c0b`  |
| 1704   | Layout 4 | `38512f334c0b`  |
| 1698   | Layout 4 | `38512f334c0b`  |
| 1690   | Layout 4 | `38512f334c0b`  |
| 1685   | Layout 4 | `38512f334c0b`  |
| 1680   | Layout 4 | `38512f334c0b`  |
| 1674   | Layout 4 | `38512f334c0b`  |
| 1668   | Layout 4 | `38512f334c0b`  |
| 1659   | Layout 4 | `38512f334c0b`  |
| 1649   | Layout 4 | `38512f334c0b`  |
| 1642   | Layout 4 | `38512f334c0b`  |
| 1636   | Layout 4 | `38512f334c0b`  |
| 1628   | Layout 4 | `38512f334c0b`  |
| 1622   | Layout 4 | `38512f334c0b`  |
| 1614   | Layout 4 | `38512f334c0b`  |
| 1608   | Layout 4 | `38512f334c0b`  |
| 1602   | Layout 4 | `38512f334c0b`  |
| 1598   | Layout 4 | `38512f334c0b`  |
| 1594   | Layout 4 | `38512f334c0b`  |
| 1590   | Layout 4 | `38512f334c0b`  |
| 1587   | Layout 4 | `38512f334c0b`  |
| 1584   | Layout 4 | `38512f334c0b`  |
| 1579   | Layout 4 | `38512f334c0b`  |
| 1572   | Layout 4 | `38512f334c0b`  |
| 1565   | Layout 4 | `38512f334c0b`  |
| 1559   | Layout 4 | `38512f334c0b`  |
| 1554   | Layout 4 | `38512f334c0b`  |
| 1547   | Layout 4 | `38512f334c0b`  |
| 1537   | Layout 4 | `38512f334c0b`  |
| 1529   | Layout 4 | `38512f334c0b`  |
| 1524   | Layout 4 | `38512f334c0b`  |
| 1519   | Layout 4 | `38512f334c0b`  |
| 1509   | Layout 4 | `38512f334c0b`  |
| 1506   | Layout 4 | `38512f334c0b`  |
| 1504   | Layout 4 | `38512f334c0b`  |
| 1500   | Layout 4 | `38512f334c0b`  |
| 1493   | Layout 4 | `38512f334c0b`  |
| 1489   | Layout 4 | `38512f334c0b`  |
| 1485   | Layout 4 | `38512f334c0b`  |
| 1481   | Layout 4 | `38512f334c0b`  |
| 1474   | Layout 4 | `38512f334c0b`  |
| 1466   | Layout 4 | `38512f334c0b`  |
| 1462   | Layout 4 | `38512f334c0b`  |
| 1459   | Layout 4 | `38512f334c0b`  |
| 1453   | Layout 4 | `38512f334c0b`  |
| 1450   | Layout 4 | `38512f334c0b`  |
| 1445   | Layout 4 | `38512f334c0b`  |
| 1439   | Layout 4 | `38512f334c0b`  |
| 1433   | Layout 4 | `38512f334c0b`  |
| 1430   | Layout 4 | `38512f334c0b`  |
| 1426   | Layout 4 | `38512f334c0b`  |
| 1421   | Layout 4 | `38512f334c0b`  |
| 1417   | Layout 4 | `38512f334c0b`  |
| 1416   | Layout 4 | `38512f334c0b`  |
| 1409   | Layout 4 | `38512f334c0b`  |
| 1405   | Layout 4 | `38512f334c0b`  |
| 1401   | Layout 4 | `38512f334c0b`  |
| 1396   | Layout 4 | `38512f334c0b`  |
| 1391   | Layout 4 | `38512f334c0b`  |
| 1390   | Layout 4 | `38512f334c0b`  |
| 1386   | Layout 4 | `38512f334c0b`  |
| 1381   | Layout 4 | `38512f334c0b`  |
| 1379   | Layout 4 | `38512f334c0b`  |
| 1372   | Layout 4 | `38512f334c0b`  |
| 1366   | Layout 4 | `38512f334c0b`  |
| 1364   | Layout 4 | `38512f334c0b`  |
| 1363   | Layout 4 | `38512f334c0b`  |
| 1360   | Layout 4 | `38512f334c0b`  |
| 1358   | Layout 4 | `38512f334c0b`  |
| 1355   | Layout 4 | `38512f334c0b`  |
| 1351   | Layout 4 | `38512f334c0b`  |
| 1348   | Layout 4 | `38512f334c0b`  |
| 1346   | Layout 4 | `38512f334c0b`  |
| 1341   | Layout 4 | `38512f334c0b`  |
| 1340   | Layout 4 | `38512f334c0b`  |
| 1338   | Layout 4 | `38512f334c0b`  |
| 1335   | Layout 4 | `38512f334c0b`  |
| 1333   | Layout 4 | `38512f334c0b`  |
| 1329   | Layout 4 | `38512f334c0b`  |
| 1327   | Layout 4 | `38512f334c0b`  |
| 1324   | Layout 4 | `38512f334c0b`  |
| 1321   | Layout 4 | `38512f334c0b`  |
| 1319   | Layout 4 | `38512f334c0b`  |
| 1318   | Layout 4 | `38512f334c0b`  |
| 1316   | Layout 4 | `38512f334c0b`  |
| 1313   | Layout 4 | `38512f334c0b`  |
| 1311   | Layout 3 | `38512f334c0b`  |
| 1309   | Layout 3 | `38512f334c0b`  |
| 1304   | Layout 3 | `38512f334c0b`  |
| 1292   | Layout 2 | `38512f334c0b`  |
| 1286   | Layout 2 | `38512f334c0b`  |
| 1280   | Layout 2 | `38512f334c0b`  |
| 1276   | Layout 2 | `38512f334c0b`  |
| 1267   | Layout 2 | `38512f334c0b`  |
| 1261   | Layout 1 | `38512f334c0b`  |
| 1256   | Layout 1 | `38512f334c0b`  |
| 1250   | Layout 1 | `38512f334c0b`  |
| 1246   | Layout 1 | `38512f334c0b`  |
| 1239   | Layout 1 | `38512f334c0b`  |
| 1230   | No file  | `38512f334c0b`  |
| 1226   | No file  | `38512f334c0b`  |
| 1220   | No file  | `38512f334c0b`  |
| 1217   | No file  | `38512f334c0b`  |
| 1211   | No file  | `38512f334c0b`  |
| 1210   | No file  | `38512f334c0b`  |
| 1208   | No file  | `38512f334c0b`  |
| 1203   | No file  | `38512f334c0b`  |
| 1197   | No file  | `38512f334c0b`  |
| 1194   | No file  | `38512f334c0b`  |
| 1192   | No file  | `38512f334c0b`  |
| 1187   | No file  | `38512f334c0b`  |
| 1183   | No file  | `38512f334c0b`  |
| 1177   | No file  | `38512f334c0b`  |
| 1173   | No file  | `38512f334c0b`  |
| 1167   | No file  | `38512f334c0b`  |
| 1164   | No file  | `38512f334c0b`  |
| 1156   | No file  | `38512f334c0b`  |
| 1149   | No file  | `38512f334c0b`  |
| 1144   | No file  | `38512f334c0b`  |
| 1137   | No file  | `38512f334c0b`  |
| 1132   | No file  | `38512f334c0b`  |
| 1127   | No file  | `38512f334c0b`  |
| 1122   | No file  | `38512f334c0b`  |
| 1118   | No file  | `38512f334c0b`  |
| 1114   | No file  | `38512f334c0b`  |
| 1109   | No file  | `38512f334c0b`  |
| 1102   | No file  | `38512f334c0b`  |
| 1096   | No file  | `38512f334c0b`  |
| 1088   | No file  | `38512f334c0b`  |
| 1081   | No file  | `38512f334c0b`  |
| 1076   | No file  | `38512f334c0b`  |
| 1069   | No file  | `38512f334c0b`  |
| 1064   | No file  | `38512f334c0b`  |
| 1058   | No file  | `38512f334c0b`  |
| 1051   | No file  | `38512f334c0b`  |
| 1044   | No file  | `38512f334c0b`  |
| 1036   | No file  | `38512f334c0b`  |
| 1026   | No file  | `38512f334c0b`  |
| 1016   | No file  | `38512f334c0b`  |
| 1009   | No file  | `38512f334c0b`  |
| 1005   | No file  | `38512f334c0b`  |
| 1000   | No file  | `38512f334c0b`  |
| 998    | No file  | `38512f334c0b`  |
| 990    | No file  | `38512f334c0b`  |
| 979    | No file  | `38512f334c0b`  |
| 972    | No file  | `38512f334c0b`  |
| 963    | No file  | `38512f334c0b`  |
| 955    | No file  | `38512f334c0b`  |
| 946    | No file  | `38512f334c0b`  |
| 938    | No file  | `38512f334c0b`  |
| 927    | No file  | `38512f334c0b`  |
| 911    | No file  | `38512f334c0b`  |
| 904    | No file  | `38512f334c0b`  |
| 899    | No file  | `38512f334c0b`  |
| 894    | No file  | `38512f334c0b`  |
| 885    | No file  | `38512f334c0b`  |
| 879    | No file  | `38512f334c0b`  |
| 872    | No file  | `38512f334c0b`  |
| 864    | No file  | `38512f334c0b`  |
| 855    | No file  | `38512f334c0b`  |
| 853    | No file  | `38512f334c0b`  |
| 845    | No file  | `38512f334c0b`  |
| 837    | No file  | `38512f334c0b`  |
| 829    | No file  | `38512f334c0b`  |
| 822    | No file  | `38512f334c0b`  |
| 814    | No file  | `38512f334c0b`  |
| 805    | No file  | `38512f334c0b`  |
| 794    | No file  | `38512f334c0b`  |
| 787    | No file  | `38512f334c0b`  |
| 780    | No file  | `38512f334c0b`  |
| 771    | No file  | `38512f334c0b`  |
| 760    | No file  | `38512f334c0b`  |
| 748    | No file  | `38512f334c0b`  |
| 741    | No file  | `38512f334c0b`  |
| 736    | No file  | `38512f334c0b`  |
| 731    | No file  | `38512f334c0b`  |
| 723    | No file  | `38512f334c0b`  |
| 711    | No file  | `38512f334c0b`  |
| 707    | No file  | `38512f334c0b`  |
| 697    | No file  | `38512f334c0b`  |
| 689    | No file  | `38512f334c0b`  |
| 683    | No file  | `38512f334c0b`  |
| 678    | No file  | `38512f334c0b`  |
| 670    | No file  | `38512f334c0b`  |
| 661    | No file  | `38512f334c0b`  |
| 656    | No file  | `38512f334c0b`  |
| 652    | No file  | `38512f334c0b`  |
| 643    | No file  | `38512f334c0b`  |
| 637    | No file  | `38512f334c0b`  |
| 630    | No file  | `38512f334c0b`  |
| 627    | No file  | `38512f334c0b`  |
| 621    | No file  | `38512f334c0b`  |
| 617    | No file  | `38512f334c0b`  |
| 615    | No file  | `38512f334c0b`  |
| 606    | No file  | `38512f334c0b`  |
| 599    | No file  | `38512f334c0b`  |
| 592    | No file  | `38512f334c0b`  |
| 586    | No file  | `38512f334c0b`  |
| 577    | No file  | `38512f334c0b`  |
| 569    | No file  | `38512f334c0b`  |
| 561    | No file  | `38512f334c0b`  |
| 554    | No file  | `38512f334c0b`  |
| 542    | No file  | `38512f334c0b`  |
| 532    | No file  | `38512f334c0b`  |
| 531    | No file  | `38512f334c0b`  |
| 526    | No file  | `38512f334c0b`  |
| 521    | No file  | `38512f334c0b`  |
| 517    | No file  | `38512f334c0b`  |
| 510    | No file  | `38512f334c0b`  |
| 508    | No file  | `38512f334c0b`  |
| 504    | No file  | `38512f334c0b`  |
| 497    | No file  | `38512f334c0b`  |
| 491    | No file  | `38512f334c0b`  |
| 485    | No file  | `38512f334c0b`  |
| 478    | No file  | `38512f334c0b`  |
| 472    | No file  | `38512f334c0b`  |
| 466    | No file  | `38512f334c0b`  |
| 457    | No file  | `38512f334c0b`  |
| 452    | No file  | `38512f334c0b`  |
| 449    | No file  | `38512f334c0b`  |
| 435    | No file  | `38512f334c0b`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 5

### File Layout

| Offset              | Type         | Field                 | Notes                                                               |
| ------------------- | ------------ | --------------------- | ------------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic                 | ASCII `PABR`                                                        |
| `+0x04`             | u32          | food_consume          | `100000` on clients 1784 and 3482                                   |
| `+0x08`             | u32          | explore_cool_time     | `1200` on clients 1784 and 3482                                     |
| `+0x0C`             | f32          | ship_management_range | `15000` on client 1784, `20000` on client 3482                      |
| `+0x10`             | f32          | barter_range          | `5000` on clients 1784 and 3482                                     |
| `+0x14`             | u16          | reset_cool_time       | `4` on client 1784, `2` on client 3482                              |
| `+0x16`             | u32          | max_exchange_count    | `1000000` on clients 1784 and 3482                                  |
| `+0x1A`             | u32          | over_max_count        | `1000000` on clients 1784 and 3482                                  |
| `+0x1E`             | u32          | max_reset_count       | `100` on clients 1784 and 3482                                      |
| `+0x22`             | u16          | barter_reset_time     | `6` on client 3482                                                  |
| `+0x24`             | u32          | discount_rate         | `100000` on clients 1784 and 3482                                   |
| `+0x28`             | u32          | add_reset_count       | `50` on clients 1784 and 3482                                       |
| `+0x2C`             | u32          | reset_need_count      | `30` on clients 1784 and 3482                                       |
| `+0x30`             | u32          | time_discount         | `10000` on clients 1784 and 3482                                    |
| `+0x34`             | u32          | time_discount_limit   | `50000` on clients 1784 and 3482                                    |
| `+0x38`             | i64          | sub_employee_exp      | `20` on clients 1784 and 3482                                       |
| `+0x40`             | i64          | sub_trade_exp         | `499` on clients 1784 and 3482                                      |
| `+0x48`             | u32          | kamasylve_discount    | `500000` on every client that has it                                 |
| `+0x4C`             | String Table | string_table          | See String Table                                                    |
| `string_table+0x00` | u32          | table_start           | Offset of the string table; `0x4C`                                  |
| `string_table+0x04` | u32          | zero                  | Always `0`                                                          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 4

No `barter_reset_time`.

### File Layout

| Offset              | Type         | Field                 | Notes                              |
| ------------------- | ------------ | --------------------- | ---------------------------------- |
| `+0x00`             | char[4]      | magic                 | ASCII `PABR`                       |
| `+0x04`             | u32          | food_consume          |                                    |
| `+0x08`             | u32          | explore_cool_time     |                                    |
| `+0x0C`             | f32          | ship_management_range |                                    |
| `+0x10`             | f32          | barter_range          |                                    |
| `+0x14`             | u16          | reset_cool_time       |                                    |
| `+0x16`             | u32          | max_exchange_count    |                                    |
| `+0x1A`             | u32          | over_max_count        |                                    |
| `+0x1E`             | u32          | max_reset_count       |                                    |
| `+0x22`             | u32          | discount_rate         |                                    |
| `+0x26`             | u32          | add_reset_count       |                                    |
| `+0x2A`             | u32          | reset_need_count      |                                    |
| `+0x2E`             | u32          | time_discount         |                                    |
| `+0x32`             | u32          | time_discount_limit   |                                    |
| `+0x36`             | i64          | sub_employee_exp      |                                    |
| `+0x3E`             | i64          | sub_trade_exp         |                                    |
| `+0x46`             | u32          | kamasylve_discount    |                                   |
| `+0x4A`             | String Table | string_table          | See String Table                   |
| `string_table+0x00` | u32          | table_start           | Offset of the string table; `0x4A` |
| `string_table+0x04` | u32          | zero                  | Always `0`                         |

## Layout 3

No `kamasylve_discount`.

### File Layout

| Offset              | Type         | Field                 | Notes                              |
| ------------------- | ------------ | --------------------- | ---------------------------------- |
| `+0x00`             | char[4]      | magic                 | ASCII `PABR`                       |
| `+0x04`             | u32          | food_consume          |                                    |
| `+0x08`             | u32          | explore_cool_time     |                                    |
| `+0x0C`             | f32          | ship_management_range |                                    |
| `+0x10`             | f32          | barter_range          |                                    |
| `+0x14`             | u16          | reset_cool_time       |                                    |
| `+0x16`             | u32          | max_exchange_count    |                                    |
| `+0x1A`             | u32          | over_max_count        |                                    |
| `+0x1E`             | u32          | max_reset_count       | `3` on client 1309                 |
| `+0x22`             | u32          | discount_rate         |                                    |
| `+0x26`             | u32          | add_reset_count       | `1` on client 1309                 |
| `+0x2A`             | u32          | reset_need_count      | `1` on client 1309                 |
| `+0x2E`             | u32          | time_discount         |                                    |
| `+0x32`             | u32          | time_discount_limit   |                                    |
| `+0x36`             | i64          | sub_employee_exp      |                                    |
| `+0x3E`             | i64          | sub_trade_exp         |                                    |
| `+0x46`             | String Table | string_table          | See String Table                   |
| `string_table+0x00` | u32          | table_start           | Offset of the string table; `0x46` |
| `string_table+0x04` | u32          | zero                  | Always `0`                         |

## Layout 2

The values end after `add_reset_count`.

### File Layout

| Offset              | Type         | Field                 | Notes                              |
| ------------------- | ------------ | --------------------- | ---------------------------------- |
| `+0x00`             | char[4]      | magic                 | ASCII `PABR`                       |
| `+0x04`             | u32          | food_consume          |                                    |
| `+0x08`             | u32          | explore_cool_time     |                                    |
| `+0x0C`             | f32          | ship_management_range |                                    |
| `+0x10`             | f32          | barter_range          |                                    |
| `+0x14`             | u16          | reset_cool_time       |                                    |
| `+0x16`             | u32          | max_exchange_count    |                                    |
| `+0x1A`             | u32          | over_max_count        |                                    |
| `+0x1E`             | u32          | max_reset_count       |                                    |
| `+0x22`             | u32          | discount_rate         |                                    |
| `+0x26`             | u32          | add_reset_count       |                                    |
| `+0x2A`             | String Table | string_table          | See String Table                   |
| `string_table+0x00` | u32          | table_start           | Offset of the string table; `0x2A` |
| `string_table+0x04` | u32          | zero                  | Always `0`                         |

## Layout 1

The values end after `over_max_count`. Client 1239 is the first client
with the file (client 1230 has none).

The two u32 after `reset_cool_time` are `max_exchange_count` and
`over_max_count`. Layout 2 appends `max_reset_count`, `discount_rate` and
`add_reset_count` after them, the same step at the end of the values as
Layouts 3 and 4 take, and the server loader in Field Names stores
`MaxExchangeCount` and `OverMaxCount` in that order before
`MaxResetCount`. The client Lua agrees: the client 1256 barter Lua shows
`ToClient_barterMaxExchangeCountForTime()` minus
`ToClient_barterCurrentExchangeCountForTime()` as the remaining count
(`LUA_TRADEITEM_REMAIN_COUNT`) and has no reset or discount getter.
`ToClient_getMaxChangeSeedCountForDay`, `ToClient_discountPointByBarterLevel`
and `ToClient_needExchangeCount` first appear in the client 1267 Lua,
where the same remainder becomes a ticket count
(`LUA_TRADEITEM_TICKET_COUNT`) and `max_exchange_count` rises from `100`
to `1000000`.

### File Layout

| Offset              | Type         | Field                 | Notes                              |
| ------------------- | ------------ | --------------------- | ---------------------------------- |
| `+0x00`             | char[4]      | magic                 | ASCII `PABR`                       |
| `+0x04`             | u32          | food_consume          |                                    |
| `+0x08`             | u32          | explore_cool_time     |                                    |
| `+0x0C`             | f32          | ship_management_range |                                    |
| `+0x10`             | f32          | barter_range          | `8000` on clients 1239 to 1261     |
| `+0x14`             | u16          | reset_cool_time       |                                    |
| `+0x16`             | u32          | max_exchange_count    | `100` on clients 1239 to 1261      |
| `+0x1A`             | u32          | over_max_count        |                                    |
| `+0x1E`             | String Table | string_table          | See String Table                   |
| `string_table+0x00` | u32          | table_start           | Offset of the string table; `0x1E` |
| `string_table+0x04` | u32          | zero                  | Always `0`                         |

## Field Names

The `IslandExplore_Option` sheet of the version 1784 server datasheets has 24
columns and one row. The client 1784 file holds 16 values, all of them sheet
values, in close to sheet order: `FoodConsume` (`100000`), `ExploreCoolTime`
(`1200`), `ShipManagementRange` (`15000`), `BarterRange` (`5000`),
`ResetCoolTime` (`4`), `MaxExchangeCount` and `OverMaxCount` (both `1000000`),
`MaxResetCount` (`100`), `DiscountRate` (`100000`), `AddResetCount` (`50`),
`ResetNeedCount` (`30`), `TimeDiscount` (`10000`), `TimeDiscountLimit`
(`50000`), `SubEmployeeExp` (`20`), `SubTradeExp` (`499`) and
`KamasylveDiscount` (`500000`). `BarterResetTime` is `6` in that sheet and
absent from the client 1784 file; Layout 5 adds a u16 `6` at `+0x22`, the only
sheet column with that value.

Three pairs share one value, so the sheet's column order decides: `FoodConsume`
and `DiscountRate` (`100000`), `MaxExchangeCount` and `OverMaxCount`
(`1000000`), and `BarterRange` and `SpecialBarterInvokationCost` (`5000`), where
the f32 type, the same as `ShipManagementRange`, picks the range. The decompiled
version 1784 server code holds the sheet's column names as UTF-16 strings in
this order: `FoodConsume`, `ExploreCoolTime`, `ShipManagementRange`,
`VoyageExploreCoolTime`, `SpecialBarterInvokationCost`, `BarterRange`,
`MaxExchangeCount`, `ResetCoolTime`, `MaxResetCount`, `OverMaxCount`,
`AddResetCount`, `BarterResetTime`, `TimeDiscount`, `ResetNeedCount`,
`SubTradeExp`, `TimeDiscountLimit`, then `KamasylveDiscount`, `SubEmployeeExp`,
`OceanPenaltyMin`, `OceanPenaltyRate` and `OceanPenaltyMax`.

The sheet's `VoyageExploreCoolTime` (`300`), `ResetBarter` (`45504`),
`SpecialBarterInvokationCost`, `ShipMoveEmployeeExp` (`1`) and the three
`OceanPenalty` columns (`1`, `1`, `500000`) are not in the file.

That server's `IslandExplore_Option` loader stores the columns into a
struct with this member order: `FoodConsume`, `ExploreCoolTime`,
`VoyageExploreCoolTime`, `ShipManagementRange`, `BarterRange`,
`SpecialBarterInvokationCost`, `ResetCoolTime` (i16), `MaxExchangeCount`,
`OverMaxCount`, `MaxResetCount`, `BarterResetTime` (u16), `DiscountRate`,
`AddResetCount`, `ResetNeedCount`, `TimeDiscount`, `TimeDiscountLimit`,
`SubEmployeeExp` and `SubTradeExp` (both i64), `KamasylveDiscount`,
`OceanPenaltyRate`, then `OceanPenaltyMin` and `OceanPenaltyMax` (both
i8). It reads `ExploreCoolTime` before `FoodConsume` and `SubTradeExp`
before `SubEmployeeExp`; the file follows the member order. The struct
has no `ResetBarter` or `ShipMoveEmployeeExp` member. Without
`VoyageExploreCoolTime`, `SpecialBarterInvokationCost` and the three
`OceanPenalty` members this is the field order of Layout 5, and those widths
fill its 72 value bytes (`+0x04` to `+0x4C`).

The game code of client 1784 has the same order and settles the widths:
`ResetCoolTime` is a u16, `SubEmployeeExp` and `SubTradeExp` are i64, and the
last value written is `KamasylveDiscount`. `OceanPenaltyRate`, the other
column with `500000`, is never written to the file. The upper halves of the
three wide fields are `0` on every client that has them.

## Notes

- Clients 1239 to 1261 hold Layout 1 (42 bytes), client 1286 Layout 2
  (54 bytes), client 1309 Layout 3 (82 bytes), clients 1316 to 2703
  Layout 4 (86 bytes) and clients 2736 to 3482 Layout 5 (88 bytes).
  Between them `barter_range` drops from `8000` to `5000` (client 1267),
  `reset_cool_time` from `4` to `2` (client 2487) and
  `ship_management_range` rises from `15000` to `20000` (client 3283).
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/greatsea_tables.py`: one
  row with every named field. It reads every layout, trying first the one
  whose Versions range holds the client.

## In-Game Checks

### discount_rate as the Value Pack Parley Discount

Needs item: an active Value Pack

`discount_rate` is `100000` (10% through `CppDefine.e1Percent`) and sits
next to `add_reset_count` `50`, the Value Pack's "Required Parley for Barter
-10%" and "Barter Refresh Points +50". The barter search window reads it
through `ToClient_discountPointByPremiumPackage()`
([`panel_window_barterinfosearch_2_luac.md`](../lua/panel_window_barterinfosearch_2_luac.md)).

1. Activate a Value Pack and leave the First Mate off the ship.
2. Open the barter window and hover the parley cost of a barter.
3. Read the discount lines of the cost tooltip.

A Value Pack line at 10% next to the barter level line confirms
`discount_rate` as the premium package discount. No such line, or a value
other than 10%, means the getter reads another source.
