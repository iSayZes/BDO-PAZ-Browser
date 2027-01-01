# `reusegroup.bss` Format

## Purpose

The skill cooldown groups: skills that share a `ReuseGroup` share one
cooldown. A PABR list with one row per group key and a flag that is set
when the group's cooldown runs out while the player is offline. On client
3482 it holds 178 groups, `1` to `180` without `30` and `31`, and the
flag is set on ten of them; client 1784 holds `1` to `144`. The rows are
not in key order: they run down in blocks of up to 16 keys (`175` to
`160`, `180` to `176`, `143` to `128`, ...).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes | Records | Row bytes |
| ------ | -------------- | ---------------- | ----- | ------- | --------- |
| 2      | 3242 and later | `reusegroup.bss` | 930   | 182 Row | 5         |
| 1      | 1187 to 3235   | `reusegroup.bss` | 562   | 180 Row | 3         |

| Layout | File             | Known          | Unknown    |
| ------ | ---------------- | -------------- | ---------- |
| 2      | `reusegroup.bss` | 930 B (100.0%) | 0 B (0.0%) |
| 1      | `reusegroup.bss` | 562 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `c8f7fa5add91`  |
| 3561   | Layout 2 | `c8f7fa5add91`  |
| 3537   | Layout 2 | `c8f7fa5add91`  |
| 3483   | Layout 2 | `c8f7fa5add91`  |
| 3482   | Layout 2 | `c8f7fa5add91`  |
| 3474   | Layout 2 | `c8f7fa5add91`  |
| 3473   | Layout 2 | `c8f7fa5add91`  |
| 3464   | Layout 2 | `c8f7fa5add91`  |
| 3458   | Layout 2 | `c8f7fa5add91`  |
| 3454   | Layout 2 | `c8f7fa5add91`  |
| 3444   | Layout 2 | `c8f7fa5add91`  |
| 3435   | Layout 2 | `c8f7fa5add91`  |
| 3426   | Layout 2 | `c8f7fa5add91`  |
| 3418   | Layout 2 | `c8f7fa5add91`  |
| 3412   | Layout 2 | `c8f7fa5add91`  |
| 3402   | Layout 2 | `c8f7fa5add91`  |
| 3396   | Layout 2 | `c8f7fa5add91`  |
| 3387   | Layout 2 | `c8f7fa5add91`  |
| 3381   | Layout 2 | `c8f7fa5add91`  |
| 3373   | Layout 2 | `c8f7fa5add91`  |
| 3364   | Layout 2 | `c8f7fa5add91`  |
| 3356   | Layout 2 | `c8f7fa5add91`  |
| 3349   | Layout 2 | `c8f7fa5add91`  |
| 3342   | Layout 2 | `c8f7fa5add91`  |
| 3335   | Layout 2 | `c8f7fa5add91`  |
| 3326   | Layout 2 | `c8f7fa5add91`  |
| 3321   | Layout 2 | `c8f7fa5add91`  |
| 3314   | Layout 2 | `c8f7fa5add91`  |
| 3303   | Layout 2 | `c8f7fa5add91`  |
| 3302   | Layout 2 | `c8f7fa5add91`  |
| 3293   | Layout 2 | `c8f7fa5add91`  |
| 3283   | Layout 2 | `c8f7fa5add91`  |
| 3275   | Layout 2 | `c8f7fa5add91`  |
| 3267   | Layout 2 | `c8f7fa5add91`  |
| 3258   | Layout 2 | `c8f7fa5add91`  |
| 3251   | Layout 2 | `c8f7fa5add91`  |
| 3242   | Layout 2 | `c8f7fa5add91`  |
| 3235   | Layout 1 | `c8f7fa5add91`  |
| 3229   | Layout 1 | `c8f7fa5add91`  |
| 3212   | Layout 1 | `c8f7fa5add91`  |
| 3203   | Layout 1 | `c8f7fa5add91`  |
| 3193   | Layout 1 | `c8f7fa5add91`  |
| 3186   | Layout 1 | `c8f7fa5add91`  |
| 3177   | Layout 1 | `c8f7fa5add91`  |
| 3169   | Layout 1 | `c8f7fa5add91`  |
| 3158   | Layout 1 | `c8f7fa5add91`  |
| 3151   | Layout 1 | `c8f7fa5add91`  |
| 3144   | Layout 1 | `c8f7fa5add91`  |
| 3133   | Layout 1 | `c8f7fa5add91`  |
| 3125   | Layout 1 | `c8f7fa5add91`  |
| 3118   | Layout 1 | `c8f7fa5add91`  |
| 3111   | Layout 1 | `c8f7fa5add91`  |
| 3103   | Layout 1 | `c8f7fa5add91`  |
| 3095   | Layout 1 | `c8f7fa5add91`  |
| 3086   | Layout 1 | `c8f7fa5add91`  |
| 3072   | Layout 1 | `c8f7fa5add91`  |
| 3062   | Layout 1 | `c8f7fa5add91`  |
| 3052   | Layout 1 | `c8f7fa5add91`  |
| 3045   | Layout 1 | `c8f7fa5add91`  |
| 3037   | Layout 1 | `c8f7fa5add91`  |
| 3030   | Layout 1 | `c8f7fa5add91`  |
| 3021   | Layout 1 | `c8f7fa5add91`  |
| 3012   | Layout 1 | `c8f7fa5add91`  |
| 3002   | Layout 1 | `c8f7fa5add91`  |
| 2995   | Layout 1 | `c8f7fa5add91`  |
| 2987   | Layout 1 | `c8f7fa5add91`  |
| 2978   | Layout 1 | `c8f7fa5add91`  |
| 2970   | Layout 1 | `c8f7fa5add91`  |
| 2959   | Layout 1 | `c8f7fa5add91`  |
| 2951   | Layout 1 | `c8f7fa5add91`  |
| 2942   | Layout 1 | `c8f7fa5add91`  |
| 2935   | Layout 1 | `c8f7fa5add91`  |
| 2932   | Layout 1 | `c8f7fa5add91`  |
| 2923   | Layout 1 | `c8f7fa5add91`  |
| 2919   | Layout 1 | `c8f7fa5add91`  |
| 2907   | Layout 1 | `c8f7fa5add91`  |
| 2900   | Layout 1 | `c8f7fa5add91`  |
| 2891   | Layout 1 | `c8f7fa5add91`  |
| 2882   | Layout 1 | `c8f7fa5add91`  |
| 2872   | Layout 1 | `c8f7fa5add91`  |
| 2863   | Layout 1 | `c8f7fa5add91`  |
| 2855   | Layout 1 | `c8f7fa5add91`  |
| 2849   | Layout 1 | `c8f7fa5add91`  |
| 2844   | Layout 1 | `c8f7fa5add91`  |
| 2834   | Layout 1 | `c8f7fa5add91`  |
| 2825   | Layout 1 | `c8f7fa5add91`  |
| 2819   | Layout 1 | `c8f7fa5add91`  |
| 2811   | Layout 1 | `c8f7fa5add91`  |
| 2803   | Layout 1 | `c8f7fa5add91`  |
| 2794   | Layout 1 | `c8f7fa5add91`  |
| 2783   | Layout 1 | `c8f7fa5add91`  |
| 2774   | Layout 1 | `c8f7fa5add91`  |
| 2765   | Layout 1 | `c8f7fa5add91`  |
| 2756   | Layout 1 | `c8f7fa5add91`  |
| 2750   | Layout 1 | `c8f7fa5add91`  |
| 2743   | Layout 1 | `c8f7fa5add91`  |
| 2736   | Layout 1 | `c8f7fa5add91`  |
| 2726   | Layout 1 | `c8f7fa5add91`  |
| 2717   | Layout 1 | `c8f7fa5add91`  |
| 2709   | Layout 1 | `c8f7fa5add91`  |
| 2703   | Layout 1 | `c8f7fa5add91`  |
| 2695   | Layout 1 | `c8f7fa5add91`  |
| 2684   | Layout 1 | `c8f7fa5add91`  |
| 2672   | Layout 1 | `c8f7fa5add91`  |
| 2665   | Layout 1 | `c8f7fa5add91`  |
| 2657   | Layout 1 | `c8f7fa5add91`  |
| 2649   | Layout 1 | `c8f7fa5add91`  |
| 2644   | Layout 1 | `c8f7fa5add91`  |
| 2637   | Layout 1 | `c8f7fa5add91`  |
| 2629   | Layout 1 | `c8f7fa5add91`  |
| 2619   | Layout 1 | `c8f7fa5add91`  |
| 2612   | Layout 1 | `c8f7fa5add91`  |
| 2606   | Layout 1 | `c8f7fa5add91`  |
| 2602   | Layout 1 | `c8f7fa5add91`  |
| 2601   | Layout 1 | `c8f7fa5add91`  |
| 2592   | Layout 1 | `c8f7fa5add91`  |
| 2583   | Layout 1 | `c8f7fa5add91`  |
| 2575   | Layout 1 | `c8f7fa5add91`  |
| 2567   | Layout 1 | `c8f7fa5add91`  |
| 2560   | Layout 1 | `c8f7fa5add91`  |
| 2553   | Layout 1 | `c8f7fa5add91`  |
| 2545   | Layout 1 | `c8f7fa5add91`  |
| 2538   | Layout 1 | `c8f7fa5add91`  |
| 2529   | Layout 1 | `c8f7fa5add91`  |
| 2519   | Layout 1 | `c8f7fa5add91`  |
| 2513   | Layout 1 | `c8f7fa5add91`  |
| 2510   | Layout 1 | `c8f7fa5add91`  |
| 2507   | Layout 1 | `c8f7fa5add91`  |
| 2503   | Layout 1 | `c8f7fa5add91`  |
| 2498   | Layout 1 | `c8f7fa5add91`  |
| 2492   | Layout 1 | `c8f7fa5add91`  |
| 2487   | Layout 1 | `c8f7fa5add91`  |
| 2480   | Layout 1 | `c8f7fa5add91`  |
| 2474   | Layout 1 | `c8f7fa5add91`  |
| 2468   | Layout 1 | `c8f7fa5add91`  |
| 2460   | Layout 1 | `c8f7fa5add91`  |
| 2453   | Layout 1 | `c8f7fa5add91`  |
| 2444   | Layout 1 | `c8f7fa5add91`  |
| 2438   | Layout 1 | `c8f7fa5add91`  |
| 2434   | Layout 1 | `c8f7fa5add91`  |
| 2429   | Layout 1 | `c8f7fa5add91`  |
| 2421   | Layout 1 | `c8f7fa5add91`  |
| 2414   | Layout 1 | `c8f7fa5add91`  |
| 2407   | Layout 1 | `c8f7fa5add91`  |
| 2401   | Layout 1 | `c8f7fa5add91`  |
| 2397   | Layout 1 | `c8f7fa5add91`  |
| 2393   | Layout 1 | `c8f7fa5add91`  |
| 2384   | Layout 1 | `c8f7fa5add91`  |
| 2378   | Layout 1 | `c8f7fa5add91`  |
| 2372   | Layout 1 | `c8f7fa5add91`  |
| 2358   | Layout 1 | `c8f7fa5add91`  |
| 2352   | Layout 1 | `c8f7fa5add91`  |
| 2347   | Layout 1 | `c8f7fa5add91`  |
| 2343   | Layout 1 | `c8f7fa5add91`  |
| 2335   | Layout 1 | `c8f7fa5add91`  |
| 2327   | Layout 1 | `c8f7fa5add91`  |
| 2324   | Layout 1 | `c8f7fa5add91`  |
| 2319   | Layout 1 | `c8f7fa5add91`  |
| 2313   | Layout 1 | `c8f7fa5add91`  |
| 2308   | Layout 1 | `c8f7fa5add91`  |
| 2302   | Layout 1 | `c8f7fa5add91`  |
| 2295   | Layout 1 | `c8f7fa5add91`  |
| 2290   | Layout 1 | `c8f7fa5add91`  |
| 2284   | Layout 1 | `c8f7fa5add91`  |
| 2276   | Layout 1 | `c8f7fa5add91`  |
| 2269   | Layout 1 | `c8f7fa5add91`  |
| 2259   | Layout 1 | `c8f7fa5add91`  |
| 2250   | Layout 1 | `c8f7fa5add91`  |
| 2243   | Layout 1 | `c8f7fa5add91`  |
| 2235   | Layout 1 | `c8f7fa5add91`  |
| 2229   | Layout 1 | `c8f7fa5add91`  |
| 2224   | Layout 1 | `c8f7fa5add91`  |
| 2218   | Layout 1 | `c8f7fa5add91`  |
| 2215   | Layout 1 | `c8f7fa5add91`  |
| 2207   | Layout 1 | `c8f7fa5add91`  |
| 2203   | Layout 1 | `c8f7fa5add91`  |
| 2196   | Layout 1 | `c8f7fa5add91`  |
| 2192   | Layout 1 | `c8f7fa5add91`  |
| 2189   | Layout 1 | `c8f7fa5add91`  |
| 2183   | Layout 1 | `c8f7fa5add91`  |
| 2179   | Layout 1 | `c8f7fa5add91`  |
| 2171   | Layout 1 | `c8f7fa5add91`  |
| 2163   | Layout 1 | `c8f7fa5add91`  |
| 2156   | Layout 1 | `c8f7fa5add91`  |
| 2151   | Layout 1 | `c8f7fa5add91`  |
| 2147   | Layout 1 | `c8f7fa5add91`  |
| 2142   | Layout 1 | `c8f7fa5add91`  |
| 2138   | Layout 1 | `c8f7fa5add91`  |
| 2134   | Layout 1 | `c8f7fa5add91`  |
| 2130   | Layout 1 | `c8f7fa5add91`  |
| 2122   | Layout 1 | `c8f7fa5add91`  |
| 2107   | Layout 1 | `c8f7fa5add91`  |
| 2098   | Layout 1 | `c8f7fa5add91`  |
| 2089   | Layout 1 | `c8f7fa5add91`  |
| 2081   | Layout 1 | `c8f7fa5add91`  |
| 2073   | Layout 1 | `c8f7fa5add91`  |
| 2067   | Layout 1 | `c8f7fa5add91`  |
| 2063   | Layout 1 | `c8f7fa5add91`  |
| 2059   | Layout 1 | `c8f7fa5add91`  |
| 2052   | Layout 1 | `c8f7fa5add91`  |
| 2044   | Layout 1 | `c8f7fa5add91`  |
| 2039   | Layout 1 | `c8f7fa5add91`  |
| 2032   | Layout 1 | `c8f7fa5add91`  |
| 2025   | Layout 1 | `c8f7fa5add91`  |
| 2011   | Layout 1 | `c8f7fa5add91`  |
| 2005   | Layout 1 | `c8f7fa5add91`  |
| 2000   | Layout 1 | `c8f7fa5add91`  |
| 1996   | Layout 1 | `c8f7fa5add91`  |
| 1991   | Layout 1 | `c8f7fa5add91`  |
| 1985   | Layout 1 | `c8f7fa5add91`  |
| 1980   | Layout 1 | `c8f7fa5add91`  |
| 1969   | Layout 1 | `c8f7fa5add91`  |
| 1964   | Layout 1 | `c8f7fa5add91`  |
| 1958   | Layout 1 | `c8f7fa5add91`  |
| 1950   | Layout 1 | `c8f7fa5add91`  |
| 1945   | Layout 1 | `c8f7fa5add91`  |
| 1937   | Layout 1 | `c8f7fa5add91`  |
| 1933   | Layout 1 | `c8f7fa5add91`  |
| 1927   | Layout 1 | `c8f7fa5add91`  |
| 1921   | Layout 1 | `c8f7fa5add91`  |
| 1914   | Layout 1 | `c8f7fa5add91`  |
| 1908   | Layout 1 | `c8f7fa5add91`  |
| 1897   | Layout 1 | `c8f7fa5add91`  |
| 1892   | Layout 1 | `c8f7fa5add91`  |
| 1886   | Layout 1 | `c8f7fa5add91`  |
| 1881   | Layout 1 | `c8f7fa5add91`  |
| 1871   | Layout 1 | `c8f7fa5add91`  |
| 1866   | Layout 1 | `c8f7fa5add91`  |
| 1862   | Layout 1 | `c8f7fa5add91`  |
| 1854   | Layout 1 | `c8f7fa5add91`  |
| 1846   | Layout 1 | `c8f7fa5add91`  |
| 1838   | Layout 1 | `c8f7fa5add91`  |
| 1832   | Layout 1 | `c8f7fa5add91`  |
| 1826   | Layout 1 | `c8f7fa5add91`  |
| 1822   | Layout 1 | `c8f7fa5add91`  |
| 1818   | Layout 1 | `c8f7fa5add91`  |
| 1804   | Layout 1 | `c8f7fa5add91`  |
| 1794   | Layout 1 | `c8f7fa5add91`  |
| 1790   | Layout 1 | `c8f7fa5add91`  |
| 1784   | Layout 1 | `c8f7fa5add91`  |
| 1774   | Layout 1 | `c8f7fa5add91`  |
| 1771   | Layout 1 | `c8f7fa5add91`  |
| 1762   | Layout 1 | `c8f7fa5add91`  |
| 1759   | Layout 1 | `c8f7fa5add91`  |
| 1754   | Layout 1 | `c8f7fa5add91`  |
| 1749   | Layout 1 | `c8f7fa5add91`  |
| 1743   | Layout 1 | `c8f7fa5add91`  |
| 1737   | Layout 1 | `c8f7fa5add91`  |
| 1731   | Layout 1 | `c8f7fa5add91`  |
| 1725   | Layout 1 | `c8f7fa5add91`  |
| 1717   | Layout 1 | `c8f7fa5add91`  |
| 1710   | Layout 1 | `c8f7fa5add91`  |
| 1704   | Layout 1 | `c8f7fa5add91`  |
| 1698   | Layout 1 | `c8f7fa5add91`  |
| 1690   | Layout 1 | `c8f7fa5add91`  |
| 1685   | Layout 1 | `c8f7fa5add91`  |
| 1680   | Layout 1 | `c8f7fa5add91`  |
| 1674   | Layout 1 | `c8f7fa5add91`  |
| 1668   | Layout 1 | `c8f7fa5add91`  |
| 1659   | Layout 1 | `c8f7fa5add91`  |
| 1649   | Layout 1 | `c8f7fa5add91`  |
| 1642   | Layout 1 | `c8f7fa5add91`  |
| 1636   | Layout 1 | `c8f7fa5add91`  |
| 1628   | Layout 1 | `c8f7fa5add91`  |
| 1622   | Layout 1 | `c8f7fa5add91`  |
| 1614   | Layout 1 | `c8f7fa5add91`  |
| 1608   | Layout 1 | `c8f7fa5add91`  |
| 1602   | Layout 1 | `c8f7fa5add91`  |
| 1598   | Layout 1 | `c8f7fa5add91`  |
| 1594   | Layout 1 | `c8f7fa5add91`  |
| 1590   | Layout 1 | `c8f7fa5add91`  |
| 1587   | Layout 1 | `c8f7fa5add91`  |
| 1584   | Layout 1 | `c8f7fa5add91`  |
| 1579   | Layout 1 | `c8f7fa5add91`  |
| 1572   | Layout 1 | `c8f7fa5add91`  |
| 1565   | Layout 1 | `c8f7fa5add91`  |
| 1559   | Layout 1 | `c8f7fa5add91`  |
| 1554   | Layout 1 | `c8f7fa5add91`  |
| 1547   | Layout 1 | `c8f7fa5add91`  |
| 1537   | Layout 1 | `c8f7fa5add91`  |
| 1529   | Layout 1 | `c8f7fa5add91`  |
| 1524   | Layout 1 | `c8f7fa5add91`  |
| 1519   | Layout 1 | `c8f7fa5add91`  |
| 1509   | Layout 1 | `c8f7fa5add91`  |
| 1506   | Layout 1 | `c8f7fa5add91`  |
| 1504   | Layout 1 | `c8f7fa5add91`  |
| 1500   | Layout 1 | `c8f7fa5add91`  |
| 1493   | Layout 1 | `c8f7fa5add91`  |
| 1489   | Layout 1 | `c8f7fa5add91`  |
| 1485   | Layout 1 | `c8f7fa5add91`  |
| 1481   | Layout 1 | `c8f7fa5add91`  |
| 1474   | Layout 1 | `c8f7fa5add91`  |
| 1466   | Layout 1 | `c8f7fa5add91`  |
| 1462   | Layout 1 | `c8f7fa5add91`  |
| 1459   | Layout 1 | `c8f7fa5add91`  |
| 1453   | Layout 1 | `c8f7fa5add91`  |
| 1450   | Layout 1 | `c8f7fa5add91`  |
| 1445   | Layout 1 | `c8f7fa5add91`  |
| 1439   | Layout 1 | `c8f7fa5add91`  |
| 1433   | Layout 1 | `c8f7fa5add91`  |
| 1430   | Layout 1 | `c8f7fa5add91`  |
| 1426   | Layout 1 | `c8f7fa5add91`  |
| 1421   | Layout 1 | `c8f7fa5add91`  |
| 1417   | Layout 1 | `c8f7fa5add91`  |
| 1416   | Layout 1 | `c8f7fa5add91`  |
| 1409   | Layout 1 | `c8f7fa5add91`  |
| 1405   | Layout 1 | `c8f7fa5add91`  |
| 1401   | Layout 1 | `c8f7fa5add91`  |
| 1396   | Layout 1 | `c8f7fa5add91`  |
| 1391   | Layout 1 | `c8f7fa5add91`  |
| 1390   | Layout 1 | `c8f7fa5add91`  |
| 1386   | Layout 1 | `c8f7fa5add91`  |
| 1381   | Layout 1 | `c8f7fa5add91`  |
| 1379   | Layout 1 | `c8f7fa5add91`  |
| 1372   | Layout 1 | `c8f7fa5add91`  |
| 1366   | Layout 1 | `c8f7fa5add91`  |
| 1364   | Layout 1 | `c8f7fa5add91`  |
| 1363   | Layout 1 | `c8f7fa5add91`  |
| 1360   | Layout 1 | `c8f7fa5add91`  |
| 1358   | Layout 1 | `c8f7fa5add91`  |
| 1355   | Layout 1 | `c8f7fa5add91`  |
| 1351   | Layout 1 | `c8f7fa5add91`  |
| 1348   | Layout 1 | `c8f7fa5add91`  |
| 1346   | Layout 1 | `c8f7fa5add91`  |
| 1341   | Layout 1 | `c8f7fa5add91`  |
| 1340   | Layout 1 | `c8f7fa5add91`  |
| 1338   | Layout 1 | `c8f7fa5add91`  |
| 1335   | Layout 1 | `c8f7fa5add91`  |
| 1333   | Layout 1 | `c8f7fa5add91`  |
| 1329   | Layout 1 | `c8f7fa5add91`  |
| 1327   | Layout 1 | `c8f7fa5add91`  |
| 1324   | Layout 1 | `c8f7fa5add91`  |
| 1321   | Layout 1 | `c8f7fa5add91`  |
| 1319   | Layout 1 | `c8f7fa5add91`  |
| 1318   | Layout 1 | `c8f7fa5add91`  |
| 1316   | Layout 1 | `c8f7fa5add91`  |
| 1313   | Layout 1 | `c8f7fa5add91`  |
| 1311   | Layout 1 | `c8f7fa5add91`  |
| 1309   | Layout 1 | `c8f7fa5add91`  |
| 1304   | Layout 1 | `c8f7fa5add91`  |
| 1292   | Layout 1 | `c8f7fa5add91`  |
| 1286   | Layout 1 | `c8f7fa5add91`  |
| 1280   | Layout 1 | `c8f7fa5add91`  |
| 1276   | Layout 1 | `c8f7fa5add91`  |
| 1267   | Layout 1 | `c8f7fa5add91`  |
| 1261   | Layout 1 | `c8f7fa5add91`  |
| 1256   | Layout 1 | `c8f7fa5add91`  |
| 1250   | Layout 1 | `c8f7fa5add91`  |
| 1246   | Layout 1 | `c8f7fa5add91`  |
| 1239   | Layout 1 | `c8f7fa5add91`  |
| 1230   | Layout 1 | `c8f7fa5add91`  |
| 1226   | Layout 1 | `c8f7fa5add91`  |
| 1220   | Layout 1 | `c8f7fa5add91`  |
| 1217   | Layout 1 | `c8f7fa5add91`  |
| 1211   | Layout 1 | `c8f7fa5add91`  |
| 1210   | Layout 1 | `c8f7fa5add91`  |
| 1208   | Layout 1 | `c8f7fa5add91`  |
| 1203   | Layout 1 | `c8f7fa5add91`  |
| 1197   | Layout 1 | `c8f7fa5add91`  |
| 1194   | Layout 1 | `c8f7fa5add91`  |
| 1192   | Layout 1 | `c8f7fa5add91`  |
| 1187   | Layout 1 | `c8f7fa5add91`  |
| 1183   | No file  | `c8f7fa5add91`  |
| 1177   | No file  | `c8f7fa5add91`  |
| 1173   | No file  | `c8f7fa5add91`  |
| 1167   | No file  | `c8f7fa5add91`  |
| 1164   | No file  | `c8f7fa5add91`  |
| 1156   | No file  | `c8f7fa5add91`  |
| 1149   | No file  | `c8f7fa5add91`  |
| 1144   | No file  | `c8f7fa5add91`  |
| 1137   | No file  | `c8f7fa5add91`  |
| 1132   | No file  | `c8f7fa5add91`  |
| 1127   | No file  | `c8f7fa5add91`  |
| 1122   | No file  | `c8f7fa5add91`  |
| 1118   | No file  | `c8f7fa5add91`  |
| 1114   | No file  | `c8f7fa5add91`  |
| 1109   | No file  | `c8f7fa5add91`  |
| 1102   | No file  | `c8f7fa5add91`  |
| 1096   | No file  | `c8f7fa5add91`  |
| 1088   | No file  | `c8f7fa5add91`  |
| 1081   | No file  | `c8f7fa5add91`  |
| 1076   | No file  | `c8f7fa5add91`  |
| 1069   | No file  | `c8f7fa5add91`  |
| 1064   | No file  | `c8f7fa5add91`  |
| 1058   | No file  | `c8f7fa5add91`  |
| 1051   | No file  | `c8f7fa5add91`  |
| 1044   | No file  | `c8f7fa5add91`  |
| 1036   | No file  | `c8f7fa5add91`  |
| 1026   | No file  | `c8f7fa5add91`  |
| 1016   | No file  | `c8f7fa5add91`  |
| 1009   | No file  | `c8f7fa5add91`  |
| 1005   | No file  | `c8f7fa5add91`  |
| 1000   | No file  | `c8f7fa5add91`  |
| 998    | No file  | `c8f7fa5add91`  |
| 990    | No file  | `c8f7fa5add91`  |
| 979    | No file  | `c8f7fa5add91`  |
| 972    | No file  | `c8f7fa5add91`  |
| 963    | No file  | `c8f7fa5add91`  |
| 955    | No file  | `c8f7fa5add91`  |
| 946    | No file  | `c8f7fa5add91`  |
| 938    | No file  | `c8f7fa5add91`  |
| 927    | No file  | `c8f7fa5add91`  |
| 911    | No file  | `c8f7fa5add91`  |
| 904    | No file  | `c8f7fa5add91`  |
| 899    | No file  | `c8f7fa5add91`  |
| 894    | No file  | `c8f7fa5add91`  |
| 885    | No file  | `c8f7fa5add91`  |
| 879    | No file  | `c8f7fa5add91`  |
| 872    | No file  | `c8f7fa5add91`  |
| 864    | No file  | `c8f7fa5add91`  |
| 855    | No file  | `c8f7fa5add91`  |
| 853    | No file  | `c8f7fa5add91`  |
| 845    | No file  | `c8f7fa5add91`  |
| 837    | No file  | `c8f7fa5add91`  |
| 829    | No file  | `c8f7fa5add91`  |
| 822    | No file  | `c8f7fa5add91`  |
| 814    | No file  | `c8f7fa5add91`  |
| 805    | No file  | `c8f7fa5add91`  |
| 794    | No file  | `c8f7fa5add91`  |
| 787    | No file  | `c8f7fa5add91`  |
| 780    | No file  | `c8f7fa5add91`  |
| 771    | No file  | `c8f7fa5add91`  |
| 760    | No file  | `c8f7fa5add91`  |
| 748    | No file  | `c8f7fa5add91`  |
| 741    | No file  | `c8f7fa5add91`  |
| 736    | No file  | `c8f7fa5add91`  |
| 731    | No file  | `c8f7fa5add91`  |
| 723    | No file  | `c8f7fa5add91`  |
| 711    | No file  | `c8f7fa5add91`  |
| 707    | No file  | `c8f7fa5add91`  |
| 697    | No file  | `c8f7fa5add91`  |
| 689    | No file  | `c8f7fa5add91`  |
| 683    | No file  | `c8f7fa5add91`  |
| 678    | No file  | `c8f7fa5add91`  |
| 670    | No file  | `c8f7fa5add91`  |
| 661    | No file  | `c8f7fa5add91`  |
| 656    | No file  | `c8f7fa5add91`  |
| 652    | No file  | `c8f7fa5add91`  |
| 643    | No file  | `c8f7fa5add91`  |
| 637    | No file  | `c8f7fa5add91`  |
| 630    | No file  | `c8f7fa5add91`  |
| 627    | No file  | `c8f7fa5add91`  |
| 621    | No file  | `c8f7fa5add91`  |
| 617    | No file  | `c8f7fa5add91`  |
| 615    | No file  | `c8f7fa5add91`  |
| 606    | No file  | `c8f7fa5add91`  |
| 599    | No file  | `c8f7fa5add91`  |
| 592    | No file  | `c8f7fa5add91`  |
| 586    | No file  | `c8f7fa5add91`  |
| 577    | No file  | `c8f7fa5add91`  |
| 569    | No file  | `c8f7fa5add91`  |
| 561    | No file  | `c8f7fa5add91`  |
| 554    | No file  | `c8f7fa5add91`  |
| 542    | No file  | `c8f7fa5add91`  |
| 532    | No file  | `c8f7fa5add91`  |
| 531    | No file  | `c8f7fa5add91`  |
| 526    | No file  | `c8f7fa5add91`  |
| 521    | No file  | `c8f7fa5add91`  |
| 517    | No file  | `c8f7fa5add91`  |
| 510    | No file  | `c8f7fa5add91`  |
| 508    | No file  | `c8f7fa5add91`  |
| 504    | No file  | `c8f7fa5add91`  |
| 497    | No file  | `c8f7fa5add91`  |
| 491    | No file  | `c8f7fa5add91`  |
| 485    | No file  | `c8f7fa5add91`  |
| 478    | No file  | `c8f7fa5add91`  |
| 472    | No file  | `c8f7fa5add91`  |
| 466    | No file  | `c8f7fa5add91`  |
| 457    | No file  | `c8f7fa5add91`  |
| 452    | No file  | `c8f7fa5add91`  |
| 449    | No file  | `c8f7fa5add91`  |
| 435    | No file  | `c8f7fa5add91`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of groups                              |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (5 bytes)

