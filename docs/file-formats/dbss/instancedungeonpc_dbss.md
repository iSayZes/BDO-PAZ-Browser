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

| Layout | File                           | Known           | Unknown      |
| ------ | ------------------------------ | --------------- | ------------ |
| 2      | `instancedungeonpc.dbss`       | 4,372 B (97.2%) | 128 B (2.8%) |
| 2      | `instancedungeonpcoffset.dbss` | 292 B (100.0%)  | 0 B (0.0%)   |
| 1      | `instancedungeonpc.dbss`       | 4,340 B (97.1%) | 128 B (2.9%) |
| 1      | `instancedungeonpcoffset.dbss` | 292 B (100.0%)  | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | No file  | `42ee437925b2`  |
| 3537   | No file  | `42ee437925b2`  |
| 3483   | No file  | `42ee437925b2`  |
| 3482   | No file  | `42ee437925b2`  |
| 3474   | No file  | `42ee437925b2`  |
| 3473   | No file  | `42ee437925b2`  |
| 3464   | No file  | `42ee437925b2`  |
| 3458   | No file  | `42ee437925b2`  |
| 3454   | No file  | `42ee437925b2`  |
| 3444   | No file  | `42ee437925b2`  |
| 3435   | No file  | `42ee437925b2`  |
| 3426   | No file  | `42ee437925b2`  |
| 3418   | No file  | `42ee437925b2`  |
| 3412   | No file  | `42ee437925b2`  |
| 3402   | No file  | `42ee437925b2`  |
| 3396   | No file  | `42ee437925b2`  |
| 3387   | No file  | `42ee437925b2`  |
| 3381   | No file  | `42ee437925b2`  |
| 3373   | No file  | `42ee437925b2`  |
| 3364   | No file  | `42ee437925b2`  |
| 3356   | No file  | `42ee437925b2`  |
| 3349   | No file  | `42ee437925b2`  |
| 3342   | No file  | `42ee437925b2`  |
| 3335   | No file  | `42ee437925b2`  |
| 3326   | No file  | `42ee437925b2`  |
| 3321   | No file  | `42ee437925b2`  |
| 3314   | No file  | `42ee437925b2`  |
| 3303   | No file  | `42ee437925b2`  |
| 3302   | No file  | `42ee437925b2`  |
| 3293   | No file  | `42ee437925b2`  |
| 3283   | No file  | `42ee437925b2`  |
| 3275   | No file  | `42ee437925b2`  |
| 3267   | No file  | `42ee437925b2`  |
| 3258   | No file  | `42ee437925b2`  |
| 3251   | No file  | `42ee437925b2`  |
| 3242   | No file  | `42ee437925b2`  |
| 3235   | No file  | `42ee437925b2`  |
| 3229   | No file  | `42ee437925b2`  |
| 3212   | No file  | `42ee437925b2`  |
| 3203   | No file  | `42ee437925b2`  |
| 3193   | No file  | `42ee437925b2`  |
| 3186   | No file  | `42ee437925b2`  |
| 3177   | No file  | `42ee437925b2`  |
| 3169   | No file  | `42ee437925b2`  |
| 3158   | No file  | `42ee437925b2`  |
| 3151   | No file  | `42ee437925b2`  |
| 3144   | No file  | `42ee437925b2`  |
| 3133   | No file  | `42ee437925b2`  |
| 3125   | No file  | `42ee437925b2`  |
| 3118   | No file  | `42ee437925b2`  |
| 3111   | No file  | `42ee437925b2`  |
| 3103   | No file  | `42ee437925b2`  |
| 3095   | No file  | `42ee437925b2`  |
| 3086   | No file  | `42ee437925b2`  |
| 3072   | No file  | `42ee437925b2`  |
| 3062   | No file  | `42ee437925b2`  |
| 3052   | No file  | `42ee437925b2`  |
| 3045   | No file  | `42ee437925b2`  |
| 3037   | No file  | `42ee437925b2`  |
| 3030   | No file  | `42ee437925b2`  |
| 3021   | No file  | `42ee437925b2`  |
| 3012   | No file  | `42ee437925b2`  |
| 3002   | No file  | `42ee437925b2`  |
| 2995   | No file  | `42ee437925b2`  |
| 2987   | No file  | `42ee437925b2`  |
| 2978   | No file  | `42ee437925b2`  |
| 2970   | No file  | `42ee437925b2`  |
| 2959   | No file  | `42ee437925b2`  |
| 2951   | No file  | `42ee437925b2`  |
| 2942   | No file  | `42ee437925b2`  |
| 2935   | No file  | `42ee437925b2`  |
| 2932   | No file  | `42ee437925b2`  |
| 2923   | No file  | `42ee437925b2`  |
| 2919   | No file  | `42ee437925b2`  |
| 2907   | Layout 2 | `42ee437925b2`  |
| 2900   | Layout 2 | `42ee437925b2`  |
| 2891   | Layout 2 | `42ee437925b2`  |
| 2882   | Layout 2 | `42ee437925b2`  |
| 2872   | Layout 2 | `42ee437925b2`  |
| 2863   | Layout 2 | `42ee437925b2`  |
| 2855   | Layout 2 | `42ee437925b2`  |
| 2849   | Layout 2 | `42ee437925b2`  |
| 2844   | Layout 2 | `42ee437925b2`  |
| 2834   | Layout 2 | `42ee437925b2`  |
| 2825   | Layout 2 | `42ee437925b2`  |
| 2819   | Layout 2 | `42ee437925b2`  |
| 2811   | Layout 2 | `42ee437925b2`  |
| 2803   | Layout 2 | `42ee437925b2`  |
| 2794   | Layout 2 | `42ee437925b2`  |
| 2783   | Layout 2 | `42ee437925b2`  |
| 2774   | Layout 2 | `42ee437925b2`  |
| 2765   | Layout 2 | `42ee437925b2`  |
| 2756   | Layout 2 | `42ee437925b2`  |
| 2750   | Layout 2 | `42ee437925b2`  |
| 2743   | Layout 2 | `42ee437925b2`  |
| 2736   | Layout 2 | `42ee437925b2`  |
| 2726   | Layout 2 | `42ee437925b2`  |
| 2717   | Layout 2 | `42ee437925b2`  |
| 2709   | Layout 2 | `42ee437925b2`  |
| 2703   | Layout 2 | `42ee437925b2`  |
| 2695   | Layout 2 | `42ee437925b2`  |
| 2684   | Layout 2 | `42ee437925b2`  |
| 2672   | Layout 2 | `42ee437925b2`  |
| 2665   | Layout 2 | `42ee437925b2`  |
| 2657   | Layout 2 | `42ee437925b2`  |
| 2649   | Layout 2 | `42ee437925b2`  |
| 2644   | Layout 2 | `42ee437925b2`  |
| 2637   | Layout 2 | `42ee437925b2`  |
| 2629   | Layout 2 | `42ee437925b2`  |
| 2619   | Layout 2 | `42ee437925b2`  |
| 2612   | Layout 2 | `42ee437925b2`  |
| 2606   | Layout 2 | `42ee437925b2`  |
| 2602   | Layout 2 | `42ee437925b2`  |
| 2601   | Layout 2 | `42ee437925b2`  |
| 2592   | Layout 2 | `42ee437925b2`  |
| 2583   | Layout 2 | `42ee437925b2`  |
| 2575   | Layout 2 | `42ee437925b2`  |
| 2567   | Layout 2 | `42ee437925b2`  |
| 2560   | Layout 2 | `42ee437925b2`  |
| 2553   | Layout 2 | `42ee437925b2`  |
| 2545   | Layout 2 | `42ee437925b2`  |
| 2538   | Layout 2 | `42ee437925b2`  |
| 2529   | Layout 2 | `42ee437925b2`  |
| 2519   | Layout 2 | `42ee437925b2`  |
| 2513   | Layout 2 | `42ee437925b2`  |
| 2510   | Layout 2 | `42ee437925b2`  |
| 2507   | Layout 2 | `42ee437925b2`  |
| 2503   | Layout 2 | `42ee437925b2`  |
| 2498   | Layout 2 | `42ee437925b2`  |
| 2492   | Layout 2 | `42ee437925b2`  |
| 2487   | Layout 2 | `42ee437925b2`  |
| 2480   | Layout 2 | `42ee437925b2`  |
| 2474   | Layout 2 | `42ee437925b2`  |
| 2468   | Layout 2 | `42ee437925b2`  |
| 2460   | Layout 2 | `42ee437925b2`  |
| 2453   | Layout 2 | `42ee437925b2`  |
| 2444   | Layout 2 | `42ee437925b2`  |
| 2438   | Layout 2 | `42ee437925b2`  |
| 2434   | Layout 2 | `42ee437925b2`  |
| 2429   | Layout 2 | `42ee437925b2`  |
| 2421   | Layout 2 | `42ee437925b2`  |
| 2414   | Layout 2 | `42ee437925b2`  |
| 2407   | Layout 2 | `42ee437925b2`  |
| 2401   | Layout 2 | `42ee437925b2`  |
| 2397   | Layout 2 | `42ee437925b2`  |
| 2393   | Layout 2 | `42ee437925b2`  |
| 2384   | Layout 2 | `42ee437925b2`  |
| 2378   | Layout 2 | `42ee437925b2`  |
| 2372   | Layout 2 | `42ee437925b2`  |
| 2358   | Layout 2 | `42ee437925b2`  |
| 2352   | Layout 2 | `42ee437925b2`  |
| 2347   | Layout 2 | `42ee437925b2`  |
| 2343   | Layout 2 | `42ee437925b2`  |
| 2335   | Layout 2 | `42ee437925b2`  |
| 2327   | Layout 2 | `42ee437925b2`  |
| 2324   | Layout 2 | `42ee437925b2`  |
| 2319   | Layout 2 | `42ee437925b2`  |
| 2313   | Layout 2 | `42ee437925b2`  |
| 2308   | Layout 2 | `42ee437925b2`  |
| 2302   | Layout 2 | `42ee437925b2`  |
| 2295   | Layout 2 | `42ee437925b2`  |
| 2290   | Layout 2 | `42ee437925b2`  |
| 2284   | Layout 2 | `42ee437925b2`  |
| 2276   | Layout 2 | `42ee437925b2`  |
| 2269   | Layout 2 | `42ee437925b2`  |
| 2259   | Layout 2 | `42ee437925b2`  |
| 2250   | Layout 2 | `42ee437925b2`  |
| 2243   | Layout 2 | `42ee437925b2`  |
| 2235   | Layout 2 | `42ee437925b2`  |
| 2229   | Layout 2 | `42ee437925b2`  |
| 2224   | Layout 2 | `42ee437925b2`  |
| 2218   | Layout 2 | `42ee437925b2`  |
| 2215   | Layout 2 | `42ee437925b2`  |
| 2207   | Layout 2 | `42ee437925b2`  |
| 2203   | Layout 2 | `42ee437925b2`  |
| 2196   | Layout 2 | `42ee437925b2`  |
| 2192   | Layout 2 | `42ee437925b2`  |
| 2189   | Layout 2 | `42ee437925b2`  |
| 2183   | Layout 2 | `42ee437925b2`  |
| 2179   | Layout 2 | `42ee437925b2`  |
| 2171   | Layout 2 | `42ee437925b2`  |
| 2163   | Layout 2 | `42ee437925b2`  |
| 2156   | Layout 2 | `42ee437925b2`  |
| 2151   | Layout 2 | `42ee437925b2`  |
| 2147   | Layout 2 | `42ee437925b2`  |
| 2142   | Layout 2 | `42ee437925b2`  |
| 2138   | Layout 2 | `42ee437925b2`  |
| 2134   | Layout 2 | `42ee437925b2`  |
| 2130   | Layout 2 | `42ee437925b2`  |
| 2122   | Layout 2 | `42ee437925b2`  |
| 2107   | Layout 2 | `42ee437925b2`  |
| 2098   | Layout 2 | `42ee437925b2`  |
| 2089   | Layout 2 | `42ee437925b2`  |
| 2081   | Layout 2 | `42ee437925b2`  |
| 2073   | Layout 2 | `42ee437925b2`  |
| 2067   | Layout 2 | `42ee437925b2`  |
| 2063   | Layout 2 | `42ee437925b2`  |
| 2059   | Layout 2 | `42ee437925b2`  |
| 2052   | Layout 2 | `42ee437925b2`  |
| 2044   | Layout 2 | `42ee437925b2`  |
| 2039   | Layout 2 | `42ee437925b2`  |
| 2032   | Layout 2 | `42ee437925b2`  |
| 2025   | Layout 2 | `42ee437925b2`  |
| 2011   | Layout 2 | `42ee437925b2`  |
| 2005   | Layout 2 | `42ee437925b2`  |
| 2000   | Layout 2 | `42ee437925b2`  |
| 1996   | Layout 2 | `42ee437925b2`  |
| 1991   | Layout 2 | `42ee437925b2`  |
| 1985   | Layout 2 | `42ee437925b2`  |
| 1980   | Layout 2 | `42ee437925b2`  |
| 1969   | Layout 2 | `42ee437925b2`  |
| 1964   | Layout 2 | `42ee437925b2`  |
| 1958   | Layout 2 | `42ee437925b2`  |
| 1950   | Layout 2 | `42ee437925b2`  |
| 1945   | Layout 2 | `42ee437925b2`  |
| 1937   | Layout 2 | `42ee437925b2`  |
| 1933   | Layout 2 | `42ee437925b2`  |
| 1927   | Layout 2 | `42ee437925b2`  |
| 1921   | Layout 2 | `42ee437925b2`  |
| 1914   | Layout 2 | `42ee437925b2`  |
| 1908   | Layout 2 | `42ee437925b2`  |
| 1897   | Layout 2 | `42ee437925b2`  |
| 1892   | Layout 2 | `42ee437925b2`  |
| 1886   | Layout 2 | `42ee437925b2`  |
| 1881   | Layout 2 | `42ee437925b2`  |
| 1871   | Layout 2 | `42ee437925b2`  |
| 1866   | Layout 2 | `42ee437925b2`  |
| 1862   | Layout 2 | `42ee437925b2`  |
| 1854   | Layout 2 | `42ee437925b2`  |
| 1846   | Layout 2 | `42ee437925b2`  |
| 1838   | Layout 2 | `42ee437925b2`  |
| 1832   | Layout 2 | `42ee437925b2`  |
| 1826   | Layout 2 | `42ee437925b2`  |
| 1822   | Layout 2 | `42ee437925b2`  |
| 1818   | Layout 2 | `42ee437925b2`  |
| 1804   | Layout 2 | `42ee437925b2`  |
| 1794   | Layout 2 | `42ee437925b2`  |
| 1790   | Layout 2 | `42ee437925b2`  |
| 1784   | Layout 2 | `42ee437925b2`  |
| 1774   | Layout 2 | `42ee437925b2`  |
| 1771   | Layout 2 | `42ee437925b2`  |
| 1762   | Layout 2 | `42ee437925b2`  |
| 1759   | Layout 2 | `42ee437925b2`  |
| 1754   | Layout 2 | `42ee437925b2`  |
| 1749   | Layout 2 | `42ee437925b2`  |
| 1743   | Layout 2 | `42ee437925b2`  |
| 1737   | Layout 2 | `42ee437925b2`  |
| 1731   | Layout 2 | `42ee437925b2`  |
| 1725   | Layout 2 | `42ee437925b2`  |
| 1717   | Layout 2 | `42ee437925b2`  |
| 1710   | Layout 2 | `42ee437925b2`  |
| 1704   | Layout 2 | `42ee437925b2`  |
| 1698   | Layout 2 | `42ee437925b2`  |
| 1690   | Layout 2 | `42ee437925b2`  |
| 1685   | Layout 2 | `42ee437925b2`  |
| 1680   | Layout 2 | `42ee437925b2`  |
| 1674   | Layout 2 | `42ee437925b2`  |
| 1668   | Layout 2 | `42ee437925b2`  |
| 1659   | Layout 2 | `42ee437925b2`  |
| 1649   | Layout 2 | `42ee437925b2`  |
| 1642   | Layout 2 | `42ee437925b2`  |
| 1636   | Layout 2 | `42ee437925b2`  |
| 1628   | Layout 2 | `42ee437925b2`  |
| 1622   | Layout 2 | `42ee437925b2`  |
| 1614   | Layout 2 | `42ee437925b2`  |
| 1608   | Layout 2 | `42ee437925b2`  |
| 1602   | Layout 2 | `42ee437925b2`  |
| 1598   | Layout 2 | `42ee437925b2`  |
| 1594   | Layout 2 | `42ee437925b2`  |
| 1590   | Layout 2 | `42ee437925b2`  |
| 1587   | Layout 2 | `42ee437925b2`  |
| 1584   | Layout 2 | `42ee437925b2`  |
| 1579   | Layout 2 | `42ee437925b2`  |
| 1572   | Layout 2 | `42ee437925b2`  |
| 1565   | Layout 2 | `42ee437925b2`  |
| 1559   | Layout 2 | `42ee437925b2`  |
| 1554   | Layout 2 | `42ee437925b2`  |
| 1547   | Layout 2 | `42ee437925b2`  |
| 1537   | Layout 2 | `42ee437925b2`  |
| 1529   | Layout 2 | `42ee437925b2`  |
| 1524   | Layout 2 | `42ee437925b2`  |
| 1519   | Layout 2 | `42ee437925b2`  |
| 1509   | Layout 2 | `42ee437925b2`  |
| 1506   | Layout 2 | `42ee437925b2`  |
| 1504   | Layout 2 | `42ee437925b2`  |
| 1500   | Layout 2 | `42ee437925b2`  |
| 1493   | Layout 2 | `42ee437925b2`  |
| 1489   | Layout 2 | `42ee437925b2`  |
| 1485   | Layout 2 | `42ee437925b2`  |
| 1481   | Layout 2 | `42ee437925b2`  |
| 1474   | Layout 2 | `42ee437925b2`  |
| 1466   | Layout 2 | `42ee437925b2`  |
| 1462   | Layout 2 | `42ee437925b2`  |
| 1459   | Layout 2 | `42ee437925b2`  |
| 1453   | Layout 2 | `42ee437925b2`  |
| 1450   | Layout 2 | `42ee437925b2`  |
| 1445   | Layout 2 | `42ee437925b2`  |
| 1439   | Layout 2 | `42ee437925b2`  |
| 1433   | Layout 2 | `42ee437925b2`  |
| 1430   | Layout 2 | `42ee437925b2`  |
| 1426   | Layout 2 | `42ee437925b2`  |
| 1421   | Layout 2 | `42ee437925b2`  |
| 1417   | Layout 2 | `42ee437925b2`  |
| 1416   | Layout 2 | `42ee437925b2`  |
| 1409   | Layout 2 | `42ee437925b2`  |
| 1405   | Layout 2 | `42ee437925b2`  |
| 1401   | Layout 2 | `42ee437925b2`  |
| 1396   | Layout 2 | `42ee437925b2`  |
| 1391   | Layout 2 | `42ee437925b2`  |
| 1390   | Layout 2 | `42ee437925b2`  |
| 1386   | Layout 2 | `42ee437925b2`  |
| 1381   | Layout 2 | `42ee437925b2`  |
| 1379   | Layout 2 | `42ee437925b2`  |
| 1372   | Layout 2 | `42ee437925b2`  |
| 1366   | Layout 2 | `42ee437925b2`  |
| 1364   | Layout 2 | `42ee437925b2`  |
| 1363   | Layout 2 | `42ee437925b2`  |
| 1360   | Layout 2 | `42ee437925b2`  |
| 1358   | Layout 2 | `42ee437925b2`  |
| 1355   | Layout 2 | `42ee437925b2`  |
| 1351   | Layout 2 | `42ee437925b2`  |
| 1348   | Layout 2 | `42ee437925b2`  |
| 1346   | Layout 2 | `42ee437925b2`  |
| 1341   | Layout 1 | `42ee437925b2`  |
| 1340   | Layout 1 | `42ee437925b2`  |
| 1338   | Layout 1 | `42ee437925b2`  |
| 1335   | Layout 1 | `42ee437925b2`  |
| 1333   | Layout 1 | `42ee437925b2`  |
| 1329   | Layout 1 | `42ee437925b2`  |
| 1327   | Layout 1 | `42ee437925b2`  |
| 1324   | Layout 1 | `42ee437925b2`  |
| 1321   | Layout 1 | `42ee437925b2`  |
| 1319   | Layout 1 | `42ee437925b2`  |
| 1318   | Layout 1 | `42ee437925b2`  |
| 1316   | Layout 1 | `42ee437925b2`  |
| 1313   | Layout 1 | `42ee437925b2`  |
| 1311   | Layout 1 | `42ee437925b2`  |
| 1309   | Layout 1 | `42ee437925b2`  |
| 1304   | Layout 1 | `42ee437925b2`  |
| 1292   | Layout 1 | `42ee437925b2`  |
| 1286   | Layout 1 | `42ee437925b2`  |
| 1280   | Layout 1 | `42ee437925b2`  |
| 1276   | Layout 1 | `42ee437925b2`  |
| 1267   | No file  | `42ee437925b2`  |
| 1261   | No file  | `42ee437925b2`  |
| 1256   | No file  | `42ee437925b2`  |
| 1250   | No file  | `42ee437925b2`  |
| 1246   | No file  | `42ee437925b2`  |
| 1239   | No file  | `42ee437925b2`  |
| 1230   | No file  | `42ee437925b2`  |
| 1226   | No file  | `42ee437925b2`  |
| 1220   | No file  | `42ee437925b2`  |
| 1217   | No file  | `42ee437925b2`  |
| 1211   | No file  | `42ee437925b2`  |
| 1210   | No file  | `42ee437925b2`  |
| 1208   | No file  | `42ee437925b2`  |
| 1203   | No file  | `42ee437925b2`  |
| 1197   | No file  | `42ee437925b2`  |
| 1194   | No file  | `42ee437925b2`  |
| 1192   | No file  | `42ee437925b2`  |
| 1187   | No file  | `42ee437925b2`  |
| 1183   | No file  | `42ee437925b2`  |
| 1177   | No file  | `42ee437925b2`  |
| 1173   | No file  | `42ee437925b2`  |
| 1167   | No file  | `42ee437925b2`  |
| 1164   | No file  | `42ee437925b2`  |
| 1156   | No file  | `42ee437925b2`  |
| 1149   | No file  | `42ee437925b2`  |
| 1144   | No file  | `42ee437925b2`  |
| 1137   | No file  | `42ee437925b2`  |
| 1132   | No file  | `42ee437925b2`  |
| 1127   | No file  | `42ee437925b2`  |
| 1122   | No file  | `42ee437925b2`  |
| 1118   | No file  | `42ee437925b2`  |
| 1114   | No file  | `42ee437925b2`  |
| 1109   | No file  | `42ee437925b2`  |
| 1102   | No file  | `42ee437925b2`  |
| 1096   | No file  | `42ee437925b2`  |
| 1088   | No file  | `42ee437925b2`  |
| 1081   | No file  | `42ee437925b2`  |
| 1076   | No file  | `42ee437925b2`  |
| 1069   | No file  | `42ee437925b2`  |
| 1064   | No file  | `42ee437925b2`  |
| 1058   | No file  | `42ee437925b2`  |
| 1051   | No file  | `42ee437925b2`  |
| 1044   | No file  | `42ee437925b2`  |
| 1036   | No file  | `42ee437925b2`  |
| 1026   | No file  | `42ee437925b2`  |
| 1016   | No file  | `42ee437925b2`  |
| 1009   | No file  | `42ee437925b2`  |
| 1005   | No file  | `42ee437925b2`  |
| 1000   | No file  | `42ee437925b2`  |
| 998    | No file  | `42ee437925b2`  |
| 990    | No file  | `42ee437925b2`  |
| 979    | No file  | `42ee437925b2`  |
| 972    | No file  | `42ee437925b2`  |
| 963    | No file  | `42ee437925b2`  |
| 955    | No file  | `42ee437925b2`  |
| 946    | No file  | `42ee437925b2`  |
| 938    | No file  | `42ee437925b2`  |
| 927    | No file  | `42ee437925b2`  |
| 911    | No file  | `42ee437925b2`  |
| 904    | No file  | `42ee437925b2`  |
| 899    | No file  | `42ee437925b2`  |
| 894    | No file  | `42ee437925b2`  |
| 885    | No file  | `42ee437925b2`  |
| 879    | No file  | `42ee437925b2`  |
| 872    | No file  | `42ee437925b2`  |
| 864    | No file  | `42ee437925b2`  |
| 855    | No file  | `42ee437925b2`  |
| 853    | No file  | `42ee437925b2`  |
| 845    | No file  | `42ee437925b2`  |
| 837    | No file  | `42ee437925b2`  |
| 829    | No file  | `42ee437925b2`  |
| 822    | No file  | `42ee437925b2`  |
| 814    | No file  | `42ee437925b2`  |
| 805    | No file  | `42ee437925b2`  |
| 794    | No file  | `42ee437925b2`  |
| 787    | No file  | `42ee437925b2`  |
| 780    | No file  | `42ee437925b2`  |
| 771    | No file  | `42ee437925b2`  |
| 760    | No file  | `42ee437925b2`  |
| 748    | No file  | `42ee437925b2`  |
| 741    | No file  | `42ee437925b2`  |
| 736    | No file  | `42ee437925b2`  |
| 731    | No file  | `42ee437925b2`  |
| 723    | No file  | `42ee437925b2`  |
| 711    | No file  | `42ee437925b2`  |
| 707    | No file  | `42ee437925b2`  |
| 697    | No file  | `42ee437925b2`  |
| 689    | No file  | `42ee437925b2`  |
| 683    | No file  | `42ee437925b2`  |
| 678    | No file  | `42ee437925b2`  |
| 670    | No file  | `42ee437925b2`  |
| 661    | No file  | `42ee437925b2`  |
| 656    | No file  | `42ee437925b2`  |
| 652    | No file  | `42ee437925b2`  |
| 643    | No file  | `42ee437925b2`  |
| 637    | No file  | `42ee437925b2`  |
| 630    | No file  | `42ee437925b2`  |
| 627    | No file  | `42ee437925b2`  |
| 621    | No file  | `42ee437925b2`  |
| 617    | No file  | `42ee437925b2`  |
| 615    | No file  | `42ee437925b2`  |
| 606    | No file  | `42ee437925b2`  |
| 599    | No file  | `42ee437925b2`  |
| 592    | No file  | `42ee437925b2`  |
| 586    | No file  | `42ee437925b2`  |
| 577    | No file  | `42ee437925b2`  |
| 569    | No file  | `42ee437925b2`  |
| 561    | No file  | `42ee437925b2`  |
| 554    | No file  | `42ee437925b2`  |
| 542    | No file  | `42ee437925b2`  |
| 532    | No file  | `42ee437925b2`  |
| 531    | No file  | `42ee437925b2`  |
| 526    | No file  | `42ee437925b2`  |
| 521    | No file  | `42ee437925b2`  |
| 517    | No file  | `42ee437925b2`  |
| 510    | No file  | `42ee437925b2`  |
| 508    | No file  | `42ee437925b2`  |
| 504    | No file  | `42ee437925b2`  |
| 497    | No file  | `42ee437925b2`  |
| 491    | No file  | `42ee437925b2`  |
| 485    | No file  | `42ee437925b2`  |
| 478    | No file  | `42ee437925b2`  |
| 472    | No file  | `42ee437925b2`  |
| 466    | No file  | `42ee437925b2`  |
| 457    | No file  | `42ee437925b2`  |
| 452    | No file  | `42ee437925b2`  |
| 449    | No file  | `42ee437925b2`  |
| 435    | No file  | `42ee437925b2`  |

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
| `attacks+0x30` | u32 | unknown_end | See [unknown_end](#unknown_end) |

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
| `attacks+0x30` | u32 | unknown_end | |

## Field Names

The names follow the `InstanceDungeonPcStat` sheet of a private server on
client 1784. Its 18 stat columns equal the file on all 32 rows. A prefix
gives the attack type, `D` melee, `R` ranged and `M` magic.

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

## Open Questions

### unknown_end

`1000000` on every row (client 1784). The sheet has no column for it. The
same number is 100% in the rate fields of other tables.
