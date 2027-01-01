# `battleroyaleregioninfostaticstatus.bss` Format

## Purpose

The battle royale (Shadow Arena) maps: per instance map the waiting area with
its range, the player limits, the proficiency level and the start values of
the round. Clients 1774 to 2538 ship the file with no rows, and it is gone
from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                     | Bytes | Records        | Row bytes |
| ------ | -------------- | ---------------------------------------- | ----- | -------------- | --------- |
| 5      | 1524 and later | `battleroyaleregioninfostaticstatus.bss` | 20    | 1 String Table | 4         |
| 4      | 1421 to 1519   | `battleroyaleregioninfostaticstatus.bss` | 340   | 10 Row         | 32        |
| 3      | 1340 to 1417   | `battleroyaleregioninfostaticstatus.bss` | 300   | 10 Row         | 28        |
| 2      | 1329 to 1338   | `battleroyaleregioninfostaticstatus.bss` | 280   | 10 Row         | 26        |
| 1      | 1292 to 1327   | `battleroyaleregioninfostaticstatus.bss` | 260   | 10 Row         | 24        |

| Layout | File                                     | Known          | Unknown    |
| ------ | ---------------------------------------- | -------------- | ---------- |
| 5      | `battleroyaleregioninfostaticstatus.bss` | 20 B (100.0%)  | 0 B (0.0%) |
| 4      | `battleroyaleregioninfostaticstatus.bss` | 340 B (100.0%) | 0 B (0.0%) |
| 3      | `battleroyaleregioninfostaticstatus.bss` | 300 B (100.0%) | 0 B (0.0%) |
| 2      | `battleroyaleregioninfostaticstatus.bss` | 280 B (100.0%) | 0 B (0.0%) |
| 1      | `battleroyaleregioninfostaticstatus.bss` | 260 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `b059ad29591a`  |
| 3561   | No file  | `b059ad29591a`  |
| 3537   | No file  | `b059ad29591a`  |
| 3483   | No file  | `b059ad29591a`  |
| 3482   | No file  | `b059ad29591a`  |
| 3474   | No file  | `b059ad29591a`  |
| 3473   | No file  | `b059ad29591a`  |
| 3464   | No file  | `b059ad29591a`  |
| 3458   | No file  | `b059ad29591a`  |
| 3454   | No file  | `b059ad29591a`  |
| 3444   | No file  | `b059ad29591a`  |
| 3435   | No file  | `b059ad29591a`  |
| 3426   | No file  | `b059ad29591a`  |
| 3418   | No file  | `b059ad29591a`  |
| 3412   | No file  | `b059ad29591a`  |
| 3402   | No file  | `b059ad29591a`  |
| 3396   | No file  | `b059ad29591a`  |
| 3387   | No file  | `b059ad29591a`  |
| 3381   | No file  | `b059ad29591a`  |
| 3373   | No file  | `b059ad29591a`  |
| 3364   | No file  | `b059ad29591a`  |
| 3356   | No file  | `b059ad29591a`  |
| 3349   | No file  | `b059ad29591a`  |
| 3342   | No file  | `b059ad29591a`  |
| 3335   | No file  | `b059ad29591a`  |
| 3326   | No file  | `b059ad29591a`  |
| 3321   | No file  | `b059ad29591a`  |
| 3314   | No file  | `b059ad29591a`  |
| 3303   | No file  | `b059ad29591a`  |
| 3302   | No file  | `b059ad29591a`  |
| 3293   | No file  | `b059ad29591a`  |
| 3283   | No file  | `b059ad29591a`  |
| 3275   | No file  | `b059ad29591a`  |
| 3267   | No file  | `b059ad29591a`  |
| 3258   | No file  | `b059ad29591a`  |
| 3251   | No file  | `b059ad29591a`  |
| 3242   | No file  | `b059ad29591a`  |
| 3235   | No file  | `b059ad29591a`  |
| 3229   | No file  | `b059ad29591a`  |
| 3212   | No file  | `b059ad29591a`  |
| 3203   | No file  | `b059ad29591a`  |
| 3193   | No file  | `b059ad29591a`  |
| 3186   | No file  | `b059ad29591a`  |
| 3177   | No file  | `b059ad29591a`  |
| 3169   | No file  | `b059ad29591a`  |
| 3158   | No file  | `b059ad29591a`  |
| 3151   | No file  | `b059ad29591a`  |
| 3144   | No file  | `b059ad29591a`  |
| 3133   | No file  | `b059ad29591a`  |
| 3125   | No file  | `b059ad29591a`  |
| 3118   | No file  | `b059ad29591a`  |
| 3111   | No file  | `b059ad29591a`  |
| 3103   | No file  | `b059ad29591a`  |
| 3095   | No file  | `b059ad29591a`  |
| 3086   | No file  | `b059ad29591a`  |
| 3072   | No file  | `b059ad29591a`  |
| 3062   | No file  | `b059ad29591a`  |
| 3052   | No file  | `b059ad29591a`  |
| 3045   | No file  | `b059ad29591a`  |
| 3037   | No file  | `b059ad29591a`  |
| 3030   | No file  | `b059ad29591a`  |
| 3021   | No file  | `b059ad29591a`  |
| 3012   | No file  | `b059ad29591a`  |
| 3002   | No file  | `b059ad29591a`  |
| 2995   | No file  | `b059ad29591a`  |
| 2987   | No file  | `b059ad29591a`  |
| 2978   | No file  | `b059ad29591a`  |
| 2970   | No file  | `b059ad29591a`  |
| 2959   | No file  | `b059ad29591a`  |
| 2951   | No file  | `b059ad29591a`  |
| 2942   | No file  | `b059ad29591a`  |
| 2935   | No file  | `b059ad29591a`  |
| 2932   | No file  | `b059ad29591a`  |
| 2923   | No file  | `b059ad29591a`  |
| 2919   | No file  | `b059ad29591a`  |
| 2907   | No file  | `b059ad29591a`  |
| 2900   | No file  | `b059ad29591a`  |
| 2891   | No file  | `b059ad29591a`  |
| 2882   | No file  | `b059ad29591a`  |
| 2872   | No file  | `b059ad29591a`  |
| 2863   | No file  | `b059ad29591a`  |
| 2855   | No file  | `b059ad29591a`  |
| 2849   | No file  | `b059ad29591a`  |
| 2844   | No file  | `b059ad29591a`  |
| 2834   | No file  | `b059ad29591a`  |
| 2825   | No file  | `b059ad29591a`  |
| 2819   | No file  | `b059ad29591a`  |
| 2811   | No file  | `b059ad29591a`  |
| 2803   | No file  | `b059ad29591a`  |
| 2794   | No file  | `b059ad29591a`  |
| 2783   | No file  | `b059ad29591a`  |
| 2774   | No file  | `b059ad29591a`  |
| 2765   | No file  | `b059ad29591a`  |
| 2756   | No file  | `b059ad29591a`  |
| 2750   | No file  | `b059ad29591a`  |
| 2743   | No file  | `b059ad29591a`  |
| 2736   | No file  | `b059ad29591a`  |
| 2726   | No file  | `b059ad29591a`  |
| 2717   | No file  | `b059ad29591a`  |
| 2709   | No file  | `b059ad29591a`  |
| 2703   | No file  | `b059ad29591a`  |
| 2695   | No file  | `b059ad29591a`  |
| 2684   | No file  | `b059ad29591a`  |
| 2672   | No file  | `b059ad29591a`  |
| 2665   | No file  | `b059ad29591a`  |
| 2657   | No file  | `b059ad29591a`  |
| 2649   | No file  | `b059ad29591a`  |
| 2644   | No file  | `b059ad29591a`  |
| 2637   | No file  | `b059ad29591a`  |
| 2629   | No file  | `b059ad29591a`  |
| 2619   | No file  | `b059ad29591a`  |
| 2612   | No file  | `b059ad29591a`  |
| 2606   | No file  | `b059ad29591a`  |
| 2602   | No file  | `b059ad29591a`  |
| 2601   | No file  | `b059ad29591a`  |
| 2592   | No file  | `b059ad29591a`  |
| 2583   | No file  | `b059ad29591a`  |
| 2575   | No file  | `b059ad29591a`  |
| 2567   | No file  | `b059ad29591a`  |
| 2560   | No file  | `b059ad29591a`  |
| 2553   | No file  | `b059ad29591a`  |
| 2545   | No file  | `b059ad29591a`  |
| 2538   | Layout 5 | `b059ad29591a`  |
| 2529   | Layout 5 | `b059ad29591a`  |
| 2519   | Layout 5 | `b059ad29591a`  |
| 2513   | Layout 5 | `b059ad29591a`  |
| 2510   | Layout 5 | `b059ad29591a`  |
| 2507   | Layout 5 | `b059ad29591a`  |
| 2503   | Layout 5 | `b059ad29591a`  |
| 2498   | Layout 5 | `b059ad29591a`  |
| 2492   | Layout 5 | `b059ad29591a`  |
| 2487   | Layout 5 | `b059ad29591a`  |
| 2480   | Layout 5 | `b059ad29591a`  |
| 2474   | Layout 5 | `b059ad29591a`  |
| 2468   | Layout 5 | `b059ad29591a`  |
| 2460   | Layout 5 | `b059ad29591a`  |
| 2453   | Layout 5 | `b059ad29591a`  |
| 2444   | Layout 5 | `b059ad29591a`  |
| 2438   | Layout 5 | `b059ad29591a`  |
| 2434   | Layout 5 | `b059ad29591a`  |
| 2429   | Layout 5 | `b059ad29591a`  |
| 2421   | Layout 5 | `b059ad29591a`  |
| 2414   | Layout 5 | `b059ad29591a`  |
| 2407   | Layout 5 | `b059ad29591a`  |
| 2401   | Layout 5 | `b059ad29591a`  |
| 2397   | Layout 5 | `b059ad29591a`  |
| 2393   | Layout 5 | `b059ad29591a`  |
| 2384   | Layout 5 | `b059ad29591a`  |
| 2378   | Layout 5 | `b059ad29591a`  |
| 2372   | Layout 5 | `b059ad29591a`  |
| 2358   | Layout 5 | `b059ad29591a`  |
| 2352   | Layout 5 | `b059ad29591a`  |
| 2347   | Layout 5 | `b059ad29591a`  |
| 2343   | Layout 5 | `b059ad29591a`  |
| 2335   | Layout 5 | `b059ad29591a`  |
| 2327   | Layout 5 | `b059ad29591a`  |
| 2324   | Layout 5 | `b059ad29591a`  |
| 2319   | Layout 5 | `b059ad29591a`  |
| 2313   | Layout 5 | `b059ad29591a`  |
| 2308   | Layout 5 | `b059ad29591a`  |
| 2302   | Layout 5 | `b059ad29591a`  |
| 2295   | Layout 5 | `b059ad29591a`  |
| 2290   | Layout 5 | `b059ad29591a`  |
| 2284   | Layout 5 | `b059ad29591a`  |
| 2276   | Layout 5 | `b059ad29591a`  |
| 2269   | Layout 5 | `b059ad29591a`  |
| 2259   | Layout 5 | `b059ad29591a`  |
| 2250   | Layout 5 | `b059ad29591a`  |
| 2243   | Layout 5 | `b059ad29591a`  |
| 2235   | Layout 5 | `b059ad29591a`  |
| 2229   | Layout 5 | `b059ad29591a`  |
| 2224   | Layout 5 | `b059ad29591a`  |
| 2218   | Layout 5 | `b059ad29591a`  |
| 2215   | Layout 5 | `b059ad29591a`  |
| 2207   | Layout 5 | `b059ad29591a`  |
| 2203   | Layout 5 | `b059ad29591a`  |
| 2196   | Layout 5 | `b059ad29591a`  |
| 2192   | Layout 5 | `b059ad29591a`  |
| 2189   | Layout 5 | `b059ad29591a`  |
| 2183   | Layout 5 | `b059ad29591a`  |
| 2179   | Layout 5 | `b059ad29591a`  |
| 2171   | Layout 5 | `b059ad29591a`  |
| 2163   | Layout 5 | `b059ad29591a`  |
| 2156   | Layout 5 | `b059ad29591a`  |
| 2151   | Layout 5 | `b059ad29591a`  |
| 2147   | Layout 5 | `b059ad29591a`  |
| 2142   | Layout 5 | `b059ad29591a`  |
| 2138   | Layout 5 | `b059ad29591a`  |
| 2134   | Layout 5 | `b059ad29591a`  |
| 2130   | Layout 5 | `b059ad29591a`  |
| 2122   | Layout 5 | `b059ad29591a`  |
| 2107   | Layout 5 | `b059ad29591a`  |
| 2098   | Layout 5 | `b059ad29591a`  |
| 2089   | Layout 5 | `b059ad29591a`  |
| 2081   | Layout 5 | `b059ad29591a`  |
| 2073   | Layout 5 | `b059ad29591a`  |
| 2067   | Layout 5 | `b059ad29591a`  |
| 2063   | Layout 5 | `b059ad29591a`  |
| 2059   | Layout 5 | `b059ad29591a`  |
| 2052   | Layout 5 | `b059ad29591a`  |
| 2044   | Layout 5 | `b059ad29591a`  |
| 2039   | Layout 5 | `b059ad29591a`  |
| 2032   | Layout 5 | `b059ad29591a`  |
| 2025   | Layout 5 | `b059ad29591a`  |
| 2011   | Layout 5 | `b059ad29591a`  |
| 2005   | Layout 5 | `b059ad29591a`  |
| 2000   | Layout 5 | `b059ad29591a`  |
| 1996   | Layout 5 | `b059ad29591a`  |
| 1991   | Layout 5 | `b059ad29591a`  |
| 1985   | Layout 5 | `b059ad29591a`  |
| 1980   | Layout 5 | `b059ad29591a`  |
| 1969   | Layout 5 | `b059ad29591a`  |
| 1964   | Layout 5 | `b059ad29591a`  |
| 1958   | Layout 5 | `b059ad29591a`  |
| 1950   | Layout 5 | `b059ad29591a`  |
| 1945   | Layout 5 | `b059ad29591a`  |
| 1937   | Layout 5 | `b059ad29591a`  |
| 1933   | Layout 5 | `b059ad29591a`  |
| 1927   | Layout 5 | `b059ad29591a`  |
| 1921   | Layout 5 | `b059ad29591a`  |
| 1914   | Layout 5 | `b059ad29591a`  |
| 1908   | Layout 5 | `b059ad29591a`  |
| 1897   | Layout 5 | `b059ad29591a`  |
| 1892   | Layout 5 | `b059ad29591a`  |
| 1886   | Layout 5 | `b059ad29591a`  |
| 1881   | Layout 5 | `b059ad29591a`  |
| 1871   | Layout 5 | `b059ad29591a`  |
| 1866   | Layout 5 | `b059ad29591a`  |
| 1862   | Layout 5 | `b059ad29591a`  |
| 1854   | Layout 5 | `b059ad29591a`  |
| 1846   | Layout 5 | `b059ad29591a`  |
| 1838   | Layout 5 | `b059ad29591a`  |
| 1832   | Layout 5 | `b059ad29591a`  |
| 1826   | Layout 5 | `b059ad29591a`  |
| 1822   | Layout 5 | `b059ad29591a`  |
| 1818   | Layout 5 | `b059ad29591a`  |
| 1804   | Layout 5 | `b059ad29591a`  |
| 1794   | Layout 5 | `b059ad29591a`  |
| 1790   | Layout 5 | `b059ad29591a`  |
| 1784   | Layout 5 | `b059ad29591a`  |
| 1774   | Layout 5 | `b059ad29591a`  |
| 1771   | Layout 5 | `b059ad29591a`  |
| 1762   | Layout 5 | `b059ad29591a`  |
| 1759   | Layout 5 | `b059ad29591a`  |
| 1754   | Layout 5 | `b059ad29591a`  |
| 1749   | Layout 5 | `b059ad29591a`  |
| 1743   | Layout 5 | `b059ad29591a`  |
| 1737   | Layout 5 | `b059ad29591a`  |
| 1731   | Layout 5 | `b059ad29591a`  |
| 1725   | Layout 5 | `b059ad29591a`  |
| 1717   | Layout 5 | `b059ad29591a`  |
| 1710   | Layout 5 | `b059ad29591a`  |
| 1704   | Layout 5 | `b059ad29591a`  |
| 1698   | Layout 5 | `b059ad29591a`  |
| 1690   | Layout 5 | `b059ad29591a`  |
| 1685   | Layout 5 | `b059ad29591a`  |
| 1680   | Layout 5 | `b059ad29591a`  |
| 1674   | Layout 5 | `b059ad29591a`  |
| 1668   | Layout 5 | `b059ad29591a`  |
| 1659   | Layout 5 | `b059ad29591a`  |
| 1649   | Layout 5 | `b059ad29591a`  |
| 1642   | Layout 5 | `b059ad29591a`  |
| 1636   | Layout 5 | `b059ad29591a`  |
| 1628   | Layout 5 | `b059ad29591a`  |
| 1622   | Layout 5 | `b059ad29591a`  |
| 1614   | Layout 5 | `b059ad29591a`  |
| 1608   | Layout 5 | `b059ad29591a`  |
| 1602   | Layout 5 | `b059ad29591a`  |
| 1598   | Layout 5 | `b059ad29591a`  |
| 1594   | Layout 5 | `b059ad29591a`  |
| 1590   | Layout 5 | `b059ad29591a`  |
| 1587   | Layout 5 | `b059ad29591a`  |
| 1584   | Layout 5 | `b059ad29591a`  |
| 1579   | Layout 5 | `b059ad29591a`  |
| 1572   | Layout 5 | `b059ad29591a`  |
| 1565   | Layout 5 | `b059ad29591a`  |
| 1559   | Layout 5 | `b059ad29591a`  |
| 1554   | Layout 5 | `b059ad29591a`  |
| 1547   | Layout 5 | `b059ad29591a`  |
| 1537   | Layout 5 | `b059ad29591a`  |
| 1529   | Layout 5 | `b059ad29591a`  |
| 1524   | Layout 5 | `b059ad29591a`  |
| 1519   | Layout 4 | `b059ad29591a`  |
| 1509   | Layout 4 | `b059ad29591a`  |
| 1506   | Layout 4 | `b059ad29591a`  |
| 1504   | Layout 4 | `b059ad29591a`  |
| 1500   | Layout 4 | `b059ad29591a`  |
| 1493   | Layout 4 | `b059ad29591a`  |
| 1489   | Layout 4 | `b059ad29591a`  |
| 1485   | Layout 4 | `b059ad29591a`  |
| 1481   | Layout 4 | `b059ad29591a`  |
| 1474   | Layout 4 | `b059ad29591a`  |
| 1466   | Layout 4 | `b059ad29591a`  |
| 1462   | Layout 4 | `b059ad29591a`  |
| 1459   | Layout 4 | `b059ad29591a`  |
| 1453   | Layout 4 | `b059ad29591a`  |
| 1450   | Layout 4 | `b059ad29591a`  |
| 1445   | Layout 4 | `b059ad29591a`  |
| 1439   | Layout 4 | `b059ad29591a`  |
| 1433   | Layout 4 | `b059ad29591a`  |
| 1430   | Layout 4 | `b059ad29591a`  |
| 1426   | Layout 4 | `b059ad29591a`  |
| 1421   | Layout 4 | `b059ad29591a`  |
| 1417   | Layout 3 | `b059ad29591a`  |
| 1416   | Layout 3 | `b059ad29591a`  |
| 1409   | Layout 3 | `b059ad29591a`  |
| 1405   | Layout 3 | `b059ad29591a`  |
| 1401   | Layout 3 | `b059ad29591a`  |
| 1396   | Layout 3 | `b059ad29591a`  |
| 1391   | Layout 3 | `b059ad29591a`  |
| 1390   | Layout 3 | `b059ad29591a`  |
| 1386   | Layout 3 | `b059ad29591a`  |
| 1381   | Layout 3 | `b059ad29591a`  |
| 1379   | Layout 3 | `b059ad29591a`  |
| 1372   | Layout 3 | `b059ad29591a`  |
| 1366   | Layout 3 | `b059ad29591a`  |
| 1364   | Layout 3 | `b059ad29591a`  |
| 1363   | Layout 3 | `b059ad29591a`  |
| 1360   | Layout 3 | `b059ad29591a`  |
| 1358   | Layout 3 | `b059ad29591a`  |
| 1355   | Layout 3 | `b059ad29591a`  |
| 1351   | Layout 3 | `b059ad29591a`  |
| 1348   | Layout 3 | `b059ad29591a`  |
| 1346   | Layout 3 | `b059ad29591a`  |
| 1341   | Layout 3 | `b059ad29591a`  |
| 1340   | Layout 3 | `b059ad29591a`  |
| 1338   | Layout 2 | `b059ad29591a`  |
| 1335   | Layout 2 | `b059ad29591a`  |
| 1333   | Layout 2 | `b059ad29591a`  |
| 1329   | Layout 2 | `b059ad29591a`  |
| 1327   | Layout 1 | `b059ad29591a`  |
| 1324   | Layout 1 | `b059ad29591a`  |
| 1321   | Layout 1 | `b059ad29591a`  |
| 1319   | Layout 1 | `b059ad29591a`  |
| 1318   | Layout 1 | `b059ad29591a`  |
| 1316   | Layout 1 | `b059ad29591a`  |
| 1313   | Layout 1 | `b059ad29591a`  |
| 1311   | Layout 1 | `b059ad29591a`  |
| 1309   | Layout 1 | `b059ad29591a`  |
| 1304   | Layout 1 | `b059ad29591a`  |
| 1292   | Layout 1 | `b059ad29591a`  |
| 1286   | No file  | `b059ad29591a`  |
| 1280   | No file  | `b059ad29591a`  |
| 1276   | No file  | `b059ad29591a`  |
| 1267   | No file  | `b059ad29591a`  |
| 1261   | No file  | `b059ad29591a`  |
| 1256   | No file  | `b059ad29591a`  |
| 1250   | No file  | `b059ad29591a`  |
| 1246   | No file  | `b059ad29591a`  |
| 1239   | No file  | `b059ad29591a`  |
| 1230   | No file  | `b059ad29591a`  |
| 1226   | No file  | `b059ad29591a`  |
| 1220   | No file  | `b059ad29591a`  |
| 1217   | No file  | `b059ad29591a`  |
| 1211   | No file  | `b059ad29591a`  |
| 1210   | No file  | `b059ad29591a`  |
| 1208   | No file  | `b059ad29591a`  |
| 1203   | No file  | `b059ad29591a`  |
| 1197   | No file  | `b059ad29591a`  |
| 1194   | No file  | `b059ad29591a`  |
| 1192   | No file  | `b059ad29591a`  |
| 1187   | No file  | `b059ad29591a`  |
| 1183   | No file  | `b059ad29591a`  |
| 1177   | No file  | `b059ad29591a`  |
| 1173   | No file  | `b059ad29591a`  |
| 1167   | No file  | `b059ad29591a`  |
| 1164   | No file  | `b059ad29591a`  |
| 1156   | No file  | `b059ad29591a`  |
| 1149   | No file  | `b059ad29591a`  |
| 1144   | No file  | `b059ad29591a`  |
| 1137   | No file  | `b059ad29591a`  |
| 1132   | No file  | `b059ad29591a`  |
| 1127   | No file  | `b059ad29591a`  |
| 1122   | No file  | `b059ad29591a`  |
| 1118   | No file  | `b059ad29591a`  |
| 1114   | No file  | `b059ad29591a`  |
| 1109   | No file  | `b059ad29591a`  |
| 1102   | No file  | `b059ad29591a`  |
| 1096   | No file  | `b059ad29591a`  |
| 1088   | No file  | `b059ad29591a`  |
| 1081   | No file  | `b059ad29591a`  |
| 1076   | No file  | `b059ad29591a`  |
| 1069   | No file  | `b059ad29591a`  |
| 1064   | No file  | `b059ad29591a`  |
| 1058   | No file  | `b059ad29591a`  |
| 1051   | No file  | `b059ad29591a`  |
| 1044   | No file  | `b059ad29591a`  |
| 1036   | No file  | `b059ad29591a`  |
| 1026   | No file  | `b059ad29591a`  |
| 1016   | No file  | `b059ad29591a`  |
| 1009   | No file  | `b059ad29591a`  |
| 1005   | No file  | `b059ad29591a`  |
| 1000   | No file  | `b059ad29591a`  |
| 998    | No file  | `b059ad29591a`  |
| 990    | No file  | `b059ad29591a`  |
| 979    | No file  | `b059ad29591a`  |
| 972    | No file  | `b059ad29591a`  |
| 963    | No file  | `b059ad29591a`  |
| 955    | No file  | `b059ad29591a`  |
| 946    | No file  | `b059ad29591a`  |
| 938    | No file  | `b059ad29591a`  |
| 927    | No file  | `b059ad29591a`  |
| 911    | No file  | `b059ad29591a`  |
| 904    | No file  | `b059ad29591a`  |
| 899    | No file  | `b059ad29591a`  |
| 894    | No file  | `b059ad29591a`  |
| 885    | No file  | `b059ad29591a`  |
| 879    | No file  | `b059ad29591a`  |
| 872    | No file  | `b059ad29591a`  |
| 864    | No file  | `b059ad29591a`  |
| 855    | No file  | `b059ad29591a`  |
| 853    | No file  | `b059ad29591a`  |
| 845    | No file  | `b059ad29591a`  |
| 837    | No file  | `b059ad29591a`  |
| 829    | No file  | `b059ad29591a`  |
| 822    | No file  | `b059ad29591a`  |
| 814    | No file  | `b059ad29591a`  |
| 805    | No file  | `b059ad29591a`  |
| 794    | No file  | `b059ad29591a`  |
| 787    | No file  | `b059ad29591a`  |
| 780    | No file  | `b059ad29591a`  |
| 771    | No file  | `b059ad29591a`  |
| 760    | No file  | `b059ad29591a`  |
| 748    | No file  | `b059ad29591a`  |
| 741    | No file  | `b059ad29591a`  |
| 736    | No file  | `b059ad29591a`  |
| 731    | No file  | `b059ad29591a`  |
| 723    | No file  | `b059ad29591a`  |
| 711    | No file  | `b059ad29591a`  |
| 707    | No file  | `b059ad29591a`  |
| 697    | No file  | `b059ad29591a`  |
| 689    | No file  | `b059ad29591a`  |
| 683    | No file  | `b059ad29591a`  |
| 678    | No file  | `b059ad29591a`  |
| 670    | No file  | `b059ad29591a`  |
| 661    | No file  | `b059ad29591a`  |
| 656    | No file  | `b059ad29591a`  |
| 652    | No file  | `b059ad29591a`  |
| 643    | No file  | `b059ad29591a`  |
| 637    | No file  | `b059ad29591a`  |
| 630    | No file  | `b059ad29591a`  |
| 627    | No file  | `b059ad29591a`  |
| 621    | No file  | `b059ad29591a`  |
| 617    | No file  | `b059ad29591a`  |
| 615    | No file  | `b059ad29591a`  |
| 606    | No file  | `b059ad29591a`  |
| 599    | No file  | `b059ad29591a`  |
| 592    | No file  | `b059ad29591a`  |
| 586    | No file  | `b059ad29591a`  |
| 577    | No file  | `b059ad29591a`  |
| 569    | No file  | `b059ad29591a`  |
| 561    | No file  | `b059ad29591a`  |
| 554    | No file  | `b059ad29591a`  |
| 542    | No file  | `b059ad29591a`  |
| 532    | No file  | `b059ad29591a`  |
| 531    | No file  | `b059ad29591a`  |
| 526    | No file  | `b059ad29591a`  |
| 521    | No file  | `b059ad29591a`  |
| 517    | No file  | `b059ad29591a`  |
| 510    | No file  | `b059ad29591a`  |
| 508    | No file  | `b059ad29591a`  |
| 504    | No file  | `b059ad29591a`  |
| 497    | No file  | `b059ad29591a`  |
| 491    | No file  | `b059ad29591a`  |
| 485    | No file  | `b059ad29591a`  |
| 478    | No file  | `b059ad29591a`  |
| 472    | No file  | `b059ad29591a`  |
| 466    | No file  | `b059ad29591a`  |
| 457    | No file  | `b059ad29591a`  |
| 452    | No file  | `b059ad29591a`  |
| 449    | No file  | `b059ad29591a`  |
| 435    | No file  | `b059ad29591a`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 5

