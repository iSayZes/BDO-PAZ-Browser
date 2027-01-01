# `weatheractor.dbss` Format

## Purpose

Characters tied to the weather system: weather and time-of-day actors
(45381 Cloudy Day, 45378 Night, 27093 Typhoon, 27063 Sandstorm, 49641
Christmas Snow), Margoria storms, and monsters and bosses (24517 Small Altar
Imp, 27517 Kzarka, 23085 Vell). A row is the character key, a type byte, a
block of floats and small integers, and on three rows the skill the actor
casts.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records       | Row bytes |
| ------ | -------------- | ------------------------- | ----- | ------------- | --------- |
| 5      | 3561 and later | `weatheractor.dbss`       | 7,983 | 101 Row       | 79        |
| 5      | 3561 and later | `weatheractoroffset.dbss` | 1,216 | 101 Index Row | 12        |
| 4      | 1790 to 3537   | `weatheractor.dbss`       | 7,579 | 101 Row       | 75        |
| 4      | 1790 to 3537   | `weatheractoroffset.dbss` | 1,014 | 101 Index Row | 10        |
| 3      | 1529 to 1784   | `weatheractor.dbss`       | 4,960 | 84 Row        | 59        |
| 3      | 1529 to 1784   | `weatheractoroffset.dbss` | 844   | 84 Index Row  | 10        |
| 2      | 1346 to 1524   | `weatheractor.dbss`       | 4,456 | 84 Row        | 53        |
| 2      | 1346 to 1524   | `weatheractoroffset.dbss` | 844   | 84 Index Row  | 10        |
| 1      | 1261 to 1341   | `weatheractor.dbss`       | 616   | 12 Row        | 51        |
| 1      | 1261 to 1341   | `weatheractoroffset.dbss` | 124   | 12 Index Row  | 10        |

