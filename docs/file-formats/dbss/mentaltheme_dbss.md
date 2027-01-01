# `mentaltheme.dbss` Format

## Purpose

Defines the knowledge group/category tree. Each theme record stores a group ID, Korean inline group name, parent group, energy reward thresholds, the theme's bookshelf item, direct knowledge entries, and child theme IDs.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes   | Records                       | Row bytes                   |
| ------ | -------------- | ------------------------ | ------- | ----------------------------- | --------------------------- |
| 3      | 1346 and later | `mentaltheme.dbss`       | 109,869 | 939 Record, 939 Theme Payload | 47 to 1,589, 117 on average |
| 3      | 1346 and later | `mentalthemeoffset.dbss` | 9,394   | 939 Offset Row                | 10                          |
| 2      | 1286 to 1341   | `mentaltheme.dbss`       | 62,861  | 633 Theme Payload             | 45 to 1,257, 99 on average  |
| 2      | 1286 to 1341   | `mentalthemeoffset.dbss` | 6,334   | 633 Offset Row                | 10                          |
| 1      | 1226           | `mentaltheme.dbss`       | 58,173  | 611 Theme Payload             | 41 to 1,253, 95 on average  |
| 1      | 1226           | `mentalthemeoffset.dbss` | 6,114   | 611 Offset Row                | 10                          |

