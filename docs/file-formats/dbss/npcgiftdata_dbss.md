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
| 2      | 3561 and later | `npcgiftdata.dbss`       | 6,750 | 24 Dialogue Record | 34 to 464, 281 on average |
| 2      | 3561 and later | `npcgiftdataoffset.dbss` | 292   | 24 Offset Record   | 12                        |
| 1      | 1346 to 3537   | `npcgiftdata.dbss`       | 6,702 | 24 Dialogue Record | 32 to 462, 279 on average |
| 1      | 1346 to 3537   | `npcgiftdataoffset.dbss` | 244   | 24 Offset Record   | 10                        |

| Layout | File                     | Known           | Unknown      |
| ------ | ------------------------ | --------------- | ------------ |
| 2      | `npcgiftdata.dbss`       | 6,558 B (97.2%) | 192 B (2.8%) |
| 2      | `npcgiftdataoffset.dbss` | 244 B (83.6%)   | 48 B (16.4%) |
| 1      | `npcgiftdata.dbss`       | 6,510 B (97.1%) | 192 B (2.9%) |
| 1      | `npcgiftdataoffset.dbss` | 196 B (80.3%)   | 48 B (19.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `81aede4e6165`  |
| 3537   | Layout 1             | `81aede4e6165`  |
| 3483   | Layout 1             | `81aede4e6165`  |
| 3482   | Layout 1             | `81aede4e6165`  |
| 3474   | Layout 1             | `81aede4e6165`  |
| 3473   | Layout 1             | `81aede4e6165`  |
| 3464   | Layout 1             | `81aede4e6165`  |
| 3458   | Layout 1             | `81aede4e6165`  |
| 3454   | Layout 1             | `81aede4e6165`  |
| 3444   | Layout 1             | `81aede4e6165`  |
| 3435   | Layout 1             | `81aede4e6165`  |
| 3426   | Layout 1             | `81aede4e6165`  |
| 3418   | Layout 1             | `81aede4e6165`  |
| 3412   | Layout 1             | `81aede4e6165`  |
| 3402   | Layout 1             | `81aede4e6165`  |
| 3396   | Layout 1             | `81aede4e6165`  |
| 3387   | Layout 1             | `81aede4e6165`  |
| 3381   | Layout 1             | `81aede4e6165`  |
| 3373   | Layout 1             | `81aede4e6165`  |
| 3364   | Layout 1             | `81aede4e6165`  |
| 3356   | Layout 1             | `81aede4e6165`  |
| 3349   | Layout 1             | `81aede4e6165`  |
| 3342   | Layout 1             | `81aede4e6165`  |
| 3335   | Layout 1             | `81aede4e6165`  |
| 3326   | Layout 1             | `81aede4e6165`  |
| 3321   | Layout 1             | `81aede4e6165`  |
| 3314   | Layout 1             | `81aede4e6165`  |
| 3303   | Layout 1             | `81aede4e6165`  |
| 3302   | Layout 1             | `81aede4e6165`  |
| 3293   | Layout 1             | `81aede4e6165`  |
| 3283   | Layout 1             | `81aede4e6165`  |
| 3275   | Layout 1             | `81aede4e6165`  |
| 3267   | Layout 1             | `81aede4e6165`  |
| 3258   | Layout 1             | `81aede4e6165`  |
| 3251   | Layout 1             | `81aede4e6165`  |
| 3242   | Layout 1             | `81aede4e6165`  |
| 3235   | Layout 1             | `81aede4e6165`  |
| 3229   | Layout 1             | `81aede4e6165`  |
| 3212   | Layout 1             | `81aede4e6165`  |
| 3203   | Layout 1             | `81aede4e6165`  |
| 3193   | Layout 1             | `81aede4e6165`  |
| 3186   | Layout 1             | `81aede4e6165`  |
| 3177   | Layout 1             | `81aede4e6165`  |
| 3169   | Layout 1             | `81aede4e6165`  |
| 3158   | Layout 1             | `81aede4e6165`  |
| 3151   | Layout 1             | `81aede4e6165`  |
| 3144   | Layout 1             | `81aede4e6165`  |
| 3133   | Layout 1             | `81aede4e6165`  |
| 3125   | Layout 1             | `81aede4e6165`  |
| 3118   | Layout 1             | `81aede4e6165`  |
| 3111   | Layout 1             | `81aede4e6165`  |
| 3103   | Layout 1             | `81aede4e6165`  |
| 3095   | Layout 1             | `81aede4e6165`  |
| 3086   | Layout 1             | `81aede4e6165`  |
| 3072   | Layout 1             | `81aede4e6165`  |
| 3062   | Layout 1             | `81aede4e6165`  |
| 3052   | Layout 1             | `81aede4e6165`  |
| 3045   | Layout 1             | `81aede4e6165`  |
| 3037   | Layout 1             | `81aede4e6165`  |
| 3030   | Layout 1             | `81aede4e6165`  |
| 3021   | Layout 1             | `81aede4e6165`  |
| 3012   | Layout 1             | `81aede4e6165`  |
| 3002   | Layout 1             | `81aede4e6165`  |
| 2995   | Layout 1             | `81aede4e6165`  |
| 2987   | Layout 1             | `81aede4e6165`  |
| 2978   | Layout 1             | `81aede4e6165`  |
| 2970   | Layout 1             | `81aede4e6165`  |
| 2959   | Layout 1             | `81aede4e6165`  |
| 2951   | Layout 1             | `81aede4e6165`  |
| 2942   | Layout 1             | `81aede4e6165`  |
| 2935   | Layout 1             | `81aede4e6165`  |
| 2932   | Layout 1             | `81aede4e6165`  |
| 2923   | Layout 1             | `81aede4e6165`  |
| 2919   | Layout 1             | `81aede4e6165`  |
| 2907   | Layout 1             | `81aede4e6165`  |
| 2900   | Layout 1             | `81aede4e6165`  |
| 2891   | Layout 1             | `81aede4e6165`  |
| 2882   | Layout 1             | `81aede4e6165`  |
| 2872   | Layout 1             | `81aede4e6165`  |
| 2863   | Layout 1             | `81aede4e6165`  |
| 2855   | Layout 1             | `81aede4e6165`  |
| 2849   | Layout 1             | `81aede4e6165`  |
| 2844   | Layout 1             | `81aede4e6165`  |
| 2834   | Layout 1             | `81aede4e6165`  |
| 2825   | Layout 1             | `81aede4e6165`  |
| 2819   | Layout 1             | `81aede4e6165`  |
| 2811   | Layout 1             | `81aede4e6165`  |
| 2803   | Layout 1             | `81aede4e6165`  |
| 2794   | Layout 1             | `81aede4e6165`  |
| 2783   | Layout 1             | `81aede4e6165`  |
| 2774   | Layout 1             | `81aede4e6165`  |
| 2765   | Layout 1             | `81aede4e6165`  |
| 2756   | Layout 1             | `81aede4e6165`  |
| 2750   | Layout 1             | `81aede4e6165`  |
| 2743   | Layout 1             | `81aede4e6165`  |
| 2736   | Layout 1             | `81aede4e6165`  |
| 2726   | Layout 1             | `81aede4e6165`  |
| 2717   | Layout 1             | `81aede4e6165`  |
| 2709   | Layout 1             | `81aede4e6165`  |
| 2703   | Layout 1             | `81aede4e6165`  |
| 2695   | Layout 1             | `81aede4e6165`  |
| 2684   | Layout 1             | `81aede4e6165`  |
| 2672   | Layout 1             | `81aede4e6165`  |
| 2665   | Layout 1             | `81aede4e6165`  |
| 2657   | Layout 1             | `81aede4e6165`  |
| 2649   | Layout 1             | `81aede4e6165`  |
| 2644   | Layout 1             | `81aede4e6165`  |
| 2637   | Layout 1             | `81aede4e6165`  |
| 2629   | Layout 1             | `81aede4e6165`  |
| 2619   | Layout 1             | `81aede4e6165`  |
| 2612   | Layout 1             | `81aede4e6165`  |
| 2606   | Layout 1             | `81aede4e6165`  |
| 2602   | Layout 1             | `81aede4e6165`  |
| 2601   | Layout 1             | `81aede4e6165`  |
| 2592   | Layout 1             | `81aede4e6165`  |
| 2583   | Layout 1             | `81aede4e6165`  |
| 2575   | Layout 1             | `81aede4e6165`  |
| 2567   | Layout 1             | `81aede4e6165`  |
| 2560   | Layout 1             | `81aede4e6165`  |
| 2553   | Layout 1             | `81aede4e6165`  |
| 2545   | Layout 1             | `81aede4e6165`  |
| 2538   | Layout 1             | `81aede4e6165`  |
| 2529   | Layout 1             | `81aede4e6165`  |
| 2519   | Layout 1             | `81aede4e6165`  |
| 2513   | Layout 1             | `81aede4e6165`  |
| 2510   | Layout 1             | `81aede4e6165`  |
| 2507   | Layout 1             | `81aede4e6165`  |
| 2503   | Layout 1             | `81aede4e6165`  |
| 2498   | Layout 1             | `81aede4e6165`  |
| 2492   | Layout 1             | `81aede4e6165`  |
| 2487   | Layout 1             | `81aede4e6165`  |
| 2480   | Layout 1             | `81aede4e6165`  |
| 2474   | Layout 1             | `81aede4e6165`  |
| 2468   | Layout 1             | `81aede4e6165`  |
| 2460   | Layout 1             | `81aede4e6165`  |
| 2453   | Layout 1             | `81aede4e6165`  |
| 2444   | Layout 1             | `81aede4e6165`  |
| 2438   | Layout 1             | `81aede4e6165`  |
| 2434   | Layout 1             | `81aede4e6165`  |
| 2429   | Layout 1             | `81aede4e6165`  |
| 2421   | Layout 1             | `81aede4e6165`  |
| 2414   | Layout 1             | `81aede4e6165`  |
| 2407   | Layout 1             | `81aede4e6165`  |
| 2401   | Layout 1             | `81aede4e6165`  |
| 2397   | Layout 1             | `81aede4e6165`  |
| 2393   | Layout 1             | `81aede4e6165`  |
| 2384   | Layout 1             | `81aede4e6165`  |
| 2378   | Layout 1             | `81aede4e6165`  |
| 2372   | Layout 1             | `81aede4e6165`  |
| 2358   | Layout 1             | `81aede4e6165`  |
| 2352   | Layout 1             | `81aede4e6165`  |
| 2347   | Layout 1             | `81aede4e6165`  |
| 2343   | Layout 1             | `81aede4e6165`  |
| 2335   | Layout 1             | `81aede4e6165`  |
| 2327   | Layout 1             | `81aede4e6165`  |
| 2324   | Layout 1             | `81aede4e6165`  |
| 2319   | Layout 1             | `81aede4e6165`  |
| 2313   | Layout 1             | `81aede4e6165`  |
| 2308   | Layout 1             | `81aede4e6165`  |
| 2302   | Layout 1             | `81aede4e6165`  |
| 2295   | Layout 1             | `81aede4e6165`  |
| 2290   | Layout 1             | `81aede4e6165`  |
| 2284   | Layout 1             | `81aede4e6165`  |
| 2276   | Layout 1             | `81aede4e6165`  |
| 2269   | Layout 1             | `81aede4e6165`  |
| 2259   | Layout 1             | `81aede4e6165`  |
| 2250   | Layout 1             | `81aede4e6165`  |
| 2243   | Layout 1             | `81aede4e6165`  |
| 2235   | Layout 1             | `81aede4e6165`  |
| 2229   | Layout 1             | `81aede4e6165`  |
| 2224   | Layout 1             | `81aede4e6165`  |
| 2218   | Layout 1             | `81aede4e6165`  |
| 2215   | Layout 1             | `81aede4e6165`  |
| 2207   | Layout 1             | `81aede4e6165`  |
| 2203   | Layout 1             | `81aede4e6165`  |
| 2196   | Layout 1             | `81aede4e6165`  |
| 2192   | Layout 1             | `81aede4e6165`  |
| 2189   | Layout 1             | `81aede4e6165`  |
| 2183   | Layout 1             | `81aede4e6165`  |
| 2179   | Layout 1             | `81aede4e6165`  |
| 2171   | Layout 1             | `81aede4e6165`  |
| 2163   | Layout 1             | `81aede4e6165`  |
| 2156   | Layout 1             | `81aede4e6165`  |
| 2151   | Layout 1             | `81aede4e6165`  |
| 2147   | Layout 1             | `81aede4e6165`  |
| 2142   | Layout 1             | `81aede4e6165`  |
| 2138   | Layout 1             | `81aede4e6165`  |
| 2134   | Layout 1             | `81aede4e6165`  |
| 2130   | Layout 1             | `81aede4e6165`  |
| 2122   | Layout 1             | `81aede4e6165`  |
| 2107   | Layout 1             | `81aede4e6165`  |
| 2098   | Layout 1             | `81aede4e6165`  |
| 2089   | Layout 1             | `81aede4e6165`  |
| 2081   | Layout 1             | `81aede4e6165`  |
| 2073   | Layout 1             | `81aede4e6165`  |
| 2067   | Layout 1             | `81aede4e6165`  |
| 2063   | Layout 1             | `81aede4e6165`  |
| 2059   | Layout 1             | `81aede4e6165`  |
| 2052   | Layout 1             | `81aede4e6165`  |
| 2044   | Layout 1             | `81aede4e6165`  |
| 2039   | Layout 1             | `81aede4e6165`  |
| 2032   | Layout 1             | `81aede4e6165`  |
| 2025   | Layout 1             | `81aede4e6165`  |
| 2011   | Layout 1             | `81aede4e6165`  |
| 2005   | Layout 1             | `81aede4e6165`  |
| 2000   | Layout 1             | `81aede4e6165`  |
| 1996   | Layout 1             | `81aede4e6165`  |
| 1991   | Layout 1             | `81aede4e6165`  |
| 1985   | Layout 1             | `81aede4e6165`  |
| 1980   | Layout 1             | `81aede4e6165`  |
| 1969   | Layout 1             | `81aede4e6165`  |
| 1964   | Layout 1             | `81aede4e6165`  |
| 1958   | Layout 1             | `81aede4e6165`  |
| 1950   | Layout 1             | `81aede4e6165`  |
| 1945   | Layout 1             | `81aede4e6165`  |
| 1937   | Layout 1             | `81aede4e6165`  |
| 1933   | Layout 1             | `81aede4e6165`  |
| 1927   | Layout 1             | `81aede4e6165`  |
| 1921   | Layout 1             | `81aede4e6165`  |
| 1914   | Layout 1             | `81aede4e6165`  |
| 1908   | Layout 1             | `81aede4e6165`  |
| 1897   | Layout 1             | `81aede4e6165`  |
| 1892   | Layout 1             | `81aede4e6165`  |
| 1886   | Layout 1             | `81aede4e6165`  |
| 1881   | Layout 1             | `81aede4e6165`  |
| 1871   | Layout 1             | `81aede4e6165`  |
| 1866   | Layout 1             | `81aede4e6165`  |
| 1862   | Layout 1             | `81aede4e6165`  |
| 1854   | Layout 1             | `81aede4e6165`  |
| 1846   | Layout 1             | `81aede4e6165`  |
| 1838   | Layout 1             | `81aede4e6165`  |
| 1832   | Layout 1             | `81aede4e6165`  |
| 1826   | Layout 1             | `81aede4e6165`  |
| 1822   | Layout 1             | `81aede4e6165`  |
| 1818   | Layout 1             | `81aede4e6165`  |
| 1804   | Layout 1             | `81aede4e6165`  |
| 1794   | Layout 1             | `81aede4e6165`  |
| 1790   | Layout 1             | `81aede4e6165`  |
| 1784   | Layout 1             | `81aede4e6165`  |
| 1774   | Layout 1             | `81aede4e6165`  |
| 1771   | Layout 1             | `81aede4e6165`  |
| 1762   | Layout 1             | `81aede4e6165`  |
| 1759   | Layout 1             | `81aede4e6165`  |
| 1754   | Layout 1             | `81aede4e6165`  |
| 1749   | Layout 1             | `81aede4e6165`  |
| 1743   | Layout 1             | `81aede4e6165`  |
| 1737   | Layout 1             | `81aede4e6165`  |
| 1731   | Layout 1             | `81aede4e6165`  |
| 1725   | Layout 1             | `81aede4e6165`  |
| 1717   | Layout 1             | `81aede4e6165`  |
| 1710   | Layout 1             | `81aede4e6165`  |
| 1704   | Layout 1             | `81aede4e6165`  |
| 1698   | Layout 1             | `81aede4e6165`  |
| 1690   | Layout 1             | `81aede4e6165`  |
| 1685   | Layout 1             | `81aede4e6165`  |
| 1680   | Layout 1             | `81aede4e6165`  |
| 1674   | Layout 1             | `81aede4e6165`  |
| 1668   | Layout 1             | `81aede4e6165`  |
| 1659   | Layout 1             | `81aede4e6165`  |
| 1649   | Layout 1             | `81aede4e6165`  |
| 1642   | Layout 1             | `81aede4e6165`  |
| 1636   | Layout 1             | `81aede4e6165`  |
| 1628   | Layout 1             | `81aede4e6165`  |
| 1622   | Layout 1             | `81aede4e6165`  |
| 1614   | Layout 1             | `81aede4e6165`  |
| 1608   | Layout 1             | `81aede4e6165`  |
| 1602   | Layout 1             | `81aede4e6165`  |
| 1598   | Layout 1             | `81aede4e6165`  |
| 1594   | Layout 1             | `81aede4e6165`  |
| 1590   | Layout 1             | `81aede4e6165`  |
| 1587   | Layout 1             | `81aede4e6165`  |
| 1584   | Layout 1             | `81aede4e6165`  |
| 1579   | Layout 1             | `81aede4e6165`  |
| 1572   | Layout 1             | `81aede4e6165`  |
| 1565   | Layout 1             | `81aede4e6165`  |
| 1559   | Layout 1             | `81aede4e6165`  |
| 1554   | Layout 1             | `81aede4e6165`  |
| 1547   | Layout 1             | `81aede4e6165`  |
| 1537   | Layout 1             | `81aede4e6165`  |
| 1529   | Layout 1             | `81aede4e6165`  |
| 1524   | Layout 1             | `81aede4e6165`  |
| 1519   | Layout 1             | `81aede4e6165`  |
| 1509   | Layout 1             | `81aede4e6165`  |
| 1506   | Layout 1             | `81aede4e6165`  |
| 1504   | Layout 1             | `81aede4e6165`  |
| 1500   | Layout 1             | `81aede4e6165`  |
| 1493   | Layout 1             | `81aede4e6165`  |
| 1489   | Layout 1             | `81aede4e6165`  |
| 1485   | Layout 1             | `81aede4e6165`  |
| 1481   | Layout 1             | `81aede4e6165`  |
| 1474   | Layout 1             | `81aede4e6165`  |
| 1466   | Layout 1             | `81aede4e6165`  |
| 1462   | Layout 1             | `81aede4e6165`  |
| 1459   | Layout 1             | `81aede4e6165`  |
| 1453   | Layout 1             | `81aede4e6165`  |
| 1450   | Layout 1             | `81aede4e6165`  |
| 1445   | Layout 1             | `81aede4e6165`  |
| 1439   | Layout 1             | `81aede4e6165`  |
| 1433   | Layout 1             | `81aede4e6165`  |
| 1430   | Layout 1             | `81aede4e6165`  |
| 1426   | Layout 1             | `81aede4e6165`  |
| 1421   | Layout 1             | `81aede4e6165`  |
| 1417   | Layout 1             | `81aede4e6165`  |
| 1416   | Layout 1             | `81aede4e6165`  |
| 1409   | Layout 1             | `81aede4e6165`  |
| 1405   | Layout 1             | `81aede4e6165`  |
| 1401   | Layout 1             | `81aede4e6165`  |
| 1396   | Layout 1             | `81aede4e6165`  |
| 1391   | Layout 1             | `81aede4e6165`  |
| 1390   | Layout 1             | `81aede4e6165`  |
| 1386   | Layout 1             | `81aede4e6165`  |
| 1381   | Layout 1             | `81aede4e6165`  |
| 1379   | Layout 1             | `81aede4e6165`  |
| 1372   | Layout 1             | `81aede4e6165`  |
| 1366   | Layout 1             | `81aede4e6165`  |
| 1364   | Layout 1             | `81aede4e6165`  |
| 1363   | Layout 1             | `81aede4e6165`  |
| 1360   | Layout 1             | `81aede4e6165`  |
| 1358   | Layout 1             | `81aede4e6165`  |
| 1355   | Layout 1             | `81aede4e6165`  |
| 1351   | Layout 1             | `81aede4e6165`  |
| 1348   | Layout 1             | `81aede4e6165`  |
| 1346   | Layout 1             | `81aede4e6165`  |
| 1341   | No documented layout | `81aede4e6165`  |
| 1340   | No documented layout | `81aede4e6165`  |
| 1338   | No documented layout | `81aede4e6165`  |
| 1335   | No documented layout | `81aede4e6165`  |
| 1333   | No documented layout | `81aede4e6165`  |
| 1329   | No documented layout | `81aede4e6165`  |
| 1327   | No documented layout | `81aede4e6165`  |
| 1324   | No documented layout | `81aede4e6165`  |
| 1321   | No documented layout | `81aede4e6165`  |
| 1319   | No documented layout | `81aede4e6165`  |
| 1318   | No documented layout | `81aede4e6165`  |
| 1316   | No documented layout | `81aede4e6165`  |
| 1313   | No documented layout | `81aede4e6165`  |
| 1311   | No documented layout | `81aede4e6165`  |
| 1309   | No documented layout | `81aede4e6165`  |
| 1304   | No documented layout | `81aede4e6165`  |
| 1292   | No documented layout | `81aede4e6165`  |
| 1286   | No documented layout | `81aede4e6165`  |
| 1280   | No file              | `81aede4e6165`  |
| 1276   | No file              | `81aede4e6165`  |
| 1267   | No file              | `81aede4e6165`  |
| 1261   | No file              | `81aede4e6165`  |
| 1256   | No file              | `81aede4e6165`  |
| 1250   | No file              | `81aede4e6165`  |
| 1246   | No file              | `81aede4e6165`  |
| 1239   | No file              | `81aede4e6165`  |
| 1230   | No file              | `81aede4e6165`  |
| 1226   | No file              | `81aede4e6165`  |
| 1220   | No file              | `81aede4e6165`  |
| 1217   | No file              | `81aede4e6165`  |
| 1211   | No file              | `81aede4e6165`  |
| 1210   | No file              | `81aede4e6165`  |
| 1208   | No file              | `81aede4e6165`  |
| 1203   | No file              | `81aede4e6165`  |
| 1197   | No file              | `81aede4e6165`  |
| 1194   | No file              | `81aede4e6165`  |
| 1192   | No file              | `81aede4e6165`  |
| 1187   | No file              | `81aede4e6165`  |
| 1183   | No file              | `81aede4e6165`  |
| 1177   | No file              | `81aede4e6165`  |
| 1173   | No file              | `81aede4e6165`  |
| 1167   | No file              | `81aede4e6165`  |
| 1164   | No file              | `81aede4e6165`  |
| 1156   | No file              | `81aede4e6165`  |
| 1149   | No file              | `81aede4e6165`  |
| 1144   | No file              | `81aede4e6165`  |
| 1137   | No file              | `81aede4e6165`  |
| 1132   | No file              | `81aede4e6165`  |
| 1127   | No file              | `81aede4e6165`  |
| 1122   | No file              | `81aede4e6165`  |
| 1118   | No file              | `81aede4e6165`  |
| 1114   | No file              | `81aede4e6165`  |
| 1109   | No file              | `81aede4e6165`  |
| 1102   | No file              | `81aede4e6165`  |
| 1096   | No file              | `81aede4e6165`  |
| 1088   | No file              | `81aede4e6165`  |
| 1081   | No file              | `81aede4e6165`  |
| 1076   | No file              | `81aede4e6165`  |
| 1069   | No file              | `81aede4e6165`  |
| 1064   | No file              | `81aede4e6165`  |
| 1058   | No file              | `81aede4e6165`  |
| 1051   | No file              | `81aede4e6165`  |
| 1044   | No file              | `81aede4e6165`  |
| 1036   | No file              | `81aede4e6165`  |
| 1026   | No file              | `81aede4e6165`  |
| 1016   | No file              | `81aede4e6165`  |
| 1009   | No file              | `81aede4e6165`  |
| 1005   | No file              | `81aede4e6165`  |
| 1000   | No file              | `81aede4e6165`  |
| 998    | No file              | `81aede4e6165`  |
| 990    | No file              | `81aede4e6165`  |
| 979    | No file              | `81aede4e6165`  |
| 972    | No file              | `81aede4e6165`  |
| 963    | No file              | `81aede4e6165`  |
| 955    | No file              | `81aede4e6165`  |
| 946    | No file              | `81aede4e6165`  |
| 938    | No file              | `81aede4e6165`  |
| 927    | No file              | `81aede4e6165`  |
| 911    | No file              | `81aede4e6165`  |
| 904    | No file              | `81aede4e6165`  |
| 899    | No file              | `81aede4e6165`  |
| 894    | No file              | `81aede4e6165`  |
| 885    | No file              | `81aede4e6165`  |
| 879    | No file              | `81aede4e6165`  |
| 872    | No file              | `81aede4e6165`  |
| 864    | No file              | `81aede4e6165`  |
| 855    | No file              | `81aede4e6165`  |
| 853    | No file              | `81aede4e6165`  |
| 845    | No file              | `81aede4e6165`  |
| 837    | No file              | `81aede4e6165`  |
| 829    | No file              | `81aede4e6165`  |
| 822    | No file              | `81aede4e6165`  |
| 814    | No file              | `81aede4e6165`  |
| 805    | No file              | `81aede4e6165`  |
| 794    | No file              | `81aede4e6165`  |
| 787    | No file              | `81aede4e6165`  |
| 780    | No file              | `81aede4e6165`  |
| 771    | No file              | `81aede4e6165`  |
| 760    | No file              | `81aede4e6165`  |
| 748    | No file              | `81aede4e6165`  |
| 741    | No file              | `81aede4e6165`  |
| 736    | No file              | `81aede4e6165`  |
| 731    | No file              | `81aede4e6165`  |
| 723    | No file              | `81aede4e6165`  |
| 711    | No file              | `81aede4e6165`  |
| 707    | No file              | `81aede4e6165`  |
| 697    | No file              | `81aede4e6165`  |
| 689    | No file              | `81aede4e6165`  |
| 683    | No file              | `81aede4e6165`  |
| 678    | No file              | `81aede4e6165`  |
| 670    | No file              | `81aede4e6165`  |
| 661    | No file              | `81aede4e6165`  |
| 656    | No file              | `81aede4e6165`  |
| 652    | No file              | `81aede4e6165`  |
| 643    | No file              | `81aede4e6165`  |
| 637    | No file              | `81aede4e6165`  |
| 630    | No file              | `81aede4e6165`  |
| 627    | No file              | `81aede4e6165`  |
| 621    | No file              | `81aede4e6165`  |
| 617    | No file              | `81aede4e6165`  |
| 615    | No file              | `81aede4e6165`  |
| 606    | No file              | `81aede4e6165`  |
| 599    | No file              | `81aede4e6165`  |
| 592    | No file              | `81aede4e6165`  |
| 586    | No file              | `81aede4e6165`  |
| 577    | No file              | `81aede4e6165`  |
| 569    | No file              | `81aede4e6165`  |
| 561    | No file              | `81aede4e6165`  |
| 554    | No file              | `81aede4e6165`  |
| 542    | No file              | `81aede4e6165`  |
| 532    | No file              | `81aede4e6165`  |
| 531    | No file              | `81aede4e6165`  |
| 526    | No file              | `81aede4e6165`  |
| 521    | No file              | `81aede4e6165`  |
| 517    | No file              | `81aede4e6165`  |
| 510    | No file              | `81aede4e6165`  |
| 508    | No file              | `81aede4e6165`  |
| 504    | No file              | `81aede4e6165`  |
| 497    | No file              | `81aede4e6165`  |
| 491    | No file              | `81aede4e6165`  |
| 485    | No file              | `81aede4e6165`  |
| 478    | No file              | `81aede4e6165`  |
| 472    | No file              | `81aede4e6165`  |
| 466    | No file              | `81aede4e6165`  |
| 457    | No file              | `81aede4e6165`  |
| 452    | No file              | `81aede4e6165`  |
| 449    | No file              | `81aede4e6165`  |
| 435    | No file              | `81aede4e6165`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                       |
| --------------------- | -------- | ------------------------------------------ |
| `languagedata_en.loc` | Optional | NPC names (6), confession replies (54)     |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `npc_id`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset  | Type                   | Field   | Notes                                     |
| ------- | ---------------------- | ------- | ----------------------------------------- |
| `+0x00` | u32                    | count   | Number of dialogue records (observed: 24) |
| `+0x04` | Dialogue Record[count] | records | See Dialogue Record                       |

### Dialogue Record (variable: 20 bytes + text)

| Offset      | Type   | Field           | Notes                                                                                                                        |
| ----------- | ------ | --------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`     | u32    | npc_id          | NPC key                                                                                                                      |
| `+0x04`     | u32    | unknown_02      | Observed: 70 for 23 records, 35 for NPC 43408. Not the LOC type.                                                             |
| `+0x08`     | str16  | text            | Korean confession reply; the count is the number of visible UTF-16 code units                                                |
| `text+0x00` | u16[2] | unknown_tail_00 | Two trailing code units after `text`; observed values include `00 00 00 00`, `FF FF FF FF`, `00 00 41 DF`, and `00 00 3D E6` |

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
| `+0x08` | u16  | data_size   | Byte count after the leading `npc_id`                                     |
| `+0x0A` | u16  | unknown_08  | Observed: 0                                                               |

## Layout 1

`npc_id` is a u16, and `data_offset` points 2 bytes past the record start.

### Dialogue Record (variable: 18 bytes + text)

| Offset      | Type   | Field           | Notes                                                                                                                        |
| ----------- | ------ | --------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`     | u16    | npc_id | |
| `+0x02`     | u32    | unknown_02 | |
| `+0x06`     | str16  | text | |
| `text+0x00` | u16[2] | unknown_tail_00 | |

### Offset Record (10 bytes)

| Offset  | Type | Field       | Notes                                                                     |
| ------- | ---- | ----------- | ------------------------------------------------------------------------- |
| `+0x00` | u16  | npc_id | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u16  | data_size | |
| `+0x08` | u16  | unknown_08 | |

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

### Dialogue Tail Bytes

The two trailing UTF-16 code units after dialogue text (`unknown_tail_00`) carry values including `FF FF FF FF` and non-zero pairs; their purpose is unknown.

## In-Game Checks

### Confession Amity for `unknown_02`

Needs NPC (all):

- [Luwensley](https://bdocodex.com/us/npc/43408/)
- [Crio](https://bdocodex.com/us/npc/40012/)

`unknown_02` is 70 for 23 records and 35 for Luwensley (43408); earlier versions of this doc called it `unknown_param`. The gift window and dialog Lua read the reply text but have no getter for this value. Note the lowest Amity at which the Confess button works for each NPC, and the Amity change after the confession. If Luwensley accepts a confession from about half the Amity Crio needs, or the change after it is half as large, `unknown_02` is an Amity value for the confession; the same numbers for both NPCs rule that out.
