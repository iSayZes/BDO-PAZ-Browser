# `employeespawninfo.dbss` Format

## Purpose

Hire data of the sailors that wait in Velia, Port Epheria and Iliya Island (the client calls sailors "employees"). One row per sailor character `59053` to `59072`: its sailor ID in `employeestaticstatus.bss`, the `employeespawnposition.dbss` spots it can appear on, the item a hire costs, and the line the sailor says when it agrees to be hired or turns the player down. Companion `employeespawninfooffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes | Records                      | Row bytes |
| ------ | -------------- | ------------------------------ | ----- | ---------------------------- | --------- |
| 2      | 3561 and later | `employeespawninfo.dbss`       | 3,742 | 20 Hire Block, 20 Sailor Row | 44        |
| 2      | 3561 and later | `employeespawninfooffset.dbss` | 244   | 20 Offset Row                | 12        |
| 1      | 1280 to 3537   | `employeespawninfo.dbss`       | 3,702 | 20 Hire Block, 20 Sailor Row | 44        |
| 1      | 1280 to 3537   | `employeespawninfooffset.dbss` | 204   | 20 Offset Row                | 10        |

| Layout | File                           | Known           | Unknown       |
| ------ | ------------------------------ | --------------- | ------------- |
| 2      | `employeespawninfo.dbss`       | 3,102 B (82.9%) | 640 B (17.1%) |
| 2      | `employeespawninfooffset.dbss` | 244 B (100.0%)  | 0 B (0.0%)    |
| 1      | `employeespawninfo.dbss`       | 3,062 B (82.7%) | 640 B (17.3%) |
| 1      | `employeespawninfooffset.dbss` | 204 B (100.0%)  | 0 B (0.0%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `ce1a0562b979`  |
| 3537   | Layout 1             | `ce1a0562b979`  |
| 3483   | Layout 1             | `1b290b0108e7`  |
| 3482   | Layout 1             | `ce1a0562b979`  |
| 3474   | Layout 1             | `ce1a0562b979`  |
| 3473   | Layout 1             | `ce1a0562b979`  |
| 3464   | Layout 1             | `ce1a0562b979`  |
| 3458   | Layout 1             | `ce1a0562b979`  |
| 3454   | Layout 1             | `ce1a0562b979`  |
| 3444   | Layout 1             | `ce1a0562b979`  |
| 3435   | Layout 1             | `ce1a0562b979`  |
| 3426   | Layout 1             | `ce1a0562b979`  |
| 3418   | Layout 1             | `ce1a0562b979`  |
| 3412   | Layout 1             | `ce1a0562b979`  |
| 3402   | Layout 1             | `ce1a0562b979`  |
| 3396   | Layout 1             | `ce1a0562b979`  |
| 3387   | Layout 1             | `ce1a0562b979`  |
| 3381   | Layout 1             | `ce1a0562b979`  |
| 3373   | Layout 1             | `ce1a0562b979`  |
| 3364   | Layout 1             | `ce1a0562b979`  |
| 3356   | Layout 1             | `ce1a0562b979`  |
| 3349   | Layout 1             | `ce1a0562b979`  |
| 3342   | Layout 1             | `ce1a0562b979`  |
| 3335   | Layout 1             | `ce1a0562b979`  |
| 3326   | Layout 1             | `ce1a0562b979`  |
| 3321   | Layout 1             | `ce1a0562b979`  |
| 3314   | Layout 1             | `ce1a0562b979`  |
| 3303   | Layout 1             | `ce1a0562b979`  |
| 3302   | Layout 1             | `ce1a0562b979`  |
| 3293   | Layout 1             | `ce1a0562b979`  |
| 3283   | Layout 1             | `ce1a0562b979`  |
| 3275   | Layout 1             | `ce1a0562b979`  |
| 3267   | Layout 1             | `ce1a0562b979`  |
| 3258   | Layout 1             | `ce1a0562b979`  |
| 3251   | Layout 1             | `ce1a0562b979`  |
| 3242   | Layout 1             | `ce1a0562b979`  |
| 3235   | Layout 1             | `ce1a0562b979`  |
| 3229   | Layout 1             | `ce1a0562b979`  |
| 3212   | Layout 1             | `ce1a0562b979`  |
| 3203   | Layout 1             | `ce1a0562b979`  |
| 3193   | Layout 1             | `ce1a0562b979`  |
| 3186   | Layout 1             | `ce1a0562b979`  |
| 3177   | Layout 1             | `ce1a0562b979`  |
| 3169   | Layout 1             | `ce1a0562b979`  |
| 3158   | Layout 1             | `ce1a0562b979`  |
| 3151   | Layout 1             | `ce1a0562b979`  |
| 3144   | Layout 1             | `ce1a0562b979`  |
| 3133   | Layout 1             | `ce1a0562b979`  |
| 3125   | Layout 1             | `ce1a0562b979`  |
| 3118   | Layout 1             | `ce1a0562b979`  |
| 3111   | Layout 1             | `ce1a0562b979`  |
| 3103   | Layout 1             | `ce1a0562b979`  |
| 3095   | Layout 1             | `ce1a0562b979`  |
| 3086   | Layout 1             | `ce1a0562b979`  |
| 3072   | Layout 1             | `ce1a0562b979`  |
| 3062   | Layout 1             | `ce1a0562b979`  |
| 3052   | Layout 1             | `ce1a0562b979`  |
| 3045   | Layout 1             | `ce1a0562b979`  |
| 3037   | Layout 1             | `ce1a0562b979`  |
| 3030   | Layout 1             | `ce1a0562b979`  |
| 3021   | Layout 1             | `ce1a0562b979`  |
| 3012   | Layout 1             | `ce1a0562b979`  |
| 3002   | Layout 1             | `ce1a0562b979`  |
| 2995   | Layout 1             | `ce1a0562b979`  |
| 2987   | Layout 1             | `ce1a0562b979`  |
| 2978   | Layout 1             | `ce1a0562b979`  |
| 2970   | Layout 1             | `ce1a0562b979`  |
| 2959   | Layout 1             | `ce1a0562b979`  |
| 2951   | Layout 1             | `ce1a0562b979`  |
| 2942   | Layout 1             | `ce1a0562b979`  |
| 2935   | Layout 1             | `ce1a0562b979`  |
| 2932   | Layout 1             | `ce1a0562b979`  |
| 2923   | Layout 1             | `ce1a0562b979`  |
| 2919   | Layout 1             | `ce1a0562b979`  |
| 2907   | Layout 1             | `ce1a0562b979`  |
| 2900   | Layout 1             | `ce1a0562b979`  |
| 2891   | Layout 1             | `ce1a0562b979`  |
| 2882   | Layout 1             | `ce1a0562b979`  |
| 2872   | Layout 1             | `ce1a0562b979`  |
| 2863   | Layout 1             | `ce1a0562b979`  |
| 2855   | Layout 1             | `ce1a0562b979`  |
| 2849   | Layout 1             | `ce1a0562b979`  |
| 2844   | Layout 1             | `ce1a0562b979`  |
| 2834   | Layout 1             | `ce1a0562b979`  |
| 2825   | Layout 1             | `ce1a0562b979`  |
| 2819   | Layout 1             | `ce1a0562b979`  |
| 2811   | Layout 1             | `ce1a0562b979`  |
| 2803   | Layout 1             | `ce1a0562b979`  |
| 2794   | Layout 1             | `ce1a0562b979`  |
| 2783   | Layout 1             | `ce1a0562b979`  |
| 2774   | Layout 1             | `ce1a0562b979`  |
| 2765   | Layout 1             | `ce1a0562b979`  |
| 2756   | Layout 1             | `ce1a0562b979`  |
| 2750   | Layout 1             | `ce1a0562b979`  |
| 2743   | Layout 1             | `ce1a0562b979`  |
| 2736   | Layout 1             | `ce1a0562b979`  |
| 2726   | Layout 1             | `ce1a0562b979`  |
| 2717   | Layout 1             | `ce1a0562b979`  |
| 2709   | Layout 1             | `ce1a0562b979`  |
| 2703   | Layout 1             | `ce1a0562b979`  |
| 2695   | Layout 1             | `ce1a0562b979`  |
| 2684   | Layout 1             | `ce1a0562b979`  |
| 2672   | Layout 1             | `ce1a0562b979`  |
| 2665   | Layout 1             | `ce1a0562b979`  |
| 2657   | Layout 1             | `ce1a0562b979`  |
| 2649   | Layout 1             | `ce1a0562b979`  |
| 2644   | Layout 1             | `ce1a0562b979`  |
| 2637   | Layout 1             | `ce1a0562b979`  |
| 2629   | Layout 1             | `ce1a0562b979`  |
| 2619   | Layout 1             | `ce1a0562b979`  |
| 2612   | Layout 1             | `ce1a0562b979`  |
| 2606   | Layout 1             | `ce1a0562b979`  |
| 2602   | Layout 1             | `ce1a0562b979`  |
| 2601   | Layout 1             | `ce1a0562b979`  |
| 2592   | Layout 1             | `ce1a0562b979`  |
| 2583   | Layout 1             | `ce1a0562b979`  |
| 2575   | Layout 1             | `ce1a0562b979`  |
| 2567   | Layout 1             | `ce1a0562b979`  |
| 2560   | Layout 1             | `ce1a0562b979`  |
| 2553   | Layout 1             | `ce1a0562b979`  |
| 2545   | Layout 1             | `ce1a0562b979`  |
| 2538   | Layout 1             | `ce1a0562b979`  |
| 2529   | Layout 1             | `ce1a0562b979`  |
| 2519   | Layout 1             | `ce1a0562b979`  |
| 2513   | Layout 1             | `ce1a0562b979`  |
| 2510   | Layout 1             | `ce1a0562b979`  |
| 2507   | Layout 1             | `ce1a0562b979`  |
| 2503   | Layout 1             | `ce1a0562b979`  |
| 2498   | Layout 1             | `ce1a0562b979`  |
| 2492   | Layout 1             | `ce1a0562b979`  |
| 2487   | Layout 1             | `ce1a0562b979`  |
| 2480   | Layout 1             | `ce1a0562b979`  |
| 2474   | Layout 1             | `ce1a0562b979`  |
| 2468   | Layout 1             | `ce1a0562b979`  |
| 2460   | Layout 1             | `ce1a0562b979`  |
| 2453   | Layout 1             | `ce1a0562b979`  |
| 2444   | Layout 1             | `ce1a0562b979`  |
| 2438   | Layout 1             | `ce1a0562b979`  |
| 2434   | Layout 1             | `ce1a0562b979`  |
| 2429   | Layout 1             | `ce1a0562b979`  |
| 2421   | Layout 1             | `ce1a0562b979`  |
| 2414   | Layout 1             | `ce1a0562b979`  |
| 2407   | Layout 1             | `ce1a0562b979`  |
| 2401   | Layout 1             | `ce1a0562b979`  |
| 2397   | Layout 1             | `ce1a0562b979`  |
| 2393   | Layout 1             | `ce1a0562b979`  |
| 2384   | Layout 1             | `ce1a0562b979`  |
| 2378   | Layout 1             | `ce1a0562b979`  |
| 2372   | Layout 1             | `ce1a0562b979`  |
| 2358   | Layout 1             | `ce1a0562b979`  |
| 2352   | Layout 1             | `ce1a0562b979`  |
| 2347   | Layout 1             | `ce1a0562b979`  |
| 2343   | Layout 1             | `ce1a0562b979`  |
| 2335   | Layout 1             | `ce1a0562b979`  |
| 2327   | Layout 1             | `ce1a0562b979`  |
| 2324   | Layout 1             | `ce1a0562b979`  |
| 2319   | Layout 1             | `ce1a0562b979`  |
| 2313   | Layout 1             | `ce1a0562b979`  |
| 2308   | Layout 1             | `ce1a0562b979`  |
| 2302   | Layout 1             | `ce1a0562b979`  |
| 2295   | Layout 1             | `ce1a0562b979`  |
| 2290   | Layout 1             | `ce1a0562b979`  |
| 2284   | Layout 1             | `ce1a0562b979`  |
| 2276   | Layout 1             | `ce1a0562b979`  |
| 2269   | Layout 1             | `ce1a0562b979`  |
| 2259   | Layout 1             | `ce1a0562b979`  |
| 2250   | Layout 1             | `ce1a0562b979`  |
| 2243   | Layout 1             | `ce1a0562b979`  |
| 2235   | Layout 1             | `ce1a0562b979`  |
| 2229   | Layout 1             | `ce1a0562b979`  |
| 2224   | Layout 1             | `ce1a0562b979`  |
| 2218   | Layout 1             | `ce1a0562b979`  |
| 2215   | Layout 1             | `ce1a0562b979`  |
| 2207   | Layout 1             | `ce1a0562b979`  |
| 2203   | Layout 1             | `ce1a0562b979`  |
| 2196   | Layout 1             | `ce1a0562b979`  |
| 2192   | Layout 1             | `ce1a0562b979`  |
| 2189   | Layout 1             | `ce1a0562b979`  |
| 2183   | Layout 1             | `ce1a0562b979`  |
| 2179   | Layout 1             | `ce1a0562b979`  |
| 2171   | Layout 1             | `ce1a0562b979`  |
| 2163   | Layout 1             | `ce1a0562b979`  |
| 2156   | Layout 1             | `ce1a0562b979`  |
| 2151   | Layout 1             | `ce1a0562b979`  |
| 2147   | Layout 1             | `ce1a0562b979`  |
| 2142   | Layout 1             | `ce1a0562b979`  |
| 2138   | Layout 1             | `ce1a0562b979`  |
| 2134   | Layout 1             | `ce1a0562b979`  |
| 2130   | Layout 1             | `ce1a0562b979`  |
| 2122   | Layout 1             | `ce1a0562b979`  |
| 2107   | Layout 1             | `ce1a0562b979`  |
| 2098   | Layout 1             | `ce1a0562b979`  |
| 2089   | Layout 1             | `ce1a0562b979`  |
| 2081   | Layout 1             | `ce1a0562b979`  |
| 2073   | Layout 1             | `ce1a0562b979`  |
| 2067   | Layout 1             | `ce1a0562b979`  |
| 2063   | Layout 1             | `ce1a0562b979`  |
| 2059   | Layout 1             | `ce1a0562b979`  |
| 2052   | Layout 1             | `ce1a0562b979`  |
| 2044   | Layout 1             | `ce1a0562b979`  |
| 2039   | Layout 1             | `ce1a0562b979`  |
| 2032   | Layout 1             | `ce1a0562b979`  |
| 2025   | Layout 1             | `ce1a0562b979`  |
| 2011   | Layout 1             | `ce1a0562b979`  |
| 2005   | Layout 1             | `ce1a0562b979`  |
| 2000   | Layout 1             | `ce1a0562b979`  |
| 1996   | Layout 1             | `ce1a0562b979`  |
| 1991   | Layout 1             | `ce1a0562b979`  |
| 1985   | Layout 1             | `ce1a0562b979`  |
| 1980   | Layout 1             | `ce1a0562b979`  |
| 1969   | Layout 1             | `ce1a0562b979`  |
| 1964   | Layout 1             | `ce1a0562b979`  |
| 1958   | Layout 1             | `ce1a0562b979`  |
| 1950   | Layout 1             | `ce1a0562b979`  |
| 1945   | Layout 1             | `ce1a0562b979`  |
| 1937   | Layout 1             | `ce1a0562b979`  |
| 1933   | Layout 1             | `ce1a0562b979`  |
| 1927   | Layout 1             | `ce1a0562b979`  |
| 1921   | Layout 1             | `ce1a0562b979`  |
| 1914   | Layout 1             | `ce1a0562b979`  |
| 1908   | Layout 1             | `ce1a0562b979`  |
| 1897   | Layout 1             | `ce1a0562b979`  |
| 1892   | Layout 1             | `ce1a0562b979`  |
| 1886   | Layout 1             | `ce1a0562b979`  |
| 1881   | Layout 1             | `ce1a0562b979`  |
| 1871   | Layout 1             | `ce1a0562b979`  |
| 1866   | Layout 1             | `ce1a0562b979`  |
| 1862   | Layout 1             | `ce1a0562b979`  |
| 1854   | Layout 1             | `ce1a0562b979`  |
| 1846   | Layout 1             | `ce1a0562b979`  |
| 1838   | Layout 1             | `ce1a0562b979`  |
| 1832   | Layout 1             | `ce1a0562b979`  |
| 1826   | Layout 1             | `ce1a0562b979`  |
| 1822   | Layout 1             | `ce1a0562b979`  |
| 1818   | Layout 1             | `ce1a0562b979`  |
| 1804   | Layout 1             | `ce1a0562b979`  |
| 1794   | Layout 1             | `ce1a0562b979`  |
| 1790   | Layout 1             | `ce1a0562b979`  |
| 1784   | Layout 1             | `ce1a0562b979`  |
| 1774   | Layout 1             | `ce1a0562b979`  |
| 1771   | Layout 1             | `ce1a0562b979`  |
| 1762   | Layout 1             | `ce1a0562b979`  |
| 1759   | Layout 1             | `ce1a0562b979`  |
| 1754   | Layout 1             | `ce1a0562b979`  |
| 1749   | Layout 1             | `ce1a0562b979`  |
| 1743   | Layout 1             | `ce1a0562b979`  |
| 1737   | Layout 1             | `ce1a0562b979`  |
| 1731   | Layout 1             | `ce1a0562b979`  |
| 1725   | Layout 1             | `ce1a0562b979`  |
| 1717   | Layout 1             | `ce1a0562b979`  |
| 1710   | Layout 1             | `ce1a0562b979`  |
| 1704   | Layout 1             | `ce1a0562b979`  |
| 1698   | Layout 1             | `ce1a0562b979`  |
| 1690   | Layout 1             | `ce1a0562b979`  |
| 1685   | Layout 1             | `ce1a0562b979`  |
| 1680   | Layout 1             | `ce1a0562b979`  |
| 1674   | Layout 1             | `ce1a0562b979`  |
| 1668   | Layout 1             | `ce1a0562b979`  |
| 1659   | Layout 1             | `ce1a0562b979`  |
| 1649   | Layout 1             | `ce1a0562b979`  |
| 1642   | Layout 1             | `ce1a0562b979`  |
| 1636   | Layout 1             | `ce1a0562b979`  |
| 1628   | Layout 1             | `ce1a0562b979`  |
| 1622   | Layout 1             | `ce1a0562b979`  |
| 1614   | Layout 1             | `ce1a0562b979`  |
| 1608   | Layout 1             | `ce1a0562b979`  |
| 1602   | Layout 1             | `ce1a0562b979`  |
| 1598   | Layout 1             | `ce1a0562b979`  |
| 1594   | Layout 1             | `ce1a0562b979`  |
| 1590   | Layout 1             | `ce1a0562b979`  |
| 1587   | Layout 1             | `ce1a0562b979`  |
| 1584   | Layout 1             | `ce1a0562b979`  |
| 1579   | Layout 1             | `ce1a0562b979`  |
| 1572   | Layout 1             | `ce1a0562b979`  |
| 1565   | Layout 1             | `ce1a0562b979`  |
| 1559   | Layout 1             | `ce1a0562b979`  |
| 1554   | Layout 1             | `ce1a0562b979`  |
| 1547   | Layout 1             | `ce1a0562b979`  |
| 1537   | Layout 1             | `ce1a0562b979`  |
| 1529   | Layout 1             | `ce1a0562b979`  |
| 1524   | Layout 1             | `ce1a0562b979`  |
| 1519   | Layout 1             | `ce1a0562b979`  |
| 1509   | Layout 1             | `ce1a0562b979`  |
| 1506   | Layout 1             | `ce1a0562b979`  |
| 1504   | Layout 1             | `ce1a0562b979`  |
| 1500   | Layout 1             | `ce1a0562b979`  |
| 1493   | Layout 1             | `ce1a0562b979`  |
| 1489   | Layout 1             | `ce1a0562b979`  |
| 1485   | Layout 1             | `ce1a0562b979`  |
| 1481   | Layout 1             | `ce1a0562b979`  |
| 1474   | Layout 1             | `ce1a0562b979`  |
| 1466   | Layout 1             | `ce1a0562b979`  |
| 1462   | Layout 1             | `ce1a0562b979`  |
| 1459   | Layout 1             | `ce1a0562b979`  |
| 1453   | Layout 1             | `ce1a0562b979`  |
| 1450   | Layout 1             | `ce1a0562b979`  |
| 1445   | Layout 1             | `ce1a0562b979`  |
| 1439   | Layout 1             | `ce1a0562b979`  |
| 1433   | Layout 1             | `ce1a0562b979`  |
| 1430   | Layout 1             | `ce1a0562b979`  |
| 1426   | Layout 1             | `ce1a0562b979`  |
| 1421   | Layout 1             | `ce1a0562b979`  |
| 1417   | Layout 1             | `ce1a0562b979`  |
| 1416   | Layout 1             | `ce1a0562b979`  |
| 1409   | Layout 1             | `ce1a0562b979`  |
| 1405   | Layout 1             | `ce1a0562b979`  |
| 1401   | Layout 1             | `ce1a0562b979`  |
| 1396   | Layout 1             | `ce1a0562b979`  |
| 1391   | Layout 1             | `ce1a0562b979`  |
| 1390   | Layout 1             | `ce1a0562b979`  |
| 1386   | Layout 1             | `ce1a0562b979`  |
| 1381   | Layout 1             | `ce1a0562b979`  |
| 1379   | Layout 1             | `ce1a0562b979`  |
| 1372   | Layout 1             | `ce1a0562b979`  |
| 1366   | Layout 1             | `ce1a0562b979`  |
| 1364   | Layout 1             | `ce1a0562b979`  |
| 1363   | Layout 1             | `ce1a0562b979`  |
| 1360   | Layout 1             | `ce1a0562b979`  |
| 1358   | Layout 1             | `ce1a0562b979`  |
| 1355   | Layout 1             | `ce1a0562b979`  |
| 1351   | Layout 1             | `ce1a0562b979`  |
| 1348   | Layout 1             | `ce1a0562b979`  |
| 1346   | Layout 1             | `ce1a0562b979`  |
| 1341   | Layout 1             | `ce1a0562b979`  |
| 1340   | Layout 1             | `ce1a0562b979`  |
| 1338   | Layout 1             | `ce1a0562b979`  |
| 1335   | Layout 1             | `ce1a0562b979`  |
| 1333   | Layout 1             | `ce1a0562b979`  |
| 1329   | Layout 1             | `ce1a0562b979`  |
| 1327   | Layout 1             | `ce1a0562b979`  |
| 1324   | Layout 1             | `ce1a0562b979`  |
| 1321   | Layout 1             | `ce1a0562b979`  |
| 1319   | Layout 1             | `ce1a0562b979`  |
| 1318   | Layout 1             | `ce1a0562b979`  |
| 1316   | Layout 1             | `ce1a0562b979`  |
| 1313   | Layout 1             | `ce1a0562b979`  |
| 1311   | Layout 1             | `ce1a0562b979`  |
| 1309   | Layout 1             | `ce1a0562b979`  |
| 1304   | Layout 1             | `ce1a0562b979`  |
| 1292   | Layout 1             | `ce1a0562b979`  |
| 1286   | Layout 1             | `ce1a0562b979`  |
| 1280   | Layout 1             | `ce1a0562b979`  |
| 1276   | No documented layout | `ce1a0562b979`  |
| 1267   | No documented layout | `ce1a0562b979`  |
| 1261   | No file              | `ce1a0562b979`  |
| 1256   | No file              | `ce1a0562b979`  |
| 1250   | No file              | `ce1a0562b979`  |
| 1246   | No file              | `ce1a0562b979`  |
| 1239   | No file              | `ce1a0562b979`  |
| 1230   | No file              | `ce1a0562b979`  |
| 1226   | No file              | `ce1a0562b979`  |
| 1220   | No file              | `ce1a0562b979`  |
| 1217   | No file              | `ce1a0562b979`  |
| 1211   | No file              | `ce1a0562b979`  |
| 1210   | No file              | `ce1a0562b979`  |
| 1208   | No file              | `ce1a0562b979`  |
| 1203   | No file              | `ce1a0562b979`  |
| 1197   | No file              | `ce1a0562b979`  |
| 1194   | No file              | `ce1a0562b979`  |
| 1192   | No file              | `ce1a0562b979`  |
| 1187   | No file              | `ce1a0562b979`  |
| 1183   | No file              | `ce1a0562b979`  |
| 1177   | No file              | `ce1a0562b979`  |
| 1173   | No file              | `ce1a0562b979`  |
| 1167   | No file              | `ce1a0562b979`  |
| 1164   | No file              | `ce1a0562b979`  |
| 1156   | No file              | `ce1a0562b979`  |
| 1149   | No file              | `ce1a0562b979`  |
| 1144   | No file              | `ce1a0562b979`  |
| 1137   | No file              | `ce1a0562b979`  |
| 1132   | No file              | `ce1a0562b979`  |
| 1127   | No file              | `ce1a0562b979`  |
| 1122   | No file              | `ce1a0562b979`  |
| 1118   | No file              | `ce1a0562b979`  |
| 1114   | No file              | `ce1a0562b979`  |
| 1109   | No file              | `ce1a0562b979`  |
| 1102   | No file              | `ce1a0562b979`  |
| 1096   | No file              | `ce1a0562b979`  |
| 1088   | No file              | `ce1a0562b979`  |
| 1081   | No file              | `ce1a0562b979`  |
| 1076   | No file              | `ce1a0562b979`  |
| 1069   | No file              | `ce1a0562b979`  |
| 1064   | No file              | `ce1a0562b979`  |
| 1058   | No file              | `ce1a0562b979`  |
| 1051   | No file              | `ce1a0562b979`  |
| 1044   | No file              | `ce1a0562b979`  |
| 1036   | No file              | `ce1a0562b979`  |
| 1026   | No file              | `ce1a0562b979`  |
| 1016   | No file              | `ce1a0562b979`  |
| 1009   | No file              | `ce1a0562b979`  |
| 1005   | No file              | `ce1a0562b979`  |
| 1000   | No file              | `ce1a0562b979`  |
| 998    | No file              | `ce1a0562b979`  |
| 990    | No file              | `ce1a0562b979`  |
| 979    | No file              | `ce1a0562b979`  |
| 972    | No file              | `ce1a0562b979`  |
| 963    | No file              | `ce1a0562b979`  |
| 955    | No file              | `ce1a0562b979`  |
| 946    | No file              | `ce1a0562b979`  |
| 938    | No file              | `ce1a0562b979`  |
| 927    | No file              | `ce1a0562b979`  |
| 911    | No file              | `ce1a0562b979`  |
| 904    | No file              | `ce1a0562b979`  |
| 899    | No file              | `ce1a0562b979`  |
| 894    | No file              | `ce1a0562b979`  |
| 885    | No file              | `ce1a0562b979`  |
| 879    | No file              | `ce1a0562b979`  |
| 872    | No file              | `ce1a0562b979`  |
| 864    | No file              | `ce1a0562b979`  |
| 855    | No file              | `ce1a0562b979`  |
| 853    | No file              | `ce1a0562b979`  |
| 845    | No file              | `ce1a0562b979`  |
| 837    | No file              | `ce1a0562b979`  |
| 829    | No file              | `ce1a0562b979`  |
| 822    | No file              | `ce1a0562b979`  |
| 814    | No file              | `ce1a0562b979`  |
| 805    | No file              | `ce1a0562b979`  |
| 794    | No file              | `ce1a0562b979`  |
| 787    | No file              | `ce1a0562b979`  |
| 780    | No file              | `ce1a0562b979`  |
| 771    | No file              | `ce1a0562b979`  |
| 760    | No file              | `ce1a0562b979`  |
| 748    | No file              | `ce1a0562b979`  |
| 741    | No file              | `ce1a0562b979`  |
| 736    | No file              | `ce1a0562b979`  |
| 731    | No file              | `ce1a0562b979`  |
| 723    | No file              | `ce1a0562b979`  |
| 711    | No file              | `ce1a0562b979`  |
| 707    | No file              | `ce1a0562b979`  |
| 697    | No file              | `ce1a0562b979`  |
| 689    | No file              | `ce1a0562b979`  |
| 683    | No file              | `ce1a0562b979`  |
| 678    | No file              | `ce1a0562b979`  |
| 670    | No file              | `ce1a0562b979`  |
| 661    | No file              | `ce1a0562b979`  |
| 656    | No file              | `ce1a0562b979`  |
| 652    | No file              | `ce1a0562b979`  |
| 643    | No file              | `ce1a0562b979`  |
| 637    | No file              | `ce1a0562b979`  |
| 630    | No file              | `ce1a0562b979`  |
| 627    | No file              | `ce1a0562b979`  |
| 621    | No file              | `ce1a0562b979`  |
| 617    | No file              | `ce1a0562b979`  |
| 615    | No file              | `ce1a0562b979`  |
| 606    | No file              | `ce1a0562b979`  |
| 599    | No file              | `ce1a0562b979`  |
| 592    | No file              | `ce1a0562b979`  |
| 586    | No file              | `ce1a0562b979`  |
| 577    | No file              | `ce1a0562b979`  |
| 569    | No file              | `ce1a0562b979`  |
| 561    | No file              | `ce1a0562b979`  |
| 554    | No file              | `ce1a0562b979`  |
| 542    | No file              | `ce1a0562b979`  |
| 532    | No file              | `ce1a0562b979`  |
| 531    | No file              | `ce1a0562b979`  |
| 526    | No file              | `ce1a0562b979`  |
| 521    | No file              | `ce1a0562b979`  |
| 517    | No file              | `ce1a0562b979`  |
| 510    | No file              | `ce1a0562b979`  |
| 508    | No file              | `ce1a0562b979`  |
| 504    | No file              | `ce1a0562b979`  |
| 497    | No file              | `ce1a0562b979`  |
| 491    | No file              | `ce1a0562b979`  |
| 485    | No file              | `ce1a0562b979`  |
| 478    | No file              | `ce1a0562b979`  |
| 472    | No file              | `ce1a0562b979`  |
| 466    | No file              | `ce1a0562b979`  |
| 457    | No file              | `ce1a0562b979`  |
| 452    | No file              | `ce1a0562b979`  |
| 449    | No file              | `ce1a0562b979`  |
| 435    | No file              | `ce1a0562b979`  |

<!-- versions:end -->

## Companion Files

| File                               | Required | Role                                                                     |
| ---------------------------------- | -------- | ------------------------------------------------------------------------ |
| `employeespawninfooffset.dbss`     | Required | `character_key -> (offset, size)` of every row                           |
| `employeespawnposition.dbss`       | Optional | Region of each spawn position, for the Towns column                       |
| `employeespawnpositionoffset.dbss` | Optional | Offset table of `employeespawnposition.dbss`                              |
| `languagedata_en.loc`              | Optional | Sailor name and title (type 6), accept and refuse lines (type 70), item name (type 0), region names (type 17) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset  | Type              | Field | Notes                                                       |
| ------- | ----------------- | ----- | ----------------------------------------------------------- |
| `+0x00` | u32               | count | Number of rows (observed: 20)                               |
| `+0x04` | Sailor Row[count] | rows  | `count` variable-length rows, read through the offset table |

The rows follow each other with no gap and end at the end of the file (3,742 bytes on client 3561).

### Sailor Row (variable: 76 bytes + spawn keys and text)

| Offset                     | Type             | Field                        | Notes                                                                           |
| -------------------------- | ---------------- | ---------------------------- | ------------------------------------------------------------------------------- |
| `+0x00`                    | u32              | character_key                | Row key; the sailor character, `59053` to `59072`                               |
| `+0x04`                    | u32              | employee_key                 | Sailor ID in `employeestaticstatus.bss` (`1` to `20`, the same character there) |
| `+0x08`                    | u32              | spawn_count                  | Number of spawn positions, `1` or `2`                                           |
| `+0x0C`                    | u32[spawn_count] | spawn_position_keys          | Keys of `employeespawnposition.dbss` rows                                       |
| `spawn_position_keys+0x00` | Hire Block       | hire                         | See Hire Block                                                                  |
| `spawn_position_keys+0x2C` | str16            | accept_text_kr               | Korean line when the sailor agrees to be hired; u64 length in UTF-16 units      |
| `accept_text_kr+0x00`      | str16            | refuse_text_kr               | Korean line when the sailor turns the player down                               |
| `refuse_text_kr+0x00`      | u32              | unknown_after_refuse_text_kr | Always `0`; the row ends after it                                               |

The inline text holds real line breaks (`0x0A`), not the `\n` escape of `buff.dbss` and `skill.dbss`.

Earlier versions of this doc called `unknown_after_refuse_text_kr` `terminator`.

### Hire Block (44 bytes)

Offsets count from the end of `spawn_position_keys`. Every row of client 3458 holds the same 44 bytes.

| Offset  | Type | Field           | Notes                                                            |
| ------- | ---- | --------------- | ---------------------------------------------------------------- |
| `+0x00` | u32  | unknown_00      | Always `0`                                                       |
| `+0x04` | u32  | unknown_04      | Always `0`                                                       |
| `+0x08` | u32  | unknown_08      | Always `0`                                                       |
| `+0x0C` | u32  | unknown_0c      | Always `0`                                                       |
| `+0x10` | u32  | respawn_time_s  | Always `3600`; seconds, the one-hour sailor respawn time in game |
| `+0x14` | u32  | unknown_14      | Always `0`                                                       |
| `+0x18` | u32  | unknown_18      | Always `1000000`; see Open Questions                             |
| `+0x1C` | u32  | hire_item_key   | Always `752030`, Sailor Contract Certificate (LOC type 0)        |
| `+0x20` | u64  | hire_item_count | Always `1`                                                       |
| `+0x28` | u32  | unknown_28      | Always `1000000`; see Open Questions                             |

The item text of `752030` reads "A certificate required for hiring a sailor", and the grumpygreen.cricket sailor guide states one certificate per hired sailor, which matches `hire_item_count` `1`. Item counts are 64-bit in the client (`getNeedItemCount_s64` in `panel_dialog_employee_hireitem_all_1.luac`); the upper half of `hire_item_count` is `0` on every row, so a u32 count and a zero u32 would read the same.

### `employeespawninfooffset.dbss`

Bare offset table into `employeespawninfo.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                             |
| ------- | ----------------- | ----- | ------------------------------------------------- |
| `+0x00` | u32               | count | Number of offset rows; equals the main file count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                                    |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                            |
| ------- | ---- | ------------- | ------------------------------------------------ |
| `+0x00` | u32  | character_key | Key of the row it points at                      |
| `+0x04` | u32  | data_offset   | Absolute byte offset in `employeespawninfo.dbss` |
| `+0x08` | u32  | data_size     | Row size in bytes, `138` to `238` on client 3561 |

