# `servant.bss` Format

## Purpose

Base data of the servants (horses, donkeys, camels, elephants, wagons,
boats, ships, the camping tent): one record per servant character with its
Korean dev name, servant kind, tier, grade, coat colors, breeding count,
lifespan, price, the vehicle skills it starts with or can keep, and the
mix and breeding flags. On client 3474 the file has 419 records. The level
stats live in [servantexperience.dbss](../dbss/servantexperience_dbss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes  | Records        | Row bytes                 |
| ------ | -------------- | -------------------- | ------ | -------------- | ------------------------- |
| 3      | 3561 and later | `servant.bss`        | 47,777 | 427 Row        | 88 to 169, 112 on average |
| 2      | 2794 to 3537   | `servant.bss`        | 45,128 | 419 Row        | 84 to 165, 108 on average |
| 1      | 1421 to 2783   | `servant.dbss`       | 40,590 | 384 Row        | 84 to 165, 106 on average |
| 1      | 1421 to 2783   | `servantoffset.dbss` | 3,844  | 384 Offset Row | 10                        |

| Layout | File                 | Known            | Unknown        |
| ------ | -------------------- | ---------------- | -------------- |
| 3      | `servant.bss`        | 45,642 B (95.5%) | 2,135 B (4.5%) |
| 2      | `servant.bss`        | 43,033 B (95.4%) | 2,095 B (4.6%) |
| 1      | `servant.dbss`       | 38,670 B (95.3%) | 1,920 B (4.7%) |
| 1      | `servantoffset.dbss` | 3,844 B (100.0%) | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `e9e46a20ee38`  |
| 3561   | Layout 3             | `e9e46a20ee38`  |
| 3537   | Layout 2             | `e9e46a20ee38`  |
| 3483   | Layout 2             | `e9e46a20ee38`  |
| 3482   | Layout 2             | `e9e46a20ee38`  |
| 3474   | Layout 2             | `e9e46a20ee38`  |
| 3473   | Layout 2             | `e9e46a20ee38`  |
| 3464   | Layout 2             | `e9e46a20ee38`  |
| 3458   | Layout 2             | `e9e46a20ee38`  |
| 3454   | Layout 2             | `e9e46a20ee38`  |
| 3444   | Layout 2             | `e9e46a20ee38`  |
| 3435   | Layout 2             | `e9e46a20ee38`  |
| 3426   | Layout 2             | `e9e46a20ee38`  |
| 3418   | Layout 2             | `e9e46a20ee38`  |
| 3412   | Layout 2             | `e9e46a20ee38`  |
| 3402   | Layout 2             | `e9e46a20ee38`  |
| 3396   | Layout 2             | `e9e46a20ee38`  |
| 3387   | Layout 2             | `e9e46a20ee38`  |
| 3381   | Layout 2             | `e9e46a20ee38`  |
| 3373   | Layout 2             | `e9e46a20ee38`  |
| 3364   | Layout 2             | `e9e46a20ee38`  |
| 3356   | Layout 2             | `e9e46a20ee38`  |
| 3349   | Layout 2             | `e9e46a20ee38`  |
| 3342   | Layout 2             | `e9e46a20ee38`  |
| 3335   | Layout 2             | `e9e46a20ee38`  |
| 3326   | Layout 2             | `e9e46a20ee38`  |
| 3321   | Layout 2             | `e9e46a20ee38`  |
| 3314   | Layout 2             | `e9e46a20ee38`  |
| 3303   | Layout 2             | `e9e46a20ee38`  |
| 3302   | Layout 2             | `e9e46a20ee38`  |
| 3293   | Layout 2             | `e9e46a20ee38`  |
| 3283   | Layout 2             | `e9e46a20ee38`  |
| 3275   | Layout 2             | `e9e46a20ee38`  |
| 3267   | Layout 2             | `e9e46a20ee38`  |
| 3258   | Layout 2             | `e9e46a20ee38`  |
| 3251   | Layout 2             | `e9e46a20ee38`  |
| 3242   | Layout 2             | `e9e46a20ee38`  |
| 3235   | Layout 2             | `e9e46a20ee38`  |
| 3229   | Layout 2             | `e9e46a20ee38`  |
| 3212   | Layout 2             | `e9e46a20ee38`  |
| 3203   | Layout 2             | `e9e46a20ee38`  |
| 3193   | Layout 2             | `e9e46a20ee38`  |
| 3186   | Layout 2             | `e9e46a20ee38`  |
| 3177   | Layout 2             | `e9e46a20ee38`  |
| 3169   | Layout 2             | `e9e46a20ee38`  |
| 3158   | Layout 2             | `e9e46a20ee38`  |
| 3151   | Layout 2             | `e9e46a20ee38`  |
| 3144   | Layout 2             | `e9e46a20ee38`  |
| 3133   | Layout 2             | `e9e46a20ee38`  |
| 3125   | Layout 2             | `e9e46a20ee38`  |
| 3118   | Layout 2             | `e9e46a20ee38`  |
| 3111   | Layout 2             | `e9e46a20ee38`  |
| 3103   | Layout 2             | `e9e46a20ee38`  |
| 3095   | Layout 2             | `e9e46a20ee38`  |
| 3086   | Layout 2             | `e9e46a20ee38`  |
| 3072   | Layout 2             | `e9e46a20ee38`  |
| 3062   | Layout 2             | `e9e46a20ee38`  |
| 3052   | Layout 2             | `e9e46a20ee38`  |
| 3045   | Layout 2             | `e9e46a20ee38`  |
| 3037   | Layout 2             | `e9e46a20ee38`  |
| 3030   | Layout 2             | `e9e46a20ee38`  |
| 3021   | Layout 2             | `e9e46a20ee38`  |
| 3012   | Layout 2             | `e9e46a20ee38`  |
| 3002   | Layout 2             | `e9e46a20ee38`  |
| 2995   | Layout 2             | `e9e46a20ee38`  |
| 2987   | Layout 2             | `e9e46a20ee38`  |
| 2978   | Layout 2             | `e9e46a20ee38`  |
| 2970   | Layout 2             | `e9e46a20ee38`  |
| 2959   | Layout 2             | `e9e46a20ee38`  |
| 2951   | Layout 2             | `e9e46a20ee38`  |
| 2942   | Layout 2             | `e9e46a20ee38`  |
| 2935   | Layout 2             | `e9e46a20ee38`  |
| 2932   | Layout 2             | `e9e46a20ee38`  |
| 2923   | Layout 2             | `e9e46a20ee38`  |
| 2919   | Layout 2             | `e9e46a20ee38`  |
| 2907   | Layout 2             | `e9e46a20ee38`  |
| 2900   | Layout 2             | `e9e46a20ee38`  |
| 2891   | Layout 2             | `e9e46a20ee38`  |
| 2882   | Layout 2             | `e9e46a20ee38`  |
| 2872   | Layout 2             | `e9e46a20ee38`  |
| 2863   | Layout 2             | `e9e46a20ee38`  |
| 2855   | Layout 2             | `e9e46a20ee38`  |
| 2849   | Layout 2             | `e9e46a20ee38`  |
| 2844   | Layout 2             | `e9e46a20ee38`  |
| 2834   | Layout 2             | `e9e46a20ee38`  |
| 2825   | Layout 2             | `e9e46a20ee38`  |
| 2819   | Layout 2             | `e9e46a20ee38`  |
| 2811   | Layout 2             | `e9e46a20ee38`  |
| 2803   | Layout 2             | `e9e46a20ee38`  |
| 2794   | Layout 2             | `e9e46a20ee38`  |
| 2783   | Layout 1             | `e9e46a20ee38`  |
| 2774   | Layout 1             | `e9e46a20ee38`  |
| 2765   | Layout 1             | `e9e46a20ee38`  |
| 2756   | Layout 1             | `e9e46a20ee38`  |
| 2750   | Layout 1             | `e9e46a20ee38`  |
| 2743   | Layout 1             | `e9e46a20ee38`  |
| 2736   | Layout 1             | `e9e46a20ee38`  |
| 2726   | Layout 1             | `e9e46a20ee38`  |
| 2717   | Layout 1             | `e9e46a20ee38`  |
| 2709   | Layout 1             | `e9e46a20ee38`  |
| 2703   | Layout 1             | `e9e46a20ee38`  |
| 2695   | Layout 1             | `e9e46a20ee38`  |
| 2684   | Layout 1             | `e9e46a20ee38`  |
| 2672   | Layout 1             | `e9e46a20ee38`  |
| 2665   | Layout 1             | `e9e46a20ee38`  |
| 2657   | Layout 1             | `e9e46a20ee38`  |
| 2649   | Layout 1             | `e9e46a20ee38`  |
| 2644   | Layout 1             | `e9e46a20ee38`  |
| 2637   | Layout 1             | `e9e46a20ee38`  |
| 2629   | Layout 1             | `e9e46a20ee38`  |
| 2619   | Layout 1             | `e9e46a20ee38`  |
| 2612   | Layout 1             | `e9e46a20ee38`  |
| 2606   | Layout 1             | `e9e46a20ee38`  |
| 2602   | Layout 1             | `e9e46a20ee38`  |
| 2601   | Layout 1             | `e9e46a20ee38`  |
| 2592   | Layout 1             | `e9e46a20ee38`  |
| 2583   | Layout 1             | `e9e46a20ee38`  |
| 2575   | Layout 1             | `e9e46a20ee38`  |
| 2567   | Layout 1             | `e9e46a20ee38`  |
| 2560   | Layout 1             | `e9e46a20ee38`  |
| 2553   | Layout 1             | `e9e46a20ee38`  |
| 2545   | Layout 1             | `e9e46a20ee38`  |
| 2538   | Layout 1             | `e9e46a20ee38`  |
| 2529   | Layout 1             | `e9e46a20ee38`  |
| 2519   | Layout 1             | `e9e46a20ee38`  |
| 2513   | Layout 1             | `e9e46a20ee38`  |
| 2510   | Layout 1             | `e9e46a20ee38`  |
| 2507   | Layout 1             | `e9e46a20ee38`  |
| 2503   | Layout 1             | `e9e46a20ee38`  |
| 2498   | Layout 1             | `e9e46a20ee38`  |
| 2492   | Layout 1             | `e9e46a20ee38`  |
| 2487   | Layout 1             | `e9e46a20ee38`  |
| 2480   | Layout 1             | `e9e46a20ee38`  |
| 2474   | Layout 1             | `e9e46a20ee38`  |
| 2468   | Layout 1             | `e9e46a20ee38`  |
| 2460   | Layout 1             | `e9e46a20ee38`  |
| 2453   | Layout 1             | `e9e46a20ee38`  |
| 2444   | Layout 1             | `e9e46a20ee38`  |
| 2438   | Layout 1             | `e9e46a20ee38`  |
| 2434   | Layout 1             | `e9e46a20ee38`  |
| 2429   | Layout 1             | `e9e46a20ee38`  |
| 2421   | Layout 1             | `e9e46a20ee38`  |
| 2414   | Layout 1             | `e9e46a20ee38`  |
| 2407   | Layout 1             | `e9e46a20ee38`  |
| 2401   | Layout 1             | `e9e46a20ee38`  |
| 2397   | Layout 1             | `e9e46a20ee38`  |
| 2393   | Layout 1             | `e9e46a20ee38`  |
| 2384   | Layout 1             | `e9e46a20ee38`  |
| 2378   | Layout 1             | `e9e46a20ee38`  |
| 2372   | Layout 1             | `e9e46a20ee38`  |
| 2358   | Layout 1             | `e9e46a20ee38`  |
| 2352   | Layout 1             | `e9e46a20ee38`  |
| 2347   | Layout 1             | `e9e46a20ee38`  |
| 2343   | Layout 1             | `e9e46a20ee38`  |
| 2335   | Layout 1             | `e9e46a20ee38`  |
| 2327   | Layout 1             | `e9e46a20ee38`  |
| 2324   | Layout 1             | `e9e46a20ee38`  |
| 2319   | Layout 1             | `e9e46a20ee38`  |
| 2313   | Layout 1             | `e9e46a20ee38`  |
| 2308   | Layout 1             | `e9e46a20ee38`  |
| 2302   | Layout 1             | `e9e46a20ee38`  |
| 2295   | Layout 1             | `e9e46a20ee38`  |
| 2290   | Layout 1             | `e9e46a20ee38`  |
| 2284   | Layout 1             | `e9e46a20ee38`  |
| 2276   | Layout 1             | `e9e46a20ee38`  |
| 2269   | Layout 1             | `e9e46a20ee38`  |
| 2259   | Layout 1             | `e9e46a20ee38`  |
| 2250   | Layout 1             | `e9e46a20ee38`  |
| 2243   | Layout 1             | `e9e46a20ee38`  |
| 2235   | Layout 1             | `e9e46a20ee38`  |
| 2229   | Layout 1             | `e9e46a20ee38`  |
| 2224   | Layout 1             | `e9e46a20ee38`  |
| 2218   | Layout 1             | `e9e46a20ee38`  |
| 2215   | Layout 1             | `e9e46a20ee38`  |
| 2207   | Layout 1             | `e9e46a20ee38`  |
| 2203   | Layout 1             | `e9e46a20ee38`  |
| 2196   | Layout 1             | `e9e46a20ee38`  |
| 2192   | Layout 1             | `e9e46a20ee38`  |
| 2189   | Layout 1             | `e9e46a20ee38`  |
| 2183   | Layout 1             | `e9e46a20ee38`  |
| 2179   | Layout 1             | `e9e46a20ee38`  |
| 2171   | Layout 1             | `e9e46a20ee38`  |
| 2163   | Layout 1             | `e9e46a20ee38`  |
| 2156   | Layout 1             | `e9e46a20ee38`  |
| 2151   | Layout 1             | `e9e46a20ee38`  |
| 2147   | Layout 1             | `e9e46a20ee38`  |
| 2142   | Layout 1             | `e9e46a20ee38`  |
| 2138   | Layout 1             | `e9e46a20ee38`  |
| 2134   | Layout 1             | `e9e46a20ee38`  |
| 2130   | Layout 1             | `e9e46a20ee38`  |
| 2122   | Layout 1             | `e9e46a20ee38`  |
| 2107   | Layout 1             | `e9e46a20ee38`  |
| 2098   | Layout 1             | `e9e46a20ee38`  |
| 2089   | Layout 1             | `e9e46a20ee38`  |
| 2081   | Layout 1             | `e9e46a20ee38`  |
| 2073   | Layout 1             | `e9e46a20ee38`  |
| 2067   | Layout 1             | `e9e46a20ee38`  |
| 2063   | Layout 1             | `e9e46a20ee38`  |
| 2059   | Layout 1             | `e9e46a20ee38`  |
| 2052   | Layout 1             | `e9e46a20ee38`  |
| 2044   | Layout 1             | `e9e46a20ee38`  |
| 2039   | Layout 1             | `e9e46a20ee38`  |
| 2032   | Layout 1             | `e9e46a20ee38`  |
| 2025   | Layout 1             | `e9e46a20ee38`  |
| 2011   | Layout 1             | `e9e46a20ee38`  |
| 2005   | Layout 1             | `e9e46a20ee38`  |
| 2000   | Layout 1             | `e9e46a20ee38`  |
| 1996   | Layout 1             | `e9e46a20ee38`  |
| 1991   | Layout 1             | `e9e46a20ee38`  |
| 1985   | Layout 1             | `e9e46a20ee38`  |
| 1980   | Layout 1             | `e9e46a20ee38`  |
| 1969   | Layout 1             | `e9e46a20ee38`  |
| 1964   | Layout 1             | `e9e46a20ee38`  |
| 1958   | Layout 1             | `e9e46a20ee38`  |
| 1950   | Layout 1             | `e9e46a20ee38`  |
| 1945   | Layout 1             | `e9e46a20ee38`  |
| 1937   | Layout 1             | `e9e46a20ee38`  |
| 1933   | Layout 1             | `e9e46a20ee38`  |
| 1927   | Layout 1             | `e9e46a20ee38`  |
| 1921   | Layout 1             | `e9e46a20ee38`  |
| 1914   | Layout 1             | `e9e46a20ee38`  |
| 1908   | Layout 1             | `e9e46a20ee38`  |
| 1897   | Layout 1             | `e9e46a20ee38`  |
| 1892   | Layout 1             | `e9e46a20ee38`  |
| 1886   | Layout 1             | `e9e46a20ee38`  |
| 1881   | Layout 1             | `e9e46a20ee38`  |
| 1871   | Layout 1             | `e9e46a20ee38`  |
| 1866   | Layout 1             | `e9e46a20ee38`  |
| 1862   | Layout 1             | `e9e46a20ee38`  |
| 1854   | Layout 1             | `e9e46a20ee38`  |
| 1846   | Layout 1             | `e9e46a20ee38`  |
| 1838   | Layout 1             | `e9e46a20ee38`  |
| 1832   | Layout 1             | `e9e46a20ee38`  |
| 1826   | Layout 1             | `e9e46a20ee38`  |
| 1822   | Layout 1             | `e9e46a20ee38`  |
| 1818   | Layout 1             | `e9e46a20ee38`  |
| 1804   | Layout 1             | `e9e46a20ee38`  |
| 1794   | Layout 1             | `e9e46a20ee38`  |
| 1790   | Layout 1             | `e9e46a20ee38`  |
| 1784   | Layout 1             | `e9e46a20ee38`  |
| 1774   | Layout 1             | `e9e46a20ee38`  |
| 1771   | Layout 1             | `e9e46a20ee38`  |
| 1762   | Layout 1             | `e9e46a20ee38`  |
| 1759   | Layout 1             | `e9e46a20ee38`  |
| 1754   | Layout 1             | `e9e46a20ee38`  |
| 1749   | Layout 1             | `e9e46a20ee38`  |
| 1743   | Layout 1             | `e9e46a20ee38`  |
| 1737   | Layout 1             | `e9e46a20ee38`  |
| 1731   | Layout 1             | `e9e46a20ee38`  |
| 1725   | Layout 1             | `e9e46a20ee38`  |
| 1717   | Layout 1             | `e9e46a20ee38`  |
| 1710   | Layout 1             | `e9e46a20ee38`  |
| 1704   | Layout 1             | `e9e46a20ee38`  |
| 1698   | Layout 1             | `e9e46a20ee38`  |
| 1690   | Layout 1             | `e9e46a20ee38`  |
| 1685   | Layout 1             | `e9e46a20ee38`  |
| 1680   | Layout 1             | `e9e46a20ee38`  |
| 1674   | Layout 1             | `e9e46a20ee38`  |
| 1668   | Layout 1             | `e9e46a20ee38`  |
| 1659   | Layout 1             | `e9e46a20ee38`  |
| 1649   | Layout 1             | `e9e46a20ee38`  |
| 1642   | Layout 1             | `e9e46a20ee38`  |
| 1636   | Layout 1             | `e9e46a20ee38`  |
| 1628   | Layout 1             | `e9e46a20ee38`  |
| 1622   | Layout 1             | `e9e46a20ee38`  |
| 1614   | Layout 1             | `e9e46a20ee38`  |
| 1608   | Layout 1             | `e9e46a20ee38`  |
| 1602   | Layout 1             | `e9e46a20ee38`  |
| 1598   | Layout 1             | `e9e46a20ee38`  |
| 1594   | Layout 1             | `e9e46a20ee38`  |
| 1590   | Layout 1             | `e9e46a20ee38`  |
| 1587   | Layout 1             | `e9e46a20ee38`  |
| 1584   | Layout 1             | `e9e46a20ee38`  |
| 1579   | Layout 1             | `e9e46a20ee38`  |
| 1572   | Layout 1             | `e9e46a20ee38`  |
| 1565   | Layout 1             | `e9e46a20ee38`  |
| 1559   | Layout 1             | `e9e46a20ee38`  |
| 1554   | Layout 1             | `e9e46a20ee38`  |
| 1547   | Layout 1             | `e9e46a20ee38`  |
| 1537   | Layout 1             | `e9e46a20ee38`  |
| 1529   | Layout 1             | `e9e46a20ee38`  |
| 1524   | Layout 1             | `e9e46a20ee38`  |
| 1519   | Layout 1             | `e9e46a20ee38`  |
| 1509   | Layout 1             | `e9e46a20ee38`  |
| 1506   | Layout 1             | `e9e46a20ee38`  |
| 1504   | Layout 1             | `e9e46a20ee38`  |
| 1500   | Layout 1             | `e9e46a20ee38`  |
| 1493   | Layout 1             | `e9e46a20ee38`  |
| 1489   | Layout 1             | `e9e46a20ee38`  |
| 1485   | Layout 1             | `e9e46a20ee38`  |
| 1481   | Layout 1             | `e9e46a20ee38`  |
| 1474   | Layout 1             | `e9e46a20ee38`  |
| 1466   | Layout 1             | `e9e46a20ee38`  |
| 1462   | Layout 1             | `e9e46a20ee38`  |
| 1459   | Layout 1             | `e9e46a20ee38`  |
| 1453   | Layout 1             | `e9e46a20ee38`  |
| 1450   | Layout 1             | `e9e46a20ee38`  |
| 1445   | Layout 1             | `e9e46a20ee38`  |
| 1439   | Layout 1             | `e9e46a20ee38`  |
| 1433   | Layout 1             | `e9e46a20ee38`  |
| 1430   | Layout 1             | `e9e46a20ee38`  |
| 1426   | Layout 1             | `e9e46a20ee38`  |
| 1421   | Layout 1             | `e9e46a20ee38`  |
| 1417   | No documented layout | `e9e46a20ee38`  |
| 1416   | No documented layout | `e9e46a20ee38`  |
| 1409   | No documented layout | `e9e46a20ee38`  |
| 1405   | No documented layout | `e9e46a20ee38`  |
| 1401   | No documented layout | `e9e46a20ee38`  |
| 1396   | No documented layout | `e9e46a20ee38`  |
| 1391   | No documented layout | `e9e46a20ee38`  |
| 1390   | No documented layout | `e9e46a20ee38`  |
| 1386   | No documented layout | `e9e46a20ee38`  |
| 1381   | No documented layout | `e9e46a20ee38`  |
| 1379   | No documented layout | `e9e46a20ee38`  |
| 1372   | No documented layout | `e9e46a20ee38`  |
| 1366   | No documented layout | `e9e46a20ee38`  |
| 1364   | No documented layout | `e9e46a20ee38`  |
| 1363   | No documented layout | `e9e46a20ee38`  |
| 1360   | No documented layout | `e9e46a20ee38`  |
| 1358   | No documented layout | `e9e46a20ee38`  |
| 1355   | No documented layout | `e9e46a20ee38`  |
| 1351   | No documented layout | `e9e46a20ee38`  |
| 1348   | No documented layout | `e9e46a20ee38`  |
| 1346   | No documented layout | `e9e46a20ee38`  |
| 1341   | No documented layout | `e9e46a20ee38`  |
| 1340   | No documented layout | `e9e46a20ee38`  |
| 1338   | No documented layout | `e9e46a20ee38`  |
| 1335   | No documented layout | `e9e46a20ee38`  |
| 1333   | No documented layout | `e9e46a20ee38`  |
| 1329   | No documented layout | `e9e46a20ee38`  |
| 1327   | No documented layout | `e9e46a20ee38`  |
| 1324   | No documented layout | `e9e46a20ee38`  |
| 1321   | No documented layout | `e9e46a20ee38`  |
| 1319   | No documented layout | `e9e46a20ee38`  |
| 1318   | No documented layout | `e9e46a20ee38`  |
| 1316   | No documented layout | `e9e46a20ee38`  |
| 1313   | No documented layout | `e9e46a20ee38`  |
| 1311   | No documented layout | `e9e46a20ee38`  |
| 1309   | No documented layout | `e9e46a20ee38`  |
| 1304   | No documented layout | `e9e46a20ee38`  |
| 1292   | No documented layout | `e9e46a20ee38`  |
| 1286   | No documented layout | `e9e46a20ee38`  |
| 1280   | No documented layout | `e9e46a20ee38`  |
| 1276   | No documented layout | `e9e46a20ee38`  |
| 1267   | No documented layout | `e9e46a20ee38`  |
| 1261   | No documented layout | `e9e46a20ee38`  |
| 1256   | No documented layout | `e9e46a20ee38`  |
| 1250   | No documented layout | `e9e46a20ee38`  |
| 1246   | No documented layout | `e9e46a20ee38`  |
| 1239   | No documented layout | `e9e46a20ee38`  |
| 1230   | No documented layout | `e9e46a20ee38`  |
| 1226   | No documented layout | `e9e46a20ee38`  |
| 1220   | No documented layout | `e9e46a20ee38`  |
| 1217   | No documented layout | `e9e46a20ee38`  |
| 1211   | No documented layout | `e9e46a20ee38`  |
| 1210   | No documented layout | `e9e46a20ee38`  |
| 1208   | No documented layout | `e9e46a20ee38`  |
| 1203   | No documented layout | `e9e46a20ee38`  |
| 1197   | No documented layout | `e9e46a20ee38`  |
| 1194   | No documented layout | `e9e46a20ee38`  |
| 1192   | No documented layout | `e9e46a20ee38`  |
| 1187   | No documented layout | `e9e46a20ee38`  |
| 1183   | No documented layout | `e9e46a20ee38`  |
| 1177   | No documented layout | `e9e46a20ee38`  |
| 1173   | No documented layout | `e9e46a20ee38`  |
| 1167   | No documented layout | `e9e46a20ee38`  |
| 1164   | No documented layout | `e9e46a20ee38`  |
| 1156   | No documented layout | `e9e46a20ee38`  |
| 1149   | No documented layout | `e9e46a20ee38`  |
| 1144   | No documented layout | `e9e46a20ee38`  |
| 1137   | No documented layout | `e9e46a20ee38`  |
| 1132   | No documented layout | `e9e46a20ee38`  |
| 1127   | No documented layout | `e9e46a20ee38`  |
| 1122   | No documented layout | `e9e46a20ee38`  |
| 1118   | No documented layout | `e9e46a20ee38`  |
| 1114   | No documented layout | `e9e46a20ee38`  |
| 1109   | No documented layout | `e9e46a20ee38`  |
| 1102   | No documented layout | `e9e46a20ee38`  |
| 1096   | No documented layout | `e9e46a20ee38`  |
| 1088   | No documented layout | `e9e46a20ee38`  |
| 1081   | No documented layout | `e9e46a20ee38`  |
| 1076   | No documented layout | `e9e46a20ee38`  |
| 1069   | No documented layout | `e9e46a20ee38`  |
| 1064   | No documented layout | `e9e46a20ee38`  |
| 1058   | No documented layout | `e9e46a20ee38`  |
| 1051   | No documented layout | `e9e46a20ee38`  |
| 1044   | No documented layout | `e9e46a20ee38`  |
| 1036   | No documented layout | `e9e46a20ee38`  |
| 1026   | No documented layout | `e9e46a20ee38`  |
| 1016   | No documented layout | `e9e46a20ee38`  |
| 1009   | No documented layout | `e9e46a20ee38`  |
| 1005   | No documented layout | `e9e46a20ee38`  |
| 1000   | No documented layout | `e9e46a20ee38`  |
| 998    | No documented layout | `e9e46a20ee38`  |
| 990    | No documented layout | `e9e46a20ee38`  |
| 979    | No documented layout | `e9e46a20ee38`  |
| 972    | No documented layout | `e9e46a20ee38`  |
| 963    | No documented layout | `e9e46a20ee38`  |
| 955    | No documented layout | `e9e46a20ee38`  |
| 946    | No documented layout | `e9e46a20ee38`  |
| 938    | No documented layout | `e9e46a20ee38`  |
| 927    | No documented layout | `e9e46a20ee38`  |
| 911    | No documented layout | `e9e46a20ee38`  |
| 904    | No documented layout | `e9e46a20ee38`  |
| 899    | No documented layout | `e9e46a20ee38`  |
| 894    | No documented layout | `e9e46a20ee38`  |
| 885    | No documented layout | `e9e46a20ee38`  |
| 879    | No documented layout | `e9e46a20ee38`  |
| 872    | No documented layout | `e9e46a20ee38`  |
| 864    | No documented layout | `e9e46a20ee38`  |
| 855    | No documented layout | `e9e46a20ee38`  |
| 853    | No documented layout | `e9e46a20ee38`  |
| 845    | No documented layout | `e9e46a20ee38`  |
| 837    | No documented layout | `e9e46a20ee38`  |
| 829    | No documented layout | `e9e46a20ee38`  |
| 822    | No documented layout | `e9e46a20ee38`  |
| 814    | No documented layout | `e9e46a20ee38`  |
| 805    | No documented layout | `e9e46a20ee38`  |
| 794    | No documented layout | `e9e46a20ee38`  |
| 787    | No documented layout | `e9e46a20ee38`  |
| 780    | No documented layout | `e9e46a20ee38`  |
| 771    | No documented layout | `e9e46a20ee38`  |
| 760    | No documented layout | `e9e46a20ee38`  |
| 748    | No documented layout | `e9e46a20ee38`  |
| 741    | No documented layout | `e9e46a20ee38`  |
| 736    | No documented layout | `e9e46a20ee38`  |
| 731    | No documented layout | `e9e46a20ee38`  |
| 723    | No documented layout | `e9e46a20ee38`  |
| 711    | No documented layout | `e9e46a20ee38`  |
| 707    | No documented layout | `e9e46a20ee38`  |
| 697    | No documented layout | `e9e46a20ee38`  |
| 689    | No documented layout | `e9e46a20ee38`  |
| 683    | No documented layout | `e9e46a20ee38`  |
| 678    | No documented layout | `e9e46a20ee38`  |
| 670    | No documented layout | `e9e46a20ee38`  |
| 661    | No documented layout | `e9e46a20ee38`  |
| 656    | No documented layout | `e9e46a20ee38`  |
| 652    | No documented layout | `e9e46a20ee38`  |
| 643    | No documented layout | `e9e46a20ee38`  |
| 637    | No documented layout | `e9e46a20ee38`  |
| 630    | No documented layout | `e9e46a20ee38`  |
| 627    | No documented layout | `e9e46a20ee38`  |
| 621    | No documented layout | `e9e46a20ee38`  |
| 617    | No documented layout | `e9e46a20ee38`  |
| 615    | No documented layout | `e9e46a20ee38`  |
| 606    | No documented layout | `e9e46a20ee38`  |
| 599    | No documented layout | `e9e46a20ee38`  |
| 592    | No documented layout | `e9e46a20ee38`  |
| 586    | No documented layout | `e9e46a20ee38`  |
| 577    | No documented layout | `e9e46a20ee38`  |
| 569    | No documented layout | `e9e46a20ee38`  |
| 561    | No documented layout | `e9e46a20ee38`  |
| 554    | No documented layout | `e9e46a20ee38`  |
| 542    | No documented layout | `e9e46a20ee38`  |
| 532    | No documented layout | `e9e46a20ee38`  |
| 531    | No documented layout | `e9e46a20ee38`  |
| 526    | No documented layout | `e9e46a20ee38`  |
| 521    | No documented layout | `e9e46a20ee38`  |
| 517    | No documented layout | `e9e46a20ee38`  |
| 510    | No documented layout | `e9e46a20ee38`  |
| 508    | No documented layout | `e9e46a20ee38`  |
| 504    | No documented layout | `e9e46a20ee38`  |
| 497    | No documented layout | `e9e46a20ee38`  |
| 491    | No documented layout | `e9e46a20ee38`  |
| 485    | No documented layout | `e9e46a20ee38`  |
| 478    | No documented layout | `e9e46a20ee38`  |
| 472    | No documented layout | `e9e46a20ee38`  |
| 466    | No documented layout | `e9e46a20ee38`  |
| 457    | No documented layout | `e9e46a20ee38`  |
| 452    | No documented layout | `e9e46a20ee38`  |
| 449    | No documented layout | `e9e46a20ee38`  |
| 435    | No documented layout | `e9e46a20ee38`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                 |
| ---------------------------- | -------- | -------------------------------------------------------------------- |
| `vehicleskill.dbss`          | Optional | Korean skill names for `basic_learn_skill_keys` and `stallion_skill_keys` when LOC has none |
| `characterstaticoffset.dbss` | Optional | Every `characterstatic.dbss` key, so a `character_id` without a row shows as plain text instead of a link |
| `languagedata_en.loc`        | Optional | Servant names (LOC type 6, `str_id1` = `character_id`) and skill names (LOC type 8, `str_id1` = skill key) |

Clients 1421 to 2783 ship the same records as `servant.dbss` with the index
`servantoffset.dbss` (Layout 1). The handler reads both names and shows the
index as a table of its own.

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_id` and `character_id_dup`, which are character
keys, to u32.

### File Layout

| Offset  | Type       | Field   | Notes                                  |
| ------- | ---------- | ------- | -------------------------------------- |
| `+0x00` | u32        | count   | 419 on client 3474                     |
| `+0x04` | Row[count] | records | Back to back, variable size, up to EOF |

### Row (variable: 84 bytes + name text and skill lists)

| Offset                        | Type                           | Field                             | Notes |
| ----------------------------- | ------------------------------ | --------------------------------- | ----- |
| `+0x00`                       | u32                            | character_id                      | Servant character, as in `characterstatic.dbss`; records sort by it, highest first |
| `+0x04`                       | u32                            | character_id_dup                  | Equals `character_id` on every record |
| `+0x08`                       | str16                          | name_kr                           | Korean dev name (`탑승용 수말29`); the game name is LOC type 6 |
| `name_kr+0x00`                | u8                             | servant_kind                      | `ServantKind`: 0 horse on 332 records (client 3474); the groups are in [itemenchant.dbss](../dbss/itemenchant_dbss.md#equip_slot) |
| `name_kr+0x01`                | u8                             | servant_kind_sub                  | 0 to 10; non-zero on the dream horses and other kinds' variants |
| `name_kr+0x02`                | u16                            | tier                              | 0 to 9 |
| `name_kr+0x04`                | u16                            | grade                             | |
| `name_kr+0x06`                | u16                            | color1                            | |
| `name_kr+0x08`                | u16                            | color2                            | |
| `name_kr+0x0A`                | u16                            | color3                            | |
| `name_kr+0x0C`                | u8                             | mating_count                      | Breeding count; 0 on everything that cannot breed |
| `name_kr+0x0D`                | u32                            | lifespan                          | Seconds; 0 except 9057, an event Horse (259,200, 3 days) and 31125 Doomcaller (1,209,600, 14 days) on client 3474 |
| `name_kr+0x11`                | i64                            | base_price                        | Silver |
| `name_kr+0x19`                | i64                            | price_per_level                   | Silver |
| `name_kr+0x21`                | u8                             | is_male                           | |
| `name_kr+0x22`                | u8                             | is_display_gender                 | 0 on 22 records (client 3474), among them the dream horses, the dragons and the Twins |
| `name_kr+0x23`                | u8                             | servant_main_model                | 1 on one servant per kind (Notes) |
| `name_kr+0x24`                | u8                             | is_mating_result                  | |
| `name_kr+0x25`                | u8                             | is_trade                          | |
| `name_kr+0x26`                | u8                             | link_count                        | 0, 1, 2 or 4 |
| `name_kr+0x27`                | i32                            | experience_per_one                | 0, or 250,000 to 1,050,000 on 11 records (client 3474) |
| `name_kr+0x2B`                | u16                            | form_index                        | |
| `name_kr+0x2D`                | u8                             | basic_learn_skill_max_count       | |
| `name_kr+0x2E`                | u32                            | basic_learn_skill_count           | |
| `name_kr+0x32`                | u8[basic_learn_skill_count]    | basic_learn_skill_keys            | `vehicleskill.dbss` keys |
| `basic_learn_skill_keys+0x00` | u8                             | unknown_basic_learn_skill_keys_00 | `0` on every record (clients 1784, 3474 and 3537), see Open Questions |
| `basic_learn_skill_keys+0x01` | u32                            | unknown_basic_learn_skill_keys_01 | Count of the list after it, `0` on every record of the same clients |
| `basic_learn_skill_keys+0x05` | u8[unknown_basic_learn_skill_keys_01] | unknown_basic_learn_skill_keys_05 | Empty on every record of the same clients |
| `unknown_basic_learn_skill_keys_05+0x00` | u32                            | reward_money_percent              | 500,000 on every record (clients 1784 and 3474) |
| `unknown_basic_learn_skill_keys_05+0x04` | u8                             | is_only_pcroom                    | 1 on 8 records (client 3474) |
| `unknown_basic_learn_skill_keys_05+0x05` | u32                            | stallion_skill_count              | |
| `unknown_basic_learn_skill_keys_05+0x09` | u8[stallion_skill_count]       | stallion_skill_keys               | `vehicleskill.dbss` keys: 3, 4, 8, 9, 10, 18 and 19 on client 3474 |
| `stallion_skill_keys+0x00`    | u8                             | can_mix                           | |
| `stallion_skill_keys+0x01`    | u8                             | can_mating                        | 1 exactly where `mating_count` is above 0 (Field Names) |
| `stallion_skill_keys+0x02`    | u8                             | is_hide_equip                     | `0` on every record (clients 1784, 3474 and 3537) |
| `stallion_skill_keys+0x03`    | u8                             | servant_tier_upgrade              | `0` on every record (clients 1784, 3474 and 3537) |

## Layout 2

`character_id` and `character_id_dup` are u16.

### Row (variable: 80 bytes + name text and skill lists)

| Offset                        | Type                           | Field                             | Notes |
| ----------------------------- | ------------------------------ | --------------------------------- | ----- |
| `+0x00`                       | u16                            | character_id | |
| `+0x02`                       | u16                            | character_id_dup | |
| `+0x04`                       | str16                          | name_kr | |
| `name_kr+0x00`                | u8                             | servant_kind | |
| `name_kr+0x01`                | u8                             | servant_kind_sub | |
| `name_kr+0x02`                | u16                            | tier | |
| `name_kr+0x04`                | u16                            | grade | |
| `name_kr+0x06`                | u16                            | color1 | |
| `name_kr+0x08`                | u16                            | color2 | |
| `name_kr+0x0A`                | u16                            | color3 | |
| `name_kr+0x0C`                | u8                             | mating_count | |
| `name_kr+0x0D`                | u32                            | lifespan | |
| `name_kr+0x11`                | i64                            | base_price | |
| `name_kr+0x19`                | i64                            | price_per_level | |
| `name_kr+0x21`                | u8                             | is_male | |
| `name_kr+0x22`                | u8                             | is_display_gender | |
| `name_kr+0x23`                | u8                             | servant_main_model | |
| `name_kr+0x24`                | u8                             | is_mating_result | |
| `name_kr+0x25`                | u8                             | is_trade | |
| `name_kr+0x26`                | u8                             | link_count | |
| `name_kr+0x27`                | i32                            | experience_per_one | |
| `name_kr+0x2B`                | u16                            | form_index | |
| `name_kr+0x2D`                | u8                             | basic_learn_skill_max_count | |
| `name_kr+0x2E`                | u32                            | basic_learn_skill_count | |
| `name_kr+0x32`                | u8[basic_learn_skill_count]    | basic_learn_skill_keys | |
| `basic_learn_skill_keys+0x00` | u8                             | unknown_basic_learn_skill_keys_00 | |
| `basic_learn_skill_keys+0x01` | u32                            | unknown_basic_learn_skill_keys_01 | |
| `basic_learn_skill_keys+0x05` | u8[unknown_basic_learn_skill_keys_01] | unknown_basic_learn_skill_keys_05 | |
| `unknown_basic_learn_skill_keys_05+0x00` | u32                            | reward_money_percent | |
| `unknown_basic_learn_skill_keys_05+0x04` | u8                             | is_only_pcroom | |
| `unknown_basic_learn_skill_keys_05+0x05` | u32                            | stallion_skill_count | |
| `unknown_basic_learn_skill_keys_05+0x09` | u8[stallion_skill_count]       | stallion_skill_keys | |
| `stallion_skill_keys+0x00`    | u8                             | can_mix | |
| `stallion_skill_keys+0x01`    | u8                             | can_mating | |
| `stallion_skill_keys+0x02`    | u8                             | is_hide_equip | |
| `stallion_skill_keys+0x03`    | u8                             | servant_tier_upgrade | |

## Layout 1

The file is named `servant.dbss`, with the records of Layout 2, and has the
index `servantoffset.dbss`.

### `servant.dbss`

| Offset  | Type       | Field   | Notes                                  |
| ------- | ---------- | ------- | -------------------------------------- |
| `+0x00` | u32        | count   | 333 on client 1784                     |
| `+0x04` | Row[count] | records | Back to back, variable size, up to EOF |

### `servantoffset.dbss`

| Offset  | Type              | Field   | Notes                       |
| ------- | ----------------- | ------- | --------------------------- |
| `+0x00` | u32               | count   | Equals the `servant.dbss` count |
| `+0x04` | Offset Row[count] | entries | `count` entries of 10 bytes |

### Offset Row (10 bytes)

| Offset  | Type | Field        | Notes                                                    |
| ------- | ---- | ------------ | -------------------------------------------------------- |
| `+0x00` | u16  | character_id | The record's `character_id`                              |
| `+0x02` | u32  | data_offset  | Where the record's `character_id_dup` starts, 2 bytes into the record |
| `+0x06` | u32  | data_size    | Record size minus 2, from `character_id_dup` to the record end |

## Field Names

The names follow the `ServantSet_Table` sheet of the version 1784 server
datasheets, matched value by value against the official client 1784
`servant.dbss` (333 records, every one in the sheet) and client 3474 (329 of
419 records in the sheet):

| Column | Field | Equal (client 1784) | Equal (client 3474) |
| ------ | ----- | ------------------- | ------------------- |
| `RaceType` | `servant_kind` | 333 | 329 |
| `RaceSubType` | `servant_kind_sub` | 333 | 314 |
| `Tier`, `Grade` | `tier`, `grade` | 333 | 328, 329 |
| `Color1` to `Color3` | `color1` to `color3` | 333 | 329 |
| `MatingCount` | `mating_count` | 333 | 329 |
| `Lifespan` (minutes) | `lifespan` (seconds, x 60) | 333 | 329 |
| `basePrice`, `PricePerLevel` | `base_price`, `price_per_level` | 178 | 99, 101 |
| `IsMale`, `isDisplayGender` | `is_male`, `is_display_gender` | 333 | 329 |
| `ServantMainModel` | `servant_main_model` | 333 | 328 |
| `IsMatingResult`, `IsTrade` | `is_mating_result`, `is_trade` | 333 | 329 |
| `LinkCount`, `ExperiencePerOn` | `link_count`, `experience_per_one` | 333 | 329 |
| `FormIndex` | `form_index` | 333 | 329 |
| `basicLearnSkillMaxCount` | `basic_learn_skill_max_count` | 333 | 295 |
| `basicLearnSkillKey` (comma list) | `basic_learn_skill_keys` | 333 | 127 |
| `rewardMoneyPercent`, `isOnlyPcroom` | `reward_money_percent`, `is_only_pcroom` | 333 | 329 |
| `stallionSkillKey` (comma list) | `stallion_skill_keys` | 333 | 329 |
| `CanMix` | `can_mix` | 333 | 329 |

The prices are a private server's own; every other column matches all of
client 1784. The client 3474 misses are later changes: 15 dream horses
(Arduanatt, Diné, Doom and their dream and GT versions) have a
`servant_kind_sub` of 1 to 7 where the sheet has 0, Epheria Carrack: Advance
(31054) is a main model and Panokseon (31025) tier 3, and 183 of the 202
`basic_learn_skill_keys` misses are the sheet's list plus vehicle skill 4
(Sprint).

The sheet has no column for `can_mating`. The 2016 `gc::ServantStaticStatus`
ends with `_canMix` and `_canMating`, and the byte after `can_mix` is 1
exactly where `mating_count` is above 0 (419 of 419 records, client 3474).
The same struct holds `_servantKind`, `_servantExpirationPeriod` (the
`lifespan` slot) and `_experiencePerOne`, in the file's order. The client Lua
calls `getServantKind`, `getServantKindSub`, `getTier`, `getGrade`,
`isMale`, `isDisplayGender`, `getMatingCount`, `getLinkCount` and
`isPcroomOnly`.

`is_hide_equip` and `servant_tier_upgrade` are the sheet's `isHideEquip` and
`ServantTierUpgrade`, checked in the game code of client 1784: the loader of
the sheet stores the two columns in the places the record reader fills from
these bytes. Both columns are empty on every sheet row. The browser leaves
the two fields out of the table.

## Notes

- `servant_main_model` is 1 on 8 records (client 3474), one per kind: 9909
  (Horse), 9010 (Brown Camel), 9113 (Donkey), 9052 (Merchant Wagon), 9032
  (Rowboat), 9065 (Fishing Boat), 31001 (Epheria Sailboat) and 31054
  (Epheria Carrack: Advance).
- On client 3561 servant 31617 also lists the skill keys 135 to 139, which
  `vehicleskill.dbss` of that client does not have (its last key is 128).
  `vehicleskillowner.dbss` gives 31617 only the 27 skills it had on client
  3537.
- The skill lists index [vehicleskill.dbss](../dbss/vehicleskill_dbss.md) by its
  u8 key (1 to 106 on client 3474): stallion skill 3 is `드리프트` (Drift), 4
  `전력질주` (Sprint), 8 `순간가속` (Instant Acceleration), 9 `돌진` (Charge).
- In game on client 3474, a Mythical horse with Base Coat "Breed 13" (only
  31619 fits, see [bdoservanttitless.bss](bdoservanttitless_bss.md)) shows
  Skill List (27), all locked at 100%: its 27 `basic_learn_skill_keys`.
- No field holds HP, stamina, weight or a movement stat, so the 500 HP and 1
  stamina that two horses start above their `servantexperience.dbss` level 1
  row (its Open Questions) do not come from this file.

## Open Questions

### Clients Before 1421

No layout reads the file of clients 435 to 1417. The rows start as the ones
here and have a shorter body: servant 9967 takes 93 bytes in the index of
client 1417 and 99 in that of client 1421. On client 1000 the file starts
with `PABR`, and each row holds a string-table index in place of the inline
name.

### The Empty List After the Basic Skills

The game code of client 1784 reads `unknown_basic_learn_skill_keys_00` as a
u8, `unknown_basic_learn_skill_keys_01` as a u32 count and then that many
bytes, the same shape as `basic_learn_skill_max_count` and
`basic_learn_skill_keys` before them. In column order they sit where the
sheet has `specialLearnSkillMaxCount` and `specialLearnSkillKey`. The sheet
holds `1` in `specialLearnSkillMaxCount` on every row and the file `0`, and
the game code of client 1784 has neither column name, so nothing confirms
the names.
