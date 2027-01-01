# `sa_characterfilepath.bss` Format

## Purpose

The hero list of Shadow Arena: per class type its difficulty, weapon and
attack texts, and the texture paths of its slot, lobby, result, skin,
compass and stats images. Clients 2243 to 2923 ship the file with no rows,
and it is gone from client 2932.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records        | Row bytes |
| ------ | -------------- | -------------------------- | ----- | -------------- | --------- |
| 11     | 1506 and later | `sa_characterfilepath.bss` | 20    | 1 String Table | 4         |
| 10     | 1504           | `sa_characterfilepath.bss` | 4,363 | 20 Row         | 59        |
| 9      | 1500           | `sa_characterfilepath.bss` | 4,238 | 20 Row         | 55        |
| 8      | 1459 to 1493   | `sa_characterfilepath.bss` | 4,158 | 20 Row         | 51        |
| 7      | 1426 to 1453   | `sa_characterfilepath.bss` | 4,078 | 20 Row         | 47        |
| 6      | 1386 to 1421   | `sa_characterfilepath.bss` | 3,998 | 20 Row         | 43        |
| 5      | 1366 to 1381   | `sa_characterfilepath.bss` | 3,649 | 20 Row         | 27        |
| 4      | 1363 to 1364   | `sa_characterfilepath.bss` | 3,609 | 20 Row         | 25        |
| 3      | 1358 to 1360   | `sa_characterfilepath.bss` | 3,493 | 20 Row         | 21        |
| 2      | 1348 to 1355   | `sa_characterfilepath.bss` | 2,844 | 20 Row         | 17        |
| 1      | 1346           | `sa_characterfilepath.bss` | 2,764 | 20 Row         | 13        |

