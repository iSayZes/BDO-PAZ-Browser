# `battleroyalereward.bss` Format

## Purpose

The battle royale (Shadow Arena) reward per final rank: an item, and an item
for a player with the boost. Clients 1774 to 2538 ship the file with no rows,
and it is gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records        | Row bytes |
| ------ | -------------- | ------------------------ | ----- | -------------- | --------- |
| 1      | 1016 and later | `battleroyalereward.bss` | 20    | 1 String Table | 4         |

| Layout | File                     | Known         | Unknown    |
| ------ | ------------------------ | ------------- | ---------- |
| 1      | `battleroyalereward.bss` | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `b0526b2b2e93`  |
| 3561   | No file  | `b0526b2b2e93`  |
| 3537   | No file  | `b0526b2b2e93`  |
| 3483   | No file  | `b0526b2b2e93`  |
| 3482   | No file  | `b0526b2b2e93`  |
| 3474   | No file  | `b0526b2b2e93`  |
| 3473   | No file  | `b0526b2b2e93`  |
| 3464   | No file  | `b0526b2b2e93`  |
| 3458   | No file  | `b0526b2b2e93`  |
| 3454   | No file  | `b0526b2b2e93`  |
| 3444   | No file  | `b0526b2b2e93`  |
| 3435   | No file  | `b0526b2b2e93`  |
| 3426   | No file  | `b0526b2b2e93`  |
| 3418   | No file  | `b0526b2b2e93`  |
| 3412   | No file  | `b0526b2b2e93`  |
| 3402   | No file  | `b0526b2b2e93`  |
| 3396   | No file  | `b0526b2b2e93`  |
| 3387   | No file  | `b0526b2b2e93`  |
| 3381   | No file  | `b0526b2b2e93`  |
| 3373   | No file  | `b0526b2b2e93`  |
| 3364   | No file  | `b0526b2b2e93`  |
| 3356   | No file  | `b0526b2b2e93`  |
| 3349   | No file  | `b0526b2b2e93`  |
| 3342   | No file  | `b0526b2b2e93`  |
| 3335   | No file  | `b0526b2b2e93`  |
| 3326   | No file  | `b0526b2b2e93`  |
| 3321   | No file  | `b0526b2b2e93`  |
| 3314   | No file  | `b0526b2b2e93`  |
| 3303   | No file  | `b0526b2b2e93`  |
| 3302   | No file  | `b0526b2b2e93`  |
| 3293   | No file  | `b0526b2b2e93`  |
| 3283   | No file  | `b0526b2b2e93`  |
| 3275   | No file  | `b0526b2b2e93`  |
| 3267   | No file  | `b0526b2b2e93`  |
| 3258   | No file  | `b0526b2b2e93`  |
| 3251   | No file  | `b0526b2b2e93`  |
| 3242   | No file  | `b0526b2b2e93`  |
| 3235   | No file  | `b0526b2b2e93`  |
| 3229   | No file  | `b0526b2b2e93`  |
| 3212   | No file  | `b0526b2b2e93`  |
| 3203   | No file  | `b0526b2b2e93`  |
| 3193   | No file  | `b0526b2b2e93`  |
| 3186   | No file  | `b0526b2b2e93`  |
| 3177   | No file  | `b0526b2b2e93`  |
| 3169   | No file  | `b0526b2b2e93`  |
| 3158   | No file  | `b0526b2b2e93`  |
| 3151   | No file  | `b0526b2b2e93`  |
| 3144   | No file  | `b0526b2b2e93`  |
| 3133   | No file  | `b0526b2b2e93`  |
| 3125   | No file  | `b0526b2b2e93`  |
| 3118   | No file  | `b0526b2b2e93`  |
| 3111   | No file  | `b0526b2b2e93`  |
| 3103   | No file  | `b0526b2b2e93`  |
| 3095   | No file  | `b0526b2b2e93`  |
| 3086   | No file  | `b0526b2b2e93`  |
| 3072   | No file  | `b0526b2b2e93`  |
| 3062   | No file  | `b0526b2b2e93`  |
| 3052   | No file  | `b0526b2b2e93`  |
| 3045   | No file  | `b0526b2b2e93`  |
| 3037   | No file  | `b0526b2b2e93`  |
| 3030   | No file  | `b0526b2b2e93`  |
| 3021   | No file  | `b0526b2b2e93`  |
| 3012   | No file  | `b0526b2b2e93`  |
| 3002   | No file  | `b0526b2b2e93`  |
| 2995   | No file  | `b0526b2b2e93`  |
| 2987   | No file  | `b0526b2b2e93`  |
| 2978   | No file  | `b0526b2b2e93`  |
| 2970   | No file  | `b0526b2b2e93`  |
| 2959   | No file  | `b0526b2b2e93`  |
| 2951   | No file  | `b0526b2b2e93`  |
| 2942   | No file  | `b0526b2b2e93`  |
| 2935   | No file  | `b0526b2b2e93`  |
| 2932   | No file  | `b0526b2b2e93`  |
| 2923   | No file  | `b0526b2b2e93`  |
| 2919   | No file  | `b0526b2b2e93`  |
| 2907   | No file  | `b0526b2b2e93`  |
| 2900   | No file  | `b0526b2b2e93`  |
| 2891   | No file  | `b0526b2b2e93`  |
| 2882   | No file  | `b0526b2b2e93`  |
| 2872   | No file  | `b0526b2b2e93`  |
| 2863   | No file  | `b0526b2b2e93`  |
| 2855   | No file  | `b0526b2b2e93`  |
| 2849   | No file  | `b0526b2b2e93`  |
| 2844   | No file  | `b0526b2b2e93`  |
| 2834   | No file  | `b0526b2b2e93`  |
| 2825   | No file  | `b0526b2b2e93`  |
| 2819   | No file  | `b0526b2b2e93`  |
| 2811   | No file  | `b0526b2b2e93`  |
| 2803   | No file  | `b0526b2b2e93`  |
| 2794   | No file  | `b0526b2b2e93`  |
| 2783   | No file  | `b0526b2b2e93`  |
| 2774   | No file  | `b0526b2b2e93`  |
| 2765   | No file  | `b0526b2b2e93`  |
| 2756   | No file  | `b0526b2b2e93`  |
| 2750   | No file  | `b0526b2b2e93`  |
| 2743   | No file  | `b0526b2b2e93`  |
| 2736   | No file  | `b0526b2b2e93`  |
| 2726   | No file  | `b0526b2b2e93`  |
| 2717   | No file  | `b0526b2b2e93`  |
| 2709   | No file  | `b0526b2b2e93`  |
| 2703   | No file  | `b0526b2b2e93`  |
| 2695   | No file  | `b0526b2b2e93`  |
| 2684   | No file  | `b0526b2b2e93`  |
| 2672   | No file  | `b0526b2b2e93`  |
| 2665   | No file  | `b0526b2b2e93`  |
| 2657   | No file  | `b0526b2b2e93`  |
| 2649   | No file  | `b0526b2b2e93`  |
| 2644   | No file  | `b0526b2b2e93`  |
| 2637   | No file  | `b0526b2b2e93`  |
| 2629   | No file  | `b0526b2b2e93`  |
| 2619   | No file  | `b0526b2b2e93`  |
| 2612   | No file  | `b0526b2b2e93`  |
| 2606   | No file  | `b0526b2b2e93`  |
| 2602   | No file  | `b0526b2b2e93`  |
| 2601   | No file  | `b0526b2b2e93`  |
| 2592   | No file  | `b0526b2b2e93`  |
| 2583   | No file  | `b0526b2b2e93`  |
| 2575   | No file  | `b0526b2b2e93`  |
| 2567   | No file  | `b0526b2b2e93`  |
| 2560   | No file  | `b0526b2b2e93`  |
| 2553   | No file  | `b0526b2b2e93`  |
| 2545   | No file  | `b0526b2b2e93`  |
| 2538   | Layout 1 | `b0526b2b2e93`  |
| 2529   | Layout 1 | `b0526b2b2e93`  |
| 2519   | Layout 1 | `b0526b2b2e93`  |
| 2513   | Layout 1 | `b0526b2b2e93`  |
| 2510   | Layout 1 | `b0526b2b2e93`  |
| 2507   | Layout 1 | `b0526b2b2e93`  |
| 2503   | Layout 1 | `b0526b2b2e93`  |
| 2498   | Layout 1 | `b0526b2b2e93`  |
| 2492   | Layout 1 | `b0526b2b2e93`  |
| 2487   | Layout 1 | `b0526b2b2e93`  |
| 2480   | Layout 1 | `b0526b2b2e93`  |
| 2474   | Layout 1 | `b0526b2b2e93`  |
| 2468   | Layout 1 | `b0526b2b2e93`  |
| 2460   | Layout 1 | `b0526b2b2e93`  |
| 2453   | Layout 1 | `b0526b2b2e93`  |
| 2444   | Layout 1 | `b0526b2b2e93`  |
| 2438   | Layout 1 | `b0526b2b2e93`  |
| 2434   | Layout 1 | `b0526b2b2e93`  |
| 2429   | Layout 1 | `b0526b2b2e93`  |
| 2421   | Layout 1 | `b0526b2b2e93`  |
| 2414   | Layout 1 | `b0526b2b2e93`  |
| 2407   | Layout 1 | `b0526b2b2e93`  |
| 2401   | Layout 1 | `b0526b2b2e93`  |
| 2397   | Layout 1 | `b0526b2b2e93`  |
| 2393   | Layout 1 | `b0526b2b2e93`  |
| 2384   | Layout 1 | `b0526b2b2e93`  |
| 2378   | Layout 1 | `b0526b2b2e93`  |
| 2372   | Layout 1 | `b0526b2b2e93`  |
| 2358   | Layout 1 | `b0526b2b2e93`  |
| 2352   | Layout 1 | `b0526b2b2e93`  |
| 2347   | Layout 1 | `b0526b2b2e93`  |
| 2343   | Layout 1 | `b0526b2b2e93`  |
| 2335   | Layout 1 | `b0526b2b2e93`  |
| 2327   | Layout 1 | `b0526b2b2e93`  |
| 2324   | Layout 1 | `b0526b2b2e93`  |
| 2319   | Layout 1 | `b0526b2b2e93`  |
| 2313   | Layout 1 | `b0526b2b2e93`  |
| 2308   | Layout 1 | `b0526b2b2e93`  |
| 2302   | Layout 1 | `b0526b2b2e93`  |
| 2295   | Layout 1 | `b0526b2b2e93`  |
| 2290   | Layout 1 | `b0526b2b2e93`  |
| 2284   | Layout 1 | `b0526b2b2e93`  |
| 2276   | Layout 1 | `b0526b2b2e93`  |
| 2269   | Layout 1 | `b0526b2b2e93`  |
| 2259   | Layout 1 | `b0526b2b2e93`  |
| 2250   | Layout 1 | `b0526b2b2e93`  |
| 2243   | Layout 1 | `b0526b2b2e93`  |
| 2235   | Layout 1 | `b0526b2b2e93`  |
| 2229   | Layout 1 | `b0526b2b2e93`  |
| 2224   | Layout 1 | `b0526b2b2e93`  |
| 2218   | Layout 1 | `b0526b2b2e93`  |
| 2215   | Layout 1 | `b0526b2b2e93`  |
| 2207   | Layout 1 | `b0526b2b2e93`  |
| 2203   | Layout 1 | `b0526b2b2e93`  |
| 2196   | Layout 1 | `b0526b2b2e93`  |
| 2192   | Layout 1 | `b0526b2b2e93`  |
| 2189   | Layout 1 | `b0526b2b2e93`  |
| 2183   | Layout 1 | `b0526b2b2e93`  |
| 2179   | Layout 1 | `b0526b2b2e93`  |
| 2171   | Layout 1 | `b0526b2b2e93`  |
| 2163   | Layout 1 | `b0526b2b2e93`  |
| 2156   | Layout 1 | `b0526b2b2e93`  |
| 2151   | Layout 1 | `b0526b2b2e93`  |
| 2147   | Layout 1 | `b0526b2b2e93`  |
| 2142   | Layout 1 | `b0526b2b2e93`  |
| 2138   | Layout 1 | `b0526b2b2e93`  |
| 2134   | Layout 1 | `b0526b2b2e93`  |
| 2130   | Layout 1 | `b0526b2b2e93`  |
| 2122   | Layout 1 | `b0526b2b2e93`  |
| 2107   | Layout 1 | `b0526b2b2e93`  |
| 2098   | Layout 1 | `b0526b2b2e93`  |
| 2089   | Layout 1 | `b0526b2b2e93`  |
| 2081   | Layout 1 | `b0526b2b2e93`  |
| 2073   | Layout 1 | `b0526b2b2e93`  |
| 2067   | Layout 1 | `b0526b2b2e93`  |
| 2063   | Layout 1 | `b0526b2b2e93`  |
| 2059   | Layout 1 | `b0526b2b2e93`  |
| 2052   | Layout 1 | `b0526b2b2e93`  |
| 2044   | Layout 1 | `b0526b2b2e93`  |
| 2039   | Layout 1 | `b0526b2b2e93`  |
| 2032   | Layout 1 | `b0526b2b2e93`  |
| 2025   | Layout 1 | `b0526b2b2e93`  |
| 2011   | Layout 1 | `b0526b2b2e93`  |
| 2005   | Layout 1 | `b0526b2b2e93`  |
| 2000   | Layout 1 | `b0526b2b2e93`  |
| 1996   | Layout 1 | `b0526b2b2e93`  |
| 1991   | Layout 1 | `b0526b2b2e93`  |
| 1985   | Layout 1 | `b0526b2b2e93`  |
| 1980   | Layout 1 | `b0526b2b2e93`  |
| 1969   | Layout 1 | `b0526b2b2e93`  |
| 1964   | Layout 1 | `b0526b2b2e93`  |
| 1958   | Layout 1 | `b0526b2b2e93`  |
| 1950   | Layout 1 | `b0526b2b2e93`  |
| 1945   | Layout 1 | `b0526b2b2e93`  |
| 1937   | Layout 1 | `b0526b2b2e93`  |
| 1933   | Layout 1 | `b0526b2b2e93`  |
| 1927   | Layout 1 | `b0526b2b2e93`  |
| 1921   | Layout 1 | `b0526b2b2e93`  |
| 1914   | Layout 1 | `b0526b2b2e93`  |
| 1908   | Layout 1 | `b0526b2b2e93`  |
| 1897   | Layout 1 | `b0526b2b2e93`  |
| 1892   | Layout 1 | `b0526b2b2e93`  |
| 1886   | Layout 1 | `b0526b2b2e93`  |
| 1881   | Layout 1 | `b0526b2b2e93`  |
| 1871   | Layout 1 | `b0526b2b2e93`  |
| 1866   | Layout 1 | `b0526b2b2e93`  |
| 1862   | Layout 1 | `b0526b2b2e93`  |
| 1854   | Layout 1 | `b0526b2b2e93`  |
| 1846   | Layout 1 | `b0526b2b2e93`  |
| 1838   | Layout 1 | `b0526b2b2e93`  |
| 1832   | Layout 1 | `b0526b2b2e93`  |
| 1826   | Layout 1 | `b0526b2b2e93`  |
| 1822   | Layout 1 | `b0526b2b2e93`  |
| 1818   | Layout 1 | `b0526b2b2e93`  |
| 1804   | Layout 1 | `b0526b2b2e93`  |
| 1794   | Layout 1 | `b0526b2b2e93`  |
| 1790   | Layout 1 | `b0526b2b2e93`  |
| 1784   | Layout 1 | `b0526b2b2e93`  |
| 1774   | Layout 1 | `b0526b2b2e93`  |
| 1771   | Layout 1 | `b0526b2b2e93`  |
| 1762   | Layout 1 | `b0526b2b2e93`  |
| 1759   | Layout 1 | `b0526b2b2e93`  |
| 1754   | Layout 1 | `b0526b2b2e93`  |
| 1749   | Layout 1 | `b0526b2b2e93`  |
| 1743   | Layout 1 | `b0526b2b2e93`  |
| 1737   | Layout 1 | `b0526b2b2e93`  |
| 1731   | Layout 1 | `b0526b2b2e93`  |
| 1725   | Layout 1 | `b0526b2b2e93`  |
| 1717   | Layout 1 | `b0526b2b2e93`  |
| 1710   | Layout 1 | `b0526b2b2e93`  |
| 1704   | Layout 1 | `b0526b2b2e93`  |
| 1698   | Layout 1 | `b0526b2b2e93`  |
| 1690   | Layout 1 | `b0526b2b2e93`  |
| 1685   | Layout 1 | `b0526b2b2e93`  |
| 1680   | Layout 1 | `b0526b2b2e93`  |
| 1674   | Layout 1 | `b0526b2b2e93`  |
| 1668   | Layout 1 | `b0526b2b2e93`  |
| 1659   | Layout 1 | `b0526b2b2e93`  |
| 1649   | Layout 1 | `b0526b2b2e93`  |
| 1642   | Layout 1 | `b0526b2b2e93`  |
| 1636   | Layout 1 | `b0526b2b2e93`  |
| 1628   | Layout 1 | `b0526b2b2e93`  |
| 1622   | Layout 1 | `b0526b2b2e93`  |
| 1614   | Layout 1 | `b0526b2b2e93`  |
| 1608   | Layout 1 | `b0526b2b2e93`  |
| 1602   | Layout 1 | `b0526b2b2e93`  |
| 1598   | Layout 1 | `b0526b2b2e93`  |
| 1594   | Layout 1 | `b0526b2b2e93`  |
| 1590   | Layout 1 | `b0526b2b2e93`  |
| 1587   | Layout 1 | `b0526b2b2e93`  |
| 1584   | Layout 1 | `b0526b2b2e93`  |
| 1579   | Layout 1 | `b0526b2b2e93`  |
| 1572   | Layout 1 | `b0526b2b2e93`  |
| 1565   | Layout 1 | `b0526b2b2e93`  |
| 1559   | Layout 1 | `b0526b2b2e93`  |
| 1554   | Layout 1 | `b0526b2b2e93`  |
| 1547   | Layout 1 | `b0526b2b2e93`  |
| 1537   | Layout 1 | `b0526b2b2e93`  |
| 1529   | Layout 1 | `b0526b2b2e93`  |
| 1524   | Layout 1 | `b0526b2b2e93`  |
| 1519   | Layout 1 | `b0526b2b2e93`  |
| 1509   | Layout 1 | `b0526b2b2e93`  |
| 1506   | Layout 1 | `b0526b2b2e93`  |
| 1504   | Layout 1 | `b0526b2b2e93`  |
| 1500   | Layout 1 | `b0526b2b2e93`  |
| 1493   | Layout 1 | `b0526b2b2e93`  |
| 1489   | Layout 1 | `b0526b2b2e93`  |
| 1485   | Layout 1 | `b0526b2b2e93`  |
| 1481   | Layout 1 | `b0526b2b2e93`  |
| 1474   | Layout 1 | `b0526b2b2e93`  |
| 1466   | Layout 1 | `b0526b2b2e93`  |
| 1462   | Layout 1 | `b0526b2b2e93`  |
| 1459   | Layout 1 | `b0526b2b2e93`  |
| 1453   | Layout 1 | `b0526b2b2e93`  |
| 1450   | Layout 1 | `b0526b2b2e93`  |
| 1445   | Layout 1 | `b0526b2b2e93`  |
| 1439   | Layout 1 | `b0526b2b2e93`  |
| 1433   | Layout 1 | `b0526b2b2e93`  |
| 1430   | Layout 1 | `b0526b2b2e93`  |
| 1426   | Layout 1 | `b0526b2b2e93`  |
| 1421   | Layout 1 | `b0526b2b2e93`  |
| 1417   | Layout 1 | `b0526b2b2e93`  |
| 1416   | Layout 1 | `b0526b2b2e93`  |
| 1409   | Layout 1 | `b0526b2b2e93`  |
| 1405   | Layout 1 | `b0526b2b2e93`  |
| 1401   | Layout 1 | `b0526b2b2e93`  |
| 1396   | Layout 1 | `b0526b2b2e93`  |
| 1391   | Layout 1 | `b0526b2b2e93`  |
| 1390   | Layout 1 | `b0526b2b2e93`  |
| 1386   | Layout 1 | `b0526b2b2e93`  |
| 1381   | Layout 1 | `b0526b2b2e93`  |
| 1379   | Layout 1 | `b0526b2b2e93`  |
| 1372   | Layout 1 | `b0526b2b2e93`  |
| 1366   | Layout 1 | `b0526b2b2e93`  |
| 1364   | Layout 1 | `b0526b2b2e93`  |
| 1363   | Layout 1 | `b0526b2b2e93`  |
| 1360   | Layout 1 | `b0526b2b2e93`  |
| 1358   | Layout 1 | `b0526b2b2e93`  |
| 1355   | Layout 1 | `b0526b2b2e93`  |
| 1351   | Layout 1 | `b0526b2b2e93`  |
| 1348   | Layout 1 | `b0526b2b2e93`  |
| 1346   | Layout 1 | `b0526b2b2e93`  |
| 1341   | Layout 1 | `b0526b2b2e93`  |
| 1340   | Layout 1 | `b0526b2b2e93`  |
| 1338   | Layout 1 | `b0526b2b2e93`  |
| 1335   | Layout 1 | `b0526b2b2e93`  |
| 1333   | Layout 1 | `b0526b2b2e93`  |
| 1329   | Layout 1 | `b0526b2b2e93`  |
| 1327   | Layout 1 | `b0526b2b2e93`  |
| 1324   | Layout 1 | `b0526b2b2e93`  |
| 1321   | Layout 1 | `b0526b2b2e93`  |
| 1319   | Layout 1 | `b0526b2b2e93`  |
| 1318   | Layout 1 | `b0526b2b2e93`  |
| 1316   | Layout 1 | `b0526b2b2e93`  |
| 1313   | Layout 1 | `b0526b2b2e93`  |
| 1311   | Layout 1 | `b0526b2b2e93`  |
| 1309   | Layout 1 | `b0526b2b2e93`  |
| 1304   | Layout 1 | `b0526b2b2e93`  |
| 1292   | Layout 1 | `b0526b2b2e93`  |
| 1286   | Layout 1 | `b0526b2b2e93`  |
| 1280   | Layout 1 | `b0526b2b2e93`  |
| 1276   | Layout 1 | `b0526b2b2e93`  |
| 1267   | Layout 1 | `b0526b2b2e93`  |
| 1261   | Layout 1 | `b0526b2b2e93`  |
| 1256   | Layout 1 | `b0526b2b2e93`  |
| 1250   | Layout 1 | `b0526b2b2e93`  |
| 1246   | Layout 1 | `b0526b2b2e93`  |
| 1239   | Layout 1 | `b0526b2b2e93`  |
| 1230   | Layout 1 | `b0526b2b2e93`  |
| 1226   | Layout 1 | `b0526b2b2e93`  |
| 1220   | Layout 1 | `b0526b2b2e93`  |
| 1217   | Layout 1 | `b0526b2b2e93`  |
| 1211   | Layout 1 | `b0526b2b2e93`  |
| 1210   | Layout 1 | `b0526b2b2e93`  |
| 1208   | Layout 1 | `b0526b2b2e93`  |
| 1203   | Layout 1 | `b0526b2b2e93`  |
| 1197   | Layout 1 | `b0526b2b2e93`  |
| 1194   | Layout 1 | `b0526b2b2e93`  |
| 1192   | Layout 1 | `b0526b2b2e93`  |
| 1187   | Layout 1 | `b0526b2b2e93`  |
| 1183   | Layout 1 | `b0526b2b2e93`  |
| 1177   | Layout 1 | `b0526b2b2e93`  |
| 1173   | Layout 1 | `b0526b2b2e93`  |
| 1167   | Layout 1 | `b0526b2b2e93`  |
| 1164   | Layout 1 | `b0526b2b2e93`  |
| 1156   | Layout 1 | `b0526b2b2e93`  |
| 1149   | Layout 1 | `b0526b2b2e93`  |
| 1144   | Layout 1 | `b0526b2b2e93`  |
| 1137   | Layout 1 | `b0526b2b2e93`  |
| 1132   | Layout 1 | `b0526b2b2e93`  |
| 1127   | Layout 1 | `b0526b2b2e93`  |
| 1122   | Layout 1 | `b0526b2b2e93`  |
| 1118   | Layout 1 | `b0526b2b2e93`  |
| 1114   | Layout 1 | `b0526b2b2e93`  |
| 1109   | Layout 1 | `b0526b2b2e93`  |
| 1102   | Layout 1 | `b0526b2b2e93`  |
| 1096   | Layout 1 | `b0526b2b2e93`  |
| 1088   | Layout 1 | `b0526b2b2e93`  |
| 1081   | Layout 1 | `b0526b2b2e93`  |
| 1076   | Layout 1 | `b0526b2b2e93`  |
| 1069   | Layout 1 | `b0526b2b2e93`  |
| 1064   | Layout 1 | `b0526b2b2e93`  |
| 1058   | Layout 1 | `b0526b2b2e93`  |
| 1051   | Layout 1 | `b0526b2b2e93`  |
| 1044   | Layout 1 | `b0526b2b2e93`  |
| 1036   | Layout 1 | `b0526b2b2e93`  |
| 1026   | Layout 1 | `b0526b2b2e93`  |
| 1016   | Layout 1 | `b0526b2b2e93`  |
| 1009   | No file  | `b0526b2b2e93`  |
| 1005   | No file  | `b0526b2b2e93`  |
| 1000   | No file  | `b0526b2b2e93`  |
| 998    | No file  | `b0526b2b2e93`  |
| 990    | No file  | `b0526b2b2e93`  |
| 979    | No file  | `b0526b2b2e93`  |
| 972    | No file  | `b0526b2b2e93`  |
| 963    | No file  | `b0526b2b2e93`  |
| 955    | No file  | `b0526b2b2e93`  |
| 946    | No file  | `b0526b2b2e93`  |
| 938    | No file  | `b0526b2b2e93`  |
| 927    | No file  | `b0526b2b2e93`  |
| 911    | No file  | `b0526b2b2e93`  |
| 904    | No file  | `b0526b2b2e93`  |
| 899    | No file  | `b0526b2b2e93`  |
| 894    | No file  | `b0526b2b2e93`  |
| 885    | No file  | `b0526b2b2e93`  |
| 879    | No file  | `b0526b2b2e93`  |
| 872    | No file  | `b0526b2b2e93`  |
| 864    | No file  | `b0526b2b2e93`  |
| 855    | No file  | `b0526b2b2e93`  |
| 853    | No file  | `b0526b2b2e93`  |
| 845    | No file  | `b0526b2b2e93`  |
| 837    | No file  | `b0526b2b2e93`  |
| 829    | No file  | `b0526b2b2e93`  |
| 822    | No file  | `b0526b2b2e93`  |
| 814    | No file  | `b0526b2b2e93`  |
| 805    | No file  | `b0526b2b2e93`  |
| 794    | No file  | `b0526b2b2e93`  |
| 787    | No file  | `b0526b2b2e93`  |
| 780    | No file  | `b0526b2b2e93`  |
| 771    | No file  | `b0526b2b2e93`  |
| 760    | No file  | `b0526b2b2e93`  |
| 748    | No file  | `b0526b2b2e93`  |
| 741    | No file  | `b0526b2b2e93`  |
| 736    | No file  | `b0526b2b2e93`  |
| 731    | No file  | `b0526b2b2e93`  |
| 723    | No file  | `b0526b2b2e93`  |
| 711    | No file  | `b0526b2b2e93`  |
| 707    | No file  | `b0526b2b2e93`  |
| 697    | No file  | `b0526b2b2e93`  |
| 689    | No file  | `b0526b2b2e93`  |
| 683    | No file  | `b0526b2b2e93`  |
| 678    | No file  | `b0526b2b2e93`  |
| 670    | No file  | `b0526b2b2e93`  |
| 661    | No file  | `b0526b2b2e93`  |
| 656    | No file  | `b0526b2b2e93`  |
| 652    | No file  | `b0526b2b2e93`  |
| 643    | No file  | `b0526b2b2e93`  |
| 637    | No file  | `b0526b2b2e93`  |
| 630    | No file  | `b0526b2b2e93`  |
| 627    | No file  | `b0526b2b2e93`  |
| 621    | No file  | `b0526b2b2e93`  |
| 617    | No file  | `b0526b2b2e93`  |
| 615    | No file  | `b0526b2b2e93`  |
| 606    | No file  | `b0526b2b2e93`  |
| 599    | No file  | `b0526b2b2e93`  |
| 592    | No file  | `b0526b2b2e93`  |
| 586    | No file  | `b0526b2b2e93`  |
| 577    | No file  | `b0526b2b2e93`  |
| 569    | No file  | `b0526b2b2e93`  |
| 561    | No file  | `b0526b2b2e93`  |
| 554    | No file  | `b0526b2b2e93`  |
| 542    | No file  | `b0526b2b2e93`  |
| 532    | No file  | `b0526b2b2e93`  |
| 531    | No file  | `b0526b2b2e93`  |
| 526    | No file  | `b0526b2b2e93`  |
| 521    | No file  | `b0526b2b2e93`  |
| 517    | No file  | `b0526b2b2e93`  |
| 510    | No file  | `b0526b2b2e93`  |
| 508    | No file  | `b0526b2b2e93`  |
| 504    | No file  | `b0526b2b2e93`  |
| 497    | No file  | `b0526b2b2e93`  |
| 491    | No file  | `b0526b2b2e93`  |
| 485    | No file  | `b0526b2b2e93`  |
| 478    | No file  | `b0526b2b2e93`  |
| 472    | No file  | `b0526b2b2e93`  |
| 466    | No file  | `b0526b2b2e93`  |
| 457    | No file  | `b0526b2b2e93`  |
| 452    | No file  | `b0526b2b2e93`  |
| 449    | No file  | `b0526b2b2e93`  |
| 435    | No file  | `b0526b2b2e93`  |

