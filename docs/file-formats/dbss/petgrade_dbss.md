# `petgrade.dbss` Format

## Purpose

Maps each (species, variant) pet combination to a grade value, one record per pair. 21 `pet.dbss` records have a pair with no grade record. Values 1–5 map to known grade labels; value 6 remains unconfirmed.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------- | ----- | -------------- | --------- |
| 2      | 1346 and later | `petgrade.dbss`       | 3,388 | 282 Record     | 12        |
| 2      | 1346 and later | `petgradeoffset.dbss` | 3,388 | 282 Offset Row | 12        |
| 1      | 1261 to 1341   | `petgrade.dbss`       | 1,060 | 132 Record     | 8         |
| 1      | 1261 to 1341   | `petgradeoffset.dbss` | 1,588 | 132 Offset Row | 12        |

| Layout | File                  | Known            | Unknown    |
| ------ | --------------------- | ---------------- | ---------- |
| 2      | `petgrade.dbss`       | 3,388 B (100.0%) | 0 B (0.0%) |
| 2      | `petgradeoffset.dbss` | 3,388 B (100.0%) | 0 B (0.0%) |
| 1      | `petgrade.dbss`       | 1,060 B (100.0%) | 0 B (0.0%) |
| 1      | `petgradeoffset.dbss` | 1,588 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `0921b57160df`  |
| 3561   | Layout 2 | `0921b57160df`  |
| 3537   | Layout 2 | `0921b57160df`  |
| 3483   | Layout 2 | `0921b57160df`  |
| 3482   | Layout 2 | `0921b57160df`  |
| 3474   | Layout 2 | `0921b57160df`  |
| 3473   | Layout 2 | `0921b57160df`  |
| 3464   | Layout 2 | `0921b57160df`  |
| 3458   | Layout 2 | `0921b57160df`  |
| 3454   | Layout 2 | `0921b57160df`  |
| 3444   | Layout 2 | `0921b57160df`  |
| 3435   | Layout 2 | `0921b57160df`  |
| 3426   | Layout 2 | `0921b57160df`  |
| 3418   | Layout 2 | `0921b57160df`  |
| 3412   | Layout 2 | `0921b57160df`  |
| 3402   | Layout 2 | `0921b57160df`  |
| 3396   | Layout 2 | `0921b57160df`  |
| 3387   | Layout 2 | `0921b57160df`  |
| 3381   | Layout 2 | `0921b57160df`  |
| 3373   | Layout 2 | `0921b57160df`  |
| 3364   | Layout 2 | `0921b57160df`  |
| 3356   | Layout 2 | `0921b57160df`  |
| 3349   | Layout 2 | `0921b57160df`  |
| 3342   | Layout 2 | `0921b57160df`  |
| 3335   | Layout 2 | `0921b57160df`  |
| 3326   | Layout 2 | `0921b57160df`  |
| 3321   | Layout 2 | `0921b57160df`  |
| 3314   | Layout 2 | `0921b57160df`  |
| 3303   | Layout 2 | `0921b57160df`  |
| 3302   | Layout 2 | `0921b57160df`  |
| 3293   | Layout 2 | `0921b57160df`  |
| 3283   | Layout 2 | `0921b57160df`  |
| 3275   | Layout 2 | `0921b57160df`  |
| 3267   | Layout 2 | `0921b57160df`  |
| 3258   | Layout 2 | `0921b57160df`  |
| 3251   | Layout 2 | `0921b57160df`  |
| 3242   | Layout 2 | `0921b57160df`  |
| 3235   | Layout 2 | `0921b57160df`  |
| 3229   | Layout 2 | `0921b57160df`  |
| 3212   | Layout 2 | `0921b57160df`  |
| 3203   | Layout 2 | `0921b57160df`  |
| 3193   | Layout 2 | `0921b57160df`  |
| 3186   | Layout 2 | `0921b57160df`  |
| 3177   | Layout 2 | `0921b57160df`  |
| 3169   | Layout 2 | `0921b57160df`  |
| 3158   | Layout 2 | `0921b57160df`  |
| 3151   | Layout 2 | `0921b57160df`  |
| 3144   | Layout 2 | `0921b57160df`  |
| 3133   | Layout 2 | `0921b57160df`  |
| 3125   | Layout 2 | `0921b57160df`  |
| 3118   | Layout 2 | `0921b57160df`  |
| 3111   | Layout 2 | `0921b57160df`  |
| 3103   | Layout 2 | `0921b57160df`  |
| 3095   | Layout 2 | `0921b57160df`  |
| 3086   | Layout 2 | `0921b57160df`  |
| 3072   | Layout 2 | `0921b57160df`  |
| 3062   | Layout 2 | `0921b57160df`  |
| 3052   | Layout 2 | `0921b57160df`  |
| 3045   | Layout 2 | `0921b57160df`  |
| 3037   | Layout 2 | `0921b57160df`  |
| 3030   | Layout 2 | `0921b57160df`  |
| 3021   | Layout 2 | `0921b57160df`  |
| 3012   | Layout 2 | `0921b57160df`  |
| 3002   | Layout 2 | `0921b57160df`  |
| 2995   | Layout 2 | `0921b57160df`  |
| 2987   | Layout 2 | `0921b57160df`  |
| 2978   | Layout 2 | `0921b57160df`  |
| 2970   | Layout 2 | `0921b57160df`  |
| 2959   | Layout 2 | `0921b57160df`  |
| 2951   | Layout 2 | `0921b57160df`  |
| 2942   | Layout 2 | `0921b57160df`  |
| 2935   | Layout 2 | `0921b57160df`  |
| 2932   | Layout 2 | `0921b57160df`  |
| 2923   | Layout 2 | `0921b57160df`  |
| 2919   | Layout 2 | `0921b57160df`  |
| 2907   | Layout 2 | `0921b57160df`  |
| 2900   | Layout 2 | `0921b57160df`  |
| 2891   | Layout 2 | `0921b57160df`  |
| 2882   | Layout 2 | `0921b57160df`  |
| 2872   | Layout 2 | `0921b57160df`  |
| 2863   | Layout 2 | `0921b57160df`  |
| 2855   | Layout 2 | `0921b57160df`  |
| 2849   | Layout 2 | `0921b57160df`  |
| 2844   | Layout 2 | `0921b57160df`  |
| 2834   | Layout 2 | `0921b57160df`  |
| 2825   | Layout 2 | `0921b57160df`  |
| 2819   | Layout 2 | `0921b57160df`  |
| 2811   | Layout 2 | `0921b57160df`  |
| 2803   | Layout 2 | `0921b57160df`  |
| 2794   | Layout 2 | `0921b57160df`  |
| 2783   | Layout 2 | `0921b57160df`  |
| 2774   | Layout 2 | `0921b57160df`  |
| 2765   | Layout 2 | `0921b57160df`  |
| 2756   | Layout 2 | `0921b57160df`  |
| 2750   | Layout 2 | `0921b57160df`  |
| 2743   | Layout 2 | `0921b57160df`  |
| 2736   | Layout 2 | `0921b57160df`  |
| 2726   | Layout 2 | `0921b57160df`  |
| 2717   | Layout 2 | `0921b57160df`  |
| 2709   | Layout 2 | `0921b57160df`  |
| 2703   | Layout 2 | `0921b57160df`  |
| 2695   | Layout 2 | `0921b57160df`  |
| 2684   | Layout 2 | `0921b57160df`  |
| 2672   | Layout 2 | `0921b57160df`  |
| 2665   | Layout 2 | `0921b57160df`  |
| 2657   | Layout 2 | `0921b57160df`  |
| 2649   | Layout 2 | `0921b57160df`  |
| 2644   | Layout 2 | `0921b57160df`  |
| 2637   | Layout 2 | `0921b57160df`  |
| 2629   | Layout 2 | `0921b57160df`  |
| 2619   | Layout 2 | `0921b57160df`  |
| 2612   | Layout 2 | `0921b57160df`  |
| 2606   | Layout 2 | `0921b57160df`  |
| 2602   | Layout 2 | `0921b57160df`  |
| 2601   | Layout 2 | `0921b57160df`  |
| 2592   | Layout 2 | `0921b57160df`  |
| 2583   | Layout 2 | `0921b57160df`  |
| 2575   | Layout 2 | `0921b57160df`  |
| 2567   | Layout 2 | `0921b57160df`  |
| 2560   | Layout 2 | `0921b57160df`  |
| 2553   | Layout 2 | `0921b57160df`  |
| 2545   | Layout 2 | `0921b57160df`  |
| 2538   | Layout 2 | `0921b57160df`  |
| 2529   | Layout 2 | `0921b57160df`  |
| 2519   | Layout 2 | `0921b57160df`  |
| 2513   | Layout 2 | `0921b57160df`  |
| 2510   | Layout 2 | `0921b57160df`  |
| 2507   | Layout 2 | `0921b57160df`  |
| 2503   | Layout 2 | `0921b57160df`  |
| 2498   | Layout 2 | `0921b57160df`  |
| 2492   | Layout 2 | `0921b57160df`  |
| 2487   | Layout 2 | `0921b57160df`  |
| 2480   | Layout 2 | `0921b57160df`  |
| 2474   | Layout 2 | `0921b57160df`  |
| 2468   | Layout 2 | `0921b57160df`  |
| 2460   | Layout 2 | `0921b57160df`  |
| 2453   | Layout 2 | `0921b57160df`  |
| 2444   | Layout 2 | `0921b57160df`  |
| 2438   | Layout 2 | `0921b57160df`  |
| 2434   | Layout 2 | `0921b57160df`  |
| 2429   | Layout 2 | `0921b57160df`  |
| 2421   | Layout 2 | `0921b57160df`  |
| 2414   | Layout 2 | `0921b57160df`  |
| 2407   | Layout 2 | `0921b57160df`  |
| 2401   | Layout 2 | `0921b57160df`  |
| 2397   | Layout 2 | `0921b57160df`  |
| 2393   | Layout 2 | `0921b57160df`  |
| 2384   | Layout 2 | `0921b57160df`  |
| 2378   | Layout 2 | `0921b57160df`  |
| 2372   | Layout 2 | `0921b57160df`  |
| 2358   | Layout 2 | `0921b57160df`  |
| 2352   | Layout 2 | `0921b57160df`  |
| 2347   | Layout 2 | `0921b57160df`  |
| 2343   | Layout 2 | `0921b57160df`  |
| 2335   | Layout 2 | `0921b57160df`  |
| 2327   | Layout 2 | `0921b57160df`  |
| 2324   | Layout 2 | `0921b57160df`  |
| 2319   | Layout 2 | `0921b57160df`  |
| 2313   | Layout 2 | `0921b57160df`  |
| 2308   | Layout 2 | `0921b57160df`  |
| 2302   | Layout 2 | `0921b57160df`  |
| 2295   | Layout 2 | `0921b57160df`  |
| 2290   | Layout 2 | `0921b57160df`  |
| 2284   | Layout 2 | `0921b57160df`  |
| 2276   | Layout 2 | `0921b57160df`  |
| 2269   | Layout 2 | `0921b57160df`  |
| 2259   | Layout 2 | `0921b57160df`  |
| 2250   | Layout 2 | `0921b57160df`  |
| 2243   | Layout 2 | `0921b57160df`  |
| 2235   | Layout 2 | `0921b57160df`  |
| 2229   | Layout 2 | `0921b57160df`  |
| 2224   | Layout 2 | `0921b57160df`  |
| 2218   | Layout 2 | `0921b57160df`  |
| 2215   | Layout 2 | `0921b57160df`  |
| 2207   | Layout 2 | `0921b57160df`  |
| 2203   | Layout 2 | `0921b57160df`  |
| 2196   | Layout 2 | `0921b57160df`  |
| 2192   | Layout 2 | `0921b57160df`  |
| 2189   | Layout 2 | `0921b57160df`  |
| 2183   | Layout 2 | `0921b57160df`  |
| 2179   | Layout 2 | `0921b57160df`  |
| 2171   | Layout 2 | `0921b57160df`  |
| 2163   | Layout 2 | `0921b57160df`  |
| 2156   | Layout 2 | `0921b57160df`  |
| 2151   | Layout 2 | `0921b57160df`  |
| 2147   | Layout 2 | `0921b57160df`  |
| 2142   | Layout 2 | `0921b57160df`  |
| 2138   | Layout 2 | `0921b57160df`  |
| 2134   | Layout 2 | `0921b57160df`  |
| 2130   | Layout 2 | `0921b57160df`  |
| 2122   | Layout 2 | `0921b57160df`  |
| 2107   | Layout 2 | `0921b57160df`  |
| 2098   | Layout 2 | `0921b57160df`  |
| 2089   | Layout 2 | `0921b57160df`  |
| 2081   | Layout 2 | `0921b57160df`  |
| 2073   | Layout 2 | `0921b57160df`  |
| 2067   | Layout 2 | `0921b57160df`  |
| 2063   | Layout 2 | `0921b57160df`  |
| 2059   | Layout 2 | `0921b57160df`  |
| 2052   | Layout 2 | `0921b57160df`  |
| 2044   | Layout 2 | `0921b57160df`  |
| 2039   | Layout 2 | `0921b57160df`  |
| 2032   | Layout 2 | `0921b57160df`  |
| 2025   | Layout 2 | `0921b57160df`  |
| 2011   | Layout 2 | `0921b57160df`  |
| 2005   | Layout 2 | `0921b57160df`  |
| 2000   | Layout 2 | `0921b57160df`  |
| 1996   | Layout 2 | `0921b57160df`  |
| 1991   | Layout 2 | `0921b57160df`  |
| 1985   | Layout 2 | `0921b57160df`  |
| 1980   | Layout 2 | `0921b57160df`  |
| 1969   | Layout 2 | `0921b57160df`  |
| 1964   | Layout 2 | `0921b57160df`  |
| 1958   | Layout 2 | `0921b57160df`  |
| 1950   | Layout 2 | `0921b57160df`  |
| 1945   | Layout 2 | `0921b57160df`  |
| 1937   | Layout 2 | `0921b57160df`  |
| 1933   | Layout 2 | `0921b57160df`  |
| 1927   | Layout 2 | `0921b57160df`  |
| 1921   | Layout 2 | `0921b57160df`  |
| 1914   | Layout 2 | `0921b57160df`  |
| 1908   | Layout 2 | `0921b57160df`  |
| 1897   | Layout 2 | `0921b57160df`  |
| 1892   | Layout 2 | `0921b57160df`  |
| 1886   | Layout 2 | `0921b57160df`  |
| 1881   | Layout 2 | `0921b57160df`  |
| 1871   | Layout 2 | `0921b57160df`  |
| 1866   | Layout 2 | `0921b57160df`  |
| 1862   | Layout 2 | `0921b57160df`  |
| 1854   | Layout 2 | `0921b57160df`  |
| 1846   | Layout 2 | `0921b57160df`  |
| 1838   | Layout 2 | `0921b57160df`  |
| 1832   | Layout 2 | `0921b57160df`  |
| 1826   | Layout 2 | `0921b57160df`  |
| 1822   | Layout 2 | `0921b57160df`  |
| 1818   | Layout 2 | `0921b57160df`  |
| 1804   | Layout 2 | `0921b57160df`  |
| 1794   | Layout 2 | `0921b57160df`  |
| 1790   | Layout 2 | `0921b57160df`  |
| 1784   | Layout 2 | `0921b57160df`  |
| 1774   | Layout 2 | `0921b57160df`  |
| 1771   | Layout 2 | `0921b57160df`  |
| 1762   | Layout 2 | `0921b57160df`  |
| 1759   | Layout 2 | `0921b57160df`  |
| 1754   | Layout 2 | `0921b57160df`  |
| 1749   | Layout 2 | `0921b57160df`  |
| 1743   | Layout 2 | `0921b57160df`  |
| 1737   | Layout 2 | `0921b57160df`  |
| 1731   | Layout 2 | `0921b57160df`  |
| 1725   | Layout 2 | `0921b57160df`  |
| 1717   | Layout 2 | `0921b57160df`  |
| 1710   | Layout 2 | `0921b57160df`  |
| 1704   | Layout 2 | `0921b57160df`  |
| 1698   | Layout 2 | `0921b57160df`  |
| 1690   | Layout 2 | `0921b57160df`  |
| 1685   | Layout 2 | `0921b57160df`  |
| 1680   | Layout 2 | `0921b57160df`  |
| 1674   | Layout 2 | `0921b57160df`  |
| 1668   | Layout 2 | `0921b57160df`  |
| 1659   | Layout 2 | `0921b57160df`  |
| 1649   | Layout 2 | `0921b57160df`  |
| 1642   | Layout 2 | `0921b57160df`  |
| 1636   | Layout 2 | `0921b57160df`  |
| 1628   | Layout 2 | `0921b57160df`  |
| 1622   | Layout 2 | `0921b57160df`  |
| 1614   | Layout 2 | `0921b57160df`  |
| 1608   | Layout 2 | `0921b57160df`  |
| 1602   | Layout 2 | `0921b57160df`  |
| 1598   | Layout 2 | `0921b57160df`  |
| 1594   | Layout 2 | `0921b57160df`  |
| 1590   | Layout 2 | `0921b57160df`  |
| 1587   | Layout 2 | `0921b57160df`  |
| 1584   | Layout 2 | `0921b57160df`  |
| 1579   | Layout 2 | `0921b57160df`  |
| 1572   | Layout 2 | `0921b57160df`  |
| 1565   | Layout 2 | `0921b57160df`  |
| 1559   | Layout 2 | `0921b57160df`  |
| 1554   | Layout 2 | `0921b57160df`  |
| 1547   | Layout 2 | `0921b57160df`  |
| 1537   | Layout 2 | `0921b57160df`  |
| 1529   | Layout 2 | `0921b57160df`  |
| 1524   | Layout 2 | `0921b57160df`  |
| 1519   | Layout 2 | `0921b57160df`  |
| 1509   | Layout 2 | `0921b57160df`  |
| 1506   | Layout 2 | `0921b57160df`  |
| 1504   | Layout 2 | `0921b57160df`  |
| 1500   | Layout 2 | `0921b57160df`  |
| 1493   | Layout 2 | `0921b57160df`  |
| 1489   | Layout 2 | `0921b57160df`  |
| 1485   | Layout 2 | `0921b57160df`  |
| 1481   | Layout 2 | `0921b57160df`  |
| 1474   | Layout 2 | `0921b57160df`  |
| 1466   | Layout 2 | `0921b57160df`  |
| 1462   | Layout 2 | `0921b57160df`  |
| 1459   | Layout 2 | `0921b57160df`  |
| 1453   | Layout 2 | `0921b57160df`  |
| 1450   | Layout 2 | `0921b57160df`  |
| 1445   | Layout 2 | `0921b57160df`  |
| 1439   | Layout 2 | `0921b57160df`  |
| 1433   | Layout 2 | `0921b57160df`  |
| 1430   | Layout 2 | `0921b57160df`  |
| 1426   | Layout 2 | `0921b57160df`  |
| 1421   | Layout 2 | `0921b57160df`  |
| 1417   | Layout 2 | `0921b57160df`  |
| 1416   | Layout 2 | `0921b57160df`  |
| 1409   | Layout 2 | `0921b57160df`  |
| 1405   | Layout 2 | `0921b57160df`  |
| 1401   | Layout 2 | `0921b57160df`  |
| 1396   | Layout 2 | `0921b57160df`  |
| 1391   | Layout 2 | `0921b57160df`  |
| 1390   | Layout 2 | `0921b57160df`  |
| 1386   | Layout 2 | `0921b57160df`  |
| 1381   | Layout 2 | `0921b57160df`  |
| 1379   | Layout 2 | `0921b57160df`  |
| 1372   | Layout 2 | `0921b57160df`  |
| 1366   | Layout 2 | `0921b57160df`  |
| 1364   | Layout 2 | `0921b57160df`  |
| 1363   | Layout 2 | `0921b57160df`  |
| 1360   | Layout 2 | `0921b57160df`  |
| 1358   | Layout 2 | `0921b57160df`  |
| 1355   | Layout 2 | `0921b57160df`  |
| 1351   | Layout 2 | `0921b57160df`  |
| 1348   | Layout 2 | `0921b57160df`  |
| 1346   | Layout 2 | `0921b57160df`  |
| 1341   | Layout 1 | `0921b57160df`  |
| 1340   | Layout 1 | `0921b57160df`  |
| 1338   | Layout 1 | `0921b57160df`  |
| 1335   | Layout 1 | `0921b57160df`  |
| 1333   | Layout 1 | `0921b57160df`  |
| 1329   | Layout 1 | `0921b57160df`  |
| 1327   | Layout 1 | `0921b57160df`  |
| 1324   | Layout 1 | `0921b57160df`  |
| 1321   | Layout 1 | `0921b57160df`  |
| 1319   | Layout 1 | `0921b57160df`  |
| 1318   | Layout 1 | `0921b57160df`  |
| 1316   | Layout 1 | `0921b57160df`  |
| 1313   | Layout 1 | `0921b57160df`  |
| 1311   | Layout 1 | `0921b57160df`  |
| 1309   | Layout 1 | `0921b57160df`  |
| 1304   | Layout 1 | `0921b57160df`  |
| 1292   | Layout 1 | `0921b57160df`  |
| 1286   | Layout 1 | `0921b57160df`  |
| 1280   | No file  | `0921b57160df`  |
| 1276   | No file  | `0921b57160df`  |
| 1267   | Layout 1 | `0921b57160df`  |
| 1261   | Layout 1 | `0921b57160df`  |
| 1256   | No file  | `0921b57160df`  |
| 1250   | No file  | `0921b57160df`  |
| 1246   | No file  | `0921b57160df`  |
| 1239   | No file  | `0921b57160df`  |
| 1230   | No file  | `0921b57160df`  |
| 1226   | No file  | `0921b57160df`  |
| 1220   | No file  | `0921b57160df`  |
| 1217   | No file  | `0921b57160df`  |
| 1211   | No file  | `0921b57160df`  |
| 1210   | No file  | `0921b57160df`  |
| 1208   | No file  | `0921b57160df`  |
| 1203   | No file  | `0921b57160df`  |
| 1197   | No file  | `0921b57160df`  |
| 1194   | No file  | `0921b57160df`  |
| 1192   | No file  | `0921b57160df`  |
| 1187   | No file  | `0921b57160df`  |
| 1183   | No file  | `0921b57160df`  |
| 1177   | No file  | `0921b57160df`  |
| 1173   | No file  | `0921b57160df`  |
| 1167   | No file  | `0921b57160df`  |
| 1164   | No file  | `0921b57160df`  |
| 1156   | No file  | `0921b57160df`  |
| 1149   | No file  | `0921b57160df`  |
| 1144   | No file  | `0921b57160df`  |
| 1137   | No file  | `0921b57160df`  |
| 1132   | No file  | `0921b57160df`  |
| 1127   | No file  | `0921b57160df`  |
| 1122   | No file  | `0921b57160df`  |
| 1118   | No file  | `0921b57160df`  |
| 1114   | No file  | `0921b57160df`  |
| 1109   | No file  | `0921b57160df`  |
| 1102   | No file  | `0921b57160df`  |
| 1096   | No file  | `0921b57160df`  |
| 1088   | No file  | `0921b57160df`  |
| 1081   | No file  | `0921b57160df`  |
| 1076   | No file  | `0921b57160df`  |
| 1069   | No file  | `0921b57160df`  |
| 1064   | No file  | `0921b57160df`  |
| 1058   | No file  | `0921b57160df`  |
| 1051   | No file  | `0921b57160df`  |
| 1044   | No file  | `0921b57160df`  |
| 1036   | No file  | `0921b57160df`  |
| 1026   | No file  | `0921b57160df`  |
| 1016   | No file  | `0921b57160df`  |
| 1009   | No file  | `0921b57160df`  |
| 1005   | No file  | `0921b57160df`  |
| 1000   | No file  | `0921b57160df`  |
| 998    | No file  | `0921b57160df`  |
| 990    | No file  | `0921b57160df`  |
| 979    | No file  | `0921b57160df`  |
| 972    | No file  | `0921b57160df`  |
| 963    | No file  | `0921b57160df`  |
| 955    | No file  | `0921b57160df`  |
| 946    | No file  | `0921b57160df`  |
| 938    | No file  | `0921b57160df`  |
| 927    | No file  | `0921b57160df`  |
| 911    | No file  | `0921b57160df`  |
| 904    | No file  | `0921b57160df`  |
| 899    | No file  | `0921b57160df`  |
| 894    | No file  | `0921b57160df`  |
| 885    | No file  | `0921b57160df`  |
| 879    | No file  | `0921b57160df`  |
| 872    | No file  | `0921b57160df`  |
| 864    | No file  | `0921b57160df`  |
| 855    | No file  | `0921b57160df`  |
| 853    | No file  | `0921b57160df`  |
| 845    | No file  | `0921b57160df`  |
| 837    | No file  | `0921b57160df`  |
| 829    | No file  | `0921b57160df`  |
| 822    | No file  | `0921b57160df`  |
| 814    | No file  | `0921b57160df`  |
| 805    | No file  | `0921b57160df`  |
| 794    | No file  | `0921b57160df`  |
| 787    | No file  | `0921b57160df`  |
| 780    | No file  | `0921b57160df`  |
| 771    | No file  | `0921b57160df`  |
| 760    | No file  | `0921b57160df`  |
| 748    | No file  | `0921b57160df`  |
| 741    | No file  | `0921b57160df`  |
| 736    | No file  | `0921b57160df`  |
| 731    | No file  | `0921b57160df`  |
| 723    | No file  | `0921b57160df`  |
| 711    | No file  | `0921b57160df`  |
| 707    | No file  | `0921b57160df`  |
| 697    | No file  | `0921b57160df`  |
| 689    | No file  | `0921b57160df`  |
| 683    | No file  | `0921b57160df`  |
| 678    | No file  | `0921b57160df`  |
| 670    | No file  | `0921b57160df`  |
| 661    | No file  | `0921b57160df`  |
| 656    | No file  | `0921b57160df`  |
| 652    | No file  | `0921b57160df`  |
| 643    | No file  | `0921b57160df`  |
| 637    | No file  | `0921b57160df`  |
| 630    | No file  | `0921b57160df`  |
| 627    | No file  | `0921b57160df`  |
| 621    | No file  | `0921b57160df`  |
| 617    | No file  | `0921b57160df`  |
| 615    | No file  | `0921b57160df`  |
| 606    | No file  | `0921b57160df`  |
| 599    | No file  | `0921b57160df`  |
| 592    | No file  | `0921b57160df`  |
| 586    | No file  | `0921b57160df`  |
| 577    | No file  | `0921b57160df`  |
| 569    | No file  | `0921b57160df`  |
| 561    | No file  | `0921b57160df`  |
| 554    | No file  | `0921b57160df`  |
| 542    | No file  | `0921b57160df`  |
| 532    | No file  | `0921b57160df`  |
| 531    | No file  | `0921b57160df`  |
| 526    | No file  | `0921b57160df`  |
| 521    | No file  | `0921b57160df`  |
| 517    | No file  | `0921b57160df`  |
| 510    | No file  | `0921b57160df`  |
| 508    | No file  | `0921b57160df`  |
| 504    | No file  | `0921b57160df`  |
| 497    | No file  | `0921b57160df`  |
| 491    | No file  | `0921b57160df`  |
| 485    | No file  | `0921b57160df`  |
| 478    | No file  | `0921b57160df`  |
| 472    | No file  | `0921b57160df`  |
| 466    | No file  | `0921b57160df`  |
| 457    | No file  | `0921b57160df`  |
| 452    | No file  | `0921b57160df`  |
| 449    | No file  | `0921b57160df`  |
| 435    | No file  | `0921b57160df`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                               |
| ---------------------- | -------- | -------------------------------------------------- |
| `petgradeoffset.dbss`  | Required | `(species,variant) → (data_offset, data_size)` lookup |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type          | Field   | Notes                                                          |
| ------- | ------------- | ------- | -------------------------------------------------------------- |
| `+0x00` | u32           | count   | Number of records (observed: 203 before 2026-09-27, 282 after) |
| `+0x04` | Record[count] | records | See Record                                                     |

