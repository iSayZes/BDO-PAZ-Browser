# `servantmating.bss` Format

## Purpose

Horse breeding grade table: one row per band of the parents' average grade,
with the lowest and highest grade a foal of that band can get. Client 3474
adds the Imperial Steed and the band's chance to breed it (Breeding
Results). On client 3474 the file has 34 rows, keys 1 to 36 without 29 and
30.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records       | Row bytes |
| ------ | -------------- | -------------------------- | ----- | ------------- | --------- |
| 3      | 3561 and later | `servantmating.bss`        | 752   | 34 Row        | 22        |
| 2      | 2794 to 3537   | `servantmating.bss`        | 684   | 34 Row        | 20        |
| 2      | 2468 to 2783   | `servantmating.dbss`       | 484   | 24 Row        | 20        |
| 2      | 2468 to 2783   | `servantmatingoffset.dbss` | 292   | 24 Offset Row | 12        |
| 1      | 435 to 794     | `servantmating.bss`        | 298   | 21 Row        | 14        |
| 1      | 1346 to 2460   | `servantmating.dbss`       | 340   | 24 Row        | 14        |
| 1      | 1346 to 2460   | `servantmatingoffset.dbss` | 292   | 24 Offset Row | 12        |

| Layout | File                       | Known          | Unknown    |
| ------ | -------------------------- | -------------- | ---------- |
| 3      | `servantmating.bss`        | 752 B (100.0%) | 0 B (0.0%) |
| 2      | `servantmating.bss`        | 684 B (100.0%) | 0 B (0.0%) |
| 2      | `servantmating.dbss`       | 484 B (100.0%) | 0 B (0.0%) |
| 2      | `servantmatingoffset.dbss` | 292 B (100.0%) | 0 B (0.0%) |
| 1      | `servantmating.bss`        | 298 B (100.0%) | 0 B (0.0%) |
| 1      | `servantmating.dbss`       | 340 B (100.0%) | 0 B (0.0%) |
| 1      | `servantmatingoffset.dbss` | 292 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `d77890ff9d5b`  |
| 3561   | Layout 3             | `d77890ff9d5b`  |
| 3537   | Layout 2             | `d77890ff9d5b`  |
| 3483   | Layout 2             | `d77890ff9d5b`  |
| 3482   | Layout 2             | `d77890ff9d5b`  |
| 3474   | Layout 2             | `d77890ff9d5b`  |
| 3473   | Layout 2             | `d77890ff9d5b`  |
| 3464   | Layout 2             | `d77890ff9d5b`  |
| 3458   | Layout 2             | `d77890ff9d5b`  |
| 3454   | Layout 2             | `d77890ff9d5b`  |
| 3444   | Layout 2             | `d77890ff9d5b`  |
| 3435   | Layout 2             | `d77890ff9d5b`  |
| 3426   | Layout 2             | `d77890ff9d5b`  |
| 3418   | Layout 2             | `d77890ff9d5b`  |
| 3412   | Layout 2             | `d77890ff9d5b`  |
| 3402   | Layout 2             | `d77890ff9d5b`  |
| 3396   | Layout 2             | `d77890ff9d5b`  |
| 3387   | Layout 2             | `d77890ff9d5b`  |
| 3381   | Layout 2             | `d77890ff9d5b`  |
| 3373   | Layout 2             | `d77890ff9d5b`  |
| 3364   | Layout 2             | `d77890ff9d5b`  |
| 3356   | Layout 2             | `d77890ff9d5b`  |
| 3349   | Layout 2             | `d77890ff9d5b`  |
| 3342   | Layout 2             | `d77890ff9d5b`  |
| 3335   | Layout 2             | `d77890ff9d5b`  |
| 3326   | Layout 2             | `d77890ff9d5b`  |
| 3321   | Layout 2             | `d77890ff9d5b`  |
| 3314   | Layout 2             | `d77890ff9d5b`  |
| 3303   | Layout 2             | `d77890ff9d5b`  |
| 3302   | Layout 2             | `d77890ff9d5b`  |
| 3293   | Layout 2             | `d77890ff9d5b`  |
| 3283   | Layout 2             | `d77890ff9d5b`  |
| 3275   | Layout 2             | `d77890ff9d5b`  |
| 3267   | Layout 2             | `d77890ff9d5b`  |
| 3258   | Layout 2             | `d77890ff9d5b`  |
| 3251   | Layout 2             | `d77890ff9d5b`  |
| 3242   | Layout 2             | `d77890ff9d5b`  |
| 3235   | Layout 2             | `d77890ff9d5b`  |
| 3229   | Layout 2             | `d77890ff9d5b`  |
| 3212   | Layout 2             | `d77890ff9d5b`  |
| 3203   | Layout 2             | `d77890ff9d5b`  |
| 3193   | Layout 2             | `d77890ff9d5b`  |
| 3186   | Layout 2             | `d77890ff9d5b`  |
| 3177   | Layout 2             | `d77890ff9d5b`  |
| 3169   | Layout 2             | `d77890ff9d5b`  |
| 3158   | Layout 2             | `d77890ff9d5b`  |
| 3151   | Layout 2             | `d77890ff9d5b`  |
| 3144   | Layout 2             | `d77890ff9d5b`  |
| 3133   | Layout 2             | `d77890ff9d5b`  |
| 3125   | Layout 2             | `d77890ff9d5b`  |
| 3118   | Layout 2             | `d77890ff9d5b`  |
| 3111   | Layout 2             | `d77890ff9d5b`  |
| 3103   | Layout 2             | `d77890ff9d5b`  |
| 3095   | Layout 2             | `d77890ff9d5b`  |
| 3086   | Layout 2             | `d77890ff9d5b`  |
| 3072   | Layout 2             | `d77890ff9d5b`  |
| 3062   | Layout 2             | `d77890ff9d5b`  |
| 3052   | Layout 2             | `d77890ff9d5b`  |
| 3045   | Layout 2             | `d77890ff9d5b`  |
| 3037   | Layout 2             | `d77890ff9d5b`  |
| 3030   | Layout 2             | `d77890ff9d5b`  |
| 3021   | Layout 2             | `d77890ff9d5b`  |
| 3012   | Layout 2             | `d77890ff9d5b`  |
| 3002   | Layout 2             | `d77890ff9d5b`  |
| 2995   | Layout 2             | `d77890ff9d5b`  |
| 2987   | Layout 2             | `d77890ff9d5b`  |
| 2978   | Layout 2             | `d77890ff9d5b`  |
| 2970   | Layout 2             | `d77890ff9d5b`  |
| 2959   | Layout 2             | `d77890ff9d5b`  |
| 2951   | Layout 2             | `d77890ff9d5b`  |
| 2942   | Layout 2             | `d77890ff9d5b`  |
| 2935   | Layout 2             | `d77890ff9d5b`  |
| 2932   | Layout 2             | `d77890ff9d5b`  |
| 2923   | Layout 2             | `d77890ff9d5b`  |
| 2919   | Layout 2             | `d77890ff9d5b`  |
| 2907   | Layout 2             | `d77890ff9d5b`  |
| 2900   | Layout 2             | `d77890ff9d5b`  |
| 2891   | Layout 2             | `d77890ff9d5b`  |
| 2882   | Layout 2             | `d77890ff9d5b`  |
| 2872   | Layout 2             | `d77890ff9d5b`  |
| 2863   | Layout 2             | `d77890ff9d5b`  |
| 2855   | Layout 2             | `d77890ff9d5b`  |
| 2849   | Layout 2             | `d77890ff9d5b`  |
| 2844   | Layout 2             | `d77890ff9d5b`  |
| 2834   | Layout 2             | `d77890ff9d5b`  |
| 2825   | Layout 2             | `d77890ff9d5b`  |
| 2819   | Layout 2             | `d77890ff9d5b`  |
| 2811   | Layout 2             | `d77890ff9d5b`  |
| 2803   | Layout 2             | `d77890ff9d5b`  |
| 2794   | Layout 2             | `d77890ff9d5b`  |
| 2783   | Layout 2             | `d77890ff9d5b`  |
| 2774   | Layout 2             | `d77890ff9d5b`  |
| 2765   | Layout 2             | `d77890ff9d5b`  |
| 2756   | Layout 2             | `d77890ff9d5b`  |
| 2750   | Layout 2             | `d77890ff9d5b`  |
| 2743   | Layout 2             | `d77890ff9d5b`  |
| 2736   | Layout 2             | `d77890ff9d5b`  |
| 2726   | Layout 2             | `d77890ff9d5b`  |
| 2717   | Layout 2             | `d77890ff9d5b`  |
| 2709   | Layout 2             | `d77890ff9d5b`  |
| 2703   | Layout 2             | `d77890ff9d5b`  |
| 2695   | Layout 2             | `d77890ff9d5b`  |
| 2684   | Layout 2             | `d77890ff9d5b`  |
| 2672   | Layout 2             | `d77890ff9d5b`  |
| 2665   | Layout 2             | `d77890ff9d5b`  |
| 2657   | Layout 2             | `d77890ff9d5b`  |
| 2649   | Layout 2             | `d77890ff9d5b`  |
| 2644   | Layout 2             | `d77890ff9d5b`  |
| 2637   | Layout 2             | `d77890ff9d5b`  |
| 2629   | Layout 2             | `d77890ff9d5b`  |
| 2619   | Layout 2             | `d77890ff9d5b`  |
| 2612   | Layout 2             | `d77890ff9d5b`  |
| 2606   | Layout 2             | `d77890ff9d5b`  |
| 2602   | Layout 2             | `d77890ff9d5b`  |
| 2601   | Layout 2             | `d77890ff9d5b`  |
| 2592   | Layout 2             | `d77890ff9d5b`  |
| 2583   | Layout 2             | `d77890ff9d5b`  |
| 2575   | Layout 2             | `d77890ff9d5b`  |
| 2567   | Layout 2             | `d77890ff9d5b`  |
| 2560   | Layout 2             | `d77890ff9d5b`  |
| 2553   | Layout 2             | `d77890ff9d5b`  |
| 2545   | Layout 2             | `d77890ff9d5b`  |
| 2538   | Layout 2             | `d77890ff9d5b`  |
| 2529   | Layout 2             | `d77890ff9d5b`  |
| 2519   | Layout 2             | `d77890ff9d5b`  |
| 2513   | Layout 2             | `d77890ff9d5b`  |
| 2510   | Layout 2             | `d77890ff9d5b`  |
| 2507   | Layout 2             | `d77890ff9d5b`  |
| 2503   | Layout 2             | `d77890ff9d5b`  |
| 2498   | Layout 2             | `d77890ff9d5b`  |
| 2492   | Layout 2             | `d77890ff9d5b`  |
| 2487   | Layout 2             | `d77890ff9d5b`  |
| 2480   | Layout 2             | `d77890ff9d5b`  |
| 2474   | Layout 2             | `d77890ff9d5b`  |
| 2468   | Layout 2             | `d77890ff9d5b`  |
| 2460   | Layout 1             | `d77890ff9d5b`  |
| 2453   | Layout 1             | `d77890ff9d5b`  |
| 2444   | Layout 1             | `d77890ff9d5b`  |
| 2438   | Layout 1             | `d77890ff9d5b`  |
| 2434   | Layout 1             | `d77890ff9d5b`  |
| 2429   | Layout 1             | `d77890ff9d5b`  |
| 2421   | Layout 1             | `d77890ff9d5b`  |
| 2414   | Layout 1             | `d77890ff9d5b`  |
| 2407   | Layout 1             | `d77890ff9d5b`  |
| 2401   | Layout 1             | `d77890ff9d5b`  |
| 2397   | Layout 1             | `d77890ff9d5b`  |
| 2393   | Layout 1             | `d77890ff9d5b`  |
| 2384   | Layout 1             | `d77890ff9d5b`  |
| 2378   | Layout 1             | `d77890ff9d5b`  |
| 2372   | Layout 1             | `d77890ff9d5b`  |
| 2358   | Layout 1             | `d77890ff9d5b`  |
| 2352   | Layout 1             | `d77890ff9d5b`  |
| 2347   | Layout 1             | `d77890ff9d5b`  |
| 2343   | Layout 1             | `d77890ff9d5b`  |
| 2335   | Layout 1             | `d77890ff9d5b`  |
| 2327   | Layout 1             | `d77890ff9d5b`  |
| 2324   | Layout 1             | `d77890ff9d5b`  |
| 2319   | Layout 1             | `d77890ff9d5b`  |
| 2313   | Layout 1             | `d77890ff9d5b`  |
| 2308   | Layout 1             | `d77890ff9d5b`  |
| 2302   | Layout 1             | `d77890ff9d5b`  |
| 2295   | Layout 1             | `d77890ff9d5b`  |
| 2290   | Layout 1             | `d77890ff9d5b`  |
| 2284   | Layout 1             | `d77890ff9d5b`  |
| 2276   | Layout 1             | `d77890ff9d5b`  |
| 2269   | Layout 1             | `d77890ff9d5b`  |
| 2259   | Layout 1             | `d77890ff9d5b`  |
| 2250   | Layout 1             | `d77890ff9d5b`  |
| 2243   | Layout 1             | `d77890ff9d5b`  |
| 2235   | Layout 1             | `d77890ff9d5b`  |
| 2229   | Layout 1             | `d77890ff9d5b`  |
| 2224   | Layout 1             | `d77890ff9d5b`  |
| 2218   | Layout 1             | `d77890ff9d5b`  |
| 2215   | Layout 1             | `d77890ff9d5b`  |
| 2207   | Layout 1             | `d77890ff9d5b`  |
| 2203   | Layout 1             | `d77890ff9d5b`  |
| 2196   | Layout 1             | `d77890ff9d5b`  |
| 2192   | Layout 1             | `d77890ff9d5b`  |
| 2189   | Layout 1             | `d77890ff9d5b`  |
| 2183   | Layout 1             | `d77890ff9d5b`  |
| 2179   | Layout 1             | `d77890ff9d5b`  |
| 2171   | Layout 1             | `d77890ff9d5b`  |
| 2163   | Layout 1             | `d77890ff9d5b`  |
| 2156   | Layout 1             | `d77890ff9d5b`  |
| 2151   | Layout 1             | `d77890ff9d5b`  |
| 2147   | Layout 1             | `d77890ff9d5b`  |
| 2142   | Layout 1             | `d77890ff9d5b`  |
| 2138   | Layout 1             | `d77890ff9d5b`  |
| 2134   | Layout 1             | `d77890ff9d5b`  |
| 2130   | Layout 1             | `d77890ff9d5b`  |
| 2122   | Layout 1             | `d77890ff9d5b`  |
| 2107   | Layout 1             | `d77890ff9d5b`  |
| 2098   | Layout 1             | `d77890ff9d5b`  |
| 2089   | Layout 1             | `d77890ff9d5b`  |
| 2081   | Layout 1             | `d77890ff9d5b`  |
| 2073   | Layout 1             | `d77890ff9d5b`  |
| 2067   | Layout 1             | `d77890ff9d5b`  |
| 2063   | Layout 1             | `d77890ff9d5b`  |
| 2059   | Layout 1             | `d77890ff9d5b`  |
| 2052   | Layout 1             | `d77890ff9d5b`  |
| 2044   | Layout 1             | `d77890ff9d5b`  |
| 2039   | Layout 1             | `d77890ff9d5b`  |
| 2032   | Layout 1             | `d77890ff9d5b`  |
| 2025   | Layout 1             | `d77890ff9d5b`  |
| 2011   | Layout 1             | `d77890ff9d5b`  |
| 2005   | Layout 1             | `d77890ff9d5b`  |
| 2000   | Layout 1             | `d77890ff9d5b`  |
| 1996   | Layout 1             | `d77890ff9d5b`  |
| 1991   | Layout 1             | `d77890ff9d5b`  |
| 1985   | Layout 1             | `d77890ff9d5b`  |
| 1980   | Layout 1             | `d77890ff9d5b`  |
| 1969   | Layout 1             | `d77890ff9d5b`  |
| 1964   | Layout 1             | `d77890ff9d5b`  |
| 1958   | Layout 1             | `d77890ff9d5b`  |
| 1950   | Layout 1             | `d77890ff9d5b`  |
| 1945   | Layout 1             | `d77890ff9d5b`  |
| 1937   | Layout 1             | `d77890ff9d5b`  |
| 1933   | Layout 1             | `d77890ff9d5b`  |
| 1927   | Layout 1             | `d77890ff9d5b`  |
| 1921   | Layout 1             | `d77890ff9d5b`  |
| 1914   | Layout 1             | `d77890ff9d5b`  |
| 1908   | Layout 1             | `d77890ff9d5b`  |
| 1897   | Layout 1             | `d77890ff9d5b`  |
| 1892   | Layout 1             | `d77890ff9d5b`  |
| 1886   | Layout 1             | `d77890ff9d5b`  |
| 1881   | Layout 1             | `d77890ff9d5b`  |
| 1871   | Layout 1             | `d77890ff9d5b`  |
| 1866   | Layout 1             | `d77890ff9d5b`  |
| 1862   | Layout 1             | `d77890ff9d5b`  |
| 1854   | Layout 1             | `d77890ff9d5b`  |
| 1846   | Layout 1             | `d77890ff9d5b`  |
| 1838   | Layout 1             | `d77890ff9d5b`  |
| 1832   | Layout 1             | `d77890ff9d5b`  |
| 1826   | Layout 1             | `d77890ff9d5b`  |
| 1822   | Layout 1             | `d77890ff9d5b`  |
| 1818   | Layout 1             | `d77890ff9d5b`  |
| 1804   | Layout 1             | `d77890ff9d5b`  |
| 1794   | Layout 1             | `d77890ff9d5b`  |
| 1790   | Layout 1             | `d77890ff9d5b`  |
| 1784   | Layout 1             | `d77890ff9d5b`  |
| 1774   | Layout 1             | `d77890ff9d5b`  |
| 1771   | Layout 1             | `d77890ff9d5b`  |
| 1762   | Layout 1             | `d77890ff9d5b`  |
| 1759   | Layout 1             | `d77890ff9d5b`  |
| 1754   | Layout 1             | `d77890ff9d5b`  |
| 1749   | Layout 1             | `d77890ff9d5b`  |
| 1743   | Layout 1             | `d77890ff9d5b`  |
| 1737   | Layout 1             | `d77890ff9d5b`  |
| 1731   | Layout 1             | `d77890ff9d5b`  |
| 1725   | Layout 1             | `d77890ff9d5b`  |
| 1717   | Layout 1             | `d77890ff9d5b`  |
| 1710   | Layout 1             | `d77890ff9d5b`  |
| 1704   | Layout 1             | `d77890ff9d5b`  |
| 1698   | Layout 1             | `d77890ff9d5b`  |
| 1690   | Layout 1             | `d77890ff9d5b`  |
| 1685   | Layout 1             | `d77890ff9d5b`  |
| 1680   | Layout 1             | `d77890ff9d5b`  |
| 1674   | Layout 1             | `d77890ff9d5b`  |
| 1668   | Layout 1             | `d77890ff9d5b`  |
| 1659   | Layout 1             | `d77890ff9d5b`  |
| 1649   | Layout 1             | `d77890ff9d5b`  |
| 1642   | Layout 1             | `d77890ff9d5b`  |
| 1636   | Layout 1             | `d77890ff9d5b`  |
| 1628   | Layout 1             | `d77890ff9d5b`  |
| 1622   | Layout 1             | `d77890ff9d5b`  |
| 1614   | Layout 1             | `d77890ff9d5b`  |
| 1608   | Layout 1             | `d77890ff9d5b`  |
| 1602   | Layout 1             | `d77890ff9d5b`  |
| 1598   | Layout 1             | `d77890ff9d5b`  |
| 1594   | Layout 1             | `d77890ff9d5b`  |
| 1590   | Layout 1             | `d77890ff9d5b`  |
| 1587   | Layout 1             | `d77890ff9d5b`  |
| 1584   | Layout 1             | `d77890ff9d5b`  |
| 1579   | Layout 1             | `d77890ff9d5b`  |
| 1572   | Layout 1             | `d77890ff9d5b`  |
| 1565   | Layout 1             | `d77890ff9d5b`  |
| 1559   | Layout 1             | `d77890ff9d5b`  |
| 1554   | Layout 1             | `d77890ff9d5b`  |
| 1547   | Layout 1             | `d77890ff9d5b`  |
| 1537   | Layout 1             | `d77890ff9d5b`  |
| 1529   | Layout 1             | `d77890ff9d5b`  |
| 1524   | Layout 1             | `d77890ff9d5b`  |
| 1519   | Layout 1             | `d77890ff9d5b`  |
| 1509   | Layout 1             | `d77890ff9d5b`  |
| 1506   | Layout 1             | `d77890ff9d5b`  |
| 1504   | Layout 1             | `d77890ff9d5b`  |
| 1500   | Layout 1             | `d77890ff9d5b`  |
| 1493   | Layout 1             | `d77890ff9d5b`  |
| 1489   | Layout 1             | `d77890ff9d5b`  |
| 1485   | Layout 1             | `d77890ff9d5b`  |
| 1481   | Layout 1             | `d77890ff9d5b`  |
| 1474   | Layout 1             | `d77890ff9d5b`  |
| 1466   | Layout 1             | `d77890ff9d5b`  |
| 1462   | Layout 1             | `d77890ff9d5b`  |
| 1459   | Layout 1             | `d77890ff9d5b`  |
| 1453   | Layout 1             | `d77890ff9d5b`  |
| 1450   | Layout 1             | `d77890ff9d5b`  |
| 1445   | Layout 1             | `d77890ff9d5b`  |
| 1439   | Layout 1             | `d77890ff9d5b`  |
| 1433   | Layout 1             | `d77890ff9d5b`  |
| 1430   | Layout 1             | `d77890ff9d5b`  |
| 1426   | Layout 1             | `d77890ff9d5b`  |
| 1421   | Layout 1             | `d77890ff9d5b`  |
| 1417   | Layout 1             | `d77890ff9d5b`  |
| 1416   | Layout 1             | `d77890ff9d5b`  |
| 1409   | Layout 1             | `d77890ff9d5b`  |
| 1405   | Layout 1             | `d77890ff9d5b`  |
| 1401   | Layout 1             | `d77890ff9d5b`  |
| 1396   | Layout 1             | `d77890ff9d5b`  |
| 1391   | Layout 1             | `d77890ff9d5b`  |
| 1390   | Layout 1             | `d77890ff9d5b`  |
| 1386   | Layout 1             | `d77890ff9d5b`  |
| 1381   | Layout 1             | `d77890ff9d5b`  |
| 1379   | Layout 1             | `d77890ff9d5b`  |
| 1372   | Layout 1             | `d77890ff9d5b`  |
| 1366   | Layout 1             | `d77890ff9d5b`  |
| 1364   | Layout 1             | `d77890ff9d5b`  |
| 1363   | Layout 1             | `d77890ff9d5b`  |
| 1360   | Layout 1             | `d77890ff9d5b`  |
| 1358   | Layout 1             | `d77890ff9d5b`  |
| 1355   | Layout 1             | `d77890ff9d5b`  |
| 1351   | Layout 1             | `d77890ff9d5b`  |
| 1348   | Layout 1             | `d77890ff9d5b`  |
| 1346   | Layout 1             | `d77890ff9d5b`  |
| 1341   | No documented layout | `d77890ff9d5b`  |
| 1340   | No documented layout | `d77890ff9d5b`  |
| 1338   | No documented layout | `d77890ff9d5b`  |
| 1335   | No documented layout | `d77890ff9d5b`  |
| 1333   | No documented layout | `d77890ff9d5b`  |
| 1329   | No documented layout | `d77890ff9d5b`  |
| 1327   | No documented layout | `d77890ff9d5b`  |
| 1324   | No documented layout | `d77890ff9d5b`  |
| 1321   | No documented layout | `d77890ff9d5b`  |
| 1319   | No documented layout | `d77890ff9d5b`  |
| 1318   | No documented layout | `d77890ff9d5b`  |
| 1316   | No documented layout | `d77890ff9d5b`  |
| 1313   | No documented layout | `d77890ff9d5b`  |
| 1311   | No documented layout | `d77890ff9d5b`  |
| 1309   | No documented layout | `d77890ff9d5b`  |
| 1304   | No documented layout | `d77890ff9d5b`  |
| 1292   | No documented layout | `d77890ff9d5b`  |
| 1286   | No documented layout | `d77890ff9d5b`  |
| 1280   | No documented layout | `d77890ff9d5b`  |
| 1276   | No documented layout | `d77890ff9d5b`  |
| 1267   | No documented layout | `d77890ff9d5b`  |
| 1261   | No documented layout | `d77890ff9d5b`  |
| 1256   | No documented layout | `d77890ff9d5b`  |
| 1250   | No documented layout | `d77890ff9d5b`  |
| 1246   | No documented layout | `d77890ff9d5b`  |
| 1239   | No documented layout | `d77890ff9d5b`  |
| 1230   | No documented layout | `d77890ff9d5b`  |
| 1226   | No documented layout | `d77890ff9d5b`  |
| 1220   | No documented layout | `d77890ff9d5b`  |
| 1217   | No documented layout | `d77890ff9d5b`  |
| 1211   | No documented layout | `d77890ff9d5b`  |
| 1210   | No documented layout | `d77890ff9d5b`  |
| 1208   | No documented layout | `d77890ff9d5b`  |
| 1203   | No documented layout | `d77890ff9d5b`  |
| 1197   | No documented layout | `d77890ff9d5b`  |
| 1194   | No documented layout | `d77890ff9d5b`  |
| 1192   | No documented layout | `d77890ff9d5b`  |
| 1187   | No documented layout | `d77890ff9d5b`  |
| 1183   | No documented layout | `d77890ff9d5b`  |
| 1177   | No documented layout | `d77890ff9d5b`  |
| 1173   | No documented layout | `d77890ff9d5b`  |
| 1167   | No documented layout | `d77890ff9d5b`  |
| 1164   | No documented layout | `d77890ff9d5b`  |
| 1156   | No documented layout | `d77890ff9d5b`  |
| 1149   | No documented layout | `d77890ff9d5b`  |
| 1144   | No documented layout | `d77890ff9d5b`  |
| 1137   | No documented layout | `d77890ff9d5b`  |
| 1132   | No documented layout | `d77890ff9d5b`  |
| 1127   | No documented layout | `d77890ff9d5b`  |
| 1122   | No documented layout | `d77890ff9d5b`  |
| 1118   | No documented layout | `d77890ff9d5b`  |
| 1114   | No documented layout | `d77890ff9d5b`  |
| 1109   | No documented layout | `d77890ff9d5b`  |
| 1102   | No documented layout | `d77890ff9d5b`  |
| 1096   | No documented layout | `d77890ff9d5b`  |
| 1088   | No documented layout | `d77890ff9d5b`  |
| 1081   | No documented layout | `d77890ff9d5b`  |
| 1076   | No documented layout | `d77890ff9d5b`  |
| 1069   | No documented layout | `d77890ff9d5b`  |
| 1064   | No documented layout | `d77890ff9d5b`  |
| 1058   | No documented layout | `d77890ff9d5b`  |
| 1051   | No documented layout | `d77890ff9d5b`  |
| 1044   | No documented layout | `d77890ff9d5b`  |
| 1036   | No documented layout | `d77890ff9d5b`  |
| 1026   | No documented layout | `d77890ff9d5b`  |
| 1016   | No documented layout | `d77890ff9d5b`  |
| 1009   | No documented layout | `d77890ff9d5b`  |
| 1005   | No documented layout | `d77890ff9d5b`  |
| 1000   | No documented layout | `d77890ff9d5b`  |
| 998    | No documented layout | `d77890ff9d5b`  |
| 990    | No documented layout | `d77890ff9d5b`  |
| 979    | No documented layout | `d77890ff9d5b`  |
| 972    | No documented layout | `d77890ff9d5b`  |
| 963    | No documented layout | `d77890ff9d5b`  |
| 955    | No documented layout | `d77890ff9d5b`  |
| 946    | No documented layout | `d77890ff9d5b`  |
| 938    | No documented layout | `d77890ff9d5b`  |
| 927    | No documented layout | `d77890ff9d5b`  |
| 911    | No documented layout | `d77890ff9d5b`  |
| 904    | No documented layout | `d77890ff9d5b`  |
| 899    | No documented layout | `d77890ff9d5b`  |
| 894    | No documented layout | `d77890ff9d5b`  |
| 885    | No documented layout | `d77890ff9d5b`  |
| 879    | No documented layout | `d77890ff9d5b`  |
| 872    | No documented layout | `d77890ff9d5b`  |
| 864    | No documented layout | `d77890ff9d5b`  |
| 855    | No documented layout | `d77890ff9d5b`  |
| 853    | No documented layout | `d77890ff9d5b`  |
| 845    | No documented layout | `d77890ff9d5b`  |
| 837    | No documented layout | `d77890ff9d5b`  |
| 829    | No documented layout | `d77890ff9d5b`  |
| 822    | No documented layout | `d77890ff9d5b`  |
| 814    | No documented layout | `d77890ff9d5b`  |
| 805    | No documented layout | `d77890ff9d5b`  |
| 794    | Layout 1             | `d77890ff9d5b`  |
| 787    | Layout 1             | `d77890ff9d5b`  |
| 780    | Layout 1             | `d77890ff9d5b`  |
| 771    | Layout 1             | `d77890ff9d5b`  |
| 760    | Layout 1             | `d77890ff9d5b`  |
| 748    | Layout 1             | `d77890ff9d5b`  |
| 741    | Layout 1             | `d77890ff9d5b`  |
| 736    | Layout 1             | `d77890ff9d5b`  |
| 731    | Layout 1             | `d77890ff9d5b`  |
| 723    | Layout 1             | `d77890ff9d5b`  |
| 711    | Layout 1             | `d77890ff9d5b`  |
| 707    | Layout 1             | `d77890ff9d5b`  |
| 697    | Layout 1             | `d77890ff9d5b`  |
| 689    | Layout 1             | `d77890ff9d5b`  |
| 683    | Layout 1             | `d77890ff9d5b`  |
| 678    | Layout 1             | `d77890ff9d5b`  |
| 670    | Layout 1             | `d77890ff9d5b`  |
| 661    | Layout 1             | `d77890ff9d5b`  |
| 656    | Layout 1             | `d77890ff9d5b`  |
| 652    | Layout 1             | `d77890ff9d5b`  |
| 643    | Layout 1             | `d77890ff9d5b`  |
| 637    | Layout 1             | `d77890ff9d5b`  |
| 630    | Layout 1             | `d77890ff9d5b`  |
| 627    | Layout 1             | `d77890ff9d5b`  |
| 621    | Layout 1             | `d77890ff9d5b`  |
| 617    | Layout 1             | `d77890ff9d5b`  |
| 615    | Layout 1             | `d77890ff9d5b`  |
| 606    | Layout 1             | `d77890ff9d5b`  |
| 599    | Layout 1             | `d77890ff9d5b`  |
| 592    | Layout 1             | `d77890ff9d5b`  |
| 586    | Layout 1             | `d77890ff9d5b`  |
| 577    | Layout 1             | `d77890ff9d5b`  |
| 569    | Layout 1             | `d77890ff9d5b`  |
| 561    | Layout 1             | `d77890ff9d5b`  |
| 554    | Layout 1             | `d77890ff9d5b`  |
| 542    | Layout 1             | `d77890ff9d5b`  |
| 532    | Layout 1             | `d77890ff9d5b`  |
| 531    | Layout 1             | `d77890ff9d5b`  |
| 526    | Layout 1             | `d77890ff9d5b`  |
| 521    | Layout 1             | `d77890ff9d5b`  |
| 517    | Layout 1             | `d77890ff9d5b`  |
| 510    | Layout 1             | `d77890ff9d5b`  |
| 508    | Layout 1             | `d77890ff9d5b`  |
| 504    | Layout 1             | `d77890ff9d5b`  |
| 497    | Layout 1             | `d77890ff9d5b`  |
| 491    | Layout 1             | `d77890ff9d5b`  |
| 485    | Layout 1             | `d77890ff9d5b`  |
| 478    | Layout 1             | `d77890ff9d5b`  |
| 472    | Layout 1             | `d77890ff9d5b`  |
| 466    | Layout 1             | `d77890ff9d5b`  |
| 457    | Layout 1             | `d77890ff9d5b`  |
| 452    | Layout 1             | `d77890ff9d5b`  |
| 449    | Layout 1             | `d77890ff9d5b`  |
| 435    | Layout 1             | `d77890ff9d5b`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role |
| ---------------------------- | -------- | ---- |
| `languagedata_en.loc`        | Optional | The Imperial Steed's name (LOC type 6, `str_id1` = `imperial_steed_character_id`) |
| `characterstaticoffset.dbss` | Optional | Every `characterstatic.dbss` key, so an `imperial_steed_character_id` without a row shows as plain text instead of a link |

