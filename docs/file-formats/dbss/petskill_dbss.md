# `petskill.dbss` Format

## Purpose

Pet skill levels. Each record is keyed by `pet_skill_id`, has a skill type that names it in the pet window, and holds ten level entries with two effect parameters each. Companion `petskilloffset.dbss` provides keyed lookup into the variable-size record stream.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records                                | Row bytes |
| ------ | -------------- | --------------------- | ----- | -------------------------------------- | --------- |
| 3      | 1881 and later | `petskill.dbss`       | 9,380 | 49 Record, 49 Payload, 490 Level Entry | 17        |
| 3      | 1881 and later | `petskilloffset.dbss` | 494   | 49 Offset Row                          | 10        |
| 2      | 1346 to 1871   | `petskill.dbss`       | 8,606 | 460 Level Entry, 46 Payload, 46 Record | 17        |
| 2      | 1346 to 1871   | `petskilloffset.dbss` | 464   | 46 Offset Row                          | 10        |
| 1      | 1261 to 1341   | `petskill.dbss`       | 7,774 | 420 Level Entry, 42 Payload            | 17        |
| 1      | 1261 to 1341   | `petskilloffset.dbss` | 424   | 42 Offset Row                          | 10        |

| Layout | File                  | Known            | Unknown      |
| ------ | --------------------- | ---------------- | ------------ |
| 3      | `petskill.dbss`       | 9,167 B (97.7%)  | 213 B (2.3%) |
| 3      | `petskilloffset.dbss` | 494 B (100.0%)   | 0 B (0.0%)   |
| 2      | `petskill.dbss`       | 8,606 B (100.0%) | 0 B (0.0%)   |
| 2      | `petskilloffset.dbss` | 464 B (100.0%)   | 0 B (0.0%)   |
| 1      | `petskill.dbss`       | 7,774 B (100.0%) | 0 B (0.0%)   |
| 1      | `petskilloffset.dbss` | 424 B (100.0%)   | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `0f2308611588`  |
| 3561   | Layout 3 | `0f2308611588`  |
| 3537   | Layout 3 | `0f2308611588`  |
| 3483   | Layout 3 | `0f2308611588`  |
| 3482   | Layout 3 | `0f2308611588`  |
| 3474   | Layout 3 | `0f2308611588`  |
| 3473   | Layout 3 | `0f2308611588`  |
| 3464   | Layout 3 | `0f2308611588`  |
| 3458   | Layout 3 | `0f2308611588`  |
| 3454   | Layout 3 | `0f2308611588`  |
| 3444   | Layout 3 | `0f2308611588`  |
| 3435   | Layout 3 | `0f2308611588`  |
| 3426   | Layout 3 | `0f2308611588`  |
| 3418   | Layout 3 | `0f2308611588`  |
| 3412   | Layout 3 | `0f2308611588`  |
| 3402   | Layout 3 | `0f2308611588`  |
| 3396   | Layout 3 | `0f2308611588`  |
| 3387   | Layout 3 | `0f2308611588`  |
| 3381   | Layout 3 | `0f2308611588`  |
| 3373   | Layout 3 | `0f2308611588`  |
| 3364   | Layout 3 | `0f2308611588`  |
| 3356   | Layout 3 | `0f2308611588`  |
| 3349   | Layout 3 | `0f2308611588`  |
| 3342   | Layout 3 | `0f2308611588`  |
| 3335   | Layout 3 | `0f2308611588`  |
| 3326   | Layout 3 | `0f2308611588`  |
| 3321   | Layout 3 | `0f2308611588`  |
| 3314   | Layout 3 | `0f2308611588`  |
| 3303   | Layout 3 | `0f2308611588`  |
| 3302   | Layout 3 | `0f2308611588`  |
| 3293   | Layout 3 | `0f2308611588`  |
| 3283   | Layout 3 | `0f2308611588`  |
| 3275   | Layout 3 | `0f2308611588`  |
| 3267   | Layout 3 | `0f2308611588`  |
| 3258   | Layout 3 | `0f2308611588`  |
| 3251   | Layout 3 | `0f2308611588`  |
| 3242   | Layout 3 | `0f2308611588`  |
| 3235   | Layout 3 | `0f2308611588`  |
| 3229   | Layout 3 | `0f2308611588`  |
| 3212   | Layout 3 | `0f2308611588`  |
| 3203   | Layout 3 | `0f2308611588`  |
| 3193   | Layout 3 | `0f2308611588`  |
| 3186   | Layout 3 | `0f2308611588`  |
| 3177   | Layout 3 | `0f2308611588`  |
| 3169   | Layout 3 | `0f2308611588`  |
| 3158   | Layout 3 | `0f2308611588`  |
| 3151   | Layout 3 | `0f2308611588`  |
| 3144   | Layout 3 | `0f2308611588`  |
| 3133   | Layout 3 | `0f2308611588`  |
| 3125   | Layout 3 | `0f2308611588`  |
| 3118   | Layout 3 | `0f2308611588`  |
| 3111   | Layout 3 | `0f2308611588`  |
| 3103   | Layout 3 | `0f2308611588`  |
| 3095   | Layout 3 | `0f2308611588`  |
| 3086   | Layout 3 | `0f2308611588`  |
| 3072   | Layout 3 | `0f2308611588`  |
| 3062   | Layout 3 | `0f2308611588`  |
| 3052   | Layout 3 | `0f2308611588`  |
| 3045   | Layout 3 | `0f2308611588`  |
| 3037   | Layout 3 | `0f2308611588`  |
| 3030   | Layout 3 | `0f2308611588`  |
| 3021   | Layout 3 | `0f2308611588`  |
| 3012   | Layout 3 | `0f2308611588`  |
| 3002   | Layout 3 | `0f2308611588`  |
| 2995   | Layout 3 | `0f2308611588`  |
| 2987   | Layout 3 | `0f2308611588`  |
| 2978   | Layout 3 | `0f2308611588`  |
| 2970   | Layout 3 | `0f2308611588`  |
| 2959   | Layout 3 | `0f2308611588`  |
| 2951   | Layout 3 | `0f2308611588`  |
| 2942   | Layout 3 | `0f2308611588`  |
| 2935   | Layout 3 | `0f2308611588`  |
| 2932   | Layout 3 | `0f2308611588`  |
| 2923   | Layout 3 | `0f2308611588`  |
| 2919   | Layout 3 | `0f2308611588`  |
| 2907   | Layout 3 | `0f2308611588`  |
| 2900   | Layout 3 | `0f2308611588`  |
| 2891   | Layout 3 | `0f2308611588`  |
| 2882   | Layout 3 | `0f2308611588`  |
| 2872   | Layout 3 | `0f2308611588`  |
| 2863   | Layout 3 | `0f2308611588`  |
| 2855   | Layout 3 | `0f2308611588`  |
| 2849   | Layout 3 | `0f2308611588`  |
| 2844   | Layout 3 | `0f2308611588`  |
| 2834   | Layout 3 | `0f2308611588`  |
| 2825   | Layout 3 | `0f2308611588`  |
| 2819   | Layout 3 | `0f2308611588`  |
| 2811   | Layout 3 | `0f2308611588`  |
| 2803   | Layout 3 | `0f2308611588`  |
| 2794   | Layout 3 | `0f2308611588`  |
| 2783   | Layout 3 | `0f2308611588`  |
| 2774   | Layout 3 | `0f2308611588`  |
| 2765   | Layout 3 | `0f2308611588`  |
| 2756   | Layout 3 | `0f2308611588`  |
| 2750   | Layout 3 | `0f2308611588`  |
| 2743   | Layout 3 | `0f2308611588`  |
| 2736   | Layout 3 | `0f2308611588`  |
| 2726   | Layout 3 | `0f2308611588`  |
| 2717   | Layout 3 | `0f2308611588`  |
| 2709   | Layout 3 | `0f2308611588`  |
| 2703   | Layout 3 | `0f2308611588`  |
| 2695   | Layout 3 | `0f2308611588`  |
| 2684   | Layout 3 | `0f2308611588`  |
| 2672   | Layout 3 | `0f2308611588`  |
| 2665   | Layout 3 | `0f2308611588`  |
| 2657   | Layout 3 | `0f2308611588`  |
| 2649   | Layout 3 | `0f2308611588`  |
| 2644   | Layout 3 | `0f2308611588`  |
| 2637   | Layout 3 | `0f2308611588`  |
| 2629   | Layout 3 | `0f2308611588`  |
| 2619   | Layout 3 | `0f2308611588`  |
| 2612   | Layout 3 | `0f2308611588`  |
| 2606   | Layout 3 | `0f2308611588`  |
| 2602   | Layout 3 | `0f2308611588`  |
| 2601   | Layout 3 | `0f2308611588`  |
| 2592   | Layout 3 | `0f2308611588`  |
| 2583   | Layout 3 | `0f2308611588`  |
| 2575   | Layout 3 | `0f2308611588`  |
| 2567   | Layout 3 | `0f2308611588`  |
| 2560   | Layout 3 | `0f2308611588`  |
| 2553   | Layout 3 | `0f2308611588`  |
| 2545   | Layout 3 | `0f2308611588`  |
| 2538   | Layout 3 | `0f2308611588`  |
| 2529   | Layout 3 | `0f2308611588`  |
| 2519   | Layout 3 | `0f2308611588`  |
| 2513   | Layout 3 | `0f2308611588`  |
| 2510   | Layout 3 | `0f2308611588`  |
| 2507   | Layout 3 | `0f2308611588`  |
| 2503   | Layout 3 | `0f2308611588`  |
| 2498   | Layout 3 | `0f2308611588`  |
| 2492   | Layout 3 | `0f2308611588`  |
| 2487   | Layout 3 | `0f2308611588`  |
| 2480   | Layout 3 | `0f2308611588`  |
| 2474   | Layout 3 | `0f2308611588`  |
| 2468   | Layout 3 | `0f2308611588`  |
| 2460   | Layout 3 | `0f2308611588`  |
| 2453   | Layout 3 | `0f2308611588`  |
| 2444   | Layout 3 | `0f2308611588`  |
| 2438   | Layout 3 | `0f2308611588`  |
| 2434   | Layout 3 | `0f2308611588`  |
| 2429   | Layout 3 | `0f2308611588`  |
| 2421   | Layout 3 | `0f2308611588`  |
| 2414   | Layout 3 | `0f2308611588`  |
| 2407   | Layout 3 | `0f2308611588`  |
| 2401   | Layout 3 | `0f2308611588`  |
| 2397   | Layout 3 | `0f2308611588`  |
| 2393   | Layout 3 | `0f2308611588`  |
| 2384   | Layout 3 | `0f2308611588`  |
| 2378   | Layout 3 | `0f2308611588`  |
| 2372   | Layout 3 | `0f2308611588`  |
| 2358   | Layout 3 | `0f2308611588`  |
| 2352   | Layout 3 | `0f2308611588`  |
| 2347   | Layout 3 | `0f2308611588`  |
| 2343   | Layout 3 | `0f2308611588`  |
| 2335   | Layout 3 | `0f2308611588`  |
| 2327   | Layout 3 | `0f2308611588`  |
| 2324   | Layout 3 | `0f2308611588`  |
| 2319   | Layout 3 | `0f2308611588`  |
| 2313   | Layout 3 | `0f2308611588`  |
| 2308   | Layout 3 | `0f2308611588`  |
| 2302   | Layout 3 | `0f2308611588`  |
| 2295   | Layout 3 | `0f2308611588`  |
| 2290   | Layout 3 | `0f2308611588`  |
| 2284   | Layout 3 | `0f2308611588`  |
| 2276   | Layout 3 | `0f2308611588`  |
| 2269   | Layout 3 | `0f2308611588`  |
| 2259   | Layout 3 | `0f2308611588`  |
| 2250   | Layout 3 | `0f2308611588`  |
| 2243   | Layout 3 | `0f2308611588`  |
| 2235   | Layout 3 | `0f2308611588`  |
| 2229   | Layout 3 | `0f2308611588`  |
| 2224   | Layout 3 | `0f2308611588`  |
| 2218   | Layout 3 | `0f2308611588`  |
| 2215   | Layout 3 | `0f2308611588`  |
| 2207   | Layout 3 | `0f2308611588`  |
| 2203   | Layout 3 | `0f2308611588`  |
| 2196   | Layout 3 | `0f2308611588`  |
| 2192   | Layout 3 | `0f2308611588`  |
| 2189   | Layout 3 | `0f2308611588`  |
| 2183   | Layout 3 | `0f2308611588`  |
| 2179   | Layout 3 | `0f2308611588`  |
| 2171   | Layout 3 | `0f2308611588`  |
| 2163   | Layout 3 | `0f2308611588`  |
| 2156   | Layout 3 | `0f2308611588`  |
| 2151   | Layout 3 | `0f2308611588`  |
| 2147   | Layout 3 | `0f2308611588`  |
| 2142   | Layout 3 | `0f2308611588`  |
| 2138   | Layout 3 | `0f2308611588`  |
| 2134   | Layout 3 | `0f2308611588`  |
| 2130   | Layout 3 | `0f2308611588`  |
| 2122   | Layout 3 | `0f2308611588`  |
| 2107   | Layout 3 | `0f2308611588`  |
| 2098   | Layout 3 | `0f2308611588`  |
| 2089   | Layout 3 | `0f2308611588`  |
| 2081   | Layout 3 | `0f2308611588`  |
| 2073   | Layout 3 | `0f2308611588`  |
| 2067   | Layout 3 | `0f2308611588`  |
| 2063   | Layout 3 | `0f2308611588`  |
| 2059   | Layout 3 | `0f2308611588`  |
| 2052   | Layout 3 | `0f2308611588`  |
| 2044   | Layout 3 | `0f2308611588`  |
| 2039   | Layout 3 | `0f2308611588`  |
| 2032   | Layout 3 | `0f2308611588`  |
| 2025   | Layout 3 | `0f2308611588`  |
| 2011   | Layout 3 | `0f2308611588`  |
| 2005   | Layout 3 | `0f2308611588`  |
| 2000   | Layout 3 | `0f2308611588`  |
| 1996   | Layout 3 | `0f2308611588`  |
| 1991   | Layout 3 | `0f2308611588`  |
| 1985   | Layout 3 | `0f2308611588`  |
| 1980   | Layout 3 | `0f2308611588`  |
| 1969   | Layout 3 | `0f2308611588`  |
| 1964   | Layout 3 | `0f2308611588`  |
| 1958   | Layout 3 | `0f2308611588`  |
| 1950   | Layout 3 | `0f2308611588`  |
| 1945   | Layout 3 | `0f2308611588`  |
| 1937   | Layout 3 | `0f2308611588`  |
| 1933   | Layout 3 | `0f2308611588`  |
| 1927   | Layout 3 | `0f2308611588`  |
| 1921   | Layout 3 | `0f2308611588`  |
| 1914   | Layout 3 | `0f2308611588`  |
| 1908   | Layout 3 | `0f2308611588`  |
| 1897   | Layout 3 | `0f2308611588`  |
| 1892   | Layout 3 | `0f2308611588`  |
| 1886   | Layout 3 | `0f2308611588`  |
| 1881   | Layout 3 | `0f2308611588`  |
| 1871   | Layout 2 | `0f2308611588`  |
| 1866   | Layout 2 | `0f2308611588`  |
| 1862   | Layout 2 | `0f2308611588`  |
| 1854   | Layout 2 | `0f2308611588`  |
| 1846   | Layout 2 | `0f2308611588`  |
| 1838   | Layout 2 | `0f2308611588`  |
| 1832   | Layout 2 | `0f2308611588`  |
| 1826   | Layout 2 | `0f2308611588`  |
| 1822   | Layout 2 | `0f2308611588`  |
| 1818   | Layout 2 | `0f2308611588`  |
| 1804   | Layout 2 | `0f2308611588`  |
| 1794   | Layout 2 | `0f2308611588`  |
| 1790   | Layout 2 | `0f2308611588`  |
| 1784   | Layout 2 | `0f2308611588`  |
| 1774   | Layout 2 | `0f2308611588`  |
| 1771   | Layout 2 | `0f2308611588`  |
| 1762   | Layout 2 | `0f2308611588`  |
| 1759   | Layout 2 | `0f2308611588`  |
| 1754   | Layout 2 | `0f2308611588`  |
| 1749   | Layout 2 | `0f2308611588`  |
| 1743   | Layout 2 | `0f2308611588`  |
| 1737   | Layout 2 | `0f2308611588`  |
| 1731   | Layout 2 | `0f2308611588`  |
| 1725   | Layout 2 | `0f2308611588`  |
| 1717   | Layout 2 | `0f2308611588`  |
| 1710   | Layout 2 | `0f2308611588`  |
| 1704   | Layout 2 | `0f2308611588`  |
| 1698   | Layout 2 | `0f2308611588`  |
| 1690   | Layout 2 | `0f2308611588`  |
| 1685   | Layout 2 | `0f2308611588`  |
| 1680   | Layout 2 | `0f2308611588`  |
| 1674   | Layout 2 | `0f2308611588`  |
| 1668   | Layout 2 | `0f2308611588`  |
| 1659   | Layout 2 | `0f2308611588`  |
| 1649   | Layout 2 | `0f2308611588`  |
| 1642   | Layout 2 | `0f2308611588`  |
| 1636   | Layout 2 | `0f2308611588`  |
| 1628   | Layout 2 | `0f2308611588`  |
| 1622   | Layout 2 | `0f2308611588`  |
| 1614   | Layout 2 | `0f2308611588`  |
| 1608   | Layout 2 | `0f2308611588`  |
| 1602   | Layout 2 | `0f2308611588`  |
| 1598   | Layout 2 | `0f2308611588`  |
| 1594   | Layout 2 | `0f2308611588`  |
| 1590   | Layout 2 | `0f2308611588`  |
| 1587   | Layout 2 | `0f2308611588`  |
| 1584   | Layout 2 | `0f2308611588`  |
| 1579   | Layout 2 | `0f2308611588`  |
| 1572   | Layout 2 | `0f2308611588`  |
| 1565   | Layout 2 | `0f2308611588`  |
| 1559   | Layout 2 | `0f2308611588`  |
| 1554   | Layout 2 | `0f2308611588`  |
| 1547   | Layout 2 | `0f2308611588`  |
| 1537   | Layout 2 | `0f2308611588`  |
| 1529   | Layout 2 | `0f2308611588`  |
| 1524   | Layout 2 | `0f2308611588`  |
| 1519   | Layout 2 | `0f2308611588`  |
| 1509   | Layout 2 | `0f2308611588`  |
| 1506   | Layout 2 | `0f2308611588`  |
| 1504   | Layout 2 | `0f2308611588`  |
| 1500   | Layout 2 | `0f2308611588`  |
| 1493   | Layout 2 | `0f2308611588`  |
| 1489   | Layout 2 | `0f2308611588`  |
| 1485   | Layout 2 | `0f2308611588`  |
| 1481   | Layout 2 | `0f2308611588`  |
| 1474   | Layout 2 | `0f2308611588`  |
| 1466   | Layout 2 | `0f2308611588`  |
| 1462   | Layout 2 | `0f2308611588`  |
| 1459   | Layout 2 | `0f2308611588`  |
| 1453   | Layout 2 | `0f2308611588`  |
| 1450   | Layout 2 | `0f2308611588`  |
| 1445   | Layout 2 | `0f2308611588`  |
| 1439   | Layout 2 | `0f2308611588`  |
| 1433   | Layout 2 | `0f2308611588`  |
| 1430   | Layout 2 | `0f2308611588`  |
| 1426   | Layout 2 | `0f2308611588`  |
| 1421   | Layout 2 | `0f2308611588`  |
| 1417   | Layout 2 | `0f2308611588`  |
| 1416   | Layout 2 | `0f2308611588`  |
| 1409   | Layout 2 | `0f2308611588`  |
| 1405   | Layout 2 | `0f2308611588`  |
| 1401   | Layout 2 | `0f2308611588`  |
| 1396   | Layout 2 | `0f2308611588`  |
| 1391   | Layout 2 | `0f2308611588`  |
| 1390   | Layout 2 | `0f2308611588`  |
| 1386   | Layout 2 | `0f2308611588`  |
| 1381   | Layout 2 | `0f2308611588`  |
| 1379   | Layout 2 | `0f2308611588`  |
| 1372   | Layout 2 | `0f2308611588`  |
| 1366   | Layout 2 | `0f2308611588`  |
| 1364   | Layout 2 | `0f2308611588`  |
| 1363   | Layout 2 | `0f2308611588`  |
| 1360   | Layout 2 | `0f2308611588`  |
| 1358   | Layout 2 | `0f2308611588`  |
| 1355   | Layout 2 | `0f2308611588`  |
| 1351   | Layout 2 | `0f2308611588`  |
| 1348   | Layout 2 | `0f2308611588`  |
| 1346   | Layout 2 | `0f2308611588`  |
| 1341   | Layout 1 | `0f2308611588`  |
| 1340   | Layout 1 | `0f2308611588`  |
| 1338   | Layout 1 | `0f2308611588`  |
| 1335   | Layout 1 | `0f2308611588`  |
| 1333   | Layout 1 | `0f2308611588`  |
| 1329   | Layout 1 | `0f2308611588`  |
| 1327   | Layout 1 | `0f2308611588`  |
| 1324   | Layout 1 | `0f2308611588`  |
| 1321   | Layout 1 | `0f2308611588`  |
| 1319   | Layout 1 | `0f2308611588`  |
| 1318   | Layout 1 | `0f2308611588`  |
| 1316   | Layout 1 | `0f2308611588`  |
| 1313   | Layout 1 | `0f2308611588`  |
| 1311   | Layout 1 | `0f2308611588`  |
| 1309   | Layout 1 | `0f2308611588`  |
| 1304   | Layout 1 | `0f2308611588`  |
| 1292   | Layout 1 | `0f2308611588`  |
| 1286   | Layout 1 | `0f2308611588`  |
| 1280   | No file  | `0f2308611588`  |
| 1276   | No file  | `0f2308611588`  |
| 1267   | Layout 1 | `0f2308611588`  |
| 1261   | Layout 1 | `0f2308611588`  |
| 1256   | No file  | `0f2308611588`  |
| 1250   | No file  | `0f2308611588`  |
| 1246   | No file  | `0f2308611588`  |
| 1239   | No file  | `0f2308611588`  |
| 1230   | No file  | `0f2308611588`  |
| 1226   | No file  | `0f2308611588`  |
| 1220   | No file  | `0f2308611588`  |
| 1217   | No file  | `0f2308611588`  |
| 1211   | No file  | `0f2308611588`  |
| 1210   | No file  | `0f2308611588`  |
| 1208   | No file  | `0f2308611588`  |
| 1203   | No file  | `0f2308611588`  |
| 1197   | No file  | `0f2308611588`  |
| 1194   | No file  | `0f2308611588`  |
| 1192   | No file  | `0f2308611588`  |
| 1187   | No file  | `0f2308611588`  |
| 1183   | No file  | `0f2308611588`  |
| 1177   | No file  | `0f2308611588`  |
| 1173   | No file  | `0f2308611588`  |
| 1167   | No file  | `0f2308611588`  |
| 1164   | No file  | `0f2308611588`  |
| 1156   | No file  | `0f2308611588`  |
| 1149   | No file  | `0f2308611588`  |
| 1144   | No file  | `0f2308611588`  |
| 1137   | No file  | `0f2308611588`  |
| 1132   | No file  | `0f2308611588`  |
| 1127   | No file  | `0f2308611588`  |
| 1122   | No file  | `0f2308611588`  |
| 1118   | No file  | `0f2308611588`  |
| 1114   | No file  | `0f2308611588`  |
| 1109   | No file  | `0f2308611588`  |
| 1102   | No file  | `0f2308611588`  |
| 1096   | No file  | `0f2308611588`  |
| 1088   | No file  | `0f2308611588`  |
| 1081   | No file  | `0f2308611588`  |
| 1076   | No file  | `0f2308611588`  |
| 1069   | No file  | `0f2308611588`  |
| 1064   | No file  | `0f2308611588`  |
| 1058   | No file  | `0f2308611588`  |
| 1051   | No file  | `0f2308611588`  |
| 1044   | No file  | `0f2308611588`  |
| 1036   | No file  | `0f2308611588`  |
| 1026   | No file  | `0f2308611588`  |
| 1016   | No file  | `0f2308611588`  |
| 1009   | No file  | `0f2308611588`  |
| 1005   | No file  | `0f2308611588`  |
| 1000   | No file  | `0f2308611588`  |
| 998    | No file  | `0f2308611588`  |
| 990    | No file  | `0f2308611588`  |
| 979    | No file  | `0f2308611588`  |
| 972    | No file  | `0f2308611588`  |
| 963    | No file  | `0f2308611588`  |
| 955    | No file  | `0f2308611588`  |
| 946    | No file  | `0f2308611588`  |
| 938    | No file  | `0f2308611588`  |
| 927    | No file  | `0f2308611588`  |
| 911    | No file  | `0f2308611588`  |
| 904    | No file  | `0f2308611588`  |
| 899    | No file  | `0f2308611588`  |
| 894    | No file  | `0f2308611588`  |
| 885    | No file  | `0f2308611588`  |
| 879    | No file  | `0f2308611588`  |
| 872    | No file  | `0f2308611588`  |
| 864    | No file  | `0f2308611588`  |
| 855    | No file  | `0f2308611588`  |
| 853    | No file  | `0f2308611588`  |
| 845    | No file  | `0f2308611588`  |
| 837    | No file  | `0f2308611588`  |
| 829    | No file  | `0f2308611588`  |
| 822    | No file  | `0f2308611588`  |
| 814    | No file  | `0f2308611588`  |
| 805    | No file  | `0f2308611588`  |
| 794    | No file  | `0f2308611588`  |
| 787    | No file  | `0f2308611588`  |
| 780    | No file  | `0f2308611588`  |
| 771    | No file  | `0f2308611588`  |
| 760    | No file  | `0f2308611588`  |
| 748    | No file  | `0f2308611588`  |
| 741    | No file  | `0f2308611588`  |
| 736    | No file  | `0f2308611588`  |
| 731    | No file  | `0f2308611588`  |
| 723    | No file  | `0f2308611588`  |
| 711    | No file  | `0f2308611588`  |
| 707    | No file  | `0f2308611588`  |
| 697    | No file  | `0f2308611588`  |
| 689    | No file  | `0f2308611588`  |
| 683    | No file  | `0f2308611588`  |
| 678    | No file  | `0f2308611588`  |
| 670    | No file  | `0f2308611588`  |
| 661    | No file  | `0f2308611588`  |
| 656    | No file  | `0f2308611588`  |
| 652    | No file  | `0f2308611588`  |
| 643    | No file  | `0f2308611588`  |
| 637    | No file  | `0f2308611588`  |
| 630    | No file  | `0f2308611588`  |
| 627    | No file  | `0f2308611588`  |
| 621    | No file  | `0f2308611588`  |
| 617    | No file  | `0f2308611588`  |
| 615    | No file  | `0f2308611588`  |
| 606    | No file  | `0f2308611588`  |
| 599    | No file  | `0f2308611588`  |
| 592    | No file  | `0f2308611588`  |
| 586    | No file  | `0f2308611588`  |
| 577    | No file  | `0f2308611588`  |
| 569    | No file  | `0f2308611588`  |
| 561    | No file  | `0f2308611588`  |
| 554    | No file  | `0f2308611588`  |
| 542    | No file  | `0f2308611588`  |
| 532    | No file  | `0f2308611588`  |
| 531    | No file  | `0f2308611588`  |
| 526    | No file  | `0f2308611588`  |
| 521    | No file  | `0f2308611588`  |
| 517    | No file  | `0f2308611588`  |
| 510    | No file  | `0f2308611588`  |
| 508    | No file  | `0f2308611588`  |
| 504    | No file  | `0f2308611588`  |
| 497    | No file  | `0f2308611588`  |
| 491    | No file  | `0f2308611588`  |
| 485    | No file  | `0f2308611588`  |
| 478    | No file  | `0f2308611588`  |
| 472    | No file  | `0f2308611588`  |
| 466    | No file  | `0f2308611588`  |
| 457    | No file  | `0f2308611588`  |
| 452    | No file  | `0f2308611588`  |
| 449    | No file  | `0f2308611588`  |
| 435    | No file  | `0f2308611588`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                                |
| ---------------------- | -------- | --------------------------------------------------- |
| `petskilloffset.dbss`  | Required | `pet_skill_id -> (data_offset, data_size)` lookup   |
| `stringtable.bss`      | Optional | Key hashes of the skill type names, see Skill Types |

