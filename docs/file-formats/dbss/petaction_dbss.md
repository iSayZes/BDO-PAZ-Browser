# `petaction.dbss` Format

## Purpose

Defines pet action records keyed by action ID. Each record stores the Korean action name and a UTF-16 icon path for a pet command/reaction such as Like, Feed, Angry, Sleepy, Jump, Sit, Play, Bark, or Dislike. Companion `petactionoffset.dbss` provides the record count and keyed offsets.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records          | Row bytes                  |
| ------ | -------------- | ---------------------- | ----- | ---------------- | -------------------------- |
| 3      | 1346 and later | `petaction.dbss`       | 1,498 | 10 Record        | 146 to 154, 150 on average |
| 3      | 1346 and later | `petactionoffset.dbss` | 124   | 10 Offset Record | 12                         |
| 2      | 1286 to 1341   | `petaction.dbss`       | 1,502 | 10 Record        | 146 to 154, 150 on average |
| 2      | 1286 to 1341   | `petactionoffset.dbss` | 124   | 10 Offset Record | 12                         |
| 1      | 1261 to 1267   | `petaction.dbss`       | 1,462 | 10 Record        | 142 to 150, 146 on average |
| 1      | 1261 to 1267   | `petactionoffset.dbss` | 124   | 10 Offset Record | 12                         |

