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
| 4      | 3561 and later | `specialemployeeinfostaticstatus.dbss`       | 397   | 2 Group, 3 Row               | 89 to 189, 130 on average |
| 4      | 3561 and later | `specialemployeeinfostaticstatusoffset.dbss` | 42    | 3 Offset Row, 2 Offset Group | 10                        |
| 3      | 1346 to 3537   | `specialemployeeinfostaticstatus.dbss`       | 391   | 3 Row, 2 Group               | 87 to 187, 128 on average |
| 3      | 1346 to 3537   | `specialemployeeinfostaticstatusoffset.dbss` | 42    | 3 Offset Row, 2 Offset Group | 10                        |
| 2      | 1280 to 1341   | `specialemployeeinfostaticstatus.dbss`       | 195   | 1 Row, 1 Group               | 187                       |
| 2      | 1280 to 1341   | `specialemployeeinfostaticstatusoffset.dbss` | 18    | 1 Offset Row, 1 Offset Group | 10                        |
| 1      | 1267 to 1276   | `specialemployeeinfostaticstatus.dbss`       | 191   | 1 Row, 1 Group               | 183                       |
| 1      | 1267 to 1276   | `specialemployeeinfostaticstatusoffset.dbss` | 18    | 1 Offset Row, 1 Offset Group | 10                        |

