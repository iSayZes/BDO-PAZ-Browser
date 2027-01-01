# `scoreoption.bss` Format

## Purpose

How Shadow Arena scores a match: the points for kills and survival time,
solo and in a team, the team point rates and the numbers behind the rank
points. One record of u32 values. The file is gone from client 2923.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------- | ----- | -------------- | --------- |
| 5      | 1372 and later | `scoreoption.bss` | 124   | 1 String Table | 4         |
| 4      | 1366           | `scoreoption.bss` | 120   | 1 String Table | 4         |
| 3      | 1363           | `scoreoption.bss` | 117   | 1 String Table | 4         |
| 2      | 1338 to 1364   | `scoreoption.bss` | 116   | 1 String Table | 4         |
| 1      | 1304 to 1335   | `scoreoption.bss` | 96    | 1 String Table | 4         |

| Layout | File              | Known          | Unknown    |
| ------ | ----------------- | -------------- | ---------- |
| 5      | `scoreoption.bss` | 124 B (100.0%) | 0 B (0.0%) |
| 4      | `scoreoption.bss` | 120 B (100.0%) | 0 B (0.0%) |
| 3      | `scoreoption.bss` | 117 B (100.0%) | 0 B (0.0%) |
| 2      | `scoreoption.bss` | 116 B (100.0%) | 0 B (0.0%) |
| 1      | `scoreoption.bss` | 96 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `20157d4cfaba`  |
| 3561   | No file  | `20157d4cfaba`  |
| 3537   | No file  | `20157d4cfaba`  |
| 3483   | No file  | `20157d4cfaba`  |
| 3482   | No file  | `20157d4cfaba`  |
| 3474   | No file  | `20157d4cfaba`  |
| 3473   | No file  | `20157d4cfaba`  |
| 3464   | No file  | `20157d4cfaba`  |
| 3458   | No file  | `20157d4cfaba`  |
| 3454   | No file  | `20157d4cfaba`  |
| 3444   | No file  | `20157d4cfaba`  |
| 3435   | No file  | `20157d4cfaba`  |
| 3426   | No file  | `20157d4cfaba`  |
| 3418   | No file  | `20157d4cfaba`  |
| 3412   | No file  | `20157d4cfaba`  |
| 3402   | No file  | `20157d4cfaba`  |
| 3396   | No file  | `20157d4cfaba`  |
| 3387   | No file  | `20157d4cfaba`  |
| 3381   | No file  | `20157d4cfaba`  |
| 3373   | No file  | `20157d4cfaba`  |
| 3364   | No file  | `20157d4cfaba`  |
| 3356   | No file  | `20157d4cfaba`  |
| 3349   | No file  | `20157d4cfaba`  |
| 3342   | No file  | `20157d4cfaba`  |
| 3335   | No file  | `20157d4cfaba`  |
| 3326   | No file  | `20157d4cfaba`  |
| 3321   | No file  | `20157d4cfaba`  |
| 3314   | No file  | `20157d4cfaba`  |
| 3303   | No file  | `20157d4cfaba`  |
| 3302   | No file  | `20157d4cfaba`  |
| 3293   | No file  | `20157d4cfaba`  |
| 3283   | No file  | `20157d4cfaba`  |
| 3275   | No file  | `20157d4cfaba`  |
| 3267   | No file  | `20157d4cfaba`  |
| 3258   | No file  | `20157d4cfaba`  |
| 3251   | No file  | `20157d4cfaba`  |
| 3242   | No file  | `20157d4cfaba`  |
| 3235   | No file  | `20157d4cfaba`  |
| 3229   | No file  | `20157d4cfaba`  |
| 3212   | No file  | `20157d4cfaba`  |
| 3203   | No file  | `20157d4cfaba`  |
| 3193   | No file  | `20157d4cfaba`  |
| 3186   | No file  | `20157d4cfaba`  |
| 3177   | No file  | `20157d4cfaba`  |
| 3169   | No file  | `20157d4cfaba`  |
| 3158   | No file  | `20157d4cfaba`  |
| 3151   | No file  | `20157d4cfaba`  |
| 3144   | No file  | `20157d4cfaba`  |
| 3133   | No file  | `20157d4cfaba`  |
| 3125   | No file  | `20157d4cfaba`  |
| 3118   | No file  | `20157d4cfaba`  |
| 3111   | No file  | `20157d4cfaba`  |
| 3103   | No file  | `20157d4cfaba`  |
| 3095   | No file  | `20157d4cfaba`  |
| 3086   | No file  | `20157d4cfaba`  |
| 3072   | No file  | `20157d4cfaba`  |
| 3062   | No file  | `20157d4cfaba`  |
| 3052   | No file  | `20157d4cfaba`  |
| 3045   | No file  | `20157d4cfaba`  |
| 3037   | No file  | `20157d4cfaba`  |
| 3030   | No file  | `20157d4cfaba`  |
| 3021   | No file  | `20157d4cfaba`  |
| 3012   | No file  | `20157d4cfaba`  |
| 3002   | No file  | `20157d4cfaba`  |
| 2995   | No file  | `20157d4cfaba`  |
| 2987   | No file  | `20157d4cfaba`  |
| 2978   | No file  | `20157d4cfaba`  |
| 2970   | No file  | `20157d4cfaba`  |
| 2959   | No file  | `20157d4cfaba`  |
| 2951   | No file  | `20157d4cfaba`  |
| 2942   | No file  | `20157d4cfaba`  |
| 2935   | No file  | `20157d4cfaba`  |
| 2932   | No file  | `20157d4cfaba`  |
| 2923   | No file  | `20157d4cfaba`  |
| 2919   | Layout 5 | `20157d4cfaba`  |
| 2907   | Layout 5 | `20157d4cfaba`  |
| 2900   | Layout 5 | `20157d4cfaba`  |
| 2891   | Layout 5 | `20157d4cfaba`  |
| 2882   | Layout 5 | `20157d4cfaba`  |
| 2872   | Layout 5 | `20157d4cfaba`  |
| 2863   | Layout 5 | `20157d4cfaba`  |
| 2855   | Layout 5 | `20157d4cfaba`  |
| 2849   | Layout 5 | `20157d4cfaba`  |
| 2844   | Layout 5 | `20157d4cfaba`  |
| 2834   | Layout 5 | `20157d4cfaba`  |
| 2825   | Layout 5 | `20157d4cfaba`  |
| 2819   | Layout 5 | `20157d4cfaba`  |
| 2811   | Layout 5 | `20157d4cfaba`  |
| 2803   | Layout 5 | `20157d4cfaba`  |
| 2794   | Layout 5 | `20157d4cfaba`  |
| 2783   | Layout 5 | `20157d4cfaba`  |
| 2774   | Layout 5 | `20157d4cfaba`  |
| 2765   | Layout 5 | `20157d4cfaba`  |
| 2756   | Layout 5 | `20157d4cfaba`  |
| 2750   | Layout 5 | `20157d4cfaba`  |
| 2743   | Layout 5 | `20157d4cfaba`  |
| 2736   | Layout 5 | `20157d4cfaba`  |
| 2726   | Layout 5 | `20157d4cfaba`  |
| 2717   | Layout 5 | `20157d4cfaba`  |
| 2709   | Layout 5 | `20157d4cfaba`  |
| 2703   | Layout 5 | `20157d4cfaba`  |
| 2695   | Layout 5 | `20157d4cfaba`  |
| 2684   | Layout 5 | `20157d4cfaba`  |
| 2672   | Layout 5 | `20157d4cfaba`  |
| 2665   | Layout 5 | `20157d4cfaba`  |
| 2657   | Layout 5 | `20157d4cfaba`  |
| 2649   | Layout 5 | `20157d4cfaba`  |
| 2644   | Layout 5 | `20157d4cfaba`  |
| 2637   | Layout 5 | `20157d4cfaba`  |
| 2629   | Layout 5 | `20157d4cfaba`  |
| 2619   | Layout 5 | `20157d4cfaba`  |
| 2612   | Layout 5 | `20157d4cfaba`  |
| 2606   | Layout 5 | `20157d4cfaba`  |
| 2602   | Layout 5 | `20157d4cfaba`  |
| 2601   | Layout 5 | `20157d4cfaba`  |
| 2592   | Layout 5 | `20157d4cfaba`  |
| 2583   | Layout 5 | `20157d4cfaba`  |
| 2575   | Layout 5 | `20157d4cfaba`  |
| 2567   | Layout 5 | `20157d4cfaba`  |
| 2560   | Layout 5 | `20157d4cfaba`  |
| 2553   | Layout 5 | `20157d4cfaba`  |
| 2545   | Layout 5 | `20157d4cfaba`  |
| 2538   | Layout 5 | `20157d4cfaba`  |
| 2529   | Layout 5 | `20157d4cfaba`  |
| 2519   | Layout 5 | `20157d4cfaba`  |
| 2513   | Layout 5 | `20157d4cfaba`  |
| 2510   | Layout 5 | `20157d4cfaba`  |
| 2507   | Layout 5 | `20157d4cfaba`  |
| 2503   | Layout 5 | `20157d4cfaba`  |
| 2498   | Layout 5 | `20157d4cfaba`  |
| 2492   | Layout 5 | `20157d4cfaba`  |
| 2487   | Layout 5 | `20157d4cfaba`  |
| 2480   | Layout 5 | `20157d4cfaba`  |
| 2474   | Layout 5 | `20157d4cfaba`  |
| 2468   | Layout 5 | `20157d4cfaba`  |
| 2460   | Layout 5 | `20157d4cfaba`  |
| 2453   | Layout 5 | `20157d4cfaba`  |
| 2444   | Layout 5 | `20157d4cfaba`  |
| 2438   | Layout 5 | `20157d4cfaba`  |
| 2434   | Layout 5 | `20157d4cfaba`  |
| 2429   | Layout 5 | `20157d4cfaba`  |
| 2421   | Layout 5 | `20157d4cfaba`  |
| 2414   | Layout 5 | `20157d4cfaba`  |
| 2407   | Layout 5 | `20157d4cfaba`  |
| 2401   | Layout 5 | `20157d4cfaba`  |
| 2397   | Layout 5 | `20157d4cfaba`  |
| 2393   | Layout 5 | `20157d4cfaba`  |
| 2384   | Layout 5 | `20157d4cfaba`  |
| 2378   | Layout 5 | `20157d4cfaba`  |
| 2372   | Layout 5 | `20157d4cfaba`  |
| 2358   | Layout 5 | `20157d4cfaba`  |
| 2352   | Layout 5 | `20157d4cfaba`  |
| 2347   | Layout 5 | `20157d4cfaba`  |
| 2343   | Layout 5 | `20157d4cfaba`  |
| 2335   | Layout 5 | `20157d4cfaba`  |
| 2327   | Layout 5 | `20157d4cfaba`  |
| 2324   | Layout 5 | `20157d4cfaba`  |
| 2319   | Layout 5 | `20157d4cfaba`  |
| 2313   | Layout 5 | `20157d4cfaba`  |
| 2308   | Layout 5 | `20157d4cfaba`  |
| 2302   | Layout 5 | `20157d4cfaba`  |
| 2295   | Layout 5 | `20157d4cfaba`  |
| 2290   | Layout 5 | `20157d4cfaba`  |
| 2284   | Layout 5 | `20157d4cfaba`  |
| 2276   | Layout 5 | `20157d4cfaba`  |
| 2269   | Layout 5 | `20157d4cfaba`  |
| 2259   | Layout 5 | `20157d4cfaba`  |
| 2250   | Layout 5 | `20157d4cfaba`  |
| 2243   | Layout 5 | `20157d4cfaba`  |
| 2235   | Layout 5 | `20157d4cfaba`  |
| 2229   | Layout 5 | `20157d4cfaba`  |
| 2224   | Layout 5 | `20157d4cfaba`  |
| 2218   | Layout 5 | `20157d4cfaba`  |
| 2215   | Layout 5 | `20157d4cfaba`  |
| 2207   | Layout 5 | `20157d4cfaba`  |
| 2203   | Layout 5 | `20157d4cfaba`  |
| 2196   | Layout 5 | `20157d4cfaba`  |
| 2192   | Layout 5 | `20157d4cfaba`  |
| 2189   | Layout 5 | `20157d4cfaba`  |
| 2183   | Layout 5 | `20157d4cfaba`  |
| 2179   | Layout 5 | `20157d4cfaba`  |
| 2171   | Layout 5 | `20157d4cfaba`  |
| 2163   | Layout 5 | `20157d4cfaba`  |
| 2156   | Layout 5 | `20157d4cfaba`  |
| 2151   | Layout 5 | `20157d4cfaba`  |
| 2147   | Layout 5 | `20157d4cfaba`  |
| 2142   | Layout 5 | `20157d4cfaba`  |
| 2138   | Layout 5 | `20157d4cfaba`  |
| 2134   | Layout 5 | `20157d4cfaba`  |
| 2130   | Layout 5 | `20157d4cfaba`  |
| 2122   | Layout 5 | `20157d4cfaba`  |
| 2107   | Layout 5 | `20157d4cfaba`  |
| 2098   | Layout 5 | `20157d4cfaba`  |
| 2089   | Layout 5 | `20157d4cfaba`  |
| 2081   | Layout 5 | `20157d4cfaba`  |
| 2073   | Layout 5 | `20157d4cfaba`  |
| 2067   | Layout 5 | `20157d4cfaba`  |
| 2063   | Layout 5 | `20157d4cfaba`  |
| 2059   | Layout 5 | `20157d4cfaba`  |
| 2052   | Layout 5 | `20157d4cfaba`  |
| 2044   | Layout 5 | `20157d4cfaba`  |
| 2039   | Layout 5 | `20157d4cfaba`  |
| 2032   | Layout 5 | `20157d4cfaba`  |
| 2025   | Layout 5 | `20157d4cfaba`  |
| 2011   | Layout 5 | `20157d4cfaba`  |
| 2005   | Layout 5 | `20157d4cfaba`  |
| 2000   | Layout 5 | `20157d4cfaba`  |
| 1996   | Layout 5 | `20157d4cfaba`  |
| 1991   | Layout 5 | `20157d4cfaba`  |
| 1985   | Layout 5 | `20157d4cfaba`  |
| 1980   | Layout 5 | `20157d4cfaba`  |
| 1969   | Layout 5 | `20157d4cfaba`  |
| 1964   | Layout 5 | `20157d4cfaba`  |
| 1958   | Layout 5 | `20157d4cfaba`  |
| 1950   | Layout 5 | `20157d4cfaba`  |
| 1945   | Layout 5 | `20157d4cfaba`  |
| 1937   | Layout 5 | `20157d4cfaba`  |
| 1933   | Layout 5 | `20157d4cfaba`  |
| 1927   | Layout 5 | `20157d4cfaba`  |
| 1921   | Layout 5 | `20157d4cfaba`  |
| 1914   | Layout 5 | `20157d4cfaba`  |
| 1908   | Layout 5 | `20157d4cfaba`  |
| 1897   | Layout 5 | `20157d4cfaba`  |
| 1892   | Layout 5 | `20157d4cfaba`  |
| 1886   | Layout 5 | `20157d4cfaba`  |
| 1881   | Layout 5 | `20157d4cfaba`  |
| 1871   | Layout 5 | `20157d4cfaba`  |
| 1866   | Layout 5 | `20157d4cfaba`  |
| 1862   | Layout 5 | `20157d4cfaba`  |
| 1854   | Layout 5 | `20157d4cfaba`  |
| 1846   | Layout 5 | `20157d4cfaba`  |
| 1838   | Layout 5 | `20157d4cfaba`  |
| 1832   | Layout 5 | `20157d4cfaba`  |
| 1826   | Layout 5 | `20157d4cfaba`  |
| 1822   | Layout 5 | `20157d4cfaba`  |
| 1818   | Layout 5 | `20157d4cfaba`  |
| 1804   | Layout 5 | `20157d4cfaba`  |
| 1794   | Layout 5 | `20157d4cfaba`  |
| 1790   | Layout 5 | `20157d4cfaba`  |
| 1784   | Layout 5 | `20157d4cfaba`  |
| 1774   | Layout 5 | `20157d4cfaba`  |
| 1771   | Layout 5 | `20157d4cfaba`  |
| 1762   | Layout 5 | `20157d4cfaba`  |
| 1759   | Layout 5 | `20157d4cfaba`  |
| 1754   | Layout 5 | `20157d4cfaba`  |
| 1749   | Layout 5 | `20157d4cfaba`  |
| 1743   | Layout 5 | `20157d4cfaba`  |
| 1737   | Layout 5 | `20157d4cfaba`  |
| 1731   | Layout 5 | `20157d4cfaba`  |
| 1725   | Layout 5 | `20157d4cfaba`  |
| 1717   | Layout 5 | `20157d4cfaba`  |
| 1710   | Layout 5 | `20157d4cfaba`  |
| 1704   | Layout 5 | `20157d4cfaba`  |
| 1698   | Layout 5 | `20157d4cfaba`  |
| 1690   | Layout 5 | `20157d4cfaba`  |
| 1685   | Layout 5 | `20157d4cfaba`  |
| 1680   | Layout 5 | `20157d4cfaba`  |
| 1674   | Layout 5 | `20157d4cfaba`  |
| 1668   | Layout 5 | `20157d4cfaba`  |
| 1659   | Layout 5 | `20157d4cfaba`  |
| 1649   | Layout 5 | `20157d4cfaba`  |
| 1642   | Layout 5 | `20157d4cfaba`  |
| 1636   | Layout 5 | `20157d4cfaba`  |
| 1628   | Layout 5 | `20157d4cfaba`  |
| 1622   | Layout 5 | `20157d4cfaba`  |
| 1614   | Layout 5 | `20157d4cfaba`  |
| 1608   | Layout 5 | `20157d4cfaba`  |
| 1602   | Layout 5 | `20157d4cfaba`  |
| 1598   | Layout 5 | `20157d4cfaba`  |
| 1594   | Layout 5 | `20157d4cfaba`  |
| 1590   | Layout 5 | `20157d4cfaba`  |
| 1587   | Layout 5 | `20157d4cfaba`  |
| 1584   | Layout 5 | `20157d4cfaba`  |
| 1579   | Layout 5 | `20157d4cfaba`  |
| 1572   | Layout 5 | `20157d4cfaba`  |
| 1565   | Layout 5 | `20157d4cfaba`  |
| 1559   | Layout 5 | `20157d4cfaba`  |
| 1554   | Layout 5 | `20157d4cfaba`  |
| 1547   | Layout 5 | `20157d4cfaba`  |
| 1537   | Layout 5 | `20157d4cfaba`  |
| 1529   | Layout 5 | `20157d4cfaba`  |
| 1524   | Layout 5 | `20157d4cfaba`  |
| 1519   | Layout 5 | `20157d4cfaba`  |
| 1509   | Layout 5 | `20157d4cfaba`  |
| 1506   | Layout 5 | `20157d4cfaba`  |
| 1504   | Layout 5 | `20157d4cfaba`  |
| 1500   | Layout 5 | `20157d4cfaba`  |
| 1493   | Layout 5 | `20157d4cfaba`  |
| 1489   | Layout 5 | `20157d4cfaba`  |
| 1485   | Layout 5 | `20157d4cfaba`  |
| 1481   | Layout 5 | `20157d4cfaba`  |
| 1474   | Layout 5 | `20157d4cfaba`  |
| 1466   | Layout 5 | `20157d4cfaba`  |
| 1462   | Layout 5 | `20157d4cfaba`  |
| 1459   | Layout 5 | `20157d4cfaba`  |
| 1453   | Layout 5 | `20157d4cfaba`  |
| 1450   | Layout 5 | `20157d4cfaba`  |
| 1445   | Layout 5 | `20157d4cfaba`  |
| 1439   | Layout 5 | `20157d4cfaba`  |
| 1433   | Layout 5 | `20157d4cfaba`  |
| 1430   | Layout 5 | `20157d4cfaba`  |
| 1426   | Layout 5 | `20157d4cfaba`  |
| 1421   | Layout 5 | `20157d4cfaba`  |
| 1417   | Layout 5 | `20157d4cfaba`  |
| 1416   | Layout 5 | `20157d4cfaba`  |
| 1409   | Layout 5 | `20157d4cfaba`  |
| 1405   | Layout 5 | `20157d4cfaba`  |
| 1401   | Layout 5 | `20157d4cfaba`  |
| 1396   | Layout 5 | `20157d4cfaba`  |
| 1391   | Layout 5 | `20157d4cfaba`  |
| 1390   | Layout 5 | `20157d4cfaba`  |
| 1386   | Layout 5 | `20157d4cfaba`  |
| 1381   | Layout 5 | `20157d4cfaba`  |
| 1379   | Layout 5 | `20157d4cfaba`  |
| 1372   | Layout 5 | `20157d4cfaba`  |
| 1366   | Layout 4 | `20157d4cfaba`  |
| 1364   | Layout 2 | `20157d4cfaba`  |
| 1363   | Layout 3 | `20157d4cfaba`  |
| 1360   | Layout 2 | `20157d4cfaba`  |
| 1358   | Layout 2 | `20157d4cfaba`  |
| 1355   | Layout 2 | `20157d4cfaba`  |
| 1351   | Layout 2 | `20157d4cfaba`  |
| 1348   | Layout 2 | `20157d4cfaba`  |
| 1346   | Layout 2 | `20157d4cfaba`  |
| 1341   | Layout 2 | `20157d4cfaba`  |
| 1340   | Layout 2 | `20157d4cfaba`  |
| 1338   | Layout 2 | `20157d4cfaba`  |
| 1335   | Layout 1 | `20157d4cfaba`  |
| 1333   | Layout 1 | `20157d4cfaba`  |
| 1329   | Layout 1 | `20157d4cfaba`  |
| 1327   | Layout 1 | `20157d4cfaba`  |
| 1324   | Layout 1 | `20157d4cfaba`  |
| 1321   | Layout 1 | `20157d4cfaba`  |
| 1319   | Layout 1 | `20157d4cfaba`  |
| 1318   | Layout 1 | `20157d4cfaba`  |
| 1316   | Layout 1 | `20157d4cfaba`  |
| 1313   | Layout 1 | `20157d4cfaba`  |
| 1311   | Layout 1 | `20157d4cfaba`  |
| 1309   | Layout 1 | `20157d4cfaba`  |
| 1304   | Layout 1 | `20157d4cfaba`  |
| 1292   | No file  | `20157d4cfaba`  |
| 1286   | No file  | `20157d4cfaba`  |
| 1280   | No file  | `20157d4cfaba`  |
| 1276   | No file  | `20157d4cfaba`  |
| 1267   | No file  | `20157d4cfaba`  |
| 1261   | No file  | `20157d4cfaba`  |
| 1256   | No file  | `20157d4cfaba`  |
| 1250   | No file  | `20157d4cfaba`  |
| 1246   | No file  | `20157d4cfaba`  |
| 1239   | No file  | `20157d4cfaba`  |
| 1230   | No file  | `20157d4cfaba`  |
| 1226   | No file  | `20157d4cfaba`  |
| 1220   | No file  | `20157d4cfaba`  |
| 1217   | No file  | `20157d4cfaba`  |
| 1211   | No file  | `20157d4cfaba`  |
| 1210   | No file  | `20157d4cfaba`  |
| 1208   | No file  | `20157d4cfaba`  |
| 1203   | No file  | `20157d4cfaba`  |
| 1197   | No file  | `20157d4cfaba`  |
| 1194   | No file  | `20157d4cfaba`  |
| 1192   | No file  | `20157d4cfaba`  |
| 1187   | No file  | `20157d4cfaba`  |
| 1183   | No file  | `20157d4cfaba`  |
| 1177   | No file  | `20157d4cfaba`  |
| 1173   | No file  | `20157d4cfaba`  |
| 1167   | No file  | `20157d4cfaba`  |
| 1164   | No file  | `20157d4cfaba`  |
| 1156   | No file  | `20157d4cfaba`  |
| 1149   | No file  | `20157d4cfaba`  |
| 1144   | No file  | `20157d4cfaba`  |
| 1137   | No file  | `20157d4cfaba`  |
| 1132   | No file  | `20157d4cfaba`  |
| 1127   | No file  | `20157d4cfaba`  |
| 1122   | No file  | `20157d4cfaba`  |
| 1118   | No file  | `20157d4cfaba`  |
| 1114   | No file  | `20157d4cfaba`  |
| 1109   | No file  | `20157d4cfaba`  |
| 1102   | No file  | `20157d4cfaba`  |
| 1096   | No file  | `20157d4cfaba`  |
| 1088   | No file  | `20157d4cfaba`  |
| 1081   | No file  | `20157d4cfaba`  |
| 1076   | No file  | `20157d4cfaba`  |
| 1069   | No file  | `20157d4cfaba`  |
| 1064   | No file  | `20157d4cfaba`  |
| 1058   | No file  | `20157d4cfaba`  |
| 1051   | No file  | `20157d4cfaba`  |
| 1044   | No file  | `20157d4cfaba`  |
| 1036   | No file  | `20157d4cfaba`  |
| 1026   | No file  | `20157d4cfaba`  |
| 1016   | No file  | `20157d4cfaba`  |
| 1009   | No file  | `20157d4cfaba`  |
| 1005   | No file  | `20157d4cfaba`  |
| 1000   | No file  | `20157d4cfaba`  |
| 998    | No file  | `20157d4cfaba`  |
| 990    | No file  | `20157d4cfaba`  |
| 979    | No file  | `20157d4cfaba`  |
| 972    | No file  | `20157d4cfaba`  |
| 963    | No file  | `20157d4cfaba`  |
| 955    | No file  | `20157d4cfaba`  |
| 946    | No file  | `20157d4cfaba`  |
| 938    | No file  | `20157d4cfaba`  |
| 927    | No file  | `20157d4cfaba`  |
| 911    | No file  | `20157d4cfaba`  |
| 904    | No file  | `20157d4cfaba`  |
| 899    | No file  | `20157d4cfaba`  |
| 894    | No file  | `20157d4cfaba`  |
| 885    | No file  | `20157d4cfaba`  |
| 879    | No file  | `20157d4cfaba`  |
| 872    | No file  | `20157d4cfaba`  |
| 864    | No file  | `20157d4cfaba`  |
| 855    | No file  | `20157d4cfaba`  |
| 853    | No file  | `20157d4cfaba`  |
| 845    | No file  | `20157d4cfaba`  |
| 837    | No file  | `20157d4cfaba`  |
| 829    | No file  | `20157d4cfaba`  |
| 822    | No file  | `20157d4cfaba`  |
| 814    | No file  | `20157d4cfaba`  |
| 805    | No file  | `20157d4cfaba`  |
| 794    | No file  | `20157d4cfaba`  |
| 787    | No file  | `20157d4cfaba`  |
| 780    | No file  | `20157d4cfaba`  |
| 771    | No file  | `20157d4cfaba`  |
| 760    | No file  | `20157d4cfaba`  |
| 748    | No file  | `20157d4cfaba`  |
| 741    | No file  | `20157d4cfaba`  |
| 736    | No file  | `20157d4cfaba`  |
| 731    | No file  | `20157d4cfaba`  |
| 723    | No file  | `20157d4cfaba`  |
| 711    | No file  | `20157d4cfaba`  |
| 707    | No file  | `20157d4cfaba`  |
| 697    | No file  | `20157d4cfaba`  |
| 689    | No file  | `20157d4cfaba`  |
| 683    | No file  | `20157d4cfaba`  |
| 678    | No file  | `20157d4cfaba`  |
| 670    | No file  | `20157d4cfaba`  |
| 661    | No file  | `20157d4cfaba`  |
| 656    | No file  | `20157d4cfaba`  |
| 652    | No file  | `20157d4cfaba`  |
| 643    | No file  | `20157d4cfaba`  |
| 637    | No file  | `20157d4cfaba`  |
| 630    | No file  | `20157d4cfaba`  |
| 627    | No file  | `20157d4cfaba`  |
| 621    | No file  | `20157d4cfaba`  |
| 617    | No file  | `20157d4cfaba`  |
| 615    | No file  | `20157d4cfaba`  |
| 606    | No file  | `20157d4cfaba`  |
| 599    | No file  | `20157d4cfaba`  |
| 592    | No file  | `20157d4cfaba`  |
| 586    | No file  | `20157d4cfaba`  |
| 577    | No file  | `20157d4cfaba`  |
| 569    | No file  | `20157d4cfaba`  |
| 561    | No file  | `20157d4cfaba`  |
| 554    | No file  | `20157d4cfaba`  |
| 542    | No file  | `20157d4cfaba`  |
| 532    | No file  | `20157d4cfaba`  |
| 531    | No file  | `20157d4cfaba`  |
| 526    | No file  | `20157d4cfaba`  |
| 521    | No file  | `20157d4cfaba`  |
| 517    | No file  | `20157d4cfaba`  |
| 510    | No file  | `20157d4cfaba`  |
| 508    | No file  | `20157d4cfaba`  |
| 504    | No file  | `20157d4cfaba`  |
| 497    | No file  | `20157d4cfaba`  |
| 491    | No file  | `20157d4cfaba`  |
| 485    | No file  | `20157d4cfaba`  |
| 478    | No file  | `20157d4cfaba`  |
| 472    | No file  | `20157d4cfaba`  |
| 466    | No file  | `20157d4cfaba`  |
| 457    | No file  | `20157d4cfaba`  |
| 452    | No file  | `20157d4cfaba`  |
| 449    | No file  | `20157d4cfaba`  |
| 435    | No file  | `20157d4cfaba`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 5

