# `horsemap.bss` Format

## Purpose

The speed zones of the horse race course: per colour of the course map
`ui_texture/minimap/area/horseracecoursemap.bmp` the share of the horse's
speed that applies where the map has that colour. The decompiled version 1784
server code names the row `HorseRaceMapStaticStatus` and logs it as
`RGB(%#,%#,%#) _horseSpeedApplyRate(%#)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File           | Bytes | Records | Row bytes |
| ------ | -------------- | -------------- | ----- | ------- | --------- |
| 1      | 1489 and later | `horsemap.bss` | 80    | 5 Row   | 12        |

| Layout | File           | Known         | Unknown    |
| ------ | -------------- | ------------- | ---------- |
| 1      | `horsemap.bss` | 80 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `1dffcbb7daab`  |
| 3561   | Layout 1 | `1dffcbb7daab`  |
| 3537   | Layout 1 | `1dffcbb7daab`  |
| 3483   | Layout 1 | `1dffcbb7daab`  |
| 3482   | Layout 1 | `1dffcbb7daab`  |
| 3474   | Layout 1 | `1dffcbb7daab`  |
| 3473   | Layout 1 | `1dffcbb7daab`  |
| 3464   | Layout 1 | `1dffcbb7daab`  |
| 3458   | Layout 1 | `1dffcbb7daab`  |
| 3454   | Layout 1 | `1dffcbb7daab`  |
| 3444   | Layout 1 | `1dffcbb7daab`  |
| 3435   | Layout 1 | `1dffcbb7daab`  |
| 3426   | Layout 1 | `1dffcbb7daab`  |
| 3418   | Layout 1 | `1dffcbb7daab`  |
| 3412   | Layout 1 | `1dffcbb7daab`  |
| 3402   | Layout 1 | `1dffcbb7daab`  |
| 3396   | Layout 1 | `1dffcbb7daab`  |
| 3387   | Layout 1 | `1dffcbb7daab`  |
| 3381   | Layout 1 | `1dffcbb7daab`  |
| 3373   | Layout 1 | `1dffcbb7daab`  |
| 3364   | Layout 1 | `1dffcbb7daab`  |
| 3356   | Layout 1 | `1dffcbb7daab`  |
| 3349   | Layout 1 | `1dffcbb7daab`  |
| 3342   | Layout 1 | `1dffcbb7daab`  |
| 3335   | Layout 1 | `1dffcbb7daab`  |
| 3326   | Layout 1 | `1dffcbb7daab`  |
| 3321   | Layout 1 | `1dffcbb7daab`  |
| 3314   | Layout 1 | `1dffcbb7daab`  |
| 3303   | Layout 1 | `1dffcbb7daab`  |
| 3302   | Layout 1 | `1dffcbb7daab`  |
| 3293   | Layout 1 | `1dffcbb7daab`  |
| 3283   | Layout 1 | `1dffcbb7daab`  |
| 3275   | Layout 1 | `1dffcbb7daab`  |
| 3267   | Layout 1 | `1dffcbb7daab`  |
| 3258   | Layout 1 | `1dffcbb7daab`  |
| 3251   | Layout 1 | `1dffcbb7daab`  |
| 3242   | Layout 1 | `1dffcbb7daab`  |
| 3235   | Layout 1 | `1dffcbb7daab`  |
| 3229   | Layout 1 | `1dffcbb7daab`  |
| 3212   | Layout 1 | `1dffcbb7daab`  |
| 3203   | Layout 1 | `1dffcbb7daab`  |
| 3193   | Layout 1 | `1dffcbb7daab`  |
| 3186   | Layout 1 | `1dffcbb7daab`  |
| 3177   | Layout 1 | `1dffcbb7daab`  |
| 3169   | Layout 1 | `1dffcbb7daab`  |
| 3158   | Layout 1 | `1dffcbb7daab`  |
| 3151   | Layout 1 | `1dffcbb7daab`  |
| 3144   | Layout 1 | `1dffcbb7daab`  |
| 3133   | Layout 1 | `1dffcbb7daab`  |
| 3125   | Layout 1 | `1dffcbb7daab`  |
| 3118   | Layout 1 | `1dffcbb7daab`  |
| 3111   | Layout 1 | `1dffcbb7daab`  |
| 3103   | Layout 1 | `1dffcbb7daab`  |
| 3095   | Layout 1 | `1dffcbb7daab`  |
| 3086   | Layout 1 | `1dffcbb7daab`  |
| 3072   | Layout 1 | `1dffcbb7daab`  |
| 3062   | Layout 1 | `1dffcbb7daab`  |
| 3052   | Layout 1 | `1dffcbb7daab`  |
| 3045   | Layout 1 | `1dffcbb7daab`  |
| 3037   | Layout 1 | `1dffcbb7daab`  |
| 3030   | Layout 1 | `1dffcbb7daab`  |
| 3021   | Layout 1 | `1dffcbb7daab`  |
| 3012   | Layout 1 | `1dffcbb7daab`  |
| 3002   | Layout 1 | `1dffcbb7daab`  |
| 2995   | Layout 1 | `1dffcbb7daab`  |
| 2987   | Layout 1 | `1dffcbb7daab`  |
| 2978   | Layout 1 | `1dffcbb7daab`  |
| 2970   | Layout 1 | `1dffcbb7daab`  |
| 2959   | Layout 1 | `1dffcbb7daab`  |
| 2951   | Layout 1 | `1dffcbb7daab`  |
| 2942   | Layout 1 | `1dffcbb7daab`  |
| 2935   | Layout 1 | `1dffcbb7daab`  |
| 2932   | Layout 1 | `1dffcbb7daab`  |
| 2923   | Layout 1 | `1dffcbb7daab`  |
| 2919   | Layout 1 | `1dffcbb7daab`  |
| 2907   | Layout 1 | `1dffcbb7daab`  |
| 2900   | Layout 1 | `1dffcbb7daab`  |
| 2891   | Layout 1 | `1dffcbb7daab`  |
| 2882   | Layout 1 | `1dffcbb7daab`  |
| 2872   | Layout 1 | `1dffcbb7daab`  |
| 2863   | Layout 1 | `1dffcbb7daab`  |
| 2855   | Layout 1 | `1dffcbb7daab`  |
| 2849   | Layout 1 | `1dffcbb7daab`  |
| 2844   | Layout 1 | `1dffcbb7daab`  |
| 2834   | Layout 1 | `1dffcbb7daab`  |
| 2825   | Layout 1 | `1dffcbb7daab`  |
| 2819   | Layout 1 | `1dffcbb7daab`  |
| 2811   | Layout 1 | `1dffcbb7daab`  |
| 2803   | Layout 1 | `1dffcbb7daab`  |
| 2794   | Layout 1 | `1dffcbb7daab`  |
| 2783   | Layout 1 | `1dffcbb7daab`  |
| 2774   | Layout 1 | `1dffcbb7daab`  |
| 2765   | Layout 1 | `1dffcbb7daab`  |
| 2756   | Layout 1 | `1dffcbb7daab`  |
| 2750   | Layout 1 | `1dffcbb7daab`  |
| 2743   | Layout 1 | `1dffcbb7daab`  |
| 2736   | Layout 1 | `1dffcbb7daab`  |
| 2726   | Layout 1 | `1dffcbb7daab`  |
| 2717   | Layout 1 | `1dffcbb7daab`  |
| 2709   | Layout 1 | `1dffcbb7daab`  |
| 2703   | Layout 1 | `1dffcbb7daab`  |
| 2695   | Layout 1 | `1dffcbb7daab`  |
| 2684   | Layout 1 | `1dffcbb7daab`  |
| 2672   | Layout 1 | `1dffcbb7daab`  |
| 2665   | Layout 1 | `1dffcbb7daab`  |
| 2657   | Layout 1 | `1dffcbb7daab`  |
| 2649   | Layout 1 | `1dffcbb7daab`  |
| 2644   | Layout 1 | `1dffcbb7daab`  |
| 2637   | Layout 1 | `1dffcbb7daab`  |
| 2629   | Layout 1 | `1dffcbb7daab`  |
| 2619   | Layout 1 | `1dffcbb7daab`  |
| 2612   | Layout 1 | `1dffcbb7daab`  |
| 2606   | Layout 1 | `1dffcbb7daab`  |
| 2602   | Layout 1 | `1dffcbb7daab`  |
| 2601   | Layout 1 | `1dffcbb7daab`  |
| 2592   | Layout 1 | `1dffcbb7daab`  |
| 2583   | Layout 1 | `1dffcbb7daab`  |
| 2575   | Layout 1 | `1dffcbb7daab`  |
| 2567   | Layout 1 | `1dffcbb7daab`  |
| 2560   | Layout 1 | `1dffcbb7daab`  |
| 2553   | Layout 1 | `1dffcbb7daab`  |
| 2545   | Layout 1 | `1dffcbb7daab`  |
| 2538   | Layout 1 | `1dffcbb7daab`  |
| 2529   | Layout 1 | `1dffcbb7daab`  |
| 2519   | Layout 1 | `1dffcbb7daab`  |
| 2513   | Layout 1 | `1dffcbb7daab`  |
| 2510   | Layout 1 | `1dffcbb7daab`  |
| 2507   | Layout 1 | `1dffcbb7daab`  |
| 2503   | Layout 1 | `1dffcbb7daab`  |
| 2498   | Layout 1 | `1dffcbb7daab`  |
| 2492   | Layout 1 | `1dffcbb7daab`  |
| 2487   | Layout 1 | `1dffcbb7daab`  |
| 2480   | Layout 1 | `1dffcbb7daab`  |
| 2474   | Layout 1 | `1dffcbb7daab`  |
| 2468   | Layout 1 | `1dffcbb7daab`  |
| 2460   | Layout 1 | `1dffcbb7daab`  |
| 2453   | Layout 1 | `1dffcbb7daab`  |
| 2444   | Layout 1 | `1dffcbb7daab`  |
| 2438   | Layout 1 | `1dffcbb7daab`  |
| 2434   | Layout 1 | `1dffcbb7daab`  |
| 2429   | Layout 1 | `1dffcbb7daab`  |
| 2421   | Layout 1 | `1dffcbb7daab`  |
| 2414   | Layout 1 | `1dffcbb7daab`  |
| 2407   | Layout 1 | `1dffcbb7daab`  |
| 2401   | Layout 1 | `1dffcbb7daab`  |
| 2397   | Layout 1 | `1dffcbb7daab`  |
| 2393   | Layout 1 | `1dffcbb7daab`  |
| 2384   | Layout 1 | `1dffcbb7daab`  |
| 2378   | Layout 1 | `1dffcbb7daab`  |
| 2372   | Layout 1 | `1dffcbb7daab`  |
| 2358   | Layout 1 | `1dffcbb7daab`  |
| 2352   | Layout 1 | `1dffcbb7daab`  |
| 2347   | Layout 1 | `1dffcbb7daab`  |
| 2343   | Layout 1 | `1dffcbb7daab`  |
| 2335   | Layout 1 | `1dffcbb7daab`  |
| 2327   | Layout 1 | `1dffcbb7daab`  |
| 2324   | Layout 1 | `1dffcbb7daab`  |
| 2319   | Layout 1 | `1dffcbb7daab`  |
| 2313   | Layout 1 | `1dffcbb7daab`  |
| 2308   | Layout 1 | `1dffcbb7daab`  |
| 2302   | Layout 1 | `1dffcbb7daab`  |
| 2295   | Layout 1 | `1dffcbb7daab`  |
| 2290   | Layout 1 | `1dffcbb7daab`  |
| 2284   | Layout 1 | `1dffcbb7daab`  |
| 2276   | Layout 1 | `1dffcbb7daab`  |
| 2269   | Layout 1 | `1dffcbb7daab`  |
| 2259   | Layout 1 | `1dffcbb7daab`  |
| 2250   | Layout 1 | `1dffcbb7daab`  |
| 2243   | Layout 1 | `1dffcbb7daab`  |
| 2235   | Layout 1 | `1dffcbb7daab`  |
| 2229   | Layout 1 | `1dffcbb7daab`  |
| 2224   | Layout 1 | `1dffcbb7daab`  |
| 2218   | Layout 1 | `1dffcbb7daab`  |
| 2215   | Layout 1 | `1dffcbb7daab`  |
| 2207   | Layout 1 | `1dffcbb7daab`  |
| 2203   | Layout 1 | `1dffcbb7daab`  |
| 2196   | Layout 1 | `1dffcbb7daab`  |
| 2192   | Layout 1 | `1dffcbb7daab`  |
| 2189   | Layout 1 | `1dffcbb7daab`  |
| 2183   | Layout 1 | `1dffcbb7daab`  |
| 2179   | Layout 1 | `1dffcbb7daab`  |
| 2171   | Layout 1 | `1dffcbb7daab`  |
| 2163   | Layout 1 | `1dffcbb7daab`  |
| 2156   | Layout 1 | `1dffcbb7daab`  |
| 2151   | Layout 1 | `1dffcbb7daab`  |
| 2147   | Layout 1 | `1dffcbb7daab`  |
| 2142   | Layout 1 | `1dffcbb7daab`  |
| 2138   | Layout 1 | `1dffcbb7daab`  |
| 2134   | Layout 1 | `1dffcbb7daab`  |
| 2130   | Layout 1 | `1dffcbb7daab`  |
| 2122   | Layout 1 | `1dffcbb7daab`  |
| 2107   | Layout 1 | `1dffcbb7daab`  |
| 2098   | Layout 1 | `1dffcbb7daab`  |
| 2089   | Layout 1 | `1dffcbb7daab`  |
| 2081   | Layout 1 | `1dffcbb7daab`  |
| 2073   | Layout 1 | `1dffcbb7daab`  |
| 2067   | Layout 1 | `1dffcbb7daab`  |
| 2063   | Layout 1 | `1dffcbb7daab`  |
| 2059   | Layout 1 | `1dffcbb7daab`  |
| 2052   | Layout 1 | `1dffcbb7daab`  |
| 2044   | Layout 1 | `1dffcbb7daab`  |
| 2039   | Layout 1 | `1dffcbb7daab`  |
| 2032   | Layout 1 | `1dffcbb7daab`  |
| 2025   | Layout 1 | `1dffcbb7daab`  |
| 2011   | Layout 1 | `1dffcbb7daab`  |
| 2005   | Layout 1 | `1dffcbb7daab`  |
| 2000   | Layout 1 | `1dffcbb7daab`  |
| 1996   | Layout 1 | `1dffcbb7daab`  |
| 1991   | Layout 1 | `1dffcbb7daab`  |
| 1985   | Layout 1 | `1dffcbb7daab`  |
| 1980   | Layout 1 | `1dffcbb7daab`  |
| 1969   | Layout 1 | `1dffcbb7daab`  |
| 1964   | Layout 1 | `1dffcbb7daab`  |
| 1958   | Layout 1 | `1dffcbb7daab`  |
| 1950   | Layout 1 | `1dffcbb7daab`  |
| 1945   | Layout 1 | `1dffcbb7daab`  |
| 1937   | Layout 1 | `1dffcbb7daab`  |
| 1933   | Layout 1 | `1dffcbb7daab`  |
| 1927   | Layout 1 | `1dffcbb7daab`  |
| 1921   | Layout 1 | `1dffcbb7daab`  |
| 1914   | Layout 1 | `1dffcbb7daab`  |
| 1908   | Layout 1 | `1dffcbb7daab`  |
| 1897   | Layout 1 | `1dffcbb7daab`  |
| 1892   | Layout 1 | `1dffcbb7daab`  |
| 1886   | Layout 1 | `1dffcbb7daab`  |
| 1881   | Layout 1 | `1dffcbb7daab`  |
| 1871   | Layout 1 | `1dffcbb7daab`  |
| 1866   | Layout 1 | `1dffcbb7daab`  |
| 1862   | Layout 1 | `1dffcbb7daab`  |
| 1854   | Layout 1 | `1dffcbb7daab`  |
| 1846   | Layout 1 | `1dffcbb7daab`  |
| 1838   | Layout 1 | `1dffcbb7daab`  |
| 1832   | Layout 1 | `1dffcbb7daab`  |
| 1826   | Layout 1 | `1dffcbb7daab`  |
| 1822   | Layout 1 | `1dffcbb7daab`  |
| 1818   | Layout 1 | `1dffcbb7daab`  |
| 1804   | Layout 1 | `1dffcbb7daab`  |
| 1794   | Layout 1 | `1dffcbb7daab`  |
| 1790   | Layout 1 | `1dffcbb7daab`  |
| 1784   | Layout 1 | `1dffcbb7daab`  |
| 1774   | Layout 1 | `1dffcbb7daab`  |
| 1771   | Layout 1 | `1dffcbb7daab`  |
| 1762   | Layout 1 | `1dffcbb7daab`  |
| 1759   | Layout 1 | `1dffcbb7daab`  |
| 1754   | Layout 1 | `1dffcbb7daab`  |
| 1749   | Layout 1 | `1dffcbb7daab`  |
| 1743   | Layout 1 | `1dffcbb7daab`  |
| 1737   | Layout 1 | `1dffcbb7daab`  |
| 1731   | Layout 1 | `1dffcbb7daab`  |
| 1725   | Layout 1 | `1dffcbb7daab`  |
| 1717   | Layout 1 | `1dffcbb7daab`  |
| 1710   | Layout 1 | `1dffcbb7daab`  |
| 1704   | Layout 1 | `1dffcbb7daab`  |
| 1698   | Layout 1 | `1dffcbb7daab`  |
| 1690   | Layout 1 | `1dffcbb7daab`  |
| 1685   | Layout 1 | `1dffcbb7daab`  |
| 1680   | Layout 1 | `1dffcbb7daab`  |
| 1674   | Layout 1 | `1dffcbb7daab`  |
| 1668   | Layout 1 | `1dffcbb7daab`  |
| 1659   | Layout 1 | `1dffcbb7daab`  |
| 1649   | Layout 1 | `1dffcbb7daab`  |
| 1642   | Layout 1 | `1dffcbb7daab`  |
| 1636   | Layout 1 | `1dffcbb7daab`  |
| 1628   | Layout 1 | `1dffcbb7daab`  |
| 1622   | Layout 1 | `1dffcbb7daab`  |
| 1614   | Layout 1 | `1dffcbb7daab`  |
| 1608   | Layout 1 | `1dffcbb7daab`  |
| 1602   | Layout 1 | `1dffcbb7daab`  |
| 1598   | Layout 1 | `1dffcbb7daab`  |
| 1594   | Layout 1 | `1dffcbb7daab`  |
| 1590   | Layout 1 | `1dffcbb7daab`  |
| 1587   | Layout 1 | `1dffcbb7daab`  |
| 1584   | Layout 1 | `1dffcbb7daab`  |
| 1579   | Layout 1 | `1dffcbb7daab`  |
| 1572   | Layout 1 | `1dffcbb7daab`  |
| 1565   | Layout 1 | `1dffcbb7daab`  |
| 1559   | Layout 1 | `1dffcbb7daab`  |
| 1554   | Layout 1 | `1dffcbb7daab`  |
| 1547   | Layout 1 | `1dffcbb7daab`  |
| 1537   | Layout 1 | `1dffcbb7daab`  |
| 1529   | Layout 1 | `1dffcbb7daab`  |
| 1524   | Layout 1 | `1dffcbb7daab`  |
| 1519   | Layout 1 | `1dffcbb7daab`  |
| 1509   | Layout 1 | `1dffcbb7daab`  |
| 1506   | Layout 1 | `1dffcbb7daab`  |
| 1504   | Layout 1 | `1dffcbb7daab`  |
| 1500   | Layout 1 | `1dffcbb7daab`  |
| 1493   | Layout 1 | `1dffcbb7daab`  |
| 1489   | Layout 1 | `1dffcbb7daab`  |
| 1485   | No file  | `1dffcbb7daab`  |
| 1481   | No file  | `1dffcbb7daab`  |
| 1474   | No file  | `1dffcbb7daab`  |
| 1466   | No file  | `1dffcbb7daab`  |
| 1462   | No file  | `1dffcbb7daab`  |
| 1459   | No file  | `1dffcbb7daab`  |
| 1453   | No file  | `1dffcbb7daab`  |
| 1450   | No file  | `1dffcbb7daab`  |
| 1445   | No file  | `1dffcbb7daab`  |
| 1439   | No file  | `1dffcbb7daab`  |
| 1433   | No file  | `1dffcbb7daab`  |
| 1430   | No file  | `1dffcbb7daab`  |
| 1426   | No file  | `1dffcbb7daab`  |
| 1421   | No file  | `1dffcbb7daab`  |
| 1417   | No file  | `1dffcbb7daab`  |
| 1416   | No file  | `1dffcbb7daab`  |
| 1409   | No file  | `1dffcbb7daab`  |
| 1405   | No file  | `1dffcbb7daab`  |
| 1401   | No file  | `1dffcbb7daab`  |
| 1396   | No file  | `1dffcbb7daab`  |
| 1391   | No file  | `1dffcbb7daab`  |
| 1390   | No file  | `1dffcbb7daab`  |
| 1386   | No file  | `1dffcbb7daab`  |
| 1381   | No file  | `1dffcbb7daab`  |
| 1379   | No file  | `1dffcbb7daab`  |
| 1372   | No file  | `1dffcbb7daab`  |
| 1366   | No file  | `1dffcbb7daab`  |
| 1364   | No file  | `1dffcbb7daab`  |
| 1363   | No file  | `1dffcbb7daab`  |
| 1360   | No file  | `1dffcbb7daab`  |
| 1358   | No file  | `1dffcbb7daab`  |
| 1355   | No file  | `1dffcbb7daab`  |
| 1351   | No file  | `1dffcbb7daab`  |
| 1348   | No file  | `1dffcbb7daab`  |
| 1346   | No file  | `1dffcbb7daab`  |
| 1341   | No file  | `1dffcbb7daab`  |
| 1340   | No file  | `1dffcbb7daab`  |
| 1338   | No file  | `1dffcbb7daab`  |
| 1335   | No file  | `1dffcbb7daab`  |
| 1333   | No file  | `1dffcbb7daab`  |
| 1329   | No file  | `1dffcbb7daab`  |
| 1327   | No file  | `1dffcbb7daab`  |
| 1324   | No file  | `1dffcbb7daab`  |
| 1321   | No file  | `1dffcbb7daab`  |
| 1319   | No file  | `1dffcbb7daab`  |
| 1318   | No file  | `1dffcbb7daab`  |
| 1316   | No file  | `1dffcbb7daab`  |
| 1313   | No file  | `1dffcbb7daab`  |
| 1311   | No file  | `1dffcbb7daab`  |
| 1309   | No file  | `1dffcbb7daab`  |
| 1304   | No file  | `1dffcbb7daab`  |
| 1292   | No file  | `1dffcbb7daab`  |
| 1286   | No file  | `1dffcbb7daab`  |
| 1280   | No file  | `1dffcbb7daab`  |
| 1276   | No file  | `1dffcbb7daab`  |
| 1267   | No file  | `1dffcbb7daab`  |
| 1261   | No file  | `1dffcbb7daab`  |
| 1256   | No file  | `1dffcbb7daab`  |
| 1250   | No file  | `1dffcbb7daab`  |
| 1246   | No file  | `1dffcbb7daab`  |
| 1239   | No file  | `1dffcbb7daab`  |
| 1230   | No file  | `1dffcbb7daab`  |
| 1226   | No file  | `1dffcbb7daab`  |
| 1220   | No file  | `1dffcbb7daab`  |
| 1217   | No file  | `1dffcbb7daab`  |
| 1211   | No file  | `1dffcbb7daab`  |
| 1210   | No file  | `1dffcbb7daab`  |
| 1208   | No file  | `1dffcbb7daab`  |
| 1203   | No file  | `1dffcbb7daab`  |
| 1197   | No file  | `1dffcbb7daab`  |
| 1194   | No file  | `1dffcbb7daab`  |
| 1192   | No file  | `1dffcbb7daab`  |
| 1187   | No file  | `1dffcbb7daab`  |
| 1183   | No file  | `1dffcbb7daab`  |
| 1177   | No file  | `1dffcbb7daab`  |
| 1173   | No file  | `1dffcbb7daab`  |
| 1167   | No file  | `1dffcbb7daab`  |
| 1164   | No file  | `1dffcbb7daab`  |
| 1156   | No file  | `1dffcbb7daab`  |
| 1149   | No file  | `1dffcbb7daab`  |
| 1144   | No file  | `1dffcbb7daab`  |
| 1137   | No file  | `1dffcbb7daab`  |
| 1132   | No file  | `1dffcbb7daab`  |
| 1127   | No file  | `1dffcbb7daab`  |
| 1122   | No file  | `1dffcbb7daab`  |
| 1118   | No file  | `1dffcbb7daab`  |
| 1114   | No file  | `1dffcbb7daab`  |
| 1109   | No file  | `1dffcbb7daab`  |
| 1102   | No file  | `1dffcbb7daab`  |
| 1096   | No file  | `1dffcbb7daab`  |
| 1088   | No file  | `1dffcbb7daab`  |
| 1081   | No file  | `1dffcbb7daab`  |
| 1076   | No file  | `1dffcbb7daab`  |
| 1069   | No file  | `1dffcbb7daab`  |
| 1064   | No file  | `1dffcbb7daab`  |
| 1058   | No file  | `1dffcbb7daab`  |
| 1051   | No file  | `1dffcbb7daab`  |
| 1044   | No file  | `1dffcbb7daab`  |
| 1036   | No file  | `1dffcbb7daab`  |
| 1026   | No file  | `1dffcbb7daab`  |
| 1016   | No file  | `1dffcbb7daab`  |
| 1009   | No file  | `1dffcbb7daab`  |
| 1005   | No file  | `1dffcbb7daab`  |
| 1000   | No file  | `1dffcbb7daab`  |
| 998    | No file  | `1dffcbb7daab`  |
| 990    | No file  | `1dffcbb7daab`  |
| 979    | No file  | `1dffcbb7daab`  |
| 972    | No file  | `1dffcbb7daab`  |
| 963    | No file  | `1dffcbb7daab`  |
| 955    | No file  | `1dffcbb7daab`  |
| 946    | No file  | `1dffcbb7daab`  |
| 938    | No file  | `1dffcbb7daab`  |
| 927    | No file  | `1dffcbb7daab`  |
| 911    | No file  | `1dffcbb7daab`  |
| 904    | No file  | `1dffcbb7daab`  |
| 899    | No file  | `1dffcbb7daab`  |
| 894    | No file  | `1dffcbb7daab`  |
| 885    | No file  | `1dffcbb7daab`  |
| 879    | No file  | `1dffcbb7daab`  |
| 872    | No file  | `1dffcbb7daab`  |
| 864    | No file  | `1dffcbb7daab`  |
| 855    | No file  | `1dffcbb7daab`  |
| 853    | No file  | `1dffcbb7daab`  |
| 845    | No file  | `1dffcbb7daab`  |
| 837    | No file  | `1dffcbb7daab`  |
| 829    | No file  | `1dffcbb7daab`  |
| 822    | No file  | `1dffcbb7daab`  |
| 814    | No file  | `1dffcbb7daab`  |
| 805    | No file  | `1dffcbb7daab`  |
| 794    | No file  | `1dffcbb7daab`  |
| 787    | No file  | `1dffcbb7daab`  |
| 780    | No file  | `1dffcbb7daab`  |
| 771    | No file  | `1dffcbb7daab`  |
| 760    | No file  | `1dffcbb7daab`  |
| 748    | No file  | `1dffcbb7daab`  |
| 741    | No file  | `1dffcbb7daab`  |
| 736    | No file  | `1dffcbb7daab`  |
| 731    | No file  | `1dffcbb7daab`  |
| 723    | No file  | `1dffcbb7daab`  |
| 711    | No file  | `1dffcbb7daab`  |
| 707    | No file  | `1dffcbb7daab`  |
| 697    | No file  | `1dffcbb7daab`  |
| 689    | No file  | `1dffcbb7daab`  |
| 683    | No file  | `1dffcbb7daab`  |
| 678    | No file  | `1dffcbb7daab`  |
| 670    | No file  | `1dffcbb7daab`  |
| 661    | No file  | `1dffcbb7daab`  |
| 656    | No file  | `1dffcbb7daab`  |
| 652    | No file  | `1dffcbb7daab`  |
| 643    | No file  | `1dffcbb7daab`  |
| 637    | No file  | `1dffcbb7daab`  |
| 630    | No file  | `1dffcbb7daab`  |
| 627    | No file  | `1dffcbb7daab`  |
| 621    | No file  | `1dffcbb7daab`  |
| 617    | No file  | `1dffcbb7daab`  |
| 615    | No file  | `1dffcbb7daab`  |
| 606    | No file  | `1dffcbb7daab`  |
| 599    | No file  | `1dffcbb7daab`  |
| 592    | No file  | `1dffcbb7daab`  |
| 586    | No file  | `1dffcbb7daab`  |
| 577    | No file  | `1dffcbb7daab`  |
| 569    | No file  | `1dffcbb7daab`  |
| 561    | No file  | `1dffcbb7daab`  |
| 554    | No file  | `1dffcbb7daab`  |
| 542    | No file  | `1dffcbb7daab`  |
| 532    | No file  | `1dffcbb7daab`  |
| 531    | No file  | `1dffcbb7daab`  |
| 526    | No file  | `1dffcbb7daab`  |
| 521    | No file  | `1dffcbb7daab`  |
| 517    | No file  | `1dffcbb7daab`  |
| 510    | No file  | `1dffcbb7daab`  |
| 508    | No file  | `1dffcbb7daab`  |
| 504    | No file  | `1dffcbb7daab`  |
| 497    | No file  | `1dffcbb7daab`  |
| 491    | No file  | `1dffcbb7daab`  |
| 485    | No file  | `1dffcbb7daab`  |
| 478    | No file  | `1dffcbb7daab`  |
| 472    | No file  | `1dffcbb7daab`  |
| 466    | No file  | `1dffcbb7daab`  |
| 457    | No file  | `1dffcbb7daab`  |
| 452    | No file  | `1dffcbb7daab`  |
| 449    | No file  | `1dffcbb7daab`  |
| 435    | No file  | `1dffcbb7daab`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of colours                             |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (12 bytes)

| Offset  | Type | Field                  | Notes                                                      |
| ------- | ---- | ---------------------- | ---------------------------------------------------------- |
| `+0x00` | u32  | map_color              | Course map colour as `0x00rrggbb`. See Speed Zones         |
| `+0x04` | u32  | map_color_dup          | Equals `map_color` on every row. See Field Names           |
| `+0x08` | u32  | horse_speed_apply_rate | Share of the horse's speed, per million (`1000000` = 100%) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Speed Zones

The rows on clients 1784 and 3482 (the files are the same 80 bytes), with
`map_color` as `rrggbb`:

| `map_color` | `horse_speed_apply_rate` |
| ----------- | ------------------------ |
| `1e1e1e`    | `0`                      |
| `ff9696`    | `200000` (20%)           |
| `ff6464`    | `500000` (50%)           |
| `ff3232`    | `800000` (80%)           |
| `ff0000`    | `1000000` (100%)         |

`ui_texture/minimap/area/horseracecoursemap.bmp.rid` (client 3482), the
palette of the course map, lists these 5 colours and no other.

## Field Names

The names follow the `HorseRace_CourseSpeed` sheet of the version 1784
server datasheets, also in that server's
`datasheet_horseracedatatable.xlsm`. The sheet has the columns `R`, `G`,
`B`, `HorseSpeedApplyRate` and `HorseSpeedRate` and 5 rows; each file row
holds one sheet row's `R`, `G` and `B` in both colour fields and its
`HorseSpeedApplyRate` (5 of 5 rows, clients 1784 and 3482). The file stores
no `HorseSpeedRate` (`500000` on the `1e1e1e` row, `1000000` on the others),
so that column is server-only.

The colour is there twice because the file stores a map: first the key, then
the record, and the record starts with the same colour (checked in the game
code of client 1784).
The top byte of both is `0` on every row.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/servant_tables.py`:
  `map_color` as `rrggbb` and the rate as a percentage.
- [`snowboardcourseinfo.bss`](snowboardcourseinfo_bss.md) and
  [`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md) also store a
  region map colour twice in each row.
