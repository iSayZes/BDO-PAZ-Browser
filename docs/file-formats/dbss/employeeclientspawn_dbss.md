# `employeeclientspawn.dbss` Format

## Purpose

Where the sailors stand on a ship: one row per boat character and position
index, with a position and a facing. The ships are the boat characters of
[`employeecharactership.dbss`](employeecharactership_dbss.md), and the
number of rows per ship matches its `employee_spawn_count` (see Notes).
Companion `employeeclientspawnoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes | Records       | Row bytes |
| ------ | -------------- | -------------------------------- | ----- | ------------- | --------- |
| 2      | 3561 and later | `employeeclientspawn.dbss`       | 868   | 36 Row        | 24        |
| 2      | 3561 and later | `employeeclientspawnoffset.dbss` | 580   | 36 Offset Row | 16        |
| 1      | 1267 to 3537   | `employeeclientspawn.dbss`       | 724   | 36 Row        | 20        |
| 1      | 1267 to 3537   | `employeeclientspawnoffset.dbss` | 436   | 36 Offset Row | 12        |

| Layout | File                             | Known          | Unknown    |
| ------ | -------------------------------- | -------------- | ---------- |
| 2      | `employeeclientspawn.dbss`       | 868 B (100.0%) | 0 B (0.0%) |
| 2      | `employeeclientspawnoffset.dbss` | 580 B (100.0%) | 0 B (0.0%) |
| 1      | `employeeclientspawn.dbss`       | 724 B (100.0%) | 0 B (0.0%) |
| 1      | `employeeclientspawnoffset.dbss` | 436 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `93d1d2767bb4`  |
| 3561   | Layout 2 | `93d1d2767bb4`  |
| 3537   | Layout 1 | `93d1d2767bb4`  |
| 3483   | Layout 1 | `93d1d2767bb4`  |
| 3482   | Layout 1 | `93d1d2767bb4`  |
| 3474   | Layout 1 | `93d1d2767bb4`  |
| 3473   | Layout 1 | `93d1d2767bb4`  |
| 3464   | Layout 1 | `93d1d2767bb4`  |
| 3458   | Layout 1 | `93d1d2767bb4`  |
| 3454   | Layout 1 | `93d1d2767bb4`  |
| 3444   | Layout 1 | `93d1d2767bb4`  |
| 3435   | Layout 1 | `93d1d2767bb4`  |
| 3426   | Layout 1 | `93d1d2767bb4`  |
| 3418   | Layout 1 | `93d1d2767bb4`  |
| 3412   | Layout 1 | `93d1d2767bb4`  |
| 3402   | Layout 1 | `93d1d2767bb4`  |
| 3396   | Layout 1 | `93d1d2767bb4`  |
| 3387   | Layout 1 | `93d1d2767bb4`  |
| 3381   | Layout 1 | `93d1d2767bb4`  |
| 3373   | Layout 1 | `93d1d2767bb4`  |
| 3364   | Layout 1 | `93d1d2767bb4`  |
| 3356   | Layout 1 | `93d1d2767bb4`  |
| 3349   | Layout 1 | `93d1d2767bb4`  |
| 3342   | Layout 1 | `93d1d2767bb4`  |
| 3335   | Layout 1 | `93d1d2767bb4`  |
| 3326   | Layout 1 | `93d1d2767bb4`  |
| 3321   | Layout 1 | `93d1d2767bb4`  |
| 3314   | Layout 1 | `93d1d2767bb4`  |
| 3303   | Layout 1 | `93d1d2767bb4`  |
| 3302   | Layout 1 | `93d1d2767bb4`  |
| 3293   | Layout 1 | `93d1d2767bb4`  |
| 3283   | Layout 1 | `93d1d2767bb4`  |
| 3275   | Layout 1 | `93d1d2767bb4`  |
| 3267   | Layout 1 | `93d1d2767bb4`  |
| 3258   | Layout 1 | `93d1d2767bb4`  |
| 3251   | Layout 1 | `93d1d2767bb4`  |
| 3242   | Layout 1 | `93d1d2767bb4`  |
| 3235   | Layout 1 | `93d1d2767bb4`  |
| 3229   | Layout 1 | `93d1d2767bb4`  |
| 3212   | Layout 1 | `93d1d2767bb4`  |
| 3203   | Layout 1 | `93d1d2767bb4`  |
| 3193   | Layout 1 | `93d1d2767bb4`  |
| 3186   | Layout 1 | `93d1d2767bb4`  |
| 3177   | Layout 1 | `93d1d2767bb4`  |
| 3169   | Layout 1 | `93d1d2767bb4`  |
| 3158   | Layout 1 | `93d1d2767bb4`  |
| 3151   | Layout 1 | `93d1d2767bb4`  |
| 3144   | Layout 1 | `93d1d2767bb4`  |
| 3133   | Layout 1 | `93d1d2767bb4`  |
| 3125   | Layout 1 | `93d1d2767bb4`  |
| 3118   | Layout 1 | `93d1d2767bb4`  |
| 3111   | Layout 1 | `93d1d2767bb4`  |
| 3103   | Layout 1 | `93d1d2767bb4`  |
| 3095   | Layout 1 | `93d1d2767bb4`  |
| 3086   | Layout 1 | `93d1d2767bb4`  |
| 3072   | Layout 1 | `93d1d2767bb4`  |
| 3062   | Layout 1 | `93d1d2767bb4`  |
| 3052   | Layout 1 | `93d1d2767bb4`  |
| 3045   | Layout 1 | `93d1d2767bb4`  |
| 3037   | Layout 1 | `93d1d2767bb4`  |
| 3030   | Layout 1 | `93d1d2767bb4`  |
| 3021   | Layout 1 | `93d1d2767bb4`  |
| 3012   | Layout 1 | `93d1d2767bb4`  |
| 3002   | Layout 1 | `93d1d2767bb4`  |
| 2995   | Layout 1 | `93d1d2767bb4`  |
| 2987   | Layout 1 | `93d1d2767bb4`  |
| 2978   | Layout 1 | `93d1d2767bb4`  |
| 2970   | Layout 1 | `93d1d2767bb4`  |
| 2959   | Layout 1 | `93d1d2767bb4`  |
| 2951   | Layout 1 | `93d1d2767bb4`  |
| 2942   | Layout 1 | `93d1d2767bb4`  |
| 2935   | Layout 1 | `93d1d2767bb4`  |
| 2932   | Layout 1 | `93d1d2767bb4`  |
| 2923   | Layout 1 | `93d1d2767bb4`  |
| 2919   | Layout 1 | `93d1d2767bb4`  |
| 2907   | Layout 1 | `93d1d2767bb4`  |
| 2900   | Layout 1 | `93d1d2767bb4`  |
| 2891   | Layout 1 | `93d1d2767bb4`  |
| 2882   | Layout 1 | `93d1d2767bb4`  |
| 2872   | Layout 1 | `93d1d2767bb4`  |
| 2863   | Layout 1 | `93d1d2767bb4`  |
| 2855   | Layout 1 | `93d1d2767bb4`  |
| 2849   | Layout 1 | `93d1d2767bb4`  |
| 2844   | Layout 1 | `93d1d2767bb4`  |
| 2834   | Layout 1 | `93d1d2767bb4`  |
| 2825   | Layout 1 | `93d1d2767bb4`  |
| 2819   | Layout 1 | `93d1d2767bb4`  |
| 2811   | Layout 1 | `93d1d2767bb4`  |
| 2803   | Layout 1 | `93d1d2767bb4`  |
| 2794   | Layout 1 | `93d1d2767bb4`  |
| 2783   | Layout 1 | `93d1d2767bb4`  |
| 2774   | Layout 1 | `93d1d2767bb4`  |
| 2765   | Layout 1 | `93d1d2767bb4`  |
| 2756   | Layout 1 | `93d1d2767bb4`  |
| 2750   | Layout 1 | `93d1d2767bb4`  |
| 2743   | Layout 1 | `93d1d2767bb4`  |
| 2736   | Layout 1 | `93d1d2767bb4`  |
| 2726   | Layout 1 | `93d1d2767bb4`  |
| 2717   | Layout 1 | `93d1d2767bb4`  |
| 2709   | Layout 1 | `93d1d2767bb4`  |
| 2703   | Layout 1 | `93d1d2767bb4`  |
| 2695   | Layout 1 | `93d1d2767bb4`  |
| 2684   | Layout 1 | `93d1d2767bb4`  |
| 2672   | Layout 1 | `93d1d2767bb4`  |
| 2665   | Layout 1 | `93d1d2767bb4`  |
| 2657   | Layout 1 | `93d1d2767bb4`  |
| 2649   | Layout 1 | `93d1d2767bb4`  |
| 2644   | Layout 1 | `93d1d2767bb4`  |
| 2637   | Layout 1 | `93d1d2767bb4`  |
| 2629   | Layout 1 | `93d1d2767bb4`  |
| 2619   | Layout 1 | `93d1d2767bb4`  |
| 2612   | Layout 1 | `93d1d2767bb4`  |
| 2606   | Layout 1 | `93d1d2767bb4`  |
| 2602   | Layout 1 | `93d1d2767bb4`  |
| 2601   | Layout 1 | `93d1d2767bb4`  |
| 2592   | Layout 1 | `93d1d2767bb4`  |
| 2583   | Layout 1 | `93d1d2767bb4`  |
| 2575   | Layout 1 | `93d1d2767bb4`  |
| 2567   | Layout 1 | `93d1d2767bb4`  |
| 2560   | Layout 1 | `93d1d2767bb4`  |
| 2553   | Layout 1 | `93d1d2767bb4`  |
| 2545   | Layout 1 | `93d1d2767bb4`  |
| 2538   | Layout 1 | `93d1d2767bb4`  |
| 2529   | Layout 1 | `93d1d2767bb4`  |
| 2519   | Layout 1 | `93d1d2767bb4`  |
| 2513   | Layout 1 | `93d1d2767bb4`  |
| 2510   | Layout 1 | `93d1d2767bb4`  |
| 2507   | Layout 1 | `93d1d2767bb4`  |
| 2503   | Layout 1 | `93d1d2767bb4`  |
| 2498   | Layout 1 | `93d1d2767bb4`  |
| 2492   | Layout 1 | `93d1d2767bb4`  |
| 2487   | Layout 1 | `93d1d2767bb4`  |
| 2480   | Layout 1 | `93d1d2767bb4`  |
| 2474   | Layout 1 | `93d1d2767bb4`  |
| 2468   | Layout 1 | `93d1d2767bb4`  |
| 2460   | Layout 1 | `93d1d2767bb4`  |
| 2453   | Layout 1 | `93d1d2767bb4`  |
| 2444   | Layout 1 | `93d1d2767bb4`  |
| 2438   | Layout 1 | `93d1d2767bb4`  |
| 2434   | Layout 1 | `93d1d2767bb4`  |
| 2429   | Layout 1 | `93d1d2767bb4`  |
| 2421   | Layout 1 | `93d1d2767bb4`  |
| 2414   | Layout 1 | `93d1d2767bb4`  |
| 2407   | Layout 1 | `93d1d2767bb4`  |
| 2401   | Layout 1 | `93d1d2767bb4`  |
| 2397   | Layout 1 | `93d1d2767bb4`  |
| 2393   | Layout 1 | `93d1d2767bb4`  |
| 2384   | Layout 1 | `93d1d2767bb4`  |
| 2378   | Layout 1 | `93d1d2767bb4`  |
| 2372   | Layout 1 | `93d1d2767bb4`  |
| 2358   | Layout 1 | `93d1d2767bb4`  |
| 2352   | Layout 1 | `93d1d2767bb4`  |
| 2347   | Layout 1 | `93d1d2767bb4`  |
| 2343   | Layout 1 | `93d1d2767bb4`  |
| 2335   | Layout 1 | `93d1d2767bb4`  |
| 2327   | Layout 1 | `93d1d2767bb4`  |
| 2324   | Layout 1 | `93d1d2767bb4`  |
| 2319   | Layout 1 | `93d1d2767bb4`  |
| 2313   | Layout 1 | `93d1d2767bb4`  |
| 2308   | Layout 1 | `93d1d2767bb4`  |
| 2302   | Layout 1 | `93d1d2767bb4`  |
| 2295   | Layout 1 | `93d1d2767bb4`  |
| 2290   | Layout 1 | `93d1d2767bb4`  |
| 2284   | Layout 1 | `93d1d2767bb4`  |
| 2276   | Layout 1 | `93d1d2767bb4`  |
| 2269   | Layout 1 | `93d1d2767bb4`  |
| 2259   | Layout 1 | `93d1d2767bb4`  |
| 2250   | Layout 1 | `93d1d2767bb4`  |
| 2243   | Layout 1 | `93d1d2767bb4`  |
| 2235   | Layout 1 | `93d1d2767bb4`  |
| 2229   | Layout 1 | `93d1d2767bb4`  |
| 2224   | Layout 1 | `93d1d2767bb4`  |
| 2218   | Layout 1 | `93d1d2767bb4`  |
| 2215   | Layout 1 | `93d1d2767bb4`  |
| 2207   | Layout 1 | `93d1d2767bb4`  |
| 2203   | Layout 1 | `93d1d2767bb4`  |
| 2196   | Layout 1 | `93d1d2767bb4`  |
| 2192   | Layout 1 | `93d1d2767bb4`  |
| 2189   | Layout 1 | `93d1d2767bb4`  |
| 2183   | Layout 1 | `93d1d2767bb4`  |
| 2179   | Layout 1 | `93d1d2767bb4`  |
| 2171   | Layout 1 | `93d1d2767bb4`  |
| 2163   | Layout 1 | `93d1d2767bb4`  |
| 2156   | Layout 1 | `93d1d2767bb4`  |
| 2151   | Layout 1 | `93d1d2767bb4`  |
| 2147   | Layout 1 | `93d1d2767bb4`  |
| 2142   | Layout 1 | `93d1d2767bb4`  |
| 2138   | Layout 1 | `93d1d2767bb4`  |
| 2134   | Layout 1 | `93d1d2767bb4`  |
| 2130   | Layout 1 | `93d1d2767bb4`  |
| 2122   | Layout 1 | `93d1d2767bb4`  |
| 2107   | Layout 1 | `93d1d2767bb4`  |
| 2098   | Layout 1 | `93d1d2767bb4`  |
| 2089   | Layout 1 | `93d1d2767bb4`  |
| 2081   | Layout 1 | `93d1d2767bb4`  |
| 2073   | Layout 1 | `93d1d2767bb4`  |
| 2067   | Layout 1 | `93d1d2767bb4`  |
| 2063   | Layout 1 | `93d1d2767bb4`  |
| 2059   | Layout 1 | `93d1d2767bb4`  |
| 2052   | Layout 1 | `93d1d2767bb4`  |
| 2044   | Layout 1 | `93d1d2767bb4`  |
| 2039   | Layout 1 | `93d1d2767bb4`  |
| 2032   | Layout 1 | `93d1d2767bb4`  |
| 2025   | Layout 1 | `93d1d2767bb4`  |
| 2011   | Layout 1 | `93d1d2767bb4`  |
| 2005   | Layout 1 | `93d1d2767bb4`  |
| 2000   | Layout 1 | `93d1d2767bb4`  |
| 1996   | Layout 1 | `93d1d2767bb4`  |
| 1991   | Layout 1 | `93d1d2767bb4`  |
| 1985   | Layout 1 | `93d1d2767bb4`  |
| 1980   | Layout 1 | `93d1d2767bb4`  |
| 1969   | Layout 1 | `93d1d2767bb4`  |
| 1964   | Layout 1 | `93d1d2767bb4`  |
| 1958   | Layout 1 | `93d1d2767bb4`  |
| 1950   | Layout 1 | `93d1d2767bb4`  |
| 1945   | Layout 1 | `93d1d2767bb4`  |
| 1937   | Layout 1 | `93d1d2767bb4`  |
| 1933   | Layout 1 | `93d1d2767bb4`  |
| 1927   | Layout 1 | `93d1d2767bb4`  |
| 1921   | Layout 1 | `93d1d2767bb4`  |
| 1914   | Layout 1 | `93d1d2767bb4`  |
| 1908   | Layout 1 | `93d1d2767bb4`  |
| 1897   | Layout 1 | `93d1d2767bb4`  |
| 1892   | Layout 1 | `93d1d2767bb4`  |
| 1886   | Layout 1 | `93d1d2767bb4`  |
| 1881   | Layout 1 | `93d1d2767bb4`  |
| 1871   | Layout 1 | `93d1d2767bb4`  |
| 1866   | Layout 1 | `93d1d2767bb4`  |
| 1862   | Layout 1 | `93d1d2767bb4`  |
| 1854   | Layout 1 | `93d1d2767bb4`  |
| 1846   | Layout 1 | `93d1d2767bb4`  |
| 1838   | Layout 1 | `93d1d2767bb4`  |
| 1832   | Layout 1 | `93d1d2767bb4`  |
| 1826   | Layout 1 | `93d1d2767bb4`  |
| 1822   | Layout 1 | `93d1d2767bb4`  |
| 1818   | Layout 1 | `93d1d2767bb4`  |
| 1804   | Layout 1 | `93d1d2767bb4`  |
| 1794   | Layout 1 | `93d1d2767bb4`  |
| 1790   | Layout 1 | `93d1d2767bb4`  |
| 1784   | Layout 1 | `93d1d2767bb4`  |
| 1774   | Layout 1 | `93d1d2767bb4`  |
| 1771   | Layout 1 | `93d1d2767bb4`  |
| 1762   | Layout 1 | `93d1d2767bb4`  |
| 1759   | Layout 1 | `93d1d2767bb4`  |
| 1754   | Layout 1 | `93d1d2767bb4`  |
| 1749   | Layout 1 | `93d1d2767bb4`  |
| 1743   | Layout 1 | `93d1d2767bb4`  |
| 1737   | Layout 1 | `93d1d2767bb4`  |
| 1731   | Layout 1 | `93d1d2767bb4`  |
| 1725   | Layout 1 | `93d1d2767bb4`  |
| 1717   | Layout 1 | `93d1d2767bb4`  |
| 1710   | Layout 1 | `93d1d2767bb4`  |
| 1704   | Layout 1 | `93d1d2767bb4`  |
| 1698   | Layout 1 | `93d1d2767bb4`  |
| 1690   | Layout 1 | `93d1d2767bb4`  |
| 1685   | Layout 1 | `93d1d2767bb4`  |
| 1680   | Layout 1 | `93d1d2767bb4`  |
| 1674   | Layout 1 | `93d1d2767bb4`  |
| 1668   | Layout 1 | `93d1d2767bb4`  |
| 1659   | Layout 1 | `93d1d2767bb4`  |
| 1649   | Layout 1 | `93d1d2767bb4`  |
| 1642   | Layout 1 | `93d1d2767bb4`  |
| 1636   | Layout 1 | `93d1d2767bb4`  |
| 1628   | Layout 1 | `93d1d2767bb4`  |
| 1622   | Layout 1 | `93d1d2767bb4`  |
| 1614   | Layout 1 | `93d1d2767bb4`  |
| 1608   | Layout 1 | `93d1d2767bb4`  |
| 1602   | Layout 1 | `93d1d2767bb4`  |
| 1598   | Layout 1 | `93d1d2767bb4`  |
| 1594   | Layout 1 | `93d1d2767bb4`  |
| 1590   | Layout 1 | `93d1d2767bb4`  |
| 1587   | Layout 1 | `93d1d2767bb4`  |
| 1584   | Layout 1 | `93d1d2767bb4`  |
| 1579   | Layout 1 | `93d1d2767bb4`  |
| 1572   | Layout 1 | `93d1d2767bb4`  |
| 1565   | Layout 1 | `93d1d2767bb4`  |
| 1559   | Layout 1 | `93d1d2767bb4`  |
| 1554   | Layout 1 | `93d1d2767bb4`  |
| 1547   | Layout 1 | `93d1d2767bb4`  |
| 1537   | Layout 1 | `93d1d2767bb4`  |
| 1529   | Layout 1 | `93d1d2767bb4`  |
| 1524   | Layout 1 | `93d1d2767bb4`  |
| 1519   | Layout 1 | `93d1d2767bb4`  |
| 1509   | Layout 1 | `93d1d2767bb4`  |
| 1506   | Layout 1 | `93d1d2767bb4`  |
| 1504   | Layout 1 | `93d1d2767bb4`  |
| 1500   | Layout 1 | `93d1d2767bb4`  |
| 1493   | Layout 1 | `93d1d2767bb4`  |
| 1489   | Layout 1 | `93d1d2767bb4`  |
| 1485   | Layout 1 | `93d1d2767bb4`  |
| 1481   | Layout 1 | `93d1d2767bb4`  |
| 1474   | Layout 1 | `93d1d2767bb4`  |
| 1466   | Layout 1 | `93d1d2767bb4`  |
| 1462   | Layout 1 | `93d1d2767bb4`  |
| 1459   | Layout 1 | `93d1d2767bb4`  |
| 1453   | Layout 1 | `93d1d2767bb4`  |
| 1450   | Layout 1 | `93d1d2767bb4`  |
| 1445   | Layout 1 | `93d1d2767bb4`  |
| 1439   | Layout 1 | `93d1d2767bb4`  |
| 1433   | Layout 1 | `93d1d2767bb4`  |
| 1430   | Layout 1 | `93d1d2767bb4`  |
| 1426   | Layout 1 | `93d1d2767bb4`  |
| 1421   | Layout 1 | `93d1d2767bb4`  |
| 1417   | Layout 1 | `93d1d2767bb4`  |
| 1416   | Layout 1 | `93d1d2767bb4`  |
| 1409   | Layout 1 | `93d1d2767bb4`  |
| 1405   | Layout 1 | `93d1d2767bb4`  |
| 1401   | Layout 1 | `93d1d2767bb4`  |
| 1396   | Layout 1 | `93d1d2767bb4`  |
| 1391   | Layout 1 | `93d1d2767bb4`  |
| 1390   | Layout 1 | `93d1d2767bb4`  |
| 1386   | Layout 1 | `93d1d2767bb4`  |
| 1381   | Layout 1 | `93d1d2767bb4`  |
| 1379   | Layout 1 | `93d1d2767bb4`  |
| 1372   | Layout 1 | `93d1d2767bb4`  |
| 1366   | Layout 1 | `93d1d2767bb4`  |
| 1364   | Layout 1 | `93d1d2767bb4`  |
| 1363   | Layout 1 | `93d1d2767bb4`  |
| 1360   | Layout 1 | `93d1d2767bb4`  |
| 1358   | Layout 1 | `93d1d2767bb4`  |
| 1355   | Layout 1 | `93d1d2767bb4`  |
| 1351   | Layout 1 | `93d1d2767bb4`  |
| 1348   | Layout 1 | `93d1d2767bb4`  |
| 1346   | Layout 1 | `93d1d2767bb4`  |
| 1341   | Layout 1 | `93d1d2767bb4`  |
| 1340   | Layout 1 | `93d1d2767bb4`  |
| 1338   | Layout 1 | `93d1d2767bb4`  |
| 1335   | Layout 1 | `93d1d2767bb4`  |
| 1333   | Layout 1 | `93d1d2767bb4`  |
| 1329   | Layout 1 | `93d1d2767bb4`  |
| 1327   | Layout 1 | `93d1d2767bb4`  |
| 1324   | Layout 1 | `93d1d2767bb4`  |
| 1321   | Layout 1 | `93d1d2767bb4`  |
| 1319   | Layout 1 | `93d1d2767bb4`  |
| 1318   | Layout 1 | `93d1d2767bb4`  |
| 1316   | Layout 1 | `93d1d2767bb4`  |
| 1313   | Layout 1 | `93d1d2767bb4`  |
| 1311   | Layout 1 | `93d1d2767bb4`  |
| 1309   | Layout 1 | `93d1d2767bb4`  |
| 1304   | Layout 1 | `93d1d2767bb4`  |
| 1292   | Layout 1 | `93d1d2767bb4`  |
| 1286   | Layout 1 | `93d1d2767bb4`  |
| 1280   | Layout 1 | `93d1d2767bb4`  |
| 1276   | Layout 1 | `93d1d2767bb4`  |
| 1267   | Layout 1 | `93d1d2767bb4`  |
| 1261   | No file  | `93d1d2767bb4`  |
| 1256   | No file  | `93d1d2767bb4`  |
| 1250   | No file  | `93d1d2767bb4`  |
| 1246   | No file  | `93d1d2767bb4`  |
| 1239   | No file  | `93d1d2767bb4`  |
| 1230   | No file  | `93d1d2767bb4`  |
| 1226   | No file  | `93d1d2767bb4`  |
| 1220   | No file  | `93d1d2767bb4`  |
| 1217   | No file  | `93d1d2767bb4`  |
| 1211   | No file  | `93d1d2767bb4`  |
| 1210   | No file  | `93d1d2767bb4`  |
| 1208   | No file  | `93d1d2767bb4`  |
| 1203   | No file  | `93d1d2767bb4`  |
| 1197   | No file  | `93d1d2767bb4`  |
| 1194   | No file  | `93d1d2767bb4`  |
| 1192   | No file  | `93d1d2767bb4`  |
| 1187   | No file  | `93d1d2767bb4`  |
| 1183   | No file  | `93d1d2767bb4`  |
| 1177   | No file  | `93d1d2767bb4`  |
| 1173   | No file  | `93d1d2767bb4`  |
| 1167   | No file  | `93d1d2767bb4`  |
| 1164   | No file  | `93d1d2767bb4`  |
| 1156   | No file  | `93d1d2767bb4`  |
| 1149   | No file  | `93d1d2767bb4`  |
| 1144   | No file  | `93d1d2767bb4`  |
| 1137   | No file  | `93d1d2767bb4`  |
| 1132   | No file  | `93d1d2767bb4`  |
| 1127   | No file  | `93d1d2767bb4`  |
| 1122   | No file  | `93d1d2767bb4`  |
| 1118   | No file  | `93d1d2767bb4`  |
| 1114   | No file  | `93d1d2767bb4`  |
| 1109   | No file  | `93d1d2767bb4`  |
| 1102   | No file  | `93d1d2767bb4`  |
| 1096   | No file  | `93d1d2767bb4`  |
| 1088   | No file  | `93d1d2767bb4`  |
| 1081   | No file  | `93d1d2767bb4`  |
| 1076   | No file  | `93d1d2767bb4`  |
| 1069   | No file  | `93d1d2767bb4`  |
| 1064   | No file  | `93d1d2767bb4`  |
| 1058   | No file  | `93d1d2767bb4`  |
| 1051   | No file  | `93d1d2767bb4`  |
| 1044   | No file  | `93d1d2767bb4`  |
| 1036   | No file  | `93d1d2767bb4`  |
| 1026   | No file  | `93d1d2767bb4`  |
| 1016   | No file  | `93d1d2767bb4`  |
| 1009   | No file  | `93d1d2767bb4`  |
| 1005   | No file  | `93d1d2767bb4`  |
| 1000   | No file  | `93d1d2767bb4`  |
| 998    | No file  | `93d1d2767bb4`  |
| 990    | No file  | `93d1d2767bb4`  |
| 979    | No file  | `93d1d2767bb4`  |
| 972    | No file  | `93d1d2767bb4`  |
| 963    | No file  | `93d1d2767bb4`  |
| 955    | No file  | `93d1d2767bb4`  |
| 946    | No file  | `93d1d2767bb4`  |
| 938    | No file  | `93d1d2767bb4`  |
| 927    | No file  | `93d1d2767bb4`  |
| 911    | No file  | `93d1d2767bb4`  |
| 904    | No file  | `93d1d2767bb4`  |
| 899    | No file  | `93d1d2767bb4`  |
| 894    | No file  | `93d1d2767bb4`  |
| 885    | No file  | `93d1d2767bb4`  |
| 879    | No file  | `93d1d2767bb4`  |
| 872    | No file  | `93d1d2767bb4`  |
| 864    | No file  | `93d1d2767bb4`  |
| 855    | No file  | `93d1d2767bb4`  |
| 853    | No file  | `93d1d2767bb4`  |
| 845    | No file  | `93d1d2767bb4`  |
| 837    | No file  | `93d1d2767bb4`  |
| 829    | No file  | `93d1d2767bb4`  |
| 822    | No file  | `93d1d2767bb4`  |
| 814    | No file  | `93d1d2767bb4`  |
| 805    | No file  | `93d1d2767bb4`  |
| 794    | No file  | `93d1d2767bb4`  |
| 787    | No file  | `93d1d2767bb4`  |
| 780    | No file  | `93d1d2767bb4`  |
| 771    | No file  | `93d1d2767bb4`  |
| 760    | No file  | `93d1d2767bb4`  |
| 748    | No file  | `93d1d2767bb4`  |
| 741    | No file  | `93d1d2767bb4`  |
| 736    | No file  | `93d1d2767bb4`  |
| 731    | No file  | `93d1d2767bb4`  |
| 723    | No file  | `93d1d2767bb4`  |
| 711    | No file  | `93d1d2767bb4`  |
| 707    | No file  | `93d1d2767bb4`  |
| 697    | No file  | `93d1d2767bb4`  |
| 689    | No file  | `93d1d2767bb4`  |
| 683    | No file  | `93d1d2767bb4`  |
| 678    | No file  | `93d1d2767bb4`  |
| 670    | No file  | `93d1d2767bb4`  |
| 661    | No file  | `93d1d2767bb4`  |
| 656    | No file  | `93d1d2767bb4`  |
| 652    | No file  | `93d1d2767bb4`  |
| 643    | No file  | `93d1d2767bb4`  |
| 637    | No file  | `93d1d2767bb4`  |
| 630    | No file  | `93d1d2767bb4`  |
| 627    | No file  | `93d1d2767bb4`  |
| 621    | No file  | `93d1d2767bb4`  |
| 617    | No file  | `93d1d2767bb4`  |
| 615    | No file  | `93d1d2767bb4`  |
| 606    | No file  | `93d1d2767bb4`  |
| 599    | No file  | `93d1d2767bb4`  |
| 592    | No file  | `93d1d2767bb4`  |
| 586    | No file  | `93d1d2767bb4`  |
| 577    | No file  | `93d1d2767bb4`  |
| 569    | No file  | `93d1d2767bb4`  |
| 561    | No file  | `93d1d2767bb4`  |
| 554    | No file  | `93d1d2767bb4`  |
| 542    | No file  | `93d1d2767bb4`  |
| 532    | No file  | `93d1d2767bb4`  |
| 531    | No file  | `93d1d2767bb4`  |
| 526    | No file  | `93d1d2767bb4`  |
| 521    | No file  | `93d1d2767bb4`  |
| 517    | No file  | `93d1d2767bb4`  |
| 510    | No file  | `93d1d2767bb4`  |
| 508    | No file  | `93d1d2767bb4`  |
| 504    | No file  | `93d1d2767bb4`  |
| 497    | No file  | `93d1d2767bb4`  |
| 491    | No file  | `93d1d2767bb4`  |
| 485    | No file  | `93d1d2767bb4`  |
| 478    | No file  | `93d1d2767bb4`  |
| 472    | No file  | `93d1d2767bb4`  |
| 466    | No file  | `93d1d2767bb4`  |
| 457    | No file  | `93d1d2767bb4`  |
| 452    | No file  | `93d1d2767bb4`  |
| 449    | No file  | `93d1d2767bb4`  |
| 435    | No file  | `93d1d2767bb4`  |

<!-- versions:end -->

## Companion Files

| File                                              | Required | Role                                                                          |
| ------------------------------------------------- | -------- | ----------------------------------------------------------------------------- |
| `employeeclientspawnoffset.dbss`                  | Optional | `(character_key, index) -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| [`characterstatic.dbss`](characterstatic_dbss.md) | Optional | The character a `character_key` names; the handler links each key to its row  |

