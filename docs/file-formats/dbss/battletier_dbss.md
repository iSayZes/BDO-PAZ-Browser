# `battletier.dbss` Format

## Purpose

The 27 rank tiers of Shadow Arena: the rank points and the
condition of the rank-up, the points a player loses, and the tier's icon and
lobby effects. Its offset file is `tieroffset.dbss`. The file is gone from client
2923.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes | Records       | Row bytes                  |
| ------ | -------------- | ----------------- | ----- | ------------- | -------------------------- |
| 3      | 1346 and later | `battletier.dbss` | 7,680 | 27 Row        | 258 to 294, 284 on average |
| 3      | 1346 and later | `tieroffset.dbss` | 328   | 27 Offset Row | 12                         |
| 2      | 1321 to 1341   | `battletier.dbss` | 1,339 | 27 Row        | 25 to 59, 49 on average    |
| 2      | 1321 to 1341   | `tieroffset.dbss` | 328   | 27 Offset Row | 12                         |
| 1      | 1318 to 1319   | `battletier.dbss` | 1,420 | 27 Row        | 28 to 62, 52 on average    |
| 1      | 1318 to 1319   | `tieroffset.dbss` | 328   | 27 Offset Row | 12                         |

| Layout | File              | Known            | Unknown    |
| ------ | ----------------- | ---------------- | ---------- |
| 3      | `battletier.dbss` | 7,680 B (100.0%) | 0 B (0.0%) |
| 3      | `tieroffset.dbss` | 328 B (100.0%)   | 0 B (0.0%) |
| 2      | `battletier.dbss` | 1,339 B (100.0%) | 0 B (0.0%) |
| 2      | `tieroffset.dbss` | 328 B (100.0%)   | 0 B (0.0%) |
| 1      | `battletier.dbss` | 1,420 B (100.0%) | 0 B (0.0%) |
| 1      | `tieroffset.dbss` | 328 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `cc90cbd14e29`  |
| 3561   | No file  | `cc90cbd14e29`  |
| 3537   | No file  | `cc90cbd14e29`  |
| 3483   | No file  | `cc90cbd14e29`  |
| 3482   | No file  | `cc90cbd14e29`  |
| 3474   | No file  | `cc90cbd14e29`  |
| 3473   | No file  | `cc90cbd14e29`  |
| 3464   | No file  | `cc90cbd14e29`  |
| 3458   | No file  | `cc90cbd14e29`  |
| 3454   | No file  | `cc90cbd14e29`  |
| 3444   | No file  | `cc90cbd14e29`  |
| 3435   | No file  | `cc90cbd14e29`  |
| 3426   | No file  | `cc90cbd14e29`  |
| 3418   | No file  | `cc90cbd14e29`  |
| 3412   | No file  | `cc90cbd14e29`  |
| 3402   | No file  | `cc90cbd14e29`  |
| 3396   | No file  | `cc90cbd14e29`  |
| 3387   | No file  | `cc90cbd14e29`  |
| 3381   | No file  | `cc90cbd14e29`  |
| 3373   | No file  | `cc90cbd14e29`  |
| 3364   | No file  | `cc90cbd14e29`  |
| 3356   | No file  | `cc90cbd14e29`  |
| 3349   | No file  | `cc90cbd14e29`  |
| 3342   | No file  | `cc90cbd14e29`  |
| 3335   | No file  | `cc90cbd14e29`  |
| 3326   | No file  | `cc90cbd14e29`  |
| 3321   | No file  | `cc90cbd14e29`  |
| 3314   | No file  | `cc90cbd14e29`  |
| 3303   | No file  | `cc90cbd14e29`  |
| 3302   | No file  | `cc90cbd14e29`  |
| 3293   | No file  | `cc90cbd14e29`  |
| 3283   | No file  | `cc90cbd14e29`  |
| 3275   | No file  | `cc90cbd14e29`  |
| 3267   | No file  | `cc90cbd14e29`  |
| 3258   | No file  | `cc90cbd14e29`  |
| 3251   | No file  | `cc90cbd14e29`  |
| 3242   | No file  | `cc90cbd14e29`  |
| 3235   | No file  | `cc90cbd14e29`  |
| 3229   | No file  | `cc90cbd14e29`  |
| 3212   | No file  | `cc90cbd14e29`  |
| 3203   | No file  | `cc90cbd14e29`  |
| 3193   | No file  | `cc90cbd14e29`  |
| 3186   | No file  | `cc90cbd14e29`  |
| 3177   | No file  | `cc90cbd14e29`  |
| 3169   | No file  | `cc90cbd14e29`  |
| 3158   | No file  | `cc90cbd14e29`  |
| 3151   | No file  | `cc90cbd14e29`  |
| 3144   | No file  | `cc90cbd14e29`  |
| 3133   | No file  | `cc90cbd14e29`  |
| 3125   | No file  | `cc90cbd14e29`  |
| 3118   | No file  | `cc90cbd14e29`  |
| 3111   | No file  | `cc90cbd14e29`  |
| 3103   | No file  | `cc90cbd14e29`  |
| 3095   | No file  | `cc90cbd14e29`  |
| 3086   | No file  | `cc90cbd14e29`  |
| 3072   | No file  | `cc90cbd14e29`  |
| 3062   | No file  | `cc90cbd14e29`  |
| 3052   | No file  | `cc90cbd14e29`  |
| 3045   | No file  | `cc90cbd14e29`  |
| 3037   | No file  | `cc90cbd14e29`  |
| 3030   | No file  | `cc90cbd14e29`  |
| 3021   | No file  | `cc90cbd14e29`  |
| 3012   | No file  | `cc90cbd14e29`  |
| 3002   | No file  | `cc90cbd14e29`  |
| 2995   | No file  | `cc90cbd14e29`  |
| 2987   | No file  | `cc90cbd14e29`  |
| 2978   | No file  | `cc90cbd14e29`  |
| 2970   | No file  | `cc90cbd14e29`  |
| 2959   | No file  | `cc90cbd14e29`  |
| 2951   | No file  | `cc90cbd14e29`  |
| 2942   | No file  | `cc90cbd14e29`  |
| 2935   | No file  | `cc90cbd14e29`  |
| 2932   | No file  | `cc90cbd14e29`  |
| 2923   | No file  | `cc90cbd14e29`  |
| 2919   | Layout 3 | `cc90cbd14e29`  |
| 2907   | Layout 3 | `cc90cbd14e29`  |
| 2900   | Layout 3 | `cc90cbd14e29`  |
| 2891   | Layout 3 | `cc90cbd14e29`  |
| 2882   | Layout 3 | `cc90cbd14e29`  |
| 2872   | Layout 3 | `cc90cbd14e29`  |
| 2863   | Layout 3 | `cc90cbd14e29`  |
| 2855   | Layout 3 | `cc90cbd14e29`  |
| 2849   | Layout 3 | `cc90cbd14e29`  |
| 2844   | Layout 3 | `cc90cbd14e29`  |
| 2834   | Layout 3 | `cc90cbd14e29`  |
| 2825   | Layout 3 | `cc90cbd14e29`  |
| 2819   | Layout 3 | `cc90cbd14e29`  |
| 2811   | Layout 3 | `cc90cbd14e29`  |
| 2803   | Layout 3 | `cc90cbd14e29`  |
| 2794   | Layout 3 | `cc90cbd14e29`  |
| 2783   | Layout 3 | `cc90cbd14e29`  |
| 2774   | Layout 3 | `cc90cbd14e29`  |
| 2765   | Layout 3 | `cc90cbd14e29`  |
| 2756   | Layout 3 | `cc90cbd14e29`  |
| 2750   | Layout 3 | `cc90cbd14e29`  |
| 2743   | Layout 3 | `cc90cbd14e29`  |
| 2736   | Layout 3 | `cc90cbd14e29`  |
| 2726   | Layout 3 | `cc90cbd14e29`  |
| 2717   | Layout 3 | `cc90cbd14e29`  |
| 2709   | Layout 3 | `cc90cbd14e29`  |
| 2703   | Layout 3 | `cc90cbd14e29`  |
| 2695   | Layout 3 | `cc90cbd14e29`  |
| 2684   | Layout 3 | `cc90cbd14e29`  |
| 2672   | Layout 3 | `cc90cbd14e29`  |
| 2665   | Layout 3 | `cc90cbd14e29`  |
| 2657   | Layout 3 | `cc90cbd14e29`  |
| 2649   | Layout 3 | `cc90cbd14e29`  |
| 2644   | Layout 3 | `cc90cbd14e29`  |
| 2637   | Layout 3 | `cc90cbd14e29`  |
| 2629   | Layout 3 | `cc90cbd14e29`  |
| 2619   | Layout 3 | `cc90cbd14e29`  |
| 2612   | Layout 3 | `cc90cbd14e29`  |
| 2606   | Layout 3 | `cc90cbd14e29`  |
| 2602   | Layout 3 | `cc90cbd14e29`  |
| 2601   | Layout 3 | `cc90cbd14e29`  |
| 2592   | Layout 3 | `cc90cbd14e29`  |
| 2583   | Layout 3 | `cc90cbd14e29`  |
| 2575   | Layout 3 | `cc90cbd14e29`  |
| 2567   | Layout 3 | `cc90cbd14e29`  |
| 2560   | Layout 3 | `cc90cbd14e29`  |
| 2553   | Layout 3 | `cc90cbd14e29`  |
| 2545   | Layout 3 | `cc90cbd14e29`  |
| 2538   | Layout 3 | `cc90cbd14e29`  |
| 2529   | Layout 3 | `cc90cbd14e29`  |
| 2519   | Layout 3 | `cc90cbd14e29`  |
| 2513   | Layout 3 | `cc90cbd14e29`  |
| 2510   | Layout 3 | `cc90cbd14e29`  |
| 2507   | Layout 3 | `cc90cbd14e29`  |
| 2503   | Layout 3 | `cc90cbd14e29`  |
| 2498   | Layout 3 | `cc90cbd14e29`  |
| 2492   | Layout 3 | `cc90cbd14e29`  |
| 2487   | Layout 3 | `cc90cbd14e29`  |
| 2480   | Layout 3 | `cc90cbd14e29`  |
| 2474   | Layout 3 | `cc90cbd14e29`  |
| 2468   | Layout 3 | `cc90cbd14e29`  |
| 2460   | Layout 3 | `cc90cbd14e29`  |
| 2453   | Layout 3 | `cc90cbd14e29`  |
| 2444   | Layout 3 | `cc90cbd14e29`  |
| 2438   | Layout 3 | `cc90cbd14e29`  |
| 2434   | Layout 3 | `cc90cbd14e29`  |
| 2429   | Layout 3 | `cc90cbd14e29`  |
| 2421   | Layout 3 | `cc90cbd14e29`  |
| 2414   | Layout 3 | `cc90cbd14e29`  |
| 2407   | Layout 3 | `cc90cbd14e29`  |
| 2401   | Layout 3 | `cc90cbd14e29`  |
| 2397   | Layout 3 | `cc90cbd14e29`  |
| 2393   | Layout 3 | `cc90cbd14e29`  |
| 2384   | Layout 3 | `cc90cbd14e29`  |
| 2378   | Layout 3 | `cc90cbd14e29`  |
| 2372   | Layout 3 | `cc90cbd14e29`  |
| 2358   | Layout 3 | `cc90cbd14e29`  |
| 2352   | Layout 3 | `cc90cbd14e29`  |
| 2347   | Layout 3 | `cc90cbd14e29`  |
| 2343   | Layout 3 | `cc90cbd14e29`  |
| 2335   | Layout 3 | `cc90cbd14e29`  |
| 2327   | Layout 3 | `cc90cbd14e29`  |
| 2324   | Layout 3 | `cc90cbd14e29`  |
| 2319   | Layout 3 | `cc90cbd14e29`  |
| 2313   | Layout 3 | `cc90cbd14e29`  |
| 2308   | Layout 3 | `cc90cbd14e29`  |
| 2302   | Layout 3 | `cc90cbd14e29`  |
| 2295   | Layout 3 | `cc90cbd14e29`  |
| 2290   | Layout 3 | `cc90cbd14e29`  |
| 2284   | Layout 3 | `cc90cbd14e29`  |
| 2276   | Layout 3 | `cc90cbd14e29`  |
| 2269   | Layout 3 | `cc90cbd14e29`  |
| 2259   | Layout 3 | `cc90cbd14e29`  |
| 2250   | Layout 3 | `cc90cbd14e29`  |
| 2243   | Layout 3 | `cc90cbd14e29`  |
| 2235   | Layout 3 | `cc90cbd14e29`  |
| 2229   | Layout 3 | `cc90cbd14e29`  |
| 2224   | Layout 3 | `cc90cbd14e29`  |
| 2218   | Layout 3 | `cc90cbd14e29`  |
| 2215   | Layout 3 | `cc90cbd14e29`  |
| 2207   | Layout 3 | `cc90cbd14e29`  |
| 2203   | Layout 3 | `cc90cbd14e29`  |
| 2196   | Layout 3 | `cc90cbd14e29`  |
| 2192   | Layout 3 | `cc90cbd14e29`  |
| 2189   | Layout 3 | `cc90cbd14e29`  |
| 2183   | Layout 3 | `cc90cbd14e29`  |
| 2179   | Layout 3 | `cc90cbd14e29`  |
| 2171   | Layout 3 | `cc90cbd14e29`  |
| 2163   | Layout 3 | `cc90cbd14e29`  |
| 2156   | Layout 3 | `cc90cbd14e29`  |
| 2151   | Layout 3 | `cc90cbd14e29`  |
| 2147   | Layout 3 | `cc90cbd14e29`  |
| 2142   | Layout 3 | `cc90cbd14e29`  |
| 2138   | Layout 3 | `cc90cbd14e29`  |
| 2134   | Layout 3 | `cc90cbd14e29`  |
| 2130   | Layout 3 | `cc90cbd14e29`  |
| 2122   | Layout 3 | `cc90cbd14e29`  |
| 2107   | Layout 3 | `cc90cbd14e29`  |
| 2098   | Layout 3 | `cc90cbd14e29`  |
| 2089   | Layout 3 | `cc90cbd14e29`  |
| 2081   | Layout 3 | `cc90cbd14e29`  |
| 2073   | Layout 3 | `cc90cbd14e29`  |
| 2067   | Layout 3 | `cc90cbd14e29`  |
| 2063   | Layout 3 | `cc90cbd14e29`  |
| 2059   | Layout 3 | `cc90cbd14e29`  |
| 2052   | Layout 3 | `cc90cbd14e29`  |
| 2044   | Layout 3 | `cc90cbd14e29`  |
| 2039   | Layout 3 | `cc90cbd14e29`  |
| 2032   | Layout 3 | `cc90cbd14e29`  |
| 2025   | Layout 3 | `cc90cbd14e29`  |
| 2011   | Layout 3 | `cc90cbd14e29`  |
| 2005   | Layout 3 | `cc90cbd14e29`  |
| 2000   | Layout 3 | `cc90cbd14e29`  |
| 1996   | Layout 3 | `cc90cbd14e29`  |
| 1991   | Layout 3 | `cc90cbd14e29`  |
| 1985   | Layout 3 | `cc90cbd14e29`  |
| 1980   | Layout 3 | `cc90cbd14e29`  |
| 1969   | Layout 3 | `cc90cbd14e29`  |
| 1964   | Layout 3 | `cc90cbd14e29`  |
| 1958   | Layout 3 | `cc90cbd14e29`  |
| 1950   | Layout 3 | `cc90cbd14e29`  |
| 1945   | Layout 3 | `cc90cbd14e29`  |
| 1937   | Layout 3 | `cc90cbd14e29`  |
| 1933   | Layout 3 | `cc90cbd14e29`  |
| 1927   | Layout 3 | `cc90cbd14e29`  |
| 1921   | Layout 3 | `cc90cbd14e29`  |
| 1914   | Layout 3 | `cc90cbd14e29`  |
| 1908   | Layout 3 | `cc90cbd14e29`  |
| 1897   | Layout 3 | `cc90cbd14e29`  |
| 1892   | Layout 3 | `cc90cbd14e29`  |
| 1886   | Layout 3 | `cc90cbd14e29`  |
| 1881   | Layout 3 | `cc90cbd14e29`  |
| 1871   | Layout 3 | `cc90cbd14e29`  |
| 1866   | Layout 3 | `cc90cbd14e29`  |
| 1862   | Layout 3 | `cc90cbd14e29`  |
| 1854   | Layout 3 | `cc90cbd14e29`  |
| 1846   | Layout 3 | `cc90cbd14e29`  |
| 1838   | Layout 3 | `cc90cbd14e29`  |
| 1832   | Layout 3 | `cc90cbd14e29`  |
| 1826   | Layout 3 | `cc90cbd14e29`  |
| 1822   | Layout 3 | `cc90cbd14e29`  |
| 1818   | Layout 3 | `cc90cbd14e29`  |
| 1804   | Layout 3 | `cc90cbd14e29`  |
| 1794   | Layout 3 | `cc90cbd14e29`  |
| 1790   | Layout 3 | `cc90cbd14e29`  |
| 1784   | Layout 3 | `cc90cbd14e29`  |
| 1774   | Layout 3 | `cc90cbd14e29`  |
| 1771   | Layout 3 | `cc90cbd14e29`  |
| 1762   | Layout 3 | `cc90cbd14e29`  |
| 1759   | Layout 3 | `cc90cbd14e29`  |
| 1754   | Layout 3 | `cc90cbd14e29`  |
| 1749   | Layout 3 | `cc90cbd14e29`  |
| 1743   | Layout 3 | `cc90cbd14e29`  |
| 1737   | Layout 3 | `cc90cbd14e29`  |
| 1731   | Layout 3 | `cc90cbd14e29`  |
| 1725   | Layout 3 | `cc90cbd14e29`  |
| 1717   | Layout 3 | `cc90cbd14e29`  |
| 1710   | Layout 3 | `cc90cbd14e29`  |
| 1704   | Layout 3 | `cc90cbd14e29`  |
| 1698   | Layout 3 | `cc90cbd14e29`  |
| 1690   | Layout 3 | `cc90cbd14e29`  |
| 1685   | Layout 3 | `cc90cbd14e29`  |
| 1680   | Layout 3 | `cc90cbd14e29`  |
| 1674   | Layout 3 | `cc90cbd14e29`  |
| 1668   | Layout 3 | `cc90cbd14e29`  |
| 1659   | Layout 3 | `cc90cbd14e29`  |
| 1649   | Layout 3 | `cc90cbd14e29`  |
| 1642   | Layout 3 | `cc90cbd14e29`  |
| 1636   | Layout 3 | `cc90cbd14e29`  |
| 1628   | Layout 3 | `cc90cbd14e29`  |
| 1622   | Layout 3 | `cc90cbd14e29`  |
| 1614   | Layout 3 | `cc90cbd14e29`  |
| 1608   | Layout 3 | `cc90cbd14e29`  |
| 1602   | Layout 3 | `cc90cbd14e29`  |
| 1598   | Layout 3 | `cc90cbd14e29`  |
| 1594   | Layout 3 | `cc90cbd14e29`  |
| 1590   | Layout 3 | `cc90cbd14e29`  |
| 1587   | Layout 3 | `cc90cbd14e29`  |
| 1584   | Layout 3 | `cc90cbd14e29`  |
| 1579   | Layout 3 | `cc90cbd14e29`  |
| 1572   | Layout 3 | `cc90cbd14e29`  |
| 1565   | Layout 3 | `cc90cbd14e29`  |
| 1559   | Layout 3 | `cc90cbd14e29`  |
| 1554   | Layout 3 | `cc90cbd14e29`  |
| 1547   | Layout 3 | `cc90cbd14e29`  |
| 1537   | Layout 3 | `cc90cbd14e29`  |
| 1529   | Layout 3 | `cc90cbd14e29`  |
| 1524   | Layout 3 | `cc90cbd14e29`  |
| 1519   | Layout 3 | `cc90cbd14e29`  |
| 1509   | Layout 3 | `cc90cbd14e29`  |
| 1506   | Layout 3 | `cc90cbd14e29`  |
| 1504   | Layout 3 | `cc90cbd14e29`  |
| 1500   | Layout 3 | `cc90cbd14e29`  |
| 1493   | Layout 3 | `cc90cbd14e29`  |
| 1489   | Layout 3 | `cc90cbd14e29`  |
| 1485   | Layout 3 | `cc90cbd14e29`  |
| 1481   | Layout 3 | `cc90cbd14e29`  |
| 1474   | Layout 3 | `cc90cbd14e29`  |
| 1466   | Layout 3 | `cc90cbd14e29`  |
| 1462   | Layout 3 | `cc90cbd14e29`  |
| 1459   | Layout 3 | `cc90cbd14e29`  |
| 1453   | Layout 3 | `cc90cbd14e29`  |
| 1450   | Layout 3 | `cc90cbd14e29`  |
| 1445   | Layout 3 | `cc90cbd14e29`  |
| 1439   | Layout 3 | `cc90cbd14e29`  |
| 1433   | Layout 3 | `cc90cbd14e29`  |
| 1430   | Layout 3 | `cc90cbd14e29`  |
| 1426   | Layout 3 | `cc90cbd14e29`  |
| 1421   | Layout 3 | `cc90cbd14e29`  |
| 1417   | Layout 3 | `cc90cbd14e29`  |
| 1416   | Layout 3 | `cc90cbd14e29`  |
| 1409   | Layout 3 | `cc90cbd14e29`  |
| 1405   | Layout 3 | `cc90cbd14e29`  |
| 1401   | Layout 3 | `cc90cbd14e29`  |
| 1396   | Layout 3 | `cc90cbd14e29`  |
| 1391   | Layout 3 | `cc90cbd14e29`  |
| 1390   | Layout 3 | `cc90cbd14e29`  |
| 1386   | Layout 3 | `cc90cbd14e29`  |
| 1381   | Layout 3 | `cc90cbd14e29`  |
| 1379   | Layout 3 | `cc90cbd14e29`  |
| 1372   | Layout 3 | `cc90cbd14e29`  |
| 1366   | Layout 3 | `cc90cbd14e29`  |
| 1364   | Layout 3 | `cc90cbd14e29`  |
| 1363   | Layout 3 | `cc90cbd14e29`  |
| 1360   | Layout 3 | `cc90cbd14e29`  |
| 1358   | Layout 3 | `cc90cbd14e29`  |
| 1355   | Layout 3 | `cc90cbd14e29`  |
| 1351   | Layout 3 | `cc90cbd14e29`  |
| 1348   | Layout 3 | `cc90cbd14e29`  |
| 1346   | Layout 3 | `cc90cbd14e29`  |
| 1341   | Layout 2 | `cc90cbd14e29`  |
| 1340   | Layout 2 | `cc90cbd14e29`  |
| 1338   | Layout 2 | `cc90cbd14e29`  |
| 1335   | Layout 2 | `cc90cbd14e29`  |
| 1333   | Layout 2 | `cc90cbd14e29`  |
| 1329   | Layout 2 | `cc90cbd14e29`  |
| 1327   | Layout 2 | `cc90cbd14e29`  |
| 1324   | Layout 2 | `cc90cbd14e29`  |
| 1321   | Layout 2 | `cc90cbd14e29`  |
| 1319   | Layout 1 | `cc90cbd14e29`  |
| 1318   | Layout 1 | `cc90cbd14e29`  |
| 1316   | No file  | `cc90cbd14e29`  |
| 1313   | No file  | `cc90cbd14e29`  |
| 1311   | No file  | `cc90cbd14e29`  |
| 1309   | No file  | `cc90cbd14e29`  |
| 1304   | No file  | `cc90cbd14e29`  |
| 1292   | No file  | `cc90cbd14e29`  |
| 1286   | No file  | `cc90cbd14e29`  |
| 1280   | No file  | `cc90cbd14e29`  |
| 1276   | No file  | `cc90cbd14e29`  |
| 1267   | No file  | `cc90cbd14e29`  |
| 1261   | No file  | `cc90cbd14e29`  |
| 1256   | No file  | `cc90cbd14e29`  |
| 1250   | No file  | `cc90cbd14e29`  |
| 1246   | No file  | `cc90cbd14e29`  |
| 1239   | No file  | `cc90cbd14e29`  |
| 1230   | No file  | `cc90cbd14e29`  |
| 1226   | No file  | `cc90cbd14e29`  |
| 1220   | No file  | `cc90cbd14e29`  |
| 1217   | No file  | `cc90cbd14e29`  |
| 1211   | No file  | `cc90cbd14e29`  |
| 1210   | No file  | `cc90cbd14e29`  |
| 1208   | No file  | `cc90cbd14e29`  |
| 1203   | No file  | `cc90cbd14e29`  |
| 1197   | No file  | `cc90cbd14e29`  |
| 1194   | No file  | `cc90cbd14e29`  |
| 1192   | No file  | `cc90cbd14e29`  |
| 1187   | No file  | `cc90cbd14e29`  |
| 1183   | No file  | `cc90cbd14e29`  |
| 1177   | No file  | `cc90cbd14e29`  |
| 1173   | No file  | `cc90cbd14e29`  |
| 1167   | No file  | `cc90cbd14e29`  |
| 1164   | No file  | `cc90cbd14e29`  |
| 1156   | No file  | `cc90cbd14e29`  |
| 1149   | No file  | `cc90cbd14e29`  |
| 1144   | No file  | `cc90cbd14e29`  |
| 1137   | No file  | `cc90cbd14e29`  |
| 1132   | No file  | `cc90cbd14e29`  |
| 1127   | No file  | `cc90cbd14e29`  |
| 1122   | No file  | `cc90cbd14e29`  |
| 1118   | No file  | `cc90cbd14e29`  |
| 1114   | No file  | `cc90cbd14e29`  |
| 1109   | No file  | `cc90cbd14e29`  |
| 1102   | No file  | `cc90cbd14e29`  |
| 1096   | No file  | `cc90cbd14e29`  |
| 1088   | No file  | `cc90cbd14e29`  |
| 1081   | No file  | `cc90cbd14e29`  |
| 1076   | No file  | `cc90cbd14e29`  |
| 1069   | No file  | `cc90cbd14e29`  |
| 1064   | No file  | `cc90cbd14e29`  |
| 1058   | No file  | `cc90cbd14e29`  |
| 1051   | No file  | `cc90cbd14e29`  |
| 1044   | No file  | `cc90cbd14e29`  |
| 1036   | No file  | `cc90cbd14e29`  |
| 1026   | No file  | `cc90cbd14e29`  |
| 1016   | No file  | `cc90cbd14e29`  |
| 1009   | No file  | `cc90cbd14e29`  |
| 1005   | No file  | `cc90cbd14e29`  |
| 1000   | No file  | `cc90cbd14e29`  |
| 998    | No file  | `cc90cbd14e29`  |
| 990    | No file  | `cc90cbd14e29`  |
| 979    | No file  | `cc90cbd14e29`  |
| 972    | No file  | `cc90cbd14e29`  |
| 963    | No file  | `cc90cbd14e29`  |
| 955    | No file  | `cc90cbd14e29`  |
| 946    | No file  | `cc90cbd14e29`  |
| 938    | No file  | `cc90cbd14e29`  |
| 927    | No file  | `cc90cbd14e29`  |
| 911    | No file  | `cc90cbd14e29`  |
| 904    | No file  | `cc90cbd14e29`  |
| 899    | No file  | `cc90cbd14e29`  |
| 894    | No file  | `cc90cbd14e29`  |
| 885    | No file  | `cc90cbd14e29`  |
| 879    | No file  | `cc90cbd14e29`  |
| 872    | No file  | `cc90cbd14e29`  |
| 864    | No file  | `cc90cbd14e29`  |
| 855    | No file  | `cc90cbd14e29`  |
| 853    | No file  | `cc90cbd14e29`  |
| 845    | No file  | `cc90cbd14e29`  |
| 837    | No file  | `cc90cbd14e29`  |
| 829    | No file  | `cc90cbd14e29`  |
| 822    | No file  | `cc90cbd14e29`  |
| 814    | No file  | `cc90cbd14e29`  |
| 805    | No file  | `cc90cbd14e29`  |
| 794    | No file  | `cc90cbd14e29`  |
| 787    | No file  | `cc90cbd14e29`  |
| 780    | No file  | `cc90cbd14e29`  |
| 771    | No file  | `cc90cbd14e29`  |
| 760    | No file  | `cc90cbd14e29`  |
| 748    | No file  | `cc90cbd14e29`  |
| 741    | No file  | `cc90cbd14e29`  |
| 736    | No file  | `cc90cbd14e29`  |
| 731    | No file  | `cc90cbd14e29`  |
| 723    | No file  | `cc90cbd14e29`  |
| 711    | No file  | `cc90cbd14e29`  |
| 707    | No file  | `cc90cbd14e29`  |
| 697    | No file  | `cc90cbd14e29`  |
| 689    | No file  | `cc90cbd14e29`  |
| 683    | No file  | `cc90cbd14e29`  |
| 678    | No file  | `cc90cbd14e29`  |
| 670    | No file  | `cc90cbd14e29`  |
| 661    | No file  | `cc90cbd14e29`  |
| 656    | No file  | `cc90cbd14e29`  |
| 652    | No file  | `cc90cbd14e29`  |
| 643    | No file  | `cc90cbd14e29`  |
| 637    | No file  | `cc90cbd14e29`  |
| 630    | No file  | `cc90cbd14e29`  |
| 627    | No file  | `cc90cbd14e29`  |
| 621    | No file  | `cc90cbd14e29`  |
| 617    | No file  | `cc90cbd14e29`  |
| 615    | No file  | `cc90cbd14e29`  |
| 606    | No file  | `cc90cbd14e29`  |
| 599    | No file  | `cc90cbd14e29`  |
| 592    | No file  | `cc90cbd14e29`  |
| 586    | No file  | `cc90cbd14e29`  |
| 577    | No file  | `cc90cbd14e29`  |
| 569    | No file  | `cc90cbd14e29`  |
| 561    | No file  | `cc90cbd14e29`  |
| 554    | No file  | `cc90cbd14e29`  |
| 542    | No file  | `cc90cbd14e29`  |
| 532    | No file  | `cc90cbd14e29`  |
| 531    | No file  | `cc90cbd14e29`  |
| 526    | No file  | `cc90cbd14e29`  |
| 521    | No file  | `cc90cbd14e29`  |
| 517    | No file  | `cc90cbd14e29`  |
| 510    | No file  | `cc90cbd14e29`  |
| 508    | No file  | `cc90cbd14e29`  |
| 504    | No file  | `cc90cbd14e29`  |
| 497    | No file  | `cc90cbd14e29`  |
| 491    | No file  | `cc90cbd14e29`  |
| 485    | No file  | `cc90cbd14e29`  |
| 478    | No file  | `cc90cbd14e29`  |
| 472    | No file  | `cc90cbd14e29`  |
| 466    | No file  | `cc90cbd14e29`  |
| 457    | No file  | `cc90cbd14e29`  |
| 452    | No file  | `cc90cbd14e29`  |
| 449    | No file  | `cc90cbd14e29`  |
| 435    | No file  | `cc90cbd14e29`  |

