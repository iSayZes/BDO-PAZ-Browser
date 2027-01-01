# `instancedungeonpc.dbss` Format

## Purpose

The base stats a class has inside an instance dungeon: attack dice,
accuracy, evasion and damage reduction for melee, ranged and magic attacks.
Companion `instancedungeonpcoffset.dbss` lists where the stats of each class
sit. The last client with the files is 2907.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes | Records                       | Row bytes               |
| ------ | -------------- | ------------------------------ | ----- | ----------------------------- | ----------------------- |
| 2      | 1346 and later | `instancedungeonpc.dbss`       | 4,500 | 96 Attack, 96 Defense, 32 Row | 22 to 26, 24 on average |
| 2      | 1346 and later | `instancedungeonpcoffset.dbss` | 292   | 32 Offset Row                 | 9                       |
| 1      | 1276 to 1341   | `instancedungeonpc.dbss`       | 4,468 | 96 Attack, 96 Defense, 32 Row | 22 to 26, 24 on average |
| 1      | 1276 to 1341   | `instancedungeonpcoffset.dbss` | 292   | 32 Offset Row                 | 9                       |

| Layout | File                           | Known            | Unknown    |
| ------ | ------------------------------ | ---------------- | ---------- |
| 2      | `instancedungeonpc.dbss`       | 4,500 B (100.0%) | 0 B (0.0%) |
| 2      | `instancedungeonpcoffset.dbss` | 292 B (100.0%)   | 0 B (0.0%) |
| 1      | `instancedungeonpc.dbss`       | 4,468 B (100.0%) | 0 B (0.0%) |
| 1      | `instancedungeonpcoffset.dbss` | 292 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `4d215654c34a`  |
| 3561   | No file  | `4d215654c34a`  |
| 3537   | No file  | `4d215654c34a`  |
| 3483   | No file  | `4d215654c34a`  |
| 3482   | No file  | `4d215654c34a`  |
| 3474   | No file  | `4d215654c34a`  |
| 3473   | No file  | `4d215654c34a`  |
| 3464   | No file  | `4d215654c34a`  |
| 3458   | No file  | `4d215654c34a`  |
| 3454   | No file  | `4d215654c34a`  |
| 3444   | No file  | `4d215654c34a`  |
| 3435   | No file  | `4d215654c34a`  |
| 3426   | No file  | `4d215654c34a`  |
| 3418   | No file  | `4d215654c34a`  |
| 3412   | No file  | `4d215654c34a`  |
| 3402   | No file  | `4d215654c34a`  |
| 3396   | No file  | `4d215654c34a`  |
| 3387   | No file  | `4d215654c34a`  |
| 3381   | No file  | `4d215654c34a`  |
| 3373   | No file  | `4d215654c34a`  |
| 3364   | No file  | `4d215654c34a`  |
| 3356   | No file  | `4d215654c34a`  |
| 3349   | No file  | `4d215654c34a`  |
| 3342   | No file  | `4d215654c34a`  |
| 3335   | No file  | `4d215654c34a`  |
| 3326   | No file  | `4d215654c34a`  |
| 3321   | No file  | `4d215654c34a`  |
| 3314   | No file  | `4d215654c34a`  |
| 3303   | No file  | `4d215654c34a`  |
| 3302   | No file  | `4d215654c34a`  |
| 3293   | No file  | `4d215654c34a`  |
| 3283   | No file  | `4d215654c34a`  |
| 3275   | No file  | `4d215654c34a`  |
| 3267   | No file  | `4d215654c34a`  |
| 3258   | No file  | `4d215654c34a`  |
| 3251   | No file  | `4d215654c34a`  |
| 3242   | No file  | `4d215654c34a`  |
| 3235   | No file  | `4d215654c34a`  |
| 3229   | No file  | `4d215654c34a`  |
| 3212   | No file  | `4d215654c34a`  |
| 3203   | No file  | `4d215654c34a`  |
| 3193   | No file  | `4d215654c34a`  |
| 3186   | No file  | `4d215654c34a`  |
| 3177   | No file  | `4d215654c34a`  |
| 3169   | No file  | `4d215654c34a`  |
| 3158   | No file  | `4d215654c34a`  |
| 3151   | No file  | `4d215654c34a`  |
| 3144   | No file  | `4d215654c34a`  |
| 3133   | No file  | `4d215654c34a`  |
| 3125   | No file  | `4d215654c34a`  |
| 3118   | No file  | `4d215654c34a`  |
| 3111   | No file  | `4d215654c34a`  |
| 3103   | No file  | `4d215654c34a`  |
| 3095   | No file  | `4d215654c34a`  |
| 3086   | No file  | `4d215654c34a`  |
| 3072   | No file  | `4d215654c34a`  |
| 3062   | No file  | `4d215654c34a`  |
| 3052   | No file  | `4d215654c34a`  |
| 3045   | No file  | `4d215654c34a`  |
| 3037   | No file  | `4d215654c34a`  |
| 3030   | No file  | `4d215654c34a`  |
| 3021   | No file  | `4d215654c34a`  |
| 3012   | No file  | `4d215654c34a`  |
| 3002   | No file  | `4d215654c34a`  |
| 2995   | No file  | `4d215654c34a`  |
| 2987   | No file  | `4d215654c34a`  |
| 2978   | No file  | `4d215654c34a`  |
| 2970   | No file  | `4d215654c34a`  |
| 2959   | No file  | `4d215654c34a`  |
| 2951   | No file  | `4d215654c34a`  |
| 2942   | No file  | `4d215654c34a`  |
| 2935   | No file  | `4d215654c34a`  |
| 2932   | No file  | `4d215654c34a`  |
| 2923   | No file  | `4d215654c34a`  |
| 2919   | No file  | `4d215654c34a`  |
| 2907   | Layout 2 | `4d215654c34a`  |
| 2900   | Layout 2 | `4d215654c34a`  |
| 2891   | Layout 2 | `4d215654c34a`  |
| 2882   | Layout 2 | `4d215654c34a`  |
| 2872   | Layout 2 | `4d215654c34a`  |
| 2863   | Layout 2 | `4d215654c34a`  |
| 2855   | Layout 2 | `4d215654c34a`  |
| 2849   | Layout 2 | `4d215654c34a`  |
| 2844   | Layout 2 | `4d215654c34a`  |
| 2834   | Layout 2 | `4d215654c34a`  |
| 2825   | Layout 2 | `4d215654c34a`  |
| 2819   | Layout 2 | `4d215654c34a`  |
| 2811   | Layout 2 | `4d215654c34a`  |
| 2803   | Layout 2 | `4d215654c34a`  |
| 2794   | Layout 2 | `4d215654c34a`  |
| 2783   | Layout 2 | `4d215654c34a`  |
| 2774   | Layout 2 | `4d215654c34a`  |
| 2765   | Layout 2 | `4d215654c34a`  |
| 2756   | Layout 2 | `4d215654c34a`  |
| 2750   | Layout 2 | `4d215654c34a`  |
| 2743   | Layout 2 | `4d215654c34a`  |
| 2736   | Layout 2 | `4d215654c34a`  |
| 2726   | Layout 2 | `4d215654c34a`  |
| 2717   | Layout 2 | `4d215654c34a`  |
| 2709   | Layout 2 | `4d215654c34a`  |
| 2703   | Layout 2 | `4d215654c34a`  |
| 2695   | Layout 2 | `4d215654c34a`  |
| 2684   | Layout 2 | `4d215654c34a`  |
| 2672   | Layout 2 | `4d215654c34a`  |
| 2665   | Layout 2 | `4d215654c34a`  |
| 2657   | Layout 2 | `4d215654c34a`  |
| 2649   | Layout 2 | `4d215654c34a`  |
| 2644   | Layout 2 | `4d215654c34a`  |
| 2637   | Layout 2 | `4d215654c34a`  |
| 2629   | Layout 2 | `4d215654c34a`  |
| 2619   | Layout 2 | `4d215654c34a`  |
| 2612   | Layout 2 | `4d215654c34a`  |
| 2606   | Layout 2 | `4d215654c34a`  |
| 2602   | Layout 2 | `4d215654c34a`  |
| 2601   | Layout 2 | `4d215654c34a`  |
| 2592   | Layout 2 | `4d215654c34a`  |
| 2583   | Layout 2 | `4d215654c34a`  |
| 2575   | Layout 2 | `4d215654c34a`  |
| 2567   | Layout 2 | `4d215654c34a`  |
| 2560   | Layout 2 | `4d215654c34a`  |
| 2553   | Layout 2 | `4d215654c34a`  |
| 2545   | Layout 2 | `4d215654c34a`  |
| 2538   | Layout 2 | `4d215654c34a`  |
| 2529   | Layout 2 | `4d215654c34a`  |
| 2519   | Layout 2 | `4d215654c34a`  |
| 2513   | Layout 2 | `4d215654c34a`  |
| 2510   | Layout 2 | `4d215654c34a`  |
| 2507   | Layout 2 | `4d215654c34a`  |
| 2503   | Layout 2 | `4d215654c34a`  |
| 2498   | Layout 2 | `4d215654c34a`  |
| 2492   | Layout 2 | `4d215654c34a`  |
| 2487   | Layout 2 | `4d215654c34a`  |
| 2480   | Layout 2 | `4d215654c34a`  |
| 2474   | Layout 2 | `4d215654c34a`  |
| 2468   | Layout 2 | `4d215654c34a`  |
| 2460   | Layout 2 | `4d215654c34a`  |
| 2453   | Layout 2 | `4d215654c34a`  |
| 2444   | Layout 2 | `4d215654c34a`  |
| 2438   | Layout 2 | `4d215654c34a`  |
| 2434   | Layout 2 | `4d215654c34a`  |
| 2429   | Layout 2 | `4d215654c34a`  |
| 2421   | Layout 2 | `4d215654c34a`  |
| 2414   | Layout 2 | `4d215654c34a`  |
| 2407   | Layout 2 | `4d215654c34a`  |
| 2401   | Layout 2 | `4d215654c34a`  |
| 2397   | Layout 2 | `4d215654c34a`  |
| 2393   | Layout 2 | `4d215654c34a`  |
| 2384   | Layout 2 | `4d215654c34a`  |
| 2378   | Layout 2 | `4d215654c34a`  |
| 2372   | Layout 2 | `4d215654c34a`  |
| 2358   | Layout 2 | `4d215654c34a`  |
| 2352   | Layout 2 | `4d215654c34a`  |
| 2347   | Layout 2 | `4d215654c34a`  |
| 2343   | Layout 2 | `4d215654c34a`  |
| 2335   | Layout 2 | `4d215654c34a`  |
| 2327   | Layout 2 | `4d215654c34a`  |
| 2324   | Layout 2 | `4d215654c34a`  |
| 2319   | Layout 2 | `4d215654c34a`  |
| 2313   | Layout 2 | `4d215654c34a`  |
| 2308   | Layout 2 | `4d215654c34a`  |
| 2302   | Layout 2 | `4d215654c34a`  |
| 2295   | Layout 2 | `4d215654c34a`  |
| 2290   | Layout 2 | `4d215654c34a`  |
| 2284   | Layout 2 | `4d215654c34a`  |
| 2276   | Layout 2 | `4d215654c34a`  |
| 2269   | Layout 2 | `4d215654c34a`  |
| 2259   | Layout 2 | `4d215654c34a`  |
| 2250   | Layout 2 | `4d215654c34a`  |
| 2243   | Layout 2 | `4d215654c34a`  |
| 2235   | Layout 2 | `4d215654c34a`  |
| 2229   | Layout 2 | `4d215654c34a`  |
| 2224   | Layout 2 | `4d215654c34a`  |
| 2218   | Layout 2 | `4d215654c34a`  |
| 2215   | Layout 2 | `4d215654c34a`  |
| 2207   | Layout 2 | `4d215654c34a`  |
| 2203   | Layout 2 | `4d215654c34a`  |
| 2196   | Layout 2 | `4d215654c34a`  |
| 2192   | Layout 2 | `4d215654c34a`  |
| 2189   | Layout 2 | `4d215654c34a`  |
| 2183   | Layout 2 | `4d215654c34a`  |
| 2179   | Layout 2 | `4d215654c34a`  |
| 2171   | Layout 2 | `4d215654c34a`  |
| 2163   | Layout 2 | `4d215654c34a`  |
| 2156   | Layout 2 | `4d215654c34a`  |
| 2151   | Layout 2 | `4d215654c34a`  |
| 2147   | Layout 2 | `4d215654c34a`  |
| 2142   | Layout 2 | `4d215654c34a`  |
| 2138   | Layout 2 | `4d215654c34a`  |
| 2134   | Layout 2 | `4d215654c34a`  |
| 2130   | Layout 2 | `4d215654c34a`  |
| 2122   | Layout 2 | `4d215654c34a`  |
| 2107   | Layout 2 | `4d215654c34a`  |
| 2098   | Layout 2 | `4d215654c34a`  |
| 2089   | Layout 2 | `4d215654c34a`  |
| 2081   | Layout 2 | `4d215654c34a`  |
| 2073   | Layout 2 | `4d215654c34a`  |
| 2067   | Layout 2 | `4d215654c34a`  |
| 2063   | Layout 2 | `4d215654c34a`  |
| 2059   | Layout 2 | `4d215654c34a`  |
| 2052   | Layout 2 | `4d215654c34a`  |
| 2044   | Layout 2 | `4d215654c34a`  |
| 2039   | Layout 2 | `4d215654c34a`  |
| 2032   | Layout 2 | `4d215654c34a`  |
| 2025   | Layout 2 | `4d215654c34a`  |
| 2011   | Layout 2 | `4d215654c34a`  |
| 2005   | Layout 2 | `4d215654c34a`  |
| 2000   | Layout 2 | `4d215654c34a`  |
| 1996   | Layout 2 | `4d215654c34a`  |
| 1991   | Layout 2 | `4d215654c34a`  |
| 1985   | Layout 2 | `4d215654c34a`  |
| 1980   | Layout 2 | `4d215654c34a`  |
| 1969   | Layout 2 | `4d215654c34a`  |
| 1964   | Layout 2 | `4d215654c34a`  |
| 1958   | Layout 2 | `4d215654c34a`  |
| 1950   | Layout 2 | `4d215654c34a`  |
| 1945   | Layout 2 | `4d215654c34a`  |
| 1937   | Layout 2 | `4d215654c34a`  |
| 1933   | Layout 2 | `4d215654c34a`  |
| 1927   | Layout 2 | `4d215654c34a`  |
| 1921   | Layout 2 | `4d215654c34a`  |
| 1914   | Layout 2 | `4d215654c34a`  |
| 1908   | Layout 2 | `4d215654c34a`  |
| 1897   | Layout 2 | `4d215654c34a`  |
| 1892   | Layout 2 | `4d215654c34a`  |
| 1886   | Layout 2 | `4d215654c34a`  |
| 1881   | Layout 2 | `4d215654c34a`  |
| 1871   | Layout 2 | `4d215654c34a`  |
| 1866   | Layout 2 | `4d215654c34a`  |
| 1862   | Layout 2 | `4d215654c34a`  |
| 1854   | Layout 2 | `4d215654c34a`  |
| 1846   | Layout 2 | `4d215654c34a`  |
| 1838   | Layout 2 | `4d215654c34a`  |
| 1832   | Layout 2 | `4d215654c34a`  |
| 1826   | Layout 2 | `4d215654c34a`  |
| 1822   | Layout 2 | `4d215654c34a`  |
| 1818   | Layout 2 | `4d215654c34a`  |
| 1804   | Layout 2 | `4d215654c34a`  |
| 1794   | Layout 2 | `4d215654c34a`  |
| 1790   | Layout 2 | `4d215654c34a`  |
| 1784   | Layout 2 | `4d215654c34a`  |
| 1774   | Layout 2 | `4d215654c34a`  |
| 1771   | Layout 2 | `4d215654c34a`  |
| 1762   | Layout 2 | `4d215654c34a`  |
| 1759   | Layout 2 | `4d215654c34a`  |
| 1754   | Layout 2 | `4d215654c34a`  |
| 1749   | Layout 2 | `4d215654c34a`  |
| 1743   | Layout 2 | `4d215654c34a`  |
| 1737   | Layout 2 | `4d215654c34a`  |
| 1731   | Layout 2 | `4d215654c34a`  |
| 1725   | Layout 2 | `4d215654c34a`  |
| 1717   | Layout 2 | `4d215654c34a`  |
| 1710   | Layout 2 | `4d215654c34a`  |
| 1704   | Layout 2 | `4d215654c34a`  |
| 1698   | Layout 2 | `4d215654c34a`  |
| 1690   | Layout 2 | `4d215654c34a`  |
| 1685   | Layout 2 | `4d215654c34a`  |
| 1680   | Layout 2 | `4d215654c34a`  |
| 1674   | Layout 2 | `4d215654c34a`  |
| 1668   | Layout 2 | `4d215654c34a`  |
| 1659   | Layout 2 | `4d215654c34a`  |
| 1649   | Layout 2 | `4d215654c34a`  |
| 1642   | Layout 2 | `4d215654c34a`  |
| 1636   | Layout 2 | `4d215654c34a`  |
| 1628   | Layout 2 | `4d215654c34a`  |
| 1622   | Layout 2 | `4d215654c34a`  |
| 1614   | Layout 2 | `4d215654c34a`  |
| 1608   | Layout 2 | `4d215654c34a`  |
| 1602   | Layout 2 | `4d215654c34a`  |
| 1598   | Layout 2 | `4d215654c34a`  |
| 1594   | Layout 2 | `4d215654c34a`  |
| 1590   | Layout 2 | `4d215654c34a`  |
| 1587   | Layout 2 | `4d215654c34a`  |
| 1584   | Layout 2 | `4d215654c34a`  |
| 1579   | Layout 2 | `4d215654c34a`  |
| 1572   | Layout 2 | `4d215654c34a`  |
| 1565   | Layout 2 | `4d215654c34a`  |
| 1559   | Layout 2 | `4d215654c34a`  |
| 1554   | Layout 2 | `4d215654c34a`  |
| 1547   | Layout 2 | `4d215654c34a`  |
| 1537   | Layout 2 | `4d215654c34a`  |
| 1529   | Layout 2 | `4d215654c34a`  |
| 1524   | Layout 2 | `4d215654c34a`  |
| 1519   | Layout 2 | `4d215654c34a`  |
| 1509   | Layout 2 | `4d215654c34a`  |
| 1506   | Layout 2 | `4d215654c34a`  |
| 1504   | Layout 2 | `4d215654c34a`  |
| 1500   | Layout 2 | `4d215654c34a`  |
| 1493   | Layout 2 | `4d215654c34a`  |
| 1489   | Layout 2 | `4d215654c34a`  |
| 1485   | Layout 2 | `4d215654c34a`  |
| 1481   | Layout 2 | `4d215654c34a`  |
| 1474   | Layout 2 | `4d215654c34a`  |
| 1466   | Layout 2 | `4d215654c34a`  |
| 1462   | Layout 2 | `4d215654c34a`  |
| 1459   | Layout 2 | `4d215654c34a`  |
| 1453   | Layout 2 | `4d215654c34a`  |
| 1450   | Layout 2 | `4d215654c34a`  |
| 1445   | Layout 2 | `4d215654c34a`  |
| 1439   | Layout 2 | `4d215654c34a`  |
| 1433   | Layout 2 | `4d215654c34a`  |
| 1430   | Layout 2 | `4d215654c34a`  |
| 1426   | Layout 2 | `4d215654c34a`  |
| 1421   | Layout 2 | `4d215654c34a`  |
| 1417   | Layout 2 | `4d215654c34a`  |
| 1416   | Layout 2 | `4d215654c34a`  |
| 1409   | Layout 2 | `4d215654c34a`  |
| 1405   | Layout 2 | `4d215654c34a`  |
| 1401   | Layout 2 | `4d215654c34a`  |
| 1396   | Layout 2 | `4d215654c34a`  |
| 1391   | Layout 2 | `4d215654c34a`  |
| 1390   | Layout 2 | `4d215654c34a`  |
| 1386   | Layout 2 | `4d215654c34a`  |
| 1381   | Layout 2 | `4d215654c34a`  |
| 1379   | Layout 2 | `4d215654c34a`  |
| 1372   | Layout 2 | `4d215654c34a`  |
| 1366   | Layout 2 | `4d215654c34a`  |
| 1364   | Layout 2 | `4d215654c34a`  |
| 1363   | Layout 2 | `4d215654c34a`  |
| 1360   | Layout 2 | `4d215654c34a`  |
| 1358   | Layout 2 | `4d215654c34a`  |
| 1355   | Layout 2 | `4d215654c34a`  |
| 1351   | Layout 2 | `4d215654c34a`  |
| 1348   | Layout 2 | `4d215654c34a`  |
| 1346   | Layout 2 | `4d215654c34a`  |
| 1341   | Layout 1 | `4d215654c34a`  |
| 1340   | Layout 1 | `4d215654c34a`  |
| 1338   | Layout 1 | `4d215654c34a`  |
| 1335   | Layout 1 | `4d215654c34a`  |
| 1333   | Layout 1 | `4d215654c34a`  |
| 1329   | Layout 1 | `4d215654c34a`  |
| 1327   | Layout 1 | `4d215654c34a`  |
| 1324   | Layout 1 | `4d215654c34a`  |
| 1321   | Layout 1 | `4d215654c34a`  |
| 1319   | Layout 1 | `4d215654c34a`  |
| 1318   | Layout 1 | `4d215654c34a`  |
| 1316   | Layout 1 | `4d215654c34a`  |
| 1313   | Layout 1 | `4d215654c34a`  |
| 1311   | Layout 1 | `4d215654c34a`  |
| 1309   | Layout 1 | `4d215654c34a`  |
| 1304   | Layout 1 | `4d215654c34a`  |
| 1292   | Layout 1 | `4d215654c34a`  |
| 1286   | Layout 1 | `4d215654c34a`  |
| 1280   | Layout 1 | `4d215654c34a`  |
| 1276   | Layout 1 | `4d215654c34a`  |
| 1267   | No file  | `4d215654c34a`  |
| 1261   | No file  | `4d215654c34a`  |
| 1256   | No file  | `4d215654c34a`  |
| 1250   | No file  | `4d215654c34a`  |
| 1246   | No file  | `4d215654c34a`  |
| 1239   | No file  | `4d215654c34a`  |
| 1230   | No file  | `4d215654c34a`  |
| 1226   | No file  | `4d215654c34a`  |
| 1220   | No file  | `4d215654c34a`  |
| 1217   | No file  | `4d215654c34a`  |
| 1211   | No file  | `4d215654c34a`  |
| 1210   | No file  | `4d215654c34a`  |
| 1208   | No file  | `4d215654c34a`  |
| 1203   | No file  | `4d215654c34a`  |
| 1197   | No file  | `4d215654c34a`  |
| 1194   | No file  | `4d215654c34a`  |
| 1192   | No file  | `4d215654c34a`  |
| 1187   | No file  | `4d215654c34a`  |
| 1183   | No file  | `4d215654c34a`  |
| 1177   | No file  | `4d215654c34a`  |
| 1173   | No file  | `4d215654c34a`  |
| 1167   | No file  | `4d215654c34a`  |
| 1164   | No file  | `4d215654c34a`  |
| 1156   | No file  | `4d215654c34a`  |
| 1149   | No file  | `4d215654c34a`  |
| 1144   | No file  | `4d215654c34a`  |
| 1137   | No file  | `4d215654c34a`  |
| 1132   | No file  | `4d215654c34a`  |
| 1127   | No file  | `4d215654c34a`  |
| 1122   | No file  | `4d215654c34a`  |
| 1118   | No file  | `4d215654c34a`  |
| 1114   | No file  | `4d215654c34a`  |
| 1109   | No file  | `4d215654c34a`  |
| 1102   | No file  | `4d215654c34a`  |
| 1096   | No file  | `4d215654c34a`  |
| 1088   | No file  | `4d215654c34a`  |
| 1081   | No file  | `4d215654c34a`  |
| 1076   | No file  | `4d215654c34a`  |
| 1069   | No file  | `4d215654c34a`  |
| 1064   | No file  | `4d215654c34a`  |
| 1058   | No file  | `4d215654c34a`  |
| 1051   | No file  | `4d215654c34a`  |
| 1044   | No file  | `4d215654c34a`  |
| 1036   | No file  | `4d215654c34a`  |
| 1026   | No file  | `4d215654c34a`  |
| 1016   | No file  | `4d215654c34a`  |
| 1009   | No file  | `4d215654c34a`  |
| 1005   | No file  | `4d215654c34a`  |
| 1000   | No file  | `4d215654c34a`  |
| 998    | No file  | `4d215654c34a`  |
| 990    | No file  | `4d215654c34a`  |
| 979    | No file  | `4d215654c34a`  |
| 972    | No file  | `4d215654c34a`  |
| 963    | No file  | `4d215654c34a`  |
| 955    | No file  | `4d215654c34a`  |
| 946    | No file  | `4d215654c34a`  |
| 938    | No file  | `4d215654c34a`  |
| 927    | No file  | `4d215654c34a`  |
| 911    | No file  | `4d215654c34a`  |
| 904    | No file  | `4d215654c34a`  |
| 899    | No file  | `4d215654c34a`  |
| 894    | No file  | `4d215654c34a`  |
| 885    | No file  | `4d215654c34a`  |
| 879    | No file  | `4d215654c34a`  |
| 872    | No file  | `4d215654c34a`  |
| 864    | No file  | `4d215654c34a`  |
| 855    | No file  | `4d215654c34a`  |
| 853    | No file  | `4d215654c34a`  |
| 845    | No file  | `4d215654c34a`  |
| 837    | No file  | `4d215654c34a`  |
| 829    | No file  | `4d215654c34a`  |
| 822    | No file  | `4d215654c34a`  |
| 814    | No file  | `4d215654c34a`  |
| 805    | No file  | `4d215654c34a`  |
| 794    | No file  | `4d215654c34a`  |
| 787    | No file  | `4d215654c34a`  |
| 780    | No file  | `4d215654c34a`  |
| 771    | No file  | `4d215654c34a`  |
| 760    | No file  | `4d215654c34a`  |
| 748    | No file  | `4d215654c34a`  |
| 741    | No file  | `4d215654c34a`  |
| 736    | No file  | `4d215654c34a`  |
| 731    | No file  | `4d215654c34a`  |
| 723    | No file  | `4d215654c34a`  |
| 711    | No file  | `4d215654c34a`  |
| 707    | No file  | `4d215654c34a`  |
| 697    | No file  | `4d215654c34a`  |
| 689    | No file  | `4d215654c34a`  |
| 683    | No file  | `4d215654c34a`  |
| 678    | No file  | `4d215654c34a`  |
| 670    | No file  | `4d215654c34a`  |
| 661    | No file  | `4d215654c34a`  |
| 656    | No file  | `4d215654c34a`  |
| 652    | No file  | `4d215654c34a`  |
| 643    | No file  | `4d215654c34a`  |
| 637    | No file  | `4d215654c34a`  |
| 630    | No file  | `4d215654c34a`  |
| 627    | No file  | `4d215654c34a`  |
| 621    | No file  | `4d215654c34a`  |
| 617    | No file  | `4d215654c34a`  |
| 615    | No file  | `4d215654c34a`  |
| 606    | No file  | `4d215654c34a`  |
| 599    | No file  | `4d215654c34a`  |
| 592    | No file  | `4d215654c34a`  |
| 586    | No file  | `4d215654c34a`  |
| 577    | No file  | `4d215654c34a`  |
| 569    | No file  | `4d215654c34a`  |
| 561    | No file  | `4d215654c34a`  |
| 554    | No file  | `4d215654c34a`  |
| 542    | No file  | `4d215654c34a`  |
| 532    | No file  | `4d215654c34a`  |
| 531    | No file  | `4d215654c34a`  |
| 526    | No file  | `4d215654c34a`  |
| 521    | No file  | `4d215654c34a`  |
| 517    | No file  | `4d215654c34a`  |
| 510    | No file  | `4d215654c34a`  |
| 508    | No file  | `4d215654c34a`  |
| 504    | No file  | `4d215654c34a`  |
| 497    | No file  | `4d215654c34a`  |
| 491    | No file  | `4d215654c34a`  |
| 485    | No file  | `4d215654c34a`  |
| 478    | No file  | `4d215654c34a`  |
| 472    | No file  | `4d215654c34a`  |
| 466    | No file  | `4d215654c34a`  |
| 457    | No file  | `4d215654c34a`  |
| 452    | No file  | `4d215654c34a`  |
| 449    | No file  | `4d215654c34a`  |
| 435    | No file  | `4d215654c34a`  |

