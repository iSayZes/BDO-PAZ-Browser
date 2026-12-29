# `fairyfeedingitem.dbss` Format

## Purpose

The list of items a fairy accepts in the Growth window, with the fairy EXP one
item grants. Each record keys one item ID. `fairyfeedingitemoffset.dbss` is the
item-keyed index into it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes  | Records          | Row bytes |
| ------ | -------------- | ----------------------------- | ------ | ---------------- | --------- |
| 1      | 1346 and later | `fairyfeedingitem.dbss`       | 63,144 | 2,255 Record     | 28        |
| 1      | 1346 and later | `fairyfeedingitemoffset.dbss` | 27,064 | 2,255 Offset Row | 12        |

| Layout | File                          | Known             | Unknown    |
| ------ | ----------------------------- | ----------------- | ---------- |
| 1      | `fairyfeedingitem.dbss`       | 63,144 B (100.0%) | 0 B (0.0%) |
| 1      | `fairyfeedingitemoffset.dbss` | 27,064 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 1             | `064de5632ecb`  |
| 3537   | Layout 1             | `064de5632ecb`  |
| 3483   | Layout 1             | `064de5632ecb`  |
| 3482   | Layout 1             | `064de5632ecb`  |
| 3474   | Layout 1             | `064de5632ecb`  |
| 3473   | Layout 1             | `064de5632ecb`  |
| 3464   | Layout 1             | `064de5632ecb`  |
| 3458   | Layout 1             | `064de5632ecb`  |
| 3454   | Layout 1             | `064de5632ecb`  |
| 3444   | Layout 1             | `064de5632ecb`  |
| 3435   | Layout 1             | `064de5632ecb`  |
| 3426   | Layout 1             | `064de5632ecb`  |
| 3418   | Layout 1             | `064de5632ecb`  |
| 3412   | Layout 1             | `064de5632ecb`  |
| 3402   | Layout 1             | `064de5632ecb`  |
| 3396   | Layout 1             | `064de5632ecb`  |
| 3387   | Layout 1             | `064de5632ecb`  |
| 3381   | Layout 1             | `064de5632ecb`  |
| 3373   | Layout 1             | `064de5632ecb`  |
| 3364   | Layout 1             | `064de5632ecb`  |
| 3356   | Layout 1             | `064de5632ecb`  |
| 3349   | Layout 1             | `064de5632ecb`  |
| 3342   | Layout 1             | `064de5632ecb`  |
| 3335   | Layout 1             | `064de5632ecb`  |
| 3326   | Layout 1             | `064de5632ecb`  |
| 3321   | Layout 1             | `064de5632ecb`  |
| 3314   | Layout 1             | `064de5632ecb`  |
| 3303   | Layout 1             | `064de5632ecb`  |
| 3302   | Layout 1             | `064de5632ecb`  |
| 3293   | Layout 1             | `064de5632ecb`  |
| 3283   | Layout 1             | `064de5632ecb`  |
| 3275   | Layout 1             | `064de5632ecb`  |
| 3267   | Layout 1             | `064de5632ecb`  |
| 3258   | Layout 1             | `064de5632ecb`  |
| 3251   | Layout 1             | `064de5632ecb`  |
| 3242   | Layout 1             | `064de5632ecb`  |
| 3235   | Layout 1             | `064de5632ecb`  |
| 3229   | Layout 1             | `064de5632ecb`  |
| 3212   | Layout 1             | `064de5632ecb`  |
| 3203   | Layout 1             | `064de5632ecb`  |
| 3193   | Layout 1             | `064de5632ecb`  |
| 3186   | Layout 1             | `064de5632ecb`  |
| 3177   | Layout 1             | `064de5632ecb`  |
| 3169   | Layout 1             | `064de5632ecb`  |
| 3158   | Layout 1             | `064de5632ecb`  |
| 3151   | Layout 1             | `064de5632ecb`  |
| 3144   | Layout 1             | `064de5632ecb`  |
| 3133   | Layout 1             | `064de5632ecb`  |
| 3125   | Layout 1             | `064de5632ecb`  |
| 3118   | Layout 1             | `064de5632ecb`  |
| 3111   | Layout 1             | `064de5632ecb`  |
| 3103   | Layout 1             | `064de5632ecb`  |
| 3095   | Layout 1             | `064de5632ecb`  |
| 3086   | Layout 1             | `064de5632ecb`  |
| 3072   | Layout 1             | `064de5632ecb`  |
| 3062   | Layout 1             | `064de5632ecb`  |
| 3052   | Layout 1             | `064de5632ecb`  |
| 3045   | Layout 1             | `064de5632ecb`  |
| 3037   | Layout 1             | `064de5632ecb`  |
| 3030   | Layout 1             | `064de5632ecb`  |
| 3021   | Layout 1             | `064de5632ecb`  |
| 3012   | Layout 1             | `064de5632ecb`  |
| 3002   | Layout 1             | `064de5632ecb`  |
| 2995   | Layout 1             | `064de5632ecb`  |
| 2987   | Layout 1             | `064de5632ecb`  |
| 2978   | Layout 1             | `064de5632ecb`  |
| 2970   | Layout 1             | `064de5632ecb`  |
| 2959   | Layout 1             | `064de5632ecb`  |
| 2951   | Layout 1             | `064de5632ecb`  |
| 2942   | Layout 1             | `064de5632ecb`  |
| 2935   | Layout 1             | `064de5632ecb`  |
| 2932   | Layout 1             | `064de5632ecb`  |
| 2923   | Layout 1             | `064de5632ecb`  |
| 2919   | Layout 1             | `064de5632ecb`  |
| 2907   | Layout 1             | `064de5632ecb`  |
| 2900   | Layout 1             | `064de5632ecb`  |
| 2891   | Layout 1             | `064de5632ecb`  |
| 2882   | Layout 1             | `064de5632ecb`  |
| 2872   | Layout 1             | `064de5632ecb`  |
| 2863   | Layout 1             | `064de5632ecb`  |
| 2855   | Layout 1             | `064de5632ecb`  |
| 2849   | Layout 1             | `064de5632ecb`  |
| 2844   | Layout 1             | `064de5632ecb`  |
| 2834   | Layout 1             | `064de5632ecb`  |
| 2825   | Layout 1             | `064de5632ecb`  |
| 2819   | Layout 1             | `064de5632ecb`  |
| 2811   | Layout 1             | `064de5632ecb`  |
| 2803   | Layout 1             | `064de5632ecb`  |
| 2794   | Layout 1             | `064de5632ecb`  |
| 2783   | Layout 1             | `064de5632ecb`  |
| 2774   | Layout 1             | `064de5632ecb`  |
| 2765   | Layout 1             | `064de5632ecb`  |
| 2756   | Layout 1             | `064de5632ecb`  |
| 2750   | Layout 1             | `064de5632ecb`  |
| 2743   | Layout 1             | `064de5632ecb`  |
| 2736   | Layout 1             | `064de5632ecb`  |
| 2726   | Layout 1             | `064de5632ecb`  |
| 2717   | Layout 1             | `064de5632ecb`  |
| 2709   | Layout 1             | `064de5632ecb`  |
| 2703   | Layout 1             | `064de5632ecb`  |
| 2695   | Layout 1             | `064de5632ecb`  |
| 2684   | Layout 1             | `064de5632ecb`  |
| 2672   | Layout 1             | `064de5632ecb`  |
| 2665   | Layout 1             | `064de5632ecb`  |
| 2657   | Layout 1             | `064de5632ecb`  |
| 2649   | Layout 1             | `064de5632ecb`  |
| 2644   | Layout 1             | `064de5632ecb`  |
| 2637   | Layout 1             | `064de5632ecb`  |
| 2629   | Layout 1             | `064de5632ecb`  |
| 2619   | Layout 1             | `064de5632ecb`  |
| 2612   | Layout 1             | `064de5632ecb`  |
| 2606   | Layout 1             | `064de5632ecb`  |
| 2602   | Layout 1             | `064de5632ecb`  |
| 2601   | Layout 1             | `064de5632ecb`  |
| 2592   | Layout 1             | `064de5632ecb`  |
| 2583   | Layout 1             | `064de5632ecb`  |
| 2575   | Layout 1             | `064de5632ecb`  |
| 2567   | Layout 1             | `064de5632ecb`  |
| 2560   | Layout 1             | `064de5632ecb`  |
| 2553   | Layout 1             | `064de5632ecb`  |
| 2545   | Layout 1             | `064de5632ecb`  |
| 2538   | Layout 1             | `064de5632ecb`  |
| 2529   | Layout 1             | `064de5632ecb`  |
| 2519   | Layout 1             | `064de5632ecb`  |
| 2513   | Layout 1             | `064de5632ecb`  |
| 2510   | Layout 1             | `064de5632ecb`  |
| 2507   | Layout 1             | `064de5632ecb`  |
| 2503   | Layout 1             | `064de5632ecb`  |
| 2498   | Layout 1             | `064de5632ecb`  |
| 2492   | Layout 1             | `064de5632ecb`  |
| 2487   | Layout 1             | `064de5632ecb`  |
| 2480   | Layout 1             | `064de5632ecb`  |
| 2474   | Layout 1             | `064de5632ecb`  |
| 2468   | Layout 1             | `064de5632ecb`  |
| 2460   | Layout 1             | `064de5632ecb`  |
| 2453   | Layout 1             | `064de5632ecb`  |
| 2444   | Layout 1             | `064de5632ecb`  |
| 2438   | Layout 1             | `064de5632ecb`  |
| 2434   | Layout 1             | `064de5632ecb`  |
| 2429   | Layout 1             | `064de5632ecb`  |
| 2421   | Layout 1             | `064de5632ecb`  |
| 2414   | Layout 1             | `064de5632ecb`  |
| 2407   | Layout 1             | `064de5632ecb`  |
| 2401   | Layout 1             | `064de5632ecb`  |
| 2397   | Layout 1             | `064de5632ecb`  |
| 2393   | Layout 1             | `064de5632ecb`  |
| 2384   | Layout 1             | `064de5632ecb`  |
| 2378   | Layout 1             | `064de5632ecb`  |
| 2372   | Layout 1             | `064de5632ecb`  |
| 2358   | Layout 1             | `064de5632ecb`  |
| 2352   | Layout 1             | `064de5632ecb`  |
| 2347   | Layout 1             | `064de5632ecb`  |
| 2343   | Layout 1             | `064de5632ecb`  |
| 2335   | Layout 1             | `064de5632ecb`  |
| 2327   | Layout 1             | `064de5632ecb`  |
| 2324   | Layout 1             | `064de5632ecb`  |
| 2319   | Layout 1             | `064de5632ecb`  |
| 2313   | Layout 1             | `064de5632ecb`  |
| 2308   | Layout 1             | `064de5632ecb`  |
| 2302   | Layout 1             | `064de5632ecb`  |
| 2295   | Layout 1             | `064de5632ecb`  |
| 2290   | Layout 1             | `064de5632ecb`  |
| 2284   | Layout 1             | `064de5632ecb`  |
| 2276   | Layout 1             | `064de5632ecb`  |
| 2269   | Layout 1             | `064de5632ecb`  |
| 2259   | Layout 1             | `064de5632ecb`  |
| 2250   | Layout 1             | `064de5632ecb`  |
| 2243   | Layout 1             | `064de5632ecb`  |
| 2235   | Layout 1             | `064de5632ecb`  |
| 2229   | Layout 1             | `064de5632ecb`  |
| 2224   | Layout 1             | `064de5632ecb`  |
| 2218   | Layout 1             | `064de5632ecb`  |
| 2215   | Layout 1             | `064de5632ecb`  |
| 2207   | Layout 1             | `064de5632ecb`  |
| 2203   | Layout 1             | `064de5632ecb`  |
| 2196   | Layout 1             | `064de5632ecb`  |
| 2192   | Layout 1             | `064de5632ecb`  |
| 2189   | Layout 1             | `064de5632ecb`  |
| 2183   | Layout 1             | `064de5632ecb`  |
| 2179   | Layout 1             | `064de5632ecb`  |
| 2171   | Layout 1             | `064de5632ecb`  |
| 2163   | Layout 1             | `064de5632ecb`  |
| 2156   | Layout 1             | `064de5632ecb`  |
| 2151   | Layout 1             | `064de5632ecb`  |
| 2147   | Layout 1             | `064de5632ecb`  |
| 2142   | Layout 1             | `064de5632ecb`  |
| 2138   | Layout 1             | `064de5632ecb`  |
| 2134   | Layout 1             | `064de5632ecb`  |
| 2130   | Layout 1             | `064de5632ecb`  |
| 2122   | Layout 1             | `064de5632ecb`  |
| 2107   | Layout 1             | `064de5632ecb`  |
| 2098   | Layout 1             | `064de5632ecb`  |
| 2089   | Layout 1             | `064de5632ecb`  |
| 2081   | Layout 1             | `064de5632ecb`  |
| 2073   | Layout 1             | `064de5632ecb`  |
| 2067   | Layout 1             | `064de5632ecb`  |
| 2063   | Layout 1             | `064de5632ecb`  |
| 2059   | Layout 1             | `064de5632ecb`  |
| 2052   | Layout 1             | `064de5632ecb`  |
| 2044   | Layout 1             | `064de5632ecb`  |
| 2039   | Layout 1             | `064de5632ecb`  |
| 2032   | Layout 1             | `064de5632ecb`  |
| 2025   | Layout 1             | `064de5632ecb`  |
| 2011   | Layout 1             | `064de5632ecb`  |
| 2005   | Layout 1             | `064de5632ecb`  |
| 2000   | Layout 1             | `064de5632ecb`  |
| 1996   | Layout 1             | `064de5632ecb`  |
| 1991   | Layout 1             | `064de5632ecb`  |
| 1985   | Layout 1             | `064de5632ecb`  |
| 1980   | Layout 1             | `064de5632ecb`  |
| 1969   | Layout 1             | `064de5632ecb`  |
| 1964   | Layout 1             | `064de5632ecb`  |
| 1958   | Layout 1             | `064de5632ecb`  |
| 1950   | Layout 1             | `064de5632ecb`  |
| 1945   | Layout 1             | `064de5632ecb`  |
| 1937   | Layout 1             | `064de5632ecb`  |
| 1933   | Layout 1             | `064de5632ecb`  |
| 1927   | Layout 1             | `064de5632ecb`  |
| 1921   | Layout 1             | `064de5632ecb`  |
| 1914   | Layout 1             | `064de5632ecb`  |
| 1908   | Layout 1             | `064de5632ecb`  |
| 1897   | Layout 1             | `064de5632ecb`  |
| 1892   | Layout 1             | `064de5632ecb`  |
| 1886   | Layout 1             | `064de5632ecb`  |
| 1881   | Layout 1             | `064de5632ecb`  |
| 1871   | Layout 1             | `064de5632ecb`  |
| 1866   | Layout 1             | `064de5632ecb`  |
| 1862   | Layout 1             | `064de5632ecb`  |
| 1854   | Layout 1             | `064de5632ecb`  |
| 1846   | Layout 1             | `064de5632ecb`  |
| 1838   | Layout 1             | `064de5632ecb`  |
| 1832   | Layout 1             | `064de5632ecb`  |
| 1826   | Layout 1             | `064de5632ecb`  |
| 1822   | Layout 1             | `064de5632ecb`  |
| 1818   | Layout 1             | `064de5632ecb`  |
| 1804   | Layout 1             | `064de5632ecb`  |
| 1794   | Layout 1             | `064de5632ecb`  |
| 1790   | Layout 1             | `064de5632ecb`  |
| 1784   | Layout 1             | `064de5632ecb`  |
| 1774   | Layout 1             | `064de5632ecb`  |
| 1771   | Layout 1             | `064de5632ecb`  |
| 1762   | Layout 1             | `064de5632ecb`  |
| 1759   | Layout 1             | `064de5632ecb`  |
| 1754   | Layout 1             | `064de5632ecb`  |
| 1749   | Layout 1             | `064de5632ecb`  |
| 1743   | Layout 1             | `064de5632ecb`  |
| 1737   | Layout 1             | `064de5632ecb`  |
| 1731   | Layout 1             | `064de5632ecb`  |
| 1725   | Layout 1             | `064de5632ecb`  |
| 1717   | Layout 1             | `064de5632ecb`  |
| 1710   | Layout 1             | `064de5632ecb`  |
| 1704   | Layout 1             | `064de5632ecb`  |
| 1698   | Layout 1             | `064de5632ecb`  |
| 1690   | Layout 1             | `064de5632ecb`  |
| 1685   | Layout 1             | `064de5632ecb`  |
| 1680   | Layout 1             | `064de5632ecb`  |
| 1674   | Layout 1             | `064de5632ecb`  |
| 1668   | Layout 1             | `064de5632ecb`  |
| 1659   | Layout 1             | `064de5632ecb`  |
| 1649   | Layout 1             | `064de5632ecb`  |
| 1642   | Layout 1             | `064de5632ecb`  |
| 1636   | Layout 1             | `064de5632ecb`  |
| 1628   | Layout 1             | `064de5632ecb`  |
| 1622   | Layout 1             | `064de5632ecb`  |
| 1614   | Layout 1             | `064de5632ecb`  |
| 1608   | Layout 1             | `064de5632ecb`  |
| 1602   | Layout 1             | `064de5632ecb`  |
| 1598   | Layout 1             | `064de5632ecb`  |
| 1594   | Layout 1             | `064de5632ecb`  |
| 1590   | Layout 1             | `064de5632ecb`  |
| 1587   | Layout 1             | `064de5632ecb`  |
| 1584   | Layout 1             | `064de5632ecb`  |
| 1579   | Layout 1             | `064de5632ecb`  |
| 1572   | Layout 1             | `064de5632ecb`  |
| 1565   | Layout 1             | `064de5632ecb`  |
| 1559   | Layout 1             | `064de5632ecb`  |
| 1554   | Layout 1             | `064de5632ecb`  |
| 1547   | Layout 1             | `064de5632ecb`  |
| 1537   | Layout 1             | `064de5632ecb`  |
| 1529   | Layout 1             | `064de5632ecb`  |
| 1524   | Layout 1             | `064de5632ecb`  |
| 1519   | Layout 1             | `064de5632ecb`  |
| 1509   | Layout 1             | `064de5632ecb`  |
| 1506   | Layout 1             | `064de5632ecb`  |
| 1504   | Layout 1             | `064de5632ecb`  |
| 1500   | Layout 1             | `064de5632ecb`  |
| 1493   | Layout 1             | `064de5632ecb`  |
| 1489   | Layout 1             | `064de5632ecb`  |
| 1485   | Layout 1             | `064de5632ecb`  |
| 1481   | Layout 1             | `064de5632ecb`  |
| 1474   | Layout 1             | `064de5632ecb`  |
| 1466   | Layout 1             | `064de5632ecb`  |
| 1462   | Layout 1             | `064de5632ecb`  |
| 1459   | Layout 1             | `064de5632ecb`  |
| 1453   | Layout 1             | `064de5632ecb`  |
| 1450   | Layout 1             | `064de5632ecb`  |
| 1445   | Layout 1             | `064de5632ecb`  |
| 1439   | Layout 1             | `064de5632ecb`  |
| 1433   | Layout 1             | `064de5632ecb`  |
| 1430   | Layout 1             | `064de5632ecb`  |
| 1426   | Layout 1             | `064de5632ecb`  |
| 1421   | Layout 1             | `064de5632ecb`  |
| 1417   | Layout 1             | `064de5632ecb`  |
| 1416   | Layout 1             | `064de5632ecb`  |
| 1409   | Layout 1             | `064de5632ecb`  |
| 1405   | Layout 1             | `064de5632ecb`  |
| 1401   | Layout 1             | `064de5632ecb`  |
| 1396   | Layout 1             | `064de5632ecb`  |
| 1391   | Layout 1             | `064de5632ecb`  |
| 1390   | Layout 1             | `064de5632ecb`  |
| 1386   | Layout 1             | `064de5632ecb`  |
| 1381   | Layout 1             | `064de5632ecb`  |
| 1379   | Layout 1             | `064de5632ecb`  |
| 1372   | Layout 1             | `064de5632ecb`  |
| 1366   | Layout 1             | `064de5632ecb`  |
| 1364   | Layout 1             | `064de5632ecb`  |
| 1363   | Layout 1             | `064de5632ecb`  |
| 1360   | Layout 1             | `064de5632ecb`  |
| 1358   | Layout 1             | `064de5632ecb`  |
| 1355   | Layout 1             | `064de5632ecb`  |
| 1351   | Layout 1             | `064de5632ecb`  |
| 1348   | Layout 1             | `064de5632ecb`  |
| 1346   | Layout 1             | `064de5632ecb`  |
| 1341   | No documented layout | `064de5632ecb`  |
| 1340   | No documented layout | `064de5632ecb`  |
| 1338   | No documented layout | `064de5632ecb`  |
| 1335   | No documented layout | `064de5632ecb`  |
| 1333   | No documented layout | `064de5632ecb`  |
| 1329   | No documented layout | `064de5632ecb`  |
| 1327   | No documented layout | `064de5632ecb`  |
| 1324   | No documented layout | `064de5632ecb`  |
| 1321   | No documented layout | `064de5632ecb`  |
| 1319   | No documented layout | `064de5632ecb`  |
| 1318   | No documented layout | `064de5632ecb`  |
| 1316   | No documented layout | `064de5632ecb`  |
| 1313   | No documented layout | `064de5632ecb`  |
| 1311   | No documented layout | `064de5632ecb`  |
| 1309   | No documented layout | `064de5632ecb`  |
| 1304   | No documented layout | `064de5632ecb`  |
| 1292   | No documented layout | `064de5632ecb`  |
| 1286   | No documented layout | `064de5632ecb`  |
| 1280   | No file              | `064de5632ecb`  |
| 1276   | No file              | `064de5632ecb`  |
| 1267   | No documented layout | `064de5632ecb`  |
| 1261   | No documented layout | `064de5632ecb`  |
| 1256   | No file              | `064de5632ecb`  |
| 1250   | No file              | `064de5632ecb`  |
| 1246   | No file              | `064de5632ecb`  |
| 1239   | No file              | `064de5632ecb`  |
| 1230   | No file              | `064de5632ecb`  |
| 1226   | No file              | `064de5632ecb`  |
| 1220   | No file              | `064de5632ecb`  |
| 1217   | No file              | `064de5632ecb`  |
| 1211   | No file              | `064de5632ecb`  |
| 1210   | No file              | `064de5632ecb`  |
| 1208   | No file              | `064de5632ecb`  |
| 1203   | No file              | `064de5632ecb`  |
| 1197   | No file              | `064de5632ecb`  |
| 1194   | No file              | `064de5632ecb`  |
| 1192   | No file              | `064de5632ecb`  |
| 1187   | No file              | `064de5632ecb`  |
| 1183   | No file              | `064de5632ecb`  |
| 1177   | No file              | `064de5632ecb`  |
| 1173   | No file              | `064de5632ecb`  |
| 1167   | No file              | `064de5632ecb`  |
| 1164   | No file              | `064de5632ecb`  |
| 1156   | No file              | `064de5632ecb`  |
| 1149   | No file              | `064de5632ecb`  |
| 1144   | No file              | `064de5632ecb`  |
| 1137   | No file              | `064de5632ecb`  |
| 1132   | No file              | `064de5632ecb`  |
| 1127   | No file              | `064de5632ecb`  |
| 1122   | No file              | `064de5632ecb`  |
| 1118   | No file              | `064de5632ecb`  |
| 1114   | No file              | `064de5632ecb`  |
| 1109   | No file              | `064de5632ecb`  |
| 1102   | No file              | `064de5632ecb`  |
| 1096   | No file              | `064de5632ecb`  |
| 1088   | No file              | `064de5632ecb`  |
| 1081   | No file              | `064de5632ecb`  |
| 1076   | No file              | `064de5632ecb`  |
| 1069   | No file              | `064de5632ecb`  |
| 1064   | No file              | `064de5632ecb`  |
| 1058   | No file              | `064de5632ecb`  |
| 1051   | No file              | `064de5632ecb`  |
| 1044   | No file              | `064de5632ecb`  |
| 1036   | No file              | `064de5632ecb`  |
| 1026   | No file              | `064de5632ecb`  |
| 1016   | No file              | `064de5632ecb`  |
| 1009   | No file              | `064de5632ecb`  |
| 1005   | No file              | `064de5632ecb`  |
| 1000   | No file              | `064de5632ecb`  |
| 998    | No file              | `064de5632ecb`  |
| 990    | No file              | `064de5632ecb`  |
| 979    | No file              | `064de5632ecb`  |
| 972    | No file              | `064de5632ecb`  |
| 963    | No file              | `064de5632ecb`  |
| 955    | No file              | `064de5632ecb`  |
| 946    | No file              | `064de5632ecb`  |
| 938    | No file              | `064de5632ecb`  |
| 927    | No file              | `064de5632ecb`  |
| 911    | No file              | `064de5632ecb`  |
| 904    | No file              | `064de5632ecb`  |
| 899    | No file              | `064de5632ecb`  |
| 894    | No file              | `064de5632ecb`  |
| 885    | No file              | `064de5632ecb`  |
| 879    | No file              | `064de5632ecb`  |
| 872    | No file              | `064de5632ecb`  |
| 864    | No file              | `064de5632ecb`  |
| 855    | No file              | `064de5632ecb`  |
| 853    | No file              | `064de5632ecb`  |
| 845    | No file              | `064de5632ecb`  |
| 837    | No file              | `064de5632ecb`  |
| 829    | No file              | `064de5632ecb`  |
| 822    | No file              | `064de5632ecb`  |
| 814    | No file              | `064de5632ecb`  |
| 805    | No file              | `064de5632ecb`  |
| 794    | No file              | `064de5632ecb`  |
| 787    | No file              | `064de5632ecb`  |
| 780    | No file              | `064de5632ecb`  |
| 771    | No file              | `064de5632ecb`  |
| 760    | No file              | `064de5632ecb`  |
| 748    | No file              | `064de5632ecb`  |
| 741    | No file              | `064de5632ecb`  |
| 736    | No file              | `064de5632ecb`  |
| 731    | No file              | `064de5632ecb`  |
| 723    | No file              | `064de5632ecb`  |
| 711    | No file              | `064de5632ecb`  |
| 707    | No file              | `064de5632ecb`  |
| 697    | No file              | `064de5632ecb`  |
| 689    | No file              | `064de5632ecb`  |
| 683    | No file              | `064de5632ecb`  |
| 678    | No file              | `064de5632ecb`  |
| 670    | No file              | `064de5632ecb`  |
| 661    | No file              | `064de5632ecb`  |
| 656    | No file              | `064de5632ecb`  |
| 652    | No file              | `064de5632ecb`  |
| 643    | No file              | `064de5632ecb`  |
| 637    | No file              | `064de5632ecb`  |
| 630    | No file              | `064de5632ecb`  |
| 627    | No file              | `064de5632ecb`  |
| 621    | No file              | `064de5632ecb`  |
| 617    | No file              | `064de5632ecb`  |
| 615    | No file              | `064de5632ecb`  |
| 606    | No file              | `064de5632ecb`  |
| 599    | No file              | `064de5632ecb`  |
| 592    | No file              | `064de5632ecb`  |
| 586    | No file              | `064de5632ecb`  |
| 577    | No file              | `064de5632ecb`  |
| 569    | No file              | `064de5632ecb`  |
| 561    | No file              | `064de5632ecb`  |
| 554    | No file              | `064de5632ecb`  |
| 542    | No file              | `064de5632ecb`  |
| 532    | No file              | `064de5632ecb`  |
| 531    | No file              | `064de5632ecb`  |
| 526    | No file              | `064de5632ecb`  |
| 521    | No file              | `064de5632ecb`  |
| 517    | No file              | `064de5632ecb`  |
| 510    | No file              | `064de5632ecb`  |
| 508    | No file              | `064de5632ecb`  |
| 504    | No file              | `064de5632ecb`  |
| 497    | No file              | `064de5632ecb`  |
| 491    | No file              | `064de5632ecb`  |
| 485    | No file              | `064de5632ecb`  |
| 478    | No file              | `064de5632ecb`  |
| 472    | No file              | `064de5632ecb`  |
| 466    | No file              | `064de5632ecb`  |
| 457    | No file              | `064de5632ecb`  |
| 452    | No file              | `064de5632ecb`  |
| 449    | No file              | `064de5632ecb`  |
| 435    | No file              | `064de5632ecb`  |

