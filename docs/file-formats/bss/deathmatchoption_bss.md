# `deathmatchoption.bss` Format

## Purpose

The settings of the team death match: player count, points and times, the
action names of each match state, the rewards and the start position of the
red and the blue team. The last client with the file is 2538.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records               | Row bytes |
| ------ | -------------- | ---------------------- | ----- | --------------------- | --------- |
| 7      | 1881 and later | `deathmatchoption.bss` | 144   | 1 Row, 1 String Table | 124       |
| 6      | 1493 to 1871   | `deathmatchoption.bss` | 142   | 1 Row, 1 String Table | 122       |
| 5      | 1433 to 1489   | `deathmatchoption.bss` | 136   | 1 String Table        | 4         |
| 4      | 1426 to 1430   | `deathmatchoption.bss` | 132   | 1 String Table        | 4         |
| 3      | 1421           | `deathmatchoption.bss` | 116   | 1 String Table        | 4         |
| 2      | 1416 to 1417   | `deathmatchoption.bss` | 68    | 1 String Table        | 4         |
| 1      | 1409           | `deathmatchoption.bss` | 56    | 1 String Table        | 4         |

| Layout | File                   | Known          | Unknown    |
| ------ | ---------------------- | -------------- | ---------- |
| 7      | `deathmatchoption.bss` | 140 B (97.2%)  | 4 B (2.8%) |
| 6      | `deathmatchoption.bss` | 140 B (98.6%)  | 2 B (1.4%) |
| 5      | `deathmatchoption.bss` | 136 B (100.0%) | 0 B (0.0%) |
| 4      | `deathmatchoption.bss` | 132 B (100.0%) | 0 B (0.0%) |
| 3      | `deathmatchoption.bss` | 116 B (100.0%) | 0 B (0.0%) |
| 2      | `deathmatchoption.bss` | 68 B (100.0%)  | 0 B (0.0%) |
| 1      | `deathmatchoption.bss` | 56 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `31fc2741c535`  |
| 3561   | No file  | `31fc2741c535`  |
| 3537   | No file  | `31fc2741c535`  |
| 3483   | No file  | `31fc2741c535`  |
| 3482   | No file  | `31fc2741c535`  |
| 3474   | No file  | `31fc2741c535`  |
| 3473   | No file  | `31fc2741c535`  |
| 3464   | No file  | `31fc2741c535`  |
| 3458   | No file  | `31fc2741c535`  |
| 3454   | No file  | `31fc2741c535`  |
| 3444   | No file  | `31fc2741c535`  |
| 3435   | No file  | `31fc2741c535`  |
| 3426   | No file  | `31fc2741c535`  |
| 3418   | No file  | `31fc2741c535`  |
| 3412   | No file  | `31fc2741c535`  |
| 3402   | No file  | `31fc2741c535`  |
| 3396   | No file  | `31fc2741c535`  |
| 3387   | No file  | `31fc2741c535`  |
| 3381   | No file  | `31fc2741c535`  |
| 3373   | No file  | `31fc2741c535`  |
| 3364   | No file  | `31fc2741c535`  |
| 3356   | No file  | `31fc2741c535`  |
| 3349   | No file  | `31fc2741c535`  |
| 3342   | No file  | `31fc2741c535`  |
| 3335   | No file  | `31fc2741c535`  |
| 3326   | No file  | `31fc2741c535`  |
| 3321   | No file  | `31fc2741c535`  |
| 3314   | No file  | `31fc2741c535`  |
| 3303   | No file  | `31fc2741c535`  |
| 3302   | No file  | `31fc2741c535`  |
| 3293   | No file  | `31fc2741c535`  |
| 3283   | No file  | `31fc2741c535`  |
| 3275   | No file  | `31fc2741c535`  |
| 3267   | No file  | `31fc2741c535`  |
| 3258   | No file  | `31fc2741c535`  |
| 3251   | No file  | `31fc2741c535`  |
| 3242   | No file  | `31fc2741c535`  |
| 3235   | No file  | `31fc2741c535`  |
| 3229   | No file  | `31fc2741c535`  |
| 3212   | No file  | `31fc2741c535`  |
| 3203   | No file  | `31fc2741c535`  |
| 3193   | No file  | `31fc2741c535`  |
| 3186   | No file  | `31fc2741c535`  |
| 3177   | No file  | `31fc2741c535`  |
| 3169   | No file  | `31fc2741c535`  |
| 3158   | No file  | `31fc2741c535`  |
| 3151   | No file  | `31fc2741c535`  |
| 3144   | No file  | `31fc2741c535`  |
| 3133   | No file  | `31fc2741c535`  |
| 3125   | No file  | `31fc2741c535`  |
| 3118   | No file  | `31fc2741c535`  |
| 3111   | No file  | `31fc2741c535`  |
| 3103   | No file  | `31fc2741c535`  |
| 3095   | No file  | `31fc2741c535`  |
| 3086   | No file  | `31fc2741c535`  |
| 3072   | No file  | `31fc2741c535`  |
| 3062   | No file  | `31fc2741c535`  |
| 3052   | No file  | `31fc2741c535`  |
| 3045   | No file  | `31fc2741c535`  |
| 3037   | No file  | `31fc2741c535`  |
| 3030   | No file  | `31fc2741c535`  |
| 3021   | No file  | `31fc2741c535`  |
| 3012   | No file  | `31fc2741c535`  |
| 3002   | No file  | `31fc2741c535`  |
| 2995   | No file  | `31fc2741c535`  |
| 2987   | No file  | `31fc2741c535`  |
| 2978   | No file  | `31fc2741c535`  |
| 2970   | No file  | `31fc2741c535`  |
| 2959   | No file  | `31fc2741c535`  |
| 2951   | No file  | `31fc2741c535`  |
| 2942   | No file  | `31fc2741c535`  |
| 2935   | No file  | `31fc2741c535`  |
| 2932   | No file  | `31fc2741c535`  |
| 2923   | No file  | `31fc2741c535`  |
| 2919   | No file  | `31fc2741c535`  |
| 2907   | No file  | `31fc2741c535`  |
| 2900   | No file  | `31fc2741c535`  |
| 2891   | No file  | `31fc2741c535`  |
| 2882   | No file  | `31fc2741c535`  |
| 2872   | No file  | `31fc2741c535`  |
| 2863   | No file  | `31fc2741c535`  |
| 2855   | No file  | `31fc2741c535`  |
| 2849   | No file  | `31fc2741c535`  |
| 2844   | No file  | `31fc2741c535`  |
| 2834   | No file  | `31fc2741c535`  |
| 2825   | No file  | `31fc2741c535`  |
| 2819   | No file  | `31fc2741c535`  |
| 2811   | No file  | `31fc2741c535`  |
| 2803   | No file  | `31fc2741c535`  |
| 2794   | No file  | `31fc2741c535`  |
| 2783   | No file  | `31fc2741c535`  |
| 2774   | No file  | `31fc2741c535`  |
| 2765   | No file  | `31fc2741c535`  |
| 2756   | No file  | `31fc2741c535`  |
| 2750   | No file  | `31fc2741c535`  |
| 2743   | No file  | `31fc2741c535`  |
| 2736   | No file  | `31fc2741c535`  |
| 2726   | No file  | `31fc2741c535`  |
| 2717   | No file  | `31fc2741c535`  |
| 2709   | No file  | `31fc2741c535`  |
| 2703   | No file  | `31fc2741c535`  |
| 2695   | No file  | `31fc2741c535`  |
| 2684   | No file  | `31fc2741c535`  |
| 2672   | No file  | `31fc2741c535`  |
| 2665   | No file  | `31fc2741c535`  |
| 2657   | No file  | `31fc2741c535`  |
| 2649   | No file  | `31fc2741c535`  |
| 2644   | No file  | `31fc2741c535`  |
| 2637   | No file  | `31fc2741c535`  |
| 2629   | No file  | `31fc2741c535`  |
| 2619   | No file  | `31fc2741c535`  |
| 2612   | No file  | `31fc2741c535`  |
| 2606   | No file  | `31fc2741c535`  |
| 2602   | No file  | `31fc2741c535`  |
| 2601   | No file  | `31fc2741c535`  |
| 2592   | No file  | `31fc2741c535`  |
| 2583   | No file  | `31fc2741c535`  |
| 2575   | No file  | `31fc2741c535`  |
| 2567   | No file  | `31fc2741c535`  |
| 2560   | No file  | `31fc2741c535`  |
| 2553   | No file  | `31fc2741c535`  |
| 2545   | No file  | `31fc2741c535`  |
| 2538   | Layout 7 | `31fc2741c535`  |
| 2529   | Layout 7 | `31fc2741c535`  |
| 2519   | Layout 7 | `31fc2741c535`  |
| 2513   | Layout 7 | `31fc2741c535`  |
| 2510   | Layout 7 | `31fc2741c535`  |
| 2507   | Layout 7 | `31fc2741c535`  |
| 2503   | Layout 7 | `31fc2741c535`  |
| 2498   | Layout 7 | `31fc2741c535`  |
| 2492   | Layout 7 | `31fc2741c535`  |
| 2487   | Layout 7 | `31fc2741c535`  |
| 2480   | Layout 7 | `31fc2741c535`  |
| 2474   | Layout 7 | `31fc2741c535`  |
| 2468   | Layout 7 | `31fc2741c535`  |
| 2460   | Layout 7 | `31fc2741c535`  |
| 2453   | Layout 7 | `31fc2741c535`  |
| 2444   | Layout 7 | `31fc2741c535`  |
| 2438   | Layout 7 | `31fc2741c535`  |
| 2434   | Layout 7 | `31fc2741c535`  |
| 2429   | Layout 7 | `31fc2741c535`  |
| 2421   | Layout 7 | `31fc2741c535`  |
| 2414   | Layout 7 | `31fc2741c535`  |
| 2407   | Layout 7 | `31fc2741c535`  |
| 2401   | Layout 7 | `31fc2741c535`  |
| 2397   | Layout 7 | `31fc2741c535`  |
| 2393   | Layout 7 | `31fc2741c535`  |
| 2384   | Layout 7 | `31fc2741c535`  |
| 2378   | Layout 7 | `31fc2741c535`  |
| 2372   | Layout 7 | `31fc2741c535`  |
| 2358   | Layout 7 | `31fc2741c535`  |
| 2352   | Layout 7 | `31fc2741c535`  |
| 2347   | Layout 7 | `31fc2741c535`  |
| 2343   | Layout 7 | `31fc2741c535`  |
| 2335   | Layout 7 | `31fc2741c535`  |
| 2327   | Layout 7 | `31fc2741c535`  |
| 2324   | Layout 7 | `31fc2741c535`  |
| 2319   | Layout 7 | `31fc2741c535`  |
| 2313   | Layout 7 | `31fc2741c535`  |
| 2308   | Layout 7 | `31fc2741c535`  |
| 2302   | Layout 7 | `31fc2741c535`  |
| 2295   | Layout 7 | `31fc2741c535`  |
| 2290   | Layout 7 | `31fc2741c535`  |
| 2284   | Layout 7 | `31fc2741c535`  |
| 2276   | Layout 7 | `31fc2741c535`  |
| 2269   | Layout 7 | `31fc2741c535`  |
| 2259   | Layout 7 | `31fc2741c535`  |
| 2250   | Layout 7 | `31fc2741c535`  |
| 2243   | Layout 7 | `31fc2741c535`  |
| 2235   | Layout 7 | `31fc2741c535`  |
| 2229   | Layout 7 | `31fc2741c535`  |
| 2224   | Layout 7 | `31fc2741c535`  |
| 2218   | Layout 7 | `31fc2741c535`  |
| 2215   | Layout 7 | `31fc2741c535`  |
| 2207   | Layout 7 | `31fc2741c535`  |
| 2203   | Layout 7 | `31fc2741c535`  |
| 2196   | Layout 7 | `31fc2741c535`  |
| 2192   | Layout 7 | `31fc2741c535`  |
| 2189   | Layout 7 | `31fc2741c535`  |
| 2183   | Layout 7 | `31fc2741c535`  |
| 2179   | Layout 7 | `31fc2741c535`  |
| 2171   | Layout 7 | `31fc2741c535`  |
| 2163   | Layout 7 | `31fc2741c535`  |
| 2156   | Layout 7 | `31fc2741c535`  |
| 2151   | Layout 7 | `31fc2741c535`  |
| 2147   | Layout 7 | `31fc2741c535`  |
| 2142   | Layout 7 | `31fc2741c535`  |
| 2138   | Layout 7 | `31fc2741c535`  |
| 2134   | Layout 7 | `31fc2741c535`  |
| 2130   | Layout 7 | `31fc2741c535`  |
| 2122   | Layout 7 | `31fc2741c535`  |
| 2107   | Layout 7 | `31fc2741c535`  |
| 2098   | Layout 7 | `31fc2741c535`  |
| 2089   | Layout 7 | `31fc2741c535`  |
| 2081   | Layout 7 | `31fc2741c535`  |
| 2073   | Layout 7 | `31fc2741c535`  |
| 2067   | Layout 7 | `31fc2741c535`  |
| 2063   | Layout 7 | `31fc2741c535`  |
| 2059   | Layout 7 | `31fc2741c535`  |
| 2052   | Layout 7 | `31fc2741c535`  |
| 2044   | Layout 7 | `31fc2741c535`  |
| 2039   | Layout 7 | `31fc2741c535`  |
| 2032   | Layout 7 | `31fc2741c535`  |
| 2025   | Layout 7 | `31fc2741c535`  |
| 2011   | Layout 7 | `31fc2741c535`  |
| 2005   | Layout 7 | `31fc2741c535`  |
| 2000   | Layout 7 | `31fc2741c535`  |
| 1996   | Layout 7 | `31fc2741c535`  |
| 1991   | Layout 7 | `31fc2741c535`  |
| 1985   | Layout 7 | `31fc2741c535`  |
| 1980   | Layout 7 | `31fc2741c535`  |
| 1969   | Layout 7 | `31fc2741c535`  |
| 1964   | Layout 7 | `31fc2741c535`  |
| 1958   | Layout 7 | `31fc2741c535`  |
| 1950   | Layout 7 | `31fc2741c535`  |
| 1945   | Layout 7 | `31fc2741c535`  |
| 1937   | Layout 7 | `31fc2741c535`  |
| 1933   | Layout 7 | `31fc2741c535`  |
| 1927   | Layout 7 | `31fc2741c535`  |
| 1921   | Layout 7 | `31fc2741c535`  |
| 1914   | Layout 7 | `31fc2741c535`  |
| 1908   | Layout 7 | `31fc2741c535`  |
| 1897   | Layout 7 | `31fc2741c535`  |
| 1892   | Layout 7 | `31fc2741c535`  |
| 1886   | Layout 7 | `31fc2741c535`  |
| 1881   | Layout 7 | `31fc2741c535`  |
| 1871   | Layout 6 | `31fc2741c535`  |
| 1866   | Layout 6 | `31fc2741c535`  |
| 1862   | Layout 6 | `31fc2741c535`  |
| 1854   | Layout 6 | `31fc2741c535`  |
| 1846   | Layout 6 | `31fc2741c535`  |
| 1838   | Layout 6 | `31fc2741c535`  |
| 1832   | Layout 6 | `31fc2741c535`  |
| 1826   | Layout 6 | `31fc2741c535`  |
| 1822   | Layout 6 | `31fc2741c535`  |
| 1818   | Layout 6 | `31fc2741c535`  |
| 1804   | Layout 6 | `31fc2741c535`  |
| 1794   | Layout 6 | `31fc2741c535`  |
| 1790   | Layout 6 | `31fc2741c535`  |
| 1784   | Layout 6 | `31fc2741c535`  |
| 1774   | Layout 6 | `31fc2741c535`  |
| 1771   | Layout 6 | `31fc2741c535`  |
| 1762   | Layout 6 | `31fc2741c535`  |
| 1759   | Layout 6 | `31fc2741c535`  |
| 1754   | Layout 6 | `31fc2741c535`  |
| 1749   | Layout 6 | `31fc2741c535`  |
| 1743   | Layout 6 | `31fc2741c535`  |
| 1737   | Layout 6 | `31fc2741c535`  |
| 1731   | Layout 6 | `31fc2741c535`  |
| 1725   | Layout 6 | `31fc2741c535`  |
| 1717   | Layout 6 | `31fc2741c535`  |
| 1710   | Layout 6 | `31fc2741c535`  |
| 1704   | Layout 6 | `31fc2741c535`  |
| 1698   | Layout 6 | `31fc2741c535`  |
| 1690   | Layout 6 | `31fc2741c535`  |
| 1685   | Layout 6 | `31fc2741c535`  |
| 1680   | Layout 6 | `31fc2741c535`  |
| 1674   | Layout 6 | `31fc2741c535`  |
| 1668   | Layout 6 | `31fc2741c535`  |
| 1659   | Layout 6 | `31fc2741c535`  |
| 1649   | Layout 6 | `31fc2741c535`  |
| 1642   | Layout 6 | `31fc2741c535`  |
| 1636   | Layout 6 | `31fc2741c535`  |
| 1628   | Layout 6 | `31fc2741c535`  |
| 1622   | Layout 6 | `31fc2741c535`  |
| 1614   | Layout 6 | `31fc2741c535`  |
| 1608   | Layout 6 | `31fc2741c535`  |
| 1602   | Layout 6 | `31fc2741c535`  |
| 1598   | Layout 6 | `31fc2741c535`  |
| 1594   | Layout 6 | `31fc2741c535`  |
| 1590   | Layout 6 | `31fc2741c535`  |
| 1587   | Layout 6 | `31fc2741c535`  |
| 1584   | Layout 6 | `31fc2741c535`  |
| 1579   | Layout 6 | `31fc2741c535`  |
| 1572   | Layout 6 | `31fc2741c535`  |
| 1565   | Layout 6 | `31fc2741c535`  |
| 1559   | Layout 6 | `31fc2741c535`  |
| 1554   | Layout 6 | `31fc2741c535`  |
| 1547   | Layout 6 | `31fc2741c535`  |
| 1537   | Layout 6 | `31fc2741c535`  |
| 1529   | Layout 6 | `31fc2741c535`  |
| 1524   | Layout 6 | `31fc2741c535`  |
| 1519   | Layout 6 | `31fc2741c535`  |
| 1509   | Layout 6 | `31fc2741c535`  |
| 1506   | Layout 6 | `31fc2741c535`  |
| 1504   | Layout 6 | `31fc2741c535`  |
| 1500   | Layout 6 | `31fc2741c535`  |
| 1493   | Layout 6 | `31fc2741c535`  |
| 1489   | Layout 5 | `31fc2741c535`  |
| 1485   | Layout 5 | `31fc2741c535`  |
| 1481   | Layout 5 | `31fc2741c535`  |
| 1474   | Layout 5 | `31fc2741c535`  |
| 1466   | Layout 5 | `31fc2741c535`  |
| 1462   | Layout 5 | `31fc2741c535`  |
| 1459   | Layout 5 | `31fc2741c535`  |
| 1453   | Layout 5 | `31fc2741c535`  |
| 1450   | Layout 5 | `31fc2741c535`  |
| 1445   | Layout 5 | `31fc2741c535`  |
| 1439   | Layout 5 | `31fc2741c535`  |
| 1433   | Layout 5 | `31fc2741c535`  |
| 1430   | Layout 4 | `31fc2741c535`  |
| 1426   | Layout 4 | `31fc2741c535`  |
| 1421   | Layout 3 | `31fc2741c535`  |
| 1417   | Layout 2 | `31fc2741c535`  |
| 1416   | Layout 2 | `31fc2741c535`  |
| 1409   | Layout 1 | `31fc2741c535`  |
| 1405   | No file  | `31fc2741c535`  |
| 1401   | No file  | `31fc2741c535`  |
| 1396   | No file  | `31fc2741c535`  |
| 1391   | No file  | `31fc2741c535`  |
| 1390   | No file  | `31fc2741c535`  |
| 1386   | No file  | `31fc2741c535`  |
| 1381   | No file  | `31fc2741c535`  |
| 1379   | No file  | `31fc2741c535`  |
| 1372   | No file  | `31fc2741c535`  |
| 1366   | No file  | `31fc2741c535`  |
| 1364   | No file  | `31fc2741c535`  |
| 1363   | No file  | `31fc2741c535`  |
| 1360   | No file  | `31fc2741c535`  |
| 1358   | No file  | `31fc2741c535`  |
| 1355   | No file  | `31fc2741c535`  |
| 1351   | No file  | `31fc2741c535`  |
| 1348   | No file  | `31fc2741c535`  |
| 1346   | No file  | `31fc2741c535`  |
| 1341   | No file  | `31fc2741c535`  |
| 1340   | No file  | `31fc2741c535`  |
| 1338   | No file  | `31fc2741c535`  |
| 1335   | No file  | `31fc2741c535`  |
| 1333   | No file  | `31fc2741c535`  |
| 1329   | No file  | `31fc2741c535`  |
| 1327   | No file  | `31fc2741c535`  |
| 1324   | No file  | `31fc2741c535`  |
| 1321   | No file  | `31fc2741c535`  |
| 1319   | No file  | `31fc2741c535`  |
| 1318   | No file  | `31fc2741c535`  |
| 1316   | No file  | `31fc2741c535`  |
| 1313   | No file  | `31fc2741c535`  |
| 1311   | No file  | `31fc2741c535`  |
| 1309   | No file  | `31fc2741c535`  |
| 1304   | No file  | `31fc2741c535`  |
| 1292   | No file  | `31fc2741c535`  |
| 1286   | No file  | `31fc2741c535`  |
| 1280   | No file  | `31fc2741c535`  |
| 1276   | No file  | `31fc2741c535`  |
| 1267   | No file  | `31fc2741c535`  |
| 1261   | No file  | `31fc2741c535`  |
| 1256   | No file  | `31fc2741c535`  |
| 1250   | No file  | `31fc2741c535`  |
| 1246   | No file  | `31fc2741c535`  |
| 1239   | No file  | `31fc2741c535`  |
| 1230   | No file  | `31fc2741c535`  |
| 1226   | No file  | `31fc2741c535`  |
| 1220   | No file  | `31fc2741c535`  |
| 1217   | No file  | `31fc2741c535`  |
| 1211   | No file  | `31fc2741c535`  |
| 1210   | No file  | `31fc2741c535`  |
| 1208   | No file  | `31fc2741c535`  |
| 1203   | No file  | `31fc2741c535`  |
| 1197   | No file  | `31fc2741c535`  |
| 1194   | No file  | `31fc2741c535`  |
| 1192   | No file  | `31fc2741c535`  |
| 1187   | No file  | `31fc2741c535`  |
| 1183   | No file  | `31fc2741c535`  |
| 1177   | No file  | `31fc2741c535`  |
| 1173   | No file  | `31fc2741c535`  |
| 1167   | No file  | `31fc2741c535`  |
| 1164   | No file  | `31fc2741c535`  |
| 1156   | No file  | `31fc2741c535`  |
| 1149   | No file  | `31fc2741c535`  |
| 1144   | No file  | `31fc2741c535`  |
| 1137   | No file  | `31fc2741c535`  |
| 1132   | No file  | `31fc2741c535`  |
| 1127   | No file  | `31fc2741c535`  |
| 1122   | No file  | `31fc2741c535`  |
| 1118   | No file  | `31fc2741c535`  |
| 1114   | No file  | `31fc2741c535`  |
| 1109   | No file  | `31fc2741c535`  |
| 1102   | No file  | `31fc2741c535`  |
| 1096   | No file  | `31fc2741c535`  |
| 1088   | No file  | `31fc2741c535`  |
| 1081   | No file  | `31fc2741c535`  |
| 1076   | No file  | `31fc2741c535`  |
| 1069   | No file  | `31fc2741c535`  |
| 1064   | No file  | `31fc2741c535`  |
| 1058   | No file  | `31fc2741c535`  |
| 1051   | No file  | `31fc2741c535`  |
| 1044   | No file  | `31fc2741c535`  |
| 1036   | No file  | `31fc2741c535`  |
| 1026   | No file  | `31fc2741c535`  |
| 1016   | No file  | `31fc2741c535`  |
| 1009   | No file  | `31fc2741c535`  |
| 1005   | No file  | `31fc2741c535`  |
| 1000   | No file  | `31fc2741c535`  |
| 998    | No file  | `31fc2741c535`  |
| 990    | No file  | `31fc2741c535`  |
| 979    | No file  | `31fc2741c535`  |
| 972    | No file  | `31fc2741c535`  |
| 963    | No file  | `31fc2741c535`  |
| 955    | No file  | `31fc2741c535`  |
| 946    | No file  | `31fc2741c535`  |
| 938    | No file  | `31fc2741c535`  |
| 927    | No file  | `31fc2741c535`  |
| 911    | No file  | `31fc2741c535`  |
| 904    | No file  | `31fc2741c535`  |
| 899    | No file  | `31fc2741c535`  |
| 894    | No file  | `31fc2741c535`  |
| 885    | No file  | `31fc2741c535`  |
| 879    | No file  | `31fc2741c535`  |
| 872    | No file  | `31fc2741c535`  |
| 864    | No file  | `31fc2741c535`  |
| 855    | No file  | `31fc2741c535`  |
| 853    | No file  | `31fc2741c535`  |
| 845    | No file  | `31fc2741c535`  |
| 837    | No file  | `31fc2741c535`  |
| 829    | No file  | `31fc2741c535`  |
| 822    | No file  | `31fc2741c535`  |
| 814    | No file  | `31fc2741c535`  |
| 805    | No file  | `31fc2741c535`  |
| 794    | No file  | `31fc2741c535`  |
| 787    | No file  | `31fc2741c535`  |
| 780    | No file  | `31fc2741c535`  |
| 771    | No file  | `31fc2741c535`  |
| 760    | No file  | `31fc2741c535`  |
| 748    | No file  | `31fc2741c535`  |
| 741    | No file  | `31fc2741c535`  |
| 736    | No file  | `31fc2741c535`  |
| 731    | No file  | `31fc2741c535`  |
| 723    | No file  | `31fc2741c535`  |
| 711    | No file  | `31fc2741c535`  |
| 707    | No file  | `31fc2741c535`  |
| 697    | No file  | `31fc2741c535`  |
| 689    | No file  | `31fc2741c535`  |
| 683    | No file  | `31fc2741c535`  |
| 678    | No file  | `31fc2741c535`  |
| 670    | No file  | `31fc2741c535`  |
| 661    | No file  | `31fc2741c535`  |
| 656    | No file  | `31fc2741c535`  |
| 652    | No file  | `31fc2741c535`  |
| 643    | No file  | `31fc2741c535`  |
| 637    | No file  | `31fc2741c535`  |
| 630    | No file  | `31fc2741c535`  |
| 627    | No file  | `31fc2741c535`  |
| 621    | No file  | `31fc2741c535`  |
| 617    | No file  | `31fc2741c535`  |
| 615    | No file  | `31fc2741c535`  |
| 606    | No file  | `31fc2741c535`  |
| 599    | No file  | `31fc2741c535`  |
| 592    | No file  | `31fc2741c535`  |
| 586    | No file  | `31fc2741c535`  |
| 577    | No file  | `31fc2741c535`  |
| 569    | No file  | `31fc2741c535`  |
| 561    | No file  | `31fc2741c535`  |
| 554    | No file  | `31fc2741c535`  |
| 542    | No file  | `31fc2741c535`  |
| 532    | No file  | `31fc2741c535`  |
| 531    | No file  | `31fc2741c535`  |
| 526    | No file  | `31fc2741c535`  |
| 521    | No file  | `31fc2741c535`  |
| 517    | No file  | `31fc2741c535`  |
| 510    | No file  | `31fc2741c535`  |
| 508    | No file  | `31fc2741c535`  |
| 504    | No file  | `31fc2741c535`  |
| 497    | No file  | `31fc2741c535`  |
| 491    | No file  | `31fc2741c535`  |
| 485    | No file  | `31fc2741c535`  |
| 478    | No file  | `31fc2741c535`  |
| 472    | No file  | `31fc2741c535`  |
| 466    | No file  | `31fc2741c535`  |
| 457    | No file  | `31fc2741c535`  |
| 452    | No file  | `31fc2741c535`  |
| 449    | No file  | `31fc2741c535`  |
| 435    | No file  | `31fc2741c535`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 7

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | `PABR` |
| `+0x04` | u32 | count | Number of rows, `1` |
| `+0x08` | Row[count] | rows | See Row |
| `rows+0x00` | String Table | string_table | See String Table |
| `string_table+0x00` | u32 | table_start | Offset of `string_count` |
| `string_table+0x04` | u32 | zero | `0` |

