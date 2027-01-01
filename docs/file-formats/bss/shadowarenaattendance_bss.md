# `shadowarenaattendance.bss` Format

## Purpose

The Shadow Arena attendance event: its title, period and the reward of each
day. Clients 1462 to 1771 hold one event with 28 daily rewards. Clients 1774
to 2107 hold the event without rewards, clients 2122 to 2923 neither, and
the file is gone from client 2932.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------------- | ----- | -------------- | --------- |
| 1      | 1462 and later | `shadowarenaattendance.bss` | 24    | 1 String Table | 4         |

| Layout | File                        | Known         | Unknown    |
| ------ | --------------------------- | ------------- | ---------- |
| 1      | `shadowarenaattendance.bss` | 24 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `f52108e24e15`  |
| 3561   | No file  | `f52108e24e15`  |
| 3537   | No file  | `f52108e24e15`  |
| 3483   | No file  | `f52108e24e15`  |
| 3482   | No file  | `f52108e24e15`  |
| 3474   | No file  | `f52108e24e15`  |
| 3473   | No file  | `f52108e24e15`  |
| 3464   | No file  | `f52108e24e15`  |
| 3458   | No file  | `f52108e24e15`  |
| 3454   | No file  | `f52108e24e15`  |
| 3444   | No file  | `f52108e24e15`  |
| 3435   | No file  | `f52108e24e15`  |
| 3426   | No file  | `f52108e24e15`  |
| 3418   | No file  | `f52108e24e15`  |
| 3412   | No file  | `f52108e24e15`  |
| 3402   | No file  | `f52108e24e15`  |
| 3396   | No file  | `f52108e24e15`  |
| 3387   | No file  | `f52108e24e15`  |
| 3381   | No file  | `f52108e24e15`  |
| 3373   | No file  | `f52108e24e15`  |
| 3364   | No file  | `f52108e24e15`  |
| 3356   | No file  | `f52108e24e15`  |
| 3349   | No file  | `f52108e24e15`  |
| 3342   | No file  | `f52108e24e15`  |
| 3335   | No file  | `f52108e24e15`  |
| 3326   | No file  | `f52108e24e15`  |
| 3321   | No file  | `f52108e24e15`  |
| 3314   | No file  | `f52108e24e15`  |
| 3303   | No file  | `f52108e24e15`  |
| 3302   | No file  | `f52108e24e15`  |
| 3293   | No file  | `f52108e24e15`  |
| 3283   | No file  | `f52108e24e15`  |
| 3275   | No file  | `f52108e24e15`  |
| 3267   | No file  | `f52108e24e15`  |
| 3258   | No file  | `f52108e24e15`  |
| 3251   | No file  | `f52108e24e15`  |
| 3242   | No file  | `f52108e24e15`  |
| 3235   | No file  | `f52108e24e15`  |
| 3229   | No file  | `f52108e24e15`  |
| 3212   | No file  | `f52108e24e15`  |
| 3203   | No file  | `f52108e24e15`  |
| 3193   | No file  | `f52108e24e15`  |
| 3186   | No file  | `f52108e24e15`  |
| 3177   | No file  | `f52108e24e15`  |
| 3169   | No file  | `f52108e24e15`  |
| 3158   | No file  | `f52108e24e15`  |
| 3151   | No file  | `f52108e24e15`  |
| 3144   | No file  | `f52108e24e15`  |
| 3133   | No file  | `f52108e24e15`  |
| 3125   | No file  | `f52108e24e15`  |
| 3118   | No file  | `f52108e24e15`  |
| 3111   | No file  | `f52108e24e15`  |
| 3103   | No file  | `f52108e24e15`  |
| 3095   | No file  | `f52108e24e15`  |
| 3086   | No file  | `f52108e24e15`  |
| 3072   | No file  | `f52108e24e15`  |
| 3062   | No file  | `f52108e24e15`  |
| 3052   | No file  | `f52108e24e15`  |
| 3045   | No file  | `f52108e24e15`  |
| 3037   | No file  | `f52108e24e15`  |
| 3030   | No file  | `f52108e24e15`  |
| 3021   | No file  | `f52108e24e15`  |
| 3012   | No file  | `f52108e24e15`  |
| 3002   | No file  | `f52108e24e15`  |
| 2995   | No file  | `f52108e24e15`  |
| 2987   | No file  | `f52108e24e15`  |
| 2978   | No file  | `f52108e24e15`  |
| 2970   | No file  | `f52108e24e15`  |
| 2959   | No file  | `f52108e24e15`  |
| 2951   | No file  | `f52108e24e15`  |
| 2942   | No file  | `f52108e24e15`  |
| 2935   | No file  | `f52108e24e15`  |
| 2932   | No file  | `f52108e24e15`  |
| 2923   | Layout 1 | `f52108e24e15`  |
| 2919   | Layout 1 | `f52108e24e15`  |
| 2907   | Layout 1 | `f52108e24e15`  |
| 2900   | Layout 1 | `f52108e24e15`  |
| 2891   | Layout 1 | `f52108e24e15`  |
| 2882   | Layout 1 | `f52108e24e15`  |
| 2872   | Layout 1 | `f52108e24e15`  |
| 2863   | Layout 1 | `f52108e24e15`  |
| 2855   | Layout 1 | `f52108e24e15`  |
| 2849   | Layout 1 | `f52108e24e15`  |
| 2844   | Layout 1 | `f52108e24e15`  |
| 2834   | Layout 1 | `f52108e24e15`  |
| 2825   | Layout 1 | `f52108e24e15`  |
| 2819   | Layout 1 | `f52108e24e15`  |
| 2811   | Layout 1 | `f52108e24e15`  |
| 2803   | Layout 1 | `f52108e24e15`  |
| 2794   | Layout 1 | `f52108e24e15`  |
| 2783   | Layout 1 | `f52108e24e15`  |
| 2774   | Layout 1 | `f52108e24e15`  |
| 2765   | Layout 1 | `f52108e24e15`  |
| 2756   | Layout 1 | `f52108e24e15`  |
| 2750   | Layout 1 | `f52108e24e15`  |
| 2743   | Layout 1 | `f52108e24e15`  |
| 2736   | Layout 1 | `f52108e24e15`  |
| 2726   | Layout 1 | `f52108e24e15`  |
| 2717   | Layout 1 | `f52108e24e15`  |
| 2709   | Layout 1 | `f52108e24e15`  |
| 2703   | Layout 1 | `f52108e24e15`  |
| 2695   | Layout 1 | `f52108e24e15`  |
| 2684   | Layout 1 | `f52108e24e15`  |
| 2672   | Layout 1 | `f52108e24e15`  |
| 2665   | Layout 1 | `f52108e24e15`  |
| 2657   | Layout 1 | `f52108e24e15`  |
| 2649   | Layout 1 | `f52108e24e15`  |
| 2644   | Layout 1 | `f52108e24e15`  |
| 2637   | Layout 1 | `f52108e24e15`  |
| 2629   | Layout 1 | `f52108e24e15`  |
| 2619   | Layout 1 | `f52108e24e15`  |
| 2612   | Layout 1 | `f52108e24e15`  |
| 2606   | Layout 1 | `f52108e24e15`  |
| 2602   | Layout 1 | `f52108e24e15`  |
| 2601   | Layout 1 | `f52108e24e15`  |
| 2592   | Layout 1 | `f52108e24e15`  |
| 2583   | Layout 1 | `f52108e24e15`  |
| 2575   | Layout 1 | `f52108e24e15`  |
| 2567   | Layout 1 | `f52108e24e15`  |
| 2560   | Layout 1 | `f52108e24e15`  |
| 2553   | Layout 1 | `f52108e24e15`  |
| 2545   | Layout 1 | `f52108e24e15`  |
| 2538   | Layout 1 | `f52108e24e15`  |
| 2529   | Layout 1 | `f52108e24e15`  |
| 2519   | Layout 1 | `f52108e24e15`  |
| 2513   | Layout 1 | `f52108e24e15`  |
| 2510   | Layout 1 | `f52108e24e15`  |
| 2507   | Layout 1 | `f52108e24e15`  |
| 2503   | Layout 1 | `f52108e24e15`  |
| 2498   | Layout 1 | `f52108e24e15`  |
| 2492   | Layout 1 | `f52108e24e15`  |
| 2487   | Layout 1 | `f52108e24e15`  |
| 2480   | Layout 1 | `f52108e24e15`  |
| 2474   | Layout 1 | `f52108e24e15`  |
| 2468   | Layout 1 | `f52108e24e15`  |
| 2460   | Layout 1 | `f52108e24e15`  |
| 2453   | Layout 1 | `f52108e24e15`  |
| 2444   | Layout 1 | `f52108e24e15`  |
| 2438   | Layout 1 | `f52108e24e15`  |
| 2434   | Layout 1 | `f52108e24e15`  |
| 2429   | Layout 1 | `f52108e24e15`  |
| 2421   | Layout 1 | `f52108e24e15`  |
| 2414   | Layout 1 | `f52108e24e15`  |
| 2407   | Layout 1 | `f52108e24e15`  |
| 2401   | Layout 1 | `f52108e24e15`  |
| 2397   | Layout 1 | `f52108e24e15`  |
| 2393   | Layout 1 | `f52108e24e15`  |
| 2384   | Layout 1 | `f52108e24e15`  |
| 2378   | Layout 1 | `f52108e24e15`  |
| 2372   | Layout 1 | `f52108e24e15`  |
| 2358   | Layout 1 | `f52108e24e15`  |
| 2352   | Layout 1 | `f52108e24e15`  |
| 2347   | Layout 1 | `f52108e24e15`  |
| 2343   | Layout 1 | `f52108e24e15`  |
| 2335   | Layout 1 | `f52108e24e15`  |
| 2327   | Layout 1 | `f52108e24e15`  |
| 2324   | Layout 1 | `f52108e24e15`  |
| 2319   | Layout 1 | `f52108e24e15`  |
| 2313   | Layout 1 | `f52108e24e15`  |
| 2308   | Layout 1 | `f52108e24e15`  |
| 2302   | Layout 1 | `f52108e24e15`  |
| 2295   | Layout 1 | `f52108e24e15`  |
| 2290   | Layout 1 | `f52108e24e15`  |
| 2284   | Layout 1 | `f52108e24e15`  |
| 2276   | Layout 1 | `f52108e24e15`  |
| 2269   | Layout 1 | `f52108e24e15`  |
| 2259   | Layout 1 | `f52108e24e15`  |
| 2250   | Layout 1 | `f52108e24e15`  |
| 2243   | Layout 1 | `f52108e24e15`  |
| 2235   | Layout 1 | `f52108e24e15`  |
| 2229   | Layout 1 | `f52108e24e15`  |
| 2224   | Layout 1 | `f52108e24e15`  |
| 2218   | Layout 1 | `f52108e24e15`  |
| 2215   | Layout 1 | `f52108e24e15`  |
| 2207   | Layout 1 | `f52108e24e15`  |
| 2203   | Layout 1 | `f52108e24e15`  |
| 2196   | Layout 1 | `f52108e24e15`  |
| 2192   | Layout 1 | `f52108e24e15`  |
| 2189   | Layout 1 | `f52108e24e15`  |
| 2183   | Layout 1 | `f52108e24e15`  |
| 2179   | Layout 1 | `f52108e24e15`  |
| 2171   | Layout 1 | `f52108e24e15`  |
| 2163   | Layout 1 | `f52108e24e15`  |
| 2156   | Layout 1 | `f52108e24e15`  |
| 2151   | Layout 1 | `f52108e24e15`  |
| 2147   | Layout 1 | `f52108e24e15`  |
| 2142   | Layout 1 | `f52108e24e15`  |
| 2138   | Layout 1 | `f52108e24e15`  |
| 2134   | Layout 1 | `f52108e24e15`  |
| 2130   | Layout 1 | `f52108e24e15`  |
| 2122   | Layout 1 | `f52108e24e15`  |
| 2107   | Layout 1 | `f52108e24e15`  |
| 2098   | Layout 1 | `f52108e24e15`  |
| 2089   | Layout 1 | `f52108e24e15`  |
| 2081   | Layout 1 | `f52108e24e15`  |
| 2073   | Layout 1 | `f52108e24e15`  |
| 2067   | Layout 1 | `f52108e24e15`  |
| 2063   | Layout 1 | `f52108e24e15`  |
| 2059   | Layout 1 | `f52108e24e15`  |
| 2052   | Layout 1 | `f52108e24e15`  |
| 2044   | Layout 1 | `f52108e24e15`  |
| 2039   | Layout 1 | `f52108e24e15`  |
| 2032   | Layout 1 | `f52108e24e15`  |
| 2025   | Layout 1 | `f52108e24e15`  |
| 2011   | Layout 1 | `f52108e24e15`  |
| 2005   | Layout 1 | `f52108e24e15`  |
| 2000   | Layout 1 | `f52108e24e15`  |
| 1996   | Layout 1 | `f52108e24e15`  |
| 1991   | Layout 1 | `f52108e24e15`  |
| 1985   | Layout 1 | `f52108e24e15`  |
| 1980   | Layout 1 | `f52108e24e15`  |
| 1969   | Layout 1 | `f52108e24e15`  |
| 1964   | Layout 1 | `f52108e24e15`  |
| 1958   | Layout 1 | `f52108e24e15`  |
| 1950   | Layout 1 | `f52108e24e15`  |
| 1945   | Layout 1 | `f52108e24e15`  |
| 1937   | Layout 1 | `f52108e24e15`  |
| 1933   | Layout 1 | `f52108e24e15`  |
| 1927   | Layout 1 | `f52108e24e15`  |
| 1921   | Layout 1 | `f52108e24e15`  |
| 1914   | Layout 1 | `f52108e24e15`  |
| 1908   | Layout 1 | `f52108e24e15`  |
| 1897   | Layout 1 | `f52108e24e15`  |
| 1892   | Layout 1 | `f52108e24e15`  |
| 1886   | Layout 1 | `f52108e24e15`  |
| 1881   | Layout 1 | `f52108e24e15`  |
| 1871   | Layout 1 | `f52108e24e15`  |
| 1866   | Layout 1 | `f52108e24e15`  |
| 1862   | Layout 1 | `f52108e24e15`  |
| 1854   | Layout 1 | `f52108e24e15`  |
| 1846   | Layout 1 | `f52108e24e15`  |
| 1838   | Layout 1 | `f52108e24e15`  |
| 1832   | Layout 1 | `f52108e24e15`  |
| 1826   | Layout 1 | `f52108e24e15`  |
| 1822   | Layout 1 | `f52108e24e15`  |
| 1818   | Layout 1 | `f52108e24e15`  |
| 1804   | Layout 1 | `f52108e24e15`  |
| 1794   | Layout 1 | `f52108e24e15`  |
| 1790   | Layout 1 | `f52108e24e15`  |
| 1784   | Layout 1 | `f52108e24e15`  |
| 1774   | Layout 1 | `f52108e24e15`  |
| 1771   | Layout 1 | `f52108e24e15`  |
| 1762   | Layout 1 | `f52108e24e15`  |
| 1759   | Layout 1 | `f52108e24e15`  |
| 1754   | Layout 1 | `f52108e24e15`  |
| 1749   | Layout 1 | `f52108e24e15`  |
| 1743   | Layout 1 | `f52108e24e15`  |
| 1737   | Layout 1 | `f52108e24e15`  |
| 1731   | Layout 1 | `f52108e24e15`  |
| 1725   | Layout 1 | `f52108e24e15`  |
| 1717   | Layout 1 | `f52108e24e15`  |
| 1710   | Layout 1 | `f52108e24e15`  |
| 1704   | Layout 1 | `f52108e24e15`  |
| 1698   | Layout 1 | `f52108e24e15`  |
| 1690   | Layout 1 | `f52108e24e15`  |
| 1685   | Layout 1 | `f52108e24e15`  |
| 1680   | Layout 1 | `f52108e24e15`  |
| 1674   | Layout 1 | `f52108e24e15`  |
| 1668   | Layout 1 | `f52108e24e15`  |
| 1659   | Layout 1 | `f52108e24e15`  |
| 1649   | Layout 1 | `f52108e24e15`  |
| 1642   | Layout 1 | `f52108e24e15`  |
| 1636   | Layout 1 | `f52108e24e15`  |
| 1628   | Layout 1 | `f52108e24e15`  |
| 1622   | Layout 1 | `f52108e24e15`  |
| 1614   | Layout 1 | `f52108e24e15`  |
| 1608   | Layout 1 | `f52108e24e15`  |
| 1602   | Layout 1 | `f52108e24e15`  |
| 1598   | Layout 1 | `f52108e24e15`  |
| 1594   | Layout 1 | `f52108e24e15`  |
| 1590   | Layout 1 | `f52108e24e15`  |
| 1587   | Layout 1 | `f52108e24e15`  |
| 1584   | Layout 1 | `f52108e24e15`  |
| 1579   | Layout 1 | `f52108e24e15`  |
| 1572   | Layout 1 | `f52108e24e15`  |
| 1565   | Layout 1 | `f52108e24e15`  |
| 1559   | Layout 1 | `f52108e24e15`  |
| 1554   | Layout 1 | `f52108e24e15`  |
| 1547   | Layout 1 | `f52108e24e15`  |
| 1537   | Layout 1 | `f52108e24e15`  |
| 1529   | Layout 1 | `f52108e24e15`  |
| 1524   | Layout 1 | `f52108e24e15`  |
| 1519   | Layout 1 | `f52108e24e15`  |
| 1509   | Layout 1 | `f52108e24e15`  |
| 1506   | Layout 1 | `f52108e24e15`  |
| 1504   | Layout 1 | `f52108e24e15`  |
| 1500   | Layout 1 | `f52108e24e15`  |
| 1493   | Layout 1 | `f52108e24e15`  |
| 1489   | Layout 1 | `f52108e24e15`  |
| 1485   | Layout 1 | `f52108e24e15`  |
| 1481   | Layout 1 | `f52108e24e15`  |
| 1474   | Layout 1 | `f52108e24e15`  |
| 1466   | Layout 1 | `f52108e24e15`  |
| 1462   | Layout 1 | `f52108e24e15`  |
| 1459   | No file  | `f52108e24e15`  |
| 1453   | No file  | `f52108e24e15`  |
| 1450   | No file  | `f52108e24e15`  |
| 1445   | No file  | `f52108e24e15`  |
| 1439   | No file  | `f52108e24e15`  |
| 1433   | No file  | `f52108e24e15`  |
| 1430   | No file  | `f52108e24e15`  |
| 1426   | No file  | `f52108e24e15`  |
| 1421   | No file  | `f52108e24e15`  |
| 1417   | No file  | `f52108e24e15`  |
| 1416   | No file  | `f52108e24e15`  |
| 1409   | No file  | `f52108e24e15`  |
| 1405   | No file  | `f52108e24e15`  |
| 1401   | No file  | `f52108e24e15`  |
| 1396   | No file  | `f52108e24e15`  |
| 1391   | No file  | `f52108e24e15`  |
| 1390   | No file  | `f52108e24e15`  |
| 1386   | No file  | `f52108e24e15`  |
| 1381   | No file  | `f52108e24e15`  |
| 1379   | No file  | `f52108e24e15`  |
| 1372   | No file  | `f52108e24e15`  |
| 1366   | No file  | `f52108e24e15`  |
| 1364   | No file  | `f52108e24e15`  |
| 1363   | No file  | `f52108e24e15`  |
| 1360   | No file  | `f52108e24e15`  |
| 1358   | No file  | `f52108e24e15`  |
| 1355   | No file  | `f52108e24e15`  |
| 1351   | No file  | `f52108e24e15`  |
| 1348   | No file  | `f52108e24e15`  |
| 1346   | No file  | `f52108e24e15`  |
| 1341   | No file  | `f52108e24e15`  |
| 1340   | No file  | `f52108e24e15`  |
| 1338   | No file  | `f52108e24e15`  |
| 1335   | No file  | `f52108e24e15`  |
| 1333   | No file  | `f52108e24e15`  |
| 1329   | No file  | `f52108e24e15`  |
| 1327   | No file  | `f52108e24e15`  |
| 1324   | No file  | `f52108e24e15`  |
| 1321   | No file  | `f52108e24e15`  |
| 1319   | No file  | `f52108e24e15`  |
| 1318   | No file  | `f52108e24e15`  |
| 1316   | No file  | `f52108e24e15`  |
| 1313   | No file  | `f52108e24e15`  |
| 1311   | No file  | `f52108e24e15`  |
| 1309   | No file  | `f52108e24e15`  |
| 1304   | No file  | `f52108e24e15`  |
| 1292   | No file  | `f52108e24e15`  |
| 1286   | No file  | `f52108e24e15`  |
| 1280   | No file  | `f52108e24e15`  |
| 1276   | No file  | `f52108e24e15`  |
| 1267   | No file  | `f52108e24e15`  |
| 1261   | No file  | `f52108e24e15`  |
| 1256   | No file  | `f52108e24e15`  |
| 1250   | No file  | `f52108e24e15`  |
| 1246   | No file  | `f52108e24e15`  |
| 1239   | No file  | `f52108e24e15`  |
| 1230   | No file  | `f52108e24e15`  |
| 1226   | No file  | `f52108e24e15`  |
| 1220   | No file  | `f52108e24e15`  |
| 1217   | No file  | `f52108e24e15`  |
| 1211   | No file  | `f52108e24e15`  |
| 1210   | No file  | `f52108e24e15`  |
| 1208   | No file  | `f52108e24e15`  |
| 1203   | No file  | `f52108e24e15`  |
| 1197   | No file  | `f52108e24e15`  |
| 1194   | No file  | `f52108e24e15`  |
| 1192   | No file  | `f52108e24e15`  |
| 1187   | No file  | `f52108e24e15`  |
| 1183   | No file  | `f52108e24e15`  |
| 1177   | No file  | `f52108e24e15`  |
| 1173   | No file  | `f52108e24e15`  |
| 1167   | No file  | `f52108e24e15`  |
| 1164   | No file  | `f52108e24e15`  |
| 1156   | No file  | `f52108e24e15`  |
| 1149   | No file  | `f52108e24e15`  |
| 1144   | No file  | `f52108e24e15`  |
| 1137   | No file  | `f52108e24e15`  |
| 1132   | No file  | `f52108e24e15`  |
| 1127   | No file  | `f52108e24e15`  |
| 1122   | No file  | `f52108e24e15`  |
| 1118   | No file  | `f52108e24e15`  |
| 1114   | No file  | `f52108e24e15`  |
| 1109   | No file  | `f52108e24e15`  |
| 1102   | No file  | `f52108e24e15`  |
| 1096   | No file  | `f52108e24e15`  |
| 1088   | No file  | `f52108e24e15`  |
| 1081   | No file  | `f52108e24e15`  |
| 1076   | No file  | `f52108e24e15`  |
| 1069   | No file  | `f52108e24e15`  |
| 1064   | No file  | `f52108e24e15`  |
| 1058   | No file  | `f52108e24e15`  |
| 1051   | No file  | `f52108e24e15`  |
| 1044   | No file  | `f52108e24e15`  |
| 1036   | No file  | `f52108e24e15`  |
| 1026   | No file  | `f52108e24e15`  |
| 1016   | No file  | `f52108e24e15`  |
| 1009   | No file  | `f52108e24e15`  |
| 1005   | No file  | `f52108e24e15`  |
| 1000   | No file  | `f52108e24e15`  |
| 998    | No file  | `f52108e24e15`  |
| 990    | No file  | `f52108e24e15`  |
| 979    | No file  | `f52108e24e15`  |
| 972    | No file  | `f52108e24e15`  |
| 963    | No file  | `f52108e24e15`  |
| 955    | No file  | `f52108e24e15`  |
| 946    | No file  | `f52108e24e15`  |
| 938    | No file  | `f52108e24e15`  |
| 927    | No file  | `f52108e24e15`  |
| 911    | No file  | `f52108e24e15`  |
| 904    | No file  | `f52108e24e15`  |
| 899    | No file  | `f52108e24e15`  |
| 894    | No file  | `f52108e24e15`  |
| 885    | No file  | `f52108e24e15`  |
| 879    | No file  | `f52108e24e15`  |
| 872    | No file  | `f52108e24e15`  |
| 864    | No file  | `f52108e24e15`  |
| 855    | No file  | `f52108e24e15`  |
| 853    | No file  | `f52108e24e15`  |
| 845    | No file  | `f52108e24e15`  |
| 837    | No file  | `f52108e24e15`  |
| 829    | No file  | `f52108e24e15`  |
| 822    | No file  | `f52108e24e15`  |
| 814    | No file  | `f52108e24e15`  |
| 805    | No file  | `f52108e24e15`  |
| 794    | No file  | `f52108e24e15`  |
| 787    | No file  | `f52108e24e15`  |
| 780    | No file  | `f52108e24e15`  |
| 771    | No file  | `f52108e24e15`  |
| 760    | No file  | `f52108e24e15`  |
| 748    | No file  | `f52108e24e15`  |
| 741    | No file  | `f52108e24e15`  |
| 736    | No file  | `f52108e24e15`  |
| 731    | No file  | `f52108e24e15`  |
| 723    | No file  | `f52108e24e15`  |
| 711    | No file  | `f52108e24e15`  |
| 707    | No file  | `f52108e24e15`  |
| 697    | No file  | `f52108e24e15`  |
| 689    | No file  | `f52108e24e15`  |
| 683    | No file  | `f52108e24e15`  |
| 678    | No file  | `f52108e24e15`  |
| 670    | No file  | `f52108e24e15`  |
| 661    | No file  | `f52108e24e15`  |
| 656    | No file  | `f52108e24e15`  |
| 652    | No file  | `f52108e24e15`  |
| 643    | No file  | `f52108e24e15`  |
| 637    | No file  | `f52108e24e15`  |
| 630    | No file  | `f52108e24e15`  |
| 627    | No file  | `f52108e24e15`  |
| 621    | No file  | `f52108e24e15`  |
| 617    | No file  | `f52108e24e15`  |
| 615    | No file  | `f52108e24e15`  |
| 606    | No file  | `f52108e24e15`  |
| 599    | No file  | `f52108e24e15`  |
| 592    | No file  | `f52108e24e15`  |
| 586    | No file  | `f52108e24e15`  |
| 577    | No file  | `f52108e24e15`  |
| 569    | No file  | `f52108e24e15`  |
| 561    | No file  | `f52108e24e15`  |
| 554    | No file  | `f52108e24e15`  |
| 542    | No file  | `f52108e24e15`  |
| 532    | No file  | `f52108e24e15`  |
| 531    | No file  | `f52108e24e15`  |
| 526    | No file  | `f52108e24e15`  |
| 521    | No file  | `f52108e24e15`  |
| 517    | No file  | `f52108e24e15`  |
| 510    | No file  | `f52108e24e15`  |
| 508    | No file  | `f52108e24e15`  |
| 504    | No file  | `f52108e24e15`  |
| 497    | No file  | `f52108e24e15`  |
| 491    | No file  | `f52108e24e15`  |
| 485    | No file  | `f52108e24e15`  |
| 478    | No file  | `f52108e24e15`  |
| 472    | No file  | `f52108e24e15`  |
| 466    | No file  | `f52108e24e15`  |
| 457    | No file  | `f52108e24e15`  |
| 452    | No file  | `f52108e24e15`  |
| 449    | No file  | `f52108e24e15`  |
| 435    | No file  | `f52108e24e15`  |

