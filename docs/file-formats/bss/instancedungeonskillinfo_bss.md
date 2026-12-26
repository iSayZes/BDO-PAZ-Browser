# `instancedungeonskillinfo.bss` Format

## Purpose

Skills of an instance dungeon mode, per class type: each class row holds
20 lists of skill keys, and a table after the rows gives some of those
skills a short list of byte values. Client 1784 fills 10 class rows
(class types 16 to 25) with 255 skills; client 3482 ships every list
empty and the table with no entries.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes  | Records                                                        | Row bytes             |
| ------ | -------------- | ------------------------------ | ------ | -------------------------------------------------------------- | --------------------- |
| 5      | 3381 and later | `instancedungeonskillinfo.bss` | 15,540 | 1,940 Skill List, 97 Class Row                                 | 8                     |
| 4      | 2250 to 3373   | `instancedungeonskillinfo.bss` | 13,940 | 1,740 Skill List, 87 Class Row                                 | 8                     |
| 3      | 1598 to 2243   | `instancedungeonskillinfo.bss` | 13,140 | 1,640 Skill List, 82 Class Row                                 | 8                     |
| 2      | 1250 to 1594   | `instancedungeonskillinfo.bss` | 9,155  | 820 Skill List, 41 Class Row, 166 Skill Entry                  | 8 to 20, 9 on average |
| 1      | 1173 to 1246   | `instancedungeonskillinfo.bss` | 12,891 | 820 Skill List, 41 Class Row, 166 Skill Entry, 157 Description | 8 to 20, 9 on average |

