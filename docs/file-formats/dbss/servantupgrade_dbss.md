# `servantupgrade.dbss` Format

## Purpose

Ship upgrade recipes: for each ship that can be upgraded, the ships it can
become, with the four equipped gear pieces (and their enhancement level)
the upgrade takes and up to ten material stacks. On client 3474 the file has
13 upgrades from 8 ships, such as Bartali Sailboat (31053) to Epheria
Sailboat (31001) and Epheria Caravel (31048) to Epheria Carrack: Advance
(31054).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes | Records                       | Row bytes |
| ------ | -------------- | --------------------------- | ----- | ----------------------------- | --------- |
| 2      | 3561 and later | `servantupgrade.dbss`       | 2,324 | 8 Group, 13 Upgrade, 182 Item | 12        |
| 2      | 3561 and later | `servantupgradeoffset.dbss` | 224   | 13 Offset Row, 8 Offset Group | 12        |
| 1      | 1346 to 3537   | `servantupgrade.dbss`       | 2,272 | 182 Item, 13 Upgrade, 8 Group | 12        |
| 1      | 1346 to 3537   | `servantupgradeoffset.dbss` | 182   | 13 Offset Row, 8 Offset Group | 10        |

| Layout | File                        | Known            | Unknown    |
| ------ | --------------------------- | ---------------- | ---------- |
| 2      | `servantupgrade.dbss`       | 2,324 B (100.0%) | 0 B (0.0%) |
| 2      | `servantupgradeoffset.dbss` | 224 B (100.0%)   | 0 B (0.0%) |
| 1      | `servantupgrade.dbss`       | 2,272 B (100.0%) | 0 B (0.0%) |
| 1      | `servantupgradeoffset.dbss` | 182 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `5af16cbc3d5a`  |
| 3561   | Layout 2             | `5af16cbc3d5a`  |
| 3537   | Layout 1             | `5af16cbc3d5a`  |
| 3483   | Layout 1             | `5af16cbc3d5a`  |
| 3482   | Layout 1             | `5af16cbc3d5a`  |
| 3474   | Layout 1             | `5af16cbc3d5a`  |
| 3473   | Layout 1             | `5af16cbc3d5a`  |
| 3464   | Layout 1             | `5af16cbc3d5a`  |
| 3458   | Layout 1             | `5af16cbc3d5a`  |
| 3454   | Layout 1             | `5af16cbc3d5a`  |
| 3444   | Layout 1             | `5af16cbc3d5a`  |
| 3435   | Layout 1             | `5af16cbc3d5a`  |
| 3426   | Layout 1             | `5af16cbc3d5a`  |
| 3418   | Layout 1             | `5af16cbc3d5a`  |
| 3412   | Layout 1             | `5af16cbc3d5a`  |
| 3402   | Layout 1             | `5af16cbc3d5a`  |
| 3396   | Layout 1             | `5af16cbc3d5a`  |
| 3387   | Layout 1             | `5af16cbc3d5a`  |
| 3381   | Layout 1             | `5af16cbc3d5a`  |
| 3373   | Layout 1             | `5af16cbc3d5a`  |
| 3364   | Layout 1             | `5af16cbc3d5a`  |
| 3356   | Layout 1             | `5af16cbc3d5a`  |
| 3349   | Layout 1             | `5af16cbc3d5a`  |
| 3342   | Layout 1             | `5af16cbc3d5a`  |
| 3335   | Layout 1             | `5af16cbc3d5a`  |
| 3326   | Layout 1             | `5af16cbc3d5a`  |
| 3321   | Layout 1             | `5af16cbc3d5a`  |
| 3314   | Layout 1             | `5af16cbc3d5a`  |
| 3303   | Layout 1             | `5af16cbc3d5a`  |
| 3302   | Layout 1             | `5af16cbc3d5a`  |
| 3293   | Layout 1             | `5af16cbc3d5a`  |
| 3283   | Layout 1             | `5af16cbc3d5a`  |
| 3275   | Layout 1             | `5af16cbc3d5a`  |
| 3267   | Layout 1             | `5af16cbc3d5a`  |
| 3258   | Layout 1             | `5af16cbc3d5a`  |
| 3251   | Layout 1             | `5af16cbc3d5a`  |
| 3242   | Layout 1             | `5af16cbc3d5a`  |
| 3235   | Layout 1             | `5af16cbc3d5a`  |
| 3229   | Layout 1             | `5af16cbc3d5a`  |
| 3212   | Layout 1             | `5af16cbc3d5a`  |
| 3203   | Layout 1             | `5af16cbc3d5a`  |
| 3193   | Layout 1             | `5af16cbc3d5a`  |
| 3186   | Layout 1             | `5af16cbc3d5a`  |
| 3177   | Layout 1             | `5af16cbc3d5a`  |
| 3169   | Layout 1             | `5af16cbc3d5a`  |
| 3158   | Layout 1             | `5af16cbc3d5a`  |
| 3151   | Layout 1             | `5af16cbc3d5a`  |
| 3144   | Layout 1             | `5af16cbc3d5a`  |
| 3133   | Layout 1             | `5af16cbc3d5a`  |
| 3125   | Layout 1             | `5af16cbc3d5a`  |
| 3118   | Layout 1             | `5af16cbc3d5a`  |
| 3111   | Layout 1             | `5af16cbc3d5a`  |
| 3103   | Layout 1             | `5af16cbc3d5a`  |
| 3095   | Layout 1             | `5af16cbc3d5a`  |
| 3086   | Layout 1             | `5af16cbc3d5a`  |
| 3072   | Layout 1             | `5af16cbc3d5a`  |
| 3062   | Layout 1             | `5af16cbc3d5a`  |
| 3052   | Layout 1             | `5af16cbc3d5a`  |
| 3045   | Layout 1             | `5af16cbc3d5a`  |
| 3037   | Layout 1             | `5af16cbc3d5a`  |
| 3030   | Layout 1             | `5af16cbc3d5a`  |
| 3021   | Layout 1             | `5af16cbc3d5a`  |
| 3012   | Layout 1             | `5af16cbc3d5a`  |
| 3002   | Layout 1             | `5af16cbc3d5a`  |
| 2995   | Layout 1             | `5af16cbc3d5a`  |
| 2987   | Layout 1             | `5af16cbc3d5a`  |
| 2978   | Layout 1             | `5af16cbc3d5a`  |
| 2970   | Layout 1             | `5af16cbc3d5a`  |
| 2959   | Layout 1             | `5af16cbc3d5a`  |
| 2951   | Layout 1             | `5af16cbc3d5a`  |
| 2942   | Layout 1             | `5af16cbc3d5a`  |
| 2935   | Layout 1             | `5af16cbc3d5a`  |
| 2932   | Layout 1             | `5af16cbc3d5a`  |
| 2923   | Layout 1             | `5af16cbc3d5a`  |
| 2919   | Layout 1             | `5af16cbc3d5a`  |
| 2907   | Layout 1             | `5af16cbc3d5a`  |
| 2900   | Layout 1             | `5af16cbc3d5a`  |
| 2891   | Layout 1             | `5af16cbc3d5a`  |
| 2882   | Layout 1             | `5af16cbc3d5a`  |
| 2872   | Layout 1             | `5af16cbc3d5a`  |
| 2863   | Layout 1             | `5af16cbc3d5a`  |
| 2855   | Layout 1             | `5af16cbc3d5a`  |
| 2849   | Layout 1             | `5af16cbc3d5a`  |
| 2844   | Layout 1             | `5af16cbc3d5a`  |
| 2834   | Layout 1             | `5af16cbc3d5a`  |
| 2825   | Layout 1             | `5af16cbc3d5a`  |
| 2819   | Layout 1             | `5af16cbc3d5a`  |
| 2811   | Layout 1             | `5af16cbc3d5a`  |
| 2803   | Layout 1             | `5af16cbc3d5a`  |
| 2794   | Layout 1             | `5af16cbc3d5a`  |
| 2783   | Layout 1             | `5af16cbc3d5a`  |
| 2774   | Layout 1             | `5af16cbc3d5a`  |
| 2765   | Layout 1             | `5af16cbc3d5a`  |
| 2756   | Layout 1             | `5af16cbc3d5a`  |
| 2750   | Layout 1             | `5af16cbc3d5a`  |
| 2743   | Layout 1             | `5af16cbc3d5a`  |
| 2736   | Layout 1             | `5af16cbc3d5a`  |
| 2726   | Layout 1             | `5af16cbc3d5a`  |
| 2717   | Layout 1             | `5af16cbc3d5a`  |
| 2709   | Layout 1             | `5af16cbc3d5a`  |
| 2703   | Layout 1             | `5af16cbc3d5a`  |
| 2695   | Layout 1             | `5af16cbc3d5a`  |
| 2684   | Layout 1             | `5af16cbc3d5a`  |
| 2672   | Layout 1             | `5af16cbc3d5a`  |
| 2665   | Layout 1             | `5af16cbc3d5a`  |
| 2657   | Layout 1             | `5af16cbc3d5a`  |
| 2649   | Layout 1             | `5af16cbc3d5a`  |
| 2644   | Layout 1             | `5af16cbc3d5a`  |
| 2637   | Layout 1             | `5af16cbc3d5a`  |
| 2629   | Layout 1             | `5af16cbc3d5a`  |
| 2619   | Layout 1             | `5af16cbc3d5a`  |
| 2612   | Layout 1             | `5af16cbc3d5a`  |
| 2606   | Layout 1             | `5af16cbc3d5a`  |
| 2602   | Layout 1             | `5af16cbc3d5a`  |
| 2601   | Layout 1             | `5af16cbc3d5a`  |
| 2592   | Layout 1             | `5af16cbc3d5a`  |
| 2583   | Layout 1             | `5af16cbc3d5a`  |
| 2575   | Layout 1             | `5af16cbc3d5a`  |
| 2567   | Layout 1             | `5af16cbc3d5a`  |
| 2560   | Layout 1             | `5af16cbc3d5a`  |
| 2553   | Layout 1             | `5af16cbc3d5a`  |
| 2545   | Layout 1             | `5af16cbc3d5a`  |
| 2538   | Layout 1             | `5af16cbc3d5a`  |
| 2529   | Layout 1             | `5af16cbc3d5a`  |
| 2519   | Layout 1             | `5af16cbc3d5a`  |
| 2513   | Layout 1             | `5af16cbc3d5a`  |
| 2510   | Layout 1             | `5af16cbc3d5a`  |
| 2507   | Layout 1             | `5af16cbc3d5a`  |
| 2503   | Layout 1             | `5af16cbc3d5a`  |
| 2498   | Layout 1             | `5af16cbc3d5a`  |
| 2492   | Layout 1             | `5af16cbc3d5a`  |
| 2487   | Layout 1             | `5af16cbc3d5a`  |
| 2480   | Layout 1             | `5af16cbc3d5a`  |
| 2474   | Layout 1             | `5af16cbc3d5a`  |
| 2468   | Layout 1             | `5af16cbc3d5a`  |
| 2460   | Layout 1             | `5af16cbc3d5a`  |
| 2453   | Layout 1             | `5af16cbc3d5a`  |
| 2444   | Layout 1             | `5af16cbc3d5a`  |
| 2438   | Layout 1             | `5af16cbc3d5a`  |
| 2434   | Layout 1             | `5af16cbc3d5a`  |
| 2429   | Layout 1             | `5af16cbc3d5a`  |
| 2421   | Layout 1             | `5af16cbc3d5a`  |
| 2414   | Layout 1             | `5af16cbc3d5a`  |
| 2407   | Layout 1             | `5af16cbc3d5a`  |
| 2401   | Layout 1             | `5af16cbc3d5a`  |
| 2397   | Layout 1             | `5af16cbc3d5a`  |
| 2393   | Layout 1             | `5af16cbc3d5a`  |
| 2384   | Layout 1             | `5af16cbc3d5a`  |
| 2378   | Layout 1             | `5af16cbc3d5a`  |
| 2372   | Layout 1             | `5af16cbc3d5a`  |
| 2358   | Layout 1             | `5af16cbc3d5a`  |
| 2352   | Layout 1             | `5af16cbc3d5a`  |
| 2347   | Layout 1             | `5af16cbc3d5a`  |
| 2343   | Layout 1             | `5af16cbc3d5a`  |
| 2335   | Layout 1             | `5af16cbc3d5a`  |
| 2327   | Layout 1             | `5af16cbc3d5a`  |
| 2324   | Layout 1             | `5af16cbc3d5a`  |
| 2319   | Layout 1             | `5af16cbc3d5a`  |
| 2313   | Layout 1             | `5af16cbc3d5a`  |
| 2308   | Layout 1             | `5af16cbc3d5a`  |
| 2302   | Layout 1             | `5af16cbc3d5a`  |
| 2295   | Layout 1             | `5af16cbc3d5a`  |
| 2290   | Layout 1             | `5af16cbc3d5a`  |
| 2284   | Layout 1             | `5af16cbc3d5a`  |
| 2276   | Layout 1             | `5af16cbc3d5a`  |
| 2269   | Layout 1             | `5af16cbc3d5a`  |
| 2259   | Layout 1             | `5af16cbc3d5a`  |
| 2250   | Layout 1             | `5af16cbc3d5a`  |
| 2243   | Layout 1             | `5af16cbc3d5a`  |
| 2235   | Layout 1             | `5af16cbc3d5a`  |
| 2229   | Layout 1             | `5af16cbc3d5a`  |
| 2224   | Layout 1             | `5af16cbc3d5a`  |
| 2218   | Layout 1             | `5af16cbc3d5a`  |
| 2215   | Layout 1             | `5af16cbc3d5a`  |
| 2207   | Layout 1             | `5af16cbc3d5a`  |
| 2203   | Layout 1             | `5af16cbc3d5a`  |
| 2196   | Layout 1             | `5af16cbc3d5a`  |
| 2192   | Layout 1             | `5af16cbc3d5a`  |
| 2189   | Layout 1             | `5af16cbc3d5a`  |
| 2183   | Layout 1             | `5af16cbc3d5a`  |
| 2179   | Layout 1             | `5af16cbc3d5a`  |
| 2171   | Layout 1             | `5af16cbc3d5a`  |
| 2163   | Layout 1             | `5af16cbc3d5a`  |
| 2156   | Layout 1             | `5af16cbc3d5a`  |
| 2151   | Layout 1             | `5af16cbc3d5a`  |
| 2147   | Layout 1             | `5af16cbc3d5a`  |
| 2142   | Layout 1             | `5af16cbc3d5a`  |
| 2138   | Layout 1             | `5af16cbc3d5a`  |
| 2134   | Layout 1             | `5af16cbc3d5a`  |
| 2130   | Layout 1             | `5af16cbc3d5a`  |
| 2122   | Layout 1             | `5af16cbc3d5a`  |
| 2107   | Layout 1             | `5af16cbc3d5a`  |
| 2098   | Layout 1             | `5af16cbc3d5a`  |
| 2089   | Layout 1             | `5af16cbc3d5a`  |
| 2081   | Layout 1             | `5af16cbc3d5a`  |
| 2073   | Layout 1             | `5af16cbc3d5a`  |
| 2067   | Layout 1             | `5af16cbc3d5a`  |
| 2063   | Layout 1             | `5af16cbc3d5a`  |
| 2059   | Layout 1             | `5af16cbc3d5a`  |
| 2052   | Layout 1             | `5af16cbc3d5a`  |
| 2044   | Layout 1             | `5af16cbc3d5a`  |
| 2039   | Layout 1             | `5af16cbc3d5a`  |
| 2032   | Layout 1             | `5af16cbc3d5a`  |
| 2025   | Layout 1             | `5af16cbc3d5a`  |
| 2011   | Layout 1             | `5af16cbc3d5a`  |
| 2005   | Layout 1             | `5af16cbc3d5a`  |
| 2000   | Layout 1             | `5af16cbc3d5a`  |
| 1996   | Layout 1             | `5af16cbc3d5a`  |
| 1991   | Layout 1             | `5af16cbc3d5a`  |
| 1985   | Layout 1             | `5af16cbc3d5a`  |
| 1980   | Layout 1             | `5af16cbc3d5a`  |
| 1969   | Layout 1             | `5af16cbc3d5a`  |
| 1964   | Layout 1             | `5af16cbc3d5a`  |
| 1958   | Layout 1             | `5af16cbc3d5a`  |
| 1950   | Layout 1             | `5af16cbc3d5a`  |
| 1945   | Layout 1             | `5af16cbc3d5a`  |
| 1937   | Layout 1             | `5af16cbc3d5a`  |
| 1933   | Layout 1             | `5af16cbc3d5a`  |
| 1927   | Layout 1             | `5af16cbc3d5a`  |
| 1921   | Layout 1             | `5af16cbc3d5a`  |
| 1914   | Layout 1             | `5af16cbc3d5a`  |
| 1908   | Layout 1             | `5af16cbc3d5a`  |
| 1897   | Layout 1             | `5af16cbc3d5a`  |
| 1892   | Layout 1             | `5af16cbc3d5a`  |
| 1886   | Layout 1             | `5af16cbc3d5a`  |
| 1881   | Layout 1             | `5af16cbc3d5a`  |
| 1871   | Layout 1             | `5af16cbc3d5a`  |
| 1866   | Layout 1             | `5af16cbc3d5a`  |
| 1862   | Layout 1             | `5af16cbc3d5a`  |
| 1854   | Layout 1             | `5af16cbc3d5a`  |
| 1846   | Layout 1             | `5af16cbc3d5a`  |
| 1838   | Layout 1             | `5af16cbc3d5a`  |
| 1832   | Layout 1             | `5af16cbc3d5a`  |
| 1826   | Layout 1             | `5af16cbc3d5a`  |
| 1822   | Layout 1             | `5af16cbc3d5a`  |
| 1818   | Layout 1             | `5af16cbc3d5a`  |
| 1804   | Layout 1             | `5af16cbc3d5a`  |
| 1794   | Layout 1             | `5af16cbc3d5a`  |
| 1790   | Layout 1             | `5af16cbc3d5a`  |
| 1784   | Layout 1             | `5af16cbc3d5a`  |
| 1774   | Layout 1             | `5af16cbc3d5a`  |
| 1771   | Layout 1             | `5af16cbc3d5a`  |
| 1762   | Layout 1             | `5af16cbc3d5a`  |
| 1759   | Layout 1             | `5af16cbc3d5a`  |
| 1754   | Layout 1             | `5af16cbc3d5a`  |
| 1749   | Layout 1             | `5af16cbc3d5a`  |
| 1743   | Layout 1             | `5af16cbc3d5a`  |
| 1737   | Layout 1             | `5af16cbc3d5a`  |
| 1731   | Layout 1             | `5af16cbc3d5a`  |
| 1725   | Layout 1             | `5af16cbc3d5a`  |
| 1717   | Layout 1             | `5af16cbc3d5a`  |
| 1710   | Layout 1             | `5af16cbc3d5a`  |
| 1704   | Layout 1             | `5af16cbc3d5a`  |
| 1698   | Layout 1             | `5af16cbc3d5a`  |
| 1690   | Layout 1             | `5af16cbc3d5a`  |
| 1685   | Layout 1             | `5af16cbc3d5a`  |
| 1680   | Layout 1             | `5af16cbc3d5a`  |
| 1674   | Layout 1             | `5af16cbc3d5a`  |
| 1668   | Layout 1             | `5af16cbc3d5a`  |
| 1659   | Layout 1             | `5af16cbc3d5a`  |
| 1649   | Layout 1             | `5af16cbc3d5a`  |
| 1642   | Layout 1             | `5af16cbc3d5a`  |
| 1636   | Layout 1             | `5af16cbc3d5a`  |
| 1628   | Layout 1             | `5af16cbc3d5a`  |
| 1622   | Layout 1             | `5af16cbc3d5a`  |
| 1614   | Layout 1             | `5af16cbc3d5a`  |
| 1608   | Layout 1             | `5af16cbc3d5a`  |
| 1602   | Layout 1             | `5af16cbc3d5a`  |
| 1598   | Layout 1             | `5af16cbc3d5a`  |
| 1594   | Layout 1             | `5af16cbc3d5a`  |
| 1590   | Layout 1             | `5af16cbc3d5a`  |
| 1587   | Layout 1             | `5af16cbc3d5a`  |
| 1584   | Layout 1             | `5af16cbc3d5a`  |
| 1579   | Layout 1             | `5af16cbc3d5a`  |
| 1572   | Layout 1             | `5af16cbc3d5a`  |
| 1565   | Layout 1             | `5af16cbc3d5a`  |
| 1559   | Layout 1             | `5af16cbc3d5a`  |
| 1554   | Layout 1             | `5af16cbc3d5a`  |
| 1547   | Layout 1             | `5af16cbc3d5a`  |
| 1537   | Layout 1             | `5af16cbc3d5a`  |
| 1529   | Layout 1             | `5af16cbc3d5a`  |
| 1524   | Layout 1             | `5af16cbc3d5a`  |
| 1519   | Layout 1             | `5af16cbc3d5a`  |
| 1509   | Layout 1             | `5af16cbc3d5a`  |
| 1506   | Layout 1             | `5af16cbc3d5a`  |
| 1504   | Layout 1             | `5af16cbc3d5a`  |
| 1500   | Layout 1             | `5af16cbc3d5a`  |
| 1493   | Layout 1             | `5af16cbc3d5a`  |
| 1489   | Layout 1             | `5af16cbc3d5a`  |
| 1485   | Layout 1             | `5af16cbc3d5a`  |
| 1481   | Layout 1             | `5af16cbc3d5a`  |
| 1474   | Layout 1             | `5af16cbc3d5a`  |
| 1466   | Layout 1             | `5af16cbc3d5a`  |
| 1462   | Layout 1             | `5af16cbc3d5a`  |
| 1459   | Layout 1             | `5af16cbc3d5a`  |
| 1453   | Layout 1             | `5af16cbc3d5a`  |
| 1450   | Layout 1             | `5af16cbc3d5a`  |
| 1445   | Layout 1             | `5af16cbc3d5a`  |
| 1439   | Layout 1             | `5af16cbc3d5a`  |
| 1433   | Layout 1             | `5af16cbc3d5a`  |
| 1430   | Layout 1             | `5af16cbc3d5a`  |
| 1426   | Layout 1             | `5af16cbc3d5a`  |
| 1421   | Layout 1             | `5af16cbc3d5a`  |
| 1417   | Layout 1             | `5af16cbc3d5a`  |
| 1416   | Layout 1             | `5af16cbc3d5a`  |
| 1409   | Layout 1             | `5af16cbc3d5a`  |
| 1405   | Layout 1             | `5af16cbc3d5a`  |
| 1401   | Layout 1             | `5af16cbc3d5a`  |
| 1396   | Layout 1             | `5af16cbc3d5a`  |
| 1391   | Layout 1             | `5af16cbc3d5a`  |
| 1390   | Layout 1             | `5af16cbc3d5a`  |
| 1386   | Layout 1             | `5af16cbc3d5a`  |
| 1381   | Layout 1             | `5af16cbc3d5a`  |
| 1379   | Layout 1             | `5af16cbc3d5a`  |
| 1372   | Layout 1             | `5af16cbc3d5a`  |
| 1366   | Layout 1             | `5af16cbc3d5a`  |
| 1364   | Layout 1             | `5af16cbc3d5a`  |
| 1363   | Layout 1             | `5af16cbc3d5a`  |
| 1360   | Layout 1             | `5af16cbc3d5a`  |
| 1358   | Layout 1             | `5af16cbc3d5a`  |
| 1355   | Layout 1             | `5af16cbc3d5a`  |
| 1351   | Layout 1             | `5af16cbc3d5a`  |
| 1348   | Layout 1             | `5af16cbc3d5a`  |
| 1346   | Layout 1             | `5af16cbc3d5a`  |
| 1341   | No documented layout | `5af16cbc3d5a`  |
| 1340   | No documented layout | `5af16cbc3d5a`  |
| 1338   | No documented layout | `5af16cbc3d5a`  |
| 1335   | No documented layout | `5af16cbc3d5a`  |
| 1333   | No documented layout | `5af16cbc3d5a`  |
| 1329   | No documented layout | `5af16cbc3d5a`  |
| 1327   | No documented layout | `5af16cbc3d5a`  |
| 1324   | No documented layout | `5af16cbc3d5a`  |
| 1321   | No documented layout | `5af16cbc3d5a`  |
| 1319   | No documented layout | `5af16cbc3d5a`  |
| 1318   | No documented layout | `5af16cbc3d5a`  |
| 1316   | No documented layout | `5af16cbc3d5a`  |
| 1313   | No documented layout | `5af16cbc3d5a`  |
| 1311   | No documented layout | `5af16cbc3d5a`  |
| 1309   | No documented layout | `5af16cbc3d5a`  |
| 1304   | No documented layout | `5af16cbc3d5a`  |
| 1292   | No documented layout | `5af16cbc3d5a`  |
| 1286   | No documented layout | `5af16cbc3d5a`  |
| 1280   | No documented layout | `5af16cbc3d5a`  |
| 1276   | No documented layout | `5af16cbc3d5a`  |
| 1267   | No file              | `5af16cbc3d5a`  |
| 1261   | No file              | `5af16cbc3d5a`  |
| 1256   | No documented layout | `5af16cbc3d5a`  |
| 1250   | No file              | `5af16cbc3d5a`  |
| 1246   | No file              | `5af16cbc3d5a`  |
| 1239   | No file              | `5af16cbc3d5a`  |
| 1230   | No file              | `5af16cbc3d5a`  |
| 1226   | No file              | `5af16cbc3d5a`  |
| 1220   | No file              | `5af16cbc3d5a`  |
| 1217   | No file              | `5af16cbc3d5a`  |
| 1211   | No file              | `5af16cbc3d5a`  |
| 1210   | No file              | `5af16cbc3d5a`  |
| 1208   | No file              | `5af16cbc3d5a`  |
| 1203   | No file              | `5af16cbc3d5a`  |
| 1197   | No file              | `5af16cbc3d5a`  |
| 1194   | No file              | `5af16cbc3d5a`  |
| 1192   | No file              | `5af16cbc3d5a`  |
| 1187   | No file              | `5af16cbc3d5a`  |
| 1183   | No file              | `5af16cbc3d5a`  |
| 1177   | No file              | `5af16cbc3d5a`  |
| 1173   | No file              | `5af16cbc3d5a`  |
| 1167   | No file              | `5af16cbc3d5a`  |
| 1164   | No file              | `5af16cbc3d5a`  |
| 1156   | No file              | `5af16cbc3d5a`  |
| 1149   | No file              | `5af16cbc3d5a`  |
| 1144   | No file              | `5af16cbc3d5a`  |
| 1137   | No file              | `5af16cbc3d5a`  |
| 1132   | No file              | `5af16cbc3d5a`  |
| 1127   | No file              | `5af16cbc3d5a`  |
| 1122   | No file              | `5af16cbc3d5a`  |
| 1118   | No file              | `5af16cbc3d5a`  |
| 1114   | No file              | `5af16cbc3d5a`  |
| 1109   | No file              | `5af16cbc3d5a`  |
| 1102   | No file              | `5af16cbc3d5a`  |
| 1096   | No file              | `5af16cbc3d5a`  |
| 1088   | No file              | `5af16cbc3d5a`  |
| 1081   | No file              | `5af16cbc3d5a`  |
| 1076   | No file              | `5af16cbc3d5a`  |
| 1069   | No file              | `5af16cbc3d5a`  |
| 1064   | No file              | `5af16cbc3d5a`  |
| 1058   | No file              | `5af16cbc3d5a`  |
| 1051   | No file              | `5af16cbc3d5a`  |
| 1044   | No file              | `5af16cbc3d5a`  |
| 1036   | No file              | `5af16cbc3d5a`  |
| 1026   | No file              | `5af16cbc3d5a`  |
| 1016   | No file              | `5af16cbc3d5a`  |
| 1009   | No file              | `5af16cbc3d5a`  |
| 1005   | No file              | `5af16cbc3d5a`  |
| 1000   | No file              | `5af16cbc3d5a`  |
| 998    | No file              | `5af16cbc3d5a`  |
| 990    | No file              | `5af16cbc3d5a`  |
| 979    | No file              | `5af16cbc3d5a`  |
| 972    | No file              | `5af16cbc3d5a`  |
| 963    | No file              | `5af16cbc3d5a`  |
| 955    | No file              | `5af16cbc3d5a`  |
| 946    | No file              | `5af16cbc3d5a`  |
| 938    | No file              | `5af16cbc3d5a`  |
| 927    | No file              | `5af16cbc3d5a`  |
| 911    | No file              | `5af16cbc3d5a`  |
| 904    | No file              | `5af16cbc3d5a`  |
| 899    | No file              | `5af16cbc3d5a`  |
| 894    | No file              | `5af16cbc3d5a`  |
| 885    | No file              | `5af16cbc3d5a`  |
| 879    | No file              | `5af16cbc3d5a`  |
| 872    | No file              | `5af16cbc3d5a`  |
| 864    | No file              | `5af16cbc3d5a`  |
| 855    | No file              | `5af16cbc3d5a`  |
| 853    | No file              | `5af16cbc3d5a`  |
| 845    | No file              | `5af16cbc3d5a`  |
| 837    | No file              | `5af16cbc3d5a`  |
| 829    | No file              | `5af16cbc3d5a`  |
| 822    | No file              | `5af16cbc3d5a`  |
| 814    | No file              | `5af16cbc3d5a`  |
| 805    | No file              | `5af16cbc3d5a`  |
| 794    | No file              | `5af16cbc3d5a`  |
| 787    | No file              | `5af16cbc3d5a`  |
| 780    | No file              | `5af16cbc3d5a`  |
| 771    | No file              | `5af16cbc3d5a`  |
| 760    | No file              | `5af16cbc3d5a`  |
| 748    | No file              | `5af16cbc3d5a`  |
| 741    | No file              | `5af16cbc3d5a`  |
| 736    | No file              | `5af16cbc3d5a`  |
| 731    | No file              | `5af16cbc3d5a`  |
| 723    | No file              | `5af16cbc3d5a`  |
| 711    | No file              | `5af16cbc3d5a`  |
| 707    | No file              | `5af16cbc3d5a`  |
| 697    | No file              | `5af16cbc3d5a`  |
| 689    | No file              | `5af16cbc3d5a`  |
| 683    | No file              | `5af16cbc3d5a`  |
| 678    | No file              | `5af16cbc3d5a`  |
| 670    | No file              | `5af16cbc3d5a`  |
| 661    | No file              | `5af16cbc3d5a`  |
| 656    | No file              | `5af16cbc3d5a`  |
| 652    | No file              | `5af16cbc3d5a`  |
| 643    | No file              | `5af16cbc3d5a`  |
| 637    | No file              | `5af16cbc3d5a`  |
| 630    | No file              | `5af16cbc3d5a`  |
| 627    | No file              | `5af16cbc3d5a`  |
| 621    | No file              | `5af16cbc3d5a`  |
| 617    | No file              | `5af16cbc3d5a`  |
| 615    | No file              | `5af16cbc3d5a`  |
| 606    | No file              | `5af16cbc3d5a`  |
| 599    | No file              | `5af16cbc3d5a`  |
| 592    | No file              | `5af16cbc3d5a`  |
| 586    | No file              | `5af16cbc3d5a`  |
| 577    | No file              | `5af16cbc3d5a`  |
| 569    | No file              | `5af16cbc3d5a`  |
| 561    | No file              | `5af16cbc3d5a`  |
| 554    | No file              | `5af16cbc3d5a`  |
| 542    | No file              | `5af16cbc3d5a`  |
| 532    | No file              | `5af16cbc3d5a`  |
| 531    | No file              | `5af16cbc3d5a`  |
| 526    | No file              | `5af16cbc3d5a`  |
| 521    | No file              | `5af16cbc3d5a`  |
| 517    | No file              | `5af16cbc3d5a`  |
| 510    | No file              | `5af16cbc3d5a`  |
| 508    | No file              | `5af16cbc3d5a`  |
| 504    | No file              | `5af16cbc3d5a`  |
| 497    | No file              | `5af16cbc3d5a`  |
| 491    | No file              | `5af16cbc3d5a`  |
| 485    | No file              | `5af16cbc3d5a`  |
| 478    | No file              | `5af16cbc3d5a`  |
| 472    | No file              | `5af16cbc3d5a`  |
| 466    | No file              | `5af16cbc3d5a`  |
| 457    | No file              | `5af16cbc3d5a`  |
| 452    | No file              | `5af16cbc3d5a`  |
| 449    | No file              | `5af16cbc3d5a`  |
| 435    | No file              | `5af16cbc3d5a`  |

