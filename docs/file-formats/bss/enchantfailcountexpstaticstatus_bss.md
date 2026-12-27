# `enchantfailcountexpstaticstatus.bss` Format

## Purpose

A table keyed by enhancement fail stack. On client 3474 each record holds one
`stack` and, for every feed key and enhancement level of
[fairyfeedenchantfailcount.bss](fairyfeedenchantfailcount_bss.md), a value
that falls as the stack rises and is non-zero only inside that entry's stack
range (see Stack Ranges). Client 1784 ships a different table under the same
stem: the EXP needed per fail stack, from the `FairyFeed_Range` developer
sheet (Layout 1).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                         | Bytes  | Records                              | Row bytes |
| ------ | -------------- | -------------------------------------------- | ------ | ------------------------------------ | --------- |
| 2      | 1081 and later | `enchantfailcountexpstaticstatus.bss`        | 39,620 | 3,600 Entry, 2,800 Group, 400 Record | 5         |
| 1      | 1286 to 3212   | `enchantfailcountexpstaticstatus.dbss`       | 5,140  | 321 Row                              | 16        |
| 1      | 1286 to 3212   | `enchantfailcountexpstaticstatusoffset.dbss` | 5,140  | 321 Offset Row                       | 16        |

| Layout | File                                         | Known            | Unknown          |
| ------ | -------------------------------------------- | ---------------- | ---------------- |
| 2      | `enchantfailcountexpstaticstatus.bss`        | 25,220 B (63.7%) | 14,400 B (36.3%) |
| 1      | `enchantfailcountexpstaticstatus.dbss`       | 5,140 B (100.0%) | 0 B (0.0%)       |
| 1      | `enchantfailcountexpstaticstatusoffset.dbss` | 5,140 B (100.0%) | 0 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `370171c79b81`  |
| 3537   | Layout 2             | `370171c79b81`  |
| 3483   | Layout 2             | `370171c79b81`  |
| 3482   | Layout 2             | `370171c79b81`  |
| 3474   | Layout 2             | `370171c79b81`  |
| 3473   | Layout 2             | `370171c79b81`  |
| 3464   | Layout 2             | `370171c79b81`  |
| 3458   | Layout 2             | `370171c79b81`  |
| 3454   | Layout 2             | `370171c79b81`  |
| 3444   | Layout 2             | `370171c79b81`  |
| 3435   | Layout 2             | `370171c79b81`  |
| 3426   | Layout 2             | `370171c79b81`  |
| 3418   | Layout 2             | `370171c79b81`  |
| 3412   | Layout 2             | `370171c79b81`  |
| 3402   | Layout 2             | `370171c79b81`  |
| 3396   | Layout 2             | `370171c79b81`  |
| 3387   | Layout 2             | `370171c79b81`  |
| 3381   | Layout 2             | `370171c79b81`  |
| 3373   | Layout 2             | `370171c79b81`  |
| 3364   | Layout 2             | `370171c79b81`  |
| 3356   | Layout 2             | `370171c79b81`  |
| 3349   | Layout 2             | `370171c79b81`  |
| 3342   | Layout 2             | `370171c79b81`  |
| 3335   | Layout 2             | `370171c79b81`  |
| 3326   | Layout 2             | `370171c79b81`  |
| 3321   | Layout 2             | `370171c79b81`  |
| 3314   | Layout 2             | `370171c79b81`  |
| 3303   | Layout 2             | `370171c79b81`  |
| 3302   | Layout 2             | `370171c79b81`  |
| 3293   | Layout 2             | `370171c79b81`  |
| 3283   | Layout 2             | `370171c79b81`  |
| 3275   | Layout 2             | `370171c79b81`  |
| 3267   | Layout 2             | `370171c79b81`  |
| 3258   | Layout 2             | `370171c79b81`  |
| 3251   | Layout 2             | `370171c79b81`  |
| 3242   | Layout 2             | `370171c79b81`  |
| 3235   | Layout 2             | `370171c79b81`  |
| 3229   | Layout 2             | `370171c79b81`  |
| 3212   | Layout 1             | `370171c79b81`  |
| 3203   | Layout 1             | `370171c79b81`  |
| 3193   | Layout 1             | `370171c79b81`  |
| 3186   | Layout 1             | `370171c79b81`  |
| 3177   | Layout 1             | `370171c79b81`  |
| 3169   | Layout 1             | `370171c79b81`  |
| 3158   | Layout 1             | `370171c79b81`  |
| 3151   | Layout 1             | `370171c79b81`  |
| 3144   | Layout 1             | `370171c79b81`  |
| 3133   | Layout 1             | `370171c79b81`  |
| 3125   | Layout 1             | `370171c79b81`  |
| 3118   | Layout 1             | `370171c79b81`  |
| 3111   | Layout 1             | `370171c79b81`  |
| 3103   | Layout 1             | `370171c79b81`  |
| 3095   | Layout 1             | `370171c79b81`  |
| 3086   | Layout 1             | `370171c79b81`  |
| 3072   | Layout 1             | `370171c79b81`  |
| 3062   | Layout 1             | `370171c79b81`  |
| 3052   | Layout 1             | `370171c79b81`  |
| 3045   | Layout 1             | `370171c79b81`  |
| 3037   | Layout 1             | `370171c79b81`  |
| 3030   | Layout 1             | `370171c79b81`  |
| 3021   | Layout 1             | `370171c79b81`  |
| 3012   | Layout 1             | `370171c79b81`  |
| 3002   | Layout 1             | `370171c79b81`  |
| 2995   | Layout 1             | `370171c79b81`  |
| 2987   | Layout 1             | `370171c79b81`  |
| 2978   | Layout 1             | `370171c79b81`  |
| 2970   | Layout 1             | `370171c79b81`  |
| 2959   | Layout 1             | `370171c79b81`  |
| 2951   | Layout 1             | `370171c79b81`  |
| 2942   | Layout 1             | `370171c79b81`  |
| 2935   | Layout 1             | `370171c79b81`  |
| 2932   | Layout 1             | `370171c79b81`  |
| 2923   | Layout 1             | `370171c79b81`  |
| 2919   | Layout 1             | `370171c79b81`  |
| 2907   | Layout 1             | `370171c79b81`  |
| 2900   | Layout 1             | `370171c79b81`  |
| 2891   | Layout 1             | `370171c79b81`  |
| 2882   | Layout 1             | `370171c79b81`  |
| 2872   | Layout 1             | `370171c79b81`  |
| 2863   | Layout 1             | `370171c79b81`  |
| 2855   | Layout 1             | `370171c79b81`  |
| 2849   | Layout 1             | `370171c79b81`  |
| 2844   | Layout 1             | `370171c79b81`  |
| 2834   | Layout 1             | `370171c79b81`  |
| 2825   | Layout 1             | `370171c79b81`  |
| 2819   | Layout 1             | `370171c79b81`  |
| 2811   | Layout 1             | `370171c79b81`  |
| 2803   | Layout 1             | `370171c79b81`  |
| 2794   | Layout 1             | `370171c79b81`  |
| 2783   | Layout 1             | `370171c79b81`  |
| 2774   | Layout 1             | `370171c79b81`  |
| 2765   | Layout 1             | `370171c79b81`  |
| 2756   | Layout 1             | `370171c79b81`  |
| 2750   | Layout 1             | `370171c79b81`  |
| 2743   | Layout 1             | `370171c79b81`  |
| 2736   | Layout 1             | `370171c79b81`  |
| 2726   | Layout 1             | `370171c79b81`  |
| 2717   | Layout 1             | `370171c79b81`  |
| 2709   | Layout 1             | `370171c79b81`  |
| 2703   | Layout 1             | `370171c79b81`  |
| 2695   | Layout 1             | `370171c79b81`  |
| 2684   | Layout 1             | `370171c79b81`  |
| 2672   | Layout 1             | `370171c79b81`  |
| 2665   | Layout 1             | `370171c79b81`  |
| 2657   | Layout 1             | `370171c79b81`  |
| 2649   | Layout 1             | `370171c79b81`  |
| 2644   | Layout 1             | `370171c79b81`  |
| 2637   | Layout 1             | `370171c79b81`  |
| 2629   | Layout 1             | `370171c79b81`  |
| 2619   | Layout 1             | `370171c79b81`  |
| 2612   | Layout 1             | `370171c79b81`  |
| 2606   | Layout 1             | `370171c79b81`  |
| 2602   | Layout 1             | `370171c79b81`  |
| 2601   | Layout 1             | `370171c79b81`  |
| 2592   | Layout 1             | `370171c79b81`  |
| 2583   | Layout 1             | `370171c79b81`  |
| 2575   | Layout 1             | `370171c79b81`  |
| 2567   | Layout 1             | `370171c79b81`  |
| 2560   | Layout 1             | `370171c79b81`  |
| 2553   | Layout 1             | `370171c79b81`  |
| 2545   | Layout 1             | `370171c79b81`  |
| 2538   | Layout 1             | `370171c79b81`  |
| 2529   | Layout 1             | `370171c79b81`  |
| 2519   | Layout 1             | `370171c79b81`  |
| 2513   | Layout 1             | `370171c79b81`  |
| 2510   | Layout 1             | `370171c79b81`  |
| 2507   | Layout 1             | `370171c79b81`  |
| 2503   | Layout 1             | `370171c79b81`  |
| 2498   | Layout 1             | `370171c79b81`  |
| 2492   | Layout 1             | `370171c79b81`  |
| 2487   | Layout 1             | `370171c79b81`  |
| 2480   | Layout 1             | `370171c79b81`  |
| 2474   | Layout 1             | `370171c79b81`  |
| 2468   | Layout 1             | `370171c79b81`  |
| 2460   | Layout 1             | `370171c79b81`  |
| 2453   | Layout 1             | `370171c79b81`  |
| 2444   | Layout 1             | `370171c79b81`  |
| 2438   | Layout 1             | `370171c79b81`  |
| 2434   | Layout 1             | `370171c79b81`  |
| 2429   | Layout 1             | `370171c79b81`  |
| 2421   | Layout 1             | `370171c79b81`  |
| 2414   | Layout 1             | `370171c79b81`  |
| 2407   | Layout 1             | `370171c79b81`  |
| 2401   | Layout 1             | `370171c79b81`  |
| 2397   | Layout 1             | `370171c79b81`  |
| 2393   | Layout 1             | `370171c79b81`  |
| 2384   | Layout 1             | `370171c79b81`  |
| 2378   | Layout 1             | `370171c79b81`  |
| 2372   | Layout 1             | `370171c79b81`  |
| 2358   | Layout 1             | `370171c79b81`  |
| 2352   | Layout 1             | `370171c79b81`  |
| 2347   | Layout 1             | `370171c79b81`  |
| 2343   | Layout 1             | `370171c79b81`  |
| 2335   | Layout 1             | `370171c79b81`  |
| 2327   | Layout 1             | `370171c79b81`  |
| 2324   | Layout 1             | `370171c79b81`  |
| 2319   | Layout 1             | `370171c79b81`  |
| 2313   | Layout 1             | `370171c79b81`  |
| 2308   | Layout 1             | `370171c79b81`  |
| 2302   | Layout 1             | `370171c79b81`  |
| 2295   | Layout 1             | `370171c79b81`  |
| 2290   | Layout 1             | `370171c79b81`  |
| 2284   | Layout 1             | `370171c79b81`  |
| 2276   | Layout 1             | `370171c79b81`  |
| 2269   | Layout 1             | `370171c79b81`  |
| 2259   | Layout 1             | `370171c79b81`  |
| 2250   | Layout 1             | `370171c79b81`  |
| 2243   | Layout 1             | `370171c79b81`  |
| 2235   | Layout 1             | `370171c79b81`  |
| 2229   | Layout 1             | `370171c79b81`  |
| 2224   | Layout 1             | `370171c79b81`  |
| 2218   | Layout 1             | `370171c79b81`  |
| 2215   | Layout 1             | `370171c79b81`  |
| 2207   | Layout 1             | `370171c79b81`  |
| 2203   | Layout 1             | `370171c79b81`  |
| 2196   | Layout 1             | `370171c79b81`  |
| 2192   | Layout 1             | `370171c79b81`  |
| 2189   | Layout 1             | `370171c79b81`  |
| 2183   | Layout 1             | `370171c79b81`  |
| 2179   | Layout 1             | `370171c79b81`  |
| 2171   | Layout 1             | `370171c79b81`  |
| 2163   | Layout 1             | `370171c79b81`  |
| 2156   | Layout 1             | `370171c79b81`  |
| 2151   | Layout 1             | `370171c79b81`  |
| 2147   | Layout 1             | `370171c79b81`  |
| 2142   | Layout 1             | `370171c79b81`  |
| 2138   | Layout 1             | `370171c79b81`  |
| 2134   | Layout 1             | `370171c79b81`  |
| 2130   | Layout 1             | `370171c79b81`  |
| 2122   | Layout 1             | `370171c79b81`  |
| 2107   | Layout 1             | `370171c79b81`  |
| 2098   | Layout 1             | `370171c79b81`  |
| 2089   | Layout 1             | `370171c79b81`  |
| 2081   | Layout 1             | `370171c79b81`  |
| 2073   | Layout 1             | `370171c79b81`  |
| 2067   | Layout 1             | `370171c79b81`  |
| 2063   | Layout 1             | `370171c79b81`  |
| 2059   | Layout 1             | `370171c79b81`  |
| 2052   | Layout 1             | `370171c79b81`  |
| 2044   | Layout 1             | `370171c79b81`  |
| 2039   | Layout 1             | `370171c79b81`  |
| 2032   | Layout 1             | `370171c79b81`  |
| 2025   | Layout 1             | `370171c79b81`  |
| 2011   | Layout 1             | `370171c79b81`  |
| 2005   | Layout 1             | `370171c79b81`  |
| 2000   | Layout 1             | `370171c79b81`  |
| 1996   | Layout 1             | `370171c79b81`  |
| 1991   | Layout 1             | `370171c79b81`  |
| 1985   | Layout 1             | `370171c79b81`  |
| 1980   | Layout 1             | `370171c79b81`  |
| 1969   | Layout 1             | `370171c79b81`  |
| 1964   | Layout 1             | `370171c79b81`  |
| 1958   | Layout 1             | `370171c79b81`  |
| 1950   | Layout 1             | `370171c79b81`  |
| 1945   | Layout 1             | `370171c79b81`  |
| 1937   | Layout 1             | `370171c79b81`  |
| 1933   | Layout 1             | `370171c79b81`  |
| 1927   | Layout 1             | `370171c79b81`  |
| 1921   | Layout 1             | `370171c79b81`  |
| 1914   | Layout 1             | `370171c79b81`  |
| 1908   | Layout 1             | `370171c79b81`  |
| 1897   | Layout 1             | `370171c79b81`  |
| 1892   | Layout 1             | `370171c79b81`  |
| 1886   | Layout 1             | `370171c79b81`  |
| 1881   | Layout 1             | `370171c79b81`  |
| 1871   | Layout 1             | `370171c79b81`  |
| 1866   | Layout 1             | `370171c79b81`  |
| 1862   | Layout 1             | `370171c79b81`  |
| 1854   | Layout 1             | `370171c79b81`  |
| 1846   | Layout 1             | `370171c79b81`  |
| 1838   | Layout 1             | `370171c79b81`  |
| 1832   | Layout 1             | `370171c79b81`  |
| 1826   | Layout 1             | `370171c79b81`  |
| 1822   | Layout 1             | `370171c79b81`  |
| 1818   | Layout 1             | `370171c79b81`  |
| 1804   | Layout 1             | `370171c79b81`  |
| 1794   | Layout 1             | `370171c79b81`  |
| 1790   | Layout 1             | `370171c79b81`  |
| 1784   | Layout 1             | `370171c79b81`  |
| 1774   | Layout 1             | `370171c79b81`  |
| 1771   | Layout 1             | `370171c79b81`  |
| 1762   | Layout 1             | `370171c79b81`  |
| 1759   | Layout 1             | `370171c79b81`  |
| 1754   | Layout 1             | `370171c79b81`  |
| 1749   | Layout 1             | `370171c79b81`  |
| 1743   | Layout 1             | `370171c79b81`  |
| 1737   | Layout 1             | `370171c79b81`  |
| 1731   | Layout 1             | `370171c79b81`  |
| 1725   | Layout 1             | `370171c79b81`  |
| 1717   | Layout 1             | `370171c79b81`  |
| 1710   | Layout 1             | `370171c79b81`  |
| 1704   | Layout 1             | `370171c79b81`  |
| 1698   | Layout 1             | `370171c79b81`  |
| 1690   | Layout 1             | `370171c79b81`  |
| 1685   | Layout 1             | `370171c79b81`  |
| 1680   | Layout 1             | `370171c79b81`  |
| 1674   | Layout 1             | `370171c79b81`  |
| 1668   | Layout 1             | `370171c79b81`  |
| 1659   | Layout 1             | `370171c79b81`  |
| 1649   | Layout 1             | `370171c79b81`  |
| 1642   | Layout 1             | `370171c79b81`  |
| 1636   | Layout 1             | `370171c79b81`  |
| 1628   | Layout 1             | `370171c79b81`  |
| 1622   | Layout 1             | `370171c79b81`  |
| 1614   | Layout 1             | `370171c79b81`  |
| 1608   | Layout 1             | `370171c79b81`  |
| 1602   | Layout 1             | `370171c79b81`  |
| 1598   | Layout 1             | `370171c79b81`  |
| 1594   | Layout 1             | `370171c79b81`  |
| 1590   | Layout 1             | `370171c79b81`  |
| 1587   | Layout 1             | `370171c79b81`  |
| 1584   | Layout 1             | `370171c79b81`  |
| 1579   | Layout 1             | `370171c79b81`  |
| 1572   | Layout 1             | `370171c79b81`  |
| 1565   | Layout 1             | `370171c79b81`  |
| 1559   | Layout 1             | `370171c79b81`  |
| 1554   | Layout 1             | `370171c79b81`  |
| 1547   | Layout 1             | `370171c79b81`  |
| 1537   | Layout 1             | `370171c79b81`  |
| 1529   | Layout 1             | `370171c79b81`  |
| 1524   | Layout 1             | `370171c79b81`  |
| 1519   | Layout 1             | `370171c79b81`  |
| 1509   | Layout 1             | `370171c79b81`  |
| 1506   | Layout 1             | `370171c79b81`  |
| 1504   | Layout 1             | `370171c79b81`  |
| 1500   | Layout 1             | `370171c79b81`  |
| 1493   | Layout 1             | `370171c79b81`  |
| 1489   | Layout 1             | `370171c79b81`  |
| 1485   | Layout 1             | `370171c79b81`  |
| 1481   | Layout 1             | `370171c79b81`  |
| 1474   | Layout 1             | `370171c79b81`  |
| 1466   | Layout 1             | `370171c79b81`  |
| 1462   | Layout 1             | `370171c79b81`  |
| 1459   | Layout 1             | `370171c79b81`  |
| 1453   | Layout 1             | `370171c79b81`  |
| 1450   | Layout 1             | `370171c79b81`  |
| 1445   | Layout 1             | `370171c79b81`  |
| 1439   | Layout 1             | `370171c79b81`  |
| 1433   | Layout 1             | `370171c79b81`  |
| 1430   | Layout 1             | `370171c79b81`  |
| 1426   | Layout 1             | `370171c79b81`  |
| 1421   | Layout 1             | `370171c79b81`  |
| 1417   | Layout 1             | `370171c79b81`  |
| 1416   | Layout 1             | `370171c79b81`  |
| 1409   | Layout 1             | `370171c79b81`  |
| 1405   | Layout 1             | `370171c79b81`  |
| 1401   | Layout 1             | `370171c79b81`  |
| 1396   | Layout 1             | `370171c79b81`  |
| 1391   | Layout 1             | `370171c79b81`  |
| 1390   | Layout 1             | `370171c79b81`  |
| 1386   | Layout 1             | `370171c79b81`  |
| 1381   | Layout 1             | `370171c79b81`  |
| 1379   | Layout 1             | `370171c79b81`  |
| 1372   | Layout 1             | `370171c79b81`  |
| 1366   | Layout 1             | `370171c79b81`  |
| 1364   | Layout 1             | `370171c79b81`  |
| 1363   | Layout 1             | `370171c79b81`  |
| 1360   | Layout 1             | `370171c79b81`  |
| 1358   | Layout 1             | `370171c79b81`  |
| 1355   | Layout 1             | `370171c79b81`  |
| 1351   | Layout 1             | `370171c79b81`  |
| 1348   | Layout 1             | `370171c79b81`  |
| 1346   | Layout 1             | `370171c79b81`  |
| 1341   | Layout 1             | `370171c79b81`  |
| 1340   | Layout 1             | `370171c79b81`  |
| 1338   | Layout 1             | `370171c79b81`  |
| 1335   | Layout 1             | `370171c79b81`  |
| 1333   | Layout 1             | `370171c79b81`  |
| 1329   | Layout 1             | `370171c79b81`  |
| 1327   | Layout 1             | `370171c79b81`  |
| 1324   | Layout 1             | `370171c79b81`  |
| 1321   | Layout 1             | `370171c79b81`  |
| 1319   | Layout 1             | `370171c79b81`  |
| 1318   | Layout 1             | `370171c79b81`  |
| 1316   | Layout 1             | `370171c79b81`  |
| 1313   | Layout 1             | `370171c79b81`  |
| 1311   | Layout 1             | `370171c79b81`  |
| 1309   | Layout 1             | `370171c79b81`  |
| 1304   | Layout 1             | `370171c79b81`  |
| 1292   | Layout 1             | `370171c79b81`  |
| 1286   | Layout 1             | `370171c79b81`  |
| 1280   | No documented layout | `370171c79b81`  |
| 1276   | No documented layout | `370171c79b81`  |
| 1267   | No documented layout | `370171c79b81`  |
| 1261   | No documented layout | `370171c79b81`  |
| 1256   | No documented layout | `370171c79b81`  |
| 1250   | No documented layout | `370171c79b81`  |
| 1246   | No documented layout | `370171c79b81`  |
| 1239   | No documented layout | `370171c79b81`  |
| 1230   | No documented layout | `370171c79b81`  |
| 1226   | No documented layout | `370171c79b81`  |
| 1220   | No documented layout | `370171c79b81`  |
| 1217   | No documented layout | `370171c79b81`  |
| 1211   | No documented layout | `370171c79b81`  |
| 1210   | No documented layout | `370171c79b81`  |
| 1208   | No documented layout | `370171c79b81`  |
| 1203   | No documented layout | `370171c79b81`  |
| 1197   | No documented layout | `370171c79b81`  |
| 1194   | No documented layout | `370171c79b81`  |
| 1192   | No documented layout | `370171c79b81`  |
| 1187   | No documented layout | `370171c79b81`  |
| 1183   | No documented layout | `370171c79b81`  |
| 1177   | Layout 2             | `370171c79b81`  |
| 1173   | Layout 2             | `370171c79b81`  |
| 1167   | Layout 2             | `370171c79b81`  |
| 1164   | Layout 2             | `370171c79b81`  |
| 1156   | Layout 2             | `370171c79b81`  |
| 1149   | Layout 2             | `370171c79b81`  |
| 1144   | Layout 2             | `370171c79b81`  |
| 1137   | Layout 2             | `370171c79b81`  |
| 1132   | Layout 2             | `370171c79b81`  |
| 1127   | Layout 2             | `370171c79b81`  |
| 1122   | Layout 2             | `370171c79b81`  |
| 1118   | Layout 2             | `370171c79b81`  |
| 1114   | Layout 2             | `370171c79b81`  |
| 1109   | Layout 2             | `370171c79b81`  |
| 1102   | Layout 2             | `370171c79b81`  |
| 1096   | Layout 2             | `370171c79b81`  |
| 1088   | Layout 2             | `370171c79b81`  |
| 1081   | Layout 2             | `370171c79b81`  |
| 1076   | No file              | `370171c79b81`  |
| 1069   | No file              | `370171c79b81`  |
| 1064   | No file              | `370171c79b81`  |
| 1058   | No file              | `370171c79b81`  |
| 1051   | No file              | `370171c79b81`  |
| 1044   | No file              | `370171c79b81`  |
| 1036   | No file              | `370171c79b81`  |
| 1026   | No file              | `370171c79b81`  |
| 1016   | No file              | `370171c79b81`  |
| 1009   | No file              | `370171c79b81`  |
| 1005   | No file              | `370171c79b81`  |
| 1000   | No file              | `370171c79b81`  |
| 998    | No file              | `370171c79b81`  |
| 990    | No file              | `370171c79b81`  |
| 979    | No file              | `370171c79b81`  |
| 972    | No file              | `370171c79b81`  |
| 963    | No file              | `370171c79b81`  |
| 955    | No file              | `370171c79b81`  |
| 946    | No file              | `370171c79b81`  |
| 938    | No file              | `370171c79b81`  |
| 927    | No file              | `370171c79b81`  |
| 911    | No file              | `370171c79b81`  |
| 904    | No file              | `370171c79b81`  |
| 899    | No file              | `370171c79b81`  |
| 894    | No file              | `370171c79b81`  |
| 885    | No file              | `370171c79b81`  |
| 879    | No file              | `370171c79b81`  |
| 872    | No file              | `370171c79b81`  |
| 864    | No file              | `370171c79b81`  |
| 855    | No file              | `370171c79b81`  |
| 853    | No file              | `370171c79b81`  |
| 845    | No file              | `370171c79b81`  |
| 837    | No file              | `370171c79b81`  |
| 829    | No file              | `370171c79b81`  |
| 822    | No file              | `370171c79b81`  |
| 814    | No file              | `370171c79b81`  |
| 805    | No file              | `370171c79b81`  |
| 794    | No file              | `370171c79b81`  |
| 787    | No file              | `370171c79b81`  |
| 780    | No file              | `370171c79b81`  |
| 771    | No file              | `370171c79b81`  |
| 760    | No file              | `370171c79b81`  |
| 748    | No file              | `370171c79b81`  |
| 741    | No file              | `370171c79b81`  |
| 736    | No file              | `370171c79b81`  |
| 731    | No file              | `370171c79b81`  |
| 723    | No file              | `370171c79b81`  |
| 711    | No file              | `370171c79b81`  |
| 707    | No file              | `370171c79b81`  |
| 697    | No file              | `370171c79b81`  |
| 689    | No file              | `370171c79b81`  |
| 683    | No file              | `370171c79b81`  |
| 678    | No file              | `370171c79b81`  |
| 670    | No file              | `370171c79b81`  |
| 661    | No file              | `370171c79b81`  |
| 656    | No file              | `370171c79b81`  |
| 652    | No file              | `370171c79b81`  |
| 643    | No file              | `370171c79b81`  |
| 637    | No file              | `370171c79b81`  |
| 630    | No file              | `370171c79b81`  |
| 627    | No file              | `370171c79b81`  |
| 621    | No file              | `370171c79b81`  |
| 617    | No file              | `370171c79b81`  |
| 615    | No file              | `370171c79b81`  |
| 606    | No file              | `370171c79b81`  |
| 599    | No file              | `370171c79b81`  |
| 592    | No file              | `370171c79b81`  |
| 586    | No file              | `370171c79b81`  |
| 577    | No file              | `370171c79b81`  |
| 569    | No file              | `370171c79b81`  |
| 561    | No file              | `370171c79b81`  |
| 554    | No file              | `370171c79b81`  |
| 542    | No file              | `370171c79b81`  |
| 532    | No file              | `370171c79b81`  |
| 531    | No file              | `370171c79b81`  |
| 526    | No file              | `370171c79b81`  |
| 521    | No file              | `370171c79b81`  |
| 517    | No file              | `370171c79b81`  |
| 510    | No file              | `370171c79b81`  |
| 508    | No file              | `370171c79b81`  |
| 504    | No file              | `370171c79b81`  |
| 497    | No file              | `370171c79b81`  |
| 491    | No file              | `370171c79b81`  |
| 485    | No file              | `370171c79b81`  |
| 478    | No file              | `370171c79b81`  |
| 472    | No file              | `370171c79b81`  |
| 466    | No file              | `370171c79b81`  |
| 457    | No file              | `370171c79b81`  |
| 452    | No file              | `370171c79b81`  |
| 449    | No file              | `370171c79b81`  |
| 435    | No file              | `370171c79b81`  |

