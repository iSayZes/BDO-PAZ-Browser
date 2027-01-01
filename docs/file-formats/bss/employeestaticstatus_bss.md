# `employeestaticstatus.bss` Format

## Purpose

Static stats of every hireable ship crew member: one row per sailor per level, then one row per First Mate. Each row names the character whose name, title and portrait the sailor uses, and carries up to 19 ability values such as the ship stat bonuses shown in the Manage Sailors window.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes  | Records                         | Row bytes |
| ------ | -------------- | -------------------------- | ------ | ------------------------------- | --------- |
| 8      | 3561 and later | `employeestaticstatus.bss` | 33,937 | 236 Employee Row, 4,484 Ability | 5         |
| 7      | 2882 to 3537   | `employeestaticstatus.bss` | 33,465 | 4,484 Ability, 236 Employee Row | 5         |
| 6      | 2872           | `employeestaticstatus.bss` | 33,461 | 4,484 Ability, 236 Employee Row | 5         |
| 5      | 2825 to 2863   | `employeestaticstatus.bss` | 33,457 | 4,484 Ability, 236 Employee Row | 5         |
| 4      | 2743 to 2819   | `employeestaticstatus.bss` | 32,883 | 4,484 Ability, 236 Employee Row | 5         |
| 3      | 1340 to 2736   | `employeestaticstatus.bss` | 29,799 | 3,910 Ability, 230 Employee Row | 5         |
| 2      | 1246 to 1338   | `employeestaticstatus.bss` | 25,113 | 3,150 Ability, 210 Employee Row | 5         |
| 1      | 1239           | `employeestaticstatus.bss` | 24,273 | 3,150 Ability, 210 Employee Row | 5         |