| Layout | File                       | Known            | Unknown    |
| ------ | -------------------------- | ---------------- | ---------- |
| 11     | `sa_characterfilepath.bss` | 20 B (100.0%)    | 0 B (0.0%) |
| 10     | `sa_characterfilepath.bss` | 4,363 B (100.0%) | 0 B (0.0%) |
| 9      | `sa_characterfilepath.bss` | 4,238 B (100.0%) | 0 B (0.0%) |
| 8      | `sa_characterfilepath.bss` | 4,158 B (100.0%) | 0 B (0.0%) |
| 7      | `sa_characterfilepath.bss` | 4,078 B (100.0%) | 0 B (0.0%) |
| 6      | `sa_characterfilepath.bss` | 3,998 B (100.0%) | 0 B (0.0%) |
| 5      | `sa_characterfilepath.bss` | 3,649 B (100.0%) | 0 B (0.0%) |
| 4      | `sa_characterfilepath.bss` | 3,609 B (100.0%) | 0 B (0.0%) |
| 3      | `sa_characterfilepath.bss` | 3,493 B (100.0%) | 0 B (0.0%) |
| 2      | `sa_characterfilepath.bss` | 2,844 B (100.0%) | 0 B (0.0%) |
| 1      | `sa_characterfilepath.bss` | 2,764 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result    | Checked against |
| ------ | --------- | --------------- |
| 3569   | No file   | `567092ad89cd`  |
| 3561   | No file   | `567092ad89cd`  |
| 3537   | No file   | `567092ad89cd`  |
| 3483   | No file   | `567092ad89cd`  |
| 3482   | No file   | `567092ad89cd`  |
| 3474   | No file   | `567092ad89cd`  |
| 3473   | No file   | `567092ad89cd`  |
| 3464   | No file   | `567092ad89cd`  |
| 3458   | No file   | `567092ad89cd`  |
| 3454   | No file   | `567092ad89cd`  |
| 3444   | No file   | `567092ad89cd`  |
| 3435   | No file   | `567092ad89cd`  |
| 3426   | No file   | `567092ad89cd`  |
| 3418   | No file   | `567092ad89cd`  |
| 3412   | No file   | `567092ad89cd`  |
| 3402   | No file   | `567092ad89cd`  |
| 3396   | No file   | `567092ad89cd`  |
| 3387   | No file   | `567092ad89cd`  |
| 3381   | No file   | `567092ad89cd`  |
| 3373   | No file   | `567092ad89cd`  |
| 3364   | No file   | `567092ad89cd`  |
| 3356   | No file   | `567092ad89cd`  |
| 3349   | No file   | `567092ad89cd`  |
| 3342   | No file   | `567092ad89cd`  |
| 3335   | No file   | `567092ad89cd`  |
| 3326   | No file   | `567092ad89cd`  |
| 3321   | No file   | `567092ad89cd`  |
| 3314   | No file   | `567092ad89cd`  |
| 3303   | No file   | `567092ad89cd`  |
| 3302   | No file   | `567092ad89cd`  |
| 3293   | No file   | `567092ad89cd`  |
| 3283   | No file   | `567092ad89cd`  |
| 3275   | No file   | `567092ad89cd`  |
| 3267   | No file   | `567092ad89cd`  |
| 3258   | No file   | `567092ad89cd`  |
| 3251   | No file   | `567092ad89cd`  |
| 3242   | No file   | `567092ad89cd`  |
| 3235   | No file   | `567092ad89cd`  |
| 3229   | No file   | `567092ad89cd`  |
| 3212   | No file   | `567092ad89cd`  |
| 3203   | No file   | `567092ad89cd`  |
| 3193   | No file   | `567092ad89cd`  |
| 3186   | No file   | `567092ad89cd`  |
| 3177   | No file   | `567092ad89cd`  |
| 3169   | No file   | `567092ad89cd`  |
| 3158   | No file   | `567092ad89cd`  |
| 3151   | No file   | `567092ad89cd`  |
| 3144   | No file   | `567092ad89cd`  |
| 3133   | No file   | `567092ad89cd`  |
| 3125   | No file   | `567092ad89cd`  |
| 3118   | No file   | `567092ad89cd`  |
| 3111   | No file   | `567092ad89cd`  |
| 3103   | No file   | `567092ad89cd`  |
| 3095   | No file   | `567092ad89cd`  |
| 3086   | No file   | `567092ad89cd`  |
| 3072   | No file   | `567092ad89cd`  |
| 3062   | No file   | `567092ad89cd`  |
| 3052   | No file   | `567092ad89cd`  |
| 3045   | No file   | `567092ad89cd`  |
| 3037   | No file   | `567092ad89cd`  |
| 3030   | No file   | `567092ad89cd`  |
| 3021   | No file   | `567092ad89cd`  |
| 3012   | No file   | `567092ad89cd`  |
| 3002   | No file   | `567092ad89cd`  |
| 2995   | No file   | `567092ad89cd`  |
| 2987   | No file   | `567092ad89cd`  |
| 2978   | No file   | `567092ad89cd`  |
| 2970   | No file   | `567092ad89cd`  |
| 2959   | No file   | `567092ad89cd`  |
| 2951   | No file   | `567092ad89cd`  |
| 2942   | No file   | `567092ad89cd`  |
| 2935   | No file   | `567092ad89cd`  |
| 2932   | No file   | `567092ad89cd`  |
| 2923   | Layout 11 | `567092ad89cd`  |
| 2919   | Layout 11 | `567092ad89cd`  |
| 2907   | Layout 11 | `567092ad89cd`  |
| 2900   | Layout 11 | `567092ad89cd`  |
| 2891   | Layout 11 | `567092ad89cd`  |
| 2882   | Layout 11 | `567092ad89cd`  |
| 2872   | Layout 11 | `567092ad89cd`  |
| 2863   | Layout 11 | `567092ad89cd`  |
| 2855   | Layout 11 | `567092ad89cd`  |
| 2849   | Layout 11 | `567092ad89cd`  |
| 2844   | Layout 11 | `567092ad89cd`  |
| 2834   | Layout 11 | `567092ad89cd`  |
| 2825   | Layout 11 | `567092ad89cd`  |
| 2819   | Layout 11 | `567092ad89cd`  |
| 2811   | Layout 11 | `567092ad89cd`  |
| 2803   | Layout 11 | `567092ad89cd`  |
| 2794   | Layout 11 | `567092ad89cd`  |
| 2783   | Layout 11 | `567092ad89cd`  |
| 2774   | Layout 11 | `567092ad89cd`  |
| 2765   | Layout 11 | `567092ad89cd`  |
| 2756   | Layout 11 | `567092ad89cd`  |
| 2750   | Layout 11 | `567092ad89cd`  |
| 2743   | Layout 11 | `567092ad89cd`  |
| 2736   | Layout 11 | `567092ad89cd`  |
| 2726   | Layout 11 | `567092ad89cd`  |
| 2717   | Layout 11 | `567092ad89cd`  |
| 2709   | Layout 11 | `567092ad89cd`  |
| 2703   | Layout 11 | `567092ad89cd`  |
| 2695   | Layout 11 | `567092ad89cd`  |
| 2684   | Layout 11 | `567092ad89cd`  |
| 2672   | Layout 11 | `567092ad89cd`  |
| 2665   | Layout 11 | `567092ad89cd`  |
| 2657   | Layout 11 | `567092ad89cd`  |
| 2649   | Layout 11 | `567092ad89cd`  |
| 2644   | Layout 11 | `567092ad89cd`  |
| 2637   | Layout 11 | `567092ad89cd`  |
| 2629   | Layout 11 | `567092ad89cd`  |
| 2619   | Layout 11 | `567092ad89cd`  |
| 2612   | Layout 11 | `567092ad89cd`  |
| 2606   | Layout 11 | `567092ad89cd`  |
| 2602   | Layout 11 | `567092ad89cd`  |
| 2601   | Layout 11 | `567092ad89cd`  |
| 2592   | Layout 11 | `567092ad89cd`  |
| 2583   | Layout 11 | `567092ad89cd`  |
| 2575   | Layout 11 | `567092ad89cd`  |
| 2567   | Layout 11 | `567092ad89cd`  |
| 2560   | Layout 11 | `567092ad89cd`  |
| 2553   | Layout 11 | `567092ad89cd`  |
| 2545   | Layout 11 | `567092ad89cd`  |
| 2538   | Layout 11 | `567092ad89cd`  |
| 2529   | Layout 11 | `567092ad89cd`  |
| 2519   | Layout 11 | `567092ad89cd`  |
| 2513   | Layout 11 | `567092ad89cd`  |
| 2510   | Layout 11 | `567092ad89cd`  |
| 2507   | Layout 11 | `567092ad89cd`  |
| 2503   | Layout 11 | `567092ad89cd`  |
| 2498   | Layout 11 | `567092ad89cd`  |
| 2492   | Layout 11 | `567092ad89cd`  |
| 2487   | Layout 11 | `567092ad89cd`  |
| 2480   | Layout 11 | `567092ad89cd`  |
| 2474   | Layout 11 | `567092ad89cd`  |
| 2468   | Layout 11 | `567092ad89cd`  |
| 2460   | Layout 11 | `567092ad89cd`  |
| 2453   | Layout 11 | `567092ad89cd`  |
| 2444   | Layout 11 | `567092ad89cd`  |
| 2438   | Layout 11 | `567092ad89cd`  |
| 2434   | Layout 11 | `567092ad89cd`  |
| 2429   | Layout 11 | `567092ad89cd`  |
| 2421   | Layout 11 | `567092ad89cd`  |
| 2414   | Layout 11 | `567092ad89cd`  |
| 2407   | Layout 11 | `567092ad89cd`  |
| 2401   | Layout 11 | `567092ad89cd`  |
| 2397   | Layout 11 | `567092ad89cd`  |
| 2393   | Layout 11 | `567092ad89cd`  |
| 2384   | Layout 11 | `567092ad89cd`  |
| 2378   | Layout 11 | `567092ad89cd`  |
| 2372   | Layout 11 | `567092ad89cd`  |
| 2358   | Layout 11 | `567092ad89cd`  |
| 2352   | Layout 11 | `567092ad89cd`  |
| 2347   | Layout 11 | `567092ad89cd`  |
| 2343   | Layout 11 | `567092ad89cd`  |
| 2335   | Layout 11 | `567092ad89cd`  |
| 2327   | Layout 11 | `567092ad89cd`  |
| 2324   | Layout 11 | `567092ad89cd`  |
| 2319   | Layout 11 | `567092ad89cd`  |
| 2313   | Layout 11 | `567092ad89cd`  |
| 2308   | Layout 11 | `567092ad89cd`  |
| 2302   | Layout 11 | `567092ad89cd`  |
| 2295   | Layout 11 | `567092ad89cd`  |
| 2290   | Layout 11 | `567092ad89cd`  |
| 2284   | Layout 11 | `567092ad89cd`  |
| 2276   | Layout 11 | `567092ad89cd`  |
| 2269   | Layout 11 | `567092ad89cd`  |
| 2259   | Layout 11 | `567092ad89cd`  |
| 2250   | Layout 11 | `567092ad89cd`  |
| 2243   | Layout 11 | `567092ad89cd`  |
| 2235   | Layout 11 | `567092ad89cd`  |
| 2229   | Layout 11 | `567092ad89cd`  |
| 2224   | Layout 11 | `567092ad89cd`  |
| 2218   | Layout 11 | `567092ad89cd`  |
| 2215   | Layout 11 | `567092ad89cd`  |
| 2207   | Layout 11 | `567092ad89cd`  |
| 2203   | Layout 11 | `567092ad89cd`  |
| 2196   | Layout 11 | `567092ad89cd`  |
| 2192   | Layout 11 | `567092ad89cd`  |
| 2189   | Layout 11 | `567092ad89cd`  |
| 2183   | Layout 11 | `567092ad89cd`  |
| 2179   | Layout 11 | `567092ad89cd`  |
| 2171   | Layout 11 | `567092ad89cd`  |
| 2163   | Layout 11 | `567092ad89cd`  |
| 2156   | Layout 11 | `567092ad89cd`  |
| 2151   | Layout 11 | `567092ad89cd`  |
| 2147   | Layout 11 | `567092ad89cd`  |
| 2142   | Layout 11 | `567092ad89cd`  |
| 2138   | Layout 11 | `567092ad89cd`  |
| 2134   | Layout 11 | `567092ad89cd`  |
| 2130   | Layout 11 | `567092ad89cd`  |
| 2122   | Layout 11 | `567092ad89cd`  |
| 2107   | Layout 11 | `567092ad89cd`  |
| 2098   | Layout 11 | `567092ad89cd`  |
| 2089   | Layout 11 | `567092ad89cd`  |
| 2081   | Layout 11 | `567092ad89cd`  |
| 2073   | Layout 11 | `567092ad89cd`  |
| 2067   | Layout 11 | `567092ad89cd`  |
| 2063   | Layout 11 | `567092ad89cd`  |
| 2059   | Layout 11 | `567092ad89cd`  |
| 2052   | Layout 11 | `567092ad89cd`  |
| 2044   | Layout 11 | `567092ad89cd`  |
| 2039   | Layout 11 | `567092ad89cd`  |
| 2032   | Layout 11 | `567092ad89cd`  |
| 2025   | Layout 11 | `567092ad89cd`  |
| 2011   | Layout 11 | `567092ad89cd`  |
| 2005   | Layout 11 | `567092ad89cd`  |
| 2000   | Layout 11 | `567092ad89cd`  |
| 1996   | Layout 11 | `567092ad89cd`  |
| 1991   | Layout 11 | `567092ad89cd`  |
| 1985   | Layout 11 | `567092ad89cd`  |
| 1980   | Layout 11 | `567092ad89cd`  |
| 1969   | Layout 11 | `567092ad89cd`  |
| 1964   | Layout 11 | `567092ad89cd`  |
| 1958   | Layout 11 | `567092ad89cd`  |
| 1950   | Layout 11 | `567092ad89cd`  |
| 1945   | Layout 11 | `567092ad89cd`  |
| 1937   | Layout 11 | `567092ad89cd`  |
| 1933   | Layout 11 | `567092ad89cd`  |
| 1927   | Layout 11 | `567092ad89cd`  |
| 1921   | Layout 11 | `567092ad89cd`  |
| 1914   | Layout 11 | `567092ad89cd`  |
| 1908   | Layout 11 | `567092ad89cd`  |
| 1897   | Layout 11 | `567092ad89cd`  |
| 1892   | Layout 11 | `567092ad89cd`  |
| 1886   | Layout 11 | `567092ad89cd`  |
| 1881   | Layout 11 | `567092ad89cd`  |
| 1871   | Layout 11 | `567092ad89cd`  |
| 1866   | Layout 11 | `567092ad89cd`  |
| 1862   | Layout 11 | `567092ad89cd`  |
| 1854   | Layout 11 | `567092ad89cd`  |
| 1846   | Layout 11 | `567092ad89cd`  |
| 1838   | Layout 11 | `567092ad89cd`  |
| 1832   | Layout 11 | `567092ad89cd`  |
| 1826   | Layout 11 | `567092ad89cd`  |
| 1822   | Layout 11 | `567092ad89cd`  |
| 1818   | Layout 11 | `567092ad89cd`  |
| 1804   | Layout 11 | `567092ad89cd`  |
| 1794   | Layout 11 | `567092ad89cd`  |
| 1790   | Layout 11 | `567092ad89cd`  |
| 1784   | Layout 11 | `567092ad89cd`  |
| 1774   | Layout 11 | `567092ad89cd`  |
| 1771   | Layout 11 | `567092ad89cd`  |
| 1762   | Layout 11 | `567092ad89cd`  |
| 1759   | Layout 11 | `567092ad89cd`  |
| 1754   | Layout 11 | `567092ad89cd`  |
| 1749   | Layout 11 | `567092ad89cd`  |
| 1743   | Layout 11 | `567092ad89cd`  |
| 1737   | Layout 11 | `567092ad89cd`  |
| 1731   | Layout 11 | `567092ad89cd`  |
| 1725   | Layout 11 | `567092ad89cd`  |
| 1717   | Layout 11 | `567092ad89cd`  |
| 1710   | Layout 11 | `567092ad89cd`  |
| 1704   | Layout 11 | `567092ad89cd`  |
| 1698   | Layout 11 | `567092ad89cd`  |
| 1690   | Layout 11 | `567092ad89cd`  |
| 1685   | Layout 11 | `567092ad89cd`  |
| 1680   | Layout 11 | `567092ad89cd`  |
| 1674   | Layout 11 | `567092ad89cd`  |
| 1668   | Layout 11 | `567092ad89cd`  |
| 1659   | Layout 11 | `567092ad89cd`  |
| 1649   | Layout 11 | `567092ad89cd`  |
| 1642   | Layout 11 | `567092ad89cd`  |
| 1636   | Layout 11 | `567092ad89cd`  |
| 1628   | Layout 11 | `567092ad89cd`  |
| 1622   | Layout 11 | `567092ad89cd`  |
| 1614   | Layout 11 | `567092ad89cd`  |
| 1608   | Layout 11 | `567092ad89cd`  |
| 1602   | Layout 11 | `567092ad89cd`  |
| 1598   | Layout 11 | `567092ad89cd`  |
| 1594   | Layout 11 | `567092ad89cd`  |
| 1590   | Layout 11 | `567092ad89cd`  |
| 1587   | Layout 11 | `567092ad89cd`  |
| 1584   | Layout 11 | `567092ad89cd`  |
| 1579   | Layout 11 | `567092ad89cd`  |
| 1572   | Layout 11 | `567092ad89cd`  |
| 1565   | Layout 11 | `567092ad89cd`  |
| 1559   | Layout 11 | `567092ad89cd`  |
| 1554   | Layout 11 | `567092ad89cd`  |
| 1547   | Layout 11 | `567092ad89cd`  |
| 1537   | Layout 11 | `567092ad89cd`  |
| 1529   | Layout 11 | `567092ad89cd`  |
| 1524   | Layout 11 | `567092ad89cd`  |
| 1519   | Layout 11 | `567092ad89cd`  |
| 1509   | Layout 11 | `567092ad89cd`  |
| 1506   | Layout 11 | `567092ad89cd`  |
| 1504   | Layout 10 | `567092ad89cd`  |
| 1500   | Layout 9  | `567092ad89cd`  |
| 1493   | Layout 8  | `567092ad89cd`  |
| 1489   | Layout 8  | `567092ad89cd`  |
| 1485   | Layout 8  | `567092ad89cd`  |
| 1481   | Layout 8  | `567092ad89cd`  |
| 1474   | Layout 8  | `567092ad89cd`  |
| 1466   | Layout 8  | `567092ad89cd`  |
| 1462   | Layout 8  | `567092ad89cd`  |
| 1459   | Layout 8  | `567092ad89cd`  |
| 1453   | Layout 7  | `567092ad89cd`  |
| 1450   | Layout 7  | `567092ad89cd`  |
| 1445   | Layout 7  | `567092ad89cd`  |
| 1439   | Layout 7  | `567092ad89cd`  |
| 1433   | Layout 7  | `567092ad89cd`  |
| 1430   | Layout 7  | `567092ad89cd`  |
| 1426   | Layout 7  | `567092ad89cd`  |
| 1421   | Layout 6  | `567092ad89cd`  |
| 1417   | Layout 6  | `567092ad89cd`  |
| 1416   | Layout 6  | `567092ad89cd`  |
| 1409   | Layout 6  | `567092ad89cd`  |
| 1405   | Layout 6  | `567092ad89cd`  |
| 1401   | Layout 6  | `567092ad89cd`  |
| 1396   | Layout 6  | `567092ad89cd`  |
| 1391   | Layout 6  | `567092ad89cd`  |
| 1390   | Layout 6  | `567092ad89cd`  |
| 1386   | Layout 6  | `567092ad89cd`  |
| 1381   | Layout 5  | `567092ad89cd`  |
| 1379   | Layout 5  | `567092ad89cd`  |
| 1372   | Layout 5  | `567092ad89cd`  |
| 1366   | Layout 5  | `567092ad89cd`  |
| 1364   | Layout 4  | `567092ad89cd`  |
| 1363   | Layout 4  | `567092ad89cd`  |
| 1360   | Layout 3  | `567092ad89cd`  |
| 1358   | Layout 3  | `567092ad89cd`  |
| 1355   | Layout 2  | `567092ad89cd`  |
| 1351   | Layout 2  | `567092ad89cd`  |
| 1348   | Layout 2  | `567092ad89cd`  |
| 1346   | Layout 1  | `567092ad89cd`  |
| 1341   | No file   | `567092ad89cd`  |
| 1340   | No file   | `567092ad89cd`  |
| 1338   | No file   | `567092ad89cd`  |
| 1335   | No file   | `567092ad89cd`  |
| 1333   | No file   | `567092ad89cd`  |
| 1329   | No file   | `567092ad89cd`  |
| 1327   | No file   | `567092ad89cd`  |
| 1324   | No file   | `567092ad89cd`  |
| 1321   | No file   | `567092ad89cd`  |
| 1319   | No file   | `567092ad89cd`  |
| 1318   | No file   | `567092ad89cd`  |
| 1316   | No file   | `567092ad89cd`  |
| 1313   | No file   | `567092ad89cd`  |
| 1311   | No file   | `567092ad89cd`  |
| 1309   | No file   | `567092ad89cd`  |
| 1304   | No file   | `567092ad89cd`  |
| 1292   | No file   | `567092ad89cd`  |
| 1286   | No file   | `567092ad89cd`  |
| 1280   | No file   | `567092ad89cd`  |
| 1276   | No file   | `567092ad89cd`  |
| 1267   | No file   | `567092ad89cd`  |
| 1261   | No file   | `567092ad89cd`  |
| 1256   | No file   | `567092ad89cd`  |
| 1250   | No file   | `567092ad89cd`  |
| 1246   | No file   | `567092ad89cd`  |
| 1239   | No file   | `567092ad89cd`  |
| 1230   | No file   | `567092ad89cd`  |
| 1226   | No file   | `567092ad89cd`  |
| 1220   | No file   | `567092ad89cd`  |
| 1217   | No file   | `567092ad89cd`  |
| 1211   | No file   | `567092ad89cd`  |
| 1210   | No file   | `567092ad89cd`  |
| 1208   | No file   | `567092ad89cd`  |
| 1203   | No file   | `567092ad89cd`  |
| 1197   | No file   | `567092ad89cd`  |
| 1194   | No file   | `567092ad89cd`  |
| 1192   | No file   | `567092ad89cd`  |
| 1187   | No file   | `567092ad89cd`  |
| 1183   | No file   | `567092ad89cd`  |
| 1177   | No file   | `567092ad89cd`  |
| 1173   | No file   | `567092ad89cd`  |
| 1167   | No file   | `567092ad89cd`  |
| 1164   | No file   | `567092ad89cd`  |
| 1156   | No file   | `567092ad89cd`  |
| 1149   | No file   | `567092ad89cd`  |
| 1144   | No file   | `567092ad89cd`  |
| 1137   | No file   | `567092ad89cd`  |
| 1132   | No file   | `567092ad89cd`  |
| 1127   | No file   | `567092ad89cd`  |
| 1122   | No file   | `567092ad89cd`  |
| 1118   | No file   | `567092ad89cd`  |
| 1114   | No file   | `567092ad89cd`  |
| 1109   | No file   | `567092ad89cd`  |
| 1102   | No file   | `567092ad89cd`  |
| 1096   | No file   | `567092ad89cd`  |
| 1088   | No file   | `567092ad89cd`  |
| 1081   | No file   | `567092ad89cd`  |
| 1076   | No file   | `567092ad89cd`  |
| 1069   | No file   | `567092ad89cd`  |
| 1064   | No file   | `567092ad89cd`  |
| 1058   | No file   | `567092ad89cd`  |
| 1051   | No file   | `567092ad89cd`  |
| 1044   | No file   | `567092ad89cd`  |
| 1036   | No file   | `567092ad89cd`  |
| 1026   | No file   | `567092ad89cd`  |
| 1016   | No file   | `567092ad89cd`  |
| 1009   | No file   | `567092ad89cd`  |
| 1005   | No file   | `567092ad89cd`  |
| 1000   | No file   | `567092ad89cd`  |
| 998    | No file   | `567092ad89cd`  |
| 990    | No file   | `567092ad89cd`  |
| 979    | No file   | `567092ad89cd`  |
| 972    | No file   | `567092ad89cd`  |
| 963    | No file   | `567092ad89cd`  |
| 955    | No file   | `567092ad89cd`  |
| 946    | No file   | `567092ad89cd`  |
| 938    | No file   | `567092ad89cd`  |
| 927    | No file   | `567092ad89cd`  |
| 911    | No file   | `567092ad89cd`  |
| 904    | No file   | `567092ad89cd`  |
| 899    | No file   | `567092ad89cd`  |
| 894    | No file   | `567092ad89cd`  |
| 885    | No file   | `567092ad89cd`  |
| 879    | No file   | `567092ad89cd`  |
| 872    | No file   | `567092ad89cd`  |
| 864    | No file   | `567092ad89cd`  |
| 855    | No file   | `567092ad89cd`  |
| 853    | No file   | `567092ad89cd`  |
| 845    | No file   | `567092ad89cd`  |
| 837    | No file   | `567092ad89cd`  |
| 829    | No file   | `567092ad89cd`  |
| 822    | No file   | `567092ad89cd`  |
| 814    | No file   | `567092ad89cd`  |
| 805    | No file   | `567092ad89cd`  |
| 794    | No file   | `567092ad89cd`  |
| 787    | No file   | `567092ad89cd`  |
| 780    | No file   | `567092ad89cd`  |
| 771    | No file   | `567092ad89cd`  |
| 760    | No file   | `567092ad89cd`  |
| 748    | No file   | `567092ad89cd`  |
| 741    | No file   | `567092ad89cd`  |
| 736    | No file   | `567092ad89cd`  |
| 731    | No file   | `567092ad89cd`  |
| 723    | No file   | `567092ad89cd`  |
| 711    | No file   | `567092ad89cd`  |
| 707    | No file   | `567092ad89cd`  |
| 697    | No file   | `567092ad89cd`  |
| 689    | No file   | `567092ad89cd`  |
| 683    | No file   | `567092ad89cd`  |
| 678    | No file   | `567092ad89cd`  |
| 670    | No file   | `567092ad89cd`  |
| 661    | No file   | `567092ad89cd`  |
| 656    | No file   | `567092ad89cd`  |
| 652    | No file   | `567092ad89cd`  |
| 643    | No file   | `567092ad89cd`  |
| 637    | No file   | `567092ad89cd`  |
| 630    | No file   | `567092ad89cd`  |
| 627    | No file   | `567092ad89cd`  |
| 621    | No file   | `567092ad89cd`  |
| 617    | No file   | `567092ad89cd`  |
| 615    | No file   | `567092ad89cd`  |
| 606    | No file   | `567092ad89cd`  |
| 599    | No file   | `567092ad89cd`  |
| 592    | No file   | `567092ad89cd`  |
| 586    | No file   | `567092ad89cd`  |
| 577    | No file   | `567092ad89cd`  |
| 569    | No file   | `567092ad89cd`  |
| 561    | No file   | `567092ad89cd`  |
| 554    | No file   | `567092ad89cd`  |
| 542    | No file   | `567092ad89cd`  |
| 532    | No file   | `567092ad89cd`  |
| 531    | No file   | `567092ad89cd`  |
| 526    | No file   | `567092ad89cd`  |
| 521    | No file   | `567092ad89cd`  |
| 517    | No file   | `567092ad89cd`  |
| 510    | No file   | `567092ad89cd`  |
| 508    | No file   | `567092ad89cd`  |
| 504    | No file   | `567092ad89cd`  |
| 497    | No file   | `567092ad89cd`  |
| 491    | No file   | `567092ad89cd`  |
| 485    | No file   | `567092ad89cd`  |
| 478    | No file   | `567092ad89cd`  |
| 472    | No file   | `567092ad89cd`  |
| 466    | No file   | `567092ad89cd`  |
| 457    | No file   | `567092ad89cd`  |
| 452    | No file   | `567092ad89cd`  |
| 449    | No file   | `567092ad89cd`  |
| 435    | No file   | `567092ad89cd`  |

