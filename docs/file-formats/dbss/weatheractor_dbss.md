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
| 5      | `weatheractor.dbss`       | 5,963 B (74.7%)  | 2,020 B (25.3%) |
| 5      | `weatheractoroffset.dbss` | 1,216 B (100.0%) | 0 B (0.0%)      |
| 4      | `weatheractor.dbss`       | 5,559 B (73.3%)  | 2,020 B (26.7%) |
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
| 3561   | Layout 5 | `67678fc8ff4a`  |
| 3537   | Layout 4 | `67678fc8ff4a`  |
| 3483   | Layout 4 | `67678fc8ff4a`  |
| 3482   | Layout 4 | `67678fc8ff4a`  |
| 3474   | Layout 4 | `67678fc8ff4a`  |
| 3473   | Layout 4 | `67678fc8ff4a`  |
| 3464   | Layout 4 | `67678fc8ff4a`  |
| 3458   | Layout 4 | `67678fc8ff4a`  |
| 3454   | Layout 4 | `67678fc8ff4a`  |
| 3444   | Layout 4 | `67678fc8ff4a`  |
| 3435   | Layout 4 | `67678fc8ff4a`  |
| 3426   | Layout 4 | `67678fc8ff4a`  |
| 3418   | Layout 4 | `67678fc8ff4a`  |
| 3412   | Layout 4 | `67678fc8ff4a`  |
| 3402   | Layout 4 | `67678fc8ff4a`  |
| 3396   | Layout 4 | `67678fc8ff4a`  |
| 3387   | Layout 4 | `67678fc8ff4a`  |
| 3381   | Layout 4 | `67678fc8ff4a`  |
| 3373   | Layout 4 | `67678fc8ff4a`  |
| 3364   | Layout 4 | `67678fc8ff4a`  |
| 3356   | Layout 4 | `67678fc8ff4a`  |
| 3349   | Layout 4 | `67678fc8ff4a`  |
| 3342   | Layout 4 | `67678fc8ff4a`  |
| 3335   | Layout 4 | `67678fc8ff4a`  |
| 3326   | Layout 4 | `67678fc8ff4a`  |
| 3321   | Layout 4 | `67678fc8ff4a`  |
| 3314   | Layout 4 | `67678fc8ff4a`  |
| 3303   | Layout 4 | `67678fc8ff4a`  |
| 3302   | Layout 4 | `67678fc8ff4a`  |
| 3293   | Layout 4 | `67678fc8ff4a`  |
| 3283   | Layout 4 | `67678fc8ff4a`  |
| 3275   | Layout 4 | `67678fc8ff4a`  |
| 3267   | Layout 4 | `67678fc8ff4a`  |
| 3258   | Layout 4 | `67678fc8ff4a`  |
| 3251   | Layout 4 | `67678fc8ff4a`  |
| 3242   | Layout 4 | `67678fc8ff4a`  |
| 3235   | Layout 4 | `67678fc8ff4a`  |
| 3229   | Layout 4 | `67678fc8ff4a`  |
| 3212   | Layout 4 | `67678fc8ff4a`  |
| 3203   | Layout 4 | `67678fc8ff4a`  |
| 3193   | Layout 4 | `67678fc8ff4a`  |
| 3186   | Layout 4 | `67678fc8ff4a`  |
| 3177   | Layout 4 | `67678fc8ff4a`  |
| 3169   | Layout 4 | `67678fc8ff4a`  |
| 3158   | Layout 4 | `67678fc8ff4a`  |
| 3151   | Layout 4 | `67678fc8ff4a`  |
| 3144   | Layout 4 | `67678fc8ff4a`  |
| 3133   | Layout 4 | `67678fc8ff4a`  |
| 3125   | Layout 4 | `67678fc8ff4a`  |
| 3118   | Layout 4 | `67678fc8ff4a`  |
| 3111   | Layout 4 | `67678fc8ff4a`  |
| 3103   | Layout 4 | `67678fc8ff4a`  |
| 3095   | Layout 4 | `67678fc8ff4a`  |
| 3086   | Layout 4 | `67678fc8ff4a`  |
| 3072   | Layout 4 | `67678fc8ff4a`  |
| 3062   | Layout 4 | `67678fc8ff4a`  |
| 3052   | Layout 4 | `67678fc8ff4a`  |
| 3045   | Layout 4 | `67678fc8ff4a`  |
| 3037   | Layout 4 | `67678fc8ff4a`  |
| 3030   | Layout 4 | `67678fc8ff4a`  |
| 3021   | Layout 4 | `67678fc8ff4a`  |
| 3012   | Layout 4 | `67678fc8ff4a`  |
| 3002   | Layout 4 | `67678fc8ff4a`  |
| 2995   | Layout 4 | `67678fc8ff4a`  |
| 2987   | Layout 4 | `67678fc8ff4a`  |
| 2978   | Layout 4 | `67678fc8ff4a`  |
| 2970   | Layout 4 | `67678fc8ff4a`  |
| 2959   | Layout 4 | `67678fc8ff4a`  |
| 2951   | Layout 4 | `67678fc8ff4a`  |
| 2942   | Layout 4 | `67678fc8ff4a`  |
| 2935   | Layout 4 | `67678fc8ff4a`  |
| 2932   | Layout 4 | `67678fc8ff4a`  |
| 2923   | Layout 4 | `67678fc8ff4a`  |
| 2919   | Layout 4 | `67678fc8ff4a`  |
| 2907   | Layout 4 | `67678fc8ff4a`  |
| 2900   | Layout 4 | `67678fc8ff4a`  |
| 2891   | Layout 4 | `67678fc8ff4a`  |
| 2882   | Layout 4 | `67678fc8ff4a`  |
| 2872   | Layout 4 | `67678fc8ff4a`  |
| 2863   | Layout 4 | `67678fc8ff4a`  |
| 2855   | Layout 4 | `67678fc8ff4a`  |
| 2849   | Layout 4 | `67678fc8ff4a`  |
| 2844   | Layout 4 | `67678fc8ff4a`  |
| 2834   | Layout 4 | `67678fc8ff4a`  |
| 2825   | Layout 4 | `67678fc8ff4a`  |
| 2819   | Layout 4 | `67678fc8ff4a`  |
| 2811   | Layout 4 | `67678fc8ff4a`  |
| 2803   | Layout 4 | `67678fc8ff4a`  |
| 2794   | Layout 4 | `67678fc8ff4a`  |
| 2783   | Layout 4 | `67678fc8ff4a`  |
| 2774   | Layout 4 | `67678fc8ff4a`  |
| 2765   | Layout 4 | `67678fc8ff4a`  |
| 2756   | Layout 4 | `67678fc8ff4a`  |
| 2750   | Layout 4 | `67678fc8ff4a`  |
| 2743   | Layout 4 | `67678fc8ff4a`  |
| 2736   | Layout 4 | `67678fc8ff4a`  |
| 2726   | Layout 4 | `67678fc8ff4a`  |
| 2717   | Layout 4 | `67678fc8ff4a`  |
| 2709   | Layout 4 | `67678fc8ff4a`  |
| 2703   | Layout 4 | `67678fc8ff4a`  |
| 2695   | Layout 4 | `67678fc8ff4a`  |
| 2684   | Layout 4 | `67678fc8ff4a`  |
| 2672   | Layout 4 | `67678fc8ff4a`  |
| 2665   | Layout 4 | `67678fc8ff4a`  |
| 2657   | Layout 4 | `67678fc8ff4a`  |
| 2649   | Layout 4 | `67678fc8ff4a`  |
| 2644   | Layout 4 | `67678fc8ff4a`  |
| 2637   | Layout 4 | `67678fc8ff4a`  |
| 2629   | Layout 4 | `67678fc8ff4a`  |
| 2619   | Layout 4 | `67678fc8ff4a`  |
| 2612   | Layout 4 | `67678fc8ff4a`  |
| 2606   | Layout 4 | `67678fc8ff4a`  |
| 2602   | Layout 4 | `67678fc8ff4a`  |
| 2601   | Layout 4 | `67678fc8ff4a`  |
| 2592   | Layout 4 | `67678fc8ff4a`  |
| 2583   | Layout 4 | `67678fc8ff4a`  |
| 2575   | Layout 4 | `67678fc8ff4a`  |
| 2567   | Layout 4 | `67678fc8ff4a`  |
| 2560   | Layout 4 | `67678fc8ff4a`  |
| 2553   | Layout 4 | `67678fc8ff4a`  |
| 2545   | Layout 4 | `67678fc8ff4a`  |
| 2538   | Layout 4 | `67678fc8ff4a`  |
| 2529   | Layout 4 | `67678fc8ff4a`  |
| 2519   | Layout 4 | `67678fc8ff4a`  |
| 2513   | Layout 4 | `67678fc8ff4a`  |
| 2510   | Layout 4 | `67678fc8ff4a`  |
| 2507   | Layout 4 | `67678fc8ff4a`  |
| 2503   | Layout 4 | `67678fc8ff4a`  |
| 2498   | Layout 4 | `67678fc8ff4a`  |
| 2492   | Layout 4 | `67678fc8ff4a`  |
| 2487   | Layout 4 | `67678fc8ff4a`  |
| 2480   | Layout 4 | `67678fc8ff4a`  |
| 2474   | Layout 4 | `67678fc8ff4a`  |
| 2468   | Layout 4 | `67678fc8ff4a`  |
| 2460   | Layout 4 | `67678fc8ff4a`  |
| 2453   | Layout 4 | `67678fc8ff4a`  |
| 2444   | Layout 4 | `67678fc8ff4a`  |
| 2438   | Layout 4 | `67678fc8ff4a`  |
| 2434   | Layout 4 | `67678fc8ff4a`  |
| 2429   | Layout 4 | `67678fc8ff4a`  |
| 2421   | Layout 4 | `67678fc8ff4a`  |
| 2414   | Layout 4 | `67678fc8ff4a`  |
| 2407   | Layout 4 | `67678fc8ff4a`  |
| 2401   | Layout 4 | `67678fc8ff4a`  |
| 2397   | Layout 4 | `67678fc8ff4a`  |
| 2393   | Layout 4 | `67678fc8ff4a`  |
| 2384   | Layout 4 | `67678fc8ff4a`  |
| 2378   | Layout 4 | `67678fc8ff4a`  |
| 2372   | Layout 4 | `67678fc8ff4a`  |
| 2358   | Layout 4 | `67678fc8ff4a`  |
| 2352   | Layout 4 | `67678fc8ff4a`  |
| 2347   | Layout 4 | `67678fc8ff4a`  |
| 2343   | Layout 4 | `67678fc8ff4a`  |
| 2335   | Layout 4 | `67678fc8ff4a`  |
| 2327   | Layout 4 | `67678fc8ff4a`  |
| 2324   | Layout 4 | `67678fc8ff4a`  |
| 2319   | Layout 4 | `67678fc8ff4a`  |
| 2313   | Layout 4 | `67678fc8ff4a`  |
| 2308   | Layout 4 | `67678fc8ff4a`  |
| 2302   | Layout 4 | `67678fc8ff4a`  |
| 2295   | Layout 4 | `67678fc8ff4a`  |
| 2290   | Layout 4 | `67678fc8ff4a`  |
| 2284   | Layout 4 | `67678fc8ff4a`  |
| 2276   | Layout 4 | `67678fc8ff4a`  |
| 2269   | Layout 4 | `67678fc8ff4a`  |
| 2259   | Layout 4 | `67678fc8ff4a`  |
| 2250   | Layout 4 | `67678fc8ff4a`  |
| 2243   | Layout 4 | `67678fc8ff4a`  |
| 2235   | Layout 4 | `67678fc8ff4a`  |
| 2229   | Layout 4 | `67678fc8ff4a`  |
| 2224   | Layout 4 | `67678fc8ff4a`  |
| 2218   | Layout 4 | `67678fc8ff4a`  |
| 2215   | Layout 4 | `67678fc8ff4a`  |
| 2207   | Layout 4 | `67678fc8ff4a`  |
| 2203   | Layout 4 | `67678fc8ff4a`  |
| 2196   | Layout 4 | `67678fc8ff4a`  |
| 2192   | Layout 4 | `67678fc8ff4a`  |
| 2189   | Layout 4 | `67678fc8ff4a`  |
| 2183   | Layout 4 | `67678fc8ff4a`  |
| 2179   | Layout 4 | `67678fc8ff4a`  |
| 2171   | Layout 4 | `67678fc8ff4a`  |
| 2163   | Layout 4 | `67678fc8ff4a`  |
| 2156   | Layout 4 | `67678fc8ff4a`  |
| 2151   | Layout 4 | `67678fc8ff4a`  |
| 2147   | Layout 4 | `67678fc8ff4a`  |
| 2142   | Layout 4 | `67678fc8ff4a`  |
| 2138   | Layout 4 | `67678fc8ff4a`  |
| 2134   | Layout 4 | `67678fc8ff4a`  |
| 2130   | Layout 4 | `67678fc8ff4a`  |
| 2122   | Layout 4 | `67678fc8ff4a`  |
| 2107   | Layout 4 | `67678fc8ff4a`  |
| 2098   | Layout 4 | `67678fc8ff4a`  |
| 2089   | Layout 4 | `67678fc8ff4a`  |
| 2081   | Layout 4 | `67678fc8ff4a`  |
| 2073   | Layout 4 | `67678fc8ff4a`  |
| 2067   | Layout 4 | `67678fc8ff4a`  |
| 2063   | Layout 4 | `67678fc8ff4a`  |
| 2059   | Layout 4 | `67678fc8ff4a`  |
| 2052   | Layout 4 | `67678fc8ff4a`  |
| 2044   | Layout 4 | `67678fc8ff4a`  |
| 2039   | Layout 4 | `67678fc8ff4a`  |
| 2032   | Layout 4 | `67678fc8ff4a`  |
| 2025   | Layout 4 | `67678fc8ff4a`  |
| 2011   | Layout 4 | `67678fc8ff4a`  |
| 2005   | Layout 4 | `67678fc8ff4a`  |
| 2000   | Layout 4 | `67678fc8ff4a`  |
| 1996   | Layout 4 | `67678fc8ff4a`  |
| 1991   | Layout 4 | `67678fc8ff4a`  |
| 1985   | Layout 4 | `67678fc8ff4a`  |
| 1980   | Layout 4 | `67678fc8ff4a`  |
| 1969   | Layout 4 | `67678fc8ff4a`  |
| 1964   | Layout 4 | `67678fc8ff4a`  |
| 1958   | Layout 4 | `67678fc8ff4a`  |
| 1950   | Layout 4 | `67678fc8ff4a`  |
| 1945   | Layout 4 | `67678fc8ff4a`  |
| 1937   | Layout 4 | `67678fc8ff4a`  |
| 1933   | Layout 4 | `67678fc8ff4a`  |
| 1927   | Layout 4 | `67678fc8ff4a`  |
| 1921   | Layout 4 | `67678fc8ff4a`  |
| 1914   | Layout 4 | `67678fc8ff4a`  |
| 1908   | Layout 4 | `67678fc8ff4a`  |
| 1897   | Layout 4 | `67678fc8ff4a`  |
| 1892   | Layout 4 | `67678fc8ff4a`  |
| 1886   | Layout 4 | `67678fc8ff4a`  |
| 1881   | Layout 4 | `67678fc8ff4a`  |
| 1871   | Layout 4 | `67678fc8ff4a`  |
| 1866   | Layout 4 | `67678fc8ff4a`  |
| 1862   | Layout 4 | `67678fc8ff4a`  |
| 1854   | Layout 4 | `67678fc8ff4a`  |
| 1846   | Layout 4 | `67678fc8ff4a`  |
| 1838   | Layout 4 | `67678fc8ff4a`  |
| 1832   | Layout 4 | `67678fc8ff4a`  |
| 1826   | Layout 4 | `67678fc8ff4a`  |
| 1822   | Layout 4 | `67678fc8ff4a`  |
| 1818   | Layout 4 | `67678fc8ff4a`  |
| 1804   | Layout 4 | `67678fc8ff4a`  |
| 1794   | Layout 4 | `67678fc8ff4a`  |
| 1790   | Layout 4 | `67678fc8ff4a`  |
| 1784   | Layout 3 | `67678fc8ff4a`  |
| 1774   | Layout 3 | `67678fc8ff4a`  |
| 1771   | Layout 3 | `67678fc8ff4a`  |
| 1762   | Layout 3 | `67678fc8ff4a`  |
| 1759   | Layout 3 | `67678fc8ff4a`  |
| 1754   | Layout 3 | `67678fc8ff4a`  |
| 1749   | Layout 3 | `67678fc8ff4a`  |
| 1743   | Layout 3 | `67678fc8ff4a`  |
| 1737   | Layout 3 | `67678fc8ff4a`  |
| 1731   | Layout 3 | `67678fc8ff4a`  |
| 1725   | Layout 3 | `67678fc8ff4a`  |
| 1717   | Layout 3 | `67678fc8ff4a`  |
| 1710   | Layout 3 | `67678fc8ff4a`  |
| 1704   | Layout 3 | `67678fc8ff4a`  |
| 1698   | Layout 3 | `67678fc8ff4a`  |
| 1690   | Layout 3 | `67678fc8ff4a`  |
| 1685   | Layout 3 | `67678fc8ff4a`  |
| 1680   | Layout 3 | `67678fc8ff4a`  |
| 1674   | Layout 3 | `67678fc8ff4a`  |
| 1668   | Layout 3 | `67678fc8ff4a`  |
| 1659   | Layout 3 | `67678fc8ff4a`  |
| 1649   | Layout 3 | `67678fc8ff4a`  |
| 1642   | Layout 3 | `67678fc8ff4a`  |
| 1636   | Layout 3 | `67678fc8ff4a`  |
| 1628   | Layout 3 | `67678fc8ff4a`  |
| 1622   | Layout 3 | `67678fc8ff4a`  |
| 1614   | Layout 3 | `67678fc8ff4a`  |
| 1608   | Layout 3 | `67678fc8ff4a`  |
| 1602   | Layout 3 | `67678fc8ff4a`  |
| 1598   | Layout 3 | `67678fc8ff4a`  |
| 1594   | Layout 3 | `67678fc8ff4a`  |
| 1590   | Layout 3 | `67678fc8ff4a`  |
| 1587   | Layout 3 | `67678fc8ff4a`  |
| 1584   | Layout 3 | `67678fc8ff4a`  |
| 1579   | Layout 3 | `67678fc8ff4a`  |
| 1572   | Layout 3 | `67678fc8ff4a`  |
| 1565   | Layout 3 | `67678fc8ff4a`  |
| 1559   | Layout 3 | `67678fc8ff4a`  |
| 1554   | Layout 3 | `67678fc8ff4a`  |
| 1547   | Layout 3 | `67678fc8ff4a`  |
| 1537   | Layout 3 | `67678fc8ff4a`  |
| 1529   | Layout 3 | `67678fc8ff4a`  |
| 1524   | Layout 2 | `67678fc8ff4a`  |
| 1519   | Layout 2 | `67678fc8ff4a`  |
| 1509   | Layout 2 | `67678fc8ff4a`  |
| 1506   | Layout 2 | `67678fc8ff4a`  |
| 1504   | Layout 2 | `67678fc8ff4a`  |
| 1500   | Layout 2 | `67678fc8ff4a`  |
| 1493   | Layout 2 | `67678fc8ff4a`  |
| 1489   | Layout 2 | `67678fc8ff4a`  |
| 1485   | Layout 2 | `67678fc8ff4a`  |
| 1481   | Layout 2 | `67678fc8ff4a`  |
| 1474   | Layout 2 | `67678fc8ff4a`  |
| 1466   | Layout 2 | `67678fc8ff4a`  |
| 1462   | Layout 2 | `67678fc8ff4a`  |
| 1459   | Layout 2 | `67678fc8ff4a`  |
| 1453   | Layout 2 | `67678fc8ff4a`  |
| 1450   | Layout 2 | `67678fc8ff4a`  |
| 1445   | Layout 2 | `67678fc8ff4a`  |
| 1439   | Layout 2 | `67678fc8ff4a`  |
| 1433   | Layout 2 | `67678fc8ff4a`  |
| 1430   | Layout 2 | `67678fc8ff4a`  |
| 1426   | Layout 2 | `67678fc8ff4a`  |
| 1421   | Layout 2 | `67678fc8ff4a`  |
| 1417   | Layout 2 | `67678fc8ff4a`  |
| 1416   | Layout 2 | `67678fc8ff4a`  |
| 1409   | Layout 2 | `67678fc8ff4a`  |
| 1405   | Layout 2 | `67678fc8ff4a`  |
| 1401   | Layout 2 | `67678fc8ff4a`  |
| 1396   | Layout 2 | `67678fc8ff4a`  |
| 1391   | Layout 2 | `67678fc8ff4a`  |
| 1390   | Layout 2 | `67678fc8ff4a`  |
| 1386   | Layout 2 | `67678fc8ff4a`  |
| 1381   | Layout 2 | `67678fc8ff4a`  |
| 1379   | Layout 2 | `67678fc8ff4a`  |
| 1372   | Layout 2 | `67678fc8ff4a`  |
| 1366   | Layout 2 | `67678fc8ff4a`  |
| 1364   | Layout 2 | `67678fc8ff4a`  |
| 1363   | Layout 2 | `67678fc8ff4a`  |
| 1360   | Layout 2 | `67678fc8ff4a`  |
| 1358   | Layout 2 | `67678fc8ff4a`  |
| 1355   | Layout 2 | `67678fc8ff4a`  |
| 1351   | Layout 2 | `67678fc8ff4a`  |
| 1348   | Layout 2 | `67678fc8ff4a`  |
| 1346   | Layout 2 | `67678fc8ff4a`  |
| 1341   | Layout 1 | `67678fc8ff4a`  |
| 1340   | Layout 1 | `67678fc8ff4a`  |
| 1338   | Layout 1 | `67678fc8ff4a`  |
| 1335   | Layout 1 | `67678fc8ff4a`  |
| 1333   | Layout 1 | `67678fc8ff4a`  |
| 1329   | Layout 1 | `67678fc8ff4a`  |
| 1327   | Layout 1 | `67678fc8ff4a`  |
| 1324   | Layout 1 | `67678fc8ff4a`  |
| 1321   | Layout 1 | `67678fc8ff4a`  |
| 1319   | Layout 1 | `67678fc8ff4a`  |
| 1318   | Layout 1 | `67678fc8ff4a`  |
| 1316   | Layout 1 | `67678fc8ff4a`  |
| 1313   | Layout 1 | `67678fc8ff4a`  |
| 1311   | Layout 1 | `67678fc8ff4a`  |
| 1309   | Layout 1 | `67678fc8ff4a`  |
| 1304   | Layout 1 | `67678fc8ff4a`  |
| 1292   | Layout 1 | `67678fc8ff4a`  |
| 1286   | Layout 1 | `67678fc8ff4a`  |
| 1280   | Layout 1 | `67678fc8ff4a`  |
| 1276   | Layout 1 | `67678fc8ff4a`  |
| 1267   | Layout 1 | `67678fc8ff4a`  |
| 1261   | Layout 1 | `67678fc8ff4a`  |
| 1256   | No file  | `67678fc8ff4a`  |
| 1250   | No file  | `67678fc8ff4a`  |
| 1246   | No file  | `67678fc8ff4a`  |
| 1239   | No file  | `67678fc8ff4a`  |
| 1230   | No file  | `67678fc8ff4a`  |
| 1226   | No file  | `67678fc8ff4a`  |
| 1220   | No file  | `67678fc8ff4a`  |
| 1217   | No file  | `67678fc8ff4a`  |
| 1211   | No file  | `67678fc8ff4a`  |
| 1210   | No file  | `67678fc8ff4a`  |
| 1208   | No file  | `67678fc8ff4a`  |
| 1203   | No file  | `67678fc8ff4a`  |
| 1197   | No file  | `67678fc8ff4a`  |
| 1194   | No file  | `67678fc8ff4a`  |
| 1192   | No file  | `67678fc8ff4a`  |
| 1187   | No file  | `67678fc8ff4a`  |
| 1183   | No file  | `67678fc8ff4a`  |
| 1177   | No file  | `67678fc8ff4a`  |
| 1173   | No file  | `67678fc8ff4a`  |
| 1167   | No file  | `67678fc8ff4a`  |
| 1164   | No file  | `67678fc8ff4a`  |
| 1156   | No file  | `67678fc8ff4a`  |
| 1149   | No file  | `67678fc8ff4a`  |
| 1144   | No file  | `67678fc8ff4a`  |
| 1137   | No file  | `67678fc8ff4a`  |
| 1132   | No file  | `67678fc8ff4a`  |
| 1127   | No file  | `67678fc8ff4a`  |
| 1122   | No file  | `67678fc8ff4a`  |
| 1118   | No file  | `67678fc8ff4a`  |
| 1114   | No file  | `67678fc8ff4a`  |
| 1109   | No file  | `67678fc8ff4a`  |
| 1102   | No file  | `67678fc8ff4a`  |
| 1096   | No file  | `67678fc8ff4a`  |
| 1088   | No file  | `67678fc8ff4a`  |
| 1081   | No file  | `67678fc8ff4a`  |
| 1076   | No file  | `67678fc8ff4a`  |
| 1069   | No file  | `67678fc8ff4a`  |
| 1064   | No file  | `67678fc8ff4a`  |
| 1058   | No file  | `67678fc8ff4a`  |
| 1051   | No file  | `67678fc8ff4a`  |
| 1044   | No file  | `67678fc8ff4a`  |
| 1036   | No file  | `67678fc8ff4a`  |
| 1026   | No file  | `67678fc8ff4a`  |
| 1016   | No file  | `67678fc8ff4a`  |
| 1009   | No file  | `67678fc8ff4a`  |
| 1005   | No file  | `67678fc8ff4a`  |
| 1000   | No file  | `67678fc8ff4a`  |
| 998    | No file  | `67678fc8ff4a`  |
| 990    | No file  | `67678fc8ff4a`  |
| 979    | No file  | `67678fc8ff4a`  |
| 972    | No file  | `67678fc8ff4a`  |
| 963    | No file  | `67678fc8ff4a`  |
| 955    | No file  | `67678fc8ff4a`  |
| 946    | No file  | `67678fc8ff4a`  |
| 938    | No file  | `67678fc8ff4a`  |
| 927    | No file  | `67678fc8ff4a`  |
| 911    | No file  | `67678fc8ff4a`  |
| 904    | No file  | `67678fc8ff4a`  |
| 899    | No file  | `67678fc8ff4a`  |
| 894    | No file  | `67678fc8ff4a`  |
| 885    | No file  | `67678fc8ff4a`  |
| 879    | No file  | `67678fc8ff4a`  |
| 872    | No file  | `67678fc8ff4a`  |
| 864    | No file  | `67678fc8ff4a`  |
| 855    | No file  | `67678fc8ff4a`  |
| 853    | No file  | `67678fc8ff4a`  |
| 845    | No file  | `67678fc8ff4a`  |
| 837    | No file  | `67678fc8ff4a`  |
| 829    | No file  | `67678fc8ff4a`  |
| 822    | No file  | `67678fc8ff4a`  |
| 814    | No file  | `67678fc8ff4a`  |
| 805    | No file  | `67678fc8ff4a`  |
| 794    | No file  | `67678fc8ff4a`  |
| 787    | No file  | `67678fc8ff4a`  |
| 780    | No file  | `67678fc8ff4a`  |
| 771    | No file  | `67678fc8ff4a`  |
| 760    | No file  | `67678fc8ff4a`  |
| 748    | No file  | `67678fc8ff4a`  |
| 741    | No file  | `67678fc8ff4a`  |
| 736    | No file  | `67678fc8ff4a`  |
| 731    | No file  | `67678fc8ff4a`  |
| 723    | No file  | `67678fc8ff4a`  |
| 711    | No file  | `67678fc8ff4a`  |
| 707    | No file  | `67678fc8ff4a`  |
| 697    | No file  | `67678fc8ff4a`  |
| 689    | No file  | `67678fc8ff4a`  |
| 683    | No file  | `67678fc8ff4a`  |
| 678    | No file  | `67678fc8ff4a`  |
| 670    | No file  | `67678fc8ff4a`  |
| 661    | No file  | `67678fc8ff4a`  |
| 656    | No file  | `67678fc8ff4a`  |
| 652    | No file  | `67678fc8ff4a`  |
| 643    | No file  | `67678fc8ff4a`  |
| 637    | No file  | `67678fc8ff4a`  |
| 630    | No file  | `67678fc8ff4a`  |
| 627    | No file  | `67678fc8ff4a`  |
| 621    | No file  | `67678fc8ff4a`  |
| 617    | No file  | `67678fc8ff4a`  |
| 615    | No file  | `67678fc8ff4a`  |
| 606    | No file  | `67678fc8ff4a`  |
| 599    | No file  | `67678fc8ff4a`  |
| 592    | No file  | `67678fc8ff4a`  |
| 586    | No file  | `67678fc8ff4a`  |
| 577    | No file  | `67678fc8ff4a`  |
| 569    | No file  | `67678fc8ff4a`  |
| 561    | No file  | `67678fc8ff4a`  |
| 554    | No file  | `67678fc8ff4a`  |
| 542    | No file  | `67678fc8ff4a`  |
| 532    | No file  | `67678fc8ff4a`  |
| 531    | No file  | `67678fc8ff4a`  |
| 526    | No file  | `67678fc8ff4a`  |
| 521    | No file  | `67678fc8ff4a`  |
| 517    | No file  | `67678fc8ff4a`  |
| 510    | No file  | `67678fc8ff4a`  |
| 508    | No file  | `67678fc8ff4a`  |
| 504    | No file  | `67678fc8ff4a`  |
| 497    | No file  | `67678fc8ff4a`  |
| 491    | No file  | `67678fc8ff4a`  |
| 485    | No file  | `67678fc8ff4a`  |
| 478    | No file  | `67678fc8ff4a`  |
| 472    | No file  | `67678fc8ff4a`  |
| 466    | No file  | `67678fc8ff4a`  |
| 457    | No file  | `67678fc8ff4a`  |
| 452    | No file  | `67678fc8ff4a`  |
| 449    | No file  | `67678fc8ff4a`  |
| 435    | No file  | `67678fc8ff4a`  |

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