| Layout | File                       | Known             | Unknown     |
| ------ | -------------------------- | ----------------- | ----------- |
| 8      | `employeestaticstatus.bss` | 33,913 B (99.9%)  | 24 B (0.1%) |
| 7      | `employeestaticstatus.bss` | 33,441 B (99.9%)  | 24 B (0.1%) |
| 6      | `employeestaticstatus.bss` | 33,441 B (99.9%)  | 20 B (0.1%) |
| 5      | `employeestaticstatus.bss` | 33,441 B (100.0%) | 16 B (0.0%) |
| 4      | `employeestaticstatus.bss` | 32,883 B (100.0%) | 0 B (0.0%)  |
| 3      | `employeestaticstatus.bss` | 29,799 B (100.0%) | 0 B (0.0%)  |
| 2      | `employeestaticstatus.bss` | 25,113 B (100.0%) | 0 B (0.0%)  |
| 1      | `employeestaticstatus.bss` | 24,273 B (100.0%) | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 8 | `8852e29ecf27`  |
| 3561   | Layout 8 | `8852e29ecf27`  |
| 3537   | Layout 7 | `8852e29ecf27`  |
| 3483   | Layout 7 | `8852e29ecf27`  |
| 3482   | Layout 7 | `8852e29ecf27`  |
| 3474   | Layout 7 | `8852e29ecf27`  |
| 3473   | Layout 7 | `8852e29ecf27`  |
| 3464   | Layout 7 | `8852e29ecf27`  |
| 3458   | Layout 7 | `8852e29ecf27`  |
| 3454   | Layout 7 | `8852e29ecf27`  |
| 3444   | Layout 7 | `8852e29ecf27`  |
| 3435   | Layout 7 | `8852e29ecf27`  |
| 3426   | Layout 7 | `8852e29ecf27`  |
| 3418   | Layout 7 | `8852e29ecf27`  |
| 3412   | Layout 7 | `8852e29ecf27`  |
| 3402   | Layout 7 | `8852e29ecf27`  |
| 3396   | Layout 7 | `8852e29ecf27`  |
| 3387   | Layout 7 | `8852e29ecf27`  |
| 3381   | Layout 7 | `8852e29ecf27`  |
| 3373   | Layout 7 | `8852e29ecf27`  |
| 3364   | Layout 7 | `8852e29ecf27`  |
| 3356   | Layout 7 | `8852e29ecf27`  |
| 3349   | Layout 7 | `8852e29ecf27`  |
| 3342   | Layout 7 | `8852e29ecf27`  |
| 3335   | Layout 7 | `8852e29ecf27`  |
| 3326   | Layout 7 | `8852e29ecf27`  |
| 3321   | Layout 7 | `8852e29ecf27`  |
| 3314   | Layout 7 | `8852e29ecf27`  |
| 3303   | Layout 7 | `8852e29ecf27`  |
| 3302   | Layout 7 | `8852e29ecf27`  |
| 3293   | Layout 7 | `8852e29ecf27`  |
| 3283   | Layout 7 | `8852e29ecf27`  |
| 3275   | Layout 7 | `8852e29ecf27`  |
| 3267   | Layout 7 | `8852e29ecf27`  |
| 3258   | Layout 7 | `8852e29ecf27`  |
| 3251   | Layout 7 | `8852e29ecf27`  |
| 3242   | Layout 7 | `8852e29ecf27`  |
| 3235   | Layout 7 | `8852e29ecf27`  |
| 3229   | Layout 7 | `8852e29ecf27`  |
| 3212   | Layout 7 | `8852e29ecf27`  |
| 3203   | Layout 7 | `8852e29ecf27`  |
| 3193   | Layout 7 | `8852e29ecf27`  |
| 3186   | Layout 7 | `8852e29ecf27`  |
| 3177   | Layout 7 | `8852e29ecf27`  |
| 3169   | Layout 7 | `8852e29ecf27`  |
| 3158   | Layout 7 | `8852e29ecf27`  |
| 3151   | Layout 7 | `8852e29ecf27`  |
| 3144   | Layout 7 | `8852e29ecf27`  |
| 3133   | Layout 7 | `8852e29ecf27`  |
| 3125   | Layout 7 | `8852e29ecf27`  |
| 3118   | Layout 7 | `8852e29ecf27`  |
| 3111   | Layout 7 | `8852e29ecf27`  |
| 3103   | Layout 7 | `8852e29ecf27`  |
| 3095   | Layout 7 | `8852e29ecf27`  |
| 3086   | Layout 7 | `8852e29ecf27`  |
| 3072   | Layout 7 | `8852e29ecf27`  |
| 3062   | Layout 7 | `8852e29ecf27`  |
| 3052   | Layout 7 | `8852e29ecf27`  |
| 3045   | Layout 7 | `8852e29ecf27`  |
| 3037   | Layout 7 | `8852e29ecf27`  |
| 3030   | Layout 7 | `8852e29ecf27`  |
| 3021   | Layout 7 | `8852e29ecf27`  |
| 3012   | Layout 7 | `8852e29ecf27`  |
| 3002   | Layout 7 | `8852e29ecf27`  |
| 2995   | Layout 7 | `8852e29ecf27`  |
| 2987   | Layout 7 | `8852e29ecf27`  |
| 2978   | Layout 7 | `8852e29ecf27`  |
| 2970   | Layout 7 | `8852e29ecf27`  |
| 2959   | Layout 7 | `8852e29ecf27`  |
| 2951   | Layout 7 | `8852e29ecf27`  |
| 2942   | Layout 7 | `8852e29ecf27`  |
| 2935   | Layout 7 | `8852e29ecf27`  |
| 2932   | Layout 7 | `8852e29ecf27`  |
| 2923   | Layout 7 | `8852e29ecf27`  |
| 2919   | Layout 7 | `8852e29ecf27`  |
| 2907   | Layout 7 | `8852e29ecf27`  |
| 2900   | Layout 7 | `8852e29ecf27`  |
| 2891   | Layout 7 | `8852e29ecf27`  |
| 2882   | Layout 7 | `8852e29ecf27`  |
| 2872   | Layout 6 | `8852e29ecf27`  |
| 2863   | Layout 5 | `8852e29ecf27`  |
| 2855   | Layout 5 | `8852e29ecf27`  |
| 2849   | Layout 5 | `8852e29ecf27`  |
| 2844   | Layout 5 | `8852e29ecf27`  |
| 2834   | Layout 5 | `8852e29ecf27`  |
| 2825   | Layout 5 | `8852e29ecf27`  |
| 2819   | Layout 4 | `8852e29ecf27`  |
| 2811   | Layout 4 | `8852e29ecf27`  |
| 2803   | Layout 4 | `8852e29ecf27`  |
| 2794   | Layout 4 | `8852e29ecf27`  |
| 2783   | Layout 4 | `8852e29ecf27`  |
| 2774   | Layout 4 | `8852e29ecf27`  |
| 2765   | Layout 4 | `8852e29ecf27`  |
| 2756   | Layout 4 | `8852e29ecf27`  |
| 2750   | Layout 4 | `8852e29ecf27`  |
| 2743   | Layout 4 | `8852e29ecf27`  |
| 2736   | Layout 3 | `8852e29ecf27`  |
| 2726   | Layout 3 | `8852e29ecf27`  |
| 2717   | Layout 3 | `8852e29ecf27`  |
| 2709   | Layout 3 | `8852e29ecf27`  |
| 2703   | Layout 3 | `8852e29ecf27`  |
| 2695   | Layout 3 | `8852e29ecf27`  |
| 2684   | Layout 3 | `8852e29ecf27`  |
| 2672   | Layout 3 | `8852e29ecf27`  |
| 2665   | Layout 3 | `8852e29ecf27`  |
| 2657   | Layout 3 | `8852e29ecf27`  |
| 2649   | Layout 3 | `8852e29ecf27`  |
| 2644   | Layout 3 | `8852e29ecf27`  |
| 2637   | Layout 3 | `8852e29ecf27`  |
| 2629   | Layout 3 | `8852e29ecf27`  |
| 2619   | Layout 3 | `8852e29ecf27`  |
| 2612   | Layout 3 | `8852e29ecf27`  |
| 2606   | Layout 3 | `8852e29ecf27`  |
| 2602   | Layout 3 | `8852e29ecf27`  |
| 2601   | Layout 3 | `8852e29ecf27`  |
| 2592   | Layout 3 | `8852e29ecf27`  |
| 2583   | Layout 3 | `8852e29ecf27`  |
| 2575   | Layout 3 | `8852e29ecf27`  |
| 2567   | Layout 3 | `8852e29ecf27`  |
| 2560   | Layout 3 | `8852e29ecf27`  |
| 2553   | Layout 3 | `8852e29ecf27`  |
| 2545   | Layout 3 | `8852e29ecf27`  |
| 2538   | Layout 3 | `8852e29ecf27`  |
| 2529   | Layout 3 | `8852e29ecf27`  |
| 2519   | Layout 3 | `8852e29ecf27`  |
| 2513   | Layout 3 | `8852e29ecf27`  |
| 2510   | Layout 3 | `8852e29ecf27`  |
| 2507   | Layout 3 | `8852e29ecf27`  |
| 2503   | Layout 3 | `8852e29ecf27`  |
| 2498   | Layout 3 | `8852e29ecf27`  |
| 2492   | Layout 3 | `8852e29ecf27`  |
| 2487   | Layout 3 | `8852e29ecf27`  |
| 2480   | Layout 3 | `8852e29ecf27`  |
| 2474   | Layout 3 | `8852e29ecf27`  |
| 2468   | Layout 3 | `8852e29ecf27`  |
| 2460   | Layout 3 | `8852e29ecf27`  |
| 2453   | Layout 3 | `8852e29ecf27`  |
| 2444   | Layout 3 | `8852e29ecf27`  |
| 2438   | Layout 3 | `8852e29ecf27`  |
| 2434   | Layout 3 | `8852e29ecf27`  |
| 2429   | Layout 3 | `8852e29ecf27`  |
| 2421   | Layout 3 | `8852e29ecf27`  |
| 2414   | Layout 3 | `8852e29ecf27`  |
| 2407   | Layout 3 | `8852e29ecf27`  |
| 2401   | Layout 3 | `8852e29ecf27`  |
| 2397   | Layout 3 | `8852e29ecf27`  |
| 2393   | Layout 3 | `8852e29ecf27`  |
| 2384   | Layout 3 | `8852e29ecf27`  |
| 2378   | Layout 3 | `8852e29ecf27`  |
| 2372   | Layout 3 | `8852e29ecf27`  |
| 2358   | Layout 3 | `8852e29ecf27`  |
| 2352   | Layout 3 | `8852e29ecf27`  |
| 2347   | Layout 3 | `8852e29ecf27`  |
| 2343   | Layout 3 | `8852e29ecf27`  |
| 2335   | Layout 3 | `8852e29ecf27`  |
| 2327   | Layout 3 | `8852e29ecf27`  |
| 2324   | Layout 3 | `8852e29ecf27`  |
| 2319   | Layout 3 | `8852e29ecf27`  |
| 2313   | Layout 3 | `8852e29ecf27`  |
| 2308   | Layout 3 | `8852e29ecf27`  |
| 2302   | Layout 3 | `8852e29ecf27`  |
| 2295   | Layout 3 | `8852e29ecf27`  |
| 2290   | Layout 3 | `8852e29ecf27`  |
| 2284   | Layout 3 | `8852e29ecf27`  |
| 2276   | Layout 3 | `8852e29ecf27`  |
| 2269   | Layout 3 | `8852e29ecf27`  |
| 2259   | Layout 3 | `8852e29ecf27`  |
| 2250   | Layout 3 | `8852e29ecf27`  |
| 2243   | Layout 3 | `8852e29ecf27`  |
| 2235   | Layout 3 | `8852e29ecf27`  |
| 2229   | Layout 3 | `8852e29ecf27`  |
| 2224   | Layout 3 | `8852e29ecf27`  |
| 2218   | Layout 3 | `8852e29ecf27`  |
| 2215   | Layout 3 | `8852e29ecf27`  |
| 2207   | Layout 3 | `8852e29ecf27`  |
| 2203   | Layout 3 | `8852e29ecf27`  |
| 2196   | Layout 3 | `8852e29ecf27`  |
| 2192   | Layout 3 | `8852e29ecf27`  |
| 2189   | Layout 3 | `8852e29ecf27`  |
| 2183   | Layout 3 | `8852e29ecf27`  |
| 2179   | Layout 3 | `8852e29ecf27`  |
| 2171   | Layout 3 | `8852e29ecf27`  |
| 2163   | Layout 3 | `8852e29ecf27`  |
| 2156   | Layout 3 | `8852e29ecf27`  |
| 2151   | Layout 3 | `8852e29ecf27`  |
| 2147   | Layout 3 | `8852e29ecf27`  |
| 2142   | Layout 3 | `8852e29ecf27`  |
| 2138   | Layout 3 | `8852e29ecf27`  |
| 2134   | Layout 3 | `8852e29ecf27`  |
| 2130   | Layout 3 | `8852e29ecf27`  |
| 2122   | Layout 3 | `8852e29ecf27`  |
| 2107   | Layout 3 | `8852e29ecf27`  |
| 2098   | Layout 3 | `8852e29ecf27`  |
| 2089   | Layout 3 | `8852e29ecf27`  |
| 2081   | Layout 3 | `8852e29ecf27`  |
| 2073   | Layout 3 | `8852e29ecf27`  |
| 2067   | Layout 3 | `8852e29ecf27`  |
| 2063   | Layout 3 | `8852e29ecf27`  |
| 2059   | Layout 3 | `8852e29ecf27`  |
| 2052   | Layout 3 | `8852e29ecf27`  |
| 2044   | Layout 3 | `8852e29ecf27`  |
| 2039   | Layout 3 | `8852e29ecf27`  |
| 2032   | Layout 3 | `8852e29ecf27`  |
| 2025   | Layout 3 | `8852e29ecf27`  |
| 2011   | Layout 3 | `8852e29ecf27`  |
| 2005   | Layout 3 | `8852e29ecf27`  |
| 2000   | Layout 3 | `8852e29ecf27`  |
| 1996   | Layout 3 | `8852e29ecf27`  |
| 1991   | Layout 3 | `8852e29ecf27`  |
| 1985   | Layout 3 | `8852e29ecf27`  |
| 1980   | Layout 3 | `8852e29ecf27`  |
| 1969   | Layout 3 | `8852e29ecf27`  |
| 1964   | Layout 3 | `8852e29ecf27`  |
| 1958   | Layout 3 | `8852e29ecf27`  |
| 1950   | Layout 3 | `8852e29ecf27`  |
| 1945   | Layout 3 | `8852e29ecf27`  |
| 1937   | Layout 3 | `8852e29ecf27`  |
| 1933   | Layout 3 | `8852e29ecf27`  |
| 1927   | Layout 3 | `8852e29ecf27`  |
| 1921   | Layout 3 | `8852e29ecf27`  |
| 1914   | Layout 3 | `8852e29ecf27`  |
| 1908   | Layout 3 | `8852e29ecf27`  |
| 1897   | Layout 3 | `8852e29ecf27`  |
| 1892   | Layout 3 | `8852e29ecf27`  |
| 1886   | Layout 3 | `8852e29ecf27`  |
| 1881   | Layout 3 | `8852e29ecf27`  |
| 1871   | Layout 3 | `8852e29ecf27`  |
| 1866   | Layout 3 | `8852e29ecf27`  |
| 1862   | Layout 3 | `8852e29ecf27`  |
| 1854   | Layout 3 | `8852e29ecf27`  |
| 1846   | Layout 3 | `8852e29ecf27`  |
| 1838   | Layout 3 | `8852e29ecf27`  |
| 1832   | Layout 3 | `8852e29ecf27`  |
| 1826   | Layout 3 | `8852e29ecf27`  |
| 1822   | Layout 3 | `8852e29ecf27`  |
| 1818   | Layout 3 | `8852e29ecf27`  |
| 1804   | Layout 3 | `8852e29ecf27`  |
| 1794   | Layout 3 | `8852e29ecf27`  |
| 1790   | Layout 3 | `8852e29ecf27`  |
| 1784   | Layout 3 | `8852e29ecf27`  |
| 1774   | Layout 3 | `8852e29ecf27`  |
| 1771   | Layout 3 | `8852e29ecf27`  |
| 1762   | Layout 3 | `8852e29ecf27`  |
| 1759   | Layout 3 | `8852e29ecf27`  |
| 1754   | Layout 3 | `8852e29ecf27`  |
| 1749   | Layout 3 | `8852e29ecf27`  |
| 1743   | Layout 3 | `8852e29ecf27`  |
| 1737   | Layout 3 | `8852e29ecf27`  |
| 1731   | Layout 3 | `8852e29ecf27`  |
| 1725   | Layout 3 | `8852e29ecf27`  |
| 1717   | Layout 3 | `8852e29ecf27`  |
| 1710   | Layout 3 | `8852e29ecf27`  |
| 1704   | Layout 3 | `8852e29ecf27`  |
| 1698   | Layout 3 | `8852e29ecf27`  |
| 1690   | Layout 3 | `8852e29ecf27`  |
| 1685   | Layout 3 | `8852e29ecf27`  |
| 1680   | Layout 3 | `8852e29ecf27`  |
| 1674   | Layout 3 | `8852e29ecf27`  |
| 1668   | Layout 3 | `8852e29ecf27`  |
| 1659   | Layout 3 | `8852e29ecf27`  |
| 1649   | Layout 3 | `8852e29ecf27`  |
| 1642   | Layout 3 | `8852e29ecf27`  |
| 1636   | Layout 3 | `8852e29ecf27`  |
| 1628   | Layout 3 | `8852e29ecf27`  |
| 1622   | Layout 3 | `8852e29ecf27`  |
| 1614   | Layout 3 | `8852e29ecf27`  |
| 1608   | Layout 3 | `8852e29ecf27`  |
| 1602   | Layout 3 | `8852e29ecf27`  |
| 1598   | Layout 3 | `8852e29ecf27`  |
| 1594   | Layout 3 | `8852e29ecf27`  |
| 1590   | Layout 3 | `8852e29ecf27`  |
| 1587   | Layout 3 | `8852e29ecf27`  |
| 1584   | Layout 3 | `8852e29ecf27`  |
| 1579   | Layout 3 | `8852e29ecf27`  |
| 1572   | Layout 3 | `8852e29ecf27`  |
| 1565   | Layout 3 | `8852e29ecf27`  |
| 1559   | Layout 3 | `8852e29ecf27`  |
| 1554   | Layout 3 | `8852e29ecf27`  |
| 1547   | Layout 3 | `8852e29ecf27`  |
| 1537   | Layout 3 | `8852e29ecf27`  |
| 1529   | Layout 3 | `8852e29ecf27`  |
| 1524   | Layout 3 | `8852e29ecf27`  |
| 1519   | Layout 3 | `8852e29ecf27`  |
| 1509   | Layout 3 | `8852e29ecf27`  |
| 1506   | Layout 3 | `8852e29ecf27`  |
| 1504   | Layout 3 | `8852e29ecf27`  |
| 1500   | Layout 3 | `8852e29ecf27`  |
| 1493   | Layout 3 | `8852e29ecf27`  |
| 1489   | Layout 3 | `8852e29ecf27`  |
| 1485   | Layout 3 | `8852e29ecf27`  |
| 1481   | Layout 3 | `8852e29ecf27`  |
| 1474   | Layout 3 | `8852e29ecf27`  |
| 1466   | Layout 3 | `8852e29ecf27`  |
| 1462   | Layout 3 | `8852e29ecf27`  |
| 1459   | Layout 3 | `8852e29ecf27`  |
| 1453   | Layout 3 | `8852e29ecf27`  |
| 1450   | Layout 3 | `8852e29ecf27`  |
| 1445   | Layout 3 | `8852e29ecf27`  |
| 1439   | Layout 3 | `8852e29ecf27`  |
| 1433   | Layout 3 | `8852e29ecf27`  |
| 1430   | Layout 3 | `8852e29ecf27`  |
| 1426   | Layout 3 | `8852e29ecf27`  |
| 1421   | Layout 3 | `8852e29ecf27`  |
| 1417   | Layout 3 | `8852e29ecf27`  |
| 1416   | Layout 3 | `8852e29ecf27`  |
| 1409   | Layout 3 | `8852e29ecf27`  |
| 1405   | Layout 3 | `8852e29ecf27`  |
| 1401   | Layout 3 | `8852e29ecf27`  |
| 1396   | Layout 3 | `8852e29ecf27`  |
| 1391   | Layout 3 | `8852e29ecf27`  |
| 1390   | Layout 3 | `8852e29ecf27`  |
| 1386   | Layout 3 | `8852e29ecf27`  |
| 1381   | Layout 3 | `8852e29ecf27`  |
| 1379   | Layout 3 | `8852e29ecf27`  |
| 1372   | Layout 3 | `8852e29ecf27`  |
| 1366   | Layout 3 | `8852e29ecf27`  |
| 1364   | Layout 3 | `8852e29ecf27`  |
| 1363   | Layout 3 | `8852e29ecf27`  |
| 1360   | Layout 3 | `8852e29ecf27`  |
| 1358   | Layout 3 | `8852e29ecf27`  |
| 1355   | Layout 3 | `8852e29ecf27`  |
| 1351   | Layout 3 | `8852e29ecf27`  |
| 1348   | Layout 3 | `8852e29ecf27`  |
| 1346   | Layout 3 | `8852e29ecf27`  |
| 1341   | Layout 3 | `8852e29ecf27`  |
| 1340   | Layout 3 | `8852e29ecf27`  |
| 1338   | Layout 2 | `8852e29ecf27`  |
| 1335   | Layout 2 | `8852e29ecf27`  |
| 1333   | Layout 2 | `8852e29ecf27`  |
| 1329   | Layout 2 | `8852e29ecf27`  |
| 1327   | Layout 2 | `8852e29ecf27`  |
| 1324   | Layout 2 | `8852e29ecf27`  |
| 1321   | Layout 2 | `8852e29ecf27`  |
| 1319   | Layout 2 | `8852e29ecf27`  |
| 1318   | Layout 2 | `8852e29ecf27`  |
| 1316   | Layout 2 | `8852e29ecf27`  |
| 1313   | Layout 2 | `8852e29ecf27`  |
| 1311   | Layout 2 | `8852e29ecf27`  |
| 1309   | Layout 2 | `8852e29ecf27`  |
| 1304   | Layout 2 | `8852e29ecf27`  |
| 1292   | Layout 2 | `8852e29ecf27`  |
| 1286   | Layout 2 | `8852e29ecf27`  |
| 1280   | Layout 2 | `8852e29ecf27`  |
| 1276   | Layout 2 | `8852e29ecf27`  |
| 1267   | Layout 2 | `8852e29ecf27`  |
| 1261   | Layout 2 | `8852e29ecf27`  |
| 1256   | Layout 2 | `8852e29ecf27`  |
| 1250   | Layout 2 | `8852e29ecf27`  |
| 1246   | Layout 2 | `8852e29ecf27`  |
| 1239   | Layout 1 | `8852e29ecf27`  |
| 1230   | No file  | `8852e29ecf27`  |
| 1226   | No file  | `8852e29ecf27`  |
| 1220   | No file  | `8852e29ecf27`  |
| 1217   | No file  | `8852e29ecf27`  |
| 1211   | No file  | `8852e29ecf27`  |
| 1210   | No file  | `8852e29ecf27`  |
| 1208   | No file  | `8852e29ecf27`  |
| 1203   | No file  | `8852e29ecf27`  |
| 1197   | No file  | `8852e29ecf27`  |
| 1194   | No file  | `8852e29ecf27`  |
| 1192   | No file  | `8852e29ecf27`  |
| 1187   | No file  | `8852e29ecf27`  |
| 1183   | No file  | `8852e29ecf27`  |
| 1177   | No file  | `8852e29ecf27`  |
| 1173   | No file  | `8852e29ecf27`  |
| 1167   | No file  | `8852e29ecf27`  |
| 1164   | No file  | `8852e29ecf27`  |
| 1156   | No file  | `8852e29ecf27`  |
| 1149   | No file  | `8852e29ecf27`  |
| 1144   | No file  | `8852e29ecf27`  |
| 1137   | No file  | `8852e29ecf27`  |
| 1132   | No file  | `8852e29ecf27`  |
| 1127   | No file  | `8852e29ecf27`  |
| 1122   | No file  | `8852e29ecf27`  |
| 1118   | No file  | `8852e29ecf27`  |
| 1114   | No file  | `8852e29ecf27`  |
| 1109   | No file  | `8852e29ecf27`  |
| 1102   | No file  | `8852e29ecf27`  |
| 1096   | No file  | `8852e29ecf27`  |
| 1088   | No file  | `8852e29ecf27`  |
| 1081   | No file  | `8852e29ecf27`  |
| 1076   | No file  | `8852e29ecf27`  |
| 1069   | No file  | `8852e29ecf27`  |
| 1064   | No file  | `8852e29ecf27`  |
| 1058   | No file  | `8852e29ecf27`  |
| 1051   | No file  | `8852e29ecf27`  |
| 1044   | No file  | `8852e29ecf27`  |
| 1036   | No file  | `8852e29ecf27`  |
| 1026   | No file  | `8852e29ecf27`  |
| 1016   | No file  | `8852e29ecf27`  |
| 1009   | No file  | `8852e29ecf27`  |
| 1005   | No file  | `8852e29ecf27`  |
| 1000   | No file  | `8852e29ecf27`  |
| 998    | No file  | `8852e29ecf27`  |
| 990    | No file  | `8852e29ecf27`  |
| 979    | No file  | `8852e29ecf27`  |
| 972    | No file  | `8852e29ecf27`  |
| 963    | No file  | `8852e29ecf27`  |
| 955    | No file  | `8852e29ecf27`  |
| 946    | No file  | `8852e29ecf27`  |
| 938    | No file  | `8852e29ecf27`  |
| 927    | No file  | `8852e29ecf27`  |
| 911    | No file  | `8852e29ecf27`  |
| 904    | No file  | `8852e29ecf27`  |
| 899    | No file  | `8852e29ecf27`  |
| 894    | No file  | `8852e29ecf27`  |
| 885    | No file  | `8852e29ecf27`  |
| 879    | No file  | `8852e29ecf27`  |
| 872    | No file  | `8852e29ecf27`  |
| 864    | No file  | `8852e29ecf27`  |
| 855    | No file  | `8852e29ecf27`  |
| 853    | No file  | `8852e29ecf27`  |
| 845    | No file  | `8852e29ecf27`  |
| 837    | No file  | `8852e29ecf27`  |
| 829    | No file  | `8852e29ecf27`  |
| 822    | No file  | `8852e29ecf27`  |
| 814    | No file  | `8852e29ecf27`  |
| 805    | No file  | `8852e29ecf27`  |
| 794    | No file  | `8852e29ecf27`  |
| 787    | No file  | `8852e29ecf27`  |
| 780    | No file  | `8852e29ecf27`  |
| 771    | No file  | `8852e29ecf27`  |
| 760    | No file  | `8852e29ecf27`  |
| 748    | No file  | `8852e29ecf27`  |
| 741    | No file  | `8852e29ecf27`  |
| 736    | No file  | `8852e29ecf27`  |
| 731    | No file  | `8852e29ecf27`  |
| 723    | No file  | `8852e29ecf27`  |
| 711    | No file  | `8852e29ecf27`  |
| 707    | No file  | `8852e29ecf27`  |
| 697    | No file  | `8852e29ecf27`  |
| 689    | No file  | `8852e29ecf27`  |
| 683    | No file  | `8852e29ecf27`  |
| 678    | No file  | `8852e29ecf27`  |
| 670    | No file  | `8852e29ecf27`  |
| 661    | No file  | `8852e29ecf27`  |
| 656    | No file  | `8852e29ecf27`  |
| 652    | No file  | `8852e29ecf27`  |
| 643    | No file  | `8852e29ecf27`  |
| 637    | No file  | `8852e29ecf27`  |
| 630    | No file  | `8852e29ecf27`  |
| 627    | No file  | `8852e29ecf27`  |
| 621    | No file  | `8852e29ecf27`  |
| 617    | No file  | `8852e29ecf27`  |
| 615    | No file  | `8852e29ecf27`  |
| 606    | No file  | `8852e29ecf27`  |
| 599    | No file  | `8852e29ecf27`  |
| 592    | No file  | `8852e29ecf27`  |
| 586    | No file  | `8852e29ecf27`  |
| 577    | No file  | `8852e29ecf27`  |
| 569    | No file  | `8852e29ecf27`  |
| 561    | No file  | `8852e29ecf27`  |
| 554    | No file  | `8852e29ecf27`  |
| 542    | No file  | `8852e29ecf27`  |
| 532    | No file  | `8852e29ecf27`  |
| 531    | No file  | `8852e29ecf27`  |
| 526    | No file  | `8852e29ecf27`  |
| 521    | No file  | `8852e29ecf27`  |
| 517    | No file  | `8852e29ecf27`  |
| 510    | No file  | `8852e29ecf27`  |
| 508    | No file  | `8852e29ecf27`  |
| 504    | No file  | `8852e29ecf27`  |
| 497    | No file  | `8852e29ecf27`  |
| 491    | No file  | `8852e29ecf27`  |
| 485    | No file  | `8852e29ecf27`  |
| 478    | No file  | `8852e29ecf27`  |
| 472    | No file  | `8852e29ecf27`  |
| 466    | No file  | `8852e29ecf27`  |
| 457    | No file  | `8852e29ecf27`  |
| 452    | No file  | `8852e29ecf27`  |
| 449    | No file  | `8852e29ecf27`  |
| 435    | No file  | `8852e29ecf27`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                 |
| --------------------- | -------- | -------------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Name (LOC type `6`, `str_id4=0`) and title (`str_id4=1`) per character; without one the Korean `characterstatic.dbss` name and title show |
| `stringtable.bss`     | Optional | Key hashes of the First Mate skill texts (`LUA_CAPTAIN_SAILOR_PRESET_SKILL_DESC_*`, LOC type `37`) |

