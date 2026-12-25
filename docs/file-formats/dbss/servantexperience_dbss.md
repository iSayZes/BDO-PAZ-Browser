# `servantexperience.dbss` Format

## Purpose

Level table of the mounts and ships (servants): one record per servant
character and level, with the EXP to the next level, max HP, stamina and
weight, the four movement stats and the dice that add a random bonus on each
level-up. Each record holds
the stat body of [experience.bss](../bss/experience_bss.md) in its middle. On client
3464 the file has 20,885 records for 418 servants.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes     | Records                                 | Row bytes |
| ------ | -------------- | ------------------------------ | --------- | --------------------------------------- | --------- |
| 3      | 3561 and later | `servantexperience.dbss`       | 8,996,326 | 64,485 Body String, 21,495 Level Record | 18        |
| 3      | 3561 and later | `servantexperienceoffset.dbss` | 343,924   | 21,495 Index Row                        | 16        |
| 2      | 3326 to 3537   | `servantexperience.dbss`       | 8,360,280 | 62,655 Body String, 20,885 Level Record | 18        |
| 2      | 3326 to 3537   | `servantexperienceoffset.dbss` | 250,624   | 20,885 Index Row                        | 12        |
| 1      | 1338 to 2907   | `servantexperience.dbss`       | 7,631,446 | 55,359 Body String, 18,453 Level Record | 18        |
| 1      | 1338 to 2907   | `servantexperienceoffset.dbss` | 221,440   | 18,453 Index Row                        | 12        |