<!-- versions:end -->

## Companion Files

| File | Required | Role |
| ---- | -------- | ---- |
| `instancedungeonpcoffset.dbss` | Optional | Class type, offset and size of each row. The only place a Layout 1 row has its class |
| `languagedata_en.loc` | Optional | Class names (type 21) |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | count | Number of rows, `32` |
| `+0x04` | Row[count] | rows | See Row |

### Row (variable: 69 bytes + texts)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | class_type | Row key, `0` to `31` |
| `+0x01` | u32 | hp | `0` on every row (client 1784) |
| `+0x05` | u32 | mp | `0` on every row (client 1784) |
| `+0x09` | u32 | hp_regen | `0` on every row (client 1784) |
| `+0x0D` | u32 | mp_regen | `0` on every row (client 1784) |
| `+0x11` | Attack[3] | attacks | Melee, ranged, magic. See Attack |
| `attacks+0x00` | Defense[3] | defenses | Melee, ranged, magic. See Defense |
| `attacks+0x30` | u32 | damage_rate | `1000000` on every row (client 1784): the rate of the damage dice in millionths |

The rows are in no class order, the first are 15, 14 and 13.

### Attack (variable: 12 bytes + text)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | str16 | dice | Damage dice, `2D10+30` or `1D1-1` for an attack type the class lacks |
| `dice+0x00` | f32 | accuracy | |

