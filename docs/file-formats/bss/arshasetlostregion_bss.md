# `arshasetlostregion.bss` Format

## Purpose

The stages of the Arena of Arsha shrinking zone, the game rule the host
turns on with `ToClient_RequestArshaLostRegionMode(true)`
(`panel_window_arsha_func_all`). One row per stage: the stage index, its
time, the centre of the zone, the radius the stage ends at and starts from,
and the skill the zone applies, `41292` 아르샤의 창: 자기장 디버프(초당 -500)
("Arena of Arsha: magnetic field debuff, -500 per second"). On client 3474
the file has 3 stages.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------ | ----- | ------- | --------- |
| 1      | 1554 and later | `arshasetlostregion.bss` | 110   | 3 Row   | 30        |

| Layout | File                     | Known          | Unknown    |
| ------ | ------------------------ | -------------- | ---------- |
| 1      | `arshasetlostregion.bss` | 110 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `efdc5676d96c`  |
| 3561   | Layout 1 | `efdc5676d96c`  |
| 3537   | Layout 1 | `efdc5676d96c`  |
| 3483   | Layout 1 | `efdc5676d96c`  |
| 3482   | Layout 1 | `efdc5676d96c`  |
| 3474   | Layout 1 | `efdc5676d96c`  |
| 3473   | Layout 1 | `efdc5676d96c`  |
| 3464   | Layout 1 | `efdc5676d96c`  |
| 3458   | Layout 1 | `efdc5676d96c`  |
| 3454   | Layout 1 | `efdc5676d96c`  |
| 3444   | Layout 1 | `efdc5676d96c`  |
| 3435   | Layout 1 | `efdc5676d96c`  |
| 3426   | Layout 1 | `efdc5676d96c`  |
| 3418   | Layout 1 | `efdc5676d96c`  |
| 3412   | Layout 1 | `efdc5676d96c`  |
| 3402   | Layout 1 | `efdc5676d96c`  |
| 3396   | Layout 1 | `efdc5676d96c`  |
| 3387   | Layout 1 | `efdc5676d96c`  |
| 3381   | Layout 1 | `efdc5676d96c`  |
| 3373   | Layout 1 | `efdc5676d96c`  |
| 3364   | Layout 1 | `efdc5676d96c`  |
| 3356   | Layout 1 | `efdc5676d96c`  |
| 3349   | Layout 1 | `efdc5676d96c`  |
| 3342   | Layout 1 | `efdc5676d96c`  |
| 3335   | Layout 1 | `efdc5676d96c`  |
| 3326   | Layout 1 | `efdc5676d96c`  |
| 3321   | Layout 1 | `efdc5676d96c`  |
| 3314   | Layout 1 | `efdc5676d96c`  |
| 3303   | Layout 1 | `efdc5676d96c`  |
| 3302   | Layout 1 | `efdc5676d96c`  |
| 3293   | Layout 1 | `efdc5676d96c`  |
| 3283   | Layout 1 | `efdc5676d96c`  |
| 3275   | Layout 1 | `efdc5676d96c`  |
| 3267   | Layout 1 | `efdc5676d96c`  |
| 3258   | Layout 1 | `efdc5676d96c`  |
| 3251   | Layout 1 | `efdc5676d96c`  |
| 3242   | Layout 1 | `efdc5676d96c`  |
| 3235   | Layout 1 | `efdc5676d96c`  |
| 3229   | Layout 1 | `efdc5676d96c`  |
| 3212   | Layout 1 | `efdc5676d96c`  |
| 3203   | Layout 1 | `efdc5676d96c`  |
| 3193   | Layout 1 | `efdc5676d96c`  |
| 3186   | Layout 1 | `efdc5676d96c`  |
| 3177   | Layout 1 | `efdc5676d96c`  |
| 3169   | Layout 1 | `efdc5676d96c`  |
| 3158   | Layout 1 | `efdc5676d96c`  |
| 3151   | Layout 1 | `efdc5676d96c`  |
| 3144   | Layout 1 | `efdc5676d96c`  |
| 3133   | Layout 1 | `efdc5676d96c`  |
| 3125   | Layout 1 | `efdc5676d96c`  |
| 3118   | Layout 1 | `efdc5676d96c`  |
| 3111   | Layout 1 | `efdc5676d96c`  |
| 3103   | Layout 1 | `efdc5676d96c`  |
| 3095   | Layout 1 | `efdc5676d96c`  |
| 3086   | Layout 1 | `efdc5676d96c`  |
| 3072   | Layout 1 | `efdc5676d96c`  |
| 3062   | Layout 1 | `efdc5676d96c`  |
| 3052   | Layout 1 | `efdc5676d96c`  |
| 3045   | Layout 1 | `efdc5676d96c`  |
| 3037   | Layout 1 | `efdc5676d96c`  |
| 3030   | Layout 1 | `efdc5676d96c`  |
| 3021   | Layout 1 | `efdc5676d96c`  |
| 3012   | Layout 1 | `efdc5676d96c`  |
| 3002   | Layout 1 | `efdc5676d96c`  |
| 2995   | Layout 1 | `efdc5676d96c`  |
| 2987   | Layout 1 | `efdc5676d96c`  |
| 2978   | Layout 1 | `efdc5676d96c`  |
| 2970   | Layout 1 | `efdc5676d96c`  |
| 2959   | Layout 1 | `efdc5676d96c`  |
| 2951   | Layout 1 | `efdc5676d96c`  |
| 2942   | Layout 1 | `efdc5676d96c`  |
| 2935   | Layout 1 | `efdc5676d96c`  |
| 2932   | Layout 1 | `efdc5676d96c`  |
| 2923   | Layout 1 | `efdc5676d96c`  |
| 2919   | Layout 1 | `efdc5676d96c`  |
| 2907   | Layout 1 | `efdc5676d96c`  |
| 2900   | Layout 1 | `efdc5676d96c`  |
| 2891   | Layout 1 | `efdc5676d96c`  |
| 2882   | Layout 1 | `efdc5676d96c`  |
| 2872   | Layout 1 | `efdc5676d96c`  |
| 2863   | Layout 1 | `efdc5676d96c`  |
| 2855   | Layout 1 | `efdc5676d96c`  |
| 2849   | Layout 1 | `efdc5676d96c`  |
| 2844   | Layout 1 | `efdc5676d96c`  |
| 2834   | Layout 1 | `efdc5676d96c`  |
| 2825   | Layout 1 | `efdc5676d96c`  |
| 2819   | Layout 1 | `efdc5676d96c`  |
| 2811   | Layout 1 | `efdc5676d96c`  |
| 2803   | Layout 1 | `efdc5676d96c`  |
| 2794   | Layout 1 | `efdc5676d96c`  |
| 2783   | Layout 1 | `efdc5676d96c`  |
| 2774   | Layout 1 | `efdc5676d96c`  |
| 2765   | Layout 1 | `efdc5676d96c`  |
| 2756   | Layout 1 | `efdc5676d96c`  |
| 2750   | Layout 1 | `efdc5676d96c`  |
| 2743   | Layout 1 | `efdc5676d96c`  |
| 2736   | Layout 1 | `efdc5676d96c`  |
| 2726   | Layout 1 | `efdc5676d96c`  |
| 2717   | Layout 1 | `efdc5676d96c`  |
| 2709   | Layout 1 | `efdc5676d96c`  |
| 2703   | Layout 1 | `efdc5676d96c`  |
| 2695   | Layout 1 | `efdc5676d96c`  |
| 2684   | Layout 1 | `efdc5676d96c`  |
| 2672   | Layout 1 | `efdc5676d96c`  |
| 2665   | Layout 1 | `efdc5676d96c`  |
| 2657   | Layout 1 | `efdc5676d96c`  |
| 2649   | Layout 1 | `efdc5676d96c`  |
| 2644   | Layout 1 | `efdc5676d96c`  |
| 2637   | Layout 1 | `efdc5676d96c`  |
| 2629   | Layout 1 | `efdc5676d96c`  |
| 2619   | Layout 1 | `efdc5676d96c`  |
| 2612   | Layout 1 | `efdc5676d96c`  |
| 2606   | Layout 1 | `efdc5676d96c`  |
| 2602   | Layout 1 | `efdc5676d96c`  |
| 2601   | Layout 1 | `efdc5676d96c`  |
| 2592   | Layout 1 | `efdc5676d96c`  |
| 2583   | Layout 1 | `efdc5676d96c`  |
| 2575   | Layout 1 | `efdc5676d96c`  |
| 2567   | Layout 1 | `efdc5676d96c`  |
| 2560   | Layout 1 | `efdc5676d96c`  |
| 2553   | Layout 1 | `efdc5676d96c`  |
| 2545   | Layout 1 | `efdc5676d96c`  |
| 2538   | Layout 1 | `efdc5676d96c`  |
| 2529   | Layout 1 | `efdc5676d96c`  |
| 2519   | Layout 1 | `efdc5676d96c`  |
| 2513   | Layout 1 | `efdc5676d96c`  |
| 2510   | Layout 1 | `efdc5676d96c`  |
| 2507   | Layout 1 | `efdc5676d96c`  |
| 2503   | Layout 1 | `efdc5676d96c`  |
| 2498   | Layout 1 | `efdc5676d96c`  |
| 2492   | Layout 1 | `efdc5676d96c`  |
| 2487   | Layout 1 | `efdc5676d96c`  |
| 2480   | Layout 1 | `efdc5676d96c`  |
| 2474   | Layout 1 | `efdc5676d96c`  |
| 2468   | Layout 1 | `efdc5676d96c`  |
| 2460   | Layout 1 | `efdc5676d96c`  |
| 2453   | Layout 1 | `efdc5676d96c`  |
| 2444   | Layout 1 | `efdc5676d96c`  |
| 2438   | Layout 1 | `efdc5676d96c`  |
| 2434   | Layout 1 | `efdc5676d96c`  |
| 2429   | Layout 1 | `efdc5676d96c`  |
| 2421   | Layout 1 | `efdc5676d96c`  |
| 2414   | Layout 1 | `efdc5676d96c`  |
| 2407   | Layout 1 | `efdc5676d96c`  |
| 2401   | Layout 1 | `efdc5676d96c`  |
| 2397   | Layout 1 | `efdc5676d96c`  |
| 2393   | Layout 1 | `efdc5676d96c`  |
| 2384   | Layout 1 | `efdc5676d96c`  |
| 2378   | Layout 1 | `efdc5676d96c`  |
| 2372   | Layout 1 | `efdc5676d96c`  |
| 2358   | Layout 1 | `efdc5676d96c`  |
| 2352   | Layout 1 | `efdc5676d96c`  |
| 2347   | Layout 1 | `efdc5676d96c`  |
| 2343   | Layout 1 | `efdc5676d96c`  |
| 2335   | Layout 1 | `efdc5676d96c`  |
| 2327   | Layout 1 | `efdc5676d96c`  |
| 2324   | Layout 1 | `efdc5676d96c`  |
| 2319   | Layout 1 | `efdc5676d96c`  |
| 2313   | Layout 1 | `efdc5676d96c`  |
| 2308   | Layout 1 | `efdc5676d96c`  |
| 2302   | Layout 1 | `efdc5676d96c`  |
| 2295   | Layout 1 | `efdc5676d96c`  |
| 2290   | Layout 1 | `efdc5676d96c`  |
| 2284   | Layout 1 | `efdc5676d96c`  |
| 2276   | Layout 1 | `efdc5676d96c`  |
| 2269   | Layout 1 | `efdc5676d96c`  |
| 2259   | Layout 1 | `efdc5676d96c`  |
| 2250   | Layout 1 | `efdc5676d96c`  |
| 2243   | Layout 1 | `efdc5676d96c`  |
| 2235   | Layout 1 | `efdc5676d96c`  |
| 2229   | Layout 1 | `efdc5676d96c`  |
| 2224   | Layout 1 | `efdc5676d96c`  |
| 2218   | Layout 1 | `efdc5676d96c`  |
| 2215   | Layout 1 | `efdc5676d96c`  |
| 2207   | Layout 1 | `efdc5676d96c`  |
| 2203   | Layout 1 | `efdc5676d96c`  |
| 2196   | Layout 1 | `efdc5676d96c`  |
| 2192   | Layout 1 | `efdc5676d96c`  |
| 2189   | Layout 1 | `efdc5676d96c`  |
| 2183   | Layout 1 | `efdc5676d96c`  |
| 2179   | Layout 1 | `efdc5676d96c`  |
| 2171   | Layout 1 | `efdc5676d96c`  |
| 2163   | Layout 1 | `efdc5676d96c`  |
| 2156   | Layout 1 | `efdc5676d96c`  |
| 2151   | Layout 1 | `efdc5676d96c`  |
| 2147   | Layout 1 | `efdc5676d96c`  |
| 2142   | Layout 1 | `efdc5676d96c`  |
| 2138   | Layout 1 | `efdc5676d96c`  |
| 2134   | Layout 1 | `efdc5676d96c`  |
| 2130   | Layout 1 | `efdc5676d96c`  |
| 2122   | Layout 1 | `efdc5676d96c`  |
| 2107   | Layout 1 | `efdc5676d96c`  |
| 2098   | Layout 1 | `efdc5676d96c`  |
| 2089   | Layout 1 | `efdc5676d96c`  |
| 2081   | Layout 1 | `efdc5676d96c`  |
| 2073   | Layout 1 | `efdc5676d96c`  |
| 2067   | Layout 1 | `efdc5676d96c`  |
| 2063   | Layout 1 | `efdc5676d96c`  |
| 2059   | Layout 1 | `efdc5676d96c`  |
| 2052   | Layout 1 | `efdc5676d96c`  |
| 2044   | Layout 1 | `efdc5676d96c`  |
| 2039   | Layout 1 | `efdc5676d96c`  |
| 2032   | Layout 1 | `efdc5676d96c`  |
| 2025   | Layout 1 | `efdc5676d96c`  |
| 2011   | Layout 1 | `efdc5676d96c`  |
| 2005   | Layout 1 | `efdc5676d96c`  |
| 2000   | Layout 1 | `efdc5676d96c`  |
| 1996   | Layout 1 | `efdc5676d96c`  |
| 1991   | Layout 1 | `efdc5676d96c`  |
| 1985   | Layout 1 | `efdc5676d96c`  |
| 1980   | Layout 1 | `efdc5676d96c`  |
| 1969   | Layout 1 | `efdc5676d96c`  |
| 1964   | Layout 1 | `efdc5676d96c`  |
| 1958   | Layout 1 | `efdc5676d96c`  |
| 1950   | Layout 1 | `efdc5676d96c`  |
| 1945   | Layout 1 | `efdc5676d96c`  |
| 1937   | Layout 1 | `efdc5676d96c`  |
| 1933   | Layout 1 | `efdc5676d96c`  |
| 1927   | Layout 1 | `efdc5676d96c`  |
| 1921   | Layout 1 | `efdc5676d96c`  |
| 1914   | Layout 1 | `efdc5676d96c`  |
| 1908   | Layout 1 | `efdc5676d96c`  |
| 1897   | Layout 1 | `efdc5676d96c`  |
| 1892   | Layout 1 | `efdc5676d96c`  |
| 1886   | Layout 1 | `efdc5676d96c`  |
| 1881   | Layout 1 | `efdc5676d96c`  |
| 1871   | Layout 1 | `efdc5676d96c`  |
| 1866   | Layout 1 | `efdc5676d96c`  |
| 1862   | Layout 1 | `efdc5676d96c`  |
| 1854   | Layout 1 | `efdc5676d96c`  |
| 1846   | Layout 1 | `efdc5676d96c`  |
| 1838   | Layout 1 | `efdc5676d96c`  |
| 1832   | Layout 1 | `efdc5676d96c`  |
| 1826   | Layout 1 | `efdc5676d96c`  |
| 1822   | Layout 1 | `efdc5676d96c`  |
| 1818   | Layout 1 | `efdc5676d96c`  |
| 1804   | Layout 1 | `efdc5676d96c`  |
| 1794   | Layout 1 | `efdc5676d96c`  |
| 1790   | Layout 1 | `efdc5676d96c`  |
| 1784   | Layout 1 | `efdc5676d96c`  |
| 1774   | Layout 1 | `efdc5676d96c`  |
| 1771   | Layout 1 | `efdc5676d96c`  |
| 1762   | Layout 1 | `efdc5676d96c`  |
| 1759   | Layout 1 | `efdc5676d96c`  |
| 1754   | Layout 1 | `efdc5676d96c`  |
| 1749   | Layout 1 | `efdc5676d96c`  |
| 1743   | Layout 1 | `efdc5676d96c`  |
| 1737   | Layout 1 | `efdc5676d96c`  |
| 1731   | Layout 1 | `efdc5676d96c`  |
| 1725   | Layout 1 | `efdc5676d96c`  |
| 1717   | Layout 1 | `efdc5676d96c`  |
| 1710   | Layout 1 | `efdc5676d96c`  |
| 1704   | Layout 1 | `efdc5676d96c`  |
| 1698   | Layout 1 | `efdc5676d96c`  |
| 1690   | Layout 1 | `efdc5676d96c`  |
| 1685   | Layout 1 | `efdc5676d96c`  |
| 1680   | Layout 1 | `efdc5676d96c`  |
| 1674   | Layout 1 | `efdc5676d96c`  |
| 1668   | Layout 1 | `efdc5676d96c`  |
| 1659   | Layout 1 | `efdc5676d96c`  |
| 1649   | Layout 1 | `efdc5676d96c`  |
| 1642   | Layout 1 | `efdc5676d96c`  |
| 1636   | Layout 1 | `efdc5676d96c`  |
| 1628   | Layout 1 | `efdc5676d96c`  |
| 1622   | Layout 1 | `efdc5676d96c`  |
| 1614   | Layout 1 | `efdc5676d96c`  |
| 1608   | Layout 1 | `efdc5676d96c`  |
| 1602   | Layout 1 | `efdc5676d96c`  |
| 1598   | Layout 1 | `efdc5676d96c`  |
| 1594   | Layout 1 | `efdc5676d96c`  |
| 1590   | Layout 1 | `efdc5676d96c`  |
| 1587   | Layout 1 | `efdc5676d96c`  |
| 1584   | Layout 1 | `efdc5676d96c`  |
| 1579   | Layout 1 | `efdc5676d96c`  |
| 1572   | Layout 1 | `efdc5676d96c`  |
| 1565   | Layout 1 | `efdc5676d96c`  |
| 1559   | Layout 1 | `efdc5676d96c`  |
| 1554   | Layout 1 | `efdc5676d96c`  |
| 1547   | No file  | `efdc5676d96c`  |
| 1537   | No file  | `efdc5676d96c`  |
| 1529   | No file  | `efdc5676d96c`  |
| 1524   | No file  | `efdc5676d96c`  |
| 1519   | No file  | `efdc5676d96c`  |
| 1509   | No file  | `efdc5676d96c`  |
| 1506   | No file  | `efdc5676d96c`  |
| 1504   | No file  | `efdc5676d96c`  |
| 1500   | No file  | `efdc5676d96c`  |
| 1493   | No file  | `efdc5676d96c`  |
| 1489   | No file  | `efdc5676d96c`  |
| 1485   | No file  | `efdc5676d96c`  |
| 1481   | No file  | `efdc5676d96c`  |
| 1474   | No file  | `efdc5676d96c`  |
| 1466   | No file  | `efdc5676d96c`  |
| 1462   | No file  | `efdc5676d96c`  |
| 1459   | No file  | `efdc5676d96c`  |
| 1453   | No file  | `efdc5676d96c`  |
| 1450   | No file  | `efdc5676d96c`  |
| 1445   | No file  | `efdc5676d96c`  |
| 1439   | No file  | `efdc5676d96c`  |
| 1433   | No file  | `efdc5676d96c`  |
| 1430   | No file  | `efdc5676d96c`  |
| 1426   | No file  | `efdc5676d96c`  |
| 1421   | No file  | `efdc5676d96c`  |
| 1417   | No file  | `efdc5676d96c`  |
| 1416   | No file  | `efdc5676d96c`  |
| 1409   | No file  | `efdc5676d96c`  |
| 1405   | No file  | `efdc5676d96c`  |
| 1401   | No file  | `efdc5676d96c`  |
| 1396   | No file  | `efdc5676d96c`  |
| 1391   | No file  | `efdc5676d96c`  |
| 1390   | No file  | `efdc5676d96c`  |
| 1386   | No file  | `efdc5676d96c`  |
| 1381   | No file  | `efdc5676d96c`  |
| 1379   | No file  | `efdc5676d96c`  |
| 1372   | No file  | `efdc5676d96c`  |
| 1366   | No file  | `efdc5676d96c`  |
| 1364   | No file  | `efdc5676d96c`  |
| 1363   | No file  | `efdc5676d96c`  |
| 1360   | No file  | `efdc5676d96c`  |
| 1358   | No file  | `efdc5676d96c`  |
| 1355   | No file  | `efdc5676d96c`  |
| 1351   | No file  | `efdc5676d96c`  |
| 1348   | No file  | `efdc5676d96c`  |
| 1346   | No file  | `efdc5676d96c`  |
| 1341   | No file  | `efdc5676d96c`  |
| 1340   | No file  | `efdc5676d96c`  |
| 1338   | No file  | `efdc5676d96c`  |
| 1335   | No file  | `efdc5676d96c`  |
| 1333   | No file  | `efdc5676d96c`  |
| 1329   | No file  | `efdc5676d96c`  |
| 1327   | No file  | `efdc5676d96c`  |
| 1324   | No file  | `efdc5676d96c`  |
| 1321   | No file  | `efdc5676d96c`  |
| 1319   | No file  | `efdc5676d96c`  |
| 1318   | No file  | `efdc5676d96c`  |
| 1316   | No file  | `efdc5676d96c`  |
| 1313   | No file  | `efdc5676d96c`  |
| 1311   | No file  | `efdc5676d96c`  |
| 1309   | No file  | `efdc5676d96c`  |
| 1304   | No file  | `efdc5676d96c`  |
| 1292   | No file  | `efdc5676d96c`  |
| 1286   | No file  | `efdc5676d96c`  |
| 1280   | No file  | `efdc5676d96c`  |
| 1276   | No file  | `efdc5676d96c`  |
| 1267   | No file  | `efdc5676d96c`  |
| 1261   | No file  | `efdc5676d96c`  |
| 1256   | No file  | `efdc5676d96c`  |
| 1250   | No file  | `efdc5676d96c`  |
| 1246   | No file  | `efdc5676d96c`  |
| 1239   | No file  | `efdc5676d96c`  |
| 1230   | No file  | `efdc5676d96c`  |
| 1226   | No file  | `efdc5676d96c`  |
| 1220   | No file  | `efdc5676d96c`  |
| 1217   | No file  | `efdc5676d96c`  |
| 1211   | No file  | `efdc5676d96c`  |
| 1210   | No file  | `efdc5676d96c`  |
| 1208   | No file  | `efdc5676d96c`  |
| 1203   | No file  | `efdc5676d96c`  |
| 1197   | No file  | `efdc5676d96c`  |
| 1194   | No file  | `efdc5676d96c`  |
| 1192   | No file  | `efdc5676d96c`  |
| 1187   | No file  | `efdc5676d96c`  |
| 1183   | No file  | `efdc5676d96c`  |
| 1177   | No file  | `efdc5676d96c`  |
| 1173   | No file  | `efdc5676d96c`  |
| 1167   | No file  | `efdc5676d96c`  |
| 1164   | No file  | `efdc5676d96c`  |
| 1156   | No file  | `efdc5676d96c`  |
| 1149   | No file  | `efdc5676d96c`  |
| 1144   | No file  | `efdc5676d96c`  |
| 1137   | No file  | `efdc5676d96c`  |
| 1132   | No file  | `efdc5676d96c`  |
| 1127   | No file  | `efdc5676d96c`  |
| 1122   | No file  | `efdc5676d96c`  |
| 1118   | No file  | `efdc5676d96c`  |
| 1114   | No file  | `efdc5676d96c`  |
| 1109   | No file  | `efdc5676d96c`  |
| 1102   | No file  | `efdc5676d96c`  |
| 1096   | No file  | `efdc5676d96c`  |
| 1088   | No file  | `efdc5676d96c`  |
| 1081   | No file  | `efdc5676d96c`  |
| 1076   | No file  | `efdc5676d96c`  |
| 1069   | No file  | `efdc5676d96c`  |
| 1064   | No file  | `efdc5676d96c`  |
| 1058   | No file  | `efdc5676d96c`  |
| 1051   | No file  | `efdc5676d96c`  |
| 1044   | No file  | `efdc5676d96c`  |
| 1036   | No file  | `efdc5676d96c`  |
| 1026   | No file  | `efdc5676d96c`  |
| 1016   | No file  | `efdc5676d96c`  |
| 1009   | No file  | `efdc5676d96c`  |
| 1005   | No file  | `efdc5676d96c`  |
| 1000   | No file  | `efdc5676d96c`  |
| 998    | No file  | `efdc5676d96c`  |
| 990    | No file  | `efdc5676d96c`  |
| 979    | No file  | `efdc5676d96c`  |
| 972    | No file  | `efdc5676d96c`  |
| 963    | No file  | `efdc5676d96c`  |
| 955    | No file  | `efdc5676d96c`  |
| 946    | No file  | `efdc5676d96c`  |
| 938    | No file  | `efdc5676d96c`  |
| 927    | No file  | `efdc5676d96c`  |
| 911    | No file  | `efdc5676d96c`  |
| 904    | No file  | `efdc5676d96c`  |
| 899    | No file  | `efdc5676d96c`  |
| 894    | No file  | `efdc5676d96c`  |
| 885    | No file  | `efdc5676d96c`  |
| 879    | No file  | `efdc5676d96c`  |
| 872    | No file  | `efdc5676d96c`  |
| 864    | No file  | `efdc5676d96c`  |
| 855    | No file  | `efdc5676d96c`  |
| 853    | No file  | `efdc5676d96c`  |
| 845    | No file  | `efdc5676d96c`  |
| 837    | No file  | `efdc5676d96c`  |
| 829    | No file  | `efdc5676d96c`  |
| 822    | No file  | `efdc5676d96c`  |
| 814    | No file  | `efdc5676d96c`  |
| 805    | No file  | `efdc5676d96c`  |
| 794    | No file  | `efdc5676d96c`  |
| 787    | No file  | `efdc5676d96c`  |
| 780    | No file  | `efdc5676d96c`  |
| 771    | No file  | `efdc5676d96c`  |
| 760    | No file  | `efdc5676d96c`  |
| 748    | No file  | `efdc5676d96c`  |
| 741    | No file  | `efdc5676d96c`  |
| 736    | No file  | `efdc5676d96c`  |
| 731    | No file  | `efdc5676d96c`  |
| 723    | No file  | `efdc5676d96c`  |
| 711    | No file  | `efdc5676d96c`  |
| 707    | No file  | `efdc5676d96c`  |
| 697    | No file  | `efdc5676d96c`  |
| 689    | No file  | `efdc5676d96c`  |
| 683    | No file  | `efdc5676d96c`  |
| 678    | No file  | `efdc5676d96c`  |
| 670    | No file  | `efdc5676d96c`  |
| 661    | No file  | `efdc5676d96c`  |
| 656    | No file  | `efdc5676d96c`  |
| 652    | No file  | `efdc5676d96c`  |
| 643    | No file  | `efdc5676d96c`  |
| 637    | No file  | `efdc5676d96c`  |
| 630    | No file  | `efdc5676d96c`  |
| 627    | No file  | `efdc5676d96c`  |
| 621    | No file  | `efdc5676d96c`  |
| 617    | No file  | `efdc5676d96c`  |
| 615    | No file  | `efdc5676d96c`  |
| 606    | No file  | `efdc5676d96c`  |
| 599    | No file  | `efdc5676d96c`  |
| 592    | No file  | `efdc5676d96c`  |
| 586    | No file  | `efdc5676d96c`  |
| 577    | No file  | `efdc5676d96c`  |
| 569    | No file  | `efdc5676d96c`  |
| 561    | No file  | `efdc5676d96c`  |
| 554    | No file  | `efdc5676d96c`  |
| 542    | No file  | `efdc5676d96c`  |
| 532    | No file  | `efdc5676d96c`  |
| 531    | No file  | `efdc5676d96c`  |
| 526    | No file  | `efdc5676d96c`  |
| 521    | No file  | `efdc5676d96c`  |
| 517    | No file  | `efdc5676d96c`  |
| 510    | No file  | `efdc5676d96c`  |
| 508    | No file  | `efdc5676d96c`  |
| 504    | No file  | `efdc5676d96c`  |
| 497    | No file  | `efdc5676d96c`  |
| 491    | No file  | `efdc5676d96c`  |
| 485    | No file  | `efdc5676d96c`  |
| 478    | No file  | `efdc5676d96c`  |
| 472    | No file  | `efdc5676d96c`  |
| 466    | No file  | `efdc5676d96c`  |
| 457    | No file  | `efdc5676d96c`  |
| 452    | No file  | `efdc5676d96c`  |
| 449    | No file  | `efdc5676d96c`  |
| 435    | No file  | `efdc5676d96c`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone; the skill's Korean name comes from
the `skilltype.dbss` lookup index the app loads at start.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of stages                              |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (30 bytes)