| Layout | File                           | Known             | Unknown      |
| ------ | ------------------------------ | ----------------- | ------------ |
| 5      | `instancedungeonskillinfo.bss` | 15,540 B (100.0%) | 0 B (0.0%)   |
| 4      | `instancedungeonskillinfo.bss` | 13,940 B (100.0%) | 0 B (0.0%)   |
| 3      | `instancedungeonskillinfo.bss` | 13,140 B (100.0%) | 0 B (0.0%)   |
| 2      | `instancedungeonskillinfo.bss` | 8,324 B (90.9%)   | 831 B (9.1%) |
| 1      | `instancedungeonskillinfo.bss` | 12,060 B (93.6%)  | 831 B (6.4%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 5             | `62b949198267`  |
| 3537   | Layout 5             | `62b949198267`  |
| 3483   | Layout 5             | `62b949198267`  |
| 3482   | Layout 5             | `62b949198267`  |
| 3474   | Layout 5             | `62b949198267`  |
| 3473   | Layout 5             | `62b949198267`  |
| 3464   | Layout 5             | `62b949198267`  |
| 3458   | Layout 5             | `62b949198267`  |
| 3454   | Layout 5             | `62b949198267`  |
| 3444   | Layout 5             | `62b949198267`  |
| 3435   | Layout 5             | `62b949198267`  |
| 3426   | Layout 5             | `62b949198267`  |
| 3418   | Layout 5             | `62b949198267`  |
| 3412   | Layout 5             | `62b949198267`  |
| 3402   | Layout 5             | `62b949198267`  |
| 3396   | Layout 5             | `62b949198267`  |
| 3387   | Layout 5             | `62b949198267`  |
| 3381   | Layout 5             | `62b949198267`  |
| 3373   | Layout 4             | `62b949198267`  |
| 3364   | Layout 4             | `62b949198267`  |
| 3356   | Layout 4             | `62b949198267`  |
| 3349   | Layout 4             | `62b949198267`  |
| 3342   | Layout 4             | `62b949198267`  |
| 3335   | Layout 4             | `62b949198267`  |
| 3326   | Layout 4             | `62b949198267`  |
| 3321   | Layout 4             | `62b949198267`  |
| 3314   | Layout 4             | `62b949198267`  |
| 3303   | Layout 4             | `62b949198267`  |
| 3302   | Layout 4             | `62b949198267`  |
| 3293   | Layout 4             | `62b949198267`  |
| 3283   | Layout 4             | `62b949198267`  |
| 3275   | Layout 4             | `62b949198267`  |
| 3267   | Layout 4             | `62b949198267`  |
| 3258   | Layout 4             | `62b949198267`  |
| 3251   | Layout 4             | `62b949198267`  |
| 3242   | Layout 4             | `62b949198267`  |
| 3235   | Layout 4             | `62b949198267`  |
| 3229   | Layout 4             | `62b949198267`  |
| 3212   | Layout 4             | `62b949198267`  |
| 3203   | Layout 4             | `62b949198267`  |
| 3193   | Layout 4             | `62b949198267`  |
| 3186   | Layout 4             | `62b949198267`  |
| 3177   | Layout 4             | `62b949198267`  |
| 3169   | Layout 4             | `62b949198267`  |
| 3158   | Layout 4             | `62b949198267`  |
| 3151   | Layout 4             | `62b949198267`  |
| 3144   | Layout 4             | `62b949198267`  |
| 3133   | Layout 4             | `62b949198267`  |
| 3125   | Layout 4             | `62b949198267`  |
| 3118   | Layout 4             | `62b949198267`  |
| 3111   | Layout 4             | `62b949198267`  |
| 3103   | Layout 4             | `62b949198267`  |
| 3095   | Layout 4             | `62b949198267`  |
| 3086   | Layout 4             | `62b949198267`  |
| 3072   | Layout 4             | `62b949198267`  |
| 3062   | Layout 4             | `62b949198267`  |
| 3052   | Layout 4             | `62b949198267`  |
| 3045   | Layout 4             | `62b949198267`  |
| 3037   | Layout 4             | `62b949198267`  |
| 3030   | Layout 4             | `62b949198267`  |
| 3021   | Layout 4             | `62b949198267`  |
| 3012   | Layout 4             | `62b949198267`  |
| 3002   | Layout 4             | `62b949198267`  |
| 2995   | Layout 4             | `62b949198267`  |
| 2987   | Layout 4             | `62b949198267`  |
| 2978   | Layout 4             | `62b949198267`  |
| 2970   | Layout 4             | `62b949198267`  |
| 2959   | Layout 4             | `62b949198267`  |
| 2951   | Layout 4             | `62b949198267`  |
| 2942   | Layout 4             | `62b949198267`  |
| 2935   | Layout 4             | `62b949198267`  |
| 2932   | Layout 4             | `62b949198267`  |
| 2923   | Layout 4             | `62b949198267`  |
| 2919   | Layout 4             | `62b949198267`  |
| 2907   | Layout 4             | `62b949198267`  |
| 2900   | Layout 4             | `62b949198267`  |
| 2891   | Layout 4             | `62b949198267`  |
| 2882   | Layout 4             | `62b949198267`  |
| 2872   | Layout 4             | `62b949198267`  |
| 2863   | Layout 4             | `62b949198267`  |
| 2855   | Layout 4             | `62b949198267`  |
| 2849   | Layout 4             | `62b949198267`  |
| 2844   | Layout 4             | `62b949198267`  |
| 2834   | Layout 4             | `62b949198267`  |
| 2825   | Layout 4             | `62b949198267`  |
| 2819   | Layout 4             | `62b949198267`  |
| 2811   | Layout 4             | `62b949198267`  |
| 2803   | Layout 4             | `62b949198267`  |
| 2794   | Layout 4             | `62b949198267`  |
| 2783   | Layout 4             | `62b949198267`  |
| 2774   | Layout 4             | `62b949198267`  |
| 2765   | Layout 4             | `62b949198267`  |
| 2756   | Layout 4             | `62b949198267`  |
| 2750   | Layout 4             | `62b949198267`  |
| 2743   | Layout 4             | `62b949198267`  |
| 2736   | Layout 4             | `62b949198267`  |
| 2726   | Layout 4             | `62b949198267`  |
| 2717   | Layout 4             | `62b949198267`  |
| 2709   | Layout 4             | `62b949198267`  |
| 2703   | Layout 4             | `62b949198267`  |
| 2695   | Layout 4             | `62b949198267`  |
| 2684   | Layout 4             | `62b949198267`  |
| 2672   | Layout 4             | `62b949198267`  |
| 2665   | Layout 4             | `62b949198267`  |
| 2657   | Layout 4             | `62b949198267`  |
| 2649   | Layout 4             | `62b949198267`  |
| 2644   | Layout 4             | `62b949198267`  |
| 2637   | Layout 4             | `62b949198267`  |
| 2629   | Layout 4             | `62b949198267`  |
| 2619   | Layout 4             | `62b949198267`  |
| 2612   | Layout 4             | `62b949198267`  |
| 2606   | Layout 4             | `62b949198267`  |
| 2602   | Layout 4             | `62b949198267`  |
| 2601   | Layout 4             | `62b949198267`  |
| 2592   | Layout 4             | `62b949198267`  |
| 2583   | Layout 4             | `62b949198267`  |
| 2575   | Layout 4             | `62b949198267`  |
| 2567   | Layout 4             | `62b949198267`  |
| 2560   | Layout 4             | `62b949198267`  |
| 2553   | Layout 4             | `62b949198267`  |
| 2545   | Layout 4             | `62b949198267`  |
| 2538   | Layout 4             | `62b949198267`  |
| 2529   | Layout 4             | `62b949198267`  |
| 2519   | Layout 4             | `62b949198267`  |
| 2513   | Layout 4             | `62b949198267`  |
| 2510   | Layout 4             | `62b949198267`  |
| 2507   | Layout 4             | `62b949198267`  |
| 2503   | Layout 4             | `62b949198267`  |
| 2498   | Layout 4             | `62b949198267`  |
| 2492   | Layout 4             | `62b949198267`  |
| 2487   | Layout 4             | `62b949198267`  |
| 2480   | Layout 4             | `62b949198267`  |
| 2474   | Layout 4             | `62b949198267`  |
| 2468   | Layout 4             | `62b949198267`  |
| 2460   | Layout 4             | `62b949198267`  |
| 2453   | Layout 4             | `62b949198267`  |
| 2444   | Layout 4             | `62b949198267`  |
| 2438   | Layout 4             | `62b949198267`  |
| 2434   | Layout 4             | `62b949198267`  |
| 2429   | Layout 4             | `62b949198267`  |
| 2421   | Layout 4             | `62b949198267`  |
| 2414   | Layout 4             | `62b949198267`  |
| 2407   | Layout 4             | `62b949198267`  |
| 2401   | Layout 4             | `62b949198267`  |
| 2397   | Layout 4             | `62b949198267`  |
| 2393   | Layout 4             | `62b949198267`  |
| 2384   | Layout 4             | `62b949198267`  |
| 2378   | Layout 4             | `62b949198267`  |
| 2372   | Layout 4             | `62b949198267`  |
| 2358   | Layout 4             | `62b949198267`  |
| 2352   | Layout 4             | `62b949198267`  |
| 2347   | Layout 4             | `62b949198267`  |
| 2343   | Layout 4             | `62b949198267`  |
| 2335   | Layout 4             | `62b949198267`  |
| 2327   | Layout 4             | `62b949198267`  |
| 2324   | Layout 4             | `62b949198267`  |
| 2319   | Layout 4             | `62b949198267`  |
| 2313   | Layout 4             | `62b949198267`  |
| 2308   | Layout 4             | `62b949198267`  |
| 2302   | Layout 4             | `62b949198267`  |
| 2295   | Layout 4             | `62b949198267`  |
| 2290   | Layout 4             | `62b949198267`  |
| 2284   | Layout 4             | `62b949198267`  |
| 2276   | Layout 4             | `62b949198267`  |
| 2269   | Layout 4             | `62b949198267`  |
| 2259   | Layout 4             | `62b949198267`  |
| 2250   | Layout 4             | `62b949198267`  |
| 2243   | Layout 3             | `62b949198267`  |
| 2235   | Layout 3             | `62b949198267`  |
| 2229   | Layout 3             | `62b949198267`  |
| 2224   | Layout 3             | `62b949198267`  |
| 2218   | Layout 3             | `62b949198267`  |
| 2215   | Layout 3             | `62b949198267`  |
| 2207   | Layout 3             | `62b949198267`  |
| 2203   | Layout 3             | `62b949198267`  |
| 2196   | Layout 3             | `62b949198267`  |
| 2192   | Layout 3             | `62b949198267`  |
| 2189   | Layout 3             | `62b949198267`  |
| 2183   | Layout 3             | `62b949198267`  |
| 2179   | Layout 3             | `62b949198267`  |
| 2171   | Layout 3             | `62b949198267`  |
| 2163   | Layout 3             | `62b949198267`  |
| 2156   | Layout 3             | `62b949198267`  |
| 2151   | Layout 3             | `62b949198267`  |
| 2147   | Layout 3             | `62b949198267`  |
| 2142   | Layout 3             | `62b949198267`  |
| 2138   | Layout 3             | `62b949198267`  |
| 2134   | Layout 3             | `62b949198267`  |
| 2130   | Layout 3             | `62b949198267`  |
| 2122   | Layout 3             | `62b949198267`  |
| 2107   | Layout 3             | `62b949198267`  |
| 2098   | Layout 3             | `62b949198267`  |
| 2089   | Layout 3             | `62b949198267`  |
| 2081   | Layout 3             | `62b949198267`  |
| 2073   | Layout 3             | `62b949198267`  |
| 2067   | Layout 3             | `62b949198267`  |
| 2063   | Layout 3             | `62b949198267`  |
| 2059   | Layout 3             | `62b949198267`  |
| 2052   | Layout 3             | `62b949198267`  |
| 2044   | Layout 3             | `62b949198267`  |
| 2039   | Layout 3             | `62b949198267`  |
| 2032   | Layout 3             | `62b949198267`  |
| 2025   | Layout 3             | `62b949198267`  |
| 2011   | Layout 3             | `62b949198267`  |
| 2005   | Layout 3             | `62b949198267`  |
| 2000   | Layout 3             | `62b949198267`  |
| 1996   | Layout 3             | `62b949198267`  |
| 1991   | Layout 3             | `62b949198267`  |
| 1985   | Layout 3             | `62b949198267`  |
| 1980   | Layout 3             | `62b949198267`  |
| 1969   | Layout 3             | `62b949198267`  |
| 1964   | Layout 3             | `62b949198267`  |
| 1958   | Layout 3             | `62b949198267`  |
| 1950   | Layout 3             | `62b949198267`  |
| 1945   | Layout 3             | `62b949198267`  |
| 1937   | Layout 3             | `62b949198267`  |
| 1933   | Layout 3             | `62b949198267`  |
| 1927   | Layout 3             | `62b949198267`  |
| 1921   | Layout 3             | `62b949198267`  |
| 1914   | Layout 3             | `62b949198267`  |
| 1908   | Layout 3             | `62b949198267`  |
| 1897   | Layout 3             | `62b949198267`  |
| 1892   | Layout 3             | `62b949198267`  |
| 1886   | Layout 3             | `62b949198267`  |
| 1881   | Layout 3             | `62b949198267`  |
| 1871   | Layout 3             | `62b949198267`  |
| 1866   | Layout 3             | `62b949198267`  |
| 1862   | Layout 3             | `62b949198267`  |
| 1854   | Layout 3             | `62b949198267`  |
| 1846   | Layout 3             | `62b949198267`  |
| 1838   | Layout 3             | `62b949198267`  |
| 1832   | Layout 3             | `62b949198267`  |
| 1826   | Layout 3             | `62b949198267`  |
| 1822   | Layout 3             | `62b949198267`  |
| 1818   | Layout 3             | `62b949198267`  |
| 1804   | Layout 3             | `62b949198267`  |
| 1794   | Layout 3             | `62b949198267`  |
| 1790   | Layout 3             | `62b949198267`  |
| 1784   | Layout 3             | `62b949198267`  |
| 1774   | Layout 3             | `62b949198267`  |
| 1771   | Layout 3             | `62b949198267`  |
| 1762   | Layout 3             | `62b949198267`  |
| 1759   | Layout 3             | `62b949198267`  |
| 1754   | Layout 3             | `62b949198267`  |
| 1749   | Layout 3             | `62b949198267`  |
| 1743   | Layout 3             | `62b949198267`  |
| 1737   | Layout 3             | `62b949198267`  |
| 1731   | Layout 3             | `62b949198267`  |
| 1725   | Layout 3             | `62b949198267`  |
| 1717   | Layout 3             | `62b949198267`  |
| 1710   | Layout 3             | `62b949198267`  |
| 1704   | Layout 3             | `62b949198267`  |
| 1698   | Layout 3             | `62b949198267`  |
| 1690   | Layout 3             | `62b949198267`  |
| 1685   | Layout 3             | `62b949198267`  |
| 1680   | Layout 3             | `62b949198267`  |
| 1674   | Layout 3             | `62b949198267`  |
| 1668   | Layout 3             | `62b949198267`  |
| 1659   | Layout 3             | `62b949198267`  |
| 1649   | Layout 3             | `62b949198267`  |
| 1642   | Layout 3             | `62b949198267`  |
| 1636   | Layout 3             | `62b949198267`  |
| 1628   | Layout 3             | `62b949198267`  |
| 1622   | Layout 3             | `62b949198267`  |
| 1614   | Layout 3             | `62b949198267`  |
| 1608   | Layout 3             | `62b949198267`  |
| 1602   | Layout 3             | `62b949198267`  |
| 1598   | Layout 3             | `62b949198267`  |
| 1594   | Layout 2             | `62b949198267`  |
| 1590   | Layout 2             | `62b949198267`  |
| 1587   | Layout 2             | `62b949198267`  |
| 1584   | Layout 2             | `62b949198267`  |
| 1579   | Layout 2             | `62b949198267`  |
| 1572   | Layout 2             | `62b949198267`  |
| 1565   | Layout 2             | `62b949198267`  |
| 1559   | Layout 2             | `62b949198267`  |
| 1554   | Layout 2             | `62b949198267`  |
| 1547   | Layout 2             | `62b949198267`  |
| 1537   | Layout 2             | `62b949198267`  |
| 1529   | Layout 2             | `62b949198267`  |
| 1524   | Layout 2             | `62b949198267`  |
| 1519   | Layout 2             | `62b949198267`  |
| 1509   | Layout 2             | `62b949198267`  |
| 1506   | Layout 2             | `62b949198267`  |
| 1504   | Layout 2             | `62b949198267`  |
| 1500   | Layout 2             | `62b949198267`  |
| 1493   | Layout 2             | `62b949198267`  |
| 1489   | Layout 2             | `62b949198267`  |
| 1485   | Layout 2             | `62b949198267`  |
| 1481   | Layout 2             | `62b949198267`  |
| 1474   | Layout 2             | `62b949198267`  |
| 1466   | Layout 2             | `62b949198267`  |
| 1462   | Layout 2             | `62b949198267`  |
| 1459   | Layout 2             | `62b949198267`  |
| 1453   | Layout 2             | `62b949198267`  |
| 1450   | Layout 2             | `62b949198267`  |
| 1445   | Layout 2             | `62b949198267`  |
| 1439   | Layout 2             | `62b949198267`  |
| 1433   | Layout 2             | `62b949198267`  |
| 1430   | Layout 2             | `62b949198267`  |
| 1426   | Layout 2             | `62b949198267`  |
| 1421   | Layout 2             | `62b949198267`  |
| 1417   | Layout 2             | `62b949198267`  |
| 1416   | Layout 2             | `62b949198267`  |
| 1409   | Layout 2             | `62b949198267`  |
| 1405   | Layout 2             | `62b949198267`  |
| 1401   | Layout 2             | `62b949198267`  |
| 1396   | Layout 2             | `62b949198267`  |
| 1391   | Layout 2             | `62b949198267`  |
| 1390   | Layout 2             | `62b949198267`  |
| 1386   | Layout 2             | `62b949198267`  |
| 1381   | Layout 2             | `62b949198267`  |
| 1379   | Layout 2             | `62b949198267`  |
| 1372   | Layout 2             | `62b949198267`  |
| 1366   | Layout 2             | `62b949198267`  |
| 1364   | Layout 2             | `62b949198267`  |
| 1363   | Layout 2             | `62b949198267`  |
| 1360   | Layout 2             | `62b949198267`  |
| 1358   | Layout 2             | `62b949198267`  |
| 1355   | Layout 2             | `62b949198267`  |
| 1351   | Layout 2             | `62b949198267`  |
| 1348   | Layout 2             | `62b949198267`  |
| 1346   | Layout 2             | `62b949198267`  |
| 1341   | Layout 2             | `62b949198267`  |
| 1340   | Layout 2             | `62b949198267`  |
| 1338   | Layout 2             | `62b949198267`  |
| 1335   | Layout 2             | `62b949198267`  |
| 1333   | Layout 2             | `62b949198267`  |
| 1329   | Layout 2             | `62b949198267`  |
| 1327   | Layout 2             | `62b949198267`  |
| 1324   | Layout 2             | `62b949198267`  |
| 1321   | Layout 2             | `62b949198267`  |
| 1319   | Layout 2             | `62b949198267`  |
| 1318   | Layout 2             | `62b949198267`  |
| 1316   | Layout 2             | `62b949198267`  |
| 1313   | Layout 2             | `62b949198267`  |
| 1311   | Layout 2             | `62b949198267`  |
| 1309   | Layout 2             | `62b949198267`  |
| 1304   | Layout 2             | `62b949198267`  |
| 1292   | Layout 2             | `62b949198267`  |
| 1286   | Layout 2             | `62b949198267`  |
| 1280   | Layout 2             | `62b949198267`  |
| 1276   | Layout 2             | `62b949198267`  |
| 1267   | Layout 2             | `62b949198267`  |
| 1261   | Layout 2             | `62b949198267`  |
| 1256   | Layout 2             | `62b949198267`  |
| 1250   | Layout 2             | `62b949198267`  |
| 1246   | Layout 1             | `62b949198267`  |
| 1239   | Layout 1             | `62b949198267`  |
| 1230   | Layout 1             | `62b949198267`  |
| 1226   | Layout 1             | `62b949198267`  |
| 1220   | Layout 1             | `62b949198267`  |
| 1217   | Layout 1             | `62b949198267`  |
| 1211   | Layout 1             | `62b949198267`  |
| 1210   | Layout 1             | `62b949198267`  |
| 1208   | Layout 1             | `62b949198267`  |
| 1203   | Layout 1             | `62b949198267`  |
| 1197   | Layout 1             | `62b949198267`  |
| 1194   | Layout 1             | `62b949198267`  |
| 1192   | Layout 1             | `62b949198267`  |
| 1187   | Layout 1             | `62b949198267`  |
| 1183   | Layout 1             | `62b949198267`  |
| 1177   | Layout 1             | `62b949198267`  |
| 1173   | Layout 1             | `62b949198267`  |
| 1167   | No documented layout | `62b949198267`  |
| 1164   | No documented layout | `62b949198267`  |
| 1156   | No documented layout | `62b949198267`  |
| 1149   | No documented layout | `62b949198267`  |
| 1144   | No documented layout | `62b949198267`  |
| 1137   | No documented layout | `62b949198267`  |
| 1132   | No documented layout | `62b949198267`  |
| 1127   | No documented layout | `62b949198267`  |
| 1122   | No documented layout | `62b949198267`  |
| 1118   | No documented layout | `62b949198267`  |
| 1114   | No documented layout | `62b949198267`  |
| 1109   | No documented layout | `62b949198267`  |
| 1102   | No documented layout | `62b949198267`  |
| 1096   | No documented layout | `62b949198267`  |
| 1088   | No documented layout | `62b949198267`  |
| 1081   | No documented layout | `62b949198267`  |
| 1076   | No documented layout | `62b949198267`  |
| 1069   | No documented layout | `62b949198267`  |
| 1064   | No documented layout | `62b949198267`  |
| 1058   | No documented layout | `62b949198267`  |
| 1051   | No documented layout | `62b949198267`  |
| 1044   | No documented layout | `62b949198267`  |
| 1036   | No documented layout | `62b949198267`  |
| 1026   | No file              | `62b949198267`  |
| 1016   | No file              | `62b949198267`  |
| 1009   | No file              | `62b949198267`  |
| 1005   | No file              | `62b949198267`  |
| 1000   | No file              | `62b949198267`  |
| 998    | No file              | `62b949198267`  |
| 990    | No file              | `62b949198267`  |
| 979    | No file              | `62b949198267`  |
| 972    | No file              | `62b949198267`  |
| 963    | No file              | `62b949198267`  |
| 955    | No file              | `62b949198267`  |
| 946    | No file              | `62b949198267`  |
| 938    | No file              | `62b949198267`  |
| 927    | No file              | `62b949198267`  |
| 911    | No file              | `62b949198267`  |
| 904    | No file              | `62b949198267`  |
| 899    | No file              | `62b949198267`  |
| 894    | No file              | `62b949198267`  |
| 885    | No file              | `62b949198267`  |
| 879    | No file              | `62b949198267`  |
| 872    | No file              | `62b949198267`  |
| 864    | No file              | `62b949198267`  |
| 855    | No file              | `62b949198267`  |
| 853    | No file              | `62b949198267`  |
| 845    | No file              | `62b949198267`  |
| 837    | No file              | `62b949198267`  |
| 829    | No file              | `62b949198267`  |
| 822    | No file              | `62b949198267`  |
| 814    | No file              | `62b949198267`  |
| 805    | No file              | `62b949198267`  |
| 794    | No file              | `62b949198267`  |
| 787    | No file              | `62b949198267`  |
| 780    | No file              | `62b949198267`  |
| 771    | No file              | `62b949198267`  |
| 760    | No file              | `62b949198267`  |
| 748    | No file              | `62b949198267`  |
| 741    | No file              | `62b949198267`  |
| 736    | No file              | `62b949198267`  |
| 731    | No file              | `62b949198267`  |
| 723    | No file              | `62b949198267`  |
| 711    | No file              | `62b949198267`  |
| 707    | No file              | `62b949198267`  |
| 697    | No file              | `62b949198267`  |
| 689    | No file              | `62b949198267`  |
| 683    | No file              | `62b949198267`  |
| 678    | No file              | `62b949198267`  |
| 670    | No file              | `62b949198267`  |
| 661    | No file              | `62b949198267`  |
| 656    | No file              | `62b949198267`  |
| 652    | No file              | `62b949198267`  |
| 643    | No file              | `62b949198267`  |
| 637    | No file              | `62b949198267`  |
| 630    | No file              | `62b949198267`  |
| 627    | No file              | `62b949198267`  |
| 621    | No file              | `62b949198267`  |
| 617    | No file              | `62b949198267`  |
| 615    | No file              | `62b949198267`  |
| 606    | No file              | `62b949198267`  |
| 599    | No file              | `62b949198267`  |
| 592    | No file              | `62b949198267`  |
| 586    | No file              | `62b949198267`  |
| 577    | No file              | `62b949198267`  |
| 569    | No file              | `62b949198267`  |
| 561    | No file              | `62b949198267`  |
| 554    | No file              | `62b949198267`  |
| 542    | No file              | `62b949198267`  |
| 532    | No file              | `62b949198267`  |
| 531    | No file              | `62b949198267`  |
| 526    | No file              | `62b949198267`  |
| 521    | No file              | `62b949198267`  |
| 517    | No file              | `62b949198267`  |
| 510    | No file              | `62b949198267`  |
| 508    | No file              | `62b949198267`  |
| 504    | No file              | `62b949198267`  |
| 497    | No file              | `62b949198267`  |
| 491    | No file              | `62b949198267`  |
| 485    | No file              | `62b949198267`  |
| 478    | No file              | `62b949198267`  |
| 472    | No file              | `62b949198267`  |
| 466    | No file              | `62b949198267`  |
| 457    | No file              | `62b949198267`  |
| 452    | No file              | `62b949198267`  |
| 449    | No file              | `62b949198267`  |
| 435    | No file              | `62b949198267`  |

<!-- versions:end -->

## Companion Files

None. Class names come from LOC type 21 and skill names from LOC type 10.
[`instancedungeonskillstatic.dbss`](../dbss/instancedungeonskillstatic_dbss.md)
holds a Korean text for 157 of the 255 skills of client 1784.

All multi-byte values are little-endian.

## Layout 5

### File Layout

The file stores no class row count; see Open Questions.

| Offset               | Type                             | Field             | Notes                                           |
| -------------------- | -------------------------------- | ----------------- | ----------------------------------------------- |
| `+0x00`              | char[4]                          | magic             | `PABR`                                          |
| `+0x04`              | Class Row[97]                    | rows              | Row `n` is class type `n`; see Class Row        |
| `rows+0x00`          | u32                              | skill_entry_count | Number of `skill_entries`; `0` on client 3482   |
| `rows+0x04`          | Skill Entry[skill_entry_count]   | skill_entries     | See Skill Entry                                 |
| `skill_entries+0x00` | String Table                     | string_table      | See String Table                                |
| `string_table+0x00`  | u32                              | table_start       | Offset of the string table                      |
| `string_table+0x04`  | u32                              | zero              | Always `0`                                      |

### Class Row (variable: 0 bytes + lists)

| Offset  | Type            | Field       | Notes                                 |
| ------- | --------------- | ----------- | ------------------------------------- |
| `+0x00` | Skill List[20]  | skill_lists | Lists 0 to 19 in order; see Skill List |

### Skill List (variable: 8 bytes + keys)

| Offset  | Type                   | Field           | Notes                                                    |
| ------- | ---------------------- | --------------- | -------------------------------------------------------- |
| `+0x00` | u64                    | skill_key_count | Number of keys; `0` for an empty list                    |
| `+0x08` | u32[skill_key_count]   | skill_keys      | Skill keys `skill_no << 16 \| level`, level `1` on client 1784 |

### Skill Entry (variable: 8 bytes + values)

| Offset  | Type              | Field      | Notes                                                       |
| ------- | ----------------- | ---------- | ----------------------------------------------------------- |
| `+0x00` | u16               | skill_no   | A skill of the lists, LOC type `10`                         |
| `+0x02` | u16               | skill_level | Skill level, the low half of the skill key. `1` on every entry of client 1784 |
| `+0x04` | u32               | unknown_04 | Number of `unknown_08` values; `1` or `2`                   |
| `+0x08` | u8[unknown_04]    | unknown_08 | `2` (127 entries) or `3` (38) on client 1784; one entry holds `1, 2` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                 |
| ------- | ------------------ | ------------ | ------------------------------------- |
| `+0x00` | u32                | string_count | `0` on clients 1784 and 3482          |
| `+0x04` | pstr[string_count] | strings      | No field reads a string               |

## Layout 4

87 class rows.

### File Layout

| Offset               | Type                             | Field             | Notes                                           |
| -------------------- | -------------------------------- | ----------------- | ----------------------------------------------- |
| `+0x00`              | char[4]                          | magic             | `PABR`                                          |
| `+0x04`              | Class Row[87]                    | rows              | Row `n` is class type `n`                       |
| `rows+0x00`          | u32                              | skill_entry_count | Number of `skill_entries`                       |
| `rows+0x04`          | Skill Entry[skill_entry_count]   | skill_entries     | See Skill Entry                                 |
| `skill_entries+0x00` | String Table                     | string_table      | See String Table                                |
| `string_table+0x00`  | u32                              | table_start       | Offset of the string table                      |
| `string_table+0x04`  | u32                              | zero              | Always `0`                                      |

## Layout 3

82 class rows.

### File Layout

| Offset               | Type                             | Field             | Notes                                           |
| -------------------- | -------------------------------- | ----------------- | ----------------------------------------------- |
| `+0x00`              | char[4]                          | magic             | `PABR`                                          |
| `+0x04`              | Class Row[82]                    | rows              | Row `n` is class type `n`                       |
| `rows+0x00`          | u32                              | skill_entry_count | `166` on client 1784                            |
| `rows+0x04`          | Skill Entry[skill_entry_count]   | skill_entries     | See Skill Entry                                 |
| `skill_entries+0x00` | String Table                     | string_table      | See String Table                                |
| `string_table+0x00`  | u32                              | table_start       | Offset of the string table                      |
| `string_table+0x04`  | u32                              | zero              | Always `0`                                      |

## Layout 2

41 class rows. The filled lists and the entries are those of client 1784.

### File Layout

| Offset               | Type                             | Field             | Notes                                           |
| -------------------- | -------------------------------- | ----------------- | ----------------------------------------------- |
| `+0x00`              | char[4]                          | magic             | `PABR`                                          |
| `+0x04`              | Class Row[41]                    | rows              | Row `n` is class type `n`                       |
| `rows+0x00`          | u32                              | skill_entry_count | `166` on client 1594                            |
| `rows+0x04`          | Skill Entry[skill_entry_count]   | skill_entries     | See Skill Entry                                 |
| `skill_entries+0x00` | String Table                     | string_table      | See String Table                                |
| `string_table+0x00`  | u32                              | table_start       | Offset of the string table                      |
| `string_table+0x04`  | u32                              | zero              | Always `0`                                      |

## Layout 1

41 class rows, and a second table after the entries with the quick slot
description of 157 skills. Clients from 1276 on hold these in
[`instancedungeonskillstatic.dbss`](../dbss/instancedungeonskillstatic_dbss.md).

### File Layout

| Offset               | Type                             | Field             | Notes                                 |
| -------------------- | -------------------------------- | ----------------- | ------------------------------------- |
| `+0x00`              | char[4]                          | magic             | `PABR`                                |
| `+0x04`              | Class Row[41]                    | rows              | Row `n` is class type `n`             |
| `rows+0x00`          | u32                              | skill_entry_count | Number of `skill_entries`             |
| `rows+0x04`          | Skill Entry[skill_entry_count]   | skill_entries     | See Skill Entry                       |
| `skill_entries+0x00` | u32                              | description_count | `157` on client 1230                  |
| `skill_entries+0x04` | Description[description_count]   | descriptions      | See Description                       |
| `descriptions+0x00`  | String Table                     | string_table      | The Korean descriptions               |
| `string_table+0x00`  | u32                              | table_start       | Offset of the string table            |
| `string_table+0x04`  | u32                              | zero              | Always `0`                            |

### Description (8 bytes)

| Offset  | Type | Field              | Notes                                      |
| ------- | ---- | ------------------ | ------------------------------------------ |
| `+0x00` | u16  | skill_no           | A skill of the lists, LOC type `10`        |
| `+0x02` | u16  | skill_level        | `1` on every row                           |
| `+0x04` | u32  | description_kr_ref | String table index of the text             |

## Field Names

No sheet of the private server's `DataSheets.bexcel` on client 1784 and no
2016 struct has this shape, so only the skill fields are named, by value:
every list key is a skill key whose skill number has a LOC type 10 name,
and every entry's `skill_no` is a skill of the lists (166 of 166 on client
1784). The two halves store a skill differently: a list key has the skill
number in the high half (`01 00 9F 42`, skill 17055 level 1), an entry the
skill number first (`AD 44 01 00`, skill 17581, then `1`). Checked in the game
code of client 1784: the entry is one skill key split into its halves, and the
reader's log text names them `skillNo` and `skillLevel`.

## Notes

- On client 1784 the filled lists are lists 0 to 3, 8 to 13, 18 and 19 of
  class rows 16 to 25: 110 lists, 80 of three keys and 30 of one.
- All 157 keys of the client 1784 `instancedungeonskillstatic.dbss` are
  skills of these lists. That file is empty from client 2243 on.
- The `InstanceDungeonPcStat` sheet of the same private server indexes its
  32 rows the same way (`0` `F0 파이터`, `4` `E0 레인저`, `16` `P0 금수랑`,
  `24` `K0 발키리`, `28` `N0 백마법사`), four rows per class letter.

## Open Questions

### What Fixes the Class Row Count

The file stores no row count. From client 1598 on it has as many rows as
[`skillquickslotinfo.bss`](skillquickslotinfo_bss.md) of the same client.
Clients 1250 to 1594 have 41 rows here, half of the 82 there.

### What Clients 1036 to 1167 Hold

Their files, 2,293 to 17,475 bytes, fit no layout.

### What the 20 Lists and the Entry Values Mean

Twenty matches the slot count of the 2016 `gc::QuickSlot`, so a list may
be the skills of one quick slot, but no Lua of client 3482 reads the file.
The entry values `2` and `3` are unknown.
