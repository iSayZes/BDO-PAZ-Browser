# `battleroyalechangeclass.bss` Format

## Purpose

The class a player turns into in the battle royale (Shadow Arena): per
character its class type and the character that shows the effect. Clients 1774
to 2538 ship the file with no rows, and it is gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------------------- | ----- | -------------- | --------- |
| 1      | 1016 and later | `battleroyalechangeclass.bss` | 20    | 1 String Table | 4         |

| Layout | File                          | Known         | Unknown    |
| ------ | ----------------------------- | ------------- | ---------- |
| 1      | `battleroyalechangeclass.bss` | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `2902bb9e1f6a`  |
| 3561   | No file  | `2902bb9e1f6a`  |
| 3537   | No file  | `2902bb9e1f6a`  |
| 3483   | No file  | `2902bb9e1f6a`  |
| 3482   | No file  | `2902bb9e1f6a`  |
| 3474   | No file  | `2902bb9e1f6a`  |
| 3473   | No file  | `2902bb9e1f6a`  |
| 3464   | No file  | `2902bb9e1f6a`  |
| 3458   | No file  | `2902bb9e1f6a`  |
| 3454   | No file  | `2902bb9e1f6a`  |
| 3444   | No file  | `2902bb9e1f6a`  |
| 3435   | No file  | `2902bb9e1f6a`  |
| 3426   | No file  | `2902bb9e1f6a`  |
| 3418   | No file  | `2902bb9e1f6a`  |
| 3412   | No file  | `2902bb9e1f6a`  |
| 3402   | No file  | `2902bb9e1f6a`  |
| 3396   | No file  | `2902bb9e1f6a`  |
| 3387   | No file  | `2902bb9e1f6a`  |
| 3381   | No file  | `2902bb9e1f6a`  |
| 3373   | No file  | `2902bb9e1f6a`  |
| 3364   | No file  | `2902bb9e1f6a`  |
| 3356   | No file  | `2902bb9e1f6a`  |
| 3349   | No file  | `2902bb9e1f6a`  |
| 3342   | No file  | `2902bb9e1f6a`  |
| 3335   | No file  | `2902bb9e1f6a`  |
| 3326   | No file  | `2902bb9e1f6a`  |
| 3321   | No file  | `2902bb9e1f6a`  |
| 3314   | No file  | `2902bb9e1f6a`  |
| 3303   | No file  | `2902bb9e1f6a`  |
| 3302   | No file  | `2902bb9e1f6a`  |
| 3293   | No file  | `2902bb9e1f6a`  |
| 3283   | No file  | `2902bb9e1f6a`  |
| 3275   | No file  | `2902bb9e1f6a`  |
| 3267   | No file  | `2902bb9e1f6a`  |
| 3258   | No file  | `2902bb9e1f6a`  |
| 3251   | No file  | `2902bb9e1f6a`  |
| 3242   | No file  | `2902bb9e1f6a`  |
| 3235   | No file  | `2902bb9e1f6a`  |
| 3229   | No file  | `2902bb9e1f6a`  |
| 3212   | No file  | `2902bb9e1f6a`  |
| 3203   | No file  | `2902bb9e1f6a`  |
| 3193   | No file  | `2902bb9e1f6a`  |
| 3186   | No file  | `2902bb9e1f6a`  |
| 3177   | No file  | `2902bb9e1f6a`  |
| 3169   | No file  | `2902bb9e1f6a`  |
| 3158   | No file  | `2902bb9e1f6a`  |
| 3151   | No file  | `2902bb9e1f6a`  |
| 3144   | No file  | `2902bb9e1f6a`  |
| 3133   | No file  | `2902bb9e1f6a`  |
| 3125   | No file  | `2902bb9e1f6a`  |
| 3118   | No file  | `2902bb9e1f6a`  |
| 3111   | No file  | `2902bb9e1f6a`  |
| 3103   | No file  | `2902bb9e1f6a`  |
| 3095   | No file  | `2902bb9e1f6a`  |
| 3086   | No file  | `2902bb9e1f6a`  |
| 3072   | No file  | `2902bb9e1f6a`  |
| 3062   | No file  | `2902bb9e1f6a`  |
| 3052   | No file  | `2902bb9e1f6a`  |
| 3045   | No file  | `2902bb9e1f6a`  |
| 3037   | No file  | `2902bb9e1f6a`  |
| 3030   | No file  | `2902bb9e1f6a`  |
| 3021   | No file  | `2902bb9e1f6a`  |
| 3012   | No file  | `2902bb9e1f6a`  |
| 3002   | No file  | `2902bb9e1f6a`  |
| 2995   | No file  | `2902bb9e1f6a`  |
| 2987   | No file  | `2902bb9e1f6a`  |
| 2978   | No file  | `2902bb9e1f6a`  |
| 2970   | No file  | `2902bb9e1f6a`  |
| 2959   | No file  | `2902bb9e1f6a`  |
| 2951   | No file  | `2902bb9e1f6a`  |
| 2942   | No file  | `2902bb9e1f6a`  |
| 2935   | No file  | `2902bb9e1f6a`  |
| 2932   | No file  | `2902bb9e1f6a`  |
| 2923   | No file  | `2902bb9e1f6a`  |
| 2919   | No file  | `2902bb9e1f6a`  |
| 2907   | No file  | `2902bb9e1f6a`  |
| 2900   | No file  | `2902bb9e1f6a`  |
| 2891   | No file  | `2902bb9e1f6a`  |
| 2882   | No file  | `2902bb9e1f6a`  |
| 2872   | No file  | `2902bb9e1f6a`  |
| 2863   | No file  | `2902bb9e1f6a`  |
| 2855   | No file  | `2902bb9e1f6a`  |
| 2849   | No file  | `2902bb9e1f6a`  |
| 2844   | No file  | `2902bb9e1f6a`  |
| 2834   | No file  | `2902bb9e1f6a`  |
| 2825   | No file  | `2902bb9e1f6a`  |
| 2819   | No file  | `2902bb9e1f6a`  |
| 2811   | No file  | `2902bb9e1f6a`  |
| 2803   | No file  | `2902bb9e1f6a`  |
| 2794   | No file  | `2902bb9e1f6a`  |
| 2783   | No file  | `2902bb9e1f6a`  |
| 2774   | No file  | `2902bb9e1f6a`  |
| 2765   | No file  | `2902bb9e1f6a`  |
| 2756   | No file  | `2902bb9e1f6a`  |
| 2750   | No file  | `2902bb9e1f6a`  |
| 2743   | No file  | `2902bb9e1f6a`  |
| 2736   | No file  | `2902bb9e1f6a`  |
| 2726   | No file  | `2902bb9e1f6a`  |
| 2717   | No file  | `2902bb9e1f6a`  |
| 2709   | No file  | `2902bb9e1f6a`  |
| 2703   | No file  | `2902bb9e1f6a`  |
| 2695   | No file  | `2902bb9e1f6a`  |
| 2684   | No file  | `2902bb9e1f6a`  |
| 2672   | No file  | `2902bb9e1f6a`  |
| 2665   | No file  | `2902bb9e1f6a`  |
| 2657   | No file  | `2902bb9e1f6a`  |
| 2649   | No file  | `2902bb9e1f6a`  |
| 2644   | No file  | `2902bb9e1f6a`  |
| 2637   | No file  | `2902bb9e1f6a`  |
| 2629   | No file  | `2902bb9e1f6a`  |
| 2619   | No file  | `2902bb9e1f6a`  |
| 2612   | No file  | `2902bb9e1f6a`  |
| 2606   | No file  | `2902bb9e1f6a`  |
| 2602   | No file  | `2902bb9e1f6a`  |
| 2601   | No file  | `2902bb9e1f6a`  |
| 2592   | No file  | `2902bb9e1f6a`  |
| 2583   | No file  | `2902bb9e1f6a`  |
| 2575   | No file  | `2902bb9e1f6a`  |
| 2567   | No file  | `2902bb9e1f6a`  |
| 2560   | No file  | `2902bb9e1f6a`  |
| 2553   | No file  | `2902bb9e1f6a`  |
| 2545   | No file  | `2902bb9e1f6a`  |
| 2538   | Layout 1 | `2902bb9e1f6a`  |
| 2529   | Layout 1 | `2902bb9e1f6a`  |
| 2519   | Layout 1 | `2902bb9e1f6a`  |
| 2513   | Layout 1 | `2902bb9e1f6a`  |
| 2510   | Layout 1 | `2902bb9e1f6a`  |
| 2507   | Layout 1 | `2902bb9e1f6a`  |
| 2503   | Layout 1 | `2902bb9e1f6a`  |
| 2498   | Layout 1 | `2902bb9e1f6a`  |
| 2492   | Layout 1 | `2902bb9e1f6a`  |
| 2487   | Layout 1 | `2902bb9e1f6a`  |
| 2480   | Layout 1 | `2902bb9e1f6a`  |
| 2474   | Layout 1 | `2902bb9e1f6a`  |
| 2468   | Layout 1 | `2902bb9e1f6a`  |
| 2460   | Layout 1 | `2902bb9e1f6a`  |
| 2453   | Layout 1 | `2902bb9e1f6a`  |
| 2444   | Layout 1 | `2902bb9e1f6a`  |
| 2438   | Layout 1 | `2902bb9e1f6a`  |
| 2434   | Layout 1 | `2902bb9e1f6a`  |
| 2429   | Layout 1 | `2902bb9e1f6a`  |
| 2421   | Layout 1 | `2902bb9e1f6a`  |
| 2414   | Layout 1 | `2902bb9e1f6a`  |
| 2407   | Layout 1 | `2902bb9e1f6a`  |
| 2401   | Layout 1 | `2902bb9e1f6a`  |
| 2397   | Layout 1 | `2902bb9e1f6a`  |
| 2393   | Layout 1 | `2902bb9e1f6a`  |
| 2384   | Layout 1 | `2902bb9e1f6a`  |
| 2378   | Layout 1 | `2902bb9e1f6a`  |
| 2372   | Layout 1 | `2902bb9e1f6a`  |
| 2358   | Layout 1 | `2902bb9e1f6a`  |
| 2352   | Layout 1 | `2902bb9e1f6a`  |
| 2347   | Layout 1 | `2902bb9e1f6a`  |
| 2343   | Layout 1 | `2902bb9e1f6a`  |
| 2335   | Layout 1 | `2902bb9e1f6a`  |
| 2327   | Layout 1 | `2902bb9e1f6a`  |
| 2324   | Layout 1 | `2902bb9e1f6a`  |
| 2319   | Layout 1 | `2902bb9e1f6a`  |
| 2313   | Layout 1 | `2902bb9e1f6a`  |
| 2308   | Layout 1 | `2902bb9e1f6a`  |
| 2302   | Layout 1 | `2902bb9e1f6a`  |
| 2295   | Layout 1 | `2902bb9e1f6a`  |
| 2290   | Layout 1 | `2902bb9e1f6a`  |
| 2284   | Layout 1 | `2902bb9e1f6a`  |
| 2276   | Layout 1 | `2902bb9e1f6a`  |
| 2269   | Layout 1 | `2902bb9e1f6a`  |
| 2259   | Layout 1 | `2902bb9e1f6a`  |
| 2250   | Layout 1 | `2902bb9e1f6a`  |
| 2243   | Layout 1 | `2902bb9e1f6a`  |
| 2235   | Layout 1 | `2902bb9e1f6a`  |
| 2229   | Layout 1 | `2902bb9e1f6a`  |
| 2224   | Layout 1 | `2902bb9e1f6a`  |
| 2218   | Layout 1 | `2902bb9e1f6a`  |
| 2215   | Layout 1 | `2902bb9e1f6a`  |
| 2207   | Layout 1 | `2902bb9e1f6a`  |
| 2203   | Layout 1 | `2902bb9e1f6a`  |
| 2196   | Layout 1 | `2902bb9e1f6a`  |
| 2192   | Layout 1 | `2902bb9e1f6a`  |
| 2189   | Layout 1 | `2902bb9e1f6a`  |
| 2183   | Layout 1 | `2902bb9e1f6a`  |
| 2179   | Layout 1 | `2902bb9e1f6a`  |
| 2171   | Layout 1 | `2902bb9e1f6a`  |
| 2163   | Layout 1 | `2902bb9e1f6a`  |
| 2156   | Layout 1 | `2902bb9e1f6a`  |
| 2151   | Layout 1 | `2902bb9e1f6a`  |
| 2147   | Layout 1 | `2902bb9e1f6a`  |
| 2142   | Layout 1 | `2902bb9e1f6a`  |
| 2138   | Layout 1 | `2902bb9e1f6a`  |
| 2134   | Layout 1 | `2902bb9e1f6a`  |
| 2130   | Layout 1 | `2902bb9e1f6a`  |
| 2122   | Layout 1 | `2902bb9e1f6a`  |
| 2107   | Layout 1 | `2902bb9e1f6a`  |
| 2098   | Layout 1 | `2902bb9e1f6a`  |
| 2089   | Layout 1 | `2902bb9e1f6a`  |
| 2081   | Layout 1 | `2902bb9e1f6a`  |
| 2073   | Layout 1 | `2902bb9e1f6a`  |
| 2067   | Layout 1 | `2902bb9e1f6a`  |
| 2063   | Layout 1 | `2902bb9e1f6a`  |
| 2059   | Layout 1 | `2902bb9e1f6a`  |
| 2052   | Layout 1 | `2902bb9e1f6a`  |
| 2044   | Layout 1 | `2902bb9e1f6a`  |
| 2039   | Layout 1 | `2902bb9e1f6a`  |
| 2032   | Layout 1 | `2902bb9e1f6a`  |
| 2025   | Layout 1 | `2902bb9e1f6a`  |
| 2011   | Layout 1 | `2902bb9e1f6a`  |
| 2005   | Layout 1 | `2902bb9e1f6a`  |
| 2000   | Layout 1 | `2902bb9e1f6a`  |
| 1996   | Layout 1 | `2902bb9e1f6a`  |
| 1991   | Layout 1 | `2902bb9e1f6a`  |
| 1985   | Layout 1 | `2902bb9e1f6a`  |
| 1980   | Layout 1 | `2902bb9e1f6a`  |
| 1969   | Layout 1 | `2902bb9e1f6a`  |
| 1964   | Layout 1 | `2902bb9e1f6a`  |
| 1958   | Layout 1 | `2902bb9e1f6a`  |
| 1950   | Layout 1 | `2902bb9e1f6a`  |
| 1945   | Layout 1 | `2902bb9e1f6a`  |
| 1937   | Layout 1 | `2902bb9e1f6a`  |
| 1933   | Layout 1 | `2902bb9e1f6a`  |
| 1927   | Layout 1 | `2902bb9e1f6a`  |
| 1921   | Layout 1 | `2902bb9e1f6a`  |
| 1914   | Layout 1 | `2902bb9e1f6a`  |
| 1908   | Layout 1 | `2902bb9e1f6a`  |
| 1897   | Layout 1 | `2902bb9e1f6a`  |
| 1892   | Layout 1 | `2902bb9e1f6a`  |
| 1886   | Layout 1 | `2902bb9e1f6a`  |
| 1881   | Layout 1 | `2902bb9e1f6a`  |
| 1871   | Layout 1 | `2902bb9e1f6a`  |
| 1866   | Layout 1 | `2902bb9e1f6a`  |
| 1862   | Layout 1 | `2902bb9e1f6a`  |
| 1854   | Layout 1 | `2902bb9e1f6a`  |
| 1846   | Layout 1 | `2902bb9e1f6a`  |
| 1838   | Layout 1 | `2902bb9e1f6a`  |
| 1832   | Layout 1 | `2902bb9e1f6a`  |
| 1826   | Layout 1 | `2902bb9e1f6a`  |
| 1822   | Layout 1 | `2902bb9e1f6a`  |
| 1818   | Layout 1 | `2902bb9e1f6a`  |
| 1804   | Layout 1 | `2902bb9e1f6a`  |
| 1794   | Layout 1 | `2902bb9e1f6a`  |
| 1790   | Layout 1 | `2902bb9e1f6a`  |
| 1784   | Layout 1 | `2902bb9e1f6a`  |
| 1774   | Layout 1 | `2902bb9e1f6a`  |
| 1771   | Layout 1 | `2902bb9e1f6a`  |
| 1762   | Layout 1 | `2902bb9e1f6a`  |
| 1759   | Layout 1 | `2902bb9e1f6a`  |
| 1754   | Layout 1 | `2902bb9e1f6a`  |
| 1749   | Layout 1 | `2902bb9e1f6a`  |
| 1743   | Layout 1 | `2902bb9e1f6a`  |
| 1737   | Layout 1 | `2902bb9e1f6a`  |
| 1731   | Layout 1 | `2902bb9e1f6a`  |
| 1725   | Layout 1 | `2902bb9e1f6a`  |
| 1717   | Layout 1 | `2902bb9e1f6a`  |
| 1710   | Layout 1 | `2902bb9e1f6a`  |
| 1704   | Layout 1 | `2902bb9e1f6a`  |
| 1698   | Layout 1 | `2902bb9e1f6a`  |
| 1690   | Layout 1 | `2902bb9e1f6a`  |
| 1685   | Layout 1 | `2902bb9e1f6a`  |
| 1680   | Layout 1 | `2902bb9e1f6a`  |
| 1674   | Layout 1 | `2902bb9e1f6a`  |
| 1668   | Layout 1 | `2902bb9e1f6a`  |
| 1659   | Layout 1 | `2902bb9e1f6a`  |
| 1649   | Layout 1 | `2902bb9e1f6a`  |
| 1642   | Layout 1 | `2902bb9e1f6a`  |
| 1636   | Layout 1 | `2902bb9e1f6a`  |
| 1628   | Layout 1 | `2902bb9e1f6a`  |
| 1622   | Layout 1 | `2902bb9e1f6a`  |
| 1614   | Layout 1 | `2902bb9e1f6a`  |
| 1608   | Layout 1 | `2902bb9e1f6a`  |
| 1602   | Layout 1 | `2902bb9e1f6a`  |
| 1598   | Layout 1 | `2902bb9e1f6a`  |
| 1594   | Layout 1 | `2902bb9e1f6a`  |
| 1590   | Layout 1 | `2902bb9e1f6a`  |
| 1587   | Layout 1 | `2902bb9e1f6a`  |
| 1584   | Layout 1 | `2902bb9e1f6a`  |
| 1579   | Layout 1 | `2902bb9e1f6a`  |
| 1572   | Layout 1 | `2902bb9e1f6a`  |
| 1565   | Layout 1 | `2902bb9e1f6a`  |
| 1559   | Layout 1 | `2902bb9e1f6a`  |
| 1554   | Layout 1 | `2902bb9e1f6a`  |
| 1547   | Layout 1 | `2902bb9e1f6a`  |
| 1537   | Layout 1 | `2902bb9e1f6a`  |
| 1529   | Layout 1 | `2902bb9e1f6a`  |
| 1524   | Layout 1 | `2902bb9e1f6a`  |
| 1519   | Layout 1 | `2902bb9e1f6a`  |
| 1509   | Layout 1 | `2902bb9e1f6a`  |
| 1506   | Layout 1 | `2902bb9e1f6a`  |
| 1504   | Layout 1 | `2902bb9e1f6a`  |
| 1500   | Layout 1 | `2902bb9e1f6a`  |
| 1493   | Layout 1 | `2902bb9e1f6a`  |
| 1489   | Layout 1 | `2902bb9e1f6a`  |
| 1485   | Layout 1 | `2902bb9e1f6a`  |
| 1481   | Layout 1 | `2902bb9e1f6a`  |
| 1474   | Layout 1 | `2902bb9e1f6a`  |
| 1466   | Layout 1 | `2902bb9e1f6a`  |
| 1462   | Layout 1 | `2902bb9e1f6a`  |
| 1459   | Layout 1 | `2902bb9e1f6a`  |
| 1453   | Layout 1 | `2902bb9e1f6a`  |
| 1450   | Layout 1 | `2902bb9e1f6a`  |
| 1445   | Layout 1 | `2902bb9e1f6a`  |
| 1439   | Layout 1 | `2902bb9e1f6a`  |
| 1433   | Layout 1 | `2902bb9e1f6a`  |
| 1430   | Layout 1 | `2902bb9e1f6a`  |
| 1426   | Layout 1 | `2902bb9e1f6a`  |
| 1421   | Layout 1 | `2902bb9e1f6a`  |
| 1417   | Layout 1 | `2902bb9e1f6a`  |
| 1416   | Layout 1 | `2902bb9e1f6a`  |
| 1409   | Layout 1 | `2902bb9e1f6a`  |
| 1405   | Layout 1 | `2902bb9e1f6a`  |
| 1401   | Layout 1 | `2902bb9e1f6a`  |
| 1396   | Layout 1 | `2902bb9e1f6a`  |
| 1391   | Layout 1 | `2902bb9e1f6a`  |
| 1390   | Layout 1 | `2902bb9e1f6a`  |
| 1386   | Layout 1 | `2902bb9e1f6a`  |
| 1381   | Layout 1 | `2902bb9e1f6a`  |
| 1379   | Layout 1 | `2902bb9e1f6a`  |
| 1372   | Layout 1 | `2902bb9e1f6a`  |
| 1366   | Layout 1 | `2902bb9e1f6a`  |
| 1364   | Layout 1 | `2902bb9e1f6a`  |
| 1363   | Layout 1 | `2902bb9e1f6a`  |
| 1360   | Layout 1 | `2902bb9e1f6a`  |
| 1358   | Layout 1 | `2902bb9e1f6a`  |
| 1355   | Layout 1 | `2902bb9e1f6a`  |
| 1351   | Layout 1 | `2902bb9e1f6a`  |
| 1348   | Layout 1 | `2902bb9e1f6a`  |
| 1346   | Layout 1 | `2902bb9e1f6a`  |
| 1341   | Layout 1 | `2902bb9e1f6a`  |
| 1340   | Layout 1 | `2902bb9e1f6a`  |
| 1338   | Layout 1 | `2902bb9e1f6a`  |
| 1335   | Layout 1 | `2902bb9e1f6a`  |
| 1333   | Layout 1 | `2902bb9e1f6a`  |
| 1329   | Layout 1 | `2902bb9e1f6a`  |
| 1327   | Layout 1 | `2902bb9e1f6a`  |
| 1324   | Layout 1 | `2902bb9e1f6a`  |
| 1321   | Layout 1 | `2902bb9e1f6a`  |
| 1319   | Layout 1 | `2902bb9e1f6a`  |
| 1318   | Layout 1 | `2902bb9e1f6a`  |
| 1316   | Layout 1 | `2902bb9e1f6a`  |
| 1313   | Layout 1 | `2902bb9e1f6a`  |
| 1311   | Layout 1 | `2902bb9e1f6a`  |
| 1309   | Layout 1 | `2902bb9e1f6a`  |
| 1304   | Layout 1 | `2902bb9e1f6a`  |
| 1292   | Layout 1 | `2902bb9e1f6a`  |
| 1286   | Layout 1 | `2902bb9e1f6a`  |
| 1280   | Layout 1 | `2902bb9e1f6a`  |
| 1276   | Layout 1 | `2902bb9e1f6a`  |
| 1267   | Layout 1 | `2902bb9e1f6a`  |
| 1261   | Layout 1 | `2902bb9e1f6a`  |
| 1256   | Layout 1 | `2902bb9e1f6a`  |
| 1250   | Layout 1 | `2902bb9e1f6a`  |
| 1246   | Layout 1 | `2902bb9e1f6a`  |
| 1239   | Layout 1 | `2902bb9e1f6a`  |
| 1230   | Layout 1 | `2902bb9e1f6a`  |
| 1226   | Layout 1 | `2902bb9e1f6a`  |
| 1220   | Layout 1 | `2902bb9e1f6a`  |
| 1217   | Layout 1 | `2902bb9e1f6a`  |
| 1211   | Layout 1 | `2902bb9e1f6a`  |
| 1210   | Layout 1 | `2902bb9e1f6a`  |
| 1208   | Layout 1 | `2902bb9e1f6a`  |
| 1203   | Layout 1 | `2902bb9e1f6a`  |
| 1197   | Layout 1 | `2902bb9e1f6a`  |
| 1194   | Layout 1 | `2902bb9e1f6a`  |
| 1192   | Layout 1 | `2902bb9e1f6a`  |
| 1187   | Layout 1 | `2902bb9e1f6a`  |
| 1183   | Layout 1 | `2902bb9e1f6a`  |
| 1177   | Layout 1 | `2902bb9e1f6a`  |
| 1173   | Layout 1 | `2902bb9e1f6a`  |
| 1167   | Layout 1 | `2902bb9e1f6a`  |
| 1164   | Layout 1 | `2902bb9e1f6a`  |
| 1156   | Layout 1 | `2902bb9e1f6a`  |
| 1149   | Layout 1 | `2902bb9e1f6a`  |
| 1144   | Layout 1 | `2902bb9e1f6a`  |
| 1137   | Layout 1 | `2902bb9e1f6a`  |
| 1132   | Layout 1 | `2902bb9e1f6a`  |
| 1127   | Layout 1 | `2902bb9e1f6a`  |
| 1122   | Layout 1 | `2902bb9e1f6a`  |
| 1118   | Layout 1 | `2902bb9e1f6a`  |
| 1114   | Layout 1 | `2902bb9e1f6a`  |
| 1109   | Layout 1 | `2902bb9e1f6a`  |
| 1102   | Layout 1 | `2902bb9e1f6a`  |
| 1096   | Layout 1 | `2902bb9e1f6a`  |
| 1088   | Layout 1 | `2902bb9e1f6a`  |
| 1081   | Layout 1 | `2902bb9e1f6a`  |
| 1076   | Layout 1 | `2902bb9e1f6a`  |
| 1069   | Layout 1 | `2902bb9e1f6a`  |
| 1064   | Layout 1 | `2902bb9e1f6a`  |
| 1058   | Layout 1 | `2902bb9e1f6a`  |
| 1051   | Layout 1 | `2902bb9e1f6a`  |
| 1044   | Layout 1 | `2902bb9e1f6a`  |
| 1036   | Layout 1 | `2902bb9e1f6a`  |
| 1026   | Layout 1 | `2902bb9e1f6a`  |
| 1016   | Layout 1 | `2902bb9e1f6a`  |
| 1009   | No file  | `2902bb9e1f6a`  |
| 1005   | No file  | `2902bb9e1f6a`  |
| 1000   | No file  | `2902bb9e1f6a`  |
| 998    | No file  | `2902bb9e1f6a`  |
| 990    | No file  | `2902bb9e1f6a`  |
| 979    | No file  | `2902bb9e1f6a`  |
| 972    | No file  | `2902bb9e1f6a`  |
| 963    | No file  | `2902bb9e1f6a`  |
| 955    | No file  | `2902bb9e1f6a`  |
| 946    | No file  | `2902bb9e1f6a`  |
| 938    | No file  | `2902bb9e1f6a`  |
| 927    | No file  | `2902bb9e1f6a`  |
| 911    | No file  | `2902bb9e1f6a`  |
| 904    | No file  | `2902bb9e1f6a`  |
| 899    | No file  | `2902bb9e1f6a`  |
| 894    | No file  | `2902bb9e1f6a`  |
| 885    | No file  | `2902bb9e1f6a`  |
| 879    | No file  | `2902bb9e1f6a`  |
| 872    | No file  | `2902bb9e1f6a`  |
| 864    | No file  | `2902bb9e1f6a`  |
| 855    | No file  | `2902bb9e1f6a`  |
| 853    | No file  | `2902bb9e1f6a`  |
| 845    | No file  | `2902bb9e1f6a`  |
| 837    | No file  | `2902bb9e1f6a`  |
| 829    | No file  | `2902bb9e1f6a`  |
| 822    | No file  | `2902bb9e1f6a`  |
| 814    | No file  | `2902bb9e1f6a`  |
| 805    | No file  | `2902bb9e1f6a`  |
| 794    | No file  | `2902bb9e1f6a`  |
| 787    | No file  | `2902bb9e1f6a`  |
| 780    | No file  | `2902bb9e1f6a`  |
| 771    | No file  | `2902bb9e1f6a`  |
| 760    | No file  | `2902bb9e1f6a`  |
| 748    | No file  | `2902bb9e1f6a`  |
| 741    | No file  | `2902bb9e1f6a`  |
| 736    | No file  | `2902bb9e1f6a`  |
| 731    | No file  | `2902bb9e1f6a`  |
| 723    | No file  | `2902bb9e1f6a`  |
| 711    | No file  | `2902bb9e1f6a`  |
| 707    | No file  | `2902bb9e1f6a`  |
| 697    | No file  | `2902bb9e1f6a`  |
| 689    | No file  | `2902bb9e1f6a`  |
| 683    | No file  | `2902bb9e1f6a`  |
| 678    | No file  | `2902bb9e1f6a`  |
| 670    | No file  | `2902bb9e1f6a`  |
| 661    | No file  | `2902bb9e1f6a`  |
| 656    | No file  | `2902bb9e1f6a`  |
| 652    | No file  | `2902bb9e1f6a`  |
| 643    | No file  | `2902bb9e1f6a`  |
| 637    | No file  | `2902bb9e1f6a`  |
| 630    | No file  | `2902bb9e1f6a`  |
| 627    | No file  | `2902bb9e1f6a`  |
| 621    | No file  | `2902bb9e1f6a`  |
| 617    | No file  | `2902bb9e1f6a`  |
| 615    | No file  | `2902bb9e1f6a`  |
| 606    | No file  | `2902bb9e1f6a`  |
| 599    | No file  | `2902bb9e1f6a`  |
| 592    | No file  | `2902bb9e1f6a`  |
| 586    | No file  | `2902bb9e1f6a`  |
| 577    | No file  | `2902bb9e1f6a`  |
| 569    | No file  | `2902bb9e1f6a`  |
| 561    | No file  | `2902bb9e1f6a`  |
| 554    | No file  | `2902bb9e1f6a`  |
| 542    | No file  | `2902bb9e1f6a`  |
| 532    | No file  | `2902bb9e1f6a`  |
| 531    | No file  | `2902bb9e1f6a`  |
| 526    | No file  | `2902bb9e1f6a`  |
| 521    | No file  | `2902bb9e1f6a`  |
| 517    | No file  | `2902bb9e1f6a`  |
| 510    | No file  | `2902bb9e1f6a`  |
| 508    | No file  | `2902bb9e1f6a`  |
| 504    | No file  | `2902bb9e1f6a`  |
| 497    | No file  | `2902bb9e1f6a`  |
| 491    | No file  | `2902bb9e1f6a`  |
| 485    | No file  | `2902bb9e1f6a`  |
| 478    | No file  | `2902bb9e1f6a`  |
| 472    | No file  | `2902bb9e1f6a`  |
| 466    | No file  | `2902bb9e1f6a`  |
| 457    | No file  | `2902bb9e1f6a`  |
| 452    | No file  | `2902bb9e1f6a`  |
| 449    | No file  | `2902bb9e1f6a`  |
| 435    | No file  | `2902bb9e1f6a`  |