The rows are in file order, which is not key order (59061, 59053, 59055, 59064, ...). The parser reads the main file through these rows, checks that every row holds the key of the offset row that points at it, and checks that the row ends exactly at `data_offset + data_size`.

## Layout 1

`character_key` is a u16.

### Sailor Row (variable: 74 bytes + spawn keys and text)

| Offset                     | Type             | Field                        | Notes                                                                           |
| -------------------------- | ---------------- | ---------------------------- | ------------------------------------------------------------------------------- |
| `+0x00`                    | u16              | character_key | |
| `+0x02`                    | u32              | employee_key | |
| `+0x06`                    | u32              | spawn_count | |
| `+0x0A`                    | u32[spawn_count] | spawn_position_keys | |
| `spawn_position_keys+0x00` | Hire Block       | hire | |
| `spawn_position_keys+0x2C` | str16            | accept_text_kr | |
| `accept_text_kr+0x00`      | str16            | refuse_text_kr | |
| `refuse_text_kr+0x00`      | u32              | unknown_after_refuse_text_kr | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                            |
| ------- | ---- | ------------- | ------------------------------------------------ |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Localization

| Text            | LOC key                                                  |
| --------------- | -------------------------------------------------------- |
| Name            | type 6, `str_id1` = `character_key`, `str_id4` 0 (`Sailor`) |
| Title           | type 6, `str_id1` = `character_key`, `str_id4` 1 (`<Ambitious>`) |
| Accept line     | type 70, `str_id1` = `character_key`, `str_id4` 0         |
| Refuse line     | type 70, `str_id1` = `character_key`, `str_id4` 1         |
| Hire item       | type 0, `str_id1` = `hire_item_key`                       |
| Town            | type 17, `str_id1` = `region_key` of the spawn position   |