| Layout | File                     | Known              | Unknown    |
| ------ | ------------------------ | ------------------ | ---------- |
| 3      | `mentaltheme.dbss`       | 109,869 B (100.0%) | 0 B (0.0%) |
| 3      | `mentalthemeoffset.dbss` | 9,394 B (100.0%)   | 0 B (0.0%) |
| 2      | `mentaltheme.dbss`       | 62,861 B (100.0%)  | 0 B (0.0%) |
| 2      | `mentalthemeoffset.dbss` | 6,334 B (100.0%)   | 0 B (0.0%) |
| 1      | `mentaltheme.dbss`       | 58,173 B (100.0%)  | 0 B (0.0%) |
| 1      | `mentalthemeoffset.dbss` | 6,114 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `7e3dfa16c953`  |
| 3561   | Layout 3 | `7e3dfa16c953`  |
| 3537   | Layout 3 | `7e3dfa16c953`  |
| 3483   | Layout 3 | `7e3dfa16c953`  |
| 3482   | Layout 3 | `7e3dfa16c953`  |
| 3474   | Layout 3 | `7e3dfa16c953`  |
| 3473   | Layout 3 | `7e3dfa16c953`  |
| 3464   | Layout 3 | `7e3dfa16c953`  |
| 3458   | Layout 3 | `7e3dfa16c953`  |
| 3454   | Layout 3 | `7e3dfa16c953`  |
| 3444   | Layout 3 | `7e3dfa16c953`  |
| 3435   | Layout 3 | `7e3dfa16c953`  |
| 3426   | Layout 3 | `7e3dfa16c953`  |
| 3418   | Layout 3 | `7e3dfa16c953`  |
| 3412   | Layout 3 | `7e3dfa16c953`  |
| 3402   | Layout 3 | `7e3dfa16c953`  |
| 3396   | Layout 3 | `7e3dfa16c953`  |
| 3387   | Layout 3 | `7e3dfa16c953`  |
| 3381   | Layout 3 | `7e3dfa16c953`  |
| 3373   | Layout 3 | `7e3dfa16c953`  |
| 3364   | Layout 3 | `7e3dfa16c953`  |
| 3356   | Layout 3 | `7e3dfa16c953`  |
| 3349   | Layout 3 | `7e3dfa16c953`  |
| 3342   | Layout 3 | `7e3dfa16c953`  |
| 3335   | Layout 3 | `7e3dfa16c953`  |
| 3326   | Layout 3 | `7e3dfa16c953`  |
| 3321   | Layout 3 | `7e3dfa16c953`  |
| 3314   | Layout 3 | `7e3dfa16c953`  |
| 3303   | Layout 3 | `7e3dfa16c953`  |
| 3302   | Layout 3 | `7e3dfa16c953`  |
| 3293   | Layout 3 | `7e3dfa16c953`  |
| 3283   | Layout 3 | `7e3dfa16c953`  |
| 3275   | Layout 3 | `7e3dfa16c953`  |
| 3267   | Layout 3 | `7e3dfa16c953`  |
| 3258   | Layout 3 | `7e3dfa16c953`  |
| 3251   | Layout 3 | `7e3dfa16c953`  |
| 3242   | Layout 3 | `7e3dfa16c953`  |
| 3235   | Layout 3 | `7e3dfa16c953`  |
| 3229   | Layout 3 | `7e3dfa16c953`  |
| 3212   | Layout 3 | `7e3dfa16c953`  |
| 3203   | Layout 3 | `7e3dfa16c953`  |
| 3193   | Layout 3 | `7e3dfa16c953`  |
| 3186   | Layout 3 | `7e3dfa16c953`  |
| 3177   | Layout 3 | `7e3dfa16c953`  |
| 3169   | Layout 3 | `7e3dfa16c953`  |
| 3158   | Layout 3 | `7e3dfa16c953`  |
| 3151   | Layout 3 | `7e3dfa16c953`  |
| 3144   | Layout 3 | `7e3dfa16c953`  |
| 3133   | Layout 3 | `7e3dfa16c953`  |
| 3125   | Layout 3 | `7e3dfa16c953`  |
| 3118   | Layout 3 | `7e3dfa16c953`  |
| 3111   | Layout 3 | `7e3dfa16c953`  |
| 3103   | Layout 3 | `7e3dfa16c953`  |
| 3095   | Layout 3 | `7e3dfa16c953`  |
| 3086   | Layout 3 | `7e3dfa16c953`  |
| 3072   | Layout 3 | `7e3dfa16c953`  |
| 3062   | Layout 3 | `7e3dfa16c953`  |
| 3052   | Layout 3 | `7e3dfa16c953`  |
| 3045   | Layout 3 | `7e3dfa16c953`  |
| 3037   | Layout 3 | `7e3dfa16c953`  |
| 3030   | Layout 3 | `7e3dfa16c953`  |
| 3021   | Layout 3 | `7e3dfa16c953`  |
| 3012   | Layout 3 | `7e3dfa16c953`  |
| 3002   | Layout 3 | `7e3dfa16c953`  |
| 2995   | Layout 3 | `7e3dfa16c953`  |
| 2987   | Layout 3 | `7e3dfa16c953`  |
| 2978   | Layout 3 | `7e3dfa16c953`  |
| 2970   | Layout 3 | `7e3dfa16c953`  |
| 2959   | Layout 3 | `7e3dfa16c953`  |
| 2951   | Layout 3 | `7e3dfa16c953`  |
| 2942   | Layout 3 | `7e3dfa16c953`  |
| 2935   | Layout 3 | `7e3dfa16c953`  |
| 2932   | Layout 3 | `7e3dfa16c953`  |
| 2923   | Layout 3 | `7e3dfa16c953`  |
| 2919   | Layout 3 | `7e3dfa16c953`  |
| 2907   | Layout 3 | `7e3dfa16c953`  |
| 2900   | Layout 3 | `7e3dfa16c953`  |
| 2891   | Layout 3 | `7e3dfa16c953`  |
| 2882   | Layout 3 | `7e3dfa16c953`  |
| 2872   | Layout 3 | `7e3dfa16c953`  |
| 2863   | Layout 3 | `7e3dfa16c953`  |
| 2855   | Layout 3 | `7e3dfa16c953`  |
| 2849   | Layout 3 | `7e3dfa16c953`  |
| 2844   | Layout 3 | `7e3dfa16c953`  |
| 2834   | Layout 3 | `7e3dfa16c953`  |
| 2825   | Layout 3 | `7e3dfa16c953`  |
| 2819   | Layout 3 | `7e3dfa16c953`  |
| 2811   | Layout 3 | `7e3dfa16c953`  |
| 2803   | Layout 3 | `7e3dfa16c953`  |
| 2794   | Layout 3 | `7e3dfa16c953`  |
| 2783   | Layout 3 | `7e3dfa16c953`  |
| 2774   | Layout 3 | `7e3dfa16c953`  |
| 2765   | Layout 3 | `7e3dfa16c953`  |
| 2756   | Layout 3 | `7e3dfa16c953`  |
| 2750   | Layout 3 | `7e3dfa16c953`  |
| 2743   | Layout 3 | `7e3dfa16c953`  |
| 2736   | Layout 3 | `7e3dfa16c953`  |
| 2726   | Layout 3 | `7e3dfa16c953`  |
| 2717   | Layout 3 | `7e3dfa16c953`  |
| 2709   | Layout 3 | `7e3dfa16c953`  |
| 2703   | Layout 3 | `7e3dfa16c953`  |
| 2695   | Layout 3 | `7e3dfa16c953`  |
| 2684   | Layout 3 | `7e3dfa16c953`  |
| 2672   | Layout 3 | `7e3dfa16c953`  |
| 2665   | Layout 3 | `7e3dfa16c953`  |
| 2657   | Layout 3 | `7e3dfa16c953`  |
| 2649   | Layout 3 | `7e3dfa16c953`  |
| 2644   | Layout 3 | `7e3dfa16c953`  |
| 2637   | Layout 3 | `7e3dfa16c953`  |
| 2629   | Layout 3 | `7e3dfa16c953`  |
| 2619   | Layout 3 | `7e3dfa16c953`  |
| 2612   | Layout 3 | `7e3dfa16c953`  |
| 2606   | Layout 3 | `7e3dfa16c953`  |
| 2602   | Layout 3 | `7e3dfa16c953`  |
| 2601   | Layout 3 | `7e3dfa16c953`  |
| 2592   | Layout 3 | `7e3dfa16c953`  |
| 2583   | Layout 3 | `7e3dfa16c953`  |
| 2575   | Layout 3 | `7e3dfa16c953`  |
| 2567   | Layout 3 | `7e3dfa16c953`  |
| 2560   | Layout 3 | `7e3dfa16c953`  |
| 2553   | Layout 3 | `7e3dfa16c953`  |
| 2545   | Layout 3 | `7e3dfa16c953`  |
| 2538   | Layout 3 | `7e3dfa16c953`  |
| 2529   | Layout 3 | `7e3dfa16c953`  |
| 2519   | Layout 3 | `7e3dfa16c953`  |
| 2513   | Layout 3 | `7e3dfa16c953`  |
| 2510   | Layout 3 | `7e3dfa16c953`  |
| 2507   | Layout 3 | `7e3dfa16c953`  |
| 2503   | Layout 3 | `7e3dfa16c953`  |
| 2498   | Layout 3 | `7e3dfa16c953`  |
| 2492   | Layout 3 | `7e3dfa16c953`  |
| 2487   | Layout 3 | `7e3dfa16c953`  |
| 2480   | Layout 3 | `7e3dfa16c953`  |
| 2474   | Layout 3 | `7e3dfa16c953`  |
| 2468   | Layout 3 | `7e3dfa16c953`  |
| 2460   | Layout 3 | `7e3dfa16c953`  |
| 2453   | Layout 3 | `7e3dfa16c953`  |
| 2444   | Layout 3 | `7e3dfa16c953`  |
| 2438   | Layout 3 | `7e3dfa16c953`  |
| 2434   | Layout 3 | `7e3dfa16c953`  |
| 2429   | Layout 3 | `7e3dfa16c953`  |
| 2421   | Layout 3 | `7e3dfa16c953`  |
| 2414   | Layout 3 | `7e3dfa16c953`  |
| 2407   | Layout 3 | `7e3dfa16c953`  |
| 2401   | Layout 3 | `7e3dfa16c953`  |
| 2397   | Layout 3 | `7e3dfa16c953`  |
| 2393   | Layout 3 | `7e3dfa16c953`  |
| 2384   | Layout 3 | `7e3dfa16c953`  |
| 2378   | Layout 3 | `7e3dfa16c953`  |
| 2372   | Layout 3 | `7e3dfa16c953`  |
| 2358   | Layout 3 | `7e3dfa16c953`  |
| 2352   | Layout 3 | `7e3dfa16c953`  |
| 2347   | Layout 3 | `7e3dfa16c953`  |
| 2343   | Layout 3 | `7e3dfa16c953`  |
| 2335   | Layout 3 | `7e3dfa16c953`  |
| 2327   | Layout 3 | `7e3dfa16c953`  |
| 2324   | Layout 3 | `7e3dfa16c953`  |
| 2319   | Layout 3 | `7e3dfa16c953`  |
| 2313   | Layout 3 | `7e3dfa16c953`  |
| 2308   | Layout 3 | `7e3dfa16c953`  |
| 2302   | Layout 3 | `7e3dfa16c953`  |
| 2295   | Layout 3 | `7e3dfa16c953`  |
| 2290   | Layout 3 | `7e3dfa16c953`  |
| 2284   | Layout 3 | `7e3dfa16c953`  |
| 2276   | Layout 3 | `7e3dfa16c953`  |
| 2269   | Layout 3 | `7e3dfa16c953`  |
| 2259   | Layout 3 | `7e3dfa16c953`  |
| 2250   | Layout 3 | `7e3dfa16c953`  |
| 2243   | Layout 3 | `7e3dfa16c953`  |
| 2235   | Layout 3 | `7e3dfa16c953`  |
| 2229   | Layout 3 | `7e3dfa16c953`  |
| 2224   | Layout 3 | `7e3dfa16c953`  |
| 2218   | Layout 3 | `7e3dfa16c953`  |
| 2215   | Layout 3 | `7e3dfa16c953`  |
| 2207   | Layout 3 | `7e3dfa16c953`  |
| 2203   | Layout 3 | `7e3dfa16c953`  |
| 2196   | Layout 3 | `7e3dfa16c953`  |
| 2192   | Layout 3 | `7e3dfa16c953`  |
| 2189   | Layout 3 | `7e3dfa16c953`  |
| 2183   | Layout 3 | `7e3dfa16c953`  |
| 2179   | Layout 3 | `7e3dfa16c953`  |
| 2171   | Layout 3 | `7e3dfa16c953`  |
| 2163   | Layout 3 | `7e3dfa16c953`  |
| 2156   | Layout 3 | `7e3dfa16c953`  |
| 2151   | Layout 3 | `7e3dfa16c953`  |
| 2147   | Layout 3 | `7e3dfa16c953`  |
| 2142   | Layout 3 | `7e3dfa16c953`  |
| 2138   | Layout 3 | `7e3dfa16c953`  |
| 2134   | Layout 3 | `7e3dfa16c953`  |
| 2130   | Layout 3 | `7e3dfa16c953`  |
| 2122   | Layout 3 | `7e3dfa16c953`  |
| 2107   | Layout 3 | `7e3dfa16c953`  |
| 2098   | Layout 3 | `7e3dfa16c953`  |
| 2089   | Layout 3 | `7e3dfa16c953`  |
| 2081   | Layout 3 | `7e3dfa16c953`  |
| 2073   | Layout 3 | `7e3dfa16c953`  |
| 2067   | Layout 3 | `7e3dfa16c953`  |
| 2063   | Layout 3 | `7e3dfa16c953`  |
| 2059   | Layout 3 | `7e3dfa16c953`  |
| 2052   | Layout 3 | `7e3dfa16c953`  |
| 2044   | Layout 3 | `7e3dfa16c953`  |
| 2039   | Layout 3 | `7e3dfa16c953`  |
| 2032   | Layout 3 | `7e3dfa16c953`  |
| 2025   | Layout 3 | `7e3dfa16c953`  |
| 2011   | Layout 3 | `7e3dfa16c953`  |
| 2005   | Layout 3 | `7e3dfa16c953`  |
| 2000   | Layout 3 | `7e3dfa16c953`  |
| 1996   | Layout 3 | `7e3dfa16c953`  |
| 1991   | Layout 3 | `7e3dfa16c953`  |
| 1985   | Layout 3 | `7e3dfa16c953`  |
| 1980   | Layout 3 | `7e3dfa16c953`  |
| 1969   | Layout 3 | `7e3dfa16c953`  |
| 1964   | Layout 3 | `7e3dfa16c953`  |
| 1958   | Layout 3 | `7e3dfa16c953`  |
| 1950   | Layout 3 | `7e3dfa16c953`  |
| 1945   | Layout 3 | `7e3dfa16c953`  |
| 1937   | Layout 3 | `7e3dfa16c953`  |
| 1933   | Layout 3 | `7e3dfa16c953`  |
| 1927   | Layout 3 | `7e3dfa16c953`  |
| 1921   | Layout 3 | `7e3dfa16c953`  |
| 1914   | Layout 3 | `7e3dfa16c953`  |
| 1908   | Layout 3 | `7e3dfa16c953`  |
| 1897   | Layout 3 | `7e3dfa16c953`  |
| 1892   | Layout 3 | `7e3dfa16c953`  |
| 1886   | Layout 3 | `7e3dfa16c953`  |
| 1881   | Layout 3 | `7e3dfa16c953`  |
| 1871   | Layout 3 | `7e3dfa16c953`  |
| 1866   | Layout 3 | `7e3dfa16c953`  |
| 1862   | Layout 3 | `7e3dfa16c953`  |
| 1854   | Layout 3 | `7e3dfa16c953`  |
| 1846   | Layout 3 | `7e3dfa16c953`  |
| 1838   | Layout 3 | `7e3dfa16c953`  |
| 1832   | Layout 3 | `7e3dfa16c953`  |
| 1826   | Layout 3 | `7e3dfa16c953`  |
| 1822   | Layout 3 | `7e3dfa16c953`  |
| 1818   | Layout 3 | `7e3dfa16c953`  |
| 1804   | Layout 3 | `7e3dfa16c953`  |
| 1794   | Layout 3 | `7e3dfa16c953`  |
| 1790   | Layout 3 | `7e3dfa16c953`  |
| 1784   | Layout 3 | `7e3dfa16c953`  |
| 1774   | Layout 3 | `7e3dfa16c953`  |
| 1771   | Layout 3 | `7e3dfa16c953`  |
| 1762   | Layout 3 | `7e3dfa16c953`  |
| 1759   | Layout 3 | `7e3dfa16c953`  |
| 1754   | Layout 3 | `7e3dfa16c953`  |
| 1749   | Layout 3 | `7e3dfa16c953`  |
| 1743   | Layout 3 | `7e3dfa16c953`  |
| 1737   | Layout 3 | `7e3dfa16c953`  |
| 1731   | Layout 3 | `7e3dfa16c953`  |
| 1725   | Layout 3 | `7e3dfa16c953`  |
| 1717   | Layout 3 | `7e3dfa16c953`  |
| 1710   | Layout 3 | `7e3dfa16c953`  |
| 1704   | Layout 3 | `7e3dfa16c953`  |
| 1698   | Layout 3 | `7e3dfa16c953`  |
| 1690   | Layout 3 | `7e3dfa16c953`  |
| 1685   | Layout 3 | `7e3dfa16c953`  |
| 1680   | Layout 3 | `7e3dfa16c953`  |
| 1674   | Layout 3 | `7e3dfa16c953`  |
| 1668   | Layout 3 | `7e3dfa16c953`  |
| 1659   | Layout 3 | `7e3dfa16c953`  |
| 1649   | Layout 3 | `7e3dfa16c953`  |
| 1642   | Layout 3 | `7e3dfa16c953`  |
| 1636   | Layout 3 | `7e3dfa16c953`  |
| 1628   | Layout 3 | `7e3dfa16c953`  |
| 1622   | Layout 3 | `7e3dfa16c953`  |
| 1614   | Layout 3 | `7e3dfa16c953`  |
| 1608   | Layout 3 | `7e3dfa16c953`  |
| 1602   | Layout 3 | `7e3dfa16c953`  |
| 1598   | Layout 3 | `7e3dfa16c953`  |
| 1594   | Layout 3 | `7e3dfa16c953`  |
| 1590   | Layout 3 | `7e3dfa16c953`  |
| 1587   | Layout 3 | `7e3dfa16c953`  |
| 1584   | Layout 3 | `7e3dfa16c953`  |
| 1579   | Layout 3 | `7e3dfa16c953`  |
| 1572   | Layout 3 | `7e3dfa16c953`  |
| 1565   | Layout 3 | `7e3dfa16c953`  |
| 1559   | Layout 3 | `7e3dfa16c953`  |
| 1554   | Layout 3 | `7e3dfa16c953`  |
| 1547   | Layout 3 | `7e3dfa16c953`  |
| 1537   | Layout 3 | `7e3dfa16c953`  |
| 1529   | Layout 3 | `7e3dfa16c953`  |
| 1524   | Layout 3 | `7e3dfa16c953`  |
| 1519   | Layout 3 | `7e3dfa16c953`  |
| 1509   | Layout 3 | `7e3dfa16c953`  |
| 1506   | Layout 3 | `7e3dfa16c953`  |
| 1504   | Layout 3 | `7e3dfa16c953`  |
| 1500   | Layout 3 | `7e3dfa16c953`  |
| 1493   | Layout 3 | `7e3dfa16c953`  |
| 1489   | Layout 3 | `7e3dfa16c953`  |
| 1485   | Layout 3 | `7e3dfa16c953`  |
| 1481   | Layout 3 | `7e3dfa16c953`  |
| 1474   | Layout 3 | `7e3dfa16c953`  |
| 1466   | Layout 3 | `7e3dfa16c953`  |
| 1462   | Layout 3 | `7e3dfa16c953`  |
| 1459   | Layout 3 | `7e3dfa16c953`  |
| 1453   | Layout 3 | `7e3dfa16c953`  |
| 1450   | Layout 3 | `7e3dfa16c953`  |
| 1445   | Layout 3 | `7e3dfa16c953`  |
| 1439   | Layout 3 | `7e3dfa16c953`  |
| 1433   | Layout 3 | `7e3dfa16c953`  |
| 1430   | Layout 3 | `7e3dfa16c953`  |
| 1426   | Layout 3 | `7e3dfa16c953`  |
| 1421   | Layout 3 | `7e3dfa16c953`  |
| 1417   | Layout 3 | `7e3dfa16c953`  |
| 1416   | Layout 3 | `7e3dfa16c953`  |
| 1409   | Layout 3 | `7e3dfa16c953`  |
| 1405   | Layout 3 | `7e3dfa16c953`  |
| 1401   | Layout 3 | `7e3dfa16c953`  |
| 1396   | Layout 3 | `7e3dfa16c953`  |
| 1391   | Layout 3 | `7e3dfa16c953`  |
| 1390   | Layout 3 | `7e3dfa16c953`  |
| 1386   | Layout 3 | `7e3dfa16c953`  |
| 1381   | Layout 3 | `7e3dfa16c953`  |
| 1379   | Layout 3 | `7e3dfa16c953`  |
| 1372   | Layout 3 | `7e3dfa16c953`  |
| 1366   | Layout 3 | `7e3dfa16c953`  |
| 1364   | Layout 3 | `7e3dfa16c953`  |
| 1363   | Layout 3 | `7e3dfa16c953`  |
| 1360   | Layout 3 | `7e3dfa16c953`  |
| 1358   | Layout 3 | `7e3dfa16c953`  |
| 1355   | Layout 3 | `7e3dfa16c953`  |
| 1351   | Layout 3 | `7e3dfa16c953`  |
| 1348   | Layout 3 | `7e3dfa16c953`  |
| 1346   | Layout 3 | `7e3dfa16c953`  |
| 1341   | Layout 2 | `7e3dfa16c953`  |
| 1340   | Layout 2 | `7e3dfa16c953`  |
| 1338   | Layout 2 | `7e3dfa16c953`  |
| 1335   | Layout 2 | `7e3dfa16c953`  |
| 1333   | Layout 2 | `7e3dfa16c953`  |
| 1329   | Layout 2 | `7e3dfa16c953`  |
| 1327   | Layout 2 | `7e3dfa16c953`  |
| 1324   | Layout 2 | `7e3dfa16c953`  |
| 1321   | Layout 2 | `7e3dfa16c953`  |
| 1319   | Layout 2 | `7e3dfa16c953`  |
| 1318   | Layout 2 | `7e3dfa16c953`  |
| 1316   | Layout 2 | `7e3dfa16c953`  |
| 1313   | Layout 2 | `7e3dfa16c953`  |
| 1311   | Layout 2 | `7e3dfa16c953`  |
| 1309   | Layout 2 | `7e3dfa16c953`  |
| 1304   | Layout 2 | `7e3dfa16c953`  |
| 1292   | Layout 2 | `7e3dfa16c953`  |
| 1286   | Layout 2 | `7e3dfa16c953`  |
| 1280   | No file  | `7e3dfa16c953`  |
| 1276   | No file  | `7e3dfa16c953`  |
| 1267   | No file  | `7e3dfa16c953`  |
| 1261   | No file  | `7e3dfa16c953`  |
| 1256   | No file  | `7e3dfa16c953`  |
| 1250   | No file  | `7e3dfa16c953`  |
| 1246   | No file  | `7e3dfa16c953`  |
| 1239   | No file  | `7e3dfa16c953`  |
| 1230   | No file  | `7e3dfa16c953`  |
| 1226   | Layout 1 | `7e3dfa16c953`  |
| 1220   | No file  | `7e3dfa16c953`  |
| 1217   | No file  | `7e3dfa16c953`  |
| 1211   | No file  | `7e3dfa16c953`  |
| 1210   | No file  | `7e3dfa16c953`  |
| 1208   | No file  | `7e3dfa16c953`  |
| 1203   | No file  | `7e3dfa16c953`  |
| 1197   | No file  | `7e3dfa16c953`  |
| 1194   | No file  | `7e3dfa16c953`  |
| 1192   | No file  | `7e3dfa16c953`  |
| 1187   | No file  | `7e3dfa16c953`  |
| 1183   | No file  | `7e3dfa16c953`  |
| 1177   | No file  | `7e3dfa16c953`  |
| 1173   | No file  | `7e3dfa16c953`  |
| 1167   | No file  | `7e3dfa16c953`  |
| 1164   | No file  | `7e3dfa16c953`  |
| 1156   | No file  | `7e3dfa16c953`  |
| 1149   | No file  | `7e3dfa16c953`  |
| 1144   | No file  | `7e3dfa16c953`  |
| 1137   | No file  | `7e3dfa16c953`  |
| 1132   | No file  | `7e3dfa16c953`  |
| 1127   | No file  | `7e3dfa16c953`  |
| 1122   | No file  | `7e3dfa16c953`  |
| 1118   | No file  | `7e3dfa16c953`  |
| 1114   | No file  | `7e3dfa16c953`  |
| 1109   | No file  | `7e3dfa16c953`  |
| 1102   | No file  | `7e3dfa16c953`  |
| 1096   | No file  | `7e3dfa16c953`  |
| 1088   | No file  | `7e3dfa16c953`  |
| 1081   | No file  | `7e3dfa16c953`  |
| 1076   | No file  | `7e3dfa16c953`  |
| 1069   | No file  | `7e3dfa16c953`  |
| 1064   | No file  | `7e3dfa16c953`  |
| 1058   | No file  | `7e3dfa16c953`  |
| 1051   | No file  | `7e3dfa16c953`  |
| 1044   | No file  | `7e3dfa16c953`  |
| 1036   | No file  | `7e3dfa16c953`  |
| 1026   | No file  | `7e3dfa16c953`  |
| 1016   | No file  | `7e3dfa16c953`  |
| 1009   | No file  | `7e3dfa16c953`  |
| 1005   | No file  | `7e3dfa16c953`  |
| 1000   | No file  | `7e3dfa16c953`  |
| 998    | No file  | `7e3dfa16c953`  |
| 990    | No file  | `7e3dfa16c953`  |
| 979    | No file  | `7e3dfa16c953`  |
| 972    | No file  | `7e3dfa16c953`  |
| 963    | No file  | `7e3dfa16c953`  |
| 955    | No file  | `7e3dfa16c953`  |
| 946    | No file  | `7e3dfa16c953`  |
| 938    | No file  | `7e3dfa16c953`  |
| 927    | No file  | `7e3dfa16c953`  |
| 911    | No file  | `7e3dfa16c953`  |
| 904    | No file  | `7e3dfa16c953`  |
| 899    | No file  | `7e3dfa16c953`  |
| 894    | No file  | `7e3dfa16c953`  |
| 885    | No file  | `7e3dfa16c953`  |
| 879    | No file  | `7e3dfa16c953`  |
| 872    | No file  | `7e3dfa16c953`  |
| 864    | No file  | `7e3dfa16c953`  |
| 855    | No file  | `7e3dfa16c953`  |
| 853    | No file  | `7e3dfa16c953`  |
| 845    | No file  | `7e3dfa16c953`  |
| 837    | No file  | `7e3dfa16c953`  |
| 829    | No file  | `7e3dfa16c953`  |
| 822    | No file  | `7e3dfa16c953`  |
| 814    | No file  | `7e3dfa16c953`  |
| 805    | No file  | `7e3dfa16c953`  |
| 794    | No file  | `7e3dfa16c953`  |
| 787    | No file  | `7e3dfa16c953`  |
| 780    | No file  | `7e3dfa16c953`  |
| 771    | No file  | `7e3dfa16c953`  |
| 760    | No file  | `7e3dfa16c953`  |
| 748    | No file  | `7e3dfa16c953`  |
| 741    | No file  | `7e3dfa16c953`  |
| 736    | No file  | `7e3dfa16c953`  |
| 731    | No file  | `7e3dfa16c953`  |
| 723    | No file  | `7e3dfa16c953`  |
| 711    | No file  | `7e3dfa16c953`  |
| 707    | No file  | `7e3dfa16c953`  |
| 697    | No file  | `7e3dfa16c953`  |
| 689    | No file  | `7e3dfa16c953`  |
| 683    | No file  | `7e3dfa16c953`  |
| 678    | No file  | `7e3dfa16c953`  |
| 670    | No file  | `7e3dfa16c953`  |
| 661    | No file  | `7e3dfa16c953`  |
| 656    | No file  | `7e3dfa16c953`  |
| 652    | No file  | `7e3dfa16c953`  |
| 643    | No file  | `7e3dfa16c953`  |
| 637    | No file  | `7e3dfa16c953`  |
| 630    | No file  | `7e3dfa16c953`  |
| 627    | No file  | `7e3dfa16c953`  |
| 621    | No file  | `7e3dfa16c953`  |
| 617    | No file  | `7e3dfa16c953`  |
| 615    | No file  | `7e3dfa16c953`  |
| 606    | No file  | `7e3dfa16c953`  |
| 599    | No file  | `7e3dfa16c953`  |
| 592    | No file  | `7e3dfa16c953`  |
| 586    | No file  | `7e3dfa16c953`  |
| 577    | No file  | `7e3dfa16c953`  |
| 569    | No file  | `7e3dfa16c953`  |
| 561    | No file  | `7e3dfa16c953`  |
| 554    | No file  | `7e3dfa16c953`  |
| 542    | No file  | `7e3dfa16c953`  |
| 532    | No file  | `7e3dfa16c953`  |
| 531    | No file  | `7e3dfa16c953`  |
| 526    | No file  | `7e3dfa16c953`  |
| 521    | No file  | `7e3dfa16c953`  |
| 517    | No file  | `7e3dfa16c953`  |
| 510    | No file  | `7e3dfa16c953`  |
| 508    | No file  | `7e3dfa16c953`  |
| 504    | No file  | `7e3dfa16c953`  |
| 497    | No file  | `7e3dfa16c953`  |
| 491    | No file  | `7e3dfa16c953`  |
| 485    | No file  | `7e3dfa16c953`  |
| 478    | No file  | `7e3dfa16c953`  |
| 472    | No file  | `7e3dfa16c953`  |
| 466    | No file  | `7e3dfa16c953`  |
| 457    | No file  | `7e3dfa16c953`  |
| 452    | No file  | `7e3dfa16c953`  |
| 449    | No file  | `7e3dfa16c953`  |
| 435    | No file  | `7e3dfa16c953`  |

