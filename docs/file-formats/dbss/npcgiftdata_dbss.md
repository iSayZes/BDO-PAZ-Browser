# `npcgiftdata.dbss` Format

## Purpose

The NPC's reply to a confession (the Confess button of the gift window): one
variable-length record per NPC with the Korean text. The NPC IDs are the same
24 as in [`npcgift.dbss`](npcgift_dbss.md), which holds the accepted gift
items. LOC type 54 has the reply in the user's language, keyed by `npc_id`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records            | Row bytes                 |
| ------ | -------------- | ------------------------ | ----- | ------------------ | ------------------------- |
| 3      | 3561 and later | `npcgiftdata.dbss`       | 6,750 | 24 Dialogue Record | 34 to 464, 281 on average |
| 3      | 3561 and later | `npcgiftdataoffset.dbss` | 292   | 24 Offset Record   | 12                        |
| 2      | 1346 to 3537   | `npcgiftdata.dbss`       | 6,702 | 24 Dialogue Record | 32 to 462, 279 on average |
| 2      | 1346 to 3537   | `npcgiftdataoffset.dbss` | 244   | 24 Offset Record   | 10                        |
| 1      | 1286 to 1341   | `npcgiftdata.dbss`       | 6,654 | 24 Dialogue Record | 30 to 460, 277 on average |
| 1      | 1286 to 1341   | `npcgiftdataoffset.dbss` | 244   | 24 Offset Record   | 10                        |