### File Layout

| Offset              | Type         | Field                                    | Notes                                            |
| ------------------- | ------------ | ---------------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                                    | ASCII `PABR`                                     |
| `+0x04`             | u32          | kill_point_solo_param_1                  | `KillPointSoloParam1`: `5`                       |
| `+0x08`             | u32          | kill_point_solo_param_2                  | `KillPointSoloParam2`: `10`                      |
| `+0x0C`             | u32          | kill_point_solo_param_3                  | `KillPointSoloParam3`: `15`                      |
| `+0x10`             | u32          | live_time_solo_point_param_1             | `LiveTimeSoloPointParam1`: `1800`                |
| `+0x14`             | u32          | live_time_solo_point_param_2             | `LiveTimeSoloPointParam2`: `10`                  |
| `+0x18`             | u32          | live_time_solo_max_point_1               | `LiveTimeSoloMaxPoint1`: `100`                   |
| `+0x1C`             | u32          | live_time_solo_point_param_3             | `LiveTimeSoloPointParam3`: `300`                 |
| `+0x20`             | u32          | live_time_solo_point_param_4             | `LiveTimeSoloPointParam4`: `15`                  |
| `+0x24`             | u32          | live_time_solo_max_point_not_1           | `LiveTimeSoloMaxPointNot1`: `40`                 |
| `+0x28`             | u32          | kill_point_team_param_1                  | `KillPointTeamParam1`: `6`                       |
| `+0x2C`             | u32          | kill_point_team_param_2                  | `KillPointTeamParam2`: `1`                       |
| `+0x30`             | u32          | kill_point_team_param_3                  | `KillPointTeamParam3`: `9`                       |
| `+0x34`             | u32          | kill_point_team_param_4                  | `KillPointTeamParam4`: `4`                       |
| `+0x38`             | u32          | kill_point_team_param_5                  | `KillPointTeamParam5`: `6`                       |
| `+0x3C`             | u32          | live_time_team_point_param_1             | `LiveTimeTeamPointParam1`: `300`                 |
| `+0x40`             | u32          | live_time_team_point_param_2             | `LiveTimeTeamPointParam2`: `10`                  |
| `+0x44`             | u32          | live_time_team_max_point                 | `LiveTimeTeamMaxPoint`: `60`                     |
| `+0x48`             | u32          | team_point_rate_1                        | `TeamPointRate1`: `1500000`. `1,000,000` = 100%  |
| `+0x4C`             | u32          | team_point_rate_2                        | `TeamPointRate2`: `1200000`. `1,000,000` = 100%  |
| `+0x50`             | u32          | team_point_rate_3                        | `TeamPointRate3`: `1000000`. `1,000,000` = 100%  |
| `+0x54`             | u32          | total_rank_point_param_1                 | `TotalRankPointParam1`: `100`                    |
| `+0x58`             | u32          | total_rank_point_param_2                 | `TotalRankPointParam2`: `200`                    |
| `+0x5C`             | u32          | total_rank_point_param_3                 | `TotalRankPointParam3`: `10`                     |
| `+0x60`             | u32          | rank_apply_game_count                    | `RankApplyGameCount`: `5`                        |
| `+0x64`             | u32          | rank_average_point_apply_game_count      | `RankAveragePointApplyGameCount`: `20`           |
| `+0x68`             | u32          | rank_point_entering_lowest_room          | `RankPointEnteringLowestRoom`: `20000`           |
| `+0x6C`             | u32          | rank_point_entering_lowest_room_constant | `RankPointEnteringLowestRoomConstant`: `100`     |
| `+0x70`             | String Table | string_table                             | See String Table                                 |
| `string_table+0x00` | u32          | table_start                              | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                                     | Always `0`                                       |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 4