<!-- versions:end -->

## Companion Files

| File                     | Required | Role                                                  |
| ------------------------ | -------- | ----------------------------------------------------- |
| `mentalthemeoffset.dbss` | Required | Provides theme ID, payload offset, and payload size   |
| `mentalcard.dbss`        | Optional | Confirms entry ID -> theme ID membership              |
| `languagedata_en.loc`    | Optional | Provides localized English names for themes, entries and bookshelf items |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset  | Type          | Field   | Notes                                            |
| ------- | ------------- | ------- | ------------------------------------------------ |
| `+0x00` | u32           | count   | Number of records; matches `mentalthemeoffset`   |
| `+0x04` | Record[count] | data    | Record stream: 2-byte lead ID, then the payloads; see Record |

Each payload is preceded by a 2-byte `theme_id` lead in the main stream. The offset file points two bytes later, to a payload that begins with the same `theme_id` again.

`name_len` is an `i64` code-unit count, the same string prefix used by `mentalcard.dbss`. The field was earlier read as a u16 followed by six reserved zero bytes; bytes `+0x04..+0x09` are zero on all 931 records, so both reads give the same length. The `i64` reading matches the notes of [bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor), which call `theme_id` and `parent_id` `themeKey` and `parentTheme`.

### Record (variable: 2 bytes + payload)