| Layout | File                      | Known            | Unknown         |
| ------ | ------------------------- | ---------------- | --------------- |
| 5      | `weatheractor.dbss`       | 6,771 B (84.8%)  | 1,212 B (15.2%) |
| 5      | `weatheractoroffset.dbss` | 1,216 B (100.0%) | 0 B (0.0%)      |
| 4      | `weatheractor.dbss`       | 6,367 B (84.0%)  | 1,212 B (16.0%) |
| 4      | `weatheractoroffset.dbss` | 1,014 B (100.0%) | 0 B (0.0%)      |
| 3      | `weatheractor.dbss`       | 4,960 B (100.0%) | 0 B (0.0%)      |
| 3      | `weatheractoroffset.dbss` | 844 B (100.0%)   | 0 B (0.0%)      |
| 2      | `weatheractor.dbss`       | 4,456 B (100.0%) | 0 B (0.0%)      |
| 2      | `weatheractoroffset.dbss` | 844 B (100.0%)   | 0 B (0.0%)      |
| 1      | `weatheractor.dbss`       | 616 B (100.0%)   | 0 B (0.0%)      |
| 1      | `weatheractoroffset.dbss` | 124 B (100.0%)   | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 5 | `6923b8df0ed2`  |
| 3561   | Layout 5 | `6923b8df0ed2`  |
| 3537   | Layout 4 | `6923b8df0ed2`  |
| 3483   | Layout 4 | `6923b8df0ed2`  |
| 3482   | Layout 4 | `6923b8df0ed2`  |
| 3474   | Layout 4 | `6923b8df0ed2`  |
| 3473   | Layout 4 | `6923b8df0ed2`  |
| 3464   | Layout 4 | `6923b8df0ed2`  |
| 3458   | Layout 4 | `6923b8df0ed2`  |
| 3454   | Layout 4 | `6923b8df0ed2`  |
| 3444   | Layout 4 | `6923b8df0ed2`  |
| 3435   | Layout 4 | `6923b8df0ed2`  |
| 3426   | Layout 4 | `6923b8df0ed2`  |
| 3418   | Layout 4 | `6923b8df0ed2`  |
| 3412   | Layout 4 | `6923b8df0ed2`  |
| 3402   | Layout 4 | `6923b8df0ed2`  |
| 3396   | Layout 4 | `6923b8df0ed2`  |
| 3387   | Layout 4 | `6923b8df0ed2`  |
| 3381   | Layout 4 | `6923b8df0ed2`  |
| 3373   | Layout 4 | `6923b8df0ed2`  |
| 3364   | Layout 4 | `6923b8df0ed2`  |
| 3356   | Layout 4 | `6923b8df0ed2`  |
| 3349   | Layout 4 | `6923b8df0ed2`  |
| 3342   | Layout 4 | `6923b8df0ed2`  |
| 3335   | Layout 4 | `6923b8df0ed2`  |
| 3326   | Layout 4 | `6923b8df0ed2`  |
| 3321   | Layout 4 | `6923b8df0ed2`  |
| 3314   | Layout 4 | `6923b8df0ed2`  |
| 3303   | Layout 4 | `6923b8df0ed2`  |
| 3302   | Layout 4 | `6923b8df0ed2`  |
| 3293   | Layout 4 | `6923b8df0ed2`  |
| 3283   | Layout 4 | `6923b8df0ed2`  |
| 3275   | Layout 4 | `6923b8df0ed2`  |
| 3267   | Layout 4 | `6923b8df0ed2`  |
| 3258   | Layout 4 | `6923b8df0ed2`  |
| 3251   | Layout 4 | `6923b8df0ed2`  |
| 3242   | Layout 4 | `6923b8df0ed2`  |
| 3235   | Layout 4 | `6923b8df0ed2`  |
| 3229   | Layout 4 | `6923b8df0ed2`  |
| 3212   | Layout 4 | `6923b8df0ed2`  |
| 3203   | Layout 4 | `6923b8df0ed2`  |
| 3193   | Layout 4 | `6923b8df0ed2`  |
| 3186   | Layout 4 | `6923b8df0ed2`  |
| 3177   | Layout 4 | `6923b8df0ed2`  |
| 3169   | Layout 4 | `6923b8df0ed2`  |
| 3158   | Layout 4 | `6923b8df0ed2`  |
| 3151   | Layout 4 | `6923b8df0ed2`  |
| 3144   | Layout 4 | `6923b8df0ed2`  |
| 3133   | Layout 4 | `6923b8df0ed2`  |
| 3125   | Layout 4 | `6923b8df0ed2`  |
| 3118   | Layout 4 | `6923b8df0ed2`  |
| 3111   | Layout 4 | `6923b8df0ed2`  |
| 3103   | Layout 4 | `6923b8df0ed2`  |
| 3095   | Layout 4 | `6923b8df0ed2`  |
| 3086   | Layout 4 | `6923b8df0ed2`  |
| 3072   | Layout 4 | `6923b8df0ed2`  |
| 3062   | Layout 4 | `6923b8df0ed2`  |
| 3052   | Layout 4 | `6923b8df0ed2`  |
| 3045   | Layout 4 | `6923b8df0ed2`  |
| 3037   | Layout 4 | `6923b8df0ed2`  |
| 3030   | Layout 4 | `6923b8df0ed2`  |
| 3021   | Layout 4 | `6923b8df0ed2`  |
| 3012   | Layout 4 | `6923b8df0ed2`  |
| 3002   | Layout 4 | `6923b8df0ed2`  |
| 2995   | Layout 4 | `6923b8df0ed2`  |
| 2987   | Layout 4 | `6923b8df0ed2`  |
| 2978   | Layout 4 | `6923b8df0ed2`  |
| 2970   | Layout 4 | `6923b8df0ed2`  |
| 2959   | Layout 4 | `6923b8df0ed2`  |
| 2951   | Layout 4 | `6923b8df0ed2`  |
| 2942   | Layout 4 | `6923b8df0ed2`  |
| 2935   | Layout 4 | `6923b8df0ed2`  |
| 2932   | Layout 4 | `6923b8df0ed2`  |
| 2923   | Layout 4 | `6923b8df0ed2`  |
| 2919   | Layout 4 | `6923b8df0ed2`  |
| 2907   | Layout 4 | `6923b8df0ed2`  |
| 2900   | Layout 4 | `6923b8df0ed2`  |
| 2891   | Layout 4 | `6923b8df0ed2`  |
| 2882   | Layout 4 | `6923b8df0ed2`  |
| 2872   | Layout 4 | `6923b8df0ed2`  |
| 2863   | Layout 4 | `6923b8df0ed2`  |
| 2855   | Layout 4 | `6923b8df0ed2`  |
| 2849   | Layout 4 | `6923b8df0ed2`  |
| 2844   | Layout 4 | `6923b8df0ed2`  |
| 2834   | Layout 4 | `6923b8df0ed2`  |
| 2825   | Layout 4 | `6923b8df0ed2`  |
| 2819   | Layout 4 | `6923b8df0ed2`  |
| 2811   | Layout 4 | `6923b8df0ed2`  |
| 2803   | Layout 4 | `6923b8df0ed2`  |
| 2794   | Layout 4 | `6923b8df0ed2`  |
| 2783   | Layout 4 | `6923b8df0ed2`  |
| 2774   | Layout 4 | `6923b8df0ed2`  |
| 2765   | Layout 4 | `6923b8df0ed2`  |
| 2756   | Layout 4 | `6923b8df0ed2`  |
| 2750   | Layout 4 | `6923b8df0ed2`  |
| 2743   | Layout 4 | `6923b8df0ed2`  |
| 2736   | Layout 4 | `6923b8df0ed2`  |
| 2726   | Layout 4 | `6923b8df0ed2`  |
| 2717   | Layout 4 | `6923b8df0ed2`  |
| 2709   | Layout 4 | `6923b8df0ed2`  |
| 2703   | Layout 4 | `6923b8df0ed2`  |
| 2695   | Layout 4 | `6923b8df0ed2`  |
| 2684   | Layout 4 | `6923b8df0ed2`  |
| 2672   | Layout 4 | `6923b8df0ed2`  |
| 2665   | Layout 4 | `6923b8df0ed2`  |
| 2657   | Layout 4 | `6923b8df0ed2`  |
| 2649   | Layout 4 | `6923b8df0ed2`  |
| 2644   | Layout 4 | `6923b8df0ed2`  |
| 2637   | Layout 4 | `6923b8df0ed2`  |
| 2629   | Layout 4 | `6923b8df0ed2`  |
| 2619   | Layout 4 | `6923b8df0ed2`  |
| 2612   | Layout 4 | `6923b8df0ed2`  |
| 2606   | Layout 4 | `6923b8df0ed2`  |
| 2602   | Layout 4 | `6923b8df0ed2`  |
| 2601   | Layout 4 | `6923b8df0ed2`  |
| 2592   | Layout 4 | `6923b8df0ed2`  |
| 2583   | Layout 4 | `6923b8df0ed2`  |
| 2575   | Layout 4 | `6923b8df0ed2`  |
| 2567   | Layout 4 | `6923b8df0ed2`  |
| 2560   | Layout 4 | `6923b8df0ed2`  |
| 2553   | Layout 4 | `6923b8df0ed2`  |
| 2545   | Layout 4 | `6923b8df0ed2`  |
| 2538   | Layout 4 | `6923b8df0ed2`  |
| 2529   | Layout 4 | `6923b8df0ed2`  |
| 2519   | Layout 4 | `6923b8df0ed2`  |
| 2513   | Layout 4 | `6923b8df0ed2`  |
| 2510   | Layout 4 | `6923b8df0ed2`  |
| 2507   | Layout 4 | `6923b8df0ed2`  |
| 2503   | Layout 4 | `6923b8df0ed2`  |
| 2498   | Layout 4 | `6923b8df0ed2`  |
| 2492   | Layout 4 | `6923b8df0ed2`  |
| 2487   | Layout 4 | `6923b8df0ed2`  |
| 2480   | Layout 4 | `6923b8df0ed2`  |
| 2474   | Layout 4 | `6923b8df0ed2`  |
| 2468   | Layout 4 | `6923b8df0ed2`  |
| 2460   | Layout 4 | `6923b8df0ed2`  |
| 2453   | Layout 4 | `6923b8df0ed2`  |
| 2444   | Layout 4 | `6923b8df0ed2`  |
| 2438   | Layout 4 | `6923b8df0ed2`  |
| 2434   | Layout 4 | `6923b8df0ed2`  |
| 2429   | Layout 4 | `6923b8df0ed2`  |
| 2421   | Layout 4 | `6923b8df0ed2`  |
| 2414   | Layout 4 | `6923b8df0ed2`  |
| 2407   | Layout 4 | `6923b8df0ed2`  |
| 2401   | Layout 4 | `6923b8df0ed2`  |
| 2397   | Layout 4 | `6923b8df0ed2`  |
| 2393   | Layout 4 | `6923b8df0ed2`  |
| 2384   | Layout 4 | `6923b8df0ed2`  |
| 2378   | Layout 4 | `6923b8df0ed2`  |
| 2372   | Layout 4 | `6923b8df0ed2`  |
| 2358   | Layout 4 | `6923b8df0ed2`  |
| 2352   | Layout 4 | `6923b8df0ed2`  |
| 2347   | Layout 4 | `6923b8df0ed2`  |
| 2343   | Layout 4 | `6923b8df0ed2`  |
| 2335   | Layout 4 | `6923b8df0ed2`  |
| 2327   | Layout 4 | `6923b8df0ed2`  |
| 2324   | Layout 4 | `6923b8df0ed2`  |
| 2319   | Layout 4 | `6923b8df0ed2`  |
| 2313   | Layout 4 | `6923b8df0ed2`  |
| 2308   | Layout 4 | `6923b8df0ed2`  |
| 2302   | Layout 4 | `6923b8df0ed2`  |
| 2295   | Layout 4 | `6923b8df0ed2`  |
| 2290   | Layout 4 | `6923b8df0ed2`  |
| 2284   | Layout 4 | `6923b8df0ed2`  |
| 2276   | Layout 4 | `6923b8df0ed2`  |
| 2269   | Layout 4 | `6923b8df0ed2`  |
| 2259   | Layout 4 | `6923b8df0ed2`  |
| 2250   | Layout 4 | `6923b8df0ed2`  |
| 2243   | Layout 4 | `6923b8df0ed2`  |
| 2235   | Layout 4 | `6923b8df0ed2`  |
| 2229   | Layout 4 | `6923b8df0ed2`  |
| 2224   | Layout 4 | `6923b8df0ed2`  |
| 2218   | Layout 4 | `6923b8df0ed2`  |
| 2215   | Layout 4 | `6923b8df0ed2`  |
| 2207   | Layout 4 | `6923b8df0ed2`  |
| 2203   | Layout 4 | `6923b8df0ed2`  |
| 2196   | Layout 4 | `6923b8df0ed2`  |
| 2192   | Layout 4 | `6923b8df0ed2`  |
| 2189   | Layout 4 | `6923b8df0ed2`  |
| 2183   | Layout 4 | `6923b8df0ed2`  |
| 2179   | Layout 4 | `6923b8df0ed2`  |
| 2171   | Layout 4 | `6923b8df0ed2`  |
| 2163   | Layout 4 | `6923b8df0ed2`  |
| 2156   | Layout 4 | `6923b8df0ed2`  |
| 2151   | Layout 4 | `6923b8df0ed2`  |
| 2147   | Layout 4 | `6923b8df0ed2`  |
| 2142   | Layout 4 | `6923b8df0ed2`  |
| 2138   | Layout 4 | `6923b8df0ed2`  |
| 2134   | Layout 4 | `6923b8df0ed2`  |
| 2130   | Layout 4 | `6923b8df0ed2`  |
| 2122   | Layout 4 | `6923b8df0ed2`  |
| 2107   | Layout 4 | `6923b8df0ed2`  |
| 2098   | Layout 4 | `6923b8df0ed2`  |
| 2089   | Layout 4 | `6923b8df0ed2`  |
| 2081   | Layout 4 | `6923b8df0ed2`  |
| 2073   | Layout 4 | `6923b8df0ed2`  |
| 2067   | Layout 4 | `6923b8df0ed2`  |
| 2063   | Layout 4 | `6923b8df0ed2`  |
| 2059   | Layout 4 | `6923b8df0ed2`  |
| 2052   | Layout 4 | `6923b8df0ed2`  |
| 2044   | Layout 4 | `6923b8df0ed2`  |
| 2039   | Layout 4 | `6923b8df0ed2`  |
| 2032   | Layout 4 | `6923b8df0ed2`  |
| 2025   | Layout 4 | `6923b8df0ed2`  |
| 2011   | Layout 4 | `6923b8df0ed2`  |
| 2005   | Layout 4 | `6923b8df0ed2`  |
| 2000   | Layout 4 | `6923b8df0ed2`  |
| 1996   | Layout 4 | `6923b8df0ed2`  |
| 1991   | Layout 4 | `6923b8df0ed2`  |
| 1985   | Layout 4 | `6923b8df0ed2`  |
| 1980   | Layout 4 | `6923b8df0ed2`  |
| 1969   | Layout 4 | `6923b8df0ed2`  |
| 1964   | Layout 4 | `6923b8df0ed2`  |
| 1958   | Layout 4 | `6923b8df0ed2`  |
| 1950   | Layout 4 | `6923b8df0ed2`  |
| 1945   | Layout 4 | `6923b8df0ed2`  |
| 1937   | Layout 4 | `6923b8df0ed2`  |
| 1933   | Layout 4 | `6923b8df0ed2`  |
| 1927   | Layout 4 | `6923b8df0ed2`  |
| 1921   | Layout 4 | `6923b8df0ed2`  |
| 1914   | Layout 4 | `6923b8df0ed2`  |
| 1908   | Layout 4 | `6923b8df0ed2`  |
| 1897   | Layout 4 | `6923b8df0ed2`  |
| 1892   | Layout 4 | `6923b8df0ed2`  |
| 1886   | Layout 4 | `6923b8df0ed2`  |
| 1881   | Layout 4 | `6923b8df0ed2`  |
| 1871   | Layout 4 | `6923b8df0ed2`  |
| 1866   | Layout 4 | `6923b8df0ed2`  |
| 1862   | Layout 4 | `6923b8df0ed2`  |
| 1854   | Layout 4 | `6923b8df0ed2`  |
| 1846   | Layout 4 | `6923b8df0ed2`  |
| 1838   | Layout 4 | `6923b8df0ed2`  |
| 1832   | Layout 4 | `6923b8df0ed2`  |
| 1826   | Layout 4 | `6923b8df0ed2`  |
| 1822   | Layout 4 | `6923b8df0ed2`  |
| 1818   | Layout 4 | `6923b8df0ed2`  |
| 1804   | Layout 4 | `6923b8df0ed2`  |
| 1794   | Layout 4 | `6923b8df0ed2`  |
| 1790   | Layout 4 | `6923b8df0ed2`  |
| 1784   | Layout 3 | `6923b8df0ed2`  |
| 1774   | Layout 3 | `6923b8df0ed2`  |
| 1771   | Layout 3 | `6923b8df0ed2`  |
| 1762   | Layout 3 | `6923b8df0ed2`  |
| 1759   | Layout 3 | `6923b8df0ed2`  |
| 1754   | Layout 3 | `6923b8df0ed2`  |
| 1749   | Layout 3 | `6923b8df0ed2`  |
| 1743   | Layout 3 | `6923b8df0ed2`  |
| 1737   | Layout 3 | `6923b8df0ed2`  |
| 1731   | Layout 3 | `6923b8df0ed2`  |
| 1725   | Layout 3 | `6923b8df0ed2`  |
| 1717   | Layout 3 | `6923b8df0ed2`  |
| 1710   | Layout 3 | `6923b8df0ed2`  |
| 1704   | Layout 3 | `6923b8df0ed2`  |
| 1698   | Layout 3 | `6923b8df0ed2`  |
| 1690   | Layout 3 | `6923b8df0ed2`  |
| 1685   | Layout 3 | `6923b8df0ed2`  |
| 1680   | Layout 3 | `6923b8df0ed2`  |
| 1674   | Layout 3 | `6923b8df0ed2`  |
| 1668   | Layout 3 | `6923b8df0ed2`  |
| 1659   | Layout 3 | `6923b8df0ed2`  |
| 1649   | Layout 3 | `6923b8df0ed2`  |
| 1642   | Layout 3 | `6923b8df0ed2`  |
| 1636   | Layout 3 | `6923b8df0ed2`  |
| 1628   | Layout 3 | `6923b8df0ed2`  |
| 1622   | Layout 3 | `6923b8df0ed2`  |
| 1614   | Layout 3 | `6923b8df0ed2`  |
| 1608   | Layout 3 | `6923b8df0ed2`  |
| 1602   | Layout 3 | `6923b8df0ed2`  |
| 1598   | Layout 3 | `6923b8df0ed2`  |
| 1594   | Layout 3 | `6923b8df0ed2`  |
| 1590   | Layout 3 | `6923b8df0ed2`  |
| 1587   | Layout 3 | `6923b8df0ed2`  |
| 1584   | Layout 3 | `6923b8df0ed2`  |
| 1579   | Layout 3 | `6923b8df0ed2`  |
| 1572   | Layout 3 | `6923b8df0ed2`  |
| 1565   | Layout 3 | `6923b8df0ed2`  |
| 1559   | Layout 3 | `6923b8df0ed2`  |
| 1554   | Layout 3 | `6923b8df0ed2`  |
| 1547   | Layout 3 | `6923b8df0ed2`  |
| 1537   | Layout 3 | `6923b8df0ed2`  |
| 1529   | Layout 3 | `6923b8df0ed2`  |
| 1524   | Layout 2 | `6923b8df0ed2`  |
| 1519   | Layout 2 | `6923b8df0ed2`  |
| 1509   | Layout 2 | `6923b8df0ed2`  |
| 1506   | Layout 2 | `6923b8df0ed2`  |
| 1504   | Layout 2 | `6923b8df0ed2`  |
| 1500   | Layout 2 | `6923b8df0ed2`  |
| 1493   | Layout 2 | `6923b8df0ed2`  |
| 1489   | Layout 2 | `6923b8df0ed2`  |
| 1485   | Layout 2 | `6923b8df0ed2`  |
| 1481   | Layout 2 | `6923b8df0ed2`  |
| 1474   | Layout 2 | `6923b8df0ed2`  |
| 1466   | Layout 2 | `6923b8df0ed2`  |
| 1462   | Layout 2 | `6923b8df0ed2`  |
| 1459   | Layout 2 | `6923b8df0ed2`  |
| 1453   | Layout 2 | `6923b8df0ed2`  |
| 1450   | Layout 2 | `6923b8df0ed2`  |
| 1445   | Layout 2 | `6923b8df0ed2`  |
| 1439   | Layout 2 | `6923b8df0ed2`  |
| 1433   | Layout 2 | `6923b8df0ed2`  |
| 1430   | Layout 2 | `6923b8df0ed2`  |
| 1426   | Layout 2 | `6923b8df0ed2`  |
| 1421   | Layout 2 | `6923b8df0ed2`  |
| 1417   | Layout 2 | `6923b8df0ed2`  |
| 1416   | Layout 2 | `6923b8df0ed2`  |
| 1409   | Layout 2 | `6923b8df0ed2`  |
| 1405   | Layout 2 | `6923b8df0ed2`  |
| 1401   | Layout 2 | `6923b8df0ed2`  |
| 1396   | Layout 2 | `6923b8df0ed2`  |
| 1391   | Layout 2 | `6923b8df0ed2`  |
| 1390   | Layout 2 | `6923b8df0ed2`  |
| 1386   | Layout 2 | `6923b8df0ed2`  |
| 1381   | Layout 2 | `6923b8df0ed2`  |
| 1379   | Layout 2 | `6923b8df0ed2`  |
| 1372   | Layout 2 | `6923b8df0ed2`  |
| 1366   | Layout 2 | `6923b8df0ed2`  |
| 1364   | Layout 2 | `6923b8df0ed2`  |
| 1363   | Layout 2 | `6923b8df0ed2`  |
| 1360   | Layout 2 | `6923b8df0ed2`  |
| 1358   | Layout 2 | `6923b8df0ed2`  |
| 1355   | Layout 2 | `6923b8df0ed2`  |
| 1351   | Layout 2 | `6923b8df0ed2`  |
| 1348   | Layout 2 | `6923b8df0ed2`  |
| 1346   | Layout 2 | `6923b8df0ed2`  |
| 1341   | Layout 1 | `6923b8df0ed2`  |
| 1340   | Layout 1 | `6923b8df0ed2`  |
| 1338   | Layout 1 | `6923b8df0ed2`  |
| 1335   | Layout 1 | `6923b8df0ed2`  |
| 1333   | Layout 1 | `6923b8df0ed2`  |
| 1329   | Layout 1 | `6923b8df0ed2`  |
| 1327   | Layout 1 | `6923b8df0ed2`  |
| 1324   | Layout 1 | `6923b8df0ed2`  |
| 1321   | Layout 1 | `6923b8df0ed2`  |
| 1319   | Layout 1 | `6923b8df0ed2`  |
| 1318   | Layout 1 | `6923b8df0ed2`  |
| 1316   | Layout 1 | `6923b8df0ed2`  |
| 1313   | Layout 1 | `6923b8df0ed2`  |
| 1311   | Layout 1 | `6923b8df0ed2`  |
| 1309   | Layout 1 | `6923b8df0ed2`  |
| 1304   | Layout 1 | `6923b8df0ed2`  |
| 1292   | Layout 1 | `6923b8df0ed2`  |
| 1286   | Layout 1 | `6923b8df0ed2`  |
| 1280   | Layout 1 | `6923b8df0ed2`  |
| 1276   | Layout 1 | `6923b8df0ed2`  |
| 1267   | Layout 1 | `6923b8df0ed2`  |
| 1261   | Layout 1 | `6923b8df0ed2`  |
| 1256   | No file  | `6923b8df0ed2`  |
| 1250   | No file  | `6923b8df0ed2`  |
| 1246   | No file  | `6923b8df0ed2`  |
| 1239   | No file  | `6923b8df0ed2`  |
| 1230   | No file  | `6923b8df0ed2`  |
| 1226   | No file  | `6923b8df0ed2`  |
| 1220   | No file  | `6923b8df0ed2`  |
| 1217   | No file  | `6923b8df0ed2`  |
| 1211   | No file  | `6923b8df0ed2`  |
| 1210   | No file  | `6923b8df0ed2`  |
| 1208   | No file  | `6923b8df0ed2`  |
| 1203   | No file  | `6923b8df0ed2`  |
| 1197   | No file  | `6923b8df0ed2`  |
| 1194   | No file  | `6923b8df0ed2`  |
| 1192   | No file  | `6923b8df0ed2`  |
| 1187   | No file  | `6923b8df0ed2`  |
| 1183   | No file  | `6923b8df0ed2`  |
| 1177   | No file  | `6923b8df0ed2`  |
| 1173   | No file  | `6923b8df0ed2`  |
| 1167   | No file  | `6923b8df0ed2`  |
| 1164   | No file  | `6923b8df0ed2`  |
| 1156   | No file  | `6923b8df0ed2`  |
| 1149   | No file  | `6923b8df0ed2`  |
| 1144   | No file  | `6923b8df0ed2`  |
| 1137   | No file  | `6923b8df0ed2`  |
| 1132   | No file  | `6923b8df0ed2`  |
| 1127   | No file  | `6923b8df0ed2`  |
| 1122   | No file  | `6923b8df0ed2`  |
| 1118   | No file  | `6923b8df0ed2`  |
| 1114   | No file  | `6923b8df0ed2`  |
| 1109   | No file  | `6923b8df0ed2`  |
| 1102   | No file  | `6923b8df0ed2`  |
| 1096   | No file  | `6923b8df0ed2`  |
| 1088   | No file  | `6923b8df0ed2`  |
| 1081   | No file  | `6923b8df0ed2`  |
| 1076   | No file  | `6923b8df0ed2`  |
| 1069   | No file  | `6923b8df0ed2`  |
| 1064   | No file  | `6923b8df0ed2`  |
| 1058   | No file  | `6923b8df0ed2`  |
| 1051   | No file  | `6923b8df0ed2`  |
| 1044   | No file  | `6923b8df0ed2`  |
| 1036   | No file  | `6923b8df0ed2`  |
| 1026   | No file  | `6923b8df0ed2`  |
| 1016   | No file  | `6923b8df0ed2`  |
| 1009   | No file  | `6923b8df0ed2`  |
| 1005   | No file  | `6923b8df0ed2`  |
| 1000   | No file  | `6923b8df0ed2`  |
| 998    | No file  | `6923b8df0ed2`  |
| 990    | No file  | `6923b8df0ed2`  |
| 979    | No file  | `6923b8df0ed2`  |
| 972    | No file  | `6923b8df0ed2`  |
| 963    | No file  | `6923b8df0ed2`  |
| 955    | No file  | `6923b8df0ed2`  |
| 946    | No file  | `6923b8df0ed2`  |
| 938    | No file  | `6923b8df0ed2`  |
| 927    | No file  | `6923b8df0ed2`  |
| 911    | No file  | `6923b8df0ed2`  |
| 904    | No file  | `6923b8df0ed2`  |
| 899    | No file  | `6923b8df0ed2`  |
| 894    | No file  | `6923b8df0ed2`  |
| 885    | No file  | `6923b8df0ed2`  |
| 879    | No file  | `6923b8df0ed2`  |
| 872    | No file  | `6923b8df0ed2`  |
| 864    | No file  | `6923b8df0ed2`  |
| 855    | No file  | `6923b8df0ed2`  |
| 853    | No file  | `6923b8df0ed2`  |
| 845    | No file  | `6923b8df0ed2`  |
| 837    | No file  | `6923b8df0ed2`  |
| 829    | No file  | `6923b8df0ed2`  |
| 822    | No file  | `6923b8df0ed2`  |
| 814    | No file  | `6923b8df0ed2`  |
| 805    | No file  | `6923b8df0ed2`  |
| 794    | No file  | `6923b8df0ed2`  |
| 787    | No file  | `6923b8df0ed2`  |
| 780    | No file  | `6923b8df0ed2`  |
| 771    | No file  | `6923b8df0ed2`  |
| 760    | No file  | `6923b8df0ed2`  |
| 748    | No file  | `6923b8df0ed2`  |
| 741    | No file  | `6923b8df0ed2`  |
| 736    | No file  | `6923b8df0ed2`  |
| 731    | No file  | `6923b8df0ed2`  |
| 723    | No file  | `6923b8df0ed2`  |
| 711    | No file  | `6923b8df0ed2`  |
| 707    | No file  | `6923b8df0ed2`  |
| 697    | No file  | `6923b8df0ed2`  |
| 689    | No file  | `6923b8df0ed2`  |
| 683    | No file  | `6923b8df0ed2`  |
| 678    | No file  | `6923b8df0ed2`  |
| 670    | No file  | `6923b8df0ed2`  |
| 661    | No file  | `6923b8df0ed2`  |
| 656    | No file  | `6923b8df0ed2`  |
| 652    | No file  | `6923b8df0ed2`  |
| 643    | No file  | `6923b8df0ed2`  |
| 637    | No file  | `6923b8df0ed2`  |
| 630    | No file  | `6923b8df0ed2`  |
| 627    | No file  | `6923b8df0ed2`  |
| 621    | No file  | `6923b8df0ed2`  |
| 617    | No file  | `6923b8df0ed2`  |
| 615    | No file  | `6923b8df0ed2`  |
| 606    | No file  | `6923b8df0ed2`  |
| 599    | No file  | `6923b8df0ed2`  |
| 592    | No file  | `6923b8df0ed2`  |
| 586    | No file  | `6923b8df0ed2`  |
| 577    | No file  | `6923b8df0ed2`  |
| 569    | No file  | `6923b8df0ed2`  |
| 561    | No file  | `6923b8df0ed2`  |
| 554    | No file  | `6923b8df0ed2`  |
| 542    | No file  | `6923b8df0ed2`  |
| 532    | No file  | `6923b8df0ed2`  |
| 531    | No file  | `6923b8df0ed2`  |
| 526    | No file  | `6923b8df0ed2`  |
| 521    | No file  | `6923b8df0ed2`  |
| 517    | No file  | `6923b8df0ed2`  |
| 510    | No file  | `6923b8df0ed2`  |
| 508    | No file  | `6923b8df0ed2`  |
| 504    | No file  | `6923b8df0ed2`  |
| 497    | No file  | `6923b8df0ed2`  |
| 491    | No file  | `6923b8df0ed2`  |
| 485    | No file  | `6923b8df0ed2`  |
| 478    | No file  | `6923b8df0ed2`  |
| 472    | No file  | `6923b8df0ed2`  |
| 466    | No file  | `6923b8df0ed2`  |
| 457    | No file  | `6923b8df0ed2`  |
| 452    | No file  | `6923b8df0ed2`  |
| 449    | No file  | `6923b8df0ed2`  |
| 435    | No file  | `6923b8df0ed2`  |