<!-- versions:end -->

## Companion Files

None. The handler names the characters (LOC type 6) and class types (type 21)
from `languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                                               |
| ------------------- | -------------- | ------------ | ------------------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                        |
| `+0x04`             | u32            | row_count    | Number of rows: `6` to `16` up to client 1771, `0` from client 1774 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                             |
| `rows+0x00`         | String Table   | string_table | See String Table                                                    |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends                       |
| `string_table+0x04` | u32            | zero         | Always `0`                                                          |

### Row (5 bytes)

| Offset  | Type | Field                | Notes                                                                     |
| ------- | ---- | -------------------- | ------------------------------------------------------------------------- |
| `+0x00` | u16  | character_key        | `CharacterKey`: `27952` (Ranger) for class type `52`, LOC type 6 names it |
| `+0x02` | u8   | class_type           | `ClassType`, LOC type 21 names it (`52` Jordine)                          |
| `+0x03` | u16  | effect_character_key | `EffectCharacterKey`: `27979` (Possess) on every row                      |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Field Names

The names are the columns of the `ChangeClass_Table` sheet of the version 1784
server datasheets. All 6 rows of client 1771 equal the sheet in every column.

## Notes

- Clients 1016 to 1246 ship the file as `#na#battleroyalechangeclass.bss`. Up
  to client 1164 the class types are below `32`, from client 1167 `51` and up.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/battleroyale_tables.py`.
