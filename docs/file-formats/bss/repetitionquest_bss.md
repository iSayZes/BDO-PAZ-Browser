# `repetitionquest.bss` Format

## Purpose

Defines the repeatable-quest list: daily, weekly and contribution quests grouped under names such as `[Contribution] [Lv. 35] Calpheon City` or `[Throne of Edana] [Weekly] For the Throne`, each group named by LOC type 42, with a condition line per quest. 48 groups and 806 quest references on client 3458. All text sits in a string table at the end of the file (Korean group names, Korean condition lines, scripts).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes   | Records                           | Row bytes |
| ------ | -------------- | --------------------- | ------- | --------------------------------- | --------- |
| 1      | 1304 and later | `repetitionquest.bss` | 199,965 | 48 Group, 805 Quest Reference Row | 17        |

| Layout | File                  | Known              | Unknown    |
| ------ | --------------------- | ------------------ | ---------- |
| 1      | `repetitionquest.bss` | 199,965 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `7ecd2b0add90`  |
| 3561   | Layout 1             | `7ecd2b0add90`  |
| 3537   | Layout 1             | `7ecd2b0add90`  |
| 3483   | Layout 1             | `7ecd2b0add90`  |
| 3482   | Layout 1             | `7ecd2b0add90`  |
| 3474   | Layout 1             | `7ecd2b0add90`  |
| 3473   | Layout 1             | `7ecd2b0add90`  |
| 3464   | Layout 1             | `7ecd2b0add90`  |
| 3458   | Layout 1             | `7ecd2b0add90`  |
| 3454   | Layout 1             | `7ecd2b0add90`  |
| 3444   | Layout 1             | `7ecd2b0add90`  |
| 3435   | Layout 1             | `7ecd2b0add90`  |
| 3426   | Layout 1             | `7ecd2b0add90`  |
| 3418   | Layout 1             | `7ecd2b0add90`  |
| 3412   | Layout 1             | `7ecd2b0add90`  |
| 3402   | Layout 1             | `7ecd2b0add90`  |
| 3396   | Layout 1             | `7ecd2b0add90`  |
| 3387   | Layout 1             | `7ecd2b0add90`  |
| 3381   | Layout 1             | `7ecd2b0add90`  |
| 3373   | Layout 1             | `7ecd2b0add90`  |
| 3364   | Layout 1             | `7ecd2b0add90`  |
| 3356   | Layout 1             | `7ecd2b0add90`  |
| 3349   | Layout 1             | `7ecd2b0add90`  |
| 3342   | Layout 1             | `7ecd2b0add90`  |
| 3335   | Layout 1             | `7ecd2b0add90`  |
| 3326   | Layout 1             | `7ecd2b0add90`  |
| 3321   | Layout 1             | `7ecd2b0add90`  |
| 3314   | Layout 1             | `7ecd2b0add90`  |
| 3303   | Layout 1             | `7ecd2b0add90`  |
| 3302   | Layout 1             | `7ecd2b0add90`  |
| 3293   | Layout 1             | `7ecd2b0add90`  |
| 3283   | Layout 1             | `7ecd2b0add90`  |
| 3275   | Layout 1             | `7ecd2b0add90`  |
| 3267   | Layout 1             | `7ecd2b0add90`  |
| 3258   | Layout 1             | `7ecd2b0add90`  |
| 3251   | Layout 1             | `7ecd2b0add90`  |
| 3242   | Layout 1             | `7ecd2b0add90`  |
| 3235   | Layout 1             | `7ecd2b0add90`  |
| 3229   | Layout 1             | `7ecd2b0add90`  |
| 3212   | Layout 1             | `7ecd2b0add90`  |
| 3203   | Layout 1             | `7ecd2b0add90`  |
| 3193   | Layout 1             | `7ecd2b0add90`  |
| 3186   | Layout 1             | `7ecd2b0add90`  |
| 3177   | Layout 1             | `7ecd2b0add90`  |
| 3169   | Layout 1             | `7ecd2b0add90`  |
| 3158   | Layout 1             | `7ecd2b0add90`  |
| 3151   | Layout 1             | `7ecd2b0add90`  |
| 3144   | Layout 1             | `7ecd2b0add90`  |
| 3133   | Layout 1             | `7ecd2b0add90`  |
| 3125   | Layout 1             | `7ecd2b0add90`  |
| 3118   | Layout 1             | `7ecd2b0add90`  |
| 3111   | Layout 1             | `7ecd2b0add90`  |
| 3103   | Layout 1             | `7ecd2b0add90`  |
| 3095   | Layout 1             | `7ecd2b0add90`  |
| 3086   | Layout 1             | `7ecd2b0add90`  |
| 3072   | Layout 1             | `7ecd2b0add90`  |
| 3062   | Layout 1             | `7ecd2b0add90`  |
| 3052   | Layout 1             | `7ecd2b0add90`  |
| 3045   | Layout 1             | `7ecd2b0add90`  |
| 3037   | Layout 1             | `7ecd2b0add90`  |
| 3030   | Layout 1             | `7ecd2b0add90`  |
| 3021   | Layout 1             | `7ecd2b0add90`  |
| 3012   | Layout 1             | `7ecd2b0add90`  |
| 3002   | Layout 1             | `7ecd2b0add90`  |
| 2995   | Layout 1             | `7ecd2b0add90`  |
| 2987   | Layout 1             | `7ecd2b0add90`  |
| 2978   | Layout 1             | `7ecd2b0add90`  |
| 2970   | Layout 1             | `7ecd2b0add90`  |
| 2959   | Layout 1             | `7ecd2b0add90`  |
| 2951   | Layout 1             | `7ecd2b0add90`  |
| 2942   | Layout 1             | `7ecd2b0add90`  |
| 2935   | Layout 1             | `7ecd2b0add90`  |
| 2932   | Layout 1             | `7ecd2b0add90`  |
| 2923   | Layout 1             | `7ecd2b0add90`  |
| 2919   | Layout 1             | `7ecd2b0add90`  |
| 2907   | Layout 1             | `7ecd2b0add90`  |
| 2900   | Layout 1             | `7ecd2b0add90`  |
| 2891   | Layout 1             | `7ecd2b0add90`  |
| 2882   | Layout 1             | `7ecd2b0add90`  |
| 2872   | Layout 1             | `7ecd2b0add90`  |
| 2863   | Layout 1             | `7ecd2b0add90`  |
| 2855   | Layout 1             | `7ecd2b0add90`  |
| 2849   | Layout 1             | `7ecd2b0add90`  |
| 2844   | Layout 1             | `7ecd2b0add90`  |
| 2834   | Layout 1             | `7ecd2b0add90`  |
| 2825   | Layout 1             | `7ecd2b0add90`  |
| 2819   | Layout 1             | `7ecd2b0add90`  |
| 2811   | Layout 1             | `7ecd2b0add90`  |
| 2803   | Layout 1             | `7ecd2b0add90`  |
| 2794   | Layout 1             | `7ecd2b0add90`  |
| 2783   | Layout 1             | `7ecd2b0add90`  |
| 2774   | Layout 1             | `7ecd2b0add90`  |
| 2765   | Layout 1             | `7ecd2b0add90`  |
| 2756   | Layout 1             | `7ecd2b0add90`  |
| 2750   | Layout 1             | `7ecd2b0add90`  |
| 2743   | Layout 1             | `7ecd2b0add90`  |
| 2736   | Layout 1             | `7ecd2b0add90`  |
| 2726   | Layout 1             | `7ecd2b0add90`  |
| 2717   | Layout 1             | `7ecd2b0add90`  |
| 2709   | Layout 1             | `7ecd2b0add90`  |
| 2703   | Layout 1             | `7ecd2b0add90`  |
| 2695   | Layout 1             | `7ecd2b0add90`  |
| 2684   | Layout 1             | `7ecd2b0add90`  |
| 2672   | Layout 1             | `7ecd2b0add90`  |
| 2665   | Layout 1             | `7ecd2b0add90`  |
| 2657   | Layout 1             | `7ecd2b0add90`  |
| 2649   | Layout 1             | `7ecd2b0add90`  |
| 2644   | Layout 1             | `7ecd2b0add90`  |
| 2637   | Layout 1             | `7ecd2b0add90`  |
| 2629   | Layout 1             | `7ecd2b0add90`  |
| 2619   | Layout 1             | `7ecd2b0add90`  |
| 2612   | Layout 1             | `7ecd2b0add90`  |
| 2606   | Layout 1             | `7ecd2b0add90`  |
| 2602   | Layout 1             | `7ecd2b0add90`  |
| 2601   | Layout 1             | `7ecd2b0add90`  |
| 2592   | Layout 1             | `7ecd2b0add90`  |
| 2583   | Layout 1             | `7ecd2b0add90`  |
| 2575   | Layout 1             | `7ecd2b0add90`  |
| 2567   | Layout 1             | `7ecd2b0add90`  |
| 2560   | Layout 1             | `7ecd2b0add90`  |
| 2553   | Layout 1             | `7ecd2b0add90`  |
| 2545   | Layout 1             | `7ecd2b0add90`  |
| 2538   | Layout 1             | `7ecd2b0add90`  |
| 2529   | Layout 1             | `7ecd2b0add90`  |
| 2519   | Layout 1             | `7ecd2b0add90`  |
| 2513   | Layout 1             | `7ecd2b0add90`  |
| 2510   | Layout 1             | `7ecd2b0add90`  |
| 2507   | Layout 1             | `7ecd2b0add90`  |
| 2503   | Layout 1             | `7ecd2b0add90`  |
| 2498   | Layout 1             | `7ecd2b0add90`  |
| 2492   | Layout 1             | `7ecd2b0add90`  |
| 2487   | Layout 1             | `7ecd2b0add90`  |
| 2480   | Layout 1             | `7ecd2b0add90`  |
| 2474   | Layout 1             | `7ecd2b0add90`  |
| 2468   | Layout 1             | `7ecd2b0add90`  |
| 2460   | Layout 1             | `7ecd2b0add90`  |
| 2453   | Layout 1             | `7ecd2b0add90`  |
| 2444   | Layout 1             | `7ecd2b0add90`  |
| 2438   | Layout 1             | `7ecd2b0add90`  |
| 2434   | Layout 1             | `7ecd2b0add90`  |
| 2429   | Layout 1             | `7ecd2b0add90`  |
| 2421   | Layout 1             | `7ecd2b0add90`  |
| 2414   | Layout 1             | `7ecd2b0add90`  |
| 2407   | Layout 1             | `7ecd2b0add90`  |
| 2401   | Layout 1             | `7ecd2b0add90`  |
| 2397   | Layout 1             | `7ecd2b0add90`  |
| 2393   | Layout 1             | `7ecd2b0add90`  |
| 2384   | Layout 1             | `7ecd2b0add90`  |
| 2378   | Layout 1             | `7ecd2b0add90`  |
| 2372   | Layout 1             | `7ecd2b0add90`  |
| 2358   | Layout 1             | `7ecd2b0add90`  |
| 2352   | Layout 1             | `7ecd2b0add90`  |
| 2347   | Layout 1             | `7ecd2b0add90`  |
| 2343   | Layout 1             | `7ecd2b0add90`  |
| 2335   | Layout 1             | `7ecd2b0add90`  |
| 2327   | Layout 1             | `7ecd2b0add90`  |
| 2324   | Layout 1             | `7ecd2b0add90`  |
| 2319   | Layout 1             | `7ecd2b0add90`  |
| 2313   | Layout 1             | `7ecd2b0add90`  |
| 2308   | Layout 1             | `7ecd2b0add90`  |
| 2302   | Layout 1             | `7ecd2b0add90`  |
| 2295   | Layout 1             | `7ecd2b0add90`  |
| 2290   | Layout 1             | `7ecd2b0add90`  |
| 2284   | Layout 1             | `7ecd2b0add90`  |
| 2276   | Layout 1             | `7ecd2b0add90`  |
| 2269   | Layout 1             | `7ecd2b0add90`  |
| 2259   | Layout 1             | `7ecd2b0add90`  |
| 2250   | Layout 1             | `7ecd2b0add90`  |
| 2243   | Layout 1             | `7ecd2b0add90`  |
| 2235   | Layout 1             | `7ecd2b0add90`  |
| 2229   | Layout 1             | `7ecd2b0add90`  |
| 2224   | Layout 1             | `7ecd2b0add90`  |
| 2218   | Layout 1             | `7ecd2b0add90`  |
| 2215   | Layout 1             | `7ecd2b0add90`  |
| 2207   | Layout 1             | `7ecd2b0add90`  |
| 2203   | Layout 1             | `7ecd2b0add90`  |
| 2196   | Layout 1             | `7ecd2b0add90`  |
| 2192   | Layout 1             | `7ecd2b0add90`  |
| 2189   | Layout 1             | `7ecd2b0add90`  |
| 2183   | Layout 1             | `7ecd2b0add90`  |
| 2179   | Layout 1             | `7ecd2b0add90`  |
| 2171   | Layout 1             | `7ecd2b0add90`  |
| 2163   | Layout 1             | `7ecd2b0add90`  |
| 2156   | Layout 1             | `7ecd2b0add90`  |
| 2151   | Layout 1             | `7ecd2b0add90`  |
| 2147   | Layout 1             | `7ecd2b0add90`  |
| 2142   | Layout 1             | `7ecd2b0add90`  |
| 2138   | Layout 1             | `7ecd2b0add90`  |
| 2134   | Layout 1             | `7ecd2b0add90`  |
| 2130   | Layout 1             | `7ecd2b0add90`  |
| 2122   | Layout 1             | `7ecd2b0add90`  |
| 2107   | Layout 1             | `7ecd2b0add90`  |
| 2098   | Layout 1             | `7ecd2b0add90`  |
| 2089   | Layout 1             | `7ecd2b0add90`  |
| 2081   | Layout 1             | `7ecd2b0add90`  |
| 2073   | Layout 1             | `7ecd2b0add90`  |
| 2067   | Layout 1             | `7ecd2b0add90`  |
| 2063   | Layout 1             | `7ecd2b0add90`  |
| 2059   | Layout 1             | `7ecd2b0add90`  |
| 2052   | Layout 1             | `7ecd2b0add90`  |
| 2044   | Layout 1             | `7ecd2b0add90`  |
| 2039   | Layout 1             | `7ecd2b0add90`  |
| 2032   | Layout 1             | `7ecd2b0add90`  |
| 2025   | Layout 1             | `7ecd2b0add90`  |
| 2011   | Layout 1             | `7ecd2b0add90`  |
| 2005   | Layout 1             | `7ecd2b0add90`  |
| 2000   | Layout 1             | `7ecd2b0add90`  |
| 1996   | Layout 1             | `7ecd2b0add90`  |
| 1991   | Layout 1             | `7ecd2b0add90`  |
| 1985   | Layout 1             | `7ecd2b0add90`  |
| 1980   | Layout 1             | `7ecd2b0add90`  |
| 1969   | Layout 1             | `7ecd2b0add90`  |
| 1964   | Layout 1             | `7ecd2b0add90`  |
| 1958   | Layout 1             | `7ecd2b0add90`  |
| 1950   | Layout 1             | `7ecd2b0add90`  |
| 1945   | Layout 1             | `7ecd2b0add90`  |
| 1937   | Layout 1             | `7ecd2b0add90`  |
| 1933   | Layout 1             | `7ecd2b0add90`  |
| 1927   | Layout 1             | `7ecd2b0add90`  |
| 1921   | Layout 1             | `7ecd2b0add90`  |
| 1914   | Layout 1             | `7ecd2b0add90`  |
| 1908   | Layout 1             | `7ecd2b0add90`  |
| 1897   | Layout 1             | `7ecd2b0add90`  |
| 1892   | Layout 1             | `7ecd2b0add90`  |
| 1886   | Layout 1             | `7ecd2b0add90`  |
| 1881   | Layout 1             | `7ecd2b0add90`  |
| 1871   | Layout 1             | `7ecd2b0add90`  |
| 1866   | Layout 1             | `7ecd2b0add90`  |
| 1862   | Layout 1             | `7ecd2b0add90`  |
| 1854   | Layout 1             | `7ecd2b0add90`  |
| 1846   | Layout 1             | `7ecd2b0add90`  |
| 1838   | Layout 1             | `7ecd2b0add90`  |
| 1832   | Layout 1             | `7ecd2b0add90`  |
| 1826   | Layout 1             | `7ecd2b0add90`  |
| 1822   | Layout 1             | `7ecd2b0add90`  |
| 1818   | Layout 1             | `7ecd2b0add90`  |
| 1804   | Layout 1             | `7ecd2b0add90`  |
| 1794   | Layout 1             | `7ecd2b0add90`  |
| 1790   | Layout 1             | `7ecd2b0add90`  |
| 1784   | Layout 1             | `7ecd2b0add90`  |
| 1774   | Layout 1             | `7ecd2b0add90`  |
| 1771   | Layout 1             | `7ecd2b0add90`  |
| 1762   | Layout 1             | `7ecd2b0add90`  |
| 1759   | Layout 1             | `7ecd2b0add90`  |
| 1754   | Layout 1             | `7ecd2b0add90`  |
| 1749   | Layout 1             | `7ecd2b0add90`  |
| 1743   | Layout 1             | `7ecd2b0add90`  |
| 1737   | Layout 1             | `7ecd2b0add90`  |
| 1731   | Layout 1             | `7ecd2b0add90`  |
| 1725   | Layout 1             | `7ecd2b0add90`  |
| 1717   | Layout 1             | `7ecd2b0add90`  |
| 1710   | Layout 1             | `7ecd2b0add90`  |
| 1704   | Layout 1             | `7ecd2b0add90`  |
| 1698   | Layout 1             | `7ecd2b0add90`  |
| 1690   | Layout 1             | `7ecd2b0add90`  |
| 1685   | Layout 1             | `7ecd2b0add90`  |
| 1680   | Layout 1             | `7ecd2b0add90`  |
| 1674   | Layout 1             | `7ecd2b0add90`  |
| 1668   | Layout 1             | `7ecd2b0add90`  |
| 1659   | Layout 1             | `7ecd2b0add90`  |
| 1649   | Layout 1             | `7ecd2b0add90`  |
| 1642   | Layout 1             | `7ecd2b0add90`  |
| 1636   | Layout 1             | `7ecd2b0add90`  |
| 1628   | Layout 1             | `7ecd2b0add90`  |
| 1622   | Layout 1             | `7ecd2b0add90`  |
| 1614   | Layout 1             | `7ecd2b0add90`  |
| 1608   | Layout 1             | `7ecd2b0add90`  |
| 1602   | Layout 1             | `7ecd2b0add90`  |
| 1598   | Layout 1             | `7ecd2b0add90`  |
| 1594   | Layout 1             | `7ecd2b0add90`  |
| 1590   | Layout 1             | `7ecd2b0add90`  |
| 1587   | Layout 1             | `7ecd2b0add90`  |
| 1584   | Layout 1             | `7ecd2b0add90`  |
| 1579   | Layout 1             | `7ecd2b0add90`  |
| 1572   | Layout 1             | `7ecd2b0add90`  |
| 1565   | Layout 1             | `7ecd2b0add90`  |
| 1559   | Layout 1             | `7ecd2b0add90`  |
| 1554   | Layout 1             | `7ecd2b0add90`  |
| 1547   | Layout 1             | `7ecd2b0add90`  |
| 1537   | Layout 1             | `7ecd2b0add90`  |
| 1529   | Layout 1             | `7ecd2b0add90`  |
| 1524   | Layout 1             | `7ecd2b0add90`  |
| 1519   | Layout 1             | `7ecd2b0add90`  |
| 1509   | Layout 1             | `7ecd2b0add90`  |
| 1506   | Layout 1             | `7ecd2b0add90`  |
| 1504   | Layout 1             | `7ecd2b0add90`  |
| 1500   | Layout 1             | `7ecd2b0add90`  |
| 1493   | Layout 1             | `7ecd2b0add90`  |
| 1489   | Layout 1             | `7ecd2b0add90`  |
| 1485   | Layout 1             | `7ecd2b0add90`  |
| 1481   | Layout 1             | `7ecd2b0add90`  |
| 1474   | Layout 1             | `7ecd2b0add90`  |
| 1466   | Layout 1             | `7ecd2b0add90`  |
| 1462   | Layout 1             | `7ecd2b0add90`  |
| 1459   | Layout 1             | `7ecd2b0add90`  |
| 1453   | Layout 1             | `7ecd2b0add90`  |
| 1450   | Layout 1             | `7ecd2b0add90`  |
| 1445   | Layout 1             | `7ecd2b0add90`  |
| 1439   | Layout 1             | `7ecd2b0add90`  |
| 1433   | Layout 1             | `7ecd2b0add90`  |
| 1430   | Layout 1             | `7ecd2b0add90`  |
| 1426   | Layout 1             | `7ecd2b0add90`  |
| 1421   | Layout 1             | `7ecd2b0add90`  |
| 1417   | Layout 1             | `7ecd2b0add90`  |
| 1416   | Layout 1             | `7ecd2b0add90`  |
| 1409   | Layout 1             | `7ecd2b0add90`  |
| 1405   | Layout 1             | `7ecd2b0add90`  |
| 1401   | Layout 1             | `7ecd2b0add90`  |
| 1396   | Layout 1             | `7ecd2b0add90`  |
| 1391   | Layout 1             | `7ecd2b0add90`  |
| 1390   | Layout 1             | `7ecd2b0add90`  |
| 1386   | Layout 1             | `7ecd2b0add90`  |
| 1381   | Layout 1             | `7ecd2b0add90`  |
| 1379   | Layout 1             | `7ecd2b0add90`  |
| 1372   | Layout 1             | `7ecd2b0add90`  |
| 1366   | Layout 1             | `7ecd2b0add90`  |
| 1364   | Layout 1             | `7ecd2b0add90`  |
| 1363   | Layout 1             | `7ecd2b0add90`  |
| 1360   | Layout 1             | `7ecd2b0add90`  |
| 1358   | Layout 1             | `7ecd2b0add90`  |
| 1355   | Layout 1             | `7ecd2b0add90`  |
| 1351   | Layout 1             | `7ecd2b0add90`  |
| 1348   | Layout 1             | `7ecd2b0add90`  |
| 1346   | Layout 1             | `7ecd2b0add90`  |
| 1341   | Layout 1             | `7ecd2b0add90`  |
| 1340   | Layout 1             | `7ecd2b0add90`  |
| 1338   | Layout 1             | `7ecd2b0add90`  |
| 1335   | Layout 1             | `7ecd2b0add90`  |
| 1333   | Layout 1             | `7ecd2b0add90`  |
| 1329   | Layout 1             | `7ecd2b0add90`  |
| 1327   | Layout 1             | `7ecd2b0add90`  |
| 1324   | Layout 1             | `7ecd2b0add90`  |
| 1321   | Layout 1             | `7ecd2b0add90`  |
| 1319   | Layout 1             | `7ecd2b0add90`  |
| 1318   | Layout 1             | `7ecd2b0add90`  |
| 1316   | Layout 1             | `7ecd2b0add90`  |
| 1313   | Layout 1             | `7ecd2b0add90`  |
| 1311   | Layout 1             | `7ecd2b0add90`  |
| 1309   | Layout 1             | `7ecd2b0add90`  |
| 1304   | Layout 1             | `7ecd2b0add90`  |
| 1292   | No documented layout | `7ecd2b0add90`  |
| 1286   | No documented layout | `7ecd2b0add90`  |
| 1280   | No documented layout | `7ecd2b0add90`  |
| 1276   | No documented layout | `7ecd2b0add90`  |
| 1267   | No documented layout | `7ecd2b0add90`  |
| 1261   | No documented layout | `7ecd2b0add90`  |
| 1256   | No documented layout | `7ecd2b0add90`  |
| 1250   | No documented layout | `7ecd2b0add90`  |
| 1246   | No documented layout | `7ecd2b0add90`  |
| 1239   | No documented layout | `7ecd2b0add90`  |
| 1230   | No documented layout | `7ecd2b0add90`  |
| 1226   | No documented layout | `7ecd2b0add90`  |
| 1220   | No documented layout | `7ecd2b0add90`  |
| 1217   | No documented layout | `7ecd2b0add90`  |
| 1211   | No documented layout | `7ecd2b0add90`  |
| 1210   | No documented layout | `7ecd2b0add90`  |
| 1208   | No documented layout | `7ecd2b0add90`  |
| 1203   | No documented layout | `7ecd2b0add90`  |
| 1197   | No documented layout | `7ecd2b0add90`  |
| 1194   | No documented layout | `7ecd2b0add90`  |
| 1192   | No documented layout | `7ecd2b0add90`  |
| 1187   | No documented layout | `7ecd2b0add90`  |
| 1183   | No documented layout | `7ecd2b0add90`  |
| 1177   | No documented layout | `7ecd2b0add90`  |
| 1173   | No documented layout | `7ecd2b0add90`  |
| 1167   | No documented layout | `7ecd2b0add90`  |
| 1164   | No documented layout | `7ecd2b0add90`  |
| 1156   | No documented layout | `7ecd2b0add90`  |
| 1149   | No documented layout | `7ecd2b0add90`  |
| 1144   | No documented layout | `7ecd2b0add90`  |
| 1137   | No documented layout | `7ecd2b0add90`  |
| 1132   | No documented layout | `7ecd2b0add90`  |
| 1127   | No documented layout | `7ecd2b0add90`  |
| 1122   | No documented layout | `7ecd2b0add90`  |
| 1118   | No documented layout | `7ecd2b0add90`  |
| 1114   | No documented layout | `7ecd2b0add90`  |
| 1109   | No documented layout | `7ecd2b0add90`  |
| 1102   | No documented layout | `7ecd2b0add90`  |
| 1096   | No documented layout | `7ecd2b0add90`  |
| 1088   | No documented layout | `7ecd2b0add90`  |
| 1081   | No documented layout | `7ecd2b0add90`  |
| 1076   | No documented layout | `7ecd2b0add90`  |
| 1069   | No documented layout | `7ecd2b0add90`  |
| 1064   | No documented layout | `7ecd2b0add90`  |
| 1058   | No documented layout | `7ecd2b0add90`  |
| 1051   | No documented layout | `7ecd2b0add90`  |
| 1044   | No documented layout | `7ecd2b0add90`  |
| 1036   | No documented layout | `7ecd2b0add90`  |
| 1026   | No documented layout | `7ecd2b0add90`  |
| 1016   | No documented layout | `7ecd2b0add90`  |
| 1009   | No documented layout | `7ecd2b0add90`  |
| 1005   | No documented layout | `7ecd2b0add90`  |
| 1000   | No documented layout | `7ecd2b0add90`  |
| 998    | No documented layout | `7ecd2b0add90`  |
| 990    | No documented layout | `7ecd2b0add90`  |
| 979    | No documented layout | `7ecd2b0add90`  |
| 972    | No documented layout | `7ecd2b0add90`  |
| 963    | No documented layout | `7ecd2b0add90`  |
| 955    | No documented layout | `7ecd2b0add90`  |
| 946    | No documented layout | `7ecd2b0add90`  |
| 938    | No documented layout | `7ecd2b0add90`  |
| 927    | No documented layout | `7ecd2b0add90`  |
| 911    | No documented layout | `7ecd2b0add90`  |
| 904    | No documented layout | `7ecd2b0add90`  |
| 899    | No documented layout | `7ecd2b0add90`  |
| 894    | No documented layout | `7ecd2b0add90`  |
| 885    | No documented layout | `7ecd2b0add90`  |
| 879    | No documented layout | `7ecd2b0add90`  |
| 872    | No documented layout | `7ecd2b0add90`  |
| 864    | No documented layout | `7ecd2b0add90`  |
| 855    | No documented layout | `7ecd2b0add90`  |
| 853    | No documented layout | `7ecd2b0add90`  |
| 845    | No documented layout | `7ecd2b0add90`  |
| 837    | No documented layout | `7ecd2b0add90`  |
| 829    | No documented layout | `7ecd2b0add90`  |
| 822    | No documented layout | `7ecd2b0add90`  |
| 814    | No documented layout | `7ecd2b0add90`  |
| 805    | No documented layout | `7ecd2b0add90`  |
| 794    | No documented layout | `7ecd2b0add90`  |
| 787    | No documented layout | `7ecd2b0add90`  |
| 780    | No documented layout | `7ecd2b0add90`  |
| 771    | No documented layout | `7ecd2b0add90`  |
| 760    | No documented layout | `7ecd2b0add90`  |
| 748    | No documented layout | `7ecd2b0add90`  |
| 741    | No documented layout | `7ecd2b0add90`  |
| 736    | No documented layout | `7ecd2b0add90`  |
| 731    | No documented layout | `7ecd2b0add90`  |
| 723    | No documented layout | `7ecd2b0add90`  |
| 711    | No documented layout | `7ecd2b0add90`  |
| 707    | No documented layout | `7ecd2b0add90`  |
| 697    | No documented layout | `7ecd2b0add90`  |
| 689    | No documented layout | `7ecd2b0add90`  |
| 683    | No documented layout | `7ecd2b0add90`  |
| 678    | No documented layout | `7ecd2b0add90`  |
| 670    | No documented layout | `7ecd2b0add90`  |
| 661    | No documented layout | `7ecd2b0add90`  |
| 656    | No documented layout | `7ecd2b0add90`  |
| 652    | No documented layout | `7ecd2b0add90`  |
| 643    | No documented layout | `7ecd2b0add90`  |
| 637    | No documented layout | `7ecd2b0add90`  |
| 630    | No documented layout | `7ecd2b0add90`  |
| 627    | No documented layout | `7ecd2b0add90`  |
| 621    | No documented layout | `7ecd2b0add90`  |
| 617    | No documented layout | `7ecd2b0add90`  |
| 615    | No documented layout | `7ecd2b0add90`  |
| 606    | No documented layout | `7ecd2b0add90`  |
| 599    | No documented layout | `7ecd2b0add90`  |
| 592    | No documented layout | `7ecd2b0add90`  |
| 586    | No documented layout | `7ecd2b0add90`  |
| 577    | No documented layout | `7ecd2b0add90`  |
| 569    | No documented layout | `7ecd2b0add90`  |
| 561    | No documented layout | `7ecd2b0add90`  |
| 554    | No documented layout | `7ecd2b0add90`  |
| 542    | No documented layout | `7ecd2b0add90`  |
| 532    | No documented layout | `7ecd2b0add90`  |
| 531    | No documented layout | `7ecd2b0add90`  |
| 526    | No documented layout | `7ecd2b0add90`  |
| 521    | No documented layout | `7ecd2b0add90`  |
| 517    | No documented layout | `7ecd2b0add90`  |
| 510    | No documented layout | `7ecd2b0add90`  |
| 508    | No documented layout | `7ecd2b0add90`  |
| 504    | No documented layout | `7ecd2b0add90`  |
| 497    | No documented layout | `7ecd2b0add90`  |
| 491    | No documented layout | `7ecd2b0add90`  |
| 485    | No documented layout | `7ecd2b0add90`  |
| 478    | No documented layout | `7ecd2b0add90`  |
| 472    | No documented layout | `7ecd2b0add90`  |
| 466    | No documented layout | `7ecd2b0add90`  |
| 457    | No documented layout | `7ecd2b0add90`  |
| 452    | No documented layout | `7ecd2b0add90`  |
| 449    | No documented layout | `7ecd2b0add90`  |
| 435    | No documented layout | `7ecd2b0add90`  |