<!-- versions:end -->

## Companion Files

None. The handler reads the rows in file order and does not need
`weatheractoroffset.dbss` (see below). Character names and titles come from
LOC type 6, else the Korean `characterstatic.dbss` ones, skill names from LOC
type 10 and skill icons from the
`SKILL_ICON` lookup index.

All multi-byte values are little-endian.

## Layout 5

Client 3561 widened `key` and `character_key`, which are character keys, to u32.
The index key grew with them. The hex in an `unknown_<hex>` name is the offset
in Layout 4.

### File Layout

No `PABR` magic and no string table. A row count, then 79-byte rows; the
file ends after the last row.

| Offset  | Type           | Field     | Notes                |
| ------- | -------------- | --------- | -------------------- |
| `+0x00` | u32            | row_count | `101` on client 3464 |
| `+0x04` | Row[row_count] | rows      | See Row              |

### Row (79 bytes)

Value spreads are from client 3464.

| Offset  | Type      | Field                     | Notes                                                        |
| ------- | --------- | ------------------------- | ------------------------------------------------------------ |
| `+0x00` | u32       | key                       | Row key; equals `character_key` on every row                 |
| `+0x04` | u8        | is_linked                 | `1` on every row. See Field Names                            |
| `+0x05` | u32       | character_key             | Character key, LOC type 6 names it                           |
| `+0x09` | u8        | weather_type              | `gc::EWeatherType`, see Weather Types; `3` on 93 rows        |
| `+0x0A` | f32       | radius                    | `4000` to `192000`; `10000` on 71 rows, `150000` on the four time-of-day actors |
| `+0x0E` | f32       | rain_amount               | `0`, `0.3`, `0.8` or `1.0`                                   |
| `+0x12` | f32       | cloud_rate                | `0`, `0.2`, `0.3` or `1.0`                                   |
| `+0x16` | f32       | damage_max                | `10.0` on 2 rows, else `0`                                   |
| `+0x1A` | f32       | damage_radius             | `12000` or `120000` on 7 rows, else `0`                      |
| `+0x1E` | f32       | damage_radius_rate        | `1.0` on 2 rows, else `0`                                    |
| `+0x22` | f32       | push_pull_speed           | Always `0`                                                   |
| `+0x26` | u32       | skill_key                 | `skill_no << 16 \| level`, the `skill.dbss` key; `0` on 98 rows |
| `+0x2A` | u32       | skill_apply_rate          | `5000`, `50000` or `1000000` on the skill rows, else `0`     |
| `+0x2E` | u32       | effect_spawn_percent      | In millionths, `1000000` on 23400 Erebjork, else `0`         |
| `+0x32` | f32       | wind_x                    | `5.0` on 23400 Erebjork, else `0`                            |
| `+0x36` | bytes[12] | unknown_32                | All zero                                                     |
| `+0x42` | u16       | weather_color_table       | `0` to `99`; `29` on 74 rows                                 |
| `+0x44` | f32       | time                      | `0` to `23.0`; `13.0` on 75 rows                             |
| `+0x48` | u16       | inter_weather_color_table | `99` on 89 rows; `0`, `2` or `10` on the others              |
| `+0x4A` | f32       | inter_time                | `0`, but `13.0` on 72 rows of client 1529                    |
| `+0x4E` | u8        | is_client                 | `0` or `1` (78 rows)                                         |

