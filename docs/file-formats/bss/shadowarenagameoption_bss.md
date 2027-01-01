# `shadowarenagameoption.bss` Format

## Purpose

The Shadow Arena game settings: the lobby characters, the start weather,
the revival and exit times, the crosshair and lock-on ranges and the bot
game level. One record of single values. Clients 1226 to 1771 hold the real
settings. From client 1774 every value is `0` except the two send terms,
and the file is gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------------- | ----- | -------------- | --------- |
| 10     | 1358 and later | `shadowarenagameoption.bss` | 128   | 1 String Table | 4         |
| 9      | 1351 to 1355   | `shadowarenagameoption.bss` | 96    | 1 String Table | 4         |
| 8      | 1341 to 1348   | `shadowarenagameoption.bss` | 92    | 1 String Table | 4         |
| 7      | 1338 to 1340   | `shadowarenagameoption.bss` | 72    | 1 String Table | 4         |
| 6      | 1321 to 1335   | `shadowarenagameoption.bss` | 64    | 1 String Table | 4         |
| 5      | 1319           | `shadowarenagameoption.bss` | 58    | 1 String Table | 4         |
| 4      | 1309 to 1318   | `shadowarenagameoption.bss` | 54    | 1 String Table | 4         |
| 3      | 1256 to 1304   | `shadowarenagameoption.bss` | 46    | 1 String Table | 4         |
| 2      | 1239 to 1250   | `shadowarenagameoption.bss` | 30    | 1 String Table | 4         |
| 1      | 1226 to 1230   | `shadowarenagameoption.bss` | 22    | 1 String Table | 4         |