<!-- versions:end -->

## Observed Values

Same layout as [`newquest.bss`](newquest_bss.md), the layout reference: an 8-byte `PABR` header with a group count; per group an 11-byte header, 17-byte quest reference rows and a 12-byte trailer; a string table; an 8-byte file trailer. One handler reads all four quest lists. Values seen on client 3458:

| Field                                  | Observed                                              |
| -------------------------------------- | ----------------------------------------------------- |
| `group_count`                          | `48`                                                  |
| First group                            | key `51`, `10` rows                                   |
| Group header `group_type`              | `0` on every group                                    |
| Group trailer start / end index        | Index `31`, the empty string: no event period         |
| Row `is_sub_quest`                       | `0` on every row                                      |
| Row `hide_conditions_index`                   | Empty string on 678 rows, a script on 128             |
| Row `visible_conditions_index`                   | Empty string on 517 rows, a script on 289             |
| String table                           | `633` strings; `string_count` at `0x000039DE`         |

The empty string sits at index `31` here, so the script fields read `31` on most rows. The scripts check other quests of a weekly set (`clearquest(9108,2);<or>clearquest(9108,3);...`), life skill levels (`getLifeLevel(6)>80;`), content groups and random rolls (`checkRandom`); see String Table in the `newquest.bss` doc for the two script roles.