The skill rows on client 3464:

| character_key            | skill_key           | Skill                     | skill_apply_rate |
| ------------------------ | ------------------- | ------------------------- | ---------------- |
| 27063 Sandstorm          | 40337 rank 1        | Debuff Sandstorm          | `1000000`  |
| 27109 Margoria Typhoon   | 40438 rank 1        | Typhoon Lightning         | `5000`     |
| 20759 Margoria Storm     | 40438 rank 1        | Typhoon Lightning         | `50000`    |

71 rows share one byte pattern (`radius` `10000`, `weather_color_table` `29`,
`time` `13.0`, `inter_weather_color_table` `99`, `is_client` `1`): monsters from
24405 Red Orc to 24517 Small Altar Imp.

### `weatheractoroffset.dbss`

A row count equal to the main file's, then one index row per main row.

| Offset  | Type                 | Field     | Notes                              |
| ------- | -------------------- | --------- | ---------------------------------- |
| `+0x00` | u32                  | row_count | Equals the main file's `row_count` |
| `+0x04` | Index Row[row_count] | rows      | See Index Row                      |

### Index Row (12 bytes)

| Offset  | Type | Field         | Notes                                                       |
| ------- | ---- | ------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | character_key | Row key, the main row's `key`                               |
| `+0x04` | u32  | offset        | Start of the row in `weatheractor.dbss` plus 4, past its key |
| `+0x08` | u32  | size          | Always `75`, the row size minus the 4-byte `key`            |