All multi-byte values are little-endian.

## Layout 3

### File Layout

A record count, then the records back to back. Each record is a 2-byte key
prefix and the payload that `petskilloffset.dbss` addresses.

| Offset  | Type          | Field   | Notes                                |
| ------- | ------------- | ------- | ------------------------------------ |
| `+0x00` | u32           | count   | Number of records; 49 on client 3473 |
| `+0x04` | Record[count] | records | See Record                           |

### Record (variable: 2 bytes + payload)

| Offset  | Type    | Field      | Notes                                                  |
| ------- | ------- | ---------- | ------------------------------------------------------ |
| `+0x00` | u16     | key_prefix | Equals `pet_skill_id`                                  |
| `+0x02` | Payload | payload    | `data_size` bytes; the offset row points at this field |

### Payload (variable: 19 bytes + levels and list, size from `petskilloffset.dbss`)

| Offset        | Type                     | Field              | Notes                                                        |
| ------------- | ------------------------ | ------------------ | ------------------------------------------------------------ |
| `+0x00`       | u16                      | pet_skill_id       | Equals the key prefix and the offset-table key               |
| `+0x02`       | u8                       | skill_type         | 1 to 11 on client 3473, see Skill Types                      |
| `+0x03`       | i32                      | first_level        | Level of the first entry, `1` on every record                |
| `+0x07`       | u32                      | level_count_dup    | Number of entries as the client counts them, `10` on every record |
| `+0x0B`       | u32                      | level_count        | `10` on every record                                         |
| `+0x0F`       | Level Entry[level_count = level_count_dup] | levels | Level 1 first                                                |
| `levels+0x00` | u32                      | unknown_list_count | `0` or `1`                                                   |
| `levels+0x04` | u8[unknown_list_count]   | unknown_list       | `9` or `10` when present                                     |