| Offset  | Type    | Field         | Notes                                                        |
| ------- | ------- | ------------- | ------------------------------------------------------------ |
| `+0x00` | u32     | key           | Row key; equals `character_key` on every row                 |
| `+0x04` | u8      | is_linked     | `1` on every row. See Field Names                            |
| `+0x05` | u32     | character_key | Character key, LOC type 6 names it                           |
| `+0x09` | u8      | weather_type  | `gc::EWeatherType`, see Weather Types; `3` on 93 rows          |
| `+0x0A` | f32     | radius        | `4000` to `192000`; `10000` on 71 rows, `150000` on the four time-of-day actors |
| `+0x0E` | f32     | rain_amount   | `0`, `0.3`, `0.8` or `1.0`                                   |
| `+0x12` | f32     | cloud_rate    | `0`, `0.2`, `0.3` or `1.0`                                   |
| `+0x16` | f32     | damage_max    | `10.0` on 2 rows, else `0`                                   |
| `+0x1A` | f32     | damage_radius | `12000` or `120000` on 7 rows, else `0`                      |
| `+0x1E` | f32     | damage_radius_rate | `1.0` on 2 rows, else `0`                               |
| `+0x22` | f32     | push_pull_speed | Always `0`                                                 |
| `+0x26` | u32     | skill_key     | `skill_no << 16 \| level`, the `skill.dbss` key; `0` on 98 rows |
| `+0x2A` | u32     | skill_apply_rate | `5000`, `50000` or `1000000` on the skill rows, else `0`  |
| `+0x2E` | u32     | unknown_2a    | `1000000` on 23400 Erebjork, else `0`                        |
| `+0x32` | f32     | unknown_2e    | `5.0` on 23400 Erebjork, else `0`                            |
| `+0x36` | bytes[12] | unknown_32    | All zero                                                     |
| `+0x42` | u16     | weather_color_table | `0` to `99`; `29` on 74 rows                           |
| `+0x44` | f32     | time          | `0` to `23.0`; `13.0` on 75 rows                             |
| `+0x48` | u16     | inter_weather_color_table | `99` on 89 rows; `0`, `2` or `10` on the others  |
| `+0x4A` | f32     | inter_time    | `0`, but `13.0` on 72 rows of client 1529                        |
| `+0x4E` | u8      | is_client     | `0` or `1` (78 rows)                                         |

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