Every index row points at the main row with the same key. The index rows are
not in the main file's order (the first one points at main row 21).

## Layout 4

The keys are u16, so a row is 75 bytes. An index row's `offset` points 2 bytes
into its row, and its `size` is `73`.

### Row (75 bytes)

| Offset  | Type      | Field                     | Notes |
| ------- | --------- | ------------------------- | ----- |
| `+0x00` | u16       | key                       |       |
| `+0x02` | u8        | is_linked                 |       |
| `+0x03` | u16       | character_key             |       |
| `+0x05` | u8        | weather_type              |       |
| `+0x06` | f32       | radius                    |       |
| `+0x0A` | f32       | rain_amount               |       |
| `+0x0E` | f32       | cloud_rate                |       |
| `+0x12` | f32       | damage_max                |       |
| `+0x16` | f32       | damage_radius             |       |
| `+0x1A` | f32       | damage_radius_rate        |       |
| `+0x1E` | f32       | push_pull_speed           |       |
| `+0x22` | u32       | skill_key                 |       |
| `+0x26` | u32       | skill_apply_rate          |       |
| `+0x2A` | u32       | effect_spawn_percent      |       |
| `+0x2E` | f32       | wind_x                    |       |
| `+0x32` | bytes[12] | unknown_32                |       |
| `+0x3E` | u16       | weather_color_table       |       |
| `+0x40` | f32       | time                      |       |
| `+0x44` | u16       | inter_weather_color_table |       |
| `+0x46` | f32       | inter_time                |       |
| `+0x4A` | u8        | is_client                 |       |

