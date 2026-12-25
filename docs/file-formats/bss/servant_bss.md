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
| 3561   | Layout 3             | `0531892c4a6b`  |
| 3537   | Layout 2             | `0531892c4a6b`  |
| 3483   | Layout 2             | `10ad7530a2e1`  |
| 3482   | Layout 2             | `0531892c4a6b`  |
| 3474   | Layout 2             | `0531892c4a6b`  |
| 3473   | Layout 2             | `0531892c4a6b`  |
| 3464   | Layout 2             | `0531892c4a6b`  |
| 3458   | Layout 2             | `0531892c4a6b`  |
| 3454   | Layout 2             | `0531892c4a6b`  |
| 3444   | Layout 2             | `0531892c4a6b`  |
| 3435   | Layout 2             | `0531892c4a6b`  |
| 3426   | Layout 2             | `0531892c4a6b`  |
| 3418   | Layout 2             | `0531892c4a6b`  |
| 3412   | Layout 2             | `0531892c4a6b`  |
| 3402   | Layout 2             | `0531892c4a6b`  |
| 3396   | Layout 2             | `0531892c4a6b`  |
| 3387   | Layout 2             | `0531892c4a6b`  |
| 3381   | Layout 2             | `0531892c4a6b`  |
| 3373   | Layout 2             | `0531892c4a6b`  |
| 3364   | Layout 2             | `0531892c4a6b`  |
| 3356   | Layout 2             | `0531892c4a6b`  |
| 3349   | Layout 2             | `0531892c4a6b`  |
| 3342   | Layout 2             | `0531892c4a6b`  |
| 3335   | Layout 2             | `0531892c4a6b`  |
| 3326   | Layout 2             | `0531892c4a6b`  |
| 3321   | Layout 2             | `0531892c4a6b`  |
| 3314   | Layout 2             | `0531892c4a6b`  |
| 3303   | Layout 2             | `0531892c4a6b`  |
| 3302   | Layout 2             | `0531892c4a6b`  |
| 3293   | Layout 2             | `0531892c4a6b`  |
| 3283   | Layout 2             | `0531892c4a6b`  |
| 3275   | Layout 2             | `0531892c4a6b`  |
| 3267   | Layout 2             | `0531892c4a6b`  |
| 3258   | Layout 2             | `0531892c4a6b`  |
| 3251   | Layout 2             | `0531892c4a6b`  |
| 3242   | Layout 2             | `0531892c4a6b`  |
| 3235   | Layout 2             | `0531892c4a6b`  |
| 3229   | Layout 2             | `0531892c4a6b`  |
| 3212   | Layout 2             | `0531892c4a6b`  |
| 3203   | Layout 2             | `0531892c4a6b`  |
| 3193   | Layout 2             | `0531892c4a6b`  |
| 3186   | Layout 2             | `0531892c4a6b`  |
| 3177   | Layout 2             | `0531892c4a6b`  |
| 3169   | Layout 2             | `0531892c4a6b`  |
| 3158   | Layout 2             | `0531892c4a6b`  |
| 3151   | Layout 2             | `0531892c4a6b`  |
| 3144   | Layout 2             | `0531892c4a6b`  |
| 3133   | Layout 2             | `0531892c4a6b`  |
| 3125   | Layout 2             | `0531892c4a6b`  |
| 3118   | Layout 2             | `0531892c4a6b`  |
| 3111   | Layout 2             | `0531892c4a6b`  |
| 3103   | Layout 2             | `0531892c4a6b`  |
| 3095   | Layout 2             | `0531892c4a6b`  |
| 3086   | Layout 2             | `0531892c4a6b`  |
| 3072   | Layout 2             | `0531892c4a6b`  |
| 3062   | Layout 2             | `0531892c4a6b`  |
| 3052   | Layout 2             | `0531892c4a6b`  |
| 3045   | Layout 2             | `0531892c4a6b`  |
| 3037   | Layout 2             | `0531892c4a6b`  |
| 3030   | Layout 2             | `0531892c4a6b`  |
| 3021   | Layout 2             | `0531892c4a6b`  |
| 3012   | Layout 2             | `0531892c4a6b`  |
| 3002   | Layout 2             | `0531892c4a6b`  |
| 2995   | Layout 2             | `0531892c4a6b`  |
| 2987   | Layout 2             | `0531892c4a6b`  |
| 2978   | Layout 2             | `0531892c4a6b`  |
| 2970   | Layout 2             | `0531892c4a6b`  |
| 2959   | Layout 2             | `0531892c4a6b`  |
| 2951   | Layout 2             | `0531892c4a6b`  |
| 2942   | Layout 2             | `0531892c4a6b`  |
| 2935   | Layout 2             | `0531892c4a6b`  |
| 2932   | Layout 2             | `0531892c4a6b`  |
| 2923   | Layout 2             | `0531892c4a6b`  |
| 2919   | Layout 2             | `0531892c4a6b`  |
| 2907   | Layout 2             | `0531892c4a6b`  |
| 2900   | Layout 2             | `0531892c4a6b`  |
| 2891   | Layout 2             | `0531892c4a6b`  |
| 2882   | Layout 2             | `0531892c4a6b`  |
| 2872   | Layout 2             | `0531892c4a6b`  |
| 2863   | Layout 2             | `0531892c4a6b`  |
| 2855   | Layout 2             | `0531892c4a6b`  |
| 2849   | Layout 2             | `0531892c4a6b`  |
| 2844   | Layout 2             | `0531892c4a6b`  |
| 2834   | Layout 2             | `0531892c4a6b`  |
| 2825   | Layout 2             | `0531892c4a6b`  |
| 2819   | Layout 2             | `0531892c4a6b`  |
| 2811   | Layout 2             | `0531892c4a6b`  |
| 2803   | Layout 2             | `0531892c4a6b`  |
| 2794   | Layout 2             | `0531892c4a6b`  |
| 2783   | Layout 1             | `0531892c4a6b`  |
| 2774   | Layout 1             | `0531892c4a6b`  |
| 2765   | Layout 1             | `0531892c4a6b`  |
| 2756   | Layout 1             | `0531892c4a6b`  |
| 2750   | Layout 1             | `0531892c4a6b`  |
| 2743   | Layout 1             | `0531892c4a6b`  |
| 2736   | Layout 1             | `0531892c4a6b`  |
| 2726   | Layout 1             | `0531892c4a6b`  |
| 2717   | Layout 1             | `0531892c4a6b`  |
| 2709   | Layout 1             | `0531892c4a6b`  |
| 2703   | Layout 1             | `0531892c4a6b`  |
| 2695   | Layout 1             | `0531892c4a6b`  |
| 2684   | Layout 1             | `0531892c4a6b`  |
| 2672   | Layout 1             | `0531892c4a6b`  |
| 2665   | Layout 1             | `0531892c4a6b`  |
| 2657   | Layout 1             | `0531892c4a6b`  |
| 2649   | Layout 1             | `0531892c4a6b`  |
| 2644   | Layout 1             | `0531892c4a6b`  |
| 2637   | Layout 1             | `0531892c4a6b`  |
| 2629   | Layout 1             | `0531892c4a6b`  |
| 2619   | Layout 1             | `0531892c4a6b`  |
| 2612   | Layout 1             | `0531892c4a6b`  |
| 2606   | Layout 1             | `0531892c4a6b`  |
| 2602   | Layout 1             | `0531892c4a6b`  |
| 2601   | Layout 1             | `0531892c4a6b`  |
| 2592   | Layout 1             | `0531892c4a6b`  |
| 2583   | Layout 1             | `0531892c4a6b`  |
| 2575   | Layout 1             | `0531892c4a6b`  |
| 2567   | Layout 1             | `0531892c4a6b`  |
| 2560   | Layout 1             | `0531892c4a6b`  |
| 2553   | Layout 1             | `0531892c4a6b`  |
| 2545   | Layout 1             | `0531892c4a6b`  |
| 2538   | Layout 1             | `0531892c4a6b`  |
| 2529   | Layout 1             | `0531892c4a6b`  |
| 2519   | Layout 1             | `0531892c4a6b`  |
| 2513   | Layout 1             | `0531892c4a6b`  |
| 2510   | Layout 1             | `0531892c4a6b`  |
| 2507   | Layout 1             | `0531892c4a6b`  |
| 2503   | Layout 1             | `0531892c4a6b`  |
| 2498   | Layout 1             | `0531892c4a6b`  |
| 2492   | Layout 1             | `0531892c4a6b`  |
| 2487   | Layout 1             | `0531892c4a6b`  |
| 2480   | Layout 1             | `0531892c4a6b`  |
| 2474   | Layout 1             | `0531892c4a6b`  |
| 2468   | Layout 1             | `0531892c4a6b`  |
| 2460   | Layout 1             | `0531892c4a6b`  |
| 2453   | Layout 1             | `0531892c4a6b`  |
| 2444   | Layout 1             | `0531892c4a6b`  |
| 2438   | Layout 1             | `0531892c4a6b`  |
| 2434   | Layout 1             | `0531892c4a6b`  |
| 2429   | Layout 1             | `0531892c4a6b`  |
| 2421   | Layout 1             | `0531892c4a6b`  |
| 2414   | Layout 1             | `0531892c4a6b`  |
| 2407   | Layout 1             | `0531892c4a6b`  |
| 2401   | Layout 1             | `0531892c4a6b`  |
| 2397   | Layout 1             | `0531892c4a6b`  |
| 2393   | Layout 1             | `0531892c4a6b`  |
| 2384   | Layout 1             | `0531892c4a6b`  |
| 2378   | Layout 1             | `0531892c4a6b`  |
| 2372   | Layout 1             | `0531892c4a6b`  |
| 2358   | Layout 1             | `0531892c4a6b`  |
| 2352   | Layout 1             | `0531892c4a6b`  |
| 2347   | Layout 1             | `0531892c4a6b`  |
| 2343   | Layout 1             | `0531892c4a6b`  |
| 2335   | Layout 1             | `0531892c4a6b`  |
| 2327   | Layout 1             | `0531892c4a6b`  |
| 2324   | Layout 1             | `0531892c4a6b`  |
| 2319   | Layout 1             | `0531892c4a6b`  |
| 2313   | Layout 1             | `0531892c4a6b`  |
| 2308   | Layout 1             | `0531892c4a6b`  |
| 2302   | Layout 1             | `0531892c4a6b`  |
| 2295   | Layout 1             | `0531892c4a6b`  |
| 2290   | Layout 1             | `0531892c4a6b`  |
| 2284   | Layout 1             | `0531892c4a6b`  |
| 2276   | Layout 1             | `0531892c4a6b`  |
| 2269   | Layout 1             | `0531892c4a6b`  |
| 2259   | Layout 1             | `0531892c4a6b`  |
| 2250   | Layout 1             | `0531892c4a6b`  |
| 2243   | Layout 1             | `0531892c4a6b`  |
| 2235   | Layout 1             | `0531892c4a6b`  |
| 2229   | Layout 1             | `0531892c4a6b`  |
| 2224   | Layout 1             | `0531892c4a6b`  |
| 2218   | Layout 1             | `0531892c4a6b`  |
| 2215   | Layout 1             | `0531892c4a6b`  |
| 2207   | Layout 1             | `0531892c4a6b`  |
| 2203   | Layout 1             | `0531892c4a6b`  |
| 2196   | Layout 1             | `0531892c4a6b`  |
| 2192   | Layout 1             | `0531892c4a6b`  |
| 2189   | Layout 1             | `0531892c4a6b`  |
| 2183   | Layout 1             | `0531892c4a6b`  |
| 2179   | Layout 1             | `0531892c4a6b`  |
| 2171   | Layout 1             | `0531892c4a6b`  |
| 2163   | Layout 1             | `0531892c4a6b`  |
| 2156   | Layout 1             | `0531892c4a6b`  |
| 2151   | Layout 1             | `0531892c4a6b`  |
| 2147   | Layout 1             | `0531892c4a6b`  |
| 2142   | Layout 1             | `0531892c4a6b`  |
| 2138   | Layout 1             | `0531892c4a6b`  |
| 2134   | Layout 1             | `0531892c4a6b`  |
| 2130   | Layout 1             | `0531892c4a6b`  |
| 2122   | Layout 1             | `0531892c4a6b`  |
| 2107   | Layout 1             | `0531892c4a6b`  |
| 2098   | Layout 1             | `0531892c4a6b`  |
| 2089   | Layout 1             | `0531892c4a6b`  |
| 2081   | Layout 1             | `0531892c4a6b`  |
| 2073   | Layout 1             | `0531892c4a6b`  |
| 2067   | Layout 1             | `0531892c4a6b`  |
| 2063   | Layout 1             | `0531892c4a6b`  |
| 2059   | Layout 1             | `0531892c4a6b`  |
| 2052   | Layout 1             | `0531892c4a6b`  |
| 2044   | Layout 1             | `0531892c4a6b`  |
| 2039   | Layout 1             | `0531892c4a6b`  |
| 2032   | Layout 1             | `0531892c4a6b`  |
| 2025   | Layout 1             | `0531892c4a6b`  |
| 2011   | Layout 1             | `0531892c4a6b`  |
| 2005   | Layout 1             | `0531892c4a6b`  |
| 2000   | Layout 1             | `0531892c4a6b`  |
| 1996   | Layout 1             | `0531892c4a6b`  |
| 1991   | Layout 1             | `0531892c4a6b`  |
| 1985   | Layout 1             | `0531892c4a6b`  |
| 1980   | Layout 1             | `0531892c4a6b`  |
| 1969   | Layout 1             | `0531892c4a6b`  |
| 1964   | Layout 1             | `0531892c4a6b`  |
| 1958   | Layout 1             | `0531892c4a6b`  |
| 1950   | Layout 1             | `0531892c4a6b`  |
| 1945   | Layout 1             | `0531892c4a6b`  |
| 1937   | Layout 1             | `0531892c4a6b`  |
| 1933   | Layout 1             | `0531892c4a6b`  |
| 1927   | Layout 1             | `0531892c4a6b`  |
| 1921   | Layout 1             | `0531892c4a6b`  |
| 1914   | Layout 1             | `0531892c4a6b`  |
| 1908   | Layout 1             | `0531892c4a6b`  |
| 1897   | Layout 1             | `0531892c4a6b`  |
| 1892   | Layout 1             | `0531892c4a6b`  |
| 1886   | Layout 1             | `0531892c4a6b`  |
| 1881   | Layout 1             | `0531892c4a6b`  |
| 1871   | Layout 1             | `0531892c4a6b`  |
| 1866   | Layout 1             | `0531892c4a6b`  |
| 1862   | Layout 1             | `0531892c4a6b`  |
| 1854   | Layout 1             | `0531892c4a6b`  |
| 1846   | Layout 1             | `0531892c4a6b`  |
| 1838   | Layout 1             | `0531892c4a6b`  |
| 1832   | Layout 1             | `0531892c4a6b`  |
| 1826   | Layout 1             | `0531892c4a6b`  |
| 1822   | Layout 1             | `0531892c4a6b`  |
| 1818   | Layout 1             | `0531892c4a6b`  |
| 1804   | Layout 1             | `0531892c4a6b`  |
| 1794   | Layout 1             | `0531892c4a6b`  |
| 1790   | Layout 1             | `0531892c4a6b`  |
| 1784   | Layout 1             | `0531892c4a6b`  |
| 1774   | Layout 1             | `0531892c4a6b`  |
| 1771   | Layout 1             | `0531892c4a6b`  |
| 1762   | Layout 1             | `0531892c4a6b`  |
| 1759   | Layout 1             | `0531892c4a6b`  |
| 1754   | Layout 1             | `0531892c4a6b`  |
| 1749   | Layout 1             | `0531892c4a6b`  |
| 1743   | Layout 1             | `0531892c4a6b`  |
| 1737   | Layout 1             | `0531892c4a6b`  |
| 1731   | Layout 1             | `0531892c4a6b`  |
| 1725   | Layout 1             | `0531892c4a6b`  |
| 1717   | Layout 1             | `0531892c4a6b`  |
| 1710   | Layout 1             | `0531892c4a6b`  |
| 1704   | Layout 1             | `0531892c4a6b`  |
| 1698   | Layout 1             | `0531892c4a6b`  |
| 1690   | Layout 1             | `0531892c4a6b`  |
| 1685   | Layout 1             | `0531892c4a6b`  |
| 1680   | Layout 1             | `0531892c4a6b`  |
| 1674   | Layout 1             | `0531892c4a6b`  |
| 1668   | Layout 1             | `0531892c4a6b`  |
| 1659   | Layout 1             | `0531892c4a6b`  |
| 1649   | Layout 1             | `0531892c4a6b`  |
| 1642   | Layout 1             | `0531892c4a6b`  |
| 1636   | Layout 1             | `0531892c4a6b`  |
| 1628   | Layout 1             | `0531892c4a6b`  |
| 1622   | Layout 1             | `0531892c4a6b`  |
| 1614   | Layout 1             | `0531892c4a6b`  |
| 1608   | Layout 1             | `0531892c4a6b`  |
| 1602   | Layout 1             | `0531892c4a6b`  |
| 1598   | Layout 1             | `0531892c4a6b`  |
| 1594   | Layout 1             | `0531892c4a6b`  |
| 1590   | Layout 1             | `0531892c4a6b`  |
| 1587   | Layout 1             | `0531892c4a6b`  |
| 1584   | Layout 1             | `0531892c4a6b`  |
| 1579   | Layout 1             | `0531892c4a6b`  |
| 1572   | Layout 1             | `0531892c4a6b`  |
| 1565   | Layout 1             | `0531892c4a6b`  |
| 1559   | Layout 1             | `0531892c4a6b`  |
| 1554   | Layout 1             | `0531892c4a6b`  |
| 1547   | Layout 1             | `0531892c4a6b`  |
| 1537   | Layout 1             | `0531892c4a6b`  |
| 1529   | Layout 1             | `0531892c4a6b`  |
| 1524   | Layout 1             | `0531892c4a6b`  |
| 1519   | Layout 1             | `0531892c4a6b`  |
| 1509   | Layout 1             | `0531892c4a6b`  |
| 1506   | Layout 1             | `0531892c4a6b`  |
| 1504   | Layout 1             | `0531892c4a6b`  |
| 1500   | Layout 1             | `0531892c4a6b`  |
| 1493   | Layout 1             | `0531892c4a6b`  |
| 1489   | Layout 1             | `0531892c4a6b`  |
| 1485   | Layout 1             | `0531892c4a6b`  |
| 1481   | Layout 1             | `0531892c4a6b`  |
| 1474   | Layout 1             | `0531892c4a6b`  |
| 1466   | Layout 1             | `0531892c4a6b`  |
| 1462   | Layout 1             | `0531892c4a6b`  |
| 1459   | Layout 1             | `0531892c4a6b`  |
| 1453   | Layout 1             | `0531892c4a6b`  |
| 1450   | Layout 1             | `0531892c4a6b`  |
| 1445   | Layout 1             | `0531892c4a6b`  |
| 1439   | Layout 1             | `0531892c4a6b`  |
| 1433   | Layout 1             | `0531892c4a6b`  |
| 1430   | Layout 1             | `0531892c4a6b`  |
| 1426   | Layout 1             | `0531892c4a6b`  |
| 1421   | Layout 1             | `0531892c4a6b`  |
| 1417   | No documented layout | `0531892c4a6b`  |
| 1416   | No documented layout | `0531892c4a6b`  |
| 1409   | No documented layout | `0531892c4a6b`  |
| 1405   | No documented layout | `0531892c4a6b`  |
| 1401   | No documented layout | `0531892c4a6b`  |
| 1396   | No documented layout | `0531892c4a6b`  |
| 1391   | No documented layout | `0531892c4a6b`  |
| 1390   | No documented layout | `0531892c4a6b`  |
| 1386   | No documented layout | `0531892c4a6b`  |
| 1381   | No documented layout | `0531892c4a6b`  |
| 1379   | No documented layout | `0531892c4a6b`  |
| 1372   | No documented layout | `0531892c4a6b`  |
| 1366   | No documented layout | `0531892c4a6b`  |
| 1364   | No documented layout | `0531892c4a6b`  |
| 1363   | No documented layout | `0531892c4a6b`  |
| 1360   | No documented layout | `0531892c4a6b`  |
| 1358   | No documented layout | `0531892c4a6b`  |
| 1355   | No documented layout | `0531892c4a6b`  |
| 1351   | No documented layout | `0531892c4a6b`  |
| 1348   | No documented layout | `0531892c4a6b`  |
| 1346   | No documented layout | `0531892c4a6b`  |
| 1341   | No documented layout | `0531892c4a6b`  |
| 1340   | No documented layout | `0531892c4a6b`  |
| 1338   | No documented layout | `0531892c4a6b`  |
| 1335   | No documented layout | `0531892c4a6b`  |
| 1333   | No documented layout | `0531892c4a6b`  |
| 1329   | No documented layout | `0531892c4a6b`  |
| 1327   | No documented layout | `0531892c4a6b`  |
| 1324   | No documented layout | `0531892c4a6b`  |
| 1321   | No documented layout | `0531892c4a6b`  |
| 1319   | No documented layout | `0531892c4a6b`  |
| 1318   | No documented layout | `0531892c4a6b`  |
| 1316   | No documented layout | `0531892c4a6b`  |
| 1313   | No documented layout | `0531892c4a6b`  |
| 1311   | No documented layout | `0531892c4a6b`  |
| 1309   | No documented layout | `0531892c4a6b`  |
| 1304   | No documented layout | `0531892c4a6b`  |
| 1292   | No documented layout | `0531892c4a6b`  |
| 1286   | No documented layout | `0531892c4a6b`  |
| 1280   | No documented layout | `0531892c4a6b`  |
| 1276   | No documented layout | `0531892c4a6b`  |
| 1267   | No documented layout | `0531892c4a6b`  |
| 1261   | No documented layout | `0531892c4a6b`  |
| 1256   | No documented layout | `0531892c4a6b`  |
| 1250   | No documented layout | `0531892c4a6b`  |
| 1246   | No documented layout | `0531892c4a6b`  |
| 1239   | No documented layout | `0531892c4a6b`  |
| 1230   | No documented layout | `0531892c4a6b`  |
| 1226   | No documented layout | `0531892c4a6b`  |
| 1220   | No documented layout | `0531892c4a6b`  |
| 1217   | No documented layout | `0531892c4a6b`  |
| 1211   | No documented layout | `0531892c4a6b`  |
| 1210   | No documented layout | `0531892c4a6b`  |
| 1208   | No documented layout | `0531892c4a6b`  |
| 1203   | No documented layout | `0531892c4a6b`  |
| 1197   | No documented layout | `0531892c4a6b`  |
| 1194   | No documented layout | `0531892c4a6b`  |
| 1192   | No documented layout | `0531892c4a6b`  |
| 1187   | No documented layout | `0531892c4a6b`  |
| 1183   | No documented layout | `0531892c4a6b`  |
| 1177   | No documented layout | `0531892c4a6b`  |
| 1173   | No documented layout | `0531892c4a6b`  |
| 1167   | No documented layout | `0531892c4a6b`  |
| 1164   | No documented layout | `0531892c4a6b`  |
| 1156   | No documented layout | `0531892c4a6b`  |
| 1149   | No documented layout | `0531892c4a6b`  |
| 1144   | No documented layout | `0531892c4a6b`  |
| 1137   | No documented layout | `0531892c4a6b`  |
| 1132   | No documented layout | `0531892c4a6b`  |
| 1127   | No documented layout | `0531892c4a6b`  |
| 1122   | No documented layout | `0531892c4a6b`  |
| 1118   | No documented layout | `0531892c4a6b`  |
| 1114   | No documented layout | `0531892c4a6b`  |
| 1109   | No documented layout | `0531892c4a6b`  |
| 1102   | No documented layout | `0531892c4a6b`  |
| 1096   | No documented layout | `0531892c4a6b`  |
| 1088   | No documented layout | `0531892c4a6b`  |
| 1081   | No documented layout | `0531892c4a6b`  |
| 1076   | No documented layout | `0531892c4a6b`  |
| 1069   | No documented layout | `0531892c4a6b`  |
| 1064   | No documented layout | `0531892c4a6b`  |
| 1058   | No documented layout | `0531892c4a6b`  |
| 1051   | No documented layout | `0531892c4a6b`  |
| 1044   | No documented layout | `0531892c4a6b`  |
| 1036   | No documented layout | `0531892c4a6b`  |
| 1026   | No documented layout | `0531892c4a6b`  |
| 1016   | No documented layout | `0531892c4a6b`  |
| 1009   | No documented layout | `0531892c4a6b`  |
| 1005   | No documented layout | `0531892c4a6b`  |
| 1000   | No documented layout | `0531892c4a6b`  |
| 998    | No documented layout | `0531892c4a6b`  |
| 990    | No documented layout | `0531892c4a6b`  |
| 979    | No documented layout | `0531892c4a6b`  |
| 972    | No documented layout | `0531892c4a6b`  |
| 963    | No documented layout | `0531892c4a6b`  |
| 955    | No documented layout | `0531892c4a6b`  |
| 946    | No documented layout | `0531892c4a6b`  |
| 938    | No documented layout | `0531892c4a6b`  |
| 927    | No documented layout | `0531892c4a6b`  |
| 911    | No documented layout | `0531892c4a6b`  |
| 904    | No documented layout | `0531892c4a6b`  |
| 899    | No documented layout | `0531892c4a6b`  |
| 894    | No documented layout | `0531892c4a6b`  |
| 885    | No documented layout | `0531892c4a6b`  |
| 879    | No documented layout | `0531892c4a6b`  |
| 872    | No documented layout | `0531892c4a6b`  |
| 864    | No documented layout | `0531892c4a6b`  |
| 855    | No documented layout | `0531892c4a6b`  |
| 853    | No documented layout | `0531892c4a6b`  |
| 845    | No documented layout | `0531892c4a6b`  |
| 837    | No documented layout | `0531892c4a6b`  |
| 829    | No documented layout | `0531892c4a6b`  |
| 822    | No documented layout | `0531892c4a6b`  |
| 814    | No documented layout | `0531892c4a6b`  |
| 805    | No documented layout | `0531892c4a6b`  |
| 794    | No documented layout | `0531892c4a6b`  |
| 787    | No documented layout | `0531892c4a6b`  |
| 780    | No documented layout | `0531892c4a6b`  |
| 771    | No documented layout | `0531892c4a6b`  |
| 760    | No documented layout | `0531892c4a6b`  |
| 748    | No documented layout | `0531892c4a6b`  |
| 741    | No documented layout | `0531892c4a6b`  |
| 736    | No documented layout | `0531892c4a6b`  |
| 731    | No documented layout | `0531892c4a6b`  |
| 723    | No documented layout | `0531892c4a6b`  |
| 711    | No documented layout | `0531892c4a6b`  |
| 707    | No documented layout | `0531892c4a6b`  |
| 697    | No documented layout | `0531892c4a6b`  |
| 689    | No documented layout | `0531892c4a6b`  |
| 683    | No documented layout | `0531892c4a6b`  |
| 678    | No documented layout | `0531892c4a6b`  |
| 670    | No documented layout | `0531892c4a6b`  |
| 661    | No documented layout | `0531892c4a6b`  |
| 656    | No documented layout | `0531892c4a6b`  |
| 652    | No documented layout | `0531892c4a6b`  |
| 643    | No documented layout | `0531892c4a6b`  |
| 637    | No documented layout | `0531892c4a6b`  |
| 630    | No documented layout | `0531892c4a6b`  |
| 627    | No documented layout | `0531892c4a6b`  |
| 621    | No documented layout | `0531892c4a6b`  |
| 617    | No documented layout | `0531892c4a6b`  |
| 615    | No documented layout | `0531892c4a6b`  |
| 606    | No documented layout | `0531892c4a6b`  |
| 599    | No documented layout | `0531892c4a6b`  |
| 592    | No documented layout | `0531892c4a6b`  |
| 586    | No documented layout | `0531892c4a6b`  |
| 577    | No documented layout | `0531892c4a6b`  |
| 569    | No documented layout | `0531892c4a6b`  |
| 561    | No documented layout | `0531892c4a6b`  |
| 554    | No documented layout | `0531892c4a6b`  |
| 542    | No documented layout | `0531892c4a6b`  |
| 532    | No documented layout | `0531892c4a6b`  |
| 531    | No documented layout | `0531892c4a6b`  |
| 526    | No documented layout | `0531892c4a6b`  |
| 521    | No documented layout | `0531892c4a6b`  |
| 517    | No documented layout | `0531892c4a6b`  |
| 510    | No documented layout | `0531892c4a6b`  |
| 508    | No documented layout | `0531892c4a6b`  |
| 504    | No documented layout | `0531892c4a6b`  |
| 497    | No documented layout | `0531892c4a6b`  |
| 491    | No documented layout | `0531892c4a6b`  |
| 485    | No documented layout | `0531892c4a6b`  |
| 478    | No documented layout | `0531892c4a6b`  |
| 472    | No documented layout | `0531892c4a6b`  |
| 466    | No documented layout | `0531892c4a6b`  |
| 457    | No documented layout | `0531892c4a6b`  |
| 452    | No documented layout | `0531892c4a6b`  |
| 449    | No documented layout | `0531892c4a6b`  |
| 435    | No documented layout | `0531892c4a6b`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                 |
| ---------------------------- | -------- | -------------------------------------------------------------------- |
| `vehicleskill.dbss`          | Optional | Korean skill names for `basic_learn_skill_keys` and `stallion_skill_keys` when LOC has none |
| `characterstaticoffset.dbss` | Optional | Every `characterstatic.dbss` key, so a `character_id` without a row shows as plain text instead of a link |
| `languagedata_en.loc`        | Optional | Servant names (LOC type 6, `str_id1` = `character_id`) and skill names (LOC type 8, `str_id1` = skill key) |