<!-- versions:end -->

## Companion Files

None. The handler names each class type with LOC type 21 from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 11

### File Layout

| Offset              | Type           | Field        | Notes                                                        |
| ------------------- | -------------- | ------------ | ------------------------------------------------------------ |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                 |
| `+0x04`             | u32            | row_count    | Number of rows: `20` up to client 2235, `0` from client 2243 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                      |
| `rows+0x00`         | String Table   | string_table | See String Table                                             |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends                |
| `string_table+0x04` | u32            | zero         | Always `0`                                                   |

### Row (63 bytes)

| Offset  | Type | Field                      | Notes                                                                                       |
| ------- | ---- | -------------------------- | ------------------------------------------------------------------------------------------- |
| `+0x00` | u8   | class_type                 | `ClassType`, LOC type 21 names it (`52` Jordine on client 1784). `51` to `87`, one row each |
| `+0x01` | u8   | class_type_dup             | Equals `class_type` on every row                                                            |
| `+0x02` | u8   | level_of_difficulty        | `LevelOfDifficulty`: `2` on every row                                                       |
| `+0x03` | u32  | attack_type_kr_ref         | `AttackTypeDesc`, UTF-16LE                                                                  |
| `+0x07` | u32  | main_weapon_type_kr_ref    | `MainWeaponType`, UTF-16LE                                                                  |
| `+0x0B` | u32  | sub_weapon_type_kr_ref     | `SubWeaponType`, UTF-16LE                                                                   |
| `+0x0F` | u32  | full_slot_icon_ref         | `FullSlotIcon`                                                                              |
| `+0x13` | u32  | big_slot_icon_ref          | `BigSlotIcon`, the same string as `full_slot_icon`                                          |
| `+0x17` | u32  | small_slot_icon_ref        | `SmallSlotIcon`                                                                             |
| `+0x1B` | u32  | lobby_illustrate_ref       | `LobbyIllustrate`                                                                           |
| `+0x1F` | u32  | result_icon_ref            | `ResultIcon`, the same string as `lobby_illustrate`                                         |
| `+0x23` | u32  | basic_skin_icon_ref        | `BasicSkinIcon`                                                                             |
| `+0x27` | u32  | basic_weapon_skin_icon_ref | `BasicWeaponSkinIcon`, the same string as `basic_skin_icon`                                 |
| `+0x2B` | u32  | url_class_skill_guide_ref  | `URLClassSkillGuide`, one web address on every row                                          |
| `+0x2F` | u32  | character_select_ref       | `CharacterSelect`, the same string as `basic_skin_icon`                                     |
| `+0x33` | u32  | hud_character_select_ref   | `HUDCharacterSelect`, the same string as `basic_skin_icon`                                  |
| `+0x37` | u32  | compass_character_icon_ref | `CompassCharacterIcon`                                                                      |
| `+0x3B` | u32  | character_stats_icon_ref   | `CharacterStatsIcon`                                                                        |