| Layout | File                   | Known            | Unknown     |
| ------ | ---------------------- | ---------------- | ----------- |
| 3      | `petaction.dbss`       | 1,458 B (97.3%)  | 40 B (2.7%) |
| 3      | `petactionoffset.dbss` | 124 B (100.0%)   | 0 B (0.0%)  |
| 2      | `petaction.dbss`       | 1,462 B (97.3%)  | 40 B (2.7%) |
| 2      | `petactionoffset.dbss` | 124 B (100.0%)   | 0 B (0.0%)  |
| 1      | `petaction.dbss`       | 1,462 B (100.0%) | 0 B (0.0%)  |
| 1      | `petactionoffset.dbss` | 124 B (100.0%)   | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `556ff3482306`  |
| 3561   | Layout 3 | `556ff3482306`  |
| 3537   | Layout 3 | `556ff3482306`  |
| 3483   | Layout 3 | `556ff3482306`  |
| 3482   | Layout 3 | `556ff3482306`  |
| 3474   | Layout 3 | `556ff3482306`  |
| 3473   | Layout 3 | `556ff3482306`  |
| 3464   | Layout 3 | `556ff3482306`  |
| 3458   | Layout 3 | `556ff3482306`  |
| 3454   | Layout 3 | `556ff3482306`  |
| 3444   | Layout 3 | `556ff3482306`  |
| 3435   | Layout 3 | `556ff3482306`  |
| 3426   | Layout 3 | `556ff3482306`  |
| 3418   | Layout 3 | `556ff3482306`  |
| 3412   | Layout 3 | `556ff3482306`  |
| 3402   | Layout 3 | `556ff3482306`  |
| 3396   | Layout 3 | `556ff3482306`  |
| 3387   | Layout 3 | `556ff3482306`  |
| 3381   | Layout 3 | `556ff3482306`  |
| 3373   | Layout 3 | `556ff3482306`  |
| 3364   | Layout 3 | `556ff3482306`  |
| 3356   | Layout 3 | `556ff3482306`  |
| 3349   | Layout 3 | `556ff3482306`  |
| 3342   | Layout 3 | `556ff3482306`  |
| 3335   | Layout 3 | `556ff3482306`  |
| 3326   | Layout 3 | `556ff3482306`  |
| 3321   | Layout 3 | `556ff3482306`  |
| 3314   | Layout 3 | `556ff3482306`  |
| 3303   | Layout 3 | `556ff3482306`  |
| 3302   | Layout 3 | `556ff3482306`  |
| 3293   | Layout 3 | `556ff3482306`  |
| 3283   | Layout 3 | `556ff3482306`  |
| 3275   | Layout 3 | `556ff3482306`  |
| 3267   | Layout 3 | `556ff3482306`  |
| 3258   | Layout 3 | `556ff3482306`  |
| 3251   | Layout 3 | `556ff3482306`  |
| 3242   | Layout 3 | `556ff3482306`  |
| 3235   | Layout 3 | `556ff3482306`  |
| 3229   | Layout 3 | `556ff3482306`  |
| 3212   | Layout 3 | `556ff3482306`  |
| 3203   | Layout 3 | `556ff3482306`  |
| 3193   | Layout 3 | `556ff3482306`  |
| 3186   | Layout 3 | `556ff3482306`  |
| 3177   | Layout 3 | `556ff3482306`  |
| 3169   | Layout 3 | `556ff3482306`  |
| 3158   | Layout 3 | `556ff3482306`  |
| 3151   | Layout 3 | `556ff3482306`  |
| 3144   | Layout 3 | `556ff3482306`  |
| 3133   | Layout 3 | `556ff3482306`  |
| 3125   | Layout 3 | `556ff3482306`  |
| 3118   | Layout 3 | `556ff3482306`  |
| 3111   | Layout 3 | `556ff3482306`  |
| 3103   | Layout 3 | `556ff3482306`  |
| 3095   | Layout 3 | `556ff3482306`  |
| 3086   | Layout 3 | `556ff3482306`  |
| 3072   | Layout 3 | `556ff3482306`  |
| 3062   | Layout 3 | `556ff3482306`  |
| 3052   | Layout 3 | `556ff3482306`  |
| 3045   | Layout 3 | `556ff3482306`  |
| 3037   | Layout 3 | `556ff3482306`  |
| 3030   | Layout 3 | `556ff3482306`  |
| 3021   | Layout 3 | `556ff3482306`  |
| 3012   | Layout 3 | `556ff3482306`  |
| 3002   | Layout 3 | `556ff3482306`  |
| 2995   | Layout 3 | `556ff3482306`  |
| 2987   | Layout 3 | `556ff3482306`  |
| 2978   | Layout 3 | `556ff3482306`  |
| 2970   | Layout 3 | `556ff3482306`  |
| 2959   | Layout 3 | `556ff3482306`  |
| 2951   | Layout 3 | `556ff3482306`  |
| 2942   | Layout 3 | `556ff3482306`  |
| 2935   | Layout 3 | `556ff3482306`  |
| 2932   | Layout 3 | `556ff3482306`  |
| 2923   | Layout 3 | `556ff3482306`  |
| 2919   | Layout 3 | `556ff3482306`  |
| 2907   | Layout 3 | `556ff3482306`  |
| 2900   | Layout 3 | `556ff3482306`  |
| 2891   | Layout 3 | `556ff3482306`  |
| 2882   | Layout 3 | `556ff3482306`  |
| 2872   | Layout 3 | `556ff3482306`  |
| 2863   | Layout 3 | `556ff3482306`  |
| 2855   | Layout 3 | `556ff3482306`  |
| 2849   | Layout 3 | `556ff3482306`  |
| 2844   | Layout 3 | `556ff3482306`  |
| 2834   | Layout 3 | `556ff3482306`  |
| 2825   | Layout 3 | `556ff3482306`  |
| 2819   | Layout 3 | `556ff3482306`  |
| 2811   | Layout 3 | `556ff3482306`  |
| 2803   | Layout 3 | `556ff3482306`  |
| 2794   | Layout 3 | `556ff3482306`  |
| 2783   | Layout 3 | `556ff3482306`  |
| 2774   | Layout 3 | `556ff3482306`  |
| 2765   | Layout 3 | `556ff3482306`  |
| 2756   | Layout 3 | `556ff3482306`  |
| 2750   | Layout 3 | `556ff3482306`  |
| 2743   | Layout 3 | `556ff3482306`  |
| 2736   | Layout 3 | `556ff3482306`  |
| 2726   | Layout 3 | `556ff3482306`  |
| 2717   | Layout 3 | `556ff3482306`  |
| 2709   | Layout 3 | `556ff3482306`  |
| 2703   | Layout 3 | `556ff3482306`  |
| 2695   | Layout 3 | `556ff3482306`  |
| 2684   | Layout 3 | `556ff3482306`  |
| 2672   | Layout 3 | `556ff3482306`  |
| 2665   | Layout 3 | `556ff3482306`  |
| 2657   | Layout 3 | `556ff3482306`  |
| 2649   | Layout 3 | `556ff3482306`  |
| 2644   | Layout 3 | `556ff3482306`  |
| 2637   | Layout 3 | `556ff3482306`  |
| 2629   | Layout 3 | `556ff3482306`  |
| 2619   | Layout 3 | `556ff3482306`  |
| 2612   | Layout 3 | `556ff3482306`  |
| 2606   | Layout 3 | `556ff3482306`  |
| 2602   | Layout 3 | `556ff3482306`  |
| 2601   | Layout 3 | `556ff3482306`  |
| 2592   | Layout 3 | `556ff3482306`  |
| 2583   | Layout 3 | `556ff3482306`  |
| 2575   | Layout 3 | `556ff3482306`  |
| 2567   | Layout 3 | `556ff3482306`  |
| 2560   | Layout 3 | `556ff3482306`  |
| 2553   | Layout 3 | `556ff3482306`  |
| 2545   | Layout 3 | `556ff3482306`  |
| 2538   | Layout 3 | `556ff3482306`  |
| 2529   | Layout 3 | `556ff3482306`  |
| 2519   | Layout 3 | `556ff3482306`  |
| 2513   | Layout 3 | `556ff3482306`  |
| 2510   | Layout 3 | `556ff3482306`  |
| 2507   | Layout 3 | `556ff3482306`  |
| 2503   | Layout 3 | `556ff3482306`  |
| 2498   | Layout 3 | `556ff3482306`  |
| 2492   | Layout 3 | `556ff3482306`  |
| 2487   | Layout 3 | `556ff3482306`  |
| 2480   | Layout 3 | `556ff3482306`  |
| 2474   | Layout 3 | `556ff3482306`  |
| 2468   | Layout 3 | `556ff3482306`  |
| 2460   | Layout 3 | `556ff3482306`  |
| 2453   | Layout 3 | `556ff3482306`  |
| 2444   | Layout 3 | `556ff3482306`  |
| 2438   | Layout 3 | `556ff3482306`  |
| 2434   | Layout 3 | `556ff3482306`  |
| 2429   | Layout 3 | `556ff3482306`  |
| 2421   | Layout 3 | `556ff3482306`  |
| 2414   | Layout 3 | `556ff3482306`  |
| 2407   | Layout 3 | `556ff3482306`  |
| 2401   | Layout 3 | `556ff3482306`  |
| 2397   | Layout 3 | `556ff3482306`  |
| 2393   | Layout 3 | `556ff3482306`  |
| 2384   | Layout 3 | `556ff3482306`  |
| 2378   | Layout 3 | `556ff3482306`  |
| 2372   | Layout 3 | `556ff3482306`  |
| 2358   | Layout 3 | `556ff3482306`  |
| 2352   | Layout 3 | `556ff3482306`  |
| 2347   | Layout 3 | `556ff3482306`  |
| 2343   | Layout 3 | `556ff3482306`  |
| 2335   | Layout 3 | `556ff3482306`  |
| 2327   | Layout 3 | `556ff3482306`  |
| 2324   | Layout 3 | `556ff3482306`  |
| 2319   | Layout 3 | `556ff3482306`  |
| 2313   | Layout 3 | `556ff3482306`  |
| 2308   | Layout 3 | `556ff3482306`  |
| 2302   | Layout 3 | `556ff3482306`  |
| 2295   | Layout 3 | `556ff3482306`  |
| 2290   | Layout 3 | `556ff3482306`  |
| 2284   | Layout 3 | `556ff3482306`  |
| 2276   | Layout 3 | `556ff3482306`  |
| 2269   | Layout 3 | `556ff3482306`  |
| 2259   | Layout 3 | `556ff3482306`  |
| 2250   | Layout 3 | `556ff3482306`  |
| 2243   | Layout 3 | `556ff3482306`  |
| 2235   | Layout 3 | `556ff3482306`  |
| 2229   | Layout 3 | `556ff3482306`  |
| 2224   | Layout 3 | `556ff3482306`  |
| 2218   | Layout 3 | `556ff3482306`  |
| 2215   | Layout 3 | `556ff3482306`  |
| 2207   | Layout 3 | `556ff3482306`  |
| 2203   | Layout 3 | `556ff3482306`  |
| 2196   | Layout 3 | `556ff3482306`  |
| 2192   | Layout 3 | `556ff3482306`  |
| 2189   | Layout 3 | `556ff3482306`  |
| 2183   | Layout 3 | `556ff3482306`  |
| 2179   | Layout 3 | `556ff3482306`  |
| 2171   | Layout 3 | `556ff3482306`  |
| 2163   | Layout 3 | `556ff3482306`  |
| 2156   | Layout 3 | `556ff3482306`  |
| 2151   | Layout 3 | `556ff3482306`  |
| 2147   | Layout 3 | `556ff3482306`  |
| 2142   | Layout 3 | `556ff3482306`  |
| 2138   | Layout 3 | `556ff3482306`  |
| 2134   | Layout 3 | `556ff3482306`  |
| 2130   | Layout 3 | `556ff3482306`  |
| 2122   | Layout 3 | `556ff3482306`  |
| 2107   | Layout 3 | `556ff3482306`  |
| 2098   | Layout 3 | `556ff3482306`  |
| 2089   | Layout 3 | `556ff3482306`  |
| 2081   | Layout 3 | `556ff3482306`  |
| 2073   | Layout 3 | `556ff3482306`  |
| 2067   | Layout 3 | `556ff3482306`  |
| 2063   | Layout 3 | `556ff3482306`  |
| 2059   | Layout 3 | `556ff3482306`  |
| 2052   | Layout 3 | `556ff3482306`  |
| 2044   | Layout 3 | `556ff3482306`  |
| 2039   | Layout 3 | `556ff3482306`  |
| 2032   | Layout 3 | `556ff3482306`  |
| 2025   | Layout 3 | `556ff3482306`  |
| 2011   | Layout 3 | `556ff3482306`  |
| 2005   | Layout 3 | `556ff3482306`  |
| 2000   | Layout 3 | `556ff3482306`  |
| 1996   | Layout 3 | `556ff3482306`  |
| 1991   | Layout 3 | `556ff3482306`  |
| 1985   | Layout 3 | `556ff3482306`  |
| 1980   | Layout 3 | `556ff3482306`  |
| 1969   | Layout 3 | `556ff3482306`  |
| 1964   | Layout 3 | `556ff3482306`  |
| 1958   | Layout 3 | `556ff3482306`  |
| 1950   | Layout 3 | `556ff3482306`  |
| 1945   | Layout 3 | `556ff3482306`  |
| 1937   | Layout 3 | `556ff3482306`  |
| 1933   | Layout 3 | `556ff3482306`  |
| 1927   | Layout 3 | `556ff3482306`  |
| 1921   | Layout 3 | `556ff3482306`  |
| 1914   | Layout 3 | `556ff3482306`  |
| 1908   | Layout 3 | `556ff3482306`  |
| 1897   | Layout 3 | `556ff3482306`  |
| 1892   | Layout 3 | `556ff3482306`  |
| 1886   | Layout 3 | `556ff3482306`  |
| 1881   | Layout 3 | `556ff3482306`  |
| 1871   | Layout 3 | `556ff3482306`  |
| 1866   | Layout 3 | `556ff3482306`  |
| 1862   | Layout 3 | `556ff3482306`  |
| 1854   | Layout 3 | `556ff3482306`  |
| 1846   | Layout 3 | `556ff3482306`  |
| 1838   | Layout 3 | `556ff3482306`  |
| 1832   | Layout 3 | `556ff3482306`  |
| 1826   | Layout 3 | `556ff3482306`  |
| 1822   | Layout 3 | `556ff3482306`  |
| 1818   | Layout 3 | `556ff3482306`  |
| 1804   | Layout 3 | `556ff3482306`  |
| 1794   | Layout 3 | `556ff3482306`  |
| 1790   | Layout 3 | `556ff3482306`  |
| 1784   | Layout 3 | `556ff3482306`  |
| 1774   | Layout 3 | `556ff3482306`  |
| 1771   | Layout 3 | `556ff3482306`  |
| 1762   | Layout 3 | `556ff3482306`  |
| 1759   | Layout 3 | `556ff3482306`  |
| 1754   | Layout 3 | `556ff3482306`  |
| 1749   | Layout 3 | `556ff3482306`  |
| 1743   | Layout 3 | `556ff3482306`  |
| 1737   | Layout 3 | `556ff3482306`  |
| 1731   | Layout 3 | `556ff3482306`  |
| 1725   | Layout 3 | `556ff3482306`  |
| 1717   | Layout 3 | `556ff3482306`  |
| 1710   | Layout 3 | `556ff3482306`  |
| 1704   | Layout 3 | `556ff3482306`  |
| 1698   | Layout 3 | `556ff3482306`  |
| 1690   | Layout 3 | `556ff3482306`  |
| 1685   | Layout 3 | `556ff3482306`  |
| 1680   | Layout 3 | `556ff3482306`  |
| 1674   | Layout 3 | `556ff3482306`  |
| 1668   | Layout 3 | `556ff3482306`  |
| 1659   | Layout 3 | `556ff3482306`  |
| 1649   | Layout 3 | `556ff3482306`  |
| 1642   | Layout 3 | `556ff3482306`  |
| 1636   | Layout 3 | `556ff3482306`  |
| 1628   | Layout 3 | `556ff3482306`  |
| 1622   | Layout 3 | `556ff3482306`  |
| 1614   | Layout 3 | `556ff3482306`  |
| 1608   | Layout 3 | `556ff3482306`  |
| 1602   | Layout 3 | `556ff3482306`  |
| 1598   | Layout 3 | `556ff3482306`  |
| 1594   | Layout 3 | `556ff3482306`  |
| 1590   | Layout 3 | `556ff3482306`  |
| 1587   | Layout 3 | `556ff3482306`  |
| 1584   | Layout 3 | `556ff3482306`  |
| 1579   | Layout 3 | `556ff3482306`  |
| 1572   | Layout 3 | `556ff3482306`  |
| 1565   | Layout 3 | `556ff3482306`  |
| 1559   | Layout 3 | `556ff3482306`  |
| 1554   | Layout 3 | `556ff3482306`  |
| 1547   | Layout 3 | `556ff3482306`  |
| 1537   | Layout 3 | `556ff3482306`  |
| 1529   | Layout 3 | `556ff3482306`  |
| 1524   | Layout 3 | `556ff3482306`  |
| 1519   | Layout 3 | `556ff3482306`  |
| 1509   | Layout 3 | `556ff3482306`  |
| 1506   | Layout 3 | `556ff3482306`  |
| 1504   | Layout 3 | `556ff3482306`  |
| 1500   | Layout 3 | `556ff3482306`  |
| 1493   | Layout 3 | `556ff3482306`  |
| 1489   | Layout 3 | `556ff3482306`  |
| 1485   | Layout 3 | `556ff3482306`  |
| 1481   | Layout 3 | `556ff3482306`  |
| 1474   | Layout 3 | `556ff3482306`  |
| 1466   | Layout 3 | `556ff3482306`  |
| 1462   | Layout 3 | `556ff3482306`  |
| 1459   | Layout 3 | `556ff3482306`  |
| 1453   | Layout 3 | `556ff3482306`  |
| 1450   | Layout 3 | `556ff3482306`  |
| 1445   | Layout 3 | `556ff3482306`  |
| 1439   | Layout 3 | `556ff3482306`  |
| 1433   | Layout 3 | `556ff3482306`  |
| 1430   | Layout 3 | `556ff3482306`  |
| 1426   | Layout 3 | `556ff3482306`  |
| 1421   | Layout 3 | `556ff3482306`  |
| 1417   | Layout 3 | `556ff3482306`  |
| 1416   | Layout 3 | `556ff3482306`  |
| 1409   | Layout 3 | `556ff3482306`  |
| 1405   | Layout 3 | `556ff3482306`  |
| 1401   | Layout 3 | `556ff3482306`  |
| 1396   | Layout 3 | `556ff3482306`  |
| 1391   | Layout 3 | `556ff3482306`  |
| 1390   | Layout 3 | `556ff3482306`  |
| 1386   | Layout 3 | `556ff3482306`  |
| 1381   | Layout 3 | `556ff3482306`  |
| 1379   | Layout 3 | `556ff3482306`  |
| 1372   | Layout 3 | `556ff3482306`  |
| 1366   | Layout 3 | `556ff3482306`  |
| 1364   | Layout 3 | `556ff3482306`  |
| 1363   | Layout 3 | `556ff3482306`  |
| 1360   | Layout 3 | `556ff3482306`  |
| 1358   | Layout 3 | `556ff3482306`  |
| 1355   | Layout 3 | `556ff3482306`  |
| 1351   | Layout 3 | `556ff3482306`  |
| 1348   | Layout 3 | `556ff3482306`  |
| 1346   | Layout 3 | `556ff3482306`  |
| 1341   | Layout 2 | `556ff3482306`  |
| 1340   | Layout 2 | `556ff3482306`  |
| 1338   | Layout 2 | `556ff3482306`  |
| 1335   | Layout 2 | `556ff3482306`  |
| 1333   | Layout 2 | `556ff3482306`  |
| 1329   | Layout 2 | `556ff3482306`  |
| 1327   | Layout 2 | `556ff3482306`  |
| 1324   | Layout 2 | `556ff3482306`  |
| 1321   | Layout 2 | `556ff3482306`  |
| 1319   | Layout 2 | `556ff3482306`  |
| 1318   | Layout 2 | `556ff3482306`  |
| 1316   | Layout 2 | `556ff3482306`  |
| 1313   | Layout 2 | `556ff3482306`  |
| 1311   | Layout 2 | `556ff3482306`  |
| 1309   | Layout 2 | `556ff3482306`  |
| 1304   | Layout 2 | `556ff3482306`  |
| 1292   | Layout 2 | `556ff3482306`  |
| 1286   | Layout 2 | `556ff3482306`  |
| 1280   | No file  | `556ff3482306`  |
| 1276   | No file  | `556ff3482306`  |
| 1267   | Layout 1 | `556ff3482306`  |
| 1261   | Layout 1 | `556ff3482306`  |
| 1256   | No file  | `556ff3482306`  |
| 1250   | No file  | `556ff3482306`  |
| 1246   | No file  | `556ff3482306`  |
| 1239   | No file  | `556ff3482306`  |
| 1230   | No file  | `556ff3482306`  |
| 1226   | No file  | `556ff3482306`  |
| 1220   | No file  | `556ff3482306`  |
| 1217   | No file  | `556ff3482306`  |
| 1211   | No file  | `556ff3482306`  |
| 1210   | No file  | `556ff3482306`  |
| 1208   | No file  | `556ff3482306`  |
| 1203   | No file  | `556ff3482306`  |
| 1197   | No file  | `556ff3482306`  |
| 1194   | No file  | `556ff3482306`  |
| 1192   | No file  | `556ff3482306`  |
| 1187   | No file  | `556ff3482306`  |
| 1183   | No file  | `556ff3482306`  |
| 1177   | No file  | `556ff3482306`  |
| 1173   | No file  | `556ff3482306`  |
| 1167   | No file  | `556ff3482306`  |
| 1164   | No file  | `556ff3482306`  |
| 1156   | No file  | `556ff3482306`  |
| 1149   | No file  | `556ff3482306`  |
| 1144   | No file  | `556ff3482306`  |
| 1137   | No file  | `556ff3482306`  |
| 1132   | No file  | `556ff3482306`  |
| 1127   | No file  | `556ff3482306`  |
| 1122   | No file  | `556ff3482306`  |
| 1118   | No file  | `556ff3482306`  |
| 1114   | No file  | `556ff3482306`  |
| 1109   | No file  | `556ff3482306`  |
| 1102   | No file  | `556ff3482306`  |
| 1096   | No file  | `556ff3482306`  |
| 1088   | No file  | `556ff3482306`  |
| 1081   | No file  | `556ff3482306`  |
| 1076   | No file  | `556ff3482306`  |
| 1069   | No file  | `556ff3482306`  |
| 1064   | No file  | `556ff3482306`  |
| 1058   | No file  | `556ff3482306`  |
| 1051   | No file  | `556ff3482306`  |
| 1044   | No file  | `556ff3482306`  |
| 1036   | No file  | `556ff3482306`  |
| 1026   | No file  | `556ff3482306`  |
| 1016   | No file  | `556ff3482306`  |
| 1009   | No file  | `556ff3482306`  |
| 1005   | No file  | `556ff3482306`  |
| 1000   | No file  | `556ff3482306`  |
| 998    | No file  | `556ff3482306`  |
| 990    | No file  | `556ff3482306`  |
| 979    | No file  | `556ff3482306`  |
| 972    | No file  | `556ff3482306`  |
| 963    | No file  | `556ff3482306`  |
| 955    | No file  | `556ff3482306`  |
| 946    | No file  | `556ff3482306`  |
| 938    | No file  | `556ff3482306`  |
| 927    | No file  | `556ff3482306`  |
| 911    | No file  | `556ff3482306`  |
| 904    | No file  | `556ff3482306`  |
| 899    | No file  | `556ff3482306`  |
| 894    | No file  | `556ff3482306`  |
| 885    | No file  | `556ff3482306`  |
| 879    | No file  | `556ff3482306`  |
| 872    | No file  | `556ff3482306`  |
| 864    | No file  | `556ff3482306`  |
| 855    | No file  | `556ff3482306`  |
| 853    | No file  | `556ff3482306`  |
| 845    | No file  | `556ff3482306`  |
| 837    | No file  | `556ff3482306`  |
| 829    | No file  | `556ff3482306`  |
| 822    | No file  | `556ff3482306`  |
| 814    | No file  | `556ff3482306`  |
| 805    | No file  | `556ff3482306`  |
| 794    | No file  | `556ff3482306`  |
| 787    | No file  | `556ff3482306`  |
| 780    | No file  | `556ff3482306`  |
| 771    | No file  | `556ff3482306`  |
| 760    | No file  | `556ff3482306`  |
| 748    | No file  | `556ff3482306`  |
| 741    | No file  | `556ff3482306`  |
| 736    | No file  | `556ff3482306`  |
| 731    | No file  | `556ff3482306`  |
| 723    | No file  | `556ff3482306`  |
| 711    | No file  | `556ff3482306`  |
| 707    | No file  | `556ff3482306`  |
| 697    | No file  | `556ff3482306`  |
| 689    | No file  | `556ff3482306`  |
| 683    | No file  | `556ff3482306`  |
| 678    | No file  | `556ff3482306`  |
| 670    | No file  | `556ff3482306`  |
| 661    | No file  | `556ff3482306`  |
| 656    | No file  | `556ff3482306`  |
| 652    | No file  | `556ff3482306`  |
| 643    | No file  | `556ff3482306`  |
| 637    | No file  | `556ff3482306`  |
| 630    | No file  | `556ff3482306`  |
| 627    | No file  | `556ff3482306`  |
| 621    | No file  | `556ff3482306`  |
| 617    | No file  | `556ff3482306`  |
| 615    | No file  | `556ff3482306`  |
| 606    | No file  | `556ff3482306`  |
| 599    | No file  | `556ff3482306`  |
| 592    | No file  | `556ff3482306`  |
| 586    | No file  | `556ff3482306`  |
| 577    | No file  | `556ff3482306`  |
| 569    | No file  | `556ff3482306`  |
| 561    | No file  | `556ff3482306`  |
| 554    | No file  | `556ff3482306`  |
| 542    | No file  | `556ff3482306`  |
| 532    | No file  | `556ff3482306`  |
| 531    | No file  | `556ff3482306`  |
| 526    | No file  | `556ff3482306`  |
| 521    | No file  | `556ff3482306`  |
| 517    | No file  | `556ff3482306`  |
| 510    | No file  | `556ff3482306`  |
| 508    | No file  | `556ff3482306`  |
| 504    | No file  | `556ff3482306`  |
| 497    | No file  | `556ff3482306`  |
| 491    | No file  | `556ff3482306`  |
| 485    | No file  | `556ff3482306`  |
| 478    | No file  | `556ff3482306`  |
| 472    | No file  | `556ff3482306`  |
| 466    | No file  | `556ff3482306`  |
| 457    | No file  | `556ff3482306`  |
| 452    | No file  | `556ff3482306`  |
| 449    | No file  | `556ff3482306`  |
| 435    | No file  | `556ff3482306`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                               |
| ---------------------- | -------- | -------------------------------------------------- |
| `petactionoffset.dbss` | Required | `action_id -> (record_offset, record_size)` lookup |
| `languagedata_en.loc`  | Optional | English action names via LOC type 19               |