<!-- versions:end -->

## Companion Files

| File                          | Required | Role                                                    |
| ----------------------------- | -------- | ------------------------------------------------------- |
| `servantupgradeoffset.dbss`   | Optional | Index: per ship, per target ship, the upgrade's offset and size |
| `languagedata_en.loc`         | Optional | Ship names (LOC type 6) and item names (LOC type 0)     |
| `characterstaticoffset.dbss`  | Optional | Every `characterstatic.dbss` key, so a ship ID without a row shows as plain text instead of a link |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_id` and `upgrade_character_id`, which are
character keys, to u32.

### File Layout

| Offset  | Type                | Field       | Notes                                          |
| ------- | ------------------- | ----------- | ---------------------------------------------- |
| `+0x00` | u32                 | group_count | Ships with upgrades: 8 on client 3474          |
| `+0x04` | Group[group_count]  | groups      | Back to back, up to EOF                        |

### Group (variable: 4 bytes + upgrades)

| Offset  | Type                   | Field         | Notes                                        |
| ------- | ---------------------- | ------------- | -------------------------------------------- |
| `+0x00` | u32                    | upgrade_count | 1 or 2                                       |
| `+0x04` | Upgrade[upgrade_count] | upgrades      | Every upgrade of a group has the same `character_id` |

### Upgrade (176 bytes)

| Offset  | Type      | Field                | Notes                                         |
| ------- | --------- | -------------------- | --------------------------------------------- |
| `+0x00` | u32       | character_id         | The ship before the upgrade (`servant.bss`)   |
| `+0x04` | u32       | upgrade_character_id | The ship after it                             |
| `+0x08` | Item[4]   | main_items           | The four gear pieces, such as `Bartali Sailboat: Old Figurehead` +10 |
| `+0x38` | Item[10]  | sub_items            | Materials; unused slots are all zero          |

### Item (12 bytes)

| Offset  | Type | Field    | Notes                                                          |
| ------- | ---- | -------- | -------------------------------------------------------------- |
| `+0x00` | u32  | item_key | `(enchant_level << 24) \| item_id`, the [itemenchant.dbss](itemenchant_dbss.md#key-packing) key |
| `+0x04` | u64  | count    | 1 on every main item                                           |

### `servantupgradeoffset.dbss`

| Offset  | Type                            | Field        | Notes                          |
| ------- | ------------------------------- | ------------ | ------------------------------ |
| `+0x00` | u32                             | group_count  | Equals the main file's count   |
| `+0x04` | Offset Group[group_count]       | groups       | Not in main file order         |

### Offset Group (variable: 8 bytes + entries)

| Offset  | Type                       | Field         | Notes                     |
| ------- | -------------------------- | ------------- | ------------------------- |
| `+0x00` | u32                        | character_id  | The group's ship          |
| `+0x04` | u32                        | upgrade_count | The group's upgrade count |
| `+0x08` | Offset Row[upgrade_count]  | entries       |                           |

### Offset Row (12 bytes)

| Offset  | Type | Field                | Notes                                            |
| ------- | ---- | -------------------- | ------------------------------------------------ |
| `+0x00` | u32  | upgrade_character_id | The upgrade's target ship                        |
| `+0x04` | u32  | offset               | Start of the upgrade in `servantupgrade.dbss`    |
| `+0x08` | u32  | size                 | 176 on every entry |

## Layout 1

`character_id` and `upgrade_character_id` are u16, and `size` in the offset file
is `172`.

### Upgrade (172 bytes)

| Offset  | Type      | Field                | Notes                                         |
| ------- | --------- | -------------------- | --------------------------------------------- |
| `+0x00` | u16       | character_id | |
| `+0x02` | u16       | upgrade_character_id | |
| `+0x04` | Item[4]   | main_items | |
| `+0x34` | Item[10]  | sub_items | |

### Offset Group (variable: 6 bytes + entries)

| Offset  | Type                       | Field         | Notes                     |
| ------- | -------------------------- | ------------- | ------------------------- |
| `+0x00` | u16                        | character_id | |
| `+0x02` | u32                        | upgrade_count | |
| `+0x06` | Offset Row[upgrade_count]  | entries | |

### Offset Row (10 bytes)

| Offset  | Type | Field                | Notes                                            |
| ------- | ---- | -------------------- | ------------------------------------------------ |
| `+0x00` | u16  | upgrade_character_id | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Field Names

The names follow the `OceanShipUpgrade_Table` sheet of the version 1784
server datasheets, matched value by value over the 12 upgrades it shares
with clients 1784 and 3474:

| Column | Field | Equal (client 1784) | Equal (client 3474) |
| ------ | ----- | ------------------- | ------------------- |
| `CharacterKeyShip`, `UpgradeCharacterKeyShip` | `character_id`, `upgrade_character_id` | 12 of 12 | 12 of 12 |
| `UpgradeMainItemKey_0` to `_3` | `main_items[0..3].item_key` low 24 bits | 12 | 12 |
| `MainItemEnchant_0` to `_3` | `main_items[0..3].item_key` high byte | 12 | 12 |
| `UpgradeSubItemKey_0` to `_9` | `sub_items[0..9].item_key` | 12 | 10 |
| `SubItemCount_0` to `_9` | `sub_items[0..9].count` | 12 | 6 |

The sheet has no count column for the main items. The client 3474 misses
are later changes: Bartali Sailboat (31053) to Epheria Sailboat and to
Epheria Frigate take fewer materials and 5 `Gold Bar 1,000G` (item 5) in
place of 100 `Hard Pillar` (4687), and the four upgrades to Epheria
Caravel (31048) and Epheria Galleass (31049) take 4 or 3 of one material
where client 1784 has 6. Client 3474
adds Galley (9090) to Improved Galley (9124).

## Notes

- Client 1784 has the same layout with 7 groups and 12 upgrades.
- `servantupgradeoffset.dbss` lists the groups in another order than the
  main file; on client 3474 its last entry, Galley to Improved Galley, points
  at offset 1,924, the main file's 12th upgrade.