| Offset  | Type          | Field   | Notes                                                    |
| ------- | ------------- | ------- | -------------------------------------------------------- |
| `+0x00` | u16           | lead_id | Equals the payload's `theme_id`                          |
| `+0x02` | Theme Payload | payload | `payload_size` bytes; the offset row points at this field |

### Theme Payload (variable: 41 bytes + name and lists)

The fields from `parent_id` to `entry_count` are the 23-byte theme stats; their offsets count from the end of `name_kr`.

| Offset           | Type             | Field                   | Notes                                                                                    |
| ---------------- | ---------------- | ----------------------- | ---------------------------------------------------------------------------------------- |
| `+0x00`          | u16              | theme_id                | Knowledge group/category ID; matches offset row                                          |
| `+0x02`          | str16            | name_kr                 | Inline Korean theme name; the i64 count is `name_len`, the number of UTF-16LE code units |
| `name_kr+0x00`   | u16              | parent_id               | Parent theme ID, or `0` for root themes                                                  |
| `name_kr+0x02`   | u16              | increase_wp             | First energy reward amount                                                               |
| `name_kr+0x04`   | u32              | need_count              | Entries needed for first reward                                                          |
| `name_kr+0x08`   | u16              | increase_wp_2           | Second energy reward amount                                                              |
| `name_kr+0x0A`   | u32              | need_count_2            | Entries needed for second reward                                                         |
| `name_kr+0x0E`   | u8               | is_copy_right_able      | `1`: the theme's knowledge can be compiled into a book and gets grades; see Field Names  |
| `name_kr+0x0F`   | u32              | bookshelf_item          | Item ID of the theme's bookshelf (LOC type 0), or `0`                                    |
| `name_kr+0x13`   | u32              | entry_count             | Number of direct `entries` that follow                                                   |
| `name_kr+0x17`   | u32[entry_count] | entries                 | Direct knowledge entry IDs; LOC `str_type=34`, `str_id1`                                 |
| `entries+0x00`   | u32              | child_count             | Number of direct child theme IDs                                                         |
| `entries+0x04`   | u16[child_count] | child_ids               | Child theme IDs in binary/UI order                                                       |
| `child_ids+0x00` | u32              | text_no                 | Row of the record's texts in the client's split translation file `Head_LanguageData_*.dbss` (LOC type 9), `0` = no row. Always `0` |

