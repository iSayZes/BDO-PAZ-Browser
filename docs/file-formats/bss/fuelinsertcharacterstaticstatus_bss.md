# `fuelinsertcharacterstaticstatus.bss` Format

## Purpose

The limits and rewards of a character that takes fuel: the fuel limit, the
times, the regions and characters it checks. The one row is the [Guild]
Blackstone Drill. Clients 1565 to 1804 ship the file with no rows, and it is
gone from client 3464.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                  | Bytes | Records               | Row bytes |
| ------ | -------------- | ------------------------------------- | ----- | --------------------- | --------- |
| 2      | 1565 and later | `fuelinsertcharacterstaticstatus.bss` | 69    | 1 Row, 1 String Table | 49        |
| 1      | 1818 to 2717   | `fuelinsertcharacterstaticstatus.bss` | 65    | 1 Row, 1 String Table | 45        |

| Layout | File                                  | Known         | Unknown    |
| ------ | ------------------------------------- | ------------- | ---------- |
| 2      | `fuelinsertcharacterstaticstatus.bss` | 69 B (100.0%) | 0 B (0.0%) |
| 1      | `fuelinsertcharacterstaticstatus.bss` | 65 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | No file  | `6d0f15e7070d`  |
| 3537   | No file  | `6d0f15e7070d`  |
| 3483   | No file  | `6d0f15e7070d`  |
| 3482   | No file  | `6d0f15e7070d`  |
| 3474   | No file  | `6d0f15e7070d`  |
| 3473   | No file  | `6d0f15e7070d`  |
| 3464   | No file  | `6d0f15e7070d`  |
| 3458   | Layout 2 | `6d0f15e7070d`  |
| 3454   | Layout 2 | `6d0f15e7070d`  |
| 3444   | Layout 2 | `6d0f15e7070d`  |
| 3435   | Layout 2 | `6d0f15e7070d`  |
| 3426   | Layout 2 | `6d0f15e7070d`  |
| 3418   | Layout 2 | `6d0f15e7070d`  |
| 3412   | Layout 2 | `6d0f15e7070d`  |
| 3402   | Layout 2 | `6d0f15e7070d`  |
| 3396   | Layout 2 | `6d0f15e7070d`  |
| 3387   | Layout 2 | `6d0f15e7070d`  |
| 3381   | Layout 2 | `6d0f15e7070d`  |
| 3373   | Layout 2 | `6d0f15e7070d`  |
| 3364   | Layout 2 | `6d0f15e7070d`  |
| 3356   | Layout 2 | `6d0f15e7070d`  |
| 3349   | Layout 2 | `6d0f15e7070d`  |
| 3342   | Layout 2 | `6d0f15e7070d`  |
| 3335   | Layout 2 | `6d0f15e7070d`  |
| 3326   | Layout 2 | `6d0f15e7070d`  |
| 3321   | Layout 2 | `6d0f15e7070d`  |
| 3314   | Layout 2 | `6d0f15e7070d`  |
| 3303   | Layout 2 | `6d0f15e7070d`  |
| 3302   | Layout 2 | `6d0f15e7070d`  |
| 3293   | Layout 2 | `6d0f15e7070d`  |
| 3283   | Layout 2 | `6d0f15e7070d`  |
| 3275   | Layout 2 | `6d0f15e7070d`  |
| 3267   | Layout 2 | `6d0f15e7070d`  |
| 3258   | Layout 2 | `6d0f15e7070d`  |
| 3251   | Layout 2 | `6d0f15e7070d`  |
| 3242   | Layout 2 | `6d0f15e7070d`  |
| 3235   | Layout 2 | `6d0f15e7070d`  |
| 3229   | Layout 2 | `6d0f15e7070d`  |
| 3212   | Layout 2 | `6d0f15e7070d`  |
| 3203   | Layout 2 | `6d0f15e7070d`  |
| 3193   | Layout 2 | `6d0f15e7070d`  |
| 3186   | Layout 2 | `6d0f15e7070d`  |
| 3177   | Layout 2 | `6d0f15e7070d`  |
| 3169   | Layout 2 | `6d0f15e7070d`  |
| 3158   | Layout 2 | `6d0f15e7070d`  |
| 3151   | Layout 2 | `6d0f15e7070d`  |
| 3144   | Layout 2 | `6d0f15e7070d`  |
| 3133   | Layout 2 | `6d0f15e7070d`  |
| 3125   | Layout 2 | `6d0f15e7070d`  |
| 3118   | Layout 2 | `6d0f15e7070d`  |
| 3111   | Layout 2 | `6d0f15e7070d`  |
| 3103   | Layout 2 | `6d0f15e7070d`  |
| 3095   | Layout 2 | `6d0f15e7070d`  |
| 3086   | Layout 2 | `6d0f15e7070d`  |
| 3072   | Layout 2 | `6d0f15e7070d`  |
| 3062   | Layout 2 | `6d0f15e7070d`  |
| 3052   | Layout 2 | `6d0f15e7070d`  |
| 3045   | Layout 2 | `6d0f15e7070d`  |
| 3037   | Layout 2 | `6d0f15e7070d`  |
| 3030   | Layout 2 | `6d0f15e7070d`  |
| 3021   | Layout 2 | `6d0f15e7070d`  |
| 3012   | Layout 2 | `6d0f15e7070d`  |
| 3002   | Layout 2 | `6d0f15e7070d`  |
| 2995   | Layout 2 | `6d0f15e7070d`  |
| 2987   | Layout 2 | `6d0f15e7070d`  |
| 2978   | Layout 2 | `6d0f15e7070d`  |
| 2970   | Layout 2 | `6d0f15e7070d`  |
| 2959   | Layout 2 | `6d0f15e7070d`  |
| 2951   | Layout 2 | `6d0f15e7070d`  |
| 2942   | Layout 2 | `6d0f15e7070d`  |
| 2935   | Layout 2 | `6d0f15e7070d`  |
| 2932   | Layout 2 | `6d0f15e7070d`  |
| 2923   | Layout 2 | `6d0f15e7070d`  |
| 2919   | Layout 2 | `6d0f15e7070d`  |
| 2907   | Layout 2 | `6d0f15e7070d`  |
| 2900   | Layout 2 | `6d0f15e7070d`  |
| 2891   | Layout 2 | `6d0f15e7070d`  |
| 2882   | Layout 2 | `6d0f15e7070d`  |
| 2872   | Layout 2 | `6d0f15e7070d`  |
| 2863   | Layout 2 | `6d0f15e7070d`  |
| 2855   | Layout 2 | `6d0f15e7070d`  |
| 2849   | Layout 2 | `6d0f15e7070d`  |
| 2844   | Layout 2 | `6d0f15e7070d`  |
| 2834   | Layout 2 | `6d0f15e7070d`  |
| 2825   | Layout 2 | `6d0f15e7070d`  |
| 2819   | Layout 2 | `6d0f15e7070d`  |
| 2811   | Layout 2 | `6d0f15e7070d`  |
| 2803   | Layout 2 | `6d0f15e7070d`  |
| 2794   | Layout 2 | `6d0f15e7070d`  |
| 2783   | Layout 2 | `6d0f15e7070d`  |
| 2774   | Layout 2 | `6d0f15e7070d`  |
| 2765   | Layout 2 | `6d0f15e7070d`  |
| 2756   | Layout 2 | `6d0f15e7070d`  |
| 2750   | Layout 2 | `6d0f15e7070d`  |
| 2743   | Layout 2 | `6d0f15e7070d`  |
| 2736   | Layout 2 | `6d0f15e7070d`  |
| 2726   | Layout 2 | `6d0f15e7070d`  |
| 2717   | Layout 1 | `6d0f15e7070d`  |
| 2709   | Layout 1 | `6d0f15e7070d`  |
| 2703   | Layout 1 | `6d0f15e7070d`  |
| 2695   | Layout 1 | `6d0f15e7070d`  |
| 2684   | Layout 1 | `6d0f15e7070d`  |
| 2672   | Layout 1 | `6d0f15e7070d`  |
| 2665   | Layout 1 | `6d0f15e7070d`  |
| 2657   | Layout 1 | `6d0f15e7070d`  |
| 2649   | Layout 1 | `6d0f15e7070d`  |
| 2644   | Layout 1 | `6d0f15e7070d`  |
| 2637   | Layout 1 | `6d0f15e7070d`  |
| 2629   | Layout 1 | `6d0f15e7070d`  |
| 2619   | Layout 1 | `6d0f15e7070d`  |
| 2612   | Layout 1 | `6d0f15e7070d`  |
| 2606   | Layout 1 | `6d0f15e7070d`  |
| 2602   | Layout 1 | `6d0f15e7070d`  |
| 2601   | Layout 1 | `6d0f15e7070d`  |
| 2592   | Layout 1 | `6d0f15e7070d`  |
| 2583   | Layout 1 | `6d0f15e7070d`  |
| 2575   | Layout 1 | `6d0f15e7070d`  |
| 2567   | Layout 1 | `6d0f15e7070d`  |
| 2560   | Layout 1 | `6d0f15e7070d`  |
| 2553   | Layout 1 | `6d0f15e7070d`  |
| 2545   | Layout 1 | `6d0f15e7070d`  |
| 2538   | Layout 1 | `6d0f15e7070d`  |
| 2529   | Layout 1 | `6d0f15e7070d`  |
| 2519   | Layout 1 | `6d0f15e7070d`  |
| 2513   | Layout 1 | `6d0f15e7070d`  |
| 2510   | Layout 1 | `6d0f15e7070d`  |
| 2507   | Layout 1 | `6d0f15e7070d`  |
| 2503   | Layout 1 | `6d0f15e7070d`  |
| 2498   | Layout 1 | `6d0f15e7070d`  |
| 2492   | Layout 1 | `6d0f15e7070d`  |
| 2487   | Layout 1 | `6d0f15e7070d`  |
| 2480   | Layout 1 | `6d0f15e7070d`  |
| 2474   | Layout 1 | `6d0f15e7070d`  |
| 2468   | Layout 1 | `6d0f15e7070d`  |
| 2460   | Layout 1 | `6d0f15e7070d`  |
| 2453   | Layout 1 | `6d0f15e7070d`  |
| 2444   | Layout 1 | `6d0f15e7070d`  |
| 2438   | Layout 1 | `6d0f15e7070d`  |
| 2434   | Layout 1 | `6d0f15e7070d`  |
| 2429   | Layout 1 | `6d0f15e7070d`  |
| 2421   | Layout 1 | `6d0f15e7070d`  |
| 2414   | Layout 1 | `6d0f15e7070d`  |
| 2407   | Layout 1 | `6d0f15e7070d`  |
| 2401   | Layout 1 | `6d0f15e7070d`  |
| 2397   | Layout 1 | `6d0f15e7070d`  |
| 2393   | Layout 1 | `6d0f15e7070d`  |
| 2384   | Layout 1 | `6d0f15e7070d`  |
| 2378   | Layout 1 | `6d0f15e7070d`  |
| 2372   | Layout 1 | `6d0f15e7070d`  |
| 2358   | Layout 1 | `6d0f15e7070d`  |
| 2352   | Layout 1 | `6d0f15e7070d`  |
| 2347   | Layout 1 | `6d0f15e7070d`  |
| 2343   | Layout 1 | `6d0f15e7070d`  |
| 2335   | Layout 1 | `6d0f15e7070d`  |
| 2327   | Layout 1 | `6d0f15e7070d`  |
| 2324   | Layout 1 | `6d0f15e7070d`  |
| 2319   | Layout 1 | `6d0f15e7070d`  |
| 2313   | Layout 1 | `6d0f15e7070d`  |
| 2308   | Layout 1 | `6d0f15e7070d`  |
| 2302   | Layout 1 | `6d0f15e7070d`  |
| 2295   | Layout 1 | `6d0f15e7070d`  |
| 2290   | Layout 1 | `6d0f15e7070d`  |
| 2284   | Layout 1 | `6d0f15e7070d`  |
| 2276   | Layout 1 | `6d0f15e7070d`  |
| 2269   | Layout 1 | `6d0f15e7070d`  |
| 2259   | Layout 1 | `6d0f15e7070d`  |
| 2250   | Layout 1 | `6d0f15e7070d`  |
| 2243   | Layout 1 | `6d0f15e7070d`  |
| 2235   | Layout 1 | `6d0f15e7070d`  |
| 2229   | Layout 1 | `6d0f15e7070d`  |
| 2224   | Layout 1 | `6d0f15e7070d`  |
| 2218   | Layout 1 | `6d0f15e7070d`  |
| 2215   | Layout 1 | `6d0f15e7070d`  |
| 2207   | Layout 1 | `6d0f15e7070d`  |
| 2203   | Layout 1 | `6d0f15e7070d`  |
| 2196   | Layout 1 | `6d0f15e7070d`  |
| 2192   | Layout 1 | `6d0f15e7070d`  |
| 2189   | Layout 1 | `6d0f15e7070d`  |
| 2183   | Layout 1 | `6d0f15e7070d`  |
| 2179   | Layout 1 | `6d0f15e7070d`  |
| 2171   | Layout 1 | `6d0f15e7070d`  |
| 2163   | Layout 1 | `6d0f15e7070d`  |
| 2156   | Layout 1 | `6d0f15e7070d`  |
| 2151   | Layout 1 | `6d0f15e7070d`  |
| 2147   | Layout 1 | `6d0f15e7070d`  |
| 2142   | Layout 1 | `6d0f15e7070d`  |
| 2138   | Layout 1 | `6d0f15e7070d`  |
| 2134   | Layout 1 | `6d0f15e7070d`  |
| 2130   | Layout 1 | `6d0f15e7070d`  |
| 2122   | Layout 1 | `6d0f15e7070d`  |
| 2107   | Layout 1 | `6d0f15e7070d`  |
| 2098   | Layout 1 | `6d0f15e7070d`  |
| 2089   | Layout 1 | `6d0f15e7070d`  |
| 2081   | Layout 1 | `6d0f15e7070d`  |
| 2073   | Layout 1 | `6d0f15e7070d`  |
| 2067   | Layout 1 | `6d0f15e7070d`  |
| 2063   | Layout 1 | `6d0f15e7070d`  |
| 2059   | Layout 1 | `6d0f15e7070d`  |
| 2052   | Layout 1 | `6d0f15e7070d`  |
| 2044   | Layout 1 | `6d0f15e7070d`  |
| 2039   | Layout 1 | `6d0f15e7070d`  |
| 2032   | Layout 1 | `6d0f15e7070d`  |
| 2025   | Layout 1 | `6d0f15e7070d`  |
| 2011   | Layout 1 | `6d0f15e7070d`  |
| 2005   | Layout 1 | `6d0f15e7070d`  |
| 2000   | Layout 1 | `6d0f15e7070d`  |
| 1996   | Layout 1 | `6d0f15e7070d`  |
| 1991   | Layout 1 | `6d0f15e7070d`  |
| 1985   | Layout 1 | `6d0f15e7070d`  |
| 1980   | Layout 1 | `6d0f15e7070d`  |
| 1969   | Layout 1 | `6d0f15e7070d`  |
| 1964   | Layout 1 | `6d0f15e7070d`  |
| 1958   | Layout 1 | `6d0f15e7070d`  |
| 1950   | Layout 1 | `6d0f15e7070d`  |
| 1945   | Layout 1 | `6d0f15e7070d`  |
| 1937   | Layout 1 | `6d0f15e7070d`  |
| 1933   | Layout 1 | `6d0f15e7070d`  |
| 1927   | Layout 1 | `6d0f15e7070d`  |
| 1921   | Layout 1 | `6d0f15e7070d`  |
| 1914   | Layout 1 | `6d0f15e7070d`  |
| 1908   | Layout 1 | `6d0f15e7070d`  |
| 1897   | Layout 1 | `6d0f15e7070d`  |
| 1892   | Layout 1 | `6d0f15e7070d`  |
| 1886   | Layout 1 | `6d0f15e7070d`  |
| 1881   | Layout 1 | `6d0f15e7070d`  |
| 1871   | Layout 1 | `6d0f15e7070d`  |
| 1866   | Layout 1 | `6d0f15e7070d`  |
| 1862   | Layout 1 | `6d0f15e7070d`  |
| 1854   | Layout 1 | `6d0f15e7070d`  |
| 1846   | Layout 1 | `6d0f15e7070d`  |
| 1838   | Layout 1 | `6d0f15e7070d`  |
| 1832   | Layout 1 | `6d0f15e7070d`  |
| 1826   | Layout 1 | `6d0f15e7070d`  |
| 1822   | Layout 1 | `6d0f15e7070d`  |
| 1818   | Layout 1 | `6d0f15e7070d`  |
| 1804   | Layout 2 | `6d0f15e7070d`  |
| 1794   | Layout 2 | `6d0f15e7070d`  |
| 1790   | Layout 2 | `6d0f15e7070d`  |
| 1784   | Layout 2 | `6d0f15e7070d`  |
| 1774   | Layout 2 | `6d0f15e7070d`  |
| 1771   | Layout 2 | `6d0f15e7070d`  |
| 1762   | Layout 2 | `6d0f15e7070d`  |
| 1759   | Layout 2 | `6d0f15e7070d`  |
| 1754   | Layout 2 | `6d0f15e7070d`  |
| 1749   | Layout 2 | `6d0f15e7070d`  |
| 1743   | Layout 2 | `6d0f15e7070d`  |
| 1737   | Layout 2 | `6d0f15e7070d`  |
| 1731   | Layout 2 | `6d0f15e7070d`  |
| 1725   | Layout 2 | `6d0f15e7070d`  |
| 1717   | Layout 2 | `6d0f15e7070d`  |
| 1710   | Layout 2 | `6d0f15e7070d`  |
| 1704   | Layout 2 | `6d0f15e7070d`  |
| 1698   | Layout 2 | `6d0f15e7070d`  |
| 1690   | Layout 2 | `6d0f15e7070d`  |
| 1685   | Layout 2 | `6d0f15e7070d`  |
| 1680   | Layout 2 | `6d0f15e7070d`  |
| 1674   | Layout 2 | `6d0f15e7070d`  |
| 1668   | Layout 2 | `6d0f15e7070d`  |
| 1659   | Layout 2 | `6d0f15e7070d`  |
| 1649   | Layout 2 | `6d0f15e7070d`  |
| 1642   | Layout 2 | `6d0f15e7070d`  |
| 1636   | Layout 2 | `6d0f15e7070d`  |
| 1628   | Layout 2 | `6d0f15e7070d`  |
| 1622   | Layout 2 | `6d0f15e7070d`  |
| 1614   | Layout 2 | `6d0f15e7070d`  |
| 1608   | Layout 2 | `6d0f15e7070d`  |
| 1602   | Layout 2 | `6d0f15e7070d`  |
| 1598   | Layout 2 | `6d0f15e7070d`  |
| 1594   | Layout 2 | `6d0f15e7070d`  |
| 1590   | Layout 2 | `6d0f15e7070d`  |
| 1587   | Layout 2 | `6d0f15e7070d`  |
| 1584   | Layout 2 | `6d0f15e7070d`  |
| 1579   | Layout 2 | `6d0f15e7070d`  |
| 1572   | Layout 2 | `6d0f15e7070d`  |
| 1565   | Layout 2 | `6d0f15e7070d`  |
| 1559   | No file  | `6d0f15e7070d`  |
| 1554   | No file  | `6d0f15e7070d`  |
| 1547   | No file  | `6d0f15e7070d`  |
| 1537   | No file  | `6d0f15e7070d`  |
| 1529   | No file  | `6d0f15e7070d`  |
| 1524   | No file  | `6d0f15e7070d`  |
| 1519   | No file  | `6d0f15e7070d`  |
| 1509   | No file  | `6d0f15e7070d`  |
| 1506   | No file  | `6d0f15e7070d`  |
| 1504   | No file  | `6d0f15e7070d`  |
| 1500   | No file  | `6d0f15e7070d`  |
| 1493   | No file  | `6d0f15e7070d`  |
| 1489   | No file  | `6d0f15e7070d`  |
| 1485   | No file  | `6d0f15e7070d`  |
| 1481   | No file  | `6d0f15e7070d`  |
| 1474   | No file  | `6d0f15e7070d`  |
| 1466   | No file  | `6d0f15e7070d`  |
| 1462   | No file  | `6d0f15e7070d`  |
| 1459   | No file  | `6d0f15e7070d`  |
| 1453   | No file  | `6d0f15e7070d`  |
| 1450   | No file  | `6d0f15e7070d`  |
| 1445   | No file  | `6d0f15e7070d`  |
| 1439   | No file  | `6d0f15e7070d`  |
| 1433   | No file  | `6d0f15e7070d`  |
| 1430   | No file  | `6d0f15e7070d`  |
| 1426   | No file  | `6d0f15e7070d`  |
| 1421   | No file  | `6d0f15e7070d`  |
| 1417   | No file  | `6d0f15e7070d`  |
| 1416   | No file  | `6d0f15e7070d`  |
| 1409   | No file  | `6d0f15e7070d`  |
| 1405   | No file  | `6d0f15e7070d`  |
| 1401   | No file  | `6d0f15e7070d`  |
| 1396   | No file  | `6d0f15e7070d`  |
| 1391   | No file  | `6d0f15e7070d`  |
| 1390   | No file  | `6d0f15e7070d`  |
| 1386   | No file  | `6d0f15e7070d`  |
| 1381   | No file  | `6d0f15e7070d`  |
| 1379   | No file  | `6d0f15e7070d`  |
| 1372   | No file  | `6d0f15e7070d`  |
| 1366   | No file  | `6d0f15e7070d`  |
| 1364   | No file  | `6d0f15e7070d`  |
| 1363   | No file  | `6d0f15e7070d`  |
| 1360   | No file  | `6d0f15e7070d`  |
| 1358   | No file  | `6d0f15e7070d`  |
| 1355   | No file  | `6d0f15e7070d`  |
| 1351   | No file  | `6d0f15e7070d`  |
| 1348   | No file  | `6d0f15e7070d`  |
| 1346   | No file  | `6d0f15e7070d`  |
| 1341   | No file  | `6d0f15e7070d`  |
| 1340   | No file  | `6d0f15e7070d`  |
| 1338   | No file  | `6d0f15e7070d`  |
| 1335   | No file  | `6d0f15e7070d`  |
| 1333   | No file  | `6d0f15e7070d`  |
| 1329   | No file  | `6d0f15e7070d`  |
| 1327   | No file  | `6d0f15e7070d`  |
| 1324   | No file  | `6d0f15e7070d`  |
| 1321   | No file  | `6d0f15e7070d`  |
| 1319   | No file  | `6d0f15e7070d`  |
| 1318   | No file  | `6d0f15e7070d`  |
| 1316   | No file  | `6d0f15e7070d`  |
| 1313   | No file  | `6d0f15e7070d`  |
| 1311   | No file  | `6d0f15e7070d`  |
| 1309   | No file  | `6d0f15e7070d`  |
| 1304   | No file  | `6d0f15e7070d`  |
| 1292   | No file  | `6d0f15e7070d`  |
| 1286   | No file  | `6d0f15e7070d`  |
| 1280   | No file  | `6d0f15e7070d`  |
| 1276   | No file  | `6d0f15e7070d`  |
| 1267   | No file  | `6d0f15e7070d`  |
| 1261   | No file  | `6d0f15e7070d`  |
| 1256   | No file  | `6d0f15e7070d`  |
| 1250   | No file  | `6d0f15e7070d`  |
| 1246   | No file  | `6d0f15e7070d`  |
| 1239   | No file  | `6d0f15e7070d`  |
| 1230   | No file  | `6d0f15e7070d`  |
| 1226   | No file  | `6d0f15e7070d`  |
| 1220   | No file  | `6d0f15e7070d`  |
| 1217   | No file  | `6d0f15e7070d`  |
| 1211   | No file  | `6d0f15e7070d`  |
| 1210   | No file  | `6d0f15e7070d`  |
| 1208   | No file  | `6d0f15e7070d`  |
| 1203   | No file  | `6d0f15e7070d`  |
| 1197   | No file  | `6d0f15e7070d`  |
| 1194   | No file  | `6d0f15e7070d`  |
| 1192   | No file  | `6d0f15e7070d`  |
| 1187   | No file  | `6d0f15e7070d`  |
| 1183   | No file  | `6d0f15e7070d`  |
| 1177   | No file  | `6d0f15e7070d`  |
| 1173   | No file  | `6d0f15e7070d`  |
| 1167   | No file  | `6d0f15e7070d`  |
| 1164   | No file  | `6d0f15e7070d`  |
| 1156   | No file  | `6d0f15e7070d`  |
| 1149   | No file  | `6d0f15e7070d`  |
| 1144   | No file  | `6d0f15e7070d`  |
| 1137   | No file  | `6d0f15e7070d`  |
| 1132   | No file  | `6d0f15e7070d`  |
| 1127   | No file  | `6d0f15e7070d`  |
| 1122   | No file  | `6d0f15e7070d`  |
| 1118   | No file  | `6d0f15e7070d`  |
| 1114   | No file  | `6d0f15e7070d`  |
| 1109   | No file  | `6d0f15e7070d`  |
| 1102   | No file  | `6d0f15e7070d`  |
| 1096   | No file  | `6d0f15e7070d`  |
| 1088   | No file  | `6d0f15e7070d`  |
| 1081   | No file  | `6d0f15e7070d`  |
| 1076   | No file  | `6d0f15e7070d`  |
| 1069   | No file  | `6d0f15e7070d`  |
| 1064   | No file  | `6d0f15e7070d`  |
| 1058   | No file  | `6d0f15e7070d`  |
| 1051   | No file  | `6d0f15e7070d`  |
| 1044   | No file  | `6d0f15e7070d`  |
| 1036   | No file  | `6d0f15e7070d`  |
| 1026   | No file  | `6d0f15e7070d`  |
| 1016   | No file  | `6d0f15e7070d`  |
| 1009   | No file  | `6d0f15e7070d`  |
| 1005   | No file  | `6d0f15e7070d`  |
| 1000   | No file  | `6d0f15e7070d`  |
| 998    | No file  | `6d0f15e7070d`  |
| 990    | No file  | `6d0f15e7070d`  |
| 979    | No file  | `6d0f15e7070d`  |
| 972    | No file  | `6d0f15e7070d`  |
| 963    | No file  | `6d0f15e7070d`  |
| 955    | No file  | `6d0f15e7070d`  |
| 946    | No file  | `6d0f15e7070d`  |
| 938    | No file  | `6d0f15e7070d`  |
| 927    | No file  | `6d0f15e7070d`  |
| 911    | No file  | `6d0f15e7070d`  |
| 904    | No file  | `6d0f15e7070d`  |
| 899    | No file  | `6d0f15e7070d`  |
| 894    | No file  | `6d0f15e7070d`  |
| 885    | No file  | `6d0f15e7070d`  |
| 879    | No file  | `6d0f15e7070d`  |
| 872    | No file  | `6d0f15e7070d`  |
| 864    | No file  | `6d0f15e7070d`  |
| 855    | No file  | `6d0f15e7070d`  |
| 853    | No file  | `6d0f15e7070d`  |
| 845    | No file  | `6d0f15e7070d`  |
| 837    | No file  | `6d0f15e7070d`  |
| 829    | No file  | `6d0f15e7070d`  |
| 822    | No file  | `6d0f15e7070d`  |
| 814    | No file  | `6d0f15e7070d`  |
| 805    | No file  | `6d0f15e7070d`  |
| 794    | No file  | `6d0f15e7070d`  |
| 787    | No file  | `6d0f15e7070d`  |
| 780    | No file  | `6d0f15e7070d`  |
| 771    | No file  | `6d0f15e7070d`  |
| 760    | No file  | `6d0f15e7070d`  |
| 748    | No file  | `6d0f15e7070d`  |
| 741    | No file  | `6d0f15e7070d`  |
| 736    | No file  | `6d0f15e7070d`  |
| 731    | No file  | `6d0f15e7070d`  |
| 723    | No file  | `6d0f15e7070d`  |
| 711    | No file  | `6d0f15e7070d`  |
| 707    | No file  | `6d0f15e7070d`  |
| 697    | No file  | `6d0f15e7070d`  |
| 689    | No file  | `6d0f15e7070d`  |
| 683    | No file  | `6d0f15e7070d`  |
| 678    | No file  | `6d0f15e7070d`  |
| 670    | No file  | `6d0f15e7070d`  |
| 661    | No file  | `6d0f15e7070d`  |
| 656    | No file  | `6d0f15e7070d`  |
| 652    | No file  | `6d0f15e7070d`  |
| 643    | No file  | `6d0f15e7070d`  |
| 637    | No file  | `6d0f15e7070d`  |
| 630    | No file  | `6d0f15e7070d`  |
| 627    | No file  | `6d0f15e7070d`  |
| 621    | No file  | `6d0f15e7070d`  |
| 617    | No file  | `6d0f15e7070d`  |
| 615    | No file  | `6d0f15e7070d`  |
| 606    | No file  | `6d0f15e7070d`  |
| 599    | No file  | `6d0f15e7070d`  |
| 592    | No file  | `6d0f15e7070d`  |
| 586    | No file  | `6d0f15e7070d`  |
| 577    | No file  | `6d0f15e7070d`  |
| 569    | No file  | `6d0f15e7070d`  |
| 561    | No file  | `6d0f15e7070d`  |
| 554    | No file  | `6d0f15e7070d`  |
| 542    | No file  | `6d0f15e7070d`  |
| 532    | No file  | `6d0f15e7070d`  |
| 531    | No file  | `6d0f15e7070d`  |
| 526    | No file  | `6d0f15e7070d`  |
| 521    | No file  | `6d0f15e7070d`  |
| 517    | No file  | `6d0f15e7070d`  |
| 510    | No file  | `6d0f15e7070d`  |
| 508    | No file  | `6d0f15e7070d`  |
| 504    | No file  | `6d0f15e7070d`  |
| 497    | No file  | `6d0f15e7070d`  |
| 491    | No file  | `6d0f15e7070d`  |
| 485    | No file  | `6d0f15e7070d`  |
| 478    | No file  | `6d0f15e7070d`  |
| 472    | No file  | `6d0f15e7070d`  |
| 466    | No file  | `6d0f15e7070d`  |
| 457    | No file  | `6d0f15e7070d`  |
| 452    | No file  | `6d0f15e7070d`  |
| 449    | No file  | `6d0f15e7070d`  |
| 435    | No file  | `6d0f15e7070d`  |