On client 3473, 32 payloads have an empty list (189 bytes) and 17 hold one
byte (190 bytes): `10` on the three type 9 skills (41 to 43), `9` on 14
skills of types 1, 2, 6, 10 and 11 (44 to 57).

### Level Entry (17 bytes)

One `gc::PetSkillParam` of the 2016 client (`_type`, `_level`, `_param[2]`),
after its map key.

| Offset  | Type | Field      | Notes                                                                          |
| ------- | ---- | ---------- | ------------------------------------------------------------------------------ |
| `+0x00` | i32  | level_dup  | Equals `level`; the key of the 2016 `_skillList` map                           |
| `+0x04` | u8   | skill_type | Equals the payload's `skill_type`                                              |
| `+0x05` | i32  | level      | 1 to 10                                                                        |
| `+0x09` | i32  | param_0    | The sheet's `Param0` (Notes); 2,000 to 500,000 on client 3473                  |
| `+0x0D` | i32  | param_1    | The sheet's `Param1`; 0 to 300,000 on client 3473, 0 on 200 of the 490 entries |

Earlier versions of this doc called `first_level` `unknown_03` and
`level_count_dup` `unknown_07`. Before that they read the payload one byte off, as eleven 17-byte
rows of u8 `skill_type`, u8 `row_level`, u16 and three u32 (`raw_value_a`,
`raw_value_b`, `unknown_0c`) and a trailing u8 `unknown_bd`. The "baseline
row" was the payload head (`skill_type`, `1`, `10`, `10`) and the level 1
key; `raw_value_a` and `raw_value_b` were `param_0` and `param_1` times 256,
`unknown_0c` the next entry's `level_dup` and `unknown_bd` the list byte.

