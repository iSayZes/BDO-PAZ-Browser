# `pearlusedchallengegroup.bss` Format

## Purpose

The groups of Pearl spending challenges in the Pearl Shop window
`panel_ingamecashshop_moonblessing_all`: each row names
a group's main challenge and lists the challenges of the group. A group
appears once per challenge in it, so client 3483 has 33 rows for 7
groups: five weekly event groups of four challenges (`[Event] Use 5,000
Pearls` to `[Event] Use 20,000 Pearls`, August 2021), one of seven and one
of six (`Spend 800 Pearls` to `Spend 44,000 Pearls`).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records | Row bytes               |
| ------ | -------------- | ----------------------------- | ----- | ------- | ----------------------- |
| 1      | 1659 and later | `pearlusedchallengegroup.bss` | 680   | 33 Row  | 18 to 24, 20 on average |

| Layout | File                          | Known          | Unknown    |
| ------ | ----------------------------- | -------------- | ---------- |
| 1      | `pearlusedchallengegroup.bss` | 680 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `fe83db2d5fc6`  |
| 3561   | Layout 1 | `fe83db2d5fc6`  |
| 3537   | Layout 1 | `fe83db2d5fc6`  |
| 3483   | Layout 1 | `fe83db2d5fc6`  |
| 3482   | Layout 1 | `fe83db2d5fc6`  |
| 3474   | Layout 1 | `fe83db2d5fc6`  |
| 3473   | Layout 1 | `fe83db2d5fc6`  |
| 3464   | Layout 1 | `fe83db2d5fc6`  |
| 3458   | Layout 1 | `fe83db2d5fc6`  |
| 3454   | Layout 1 | `fe83db2d5fc6`  |
| 3444   | Layout 1 | `fe83db2d5fc6`  |
| 3435   | Layout 1 | `fe83db2d5fc6`  |
| 3426   | Layout 1 | `fe83db2d5fc6`  |
| 3418   | Layout 1 | `fe83db2d5fc6`  |
| 3412   | Layout 1 | `fe83db2d5fc6`  |
| 3402   | Layout 1 | `fe83db2d5fc6`  |
| 3396   | Layout 1 | `fe83db2d5fc6`  |
| 3387   | Layout 1 | `fe83db2d5fc6`  |
| 3381   | Layout 1 | `fe83db2d5fc6`  |
| 3373   | Layout 1 | `fe83db2d5fc6`  |
| 3364   | Layout 1 | `fe83db2d5fc6`  |
| 3356   | Layout 1 | `fe83db2d5fc6`  |
| 3349   | Layout 1 | `fe83db2d5fc6`  |
| 3342   | Layout 1 | `fe83db2d5fc6`  |
| 3335   | Layout 1 | `fe83db2d5fc6`  |
| 3326   | Layout 1 | `fe83db2d5fc6`  |
| 3321   | Layout 1 | `fe83db2d5fc6`  |
| 3314   | Layout 1 | `fe83db2d5fc6`  |
| 3303   | Layout 1 | `fe83db2d5fc6`  |
| 3302   | Layout 1 | `fe83db2d5fc6`  |
| 3293   | Layout 1 | `fe83db2d5fc6`  |
| 3283   | Layout 1 | `fe83db2d5fc6`  |
| 3275   | Layout 1 | `fe83db2d5fc6`  |
| 3267   | Layout 1 | `fe83db2d5fc6`  |
| 3258   | Layout 1 | `fe83db2d5fc6`  |
| 3251   | Layout 1 | `fe83db2d5fc6`  |
| 3242   | Layout 1 | `fe83db2d5fc6`  |
| 3235   | Layout 1 | `fe83db2d5fc6`  |
| 3229   | Layout 1 | `fe83db2d5fc6`  |
| 3212   | Layout 1 | `fe83db2d5fc6`  |
| 3203   | Layout 1 | `fe83db2d5fc6`  |
| 3193   | Layout 1 | `fe83db2d5fc6`  |
| 3186   | Layout 1 | `fe83db2d5fc6`  |
| 3177   | Layout 1 | `fe83db2d5fc6`  |
| 3169   | Layout 1 | `fe83db2d5fc6`  |
| 3158   | Layout 1 | `fe83db2d5fc6`  |
| 3151   | Layout 1 | `fe83db2d5fc6`  |
| 3144   | Layout 1 | `fe83db2d5fc6`  |
| 3133   | Layout 1 | `fe83db2d5fc6`  |
| 3125   | Layout 1 | `fe83db2d5fc6`  |
| 3118   | Layout 1 | `fe83db2d5fc6`  |
| 3111   | Layout 1 | `fe83db2d5fc6`  |
| 3103   | Layout 1 | `fe83db2d5fc6`  |
| 3095   | Layout 1 | `fe83db2d5fc6`  |
| 3086   | Layout 1 | `fe83db2d5fc6`  |
| 3072   | Layout 1 | `fe83db2d5fc6`  |
| 3062   | Layout 1 | `fe83db2d5fc6`  |
| 3052   | Layout 1 | `fe83db2d5fc6`  |
| 3045   | Layout 1 | `fe83db2d5fc6`  |
| 3037   | Layout 1 | `fe83db2d5fc6`  |
| 3030   | Layout 1 | `fe83db2d5fc6`  |
| 3021   | Layout 1 | `fe83db2d5fc6`  |
| 3012   | Layout 1 | `fe83db2d5fc6`  |
| 3002   | Layout 1 | `fe83db2d5fc6`  |
| 2995   | Layout 1 | `fe83db2d5fc6`  |
| 2987   | Layout 1 | `fe83db2d5fc6`  |
| 2978   | Layout 1 | `fe83db2d5fc6`  |
| 2970   | Layout 1 | `fe83db2d5fc6`  |
| 2959   | Layout 1 | `fe83db2d5fc6`  |
| 2951   | Layout 1 | `fe83db2d5fc6`  |
| 2942   | Layout 1 | `fe83db2d5fc6`  |
| 2935   | Layout 1 | `fe83db2d5fc6`  |
| 2932   | Layout 1 | `fe83db2d5fc6`  |
| 2923   | Layout 1 | `fe83db2d5fc6`  |
| 2919   | Layout 1 | `fe83db2d5fc6`  |
| 2907   | Layout 1 | `fe83db2d5fc6`  |
| 2900   | Layout 1 | `fe83db2d5fc6`  |
| 2891   | Layout 1 | `fe83db2d5fc6`  |
| 2882   | Layout 1 | `fe83db2d5fc6`  |
| 2872   | Layout 1 | `fe83db2d5fc6`  |
| 2863   | Layout 1 | `fe83db2d5fc6`  |
| 2855   | Layout 1 | `fe83db2d5fc6`  |
| 2849   | Layout 1 | `fe83db2d5fc6`  |
| 2844   | Layout 1 | `fe83db2d5fc6`  |
| 2834   | Layout 1 | `fe83db2d5fc6`  |
| 2825   | Layout 1 | `fe83db2d5fc6`  |
| 2819   | Layout 1 | `fe83db2d5fc6`  |
| 2811   | Layout 1 | `fe83db2d5fc6`  |
| 2803   | Layout 1 | `fe83db2d5fc6`  |
| 2794   | Layout 1 | `fe83db2d5fc6`  |
| 2783   | Layout 1 | `fe83db2d5fc6`  |
| 2774   | Layout 1 | `fe83db2d5fc6`  |
| 2765   | Layout 1 | `fe83db2d5fc6`  |
| 2756   | Layout 1 | `fe83db2d5fc6`  |
| 2750   | Layout 1 | `fe83db2d5fc6`  |
| 2743   | Layout 1 | `fe83db2d5fc6`  |
| 2736   | Layout 1 | `fe83db2d5fc6`  |
| 2726   | Layout 1 | `fe83db2d5fc6`  |
| 2717   | Layout 1 | `fe83db2d5fc6`  |
| 2709   | Layout 1 | `fe83db2d5fc6`  |
| 2703   | Layout 1 | `fe83db2d5fc6`  |
| 2695   | Layout 1 | `fe83db2d5fc6`  |
| 2684   | Layout 1 | `fe83db2d5fc6`  |
| 2672   | Layout 1 | `fe83db2d5fc6`  |
| 2665   | Layout 1 | `fe83db2d5fc6`  |
| 2657   | Layout 1 | `fe83db2d5fc6`  |
| 2649   | Layout 1 | `fe83db2d5fc6`  |
| 2644   | Layout 1 | `fe83db2d5fc6`  |
| 2637   | Layout 1 | `fe83db2d5fc6`  |
| 2629   | Layout 1 | `fe83db2d5fc6`  |
| 2619   | Layout 1 | `fe83db2d5fc6`  |
| 2612   | Layout 1 | `fe83db2d5fc6`  |
| 2606   | Layout 1 | `fe83db2d5fc6`  |
| 2602   | Layout 1 | `fe83db2d5fc6`  |
| 2601   | Layout 1 | `fe83db2d5fc6`  |
| 2592   | Layout 1 | `fe83db2d5fc6`  |
| 2583   | Layout 1 | `fe83db2d5fc6`  |
| 2575   | Layout 1 | `fe83db2d5fc6`  |
| 2567   | Layout 1 | `fe83db2d5fc6`  |
| 2560   | Layout 1 | `fe83db2d5fc6`  |
| 2553   | Layout 1 | `fe83db2d5fc6`  |
| 2545   | Layout 1 | `fe83db2d5fc6`  |
| 2538   | Layout 1 | `fe83db2d5fc6`  |
| 2529   | Layout 1 | `fe83db2d5fc6`  |
| 2519   | Layout 1 | `fe83db2d5fc6`  |
| 2513   | Layout 1 | `fe83db2d5fc6`  |
| 2510   | Layout 1 | `fe83db2d5fc6`  |
| 2507   | Layout 1 | `fe83db2d5fc6`  |
| 2503   | Layout 1 | `fe83db2d5fc6`  |
| 2498   | Layout 1 | `fe83db2d5fc6`  |
| 2492   | Layout 1 | `fe83db2d5fc6`  |
| 2487   | Layout 1 | `fe83db2d5fc6`  |
| 2480   | Layout 1 | `fe83db2d5fc6`  |
| 2474   | Layout 1 | `fe83db2d5fc6`  |
| 2468   | Layout 1 | `fe83db2d5fc6`  |
| 2460   | Layout 1 | `fe83db2d5fc6`  |
| 2453   | Layout 1 | `fe83db2d5fc6`  |
| 2444   | Layout 1 | `fe83db2d5fc6`  |
| 2438   | Layout 1 | `fe83db2d5fc6`  |
| 2434   | Layout 1 | `fe83db2d5fc6`  |
| 2429   | Layout 1 | `fe83db2d5fc6`  |
| 2421   | Layout 1 | `fe83db2d5fc6`  |
| 2414   | Layout 1 | `fe83db2d5fc6`  |
| 2407   | Layout 1 | `fe83db2d5fc6`  |
| 2401   | Layout 1 | `fe83db2d5fc6`  |
| 2397   | Layout 1 | `fe83db2d5fc6`  |
| 2393   | Layout 1 | `fe83db2d5fc6`  |
| 2384   | Layout 1 | `fe83db2d5fc6`  |
| 2378   | Layout 1 | `fe83db2d5fc6`  |
| 2372   | Layout 1 | `fe83db2d5fc6`  |
| 2358   | Layout 1 | `fe83db2d5fc6`  |
| 2352   | Layout 1 | `fe83db2d5fc6`  |
| 2347   | Layout 1 | `fe83db2d5fc6`  |
| 2343   | Layout 1 | `fe83db2d5fc6`  |
| 2335   | Layout 1 | `fe83db2d5fc6`  |
| 2327   | Layout 1 | `fe83db2d5fc6`  |
| 2324   | Layout 1 | `fe83db2d5fc6`  |
| 2319   | Layout 1 | `fe83db2d5fc6`  |
| 2313   | Layout 1 | `fe83db2d5fc6`  |
| 2308   | Layout 1 | `fe83db2d5fc6`  |
| 2302   | Layout 1 | `fe83db2d5fc6`  |
| 2295   | Layout 1 | `fe83db2d5fc6`  |
| 2290   | Layout 1 | `fe83db2d5fc6`  |
| 2284   | Layout 1 | `fe83db2d5fc6`  |
| 2276   | Layout 1 | `fe83db2d5fc6`  |
| 2269   | Layout 1 | `fe83db2d5fc6`  |
| 2259   | Layout 1 | `fe83db2d5fc6`  |
| 2250   | Layout 1 | `fe83db2d5fc6`  |
| 2243   | Layout 1 | `fe83db2d5fc6`  |
| 2235   | Layout 1 | `fe83db2d5fc6`  |
| 2229   | Layout 1 | `fe83db2d5fc6`  |
| 2224   | Layout 1 | `fe83db2d5fc6`  |
| 2218   | Layout 1 | `fe83db2d5fc6`  |
| 2215   | Layout 1 | `fe83db2d5fc6`  |
| 2207   | Layout 1 | `fe83db2d5fc6`  |
| 2203   | Layout 1 | `fe83db2d5fc6`  |
| 2196   | Layout 1 | `fe83db2d5fc6`  |
| 2192   | Layout 1 | `fe83db2d5fc6`  |
| 2189   | Layout 1 | `fe83db2d5fc6`  |
| 2183   | Layout 1 | `fe83db2d5fc6`  |
| 2179   | Layout 1 | `fe83db2d5fc6`  |
| 2171   | Layout 1 | `fe83db2d5fc6`  |
| 2163   | Layout 1 | `fe83db2d5fc6`  |
| 2156   | Layout 1 | `fe83db2d5fc6`  |
| 2151   | Layout 1 | `fe83db2d5fc6`  |
| 2147   | Layout 1 | `fe83db2d5fc6`  |
| 2142   | Layout 1 | `fe83db2d5fc6`  |
| 2138   | Layout 1 | `fe83db2d5fc6`  |
| 2134   | Layout 1 | `fe83db2d5fc6`  |
| 2130   | Layout 1 | `fe83db2d5fc6`  |
| 2122   | Layout 1 | `fe83db2d5fc6`  |
| 2107   | Layout 1 | `fe83db2d5fc6`  |
| 2098   | Layout 1 | `fe83db2d5fc6`  |
| 2089   | Layout 1 | `fe83db2d5fc6`  |
| 2081   | Layout 1 | `fe83db2d5fc6`  |
| 2073   | Layout 1 | `fe83db2d5fc6`  |
| 2067   | Layout 1 | `fe83db2d5fc6`  |
| 2063   | Layout 1 | `fe83db2d5fc6`  |
| 2059   | Layout 1 | `fe83db2d5fc6`  |
| 2052   | Layout 1 | `fe83db2d5fc6`  |
| 2044   | Layout 1 | `fe83db2d5fc6`  |
| 2039   | Layout 1 | `fe83db2d5fc6`  |
| 2032   | Layout 1 | `fe83db2d5fc6`  |
| 2025   | Layout 1 | `fe83db2d5fc6`  |
| 2011   | Layout 1 | `fe83db2d5fc6`  |
| 2005   | Layout 1 | `fe83db2d5fc6`  |
| 2000   | Layout 1 | `fe83db2d5fc6`  |
| 1996   | Layout 1 | `fe83db2d5fc6`  |
| 1991   | Layout 1 | `fe83db2d5fc6`  |
| 1985   | Layout 1 | `fe83db2d5fc6`  |
| 1980   | Layout 1 | `fe83db2d5fc6`  |
| 1969   | Layout 1 | `fe83db2d5fc6`  |
| 1964   | Layout 1 | `fe83db2d5fc6`  |
| 1958   | Layout 1 | `fe83db2d5fc6`  |
| 1950   | Layout 1 | `fe83db2d5fc6`  |
| 1945   | Layout 1 | `fe83db2d5fc6`  |
| 1937   | Layout 1 | `fe83db2d5fc6`  |
| 1933   | Layout 1 | `fe83db2d5fc6`  |
| 1927   | Layout 1 | `fe83db2d5fc6`  |
| 1921   | Layout 1 | `fe83db2d5fc6`  |
| 1914   | Layout 1 | `fe83db2d5fc6`  |
| 1908   | Layout 1 | `fe83db2d5fc6`  |
| 1897   | Layout 1 | `fe83db2d5fc6`  |
| 1892   | Layout 1 | `fe83db2d5fc6`  |
| 1886   | Layout 1 | `fe83db2d5fc6`  |
| 1881   | Layout 1 | `fe83db2d5fc6`  |
| 1871   | Layout 1 | `fe83db2d5fc6`  |
| 1866   | Layout 1 | `fe83db2d5fc6`  |
| 1862   | Layout 1 | `fe83db2d5fc6`  |
| 1854   | Layout 1 | `fe83db2d5fc6`  |
| 1846   | Layout 1 | `fe83db2d5fc6`  |
| 1838   | Layout 1 | `fe83db2d5fc6`  |
| 1832   | Layout 1 | `fe83db2d5fc6`  |
| 1826   | Layout 1 | `fe83db2d5fc6`  |
| 1822   | Layout 1 | `fe83db2d5fc6`  |
| 1818   | Layout 1 | `fe83db2d5fc6`  |
| 1804   | Layout 1 | `fe83db2d5fc6`  |
| 1794   | Layout 1 | `fe83db2d5fc6`  |
| 1790   | Layout 1 | `fe83db2d5fc6`  |
| 1784   | Layout 1 | `fe83db2d5fc6`  |
| 1774   | Layout 1 | `fe83db2d5fc6`  |
| 1771   | Layout 1 | `fe83db2d5fc6`  |
| 1762   | Layout 1 | `fe83db2d5fc6`  |
| 1759   | Layout 1 | `fe83db2d5fc6`  |
| 1754   | Layout 1 | `fe83db2d5fc6`  |
| 1749   | Layout 1 | `fe83db2d5fc6`  |
| 1743   | Layout 1 | `fe83db2d5fc6`  |
| 1737   | Layout 1 | `fe83db2d5fc6`  |
| 1731   | Layout 1 | `fe83db2d5fc6`  |
| 1725   | Layout 1 | `fe83db2d5fc6`  |
| 1717   | Layout 1 | `fe83db2d5fc6`  |
| 1710   | Layout 1 | `fe83db2d5fc6`  |
| 1704   | Layout 1 | `fe83db2d5fc6`  |
| 1698   | Layout 1 | `fe83db2d5fc6`  |
| 1690   | Layout 1 | `fe83db2d5fc6`  |
| 1685   | Layout 1 | `fe83db2d5fc6`  |
| 1680   | Layout 1 | `fe83db2d5fc6`  |
| 1674   | Layout 1 | `fe83db2d5fc6`  |
| 1668   | Layout 1 | `fe83db2d5fc6`  |
| 1659   | Layout 1 | `fe83db2d5fc6`  |
| 1649   | No file  | `fe83db2d5fc6`  |
| 1642   | No file  | `fe83db2d5fc6`  |
| 1636   | No file  | `fe83db2d5fc6`  |
| 1628   | No file  | `fe83db2d5fc6`  |
| 1622   | No file  | `fe83db2d5fc6`  |
| 1614   | No file  | `fe83db2d5fc6`  |
| 1608   | No file  | `fe83db2d5fc6`  |
| 1602   | No file  | `fe83db2d5fc6`  |
| 1598   | No file  | `fe83db2d5fc6`  |
| 1594   | No file  | `fe83db2d5fc6`  |
| 1590   | No file  | `fe83db2d5fc6`  |
| 1587   | No file  | `fe83db2d5fc6`  |
| 1584   | No file  | `fe83db2d5fc6`  |
| 1579   | No file  | `fe83db2d5fc6`  |
| 1572   | No file  | `fe83db2d5fc6`  |
| 1565   | No file  | `fe83db2d5fc6`  |
| 1559   | No file  | `fe83db2d5fc6`  |
| 1554   | No file  | `fe83db2d5fc6`  |
| 1547   | No file  | `fe83db2d5fc6`  |
| 1537   | No file  | `fe83db2d5fc6`  |
| 1529   | No file  | `fe83db2d5fc6`  |
| 1524   | No file  | `fe83db2d5fc6`  |
| 1519   | No file  | `fe83db2d5fc6`  |
| 1509   | No file  | `fe83db2d5fc6`  |
| 1506   | No file  | `fe83db2d5fc6`  |
| 1504   | No file  | `fe83db2d5fc6`  |
| 1500   | No file  | `fe83db2d5fc6`  |
| 1493   | No file  | `fe83db2d5fc6`  |
| 1489   | No file  | `fe83db2d5fc6`  |
| 1485   | No file  | `fe83db2d5fc6`  |
| 1481   | No file  | `fe83db2d5fc6`  |
| 1474   | No file  | `fe83db2d5fc6`  |
| 1466   | No file  | `fe83db2d5fc6`  |
| 1462   | No file  | `fe83db2d5fc6`  |
| 1459   | No file  | `fe83db2d5fc6`  |
| 1453   | No file  | `fe83db2d5fc6`  |
| 1450   | No file  | `fe83db2d5fc6`  |
| 1445   | No file  | `fe83db2d5fc6`  |
| 1439   | No file  | `fe83db2d5fc6`  |
| 1433   | No file  | `fe83db2d5fc6`  |
| 1430   | No file  | `fe83db2d5fc6`  |
| 1426   | No file  | `fe83db2d5fc6`  |
| 1421   | No file  | `fe83db2d5fc6`  |
| 1417   | No file  | `fe83db2d5fc6`  |
| 1416   | No file  | `fe83db2d5fc6`  |
| 1409   | No file  | `fe83db2d5fc6`  |
| 1405   | No file  | `fe83db2d5fc6`  |
| 1401   | No file  | `fe83db2d5fc6`  |
| 1396   | No file  | `fe83db2d5fc6`  |
| 1391   | No file  | `fe83db2d5fc6`  |
| 1390   | No file  | `fe83db2d5fc6`  |
| 1386   | No file  | `fe83db2d5fc6`  |
| 1381   | No file  | `fe83db2d5fc6`  |
| 1379   | No file  | `fe83db2d5fc6`  |
| 1372   | No file  | `fe83db2d5fc6`  |
| 1366   | No file  | `fe83db2d5fc6`  |
| 1364   | No file  | `fe83db2d5fc6`  |
| 1363   | No file  | `fe83db2d5fc6`  |
| 1360   | No file  | `fe83db2d5fc6`  |
| 1358   | No file  | `fe83db2d5fc6`  |
| 1355   | No file  | `fe83db2d5fc6`  |
| 1351   | No file  | `fe83db2d5fc6`  |
| 1348   | No file  | `fe83db2d5fc6`  |
| 1346   | No file  | `fe83db2d5fc6`  |
| 1341   | No file  | `fe83db2d5fc6`  |
| 1340   | No file  | `fe83db2d5fc6`  |
| 1338   | No file  | `fe83db2d5fc6`  |
| 1335   | No file  | `fe83db2d5fc6`  |
| 1333   | No file  | `fe83db2d5fc6`  |
| 1329   | No file  | `fe83db2d5fc6`  |
| 1327   | No file  | `fe83db2d5fc6`  |
| 1324   | No file  | `fe83db2d5fc6`  |
| 1321   | No file  | `fe83db2d5fc6`  |
| 1319   | No file  | `fe83db2d5fc6`  |
| 1318   | No file  | `fe83db2d5fc6`  |
| 1316   | No file  | `fe83db2d5fc6`  |
| 1313   | No file  | `fe83db2d5fc6`  |
| 1311   | No file  | `fe83db2d5fc6`  |
| 1309   | No file  | `fe83db2d5fc6`  |
| 1304   | No file  | `fe83db2d5fc6`  |
| 1292   | No file  | `fe83db2d5fc6`  |
| 1286   | No file  | `fe83db2d5fc6`  |
| 1280   | No file  | `fe83db2d5fc6`  |
| 1276   | No file  | `fe83db2d5fc6`  |
| 1267   | No file  | `fe83db2d5fc6`  |
| 1261   | No file  | `fe83db2d5fc6`  |
| 1256   | No file  | `fe83db2d5fc6`  |
| 1250   | No file  | `fe83db2d5fc6`  |
| 1246   | No file  | `fe83db2d5fc6`  |
| 1239   | No file  | `fe83db2d5fc6`  |
| 1230   | No file  | `fe83db2d5fc6`  |
| 1226   | No file  | `fe83db2d5fc6`  |
| 1220   | No file  | `fe83db2d5fc6`  |
| 1217   | No file  | `fe83db2d5fc6`  |
| 1211   | No file  | `fe83db2d5fc6`  |
| 1210   | No file  | `fe83db2d5fc6`  |
| 1208   | No file  | `fe83db2d5fc6`  |
| 1203   | No file  | `fe83db2d5fc6`  |
| 1197   | No file  | `fe83db2d5fc6`  |
| 1194   | No file  | `fe83db2d5fc6`  |
| 1192   | No file  | `fe83db2d5fc6`  |
| 1187   | No file  | `fe83db2d5fc6`  |
| 1183   | No file  | `fe83db2d5fc6`  |
| 1177   | No file  | `fe83db2d5fc6`  |
| 1173   | No file  | `fe83db2d5fc6`  |
| 1167   | No file  | `fe83db2d5fc6`  |
| 1164   | No file  | `fe83db2d5fc6`  |
| 1156   | No file  | `fe83db2d5fc6`  |
| 1149   | No file  | `fe83db2d5fc6`  |
| 1144   | No file  | `fe83db2d5fc6`  |
| 1137   | No file  | `fe83db2d5fc6`  |
| 1132   | No file  | `fe83db2d5fc6`  |
| 1127   | No file  | `fe83db2d5fc6`  |
| 1122   | No file  | `fe83db2d5fc6`  |
| 1118   | No file  | `fe83db2d5fc6`  |
| 1114   | No file  | `fe83db2d5fc6`  |
| 1109   | No file  | `fe83db2d5fc6`  |
| 1102   | No file  | `fe83db2d5fc6`  |
| 1096   | No file  | `fe83db2d5fc6`  |
| 1088   | No file  | `fe83db2d5fc6`  |
| 1081   | No file  | `fe83db2d5fc6`  |
| 1076   | No file  | `fe83db2d5fc6`  |
| 1069   | No file  | `fe83db2d5fc6`  |
| 1064   | No file  | `fe83db2d5fc6`  |
| 1058   | No file  | `fe83db2d5fc6`  |
| 1051   | No file  | `fe83db2d5fc6`  |
| 1044   | No file  | `fe83db2d5fc6`  |
| 1036   | No file  | `fe83db2d5fc6`  |
| 1026   | No file  | `fe83db2d5fc6`  |
| 1016   | No file  | `fe83db2d5fc6`  |
| 1009   | No file  | `fe83db2d5fc6`  |
| 1005   | No file  | `fe83db2d5fc6`  |
| 1000   | No file  | `fe83db2d5fc6`  |
| 998    | No file  | `fe83db2d5fc6`  |
| 990    | No file  | `fe83db2d5fc6`  |
| 979    | No file  | `fe83db2d5fc6`  |
| 972    | No file  | `fe83db2d5fc6`  |
| 963    | No file  | `fe83db2d5fc6`  |
| 955    | No file  | `fe83db2d5fc6`  |
| 946    | No file  | `fe83db2d5fc6`  |
| 938    | No file  | `fe83db2d5fc6`  |
| 927    | No file  | `fe83db2d5fc6`  |
| 911    | No file  | `fe83db2d5fc6`  |
| 904    | No file  | `fe83db2d5fc6`  |
| 899    | No file  | `fe83db2d5fc6`  |
| 894    | No file  | `fe83db2d5fc6`  |
| 885    | No file  | `fe83db2d5fc6`  |
| 879    | No file  | `fe83db2d5fc6`  |
| 872    | No file  | `fe83db2d5fc6`  |
| 864    | No file  | `fe83db2d5fc6`  |
| 855    | No file  | `fe83db2d5fc6`  |
| 853    | No file  | `fe83db2d5fc6`  |
| 845    | No file  | `fe83db2d5fc6`  |
| 837    | No file  | `fe83db2d5fc6`  |
| 829    | No file  | `fe83db2d5fc6`  |
| 822    | No file  | `fe83db2d5fc6`  |
| 814    | No file  | `fe83db2d5fc6`  |
| 805    | No file  | `fe83db2d5fc6`  |
| 794    | No file  | `fe83db2d5fc6`  |
| 787    | No file  | `fe83db2d5fc6`  |
| 780    | No file  | `fe83db2d5fc6`  |
| 771    | No file  | `fe83db2d5fc6`  |
| 760    | No file  | `fe83db2d5fc6`  |
| 748    | No file  | `fe83db2d5fc6`  |
| 741    | No file  | `fe83db2d5fc6`  |
| 736    | No file  | `fe83db2d5fc6`  |
| 731    | No file  | `fe83db2d5fc6`  |
| 723    | No file  | `fe83db2d5fc6`  |
| 711    | No file  | `fe83db2d5fc6`  |
| 707    | No file  | `fe83db2d5fc6`  |
| 697    | No file  | `fe83db2d5fc6`  |
| 689    | No file  | `fe83db2d5fc6`  |
| 683    | No file  | `fe83db2d5fc6`  |
| 678    | No file  | `fe83db2d5fc6`  |
| 670    | No file  | `fe83db2d5fc6`  |
| 661    | No file  | `fe83db2d5fc6`  |
| 656    | No file  | `fe83db2d5fc6`  |
| 652    | No file  | `fe83db2d5fc6`  |
| 643    | No file  | `fe83db2d5fc6`  |
| 637    | No file  | `fe83db2d5fc6`  |
| 630    | No file  | `fe83db2d5fc6`  |
| 627    | No file  | `fe83db2d5fc6`  |
| 621    | No file  | `fe83db2d5fc6`  |
| 617    | No file  | `fe83db2d5fc6`  |
| 615    | No file  | `fe83db2d5fc6`  |
| 606    | No file  | `fe83db2d5fc6`  |
| 599    | No file  | `fe83db2d5fc6`  |
| 592    | No file  | `fe83db2d5fc6`  |
| 586    | No file  | `fe83db2d5fc6`  |
| 577    | No file  | `fe83db2d5fc6`  |
| 569    | No file  | `fe83db2d5fc6`  |
| 561    | No file  | `fe83db2d5fc6`  |
| 554    | No file  | `fe83db2d5fc6`  |
| 542    | No file  | `fe83db2d5fc6`  |
| 532    | No file  | `fe83db2d5fc6`  |
| 531    | No file  | `fe83db2d5fc6`  |
| 526    | No file  | `fe83db2d5fc6`  |
| 521    | No file  | `fe83db2d5fc6`  |
| 517    | No file  | `fe83db2d5fc6`  |
| 510    | No file  | `fe83db2d5fc6`  |
| 508    | No file  | `fe83db2d5fc6`  |
| 504    | No file  | `fe83db2d5fc6`  |
| 497    | No file  | `fe83db2d5fc6`  |
| 491    | No file  | `fe83db2d5fc6`  |
| 485    | No file  | `fe83db2d5fc6`  |
| 478    | No file  | `fe83db2d5fc6`  |
| 472    | No file  | `fe83db2d5fc6`  |
| 466    | No file  | `fe83db2d5fc6`  |
| 457    | No file  | `fe83db2d5fc6`  |
| 452    | No file  | `fe83db2d5fc6`  |
| 449    | No file  | `fe83db2d5fc6`  |
| 435    | No file  | `fe83db2d5fc6`  |