### Defense (16 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | f32 | evasion | |
| `+0x04` | f32 | hidden_evasion | |
| `+0x08` | f32 | damage_reduction | |
| `+0x0C` | f32 | hidden_damage_reduction | |

### `instancedungeonpcoffset.dbss`

Bare offset table into `instancedungeonpc.dbss` (no PABR magic, no trailer).

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | count | Equals the `instancedungeonpc.dbss` count |
| `+0x04` | Offset Row[count] | rows | See Offset Row |

### Offset Row (9 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | class_type | |
| `+0x01` | u32 | data_offset | Absolute offset of the row's `hp`, past its `class_type` |
| `+0x05` | u32 | data_size | From `hp` to the end of the row |

On every client with the files each index row points at the row of its key,
and the rows cover the main file.

## Layout 1

A row does not store its class. The offset file names it, and its
`data_offset` is the start of the row.

### Row (variable: 68 bytes + texts)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | hp | |
| `+0x04` | u32 | mp | |
| `+0x08` | u32 | hp_regen | |
| `+0x0C` | u32 | mp_regen | |
| `+0x10` | Attack[3] | attacks | |
| `attacks+0x00` | Defense[3] | defenses | |
| `attacks+0x30` | u32 | damage_rate | |

## Field Names

The names follow the `InstanceDungeonPcStat` sheet of the version 1784
server datasheets. Its 18 stat columns equal the file on all 32 rows. A
prefix gives the attack type, `D` melee, `R` ranged and `M` magic.

| Field | Column |
| ----- | ------ |
| class_type | `Index` |
| dice | `DDD`, `RDD`, `MDD` |
| accuracy | `DHIT`, `RHIT`, `MHIT` |
| evasion | `DDV`, `RDV`, `MDV` |
| hidden_evasion | `HDDV`, `HRDV`, `HMDV` |
| damage_reduction | `DPV`, `RPV`, `MPV` |
| hidden_damage_reduction | `HDPV`, `HRPV`, `HMPV` |

`HP`, `MP`, `HPRegen` and `MPRegen` are empty in the sheet and `0` in the
file.

`damage_rate` has no column in the sheet. I checked it in the game code of client
1784: a row starts with `1000000`, and only the loader of the character sheet
changes it, to the `VaryDD` of the `MonsterBalance` sheet. The same field is in
the older layouts of [experience.bss](../bss/experience_bss.md) and
[servantexperience.dbss](servantexperience_dbss.md), `1000000` there too.