| Layout | File                                         | Known          | Unknown    |
| ------ | -------------------------------------------- | -------------- | ---------- |
| 4      | `specialemployeeinfostaticstatus.dbss`       | 397 B (100.0%) | 0 B (0.0%) |
| 4      | `specialemployeeinfostaticstatusoffset.dbss` | 42 B (100.0%)  | 0 B (0.0%) |
| 3      | `specialemployeeinfostaticstatus.dbss`       | 391 B (100.0%) | 0 B (0.0%) |
| 3      | `specialemployeeinfostaticstatusoffset.dbss` | 42 B (100.0%)  | 0 B (0.0%) |
| 2      | `specialemployeeinfostaticstatus.dbss`       | 195 B (100.0%) | 0 B (0.0%) |
| 2      | `specialemployeeinfostaticstatusoffset.dbss` | 18 B (100.0%)  | 0 B (0.0%) |
| 1      | `specialemployeeinfostaticstatus.dbss`       | 191 B (100.0%) | 0 B (0.0%) |
| 1      | `specialemployeeinfostaticstatusoffset.dbss` | 18 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `fc53d846dfb1`  |
| 3561   | Layout 4 | `fc53d846dfb1`  |
| 3537   | Layout 3 | `fc53d846dfb1`  |
| 3483   | Layout 3 | `fc53d846dfb1`  |
| 3482   | Layout 3 | `fc53d846dfb1`  |
| 3474   | Layout 3 | `fc53d846dfb1`  |
| 3473   | Layout 3 | `fc53d846dfb1`  |
| 3464   | Layout 3 | `fc53d846dfb1`  |
| 3458   | Layout 3 | `fc53d846dfb1`  |
| 3454   | Layout 3 | `fc53d846dfb1`  |
| 3444   | Layout 3 | `fc53d846dfb1`  |
| 3435   | Layout 3 | `fc53d846dfb1`  |
| 3426   | Layout 3 | `fc53d846dfb1`  |
| 3418   | Layout 3 | `fc53d846dfb1`  |
| 3412   | Layout 3 | `fc53d846dfb1`  |
| 3402   | Layout 3 | `fc53d846dfb1`  |
| 3396   | Layout 3 | `fc53d846dfb1`  |
| 3387   | Layout 3 | `fc53d846dfb1`  |
| 3381   | Layout 3 | `fc53d846dfb1`  |
| 3373   | Layout 3 | `fc53d846dfb1`  |
| 3364   | Layout 3 | `fc53d846dfb1`  |
| 3356   | Layout 3 | `fc53d846dfb1`  |
| 3349   | Layout 3 | `fc53d846dfb1`  |
| 3342   | Layout 3 | `fc53d846dfb1`  |
| 3335   | Layout 3 | `fc53d846dfb1`  |
| 3326   | Layout 3 | `fc53d846dfb1`  |
| 3321   | Layout 3 | `fc53d846dfb1`  |
| 3314   | Layout 3 | `fc53d846dfb1`  |
| 3303   | Layout 3 | `fc53d846dfb1`  |
| 3302   | Layout 3 | `fc53d846dfb1`  |
| 3293   | Layout 3 | `fc53d846dfb1`  |
| 3283   | Layout 3 | `fc53d846dfb1`  |
| 3275   | Layout 3 | `fc53d846dfb1`  |
| 3267   | Layout 3 | `fc53d846dfb1`  |
| 3258   | Layout 3 | `fc53d846dfb1`  |
| 3251   | Layout 3 | `fc53d846dfb1`  |
| 3242   | Layout 3 | `fc53d846dfb1`  |
| 3235   | Layout 3 | `fc53d846dfb1`  |
| 3229   | Layout 3 | `fc53d846dfb1`  |
| 3212   | Layout 3 | `fc53d846dfb1`  |
| 3203   | Layout 3 | `fc53d846dfb1`  |
| 3193   | Layout 3 | `fc53d846dfb1`  |
| 3186   | Layout 3 | `fc53d846dfb1`  |
| 3177   | Layout 3 | `fc53d846dfb1`  |
| 3169   | Layout 3 | `fc53d846dfb1`  |
| 3158   | Layout 3 | `fc53d846dfb1`  |
| 3151   | Layout 3 | `fc53d846dfb1`  |
| 3144   | Layout 3 | `fc53d846dfb1`  |
| 3133   | Layout 3 | `fc53d846dfb1`  |
| 3125   | Layout 3 | `fc53d846dfb1`  |
| 3118   | Layout 3 | `fc53d846dfb1`  |
| 3111   | Layout 3 | `fc53d846dfb1`  |
| 3103   | Layout 3 | `fc53d846dfb1`  |
| 3095   | Layout 3 | `fc53d846dfb1`  |
| 3086   | Layout 3 | `fc53d846dfb1`  |
| 3072   | Layout 3 | `fc53d846dfb1`  |
| 3062   | Layout 3 | `fc53d846dfb1`  |
| 3052   | Layout 3 | `fc53d846dfb1`  |
| 3045   | Layout 3 | `fc53d846dfb1`  |
| 3037   | Layout 3 | `fc53d846dfb1`  |
| 3030   | Layout 3 | `fc53d846dfb1`  |
| 3021   | Layout 3 | `fc53d846dfb1`  |
| 3012   | Layout 3 | `fc53d846dfb1`  |
| 3002   | Layout 3 | `fc53d846dfb1`  |
| 2995   | Layout 3 | `fc53d846dfb1`  |
| 2987   | Layout 3 | `fc53d846dfb1`  |
| 2978   | Layout 3 | `fc53d846dfb1`  |
| 2970   | Layout 3 | `fc53d846dfb1`  |
| 2959   | Layout 3 | `fc53d846dfb1`  |
| 2951   | Layout 3 | `fc53d846dfb1`  |
| 2942   | Layout 3 | `fc53d846dfb1`  |
| 2935   | Layout 3 | `fc53d846dfb1`  |
| 2932   | Layout 3 | `fc53d846dfb1`  |
| 2923   | Layout 3 | `fc53d846dfb1`  |
| 2919   | Layout 3 | `fc53d846dfb1`  |
| 2907   | Layout 3 | `fc53d846dfb1`  |
| 2900   | Layout 3 | `fc53d846dfb1`  |
| 2891   | Layout 3 | `fc53d846dfb1`  |
| 2882   | Layout 3 | `fc53d846dfb1`  |
| 2872   | Layout 3 | `fc53d846dfb1`  |
| 2863   | Layout 3 | `fc53d846dfb1`  |
| 2855   | Layout 3 | `fc53d846dfb1`  |
| 2849   | Layout 3 | `fc53d846dfb1`  |
| 2844   | Layout 3 | `fc53d846dfb1`  |
| 2834   | Layout 3 | `fc53d846dfb1`  |
| 2825   | Layout 3 | `fc53d846dfb1`  |
| 2819   | Layout 3 | `fc53d846dfb1`  |
| 2811   | Layout 3 | `fc53d846dfb1`  |
| 2803   | Layout 3 | `fc53d846dfb1`  |
| 2794   | Layout 3 | `fc53d846dfb1`  |
| 2783   | Layout 3 | `fc53d846dfb1`  |
| 2774   | Layout 3 | `fc53d846dfb1`  |
| 2765   | Layout 3 | `fc53d846dfb1`  |
| 2756   | Layout 3 | `fc53d846dfb1`  |
| 2750   | Layout 3 | `fc53d846dfb1`  |
| 2743   | Layout 3 | `fc53d846dfb1`  |
| 2736   | Layout 3 | `fc53d846dfb1`  |
| 2726   | Layout 3 | `fc53d846dfb1`  |
| 2717   | Layout 3 | `fc53d846dfb1`  |
| 2709   | Layout 3 | `fc53d846dfb1`  |
| 2703   | Layout 3 | `fc53d846dfb1`  |
| 2695   | Layout 3 | `fc53d846dfb1`  |
| 2684   | Layout 3 | `fc53d846dfb1`  |
| 2672   | Layout 3 | `fc53d846dfb1`  |
| 2665   | Layout 3 | `fc53d846dfb1`  |
| 2657   | Layout 3 | `fc53d846dfb1`  |
| 2649   | Layout 3 | `fc53d846dfb1`  |
| 2644   | Layout 3 | `fc53d846dfb1`  |
| 2637   | Layout 3 | `fc53d846dfb1`  |
| 2629   | Layout 3 | `fc53d846dfb1`  |
| 2619   | Layout 3 | `fc53d846dfb1`  |
| 2612   | Layout 3 | `fc53d846dfb1`  |
| 2606   | Layout 3 | `fc53d846dfb1`  |
| 2602   | Layout 3 | `fc53d846dfb1`  |
| 2601   | Layout 3 | `fc53d846dfb1`  |
| 2592   | Layout 3 | `fc53d846dfb1`  |
| 2583   | Layout 3 | `fc53d846dfb1`  |
| 2575   | Layout 3 | `fc53d846dfb1`  |
| 2567   | Layout 3 | `fc53d846dfb1`  |
| 2560   | Layout 3 | `fc53d846dfb1`  |
| 2553   | Layout 3 | `fc53d846dfb1`  |
| 2545   | Layout 3 | `fc53d846dfb1`  |
| 2538   | Layout 3 | `fc53d846dfb1`  |
| 2529   | Layout 3 | `fc53d846dfb1`  |
| 2519   | Layout 3 | `fc53d846dfb1`  |
| 2513   | Layout 3 | `fc53d846dfb1`  |
| 2510   | Layout 3 | `fc53d846dfb1`  |
| 2507   | Layout 3 | `fc53d846dfb1`  |
| 2503   | Layout 3 | `fc53d846dfb1`  |
| 2498   | Layout 3 | `fc53d846dfb1`  |
| 2492   | Layout 3 | `fc53d846dfb1`  |
| 2487   | Layout 3 | `fc53d846dfb1`  |
| 2480   | Layout 3 | `fc53d846dfb1`  |
| 2474   | Layout 3 | `fc53d846dfb1`  |
| 2468   | Layout 3 | `fc53d846dfb1`  |
| 2460   | Layout 3 | `fc53d846dfb1`  |
| 2453   | Layout 3 | `fc53d846dfb1`  |
| 2444   | Layout 3 | `fc53d846dfb1`  |
| 2438   | Layout 3 | `fc53d846dfb1`  |
| 2434   | Layout 3 | `fc53d846dfb1`  |
| 2429   | Layout 3 | `fc53d846dfb1`  |
| 2421   | Layout 3 | `fc53d846dfb1`  |
| 2414   | Layout 3 | `fc53d846dfb1`  |
| 2407   | Layout 3 | `fc53d846dfb1`  |
| 2401   | Layout 3 | `fc53d846dfb1`  |
| 2397   | Layout 3 | `fc53d846dfb1`  |
| 2393   | Layout 3 | `fc53d846dfb1`  |
| 2384   | Layout 3 | `fc53d846dfb1`  |
| 2378   | Layout 3 | `fc53d846dfb1`  |
| 2372   | Layout 3 | `fc53d846dfb1`  |
| 2358   | Layout 3 | `fc53d846dfb1`  |
| 2352   | Layout 3 | `fc53d846dfb1`  |
| 2347   | Layout 3 | `fc53d846dfb1`  |
| 2343   | Layout 3 | `fc53d846dfb1`  |
| 2335   | Layout 3 | `fc53d846dfb1`  |
| 2327   | Layout 3 | `fc53d846dfb1`  |
| 2324   | Layout 3 | `fc53d846dfb1`  |
| 2319   | Layout 3 | `fc53d846dfb1`  |
| 2313   | Layout 3 | `fc53d846dfb1`  |
| 2308   | Layout 3 | `fc53d846dfb1`  |
| 2302   | Layout 3 | `fc53d846dfb1`  |
| 2295   | Layout 3 | `fc53d846dfb1`  |
| 2290   | Layout 3 | `fc53d846dfb1`  |
| 2284   | Layout 3 | `fc53d846dfb1`  |
| 2276   | Layout 3 | `fc53d846dfb1`  |
| 2269   | Layout 3 | `fc53d846dfb1`  |
| 2259   | Layout 3 | `fc53d846dfb1`  |
| 2250   | Layout 3 | `fc53d846dfb1`  |
| 2243   | Layout 3 | `fc53d846dfb1`  |
| 2235   | Layout 3 | `fc53d846dfb1`  |
| 2229   | Layout 3 | `fc53d846dfb1`  |
| 2224   | Layout 3 | `fc53d846dfb1`  |
| 2218   | Layout 3 | `fc53d846dfb1`  |
| 2215   | Layout 3 | `fc53d846dfb1`  |
| 2207   | Layout 3 | `fc53d846dfb1`  |
| 2203   | Layout 3 | `fc53d846dfb1`  |
| 2196   | Layout 3 | `fc53d846dfb1`  |
| 2192   | Layout 3 | `fc53d846dfb1`  |
| 2189   | Layout 3 | `fc53d846dfb1`  |
| 2183   | Layout 3 | `fc53d846dfb1`  |
| 2179   | Layout 3 | `fc53d846dfb1`  |
| 2171   | Layout 3 | `fc53d846dfb1`  |
| 2163   | Layout 3 | `fc53d846dfb1`  |
| 2156   | Layout 3 | `fc53d846dfb1`  |
| 2151   | Layout 3 | `fc53d846dfb1`  |
| 2147   | Layout 3 | `fc53d846dfb1`  |
| 2142   | Layout 3 | `fc53d846dfb1`  |
| 2138   | Layout 3 | `fc53d846dfb1`  |
| 2134   | Layout 3 | `fc53d846dfb1`  |
| 2130   | Layout 3 | `fc53d846dfb1`  |
| 2122   | Layout 3 | `fc53d846dfb1`  |
| 2107   | Layout 3 | `fc53d846dfb1`  |
| 2098   | Layout 3 | `fc53d846dfb1`  |
| 2089   | Layout 3 | `fc53d846dfb1`  |
| 2081   | Layout 3 | `fc53d846dfb1`  |
| 2073   | Layout 3 | `fc53d846dfb1`  |
| 2067   | Layout 3 | `fc53d846dfb1`  |
| 2063   | Layout 3 | `fc53d846dfb1`  |
| 2059   | Layout 3 | `fc53d846dfb1`  |
| 2052   | Layout 3 | `fc53d846dfb1`  |
| 2044   | Layout 3 | `fc53d846dfb1`  |
| 2039   | Layout 3 | `fc53d846dfb1`  |
| 2032   | Layout 3 | `fc53d846dfb1`  |
| 2025   | Layout 3 | `fc53d846dfb1`  |
| 2011   | Layout 3 | `fc53d846dfb1`  |
| 2005   | Layout 3 | `fc53d846dfb1`  |
| 2000   | Layout 3 | `fc53d846dfb1`  |
| 1996   | Layout 3 | `fc53d846dfb1`  |
| 1991   | Layout 3 | `fc53d846dfb1`  |
| 1985   | Layout 3 | `fc53d846dfb1`  |
| 1980   | Layout 3 | `fc53d846dfb1`  |
| 1969   | Layout 3 | `fc53d846dfb1`  |
| 1964   | Layout 3 | `fc53d846dfb1`  |
| 1958   | Layout 3 | `fc53d846dfb1`  |
| 1950   | Layout 3 | `fc53d846dfb1`  |
| 1945   | Layout 3 | `fc53d846dfb1`  |
| 1937   | Layout 3 | `fc53d846dfb1`  |
| 1933   | Layout 3 | `fc53d846dfb1`  |
| 1927   | Layout 3 | `fc53d846dfb1`  |
| 1921   | Layout 3 | `fc53d846dfb1`  |
| 1914   | Layout 3 | `fc53d846dfb1`  |
| 1908   | Layout 3 | `fc53d846dfb1`  |
| 1897   | Layout 3 | `fc53d846dfb1`  |
| 1892   | Layout 3 | `fc53d846dfb1`  |
| 1886   | Layout 3 | `fc53d846dfb1`  |
| 1881   | Layout 3 | `fc53d846dfb1`  |
| 1871   | Layout 3 | `fc53d846dfb1`  |
| 1866   | Layout 3 | `fc53d846dfb1`  |
| 1862   | Layout 3 | `fc53d846dfb1`  |
| 1854   | Layout 3 | `fc53d846dfb1`  |
| 1846   | Layout 3 | `fc53d846dfb1`  |
| 1838   | Layout 3 | `fc53d846dfb1`  |
| 1832   | Layout 3 | `fc53d846dfb1`  |
| 1826   | Layout 3 | `fc53d846dfb1`  |
| 1822   | Layout 3 | `fc53d846dfb1`  |
| 1818   | Layout 3 | `fc53d846dfb1`  |
| 1804   | Layout 3 | `fc53d846dfb1`  |
| 1794   | Layout 3 | `fc53d846dfb1`  |
| 1790   | Layout 3 | `fc53d846dfb1`  |
| 1784   | Layout 3 | `fc53d846dfb1`  |
| 1774   | Layout 3 | `fc53d846dfb1`  |
| 1771   | Layout 3 | `fc53d846dfb1`  |
| 1762   | Layout 3 | `fc53d846dfb1`  |
| 1759   | Layout 3 | `fc53d846dfb1`  |
| 1754   | Layout 3 | `fc53d846dfb1`  |
| 1749   | Layout 3 | `fc53d846dfb1`  |
| 1743   | Layout 3 | `fc53d846dfb1`  |
| 1737   | Layout 3 | `fc53d846dfb1`  |
| 1731   | Layout 3 | `fc53d846dfb1`  |
| 1725   | Layout 3 | `fc53d846dfb1`  |
| 1717   | Layout 3 | `fc53d846dfb1`  |
| 1710   | Layout 3 | `fc53d846dfb1`  |
| 1704   | Layout 3 | `fc53d846dfb1`  |
| 1698   | Layout 3 | `fc53d846dfb1`  |
| 1690   | Layout 3 | `fc53d846dfb1`  |
| 1685   | Layout 3 | `fc53d846dfb1`  |
| 1680   | Layout 3 | `fc53d846dfb1`  |
| 1674   | Layout 3 | `fc53d846dfb1`  |
| 1668   | Layout 3 | `fc53d846dfb1`  |
| 1659   | Layout 3 | `fc53d846dfb1`  |
| 1649   | Layout 3 | `fc53d846dfb1`  |
| 1642   | Layout 3 | `fc53d846dfb1`  |
| 1636   | Layout 3 | `fc53d846dfb1`  |
| 1628   | Layout 3 | `fc53d846dfb1`  |
| 1622   | Layout 3 | `fc53d846dfb1`  |
| 1614   | Layout 3 | `fc53d846dfb1`  |
| 1608   | Layout 3 | `fc53d846dfb1`  |
| 1602   | Layout 3 | `fc53d846dfb1`  |
| 1598   | Layout 3 | `fc53d846dfb1`  |
| 1594   | Layout 3 | `fc53d846dfb1`  |
| 1590   | Layout 3 | `fc53d846dfb1`  |
| 1587   | Layout 3 | `fc53d846dfb1`  |
| 1584   | Layout 3 | `fc53d846dfb1`  |
| 1579   | Layout 3 | `fc53d846dfb1`  |
| 1572   | Layout 3 | `fc53d846dfb1`  |
| 1565   | Layout 3 | `fc53d846dfb1`  |
| 1559   | Layout 3 | `fc53d846dfb1`  |
| 1554   | Layout 3 | `fc53d846dfb1`  |
| 1547   | Layout 3 | `fc53d846dfb1`  |
| 1537   | Layout 3 | `fc53d846dfb1`  |
| 1529   | Layout 3 | `fc53d846dfb1`  |
| 1524   | Layout 3 | `fc53d846dfb1`  |
| 1519   | Layout 3 | `fc53d846dfb1`  |
| 1509   | Layout 3 | `fc53d846dfb1`  |
| 1506   | Layout 3 | `fc53d846dfb1`  |
| 1504   | Layout 3 | `fc53d846dfb1`  |
| 1500   | Layout 3 | `fc53d846dfb1`  |
| 1493   | Layout 3 | `fc53d846dfb1`  |
| 1489   | Layout 3 | `fc53d846dfb1`  |
| 1485   | Layout 3 | `fc53d846dfb1`  |
| 1481   | Layout 3 | `fc53d846dfb1`  |
| 1474   | Layout 3 | `fc53d846dfb1`  |
| 1466   | Layout 3 | `fc53d846dfb1`  |
| 1462   | Layout 3 | `fc53d846dfb1`  |
| 1459   | Layout 3 | `fc53d846dfb1`  |
| 1453   | Layout 3 | `fc53d846dfb1`  |
| 1450   | Layout 3 | `fc53d846dfb1`  |
| 1445   | Layout 3 | `fc53d846dfb1`  |
| 1439   | Layout 3 | `fc53d846dfb1`  |
| 1433   | Layout 3 | `fc53d846dfb1`  |
| 1430   | Layout 3 | `fc53d846dfb1`  |
| 1426   | Layout 3 | `fc53d846dfb1`  |
| 1421   | Layout 3 | `fc53d846dfb1`  |
| 1417   | Layout 3 | `fc53d846dfb1`  |
| 1416   | Layout 3 | `fc53d846dfb1`  |
| 1409   | Layout 3 | `fc53d846dfb1`  |
| 1405   | Layout 3 | `fc53d846dfb1`  |
| 1401   | Layout 3 | `fc53d846dfb1`  |
| 1396   | Layout 3 | `fc53d846dfb1`  |
| 1391   | Layout 3 | `fc53d846dfb1`  |
| 1390   | Layout 3 | `fc53d846dfb1`  |
| 1386   | Layout 3 | `fc53d846dfb1`  |
| 1381   | Layout 3 | `fc53d846dfb1`  |
| 1379   | Layout 3 | `fc53d846dfb1`  |
| 1372   | Layout 3 | `fc53d846dfb1`  |
| 1366   | Layout 3 | `fc53d846dfb1`  |
| 1364   | Layout 3 | `fc53d846dfb1`  |
| 1363   | Layout 3 | `fc53d846dfb1`  |
| 1360   | Layout 3 | `fc53d846dfb1`  |
| 1358   | Layout 3 | `fc53d846dfb1`  |
| 1355   | Layout 3 | `fc53d846dfb1`  |
| 1351   | Layout 3 | `fc53d846dfb1`  |
| 1348   | Layout 3 | `fc53d846dfb1`  |
| 1346   | Layout 3 | `fc53d846dfb1`  |
| 1341   | Layout 2 | `fc53d846dfb1`  |
| 1340   | Layout 2 | `fc53d846dfb1`  |
| 1338   | Layout 2 | `fc53d846dfb1`  |
| 1335   | Layout 2 | `fc53d846dfb1`  |
| 1333   | Layout 2 | `fc53d846dfb1`  |
| 1329   | Layout 2 | `fc53d846dfb1`  |
| 1327   | Layout 2 | `fc53d846dfb1`  |
| 1324   | Layout 2 | `fc53d846dfb1`  |
| 1321   | Layout 2 | `fc53d846dfb1`  |
| 1319   | Layout 2 | `fc53d846dfb1`  |
| 1318   | Layout 2 | `fc53d846dfb1`  |
| 1316   | Layout 2 | `fc53d846dfb1`  |
| 1313   | Layout 2 | `fc53d846dfb1`  |
| 1311   | Layout 2 | `fc53d846dfb1`  |
| 1309   | Layout 2 | `fc53d846dfb1`  |
| 1304   | Layout 2 | `fc53d846dfb1`  |
| 1292   | Layout 2 | `fc53d846dfb1`  |
| 1286   | Layout 2 | `fc53d846dfb1`  |
| 1280   | Layout 2 | `fc53d846dfb1`  |
| 1276   | Layout 1 | `fc53d846dfb1`  |
| 1267   | Layout 1 | `fc53d846dfb1`  |
| 1261   | No file  | `fc53d846dfb1`  |
| 1256   | No file  | `fc53d846dfb1`  |
| 1250   | No file  | `fc53d846dfb1`  |
| 1246   | No file  | `fc53d846dfb1`  |
| 1239   | No file  | `fc53d846dfb1`  |
| 1230   | No file  | `fc53d846dfb1`  |
| 1226   | No file  | `fc53d846dfb1`  |
| 1220   | No file  | `fc53d846dfb1`  |
| 1217   | No file  | `fc53d846dfb1`  |
| 1211   | No file  | `fc53d846dfb1`  |
| 1210   | No file  | `fc53d846dfb1`  |
| 1208   | No file  | `fc53d846dfb1`  |
| 1203   | No file  | `fc53d846dfb1`  |
| 1197   | No file  | `fc53d846dfb1`  |
| 1194   | No file  | `fc53d846dfb1`  |
| 1192   | No file  | `fc53d846dfb1`  |
| 1187   | No file  | `fc53d846dfb1`  |
| 1183   | No file  | `fc53d846dfb1`  |
| 1177   | No file  | `fc53d846dfb1`  |
| 1173   | No file  | `fc53d846dfb1`  |
| 1167   | No file  | `fc53d846dfb1`  |
| 1164   | No file  | `fc53d846dfb1`  |
| 1156   | No file  | `fc53d846dfb1`  |
| 1149   | No file  | `fc53d846dfb1`  |
| 1144   | No file  | `fc53d846dfb1`  |
| 1137   | No file  | `fc53d846dfb1`  |
| 1132   | No file  | `fc53d846dfb1`  |
| 1127   | No file  | `fc53d846dfb1`  |
| 1122   | No file  | `fc53d846dfb1`  |
| 1118   | No file  | `fc53d846dfb1`  |
| 1114   | No file  | `fc53d846dfb1`  |
| 1109   | No file  | `fc53d846dfb1`  |
| 1102   | No file  | `fc53d846dfb1`  |
| 1096   | No file  | `fc53d846dfb1`  |
| 1088   | No file  | `fc53d846dfb1`  |
| 1081   | No file  | `fc53d846dfb1`  |
| 1076   | No file  | `fc53d846dfb1`  |
| 1069   | No file  | `fc53d846dfb1`  |
| 1064   | No file  | `fc53d846dfb1`  |
| 1058   | No file  | `fc53d846dfb1`  |
| 1051   | No file  | `fc53d846dfb1`  |
| 1044   | No file  | `fc53d846dfb1`  |
| 1036   | No file  | `fc53d846dfb1`  |
| 1026   | No file  | `fc53d846dfb1`  |
| 1016   | No file  | `fc53d846dfb1`  |
| 1009   | No file  | `fc53d846dfb1`  |
| 1005   | No file  | `fc53d846dfb1`  |
| 1000   | No file  | `fc53d846dfb1`  |
| 998    | No file  | `fc53d846dfb1`  |
| 990    | No file  | `fc53d846dfb1`  |
| 979    | No file  | `fc53d846dfb1`  |
| 972    | No file  | `fc53d846dfb1`  |
| 963    | No file  | `fc53d846dfb1`  |
| 955    | No file  | `fc53d846dfb1`  |
| 946    | No file  | `fc53d846dfb1`  |
| 938    | No file  | `fc53d846dfb1`  |
| 927    | No file  | `fc53d846dfb1`  |
| 911    | No file  | `fc53d846dfb1`  |
| 904    | No file  | `fc53d846dfb1`  |
| 899    | No file  | `fc53d846dfb1`  |
| 894    | No file  | `fc53d846dfb1`  |
| 885    | No file  | `fc53d846dfb1`  |
| 879    | No file  | `fc53d846dfb1`  |
| 872    | No file  | `fc53d846dfb1`  |
| 864    | No file  | `fc53d846dfb1`  |
| 855    | No file  | `fc53d846dfb1`  |
| 853    | No file  | `fc53d846dfb1`  |
| 845    | No file  | `fc53d846dfb1`  |
| 837    | No file  | `fc53d846dfb1`  |
| 829    | No file  | `fc53d846dfb1`  |
| 822    | No file  | `fc53d846dfb1`  |
| 814    | No file  | `fc53d846dfb1`  |
| 805    | No file  | `fc53d846dfb1`  |
| 794    | No file  | `fc53d846dfb1`  |
| 787    | No file  | `fc53d846dfb1`  |
| 780    | No file  | `fc53d846dfb1`  |
| 771    | No file  | `fc53d846dfb1`  |
| 760    | No file  | `fc53d846dfb1`  |
| 748    | No file  | `fc53d846dfb1`  |
| 741    | No file  | `fc53d846dfb1`  |
| 736    | No file  | `fc53d846dfb1`  |
| 731    | No file  | `fc53d846dfb1`  |
| 723    | No file  | `fc53d846dfb1`  |
| 711    | No file  | `fc53d846dfb1`  |
| 707    | No file  | `fc53d846dfb1`  |
| 697    | No file  | `fc53d846dfb1`  |
| 689    | No file  | `fc53d846dfb1`  |
| 683    | No file  | `fc53d846dfb1`  |
| 678    | No file  | `fc53d846dfb1`  |
| 670    | No file  | `fc53d846dfb1`  |
| 661    | No file  | `fc53d846dfb1`  |
| 656    | No file  | `fc53d846dfb1`  |
| 652    | No file  | `fc53d846dfb1`  |
| 643    | No file  | `fc53d846dfb1`  |
| 637    | No file  | `fc53d846dfb1`  |
| 630    | No file  | `fc53d846dfb1`  |
| 627    | No file  | `fc53d846dfb1`  |
| 621    | No file  | `fc53d846dfb1`  |
| 617    | No file  | `fc53d846dfb1`  |
| 615    | No file  | `fc53d846dfb1`  |
| 606    | No file  | `fc53d846dfb1`  |
| 599    | No file  | `fc53d846dfb1`  |
| 592    | No file  | `fc53d846dfb1`  |
| 586    | No file  | `fc53d846dfb1`  |
| 577    | No file  | `fc53d846dfb1`  |
| 569    | No file  | `fc53d846dfb1`  |
| 561    | No file  | `fc53d846dfb1`  |
| 554    | No file  | `fc53d846dfb1`  |
| 542    | No file  | `fc53d846dfb1`  |
| 532    | No file  | `fc53d846dfb1`  |
| 531    | No file  | `fc53d846dfb1`  |
| 526    | No file  | `fc53d846dfb1`  |
| 521    | No file  | `fc53d846dfb1`  |
| 517    | No file  | `fc53d846dfb1`  |
| 510    | No file  | `fc53d846dfb1`  |
| 508    | No file  | `fc53d846dfb1`  |
| 504    | No file  | `fc53d846dfb1`  |
| 497    | No file  | `fc53d846dfb1`  |
| 491    | No file  | `fc53d846dfb1`  |
| 485    | No file  | `fc53d846dfb1`  |
| 478    | No file  | `fc53d846dfb1`  |
| 472    | No file  | `fc53d846dfb1`  |
| 466    | No file  | `fc53d846dfb1`  |
| 457    | No file  | `fc53d846dfb1`  |
| 452    | No file  | `fc53d846dfb1`  |
| 449    | No file  | `fc53d846dfb1`  |
| 435    | No file  | `fc53d846dfb1`  |