All multi-byte values are little-endian.

## Layout 8

Client 3561 widened `character_id`, a character key, to a u32.

### File Layout

| Offset                 | Type                             | Field                         | Notes                                                            |
| ---------------------- | -------------------------------- | ----------------------------- | ---------------------------------------------------------------- |
| `+0x00`                | char[4]                          | magic                         | `PABR`                                                           |
| `+0x04`                | u32                              | sailor_count                  | Rows in the sailor list; observed `230` (23 sailors x 10 levels) |
| `+0x08`                | Employee Row[sailor_count]       | sailor_rows                   | Employee Row, `category` `0`                                          |
| `sailor_rows+0x00`     | u32                              | first_mate_count              | Rows in the First Mate list; observed `6`                        |
| `sailor_rows+0x04`     | Employee Row[first_mate_count]   | first_mate_rows               | Employee Row, `category` `1`, level `1` only                          |
| `first_mate_rows+0x00` | i64 | loyal_reduce_cycle | `5` on every client |
| `first_mate_rows+0x08` | i64 | escape_cycle | `5` on every client |
| `first_mate_rows+0x10` | u32 | escape_rate | `300000` on every client |
| `first_mate_rows+0x14` | i64 | maxest_for_family_employee | `1` on every client |
| `first_mate_rows+0x1C` | i64 | employee_add_slot_max | See Sailor Options |
| `first_mate_rows+0x24` | u32 | voyage_level_loyalty | `1000` on every client |
| `first_mate_rows+0x28` | u32 | unknown_first_mate_rows_28 | `5000` on client 3561 |
| `first_mate_rows+0x2C` | u32 | unknown_first_mate_rows_2c | `2` on client 3561 |
| `first_mate_rows+0x30` | u32 | unknown_first_mate_rows_30 | `10000` on client 3561 |
| `first_mate_rows+0x34` | u32 | unknown_first_mate_rows_34 | `3` on client 3561 |
| `first_mate_rows+0x38` | u32 | unknown_first_mate_rows_38 | `10` on client 3561 |
| `first_mate_rows+0x3C` | u32 | unknown_first_mate_rows_3c | `180` on client 3561 |
| `first_mate_rows+0x40` | String Table                     | string_table                  | Counted icon paths, the shared PABR tail                         |
| `string_table+0x00`    | u32                              | table_start                   | String table offset                                              |
| `string_table+0x04`    | u32                              | zero                          | `0`                                                              |