| Offset  | Type   | Field           | Notes                                                                                  |
| ------- | ------ | --------------- | -------------------------------------------------------------------------------------- |
| `+0x00` | u32    | index           | Stage, `1` to `3`. See Field Names                                                     |
| `+0x04` | u32    | set_time        | `170`, `120`, `60` by stage, see Open Questions                                        |
| `+0x08` | f32[3] | position        | Centre of the zone as x, y, z in world units, `183634`, `-5063`, `404400` on every row |
| `+0x14` | f32    | min_radius      | `4600`, `2100`, `1100` by stage, the next stage's `max_radius`                         |
| `+0x18` | f32    | max_radius      | `9000`, `4600`, `2100` by stage                                                        |
| `+0x1C` | u16    | debuff_skill_no | `skilltype.dbss` skill number, `41292` on every row. The handler shows its Korean name |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Field Names

The names are columns of the `SpearOfArsha` sheet of the version 1784 server
datasheets: `Index`, `SetTime`, `PositionX`, `PositionY`, `PositionZ`,
`MinRadius`, `MaxRadius` and `DebuffSkillNo`. All 3 rows equal the client
1784 file. The sheet's `MinToMaxRadiusTime` (`8`) is not in the file.
`41292` is also a `buff.dbss` key (Morning Sun: AP -200), which does not fit
the zone.

## Notes

- The file is 110 bytes and the same on every client from 1554 to 3561.
- Each stage starts at the radius the previous one ended at (9000 to 4600,
  4600 to 2100, 2100 to 1100). `test_pvp_tables.py` checks that chain.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the shared layout table in `_bss/pabr_values/pvp_tables.py`.

## Open Questions

### Stage Time

What `set_time` measures. `170`, `120` and `60` fall by stage, which fits
the seconds a stage lasts or the time before the zone shrinks. No Lua reads
the value.