<!-- versions:end -->

## Companion Files

| File                                              | Required | Role                                                                |
| ------------------------------------------------- | -------- | ------------------------------------------------------------------- |
| `specialemployeeinfostaticstatusoffset.dbss`      | Optional | `type -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| [`characterstatic.dbss`](characterstatic_dbss.md) | Optional | The character a `character_key` names; the handler links each key to its row |
| `languagedata_en.loc`                             | Optional | Sailor names (LOC type `6`), item names (LOC type `0`) and the two lines (LOC type `73`) |

LOC type 73 holds the two lines of each sailor: `str_id1` = `category`,
`str_id2` = `type`, `str_id3` = `12` on every key, and `str_id4` `0` for the
line when hired and `1` for the refusal. The handler shows the LOC text and
falls back to the inline Korean. LOC type 70, the lines of the port sailors,
has none for these characters (client 3561).

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset  | Type         | Field  | Notes                                                     |
| ------- | ------------ | ------ | --------------------------------------------------------- |
| `+0x00` | Group[..end] | groups | Back to back to the end of the file; see Group            |

The file has no group count; `specialemployeeinfostaticstatusoffset.dbss`
stores it. There is one group per `category`: client 1784 keeps one map per
category and puts a row into the map of its own `category`. It knows only
category `0`. The second group came with client 2743 and has no rows up to
client 3561 (its count `0` is the last 4 bytes of the file).

### Group (variable: 4 bytes + rows)

| Offset  | Type       | Field | Notes                                 |
| ------- | ---------- | ----- | ------------------------------------- |
| `+0x00` | u32        | count | Number of rows in the group           |
| `+0x04` | Row[count] | rows  | See Row                               |

### Row (variable: 43 bytes + line text)

| Offset                       | Type  | Field                          | Notes                                                                 |
| ---------------------------- | ----- | ------------------------------ | --------------------------------------------------------------------- |
| `+0x00`                      | u8    | category                       | The number of the group, `0` on every row of every client              |
| `+0x01`                      | u16   | type                           | Row key, `21` to `23` on client 3474                                    |
| `+0x03`                      | u32   | character_key                  | The sailor character                                                  |
| `+0x07`                      | u32   | need_item_key                  | Item the hire takes (LOC type `0`)                                    |
| `+0x0B`                      | u64   | need_item_count                | `1` on every row of client 3474                                       |
| `+0x13`                      | u32   | employ_success_rate            | Out of 1,000,000; `1000000` (100%) on every row of client 3474         |
| `+0x17`                      | str16 | employ_success_word_kr         | Korean line when the sailor is hired; real line breaks (`0x0A`)        |
| `employ_success_word_kr+0x00` | str16 | employ_fail_word_kr            | Korean line when the hire fails                                       |
| `employ_fail_word_kr+0x00`   | u32   | text_no                        | Row number of the two lines in the client's language files (`Head_LanguageData_*.dbss`), LOC type 73. `0` means no row, and it is `0` on every row of every client |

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
| `+0x06` | u32  | data_size   | Row size in bytes, `category` to `text_no` |

The index rows are in file order; on clients 1784 and 3474 every index
row points at the row with its type, and the rows and group counts fill
the main file.

## Layout 3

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
| `employ_fail_word_kr+0x00`   | u32   | text_no | |

## Layout 2

The main file starts with the group count, which client 1346 dropped.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | group_count | `1` on every client |
| `+0x04` | Group[group_count] | groups | |

## Layout 1

A row ends after `employ_fail_word_kr`: client 1280 added `text_no`.

### Row (variable: 37 bytes + line text)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | category | |
| `+0x01` | u16 | type | |
| `+0x03` | u16 | character_key | |
| `+0x05` | u32 | need_item_key | |
| `+0x09` | u64 | need_item_count | |
| `+0x11` | u32 | employ_success_rate | |
| `+0x15` | str16 | employ_success_word_kr | |
| `employ_success_word_kr+0x00` | str16 | employ_fail_word_kr | |

## Field Names

The `SpecialEmployee_Table` sheet of the version 1784 server datasheets has
the columns `Category`, `Type`, `CharacterKey`, `ActionIndex`,
`EmploySuccessRate`, `NeedItemKey`, `NeedItemCount`, `EmploySuccessWord` and
`EmployFailWord`. Its three rows match the file on all three types and on
every column but `ActionIndex`, on client 1784 and on client 3474; the file
stores the columns in its own order. `Category` is `0` on every row of the
sheet and the file. `ActionIndex` holds the same values as `Type` (`21` to
`23`), but the client does not read that column, so the field is `Type`
(checked in the game code of client 1784). `text_no` has no column: the
client reads the two lines by it from its language files and puts them over
the Korean ones. No client Lua names the table, and the 2016 client's debug
symbols have no struct for it.

## Notes

- The row tail matches the hire block of
  [`employeespawninfo.dbss`](employeespawninfo_dbss.md): an item key, a u64
  count, `employ_success_rate`, two Korean lines and `text_no`.
- The hire items of Hetario (`65623`) and Pacuna (`65622`) are named
  `NO USE` in LOC type 0 on client 3474; their descriptions call them a
  fishing rod of the Otters and a honey jar of the Papus.
