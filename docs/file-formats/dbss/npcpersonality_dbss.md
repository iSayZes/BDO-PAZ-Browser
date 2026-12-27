# `npcpersonality.dbss` Format

## Purpose

Defines NPC personality entries used to parameterise AI behaviour. Each record maps a personality ID to three knowledge group references (each with a need count beside it) and four floating-point amity threshold parameters. Used to drive the in-game amity mini-game.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes  | Records             | Row bytes |
| ------ | -------------- | --------------------------- | ------ | ------------------- | --------- |
| 3      | 3561 and later | `npcpersonality.dbss`       | 44,920 | 1,182 Record        | 38        |
| 3      | 3561 and later | `npcpersonalityoffset.dbss` | 14,188 | 1,182 Offset Record | 12        |
| 2      | 1346 to 3537   | `npcpersonality.dbss`       | 40,192 | 1,182 Record        | 34        |
| 2      | 1346 to 3537   | `npcpersonalityoffset.dbss` | 11,824 | 1,182 Offset Record | 10        |
| 1      | 1286 to 1341   | `npcpersonality.dbss`       | 34,180 | 1,068 Record        | 32        |
| 1      | 1286 to 1341   | `npcpersonalityoffset.dbss` | 10,684 | 1,068 Offset Record | 10        |