| Layout | File                           | Known               | Unknown             |
| ------ | ------------------------------ | ------------------- | ------------------- |
| 3      | `servantexperience.dbss`       | 4,052,476 B (45.0%) | 4,943,850 B (55.0%) |
| 3      | `servantexperienceoffset.dbss` | 343,924 B (100.0%)  | 0 B (0.0%)          |
| 2      | `servantexperience.dbss`       | 3,890,890 B (46.5%) | 4,469,390 B (53.5%) |
| 2      | `servantexperienceoffset.dbss` | 250,624 B (100.0%)  | 0 B (0.0%)          |
| 1      | `servantexperience.dbss`       | 3,424,162 B (44.9%) | 4,207,284 B (55.1%) |
| 1      | `servantexperienceoffset.dbss` | 221,440 B (100.0%)  | 0 B (0.0%)          |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `5fd5303a3e17`  |
| 3537   | Layout 2             | `5fd5303a3e17`  |
| 3483   | Layout 2             | `5fd5303a3e17`  |
| 3482   | Layout 2             | `5fd5303a3e17`  |
| 3474   | Layout 2             | `5fd5303a3e17`  |
| 3473   | Layout 2             | `5fd5303a3e17`  |
| 3464   | Layout 2             | `5fd5303a3e17`  |
| 3458   | Layout 2             | `5fd5303a3e17`  |
| 3454   | Layout 2             | `5fd5303a3e17`  |
| 3444   | Layout 2             | `5fd5303a3e17`  |
| 3435   | Layout 2             | `5fd5303a3e17`  |
| 3426   | Layout 2             | `5fd5303a3e17`  |
| 3418   | Layout 2             | `5fd5303a3e17`  |
| 3412   | Layout 2             | `5fd5303a3e17`  |
| 3402   | Layout 2             | `5fd5303a3e17`  |
| 3396   | Layout 2             | `5fd5303a3e17`  |
| 3387   | Layout 2             | `5fd5303a3e17`  |
| 3381   | Layout 2             | `5fd5303a3e17`  |
| 3373   | Layout 2             | `5fd5303a3e17`  |
| 3364   | Layout 2             | `5fd5303a3e17`  |
| 3356   | Layout 2             | `5fd5303a3e17`  |
| 3349   | Layout 2             | `5fd5303a3e17`  |
| 3342   | Layout 2             | `5fd5303a3e17`  |
| 3335   | Layout 2             | `5fd5303a3e17`  |
| 3326   | Layout 2             | `5fd5303a3e17`  |
| 3321   | No documented layout | `5fd5303a3e17`  |
| 3314   | No documented layout | `5fd5303a3e17`  |
| 3303   | No documented layout | `5fd5303a3e17`  |
| 3302   | No documented layout | `5fd5303a3e17`  |
| 3293   | No documented layout | `5fd5303a3e17`  |
| 3283   | No documented layout | `5fd5303a3e17`  |
| 3275   | No documented layout | `5fd5303a3e17`  |
| 3267   | No documented layout | `5fd5303a3e17`  |
| 3258   | No documented layout | `5fd5303a3e17`  |
| 3251   | No documented layout | `5fd5303a3e17`  |
| 3242   | No documented layout | `5fd5303a3e17`  |
| 3235   | No documented layout | `5fd5303a3e17`  |
| 3229   | No documented layout | `5fd5303a3e17`  |
| 3212   | No documented layout | `5fd5303a3e17`  |
| 3203   | No documented layout | `5fd5303a3e17`  |
| 3193   | No documented layout | `5fd5303a3e17`  |
| 3186   | No documented layout | `5fd5303a3e17`  |
| 3177   | No documented layout | `5fd5303a3e17`  |
| 3169   | No documented layout | `5fd5303a3e17`  |
| 3158   | No documented layout | `5fd5303a3e17`  |
| 3151   | No documented layout | `5fd5303a3e17`  |
| 3144   | No documented layout | `5fd5303a3e17`  |
| 3133   | No documented layout | `5fd5303a3e17`  |
| 3125   | No documented layout | `5fd5303a3e17`  |
| 3118   | No documented layout | `5fd5303a3e17`  |
| 3111   | No documented layout | `5fd5303a3e17`  |
| 3103   | No documented layout | `5fd5303a3e17`  |
| 3095   | No documented layout | `5fd5303a3e17`  |
| 3086   | No documented layout | `5fd5303a3e17`  |
| 3072   | No documented layout | `5fd5303a3e17`  |
| 3062   | No documented layout | `5fd5303a3e17`  |
| 3052   | No documented layout | `5fd5303a3e17`  |
| 3045   | No documented layout | `5fd5303a3e17`  |
| 3037   | No documented layout | `5fd5303a3e17`  |
| 3030   | No documented layout | `5fd5303a3e17`  |
| 3021   | No documented layout | `5fd5303a3e17`  |
| 3012   | No documented layout | `5fd5303a3e17`  |
| 3002   | No documented layout | `5fd5303a3e17`  |
| 2995   | No documented layout | `5fd5303a3e17`  |
| 2987   | No documented layout | `5fd5303a3e17`  |
| 2978   | No documented layout | `5fd5303a3e17`  |
| 2970   | No documented layout | `5fd5303a3e17`  |
| 2959   | No documented layout | `5fd5303a3e17`  |
| 2951   | No documented layout | `5fd5303a3e17`  |
| 2942   | No documented layout | `5fd5303a3e17`  |
| 2935   | No documented layout | `5fd5303a3e17`  |
| 2932   | No documented layout | `5fd5303a3e17`  |
| 2923   | No documented layout | `5fd5303a3e17`  |
| 2919   | No documented layout | `5fd5303a3e17`  |
| 2907   | Layout 1             | `5fd5303a3e17`  |
| 2900   | Layout 1             | `5fd5303a3e17`  |
| 2891   | Layout 1             | `5fd5303a3e17`  |
| 2882   | Layout 1             | `5fd5303a3e17`  |
| 2872   | Layout 1             | `5fd5303a3e17`  |
| 2863   | Layout 1             | `5fd5303a3e17`  |
| 2855   | Layout 1             | `5fd5303a3e17`  |
| 2849   | Layout 1             | `5fd5303a3e17`  |
| 2844   | Layout 1             | `5fd5303a3e17`  |
| 2834   | Layout 1             | `5fd5303a3e17`  |
| 2825   | Layout 1             | `5fd5303a3e17`  |
| 2819   | Layout 1             | `5fd5303a3e17`  |
| 2811   | Layout 1             | `5fd5303a3e17`  |
| 2803   | Layout 1             | `5fd5303a3e17`  |
| 2794   | Layout 1             | `5fd5303a3e17`  |
| 2783   | Layout 1             | `5fd5303a3e17`  |
| 2774   | Layout 1             | `5fd5303a3e17`  |
| 2765   | Layout 1             | `5fd5303a3e17`  |
| 2756   | Layout 1             | `5fd5303a3e17`  |
| 2750   | Layout 1             | `5fd5303a3e17`  |
| 2743   | Layout 1             | `5fd5303a3e17`  |
| 2736   | Layout 1             | `5fd5303a3e17`  |
| 2726   | Layout 1             | `5fd5303a3e17`  |
| 2717   | Layout 1             | `5fd5303a3e17`  |
| 2709   | Layout 1             | `5fd5303a3e17`  |
| 2703   | Layout 1             | `5fd5303a3e17`  |
| 2695   | Layout 1             | `5fd5303a3e17`  |
| 2684   | Layout 1             | `5fd5303a3e17`  |
| 2672   | Layout 1             | `5fd5303a3e17`  |
| 2665   | Layout 1             | `5fd5303a3e17`  |
| 2657   | Layout 1             | `5fd5303a3e17`  |
| 2649   | Layout 1             | `5fd5303a3e17`  |
| 2644   | Layout 1             | `5fd5303a3e17`  |
| 2637   | Layout 1             | `5fd5303a3e17`  |
| 2629   | Layout 1             | `5fd5303a3e17`  |
| 2619   | Layout 1             | `5fd5303a3e17`  |
| 2612   | Layout 1             | `5fd5303a3e17`  |
| 2606   | Layout 1             | `5fd5303a3e17`  |
| 2602   | Layout 1             | `5fd5303a3e17`  |
| 2601   | Layout 1             | `5fd5303a3e17`  |
| 2592   | Layout 1             | `5fd5303a3e17`  |
| 2583   | Layout 1             | `5fd5303a3e17`  |
| 2575   | Layout 1             | `5fd5303a3e17`  |
| 2567   | Layout 1             | `5fd5303a3e17`  |
| 2560   | Layout 1             | `5fd5303a3e17`  |
| 2553   | Layout 1             | `5fd5303a3e17`  |
| 2545   | Layout 1             | `5fd5303a3e17`  |
| 2538   | Layout 1             | `5fd5303a3e17`  |
| 2529   | Layout 1             | `5fd5303a3e17`  |
| 2519   | Layout 1             | `5fd5303a3e17`  |
| 2513   | Layout 1             | `5fd5303a3e17`  |
| 2510   | Layout 1             | `5fd5303a3e17`  |
| 2507   | Layout 1             | `5fd5303a3e17`  |
| 2503   | Layout 1             | `5fd5303a3e17`  |
| 2498   | Layout 1             | `5fd5303a3e17`  |
| 2492   | Layout 1             | `5fd5303a3e17`  |
| 2487   | Layout 1             | `5fd5303a3e17`  |
| 2480   | Layout 1             | `5fd5303a3e17`  |
| 2474   | Layout 1             | `5fd5303a3e17`  |
| 2468   | Layout 1             | `5fd5303a3e17`  |
| 2460   | Layout 1             | `5fd5303a3e17`  |
| 2453   | Layout 1             | `5fd5303a3e17`  |
| 2444   | Layout 1             | `5fd5303a3e17`  |
| 2438   | Layout 1             | `5fd5303a3e17`  |
| 2434   | Layout 1             | `5fd5303a3e17`  |
| 2429   | Layout 1             | `5fd5303a3e17`  |
| 2421   | Layout 1             | `5fd5303a3e17`  |
| 2414   | Layout 1             | `5fd5303a3e17`  |
| 2407   | Layout 1             | `5fd5303a3e17`  |
| 2401   | Layout 1             | `5fd5303a3e17`  |
| 2397   | Layout 1             | `5fd5303a3e17`  |
| 2393   | Layout 1             | `5fd5303a3e17`  |
| 2384   | Layout 1             | `5fd5303a3e17`  |
| 2378   | Layout 1             | `5fd5303a3e17`  |
| 2372   | Layout 1             | `5fd5303a3e17`  |
| 2358   | Layout 1             | `5fd5303a3e17`  |
| 2352   | Layout 1             | `5fd5303a3e17`  |
| 2347   | Layout 1             | `5fd5303a3e17`  |
| 2343   | Layout 1             | `5fd5303a3e17`  |
| 2335   | Layout 1             | `5fd5303a3e17`  |
| 2327   | Layout 1             | `5fd5303a3e17`  |
| 2324   | Layout 1             | `5fd5303a3e17`  |
| 2319   | Layout 1             | `5fd5303a3e17`  |
| 2313   | Layout 1             | `5fd5303a3e17`  |
| 2308   | Layout 1             | `5fd5303a3e17`  |
| 2302   | Layout 1             | `5fd5303a3e17`  |
| 2295   | Layout 1             | `5fd5303a3e17`  |
| 2290   | Layout 1             | `5fd5303a3e17`  |
| 2284   | Layout 1             | `5fd5303a3e17`  |
| 2276   | Layout 1             | `5fd5303a3e17`  |
| 2269   | Layout 1             | `5fd5303a3e17`  |
| 2259   | Layout 1             | `5fd5303a3e17`  |
| 2250   | Layout 1             | `5fd5303a3e17`  |
| 2243   | Layout 1             | `5fd5303a3e17`  |
| 2235   | Layout 1             | `5fd5303a3e17`  |
| 2229   | Layout 1             | `5fd5303a3e17`  |
| 2224   | Layout 1             | `5fd5303a3e17`  |
| 2218   | Layout 1             | `5fd5303a3e17`  |
| 2215   | Layout 1             | `5fd5303a3e17`  |
| 2207   | Layout 1             | `5fd5303a3e17`  |
| 2203   | Layout 1             | `5fd5303a3e17`  |
| 2196   | Layout 1             | `5fd5303a3e17`  |
| 2192   | Layout 1             | `5fd5303a3e17`  |
| 2189   | Layout 1             | `5fd5303a3e17`  |
| 2183   | Layout 1             | `5fd5303a3e17`  |
| 2179   | Layout 1             | `5fd5303a3e17`  |
| 2171   | Layout 1             | `5fd5303a3e17`  |
| 2163   | Layout 1             | `5fd5303a3e17`  |
| 2156   | Layout 1             | `5fd5303a3e17`  |
| 2151   | Layout 1             | `5fd5303a3e17`  |
| 2147   | Layout 1             | `5fd5303a3e17`  |
| 2142   | Layout 1             | `5fd5303a3e17`  |
| 2138   | Layout 1             | `5fd5303a3e17`  |
| 2134   | Layout 1             | `5fd5303a3e17`  |
| 2130   | Layout 1             | `5fd5303a3e17`  |
| 2122   | Layout 1             | `5fd5303a3e17`  |
| 2107   | Layout 1             | `5fd5303a3e17`  |
| 2098   | Layout 1             | `5fd5303a3e17`  |
| 2089   | Layout 1             | `5fd5303a3e17`  |
| 2081   | Layout 1             | `5fd5303a3e17`  |
| 2073   | Layout 1             | `5fd5303a3e17`  |
| 2067   | Layout 1             | `5fd5303a3e17`  |
| 2063   | Layout 1             | `5fd5303a3e17`  |
| 2059   | Layout 1             | `5fd5303a3e17`  |
| 2052   | Layout 1             | `5fd5303a3e17`  |
| 2044   | Layout 1             | `5fd5303a3e17`  |
| 2039   | Layout 1             | `5fd5303a3e17`  |
| 2032   | Layout 1             | `5fd5303a3e17`  |
| 2025   | Layout 1             | `5fd5303a3e17`  |
| 2011   | Layout 1             | `5fd5303a3e17`  |
| 2005   | Layout 1             | `5fd5303a3e17`  |
| 2000   | Layout 1             | `5fd5303a3e17`  |
| 1996   | Layout 1             | `5fd5303a3e17`  |
| 1991   | Layout 1             | `5fd5303a3e17`  |
| 1985   | Layout 1             | `5fd5303a3e17`  |
| 1980   | Layout 1             | `5fd5303a3e17`  |
| 1969   | Layout 1             | `5fd5303a3e17`  |
| 1964   | Layout 1             | `5fd5303a3e17`  |
| 1958   | Layout 1             | `5fd5303a3e17`  |
| 1950   | Layout 1             | `5fd5303a3e17`  |
| 1945   | Layout 1             | `5fd5303a3e17`  |
| 1937   | Layout 1             | `5fd5303a3e17`  |
| 1933   | Layout 1             | `5fd5303a3e17`  |
| 1927   | Layout 1             | `5fd5303a3e17`  |
| 1921   | Layout 1             | `5fd5303a3e17`  |
| 1914   | Layout 1             | `5fd5303a3e17`  |
| 1908   | Layout 1             | `5fd5303a3e17`  |
| 1897   | Layout 1             | `5fd5303a3e17`  |
| 1892   | Layout 1             | `5fd5303a3e17`  |
| 1886   | Layout 1             | `5fd5303a3e17`  |
| 1881   | Layout 1             | `5fd5303a3e17`  |
| 1871   | Layout 1             | `5fd5303a3e17`  |
| 1866   | Layout 1             | `5fd5303a3e17`  |
| 1862   | Layout 1             | `5fd5303a3e17`  |
| 1854   | Layout 1             | `5fd5303a3e17`  |
| 1846   | Layout 1             | `5fd5303a3e17`  |
| 1838   | Layout 1             | `5fd5303a3e17`  |
| 1832   | Layout 1             | `5fd5303a3e17`  |
| 1826   | Layout 1             | `5fd5303a3e17`  |
| 1822   | Layout 1             | `5fd5303a3e17`  |
| 1818   | Layout 1             | `5fd5303a3e17`  |
| 1804   | Layout 1             | `5fd5303a3e17`  |
| 1794   | Layout 1             | `5fd5303a3e17`  |
| 1790   | Layout 1             | `5fd5303a3e17`  |
| 1784   | Layout 1             | `5fd5303a3e17`  |
| 1774   | Layout 1             | `5fd5303a3e17`  |
| 1771   | Layout 1             | `5fd5303a3e17`  |
| 1762   | Layout 1             | `5fd5303a3e17`  |
| 1759   | Layout 1             | `5fd5303a3e17`  |
| 1754   | Layout 1             | `5fd5303a3e17`  |
| 1749   | Layout 1             | `5fd5303a3e17`  |
| 1743   | Layout 1             | `5fd5303a3e17`  |
| 1737   | Layout 1             | `5fd5303a3e17`  |
| 1731   | Layout 1             | `5fd5303a3e17`  |
| 1725   | Layout 1             | `5fd5303a3e17`  |
| 1717   | Layout 1             | `5fd5303a3e17`  |
| 1710   | Layout 1             | `5fd5303a3e17`  |
| 1704   | Layout 1             | `5fd5303a3e17`  |
| 1698   | Layout 1             | `5fd5303a3e17`  |
| 1690   | Layout 1             | `5fd5303a3e17`  |
| 1685   | Layout 1             | `5fd5303a3e17`  |
| 1680   | Layout 1             | `5fd5303a3e17`  |
| 1674   | Layout 1             | `5fd5303a3e17`  |
| 1668   | Layout 1             | `5fd5303a3e17`  |
| 1659   | Layout 1             | `5fd5303a3e17`  |
| 1649   | Layout 1             | `5fd5303a3e17`  |
| 1642   | Layout 1             | `5fd5303a3e17`  |
| 1636   | Layout 1             | `5fd5303a3e17`  |
| 1628   | Layout 1             | `5fd5303a3e17`  |
| 1622   | Layout 1             | `5fd5303a3e17`  |
| 1614   | Layout 1             | `5fd5303a3e17`  |
| 1608   | Layout 1             | `5fd5303a3e17`  |
| 1602   | Layout 1             | `5fd5303a3e17`  |
| 1598   | Layout 1             | `5fd5303a3e17`  |
| 1594   | Layout 1             | `5fd5303a3e17`  |
| 1590   | Layout 1             | `5fd5303a3e17`  |
| 1587   | Layout 1             | `5fd5303a3e17`  |
| 1584   | Layout 1             | `5fd5303a3e17`  |
| 1579   | Layout 1             | `5fd5303a3e17`  |
| 1572   | Layout 1             | `5fd5303a3e17`  |
| 1565   | Layout 1             | `5fd5303a3e17`  |
| 1559   | Layout 1             | `5fd5303a3e17`  |
| 1554   | Layout 1             | `5fd5303a3e17`  |
| 1547   | Layout 1             | `5fd5303a3e17`  |
| 1537   | Layout 1             | `5fd5303a3e17`  |
| 1529   | Layout 1             | `5fd5303a3e17`  |
| 1524   | Layout 1             | `5fd5303a3e17`  |
| 1519   | Layout 1             | `5fd5303a3e17`  |
| 1509   | Layout 1             | `5fd5303a3e17`  |
| 1506   | Layout 1             | `5fd5303a3e17`  |
| 1504   | Layout 1             | `5fd5303a3e17`  |
| 1500   | Layout 1             | `5fd5303a3e17`  |
| 1493   | Layout 1             | `5fd5303a3e17`  |
| 1489   | Layout 1             | `5fd5303a3e17`  |
| 1485   | Layout 1             | `5fd5303a3e17`  |
| 1481   | Layout 1             | `5fd5303a3e17`  |
| 1474   | Layout 1             | `5fd5303a3e17`  |
| 1466   | Layout 1             | `5fd5303a3e17`  |
| 1462   | Layout 1             | `5fd5303a3e17`  |
| 1459   | Layout 1             | `5fd5303a3e17`  |
| 1453   | Layout 1             | `5fd5303a3e17`  |
| 1450   | Layout 1             | `5fd5303a3e17`  |
| 1445   | Layout 1             | `5fd5303a3e17`  |
| 1439   | Layout 1             | `5fd5303a3e17`  |
| 1433   | Layout 1             | `5fd5303a3e17`  |
| 1430   | Layout 1             | `5fd5303a3e17`  |
| 1426   | Layout 1             | `5fd5303a3e17`  |
| 1421   | Layout 1             | `5fd5303a3e17`  |
| 1417   | Layout 1             | `5fd5303a3e17`  |
| 1416   | Layout 1             | `5fd5303a3e17`  |
| 1409   | Layout 1             | `5fd5303a3e17`  |
| 1405   | Layout 1             | `5fd5303a3e17`  |
| 1401   | Layout 1             | `5fd5303a3e17`  |
| 1396   | Layout 1             | `5fd5303a3e17`  |
| 1391   | Layout 1             | `5fd5303a3e17`  |
| 1390   | Layout 1             | `5fd5303a3e17`  |
| 1386   | Layout 1             | `5fd5303a3e17`  |
| 1381   | Layout 1             | `5fd5303a3e17`  |
| 1379   | Layout 1             | `5fd5303a3e17`  |
| 1372   | Layout 1             | `5fd5303a3e17`  |
| 1366   | Layout 1             | `5fd5303a3e17`  |
| 1364   | Layout 1             | `5fd5303a3e17`  |
| 1363   | Layout 1             | `5fd5303a3e17`  |
| 1360   | Layout 1             | `5fd5303a3e17`  |
| 1358   | Layout 1             | `5fd5303a3e17`  |
| 1355   | Layout 1             | `5fd5303a3e17`  |
| 1351   | Layout 1             | `5fd5303a3e17`  |
| 1348   | Layout 1             | `5fd5303a3e17`  |
| 1346   | Layout 1             | `5fd5303a3e17`  |
| 1341   | Layout 1             | `5fd5303a3e17`  |
| 1340   | Layout 1             | `5fd5303a3e17`  |
| 1338   | Layout 1             | `5fd5303a3e17`  |
| 1335   | No documented layout | `5fd5303a3e17`  |
| 1333   | No documented layout | `5fd5303a3e17`  |
| 1329   | No documented layout | `5fd5303a3e17`  |
| 1327   | No documented layout | `5fd5303a3e17`  |
| 1324   | No documented layout | `5fd5303a3e17`  |
| 1321   | No documented layout | `5fd5303a3e17`  |
| 1319   | No documented layout | `5fd5303a3e17`  |
| 1318   | No documented layout | `5fd5303a3e17`  |
| 1316   | No documented layout | `5fd5303a3e17`  |
| 1313   | No documented layout | `5fd5303a3e17`  |
| 1311   | No documented layout | `5fd5303a3e17`  |
| 1309   | No documented layout | `5fd5303a3e17`  |
| 1304   | No documented layout | `5fd5303a3e17`  |
| 1292   | No documented layout | `5fd5303a3e17`  |
| 1286   | No documented layout | `5fd5303a3e17`  |
| 1280   | No documented layout | `5fd5303a3e17`  |
| 1276   | No documented layout | `5fd5303a3e17`  |
| 1267   | No file              | `5fd5303a3e17`  |
| 1261   | No file              | `5fd5303a3e17`  |
| 1256   | No documented layout | `5fd5303a3e17`  |
| 1250   | No file              | `5fd5303a3e17`  |
| 1246   | No file              | `5fd5303a3e17`  |
| 1239   | No file              | `5fd5303a3e17`  |
| 1230   | No file              | `5fd5303a3e17`  |
| 1226   | No file              | `5fd5303a3e17`  |
| 1220   | No file              | `5fd5303a3e17`  |
| 1217   | No file              | `5fd5303a3e17`  |
| 1211   | No file              | `5fd5303a3e17`  |
| 1210   | No file              | `5fd5303a3e17`  |
| 1208   | No file              | `5fd5303a3e17`  |
| 1203   | No file              | `5fd5303a3e17`  |
| 1197   | No file              | `5fd5303a3e17`  |
| 1194   | No file              | `5fd5303a3e17`  |
| 1192   | No file              | `5fd5303a3e17`  |
| 1187   | No file              | `5fd5303a3e17`  |
| 1183   | No file              | `5fd5303a3e17`  |
| 1177   | No file              | `5fd5303a3e17`  |
| 1173   | No file              | `5fd5303a3e17`  |
| 1167   | No file              | `5fd5303a3e17`  |
| 1164   | No file              | `5fd5303a3e17`  |
| 1156   | No file              | `5fd5303a3e17`  |
| 1149   | No file              | `5fd5303a3e17`  |
| 1144   | No file              | `5fd5303a3e17`  |
| 1137   | No file              | `5fd5303a3e17`  |
| 1132   | No file              | `5fd5303a3e17`  |
| 1127   | No file              | `5fd5303a3e17`  |
| 1122   | No file              | `5fd5303a3e17`  |
| 1118   | No file              | `5fd5303a3e17`  |
| 1114   | No file              | `5fd5303a3e17`  |
| 1109   | No file              | `5fd5303a3e17`  |
| 1102   | No file              | `5fd5303a3e17`  |
| 1096   | No file              | `5fd5303a3e17`  |
| 1088   | No file              | `5fd5303a3e17`  |
| 1081   | No file              | `5fd5303a3e17`  |
| 1076   | No file              | `5fd5303a3e17`  |
| 1069   | No file              | `5fd5303a3e17`  |
| 1064   | No file              | `5fd5303a3e17`  |
| 1058   | No file              | `5fd5303a3e17`  |
| 1051   | No file              | `5fd5303a3e17`  |
| 1044   | No file              | `5fd5303a3e17`  |
| 1036   | No file              | `5fd5303a3e17`  |
| 1026   | No file              | `5fd5303a3e17`  |
| 1016   | No file              | `5fd5303a3e17`  |
| 1009   | No file              | `5fd5303a3e17`  |
| 1005   | No file              | `5fd5303a3e17`  |
| 1000   | No file              | `5fd5303a3e17`  |
| 998    | No file              | `5fd5303a3e17`  |
| 990    | No file              | `5fd5303a3e17`  |
| 979    | No file              | `5fd5303a3e17`  |
| 972    | No file              | `5fd5303a3e17`  |
| 963    | No file              | `5fd5303a3e17`  |
| 955    | No file              | `5fd5303a3e17`  |
| 946    | No file              | `5fd5303a3e17`  |
| 938    | No file              | `5fd5303a3e17`  |
| 927    | No file              | `5fd5303a3e17`  |
| 911    | No file              | `5fd5303a3e17`  |
| 904    | No file              | `5fd5303a3e17`  |
| 899    | No file              | `5fd5303a3e17`  |
| 894    | No file              | `5fd5303a3e17`  |
| 885    | No file              | `5fd5303a3e17`  |
| 879    | No file              | `5fd5303a3e17`  |
| 872    | No file              | `5fd5303a3e17`  |
| 864    | No file              | `5fd5303a3e17`  |
| 855    | No file              | `5fd5303a3e17`  |
| 853    | No file              | `5fd5303a3e17`  |
| 845    | No file              | `5fd5303a3e17`  |
| 837    | No file              | `5fd5303a3e17`  |
| 829    | No file              | `5fd5303a3e17`  |
| 822    | No file              | `5fd5303a3e17`  |
| 814    | No file              | `5fd5303a3e17`  |
| 805    | No file              | `5fd5303a3e17`  |
| 794    | No file              | `5fd5303a3e17`  |
| 787    | No file              | `5fd5303a3e17`  |
| 780    | No file              | `5fd5303a3e17`  |
| 771    | No file              | `5fd5303a3e17`  |
| 760    | No file              | `5fd5303a3e17`  |
| 748    | No file              | `5fd5303a3e17`  |
| 741    | No file              | `5fd5303a3e17`  |
| 736    | No file              | `5fd5303a3e17`  |
| 731    | No file              | `5fd5303a3e17`  |
| 723    | No file              | `5fd5303a3e17`  |
| 711    | No file              | `5fd5303a3e17`  |
| 707    | No file              | `5fd5303a3e17`  |
| 697    | No file              | `5fd5303a3e17`  |
| 689    | No file              | `5fd5303a3e17`  |
| 683    | No file              | `5fd5303a3e17`  |
| 678    | No file              | `5fd5303a3e17`  |
| 670    | No file              | `5fd5303a3e17`  |
| 661    | No file              | `5fd5303a3e17`  |
| 656    | No file              | `5fd5303a3e17`  |
| 652    | No file              | `5fd5303a3e17`  |
| 643    | No file              | `5fd5303a3e17`  |
| 637    | No file              | `5fd5303a3e17`  |
| 630    | No file              | `5fd5303a3e17`  |
| 627    | No file              | `5fd5303a3e17`  |
| 621    | No file              | `5fd5303a3e17`  |
| 617    | No file              | `5fd5303a3e17`  |
| 615    | No file              | `5fd5303a3e17`  |
| 606    | No file              | `5fd5303a3e17`  |
| 599    | No file              | `5fd5303a3e17`  |
| 592    | No file              | `5fd5303a3e17`  |
| 586    | No file              | `5fd5303a3e17`  |
| 577    | No file              | `5fd5303a3e17`  |
| 569    | No file              | `5fd5303a3e17`  |
| 561    | No file              | `5fd5303a3e17`  |
| 554    | No file              | `5fd5303a3e17`  |
| 542    | No file              | `5fd5303a3e17`  |
| 532    | No file              | `5fd5303a3e17`  |
| 531    | No file              | `5fd5303a3e17`  |
| 526    | No file              | `5fd5303a3e17`  |
| 521    | No file              | `5fd5303a3e17`  |
| 517    | No file              | `5fd5303a3e17`  |
| 510    | No file              | `5fd5303a3e17`  |
| 508    | No file              | `5fd5303a3e17`  |
| 504    | No file              | `5fd5303a3e17`  |
| 497    | No file              | `5fd5303a3e17`  |
| 491    | No file              | `5fd5303a3e17`  |
| 485    | No file              | `5fd5303a3e17`  |
| 478    | No file              | `5fd5303a3e17`  |
| 472    | No file              | `5fd5303a3e17`  |
| 466    | No file              | `5fd5303a3e17`  |
| 457    | No file              | `5fd5303a3e17`  |
| 452    | No file              | `5fd5303a3e17`  |
| 449    | No file              | `5fd5303a3e17`  |
| 435    | No file              | `5fd5303a3e17`  |

