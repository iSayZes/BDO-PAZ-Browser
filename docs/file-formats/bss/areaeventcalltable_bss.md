# `areaeventcalltable.bss` Format

## Purpose

Areas of the world that trigger an event: per row a position, a radius and
the event's parameter. Every client that ships the file has one row, at
11959, -4695, 56431 with the parameter `JUMP_P_C_FALL` (client 1784). Client
1908 and later do not ship it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records               | Row bytes |
| ------ | -------------- | ------------------------ | ----- | --------------------- | --------- |
| 2      | 1698 and later | `areaeventcalltable.bss` | 79    | 1 Row, 1 String Table | 41        |
| 1      | 1690           | `areaeventcalltable.bss` | 63    | 1 Row, 1 String Table | 25        |

| Layout | File                     | Known         | Unknown     |
| ------ | ------------------------ | ------------- | ----------- |
| 2      | `areaeventcalltable.bss` | 71 B (89.9%)  | 8 B (10.1%) |
| 1      | `areaeventcalltable.bss` | 63 B (100.0%) | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | No file  | `628caa3e771d`  |
| 3537   | No file  | `628caa3e771d`  |
| 3483   | No file  | `628caa3e771d`  |
| 3482   | No file  | `628caa3e771d`  |
| 3474   | No file  | `628caa3e771d`  |
| 3473   | No file  | `628caa3e771d`  |
| 3464   | No file  | `628caa3e771d`  |
| 3458   | No file  | `628caa3e771d`  |
| 3454   | No file  | `628caa3e771d`  |
| 3444   | No file  | `628caa3e771d`  |
| 3435   | No file  | `628caa3e771d`  |
| 3426   | No file  | `628caa3e771d`  |
| 3418   | No file  | `628caa3e771d`  |
| 3412   | No file  | `628caa3e771d`  |
| 3402   | No file  | `628caa3e771d`  |
| 3396   | No file  | `628caa3e771d`  |
| 3387   | No file  | `628caa3e771d`  |
| 3381   | No file  | `628caa3e771d`  |
| 3373   | No file  | `628caa3e771d`  |
| 3364   | No file  | `628caa3e771d`  |
| 3356   | No file  | `628caa3e771d`  |
| 3349   | No file  | `628caa3e771d`  |
| 3342   | No file  | `628caa3e771d`  |
| 3335   | No file  | `628caa3e771d`  |
| 3326   | No file  | `628caa3e771d`  |
| 3321   | No file  | `628caa3e771d`  |
| 3314   | No file  | `628caa3e771d`  |
| 3303   | No file  | `628caa3e771d`  |
| 3302   | No file  | `628caa3e771d`  |
| 3293   | No file  | `628caa3e771d`  |
| 3283   | No file  | `628caa3e771d`  |
| 3275   | No file  | `628caa3e771d`  |
| 3267   | No file  | `628caa3e771d`  |
| 3258   | No file  | `628caa3e771d`  |
| 3251   | No file  | `628caa3e771d`  |
| 3242   | No file  | `628caa3e771d`  |
| 3235   | No file  | `628caa3e771d`  |
| 3229   | No file  | `628caa3e771d`  |
| 3212   | No file  | `628caa3e771d`  |
| 3203   | No file  | `628caa3e771d`  |
| 3193   | No file  | `628caa3e771d`  |
| 3186   | No file  | `628caa3e771d`  |
| 3177   | No file  | `628caa3e771d`  |
| 3169   | No file  | `628caa3e771d`  |
| 3158   | No file  | `628caa3e771d`  |
| 3151   | No file  | `628caa3e771d`  |
| 3144   | No file  | `628caa3e771d`  |
| 3133   | No file  | `628caa3e771d`  |
| 3125   | No file  | `628caa3e771d`  |
| 3118   | No file  | `628caa3e771d`  |
| 3111   | No file  | `628caa3e771d`  |
| 3103   | No file  | `628caa3e771d`  |
| 3095   | No file  | `628caa3e771d`  |
| 3086   | No file  | `628caa3e771d`  |
| 3072   | No file  | `628caa3e771d`  |
| 3062   | No file  | `628caa3e771d`  |
| 3052   | No file  | `628caa3e771d`  |
| 3045   | No file  | `628caa3e771d`  |
| 3037   | No file  | `628caa3e771d`  |
| 3030   | No file  | `628caa3e771d`  |
| 3021   | No file  | `628caa3e771d`  |
| 3012   | No file  | `628caa3e771d`  |
| 3002   | No file  | `628caa3e771d`  |
| 2995   | No file  | `628caa3e771d`  |
| 2987   | No file  | `628caa3e771d`  |
| 2978   | No file  | `628caa3e771d`  |
| 2970   | No file  | `628caa3e771d`  |
| 2959   | No file  | `628caa3e771d`  |
| 2951   | No file  | `628caa3e771d`  |
| 2942   | No file  | `628caa3e771d`  |
| 2935   | No file  | `628caa3e771d`  |
| 2932   | No file  | `628caa3e771d`  |
| 2923   | No file  | `628caa3e771d`  |
| 2919   | No file  | `628caa3e771d`  |
| 2907   | No file  | `628caa3e771d`  |
| 2900   | No file  | `628caa3e771d`  |
| 2891   | No file  | `628caa3e771d`  |
| 2882   | No file  | `628caa3e771d`  |
| 2872   | No file  | `628caa3e771d`  |
| 2863   | No file  | `628caa3e771d`  |
| 2855   | No file  | `628caa3e771d`  |
| 2849   | No file  | `628caa3e771d`  |
| 2844   | No file  | `628caa3e771d`  |
| 2834   | No file  | `628caa3e771d`  |
| 2825   | No file  | `628caa3e771d`  |
| 2819   | No file  | `628caa3e771d`  |
| 2811   | No file  | `628caa3e771d`  |
| 2803   | No file  | `628caa3e771d`  |
| 2794   | No file  | `628caa3e771d`  |
| 2783   | No file  | `628caa3e771d`  |
| 2774   | No file  | `628caa3e771d`  |
| 2765   | No file  | `628caa3e771d`  |
| 2756   | No file  | `628caa3e771d`  |
| 2750   | No file  | `628caa3e771d`  |
| 2743   | No file  | `628caa3e771d`  |
| 2736   | No file  | `628caa3e771d`  |
| 2726   | No file  | `628caa3e771d`  |
| 2717   | No file  | `628caa3e771d`  |
| 2709   | No file  | `628caa3e771d`  |
| 2703   | No file  | `628caa3e771d`  |
| 2695   | No file  | `628caa3e771d`  |
| 2684   | No file  | `628caa3e771d`  |
| 2672   | No file  | `628caa3e771d`  |
| 2665   | No file  | `628caa3e771d`  |
| 2657   | No file  | `628caa3e771d`  |
| 2649   | No file  | `628caa3e771d`  |
| 2644   | No file  | `628caa3e771d`  |
| 2637   | No file  | `628caa3e771d`  |
| 2629   | No file  | `628caa3e771d`  |
| 2619   | No file  | `628caa3e771d`  |
| 2612   | No file  | `628caa3e771d`  |
| 2606   | No file  | `628caa3e771d`  |
| 2602   | No file  | `628caa3e771d`  |
| 2601   | No file  | `628caa3e771d`  |
| 2592   | No file  | `628caa3e771d`  |
| 2583   | No file  | `628caa3e771d`  |
| 2575   | No file  | `628caa3e771d`  |
| 2567   | No file  | `628caa3e771d`  |
| 2560   | No file  | `628caa3e771d`  |
| 2553   | No file  | `628caa3e771d`  |
| 2545   | No file  | `628caa3e771d`  |
| 2538   | No file  | `628caa3e771d`  |
| 2529   | No file  | `628caa3e771d`  |
| 2519   | No file  | `628caa3e771d`  |
| 2513   | No file  | `628caa3e771d`  |
| 2510   | No file  | `628caa3e771d`  |
| 2507   | No file  | `628caa3e771d`  |
| 2503   | No file  | `628caa3e771d`  |
| 2498   | No file  | `628caa3e771d`  |
| 2492   | No file  | `628caa3e771d`  |
| 2487   | No file  | `628caa3e771d`  |
| 2480   | No file  | `628caa3e771d`  |
| 2474   | No file  | `628caa3e771d`  |
| 2468   | No file  | `628caa3e771d`  |
| 2460   | No file  | `628caa3e771d`  |
| 2453   | No file  | `628caa3e771d`  |
| 2444   | No file  | `628caa3e771d`  |
| 2438   | No file  | `628caa3e771d`  |
| 2434   | No file  | `628caa3e771d`  |
| 2429   | No file  | `628caa3e771d`  |
| 2421   | No file  | `628caa3e771d`  |
| 2414   | No file  | `628caa3e771d`  |
| 2407   | No file  | `628caa3e771d`  |
| 2401   | No file  | `628caa3e771d`  |
| 2397   | No file  | `628caa3e771d`  |
| 2393   | No file  | `628caa3e771d`  |
| 2384   | No file  | `628caa3e771d`  |
| 2378   | No file  | `628caa3e771d`  |
| 2372   | No file  | `628caa3e771d`  |
| 2358   | No file  | `628caa3e771d`  |
| 2352   | No file  | `628caa3e771d`  |
| 2347   | No file  | `628caa3e771d`  |
| 2343   | No file  | `628caa3e771d`  |
| 2335   | No file  | `628caa3e771d`  |
| 2327   | No file  | `628caa3e771d`  |
| 2324   | No file  | `628caa3e771d`  |
| 2319   | No file  | `628caa3e771d`  |
| 2313   | No file  | `628caa3e771d`  |
| 2308   | No file  | `628caa3e771d`  |
| 2302   | No file  | `628caa3e771d`  |
| 2295   | No file  | `628caa3e771d`  |
| 2290   | No file  | `628caa3e771d`  |
| 2284   | No file  | `628caa3e771d`  |
| 2276   | No file  | `628caa3e771d`  |
| 2269   | No file  | `628caa3e771d`  |
| 2259   | No file  | `628caa3e771d`  |
| 2250   | No file  | `628caa3e771d`  |
| 2243   | No file  | `628caa3e771d`  |
| 2235   | No file  | `628caa3e771d`  |
| 2229   | No file  | `628caa3e771d`  |
| 2224   | No file  | `628caa3e771d`  |
| 2218   | No file  | `628caa3e771d`  |
| 2215   | No file  | `628caa3e771d`  |
| 2207   | No file  | `628caa3e771d`  |
| 2203   | No file  | `628caa3e771d`  |
| 2196   | No file  | `628caa3e771d`  |
| 2192   | No file  | `628caa3e771d`  |
| 2189   | No file  | `628caa3e771d`  |
| 2183   | No file  | `628caa3e771d`  |
| 2179   | No file  | `628caa3e771d`  |
| 2171   | No file  | `628caa3e771d`  |
| 2163   | No file  | `628caa3e771d`  |
| 2156   | No file  | `628caa3e771d`  |
| 2151   | No file  | `628caa3e771d`  |
| 2147   | No file  | `628caa3e771d`  |
| 2142   | No file  | `628caa3e771d`  |
| 2138   | No file  | `628caa3e771d`  |
| 2134   | No file  | `628caa3e771d`  |
| 2130   | No file  | `628caa3e771d`  |
| 2122   | No file  | `628caa3e771d`  |
| 2107   | No file  | `628caa3e771d`  |
| 2098   | No file  | `628caa3e771d`  |
| 2089   | No file  | `628caa3e771d`  |
| 2081   | No file  | `628caa3e771d`  |
| 2073   | No file  | `628caa3e771d`  |
| 2067   | No file  | `628caa3e771d`  |
| 2063   | No file  | `628caa3e771d`  |
| 2059   | No file  | `628caa3e771d`  |
| 2052   | No file  | `628caa3e771d`  |
| 2044   | No file  | `628caa3e771d`  |
| 2039   | No file  | `628caa3e771d`  |
| 2032   | No file  | `628caa3e771d`  |
| 2025   | No file  | `628caa3e771d`  |
| 2011   | No file  | `628caa3e771d`  |
| 2005   | No file  | `628caa3e771d`  |
| 2000   | No file  | `628caa3e771d`  |
| 1996   | No file  | `628caa3e771d`  |
| 1991   | No file  | `628caa3e771d`  |
| 1985   | No file  | `628caa3e771d`  |
| 1980   | No file  | `628caa3e771d`  |
| 1969   | No file  | `628caa3e771d`  |
| 1964   | No file  | `628caa3e771d`  |
| 1958   | No file  | `628caa3e771d`  |
| 1950   | No file  | `628caa3e771d`  |
| 1945   | No file  | `628caa3e771d`  |
| 1937   | No file  | `628caa3e771d`  |
| 1933   | No file  | `628caa3e771d`  |
| 1927   | No file  | `628caa3e771d`  |
| 1921   | No file  | `628caa3e771d`  |
| 1914   | No file  | `628caa3e771d`  |
| 1908   | No file  | `628caa3e771d`  |
| 1897   | Layout 2 | `628caa3e771d`  |
| 1892   | Layout 2 | `628caa3e771d`  |
| 1886   | Layout 2 | `628caa3e771d`  |
| 1881   | Layout 2 | `628caa3e771d`  |
| 1871   | Layout 2 | `628caa3e771d`  |
| 1866   | Layout 2 | `628caa3e771d`  |
| 1862   | Layout 2 | `628caa3e771d`  |
| 1854   | Layout 2 | `628caa3e771d`  |
| 1846   | Layout 2 | `628caa3e771d`  |
| 1838   | Layout 2 | `628caa3e771d`  |
| 1832   | Layout 2 | `628caa3e771d`  |
| 1826   | Layout 2 | `628caa3e771d`  |
| 1822   | Layout 2 | `628caa3e771d`  |
| 1818   | Layout 2 | `628caa3e771d`  |
| 1804   | Layout 2 | `628caa3e771d`  |
| 1794   | Layout 2 | `628caa3e771d`  |
| 1790   | Layout 2 | `628caa3e771d`  |
| 1784   | Layout 2 | `628caa3e771d`  |
| 1774   | Layout 2 | `628caa3e771d`  |
| 1771   | Layout 2 | `628caa3e771d`  |
| 1762   | Layout 2 | `628caa3e771d`  |
| 1759   | Layout 2 | `628caa3e771d`  |
| 1754   | Layout 2 | `628caa3e771d`  |
| 1749   | Layout 2 | `628caa3e771d`  |
| 1743   | Layout 2 | `628caa3e771d`  |
| 1737   | Layout 2 | `628caa3e771d`  |
| 1731   | Layout 2 | `628caa3e771d`  |
| 1725   | Layout 2 | `628caa3e771d`  |
| 1717   | Layout 2 | `628caa3e771d`  |
| 1710   | Layout 2 | `628caa3e771d`  |
| 1704   | Layout 2 | `628caa3e771d`  |
| 1698   | Layout 2 | `628caa3e771d`  |
| 1690   | Layout 1 | `628caa3e771d`  |
| 1685   | No file  | `628caa3e771d`  |
| 1680   | No file  | `628caa3e771d`  |
| 1674   | No file  | `628caa3e771d`  |
| 1668   | No file  | `628caa3e771d`  |
| 1659   | No file  | `628caa3e771d`  |
| 1649   | No file  | `628caa3e771d`  |
| 1642   | No file  | `628caa3e771d`  |
| 1636   | No file  | `628caa3e771d`  |
| 1628   | No file  | `628caa3e771d`  |
| 1622   | No file  | `628caa3e771d`  |
| 1614   | No file  | `628caa3e771d`  |
| 1608   | No file  | `628caa3e771d`  |
| 1602   | No file  | `628caa3e771d`  |
| 1598   | No file  | `628caa3e771d`  |
| 1594   | No file  | `628caa3e771d`  |
| 1590   | No file  | `628caa3e771d`  |
| 1587   | No file  | `628caa3e771d`  |
| 1584   | No file  | `628caa3e771d`  |
| 1579   | No file  | `628caa3e771d`  |
| 1572   | No file  | `628caa3e771d`  |
| 1565   | No file  | `628caa3e771d`  |
| 1559   | No file  | `628caa3e771d`  |
| 1554   | No file  | `628caa3e771d`  |
| 1547   | No file  | `628caa3e771d`  |
| 1537   | No file  | `628caa3e771d`  |
| 1529   | No file  | `628caa3e771d`  |
| 1524   | No file  | `628caa3e771d`  |
| 1519   | No file  | `628caa3e771d`  |
| 1509   | No file  | `628caa3e771d`  |
| 1506   | No file  | `628caa3e771d`  |
| 1504   | No file  | `628caa3e771d`  |
| 1500   | No file  | `628caa3e771d`  |
| 1493   | No file  | `628caa3e771d`  |
| 1489   | No file  | `628caa3e771d`  |
| 1485   | No file  | `628caa3e771d`  |
| 1481   | No file  | `628caa3e771d`  |
| 1474   | No file  | `628caa3e771d`  |
| 1466   | No file  | `628caa3e771d`  |
| 1462   | No file  | `628caa3e771d`  |
| 1459   | No file  | `628caa3e771d`  |
| 1453   | No file  | `628caa3e771d`  |
| 1450   | No file  | `628caa3e771d`  |
| 1445   | No file  | `628caa3e771d`  |
| 1439   | No file  | `628caa3e771d`  |
| 1433   | No file  | `628caa3e771d`  |
| 1430   | No file  | `628caa3e771d`  |
| 1426   | No file  | `628caa3e771d`  |
| 1421   | No file  | `628caa3e771d`  |
| 1417   | No file  | `628caa3e771d`  |
| 1416   | No file  | `628caa3e771d`  |
| 1409   | No file  | `628caa3e771d`  |
| 1405   | No file  | `628caa3e771d`  |
| 1401   | No file  | `628caa3e771d`  |
| 1396   | No file  | `628caa3e771d`  |
| 1391   | No file  | `628caa3e771d`  |
| 1390   | No file  | `628caa3e771d`  |
| 1386   | No file  | `628caa3e771d`  |
| 1381   | No file  | `628caa3e771d`  |
| 1379   | No file  | `628caa3e771d`  |
| 1372   | No file  | `628caa3e771d`  |
| 1366   | No file  | `628caa3e771d`  |
| 1364   | No file  | `628caa3e771d`  |
| 1363   | No file  | `628caa3e771d`  |
| 1360   | No file  | `628caa3e771d`  |
| 1358   | No file  | `628caa3e771d`  |
| 1355   | No file  | `628caa3e771d`  |
| 1351   | No file  | `628caa3e771d`  |
| 1348   | No file  | `628caa3e771d`  |
| 1346   | No file  | `628caa3e771d`  |
| 1341   | No file  | `628caa3e771d`  |
| 1340   | No file  | `628caa3e771d`  |
| 1338   | No file  | `628caa3e771d`  |
| 1335   | No file  | `628caa3e771d`  |
| 1333   | No file  | `628caa3e771d`  |
| 1329   | No file  | `628caa3e771d`  |
| 1327   | No file  | `628caa3e771d`  |
| 1324   | No file  | `628caa3e771d`  |
| 1321   | No file  | `628caa3e771d`  |
| 1319   | No file  | `628caa3e771d`  |
| 1318   | No file  | `628caa3e771d`  |
| 1316   | No file  | `628caa3e771d`  |
| 1313   | No file  | `628caa3e771d`  |
| 1311   | No file  | `628caa3e771d`  |
| 1309   | No file  | `628caa3e771d`  |
| 1304   | No file  | `628caa3e771d`  |
| 1292   | No file  | `628caa3e771d`  |
| 1286   | No file  | `628caa3e771d`  |
| 1280   | No file  | `628caa3e771d`  |
| 1276   | No file  | `628caa3e771d`  |
| 1267   | No file  | `628caa3e771d`  |
| 1261   | No file  | `628caa3e771d`  |
| 1256   | No file  | `628caa3e771d`  |
| 1250   | No file  | `628caa3e771d`  |
| 1246   | No file  | `628caa3e771d`  |
| 1239   | No file  | `628caa3e771d`  |
| 1230   | No file  | `628caa3e771d`  |
| 1226   | No file  | `628caa3e771d`  |
| 1220   | No file  | `628caa3e771d`  |
| 1217   | No file  | `628caa3e771d`  |
| 1211   | No file  | `628caa3e771d`  |
| 1210   | No file  | `628caa3e771d`  |
| 1208   | No file  | `628caa3e771d`  |
| 1203   | No file  | `628caa3e771d`  |
| 1197   | No file  | `628caa3e771d`  |
| 1194   | No file  | `628caa3e771d`  |
| 1192   | No file  | `628caa3e771d`  |
| 1187   | No file  | `628caa3e771d`  |
| 1183   | No file  | `628caa3e771d`  |
| 1177   | No file  | `628caa3e771d`  |
| 1173   | No file  | `628caa3e771d`  |
| 1167   | No file  | `628caa3e771d`  |
| 1164   | No file  | `628caa3e771d`  |
| 1156   | No file  | `628caa3e771d`  |
| 1149   | No file  | `628caa3e771d`  |
| 1144   | No file  | `628caa3e771d`  |
| 1137   | No file  | `628caa3e771d`  |
| 1132   | No file  | `628caa3e771d`  |
| 1127   | No file  | `628caa3e771d`  |
| 1122   | No file  | `628caa3e771d`  |
| 1118   | No file  | `628caa3e771d`  |
| 1114   | No file  | `628caa3e771d`  |
| 1109   | No file  | `628caa3e771d`  |
| 1102   | No file  | `628caa3e771d`  |
| 1096   | No file  | `628caa3e771d`  |
| 1088   | No file  | `628caa3e771d`  |
| 1081   | No file  | `628caa3e771d`  |
| 1076   | No file  | `628caa3e771d`  |
| 1069   | No file  | `628caa3e771d`  |
| 1064   | No file  | `628caa3e771d`  |
| 1058   | No file  | `628caa3e771d`  |
| 1051   | No file  | `628caa3e771d`  |
| 1044   | No file  | `628caa3e771d`  |
| 1036   | No file  | `628caa3e771d`  |
| 1026   | No file  | `628caa3e771d`  |
| 1016   | No file  | `628caa3e771d`  |
| 1009   | No file  | `628caa3e771d`  |
| 1005   | No file  | `628caa3e771d`  |
| 1000   | No file  | `628caa3e771d`  |
| 998    | No file  | `628caa3e771d`  |
| 990    | No file  | `628caa3e771d`  |
| 979    | No file  | `628caa3e771d`  |
| 972    | No file  | `628caa3e771d`  |
| 963    | No file  | `628caa3e771d`  |
| 955    | No file  | `628caa3e771d`  |
| 946    | No file  | `628caa3e771d`  |
| 938    | No file  | `628caa3e771d`  |
| 927    | No file  | `628caa3e771d`  |
| 911    | No file  | `628caa3e771d`  |
| 904    | No file  | `628caa3e771d`  |
| 899    | No file  | `628caa3e771d`  |
| 894    | No file  | `628caa3e771d`  |
| 885    | No file  | `628caa3e771d`  |
| 879    | No file  | `628caa3e771d`  |
| 872    | No file  | `628caa3e771d`  |
| 864    | No file  | `628caa3e771d`  |
| 855    | No file  | `628caa3e771d`  |
| 853    | No file  | `628caa3e771d`  |
| 845    | No file  | `628caa3e771d`  |
| 837    | No file  | `628caa3e771d`  |
| 829    | No file  | `628caa3e771d`  |
| 822    | No file  | `628caa3e771d`  |
| 814    | No file  | `628caa3e771d`  |
| 805    | No file  | `628caa3e771d`  |
| 794    | No file  | `628caa3e771d`  |
| 787    | No file  | `628caa3e771d`  |
| 780    | No file  | `628caa3e771d`  |
| 771    | No file  | `628caa3e771d`  |
| 760    | No file  | `628caa3e771d`  |
| 748    | No file  | `628caa3e771d`  |
| 741    | No file  | `628caa3e771d`  |
| 736    | No file  | `628caa3e771d`  |
| 731    | No file  | `628caa3e771d`  |
| 723    | No file  | `628caa3e771d`  |
| 711    | No file  | `628caa3e771d`  |
| 707    | No file  | `628caa3e771d`  |
| 697    | No file  | `628caa3e771d`  |
| 689    | No file  | `628caa3e771d`  |
| 683    | No file  | `628caa3e771d`  |
| 678    | No file  | `628caa3e771d`  |
| 670    | No file  | `628caa3e771d`  |
| 661    | No file  | `628caa3e771d`  |
| 656    | No file  | `628caa3e771d`  |
| 652    | No file  | `628caa3e771d`  |
| 643    | No file  | `628caa3e771d`  |
| 637    | No file  | `628caa3e771d`  |
| 630    | No file  | `628caa3e771d`  |
| 627    | No file  | `628caa3e771d`  |
| 621    | No file  | `628caa3e771d`  |
| 617    | No file  | `628caa3e771d`  |
| 615    | No file  | `628caa3e771d`  |
| 606    | No file  | `628caa3e771d`  |
| 599    | No file  | `628caa3e771d`  |
| 592    | No file  | `628caa3e771d`  |
| 586    | No file  | `628caa3e771d`  |
| 577    | No file  | `628caa3e771d`  |
| 569    | No file  | `628caa3e771d`  |
| 561    | No file  | `628caa3e771d`  |
| 554    | No file  | `628caa3e771d`  |
| 542    | No file  | `628caa3e771d`  |
| 532    | No file  | `628caa3e771d`  |
| 531    | No file  | `628caa3e771d`  |
| 526    | No file  | `628caa3e771d`  |
| 521    | No file  | `628caa3e771d`  |
| 517    | No file  | `628caa3e771d`  |
| 510    | No file  | `628caa3e771d`  |
| 508    | No file  | `628caa3e771d`  |
| 504    | No file  | `628caa3e771d`  |
| 497    | No file  | `628caa3e771d`  |
| 491    | No file  | `628caa3e771d`  |
| 485    | No file  | `628caa3e771d`  |
| 478    | No file  | `628caa3e771d`  |
| 472    | No file  | `628caa3e771d`  |
| 466    | No file  | `628caa3e771d`  |
| 457    | No file  | `628caa3e771d`  |
| 452    | No file  | `628caa3e771d`  |
| 449    | No file  | `628caa3e771d`  |
| 435    | No file  | `628caa3e771d`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type         | Field        | Notes                                          |
| ------------------- | ------------ | ------------ | ---------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                   |
| `+0x04`             | u32          | count        | Number of rows, `1` on every client           |
| `+0x08`             | Row[count]   | rows         | See Row                                        |
| `rows+0x00`         | String Table | string_table | See String Table                               |
| `string_table+0x00` | u32          | table_start  | Offset of the string table, where the rows end |
| `string_table+0x04` | u32          | zero         | Always `0`                                     |

