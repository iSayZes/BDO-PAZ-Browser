# `npcgift.dbss` Format

## Purpose

The gift items of the in-game "Give Gift" interaction: per NPC, the accepted gift item IDs and the Amity gained for each. The NPC's reply to a confession is in [`npcgiftdata.dbss`](npcgiftdata_dbss.md), keyed by the same NPC IDs.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records                      | Row bytes |
| ------ | -------------- | -------------------- | ----- | ---------------------------- | --------- |
| 3      | 3561 and later | `npcgift.dbss`       | 1,600 | 24 Gift Record, 117 Gift Row | 12        |
| 3      | 3561 and later | `npcgiftoffset.dbss` | 292   | 24 Offset Record             | 12        |
| 2      | 1346 to 3537   | `npcgift.dbss`       | 1,552 | 117 Gift Row, 24 Gift Record | 12        |
| 2      | 1346 to 3537   | `npcgiftoffset.dbss` | 244   | 24 Offset Record             | 10        |
| 1      | 1286 to 1341   | `npcgift.dbss`       | 1,528 | 119 Gift Row, 24 Gift Record | 12        |
| 1      | 1286 to 1341   | `npcgiftoffset.dbss` | 244   | 24 Offset Record             | 10        |

| Layout | File                 | Known            | Unknown    |
| ------ | -------------------- | ---------------- | ---------- |
| 3      | `npcgift.dbss`       | 1,600 B (100.0%) | 0 B (0.0%) |
| 3      | `npcgiftoffset.dbss` | 292 B (100.0%)   | 0 B (0.0%) |
| 2      | `npcgift.dbss`       | 1,552 B (100.0%) | 0 B (0.0%) |
| 2      | `npcgiftoffset.dbss` | 244 B (100.0%)   | 0 B (0.0%) |
| 1      | `npcgift.dbss`       | 1,528 B (100.0%) | 0 B (0.0%) |
| 1      | `npcgiftoffset.dbss` | 244 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `bb3f3422537b`  |
| 3561   | Layout 3 | `bb3f3422537b`  |
| 3537   | Layout 2 | `bb3f3422537b`  |
| 3483   | Layout 2 | `bb3f3422537b`  |
| 3482   | Layout 2 | `bb3f3422537b`  |
| 3474   | Layout 2 | `bb3f3422537b`  |
| 3473   | Layout 2 | `bb3f3422537b`  |
| 3464   | Layout 2 | `bb3f3422537b`  |
| 3458   | Layout 2 | `bb3f3422537b`  |
| 3454   | Layout 2 | `bb3f3422537b`  |
| 3444   | Layout 2 | `bb3f3422537b`  |
| 3435   | Layout 2 | `bb3f3422537b`  |
| 3426   | Layout 2 | `bb3f3422537b`  |
| 3418   | Layout 2 | `bb3f3422537b`  |
| 3412   | Layout 2 | `bb3f3422537b`  |
| 3402   | Layout 2 | `bb3f3422537b`  |
| 3396   | Layout 2 | `bb3f3422537b`  |
| 3387   | Layout 2 | `bb3f3422537b`  |
| 3381   | Layout 2 | `bb3f3422537b`  |
| 3373   | Layout 2 | `bb3f3422537b`  |
| 3364   | Layout 2 | `bb3f3422537b`  |
| 3356   | Layout 2 | `bb3f3422537b`  |
| 3349   | Layout 2 | `bb3f3422537b`  |
| 3342   | Layout 2 | `bb3f3422537b`  |
| 3335   | Layout 2 | `bb3f3422537b`  |
| 3326   | Layout 2 | `bb3f3422537b`  |
| 3321   | Layout 2 | `bb3f3422537b`  |
| 3314   | Layout 2 | `bb3f3422537b`  |
| 3303   | Layout 2 | `bb3f3422537b`  |
| 3302   | Layout 2 | `bb3f3422537b`  |
| 3293   | Layout 2 | `bb3f3422537b`  |
| 3283   | Layout 2 | `bb3f3422537b`  |
| 3275   | Layout 2 | `bb3f3422537b`  |
| 3267   | Layout 2 | `bb3f3422537b`  |
| 3258   | Layout 2 | `bb3f3422537b`  |
| 3251   | Layout 2 | `bb3f3422537b`  |
| 3242   | Layout 2 | `bb3f3422537b`  |
| 3235   | Layout 2 | `bb3f3422537b`  |
| 3229   | Layout 2 | `bb3f3422537b`  |
| 3212   | Layout 2 | `bb3f3422537b`  |
| 3203   | Layout 2 | `bb3f3422537b`  |
| 3193   | Layout 2 | `bb3f3422537b`  |
| 3186   | Layout 2 | `bb3f3422537b`  |
| 3177   | Layout 2 | `bb3f3422537b`  |
| 3169   | Layout 2 | `bb3f3422537b`  |
| 3158   | Layout 2 | `bb3f3422537b`  |
| 3151   | Layout 2 | `bb3f3422537b`  |
| 3144   | Layout 2 | `bb3f3422537b`  |
| 3133   | Layout 2 | `bb3f3422537b`  |
| 3125   | Layout 2 | `bb3f3422537b`  |
| 3118   | Layout 2 | `bb3f3422537b`  |
| 3111   | Layout 2 | `bb3f3422537b`  |
| 3103   | Layout 2 | `bb3f3422537b`  |
| 3095   | Layout 2 | `bb3f3422537b`  |
| 3086   | Layout 2 | `bb3f3422537b`  |
| 3072   | Layout 2 | `bb3f3422537b`  |
| 3062   | Layout 2 | `bb3f3422537b`  |
| 3052   | Layout 2 | `bb3f3422537b`  |
| 3045   | Layout 2 | `bb3f3422537b`  |
| 3037   | Layout 2 | `bb3f3422537b`  |
| 3030   | Layout 2 | `bb3f3422537b`  |
| 3021   | Layout 2 | `bb3f3422537b`  |
| 3012   | Layout 2 | `bb3f3422537b`  |
| 3002   | Layout 2 | `bb3f3422537b`  |
| 2995   | Layout 2 | `bb3f3422537b`  |
| 2987   | Layout 2 | `bb3f3422537b`  |
| 2978   | Layout 2 | `bb3f3422537b`  |
| 2970   | Layout 2 | `bb3f3422537b`  |
| 2959   | Layout 2 | `bb3f3422537b`  |
| 2951   | Layout 2 | `bb3f3422537b`  |
| 2942   | Layout 2 | `bb3f3422537b`  |
| 2935   | Layout 2 | `bb3f3422537b`  |
| 2932   | Layout 2 | `bb3f3422537b`  |
| 2923   | Layout 2 | `bb3f3422537b`  |
| 2919   | Layout 2 | `bb3f3422537b`  |
| 2907   | Layout 2 | `bb3f3422537b`  |
| 2900   | Layout 2 | `bb3f3422537b`  |
| 2891   | Layout 2 | `bb3f3422537b`  |
| 2882   | Layout 2 | `bb3f3422537b`  |
| 2872   | Layout 2 | `bb3f3422537b`  |
| 2863   | Layout 2 | `bb3f3422537b`  |
| 2855   | Layout 2 | `bb3f3422537b`  |
| 2849   | Layout 2 | `bb3f3422537b`  |
| 2844   | Layout 2 | `bb3f3422537b`  |
| 2834   | Layout 2 | `bb3f3422537b`  |
| 2825   | Layout 2 | `bb3f3422537b`  |
| 2819   | Layout 2 | `bb3f3422537b`  |
| 2811   | Layout 2 | `bb3f3422537b`  |
| 2803   | Layout 2 | `bb3f3422537b`  |
| 2794   | Layout 2 | `bb3f3422537b`  |
| 2783   | Layout 2 | `bb3f3422537b`  |
| 2774   | Layout 2 | `bb3f3422537b`  |
| 2765   | Layout 2 | `bb3f3422537b`  |
| 2756   | Layout 2 | `bb3f3422537b`  |
| 2750   | Layout 2 | `bb3f3422537b`  |
| 2743   | Layout 2 | `bb3f3422537b`  |
| 2736   | Layout 2 | `bb3f3422537b`  |
| 2726   | Layout 2 | `bb3f3422537b`  |
| 2717   | Layout 2 | `bb3f3422537b`  |
| 2709   | Layout 2 | `bb3f3422537b`  |
| 2703   | Layout 2 | `bb3f3422537b`  |
| 2695   | Layout 2 | `bb3f3422537b`  |
| 2684   | Layout 2 | `bb3f3422537b`  |
| 2672   | Layout 2 | `bb3f3422537b`  |
| 2665   | Layout 2 | `bb3f3422537b`  |
| 2657   | Layout 2 | `bb3f3422537b`  |
| 2649   | Layout 2 | `bb3f3422537b`  |
| 2644   | Layout 2 | `bb3f3422537b`  |
| 2637   | Layout 2 | `bb3f3422537b`  |
| 2629   | Layout 2 | `bb3f3422537b`  |
| 2619   | Layout 2 | `bb3f3422537b`  |
| 2612   | Layout 2 | `bb3f3422537b`  |
| 2606   | Layout 2 | `bb3f3422537b`  |
| 2602   | Layout 2 | `bb3f3422537b`  |
| 2601   | Layout 2 | `bb3f3422537b`  |
| 2592   | Layout 2 | `bb3f3422537b`  |
| 2583   | Layout 2 | `bb3f3422537b`  |
| 2575   | Layout 2 | `bb3f3422537b`  |
| 2567   | Layout 2 | `bb3f3422537b`  |
| 2560   | Layout 2 | `bb3f3422537b`  |
| 2553   | Layout 2 | `bb3f3422537b`  |
| 2545   | Layout 2 | `bb3f3422537b`  |
| 2538   | Layout 2 | `bb3f3422537b`  |
| 2529   | Layout 2 | `bb3f3422537b`  |
| 2519   | Layout 2 | `bb3f3422537b`  |
| 2513   | Layout 2 | `bb3f3422537b`  |
| 2510   | Layout 2 | `bb3f3422537b`  |
| 2507   | Layout 2 | `bb3f3422537b`  |
| 2503   | Layout 2 | `bb3f3422537b`  |
| 2498   | Layout 2 | `bb3f3422537b`  |
| 2492   | Layout 2 | `bb3f3422537b`  |
| 2487   | Layout 2 | `bb3f3422537b`  |
| 2480   | Layout 2 | `bb3f3422537b`  |
| 2474   | Layout 2 | `bb3f3422537b`  |
| 2468   | Layout 2 | `bb3f3422537b`  |
| 2460   | Layout 2 | `bb3f3422537b`  |
| 2453   | Layout 2 | `bb3f3422537b`  |
| 2444   | Layout 2 | `bb3f3422537b`  |
| 2438   | Layout 2 | `bb3f3422537b`  |
| 2434   | Layout 2 | `bb3f3422537b`  |
| 2429   | Layout 2 | `bb3f3422537b`  |
| 2421   | Layout 2 | `bb3f3422537b`  |
| 2414   | Layout 2 | `bb3f3422537b`  |
| 2407   | Layout 2 | `bb3f3422537b`  |
| 2401   | Layout 2 | `bb3f3422537b`  |
| 2397   | Layout 2 | `bb3f3422537b`  |
| 2393   | Layout 2 | `bb3f3422537b`  |
| 2384   | Layout 2 | `bb3f3422537b`  |
| 2378   | Layout 2 | `bb3f3422537b`  |
| 2372   | Layout 2 | `bb3f3422537b`  |
| 2358   | Layout 2 | `bb3f3422537b`  |
| 2352   | Layout 2 | `bb3f3422537b`  |
| 2347   | Layout 2 | `bb3f3422537b`  |
| 2343   | Layout 2 | `bb3f3422537b`  |
| 2335   | Layout 2 | `bb3f3422537b`  |
| 2327   | Layout 2 | `bb3f3422537b`  |
| 2324   | Layout 2 | `bb3f3422537b`  |
| 2319   | Layout 2 | `bb3f3422537b`  |
| 2313   | Layout 2 | `bb3f3422537b`  |
| 2308   | Layout 2 | `bb3f3422537b`  |
| 2302   | Layout 2 | `bb3f3422537b`  |
| 2295   | Layout 2 | `bb3f3422537b`  |
| 2290   | Layout 2 | `bb3f3422537b`  |
| 2284   | Layout 2 | `bb3f3422537b`  |
| 2276   | Layout 2 | `bb3f3422537b`  |
| 2269   | Layout 2 | `bb3f3422537b`  |
| 2259   | Layout 2 | `bb3f3422537b`  |
| 2250   | Layout 2 | `bb3f3422537b`  |
| 2243   | Layout 2 | `bb3f3422537b`  |
| 2235   | Layout 2 | `bb3f3422537b`  |
| 2229   | Layout 2 | `bb3f3422537b`  |
| 2224   | Layout 2 | `bb3f3422537b`  |
| 2218   | Layout 2 | `bb3f3422537b`  |
| 2215   | Layout 2 | `bb3f3422537b`  |
| 2207   | Layout 2 | `bb3f3422537b`  |
| 2203   | Layout 2 | `bb3f3422537b`  |
| 2196   | Layout 2 | `bb3f3422537b`  |
| 2192   | Layout 2 | `bb3f3422537b`  |
| 2189   | Layout 2 | `bb3f3422537b`  |
| 2183   | Layout 2 | `bb3f3422537b`  |
| 2179   | Layout 2 | `bb3f3422537b`  |
| 2171   | Layout 2 | `bb3f3422537b`  |
| 2163   | Layout 2 | `bb3f3422537b`  |
| 2156   | Layout 2 | `bb3f3422537b`  |
| 2151   | Layout 2 | `bb3f3422537b`  |
| 2147   | Layout 2 | `bb3f3422537b`  |
| 2142   | Layout 2 | `bb3f3422537b`  |
| 2138   | Layout 2 | `bb3f3422537b`  |
| 2134   | Layout 2 | `bb3f3422537b`  |
| 2130   | Layout 2 | `bb3f3422537b`  |
| 2122   | Layout 2 | `bb3f3422537b`  |
| 2107   | Layout 2 | `bb3f3422537b`  |
| 2098   | Layout 2 | `bb3f3422537b`  |
| 2089   | Layout 2 | `bb3f3422537b`  |
| 2081   | Layout 2 | `bb3f3422537b`  |
| 2073   | Layout 2 | `bb3f3422537b`  |
| 2067   | Layout 2 | `bb3f3422537b`  |
| 2063   | Layout 2 | `bb3f3422537b`  |
| 2059   | Layout 2 | `bb3f3422537b`  |
| 2052   | Layout 2 | `bb3f3422537b`  |
| 2044   | Layout 2 | `bb3f3422537b`  |
| 2039   | Layout 2 | `bb3f3422537b`  |
| 2032   | Layout 2 | `bb3f3422537b`  |
| 2025   | Layout 2 | `bb3f3422537b`  |
| 2011   | Layout 2 | `bb3f3422537b`  |
| 2005   | Layout 2 | `bb3f3422537b`  |
| 2000   | Layout 2 | `bb3f3422537b`  |
| 1996   | Layout 2 | `bb3f3422537b`  |
| 1991   | Layout 2 | `bb3f3422537b`  |
| 1985   | Layout 2 | `bb3f3422537b`  |
| 1980   | Layout 2 | `bb3f3422537b`  |
| 1969   | Layout 2 | `bb3f3422537b`  |
| 1964   | Layout 2 | `bb3f3422537b`  |
| 1958   | Layout 2 | `bb3f3422537b`  |
| 1950   | Layout 2 | `bb3f3422537b`  |
| 1945   | Layout 2 | `bb3f3422537b`  |
| 1937   | Layout 2 | `bb3f3422537b`  |
| 1933   | Layout 2 | `bb3f3422537b`  |
| 1927   | Layout 2 | `bb3f3422537b`  |
| 1921   | Layout 2 | `bb3f3422537b`  |
| 1914   | Layout 2 | `bb3f3422537b`  |
| 1908   | Layout 2 | `bb3f3422537b`  |
| 1897   | Layout 2 | `bb3f3422537b`  |
| 1892   | Layout 2 | `bb3f3422537b`  |
| 1886   | Layout 2 | `bb3f3422537b`  |
| 1881   | Layout 2 | `bb3f3422537b`  |
| 1871   | Layout 2 | `bb3f3422537b`  |
| 1866   | Layout 2 | `bb3f3422537b`  |
| 1862   | Layout 2 | `bb3f3422537b`  |
| 1854   | Layout 2 | `bb3f3422537b`  |
| 1846   | Layout 2 | `bb3f3422537b`  |
| 1838   | Layout 2 | `bb3f3422537b`  |
| 1832   | Layout 2 | `bb3f3422537b`  |
| 1826   | Layout 2 | `bb3f3422537b`  |
| 1822   | Layout 2 | `bb3f3422537b`  |
| 1818   | Layout 2 | `bb3f3422537b`  |
| 1804   | Layout 2 | `bb3f3422537b`  |
| 1794   | Layout 2 | `bb3f3422537b`  |
| 1790   | Layout 2 | `bb3f3422537b`  |
| 1784   | Layout 2 | `bb3f3422537b`  |
| 1774   | Layout 2 | `bb3f3422537b`  |
| 1771   | Layout 2 | `bb3f3422537b`  |
| 1762   | Layout 2 | `bb3f3422537b`  |
| 1759   | Layout 2 | `bb3f3422537b`  |
| 1754   | Layout 2 | `bb3f3422537b`  |
| 1749   | Layout 2 | `bb3f3422537b`  |
| 1743   | Layout 2 | `bb3f3422537b`  |
| 1737   | Layout 2 | `bb3f3422537b`  |
| 1731   | Layout 2 | `bb3f3422537b`  |
| 1725   | Layout 2 | `bb3f3422537b`  |
| 1717   | Layout 2 | `bb3f3422537b`  |
| 1710   | Layout 2 | `bb3f3422537b`  |
| 1704   | Layout 2 | `bb3f3422537b`  |
| 1698   | Layout 2 | `bb3f3422537b`  |
| 1690   | Layout 2 | `bb3f3422537b`  |
| 1685   | Layout 2 | `bb3f3422537b`  |
| 1680   | Layout 2 | `bb3f3422537b`  |
| 1674   | Layout 2 | `bb3f3422537b`  |
| 1668   | Layout 2 | `bb3f3422537b`  |
| 1659   | Layout 2 | `bb3f3422537b`  |
| 1649   | Layout 2 | `bb3f3422537b`  |
| 1642   | Layout 2 | `bb3f3422537b`  |
| 1636   | Layout 2 | `bb3f3422537b`  |
| 1628   | Layout 2 | `bb3f3422537b`  |
| 1622   | Layout 2 | `bb3f3422537b`  |
| 1614   | Layout 2 | `bb3f3422537b`  |
| 1608   | Layout 2 | `bb3f3422537b`  |
| 1602   | Layout 2 | `bb3f3422537b`  |
| 1598   | Layout 2 | `bb3f3422537b`  |
| 1594   | Layout 2 | `bb3f3422537b`  |
| 1590   | Layout 2 | `bb3f3422537b`  |
| 1587   | Layout 2 | `bb3f3422537b`  |
| 1584   | Layout 2 | `bb3f3422537b`  |
| 1579   | Layout 2 | `bb3f3422537b`  |
| 1572   | Layout 2 | `bb3f3422537b`  |
| 1565   | Layout 2 | `bb3f3422537b`  |
| 1559   | Layout 2 | `bb3f3422537b`  |
| 1554   | Layout 2 | `bb3f3422537b`  |
| 1547   | Layout 2 | `bb3f3422537b`  |
| 1537   | Layout 2 | `bb3f3422537b`  |
| 1529   | Layout 2 | `bb3f3422537b`  |
| 1524   | Layout 2 | `bb3f3422537b`  |
| 1519   | Layout 2 | `bb3f3422537b`  |
| 1509   | Layout 2 | `bb3f3422537b`  |
| 1506   | Layout 2 | `bb3f3422537b`  |
| 1504   | Layout 2 | `bb3f3422537b`  |
| 1500   | Layout 2 | `bb3f3422537b`  |
| 1493   | Layout 2 | `bb3f3422537b`  |
| 1489   | Layout 2 | `bb3f3422537b`  |
| 1485   | Layout 2 | `bb3f3422537b`  |
| 1481   | Layout 2 | `bb3f3422537b`  |
| 1474   | Layout 2 | `bb3f3422537b`  |
| 1466   | Layout 2 | `bb3f3422537b`  |
| 1462   | Layout 2 | `bb3f3422537b`  |
| 1459   | Layout 2 | `bb3f3422537b`  |
| 1453   | Layout 2 | `bb3f3422537b`  |
| 1450   | Layout 2 | `bb3f3422537b`  |
| 1445   | Layout 2 | `bb3f3422537b`  |
| 1439   | Layout 2 | `bb3f3422537b`  |
| 1433   | Layout 2 | `bb3f3422537b`  |
| 1430   | Layout 2 | `bb3f3422537b`  |
| 1426   | Layout 2 | `bb3f3422537b`  |
| 1421   | Layout 2 | `bb3f3422537b`  |
| 1417   | Layout 2 | `bb3f3422537b`  |
| 1416   | Layout 2 | `bb3f3422537b`  |
| 1409   | Layout 2 | `bb3f3422537b`  |
| 1405   | Layout 2 | `bb3f3422537b`  |
| 1401   | Layout 2 | `bb3f3422537b`  |
| 1396   | Layout 2 | `bb3f3422537b`  |
| 1391   | Layout 2 | `bb3f3422537b`  |
| 1390   | Layout 2 | `bb3f3422537b`  |
| 1386   | Layout 2 | `bb3f3422537b`  |
| 1381   | Layout 2 | `bb3f3422537b`  |
| 1379   | Layout 2 | `bb3f3422537b`  |
| 1372   | Layout 2 | `bb3f3422537b`  |
| 1366   | Layout 2 | `bb3f3422537b`  |
| 1364   | Layout 2 | `bb3f3422537b`  |
| 1363   | Layout 2 | `bb3f3422537b`  |
| 1360   | Layout 2 | `bb3f3422537b`  |
| 1358   | Layout 2 | `bb3f3422537b`  |
| 1355   | Layout 2 | `bb3f3422537b`  |
| 1351   | Layout 2 | `bb3f3422537b`  |
| 1348   | Layout 2 | `bb3f3422537b`  |
| 1346   | Layout 2 | `bb3f3422537b`  |
| 1341   | Layout 1 | `bb3f3422537b`  |
| 1340   | Layout 1 | `bb3f3422537b`  |
| 1338   | Layout 1 | `bb3f3422537b`  |
| 1335   | Layout 1 | `bb3f3422537b`  |
| 1333   | Layout 1 | `bb3f3422537b`  |
| 1329   | Layout 1 | `bb3f3422537b`  |
| 1327   | Layout 1 | `bb3f3422537b`  |
| 1324   | Layout 1 | `bb3f3422537b`  |
| 1321   | Layout 1 | `bb3f3422537b`  |
| 1319   | Layout 1 | `bb3f3422537b`  |
| 1318   | Layout 1 | `bb3f3422537b`  |
| 1316   | Layout 1 | `bb3f3422537b`  |
| 1313   | Layout 1 | `bb3f3422537b`  |
| 1311   | Layout 1 | `bb3f3422537b`  |
| 1309   | Layout 1 | `bb3f3422537b`  |
| 1304   | Layout 1 | `bb3f3422537b`  |
| 1292   | Layout 1 | `bb3f3422537b`  |
| 1286   | Layout 1 | `bb3f3422537b`  |
| 1280   | No file  | `bb3f3422537b`  |
| 1276   | No file  | `bb3f3422537b`  |
| 1267   | No file  | `bb3f3422537b`  |
| 1261   | No file  | `bb3f3422537b`  |
| 1256   | No file  | `bb3f3422537b`  |
| 1250   | No file  | `bb3f3422537b`  |
| 1246   | No file  | `bb3f3422537b`  |
| 1239   | No file  | `bb3f3422537b`  |
| 1230   | No file  | `bb3f3422537b`  |
| 1226   | No file  | `bb3f3422537b`  |
| 1220   | No file  | `bb3f3422537b`  |
| 1217   | No file  | `bb3f3422537b`  |
| 1211   | No file  | `bb3f3422537b`  |
| 1210   | No file  | `bb3f3422537b`  |
| 1208   | No file  | `bb3f3422537b`  |
| 1203   | No file  | `bb3f3422537b`  |
| 1197   | No file  | `bb3f3422537b`  |
| 1194   | No file  | `bb3f3422537b`  |
| 1192   | No file  | `bb3f3422537b`  |
| 1187   | No file  | `bb3f3422537b`  |
| 1183   | No file  | `bb3f3422537b`  |
| 1177   | No file  | `bb3f3422537b`  |
| 1173   | No file  | `bb3f3422537b`  |
| 1167   | No file  | `bb3f3422537b`  |
| 1164   | No file  | `bb3f3422537b`  |
| 1156   | No file  | `bb3f3422537b`  |
| 1149   | No file  | `bb3f3422537b`  |
| 1144   | No file  | `bb3f3422537b`  |
| 1137   | No file  | `bb3f3422537b`  |
| 1132   | No file  | `bb3f3422537b`  |
| 1127   | No file  | `bb3f3422537b`  |
| 1122   | No file  | `bb3f3422537b`  |
| 1118   | No file  | `bb3f3422537b`  |
| 1114   | No file  | `bb3f3422537b`  |
| 1109   | No file  | `bb3f3422537b`  |
| 1102   | No file  | `bb3f3422537b`  |
| 1096   | No file  | `bb3f3422537b`  |
| 1088   | No file  | `bb3f3422537b`  |
| 1081   | No file  | `bb3f3422537b`  |
| 1076   | No file  | `bb3f3422537b`  |
| 1069   | No file  | `bb3f3422537b`  |
| 1064   | No file  | `bb3f3422537b`  |
| 1058   | No file  | `bb3f3422537b`  |
| 1051   | No file  | `bb3f3422537b`  |
| 1044   | No file  | `bb3f3422537b`  |
| 1036   | No file  | `bb3f3422537b`  |
| 1026   | No file  | `bb3f3422537b`  |
| 1016   | No file  | `bb3f3422537b`  |
| 1009   | No file  | `bb3f3422537b`  |
| 1005   | No file  | `bb3f3422537b`  |
| 1000   | No file  | `bb3f3422537b`  |
| 998    | No file  | `bb3f3422537b`  |
| 990    | No file  | `bb3f3422537b`  |
| 979    | No file  | `bb3f3422537b`  |
| 972    | No file  | `bb3f3422537b`  |
| 963    | No file  | `bb3f3422537b`  |
| 955    | No file  | `bb3f3422537b`  |
| 946    | No file  | `bb3f3422537b`  |
| 938    | No file  | `bb3f3422537b`  |
| 927    | No file  | `bb3f3422537b`  |
| 911    | No file  | `bb3f3422537b`  |
| 904    | No file  | `bb3f3422537b`  |
| 899    | No file  | `bb3f3422537b`  |
| 894    | No file  | `bb3f3422537b`  |
| 885    | No file  | `bb3f3422537b`  |
| 879    | No file  | `bb3f3422537b`  |
| 872    | No file  | `bb3f3422537b`  |
| 864    | No file  | `bb3f3422537b`  |
| 855    | No file  | `bb3f3422537b`  |
| 853    | No file  | `bb3f3422537b`  |
| 845    | No file  | `bb3f3422537b`  |
| 837    | No file  | `bb3f3422537b`  |
| 829    | No file  | `bb3f3422537b`  |
| 822    | No file  | `bb3f3422537b`  |
| 814    | No file  | `bb3f3422537b`  |
| 805    | No file  | `bb3f3422537b`  |
| 794    | No file  | `bb3f3422537b`  |
| 787    | No file  | `bb3f3422537b`  |
| 780    | No file  | `bb3f3422537b`  |
| 771    | No file  | `bb3f3422537b`  |
| 760    | No file  | `bb3f3422537b`  |
| 748    | No file  | `bb3f3422537b`  |
| 741    | No file  | `bb3f3422537b`  |
| 736    | No file  | `bb3f3422537b`  |
| 731    | No file  | `bb3f3422537b`  |
| 723    | No file  | `bb3f3422537b`  |
| 711    | No file  | `bb3f3422537b`  |
| 707    | No file  | `bb3f3422537b`  |
| 697    | No file  | `bb3f3422537b`  |
| 689    | No file  | `bb3f3422537b`  |
| 683    | No file  | `bb3f3422537b`  |
| 678    | No file  | `bb3f3422537b`  |
| 670    | No file  | `bb3f3422537b`  |
| 661    | No file  | `bb3f3422537b`  |
| 656    | No file  | `bb3f3422537b`  |
| 652    | No file  | `bb3f3422537b`  |
| 643    | No file  | `bb3f3422537b`  |
| 637    | No file  | `bb3f3422537b`  |
| 630    | No file  | `bb3f3422537b`  |
| 627    | No file  | `bb3f3422537b`  |
| 621    | No file  | `bb3f3422537b`  |
| 617    | No file  | `bb3f3422537b`  |
| 615    | No file  | `bb3f3422537b`  |
| 606    | No file  | `bb3f3422537b`  |
| 599    | No file  | `bb3f3422537b`  |
| 592    | No file  | `bb3f3422537b`  |
| 586    | No file  | `bb3f3422537b`  |
| 577    | No file  | `bb3f3422537b`  |
| 569    | No file  | `bb3f3422537b`  |
| 561    | No file  | `bb3f3422537b`  |
| 554    | No file  | `bb3f3422537b`  |
| 542    | No file  | `bb3f3422537b`  |
| 532    | No file  | `bb3f3422537b`  |
| 531    | No file  | `bb3f3422537b`  |
| 526    | No file  | `bb3f3422537b`  |
| 521    | No file  | `bb3f3422537b`  |
| 517    | No file  | `bb3f3422537b`  |
| 510    | No file  | `bb3f3422537b`  |
| 508    | No file  | `bb3f3422537b`  |
| 504    | No file  | `bb3f3422537b`  |
| 497    | No file  | `bb3f3422537b`  |
| 491    | No file  | `bb3f3422537b`  |
| 485    | No file  | `bb3f3422537b`  |
| 478    | No file  | `bb3f3422537b`  |
| 472    | No file  | `bb3f3422537b`  |
| 466    | No file  | `bb3f3422537b`  |
| 457    | No file  | `bb3f3422537b`  |
| 452    | No file  | `bb3f3422537b`  |
| 449    | No file  | `bb3f3422537b`  |
| 435    | No file  | `bb3f3422537b`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                        |
| --------------------- | -------- | ------------------------------------------- |
| `languagedata_en.loc` | Optional | NPC names (6), item names (0)               |