<!-- versions:end -->

## Companion Files

| File                          | Required | Role                                                     |
| ----------------------------- | -------- | -------------------------------------------------------- |
| `fairyfeedingitemoffset.dbss` | Optional | `item_id -> (data_offset, data_size)` index              |
| `languagedata_en.loc`         | Optional | Item name for `item_id` (`str_type=0`, `str_id1=item_id`) |

The main file has a fixed record stride and a count in its header, so the
handler reads it without the offset companion.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type          | Field   | Notes                             |
| ------- | ------------- | ------- | --------------------------------- |
| `+0x00` | u32           | count   | Number of records                 |
| `+0x04` | Record[count] | records | See Record                        |

On client 3464 the file is 62,892 bytes: 4 + 2,246 records of 28 bytes.

### Record (28 bytes)

| Offset  | Type     | Field           | Notes                                                      |
| ------- | -------- | --------------- | ---------------------------------------------------------- |
| `+0x00` | u32      | key             | Record key; equals `item_id` in every record               |
| `+0x04` | u32      | item_id         | Item fed to the fairy                                      |
| `+0x08` | bytes[4] | padding_08      | Aligns `exp` to 8 bytes, never written. See Notes          |
| `+0x0C` | u64      | exp             | Fairy EXP granted per item                                 |
| `+0x14` | u64      | load_tick_count | Runtime field, `0` in every record. See Field Names        |

