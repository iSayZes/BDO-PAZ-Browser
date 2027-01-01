# `candidatedata.bss` Format

## Purpose

What a character needs to register as an election candidate: level, Silver
and AP plus DP. One record of single values. No client fills it: every value
is `0` on clients 711 to 2553, and the file is gone from client 2560.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                | Bytes | Records        | Row bytes |
| ------ | ------------- | ------------------- | ----- | -------------- | --------- |
| 2      | 805 and later | `candidatedata.bss` | 36    | 1 String Table | 4         |
| 1      | 711 to 794    | `candidatedata.bss` | 20    | -              | -         |

| Layout | File                | Known         | Unknown    |
| ------ | ------------------- | ------------- | ---------- |
| 2      | `candidatedata.bss` | 36 B (100.0%) | 0 B (0.0%) |
| 1      | `candidatedata.bss` | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `14641c33e64d`  |
| 3561   | No file  | `14641c33e64d`  |
| 3537   | No file  | `14641c33e64d`  |
| 3483   | No file  | `14641c33e64d`  |
| 3482   | No file  | `14641c33e64d`  |
| 3474   | No file  | `14641c33e64d`  |
| 3473   | No file  | `14641c33e64d`  |
| 3464   | No file  | `14641c33e64d`  |
| 3458   | No file  | `14641c33e64d`  |
| 3454   | No file  | `14641c33e64d`  |
| 3444   | No file  | `14641c33e64d`  |
| 3435   | No file  | `14641c33e64d`  |
| 3426   | No file  | `14641c33e64d`  |
| 3418   | No file  | `14641c33e64d`  |
| 3412   | No file  | `14641c33e64d`  |
| 3402   | No file  | `14641c33e64d`  |
| 3396   | No file  | `14641c33e64d`  |
| 3387   | No file  | `14641c33e64d`  |
| 3381   | No file  | `14641c33e64d`  |
| 3373   | No file  | `14641c33e64d`  |
| 3364   | No file  | `14641c33e64d`  |
| 3356   | No file  | `14641c33e64d`  |
| 3349   | No file  | `14641c33e64d`  |
| 3342   | No file  | `14641c33e64d`  |
| 3335   | No file  | `14641c33e64d`  |
| 3326   | No file  | `14641c33e64d`  |
| 3321   | No file  | `14641c33e64d`  |
| 3314   | No file  | `14641c33e64d`  |
| 3303   | No file  | `14641c33e64d`  |
| 3302   | No file  | `14641c33e64d`  |
| 3293   | No file  | `14641c33e64d`  |
| 3283   | No file  | `14641c33e64d`  |
| 3275   | No file  | `14641c33e64d`  |
| 3267   | No file  | `14641c33e64d`  |
| 3258   | No file  | `14641c33e64d`  |
| 3251   | No file  | `14641c33e64d`  |
| 3242   | No file  | `14641c33e64d`  |
| 3235   | No file  | `14641c33e64d`  |
| 3229   | No file  | `14641c33e64d`  |
| 3212   | No file  | `14641c33e64d`  |
| 3203   | No file  | `14641c33e64d`  |
| 3193   | No file  | `14641c33e64d`  |
| 3186   | No file  | `14641c33e64d`  |
| 3177   | No file  | `14641c33e64d`  |
| 3169   | No file  | `14641c33e64d`  |
| 3158   | No file  | `14641c33e64d`  |
| 3151   | No file  | `14641c33e64d`  |
| 3144   | No file  | `14641c33e64d`  |
| 3133   | No file  | `14641c33e64d`  |
| 3125   | No file  | `14641c33e64d`  |
| 3118   | No file  | `14641c33e64d`  |
| 3111   | No file  | `14641c33e64d`  |
| 3103   | No file  | `14641c33e64d`  |
| 3095   | No file  | `14641c33e64d`  |
| 3086   | No file  | `14641c33e64d`  |
| 3072   | No file  | `14641c33e64d`  |
| 3062   | No file  | `14641c33e64d`  |
| 3052   | No file  | `14641c33e64d`  |
| 3045   | No file  | `14641c33e64d`  |
| 3037   | No file  | `14641c33e64d`  |
| 3030   | No file  | `14641c33e64d`  |
| 3021   | No file  | `14641c33e64d`  |
| 3012   | No file  | `14641c33e64d`  |
| 3002   | No file  | `14641c33e64d`  |
| 2995   | No file  | `14641c33e64d`  |
| 2987   | No file  | `14641c33e64d`  |
| 2978   | No file  | `14641c33e64d`  |
| 2970   | No file  | `14641c33e64d`  |
| 2959   | No file  | `14641c33e64d`  |
| 2951   | No file  | `14641c33e64d`  |
| 2942   | No file  | `14641c33e64d`  |
| 2935   | No file  | `14641c33e64d`  |
| 2932   | No file  | `14641c33e64d`  |
| 2923   | No file  | `14641c33e64d`  |
| 2919   | No file  | `14641c33e64d`  |
| 2907   | No file  | `14641c33e64d`  |
| 2900   | No file  | `14641c33e64d`  |
| 2891   | No file  | `14641c33e64d`  |
| 2882   | No file  | `14641c33e64d`  |
| 2872   | No file  | `14641c33e64d`  |
| 2863   | No file  | `14641c33e64d`  |
| 2855   | No file  | `14641c33e64d`  |
| 2849   | No file  | `14641c33e64d`  |
| 2844   | No file  | `14641c33e64d`  |
| 2834   | No file  | `14641c33e64d`  |
| 2825   | No file  | `14641c33e64d`  |
| 2819   | No file  | `14641c33e64d`  |
| 2811   | No file  | `14641c33e64d`  |
| 2803   | No file  | `14641c33e64d`  |
| 2794   | No file  | `14641c33e64d`  |
| 2783   | No file  | `14641c33e64d`  |
| 2774   | No file  | `14641c33e64d`  |
| 2765   | No file  | `14641c33e64d`  |
| 2756   | No file  | `14641c33e64d`  |
| 2750   | No file  | `14641c33e64d`  |
| 2743   | No file  | `14641c33e64d`  |
| 2736   | No file  | `14641c33e64d`  |
| 2726   | No file  | `14641c33e64d`  |
| 2717   | No file  | `14641c33e64d`  |
| 2709   | No file  | `14641c33e64d`  |
| 2703   | No file  | `14641c33e64d`  |
| 2695   | No file  | `14641c33e64d`  |
| 2684   | No file  | `14641c33e64d`  |
| 2672   | No file  | `14641c33e64d`  |
| 2665   | No file  | `14641c33e64d`  |
| 2657   | No file  | `14641c33e64d`  |
| 2649   | No file  | `14641c33e64d`  |
| 2644   | No file  | `14641c33e64d`  |
| 2637   | No file  | `14641c33e64d`  |
| 2629   | No file  | `14641c33e64d`  |
| 2619   | No file  | `14641c33e64d`  |
| 2612   | No file  | `14641c33e64d`  |
| 2606   | No file  | `14641c33e64d`  |
| 2602   | No file  | `14641c33e64d`  |
| 2601   | No file  | `14641c33e64d`  |
| 2592   | No file  | `14641c33e64d`  |
| 2583   | No file  | `14641c33e64d`  |
| 2575   | No file  | `14641c33e64d`  |
| 2567   | No file  | `14641c33e64d`  |
| 2560   | No file  | `14641c33e64d`  |
| 2553   | Layout 2 | `14641c33e64d`  |
| 2545   | Layout 2 | `14641c33e64d`  |
| 2538   | Layout 2 | `14641c33e64d`  |
| 2529   | Layout 2 | `14641c33e64d`  |
| 2519   | Layout 2 | `14641c33e64d`  |
| 2513   | Layout 2 | `14641c33e64d`  |
| 2510   | Layout 2 | `14641c33e64d`  |
| 2507   | Layout 2 | `14641c33e64d`  |
| 2503   | Layout 2 | `14641c33e64d`  |
| 2498   | Layout 2 | `14641c33e64d`  |
| 2492   | Layout 2 | `14641c33e64d`  |
| 2487   | Layout 2 | `14641c33e64d`  |
| 2480   | Layout 2 | `14641c33e64d`  |
| 2474   | Layout 2 | `14641c33e64d`  |
| 2468   | Layout 2 | `14641c33e64d`  |
| 2460   | Layout 2 | `14641c33e64d`  |
| 2453   | Layout 2 | `14641c33e64d`  |
| 2444   | Layout 2 | `14641c33e64d`  |
| 2438   | Layout 2 | `14641c33e64d`  |
| 2434   | Layout 2 | `14641c33e64d`  |
| 2429   | Layout 2 | `14641c33e64d`  |
| 2421   | Layout 2 | `14641c33e64d`  |
| 2414   | Layout 2 | `14641c33e64d`  |
| 2407   | Layout 2 | `14641c33e64d`  |
| 2401   | Layout 2 | `14641c33e64d`  |
| 2397   | Layout 2 | `14641c33e64d`  |
| 2393   | Layout 2 | `14641c33e64d`  |
| 2384   | Layout 2 | `14641c33e64d`  |
| 2378   | Layout 2 | `14641c33e64d`  |
| 2372   | Layout 2 | `14641c33e64d`  |
| 2358   | Layout 2 | `14641c33e64d`  |
| 2352   | Layout 2 | `14641c33e64d`  |
| 2347   | Layout 2 | `14641c33e64d`  |
| 2343   | Layout 2 | `14641c33e64d`  |
| 2335   | Layout 2 | `14641c33e64d`  |
| 2327   | Layout 2 | `14641c33e64d`  |
| 2324   | Layout 2 | `14641c33e64d`  |
| 2319   | Layout 2 | `14641c33e64d`  |
| 2313   | Layout 2 | `14641c33e64d`  |
| 2308   | Layout 2 | `14641c33e64d`  |
| 2302   | Layout 2 | `14641c33e64d`  |
| 2295   | Layout 2 | `14641c33e64d`  |
| 2290   | Layout 2 | `14641c33e64d`  |
| 2284   | Layout 2 | `14641c33e64d`  |
| 2276   | Layout 2 | `14641c33e64d`  |
| 2269   | Layout 2 | `14641c33e64d`  |
| 2259   | Layout 2 | `14641c33e64d`  |
| 2250   | Layout 2 | `14641c33e64d`  |
| 2243   | Layout 2 | `14641c33e64d`  |
| 2235   | Layout 2 | `14641c33e64d`  |
| 2229   | Layout 2 | `14641c33e64d`  |
| 2224   | Layout 2 | `14641c33e64d`  |
| 2218   | Layout 2 | `14641c33e64d`  |
| 2215   | Layout 2 | `14641c33e64d`  |
| 2207   | Layout 2 | `14641c33e64d`  |
| 2203   | Layout 2 | `14641c33e64d`  |
| 2196   | Layout 2 | `14641c33e64d`  |
| 2192   | Layout 2 | `14641c33e64d`  |
| 2189   | Layout 2 | `14641c33e64d`  |
| 2183   | Layout 2 | `14641c33e64d`  |
| 2179   | Layout 2 | `14641c33e64d`  |
| 2171   | Layout 2 | `14641c33e64d`  |
| 2163   | Layout 2 | `14641c33e64d`  |
| 2156   | Layout 2 | `14641c33e64d`  |
| 2151   | Layout 2 | `14641c33e64d`  |
| 2147   | Layout 2 | `14641c33e64d`  |
| 2142   | Layout 2 | `14641c33e64d`  |
| 2138   | Layout 2 | `14641c33e64d`  |
| 2134   | Layout 2 | `14641c33e64d`  |
| 2130   | Layout 2 | `14641c33e64d`  |
| 2122   | Layout 2 | `14641c33e64d`  |
| 2107   | Layout 2 | `14641c33e64d`  |
| 2098   | Layout 2 | `14641c33e64d`  |
| 2089   | Layout 2 | `14641c33e64d`  |
| 2081   | Layout 2 | `14641c33e64d`  |
| 2073   | Layout 2 | `14641c33e64d`  |
| 2067   | Layout 2 | `14641c33e64d`  |
| 2063   | Layout 2 | `14641c33e64d`  |
| 2059   | Layout 2 | `14641c33e64d`  |
| 2052   | Layout 2 | `14641c33e64d`  |
| 2044   | Layout 2 | `14641c33e64d`  |
| 2039   | Layout 2 | `14641c33e64d`  |
| 2032   | Layout 2 | `14641c33e64d`  |
| 2025   | Layout 2 | `14641c33e64d`  |
| 2011   | Layout 2 | `14641c33e64d`  |
| 2005   | Layout 2 | `14641c33e64d`  |
| 2000   | Layout 2 | `14641c33e64d`  |
| 1996   | Layout 2 | `14641c33e64d`  |
| 1991   | Layout 2 | `14641c33e64d`  |
| 1985   | Layout 2 | `14641c33e64d`  |
| 1980   | Layout 2 | `14641c33e64d`  |
| 1969   | Layout 2 | `14641c33e64d`  |
| 1964   | Layout 2 | `14641c33e64d`  |
| 1958   | Layout 2 | `14641c33e64d`  |
| 1950   | Layout 2 | `14641c33e64d`  |
| 1945   | Layout 2 | `14641c33e64d`  |
| 1937   | Layout 2 | `14641c33e64d`  |
| 1933   | Layout 2 | `14641c33e64d`  |
| 1927   | Layout 2 | `14641c33e64d`  |
| 1921   | Layout 2 | `14641c33e64d`  |
| 1914   | Layout 2 | `14641c33e64d`  |
| 1908   | Layout 2 | `14641c33e64d`  |
| 1897   | Layout 2 | `14641c33e64d`  |
| 1892   | Layout 2 | `14641c33e64d`  |
| 1886   | Layout 2 | `14641c33e64d`  |
| 1881   | Layout 2 | `14641c33e64d`  |
| 1871   | Layout 2 | `14641c33e64d`  |
| 1866   | Layout 2 | `14641c33e64d`  |
| 1862   | Layout 2 | `14641c33e64d`  |
| 1854   | Layout 2 | `14641c33e64d`  |
| 1846   | Layout 2 | `14641c33e64d`  |
| 1838   | Layout 2 | `14641c33e64d`  |
| 1832   | Layout 2 | `14641c33e64d`  |
| 1826   | Layout 2 | `14641c33e64d`  |
| 1822   | Layout 2 | `14641c33e64d`  |
| 1818   | Layout 2 | `14641c33e64d`  |
| 1804   | Layout 2 | `14641c33e64d`  |
| 1794   | Layout 2 | `14641c33e64d`  |
| 1790   | Layout 2 | `14641c33e64d`  |
| 1784   | Layout 2 | `14641c33e64d`  |
| 1774   | Layout 2 | `14641c33e64d`  |
| 1771   | Layout 2 | `14641c33e64d`  |
| 1762   | Layout 2 | `14641c33e64d`  |
| 1759   | Layout 2 | `14641c33e64d`  |
| 1754   | Layout 2 | `14641c33e64d`  |
| 1749   | Layout 2 | `14641c33e64d`  |
| 1743   | Layout 2 | `14641c33e64d`  |
| 1737   | Layout 2 | `14641c33e64d`  |
| 1731   | Layout 2 | `14641c33e64d`  |
| 1725   | Layout 2 | `14641c33e64d`  |
| 1717   | Layout 2 | `14641c33e64d`  |
| 1710   | Layout 2 | `14641c33e64d`  |
| 1704   | Layout 2 | `14641c33e64d`  |
| 1698   | Layout 2 | `14641c33e64d`  |
| 1690   | Layout 2 | `14641c33e64d`  |
| 1685   | Layout 2 | `14641c33e64d`  |
| 1680   | Layout 2 | `14641c33e64d`  |
| 1674   | Layout 2 | `14641c33e64d`  |
| 1668   | Layout 2 | `14641c33e64d`  |
| 1659   | Layout 2 | `14641c33e64d`  |
| 1649   | Layout 2 | `14641c33e64d`  |
| 1642   | Layout 2 | `14641c33e64d`  |
| 1636   | Layout 2 | `14641c33e64d`  |
| 1628   | Layout 2 | `14641c33e64d`  |
| 1622   | Layout 2 | `14641c33e64d`  |
| 1614   | Layout 2 | `14641c33e64d`  |
| 1608   | Layout 2 | `14641c33e64d`  |
| 1602   | Layout 2 | `14641c33e64d`  |
| 1598   | Layout 2 | `14641c33e64d`  |
| 1594   | Layout 2 | `14641c33e64d`  |
| 1590   | Layout 2 | `14641c33e64d`  |
| 1587   | Layout 2 | `14641c33e64d`  |
| 1584   | Layout 2 | `14641c33e64d`  |
| 1579   | Layout 2 | `14641c33e64d`  |
| 1572   | Layout 2 | `14641c33e64d`  |
| 1565   | Layout 2 | `14641c33e64d`  |
| 1559   | Layout 2 | `14641c33e64d`  |
| 1554   | Layout 2 | `14641c33e64d`  |
| 1547   | Layout 2 | `14641c33e64d`  |
| 1537   | Layout 2 | `14641c33e64d`  |
| 1529   | Layout 2 | `14641c33e64d`  |
| 1524   | Layout 2 | `14641c33e64d`  |
| 1519   | Layout 2 | `14641c33e64d`  |
| 1509   | Layout 2 | `14641c33e64d`  |
| 1506   | Layout 2 | `14641c33e64d`  |
| 1504   | Layout 2 | `14641c33e64d`  |
| 1500   | Layout 2 | `14641c33e64d`  |
| 1493   | Layout 2 | `14641c33e64d`  |
| 1489   | Layout 2 | `14641c33e64d`  |
| 1485   | Layout 2 | `14641c33e64d`  |
| 1481   | Layout 2 | `14641c33e64d`  |
| 1474   | Layout 2 | `14641c33e64d`  |
| 1466   | Layout 2 | `14641c33e64d`  |
| 1462   | Layout 2 | `14641c33e64d`  |
| 1459   | Layout 2 | `14641c33e64d`  |
| 1453   | Layout 2 | `14641c33e64d`  |
| 1450   | Layout 2 | `14641c33e64d`  |
| 1445   | Layout 2 | `14641c33e64d`  |
| 1439   | Layout 2 | `14641c33e64d`  |
| 1433   | Layout 2 | `14641c33e64d`  |
| 1430   | Layout 2 | `14641c33e64d`  |
| 1426   | Layout 2 | `14641c33e64d`  |
| 1421   | Layout 2 | `14641c33e64d`  |
| 1417   | Layout 2 | `14641c33e64d`  |
| 1416   | Layout 2 | `14641c33e64d`  |
| 1409   | Layout 2 | `14641c33e64d`  |
| 1405   | Layout 2 | `14641c33e64d`  |
| 1401   | Layout 2 | `14641c33e64d`  |
| 1396   | Layout 2 | `14641c33e64d`  |
| 1391   | Layout 2 | `14641c33e64d`  |
| 1390   | Layout 2 | `14641c33e64d`  |
| 1386   | Layout 2 | `14641c33e64d`  |
| 1381   | Layout 2 | `14641c33e64d`  |
| 1379   | Layout 2 | `14641c33e64d`  |
| 1372   | Layout 2 | `14641c33e64d`  |
| 1366   | Layout 2 | `14641c33e64d`  |
| 1364   | Layout 2 | `14641c33e64d`  |
| 1363   | Layout 2 | `14641c33e64d`  |
| 1360   | Layout 2 | `14641c33e64d`  |
| 1358   | Layout 2 | `14641c33e64d`  |
| 1355   | Layout 2 | `14641c33e64d`  |
| 1351   | Layout 2 | `14641c33e64d`  |
| 1348   | Layout 2 | `14641c33e64d`  |
| 1346   | Layout 2 | `14641c33e64d`  |
| 1341   | Layout 2 | `14641c33e64d`  |
| 1340   | Layout 2 | `14641c33e64d`  |
| 1338   | Layout 2 | `14641c33e64d`  |
| 1335   | Layout 2 | `14641c33e64d`  |
| 1333   | Layout 2 | `14641c33e64d`  |
| 1329   | Layout 2 | `14641c33e64d`  |
| 1327   | Layout 2 | `14641c33e64d`  |
| 1324   | Layout 2 | `14641c33e64d`  |
| 1321   | Layout 2 | `14641c33e64d`  |
| 1319   | Layout 2 | `14641c33e64d`  |
| 1318   | Layout 2 | `14641c33e64d`  |
| 1316   | Layout 2 | `14641c33e64d`  |
| 1313   | Layout 2 | `14641c33e64d`  |
| 1311   | Layout 2 | `14641c33e64d`  |
| 1309   | Layout 2 | `14641c33e64d`  |
| 1304   | Layout 2 | `14641c33e64d`  |
| 1292   | Layout 2 | `14641c33e64d`  |
| 1286   | Layout 2 | `14641c33e64d`  |
| 1280   | Layout 2 | `14641c33e64d`  |
| 1276   | Layout 2 | `14641c33e64d`  |
| 1267   | Layout 2 | `14641c33e64d`  |
| 1261   | Layout 2 | `14641c33e64d`  |
| 1256   | Layout 2 | `14641c33e64d`  |
| 1250   | Layout 2 | `14641c33e64d`  |
| 1246   | Layout 2 | `14641c33e64d`  |
| 1239   | Layout 2 | `14641c33e64d`  |
| 1230   | Layout 2 | `14641c33e64d`  |
| 1226   | Layout 2 | `14641c33e64d`  |
| 1220   | Layout 2 | `14641c33e64d`  |
| 1217   | Layout 2 | `14641c33e64d`  |
| 1211   | Layout 2 | `14641c33e64d`  |
| 1210   | Layout 2 | `14641c33e64d`  |
| 1208   | Layout 2 | `14641c33e64d`  |
| 1203   | Layout 2 | `14641c33e64d`  |
| 1197   | Layout 2 | `14641c33e64d`  |
| 1194   | Layout 2 | `14641c33e64d`  |
| 1192   | Layout 2 | `14641c33e64d`  |
| 1187   | Layout 2 | `14641c33e64d`  |
| 1183   | Layout 2 | `14641c33e64d`  |
| 1177   | Layout 2 | `14641c33e64d`  |
| 1173   | Layout 2 | `14641c33e64d`  |
| 1167   | Layout 2 | `14641c33e64d`  |
| 1164   | Layout 2 | `14641c33e64d`  |
| 1156   | Layout 2 | `14641c33e64d`  |
| 1149   | Layout 2 | `14641c33e64d`  |
| 1144   | Layout 2 | `14641c33e64d`  |
| 1137   | Layout 2 | `14641c33e64d`  |
| 1132   | Layout 2 | `14641c33e64d`  |
| 1127   | Layout 2 | `14641c33e64d`  |
| 1122   | Layout 2 | `14641c33e64d`  |
| 1118   | Layout 2 | `14641c33e64d`  |
| 1114   | Layout 2 | `14641c33e64d`  |
| 1109   | Layout 2 | `14641c33e64d`  |
| 1102   | Layout 2 | `14641c33e64d`  |
| 1096   | Layout 2 | `14641c33e64d`  |
| 1088   | Layout 2 | `14641c33e64d`  |
| 1081   | Layout 2 | `14641c33e64d`  |
| 1076   | Layout 2 | `14641c33e64d`  |
| 1069   | Layout 2 | `14641c33e64d`  |
| 1064   | Layout 2 | `14641c33e64d`  |
| 1058   | Layout 2 | `14641c33e64d`  |
| 1051   | Layout 2 | `14641c33e64d`  |
| 1044   | Layout 2 | `14641c33e64d`  |
| 1036   | Layout 2 | `14641c33e64d`  |
| 1026   | Layout 2 | `14641c33e64d`  |
| 1016   | Layout 2 | `14641c33e64d`  |
| 1009   | Layout 2 | `14641c33e64d`  |
| 1005   | Layout 2 | `14641c33e64d`  |
| 1000   | Layout 2 | `14641c33e64d`  |
| 998    | Layout 2 | `14641c33e64d`  |
| 990    | Layout 2 | `14641c33e64d`  |
| 979    | Layout 2 | `14641c33e64d`  |
| 972    | Layout 2 | `14641c33e64d`  |
| 963    | Layout 2 | `14641c33e64d`  |
| 955    | Layout 2 | `14641c33e64d`  |
| 946    | Layout 2 | `14641c33e64d`  |
| 938    | Layout 2 | `14641c33e64d`  |
| 927    | Layout 2 | `14641c33e64d`  |
| 911    | Layout 2 | `14641c33e64d`  |
| 904    | Layout 2 | `14641c33e64d`  |
| 899    | Layout 2 | `14641c33e64d`  |
| 894    | Layout 2 | `14641c33e64d`  |
| 885    | Layout 2 | `14641c33e64d`  |
| 879    | Layout 2 | `14641c33e64d`  |
| 872    | Layout 2 | `14641c33e64d`  |
| 864    | Layout 2 | `14641c33e64d`  |
| 855    | Layout 2 | `14641c33e64d`  |
| 853    | Layout 2 | `14641c33e64d`  |
| 845    | Layout 2 | `14641c33e64d`  |
| 837    | Layout 2 | `14641c33e64d`  |
| 829    | Layout 2 | `14641c33e64d`  |
| 822    | Layout 2 | `14641c33e64d`  |
| 814    | Layout 2 | `14641c33e64d`  |
| 805    | Layout 2 | `14641c33e64d`  |
| 794    | Layout 1 | `14641c33e64d`  |
| 787    | Layout 1 | `14641c33e64d`  |
| 780    | Layout 1 | `14641c33e64d`  |
| 771    | Layout 1 | `14641c33e64d`  |
| 760    | Layout 1 | `14641c33e64d`  |
| 748    | Layout 1 | `14641c33e64d`  |
| 741    | Layout 1 | `14641c33e64d`  |
| 736    | Layout 1 | `14641c33e64d`  |
| 731    | Layout 1 | `14641c33e64d`  |
| 723    | Layout 1 | `14641c33e64d`  |
| 711    | Layout 1 | `14641c33e64d`  |
| 707    | No file  | `14641c33e64d`  |
| 697    | No file  | `14641c33e64d`  |
| 689    | No file  | `14641c33e64d`  |
| 683    | No file  | `14641c33e64d`  |
| 678    | No file  | `14641c33e64d`  |
| 670    | No file  | `14641c33e64d`  |
| 661    | No file  | `14641c33e64d`  |
| 656    | No file  | `14641c33e64d`  |
| 652    | No file  | `14641c33e64d`  |
| 643    | No file  | `14641c33e64d`  |
| 637    | No file  | `14641c33e64d`  |
| 630    | No file  | `14641c33e64d`  |
| 627    | No file  | `14641c33e64d`  |
| 621    | No file  | `14641c33e64d`  |
| 617    | No file  | `14641c33e64d`  |
| 615    | No file  | `14641c33e64d`  |
| 606    | No file  | `14641c33e64d`  |
| 599    | No file  | `14641c33e64d`  |
| 592    | No file  | `14641c33e64d`  |
| 586    | No file  | `14641c33e64d`  |
| 577    | No file  | `14641c33e64d`  |
| 569    | No file  | `14641c33e64d`  |
| 561    | No file  | `14641c33e64d`  |
| 554    | No file  | `14641c33e64d`  |
| 542    | No file  | `14641c33e64d`  |
| 532    | No file  | `14641c33e64d`  |
| 531    | No file  | `14641c33e64d`  |
| 526    | No file  | `14641c33e64d`  |
| 521    | No file  | `14641c33e64d`  |
| 517    | No file  | `14641c33e64d`  |
| 510    | No file  | `14641c33e64d`  |
| 508    | No file  | `14641c33e64d`  |
| 504    | No file  | `14641c33e64d`  |
| 497    | No file  | `14641c33e64d`  |
| 491    | No file  | `14641c33e64d`  |
| 485    | No file  | `14641c33e64d`  |
| 478    | No file  | `14641c33e64d`  |
| 472    | No file  | `14641c33e64d`  |
| 466    | No file  | `14641c33e64d`  |
| 457    | No file  | `14641c33e64d`  |
| 452    | No file  | `14641c33e64d`  |
| 449    | No file  | `14641c33e64d`  |
| 435    | No file  | `14641c33e64d`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type         | Field                  | Notes                                                        |
| ------------------- | ------------ | ---------------------- | ------------------------------------------------------------ |
| `+0x00`             | char[4]      | magic                  | ASCII `PABR`                                                 |
| `+0x04`             | i32          | player_level           | `PlayerLevel`: lowest character level                        |
| `+0x08`             | i64          | money_condition        | `MoneyCondition`: Silver the registration needs              |
| `+0x10`             | f32          | weapon_condition       | `WeaponCondition`: AP plus DP with the main weapon           |
| `+0x14`             | f32          | awake_weapon_condition | `AwakeWeaponCondition`: AP plus DP with the awakening weapon |
| `+0x18`             | String Table | string_table           | See String Table                                             |
| `string_table+0x00` | u32          | table_start            | Offset of the string table, where the values end             |
| `string_table+0x04` | u32          | zero                   | Always `0`                                                   |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 1

The same record with no `PABR` magic, string table or trailer.

### File Layout

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | i32  | player_level           |       |
| `+0x04` | i64  | money_condition        |       |
| `+0x0C` | f32  | weapon_condition       |       |
| `+0x10` | f32  | awake_weapon_condition |       |

## Field Names

The names are the four columns of the `Election_Table` sheet of the version
1784 server datasheets, in the order of the file. Its row holds `61`,
`100000000`, `530` and `532`. The game code of client 1784 checks each field
and names the level and both weapon values in its error texts as the sheet
does. It calls the Silver `canRegisterMoney`. The level must be 60 or more and
the other three must not be negative.

The comments of the sheet give the meaning: the level a candidate needs, the
Silver a registration needs, and the sum of AP and DP. Reaching one of the
two weapon values is enough. The client files hold no value to compare.

## Notes

- The LOC of client 1784 has texts for the window, such as "You have failed
  to register as a Candidate." (LOC type 37).
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_bss/pabr_values/older_client_tables.py`.