The values end at `rank_point_entering_lowest_room`.

### File Layout

| Offset              | Type         | Field                               | Notes                                            |
| ------------------- | ------------ | ----------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                               | ASCII `PABR`                                     |
| `+0x04`             | u32          | kill_point_solo_param_1             |                                                  |
| `+0x08`             | u32          | kill_point_solo_param_2             |                                                  |
| `+0x0C`             | u32          | kill_point_solo_param_3             |                                                  |
| `+0x10`             | u32          | live_time_solo_point_param_1        |                                                  |
| `+0x14`             | u32          | live_time_solo_point_param_2        |                                                  |
| `+0x18`             | u32          | live_time_solo_max_point_1          |                                                  |
| `+0x1C`             | u32          | live_time_solo_point_param_3        |                                                  |
| `+0x20`             | u32          | live_time_solo_point_param_4        |                                                  |
| `+0x24`             | u32          | live_time_solo_max_point_not_1      |                                                  |
| `+0x28`             | u32          | kill_point_team_param_1             |                                                  |
| `+0x2C`             | u32          | kill_point_team_param_2             |                                                  |
| `+0x30`             | u32          | kill_point_team_param_3             |                                                  |
| `+0x34`             | u32          | kill_point_team_param_4             |                                                  |
| `+0x38`             | u32          | kill_point_team_param_5             |                                                  |
| `+0x3C`             | u32          | live_time_team_point_param_1        |                                                  |
| `+0x40`             | u32          | live_time_team_point_param_2        |                                                  |
| `+0x44`             | u32          | live_time_team_max_point            |                                                  |
| `+0x48`             | u32          | team_point_rate_1                   |                                                  |
| `+0x4C`             | u32          | team_point_rate_2                   |                                                  |
| `+0x50`             | u32          | team_point_rate_3                   |                                                  |
| `+0x54`             | u32          | total_rank_point_param_1            |                                                  |
| `+0x58`             | u32          | total_rank_point_param_2            |                                                  |
| `+0x5C`             | u32          | total_rank_point_param_3            |                                                  |
| `+0x60`             | u32          | rank_apply_game_count               |                                                  |
| `+0x64`             | u32          | rank_average_point_apply_game_count |                                                  |
| `+0x68`             | u32          | rank_point_entering_lowest_room     |                                                  |
| `+0x6C`             | String Table | string_table                        | See String Table                                 |
| `string_table+0x00` | u32          | table_start                         | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                                | Always `0`                                       |