| Layout | File                        | Known         | Unknown      |
| ------ | --------------------------- | ------------- | ------------ |
| 10     | `shadowarenagameoption.bss` | 96 B (75.0%)  | 32 B (25.0%) |
| 9      | `shadowarenagameoption.bss` | 96 B (100.0%) | 0 B (0.0%)   |
| 8      | `shadowarenagameoption.bss` | 92 B (100.0%) | 0 B (0.0%)   |
| 7      | `shadowarenagameoption.bss` | 72 B (100.0%) | 0 B (0.0%)   |
| 6      | `shadowarenagameoption.bss` | 64 B (100.0%) | 0 B (0.0%)   |
| 5      | `shadowarenagameoption.bss` | 58 B (100.0%) | 0 B (0.0%)   |
| 4      | `shadowarenagameoption.bss` | 54 B (100.0%) | 0 B (0.0%)   |
| 3      | `shadowarenagameoption.bss` | 46 B (100.0%) | 0 B (0.0%)   |
| 2      | `shadowarenagameoption.bss` | 30 B (100.0%) | 0 B (0.0%)   |
| 1      | `shadowarenagameoption.bss` | 22 B (100.0%) | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result    | Checked against |
| ------ | --------- | --------------- |
| 3569   | No file   | `41bd6155c383`  |
| 3561   | No file   | `41bd6155c383`  |
| 3537   | No file   | `41bd6155c383`  |
| 3483   | No file   | `41bd6155c383`  |
| 3482   | No file   | `41bd6155c383`  |
| 3474   | No file   | `41bd6155c383`  |
| 3473   | No file   | `41bd6155c383`  |
| 3464   | No file   | `41bd6155c383`  |
| 3458   | No file   | `41bd6155c383`  |
| 3454   | No file   | `41bd6155c383`  |
| 3444   | No file   | `41bd6155c383`  |
| 3435   | No file   | `41bd6155c383`  |
| 3426   | No file   | `41bd6155c383`  |
| 3418   | No file   | `41bd6155c383`  |
| 3412   | No file   | `41bd6155c383`  |
| 3402   | No file   | `41bd6155c383`  |
| 3396   | No file   | `41bd6155c383`  |
| 3387   | No file   | `41bd6155c383`  |
| 3381   | No file   | `41bd6155c383`  |
| 3373   | No file   | `41bd6155c383`  |
| 3364   | No file   | `41bd6155c383`  |
| 3356   | No file   | `41bd6155c383`  |
| 3349   | No file   | `41bd6155c383`  |
| 3342   | No file   | `41bd6155c383`  |
| 3335   | No file   | `41bd6155c383`  |
| 3326   | No file   | `41bd6155c383`  |
| 3321   | No file   | `41bd6155c383`  |
| 3314   | No file   | `41bd6155c383`  |
| 3303   | No file   | `41bd6155c383`  |
| 3302   | No file   | `41bd6155c383`  |
| 3293   | No file   | `41bd6155c383`  |
| 3283   | No file   | `41bd6155c383`  |
| 3275   | No file   | `41bd6155c383`  |
| 3267   | No file   | `41bd6155c383`  |
| 3258   | No file   | `41bd6155c383`  |
| 3251   | No file   | `41bd6155c383`  |
| 3242   | No file   | `41bd6155c383`  |
| 3235   | No file   | `41bd6155c383`  |
| 3229   | No file   | `41bd6155c383`  |
| 3212   | No file   | `41bd6155c383`  |
| 3203   | No file   | `41bd6155c383`  |
| 3193   | No file   | `41bd6155c383`  |
| 3186   | No file   | `41bd6155c383`  |
| 3177   | No file   | `41bd6155c383`  |
| 3169   | No file   | `41bd6155c383`  |
| 3158   | No file   | `41bd6155c383`  |
| 3151   | No file   | `41bd6155c383`  |
| 3144   | No file   | `41bd6155c383`  |
| 3133   | No file   | `41bd6155c383`  |
| 3125   | No file   | `41bd6155c383`  |
| 3118   | No file   | `41bd6155c383`  |
| 3111   | No file   | `41bd6155c383`  |
| 3103   | No file   | `41bd6155c383`  |
| 3095   | No file   | `41bd6155c383`  |
| 3086   | No file   | `41bd6155c383`  |
| 3072   | No file   | `41bd6155c383`  |
| 3062   | No file   | `41bd6155c383`  |
| 3052   | No file   | `41bd6155c383`  |
| 3045   | No file   | `41bd6155c383`  |
| 3037   | No file   | `41bd6155c383`  |
| 3030   | No file   | `41bd6155c383`  |
| 3021   | No file   | `41bd6155c383`  |
| 3012   | No file   | `41bd6155c383`  |
| 3002   | No file   | `41bd6155c383`  |
| 2995   | No file   | `41bd6155c383`  |
| 2987   | No file   | `41bd6155c383`  |
| 2978   | No file   | `41bd6155c383`  |
| 2970   | No file   | `41bd6155c383`  |
| 2959   | No file   | `41bd6155c383`  |
| 2951   | No file   | `41bd6155c383`  |
| 2942   | No file   | `41bd6155c383`  |
| 2935   | No file   | `41bd6155c383`  |
| 2932   | No file   | `41bd6155c383`  |
| 2923   | No file   | `41bd6155c383`  |
| 2919   | No file   | `41bd6155c383`  |
| 2907   | No file   | `41bd6155c383`  |
| 2900   | No file   | `41bd6155c383`  |
| 2891   | No file   | `41bd6155c383`  |
| 2882   | No file   | `41bd6155c383`  |
| 2872   | No file   | `41bd6155c383`  |
| 2863   | No file   | `41bd6155c383`  |
| 2855   | No file   | `41bd6155c383`  |
| 2849   | No file   | `41bd6155c383`  |
| 2844   | No file   | `41bd6155c383`  |
| 2834   | No file   | `41bd6155c383`  |
| 2825   | No file   | `41bd6155c383`  |
| 2819   | No file   | `41bd6155c383`  |
| 2811   | No file   | `41bd6155c383`  |
| 2803   | No file   | `41bd6155c383`  |
| 2794   | No file   | `41bd6155c383`  |
| 2783   | No file   | `41bd6155c383`  |
| 2774   | No file   | `41bd6155c383`  |
| 2765   | No file   | `41bd6155c383`  |
| 2756   | No file   | `41bd6155c383`  |
| 2750   | No file   | `41bd6155c383`  |
| 2743   | No file   | `41bd6155c383`  |
| 2736   | No file   | `41bd6155c383`  |
| 2726   | No file   | `41bd6155c383`  |
| 2717   | No file   | `41bd6155c383`  |
| 2709   | No file   | `41bd6155c383`  |
| 2703   | No file   | `41bd6155c383`  |
| 2695   | No file   | `41bd6155c383`  |
| 2684   | No file   | `41bd6155c383`  |
| 2672   | No file   | `41bd6155c383`  |
| 2665   | No file   | `41bd6155c383`  |
| 2657   | No file   | `41bd6155c383`  |
| 2649   | No file   | `41bd6155c383`  |
| 2644   | No file   | `41bd6155c383`  |
| 2637   | No file   | `41bd6155c383`  |
| 2629   | No file   | `41bd6155c383`  |
| 2619   | No file   | `41bd6155c383`  |
| 2612   | No file   | `41bd6155c383`  |
| 2606   | No file   | `41bd6155c383`  |
| 2602   | No file   | `41bd6155c383`  |
| 2601   | No file   | `41bd6155c383`  |
| 2592   | No file   | `41bd6155c383`  |
| 2583   | No file   | `41bd6155c383`  |
| 2575   | No file   | `41bd6155c383`  |
| 2567   | No file   | `41bd6155c383`  |
| 2560   | No file   | `41bd6155c383`  |
| 2553   | No file   | `41bd6155c383`  |
| 2545   | No file   | `41bd6155c383`  |
| 2538   | Layout 10 | `41bd6155c383`  |
| 2529   | Layout 10 | `41bd6155c383`  |
| 2519   | Layout 10 | `41bd6155c383`  |
| 2513   | Layout 10 | `41bd6155c383`  |
| 2510   | Layout 10 | `41bd6155c383`  |
| 2507   | Layout 10 | `41bd6155c383`  |
| 2503   | Layout 10 | `41bd6155c383`  |
| 2498   | Layout 10 | `41bd6155c383`  |
| 2492   | Layout 10 | `41bd6155c383`  |
| 2487   | Layout 10 | `41bd6155c383`  |
| 2480   | Layout 10 | `41bd6155c383`  |
| 2474   | Layout 10 | `41bd6155c383`  |
| 2468   | Layout 10 | `41bd6155c383`  |
| 2460   | Layout 10 | `41bd6155c383`  |
| 2453   | Layout 10 | `41bd6155c383`  |
| 2444   | Layout 10 | `41bd6155c383`  |
| 2438   | Layout 10 | `41bd6155c383`  |
| 2434   | Layout 10 | `41bd6155c383`  |
| 2429   | Layout 10 | `41bd6155c383`  |
| 2421   | Layout 10 | `41bd6155c383`  |
| 2414   | Layout 10 | `41bd6155c383`  |
| 2407   | Layout 10 | `41bd6155c383`  |
| 2401   | Layout 10 | `41bd6155c383`  |
| 2397   | Layout 10 | `41bd6155c383`  |
| 2393   | Layout 10 | `41bd6155c383`  |
| 2384   | Layout 10 | `41bd6155c383`  |
| 2378   | Layout 10 | `41bd6155c383`  |
| 2372   | Layout 10 | `41bd6155c383`  |
| 2358   | Layout 10 | `41bd6155c383`  |
| 2352   | Layout 10 | `41bd6155c383`  |
| 2347   | Layout 10 | `41bd6155c383`  |
| 2343   | Layout 10 | `41bd6155c383`  |
| 2335   | Layout 10 | `41bd6155c383`  |
| 2327   | Layout 10 | `41bd6155c383`  |
| 2324   | Layout 10 | `41bd6155c383`  |
| 2319   | Layout 10 | `41bd6155c383`  |
| 2313   | Layout 10 | `41bd6155c383`  |
| 2308   | Layout 10 | `41bd6155c383`  |
| 2302   | Layout 10 | `41bd6155c383`  |
| 2295   | Layout 10 | `41bd6155c383`  |
| 2290   | Layout 10 | `41bd6155c383`  |
| 2284   | Layout 10 | `41bd6155c383`  |
| 2276   | Layout 10 | `41bd6155c383`  |
| 2269   | Layout 10 | `41bd6155c383`  |
| 2259   | Layout 10 | `41bd6155c383`  |
| 2250   | Layout 10 | `41bd6155c383`  |
| 2243   | Layout 10 | `41bd6155c383`  |
| 2235   | Layout 10 | `41bd6155c383`  |
| 2229   | Layout 10 | `41bd6155c383`  |
| 2224   | Layout 10 | `41bd6155c383`  |
| 2218   | Layout 10 | `41bd6155c383`  |
| 2215   | Layout 10 | `41bd6155c383`  |
| 2207   | Layout 10 | `41bd6155c383`  |
| 2203   | Layout 10 | `41bd6155c383`  |
| 2196   | Layout 10 | `41bd6155c383`  |
| 2192   | Layout 10 | `41bd6155c383`  |
| 2189   | Layout 10 | `41bd6155c383`  |
| 2183   | Layout 10 | `41bd6155c383`  |
| 2179   | Layout 10 | `41bd6155c383`  |
| 2171   | Layout 10 | `41bd6155c383`  |
| 2163   | Layout 10 | `41bd6155c383`  |
| 2156   | Layout 10 | `41bd6155c383`  |
| 2151   | Layout 10 | `41bd6155c383`  |
| 2147   | Layout 10 | `41bd6155c383`  |
| 2142   | Layout 10 | `41bd6155c383`  |
| 2138   | Layout 10 | `41bd6155c383`  |
| 2134   | Layout 10 | `41bd6155c383`  |
| 2130   | Layout 10 | `41bd6155c383`  |
| 2122   | Layout 10 | `41bd6155c383`  |
| 2107   | Layout 10 | `41bd6155c383`  |
| 2098   | Layout 10 | `41bd6155c383`  |
| 2089   | Layout 10 | `41bd6155c383`  |
| 2081   | Layout 10 | `41bd6155c383`  |
| 2073   | Layout 10 | `41bd6155c383`  |
| 2067   | Layout 10 | `41bd6155c383`  |
| 2063   | Layout 10 | `41bd6155c383`  |
| 2059   | Layout 10 | `41bd6155c383`  |
| 2052   | Layout 10 | `41bd6155c383`  |
| 2044   | Layout 10 | `41bd6155c383`  |
| 2039   | Layout 10 | `41bd6155c383`  |
| 2032   | Layout 10 | `41bd6155c383`  |
| 2025   | Layout 10 | `41bd6155c383`  |
| 2011   | Layout 10 | `41bd6155c383`  |
| 2005   | Layout 10 | `41bd6155c383`  |
| 2000   | Layout 10 | `41bd6155c383`  |
| 1996   | Layout 10 | `41bd6155c383`  |
| 1991   | Layout 10 | `41bd6155c383`  |
| 1985   | Layout 10 | `41bd6155c383`  |
| 1980   | Layout 10 | `41bd6155c383`  |
| 1969   | Layout 10 | `41bd6155c383`  |
| 1964   | Layout 10 | `41bd6155c383`  |
| 1958   | Layout 10 | `41bd6155c383`  |
| 1950   | Layout 10 | `41bd6155c383`  |
| 1945   | Layout 10 | `41bd6155c383`  |
| 1937   | Layout 10 | `41bd6155c383`  |
| 1933   | Layout 10 | `41bd6155c383`  |
| 1927   | Layout 10 | `41bd6155c383`  |
| 1921   | Layout 10 | `41bd6155c383`  |
| 1914   | Layout 10 | `41bd6155c383`  |
| 1908   | Layout 10 | `41bd6155c383`  |
| 1897   | Layout 10 | `41bd6155c383`  |
| 1892   | Layout 10 | `41bd6155c383`  |
| 1886   | Layout 10 | `41bd6155c383`  |
| 1881   | Layout 10 | `41bd6155c383`  |
| 1871   | Layout 10 | `41bd6155c383`  |
| 1866   | Layout 10 | `41bd6155c383`  |
| 1862   | Layout 10 | `41bd6155c383`  |
| 1854   | Layout 10 | `41bd6155c383`  |
| 1846   | Layout 10 | `41bd6155c383`  |
| 1838   | Layout 10 | `41bd6155c383`  |
| 1832   | Layout 10 | `41bd6155c383`  |
| 1826   | Layout 10 | `41bd6155c383`  |
| 1822   | Layout 10 | `41bd6155c383`  |
| 1818   | Layout 10 | `41bd6155c383`  |
| 1804   | Layout 10 | `41bd6155c383`  |
| 1794   | Layout 10 | `41bd6155c383`  |
| 1790   | Layout 10 | `41bd6155c383`  |
| 1784   | Layout 10 | `41bd6155c383`  |
| 1774   | Layout 10 | `41bd6155c383`  |
| 1771   | Layout 10 | `41bd6155c383`  |
| 1762   | Layout 10 | `41bd6155c383`  |
| 1759   | Layout 10 | `41bd6155c383`  |
| 1754   | Layout 10 | `41bd6155c383`  |
| 1749   | Layout 10 | `41bd6155c383`  |
| 1743   | Layout 10 | `41bd6155c383`  |
| 1737   | Layout 10 | `41bd6155c383`  |
| 1731   | Layout 10 | `41bd6155c383`  |
| 1725   | Layout 10 | `41bd6155c383`  |
| 1717   | Layout 10 | `41bd6155c383`  |
| 1710   | Layout 10 | `41bd6155c383`  |
| 1704   | Layout 10 | `41bd6155c383`  |
| 1698   | Layout 10 | `41bd6155c383`  |
| 1690   | Layout 10 | `41bd6155c383`  |
| 1685   | Layout 10 | `41bd6155c383`  |
| 1680   | Layout 10 | `41bd6155c383`  |
| 1674   | Layout 10 | `41bd6155c383`  |
| 1668   | Layout 10 | `41bd6155c383`  |
| 1659   | Layout 10 | `41bd6155c383`  |
| 1649   | Layout 10 | `41bd6155c383`  |
| 1642   | Layout 10 | `41bd6155c383`  |
| 1636   | Layout 10 | `41bd6155c383`  |
| 1628   | Layout 10 | `41bd6155c383`  |
| 1622   | Layout 10 | `41bd6155c383`  |
| 1614   | Layout 10 | `41bd6155c383`  |
| 1608   | Layout 10 | `41bd6155c383`  |
| 1602   | Layout 10 | `41bd6155c383`  |
| 1598   | Layout 10 | `41bd6155c383`  |
| 1594   | Layout 10 | `41bd6155c383`  |
| 1590   | Layout 10 | `41bd6155c383`  |
| 1587   | Layout 10 | `41bd6155c383`  |
| 1584   | Layout 10 | `41bd6155c383`  |
| 1579   | Layout 10 | `41bd6155c383`  |
| 1572   | Layout 10 | `41bd6155c383`  |
| 1565   | Layout 10 | `41bd6155c383`  |
| 1559   | Layout 10 | `41bd6155c383`  |
| 1554   | Layout 10 | `41bd6155c383`  |
| 1547   | Layout 10 | `41bd6155c383`  |
| 1537   | Layout 10 | `41bd6155c383`  |
| 1529   | Layout 10 | `41bd6155c383`  |
| 1524   | Layout 10 | `41bd6155c383`  |
| 1519   | Layout 10 | `41bd6155c383`  |
| 1509   | Layout 10 | `41bd6155c383`  |
| 1506   | Layout 10 | `41bd6155c383`  |
| 1504   | Layout 10 | `41bd6155c383`  |
| 1500   | Layout 10 | `41bd6155c383`  |
| 1493   | Layout 10 | `41bd6155c383`  |
| 1489   | Layout 10 | `41bd6155c383`  |
| 1485   | Layout 10 | `41bd6155c383`  |
| 1481   | Layout 10 | `41bd6155c383`  |
| 1474   | Layout 10 | `41bd6155c383`  |
| 1466   | Layout 10 | `41bd6155c383`  |
| 1462   | Layout 10 | `41bd6155c383`  |
| 1459   | Layout 10 | `41bd6155c383`  |
| 1453   | Layout 10 | `41bd6155c383`  |
| 1450   | Layout 10 | `41bd6155c383`  |
| 1445   | Layout 10 | `41bd6155c383`  |
| 1439   | Layout 10 | `41bd6155c383`  |
| 1433   | Layout 10 | `41bd6155c383`  |
| 1430   | Layout 10 | `41bd6155c383`  |
| 1426   | Layout 10 | `41bd6155c383`  |
| 1421   | Layout 10 | `41bd6155c383`  |
| 1417   | Layout 10 | `41bd6155c383`  |
| 1416   | Layout 10 | `41bd6155c383`  |
| 1409   | Layout 10 | `41bd6155c383`  |
| 1405   | Layout 10 | `41bd6155c383`  |
| 1401   | Layout 10 | `41bd6155c383`  |
| 1396   | Layout 10 | `41bd6155c383`  |
| 1391   | Layout 10 | `41bd6155c383`  |
| 1390   | Layout 10 | `41bd6155c383`  |
| 1386   | Layout 10 | `41bd6155c383`  |
| 1381   | Layout 10 | `41bd6155c383`  |
| 1379   | Layout 10 | `41bd6155c383`  |
| 1372   | Layout 10 | `41bd6155c383`  |
| 1366   | Layout 10 | `41bd6155c383`  |
| 1364   | Layout 10 | `41bd6155c383`  |
| 1363   | Layout 10 | `41bd6155c383`  |
| 1360   | Layout 10 | `41bd6155c383`  |
| 1358   | Layout 10 | `41bd6155c383`  |
| 1355   | Layout 9  | `41bd6155c383`  |
| 1351   | Layout 9  | `41bd6155c383`  |
| 1348   | Layout 8  | `41bd6155c383`  |
| 1346   | Layout 8  | `41bd6155c383`  |
| 1341   | Layout 8  | `41bd6155c383`  |
| 1340   | Layout 7  | `41bd6155c383`  |
| 1338   | Layout 7  | `41bd6155c383`  |
| 1335   | Layout 6  | `41bd6155c383`  |
| 1333   | Layout 6  | `41bd6155c383`  |
| 1329   | Layout 6  | `41bd6155c383`  |
| 1327   | Layout 6  | `41bd6155c383`  |
| 1324   | Layout 6  | `41bd6155c383`  |
| 1321   | Layout 6  | `41bd6155c383`  |
| 1319   | Layout 5  | `41bd6155c383`  |
| 1318   | Layout 4  | `41bd6155c383`  |
| 1316   | Layout 4  | `41bd6155c383`  |
| 1313   | Layout 4  | `41bd6155c383`  |
| 1311   | Layout 4  | `41bd6155c383`  |
| 1309   | Layout 4  | `41bd6155c383`  |
| 1304   | Layout 3  | `41bd6155c383`  |
| 1292   | Layout 3  | `41bd6155c383`  |
| 1286   | Layout 3  | `41bd6155c383`  |
| 1280   | Layout 3  | `41bd6155c383`  |
| 1276   | Layout 3  | `41bd6155c383`  |
| 1267   | Layout 3  | `41bd6155c383`  |
| 1261   | Layout 3  | `41bd6155c383`  |
| 1256   | Layout 3  | `41bd6155c383`  |
| 1250   | Layout 2  | `41bd6155c383`  |
| 1246   | Layout 2  | `41bd6155c383`  |
| 1239   | Layout 2  | `41bd6155c383`  |
| 1230   | Layout 1  | `41bd6155c383`  |
| 1226   | Layout 1  | `41bd6155c383`  |
| 1220   | No file   | `41bd6155c383`  |
| 1217   | No file   | `41bd6155c383`  |
| 1211   | No file   | `41bd6155c383`  |
| 1210   | No file   | `41bd6155c383`  |
| 1208   | No file   | `41bd6155c383`  |
| 1203   | No file   | `41bd6155c383`  |
| 1197   | No file   | `41bd6155c383`  |
| 1194   | No file   | `41bd6155c383`  |
| 1192   | No file   | `41bd6155c383`  |
| 1187   | No file   | `41bd6155c383`  |
| 1183   | No file   | `41bd6155c383`  |
| 1177   | No file   | `41bd6155c383`  |
| 1173   | No file   | `41bd6155c383`  |
| 1167   | No file   | `41bd6155c383`  |
| 1164   | No file   | `41bd6155c383`  |
| 1156   | No file   | `41bd6155c383`  |
| 1149   | No file   | `41bd6155c383`  |
| 1144   | No file   | `41bd6155c383`  |
| 1137   | No file   | `41bd6155c383`  |
| 1132   | No file   | `41bd6155c383`  |
| 1127   | No file   | `41bd6155c383`  |
| 1122   | No file   | `41bd6155c383`  |
| 1118   | No file   | `41bd6155c383`  |
| 1114   | No file   | `41bd6155c383`  |
| 1109   | No file   | `41bd6155c383`  |
| 1102   | No file   | `41bd6155c383`  |
| 1096   | No file   | `41bd6155c383`  |
| 1088   | No file   | `41bd6155c383`  |
| 1081   | No file   | `41bd6155c383`  |
| 1076   | No file   | `41bd6155c383`  |
| 1069   | No file   | `41bd6155c383`  |
| 1064   | No file   | `41bd6155c383`  |
| 1058   | No file   | `41bd6155c383`  |
| 1051   | No file   | `41bd6155c383`  |
| 1044   | No file   | `41bd6155c383`  |
| 1036   | No file   | `41bd6155c383`  |
| 1026   | No file   | `41bd6155c383`  |
| 1016   | No file   | `41bd6155c383`  |
| 1009   | No file   | `41bd6155c383`  |
| 1005   | No file   | `41bd6155c383`  |
| 1000   | No file   | `41bd6155c383`  |
| 998    | No file   | `41bd6155c383`  |
| 990    | No file   | `41bd6155c383`  |
| 979    | No file   | `41bd6155c383`  |
| 972    | No file   | `41bd6155c383`  |
| 963    | No file   | `41bd6155c383`  |
| 955    | No file   | `41bd6155c383`  |
| 946    | No file   | `41bd6155c383`  |
| 938    | No file   | `41bd6155c383`  |
| 927    | No file   | `41bd6155c383`  |
| 911    | No file   | `41bd6155c383`  |
| 904    | No file   | `41bd6155c383`  |
| 899    | No file   | `41bd6155c383`  |
| 894    | No file   | `41bd6155c383`  |
| 885    | No file   | `41bd6155c383`  |
| 879    | No file   | `41bd6155c383`  |
| 872    | No file   | `41bd6155c383`  |
| 864    | No file   | `41bd6155c383`  |
| 855    | No file   | `41bd6155c383`  |
| 853    | No file   | `41bd6155c383`  |
| 845    | No file   | `41bd6155c383`  |
| 837    | No file   | `41bd6155c383`  |
| 829    | No file   | `41bd6155c383`  |
| 822    | No file   | `41bd6155c383`  |
| 814    | No file   | `41bd6155c383`  |
| 805    | No file   | `41bd6155c383`  |
| 794    | No file   | `41bd6155c383`  |
| 787    | No file   | `41bd6155c383`  |
| 780    | No file   | `41bd6155c383`  |
| 771    | No file   | `41bd6155c383`  |
| 760    | No file   | `41bd6155c383`  |
| 748    | No file   | `41bd6155c383`  |
| 741    | No file   | `41bd6155c383`  |
| 736    | No file   | `41bd6155c383`  |
| 731    | No file   | `41bd6155c383`  |
| 723    | No file   | `41bd6155c383`  |
| 711    | No file   | `41bd6155c383`  |
| 707    | No file   | `41bd6155c383`  |
| 697    | No file   | `41bd6155c383`  |
| 689    | No file   | `41bd6155c383`  |
| 683    | No file   | `41bd6155c383`  |
| 678    | No file   | `41bd6155c383`  |
| 670    | No file   | `41bd6155c383`  |
| 661    | No file   | `41bd6155c383`  |
| 656    | No file   | `41bd6155c383`  |
| 652    | No file   | `41bd6155c383`  |
| 643    | No file   | `41bd6155c383`  |
| 637    | No file   | `41bd6155c383`  |
| 630    | No file   | `41bd6155c383`  |
| 627    | No file   | `41bd6155c383`  |
| 621    | No file   | `41bd6155c383`  |
| 617    | No file   | `41bd6155c383`  |
| 615    | No file   | `41bd6155c383`  |
| 606    | No file   | `41bd6155c383`  |
| 599    | No file   | `41bd6155c383`  |
| 592    | No file   | `41bd6155c383`  |
| 586    | No file   | `41bd6155c383`  |
| 577    | No file   | `41bd6155c383`  |
| 569    | No file   | `41bd6155c383`  |
| 561    | No file   | `41bd6155c383`  |
| 554    | No file   | `41bd6155c383`  |
| 542    | No file   | `41bd6155c383`  |
| 532    | No file   | `41bd6155c383`  |
| 531    | No file   | `41bd6155c383`  |
| 526    | No file   | `41bd6155c383`  |
| 521    | No file   | `41bd6155c383`  |
| 517    | No file   | `41bd6155c383`  |
| 510    | No file   | `41bd6155c383`  |
| 508    | No file   | `41bd6155c383`  |
| 504    | No file   | `41bd6155c383`  |
| 497    | No file   | `41bd6155c383`  |
| 491    | No file   | `41bd6155c383`  |
| 485    | No file   | `41bd6155c383`  |
| 478    | No file   | `41bd6155c383`  |
| 472    | No file   | `41bd6155c383`  |
| 466    | No file   | `41bd6155c383`  |
| 457    | No file   | `41bd6155c383`  |
| 452    | No file   | `41bd6155c383`  |
| 449    | No file   | `41bd6155c383`  |
| 435    | No file   | `41bd6155c383`  |