| Layout | File                     | Known           | Unknown     |
| ------ | ------------------------ | --------------- | ----------- |
| 3      | `npcgiftdata.dbss`       | 6,654 B (98.6%) | 96 B (1.4%) |
| 3      | `npcgiftdataoffset.dbss` | 292 B (100.0%)  | 0 B (0.0%)  |
| 2      | `npcgiftdata.dbss`       | 6,606 B (98.6%) | 96 B (1.4%) |
| 2      | `npcgiftdataoffset.dbss` | 244 B (100.0%)  | 0 B (0.0%)  |
| 1      | `npcgiftdata.dbss`       | 6,558 B (98.6%) | 96 B (1.4%) |
| 1      | `npcgiftdataoffset.dbss` | 244 B (100.0%)  | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `c17b71958027`  |
| 3537   | Layout 2 | `c17b71958027`  |
| 3483   | Layout 2 | `c17b71958027`  |
| 3482   | Layout 2 | `c17b71958027`  |
| 3474   | Layout 2 | `c17b71958027`  |
| 3473   | Layout 2 | `c17b71958027`  |
| 3464   | Layout 2 | `c17b71958027`  |
| 3458   | Layout 2 | `c17b71958027`  |
| 3454   | Layout 2 | `c17b71958027`  |
| 3444   | Layout 2 | `c17b71958027`  |
| 3435   | Layout 2 | `c17b71958027`  |
| 3426   | Layout 2 | `c17b71958027`  |
| 3418   | Layout 2 | `c17b71958027`  |
| 3412   | Layout 2 | `c17b71958027`  |
| 3402   | Layout 2 | `c17b71958027`  |
| 3396   | Layout 2 | `c17b71958027`  |
| 3387   | Layout 2 | `c17b71958027`  |
| 3381   | Layout 2 | `c17b71958027`  |
| 3373   | Layout 2 | `c17b71958027`  |
| 3364   | Layout 2 | `c17b71958027`  |
| 3356   | Layout 2 | `c17b71958027`  |
| 3349   | Layout 2 | `c17b71958027`  |
| 3342   | Layout 2 | `c17b71958027`  |
| 3335   | Layout 2 | `c17b71958027`  |
| 3326   | Layout 2 | `c17b71958027`  |
| 3321   | Layout 2 | `c17b71958027`  |
| 3314   | Layout 2 | `c17b71958027`  |
| 3303   | Layout 2 | `c17b71958027`  |
| 3302   | Layout 2 | `c17b71958027`  |
| 3293   | Layout 2 | `c17b71958027`  |
| 3283   | Layout 2 | `c17b71958027`  |
| 3275   | Layout 2 | `c17b71958027`  |
| 3267   | Layout 2 | `c17b71958027`  |
| 3258   | Layout 2 | `c17b71958027`  |
| 3251   | Layout 2 | `c17b71958027`  |
| 3242   | Layout 2 | `c17b71958027`  |
| 3235   | Layout 2 | `c17b71958027`  |
| 3229   | Layout 2 | `c17b71958027`  |
| 3212   | Layout 2 | `c17b71958027`  |
| 3203   | Layout 2 | `c17b71958027`  |
| 3193   | Layout 2 | `c17b71958027`  |
| 3186   | Layout 2 | `c17b71958027`  |
| 3177   | Layout 2 | `c17b71958027`  |
| 3169   | Layout 2 | `c17b71958027`  |
| 3158   | Layout 2 | `c17b71958027`  |
| 3151   | Layout 2 | `c17b71958027`  |
| 3144   | Layout 2 | `c17b71958027`  |
| 3133   | Layout 2 | `c17b71958027`  |
| 3125   | Layout 2 | `c17b71958027`  |
| 3118   | Layout 2 | `c17b71958027`  |
| 3111   | Layout 2 | `c17b71958027`  |
| 3103   | Layout 2 | `c17b71958027`  |
| 3095   | Layout 2 | `c17b71958027`  |
| 3086   | Layout 2 | `c17b71958027`  |
| 3072   | Layout 2 | `c17b71958027`  |
| 3062   | Layout 2 | `c17b71958027`  |
| 3052   | Layout 2 | `c17b71958027`  |
| 3045   | Layout 2 | `c17b71958027`  |
| 3037   | Layout 2 | `c17b71958027`  |
| 3030   | Layout 2 | `c17b71958027`  |
| 3021   | Layout 2 | `c17b71958027`  |
| 3012   | Layout 2 | `c17b71958027`  |
| 3002   | Layout 2 | `c17b71958027`  |
| 2995   | Layout 2 | `c17b71958027`  |
| 2987   | Layout 2 | `c17b71958027`  |
| 2978   | Layout 2 | `c17b71958027`  |
| 2970   | Layout 2 | `c17b71958027`  |
| 2959   | Layout 2 | `c17b71958027`  |
| 2951   | Layout 2 | `c17b71958027`  |
| 2942   | Layout 2 | `c17b71958027`  |
| 2935   | Layout 2 | `c17b71958027`  |
| 2932   | Layout 2 | `c17b71958027`  |
| 2923   | Layout 2 | `c17b71958027`  |
| 2919   | Layout 2 | `c17b71958027`  |
| 2907   | Layout 2 | `c17b71958027`  |
| 2900   | Layout 2 | `c17b71958027`  |
| 2891   | Layout 2 | `c17b71958027`  |
| 2882   | Layout 2 | `c17b71958027`  |
| 2872   | Layout 2 | `c17b71958027`  |
| 2863   | Layout 2 | `c17b71958027`  |
| 2855   | Layout 2 | `c17b71958027`  |
| 2849   | Layout 2 | `c17b71958027`  |
| 2844   | Layout 2 | `c17b71958027`  |
| 2834   | Layout 2 | `c17b71958027`  |
| 2825   | Layout 2 | `c17b71958027`  |
| 2819   | Layout 2 | `c17b71958027`  |
| 2811   | Layout 2 | `c17b71958027`  |
| 2803   | Layout 2 | `c17b71958027`  |
| 2794   | Layout 2 | `c17b71958027`  |
| 2783   | Layout 2 | `c17b71958027`  |
| 2774   | Layout 2 | `c17b71958027`  |
| 2765   | Layout 2 | `c17b71958027`  |
| 2756   | Layout 2 | `c17b71958027`  |
| 2750   | Layout 2 | `c17b71958027`  |
| 2743   | Layout 2 | `c17b71958027`  |
| 2736   | Layout 2 | `c17b71958027`  |
| 2726   | Layout 2 | `c17b71958027`  |
| 2717   | Layout 2 | `c17b71958027`  |
| 2709   | Layout 2 | `c17b71958027`  |
| 2703   | Layout 2 | `c17b71958027`  |
| 2695   | Layout 2 | `c17b71958027`  |
| 2684   | Layout 2 | `c17b71958027`  |
| 2672   | Layout 2 | `c17b71958027`  |
| 2665   | Layout 2 | `c17b71958027`  |
| 2657   | Layout 2 | `c17b71958027`  |
| 2649   | Layout 2 | `c17b71958027`  |
| 2644   | Layout 2 | `c17b71958027`  |
| 2637   | Layout 2 | `c17b71958027`  |
| 2629   | Layout 2 | `c17b71958027`  |
| 2619   | Layout 2 | `c17b71958027`  |
| 2612   | Layout 2 | `c17b71958027`  |
| 2606   | Layout 2 | `c17b71958027`  |
| 2602   | Layout 2 | `c17b71958027`  |
| 2601   | Layout 2 | `c17b71958027`  |
| 2592   | Layout 2 | `c17b71958027`  |
| 2583   | Layout 2 | `c17b71958027`  |
| 2575   | Layout 2 | `c17b71958027`  |
| 2567   | Layout 2 | `c17b71958027`  |
| 2560   | Layout 2 | `c17b71958027`  |
| 2553   | Layout 2 | `c17b71958027`  |
| 2545   | Layout 2 | `c17b71958027`  |
| 2538   | Layout 2 | `c17b71958027`  |
| 2529   | Layout 2 | `c17b71958027`  |
| 2519   | Layout 2 | `c17b71958027`  |
| 2513   | Layout 2 | `c17b71958027`  |
| 2510   | Layout 2 | `c17b71958027`  |
| 2507   | Layout 2 | `c17b71958027`  |
| 2503   | Layout 2 | `c17b71958027`  |
| 2498   | Layout 2 | `c17b71958027`  |
| 2492   | Layout 2 | `c17b71958027`  |
| 2487   | Layout 2 | `c17b71958027`  |
| 2480   | Layout 2 | `c17b71958027`  |
| 2474   | Layout 2 | `c17b71958027`  |
| 2468   | Layout 2 | `c17b71958027`  |
| 2460   | Layout 2 | `c17b71958027`  |
| 2453   | Layout 2 | `c17b71958027`  |
| 2444   | Layout 2 | `c17b71958027`  |
| 2438   | Layout 2 | `c17b71958027`  |
| 2434   | Layout 2 | `c17b71958027`  |
| 2429   | Layout 2 | `c17b71958027`  |
| 2421   | Layout 2 | `c17b71958027`  |
| 2414   | Layout 2 | `c17b71958027`  |
| 2407   | Layout 2 | `c17b71958027`  |
| 2401   | Layout 2 | `c17b71958027`  |
| 2397   | Layout 2 | `c17b71958027`  |
| 2393   | Layout 2 | `c17b71958027`  |
| 2384   | Layout 2 | `c17b71958027`  |
| 2378   | Layout 2 | `c17b71958027`  |
| 2372   | Layout 2 | `c17b71958027`  |
| 2358   | Layout 2 | `c17b71958027`  |
| 2352   | Layout 2 | `c17b71958027`  |
| 2347   | Layout 2 | `c17b71958027`  |
| 2343   | Layout 2 | `c17b71958027`  |
| 2335   | Layout 2 | `c17b71958027`  |
| 2327   | Layout 2 | `c17b71958027`  |
| 2324   | Layout 2 | `c17b71958027`  |
| 2319   | Layout 2 | `c17b71958027`  |
| 2313   | Layout 2 | `c17b71958027`  |
| 2308   | Layout 2 | `c17b71958027`  |
| 2302   | Layout 2 | `c17b71958027`  |
| 2295   | Layout 2 | `c17b71958027`  |
| 2290   | Layout 2 | `c17b71958027`  |
| 2284   | Layout 2 | `c17b71958027`  |
| 2276   | Layout 2 | `c17b71958027`  |
| 2269   | Layout 2 | `c17b71958027`  |
| 2259   | Layout 2 | `c17b71958027`  |
| 2250   | Layout 2 | `c17b71958027`  |
| 2243   | Layout 2 | `c17b71958027`  |
| 2235   | Layout 2 | `c17b71958027`  |
| 2229   | Layout 2 | `c17b71958027`  |
| 2224   | Layout 2 | `c17b71958027`  |
| 2218   | Layout 2 | `c17b71958027`  |
| 2215   | Layout 2 | `c17b71958027`  |
| 2207   | Layout 2 | `c17b71958027`  |
| 2203   | Layout 2 | `c17b71958027`  |
| 2196   | Layout 2 | `c17b71958027`  |
| 2192   | Layout 2 | `c17b71958027`  |
| 2189   | Layout 2 | `c17b71958027`  |
| 2183   | Layout 2 | `c17b71958027`  |
| 2179   | Layout 2 | `c17b71958027`  |
| 2171   | Layout 2 | `c17b71958027`  |
| 2163   | Layout 2 | `c17b71958027`  |
| 2156   | Layout 2 | `c17b71958027`  |
| 2151   | Layout 2 | `c17b71958027`  |
| 2147   | Layout 2 | `c17b71958027`  |
| 2142   | Layout 2 | `c17b71958027`  |
| 2138   | Layout 2 | `c17b71958027`  |
| 2134   | Layout 2 | `c17b71958027`  |
| 2130   | Layout 2 | `c17b71958027`  |
| 2122   | Layout 2 | `c17b71958027`  |
| 2107   | Layout 2 | `c17b71958027`  |
| 2098   | Layout 2 | `c17b71958027`  |
| 2089   | Layout 2 | `c17b71958027`  |
| 2081   | Layout 2 | `c17b71958027`  |
| 2073   | Layout 2 | `c17b71958027`  |
| 2067   | Layout 2 | `c17b71958027`  |
| 2063   | Layout 2 | `c17b71958027`  |
| 2059   | Layout 2 | `c17b71958027`  |
| 2052   | Layout 2 | `c17b71958027`  |
| 2044   | Layout 2 | `c17b71958027`  |
| 2039   | Layout 2 | `c17b71958027`  |
| 2032   | Layout 2 | `c17b71958027`  |
| 2025   | Layout 2 | `c17b71958027`  |
| 2011   | Layout 2 | `c17b71958027`  |
| 2005   | Layout 2 | `c17b71958027`  |
| 2000   | Layout 2 | `c17b71958027`  |
| 1996   | Layout 2 | `c17b71958027`  |
| 1991   | Layout 2 | `c17b71958027`  |
| 1985   | Layout 2 | `c17b71958027`  |
| 1980   | Layout 2 | `c17b71958027`  |
| 1969   | Layout 2 | `c17b71958027`  |
| 1964   | Layout 2 | `c17b71958027`  |
| 1958   | Layout 2 | `c17b71958027`  |
| 1950   | Layout 2 | `c17b71958027`  |
| 1945   | Layout 2 | `c17b71958027`  |
| 1937   | Layout 2 | `c17b71958027`  |
| 1933   | Layout 2 | `c17b71958027`  |
| 1927   | Layout 2 | `c17b71958027`  |
| 1921   | Layout 2 | `c17b71958027`  |
| 1914   | Layout 2 | `c17b71958027`  |
| 1908   | Layout 2 | `c17b71958027`  |
| 1897   | Layout 2 | `c17b71958027`  |
| 1892   | Layout 2 | `c17b71958027`  |
| 1886   | Layout 2 | `c17b71958027`  |
| 1881   | Layout 2 | `c17b71958027`  |
| 1871   | Layout 2 | `c17b71958027`  |
| 1866   | Layout 2 | `c17b71958027`  |
| 1862   | Layout 2 | `c17b71958027`  |
| 1854   | Layout 2 | `c17b71958027`  |
| 1846   | Layout 2 | `c17b71958027`  |
| 1838   | Layout 2 | `c17b71958027`  |
| 1832   | Layout 2 | `c17b71958027`  |
| 1826   | Layout 2 | `c17b71958027`  |
| 1822   | Layout 2 | `c17b71958027`  |
| 1818   | Layout 2 | `c17b71958027`  |
| 1804   | Layout 2 | `c17b71958027`  |
| 1794   | Layout 2 | `c17b71958027`  |
| 1790   | Layout 2 | `c17b71958027`  |
| 1784   | Layout 2 | `c17b71958027`  |
| 1774   | Layout 2 | `c17b71958027`  |
| 1771   | Layout 2 | `c17b71958027`  |
| 1762   | Layout 2 | `c17b71958027`  |
| 1759   | Layout 2 | `c17b71958027`  |
| 1754   | Layout 2 | `c17b71958027`  |
| 1749   | Layout 2 | `c17b71958027`  |
| 1743   | Layout 2 | `c17b71958027`  |
| 1737   | Layout 2 | `c17b71958027`  |
| 1731   | Layout 2 | `c17b71958027`  |
| 1725   | Layout 2 | `c17b71958027`  |
| 1717   | Layout 2 | `c17b71958027`  |
| 1710   | Layout 2 | `c17b71958027`  |
| 1704   | Layout 2 | `c17b71958027`  |
| 1698   | Layout 2 | `c17b71958027`  |
| 1690   | Layout 2 | `c17b71958027`  |
| 1685   | Layout 2 | `c17b71958027`  |
| 1680   | Layout 2 | `c17b71958027`  |
| 1674   | Layout 2 | `c17b71958027`  |
| 1668   | Layout 2 | `c17b71958027`  |
| 1659   | Layout 2 | `c17b71958027`  |
| 1649   | Layout 2 | `c17b71958027`  |
| 1642   | Layout 2 | `c17b71958027`  |
| 1636   | Layout 2 | `c17b71958027`  |
| 1628   | Layout 2 | `c17b71958027`  |
| 1622   | Layout 2 | `c17b71958027`  |
| 1614   | Layout 2 | `c17b71958027`  |
| 1608   | Layout 2 | `c17b71958027`  |
| 1602   | Layout 2 | `c17b71958027`  |
| 1598   | Layout 2 | `c17b71958027`  |
| 1594   | Layout 2 | `c17b71958027`  |
| 1590   | Layout 2 | `c17b71958027`  |
| 1587   | Layout 2 | `c17b71958027`  |
| 1584   | Layout 2 | `c17b71958027`  |
| 1579   | Layout 2 | `c17b71958027`  |
| 1572   | Layout 2 | `c17b71958027`  |
| 1565   | Layout 2 | `c17b71958027`  |
| 1559   | Layout 2 | `c17b71958027`  |
| 1554   | Layout 2 | `c17b71958027`  |
| 1547   | Layout 2 | `c17b71958027`  |
| 1537   | Layout 2 | `c17b71958027`  |
| 1529   | Layout 2 | `c17b71958027`  |
| 1524   | Layout 2 | `c17b71958027`  |
| 1519   | Layout 2 | `c17b71958027`  |
| 1509   | Layout 2 | `c17b71958027`  |
| 1506   | Layout 2 | `c17b71958027`  |
| 1504   | Layout 2 | `c17b71958027`  |
| 1500   | Layout 2 | `c17b71958027`  |
| 1493   | Layout 2 | `c17b71958027`  |
| 1489   | Layout 2 | `c17b71958027`  |
| 1485   | Layout 2 | `c17b71958027`  |
| 1481   | Layout 2 | `c17b71958027`  |
| 1474   | Layout 2 | `c17b71958027`  |
| 1466   | Layout 2 | `c17b71958027`  |
| 1462   | Layout 2 | `c17b71958027`  |
| 1459   | Layout 2 | `c17b71958027`  |
| 1453   | Layout 2 | `c17b71958027`  |
| 1450   | Layout 2 | `c17b71958027`  |
| 1445   | Layout 2 | `c17b71958027`  |
| 1439   | Layout 2 | `c17b71958027`  |
| 1433   | Layout 2 | `c17b71958027`  |
| 1430   | Layout 2 | `c17b71958027`  |
| 1426   | Layout 2 | `c17b71958027`  |
| 1421   | Layout 2 | `c17b71958027`  |
| 1417   | Layout 2 | `c17b71958027`  |
| 1416   | Layout 2 | `c17b71958027`  |
| 1409   | Layout 2 | `c17b71958027`  |
| 1405   | Layout 2 | `c17b71958027`  |
| 1401   | Layout 2 | `c17b71958027`  |
| 1396   | Layout 2 | `c17b71958027`  |
| 1391   | Layout 2 | `c17b71958027`  |
| 1390   | Layout 2 | `c17b71958027`  |
| 1386   | Layout 2 | `c17b71958027`  |
| 1381   | Layout 2 | `c17b71958027`  |
| 1379   | Layout 2 | `c17b71958027`  |
| 1372   | Layout 2 | `c17b71958027`  |
| 1366   | Layout 2 | `c17b71958027`  |
| 1364   | Layout 2 | `c17b71958027`  |
| 1363   | Layout 2 | `c17b71958027`  |
| 1360   | Layout 2 | `c17b71958027`  |
| 1358   | Layout 2 | `c17b71958027`  |
| 1355   | Layout 2 | `c17b71958027`  |
| 1351   | Layout 2 | `c17b71958027`  |
| 1348   | Layout 2 | `c17b71958027`  |
| 1346   | Layout 2 | `c17b71958027`  |
| 1341   | Layout 1 | `c17b71958027`  |
| 1340   | Layout 1 | `c17b71958027`  |
| 1338   | Layout 1 | `c17b71958027`  |
| 1335   | Layout 1 | `c17b71958027`  |
| 1333   | Layout 1 | `c17b71958027`  |
| 1329   | Layout 1 | `c17b71958027`  |
| 1327   | Layout 1 | `c17b71958027`  |
| 1324   | Layout 1 | `c17b71958027`  |
| 1321   | Layout 1 | `c17b71958027`  |
| 1319   | Layout 1 | `c17b71958027`  |
| 1318   | Layout 1 | `c17b71958027`  |
| 1316   | Layout 1 | `c17b71958027`  |
| 1313   | Layout 1 | `c17b71958027`  |
| 1311   | Layout 1 | `c17b71958027`  |
| 1309   | Layout 1 | `c17b71958027`  |
| 1304   | Layout 1 | `c17b71958027`  |
| 1292   | Layout 1 | `c17b71958027`  |
| 1286   | Layout 1 | `c17b71958027`  |
| 1280   | No file  | `c17b71958027`  |
| 1276   | No file  | `c17b71958027`  |
| 1267   | No file  | `c17b71958027`  |
| 1261   | No file  | `c17b71958027`  |
| 1256   | No file  | `c17b71958027`  |
| 1250   | No file  | `c17b71958027`  |
| 1246   | No file  | `c17b71958027`  |
| 1239   | No file  | `c17b71958027`  |
| 1230   | No file  | `c17b71958027`  |
| 1226   | No file  | `c17b71958027`  |
| 1220   | No file  | `c17b71958027`  |
| 1217   | No file  | `c17b71958027`  |
| 1211   | No file  | `c17b71958027`  |
| 1210   | No file  | `c17b71958027`  |
| 1208   | No file  | `c17b71958027`  |
| 1203   | No file  | `c17b71958027`  |
| 1197   | No file  | `c17b71958027`  |
| 1194   | No file  | `c17b71958027`  |
| 1192   | No file  | `c17b71958027`  |
| 1187   | No file  | `c17b71958027`  |
| 1183   | No file  | `c17b71958027`  |
| 1177   | No file  | `c17b71958027`  |
| 1173   | No file  | `c17b71958027`  |
| 1167   | No file  | `c17b71958027`  |
| 1164   | No file  | `c17b71958027`  |
| 1156   | No file  | `c17b71958027`  |
| 1149   | No file  | `c17b71958027`  |
| 1144   | No file  | `c17b71958027`  |
| 1137   | No file  | `c17b71958027`  |
| 1132   | No file  | `c17b71958027`  |
| 1127   | No file  | `c17b71958027`  |
| 1122   | No file  | `c17b71958027`  |
| 1118   | No file  | `c17b71958027`  |
| 1114   | No file  | `c17b71958027`  |
| 1109   | No file  | `c17b71958027`  |
| 1102   | No file  | `c17b71958027`  |
| 1096   | No file  | `c17b71958027`  |
| 1088   | No file  | `c17b71958027`  |
| 1081   | No file  | `c17b71958027`  |
| 1076   | No file  | `c17b71958027`  |
| 1069   | No file  | `c17b71958027`  |
| 1064   | No file  | `c17b71958027`  |
| 1058   | No file  | `c17b71958027`  |
| 1051   | No file  | `c17b71958027`  |
| 1044   | No file  | `c17b71958027`  |
| 1036   | No file  | `c17b71958027`  |
| 1026   | No file  | `c17b71958027`  |
| 1016   | No file  | `c17b71958027`  |
| 1009   | No file  | `c17b71958027`  |
| 1005   | No file  | `c17b71958027`  |
| 1000   | No file  | `c17b71958027`  |
| 998    | No file  | `c17b71958027`  |
| 990    | No file  | `c17b71958027`  |
| 979    | No file  | `c17b71958027`  |
| 972    | No file  | `c17b71958027`  |
| 963    | No file  | `c17b71958027`  |
| 955    | No file  | `c17b71958027`  |
| 946    | No file  | `c17b71958027`  |
| 938    | No file  | `c17b71958027`  |
| 927    | No file  | `c17b71958027`  |
| 911    | No file  | `c17b71958027`  |
| 904    | No file  | `c17b71958027`  |
| 899    | No file  | `c17b71958027`  |
| 894    | No file  | `c17b71958027`  |
| 885    | No file  | `c17b71958027`  |
| 879    | No file  | `c17b71958027`  |
| 872    | No file  | `c17b71958027`  |
| 864    | No file  | `c17b71958027`  |
| 855    | No file  | `c17b71958027`  |
| 853    | No file  | `c17b71958027`  |
| 845    | No file  | `c17b71958027`  |
| 837    | No file  | `c17b71958027`  |
| 829    | No file  | `c17b71958027`  |
| 822    | No file  | `c17b71958027`  |
| 814    | No file  | `c17b71958027`  |
| 805    | No file  | `c17b71958027`  |
| 794    | No file  | `c17b71958027`  |
| 787    | No file  | `c17b71958027`  |
| 780    | No file  | `c17b71958027`  |
| 771    | No file  | `c17b71958027`  |
| 760    | No file  | `c17b71958027`  |
| 748    | No file  | `c17b71958027`  |
| 741    | No file  | `c17b71958027`  |
| 736    | No file  | `c17b71958027`  |
| 731    | No file  | `c17b71958027`  |
| 723    | No file  | `c17b71958027`  |
| 711    | No file  | `c17b71958027`  |
| 707    | No file  | `c17b71958027`  |
| 697    | No file  | `c17b71958027`  |
| 689    | No file  | `c17b71958027`  |
| 683    | No file  | `c17b71958027`  |
| 678    | No file  | `c17b71958027`  |
| 670    | No file  | `c17b71958027`  |
| 661    | No file  | `c17b71958027`  |
| 656    | No file  | `c17b71958027`  |
| 652    | No file  | `c17b71958027`  |
| 643    | No file  | `c17b71958027`  |
| 637    | No file  | `c17b71958027`  |
| 630    | No file  | `c17b71958027`  |
| 627    | No file  | `c17b71958027`  |
| 621    | No file  | `c17b71958027`  |
| 617    | No file  | `c17b71958027`  |
| 615    | No file  | `c17b71958027`  |
| 606    | No file  | `c17b71958027`  |
| 599    | No file  | `c17b71958027`  |
| 592    | No file  | `c17b71958027`  |
| 586    | No file  | `c17b71958027`  |
| 577    | No file  | `c17b71958027`  |
| 569    | No file  | `c17b71958027`  |
| 561    | No file  | `c17b71958027`  |
| 554    | No file  | `c17b71958027`  |
| 542    | No file  | `c17b71958027`  |
| 532    | No file  | `c17b71958027`  |
| 531    | No file  | `c17b71958027`  |
| 526    | No file  | `c17b71958027`  |
| 521    | No file  | `c17b71958027`  |
| 517    | No file  | `c17b71958027`  |
| 510    | No file  | `c17b71958027`  |
| 508    | No file  | `c17b71958027`  |
| 504    | No file  | `c17b71958027`  |
| 497    | No file  | `c17b71958027`  |
| 491    | No file  | `c17b71958027`  |
| 485    | No file  | `c17b71958027`  |
| 478    | No file  | `c17b71958027`  |
| 472    | No file  | `c17b71958027`  |
| 466    | No file  | `c17b71958027`  |
| 457    | No file  | `c17b71958027`  |
| 452    | No file  | `c17b71958027`  |
| 449    | No file  | `c17b71958027`  |
| 435    | No file  | `c17b71958027`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                       |
| --------------------- | -------- | ------------------------------------------ |
| `languagedata_en.loc` | Optional | NPC names (6), confession replies (54)     |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `npc_id`, a character key, to a u32.