### Index Row (10 bytes)

| Offset  | Type | Field         | Notes                                                       |
| ------- | ---- | ------------- | ----------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Layout 3

Between `skill_apply_rate` and `weather_color_table` the row holds the f32
`wave_scale` where Layout 4 holds 20 bytes (`effect_spawn_percent`, `wind_x`,
`unknown_32`). Only the Row differs from Layout 4. The index rows' `size` is
`57`.

### Row (59 bytes)

| Offset  | Type | Field                     | Notes                            |
| ------- | ---- | ------------------------- | -------------------------------- |
| `+0x00` | u16  | key                       |                                  |
| `+0x02` | u8   | is_linked                 |                                  |
| `+0x03` | u16  | character_key             |                                  |
| `+0x05` | u8   | weather_type              |                                  |
| `+0x06` | f32  | radius                    |                                  |
| `+0x0A` | f32  | rain_amount               |                                  |
| `+0x0E` | f32  | cloud_rate                |                                  |
| `+0x12` | f32  | damage_max                |                                  |
| `+0x16` | f32  | damage_radius             |                                  |
| `+0x1A` | f32  | damage_radius_rate        |                                  |
| `+0x1E` | f32  | push_pull_speed           |                                  |
| `+0x22` | u32  | skill_key                 |                                  |
| `+0x26` | u32  | skill_apply_rate          |                                  |
| `+0x2A` | f32  | wave_scale                | `0` on every row of every client |
| `+0x2E` | u16  | weather_color_table       |                                  |
| `+0x30` | f32  | time                      |                                  |
| `+0x34` | u16  | inter_weather_color_table |                                  |
| `+0x36` | f32  | inter_time                |                                  |
| `+0x3A` | u8   | is_client                 |                                  |