<!-- versions:end -->

## Companion Files

None. The handler names the lobby characters with LOC type 6 from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 10

The values in the notes are those of client 1771. Client 1784 holds `0` where
no second value is given.

### File Layout

| Offset              | Type         | Field                            | Notes                                                                              |
| ------------------- | ------------ | -------------------------------- | ---------------------------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic                            | ASCII `PABR`                                                                       |
| `+0x04`             | u16          | lobby_background_character_key   | `LobbyBackgroundCharacterKey`: `101`. A `characterstatic.dbss` key (`101` Warrior) |
| `+0x06`             | u16          | lobby_background_character_key_2 | `LobbyBackgroundCharacterKey2`: `101`                                              |
| `+0x08`             | u32          | base_item_point                  | `BaseItemPoint`: `10`                                                              |
| `+0x0C`             | u32          | start_weather_1                  | `StartWeather`: `3`. First number of the column's `3,2`                            |
| `+0x10`             | f32          | start_weather_2                  | `StartWeather`: `2`. Second number                                                 |
| `+0x14`             | i64          | revival_time                     | `RevivalTime`: `180`                                                               |
| `+0x1C`             | u32          | game_start_action_hash           | `GameStartAction`: `0x2FBB89AB`. `ascii_key_hash` of `WAIT_2`                      |
| `+0x20`             | u32          | revival_action_hash              | `RevivalAction`: `0x583E3BAB`. `ascii_key_hash` of `DIE_JUMP`                      |
| `+0x24`             | u32          | game_auto_exit_sec               | `GameAutoExitSec`: `600`                                                           |
| `+0x28`             | u32          | game_auto_exit_alert_sec         | `GameAutoExitAlerSec`: `540`                                                       |
| `+0x2C`             | f32          | cross_hair_range                 | `CrossHairRange`: `100`                                                            |
| `+0x30`             | f32          | lock_on_max_distance             | `LockOnMaxDistance`: `1000`                                                        |
| `+0x34`             | i64          | random_party_time_out            | `RandomPartyTimeOut`: `20`                                                         |
| `+0x3C`             | i64          | circle_hp_regen_time             | `CircleHPRegenTime`: `540`                                                         |
| `+0x44`             | u32          | circle_hp_regen_ratio            | `CircleHPRegenRatio`: `500000`. `1,000,000` = 100%                                 |
| `+0x48`             | f32          | pc_shadow_move_tr_send_term      | `PcShadowMoveTrSendTerm`: `0.8` (`0.2` on client 1784)                             |
| `+0x4C`             | f32          | pc_shadow_rotation_tr_send_term  | `PcShadowRotationTrSendTerm`: `0.2` (`0.1` on client 1784)                         |
| `+0x50`             | f32[8]       | unknown_50                       | `0, 0, 1.6, 0.4, 0.8, 0.2, 0.4, 0.1`. See Open Questions                           |
| `+0x70`             | u32          | bot_game_level_max               | `BotGameLevelMax`: `10`                                                            |
| `+0x74`             | String Table | string_table                     | See String Table                                                                   |
| `string_table+0x00` | u32          | table_start                      | Offset of the string table, where the values end                                   |
| `string_table+0x04` | u32          | zero                             | Always `0`                                                                         |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 9