### Row (124 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | unknown_00 | `0`, see [unknown_00 and unknown_02](#unknown_00-and-unknown_02) |
| `+0x02` | u16 | unknown_02 | `6` |
| `+0x04` | u32 | max_player_count | `10` |
| `+0x08` | u32 | max_point | `150` |
| `+0x0C` | u32 | kill_point | `5` |
| `+0x10` | u32 | max_time | `1200` |
| `+0x14` | u32 | protected_time | `40` |
| `+0x18` | u32 | revival_time | `15` |
| `+0x1C` | u32 | end_state_time | `120` |
| `+0x20` | u32 | in_game_action_hash | `ascii_key_hash` of `BS_DEATHMATCH_START` (`0x58BE5DD8`) |
| `+0x24` | u32 | fight_start_action_hash | `START_CHARACTER` (`0x8640C8B7`) |
| `+0x28` | u32 | winner_action_hash | `SHADOW_ENDING_STUN` (`0x4CF4BE41`) |
| `+0x2C` | u32 | respawn_action_hash | `BS_DEATHMATCH_START` |
| `+0x30` | u32 | change_class_action_hash | `BS_DETHMATCH_CHANGE_CLASS` (`0x3382CDAD`), spelled that way in the sheet |
| `+0x34` | u32 | restrict_join_time | `120` |
| `+0x38` | u32 | restrict_join_kill_point | `140` |
| `+0x3C` | u16 | silver_per_kill_point | `1` |
| `+0x3E` | u16 | silver_per_win | `30` |
| `+0x40` | i64 | character_exp_per_kill_point | `1` |
| `+0x48` | i64 | character_exp_per_win | `10` |
| `+0x50` | f32[3] | red_team_start_point | World position |
| `+0x5C` | f32[3] | blue_team_start_point | World position |
| `+0x68` | u32 | min_user_count | `2` |
| `+0x6C` | u32 | force_start_wait_time | `30` |
| `+0x70` | i64 | forced_exit_penalty_second | `300` |
| `+0x78` | u32 | enemy_bonus_kill_point | `1` |