Client 1784 ships the same records as `servant.dbss` with the index
`servantoffset.dbss` (Layout 1).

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

Client 1784 names the file `servant.dbss`, with the same records, and adds
the index `servantoffset.dbss`.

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
| `+0x02` | u32  | offset       | Where the record's `character_id_dup` starts, 2 bytes into the record |
| `+0x06` | u32  | size         | Record size minus 2, from `character_id_dup` to the record end |

## Field Names

The names follow the `ServantSet_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784, matched value by value against the
official client 1784 `servant.dbss` (333 records, every one in the sheet)
and client 3474 (329 of 419 records in the sheet):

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

The prices are the private server's own; every other column matches all of
client 1784. The client 3474 misses are later changes: 15 dream horses
(Arduanatt, Diné, Doom and their dream and GT versions) have a
`servant_kind_sub` of 1 to 7 where the sheet has 0, Epheria Carrack:
Advance (31054) is a main model and Panokseon (31025) tier 3, and 183 of
the 202 `basic_learn_skill_keys` misses are the sheet's list plus vehicle
skill 4 (Sprint).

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

### The Empty List After the Basic Skills

The game code of client 1784 reads `unknown_basic_learn_skill_keys_00` as a
u8, `unknown_basic_learn_skill_keys_01` as a u32 count and then that many
bytes, the same shape as `basic_learn_skill_max_count` and
`basic_learn_skill_keys` before them. In column order they sit where the
sheet has `specialLearnSkillMaxCount` and `specialLearnSkillKey`. The sheet
holds `1` in `specialLearnSkillMaxCount` on every row and the file `0`, and
the game code of client 1784 has neither column name, so nothing confirms
the names.