| Layout | File                        | Known             | Unknown    |
| ------ | --------------------------- | ----------------- | ---------- |
| 3      | `npcpersonality.dbss`       | 44,920 B (100.0%) | 0 B (0.0%) |
| 3      | `npcpersonalityoffset.dbss` | 14,188 B (100.0%) | 0 B (0.0%) |
| 2      | `npcpersonality.dbss`       | 40,192 B (100.0%) | 0 B (0.0%) |
| 2      | `npcpersonalityoffset.dbss` | 11,824 B (100.0%) | 0 B (0.0%) |
| 1      | `npcpersonality.dbss`       | 34,180 B (100.0%) | 0 B (0.0%) |
| 1      | `npcpersonalityoffset.dbss` | 10,684 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `fe3d2f5391b7`  |
| 3537   | Layout 2 | `fe3d2f5391b7`  |
| 3483   | Layout 2 | `fe3d2f5391b7`  |
| 3482   | Layout 2 | `fe3d2f5391b7`  |
| 3474   | Layout 2 | `fe3d2f5391b7`  |
| 3473   | Layout 2 | `fe3d2f5391b7`  |
| 3464   | Layout 2 | `fe3d2f5391b7`  |
| 3458   | Layout 2 | `fe3d2f5391b7`  |
| 3454   | Layout 2 | `fe3d2f5391b7`  |
| 3444   | Layout 2 | `fe3d2f5391b7`  |
| 3435   | Layout 2 | `fe3d2f5391b7`  |
| 3426   | Layout 2 | `fe3d2f5391b7`  |
| 3418   | Layout 2 | `fe3d2f5391b7`  |
| 3412   | Layout 2 | `fe3d2f5391b7`  |
| 3402   | Layout 2 | `fe3d2f5391b7`  |
| 3396   | Layout 2 | `fe3d2f5391b7`  |
| 3387   | Layout 2 | `fe3d2f5391b7`  |
| 3381   | Layout 2 | `fe3d2f5391b7`  |
| 3373   | Layout 2 | `fe3d2f5391b7`  |
| 3364   | Layout 2 | `fe3d2f5391b7`  |
| 3356   | Layout 2 | `fe3d2f5391b7`  |
| 3349   | Layout 2 | `fe3d2f5391b7`  |
| 3342   | Layout 2 | `fe3d2f5391b7`  |
| 3335   | Layout 2 | `fe3d2f5391b7`  |
| 3326   | Layout 2 | `fe3d2f5391b7`  |
| 3321   | Layout 2 | `fe3d2f5391b7`  |
| 3314   | Layout 2 | `fe3d2f5391b7`  |
| 3303   | Layout 2 | `fe3d2f5391b7`  |
| 3302   | Layout 2 | `fe3d2f5391b7`  |
| 3293   | Layout 2 | `fe3d2f5391b7`  |
| 3283   | Layout 2 | `fe3d2f5391b7`  |
| 3275   | Layout 2 | `fe3d2f5391b7`  |
| 3267   | Layout 2 | `fe3d2f5391b7`  |
| 3258   | Layout 2 | `fe3d2f5391b7`  |
| 3251   | Layout 2 | `fe3d2f5391b7`  |
| 3242   | Layout 2 | `fe3d2f5391b7`  |
| 3235   | Layout 2 | `fe3d2f5391b7`  |
| 3229   | Layout 2 | `fe3d2f5391b7`  |
| 3212   | Layout 2 | `fe3d2f5391b7`  |
| 3203   | Layout 2 | `fe3d2f5391b7`  |
| 3193   | Layout 2 | `fe3d2f5391b7`  |
| 3186   | Layout 2 | `fe3d2f5391b7`  |
| 3177   | Layout 2 | `fe3d2f5391b7`  |
| 3169   | Layout 2 | `fe3d2f5391b7`  |
| 3158   | Layout 2 | `fe3d2f5391b7`  |
| 3151   | Layout 2 | `fe3d2f5391b7`  |
| 3144   | Layout 2 | `fe3d2f5391b7`  |
| 3133   | Layout 2 | `fe3d2f5391b7`  |
| 3125   | Layout 2 | `fe3d2f5391b7`  |
| 3118   | Layout 2 | `fe3d2f5391b7`  |
| 3111   | Layout 2 | `fe3d2f5391b7`  |
| 3103   | Layout 2 | `fe3d2f5391b7`  |
| 3095   | Layout 2 | `fe3d2f5391b7`  |
| 3086   | Layout 2 | `fe3d2f5391b7`  |
| 3072   | Layout 2 | `fe3d2f5391b7`  |
| 3062   | Layout 2 | `fe3d2f5391b7`  |
| 3052   | Layout 2 | `fe3d2f5391b7`  |
| 3045   | Layout 2 | `fe3d2f5391b7`  |
| 3037   | Layout 2 | `fe3d2f5391b7`  |
| 3030   | Layout 2 | `fe3d2f5391b7`  |
| 3021   | Layout 2 | `fe3d2f5391b7`  |
| 3012   | Layout 2 | `fe3d2f5391b7`  |
| 3002   | Layout 2 | `fe3d2f5391b7`  |
| 2995   | Layout 2 | `fe3d2f5391b7`  |
| 2987   | Layout 2 | `fe3d2f5391b7`  |
| 2978   | Layout 2 | `fe3d2f5391b7`  |
| 2970   | Layout 2 | `fe3d2f5391b7`  |
| 2959   | Layout 2 | `fe3d2f5391b7`  |
| 2951   | Layout 2 | `fe3d2f5391b7`  |
| 2942   | Layout 2 | `fe3d2f5391b7`  |
| 2935   | Layout 2 | `fe3d2f5391b7`  |
| 2932   | Layout 2 | `fe3d2f5391b7`  |
| 2923   | Layout 2 | `fe3d2f5391b7`  |
| 2919   | Layout 2 | `fe3d2f5391b7`  |
| 2907   | Layout 2 | `fe3d2f5391b7`  |
| 2900   | Layout 2 | `fe3d2f5391b7`  |
| 2891   | Layout 2 | `fe3d2f5391b7`  |
| 2882   | Layout 2 | `fe3d2f5391b7`  |
| 2872   | Layout 2 | `fe3d2f5391b7`  |
| 2863   | Layout 2 | `fe3d2f5391b7`  |
| 2855   | Layout 2 | `fe3d2f5391b7`  |
| 2849   | Layout 2 | `fe3d2f5391b7`  |
| 2844   | Layout 2 | `fe3d2f5391b7`  |
| 2834   | Layout 2 | `fe3d2f5391b7`  |
| 2825   | Layout 2 | `fe3d2f5391b7`  |
| 2819   | Layout 2 | `fe3d2f5391b7`  |
| 2811   | Layout 2 | `fe3d2f5391b7`  |
| 2803   | Layout 2 | `fe3d2f5391b7`  |
| 2794   | Layout 2 | `fe3d2f5391b7`  |
| 2783   | Layout 2 | `fe3d2f5391b7`  |
| 2774   | Layout 2 | `fe3d2f5391b7`  |
| 2765   | Layout 2 | `fe3d2f5391b7`  |
| 2756   | Layout 2 | `fe3d2f5391b7`  |
| 2750   | Layout 2 | `fe3d2f5391b7`  |
| 2743   | Layout 2 | `fe3d2f5391b7`  |
| 2736   | Layout 2 | `fe3d2f5391b7`  |
| 2726   | Layout 2 | `fe3d2f5391b7`  |
| 2717   | Layout 2 | `fe3d2f5391b7`  |
| 2709   | Layout 2 | `fe3d2f5391b7`  |
| 2703   | Layout 2 | `fe3d2f5391b7`  |
| 2695   | Layout 2 | `fe3d2f5391b7`  |
| 2684   | Layout 2 | `fe3d2f5391b7`  |
| 2672   | Layout 2 | `fe3d2f5391b7`  |
| 2665   | Layout 2 | `fe3d2f5391b7`  |
| 2657   | Layout 2 | `fe3d2f5391b7`  |
| 2649   | Layout 2 | `fe3d2f5391b7`  |
| 2644   | Layout 2 | `fe3d2f5391b7`  |
| 2637   | Layout 2 | `fe3d2f5391b7`  |
| 2629   | Layout 2 | `fe3d2f5391b7`  |
| 2619   | Layout 2 | `fe3d2f5391b7`  |
| 2612   | Layout 2 | `fe3d2f5391b7`  |
| 2606   | Layout 2 | `fe3d2f5391b7`  |
| 2602   | Layout 2 | `fe3d2f5391b7`  |
| 2601   | Layout 2 | `fe3d2f5391b7`  |
| 2592   | Layout 2 | `fe3d2f5391b7`  |
| 2583   | Layout 2 | `fe3d2f5391b7`  |
| 2575   | Layout 2 | `fe3d2f5391b7`  |
| 2567   | Layout 2 | `fe3d2f5391b7`  |
| 2560   | Layout 2 | `fe3d2f5391b7`  |
| 2553   | Layout 2 | `fe3d2f5391b7`  |
| 2545   | Layout 2 | `fe3d2f5391b7`  |
| 2538   | Layout 2 | `fe3d2f5391b7`  |
| 2529   | Layout 2 | `fe3d2f5391b7`  |
| 2519   | Layout 2 | `fe3d2f5391b7`  |
| 2513   | Layout 2 | `fe3d2f5391b7`  |
| 2510   | Layout 2 | `fe3d2f5391b7`  |
| 2507   | Layout 2 | `fe3d2f5391b7`  |
| 2503   | Layout 2 | `fe3d2f5391b7`  |
| 2498   | Layout 2 | `fe3d2f5391b7`  |
| 2492   | Layout 2 | `fe3d2f5391b7`  |
| 2487   | Layout 2 | `fe3d2f5391b7`  |
| 2480   | Layout 2 | `fe3d2f5391b7`  |
| 2474   | Layout 2 | `fe3d2f5391b7`  |
| 2468   | Layout 2 | `fe3d2f5391b7`  |
| 2460   | Layout 2 | `fe3d2f5391b7`  |
| 2453   | Layout 2 | `fe3d2f5391b7`  |
| 2444   | Layout 2 | `fe3d2f5391b7`  |
| 2438   | Layout 2 | `fe3d2f5391b7`  |
| 2434   | Layout 2 | `fe3d2f5391b7`  |
| 2429   | Layout 2 | `fe3d2f5391b7`  |
| 2421   | Layout 2 | `fe3d2f5391b7`  |
| 2414   | Layout 2 | `fe3d2f5391b7`  |
| 2407   | Layout 2 | `fe3d2f5391b7`  |
| 2401   | Layout 2 | `fe3d2f5391b7`  |
| 2397   | Layout 2 | `fe3d2f5391b7`  |
| 2393   | Layout 2 | `fe3d2f5391b7`  |
| 2384   | Layout 2 | `fe3d2f5391b7`  |
| 2378   | Layout 2 | `fe3d2f5391b7`  |
| 2372   | Layout 2 | `fe3d2f5391b7`  |
| 2358   | Layout 2 | `fe3d2f5391b7`  |
| 2352   | Layout 2 | `fe3d2f5391b7`  |
| 2347   | Layout 2 | `fe3d2f5391b7`  |
| 2343   | Layout 2 | `fe3d2f5391b7`  |
| 2335   | Layout 2 | `fe3d2f5391b7`  |
| 2327   | Layout 2 | `fe3d2f5391b7`  |
| 2324   | Layout 2 | `fe3d2f5391b7`  |
| 2319   | Layout 2 | `fe3d2f5391b7`  |
| 2313   | Layout 2 | `fe3d2f5391b7`  |
| 2308   | Layout 2 | `fe3d2f5391b7`  |
| 2302   | Layout 2 | `fe3d2f5391b7`  |
| 2295   | Layout 2 | `fe3d2f5391b7`  |
| 2290   | Layout 2 | `fe3d2f5391b7`  |
| 2284   | Layout 2 | `fe3d2f5391b7`  |
| 2276   | Layout 2 | `fe3d2f5391b7`  |
| 2269   | Layout 2 | `fe3d2f5391b7`  |
| 2259   | Layout 2 | `fe3d2f5391b7`  |
| 2250   | Layout 2 | `fe3d2f5391b7`  |
| 2243   | Layout 2 | `fe3d2f5391b7`  |
| 2235   | Layout 2 | `fe3d2f5391b7`  |
| 2229   | Layout 2 | `fe3d2f5391b7`  |
| 2224   | Layout 2 | `fe3d2f5391b7`  |
| 2218   | Layout 2 | `fe3d2f5391b7`  |
| 2215   | Layout 2 | `fe3d2f5391b7`  |
| 2207   | Layout 2 | `fe3d2f5391b7`  |
| 2203   | Layout 2 | `fe3d2f5391b7`  |
| 2196   | Layout 2 | `fe3d2f5391b7`  |
| 2192   | Layout 2 | `fe3d2f5391b7`  |
| 2189   | Layout 2 | `fe3d2f5391b7`  |
| 2183   | Layout 2 | `fe3d2f5391b7`  |
| 2179   | Layout 2 | `fe3d2f5391b7`  |
| 2171   | Layout 2 | `fe3d2f5391b7`  |
| 2163   | Layout 2 | `fe3d2f5391b7`  |
| 2156   | Layout 2 | `fe3d2f5391b7`  |
| 2151   | Layout 2 | `fe3d2f5391b7`  |
| 2147   | Layout 2 | `fe3d2f5391b7`  |
| 2142   | Layout 2 | `fe3d2f5391b7`  |
| 2138   | Layout 2 | `fe3d2f5391b7`  |
| 2134   | Layout 2 | `fe3d2f5391b7`  |
| 2130   | Layout 2 | `fe3d2f5391b7`  |
| 2122   | Layout 2 | `fe3d2f5391b7`  |
| 2107   | Layout 2 | `fe3d2f5391b7`  |
| 2098   | Layout 2 | `fe3d2f5391b7`  |
| 2089   | Layout 2 | `fe3d2f5391b7`  |
| 2081   | Layout 2 | `fe3d2f5391b7`  |
| 2073   | Layout 2 | `fe3d2f5391b7`  |
| 2067   | Layout 2 | `fe3d2f5391b7`  |
| 2063   | Layout 2 | `fe3d2f5391b7`  |
| 2059   | Layout 2 | `fe3d2f5391b7`  |
| 2052   | Layout 2 | `fe3d2f5391b7`  |
| 2044   | Layout 2 | `fe3d2f5391b7`  |
| 2039   | Layout 2 | `fe3d2f5391b7`  |
| 2032   | Layout 2 | `fe3d2f5391b7`  |
| 2025   | Layout 2 | `fe3d2f5391b7`  |
| 2011   | Layout 2 | `fe3d2f5391b7`  |
| 2005   | Layout 2 | `fe3d2f5391b7`  |
| 2000   | Layout 2 | `fe3d2f5391b7`  |
| 1996   | Layout 2 | `fe3d2f5391b7`  |
| 1991   | Layout 2 | `fe3d2f5391b7`  |
| 1985   | Layout 2 | `fe3d2f5391b7`  |
| 1980   | Layout 2 | `fe3d2f5391b7`  |
| 1969   | Layout 2 | `fe3d2f5391b7`  |
| 1964   | Layout 2 | `fe3d2f5391b7`  |
| 1958   | Layout 2 | `fe3d2f5391b7`  |
| 1950   | Layout 2 | `fe3d2f5391b7`  |
| 1945   | Layout 2 | `fe3d2f5391b7`  |
| 1937   | Layout 2 | `fe3d2f5391b7`  |
| 1933   | Layout 2 | `fe3d2f5391b7`  |
| 1927   | Layout 2 | `fe3d2f5391b7`  |
| 1921   | Layout 2 | `fe3d2f5391b7`  |
| 1914   | Layout 2 | `fe3d2f5391b7`  |
| 1908   | Layout 2 | `fe3d2f5391b7`  |
| 1897   | Layout 2 | `fe3d2f5391b7`  |
| 1892   | Layout 2 | `fe3d2f5391b7`  |
| 1886   | Layout 2 | `fe3d2f5391b7`  |
| 1881   | Layout 2 | `fe3d2f5391b7`  |
| 1871   | Layout 2 | `fe3d2f5391b7`  |
| 1866   | Layout 2 | `fe3d2f5391b7`  |
| 1862   | Layout 2 | `fe3d2f5391b7`  |
| 1854   | Layout 2 | `fe3d2f5391b7`  |
| 1846   | Layout 2 | `fe3d2f5391b7`  |
| 1838   | Layout 2 | `fe3d2f5391b7`  |
| 1832   | Layout 2 | `fe3d2f5391b7`  |
| 1826   | Layout 2 | `fe3d2f5391b7`  |
| 1822   | Layout 2 | `fe3d2f5391b7`  |
| 1818   | Layout 2 | `fe3d2f5391b7`  |
| 1804   | Layout 2 | `fe3d2f5391b7`  |
| 1794   | Layout 2 | `fe3d2f5391b7`  |
| 1790   | Layout 2 | `fe3d2f5391b7`  |
| 1784   | Layout 2 | `fe3d2f5391b7`  |
| 1774   | Layout 2 | `fe3d2f5391b7`  |
| 1771   | Layout 2 | `fe3d2f5391b7`  |
| 1762   | Layout 2 | `fe3d2f5391b7`  |
| 1759   | Layout 2 | `fe3d2f5391b7`  |
| 1754   | Layout 2 | `fe3d2f5391b7`  |
| 1749   | Layout 2 | `fe3d2f5391b7`  |
| 1743   | Layout 2 | `fe3d2f5391b7`  |
| 1737   | Layout 2 | `fe3d2f5391b7`  |
| 1731   | Layout 2 | `fe3d2f5391b7`  |
| 1725   | Layout 2 | `fe3d2f5391b7`  |
| 1717   | Layout 2 | `fe3d2f5391b7`  |
| 1710   | Layout 2 | `fe3d2f5391b7`  |
| 1704   | Layout 2 | `fe3d2f5391b7`  |
| 1698   | Layout 2 | `fe3d2f5391b7`  |
| 1690   | Layout 2 | `fe3d2f5391b7`  |
| 1685   | Layout 2 | `fe3d2f5391b7`  |
| 1680   | Layout 2 | `fe3d2f5391b7`  |
| 1674   | Layout 2 | `fe3d2f5391b7`  |
| 1668   | Layout 2 | `fe3d2f5391b7`  |
| 1659   | Layout 2 | `fe3d2f5391b7`  |
| 1649   | Layout 2 | `fe3d2f5391b7`  |
| 1642   | Layout 2 | `fe3d2f5391b7`  |
| 1636   | Layout 2 | `fe3d2f5391b7`  |
| 1628   | Layout 2 | `fe3d2f5391b7`  |
| 1622   | Layout 2 | `fe3d2f5391b7`  |
| 1614   | Layout 2 | `fe3d2f5391b7`  |
| 1608   | Layout 2 | `fe3d2f5391b7`  |
| 1602   | Layout 2 | `fe3d2f5391b7`  |
| 1598   | Layout 2 | `fe3d2f5391b7`  |
| 1594   | Layout 2 | `fe3d2f5391b7`  |
| 1590   | Layout 2 | `fe3d2f5391b7`  |
| 1587   | Layout 2 | `fe3d2f5391b7`  |
| 1584   | Layout 2 | `fe3d2f5391b7`  |
| 1579   | Layout 2 | `fe3d2f5391b7`  |
| 1572   | Layout 2 | `fe3d2f5391b7`  |
| 1565   | Layout 2 | `fe3d2f5391b7`  |
| 1559   | Layout 2 | `fe3d2f5391b7`  |
| 1554   | Layout 2 | `fe3d2f5391b7`  |
| 1547   | Layout 2 | `fe3d2f5391b7`  |
| 1537   | Layout 2 | `fe3d2f5391b7`  |
| 1529   | Layout 2 | `fe3d2f5391b7`  |
| 1524   | Layout 2 | `fe3d2f5391b7`  |
| 1519   | Layout 2 | `fe3d2f5391b7`  |
| 1509   | Layout 2 | `fe3d2f5391b7`  |
| 1506   | Layout 2 | `fe3d2f5391b7`  |
| 1504   | Layout 2 | `fe3d2f5391b7`  |
| 1500   | Layout 2 | `fe3d2f5391b7`  |
| 1493   | Layout 2 | `fe3d2f5391b7`  |
| 1489   | Layout 2 | `fe3d2f5391b7`  |
| 1485   | Layout 2 | `fe3d2f5391b7`  |
| 1481   | Layout 2 | `fe3d2f5391b7`  |
| 1474   | Layout 2 | `fe3d2f5391b7`  |
| 1466   | Layout 2 | `fe3d2f5391b7`  |
| 1462   | Layout 2 | `fe3d2f5391b7`  |
| 1459   | Layout 2 | `fe3d2f5391b7`  |
| 1453   | Layout 2 | `fe3d2f5391b7`  |
| 1450   | Layout 2 | `fe3d2f5391b7`  |
| 1445   | Layout 2 | `fe3d2f5391b7`  |
| 1439   | Layout 2 | `fe3d2f5391b7`  |
| 1433   | Layout 2 | `fe3d2f5391b7`  |
| 1430   | Layout 2 | `fe3d2f5391b7`  |
| 1426   | Layout 2 | `fe3d2f5391b7`  |
| 1421   | Layout 2 | `fe3d2f5391b7`  |
| 1417   | Layout 2 | `fe3d2f5391b7`  |
| 1416   | Layout 2 | `fe3d2f5391b7`  |
| 1409   | Layout 2 | `fe3d2f5391b7`  |
| 1405   | Layout 2 | `fe3d2f5391b7`  |
| 1401   | Layout 2 | `fe3d2f5391b7`  |
| 1396   | Layout 2 | `fe3d2f5391b7`  |
| 1391   | Layout 2 | `fe3d2f5391b7`  |
| 1390   | Layout 2 | `fe3d2f5391b7`  |
| 1386   | Layout 2 | `fe3d2f5391b7`  |
| 1381   | Layout 2 | `fe3d2f5391b7`  |
| 1379   | Layout 2 | `fe3d2f5391b7`  |
| 1372   | Layout 2 | `fe3d2f5391b7`  |
| 1366   | Layout 2 | `fe3d2f5391b7`  |
| 1364   | Layout 2 | `fe3d2f5391b7`  |
| 1363   | Layout 2 | `fe3d2f5391b7`  |
| 1360   | Layout 2 | `fe3d2f5391b7`  |
| 1358   | Layout 2 | `fe3d2f5391b7`  |
| 1355   | Layout 2 | `fe3d2f5391b7`  |
| 1351   | Layout 2 | `fe3d2f5391b7`  |
| 1348   | Layout 2 | `fe3d2f5391b7`  |
| 1346   | Layout 2 | `fe3d2f5391b7`  |
| 1341   | Layout 1 | `fe3d2f5391b7`  |
| 1340   | Layout 1 | `fe3d2f5391b7`  |
| 1338   | Layout 1 | `fe3d2f5391b7`  |
| 1335   | Layout 1 | `fe3d2f5391b7`  |
| 1333   | Layout 1 | `fe3d2f5391b7`  |
| 1329   | Layout 1 | `fe3d2f5391b7`  |
| 1327   | Layout 1 | `fe3d2f5391b7`  |
| 1324   | Layout 1 | `fe3d2f5391b7`  |
| 1321   | Layout 1 | `fe3d2f5391b7`  |
| 1319   | Layout 1 | `fe3d2f5391b7`  |
| 1318   | Layout 1 | `fe3d2f5391b7`  |
| 1316   | Layout 1 | `fe3d2f5391b7`  |
| 1313   | Layout 1 | `fe3d2f5391b7`  |
| 1311   | Layout 1 | `fe3d2f5391b7`  |
| 1309   | Layout 1 | `fe3d2f5391b7`  |
| 1304   | Layout 1 | `fe3d2f5391b7`  |
| 1292   | Layout 1 | `fe3d2f5391b7`  |
| 1286   | Layout 1 | `fe3d2f5391b7`  |
| 1280   | No file  | `fe3d2f5391b7`  |
| 1276   | No file  | `fe3d2f5391b7`  |
| 1267   | No file  | `fe3d2f5391b7`  |
| 1261   | No file  | `fe3d2f5391b7`  |
| 1256   | No file  | `fe3d2f5391b7`  |
| 1250   | No file  | `fe3d2f5391b7`  |
| 1246   | No file  | `fe3d2f5391b7`  |
| 1239   | No file  | `fe3d2f5391b7`  |
| 1230   | No file  | `fe3d2f5391b7`  |
| 1226   | No file  | `fe3d2f5391b7`  |
| 1220   | No file  | `fe3d2f5391b7`  |
| 1217   | No file  | `fe3d2f5391b7`  |
| 1211   | No file  | `fe3d2f5391b7`  |
| 1210   | No file  | `fe3d2f5391b7`  |
| 1208   | No file  | `fe3d2f5391b7`  |
| 1203   | No file  | `fe3d2f5391b7`  |
| 1197   | No file  | `fe3d2f5391b7`  |
| 1194   | No file  | `fe3d2f5391b7`  |
| 1192   | No file  | `fe3d2f5391b7`  |
| 1187   | No file  | `fe3d2f5391b7`  |
| 1183   | No file  | `fe3d2f5391b7`  |
| 1177   | No file  | `fe3d2f5391b7`  |
| 1173   | No file  | `fe3d2f5391b7`  |
| 1167   | No file  | `fe3d2f5391b7`  |
| 1164   | No file  | `fe3d2f5391b7`  |
| 1156   | No file  | `fe3d2f5391b7`  |
| 1149   | No file  | `fe3d2f5391b7`  |
| 1144   | No file  | `fe3d2f5391b7`  |
| 1137   | No file  | `fe3d2f5391b7`  |
| 1132   | No file  | `fe3d2f5391b7`  |
| 1127   | No file  | `fe3d2f5391b7`  |
| 1122   | No file  | `fe3d2f5391b7`  |
| 1118   | No file  | `fe3d2f5391b7`  |
| 1114   | No file  | `fe3d2f5391b7`  |
| 1109   | No file  | `fe3d2f5391b7`  |
| 1102   | No file  | `fe3d2f5391b7`  |
| 1096   | No file  | `fe3d2f5391b7`  |
| 1088   | No file  | `fe3d2f5391b7`  |
| 1081   | No file  | `fe3d2f5391b7`  |
| 1076   | No file  | `fe3d2f5391b7`  |
| 1069   | No file  | `fe3d2f5391b7`  |
| 1064   | No file  | `fe3d2f5391b7`  |
| 1058   | No file  | `fe3d2f5391b7`  |
| 1051   | No file  | `fe3d2f5391b7`  |
| 1044   | No file  | `fe3d2f5391b7`  |
| 1036   | No file  | `fe3d2f5391b7`  |
| 1026   | No file  | `fe3d2f5391b7`  |
| 1016   | No file  | `fe3d2f5391b7`  |
| 1009   | No file  | `fe3d2f5391b7`  |
| 1005   | No file  | `fe3d2f5391b7`  |
| 1000   | No file  | `fe3d2f5391b7`  |
| 998    | No file  | `fe3d2f5391b7`  |
| 990    | No file  | `fe3d2f5391b7`  |
| 979    | No file  | `fe3d2f5391b7`  |
| 972    | No file  | `fe3d2f5391b7`  |
| 963    | No file  | `fe3d2f5391b7`  |
| 955    | No file  | `fe3d2f5391b7`  |
| 946    | No file  | `fe3d2f5391b7`  |
| 938    | No file  | `fe3d2f5391b7`  |
| 927    | No file  | `fe3d2f5391b7`  |
| 911    | No file  | `fe3d2f5391b7`  |
| 904    | No file  | `fe3d2f5391b7`  |
| 899    | No file  | `fe3d2f5391b7`  |
| 894    | No file  | `fe3d2f5391b7`  |
| 885    | No file  | `fe3d2f5391b7`  |
| 879    | No file  | `fe3d2f5391b7`  |
| 872    | No file  | `fe3d2f5391b7`  |
| 864    | No file  | `fe3d2f5391b7`  |
| 855    | No file  | `fe3d2f5391b7`  |
| 853    | No file  | `fe3d2f5391b7`  |
| 845    | No file  | `fe3d2f5391b7`  |
| 837    | No file  | `fe3d2f5391b7`  |
| 829    | No file  | `fe3d2f5391b7`  |
| 822    | No file  | `fe3d2f5391b7`  |
| 814    | No file  | `fe3d2f5391b7`  |
| 805    | No file  | `fe3d2f5391b7`  |
| 794    | No file  | `fe3d2f5391b7`  |
| 787    | No file  | `fe3d2f5391b7`  |
| 780    | No file  | `fe3d2f5391b7`  |
| 771    | No file  | `fe3d2f5391b7`  |
| 760    | No file  | `fe3d2f5391b7`  |
| 748    | No file  | `fe3d2f5391b7`  |
| 741    | No file  | `fe3d2f5391b7`  |
| 736    | No file  | `fe3d2f5391b7`  |
| 731    | No file  | `fe3d2f5391b7`  |
| 723    | No file  | `fe3d2f5391b7`  |
| 711    | No file  | `fe3d2f5391b7`  |
| 707    | No file  | `fe3d2f5391b7`  |
| 697    | No file  | `fe3d2f5391b7`  |
| 689    | No file  | `fe3d2f5391b7`  |
| 683    | No file  | `fe3d2f5391b7`  |
| 678    | No file  | `fe3d2f5391b7`  |
| 670    | No file  | `fe3d2f5391b7`  |
| 661    | No file  | `fe3d2f5391b7`  |
| 656    | No file  | `fe3d2f5391b7`  |
| 652    | No file  | `fe3d2f5391b7`  |
| 643    | No file  | `fe3d2f5391b7`  |
| 637    | No file  | `fe3d2f5391b7`  |
| 630    | No file  | `fe3d2f5391b7`  |
| 627    | No file  | `fe3d2f5391b7`  |
| 621    | No file  | `fe3d2f5391b7`  |
| 617    | No file  | `fe3d2f5391b7`  |
| 615    | No file  | `fe3d2f5391b7`  |
| 606    | No file  | `fe3d2f5391b7`  |
| 599    | No file  | `fe3d2f5391b7`  |
| 592    | No file  | `fe3d2f5391b7`  |
| 586    | No file  | `fe3d2f5391b7`  |
| 577    | No file  | `fe3d2f5391b7`  |
| 569    | No file  | `fe3d2f5391b7`  |
| 561    | No file  | `fe3d2f5391b7`  |
| 554    | No file  | `fe3d2f5391b7`  |
| 542    | No file  | `fe3d2f5391b7`  |
| 532    | No file  | `fe3d2f5391b7`  |
| 531    | No file  | `fe3d2f5391b7`  |
| 526    | No file  | `fe3d2f5391b7`  |
| 521    | No file  | `fe3d2f5391b7`  |
| 517    | No file  | `fe3d2f5391b7`  |
| 510    | No file  | `fe3d2f5391b7`  |
| 508    | No file  | `fe3d2f5391b7`  |
| 504    | No file  | `fe3d2f5391b7`  |
| 497    | No file  | `fe3d2f5391b7`  |
| 491    | No file  | `fe3d2f5391b7`  |
| 485    | No file  | `fe3d2f5391b7`  |
| 478    | No file  | `fe3d2f5391b7`  |
| 472    | No file  | `fe3d2f5391b7`  |
| 466    | No file  | `fe3d2f5391b7`  |
| 457    | No file  | `fe3d2f5391b7`  |
| 452    | No file  | `fe3d2f5391b7`  |
| 449    | No file  | `fe3d2f5391b7`  |
| 435    | No file  | `fe3d2f5391b7`  |