The values are those of clients 1784 and 2538.

### String Table (variable: 4 bytes + strings)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | string_count | `0` on every client |
| `+0x04` | pstr[string_count] | strings | No field reads a string |

## Layout 6

A row starts with one u16.

### Row (122 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | unknown_00 | |
| `+0x02` | u32 | max_player_count | |
| `+0x06` | u32 | max_point | |
| `+0x0A` | u32 | kill_point | |
| `+0x0E` | u32 | max_time | |
| `+0x12` | u32 | protected_time | |
| `+0x16` | u32 | revival_time | |
| `+0x1A` | u32 | end_state_time | |
| `+0x1E` | u32 | in_game_action_hash | |
| `+0x22` | u32 | fight_start_action_hash | |
| `+0x26` | u32 | winner_action_hash | |
| `+0x2A` | u32 | respawn_action_hash | |
| `+0x2E` | u32 | change_class_action_hash | |
| `+0x32` | u32 | restrict_join_time | |
| `+0x36` | u32 | restrict_join_kill_point | |
| `+0x3A` | u16 | silver_per_kill_point | |
| `+0x3C` | u16 | silver_per_win | |
| `+0x3E` | i64 | character_exp_per_kill_point | |
| `+0x46` | i64 | character_exp_per_win | |
| `+0x4E` | f32[3] | red_team_start_point | |
| `+0x5A` | f32[3] | blue_team_start_point | |
| `+0x66` | u32 | min_user_count | |
| `+0x6A` | u32 | force_start_wait_time | |
| `+0x6E` | i64 | forced_exit_penalty_second | |
| `+0x76` | u32 | enemy_bonus_kill_point | |

