# `siegeobjectmaxcount.bss` Format

## Purpose

How many objects of each type a guild can build in a siege. The file is one
u8 per siege object type, up to the string table, with no count. Client 3302
and later do not ship it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------- | ----- | ------- | --------- |
| 1      | 1519 and later | `siegeobjectmaxcount.bss` | 54    | 38 Row  | 1         |

| Layout | File                      | Known         | Unknown    |
| ------ | ------------------------- | ------------- | ---------- |
| 1      | `siegeobjectmaxcount.bss` | 54 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `8aaec116b26d`  |
| 3561   | No file  | `8aaec116b26d`  |
| 3537   | No file  | `8aaec116b26d`  |
| 3483   | No file  | `8aaec116b26d`  |
| 3482   | No file  | `8aaec116b26d`  |
| 3474   | No file  | `8aaec116b26d`  |
| 3473   | No file  | `8aaec116b26d`  |
| 3464   | No file  | `8aaec116b26d`  |
| 3458   | No file  | `8aaec116b26d`  |
| 3454   | No file  | `8aaec116b26d`  |
| 3444   | No file  | `8aaec116b26d`  |
| 3435   | No file  | `8aaec116b26d`  |
| 3426   | No file  | `8aaec116b26d`  |
| 3418   | No file  | `8aaec116b26d`  |
| 3412   | No file  | `8aaec116b26d`  |
| 3402   | No file  | `8aaec116b26d`  |
| 3396   | No file  | `8aaec116b26d`  |
| 3387   | No file  | `8aaec116b26d`  |
| 3381   | No file  | `8aaec116b26d`  |
| 3373   | No file  | `8aaec116b26d`  |
| 3364   | No file  | `8aaec116b26d`  |
| 3356   | No file  | `8aaec116b26d`  |
| 3349   | No file  | `8aaec116b26d`  |
| 3342   | No file  | `8aaec116b26d`  |
| 3335   | No file  | `8aaec116b26d`  |
| 3326   | No file  | `8aaec116b26d`  |
| 3321   | No file  | `8aaec116b26d`  |
| 3314   | No file  | `8aaec116b26d`  |
| 3303   | No file  | `8aaec116b26d`  |
| 3302   | No file  | `8aaec116b26d`  |
| 3293   | Layout 1 | `8aaec116b26d`  |
| 3283   | Layout 1 | `8aaec116b26d`  |
| 3275   | Layout 1 | `8aaec116b26d`  |
| 3267   | Layout 1 | `8aaec116b26d`  |
| 3258   | Layout 1 | `8aaec116b26d`  |
| 3251   | Layout 1 | `8aaec116b26d`  |
| 3242   | Layout 1 | `8aaec116b26d`  |
| 3235   | Layout 1 | `8aaec116b26d`  |
| 3229   | Layout 1 | `8aaec116b26d`  |
| 3212   | Layout 1 | `8aaec116b26d`  |
| 3203   | Layout 1 | `8aaec116b26d`  |
| 3193   | Layout 1 | `8aaec116b26d`  |
| 3186   | Layout 1 | `8aaec116b26d`  |
| 3177   | Layout 1 | `8aaec116b26d`  |
| 3169   | Layout 1 | `8aaec116b26d`  |
| 3158   | Layout 1 | `8aaec116b26d`  |
| 3151   | Layout 1 | `8aaec116b26d`  |
| 3144   | Layout 1 | `8aaec116b26d`  |
| 3133   | Layout 1 | `8aaec116b26d`  |
| 3125   | Layout 1 | `8aaec116b26d`  |
| 3118   | Layout 1 | `8aaec116b26d`  |
| 3111   | Layout 1 | `8aaec116b26d`  |
| 3103   | Layout 1 | `8aaec116b26d`  |
| 3095   | Layout 1 | `8aaec116b26d`  |
| 3086   | Layout 1 | `8aaec116b26d`  |
| 3072   | Layout 1 | `8aaec116b26d`  |
| 3062   | Layout 1 | `8aaec116b26d`  |
| 3052   | Layout 1 | `8aaec116b26d`  |
| 3045   | Layout 1 | `8aaec116b26d`  |
| 3037   | Layout 1 | `8aaec116b26d`  |
| 3030   | Layout 1 | `8aaec116b26d`  |
| 3021   | Layout 1 | `8aaec116b26d`  |
| 3012   | Layout 1 | `8aaec116b26d`  |
| 3002   | Layout 1 | `8aaec116b26d`  |
| 2995   | Layout 1 | `8aaec116b26d`  |
| 2987   | Layout 1 | `8aaec116b26d`  |
| 2978   | Layout 1 | `8aaec116b26d`  |
| 2970   | Layout 1 | `8aaec116b26d`  |
| 2959   | Layout 1 | `8aaec116b26d`  |
| 2951   | Layout 1 | `8aaec116b26d`  |
| 2942   | Layout 1 | `8aaec116b26d`  |
| 2935   | Layout 1 | `8aaec116b26d`  |
| 2932   | Layout 1 | `8aaec116b26d`  |
| 2923   | Layout 1 | `8aaec116b26d`  |
| 2919   | Layout 1 | `8aaec116b26d`  |
| 2907   | Layout 1 | `8aaec116b26d`  |
| 2900   | Layout 1 | `8aaec116b26d`  |
| 2891   | Layout 1 | `8aaec116b26d`  |
| 2882   | Layout 1 | `8aaec116b26d`  |
| 2872   | Layout 1 | `8aaec116b26d`  |
| 2863   | Layout 1 | `8aaec116b26d`  |
| 2855   | Layout 1 | `8aaec116b26d`  |
| 2849   | Layout 1 | `8aaec116b26d`  |
| 2844   | Layout 1 | `8aaec116b26d`  |
| 2834   | Layout 1 | `8aaec116b26d`  |
| 2825   | Layout 1 | `8aaec116b26d`  |
| 2819   | Layout 1 | `8aaec116b26d`  |
| 2811   | Layout 1 | `8aaec116b26d`  |
| 2803   | Layout 1 | `8aaec116b26d`  |
| 2794   | Layout 1 | `8aaec116b26d`  |
| 2783   | Layout 1 | `8aaec116b26d`  |
| 2774   | Layout 1 | `8aaec116b26d`  |
| 2765   | Layout 1 | `8aaec116b26d`  |
| 2756   | Layout 1 | `8aaec116b26d`  |
| 2750   | Layout 1 | `8aaec116b26d`  |
| 2743   | Layout 1 | `8aaec116b26d`  |
| 2736   | Layout 1 | `8aaec116b26d`  |
| 2726   | Layout 1 | `8aaec116b26d`  |
| 2717   | Layout 1 | `8aaec116b26d`  |
| 2709   | Layout 1 | `8aaec116b26d`  |
| 2703   | Layout 1 | `8aaec116b26d`  |
| 2695   | Layout 1 | `8aaec116b26d`  |
| 2684   | Layout 1 | `8aaec116b26d`  |
| 2672   | Layout 1 | `8aaec116b26d`  |
| 2665   | Layout 1 | `8aaec116b26d`  |
| 2657   | Layout 1 | `8aaec116b26d`  |
| 2649   | Layout 1 | `8aaec116b26d`  |
| 2644   | Layout 1 | `8aaec116b26d`  |
| 2637   | Layout 1 | `8aaec116b26d`  |
| 2629   | Layout 1 | `8aaec116b26d`  |
| 2619   | Layout 1 | `8aaec116b26d`  |
| 2612   | Layout 1 | `8aaec116b26d`  |
| 2606   | Layout 1 | `8aaec116b26d`  |
| 2602   | Layout 1 | `8aaec116b26d`  |
| 2601   | Layout 1 | `8aaec116b26d`  |
| 2592   | Layout 1 | `8aaec116b26d`  |
| 2583   | Layout 1 | `8aaec116b26d`  |
| 2575   | Layout 1 | `8aaec116b26d`  |
| 2567   | Layout 1 | `8aaec116b26d`  |
| 2560   | Layout 1 | `8aaec116b26d`  |
| 2553   | Layout 1 | `8aaec116b26d`  |
| 2545   | Layout 1 | `8aaec116b26d`  |
| 2538   | Layout 1 | `8aaec116b26d`  |
| 2529   | Layout 1 | `8aaec116b26d`  |
| 2519   | Layout 1 | `8aaec116b26d`  |
| 2513   | Layout 1 | `8aaec116b26d`  |
| 2510   | Layout 1 | `8aaec116b26d`  |
| 2507   | Layout 1 | `8aaec116b26d`  |
| 2503   | Layout 1 | `8aaec116b26d`  |
| 2498   | Layout 1 | `8aaec116b26d`  |
| 2492   | Layout 1 | `8aaec116b26d`  |
| 2487   | Layout 1 | `8aaec116b26d`  |
| 2480   | Layout 1 | `8aaec116b26d`  |
| 2474   | Layout 1 | `8aaec116b26d`  |
| 2468   | Layout 1 | `8aaec116b26d`  |
| 2460   | Layout 1 | `8aaec116b26d`  |
| 2453   | Layout 1 | `8aaec116b26d`  |
| 2444   | Layout 1 | `8aaec116b26d`  |
| 2438   | Layout 1 | `8aaec116b26d`  |
| 2434   | Layout 1 | `8aaec116b26d`  |
| 2429   | Layout 1 | `8aaec116b26d`  |
| 2421   | Layout 1 | `8aaec116b26d`  |
| 2414   | Layout 1 | `8aaec116b26d`  |
| 2407   | Layout 1 | `8aaec116b26d`  |
| 2401   | Layout 1 | `8aaec116b26d`  |
| 2397   | Layout 1 | `8aaec116b26d`  |
| 2393   | Layout 1 | `8aaec116b26d`  |
| 2384   | Layout 1 | `8aaec116b26d`  |
| 2378   | Layout 1 | `8aaec116b26d`  |
| 2372   | Layout 1 | `8aaec116b26d`  |
| 2358   | Layout 1 | `8aaec116b26d`  |
| 2352   | Layout 1 | `8aaec116b26d`  |
| 2347   | Layout 1 | `8aaec116b26d`  |
| 2343   | Layout 1 | `8aaec116b26d`  |
| 2335   | Layout 1 | `8aaec116b26d`  |
| 2327   | Layout 1 | `8aaec116b26d`  |
| 2324   | Layout 1 | `8aaec116b26d`  |
| 2319   | Layout 1 | `8aaec116b26d`  |
| 2313   | Layout 1 | `8aaec116b26d`  |
| 2308   | Layout 1 | `8aaec116b26d`  |
| 2302   | Layout 1 | `8aaec116b26d`  |
| 2295   | Layout 1 | `8aaec116b26d`  |
| 2290   | Layout 1 | `8aaec116b26d`  |
| 2284   | Layout 1 | `8aaec116b26d`  |
| 2276   | Layout 1 | `8aaec116b26d`  |
| 2269   | Layout 1 | `8aaec116b26d`  |
| 2259   | Layout 1 | `8aaec116b26d`  |
| 2250   | Layout 1 | `8aaec116b26d`  |
| 2243   | Layout 1 | `8aaec116b26d`  |
| 2235   | Layout 1 | `8aaec116b26d`  |
| 2229   | Layout 1 | `8aaec116b26d`  |
| 2224   | Layout 1 | `8aaec116b26d`  |
| 2218   | Layout 1 | `8aaec116b26d`  |
| 2215   | Layout 1 | `8aaec116b26d`  |
| 2207   | Layout 1 | `8aaec116b26d`  |
| 2203   | Layout 1 | `8aaec116b26d`  |
| 2196   | Layout 1 | `8aaec116b26d`  |
| 2192   | Layout 1 | `8aaec116b26d`  |
| 2189   | Layout 1 | `8aaec116b26d`  |
| 2183   | Layout 1 | `8aaec116b26d`  |
| 2179   | Layout 1 | `8aaec116b26d`  |
| 2171   | Layout 1 | `8aaec116b26d`  |
| 2163   | Layout 1 | `8aaec116b26d`  |
| 2156   | Layout 1 | `8aaec116b26d`  |
| 2151   | Layout 1 | `8aaec116b26d`  |
| 2147   | Layout 1 | `8aaec116b26d`  |
| 2142   | Layout 1 | `8aaec116b26d`  |
| 2138   | Layout 1 | `8aaec116b26d`  |
| 2134   | Layout 1 | `8aaec116b26d`  |
| 2130   | Layout 1 | `8aaec116b26d`  |
| 2122   | Layout 1 | `8aaec116b26d`  |
| 2107   | Layout 1 | `8aaec116b26d`  |
| 2098   | Layout 1 | `8aaec116b26d`  |
| 2089   | Layout 1 | `8aaec116b26d`  |
| 2081   | Layout 1 | `8aaec116b26d`  |
| 2073   | Layout 1 | `8aaec116b26d`  |
| 2067   | Layout 1 | `8aaec116b26d`  |
| 2063   | Layout 1 | `8aaec116b26d`  |
| 2059   | Layout 1 | `8aaec116b26d`  |
| 2052   | Layout 1 | `8aaec116b26d`  |
| 2044   | Layout 1 | `8aaec116b26d`  |
| 2039   | Layout 1 | `8aaec116b26d`  |
| 2032   | Layout 1 | `8aaec116b26d`  |
| 2025   | Layout 1 | `8aaec116b26d`  |
| 2011   | Layout 1 | `8aaec116b26d`  |
| 2005   | Layout 1 | `8aaec116b26d`  |
| 2000   | Layout 1 | `8aaec116b26d`  |
| 1996   | Layout 1 | `8aaec116b26d`  |
| 1991   | Layout 1 | `8aaec116b26d`  |
| 1985   | Layout 1 | `8aaec116b26d`  |
| 1980   | Layout 1 | `8aaec116b26d`  |
| 1969   | Layout 1 | `8aaec116b26d`  |
| 1964   | Layout 1 | `8aaec116b26d`  |
| 1958   | Layout 1 | `8aaec116b26d`  |
| 1950   | Layout 1 | `8aaec116b26d`  |
| 1945   | Layout 1 | `8aaec116b26d`  |
| 1937   | Layout 1 | `8aaec116b26d`  |
| 1933   | Layout 1 | `8aaec116b26d`  |
| 1927   | Layout 1 | `8aaec116b26d`  |
| 1921   | Layout 1 | `8aaec116b26d`  |
| 1914   | Layout 1 | `8aaec116b26d`  |
| 1908   | Layout 1 | `8aaec116b26d`  |
| 1897   | Layout 1 | `8aaec116b26d`  |
| 1892   | Layout 1 | `8aaec116b26d`  |
| 1886   | Layout 1 | `8aaec116b26d`  |
| 1881   | Layout 1 | `8aaec116b26d`  |
| 1871   | Layout 1 | `8aaec116b26d`  |
| 1866   | Layout 1 | `8aaec116b26d`  |
| 1862   | Layout 1 | `8aaec116b26d`  |
| 1854   | Layout 1 | `8aaec116b26d`  |
| 1846   | Layout 1 | `8aaec116b26d`  |
| 1838   | Layout 1 | `8aaec116b26d`  |
| 1832   | Layout 1 | `8aaec116b26d`  |
| 1826   | Layout 1 | `8aaec116b26d`  |
| 1822   | Layout 1 | `8aaec116b26d`  |
| 1818   | Layout 1 | `8aaec116b26d`  |
| 1804   | Layout 1 | `8aaec116b26d`  |
| 1794   | Layout 1 | `8aaec116b26d`  |
| 1790   | Layout 1 | `8aaec116b26d`  |
| 1784   | Layout 1 | `8aaec116b26d`  |
| 1774   | Layout 1 | `8aaec116b26d`  |
| 1771   | Layout 1 | `8aaec116b26d`  |
| 1762   | Layout 1 | `8aaec116b26d`  |
| 1759   | Layout 1 | `8aaec116b26d`  |
| 1754   | Layout 1 | `8aaec116b26d`  |
| 1749   | Layout 1 | `8aaec116b26d`  |
| 1743   | Layout 1 | `8aaec116b26d`  |
| 1737   | Layout 1 | `8aaec116b26d`  |
| 1731   | Layout 1 | `8aaec116b26d`  |
| 1725   | Layout 1 | `8aaec116b26d`  |
| 1717   | Layout 1 | `8aaec116b26d`  |
| 1710   | Layout 1 | `8aaec116b26d`  |
| 1704   | Layout 1 | `8aaec116b26d`  |
| 1698   | Layout 1 | `8aaec116b26d`  |
| 1690   | Layout 1 | `8aaec116b26d`  |
| 1685   | Layout 1 | `8aaec116b26d`  |
| 1680   | Layout 1 | `8aaec116b26d`  |
| 1674   | Layout 1 | `8aaec116b26d`  |
| 1668   | Layout 1 | `8aaec116b26d`  |
| 1659   | Layout 1 | `8aaec116b26d`  |
| 1649   | Layout 1 | `8aaec116b26d`  |
| 1642   | Layout 1 | `8aaec116b26d`  |
| 1636   | Layout 1 | `8aaec116b26d`  |
| 1628   | Layout 1 | `8aaec116b26d`  |
| 1622   | Layout 1 | `8aaec116b26d`  |
| 1614   | Layout 1 | `8aaec116b26d`  |
| 1608   | Layout 1 | `8aaec116b26d`  |
| 1602   | Layout 1 | `8aaec116b26d`  |
| 1598   | Layout 1 | `8aaec116b26d`  |
| 1594   | Layout 1 | `8aaec116b26d`  |
| 1590   | Layout 1 | `8aaec116b26d`  |
| 1587   | Layout 1 | `8aaec116b26d`  |
| 1584   | Layout 1 | `8aaec116b26d`  |
| 1579   | Layout 1 | `8aaec116b26d`  |
| 1572   | Layout 1 | `8aaec116b26d`  |
| 1565   | Layout 1 | `8aaec116b26d`  |
| 1559   | Layout 1 | `8aaec116b26d`  |
| 1554   | Layout 1 | `8aaec116b26d`  |
| 1547   | Layout 1 | `8aaec116b26d`  |
| 1537   | Layout 1 | `8aaec116b26d`  |
| 1529   | Layout 1 | `8aaec116b26d`  |
| 1524   | Layout 1 | `8aaec116b26d`  |
| 1519   | Layout 1 | `8aaec116b26d`  |
| 1509   | No file  | `8aaec116b26d`  |
| 1506   | No file  | `8aaec116b26d`  |
| 1504   | No file  | `8aaec116b26d`  |
| 1500   | No file  | `8aaec116b26d`  |
| 1493   | No file  | `8aaec116b26d`  |
| 1489   | No file  | `8aaec116b26d`  |
| 1485   | No file  | `8aaec116b26d`  |
| 1481   | No file  | `8aaec116b26d`  |
| 1474   | No file  | `8aaec116b26d`  |
| 1466   | No file  | `8aaec116b26d`  |
| 1462   | No file  | `8aaec116b26d`  |
| 1459   | No file  | `8aaec116b26d`  |
| 1453   | No file  | `8aaec116b26d`  |
| 1450   | No file  | `8aaec116b26d`  |
| 1445   | No file  | `8aaec116b26d`  |
| 1439   | No file  | `8aaec116b26d`  |
| 1433   | No file  | `8aaec116b26d`  |
| 1430   | No file  | `8aaec116b26d`  |
| 1426   | No file  | `8aaec116b26d`  |
| 1421   | No file  | `8aaec116b26d`  |
| 1417   | No file  | `8aaec116b26d`  |
| 1416   | No file  | `8aaec116b26d`  |
| 1409   | No file  | `8aaec116b26d`  |
| 1405   | No file  | `8aaec116b26d`  |
| 1401   | No file  | `8aaec116b26d`  |
| 1396   | No file  | `8aaec116b26d`  |
| 1391   | No file  | `8aaec116b26d`  |
| 1390   | No file  | `8aaec116b26d`  |
| 1386   | No file  | `8aaec116b26d`  |
| 1381   | No file  | `8aaec116b26d`  |
| 1379   | No file  | `8aaec116b26d`  |
| 1372   | No file  | `8aaec116b26d`  |
| 1366   | No file  | `8aaec116b26d`  |
| 1364   | No file  | `8aaec116b26d`  |
| 1363   | No file  | `8aaec116b26d`  |
| 1360   | No file  | `8aaec116b26d`  |
| 1358   | No file  | `8aaec116b26d`  |
| 1355   | No file  | `8aaec116b26d`  |
| 1351   | No file  | `8aaec116b26d`  |
| 1348   | No file  | `8aaec116b26d`  |
| 1346   | No file  | `8aaec116b26d`  |
| 1341   | No file  | `8aaec116b26d`  |
| 1340   | No file  | `8aaec116b26d`  |
| 1338   | No file  | `8aaec116b26d`  |
| 1335   | No file  | `8aaec116b26d`  |
| 1333   | No file  | `8aaec116b26d`  |
| 1329   | No file  | `8aaec116b26d`  |
| 1327   | No file  | `8aaec116b26d`  |
| 1324   | No file  | `8aaec116b26d`  |
| 1321   | No file  | `8aaec116b26d`  |
| 1319   | No file  | `8aaec116b26d`  |
| 1318   | No file  | `8aaec116b26d`  |
| 1316   | No file  | `8aaec116b26d`  |
| 1313   | No file  | `8aaec116b26d`  |
| 1311   | No file  | `8aaec116b26d`  |
| 1309   | No file  | `8aaec116b26d`  |
| 1304   | No file  | `8aaec116b26d`  |
| 1292   | No file  | `8aaec116b26d`  |
| 1286   | No file  | `8aaec116b26d`  |
| 1280   | No file  | `8aaec116b26d`  |
| 1276   | No file  | `8aaec116b26d`  |
| 1267   | No file  | `8aaec116b26d`  |
| 1261   | No file  | `8aaec116b26d`  |
| 1256   | No file  | `8aaec116b26d`  |
| 1250   | No file  | `8aaec116b26d`  |
| 1246   | No file  | `8aaec116b26d`  |
| 1239   | No file  | `8aaec116b26d`  |
| 1230   | No file  | `8aaec116b26d`  |
| 1226   | No file  | `8aaec116b26d`  |
| 1220   | No file  | `8aaec116b26d`  |
| 1217   | No file  | `8aaec116b26d`  |
| 1211   | No file  | `8aaec116b26d`  |
| 1210   | No file  | `8aaec116b26d`  |
| 1208   | No file  | `8aaec116b26d`  |
| 1203   | No file  | `8aaec116b26d`  |
| 1197   | No file  | `8aaec116b26d`  |
| 1194   | No file  | `8aaec116b26d`  |
| 1192   | No file  | `8aaec116b26d`  |
| 1187   | No file  | `8aaec116b26d`  |
| 1183   | No file  | `8aaec116b26d`  |
| 1177   | No file  | `8aaec116b26d`  |
| 1173   | No file  | `8aaec116b26d`  |
| 1167   | No file  | `8aaec116b26d`  |
| 1164   | No file  | `8aaec116b26d`  |
| 1156   | No file  | `8aaec116b26d`  |
| 1149   | No file  | `8aaec116b26d`  |
| 1144   | No file  | `8aaec116b26d`  |
| 1137   | No file  | `8aaec116b26d`  |
| 1132   | No file  | `8aaec116b26d`  |
| 1127   | No file  | `8aaec116b26d`  |
| 1122   | No file  | `8aaec116b26d`  |
| 1118   | No file  | `8aaec116b26d`  |
| 1114   | No file  | `8aaec116b26d`  |
| 1109   | No file  | `8aaec116b26d`  |
| 1102   | No file  | `8aaec116b26d`  |
| 1096   | No file  | `8aaec116b26d`  |
| 1088   | No file  | `8aaec116b26d`  |
| 1081   | No file  | `8aaec116b26d`  |
| 1076   | No file  | `8aaec116b26d`  |
| 1069   | No file  | `8aaec116b26d`  |
| 1064   | No file  | `8aaec116b26d`  |
| 1058   | No file  | `8aaec116b26d`  |
| 1051   | No file  | `8aaec116b26d`  |
| 1044   | No file  | `8aaec116b26d`  |
| 1036   | No file  | `8aaec116b26d`  |
| 1026   | No file  | `8aaec116b26d`  |
| 1016   | No file  | `8aaec116b26d`  |
| 1009   | No file  | `8aaec116b26d`  |
| 1005   | No file  | `8aaec116b26d`  |
| 1000   | No file  | `8aaec116b26d`  |
| 998    | No file  | `8aaec116b26d`  |
| 990    | No file  | `8aaec116b26d`  |
| 979    | No file  | `8aaec116b26d`  |
| 972    | No file  | `8aaec116b26d`  |
| 963    | No file  | `8aaec116b26d`  |
| 955    | No file  | `8aaec116b26d`  |
| 946    | No file  | `8aaec116b26d`  |
| 938    | No file  | `8aaec116b26d`  |
| 927    | No file  | `8aaec116b26d`  |
| 911    | No file  | `8aaec116b26d`  |
| 904    | No file  | `8aaec116b26d`  |
| 899    | No file  | `8aaec116b26d`  |
| 894    | No file  | `8aaec116b26d`  |
| 885    | No file  | `8aaec116b26d`  |
| 879    | No file  | `8aaec116b26d`  |
| 872    | No file  | `8aaec116b26d`  |
| 864    | No file  | `8aaec116b26d`  |
| 855    | No file  | `8aaec116b26d`  |
| 853    | No file  | `8aaec116b26d`  |
| 845    | No file  | `8aaec116b26d`  |
| 837    | No file  | `8aaec116b26d`  |
| 829    | No file  | `8aaec116b26d`  |
| 822    | No file  | `8aaec116b26d`  |
| 814    | No file  | `8aaec116b26d`  |
| 805    | No file  | `8aaec116b26d`  |
| 794    | No file  | `8aaec116b26d`  |
| 787    | No file  | `8aaec116b26d`  |
| 780    | No file  | `8aaec116b26d`  |
| 771    | No file  | `8aaec116b26d`  |
| 760    | No file  | `8aaec116b26d`  |
| 748    | No file  | `8aaec116b26d`  |
| 741    | No file  | `8aaec116b26d`  |
| 736    | No file  | `8aaec116b26d`  |
| 731    | No file  | `8aaec116b26d`  |
| 723    | No file  | `8aaec116b26d`  |
| 711    | No file  | `8aaec116b26d`  |
| 707    | No file  | `8aaec116b26d`  |
| 697    | No file  | `8aaec116b26d`  |
| 689    | No file  | `8aaec116b26d`  |
| 683    | No file  | `8aaec116b26d`  |
| 678    | No file  | `8aaec116b26d`  |
| 670    | No file  | `8aaec116b26d`  |
| 661    | No file  | `8aaec116b26d`  |
| 656    | No file  | `8aaec116b26d`  |
| 652    | No file  | `8aaec116b26d`  |
| 643    | No file  | `8aaec116b26d`  |
| 637    | No file  | `8aaec116b26d`  |
| 630    | No file  | `8aaec116b26d`  |
| 627    | No file  | `8aaec116b26d`  |
| 621    | No file  | `8aaec116b26d`  |
| 617    | No file  | `8aaec116b26d`  |
| 615    | No file  | `8aaec116b26d`  |
| 606    | No file  | `8aaec116b26d`  |
| 599    | No file  | `8aaec116b26d`  |
| 592    | No file  | `8aaec116b26d`  |
| 586    | No file  | `8aaec116b26d`  |
| 577    | No file  | `8aaec116b26d`  |
| 569    | No file  | `8aaec116b26d`  |
| 561    | No file  | `8aaec116b26d`  |
| 554    | No file  | `8aaec116b26d`  |
| 542    | No file  | `8aaec116b26d`  |
| 532    | No file  | `8aaec116b26d`  |
| 531    | No file  | `8aaec116b26d`  |
| 526    | No file  | `8aaec116b26d`  |
| 521    | No file  | `8aaec116b26d`  |
| 517    | No file  | `8aaec116b26d`  |
| 510    | No file  | `8aaec116b26d`  |
| 508    | No file  | `8aaec116b26d`  |
| 504    | No file  | `8aaec116b26d`  |
| 497    | No file  | `8aaec116b26d`  |
| 491    | No file  | `8aaec116b26d`  |
| 485    | No file  | `8aaec116b26d`  |
| 478    | No file  | `8aaec116b26d`  |
| 472    | No file  | `8aaec116b26d`  |
| 466    | No file  | `8aaec116b26d`  |
| 457    | No file  | `8aaec116b26d`  |
| 452    | No file  | `8aaec116b26d`  |
| 449    | No file  | `8aaec116b26d`  |
| 435    | No file  | `8aaec116b26d`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset      | Type               | Field        | Notes                                         |
| ----------- | ------------------ | ------------ | --------------------------------------------- |
| `+0x00`     | char[4]            | magic        | ASCII `PABR`                                  |
| `+0x04`     | Row[..table_start] | rows         | One per siege object type, from type `0`      |
| `rows+0x00` | String Table       | string_table | See String Table                              |
| `EOF-0x08`  | u32                | table_start  | Offset of the string table, where `rows` ends |
| `EOF-0x04`  | u32                | zero         | Always `0`                                    |

