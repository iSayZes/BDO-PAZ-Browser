# `workertradeitem.bss` Format

## Purpose

The goods a worker trade company of older clients buys and sells: name, icon,
standard price and weight. [`workertrademainnode.bss`](workertrademainnode_bss.md)
holds what each trade city pays for them.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                  | Bytes | Records | Row bytes                  |
| ------ | ------------- | --------------------- | ----- | ------- | -------------------------- |
| 2      | 805 and later | `workertradeitem.bss` | 3,588 | 28 Row  | 28                         |
| 1      | 435 to 794    | `workertradeitem.bss` | 3,516 | 28 Row  | 118 to 136, 125 on average |

| Layout | File                  | Known            | Unknown    |
| ------ | --------------------- | ---------------- | ---------- |
| 2      | `workertradeitem.bss` | 3,588 B (100.0%) | 0 B (0.0%) |
| 1      | `workertradeitem.bss` | 3,516 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `9e89795d2f8c`  |
| 3561   | No file  | `9e89795d2f8c`  |
| 3537   | No file  | `9e89795d2f8c`  |
| 3483   | No file  | `9e89795d2f8c`  |
| 3482   | No file  | `9e89795d2f8c`  |
| 3474   | No file  | `9e89795d2f8c`  |
| 3473   | No file  | `9e89795d2f8c`  |
| 3464   | No file  | `9e89795d2f8c`  |
| 3458   | No file  | `9e89795d2f8c`  |
| 3454   | No file  | `9e89795d2f8c`  |
| 3444   | No file  | `9e89795d2f8c`  |
| 3435   | No file  | `9e89795d2f8c`  |
| 3426   | No file  | `9e89795d2f8c`  |
| 3418   | No file  | `9e89795d2f8c`  |
| 3412   | No file  | `9e89795d2f8c`  |
| 3402   | No file  | `9e89795d2f8c`  |
| 3396   | No file  | `9e89795d2f8c`  |
| 3387   | No file  | `9e89795d2f8c`  |
| 3381   | No file  | `9e89795d2f8c`  |
| 3373   | No file  | `9e89795d2f8c`  |
| 3364   | No file  | `9e89795d2f8c`  |
| 3356   | No file  | `9e89795d2f8c`  |
| 3349   | No file  | `9e89795d2f8c`  |
| 3342   | No file  | `9e89795d2f8c`  |
| 3335   | No file  | `9e89795d2f8c`  |
| 3326   | No file  | `9e89795d2f8c`  |
| 3321   | No file  | `9e89795d2f8c`  |
| 3314   | No file  | `9e89795d2f8c`  |
| 3303   | No file  | `9e89795d2f8c`  |
| 3302   | No file  | `9e89795d2f8c`  |
| 3293   | No file  | `9e89795d2f8c`  |
| 3283   | No file  | `9e89795d2f8c`  |
| 3275   | No file  | `9e89795d2f8c`  |
| 3267   | No file  | `9e89795d2f8c`  |
| 3258   | No file  | `9e89795d2f8c`  |
| 3251   | No file  | `9e89795d2f8c`  |
| 3242   | No file  | `9e89795d2f8c`  |
| 3235   | No file  | `9e89795d2f8c`  |
| 3229   | No file  | `9e89795d2f8c`  |
| 3212   | No file  | `9e89795d2f8c`  |
| 3203   | No file  | `9e89795d2f8c`  |
| 3193   | No file  | `9e89795d2f8c`  |
| 3186   | No file  | `9e89795d2f8c`  |
| 3177   | No file  | `9e89795d2f8c`  |
| 3169   | No file  | `9e89795d2f8c`  |
| 3158   | No file  | `9e89795d2f8c`  |
| 3151   | No file  | `9e89795d2f8c`  |
| 3144   | Layout 2 | `9e89795d2f8c`  |
| 3133   | Layout 2 | `9e89795d2f8c`  |
| 3125   | Layout 2 | `9e89795d2f8c`  |
| 3118   | Layout 2 | `9e89795d2f8c`  |
| 3111   | Layout 2 | `9e89795d2f8c`  |
| 3103   | Layout 2 | `9e89795d2f8c`  |
| 3095   | Layout 2 | `9e89795d2f8c`  |
| 3086   | Layout 2 | `9e89795d2f8c`  |
| 3072   | Layout 2 | `9e89795d2f8c`  |
| 3062   | Layout 2 | `9e89795d2f8c`  |
| 3052   | Layout 2 | `9e89795d2f8c`  |
| 3045   | Layout 2 | `9e89795d2f8c`  |
| 3037   | Layout 2 | `9e89795d2f8c`  |
| 3030   | Layout 2 | `9e89795d2f8c`  |
| 3021   | Layout 2 | `9e89795d2f8c`  |
| 3012   | Layout 2 | `9e89795d2f8c`  |
| 3002   | Layout 2 | `9e89795d2f8c`  |
| 2995   | Layout 2 | `9e89795d2f8c`  |
| 2987   | Layout 2 | `9e89795d2f8c`  |
| 2978   | Layout 2 | `9e89795d2f8c`  |
| 2970   | Layout 2 | `9e89795d2f8c`  |
| 2959   | Layout 2 | `9e89795d2f8c`  |
| 2951   | Layout 2 | `9e89795d2f8c`  |
| 2942   | Layout 2 | `9e89795d2f8c`  |
| 2935   | Layout 2 | `9e89795d2f8c`  |
| 2932   | Layout 2 | `9e89795d2f8c`  |
| 2923   | Layout 2 | `9e89795d2f8c`  |
| 2919   | Layout 2 | `9e89795d2f8c`  |
| 2907   | Layout 2 | `9e89795d2f8c`  |
| 2900   | Layout 2 | `9e89795d2f8c`  |
| 2891   | Layout 2 | `9e89795d2f8c`  |
| 2882   | Layout 2 | `9e89795d2f8c`  |
| 2872   | Layout 2 | `9e89795d2f8c`  |
| 2863   | Layout 2 | `9e89795d2f8c`  |
| 2855   | Layout 2 | `9e89795d2f8c`  |
| 2849   | Layout 2 | `9e89795d2f8c`  |
| 2844   | Layout 2 | `9e89795d2f8c`  |
| 2834   | Layout 2 | `9e89795d2f8c`  |
| 2825   | Layout 2 | `9e89795d2f8c`  |
| 2819   | Layout 2 | `9e89795d2f8c`  |
| 2811   | Layout 2 | `9e89795d2f8c`  |
| 2803   | Layout 2 | `9e89795d2f8c`  |
| 2794   | Layout 2 | `9e89795d2f8c`  |
| 2783   | Layout 2 | `9e89795d2f8c`  |
| 2774   | Layout 2 | `9e89795d2f8c`  |
| 2765   | Layout 2 | `9e89795d2f8c`  |
| 2756   | Layout 2 | `9e89795d2f8c`  |
| 2750   | Layout 2 | `9e89795d2f8c`  |
| 2743   | Layout 2 | `9e89795d2f8c`  |
| 2736   | Layout 2 | `9e89795d2f8c`  |
| 2726   | Layout 2 | `9e89795d2f8c`  |
| 2717   | Layout 2 | `9e89795d2f8c`  |
| 2709   | Layout 2 | `9e89795d2f8c`  |
| 2703   | Layout 2 | `9e89795d2f8c`  |
| 2695   | Layout 2 | `9e89795d2f8c`  |
| 2684   | Layout 2 | `9e89795d2f8c`  |
| 2672   | Layout 2 | `9e89795d2f8c`  |
| 2665   | Layout 2 | `9e89795d2f8c`  |
| 2657   | Layout 2 | `9e89795d2f8c`  |
| 2649   | Layout 2 | `9e89795d2f8c`  |
| 2644   | Layout 2 | `9e89795d2f8c`  |
| 2637   | Layout 2 | `9e89795d2f8c`  |
| 2629   | Layout 2 | `9e89795d2f8c`  |
| 2619   | Layout 2 | `9e89795d2f8c`  |
| 2612   | Layout 2 | `9e89795d2f8c`  |
| 2606   | Layout 2 | `9e89795d2f8c`  |
| 2602   | Layout 2 | `9e89795d2f8c`  |
| 2601   | Layout 2 | `9e89795d2f8c`  |
| 2592   | Layout 2 | `9e89795d2f8c`  |
| 2583   | Layout 2 | `9e89795d2f8c`  |
| 2575   | Layout 2 | `9e89795d2f8c`  |
| 2567   | Layout 2 | `9e89795d2f8c`  |
| 2560   | Layout 2 | `9e89795d2f8c`  |
| 2553   | Layout 2 | `9e89795d2f8c`  |
| 2545   | Layout 2 | `9e89795d2f8c`  |
| 2538   | Layout 2 | `9e89795d2f8c`  |
| 2529   | Layout 2 | `9e89795d2f8c`  |
| 2519   | Layout 2 | `9e89795d2f8c`  |
| 2513   | Layout 2 | `9e89795d2f8c`  |
| 2510   | Layout 2 | `9e89795d2f8c`  |
| 2507   | Layout 2 | `9e89795d2f8c`  |
| 2503   | Layout 2 | `9e89795d2f8c`  |
| 2498   | Layout 2 | `9e89795d2f8c`  |
| 2492   | Layout 2 | `9e89795d2f8c`  |
| 2487   | Layout 2 | `9e89795d2f8c`  |
| 2480   | Layout 2 | `9e89795d2f8c`  |
| 2474   | Layout 2 | `9e89795d2f8c`  |
| 2468   | Layout 2 | `9e89795d2f8c`  |
| 2460   | Layout 2 | `9e89795d2f8c`  |
| 2453   | Layout 2 | `9e89795d2f8c`  |
| 2444   | Layout 2 | `9e89795d2f8c`  |
| 2438   | Layout 2 | `9e89795d2f8c`  |
| 2434   | Layout 2 | `9e89795d2f8c`  |
| 2429   | Layout 2 | `9e89795d2f8c`  |
| 2421   | Layout 2 | `9e89795d2f8c`  |
| 2414   | Layout 2 | `9e89795d2f8c`  |
| 2407   | Layout 2 | `9e89795d2f8c`  |
| 2401   | Layout 2 | `9e89795d2f8c`  |
| 2397   | Layout 2 | `9e89795d2f8c`  |
| 2393   | Layout 2 | `9e89795d2f8c`  |
| 2384   | Layout 2 | `9e89795d2f8c`  |
| 2378   | Layout 2 | `9e89795d2f8c`  |
| 2372   | Layout 2 | `9e89795d2f8c`  |
| 2358   | Layout 2 | `9e89795d2f8c`  |
| 2352   | Layout 2 | `9e89795d2f8c`  |
| 2347   | Layout 2 | `9e89795d2f8c`  |
| 2343   | Layout 2 | `9e89795d2f8c`  |
| 2335   | Layout 2 | `9e89795d2f8c`  |
| 2327   | Layout 2 | `9e89795d2f8c`  |
| 2324   | Layout 2 | `9e89795d2f8c`  |
| 2319   | Layout 2 | `9e89795d2f8c`  |
| 2313   | Layout 2 | `9e89795d2f8c`  |
| 2308   | Layout 2 | `9e89795d2f8c`  |
| 2302   | Layout 2 | `9e89795d2f8c`  |
| 2295   | Layout 2 | `9e89795d2f8c`  |
| 2290   | Layout 2 | `9e89795d2f8c`  |
| 2284   | Layout 2 | `9e89795d2f8c`  |
| 2276   | Layout 2 | `9e89795d2f8c`  |
| 2269   | Layout 2 | `9e89795d2f8c`  |
| 2259   | Layout 2 | `9e89795d2f8c`  |
| 2250   | Layout 2 | `9e89795d2f8c`  |
| 2243   | Layout 2 | `9e89795d2f8c`  |
| 2235   | Layout 2 | `9e89795d2f8c`  |
| 2229   | Layout 2 | `9e89795d2f8c`  |
| 2224   | Layout 2 | `9e89795d2f8c`  |
| 2218   | Layout 2 | `9e89795d2f8c`  |
| 2215   | Layout 2 | `9e89795d2f8c`  |
| 2207   | Layout 2 | `9e89795d2f8c`  |
| 2203   | Layout 2 | `9e89795d2f8c`  |
| 2196   | Layout 2 | `9e89795d2f8c`  |
| 2192   | Layout 2 | `9e89795d2f8c`  |
| 2189   | Layout 2 | `9e89795d2f8c`  |
| 2183   | Layout 2 | `9e89795d2f8c`  |
| 2179   | Layout 2 | `9e89795d2f8c`  |
| 2171   | Layout 2 | `9e89795d2f8c`  |
| 2163   | Layout 2 | `9e89795d2f8c`  |
| 2156   | Layout 2 | `9e89795d2f8c`  |
| 2151   | Layout 2 | `9e89795d2f8c`  |
| 2147   | Layout 2 | `9e89795d2f8c`  |
| 2142   | Layout 2 | `9e89795d2f8c`  |
| 2138   | Layout 2 | `9e89795d2f8c`  |
| 2134   | Layout 2 | `9e89795d2f8c`  |
| 2130   | Layout 2 | `9e89795d2f8c`  |
| 2122   | Layout 2 | `9e89795d2f8c`  |
| 2107   | Layout 2 | `9e89795d2f8c`  |
| 2098   | Layout 2 | `9e89795d2f8c`  |
| 2089   | Layout 2 | `9e89795d2f8c`  |
| 2081   | Layout 2 | `9e89795d2f8c`  |
| 2073   | Layout 2 | `9e89795d2f8c`  |
| 2067   | Layout 2 | `9e89795d2f8c`  |
| 2063   | Layout 2 | `9e89795d2f8c`  |
| 2059   | Layout 2 | `9e89795d2f8c`  |
| 2052   | Layout 2 | `9e89795d2f8c`  |
| 2044   | Layout 2 | `9e89795d2f8c`  |
| 2039   | Layout 2 | `9e89795d2f8c`  |
| 2032   | Layout 2 | `9e89795d2f8c`  |
| 2025   | Layout 2 | `9e89795d2f8c`  |
| 2011   | Layout 2 | `9e89795d2f8c`  |
| 2005   | Layout 2 | `9e89795d2f8c`  |
| 2000   | Layout 2 | `9e89795d2f8c`  |
| 1996   | Layout 2 | `9e89795d2f8c`  |
| 1991   | Layout 2 | `9e89795d2f8c`  |
| 1985   | Layout 2 | `9e89795d2f8c`  |
| 1980   | Layout 2 | `9e89795d2f8c`  |
| 1969   | Layout 2 | `9e89795d2f8c`  |
| 1964   | Layout 2 | `9e89795d2f8c`  |
| 1958   | Layout 2 | `9e89795d2f8c`  |
| 1950   | Layout 2 | `9e89795d2f8c`  |
| 1945   | Layout 2 | `9e89795d2f8c`  |
| 1937   | Layout 2 | `9e89795d2f8c`  |
| 1933   | Layout 2 | `9e89795d2f8c`  |
| 1927   | Layout 2 | `9e89795d2f8c`  |
| 1921   | Layout 2 | `9e89795d2f8c`  |
| 1914   | Layout 2 | `9e89795d2f8c`  |
| 1908   | Layout 2 | `9e89795d2f8c`  |
| 1897   | Layout 2 | `9e89795d2f8c`  |
| 1892   | Layout 2 | `9e89795d2f8c`  |
| 1886   | Layout 2 | `9e89795d2f8c`  |
| 1881   | Layout 2 | `9e89795d2f8c`  |
| 1871   | Layout 2 | `9e89795d2f8c`  |
| 1866   | Layout 2 | `9e89795d2f8c`  |
| 1862   | Layout 2 | `9e89795d2f8c`  |
| 1854   | Layout 2 | `9e89795d2f8c`  |
| 1846   | Layout 2 | `9e89795d2f8c`  |
| 1838   | Layout 2 | `9e89795d2f8c`  |
| 1832   | Layout 2 | `9e89795d2f8c`  |
| 1826   | Layout 2 | `9e89795d2f8c`  |
| 1822   | Layout 2 | `9e89795d2f8c`  |
| 1818   | Layout 2 | `9e89795d2f8c`  |
| 1804   | Layout 2 | `9e89795d2f8c`  |
| 1794   | Layout 2 | `9e89795d2f8c`  |
| 1790   | Layout 2 | `9e89795d2f8c`  |
| 1784   | Layout 2 | `9e89795d2f8c`  |
| 1774   | Layout 2 | `9e89795d2f8c`  |
| 1771   | Layout 2 | `9e89795d2f8c`  |
| 1762   | Layout 2 | `9e89795d2f8c`  |
| 1759   | Layout 2 | `9e89795d2f8c`  |
| 1754   | Layout 2 | `9e89795d2f8c`  |
| 1749   | Layout 2 | `9e89795d2f8c`  |
| 1743   | Layout 2 | `9e89795d2f8c`  |
| 1737   | Layout 2 | `9e89795d2f8c`  |
| 1731   | Layout 2 | `9e89795d2f8c`  |
| 1725   | Layout 2 | `9e89795d2f8c`  |
| 1717   | Layout 2 | `9e89795d2f8c`  |
| 1710   | Layout 2 | `9e89795d2f8c`  |
| 1704   | Layout 2 | `9e89795d2f8c`  |
| 1698   | Layout 2 | `9e89795d2f8c`  |
| 1690   | Layout 2 | `9e89795d2f8c`  |
| 1685   | Layout 2 | `9e89795d2f8c`  |
| 1680   | Layout 2 | `9e89795d2f8c`  |
| 1674   | Layout 2 | `9e89795d2f8c`  |
| 1668   | Layout 2 | `9e89795d2f8c`  |
| 1659   | Layout 2 | `9e89795d2f8c`  |
| 1649   | Layout 2 | `9e89795d2f8c`  |
| 1642   | Layout 2 | `9e89795d2f8c`  |
| 1636   | Layout 2 | `9e89795d2f8c`  |
| 1628   | Layout 2 | `9e89795d2f8c`  |
| 1622   | Layout 2 | `9e89795d2f8c`  |
| 1614   | Layout 2 | `9e89795d2f8c`  |
| 1608   | Layout 2 | `9e89795d2f8c`  |
| 1602   | Layout 2 | `9e89795d2f8c`  |
| 1598   | Layout 2 | `9e89795d2f8c`  |
| 1594   | Layout 2 | `9e89795d2f8c`  |
| 1590   | Layout 2 | `9e89795d2f8c`  |
| 1587   | Layout 2 | `9e89795d2f8c`  |
| 1584   | Layout 2 | `9e89795d2f8c`  |
| 1579   | Layout 2 | `9e89795d2f8c`  |
| 1572   | Layout 2 | `9e89795d2f8c`  |
| 1565   | Layout 2 | `9e89795d2f8c`  |
| 1559   | Layout 2 | `9e89795d2f8c`  |
| 1554   | Layout 2 | `9e89795d2f8c`  |
| 1547   | Layout 2 | `9e89795d2f8c`  |
| 1537   | Layout 2 | `9e89795d2f8c`  |
| 1529   | Layout 2 | `9e89795d2f8c`  |
| 1524   | Layout 2 | `9e89795d2f8c`  |
| 1519   | Layout 2 | `9e89795d2f8c`  |
| 1509   | Layout 2 | `9e89795d2f8c`  |
| 1506   | Layout 2 | `9e89795d2f8c`  |
| 1504   | Layout 2 | `9e89795d2f8c`  |
| 1500   | Layout 2 | `9e89795d2f8c`  |
| 1493   | Layout 2 | `9e89795d2f8c`  |
| 1489   | Layout 2 | `9e89795d2f8c`  |
| 1485   | Layout 2 | `9e89795d2f8c`  |
| 1481   | Layout 2 | `9e89795d2f8c`  |
| 1474   | Layout 2 | `9e89795d2f8c`  |
| 1466   | Layout 2 | `9e89795d2f8c`  |
| 1462   | Layout 2 | `9e89795d2f8c`  |
| 1459   | Layout 2 | `9e89795d2f8c`  |
| 1453   | Layout 2 | `9e89795d2f8c`  |
| 1450   | Layout 2 | `9e89795d2f8c`  |
| 1445   | Layout 2 | `9e89795d2f8c`  |
| 1439   | Layout 2 | `9e89795d2f8c`  |
| 1433   | Layout 2 | `9e89795d2f8c`  |
| 1430   | Layout 2 | `9e89795d2f8c`  |
| 1426   | Layout 2 | `9e89795d2f8c`  |
| 1421   | Layout 2 | `9e89795d2f8c`  |
| 1417   | Layout 2 | `9e89795d2f8c`  |
| 1416   | Layout 2 | `9e89795d2f8c`  |
| 1409   | Layout 2 | `9e89795d2f8c`  |
| 1405   | Layout 2 | `9e89795d2f8c`  |
| 1401   | Layout 2 | `9e89795d2f8c`  |
| 1396   | Layout 2 | `9e89795d2f8c`  |
| 1391   | Layout 2 | `9e89795d2f8c`  |
| 1390   | Layout 2 | `9e89795d2f8c`  |
| 1386   | Layout 2 | `9e89795d2f8c`  |
| 1381   | Layout 2 | `9e89795d2f8c`  |
| 1379   | Layout 2 | `9e89795d2f8c`  |
| 1372   | Layout 2 | `9e89795d2f8c`  |
| 1366   | Layout 2 | `9e89795d2f8c`  |
| 1364   | Layout 2 | `9e89795d2f8c`  |
| 1363   | Layout 2 | `9e89795d2f8c`  |
| 1360   | Layout 2 | `9e89795d2f8c`  |
| 1358   | Layout 2 | `9e89795d2f8c`  |
| 1355   | Layout 2 | `9e89795d2f8c`  |
| 1351   | Layout 2 | `9e89795d2f8c`  |
| 1348   | Layout 2 | `9e89795d2f8c`  |
| 1346   | Layout 2 | `9e89795d2f8c`  |
| 1341   | Layout 2 | `9e89795d2f8c`  |
| 1340   | Layout 2 | `9e89795d2f8c`  |
| 1338   | Layout 2 | `9e89795d2f8c`  |
| 1335   | Layout 2 | `9e89795d2f8c`  |
| 1333   | Layout 2 | `9e89795d2f8c`  |
| 1329   | Layout 2 | `9e89795d2f8c`  |
| 1327   | Layout 2 | `9e89795d2f8c`  |
| 1324   | Layout 2 | `9e89795d2f8c`  |
| 1321   | Layout 2 | `9e89795d2f8c`  |
| 1319   | Layout 2 | `9e89795d2f8c`  |
| 1318   | Layout 2 | `9e89795d2f8c`  |
| 1316   | Layout 2 | `9e89795d2f8c`  |
| 1313   | Layout 2 | `9e89795d2f8c`  |
| 1311   | Layout 2 | `9e89795d2f8c`  |
| 1309   | Layout 2 | `9e89795d2f8c`  |
| 1304   | Layout 2 | `9e89795d2f8c`  |
| 1292   | Layout 2 | `9e89795d2f8c`  |
| 1286   | Layout 2 | `9e89795d2f8c`  |
| 1280   | Layout 2 | `9e89795d2f8c`  |
| 1276   | Layout 2 | `9e89795d2f8c`  |
| 1267   | Layout 2 | `9e89795d2f8c`  |
| 1261   | Layout 2 | `9e89795d2f8c`  |
| 1256   | Layout 2 | `9e89795d2f8c`  |
| 1250   | Layout 2 | `9e89795d2f8c`  |
| 1246   | Layout 2 | `9e89795d2f8c`  |
| 1239   | Layout 2 | `9e89795d2f8c`  |
| 1230   | Layout 2 | `9e89795d2f8c`  |
| 1226   | Layout 2 | `9e89795d2f8c`  |
| 1220   | Layout 2 | `9e89795d2f8c`  |
| 1217   | Layout 2 | `9e89795d2f8c`  |
| 1211   | Layout 2 | `9e89795d2f8c`  |
| 1210   | Layout 2 | `9e89795d2f8c`  |
| 1208   | Layout 2 | `9e89795d2f8c`  |
| 1203   | Layout 2 | `9e89795d2f8c`  |
| 1197   | Layout 2 | `9e89795d2f8c`  |
| 1194   | Layout 2 | `9e89795d2f8c`  |
| 1192   | Layout 2 | `9e89795d2f8c`  |
| 1187   | Layout 2 | `9e89795d2f8c`  |
| 1183   | Layout 2 | `9e89795d2f8c`  |
| 1177   | Layout 2 | `9e89795d2f8c`  |
| 1173   | Layout 2 | `9e89795d2f8c`  |
| 1167   | Layout 2 | `9e89795d2f8c`  |
| 1164   | Layout 2 | `9e89795d2f8c`  |
| 1156   | Layout 2 | `9e89795d2f8c`  |
| 1149   | Layout 2 | `9e89795d2f8c`  |
| 1144   | Layout 2 | `9e89795d2f8c`  |
| 1137   | Layout 2 | `9e89795d2f8c`  |
| 1132   | Layout 2 | `9e89795d2f8c`  |
| 1127   | Layout 2 | `9e89795d2f8c`  |
| 1122   | Layout 2 | `9e89795d2f8c`  |
| 1118   | Layout 2 | `9e89795d2f8c`  |
| 1114   | Layout 2 | `9e89795d2f8c`  |
| 1109   | Layout 2 | `9e89795d2f8c`  |
| 1102   | Layout 2 | `9e89795d2f8c`  |
| 1096   | Layout 2 | `9e89795d2f8c`  |
| 1088   | Layout 2 | `9e89795d2f8c`  |
| 1081   | Layout 2 | `9e89795d2f8c`  |
| 1076   | Layout 2 | `9e89795d2f8c`  |
| 1069   | Layout 2 | `9e89795d2f8c`  |
| 1064   | Layout 2 | `9e89795d2f8c`  |
| 1058   | Layout 2 | `9e89795d2f8c`  |
| 1051   | Layout 2 | `9e89795d2f8c`  |
| 1044   | Layout 2 | `9e89795d2f8c`  |
| 1036   | Layout 2 | `9e89795d2f8c`  |
| 1026   | Layout 2 | `9e89795d2f8c`  |
| 1016   | Layout 2 | `9e89795d2f8c`  |
| 1009   | Layout 2 | `9e89795d2f8c`  |
| 1005   | Layout 2 | `9e89795d2f8c`  |
| 1000   | Layout 2 | `9e89795d2f8c`  |
| 998    | Layout 2 | `9e89795d2f8c`  |
| 990    | Layout 2 | `9e89795d2f8c`  |
| 979    | Layout 2 | `9e89795d2f8c`  |
| 972    | Layout 2 | `9e89795d2f8c`  |
| 963    | Layout 2 | `9e89795d2f8c`  |
| 955    | Layout 2 | `9e89795d2f8c`  |
| 946    | Layout 2 | `9e89795d2f8c`  |
| 938    | Layout 2 | `9e89795d2f8c`  |
| 927    | Layout 2 | `9e89795d2f8c`  |
| 911    | Layout 2 | `9e89795d2f8c`  |
| 904    | Layout 2 | `9e89795d2f8c`  |
| 899    | Layout 2 | `9e89795d2f8c`  |
| 894    | Layout 2 | `9e89795d2f8c`  |
| 885    | Layout 2 | `9e89795d2f8c`  |
| 879    | Layout 2 | `9e89795d2f8c`  |
| 872    | Layout 2 | `9e89795d2f8c`  |
| 864    | Layout 2 | `9e89795d2f8c`  |
| 855    | Layout 2 | `9e89795d2f8c`  |
| 853    | Layout 2 | `9e89795d2f8c`  |
| 845    | Layout 2 | `9e89795d2f8c`  |
| 837    | Layout 2 | `9e89795d2f8c`  |
| 829    | Layout 2 | `9e89795d2f8c`  |
| 822    | Layout 2 | `9e89795d2f8c`  |
| 814    | Layout 2 | `9e89795d2f8c`  |
| 805    | Layout 2 | `9e89795d2f8c`  |
| 794    | Layout 1 | `9e89795d2f8c`  |
| 787    | Layout 1 | `9e89795d2f8c`  |
| 780    | Layout 1 | `9e89795d2f8c`  |
| 771    | Layout 1 | `9e89795d2f8c`  |
| 760    | Layout 1 | `9e89795d2f8c`  |
| 748    | Layout 1 | `9e89795d2f8c`  |
| 741    | Layout 1 | `9e89795d2f8c`  |
| 736    | Layout 1 | `9e89795d2f8c`  |
| 731    | Layout 1 | `9e89795d2f8c`  |
| 723    | Layout 1 | `9e89795d2f8c`  |
| 711    | Layout 1 | `9e89795d2f8c`  |
| 707    | Layout 1 | `9e89795d2f8c`  |
| 697    | Layout 1 | `9e89795d2f8c`  |
| 689    | Layout 1 | `9e89795d2f8c`  |
| 683    | Layout 1 | `9e89795d2f8c`  |
| 678    | Layout 1 | `9e89795d2f8c`  |
| 670    | Layout 1 | `9e89795d2f8c`  |
| 661    | Layout 1 | `9e89795d2f8c`  |
| 656    | Layout 1 | `9e89795d2f8c`  |
| 652    | Layout 1 | `9e89795d2f8c`  |
| 643    | Layout 1 | `9e89795d2f8c`  |
| 637    | Layout 1 | `9e89795d2f8c`  |
| 630    | Layout 1 | `9e89795d2f8c`  |
| 627    | Layout 1 | `9e89795d2f8c`  |
| 621    | Layout 1 | `9e89795d2f8c`  |
| 617    | Layout 1 | `9e89795d2f8c`  |
| 615    | Layout 1 | `9e89795d2f8c`  |
| 606    | Layout 1 | `9e89795d2f8c`  |
| 599    | Layout 1 | `9e89795d2f8c`  |
| 592    | Layout 1 | `9e89795d2f8c`  |
| 586    | Layout 1 | `9e89795d2f8c`  |
| 577    | Layout 1 | `9e89795d2f8c`  |
| 569    | Layout 1 | `9e89795d2f8c`  |
| 561    | Layout 1 | `9e89795d2f8c`  |
| 554    | Layout 1 | `9e89795d2f8c`  |
| 542    | Layout 1 | `9e89795d2f8c`  |
| 532    | Layout 1 | `9e89795d2f8c`  |
| 531    | Layout 1 | `9e89795d2f8c`  |
| 526    | Layout 1 | `9e89795d2f8c`  |
| 521    | Layout 1 | `9e89795d2f8c`  |
| 517    | Layout 1 | `9e89795d2f8c`  |
| 510    | Layout 1 | `9e89795d2f8c`  |
| 508    | Layout 1 | `9e89795d2f8c`  |
| 504    | Layout 1 | `9e89795d2f8c`  |
| 497    | Layout 1 | `9e89795d2f8c`  |
| 491    | Layout 1 | `9e89795d2f8c`  |
| 485    | Layout 1 | `9e89795d2f8c`  |
| 478    | Layout 1 | `9e89795d2f8c`  |
| 472    | Layout 1 | `9e89795d2f8c`  |
| 466    | Layout 1 | `9e89795d2f8c`  |
| 457    | Layout 1 | `9e89795d2f8c`  |
| 452    | Layout 1 | `9e89795d2f8c`  |
| 449    | Layout 1 | `9e89795d2f8c`  |
| 435    | Layout 1 | `9e89795d2f8c`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type         | Field              | Notes                             |
| ------------------- | ------------ | ------------------ | --------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                      |
| `+0x04`             | u32          | count              | Number of trade items             |
| `+0x08`             | Row[count]   | rows               | See Row                           |
| `rows+0x00`         | String Table | string_table       | See String Table                  |
| `string_table+0x00` | u32          | string_table_start | Absolute offset of `string_count` |
| `string_table+0x04` | u32          | zero               | Always `0`                        |