<!-- versions:end -->

## Companion Files

| File                        | Required | Role                                    |
| --------------------------- | -------- | --------------------------------------- |
| `npcpersonalityoffset.dbss` | Required | ID-keyed index (same count, own order)  |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `personality_id` and its copy, a character key, to u32.

### File Layout

| Offset  | Type          | Field   | Notes                                          |
| ------- | ------------- | ------- | ---------------------------------------------- |
| `+0x00` | u32           | count   | Number of personality records (observed: 1,182 in the pre-2026-09-27 fixture and in the 2026-09-27 client) |
| `+0x04` | Record[count] | records | See Record                                     |

### Record (38 bytes)

| Offset  | Type | Field              | Notes                                                         |
| ------- | ---- | ------------------ | ------------------------------------------------------------- |
| `+0x00` | u32  | personality_id     | Unique personality identifier (the NPC's character key)       |
| `+0x04` | u16  | group_a_id         | First amity interest group (knowledge group ID)               |
| `+0x06` | u16  | group_a_need_count | Need count for group A; see below                             |
| `+0x08` | u16  | group_b_id         | Second amity interest group                                   |
| `+0x0A` | u16  | group_b_need_count | Need count for group B                                        |
| `+0x0C` | u16  | group_c_id         | Third amity interest group                                    |
| `+0x0E` | u16  | group_c_need_count | Need count for group C                                        |
| `+0x10` | u32  | personality_id_dup | The row's own key member; always equal to `personality_id` at `+0x00` |
| `+0x14` | f32  | interest_min       | Inclusive lower bound for amity interest (range: 11–37)       |
| `+0x18` | f32  | interest_max       | Upper bound for amity interest (range: 23–70); inclusive or exclusive is open |
| `+0x1C` | f32  | favor_min          | Inclusive lower bound for amity favor (range: 10–35)          |
| `+0x20` | f32  | favor_max          | Upper bound for amity favor (range: 14–68; 15–70 in the 2026-09-27 client); inclusive or exclusive is open |
| `+0x24` | u16  | personality_type   | Personality category code (see enum below)                    |

#### Interest Groups

Each group is a u16 knowledge group ID (matches `node_id` in `mentalcard.dbss`) followed by its u16 need count (`group_a_need_count`, `group_b_need_count`, `group_c_need_count`; source names under Field Names). Earlier versions of this doc read each pair as one packed u32 and called the high half `item_count`.

The same numbers appear on the BDO wiki next to each NPC's interest groups, but the game does not show them: the conversation window lists only the topics you can use, with no per-group count or maximum (I checked in game, 2026-09-27). It is not the number of topics offered either: with Oliviero (`6` for Serendia Adventure Log II) the topic list showed 7 cards of that group. What the current game does with the need count is open. On client 3474 the values are 0, 1, 2, 4, 5, 6, 7, 8 and 10, and all three fields of a record share one value in 1,121 of 1,182 records.

### `npcpersonalityoffset.dbss`

An index file with one entry per personality record.

| Offset  | Type                 | Field   | Notes                                  |
| ------- | -------------------- | ------- | -------------------------------------- |
| `+0x00` | u32                  | count   | Must equal `npcpersonality.dbss` count |
| `+0x04` | Offset Record[count] | records | See Offset Record                      |

### Offset Record (12 bytes)

| Offset  | Type | Field          | Notes                                                                          |
| ------- | ---- | -------------- | ------------------------------------------------------------------------------ |
| `+0x00` | u32  | personality_id | Matches `personality_id` in the main record                                    |
| `+0x04` | u32  | data_offset    | Byte offset into main file; 4 bytes past record start (skips `personality_id`) |
| `+0x08` | u32  | data_size      | Always 34 (= record size minus the 4-byte personality_id header)               |

`record_start = data_offset - 4`

Every offset row points at a record that repeats its `personality_id`, and every record is indexed exactly once, but the rows are not in main-file order: only the first 53 step by the record size, the rest are ordered differently (pre-2026-09-27 fixture and 2026-09-27 client alike). An earlier version of this doc called it a sequential index in main-file order.

## Layout 2

`personality_id` and its copy are u16, `data_size` is `32` and `data_offset`
points 2 bytes past the record start.

### Record (34 bytes)

| Offset  | Type | Field              | Notes                                                         |
| ------- | ---- | ------------------ | ------------------------------------------------------------- |
| `+0x00` | u16  | personality_id | |
| `+0x02` | u16  | group_a_id | |
| `+0x04` | u16  | group_a_need_count | |
| `+0x06` | u16  | group_b_id | |
| `+0x08` | u16  | group_b_need_count | |
| `+0x0A` | u16  | group_c_id | |
| `+0x0C` | u16  | group_c_need_count | |
| `+0x0E` | u16  | personality_id_dup | |
| `+0x10` | f32  | interest_min | |
| `+0x14` | f32  | interest_max | |
| `+0x18` | f32  | favor_min | |
| `+0x1C` | f32  | favor_max | |
| `+0x20` | u16  | personality_type | |

### Offset Record (10 bytes)

| Offset  | Type | Field          | Notes                                                                          |
| ------- | ---- | -------------- | ------------------------------------------------------------------------------ |
| `+0x00` | u16  | personality_id | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Layout 1

The record has no leading `personality_id`, only the copy between the groups and the
ranges. `data_offset` is the record start. The Offset Record is the one of Layout 2.

### Record (32 bytes)

| Offset  | Type | Field              | Notes                                                         |
| ------- | ---- | ------------------ | ------------------------------------------------------------- |
| `+0x00` | u16  | group_a_id | |
| `+0x02` | u16  | group_a_need_count | |
| `+0x04` | u16  | group_b_id | |
| `+0x06` | u16  | group_b_need_count | |
| `+0x08` | u16  | group_c_id | |
| `+0x0A` | u16  | group_c_need_count | |
| `+0x0C` | u16  | personality_id_dup | |
| `+0x0E` | f32  | interest_min | |
| `+0x12` | f32  | interest_max | |
| `+0x16` | f32  | favor_min | |
| `+0x1A` | f32  | favor_max | |
| `+0x1E` | u16  | personality_type | |

## Enum Values

### personality_type Codes

24 distinct values in the range 101–1202, following the pattern `(major × 100) + variant` where variant is 1 or 2:

| Major | Variant 1 | Variant 2 | Horoscope     |
| ----- | --------- | --------- | ------------- |
| 1     | 101       | -         | Hammer        |
| 2     | 201       | 202       | Boat          |
| 3     | 301       | 302       | Shield        |
| 4     | 401       | 402       | Giant         |
| 5     | 501       | 502       | Camel         |
| 6     | 601       | 602       | Black Dragon  |
| 7     | 701       | 702       | Treant Owl    |
| 8     | 801       | 802       | Elephant      |
| 9     | 901       | -         | Key           |
| 10    | 1001      | 1002      | Wagon         |
| 11    | 1101      | 1102      | Sealing Stone |
| 12    | 1201      | 1202      | Goblin        |

[`zodiacsignorder.dbss`](zodiacsignorder_dbss.md) stores the sign of every `personality_type` as `zodiac_id`, and it equals the major in all 24 records (client 3464). The names are LOC type 7 sign names from [`zodiacsign.dbss`](zodiacsign_dbss.md). Majors 1 and 9 have only variant 1 here.

## Field Names

The 2016 client's debug symbols (`BlackDesert64.pdb`) list the members of
`gc::NpcPersonalityStaticStatus` in this order: `pa::Array<gc::FavoritedTheme,3> _themeList`
(each `gc::FavoritedTheme` is `KeyType<unsigned short> _key`, `unsigned short _needCount`
and a `gc::MentalThemeStaticStatus*`), `KeyType<unsigned short> _key`, `float _minDv`,
`float _maxDv`, `float _minPv`, `float _maxPv` and
`KeyType<unsigned short> _zodiacSignOrderKey`.

Checked in the game code of client 1784: it reads the 32 bytes past the leading key in file
order into the 2016 member offsets, and fills the same members from the `Personality_Table`
sheet of a private server on that client, one column per member. The offsets in the File
column are the ones in Layout 2.

| Field                | File    | Member (2016)                | Member  | Sheet column         |
| -------------------- | ------- | ---------------------------- | ------- | -------------------- |
| `group_a_id`         | `+0x02` | `_themeList[0]._key`         | `+0x00` | `Theme1`             |
| `group_a_need_count` | `+0x04` | `_themeList[0]._needCount`   | `+0x02` | `NeedCount1`         |
| `group_b_id`         | `+0x06` | `_themeList[1]._key`         | `+0x10` | `Theme2`             |
| `group_b_need_count` | `+0x08` | `_themeList[1]._needCount`   | `+0x12` | `NeedCount2`         |
| `group_c_id`         | `+0x0A` | `_themeList[2]._key`         | `+0x20` | `Theme3`             |
| `group_c_need_count` | `+0x0C` | `_themeList[2]._needCount`   | `+0x22` | `NeedCount3`         |
| `personality_id_dup` | `+0x0E` | `_key`                       | `+0x30` | `Npc`                |
| `interest_min`       | `+0x10` | `_minDv`                     | `+0x34` | `MinDv`              |
| `interest_max`       | `+0x14` | `_maxDv`                     | `+0x38` | `MaxDv`              |
| `favor_min`          | `+0x18` | `_minPv`                     | `+0x3C` | `MinPv`              |
| `favor_max`          | `+0x1C` | `_maxPv`                     | `+0x40` | `MaxPv`              |
| `personality_type`   | `+0x20` | `_zodiacSignOrderKey`        | `+0x44` | `ZodiacSignIndexKey` |

The values agree. The `Personality_Table` sheet in that server's `datasheet_memorycarddatatable.xlsm`
matches its own compiled `npcpersonality.dbss` on every column above in all 1,122 rows. On
the official client 1784 file all 1,055 records are in the sheet, and the group, need count
and `ZodiacSignIndexKey` columns match every one of them; the ten records whose three need
counts differ pin `NeedCount1` to `+0x04`, `NeedCount2` to `+0x08` and `NeedCount3` to
`+0x0C`. The four floats match the sheet exactly on only 230 to 310 of the 1,055, but each lies
within 3 of its column on 838 to 962 of them, a mean distance of 1.4 to 2.1 against 7.2 or
more to each of the other three float columns. The sheet's `NPC등급` and `NPC_Importance`
columns have no field in the file.

`personality_type` keeps its name; the sheet calls it `ZodiacSignIndexKey` and the 2016
member `_zodiacSignOrderKey`, the key of [`zodiacsignorder.dbss`](zodiacsignorder_dbss.md).
`interest_*` and `favor_*` keep theirs too, from the in-game readings under Notes. The server
code of a private server on client 519 reads `Personality_Table` the other way round:
`CardGame` rolls `npcInterest` between `MinPv` and `MaxPv` and `npcSympathy` between
`MinDv` and `MaxDv`. Ornella's in-game Interest of 22 to 23 fits `+0x10`, which holds
`MinDv`, so these names follow the client.

The same server code (`PersonalityT`, `MentalCardHandler.newGame`) reads `NeedCount1` as the
number of `Theme1` knowledge the player must hold to start the conversation game, and as the
number of card slots in that game. That is its own reconstruction of the older game, not
client data. The source sheet puts a reference column `#테마안에 있는 지식 개수` ("number of
knowledge in the theme") before each `NeedCount`; in its first row the three themes hold 14,
13 and 17 knowledge against a need count of 7 each.

## Notes

- All 1182 `personality_id` values are unique; it is a true record key.
- `personality_id_dup` at `+0x0E` is always identical to `personality_id` at `+0x00`: the leading u16 is the dbss row key, and `+0x0E` is the static status's own `_key` member (see Field Names).
- The `variant` in `personality_type` (1 or 2) picks one of the two star orders in `zodiacsignorder.dbss`; any other in-game meaning is unknown. Distribution is roughly even (584 variant-1, 598 variant-2).
- The groups and `unknown_*` numbers match the BDO wiki for Amerigo (41013): Vendors of Serendia, Serendia Adventure Log II and Plants (Serendia), `4` each.
- The NPC rolls its Interest Level and Favor at the start of each conversation, and keeps them when the conversation is continued ([Black Desert Foundry, Story Exchange guide](https://www.blackdesertfoundry.com/story-exchange-guide/)). Readings do not always fall inside the stored ranges, though: see the table below.
- They match the wiki for Oliviero (41091) too: Serendia Adventure Log II, Officers of Serendia and Plants (Serendia), `6` each. Each group holds more cards than its `unknown_*` number (18, 13 and 11 here). Sharing a group does not mean sharing topics: Amerigo, who also has Serendia Adventure Log II, did not offer the Log II cards Oliviero did. Which cards an NPC offers is open.
- The stored ranges change between client versions while the group IDs stay, and the ranges seen outside the file fit neither client consistently. Interest / favor, stored minimum to maximum:

  | NPC | Seen | Source of the seen range | Pre-2026-09-27 fixture | Client 3458 (2026-09-27) |
  | --- | --- | --- | --- | --- |
  | Lorenzo Murray (40015) | 32 / 15 | Foundry guide | 31-35 / 16-20 | 30-35 / 17-18 |
  | Ornella (41002) | 22-23 / 27-28 | In game | 22-23 / 25-28 | 22-23 / 26-29 |
  | Amerigo (41013) | 20-24 / 27-29 | Amity tracker dataset | 20-25 / 27-30 | 22-24 / 26-30 |
  | Amerigo (41013) | 22 / 28 | Topic tooltips, 2026-09-27 | 20-25 / 27-30 | 22-24 / 26-30 |
  | Cleia (41056) | 20-23 / 25-29 | Amity tracker dataset | 22-23 / 26-28 | 22-25 / 25-28 |
  | Cleia (41056) | 21 / 26 | Topic tooltips, 2026-09-27 | 22-23 / 26-28 | 22-25 / 25-28 |
  | Oliviero (41091) | 30 / 31 | Topic tooltips, 2026-09-27 | 32-35 / 32-33 | 31-33 / 32-33 |
  | George Fusto (41118) | 22-25 / 26-30 | Amity tracker dataset | 20-23 / 25-29 | 20-24 / 27-29 |

  Ornella and the 2026-09-27 Amerigo reading fit, but Oliviero's and Cleia's current readings sit one or two below the current minimums, and Lorenzo's favor 15 is below both files. The tracker dataset comes from a wiki and may predate both files. An earlier version of this table listed a "Stored" column that matched neither fixture; it was replaced with values read from both files (2026-09-28).

## Open Questions

### What does the need count control in the current game?

The 2016 member is `_needCount` and the sheet column `NeedCount1` to `3` (see Field Names), and the BDO wiki lists the same numbers next to each interest group. The game shows no per-group count, though, and Oliviero's topic list held 7 cards of a group whose need count is `6`. It may be a knowledge count the player needs for the group, cap how many of the group's topics the NPC accepts, or be unused since the conversation game changed. `0` occurs as well.

### Why do the official floats differ from the sheet?

The private server on client 1784 compiled its `npcpersonality.dbss` with every float equal to its `Personality_Table` sheet, but the official client 1784 file matches that sheet exactly on only 230 to 310 of 1,055 records per float, while groups, need counts and `ZodiacSignIndexKey` match on all of them. Whether the official build rolls the ranges when it compiles the sheet, or the private server edited three quarters of the float cells, is open. A roll at compile time would also explain why the stored ranges move between client versions while the groups stay (see Notes).

### Are the upper bounds inclusive?

An earlier version of this doc called `interest_max` and `favor_max` exclusive (usable maximum one less than stored) without recorded evidence. Ornella's in-game favor reached `28`, her stored maximum in the pre-2026-09-27 fixture (`29` in client 3458), which argues against that, but other readings fall below the stored minimums (see Notes), so the stored range may not bound what the game rolls. How the displayed range is derived from the stored one is open; the check for Ornella's current maximum is under In-Game Checks.

## In-Game Checks

### Ornella's Favor Maximum

Needs NPC: [Ornella](https://bdocodex.com/us/npc/41002/)

Ornella's stored favor range is `26` to `29` in client 3458. The NPC rolls Favor at the start of each conversation (see Notes), so start about 20 new conversations with her and write down each Favor. A `29` means `favor_max` is inclusive; `26` to `28` only, with `28` seen, means the usable maximum is one less than stored. Readings below `26` mean the stored range does not bound the roll, as for Oliviero and Cleia.