Earlier versions of this doc called `is_copy_right_able` `unknown_flag`, then `unknown_0e`, `bookshelf_item` `unknown_value`, then `unknown_0f`, and `text_no` `terminator`, then `unknown_after_child_ids`.

The entries are stored in the order the Knowledge window lists them. Checked in game (2026-09-28) on People of Olvia Academy (`145`): all 20 entries show in stored order, from Cedrio to Gray Biants, which is not card ID order (Merv `14703` second, Justin Bartali `14675` second to last).

### `mentalthemeoffset.dbss`

| Offset  | Type              | Field | Notes             |
| ------- | ----------------- | ----- | ----------------- |
| `+0x00` | u32               | count | Number of records |
| `+0x04` | Offset Row[count] | rows  | See Offset Row    |

### Offset Row (10 bytes)

| Offset  | Type | Field          | Notes                                                             |
| ------- | ---- | -------------- | ----------------------------------------------------------------- |
| `+0x00` | u16  | theme_id       | Knowledge group/category ID                                       |
| `+0x02` | u32  | payload_offset | Byte offset into `mentaltheme.dbss`; points to the duplicate ID    |
| `+0x06` | u32  | payload_size   | Size of the payload at `payload_offset`, excluding the 2-byte lead |

## Layout 2

No `lead_id` precedes a payload: the payloads tile the file from `4`, and `payload_offset`
points at the payload start. The Theme Payload and the offset file are those of Layout 3.