Every `_ref` field is an index into the string table.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                                               |
| ------- | ------------------ | ------------ | ----------------------------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                                                                   |
| `+0x04` | pstr[string_count] | strings      | The Korean texts are UTF-16LE, the paths and the web address one byte per character |

## Layout 10

No `character_stats_icon_ref`.

### Row (59 bytes)

| Offset  | Type | Field                      | Notes |
| ------- | ---- | -------------------------- | ----- |
| `+0x00` | u8   | class_type                 |       |
| `+0x01` | u8   | class_type_dup             |       |
| `+0x02` | u8   | level_of_difficulty        |       |
| `+0x03` | u32  | attack_type_kr_ref         |       |
| `+0x07` | u32  | main_weapon_type_kr_ref    |       |
| `+0x0B` | u32  | sub_weapon_type_kr_ref     |       |
| `+0x0F` | u32  | full_slot_icon_ref         |       |
| `+0x13` | u32  | big_slot_icon_ref          |       |
| `+0x17` | u32  | small_slot_icon_ref        |       |
| `+0x1B` | u32  | lobby_illustrate_ref       |       |
| `+0x1F` | u32  | result_icon_ref            |       |
| `+0x23` | u32  | basic_skin_icon_ref        |       |
| `+0x27` | u32  | basic_weapon_skin_icon_ref |       |
| `+0x2B` | u32  | url_class_skill_guide_ref  |       |
| `+0x2F` | u32  | character_select_ref       |       |
| `+0x33` | u32  | hud_character_select_ref   |       |
| `+0x37` | u32  | compass_character_icon_ref |       |