### Row (41 bytes)

| Offset  | Type | Field       | Notes                                          |
| ------- | ---- | ----------- | ---------------------------------------------- |
| `+0x00` | f32  | position_x  | World position                                 |
| `+0x04` | f32  | position_y  | World position, height                         |
| `+0x08` | f32  | position_z  | World position                                 |
| `+0x0C` | u32  | index       | Row key                                        |
| `+0x10` | f32  | radius      | `200` on client 1784                           |
| `+0x14` | u8   | param_type  | `1` on every client                            |
| `+0x15` | u32  | param_0_ref | String table index of the parameter            |
| `+0x19` | i64  | cool_time   | `3` on client 1784                             |
| `+0x21` | i64  | unknown_21  | `0` on every client                            |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | UTF-8 or UTF-16 text |

## Layout 1

The row ends at `param_0_ref`, with no cooldown. Only the Row differs from
Layout 2. The one client of this layout holds the same event at a height of
-4295 with a radius of 300.

### Row (25 bytes)

| Offset  | Type | Field       | Notes |
| ------- | ---- | ----------- | ----- |
| `+0x00` | f32  | position_x  |       |
| `+0x04` | f32  | position_y  |       |
| `+0x08` | f32  | position_z  |       |
| `+0x0C` | u32  | index       |       |
| `+0x10` | f32  | radius      |       |
| `+0x14` | u8   | param_type  |       |
| `+0x15` | u32  | param_0_ref |       |

## Field Names

The `AreaEventCall` sheet of a private server's `DataSheets.bexcel` on client
1784 has the columns `PositionX`, `PositionY`, `PositionZ`, `Index`,
`Radius`, `ParamType`, `Param0` and `CoolTime`. Its one row equals the client
1784 file in every column. The game code of client 1784 refuses a row with a
position of 0, 0, 0, a negative index, radius or cooldown, or a `param_type`
of `0`.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/scene_tables.py`.

## Open Questions

### The Last I64

`unknown_21` is `0` on every client and has no column in the sheet. A row
with another value, or the game code that reads the loaded struct, would name
it.

### Unit of the Cooldown

`cool_time` is `3` on the only row. The sheet gives no unit.