No `unknown_50`.

### File Layout

| Offset              | Type         | Field                            | Notes                                            |
| ------------------- | ------------ | -------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                            | ASCII `PABR`                                     |
| `+0x04`             | u16          | lobby_background_character_key   |                                                  |
| `+0x06`             | u16          | lobby_background_character_key_2 |                                                  |
| `+0x08`             | u32          | base_item_point                  |                                                  |
| `+0x0C`             | u32          | start_weather_1                  |                                                  |
| `+0x10`             | f32          | start_weather_2                  |                                                  |
| `+0x14`             | i64          | revival_time                     |                                                  |
| `+0x1C`             | u32          | game_start_action_hash           |                                                  |
| `+0x20`             | u32          | revival_action_hash              |                                                  |
| `+0x24`             | u32          | game_auto_exit_sec               |                                                  |
| `+0x28`             | u32          | game_auto_exit_alert_sec         |                                                  |
| `+0x2C`             | f32          | cross_hair_range                 |                                                  |
| `+0x30`             | f32          | lock_on_max_distance             |                                                  |
| `+0x34`             | i64          | random_party_time_out            |                                                  |
| `+0x3C`             | i64          | circle_hp_regen_time             |                                                  |
| `+0x44`             | u32          | circle_hp_regen_ratio            |                                                  |
| `+0x48`             | f32          | pc_shadow_move_tr_send_term      |                                                  |
| `+0x4C`             | f32          | pc_shadow_rotation_tr_send_term  |                                                  |
| `+0x50`             | u32          | bot_game_level_max               |                                                  |
| `+0x54`             | String Table | string_table                     | See String Table                                 |
| `string_table+0x00` | u32          | table_start                      | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                             | Always `0`                                       |