## Layout 5

The options alone, with no row count and no key.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | `PABR` |
| `+0x04` | u32 | max_player_count | |
| `+0x08` | u32 | max_point | |
| `+0x0C` | u32 | kill_point | |
| `+0x10` | u32 | max_time | |
| `+0x14` | u32 | protected_time | |
| `+0x18` | u32 | revival_time | |
| `+0x1C` | u32 | end_state_time | |
| `+0x20` | u32 | in_game_action_hash | |
| `+0x24` | u32 | fight_start_action_hash | |
| `+0x28` | u32 | winner_action_hash | |
| `+0x2C` | u32 | respawn_action_hash | |
| `+0x30` | u32 | change_class_action_hash | |
| `+0x34` | u32 | restrict_join_time | |
| `+0x38` | u32 | restrict_join_kill_point | |
| `+0x3C` | u16 | silver_per_kill_point | |
| `+0x3E` | u16 | silver_per_win | |
| `+0x40` | i64 | character_exp_per_kill_point | |
| `+0x48` | i64 | character_exp_per_win | |
| `+0x50` | f32[3] | red_team_start_point | |
| `+0x5C` | f32[3] | blue_team_start_point | |
| `+0x68` | u32 | min_user_count | |
| `+0x6C` | u32 | force_start_wait_time | |
| `+0x70` | i64 | forced_exit_penalty_second | |
| `+0x78` | u32 | enemy_bonus_kill_point | |
| `+0x7C` | String Table | string_table | Empty |
| `string_table+0x00` | u32 | table_start | Offset of `string_count` |
| `string_table+0x04` | u32 | zero | `0` |