<!-- versions:end -->

## Companion Files

None on client 3474: the file has no offset index, and no companion is
needed to parse it. Clients 1286 to 3212 ship the table as
`enchantfailcountexpstaticstatus.dbss` with the index
`enchantfailcountexpstaticstatusoffset.dbss` (Layout 1). The handler shows
both, the index as a table of its own.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type          | Field          | Notes                                       |
| ------------------- | ------------- | -------------- | ------------------------------------------- |
| `+0x00`             | char[4]       | magic          | `PABR` (ASCII)                              |
| `+0x04`             | u32           | count          | Number of records; 400 on client 3474       |
| `+0x08`             | Record[count] | records        | Variable-length records, back to back       |
| `records+0x00`      | String Table  | string_table   | The PABR string table, here with no strings |
| `string_table+0x00` | u32           | end_of_records | Byte offset just past the last record       |
| `string_table+0x04` | u32           | zero           | Always `0`                                  |

### Record (variable: 12 bytes + groups)

| Offset        | Type               | Field       | Notes                                              |
| ------------- | ------------------ | ----------- | -------------------------------------------------- |
| `+0x00`       | u32                | group_count | 7 on every record (client 3474)                    |
| `+0x04`       | Group[group_count] | groups      | One per `fairy_feed_key`                           |
| `groups+0x00` | u64                | stack       | `Stack`; the record key, after the groups; 0 to 399 on client 3474 |