<!-- versions:end -->

## Companion Files

| File              | Required | Role                                                                                      |
| ----------------- | -------- | ----------------------------------------------------------------------------------------- |
| `tieroffset.dbss` | Optional | `key -> (data_offset, data_size)` of every row. The parser walks the main file without it |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset  | Type       | Field | Notes                               |
| ------- | ---------- | ----- | ----------------------------------- |
| `+0x00` | u32        | count | Number of rows: `27` on client 1784 |
| `+0x04` | Row[count] | rows  | See Row                             |

### Row (variable: 77 bytes + text)

| Offset                          | Type  | Field                       | Notes                                                                            |
| ------------------------------- | ----- | --------------------------- | -------------------------------------------------------------------------------- |
| `+0x00`                         | u32   | key                         | Equals `tier` on every row                                                       |
| `+0x04`                         | u8    | tier                        | `Tier`: `0` to `26`                                                              |
| `+0x05`                         | i64   | rank_minus_point            | `RankMinusPoint`: `0` on tier 0, `5000` on tier 26                               |
| `+0x0D`                         | i64   | rank_upgrade_default_point  | `RankUpgradeDefaultPoint`: `8000` on tier 3, `162000` on tier 26                 |
| `+0x15`                         | str16 | rank_upgrade_condition      | `RankUpgradeCondition`, a script: `checkranking(1);` on tier 26, empty on tier 0 |
| `rank_upgrade_condition+0x00`   | str8  | tier_icon_path              | `TierIconPath`: `shadowarena/Icon/Tier/SA_Icon_Tier_07.dds` on tier 0            |
| `tier_icon_path+0x00`           | str8  | tier_bg_path                | `TierBGPath`: `shadowarena/icon/tier/sa_icon_tier_07_bg.dds` on tier 0           |
| `tier_bg_path+0x00`             | str8  | tier_effect_path            | `TierEffectPath`: `fui_shadowArena_Lobby_Tier6` on tier 0, an effect name        |
| `tier_effect_path+0x00`         | str8  | tier_effect_bg_path         | `TierEffectBGPath`: `UI_SA_Lobby_Tier_01A` on every row                          |
| `tier_effect_bg_path+0x00`      | str8  | upgrade_tier_effect_path    | `UpgradeTierEffectPath`: The `tier_effect_path` with `_A` at its end             |
| `upgrade_tier_effect_path+0x00` | str8  | upgrade_tier_effect_bg_path | `UpgradeTierEffectBGPath`: `UI_SA_Lobby_Tier_01B` on every row                   |