The string table is the same tail as in `npcsimply.bss` and `exploration.bss`: `u32 count`, then per entry `u8 is_wide`, `u32 byte_length` and the text (UTF-16LE when wide). All 29 observed entries are wide icon paths such as `Icon/New_Icon/11_Employee/Employee_59228.dds`. The parser checks that the two lists, the sailor options and the six u32 after them end exactly where the trailer says the string table starts.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of entries   |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries |

### Employee Row (132 bytes)

| Offset  | Type          | Field          | Notes                                                                 |
| ------- | ------------- | -------------- | --------------------------------------------------------------------- |
| `+0x00` | u8            | category       | `0` Sailor, `1` First Mate, see Category                              |
| `+0x01` | u16           | level          | `1` to `10` for sailors, `1` for First Mates                          |
| `+0x03` | u16           | employee_key   | Sailor type, `1` to `29`; with `level` the row key                    |
| `+0x05` | Ability[19]   | abilities      | Ability slots: type, value. See Abilities                             |
| `+0x64` | u32           | weight         | Weight in 1/10,000 LT (`2,000,000` = 200 LT), same at every level     |
| `+0x68` | u32           | cabin_cost     | Cabin Cost, `3` to `13` for sailors, `0` for First Mates              |
| `+0x6C` | u32           | appetite       | Appetite, `80`, `100`, `120` or `150`, same at every level            |
| `+0x70` | u32           | loyalism       | Condition (max), grows with level (sailor 23: `46` at level 1 to `100` at level 10) |
| `+0x74` | u32           | loyal_reduce_tick | `5` on every row of every client                                   |
| `+0x78` | u32           | icon_index     | Zero-based index into the string table                                |
| `+0x7C` | u32           | character_id   | Character key: LOC type 6 name/title, and the portrait file name      |
| `+0x80` | u32           | action_index   | Equals `employee_key` on every row of every client that has it        |

