# `crewmatchoption.bss` Format

## Purpose

The rules of the crew battlefield: the points to win, the points per kill,
the match, revival and join limit times, the actions of both sides at the
end and their rewards. One record. The file is gone from client 2919, and
its 116 bytes are the same on every client that has it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records  | Row bytes |
| ------ | -------------- | --------------------- | ----- | -------- | --------- |
| 1      | 1493 and later | `crewmatchoption.bss` | 116   | 4 Reward | 12        |

| Layout | File                  | Known          | Unknown    |
| ------ | --------------------- | -------------- | ---------- |
| 1      | `crewmatchoption.bss` | 116 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `76875cd8d8df`  |
| 3561   | No file  | `76875cd8d8df`  |
| 3537   | No file  | `76875cd8d8df`  |
| 3483   | No file  | `76875cd8d8df`  |
| 3482   | No file  | `76875cd8d8df`  |
| 3474   | No file  | `76875cd8d8df`  |
| 3473   | No file  | `76875cd8d8df`  |
| 3464   | No file  | `76875cd8d8df`  |
| 3458   | No file  | `76875cd8d8df`  |
| 3454   | No file  | `76875cd8d8df`  |
| 3444   | No file  | `76875cd8d8df`  |
| 3435   | No file  | `76875cd8d8df`  |
| 3426   | No file  | `76875cd8d8df`  |
| 3418   | No file  | `76875cd8d8df`  |
| 3412   | No file  | `76875cd8d8df`  |
| 3402   | No file  | `76875cd8d8df`  |
| 3396   | No file  | `76875cd8d8df`  |
| 3387   | No file  | `76875cd8d8df`  |
| 3381   | No file  | `76875cd8d8df`  |
| 3373   | No file  | `76875cd8d8df`  |
| 3364   | No file  | `76875cd8d8df`  |
| 3356   | No file  | `76875cd8d8df`  |
| 3349   | No file  | `76875cd8d8df`  |
| 3342   | No file  | `76875cd8d8df`  |
| 3335   | No file  | `76875cd8d8df`  |
| 3326   | No file  | `76875cd8d8df`  |
| 3321   | No file  | `76875cd8d8df`  |
| 3314   | No file  | `76875cd8d8df`  |
| 3303   | No file  | `76875cd8d8df`  |
| 3302   | No file  | `76875cd8d8df`  |
| 3293   | No file  | `76875cd8d8df`  |
| 3283   | No file  | `76875cd8d8df`  |
| 3275   | No file  | `76875cd8d8df`  |
| 3267   | No file  | `76875cd8d8df`  |
| 3258   | No file  | `76875cd8d8df`  |
| 3251   | No file  | `76875cd8d8df`  |
| 3242   | No file  | `76875cd8d8df`  |
| 3235   | No file  | `76875cd8d8df`  |
| 3229   | No file  | `76875cd8d8df`  |
| 3212   | No file  | `76875cd8d8df`  |
| 3203   | No file  | `76875cd8d8df`  |
| 3193   | No file  | `76875cd8d8df`  |
| 3186   | No file  | `76875cd8d8df`  |
| 3177   | No file  | `76875cd8d8df`  |
| 3169   | No file  | `76875cd8d8df`  |
| 3158   | No file  | `76875cd8d8df`  |
| 3151   | No file  | `76875cd8d8df`  |
| 3144   | No file  | `76875cd8d8df`  |
| 3133   | No file  | `76875cd8d8df`  |
| 3125   | No file  | `76875cd8d8df`  |
| 3118   | No file  | `76875cd8d8df`  |
| 3111   | No file  | `76875cd8d8df`  |
| 3103   | No file  | `76875cd8d8df`  |
| 3095   | No file  | `76875cd8d8df`  |
| 3086   | No file  | `76875cd8d8df`  |
| 3072   | No file  | `76875cd8d8df`  |
| 3062   | No file  | `76875cd8d8df`  |
| 3052   | No file  | `76875cd8d8df`  |
| 3045   | No file  | `76875cd8d8df`  |
| 3037   | No file  | `76875cd8d8df`  |
| 3030   | No file  | `76875cd8d8df`  |
| 3021   | No file  | `76875cd8d8df`  |
| 3012   | No file  | `76875cd8d8df`  |
| 3002   | No file  | `76875cd8d8df`  |
| 2995   | No file  | `76875cd8d8df`  |
| 2987   | No file  | `76875cd8d8df`  |
| 2978   | No file  | `76875cd8d8df`  |
| 2970   | No file  | `76875cd8d8df`  |
| 2959   | No file  | `76875cd8d8df`  |
| 2951   | No file  | `76875cd8d8df`  |
| 2942   | No file  | `76875cd8d8df`  |
| 2935   | No file  | `76875cd8d8df`  |
| 2932   | No file  | `76875cd8d8df`  |
| 2923   | No file  | `76875cd8d8df`  |
| 2919   | No file  | `76875cd8d8df`  |
| 2907   | Layout 1 | `76875cd8d8df`  |
| 2900   | Layout 1 | `76875cd8d8df`  |
| 2891   | Layout 1 | `76875cd8d8df`  |
| 2882   | Layout 1 | `76875cd8d8df`  |
| 2872   | Layout 1 | `76875cd8d8df`  |
| 2863   | Layout 1 | `76875cd8d8df`  |
| 2855   | Layout 1 | `76875cd8d8df`  |
| 2849   | Layout 1 | `76875cd8d8df`  |
| 2844   | Layout 1 | `76875cd8d8df`  |
| 2834   | Layout 1 | `76875cd8d8df`  |
| 2825   | Layout 1 | `76875cd8d8df`  |
| 2819   | Layout 1 | `76875cd8d8df`  |
| 2811   | Layout 1 | `76875cd8d8df`  |
| 2803   | Layout 1 | `76875cd8d8df`  |
| 2794   | Layout 1 | `76875cd8d8df`  |
| 2783   | Layout 1 | `76875cd8d8df`  |
| 2774   | Layout 1 | `76875cd8d8df`  |
| 2765   | Layout 1 | `76875cd8d8df`  |
| 2756   | Layout 1 | `76875cd8d8df`  |
| 2750   | Layout 1 | `76875cd8d8df`  |
| 2743   | Layout 1 | `76875cd8d8df`  |
| 2736   | Layout 1 | `76875cd8d8df`  |
| 2726   | Layout 1 | `76875cd8d8df`  |
| 2717   | Layout 1 | `76875cd8d8df`  |
| 2709   | Layout 1 | `76875cd8d8df`  |
| 2703   | Layout 1 | `76875cd8d8df`  |
| 2695   | Layout 1 | `76875cd8d8df`  |
| 2684   | Layout 1 | `76875cd8d8df`  |
| 2672   | Layout 1 | `76875cd8d8df`  |
| 2665   | Layout 1 | `76875cd8d8df`  |
| 2657   | Layout 1 | `76875cd8d8df`  |
| 2649   | Layout 1 | `76875cd8d8df`  |
| 2644   | Layout 1 | `76875cd8d8df`  |
| 2637   | Layout 1 | `76875cd8d8df`  |
| 2629   | Layout 1 | `76875cd8d8df`  |
| 2619   | Layout 1 | `76875cd8d8df`  |
| 2612   | Layout 1 | `76875cd8d8df`  |
| 2606   | Layout 1 | `76875cd8d8df`  |
| 2602   | Layout 1 | `76875cd8d8df`  |
| 2601   | Layout 1 | `76875cd8d8df`  |
| 2592   | Layout 1 | `76875cd8d8df`  |
| 2583   | Layout 1 | `76875cd8d8df`  |
| 2575   | Layout 1 | `76875cd8d8df`  |
| 2567   | Layout 1 | `76875cd8d8df`  |
| 2560   | Layout 1 | `76875cd8d8df`  |
| 2553   | Layout 1 | `76875cd8d8df`  |
| 2545   | Layout 1 | `76875cd8d8df`  |
| 2538   | Layout 1 | `76875cd8d8df`  |
| 2529   | Layout 1 | `76875cd8d8df`  |
| 2519   | Layout 1 | `76875cd8d8df`  |
| 2513   | Layout 1 | `76875cd8d8df`  |
| 2510   | Layout 1 | `76875cd8d8df`  |
| 2507   | Layout 1 | `76875cd8d8df`  |
| 2503   | Layout 1 | `76875cd8d8df`  |
| 2498   | Layout 1 | `76875cd8d8df`  |
| 2492   | Layout 1 | `76875cd8d8df`  |
| 2487   | Layout 1 | `76875cd8d8df`  |
| 2480   | Layout 1 | `76875cd8d8df`  |
| 2474   | Layout 1 | `76875cd8d8df`  |
| 2468   | Layout 1 | `76875cd8d8df`  |
| 2460   | Layout 1 | `76875cd8d8df`  |
| 2453   | Layout 1 | `76875cd8d8df`  |
| 2444   | Layout 1 | `76875cd8d8df`  |
| 2438   | Layout 1 | `76875cd8d8df`  |
| 2434   | Layout 1 | `76875cd8d8df`  |
| 2429   | Layout 1 | `76875cd8d8df`  |
| 2421   | Layout 1 | `76875cd8d8df`  |
| 2414   | Layout 1 | `76875cd8d8df`  |
| 2407   | Layout 1 | `76875cd8d8df`  |
| 2401   | Layout 1 | `76875cd8d8df`  |
| 2397   | Layout 1 | `76875cd8d8df`  |
| 2393   | Layout 1 | `76875cd8d8df`  |
| 2384   | Layout 1 | `76875cd8d8df`  |
| 2378   | Layout 1 | `76875cd8d8df`  |
| 2372   | Layout 1 | `76875cd8d8df`  |
| 2358   | Layout 1 | `76875cd8d8df`  |
| 2352   | Layout 1 | `76875cd8d8df`  |
| 2347   | Layout 1 | `76875cd8d8df`  |
| 2343   | Layout 1 | `76875cd8d8df`  |
| 2335   | Layout 1 | `76875cd8d8df`  |
| 2327   | Layout 1 | `76875cd8d8df`  |
| 2324   | Layout 1 | `76875cd8d8df`  |
| 2319   | Layout 1 | `76875cd8d8df`  |
| 2313   | Layout 1 | `76875cd8d8df`  |
| 2308   | Layout 1 | `76875cd8d8df`  |
| 2302   | Layout 1 | `76875cd8d8df`  |
| 2295   | Layout 1 | `76875cd8d8df`  |
| 2290   | Layout 1 | `76875cd8d8df`  |
| 2284   | Layout 1 | `76875cd8d8df`  |
| 2276   | Layout 1 | `76875cd8d8df`  |
| 2269   | Layout 1 | `76875cd8d8df`  |
| 2259   | Layout 1 | `76875cd8d8df`  |
| 2250   | Layout 1 | `76875cd8d8df`  |
| 2243   | Layout 1 | `76875cd8d8df`  |
| 2235   | Layout 1 | `76875cd8d8df`  |
| 2229   | Layout 1 | `76875cd8d8df`  |
| 2224   | Layout 1 | `76875cd8d8df`  |
| 2218   | Layout 1 | `76875cd8d8df`  |
| 2215   | Layout 1 | `76875cd8d8df`  |
| 2207   | Layout 1 | `76875cd8d8df`  |
| 2203   | Layout 1 | `76875cd8d8df`  |
| 2196   | Layout 1 | `76875cd8d8df`  |
| 2192   | Layout 1 | `76875cd8d8df`  |
| 2189   | Layout 1 | `76875cd8d8df`  |
| 2183   | Layout 1 | `76875cd8d8df`  |
| 2179   | Layout 1 | `76875cd8d8df`  |
| 2171   | Layout 1 | `76875cd8d8df`  |
| 2163   | Layout 1 | `76875cd8d8df`  |
| 2156   | Layout 1 | `76875cd8d8df`  |
| 2151   | Layout 1 | `76875cd8d8df`  |
| 2147   | Layout 1 | `76875cd8d8df`  |
| 2142   | Layout 1 | `76875cd8d8df`  |
| 2138   | Layout 1 | `76875cd8d8df`  |
| 2134   | Layout 1 | `76875cd8d8df`  |
| 2130   | Layout 1 | `76875cd8d8df`  |
| 2122   | Layout 1 | `76875cd8d8df`  |
| 2107   | Layout 1 | `76875cd8d8df`  |
| 2098   | Layout 1 | `76875cd8d8df`  |
| 2089   | Layout 1 | `76875cd8d8df`  |
| 2081   | Layout 1 | `76875cd8d8df`  |
| 2073   | Layout 1 | `76875cd8d8df`  |
| 2067   | Layout 1 | `76875cd8d8df`  |
| 2063   | Layout 1 | `76875cd8d8df`  |
| 2059   | Layout 1 | `76875cd8d8df`  |
| 2052   | Layout 1 | `76875cd8d8df`  |
| 2044   | Layout 1 | `76875cd8d8df`  |
| 2039   | Layout 1 | `76875cd8d8df`  |
| 2032   | Layout 1 | `76875cd8d8df`  |
| 2025   | Layout 1 | `76875cd8d8df`  |
| 2011   | Layout 1 | `76875cd8d8df`  |
| 2005   | Layout 1 | `76875cd8d8df`  |
| 2000   | Layout 1 | `76875cd8d8df`  |
| 1996   | Layout 1 | `76875cd8d8df`  |
| 1991   | Layout 1 | `76875cd8d8df`  |
| 1985   | Layout 1 | `76875cd8d8df`  |
| 1980   | Layout 1 | `76875cd8d8df`  |
| 1969   | Layout 1 | `76875cd8d8df`  |
| 1964   | Layout 1 | `76875cd8d8df`  |
| 1958   | Layout 1 | `76875cd8d8df`  |
| 1950   | Layout 1 | `76875cd8d8df`  |
| 1945   | Layout 1 | `76875cd8d8df`  |
| 1937   | Layout 1 | `76875cd8d8df`  |
| 1933   | Layout 1 | `76875cd8d8df`  |
| 1927   | Layout 1 | `76875cd8d8df`  |
| 1921   | Layout 1 | `76875cd8d8df`  |
| 1914   | Layout 1 | `76875cd8d8df`  |
| 1908   | Layout 1 | `76875cd8d8df`  |
| 1897   | Layout 1 | `76875cd8d8df`  |
| 1892   | Layout 1 | `76875cd8d8df`  |
| 1886   | Layout 1 | `76875cd8d8df`  |
| 1881   | Layout 1 | `76875cd8d8df`  |
| 1871   | Layout 1 | `76875cd8d8df`  |
| 1866   | Layout 1 | `76875cd8d8df`  |
| 1862   | Layout 1 | `76875cd8d8df`  |
| 1854   | Layout 1 | `76875cd8d8df`  |
| 1846   | Layout 1 | `76875cd8d8df`  |
| 1838   | Layout 1 | `76875cd8d8df`  |
| 1832   | Layout 1 | `76875cd8d8df`  |
| 1826   | Layout 1 | `76875cd8d8df`  |
| 1822   | Layout 1 | `76875cd8d8df`  |
| 1818   | Layout 1 | `76875cd8d8df`  |
| 1804   | Layout 1 | `76875cd8d8df`  |
| 1794   | Layout 1 | `76875cd8d8df`  |
| 1790   | Layout 1 | `76875cd8d8df`  |
| 1784   | Layout 1 | `76875cd8d8df`  |
| 1774   | Layout 1 | `76875cd8d8df`  |
| 1771   | Layout 1 | `76875cd8d8df`  |
| 1762   | Layout 1 | `76875cd8d8df`  |
| 1759   | Layout 1 | `76875cd8d8df`  |
| 1754   | Layout 1 | `76875cd8d8df`  |
| 1749   | Layout 1 | `76875cd8d8df`  |
| 1743   | Layout 1 | `76875cd8d8df`  |
| 1737   | Layout 1 | `76875cd8d8df`  |
| 1731   | Layout 1 | `76875cd8d8df`  |
| 1725   | Layout 1 | `76875cd8d8df`  |
| 1717   | Layout 1 | `76875cd8d8df`  |
| 1710   | Layout 1 | `76875cd8d8df`  |
| 1704   | Layout 1 | `76875cd8d8df`  |
| 1698   | Layout 1 | `76875cd8d8df`  |
| 1690   | Layout 1 | `76875cd8d8df`  |
| 1685   | Layout 1 | `76875cd8d8df`  |
| 1680   | Layout 1 | `76875cd8d8df`  |
| 1674   | Layout 1 | `76875cd8d8df`  |
| 1668   | Layout 1 | `76875cd8d8df`  |
| 1659   | Layout 1 | `76875cd8d8df`  |
| 1649   | Layout 1 | `76875cd8d8df`  |
| 1642   | Layout 1 | `76875cd8d8df`  |
| 1636   | Layout 1 | `76875cd8d8df`  |
| 1628   | Layout 1 | `76875cd8d8df`  |
| 1622   | Layout 1 | `76875cd8d8df`  |
| 1614   | Layout 1 | `76875cd8d8df`  |
| 1608   | Layout 1 | `76875cd8d8df`  |
| 1602   | Layout 1 | `76875cd8d8df`  |
| 1598   | Layout 1 | `76875cd8d8df`  |
| 1594   | Layout 1 | `76875cd8d8df`  |
| 1590   | Layout 1 | `76875cd8d8df`  |
| 1587   | Layout 1 | `76875cd8d8df`  |
| 1584   | Layout 1 | `76875cd8d8df`  |
| 1579   | Layout 1 | `76875cd8d8df`  |
| 1572   | Layout 1 | `76875cd8d8df`  |
| 1565   | Layout 1 | `76875cd8d8df`  |
| 1559   | Layout 1 | `76875cd8d8df`  |
| 1554   | Layout 1 | `76875cd8d8df`  |
| 1547   | Layout 1 | `76875cd8d8df`  |
| 1537   | Layout 1 | `76875cd8d8df`  |
| 1529   | Layout 1 | `76875cd8d8df`  |
| 1524   | Layout 1 | `76875cd8d8df`  |
| 1519   | Layout 1 | `76875cd8d8df`  |
| 1509   | Layout 1 | `76875cd8d8df`  |
| 1506   | Layout 1 | `76875cd8d8df`  |
| 1504   | Layout 1 | `76875cd8d8df`  |
| 1500   | Layout 1 | `76875cd8d8df`  |
| 1493   | Layout 1 | `76875cd8d8df`  |
| 1489   | No file  | `76875cd8d8df`  |
| 1485   | No file  | `76875cd8d8df`  |
| 1481   | No file  | `76875cd8d8df`  |
| 1474   | No file  | `76875cd8d8df`  |
| 1466   | No file  | `76875cd8d8df`  |
| 1462   | No file  | `76875cd8d8df`  |
| 1459   | No file  | `76875cd8d8df`  |
| 1453   | No file  | `76875cd8d8df`  |
| 1450   | No file  | `76875cd8d8df`  |
| 1445   | No file  | `76875cd8d8df`  |
| 1439   | No file  | `76875cd8d8df`  |
| 1433   | No file  | `76875cd8d8df`  |
| 1430   | No file  | `76875cd8d8df`  |
| 1426   | No file  | `76875cd8d8df`  |
| 1421   | No file  | `76875cd8d8df`  |
| 1417   | No file  | `76875cd8d8df`  |
| 1416   | No file  | `76875cd8d8df`  |
| 1409   | No file  | `76875cd8d8df`  |
| 1405   | No file  | `76875cd8d8df`  |
| 1401   | No file  | `76875cd8d8df`  |
| 1396   | No file  | `76875cd8d8df`  |
| 1391   | No file  | `76875cd8d8df`  |
| 1390   | No file  | `76875cd8d8df`  |
| 1386   | No file  | `76875cd8d8df`  |
| 1381   | No file  | `76875cd8d8df`  |
| 1379   | No file  | `76875cd8d8df`  |
| 1372   | No file  | `76875cd8d8df`  |
| 1366   | No file  | `76875cd8d8df`  |
| 1364   | No file  | `76875cd8d8df`  |
| 1363   | No file  | `76875cd8d8df`  |
| 1360   | No file  | `76875cd8d8df`  |
| 1358   | No file  | `76875cd8d8df`  |
| 1355   | No file  | `76875cd8d8df`  |
| 1351   | No file  | `76875cd8d8df`  |
| 1348   | No file  | `76875cd8d8df`  |
| 1346   | No file  | `76875cd8d8df`  |
| 1341   | No file  | `76875cd8d8df`  |
| 1340   | No file  | `76875cd8d8df`  |
| 1338   | No file  | `76875cd8d8df`  |
| 1335   | No file  | `76875cd8d8df`  |
| 1333   | No file  | `76875cd8d8df`  |
| 1329   | No file  | `76875cd8d8df`  |
| 1327   | No file  | `76875cd8d8df`  |
| 1324   | No file  | `76875cd8d8df`  |
| 1321   | No file  | `76875cd8d8df`  |
| 1319   | No file  | `76875cd8d8df`  |
| 1318   | No file  | `76875cd8d8df`  |
| 1316   | No file  | `76875cd8d8df`  |
| 1313   | No file  | `76875cd8d8df`  |
| 1311   | No file  | `76875cd8d8df`  |
| 1309   | No file  | `76875cd8d8df`  |
| 1304   | No file  | `76875cd8d8df`  |
| 1292   | No file  | `76875cd8d8df`  |
| 1286   | No file  | `76875cd8d8df`  |
| 1280   | No file  | `76875cd8d8df`  |
| 1276   | No file  | `76875cd8d8df`  |
| 1267   | No file  | `76875cd8d8df`  |
| 1261   | No file  | `76875cd8d8df`  |
| 1256   | No file  | `76875cd8d8df`  |
| 1250   | No file  | `76875cd8d8df`  |
| 1246   | No file  | `76875cd8d8df`  |
| 1239   | No file  | `76875cd8d8df`  |
| 1230   | No file  | `76875cd8d8df`  |
| 1226   | No file  | `76875cd8d8df`  |
| 1220   | No file  | `76875cd8d8df`  |
| 1217   | No file  | `76875cd8d8df`  |
| 1211   | No file  | `76875cd8d8df`  |
| 1210   | No file  | `76875cd8d8df`  |
| 1208   | No file  | `76875cd8d8df`  |
| 1203   | No file  | `76875cd8d8df`  |
| 1197   | No file  | `76875cd8d8df`  |
| 1194   | No file  | `76875cd8d8df`  |
| 1192   | No file  | `76875cd8d8df`  |
| 1187   | No file  | `76875cd8d8df`  |
| 1183   | No file  | `76875cd8d8df`  |
| 1177   | No file  | `76875cd8d8df`  |
| 1173   | No file  | `76875cd8d8df`  |
| 1167   | No file  | `76875cd8d8df`  |
| 1164   | No file  | `76875cd8d8df`  |
| 1156   | No file  | `76875cd8d8df`  |
| 1149   | No file  | `76875cd8d8df`  |
| 1144   | No file  | `76875cd8d8df`  |
| 1137   | No file  | `76875cd8d8df`  |
| 1132   | No file  | `76875cd8d8df`  |
| 1127   | No file  | `76875cd8d8df`  |
| 1122   | No file  | `76875cd8d8df`  |
| 1118   | No file  | `76875cd8d8df`  |
| 1114   | No file  | `76875cd8d8df`  |
| 1109   | No file  | `76875cd8d8df`  |
| 1102   | No file  | `76875cd8d8df`  |
| 1096   | No file  | `76875cd8d8df`  |
| 1088   | No file  | `76875cd8d8df`  |
| 1081   | No file  | `76875cd8d8df`  |
| 1076   | No file  | `76875cd8d8df`  |
| 1069   | No file  | `76875cd8d8df`  |
| 1064   | No file  | `76875cd8d8df`  |
| 1058   | No file  | `76875cd8d8df`  |
| 1051   | No file  | `76875cd8d8df`  |
| 1044   | No file  | `76875cd8d8df`  |
| 1036   | No file  | `76875cd8d8df`  |
| 1026   | No file  | `76875cd8d8df`  |
| 1016   | No file  | `76875cd8d8df`  |
| 1009   | No file  | `76875cd8d8df`  |
| 1005   | No file  | `76875cd8d8df`  |
| 1000   | No file  | `76875cd8d8df`  |
| 998    | No file  | `76875cd8d8df`  |
| 990    | No file  | `76875cd8d8df`  |
| 979    | No file  | `76875cd8d8df`  |
| 972    | No file  | `76875cd8d8df`  |
| 963    | No file  | `76875cd8d8df`  |
| 955    | No file  | `76875cd8d8df`  |
| 946    | No file  | `76875cd8d8df`  |
| 938    | No file  | `76875cd8d8df`  |
| 927    | No file  | `76875cd8d8df`  |
| 911    | No file  | `76875cd8d8df`  |
| 904    | No file  | `76875cd8d8df`  |
| 899    | No file  | `76875cd8d8df`  |
| 894    | No file  | `76875cd8d8df`  |
| 885    | No file  | `76875cd8d8df`  |
| 879    | No file  | `76875cd8d8df`  |
| 872    | No file  | `76875cd8d8df`  |
| 864    | No file  | `76875cd8d8df`  |
| 855    | No file  | `76875cd8d8df`  |
| 853    | No file  | `76875cd8d8df`  |
| 845    | No file  | `76875cd8d8df`  |
| 837    | No file  | `76875cd8d8df`  |
| 829    | No file  | `76875cd8d8df`  |
| 822    | No file  | `76875cd8d8df`  |
| 814    | No file  | `76875cd8d8df`  |
| 805    | No file  | `76875cd8d8df`  |
| 794    | No file  | `76875cd8d8df`  |
| 787    | No file  | `76875cd8d8df`  |
| 780    | No file  | `76875cd8d8df`  |
| 771    | No file  | `76875cd8d8df`  |
| 760    | No file  | `76875cd8d8df`  |
| 748    | No file  | `76875cd8d8df`  |
| 741    | No file  | `76875cd8d8df`  |
| 736    | No file  | `76875cd8d8df`  |
| 731    | No file  | `76875cd8d8df`  |
| 723    | No file  | `76875cd8d8df`  |
| 711    | No file  | `76875cd8d8df`  |
| 707    | No file  | `76875cd8d8df`  |
| 697    | No file  | `76875cd8d8df`  |
| 689    | No file  | `76875cd8d8df`  |
| 683    | No file  | `76875cd8d8df`  |
| 678    | No file  | `76875cd8d8df`  |
| 670    | No file  | `76875cd8d8df`  |
| 661    | No file  | `76875cd8d8df`  |
| 656    | No file  | `76875cd8d8df`  |
| 652    | No file  | `76875cd8d8df`  |
| 643    | No file  | `76875cd8d8df`  |
| 637    | No file  | `76875cd8d8df`  |
| 630    | No file  | `76875cd8d8df`  |
| 627    | No file  | `76875cd8d8df`  |
| 621    | No file  | `76875cd8d8df`  |
| 617    | No file  | `76875cd8d8df`  |
| 615    | No file  | `76875cd8d8df`  |
| 606    | No file  | `76875cd8d8df`  |
| 599    | No file  | `76875cd8d8df`  |
| 592    | No file  | `76875cd8d8df`  |
| 586    | No file  | `76875cd8d8df`  |
| 577    | No file  | `76875cd8d8df`  |
| 569    | No file  | `76875cd8d8df`  |
| 561    | No file  | `76875cd8d8df`  |
| 554    | No file  | `76875cd8d8df`  |
| 542    | No file  | `76875cd8d8df`  |
| 532    | No file  | `76875cd8d8df`  |
| 531    | No file  | `76875cd8d8df`  |
| 526    | No file  | `76875cd8d8df`  |
| 521    | No file  | `76875cd8d8df`  |
| 517    | No file  | `76875cd8d8df`  |
| 510    | No file  | `76875cd8d8df`  |
| 508    | No file  | `76875cd8d8df`  |
| 504    | No file  | `76875cd8d8df`  |
| 497    | No file  | `76875cd8d8df`  |
| 491    | No file  | `76875cd8d8df`  |
| 485    | No file  | `76875cd8d8df`  |
| 478    | No file  | `76875cd8d8df`  |
| 472    | No file  | `76875cd8d8df`  |
| 466    | No file  | `76875cd8d8df`  |
| 457    | No file  | `76875cd8d8df`  |
| 452    | No file  | `76875cd8d8df`  |
| 449    | No file  | `76875cd8d8df`  |
| 435    | No file  | `76875cd8d8df`  |