<!-- versions:end -->

## Companion Files

None. The handler names the characters (LOC type 6) and regions (type 17) from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type           | Field        | Notes                                                       |
| ------------------- | -------------- | ------------ | ----------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                |
| `+0x04`             | u32            | row_count    | Number of rows: `0` up to client 1804, `1` from client 1818 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                     |
| `rows+0x00`         | String Table   | string_table | See String Table                                            |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends               |
| `string_table+0x04` | u32            | zero         | Always `0`                                                  |

### Row (variable: 43 bytes + region and character lists)

| Offset                      | Type                           | Field                     | Notes                                                                   |
| --------------------------- | ------------------------------ | ------------------------- | ----------------------------------------------------------------------- |
| `+0x00`                     | u8                             | type                      | `Type`: `1`                                                             |
| `+0x01`                     | u32                            | success_reward            | `SuccessReward`: `0`                                                    |
| `+0x05`                     | u32                            | fail_reward               | `FailReward`: `0`                                                       |
| `+0x09`                     | i64                            | max_count                 | `maxCount`: `100`                                                       |
| `+0x11`                     | i64                            | expiration_date           | `ExpirationDate`: `2592000`, 30 days in seconds                         |
| `+0x19`                     | u16                            | character_key             | `CharacterKey`: `31089` ([Guild] Blackstone Drill), LOC type 6 names it |
| `+0x1B`                     | i64                            | check_fuel_time           | `checkFuelTime`: `540`                                                  |
| `+0x23`                     | u32                            | check_desert_region_count | `1`                                                                     |
| `+0x27`                     | u16[check_desert_region_count] | check_desert_regions      | `CheckDesertRegion`, `regioninfo.bss` regions: `230`                    |
| `check_desert_regions+0x00` | u32                            | check_character_count     | `2`                                                                     |
| `check_desert_regions+0x04` | u16[check_character_count]     | check_characters          | `CheckCharacter`: `31089` and `31090`                                   |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 1