### Group (variable: 6 bytes + entries)

| Offset  | Type               | Field          | Notes                                         |
| ------- | ------------------ | -------------- | --------------------------------------------- |
| `+0x00` | u16                | fairy_feed_key | `FairyFeedKey`; 1 to 7 in that order (client 3474) |
| `+0x02` | u32                | entry_count    | 2 under keys 1 and 2, 1 under keys 3 to 7 (client 3474) |
| `+0x06` | Entry[entry_count] | entries        |                                               |

### Entry (5 bytes)

| Offset  | Type | Field         | Notes                                                    |
| ------- | ---- | ------------- | -------------------------------------------------------- |
| `+0x00` | u8   | enchant_level | `EnchantValue`; 19 (TET) and 20 (PEN) under keys 1 and 2, 0 under keys 3 to 7 |
| `+0x01` | u32  | unknown_01    | 0 to 75 on client 3474; non-zero only inside the entry's stack range |

The entry is unaligned: `unknown_01` starts at an odd offset.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Observed | Notes        |
| ------- | ------------------ | ------------ | -------- | ------------ |
| `+0x00` | u32                | string_count | 0        | Always zero  |
| `+0x04` | pstr[string_count] | strings      |          | Empty        |

## Layout 1

### `enchantfailcountexpstaticstatus.dbss`

