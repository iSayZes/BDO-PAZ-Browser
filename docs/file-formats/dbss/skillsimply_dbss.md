# `skillsimply.dbss` Format

## Purpose

The learning rules of every skill rank: which classes can learn it, the
character level and skill points it needs, the skills that must be learned
first, the rank chain it belongs to, and the skills it cannot be held with.
It has exactly the keys of [`skill.dbss`](skill_dbss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes     | Records                    | Row bytes                  |
| ------ | -------------- | ------------------------ | --------- | -------------------------- | -------------------------- |
| 4      | 1680 and later | `skillsimply.dbss`       | 3,526,584 | 30,720 Skill Simply Record | 114 to 134, 115 on average |
| 4      | 1680 and later | `skillsimplyoffset.dbss` | 368,380   | 30,698 Offset Row          | 12                         |
| 3      | 1493 to 1674   | `skillsimply.dbss`       | 2,567,152 | 22,564 Skill Simply Record | 113 to 133, 114 on average |
| 3      | 1493 to 1674   | `skillsimplyoffset.dbss` | 270,772   | 22,564 Offset Row          | 12                         |
| 2      | 1426 to 1489   | `skillsimply.dbss`       | 2,338,430 | 20,737 Skill Simply Record | 112 to 132, 113 on average |
| 2      | 1426 to 1489   | `skillsimplyoffset.dbss` | 248,848   | 20,737 Offset Row          | 12                         |
| 1      | 1292 to 1417   | `skillsimply.dbss`       | 2,185,510 | 20,111 Skill Simply Record | 108 to 128, 109 on average |
| 1      | 1292 to 1417   | `skillsimplyoffset.dbss` | 241,336   | 20,111 Offset Row          | 12                         |

| Layout | File                     | Known                | Unknown    |
| ------ | ------------------------ | -------------------- | ---------- |
| 4      | `skillsimply.dbss`       | 3,526,584 B (100.0%) | 0 B (0.0%) |
| 4      | `skillsimplyoffset.dbss` | 368,380 B (100.0%)   | 0 B (0.0%) |
| 3      | `skillsimply.dbss`       | 2,567,152 B (100.0%) | 0 B (0.0%) |
| 3      | `skillsimplyoffset.dbss` | 270,772 B (100.0%)   | 0 B (0.0%) |
| 2      | `skillsimply.dbss`       | 2,338,430 B (100.0%) | 0 B (0.0%) |
| 2      | `skillsimplyoffset.dbss` | 248,848 B (100.0%)   | 0 B (0.0%) |
| 1      | `skillsimply.dbss`       | 2,185,510 B (100.0%) | 0 B (0.0%) |
| 1      | `skillsimplyoffset.dbss` | 241,336 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 4             | `8da36bb7e501`  |
| 3561   | Layout 4             | `8da36bb7e501`  |
| 3537   | Layout 4             | `8da36bb7e501`  |
| 3483   | Layout 4             | `8da36bb7e501`  |
| 3482   | Layout 4             | `8da36bb7e501`  |
| 3474   | Layout 4             | `8da36bb7e501`  |
| 3473   | Layout 4             | `8da36bb7e501`  |
| 3464   | Layout 4             | `8da36bb7e501`  |
| 3458   | Layout 4             | `8da36bb7e501`  |
| 3454   | Layout 4             | `8da36bb7e501`  |
| 3444   | Layout 4             | `8da36bb7e501`  |
| 3435   | Layout 4             | `8da36bb7e501`  |
| 3426   | Layout 4             | `8da36bb7e501`  |
| 3418   | Layout 4             | `8da36bb7e501`  |
| 3412   | Layout 4             | `8da36bb7e501`  |
| 3402   | Layout 4             | `8da36bb7e501`  |
| 3396   | Layout 4             | `8da36bb7e501`  |
| 3387   | Layout 4             | `8da36bb7e501`  |
| 3381   | Layout 4             | `8da36bb7e501`  |
| 3373   | Layout 4             | `8da36bb7e501`  |
| 3364   | Layout 4             | `8da36bb7e501`  |
| 3356   | Layout 4             | `8da36bb7e501`  |
| 3349   | Layout 4             | `8da36bb7e501`  |
| 3342   | Layout 4             | `8da36bb7e501`  |
| 3335   | Layout 4             | `8da36bb7e501`  |
| 3326   | Layout 4             | `8da36bb7e501`  |
| 3321   | Layout 4             | `8da36bb7e501`  |
| 3314   | Layout 4             | `8da36bb7e501`  |
| 3303   | Layout 4             | `8da36bb7e501`  |
| 3302   | Layout 4             | `8da36bb7e501`  |
| 3293   | Layout 4             | `8da36bb7e501`  |
| 3283   | Layout 4             | `8da36bb7e501`  |
| 3275   | Layout 4             | `8da36bb7e501`  |
| 3267   | Layout 4             | `8da36bb7e501`  |
| 3258   | Layout 4             | `8da36bb7e501`  |
| 3251   | Layout 4             | `8da36bb7e501`  |
| 3242   | Layout 4             | `8da36bb7e501`  |
| 3235   | Layout 4             | `8da36bb7e501`  |
| 3229   | Layout 4             | `8da36bb7e501`  |
| 3212   | Layout 4             | `8da36bb7e501`  |
| 3203   | Layout 4             | `8da36bb7e501`  |
| 3193   | Layout 4             | `8da36bb7e501`  |
| 3186   | Layout 4             | `8da36bb7e501`  |
| 3177   | Layout 4             | `8da36bb7e501`  |
| 3169   | Layout 4             | `8da36bb7e501`  |
| 3158   | Layout 4             | `8da36bb7e501`  |
| 3151   | Layout 4             | `8da36bb7e501`  |
| 3144   | Layout 4             | `8da36bb7e501`  |
| 3133   | Layout 4             | `8da36bb7e501`  |
| 3125   | Layout 4             | `8da36bb7e501`  |
| 3118   | Layout 4             | `8da36bb7e501`  |
| 3111   | Layout 4             | `8da36bb7e501`  |
| 3103   | Layout 4             | `8da36bb7e501`  |
| 3095   | Layout 4             | `8da36bb7e501`  |
| 3086   | Layout 4             | `8da36bb7e501`  |
| 3072   | Layout 4             | `8da36bb7e501`  |
| 3062   | Layout 4             | `8da36bb7e501`  |
| 3052   | Layout 4             | `8da36bb7e501`  |
| 3045   | Layout 4             | `8da36bb7e501`  |
| 3037   | Layout 4             | `8da36bb7e501`  |
| 3030   | Layout 4             | `8da36bb7e501`  |
| 3021   | Layout 4             | `8da36bb7e501`  |
| 3012   | Layout 4             | `8da36bb7e501`  |
| 3002   | Layout 4             | `8da36bb7e501`  |
| 2995   | Layout 4             | `8da36bb7e501`  |
| 2987   | Layout 4             | `8da36bb7e501`  |
| 2978   | Layout 4             | `8da36bb7e501`  |
| 2970   | Layout 4             | `8da36bb7e501`  |
| 2959   | Layout 4             | `8da36bb7e501`  |
| 2951   | Layout 4             | `8da36bb7e501`  |
| 2942   | Layout 4             | `8da36bb7e501`  |
| 2935   | Layout 4             | `8da36bb7e501`  |
| 2932   | Layout 4             | `8da36bb7e501`  |
| 2923   | Layout 4             | `8da36bb7e501`  |
| 2919   | Layout 4             | `8da36bb7e501`  |
| 2907   | Layout 4             | `8da36bb7e501`  |
| 2900   | Layout 4             | `8da36bb7e501`  |
| 2891   | Layout 4             | `8da36bb7e501`  |
| 2882   | Layout 4             | `8da36bb7e501`  |
| 2872   | Layout 4             | `8da36bb7e501`  |
| 2863   | Layout 4             | `8da36bb7e501`  |
| 2855   | Layout 4             | `8da36bb7e501`  |
| 2849   | Layout 4             | `8da36bb7e501`  |
| 2844   | Layout 4             | `8da36bb7e501`  |
| 2834   | Layout 4             | `8da36bb7e501`  |
| 2825   | Layout 4             | `8da36bb7e501`  |
| 2819   | Layout 4             | `8da36bb7e501`  |
| 2811   | Layout 4             | `8da36bb7e501`  |
| 2803   | Layout 4             | `8da36bb7e501`  |
| 2794   | Layout 4             | `8da36bb7e501`  |
| 2783   | Layout 4             | `8da36bb7e501`  |
| 2774   | Layout 4             | `8da36bb7e501`  |
| 2765   | Layout 4             | `8da36bb7e501`  |
| 2756   | Layout 4             | `8da36bb7e501`  |
| 2750   | Layout 4             | `8da36bb7e501`  |
| 2743   | Layout 4             | `8da36bb7e501`  |
| 2736   | Layout 4             | `8da36bb7e501`  |
| 2726   | Layout 4             | `8da36bb7e501`  |
| 2717   | Layout 4             | `8da36bb7e501`  |
| 2709   | Layout 4             | `8da36bb7e501`  |
| 2703   | Layout 4             | `8da36bb7e501`  |
| 2695   | Layout 4             | `8da36bb7e501`  |
| 2684   | Layout 4             | `8da36bb7e501`  |
| 2672   | Layout 4             | `8da36bb7e501`  |
| 2665   | Layout 4             | `8da36bb7e501`  |
| 2657   | Layout 4             | `8da36bb7e501`  |
| 2649   | Layout 4             | `8da36bb7e501`  |
| 2644   | Layout 4             | `8da36bb7e501`  |
| 2637   | Layout 4             | `8da36bb7e501`  |
| 2629   | Layout 4             | `8da36bb7e501`  |
| 2619   | Layout 4             | `8da36bb7e501`  |
| 2612   | Layout 4             | `8da36bb7e501`  |
| 2606   | Layout 4             | `8da36bb7e501`  |
| 2602   | Layout 4             | `8da36bb7e501`  |
| 2601   | Layout 4             | `8da36bb7e501`  |
| 2592   | Layout 4             | `8da36bb7e501`  |
| 2583   | Layout 4             | `8da36bb7e501`  |
| 2575   | Layout 4             | `8da36bb7e501`  |
| 2567   | Layout 4             | `8da36bb7e501`  |
| 2560   | Layout 4             | `8da36bb7e501`  |
| 2553   | Layout 4             | `8da36bb7e501`  |
| 2545   | Layout 4             | `8da36bb7e501`  |
| 2538   | Layout 4             | `8da36bb7e501`  |
| 2529   | Layout 4             | `8da36bb7e501`  |
| 2519   | Layout 4             | `8da36bb7e501`  |
| 2513   | Layout 4             | `8da36bb7e501`  |
| 2510   | Layout 4             | `8da36bb7e501`  |
| 2507   | Layout 4             | `8da36bb7e501`  |
| 2503   | Layout 4             | `8da36bb7e501`  |
| 2498   | Layout 4             | `8da36bb7e501`  |
| 2492   | Layout 4             | `8da36bb7e501`  |
| 2487   | Layout 4             | `8da36bb7e501`  |
| 2480   | Layout 4             | `8da36bb7e501`  |
| 2474   | Layout 4             | `8da36bb7e501`  |
| 2468   | Layout 4             | `8da36bb7e501`  |
| 2460   | Layout 4             | `8da36bb7e501`  |
| 2453   | Layout 4             | `8da36bb7e501`  |
| 2444   | Layout 4             | `8da36bb7e501`  |
| 2438   | Layout 4             | `8da36bb7e501`  |
| 2434   | Layout 4             | `8da36bb7e501`  |
| 2429   | Layout 4             | `8da36bb7e501`  |
| 2421   | Layout 4             | `8da36bb7e501`  |
| 2414   | Layout 4             | `8da36bb7e501`  |
| 2407   | Layout 4             | `8da36bb7e501`  |
| 2401   | Layout 4             | `8da36bb7e501`  |
| 2397   | Layout 4             | `8da36bb7e501`  |
| 2393   | Layout 4             | `8da36bb7e501`  |
| 2384   | Layout 4             | `8da36bb7e501`  |
| 2378   | Layout 4             | `8da36bb7e501`  |
| 2372   | Layout 4             | `8da36bb7e501`  |
| 2358   | Layout 4             | `8da36bb7e501`  |
| 2352   | Layout 4             | `8da36bb7e501`  |
| 2347   | Layout 4             | `8da36bb7e501`  |
| 2343   | Layout 4             | `8da36bb7e501`  |
| 2335   | Layout 4             | `8da36bb7e501`  |
| 2327   | Layout 4             | `8da36bb7e501`  |
| 2324   | Layout 4             | `8da36bb7e501`  |
| 2319   | Layout 4             | `8da36bb7e501`  |
| 2313   | Layout 4             | `8da36bb7e501`  |
| 2308   | Layout 4             | `8da36bb7e501`  |
| 2302   | Layout 4             | `8da36bb7e501`  |
| 2295   | Layout 4             | `8da36bb7e501`  |
| 2290   | Layout 4             | `8da36bb7e501`  |
| 2284   | Layout 4             | `8da36bb7e501`  |
| 2276   | Layout 4             | `8da36bb7e501`  |
| 2269   | Layout 4             | `8da36bb7e501`  |
| 2259   | Layout 4             | `8da36bb7e501`  |
| 2250   | Layout 4             | `8da36bb7e501`  |
| 2243   | Layout 4             | `8da36bb7e501`  |
| 2235   | Layout 4             | `8da36bb7e501`  |
| 2229   | Layout 4             | `8da36bb7e501`  |
| 2224   | Layout 4             | `8da36bb7e501`  |
| 2218   | Layout 4             | `8da36bb7e501`  |
| 2215   | Layout 4             | `8da36bb7e501`  |
| 2207   | Layout 4             | `8da36bb7e501`  |
| 2203   | Layout 4             | `8da36bb7e501`  |
| 2196   | Layout 4             | `8da36bb7e501`  |
| 2192   | Layout 4             | `8da36bb7e501`  |
| 2189   | Layout 4             | `8da36bb7e501`  |
| 2183   | Layout 4             | `8da36bb7e501`  |
| 2179   | Layout 4             | `8da36bb7e501`  |
| 2171   | Layout 4             | `8da36bb7e501`  |
| 2163   | Layout 4             | `8da36bb7e501`  |
| 2156   | Layout 4             | `8da36bb7e501`  |
| 2151   | Layout 4             | `8da36bb7e501`  |
| 2147   | Layout 4             | `8da36bb7e501`  |
| 2142   | Layout 4             | `8da36bb7e501`  |
| 2138   | Layout 4             | `8da36bb7e501`  |
| 2134   | Layout 4             | `8da36bb7e501`  |
| 2130   | Layout 4             | `8da36bb7e501`  |
| 2122   | Layout 4             | `8da36bb7e501`  |
| 2107   | Layout 4             | `8da36bb7e501`  |
| 2098   | Layout 4             | `8da36bb7e501`  |
| 2089   | Layout 4             | `8da36bb7e501`  |
| 2081   | Layout 4             | `8da36bb7e501`  |
| 2073   | Layout 4             | `8da36bb7e501`  |
| 2067   | Layout 4             | `8da36bb7e501`  |
| 2063   | Layout 4             | `8da36bb7e501`  |
| 2059   | Layout 4             | `8da36bb7e501`  |
| 2052   | Layout 4             | `8da36bb7e501`  |
| 2044   | Layout 4             | `8da36bb7e501`  |
| 2039   | Layout 4             | `8da36bb7e501`  |
| 2032   | Layout 4             | `8da36bb7e501`  |
| 2025   | Layout 4             | `8da36bb7e501`  |
| 2011   | Layout 4             | `8da36bb7e501`  |
| 2005   | Layout 4             | `8da36bb7e501`  |
| 2000   | Layout 4             | `8da36bb7e501`  |
| 1996   | Layout 4             | `8da36bb7e501`  |
| 1991   | Layout 4             | `8da36bb7e501`  |
| 1985   | Layout 4             | `8da36bb7e501`  |
| 1980   | Layout 4             | `8da36bb7e501`  |
| 1969   | Layout 4             | `8da36bb7e501`  |
| 1964   | Layout 4             | `8da36bb7e501`  |
| 1958   | Layout 4             | `8da36bb7e501`  |
| 1950   | Layout 4             | `8da36bb7e501`  |
| 1945   | Layout 4             | `8da36bb7e501`  |
| 1937   | Layout 4             | `8da36bb7e501`  |
| 1933   | Layout 4             | `8da36bb7e501`  |
| 1927   | Layout 4             | `8da36bb7e501`  |
| 1921   | Layout 4             | `8da36bb7e501`  |
| 1914   | Layout 4             | `8da36bb7e501`  |
| 1908   | Layout 4             | `8da36bb7e501`  |
| 1897   | Layout 4             | `8da36bb7e501`  |
| 1892   | Layout 4             | `8da36bb7e501`  |
| 1886   | Layout 4             | `8da36bb7e501`  |
| 1881   | Layout 4             | `8da36bb7e501`  |
| 1871   | Layout 4             | `8da36bb7e501`  |
| 1866   | Layout 4             | `8da36bb7e501`  |
| 1862   | Layout 4             | `8da36bb7e501`  |
| 1854   | Layout 4             | `8da36bb7e501`  |
| 1846   | Layout 4             | `8da36bb7e501`  |
| 1838   | Layout 4             | `8da36bb7e501`  |
| 1832   | Layout 4             | `8da36bb7e501`  |
| 1826   | Layout 4             | `8da36bb7e501`  |
| 1822   | Layout 4             | `8da36bb7e501`  |
| 1818   | Layout 4             | `8da36bb7e501`  |
| 1804   | Layout 4             | `8da36bb7e501`  |
| 1794   | Layout 4             | `8da36bb7e501`  |
| 1790   | Layout 4             | `8da36bb7e501`  |
| 1784   | Layout 4             | `8da36bb7e501`  |
| 1774   | Layout 4             | `8da36bb7e501`  |
| 1771   | Layout 4             | `8da36bb7e501`  |
| 1762   | Layout 4             | `8da36bb7e501`  |
| 1759   | Layout 4             | `8da36bb7e501`  |
| 1754   | Layout 4             | `8da36bb7e501`  |
| 1749   | Layout 4             | `8da36bb7e501`  |
| 1743   | Layout 4             | `8da36bb7e501`  |
| 1737   | Layout 4             | `8da36bb7e501`  |
| 1731   | Layout 4             | `8da36bb7e501`  |
| 1725   | Layout 4             | `8da36bb7e501`  |
| 1717   | Layout 4             | `8da36bb7e501`  |
| 1710   | Layout 4             | `8da36bb7e501`  |
| 1704   | Layout 4             | `8da36bb7e501`  |
| 1698   | Layout 4             | `8da36bb7e501`  |
| 1690   | Layout 4             | `8da36bb7e501`  |
| 1685   | Layout 4             | `8da36bb7e501`  |
| 1680   | Layout 4             | `8da36bb7e501`  |
| 1674   | Layout 3             | `8da36bb7e501`  |
| 1668   | Layout 3             | `8da36bb7e501`  |
| 1659   | Layout 3             | `8da36bb7e501`  |
| 1649   | Layout 3             | `8da36bb7e501`  |
| 1642   | Layout 3             | `8da36bb7e501`  |
| 1636   | Layout 3             | `8da36bb7e501`  |
| 1628   | Layout 3             | `8da36bb7e501`  |
| 1622   | Layout 3             | `8da36bb7e501`  |
| 1614   | Layout 3             | `8da36bb7e501`  |
| 1608   | Layout 3             | `8da36bb7e501`  |
| 1602   | Layout 3             | `8da36bb7e501`  |
| 1598   | Layout 3             | `8da36bb7e501`  |
| 1594   | Layout 3             | `8da36bb7e501`  |
| 1590   | Layout 3             | `8da36bb7e501`  |
| 1587   | Layout 3             | `8da36bb7e501`  |
| 1584   | Layout 3             | `8da36bb7e501`  |
| 1579   | Layout 3             | `8da36bb7e501`  |
| 1572   | Layout 3             | `8da36bb7e501`  |
| 1565   | Layout 3             | `8da36bb7e501`  |
| 1559   | Layout 3             | `8da36bb7e501`  |
| 1554   | Layout 3             | `8da36bb7e501`  |
| 1547   | Layout 3             | `8da36bb7e501`  |
| 1537   | Layout 3             | `8da36bb7e501`  |
| 1529   | Layout 3             | `8da36bb7e501`  |
| 1524   | Layout 3             | `8da36bb7e501`  |
| 1519   | Layout 3             | `8da36bb7e501`  |
| 1509   | Layout 3             | `8da36bb7e501`  |
| 1506   | Layout 3             | `8da36bb7e501`  |
| 1504   | Layout 3             | `8da36bb7e501`  |
| 1500   | Layout 3             | `8da36bb7e501`  |
| 1493   | Layout 3             | `8da36bb7e501`  |
| 1489   | Layout 2             | `8da36bb7e501`  |
| 1485   | Layout 2             | `8da36bb7e501`  |
| 1481   | Layout 2             | `8da36bb7e501`  |
| 1474   | Layout 2             | `8da36bb7e501`  |
| 1466   | Layout 2             | `8da36bb7e501`  |
| 1462   | Layout 2             | `8da36bb7e501`  |
| 1459   | Layout 2             | `8da36bb7e501`  |
| 1453   | Layout 2             | `8da36bb7e501`  |
| 1450   | Layout 2             | `8da36bb7e501`  |
| 1445   | Layout 2             | `8da36bb7e501`  |
| 1439   | Layout 2             | `8da36bb7e501`  |
| 1433   | Layout 2             | `8da36bb7e501`  |
| 1430   | Layout 2             | `8da36bb7e501`  |
| 1426   | Layout 2             | `8da36bb7e501`  |
| 1421   | No documented layout | `8da36bb7e501`  |
| 1417   | Layout 1             | `8da36bb7e501`  |
| 1416   | Layout 1             | `8da36bb7e501`  |
| 1409   | Layout 1             | `8da36bb7e501`  |
| 1405   | Layout 1             | `8da36bb7e501`  |
| 1401   | Layout 1             | `8da36bb7e501`  |
| 1396   | Layout 1             | `8da36bb7e501`  |
| 1391   | Layout 1             | `8da36bb7e501`  |
| 1390   | Layout 1             | `8da36bb7e501`  |
| 1386   | Layout 1             | `8da36bb7e501`  |
| 1381   | Layout 1             | `8da36bb7e501`  |
| 1379   | Layout 1             | `8da36bb7e501`  |
| 1372   | Layout 1             | `8da36bb7e501`  |
| 1366   | Layout 1             | `8da36bb7e501`  |
| 1364   | Layout 1             | `8da36bb7e501`  |
| 1363   | Layout 1             | `8da36bb7e501`  |
| 1360   | Layout 1             | `8da36bb7e501`  |
| 1358   | Layout 1             | `8da36bb7e501`  |
| 1355   | Layout 1             | `8da36bb7e501`  |
| 1351   | Layout 1             | `8da36bb7e501`  |
| 1348   | Layout 1             | `8da36bb7e501`  |
| 1346   | Layout 1             | `8da36bb7e501`  |
| 1341   | Layout 1             | `8da36bb7e501`  |
| 1340   | Layout 1             | `8da36bb7e501`  |
| 1338   | Layout 1             | `8da36bb7e501`  |
| 1335   | Layout 1             | `8da36bb7e501`  |
| 1333   | Layout 1             | `8da36bb7e501`  |
| 1329   | Layout 1             | `8da36bb7e501`  |
| 1327   | Layout 1             | `8da36bb7e501`  |
| 1324   | Layout 1             | `8da36bb7e501`  |
| 1321   | Layout 1             | `8da36bb7e501`  |
| 1319   | Layout 1             | `8da36bb7e501`  |
| 1318   | Layout 1             | `8da36bb7e501`  |
| 1316   | Layout 1             | `8da36bb7e501`  |
| 1313   | Layout 1             | `8da36bb7e501`  |
| 1311   | Layout 1             | `8da36bb7e501`  |
| 1309   | Layout 1             | `8da36bb7e501`  |
| 1304   | Layout 1             | `8da36bb7e501`  |
| 1292   | Layout 1             | `8da36bb7e501`  |
| 1286   | No file              | `8da36bb7e501`  |
| 1280   | No file              | `8da36bb7e501`  |
| 1276   | No file              | `8da36bb7e501`  |
| 1267   | No file              | `8da36bb7e501`  |
| 1261   | No file              | `8da36bb7e501`  |
| 1256   | No file              | `8da36bb7e501`  |
| 1250   | No file              | `8da36bb7e501`  |
| 1246   | No file              | `8da36bb7e501`  |
| 1239   | No file              | `8da36bb7e501`  |
| 1230   | No file              | `8da36bb7e501`  |
| 1226   | No file              | `8da36bb7e501`  |
| 1220   | No file              | `8da36bb7e501`  |
| 1217   | No file              | `8da36bb7e501`  |
| 1211   | No file              | `8da36bb7e501`  |
| 1210   | No file              | `8da36bb7e501`  |
| 1208   | No file              | `8da36bb7e501`  |
| 1203   | No file              | `8da36bb7e501`  |
| 1197   | No file              | `8da36bb7e501`  |
| 1194   | No file              | `8da36bb7e501`  |
| 1192   | No file              | `8da36bb7e501`  |
| 1187   | No file              | `8da36bb7e501`  |
| 1183   | No file              | `8da36bb7e501`  |
| 1177   | No file              | `8da36bb7e501`  |
| 1173   | No file              | `8da36bb7e501`  |
| 1167   | No file              | `8da36bb7e501`  |
| 1164   | No file              | `8da36bb7e501`  |
| 1156   | No file              | `8da36bb7e501`  |
| 1149   | No file              | `8da36bb7e501`  |
| 1144   | No file              | `8da36bb7e501`  |
| 1137   | No file              | `8da36bb7e501`  |
| 1132   | No file              | `8da36bb7e501`  |
| 1127   | No file              | `8da36bb7e501`  |
| 1122   | No file              | `8da36bb7e501`  |
| 1118   | No file              | `8da36bb7e501`  |
| 1114   | No file              | `8da36bb7e501`  |
| 1109   | No file              | `8da36bb7e501`  |
| 1102   | No file              | `8da36bb7e501`  |
| 1096   | No file              | `8da36bb7e501`  |
| 1088   | No file              | `8da36bb7e501`  |
| 1081   | No file              | `8da36bb7e501`  |
| 1076   | No file              | `8da36bb7e501`  |
| 1069   | No file              | `8da36bb7e501`  |
| 1064   | No file              | `8da36bb7e501`  |
| 1058   | No file              | `8da36bb7e501`  |
| 1051   | No file              | `8da36bb7e501`  |
| 1044   | No file              | `8da36bb7e501`  |
| 1036   | No file              | `8da36bb7e501`  |
| 1026   | No file              | `8da36bb7e501`  |
| 1016   | No file              | `8da36bb7e501`  |
| 1009   | No file              | `8da36bb7e501`  |
| 1005   | No file              | `8da36bb7e501`  |
| 1000   | No file              | `8da36bb7e501`  |
| 998    | No file              | `8da36bb7e501`  |
| 990    | No file              | `8da36bb7e501`  |
| 979    | No file              | `8da36bb7e501`  |
| 972    | No file              | `8da36bb7e501`  |
| 963    | No file              | `8da36bb7e501`  |
| 955    | No file              | `8da36bb7e501`  |
| 946    | No file              | `8da36bb7e501`  |
| 938    | No file              | `8da36bb7e501`  |
| 927    | No file              | `8da36bb7e501`  |
| 911    | No file              | `8da36bb7e501`  |
| 904    | No file              | `8da36bb7e501`  |
| 899    | No file              | `8da36bb7e501`  |
| 894    | No file              | `8da36bb7e501`  |
| 885    | No file              | `8da36bb7e501`  |
| 879    | No file              | `8da36bb7e501`  |
| 872    | No file              | `8da36bb7e501`  |
| 864    | No file              | `8da36bb7e501`  |
| 855    | No file              | `8da36bb7e501`  |
| 853    | No file              | `8da36bb7e501`  |
| 845    | No file              | `8da36bb7e501`  |
| 837    | No file              | `8da36bb7e501`  |
| 829    | No file              | `8da36bb7e501`  |
| 822    | No file              | `8da36bb7e501`  |
| 814    | No file              | `8da36bb7e501`  |
| 805    | No file              | `8da36bb7e501`  |
| 794    | No file              | `8da36bb7e501`  |
| 787    | No file              | `8da36bb7e501`  |
| 780    | No file              | `8da36bb7e501`  |
| 771    | No file              | `8da36bb7e501`  |
| 760    | No file              | `8da36bb7e501`  |
| 748    | No file              | `8da36bb7e501`  |
| 741    | No file              | `8da36bb7e501`  |
| 736    | No file              | `8da36bb7e501`  |
| 731    | No file              | `8da36bb7e501`  |
| 723    | No file              | `8da36bb7e501`  |
| 711    | No file              | `8da36bb7e501`  |
| 707    | No file              | `8da36bb7e501`  |
| 697    | No file              | `8da36bb7e501`  |
| 689    | No file              | `8da36bb7e501`  |
| 683    | No file              | `8da36bb7e501`  |
| 678    | No file              | `8da36bb7e501`  |
| 670    | No file              | `8da36bb7e501`  |
| 661    | No file              | `8da36bb7e501`  |
| 656    | No file              | `8da36bb7e501`  |
| 652    | No file              | `8da36bb7e501`  |
| 643    | No file              | `8da36bb7e501`  |
| 637    | No file              | `8da36bb7e501`  |
| 630    | No file              | `8da36bb7e501`  |
| 627    | No file              | `8da36bb7e501`  |
| 621    | No file              | `8da36bb7e501`  |
| 617    | No file              | `8da36bb7e501`  |
| 615    | No file              | `8da36bb7e501`  |
| 606    | No file              | `8da36bb7e501`  |
| 599    | No file              | `8da36bb7e501`  |
| 592    | No file              | `8da36bb7e501`  |
| 586    | No file              | `8da36bb7e501`  |
| 577    | No file              | `8da36bb7e501`  |
| 569    | No file              | `8da36bb7e501`  |
| 561    | No file              | `8da36bb7e501`  |
| 554    | No file              | `8da36bb7e501`  |
| 542    | No file              | `8da36bb7e501`  |
| 532    | No file              | `8da36bb7e501`  |
| 531    | No file              | `8da36bb7e501`  |
| 526    | No file              | `8da36bb7e501`  |
| 521    | No file              | `8da36bb7e501`  |
| 517    | No file              | `8da36bb7e501`  |
| 510    | No file              | `8da36bb7e501`  |
| 508    | No file              | `8da36bb7e501`  |
| 504    | No file              | `8da36bb7e501`  |
| 497    | No file              | `8da36bb7e501`  |
| 491    | No file              | `8da36bb7e501`  |
| 485    | No file              | `8da36bb7e501`  |
| 478    | No file              | `8da36bb7e501`  |
| 472    | No file              | `8da36bb7e501`  |
| 466    | No file              | `8da36bb7e501`  |
| 457    | No file              | `8da36bb7e501`  |
| 452    | No file              | `8da36bb7e501`  |
| 449    | No file              | `8da36bb7e501`  |
| 435    | No file              | `8da36bb7e501`  |

<!-- versions:end -->

## Companion Files

| File                     | Required | Role                                                  |
| ------------------------ | -------- | ----------------------------------------------------- |
| `skillsimplyoffset.dbss` | Required | `skill_key → (offset, size)` index into this file     |
| `languagedata_en.loc`    | Optional | Skill names (type `10`) and class names (type `21`)   |

The skill key is the one shared by the whole skill cluster; see
[`skill.dbss` Skill Keys](skill_dbss.md#skill-keys). All multi-byte values are
little-endian.

## Layout 4

### File Layout

| Offset              | Type                       | Field        | Notes                                                        |
| ------------------- | -------------------------- | ------------ | ------------------------------------------------------------ |
| `+0x00`             | char[4]                    | magic        | `PABR`                                                       |
| `+0x04`             | u32                        | count        | Number of records; `30424`, the `skill.dbss` key set exactly |
| `+0x08`             | Skill Simply Record[count] | records      | Back to back, no repeated key between them                   |
| `records+0x00`      | String Table               | string_table | Empty string table: `u32 0`                                  |
| `string_table+0x00` | u32                        | table_start  | End of the records                                           |
| `string_table+0x04` | u32                        | zero         | Always `0`                                                   |

The last 12 bytes are the empty string table and its trailer: `u32 0`, `u32` end of the records, `u32 0`.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                          |
| ------- | ------------------ | ------------ | ------------------------------ |
| `+0x00` | u32                | string_count | `0`; the table is always empty |
| `+0x04` | pstr[string_count] | strings      | None                           |

### Skill Simply Record (variable: 110 bytes + lists)

`size` bytes from `offset` in `skillsimplyoffset.dbss`. Four lists make the
record variable; offsets after a list count from the end of
`contents_group_hashes`, `next_rank_keys`, `exclusive_skill_nos` or
`related_cool_time_skill_keys`. Record counts in the table are from client 3458, and
fields noted "Always `0`" are `0` on every record of it. The sheet columns
behind the names are in Field Names.

| Offset                     | Type                  | Field               | Notes                                                              |
| -------------------------- | --------------------- | ------------------- | ------------------------------------------------------------------ |
| `+0x00`                    | u32                   | skill_key           | Equals the index key                                               |
| `+0x04`                    | u32                   | level_1_key         | `skill_no << 16 \| 1`, as in `skill.dbss`                           |
| `+0x08`                    | u32                   | kind                | `0` other, `1` active, `2` passive; equals `skilltype.dbss` `kind` on all 30,342 shared keys |
| `+0x0C`                    | u8                    | branch              | `1` Awakening (1,985 records), `2` Succession (1,122), `0` neither; see below |
| `+0x0D`                    | u8                    | opposite_branch     | The other branch: `2` where `branch` is `1`, `1` where it is `2`, `0` where it is `0` |
| `+0x0E`                    | u32                   | contents_group_count | `1` on 29,916 records, up to `4`                                  |
| `+0x12`                    | u32[contents_group_count] | contents_group_hashes | `key_hash()` of each contents group key in decimal; `0x6016CFF7` (key `0`, every region) is the first on 18,784 records; see Field Names |
| `contents_group_hashes+0x00` | u8                  | is_auto_learn_skill_by_level | `1` when the rank is learned on reaching `need_level`, without points; see below |
| `contents_group_hashes+0x01` | u32                 | need_level          | Character level needed to learn it; see below                      |
| `contents_group_hashes+0x05` | u16                 | previous_rank_no    | Skill number of the rank before it, `0` on the first rank          |
| `contents_group_hashes+0x07` | u32                 | next_rank_count     | `0` on 26,056 records, `1` on 4,099, up to `5`                     |
| `contents_group_hashes+0x0B` | u32[next_rank_count] | next_rank_keys     | Skill keys of the ranks after it, see below                        |
| `next_rank_keys+0x00`      | u8                    | require_equip_type  | Item equip type the skill needs (`itemenchant.dbss` `equip_type`); `0` none, `57` Awakening weapon; see below |
| `next_rank_keys+0x01`      | u8                    | is_weapon           | `1` when the skill is used with the main weapon (4,768 records). See below |
| `next_rank_keys+0x02`      | u8                    | is_sub_weapon       | `1` when the skill is used with the sub-weapon (451 records). See below |
| `next_rank_keys+0x03`      | u8                    | is_extractable      | `1` on every skill with a weapon, else `0` |
| `next_rank_keys+0x04`      | u8                    | is_use_avatar_mesh  | Equals `is_extractable` on nearly every skill |
| `next_rank_keys+0x05`      | u8                    | range_type          | `2` on 25,513 records, else `0` or `1` |
| `next_rank_keys+0x06`      | u8                    | is_two_handed       | `1` on one record |
| `next_rank_keys+0x07`      | u8                    | equip_slot          | Slot of `require_equip_type` (`itemenchant.dbss` `equip_slot`): `0` main weapon, `1` sub-weapon, `29` Awakening weapon, `46` none |
| `next_rank_keys+0x08`      | u8                    | enchant_fail_type   | `2` on every skill without an equip type, else `0`, `1` or `2` |
| `next_rank_keys+0x09`      | u32                   | equipped_item_key   | Item the skill needs equipped. `0` on every record, see Field Names |
| `next_rank_keys+0x0D`      | u32                   | skill_owner_type    | `0` character skill, `1` guild skill (766 records); see Field Names |
| `next_rank_keys+0x11`      | u8                    | has_awakening_abilities | `1` when the skill has Skill Add-on options (3,665 records). See Field Names |
| `next_rank_keys+0x12`      | u32                   | first_rank_key      | Level 1 key of the first rank of its chain; its own `level_1_key` on a first rank |
| `next_rank_keys+0x16`      | u8                    | is_fusion           | `1` on the 205 fusion skills, see below                            |
| `next_rank_keys+0x17`      | u8                    | condition           | `1` on 847 records; see Field Names                                |
| `next_rank_keys+0x18`      | u8                    | piece_count_of_partial_skill | As in `skilltype.dbss`. Always `0`                                 |
| `next_rank_keys+0x19`      | u8                    | can_quick_slot      | `1` when the skill can be put on a quick slot (3,592 records); see below |
| `next_rank_keys+0x1A`      | u16                   | max_level           | Highest level of the skill number; `1` on 30,288 records, else `2`, `3` or `13` |
| `next_rank_keys+0x1C`      | u64                   | class_mask          | Bit `n` set: class `n` (LOC type `21`) can learn it; see below     |
| `next_rank_keys+0x24`      | u16                   | need_skill_level_1  | Level of `need_skill_no_1` that must be learned: `1` when it is set, else `0` |
| `next_rank_keys+0x26`      | u16                   | need_skill_no_1     | Skill number that must be learned first, `0` when none             |
| `next_rank_keys+0x28`      | u16                   | need_skill_level_2  | Level of `need_skill_no_2`: `1` when it is set, else `0`           |
| `next_rank_keys+0x2A`      | u16                   | need_skill_no_2     | A second required skill, `0` when none                             |
| `next_rank_keys+0x2C`      | u64                   | need_money_for_learning | As in `skill.dbss`. Always `0`, but set on two records of client 1292 |
| `next_rank_keys+0x34`      | u16                   | need_skill_point    | Skill points it costs; `0` on 9,304 records, `1` on 17,512, up to `999` |
| `next_rank_keys+0x36`      | u32                   | need_item_key_for_learning | As in `skill.dbss`. Always `0`                                     |
| `next_rank_keys+0x3A`      | u64                   | exclusive_count     | `0` on 29,716 records, up to `5`                                   |
| `next_rank_keys+0x42`      | u16[exclusive_count]  | exclusive_skill_nos | Skill numbers it cannot be held with, see below                    |
| `exclusive_skill_nos+0x00` | u64                   | need_item_count_for_learning | As in `skill.dbss`. Always `0`                                     |
| `exclusive_skill_nos+0x08` | u8                    | is_attack_skill         | Equals `skill.dbss` `is_attack_skill` on every record; see Notes  |
| `exclusive_skill_nos+0x09` | u8                    | is_except_cool_time | `1` on 255 records, all "Black Spirit:" skills; see Field Names    |
| `exclusive_skill_nos+0x0A` | u32                   | related_cool_time_skill_count    | `1` on 155 records, else `0`                                       |
| `exclusive_skill_nos+0x0E` | u32[related_cool_time_skill_count] | related_cool_time_skill_keys     | Equals `skill.dbss` `related_cool_time_skill_keys` on every record |
| `related_cool_time_skill_keys+0x00`     | u8                    | need_buff_module_type | `buff.dbss` `effect_type` that must be active: `179` (`0xB3`) on exactly the 27 "Elvia:" skills, `202` (`0xCA`, none) on the rest; see below |

Every one of the 30,424 records on client 3458 walks to exactly its `size`
with this layout. The shortest record (114 bytes) has one contents group and
empty lists. Earlier versions of this doc called `contents_group_count`
`hash_count`, `contents_group_hashes` `unknown_hashes` (before that
`hashes`), `require_equip_type` `weapon_type`, `is_weapon` `uses_main_weapon`,
`is_sub_weapon` `uses_sub_weapon`, `equip_slot` `require_equip_slot`, `skill_owner_type`
`unknown_n0d` and `unknown_n0e`,
`condition` `unknown_n17`, `max_level` `unknown_n1a` and `unknown_n1b`,
`need_skill_level_1` and `need_skill_level_2` `has_need_skill_1` and
`has_need_skill_2`, `is_except_cool_time` `unknown_e09`,
`need_buff_module_type` `unknown_end`, `is_attack_skill` `unknown_e08`,
`is_auto_learn_skill_by_level` `unknown_h00`,
`related_cool_time_skill_keys` `base_skill_keys`, `opposite_branch`
`unknown_0d`, `equipped_item_key` `unknown_n09`, `has_awakening_abilities`
`unknown_n11`, `piece_count_of_partial_skill` `unknown_n18` and the three
learning costs `unknown_n2c`, `unknown_n36` and `unknown_e00`.

### `skillsimplyoffset.dbss`

Unlike `skilloffset.dbss` this index has no magic and no trailer: a u32 count
(`30424` on client 3458) and then 12-byte rows of u32 `skill_key`, u32
`offset`, u32 `size`, ending exactly at end of file. Read it with
`parse_bare_u32_offset_rows()`.

| Offset  | Type              | Field | Notes                  |
| ------- | ----------------- | ----- | ---------------------- |
| `+0x00` | u32               | count | `30424` on client 3458 |
| `+0x04` | Offset Row[count] | rows  | See Offset Row         |

### Offset Row (12 bytes)

| Offset  | Type | Field     | Notes                                            |
| ------- | ---- | --------- | ------------------------------------------------ |
| `+0x00` | u32  | skill_key | Record key                                       |
| `+0x04` | u32  | offset    | Absolute byte offset of the record's `skill_key` |
| `+0x08` | u32  | size      | Record size in bytes                             |

## Layout 3

The record ended with `related_cool_time_skill_keys`: `need_buff_module_type`
did not exist yet. Only the Skill Simply Record differs from Layout 4.

### Skill Simply Record (variable: 109 bytes + lists)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00`                    | u32                   | skill_key           |       |
| `+0x04`                    | u32                   | level_1_key         |       |
| `+0x08`                    | u32                   | kind                |       |
| `+0x0C`                    | u8                    | branch              |       |
| `+0x0D`                    | u8                    | opposite_branch     |       |
| `+0x0E`                    | u32                   | contents_group_count |       |
| `+0x12`                    | u32[contents_group_count] | contents_group_hashes |       |
| `contents_group_hashes+0x00` | u8                  | is_auto_learn_skill_by_level |       |
| `contents_group_hashes+0x01` | u32                 | need_level          |       |
| `contents_group_hashes+0x05` | u16                 | previous_rank_no    |       |
| `contents_group_hashes+0x07` | u32                 | next_rank_count     |       |
| `contents_group_hashes+0x0B` | u32[next_rank_count] | next_rank_keys     |       |
| `next_rank_keys+0x00`      | u8                    | require_equip_type  |       |
| `next_rank_keys+0x01`      | u8                    | is_weapon           |       |
| `next_rank_keys+0x02`      | u8                    | is_sub_weapon       |       |
| `next_rank_keys+0x03`      | u8                    | is_extractable      |       |
| `next_rank_keys+0x04`      | u8                    | is_use_avatar_mesh  |       |
| `next_rank_keys+0x05`      | u8                    | range_type          |       |
| `next_rank_keys+0x06`      | u8                    | is_two_handed       |       |
| `next_rank_keys+0x07`      | u8                    | equip_slot          |       |
| `next_rank_keys+0x08`      | u8                    | enchant_fail_type   |       |
| `next_rank_keys+0x09`      | u32                   | equipped_item_key   |       |
| `next_rank_keys+0x0D`      | u32                   | skill_owner_type    |       |
| `next_rank_keys+0x11`      | u8                    | has_awakening_abilities |       |
| `next_rank_keys+0x12`      | u32                   | first_rank_key      |       |
| `next_rank_keys+0x16`      | u8                    | is_fusion           |       |
| `next_rank_keys+0x17`      | u8                    | condition           |       |
| `next_rank_keys+0x18`      | u8                    | piece_count_of_partial_skill |       |
| `next_rank_keys+0x19`      | u8                    | can_quick_slot      |       |
| `next_rank_keys+0x1A`      | u16                   | max_level           |       |
| `next_rank_keys+0x1C`      | u64                   | class_mask          |       |
| `next_rank_keys+0x24`      | u16                   | need_skill_level_1  |       |
| `next_rank_keys+0x26`      | u16                   | need_skill_no_1     |       |
| `next_rank_keys+0x28`      | u16                   | need_skill_level_2  |       |
| `next_rank_keys+0x2A`      | u16                   | need_skill_no_2     |       |
| `next_rank_keys+0x2C`      | u64                   | need_money_for_learning |       |
| `next_rank_keys+0x34`      | u16                   | need_skill_point    |       |
| `next_rank_keys+0x36`      | u32                   | need_item_key_for_learning |       |
| `next_rank_keys+0x3A`      | u64                   | exclusive_count     |       |
| `next_rank_keys+0x42`      | u16[exclusive_count]  | exclusive_skill_nos |       |
| `exclusive_skill_nos+0x00` | u64                   | need_item_count_for_learning |       |
| `exclusive_skill_nos+0x08` | u8                    | is_attack_skill         |       |
| `exclusive_skill_nos+0x09` | u8                    | is_except_cool_time |       |
| `exclusive_skill_nos+0x0A` | u32                   | related_cool_time_skill_count    |       |
| `exclusive_skill_nos+0x0E` | u32[related_cool_time_skill_count] | related_cool_time_skill_keys     |       |

## Layout 2

`is_except_cool_time` did not exist yet, so `related_cool_time_skill_count`
followed `is_attack_skill`. Only the Skill Simply Record differs from
Layout 3.

### Skill Simply Record (variable: 108 bytes + lists)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00`                    | u32                   | skill_key           |       |
| `+0x04`                    | u32                   | level_1_key         |       |
| `+0x08`                    | u32                   | kind                |       |
| `+0x0C`                    | u8                    | branch              |       |
| `+0x0D`                    | u8                    | opposite_branch     |       |
| `+0x0E`                    | u32                   | contents_group_count |       |
| `+0x12`                    | u32[contents_group_count] | contents_group_hashes |       |
| `contents_group_hashes+0x00` | u8                  | is_auto_learn_skill_by_level |       |
| `contents_group_hashes+0x01` | u32                 | need_level          |       |
| `contents_group_hashes+0x05` | u16                 | previous_rank_no    |       |
| `contents_group_hashes+0x07` | u32                 | next_rank_count     |       |
| `contents_group_hashes+0x0B` | u32[next_rank_count] | next_rank_keys     |       |
| `next_rank_keys+0x00`      | u8                    | require_equip_type  |       |
| `next_rank_keys+0x01`      | u8                    | is_weapon           |       |
| `next_rank_keys+0x02`      | u8                    | is_sub_weapon       |       |
| `next_rank_keys+0x03`      | u8                    | is_extractable      |       |
| `next_rank_keys+0x04`      | u8                    | is_use_avatar_mesh  |       |
| `next_rank_keys+0x05`      | u8                    | range_type          |       |
| `next_rank_keys+0x06`      | u8                    | is_two_handed       |       |
| `next_rank_keys+0x07`      | u8                    | equip_slot          |       |
| `next_rank_keys+0x08`      | u8                    | enchant_fail_type   |       |
| `next_rank_keys+0x09`      | u32                   | equipped_item_key   |       |
| `next_rank_keys+0x0D`      | u32                   | skill_owner_type    |       |
| `next_rank_keys+0x11`      | u8                    | has_awakening_abilities |       |
| `next_rank_keys+0x12`      | u32                   | first_rank_key      |       |
| `next_rank_keys+0x16`      | u8                    | is_fusion           |       |
| `next_rank_keys+0x17`      | u8                    | condition           |       |
| `next_rank_keys+0x18`      | u8                    | piece_count_of_partial_skill |       |
| `next_rank_keys+0x19`      | u8                    | can_quick_slot      |       |
| `next_rank_keys+0x1A`      | u16                   | max_level           |       |
| `next_rank_keys+0x1C`      | u64                   | class_mask          |       |
| `next_rank_keys+0x24`      | u16                   | need_skill_level_1  |       |
| `next_rank_keys+0x26`      | u16                   | need_skill_no_1     |       |
| `next_rank_keys+0x28`      | u16                   | need_skill_level_2  |       |
| `next_rank_keys+0x2A`      | u16                   | need_skill_no_2     |       |
| `next_rank_keys+0x2C`      | u64                   | need_money_for_learning |       |
| `next_rank_keys+0x34`      | u16                   | need_skill_point    |       |
| `next_rank_keys+0x36`      | u32                   | need_item_key_for_learning |       |
| `next_rank_keys+0x3A`      | u64                   | exclusive_count     |       |
| `next_rank_keys+0x42`      | u16[exclusive_count]  | exclusive_skill_nos |       |
| `exclusive_skill_nos+0x00` | u64                   | need_item_count_for_learning |       |
| `exclusive_skill_nos+0x08` | u8                    | is_attack_skill         |       |
| `exclusive_skill_nos+0x09` | u32                   | related_cool_time_skill_count    |       |
| `exclusive_skill_nos+0x0D` | u32[related_cool_time_skill_count] | related_cool_time_skill_keys     |       |

## Layout 1

The record ended with `is_attack_skill`, without the related cooldown list.
Only the Skill Simply Record differs from Layout 2.

### Skill Simply Record (variable: 104 bytes + lists)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00`                    | u32                   | skill_key           |       |
| `+0x04`                    | u32                   | level_1_key         |       |
| `+0x08`                    | u32                   | kind                |       |
| `+0x0C`                    | u8                    | branch              |       |
| `+0x0D`                    | u8                    | opposite_branch     |       |
| `+0x0E`                    | u32                   | contents_group_count |       |
| `+0x12`                    | u32[contents_group_count] | contents_group_hashes |       |
| `contents_group_hashes+0x00` | u8                  | is_auto_learn_skill_by_level |       |
| `contents_group_hashes+0x01` | u32                 | need_level          |       |
| `contents_group_hashes+0x05` | u16                 | previous_rank_no    |       |
| `contents_group_hashes+0x07` | u32                 | next_rank_count     |       |
| `contents_group_hashes+0x0B` | u32[next_rank_count] | next_rank_keys     |       |
| `next_rank_keys+0x00`      | u8                    | require_equip_type  |       |
| `next_rank_keys+0x01`      | u8                    | is_weapon           |       |
| `next_rank_keys+0x02`      | u8                    | is_sub_weapon       |       |
| `next_rank_keys+0x03`      | u8                    | is_extractable      |       |
| `next_rank_keys+0x04`      | u8                    | is_use_avatar_mesh  |       |
| `next_rank_keys+0x05`      | u8                    | range_type          |       |
| `next_rank_keys+0x06`      | u8                    | is_two_handed       |       |
| `next_rank_keys+0x07`      | u8                    | equip_slot          |       |
| `next_rank_keys+0x08`      | u8                    | enchant_fail_type   |       |
| `next_rank_keys+0x09`      | u32                   | equipped_item_key   |       |
| `next_rank_keys+0x0D`      | u32                   | skill_owner_type    |       |
| `next_rank_keys+0x11`      | u8                    | has_awakening_abilities |       |
| `next_rank_keys+0x12`      | u32                   | first_rank_key      |       |
| `next_rank_keys+0x16`      | u8                    | is_fusion           |       |
| `next_rank_keys+0x17`      | u8                    | condition           |       |
| `next_rank_keys+0x18`      | u8                    | piece_count_of_partial_skill |       |
| `next_rank_keys+0x19`      | u8                    | can_quick_slot      |       |
| `next_rank_keys+0x1A`      | u16                   | max_level           |       |
| `next_rank_keys+0x1C`      | u64                   | class_mask          |       |
| `next_rank_keys+0x24`      | u16                   | need_skill_level_1  |       |
| `next_rank_keys+0x26`      | u16                   | need_skill_no_1     |       |
| `next_rank_keys+0x28`      | u16                   | need_skill_level_2  |       |
| `next_rank_keys+0x2A`      | u16                   | need_skill_no_2     |       |
| `next_rank_keys+0x2C`      | u64                   | need_money_for_learning |       |
| `next_rank_keys+0x34`      | u16                   | need_skill_point    |       |
| `next_rank_keys+0x36`      | u32                   | need_item_key_for_learning |       |
| `next_rank_keys+0x3A`      | u64                   | exclusive_count     |       |
| `next_rank_keys+0x42`      | u16[exclusive_count]  | exclusive_skill_nos |       |
| `exclusive_skill_nos+0x00` | u64                   | need_item_count_for_learning |       |
| `exclusive_skill_nos+0x08` | u8                    | is_attack_skill         |       |

I found Layouts 1 to 3 by walking every record of clients 1292, 1391, 1481
and 1674 to its last byte. `is_attack_skill` equals the `skill.dbss` byte of
the same name on all records of the four clients. The parser reads a file
with the first layout, in client order, under which every record ends at its
size.

## `need_level` and `need_skill_point`

Checked on bdocodex: "Grave Digging III" (1761) needs level 58 and 33 skill
points and stores `58` and `33`; "Imminent Doom" (1209) needs level 50 and 1
point and stores `50` and `1`. Checked in game (2026-10-01) on Wizard: the
tooltips of "Fireball IV" (level 30), "Lightning V" (46) and "Teleport III"
(51) show those levels and 0 skill points, "Mind Training XX" costs 3 points
and "Unyielding Might" needs level 62 and 10 points, all as stored. Both
values match the learning requirement fields of the skill tooltip Lua
(`_needCharacterLevelForLearning`, `_needSkillPointForLearning`).

`need_level` is `1` on 19,189 records and `0` on 4,760. Real requirements go
up to `60`, plus one `62` ("Unyielding Might"). The 207 records at `99` (192)
and `100` (15, the Berserker "Blood Call" ranks and Ranger "(Not in Use) Wind
Spirit") are far past any real character: the top player is level 70 in
October 2026, and active players sit around 61 to 63. 152 of them also store
`99` skill points, and 39 of the `99` records are named `(Not in Use)`, so
both values lock out skills that are retired or not learned from the skill
window.

## `is_auto_learn_skill_by_level`

The skill window and skill tooltip Lua (`panel_window_skill_global.luac`,
`panel_tooltip_skillgroup_1.luac`) ask a rank `isAutoLearnSkillByLevel()`. In
`BlackDesert64` on client 1784 that method reads no stored byte: it looks the
rank up in the `skill.dbss` records and returns `1` when `need_level` is above
`0`, `need_skill_point` is `0` and both `is_fusion` and
`is_developing_contents` are `0`. The version 1784 server's `LearnSkill` makes the same test on its
rank record.

This byte is that rule, stored: it equals the rule computed from
`skill.dbss` on all 22,932 shared ranks of client 1784 and all 30,547 of
client 3483. I read the method in the client 1784 executable only; client
3483 is checked by the data alone.
`test_auto_learn_flag_is_the_client_rule_over_skill_dbss` repeats the
comparison on the installed client.

Checked in the running client 1784 (2026-11-14): `isAutoLearnSkillByLevel()`
returns the stored byte on all 10 ranks tried. It is `1` on "Black Spirit:
Bolt of Radiance I" (3963), "Bolt of Radiance I" (3417), "Earth Shatter I"
(3367), "Black Spirit: Earth Shatter I" (3957), "Flute Buff" (88),
"BathTub/Forest Wagon" (136), "Spirit Arrow I" (3328), "Evasion" (3347) and
"Zephyr Leap" (3441), and `0` on "Grace of Sylvia I" (3381), which costs 3
points.

Ranks at `0` points without the flag are the ones the rule leaves out. On
client 3483 there are 4,687: 4,482 with `need_level` `0` (granted by a quest
or item, such as Wizard's "Access Awakening Requirement"), the 192 fusion
skills at levels 56 to 58 and 13 fusion skills at `need_level` `0`. None of
them is left out by `is_developing_contents` alone. The byte sits where the 2016 `gc::SkillStaticStatus` has
`_isPromptForLearning`, but it is not the `IsPrompt_ForLearning` column: on
client 3473, 4,715 shared ranks have the column at `1` and the byte at `0`.
`skill.dbss` stores that column as `is_prompt_for_learning`.

## `need_skill_no_1` and `need_skill_no_2`

The skill tooltip Lua reads them as `_needSkillNo1` and `_needSkillNo2`.
"Grave Digging III" needs `1760` "Grave Digging II" and `1712` "Awakening:
Goyen's Greatsword", the two prerequisites bdocodex lists. 6,391 records set
the first and 1,486 the second; every value is a skill number of this table.

Each number follows its `need_skill_level_*`, the level of that skill that
must be learned, `1` wherever a number is set. Read as one u32, the pair is a
skill key (`skill_no << 16 | level`), the 2016 `_needPreSkillKeyForLearning`.

## `previous_rank_no`, `next_rank_keys` and `first_rank_key`

The three fields link the ranks of a skill line ("Grave Digging I" to "IV",
"Hammer Mastery I" to "IV"). On all 30,424 records `next_rank_keys` holds
exactly the keys whose `previous_rank_no` is this skill, and following
`previous_rank_no` back ends at the skill named by `first_rank_key`.

`next_rank_keys` is narrower than `skill.dbss` `next_skill_keys` and equal to
it on 29,014 records: it leaves out what a rank only unlocks ("Sudden
Decapitation IV" lists no next rank here, `skill.dbss` lists "Core: Sudden
Decapitation") and the guild skill chains ("Ample Storage Lv. 26" to "Lv.
27").

## `class_mask`

| Value              | Records | Meaning                                          |
| ------------------ | ------- | ------------------------------------------------ |
| `0x7FFFFFFFFFFF`   | 18,392  | Every class: item, event, guild and life skills  |
| `0`                | 4,295   | No class: ship, wagon and item effect skills     |
| one bit            | 7,043   | One class, e.g. `0x1` Warrior, `0x100` Sorceress |
| several bits       | 694     | Shared skills, e.g. `0x90000000` Wizard and Witch, `0x6000000` Kunoichi and Ninja |

Bit `n` is class type `n`, the value LOC type `21` names (`0` Warrior, `4`
Ranger, `8` Sorceress, `32` Seraph). Every single-bit skill sampled belongs
to the class of its bit. Musa and Maehwa skills share a bit with class `22`
("Temp Maehwa"): `0x500000` and `0x600000`.

## `exclusive_skill_nos`

Set on 708 records, in two patterns. The "Core:" skills of a class list every
other Core of that class ("Core: Soul Shower" lists the five other Woosa
Cores), and the "Absolute:" and "Prime:" versions of a skill list each other
("Absolute: Heavy Strike" and "Prime: Heavy Strike I"). 1,400 of the 1,410
entries are mutual. bdocodex shows the list on "Prime: Fireball I" (4941) as
"Skills you cannot learn after learning this skill: Absolute: Fireball". In
game (Wizard) only one Core can be selected at a time, and only on the
Awakening branch.

## `branch`

`1` on every "Awakening:" and "Core:" skill and on the Awakening weapon
skills ("Water Sphere I" to "III"), `2` on 972 of the 1,051 "Prime:" skills
and on 99 "Succession:" skills, `0` on the rest, which both branches use.
Cores are Awakening-only in game, matching their `1`. The client Lua reads a
skill's branch with `getSkillAwakenBranchType`.

## `is_fusion`

Fusion skills are learned by combining two skills at levels 56, 57 and 58,
cost no skill points, and each class picks three of its six (one per level
row). 192 of the 205 flagged records are exactly 64 per level (32 classes
times two options) with `need_level` `56`, `57` or `58`; on Wizard they are
"Sage's Light", "Sage's Rage", "Trembling Thunder", "Swift Earthquake",
"Lightning Spear" and "Mana Arrows". The two skills a fusion combines are not
stored here (the Lua reads them with `ToClient_getFusionMainSkillNoByClassType`
and `ToClient_getFusionSubSkillNoByClassType`), and neither is the one-per-row
choice: `exclusive_skill_nos` is empty on them.

## `can_quick_slot`

Checked in game (2026-10-01) on 15 Wizard skills: the tooltip line "Can be
added to a Quick Slot" appears exactly where the byte is `1` ("Teleport III",
"Healing Aura V", "Speed Spell III", "Absolute: Fireball", "Absolute: Dagger
Stab", "Prime: Lightning III", "Magma Bomb") and not where it is `0` ("Magic
Arrow V", "Magical Evasion V", "Ultimate: Teleport", "Flow: Magical Evasion",
"Absolute: Lightning Chain", "Absolute: Blizzard", "Elementalization",
"Barrage of Water"). It splits even within a line: "Teleport III" is `1`,
"Ultimate: Teleport" `0`. Every flagged record is an active skill on Wizard;
basic attacks, Flow follow-ups, Cores and passives are `0`.

## `require_equip_type`, `is_weapon` and `is_sub_weapon`

Checked in game (2026-10-01) on Wizard tooltips. On class skills the four
bytes from `next_rank_keys+0x01` take only four patterns:

| `+0x01` to `+0x04` | Class skills | Wizard example and tooltip                                       |
| -------------- | ------------ | ---------------------------------------------------------------- |
| `01 00 01 01`  | 4,488        | "Fireball IV", a staff skill: "Can be used via a Quick Slot with your sphera" |
| `00 00 01 01`  | 1,966        | "Water Sphere III", a sphera skill: "Can be used via a Quick Slot with your staff" |
| `00 01 01 01`  | 451          | "Absolute: Dagger Stab", a dagger skill                           |
| `00 00 00 00`  | 832          | Passives and fusion skills                                       |

`is_weapon` is `1` on the main weapon skills, including 874 Succession
ones (Prime skills use the main weapon). The second pattern is the Awakening
weapon: 1,945 of its 1,966 class skills have `branch` `1`, and
`require_equip_type` is `57` on all of them. The third is the sub-weapon
(`is_sub_weapon`).

`require_equip_type` names the weapon: `57` on every Awakening skill, one
value per class on main weapon skills (Wizard `6`, Nova `86`), and on
sub-weapon skills the sub-weapon itself, shared where classes share one:

| `require_equip_type` | Sub-weapon skills                                         |
| -------------------- | --------------------------------------------------------- |
| `8`           | Shield: Warrior "Shield Strike", Valkyrie "Shield Chase", Guardian "Guard" |
| `32`          | Dagger: Wizard and Witch "Dagger Stab"                            |
| `36`          | Horn bow: Musa and Maehwa "Stub Arrow"                            |
| `55`          | Kunai: Kunoichi and Ninja "Kunai Throw"                           |
| `56`          | Shuriken: Kunoichi and Ninja "Shuriken Throw"                     |
| `87`          | Quoratum, Nova's sub-weapon: "Quoratum's Opening" ("Raise your quoratum, then dash forward"), "Command: Passed Pawn" |

The other sub-weapon values belong to one class each (Dosa `110`, Hashashin
`81`, Corsair `90`, Lahn `70`, Deadeye `113`, Woosa `99`).

The nine bytes from `next_rank_keys+0x00` are an item equip type. Only
`require_equip_type` is data, the client fills the other eight from a fixed
table by its number. See [Equip Type Bytes](itemenchant_dbss.md#equip-type-bytes): 59 of the 61
types here also occur on an item of client 3561, with the same nine bytes.

## `need_buff_module_type`

`179` (`0xB3`) marks exactly the 27 "Elvia:" skills. Those only work while
an Elvia weapon buff is active: the buff comes from orbs that drop in Elvia,
lasts 10 minutes, and enables the class's Elvia skill. `179` is the
`buff.dbss` `effect_type` of the Elvia weapon blessings. Every other record
stores `202` (`0xCA`) on client 3473, one past the highest `effect_type` in
its `buff.dbss` (`201`); a private server's file on client 1784 stores `182`
there.

## Notes

- `0x6016CFF7`, `key_hash("0")`, also sits in the `skilltype.dbss`
  configuration of 18,744 records (client 3458), close to the 18,784 here, so
  that configuration likely holds the same contents group list.
- The MP and stamina costs a tooltip shows are not here; they are in
  [`skill.dbss`](skill_dbss.md) (`resource_cost`, `stamina_cost`).
- Protection (Super Armor, Frontal Guard, Invincible) is not here either: no
  byte separates "Frigid Fog IV" and "Earthquake IV" (Super Armor in game)
  from "Fireball IV" or "Lightning V". The tooltip's "Effect Details" lines
  are LOC type `46`, keyed by 32-bit IDs that appear in none of the skill
  tables; the class action chart (`.paac`) is the likely source.
- `is_attack_skill` follows the damage line of the tooltip's "Effect Details" on
  7 of 8 Wizard skills checked in game. It is `1` on "Flame's Calling",
  "Magma Bomb" and "Fireball IV", which show damage, and `0` on
  "Archwizardry: Mass Teleport", "Prime: Elemental Palace", "Speed Spell III"
  and "Summon: Keeper Marg", which show none. "Elementalization" is the
  exception: it stores `1` but deals no damage (it moves the character
  backwards for 250 stamina, 5 s cooldown). No sheet column matches it; the
  name comes from `skill.dbss`, see Field Names.

## Field Names

The client can fill the whole record from the `skill.dbss` and
`skilltype.dbss` records of the skill. I read that step in the decompiled
version 1784 game code, and it names every field no column value could:

| Field | Filled from |
| ----- | ----------- |
| `opposite_branch` | `skilltype.dbss` `branch`: `1` gives `2`, any other set value gives `1` |
| `equipped_item_key` | The `EquipedItemID` column of `SkillType_Table_New`, which `skilltype.dbss` does not store. 2016 `_equippedItemKey` |
| `has_awakening_abilities` | `1` when bit `0x20` of `skilltype.dbss` `skill_flags` is set and the first rank has a row in [`skillawakeningability2.bss`](../bss/skillawakeningability2_bss.md) |
| `piece_count_of_partial_skill` | `skilltype.dbss` `piece_count_of_partial_skill` |
| `need_money_for_learning`, `need_item_key_for_learning`, `need_item_count_for_learning` | The `skill.dbss` fields of the same names |

Computed from the other files, every one of them but `equipped_item_key`
equals the stored value on all records of clients 1292, 1379, 1381, 1417,
1485, 1500, 1674, 1784, 2250, 2259, 3482 and 3561, which covers the four
layouts. Client 1292 has two records with a `need_money_for_learning`, the
same in both files. `EquipedItemID` is empty on every sheet row, so
`equipped_item_key` is `0` on all of these clients. The game code checks an
item against it when it decides whether the player's equipment allows a
skill, and compares the player's money and item count with the three
learning costs.

`has_awakening_abilities` equals either of its two conditions alone on these
clients.

The record joins two sheets of the version 1784 server datasheets' skill
workbooks: `SkillType_Table_New`, one row per skill number, and
`Skill_Table_New`, one row per skill rank. I matched every record field
against every column by value, twice: client 3473's file against the sheets of
the server's `DataSheets.bexcel` (22,829 shared skill numbers and 22,876
shared ranks), and that server's own `skillsimply.dbss` against the `.xlsm`
sheets it was compiled from (27,310 and 27,360). Where the 2016 client's
`gc::SkillTypeStaticStatus` and `gc::SkillStaticStatus` have the member, it is
listed.

| Field | Column | 2016 member | Equal, client 3473 | Equal, client 1784 |
| ----- | ------ | ----------- | ------------------ | ------------------ |
| `kind` | `SkillType` | `_skillType` | 22,540 | 27,309 |
| `branch` | `BranchType` | | 22,768 | 27,308 |
| `contents_group_hashes` | `ContentsGroupKey`, hashed | `_contentsGroupKey` | 22,346 | 27,310 |
| `previous_rank_no` | `UpgradeSkillType` | `_upgradedFrom` | 22,730 | 27,308 |
| `require_equip_type` | `RequireEquipType` | `_requireEquipType` | 22,751 | 27,310 |
| `skill_owner_type` | `SkillOwnerType` | `_skillOwnerType` | 22,829 | 27,310 |
| `condition` | `Condition` | | 22,714 | 27,309 |
| `can_quick_slot` | `IsSettableQuickSlot` | `_isSettableQuickSlot` | 22,701 | 27,307 |
| `class_mask` bits 0 to 31 | `0` to `31` | `_usableClassType` | 21,923 | 27,147 |
| `exclusive_skill_nos` | `ForbidSkillType` | `_forbidSkill` | 22,798 | 27,310 |
| `need_buff_module_type` | `NeedBuffModuleType` | | 23 of 23 set | 24 of 24 set |
| `need_level` | `PcLevel_ForLearning` | `_needCharacterLevelForLearning` | 22,049 | 26,924 |
| `need_skill_point` | `SkillPoint_ForLearning` | `_needSkillPointForLearning` | 19,409 | 27,020 |
| `need_skill_level_1`, `need_skill_no_1` | `NeedSkillLevelNo0_ForLearning`, `NeedSkillNo0_ForLearning` | `_needPreSkillKeyForLearning` | 22,399, 22,695 | 27,038, 27,354 |
| `need_skill_level_2`, `need_skill_no_2` | `NeedSkillLevelNo1_ForLearning`, `NeedSkillNo1_ForLearning` | `_needPreSkillKeyForLearning` | 22,646, 22,795 | 27,326, 27,355 |
| `is_fusion` | `IsFusion` | | 22,876 | 27,348 |
| `is_except_cool_time` | `ExceptCoolTime` | | 22,875 | 27,360 |

The fields named before (`kind`, `branch`, the rank, need, weapon and
quick slot fields, `class_mask`, `exclusive_skill_nos`, `is_fusion`) match
their columns; `weapon_type` takes the column's name `require_equip_type`,
and the `has_need_skill_*` flags turn out to be the required skill's level.

- `contents_group_hashes` stores `key_hash()` (`_common/string_hash.py`, the
  `stringtable.bss` key hash: lookup3 `hashlittle` over UTF-16LE, seed
  `0xC5EDE`) of each `ContentsGroupKey` written in decimal, one entry per key
  of the cell: `key_hash("0")` is `0x6016CFF7`, `key_hash("909")` the
  `0xD6CCB471` of "Water Sphere II". Every hash on client 3473 decodes to a
  key below 32,768; the parser reads them back as `contents_group_keys`. By
  the sheet comment the key lets the service operator turn a content on or
  off, and `0` applies in every service region.
- `kind` follows the 2016 enum `SkillType`: `eItemSkillType` `0`,
  `eActiveSkillType` `1`, `ePassiveSkillType` `2`, `eProductSkillType` `3`
  (no record stores `3`).
- `skill_owner_type` follows the 2016 enum `SkillOwnerType`
  (`eSkillOwnerTypeActor` `0`, `eSkillOwnerTypeGuild` `1`) and the sheet
  comment ("0: normal skill, 1: guild skill"). On client 3473 the 766 guild
  records are 650 passives and 116 actives, all with every class bit set,
  such as "Ample Storage Lv. 26" and "Boost Morale".
- `is_except_cool_time` is the `isExceptCoolTime()` of the skill wrapper in
  the client Lua. When an effect cuts every cooldown, the quick slot and
  cooldown panels (`panel_quickslot.luac`, `panel_skillcooltime.luac`,
  `panel_skillcooltimequickslot.luac`) replay the cooldown effect on each
  slot except the skills with this flag. On client 3473 it is set on 255 of
  the 750 "Black Spirit:" records and on nothing else.
- `max_level` is the highest level of its skill number on all 30,487 records
  of client 3473 and all 27,580 of a private server's file. The 2016 struct
  calls it `_masterLevel` (a u16) and no sheet column holds it; the field
  and the handler's column use "max level", the client's own term ("Max
  Level", 최대 레벨), since "master level" appears nowhere in the client text.
- `condition` is a flag column whose sheet comment reads "all condition
  checks (work in progress)". On client 3473 it is set on 787 records, such
  as the Scholar Cores and "Black Spirit: Soul Shower"; what it gates is
  open.
- `need_buff_module_type`: the sheet comment reads "buff module number to
  check when using the skill", and `buff.dbss` `effect_type` is the 2016
  buff `_moduleType`.
- `is_weapon` to `enchant_fail_type` have no column. Their names are in
  [Equip Type Bytes](itemenchant_dbss.md#equip-type-bytes).
- `is_attack_skill` and `related_cool_time_skill_keys` equal the
  `skill.dbss` fields of those names on every record and take their names
  from there (`skill_dbss.md`, Field Names): the version 1784 server's file
  reader puts the byte in the member the 2016 struct calls `_isAttackSkill`,
  and the list is the `RelatedCoolTimeSkillNo` column.