### Record (12 bytes)

| Offset  | Type | Field   | Notes                                                              |
| ------- | ---- | ------- | ------------------------------------------------------------------ |
| `+0x00` | u32  | key     | `species * 0x100 + variant`                                        |
| `+0x04` | u32  | key_dup | Copy of `key`. The offset row points here                          |
| `+0x08` | u32  | grade   | Pet grade for this (species, variant): 1 Classic, 2 Rare, 3 Premium, 4 Event, 5 Special, see In-Game Checks |

### `petgradeoffset.dbss`

Provides O(1) lookup by (species, variant) key, one entry per main-file record.

| Offset  | Type              | Field | Notes                            |
| ------- | ----------------- | ----- | -------------------------------- |
| `+0x00` | u32               | count | Must equal `petgrade.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                   |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                              |
| ------- | ---- | ----------- | ------------------------------------------------------------------ |
| `+0x00` | u32  | key         | `species * 0x100 + variant`                                        |
| `+0x04` | u32  | data_offset | Absolute byte offset in `petgrade.dbss` past the 4-byte key prefix |
| `+0x08` | u32  | data_size   | Always 8 (= record size minus the 4-byte key prefix)               |

`record_start = data_offset - 4` gives the position of the full 12-byte record in the main file.

Earlier versions of this doc read each u32 key as a u16 and a zero u16
(`unknown_02`, `unknown_06`). The loader of client 1784 builds one u32,
`species * 0x100 + variant`. Its upper half is `0` because every species is
below 256.

## Layout 1

Clients 1261 to 1341 store the key once. The offset rows point at it.

### Record (8 bytes)

| Offset  | Type | Field | Notes |
| ------- | ---- | ----- | ----- |
| `+0x00` | u32  | key   |       |
| `+0x04` | u32  | grade |       |

## Joining with pet.dbss

To enrich a `pet.dbss` record with its `grade`:

```python
lookup_key = (species << 8) | variant  # both from pet.dbss record
grade = grade_map.get((species, variant), None)
```

where `grade_map` is built from `petgradeoffset.dbss` as `{(species, variant): grade}`.

## Notes

- Before the 2026-09-27 client update: 203 (species, variant) pairs for 1,782 pet records, about 8.8 records per pair across pet tiers. After it: 282 pairs for 2,009 pet records; all 79 new pairs have grade 2.
- `grade` observed range: 1–6. Values 1–5 map to Classic, Rare, Premium, Event, Special: the order of `_gradeStrConfig` in `panel_window_petfusion_all.luac` (`LUA_PETCOMPOSE_SAME_GRADETYPE_CLASSIC_TITLE`, `_LIMITED_` shown as "RARE", `_PREMIUM_`, `_EVENT_`, `_SPECIAL_`). Grade 4 is Kuku, Young Rauno, Young Fogan and Young Pomi. Value 6 remains unconfirmed.
- Record order in the main file differs from offset file order (the offset file is an arbitrary-order index, not sequential).
- The key is the lower half of the pet [fusion key](pet_dbss.md#fusion-key), without the tier.

## In-Game Checks

### Grade Value 6

Needs item (all):

- [[Pet] Pit-A-Pat Mole](https://bdocodex.com/us/item/47983/)
- [[Pet] Young Crimson Dragon](https://bdocodex.com/us/item/18480/)

Values 1 to 5 map to the five fusion window grade titles, but the Lua lists no sixth title, and only the 5 Mole records carry value 6. They are the Pit-A-Pat Mole (item 47983, pets 55749 to 55752 and 56594). bdocodex (2026-10-07) shows the Pit-A-Pat Mole as Type: Special. The pet type on bdocodex follows this field, since bdocodex shows Young Rauno (grade 4) as Event and Young Crimson Dragon (grade 5) as Special, but bdocodex could map 6 to Special by its own fallback. Its item page also says the Mole "can only be Exchanged with pets of the same kind", a line the Young Crimson Dragon page does not carry.

Put the Pit-A-Pat Mole in the pet exchange window and read the grade title, then try to add the Young Crimson Dragon. A Special title and an accepted Dragon mean 6 is a second Special value. No title, or a window that takes only other Moles, means 6 is a grade of its own that the fusion window has no title for.
