# `sequentialqueststaticstatusmanager.bss` Format

## Purpose

Sequential quest keys with one number each. On client 3561 the file has three
rows, keys `1`, `2` and `3`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                     | Bytes | Records | Row bytes |
| ------ | -------------- | ---------------------------------------- | ----- | ------- | --------- |
| 1      | 3561 and later | `sequentialqueststaticstatusmanager.bss` | 38    | 3 Row   | 6         |

| Layout | File                                     | Known        | Unknown     |
| ------ | ---------------------------------------- | ------------ | ----------- |
| 1      | `sequentialqueststaticstatusmanager.bss` | 32 B (84.2%) | 6 B (15.8%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 1 | `d96fa4fc0a14`  |
| 3537   | No file  | `d96fa4fc0a14`  |
| 3483   | No file  | `d96fa4fc0a14`  |
| 3482   | No file  | `d96fa4fc0a14`  |
| 3474   | No file  | `d96fa4fc0a14`  |
| 3473   | No file  | `d96fa4fc0a14`  |
| 3464   | No file  | `d96fa4fc0a14`  |
| 3458   | No file  | `d96fa4fc0a14`  |
| 3454   | No file  | `d96fa4fc0a14`  |
| 3444   | No file  | `d96fa4fc0a14`  |
| 3435   | No file  | `d96fa4fc0a14`  |
| 3426   | No file  | `d96fa4fc0a14`  |
| 3418   | No file  | `d96fa4fc0a14`  |
| 3412   | No file  | `d96fa4fc0a14`  |
| 3402   | No file  | `d96fa4fc0a14`  |
| 3396   | No file  | `d96fa4fc0a14`  |
| 3387   | No file  | `d96fa4fc0a14`  |
| 3381   | No file  | `d96fa4fc0a14`  |
| 3373   | No file  | `d96fa4fc0a14`  |
| 3364   | No file  | `d96fa4fc0a14`  |
| 3356   | No file  | `d96fa4fc0a14`  |
| 3349   | No file  | `d96fa4fc0a14`  |
| 3342   | No file  | `d96fa4fc0a14`  |
| 3335   | No file  | `d96fa4fc0a14`  |
| 3326   | No file  | `d96fa4fc0a14`  |
| 3321   | No file  | `d96fa4fc0a14`  |
| 3314   | No file  | `d96fa4fc0a14`  |
| 3303   | No file  | `d96fa4fc0a14`  |
| 3302   | No file  | `d96fa4fc0a14`  |
| 3293   | No file  | `d96fa4fc0a14`  |
| 3283   | No file  | `d96fa4fc0a14`  |
| 3275   | No file  | `d96fa4fc0a14`  |
| 3267   | No file  | `d96fa4fc0a14`  |
| 3258   | No file  | `d96fa4fc0a14`  |
| 3251   | No file  | `d96fa4fc0a14`  |
| 3242   | No file  | `d96fa4fc0a14`  |
| 3235   | No file  | `d96fa4fc0a14`  |
| 3229   | No file  | `d96fa4fc0a14`  |
| 3212   | No file  | `d96fa4fc0a14`  |
| 3203   | No file  | `d96fa4fc0a14`  |
| 3193   | No file  | `d96fa4fc0a14`  |
| 3186   | No file  | `d96fa4fc0a14`  |
| 3177   | No file  | `d96fa4fc0a14`  |
| 3169   | No file  | `d96fa4fc0a14`  |
| 3158   | No file  | `d96fa4fc0a14`  |
| 3151   | No file  | `d96fa4fc0a14`  |
| 3144   | No file  | `d96fa4fc0a14`  |
| 3133   | No file  | `d96fa4fc0a14`  |
| 3125   | No file  | `d96fa4fc0a14`  |
| 3118   | No file  | `d96fa4fc0a14`  |
| 3111   | No file  | `d96fa4fc0a14`  |
| 3103   | No file  | `d96fa4fc0a14`  |
| 3095   | No file  | `d96fa4fc0a14`  |
| 3086   | No file  | `d96fa4fc0a14`  |
| 3072   | No file  | `d96fa4fc0a14`  |
| 3062   | No file  | `d96fa4fc0a14`  |
| 3052   | No file  | `d96fa4fc0a14`  |
| 3045   | No file  | `d96fa4fc0a14`  |
| 3037   | No file  | `d96fa4fc0a14`  |
| 3030   | No file  | `d96fa4fc0a14`  |
| 3021   | No file  | `d96fa4fc0a14`  |
| 3012   | No file  | `d96fa4fc0a14`  |
| 3002   | No file  | `d96fa4fc0a14`  |
| 2995   | No file  | `d96fa4fc0a14`  |
| 2987   | No file  | `d96fa4fc0a14`  |
| 2978   | No file  | `d96fa4fc0a14`  |
| 2970   | No file  | `d96fa4fc0a14`  |
| 2959   | No file  | `d96fa4fc0a14`  |
| 2951   | No file  | `d96fa4fc0a14`  |
| 2942   | No file  | `d96fa4fc0a14`  |
| 2935   | No file  | `d96fa4fc0a14`  |
| 2932   | No file  | `d96fa4fc0a14`  |
| 2923   | No file  | `d96fa4fc0a14`  |
| 2919   | No file  | `d96fa4fc0a14`  |
| 2907   | No file  | `d96fa4fc0a14`  |
| 2900   | No file  | `d96fa4fc0a14`  |
| 2891   | No file  | `d96fa4fc0a14`  |
| 2882   | No file  | `d96fa4fc0a14`  |
| 2872   | No file  | `d96fa4fc0a14`  |
| 2863   | No file  | `d96fa4fc0a14`  |
| 2855   | No file  | `d96fa4fc0a14`  |
| 2849   | No file  | `d96fa4fc0a14`  |
| 2844   | No file  | `d96fa4fc0a14`  |
| 2834   | No file  | `d96fa4fc0a14`  |
| 2825   | No file  | `d96fa4fc0a14`  |
| 2819   | No file  | `d96fa4fc0a14`  |
| 2811   | No file  | `d96fa4fc0a14`  |
| 2803   | No file  | `d96fa4fc0a14`  |
| 2794   | No file  | `d96fa4fc0a14`  |
| 2783   | No file  | `d96fa4fc0a14`  |
| 2774   | No file  | `d96fa4fc0a14`  |
| 2765   | No file  | `d96fa4fc0a14`  |
| 2756   | No file  | `d96fa4fc0a14`  |
| 2750   | No file  | `d96fa4fc0a14`  |
| 2743   | No file  | `d96fa4fc0a14`  |
| 2736   | No file  | `d96fa4fc0a14`  |
| 2726   | No file  | `d96fa4fc0a14`  |
| 2717   | No file  | `d96fa4fc0a14`  |
| 2709   | No file  | `d96fa4fc0a14`  |
| 2703   | No file  | `d96fa4fc0a14`  |
| 2695   | No file  | `d96fa4fc0a14`  |
| 2684   | No file  | `d96fa4fc0a14`  |
| 2672   | No file  | `d96fa4fc0a14`  |
| 2665   | No file  | `d96fa4fc0a14`  |
| 2657   | No file  | `d96fa4fc0a14`  |
| 2649   | No file  | `d96fa4fc0a14`  |
| 2644   | No file  | `d96fa4fc0a14`  |
| 2637   | No file  | `d96fa4fc0a14`  |
| 2629   | No file  | `d96fa4fc0a14`  |
| 2619   | No file  | `d96fa4fc0a14`  |
| 2612   | No file  | `d96fa4fc0a14`  |
| 2606   | No file  | `d96fa4fc0a14`  |
| 2602   | No file  | `d96fa4fc0a14`  |
| 2601   | No file  | `d96fa4fc0a14`  |
| 2592   | No file  | `d96fa4fc0a14`  |
| 2583   | No file  | `d96fa4fc0a14`  |
| 2575   | No file  | `d96fa4fc0a14`  |
| 2567   | No file  | `d96fa4fc0a14`  |
| 2560   | No file  | `d96fa4fc0a14`  |
| 2553   | No file  | `d96fa4fc0a14`  |
| 2545   | No file  | `d96fa4fc0a14`  |
| 2538   | No file  | `d96fa4fc0a14`  |
| 2529   | No file  | `d96fa4fc0a14`  |
| 2519   | No file  | `d96fa4fc0a14`  |
| 2513   | No file  | `d96fa4fc0a14`  |
| 2510   | No file  | `d96fa4fc0a14`  |
| 2507   | No file  | `d96fa4fc0a14`  |
| 2503   | No file  | `d96fa4fc0a14`  |
| 2498   | No file  | `d96fa4fc0a14`  |
| 2492   | No file  | `d96fa4fc0a14`  |
| 2487   | No file  | `d96fa4fc0a14`  |
| 2480   | No file  | `d96fa4fc0a14`  |
| 2474   | No file  | `d96fa4fc0a14`  |
| 2468   | No file  | `d96fa4fc0a14`  |
| 2460   | No file  | `d96fa4fc0a14`  |
| 2453   | No file  | `d96fa4fc0a14`  |
| 2444   | No file  | `d96fa4fc0a14`  |
| 2438   | No file  | `d96fa4fc0a14`  |
| 2434   | No file  | `d96fa4fc0a14`  |
| 2429   | No file  | `d96fa4fc0a14`  |
| 2421   | No file  | `d96fa4fc0a14`  |
| 2414   | No file  | `d96fa4fc0a14`  |
| 2407   | No file  | `d96fa4fc0a14`  |
| 2401   | No file  | `d96fa4fc0a14`  |
| 2397   | No file  | `d96fa4fc0a14`  |
| 2393   | No file  | `d96fa4fc0a14`  |
| 2384   | No file  | `d96fa4fc0a14`  |
| 2378   | No file  | `d96fa4fc0a14`  |
| 2372   | No file  | `d96fa4fc0a14`  |
| 2358   | No file  | `d96fa4fc0a14`  |
| 2352   | No file  | `d96fa4fc0a14`  |
| 2347   | No file  | `d96fa4fc0a14`  |
| 2343   | No file  | `d96fa4fc0a14`  |
| 2335   | No file  | `d96fa4fc0a14`  |
| 2327   | No file  | `d96fa4fc0a14`  |
| 2324   | No file  | `d96fa4fc0a14`  |
| 2319   | No file  | `d96fa4fc0a14`  |
| 2313   | No file  | `d96fa4fc0a14`  |
| 2308   | No file  | `d96fa4fc0a14`  |
| 2302   | No file  | `d96fa4fc0a14`  |
| 2295   | No file  | `d96fa4fc0a14`  |
| 2290   | No file  | `d96fa4fc0a14`  |
| 2284   | No file  | `d96fa4fc0a14`  |
| 2276   | No file  | `d96fa4fc0a14`  |
| 2269   | No file  | `d96fa4fc0a14`  |
| 2259   | No file  | `d96fa4fc0a14`  |
| 2250   | No file  | `d96fa4fc0a14`  |
| 2243   | No file  | `d96fa4fc0a14`  |
| 2235   | No file  | `d96fa4fc0a14`  |
| 2229   | No file  | `d96fa4fc0a14`  |
| 2224   | No file  | `d96fa4fc0a14`  |
| 2218   | No file  | `d96fa4fc0a14`  |
| 2215   | No file  | `d96fa4fc0a14`  |
| 2207   | No file  | `d96fa4fc0a14`  |
| 2203   | No file  | `d96fa4fc0a14`  |
| 2196   | No file  | `d96fa4fc0a14`  |
| 2192   | No file  | `d96fa4fc0a14`  |
| 2189   | No file  | `d96fa4fc0a14`  |
| 2183   | No file  | `d96fa4fc0a14`  |
| 2179   | No file  | `d96fa4fc0a14`  |
| 2171   | No file  | `d96fa4fc0a14`  |
| 2163   | No file  | `d96fa4fc0a14`  |
| 2156   | No file  | `d96fa4fc0a14`  |
| 2151   | No file  | `d96fa4fc0a14`  |
| 2147   | No file  | `d96fa4fc0a14`  |
| 2142   | No file  | `d96fa4fc0a14`  |
| 2138   | No file  | `d96fa4fc0a14`  |
| 2134   | No file  | `d96fa4fc0a14`  |
| 2130   | No file  | `d96fa4fc0a14`  |
| 2122   | No file  | `d96fa4fc0a14`  |
| 2107   | No file  | `d96fa4fc0a14`  |
| 2098   | No file  | `d96fa4fc0a14`  |
| 2089   | No file  | `d96fa4fc0a14`  |
| 2081   | No file  | `d96fa4fc0a14`  |
| 2073   | No file  | `d96fa4fc0a14`  |
| 2067   | No file  | `d96fa4fc0a14`  |
| 2063   | No file  | `d96fa4fc0a14`  |
| 2059   | No file  | `d96fa4fc0a14`  |
| 2052   | No file  | `d96fa4fc0a14`  |
| 2044   | No file  | `d96fa4fc0a14`  |
| 2039   | No file  | `d96fa4fc0a14`  |
| 2032   | No file  | `d96fa4fc0a14`  |
| 2025   | No file  | `d96fa4fc0a14`  |
| 2011   | No file  | `d96fa4fc0a14`  |
| 2005   | No file  | `d96fa4fc0a14`  |
| 2000   | No file  | `d96fa4fc0a14`  |
| 1996   | No file  | `d96fa4fc0a14`  |
| 1991   | No file  | `d96fa4fc0a14`  |
| 1985   | No file  | `d96fa4fc0a14`  |
| 1980   | No file  | `d96fa4fc0a14`  |
| 1969   | No file  | `d96fa4fc0a14`  |
| 1964   | No file  | `d96fa4fc0a14`  |
| 1958   | No file  | `d96fa4fc0a14`  |
| 1950   | No file  | `d96fa4fc0a14`  |
| 1945   | No file  | `d96fa4fc0a14`  |
| 1937   | No file  | `d96fa4fc0a14`  |
| 1933   | No file  | `d96fa4fc0a14`  |
| 1927   | No file  | `d96fa4fc0a14`  |
| 1921   | No file  | `d96fa4fc0a14`  |
| 1914   | No file  | `d96fa4fc0a14`  |
| 1908   | No file  | `d96fa4fc0a14`  |
| 1897   | No file  | `d96fa4fc0a14`  |
| 1892   | No file  | `d96fa4fc0a14`  |
| 1886   | No file  | `d96fa4fc0a14`  |
| 1881   | No file  | `d96fa4fc0a14`  |
| 1871   | No file  | `d96fa4fc0a14`  |
| 1866   | No file  | `d96fa4fc0a14`  |
| 1862   | No file  | `d96fa4fc0a14`  |
| 1854   | No file  | `d96fa4fc0a14`  |
| 1846   | No file  | `d96fa4fc0a14`  |
| 1838   | No file  | `d96fa4fc0a14`  |
| 1832   | No file  | `d96fa4fc0a14`  |
| 1826   | No file  | `d96fa4fc0a14`  |
| 1822   | No file  | `d96fa4fc0a14`  |
| 1818   | No file  | `d96fa4fc0a14`  |
| 1804   | No file  | `d96fa4fc0a14`  |
| 1794   | No file  | `d96fa4fc0a14`  |
| 1790   | No file  | `d96fa4fc0a14`  |
| 1784   | No file  | `d96fa4fc0a14`  |
| 1774   | No file  | `d96fa4fc0a14`  |
| 1771   | No file  | `d96fa4fc0a14`  |
| 1762   | No file  | `d96fa4fc0a14`  |
| 1759   | No file  | `d96fa4fc0a14`  |
| 1754   | No file  | `d96fa4fc0a14`  |
| 1749   | No file  | `d96fa4fc0a14`  |
| 1743   | No file  | `d96fa4fc0a14`  |
| 1737   | No file  | `d96fa4fc0a14`  |
| 1731   | No file  | `d96fa4fc0a14`  |
| 1725   | No file  | `d96fa4fc0a14`  |
| 1717   | No file  | `d96fa4fc0a14`  |
| 1710   | No file  | `d96fa4fc0a14`  |
| 1704   | No file  | `d96fa4fc0a14`  |
| 1698   | No file  | `d96fa4fc0a14`  |
| 1690   | No file  | `d96fa4fc0a14`  |
| 1685   | No file  | `d96fa4fc0a14`  |
| 1680   | No file  | `d96fa4fc0a14`  |
| 1674   | No file  | `d96fa4fc0a14`  |
| 1668   | No file  | `d96fa4fc0a14`  |
| 1659   | No file  | `d96fa4fc0a14`  |
| 1649   | No file  | `d96fa4fc0a14`  |
| 1642   | No file  | `d96fa4fc0a14`  |
| 1636   | No file  | `d96fa4fc0a14`  |
| 1628   | No file  | `d96fa4fc0a14`  |
| 1622   | No file  | `d96fa4fc0a14`  |
| 1614   | No file  | `d96fa4fc0a14`  |
| 1608   | No file  | `d96fa4fc0a14`  |
| 1602   | No file  | `d96fa4fc0a14`  |
| 1598   | No file  | `d96fa4fc0a14`  |
| 1594   | No file  | `d96fa4fc0a14`  |
| 1590   | No file  | `d96fa4fc0a14`  |
| 1587   | No file  | `d96fa4fc0a14`  |
| 1584   | No file  | `d96fa4fc0a14`  |
| 1579   | No file  | `d96fa4fc0a14`  |
| 1572   | No file  | `d96fa4fc0a14`  |
| 1565   | No file  | `d96fa4fc0a14`  |
| 1559   | No file  | `d96fa4fc0a14`  |
| 1554   | No file  | `d96fa4fc0a14`  |
| 1547   | No file  | `d96fa4fc0a14`  |
| 1537   | No file  | `d96fa4fc0a14`  |
| 1529   | No file  | `d96fa4fc0a14`  |
| 1524   | No file  | `d96fa4fc0a14`  |
| 1519   | No file  | `d96fa4fc0a14`  |
| 1509   | No file  | `d96fa4fc0a14`  |
| 1506   | No file  | `d96fa4fc0a14`  |
| 1504   | No file  | `d96fa4fc0a14`  |
| 1500   | No file  | `d96fa4fc0a14`  |
| 1493   | No file  | `d96fa4fc0a14`  |
| 1489   | No file  | `d96fa4fc0a14`  |
| 1485   | No file  | `d96fa4fc0a14`  |
| 1481   | No file  | `d96fa4fc0a14`  |
| 1474   | No file  | `d96fa4fc0a14`  |
| 1466   | No file  | `d96fa4fc0a14`  |
| 1462   | No file  | `d96fa4fc0a14`  |
| 1459   | No file  | `d96fa4fc0a14`  |
| 1453   | No file  | `d96fa4fc0a14`  |
| 1450   | No file  | `d96fa4fc0a14`  |
| 1445   | No file  | `d96fa4fc0a14`  |
| 1439   | No file  | `d96fa4fc0a14`  |
| 1433   | No file  | `d96fa4fc0a14`  |
| 1430   | No file  | `d96fa4fc0a14`  |
| 1426   | No file  | `d96fa4fc0a14`  |
| 1421   | No file  | `d96fa4fc0a14`  |
| 1417   | No file  | `d96fa4fc0a14`  |
| 1416   | No file  | `d96fa4fc0a14`  |
| 1409   | No file  | `d96fa4fc0a14`  |
| 1405   | No file  | `d96fa4fc0a14`  |
| 1401   | No file  | `d96fa4fc0a14`  |
| 1396   | No file  | `d96fa4fc0a14`  |
| 1391   | No file  | `d96fa4fc0a14`  |
| 1390   | No file  | `d96fa4fc0a14`  |
| 1386   | No file  | `d96fa4fc0a14`  |
| 1381   | No file  | `d96fa4fc0a14`  |
| 1379   | No file  | `d96fa4fc0a14`  |
| 1372   | No file  | `d96fa4fc0a14`  |
| 1366   | No file  | `d96fa4fc0a14`  |
| 1364   | No file  | `d96fa4fc0a14`  |
| 1363   | No file  | `d96fa4fc0a14`  |
| 1360   | No file  | `d96fa4fc0a14`  |
| 1358   | No file  | `d96fa4fc0a14`  |
| 1355   | No file  | `d96fa4fc0a14`  |
| 1351   | No file  | `d96fa4fc0a14`  |
| 1348   | No file  | `d96fa4fc0a14`  |
| 1346   | No file  | `d96fa4fc0a14`  |
| 1341   | No file  | `d96fa4fc0a14`  |
| 1340   | No file  | `d96fa4fc0a14`  |
| 1338   | No file  | `d96fa4fc0a14`  |
| 1335   | No file  | `d96fa4fc0a14`  |
| 1333   | No file  | `d96fa4fc0a14`  |
| 1329   | No file  | `d96fa4fc0a14`  |
| 1327   | No file  | `d96fa4fc0a14`  |
| 1324   | No file  | `d96fa4fc0a14`  |
| 1321   | No file  | `d96fa4fc0a14`  |
| 1319   | No file  | `d96fa4fc0a14`  |
| 1318   | No file  | `d96fa4fc0a14`  |
| 1316   | No file  | `d96fa4fc0a14`  |
| 1313   | No file  | `d96fa4fc0a14`  |
| 1311   | No file  | `d96fa4fc0a14`  |
| 1309   | No file  | `d96fa4fc0a14`  |
| 1304   | No file  | `d96fa4fc0a14`  |
| 1292   | No file  | `d96fa4fc0a14`  |
| 1286   | No file  | `d96fa4fc0a14`  |
| 1280   | No file  | `d96fa4fc0a14`  |
| 1276   | No file  | `d96fa4fc0a14`  |
| 1267   | No file  | `d96fa4fc0a14`  |
| 1261   | No file  | `d96fa4fc0a14`  |
| 1256   | No file  | `d96fa4fc0a14`  |
| 1250   | No file  | `d96fa4fc0a14`  |
| 1246   | No file  | `d96fa4fc0a14`  |
| 1239   | No file  | `d96fa4fc0a14`  |
| 1230   | No file  | `d96fa4fc0a14`  |
| 1226   | No file  | `d96fa4fc0a14`  |
| 1220   | No file  | `d96fa4fc0a14`  |
| 1217   | No file  | `d96fa4fc0a14`  |
| 1211   | No file  | `d96fa4fc0a14`  |
| 1210   | No file  | `d96fa4fc0a14`  |
| 1208   | No file  | `d96fa4fc0a14`  |
| 1203   | No file  | `d96fa4fc0a14`  |
| 1197   | No file  | `d96fa4fc0a14`  |
| 1194   | No file  | `d96fa4fc0a14`  |
| 1192   | No file  | `d96fa4fc0a14`  |
| 1187   | No file  | `d96fa4fc0a14`  |
| 1183   | No file  | `d96fa4fc0a14`  |
| 1177   | No file  | `d96fa4fc0a14`  |
| 1173   | No file  | `d96fa4fc0a14`  |
| 1167   | No file  | `d96fa4fc0a14`  |
| 1164   | No file  | `d96fa4fc0a14`  |
| 1156   | No file  | `d96fa4fc0a14`  |
| 1149   | No file  | `d96fa4fc0a14`  |
| 1144   | No file  | `d96fa4fc0a14`  |
| 1137   | No file  | `d96fa4fc0a14`  |
| 1132   | No file  | `d96fa4fc0a14`  |
| 1127   | No file  | `d96fa4fc0a14`  |
| 1122   | No file  | `d96fa4fc0a14`  |
| 1118   | No file  | `d96fa4fc0a14`  |
| 1114   | No file  | `d96fa4fc0a14`  |
| 1109   | No file  | `d96fa4fc0a14`  |
| 1102   | No file  | `d96fa4fc0a14`  |
| 1096   | No file  | `d96fa4fc0a14`  |
| 1088   | No file  | `d96fa4fc0a14`  |
| 1081   | No file  | `d96fa4fc0a14`  |
| 1076   | No file  | `d96fa4fc0a14`  |
| 1069   | No file  | `d96fa4fc0a14`  |
| 1064   | No file  | `d96fa4fc0a14`  |
| 1058   | No file  | `d96fa4fc0a14`  |
| 1051   | No file  | `d96fa4fc0a14`  |
| 1044   | No file  | `d96fa4fc0a14`  |
| 1036   | No file  | `d96fa4fc0a14`  |
| 1026   | No file  | `d96fa4fc0a14`  |
| 1016   | No file  | `d96fa4fc0a14`  |
| 1009   | No file  | `d96fa4fc0a14`  |
| 1005   | No file  | `d96fa4fc0a14`  |
| 1000   | No file  | `d96fa4fc0a14`  |
| 998    | No file  | `d96fa4fc0a14`  |
| 990    | No file  | `d96fa4fc0a14`  |
| 979    | No file  | `d96fa4fc0a14`  |
| 972    | No file  | `d96fa4fc0a14`  |
| 963    | No file  | `d96fa4fc0a14`  |
| 955    | No file  | `d96fa4fc0a14`  |
| 946    | No file  | `d96fa4fc0a14`  |
| 938    | No file  | `d96fa4fc0a14`  |
| 927    | No file  | `d96fa4fc0a14`  |
| 911    | No file  | `d96fa4fc0a14`  |
| 904    | No file  | `d96fa4fc0a14`  |
| 899    | No file  | `d96fa4fc0a14`  |
| 894    | No file  | `d96fa4fc0a14`  |
| 885    | No file  | `d96fa4fc0a14`  |
| 879    | No file  | `d96fa4fc0a14`  |
| 872    | No file  | `d96fa4fc0a14`  |
| 864    | No file  | `d96fa4fc0a14`  |
| 855    | No file  | `d96fa4fc0a14`  |
| 853    | No file  | `d96fa4fc0a14`  |
| 845    | No file  | `d96fa4fc0a14`  |
| 837    | No file  | `d96fa4fc0a14`  |
| 829    | No file  | `d96fa4fc0a14`  |
| 822    | No file  | `d96fa4fc0a14`  |
| 814    | No file  | `d96fa4fc0a14`  |
| 805    | No file  | `d96fa4fc0a14`  |
| 794    | No file  | `d96fa4fc0a14`  |
| 787    | No file  | `d96fa4fc0a14`  |
| 780    | No file  | `d96fa4fc0a14`  |
| 771    | No file  | `d96fa4fc0a14`  |
| 760    | No file  | `d96fa4fc0a14`  |
| 748    | No file  | `d96fa4fc0a14`  |
| 741    | No file  | `d96fa4fc0a14`  |
| 736    | No file  | `d96fa4fc0a14`  |
| 731    | No file  | `d96fa4fc0a14`  |
| 723    | No file  | `d96fa4fc0a14`  |
| 711    | No file  | `d96fa4fc0a14`  |
| 707    | No file  | `d96fa4fc0a14`  |
| 697    | No file  | `d96fa4fc0a14`  |
| 689    | No file  | `d96fa4fc0a14`  |
| 683    | No file  | `d96fa4fc0a14`  |
| 678    | No file  | `d96fa4fc0a14`  |
| 670    | No file  | `d96fa4fc0a14`  |
| 661    | No file  | `d96fa4fc0a14`  |
| 656    | No file  | `d96fa4fc0a14`  |
| 652    | No file  | `d96fa4fc0a14`  |
| 643    | No file  | `d96fa4fc0a14`  |
| 637    | No file  | `d96fa4fc0a14`  |
| 630    | No file  | `d96fa4fc0a14`  |
| 627    | No file  | `d96fa4fc0a14`  |
| 621    | No file  | `d96fa4fc0a14`  |
| 617    | No file  | `d96fa4fc0a14`  |
| 615    | No file  | `d96fa4fc0a14`  |
| 606    | No file  | `d96fa4fc0a14`  |
| 599    | No file  | `d96fa4fc0a14`  |
| 592    | No file  | `d96fa4fc0a14`  |
| 586    | No file  | `d96fa4fc0a14`  |
| 577    | No file  | `d96fa4fc0a14`  |
| 569    | No file  | `d96fa4fc0a14`  |
| 561    | No file  | `d96fa4fc0a14`  |
| 554    | No file  | `d96fa4fc0a14`  |
| 542    | No file  | `d96fa4fc0a14`  |
| 532    | No file  | `d96fa4fc0a14`  |
| 531    | No file  | `d96fa4fc0a14`  |
| 526    | No file  | `d96fa4fc0a14`  |
| 521    | No file  | `d96fa4fc0a14`  |
| 517    | No file  | `d96fa4fc0a14`  |
| 510    | No file  | `d96fa4fc0a14`  |
| 508    | No file  | `d96fa4fc0a14`  |
| 504    | No file  | `d96fa4fc0a14`  |
| 497    | No file  | `d96fa4fc0a14`  |
| 491    | No file  | `d96fa4fc0a14`  |
| 485    | No file  | `d96fa4fc0a14`  |
| 478    | No file  | `d96fa4fc0a14`  |
| 472    | No file  | `d96fa4fc0a14`  |
| 466    | No file  | `d96fa4fc0a14`  |
| 457    | No file  | `d96fa4fc0a14`  |
| 452    | No file  | `d96fa4fc0a14`  |
| 449    | No file  | `d96fa4fc0a14`  |
| 435    | No file  | `d96fa4fc0a14`  |

<!-- versions:end -->

## Companion Files

The handler reads no companion files.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field              | Notes |
| ------------------- | -------------- | ------------------ | ----- |
| `+0x00`             | char[4]        | magic              | `PABR` (ASCII) |
| `+0x04`             | u32            | row_count          | Number of rows |
| `+0x08`             | Row[row_count] | rows               | See Row |
| `rows+0x00`         | String Table   | string_table       | See String Table |
| `string_table+0x00` | u32            | string_table_start | File offset of `string_table` |
| `string_table+0x04` | u32            | zero               | Always `0` |

### Row (6 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u32  | key        | Unique, `1` to `3` on client 3561 |
| `+0x04` | u16  | unknown_04 | `4`, `5` and `5` on client 3561. See Open Questions |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Each text is stored once |

## Open Questions

### What `unknown_04` Counts

The file name says sequential quest, so the number may be how many quests a
sequence has. No client Lua script of client 3561 names the table, and the
rows hold no quest ID to check it against.