### File Layout

| Offset  | Type                 | Field   | Notes |
| ------- | -------------------- | ------- | ----- |
| `+0x00` | u32                  | count   | |
| `+0x04` | Theme Payload[count] | records | |

## Layout 1

A payload ends with `child_ids`, without `text_no`. The File Layout is the one of Layout 2.

### Theme Payload (variable: 37 bytes + name and lists)

| Offset           | Type             | Field              | Notes |
| ---------------- | ---------------- | ------------------ | ----- |
| `+0x00`          | u16              | theme_id           | |
| `+0x02`          | str16            | name_kr            | |
| `name_kr+0x00`   | u16              | parent_id          | |
| `name_kr+0x02`   | u16              | increase_wp        | |
| `name_kr+0x04`   | u32              | need_count         | |
| `name_kr+0x08`   | u16              | increase_wp_2      | |
| `name_kr+0x0A`   | u32              | need_count_2       | |
| `name_kr+0x0E`   | u8               | is_copy_right_able | |
| `name_kr+0x0F`   | u32              | bookshelf_item     | |
| `name_kr+0x13`   | u32              | entry_count        | |
| `name_kr+0x17`   | u32[entry_count] | entries            | |
| `entries+0x00`   | u32              | child_count        | |
| `entries+0x04`   | u16[child_count] | child_ids          | |

