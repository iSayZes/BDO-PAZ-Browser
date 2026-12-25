# `itemmaingroup.bss` Format

## Purpose

Item main groups: each group lists one or more [`itemsubgroup.dbss`](../dbss/itemsubgroup_dbss.md) subgroups, each with an optional condition script. [`characterfunction.dbss`](../dbss/characterfunction_dbss.md) points its shop, sell, guild shop and trade fields here, so a group is the item list an NPC window shows. The plain PABR file holds the groups, then a string table of the condition scripts.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                | Bytes   | Records                    | Row bytes |
| ------ | -------------- | ------------------- | ------- | -------------------------- | --------- |
| 3      | 3537 and later | `itemmaingroup.bss` | 733,215 | 19,317 Entry, 16,912 Group | 12        |
| 2      | 2726 to 3483   | `itemmaingroup.bss` | 684,909 | 19,069 Entry, 16,664 Group | 10        |
| 1      | 805 to 2717    | `itemmaingroup.bss` | 537,650 | 15,679 Entry, 13,671 Group | 10        |

| Layout | File                | Known             | Unknown           |
| ------ | ------------------- | ----------------- | ----------------- |
| 3      | `itemmaingroup.bss` | 385,355 B (52.6%) | 347,860 B (47.4%) |
| 2      | `itemmaingroup.bss` | 342,009 B (49.9%) | 342,900 B (50.1%) |
| 1      | `itemmaingroup.bss` | 256,198 B (47.7%) | 281,452 B (52.3%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `b0f991b3dbec`  |
| 3537   | Layout 3             | `b0f991b3dbec`  |
| 3483   | Layout 2             | `b0f991b3dbec`  |
| 3482   | Layout 2             | `b0f991b3dbec`  |
| 3474   | Layout 2             | `b0f991b3dbec`  |
| 3473   | Layout 2             | `b0f991b3dbec`  |
| 3464   | Layout 2             | `b0f991b3dbec`  |
| 3458   | Layout 2             | `b0f991b3dbec`  |
| 3454   | Layout 2             | `b0f991b3dbec`  |
| 3444   | Layout 2             | `b0f991b3dbec`  |
| 3435   | Layout 2             | `b0f991b3dbec`  |
| 3426   | Layout 2             | `b0f991b3dbec`  |
| 3418   | Layout 2             | `b0f991b3dbec`  |
| 3412   | Layout 2             | `b0f991b3dbec`  |
| 3402   | Layout 2             | `b0f991b3dbec`  |
| 3396   | Layout 2             | `b0f991b3dbec`  |
| 3387   | Layout 2             | `b0f991b3dbec`  |
| 3381   | Layout 2             | `b0f991b3dbec`  |
| 3373   | Layout 2             | `b0f991b3dbec`  |
| 3364   | Layout 2             | `b0f991b3dbec`  |
| 3356   | Layout 2             | `b0f991b3dbec`  |
| 3349   | Layout 2             | `b0f991b3dbec`  |
| 3342   | Layout 2             | `b0f991b3dbec`  |
| 3335   | Layout 2             | `b0f991b3dbec`  |
| 3326   | Layout 2             | `b0f991b3dbec`  |
| 3321   | Layout 2             | `b0f991b3dbec`  |
| 3314   | Layout 2             | `b0f991b3dbec`  |
| 3303   | Layout 2             | `b0f991b3dbec`  |
| 3302   | Layout 2             | `b0f991b3dbec`  |
| 3293   | Layout 2             | `b0f991b3dbec`  |
| 3283   | Layout 2             | `b0f991b3dbec`  |
| 3275   | Layout 2             | `b0f991b3dbec`  |
| 3267   | Layout 2             | `b0f991b3dbec`  |
| 3258   | Layout 2             | `b0f991b3dbec`  |
| 3251   | Layout 2             | `b0f991b3dbec`  |
| 3242   | Layout 2             | `b0f991b3dbec`  |
| 3235   | Layout 2             | `b0f991b3dbec`  |
| 3229   | Layout 2             | `b0f991b3dbec`  |
| 3212   | Layout 2             | `b0f991b3dbec`  |
| 3203   | Layout 2             | `b0f991b3dbec`  |
| 3193   | Layout 2             | `b0f991b3dbec`  |
| 3186   | Layout 2             | `b0f991b3dbec`  |
| 3177   | Layout 2             | `b0f991b3dbec`  |
| 3169   | Layout 2             | `b0f991b3dbec`  |
| 3158   | Layout 2             | `b0f991b3dbec`  |
| 3151   | Layout 2             | `b0f991b3dbec`  |
| 3144   | Layout 2             | `b0f991b3dbec`  |
| 3133   | Layout 2             | `b0f991b3dbec`  |
| 3125   | Layout 2             | `b0f991b3dbec`  |
| 3118   | Layout 2             | `b0f991b3dbec`  |
| 3111   | Layout 2             | `b0f991b3dbec`  |
| 3103   | Layout 2             | `b0f991b3dbec`  |
| 3095   | Layout 2             | `b0f991b3dbec`  |
| 3086   | Layout 2             | `b0f991b3dbec`  |
| 3072   | Layout 2             | `b0f991b3dbec`  |
| 3062   | Layout 2             | `b0f991b3dbec`  |
| 3052   | Layout 2             | `b0f991b3dbec`  |
| 3045   | Layout 2             | `b0f991b3dbec`  |
| 3037   | Layout 2             | `b0f991b3dbec`  |
| 3030   | Layout 2             | `b0f991b3dbec`  |
| 3021   | Layout 2             | `b0f991b3dbec`  |
| 3012   | Layout 2             | `b0f991b3dbec`  |
| 3002   | Layout 2             | `b0f991b3dbec`  |
| 2995   | Layout 2             | `b0f991b3dbec`  |
| 2987   | Layout 2             | `b0f991b3dbec`  |
| 2978   | Layout 2             | `b0f991b3dbec`  |
| 2970   | Layout 2             | `b0f991b3dbec`  |
| 2959   | Layout 2             | `b0f991b3dbec`  |
| 2951   | Layout 2             | `b0f991b3dbec`  |
| 2942   | Layout 2             | `b0f991b3dbec`  |
| 2935   | Layout 2             | `b0f991b3dbec`  |
| 2932   | Layout 2             | `b0f991b3dbec`  |
| 2923   | Layout 2             | `b0f991b3dbec`  |
| 2919   | Layout 2             | `b0f991b3dbec`  |
| 2907   | Layout 2             | `b0f991b3dbec`  |
| 2900   | Layout 2             | `b0f991b3dbec`  |
| 2891   | Layout 2             | `b0f991b3dbec`  |
| 2882   | Layout 2             | `b0f991b3dbec`  |
| 2872   | Layout 2             | `b0f991b3dbec`  |
| 2863   | Layout 2             | `b0f991b3dbec`  |
| 2855   | Layout 2             | `b0f991b3dbec`  |
| 2849   | Layout 2             | `b0f991b3dbec`  |
| 2844   | Layout 2             | `b0f991b3dbec`  |
| 2834   | Layout 2             | `b0f991b3dbec`  |
| 2825   | Layout 2             | `b0f991b3dbec`  |
| 2819   | Layout 2             | `b0f991b3dbec`  |
| 2811   | Layout 2             | `b0f991b3dbec`  |
| 2803   | Layout 2             | `b0f991b3dbec`  |
| 2794   | Layout 2             | `b0f991b3dbec`  |
| 2783   | Layout 2             | `b0f991b3dbec`  |
| 2774   | Layout 2             | `b0f991b3dbec`  |
| 2765   | Layout 2             | `b0f991b3dbec`  |
| 2756   | Layout 2             | `b0f991b3dbec`  |
| 2750   | Layout 2             | `b0f991b3dbec`  |
| 2743   | Layout 2             | `b0f991b3dbec`  |
| 2736   | Layout 2             | `b0f991b3dbec`  |
| 2726   | Layout 2             | `b0f991b3dbec`  |
| 2717   | Layout 1             | `b0f991b3dbec`  |
| 2709   | Layout 1             | `b0f991b3dbec`  |
| 2703   | Layout 1             | `b0f991b3dbec`  |
| 2695   | Layout 1             | `b0f991b3dbec`  |
| 2684   | Layout 1             | `b0f991b3dbec`  |
| 2672   | Layout 1             | `b0f991b3dbec`  |
| 2665   | Layout 1             | `b0f991b3dbec`  |
| 2657   | Layout 1             | `b0f991b3dbec`  |
| 2649   | Layout 1             | `b0f991b3dbec`  |
| 2644   | Layout 1             | `b0f991b3dbec`  |
| 2637   | Layout 1             | `b0f991b3dbec`  |
| 2629   | Layout 1             | `b0f991b3dbec`  |
| 2619   | Layout 1             | `b0f991b3dbec`  |
| 2612   | Layout 1             | `b0f991b3dbec`  |
| 2606   | Layout 1             | `b0f991b3dbec`  |
| 2602   | Layout 1             | `b0f991b3dbec`  |
| 2601   | Layout 1             | `b0f991b3dbec`  |
| 2592   | Layout 1             | `b0f991b3dbec`  |
| 2583   | Layout 1             | `b0f991b3dbec`  |
| 2575   | Layout 1             | `b0f991b3dbec`  |
| 2567   | Layout 1             | `b0f991b3dbec`  |
| 2560   | Layout 1             | `b0f991b3dbec`  |
| 2553   | Layout 1             | `b0f991b3dbec`  |
| 2545   | Layout 1             | `b0f991b3dbec`  |
| 2538   | Layout 1             | `b0f991b3dbec`  |
| 2529   | Layout 1             | `b0f991b3dbec`  |
| 2519   | Layout 1             | `b0f991b3dbec`  |
| 2513   | Layout 1             | `b0f991b3dbec`  |
| 2510   | Layout 1             | `b0f991b3dbec`  |
| 2507   | Layout 1             | `b0f991b3dbec`  |
| 2503   | Layout 1             | `b0f991b3dbec`  |
| 2498   | Layout 1             | `b0f991b3dbec`  |
| 2492   | Layout 1             | `b0f991b3dbec`  |
| 2487   | Layout 1             | `b0f991b3dbec`  |
| 2480   | Layout 1             | `b0f991b3dbec`  |
| 2474   | Layout 1             | `b0f991b3dbec`  |
| 2468   | Layout 1             | `b0f991b3dbec`  |
| 2460   | Layout 1             | `b0f991b3dbec`  |
| 2453   | Layout 1             | `b0f991b3dbec`  |
| 2444   | Layout 1             | `b0f991b3dbec`  |
| 2438   | Layout 1             | `b0f991b3dbec`  |
| 2434   | Layout 1             | `b0f991b3dbec`  |
| 2429   | Layout 1             | `b0f991b3dbec`  |
| 2421   | Layout 1             | `b0f991b3dbec`  |
| 2414   | Layout 1             | `b0f991b3dbec`  |
| 2407   | Layout 1             | `b0f991b3dbec`  |
| 2401   | Layout 1             | `b0f991b3dbec`  |
| 2397   | Layout 1             | `b0f991b3dbec`  |
| 2393   | Layout 1             | `b0f991b3dbec`  |
| 2384   | Layout 1             | `b0f991b3dbec`  |
| 2378   | Layout 1             | `b0f991b3dbec`  |
| 2372   | Layout 1             | `b0f991b3dbec`  |
| 2358   | Layout 1             | `b0f991b3dbec`  |
| 2352   | Layout 1             | `b0f991b3dbec`  |
| 2347   | Layout 1             | `b0f991b3dbec`  |
| 2343   | Layout 1             | `b0f991b3dbec`  |
| 2335   | Layout 1             | `b0f991b3dbec`  |
| 2327   | Layout 1             | `b0f991b3dbec`  |
| 2324   | Layout 1             | `b0f991b3dbec`  |
| 2319   | Layout 1             | `b0f991b3dbec`  |
| 2313   | Layout 1             | `b0f991b3dbec`  |
| 2308   | Layout 1             | `b0f991b3dbec`  |
| 2302   | Layout 1             | `b0f991b3dbec`  |
| 2295   | Layout 1             | `b0f991b3dbec`  |
| 2290   | Layout 1             | `b0f991b3dbec`  |
| 2284   | Layout 1             | `b0f991b3dbec`  |
| 2276   | Layout 1             | `b0f991b3dbec`  |
| 2269   | Layout 1             | `b0f991b3dbec`  |
| 2259   | Layout 1             | `b0f991b3dbec`  |
| 2250   | Layout 1             | `b0f991b3dbec`  |
| 2243   | Layout 1             | `b0f991b3dbec`  |
| 2235   | Layout 1             | `b0f991b3dbec`  |
| 2229   | Layout 1             | `b0f991b3dbec`  |
| 2224   | Layout 1             | `b0f991b3dbec`  |
| 2218   | Layout 1             | `b0f991b3dbec`  |
| 2215   | Layout 1             | `b0f991b3dbec`  |
| 2207   | Layout 1             | `b0f991b3dbec`  |
| 2203   | Layout 1             | `b0f991b3dbec`  |
| 2196   | Layout 1             | `b0f991b3dbec`  |
| 2192   | Layout 1             | `b0f991b3dbec`  |
| 2189   | Layout 1             | `b0f991b3dbec`  |
| 2183   | Layout 1             | `b0f991b3dbec`  |
| 2179   | Layout 1             | `b0f991b3dbec`  |
| 2171   | Layout 1             | `b0f991b3dbec`  |
| 2163   | Layout 1             | `b0f991b3dbec`  |
| 2156   | Layout 1             | `b0f991b3dbec`  |
| 2151   | Layout 1             | `b0f991b3dbec`  |
| 2147   | Layout 1             | `b0f991b3dbec`  |
| 2142   | Layout 1             | `b0f991b3dbec`  |
| 2138   | Layout 1             | `b0f991b3dbec`  |
| 2134   | Layout 1             | `b0f991b3dbec`  |
| 2130   | Layout 1             | `b0f991b3dbec`  |
| 2122   | Layout 1             | `b0f991b3dbec`  |
| 2107   | Layout 1             | `b0f991b3dbec`  |
| 2098   | Layout 1             | `b0f991b3dbec`  |
| 2089   | Layout 1             | `b0f991b3dbec`  |
| 2081   | Layout 1             | `b0f991b3dbec`  |
| 2073   | Layout 1             | `b0f991b3dbec`  |
| 2067   | Layout 1             | `b0f991b3dbec`  |
| 2063   | Layout 1             | `b0f991b3dbec`  |
| 2059   | Layout 1             | `b0f991b3dbec`  |
| 2052   | Layout 1             | `b0f991b3dbec`  |
| 2044   | Layout 1             | `b0f991b3dbec`  |
| 2039   | Layout 1             | `b0f991b3dbec`  |
| 2032   | Layout 1             | `b0f991b3dbec`  |
| 2025   | Layout 1             | `b0f991b3dbec`  |
| 2011   | Layout 1             | `b0f991b3dbec`  |
| 2005   | Layout 1             | `b0f991b3dbec`  |
| 2000   | Layout 1             | `b0f991b3dbec`  |
| 1996   | Layout 1             | `b0f991b3dbec`  |
| 1991   | Layout 1             | `b0f991b3dbec`  |
| 1985   | Layout 1             | `b0f991b3dbec`  |
| 1980   | Layout 1             | `b0f991b3dbec`  |
| 1969   | Layout 1             | `b0f991b3dbec`  |
| 1964   | Layout 1             | `b0f991b3dbec`  |
| 1958   | Layout 1             | `b0f991b3dbec`  |
| 1950   | Layout 1             | `b0f991b3dbec`  |
| 1945   | Layout 1             | `b0f991b3dbec`  |
| 1937   | Layout 1             | `b0f991b3dbec`  |
| 1933   | Layout 1             | `b0f991b3dbec`  |
| 1927   | Layout 1             | `b0f991b3dbec`  |
| 1921   | Layout 1             | `b0f991b3dbec`  |
| 1914   | Layout 1             | `b0f991b3dbec`  |
| 1908   | Layout 1             | `b0f991b3dbec`  |
| 1897   | Layout 1             | `b0f991b3dbec`  |
| 1892   | Layout 1             | `b0f991b3dbec`  |
| 1886   | Layout 1             | `b0f991b3dbec`  |
| 1881   | Layout 1             | `b0f991b3dbec`  |
| 1871   | Layout 1             | `b0f991b3dbec`  |
| 1866   | Layout 1             | `b0f991b3dbec`  |
| 1862   | Layout 1             | `b0f991b3dbec`  |
| 1854   | Layout 1             | `b0f991b3dbec`  |
| 1846   | Layout 1             | `b0f991b3dbec`  |
| 1838   | Layout 1             | `b0f991b3dbec`  |
| 1832   | Layout 1             | `b0f991b3dbec`  |
| 1826   | Layout 1             | `b0f991b3dbec`  |
| 1822   | Layout 1             | `b0f991b3dbec`  |
| 1818   | Layout 1             | `b0f991b3dbec`  |
| 1804   | Layout 1             | `b0f991b3dbec`  |
| 1794   | Layout 1             | `b0f991b3dbec`  |
| 1790   | Layout 1             | `b0f991b3dbec`  |
| 1784   | Layout 1             | `b0f991b3dbec`  |
| 1774   | Layout 1             | `b0f991b3dbec`  |
| 1771   | Layout 1             | `b0f991b3dbec`  |
| 1762   | Layout 1             | `b0f991b3dbec`  |
| 1759   | Layout 1             | `b0f991b3dbec`  |
| 1754   | Layout 1             | `b0f991b3dbec`  |
| 1749   | Layout 1             | `b0f991b3dbec`  |
| 1743   | Layout 1             | `b0f991b3dbec`  |
| 1737   | Layout 1             | `b0f991b3dbec`  |
| 1731   | Layout 1             | `b0f991b3dbec`  |
| 1725   | Layout 1             | `b0f991b3dbec`  |
| 1717   | Layout 1             | `b0f991b3dbec`  |
| 1710   | Layout 1             | `b0f991b3dbec`  |
| 1704   | Layout 1             | `b0f991b3dbec`  |
| 1698   | Layout 1             | `b0f991b3dbec`  |
| 1690   | Layout 1             | `b0f991b3dbec`  |
| 1685   | Layout 1             | `b0f991b3dbec`  |
| 1680   | Layout 1             | `b0f991b3dbec`  |
| 1674   | Layout 1             | `b0f991b3dbec`  |
| 1668   | Layout 1             | `b0f991b3dbec`  |
| 1659   | Layout 1             | `b0f991b3dbec`  |
| 1649   | Layout 1             | `b0f991b3dbec`  |
| 1642   | Layout 1             | `b0f991b3dbec`  |
| 1636   | Layout 1             | `b0f991b3dbec`  |
| 1628   | Layout 1             | `b0f991b3dbec`  |
| 1622   | Layout 1             | `b0f991b3dbec`  |
| 1614   | Layout 1             | `b0f991b3dbec`  |
| 1608   | Layout 1             | `b0f991b3dbec`  |
| 1602   | Layout 1             | `b0f991b3dbec`  |
| 1598   | Layout 1             | `b0f991b3dbec`  |
| 1594   | Layout 1             | `b0f991b3dbec`  |
| 1590   | Layout 1             | `b0f991b3dbec`  |
| 1587   | Layout 1             | `b0f991b3dbec`  |
| 1584   | Layout 1             | `b0f991b3dbec`  |
| 1579   | Layout 1             | `b0f991b3dbec`  |
| 1572   | Layout 1             | `b0f991b3dbec`  |
| 1565   | Layout 1             | `b0f991b3dbec`  |
| 1559   | Layout 1             | `b0f991b3dbec`  |
| 1554   | Layout 1             | `b0f991b3dbec`  |
| 1547   | Layout 1             | `b0f991b3dbec`  |
| 1537   | Layout 1             | `b0f991b3dbec`  |
| 1529   | Layout 1             | `b0f991b3dbec`  |
| 1524   | Layout 1             | `b0f991b3dbec`  |
| 1519   | Layout 1             | `b0f991b3dbec`  |
| 1509   | Layout 1             | `b0f991b3dbec`  |
| 1506   | Layout 1             | `b0f991b3dbec`  |
| 1504   | Layout 1             | `b0f991b3dbec`  |
| 1500   | Layout 1             | `b0f991b3dbec`  |
| 1493   | Layout 1             | `b0f991b3dbec`  |
| 1489   | Layout 1             | `b0f991b3dbec`  |
| 1485   | Layout 1             | `b0f991b3dbec`  |
| 1481   | Layout 1             | `b0f991b3dbec`  |
| 1474   | Layout 1             | `b0f991b3dbec`  |
| 1466   | Layout 1             | `b0f991b3dbec`  |
| 1462   | Layout 1             | `b0f991b3dbec`  |
| 1459   | Layout 1             | `b0f991b3dbec`  |
| 1453   | Layout 1             | `b0f991b3dbec`  |
| 1450   | Layout 1             | `b0f991b3dbec`  |
| 1445   | Layout 1             | `b0f991b3dbec`  |
| 1439   | Layout 1             | `b0f991b3dbec`  |
| 1433   | Layout 1             | `b0f991b3dbec`  |
| 1430   | Layout 1             | `b0f991b3dbec`  |
| 1426   | Layout 1             | `b0f991b3dbec`  |
| 1421   | Layout 1             | `b0f991b3dbec`  |
| 1417   | Layout 1             | `b0f991b3dbec`  |
| 1416   | Layout 1             | `b0f991b3dbec`  |
| 1409   | Layout 1             | `b0f991b3dbec`  |
| 1405   | Layout 1             | `b0f991b3dbec`  |
| 1401   | Layout 1             | `b0f991b3dbec`  |
| 1396   | Layout 1             | `b0f991b3dbec`  |
| 1391   | Layout 1             | `b0f991b3dbec`  |
| 1390   | Layout 1             | `b0f991b3dbec`  |
| 1386   | Layout 1             | `b0f991b3dbec`  |
| 1381   | Layout 1             | `b0f991b3dbec`  |
| 1379   | Layout 1             | `b0f991b3dbec`  |
| 1372   | Layout 1             | `b0f991b3dbec`  |
| 1366   | Layout 1             | `b0f991b3dbec`  |
| 1364   | Layout 1             | `b0f991b3dbec`  |
| 1363   | Layout 1             | `b0f991b3dbec`  |
| 1360   | Layout 1             | `b0f991b3dbec`  |
| 1358   | Layout 1             | `b0f991b3dbec`  |
| 1355   | Layout 1             | `b0f991b3dbec`  |
| 1351   | Layout 1             | `b0f991b3dbec`  |
| 1348   | Layout 1             | `b0f991b3dbec`  |
| 1346   | Layout 1             | `b0f991b3dbec`  |
| 1341   | Layout 1             | `b0f991b3dbec`  |
| 1340   | Layout 1             | `b0f991b3dbec`  |
| 1338   | Layout 1             | `b0f991b3dbec`  |
| 1335   | Layout 1             | `b0f991b3dbec`  |
| 1333   | Layout 1             | `b0f991b3dbec`  |
| 1329   | Layout 1             | `b0f991b3dbec`  |
| 1327   | Layout 1             | `b0f991b3dbec`  |
| 1324   | Layout 1             | `b0f991b3dbec`  |
| 1321   | Layout 1             | `b0f991b3dbec`  |
| 1319   | Layout 1             | `b0f991b3dbec`  |
| 1318   | Layout 1             | `b0f991b3dbec`  |
| 1316   | Layout 1             | `b0f991b3dbec`  |
| 1313   | Layout 1             | `b0f991b3dbec`  |
| 1311   | Layout 1             | `b0f991b3dbec`  |
| 1309   | Layout 1             | `b0f991b3dbec`  |
| 1304   | Layout 1             | `b0f991b3dbec`  |
| 1292   | Layout 1             | `b0f991b3dbec`  |
| 1286   | Layout 1             | `b0f991b3dbec`  |
| 1280   | Layout 1             | `b0f991b3dbec`  |
| 1276   | Layout 1             | `b0f991b3dbec`  |
| 1267   | Layout 1             | `b0f991b3dbec`  |
| 1261   | Layout 1             | `b0f991b3dbec`  |
| 1256   | Layout 1             | `b0f991b3dbec`  |
| 1250   | Layout 1             | `b0f991b3dbec`  |
| 1246   | Layout 1             | `b0f991b3dbec`  |
| 1239   | Layout 1             | `b0f991b3dbec`  |
| 1230   | Layout 1             | `b0f991b3dbec`  |
| 1226   | Layout 1             | `b0f991b3dbec`  |
| 1220   | Layout 1             | `b0f991b3dbec`  |
| 1217   | Layout 1             | `b0f991b3dbec`  |
| 1211   | Layout 1             | `b0f991b3dbec`  |
| 1210   | Layout 1             | `b0f991b3dbec`  |
| 1208   | Layout 1             | `b0f991b3dbec`  |
| 1203   | Layout 1             | `b0f991b3dbec`  |
| 1197   | Layout 1             | `b0f991b3dbec`  |
| 1194   | Layout 1             | `b0f991b3dbec`  |
| 1192   | Layout 1             | `b0f991b3dbec`  |
| 1187   | Layout 1             | `b0f991b3dbec`  |
| 1183   | Layout 1             | `b0f991b3dbec`  |
| 1177   | Layout 1             | `b0f991b3dbec`  |
| 1173   | Layout 1             | `b0f991b3dbec`  |
| 1167   | Layout 1             | `b0f991b3dbec`  |
| 1164   | Layout 1             | `b0f991b3dbec`  |
| 1156   | Layout 1             | `b0f991b3dbec`  |
| 1149   | Layout 1             | `b0f991b3dbec`  |
| 1144   | Layout 1             | `b0f991b3dbec`  |
| 1137   | Layout 1             | `b0f991b3dbec`  |
| 1132   | Layout 1             | `b0f991b3dbec`  |
| 1127   | Layout 1             | `b0f991b3dbec`  |
| 1122   | Layout 1             | `b0f991b3dbec`  |
| 1118   | Layout 1             | `b0f991b3dbec`  |
| 1114   | Layout 1             | `b0f991b3dbec`  |
| 1109   | Layout 1             | `b0f991b3dbec`  |
| 1102   | Layout 1             | `b0f991b3dbec`  |
| 1096   | Layout 1             | `b0f991b3dbec`  |
| 1088   | Layout 1             | `b0f991b3dbec`  |
| 1081   | Layout 1             | `b0f991b3dbec`  |
| 1076   | Layout 1             | `b0f991b3dbec`  |
| 1069   | Layout 1             | `b0f991b3dbec`  |
| 1064   | Layout 1             | `b0f991b3dbec`  |
| 1058   | Layout 1             | `b0f991b3dbec`  |
| 1051   | Layout 1             | `b0f991b3dbec`  |
| 1044   | Layout 1             | `b0f991b3dbec`  |
| 1036   | Layout 1             | `b0f991b3dbec`  |
| 1026   | Layout 1             | `b0f991b3dbec`  |
| 1016   | Layout 1             | `b0f991b3dbec`  |
| 1009   | Layout 1             | `b0f991b3dbec`  |
| 1005   | Layout 1             | `b0f991b3dbec`  |
| 1000   | Layout 1             | `b0f991b3dbec`  |
| 998    | Layout 1             | `b0f991b3dbec`  |
| 990    | Layout 1             | `b0f991b3dbec`  |
| 979    | Layout 1             | `b0f991b3dbec`  |
| 972    | Layout 1             | `b0f991b3dbec`  |
| 963    | Layout 1             | `b0f991b3dbec`  |
| 955    | Layout 1             | `b0f991b3dbec`  |
| 946    | Layout 1             | `b0f991b3dbec`  |
| 938    | Layout 1             | `b0f991b3dbec`  |
| 927    | Layout 1             | `b0f991b3dbec`  |
| 911    | Layout 1             | `b0f991b3dbec`  |
| 904    | Layout 1             | `b0f991b3dbec`  |
| 899    | Layout 1             | `b0f991b3dbec`  |
| 894    | Layout 1             | `b0f991b3dbec`  |
| 885    | Layout 1             | `b0f991b3dbec`  |
| 879    | Layout 1             | `b0f991b3dbec`  |
| 872    | Layout 1             | `b0f991b3dbec`  |
| 864    | Layout 1             | `b0f991b3dbec`  |
| 855    | Layout 1             | `b0f991b3dbec`  |
| 853    | Layout 1             | `b0f991b3dbec`  |
| 845    | Layout 1             | `b0f991b3dbec`  |
| 837    | Layout 1             | `b0f991b3dbec`  |
| 829    | Layout 1             | `b0f991b3dbec`  |
| 822    | Layout 1             | `b0f991b3dbec`  |
| 814    | Layout 1             | `b0f991b3dbec`  |
| 805    | Layout 1             | `b0f991b3dbec`  |
| 794    | No documented layout | `b0f991b3dbec`  |
| 787    | No documented layout | `b0f991b3dbec`  |
| 780    | No documented layout | `b0f991b3dbec`  |
| 771    | No documented layout | `b0f991b3dbec`  |
| 760    | No documented layout | `b0f991b3dbec`  |
| 748    | No documented layout | `b0f991b3dbec`  |
| 741    | No documented layout | `b0f991b3dbec`  |
| 736    | No documented layout | `b0f991b3dbec`  |
| 731    | No documented layout | `b0f991b3dbec`  |
| 723    | No documented layout | `b0f991b3dbec`  |
| 711    | No documented layout | `b0f991b3dbec`  |
| 707    | No documented layout | `b0f991b3dbec`  |
| 697    | No documented layout | `b0f991b3dbec`  |
| 689    | No documented layout | `b0f991b3dbec`  |
| 683    | No documented layout | `b0f991b3dbec`  |
| 678    | No documented layout | `b0f991b3dbec`  |
| 670    | No documented layout | `b0f991b3dbec`  |
| 661    | No documented layout | `b0f991b3dbec`  |
| 656    | No documented layout | `b0f991b3dbec`  |
| 652    | No documented layout | `b0f991b3dbec`  |
| 643    | No documented layout | `b0f991b3dbec`  |
| 637    | No documented layout | `b0f991b3dbec`  |
| 630    | No documented layout | `b0f991b3dbec`  |
| 627    | No documented layout | `b0f991b3dbec`  |
| 621    | No documented layout | `b0f991b3dbec`  |
| 617    | No documented layout | `b0f991b3dbec`  |
| 615    | No documented layout | `b0f991b3dbec`  |
| 606    | No documented layout | `b0f991b3dbec`  |
| 599    | No documented layout | `b0f991b3dbec`  |
| 592    | No documented layout | `b0f991b3dbec`  |
| 586    | No documented layout | `b0f991b3dbec`  |
| 577    | No documented layout | `b0f991b3dbec`  |
| 569    | No documented layout | `b0f991b3dbec`  |
| 561    | No documented layout | `b0f991b3dbec`  |
| 554    | No documented layout | `b0f991b3dbec`  |
| 542    | No documented layout | `b0f991b3dbec`  |
| 532    | No documented layout | `b0f991b3dbec`  |
| 531    | No documented layout | `b0f991b3dbec`  |
| 526    | No documented layout | `b0f991b3dbec`  |
| 521    | No documented layout | `b0f991b3dbec`  |
| 517    | No documented layout | `b0f991b3dbec`  |
| 510    | No documented layout | `b0f991b3dbec`  |
| 508    | No documented layout | `b0f991b3dbec`  |
| 504    | No documented layout | `b0f991b3dbec`  |
| 497    | No documented layout | `b0f991b3dbec`  |
| 491    | No documented layout | `b0f991b3dbec`  |
| 485    | No documented layout | `b0f991b3dbec`  |
| 478    | No documented layout | `b0f991b3dbec`  |
| 472    | No documented layout | `b0f991b3dbec`  |
| 466    | No documented layout | `b0f991b3dbec`  |
| 457    | No documented layout | `b0f991b3dbec`  |
| 452    | No documented layout | `b0f991b3dbec`  |
| 449    | No documented layout | `b0f991b3dbec`  |
| 435    | No documented layout | `b0f991b3dbec`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                      |
| ------------------------- | -------- | --------------------------------------------------------- |
| `itemsubgroup.dbss`       | Required | The items of each subgroup                                |
| `itemsubgroupoffset.dbss` | Required | Index into `itemsubgroup.dbss`                            |
| `languagedata_en.loc`     | Optional | Item names, LOC type 0 at `str_id1=item_id`               |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type          | Field              | Notes                                                        |
| ------------------- | ------------- | ------------------ | ------------------------------------------------------------ |
| `+0x00`             | char[4]       | magic              | ASCII `PABR`                                                 |
| `+0x04`             | u32           | count              | Number of groups; `16,501` on client 3464                    |
| `+0x08`             | Group[count]  | groups             | Variable-size groups, back to back; see Group                |
| `groups+0x00`       | String Table  | string_table       | See String Table                                             |
| `string_table+0x00` | u32           | string_table_start | Offset of `string_count`, where the groups end               |
| `string_table+0x04` | u32           | zero               | Always `0`                                                   |

The string table has the shape `exploration.bss` and `npcsimply.bss` use (`_common/pabr_strings.py`). Every string here is wide (UTF-16LE). Walking `count` groups ends exactly at `string_table_start`, and the string table ends exactly at the trailer.

### Group (variable: 29 bytes + entries)

| Offset  | Type               | Field              | Notes                                                                      |
| ------- | ------------------ | ------------------ | -------------------------------------------------------------------------- |
| `+0x00` | u32                | group_id           | Unique; not in key order; `1,309` to `65,535` on client 3482, four groups above that on client 3537 (see Notes) |
| `+0x04` | u8                 | do_select_only_one | `1` when the group hands out one of its subgroups; `0` on 11,926 groups, `1` on 4,575 (client 3464) |
| `+0x05` | bytes[8]           | unknown_05         | Always zero; the 2016 `_pickCount` (i64) slot, see Field Names             |
| `+0x0D` | i32                | refresh_start_hour | `-1`, or `0` on group 50452 only (client 3464)                             |
| `+0x11` | bytes[8]           | unknown_11         | Always zero; the 2016 `_refreshInterval` (u64) slot, see Field Names       |
| `+0x19` | u32                | entry_count        | `1` to `4`; never `0` on client 3464                                       |
| `+0x1D` | Entry[entry_count] | entries            | See Entry                                                                  |

### Entry (12 bytes)

| Offset  | Type | Field         | Notes                                                               |
| ------- | ---- | ------------- | ------------------------------------------------------------------- |
| `+0x00` | u32  | unknown_00    | Always `0`; the 2016 `_selectRate` slot, see Field Names            |
| `+0x04` | u32  | condition_ref | Index into the string table; string `0` is empty (no condition)     |
| `+0x08` | u32  | subgroup_key  | `itemsubgroup.dbss` subgroup key; every key is in its offset index  |

On client 3464 the 16,501 groups hold 18,906 entries: 15,608 groups have one entry, 121 two, 32 three and 740 four. 15,072 of the one-entry groups list the subgroup with their own key (group 50503 lists subgroup 50503).

The conditions use the script calls of `characterfunction.dbss` conditions (`getIntimacy`, `getLevel`, `clearQuest`, `checkexplore`, `isContentsGroupOpen`), joined with `;` and alternatives split by `<or>`. On client 3464, 16,422 entries have no condition, 2,140 have the text `0`, and 118 have `checkexplore(103, 1)`, node 103 being Bahar Investment Bank.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                   |
| ------- | ------------------ | ------------ | --------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `197` on client 3464 |
| `+0x04` | pstr[string_count] | strings      | Every string here is wide (UTF-16LE)    |

## Layout 2

`subgroup_key` is a u16, so an entry is 10 bytes. Only the Entry differs
from Layout 3.

### Entry (10 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u32  | unknown_00    |       |
| `+0x04` | u32  | condition_ref |       |
| `+0x08` | u16  | subgroup_key  |       |

## Layout 1

`group_id` is a u16, so the group head is 27 bytes. The client 1784 reader
(`gc::ItemMainGroupStaticStatusManager::readFromBinary`) reads a u16 key, then
`do_select_only_one`, an 8-byte value, `refresh_start_hour`, a second 8-byte
value and `entry_count`. Client 2726 widened `group_id` to a u32. Only the
Group differs from Layout 2. `unknown_05` and `unknown_11` keep their Layout 3
names.

### Group (variable: 27 bytes + entries)

| Offset  | Type               | Field              | Notes                                                     |
| ------- | ------------------ | ------------------ | --------------------------------------------------------- |
| `+0x00` | u16                | group_id           | `1,309` to `65,535` on client 1784                        |
| `+0x02` | u8                 | do_select_only_one | `1` on 1,712 of the 9,323 groups, `0` on 7,611 (client 1784) |
| `+0x03` | bytes[8]           | unknown_05         | Zero in all 9,323 groups (client 1784)                    |
| `+0x0B` | i32                | refresh_start_hour | `-1`, or `0` on group 50452 only (client 1784)            |
| `+0x0F` | bytes[8]           | unknown_11         | Zero in all 9,323 groups (client 1784)                    |
| `+0x17` | u32                | entry_count        | `1` to `4` (client 1784)                                  |
| `+0x1B` | Entry[entry_count] | entries            | See the Layout 2 Entry                                    |

## Notes

- `characterfunction.dbss` stores five group IDs per NPC: `shop_buy_group`, `shop_sell_group`, `guild_shop_buy_group`, `guild_shop_sell_group` and `trade_group`. All 884, 743, 63, 61 and 125 non-zero values on client 3464 are group IDs here; that doc names the fields.
- The trade groups are the 62 IDs from 54002 to 54146 (client 3464). Each has one entry: subgroup 54001 (item 55151, the only subgroup besides 55000 that sets the trade price fields in `itemsubgroup.dbss`) under `checkexplore(103, 1)`. Subgroup 55000 (the trade crates) is in no group.
- A group can list one subgroup more than once: group 57996 lists 57771, then 57357 three times with the condition `0`.
- Worker production reaches groups through item exchanges: in the 2016 client a `plantexchangegroup.bss` row lists item exchange keys, and each `gc::ItemExchangeSourceStaticStatus` points at two groups here, `_productItemDropKey` (the product) and `_npcWorkerDropKeyForLuck` (the luck drop). `plantexchangegroup.bss` keeps the exchange key where earlier docs read a subgroup key; see [its Field Names](plantexchangegroup_bss.md#field-names). Group IDs 44059 and 44060 (Tungrad Ruins excavation) point at subgroups 42339 and 42340 (Trace of Nature with a Rough Translucent or Rough Blue Crystal), which is why those two zones resolve here and not in `itemsubgroup.dbss`.
- Client 3537 adds four groups with keys above 65,535: 1300001, 10000000, 100000000 and 4100000000. Each lists the subgroup with its own key, which `itemsubgroup.dbss` gains in the same patch: 1300001 holds Blessing of Agris Scroll (890109), the other three the same seven items (Gold Bar of the Glorious Battlefield 10,000G, Blazing Loot Box, Item Collection Increase Scroll, Chilling Fragment, Trace of Thunderbolt, Medal of Glory, Caphras Stone). Those subgroup keys need the u32 `subgroup_key` of Layout 3.
- On client 3464, 4 of the 893 groups with more than one entry set `do_select_only_one`; the other 4,571 are one-entry groups.

## Field Names

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::ItemMainGroupStaticStatus` holds `_key`, the entry list, `_doSelectOnlyOne` (bool), `_pickCount` (i64), `_refreshStartHour` (i32) and `_refreshInterval` (u64); each entry (`value_type`) holds `_selectRate` (i32), `_conditionString`, a parsed condition list and `_itemSubGroupKey` (u16). The file stores the scalars in that order between `group_id` and `entry_count`, with the list moved to the end, and the entry stores `_selectRate`, the condition string index and `_itemSubGroupKey` in that order. The server-side `ItemMainGroup_Table` of a private server on client 519 shares 6,168 group IDs with client 3464:

| Field              | `ItemMainGroup_Table` column | Matching groups                                    |
| ------------------ | ---------------------------- | -------------------------------------------------- |
| do_select_only_one | `DoSelectOnlyOne`            | 5,703 of 6,168; see below                          |
| refresh_start_hour | `RefreshStartHour`           | `-1` on both sides for every shared group but 50452, the one group set on both (server `12`, client `0`) |
| subgroup_key       | `ItemSubGroupKey0` to `3`    | 6,296 of 7,802 entries                             |

The 465 `do_select_only_one` mismatches sit in key bands: 357 groups the server has at `0` and the client at `1` (1347 to 64037), and 108 the other way, all from 46001 up (46001 to 46015 and on, 65021, 65213 to 65219). 455 of them list the same subgroups on both sides; I read them as flags changed by patches since the server data.

A private server's `ItemMainGroup_Table` on client 1784 holds all 9,323 groups of client 1784, and its `DoSelectOnlyOne` column matches `do_select_only_one` on every one of them.

`unknown_05`, `unknown_11` and the entry `unknown_00` sit where the 2016 struct has `_pickCount`, `_refreshInterval` and `_selectRate`, but they keep their offsets: the client stores `0` on every group and entry, while the server sets `SelectRate0` to `1,000,000` on 10,745 of its 11,098 groups and `RefreshInterval` to `-1` on 9,274. The selection weights of a `do_select_only_one` group are not in the client file.

## Open Questions

### Condition `0`

2,140 entries carry the condition text `0` (client 3464), often on the second to fourth entry of a group that repeats one subgroup. It may be a script that never passes, which would turn the entry off, but no client code that evaluates these conditions has been found.

### `refresh_start_hour` on Group 50452

`refresh_start_hour` is `-1` on every group but 50452, a furniture list (Four-legged Dining Table and five more) where it is `0`. The server sets `RefreshStartHour` and `RefreshInterval` to `12` on the same group, so it is a list that refreshes on a timer, but the client keeps no interval (`unknown_11` is zero). What the client does with the start hour alone is open.