| Offset  | Type       | Field | Notes                                   |
| ------- | ---------- | ----- | --------------------------------------- |
| `+0x00` | u32        | count | 251 on client 1784                      |
| `+0x04` | Row[count] | rows  | `count` rows of 16 bytes, ending at EOF |

### Row (16 bytes)

| Offset  | Type | Field     | Notes                                       |
| ------- | ---- | --------- | ------------------------------------------- |
| `+0x00` | u64  | stack     | `Stack`; 0 to 250 in order (client 1784)    |
| `+0x08` | u64  | stack_exp | `StackExp`; 1 at stack 0, 99 at stack 1, 691,830 from stack 240 (client 1784) |

### `enchantfailcountexpstaticstatusoffset.dbss`

| Offset  | Type              | Field   | Notes                                                   |
| ------- | ----------------- | ------- | ------------------------------------------------------- |
| `+0x00` | u32               | count   | Equals the `enchantfailcountexpstaticstatus.dbss` count |
| `+0x04` | Offset Row[count] | entries | `count` entries of 16 bytes                             |

### Offset Row (16 bytes)

| Offset  | Type | Field  | Notes                            |
| ------- | ---- | ------ | -------------------------------- |
| `+0x00` | u64  | stack  | The row's `stack`                |
| `+0x08` | u32  | data_offset | Where the row starts: `4 + 16 × index` |
| `+0x0C` | u32  | data_size | 16 on every entry                |