## Field Names

The 2016 client's debug symbols (`BlackDesert64.pdb`) list the members of `gc::MentalThemeStaticStatus` in this order: `_key`, `_name`, `_parentKey`, `short _increaseMaxWp`, `int _wpNeedCount`, `short _increaseMaxWp2`, `int _wpNeedCount2`, `bool _isCopyRight`, `gc::ItemEnchantKey _itemKey`, then the child theme list `_childs`, `_parent` and the card list `_childCards`. The struct has no member for `text_no`.

The `Theme_Table` sheet of the version 1784 server datasheets has the columns `Theme`, `Name`, `Parent`, `IncreaseWP`, `NeedCount`, `IncreaseWP2`, `NeedCount2`, `BookCase`, `isCopyRightAble` and `IsDevelopingContents`. I checked in the game code of client 1784 that it reads the file in the order below, and which member each column fills:

| Field                     | Sheet column      | Member (2016)     | Read from the file | Matches on client 1784 |
| ------------------------- | ----------------- | ----------------- | ------------------ | ---------------------- |
| `theme_id`                | `Theme`           | `_key`            | u16                | join key               |
| `name_kr`                 | `Name`            | `_name`           | str16              | 701 of 701             |
| `parent_id`               | `Parent`          | `_parentKey`      | u16                | 701 of 701             |
| `increase_wp`             | `IncreaseWP`      | `_increaseMaxWp`  | u16                | 700 of 701             |
| `need_count`              | `NeedCount`       | `_wpNeedCount`    | u32                | 700 of 701             |
| `increase_wp_2`           | `IncreaseWP2`     | `_increaseMaxWp2` | u16                | 700 of 701             |
| `need_count_2`            | `NeedCount2`      | `_wpNeedCount2`   | u32                | 701 of 701             |
| `is_copy_right_able`      | `isCopyRightAble` | `_isCopyRight`    | u8                 | 701 of 701             |
| `bookshelf_item`          | `BookCase`        | `_itemKey`        | u32                | 701 of 701             |
| `entries`                 |                   | `_childCards`     | u32 list           |                        |
| `child_ids`               |                   | `_childs`         | u16 list           |                        |
| `text_no`                 |                   |                   | u32                |                        |