### File Layout

| Offset  | Type                   | Field   | Notes                                     |
| ------- | ---------------------- | ------- | ----------------------------------------- |
| `+0x00` | u32                    | count   | Number of dialogue records (observed: 24) |
| `+0x04` | Dialogue Record[count] | records | See Dialogue Record                       |

### Dialogue Record (variable: 20 bytes + text)

| Offset      | Type   | Field           | Notes                                                                                                                        |
| ----------- | ------ | --------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`     | u32    | npc_id          | NPC key                                                                                                                      |
| `+0x04`     | u32    | money_rate      | `MoneyRate` of the `NpcGift_NpcData` sheet: `70` on 23 records, `35` on NPC 43408 (Luwensley) |
| `+0x08`     | str16  | text            | Korean confession reply; the count is the number of visible UTF-16 code units                                                |
| `text+0x00` | u32    | unknown_tail_00 | `0` on every record of clients 1396, 1784, 2959, 3537 and 3561. Other values on some clients, see Open Questions |

### `npcgiftdataoffset.dbss`

The 12-byte offset record layout of
[`npcgiftoffset.dbss`](npcgift_dbss.md#npcgiftoffsetdbss), but offsets point
into `npcgiftdata.dbss`. The `data_size` equals `12 + 2 x` the `text` count `+ 4`,
excluding the leading `npc_id`.

| Offset  | Type                 | Field   | Notes                                     |
| ------- | -------------------- | ------- | ----------------------------------------- |
| `+0x00` | u32                  | count   | Number of dialogue records (observed: 24) |
| `+0x04` | Offset Record[count] | records | See Offset Record                         |

### Offset Record (12 bytes)

| Offset  | Type | Field       | Notes                                                                     |
| ------- | ---- | ----------- | ------------------------------------------------------------------------- |
| `+0x00` | u32  | npc_id      | NPC key; matches the record's leading `npc_id`                            |
| `+0x04` | u32  | data_offset | Byte offset into `npcgiftdata.dbss`; points 4 bytes past the record start |
| `+0x08` | u32  | data_size   | Byte count after the leading `npc_id`                                     |

## Layout 2

`npc_id` is a u16, and `data_offset` points 2 bytes past the record start.

### Dialogue Record (variable: 18 bytes + text)

| Offset      | Type   | Field           | Notes                                                                                                                        |
| ----------- | ------ | --------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`     | u16    | npc_id | |
| `+0x02`     | u32    | money_rate | |
| `+0x06`     | str16  | text | |
| `text+0x00` | u32    | unknown_tail_00 | |