## Layout 4

No `enemy_bonus_kill_point`.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | `PABR` |
| `+0x04` | u32 | max_player_count | |
| `+0x08` | u32 | max_point | |
| `+0x0C` | u32 | kill_point | |
| `+0x10` | u32 | max_time | |
| `+0x14` | u32 | protected_time | |
| `+0x18` | u32 | revival_time | |
| `+0x1C` | u32 | end_state_time | |
| `+0x20` | u32 | in_game_action_hash | |
| `+0x24` | u32 | fight_start_action_hash | |
| `+0x28` | u32 | winner_action_hash | |
| `+0x2C` | u32 | respawn_action_hash | |
| `+0x30` | u32 | change_class_action_hash | |
| `+0x34` | u32 | restrict_join_time | |
| `+0x38` | u32 | restrict_join_kill_point | |
| `+0x3C` | u16 | silver_per_kill_point | |
| `+0x3E` | u16 | silver_per_win | |
| `+0x40` | i64 | character_exp_per_kill_point | |
| `+0x48` | i64 | character_exp_per_win | |
| `+0x50` | f32[3] | red_team_start_point | |
| `+0x5C` | f32[3] | blue_team_start_point | |
| `+0x68` | u32 | min_user_count | |
| `+0x6C` | u32 | force_start_wait_time | |
| `+0x70` | i64 | forced_exit_penalty_second | |
| `+0x78` | String Table | string_table | Empty |
| `string_table+0x00` | u32 | table_start | Offset of `string_count` |
| `string_table+0x04` | u32 | zero | `0` |

