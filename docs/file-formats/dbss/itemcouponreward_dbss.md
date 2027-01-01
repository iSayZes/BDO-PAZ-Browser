# `itemcouponreward.dbss` Format

## Purpose

The coupon drop for selling an item by one of four sale types, one block of
rows per type. No client ships a row, so the file is only the four row counts
of `0`. The rows stay on the server, in its `ImperialTradeReward` sheet.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------------------- | ----- | -------------- | --------- |
| 2      | 1346 and later | `itemcouponreward.dbss`       | 16    | 4 Reward Block | 4         |
| 2      | 1346 and later | `itemcouponrewardoffset.dbss` | 20    | 4 Index Block  | 4         |
| 1      | 1256 to 1341   | `itemcouponreward.dbss`       | 20    | 4 Reward Block | 4         |
| 1      | 1256 to 1341   | `itemcouponrewardoffset.dbss` | 20    | 4 Index Block  | 4         |

| Layout | File                          | Known         | Unknown    |
| ------ | ----------------------------- | ------------- | ---------- |
| 2      | `itemcouponreward.dbss`       | 16 B (100.0%) | 0 B (0.0%) |
| 2      | `itemcouponrewardoffset.dbss` | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `itemcouponreward.dbss`       | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `itemcouponrewardoffset.dbss` | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `187e083823fc`  |
| 3561   | Layout 2 | `187e083823fc`  |
| 3537   | Layout 2 | `187e083823fc`  |
| 3483   | Layout 2 | `187e083823fc`  |
| 3482   | Layout 2 | `187e083823fc`  |
| 3474   | Layout 2 | `187e083823fc`  |
| 3473   | Layout 2 | `187e083823fc`  |
| 3464   | Layout 2 | `187e083823fc`  |
| 3458   | Layout 2 | `187e083823fc`  |
| 3454   | Layout 2 | `187e083823fc`  |
| 3444   | Layout 2 | `187e083823fc`  |
| 3435   | Layout 2 | `187e083823fc`  |
| 3426   | Layout 2 | `187e083823fc`  |
| 3418   | Layout 2 | `187e083823fc`  |
| 3412   | Layout 2 | `187e083823fc`  |
| 3402   | Layout 2 | `187e083823fc`  |
| 3396   | Layout 2 | `187e083823fc`  |
| 3387   | Layout 2 | `187e083823fc`  |
| 3381   | Layout 2 | `187e083823fc`  |
| 3373   | Layout 2 | `187e083823fc`  |
| 3364   | Layout 2 | `187e083823fc`  |
| 3356   | Layout 2 | `187e083823fc`  |
| 3349   | Layout 2 | `187e083823fc`  |
| 3342   | Layout 2 | `187e083823fc`  |
| 3335   | Layout 2 | `187e083823fc`  |
| 3326   | Layout 2 | `187e083823fc`  |
| 3321   | Layout 2 | `187e083823fc`  |
| 3314   | Layout 2 | `187e083823fc`  |
| 3303   | Layout 2 | `187e083823fc`  |
| 3302   | Layout 2 | `187e083823fc`  |
| 3293   | Layout 2 | `187e083823fc`  |
| 3283   | Layout 2 | `187e083823fc`  |
| 3275   | Layout 2 | `187e083823fc`  |
| 3267   | Layout 2 | `187e083823fc`  |
| 3258   | Layout 2 | `187e083823fc`  |
| 3251   | Layout 2 | `187e083823fc`  |
| 3242   | Layout 2 | `187e083823fc`  |
| 3235   | Layout 2 | `187e083823fc`  |
| 3229   | Layout 2 | `187e083823fc`  |
| 3212   | Layout 2 | `187e083823fc`  |
| 3203   | Layout 2 | `187e083823fc`  |
| 3193   | Layout 2 | `187e083823fc`  |
| 3186   | Layout 2 | `187e083823fc`  |
| 3177   | Layout 2 | `187e083823fc`  |
| 3169   | Layout 2 | `187e083823fc`  |
| 3158   | Layout 2 | `187e083823fc`  |
| 3151   | Layout 2 | `187e083823fc`  |
| 3144   | Layout 2 | `187e083823fc`  |
| 3133   | Layout 2 | `187e083823fc`  |
| 3125   | Layout 2 | `187e083823fc`  |
| 3118   | Layout 2 | `187e083823fc`  |
| 3111   | Layout 2 | `187e083823fc`  |
| 3103   | Layout 2 | `187e083823fc`  |
| 3095   | Layout 2 | `187e083823fc`  |
| 3086   | Layout 2 | `187e083823fc`  |
| 3072   | Layout 2 | `187e083823fc`  |
| 3062   | Layout 2 | `187e083823fc`  |
| 3052   | Layout 2 | `187e083823fc`  |
| 3045   | Layout 2 | `187e083823fc`  |
| 3037   | Layout 2 | `187e083823fc`  |
| 3030   | Layout 2 | `187e083823fc`  |
| 3021   | Layout 2 | `187e083823fc`  |
| 3012   | Layout 2 | `187e083823fc`  |
| 3002   | Layout 2 | `187e083823fc`  |
| 2995   | Layout 2 | `187e083823fc`  |
| 2987   | Layout 2 | `187e083823fc`  |
| 2978   | Layout 2 | `187e083823fc`  |
| 2970   | Layout 2 | `187e083823fc`  |
| 2959   | Layout 2 | `187e083823fc`  |
| 2951   | Layout 2 | `187e083823fc`  |
| 2942   | Layout 2 | `187e083823fc`  |
| 2935   | Layout 2 | `187e083823fc`  |
| 2932   | Layout 2 | `187e083823fc`  |
| 2923   | Layout 2 | `187e083823fc`  |
| 2919   | Layout 2 | `187e083823fc`  |
| 2907   | Layout 2 | `187e083823fc`  |
| 2900   | Layout 2 | `187e083823fc`  |
| 2891   | Layout 2 | `187e083823fc`  |
| 2882   | Layout 2 | `187e083823fc`  |
| 2872   | Layout 2 | `187e083823fc`  |
| 2863   | Layout 2 | `187e083823fc`  |
| 2855   | Layout 2 | `187e083823fc`  |
| 2849   | Layout 2 | `187e083823fc`  |
| 2844   | Layout 2 | `187e083823fc`  |
| 2834   | Layout 2 | `187e083823fc`  |
| 2825   | Layout 2 | `187e083823fc`  |
| 2819   | Layout 2 | `187e083823fc`  |
| 2811   | Layout 2 | `187e083823fc`  |
| 2803   | Layout 2 | `187e083823fc`  |
| 2794   | Layout 2 | `187e083823fc`  |
| 2783   | Layout 2 | `187e083823fc`  |
| 2774   | Layout 2 | `187e083823fc`  |
| 2765   | Layout 2 | `187e083823fc`  |
| 2756   | Layout 2 | `187e083823fc`  |
| 2750   | Layout 2 | `187e083823fc`  |
| 2743   | Layout 2 | `187e083823fc`  |
| 2736   | Layout 2 | `187e083823fc`  |
| 2726   | Layout 2 | `187e083823fc`  |
| 2717   | Layout 2 | `187e083823fc`  |
| 2709   | Layout 2 | `187e083823fc`  |
| 2703   | Layout 2 | `187e083823fc`  |
| 2695   | Layout 2 | `187e083823fc`  |
| 2684   | Layout 2 | `187e083823fc`  |
| 2672   | Layout 2 | `187e083823fc`  |
| 2665   | Layout 2 | `187e083823fc`  |
| 2657   | Layout 2 | `187e083823fc`  |
| 2649   | Layout 2 | `187e083823fc`  |
| 2644   | Layout 2 | `187e083823fc`  |
| 2637   | Layout 2 | `187e083823fc`  |
| 2629   | Layout 2 | `187e083823fc`  |
| 2619   | Layout 2 | `187e083823fc`  |
| 2612   | Layout 2 | `187e083823fc`  |
| 2606   | Layout 2 | `187e083823fc`  |
| 2602   | Layout 2 | `187e083823fc`  |
| 2601   | Layout 2 | `187e083823fc`  |
| 2592   | Layout 2 | `187e083823fc`  |
| 2583   | Layout 2 | `187e083823fc`  |
| 2575   | Layout 2 | `187e083823fc`  |
| 2567   | Layout 2 | `187e083823fc`  |
| 2560   | Layout 2 | `187e083823fc`  |
| 2553   | Layout 2 | `187e083823fc`  |
| 2545   | Layout 2 | `187e083823fc`  |
| 2538   | Layout 2 | `187e083823fc`  |
| 2529   | Layout 2 | `187e083823fc`  |
| 2519   | Layout 2 | `187e083823fc`  |
| 2513   | Layout 2 | `187e083823fc`  |
| 2510   | Layout 2 | `187e083823fc`  |
| 2507   | Layout 2 | `187e083823fc`  |
| 2503   | Layout 2 | `187e083823fc`  |
| 2498   | Layout 2 | `187e083823fc`  |
| 2492   | Layout 2 | `187e083823fc`  |
| 2487   | Layout 2 | `187e083823fc`  |
| 2480   | Layout 2 | `187e083823fc`  |
| 2474   | Layout 2 | `187e083823fc`  |
| 2468   | Layout 2 | `187e083823fc`  |
| 2460   | Layout 2 | `187e083823fc`  |
| 2453   | Layout 2 | `187e083823fc`  |
| 2444   | Layout 2 | `187e083823fc`  |
| 2438   | Layout 2 | `187e083823fc`  |
| 2434   | Layout 2 | `187e083823fc`  |
| 2429   | Layout 2 | `187e083823fc`  |
| 2421   | Layout 2 | `187e083823fc`  |
| 2414   | Layout 2 | `187e083823fc`  |
| 2407   | Layout 2 | `187e083823fc`  |
| 2401   | Layout 2 | `187e083823fc`  |
| 2397   | Layout 2 | `187e083823fc`  |
| 2393   | Layout 2 | `187e083823fc`  |
| 2384   | Layout 2 | `187e083823fc`  |
| 2378   | Layout 2 | `187e083823fc`  |
| 2372   | Layout 2 | `187e083823fc`  |
| 2358   | Layout 2 | `187e083823fc`  |
| 2352   | Layout 2 | `187e083823fc`  |
| 2347   | Layout 2 | `187e083823fc`  |
| 2343   | Layout 2 | `187e083823fc`  |
| 2335   | Layout 2 | `187e083823fc`  |
| 2327   | Layout 2 | `187e083823fc`  |
| 2324   | Layout 2 | `187e083823fc`  |
| 2319   | Layout 2 | `187e083823fc`  |
| 2313   | Layout 2 | `187e083823fc`  |
| 2308   | Layout 2 | `187e083823fc`  |
| 2302   | Layout 2 | `187e083823fc`  |
| 2295   | Layout 2 | `187e083823fc`  |
| 2290   | Layout 2 | `187e083823fc`  |
| 2284   | Layout 2 | `187e083823fc`  |
| 2276   | Layout 2 | `187e083823fc`  |
| 2269   | Layout 2 | `187e083823fc`  |
| 2259   | Layout 2 | `187e083823fc`  |
| 2250   | Layout 2 | `187e083823fc`  |
| 2243   | Layout 2 | `187e083823fc`  |
| 2235   | Layout 2 | `187e083823fc`  |
| 2229   | Layout 2 | `187e083823fc`  |
| 2224   | Layout 2 | `187e083823fc`  |
| 2218   | Layout 2 | `187e083823fc`  |
| 2215   | Layout 2 | `187e083823fc`  |
| 2207   | Layout 2 | `187e083823fc`  |
| 2203   | Layout 2 | `187e083823fc`  |
| 2196   | Layout 2 | `187e083823fc`  |
| 2192   | Layout 2 | `187e083823fc`  |
| 2189   | Layout 2 | `187e083823fc`  |
| 2183   | Layout 2 | `187e083823fc`  |
| 2179   | Layout 2 | `187e083823fc`  |
| 2171   | Layout 2 | `187e083823fc`  |
| 2163   | Layout 2 | `187e083823fc`  |
| 2156   | Layout 2 | `187e083823fc`  |
| 2151   | Layout 2 | `187e083823fc`  |
| 2147   | Layout 2 | `187e083823fc`  |
| 2142   | Layout 2 | `187e083823fc`  |
| 2138   | Layout 2 | `187e083823fc`  |
| 2134   | Layout 2 | `187e083823fc`  |
| 2130   | Layout 2 | `187e083823fc`  |
| 2122   | Layout 2 | `187e083823fc`  |
| 2107   | Layout 2 | `187e083823fc`  |
| 2098   | Layout 2 | `187e083823fc`  |
| 2089   | Layout 2 | `187e083823fc`  |
| 2081   | Layout 2 | `187e083823fc`  |
| 2073   | Layout 2 | `187e083823fc`  |
| 2067   | Layout 2 | `187e083823fc`  |
| 2063   | Layout 2 | `187e083823fc`  |
| 2059   | Layout 2 | `187e083823fc`  |
| 2052   | Layout 2 | `187e083823fc`  |
| 2044   | Layout 2 | `187e083823fc`  |
| 2039   | Layout 2 | `187e083823fc`  |
| 2032   | Layout 2 | `187e083823fc`  |
| 2025   | Layout 2 | `187e083823fc`  |
| 2011   | Layout 2 | `187e083823fc`  |
| 2005   | Layout 2 | `187e083823fc`  |
| 2000   | Layout 2 | `187e083823fc`  |
| 1996   | Layout 2 | `187e083823fc`  |
| 1991   | Layout 2 | `187e083823fc`  |
| 1985   | Layout 2 | `187e083823fc`  |
| 1980   | Layout 2 | `187e083823fc`  |
| 1969   | Layout 2 | `187e083823fc`  |
| 1964   | Layout 2 | `187e083823fc`  |
| 1958   | Layout 2 | `187e083823fc`  |
| 1950   | Layout 2 | `187e083823fc`  |
| 1945   | Layout 2 | `187e083823fc`  |
| 1937   | Layout 2 | `187e083823fc`  |
| 1933   | Layout 2 | `187e083823fc`  |
| 1927   | Layout 2 | `187e083823fc`  |
| 1921   | Layout 2 | `187e083823fc`  |
| 1914   | Layout 2 | `187e083823fc`  |
| 1908   | Layout 2 | `187e083823fc`  |
| 1897   | Layout 2 | `187e083823fc`  |
| 1892   | Layout 2 | `187e083823fc`  |
| 1886   | Layout 2 | `187e083823fc`  |
| 1881   | Layout 2 | `187e083823fc`  |
| 1871   | Layout 2 | `187e083823fc`  |
| 1866   | Layout 2 | `187e083823fc`  |
| 1862   | Layout 2 | `187e083823fc`  |
| 1854   | Layout 2 | `187e083823fc`  |
| 1846   | Layout 2 | `187e083823fc`  |
| 1838   | Layout 2 | `187e083823fc`  |
| 1832   | Layout 2 | `187e083823fc`  |
| 1826   | Layout 2 | `187e083823fc`  |
| 1822   | Layout 2 | `187e083823fc`  |
| 1818   | Layout 2 | `187e083823fc`  |
| 1804   | Layout 2 | `187e083823fc`  |
| 1794   | Layout 2 | `187e083823fc`  |
| 1790   | Layout 2 | `187e083823fc`  |
| 1784   | Layout 2 | `187e083823fc`  |
| 1774   | Layout 2 | `187e083823fc`  |
| 1771   | Layout 2 | `187e083823fc`  |
| 1762   | Layout 2 | `187e083823fc`  |
| 1759   | Layout 2 | `187e083823fc`  |
| 1754   | Layout 2 | `187e083823fc`  |
| 1749   | Layout 2 | `187e083823fc`  |
| 1743   | Layout 2 | `187e083823fc`  |
| 1737   | Layout 2 | `187e083823fc`  |
| 1731   | Layout 2 | `187e083823fc`  |
| 1725   | Layout 2 | `187e083823fc`  |
| 1717   | Layout 2 | `187e083823fc`  |
| 1710   | Layout 2 | `187e083823fc`  |
| 1704   | Layout 2 | `187e083823fc`  |
| 1698   | Layout 2 | `187e083823fc`  |
| 1690   | Layout 2 | `187e083823fc`  |
| 1685   | Layout 2 | `187e083823fc`  |
| 1680   | Layout 2 | `187e083823fc`  |
| 1674   | Layout 2 | `187e083823fc`  |
| 1668   | Layout 2 | `187e083823fc`  |
| 1659   | Layout 2 | `187e083823fc`  |
| 1649   | Layout 2 | `187e083823fc`  |
| 1642   | Layout 2 | `187e083823fc`  |
| 1636   | Layout 2 | `187e083823fc`  |
| 1628   | Layout 2 | `187e083823fc`  |
| 1622   | Layout 2 | `187e083823fc`  |
| 1614   | Layout 2 | `187e083823fc`  |
| 1608   | Layout 2 | `187e083823fc`  |
| 1602   | Layout 2 | `187e083823fc`  |
| 1598   | Layout 2 | `187e083823fc`  |
| 1594   | Layout 2 | `187e083823fc`  |
| 1590   | Layout 2 | `187e083823fc`  |
| 1587   | Layout 2 | `187e083823fc`  |
| 1584   | Layout 2 | `187e083823fc`  |
| 1579   | Layout 2 | `187e083823fc`  |
| 1572   | Layout 2 | `187e083823fc`  |
| 1565   | Layout 2 | `187e083823fc`  |
| 1559   | Layout 2 | `187e083823fc`  |
| 1554   | Layout 2 | `187e083823fc`  |
| 1547   | Layout 2 | `187e083823fc`  |
| 1537   | Layout 2 | `187e083823fc`  |
| 1529   | Layout 2 | `187e083823fc`  |
| 1524   | Layout 2 | `187e083823fc`  |
| 1519   | Layout 2 | `187e083823fc`  |
| 1509   | Layout 2 | `187e083823fc`  |
| 1506   | Layout 2 | `187e083823fc`  |
| 1504   | Layout 2 | `187e083823fc`  |
| 1500   | Layout 2 | `187e083823fc`  |
| 1493   | Layout 2 | `187e083823fc`  |
| 1489   | Layout 2 | `187e083823fc`  |
| 1485   | Layout 2 | `187e083823fc`  |
| 1481   | Layout 2 | `187e083823fc`  |
| 1474   | Layout 2 | `187e083823fc`  |
| 1466   | Layout 2 | `187e083823fc`  |
| 1462   | Layout 2 | `187e083823fc`  |
| 1459   | Layout 2 | `187e083823fc`  |
| 1453   | Layout 2 | `187e083823fc`  |
| 1450   | Layout 2 | `187e083823fc`  |
| 1445   | Layout 2 | `187e083823fc`  |
| 1439   | Layout 2 | `187e083823fc`  |
| 1433   | Layout 2 | `187e083823fc`  |
| 1430   | Layout 2 | `187e083823fc`  |
| 1426   | Layout 2 | `187e083823fc`  |
| 1421   | Layout 2 | `187e083823fc`  |
| 1417   | Layout 2 | `187e083823fc`  |
| 1416   | Layout 2 | `187e083823fc`  |
| 1409   | Layout 2 | `187e083823fc`  |
| 1405   | Layout 2 | `187e083823fc`  |
| 1401   | Layout 2 | `187e083823fc`  |
| 1396   | Layout 2 | `187e083823fc`  |
| 1391   | Layout 2 | `187e083823fc`  |
| 1390   | Layout 2 | `187e083823fc`  |
| 1386   | Layout 2 | `187e083823fc`  |
| 1381   | Layout 2 | `187e083823fc`  |
| 1379   | Layout 2 | `187e083823fc`  |
| 1372   | Layout 2 | `187e083823fc`  |
| 1366   | Layout 2 | `187e083823fc`  |
| 1364   | Layout 2 | `187e083823fc`  |
| 1363   | Layout 2 | `187e083823fc`  |
| 1360   | Layout 2 | `187e083823fc`  |
| 1358   | Layout 2 | `187e083823fc`  |
| 1355   | Layout 2 | `187e083823fc`  |
| 1351   | Layout 2 | `187e083823fc`  |
| 1348   | Layout 2 | `187e083823fc`  |
| 1346   | Layout 2 | `187e083823fc`  |
| 1341   | Layout 1 | `187e083823fc`  |
| 1340   | Layout 1 | `187e083823fc`  |
| 1338   | Layout 1 | `187e083823fc`  |
| 1335   | Layout 1 | `187e083823fc`  |
| 1333   | Layout 1 | `187e083823fc`  |
| 1329   | Layout 1 | `187e083823fc`  |
| 1327   | Layout 1 | `187e083823fc`  |
| 1324   | Layout 1 | `187e083823fc`  |
| 1321   | Layout 1 | `187e083823fc`  |
| 1319   | Layout 1 | `187e083823fc`  |
| 1318   | Layout 1 | `187e083823fc`  |
| 1316   | Layout 1 | `187e083823fc`  |
| 1313   | Layout 1 | `187e083823fc`  |
| 1311   | Layout 1 | `187e083823fc`  |
| 1309   | Layout 1 | `187e083823fc`  |
| 1304   | Layout 1 | `187e083823fc`  |
| 1292   | Layout 1 | `187e083823fc`  |
| 1286   | Layout 1 | `187e083823fc`  |
| 1280   | Layout 1 | `187e083823fc`  |
| 1276   | Layout 1 | `187e083823fc`  |
| 1267   | Layout 1 | `187e083823fc`  |
| 1261   | Layout 1 | `187e083823fc`  |
| 1256   | Layout 1 | `187e083823fc`  |
| 1250   | No file  | `187e083823fc`  |
| 1246   | No file  | `187e083823fc`  |
| 1239   | No file  | `187e083823fc`  |
| 1230   | No file  | `187e083823fc`  |
| 1226   | No file  | `187e083823fc`  |
| 1220   | No file  | `187e083823fc`  |
| 1217   | No file  | `187e083823fc`  |
| 1211   | No file  | `187e083823fc`  |
| 1210   | No file  | `187e083823fc`  |
| 1208   | No file  | `187e083823fc`  |
| 1203   | No file  | `187e083823fc`  |
| 1197   | No file  | `187e083823fc`  |
| 1194   | No file  | `187e083823fc`  |
| 1192   | No file  | `187e083823fc`  |
| 1187   | No file  | `187e083823fc`  |
| 1183   | No file  | `187e083823fc`  |
| 1177   | No file  | `187e083823fc`  |
| 1173   | No file  | `187e083823fc`  |
| 1167   | No file  | `187e083823fc`  |
| 1164   | No file  | `187e083823fc`  |
| 1156   | No file  | `187e083823fc`  |
| 1149   | No file  | `187e083823fc`  |
| 1144   | No file  | `187e083823fc`  |
| 1137   | No file  | `187e083823fc`  |
| 1132   | No file  | `187e083823fc`  |
| 1127   | No file  | `187e083823fc`  |
| 1122   | No file  | `187e083823fc`  |
| 1118   | No file  | `187e083823fc`  |
| 1114   | No file  | `187e083823fc`  |
| 1109   | No file  | `187e083823fc`  |
| 1102   | No file  | `187e083823fc`  |
| 1096   | No file  | `187e083823fc`  |
| 1088   | No file  | `187e083823fc`  |
| 1081   | No file  | `187e083823fc`  |
| 1076   | No file  | `187e083823fc`  |
| 1069   | No file  | `187e083823fc`  |
| 1064   | No file  | `187e083823fc`  |
| 1058   | No file  | `187e083823fc`  |
| 1051   | No file  | `187e083823fc`  |
| 1044   | No file  | `187e083823fc`  |
| 1036   | No file  | `187e083823fc`  |
| 1026   | No file  | `187e083823fc`  |
| 1016   | No file  | `187e083823fc`  |
| 1009   | No file  | `187e083823fc`  |
| 1005   | No file  | `187e083823fc`  |
| 1000   | No file  | `187e083823fc`  |
| 998    | No file  | `187e083823fc`  |
| 990    | No file  | `187e083823fc`  |
| 979    | No file  | `187e083823fc`  |
| 972    | No file  | `187e083823fc`  |
| 963    | No file  | `187e083823fc`  |
| 955    | No file  | `187e083823fc`  |
| 946    | No file  | `187e083823fc`  |
| 938    | No file  | `187e083823fc`  |
| 927    | No file  | `187e083823fc`  |
| 911    | No file  | `187e083823fc`  |
| 904    | No file  | `187e083823fc`  |
| 899    | No file  | `187e083823fc`  |
| 894    | No file  | `187e083823fc`  |
| 885    | No file  | `187e083823fc`  |
| 879    | No file  | `187e083823fc`  |
| 872    | No file  | `187e083823fc`  |
| 864    | No file  | `187e083823fc`  |
| 855    | No file  | `187e083823fc`  |
| 853    | No file  | `187e083823fc`  |
| 845    | No file  | `187e083823fc`  |
| 837    | No file  | `187e083823fc`  |
| 829    | No file  | `187e083823fc`  |
| 822    | No file  | `187e083823fc`  |
| 814    | No file  | `187e083823fc`  |
| 805    | No file  | `187e083823fc`  |
| 794    | No file  | `187e083823fc`  |
| 787    | No file  | `187e083823fc`  |
| 780    | No file  | `187e083823fc`  |
| 771    | No file  | `187e083823fc`  |
| 760    | No file  | `187e083823fc`  |
| 748    | No file  | `187e083823fc`  |
| 741    | No file  | `187e083823fc`  |
| 736    | No file  | `187e083823fc`  |
| 731    | No file  | `187e083823fc`  |
| 723    | No file  | `187e083823fc`  |
| 711    | No file  | `187e083823fc`  |
| 707    | No file  | `187e083823fc`  |
| 697    | No file  | `187e083823fc`  |
| 689    | No file  | `187e083823fc`  |
| 683    | No file  | `187e083823fc`  |
| 678    | No file  | `187e083823fc`  |
| 670    | No file  | `187e083823fc`  |
| 661    | No file  | `187e083823fc`  |
| 656    | No file  | `187e083823fc`  |
| 652    | No file  | `187e083823fc`  |
| 643    | No file  | `187e083823fc`  |
| 637    | No file  | `187e083823fc`  |
| 630    | No file  | `187e083823fc`  |
| 627    | No file  | `187e083823fc`  |
| 621    | No file  | `187e083823fc`  |
| 617    | No file  | `187e083823fc`  |
| 615    | No file  | `187e083823fc`  |
| 606    | No file  | `187e083823fc`  |
| 599    | No file  | `187e083823fc`  |
| 592    | No file  | `187e083823fc`  |
| 586    | No file  | `187e083823fc`  |
| 577    | No file  | `187e083823fc`  |
| 569    | No file  | `187e083823fc`  |
| 561    | No file  | `187e083823fc`  |
| 554    | No file  | `187e083823fc`  |
| 542    | No file  | `187e083823fc`  |
| 532    | No file  | `187e083823fc`  |
| 531    | No file  | `187e083823fc`  |
| 526    | No file  | `187e083823fc`  |
| 521    | No file  | `187e083823fc`  |
| 517    | No file  | `187e083823fc`  |
| 510    | No file  | `187e083823fc`  |
| 508    | No file  | `187e083823fc`  |
| 504    | No file  | `187e083823fc`  |
| 497    | No file  | `187e083823fc`  |
| 491    | No file  | `187e083823fc`  |
| 485    | No file  | `187e083823fc`  |
| 478    | No file  | `187e083823fc`  |
| 472    | No file  | `187e083823fc`  |
| 466    | No file  | `187e083823fc`  |
| 457    | No file  | `187e083823fc`  |
| 452    | No file  | `187e083823fc`  |
| 449    | No file  | `187e083823fc`  |
| 435    | No file  | `187e083823fc`  |