<!-- versions:end -->

## Companion Files

None. The handler names the reward items with LOC type 0 from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset               | Type                             | Field              | Notes                                            |
| -------------------- | -------------------------------- | ------------------ | ------------------------------------------------ |
| `+0x00`              | char[4]                          | magic              | ASCII `PABR`                                     |
| `+0x04`              | u32                              | reward_group_count | `1` up to client 1771, `0` from client 1774      |
| `+0x08`              | Reward Group[reward_group_count] | reward_groups      | See Reward Group                                 |
| `reward_groups+0x00` | u32                              | option_count       | `1` up to client 2107, `0` from client 2122      |
| `reward_groups+0x04` | Option[option_count]             | options            | See Option                                       |
| `options+0x00`       | String Table                     | string_table       | See String Table                                 |
| `string_table+0x00`  | u32                              | table_start        | Offset of the string table, where `options` ends |
| `string_table+0x04`  | u32                              | zero               | Always `0`                                       |

### Reward Group (variable: 4 bytes + rewards)

| Offset  | Type                 | Field        | Notes               |
| ------- | -------------------- | ------------ | ------------------- |
| `+0x00` | u32                  | reward_count | `28` on client 1771 |
| `+0x04` | Reward[reward_count] | rewards      | See Reward          |

### Reward (16 bytes)