## Layout 9

The row ends at `hud_character_select_ref`.

### Row (55 bytes)

| Offset  | Type | Field                      | Notes |
| ------- | ---- | -------------------------- | ----- |
| `+0x00` | u8   | class_type                 |       |
| `+0x01` | u8   | class_type_dup             |       |
| `+0x02` | u8   | level_of_difficulty        |       |
| `+0x03` | u32  | attack_type_kr_ref         |       |
| `+0x07` | u32  | main_weapon_type_kr_ref    |       |
| `+0x0B` | u32  | sub_weapon_type_kr_ref     |       |
| `+0x0F` | u32  | full_slot_icon_ref         |       |
| `+0x13` | u32  | big_slot_icon_ref          |       |
| `+0x17` | u32  | small_slot_icon_ref        |       |
| `+0x1B` | u32  | lobby_illustrate_ref       |       |
| `+0x1F` | u32  | result_icon_ref            |       |
| `+0x23` | u32  | basic_skin_icon_ref        |       |
| `+0x27` | u32  | basic_weapon_skin_icon_ref |       |
| `+0x2B` | u32  | url_class_skill_guide_ref  |       |
| `+0x2F` | u32  | character_select_ref       |       |
| `+0x33` | u32  | hud_character_select_ref   |       |

## Layout 8

