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

| Layout | File                     | Known            | Unknown    |
| ------ | ------------------------ | ---------------- | ---------- |
| 3      | `npcgiftdata.dbss`       | 6,750 B (100.0%) | 0 B (0.0%) |
| 3      | `npcgiftdataoffset.dbss` | 292 B (100.0%)   | 0 B (0.0%) |
| 2      | `npcgiftdata.dbss`       | 6,702 B (100.0%) | 0 B (0.0%) |
| 2      | `npcgiftdataoffset.dbss` | 244 B (100.0%)   | 0 B (0.0%) |
| 1      | `npcgiftdata.dbss`       | 6,654 B (100.0%) | 0 B (0.0%) |
| 1      | `npcgiftdataoffset.dbss` | 244 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `2f15b9a09112`  |
| 3561   | Layout 3 | `2f15b9a09112`  |
| 3537   | Layout 2 | `2f15b9a09112`  |
| 3483   | Layout 2 | `2f15b9a09112`  |
| 3482   | Layout 2 | `2f15b9a09112`  |
| 3474   | Layout 2 | `2f15b9a09112`  |
| 3473   | Layout 2 | `2f15b9a09112`  |
| 3464   | Layout 2 | `2f15b9a09112`  |
| 3458   | Layout 2 | `2f15b9a09112`  |
| 3454   | Layout 2 | `2f15b9a09112`  |
| 3444   | Layout 2 | `2f15b9a09112`  |
| 3435   | Layout 2 | `2f15b9a09112`  |
| 3426   | Layout 2 | `2f15b9a09112`  |
| 3418   | Layout 2 | `2f15b9a09112`  |
| 3412   | Layout 2 | `2f15b9a09112`  |
| 3402   | Layout 2 | `2f15b9a09112`  |
| 3396   | Layout 2 | `2f15b9a09112`  |
| 3387   | Layout 2 | `2f15b9a09112`  |
| 3381   | Layout 2 | `2f15b9a09112`  |
| 3373   | Layout 2 | `2f15b9a09112`  |
| 3364   | Layout 2 | `2f15b9a09112`  |
| 3356   | Layout 2 | `2f15b9a09112`  |
| 3349   | Layout 2 | `2f15b9a09112`  |
| 3342   | Layout 2 | `2f15b9a09112`  |
| 3335   | Layout 2 | `2f15b9a09112`  |
| 3326   | Layout 2 | `2f15b9a09112`  |
| 3321   | Layout 2 | `2f15b9a09112`  |
| 3314   | Layout 2 | `2f15b9a09112`  |
| 3303   | Layout 2 | `2f15b9a09112`  |
| 3302   | Layout 2 | `2f15b9a09112`  |
| 3293   | Layout 2 | `2f15b9a09112`  |
| 3283   | Layout 2 | `2f15b9a09112`  |
| 3275   | Layout 2 | `2f15b9a09112`  |
| 3267   | Layout 2 | `2f15b9a09112`  |
| 3258   | Layout 2 | `2f15b9a09112`  |
| 3251   | Layout 2 | `2f15b9a09112`  |
| 3242   | Layout 2 | `2f15b9a09112`  |
| 3235   | Layout 2 | `2f15b9a09112`  |
| 3229   | Layout 2 | `2f15b9a09112`  |
| 3212   | Layout 2 | `2f15b9a09112`  |
| 3203   | Layout 2 | `2f15b9a09112`  |
| 3193   | Layout 2 | `2f15b9a09112`  |
| 3186   | Layout 2 | `2f15b9a09112`  |
| 3177   | Layout 2 | `2f15b9a09112`  |
| 3169   | Layout 2 | `2f15b9a09112`  |
| 3158   | Layout 2 | `2f15b9a09112`  |
| 3151   | Layout 2 | `2f15b9a09112`  |
| 3144   | Layout 2 | `2f15b9a09112`  |
| 3133   | Layout 2 | `2f15b9a09112`  |
| 3125   | Layout 2 | `2f15b9a09112`  |
| 3118   | Layout 2 | `2f15b9a09112`  |
| 3111   | Layout 2 | `2f15b9a09112`  |
| 3103   | Layout 2 | `2f15b9a09112`  |
| 3095   | Layout 2 | `2f15b9a09112`  |
| 3086   | Layout 2 | `2f15b9a09112`  |
| 3072   | Layout 2 | `2f15b9a09112`  |
| 3062   | Layout 2 | `2f15b9a09112`  |
| 3052   | Layout 2 | `2f15b9a09112`  |
| 3045   | Layout 2 | `2f15b9a09112`  |
| 3037   | Layout 2 | `2f15b9a09112`  |
| 3030   | Layout 2 | `2f15b9a09112`  |
| 3021   | Layout 2 | `2f15b9a09112`  |
| 3012   | Layout 2 | `2f15b9a09112`  |
| 3002   | Layout 2 | `2f15b9a09112`  |
| 2995   | Layout 2 | `2f15b9a09112`  |
| 2987   | Layout 2 | `2f15b9a09112`  |
| 2978   | Layout 2 | `2f15b9a09112`  |
| 2970   | Layout 2 | `2f15b9a09112`  |
| 2959   | Layout 2 | `2f15b9a09112`  |
| 2951   | Layout 2 | `2f15b9a09112`  |
| 2942   | Layout 2 | `2f15b9a09112`  |
| 2935   | Layout 2 | `2f15b9a09112`  |
| 2932   | Layout 2 | `2f15b9a09112`  |
| 2923   | Layout 2 | `2f15b9a09112`  |
| 2919   | Layout 2 | `2f15b9a09112`  |
| 2907   | Layout 2 | `2f15b9a09112`  |
| 2900   | Layout 2 | `2f15b9a09112`  |
| 2891   | Layout 2 | `2f15b9a09112`  |
| 2882   | Layout 2 | `2f15b9a09112`  |
| 2872   | Layout 2 | `2f15b9a09112`  |
| 2863   | Layout 2 | `2f15b9a09112`  |
| 2855   | Layout 2 | `2f15b9a09112`  |
| 2849   | Layout 2 | `2f15b9a09112`  |
| 2844   | Layout 2 | `2f15b9a09112`  |
| 2834   | Layout 2 | `2f15b9a09112`  |
| 2825   | Layout 2 | `2f15b9a09112`  |
| 2819   | Layout 2 | `2f15b9a09112`  |
| 2811   | Layout 2 | `2f15b9a09112`  |
| 2803   | Layout 2 | `2f15b9a09112`  |
| 2794   | Layout 2 | `2f15b9a09112`  |
| 2783   | Layout 2 | `2f15b9a09112`  |
| 2774   | Layout 2 | `2f15b9a09112`  |
| 2765   | Layout 2 | `2f15b9a09112`  |
| 2756   | Layout 2 | `2f15b9a09112`  |
| 2750   | Layout 2 | `2f15b9a09112`  |
| 2743   | Layout 2 | `2f15b9a09112`  |
| 2736   | Layout 2 | `2f15b9a09112`  |
| 2726   | Layout 2 | `2f15b9a09112`  |
| 2717   | Layout 2 | `2f15b9a09112`  |
| 2709   | Layout 2 | `2f15b9a09112`  |
| 2703   | Layout 2 | `2f15b9a09112`  |
| 2695   | Layout 2 | `2f15b9a09112`  |
| 2684   | Layout 2 | `2f15b9a09112`  |
| 2672   | Layout 2 | `2f15b9a09112`  |
| 2665   | Layout 2 | `2f15b9a09112`  |
| 2657   | Layout 2 | `2f15b9a09112`  |
| 2649   | Layout 2 | `2f15b9a09112`  |
| 2644   | Layout 2 | `2f15b9a09112`  |
| 2637   | Layout 2 | `2f15b9a09112`  |
| 2629   | Layout 2 | `2f15b9a09112`  |
| 2619   | Layout 2 | `2f15b9a09112`  |
| 2612   | Layout 2 | `2f15b9a09112`  |
| 2606   | Layout 2 | `2f15b9a09112`  |
| 2602   | Layout 2 | `2f15b9a09112`  |
| 2601   | Layout 2 | `2f15b9a09112`  |
| 2592   | Layout 2 | `2f15b9a09112`  |
| 2583   | Layout 2 | `2f15b9a09112`  |
| 2575   | Layout 2 | `2f15b9a09112`  |
| 2567   | Layout 2 | `2f15b9a09112`  |
| 2560   | Layout 2 | `2f15b9a09112`  |
| 2553   | Layout 2 | `2f15b9a09112`  |
| 2545   | Layout 2 | `2f15b9a09112`  |
| 2538   | Layout 2 | `2f15b9a09112`  |
| 2529   | Layout 2 | `2f15b9a09112`  |
| 2519   | Layout 2 | `2f15b9a09112`  |
| 2513   | Layout 2 | `2f15b9a09112`  |
| 2510   | Layout 2 | `2f15b9a09112`  |
| 2507   | Layout 2 | `2f15b9a09112`  |
| 2503   | Layout 2 | `2f15b9a09112`  |
| 2498   | Layout 2 | `2f15b9a09112`  |
| 2492   | Layout 2 | `2f15b9a09112`  |
| 2487   | Layout 2 | `2f15b9a09112`  |
| 2480   | Layout 2 | `2f15b9a09112`  |
| 2474   | Layout 2 | `2f15b9a09112`  |
| 2468   | Layout 2 | `2f15b9a09112`  |
| 2460   | Layout 2 | `2f15b9a09112`  |
| 2453   | Layout 2 | `2f15b9a09112`  |
| 2444   | Layout 2 | `2f15b9a09112`  |
| 2438   | Layout 2 | `2f15b9a09112`  |
| 2434   | Layout 2 | `2f15b9a09112`  |
| 2429   | Layout 2 | `2f15b9a09112`  |
| 2421   | Layout 2 | `2f15b9a09112`  |
| 2414   | Layout 2 | `2f15b9a09112`  |
| 2407   | Layout 2 | `2f15b9a09112`  |
| 2401   | Layout 2 | `2f15b9a09112`  |
| 2397   | Layout 2 | `2f15b9a09112`  |
| 2393   | Layout 2 | `2f15b9a09112`  |
| 2384   | Layout 2 | `2f15b9a09112`  |
| 2378   | Layout 2 | `2f15b9a09112`  |
| 2372   | Layout 2 | `2f15b9a09112`  |
| 2358   | Layout 2 | `2f15b9a09112`  |
| 2352   | Layout 2 | `2f15b9a09112`  |
| 2347   | Layout 2 | `2f15b9a09112`  |
| 2343   | Layout 2 | `2f15b9a09112`  |
| 2335   | Layout 2 | `2f15b9a09112`  |
| 2327   | Layout 2 | `2f15b9a09112`  |
| 2324   | Layout 2 | `2f15b9a09112`  |
| 2319   | Layout 2 | `2f15b9a09112`  |
| 2313   | Layout 2 | `2f15b9a09112`  |
| 2308   | Layout 2 | `2f15b9a09112`  |
| 2302   | Layout 2 | `2f15b9a09112`  |
| 2295   | Layout 2 | `2f15b9a09112`  |
| 2290   | Layout 2 | `2f15b9a09112`  |
| 2284   | Layout 2 | `2f15b9a09112`  |
| 2276   | Layout 2 | `2f15b9a09112`  |
| 2269   | Layout 2 | `2f15b9a09112`  |
| 2259   | Layout 2 | `2f15b9a09112`  |
| 2250   | Layout 2 | `2f15b9a09112`  |
| 2243   | Layout 2 | `2f15b9a09112`  |
| 2235   | Layout 2 | `2f15b9a09112`  |
| 2229   | Layout 2 | `2f15b9a09112`  |
| 2224   | Layout 2 | `2f15b9a09112`  |
| 2218   | Layout 2 | `2f15b9a09112`  |
| 2215   | Layout 2 | `2f15b9a09112`  |
| 2207   | Layout 2 | `2f15b9a09112`  |
| 2203   | Layout 2 | `2f15b9a09112`  |
| 2196   | Layout 2 | `2f15b9a09112`  |
| 2192   | Layout 2 | `2f15b9a09112`  |
| 2189   | Layout 2 | `2f15b9a09112`  |
| 2183   | Layout 2 | `2f15b9a09112`  |
| 2179   | Layout 2 | `2f15b9a09112`  |
| 2171   | Layout 2 | `2f15b9a09112`  |
| 2163   | Layout 2 | `2f15b9a09112`  |
| 2156   | Layout 2 | `2f15b9a09112`  |
| 2151   | Layout 2 | `2f15b9a09112`  |
| 2147   | Layout 2 | `2f15b9a09112`  |
| 2142   | Layout 2 | `2f15b9a09112`  |
| 2138   | Layout 2 | `2f15b9a09112`  |
| 2134   | Layout 2 | `2f15b9a09112`  |
| 2130   | Layout 2 | `2f15b9a09112`  |
| 2122   | Layout 2 | `2f15b9a09112`  |
| 2107   | Layout 2 | `2f15b9a09112`  |
| 2098   | Layout 2 | `2f15b9a09112`  |
| 2089   | Layout 2 | `2f15b9a09112`  |
| 2081   | Layout 2 | `2f15b9a09112`  |
| 2073   | Layout 2 | `2f15b9a09112`  |
| 2067   | Layout 2 | `2f15b9a09112`  |
| 2063   | Layout 2 | `2f15b9a09112`  |
| 2059   | Layout 2 | `2f15b9a09112`  |
| 2052   | Layout 2 | `2f15b9a09112`  |
| 2044   | Layout 2 | `2f15b9a09112`  |
| 2039   | Layout 2 | `2f15b9a09112`  |
| 2032   | Layout 2 | `2f15b9a09112`  |
| 2025   | Layout 2 | `2f15b9a09112`  |
| 2011   | Layout 2 | `2f15b9a09112`  |
| 2005   | Layout 2 | `2f15b9a09112`  |
| 2000   | Layout 2 | `2f15b9a09112`  |
| 1996   | Layout 2 | `2f15b9a09112`  |
| 1991   | Layout 2 | `2f15b9a09112`  |
| 1985   | Layout 2 | `2f15b9a09112`  |
| 1980   | Layout 2 | `2f15b9a09112`  |
| 1969   | Layout 2 | `2f15b9a09112`  |
| 1964   | Layout 2 | `2f15b9a09112`  |
| 1958   | Layout 2 | `2f15b9a09112`  |
| 1950   | Layout 2 | `2f15b9a09112`  |
| 1945   | Layout 2 | `2f15b9a09112`  |
| 1937   | Layout 2 | `2f15b9a09112`  |
| 1933   | Layout 2 | `2f15b9a09112`  |
| 1927   | Layout 2 | `2f15b9a09112`  |
| 1921   | Layout 2 | `2f15b9a09112`  |
| 1914   | Layout 2 | `2f15b9a09112`  |
| 1908   | Layout 2 | `2f15b9a09112`  |
| 1897   | Layout 2 | `2f15b9a09112`  |
| 1892   | Layout 2 | `2f15b9a09112`  |
| 1886   | Layout 2 | `2f15b9a09112`  |
| 1881   | Layout 2 | `2f15b9a09112`  |
| 1871   | Layout 2 | `2f15b9a09112`  |
| 1866   | Layout 2 | `2f15b9a09112`  |
| 1862   | Layout 2 | `2f15b9a09112`  |
| 1854   | Layout 2 | `2f15b9a09112`  |
| 1846   | Layout 2 | `2f15b9a09112`  |
| 1838   | Layout 2 | `2f15b9a09112`  |
| 1832   | Layout 2 | `2f15b9a09112`  |
| 1826   | Layout 2 | `2f15b9a09112`  |
| 1822   | Layout 2 | `2f15b9a09112`  |
| 1818   | Layout 2 | `2f15b9a09112`  |
| 1804   | Layout 2 | `2f15b9a09112`  |
| 1794   | Layout 2 | `2f15b9a09112`  |
| 1790   | Layout 2 | `2f15b9a09112`  |
| 1784   | Layout 2 | `2f15b9a09112`  |
| 1774   | Layout 2 | `2f15b9a09112`  |
| 1771   | Layout 2 | `2f15b9a09112`  |
| 1762   | Layout 2 | `2f15b9a09112`  |
| 1759   | Layout 2 | `2f15b9a09112`  |
| 1754   | Layout 2 | `2f15b9a09112`  |
| 1749   | Layout 2 | `2f15b9a09112`  |
| 1743   | Layout 2 | `2f15b9a09112`  |
| 1737   | Layout 2 | `2f15b9a09112`  |
| 1731   | Layout 2 | `2f15b9a09112`  |
| 1725   | Layout 2 | `2f15b9a09112`  |
| 1717   | Layout 2 | `2f15b9a09112`  |
| 1710   | Layout 2 | `2f15b9a09112`  |
| 1704   | Layout 2 | `2f15b9a09112`  |
| 1698   | Layout 2 | `2f15b9a09112`  |
| 1690   | Layout 2 | `2f15b9a09112`  |
| 1685   | Layout 2 | `2f15b9a09112`  |
| 1680   | Layout 2 | `2f15b9a09112`  |
| 1674   | Layout 2 | `2f15b9a09112`  |
| 1668   | Layout 2 | `2f15b9a09112`  |
| 1659   | Layout 2 | `2f15b9a09112`  |
| 1649   | Layout 2 | `2f15b9a09112`  |
| 1642   | Layout 2 | `2f15b9a09112`  |
| 1636   | Layout 2 | `2f15b9a09112`  |
| 1628   | Layout 2 | `2f15b9a09112`  |
| 1622   | Layout 2 | `2f15b9a09112`  |
| 1614   | Layout 2 | `2f15b9a09112`  |
| 1608   | Layout 2 | `2f15b9a09112`  |
| 1602   | Layout 2 | `2f15b9a09112`  |
| 1598   | Layout 2 | `2f15b9a09112`  |
| 1594   | Layout 2 | `2f15b9a09112`  |
| 1590   | Layout 2 | `2f15b9a09112`  |
| 1587   | Layout 2 | `2f15b9a09112`  |
| 1584   | Layout 2 | `2f15b9a09112`  |
| 1579   | Layout 2 | `2f15b9a09112`  |
| 1572   | Layout 2 | `2f15b9a09112`  |
| 1565   | Layout 2 | `2f15b9a09112`  |
| 1559   | Layout 2 | `2f15b9a09112`  |
| 1554   | Layout 2 | `2f15b9a09112`  |
| 1547   | Layout 2 | `2f15b9a09112`  |
| 1537   | Layout 2 | `2f15b9a09112`  |
| 1529   | Layout 2 | `2f15b9a09112`  |
| 1524   | Layout 2 | `2f15b9a09112`  |
| 1519   | Layout 2 | `2f15b9a09112`  |
| 1509   | Layout 2 | `2f15b9a09112`  |
| 1506   | Layout 2 | `2f15b9a09112`  |
| 1504   | Layout 2 | `2f15b9a09112`  |
| 1500   | Layout 2 | `2f15b9a09112`  |
| 1493   | Layout 2 | `2f15b9a09112`  |
| 1489   | Layout 2 | `2f15b9a09112`  |
| 1485   | Layout 2 | `2f15b9a09112`  |
| 1481   | Layout 2 | `2f15b9a09112`  |
| 1474   | Layout 2 | `2f15b9a09112`  |
| 1466   | Layout 2 | `2f15b9a09112`  |
| 1462   | Layout 2 | `2f15b9a09112`  |
| 1459   | Layout 2 | `2f15b9a09112`  |
| 1453   | Layout 2 | `2f15b9a09112`  |
| 1450   | Layout 2 | `2f15b9a09112`  |
| 1445   | Layout 2 | `2f15b9a09112`  |
| 1439   | Layout 2 | `2f15b9a09112`  |
| 1433   | Layout 2 | `2f15b9a09112`  |
| 1430   | Layout 2 | `2f15b9a09112`  |
| 1426   | Layout 2 | `2f15b9a09112`  |
| 1421   | Layout 2 | `2f15b9a09112`  |
| 1417   | Layout 2 | `2f15b9a09112`  |
| 1416   | Layout 2 | `2f15b9a09112`  |
| 1409   | Layout 2 | `2f15b9a09112`  |
| 1405   | Layout 2 | `2f15b9a09112`  |
| 1401   | Layout 2 | `2f15b9a09112`  |
| 1396   | Layout 2 | `2f15b9a09112`  |
| 1391   | Layout 2 | `2f15b9a09112`  |
| 1390   | Layout 2 | `2f15b9a09112`  |
| 1386   | Layout 2 | `2f15b9a09112`  |
| 1381   | Layout 2 | `2f15b9a09112`  |
| 1379   | Layout 2 | `2f15b9a09112`  |
| 1372   | Layout 2 | `2f15b9a09112`  |
| 1366   | Layout 2 | `2f15b9a09112`  |
| 1364   | Layout 2 | `2f15b9a09112`  |
| 1363   | Layout 2 | `2f15b9a09112`  |
| 1360   | Layout 2 | `2f15b9a09112`  |
| 1358   | Layout 2 | `2f15b9a09112`  |
| 1355   | Layout 2 | `2f15b9a09112`  |
| 1351   | Layout 2 | `2f15b9a09112`  |
| 1348   | Layout 2 | `2f15b9a09112`  |
| 1346   | Layout 2 | `2f15b9a09112`  |
| 1341   | Layout 1 | `2f15b9a09112`  |
| 1340   | Layout 1 | `2f15b9a09112`  |
| 1338   | Layout 1 | `2f15b9a09112`  |
| 1335   | Layout 1 | `2f15b9a09112`  |
| 1333   | Layout 1 | `2f15b9a09112`  |
| 1329   | Layout 1 | `2f15b9a09112`  |
| 1327   | Layout 1 | `2f15b9a09112`  |
| 1324   | Layout 1 | `2f15b9a09112`  |
| 1321   | Layout 1 | `2f15b9a09112`  |
| 1319   | Layout 1 | `2f15b9a09112`  |
| 1318   | Layout 1 | `2f15b9a09112`  |
| 1316   | Layout 1 | `2f15b9a09112`  |
| 1313   | Layout 1 | `2f15b9a09112`  |
| 1311   | Layout 1 | `2f15b9a09112`  |
| 1309   | Layout 1 | `2f15b9a09112`  |
| 1304   | Layout 1 | `2f15b9a09112`  |
| 1292   | Layout 1 | `2f15b9a09112`  |
| 1286   | Layout 1 | `2f15b9a09112`  |
| 1280   | No file  | `2f15b9a09112`  |
| 1276   | No file  | `2f15b9a09112`  |
| 1267   | No file  | `2f15b9a09112`  |
| 1261   | No file  | `2f15b9a09112`  |
| 1256   | No file  | `2f15b9a09112`  |
| 1250   | No file  | `2f15b9a09112`  |
| 1246   | No file  | `2f15b9a09112`  |
| 1239   | No file  | `2f15b9a09112`  |
| 1230   | No file  | `2f15b9a09112`  |
| 1226   | No file  | `2f15b9a09112`  |
| 1220   | No file  | `2f15b9a09112`  |
| 1217   | No file  | `2f15b9a09112`  |
| 1211   | No file  | `2f15b9a09112`  |
| 1210   | No file  | `2f15b9a09112`  |
| 1208   | No file  | `2f15b9a09112`  |
| 1203   | No file  | `2f15b9a09112`  |
| 1197   | No file  | `2f15b9a09112`  |
| 1194   | No file  | `2f15b9a09112`  |
| 1192   | No file  | `2f15b9a09112`  |
| 1187   | No file  | `2f15b9a09112`  |
| 1183   | No file  | `2f15b9a09112`  |
| 1177   | No file  | `2f15b9a09112`  |
| 1173   | No file  | `2f15b9a09112`  |
| 1167   | No file  | `2f15b9a09112`  |
| 1164   | No file  | `2f15b9a09112`  |
| 1156   | No file  | `2f15b9a09112`  |
| 1149   | No file  | `2f15b9a09112`  |
| 1144   | No file  | `2f15b9a09112`  |
| 1137   | No file  | `2f15b9a09112`  |
| 1132   | No file  | `2f15b9a09112`  |
| 1127   | No file  | `2f15b9a09112`  |
| 1122   | No file  | `2f15b9a09112`  |
| 1118   | No file  | `2f15b9a09112`  |
| 1114   | No file  | `2f15b9a09112`  |
| 1109   | No file  | `2f15b9a09112`  |
| 1102   | No file  | `2f15b9a09112`  |
| 1096   | No file  | `2f15b9a09112`  |
| 1088   | No file  | `2f15b9a09112`  |
| 1081   | No file  | `2f15b9a09112`  |
| 1076   | No file  | `2f15b9a09112`  |
| 1069   | No file  | `2f15b9a09112`  |
| 1064   | No file  | `2f15b9a09112`  |
| 1058   | No file  | `2f15b9a09112`  |
| 1051   | No file  | `2f15b9a09112`  |
| 1044   | No file  | `2f15b9a09112`  |
| 1036   | No file  | `2f15b9a09112`  |
| 1026   | No file  | `2f15b9a09112`  |
| 1016   | No file  | `2f15b9a09112`  |
| 1009   | No file  | `2f15b9a09112`  |
| 1005   | No file  | `2f15b9a09112`  |
| 1000   | No file  | `2f15b9a09112`  |
| 998    | No file  | `2f15b9a09112`  |
| 990    | No file  | `2f15b9a09112`  |
| 979    | No file  | `2f15b9a09112`  |
| 972    | No file  | `2f15b9a09112`  |
| 963    | No file  | `2f15b9a09112`  |
| 955    | No file  | `2f15b9a09112`  |
| 946    | No file  | `2f15b9a09112`  |
| 938    | No file  | `2f15b9a09112`  |
| 927    | No file  | `2f15b9a09112`  |
| 911    | No file  | `2f15b9a09112`  |
| 904    | No file  | `2f15b9a09112`  |
| 899    | No file  | `2f15b9a09112`  |
| 894    | No file  | `2f15b9a09112`  |
| 885    | No file  | `2f15b9a09112`  |
| 879    | No file  | `2f15b9a09112`  |
| 872    | No file  | `2f15b9a09112`  |
| 864    | No file  | `2f15b9a09112`  |
| 855    | No file  | `2f15b9a09112`  |
| 853    | No file  | `2f15b9a09112`  |
| 845    | No file  | `2f15b9a09112`  |
| 837    | No file  | `2f15b9a09112`  |
| 829    | No file  | `2f15b9a09112`  |
| 822    | No file  | `2f15b9a09112`  |
| 814    | No file  | `2f15b9a09112`  |
| 805    | No file  | `2f15b9a09112`  |
| 794    | No file  | `2f15b9a09112`  |
| 787    | No file  | `2f15b9a09112`  |
| 780    | No file  | `2f15b9a09112`  |
| 771    | No file  | `2f15b9a09112`  |
| 760    | No file  | `2f15b9a09112`  |
| 748    | No file  | `2f15b9a09112`  |
| 741    | No file  | `2f15b9a09112`  |
| 736    | No file  | `2f15b9a09112`  |
| 731    | No file  | `2f15b9a09112`  |
| 723    | No file  | `2f15b9a09112`  |
| 711    | No file  | `2f15b9a09112`  |
| 707    | No file  | `2f15b9a09112`  |
| 697    | No file  | `2f15b9a09112`  |
| 689    | No file  | `2f15b9a09112`  |
| 683    | No file  | `2f15b9a09112`  |
| 678    | No file  | `2f15b9a09112`  |
| 670    | No file  | `2f15b9a09112`  |
| 661    | No file  | `2f15b9a09112`  |
| 656    | No file  | `2f15b9a09112`  |
| 652    | No file  | `2f15b9a09112`  |
| 643    | No file  | `2f15b9a09112`  |
| 637    | No file  | `2f15b9a09112`  |
| 630    | No file  | `2f15b9a09112`  |
| 627    | No file  | `2f15b9a09112`  |
| 621    | No file  | `2f15b9a09112`  |
| 617    | No file  | `2f15b9a09112`  |
| 615    | No file  | `2f15b9a09112`  |
| 606    | No file  | `2f15b9a09112`  |
| 599    | No file  | `2f15b9a09112`  |
| 592    | No file  | `2f15b9a09112`  |
| 586    | No file  | `2f15b9a09112`  |
| 577    | No file  | `2f15b9a09112`  |
| 569    | No file  | `2f15b9a09112`  |
| 561    | No file  | `2f15b9a09112`  |
| 554    | No file  | `2f15b9a09112`  |
| 542    | No file  | `2f15b9a09112`  |
| 532    | No file  | `2f15b9a09112`  |
| 531    | No file  | `2f15b9a09112`  |
| 526    | No file  | `2f15b9a09112`  |
| 521    | No file  | `2f15b9a09112`  |
| 517    | No file  | `2f15b9a09112`  |
| 510    | No file  | `2f15b9a09112`  |
| 508    | No file  | `2f15b9a09112`  |
| 504    | No file  | `2f15b9a09112`  |
| 497    | No file  | `2f15b9a09112`  |
| 491    | No file  | `2f15b9a09112`  |
| 485    | No file  | `2f15b9a09112`  |
| 478    | No file  | `2f15b9a09112`  |
| 472    | No file  | `2f15b9a09112`  |
| 466    | No file  | `2f15b9a09112`  |
| 457    | No file  | `2f15b9a09112`  |
| 452    | No file  | `2f15b9a09112`  |
| 449    | No file  | `2f15b9a09112`  |
| 435    | No file  | `2f15b9a09112`  |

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