The client Lua reads a sailor's key through `getEmployeeKey()`, and that key object answers `getLevel()`, so `employee_key` and `level` together are the client's employee key.

### Ability (5 bytes)

Each of the 19 slots is `u8 type` followed by `u32 value`.

| Offset  | Type | Field | Notes                    |
| ------- | ---- | ----- | ------------------------ |
| `+0x00` | u8   | type  | Ability type, see Abilities |
| `+0x01` | u32  | value | The type's value         |

## Layout 7

`character_id` is a u16.

### Employee Row (130 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | category | |
| `+0x01` | u16 | level | |
| `+0x03` | u16 | employee_key | |
| `+0x05` | Ability[19] | abilities | |
| `+0x64` | u32 | weight | |
| `+0x68` | u32 | cabin_cost | |
| `+0x6C` | u32 | appetite | |
| `+0x70` | u32 | loyalism | |
| `+0x74` | u32 | loyal_reduce_tick | |
| `+0x78` | u32 | icon_index | |
| `+0x7C` | u16 | character_id | |
| `+0x7E` | u32 | action_index | |

## Layout 6

Without `unknown_first_mate_rows_3c`.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | |
| `+0x04` | u32 | sailor_count | |
| `+0x08` | Employee Row[sailor_count] | sailor_rows | |
| `sailor_rows+0x00` | u32 | first_mate_count | |
| `sailor_rows+0x04` | Employee Row[first_mate_count] | first_mate_rows | |
| `first_mate_rows+0x00` | i64 | loyal_reduce_cycle | |
| `first_mate_rows+0x08` | i64 | escape_cycle | |
| `first_mate_rows+0x10` | u32 | escape_rate | |
| `first_mate_rows+0x14` | i64 | maxest_for_family_employee | |
| `first_mate_rows+0x1C` | i64 | employee_add_slot_max | |
| `first_mate_rows+0x24` | u32 | voyage_level_loyalty | |
| `first_mate_rows+0x28` | u32 | unknown_first_mate_rows_28 |  |
| `first_mate_rows+0x2C` | u32 | unknown_first_mate_rows_2c |  |
| `first_mate_rows+0x30` | u32 | unknown_first_mate_rows_30 |  |
| `first_mate_rows+0x34` | u32 | unknown_first_mate_rows_34 |  |
| `first_mate_rows+0x38` | u32 | unknown_first_mate_rows_38 |  |
| `first_mate_rows+0x3C` | String Table | string_table | |
| `string_table+0x00` | u32 | table_start | |
| `string_table+0x04` | u32 | zero | |

