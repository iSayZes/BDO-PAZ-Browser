# `fuelinsertstaticstatus.bss` Format

## Purpose

The fuel a character takes: per character the fuel items and how much each
adds. The one row is the [Guild] Blackstone Drill. Clients 1565 to 1804 ship
the file with no rows, and it is gone from client 3464.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                         | Bytes | Records                       | Row bytes |
| ------ | -------------- | ---------------------------- | ----- | ----------------------------- | --------- |
| 1      | 1565 and later | `fuelinsertstaticstatus.bss` | 38    | 1 Fuel, 1 Row, 1 String Table | 12        |

| Layout | File                         | Known         | Unknown    |
| ------ | ---------------------------- | ------------- | ---------- |
| 1      | `fuelinsertstaticstatus.bss` | 38 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `1db3b26f75c2`  |
| 3561   | No file  | `1db3b26f75c2`  |
| 3537   | No file  | `1db3b26f75c2`  |
| 3483   | No file  | `1db3b26f75c2`  |
| 3482   | No file  | `1db3b26f75c2`  |
| 3474   | No file  | `1db3b26f75c2`  |
| 3473   | No file  | `1db3b26f75c2`  |
| 3464   | No file  | `1db3b26f75c2`  |
| 3458   | Layout 1 | `1db3b26f75c2`  |
| 3454   | Layout 1 | `1db3b26f75c2`  |
| 3444   | Layout 1 | `1db3b26f75c2`  |
| 3435   | Layout 1 | `1db3b26f75c2`  |
| 3426   | Layout 1 | `1db3b26f75c2`  |
| 3418   | Layout 1 | `1db3b26f75c2`  |
| 3412   | Layout 1 | `1db3b26f75c2`  |
| 3402   | Layout 1 | `1db3b26f75c2`  |
| 3396   | Layout 1 | `1db3b26f75c2`  |
| 3387   | Layout 1 | `1db3b26f75c2`  |
| 3381   | Layout 1 | `1db3b26f75c2`  |
| 3373   | Layout 1 | `1db3b26f75c2`  |
| 3364   | Layout 1 | `1db3b26f75c2`  |
| 3356   | Layout 1 | `1db3b26f75c2`  |
| 3349   | Layout 1 | `1db3b26f75c2`  |
| 3342   | Layout 1 | `1db3b26f75c2`  |
| 3335   | Layout 1 | `1db3b26f75c2`  |
| 3326   | Layout 1 | `1db3b26f75c2`  |
| 3321   | Layout 1 | `1db3b26f75c2`  |
| 3314   | Layout 1 | `1db3b26f75c2`  |
| 3303   | Layout 1 | `1db3b26f75c2`  |
| 3302   | Layout 1 | `1db3b26f75c2`  |
| 3293   | Layout 1 | `1db3b26f75c2`  |
| 3283   | Layout 1 | `1db3b26f75c2`  |
| 3275   | Layout 1 | `1db3b26f75c2`  |
| 3267   | Layout 1 | `1db3b26f75c2`  |
| 3258   | Layout 1 | `1db3b26f75c2`  |
| 3251   | Layout 1 | `1db3b26f75c2`  |
| 3242   | Layout 1 | `1db3b26f75c2`  |
| 3235   | Layout 1 | `1db3b26f75c2`  |
| 3229   | Layout 1 | `1db3b26f75c2`  |
| 3212   | Layout 1 | `1db3b26f75c2`  |
| 3203   | Layout 1 | `1db3b26f75c2`  |
| 3193   | Layout 1 | `1db3b26f75c2`  |
| 3186   | Layout 1 | `1db3b26f75c2`  |
| 3177   | Layout 1 | `1db3b26f75c2`  |
| 3169   | Layout 1 | `1db3b26f75c2`  |
| 3158   | Layout 1 | `1db3b26f75c2`  |
| 3151   | Layout 1 | `1db3b26f75c2`  |
| 3144   | Layout 1 | `1db3b26f75c2`  |
| 3133   | Layout 1 | `1db3b26f75c2`  |
| 3125   | Layout 1 | `1db3b26f75c2`  |
| 3118   | Layout 1 | `1db3b26f75c2`  |
| 3111   | Layout 1 | `1db3b26f75c2`  |
| 3103   | Layout 1 | `1db3b26f75c2`  |
| 3095   | Layout 1 | `1db3b26f75c2`  |
| 3086   | Layout 1 | `1db3b26f75c2`  |
| 3072   | Layout 1 | `1db3b26f75c2`  |
| 3062   | Layout 1 | `1db3b26f75c2`  |
| 3052   | Layout 1 | `1db3b26f75c2`  |
| 3045   | Layout 1 | `1db3b26f75c2`  |
| 3037   | Layout 1 | `1db3b26f75c2`  |
| 3030   | Layout 1 | `1db3b26f75c2`  |
| 3021   | Layout 1 | `1db3b26f75c2`  |
| 3012   | Layout 1 | `1db3b26f75c2`  |
| 3002   | Layout 1 | `1db3b26f75c2`  |
| 2995   | Layout 1 | `1db3b26f75c2`  |
| 2987   | Layout 1 | `1db3b26f75c2`  |
| 2978   | Layout 1 | `1db3b26f75c2`  |
| 2970   | Layout 1 | `1db3b26f75c2`  |
| 2959   | Layout 1 | `1db3b26f75c2`  |
| 2951   | Layout 1 | `1db3b26f75c2`  |
| 2942   | Layout 1 | `1db3b26f75c2`  |
| 2935   | Layout 1 | `1db3b26f75c2`  |
| 2932   | Layout 1 | `1db3b26f75c2`  |
| 2923   | Layout 1 | `1db3b26f75c2`  |
| 2919   | Layout 1 | `1db3b26f75c2`  |
| 2907   | Layout 1 | `1db3b26f75c2`  |
| 2900   | Layout 1 | `1db3b26f75c2`  |
| 2891   | Layout 1 | `1db3b26f75c2`  |
| 2882   | Layout 1 | `1db3b26f75c2`  |
| 2872   | Layout 1 | `1db3b26f75c2`  |
| 2863   | Layout 1 | `1db3b26f75c2`  |
| 2855   | Layout 1 | `1db3b26f75c2`  |
| 2849   | Layout 1 | `1db3b26f75c2`  |
| 2844   | Layout 1 | `1db3b26f75c2`  |
| 2834   | Layout 1 | `1db3b26f75c2`  |
| 2825   | Layout 1 | `1db3b26f75c2`  |
| 2819   | Layout 1 | `1db3b26f75c2`  |
| 2811   | Layout 1 | `1db3b26f75c2`  |
| 2803   | Layout 1 | `1db3b26f75c2`  |
| 2794   | Layout 1 | `1db3b26f75c2`  |
| 2783   | Layout 1 | `1db3b26f75c2`  |
| 2774   | Layout 1 | `1db3b26f75c2`  |
| 2765   | Layout 1 | `1db3b26f75c2`  |
| 2756   | Layout 1 | `1db3b26f75c2`  |
| 2750   | Layout 1 | `1db3b26f75c2`  |
| 2743   | Layout 1 | `1db3b26f75c2`  |
| 2736   | Layout 1 | `1db3b26f75c2`  |
| 2726   | Layout 1 | `1db3b26f75c2`  |
| 2717   | Layout 1 | `1db3b26f75c2`  |
| 2709   | Layout 1 | `1db3b26f75c2`  |
| 2703   | Layout 1 | `1db3b26f75c2`  |
| 2695   | Layout 1 | `1db3b26f75c2`  |
| 2684   | Layout 1 | `1db3b26f75c2`  |
| 2672   | Layout 1 | `1db3b26f75c2`  |
| 2665   | Layout 1 | `1db3b26f75c2`  |
| 2657   | Layout 1 | `1db3b26f75c2`  |
| 2649   | Layout 1 | `1db3b26f75c2`  |
| 2644   | Layout 1 | `1db3b26f75c2`  |
| 2637   | Layout 1 | `1db3b26f75c2`  |
| 2629   | Layout 1 | `1db3b26f75c2`  |
| 2619   | Layout 1 | `1db3b26f75c2`  |
| 2612   | Layout 1 | `1db3b26f75c2`  |
| 2606   | Layout 1 | `1db3b26f75c2`  |
| 2602   | Layout 1 | `1db3b26f75c2`  |
| 2601   | Layout 1 | `1db3b26f75c2`  |
| 2592   | Layout 1 | `1db3b26f75c2`  |
| 2583   | Layout 1 | `1db3b26f75c2`  |
| 2575   | Layout 1 | `1db3b26f75c2`  |
| 2567   | Layout 1 | `1db3b26f75c2`  |
| 2560   | Layout 1 | `1db3b26f75c2`  |
| 2553   | Layout 1 | `1db3b26f75c2`  |
| 2545   | Layout 1 | `1db3b26f75c2`  |
| 2538   | Layout 1 | `1db3b26f75c2`  |
| 2529   | Layout 1 | `1db3b26f75c2`  |
| 2519   | Layout 1 | `1db3b26f75c2`  |
| 2513   | Layout 1 | `1db3b26f75c2`  |
| 2510   | Layout 1 | `1db3b26f75c2`  |
| 2507   | Layout 1 | `1db3b26f75c2`  |
| 2503   | Layout 1 | `1db3b26f75c2`  |
| 2498   | Layout 1 | `1db3b26f75c2`  |
| 2492   | Layout 1 | `1db3b26f75c2`  |
| 2487   | Layout 1 | `1db3b26f75c2`  |
| 2480   | Layout 1 | `1db3b26f75c2`  |
| 2474   | Layout 1 | `1db3b26f75c2`  |
| 2468   | Layout 1 | `1db3b26f75c2`  |
| 2460   | Layout 1 | `1db3b26f75c2`  |
| 2453   | Layout 1 | `1db3b26f75c2`  |
| 2444   | Layout 1 | `1db3b26f75c2`  |
| 2438   | Layout 1 | `1db3b26f75c2`  |
| 2434   | Layout 1 | `1db3b26f75c2`  |
| 2429   | Layout 1 | `1db3b26f75c2`  |
| 2421   | Layout 1 | `1db3b26f75c2`  |
| 2414   | Layout 1 | `1db3b26f75c2`  |
| 2407   | Layout 1 | `1db3b26f75c2`  |
| 2401   | Layout 1 | `1db3b26f75c2`  |
| 2397   | Layout 1 | `1db3b26f75c2`  |
| 2393   | Layout 1 | `1db3b26f75c2`  |
| 2384   | Layout 1 | `1db3b26f75c2`  |
| 2378   | Layout 1 | `1db3b26f75c2`  |
| 2372   | Layout 1 | `1db3b26f75c2`  |
| 2358   | Layout 1 | `1db3b26f75c2`  |
| 2352   | Layout 1 | `1db3b26f75c2`  |
| 2347   | Layout 1 | `1db3b26f75c2`  |
| 2343   | Layout 1 | `1db3b26f75c2`  |
| 2335   | Layout 1 | `1db3b26f75c2`  |
| 2327   | Layout 1 | `1db3b26f75c2`  |
| 2324   | Layout 1 | `1db3b26f75c2`  |
| 2319   | Layout 1 | `1db3b26f75c2`  |
| 2313   | Layout 1 | `1db3b26f75c2`  |
| 2308   | Layout 1 | `1db3b26f75c2`  |
| 2302   | Layout 1 | `1db3b26f75c2`  |
| 2295   | Layout 1 | `1db3b26f75c2`  |
| 2290   | Layout 1 | `1db3b26f75c2`  |
| 2284   | Layout 1 | `1db3b26f75c2`  |
| 2276   | Layout 1 | `1db3b26f75c2`  |
| 2269   | Layout 1 | `1db3b26f75c2`  |
| 2259   | Layout 1 | `1db3b26f75c2`  |
| 2250   | Layout 1 | `1db3b26f75c2`  |
| 2243   | Layout 1 | `1db3b26f75c2`  |
| 2235   | Layout 1 | `1db3b26f75c2`  |
| 2229   | Layout 1 | `1db3b26f75c2`  |
| 2224   | Layout 1 | `1db3b26f75c2`  |
| 2218   | Layout 1 | `1db3b26f75c2`  |
| 2215   | Layout 1 | `1db3b26f75c2`  |
| 2207   | Layout 1 | `1db3b26f75c2`  |
| 2203   | Layout 1 | `1db3b26f75c2`  |
| 2196   | Layout 1 | `1db3b26f75c2`  |
| 2192   | Layout 1 | `1db3b26f75c2`  |
| 2189   | Layout 1 | `1db3b26f75c2`  |
| 2183   | Layout 1 | `1db3b26f75c2`  |
| 2179   | Layout 1 | `1db3b26f75c2`  |
| 2171   | Layout 1 | `1db3b26f75c2`  |
| 2163   | Layout 1 | `1db3b26f75c2`  |
| 2156   | Layout 1 | `1db3b26f75c2`  |
| 2151   | Layout 1 | `1db3b26f75c2`  |
| 2147   | Layout 1 | `1db3b26f75c2`  |
| 2142   | Layout 1 | `1db3b26f75c2`  |
| 2138   | Layout 1 | `1db3b26f75c2`  |
| 2134   | Layout 1 | `1db3b26f75c2`  |
| 2130   | Layout 1 | `1db3b26f75c2`  |
| 2122   | Layout 1 | `1db3b26f75c2`  |
| 2107   | Layout 1 | `1db3b26f75c2`  |
| 2098   | Layout 1 | `1db3b26f75c2`  |
| 2089   | Layout 1 | `1db3b26f75c2`  |
| 2081   | Layout 1 | `1db3b26f75c2`  |
| 2073   | Layout 1 | `1db3b26f75c2`  |
| 2067   | Layout 1 | `1db3b26f75c2`  |
| 2063   | Layout 1 | `1db3b26f75c2`  |
| 2059   | Layout 1 | `1db3b26f75c2`  |
| 2052   | Layout 1 | `1db3b26f75c2`  |
| 2044   | Layout 1 | `1db3b26f75c2`  |
| 2039   | Layout 1 | `1db3b26f75c2`  |
| 2032   | Layout 1 | `1db3b26f75c2`  |
| 2025   | Layout 1 | `1db3b26f75c2`  |
| 2011   | Layout 1 | `1db3b26f75c2`  |
| 2005   | Layout 1 | `1db3b26f75c2`  |
| 2000   | Layout 1 | `1db3b26f75c2`  |
| 1996   | Layout 1 | `1db3b26f75c2`  |
| 1991   | Layout 1 | `1db3b26f75c2`  |
| 1985   | Layout 1 | `1db3b26f75c2`  |
| 1980   | Layout 1 | `1db3b26f75c2`  |
| 1969   | Layout 1 | `1db3b26f75c2`  |
| 1964   | Layout 1 | `1db3b26f75c2`  |
| 1958   | Layout 1 | `1db3b26f75c2`  |
| 1950   | Layout 1 | `1db3b26f75c2`  |
| 1945   | Layout 1 | `1db3b26f75c2`  |
| 1937   | Layout 1 | `1db3b26f75c2`  |
| 1933   | Layout 1 | `1db3b26f75c2`  |
| 1927   | Layout 1 | `1db3b26f75c2`  |
| 1921   | Layout 1 | `1db3b26f75c2`  |
| 1914   | Layout 1 | `1db3b26f75c2`  |
| 1908   | Layout 1 | `1db3b26f75c2`  |
| 1897   | Layout 1 | `1db3b26f75c2`  |
| 1892   | Layout 1 | `1db3b26f75c2`  |
| 1886   | Layout 1 | `1db3b26f75c2`  |
| 1881   | Layout 1 | `1db3b26f75c2`  |
| 1871   | Layout 1 | `1db3b26f75c2`  |
| 1866   | Layout 1 | `1db3b26f75c2`  |
| 1862   | Layout 1 | `1db3b26f75c2`  |
| 1854   | Layout 1 | `1db3b26f75c2`  |
| 1846   | Layout 1 | `1db3b26f75c2`  |
| 1838   | Layout 1 | `1db3b26f75c2`  |
| 1832   | Layout 1 | `1db3b26f75c2`  |
| 1826   | Layout 1 | `1db3b26f75c2`  |
| 1822   | Layout 1 | `1db3b26f75c2`  |
| 1818   | Layout 1 | `1db3b26f75c2`  |
| 1804   | Layout 1 | `1db3b26f75c2`  |
| 1794   | Layout 1 | `1db3b26f75c2`  |
| 1790   | Layout 1 | `1db3b26f75c2`  |
| 1784   | Layout 1 | `1db3b26f75c2`  |
| 1774   | Layout 1 | `1db3b26f75c2`  |
| 1771   | Layout 1 | `1db3b26f75c2`  |
| 1762   | Layout 1 | `1db3b26f75c2`  |
| 1759   | Layout 1 | `1db3b26f75c2`  |
| 1754   | Layout 1 | `1db3b26f75c2`  |
| 1749   | Layout 1 | `1db3b26f75c2`  |
| 1743   | Layout 1 | `1db3b26f75c2`  |
| 1737   | Layout 1 | `1db3b26f75c2`  |
| 1731   | Layout 1 | `1db3b26f75c2`  |
| 1725   | Layout 1 | `1db3b26f75c2`  |
| 1717   | Layout 1 | `1db3b26f75c2`  |
| 1710   | Layout 1 | `1db3b26f75c2`  |
| 1704   | Layout 1 | `1db3b26f75c2`  |
| 1698   | Layout 1 | `1db3b26f75c2`  |
| 1690   | Layout 1 | `1db3b26f75c2`  |
| 1685   | Layout 1 | `1db3b26f75c2`  |
| 1680   | Layout 1 | `1db3b26f75c2`  |
| 1674   | Layout 1 | `1db3b26f75c2`  |
| 1668   | Layout 1 | `1db3b26f75c2`  |
| 1659   | Layout 1 | `1db3b26f75c2`  |
| 1649   | Layout 1 | `1db3b26f75c2`  |
| 1642   | Layout 1 | `1db3b26f75c2`  |
| 1636   | Layout 1 | `1db3b26f75c2`  |
| 1628   | Layout 1 | `1db3b26f75c2`  |
| 1622   | Layout 1 | `1db3b26f75c2`  |
| 1614   | Layout 1 | `1db3b26f75c2`  |
| 1608   | Layout 1 | `1db3b26f75c2`  |
| 1602   | Layout 1 | `1db3b26f75c2`  |
| 1598   | Layout 1 | `1db3b26f75c2`  |
| 1594   | Layout 1 | `1db3b26f75c2`  |
| 1590   | Layout 1 | `1db3b26f75c2`  |
| 1587   | Layout 1 | `1db3b26f75c2`  |
| 1584   | Layout 1 | `1db3b26f75c2`  |
| 1579   | Layout 1 | `1db3b26f75c2`  |
| 1572   | Layout 1 | `1db3b26f75c2`  |
| 1565   | Layout 1 | `1db3b26f75c2`  |
| 1559   | No file  | `1db3b26f75c2`  |
| 1554   | No file  | `1db3b26f75c2`  |
| 1547   | No file  | `1db3b26f75c2`  |
| 1537   | No file  | `1db3b26f75c2`  |
| 1529   | No file  | `1db3b26f75c2`  |
| 1524   | No file  | `1db3b26f75c2`  |
| 1519   | No file  | `1db3b26f75c2`  |
| 1509   | No file  | `1db3b26f75c2`  |
| 1506   | No file  | `1db3b26f75c2`  |
| 1504   | No file  | `1db3b26f75c2`  |
| 1500   | No file  | `1db3b26f75c2`  |
| 1493   | No file  | `1db3b26f75c2`  |
| 1489   | No file  | `1db3b26f75c2`  |
| 1485   | No file  | `1db3b26f75c2`  |
| 1481   | No file  | `1db3b26f75c2`  |
| 1474   | No file  | `1db3b26f75c2`  |
| 1466   | No file  | `1db3b26f75c2`  |
| 1462   | No file  | `1db3b26f75c2`  |
| 1459   | No file  | `1db3b26f75c2`  |
| 1453   | No file  | `1db3b26f75c2`  |
| 1450   | No file  | `1db3b26f75c2`  |
| 1445   | No file  | `1db3b26f75c2`  |
| 1439   | No file  | `1db3b26f75c2`  |
| 1433   | No file  | `1db3b26f75c2`  |
| 1430   | No file  | `1db3b26f75c2`  |
| 1426   | No file  | `1db3b26f75c2`  |
| 1421   | No file  | `1db3b26f75c2`  |
| 1417   | No file  | `1db3b26f75c2`  |
| 1416   | No file  | `1db3b26f75c2`  |
| 1409   | No file  | `1db3b26f75c2`  |
| 1405   | No file  | `1db3b26f75c2`  |
| 1401   | No file  | `1db3b26f75c2`  |
| 1396   | No file  | `1db3b26f75c2`  |
| 1391   | No file  | `1db3b26f75c2`  |
| 1390   | No file  | `1db3b26f75c2`  |
| 1386   | No file  | `1db3b26f75c2`  |
| 1381   | No file  | `1db3b26f75c2`  |
| 1379   | No file  | `1db3b26f75c2`  |
| 1372   | No file  | `1db3b26f75c2`  |
| 1366   | No file  | `1db3b26f75c2`  |
| 1364   | No file  | `1db3b26f75c2`  |
| 1363   | No file  | `1db3b26f75c2`  |
| 1360   | No file  | `1db3b26f75c2`  |
| 1358   | No file  | `1db3b26f75c2`  |
| 1355   | No file  | `1db3b26f75c2`  |
| 1351   | No file  | `1db3b26f75c2`  |
| 1348   | No file  | `1db3b26f75c2`  |
| 1346   | No file  | `1db3b26f75c2`  |
| 1341   | No file  | `1db3b26f75c2`  |
| 1340   | No file  | `1db3b26f75c2`  |
| 1338   | No file  | `1db3b26f75c2`  |
| 1335   | No file  | `1db3b26f75c2`  |
| 1333   | No file  | `1db3b26f75c2`  |
| 1329   | No file  | `1db3b26f75c2`  |
| 1327   | No file  | `1db3b26f75c2`  |
| 1324   | No file  | `1db3b26f75c2`  |
| 1321   | No file  | `1db3b26f75c2`  |
| 1319   | No file  | `1db3b26f75c2`  |
| 1318   | No file  | `1db3b26f75c2`  |
| 1316   | No file  | `1db3b26f75c2`  |
| 1313   | No file  | `1db3b26f75c2`  |
| 1311   | No file  | `1db3b26f75c2`  |
| 1309   | No file  | `1db3b26f75c2`  |
| 1304   | No file  | `1db3b26f75c2`  |
| 1292   | No file  | `1db3b26f75c2`  |
| 1286   | No file  | `1db3b26f75c2`  |
| 1280   | No file  | `1db3b26f75c2`  |
| 1276   | No file  | `1db3b26f75c2`  |
| 1267   | No file  | `1db3b26f75c2`  |
| 1261   | No file  | `1db3b26f75c2`  |
| 1256   | No file  | `1db3b26f75c2`  |
| 1250   | No file  | `1db3b26f75c2`  |
| 1246   | No file  | `1db3b26f75c2`  |
| 1239   | No file  | `1db3b26f75c2`  |
| 1230   | No file  | `1db3b26f75c2`  |
| 1226   | No file  | `1db3b26f75c2`  |
| 1220   | No file  | `1db3b26f75c2`  |
| 1217   | No file  | `1db3b26f75c2`  |
| 1211   | No file  | `1db3b26f75c2`  |
| 1210   | No file  | `1db3b26f75c2`  |
| 1208   | No file  | `1db3b26f75c2`  |
| 1203   | No file  | `1db3b26f75c2`  |
| 1197   | No file  | `1db3b26f75c2`  |
| 1194   | No file  | `1db3b26f75c2`  |
| 1192   | No file  | `1db3b26f75c2`  |
| 1187   | No file  | `1db3b26f75c2`  |
| 1183   | No file  | `1db3b26f75c2`  |
| 1177   | No file  | `1db3b26f75c2`  |
| 1173   | No file  | `1db3b26f75c2`  |
| 1167   | No file  | `1db3b26f75c2`  |
| 1164   | No file  | `1db3b26f75c2`  |
| 1156   | No file  | `1db3b26f75c2`  |
| 1149   | No file  | `1db3b26f75c2`  |
| 1144   | No file  | `1db3b26f75c2`  |
| 1137   | No file  | `1db3b26f75c2`  |
| 1132   | No file  | `1db3b26f75c2`  |
| 1127   | No file  | `1db3b26f75c2`  |
| 1122   | No file  | `1db3b26f75c2`  |
| 1118   | No file  | `1db3b26f75c2`  |
| 1114   | No file  | `1db3b26f75c2`  |
| 1109   | No file  | `1db3b26f75c2`  |
| 1102   | No file  | `1db3b26f75c2`  |
| 1096   | No file  | `1db3b26f75c2`  |
| 1088   | No file  | `1db3b26f75c2`  |
| 1081   | No file  | `1db3b26f75c2`  |
| 1076   | No file  | `1db3b26f75c2`  |
| 1069   | No file  | `1db3b26f75c2`  |
| 1064   | No file  | `1db3b26f75c2`  |
| 1058   | No file  | `1db3b26f75c2`  |
| 1051   | No file  | `1db3b26f75c2`  |
| 1044   | No file  | `1db3b26f75c2`  |
| 1036   | No file  | `1db3b26f75c2`  |
| 1026   | No file  | `1db3b26f75c2`  |
| 1016   | No file  | `1db3b26f75c2`  |
| 1009   | No file  | `1db3b26f75c2`  |
| 1005   | No file  | `1db3b26f75c2`  |
| 1000   | No file  | `1db3b26f75c2`  |
| 998    | No file  | `1db3b26f75c2`  |
| 990    | No file  | `1db3b26f75c2`  |
| 979    | No file  | `1db3b26f75c2`  |
| 972    | No file  | `1db3b26f75c2`  |
| 963    | No file  | `1db3b26f75c2`  |
| 955    | No file  | `1db3b26f75c2`  |
| 946    | No file  | `1db3b26f75c2`  |
| 938    | No file  | `1db3b26f75c2`  |
| 927    | No file  | `1db3b26f75c2`  |
| 911    | No file  | `1db3b26f75c2`  |
| 904    | No file  | `1db3b26f75c2`  |
| 899    | No file  | `1db3b26f75c2`  |
| 894    | No file  | `1db3b26f75c2`  |
| 885    | No file  | `1db3b26f75c2`  |
| 879    | No file  | `1db3b26f75c2`  |
| 872    | No file  | `1db3b26f75c2`  |
| 864    | No file  | `1db3b26f75c2`  |
| 855    | No file  | `1db3b26f75c2`  |
| 853    | No file  | `1db3b26f75c2`  |
| 845    | No file  | `1db3b26f75c2`  |
| 837    | No file  | `1db3b26f75c2`  |
| 829    | No file  | `1db3b26f75c2`  |
| 822    | No file  | `1db3b26f75c2`  |
| 814    | No file  | `1db3b26f75c2`  |
| 805    | No file  | `1db3b26f75c2`  |
| 794    | No file  | `1db3b26f75c2`  |
| 787    | No file  | `1db3b26f75c2`  |
| 780    | No file  | `1db3b26f75c2`  |
| 771    | No file  | `1db3b26f75c2`  |
| 760    | No file  | `1db3b26f75c2`  |
| 748    | No file  | `1db3b26f75c2`  |
| 741    | No file  | `1db3b26f75c2`  |
| 736    | No file  | `1db3b26f75c2`  |
| 731    | No file  | `1db3b26f75c2`  |
| 723    | No file  | `1db3b26f75c2`  |
| 711    | No file  | `1db3b26f75c2`  |
| 707    | No file  | `1db3b26f75c2`  |
| 697    | No file  | `1db3b26f75c2`  |
| 689    | No file  | `1db3b26f75c2`  |
| 683    | No file  | `1db3b26f75c2`  |
| 678    | No file  | `1db3b26f75c2`  |
| 670    | No file  | `1db3b26f75c2`  |
| 661    | No file  | `1db3b26f75c2`  |
| 656    | No file  | `1db3b26f75c2`  |
| 652    | No file  | `1db3b26f75c2`  |
| 643    | No file  | `1db3b26f75c2`  |
| 637    | No file  | `1db3b26f75c2`  |
| 630    | No file  | `1db3b26f75c2`  |
| 627    | No file  | `1db3b26f75c2`  |
| 621    | No file  | `1db3b26f75c2`  |
| 617    | No file  | `1db3b26f75c2`  |
| 615    | No file  | `1db3b26f75c2`  |
| 606    | No file  | `1db3b26f75c2`  |
| 599    | No file  | `1db3b26f75c2`  |
| 592    | No file  | `1db3b26f75c2`  |
| 586    | No file  | `1db3b26f75c2`  |
| 577    | No file  | `1db3b26f75c2`  |
| 569    | No file  | `1db3b26f75c2`  |
| 561    | No file  | `1db3b26f75c2`  |
| 554    | No file  | `1db3b26f75c2`  |
| 542    | No file  | `1db3b26f75c2`  |
| 532    | No file  | `1db3b26f75c2`  |
| 531    | No file  | `1db3b26f75c2`  |
| 526    | No file  | `1db3b26f75c2`  |
| 521    | No file  | `1db3b26f75c2`  |
| 517    | No file  | `1db3b26f75c2`  |
| 510    | No file  | `1db3b26f75c2`  |
| 508    | No file  | `1db3b26f75c2`  |
| 504    | No file  | `1db3b26f75c2`  |
| 497    | No file  | `1db3b26f75c2`  |
| 491    | No file  | `1db3b26f75c2`  |
| 485    | No file  | `1db3b26f75c2`  |
| 478    | No file  | `1db3b26f75c2`  |
| 472    | No file  | `1db3b26f75c2`  |
| 466    | No file  | `1db3b26f75c2`  |
| 457    | No file  | `1db3b26f75c2`  |
| 452    | No file  | `1db3b26f75c2`  |
| 449    | No file  | `1db3b26f75c2`  |
| 435    | No file  | `1db3b26f75c2`  |