### Offset Record (10 bytes)

| Offset  | Type | Field       | Notes                                                                     |
| ------- | ---- | ----------- | ------------------------------------------------------------------------- |
| `+0x00` | u16  | npc_id | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Layout 1

The records have no `npc_id`: it stands only in the offset row, whose `data_offset`
is the record start. The Offset Record is the one of Layout 2.

### Dialogue Record (variable: 16 bytes + text)

| Offset      | Type   | Field           | Notes |
| ----------- | ------ | --------------- | ----- |
| `+0x00`     | u32    | money_rate      | |
| `+0x04`     | str16  | text            | |
| `text+0x00` | u32    | unknown_tail_00 | |

## Field Names

`money_rate` is the `MoneyRate` column of the `NpcGift_NpcData` sheet of the
version 1784 server datasheets, whose other columns are `NPC` and `ProposeTalk`.
It has the same value on all 24 NPCs of the official client 1784 file, the `35`
of Luwensley included. Earlier versions of this doc called it `unknown_param`,
then `unknown_02`.

## Notes

- `npcgift.dbss` and `npcgiftdata.dbss` share the same 24 NPC IDs and offset
  record order.
- The gift window Lua (`panel_dialog_npcgift_all_1`, `_2`) wires
  `btn_confession` to `HandleEventLUp_DialogNpcGift_All_Propose`, which calls
  `ToClient_proposeToNpc`; on `FromClient_SuccessProposeToNpc` it shows
  `LUA_SUCCESS_PROPOSETONPC`, and `panel_dialog_main_all_2` puts the reply in
  the dialog through `ToClient_getNpcProposeTalk`.
- Every reply answers a confession ("I am confused and shocked by your
  confession", Brego Williar).

## Open Questions

### What `unknown_tail_00` Holds

`0` on most clients, but on clients 1980 and 2142 it differs from record to record without
a pattern, so the build did not set it there. Its place after the text is that of the
`text_no` other text tables end with, which would be a row of the LOC type 54 texts here.
No client stores a value that shows it.

### What `money_rate` Scales

The name says a rate for money, and the gift window and dialog Lua read the reply text but
have no getter for it. Which amount it scales is open.