| Offset  | Type | Field                 | Notes                                                          |
| ------- | ---- | --------------------- | -------------------------------------------------------------- |
| `+0x00` | u32  | reuse_group           | Group key, the `ReuseGroup` of the skills in the group; unique |
| `+0x04` | u8   | is_expired_in_offline | `1` when a skill of the group has `isExpiredInOffline` set     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

### File Layout

| Offset              | Type           | Field              | Notes                                                       |
| ------------------- | -------------- | ------------------ | ----------------------------------------------------------- |
| `+0x00`             | char[4]        | magic              | ASCII `PABR`                                                |
| `+0x04`             | u32            | row_count          | Number of groups                                            |
| `+0x08`             | Row[row_count] | rows               | See Row                                                     |
| `rows+0x00`         | u16            | max_reuse_group    | Highest `reuse_group`, `144` on client 1784, see Notes      |
| `rows+0x02`         | String Table   | string_table       | See String Table                                            |
| `string_table+0x00` | u32            | table_start        | Offset of the string table, where `max_reuse_group` ends |
| `string_table+0x04` | u32            | zero               | Always `0`                                                  |

### Row (3 bytes)

| Offset  | Type | Field                 | Notes                         |
| ------- | ---- | --------------------- | ----------------------------- |
| `+0x00` | u16  | reuse_group           | Group key                     |
| `+0x02` | u8   | is_expired_in_offline | Same as Layout 2              |

