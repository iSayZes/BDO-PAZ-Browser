# `rosewarrevivepositionstaticstatus.bss` Format

## Purpose

Where Rose War players revive: two counted groups after the PABR magic.
The first holds the team revive points by `respawn_position_type`, the
second the sanctum revive points by fierce battle key. Each point is a list
of x, y, z positions and an f32. On client 3474 the file has 6 team points
(types `1` to `3` near Grána, `4` to `6` near O'draxxia) and 14 sanctum
points, one for each linked sanctum.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                    | Bytes | Records                                     | Row bytes |
| ------ | -------------- | --------------------------------------- | ----- | ------------------------------------------- | --------- |
| 2      | 3561 and later | `rosewarrevivepositionstaticstatus.bss` | 702   | 6 Team Point, 14 Sanctum Point, 38 Position | 12        |
| 1      | 2545 to 3537   | `rosewarrevivepositionstaticstatus.bss` | 674   | 38 Position, 6 Team Point, 14 Sanctum Point | 12        |

| Layout | File                                    | Known         | Unknown      |
| ------ | --------------------------------------- | ------------- | ------------ |
| 2      | `rosewarrevivepositionstaticstatus.bss` | 622 B (88.6%) | 80 B (11.4%) |
| 1      | `rosewarrevivepositionstaticstatus.bss` | 594 B (88.1%) | 80 B (11.9%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `7a02d353aaeb`  |
| 3561   | Layout 2 | `7a02d353aaeb`  |
| 3537   | Layout 1 | `7a02d353aaeb`  |
| 3483   | Layout 1 | `7a02d353aaeb`  |
| 3482   | Layout 1 | `7a02d353aaeb`  |
| 3474   | Layout 1 | `7a02d353aaeb`  |
| 3473   | Layout 1 | `7a02d353aaeb`  |
| 3464   | Layout 1 | `7a02d353aaeb`  |
| 3458   | Layout 1 | `7a02d353aaeb`  |
| 3454   | Layout 1 | `7a02d353aaeb`  |
| 3444   | Layout 1 | `7a02d353aaeb`  |
| 3435   | Layout 1 | `7a02d353aaeb`  |
| 3426   | Layout 1 | `7a02d353aaeb`  |
| 3418   | Layout 1 | `7a02d353aaeb`  |
| 3412   | Layout 1 | `7a02d353aaeb`  |
| 3402   | Layout 1 | `7a02d353aaeb`  |
| 3396   | Layout 1 | `7a02d353aaeb`  |
| 3387   | Layout 1 | `7a02d353aaeb`  |
| 3381   | Layout 1 | `7a02d353aaeb`  |
| 3373   | Layout 1 | `7a02d353aaeb`  |
| 3364   | Layout 1 | `7a02d353aaeb`  |
| 3356   | Layout 1 | `7a02d353aaeb`  |
| 3349   | Layout 1 | `7a02d353aaeb`  |
| 3342   | Layout 1 | `7a02d353aaeb`  |
| 3335   | Layout 1 | `7a02d353aaeb`  |
| 3326   | Layout 1 | `7a02d353aaeb`  |
| 3321   | Layout 1 | `7a02d353aaeb`  |
| 3314   | Layout 1 | `7a02d353aaeb`  |
| 3303   | Layout 1 | `7a02d353aaeb`  |
| 3302   | Layout 1 | `7a02d353aaeb`  |
| 3293   | Layout 1 | `7a02d353aaeb`  |
| 3283   | Layout 1 | `7a02d353aaeb`  |
| 3275   | Layout 1 | `7a02d353aaeb`  |
| 3267   | Layout 1 | `7a02d353aaeb`  |
| 3258   | Layout 1 | `7a02d353aaeb`  |
| 3251   | Layout 1 | `7a02d353aaeb`  |
| 3242   | Layout 1 | `7a02d353aaeb`  |
| 3235   | Layout 1 | `7a02d353aaeb`  |
| 3229   | Layout 1 | `7a02d353aaeb`  |
| 3212   | Layout 1 | `7a02d353aaeb`  |
| 3203   | Layout 1 | `7a02d353aaeb`  |
| 3193   | Layout 1 | `7a02d353aaeb`  |
| 3186   | Layout 1 | `7a02d353aaeb`  |
| 3177   | Layout 1 | `7a02d353aaeb`  |
| 3169   | Layout 1 | `7a02d353aaeb`  |
| 3158   | Layout 1 | `7a02d353aaeb`  |
| 3151   | Layout 1 | `7a02d353aaeb`  |
| 3144   | Layout 1 | `7a02d353aaeb`  |
| 3133   | Layout 1 | `7a02d353aaeb`  |
| 3125   | Layout 1 | `7a02d353aaeb`  |
| 3118   | Layout 1 | `7a02d353aaeb`  |
| 3111   | Layout 1 | `7a02d353aaeb`  |
| 3103   | Layout 1 | `7a02d353aaeb`  |
| 3095   | Layout 1 | `7a02d353aaeb`  |
| 3086   | Layout 1 | `7a02d353aaeb`  |
| 3072   | Layout 1 | `7a02d353aaeb`  |
| 3062   | Layout 1 | `7a02d353aaeb`  |
| 3052   | Layout 1 | `7a02d353aaeb`  |
| 3045   | Layout 1 | `7a02d353aaeb`  |
| 3037   | Layout 1 | `7a02d353aaeb`  |
| 3030   | Layout 1 | `7a02d353aaeb`  |
| 3021   | Layout 1 | `7a02d353aaeb`  |
| 3012   | Layout 1 | `7a02d353aaeb`  |
| 3002   | Layout 1 | `7a02d353aaeb`  |
| 2995   | Layout 1 | `7a02d353aaeb`  |
| 2987   | Layout 1 | `7a02d353aaeb`  |
| 2978   | Layout 1 | `7a02d353aaeb`  |
| 2970   | Layout 1 | `7a02d353aaeb`  |
| 2959   | Layout 1 | `7a02d353aaeb`  |
| 2951   | Layout 1 | `7a02d353aaeb`  |
| 2942   | Layout 1 | `7a02d353aaeb`  |
| 2935   | Layout 1 | `7a02d353aaeb`  |
| 2932   | Layout 1 | `7a02d353aaeb`  |
| 2923   | Layout 1 | `7a02d353aaeb`  |
| 2919   | Layout 1 | `7a02d353aaeb`  |
| 2907   | Layout 1 | `7a02d353aaeb`  |
| 2900   | Layout 1 | `7a02d353aaeb`  |
| 2891   | Layout 1 | `7a02d353aaeb`  |
| 2882   | Layout 1 | `7a02d353aaeb`  |
| 2872   | Layout 1 | `7a02d353aaeb`  |
| 2863   | Layout 1 | `7a02d353aaeb`  |
| 2855   | Layout 1 | `7a02d353aaeb`  |
| 2849   | Layout 1 | `7a02d353aaeb`  |
| 2844   | Layout 1 | `7a02d353aaeb`  |
| 2834   | Layout 1 | `7a02d353aaeb`  |
| 2825   | Layout 1 | `7a02d353aaeb`  |
| 2819   | Layout 1 | `7a02d353aaeb`  |
| 2811   | Layout 1 | `7a02d353aaeb`  |
| 2803   | Layout 1 | `7a02d353aaeb`  |
| 2794   | Layout 1 | `7a02d353aaeb`  |
| 2783   | Layout 1 | `7a02d353aaeb`  |
| 2774   | Layout 1 | `7a02d353aaeb`  |
| 2765   | Layout 1 | `7a02d353aaeb`  |
| 2756   | Layout 1 | `7a02d353aaeb`  |
| 2750   | Layout 1 | `7a02d353aaeb`  |
| 2743   | Layout 1 | `7a02d353aaeb`  |
| 2736   | Layout 1 | `7a02d353aaeb`  |
| 2726   | Layout 1 | `7a02d353aaeb`  |
| 2717   | Layout 1 | `7a02d353aaeb`  |
| 2709   | Layout 1 | `7a02d353aaeb`  |
| 2703   | Layout 1 | `7a02d353aaeb`  |
| 2695   | Layout 1 | `7a02d353aaeb`  |
| 2684   | Layout 1 | `7a02d353aaeb`  |
| 2672   | Layout 1 | `7a02d353aaeb`  |
| 2665   | Layout 1 | `7a02d353aaeb`  |
| 2657   | Layout 1 | `7a02d353aaeb`  |
| 2649   | Layout 1 | `7a02d353aaeb`  |
| 2644   | Layout 1 | `7a02d353aaeb`  |
| 2637   | Layout 1 | `7a02d353aaeb`  |
| 2629   | Layout 1 | `7a02d353aaeb`  |
| 2619   | Layout 1 | `7a02d353aaeb`  |
| 2612   | Layout 1 | `7a02d353aaeb`  |
| 2606   | Layout 1 | `7a02d353aaeb`  |
| 2602   | Layout 1 | `7a02d353aaeb`  |
| 2601   | Layout 1 | `7a02d353aaeb`  |
| 2592   | Layout 1 | `7a02d353aaeb`  |
| 2583   | Layout 1 | `7a02d353aaeb`  |
| 2575   | Layout 1 | `7a02d353aaeb`  |
| 2567   | Layout 1 | `7a02d353aaeb`  |
| 2560   | Layout 1 | `7a02d353aaeb`  |
| 2553   | Layout 1 | `7a02d353aaeb`  |
| 2545   | Layout 1 | `7a02d353aaeb`  |
| 2538   | No file  | `7a02d353aaeb`  |
| 2529   | No file  | `7a02d353aaeb`  |
| 2519   | No file  | `7a02d353aaeb`  |
| 2513   | No file  | `7a02d353aaeb`  |
| 2510   | No file  | `7a02d353aaeb`  |
| 2507   | No file  | `7a02d353aaeb`  |
| 2503   | No file  | `7a02d353aaeb`  |
| 2498   | No file  | `7a02d353aaeb`  |
| 2492   | No file  | `7a02d353aaeb`  |
| 2487   | No file  | `7a02d353aaeb`  |
| 2480   | No file  | `7a02d353aaeb`  |
| 2474   | No file  | `7a02d353aaeb`  |
| 2468   | No file  | `7a02d353aaeb`  |
| 2460   | No file  | `7a02d353aaeb`  |
| 2453   | No file  | `7a02d353aaeb`  |
| 2444   | No file  | `7a02d353aaeb`  |
| 2438   | No file  | `7a02d353aaeb`  |
| 2434   | No file  | `7a02d353aaeb`  |
| 2429   | No file  | `7a02d353aaeb`  |
| 2421   | No file  | `7a02d353aaeb`  |
| 2414   | No file  | `7a02d353aaeb`  |
| 2407   | No file  | `7a02d353aaeb`  |
| 2401   | No file  | `7a02d353aaeb`  |
| 2397   | No file  | `7a02d353aaeb`  |
| 2393   | No file  | `7a02d353aaeb`  |
| 2384   | No file  | `7a02d353aaeb`  |
| 2378   | No file  | `7a02d353aaeb`  |
| 2372   | No file  | `7a02d353aaeb`  |
| 2358   | No file  | `7a02d353aaeb`  |
| 2352   | No file  | `7a02d353aaeb`  |
| 2347   | No file  | `7a02d353aaeb`  |
| 2343   | No file  | `7a02d353aaeb`  |
| 2335   | No file  | `7a02d353aaeb`  |
| 2327   | No file  | `7a02d353aaeb`  |
| 2324   | No file  | `7a02d353aaeb`  |
| 2319   | No file  | `7a02d353aaeb`  |
| 2313   | No file  | `7a02d353aaeb`  |
| 2308   | No file  | `7a02d353aaeb`  |
| 2302   | No file  | `7a02d353aaeb`  |
| 2295   | No file  | `7a02d353aaeb`  |
| 2290   | No file  | `7a02d353aaeb`  |
| 2284   | No file  | `7a02d353aaeb`  |
| 2276   | No file  | `7a02d353aaeb`  |
| 2269   | No file  | `7a02d353aaeb`  |
| 2259   | No file  | `7a02d353aaeb`  |
| 2250   | No file  | `7a02d353aaeb`  |
| 2243   | No file  | `7a02d353aaeb`  |
| 2235   | No file  | `7a02d353aaeb`  |
| 2229   | No file  | `7a02d353aaeb`  |
| 2224   | No file  | `7a02d353aaeb`  |
| 2218   | No file  | `7a02d353aaeb`  |
| 2215   | No file  | `7a02d353aaeb`  |
| 2207   | No file  | `7a02d353aaeb`  |
| 2203   | No file  | `7a02d353aaeb`  |
| 2196   | No file  | `7a02d353aaeb`  |
| 2192   | No file  | `7a02d353aaeb`  |
| 2189   | No file  | `7a02d353aaeb`  |
| 2183   | No file  | `7a02d353aaeb`  |
| 2179   | No file  | `7a02d353aaeb`  |
| 2171   | No file  | `7a02d353aaeb`  |
| 2163   | No file  | `7a02d353aaeb`  |
| 2156   | No file  | `7a02d353aaeb`  |
| 2151   | No file  | `7a02d353aaeb`  |
| 2147   | No file  | `7a02d353aaeb`  |
| 2142   | No file  | `7a02d353aaeb`  |
| 2138   | No file  | `7a02d353aaeb`  |
| 2134   | No file  | `7a02d353aaeb`  |
| 2130   | No file  | `7a02d353aaeb`  |
| 2122   | No file  | `7a02d353aaeb`  |
| 2107   | No file  | `7a02d353aaeb`  |
| 2098   | No file  | `7a02d353aaeb`  |
| 2089   | No file  | `7a02d353aaeb`  |
| 2081   | No file  | `7a02d353aaeb`  |
| 2073   | No file  | `7a02d353aaeb`  |
| 2067   | No file  | `7a02d353aaeb`  |
| 2063   | No file  | `7a02d353aaeb`  |
| 2059   | No file  | `7a02d353aaeb`  |
| 2052   | No file  | `7a02d353aaeb`  |
| 2044   | No file  | `7a02d353aaeb`  |
| 2039   | No file  | `7a02d353aaeb`  |
| 2032   | No file  | `7a02d353aaeb`  |
| 2025   | No file  | `7a02d353aaeb`  |
| 2011   | No file  | `7a02d353aaeb`  |
| 2005   | No file  | `7a02d353aaeb`  |
| 2000   | No file  | `7a02d353aaeb`  |
| 1996   | No file  | `7a02d353aaeb`  |
| 1991   | No file  | `7a02d353aaeb`  |
| 1985   | No file  | `7a02d353aaeb`  |
| 1980   | No file  | `7a02d353aaeb`  |
| 1969   | No file  | `7a02d353aaeb`  |
| 1964   | No file  | `7a02d353aaeb`  |
| 1958   | No file  | `7a02d353aaeb`  |
| 1950   | No file  | `7a02d353aaeb`  |
| 1945   | No file  | `7a02d353aaeb`  |
| 1937   | No file  | `7a02d353aaeb`  |
| 1933   | No file  | `7a02d353aaeb`  |
| 1927   | No file  | `7a02d353aaeb`  |
| 1921   | No file  | `7a02d353aaeb`  |
| 1914   | No file  | `7a02d353aaeb`  |
| 1908   | No file  | `7a02d353aaeb`  |
| 1897   | No file  | `7a02d353aaeb`  |
| 1892   | No file  | `7a02d353aaeb`  |
| 1886   | No file  | `7a02d353aaeb`  |
| 1881   | No file  | `7a02d353aaeb`  |
| 1871   | No file  | `7a02d353aaeb`  |
| 1866   | No file  | `7a02d353aaeb`  |
| 1862   | No file  | `7a02d353aaeb`  |
| 1854   | No file  | `7a02d353aaeb`  |
| 1846   | No file  | `7a02d353aaeb`  |
| 1838   | No file  | `7a02d353aaeb`  |
| 1832   | No file  | `7a02d353aaeb`  |
| 1826   | No file  | `7a02d353aaeb`  |
| 1822   | No file  | `7a02d353aaeb`  |
| 1818   | No file  | `7a02d353aaeb`  |
| 1804   | No file  | `7a02d353aaeb`  |
| 1794   | No file  | `7a02d353aaeb`  |
| 1790   | No file  | `7a02d353aaeb`  |
| 1784   | No file  | `7a02d353aaeb`  |
| 1774   | No file  | `7a02d353aaeb`  |
| 1771   | No file  | `7a02d353aaeb`  |
| 1762   | No file  | `7a02d353aaeb`  |
| 1759   | No file  | `7a02d353aaeb`  |
| 1754   | No file  | `7a02d353aaeb`  |
| 1749   | No file  | `7a02d353aaeb`  |
| 1743   | No file  | `7a02d353aaeb`  |
| 1737   | No file  | `7a02d353aaeb`  |
| 1731   | No file  | `7a02d353aaeb`  |
| 1725   | No file  | `7a02d353aaeb`  |
| 1717   | No file  | `7a02d353aaeb`  |
| 1710   | No file  | `7a02d353aaeb`  |
| 1704   | No file  | `7a02d353aaeb`  |
| 1698   | No file  | `7a02d353aaeb`  |
| 1690   | No file  | `7a02d353aaeb`  |
| 1685   | No file  | `7a02d353aaeb`  |
| 1680   | No file  | `7a02d353aaeb`  |
| 1674   | No file  | `7a02d353aaeb`  |
| 1668   | No file  | `7a02d353aaeb`  |
| 1659   | No file  | `7a02d353aaeb`  |
| 1649   | No file  | `7a02d353aaeb`  |
| 1642   | No file  | `7a02d353aaeb`  |
| 1636   | No file  | `7a02d353aaeb`  |
| 1628   | No file  | `7a02d353aaeb`  |
| 1622   | No file  | `7a02d353aaeb`  |
| 1614   | No file  | `7a02d353aaeb`  |
| 1608   | No file  | `7a02d353aaeb`  |
| 1602   | No file  | `7a02d353aaeb`  |
| 1598   | No file  | `7a02d353aaeb`  |
| 1594   | No file  | `7a02d353aaeb`  |
| 1590   | No file  | `7a02d353aaeb`  |
| 1587   | No file  | `7a02d353aaeb`  |
| 1584   | No file  | `7a02d353aaeb`  |
| 1579   | No file  | `7a02d353aaeb`  |
| 1572   | No file  | `7a02d353aaeb`  |
| 1565   | No file  | `7a02d353aaeb`  |
| 1559   | No file  | `7a02d353aaeb`  |
| 1554   | No file  | `7a02d353aaeb`  |
| 1547   | No file  | `7a02d353aaeb`  |
| 1537   | No file  | `7a02d353aaeb`  |
| 1529   | No file  | `7a02d353aaeb`  |
| 1524   | No file  | `7a02d353aaeb`  |
| 1519   | No file  | `7a02d353aaeb`  |
| 1509   | No file  | `7a02d353aaeb`  |
| 1506   | No file  | `7a02d353aaeb`  |
| 1504   | No file  | `7a02d353aaeb`  |
| 1500   | No file  | `7a02d353aaeb`  |
| 1493   | No file  | `7a02d353aaeb`  |
| 1489   | No file  | `7a02d353aaeb`  |
| 1485   | No file  | `7a02d353aaeb`  |
| 1481   | No file  | `7a02d353aaeb`  |
| 1474   | No file  | `7a02d353aaeb`  |
| 1466   | No file  | `7a02d353aaeb`  |
| 1462   | No file  | `7a02d353aaeb`  |
| 1459   | No file  | `7a02d353aaeb`  |
| 1453   | No file  | `7a02d353aaeb`  |
| 1450   | No file  | `7a02d353aaeb`  |
| 1445   | No file  | `7a02d353aaeb`  |
| 1439   | No file  | `7a02d353aaeb`  |
| 1433   | No file  | `7a02d353aaeb`  |
| 1430   | No file  | `7a02d353aaeb`  |
| 1426   | No file  | `7a02d353aaeb`  |
| 1421   | No file  | `7a02d353aaeb`  |
| 1417   | No file  | `7a02d353aaeb`  |
| 1416   | No file  | `7a02d353aaeb`  |
| 1409   | No file  | `7a02d353aaeb`  |
| 1405   | No file  | `7a02d353aaeb`  |
| 1401   | No file  | `7a02d353aaeb`  |
| 1396   | No file  | `7a02d353aaeb`  |
| 1391   | No file  | `7a02d353aaeb`  |
| 1390   | No file  | `7a02d353aaeb`  |
| 1386   | No file  | `7a02d353aaeb`  |
| 1381   | No file  | `7a02d353aaeb`  |
| 1379   | No file  | `7a02d353aaeb`  |
| 1372   | No file  | `7a02d353aaeb`  |
| 1366   | No file  | `7a02d353aaeb`  |
| 1364   | No file  | `7a02d353aaeb`  |
| 1363   | No file  | `7a02d353aaeb`  |
| 1360   | No file  | `7a02d353aaeb`  |
| 1358   | No file  | `7a02d353aaeb`  |
| 1355   | No file  | `7a02d353aaeb`  |
| 1351   | No file  | `7a02d353aaeb`  |
| 1348   | No file  | `7a02d353aaeb`  |
| 1346   | No file  | `7a02d353aaeb`  |
| 1341   | No file  | `7a02d353aaeb`  |
| 1340   | No file  | `7a02d353aaeb`  |
| 1338   | No file  | `7a02d353aaeb`  |
| 1335   | No file  | `7a02d353aaeb`  |
| 1333   | No file  | `7a02d353aaeb`  |
| 1329   | No file  | `7a02d353aaeb`  |
| 1327   | No file  | `7a02d353aaeb`  |
| 1324   | No file  | `7a02d353aaeb`  |
| 1321   | No file  | `7a02d353aaeb`  |
| 1319   | No file  | `7a02d353aaeb`  |
| 1318   | No file  | `7a02d353aaeb`  |
| 1316   | No file  | `7a02d353aaeb`  |
| 1313   | No file  | `7a02d353aaeb`  |
| 1311   | No file  | `7a02d353aaeb`  |
| 1309   | No file  | `7a02d353aaeb`  |
| 1304   | No file  | `7a02d353aaeb`  |
| 1292   | No file  | `7a02d353aaeb`  |
| 1286   | No file  | `7a02d353aaeb`  |
| 1280   | No file  | `7a02d353aaeb`  |
| 1276   | No file  | `7a02d353aaeb`  |
| 1267   | No file  | `7a02d353aaeb`  |
| 1261   | No file  | `7a02d353aaeb`  |
| 1256   | No file  | `7a02d353aaeb`  |
| 1250   | No file  | `7a02d353aaeb`  |
| 1246   | No file  | `7a02d353aaeb`  |
| 1239   | No file  | `7a02d353aaeb`  |
| 1230   | No file  | `7a02d353aaeb`  |
| 1226   | No file  | `7a02d353aaeb`  |
| 1220   | No file  | `7a02d353aaeb`  |
| 1217   | No file  | `7a02d353aaeb`  |
| 1211   | No file  | `7a02d353aaeb`  |
| 1210   | No file  | `7a02d353aaeb`  |
| 1208   | No file  | `7a02d353aaeb`  |
| 1203   | No file  | `7a02d353aaeb`  |
| 1197   | No file  | `7a02d353aaeb`  |
| 1194   | No file  | `7a02d353aaeb`  |
| 1192   | No file  | `7a02d353aaeb`  |
| 1187   | No file  | `7a02d353aaeb`  |
| 1183   | No file  | `7a02d353aaeb`  |
| 1177   | No file  | `7a02d353aaeb`  |
| 1173   | No file  | `7a02d353aaeb`  |
| 1167   | No file  | `7a02d353aaeb`  |
| 1164   | No file  | `7a02d353aaeb`  |
| 1156   | No file  | `7a02d353aaeb`  |
| 1149   | No file  | `7a02d353aaeb`  |
| 1144   | No file  | `7a02d353aaeb`  |
| 1137   | No file  | `7a02d353aaeb`  |
| 1132   | No file  | `7a02d353aaeb`  |
| 1127   | No file  | `7a02d353aaeb`  |
| 1122   | No file  | `7a02d353aaeb`  |
| 1118   | No file  | `7a02d353aaeb`  |
| 1114   | No file  | `7a02d353aaeb`  |
| 1109   | No file  | `7a02d353aaeb`  |
| 1102   | No file  | `7a02d353aaeb`  |
| 1096   | No file  | `7a02d353aaeb`  |
| 1088   | No file  | `7a02d353aaeb`  |
| 1081   | No file  | `7a02d353aaeb`  |
| 1076   | No file  | `7a02d353aaeb`  |
| 1069   | No file  | `7a02d353aaeb`  |
| 1064   | No file  | `7a02d353aaeb`  |
| 1058   | No file  | `7a02d353aaeb`  |
| 1051   | No file  | `7a02d353aaeb`  |
| 1044   | No file  | `7a02d353aaeb`  |
| 1036   | No file  | `7a02d353aaeb`  |
| 1026   | No file  | `7a02d353aaeb`  |
| 1016   | No file  | `7a02d353aaeb`  |
| 1009   | No file  | `7a02d353aaeb`  |
| 1005   | No file  | `7a02d353aaeb`  |
| 1000   | No file  | `7a02d353aaeb`  |
| 998    | No file  | `7a02d353aaeb`  |
| 990    | No file  | `7a02d353aaeb`  |
| 979    | No file  | `7a02d353aaeb`  |
| 972    | No file  | `7a02d353aaeb`  |
| 963    | No file  | `7a02d353aaeb`  |
| 955    | No file  | `7a02d353aaeb`  |
| 946    | No file  | `7a02d353aaeb`  |
| 938    | No file  | `7a02d353aaeb`  |
| 927    | No file  | `7a02d353aaeb`  |
| 911    | No file  | `7a02d353aaeb`  |
| 904    | No file  | `7a02d353aaeb`  |
| 899    | No file  | `7a02d353aaeb`  |
| 894    | No file  | `7a02d353aaeb`  |
| 885    | No file  | `7a02d353aaeb`  |
| 879    | No file  | `7a02d353aaeb`  |
| 872    | No file  | `7a02d353aaeb`  |
| 864    | No file  | `7a02d353aaeb`  |
| 855    | No file  | `7a02d353aaeb`  |
| 853    | No file  | `7a02d353aaeb`  |
| 845    | No file  | `7a02d353aaeb`  |
| 837    | No file  | `7a02d353aaeb`  |
| 829    | No file  | `7a02d353aaeb`  |
| 822    | No file  | `7a02d353aaeb`  |
| 814    | No file  | `7a02d353aaeb`  |
| 805    | No file  | `7a02d353aaeb`  |
| 794    | No file  | `7a02d353aaeb`  |
| 787    | No file  | `7a02d353aaeb`  |
| 780    | No file  | `7a02d353aaeb`  |
| 771    | No file  | `7a02d353aaeb`  |
| 760    | No file  | `7a02d353aaeb`  |
| 748    | No file  | `7a02d353aaeb`  |
| 741    | No file  | `7a02d353aaeb`  |
| 736    | No file  | `7a02d353aaeb`  |
| 731    | No file  | `7a02d353aaeb`  |
| 723    | No file  | `7a02d353aaeb`  |
| 711    | No file  | `7a02d353aaeb`  |
| 707    | No file  | `7a02d353aaeb`  |
| 697    | No file  | `7a02d353aaeb`  |
| 689    | No file  | `7a02d353aaeb`  |
| 683    | No file  | `7a02d353aaeb`  |
| 678    | No file  | `7a02d353aaeb`  |
| 670    | No file  | `7a02d353aaeb`  |
| 661    | No file  | `7a02d353aaeb`  |
| 656    | No file  | `7a02d353aaeb`  |
| 652    | No file  | `7a02d353aaeb`  |
| 643    | No file  | `7a02d353aaeb`  |
| 637    | No file  | `7a02d353aaeb`  |
| 630    | No file  | `7a02d353aaeb`  |
| 627    | No file  | `7a02d353aaeb`  |
| 621    | No file  | `7a02d353aaeb`  |
| 617    | No file  | `7a02d353aaeb`  |
| 615    | No file  | `7a02d353aaeb`  |
| 606    | No file  | `7a02d353aaeb`  |
| 599    | No file  | `7a02d353aaeb`  |
| 592    | No file  | `7a02d353aaeb`  |
| 586    | No file  | `7a02d353aaeb`  |
| 577    | No file  | `7a02d353aaeb`  |
| 569    | No file  | `7a02d353aaeb`  |
| 561    | No file  | `7a02d353aaeb`  |
| 554    | No file  | `7a02d353aaeb`  |
| 542    | No file  | `7a02d353aaeb`  |
| 532    | No file  | `7a02d353aaeb`  |
| 531    | No file  | `7a02d353aaeb`  |
| 526    | No file  | `7a02d353aaeb`  |
| 521    | No file  | `7a02d353aaeb`  |
| 517    | No file  | `7a02d353aaeb`  |
| 510    | No file  | `7a02d353aaeb`  |
| 508    | No file  | `7a02d353aaeb`  |
| 504    | No file  | `7a02d353aaeb`  |
| 497    | No file  | `7a02d353aaeb`  |
| 491    | No file  | `7a02d353aaeb`  |
| 485    | No file  | `7a02d353aaeb`  |
| 478    | No file  | `7a02d353aaeb`  |
| 472    | No file  | `7a02d353aaeb`  |
| 466    | No file  | `7a02d353aaeb`  |
| 457    | No file  | `7a02d353aaeb`  |
| 452    | No file  | `7a02d353aaeb`  |
| 449    | No file  | `7a02d353aaeb`  |
| 435    | No file  | `7a02d353aaeb`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the sanctum key `fierce_battle_key` to a u32.

### File Layout

| Offset               | Type                          | Field              | Notes                                         |
| -------------------- | ----------------------------- | ------------------ | --------------------------------------------- |
| `+0x00`              | char[4]                       | magic              | ASCII `PABR`                                  |
| `+0x04`              | u32                           | team_point_count   | Number of team points                         |
| `+0x08`              | Team Point[team_point_count]  | team_points        | See Team Point                                |
| `team_points+0x00`   | u32                           | sanctum_point_count| Number of sanctum points                      |
| `team_points+0x04`   | Sanctum Point[sanctum_point_count] | sanctum_points | See Sanctum Point                             |
| `sanctum_points+0x00`| String Table                  | string_table       | See String Table                              |
| `string_table+0x00`  | u32                           | table_start        | Offset of the string table, where `sanctum_points` ends |
| `string_table+0x04`  | u32                           | zero               | Always `0`                                    |

### Team Point (variable: 9 bytes + positions)

| Offset            | Type                     | Field                 | Notes                                                       |
| ----------------- | ------------------------ | --------------------- | ----------------------------------------------------------- |
| `+0x00`           | u8                       | respawn_position_type | `1` to `6` on client 3474; see Revive Point Types           |
| `+0x01`           | u32                      | position_count        | Number of positions, `1` or `3`                             |
| `+0x05`           | Position[position_count] | positions             | See Position                                                |
| `positions+0x00`  | f32                      | unknown_positions_00  | `500` on every team point                                   |

### Sanctum Point (variable: 12 bytes + positions)

| Offset            | Type                     | Field                 | Notes                                                       |
| ----------------- | ------------------------ | --------------------- | ----------------------------------------------------------- |
| `+0x00`           | u32                      | fierce_battle_key     | Sanctum key of the monster table                            |
| `+0x04`           | u32                      | position_count        | Number of positions, `2` on client 3474                     |
| `+0x08`           | Position[position_count] | positions             | See Position                                                |
| `positions+0x00`  | f32                      | unknown_positions_00  | `500`, `400` on sanctums `12` and `14` (client 3474)        |

### Position (12 bytes)

| Offset  | Type | Field | Notes                         |
| ------- | ---- | ----- | ----------------------------- |
| `+0x00` | f32  | x     | World x                       |
| `+0x04` | f32  | y     | Height                        |
| `+0x08` | f32  | z     | World z                       |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`fierce_battle_key` is a u16.

### Sanctum Point (variable: 10 bytes + positions)

| Offset            | Type                     | Field                 | Notes                                                       |
| ----------------- | ------------------------ | --------------------- | ----------------------------------------------------------- |
| `+0x00`           | u16                      | fierce_battle_key | |
| `+0x02`           | u32                      | position_count | |
| `+0x06`           | Position[position_count] | positions | |
| `positions+0x00`  | f32                      | unknown_positions_00 | |

## Revive Point Types

The client Lua names seven `__eRoseWarRespawnPositionType_*` values without
their numbers: `Kamasylvia_Plaza`, `Kamasylvia_InsideCastleGate`,
`Kamasylvia_OuterCastleGate`, the same three for `Odyllita`, and
`FierceBattle`. The six team points split by place (client 3474):

| `respawn_position_type` | Positions | Area (x, z)                         |
| ----------------------- | --------- | ----------------------------------- |
| `1`, `2`                | 1 each    | Near Grána (x about -550,000)       |
| `3`                     | 3         | Near Grána                          |
| `4`, `5`                | 1 each    | Near O'draxxia (x about -295,000)   |
| `6`                     | 3         | Near O'draxxia                      |

Which of plaza, inner gate and outer gate each of `1` to `3` is stays open.

## Field Names

The Rose War is newer than client 1784, so no sheet of the version 1784 server
datasheets covers it. `respawn_position_type` follows the Lua enum, whose six
team names match the six team points and whose `FierceBattle` value matches the
second group; the Lua error `eErrNoSelectRoseWarRevivePositionType` names the
revive position type. `fierce_battle_key` matches the keys of
[`rosewarfiercebattlemonsterstaticstatus.bss`](rosewarfiercebattlemonsterstaticstatus_bss.md):
on client 3474 the sanctum points are `1` to `7` and `11` to `17`, the sanctums
[`rosewarfiercebattlenodestaticstatus.bss`](rosewarfiercebattlenodestaticstatus_bss.md)
links. The positions read as BDO world coordinates (y is the height, `-5,288` to
`7,074`).

## Notes

- Client 3002 has the same 6 team points and 20 sanctum points, one per
  sanctum `1` to `20` (866 bytes), matching its three-lane sanctum graph.
  The file is not in the archives of client 1784.
- The handler (`_bss/rosewarrevivepositionstaticstatus/`) shows one row per
  point: the type or the sanctum key, then its positions rounded to whole
  units, in file order.

## Open Questions

### The f32 After the Positions

`unknown_positions_00` is `500` on every team point and on 12 of the 14
sanctum points, `400` on sanctums `12` and `14` (client 3474). A spread
radius around the positions fits the values, but no Lua reads it.