All multi-byte values are little-endian.

## Layout 3

### File Layout

`petaction.dbss` has no standalone header or record count. Records start at byte `0x0000`; use `petactionoffset.dbss` to enumerate them.

| Offset  | Type          | Field   | Notes                                         |
| ------- | ------------- | ------- | --------------------------------------------- |
| `+0x00` | Record[..end] | records | Variable-size record stream; observed 10 rows |

### Record (variable: 44 bytes + texts)

All four strings are of variable size, two of them empty today. Records are 146 to 154 bytes on client 3561. Offsets are relative to `record_offset` from `petactionoffset.dbss`.

| Offset           | Type  | Field              | Notes                                                              |
| ---------------- | ----- | ------------------ | ------------------------------------------------------------------ |
| `+0x00`          | u32   | action_id          | Primary key, matches the offset-table key                          |
| `+0x04`          | str8  | action             | Action name, empty on every record                                 |
| `action+0x00`    | u32   | action_hash        | Hash of `action`: `0xDEBA1DCD`, the hash of an empty text, see Notes |
| `action+0x04`    | str16 | name_kr            | Korean action name                                                 |
| `name_kr+0x00`   | str16 | icon_path          | Icon path; no null terminator                                      |
| `icon_path+0x00` | str16 | desc_kr            | Description, empty on every record                                 |
| `desc_kr+0x00`   | u32   | unknown_desc_kr_00 | `0` on every record, no column of the sheet and no use found       |