`npcgiftoffset.dbss` is the ID-keyed index into this file (below).
`npcgiftetc.bss` holds the global gift-system values, see
[npcgiftetc_bss.md](../bss/npcgiftetc_bss.md).

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `npc_id`, a character key, to a u32.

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
| `+0x04` | u32  | intimacy_min | Lowest Amity gained by giving this item                       |
| `+0x08` | u32  | intimacy_max | Highest Amity gained. Equal to `intimacy_min` on every row, so each gift gives a fixed amount |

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
| `+0x08` | u32  | data_size   | Byte count after the leading `npc_id`                                 |

`record_start = data_offset - 4`

## Layout 2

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
| `+0x06` | u32  | data_size | |

## Layout 1

The records have no `npc_id`: it stands only in the offset row, whose `data_offset`
is the record start. The Offset Record is the one of Layout 2.

### Gift Record (variable: 4 bytes + gift rows)

| Offset  | Type                 | Field      | Notes                            |
| ------- | -------------------- | ---------- | -------------------------------- |
| `+0x00` | u32                  | gift_count | |
| `+0x04` | Gift Row[gift_count] | gifts | |

## Field Names

`intimacy_min` and `intimacy_max` are the columns `IntimacyMin` and
`IntimacyMax` of the `NpcGift_Table` sheet of the version 1784 server
datasheets, in the order the game code of client 1784 reads them. Earlier
versions of this doc called them `amity_a` and `amity_b`, and the upper half of
`data_size` `unknown_08`.

## Notes

- `npcgift.dbss` and [`npcgiftdata.dbss`](npcgiftdata_dbss.md) share the same 24 NPC IDs and offset record order, but the main records are not stored in ID-sorted order.
- `item_id` is ambiguous across LOC types; use str_type=0 for item display names, not str_type=34 knowledge names.
- Example: NPC 40012 (Crio) accepts item 7023, which resolves via str_type=0 to "Haystack" and via str_type=34 to "Omelet". Use str_type=0 for gift item names.
- `npc_id` resolves via LOC str_type=32, str_id4=29 for the "Give Gift" interaction label.