## Layout 2

The row has no `inter_weather_color_table` and `inter_time`. Clients 1524 and
1529 hold the same 84 actors with equal values in every field both rows have,
and client 1529 fills the two new fields with a copy of `weather_color_table`
and `time`. Only the Row differs from Layout 3. The index rows' `size` is `51`.

### Row (53 bytes)

| Offset  | Type     | Field               | Notes |
| ------- | -------- | ------------------- | ----- |
| `+0x00` | u16      | key                 |       |
| `+0x02` | u8       | is_linked           |       |
| `+0x03` | u16      | character_key       |       |
| `+0x05` | u8       | weather_type        |       |
| `+0x06` | f32      | radius              |       |
| `+0x0A` | f32      | rain_amount         |       |
| `+0x0E` | f32      | cloud_rate          |       |
| `+0x12` | f32      | damage_max          |       |
| `+0x16` | f32      | damage_radius       |       |
| `+0x1A` | f32      | damage_radius_rate  |       |
| `+0x1E` | f32      | push_pull_speed     |       |
| `+0x22` | u32      | skill_key           |       |
| `+0x26` | u32      | skill_apply_rate    |       |
| `+0x2A` | f32      | wave_scale          |       |
| `+0x2E` | u16      | weather_color_table |       |
| `+0x30` | f32      | time                |       |
| `+0x34` | u8       | is_client           |       |