<!-- versions:end -->

## Companion Files

| File                            | Required | Role                                                                          |
| ------------------------------- | -------- | ----------------------------------------------------------------------------- |
| `servantexperienceoffset.dbss`  | Required | Key to `(offset, size)` index of the records                                  |
| `languagedata_en.loc`           | Optional | Servant names (LOC type 6, `str_id1` = `character_id`)                        |

[servantexperiencemaxlevel.bss](../bss/servantexperiencemaxlevel_bss.md) holds each
servant's top level; the handler does not need it, since the records give the
same number.

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_id` to a u32 and split the index key into two
u32, `character_id` and `level`. `unknown_5e` is 8 bytes longer and 8 new bytes,
`unknown_layout_3_84`, follow `max_varied_speed`, so a record is 18 bytes longer
than in Layout 2. Both runs are 0 on every record of client 3561, and
[experience.bss](../bss/experience_bss.md) grew by the same 8 bytes on each side
of its `max_varied_speed`. The hex in an `unknown_<hex>` name is the offset in
Layout 2. `unknown_layout_3_84` has its offset in Layout 3.

### File Layout

| Offset  | Type                | Field   | Notes                                         |
| ------- | ------------------- | ------- | --------------------------------------------- |
| `+0x00` | u32                 | count   | 21,495 on client 3561; equals the index count |
| `+0x04` | Level Record[count] | records | Back to back, variable size                   |

The record sizes sum to the file size minus 4.

### Level Record (variable: 268 bytes + strings)

370 to 430 bytes on client 3561. The record size is 370 plus twice the
characters of the six dice strings. Offsets after `+0xBC` follow the strings.

| Offset              | Type            | Field        | Notes                                                                 |
| ------------------- | --------------- | ------------ | --------------------------------------------------------------------- |
| `+0x00`             | u32             | character_id | Servant character, as in `characterstatic.dbss`                       |
| `+0x04`             | i32             | level        | 0 to the servant's top level                                          |
| `+0x08`             | u64             | exp          | EXP from `level` to `level + 1` (Notes)                               |
| `+0x10`             | f32             | max_hp       | Max HP, shown as is; `1.0` at level 0                                 |
| `+0x14`             | u32             | max_mp       | Max stamina (`getMaxMp()`), shown as is; 0 on ships; `1` at level 0   |
| `+0x18`             | bytes[20]       | unknown_16   | Always 0                                                              |
| `+0x2C`             | f32             | unknown_2a   | `1.0` at level 0, else 0                                              |
| `+0x30`             | bytes[20]       | unknown_2e   | Always 0                                                              |
| `+0x44`             | u32             | max_critical_rate | Always `5`                                                       |
| `+0x48`             | u32             | max_drop_item_luck | Always `5`                                                      |
| `+0x4C`             | u32             | max_fishing_luck | Always `5`                                                        |
| `+0x50`             | u32             | max_collection_luck | Always `5`                                                     |
| `+0x54`             | i64             | max_weight   | Max weight, LT x 10,000; 0 at level 0                                 |
| `+0x5C`             | f32             | unknown_5a   | Always `1.0`                                                          |
| `+0x60`             | bytes[24]       | unknown_5e   | Always 0                                                              |
| `+0x78`             | u32[3]          | max_varied_speed | Always `10, 10, 10`: attack, movement and casting speed limits (Field Names) |
| `+0x84` | bytes[8] | unknown_layout_3_84 | Always 0 |
| `+0x8C`             | f32             | unknown_7a   | `1.0` at level 0, else 0                                              |
| `+0x90`             | bytes[12]       | unknown_7e   | Always 0                                                              |
| `+0x9C`             | u32[8]          | stats        | By `ServantStatType` (Enum Values), percent x 10,000                  |
| `+0xBC`             | Body String[3]  | unknown_aa   | Always `1D1` and 0; the parser keeps the strings as `unknown_aa` and the u32s as `unknown_aa_values` |
| `unknown_aa+0x00`   | bytes[48]       | unknown_e0   | Always 0                                                              |
| `unknown_aa+0x30`   | str16[6]        | growth_dice  | Level-up bonus dice: HP, stamina, acceleration, speed, cornering, brake (Notes) |
| `growth_dice+0x00`  | bytes[32]       | unknown_end  | Always 0                                                              |

### Body String (variable: 12 bytes + text)

| Offset            | Type  | Field           | Notes                     |
| ----------------- | ----- | --------------- | ------------------------- |
| `+0x00`           | str16 | unknown_00      | Always `1D1`              |
| `unknown_00+0x00` | u32   | unknown_tail_00 | Always 0                  |

### `servantexperienceoffset.dbss`

| Offset  | Type             | Field   | Notes                                |
| ------- | ---------------- | ------- | ------------------------------------ |
| `+0x00` | u32              | count   | Number of entries                    |
| `+0x04` | Index Row[count] | entries | `count` entries of 16 bytes          |

### Index Row (16 bytes)

| Offset  | Type | Field  | Notes                                                      |
| ------- | ---- | ------ | ---------------------------------------------------------- |
| `+0x00` | u32  | character_id | The record's `character_id` |
| `+0x04` | u32 | level | The record's `level` |
| `+0x08` | u32  | offset | Byte offset of the record in `servantexperience.dbss`      |
| `+0x0C` | u32  | size   | Record size in bytes                                       |

The index is not in file order: the first entry is level 0 of character
31017, whose record sits after its level 1 record.

## Layout 2

`character_id` is a u16, and the index holds it in one u32 key with the level:
`level << 16 | character_id`, the first 4 bytes of the record.

### Level Record (variable: 250 bytes + strings)

| Offset              | Type            | Field        | Notes                                                                 |
| ------------------- | --------------- | ------------ | --------------------------------------------------------------------- |
| `+0x00`             | u16             | character_id | |
| `+0x02`             | i32             | level | |
| `+0x06`             | u64             | exp | |
| `+0x0E`             | f32             | max_hp | |
| `+0x12`             | u32             | max_mp | |
| `+0x16`             | bytes[20]       | unknown_16 | |
| `+0x2A`             | f32             | unknown_2a | |
| `+0x2E`             | bytes[20]       | unknown_2e | |
| `+0x42`             | u32             | max_critical_rate | |
| `+0x46`             | u32             | max_drop_item_luck | |
| `+0x4A`             | u32             | max_fishing_luck | |
| `+0x4E`             | u32             | max_collection_luck | |
| `+0x52`             | i64             | max_weight | |
| `+0x5A`             | f32             | unknown_5a | |
| `+0x5E`             | bytes[16]       | unknown_5e | |
| `+0x6E`             | u32[3]          | max_varied_speed | |
| `+0x7A`             | f32             | unknown_7a | |
| `+0x7E`             | bytes[12]       | unknown_7e | |
| `+0x8A`             | u32[8]          | stats | |
| `+0xAA`             | Body String[3]  | unknown_aa | |
| `unknown_aa+0x00`   | bytes[48]       | unknown_e0 | |
| `unknown_aa+0x30`   | str16[6]        | growth_dice | |
| `growth_dice+0x00`  | bytes[32]       | unknown_end | |

### Index Row (12 bytes)

| Offset  | Type | Field  | Notes                                                      |
| ------- | ---- | ------ | ---------------------------------------------------------- |
| `+0x00` | u32  | key | |
| `+0x04` | u32  | offset | |
| `+0x08` | u32  | size | |

## Layout 1

On client 1784 a record holds the sheet's `StunGauge` as an i16 at `+0x16`
(Field Names), so every later field sits 2 bytes further on. `unknown_5e`
is 12 bytes longer and `unknown_7e` 4 bytes shorter, and a u32 follows
`unknown_e0`. A record is 14 bytes longer than in Layout 2. Fields that
Layout 2 also has keep its names, and the two Layout 1 fields are named by
their Layout 1 offset in a record whose Body Strings are `1D1`. File Layout,
Body String and the offset file are as in Layout 2.

### Level Record (variable: 264 bytes + strings)

| Offset              | Type            | Field             | Notes                                          |
| ------------------- | --------------- | ----------------- | ---------------------------------------------- |
| `+0x00`             | u16             | character_id      |                                                |
| `+0x02`             | i32             | level             |                                                |
| `+0x06`             | u64             | exp               |                                                |
| `+0x0E`             | f32             | max_hp            |                                                |
| `+0x12`             | u32             | max_mp            |                                                |
| `+0x16`             | i16             | unknown_old_16    | `100` on every record on client 1784; the sheet's `StunGauge` |
| `+0x18`             | bytes[20]       | unknown_16        | Always 0                                       |
| `+0x2C`             | f32             | unknown_2a        | `1.0` at level 0, else 0                       |
| `+0x30`             | bytes[20]       | unknown_2e        | Always 0                                       |
| `+0x44`             | u32             | max_critical_rate | Always `5`                                     |
| `+0x48`             | u32             | max_drop_item_luck | Always `5`                                    |
| `+0x4C`             | u32             | max_fishing_luck  | Always `5`                                     |
| `+0x50`             | u32             | max_collection_luck | Always `5`                                   |
| `+0x54`             | i64             | max_weight        |                                                |
| `+0x5C`             | f32             | unknown_5a        | Always `1.0`                                   |
| `+0x60`             | bytes[28]       | unknown_5e        | Always 0                                       |
| `+0x7C`             | u32[3]          | max_varied_speed  | Always `10, 10, 10`                            |
| `+0x88`             | f32             | unknown_7a        | `1.0` at level 0, else 0                       |
| `+0x8C`             | bytes[8]        | unknown_7e        | Always 0                                       |
| `+0x94`             | u32[8]          | stats             |                                                |
| `+0xB4`             | Body String[3]  | unknown_aa        | Always `1D1` and 0                             |
| `unknown_aa+0x00`   | bytes[48]       | unknown_e0        | Always 0                                       |
| `unknown_aa+0x30`   | u32             | unknown_old_11a   | `1000000` on every record on client 1784       |
| `unknown_aa+0x34`   | str16[6]        | growth_dice       | `1D1` x 6 on client 1784, empty on 272 records |
| `growth_dice+0x00`  | bytes[32]       | unknown_end       | Always 0                                       |

On the 9,485 records client 1784 shares with client 3473 the fields from
`max_critical_rate` to `max_weight`, `max_varied_speed` and `stats` hold
the same values in both on all but 13 records. Client 1784 has 10,495
records for 332 servants.

## Enum Values

`stats` follows `CppEnums.ServantStatType`, the order
[sailstatdata.bss](../bss/masterystatdata_bss.md) uses for its eight values. Offsets count from the start of `stats`:

| Index | Offset  | Name                  | Values on client 3464                  |
| ----- | ------- | --------------------- | -------------------------------------- |
| 0     | `+0x00` | `Type_Acceleration`   | 200,000 to 2,000,000                   |
| 1     | `+0x04` | `Type_MaxMoveSpeed`   | 200,000 to 2,000,000                   |
| 2     | `+0x08` | `Type_CorneringSpeed` | 200,000 to 2,000,000                   |
| 3     | `+0x0C` | `Type_BrakeSpeed`     | 200,000 to 2,000,000                   |
| 4     | `+0x10` | `Type_CannonCoolTime` | Always 0                               |
| 5     | `+0x14` | `Type_CannonAccuracy` | Always 0                               |
| 6     | `+0x18` | `Type_MaxLength`      | Always 0                               |
| 7     | `+0x1C` | `Type_MaxAngle`       | Always 0                               |

## Notes

- A servant's base HP and stamina in game are its level row plus the
  `max_hp` and `max_mp` of its own character record in
  [characterstatic.dbss](characterstatic_dbss.md): 500.0 and 1 on 309 of
  the horses in `servant.bss` (client 3474). Checked in game on client 3474
  (2026-10-20) in Horse Growth Info, each horse picked out by its Base
  Coat breed ([bdoservanttitless.bss](../bss/bdoservanttitless_bss.md)):

  | Horse | Level 1 row HP, stamina | Shown HP, stamina |
  | ----- | ----------------------- | ----------------- |
  | 9953 and 9915 (tier 6) | 1,630, 3,400 | 2,130, 3,401 |
  | 9890 (tier 8) | 1,792, 3,408 | 2,292, 3,409 |
  | 31619 (Mythical Arduanatt) | 2,140, 3,540 | 2,640, 3,541 |
  | 9909, 31529 or 31624 (tier 6 Breed 1) | 1,594, 3,240 | 2,094, 3,241 |

  The movement stats match the row without an offset, and the shown base
  does not change with mount level, Training level, Mount Brand or the
  Horse Gear Set. The maximums carry the same +500 and +1.
- The stable window (`panel_dialog_servantinfo_all_1.luac`, decompiled with
  unluac) shows the four speed stats as
  `servantInfo:getStat(CppEnums.ServantStatType.Type_*) / 10000` with one
  decimal and `%`, so `1375000` reads 137.5%. On every horse the first two
  values are equal and so are the last two; only eleven ships differ
  (Epheria Galleon, Improved Galley, Panokseon, the four Epheria Carracks and
  four rowboats). The bexcel `Servant_Table` settles the acceleration and
  speed order: on the 8 ships where its `AccelerationRate` and
  `MaxMoveSpeedRate` differ, `stats[0]` holds the first and `stats[1]` the second
  (see Field Names).
- On client 3464, 401 of the 418 servants keep the same `stats` on every
  level from 1, and `max_hp`, `max_mp` and `max_weight` grow from level 1 to
  level 30 (312 servants grow all three, 4 keep `max_mp`). On 159 of the 161
  servants with levels 0 to 100, levels 31 to 100 repeat the level 30 values
  of the three.
- I checked the HP, stamina, weight and dice readings on a level 30 Mythical
  Arduanatt (every Arduanatt and Mythical Arduanatt row holds the same values
  and `1D13` x 6, client 3464). The Detailed Stats window shows inherent
  weight 180 LT and current and max 209 LT, the level 1 and level 30
  `max_weight`. The last level-up added HP 1,145, stamina 547 and weight
  1 LT; the table steps from level 29 to 30 are 1,140, 540 and 1 LT, so HP
  and stamina got a roll of 5 and 7 on top and weight none. Speed, Accel.,
  Turn and Brake grew 1.0%, 1.3%, 1.0% and 1.2%, rolls of 10, 13, 10 and 12
  in 0.1% steps, while `stats` stays the same. The max column is the table
  plus 13 on each of the 29 level-ups: HP 36,077 is 35,200 + 500 + 377 and
  stamina 19,578 is 19,200 + 1 + 377, where 500 and 1 are this horse's
  inherent HP 2,640 and stamina 3,541 above the level 1 row; speed and accel
  175.2% and turn and brake 160.2% are 137.5% and 122.5% + 37.7%.
- The Growth Calculator (`panel_dialog_servantsimulator_2.luac`) gives the
  same horse at levels 1, 5 and 10 an HP increase of 1,141 to 1,153 and a
  stamina increase of 541 to 553, 13 values at 7.6923% (1/13) each: the table
  step (1,140 and 540 on every Arduanatt level from 1 to 30) plus a uniform
  `1D13`. The four movement stats show 0.4% to 1.3% in ten steps of 10% with
  Training Artisan 7 selected. The top is the `1D13` maximum; the floor is a
  Training level bonus, since the Lua reads each movement minimum twice
  through `getVariedStat_MinMax(type, isMin, level + 1, applyBonus,
  lifeLevel)`, with and without the bonus, and the HP and stamina minimums
  stay at step + 1. The bonus is `add_servant_stat_rate` of
  [traininglevelskillstat.bss](../bss/traininglevelskillstat_bss.md) (Notes
  below).
- The movement floor rises with Training level and every value from the
  floor to the die maximum stays equally likely. The floor die value is
  `1 + round(die max x add_servant_stat_rate / 1,000,000)`. I checked it in
  the calculator on a `1D13` Mythical Arduanatt and a `1D10` tier 6 horse
  (`add_servant_stat_rate` from client 3464):

  | Horse         | Training  | Rate    | Die max x rate | Range shown           |
  | ------------- | --------- | ------- | -------------- | --------------------- |
  | `1D13`        | Artisan 2 | 192,000 | 2.496          | 0.3 to 1.3, 9.0909%   |
  | `1D13`        | Artisan 7 | 214,000 | 2.782          | 0.4 to 1.3, 10%       |
  | `1D13`        | Master 10 | 273,500 | 3.556          | 0.5 to 1.3, 11.1111%  |
  | `1D10`        | Artisan 7 | 214,000 | 2.14           | 0.3 to 1.0, 12.5%     |
  | `1D10`        | Master 10 | 273,500 | 2.735          | 0.4 to 1.0, 14.2857%  |

  Artisan 2 on the `1D13` horse sits just under a rounding boundary, which
  rules out rounding up; the `1D10` horse rules out a fixed 13.
- The tier 6 horse matches the tier 6 rows with 121% in all four movement
  stats (for example character 9815): HP steps of 630 and stamina steps of
  400, so the calculator's 631 to 640 and 401 to 410 are step + `1D10`.
- `growth_dice` slot 1 is stamina: Giorga Viento (9894) has `1D1-1` (0)
  there and a `max_mp` of 999 on every level. `1D1-1` x 6 is also the level 0
  value, and 93 level 0 rows hold six empty strings.
- The EXP bar is `getExp_s64() / getNeedExp_s64()`, so the EXP restarts on
  every level, as in [nodeexperience](../bss/nodeexperience_bss.md); `exp` reads as
  that need. It never falls with level on the 416 servants with all levels.
  Level 0 holds 100 or 1 and is a placeholder like `experience.bss` level 0.
- Level counts on client 3464: 161 servants with levels 0 to 100, 132 with
  0 to 30, 95 with 0 to 1, 20 with 0 to 15, 3 with 0 to 10, 2 with 0 to 20
  and 5 with level 0 only. Traveler's Horse (31560) and Doom's Shadow (31577)
  have only levels 0 and 30.
- The six dice are equal on most rows (`1D10` x 6 on 4,943 rows on client
  3464, Doom `1D13` x 6). Beginner's Brown Horse (9001) has
  `1D5, 1D5, 1D3, 1D3, 1D3, 1D3` and Giorga Viento (9894)
  `1D5, 1D1-1, 1D1, 1D1, 1D1, 1D1`. On 331 of the 413 servants with levels
  from 1 every level holds one dice set.
- The parser is `_dbss/servantexperience/parser.py`. It lists the layouts
  with their client ranges and reads the file with the first one, in client
  order, whose records all end at their index size. Layout 1 records add
  `unknown_old_16` and `unknown_old_11a`. The handler splits
  `stats` into `acceleration`, `speed`, `turn`, `brake` and the four
  `cannon_stats`, keeps the three `1D1` strings as `unknown_aa` and their
  u32s as `unknown_aa_values`, and the offset table gives each entry's
  `character_id` and `level`.
- In Layout 2, record `+0x0A` is the start of the `experience.bss` stat body: `+0x0E` is
  body `+0x04`, `+0x42` body `+0x38`, `+0x6E` body `+0x64` and `+0xAA` body
  `+0xA0`. The `5` at `+0x42` has no counterpart in `experience.bss`, whose
  body `+0x38` is 0. `max_hp`, `max_mp` and `max_weight` are body `+0x04`,
  `+0x08` and `+0x48`; `characterstatic.dbss` sets body `+0x48` to values
  such as `100000` and `10000000`.
- The three `1D1` strings of `unknown_aa` sit where the `experience.bss` body has
  three always-0 u32 pairs, and string index 0 of that file is `1D1`.

## Field Names

The names follow the `Servant_Table` sheet of a private server's `DataSheets.bexcel` on client 1784 (9,893 (character, level) rows shared with client 3473) and the `Servant_Table` of a second private server on client 519 (7,241 rows), matched value by value at every offset of the fixed part:

| Column | Field | Equal (client 1784) | Equal (client 519) |
| ------ | ----- | -------------- | -------------- |
| `RequireEXP` | `exp` | 9,887 | 7,235 |
| `HP` | `max_hp` | 9,549 | 6,914 |
| `MP` | `max_mp` | 9,181 | |
| `possessableWeight` | `max_weight` (i64) | 9,879 | 7,225 |
| `AccelerationRate` | `stats[0]` | 9,891 | 7,148 |
| `MaxMoveSpeedRate` | `stats[1]` | 9,891 | 7,148 |
| `CorneringSpeedRate`, `BrakeSpeedRate` | `stats[2]`, `stats[3]` | 9,891 | 7,148 |

`AccelerationRate` equals `stats[1]` on 8 fewer rows than `stats[0]`, and `MaxMoveSpeedRate` the other way round: the 8 ships 9032, 9049, 9050 and 9075 (the four rowboats) and 31054 to 31057 (the four Epheria Carracks) have a lower acceleration than speed in both. `CorneringSpeedRate` and `BrakeSpeedRate` are equal on every row and keep the enum order.

The constants are placed by value: the sheet's only columns that hold `5` on every row are `MaxCriticalRate`, `MaxDropItemLuck`, `MaxFishingLuck` and `MaxCollectionLuck`, the four u32 from `+0x42` on in Layout 2, and its only `10` columns are `MaxAttackSpeed`, `MaxMoveSpeed` and `MaxCastingSpeed`, the three of `max_varied_speed`. The 2016 client (build of 2016-01-11) ships with debug symbols; its `gc::CharacterStatStaticStatus` holds `_maxCriticalHitPoint`, `_maxDropItemPoint`, `_maxFishingPoint` and `_maxCollectionPoint` in that order, which splits the four `5`s, and `_maxVariedSpeedPoint` as one array of three. Which index of `max_varied_speed` is attack, movement or casting is not settled by the data; the [experience.bss](../bss/experience_bss.md#the-max_varied_speed-order) Open Questions hold the character window Lua lead.

`growth_dice` follows the sheet columns `VariedMaxHP`, `VariedMaxMP`, `VariedAccelerationRate`, `VariedMaxMoveSpeedRate`, `VariedCorneringSpeedRate` and `VariedBrakeSpeedRate`, and the 2016 `_variedMaxHp`, `_variedMaxMp` and `_variedStat[4]`, which the 2016 `LoadServantExperienceStaticInformation` reads from those columns in that order. The bexcel holds `0` in all six columns and the private server's own file `1D1`, so only the order ties the four movement slots to their stats; client 3473 rolls the same die in all four on every servant.

The private server's own `servantexperience.dbss` (client 1784, 10,869 records) stores the sheet's `StunGauge` (`100`) as an i16 at `+0x16`, after `max_mp` as in the 2016 `_stunGauge`. The fields from there to `unknown_5a` sit 2 bytes further on; the longer `unknown_5e` and shorter `unknown_7e` (Layout 1) put `max_varied_speed` to `unknown_7e` 0xE bytes and `stats` and `unknown_aa` 0xA bytes further on. Client 3473 has no such field: `+0x16` starts the zero bytes before `unknown_2a`.

`level` is an i32, the 2016 `_level`; its high half (`+0x04` in Layout 2, earlier `unknown_04`) is 0 on every record.

## Open Questions

### The Constant Fields

`unknown_2a`, `unknown_5a` and `unknown_7a` are `experience.bss` constant fields with no sheet match. `unknown_5a` (`1.0` on every record) sits where the 2016 member order has `_productionHit`, but the `ProductionHit` columns of both private servers hold `0` on every row, and client 1784 stores `1.0` there too, so the value does not come from that column. `unknown_2a` and `unknown_7a` are `1.0` on level 0 and `0` otherwise; no sheet column has that pattern.