<!-- versions:end -->

## Companion Files

None. The handler names each challenge with LOC type 48 from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows, one per grouped challenge     |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 10 bytes + challenge keys)

| Offset  | Type                   | Field              | Notes                                                            |
| ------- | ---------------------- | ------------------ | ---------------------------------------------------------------- |
| `+0x00` | u16                    | main_challenge_key | The group's challenge with the highest Pearl goal; one of `challenge_keys` |
| `+0x02` | u32                    | max_reset          | How often the group's challenges can be reset: `2` on the event groups, `1` on the other two (client 3483) |
| `+0x06` | u32                    | challenge_count    | Number of `challenge_keys`                                       |
| `+0x0A` | u16[challenge_count]   | challenge_keys     | The group's challenges in key order (LOC type 48)                |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                   |
| ------- | ------------------ | ------------ | ----------------------- |
| `+0x00` | u32                | string_count | Number of strings       |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Groups

The groups of client 3483 with their LOC type 48 names and event periods.

| `main_challenge_key` | `challenge_keys` | `max_reset` | Rows | Challenges                                              |
| -------------------- | ---------------- | ------------ | ---- | ------------------------------------------------------- |
| 2984                 | 2981 to 2984     | 2            | 4    | [Event] Use 5,000 to 20,000 Pearls, Aug 2 to 8, 2021    |
| 2988                 | 2985 to 2988     | 2            | 4    | The same, Aug 9 to 15, 2021                             |
| 2992                 | 2989 to 2992     | 2            | 4    | The same, Aug 16 to 22, 2021                            |
| 2996                 | 2993 to 2996     | 2            | 4    | The same, Aug 23 to 29, 2021                            |
| 3000                 | 2997 to 3000     | 2            | 4    | The same, Aug 30 to Sep 5, 2021                         |
| 4200                 | 4200 to 4206     | 1            | 7    | Spend 44,000 Pearls (`4200`) down to Spend 800 Pearls (`4206`) |
| 4177                 | 4177 to 4182     | 1            | 6    | Spend 44,000 Pearls (`4177`) down to Spend 800 Pearls (`4182`) |