## Layout 1

The row has no `key`. An index row's `offset` points at the row start, and its
`size` is the whole row. Only the Row differs from Layout 2.

### Row (51 bytes)

| Offset  | Type     | Field               | Notes |
| ------- | -------- | ------------------- | ----- |
| `+0x00` | u8       | is_linked           |       |
| `+0x01` | u16      | character_key       |       |
| `+0x03` | u8       | weather_type        |       |
| `+0x04` | f32      | radius              |       |
| `+0x08` | f32      | rain_amount         |       |
| `+0x0C` | f32      | cloud_rate          |       |
| `+0x10` | f32      | damage_max          |       |
| `+0x14` | f32      | damage_radius       |       |
| `+0x18` | f32      | damage_radius_rate  |       |
| `+0x1C` | f32      | push_pull_speed     |       |
| `+0x20` | u32      | skill_key           |       |
| `+0x24` | u32      | skill_apply_rate    |       |
| `+0x28` | f32      | wave_scale          |       |
| `+0x2C` | u16      | weather_color_table |       |
| `+0x2E` | f32      | time                |       |
| `+0x32` | u8       | is_client           |       |

## Notes

- `skill_key` reads as a skill key because both of its skills name the
  weather of their row: 27063 Sandstorm holds 40337 "Debuff Sandstorm" and
  the Margoria Typhoon and Storm hold 40438 "Typhoon Lightning". The level
  half is `1` on all three rows.
- The client Lua holds the weather factor enum `WEATHER_SYSTEM_FACTOR_TYPE`
  (humidity, celsius, cloud rate, rain amount, wind direction and force,
  water, oil, grass) in `global_define_cpp_enum`, but no Lua reads this
  file or names a weather actor field.

## Weather Types

`weather_type` follows `gc::EWeatherType` of the 2016 client (the debug symbols, see Field Names). No current client Lua names the values, and 3 and 4 came after 2016. Rows per value on client 3464:

| Value | Name       | Rows | Actors                                                         |
| ----- | ---------- | ---: | -------------------------------------------------------------- |
| `0`   | Cyclone    | 1    | 27006 Typhoon                                                  |
| `1`   | DesertWind | 1    | 27063 Sandstorm                                                |
| `2`   | Weather    | 5    | Typhoon, Margoria Typhoon, Margoria Storm, Christmas Snow, Blizzard of Christmas |
| `3`   | -          | 93   | Time-of-day actors (Dawn, Morning, Cloudy Day, Night), monsters and objects |
| `4`   | -          | 1    | 23400 Erebjork                                                 |

## Field Names

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::WeatherActorStaticStatus` lists `_key`, `_weatherApplyType`, `_weatherApplyRadius`, `_weatherRainAmount`, `_weatherCloudRate`, `_weatherDamageMax`, `_weatherDamageRadiusMax`, `_weatherDamageRadiusRate`, `_weatherPushPullSpeed`, `_weatherSkillKey` and `_weatherSkillApplyRate` in the order this row stores them from `+0x03`. The server-side `WeatherActor_Table` of the version 519 server emulator holds 11 of the 101 actors (the storms, Sandstorm, Vell, Kzarka and the Margoria actors), and on all 11 its columns `Type`, `Radius`, `DamageMax`, `DamageRadius`, `DamageRadiusRate`, `SkillNo` and `SkillApplyRate` equal the fields named after them. Its `RainAmount` and `CloudRate` are the same values in millionths (`800000` for `0.8`), and `PushPullSpeed` is `0` like `push_pull_speed`.

`wave_scale`, `weather_color_table`, `time`, `inter_weather_color_table`,
`inter_time` and `is_client` follow the columns `WaveScale`,
`WeatherColorTable`, `Time`, `InterWeatherColorTable`, `InterTime` and
`isClient` of the `WeatherActor_Table` sheet of the version 1784 server
datasheets. The 84 rows of the client 1784 file match the sheet on all six
columns. The game code of client 1784 reads them in this order.

`is_linked` is my name, no source has one. The sheet loader leaves the byte `0`, and
a later step sets it to `1` once it has found the character and the skill. The
file is written after that step.

`effect_spawn_percent` and `wind_x` are the columns `EffectSpawnPercent` and
`Wind_X` of the `WeatherActorTable` sheet of a set of server sheets from about
client 2052, equal on all 94 rows of that client. Only 23400 has a value, so each
name rests on one row.

## Open Questions

### The Order in `unknown_32`

Three f32 columns are left for these 12 bytes: `Wind_Y`, `Wind_Z` and `WaveScale`,
the field of the older layouts. All three are `0` in the sheet and in the file, so
no value shows their order. `Wind_Y` and `Wind_Z` right after `wind_x`, then
`WaveScale`, is the likely one.