The two rewards are u16.

### Row (variable: 39 bytes + region and character lists)

| Offset                      | Type                           | Field                     | Notes |
| --------------------------- | ------------------------------ | ------------------------- | ----- |
| `+0x00`                     | u8                             | type                      |       |
| `+0x01`                     | u16                            | success_reward            |       |
| `+0x03`                     | u16                            | fail_reward               |       |
| `+0x05`                     | i64                            | max_count                 |       |
| `+0x0D`                     | i64                            | expiration_date           |       |
| `+0x15`                     | u16                            | character_key             |       |
| `+0x17`                     | i64                            | check_fuel_time           |       |
| `+0x1F`                     | u32                            | check_desert_region_count |       |
| `+0x23`                     | u16[check_desert_region_count] | check_desert_regions      |       |
| `check_desert_regions+0x00` | u32                            | check_character_count     |       |
| `check_desert_regions+0x04` | u16[check_character_count]     | check_characters          |       |

## Field Names

The names are the columns of the `FuelInsertCharacterInfo` sheet of the
version 1784 server datasheets. The row equals the sheet's one row but for the
rewards, which are `19016` and `19017` there and `0` in every client file. The
order was checked in the game code of client 1784. The sheet's
`ContentsGroupKey` (`1636`) is not in the file.

## Notes

- [`fuelinsertstaticstatus.bss`](fuelinsertstaticstatus_bss.md) holds the fuel
  item of the same character.
- The files of clients 1565 to 1804 have no rows and fit both layouts.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_bss/pabr_values/fuelinsert_tables.py`.

## Open Questions

### Rewards

`success_reward` and `fail_reward` are `0` in every client file. Whether the
sheet's `19016` and `19017` are item keys or drop groups is unknown.