### `petskilloffset.dbss`

| Offset  | Type              | Field | Notes                            |
| ------- | ----------------- | ----- | -------------------------------- |
| `+0x00` | u32               | count | Equals the `petskill.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                   |

### Offset Row (10 bytes)

| Offset  | Type | Field        | Notes                                                                        |
| ------- | ---- | ------------ | ---------------------------------------------------------------------------- |
| `+0x00` | u16  | pet_skill_id | Matches `pet_skill_id` in the main record                                    |
| `+0x02` | u32  | data_offset  | Absolute byte offset in `petskill.dbss` to the payload, after the key prefix |
| `+0x06` | u32  | data_size    | 189 or 190 bytes on client 3473                                              |

`record_start = data_offset - 2` gives the position of the 2-byte key prefix.

## Layout 2

On client 1784 every payload is 185 bytes: it ends after the tenth level
entry, with no `unknown_list_count`. Only the Payload differs from Layout 3.

### Payload (variable: 15 bytes + levels, size from `petskilloffset.dbss`)

| Offset  | Type                     | Field        | Notes                                          |
| ------- | ------------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u16                      | pet_skill_id | Equals the key prefix and the offset-table key |
| `+0x02` | u8                       | skill_type   |                                                |
| `+0x03` | i32                      | first_level  | Always `1`                                     |
| `+0x07` | u32                      | level_count_dup | Always `10`                                 |
| `+0x0B` | u32                      | level_count  | `10` on every record                           |
| `+0x0F` | Level Entry[level_count = level_count_dup] | levels | Level 1 first                      |

## Layout 1

Clients 1261 to 1341 have no key prefix in front of the payloads. The offset
rows point at the same field, `pet_skill_id`.

### File Layout

| Offset  | Type           | Field   | Notes |
| ------- | -------------- | ------- | ----- |
| `+0x00` | u32            | count   |       |
| `+0x04` | Payload[count] | records |       |

## Observed Values

Client 3473:

| Field          | Observed values / range                           |
| -------------- | ------------------------------------------------- |
| `pet_skill_id` | 1 to 6, 11 to 18, 21 to 23, 26 to 57 (49 records) |
| `skill_type`   | 1 to 11                                           |
| `param_0`      | 2,000 to 500,000                                  |
| `param_1`      | 0 to 300,000                                      |
| `unknown_list` | empty, `9` or `10`                                |

`skill_type` is not unique: multiple `pet_skill_id` records share one value while carrying different parameters.

## Skill Types

`skill_type` is the 2016 `gc::PetSkillParam::PetSkillType`, which Lua reads as `skillParam._type`. It equals the `PetSkillType` column of the `Pet_Skill_Table` sheet of the version 1784 server datasheets on all 46 shared skills. The pet info window (`setPetSkillType` in `panel_window_petinfo_all_1.luac`) shows one GAME sheet string per type, prefixed `LUA_PETINFO_PETSKILLTYPE_`. Types 11 to 14 are newer than the 2016 enum. English text from client 3473:

| Type | 2016 enum | Key suffix | English text |
| ---: | --------- | ---------- | ------------ |
| 1  | `ePetSkill_Looting` | `ITEMGETTIME` | Loot (every {itemGetTime} sec) |
| 2  | `ePetSkill_AlertCollect` | `FINDGATHER` | Finds Resources |
| 3  | `ePetSkill_AlertMurderer` | `FINDPK` | Hostility Detection |
| 4  | `ePetSkill_DetectPosition` | `FINDPLACE` | Location Find |
| 5  | `ePetSkill_Aggro` | `MOBAGGRO` | Taunt Monster |
| 6  | `ePetSkill_FindNamedMonster` | `FINDRAREMONSTER` | Finds Rare Monsters |
| 7  | `ePetSkill_ReduceAutoFishingTime` | `REDUCEAUTOFISHINGTIME` | Auto-fishing Time Reduction |
| 8  | `ePetSkill_RegistForRegionSkill` | `REGISTILL` | Resistance to Desert Illnesses |
| 9  | `ePetSkill_Collecting` | `AUTOGETHERING` | Auto Gathering |
| 10 | `ePetSkill_CollectingBoost` | `GETHERINGINCREASE` | Gathering Quantity Increase |
| 11 | - | `HPRECOVERY` | Restore HP |
| 12 | - | `MPRECOVERY` | Endurance/MP Recovery |
| 13 | - | `FINDLOSTNORMALITEM` | Find Normal Lost Item |
| 14 | - | `FINDLOSTSPECIALITEM` | Find Special Lost Item |

The client fills `{itemGetTime}` from `ToClient_getPetLootingCoolTime(param, lootingType)`, game code the browser cannot reproduce, so the handler shows `?` there. The window prints the first pet skill as "Basic: ..." and the second as "Special: ...".

The parser yields one record per level entry, ten per pet skill.

## Notes

- File size is 9,380 bytes on client 3473: 4-byte count plus 49 wrapper records.
- `petskilloffset.dbss` size is 494 bytes on client 3473: 4-byte count plus 49 x 10-byte offset rows.
- Offset rows are sorted descending for high IDs first, not ascending by key.
- The 2016 client's `gc::PetSkillStaticStatus` holds `_petSkillKey` (u16), `_type` (u8), `_petRequireLevel` (i32), `_skillMaxCount` (u32) and `_skillList`, a map from int to `gc::PetSkillParam`. The payload follows that order: `first_level` sits in the place of `_petRequireLevel` and `level_count_dup` in that of `_skillMaxCount`. `Pet_Skill_Table` has no column for either. The client sets both to `0` and fills them while it walks the levels, which have to rise (checked in the game code of client 1784).
- `skill_type`, `level`, `param_0` and `param_1` follow the `Pet_Skill_Table` sheet (`PetSkillNo`, `PetSkillType`, `Level`, `Param0`, `Param1`) of the version 1784 server datasheets. A private server's own file matches it on all 460 level entries. Client 3473 matches `PetSkillType` on all 460 shared entries, `Param0` on 190 and `Param1` on 274; the other values changed since.
- This file is distinct from `petequipskill.bss`, which stores localized equip-skill catalog entries.
- [pet.dbss](pet_dbss.md) keys this file twice per pet: `loot_skill_id` and `race_skill_id`. Every value of both is a `pet_skill_id` here.

## Open Questions

### Parameter Units

`param_0` and `param_1` mean something different per skill type. Loot (type 1) holds 2,000 to 8,000 in `param_0`, and Restore HP (type 11) falls from 14,000 at level 1 to 5,000 at level 10, which reads as an interval in milliseconds. The loot text gets its time from `ToClient_getPetLootingCoolTime(param, lootingType)`, game code that does not show which field `param` is.

### The Trailing List

On client 3473, 17 payloads end with a one-byte list (`9` or `10`), the others with an empty one; client 1784 has no list. The value does not follow `skill_type` alone (type 1 skills hold both an empty list and `9`), so what it selects is open.