### `tieroffset.dbss`

Bare offset table into `battletier.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                              |
| ------- | ----------------- | ----- | ---------------------------------- |
| `+0x00` | u32               | count | Equals the `battletier.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                     |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                      |
| ------- | ---- | ----------- | ------------------------------------------ |
| `+0x00` | u32  | key         | Tier of the row it points at               |
| `+0x04` | u32  | data_offset | Offset of `tier`, past the 4-byte `key`    |
| `+0x08` | u32  | data_size   | The row without its `key`: `254` on tier 0 |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`.

## Layout 2

The row has no key and no texture and effect names. `data_offset` points at
`tier`, the row start, and `data_size` is the whole row.

### Row (variable: 25 bytes + text)

| Offset  | Type  | Field                      | Notes       |
| ------- | ----- | -------------------------- | ----------- |
| `+0x00` | u8    | tier                       | `0` to `26` |
| `+0x01` | i64   | rank_minus_point           |             |
| `+0x09` | i64   | rank_upgrade_default_point |             |
| `+0x11` | str16 | rank_upgrade_condition     |             |

## Layout 1

The tier is a u32, and two rank ratios stand in place of the point
threshold. `data_offset` points at `tier`, the row start.

### Row (variable: 28 bytes + text)

| Offset                        | Type  | Field                  | Notes                                                                                                                  |
| ----------------------------- | ----- | ---------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                       | u32   | tier                   | `0` to `26`                                                                                                            |
| `+0x04`                       | i64   | rank_minus_point       |                                                                                                                        |
| `+0x0C`                       | str16 | rank_upgrade_condition |                                                                                                                        |
| `rank_upgrade_condition+0x00` | u32   | rank_ratio_min         | `RankRatioMin`: `950000` on tier 2, `0` on tier 26, `1,000,000` = 100%. `0xFFFFFFFF` on tiers 0 and 1, which have none |
| `rank_upgrade_condition+0x04` | u32   | rank_ratio_max         | `RankRatioMax`: `1000000` on tier 2, `10000` on tier 26, `0xFFFFFFFF` on tiers 0 and 1                                 |

## Field Names

The names are the columns of the `SA_RankTier_Table` sheet of the version
1784 server datasheets. All 27 rows of the client 1784 file equal the sheet
in every column the file has. The two columns it lacks, `RankRatioMin` and
`RankRatioMax`, are in the files of Layout 1, where they equal the sheet on
all 27 rows.

## Notes

- The handler (`_dbss/battletier/`) shows one row per tier. The columns of
  the other layouts stay empty.