<!-- versions:end -->

## Companion Files

None. The handler names the character (LOC type 6) and the item (type 0) from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                                       |
| ------------------- | -------------- | ------------ | ----------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                |
| `+0x04`             | u32            | row_count    | Number of rows: `0` up to client 1804, `1` from client 1818 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                     |
| `rows+0x00`         | String Table   | string_table | See String Table                                            |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends               |
| `string_table+0x04` | u32            | zero         | Always `0`                                                  |

### Row (variable: 6 bytes + fuels)

| Offset       | Type             | Field         | Notes                                                                   |
| ------------ | ---------------- | ------------- | ----------------------------------------------------------------------- |
| `+0x00`      | u32              | fuel_count    | `1`                                                                     |
| `+0x04`      | Fuel[fuel_count] | fuels         | See Fuel                                                                |
| `fuels+0x00` | u16              | character_key | `CharacterKey`: `31089` ([Guild] Blackstone Drill), LOC type 6 names it |

### Fuel (12 bytes)

| Offset  | Type | Field      | Notes                            |
| ------- | ---- | ---------- | -------------------------------- |
| `+0x00` | u32  | fuel_key   | `FuelKey`, the fuel item: `8165` |
| `+0x04` | i64  | vary_count | `VaryCount`: `20`                |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Field Names

The names are the columns of the `FuelInsertInfo` sheet of the version 1784
server datasheets. The row equals the sheet's one row. Its `ContentsGroupKey`
(`1636`) is not in the file.

## Notes

-
  [`fuelinsertcharacterstaticstatus.bss`](fuelinsertcharacterstaticstatus_bss.md)
  holds the limits and rewards of the same character.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/fuelinsert_tables.py`.