| Offset  | Type    | Field         | Notes                                                        |
| ------- | ------- | ------------- | ------------------------------------------------------------ |
| `+0x00` | u16     | key | |
| `+0x02` | u8      | is_linked | |
| `+0x03` | u16     | character_key | |
| `+0x05` | u8      | weather_type | |
| `+0x06` | f32     | radius | |
| `+0x0A` | f32     | rain_amount | |
| `+0x0E` | f32     | cloud_rate | |
| `+0x12` | f32     | damage_max | |
| `+0x16` | f32     | damage_radius | |
| `+0x1A` | f32     | damage_radius_rate | |
| `+0x1E` | f32     | push_pull_speed | |
| `+0x22` | u32     | skill_key | |
| `+0x26` | u32     | skill_apply_rate | |
| `+0x2A` | u32     | unknown_2a | |
| `+0x2E` | f32     | unknown_2e | |
| `+0x32` | bytes[12] | unknown_32 | |
| `+0x3E` | u16     | weather_color_table | |
| `+0x40` | f32     | time | |
| `+0x44` | u16     | inter_weather_color_table | |
| `+0x46` | f32     | inter_time | |
| `+0x4A` | u8      | is_client | |

### Index Row (10 bytes)

| Offset  | Type | Field         | Notes                                                       |
| ------- | ---- | ------------- | ----------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Layout 3