Clients 1346 to 2783 ship the table as `servantmating.dbss` with the index
`servantmatingoffset.dbss` (Layouts 1 and 2). The handler reads both names and
shows the index as a table of its own.

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `imperial_steed_character_id`, a character key, to a u32.

### File Layout

| Offset  | Type       | Field | Notes                                   |
| ------- | ---------- | ----- | --------------------------------------- |
| `+0x00` | u32        | count | 34 on client 3474                       |
| `+0x04` | Row[count] | rows  | `count` rows of 22 bytes, ending at EOF |

### Row (22 bytes)

| Offset  | Type | Field            | Notes |
| ------- | ---- | ---------------- | ----- |
| `+0x00` | u32  | key              | Band index; not in key order (36 to 32, 15 to 1, 31 to 16 on client 3474) |
| `+0x04` | u32  | key_dup          | Equals `key` on every row |
| `+0x08` | u16  | average_grade    | Lower end of the band: 0 to 1,150 in steps of 50 for keys 1 to 24, then 1,160 to 1,250 in steps of 10 (client 3474) |
| `+0x0A` | u16  | result_max_grade | 520 to 660 on client 3474 |
| `+0x0C` | u16  | result_min_grade | 460 to 615 on client 3474 |
| `+0x0E` | u32  | imperial_steed_character_id | 31594 on every row (client 3474), the Imperial Steed in `servant.bss` |
| `+0x12` | u32  | imperial_steed_rate | Millionths: 1,600 (0.16%) to 70,000 (7%), rising with `average_grade` (client 3474) |

