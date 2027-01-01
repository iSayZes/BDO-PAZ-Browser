# `shadowareanchampionmatchoption.bss` Format

## Purpose

The Shadow Arena Champion Match settings: the tier limit for entering, the
tier point and spectator Silver bonuses, the points per kill and the
instance field of the match. One record of single values. Clients 1474 to
1771 hold the real settings. From client 1774 every value is `0` and the
instance field is unset, and the file is gone from client 2932. The file name
spells it `shadowarean`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                 | Bytes | Records        | Row bytes |
| ------ | -------------- | ------------------------------------ | ----- | -------------- | --------- |
| 1      | 1474 and later | `shadowareanchampionmatchoption.bss` | 35    | 1 String Table | 4         |

| Layout | File                                 | Known         | Unknown    |
| ------ | ------------------------------------ | ------------- | ---------- |
| 1      | `shadowareanchampionmatchoption.bss` | 35 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `f42385ca306e`  |
| 3561   | No file  | `f42385ca306e`  |
| 3537   | No file  | `f42385ca306e`  |
| 3483   | No file  | `f42385ca306e`  |
| 3482   | No file  | `f42385ca306e`  |
| 3474   | No file  | `f42385ca306e`  |
| 3473   | No file  | `f42385ca306e`  |
| 3464   | No file  | `f42385ca306e`  |
| 3458   | No file  | `f42385ca306e`  |
| 3454   | No file  | `f42385ca306e`  |
| 3444   | No file  | `f42385ca306e`  |
| 3435   | No file  | `f42385ca306e`  |
| 3426   | No file  | `f42385ca306e`  |
| 3418   | No file  | `f42385ca306e`  |
| 3412   | No file  | `f42385ca306e`  |
| 3402   | No file  | `f42385ca306e`  |
| 3396   | No file  | `f42385ca306e`  |
| 3387   | No file  | `f42385ca306e`  |
| 3381   | No file  | `f42385ca306e`  |
| 3373   | No file  | `f42385ca306e`  |
| 3364   | No file  | `f42385ca306e`  |
| 3356   | No file  | `f42385ca306e`  |
| 3349   | No file  | `f42385ca306e`  |
| 3342   | No file  | `f42385ca306e`  |
| 3335   | No file  | `f42385ca306e`  |
| 3326   | No file  | `f42385ca306e`  |
| 3321   | No file  | `f42385ca306e`  |
| 3314   | No file  | `f42385ca306e`  |
| 3303   | No file  | `f42385ca306e`  |
| 3302   | No file  | `f42385ca306e`  |
| 3293   | No file  | `f42385ca306e`  |
| 3283   | No file  | `f42385ca306e`  |
| 3275   | No file  | `f42385ca306e`  |
| 3267   | No file  | `f42385ca306e`  |
| 3258   | No file  | `f42385ca306e`  |
| 3251   | No file  | `f42385ca306e`  |
| 3242   | No file  | `f42385ca306e`  |
| 3235   | No file  | `f42385ca306e`  |
| 3229   | No file  | `f42385ca306e`  |
| 3212   | No file  | `f42385ca306e`  |
| 3203   | No file  | `f42385ca306e`  |
| 3193   | No file  | `f42385ca306e`  |
| 3186   | No file  | `f42385ca306e`  |
| 3177   | No file  | `f42385ca306e`  |
| 3169   | No file  | `f42385ca306e`  |
| 3158   | No file  | `f42385ca306e`  |
| 3151   | No file  | `f42385ca306e`  |
| 3144   | No file  | `f42385ca306e`  |
| 3133   | No file  | `f42385ca306e`  |
| 3125   | No file  | `f42385ca306e`  |
| 3118   | No file  | `f42385ca306e`  |
| 3111   | No file  | `f42385ca306e`  |
| 3103   | No file  | `f42385ca306e`  |
| 3095   | No file  | `f42385ca306e`  |
| 3086   | No file  | `f42385ca306e`  |
| 3072   | No file  | `f42385ca306e`  |
| 3062   | No file  | `f42385ca306e`  |
| 3052   | No file  | `f42385ca306e`  |
| 3045   | No file  | `f42385ca306e`  |
| 3037   | No file  | `f42385ca306e`  |
| 3030   | No file  | `f42385ca306e`  |
| 3021   | No file  | `f42385ca306e`  |
| 3012   | No file  | `f42385ca306e`  |
| 3002   | No file  | `f42385ca306e`  |
| 2995   | No file  | `f42385ca306e`  |
| 2987   | No file  | `f42385ca306e`  |
| 2978   | No file  | `f42385ca306e`  |
| 2970   | No file  | `f42385ca306e`  |
| 2959   | No file  | `f42385ca306e`  |
| 2951   | No file  | `f42385ca306e`  |
| 2942   | No file  | `f42385ca306e`  |
| 2935   | No file  | `f42385ca306e`  |
| 2932   | No file  | `f42385ca306e`  |
| 2923   | Layout 1 | `f42385ca306e`  |
| 2919   | Layout 1 | `f42385ca306e`  |
| 2907   | Layout 1 | `f42385ca306e`  |
| 2900   | Layout 1 | `f42385ca306e`  |
| 2891   | Layout 1 | `f42385ca306e`  |
| 2882   | Layout 1 | `f42385ca306e`  |
| 2872   | Layout 1 | `f42385ca306e`  |
| 2863   | Layout 1 | `f42385ca306e`  |
| 2855   | Layout 1 | `f42385ca306e`  |
| 2849   | Layout 1 | `f42385ca306e`  |
| 2844   | Layout 1 | `f42385ca306e`  |
| 2834   | Layout 1 | `f42385ca306e`  |
| 2825   | Layout 1 | `f42385ca306e`  |
| 2819   | Layout 1 | `f42385ca306e`  |
| 2811   | Layout 1 | `f42385ca306e`  |
| 2803   | Layout 1 | `f42385ca306e`  |
| 2794   | Layout 1 | `f42385ca306e`  |
| 2783   | Layout 1 | `f42385ca306e`  |
| 2774   | Layout 1 | `f42385ca306e`  |
| 2765   | Layout 1 | `f42385ca306e`  |
| 2756   | Layout 1 | `f42385ca306e`  |
| 2750   | Layout 1 | `f42385ca306e`  |
| 2743   | Layout 1 | `f42385ca306e`  |
| 2736   | Layout 1 | `f42385ca306e`  |
| 2726   | Layout 1 | `f42385ca306e`  |
| 2717   | Layout 1 | `f42385ca306e`  |
| 2709   | Layout 1 | `f42385ca306e`  |
| 2703   | Layout 1 | `f42385ca306e`  |
| 2695   | Layout 1 | `f42385ca306e`  |
| 2684   | Layout 1 | `f42385ca306e`  |
| 2672   | Layout 1 | `f42385ca306e`  |
| 2665   | Layout 1 | `f42385ca306e`  |
| 2657   | Layout 1 | `f42385ca306e`  |
| 2649   | Layout 1 | `f42385ca306e`  |
| 2644   | Layout 1 | `f42385ca306e`  |
| 2637   | Layout 1 | `f42385ca306e`  |
| 2629   | Layout 1 | `f42385ca306e`  |
| 2619   | Layout 1 | `f42385ca306e`  |
| 2612   | Layout 1 | `f42385ca306e`  |
| 2606   | Layout 1 | `f42385ca306e`  |
| 2602   | Layout 1 | `f42385ca306e`  |
| 2601   | Layout 1 | `f42385ca306e`  |
| 2592   | Layout 1 | `f42385ca306e`  |
| 2583   | Layout 1 | `f42385ca306e`  |
| 2575   | Layout 1 | `f42385ca306e`  |
| 2567   | Layout 1 | `f42385ca306e`  |
| 2560   | Layout 1 | `f42385ca306e`  |
| 2553   | Layout 1 | `f42385ca306e`  |
| 2545   | Layout 1 | `f42385ca306e`  |
| 2538   | Layout 1 | `f42385ca306e`  |
| 2529   | Layout 1 | `f42385ca306e`  |
| 2519   | Layout 1 | `f42385ca306e`  |
| 2513   | Layout 1 | `f42385ca306e`  |
| 2510   | Layout 1 | `f42385ca306e`  |
| 2507   | Layout 1 | `f42385ca306e`  |
| 2503   | Layout 1 | `f42385ca306e`  |
| 2498   | Layout 1 | `f42385ca306e`  |
| 2492   | Layout 1 | `f42385ca306e`  |
| 2487   | Layout 1 | `f42385ca306e`  |
| 2480   | Layout 1 | `f42385ca306e`  |
| 2474   | Layout 1 | `f42385ca306e`  |
| 2468   | Layout 1 | `f42385ca306e`  |
| 2460   | Layout 1 | `f42385ca306e`  |
| 2453   | Layout 1 | `f42385ca306e`  |
| 2444   | Layout 1 | `f42385ca306e`  |
| 2438   | Layout 1 | `f42385ca306e`  |
| 2434   | Layout 1 | `f42385ca306e`  |
| 2429   | Layout 1 | `f42385ca306e`  |
| 2421   | Layout 1 | `f42385ca306e`  |
| 2414   | Layout 1 | `f42385ca306e`  |
| 2407   | Layout 1 | `f42385ca306e`  |
| 2401   | Layout 1 | `f42385ca306e`  |
| 2397   | Layout 1 | `f42385ca306e`  |
| 2393   | Layout 1 | `f42385ca306e`  |
| 2384   | Layout 1 | `f42385ca306e`  |
| 2378   | Layout 1 | `f42385ca306e`  |
| 2372   | Layout 1 | `f42385ca306e`  |
| 2358   | Layout 1 | `f42385ca306e`  |
| 2352   | Layout 1 | `f42385ca306e`  |
| 2347   | Layout 1 | `f42385ca306e`  |
| 2343   | Layout 1 | `f42385ca306e`  |
| 2335   | Layout 1 | `f42385ca306e`  |
| 2327   | Layout 1 | `f42385ca306e`  |
| 2324   | Layout 1 | `f42385ca306e`  |
| 2319   | Layout 1 | `f42385ca306e`  |
| 2313   | Layout 1 | `f42385ca306e`  |
| 2308   | Layout 1 | `f42385ca306e`  |
| 2302   | Layout 1 | `f42385ca306e`  |
| 2295   | Layout 1 | `f42385ca306e`  |
| 2290   | Layout 1 | `f42385ca306e`  |
| 2284   | Layout 1 | `f42385ca306e`  |
| 2276   | Layout 1 | `f42385ca306e`  |
| 2269   | Layout 1 | `f42385ca306e`  |
| 2259   | Layout 1 | `f42385ca306e`  |
| 2250   | Layout 1 | `f42385ca306e`  |
| 2243   | Layout 1 | `f42385ca306e`  |
| 2235   | Layout 1 | `f42385ca306e`  |
| 2229   | Layout 1 | `f42385ca306e`  |
| 2224   | Layout 1 | `f42385ca306e`  |
| 2218   | Layout 1 | `f42385ca306e`  |
| 2215   | Layout 1 | `f42385ca306e`  |
| 2207   | Layout 1 | `f42385ca306e`  |
| 2203   | Layout 1 | `f42385ca306e`  |
| 2196   | Layout 1 | `f42385ca306e`  |
| 2192   | Layout 1 | `f42385ca306e`  |
| 2189   | Layout 1 | `f42385ca306e`  |
| 2183   | Layout 1 | `f42385ca306e`  |
| 2179   | Layout 1 | `f42385ca306e`  |
| 2171   | Layout 1 | `f42385ca306e`  |
| 2163   | Layout 1 | `f42385ca306e`  |
| 2156   | Layout 1 | `f42385ca306e`  |
| 2151   | Layout 1 | `f42385ca306e`  |
| 2147   | Layout 1 | `f42385ca306e`  |
| 2142   | Layout 1 | `f42385ca306e`  |
| 2138   | Layout 1 | `f42385ca306e`  |
| 2134   | Layout 1 | `f42385ca306e`  |
| 2130   | Layout 1 | `f42385ca306e`  |
| 2122   | Layout 1 | `f42385ca306e`  |
| 2107   | Layout 1 | `f42385ca306e`  |
| 2098   | Layout 1 | `f42385ca306e`  |
| 2089   | Layout 1 | `f42385ca306e`  |
| 2081   | Layout 1 | `f42385ca306e`  |
| 2073   | Layout 1 | `f42385ca306e`  |
| 2067   | Layout 1 | `f42385ca306e`  |
| 2063   | Layout 1 | `f42385ca306e`  |
| 2059   | Layout 1 | `f42385ca306e`  |
| 2052   | Layout 1 | `f42385ca306e`  |
| 2044   | Layout 1 | `f42385ca306e`  |
| 2039   | Layout 1 | `f42385ca306e`  |
| 2032   | Layout 1 | `f42385ca306e`  |
| 2025   | Layout 1 | `f42385ca306e`  |
| 2011   | Layout 1 | `f42385ca306e`  |
| 2005   | Layout 1 | `f42385ca306e`  |
| 2000   | Layout 1 | `f42385ca306e`  |
| 1996   | Layout 1 | `f42385ca306e`  |
| 1991   | Layout 1 | `f42385ca306e`  |
| 1985   | Layout 1 | `f42385ca306e`  |
| 1980   | Layout 1 | `f42385ca306e`  |
| 1969   | Layout 1 | `f42385ca306e`  |
| 1964   | Layout 1 | `f42385ca306e`  |
| 1958   | Layout 1 | `f42385ca306e`  |
| 1950   | Layout 1 | `f42385ca306e`  |
| 1945   | Layout 1 | `f42385ca306e`  |
| 1937   | Layout 1 | `f42385ca306e`  |
| 1933   | Layout 1 | `f42385ca306e`  |
| 1927   | Layout 1 | `f42385ca306e`  |
| 1921   | Layout 1 | `f42385ca306e`  |
| 1914   | Layout 1 | `f42385ca306e`  |
| 1908   | Layout 1 | `f42385ca306e`  |
| 1897   | Layout 1 | `f42385ca306e`  |
| 1892   | Layout 1 | `f42385ca306e`  |
| 1886   | Layout 1 | `f42385ca306e`  |
| 1881   | Layout 1 | `f42385ca306e`  |
| 1871   | Layout 1 | `f42385ca306e`  |
| 1866   | Layout 1 | `f42385ca306e`  |
| 1862   | Layout 1 | `f42385ca306e`  |
| 1854   | Layout 1 | `f42385ca306e`  |
| 1846   | Layout 1 | `f42385ca306e`  |
| 1838   | Layout 1 | `f42385ca306e`  |
| 1832   | Layout 1 | `f42385ca306e`  |
| 1826   | Layout 1 | `f42385ca306e`  |
| 1822   | Layout 1 | `f42385ca306e`  |
| 1818   | Layout 1 | `f42385ca306e`  |
| 1804   | Layout 1 | `f42385ca306e`  |
| 1794   | Layout 1 | `f42385ca306e`  |
| 1790   | Layout 1 | `f42385ca306e`  |
| 1784   | Layout 1 | `f42385ca306e`  |
| 1774   | Layout 1 | `f42385ca306e`  |
| 1771   | Layout 1 | `f42385ca306e`  |
| 1762   | Layout 1 | `f42385ca306e`  |
| 1759   | Layout 1 | `f42385ca306e`  |
| 1754   | Layout 1 | `f42385ca306e`  |
| 1749   | Layout 1 | `f42385ca306e`  |
| 1743   | Layout 1 | `f42385ca306e`  |
| 1737   | Layout 1 | `f42385ca306e`  |
| 1731   | Layout 1 | `f42385ca306e`  |
| 1725   | Layout 1 | `f42385ca306e`  |
| 1717   | Layout 1 | `f42385ca306e`  |
| 1710   | Layout 1 | `f42385ca306e`  |
| 1704   | Layout 1 | `f42385ca306e`  |
| 1698   | Layout 1 | `f42385ca306e`  |
| 1690   | Layout 1 | `f42385ca306e`  |
| 1685   | Layout 1 | `f42385ca306e`  |
| 1680   | Layout 1 | `f42385ca306e`  |
| 1674   | Layout 1 | `f42385ca306e`  |
| 1668   | Layout 1 | `f42385ca306e`  |
| 1659   | Layout 1 | `f42385ca306e`  |
| 1649   | Layout 1 | `f42385ca306e`  |
| 1642   | Layout 1 | `f42385ca306e`  |
| 1636   | Layout 1 | `f42385ca306e`  |
| 1628   | Layout 1 | `f42385ca306e`  |
| 1622   | Layout 1 | `f42385ca306e`  |
| 1614   | Layout 1 | `f42385ca306e`  |
| 1608   | Layout 1 | `f42385ca306e`  |
| 1602   | Layout 1 | `f42385ca306e`  |
| 1598   | Layout 1 | `f42385ca306e`  |
| 1594   | Layout 1 | `f42385ca306e`  |
| 1590   | Layout 1 | `f42385ca306e`  |
| 1587   | Layout 1 | `f42385ca306e`  |
| 1584   | Layout 1 | `f42385ca306e`  |
| 1579   | Layout 1 | `f42385ca306e`  |
| 1572   | Layout 1 | `f42385ca306e`  |
| 1565   | Layout 1 | `f42385ca306e`  |
| 1559   | Layout 1 | `f42385ca306e`  |
| 1554   | Layout 1 | `f42385ca306e`  |
| 1547   | Layout 1 | `f42385ca306e`  |
| 1537   | Layout 1 | `f42385ca306e`  |
| 1529   | Layout 1 | `f42385ca306e`  |
| 1524   | Layout 1 | `f42385ca306e`  |
| 1519   | Layout 1 | `f42385ca306e`  |
| 1509   | Layout 1 | `f42385ca306e`  |
| 1506   | Layout 1 | `f42385ca306e`  |
| 1504   | Layout 1 | `f42385ca306e`  |
| 1500   | Layout 1 | `f42385ca306e`  |
| 1493   | Layout 1 | `f42385ca306e`  |
| 1489   | Layout 1 | `f42385ca306e`  |
| 1485   | Layout 1 | `f42385ca306e`  |
| 1481   | Layout 1 | `f42385ca306e`  |
| 1474   | Layout 1 | `f42385ca306e`  |
| 1466   | No file  | `f42385ca306e`  |
| 1462   | No file  | `f42385ca306e`  |
| 1459   | No file  | `f42385ca306e`  |
| 1453   | No file  | `f42385ca306e`  |
| 1450   | No file  | `f42385ca306e`  |
| 1445   | No file  | `f42385ca306e`  |
| 1439   | No file  | `f42385ca306e`  |
| 1433   | No file  | `f42385ca306e`  |
| 1430   | No file  | `f42385ca306e`  |
| 1426   | No file  | `f42385ca306e`  |
| 1421   | No file  | `f42385ca306e`  |
| 1417   | No file  | `f42385ca306e`  |
| 1416   | No file  | `f42385ca306e`  |
| 1409   | No file  | `f42385ca306e`  |
| 1405   | No file  | `f42385ca306e`  |
| 1401   | No file  | `f42385ca306e`  |
| 1396   | No file  | `f42385ca306e`  |
| 1391   | No file  | `f42385ca306e`  |
| 1390   | No file  | `f42385ca306e`  |
| 1386   | No file  | `f42385ca306e`  |
| 1381   | No file  | `f42385ca306e`  |
| 1379   | No file  | `f42385ca306e`  |
| 1372   | No file  | `f42385ca306e`  |
| 1366   | No file  | `f42385ca306e`  |
| 1364   | No file  | `f42385ca306e`  |
| 1363   | No file  | `f42385ca306e`  |
| 1360   | No file  | `f42385ca306e`  |
| 1358   | No file  | `f42385ca306e`  |
| 1355   | No file  | `f42385ca306e`  |
| 1351   | No file  | `f42385ca306e`  |
| 1348   | No file  | `f42385ca306e`  |
| 1346   | No file  | `f42385ca306e`  |
| 1341   | No file  | `f42385ca306e`  |
| 1340   | No file  | `f42385ca306e`  |
| 1338   | No file  | `f42385ca306e`  |
| 1335   | No file  | `f42385ca306e`  |
| 1333   | No file  | `f42385ca306e`  |
| 1329   | No file  | `f42385ca306e`  |
| 1327   | No file  | `f42385ca306e`  |
| 1324   | No file  | `f42385ca306e`  |
| 1321   | No file  | `f42385ca306e`  |
| 1319   | No file  | `f42385ca306e`  |
| 1318   | No file  | `f42385ca306e`  |
| 1316   | No file  | `f42385ca306e`  |
| 1313   | No file  | `f42385ca306e`  |
| 1311   | No file  | `f42385ca306e`  |
| 1309   | No file  | `f42385ca306e`  |
| 1304   | No file  | `f42385ca306e`  |
| 1292   | No file  | `f42385ca306e`  |
| 1286   | No file  | `f42385ca306e`  |
| 1280   | No file  | `f42385ca306e`  |
| 1276   | No file  | `f42385ca306e`  |
| 1267   | No file  | `f42385ca306e`  |
| 1261   | No file  | `f42385ca306e`  |
| 1256   | No file  | `f42385ca306e`  |
| 1250   | No file  | `f42385ca306e`  |
| 1246   | No file  | `f42385ca306e`  |
| 1239   | No file  | `f42385ca306e`  |
| 1230   | No file  | `f42385ca306e`  |
| 1226   | No file  | `f42385ca306e`  |
| 1220   | No file  | `f42385ca306e`  |
| 1217   | No file  | `f42385ca306e`  |
| 1211   | No file  | `f42385ca306e`  |
| 1210   | No file  | `f42385ca306e`  |
| 1208   | No file  | `f42385ca306e`  |
| 1203   | No file  | `f42385ca306e`  |
| 1197   | No file  | `f42385ca306e`  |
| 1194   | No file  | `f42385ca306e`  |
| 1192   | No file  | `f42385ca306e`  |
| 1187   | No file  | `f42385ca306e`  |
| 1183   | No file  | `f42385ca306e`  |
| 1177   | No file  | `f42385ca306e`  |
| 1173   | No file  | `f42385ca306e`  |
| 1167   | No file  | `f42385ca306e`  |
| 1164   | No file  | `f42385ca306e`  |
| 1156   | No file  | `f42385ca306e`  |
| 1149   | No file  | `f42385ca306e`  |
| 1144   | No file  | `f42385ca306e`  |
| 1137   | No file  | `f42385ca306e`  |
| 1132   | No file  | `f42385ca306e`  |
| 1127   | No file  | `f42385ca306e`  |
| 1122   | No file  | `f42385ca306e`  |
| 1118   | No file  | `f42385ca306e`  |
| 1114   | No file  | `f42385ca306e`  |
| 1109   | No file  | `f42385ca306e`  |
| 1102   | No file  | `f42385ca306e`  |
| 1096   | No file  | `f42385ca306e`  |
| 1088   | No file  | `f42385ca306e`  |
| 1081   | No file  | `f42385ca306e`  |
| 1076   | No file  | `f42385ca306e`  |
| 1069   | No file  | `f42385ca306e`  |
| 1064   | No file  | `f42385ca306e`  |
| 1058   | No file  | `f42385ca306e`  |
| 1051   | No file  | `f42385ca306e`  |
| 1044   | No file  | `f42385ca306e`  |
| 1036   | No file  | `f42385ca306e`  |
| 1026   | No file  | `f42385ca306e`  |
| 1016   | No file  | `f42385ca306e`  |
| 1009   | No file  | `f42385ca306e`  |
| 1005   | No file  | `f42385ca306e`  |
| 1000   | No file  | `f42385ca306e`  |
| 998    | No file  | `f42385ca306e`  |
| 990    | No file  | `f42385ca306e`  |
| 979    | No file  | `f42385ca306e`  |
| 972    | No file  | `f42385ca306e`  |
| 963    | No file  | `f42385ca306e`  |
| 955    | No file  | `f42385ca306e`  |
| 946    | No file  | `f42385ca306e`  |
| 938    | No file  | `f42385ca306e`  |
| 927    | No file  | `f42385ca306e`  |
| 911    | No file  | `f42385ca306e`  |
| 904    | No file  | `f42385ca306e`  |
| 899    | No file  | `f42385ca306e`  |
| 894    | No file  | `f42385ca306e`  |
| 885    | No file  | `f42385ca306e`  |
| 879    | No file  | `f42385ca306e`  |
| 872    | No file  | `f42385ca306e`  |
| 864    | No file  | `f42385ca306e`  |
| 855    | No file  | `f42385ca306e`  |
| 853    | No file  | `f42385ca306e`  |
| 845    | No file  | `f42385ca306e`  |
| 837    | No file  | `f42385ca306e`  |
| 829    | No file  | `f42385ca306e`  |
| 822    | No file  | `f42385ca306e`  |
| 814    | No file  | `f42385ca306e`  |
| 805    | No file  | `f42385ca306e`  |
| 794    | No file  | `f42385ca306e`  |
| 787    | No file  | `f42385ca306e`  |
| 780    | No file  | `f42385ca306e`  |
| 771    | No file  | `f42385ca306e`  |
| 760    | No file  | `f42385ca306e`  |
| 748    | No file  | `f42385ca306e`  |
| 741    | No file  | `f42385ca306e`  |
| 736    | No file  | `f42385ca306e`  |
| 731    | No file  | `f42385ca306e`  |
| 723    | No file  | `f42385ca306e`  |
| 711    | No file  | `f42385ca306e`  |
| 707    | No file  | `f42385ca306e`  |
| 697    | No file  | `f42385ca306e`  |
| 689    | No file  | `f42385ca306e`  |
| 683    | No file  | `f42385ca306e`  |
| 678    | No file  | `f42385ca306e`  |
| 670    | No file  | `f42385ca306e`  |
| 661    | No file  | `f42385ca306e`  |
| 656    | No file  | `f42385ca306e`  |
| 652    | No file  | `f42385ca306e`  |
| 643    | No file  | `f42385ca306e`  |
| 637    | No file  | `f42385ca306e`  |
| 630    | No file  | `f42385ca306e`  |
| 627    | No file  | `f42385ca306e`  |
| 621    | No file  | `f42385ca306e`  |
| 617    | No file  | `f42385ca306e`  |
| 615    | No file  | `f42385ca306e`  |
| 606    | No file  | `f42385ca306e`  |
| 599    | No file  | `f42385ca306e`  |
| 592    | No file  | `f42385ca306e`  |
| 586    | No file  | `f42385ca306e`  |
| 577    | No file  | `f42385ca306e`  |
| 569    | No file  | `f42385ca306e`  |
| 561    | No file  | `f42385ca306e`  |
| 554    | No file  | `f42385ca306e`  |
| 542    | No file  | `f42385ca306e`  |
| 532    | No file  | `f42385ca306e`  |
| 531    | No file  | `f42385ca306e`  |
| 526    | No file  | `f42385ca306e`  |
| 521    | No file  | `f42385ca306e`  |
| 517    | No file  | `f42385ca306e`  |
| 510    | No file  | `f42385ca306e`  |
| 508    | No file  | `f42385ca306e`  |
| 504    | No file  | `f42385ca306e`  |
| 497    | No file  | `f42385ca306e`  |
| 491    | No file  | `f42385ca306e`  |
| 485    | No file  | `f42385ca306e`  |
| 478    | No file  | `f42385ca306e`  |
| 472    | No file  | `f42385ca306e`  |
| 466    | No file  | `f42385ca306e`  |
| 457    | No file  | `f42385ca306e`  |
| 452    | No file  | `f42385ca306e`  |
| 449    | No file  | `f42385ca306e`  |
| 435    | No file  | `f42385ca306e`  |