Between `skill_apply_rate` and `weather_color_table` the row holds the f32
`wave_scale` where Layout 4 holds 20 bytes (`unknown_2a`, `unknown_2e`,
`unknown_32`). Only the Row differs from Layout 4. The index rows' `size` is
`57`.

### Row (59 bytes)

| Offset  | Type     | Field              | Notes                                                         |
| ------- | -------- | ------------------ | ------------------------------------------------------------- |
| `+0x00` | u16      | key                |                                                               |
| `+0x02` | u8       | is_linked          |                                                               |
| `+0x03` | u16      | character_key      |                                                               |
| `+0x05` | u8       | weather_type       |                                                               |
| `+0x06` | f32      | radius             |                                                               |
| `+0x0A` | f32      | rain_amount        |                                                               |
| `+0x0E` | f32      | cloud_rate         |                                                               |
| `+0x12` | f32      | damage_max         |                                                               |
| `+0x16` | f32      | damage_radius      |                                                               |
| `+0x1A` | f32      | damage_radius_rate |                                                               |
| `+0x1E` | f32      | push_pull_speed    |                                                               |
| `+0x22` | u32      | skill_key          |                                                               |
| `+0x26` | u32      | skill_apply_rate   |                                                               |
| `+0x2A` | f32      | wave_scale         | `0` on every row of every client. See Open Questions          |
| `+0x2E` | u16      | weather_color_table |                                                              |
| `+0x30` | f32      | time               |                                                               |
| `+0x34` | u16      | inter_weather_color_table |                                                        |
| `+0x36` | f32      | inter_time         |                                                               |
| `+0x3A` | u8       | is_client          |                                                               |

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

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::WeatherActorStaticStatus` lists `_key`, `_weatherApplyType`, `_weatherApplyRadius`, `_weatherRainAmount`, `_weatherCloudRate`, `_weatherDamageMax`, `_weatherDamageRadiusMax`, `_weatherDamageRadiusRate`, `_weatherPushPullSpeed`, `_weatherSkillKey` and `_weatherSkillApplyRate` in the order this row stores them from `+0x03`. The server-side `WeatherActor_Table` of a private server on client 519 holds 11 of the 101 actors (the storms, Sandstorm, Vell, Kzarka and the Margoria actors), and on all 11 its columns `Type`, `Radius`, `DamageMax`, `DamageRadius`, `DamageRadiusRate`, `SkillNo` and `SkillApplyRate` equal the fields named after them. Its `RainAmount` and `CloudRate` are the same values in millionths (`800000` for `0.8`), and `PushPullSpeed` is `0` like `push_pull_speed`.

`wave_scale`, `weather_color_table`, `time`, `inter_weather_color_table`,
`inter_time` and `is_client` follow the columns `WaveScale`,
`WeatherColorTable`, `Time`, `InterWeatherColorTable`, `InterTime` and
`isClient` of the `WeatherActor_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784. The 84 rows of the client 1784 file
match the sheet on all six columns. The game code of client 1784
reads them in this order.

`is_linked` is my name, no source has one. The sheet loader leaves the byte `0`, and
a later step sets it to `1` once it has found the character and the skill. The
file is written after that step.

## Open Questions

### Where wave_scale Went

Client 1790 has 20 bytes (`unknown_2a`, `unknown_2e`, `unknown_32`) in place of
the 4 bytes of `wave_scale`. The 84 rows of clients 1784 and 1790 are equal in
every other field, and `wave_scale` is `0` on every row of clients 1261 to 1784,
so no value shows which of the new bytes it is, or whether it is still there.
`unknown_2a` (`1000000`) and `unknown_2e` (`5.0`) are set only on 23400
Erebjork, the only actor of weather type `4`.
