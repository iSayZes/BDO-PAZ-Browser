# `battleroyalgrowthstaticstatus.bss` Format

## Purpose

The AP (`dd`) and damage reduction (`pv`) a battle royale (Shadow Arena)
player gains as the number of players left goes down. The file name has one
`e` less than its siblings (`battleroyalgrowth`). Clients 1774 to 2538 ship
the file with no rows, and it is gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------------------------- | ----- | -------------- | --------- |
| 1      | 1036 and later | `battleroyalgrowthstaticstatus.bss` | 20    | 1 String Table | 4         |

| Layout | File                                | Known         | Unknown    |
| ------ | ----------------------------------- | ------------- | ---------- |
| 1      | `battleroyalgrowthstaticstatus.bss` | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `c985d5575096`  |
| 3561   | No file  | `c985d5575096`  |
| 3537   | No file  | `c985d5575096`  |
| 3483   | No file  | `c985d5575096`  |
| 3482   | No file  | `c985d5575096`  |
| 3474   | No file  | `c985d5575096`  |
| 3473   | No file  | `c985d5575096`  |
| 3464   | No file  | `c985d5575096`  |
| 3458   | No file  | `c985d5575096`  |
| 3454   | No file  | `c985d5575096`  |
| 3444   | No file  | `c985d5575096`  |
| 3435   | No file  | `c985d5575096`  |
| 3426   | No file  | `c985d5575096`  |
| 3418   | No file  | `c985d5575096`  |
| 3412   | No file  | `c985d5575096`  |
| 3402   | No file  | `c985d5575096`  |
| 3396   | No file  | `c985d5575096`  |
| 3387   | No file  | `c985d5575096`  |
| 3381   | No file  | `c985d5575096`  |
| 3373   | No file  | `c985d5575096`  |
| 3364   | No file  | `c985d5575096`  |
| 3356   | No file  | `c985d5575096`  |
| 3349   | No file  | `c985d5575096`  |
| 3342   | No file  | `c985d5575096`  |
| 3335   | No file  | `c985d5575096`  |
| 3326   | No file  | `c985d5575096`  |
| 3321   | No file  | `c985d5575096`  |
| 3314   | No file  | `c985d5575096`  |
| 3303   | No file  | `c985d5575096`  |
| 3302   | No file  | `c985d5575096`  |
| 3293   | No file  | `c985d5575096`  |
| 3283   | No file  | `c985d5575096`  |
| 3275   | No file  | `c985d5575096`  |
| 3267   | No file  | `c985d5575096`  |
| 3258   | No file  | `c985d5575096`  |
| 3251   | No file  | `c985d5575096`  |
| 3242   | No file  | `c985d5575096`  |
| 3235   | No file  | `c985d5575096`  |
| 3229   | No file  | `c985d5575096`  |
| 3212   | No file  | `c985d5575096`  |
| 3203   | No file  | `c985d5575096`  |
| 3193   | No file  | `c985d5575096`  |
| 3186   | No file  | `c985d5575096`  |
| 3177   | No file  | `c985d5575096`  |
| 3169   | No file  | `c985d5575096`  |
| 3158   | No file  | `c985d5575096`  |
| 3151   | No file  | `c985d5575096`  |
| 3144   | No file  | `c985d5575096`  |
| 3133   | No file  | `c985d5575096`  |
| 3125   | No file  | `c985d5575096`  |
| 3118   | No file  | `c985d5575096`  |
| 3111   | No file  | `c985d5575096`  |
| 3103   | No file  | `c985d5575096`  |
| 3095   | No file  | `c985d5575096`  |
| 3086   | No file  | `c985d5575096`  |
| 3072   | No file  | `c985d5575096`  |
| 3062   | No file  | `c985d5575096`  |
| 3052   | No file  | `c985d5575096`  |
| 3045   | No file  | `c985d5575096`  |
| 3037   | No file  | `c985d5575096`  |
| 3030   | No file  | `c985d5575096`  |
| 3021   | No file  | `c985d5575096`  |
| 3012   | No file  | `c985d5575096`  |
| 3002   | No file  | `c985d5575096`  |
| 2995   | No file  | `c985d5575096`  |
| 2987   | No file  | `c985d5575096`  |
| 2978   | No file  | `c985d5575096`  |
| 2970   | No file  | `c985d5575096`  |
| 2959   | No file  | `c985d5575096`  |
| 2951   | No file  | `c985d5575096`  |
| 2942   | No file  | `c985d5575096`  |
| 2935   | No file  | `c985d5575096`  |
| 2932   | No file  | `c985d5575096`  |
| 2923   | No file  | `c985d5575096`  |
| 2919   | No file  | `c985d5575096`  |
| 2907   | No file  | `c985d5575096`  |
| 2900   | No file  | `c985d5575096`  |
| 2891   | No file  | `c985d5575096`  |
| 2882   | No file  | `c985d5575096`  |
| 2872   | No file  | `c985d5575096`  |
| 2863   | No file  | `c985d5575096`  |
| 2855   | No file  | `c985d5575096`  |
| 2849   | No file  | `c985d5575096`  |
| 2844   | No file  | `c985d5575096`  |
| 2834   | No file  | `c985d5575096`  |
| 2825   | No file  | `c985d5575096`  |
| 2819   | No file  | `c985d5575096`  |
| 2811   | No file  | `c985d5575096`  |
| 2803   | No file  | `c985d5575096`  |
| 2794   | No file  | `c985d5575096`  |
| 2783   | No file  | `c985d5575096`  |
| 2774   | No file  | `c985d5575096`  |
| 2765   | No file  | `c985d5575096`  |
| 2756   | No file  | `c985d5575096`  |
| 2750   | No file  | `c985d5575096`  |
| 2743   | No file  | `c985d5575096`  |
| 2736   | No file  | `c985d5575096`  |
| 2726   | No file  | `c985d5575096`  |
| 2717   | No file  | `c985d5575096`  |
| 2709   | No file  | `c985d5575096`  |
| 2703   | No file  | `c985d5575096`  |
| 2695   | No file  | `c985d5575096`  |
| 2684   | No file  | `c985d5575096`  |
| 2672   | No file  | `c985d5575096`  |
| 2665   | No file  | `c985d5575096`  |
| 2657   | No file  | `c985d5575096`  |
| 2649   | No file  | `c985d5575096`  |
| 2644   | No file  | `c985d5575096`  |
| 2637   | No file  | `c985d5575096`  |
| 2629   | No file  | `c985d5575096`  |
| 2619   | No file  | `c985d5575096`  |
| 2612   | No file  | `c985d5575096`  |
| 2606   | No file  | `c985d5575096`  |
| 2602   | No file  | `c985d5575096`  |
| 2601   | No file  | `c985d5575096`  |
| 2592   | No file  | `c985d5575096`  |
| 2583   | No file  | `c985d5575096`  |
| 2575   | No file  | `c985d5575096`  |
| 2567   | No file  | `c985d5575096`  |
| 2560   | No file  | `c985d5575096`  |
| 2553   | No file  | `c985d5575096`  |
| 2545   | No file  | `c985d5575096`  |
| 2538   | Layout 1 | `c985d5575096`  |
| 2529   | Layout 1 | `c985d5575096`  |
| 2519   | Layout 1 | `c985d5575096`  |
| 2513   | Layout 1 | `c985d5575096`  |
| 2510   | Layout 1 | `c985d5575096`  |
| 2507   | Layout 1 | `c985d5575096`  |
| 2503   | Layout 1 | `c985d5575096`  |
| 2498   | Layout 1 | `c985d5575096`  |
| 2492   | Layout 1 | `c985d5575096`  |
| 2487   | Layout 1 | `c985d5575096`  |
| 2480   | Layout 1 | `c985d5575096`  |
| 2474   | Layout 1 | `c985d5575096`  |
| 2468   | Layout 1 | `c985d5575096`  |
| 2460   | Layout 1 | `c985d5575096`  |
| 2453   | Layout 1 | `c985d5575096`  |
| 2444   | Layout 1 | `c985d5575096`  |
| 2438   | Layout 1 | `c985d5575096`  |
| 2434   | Layout 1 | `c985d5575096`  |
| 2429   | Layout 1 | `c985d5575096`  |
| 2421   | Layout 1 | `c985d5575096`  |
| 2414   | Layout 1 | `c985d5575096`  |
| 2407   | Layout 1 | `c985d5575096`  |
| 2401   | Layout 1 | `c985d5575096`  |
| 2397   | Layout 1 | `c985d5575096`  |
| 2393   | Layout 1 | `c985d5575096`  |
| 2384   | Layout 1 | `c985d5575096`  |
| 2378   | Layout 1 | `c985d5575096`  |
| 2372   | Layout 1 | `c985d5575096`  |
| 2358   | Layout 1 | `c985d5575096`  |
| 2352   | Layout 1 | `c985d5575096`  |
| 2347   | Layout 1 | `c985d5575096`  |
| 2343   | Layout 1 | `c985d5575096`  |
| 2335   | Layout 1 | `c985d5575096`  |
| 2327   | Layout 1 | `c985d5575096`  |
| 2324   | Layout 1 | `c985d5575096`  |
| 2319   | Layout 1 | `c985d5575096`  |
| 2313   | Layout 1 | `c985d5575096`  |
| 2308   | Layout 1 | `c985d5575096`  |
| 2302   | Layout 1 | `c985d5575096`  |
| 2295   | Layout 1 | `c985d5575096`  |
| 2290   | Layout 1 | `c985d5575096`  |
| 2284   | Layout 1 | `c985d5575096`  |
| 2276   | Layout 1 | `c985d5575096`  |
| 2269   | Layout 1 | `c985d5575096`  |
| 2259   | Layout 1 | `c985d5575096`  |
| 2250   | Layout 1 | `c985d5575096`  |
| 2243   | Layout 1 | `c985d5575096`  |
| 2235   | Layout 1 | `c985d5575096`  |
| 2229   | Layout 1 | `c985d5575096`  |
| 2224   | Layout 1 | `c985d5575096`  |
| 2218   | Layout 1 | `c985d5575096`  |
| 2215   | Layout 1 | `c985d5575096`  |
| 2207   | Layout 1 | `c985d5575096`  |
| 2203   | Layout 1 | `c985d5575096`  |
| 2196   | Layout 1 | `c985d5575096`  |
| 2192   | Layout 1 | `c985d5575096`  |
| 2189   | Layout 1 | `c985d5575096`  |
| 2183   | Layout 1 | `c985d5575096`  |
| 2179   | Layout 1 | `c985d5575096`  |
| 2171   | Layout 1 | `c985d5575096`  |
| 2163   | Layout 1 | `c985d5575096`  |
| 2156   | Layout 1 | `c985d5575096`  |
| 2151   | Layout 1 | `c985d5575096`  |
| 2147   | Layout 1 | `c985d5575096`  |
| 2142   | Layout 1 | `c985d5575096`  |
| 2138   | Layout 1 | `c985d5575096`  |
| 2134   | Layout 1 | `c985d5575096`  |
| 2130   | Layout 1 | `c985d5575096`  |
| 2122   | Layout 1 | `c985d5575096`  |
| 2107   | Layout 1 | `c985d5575096`  |
| 2098   | Layout 1 | `c985d5575096`  |
| 2089   | Layout 1 | `c985d5575096`  |
| 2081   | Layout 1 | `c985d5575096`  |
| 2073   | Layout 1 | `c985d5575096`  |
| 2067   | Layout 1 | `c985d5575096`  |
| 2063   | Layout 1 | `c985d5575096`  |
| 2059   | Layout 1 | `c985d5575096`  |
| 2052   | Layout 1 | `c985d5575096`  |
| 2044   | Layout 1 | `c985d5575096`  |
| 2039   | Layout 1 | `c985d5575096`  |
| 2032   | Layout 1 | `c985d5575096`  |
| 2025   | Layout 1 | `c985d5575096`  |
| 2011   | Layout 1 | `c985d5575096`  |
| 2005   | Layout 1 | `c985d5575096`  |
| 2000   | Layout 1 | `c985d5575096`  |
| 1996   | Layout 1 | `c985d5575096`  |
| 1991   | Layout 1 | `c985d5575096`  |
| 1985   | Layout 1 | `c985d5575096`  |
| 1980   | Layout 1 | `c985d5575096`  |
| 1969   | Layout 1 | `c985d5575096`  |
| 1964   | Layout 1 | `c985d5575096`  |
| 1958   | Layout 1 | `c985d5575096`  |
| 1950   | Layout 1 | `c985d5575096`  |
| 1945   | Layout 1 | `c985d5575096`  |
| 1937   | Layout 1 | `c985d5575096`  |
| 1933   | Layout 1 | `c985d5575096`  |
| 1927   | Layout 1 | `c985d5575096`  |
| 1921   | Layout 1 | `c985d5575096`  |
| 1914   | Layout 1 | `c985d5575096`  |
| 1908   | Layout 1 | `c985d5575096`  |
| 1897   | Layout 1 | `c985d5575096`  |
| 1892   | Layout 1 | `c985d5575096`  |
| 1886   | Layout 1 | `c985d5575096`  |
| 1881   | Layout 1 | `c985d5575096`  |
| 1871   | Layout 1 | `c985d5575096`  |
| 1866   | Layout 1 | `c985d5575096`  |
| 1862   | Layout 1 | `c985d5575096`  |
| 1854   | Layout 1 | `c985d5575096`  |
| 1846   | Layout 1 | `c985d5575096`  |
| 1838   | Layout 1 | `c985d5575096`  |
| 1832   | Layout 1 | `c985d5575096`  |
| 1826   | Layout 1 | `c985d5575096`  |
| 1822   | Layout 1 | `c985d5575096`  |
| 1818   | Layout 1 | `c985d5575096`  |
| 1804   | Layout 1 | `c985d5575096`  |
| 1794   | Layout 1 | `c985d5575096`  |
| 1790   | Layout 1 | `c985d5575096`  |
| 1784   | Layout 1 | `c985d5575096`  |
| 1774   | Layout 1 | `c985d5575096`  |
| 1771   | Layout 1 | `c985d5575096`  |
| 1762   | Layout 1 | `c985d5575096`  |
| 1759   | Layout 1 | `c985d5575096`  |
| 1754   | Layout 1 | `c985d5575096`  |
| 1749   | Layout 1 | `c985d5575096`  |
| 1743   | Layout 1 | `c985d5575096`  |
| 1737   | Layout 1 | `c985d5575096`  |
| 1731   | Layout 1 | `c985d5575096`  |
| 1725   | Layout 1 | `c985d5575096`  |
| 1717   | Layout 1 | `c985d5575096`  |
| 1710   | Layout 1 | `c985d5575096`  |
| 1704   | Layout 1 | `c985d5575096`  |
| 1698   | Layout 1 | `c985d5575096`  |
| 1690   | Layout 1 | `c985d5575096`  |
| 1685   | Layout 1 | `c985d5575096`  |
| 1680   | Layout 1 | `c985d5575096`  |
| 1674   | Layout 1 | `c985d5575096`  |
| 1668   | Layout 1 | `c985d5575096`  |
| 1659   | Layout 1 | `c985d5575096`  |
| 1649   | Layout 1 | `c985d5575096`  |
| 1642   | Layout 1 | `c985d5575096`  |
| 1636   | Layout 1 | `c985d5575096`  |
| 1628   | Layout 1 | `c985d5575096`  |
| 1622   | Layout 1 | `c985d5575096`  |
| 1614   | Layout 1 | `c985d5575096`  |
| 1608   | Layout 1 | `c985d5575096`  |
| 1602   | Layout 1 | `c985d5575096`  |
| 1598   | Layout 1 | `c985d5575096`  |
| 1594   | Layout 1 | `c985d5575096`  |
| 1590   | Layout 1 | `c985d5575096`  |
| 1587   | Layout 1 | `c985d5575096`  |
| 1584   | Layout 1 | `c985d5575096`  |
| 1579   | Layout 1 | `c985d5575096`  |
| 1572   | Layout 1 | `c985d5575096`  |
| 1565   | Layout 1 | `c985d5575096`  |
| 1559   | Layout 1 | `c985d5575096`  |
| 1554   | Layout 1 | `c985d5575096`  |
| 1547   | Layout 1 | `c985d5575096`  |
| 1537   | Layout 1 | `c985d5575096`  |
| 1529   | Layout 1 | `c985d5575096`  |
| 1524   | Layout 1 | `c985d5575096`  |
| 1519   | Layout 1 | `c985d5575096`  |
| 1509   | Layout 1 | `c985d5575096`  |
| 1506   | Layout 1 | `c985d5575096`  |
| 1504   | Layout 1 | `c985d5575096`  |
| 1500   | Layout 1 | `c985d5575096`  |
| 1493   | Layout 1 | `c985d5575096`  |
| 1489   | Layout 1 | `c985d5575096`  |
| 1485   | Layout 1 | `c985d5575096`  |
| 1481   | Layout 1 | `c985d5575096`  |
| 1474   | Layout 1 | `c985d5575096`  |
| 1466   | Layout 1 | `c985d5575096`  |
| 1462   | Layout 1 | `c985d5575096`  |
| 1459   | Layout 1 | `c985d5575096`  |
| 1453   | Layout 1 | `c985d5575096`  |
| 1450   | Layout 1 | `c985d5575096`  |
| 1445   | Layout 1 | `c985d5575096`  |
| 1439   | Layout 1 | `c985d5575096`  |
| 1433   | Layout 1 | `c985d5575096`  |
| 1430   | Layout 1 | `c985d5575096`  |
| 1426   | Layout 1 | `c985d5575096`  |
| 1421   | Layout 1 | `c985d5575096`  |
| 1417   | Layout 1 | `c985d5575096`  |
| 1416   | Layout 1 | `c985d5575096`  |
| 1409   | Layout 1 | `c985d5575096`  |
| 1405   | Layout 1 | `c985d5575096`  |
| 1401   | Layout 1 | `c985d5575096`  |
| 1396   | Layout 1 | `c985d5575096`  |
| 1391   | Layout 1 | `c985d5575096`  |
| 1390   | Layout 1 | `c985d5575096`  |
| 1386   | Layout 1 | `c985d5575096`  |
| 1381   | Layout 1 | `c985d5575096`  |
| 1379   | Layout 1 | `c985d5575096`  |
| 1372   | Layout 1 | `c985d5575096`  |
| 1366   | Layout 1 | `c985d5575096`  |
| 1364   | Layout 1 | `c985d5575096`  |
| 1363   | Layout 1 | `c985d5575096`  |
| 1360   | Layout 1 | `c985d5575096`  |
| 1358   | Layout 1 | `c985d5575096`  |
| 1355   | Layout 1 | `c985d5575096`  |
| 1351   | Layout 1 | `c985d5575096`  |
| 1348   | Layout 1 | `c985d5575096`  |
| 1346   | Layout 1 | `c985d5575096`  |
| 1341   | Layout 1 | `c985d5575096`  |
| 1340   | Layout 1 | `c985d5575096`  |
| 1338   | Layout 1 | `c985d5575096`  |
| 1335   | Layout 1 | `c985d5575096`  |
| 1333   | Layout 1 | `c985d5575096`  |
| 1329   | Layout 1 | `c985d5575096`  |
| 1327   | Layout 1 | `c985d5575096`  |
| 1324   | Layout 1 | `c985d5575096`  |
| 1321   | Layout 1 | `c985d5575096`  |
| 1319   | Layout 1 | `c985d5575096`  |
| 1318   | Layout 1 | `c985d5575096`  |
| 1316   | Layout 1 | `c985d5575096`  |
| 1313   | Layout 1 | `c985d5575096`  |
| 1311   | Layout 1 | `c985d5575096`  |
| 1309   | Layout 1 | `c985d5575096`  |
| 1304   | Layout 1 | `c985d5575096`  |
| 1292   | Layout 1 | `c985d5575096`  |
| 1286   | Layout 1 | `c985d5575096`  |
| 1280   | Layout 1 | `c985d5575096`  |
| 1276   | Layout 1 | `c985d5575096`  |
| 1267   | Layout 1 | `c985d5575096`  |
| 1261   | Layout 1 | `c985d5575096`  |
| 1256   | Layout 1 | `c985d5575096`  |
| 1250   | Layout 1 | `c985d5575096`  |
| 1246   | Layout 1 | `c985d5575096`  |
| 1239   | Layout 1 | `c985d5575096`  |
| 1230   | Layout 1 | `c985d5575096`  |
| 1226   | Layout 1 | `c985d5575096`  |
| 1220   | Layout 1 | `c985d5575096`  |
| 1217   | Layout 1 | `c985d5575096`  |
| 1211   | Layout 1 | `c985d5575096`  |
| 1210   | Layout 1 | `c985d5575096`  |
| 1208   | Layout 1 | `c985d5575096`  |
| 1203   | Layout 1 | `c985d5575096`  |
| 1197   | Layout 1 | `c985d5575096`  |
| 1194   | Layout 1 | `c985d5575096`  |
| 1192   | Layout 1 | `c985d5575096`  |
| 1187   | Layout 1 | `c985d5575096`  |
| 1183   | Layout 1 | `c985d5575096`  |
| 1177   | Layout 1 | `c985d5575096`  |
| 1173   | Layout 1 | `c985d5575096`  |
| 1167   | Layout 1 | `c985d5575096`  |
| 1164   | Layout 1 | `c985d5575096`  |
| 1156   | Layout 1 | `c985d5575096`  |
| 1149   | Layout 1 | `c985d5575096`  |
| 1144   | Layout 1 | `c985d5575096`  |
| 1137   | Layout 1 | `c985d5575096`  |
| 1132   | Layout 1 | `c985d5575096`  |
| 1127   | Layout 1 | `c985d5575096`  |
| 1122   | Layout 1 | `c985d5575096`  |
| 1118   | Layout 1 | `c985d5575096`  |
| 1114   | Layout 1 | `c985d5575096`  |
| 1109   | Layout 1 | `c985d5575096`  |
| 1102   | Layout 1 | `c985d5575096`  |
| 1096   | Layout 1 | `c985d5575096`  |
| 1088   | Layout 1 | `c985d5575096`  |
| 1081   | Layout 1 | `c985d5575096`  |
| 1076   | Layout 1 | `c985d5575096`  |
| 1069   | Layout 1 | `c985d5575096`  |
| 1064   | Layout 1 | `c985d5575096`  |
| 1058   | Layout 1 | `c985d5575096`  |
| 1051   | Layout 1 | `c985d5575096`  |
| 1044   | Layout 1 | `c985d5575096`  |
| 1036   | Layout 1 | `c985d5575096`  |
| 1026   | No file  | `c985d5575096`  |
| 1016   | No file  | `c985d5575096`  |
| 1009   | No file  | `c985d5575096`  |
| 1005   | No file  | `c985d5575096`  |
| 1000   | No file  | `c985d5575096`  |
| 998    | No file  | `c985d5575096`  |
| 990    | No file  | `c985d5575096`  |
| 979    | No file  | `c985d5575096`  |
| 972    | No file  | `c985d5575096`  |
| 963    | No file  | `c985d5575096`  |
| 955    | No file  | `c985d5575096`  |
| 946    | No file  | `c985d5575096`  |
| 938    | No file  | `c985d5575096`  |
| 927    | No file  | `c985d5575096`  |
| 911    | No file  | `c985d5575096`  |
| 904    | No file  | `c985d5575096`  |
| 899    | No file  | `c985d5575096`  |
| 894    | No file  | `c985d5575096`  |
| 885    | No file  | `c985d5575096`  |
| 879    | No file  | `c985d5575096`  |
| 872    | No file  | `c985d5575096`  |
| 864    | No file  | `c985d5575096`  |
| 855    | No file  | `c985d5575096`  |
| 853    | No file  | `c985d5575096`  |
| 845    | No file  | `c985d5575096`  |
| 837    | No file  | `c985d5575096`  |
| 829    | No file  | `c985d5575096`  |
| 822    | No file  | `c985d5575096`  |
| 814    | No file  | `c985d5575096`  |
| 805    | No file  | `c985d5575096`  |
| 794    | No file  | `c985d5575096`  |
| 787    | No file  | `c985d5575096`  |
| 780    | No file  | `c985d5575096`  |
| 771    | No file  | `c985d5575096`  |
| 760    | No file  | `c985d5575096`  |
| 748    | No file  | `c985d5575096`  |
| 741    | No file  | `c985d5575096`  |
| 736    | No file  | `c985d5575096`  |
| 731    | No file  | `c985d5575096`  |
| 723    | No file  | `c985d5575096`  |
| 711    | No file  | `c985d5575096`  |
| 707    | No file  | `c985d5575096`  |
| 697    | No file  | `c985d5575096`  |
| 689    | No file  | `c985d5575096`  |
| 683    | No file  | `c985d5575096`  |
| 678    | No file  | `c985d5575096`  |
| 670    | No file  | `c985d5575096`  |
| 661    | No file  | `c985d5575096`  |
| 656    | No file  | `c985d5575096`  |
| 652    | No file  | `c985d5575096`  |
| 643    | No file  | `c985d5575096`  |
| 637    | No file  | `c985d5575096`  |
| 630    | No file  | `c985d5575096`  |
| 627    | No file  | `c985d5575096`  |
| 621    | No file  | `c985d5575096`  |
| 617    | No file  | `c985d5575096`  |
| 615    | No file  | `c985d5575096`  |
| 606    | No file  | `c985d5575096`  |
| 599    | No file  | `c985d5575096`  |
| 592    | No file  | `c985d5575096`  |
| 586    | No file  | `c985d5575096`  |
| 577    | No file  | `c985d5575096`  |
| 569    | No file  | `c985d5575096`  |
| 561    | No file  | `c985d5575096`  |
| 554    | No file  | `c985d5575096`  |
| 542    | No file  | `c985d5575096`  |
| 532    | No file  | `c985d5575096`  |
| 531    | No file  | `c985d5575096`  |
| 526    | No file  | `c985d5575096`  |
| 521    | No file  | `c985d5575096`  |
| 517    | No file  | `c985d5575096`  |
| 510    | No file  | `c985d5575096`  |
| 508    | No file  | `c985d5575096`  |
| 504    | No file  | `c985d5575096`  |
| 497    | No file  | `c985d5575096`  |
| 491    | No file  | `c985d5575096`  |
| 485    | No file  | `c985d5575096`  |
| 478    | No file  | `c985d5575096`  |
| 472    | No file  | `c985d5575096`  |
| 466    | No file  | `c985d5575096`  |
| 457    | No file  | `c985d5575096`  |
| 452    | No file  | `c985d5575096`  |
| 449    | No file  | `c985d5575096`  |
| 435    | No file  | `c985d5575096`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                                       |
| ------------------- | -------------- | ------------ | ----------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                |
| `+0x04`             | u32            | row_count    | Number of rows: `5` up to client 1771, `0` from client 1774 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                     |
| `rows+0x00`         | String Table   | string_table | See String Table                                            |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends               |
| `string_table+0x04` | u32            | zero         | Always `0`                                                  |

### Row (12 bytes)

| Offset  | Type | Field       | Notes                                                                       |
| ------- | ---- | ----------- | --------------------------------------------------------------------------- |
| `+0x00` | u32  | remain_user | `RemainUser`: `50`, `40`, `30`, `20` and `10`                               |
| `+0x04` | f32  | dd          | `DD`: `0`, `3`, `6`, `10` and `15` up to client 1118, `0` from client 1122  |
| `+0x08` | f32  | pv          | `PV`: `0`, `5`, `10`, `15` and `20` up to client 1118, `0` from client 1122 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Field Names

The names are the columns of the `BattleLoyaleGrowth_Table` sheet of the
version 1784 server datasheets (that spelling). All 5 rows of client 1771
equal the sheet, whose `Level` column (`1` to `5`) is the row's position and
is not stored.

## Notes

- Clients 1036 to 1246 ship the file as
  `#na#battleroyalgrowthstaticstatus.bss`.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/battleroyale_tables.py`.