### File Layout

| Offset              | Type           | Field        | Notes                                                        |
| ------------------- | -------------- | ------------ | ------------------------------------------------------------ |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                 |
| `+0x04`             | u32            | row_count    | Number of rows: `10` up to client 1771, `0` from client 1774 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                      |
| `rows+0x00`         | String Table   | string_table | See String Table                                             |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends                |
| `string_table+0x04` | u32            | zero         | Always `0`                                                   |

### Row (45 bytes)

| Offset  | Type   | Field                  | Notes                                                    |
| ------- | ------ | ---------------------- | -------------------------------------------------------- |
| `+0x00` | u16    | instance_field_map_key | `InstanceFieldMapKey`: `1` to `8`, `98` and `99`, unique |
| `+0x02` | f32[3] | wait_pos               | `WaitPos`: x, y and z of the waiting area                |
| `+0x0E` | u16    | min_user               | `MinUser`: `40` on every row                             |
| `+0x10` | u16    | max_user               | `MaxUser`: `50` on every row                             |
| `+0x12` | f32    | wait_range             | `WaitRange`: `5000` on every row                         |
| `+0x16` | u32    | proficiency_min_level  | `ProficiencyMinLevel`: `30` on every row                 |
| `+0x1A` | u16    | display_max_user       | `DisplayMaxUser`: `50` on every row                      |
| `+0x1C` | f32    | move_restrict_range    | `MoveRestrictRange`: `5000` on every row                 |
| `+0x20` | i64    | last_phase_time        | `LastPhaseTime`: `0` on every row                        |
| `+0x28` | i32    | start_shop_point       | `StartShopPoint`: `0` on every row                       |
| `+0x2C` | u8     | is_camp                | `IsCamp`: `0` on every row                               |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 4