## Stack Ranges

On client 3474 every record holds the same nine (`fairy_feed_key`,
`enchant_level`) pairs, in the order of the nine entries of
`fairyfeedenchantfailcount.bss`. For each pair, `unknown_01` is non-zero
exactly when `stack` is at least that entry's `start_stack` and below its
`end_stack`: 0 misses over the 3,600 values. Within a range the value never
rises as `stack` rises. Keys 1 and 2 hold the same values at every stack.

| `stack` (client 3474) | Key 1, 2 TET | Key 1, 2 PEN | Key 3 | Key 4 | Key 5 | Key 6 | Key 7 |
| --------------------- | ------------ | ------------ | ----- | ----- | ----- | ----- | ----- |
| Range                 | 0 to 199     | 0 to 299     | 100 to 299 | 100 to 299 | 100 to 299 | 100 to 299 | 300 to 349 |
| 0                     | 55           | 75           | 0     | 0     | 0     | 0     | 0     |
| 50                    | 13           | 30           | 0     | 0     | 0     | 0     | 0     |
| 100                   | 4            | 10           | 6     | 26    | 13    | 52    | 0     |
| 150                   | 2            | 5            | 3     | 15    | 7     | 30    | 0     |
| 199                   | 1            | 3            | 2     | 10    | 5     | 20    | 0     |
| 250                   | 0            | 2            | 1     | 7     | 3     | 14    | 0     |
| 299                   | 0            | 1            | 1     | 1     | 1     | 1     | 0     |
| 300 to 349            | 0            | 0            | 0     | 0     | 0     | 0     | 1     |
| 350 to 399            | 0            | 0            | 0     | 0     | 0     | 0     | 0     |