The row ends at `character_select_ref`.

### Row (51 bytes)

| Offset  | Type | Field                      | Notes |
| ------- | ---- | -------------------------- | ----- |
| `+0x00` | u8   | class_type                 |       |
| `+0x01` | u8   | class_type_dup             |       |
| `+0x02` | u8   | level_of_difficulty        |       |
| `+0x03` | u32  | attack_type_kr_ref         |       |
| `+0x07` | u32  | main_weapon_type_kr_ref    |       |
| `+0x0B` | u32  | sub_weapon_type_kr_ref     |       |
| `+0x0F` | u32  | full_slot_icon_ref         |       |
| `+0x13` | u32  | big_slot_icon_ref          |       |
| `+0x17` | u32  | small_slot_icon_ref        |       |
| `+0x1B` | u32  | lobby_illustrate_ref       |       |
| `+0x1F` | u32  | result_icon_ref            |       |
| `+0x23` | u32  | basic_skin_icon_ref        |       |
| `+0x27` | u32  | basic_weapon_skin_icon_ref |       |
| `+0x2B` | u32  | url_class_skill_guide_ref  |       |
| `+0x2F` | u32  | character_select_ref       |       |

## Layout 7

The row ends at `url_class_skill_guide_ref`.

### Row (47 bytes)