### Row (1 byte)

| Offset  | Type | Field     | Notes                                                        |
| ------- | ---- | --------- | ------------------------------------------------------------ |
| `+0x00` | u8   | max_count | Most objects of the type over all forts of a guild. `0` has no limit here |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Object Types

The number of types changes with the client: 35 on client 1519, 36 on 1524 to
1590, 37 on 1594 to 2243, 41 on 2259 to 2313, and 38 on 2250 and from 2319
on. Four types have a limit on every client: type 11 (`6`), 17 (`10`), 18
(`20`, `30` on client 1519) and 26 (`10`).

The meanings are my translation of the developer comment on `Type`. The columns
of the `Object_Table` sheet have the same numbers in the game code of client
1784:

| Type    | Meaning                                                      | `SiegeObjectType_...` column |
| ------- | ------------------------------------------------------------ | ---------------------------- |
| 0, 1, 2 | Tent, fixed house, house or workshop installation            | -                            |
| 3       | Barricade                                                    | `Baricade`                   |
| 4 to 9  | Siege tent, inn, fortress, trap, small second league fortress, annex | -                            |
| 10      | Recovery centre                                              | `Healling`                   |
| 11      | Cannon observatory                                           | `Cannon`                     |
| 12      | Elephant nursery                                             | `Elephant`                   |
| 13      | Fortress repair shop                                         | `Repair`                     |
| 14      | Mine workshop                                                | `Mine`                       |
| 15      | Bomb workshop                                                | `Bomb`                       |
| 16      | Tank workshop                                                | `Tank`                       |
| 17      | Rocket launcher                                              | `Catapult`                   |
| 18      | Flame tower                                                  | `Flame`                      |
| 19      | Supply depot                                                 | `SupplyBase`                 |
| 20      | Wooden fence gate                                            | `BaricadeDoor`               |
| 21      | Wooden fence                                                 | `WoodenFenceBase`            |
| 22      | Siege defence tower                                          | `DefenceTower`               |
| 23      | Medium siege tower workshop                                  | `SiegeTower`                 |
| 24      | Large siege tower workshop                                   | `LargeSiegeTower`            |
| 25      | Outpost                                                      | `AdvancedBase`               |
| 26      | Outpost workshop, or flag tower                              | `AdvancedBaseTower`          |
| 27, 28  | Savage Rift rocket launcher and flame tower, Savage Rift barricade | -                            |
| 29      | Ballista workshop                                            | `BallistaFactory`            |
| 30      | Resource workshop                                            | `ResourceFactory`            |
| 31      | War enhancement lab                                          | `PlayerUpgradeBuilding`      |
| 32      | Strategic skill support centre                               | `SiegeSkillBuilding`         |
| 33      | Ogre workshop                                                | `OgreBuilding`               |
| 34      | Shield or fence of a Shai skill                              | -                            |
| 35      | -                                                            | `AutoFlameBuilding`          |

## Field Names

The `SiegeObjectTotalLimit` sheet of the version 1784 server datasheets has
the columns `Type` and `Count`. Its nine rows equal the client 1784 file at
the position of their `Type`. The other types are `0` in the file, which does not
forbid them: by the comment on `Count`, the limit per fort in `Object_Table`
applies then. A number is the most a guild can hold over all its forts.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/siegeoption_tables.py`.

## Open Questions

### Type 36 and Up

The comment names the types up to 34 and `Object_Table` one more. Type 36 of
clients 1594 to 2243 and the types newer clients add have no name.
