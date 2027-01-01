# `worldmaphousedecostaticstatusmanager.bss` Format

## Purpose

The world map models of the guild siege buildings: per building character
(the command post and the four fortresses, `2008` to `2012`) the model the
world map draws at its place and the object change level the model stands
for.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                       | Bytes | Records | Row bytes               |
| ------ | -------------- | ------------------------------------------ | ----- | ------- | ----------------------- |
| 2      | 3561 and later | `worldmaphousedecostaticstatusmanager.bss` | 230   | 5 Row   | 41 to 53, 45 on average |
| 1      | 3002 to 3537   | `worldmaphousedecostaticstatusmanager.bss` | 210   | 5 Row   | 37 to 49, 41 on average |

| Layout | File                                       | Known          | Unknown    |
| ------ | ------------------------------------------ | -------------- | ---------- |
| 2      | `worldmaphousedecostaticstatusmanager.bss` | 230 B (100.0%) | 0 B (0.0%) |
| 1      | `worldmaphousedecostaticstatusmanager.bss` | 210 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `d9efb535ed77`  |
| 3561   | Layout 2 | `d9efb535ed77`  |
| 3537   | Layout 1 | `d9efb535ed77`  |
| 3483   | Layout 1 | `d9efb535ed77`  |
| 3482   | Layout 1 | `d9efb535ed77`  |
| 3474   | Layout 1 | `d9efb535ed77`  |
| 3473   | Layout 1 | `d9efb535ed77`  |
| 3464   | Layout 1 | `d9efb535ed77`  |
| 3458   | Layout 1 | `d9efb535ed77`  |
| 3454   | Layout 1 | `d9efb535ed77`  |
| 3444   | Layout 1 | `d9efb535ed77`  |
| 3435   | Layout 1 | `d9efb535ed77`  |
| 3426   | Layout 1 | `d9efb535ed77`  |
| 3418   | Layout 1 | `d9efb535ed77`  |
| 3412   | Layout 1 | `d9efb535ed77`  |
| 3402   | Layout 1 | `d9efb535ed77`  |
| 3396   | Layout 1 | `d9efb535ed77`  |
| 3387   | Layout 1 | `d9efb535ed77`  |
| 3381   | Layout 1 | `d9efb535ed77`  |
| 3373   | Layout 1 | `d9efb535ed77`  |
| 3364   | Layout 1 | `d9efb535ed77`  |
| 3356   | Layout 1 | `d9efb535ed77`  |
| 3349   | Layout 1 | `d9efb535ed77`  |
| 3342   | Layout 1 | `d9efb535ed77`  |
| 3335   | Layout 1 | `d9efb535ed77`  |
| 3326   | Layout 1 | `d9efb535ed77`  |
| 3321   | Layout 1 | `d9efb535ed77`  |
| 3314   | Layout 1 | `d9efb535ed77`  |
| 3303   | Layout 1 | `d9efb535ed77`  |
| 3302   | Layout 1 | `d9efb535ed77`  |
| 3293   | Layout 1 | `d9efb535ed77`  |
| 3283   | Layout 1 | `d9efb535ed77`  |
| 3275   | Layout 1 | `d9efb535ed77`  |
| 3267   | Layout 1 | `d9efb535ed77`  |
| 3258   | Layout 1 | `d9efb535ed77`  |
| 3251   | Layout 1 | `d9efb535ed77`  |
| 3242   | Layout 1 | `d9efb535ed77`  |
| 3235   | Layout 1 | `d9efb535ed77`  |
| 3229   | Layout 1 | `d9efb535ed77`  |
| 3212   | Layout 1 | `d9efb535ed77`  |
| 3203   | Layout 1 | `d9efb535ed77`  |
| 3193   | Layout 1 | `d9efb535ed77`  |
| 3186   | Layout 1 | `d9efb535ed77`  |
| 3177   | Layout 1 | `d9efb535ed77`  |
| 3169   | Layout 1 | `d9efb535ed77`  |
| 3158   | Layout 1 | `d9efb535ed77`  |
| 3151   | Layout 1 | `d9efb535ed77`  |
| 3144   | Layout 1 | `d9efb535ed77`  |
| 3133   | Layout 1 | `d9efb535ed77`  |
| 3125   | Layout 1 | `d9efb535ed77`  |
| 3118   | Layout 1 | `d9efb535ed77`  |
| 3111   | Layout 1 | `d9efb535ed77`  |
| 3103   | Layout 1 | `d9efb535ed77`  |
| 3095   | Layout 1 | `d9efb535ed77`  |
| 3086   | Layout 1 | `d9efb535ed77`  |
| 3072   | Layout 1 | `d9efb535ed77`  |
| 3062   | Layout 1 | `d9efb535ed77`  |
| 3052   | Layout 1 | `d9efb535ed77`  |
| 3045   | Layout 1 | `d9efb535ed77`  |
| 3037   | Layout 1 | `d9efb535ed77`  |
| 3030   | Layout 1 | `d9efb535ed77`  |
| 3021   | Layout 1 | `d9efb535ed77`  |
| 3012   | Layout 1 | `d9efb535ed77`  |
| 3002   | Layout 1 | `d9efb535ed77`  |
| 2995   | No file  | `d9efb535ed77`  |
| 2987   | No file  | `d9efb535ed77`  |
| 2978   | No file  | `d9efb535ed77`  |
| 2970   | No file  | `d9efb535ed77`  |
| 2959   | No file  | `d9efb535ed77`  |
| 2951   | No file  | `d9efb535ed77`  |
| 2942   | No file  | `d9efb535ed77`  |
| 2935   | No file  | `d9efb535ed77`  |
| 2932   | No file  | `d9efb535ed77`  |
| 2923   | No file  | `d9efb535ed77`  |
| 2919   | No file  | `d9efb535ed77`  |
| 2907   | No file  | `d9efb535ed77`  |
| 2900   | No file  | `d9efb535ed77`  |
| 2891   | No file  | `d9efb535ed77`  |
| 2882   | No file  | `d9efb535ed77`  |
| 2872   | No file  | `d9efb535ed77`  |
| 2863   | No file  | `d9efb535ed77`  |
| 2855   | No file  | `d9efb535ed77`  |
| 2849   | No file  | `d9efb535ed77`  |
| 2844   | No file  | `d9efb535ed77`  |
| 2834   | No file  | `d9efb535ed77`  |
| 2825   | No file  | `d9efb535ed77`  |
| 2819   | No file  | `d9efb535ed77`  |
| 2811   | No file  | `d9efb535ed77`  |
| 2803   | No file  | `d9efb535ed77`  |
| 2794   | No file  | `d9efb535ed77`  |
| 2783   | No file  | `d9efb535ed77`  |
| 2774   | No file  | `d9efb535ed77`  |
| 2765   | No file  | `d9efb535ed77`  |
| 2756   | No file  | `d9efb535ed77`  |
| 2750   | No file  | `d9efb535ed77`  |
| 2743   | No file  | `d9efb535ed77`  |
| 2736   | No file  | `d9efb535ed77`  |
| 2726   | No file  | `d9efb535ed77`  |
| 2717   | No file  | `d9efb535ed77`  |
| 2709   | No file  | `d9efb535ed77`  |
| 2703   | No file  | `d9efb535ed77`  |
| 2695   | No file  | `d9efb535ed77`  |
| 2684   | No file  | `d9efb535ed77`  |
| 2672   | No file  | `d9efb535ed77`  |
| 2665   | No file  | `d9efb535ed77`  |
| 2657   | No file  | `d9efb535ed77`  |
| 2649   | No file  | `d9efb535ed77`  |
| 2644   | No file  | `d9efb535ed77`  |
| 2637   | No file  | `d9efb535ed77`  |
| 2629   | No file  | `d9efb535ed77`  |
| 2619   | No file  | `d9efb535ed77`  |
| 2612   | No file  | `d9efb535ed77`  |
| 2606   | No file  | `d9efb535ed77`  |
| 2602   | No file  | `d9efb535ed77`  |
| 2601   | No file  | `d9efb535ed77`  |
| 2592   | No file  | `d9efb535ed77`  |
| 2583   | No file  | `d9efb535ed77`  |
| 2575   | No file  | `d9efb535ed77`  |
| 2567   | No file  | `d9efb535ed77`  |
| 2560   | No file  | `d9efb535ed77`  |
| 2553   | No file  | `d9efb535ed77`  |
| 2545   | No file  | `d9efb535ed77`  |
| 2538   | No file  | `d9efb535ed77`  |
| 2529   | No file  | `d9efb535ed77`  |
| 2519   | No file  | `d9efb535ed77`  |
| 2513   | No file  | `d9efb535ed77`  |
| 2510   | No file  | `d9efb535ed77`  |
| 2507   | No file  | `d9efb535ed77`  |
| 2503   | No file  | `d9efb535ed77`  |
| 2498   | No file  | `d9efb535ed77`  |
| 2492   | No file  | `d9efb535ed77`  |
| 2487   | No file  | `d9efb535ed77`  |
| 2480   | No file  | `d9efb535ed77`  |
| 2474   | No file  | `d9efb535ed77`  |
| 2468   | No file  | `d9efb535ed77`  |
| 2460   | No file  | `d9efb535ed77`  |
| 2453   | No file  | `d9efb535ed77`  |
| 2444   | No file  | `d9efb535ed77`  |
| 2438   | No file  | `d9efb535ed77`  |
| 2434   | No file  | `d9efb535ed77`  |
| 2429   | No file  | `d9efb535ed77`  |
| 2421   | No file  | `d9efb535ed77`  |
| 2414   | No file  | `d9efb535ed77`  |
| 2407   | No file  | `d9efb535ed77`  |
| 2401   | No file  | `d9efb535ed77`  |
| 2397   | No file  | `d9efb535ed77`  |
| 2393   | No file  | `d9efb535ed77`  |
| 2384   | No file  | `d9efb535ed77`  |
| 2378   | No file  | `d9efb535ed77`  |
| 2372   | No file  | `d9efb535ed77`  |
| 2358   | No file  | `d9efb535ed77`  |
| 2352   | No file  | `d9efb535ed77`  |
| 2347   | No file  | `d9efb535ed77`  |
| 2343   | No file  | `d9efb535ed77`  |
| 2335   | No file  | `d9efb535ed77`  |
| 2327   | No file  | `d9efb535ed77`  |
| 2324   | No file  | `d9efb535ed77`  |
| 2319   | No file  | `d9efb535ed77`  |
| 2313   | No file  | `d9efb535ed77`  |
| 2308   | No file  | `d9efb535ed77`  |
| 2302   | No file  | `d9efb535ed77`  |
| 2295   | No file  | `d9efb535ed77`  |
| 2290   | No file  | `d9efb535ed77`  |
| 2284   | No file  | `d9efb535ed77`  |
| 2276   | No file  | `d9efb535ed77`  |
| 2269   | No file  | `d9efb535ed77`  |
| 2259   | No file  | `d9efb535ed77`  |
| 2250   | No file  | `d9efb535ed77`  |
| 2243   | No file  | `d9efb535ed77`  |
| 2235   | No file  | `d9efb535ed77`  |
| 2229   | No file  | `d9efb535ed77`  |
| 2224   | No file  | `d9efb535ed77`  |
| 2218   | No file  | `d9efb535ed77`  |
| 2215   | No file  | `d9efb535ed77`  |
| 2207   | No file  | `d9efb535ed77`  |
| 2203   | No file  | `d9efb535ed77`  |
| 2196   | No file  | `d9efb535ed77`  |
| 2192   | No file  | `d9efb535ed77`  |
| 2189   | No file  | `d9efb535ed77`  |
| 2183   | No file  | `d9efb535ed77`  |
| 2179   | No file  | `d9efb535ed77`  |
| 2171   | No file  | `d9efb535ed77`  |
| 2163   | No file  | `d9efb535ed77`  |
| 2156   | No file  | `d9efb535ed77`  |
| 2151   | No file  | `d9efb535ed77`  |
| 2147   | No file  | `d9efb535ed77`  |
| 2142   | No file  | `d9efb535ed77`  |
| 2138   | No file  | `d9efb535ed77`  |
| 2134   | No file  | `d9efb535ed77`  |
| 2130   | No file  | `d9efb535ed77`  |
| 2122   | No file  | `d9efb535ed77`  |
| 2107   | No file  | `d9efb535ed77`  |
| 2098   | No file  | `d9efb535ed77`  |
| 2089   | No file  | `d9efb535ed77`  |
| 2081   | No file  | `d9efb535ed77`  |
| 2073   | No file  | `d9efb535ed77`  |
| 2067   | No file  | `d9efb535ed77`  |
| 2063   | No file  | `d9efb535ed77`  |
| 2059   | No file  | `d9efb535ed77`  |
| 2052   | No file  | `d9efb535ed77`  |
| 2044   | No file  | `d9efb535ed77`  |
| 2039   | No file  | `d9efb535ed77`  |
| 2032   | No file  | `d9efb535ed77`  |
| 2025   | No file  | `d9efb535ed77`  |
| 2011   | No file  | `d9efb535ed77`  |
| 2005   | No file  | `d9efb535ed77`  |
| 2000   | No file  | `d9efb535ed77`  |
| 1996   | No file  | `d9efb535ed77`  |
| 1991   | No file  | `d9efb535ed77`  |
| 1985   | No file  | `d9efb535ed77`  |
| 1980   | No file  | `d9efb535ed77`  |
| 1969   | No file  | `d9efb535ed77`  |
| 1964   | No file  | `d9efb535ed77`  |
| 1958   | No file  | `d9efb535ed77`  |
| 1950   | No file  | `d9efb535ed77`  |
| 1945   | No file  | `d9efb535ed77`  |
| 1937   | No file  | `d9efb535ed77`  |
| 1933   | No file  | `d9efb535ed77`  |
| 1927   | No file  | `d9efb535ed77`  |
| 1921   | No file  | `d9efb535ed77`  |
| 1914   | No file  | `d9efb535ed77`  |
| 1908   | No file  | `d9efb535ed77`  |
| 1897   | No file  | `d9efb535ed77`  |
| 1892   | No file  | `d9efb535ed77`  |
| 1886   | No file  | `d9efb535ed77`  |
| 1881   | No file  | `d9efb535ed77`  |
| 1871   | No file  | `d9efb535ed77`  |
| 1866   | No file  | `d9efb535ed77`  |
| 1862   | No file  | `d9efb535ed77`  |
| 1854   | No file  | `d9efb535ed77`  |
| 1846   | No file  | `d9efb535ed77`  |
| 1838   | No file  | `d9efb535ed77`  |
| 1832   | No file  | `d9efb535ed77`  |
| 1826   | No file  | `d9efb535ed77`  |
| 1822   | No file  | `d9efb535ed77`  |
| 1818   | No file  | `d9efb535ed77`  |
| 1804   | No file  | `d9efb535ed77`  |
| 1794   | No file  | `d9efb535ed77`  |
| 1790   | No file  | `d9efb535ed77`  |
| 1784   | No file  | `d9efb535ed77`  |
| 1774   | No file  | `d9efb535ed77`  |
| 1771   | No file  | `d9efb535ed77`  |
| 1762   | No file  | `d9efb535ed77`  |
| 1759   | No file  | `d9efb535ed77`  |
| 1754   | No file  | `d9efb535ed77`  |
| 1749   | No file  | `d9efb535ed77`  |
| 1743   | No file  | `d9efb535ed77`  |
| 1737   | No file  | `d9efb535ed77`  |
| 1731   | No file  | `d9efb535ed77`  |
| 1725   | No file  | `d9efb535ed77`  |
| 1717   | No file  | `d9efb535ed77`  |
| 1710   | No file  | `d9efb535ed77`  |
| 1704   | No file  | `d9efb535ed77`  |
| 1698   | No file  | `d9efb535ed77`  |
| 1690   | No file  | `d9efb535ed77`  |
| 1685   | No file  | `d9efb535ed77`  |
| 1680   | No file  | `d9efb535ed77`  |
| 1674   | No file  | `d9efb535ed77`  |
| 1668   | No file  | `d9efb535ed77`  |
| 1659   | No file  | `d9efb535ed77`  |
| 1649   | No file  | `d9efb535ed77`  |
| 1642   | No file  | `d9efb535ed77`  |
| 1636   | No file  | `d9efb535ed77`  |
| 1628   | No file  | `d9efb535ed77`  |
| 1622   | No file  | `d9efb535ed77`  |
| 1614   | No file  | `d9efb535ed77`  |
| 1608   | No file  | `d9efb535ed77`  |
| 1602   | No file  | `d9efb535ed77`  |
| 1598   | No file  | `d9efb535ed77`  |
| 1594   | No file  | `d9efb535ed77`  |
| 1590   | No file  | `d9efb535ed77`  |
| 1587   | No file  | `d9efb535ed77`  |
| 1584   | No file  | `d9efb535ed77`  |
| 1579   | No file  | `d9efb535ed77`  |
| 1572   | No file  | `d9efb535ed77`  |
| 1565   | No file  | `d9efb535ed77`  |
| 1559   | No file  | `d9efb535ed77`  |
| 1554   | No file  | `d9efb535ed77`  |
| 1547   | No file  | `d9efb535ed77`  |
| 1537   | No file  | `d9efb535ed77`  |
| 1529   | No file  | `d9efb535ed77`  |
| 1524   | No file  | `d9efb535ed77`  |
| 1519   | No file  | `d9efb535ed77`  |
| 1509   | No file  | `d9efb535ed77`  |
| 1506   | No file  | `d9efb535ed77`  |
| 1504   | No file  | `d9efb535ed77`  |
| 1500   | No file  | `d9efb535ed77`  |
| 1493   | No file  | `d9efb535ed77`  |
| 1489   | No file  | `d9efb535ed77`  |
| 1485   | No file  | `d9efb535ed77`  |
| 1481   | No file  | `d9efb535ed77`  |
| 1474   | No file  | `d9efb535ed77`  |
| 1466   | No file  | `d9efb535ed77`  |
| 1462   | No file  | `d9efb535ed77`  |
| 1459   | No file  | `d9efb535ed77`  |
| 1453   | No file  | `d9efb535ed77`  |
| 1450   | No file  | `d9efb535ed77`  |
| 1445   | No file  | `d9efb535ed77`  |
| 1439   | No file  | `d9efb535ed77`  |
| 1433   | No file  | `d9efb535ed77`  |
| 1430   | No file  | `d9efb535ed77`  |
| 1426   | No file  | `d9efb535ed77`  |
| 1421   | No file  | `d9efb535ed77`  |
| 1417   | No file  | `d9efb535ed77`  |
| 1416   | No file  | `d9efb535ed77`  |
| 1409   | No file  | `d9efb535ed77`  |
| 1405   | No file  | `d9efb535ed77`  |
| 1401   | No file  | `d9efb535ed77`  |
| 1396   | No file  | `d9efb535ed77`  |
| 1391   | No file  | `d9efb535ed77`  |
| 1390   | No file  | `d9efb535ed77`  |
| 1386   | No file  | `d9efb535ed77`  |
| 1381   | No file  | `d9efb535ed77`  |
| 1379   | No file  | `d9efb535ed77`  |
| 1372   | No file  | `d9efb535ed77`  |
| 1366   | No file  | `d9efb535ed77`  |
| 1364   | No file  | `d9efb535ed77`  |
| 1363   | No file  | `d9efb535ed77`  |
| 1360   | No file  | `d9efb535ed77`  |
| 1358   | No file  | `d9efb535ed77`  |
| 1355   | No file  | `d9efb535ed77`  |
| 1351   | No file  | `d9efb535ed77`  |
| 1348   | No file  | `d9efb535ed77`  |
| 1346   | No file  | `d9efb535ed77`  |
| 1341   | No file  | `d9efb535ed77`  |
| 1340   | No file  | `d9efb535ed77`  |
| 1338   | No file  | `d9efb535ed77`  |
| 1335   | No file  | `d9efb535ed77`  |
| 1333   | No file  | `d9efb535ed77`  |
| 1329   | No file  | `d9efb535ed77`  |
| 1327   | No file  | `d9efb535ed77`  |
| 1324   | No file  | `d9efb535ed77`  |
| 1321   | No file  | `d9efb535ed77`  |
| 1319   | No file  | `d9efb535ed77`  |
| 1318   | No file  | `d9efb535ed77`  |
| 1316   | No file  | `d9efb535ed77`  |
| 1313   | No file  | `d9efb535ed77`  |
| 1311   | No file  | `d9efb535ed77`  |
| 1309   | No file  | `d9efb535ed77`  |
| 1304   | No file  | `d9efb535ed77`  |
| 1292   | No file  | `d9efb535ed77`  |
| 1286   | No file  | `d9efb535ed77`  |
| 1280   | No file  | `d9efb535ed77`  |
| 1276   | No file  | `d9efb535ed77`  |
| 1267   | No file  | `d9efb535ed77`  |
| 1261   | No file  | `d9efb535ed77`  |
| 1256   | No file  | `d9efb535ed77`  |
| 1250   | No file  | `d9efb535ed77`  |
| 1246   | No file  | `d9efb535ed77`  |
| 1239   | No file  | `d9efb535ed77`  |
| 1230   | No file  | `d9efb535ed77`  |
| 1226   | No file  | `d9efb535ed77`  |
| 1220   | No file  | `d9efb535ed77`  |
| 1217   | No file  | `d9efb535ed77`  |
| 1211   | No file  | `d9efb535ed77`  |
| 1210   | No file  | `d9efb535ed77`  |
| 1208   | No file  | `d9efb535ed77`  |
| 1203   | No file  | `d9efb535ed77`  |
| 1197   | No file  | `d9efb535ed77`  |
| 1194   | No file  | `d9efb535ed77`  |
| 1192   | No file  | `d9efb535ed77`  |
| 1187   | No file  | `d9efb535ed77`  |
| 1183   | No file  | `d9efb535ed77`  |
| 1177   | No file  | `d9efb535ed77`  |
| 1173   | No file  | `d9efb535ed77`  |
| 1167   | No file  | `d9efb535ed77`  |
| 1164   | No file  | `d9efb535ed77`  |
| 1156   | No file  | `d9efb535ed77`  |
| 1149   | No file  | `d9efb535ed77`  |
| 1144   | No file  | `d9efb535ed77`  |
| 1137   | No file  | `d9efb535ed77`  |
| 1132   | No file  | `d9efb535ed77`  |
| 1127   | No file  | `d9efb535ed77`  |
| 1122   | No file  | `d9efb535ed77`  |
| 1118   | No file  | `d9efb535ed77`  |
| 1114   | No file  | `d9efb535ed77`  |
| 1109   | No file  | `d9efb535ed77`  |
| 1102   | No file  | `d9efb535ed77`  |
| 1096   | No file  | `d9efb535ed77`  |
| 1088   | No file  | `d9efb535ed77`  |
| 1081   | No file  | `d9efb535ed77`  |
| 1076   | No file  | `d9efb535ed77`  |
| 1069   | No file  | `d9efb535ed77`  |
| 1064   | No file  | `d9efb535ed77`  |
| 1058   | No file  | `d9efb535ed77`  |
| 1051   | No file  | `d9efb535ed77`  |
| 1044   | No file  | `d9efb535ed77`  |
| 1036   | No file  | `d9efb535ed77`  |
| 1026   | No file  | `d9efb535ed77`  |
| 1016   | No file  | `d9efb535ed77`  |
| 1009   | No file  | `d9efb535ed77`  |
| 1005   | No file  | `d9efb535ed77`  |
| 1000   | No file  | `d9efb535ed77`  |
| 998    | No file  | `d9efb535ed77`  |
| 990    | No file  | `d9efb535ed77`  |
| 979    | No file  | `d9efb535ed77`  |
| 972    | No file  | `d9efb535ed77`  |
| 963    | No file  | `d9efb535ed77`  |
| 955    | No file  | `d9efb535ed77`  |
| 946    | No file  | `d9efb535ed77`  |
| 938    | No file  | `d9efb535ed77`  |
| 927    | No file  | `d9efb535ed77`  |
| 911    | No file  | `d9efb535ed77`  |
| 904    | No file  | `d9efb535ed77`  |
| 899    | No file  | `d9efb535ed77`  |
| 894    | No file  | `d9efb535ed77`  |
| 885    | No file  | `d9efb535ed77`  |
| 879    | No file  | `d9efb535ed77`  |
| 872    | No file  | `d9efb535ed77`  |
| 864    | No file  | `d9efb535ed77`  |
| 855    | No file  | `d9efb535ed77`  |
| 853    | No file  | `d9efb535ed77`  |
| 845    | No file  | `d9efb535ed77`  |
| 837    | No file  | `d9efb535ed77`  |
| 829    | No file  | `d9efb535ed77`  |
| 822    | No file  | `d9efb535ed77`  |
| 814    | No file  | `d9efb535ed77`  |
| 805    | No file  | `d9efb535ed77`  |
| 794    | No file  | `d9efb535ed77`  |
| 787    | No file  | `d9efb535ed77`  |
| 780    | No file  | `d9efb535ed77`  |
| 771    | No file  | `d9efb535ed77`  |
| 760    | No file  | `d9efb535ed77`  |
| 748    | No file  | `d9efb535ed77`  |
| 741    | No file  | `d9efb535ed77`  |
| 736    | No file  | `d9efb535ed77`  |
| 731    | No file  | `d9efb535ed77`  |
| 723    | No file  | `d9efb535ed77`  |
| 711    | No file  | `d9efb535ed77`  |
| 707    | No file  | `d9efb535ed77`  |
| 697    | No file  | `d9efb535ed77`  |
| 689    | No file  | `d9efb535ed77`  |
| 683    | No file  | `d9efb535ed77`  |
| 678    | No file  | `d9efb535ed77`  |
| 670    | No file  | `d9efb535ed77`  |
| 661    | No file  | `d9efb535ed77`  |
| 656    | No file  | `d9efb535ed77`  |
| 652    | No file  | `d9efb535ed77`  |
| 643    | No file  | `d9efb535ed77`  |
| 637    | No file  | `d9efb535ed77`  |
| 630    | No file  | `d9efb535ed77`  |
| 627    | No file  | `d9efb535ed77`  |
| 621    | No file  | `d9efb535ed77`  |
| 617    | No file  | `d9efb535ed77`  |
| 615    | No file  | `d9efb535ed77`  |
| 606    | No file  | `d9efb535ed77`  |
| 599    | No file  | `d9efb535ed77`  |
| 592    | No file  | `d9efb535ed77`  |
| 586    | No file  | `d9efb535ed77`  |
| 577    | No file  | `d9efb535ed77`  |
| 569    | No file  | `d9efb535ed77`  |
| 561    | No file  | `d9efb535ed77`  |
| 554    | No file  | `d9efb535ed77`  |
| 542    | No file  | `d9efb535ed77`  |
| 532    | No file  | `d9efb535ed77`  |
| 531    | No file  | `d9efb535ed77`  |
| 526    | No file  | `d9efb535ed77`  |
| 521    | No file  | `d9efb535ed77`  |
| 517    | No file  | `d9efb535ed77`  |
| 510    | No file  | `d9efb535ed77`  |
| 508    | No file  | `d9efb535ed77`  |
| 504    | No file  | `d9efb535ed77`  |
| 497    | No file  | `d9efb535ed77`  |
| 491    | No file  | `d9efb535ed77`  |
| 485    | No file  | `d9efb535ed77`  |
| 478    | No file  | `d9efb535ed77`  |
| 472    | No file  | `d9efb535ed77`  |
| 466    | No file  | `d9efb535ed77`  |
| 457    | No file  | `d9efb535ed77`  |
| 452    | No file  | `d9efb535ed77`  |
| 449    | No file  | `d9efb535ed77`  |
| 435    | No file  | `d9efb535ed77`  |