## Layout 2

`imperial_steed_character_id` is a u16. Clients 2468 to 2783 name the file
`servantmating.dbss` and have the index `servantmatingoffset.dbss`.

### `servantmating.dbss`

| Offset  | Type       | Field | Notes                                   |
| ------- | ---------- | ----- | --------------------------------------- |
| `+0x00` | u32        | count | 24 on client 2468                       |
| `+0x04` | Row[count] | rows  | `count` rows of 20 bytes, ending at EOF |

### Row (20 bytes)

| Offset  | Type | Field            | Notes |
| ------- | ---- | ---------------- | ----- |
| `+0x00` | u32  | key | |
| `+0x04` | u32  | key_dup | |
| `+0x08` | u16  | average_grade | |
| `+0x0A` | u16  | result_max_grade | |
| `+0x0C` | u16  | result_min_grade | |
| `+0x0E` | u16  | imperial_steed_character_id | 31565 on client 2468, 31594 on client 2783 |
| `+0x10` | u32  | imperial_steed_rate | |

### `servantmatingoffset.dbss`

| Offset  | Type              | Field   | Notes                           |
| ------- | ----------------- | ------- | ------------------------------- |
| `+0x00` | u32               | count   | Equals the `servantmating.dbss` count |
| `+0x04` | Offset Row[count] | entries | `count` entries of 12 bytes     |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                  |
| ------- | ---- | ----------- | ------------------------------------------------------ |
| `+0x00` | u32  | key         | The row's `key`                                        |
| `+0x04` | u32  | data_offset | Where the row's `key_dup` starts, 4 bytes into the row |
| `+0x08` | u32  | data_size   | The row from `key_dup` on: 16 bytes, or 10 on Layout 1 |