## Layout 8

The values end at `pc_shadow_rotation_tr_send_term`.

### File Layout

| Offset              | Type         | Field                            | Notes                                            |
| ------------------- | ------------ | -------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                            | ASCII `PABR`                                     |
| `+0x04`             | u16          | lobby_background_character_key   |                                                  |
| `+0x06`             | u16          | lobby_background_character_key_2 |                                                  |
| `+0x08`             | u32          | base_item_point                  |                                                  |
| `+0x0C`             | u32          | start_weather_1                  |                                                  |
| `+0x10`             | f32          | start_weather_2                  |                                                  |
| `+0x14`             | i64          | revival_time                     |                                                  |
| `+0x1C`             | u32          | game_start_action_hash           |                                                  |
| `+0x20`             | u32          | revival_action_hash              |                                                  |
| `+0x24`             | u32          | game_auto_exit_sec               |                                                  |
| `+0x28`             | u32          | game_auto_exit_alert_sec         |                                                  |
| `+0x2C`             | f32          | cross_hair_range                 |                                                  |
| `+0x30`             | f32          | lock_on_max_distance             |                                                  |
| `+0x34`             | i64          | random_party_time_out            |                                                  |
| `+0x3C`             | i64          | circle_hp_regen_time             |                                                  |
| `+0x44`             | u32          | circle_hp_regen_ratio            |                                                  |
| `+0x48`             | f32          | pc_shadow_move_tr_send_term      |                                                  |
| `+0x4C`             | f32          | pc_shadow_rotation_tr_send_term  |                                                  |
| `+0x50`             | String Table | string_table                     | See String Table                                 |
| `string_table+0x00` | u32          | table_start                      | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                             | Always `0`                                       |