<!-- versions:end -->

## Companion Files

None. The handler names the reward items with LOC type 0 from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset                | Type                        | Field                    | Notes                                                            |
| --------------------- | --------------------------- | ------------------------ | ---------------------------------------------------------------- |
| `+0x00`               | char[4]                     | magic                    | ASCII `PABR`                                                     |
| `+0x04`               | u32                         | max_point                | `MaxPoint`: `150`                                                |
| `+0x08`               | u32                         | kill_point               | `KillPoint`: `5`                                                 |
| `+0x0C`               | u32                         | max_time                 | `MaxTime`: `1200`                                                |
| `+0x10`               | u32                         | revival_time             | `RevivalTime`: `15`                                              |
| `+0x14`               | u32                         | end_state_time           | `EndStateTime`: `120`                                            |
| `+0x18`               | u32                         | restrict_join_time       | `RestrictJoinTime`: `120`                                        |
| `+0x1C`               | u32                         | restrict_join_kill_point | `RestrictJoinKillPoint`: `140`                                   |
| `+0x20`               | u32                         | force_start_wait_time    | `ForceStartWaitTime`: `30`                                       |
| `+0x24`               | u32                         | enemy_bonus_kill_point   | `EnemyBonusKillPoint`: `1`                                       |
| `+0x28`               | u32                         | winner_action_hash       | `WinnerAction`: `0x338AE8BD`, `ascii_key_hash` of `SOCIAL_Cheer` |
| `+0x2C`               | u32                         | loser_action_hash        | `LoserAction`: `0x9899FA47`, `ascii_key_hash` of `SOCIAL_CRY`    |
| `+0x30`               | u32                         | winner_reward_count      | `2`                                                              |
| `+0x34`               | Reward[winner_reward_count] | winner_rewards           | `WinnerReward`, see Reward                                       |
| `winner_rewards+0x00` | u32                         | loser_reward_count       | `2`                                                              |
| `winner_rewards+0x04` | Reward[loser_reward_count]  | loser_rewards            | `LoserReward`, see Reward                                        |
| `loser_rewards+0x00`  | String Table                | string_table             | See String Table                                                 |
| `string_table+0x00`   | u32                         | table_start              | Offset of the string table, where the values end                 |
| `string_table+0x04`   | u32                         | zero                     | Always `0`                                                       |

### Reward (12 bytes)

| Offset  | Type | Field      | Notes                                                                                     |
| ------- | ---- | ---------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u32  | item_key   | Item, the enchant level in the top byte. `1` (Silver) and `2` (Gold Bar 1G) in both lists |
| `+0x04` | i64  | item_count | `10` and `1` for the winner, `1` and `1` for the loser                                    |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Field Names

The names are the columns of the `CrewBattleFieldOption` sheet of the
version 1784 server datasheets, a sheet of one row. Every field equals its
column. `EndStateTime` and `RestrictJoinTime` are both `120`, so their order
was checked in the game code of client 1784. The hashes are `ascii_key_hash`
(lookup3 over the ASCII bytes, seed `0xC5EDE`) of the sheet's action names.

A reward in the sheet is `1,0,10;`: item, enchant level and count. Every
level is `0`. `ProtectedTime` (`40`) is the one column the file does not
store.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/shadowarena_tables.py`.