<!-- versions:end -->

## Companion Files

| File                          | Required | Role                                                                 |
| ----------------------------- | -------- | -------------------------------------------------------------------- |
| `itemcouponrewardoffset.dbss` | Optional | Offset companion, with the same four blocks                         |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type            | Field  | Notes                                            |
| ------- | --------------- | ------ | ------------------------------------------------ |
| `+0x00` | Reward Block[4] | blocks | One per `coupon_type`, in the order of its values |

### Reward Block (variable: 4 bytes + rows)

| Offset  | Type                  | Field     | Notes                            |
| ------- | --------------------- | --------- | -------------------------------- |
| `+0x00` | u32                   | row_count | `0` in every block of each client |
| `+0x04` | Reward Row[row_count] | rows      | See Reward Row                   |

### Reward Row (11 bytes)

No client has a row. The shape is the one the game code of client 1784 reads.

| Offset  | Type | Field                | Notes                                                    |
| ------- | ---- | -------------------- | -------------------------------------------------------- |
| `+0x00` | u32  | key                  | Item key of the sold item                                |
| `+0x04` | u16  | coupon_drop_item_key | [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) group |
| `+0x06` | u8   | coupon_type          | See Field Names                                          |
| `+0x07` | u32  | reward_rate          | In parts per million, `1,000,000` at most                |