### Row (28 bytes)

| Offset  | Type | Field              | Notes                                                                          |
| ------- | ---- | ------------------ | ------------------------------------------------------------------------------ |
| `+0x00` | u32  | trade_item_key     | `1` to `28` on client 1784                                                     |
| `+0x04` | u32  | name_ref           | String table index of the Korean name                                          |
| `+0x08` | i64  | standard_price     | `30` to `4,500` (client 1784)                                                  |
| `+0x10` | u32  | trade_item_key_dup | Equals `trade_item_key`                                                        |
| `+0x14` | u32  | icon_ref           | String table index of the icon path, e.g. `New_Icon/10_WokerTradeItem/001.dds` |
| `+0x18` | u32  | weight             | `2` to `200` (client 1784)                                                     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                |
| ------- | ------------------ | ------------ | -------------------- |
| `+0x00` | u32                | string_count | Number of strings    |
| `+0x04` | pstr[string_count] | strings      | Names and icon paths |

## Layout 1

Only the framing and the way a text is stored differ from Layout 2: the rows start
after the count, and each text is written into its row.

### File Layout

No `PABR` magic, no string table and no trailer.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 36 bytes + name and icon path)

| Offset           | Type  | Field              | Notes       |
| ---------------- | ----- | ------------------ | ----------- |
| `+0x00`          | u32   | trade_item_key     |             |
| `+0x04`          | str16 | name_kr            | Korean name |
| `name_kr+0x00`   | i64   | standard_price     |             |
| `name_kr+0x08`   | u32   | trade_item_key_dup |             |
| `name_kr+0x0C`   | str16 | icon_path          |             |
| `icon_path+0x00` | u32   | weight             |             |

## Field Names

The names are the columns of the `TradeItem_Table` sheet of the version 1784
server datasheets (`TradeItemKey`, `Name`, `StandardPrice`, `IconImageFile`,
`Weight`). All 28 rows of client 1784 equal the sheet in every column.

## Notes

- I found no LOC type with these names, so the handler shows the Korean ones.
- The icons are files under `ui_texture/icon/`.