| Offset      | Type  | Field      | Notes                                                        |
| ----------- | ----- | ---------- | ------------------------------------------------------------ |
| `+0x00`     | u32   | npc_id     | NPC key                                                      |
| `+0x04`     | u32   | money_rate | `MoneyRate` of the `NpcGift_NpcData` sheet, Amity per Silver of an item's market price in millionths: `70` on 23 records, `35` on NPC 43408 (Luwensley) |
| `+0x08`     | str16 | text       | Korean confession reply; the count is the number of visible UTF-16 code units |
| `text+0x00` | u32   | text_no    | Row of the text in the language file, text type 54. `0` on every record of clients 1396, 1784, 2959, 3537 and 3561, leftover bytes on some others such as 1980 and 2142 |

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

| Offset      | Type  | Field      | Notes |
| ----------- | ----- | ---------- | ----- |
| `+0x00`     | u16   | npc_id     |       |
| `+0x02`     | u32   | money_rate |       |
| `+0x06`     | str16 | text       |       |
| `text+0x00` | u32   | text_no    |       |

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

| Offset      | Type  | Field      | Notes |
| ----------- | ----- | ---------- | ----- |
| `+0x00`     | u32   | money_rate |       |
| `+0x04`     | str16 | text       |       |
| `text+0x00` | u32   | text_no    |       |

## Field Names

`money_rate` is the `MoneyRate` column of the `NpcGift_NpcData` sheet of the
version 1784 server datasheets, whose other columns are `NPC` and `ProposeTalk`.
It has the same value on all 24 NPCs of the official client 1784 file, the `35`
of Luwensley included. Earlier versions of this doc called it `unknown_param`,
then `unknown_02`.

The client reads `text_no` after the text and takes the reply from that row when
it runs with split language files (game code of client 1784).

## Money Rate

The server works out the Amity of a gift, the client only checks that the rate is
1 to 1000. In the decompiled version 1784 server code an item gives its market
price times `money_rate` / 1,000,000, cut to a whole number and at least 1. An
item above the sheet's `LimitGiftPrice` (50,000,000) gives nothing this way, so
`70` gives at most 3,500 per item. For an item in the NPC's `npcgift.dbss` list
the server takes the higher of this and a roll between the lowest and highest
Amity there.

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