## Layout 7

The values end at `random_party_time_out`.

### File Layout

| Offset              | Type         | Field                            | Notes                                            |
| ------------------- | ------------ | -------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                            | ASCII `PABR`                                     |
| `+0x04`             | u16          | lobby_background_character_key   |                                                  |
| `+0x06`             | u16          | lobby_background_character_key_2 |                                                  |
| `+0x08`             | u32          | base_item_point                  |                                                  |
| `+0x0C`             | u32          | start_weather_1                  |                                                  |
| `+0x10`             | f32          | start_weather_2                  |                                                  |
| `+0x14`             | i64          | revival_time                     |                                                  |
| `+0x1C`             | u32          | game_start_action_hash           |                                                  |
| `+0x20`             | u32          | revival_action_hash              |                                                  |
| `+0x24`             | u32          | game_auto_exit_sec               |                                                  |
| `+0x28`             | u32          | game_auto_exit_alert_sec         |                                                  |
| `+0x2C`             | f32          | cross_hair_range                 |                                                  |
| `+0x30`             | f32          | lock_on_max_distance             |                                                  |
| `+0x34`             | i64          | random_party_time_out            |                                                  |
| `+0x3C`             | String Table | string_table                     | See String Table                                 |
| `string_table+0x00` | u32          | table_start                      | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                             | Always `0`                                       |