## Layout 3

A u8 after `rank_average_point_apply_game_count`, the last value.

### File Layout

| Offset              | Type         | Field                               | Notes                                              |
| ------------------- | ------------ | ----------------------------------- | -------------------------------------------------- |
| `+0x00`             | char[4]      | magic                               | ASCII `PABR`                                       |
| `+0x04`             | u32          | kill_point_solo_param_1             |                                                    |
| `+0x08`             | u32          | kill_point_solo_param_2             |                                                    |
| `+0x0C`             | u32          | kill_point_solo_param_3             |                                                    |
| `+0x10`             | u32          | live_time_solo_point_param_1        |                                                    |
| `+0x14`             | u32          | live_time_solo_point_param_2        |                                                    |
| `+0x18`             | u32          | live_time_solo_max_point_1          |                                                    |
| `+0x1C`             | u32          | live_time_solo_point_param_3        |                                                    |
| `+0x20`             | u32          | live_time_solo_point_param_4        |                                                    |
| `+0x24`             | u32          | live_time_solo_max_point_not_1      |                                                    |
| `+0x28`             | u32          | kill_point_team_param_1             |                                                    |
| `+0x2C`             | u32          | kill_point_team_param_2             |                                                    |
| `+0x30`             | u32          | kill_point_team_param_3             |                                                    |
| `+0x34`             | u32          | kill_point_team_param_4             |                                                    |
| `+0x38`             | u32          | kill_point_team_param_5             |                                                    |
| `+0x3C`             | u32          | live_time_team_point_param_1        |                                                    |
| `+0x40`             | u32          | live_time_team_point_param_2        |                                                    |
| `+0x44`             | u32          | live_time_team_max_point            |                                                    |
| `+0x48`             | u32          | team_point_rate_1                   |                                                    |
| `+0x4C`             | u32          | team_point_rate_2                   |                                                    |
| `+0x50`             | u32          | team_point_rate_3                   |                                                    |
| `+0x54`             | u32          | total_rank_point_param_1            |                                                    |
| `+0x58`             | u32          | total_rank_point_param_2            |                                                    |
| `+0x5C`             | u32          | total_rank_point_param_3            |                                                    |
| `+0x60`             | u32          | rank_apply_game_count               |                                                    |
| `+0x64`             | u32          | rank_average_point_apply_game_count |                                                    |
| `+0x68`             | u8           | not_create_bot_over_session_level   | `NotCreateBotOverSessionLevel`: `3` on client 1363 |
| `+0x69`             | String Table | string_table                        | See String Table                                   |
| `string_table+0x00` | u32          | table_start                         | Offset of the string table, where the values end   |
| `string_table+0x04` | u32          | zero                                | Always `0`                                         |

