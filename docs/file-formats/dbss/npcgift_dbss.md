# `npcgift.dbss` Format

## Purpose

The gift items of the in-game "Give Gift" interaction: per NPC, the accepted gift item IDs and the Amity gained for each. The NPC's reply to a confession is in [`npcgiftdata.dbss`](npcgiftdata_dbss.md), keyed by the same NPC IDs.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records                      | Row bytes |
| ------ | -------------- | -------------------- | ----- | ---------------------------- | --------- |
| 2      | 3561 and later | `npcgift.dbss`       | 1,600 | 117 Gift Row, 24 Gift Record | 12        |
| 2      | 3561 and later | `npcgiftoffset.dbss` | 292   | 24 Offset Record             | 12        |
| 1      | 1346 to 3537   | `npcgift.dbss`       | 1,552 | 117 Gift Row, 24 Gift Record | 12        |
| 1      | 1346 to 3537   | `npcgiftoffset.dbss` | 244   | 24 Offset Record             | 10        |

| Layout | File                 | Known            | Unknown      |
| ------ | -------------------- | ---------------- | ------------ |
| 2      | `npcgift.dbss`       | 1,600 B (100.0%) | 0 B (0.0%)   |
| 2      | `npcgiftoffset.dbss` | 244 B (83.6%)    | 48 B (16.4%) |
| 1      | `npcgift.dbss`       | 1,552 B (100.0%) | 0 B (0.0%)   |
| 1      | `npcgiftoffset.dbss` | 196 B (80.3%)    | 48 B (19.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `1c80547f40f5`  |
| 3537   | Layout 1             | `1c80547f40f5`  |
| 3483   | Layout 1             | `1286a536ed20`  |
| 3482   | Layout 1             | `1c80547f40f5`  |
| 3474   | Layout 1             | `1c80547f40f5`  |
| 3473   | Layout 1             | `1c80547f40f5`  |
| 3464   | Layout 1             | `1c80547f40f5`  |
| 3458   | Layout 1             | `1c80547f40f5`  |
| 3454   | Layout 1             | `1c80547f40f5`  |
| 3444   | Layout 1             | `1c80547f40f5`  |
| 3435   | Layout 1             | `1c80547f40f5`  |
| 3426   | Layout 1             | `1c80547f40f5`  |
| 3418   | Layout 1             | `1c80547f40f5`  |
| 3412   | Layout 1             | `1c80547f40f5`  |
| 3402   | Layout 1             | `1c80547f40f5`  |
| 3396   | Layout 1             | `1c80547f40f5`  |
| 3387   | Layout 1             | `1c80547f40f5`  |
| 3381   | Layout 1             | `1c80547f40f5`  |
| 3373   | Layout 1             | `1c80547f40f5`  |
| 3364   | Layout 1             | `1c80547f40f5`  |
| 3356   | Layout 1             | `1c80547f40f5`  |
| 3349   | Layout 1             | `1c80547f40f5`  |
| 3342   | Layout 1             | `1c80547f40f5`  |
| 3335   | Layout 1             | `1c80547f40f5`  |
| 3326   | Layout 1             | `1c80547f40f5`  |
| 3321   | Layout 1             | `1c80547f40f5`  |
| 3314   | Layout 1             | `1c80547f40f5`  |
| 3303   | Layout 1             | `1c80547f40f5`  |
| 3302   | Layout 1             | `1c80547f40f5`  |
| 3293   | Layout 1             | `1c80547f40f5`  |
| 3283   | Layout 1             | `1c80547f40f5`  |
| 3275   | Layout 1             | `1c80547f40f5`  |
| 3267   | Layout 1             | `1c80547f40f5`  |
| 3258   | Layout 1             | `1c80547f40f5`  |
| 3251   | Layout 1             | `1c80547f40f5`  |
| 3242   | Layout 1             | `1c80547f40f5`  |
| 3235   | Layout 1             | `1c80547f40f5`  |
| 3229   | Layout 1             | `1c80547f40f5`  |
| 3212   | Layout 1             | `1c80547f40f5`  |
| 3203   | Layout 1             | `1c80547f40f5`  |
| 3193   | Layout 1             | `1c80547f40f5`  |
| 3186   | Layout 1             | `1c80547f40f5`  |
| 3177   | Layout 1             | `1c80547f40f5`  |
| 3169   | Layout 1             | `1c80547f40f5`  |
| 3158   | Layout 1             | `1c80547f40f5`  |
| 3151   | Layout 1             | `1c80547f40f5`  |
| 3144   | Layout 1             | `1c80547f40f5`  |
| 3133   | Layout 1             | `1c80547f40f5`  |
| 3125   | Layout 1             | `1c80547f40f5`  |
| 3118   | Layout 1             | `1c80547f40f5`  |
| 3111   | Layout 1             | `1c80547f40f5`  |
| 3103   | Layout 1             | `1c80547f40f5`  |
| 3095   | Layout 1             | `1c80547f40f5`  |
| 3086   | Layout 1             | `1c80547f40f5`  |
| 3072   | Layout 1             | `1c80547f40f5`  |
| 3062   | Layout 1             | `1c80547f40f5`  |
| 3052   | Layout 1             | `1c80547f40f5`  |
| 3045   | Layout 1             | `1c80547f40f5`  |
| 3037   | Layout 1             | `1c80547f40f5`  |
| 3030   | Layout 1             | `1c80547f40f5`  |
| 3021   | Layout 1             | `1c80547f40f5`  |
| 3012   | Layout 1             | `1c80547f40f5`  |
| 3002   | Layout 1             | `1c80547f40f5`  |
| 2995   | Layout 1             | `1c80547f40f5`  |
| 2987   | Layout 1             | `1c80547f40f5`  |
| 2978   | Layout 1             | `1c80547f40f5`  |
| 2970   | Layout 1             | `1c80547f40f5`  |
| 2959   | Layout 1             | `1c80547f40f5`  |
| 2951   | Layout 1             | `1c80547f40f5`  |
| 2942   | Layout 1             | `1c80547f40f5`  |
| 2935   | Layout 1             | `1c80547f40f5`  |
| 2932   | Layout 1             | `1c80547f40f5`  |
| 2923   | Layout 1             | `1c80547f40f5`  |
| 2919   | Layout 1             | `1c80547f40f5`  |
| 2907   | Layout 1             | `1c80547f40f5`  |
| 2900   | Layout 1             | `1c80547f40f5`  |
| 2891   | Layout 1             | `1c80547f40f5`  |
| 2882   | Layout 1             | `1c80547f40f5`  |
| 2872   | Layout 1             | `1c80547f40f5`  |
| 2863   | Layout 1             | `1c80547f40f5`  |
| 2855   | Layout 1             | `1c80547f40f5`  |
| 2849   | Layout 1             | `1c80547f40f5`  |
| 2844   | Layout 1             | `1c80547f40f5`  |
| 2834   | Layout 1             | `1c80547f40f5`  |
| 2825   | Layout 1             | `1c80547f40f5`  |
| 2819   | Layout 1             | `1c80547f40f5`  |
| 2811   | Layout 1             | `1c80547f40f5`  |
| 2803   | Layout 1             | `1c80547f40f5`  |
| 2794   | Layout 1             | `1c80547f40f5`  |
| 2783   | Layout 1             | `1c80547f40f5`  |
| 2774   | Layout 1             | `1c80547f40f5`  |
| 2765   | Layout 1             | `1c80547f40f5`  |
| 2756   | Layout 1             | `1c80547f40f5`  |
| 2750   | Layout 1             | `1c80547f40f5`  |
| 2743   | Layout 1             | `1c80547f40f5`  |
| 2736   | Layout 1             | `1c80547f40f5`  |
| 2726   | Layout 1             | `1c80547f40f5`  |
| 2717   | Layout 1             | `1c80547f40f5`  |
| 2709   | Layout 1             | `1c80547f40f5`  |
| 2703   | Layout 1             | `1c80547f40f5`  |
| 2695   | Layout 1             | `1c80547f40f5`  |
| 2684   | Layout 1             | `1c80547f40f5`  |
| 2672   | Layout 1             | `1c80547f40f5`  |
| 2665   | Layout 1             | `1c80547f40f5`  |
| 2657   | Layout 1             | `1c80547f40f5`  |
| 2649   | Layout 1             | `1c80547f40f5`  |
| 2644   | Layout 1             | `1c80547f40f5`  |
| 2637   | Layout 1             | `1c80547f40f5`  |
| 2629   | Layout 1             | `1c80547f40f5`  |
| 2619   | Layout 1             | `1c80547f40f5`  |
| 2612   | Layout 1             | `1c80547f40f5`  |
| 2606   | Layout 1             | `1c80547f40f5`  |
| 2602   | Layout 1             | `1c80547f40f5`  |
| 2601   | Layout 1             | `1c80547f40f5`  |
| 2592   | Layout 1             | `1c80547f40f5`  |
| 2583   | Layout 1             | `1c80547f40f5`  |
| 2575   | Layout 1             | `1c80547f40f5`  |
| 2567   | Layout 1             | `1c80547f40f5`  |
| 2560   | Layout 1             | `1c80547f40f5`  |
| 2553   | Layout 1             | `1c80547f40f5`  |
| 2545   | Layout 1             | `1c80547f40f5`  |
| 2538   | Layout 1             | `1c80547f40f5`  |
| 2529   | Layout 1             | `1c80547f40f5`  |
| 2519   | Layout 1             | `1c80547f40f5`  |
| 2513   | Layout 1             | `1c80547f40f5`  |
| 2510   | Layout 1             | `1c80547f40f5`  |
| 2507   | Layout 1             | `1c80547f40f5`  |
| 2503   | Layout 1             | `1c80547f40f5`  |
| 2498   | Layout 1             | `1c80547f40f5`  |
| 2492   | Layout 1             | `1c80547f40f5`  |
| 2487   | Layout 1             | `1c80547f40f5`  |
| 2480   | Layout 1             | `1c80547f40f5`  |
| 2474   | Layout 1             | `1c80547f40f5`  |
| 2468   | Layout 1             | `1c80547f40f5`  |
| 2460   | Layout 1             | `1c80547f40f5`  |
| 2453   | Layout 1             | `1c80547f40f5`  |
| 2444   | Layout 1             | `1c80547f40f5`  |
| 2438   | Layout 1             | `1c80547f40f5`  |
| 2434   | Layout 1             | `1c80547f40f5`  |
| 2429   | Layout 1             | `1c80547f40f5`  |
| 2421   | Layout 1             | `1c80547f40f5`  |
| 2414   | Layout 1             | `1c80547f40f5`  |
| 2407   | Layout 1             | `1c80547f40f5`  |
| 2401   | Layout 1             | `1c80547f40f5`  |
| 2397   | Layout 1             | `1c80547f40f5`  |
| 2393   | Layout 1             | `1c80547f40f5`  |
| 2384   | Layout 1             | `1c80547f40f5`  |
| 2378   | Layout 1             | `1c80547f40f5`  |
| 2372   | Layout 1             | `1c80547f40f5`  |
| 2358   | Layout 1             | `1c80547f40f5`  |
| 2352   | Layout 1             | `1c80547f40f5`  |
| 2347   | Layout 1             | `1c80547f40f5`  |
| 2343   | Layout 1             | `1c80547f40f5`  |
| 2335   | Layout 1             | `1c80547f40f5`  |
| 2327   | Layout 1             | `1c80547f40f5`  |
| 2324   | Layout 1             | `1c80547f40f5`  |
| 2319   | Layout 1             | `1c80547f40f5`  |
| 2313   | Layout 1             | `1c80547f40f5`  |
| 2308   | Layout 1             | `1c80547f40f5`  |
| 2302   | Layout 1             | `1c80547f40f5`  |
| 2295   | Layout 1             | `1c80547f40f5`  |
| 2290   | Layout 1             | `1c80547f40f5`  |
| 2284   | Layout 1             | `1c80547f40f5`  |
| 2276   | Layout 1             | `1c80547f40f5`  |
| 2269   | Layout 1             | `1c80547f40f5`  |
| 2259   | Layout 1             | `1c80547f40f5`  |
| 2250   | Layout 1             | `1c80547f40f5`  |
| 2243   | Layout 1             | `1c80547f40f5`  |
| 2235   | Layout 1             | `1c80547f40f5`  |
| 2229   | Layout 1             | `1c80547f40f5`  |
| 2224   | Layout 1             | `1c80547f40f5`  |
| 2218   | Layout 1             | `1c80547f40f5`  |
| 2215   | Layout 1             | `1c80547f40f5`  |
| 2207   | Layout 1             | `1c80547f40f5`  |
| 2203   | Layout 1             | `1c80547f40f5`  |
| 2196   | Layout 1             | `1c80547f40f5`  |
| 2192   | Layout 1             | `1c80547f40f5`  |
| 2189   | Layout 1             | `1c80547f40f5`  |
| 2183   | Layout 1             | `1c80547f40f5`  |
| 2179   | Layout 1             | `1c80547f40f5`  |
| 2171   | Layout 1             | `1c80547f40f5`  |
| 2163   | Layout 1             | `1c80547f40f5`  |
| 2156   | Layout 1             | `1c80547f40f5`  |
| 2151   | Layout 1             | `1c80547f40f5`  |
| 2147   | Layout 1             | `1c80547f40f5`  |
| 2142   | Layout 1             | `1c80547f40f5`  |
| 2138   | Layout 1             | `1c80547f40f5`  |
| 2134   | Layout 1             | `1c80547f40f5`  |
| 2130   | Layout 1             | `1c80547f40f5`  |
| 2122   | Layout 1             | `1c80547f40f5`  |
| 2107   | Layout 1             | `1c80547f40f5`  |
| 2098   | Layout 1             | `1c80547f40f5`  |
| 2089   | Layout 1             | `1c80547f40f5`  |
| 2081   | Layout 1             | `1c80547f40f5`  |
| 2073   | Layout 1             | `1c80547f40f5`  |
| 2067   | Layout 1             | `1c80547f40f5`  |
| 2063   | Layout 1             | `1c80547f40f5`  |
| 2059   | Layout 1             | `1c80547f40f5`  |
| 2052   | Layout 1             | `1c80547f40f5`  |
| 2044   | Layout 1             | `1c80547f40f5`  |
| 2039   | Layout 1             | `1c80547f40f5`  |
| 2032   | Layout 1             | `1c80547f40f5`  |
| 2025   | Layout 1             | `1c80547f40f5`  |
| 2011   | Layout 1             | `1c80547f40f5`  |
| 2005   | Layout 1             | `1c80547f40f5`  |
| 2000   | Layout 1             | `1c80547f40f5`  |
| 1996   | Layout 1             | `1c80547f40f5`  |
| 1991   | Layout 1             | `1c80547f40f5`  |
| 1985   | Layout 1             | `1c80547f40f5`  |
| 1980   | Layout 1             | `1c80547f40f5`  |
| 1969   | Layout 1             | `1c80547f40f5`  |
| 1964   | Layout 1             | `1c80547f40f5`  |
| 1958   | Layout 1             | `1c80547f40f5`  |
| 1950   | Layout 1             | `1c80547f40f5`  |
| 1945   | Layout 1             | `1c80547f40f5`  |
| 1937   | Layout 1             | `1c80547f40f5`  |
| 1933   | Layout 1             | `1c80547f40f5`  |
| 1927   | Layout 1             | `1c80547f40f5`  |
| 1921   | Layout 1             | `1c80547f40f5`  |
| 1914   | Layout 1             | `1c80547f40f5`  |
| 1908   | Layout 1             | `1c80547f40f5`  |
| 1897   | Layout 1             | `1c80547f40f5`  |
| 1892   | Layout 1             | `1c80547f40f5`  |
| 1886   | Layout 1             | `1c80547f40f5`  |
| 1881   | Layout 1             | `1c80547f40f5`  |
| 1871   | Layout 1             | `1c80547f40f5`  |
| 1866   | Layout 1             | `1c80547f40f5`  |
| 1862   | Layout 1             | `1c80547f40f5`  |
| 1854   | Layout 1             | `1c80547f40f5`  |
| 1846   | Layout 1             | `1c80547f40f5`  |
| 1838   | Layout 1             | `1c80547f40f5`  |
| 1832   | Layout 1             | `1c80547f40f5`  |
| 1826   | Layout 1             | `1c80547f40f5`  |
| 1822   | Layout 1             | `1c80547f40f5`  |
| 1818   | Layout 1             | `1c80547f40f5`  |
| 1804   | Layout 1             | `1c80547f40f5`  |
| 1794   | Layout 1             | `1c80547f40f5`  |
| 1790   | Layout 1             | `1c80547f40f5`  |
| 1784   | Layout 1             | `1c80547f40f5`  |
| 1774   | Layout 1             | `1c80547f40f5`  |
| 1771   | Layout 1             | `1c80547f40f5`  |
| 1762   | Layout 1             | `1c80547f40f5`  |
| 1759   | Layout 1             | `1c80547f40f5`  |
| 1754   | Layout 1             | `1c80547f40f5`  |
| 1749   | Layout 1             | `1c80547f40f5`  |
| 1743   | Layout 1             | `1c80547f40f5`  |
| 1737   | Layout 1             | `1c80547f40f5`  |
| 1731   | Layout 1             | `1c80547f40f5`  |
| 1725   | Layout 1             | `1c80547f40f5`  |
| 1717   | Layout 1             | `1c80547f40f5`  |
| 1710   | Layout 1             | `1c80547f40f5`  |
| 1704   | Layout 1             | `1c80547f40f5`  |
| 1698   | Layout 1             | `1c80547f40f5`  |
| 1690   | Layout 1             | `1c80547f40f5`  |
| 1685   | Layout 1             | `1c80547f40f5`  |
| 1680   | Layout 1             | `1c80547f40f5`  |
| 1674   | Layout 1             | `1c80547f40f5`  |
| 1668   | Layout 1             | `1c80547f40f5`  |
| 1659   | Layout 1             | `1c80547f40f5`  |
| 1649   | Layout 1             | `1c80547f40f5`  |
| 1642   | Layout 1             | `1c80547f40f5`  |
| 1636   | Layout 1             | `1c80547f40f5`  |
| 1628   | Layout 1             | `1c80547f40f5`  |
| 1622   | Layout 1             | `1c80547f40f5`  |
| 1614   | Layout 1             | `1c80547f40f5`  |
| 1608   | Layout 1             | `1c80547f40f5`  |
| 1602   | Layout 1             | `1c80547f40f5`  |
| 1598   | Layout 1             | `1c80547f40f5`  |
| 1594   | Layout 1             | `1c80547f40f5`  |
| 1590   | Layout 1             | `1c80547f40f5`  |
| 1587   | Layout 1             | `1c80547f40f5`  |
| 1584   | Layout 1             | `1c80547f40f5`  |
| 1579   | Layout 1             | `1c80547f40f5`  |
| 1572   | Layout 1             | `1c80547f40f5`  |
| 1565   | Layout 1             | `1c80547f40f5`  |
| 1559   | Layout 1             | `1c80547f40f5`  |
| 1554   | Layout 1             | `1c80547f40f5`  |
| 1547   | Layout 1             | `1c80547f40f5`  |
| 1537   | Layout 1             | `1c80547f40f5`  |
| 1529   | Layout 1             | `1c80547f40f5`  |
| 1524   | Layout 1             | `1c80547f40f5`  |
| 1519   | Layout 1             | `1c80547f40f5`  |
| 1509   | Layout 1             | `1c80547f40f5`  |
| 1506   | Layout 1             | `1c80547f40f5`  |
| 1504   | Layout 1             | `1c80547f40f5`  |
| 1500   | Layout 1             | `1c80547f40f5`  |
| 1493   | Layout 1             | `1c80547f40f5`  |
| 1489   | Layout 1             | `1c80547f40f5`  |
| 1485   | Layout 1             | `1c80547f40f5`  |
| 1481   | Layout 1             | `1c80547f40f5`  |
| 1474   | Layout 1             | `1c80547f40f5`  |
| 1466   | Layout 1             | `1c80547f40f5`  |
| 1462   | Layout 1             | `1c80547f40f5`  |
| 1459   | Layout 1             | `1c80547f40f5`  |
| 1453   | Layout 1             | `1c80547f40f5`  |
| 1450   | Layout 1             | `1c80547f40f5`  |
| 1445   | Layout 1             | `1c80547f40f5`  |
| 1439   | Layout 1             | `1c80547f40f5`  |
| 1433   | Layout 1             | `1c80547f40f5`  |
| 1430   | Layout 1             | `1c80547f40f5`  |
| 1426   | Layout 1             | `1c80547f40f5`  |
| 1421   | Layout 1             | `1c80547f40f5`  |
| 1417   | Layout 1             | `1c80547f40f5`  |
| 1416   | Layout 1             | `1c80547f40f5`  |
| 1409   | Layout 1             | `1c80547f40f5`  |
| 1405   | Layout 1             | `1c80547f40f5`  |
| 1401   | Layout 1             | `1c80547f40f5`  |
| 1396   | Layout 1             | `1c80547f40f5`  |
| 1391   | Layout 1             | `1c80547f40f5`  |
| 1390   | Layout 1             | `1c80547f40f5`  |
| 1386   | Layout 1             | `1c80547f40f5`  |
| 1381   | Layout 1             | `1c80547f40f5`  |
| 1379   | Layout 1             | `1c80547f40f5`  |
| 1372   | Layout 1             | `1c80547f40f5`  |
| 1366   | Layout 1             | `1c80547f40f5`  |
| 1364   | Layout 1             | `1c80547f40f5`  |
| 1363   | Layout 1             | `1c80547f40f5`  |
| 1360   | Layout 1             | `1c80547f40f5`  |
| 1358   | Layout 1             | `1c80547f40f5`  |
| 1355   | Layout 1             | `1c80547f40f5`  |
| 1351   | Layout 1             | `1c80547f40f5`  |
| 1348   | Layout 1             | `1c80547f40f5`  |
| 1346   | Layout 1             | `1c80547f40f5`  |
| 1341   | No documented layout | `1c80547f40f5`  |
| 1340   | No documented layout | `1c80547f40f5`  |
| 1338   | No documented layout | `1c80547f40f5`  |
| 1335   | No documented layout | `1c80547f40f5`  |
| 1333   | No documented layout | `1c80547f40f5`  |
| 1329   | No documented layout | `1c80547f40f5`  |
| 1327   | No documented layout | `1c80547f40f5`  |
| 1324   | No documented layout | `1c80547f40f5`  |
| 1321   | No documented layout | `1c80547f40f5`  |
| 1319   | No documented layout | `1c80547f40f5`  |
| 1318   | No documented layout | `1c80547f40f5`  |
| 1316   | No documented layout | `1c80547f40f5`  |
| 1313   | No documented layout | `1c80547f40f5`  |
| 1311   | No documented layout | `1c80547f40f5`  |
| 1309   | No documented layout | `1c80547f40f5`  |
| 1304   | No documented layout | `1c80547f40f5`  |
| 1292   | No documented layout | `1c80547f40f5`  |
| 1286   | No documented layout | `1c80547f40f5`  |
| 1280   | No file              | `1c80547f40f5`  |
| 1276   | No file              | `1c80547f40f5`  |
| 1267   | No file              | `1c80547f40f5`  |
| 1261   | No file              | `1c80547f40f5`  |
| 1256   | No file              | `1c80547f40f5`  |
| 1250   | No file              | `1c80547f40f5`  |
| 1246   | No file              | `1c80547f40f5`  |
| 1239   | No file              | `1c80547f40f5`  |
| 1230   | No file              | `1c80547f40f5`  |
| 1226   | No file              | `1c80547f40f5`  |
| 1220   | No file              | `1c80547f40f5`  |
| 1217   | No file              | `1c80547f40f5`  |
| 1211   | No file              | `1c80547f40f5`  |
| 1210   | No file              | `1c80547f40f5`  |
| 1208   | No file              | `1c80547f40f5`  |
| 1203   | No file              | `1c80547f40f5`  |
| 1197   | No file              | `1c80547f40f5`  |
| 1194   | No file              | `1c80547f40f5`  |
| 1192   | No file              | `1c80547f40f5`  |
| 1187   | No file              | `1c80547f40f5`  |
| 1183   | No file              | `1c80547f40f5`  |
| 1177   | No file              | `1c80547f40f5`  |
| 1173   | No file              | `1c80547f40f5`  |
| 1167   | No file              | `1c80547f40f5`  |
| 1164   | No file              | `1c80547f40f5`  |
| 1156   | No file              | `1c80547f40f5`  |
| 1149   | No file              | `1c80547f40f5`  |
| 1144   | No file              | `1c80547f40f5`  |
| 1137   | No file              | `1c80547f40f5`  |
| 1132   | No file              | `1c80547f40f5`  |
| 1127   | No file              | `1c80547f40f5`  |
| 1122   | No file              | `1c80547f40f5`  |
| 1118   | No file              | `1c80547f40f5`  |
| 1114   | No file              | `1c80547f40f5`  |
| 1109   | No file              | `1c80547f40f5`  |
| 1102   | No file              | `1c80547f40f5`  |
| 1096   | No file              | `1c80547f40f5`  |
| 1088   | No file              | `1c80547f40f5`  |
| 1081   | No file              | `1c80547f40f5`  |
| 1076   | No file              | `1c80547f40f5`  |
| 1069   | No file              | `1c80547f40f5`  |
| 1064   | No file              | `1c80547f40f5`  |
| 1058   | No file              | `1c80547f40f5`  |
| 1051   | No file              | `1c80547f40f5`  |
| 1044   | No file              | `1c80547f40f5`  |
| 1036   | No file              | `1c80547f40f5`  |
| 1026   | No file              | `1c80547f40f5`  |
| 1016   | No file              | `1c80547f40f5`  |
| 1009   | No file              | `1c80547f40f5`  |
| 1005   | No file              | `1c80547f40f5`  |
| 1000   | No file              | `1c80547f40f5`  |
| 998    | No file              | `1c80547f40f5`  |
| 990    | No file              | `1c80547f40f5`  |
| 979    | No file              | `1c80547f40f5`  |
| 972    | No file              | `1c80547f40f5`  |
| 963    | No file              | `1c80547f40f5`  |
| 955    | No file              | `1c80547f40f5`  |
| 946    | No file              | `1c80547f40f5`  |
| 938    | No file              | `1c80547f40f5`  |
| 927    | No file              | `1c80547f40f5`  |
| 911    | No file              | `1c80547f40f5`  |
| 904    | No file              | `1c80547f40f5`  |
| 899    | No file              | `1c80547f40f5`  |
| 894    | No file              | `1c80547f40f5`  |
| 885    | No file              | `1c80547f40f5`  |
| 879    | No file              | `1c80547f40f5`  |
| 872    | No file              | `1c80547f40f5`  |
| 864    | No file              | `1c80547f40f5`  |
| 855    | No file              | `1c80547f40f5`  |
| 853    | No file              | `1c80547f40f5`  |
| 845    | No file              | `1c80547f40f5`  |
| 837    | No file              | `1c80547f40f5`  |
| 829    | No file              | `1c80547f40f5`  |
| 822    | No file              | `1c80547f40f5`  |
| 814    | No file              | `1c80547f40f5`  |
| 805    | No file              | `1c80547f40f5`  |
| 794    | No file              | `1c80547f40f5`  |
| 787    | No file              | `1c80547f40f5`  |
| 780    | No file              | `1c80547f40f5`  |
| 771    | No file              | `1c80547f40f5`  |
| 760    | No file              | `1c80547f40f5`  |
| 748    | No file              | `1c80547f40f5`  |
| 741    | No file              | `1c80547f40f5`  |
| 736    | No file              | `1c80547f40f5`  |
| 731    | No file              | `1c80547f40f5`  |
| 723    | No file              | `1c80547f40f5`  |
| 711    | No file              | `1c80547f40f5`  |
| 707    | No file              | `1c80547f40f5`  |
| 697    | No file              | `1c80547f40f5`  |
| 689    | No file              | `1c80547f40f5`  |
| 683    | No file              | `1c80547f40f5`  |
| 678    | No file              | `1c80547f40f5`  |
| 670    | No file              | `1c80547f40f5`  |
| 661    | No file              | `1c80547f40f5`  |
| 656    | No file              | `1c80547f40f5`  |
| 652    | No file              | `1c80547f40f5`  |
| 643    | No file              | `1c80547f40f5`  |
| 637    | No file              | `1c80547f40f5`  |
| 630    | No file              | `1c80547f40f5`  |
| 627    | No file              | `1c80547f40f5`  |
| 621    | No file              | `1c80547f40f5`  |
| 617    | No file              | `1c80547f40f5`  |
| 615    | No file              | `1c80547f40f5`  |
| 606    | No file              | `1c80547f40f5`  |
| 599    | No file              | `1c80547f40f5`  |
| 592    | No file              | `1c80547f40f5`  |
| 586    | No file              | `1c80547f40f5`  |
| 577    | No file              | `1c80547f40f5`  |
| 569    | No file              | `1c80547f40f5`  |
| 561    | No file              | `1c80547f40f5`  |
| 554    | No file              | `1c80547f40f5`  |
| 542    | No file              | `1c80547f40f5`  |
| 532    | No file              | `1c80547f40f5`  |
| 531    | No file              | `1c80547f40f5`  |
| 526    | No file              | `1c80547f40f5`  |
| 521    | No file              | `1c80547f40f5`  |
| 517    | No file              | `1c80547f40f5`  |
| 510    | No file              | `1c80547f40f5`  |
| 508    | No file              | `1c80547f40f5`  |
| 504    | No file              | `1c80547f40f5`  |
| 497    | No file              | `1c80547f40f5`  |
| 491    | No file              | `1c80547f40f5`  |
| 485    | No file              | `1c80547f40f5`  |
| 478    | No file              | `1c80547f40f5`  |
| 472    | No file              | `1c80547f40f5`  |
| 466    | No file              | `1c80547f40f5`  |
| 457    | No file              | `1c80547f40f5`  |
| 452    | No file              | `1c80547f40f5`  |
| 449    | No file              | `1c80547f40f5`  |
| 435    | No file              | `1c80547f40f5`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                        |
| --------------------- | -------- | ------------------------------------------- |
| `languagedata_en.loc` | Optional | NPC names (6), item names (0)               |

`npcgiftoffset.dbss` is the ID-keyed index into this file (below).
`npcgiftetc.bss` holds the global gift-system values, see
[npcgiftetc_bss.md](../bss/npcgiftetc_bss.md).

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `npc_id`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset  | Type               | Field   | Notes                                     |
| ------- | ------------------ | ------- | ----------------------------------------- |
| `+0x00` | u32                | count   | Number of NPC gift records (observed: 24) |
| `+0x04` | Gift Record[count] | records | See Gift Record                           |

### Gift Record (variable: 8 bytes + gift rows)

| Offset  | Type                 | Field      | Notes                            |
| ------- | -------------------- | ---------- | -------------------------------- |
| `+0x00` | u32                  | npc_id     | NPC key                          |
| `+0x04` | u32                  | gift_count | Number of gift rows              |
| `+0x08` | Gift Row[gift_count] | gifts      | `gift_count` rows, 12 bytes each |

Observed `gift_count` values: in the pre-2026-09-27 fixture 23 records have 5 rows and NPC 41002 has 4 (119 gift rows); in the 2026-09-27 client 22 have 5, NPC 43408 has 4 and NPC 41002 has 3 (117 gift rows). The companion `data_size` equals `4 + gift_count * 12`.

### Gift Row (12 bytes)

| Offset  | Type | Field   | Notes                                                              |
| ------- | ---- | ------- | ------------------------------------------------------------------ |
| `+0x00` | u32  | item_id | Gift item ID; matches item LOC type 0 names                        |
| `+0x04` | u32  | amity_a | Amity gained by giving this item                                   |
| `+0x08` | u32  | amity_b | Duplicate Amity value; equal to `amity_a` on every observed row (119 pre-2026-09-27, 117 in the 2026-09-27 client) |

### `npcgiftoffset.dbss`

| Offset  | Type                 | Field   | Notes                                     |
| ------- | -------------------- | ------- | ----------------------------------------- |
| `+0x00` | u32                  | count   | Number of NPC gift records (observed: 24) |
| `+0x04` | Offset Record[count] | records | See Offset Record                         |

### Offset Record (12 bytes)

| Offset  | Type | Field       | Notes                                                                 |
| ------- | ---- | ----------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | npc_id      | NPC key; matches the record's leading `npc_id`                        |
| `+0x04` | u32  | data_offset | Byte offset into `npcgift.dbss`; points 4 bytes past the record start |
| `+0x08` | u16  | data_size   | Byte count after the leading `npc_id`                                 |
| `+0x0A` | u16  | unknown_08  | Observed: 0                                                           |

`record_start = data_offset - 4`

## Layout 1

`npc_id` is a u16, and `data_offset` points 2 bytes past the record start.

### Gift Record (variable: 6 bytes + gift rows)

| Offset  | Type                 | Field      | Notes                            |
| ------- | -------------------- | ---------- | -------------------------------- |
| `+0x00` | u16                  | npc_id | |
| `+0x02` | u32                  | gift_count | |
| `+0x06` | Gift Row[gift_count] | gifts | |

### Offset Record (10 bytes)

| Offset  | Type | Field       | Notes                                                                 |
| ------- | ---- | ----------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | npc_id | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u16  | data_size | |
| `+0x08` | u16  | unknown_08 | |

## Notes

- `npcgift.dbss` and [`npcgiftdata.dbss`](npcgiftdata_dbss.md) share the same 24 NPC IDs and offset record order, but the main records are not stored in ID-sorted order.
- `item_id` is ambiguous across LOC types; use str_type=0 for item display names, not str_type=34 knowledge names.
- Example: NPC 40012 (Crio) accepts item 7023, which resolves via str_type=0 to "Haystack" and via str_type=34 to "Omelet". Use str_type=0 for gift item names.
- `npc_id` resolves via LOC str_type=32, str_id4=29 for the "Give Gift" interaction label.