## Layout 6

The values end at `lock_on_max_distance`.

### File Layout

| Offset              | Type         | Field                            | Notes                                            |
| ------------------- | ------------ | -------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                            | ASCII `PABR`                                     |
| `+0x04`             | u16          | lobby_background_character_key   |                                                  |
| `+0x06`             | u16          | lobby_background_character_key_2 |                                                  |
| `+0x08`             | u32          | base_item_point                  |                                                  |
| `+0x0C`             | u32          | start_weather_1                  |                                                  |
| `+0x10`             | f32          | start_weather_2                  |                                                  |
| `+0x14`             | i64          | revival_time                     |                                                  |
| `+0x1C`             | u32          | game_start_action_hash           |                                                  |
| `+0x20`             | u32          | revival_action_hash              |                                                  |
| `+0x24`             | u32          | game_auto_exit_sec               |                                                  |
| `+0x28`             | u32          | game_auto_exit_alert_sec         |                                                  |
| `+0x2C`             | f32          | cross_hair_range                 |                                                  |
| `+0x30`             | f32          | lock_on_max_distance             |                                                  |
| `+0x34`             | String Table | string_table                     | See String Table                                 |
| `string_table+0x00` | u32          | table_start                      | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                             | Always `0`                                       |

## Layout 5

One lobby character, and the values end at `cross_hair_range`.

### File Layout