## Field Names

The `Skill_Table_New` sheet of the version 1784 server datasheets has a
`ReuseGroup` column, and the server code reads it next to `ReuseCycle`,
`IsGlobalCycle` and `isExpiredInOffline`. All 144 group keys of the client
1784 file are `ReuseGroup` values of that sheet, so the key is
`reuse_group`. The flag matches `isExpiredInOffline` on 144 of 144 groups:
it is `1` on the six groups where at least one skill of the group sets
`isExpiredInOffline` (`54`, `55`, `120`, `127`, `140`, `141`) and `0` on
every group where no skill does. `IsGlobalCycle` is `0` on every skill of
every group, so it does not place the flag.

## Notes

- On client 3482 the flag is set on groups `54`, `55`, `120`, `127`,
  `140`, `141`, `158`, `159`, `160` and `177`.
- Group `141` mixes skills with and without `isExpiredInOffline` on client
  1784 (3 of 9); the flag is `1`, so one set skill sets the group.
- `max_reuse_group` is the highest key and not a second row count. Checked in
  the game code of client 1784: linking the skills raises it for each skill
  with a higher `ReuseGroup`. The keys of Layout 1 have no gap, so it also
  equals `row_count` on every client from 1187 to 3235.
- The cooldown lengths (`ReuseCycle` on the sheet) stay in the skill
  tables; this file holds none.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/world_tables.py`. It
  reads both layouts, trying first the one whose Versions range holds the
  client.
