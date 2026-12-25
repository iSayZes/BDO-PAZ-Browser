# `specialemployeeinfostaticstatus.dbss` Format

## Purpose

The special sailors: one row per sailor that is hired with an item of its
own instead of the Sailor Contract Certificate of the port sailors in
[`employeespawninfo.dbss`](employeespawninfo_dbss.md). Each row holds the
sailor character, the item and count the hire takes, the success rate and
the Korean lines the sailor says when hired and when it refuses. Client
3474 has three: Arkahn (`59101`, Proix's Old Compass), Hetario (`59227`)
and Pacuna (`59228`). Companion
`specialemployeeinfostaticstatusoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                         | Bytes | Records                      | Row bytes                 |
| ------ | -------------- | -------------------------------------------- | ----- | ---------------------------- | ------------------------- |
| 2      | 3561 and later | `specialemployeeinfostaticstatus.dbss`       | 397   | 3 Row, 2 Group               | 89 to 189, 130 on average |
| 2      | 3561 and later | `specialemployeeinfostaticstatusoffset.dbss` | 42    | 3 Offset Row, 2 Offset Group | 10                        |
| 1      | 1346 to 3537   | `specialemployeeinfostaticstatus.dbss`       | 391   | 3 Row, 2 Group               | 87 to 187, 128 on average |
| 1      | 1346 to 3537   | `specialemployeeinfostaticstatusoffset.dbss` | 42    | 3 Offset Row, 2 Offset Group | 10                        |

| Layout | File                                         | Known         | Unknown     |
| ------ | -------------------------------------------- | ------------- | ----------- |
| 2      | `specialemployeeinfostaticstatus.dbss`       | 385 B (97.0%) | 12 B (3.0%) |
| 2      | `specialemployeeinfostaticstatusoffset.dbss` | 42 B (100.0%) | 0 B (0.0%)  |
| 1      | `specialemployeeinfostaticstatus.dbss`       | 379 B (96.9%) | 12 B (3.1%) |
| 1      | `specialemployeeinfostaticstatusoffset.dbss` | 42 B (100.0%) | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `c2be23fbc59c`  |
| 3537   | Layout 1             | `c2be23fbc59c`  |
| 3483   | Layout 1             | `c2be23fbc59c`  |
| 3482   | Layout 1             | `c2be23fbc59c`  |
| 3474   | Layout 1             | `c2be23fbc59c`  |
| 3473   | Layout 1             | `c2be23fbc59c`  |
| 3464   | Layout 1             | `c2be23fbc59c`  |
| 3458   | Layout 1             | `c2be23fbc59c`  |
| 3454   | Layout 1             | `c2be23fbc59c`  |
| 3444   | Layout 1             | `c2be23fbc59c`  |
| 3435   | Layout 1             | `c2be23fbc59c`  |
| 3426   | Layout 1             | `c2be23fbc59c`  |
| 3418   | Layout 1             | `c2be23fbc59c`  |
| 3412   | Layout 1             | `c2be23fbc59c`  |
| 3402   | Layout 1             | `c2be23fbc59c`  |
| 3396   | Layout 1             | `c2be23fbc59c`  |
| 3387   | Layout 1             | `c2be23fbc59c`  |
| 3381   | Layout 1             | `c2be23fbc59c`  |
| 3373   | Layout 1             | `c2be23fbc59c`  |
| 3364   | Layout 1             | `c2be23fbc59c`  |
| 3356   | Layout 1             | `c2be23fbc59c`  |
| 3349   | Layout 1             | `c2be23fbc59c`  |
| 3342   | Layout 1             | `c2be23fbc59c`  |
| 3335   | Layout 1             | `c2be23fbc59c`  |
| 3326   | Layout 1             | `c2be23fbc59c`  |
| 3321   | Layout 1             | `c2be23fbc59c`  |
| 3314   | Layout 1             | `c2be23fbc59c`  |
| 3303   | Layout 1             | `c2be23fbc59c`  |
| 3302   | Layout 1             | `c2be23fbc59c`  |
| 3293   | Layout 1             | `c2be23fbc59c`  |
| 3283   | Layout 1             | `c2be23fbc59c`  |
| 3275   | Layout 1             | `c2be23fbc59c`  |
| 3267   | Layout 1             | `c2be23fbc59c`  |
| 3258   | Layout 1             | `c2be23fbc59c`  |
| 3251   | Layout 1             | `c2be23fbc59c`  |
| 3242   | Layout 1             | `c2be23fbc59c`  |
| 3235   | Layout 1             | `c2be23fbc59c`  |
| 3229   | Layout 1             | `c2be23fbc59c`  |
| 3212   | Layout 1             | `c2be23fbc59c`  |
| 3203   | Layout 1             | `c2be23fbc59c`  |
| 3193   | Layout 1             | `c2be23fbc59c`  |
| 3186   | Layout 1             | `c2be23fbc59c`  |
| 3177   | Layout 1             | `c2be23fbc59c`  |
| 3169   | Layout 1             | `c2be23fbc59c`  |
| 3158   | Layout 1             | `c2be23fbc59c`  |
| 3151   | Layout 1             | `c2be23fbc59c`  |
| 3144   | Layout 1             | `c2be23fbc59c`  |
| 3133   | Layout 1             | `c2be23fbc59c`  |
| 3125   | Layout 1             | `c2be23fbc59c`  |
| 3118   | Layout 1             | `c2be23fbc59c`  |
| 3111   | Layout 1             | `c2be23fbc59c`  |
| 3103   | Layout 1             | `c2be23fbc59c`  |
| 3095   | Layout 1             | `c2be23fbc59c`  |
| 3086   | Layout 1             | `c2be23fbc59c`  |
| 3072   | Layout 1             | `c2be23fbc59c`  |
| 3062   | Layout 1             | `c2be23fbc59c`  |
| 3052   | Layout 1             | `c2be23fbc59c`  |
| 3045   | Layout 1             | `c2be23fbc59c`  |
| 3037   | Layout 1             | `c2be23fbc59c`  |
| 3030   | Layout 1             | `c2be23fbc59c`  |
| 3021   | Layout 1             | `c2be23fbc59c`  |
| 3012   | Layout 1             | `c2be23fbc59c`  |
| 3002   | Layout 1             | `c2be23fbc59c`  |
| 2995   | Layout 1             | `c2be23fbc59c`  |
| 2987   | Layout 1             | `c2be23fbc59c`  |
| 2978   | Layout 1             | `c2be23fbc59c`  |
| 2970   | Layout 1             | `c2be23fbc59c`  |
| 2959   | Layout 1             | `c2be23fbc59c`  |
| 2951   | Layout 1             | `c2be23fbc59c`  |
| 2942   | Layout 1             | `c2be23fbc59c`  |
| 2935   | Layout 1             | `c2be23fbc59c`  |
| 2932   | Layout 1             | `c2be23fbc59c`  |
| 2923   | Layout 1             | `c2be23fbc59c`  |
| 2919   | Layout 1             | `c2be23fbc59c`  |
| 2907   | Layout 1             | `c2be23fbc59c`  |
| 2900   | Layout 1             | `c2be23fbc59c`  |
| 2891   | Layout 1             | `c2be23fbc59c`  |
| 2882   | Layout 1             | `c2be23fbc59c`  |
| 2872   | Layout 1             | `c2be23fbc59c`  |
| 2863   | Layout 1             | `c2be23fbc59c`  |
| 2855   | Layout 1             | `c2be23fbc59c`  |
| 2849   | Layout 1             | `c2be23fbc59c`  |
| 2844   | Layout 1             | `c2be23fbc59c`  |
| 2834   | Layout 1             | `c2be23fbc59c`  |
| 2825   | Layout 1             | `c2be23fbc59c`  |
| 2819   | Layout 1             | `c2be23fbc59c`  |
| 2811   | Layout 1             | `c2be23fbc59c`  |
| 2803   | Layout 1             | `c2be23fbc59c`  |
| 2794   | Layout 1             | `c2be23fbc59c`  |
| 2783   | Layout 1             | `c2be23fbc59c`  |
| 2774   | Layout 1             | `c2be23fbc59c`  |
| 2765   | Layout 1             | `c2be23fbc59c`  |
| 2756   | Layout 1             | `c2be23fbc59c`  |
| 2750   | Layout 1             | `c2be23fbc59c`  |
| 2743   | Layout 1             | `c2be23fbc59c`  |
| 2736   | Layout 1             | `c2be23fbc59c`  |
| 2726   | Layout 1             | `c2be23fbc59c`  |
| 2717   | Layout 1             | `c2be23fbc59c`  |
| 2709   | Layout 1             | `c2be23fbc59c`  |
| 2703   | Layout 1             | `c2be23fbc59c`  |
| 2695   | Layout 1             | `c2be23fbc59c`  |
| 2684   | Layout 1             | `c2be23fbc59c`  |
| 2672   | Layout 1             | `c2be23fbc59c`  |
| 2665   | Layout 1             | `c2be23fbc59c`  |
| 2657   | Layout 1             | `c2be23fbc59c`  |
| 2649   | Layout 1             | `c2be23fbc59c`  |
| 2644   | Layout 1             | `c2be23fbc59c`  |
| 2637   | Layout 1             | `c2be23fbc59c`  |
| 2629   | Layout 1             | `c2be23fbc59c`  |
| 2619   | Layout 1             | `c2be23fbc59c`  |
| 2612   | Layout 1             | `c2be23fbc59c`  |
| 2606   | Layout 1             | `c2be23fbc59c`  |
| 2602   | Layout 1             | `c2be23fbc59c`  |
| 2601   | Layout 1             | `c2be23fbc59c`  |
| 2592   | Layout 1             | `c2be23fbc59c`  |
| 2583   | Layout 1             | `c2be23fbc59c`  |
| 2575   | Layout 1             | `c2be23fbc59c`  |
| 2567   | Layout 1             | `c2be23fbc59c`  |
| 2560   | Layout 1             | `c2be23fbc59c`  |
| 2553   | Layout 1             | `c2be23fbc59c`  |
| 2545   | Layout 1             | `c2be23fbc59c`  |
| 2538   | Layout 1             | `c2be23fbc59c`  |
| 2529   | Layout 1             | `c2be23fbc59c`  |
| 2519   | Layout 1             | `c2be23fbc59c`  |
| 2513   | Layout 1             | `c2be23fbc59c`  |
| 2510   | Layout 1             | `c2be23fbc59c`  |
| 2507   | Layout 1             | `c2be23fbc59c`  |
| 2503   | Layout 1             | `c2be23fbc59c`  |
| 2498   | Layout 1             | `c2be23fbc59c`  |
| 2492   | Layout 1             | `c2be23fbc59c`  |
| 2487   | Layout 1             | `c2be23fbc59c`  |
| 2480   | Layout 1             | `c2be23fbc59c`  |
| 2474   | Layout 1             | `c2be23fbc59c`  |
| 2468   | Layout 1             | `c2be23fbc59c`  |
| 2460   | Layout 1             | `c2be23fbc59c`  |
| 2453   | Layout 1             | `c2be23fbc59c`  |
| 2444   | Layout 1             | `c2be23fbc59c`  |
| 2438   | Layout 1             | `c2be23fbc59c`  |
| 2434   | Layout 1             | `c2be23fbc59c`  |
| 2429   | Layout 1             | `c2be23fbc59c`  |
| 2421   | Layout 1             | `c2be23fbc59c`  |
| 2414   | Layout 1             | `c2be23fbc59c`  |
| 2407   | Layout 1             | `c2be23fbc59c`  |
| 2401   | Layout 1             | `c2be23fbc59c`  |
| 2397   | Layout 1             | `c2be23fbc59c`  |
| 2393   | Layout 1             | `c2be23fbc59c`  |
| 2384   | Layout 1             | `c2be23fbc59c`  |
| 2378   | Layout 1             | `c2be23fbc59c`  |
| 2372   | Layout 1             | `c2be23fbc59c`  |
| 2358   | Layout 1             | `c2be23fbc59c`  |
| 2352   | Layout 1             | `c2be23fbc59c`  |
| 2347   | Layout 1             | `c2be23fbc59c`  |
| 2343   | Layout 1             | `c2be23fbc59c`  |
| 2335   | Layout 1             | `c2be23fbc59c`  |
| 2327   | Layout 1             | `c2be23fbc59c`  |
| 2324   | Layout 1             | `c2be23fbc59c`  |
| 2319   | Layout 1             | `c2be23fbc59c`  |
| 2313   | Layout 1             | `c2be23fbc59c`  |
| 2308   | Layout 1             | `c2be23fbc59c`  |
| 2302   | Layout 1             | `c2be23fbc59c`  |
| 2295   | Layout 1             | `c2be23fbc59c`  |
| 2290   | Layout 1             | `c2be23fbc59c`  |
| 2284   | Layout 1             | `c2be23fbc59c`  |
| 2276   | Layout 1             | `c2be23fbc59c`  |
| 2269   | Layout 1             | `c2be23fbc59c`  |
| 2259   | Layout 1             | `c2be23fbc59c`  |
| 2250   | Layout 1             | `c2be23fbc59c`  |
| 2243   | Layout 1             | `c2be23fbc59c`  |
| 2235   | Layout 1             | `c2be23fbc59c`  |
| 2229   | Layout 1             | `c2be23fbc59c`  |
| 2224   | Layout 1             | `c2be23fbc59c`  |
| 2218   | Layout 1             | `c2be23fbc59c`  |
| 2215   | Layout 1             | `c2be23fbc59c`  |
| 2207   | Layout 1             | `c2be23fbc59c`  |
| 2203   | Layout 1             | `c2be23fbc59c`  |
| 2196   | Layout 1             | `c2be23fbc59c`  |
| 2192   | Layout 1             | `c2be23fbc59c`  |
| 2189   | Layout 1             | `c2be23fbc59c`  |
| 2183   | Layout 1             | `c2be23fbc59c`  |
| 2179   | Layout 1             | `c2be23fbc59c`  |
| 2171   | Layout 1             | `c2be23fbc59c`  |
| 2163   | Layout 1             | `c2be23fbc59c`  |
| 2156   | Layout 1             | `c2be23fbc59c`  |
| 2151   | Layout 1             | `c2be23fbc59c`  |
| 2147   | Layout 1             | `c2be23fbc59c`  |
| 2142   | Layout 1             | `c2be23fbc59c`  |
| 2138   | Layout 1             | `c2be23fbc59c`  |
| 2134   | Layout 1             | `c2be23fbc59c`  |
| 2130   | Layout 1             | `c2be23fbc59c`  |
| 2122   | Layout 1             | `c2be23fbc59c`  |
| 2107   | Layout 1             | `c2be23fbc59c`  |
| 2098   | Layout 1             | `c2be23fbc59c`  |
| 2089   | Layout 1             | `c2be23fbc59c`  |
| 2081   | Layout 1             | `c2be23fbc59c`  |
| 2073   | Layout 1             | `c2be23fbc59c`  |
| 2067   | Layout 1             | `c2be23fbc59c`  |
| 2063   | Layout 1             | `c2be23fbc59c`  |
| 2059   | Layout 1             | `c2be23fbc59c`  |
| 2052   | Layout 1             | `c2be23fbc59c`  |
| 2044   | Layout 1             | `c2be23fbc59c`  |
| 2039   | Layout 1             | `c2be23fbc59c`  |
| 2032   | Layout 1             | `c2be23fbc59c`  |
| 2025   | Layout 1             | `c2be23fbc59c`  |
| 2011   | Layout 1             | `c2be23fbc59c`  |
| 2005   | Layout 1             | `c2be23fbc59c`  |
| 2000   | Layout 1             | `c2be23fbc59c`  |
| 1996   | Layout 1             | `c2be23fbc59c`  |
| 1991   | Layout 1             | `c2be23fbc59c`  |
| 1985   | Layout 1             | `c2be23fbc59c`  |
| 1980   | Layout 1             | `c2be23fbc59c`  |
| 1969   | Layout 1             | `c2be23fbc59c`  |
| 1964   | Layout 1             | `c2be23fbc59c`  |
| 1958   | Layout 1             | `c2be23fbc59c`  |
| 1950   | Layout 1             | `c2be23fbc59c`  |
| 1945   | Layout 1             | `c2be23fbc59c`  |
| 1937   | Layout 1             | `c2be23fbc59c`  |
| 1933   | Layout 1             | `c2be23fbc59c`  |
| 1927   | Layout 1             | `c2be23fbc59c`  |
| 1921   | Layout 1             | `c2be23fbc59c`  |
| 1914   | Layout 1             | `c2be23fbc59c`  |
| 1908   | Layout 1             | `c2be23fbc59c`  |
| 1897   | Layout 1             | `c2be23fbc59c`  |
| 1892   | Layout 1             | `c2be23fbc59c`  |
| 1886   | Layout 1             | `c2be23fbc59c`  |
| 1881   | Layout 1             | `c2be23fbc59c`  |
| 1871   | Layout 1             | `c2be23fbc59c`  |
| 1866   | Layout 1             | `c2be23fbc59c`  |
| 1862   | Layout 1             | `c2be23fbc59c`  |
| 1854   | Layout 1             | `c2be23fbc59c`  |
| 1846   | Layout 1             | `c2be23fbc59c`  |
| 1838   | Layout 1             | `c2be23fbc59c`  |
| 1832   | Layout 1             | `c2be23fbc59c`  |
| 1826   | Layout 1             | `c2be23fbc59c`  |
| 1822   | Layout 1             | `c2be23fbc59c`  |
| 1818   | Layout 1             | `c2be23fbc59c`  |
| 1804   | Layout 1             | `c2be23fbc59c`  |
| 1794   | Layout 1             | `c2be23fbc59c`  |
| 1790   | Layout 1             | `c2be23fbc59c`  |
| 1784   | Layout 1             | `c2be23fbc59c`  |
| 1774   | Layout 1             | `c2be23fbc59c`  |
| 1771   | Layout 1             | `c2be23fbc59c`  |
| 1762   | Layout 1             | `c2be23fbc59c`  |
| 1759   | Layout 1             | `c2be23fbc59c`  |
| 1754   | Layout 1             | `c2be23fbc59c`  |
| 1749   | Layout 1             | `c2be23fbc59c`  |
| 1743   | Layout 1             | `c2be23fbc59c`  |
| 1737   | Layout 1             | `c2be23fbc59c`  |
| 1731   | Layout 1             | `c2be23fbc59c`  |
| 1725   | Layout 1             | `c2be23fbc59c`  |
| 1717   | Layout 1             | `c2be23fbc59c`  |
| 1710   | Layout 1             | `c2be23fbc59c`  |
| 1704   | Layout 1             | `c2be23fbc59c`  |
| 1698   | Layout 1             | `c2be23fbc59c`  |
| 1690   | Layout 1             | `c2be23fbc59c`  |
| 1685   | Layout 1             | `c2be23fbc59c`  |
| 1680   | Layout 1             | `c2be23fbc59c`  |
| 1674   | Layout 1             | `c2be23fbc59c`  |
| 1668   | Layout 1             | `c2be23fbc59c`  |
| 1659   | Layout 1             | `c2be23fbc59c`  |
| 1649   | Layout 1             | `c2be23fbc59c`  |
| 1642   | Layout 1             | `c2be23fbc59c`  |
| 1636   | Layout 1             | `c2be23fbc59c`  |
| 1628   | Layout 1             | `c2be23fbc59c`  |
| 1622   | Layout 1             | `c2be23fbc59c`  |
| 1614   | Layout 1             | `c2be23fbc59c`  |
| 1608   | Layout 1             | `c2be23fbc59c`  |
| 1602   | Layout 1             | `c2be23fbc59c`  |
| 1598   | Layout 1             | `c2be23fbc59c`  |
| 1594   | Layout 1             | `c2be23fbc59c`  |
| 1590   | Layout 1             | `c2be23fbc59c`  |
| 1587   | Layout 1             | `c2be23fbc59c`  |
| 1584   | Layout 1             | `c2be23fbc59c`  |
| 1579   | Layout 1             | `c2be23fbc59c`  |
| 1572   | Layout 1             | `c2be23fbc59c`  |
| 1565   | Layout 1             | `c2be23fbc59c`  |
| 1559   | Layout 1             | `c2be23fbc59c`  |
| 1554   | Layout 1             | `c2be23fbc59c`  |
| 1547   | Layout 1             | `c2be23fbc59c`  |
| 1537   | Layout 1             | `c2be23fbc59c`  |
| 1529   | Layout 1             | `c2be23fbc59c`  |
| 1524   | Layout 1             | `c2be23fbc59c`  |
| 1519   | Layout 1             | `c2be23fbc59c`  |
| 1509   | Layout 1             | `c2be23fbc59c`  |
| 1506   | Layout 1             | `c2be23fbc59c`  |
| 1504   | Layout 1             | `c2be23fbc59c`  |
| 1500   | Layout 1             | `c2be23fbc59c`  |
| 1493   | Layout 1             | `c2be23fbc59c`  |
| 1489   | Layout 1             | `c2be23fbc59c`  |
| 1485   | Layout 1             | `c2be23fbc59c`  |
| 1481   | Layout 1             | `c2be23fbc59c`  |
| 1474   | Layout 1             | `c2be23fbc59c`  |
| 1466   | Layout 1             | `c2be23fbc59c`  |
| 1462   | Layout 1             | `c2be23fbc59c`  |
| 1459   | Layout 1             | `c2be23fbc59c`  |
| 1453   | Layout 1             | `c2be23fbc59c`  |
| 1450   | Layout 1             | `c2be23fbc59c`  |
| 1445   | Layout 1             | `c2be23fbc59c`  |
| 1439   | Layout 1             | `c2be23fbc59c`  |
| 1433   | Layout 1             | `c2be23fbc59c`  |
| 1430   | Layout 1             | `c2be23fbc59c`  |
| 1426   | Layout 1             | `c2be23fbc59c`  |
| 1421   | Layout 1             | `c2be23fbc59c`  |
| 1417   | Layout 1             | `c2be23fbc59c`  |
| 1416   | Layout 1             | `c2be23fbc59c`  |
| 1409   | Layout 1             | `c2be23fbc59c`  |
| 1405   | Layout 1             | `c2be23fbc59c`  |
| 1401   | Layout 1             | `c2be23fbc59c`  |
| 1396   | Layout 1             | `c2be23fbc59c`  |
| 1391   | Layout 1             | `c2be23fbc59c`  |
| 1390   | Layout 1             | `c2be23fbc59c`  |
| 1386   | Layout 1             | `c2be23fbc59c`  |
| 1381   | Layout 1             | `c2be23fbc59c`  |
| 1379   | Layout 1             | `c2be23fbc59c`  |
| 1372   | Layout 1             | `c2be23fbc59c`  |
| 1366   | Layout 1             | `c2be23fbc59c`  |
| 1364   | Layout 1             | `c2be23fbc59c`  |
| 1363   | Layout 1             | `c2be23fbc59c`  |
| 1360   | Layout 1             | `c2be23fbc59c`  |
| 1358   | Layout 1             | `c2be23fbc59c`  |
| 1355   | Layout 1             | `c2be23fbc59c`  |
| 1351   | Layout 1             | `c2be23fbc59c`  |
| 1348   | Layout 1             | `c2be23fbc59c`  |
| 1346   | Layout 1             | `c2be23fbc59c`  |
| 1341   | No documented layout | `c2be23fbc59c`  |
| 1340   | No documented layout | `c2be23fbc59c`  |
| 1338   | No documented layout | `c2be23fbc59c`  |
| 1335   | No documented layout | `c2be23fbc59c`  |
| 1333   | No documented layout | `c2be23fbc59c`  |
| 1329   | No documented layout | `c2be23fbc59c`  |
| 1327   | No documented layout | `c2be23fbc59c`  |
| 1324   | No documented layout | `c2be23fbc59c`  |
| 1321   | No documented layout | `c2be23fbc59c`  |
| 1319   | No documented layout | `c2be23fbc59c`  |
| 1318   | No documented layout | `c2be23fbc59c`  |
| 1316   | No documented layout | `c2be23fbc59c`  |
| 1313   | No documented layout | `c2be23fbc59c`  |
| 1311   | No documented layout | `c2be23fbc59c`  |
| 1309   | No documented layout | `c2be23fbc59c`  |
| 1304   | No documented layout | `c2be23fbc59c`  |
| 1292   | No documented layout | `c2be23fbc59c`  |
| 1286   | No documented layout | `c2be23fbc59c`  |
| 1280   | No documented layout | `c2be23fbc59c`  |
| 1276   | No documented layout | `c2be23fbc59c`  |
| 1267   | No documented layout | `c2be23fbc59c`  |
| 1261   | No file              | `c2be23fbc59c`  |
| 1256   | No file              | `c2be23fbc59c`  |
| 1250   | No file              | `c2be23fbc59c`  |
| 1246   | No file              | `c2be23fbc59c`  |
| 1239   | No file              | `c2be23fbc59c`  |
| 1230   | No file              | `c2be23fbc59c`  |
| 1226   | No file              | `c2be23fbc59c`  |
| 1220   | No file              | `c2be23fbc59c`  |
| 1217   | No file              | `c2be23fbc59c`  |
| 1211   | No file              | `c2be23fbc59c`  |
| 1210   | No file              | `c2be23fbc59c`  |
| 1208   | No file              | `c2be23fbc59c`  |
| 1203   | No file              | `c2be23fbc59c`  |
| 1197   | No file              | `c2be23fbc59c`  |
| 1194   | No file              | `c2be23fbc59c`  |
| 1192   | No file              | `c2be23fbc59c`  |
| 1187   | No file              | `c2be23fbc59c`  |
| 1183   | No file              | `c2be23fbc59c`  |
| 1177   | No file              | `c2be23fbc59c`  |
| 1173   | No file              | `c2be23fbc59c`  |
| 1167   | No file              | `c2be23fbc59c`  |
| 1164   | No file              | `c2be23fbc59c`  |
| 1156   | No file              | `c2be23fbc59c`  |
| 1149   | No file              | `c2be23fbc59c`  |
| 1144   | No file              | `c2be23fbc59c`  |
| 1137   | No file              | `c2be23fbc59c`  |
| 1132   | No file              | `c2be23fbc59c`  |
| 1127   | No file              | `c2be23fbc59c`  |
| 1122   | No file              | `c2be23fbc59c`  |
| 1118   | No file              | `c2be23fbc59c`  |
| 1114   | No file              | `c2be23fbc59c`  |
| 1109   | No file              | `c2be23fbc59c`  |
| 1102   | No file              | `c2be23fbc59c`  |
| 1096   | No file              | `c2be23fbc59c`  |
| 1088   | No file              | `c2be23fbc59c`  |
| 1081   | No file              | `c2be23fbc59c`  |
| 1076   | No file              | `c2be23fbc59c`  |
| 1069   | No file              | `c2be23fbc59c`  |
| 1064   | No file              | `c2be23fbc59c`  |
| 1058   | No file              | `c2be23fbc59c`  |
| 1051   | No file              | `c2be23fbc59c`  |
| 1044   | No file              | `c2be23fbc59c`  |
| 1036   | No file              | `c2be23fbc59c`  |
| 1026   | No file              | `c2be23fbc59c`  |
| 1016   | No file              | `c2be23fbc59c`  |
| 1009   | No file              | `c2be23fbc59c`  |
| 1005   | No file              | `c2be23fbc59c`  |
| 1000   | No file              | `c2be23fbc59c`  |
| 998    | No file              | `c2be23fbc59c`  |
| 990    | No file              | `c2be23fbc59c`  |
| 979    | No file              | `c2be23fbc59c`  |
| 972    | No file              | `c2be23fbc59c`  |
| 963    | No file              | `c2be23fbc59c`  |
| 955    | No file              | `c2be23fbc59c`  |
| 946    | No file              | `c2be23fbc59c`  |
| 938    | No file              | `c2be23fbc59c`  |
| 927    | No file              | `c2be23fbc59c`  |
| 911    | No file              | `c2be23fbc59c`  |
| 904    | No file              | `c2be23fbc59c`  |
| 899    | No file              | `c2be23fbc59c`  |
| 894    | No file              | `c2be23fbc59c`  |
| 885    | No file              | `c2be23fbc59c`  |
| 879    | No file              | `c2be23fbc59c`  |
| 872    | No file              | `c2be23fbc59c`  |
| 864    | No file              | `c2be23fbc59c`  |
| 855    | No file              | `c2be23fbc59c`  |
| 853    | No file              | `c2be23fbc59c`  |
| 845    | No file              | `c2be23fbc59c`  |
| 837    | No file              | `c2be23fbc59c`  |
| 829    | No file              | `c2be23fbc59c`  |
| 822    | No file              | `c2be23fbc59c`  |
| 814    | No file              | `c2be23fbc59c`  |
| 805    | No file              | `c2be23fbc59c`  |
| 794    | No file              | `c2be23fbc59c`  |
| 787    | No file              | `c2be23fbc59c`  |
| 780    | No file              | `c2be23fbc59c`  |
| 771    | No file              | `c2be23fbc59c`  |
| 760    | No file              | `c2be23fbc59c`  |
| 748    | No file              | `c2be23fbc59c`  |
| 741    | No file              | `c2be23fbc59c`  |
| 736    | No file              | `c2be23fbc59c`  |
| 731    | No file              | `c2be23fbc59c`  |
| 723    | No file              | `c2be23fbc59c`  |
| 711    | No file              | `c2be23fbc59c`  |
| 707    | No file              | `c2be23fbc59c`  |
| 697    | No file              | `c2be23fbc59c`  |
| 689    | No file              | `c2be23fbc59c`  |
| 683    | No file              | `c2be23fbc59c`  |
| 678    | No file              | `c2be23fbc59c`  |
| 670    | No file              | `c2be23fbc59c`  |
| 661    | No file              | `c2be23fbc59c`  |
| 656    | No file              | `c2be23fbc59c`  |
| 652    | No file              | `c2be23fbc59c`  |
| 643    | No file              | `c2be23fbc59c`  |
| 637    | No file              | `c2be23fbc59c`  |
| 630    | No file              | `c2be23fbc59c`  |
| 627    | No file              | `c2be23fbc59c`  |
| 621    | No file              | `c2be23fbc59c`  |
| 617    | No file              | `c2be23fbc59c`  |
| 615    | No file              | `c2be23fbc59c`  |
| 606    | No file              | `c2be23fbc59c`  |
| 599    | No file              | `c2be23fbc59c`  |
| 592    | No file              | `c2be23fbc59c`  |
| 586    | No file              | `c2be23fbc59c`  |
| 577    | No file              | `c2be23fbc59c`  |
| 569    | No file              | `c2be23fbc59c`  |
| 561    | No file              | `c2be23fbc59c`  |
| 554    | No file              | `c2be23fbc59c`  |
| 542    | No file              | `c2be23fbc59c`  |
| 532    | No file              | `c2be23fbc59c`  |
| 531    | No file              | `c2be23fbc59c`  |
| 526    | No file              | `c2be23fbc59c`  |
| 521    | No file              | `c2be23fbc59c`  |
| 517    | No file              | `c2be23fbc59c`  |
| 510    | No file              | `c2be23fbc59c`  |
| 508    | No file              | `c2be23fbc59c`  |
| 504    | No file              | `c2be23fbc59c`  |
| 497    | No file              | `c2be23fbc59c`  |
| 491    | No file              | `c2be23fbc59c`  |
| 485    | No file              | `c2be23fbc59c`  |
| 478    | No file              | `c2be23fbc59c`  |
| 472    | No file              | `c2be23fbc59c`  |
| 466    | No file              | `c2be23fbc59c`  |
| 457    | No file              | `c2be23fbc59c`  |
| 452    | No file              | `c2be23fbc59c`  |
| 449    | No file              | `c2be23fbc59c`  |
| 435    | No file              | `c2be23fbc59c`  |

<!-- versions:end -->

## Companion Files

| File                                              | Required | Role                                                                |
| ------------------------------------------------- | -------- | ------------------------------------------------------------------- |
| `specialemployeeinfostaticstatusoffset.dbss`      | Optional | `type -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| [`characterstatic.dbss`](characterstatic_dbss.md) | Optional | The character a `character_key` names; the handler links each key to its row |
| `languagedata_en.loc`                             | Optional | Sailor names (LOC type `6`) and item names (LOC type `0`)            |

LOC type 70, which holds the lines of the port sailors, has no lines for
these three characters on client 3474; the handler shows the inline
Korean text.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset  | Type         | Field  | Notes                                                     |
| ------- | ------------ | ------ | --------------------------------------------------------- |
| `+0x00` | Group[..end] | groups | Back to back to the end of the file; see Group            |

The file has no group count; `specialemployeeinfostaticstatusoffset.dbss`
stores it. Client 3474 has two groups, the second empty (its count `0` is
the last 4 bytes of the file); client 1784 has one.

### Group (variable: 4 bytes + rows)

| Offset  | Type       | Field | Notes                                 |
| ------- | ---------- | ----- | ------------------------------------- |
| `+0x00` | u32        | count | Number of rows in the group           |
| `+0x04` | Row[count] | rows  | See Row                               |

### Row (variable: 43 bytes + line text)

| Offset                       | Type  | Field                          | Notes                                                                 |
| ---------------------------- | ----- | ------------------------------ | --------------------------------------------------------------------- |
| `+0x00`                      | u8    | category                       | `0` on every row of clients 1784 and 3474                              |
| `+0x01`                      | u16   | type                           | Row key, `21` to `23` on client 3474; see Open Questions               |
| `+0x03`                      | u32   | character_key                  | The sailor character                                                  |
| `+0x07`                      | u32   | need_item_key                  | Item the hire takes (LOC type `0`)                                    |
| `+0x0B`                      | u64   | need_item_count                | `1` on every row of client 3474                                       |
| `+0x13`                      | u32   | employ_success_rate            | Out of 1,000,000; `1000000` (100%) on every row of client 3474         |
| `+0x17`                      | str16 | employ_success_word_kr         | Korean line when the sailor is hired; real line breaks (`0x0A`)        |
| `employ_success_word_kr+0x00` | str16 | employ_fail_word_kr            | Korean line when the hire fails                                       |
| `employ_fail_word_kr+0x00`   | u32   | unknown_employ_fail_word_kr_00 | `0` on every row of clients 1784 and 3474; the row ends after it       |

### `specialemployeeinfostaticstatusoffset.dbss`

Offset table into `specialemployeeinfostaticstatus.dbss` with a group
count before the same groups (no PABR magic, no trailer).

| Offset  | Type                       | Field       | Notes                                                    |
| ------- | -------------------------- | ----------- | -------------------------------------------------------- |
| `+0x00` | u32                        | group_count | Number of groups; `2` on client 3474, `1` on client 1784 |
| `+0x04` | Offset Group[group_count]  | groups      | See Offset Group                                         |

### Offset Group (variable: 4 bytes + rows)

| Offset  | Type              | Field | Notes                                                    |
| ------- | ----------------- | ----- | -------------------------------------------------------- |
| `+0x00` | u32               | count | Equals the `count` of the same group in the main file    |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                                           |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                           |
| ------- | ---- | ----------- | --------------------------------------------------------------- |
| `+0x00` | u16  | type        | Key of the row it points at                                     |
| `+0x02` | u32  | data_offset | Absolute offset of the row in the main file, at `category`      |
| `+0x06` | u32  | data_size   | Row size in bytes, `category` to `unknown_employ_fail_word_kr_00` |

The index rows are in file order; on clients 1784 and 3474 every index
row points at the row with its type, and the rows and group counts fill
the main file.

## Layout 1

`character_key` is a u16.

### Row (variable: 41 bytes + line text)

| Offset                       | Type  | Field                          | Notes                                                                 |
| ---------------------------- | ----- | ------------------------------ | --------------------------------------------------------------------- |
| `+0x00`                      | u8    | category | |
| `+0x01`                      | u16   | type | |
| `+0x03`                      | u16   | character_key | |
| `+0x05`                      | u32   | need_item_key | |
| `+0x09`                      | u64   | need_item_count | |
| `+0x11`                      | u32   | employ_success_rate | |
| `+0x15`                      | str16 | employ_success_word_kr | |
| `employ_success_word_kr+0x00` | str16 | employ_fail_word_kr | |
| `employ_fail_word_kr+0x00`   | u32   | unknown_employ_fail_word_kr_00 | |

## Field Names

The `SpecialEmployee_Table` sheet of a private server's `DataSheets.bexcel`
on client 1784 has the columns `Category`, `Type`, `CharacterKey`,
`ActionIndex`, `EmploySuccessRate`, `NeedItemKey`, `NeedItemCount`,
`EmploySuccessWord` and `EmployFailWord`. Its three rows match the file on
all three types and on every column but `ActionIndex`, on client 1784 and
on client 3474; the file stores the columns in its own order. `Category`
is `0` on every row of the sheet and the file, so `category` rests on the
column order alone. `ActionIndex` holds the same values as `Type` (`21` to
`23`), so it has no field of its own in the file, or it is the field named
`type` here. No client Lua names the table, and the 2016 client's debug
symbols have no struct for it.

## Notes

- The row tail matches the hire block of
  [`employeespawninfo.dbss`](employeespawninfo_dbss.md): an item key, a u64
  count, a u32 `1000000`, two Korean lines and a u32 `0`. There the
  `1000000` before the lines is `unknown_28`.
- The hire items of Hetario (`65623`) and Pacuna (`65622`) are named
  `NO USE` in LOC type 0 on client 3474; their descriptions call them a
  fishing rod of the Otters and a honey jar of the Papus.

## Open Questions

### Type or ActionIndex

The u16 at `+0x01` holds `21`, `22` and `23`, the values of both the
`Type` and the `ActionIndex` column of the sheet. A row where the two
differ would show which one the file keeps.

### What the Groups Are

Client 3474 adds a second, empty group that client 1784 does not have.
The groups may split the rows by `category`: every row is in the first
group and has `category` `0`. A row with another category would test it.