Client 1784 has the five event groups only (20 rows).

## Field Names

`max_reset` is the column `maxReset` of the `PearlPayback_Group` sheet of
the version 1784 server datasheets. Its 5 rows are the five event groups by
`MainGroupKey` (`2984` to `3000`), all with a `maxReset` of `2`, the value
of the client 1784 file, and `ResetKeyList` lists the group's challenges.
The Lua reads the value through
`ToClient_maxPearlUsedChallengeResetCount(mainNo)` (checked in the game code
of client 1784).

The `Challenge_Table` sheet has the event challenges `2981` to `3000` (Type
`9`, CompleteConditionType `10`, ConditionParam1 `5000` to `20000` Pearls) and
confirms `challenge_keys` as challenge keys. The Lua of client 3482 maps a
challenge to its group with
`ToClient_getPearlUsedChallengeMainNo(challengeKey)` and counts the group's
resets with `ToClient_currentPearlUsedChallengeResetCount` on the key it
returns. The first field of each row is a challenge of the group, so it takes
the name `main_challenge_key`.

## Notes

- The rows of one group are identical: the client keeps one entry per
  challenge, and the file does not store that challenge's key. The
  row count equals the sum of the groups' challenge counts (33, that is 5
  x 4 plus 7 plus 6, on client 3483), so the file holds one row per
  challenge in a group.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/enchantshop_tables.py`:
  the main challenge and the challenge list, each key with its LOC type 48
  name.