The strings use the u64 length prefix read by `read_prefixed_at` in `_common/prefixed_string.py`.

Earlier versions of this doc read the `name_kr` length as a u32 `action_group` (2, or 4 for action 7) and the name's UTF-16 code units as one or two `icon_hash` values (`0xC068AE30` is `기쁨` read as a u32). That is why action 7, whose name `웅크리기` has four characters, looked like an "extended hash record". The length of `action` was read as `unknown_04` and `unknown_08`, `action_hash` as `magic`, and `desc_kr` with the last u32 as 12 zero bytes.

### `petactionoffset.dbss`

Provides keyed lookup into `petaction.dbss` and supplies the record count.

| Offset  | Type                 | Field   | Notes                         |
| ------- | -------------------- | ------- | ----------------------------- |
| `+0x00` | u32                  | count   | Number of action records (10) |
| `+0x04` | Offset Record[count] | records | See Offset Record             |

### Offset Record (12 bytes)

| Offset  | Type | Field         | Notes                                    |
| ------- | ---- | ------------- | ---------------------------------------- |
| `+0x00` | u32  | action_id     | Key for the action/icon record           |
| `+0x04` | u32  | record_offset | Absolute byte offset in `petaction.dbss` |
| `+0x08` | u32  | record_size   | Size of the record in bytes              |