## Layout 5

Without `unknown_first_mate_rows_38`.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | |
| `+0x04` | u32 | sailor_count | |
| `+0x08` | Employee Row[sailor_count] | sailor_rows | |
| `sailor_rows+0x00` | u32 | first_mate_count | |
| `sailor_rows+0x04` | Employee Row[first_mate_count] | first_mate_rows | |
| `first_mate_rows+0x00` | i64 | loyal_reduce_cycle | |
| `first_mate_rows+0x08` | i64 | escape_cycle | |
| `first_mate_rows+0x10` | u32 | escape_rate | |
| `first_mate_rows+0x14` | i64 | maxest_for_family_employee | |
| `first_mate_rows+0x1C` | i64 | employee_add_slot_max | |
| `first_mate_rows+0x24` | u32 | voyage_level_loyalty | |
| `first_mate_rows+0x28` | u32 | unknown_first_mate_rows_28 |  |
| `first_mate_rows+0x2C` | u32 | unknown_first_mate_rows_2c |  |
| `first_mate_rows+0x30` | u32 | unknown_first_mate_rows_30 |  |
| `first_mate_rows+0x34` | u32 | unknown_first_mate_rows_34 |  |
| `first_mate_rows+0x38` | String Table | string_table | |
| `string_table+0x00` | u32 | table_start | |
| `string_table+0x04` | u32 | zero | |

## Layout 4