<!-- versions:end -->

## Companion Files

None. The handler names `instance_field_map_key` from
[`instancefield.dbss`](../dbss/instancefield_dbss.md) through its lookup index.

All multi-byte values are little-endian.

## Layout 1

The values in the notes are those of client 1771. Client 1784 holds `0xFFFF`
in `instance_field_map_key` and `0` in every other field.

### File Layout

| Offset              | Type         | Field                      | Notes                                                                      |
| ------------------- | ------------ | -------------------------- | -------------------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic                      | ASCII `PABR`                                                               |
| `+0x04`             | u8           | tier_enter_limit           | `TierEnterLimit`: `22`. Players at this tier or below cannot enter         |
| `+0x05`             | u32          | tier_point_bonus_rate      | `TierPointBonusRate`: `1000000`. `10,000` = 1%                             |
| `+0x09`             | u32          | spectate_silver_bonus_rate | `SpectateSilverBonusRate`: `9000000`. `10,000` = 1%                        |
| `+0x0D`             | u32          | champion_match_kill_point  | `ChampionMatChKillPoint`: `10`. Champion points per kill                   |
| `+0x11`             | u32          | notify_ready_user_count    | `NotifyReadyUserCount`: `7`                                                |
| `+0x15`             | u16          | instance_field_map_key     | `InstanceFieldMapKey`: `1`. An `instancefield.dbss` key, `0xFFFF` for none |
| `+0x17`             | String Table | string_table               | See String Table                                                           |
| `string_table+0x00` | u32          | table_start                | Offset of the string table, where the values end                           |
| `string_table+0x04` | u32          | zero                       | Always `0`                                                                 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Field Names

The names are the columns of the `SHA_ChampionMatchOption_Table` sheet of the
version 1784 server datasheets, `ChampionMatChKillPoint` in the sheet's
spelling. Checked in the game code of client 1784: the sheet loader stores
each column where the file writer reads the field. The six values of client
1771 equal the sheet's row. The sheet lists `InstanceFieldMapKey` before
`NotifyReadyUserCount`, the file after it.

The comments of the sheet give the meaning of four columns. The two rates are
added to what the match pays: 24 tier points at `1500000` give 60, and 50
Silver at `9000000` gives 500.

## Notes

- Key `1` is `Shadow_Ser_Main` in `instancefield.dbss` on client 1771.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/shadowarena_tables.py`.