```text
packed_quest_id = (quest_id << 16) | quest_chain_id
```

## Localization

LOC type `42` holds the English text of this list, keyed by the group's `group_key`:

| Key                                                               | Text                                                 |
| ----------------------------------------------------------------- | ---------------------------------------------------- |
| `str_id1 = group_key`, `str_id4 = 0`                              | Group name, e.g. key 51 `[Throne of Edana] [Weekly] For the Throne` |
| `str_id1 = packed_quest_id`, `str_id2 = group_key`, `str_id4 = 1` | The quest's condition line, e.g. `<PAColor0xfff3d900>from 350 AP & 427 DP <PAOldColor>via the <PAColor0xfff3d900>Throne of Aetherion<PAOldColor> ...` |

On client 3458 all 48 groups have a name (type 42 has 54, keys 1 to 54, so some belong to groups no longer in the file) and all 806 rows have a condition line. Condition lines carry `<PAColor>` tags (all but 1); group names do not. The string table holds the Korean source of both, which the handler shows where LOC has no row.

## Notes

- Decompressed size is `200,069` bytes on client 3458.
- One quest sits in two groups, with a condition line under each key: quest 4500 / 131 is in key 3 (`[Contribution] [Lv. 52] Mediah`) and key 45 (`Monster Zone Info`).

## Open Questions

### Shared Fields

What `group_type` selects is open for all four lists; see the Open Questions of [`newquest.bss`](newquest_bss.md).