`text_no` has no column: the build leaves it `0`, and the client looks the theme name up in row `text_no` when it is set.

The match counts compare the official client 1784 `mentaltheme.dbss` (701 themes, all in the sheet) with the sheet. The one miss is Upper Class of Heidel (`111`), where the sheet holds `201`, `1` and `202` against the client's `1`, `6` and `2`, a private server edit.

The `isCopyRightAble` column carries the comment "0: Book compilation is impossible (no rating) / 1: It is possible to compile books (levels are created)". The comment on `IsDevelopingContents` asks for `1` on knowledge that is in development and must not be public. The loader reads that column only to skip a row set to `1` unless a server option byte is set; no member and no file byte holds it.

## Bookshelf Item

`bookshelf_item` names an item whose LOC type 0 name is "Bookshelf with Knowledge on" plus the theme's subject: Refugee Camp (`10319`) holds `2532` "Bookshelf with Knowledge on Monsters of the Refugee Camp", Quarry (`10318`) holds `2531`, Beasts (Balenos) (`10101`) holds `2501` "Bookshelf with Knowledge on Beast Monsters (Balenos)". The item's description (LOC type 0 `str_id4=1`) reads "A bookshelf filled with knowledge on monsters in the Refugee Camp."

On client 3464, 33 themes carry a bookshelf item and the rest store `0`. The items are `2501` to `2533`, one per theme, in theme ID order: 4 themes under Ecology of Eastern Balenos (`10010`), 11 under Ecology of Serendia (`10020`), 17 under Ecology of Calpheon (`10030`) and Steppe (Kamasylvia) (`10601`) under Ecology of Kamasylvia (`10065`). All 33 have `is_copy_right_able = 1`. calpheonlabs reads the field the same way (`bookshelfItemId`).

## Confirmed Examples

Sample records confirmed from `mentaltheme.dbss`, `mentalthemeoffset.dbss`, `mentalcard.dbss`, and LOC lookups:

| Theme ID | LOC Name              | Parent  | Energy Reward 1 | Energy Reward 2  | Entry Count |
| -------- | --------------------- | ------- | --------------- | ---------------- | ----------- |
| `10001`  | Ecology               | `0`     | `-`             | `+0 at 10 entries` | `0`       |
| `10030`  | Ecology of Calpheon   | `10001` | `-`             | `+0 at 10 entries` | `0`       |
| `10319`  | Refugee Camp          | `10030` | `+1 at 5 entries` | `+2 at 13 entries` | `14`     |
| `10318`  | Quarry                | `10030` | `+1 at 6 entries` | `+2 at 15 entries` | `15`     |
| `15000`  | Fish Species          | `10001` | `+2 at 3 entries` | `+2 at 13 entries` | `3`      |

## Notes

- `mentaltheme.dbss` and `mentalthemeoffset.dbss` both start with the same count: `939` after the 2026-09-27 client update, `931` before it, `902` in the test fixture.
- `mentalthemeoffset.dbss` has no `PABR` magic and no trailer; it ends exactly at `4 + count * 10`.
- `parent_id` links form a tree: 11 roots (`parent_id = 0`, e.g. `1` People, `5001` Topography, `10001` Ecology, `10399` None), maximum depth 3, no cycles, and every parent exists. The 920 non-root themes each appear exactly once in their parent's `child_ids`.
- The direct `entries` of all themes together list each of the 12,502 cards once, and each listed card's u16 `theme_id` in `mentalcard.dbss` names the theme that lists it.
- All 931 themes have an LOC `str_type=9` name; LOC has 12 more type 9 IDs that match no theme.
- `mentalthemeoffset.dbss` uses 10-byte rows, unlike the 12-byte offset records used by `mentalcardoffset.dbss` and `knowledgelearningoffset.dbss`.
- `child_ids` are stored in binary/UI order.
- The Knowledge window (client Lua `panel_knowledge_main`) lists a root only when its `circularColorValue` table has a colour for the key: `1`, `5001`, `5020`, `10001`, `20001`, `25001`, `30001`, `31300` and `31310`. The other two roots, `10399` None and `10320` Bosses (Calpheon), have no colour and are not listed. Under a listed root the window adds every child theme, then the theme's cards.
- The window appends `getIncreaseWp() / getMaxIncreaseWp()` to a theme's name (`Lua_Knowledge_TalkingPowerUp`). Read as the two tiers, `increase_wp_2` is the theme's total energy, not an amount on top of `increase_wp`: Refugee Camp (`10319`, +1 at 5, +2 at 13) reads `x/2`.
- "People of the Black Desert" (`19`) and "First Mate" (`33`, child `295`) are children of Characters (`1`) here, but the Knowledge window does not show them (in-game check 2026-10-13), and `panel_knowledge_main` has no filter for them. No field in this file marks them. Theme `19` holds retired NPCs (Eden Marsella, Lavodhim), the crop cards (`7236` to `7255`, `7821` to `7827`), cards without an LOC name and card `19` "NPC Pathfind Preventive Knowledge"; `33` holds one card without an LOC name.
- The DBSS files should be treated as the source of truth for this format.

## Open Questions

### What `is_copy_right_able` Changes In Game

On client 3464 `is_copy_right_able` is `1` on 232 themes (94 of them under Trade), the 33 themes with a `bookshelf_item` among them. The sheet comment ties it to compiling knowledge into a book and to knowledge grades, and calpheonlabs reads it as the switch for the C/B/A/A+/S grades. The Knowledge window Lua (`panel_knowledge_main`, `panel_window_knowledge_renew`) has no theme getter for it: its only grade switch is the per-user display option `__eKnowledgeGrade`. The value also shows no link to the cards' `knowledge_level` in `mentalcard.dbss`. On client 3561 the flag is on 115 of the 116 Ecology (`10001`) themes with cards and on all 74 of Trade (`31310`), and on no theme under the other seven top themes of the Knowledge window. Which window shows the grades or the book compilation for these themes is not confirmed.