## Layout 2

The values end at `rank_average_point_apply_game_count`.

### File Layout

| Offset              | Type         | Field                               | Notes                                            |
| ------------------- | ------------ | ----------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                               | ASCII `PABR`                                     |
| `+0x04`             | u32          | kill_point_solo_param_1             |                                                  |
| `+0x08`             | u32          | kill_point_solo_param_2             |                                                  |
| `+0x0C`             | u32          | kill_point_solo_param_3             |                                                  |
| `+0x10`             | u32          | live_time_solo_point_param_1        |                                                  |
| `+0x14`             | u32          | live_time_solo_point_param_2        |                                                  |
| `+0x18`             | u32          | live_time_solo_max_point_1          |                                                  |
| `+0x1C`             | u32          | live_time_solo_point_param_3        |                                                  |
| `+0x20`             | u32          | live_time_solo_point_param_4        |                                                  |
| `+0x24`             | u32          | live_time_solo_max_point_not_1      |                                                  |
| `+0x28`             | u32          | kill_point_team_param_1             |                                                  |
| `+0x2C`             | u32          | kill_point_team_param_2             |                                                  |
| `+0x30`             | u32          | kill_point_team_param_3             |                                                  |
| `+0x34`             | u32          | kill_point_team_param_4             |                                                  |
| `+0x38`             | u32          | kill_point_team_param_5             |                                                  |
| `+0x3C`             | u32          | live_time_team_point_param_1        |                                                  |
| `+0x40`             | u32          | live_time_team_point_param_2        |                                                  |
| `+0x44`             | u32          | live_time_team_max_point            |                                                  |
| `+0x48`             | u32          | team_point_rate_1                   |                                                  |
| `+0x4C`             | u32          | team_point_rate_2                   |                                                  |
| `+0x50`             | u32          | team_point_rate_3                   |                                                  |
| `+0x54`             | u32          | total_rank_point_param_1            |                                                  |
| `+0x58`             | u32          | total_rank_point_param_2            |                                                  |
| `+0x5C`             | u32          | total_rank_point_param_3            |                                                  |
| `+0x60`             | u32          | rank_apply_game_count               |                                                  |
| `+0x64`             | u32          | rank_average_point_apply_game_count |                                                  |
| `+0x68`             | String Table | string_table                        | See String Table                                 |
| `string_table+0x00` | u32          | table_start                         | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                                | Always `0`                                       |