<!-- versions:end -->

## Companion Files

None. The handler names the items with LOC type 0 from `languagedata_*.loc`
when it is loaded.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                                                                       |
| ------------------- | -------------- | ------------ | ------------------------------------------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                                                |
| `+0x04`             | u32            | row_count    | Number of rows: `20` on clients 1016 and 1026, `40` up to client 1771, `0` from client 1774 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                                                     |
| `rows+0x00`         | String Table   | string_table | See String Table                                                                            |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends                                               |
| `string_table+0x04` | u32            | zero         | Always `0`                                                                                  |

### Row (12 bytes)

| Offset  | Type | Field                  | Notes                                                           |
| ------- | ---- | ---------------------- | --------------------------------------------------------------- |
| `+0x00` | u32  | ranking                | `Ranking`: `1` to `40`, unique                                  |
| `+0x04` | u32  | normal_reward_item_key | `Normal_Reward`: `720255` (Resplendent Black Rock) for rank `1` |
| `+0x08` | u32  | boost_reward_item_key  | `Boost_Reward`: `720260` (Kamasylve Chest) for rank `1`         |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Field Names

The names are the columns of the `BattleLoyaleReward_Table` sheet of the
version 1784 server datasheets (that spelling). All 40 rows of client 1771
equal the sheet, which goes on to rank `50`. The client Lua reads the items
with `ToClient_GetBattleRoyaleRewardBasicItemKey` and
`ToClient_GetBattleRoyaleRewardBoostItemKey`.

## Notes

- Clients 1016 to 1246 ship the file as `#na#battleroyalereward.bss`.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/battleroyale_tables.py`.