The options end with `voyage_level_loyalty`. Client 2743 is the first with
the First Mate list and 19 ability slots.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | |
| `+0x04` | u32 | sailor_count | |
| `+0x08` | Employee Row[sailor_count] | sailor_rows | |
| `sailor_rows+0x00` | u32 | first_mate_count | |
| `sailor_rows+0x04` | Employee Row[first_mate_count] | first_mate_rows | |
| `first_mate_rows+0x00` | i64 | loyal_reduce_cycle | |
| `first_mate_rows+0x08` | i64 | escape_cycle | |
| `first_mate_rows+0x10` | u32 | escape_rate | |
| `first_mate_rows+0x14` | i64 | maxest_for_family_employee | |
| `first_mate_rows+0x1C` | i64 | employee_add_slot_max | |
| `first_mate_rows+0x24` | u32 | voyage_level_loyalty | |
| `first_mate_rows+0x28` | String Table | string_table | |
| `string_table+0x00` | u32 | table_start | |
| `string_table+0x04` | u32 | zero | |

## Layout 3

A row holds 17 ability slots, and the file has no First Mate list.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | |
| `+0x04` | u32 | sailor_count | `210` up to client 1363 (21 sailors), `230` on client 1784 |
| `+0x08` | Employee Row[sailor_count] | sailor_rows | |
| `sailor_rows+0x00` | i64 | loyal_reduce_cycle | |
| `sailor_rows+0x08` | i64 | escape_cycle | |
| `sailor_rows+0x10` | u32 | escape_rate | |
| `sailor_rows+0x14` | i64 | maxest_for_family_employee | |
| `sailor_rows+0x1C` | i64 | employee_add_slot_max | |
| `sailor_rows+0x24` | u32 | voyage_level_loyalty | |
| `sailor_rows+0x28` | String Table | string_table | |
| `string_table+0x00` | u32 | table_start | |
| `string_table+0x04` | u32 | zero | |

### Employee Row (120 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | category | |
| `+0x01` | u16 | level | |
| `+0x03` | u16 | employee_key | |
| `+0x05` | Ability[17] | abilities | |
| `+0x5A` | u32 | weight | |
| `+0x5E` | u32 | cabin_cost | |
| `+0x62` | u32 | appetite | |
| `+0x66` | u32 | loyalism | |
| `+0x6A` | u32 | loyal_reduce_tick | |
| `+0x6E` | u32 | icon_index | |
| `+0x72` | u16 | character_id | |
| `+0x74` | u32 | action_index | |

## Layout 2

A row holds 15 ability slots.

### Employee Row (110 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | category | |
| `+0x01` | u16 | level | |
| `+0x03` | u16 | employee_key | |
| `+0x05` | Ability[15] | abilities | |
| `+0x50` | u32 | weight | |
| `+0x54` | u32 | cabin_cost | |
| `+0x58` | u32 | appetite | |
| `+0x5C` | u32 | loyalism | |
| `+0x60` | u32 | loyal_reduce_tick | |
| `+0x64` | u32 | icon_index | |
| `+0x68` | u16 | character_id | |
| `+0x6A` | u32 | action_index | |

## Layout 1

A row has no `action_index`.

### Employee Row (106 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | category | |
| `+0x01` | u16 | level | |
| `+0x03` | u16 | employee_key | |
| `+0x05` | Ability[15] | abilities | |
| `+0x50` | u32 | weight | |
| `+0x54` | u32 | cabin_cost | |
| `+0x58` | u32 | appetite | |
| `+0x5C` | u32 | loyalism | |
| `+0x60` | u32 | loyal_reduce_tick | |
| `+0x64` | u32 | icon_index | |
| `+0x68` | u16 | character_id | |

## Abilities

Every observed row has the same types in the same slots:

```text
slot: 0 1 2 3 4  5 6 7 8 9 10 11 12 13 14 15 16 17 18
type: 0 1 2 3 19 4 6 7 8 9 5  19 19 13 14 15 16 17 18
```

Type `19` fills three slots and is always `0`. It is one past the highest type in use and reads as unused. Layout 3 has slots 0 to 16 with `17` in the unused ones. Layouts 1 and 2 have slots 0 to 14, where the unused type `13` (`17` on client 1338) also fills slots 13 and 14. Types `10` to `12` never appear. The table shows only non-zero slots, as `type: value`.

Observed use of each type:

| Type     | Rows with a value                                  | Meaning                                                                 |
| -------- | -------------------------------------------------- | ----------------------------------------------------------------------- |
| `0`-`5`  | none                                               | Unknown; the four resists are candidates                                |
| `6`      | every sailor, `2,000` to `20,000`                  | Endurance (ship Speed); never set on First Mates                        |
| `7`      | every sailor, `2,000` to `16,000`                  | Wits (Acceleration)                                                     |
| `8`      | every sailor, `2,000` to `40,000`                  | Awareness (Turn)                                                        |
| `9`      | every sailor, `2,000` to `40,000`                  | Strength (Brake)                                                        |
| `13`     | none                                               | Patience (cannon reload time); no sailor has it                         |
| `14`     | sailors 5, 8, 15 and 20                            | Focus (cannon accuracy)                                                 |
| `15`     | sailors 5, 8, 15 and 20                            | Force (cannon range)                                                    |
| `16`     | sailors 5, 8, 15 and 20                            | Vision (cannon angle)                                                   |
| `17`     | First Mate Cleia (`62167`), `100,000`              | Parley reduction for bartering, per million: 10%                        |
| `18`     | First Mate Tranan Underfoe (`62168`), `1`          | Ship auto-repair, a flag                                                |

The labels are the Manage Sailors window's (English client), in its order: Endurance, Wits, Awareness, Strength, then the cannon stats Patience, Focus, Force and Vision. Types `6` to `9` and `13` to `16` follow that order. The window Lua fills them from `_speed`, `_accel`, `_turning`, `_break`, `_cannonCoolTime`, `_cannonAccuracy`, `_cannonMaxLength` and `_cannonMaxAngle`, in that order, which gives the cannon stats their meaning. The client keys confirm the order: `PANEL_SAILORMANAGER_SPEED` reads Endurance, `_ACCELATION` Wits, `_CORNERING` Awareness and `_BRAKING` Strength. Type `13` is read as Patience from its place in that order only, since no row sets it. Condition is `PANEL_SAILORMANAGER_LOYALTY` (the Lua reads it through `getMaxLoyalty()`); the window shows it as a bar, `80 / 80`.

The sailor Lua (`panel_window_sailorpresetmanager_all`) picks the First Mate skill text by character key: `62167` shows `LUA_CAPTAIN_SAILOR_PRESET_SKILL_DESC_02` "-10% Parley required for Bartering", `62168` shows `_03` "Auto-repairs ship (requires materials in ship's inventory)" and `62169` (Proix) shows `_01` "Use a slightly improved BreezySail". Cleia's `17: 100000` is that 10%, and Tranan's `18: 1` the switch; Proix has no ability value, so the improved skill lives elsewhere.

The same Lua shows each ship stat as `value x 0.0001` with one decimal and a `%` sign (`string.format("%.1f", _speed * 0.0001) .. "%"`), so a `16000` speed value reads `1.6%`.