## Layout 1

No Imperial Steed. Clients 435 to 794 have the row in `servantmating.bss`,
clients 1346 to 2460 in `servantmating.dbss`.

### `servantmating.dbss`

| Offset  | Type       | Field | Notes                                   |
| ------- | ---------- | ----- | --------------------------------------- |
| `+0x00` | u32        | count | 24 on client 1784                       |
| `+0x04` | Row[count] | rows  | `count` rows of 14 bytes, ending at EOF |

### Row (14 bytes)

| Offset  | Type | Field            | Notes |
| ------- | ---- | ---------------- | ----- |
| `+0x00` | u32  | key              | 15 down to 1, then 24 down to 16 |
| `+0x04` | u32  | key_dup          | Equals `key` on every row |
| `+0x08` | u16  | average_grade    | |
| `+0x0A` | u16  | result_max_grade | |
| `+0x0C` | u16  | result_min_grade | |

## Breeding Results

Checked in game on client 3474 (2026-10-20) in the Horse Growth Info
Breed/Exchange Calculator with a tier 8 mare of grade 650 (9890) and a
stallion that puts the pair in band key 12 (`average_grade` 550,
`result_min_grade` 462, `result_max_grade` 535, `imperial_steed_rate`
3,200, the only band with that rate):

- The result grid holds 40 horses in pairs of 2.037% (mare) and 2.963%
  (stallion). `servant.bss` has exactly 40 breeding-result horses
  (`is_mating_result` 1) with a `grade` from 462 to 535: 20 tier 6 mares
  and 20 tier 6 stallions, at grades 490 and 520.
