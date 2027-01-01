# `interiorrelationpoint.dbss` Format

## Purpose

Placement points of the house furniture: one row per furniture
character with the chair that matches it and a point value for each piece
of furniture it can stand on (dresser, bedside cabinet, table, shelf and
more) and for each free side (front, back, left, right). The matching
character pairs a table with its chair: Melissande Table (`6252`) and
Melissande Dining Table (`6251`) both match Melissande Chair (`6751`).
On client 3482 the file holds 1,140 rows, 966 on client 1784. Companion
`interiorrelationpointoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes  | Records          | Row bytes |
| ------ | -------------- | ---------------------------------- | ------ | ---------------- | --------- |
| 2      | 3561 and later | `interiorrelationpoint.dbss`       | 82,100 | 1,140 Row        | 72        |
| 2      | 3561 and later | `interiorrelationpointoffset.dbss` | 13,700 | 1,140 Offset Row | 12        |
| 1      | 1346 to 3537   | `interiorrelationpoint.dbss`       | 75,260 | 1,140 Row        | 66        |
| 1      | 1346 to 3537   | `interiorrelationpointoffset.dbss` | 11,420 | 1,140 Offset Row | 10        |

| Layout | File                               | Known             | Unknown    |
| ------ | ---------------------------------- | ----------------- | ---------- |
| 2      | `interiorrelationpoint.dbss`       | 82,100 B (100.0%) | 0 B (0.0%) |
| 2      | `interiorrelationpointoffset.dbss` | 13,700 B (100.0%) | 0 B (0.0%) |
| 1      | `interiorrelationpoint.dbss`       | 75,260 B (100.0%) | 0 B (0.0%) |
| 1      | `interiorrelationpointoffset.dbss` | 11,420 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `507e87848731`  |
| 3561   | Layout 2             | `507e87848731`  |
| 3537   | Layout 1             | `507e87848731`  |
| 3483   | Layout 1             | `507e87848731`  |
| 3482   | Layout 1             | `507e87848731`  |
| 3474   | Layout 1             | `507e87848731`  |
| 3473   | Layout 1             | `507e87848731`  |
| 3464   | Layout 1             | `507e87848731`  |
| 3458   | Layout 1             | `507e87848731`  |
| 3454   | Layout 1             | `507e87848731`  |
| 3444   | Layout 1             | `507e87848731`  |
| 3435   | Layout 1             | `507e87848731`  |
| 3426   | Layout 1             | `507e87848731`  |
| 3418   | Layout 1             | `507e87848731`  |
| 3412   | Layout 1             | `507e87848731`  |
| 3402   | Layout 1             | `507e87848731`  |
| 3396   | Layout 1             | `507e87848731`  |
| 3387   | Layout 1             | `507e87848731`  |
| 3381   | Layout 1             | `507e87848731`  |
| 3373   | Layout 1             | `507e87848731`  |
| 3364   | Layout 1             | `507e87848731`  |
| 3356   | Layout 1             | `507e87848731`  |
| 3349   | Layout 1             | `507e87848731`  |
| 3342   | Layout 1             | `507e87848731`  |
| 3335   | Layout 1             | `507e87848731`  |
| 3326   | Layout 1             | `507e87848731`  |
| 3321   | Layout 1             | `507e87848731`  |
| 3314   | Layout 1             | `507e87848731`  |
| 3303   | Layout 1             | `507e87848731`  |
| 3302   | Layout 1             | `507e87848731`  |
| 3293   | Layout 1             | `507e87848731`  |
| 3283   | Layout 1             | `507e87848731`  |
| 3275   | Layout 1             | `507e87848731`  |
| 3267   | Layout 1             | `507e87848731`  |
| 3258   | Layout 1             | `507e87848731`  |
| 3251   | Layout 1             | `507e87848731`  |
| 3242   | Layout 1             | `507e87848731`  |
| 3235   | Layout 1             | `507e87848731`  |
| 3229   | Layout 1             | `507e87848731`  |
| 3212   | Layout 1             | `507e87848731`  |
| 3203   | Layout 1             | `507e87848731`  |
| 3193   | Layout 1             | `507e87848731`  |
| 3186   | Layout 1             | `507e87848731`  |
| 3177   | Layout 1             | `507e87848731`  |
| 3169   | Layout 1             | `507e87848731`  |
| 3158   | Layout 1             | `507e87848731`  |
| 3151   | Layout 1             | `507e87848731`  |
| 3144   | Layout 1             | `507e87848731`  |
| 3133   | Layout 1             | `507e87848731`  |
| 3125   | Layout 1             | `507e87848731`  |
| 3118   | Layout 1             | `507e87848731`  |
| 3111   | Layout 1             | `507e87848731`  |
| 3103   | Layout 1             | `507e87848731`  |
| 3095   | Layout 1             | `507e87848731`  |
| 3086   | Layout 1             | `507e87848731`  |
| 3072   | Layout 1             | `507e87848731`  |
| 3062   | Layout 1             | `507e87848731`  |
| 3052   | Layout 1             | `507e87848731`  |
| 3045   | Layout 1             | `507e87848731`  |
| 3037   | Layout 1             | `507e87848731`  |
| 3030   | Layout 1             | `507e87848731`  |
| 3021   | Layout 1             | `507e87848731`  |
| 3012   | Layout 1             | `507e87848731`  |
| 3002   | Layout 1             | `507e87848731`  |
| 2995   | Layout 1             | `507e87848731`  |
| 2987   | Layout 1             | `507e87848731`  |
| 2978   | Layout 1             | `507e87848731`  |
| 2970   | Layout 1             | `507e87848731`  |
| 2959   | Layout 1             | `507e87848731`  |
| 2951   | Layout 1             | `507e87848731`  |
| 2942   | Layout 1             | `507e87848731`  |
| 2935   | Layout 1             | `507e87848731`  |
| 2932   | Layout 1             | `507e87848731`  |
| 2923   | Layout 1             | `507e87848731`  |
| 2919   | Layout 1             | `507e87848731`  |
| 2907   | Layout 1             | `507e87848731`  |
| 2900   | Layout 1             | `507e87848731`  |
| 2891   | Layout 1             | `507e87848731`  |
| 2882   | Layout 1             | `507e87848731`  |
| 2872   | Layout 1             | `507e87848731`  |
| 2863   | Layout 1             | `507e87848731`  |
| 2855   | Layout 1             | `507e87848731`  |
| 2849   | Layout 1             | `507e87848731`  |
| 2844   | Layout 1             | `507e87848731`  |
| 2834   | Layout 1             | `507e87848731`  |
| 2825   | Layout 1             | `507e87848731`  |
| 2819   | Layout 1             | `507e87848731`  |
| 2811   | Layout 1             | `507e87848731`  |
| 2803   | Layout 1             | `507e87848731`  |
| 2794   | Layout 1             | `507e87848731`  |
| 2783   | Layout 1             | `507e87848731`  |
| 2774   | Layout 1             | `507e87848731`  |
| 2765   | Layout 1             | `507e87848731`  |
| 2756   | Layout 1             | `507e87848731`  |
| 2750   | Layout 1             | `507e87848731`  |
| 2743   | Layout 1             | `507e87848731`  |
| 2736   | Layout 1             | `507e87848731`  |
| 2726   | Layout 1             | `507e87848731`  |
| 2717   | Layout 1             | `507e87848731`  |
| 2709   | Layout 1             | `507e87848731`  |
| 2703   | Layout 1             | `507e87848731`  |
| 2695   | Layout 1             | `507e87848731`  |
| 2684   | Layout 1             | `507e87848731`  |
| 2672   | Layout 1             | `507e87848731`  |
| 2665   | Layout 1             | `507e87848731`  |
| 2657   | Layout 1             | `507e87848731`  |
| 2649   | Layout 1             | `507e87848731`  |
| 2644   | Layout 1             | `507e87848731`  |
| 2637   | Layout 1             | `507e87848731`  |
| 2629   | Layout 1             | `507e87848731`  |
| 2619   | Layout 1             | `507e87848731`  |
| 2612   | Layout 1             | `507e87848731`  |
| 2606   | Layout 1             | `507e87848731`  |
| 2602   | Layout 1             | `507e87848731`  |
| 2601   | Layout 1             | `507e87848731`  |
| 2592   | Layout 1             | `507e87848731`  |
| 2583   | Layout 1             | `507e87848731`  |
| 2575   | Layout 1             | `507e87848731`  |
| 2567   | Layout 1             | `507e87848731`  |
| 2560   | Layout 1             | `507e87848731`  |
| 2553   | Layout 1             | `507e87848731`  |
| 2545   | Layout 1             | `507e87848731`  |
| 2538   | Layout 1             | `507e87848731`  |
| 2529   | Layout 1             | `507e87848731`  |
| 2519   | Layout 1             | `507e87848731`  |
| 2513   | Layout 1             | `507e87848731`  |
| 2510   | Layout 1             | `507e87848731`  |
| 2507   | Layout 1             | `507e87848731`  |
| 2503   | Layout 1             | `507e87848731`  |
| 2498   | Layout 1             | `507e87848731`  |
| 2492   | Layout 1             | `507e87848731`  |
| 2487   | Layout 1             | `507e87848731`  |
| 2480   | Layout 1             | `507e87848731`  |
| 2474   | Layout 1             | `507e87848731`  |
| 2468   | Layout 1             | `507e87848731`  |
| 2460   | Layout 1             | `507e87848731`  |
| 2453   | Layout 1             | `507e87848731`  |
| 2444   | Layout 1             | `507e87848731`  |
| 2438   | Layout 1             | `507e87848731`  |
| 2434   | Layout 1             | `507e87848731`  |
| 2429   | Layout 1             | `507e87848731`  |
| 2421   | Layout 1             | `507e87848731`  |
| 2414   | Layout 1             | `507e87848731`  |
| 2407   | Layout 1             | `507e87848731`  |
| 2401   | Layout 1             | `507e87848731`  |
| 2397   | Layout 1             | `507e87848731`  |
| 2393   | Layout 1             | `507e87848731`  |
| 2384   | Layout 1             | `507e87848731`  |
| 2378   | Layout 1             | `507e87848731`  |
| 2372   | Layout 1             | `507e87848731`  |
| 2358   | Layout 1             | `507e87848731`  |
| 2352   | Layout 1             | `507e87848731`  |
| 2347   | Layout 1             | `507e87848731`  |
| 2343   | Layout 1             | `507e87848731`  |
| 2335   | Layout 1             | `507e87848731`  |
| 2327   | Layout 1             | `507e87848731`  |
| 2324   | Layout 1             | `507e87848731`  |
| 2319   | Layout 1             | `507e87848731`  |
| 2313   | Layout 1             | `507e87848731`  |
| 2308   | Layout 1             | `507e87848731`  |
| 2302   | Layout 1             | `507e87848731`  |
| 2295   | Layout 1             | `507e87848731`  |
| 2290   | Layout 1             | `507e87848731`  |
| 2284   | Layout 1             | `507e87848731`  |
| 2276   | Layout 1             | `507e87848731`  |
| 2269   | Layout 1             | `507e87848731`  |
| 2259   | Layout 1             | `507e87848731`  |
| 2250   | Layout 1             | `507e87848731`  |
| 2243   | Layout 1             | `507e87848731`  |
| 2235   | Layout 1             | `507e87848731`  |
| 2229   | Layout 1             | `507e87848731`  |
| 2224   | Layout 1             | `507e87848731`  |
| 2218   | Layout 1             | `507e87848731`  |
| 2215   | Layout 1             | `507e87848731`  |
| 2207   | Layout 1             | `507e87848731`  |
| 2203   | Layout 1             | `507e87848731`  |
| 2196   | Layout 1             | `507e87848731`  |
| 2192   | Layout 1             | `507e87848731`  |
| 2189   | Layout 1             | `507e87848731`  |
| 2183   | Layout 1             | `507e87848731`  |
| 2179   | Layout 1             | `507e87848731`  |
| 2171   | Layout 1             | `507e87848731`  |
| 2163   | Layout 1             | `507e87848731`  |
| 2156   | Layout 1             | `507e87848731`  |
| 2151   | Layout 1             | `507e87848731`  |
| 2147   | Layout 1             | `507e87848731`  |
| 2142   | Layout 1             | `507e87848731`  |
| 2138   | Layout 1             | `507e87848731`  |
| 2134   | Layout 1             | `507e87848731`  |
| 2130   | Layout 1             | `507e87848731`  |
| 2122   | Layout 1             | `507e87848731`  |
| 2107   | Layout 1             | `507e87848731`  |
| 2098   | Layout 1             | `507e87848731`  |
| 2089   | Layout 1             | `507e87848731`  |
| 2081   | Layout 1             | `507e87848731`  |
| 2073   | Layout 1             | `507e87848731`  |
| 2067   | Layout 1             | `507e87848731`  |
| 2063   | Layout 1             | `507e87848731`  |
| 2059   | Layout 1             | `507e87848731`  |
| 2052   | Layout 1             | `507e87848731`  |
| 2044   | Layout 1             | `507e87848731`  |
| 2039   | Layout 1             | `507e87848731`  |
| 2032   | Layout 1             | `507e87848731`  |
| 2025   | Layout 1             | `507e87848731`  |
| 2011   | Layout 1             | `507e87848731`  |
| 2005   | Layout 1             | `507e87848731`  |
| 2000   | Layout 1             | `507e87848731`  |
| 1996   | Layout 1             | `507e87848731`  |
| 1991   | Layout 1             | `507e87848731`  |
| 1985   | Layout 1             | `507e87848731`  |
| 1980   | Layout 1             | `507e87848731`  |
| 1969   | Layout 1             | `507e87848731`  |
| 1964   | Layout 1             | `507e87848731`  |
| 1958   | Layout 1             | `507e87848731`  |
| 1950   | Layout 1             | `507e87848731`  |
| 1945   | Layout 1             | `507e87848731`  |
| 1937   | Layout 1             | `507e87848731`  |
| 1933   | Layout 1             | `507e87848731`  |
| 1927   | Layout 1             | `507e87848731`  |
| 1921   | Layout 1             | `507e87848731`  |
| 1914   | Layout 1             | `507e87848731`  |
| 1908   | Layout 1             | `507e87848731`  |
| 1897   | Layout 1             | `507e87848731`  |
| 1892   | Layout 1             | `507e87848731`  |
| 1886   | Layout 1             | `507e87848731`  |
| 1881   | Layout 1             | `507e87848731`  |
| 1871   | Layout 1             | `507e87848731`  |
| 1866   | Layout 1             | `507e87848731`  |
| 1862   | Layout 1             | `507e87848731`  |
| 1854   | Layout 1             | `507e87848731`  |
| 1846   | Layout 1             | `507e87848731`  |
| 1838   | Layout 1             | `507e87848731`  |
| 1832   | Layout 1             | `507e87848731`  |
| 1826   | Layout 1             | `507e87848731`  |
| 1822   | Layout 1             | `507e87848731`  |
| 1818   | Layout 1             | `507e87848731`  |
| 1804   | Layout 1             | `507e87848731`  |
| 1794   | Layout 1             | `507e87848731`  |
| 1790   | Layout 1             | `507e87848731`  |
| 1784   | Layout 1             | `507e87848731`  |
| 1774   | Layout 1             | `507e87848731`  |
| 1771   | Layout 1             | `507e87848731`  |
| 1762   | Layout 1             | `507e87848731`  |
| 1759   | Layout 1             | `507e87848731`  |
| 1754   | Layout 1             | `507e87848731`  |
| 1749   | Layout 1             | `507e87848731`  |
| 1743   | Layout 1             | `507e87848731`  |
| 1737   | Layout 1             | `507e87848731`  |
| 1731   | Layout 1             | `507e87848731`  |
| 1725   | Layout 1             | `507e87848731`  |
| 1717   | Layout 1             | `507e87848731`  |
| 1710   | Layout 1             | `507e87848731`  |
| 1704   | Layout 1             | `507e87848731`  |
| 1698   | Layout 1             | `507e87848731`  |
| 1690   | Layout 1             | `507e87848731`  |
| 1685   | Layout 1             | `507e87848731`  |
| 1680   | Layout 1             | `507e87848731`  |
| 1674   | Layout 1             | `507e87848731`  |
| 1668   | Layout 1             | `507e87848731`  |
| 1659   | Layout 1             | `507e87848731`  |
| 1649   | Layout 1             | `507e87848731`  |
| 1642   | Layout 1             | `507e87848731`  |
| 1636   | Layout 1             | `507e87848731`  |
| 1628   | Layout 1             | `507e87848731`  |
| 1622   | Layout 1             | `507e87848731`  |
| 1614   | Layout 1             | `507e87848731`  |
| 1608   | Layout 1             | `507e87848731`  |
| 1602   | Layout 1             | `507e87848731`  |
| 1598   | Layout 1             | `507e87848731`  |
| 1594   | Layout 1             | `507e87848731`  |
| 1590   | Layout 1             | `507e87848731`  |
| 1587   | Layout 1             | `507e87848731`  |
| 1584   | Layout 1             | `507e87848731`  |
| 1579   | Layout 1             | `507e87848731`  |
| 1572   | Layout 1             | `507e87848731`  |
| 1565   | Layout 1             | `507e87848731`  |
| 1559   | Layout 1             | `507e87848731`  |
| 1554   | Layout 1             | `507e87848731`  |
| 1547   | Layout 1             | `507e87848731`  |
| 1537   | Layout 1             | `507e87848731`  |
| 1529   | Layout 1             | `507e87848731`  |
| 1524   | Layout 1             | `507e87848731`  |
| 1519   | Layout 1             | `507e87848731`  |
| 1509   | Layout 1             | `507e87848731`  |
| 1506   | Layout 1             | `507e87848731`  |
| 1504   | Layout 1             | `507e87848731`  |
| 1500   | Layout 1             | `507e87848731`  |
| 1493   | Layout 1             | `507e87848731`  |
| 1489   | Layout 1             | `507e87848731`  |
| 1485   | Layout 1             | `507e87848731`  |
| 1481   | Layout 1             | `507e87848731`  |
| 1474   | Layout 1             | `507e87848731`  |
| 1466   | Layout 1             | `507e87848731`  |
| 1462   | Layout 1             | `507e87848731`  |
| 1459   | Layout 1             | `507e87848731`  |
| 1453   | Layout 1             | `507e87848731`  |
| 1450   | Layout 1             | `507e87848731`  |
| 1445   | Layout 1             | `507e87848731`  |
| 1439   | Layout 1             | `507e87848731`  |
| 1433   | Layout 1             | `507e87848731`  |
| 1430   | Layout 1             | `507e87848731`  |
| 1426   | Layout 1             | `507e87848731`  |
| 1421   | Layout 1             | `507e87848731`  |
| 1417   | Layout 1             | `507e87848731`  |
| 1416   | Layout 1             | `507e87848731`  |
| 1409   | Layout 1             | `507e87848731`  |
| 1405   | Layout 1             | `507e87848731`  |
| 1401   | Layout 1             | `507e87848731`  |
| 1396   | Layout 1             | `507e87848731`  |
| 1391   | Layout 1             | `507e87848731`  |
| 1390   | Layout 1             | `507e87848731`  |
| 1386   | Layout 1             | `507e87848731`  |
| 1381   | Layout 1             | `507e87848731`  |
| 1379   | Layout 1             | `507e87848731`  |
| 1372   | Layout 1             | `507e87848731`  |
| 1366   | Layout 1             | `507e87848731`  |
| 1364   | Layout 1             | `507e87848731`  |
| 1363   | Layout 1             | `507e87848731`  |
| 1360   | Layout 1             | `507e87848731`  |
| 1358   | Layout 1             | `507e87848731`  |
| 1355   | Layout 1             | `507e87848731`  |
| 1351   | Layout 1             | `507e87848731`  |
| 1348   | Layout 1             | `507e87848731`  |
| 1346   | Layout 1             | `507e87848731`  |
| 1341   | No documented layout | `507e87848731`  |
| 1340   | No documented layout | `507e87848731`  |
| 1338   | No documented layout | `507e87848731`  |
| 1335   | No documented layout | `507e87848731`  |
| 1333   | No documented layout | `507e87848731`  |
| 1329   | No documented layout | `507e87848731`  |
| 1327   | No documented layout | `507e87848731`  |
| 1324   | No documented layout | `507e87848731`  |
| 1321   | No documented layout | `507e87848731`  |
| 1319   | No documented layout | `507e87848731`  |
| 1318   | No documented layout | `507e87848731`  |
| 1316   | No documented layout | `507e87848731`  |
| 1313   | No documented layout | `507e87848731`  |
| 1311   | No documented layout | `507e87848731`  |
| 1309   | No documented layout | `507e87848731`  |
| 1304   | No documented layout | `507e87848731`  |
| 1292   | No documented layout | `507e87848731`  |
| 1286   | No documented layout | `507e87848731`  |
| 1280   | No documented layout | `507e87848731`  |
| 1276   | No documented layout | `507e87848731`  |
| 1267   | No documented layout | `507e87848731`  |
| 1261   | No documented layout | `507e87848731`  |
| 1256   | No documented layout | `507e87848731`  |
| 1250   | No file              | `507e87848731`  |
| 1246   | No file              | `507e87848731`  |
| 1239   | No file              | `507e87848731`  |
| 1230   | No file              | `507e87848731`  |
| 1226   | No file              | `507e87848731`  |
| 1220   | No file              | `507e87848731`  |
| 1217   | No file              | `507e87848731`  |
| 1211   | No file              | `507e87848731`  |
| 1210   | No file              | `507e87848731`  |
| 1208   | No file              | `507e87848731`  |
| 1203   | No file              | `507e87848731`  |
| 1197   | No file              | `507e87848731`  |
| 1194   | No file              | `507e87848731`  |
| 1192   | No file              | `507e87848731`  |
| 1187   | No file              | `507e87848731`  |
| 1183   | No file              | `507e87848731`  |
| 1177   | No file              | `507e87848731`  |
| 1173   | No file              | `507e87848731`  |
| 1167   | No file              | `507e87848731`  |
| 1164   | No file              | `507e87848731`  |
| 1156   | No file              | `507e87848731`  |
| 1149   | No file              | `507e87848731`  |
| 1144   | No file              | `507e87848731`  |
| 1137   | No file              | `507e87848731`  |
| 1132   | No file              | `507e87848731`  |
| 1127   | No file              | `507e87848731`  |
| 1122   | No file              | `507e87848731`  |
| 1118   | No file              | `507e87848731`  |
| 1114   | No file              | `507e87848731`  |
| 1109   | No file              | `507e87848731`  |
| 1102   | No file              | `507e87848731`  |
| 1096   | No file              | `507e87848731`  |
| 1088   | No file              | `507e87848731`  |
| 1081   | No file              | `507e87848731`  |
| 1076   | No file              | `507e87848731`  |
| 1069   | No file              | `507e87848731`  |
| 1064   | No file              | `507e87848731`  |
| 1058   | No file              | `507e87848731`  |
| 1051   | No file              | `507e87848731`  |
| 1044   | No file              | `507e87848731`  |
| 1036   | No file              | `507e87848731`  |
| 1026   | No file              | `507e87848731`  |
| 1016   | No file              | `507e87848731`  |
| 1009   | No file              | `507e87848731`  |
| 1005   | No file              | `507e87848731`  |
| 1000   | No file              | `507e87848731`  |
| 998    | No file              | `507e87848731`  |
| 990    | No file              | `507e87848731`  |
| 979    | No file              | `507e87848731`  |
| 972    | No file              | `507e87848731`  |
| 963    | No file              | `507e87848731`  |
| 955    | No file              | `507e87848731`  |
| 946    | No file              | `507e87848731`  |
| 938    | No file              | `507e87848731`  |
| 927    | No file              | `507e87848731`  |
| 911    | No file              | `507e87848731`  |
| 904    | No file              | `507e87848731`  |
| 899    | No file              | `507e87848731`  |
| 894    | No file              | `507e87848731`  |
| 885    | No file              | `507e87848731`  |
| 879    | No file              | `507e87848731`  |
| 872    | No file              | `507e87848731`  |
| 864    | No file              | `507e87848731`  |
| 855    | No file              | `507e87848731`  |
| 853    | No file              | `507e87848731`  |
| 845    | No file              | `507e87848731`  |
| 837    | No file              | `507e87848731`  |
| 829    | No file              | `507e87848731`  |
| 822    | No file              | `507e87848731`  |
| 814    | No file              | `507e87848731`  |
| 805    | No file              | `507e87848731`  |
| 794    | No file              | `507e87848731`  |
| 787    | No file              | `507e87848731`  |
| 780    | No file              | `507e87848731`  |
| 771    | No file              | `507e87848731`  |
| 760    | No file              | `507e87848731`  |
| 748    | No file              | `507e87848731`  |
| 741    | No file              | `507e87848731`  |
| 736    | No file              | `507e87848731`  |
| 731    | No file              | `507e87848731`  |
| 723    | No file              | `507e87848731`  |
| 711    | No file              | `507e87848731`  |
| 707    | No file              | `507e87848731`  |
| 697    | No file              | `507e87848731`  |
| 689    | No file              | `507e87848731`  |
| 683    | No file              | `507e87848731`  |
| 678    | No file              | `507e87848731`  |
| 670    | No file              | `507e87848731`  |
| 661    | No file              | `507e87848731`  |
| 656    | No file              | `507e87848731`  |
| 652    | No file              | `507e87848731`  |
| 643    | No file              | `507e87848731`  |
| 637    | No file              | `507e87848731`  |
| 630    | No file              | `507e87848731`  |
| 627    | No file              | `507e87848731`  |
| 621    | No file              | `507e87848731`  |
| 617    | No file              | `507e87848731`  |
| 615    | No file              | `507e87848731`  |
| 606    | No file              | `507e87848731`  |
| 599    | No file              | `507e87848731`  |
| 592    | No file              | `507e87848731`  |
| 586    | No file              | `507e87848731`  |
| 577    | No file              | `507e87848731`  |
| 569    | No file              | `507e87848731`  |
| 561    | No file              | `507e87848731`  |
| 554    | No file              | `507e87848731`  |
| 542    | No file              | `507e87848731`  |
| 532    | No file              | `507e87848731`  |
| 531    | No file              | `507e87848731`  |
| 526    | No file              | `507e87848731`  |
| 521    | No file              | `507e87848731`  |
| 517    | No file              | `507e87848731`  |
| 510    | No file              | `507e87848731`  |
| 508    | No file              | `507e87848731`  |
| 504    | No file              | `507e87848731`  |
| 497    | No file              | `507e87848731`  |
| 491    | No file              | `507e87848731`  |
| 485    | No file              | `507e87848731`  |
| 478    | No file              | `507e87848731`  |
| 472    | No file              | `507e87848731`  |
| 466    | No file              | `507e87848731`  |
| 457    | No file              | `507e87848731`  |
| 452    | No file              | `507e87848731`  |
| 449    | No file              | `507e87848731`  |
| 435    | No file              | `507e87848731`  |

<!-- versions:end -->

## Companion Files

| File                               | Required | Role                                                                                    |
| ---------------------------------- | -------- | --------------------------------------------------------------------------------------- |
| `interiorrelationpointoffset.dbss` | Optional | `character_key -> data_offset` of every row; the parser walks the main file without it   |
| `characterstaticoffset.dbss`       | Optional | The `characterstatic.dbss` keys, so a key without a row shows as plain text              |
| `languagedata_en.loc`              | Optional | Furniture names, LOC type 6                                                              |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, its copy and `matching_character_key` to
u32.

### File Layout

A `PABR` table of fixed rows with an empty string table, read by
`fixed_row_offsets()` in `_common/pabr_strings.py`.

| Offset      | Type       | Field        | Notes                                    |
| ----------- | ---------- | ------------ | ---------------------------------------- |
| `+0x00`     | char[4]    | magic        | `PABR`                                   |
| `+0x04`     | u32        | count        | Number of rows; 1,140 on client 3482     |
| `+0x08`     | Row[count] | rows         | See Row                                  |
| `rows+0x00` | u32        | string_count | `0`: the empty PABR string table         |
| `rows+0x04` | u32        | table_start  | End of the rows (`8 + 72 * count`)       |
| `rows+0x08` | u32        | zero         | Always `0`                               |

### Row (72 bytes)

Values on client 3482; a point is `0`, `1`, `2`, `3` or `5`.

| Offset  | Type | Field                    | Notes                                                                    |
| ------- | ---- | ------------------------ | ------------------------------------------------------------------------ |
| `+0x00` | u32  | character_key            | Row key: the furniture installation, a `characterstatic.dbss` character  |
| `+0x04` | u32  | character_key_dup        | Equal to `character_key` on every row; the offset index points here      |
| `+0x08` | u32  | matching_character_key   | The matching chair, a `characterstatic.dbss` key; `0` on 1,016 rows      |
| `+0x0C` | i32  | matching_character_point | `0` on every row (clients 1784 and 3482)                                 |
| `+0x10` | i32  | on_dresser               | Non-zero on 262 rows                                                      |
| `+0x14` | i32  | on_bed_side_cabinet      | Equal to `on_dresser` on every row                                       |
| `+0x18` | i32  | on_wardrobe              | `0` on every row                                                          |
| `+0x1C` | i32  | on_dining_table          | Non-zero on 261 rows                                                      |
| `+0x20` | i32  | on_table                 | Non-zero on 262 rows                                                      |
| `+0x24` | i32  | on_chair                 | `0` on every row                                                          |
| `+0x28` | i32  | on_sofa                  | `0` on every row                                                          |
| `+0x2C` | i32  | on_bed                   | `0` on every row                                                          |
| `+0x30` | i32  | on_book_case             | `3` on 17 rows, else `0`                                                 |
| `+0x34` | i32  | on_shelf                 | Non-zero on 261 rows                                                      |
| `+0x38` | i32  | is_empty_in_front        | Non-zero on 531 rows                                                      |
| `+0x3C` | i32  | is_empty_in_back         | `2` on 61 rows, else `0`                                                 |
| `+0x40` | i32  | is_empty_in_left         | Equal to `is_empty_in_back` on every row                                 |
| `+0x44` | i32  | is_empty_in_right        | Equal to `is_empty_in_back` on every row                                 |

The rows are in no key order; client 3482 opens with 16111, 16110, 16109.

### `interiorrelationpointoffset.dbss`

The `PABR` index layout of `characterstaticoffset.dbss`, read by
`parse_pabr_offset_rows()` in `_common/pabr_offset.py`.

| Offset      | Type              | Field        | Notes                                         |
| ----------- | ----------------- | ------------ | --------------------------------------------- |
| `+0x00`     | char[4]           | magic        | `PABR`                                        |
| `+0x04`     | u32               | count        | Equals the `interiorrelationpoint.dbss` count |
| `+0x08`     | Offset Row[count] | rows         | See Offset Row                                |
| `rows+0x00` | u32               | string_count | `0`: the empty PABR string table              |
| `rows+0x04` | u32               | table_start  | End of the rows (`8 + 12 * count`)            |
| `rows+0x08` | u32               | zero         | Always `0`                                    |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                     |
| ------- | ---- | ------------- | ----------------------------------------- |
| `+0x00` | u32  | character_key | Key of the row it points at               |
| `+0x04` | u32  | data_offset   | Row start + 4, at `character_key_dup`     |
| `+0x08` | u32  | data_size     | `0` on every row                          |

The index rows are in another order than the file; on clients 1784 and
3482 every index row points at the row with its key.

## Layout 1

`character_key`, `character_key_dup` and `matching_character_key` are u16. The
rows end at `8 + 66 * count` in the main file and `8 + 10 * count` in the index,
and `data_offset` is the row start + 2.

### Row (66 bytes)

| Offset  | Type | Field                    | Notes                                                                    |
| ------- | ---- | ------------------------ | ------------------------------------------------------------------------ |
| `+0x00` | u16  | character_key | |
| `+0x02` | u16  | character_key_dup | |
| `+0x04` | u16  | matching_character_key | |
| `+0x06` | i32  | matching_character_point | |
| `+0x0A` | i32  | on_dresser | |
| `+0x0E` | i32  | on_bed_side_cabinet | |
| `+0x12` | i32  | on_wardrobe | |
| `+0x16` | i32  | on_dining_table | |
| `+0x1A` | i32  | on_table | |
| `+0x1E` | i32  | on_chair | |
| `+0x22` | i32  | on_sofa | |
| `+0x26` | i32  | on_bed | |
| `+0x2A` | i32  | on_book_case | |
| `+0x2E` | i32  | on_shelf | |
| `+0x32` | i32  | is_empty_in_front | |
| `+0x36` | i32  | is_empty_in_back | |
| `+0x3A` | i32  | is_empty_in_left | |
| `+0x3E` | i32  | is_empty_in_right | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                     |
| ------- | ---- | ------------- | ----------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Field Names

The `InteriorRelationPoint_Table` sheet of the version 1784 server
datasheets has 17 columns: `CharacterKey`, the ten `On*` columns
(`OnDresser` to `OnShelf`), the four `IsEmptyIn*` columns,
`MatchingCharacterKey` and `MatchingCharacterPoint`. The 2016
`gc::InteriorRelationPointStaticStatus` holds `_installationCharacterKey`,
`_relationPoint` (13 i32 then, 14 now) and `_matchingCharacterKey` and
`_matchingCharacterPoint` as a pair.

All 966 keys of the sheet have a row on client 1784. The ten relation
columns with non-zero values match a field on 966 of 966 keys each, in
sheet order: `OnDresser` and `OnBedSideCabinet` (equal
columns), `OnDiningTable`, `OnTable`, `OnBookCase`, `OnShelf`,
`IsEmptyInFront`, and the equal `IsEmptyInBack`, `IsEmptyInLeft` and
`IsEmptyInRight`. The four columns that are `0` on
every sheet row (`OnWardrobe`, `OnChair`, `OnSofa`, `OnBed`) take the four
all-zero fields between them in the same order. `MatchingCharacterKey`
matches `matching_character_key` on 966 of 966 keys (`<null>` as `0`), and
`MatchingCharacterPoint` (`0` on every sheet row) is the one field left,
next to the key as in the 2016 struct.

## Notes

- 124 of the 1,140 rows name a matching character on client 3482: tables
  and dining tables name the chair of their set. All 45 chairs named that
  way have a row of their own.
- No Lua file of client 3482 reads this table. The house window shows the
  interior points of the visited house through
  `toClient_GetVisitingTotalInteriorPoint()`, `...BaseInteriorPoint()`,
  `...SetOptionInteriorPoint()` and `...BonusInteriorPoint()`
  (`panel_window_installationmode_housepoint_renew.luac`).

## Open Questions

### How the Relation Points Count

The points read as a bonus for placing the furniture on another piece or
with a free side, but what the game adds them to (the interior points of
the house window, or a placement check) and what the values `1` to `5`
weigh is open.