Ship names come from LOC type 6, `str_id1` = `character_key`, `str_id4` 0
("Epheria Sailboat" for `31001`).

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key` and `index` to u32 in both files.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

On client 3561 the file is 4 + 36 x 24 = 868 bytes.

### Row (24 bytes)

| Offset  | Type | Field            | Notes                                                                  |
| ------- | ---- | ---------------- | ---------------------------------------------------------------------- |
| `+0x00` | u32  | character_key    | Boat character, a `character_key` of `employeecharactership.dbss`      |
| `+0x04` | u32  | index            | Position number on that ship, from `0`                                 |
| `+0x08` | f32  | spawn_position_x | Whole numbers from `-450` to `430` (client 3474)                        |
| `+0x0C` | f32  | spawn_position_y | `300` or `700` (client 3474)                                           |
| `+0x10` | f32  | spawn_position_z | Whole numbers from `-1000` to `200` (client 3474)                       |
| `+0x14` | f32  | spawn_direction  | Whole numbers from `45` to `330` (client 3474)                          |

The rows are grouped by `index`, in the order 0, 1, 2, 3, 4 on client 3561
and 4, 1, 0, 3, 2 on clients 1784 and 3474, and the ships within a group are in no key order.

### `employeeclientspawnoffset.dbss`

Bare offset table into `employeeclientspawn.dbss` (no PABR magic, no
trailer).

| Offset  | Type              | Field | Notes                                       |
| ------- | ----------------- | ----- | ------------------------------------------- |
| `+0x00` | u32               | count | Equals the `employeeclientspawn.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                              |