The row ends at `move_restrict_range`.

### Row (32 bytes)

| Offset  | Type   | Field                  | Notes |
| ------- | ------ | ---------------------- | ----- |
| `+0x00` | u16    | instance_field_map_key |       |
| `+0x02` | f32[3] | wait_pos               |       |
| `+0x0E` | u16    | min_user               |       |
| `+0x10` | u16    | max_user               |       |
| `+0x12` | f32    | wait_range             |       |
| `+0x16` | u32    | proficiency_min_level  |       |
| `+0x1A` | u16    | display_max_user       |       |
| `+0x1C` | f32    | move_restrict_range    |       |

## Layout 3

The row ends at `display_max_user`.

### Row (28 bytes)

| Offset  | Type   | Field                  | Notes |
| ------- | ------ | ---------------------- | ----- |
| `+0x00` | u16    | instance_field_map_key |       |
| `+0x02` | f32[3] | wait_pos               |       |
| `+0x0E` | u16    | min_user               |       |
| `+0x10` | u16    | max_user               |       |
| `+0x12` | f32    | wait_range             |       |
| `+0x16` | u32    | proficiency_min_level  |       |
| `+0x1A` | u16    | display_max_user       |       |

## Layout 2

The row ends at `proficiency_min_level`.

### Row (26 bytes)