## Sailor Options

The six values after the last list are the columns of the `Employee_Option`
sheet. `employee_add_slot_max` is the only one that changed between clients:

| Clients      | employee_add_slot_max |
| ------------ | --------------------- |
| 1239 to 1341 | `9`                   |
| 1346 to 2235 | `19`                  |
| 2243 to 2308 | `39`                  |
| 2313 to 2825 | `49`                  |
| 2834 to 3561 | `59`                  |

The name fits the sailor slots a player can add ("Permanently adds 1 slot to
your maximum sailor count.").

## Field Names

The names were checked in the game code of client 1784, whose loaders read
the sheets `Employee_Table` and `Employee_Option`. In the version 1784
server datasheets, all 230 rows of `Employee_Table` match the file by `Type`
and `Level`.

| Field             | Column            |
| ----------------- | ----------------- |
| category          | `Category`        |
| employee_key      | `Type`            |
| weight            | `Weight`          |
| cabin_cost        | `Cost`            |
| appetite          | `FoodConsume`     |
| loyalism          | `Loyalism`        |
| loyal_reduce_tick | `LoyalReduceTick` |
| icon_index        | `EmployeeIcon`    |
| character_id      | `CharacterKey`    |
| action_index      | `ActionIndex`     |

`Employee_Option` has one row with `LoyalReduceCycle` `5`, `EscapeCycle` `5`,
`EscapeRate` `300000`, `MaxestForFamilyEmployee` `1`, `EmployeeAddSlotMax`
`19` and `VoyageLevelLoyalty` `1000`, the values of the client 1784 file. Its
seventh column, `EmployeeSuccessMaxRate`, is not in the file. The game shows
`loyalism` as Condition.

## Category

`category` is `0` on all 230 rows of the first list and `1` on all 6 rows of the second. The second list holds exactly the characters whose LOC title is `<First Mate>` (`62167` to `62169`; `62170` to `62172` have no LOC name yet), and the Lua compares its getter `getJob()` with `__eEmployeeJob_ViceCaptain` to mark First Mates. The labels follow the client's `PANEL_SAILORMANAGER_VICECAPTAIN` ("First Mate").

## Reference Rows

| Sailor ID | Level | Character ID | Name            | Title            | Role       | Icon                  |
| --------- | ----- | ------------ | --------------- | ---------------- | ---------- | --------------------- |
| `1`       | 1     | `59053`      | Sailor          | `<Ambitious>`    | Sailor     | `Employee_59053.dds`  |
| `21`      | 1     | `59101`      | Arkahn          | `<Prepared>`     | Sailor     | `Employee_59101.dds`  |
| `23`      | 1     | `59228`      | Pacuna          | `<Always Happy>` | Sailor     | `Employee_59228.dds`  |
| `24`      | 1     | `62167`      | Cleia           | `<First Mate>`   | First Mate | `Employee_62167.dds`  |
| `25`      | 1     | `62168`      | Tranan Underfoe | `<First Mate>`   | First Mate | `Employee_62168.dds`  |

Sailors `1` to `20` share the LOC name "Sailor"; their title is the sailor type the Sailor Preset filter lists (`LUA_SAILOR_PRESET_CATEGORY_FILTER_01` "Ambitious" and on).

## Notes

- Observed decompressed size is `33,465` bytes (client 3458).
- The sailor list runs level by level: all 23 sailors at level 1, then all at level 2, up to level 10. Inside a level the order is keys `23` down to `8`, then `1` to `7`; from level 5 on, key `7` comes right after `8`.
- `icon_index` runs `0` to `28` in the order of the string table, and every icon file is named after the row's character: `Employee_<character_id>.dds` under `ui_texture/icon/new_icon/11_employee/`.
- Ability values do not change with level on any row. Only `loyalism` does.
- `employee_key` is not an `employeename.dbss` ID: those 60 names are given names, and nothing ties name `1` (Philav) to sailor `1`.
- The Manage Sailors window reads, besides the ship stats, `getCost()` (Cabin Cost), `getFoodConsume()` (Appetite), `getBodyWeight()` (Weight, formatted by `makeWeightString`), `getMaxLoyalty()` (Condition) and the four resist values (`Resist_Food`, `Resist_Loyalty`, `Resist_OceanCurrent`, `Resist_WindDirection`). The resists are the candidates for the zero ability types.
- Checked in game (2026-10-06):
  - Pacuna (`23`) at level 1: Condition 46, Appetite 80, Cabin Cost 5, Weight 100 LT, Endurance 0.5%, Wits 0.5%, Awareness 0.2%, Strength 0.2%, every cannon stat 0.0%. Her row: `loyalism 46`, `appetite 80`, `cabin_cost 5`, `weight 1,000,000`, `6: 5000, 7: 5000, 8: 2000, 9: 2000`.
  - Level 6 Confident (`9`) and Treasure-Seeking (`7`) sailors: Condition 110, Appetite 100, Cabin Cost 5, Weight 300 LT, as their level 6 rows read. Their ship stats are the level 1 base plus the `employeeexp.bss` growth rolls (see that doc), so the ability values here are base values.
  - Quick Sailor (`5`) at level 1: Condition 80, Appetite 100, Cabin Cost 10, Weight 250 LT, Endurance 0.2%, Wits 1.5%, Awareness 0.2%, Strength 0.2%, Patience 0.0%, Focus 0.2%, Force 2.0%, Vision 6.0%. Its row: `6: 2000, 7: 15000, 8: 2000, 9: 2000, 14: 2000, 15: 20000, 16: 60000`, which names `14` to `16`.
- The ship stats, Weight, Cabin Cost and Appetite also match the sailor table in GrumpyG's [BDO Sailors Guide](https://grumpygreen.cricket/bdo-sailors-guide/), which lists each plain sailor by title. All 20 match on Speed, Acceleration, Turn, Brake, Weight and Cabin Cost; Appetite matches on 19; the guide gives Treasure-Seeking (`7`) 110, but the game shows 100, as this file does. The guide's titles map to keys as: Ambitious `1`, Diligent `2`, Innocent `3`, Enamored `4`, Quick `5`, Calculating `6`, Treasure-Seeking `7`, Realistic `8`, Confident `9`, Tenacious `10`, Honest `11`, Tough `12`, Strong `13`, Experienced `14`, Curious `15`, Dreaming of a Full Haul `16`, Powerful `17`, Born-in-the-Sea `18`, Smart `19`, Quick-Witted `20`.

## Open Questions

### The Six Values After the Options

`unknown_first_mate_rows_28` to `unknown_first_mate_rows_3c` hold `5000, 2,
10000, 3, 10, 180` on client 3561. The first four came with client 2825, `10`
with client 2872 and `180` with client 2882, and none has changed since. They
may be newer columns of the `Employee_Option` sheet. The sheet of client 1784
predates them, and no reader in the sailor Lua points at them.