<!-- versions:end -->

## Companion Files

None. The handler names the building through the character name lookup
(LOC type 6, then the Korean name).

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key` and its copy to u32.

### File Layout

No `PABR` magic and no string table: a row count, then the rows back to
back to the end of the file.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 20 bytes + model name)

| Offset                        | Type | Field                 | Notes                                                                            |
| ----------------------------- | ---- | --------------------- | -------------------------------------------------------------------------------- |
| `+0x00`                       | u32  | character_key         | Building character (`2008` 지휘소, the command post); each key once               |
| `+0x04`                       | u32  | character_key_dup     | Equals `character_key` on every row                                              |
| `+0x08`                       | str8 | world_map_object_file | World map model name without extension (`Worldmap_Guild_Citadel_C`)             |
| `world_map_object_file+0x00`  | u32  | object_change_level   | `1` on every row                                                                 |

On client 3482 the five rows are in sheet order: `2008`, `2010`, `2011`,
`2012`, `2009`. Characters `2010` to `2012` share the model
`Worldmap_Guild_Citadel_C`.

## Layout 1

`character_key` and `character_key_dup` are u16.

### Row (variable: 16 bytes + model name)

| Offset                        | Type | Field                 | Notes                                                                            |
| ----------------------------- | ---- | --------------------- | -------------------------------------------------------------------------------- |
| `+0x00`                       | u16  | character_key | |
| `+0x02`                       | u16  | character_key_dup | |
| `+0x04`                       | str8 | world_map_object_file | |
| `world_map_object_file+0x00`  | u32  | object_change_level | |

## Field Names

The `WorlmapHouse_Table` sheet (sic) of the version 1784 server datasheets
and the table of the same name of the version 519 server emulator have the
columns `CharacterKey`, `ObjectChangeLevel` and `WorldMapObjectFile`, in
that order. All three match on 5 of 5 keys (client 3482), and both `character_key` and
`character_key_dup` equal `CharacterKey`.

## Notes

- Client 3002 is the first test client with the file. Clients 1256 to 2995
  ship the table as
  [`worldmaphousedeco.dbss`](../dbss/worldmaphousedeco_dbss.md) with an index
  file.