### `itemcouponrewardoffset.dbss`

20 bytes: a block count of `4`, then four row counts of `0`, as in
`lifeexpoffset.dbss` ([lifeexp](lifeexp_dbss.md)). An index row was never
seen, so its size is not known.

| Offset  | Type                      | Field       | Notes                                |
| ------- | ------------------------- | ----------- | ------------------------------------ |
| `+0x00` | u32                       | block_count | `4`                                  |
| `+0x04` | Index Block[block_count]  | blocks      | One per `coupon_type`                |

### Index Block (4 bytes)

| Offset  | Type | Field     | Notes             |
| ------- | ---- | --------- | ----------------- |
| `+0x00` | u32  | row_count | `0` in every block |

## Layout 1

The main file has a block count too, as its offset companion does. Only the
File Layout differs from Layout 2.

### File Layout

| Offset  | Type                      | Field       | Notes                 |
| ------- | ------------------------- | ----------- | --------------------- |
| `+0x00` | u32                       | block_count | `4`                   |
| `+0x04` | Reward Block[block_count] | blocks      | One per `coupon_type` |

## Field Names

The names are the members of the 2016 client's
`gc::ItemCouponRewardStaticStatus`, and the columns are those of the
`ImperialTradeReward` sheet. The game code of client 1784 reads the rows in
the file order below:

| Field                  | 2016 member          | Sheet column         |
| ---------------------- | -------------------- | -------------------- |
| `key`                  | `_key`               | `Key`                |
| `coupon_drop_item_key` | `_couponDropItemKey` | `RewardDropGroupKey` |
| `coupon_type`          | `_couponType`        | `Type`               |
| `reward_rate`          | `_rewardRate`        | `ExchangeRate`       |

The row check of client 1784 rejects a `coupon_type` of `4` or more, a
`coupon_drop_item_key` of `0` and a `reward_rate` above 1,000,000. `key` must
be an item for types 0, 2 and 3 and is not checked for type 1.

`coupon_type` is the 2016 `gc::ECouponType`. The sheet's Korean
comment on `Type` says which sale it counts, and on `Key` that selling the
item with that key gives the coupon:

| ID  | Enum                          | Sheet comment                                            |
| --- | ----------------------------- | -------------------------------------------------------- |
| 0   | `ECouponType_TerritorySupply` | Imperial delivery, imperial crafting or fishing delivery |
| 1   | `ECouponType_Vehicle`         | Horse delivery                                           |
| 2   | `ECouponType_NpcWorking`      | House crafting                                           |
| 3   | `ECouponType_Trade`           | General trade                                            |

`ECouponType_Max` is `4`, the number of blocks. The `ImperialTradeReward`
sheet of the version 1784 server datasheets holds 2,038 rows of all four
types. `global_define_cpp_enum.luac` has no coupon type enum.

## Notes

- `python browser.py --list *coupon*` shows `coupon.dbss` and
  `couponoffset.dbss` as the only other coupon tables; they are separate files
  with their own layout.
- The client Lua has no reference to the table. `widget/coupon/coupon.luac`
  only forwards `FromClient_UseCouponItem(itemWhereType, slotNo)` to
  `ToClient_RegisterCoupon`.
- The handler (`_dbss/itemcouponreward/`) shows every count of the two files
  and raises an error when a block has rows, so a client that ships rows shows
  up as a parse error.