The client Lua has the same ranges. `panel_window_enchantstack_all_1.lua`
groups the items of the enchant stack list by `getStartEndStackIndex()` and
titles each group with `PANEL_ENCHANT_RENEWAL_STACK_RANGE`, filled from
`ToClient_GetStartStackByIndex` and `ToClient_GetEndStackByIndex`. An item
with `isPredation()` opens a number pad whose maximum is
`ToClient_GetAvailablePredationStack(index)`. No Lua call reads this table's
values directly.

## Field Names

The server code of a private server on client 1784 loads this table into
`EnchantFailCountExpStaticStatusManager` and logs "Insert Fail Stack(%#) ,
NeedExp(%#)". The `FairyFeed_Range` sheet of the same server's
`DataSheets.bexcel` has the columns `Stack` and `StackExp`:
the client 1784 `.dbss` matches it on 251 of 251 rows, both columns.

On client 3474 the record key is again a u64 stack, 0 to 399, so it keeps
the name `stack`. The client 3474 file has no `StackExp` column.
`fairy_feed_key` and `enchant_level` hold the nine (key, level) pairs of
`fairyfeedenchantfailcount.bss` on the same client, in the same order and
widths, so they take that doc's names. `unknown_01` matches no sheet column.

## Notes

- The record stream ends at `end_of_records`: 400 records of
  `4 + 7 × 6 + 9 × 5 + 8 = 99` bytes are 39,600 bytes after the 8-byte header
  (client 3474), and the 12-byte trailer closes the file.
- `stack` sits after the groups, at the end of each record. The first record
  starts with `group_count` right after the header, and the last `stack`
  (398) sits right before the string table.
- Records are not in `stack` order: 399, 0, 1, 393, 2, 3 at the start of the
  file (client 3474).
- The `.bss` keeps the stem of the client 1784 `.dbss`, but none of its
  values: there is no EXP column and the record count went from 251 to 400.

## Open Questions

### What `unknown_01` Counts

`unknown_01` is the only value per (stack, key, level). It is largest at the
bottom of each range (75 for PEN at stack 0, 52 for key 6 at stack 100) and
falls to 1 before the range ends, which fits the number of fail stacks that
feeding one item adds at the current stack. The client Lua shows a
per-item stack maximum (`ToClient_GetAvailablePredationStack`) but not where
it comes from, so the reading is not confirmed.

### Items Under Keys 3 to 7

Same open point as in
[fairyfeedenchantfailcount.bss](fairyfeedenchantfailcount_bss.md): which
items carry `FairyFeedKey` 3 to 7 is not known, so the item behind each
column of Stack Ranges is open for those keys.
