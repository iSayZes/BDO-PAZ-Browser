# `battleroyalemessageshowtime.bss` Format

## Purpose

How long the battle royale (Shadow Arena) waits before it shows the end of a
round, for a victory and for a defeat. One record, no row count. Clients 1774
to 2538 ship both values as `0`, and the file is gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------------------- | ----- | -------------- | --------- |
| 1      | 1506 and later | `battleroyalemessageshowtime.bss` | 24    | 1 String Table | 4         |

| Layout | File                              | Known         | Unknown    |
| ------ | --------------------------------- | ------------- | ---------- |
| 1      | `battleroyalemessageshowtime.bss` | 24 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `12daea54096b`  |
| 3561   | No file  | `12daea54096b`  |
| 3537   | No file  | `12daea54096b`  |
| 3483   | No file  | `12daea54096b`  |
| 3482   | No file  | `12daea54096b`  |
| 3474   | No file  | `12daea54096b`  |
| 3473   | No file  | `12daea54096b`  |
| 3464   | No file  | `12daea54096b`  |
| 3458   | No file  | `12daea54096b`  |
| 3454   | No file  | `12daea54096b`  |
| 3444   | No file  | `12daea54096b`  |
| 3435   | No file  | `12daea54096b`  |
| 3426   | No file  | `12daea54096b`  |
| 3418   | No file  | `12daea54096b`  |
| 3412   | No file  | `12daea54096b`  |
| 3402   | No file  | `12daea54096b`  |
| 3396   | No file  | `12daea54096b`  |
| 3387   | No file  | `12daea54096b`  |
| 3381   | No file  | `12daea54096b`  |
| 3373   | No file  | `12daea54096b`  |
| 3364   | No file  | `12daea54096b`  |
| 3356   | No file  | `12daea54096b`  |
| 3349   | No file  | `12daea54096b`  |
| 3342   | No file  | `12daea54096b`  |
| 3335   | No file  | `12daea54096b`  |
| 3326   | No file  | `12daea54096b`  |
| 3321   | No file  | `12daea54096b`  |
| 3314   | No file  | `12daea54096b`  |
| 3303   | No file  | `12daea54096b`  |
| 3302   | No file  | `12daea54096b`  |
| 3293   | No file  | `12daea54096b`  |
| 3283   | No file  | `12daea54096b`  |
| 3275   | No file  | `12daea54096b`  |
| 3267   | No file  | `12daea54096b`  |
| 3258   | No file  | `12daea54096b`  |
| 3251   | No file  | `12daea54096b`  |
| 3242   | No file  | `12daea54096b`  |
| 3235   | No file  | `12daea54096b`  |
| 3229   | No file  | `12daea54096b`  |
| 3212   | No file  | `12daea54096b`  |
| 3203   | No file  | `12daea54096b`  |
| 3193   | No file  | `12daea54096b`  |
| 3186   | No file  | `12daea54096b`  |
| 3177   | No file  | `12daea54096b`  |
| 3169   | No file  | `12daea54096b`  |
| 3158   | No file  | `12daea54096b`  |
| 3151   | No file  | `12daea54096b`  |
| 3144   | No file  | `12daea54096b`  |
| 3133   | No file  | `12daea54096b`  |
| 3125   | No file  | `12daea54096b`  |
| 3118   | No file  | `12daea54096b`  |
| 3111   | No file  | `12daea54096b`  |
| 3103   | No file  | `12daea54096b`  |
| 3095   | No file  | `12daea54096b`  |
| 3086   | No file  | `12daea54096b`  |
| 3072   | No file  | `12daea54096b`  |
| 3062   | No file  | `12daea54096b`  |
| 3052   | No file  | `12daea54096b`  |
| 3045   | No file  | `12daea54096b`  |
| 3037   | No file  | `12daea54096b`  |
| 3030   | No file  | `12daea54096b`  |
| 3021   | No file  | `12daea54096b`  |
| 3012   | No file  | `12daea54096b`  |
| 3002   | No file  | `12daea54096b`  |
| 2995   | No file  | `12daea54096b`  |
| 2987   | No file  | `12daea54096b`  |
| 2978   | No file  | `12daea54096b`  |
| 2970   | No file  | `12daea54096b`  |
| 2959   | No file  | `12daea54096b`  |
| 2951   | No file  | `12daea54096b`  |
| 2942   | No file  | `12daea54096b`  |
| 2935   | No file  | `12daea54096b`  |
| 2932   | No file  | `12daea54096b`  |
| 2923   | No file  | `12daea54096b`  |
| 2919   | No file  | `12daea54096b`  |
| 2907   | No file  | `12daea54096b`  |
| 2900   | No file  | `12daea54096b`  |
| 2891   | No file  | `12daea54096b`  |
| 2882   | No file  | `12daea54096b`  |
| 2872   | No file  | `12daea54096b`  |
| 2863   | No file  | `12daea54096b`  |
| 2855   | No file  | `12daea54096b`  |
| 2849   | No file  | `12daea54096b`  |
| 2844   | No file  | `12daea54096b`  |
| 2834   | No file  | `12daea54096b`  |
| 2825   | No file  | `12daea54096b`  |
| 2819   | No file  | `12daea54096b`  |
| 2811   | No file  | `12daea54096b`  |
| 2803   | No file  | `12daea54096b`  |
| 2794   | No file  | `12daea54096b`  |
| 2783   | No file  | `12daea54096b`  |
| 2774   | No file  | `12daea54096b`  |
| 2765   | No file  | `12daea54096b`  |
| 2756   | No file  | `12daea54096b`  |
| 2750   | No file  | `12daea54096b`  |
| 2743   | No file  | `12daea54096b`  |
| 2736   | No file  | `12daea54096b`  |
| 2726   | No file  | `12daea54096b`  |
| 2717   | No file  | `12daea54096b`  |
| 2709   | No file  | `12daea54096b`  |
| 2703   | No file  | `12daea54096b`  |
| 2695   | No file  | `12daea54096b`  |
| 2684   | No file  | `12daea54096b`  |
| 2672   | No file  | `12daea54096b`  |
| 2665   | No file  | `12daea54096b`  |
| 2657   | No file  | `12daea54096b`  |
| 2649   | No file  | `12daea54096b`  |
| 2644   | No file  | `12daea54096b`  |
| 2637   | No file  | `12daea54096b`  |
| 2629   | No file  | `12daea54096b`  |
| 2619   | No file  | `12daea54096b`  |
| 2612   | No file  | `12daea54096b`  |
| 2606   | No file  | `12daea54096b`  |
| 2602   | No file  | `12daea54096b`  |
| 2601   | No file  | `12daea54096b`  |
| 2592   | No file  | `12daea54096b`  |
| 2583   | No file  | `12daea54096b`  |
| 2575   | No file  | `12daea54096b`  |
| 2567   | No file  | `12daea54096b`  |
| 2560   | No file  | `12daea54096b`  |
| 2553   | No file  | `12daea54096b`  |
| 2545   | No file  | `12daea54096b`  |
| 2538   | Layout 1 | `12daea54096b`  |
| 2529   | Layout 1 | `12daea54096b`  |
| 2519   | Layout 1 | `12daea54096b`  |
| 2513   | Layout 1 | `12daea54096b`  |
| 2510   | Layout 1 | `12daea54096b`  |
| 2507   | Layout 1 | `12daea54096b`  |
| 2503   | Layout 1 | `12daea54096b`  |
| 2498   | Layout 1 | `12daea54096b`  |
| 2492   | Layout 1 | `12daea54096b`  |
| 2487   | Layout 1 | `12daea54096b`  |
| 2480   | Layout 1 | `12daea54096b`  |
| 2474   | Layout 1 | `12daea54096b`  |
| 2468   | Layout 1 | `12daea54096b`  |
| 2460   | Layout 1 | `12daea54096b`  |
| 2453   | Layout 1 | `12daea54096b`  |
| 2444   | Layout 1 | `12daea54096b`  |
| 2438   | Layout 1 | `12daea54096b`  |
| 2434   | Layout 1 | `12daea54096b`  |
| 2429   | Layout 1 | `12daea54096b`  |
| 2421   | Layout 1 | `12daea54096b`  |
| 2414   | Layout 1 | `12daea54096b`  |
| 2407   | Layout 1 | `12daea54096b`  |
| 2401   | Layout 1 | `12daea54096b`  |
| 2397   | Layout 1 | `12daea54096b`  |
| 2393   | Layout 1 | `12daea54096b`  |
| 2384   | Layout 1 | `12daea54096b`  |
| 2378   | Layout 1 | `12daea54096b`  |
| 2372   | Layout 1 | `12daea54096b`  |
| 2358   | Layout 1 | `12daea54096b`  |
| 2352   | Layout 1 | `12daea54096b`  |
| 2347   | Layout 1 | `12daea54096b`  |
| 2343   | Layout 1 | `12daea54096b`  |
| 2335   | Layout 1 | `12daea54096b`  |
| 2327   | Layout 1 | `12daea54096b`  |
| 2324   | Layout 1 | `12daea54096b`  |
| 2319   | Layout 1 | `12daea54096b`  |
| 2313   | Layout 1 | `12daea54096b`  |
| 2308   | Layout 1 | `12daea54096b`  |
| 2302   | Layout 1 | `12daea54096b`  |
| 2295   | Layout 1 | `12daea54096b`  |
| 2290   | Layout 1 | `12daea54096b`  |
| 2284   | Layout 1 | `12daea54096b`  |
| 2276   | Layout 1 | `12daea54096b`  |
| 2269   | Layout 1 | `12daea54096b`  |
| 2259   | Layout 1 | `12daea54096b`  |
| 2250   | Layout 1 | `12daea54096b`  |
| 2243   | Layout 1 | `12daea54096b`  |
| 2235   | Layout 1 | `12daea54096b`  |
| 2229   | Layout 1 | `12daea54096b`  |
| 2224   | Layout 1 | `12daea54096b`  |
| 2218   | Layout 1 | `12daea54096b`  |
| 2215   | Layout 1 | `12daea54096b`  |
| 2207   | Layout 1 | `12daea54096b`  |
| 2203   | Layout 1 | `12daea54096b`  |
| 2196   | Layout 1 | `12daea54096b`  |
| 2192   | Layout 1 | `12daea54096b`  |
| 2189   | Layout 1 | `12daea54096b`  |
| 2183   | Layout 1 | `12daea54096b`  |
| 2179   | Layout 1 | `12daea54096b`  |
| 2171   | Layout 1 | `12daea54096b`  |
| 2163   | Layout 1 | `12daea54096b`  |
| 2156   | Layout 1 | `12daea54096b`  |
| 2151   | Layout 1 | `12daea54096b`  |
| 2147   | Layout 1 | `12daea54096b`  |
| 2142   | Layout 1 | `12daea54096b`  |
| 2138   | Layout 1 | `12daea54096b`  |
| 2134   | Layout 1 | `12daea54096b`  |
| 2130   | Layout 1 | `12daea54096b`  |
| 2122   | Layout 1 | `12daea54096b`  |
| 2107   | Layout 1 | `12daea54096b`  |
| 2098   | Layout 1 | `12daea54096b`  |
| 2089   | Layout 1 | `12daea54096b`  |
| 2081   | Layout 1 | `12daea54096b`  |
| 2073   | Layout 1 | `12daea54096b`  |
| 2067   | Layout 1 | `12daea54096b`  |
| 2063   | Layout 1 | `12daea54096b`  |
| 2059   | Layout 1 | `12daea54096b`  |
| 2052   | Layout 1 | `12daea54096b`  |
| 2044   | Layout 1 | `12daea54096b`  |
| 2039   | Layout 1 | `12daea54096b`  |
| 2032   | Layout 1 | `12daea54096b`  |
| 2025   | Layout 1 | `12daea54096b`  |
| 2011   | Layout 1 | `12daea54096b`  |
| 2005   | Layout 1 | `12daea54096b`  |
| 2000   | Layout 1 | `12daea54096b`  |
| 1996   | Layout 1 | `12daea54096b`  |
| 1991   | Layout 1 | `12daea54096b`  |
| 1985   | Layout 1 | `12daea54096b`  |
| 1980   | Layout 1 | `12daea54096b`  |
| 1969   | Layout 1 | `12daea54096b`  |
| 1964   | Layout 1 | `12daea54096b`  |
| 1958   | Layout 1 | `12daea54096b`  |
| 1950   | Layout 1 | `12daea54096b`  |
| 1945   | Layout 1 | `12daea54096b`  |
| 1937   | Layout 1 | `12daea54096b`  |
| 1933   | Layout 1 | `12daea54096b`  |
| 1927   | Layout 1 | `12daea54096b`  |
| 1921   | Layout 1 | `12daea54096b`  |
| 1914   | Layout 1 | `12daea54096b`  |
| 1908   | Layout 1 | `12daea54096b`  |
| 1897   | Layout 1 | `12daea54096b`  |
| 1892   | Layout 1 | `12daea54096b`  |
| 1886   | Layout 1 | `12daea54096b`  |
| 1881   | Layout 1 | `12daea54096b`  |
| 1871   | Layout 1 | `12daea54096b`  |
| 1866   | Layout 1 | `12daea54096b`  |
| 1862   | Layout 1 | `12daea54096b`  |
| 1854   | Layout 1 | `12daea54096b`  |
| 1846   | Layout 1 | `12daea54096b`  |
| 1838   | Layout 1 | `12daea54096b`  |
| 1832   | Layout 1 | `12daea54096b`  |
| 1826   | Layout 1 | `12daea54096b`  |
| 1822   | Layout 1 | `12daea54096b`  |
| 1818   | Layout 1 | `12daea54096b`  |
| 1804   | Layout 1 | `12daea54096b`  |
| 1794   | Layout 1 | `12daea54096b`  |
| 1790   | Layout 1 | `12daea54096b`  |
| 1784   | Layout 1 | `12daea54096b`  |
| 1774   | Layout 1 | `12daea54096b`  |
| 1771   | Layout 1 | `12daea54096b`  |
| 1762   | Layout 1 | `12daea54096b`  |
| 1759   | Layout 1 | `12daea54096b`  |
| 1754   | Layout 1 | `12daea54096b`  |
| 1749   | Layout 1 | `12daea54096b`  |
| 1743   | Layout 1 | `12daea54096b`  |
| 1737   | Layout 1 | `12daea54096b`  |
| 1731   | Layout 1 | `12daea54096b`  |
| 1725   | Layout 1 | `12daea54096b`  |
| 1717   | Layout 1 | `12daea54096b`  |
| 1710   | Layout 1 | `12daea54096b`  |
| 1704   | Layout 1 | `12daea54096b`  |
| 1698   | Layout 1 | `12daea54096b`  |
| 1690   | Layout 1 | `12daea54096b`  |
| 1685   | Layout 1 | `12daea54096b`  |
| 1680   | Layout 1 | `12daea54096b`  |
| 1674   | Layout 1 | `12daea54096b`  |
| 1668   | Layout 1 | `12daea54096b`  |
| 1659   | Layout 1 | `12daea54096b`  |
| 1649   | Layout 1 | `12daea54096b`  |
| 1642   | Layout 1 | `12daea54096b`  |
| 1636   | Layout 1 | `12daea54096b`  |
| 1628   | Layout 1 | `12daea54096b`  |
| 1622   | Layout 1 | `12daea54096b`  |
| 1614   | Layout 1 | `12daea54096b`  |
| 1608   | Layout 1 | `12daea54096b`  |
| 1602   | Layout 1 | `12daea54096b`  |
| 1598   | Layout 1 | `12daea54096b`  |
| 1594   | Layout 1 | `12daea54096b`  |
| 1590   | Layout 1 | `12daea54096b`  |
| 1587   | Layout 1 | `12daea54096b`  |
| 1584   | Layout 1 | `12daea54096b`  |
| 1579   | Layout 1 | `12daea54096b`  |
| 1572   | Layout 1 | `12daea54096b`  |
| 1565   | Layout 1 | `12daea54096b`  |
| 1559   | Layout 1 | `12daea54096b`  |
| 1554   | Layout 1 | `12daea54096b`  |
| 1547   | Layout 1 | `12daea54096b`  |
| 1537   | Layout 1 | `12daea54096b`  |
| 1529   | Layout 1 | `12daea54096b`  |
| 1524   | Layout 1 | `12daea54096b`  |
| 1519   | Layout 1 | `12daea54096b`  |
| 1509   | Layout 1 | `12daea54096b`  |
| 1506   | Layout 1 | `12daea54096b`  |
| 1504   | No file  | `12daea54096b`  |
| 1500   | No file  | `12daea54096b`  |
| 1493   | No file  | `12daea54096b`  |
| 1489   | No file  | `12daea54096b`  |
| 1485   | No file  | `12daea54096b`  |
| 1481   | No file  | `12daea54096b`  |
| 1474   | No file  | `12daea54096b`  |
| 1466   | No file  | `12daea54096b`  |
| 1462   | No file  | `12daea54096b`  |
| 1459   | No file  | `12daea54096b`  |
| 1453   | No file  | `12daea54096b`  |
| 1450   | No file  | `12daea54096b`  |
| 1445   | No file  | `12daea54096b`  |
| 1439   | No file  | `12daea54096b`  |
| 1433   | No file  | `12daea54096b`  |
| 1430   | No file  | `12daea54096b`  |
| 1426   | No file  | `12daea54096b`  |
| 1421   | No file  | `12daea54096b`  |
| 1417   | No file  | `12daea54096b`  |
| 1416   | No file  | `12daea54096b`  |
| 1409   | No file  | `12daea54096b`  |
| 1405   | No file  | `12daea54096b`  |
| 1401   | No file  | `12daea54096b`  |
| 1396   | No file  | `12daea54096b`  |
| 1391   | No file  | `12daea54096b`  |
| 1390   | No file  | `12daea54096b`  |
| 1386   | No file  | `12daea54096b`  |
| 1381   | No file  | `12daea54096b`  |
| 1379   | No file  | `12daea54096b`  |
| 1372   | No file  | `12daea54096b`  |
| 1366   | No file  | `12daea54096b`  |
| 1364   | No file  | `12daea54096b`  |
| 1363   | No file  | `12daea54096b`  |
| 1360   | No file  | `12daea54096b`  |
| 1358   | No file  | `12daea54096b`  |
| 1355   | No file  | `12daea54096b`  |
| 1351   | No file  | `12daea54096b`  |
| 1348   | No file  | `12daea54096b`  |
| 1346   | No file  | `12daea54096b`  |
| 1341   | No file  | `12daea54096b`  |
| 1340   | No file  | `12daea54096b`  |
| 1338   | No file  | `12daea54096b`  |
| 1335   | No file  | `12daea54096b`  |
| 1333   | No file  | `12daea54096b`  |
| 1329   | No file  | `12daea54096b`  |
| 1327   | No file  | `12daea54096b`  |
| 1324   | No file  | `12daea54096b`  |
| 1321   | No file  | `12daea54096b`  |
| 1319   | No file  | `12daea54096b`  |
| 1318   | No file  | `12daea54096b`  |
| 1316   | No file  | `12daea54096b`  |
| 1313   | No file  | `12daea54096b`  |
| 1311   | No file  | `12daea54096b`  |
| 1309   | No file  | `12daea54096b`  |
| 1304   | No file  | `12daea54096b`  |
| 1292   | No file  | `12daea54096b`  |
| 1286   | No file  | `12daea54096b`  |
| 1280   | No file  | `12daea54096b`  |
| 1276   | No file  | `12daea54096b`  |
| 1267   | No file  | `12daea54096b`  |
| 1261   | No file  | `12daea54096b`  |
| 1256   | No file  | `12daea54096b`  |
| 1250   | No file  | `12daea54096b`  |
| 1246   | No file  | `12daea54096b`  |
| 1239   | No file  | `12daea54096b`  |
| 1230   | No file  | `12daea54096b`  |
| 1226   | No file  | `12daea54096b`  |
| 1220   | No file  | `12daea54096b`  |
| 1217   | No file  | `12daea54096b`  |
| 1211   | No file  | `12daea54096b`  |
| 1210   | No file  | `12daea54096b`  |
| 1208   | No file  | `12daea54096b`  |
| 1203   | No file  | `12daea54096b`  |
| 1197   | No file  | `12daea54096b`  |
| 1194   | No file  | `12daea54096b`  |
| 1192   | No file  | `12daea54096b`  |
| 1187   | No file  | `12daea54096b`  |
| 1183   | No file  | `12daea54096b`  |
| 1177   | No file  | `12daea54096b`  |
| 1173   | No file  | `12daea54096b`  |
| 1167   | No file  | `12daea54096b`  |
| 1164   | No file  | `12daea54096b`  |
| 1156   | No file  | `12daea54096b`  |
| 1149   | No file  | `12daea54096b`  |
| 1144   | No file  | `12daea54096b`  |
| 1137   | No file  | `12daea54096b`  |
| 1132   | No file  | `12daea54096b`  |
| 1127   | No file  | `12daea54096b`  |
| 1122   | No file  | `12daea54096b`  |
| 1118   | No file  | `12daea54096b`  |
| 1114   | No file  | `12daea54096b`  |
| 1109   | No file  | `12daea54096b`  |
| 1102   | No file  | `12daea54096b`  |
| 1096   | No file  | `12daea54096b`  |
| 1088   | No file  | `12daea54096b`  |
| 1081   | No file  | `12daea54096b`  |
| 1076   | No file  | `12daea54096b`  |
| 1069   | No file  | `12daea54096b`  |
| 1064   | No file  | `12daea54096b`  |
| 1058   | No file  | `12daea54096b`  |
| 1051   | No file  | `12daea54096b`  |
| 1044   | No file  | `12daea54096b`  |
| 1036   | No file  | `12daea54096b`  |
| 1026   | No file  | `12daea54096b`  |
| 1016   | No file  | `12daea54096b`  |
| 1009   | No file  | `12daea54096b`  |
| 1005   | No file  | `12daea54096b`  |
| 1000   | No file  | `12daea54096b`  |
| 998    | No file  | `12daea54096b`  |
| 990    | No file  | `12daea54096b`  |
| 979    | No file  | `12daea54096b`  |
| 972    | No file  | `12daea54096b`  |
| 963    | No file  | `12daea54096b`  |
| 955    | No file  | `12daea54096b`  |
| 946    | No file  | `12daea54096b`  |
| 938    | No file  | `12daea54096b`  |
| 927    | No file  | `12daea54096b`  |
| 911    | No file  | `12daea54096b`  |
| 904    | No file  | `12daea54096b`  |
| 899    | No file  | `12daea54096b`  |
| 894    | No file  | `12daea54096b`  |
| 885    | No file  | `12daea54096b`  |
| 879    | No file  | `12daea54096b`  |
| 872    | No file  | `12daea54096b`  |
| 864    | No file  | `12daea54096b`  |
| 855    | No file  | `12daea54096b`  |
| 853    | No file  | `12daea54096b`  |
| 845    | No file  | `12daea54096b`  |
| 837    | No file  | `12daea54096b`  |
| 829    | No file  | `12daea54096b`  |
| 822    | No file  | `12daea54096b`  |
| 814    | No file  | `12daea54096b`  |
| 805    | No file  | `12daea54096b`  |
| 794    | No file  | `12daea54096b`  |
| 787    | No file  | `12daea54096b`  |
| 780    | No file  | `12daea54096b`  |
| 771    | No file  | `12daea54096b`  |
| 760    | No file  | `12daea54096b`  |
| 748    | No file  | `12daea54096b`  |
| 741    | No file  | `12daea54096b`  |
| 736    | No file  | `12daea54096b`  |
| 731    | No file  | `12daea54096b`  |
| 723    | No file  | `12daea54096b`  |
| 711    | No file  | `12daea54096b`  |
| 707    | No file  | `12daea54096b`  |
| 697    | No file  | `12daea54096b`  |
| 689    | No file  | `12daea54096b`  |
| 683    | No file  | `12daea54096b`  |
| 678    | No file  | `12daea54096b`  |
| 670    | No file  | `12daea54096b`  |
| 661    | No file  | `12daea54096b`  |
| 656    | No file  | `12daea54096b`  |
| 652    | No file  | `12daea54096b`  |
| 643    | No file  | `12daea54096b`  |
| 637    | No file  | `12daea54096b`  |
| 630    | No file  | `12daea54096b`  |
| 627    | No file  | `12daea54096b`  |
| 621    | No file  | `12daea54096b`  |
| 617    | No file  | `12daea54096b`  |
| 615    | No file  | `12daea54096b`  |
| 606    | No file  | `12daea54096b`  |
| 599    | No file  | `12daea54096b`  |
| 592    | No file  | `12daea54096b`  |
| 586    | No file  | `12daea54096b`  |
| 577    | No file  | `12daea54096b`  |
| 569    | No file  | `12daea54096b`  |
| 561    | No file  | `12daea54096b`  |
| 554    | No file  | `12daea54096b`  |
| 542    | No file  | `12daea54096b`  |
| 532    | No file  | `12daea54096b`  |
| 531    | No file  | `12daea54096b`  |
| 526    | No file  | `12daea54096b`  |
| 521    | No file  | `12daea54096b`  |
| 517    | No file  | `12daea54096b`  |
| 510    | No file  | `12daea54096b`  |
| 508    | No file  | `12daea54096b`  |
| 504    | No file  | `12daea54096b`  |
| 497    | No file  | `12daea54096b`  |
| 491    | No file  | `12daea54096b`  |
| 485    | No file  | `12daea54096b`  |
| 478    | No file  | `12daea54096b`  |
| 472    | No file  | `12daea54096b`  |
| 466    | No file  | `12daea54096b`  |
| 457    | No file  | `12daea54096b`  |
| 452    | No file  | `12daea54096b`  |
| 449    | No file  | `12daea54096b`  |
| 435    | No file  | `12daea54096b`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type         | Field         | Notes                                                          |
| ------------------- | ------------ | ------------- | -------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic         | ASCII `PABR`                                                   |
| `+0x04`             | u32          | victory_delay | `VictoryDelay`: `3000` up to client 1771, `0` from client 1774 |
| `+0x08`             | u32          | defeat_delay  | `DefeatDelay`: `3000` up to client 1771, `0` from client 1774  |
| `+0x0C`             | String Table | string_table  | See String Table                                               |
| `string_table+0x00` | u32          | table_start   | Offset of the string table, `0x0C`                             |
| `string_table+0x04` | u32          | zero          | Always `0`                                                     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Field Names

The names are the columns of the `SHA_DisplayEnding_Table` sheet of the
version 1784 server datasheets, one row of `3000` and `3000`. The order of
the two equal values was checked in the game code of client 1784. Both are
milliseconds: the time until the victory message, and until the defeat message
after the last team member dies.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/battleroyale_tables.py`.