| Offset  | Type | Field                      | Notes |
| ------- | ---- | -------------------------- | ----- |
| `+0x00` | u8   | class_type                 |       |
| `+0x01` | u8   | class_type_dup             |       |
| `+0x02` | u8   | level_of_difficulty        |       |
| `+0x03` | u32  | attack_type_kr_ref         |       |
| `+0x07` | u32  | main_weapon_type_kr_ref    |       |
| `+0x0B` | u32  | sub_weapon_type_kr_ref     |       |
| `+0x0F` | u32  | full_slot_icon_ref         |       |
| `+0x13` | u32  | big_slot_icon_ref          |       |
| `+0x17` | u32  | small_slot_icon_ref        |       |
| `+0x1B` | u32  | lobby_illustrate_ref       |       |
| `+0x1F` | u32  | result_icon_ref            |       |
| `+0x23` | u32  | basic_skin_icon_ref        |       |
| `+0x27` | u32  | basic_weapon_skin_icon_ref |       |
| `+0x2B` | u32  | url_class_skill_guide_ref  |       |

## Layout 6

One skin icon instead of two.

### Row (43 bytes)

| Offset  | Type | Field                     | Notes |
| ------- | ---- | ------------------------- | ----- |
| `+0x00` | u8   | class_type                |       |
| `+0x01` | u8   | class_type_dup            |       |
| `+0x02` | u8   | level_of_difficulty       |       |
| `+0x03` | u32  | attack_type_kr_ref        |       |
| `+0x07` | u32  | main_weapon_type_kr_ref   |       |
| `+0x0B` | u32  | sub_weapon_type_kr_ref    |       |
| `+0x0F` | u32  | full_slot_icon_ref        |       |
| `+0x13` | u32  | big_slot_icon_ref         |       |
| `+0x17` | u32  | small_slot_icon_ref       |       |
| `+0x1B` | u32  | lobby_illustrate_ref      |       |
| `+0x1F` | u32  | result_icon_ref           |       |
| `+0x23` | u32  | basic_skin_icon_ref       |       |
| `+0x27` | u32  | url_class_skill_guide_ref |       |