## Layout 2

Clients 1286 to 1341 put a record count in front of the records.

### File Layout

| Offset  | Type          | Field   | Notes |
| ------- | ------------- | ------- | ----- |
| `+0x00` | u32           | count   |       |
| `+0x04` | Record[count] | records |       |

## Layout 1

Clients 1261 and 1267 end the record after `desc_kr`.

### Record (variable: 40 bytes + texts)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | u32   | action_id   |       |
| `+0x04`          | str8  | action      |       |
| `action+0x00`    | u32   | action_hash |       |
| `action+0x04`    | str16 | name_kr     |       |
| `name_kr+0x00`   | str16 | icon_path   |       |
| `icon_path+0x00` | str16 | desc_kr     |       |

## Observed Records

| Action ID | LOC Name | Korean Name | Icon Name | Icon Path                                               |
| --------- | -------- | ----------- | --------- | ------------------------------------------------------- |
| 0         | Joy      | 기쁨        | Like      | `New_Icon/08_Servant_Skill/02_Pet/Action_0_Like.dds`    |
| 1         | Feed     | 먹이        | Feed      | `New_Icon/08_Servant_Skill/02_Pet/Action_9_Feed.dds`    |
| 2         | Angry    | 화남        | Angry     | `New_Icon/08_Servant_Skill/02_Pet/Action_2_Angry.dds`   |
| 3         | Sleepy   | 졸림        | Sleepy    | `New_Icon/08_Servant_Skill/02_Pet/Action_3_Sleepy.dds`  |
| 4         | Jump     | 점프        | Jump      | `New_Icon/08_Servant_Skill/02_Pet/Action_4_Jump.dds`    |
| 5         | Sit      | 앉기        | Sit       | `New_Icon/08_Servant_Skill/02_Pet/Action_5_Sit.dds`     |
| 6         | Play     | 장난        | Play1     | `New_Icon/08_Servant_Skill/02_Pet/Action_6_Play1.dds`   |
| 7         | Crouch   | 웅크리기    | Play2     | `New_Icon/08_Servant_Skill/02_Pet/Action_7_Play2.dds`   |
| 8         | Weep     | 울음        | Bark      | `New_Icon/08_Servant_Skill/02_Pet/Action_8_Bark.dds`    |
| 9         | Sulky    | 삐짐        | Dislike   | `New_Icon/08_Servant_Skill/02_Pet/Action_1_Dislike.dds` |

