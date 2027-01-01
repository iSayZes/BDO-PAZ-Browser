# `snowboardcourseinfo.bss` Format

## Purpose

The two colours of the snowboard course region map
(`ui_texture/minimap/area/snowboardcoursemap.bmp`), one 9-byte row each;
the courses themselves are in `snowboard.bss` (3.2 KB). A u32 count follows
the PABR magic. Each row holds the colour as a u32, a u8 and the colour
again. On client 3474 the rows are `14ffff` with `1` and `100d10` with `0`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------- | ----- | ------- | --------- |
| 1      | 2774 and later | `snowboardcourseinfo.bss` | 38    | 2 Row   | 9         |

| Layout | File                      | Known        | Unknown    |
| ------ | ------------------------- | ------------ | ---------- |
| 1      | `snowboardcourseinfo.bss` | 36 B (94.7%) | 2 B (5.3%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `7b0bcda2f4ce`  |
| 3561   | Layout 1 | `7b0bcda2f4ce`  |
| 3537   | Layout 1 | `7b0bcda2f4ce`  |
| 3483   | Layout 1 | `7b0bcda2f4ce`  |
| 3482   | Layout 1 | `7b0bcda2f4ce`  |
| 3474   | Layout 1 | `7b0bcda2f4ce`  |
| 3473   | Layout 1 | `7b0bcda2f4ce`  |
| 3464   | Layout 1 | `7b0bcda2f4ce`  |
| 3458   | Layout 1 | `7b0bcda2f4ce`  |
| 3454   | Layout 1 | `7b0bcda2f4ce`  |
| 3444   | Layout 1 | `7b0bcda2f4ce`  |
| 3435   | Layout 1 | `7b0bcda2f4ce`  |
| 3426   | Layout 1 | `7b0bcda2f4ce`  |
| 3418   | Layout 1 | `7b0bcda2f4ce`  |
| 3412   | Layout 1 | `7b0bcda2f4ce`  |
| 3402   | Layout 1 | `7b0bcda2f4ce`  |
| 3396   | Layout 1 | `7b0bcda2f4ce`  |
| 3387   | Layout 1 | `7b0bcda2f4ce`  |
| 3381   | Layout 1 | `7b0bcda2f4ce`  |
| 3373   | Layout 1 | `7b0bcda2f4ce`  |
| 3364   | Layout 1 | `7b0bcda2f4ce`  |
| 3356   | Layout 1 | `7b0bcda2f4ce`  |
| 3349   | Layout 1 | `7b0bcda2f4ce`  |
| 3342   | Layout 1 | `7b0bcda2f4ce`  |
| 3335   | Layout 1 | `7b0bcda2f4ce`  |
| 3326   | Layout 1 | `7b0bcda2f4ce`  |
| 3321   | Layout 1 | `7b0bcda2f4ce`  |
| 3314   | Layout 1 | `7b0bcda2f4ce`  |
| 3303   | Layout 1 | `7b0bcda2f4ce`  |
| 3302   | Layout 1 | `7b0bcda2f4ce`  |
| 3293   | Layout 1 | `7b0bcda2f4ce`  |
| 3283   | Layout 1 | `7b0bcda2f4ce`  |
| 3275   | Layout 1 | `7b0bcda2f4ce`  |
| 3267   | Layout 1 | `7b0bcda2f4ce`  |
| 3258   | Layout 1 | `7b0bcda2f4ce`  |
| 3251   | Layout 1 | `7b0bcda2f4ce`  |
| 3242   | Layout 1 | `7b0bcda2f4ce`  |
| 3235   | Layout 1 | `7b0bcda2f4ce`  |
| 3229   | Layout 1 | `7b0bcda2f4ce`  |
| 3212   | Layout 1 | `7b0bcda2f4ce`  |
| 3203   | Layout 1 | `7b0bcda2f4ce`  |
| 3193   | Layout 1 | `7b0bcda2f4ce`  |
| 3186   | Layout 1 | `7b0bcda2f4ce`  |
| 3177   | Layout 1 | `7b0bcda2f4ce`  |
| 3169   | Layout 1 | `7b0bcda2f4ce`  |
| 3158   | Layout 1 | `7b0bcda2f4ce`  |
| 3151   | Layout 1 | `7b0bcda2f4ce`  |
| 3144   | Layout 1 | `7b0bcda2f4ce`  |
| 3133   | Layout 1 | `7b0bcda2f4ce`  |
| 3125   | Layout 1 | `7b0bcda2f4ce`  |
| 3118   | Layout 1 | `7b0bcda2f4ce`  |
| 3111   | Layout 1 | `7b0bcda2f4ce`  |
| 3103   | Layout 1 | `7b0bcda2f4ce`  |
| 3095   | Layout 1 | `7b0bcda2f4ce`  |
| 3086   | Layout 1 | `7b0bcda2f4ce`  |
| 3072   | Layout 1 | `7b0bcda2f4ce`  |
| 3062   | Layout 1 | `7b0bcda2f4ce`  |
| 3052   | Layout 1 | `7b0bcda2f4ce`  |
| 3045   | Layout 1 | `7b0bcda2f4ce`  |
| 3037   | Layout 1 | `7b0bcda2f4ce`  |
| 3030   | Layout 1 | `7b0bcda2f4ce`  |
| 3021   | Layout 1 | `7b0bcda2f4ce`  |
| 3012   | Layout 1 | `7b0bcda2f4ce`  |
| 3002   | Layout 1 | `7b0bcda2f4ce`  |
| 2995   | Layout 1 | `7b0bcda2f4ce`  |
| 2987   | Layout 1 | `7b0bcda2f4ce`  |
| 2978   | Layout 1 | `7b0bcda2f4ce`  |
| 2970   | Layout 1 | `7b0bcda2f4ce`  |
| 2959   | Layout 1 | `7b0bcda2f4ce`  |
| 2951   | Layout 1 | `7b0bcda2f4ce`  |
| 2942   | Layout 1 | `7b0bcda2f4ce`  |
| 2935   | Layout 1 | `7b0bcda2f4ce`  |
| 2932   | Layout 1 | `7b0bcda2f4ce`  |
| 2923   | Layout 1 | `7b0bcda2f4ce`  |
| 2919   | Layout 1 | `7b0bcda2f4ce`  |
| 2907   | Layout 1 | `7b0bcda2f4ce`  |
| 2900   | Layout 1 | `7b0bcda2f4ce`  |
| 2891   | Layout 1 | `7b0bcda2f4ce`  |
| 2882   | Layout 1 | `7b0bcda2f4ce`  |
| 2872   | Layout 1 | `7b0bcda2f4ce`  |
| 2863   | Layout 1 | `7b0bcda2f4ce`  |
| 2855   | Layout 1 | `7b0bcda2f4ce`  |
| 2849   | Layout 1 | `7b0bcda2f4ce`  |
| 2844   | Layout 1 | `7b0bcda2f4ce`  |
| 2834   | Layout 1 | `7b0bcda2f4ce`  |
| 2825   | Layout 1 | `7b0bcda2f4ce`  |
| 2819   | Layout 1 | `7b0bcda2f4ce`  |
| 2811   | Layout 1 | `7b0bcda2f4ce`  |
| 2803   | Layout 1 | `7b0bcda2f4ce`  |
| 2794   | Layout 1 | `7b0bcda2f4ce`  |
| 2783   | Layout 1 | `7b0bcda2f4ce`  |
| 2774   | Layout 1 | `7b0bcda2f4ce`  |
| 2765   | No file  | `7b0bcda2f4ce`  |
| 2756   | No file  | `7b0bcda2f4ce`  |
| 2750   | No file  | `7b0bcda2f4ce`  |
| 2743   | No file  | `7b0bcda2f4ce`  |
| 2736   | No file  | `7b0bcda2f4ce`  |
| 2726   | No file  | `7b0bcda2f4ce`  |
| 2717   | No file  | `7b0bcda2f4ce`  |
| 2709   | No file  | `7b0bcda2f4ce`  |
| 2703   | No file  | `7b0bcda2f4ce`  |
| 2695   | No file  | `7b0bcda2f4ce`  |
| 2684   | No file  | `7b0bcda2f4ce`  |
| 2672   | No file  | `7b0bcda2f4ce`  |
| 2665   | No file  | `7b0bcda2f4ce`  |
| 2657   | No file  | `7b0bcda2f4ce`  |
| 2649   | No file  | `7b0bcda2f4ce`  |
| 2644   | No file  | `7b0bcda2f4ce`  |
| 2637   | No file  | `7b0bcda2f4ce`  |
| 2629   | No file  | `7b0bcda2f4ce`  |
| 2619   | No file  | `7b0bcda2f4ce`  |
| 2612   | No file  | `7b0bcda2f4ce`  |
| 2606   | No file  | `7b0bcda2f4ce`  |
| 2602   | No file  | `7b0bcda2f4ce`  |
| 2601   | No file  | `7b0bcda2f4ce`  |
| 2592   | No file  | `7b0bcda2f4ce`  |
| 2583   | No file  | `7b0bcda2f4ce`  |
| 2575   | No file  | `7b0bcda2f4ce`  |
| 2567   | No file  | `7b0bcda2f4ce`  |
| 2560   | No file  | `7b0bcda2f4ce`  |
| 2553   | No file  | `7b0bcda2f4ce`  |
| 2545   | No file  | `7b0bcda2f4ce`  |
| 2538   | No file  | `7b0bcda2f4ce`  |
| 2529   | No file  | `7b0bcda2f4ce`  |
| 2519   | No file  | `7b0bcda2f4ce`  |
| 2513   | No file  | `7b0bcda2f4ce`  |
| 2510   | No file  | `7b0bcda2f4ce`  |
| 2507   | No file  | `7b0bcda2f4ce`  |
| 2503   | No file  | `7b0bcda2f4ce`  |
| 2498   | No file  | `7b0bcda2f4ce`  |
| 2492   | No file  | `7b0bcda2f4ce`  |
| 2487   | No file  | `7b0bcda2f4ce`  |
| 2480   | No file  | `7b0bcda2f4ce`  |
| 2474   | No file  | `7b0bcda2f4ce`  |
| 2468   | No file  | `7b0bcda2f4ce`  |
| 2460   | No file  | `7b0bcda2f4ce`  |
| 2453   | No file  | `7b0bcda2f4ce`  |
| 2444   | No file  | `7b0bcda2f4ce`  |
| 2438   | No file  | `7b0bcda2f4ce`  |
| 2434   | No file  | `7b0bcda2f4ce`  |
| 2429   | No file  | `7b0bcda2f4ce`  |
| 2421   | No file  | `7b0bcda2f4ce`  |
| 2414   | No file  | `7b0bcda2f4ce`  |
| 2407   | No file  | `7b0bcda2f4ce`  |
| 2401   | No file  | `7b0bcda2f4ce`  |
| 2397   | No file  | `7b0bcda2f4ce`  |
| 2393   | No file  | `7b0bcda2f4ce`  |
| 2384   | No file  | `7b0bcda2f4ce`  |
| 2378   | No file  | `7b0bcda2f4ce`  |
| 2372   | No file  | `7b0bcda2f4ce`  |
| 2358   | No file  | `7b0bcda2f4ce`  |
| 2352   | No file  | `7b0bcda2f4ce`  |
| 2347   | No file  | `7b0bcda2f4ce`  |
| 2343   | No file  | `7b0bcda2f4ce`  |
| 2335   | No file  | `7b0bcda2f4ce`  |
| 2327   | No file  | `7b0bcda2f4ce`  |
| 2324   | No file  | `7b0bcda2f4ce`  |
| 2319   | No file  | `7b0bcda2f4ce`  |
| 2313   | No file  | `7b0bcda2f4ce`  |
| 2308   | No file  | `7b0bcda2f4ce`  |
| 2302   | No file  | `7b0bcda2f4ce`  |
| 2295   | No file  | `7b0bcda2f4ce`  |
| 2290   | No file  | `7b0bcda2f4ce`  |
| 2284   | No file  | `7b0bcda2f4ce`  |
| 2276   | No file  | `7b0bcda2f4ce`  |
| 2269   | No file  | `7b0bcda2f4ce`  |
| 2259   | No file  | `7b0bcda2f4ce`  |
| 2250   | No file  | `7b0bcda2f4ce`  |
| 2243   | No file  | `7b0bcda2f4ce`  |
| 2235   | No file  | `7b0bcda2f4ce`  |
| 2229   | No file  | `7b0bcda2f4ce`  |
| 2224   | No file  | `7b0bcda2f4ce`  |
| 2218   | No file  | `7b0bcda2f4ce`  |
| 2215   | No file  | `7b0bcda2f4ce`  |
| 2207   | No file  | `7b0bcda2f4ce`  |
| 2203   | No file  | `7b0bcda2f4ce`  |
| 2196   | No file  | `7b0bcda2f4ce`  |
| 2192   | No file  | `7b0bcda2f4ce`  |
| 2189   | No file  | `7b0bcda2f4ce`  |
| 2183   | No file  | `7b0bcda2f4ce`  |
| 2179   | No file  | `7b0bcda2f4ce`  |
| 2171   | No file  | `7b0bcda2f4ce`  |
| 2163   | No file  | `7b0bcda2f4ce`  |
| 2156   | No file  | `7b0bcda2f4ce`  |
| 2151   | No file  | `7b0bcda2f4ce`  |
| 2147   | No file  | `7b0bcda2f4ce`  |
| 2142   | No file  | `7b0bcda2f4ce`  |
| 2138   | No file  | `7b0bcda2f4ce`  |
| 2134   | No file  | `7b0bcda2f4ce`  |
| 2130   | No file  | `7b0bcda2f4ce`  |
| 2122   | No file  | `7b0bcda2f4ce`  |
| 2107   | No file  | `7b0bcda2f4ce`  |
| 2098   | No file  | `7b0bcda2f4ce`  |
| 2089   | No file  | `7b0bcda2f4ce`  |
| 2081   | No file  | `7b0bcda2f4ce`  |
| 2073   | No file  | `7b0bcda2f4ce`  |
| 2067   | No file  | `7b0bcda2f4ce`  |
| 2063   | No file  | `7b0bcda2f4ce`  |
| 2059   | No file  | `7b0bcda2f4ce`  |
| 2052   | No file  | `7b0bcda2f4ce`  |
| 2044   | No file  | `7b0bcda2f4ce`  |
| 2039   | No file  | `7b0bcda2f4ce`  |
| 2032   | No file  | `7b0bcda2f4ce`  |
| 2025   | No file  | `7b0bcda2f4ce`  |
| 2011   | No file  | `7b0bcda2f4ce`  |
| 2005   | No file  | `7b0bcda2f4ce`  |
| 2000   | No file  | `7b0bcda2f4ce`  |
| 1996   | No file  | `7b0bcda2f4ce`  |
| 1991   | No file  | `7b0bcda2f4ce`  |
| 1985   | No file  | `7b0bcda2f4ce`  |
| 1980   | No file  | `7b0bcda2f4ce`  |
| 1969   | No file  | `7b0bcda2f4ce`  |
| 1964   | No file  | `7b0bcda2f4ce`  |
| 1958   | No file  | `7b0bcda2f4ce`  |
| 1950   | No file  | `7b0bcda2f4ce`  |
| 1945   | No file  | `7b0bcda2f4ce`  |
| 1937   | No file  | `7b0bcda2f4ce`  |
| 1933   | No file  | `7b0bcda2f4ce`  |
| 1927   | No file  | `7b0bcda2f4ce`  |
| 1921   | No file  | `7b0bcda2f4ce`  |
| 1914   | No file  | `7b0bcda2f4ce`  |
| 1908   | No file  | `7b0bcda2f4ce`  |
| 1897   | No file  | `7b0bcda2f4ce`  |
| 1892   | No file  | `7b0bcda2f4ce`  |
| 1886   | No file  | `7b0bcda2f4ce`  |
| 1881   | No file  | `7b0bcda2f4ce`  |
| 1871   | No file  | `7b0bcda2f4ce`  |
| 1866   | No file  | `7b0bcda2f4ce`  |
| 1862   | No file  | `7b0bcda2f4ce`  |
| 1854   | No file  | `7b0bcda2f4ce`  |
| 1846   | No file  | `7b0bcda2f4ce`  |
| 1838   | No file  | `7b0bcda2f4ce`  |
| 1832   | No file  | `7b0bcda2f4ce`  |
| 1826   | No file  | `7b0bcda2f4ce`  |
| 1822   | No file  | `7b0bcda2f4ce`  |
| 1818   | No file  | `7b0bcda2f4ce`  |
| 1804   | No file  | `7b0bcda2f4ce`  |
| 1794   | No file  | `7b0bcda2f4ce`  |
| 1790   | No file  | `7b0bcda2f4ce`  |
| 1784   | No file  | `7b0bcda2f4ce`  |
| 1774   | No file  | `7b0bcda2f4ce`  |
| 1771   | No file  | `7b0bcda2f4ce`  |
| 1762   | No file  | `7b0bcda2f4ce`  |
| 1759   | No file  | `7b0bcda2f4ce`  |
| 1754   | No file  | `7b0bcda2f4ce`  |
| 1749   | No file  | `7b0bcda2f4ce`  |
| 1743   | No file  | `7b0bcda2f4ce`  |
| 1737   | No file  | `7b0bcda2f4ce`  |
| 1731   | No file  | `7b0bcda2f4ce`  |
| 1725   | No file  | `7b0bcda2f4ce`  |
| 1717   | No file  | `7b0bcda2f4ce`  |
| 1710   | No file  | `7b0bcda2f4ce`  |
| 1704   | No file  | `7b0bcda2f4ce`  |
| 1698   | No file  | `7b0bcda2f4ce`  |
| 1690   | No file  | `7b0bcda2f4ce`  |
| 1685   | No file  | `7b0bcda2f4ce`  |
| 1680   | No file  | `7b0bcda2f4ce`  |
| 1674   | No file  | `7b0bcda2f4ce`  |
| 1668   | No file  | `7b0bcda2f4ce`  |
| 1659   | No file  | `7b0bcda2f4ce`  |
| 1649   | No file  | `7b0bcda2f4ce`  |
| 1642   | No file  | `7b0bcda2f4ce`  |
| 1636   | No file  | `7b0bcda2f4ce`  |
| 1628   | No file  | `7b0bcda2f4ce`  |
| 1622   | No file  | `7b0bcda2f4ce`  |
| 1614   | No file  | `7b0bcda2f4ce`  |
| 1608   | No file  | `7b0bcda2f4ce`  |
| 1602   | No file  | `7b0bcda2f4ce`  |
| 1598   | No file  | `7b0bcda2f4ce`  |
| 1594   | No file  | `7b0bcda2f4ce`  |
| 1590   | No file  | `7b0bcda2f4ce`  |
| 1587   | No file  | `7b0bcda2f4ce`  |
| 1584   | No file  | `7b0bcda2f4ce`  |
| 1579   | No file  | `7b0bcda2f4ce`  |
| 1572   | No file  | `7b0bcda2f4ce`  |
| 1565   | No file  | `7b0bcda2f4ce`  |
| 1559   | No file  | `7b0bcda2f4ce`  |
| 1554   | No file  | `7b0bcda2f4ce`  |
| 1547   | No file  | `7b0bcda2f4ce`  |
| 1537   | No file  | `7b0bcda2f4ce`  |
| 1529   | No file  | `7b0bcda2f4ce`  |
| 1524   | No file  | `7b0bcda2f4ce`  |
| 1519   | No file  | `7b0bcda2f4ce`  |
| 1509   | No file  | `7b0bcda2f4ce`  |
| 1506   | No file  | `7b0bcda2f4ce`  |
| 1504   | No file  | `7b0bcda2f4ce`  |
| 1500   | No file  | `7b0bcda2f4ce`  |
| 1493   | No file  | `7b0bcda2f4ce`  |
| 1489   | No file  | `7b0bcda2f4ce`  |
| 1485   | No file  | `7b0bcda2f4ce`  |
| 1481   | No file  | `7b0bcda2f4ce`  |
| 1474   | No file  | `7b0bcda2f4ce`  |
| 1466   | No file  | `7b0bcda2f4ce`  |
| 1462   | No file  | `7b0bcda2f4ce`  |
| 1459   | No file  | `7b0bcda2f4ce`  |
| 1453   | No file  | `7b0bcda2f4ce`  |
| 1450   | No file  | `7b0bcda2f4ce`  |
| 1445   | No file  | `7b0bcda2f4ce`  |
| 1439   | No file  | `7b0bcda2f4ce`  |
| 1433   | No file  | `7b0bcda2f4ce`  |
| 1430   | No file  | `7b0bcda2f4ce`  |
| 1426   | No file  | `7b0bcda2f4ce`  |
| 1421   | No file  | `7b0bcda2f4ce`  |
| 1417   | No file  | `7b0bcda2f4ce`  |
| 1416   | No file  | `7b0bcda2f4ce`  |
| 1409   | No file  | `7b0bcda2f4ce`  |
| 1405   | No file  | `7b0bcda2f4ce`  |
| 1401   | No file  | `7b0bcda2f4ce`  |
| 1396   | No file  | `7b0bcda2f4ce`  |
| 1391   | No file  | `7b0bcda2f4ce`  |
| 1390   | No file  | `7b0bcda2f4ce`  |
| 1386   | No file  | `7b0bcda2f4ce`  |
| 1381   | No file  | `7b0bcda2f4ce`  |
| 1379   | No file  | `7b0bcda2f4ce`  |
| 1372   | No file  | `7b0bcda2f4ce`  |
| 1366   | No file  | `7b0bcda2f4ce`  |
| 1364   | No file  | `7b0bcda2f4ce`  |
| 1363   | No file  | `7b0bcda2f4ce`  |
| 1360   | No file  | `7b0bcda2f4ce`  |
| 1358   | No file  | `7b0bcda2f4ce`  |
| 1355   | No file  | `7b0bcda2f4ce`  |
| 1351   | No file  | `7b0bcda2f4ce`  |
| 1348   | No file  | `7b0bcda2f4ce`  |
| 1346   | No file  | `7b0bcda2f4ce`  |
| 1341   | No file  | `7b0bcda2f4ce`  |
| 1340   | No file  | `7b0bcda2f4ce`  |
| 1338   | No file  | `7b0bcda2f4ce`  |
| 1335   | No file  | `7b0bcda2f4ce`  |
| 1333   | No file  | `7b0bcda2f4ce`  |
| 1329   | No file  | `7b0bcda2f4ce`  |
| 1327   | No file  | `7b0bcda2f4ce`  |
| 1324   | No file  | `7b0bcda2f4ce`  |
| 1321   | No file  | `7b0bcda2f4ce`  |
| 1319   | No file  | `7b0bcda2f4ce`  |
| 1318   | No file  | `7b0bcda2f4ce`  |
| 1316   | No file  | `7b0bcda2f4ce`  |
| 1313   | No file  | `7b0bcda2f4ce`  |
| 1311   | No file  | `7b0bcda2f4ce`  |
| 1309   | No file  | `7b0bcda2f4ce`  |
| 1304   | No file  | `7b0bcda2f4ce`  |
| 1292   | No file  | `7b0bcda2f4ce`  |
| 1286   | No file  | `7b0bcda2f4ce`  |
| 1280   | No file  | `7b0bcda2f4ce`  |
| 1276   | No file  | `7b0bcda2f4ce`  |
| 1267   | No file  | `7b0bcda2f4ce`  |
| 1261   | No file  | `7b0bcda2f4ce`  |
| 1256   | No file  | `7b0bcda2f4ce`  |
| 1250   | No file  | `7b0bcda2f4ce`  |
| 1246   | No file  | `7b0bcda2f4ce`  |
| 1239   | No file  | `7b0bcda2f4ce`  |
| 1230   | No file  | `7b0bcda2f4ce`  |
| 1226   | No file  | `7b0bcda2f4ce`  |
| 1220   | No file  | `7b0bcda2f4ce`  |
| 1217   | No file  | `7b0bcda2f4ce`  |
| 1211   | No file  | `7b0bcda2f4ce`  |
| 1210   | No file  | `7b0bcda2f4ce`  |
| 1208   | No file  | `7b0bcda2f4ce`  |
| 1203   | No file  | `7b0bcda2f4ce`  |
| 1197   | No file  | `7b0bcda2f4ce`  |
| 1194   | No file  | `7b0bcda2f4ce`  |
| 1192   | No file  | `7b0bcda2f4ce`  |
| 1187   | No file  | `7b0bcda2f4ce`  |
| 1183   | No file  | `7b0bcda2f4ce`  |
| 1177   | No file  | `7b0bcda2f4ce`  |
| 1173   | No file  | `7b0bcda2f4ce`  |
| 1167   | No file  | `7b0bcda2f4ce`  |
| 1164   | No file  | `7b0bcda2f4ce`  |
| 1156   | No file  | `7b0bcda2f4ce`  |
| 1149   | No file  | `7b0bcda2f4ce`  |
| 1144   | No file  | `7b0bcda2f4ce`  |
| 1137   | No file  | `7b0bcda2f4ce`  |
| 1132   | No file  | `7b0bcda2f4ce`  |
| 1127   | No file  | `7b0bcda2f4ce`  |
| 1122   | No file  | `7b0bcda2f4ce`  |
| 1118   | No file  | `7b0bcda2f4ce`  |
| 1114   | No file  | `7b0bcda2f4ce`  |
| 1109   | No file  | `7b0bcda2f4ce`  |
| 1102   | No file  | `7b0bcda2f4ce`  |
| 1096   | No file  | `7b0bcda2f4ce`  |
| 1088   | No file  | `7b0bcda2f4ce`  |
| 1081   | No file  | `7b0bcda2f4ce`  |
| 1076   | No file  | `7b0bcda2f4ce`  |
| 1069   | No file  | `7b0bcda2f4ce`  |
| 1064   | No file  | `7b0bcda2f4ce`  |
| 1058   | No file  | `7b0bcda2f4ce`  |
| 1051   | No file  | `7b0bcda2f4ce`  |
| 1044   | No file  | `7b0bcda2f4ce`  |
| 1036   | No file  | `7b0bcda2f4ce`  |
| 1026   | No file  | `7b0bcda2f4ce`  |
| 1016   | No file  | `7b0bcda2f4ce`  |
| 1009   | No file  | `7b0bcda2f4ce`  |
| 1005   | No file  | `7b0bcda2f4ce`  |
| 1000   | No file  | `7b0bcda2f4ce`  |
| 998    | No file  | `7b0bcda2f4ce`  |
| 990    | No file  | `7b0bcda2f4ce`  |
| 979    | No file  | `7b0bcda2f4ce`  |
| 972    | No file  | `7b0bcda2f4ce`  |
| 963    | No file  | `7b0bcda2f4ce`  |
| 955    | No file  | `7b0bcda2f4ce`  |
| 946    | No file  | `7b0bcda2f4ce`  |
| 938    | No file  | `7b0bcda2f4ce`  |
| 927    | No file  | `7b0bcda2f4ce`  |
| 911    | No file  | `7b0bcda2f4ce`  |
| 904    | No file  | `7b0bcda2f4ce`  |
| 899    | No file  | `7b0bcda2f4ce`  |
| 894    | No file  | `7b0bcda2f4ce`  |
| 885    | No file  | `7b0bcda2f4ce`  |
| 879    | No file  | `7b0bcda2f4ce`  |
| 872    | No file  | `7b0bcda2f4ce`  |
| 864    | No file  | `7b0bcda2f4ce`  |
| 855    | No file  | `7b0bcda2f4ce`  |
| 853    | No file  | `7b0bcda2f4ce`  |
| 845    | No file  | `7b0bcda2f4ce`  |
| 837    | No file  | `7b0bcda2f4ce`  |
| 829    | No file  | `7b0bcda2f4ce`  |
| 822    | No file  | `7b0bcda2f4ce`  |
| 814    | No file  | `7b0bcda2f4ce`  |
| 805    | No file  | `7b0bcda2f4ce`  |
| 794    | No file  | `7b0bcda2f4ce`  |
| 787    | No file  | `7b0bcda2f4ce`  |
| 780    | No file  | `7b0bcda2f4ce`  |
| 771    | No file  | `7b0bcda2f4ce`  |
| 760    | No file  | `7b0bcda2f4ce`  |
| 748    | No file  | `7b0bcda2f4ce`  |
| 741    | No file  | `7b0bcda2f4ce`  |
| 736    | No file  | `7b0bcda2f4ce`  |
| 731    | No file  | `7b0bcda2f4ce`  |
| 723    | No file  | `7b0bcda2f4ce`  |
| 711    | No file  | `7b0bcda2f4ce`  |
| 707    | No file  | `7b0bcda2f4ce`  |
| 697    | No file  | `7b0bcda2f4ce`  |
| 689    | No file  | `7b0bcda2f4ce`  |
| 683    | No file  | `7b0bcda2f4ce`  |
| 678    | No file  | `7b0bcda2f4ce`  |
| 670    | No file  | `7b0bcda2f4ce`  |
| 661    | No file  | `7b0bcda2f4ce`  |
| 656    | No file  | `7b0bcda2f4ce`  |
| 652    | No file  | `7b0bcda2f4ce`  |
| 643    | No file  | `7b0bcda2f4ce`  |
| 637    | No file  | `7b0bcda2f4ce`  |
| 630    | No file  | `7b0bcda2f4ce`  |
| 627    | No file  | `7b0bcda2f4ce`  |
| 621    | No file  | `7b0bcda2f4ce`  |
| 617    | No file  | `7b0bcda2f4ce`  |
| 615    | No file  | `7b0bcda2f4ce`  |
| 606    | No file  | `7b0bcda2f4ce`  |
| 599    | No file  | `7b0bcda2f4ce`  |
| 592    | No file  | `7b0bcda2f4ce`  |
| 586    | No file  | `7b0bcda2f4ce`  |
| 577    | No file  | `7b0bcda2f4ce`  |
| 569    | No file  | `7b0bcda2f4ce`  |
| 561    | No file  | `7b0bcda2f4ce`  |
| 554    | No file  | `7b0bcda2f4ce`  |
| 542    | No file  | `7b0bcda2f4ce`  |
| 532    | No file  | `7b0bcda2f4ce`  |
| 531    | No file  | `7b0bcda2f4ce`  |
| 526    | No file  | `7b0bcda2f4ce`  |
| 521    | No file  | `7b0bcda2f4ce`  |
| 517    | No file  | `7b0bcda2f4ce`  |
| 510    | No file  | `7b0bcda2f4ce`  |
| 508    | No file  | `7b0bcda2f4ce`  |
| 504    | No file  | `7b0bcda2f4ce`  |
| 497    | No file  | `7b0bcda2f4ce`  |
| 491    | No file  | `7b0bcda2f4ce`  |
| 485    | No file  | `7b0bcda2f4ce`  |
| 478    | No file  | `7b0bcda2f4ce`  |
| 472    | No file  | `7b0bcda2f4ce`  |
| 466    | No file  | `7b0bcda2f4ce`  |
| 457    | No file  | `7b0bcda2f4ce`  |
| 452    | No file  | `7b0bcda2f4ce`  |
| 449    | No file  | `7b0bcda2f4ce`  |
| 435    | No file  | `7b0bcda2f4ce`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (9 bytes)

| Offset  | Type | Field         | Notes                                                                   |
| ------- | ---- | ------------- | ----------------------------------------------------------------------- |
| `+0x00` | u32  | map_color     | Region map colour as `0x00rrggbb`. `14ffff` and `100d10` on client 3474 |
| `+0x04` | u8   | unknown_04    | `1` and `0`, one per row                                                |
| `+0x05` | u32  | map_color_dup | Equals `map_color` on every row. See Field Names                        |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Field Names

The file has the colour before and after `unknown_04`. As in
[`siegeinfo.bss`](siegeinfo_bss.md), the colour is there twice because the file stores a map: first the key, then the
record, and the record starts with the same colour. The top byte is `0` on
every row.

## Notes

- Raw bytes on clients 3002 to 3474:
  `50 41 42 52 02 00 00 00 FF FF 14 00 01 FF FF 14 00 10 0D 10 00 00 10 0D 10 00 00 00 00 00 1A 00 00 00 00 00 00 00`
  (38 bytes). The file is not in the archives of clients 794 to 2519.
- `map_color` follows `ui_texture/minimap/area/snowboardcoursemap.bmp.rid`,
  the palette of the snowboard course region map, which lists exactly these
  two colours (`100d10` first) on client 3474; the same holds for the
  region maps of three other tables of this row shape
  ([`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md#field-names)
  Field Names).
- The colours recur in other small tables of this client:
  `FF FF 14` in the 9-byte rows of `hardcorechannelinfo.bss`, and
  `10 0D 10` there, in [`rosewarinfo.bss`](rosewarinfo_bss.md) and in the
  `_Count` row of [`edaniaregioninfo.bss`](edaniaregioninfo_bss.md). Those
  files put the u8 after both copies; this file puts it between them.
- The snowboard menu (`panel_window_snowboard_menu_all_1.luac`, client
  3474) reads each course with `ToClient_GetSnowBoardStaticStatusByIndex`
  and `getKeyRaw()`, `getMode()` (`__eSnowBoardCourseMode_Item` or
  `_Speed`), `getName()` and `getCheckPointCount()`. None of these returns
  a 3-byte value.
- The file is newer than client 1784: no sheet of the version 1784 server
  datasheets has `Snowboard` in its name.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/tables.py`:
  `map_color` as `rrggbb`.

## Open Questions

### The Value of Each Colour

Read as `rrggbb`, the rows are `14ffff` (cyan) with `1` and `100d10` (near
black, the first colour of every region map palette of this row shape) with
`0`. Whether `unknown_04` is a course mode, a course key or a flag is
not known. No client Lua call reads the file.