LOC type 70 holds exactly these 40 lines on client 3458, `str_id4` 0 and 1 for each of the 20 characters. The English line matches the inline Korean one (59053: "I will get rid of all the prejudice you have on Goblins." for "고블린에 대한 편견을 다 없애드리지요."). The handler shows the LOC text and falls back to the inline Korean. Without LOC the Name and Title columns show the Korean `characterstatic.dbss` name and title (`59053` `선원 <욕심 있는>`).

## Notes

- `employee_key` is the sailor ID of `employeestaticstatus.bss`: all 20 rows match its level 1 row for the same character (`1` = `59053` to `20` = `59072`). Sailors `21` to `23` of that table (`59101`, `59227`, `59228`) and the First Mates have no row here; they are not hired in a port town.
- The spawn positions of each sailor agree with the location chart of the grumpygreen.cricket sailor guide for 19 of 20 sailors (Ambitious: Velia and Port Epheria; Born in the Sea: Iliya Island; Quick-Witted: Velia and Iliya Island). The guide lists Tenacious (`59062`, positions `2` and `42`) in Velia only.
- Every row has one or two spawn positions, and every two-position row names two different towns.
- The `employeespawnposition.dbss` handler reads this file as an optional companion for its Sailors column (see [employeespawnposition](employeespawnposition_dbss.md)).

## Open Questions

### unknown_18 and unknown_28

Both store `1000000`, which is the client's 100% for rates stored out of 1,000,000. Either could be a hire success chance or a spawn chance. A row with another value after a patch would tell them apart.

### unknown_00 to unknown_0c and unknown_14

These five u32 values are `0` on every row. The first could be the count of an empty list rather than a fixed field; a row with a non-zero value would show which.