> Action ID 1 points to `Action_9_Feed.dds`, and action ID 9 points to `Action_1_Dislike.dds`. The record key order and filename number are not the same for those two actions.

The file is byte-identical in the pre-2026-09-27 fixture and the 2026-09-27 client.

## Notes

- `petaction.dbss` itself starts with action ID 0, not a count. Always use `petactionoffset.dbss` to enumerate records.
- `action_hash` is Bob Jenkins' lookup3 `hashlittle` with seed `0xC5EDE`, the hash the client uses for its other action names (`ascii_key_hash` in `_common/string_hash.py`). `0xDEBA1DCD` is its value for an empty text, which `action` is.
- The `PetAction_Table` sheet of the version 1784 server datasheets has the columns `Index`, `Name`, `Action`, `Icon` and `Desc`, with `Run` as the `Action` of every row and the name again as `Desc`. The client's loader reads only `Index`, `Name` and `Icon` (checked in the game code of client 1784), so `action` and `desc_kr` stay empty in the file.
- Action names resolve through `languagedata_en.loc` with `str_type=19` and `str_id1=action_id`. The icon filename suffix is an asset name and does not always match the UI label.

## Open Questions

### Action ID Consumers

The action IDs are confirmed in-game to match LOC type 19 labels. The consuming pet UI or behavior table should join by `action_id`, but the exact source file is not confirmed.