## Layout 1

One solo kill value and two team kill values.

### File Layout

| Offset              | Type         | Field                               | Notes                                            |
| ------------------- | ------------ | ----------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                               | ASCII `PABR`                                     |
| `+0x04`             | u32          | kill_point_solo_param_1             |                                                  |
| `+0x08`             | u32          | live_time_solo_point_param_1        |                                                  |
| `+0x0C`             | u32          | live_time_solo_point_param_2        |                                                  |
| `+0x10`             | u32          | live_time_solo_max_point_1          |                                                  |
| `+0x14`             | u32          | live_time_solo_point_param_3        |                                                  |
| `+0x18`             | u32          | live_time_solo_point_param_4        |                                                  |
| `+0x1C`             | u32          | live_time_solo_max_point_not_1      |                                                  |
| `+0x20`             | u32          | kill_point_team_param_1             | `3` on client 1335                               |
| `+0x24`             | u32          | kill_point_team_param_2             | `2` on client 1335                               |
| `+0x28`             | u32          | live_time_team_point_param_1        |                                                  |
| `+0x2C`             | u32          | live_time_team_point_param_2        |                                                  |
| `+0x30`             | u32          | live_time_team_max_point            |                                                  |
| `+0x34`             | u32          | team_point_rate_1                   |                                                  |
| `+0x38`             | u32          | team_point_rate_2                   |                                                  |
| `+0x3C`             | u32          | team_point_rate_3                   |                                                  |
| `+0x40`             | u32          | total_rank_point_param_1            |                                                  |
| `+0x44`             | u32          | total_rank_point_param_2            |                                                  |
| `+0x48`             | u32          | total_rank_point_param_3            |                                                  |
| `+0x4C`             | u32          | rank_apply_game_count               | `20` on client 1316, `5` on client 1335          |
| `+0x50`             | u32          | rank_average_point_apply_game_count | `100` on client 1316, `20` on client 1335        |
| `+0x54`             | String Table | string_table                        | See String Table                                 |
| `string_table+0x00` | u32          | table_start                         | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                                | Always `0`                                       |

## Field Names

The names are the columns of the `SA_RankPointOption_Table` sheet of the
version 1784 server datasheets, a sheet of one row. All 27 fields of the
client 1784 file equal their column. Several values repeat (`10`, `300`,
`100`), so the order was checked in the game code of client 1784: the sheet
loader stores each column where the file reader stores the field.

The sheet's 28th column, `NotCreateBotOverSessionLevel` (`3`), is in the
file of client 1363 alone.

## Notes

- Client 1364 has the layout of client 1360 again, without the u8 of client
  1363.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/shadowarena_tables.py`.