| Offset  | Type   | Field                  | Notes |
| ------- | ------ | ---------------------- | ----- |
| `+0x00` | u16    | instance_field_map_key |       |
| `+0x02` | f32[3] | wait_pos               |       |
| `+0x0E` | u16    | min_user               |       |
| `+0x10` | u16    | max_user               |       |
| `+0x12` | f32    | wait_range             |       |
| `+0x16` | u32    | proficiency_min_level  |       |

## Layout 1

`proficiency_min_level` is a u16.

### Row (24 bytes)

| Offset  | Type   | Field                  | Notes |
| ------- | ------ | ---------------------- | ----- |
| `+0x00` | u16    | instance_field_map_key |       |
| `+0x02` | f32[3] | wait_pos               |       |
| `+0x0E` | u16    | min_user               |       |
| `+0x10` | u16    | max_user               |       |
| `+0x12` | f32    | wait_range             |       |
| `+0x16` | u16    | proficiency_min_level  |       |

## Field Names

The names are the columns of the `BattleRoyaleRegionInfo_Table` sheet of the
version 1784 server datasheets. All 10 rows of client 1771 equal the sheet
in every column. Several columns hold equal values, so the order was checked
in the game code of client 1784: the sheet loader stores each column where
the file reader stores the field.

## Notes

- A file with no rows fits every layout. The doc check and the parser read it
  with Layout 5.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_bss/pabr_values/battleroyale_tables.py`.