The client 1784 file has no reward row. The rows below are those of client
1771.

| Offset  | Type | Field          | Notes                                      |
| ------- | ---- | -------------- | ------------------------------------------ |
| `+0x00` | u16  | attendance_key | `Key` of the option, `1`                   |
| `+0x02` | u8   | day            | `Day`: `1` to `28` in row order            |
| `+0x03` | u32  | item_key       | `RewardItemKey`: `1` (Silver) on every row |
| `+0x07` | i64  | item_count     | `RewardItemCount`: `1000` on every row     |
| `+0x0F` | u8   | grade_type     | `GradeType`: `1` on every row              |

### Option (26 bytes)

| Offset  | Type | Field               | Notes                                                                 |
| ------- | ---- | ------------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | attendance_key      | `Key`: `1`                                                            |
| `+0x02` | u32  | title_ref           | `Title`, string table index: `출석 보상`                                  |
| `+0x06` | u32  | event_period_ref    | `EventPeriod`, string table index of the period as text               |
| `+0x0A` | i64  | start_date          | `StartDate`, unix seconds: `1605711600`, 2020-11-19 00:00 KST         |
| `+0x12` | i64  | attendance_end_date | `AttendanceEndDate`, unix seconds: `1608217140`, 2020-12-17 23:59 KST |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                        |
| ------- | ------------------ | ------------ | -------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                            |
| `+0x04` | pstr[string_count] | strings      | The title and the period text, both UTF-16LE |

## Field Names

The names are columns of two sheets of the version 1784 server datasheets.
`SHA_AttendanceOption_Table` has one row, and the option equals it.
`SHA_AttendanceReward_Table` has 28 rows, and the 28 rewards of the client
1771 file equal them in every column. The client 1784 file leaves the
rewards out.

The sheet writes the dates in Korean time without a zone. Read as UTC the
stored seconds are 9 hours earlier (2020-11-18 15:00). `DisplayOrder` is
the one option column the file does not store.

## Notes

- The period text gives the end as `2019년 12월17일`, a year before
  `attendance_end_date`. The sheet holds the same text.
- The handler (`_bss/shadowarenaattendance/`) shows one row per event with
  its rewards in one cell.