- Under the heading Imperial Steed it shows one mare at 0.32%: 3,200
  millionths, `imperial_steed_rate` of the band. 31594 is a mare
  (`is_male` 0); the calculators' horse list shows it with 31565 under the
  same heading.

The 40 pair chances add up to 100% without the Imperial Steed's 0.32%. How
the client splits mare and stallion chances (40.74% to 59.26% of each
pair here) is not in this file.

## Field Names

The names follow the `ServantMating_Table` sheet of the version 1784 server
datasheets (24 rows, `Index`, `AverageGrade`, `ResultMinGrade`,
`ResultMaxGrade`), matched value by value:

| Column | Field | Equal (client 1784) | Equal (client 3474) |
| ------ | ----- | ------------------- | ------------------- |
| `Index` | `key` | 24 of 24 | 24 of 24 |
| `AverageGrade` | `average_grade` | 24 | 24 |
| `ResultMaxGrade` | `result_max_grade` | 24 | 10 |
| `ResultMinGrade` | `result_min_grade` | 24 | 8 |

The client 3474 misses are rebalances: band 15 (average 700) gives 468 to
600 against 435 to 600 on client 1784, and keys 1 to 11 all give 460 to 520
where client 1784 starts at 155 to 166. The 2016 `gc::ServantMatingStaticStatus`
holds `_key`, `_grade`, `_gradeByMin` and `_gradeByMax`; the file stores the
maximum before the minimum. The sheet has no column for
`imperial_steed_character_id` and `imperial_steed_rate`; their names come
from the in-game check in Breeding Results.