### Offset Row (16 bytes)

| Offset  | Type | Field         | Notes                                                       |
| ------- | ---- | ------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | character_key | Ship of the row it points at                                |
| `+0x04` | u32  | index         | Position number of that row                                 |
| `+0x08` | u32  | data_offset   | Absolute offset of the row in `employeeclientspawn.dbss`, at `character_key` |
| `+0x0C` | u32  | data_size     | `24` on every row: the whole row |

The index rows are in another order than the file; on clients 1784 and
3474 every index row points at the row with its key.

## Layout 1

`character_key` and `index` are u16, and `data_size` is `20`.

### Row (20 bytes)

| Offset  | Type | Field            | Notes                                                                  |
| ------- | ---- | ---------------- | ---------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u16  | index | |
| `+0x04` | f32  | spawn_position_x | |
| `+0x08` | f32  | spawn_position_y | |
| `+0x0C` | f32  | spawn_position_z | |
| `+0x10` | f32  | spawn_direction | |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                                       |
| ------- | ---- | ------------- | ----------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u16  | index | |
| `+0x04` | u32  | data_offset | |
| `+0x08` | u32  | data_size | |

## Field Names

The `EmployeeShipSpawnPosition_Table` sheet of the version 1784 server
datasheets has the columns `CharacterKey`, `Index`, `SpawnPosition` (three
numbers, `100, 300, -450`) and `SpawnDirection`; its 36 rows match the file
on all 36 keys and all four values, on client 1784 and on client 3474. The
`.xlsx` copy of the sheet names each ship in a note column (`#DisplayName`,
`에페리아 범선` for `31001`). The client Lua has no getter for the table.