## Layout 3

The options end after the start positions.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | `PABR` |
| `+0x04` | u32 | max_player_count | |
| `+0x08` | u32 | max_point | |
| `+0x0C` | u32 | kill_point | |
| `+0x10` | u32 | max_time | |
| `+0x14` | u32 | protected_time | |
| `+0x18` | u32 | revival_time | |
| `+0x1C` | u32 | end_state_time | |
| `+0x20` | u32 | in_game_action_hash | |
| `+0x24` | u32 | fight_start_action_hash | |
| `+0x28` | u32 | winner_action_hash | |
| `+0x2C` | u32 | respawn_action_hash | |
| `+0x30` | u32 | change_class_action_hash | |
| `+0x34` | u32 | restrict_join_time | |
| `+0x38` | u32 | restrict_join_kill_point | |
| `+0x3C` | u16 | silver_per_kill_point | |
| `+0x3E` | u16 | silver_per_win | |
| `+0x40` | i64 | character_exp_per_kill_point | |
| `+0x48` | i64 | character_exp_per_win | |
| `+0x50` | f32[3] | red_team_start_point | |
| `+0x5C` | f32[3] | blue_team_start_point | |
| `+0x68` | String Table | string_table | Empty |
| `string_table+0x00` | u32 | table_start | Offset of `string_count` |
| `string_table+0x04` | u32 | zero | `0` |