The offset companion points at `record_start + 4`, so the addressable payload
is the 24 bytes after the key.

`item_id` has a zero top byte in every record, so it reads the same as an item
key with enhancement level 0 (`item_key = enchant_level << 24 | item_id`, see
`_common/item_key.py`).

### `fairyfeedingitemoffset.dbss`

| Offset  | Type              | Field | Notes                                        |
| ------- | ----------------- | ----- | -------------------------------------------- |
| `+0x00` | u32               | count | Equals the `fairyfeedingitem.dbss` count     |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                               |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                 |
| ------- | ---- | ----------- | ----------------------------------------------------- |
| `+0x00` | u32  | item_id     | Record key                                            |
| `+0x04` | u32  | data_offset | Absolute offset in the main file, past the 4-byte key |
| `+0x08` | u32  | data_size   | Always `24` (`28 - 4-byte key prefix`)                |

Every row points at the record with the same key, and every main-file record
has one row. Neither file is sorted by item ID, and the row order differs
from the record order: on client 3464 the third and fourth rows point at the
fourth and third records. Recover the full record with
`record_start = data_offset - 4`.

## EXP Values

The EXP field is confirmed against the client's own tooltip. The English item
description of Ornette's Dark Honey Wine (LOC `str_type=0`, `str_id1=18448`,
`str_id4=1`) says one wine takes a Faint, Glimmering or Radiant fairy from
Lv. 1 (0.00%) to Lv. 5 (98.84%), and a Brilliant fairy to Lv. 6 (58.36%).
Spending this file's `13,300` (client 3464) on the [petexp.dbss](petexp_dbss.md) curves
gives Lv. 5 at 98.836% on tables 6, 7 and 9 (10, 20 and 50 levels) and Lv. 6
at 58.363% on table 8 (30 levels).