## Layout 5

No weapon texts and one slot icon beside the small one.

### Row (27 bytes)

| Offset  | Type | Field                     | Notes |
| ------- | ---- | ------------------------- | ----- |
| `+0x00` | u8   | class_type                |       |
| `+0x01` | u8   | class_type_dup            |       |
| `+0x02` | u8   | level_of_difficulty       |       |
| `+0x03` | u32  | big_slot_icon_ref         |       |
| `+0x07` | u32  | small_slot_icon_ref       |       |
| `+0x0B` | u32  | lobby_illustrate_ref      |       |
| `+0x0F` | u32  | result_icon_ref           |       |
| `+0x13` | u32  | basic_skin_icon_ref       |       |
| `+0x17` | u32  | url_class_skill_guide_ref |       |

## Layout 4

The row starts with one class type and no difficulty.

### Row (25 bytes)

| Offset  | Type | Field                     | Notes |
| ------- | ---- | ------------------------- | ----- |
| `+0x00` | u8   | class_type                |       |
| `+0x01` | u32  | big_slot_icon_ref         |       |
| `+0x05` | u32  | small_slot_icon_ref       |       |
| `+0x09` | u32  | lobby_illustrate_ref      |       |
| `+0x0D` | u32  | result_icon_ref           |       |
| `+0x11` | u32  | basic_skin_icon_ref       |       |
| `+0x15` | u32  | url_class_skill_guide_ref |       |

## Layout 3

The row ends at `basic_skin_icon_ref`.

### Row (21 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u8   | class_type           |       |
| `+0x01` | u32  | big_slot_icon_ref    |       |
| `+0x05` | u32  | small_slot_icon_ref  |       |
| `+0x09` | u32  | lobby_illustrate_ref |       |
| `+0x0D` | u32  | result_icon_ref      |       |
| `+0x11` | u32  | basic_skin_icon_ref  |       |

## Layout 2

The row ends at `result_icon_ref`.

### Row (17 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u8   | class_type           |       |
| `+0x01` | u32  | big_slot_icon_ref    |       |
| `+0x05` | u32  | small_slot_icon_ref  |       |
| `+0x09` | u32  | lobby_illustrate_ref |       |
| `+0x0D` | u32  | result_icon_ref      |       |

## Layout 1

The row ends at `lobby_illustrate_ref`.

### Row (13 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u8   | class_type           |       |
| `+0x01` | u32  | big_slot_icon_ref    |       |
| `+0x05` | u32  | small_slot_icon_ref  |       |
| `+0x09` | u32  | lobby_illustrate_ref |       |

## Field Names

The names are the columns of the `SA_ClassTypeFilePath_Table` sheet of the
version 1784 server datasheets. All 20 rows of the client 1784 file equal
the sheet in every column. Four groups of columns hold one path on every row
(the Notes name them), so the values do not give their order. It was checked
in the game code of client 1784: the sheet loader stores each column where
the file reader stores the field. The sheet's own column order is another
one.

The older layouts keep the order of Layout 11 with fewer fields. Where one
field is left of a group with equal strings, its name is the first of the
group that fits: `big_slot_icon` in Layouts 1 to 5 (the path holds
`Big_Slot`) and `basic_skin_icon` in Layouts 3 to 6.

## Notes

- A file with no rows fits every layout. The doc check and the parser read
  it with Layout 11.
- LOC type 21 has a placeholder (`[PH] 12`) for class types `71`, `81` and
  `87` in the English LOC of client 1784.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/shadowarena_tables.py`.