| Field            | Column                     |
| ---------------- | -------------------------- |
| character_key    | `CharacterKey`             |
| index            | `Index`                    |
| spawn_position_x | `SpawnPosition`, first     |
| spawn_position_y | `SpawnPosition`, second    |
| spawn_position_z | `SpawnPosition`, third     |
| spawn_direction  | `SpawnDirection`           |

## Notes

- Ships share their positions and differ in `spawn_direction`: the five
  Epheria Carracks (`31045`, `31054` to `31057`) have the same five
  positions, the Epheria Caravel (`31048`) and Galleass (`31049`) the same
  three, and the five ships with one sailor (Epheria Sailboat, Frigate,
  their Improved versions and the Bartali Sailboat) all stand it at
  `100, 300, -450`. The positions are therefore relative to the ship, not
  world coordinates.
- On client 3474, 12 of the 13 ships with an `employee_spawn_count` above
  `0` in `employeecharactership.dbss` have that many rows here (1, 3 or 5).
  The Panokseon (`31025`, `employee_spawn_count` 5) has no rows.

## Open Questions

### Panokseon Without Positions

The Panokseon (`31025`) has `employee_spawn_count` 5 in
`employeecharactership.dbss` but no row in this file on client 3474. The
client may fall back to a default position for its sailors, or the ship
does not show them.