On client 3464 `exp` runs from `12` (Styd Crossbow) to `375,000` (109 items,
all named `Fiery ...`), over 121 distinct values. The two growth wines
that [fairyupgraderate.bss](../bss/fairyupgraderate_bss.md) also uses are in the list:
Sweet Honey Wine (`2,000`) and Ornette's Dark Honey Wine (`13,300`).

The [Garmoth fairy guide](https://garmoth.com/guides/post/fairy-laila-companion)
lists rounded values for the same items (client 3464 values in brackets):
boss armor 47,500 (`47,499`), Liverto weapons 3,000 (`2,999`), Ultimate
awakening weapons 13,000 (`12,999`), Lemoria armor 3,300, Black Spirit's
Claw 1,500 and Fiery Kutum / Nouver 375,000 (Garmoth calls them "Blazing").
It gives Ornette's Dark Honey Wine as 13,000; this file and the client
tooltip above give `13,300`.

## Field Names

The record is the `Fairy_FeedingItem_Table` sheet of the version 1784 server
datasheets, with the columns `ItemKey` and `Exp`. The decompiled version 1784
server code reads the client file by copying the 24 bytes after the key into a
`FairyItemInfo` in one block, so the payload is that struct's memory image. Its
sheet loader builds the same struct in `set()`: a u32 `ItemKey` at `+0`, an
8-byte `Exp` at `+8` and a literal 8-byte `0` at `+0x10`. Nothing writes `+4` to
`+7`.

| Field             | Struct member | Sheet column |
| ----------------- | ------------- | ------------ |
| `item_id`         | u32 `+0x00`   | `ItemKey`    |
| `padding_08`      | `+0x04`       | none         |
| `exp`             | u64 `+0x08`   | `Exp`        |
| `load_tick_count` | u64 `+0x10`   | none         |

`padding_08` is the gap the compiler leaves before the 8-byte `exp`. Its
bytes are what the builder's stack held: `576` (`0x240`) on all but one
record of client 3464, `0x200` or `0x201` on client 3474 and `2` on client
1784, with the Agerian Helmet (item 10809), the sheet's first row, as the
odd one out on all three.

`load_tick_count` has no sheet column and `set()` writes `0`, so the file never
holds a value. The decompiled version 1784 server code and the decompiled version
1784 game code both write the current tick count there each time they load or look
up a record. The name is mine.

The sheet and a private server's own file hold the same 1,864 items. On all
of them `item_id` equals `ItemKey` and `exp` equals `Exp` with its fraction
dropped (`176.75` becomes `176`); client 3474 has the same `exp` on the
1,864 items it shares. Earlier versions of this doc read `exp` as a u32 and
the 12 bytes after it as one zero field; the upper half of `exp` is `0` on
every record, so every EXP reads as before.

## Notes

- `padding_08` is alignment filler: in the decompiled version 1784 server code
  the record is a `FairyItemInfo` with a u32 item key at `+0` and an 8-byte
  `exp` at `+8`, so `+4` to `+7` align `exp` to 8 bytes, and the struct's
  builder `set()` never writes them (Field Names).
- The Growth window (`panel_window_fairy_all_3.luac`,
  `PaGlobal_FairyGrowth_All`) lists inventory items for which
  `itemWrapper:isFairyFeedItem()` is true, skips item 54030, and shows Sweet
  Honey Wine (54030) and Ornette's Dark Honey Wine (18448) as two fixed slots
  instead. The EXP preview comes from `ToClient_CalculateUpgradeExp` and the
  feed itself from `ToClient_FairyFeedingRequest`; both take an item enchant
  key, so the Lua never reads this file's fields directly.
- On client 3464 every `item_id` has an English LOC item name.
- Keys are base item IDs: the enhancement byte (`item_key >> 24`) is `0` on
  every record, and there is one row per item instead of one per level as in
  `itemenchant.dbss`. Whether enhanced gear can be fed is decided outside this
  file. The [Dottz Gaming beginner fairy guide](https://dottzgaming.com/other-games/bdo-beginner-fairy-guide/)
  says the Growth window takes unenhanced equipment only; the Growth window Lua
  checks no enhancement level itself (it asks the client's
  `isFairyFeedItem()`), and no English LOC string states the rule.
