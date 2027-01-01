# `swapcharactersequence.bss` Format

## Purpose

The scenes the game plays when a player swaps to another character: one that
leads out of a class, one that leads into it, and one shared preparation scene.
Each row is one class.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes | Records | Row bytes                  |
| ------ | -------------- | --------------------------- | ----- | ------- | -------------------------- |
| 1      | 3275 and later | `swapcharactersequence.bss` | 3,427 | 32 Row  | 101 to 113, 105 on average |

| Layout | File                        | Known            | Unknown    |
| ------ | --------------------------- | ---------------- | ---------- |
| 1      | `swapcharactersequence.bss` | 3,427 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `96a5d93326c1`  |
| 3561   | Layout 1             | `96a5d93326c1`  |
| 3537   | Layout 1             | `96a5d93326c1`  |
| 3483   | No file              | `96a5d93326c1`  |
| 3482   | No file              | `96a5d93326c1`  |
| 3474   | No file              | `96a5d93326c1`  |
| 3473   | No file              | `96a5d93326c1`  |
| 3464   | No file              | `96a5d93326c1`  |
| 3458   | No file              | `96a5d93326c1`  |
| 3454   | No file              | `96a5d93326c1`  |
| 3444   | No file              | `96a5d93326c1`  |
| 3435   | No file              | `96a5d93326c1`  |
| 3426   | No file              | `96a5d93326c1`  |
| 3418   | No file              | `96a5d93326c1`  |
| 3412   | No file              | `96a5d93326c1`  |
| 3402   | No file              | `96a5d93326c1`  |
| 3396   | No file              | `96a5d93326c1`  |
| 3387   | No file              | `96a5d93326c1`  |
| 3381   | No file              | `96a5d93326c1`  |
| 3373   | Layout 1             | `96a5d93326c1`  |
| 3364   | Layout 1             | `96a5d93326c1`  |
| 3356   | Layout 1             | `96a5d93326c1`  |
| 3349   | Layout 1             | `96a5d93326c1`  |
| 3342   | Layout 1             | `96a5d93326c1`  |
| 3335   | Layout 1             | `96a5d93326c1`  |
| 3326   | Layout 1             | `96a5d93326c1`  |
| 3321   | Layout 1             | `96a5d93326c1`  |
| 3314   | Layout 1             | `96a5d93326c1`  |
| 3303   | Layout 1             | `96a5d93326c1`  |
| 3302   | Layout 1             | `96a5d93326c1`  |
| 3293   | Layout 1             | `96a5d93326c1`  |
| 3283   | Layout 1             | `96a5d93326c1`  |
| 3275   | Layout 1             | `96a5d93326c1`  |
| 3267   | No documented layout | `96a5d93326c1`  |
| 3258   | No file              | `96a5d93326c1`  |
| 3251   | No file              | `96a5d93326c1`  |
| 3242   | No file              | `96a5d93326c1`  |
| 3235   | No file              | `96a5d93326c1`  |
| 3229   | No file              | `96a5d93326c1`  |
| 3212   | No file              | `96a5d93326c1`  |
| 3203   | No file              | `96a5d93326c1`  |
| 3193   | No file              | `96a5d93326c1`  |
| 3186   | No file              | `96a5d93326c1`  |
| 3177   | No file              | `96a5d93326c1`  |
| 3169   | No file              | `96a5d93326c1`  |
| 3158   | No file              | `96a5d93326c1`  |
| 3151   | No file              | `96a5d93326c1`  |
| 3144   | No file              | `96a5d93326c1`  |
| 3133   | No file              | `96a5d93326c1`  |
| 3125   | No file              | `96a5d93326c1`  |
| 3118   | No file              | `96a5d93326c1`  |
| 3111   | No file              | `96a5d93326c1`  |
| 3103   | No file              | `96a5d93326c1`  |
| 3095   | No file              | `96a5d93326c1`  |
| 3086   | No file              | `96a5d93326c1`  |
| 3072   | No file              | `96a5d93326c1`  |
| 3062   | No file              | `96a5d93326c1`  |
| 3052   | No file              | `96a5d93326c1`  |
| 3045   | No file              | `96a5d93326c1`  |
| 3037   | No file              | `96a5d93326c1`  |
| 3030   | No file              | `96a5d93326c1`  |
| 3021   | No file              | `96a5d93326c1`  |
| 3012   | No file              | `96a5d93326c1`  |
| 3002   | No file              | `96a5d93326c1`  |
| 2995   | No file              | `96a5d93326c1`  |
| 2987   | No file              | `96a5d93326c1`  |
| 2978   | No file              | `96a5d93326c1`  |
| 2970   | No file              | `96a5d93326c1`  |
| 2959   | No file              | `96a5d93326c1`  |
| 2951   | No file              | `96a5d93326c1`  |
| 2942   | No file              | `96a5d93326c1`  |
| 2935   | No file              | `96a5d93326c1`  |
| 2932   | No file              | `96a5d93326c1`  |
| 2923   | No file              | `96a5d93326c1`  |
| 2919   | No file              | `96a5d93326c1`  |
| 2907   | No file              | `96a5d93326c1`  |
| 2900   | No file              | `96a5d93326c1`  |
| 2891   | No file              | `96a5d93326c1`  |
| 2882   | No file              | `96a5d93326c1`  |
| 2872   | No file              | `96a5d93326c1`  |
| 2863   | No file              | `96a5d93326c1`  |
| 2855   | No file              | `96a5d93326c1`  |
| 2849   | No file              | `96a5d93326c1`  |
| 2844   | No file              | `96a5d93326c1`  |
| 2834   | No file              | `96a5d93326c1`  |
| 2825   | No file              | `96a5d93326c1`  |
| 2819   | No file              | `96a5d93326c1`  |
| 2811   | No file              | `96a5d93326c1`  |
| 2803   | No file              | `96a5d93326c1`  |
| 2794   | No file              | `96a5d93326c1`  |
| 2783   | No file              | `96a5d93326c1`  |
| 2774   | No file              | `96a5d93326c1`  |
| 2765   | No file              | `96a5d93326c1`  |
| 2756   | No file              | `96a5d93326c1`  |
| 2750   | No file              | `96a5d93326c1`  |
| 2743   | No file              | `96a5d93326c1`  |
| 2736   | No file              | `96a5d93326c1`  |
| 2726   | No file              | `96a5d93326c1`  |
| 2717   | No file              | `96a5d93326c1`  |
| 2709   | No file              | `96a5d93326c1`  |
| 2703   | No file              | `96a5d93326c1`  |
| 2695   | No file              | `96a5d93326c1`  |
| 2684   | No file              | `96a5d93326c1`  |
| 2672   | No file              | `96a5d93326c1`  |
| 2665   | No file              | `96a5d93326c1`  |
| 2657   | No file              | `96a5d93326c1`  |
| 2649   | No file              | `96a5d93326c1`  |
| 2644   | No file              | `96a5d93326c1`  |
| 2637   | No file              | `96a5d93326c1`  |
| 2629   | No file              | `96a5d93326c1`  |
| 2619   | No file              | `96a5d93326c1`  |
| 2612   | No file              | `96a5d93326c1`  |
| 2606   | No file              | `96a5d93326c1`  |
| 2602   | No file              | `96a5d93326c1`  |
| 2601   | No file              | `96a5d93326c1`  |
| 2592   | No file              | `96a5d93326c1`  |
| 2583   | No file              | `96a5d93326c1`  |
| 2575   | No file              | `96a5d93326c1`  |
| 2567   | No file              | `96a5d93326c1`  |
| 2560   | No file              | `96a5d93326c1`  |
| 2553   | No file              | `96a5d93326c1`  |
| 2545   | No file              | `96a5d93326c1`  |
| 2538   | No file              | `96a5d93326c1`  |
| 2529   | No file              | `96a5d93326c1`  |
| 2519   | No file              | `96a5d93326c1`  |
| 2513   | No file              | `96a5d93326c1`  |
| 2510   | No file              | `96a5d93326c1`  |
| 2507   | No file              | `96a5d93326c1`  |
| 2503   | No file              | `96a5d93326c1`  |
| 2498   | No file              | `96a5d93326c1`  |
| 2492   | No file              | `96a5d93326c1`  |
| 2487   | No file              | `96a5d93326c1`  |
| 2480   | No file              | `96a5d93326c1`  |
| 2474   | No file              | `96a5d93326c1`  |
| 2468   | No file              | `96a5d93326c1`  |
| 2460   | No file              | `96a5d93326c1`  |
| 2453   | No file              | `96a5d93326c1`  |
| 2444   | No file              | `96a5d93326c1`  |
| 2438   | No file              | `96a5d93326c1`  |
| 2434   | No file              | `96a5d93326c1`  |
| 2429   | No file              | `96a5d93326c1`  |
| 2421   | No file              | `96a5d93326c1`  |
| 2414   | No file              | `96a5d93326c1`  |
| 2407   | No file              | `96a5d93326c1`  |
| 2401   | No file              | `96a5d93326c1`  |
| 2397   | No file              | `96a5d93326c1`  |
| 2393   | No file              | `96a5d93326c1`  |
| 2384   | No file              | `96a5d93326c1`  |
| 2378   | No file              | `96a5d93326c1`  |
| 2372   | No file              | `96a5d93326c1`  |
| 2358   | No file              | `96a5d93326c1`  |
| 2352   | No file              | `96a5d93326c1`  |
| 2347   | No file              | `96a5d93326c1`  |
| 2343   | No file              | `96a5d93326c1`  |
| 2335   | No file              | `96a5d93326c1`  |
| 2327   | No file              | `96a5d93326c1`  |
| 2324   | No file              | `96a5d93326c1`  |
| 2319   | No file              | `96a5d93326c1`  |
| 2313   | No file              | `96a5d93326c1`  |
| 2308   | No file              | `96a5d93326c1`  |
| 2302   | No file              | `96a5d93326c1`  |
| 2295   | No file              | `96a5d93326c1`  |
| 2290   | No file              | `96a5d93326c1`  |
| 2284   | No file              | `96a5d93326c1`  |
| 2276   | No file              | `96a5d93326c1`  |
| 2269   | No file              | `96a5d93326c1`  |
| 2259   | No file              | `96a5d93326c1`  |
| 2250   | No file              | `96a5d93326c1`  |
| 2243   | No file              | `96a5d93326c1`  |
| 2235   | No file              | `96a5d93326c1`  |
| 2229   | No file              | `96a5d93326c1`  |
| 2224   | No file              | `96a5d93326c1`  |
| 2218   | No file              | `96a5d93326c1`  |
| 2215   | No file              | `96a5d93326c1`  |
| 2207   | No file              | `96a5d93326c1`  |
| 2203   | No file              | `96a5d93326c1`  |
| 2196   | No file              | `96a5d93326c1`  |
| 2192   | No file              | `96a5d93326c1`  |
| 2189   | No file              | `96a5d93326c1`  |
| 2183   | No file              | `96a5d93326c1`  |
| 2179   | No file              | `96a5d93326c1`  |
| 2171   | No file              | `96a5d93326c1`  |
| 2163   | No file              | `96a5d93326c1`  |
| 2156   | No file              | `96a5d93326c1`  |
| 2151   | No file              | `96a5d93326c1`  |
| 2147   | No file              | `96a5d93326c1`  |
| 2142   | No file              | `96a5d93326c1`  |
| 2138   | No file              | `96a5d93326c1`  |
| 2134   | No file              | `96a5d93326c1`  |
| 2130   | No file              | `96a5d93326c1`  |
| 2122   | No file              | `96a5d93326c1`  |
| 2107   | No file              | `96a5d93326c1`  |
| 2098   | No file              | `96a5d93326c1`  |
| 2089   | No file              | `96a5d93326c1`  |
| 2081   | No file              | `96a5d93326c1`  |
| 2073   | No file              | `96a5d93326c1`  |
| 2067   | No file              | `96a5d93326c1`  |
| 2063   | No file              | `96a5d93326c1`  |
| 2059   | No file              | `96a5d93326c1`  |
| 2052   | No file              | `96a5d93326c1`  |
| 2044   | No file              | `96a5d93326c1`  |
| 2039   | No file              | `96a5d93326c1`  |
| 2032   | No file              | `96a5d93326c1`  |
| 2025   | No file              | `96a5d93326c1`  |
| 2011   | No file              | `96a5d93326c1`  |
| 2005   | No file              | `96a5d93326c1`  |
| 2000   | No file              | `96a5d93326c1`  |
| 1996   | No file              | `96a5d93326c1`  |
| 1991   | No file              | `96a5d93326c1`  |
| 1985   | No file              | `96a5d93326c1`  |
| 1980   | No file              | `96a5d93326c1`  |
| 1969   | No file              | `96a5d93326c1`  |
| 1964   | No file              | `96a5d93326c1`  |
| 1958   | No file              | `96a5d93326c1`  |
| 1950   | No file              | `96a5d93326c1`  |
| 1945   | No file              | `96a5d93326c1`  |
| 1937   | No file              | `96a5d93326c1`  |
| 1933   | No file              | `96a5d93326c1`  |
| 1927   | No file              | `96a5d93326c1`  |
| 1921   | No file              | `96a5d93326c1`  |
| 1914   | No file              | `96a5d93326c1`  |
| 1908   | No file              | `96a5d93326c1`  |
| 1897   | No file              | `96a5d93326c1`  |
| 1892   | No file              | `96a5d93326c1`  |
| 1886   | No file              | `96a5d93326c1`  |
| 1881   | No file              | `96a5d93326c1`  |
| 1871   | No file              | `96a5d93326c1`  |
| 1866   | No file              | `96a5d93326c1`  |
| 1862   | No file              | `96a5d93326c1`  |
| 1854   | No file              | `96a5d93326c1`  |
| 1846   | No file              | `96a5d93326c1`  |
| 1838   | No file              | `96a5d93326c1`  |
| 1832   | No file              | `96a5d93326c1`  |
| 1826   | No file              | `96a5d93326c1`  |
| 1822   | No file              | `96a5d93326c1`  |
| 1818   | No file              | `96a5d93326c1`  |
| 1804   | No file              | `96a5d93326c1`  |
| 1794   | No file              | `96a5d93326c1`  |
| 1790   | No file              | `96a5d93326c1`  |
| 1784   | No file              | `96a5d93326c1`  |
| 1774   | No file              | `96a5d93326c1`  |
| 1771   | No file              | `96a5d93326c1`  |
| 1762   | No file              | `96a5d93326c1`  |
| 1759   | No file              | `96a5d93326c1`  |
| 1754   | No file              | `96a5d93326c1`  |
| 1749   | No file              | `96a5d93326c1`  |
| 1743   | No file              | `96a5d93326c1`  |
| 1737   | No file              | `96a5d93326c1`  |
| 1731   | No file              | `96a5d93326c1`  |
| 1725   | No file              | `96a5d93326c1`  |
| 1717   | No file              | `96a5d93326c1`  |
| 1710   | No file              | `96a5d93326c1`  |
| 1704   | No file              | `96a5d93326c1`  |
| 1698   | No file              | `96a5d93326c1`  |
| 1690   | No file              | `96a5d93326c1`  |
| 1685   | No file              | `96a5d93326c1`  |
| 1680   | No file              | `96a5d93326c1`  |
| 1674   | No file              | `96a5d93326c1`  |
| 1668   | No file              | `96a5d93326c1`  |
| 1659   | No file              | `96a5d93326c1`  |
| 1649   | No file              | `96a5d93326c1`  |
| 1642   | No file              | `96a5d93326c1`  |
| 1636   | No file              | `96a5d93326c1`  |
| 1628   | No file              | `96a5d93326c1`  |
| 1622   | No file              | `96a5d93326c1`  |
| 1614   | No file              | `96a5d93326c1`  |
| 1608   | No file              | `96a5d93326c1`  |
| 1602   | No file              | `96a5d93326c1`  |
| 1598   | No file              | `96a5d93326c1`  |
| 1594   | No file              | `96a5d93326c1`  |
| 1590   | No file              | `96a5d93326c1`  |
| 1587   | No file              | `96a5d93326c1`  |
| 1584   | No file              | `96a5d93326c1`  |
| 1579   | No file              | `96a5d93326c1`  |
| 1572   | No file              | `96a5d93326c1`  |
| 1565   | No file              | `96a5d93326c1`  |
| 1559   | No file              | `96a5d93326c1`  |
| 1554   | No file              | `96a5d93326c1`  |
| 1547   | No file              | `96a5d93326c1`  |
| 1537   | No file              | `96a5d93326c1`  |
| 1529   | No file              | `96a5d93326c1`  |
| 1524   | No file              | `96a5d93326c1`  |
| 1519   | No file              | `96a5d93326c1`  |
| 1509   | No file              | `96a5d93326c1`  |
| 1506   | No file              | `96a5d93326c1`  |
| 1504   | No file              | `96a5d93326c1`  |
| 1500   | No file              | `96a5d93326c1`  |
| 1493   | No file              | `96a5d93326c1`  |
| 1489   | No file              | `96a5d93326c1`  |
| 1485   | No file              | `96a5d93326c1`  |
| 1481   | No file              | `96a5d93326c1`  |
| 1474   | No file              | `96a5d93326c1`  |
| 1466   | No file              | `96a5d93326c1`  |
| 1462   | No file              | `96a5d93326c1`  |
| 1459   | No file              | `96a5d93326c1`  |
| 1453   | No file              | `96a5d93326c1`  |
| 1450   | No file              | `96a5d93326c1`  |
| 1445   | No file              | `96a5d93326c1`  |
| 1439   | No file              | `96a5d93326c1`  |
| 1433   | No file              | `96a5d93326c1`  |
| 1430   | No file              | `96a5d93326c1`  |
| 1426   | No file              | `96a5d93326c1`  |
| 1421   | No file              | `96a5d93326c1`  |
| 1417   | No file              | `96a5d93326c1`  |
| 1416   | No file              | `96a5d93326c1`  |
| 1409   | No file              | `96a5d93326c1`  |
| 1405   | No file              | `96a5d93326c1`  |
| 1401   | No file              | `96a5d93326c1`  |
| 1396   | No file              | `96a5d93326c1`  |
| 1391   | No file              | `96a5d93326c1`  |
| 1390   | No file              | `96a5d93326c1`  |
| 1386   | No file              | `96a5d93326c1`  |
| 1381   | No file              | `96a5d93326c1`  |
| 1379   | No file              | `96a5d93326c1`  |
| 1372   | No file              | `96a5d93326c1`  |
| 1366   | No file              | `96a5d93326c1`  |
| 1364   | No file              | `96a5d93326c1`  |
| 1363   | No file              | `96a5d93326c1`  |
| 1360   | No file              | `96a5d93326c1`  |
| 1358   | No file              | `96a5d93326c1`  |
| 1355   | No file              | `96a5d93326c1`  |
| 1351   | No file              | `96a5d93326c1`  |
| 1348   | No file              | `96a5d93326c1`  |
| 1346   | No file              | `96a5d93326c1`  |
| 1341   | No file              | `96a5d93326c1`  |
| 1340   | No file              | `96a5d93326c1`  |
| 1338   | No file              | `96a5d93326c1`  |
| 1335   | No file              | `96a5d93326c1`  |
| 1333   | No file              | `96a5d93326c1`  |
| 1329   | No file              | `96a5d93326c1`  |
| 1327   | No file              | `96a5d93326c1`  |
| 1324   | No file              | `96a5d93326c1`  |
| 1321   | No file              | `96a5d93326c1`  |
| 1319   | No file              | `96a5d93326c1`  |
| 1318   | No file              | `96a5d93326c1`  |
| 1316   | No file              | `96a5d93326c1`  |
| 1313   | No file              | `96a5d93326c1`  |
| 1311   | No file              | `96a5d93326c1`  |
| 1309   | No file              | `96a5d93326c1`  |
| 1304   | No file              | `96a5d93326c1`  |
| 1292   | No file              | `96a5d93326c1`  |
| 1286   | No file              | `96a5d93326c1`  |
| 1280   | No file              | `96a5d93326c1`  |
| 1276   | No file              | `96a5d93326c1`  |
| 1267   | No file              | `96a5d93326c1`  |
| 1261   | No file              | `96a5d93326c1`  |
| 1256   | No file              | `96a5d93326c1`  |
| 1250   | No file              | `96a5d93326c1`  |
| 1246   | No file              | `96a5d93326c1`  |
| 1239   | No file              | `96a5d93326c1`  |
| 1230   | No file              | `96a5d93326c1`  |
| 1226   | No file              | `96a5d93326c1`  |
| 1220   | No file              | `96a5d93326c1`  |
| 1217   | No file              | `96a5d93326c1`  |
| 1211   | No file              | `96a5d93326c1`  |
| 1210   | No file              | `96a5d93326c1`  |
| 1208   | No file              | `96a5d93326c1`  |
| 1203   | No file              | `96a5d93326c1`  |
| 1197   | No file              | `96a5d93326c1`  |
| 1194   | No file              | `96a5d93326c1`  |
| 1192   | No file              | `96a5d93326c1`  |
| 1187   | No file              | `96a5d93326c1`  |
| 1183   | No file              | `96a5d93326c1`  |
| 1177   | No file              | `96a5d93326c1`  |
| 1173   | No file              | `96a5d93326c1`  |
| 1167   | No file              | `96a5d93326c1`  |
| 1164   | No file              | `96a5d93326c1`  |
| 1156   | No file              | `96a5d93326c1`  |
| 1149   | No file              | `96a5d93326c1`  |
| 1144   | No file              | `96a5d93326c1`  |
| 1137   | No file              | `96a5d93326c1`  |
| 1132   | No file              | `96a5d93326c1`  |
| 1127   | No file              | `96a5d93326c1`  |
| 1122   | No file              | `96a5d93326c1`  |
| 1118   | No file              | `96a5d93326c1`  |
| 1114   | No file              | `96a5d93326c1`  |
| 1109   | No file              | `96a5d93326c1`  |
| 1102   | No file              | `96a5d93326c1`  |
| 1096   | No file              | `96a5d93326c1`  |
| 1088   | No file              | `96a5d93326c1`  |
| 1081   | No file              | `96a5d93326c1`  |
| 1076   | No file              | `96a5d93326c1`  |
| 1069   | No file              | `96a5d93326c1`  |
| 1064   | No file              | `96a5d93326c1`  |
| 1058   | No file              | `96a5d93326c1`  |
| 1051   | No file              | `96a5d93326c1`  |
| 1044   | No file              | `96a5d93326c1`  |
| 1036   | No file              | `96a5d93326c1`  |
| 1026   | No file              | `96a5d93326c1`  |
| 1016   | No file              | `96a5d93326c1`  |
| 1009   | No file              | `96a5d93326c1`  |
| 1005   | No file              | `96a5d93326c1`  |
| 1000   | No file              | `96a5d93326c1`  |
| 998    | No file              | `96a5d93326c1`  |
| 990    | No file              | `96a5d93326c1`  |
| 979    | No file              | `96a5d93326c1`  |
| 972    | No file              | `96a5d93326c1`  |
| 963    | No file              | `96a5d93326c1`  |
| 955    | No file              | `96a5d93326c1`  |
| 946    | No file              | `96a5d93326c1`  |
| 938    | No file              | `96a5d93326c1`  |
| 927    | No file              | `96a5d93326c1`  |
| 911    | No file              | `96a5d93326c1`  |
| 904    | No file              | `96a5d93326c1`  |
| 899    | No file              | `96a5d93326c1`  |
| 894    | No file              | `96a5d93326c1`  |
| 885    | No file              | `96a5d93326c1`  |
| 879    | No file              | `96a5d93326c1`  |
| 872    | No file              | `96a5d93326c1`  |
| 864    | No file              | `96a5d93326c1`  |
| 855    | No file              | `96a5d93326c1`  |
| 853    | No file              | `96a5d93326c1`  |
| 845    | No file              | `96a5d93326c1`  |
| 837    | No file              | `96a5d93326c1`  |
| 829    | No file              | `96a5d93326c1`  |
| 822    | No file              | `96a5d93326c1`  |
| 814    | No file              | `96a5d93326c1`  |
| 805    | No file              | `96a5d93326c1`  |
| 794    | No file              | `96a5d93326c1`  |
| 787    | No file              | `96a5d93326c1`  |
| 780    | No file              | `96a5d93326c1`  |
| 771    | No file              | `96a5d93326c1`  |
| 760    | No file              | `96a5d93326c1`  |
| 748    | No file              | `96a5d93326c1`  |
| 741    | No file              | `96a5d93326c1`  |
| 736    | No file              | `96a5d93326c1`  |
| 731    | No file              | `96a5d93326c1`  |
| 723    | No file              | `96a5d93326c1`  |
| 711    | No file              | `96a5d93326c1`  |
| 707    | No file              | `96a5d93326c1`  |
| 697    | No file              | `96a5d93326c1`  |
| 689    | No file              | `96a5d93326c1`  |
| 683    | No file              | `96a5d93326c1`  |
| 678    | No file              | `96a5d93326c1`  |
| 670    | No file              | `96a5d93326c1`  |
| 661    | No file              | `96a5d93326c1`  |
| 656    | No file              | `96a5d93326c1`  |
| 652    | No file              | `96a5d93326c1`  |
| 643    | No file              | `96a5d93326c1`  |
| 637    | No file              | `96a5d93326c1`  |
| 630    | No file              | `96a5d93326c1`  |
| 627    | No file              | `96a5d93326c1`  |
| 621    | No file              | `96a5d93326c1`  |
| 617    | No file              | `96a5d93326c1`  |
| 615    | No file              | `96a5d93326c1`  |
| 606    | No file              | `96a5d93326c1`  |
| 599    | No file              | `96a5d93326c1`  |
| 592    | No file              | `96a5d93326c1`  |
| 586    | No file              | `96a5d93326c1`  |
| 577    | No file              | `96a5d93326c1`  |
| 569    | No file              | `96a5d93326c1`  |
| 561    | No file              | `96a5d93326c1`  |
| 554    | No file              | `96a5d93326c1`  |
| 542    | No file              | `96a5d93326c1`  |
| 532    | No file              | `96a5d93326c1`  |
| 531    | No file              | `96a5d93326c1`  |
| 526    | No file              | `96a5d93326c1`  |
| 521    | No file              | `96a5d93326c1`  |
| 517    | No file              | `96a5d93326c1`  |
| 510    | No file              | `96a5d93326c1`  |
| 508    | No file              | `96a5d93326c1`  |
| 504    | No file              | `96a5d93326c1`  |
| 497    | No file              | `96a5d93326c1`  |
| 491    | No file              | `96a5d93326c1`  |
| 485    | No file              | `96a5d93326c1`  |
| 478    | No file              | `96a5d93326c1`  |
| 472    | No file              | `96a5d93326c1`  |
| 466    | No file              | `96a5d93326c1`  |
| 457    | No file              | `96a5d93326c1`  |
| 452    | No file              | `96a5d93326c1`  |
| 449    | No file              | `96a5d93326c1`  |
| 435    | No file              | `96a5d93326c1`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role |
| --------------------- | -------- | ----- |
| `languagedata_en.loc` | Optional | Class name, LOC type 21, `str_id1 = class_type` |

All multi-byte values are little-endian.

## Layout 1

### File Layout

No `PABR` magic and no string table. The file ends after the last row.

| Offset                  | Type           | Field            | Notes |
| ----------------------- | -------------- | ---------------- | ----- |
| `+0x00`                 | str8           | prepare_sequence | Scene file shared by every class (`CharacterSwapBase_Unpack/SwapPrepare_Base.XML`) |
| `prepare_sequence+0x00` | u32            | row_count        | Number of classes, `32` on client 3561 |
| `prepare_sequence+0x04` | Row[row_count] | rows             | See Row |

### Row (variable: 17 bytes + file names)

| Offset               | Type | Field         | Notes |
| -------------------- | ---- | ------------- | ----- |
| `+0x00`              | u8   | class_type    | Class ID, unique |
| `+0x01`              | str8 | from_sequence | Scene file with `_From_` in its name |
| `from_sequence+0x00` | str8 | to_sequence   | Scene file with `_To_` in its name |

## Notes

- Every `class_type` of client 3561 has a class name in LOC type 21.
- The files of two classes break the name pattern: `Seraph_From_Based.XML` and
  `Agent_From_Based.XML`, where the others end in `_Base.XML`.