| Offset              | Type         | Field                          | Notes                                            |
| ------------------- | ------------ | ------------------------------ | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                          | ASCII `PABR`                                     |
| `+0x04`             | u16          | lobby_background_character_key |                                                  |
| `+0x06`             | u32          | base_item_point                |                                                  |
| `+0x0A`             | u32          | start_weather_1                |                                                  |
| `+0x0E`             | f32          | start_weather_2                |                                                  |
| `+0x12`             | i64          | revival_time                   |                                                  |
| `+0x1A`             | u32          | game_start_action_hash         |                                                  |
| `+0x1E`             | u32          | revival_action_hash            |                                                  |
| `+0x22`             | u32          | game_auto_exit_sec             |                                                  |
| `+0x26`             | u32          | game_auto_exit_alert_sec       |                                                  |
| `+0x2A`             | f32          | cross_hair_range               |                                                  |
| `+0x2E`             | String Table | string_table                   | See String Table                                 |
| `string_table+0x00` | u32          | table_start                    | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                           | Always `0`                                       |

## Layout 4

One lobby character, and the values end at `game_auto_exit_alert_sec`.

### File Layout

| Offset              | Type         | Field                          | Notes                                            |
| ------------------- | ------------ | ------------------------------ | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                          | ASCII `PABR`                                     |
| `+0x04`             | u16          | lobby_background_character_key |                                                  |
| `+0x06`             | u32          | base_item_point                |                                                  |
| `+0x0A`             | u32          | start_weather_1                |                                                  |
| `+0x0E`             | f32          | start_weather_2                |                                                  |
| `+0x12`             | i64          | revival_time                   |                                                  |
| `+0x1A`             | u32          | game_start_action_hash         |                                                  |
| `+0x1E`             | u32          | revival_action_hash            |                                                  |
| `+0x22`             | u32          | game_auto_exit_sec             |                                                  |
| `+0x26`             | u32          | game_auto_exit_alert_sec       |                                                  |
| `+0x2A`             | String Table | string_table                   | See String Table                                 |
| `string_table+0x00` | u32          | table_start                    | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                           | Always `0`                                       |

## Layout 3

One lobby character, and the values end at `revival_action_hash`.

### File Layout

| Offset              | Type         | Field                          | Notes                                            |
| ------------------- | ------------ | ------------------------------ | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                          | ASCII `PABR`                                     |
| `+0x04`             | u16          | lobby_background_character_key |                                                  |
| `+0x06`             | u32          | base_item_point                |                                                  |
| `+0x0A`             | u32          | start_weather_1                |                                                  |
| `+0x0E`             | f32          | start_weather_2                |                                                  |
| `+0x12`             | i64          | revival_time                   |                                                  |
| `+0x1A`             | u32          | game_start_action_hash         |                                                  |
| `+0x1E`             | u32          | revival_action_hash            |                                                  |
| `+0x22`             | String Table | string_table                   | See String Table                                 |
| `string_table+0x00` | u32          | table_start                    | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                           | Always `0`                                       |

## Layout 2

One lobby character, and the values end at `start_weather_2`.

### File Layout

| Offset              | Type         | Field                          | Notes                                            |
| ------------------- | ------------ | ------------------------------ | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                          | ASCII `PABR`                                     |
| `+0x04`             | u16          | lobby_background_character_key |                                                  |
| `+0x06`             | u32          | base_item_point                |                                                  |
| `+0x0A`             | u32          | start_weather_1                |                                                  |
| `+0x0E`             | f32          | start_weather_2                |                                                  |
| `+0x12`             | String Table | string_table                   | See String Table                                 |
| `string_table+0x00` | u32          | table_start                    | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                           | Always `0`                                       |

## Layout 1

One lobby character and `base_item_point`.

### File Layout

| Offset              | Type         | Field                          | Notes                                            |
| ------------------- | ------------ | ------------------------------ | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                          | ASCII `PABR`                                     |
| `+0x04`             | u16          | lobby_background_character_key |                                                  |
| `+0x06`             | u32          | base_item_point                |                                                  |
| `+0x0A`             | String Table | string_table                   | See String Table                                 |
| `string_table+0x00` | u32          | table_start                    | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                           | Always `0`                                       |

## Field Names

The names are the columns of the `BattleLoyaleOption_Table` sheet (that
spelling) of the version 1784 server datasheets. Checked in the game code of
client 1784: the sheet loader stores each column where the file reader
stores the field. The client 1784 file has no values to compare, but on
client 1771 every named field equals its column. The two hashes are
`ascii_key_hash` (lookup3 over the ASCII bytes, seed `0xC5EDE`) of `WAIT_2`
and `DIE_JUMP`, the sheet's `GameStartAction` and `RevivalAction`.

The sheet spells one column `GameAutoExitAlerSec`. The file does not store
its other columns, such as `GameTime`, `MaxUser` and `TombCharacterKey`.

## Notes

- `lobby_background_character_key` and `lobby_background_character_key_2`
  are equal on every client.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/shadowarena_tables.py`.
- `PcShadowMoveTrVerifyTerm` and `PcShadowRotationTrVerifyTerm` hold the
  same `0.8` and `0.2` in the sheet as the two send terms. The game code of
  client 1784 stores the send terms at the place the file fills.

## Open Questions

### Eight Send Term Values

`unknown_50` is four pairs of f32, `0, 0`, `1.6, 0.4`, `0.8, 0.2` and
`0.4, 0.1` on clients 1358 to 1771: `pc_shadow_move_tr_send_term` and
`pc_shadow_rotation_tr_send_term` times `0`, `2`, `1` and `0.5`. No sheet
column holds them, so they look computed from the two terms. What selects
one of the four pairs is unknown.