## Layout 2

No class change action, and the options end after the join limits.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | `PABR` |
| `+0x04` | u32 | max_player_count | |
| `+0x08` | u32 | max_point | |
| `+0x0C` | u32 | kill_point | |
| `+0x10` | u32 | max_time | |
| `+0x14` | u32 | protected_time | |
| `+0x18` | u32 | revival_time | |
| `+0x1C` | u32 | end_state_time | |
| `+0x20` | u32 | in_game_action_hash | |
| `+0x24` | u32 | fight_start_action_hash | |
| `+0x28` | u32 | winner_action_hash | |
| `+0x2C` | u32 | respawn_action_hash | |
| `+0x30` | u32 | restrict_join_time | |
| `+0x34` | u32 | restrict_join_kill_point | |
| `+0x38` | String Table | string_table | Empty |
| `string_table+0x00` | u32 | table_start | Offset of `string_count` |
| `string_table+0x04` | u32 | zero | `0` |

## Layout 1

The options end after the winner action.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | `PABR` |
| `+0x04` | u32 | max_player_count | |
| `+0x08` | u32 | max_point | |
| `+0x0C` | u32 | kill_point | |
| `+0x10` | u32 | max_time | |
| `+0x14` | u32 | protected_time | |
| `+0x18` | u32 | revival_time | |
| `+0x1C` | u32 | end_state_time | |
| `+0x20` | u32 | in_game_action_hash | |
| `+0x24` | u32 | fight_start_action_hash | |
| `+0x28` | u32 | winner_action_hash | |
| `+0x2C` | String Table | string_table | Empty |
| `string_table+0x00` | u32 | table_start | Offset of `string_count` |
| `string_table+0x04` | u32 | zero | `0` |

## Field Names

The names are columns of the `DeathMatchOption_Table` sheet of the version
1784 server datasheets. Its one row equals the file in every column, the
five action names through their hash (`ascii_key_hash` in
`_common/string_hash.py`, lookup3 over the ASCII bytes with seed `0xC5EDE`).
Some values occur in more than one field (`120`, `30`, `10` and `1`). Which
of those is which comes from the order in which the game code of client 1784
stores the columns.

## Notes

- On client 1409 `in_game_action_hash` is `0x9013FF38`, which is none of the
  sheet's action names.
- The handler for the small option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `instancefield_tables.py`, the action hashes
  as hex.

## Open Questions

### unknown_00 and unknown_02

`unknown_00` is `0` on every client and `unknown_02` is `6`. Together they
have the shape of an instance field key as `instancefieldrank.bss` stores
it, mode `0` and type `6`. The sheet has no column for either.
