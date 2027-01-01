# `bdoservanttitless.bss` Format

## Purpose

Breed titles of the horses: one row per servant character with the index of
its title in the file's string table, Korean dev text `품종 1번` ("breed 1")
to `품종 24번`; up to client 3483 also a contents group that gates the
row. On client 3474 the file has 254 rows and 24 titles.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records | Row bytes |
| ------ | -------------- | ----------------------- | ----- | ------- | --------- |
| 4      | 3561 and later | `bdoservanttitless.bss` | 2,458 | 256 Row | 8         |
| 3      | 3537           | `bdoservanttitless.bss` | 1,934 | 254 Row | 6         |
| 2      | 2468 to 3483   | `bdoservanttitless.bss` | 2,950 | 254 Row | 10        |
| 1      | 1762 to 2460   | `bdoservanttitless.bss` | 2,334 | 166 Row | 12        |

| Layout | File                    | Known            | Unknown    |
| ------ | ----------------------- | ---------------- | ---------- |
| 4      | `bdoservanttitless.bss` | 2,458 B (100.0%) | 0 B (0.0%) |
| 3      | `bdoservanttitless.bss` | 1,934 B (100.0%) | 0 B (0.0%) |
| 2      | `bdoservanttitless.bss` | 2,950 B (100.0%) | 0 B (0.0%) |
| 1      | `bdoservanttitless.bss` | 2,334 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `0124cb366656`  |
| 3561   | Layout 4 | `0124cb366656`  |
| 3537   | Layout 3 | `0124cb366656`  |
| 3483   | Layout 2 | `0124cb366656`  |
| 3482   | Layout 2 | `0124cb366656`  |
| 3474   | Layout 2 | `0124cb366656`  |
| 3473   | Layout 2 | `0124cb366656`  |
| 3464   | Layout 2 | `0124cb366656`  |
| 3458   | Layout 2 | `0124cb366656`  |
| 3454   | Layout 2 | `0124cb366656`  |
| 3444   | Layout 2 | `0124cb366656`  |
| 3435   | Layout 2 | `0124cb366656`  |
| 3426   | Layout 2 | `0124cb366656`  |
| 3418   | Layout 2 | `0124cb366656`  |
| 3412   | Layout 2 | `0124cb366656`  |
| 3402   | Layout 2 | `0124cb366656`  |
| 3396   | Layout 2 | `0124cb366656`  |
| 3387   | Layout 2 | `0124cb366656`  |
| 3381   | Layout 2 | `0124cb366656`  |
| 3373   | Layout 2 | `0124cb366656`  |
| 3364   | Layout 2 | `0124cb366656`  |
| 3356   | Layout 2 | `0124cb366656`  |
| 3349   | Layout 2 | `0124cb366656`  |
| 3342   | Layout 2 | `0124cb366656`  |
| 3335   | Layout 2 | `0124cb366656`  |
| 3326   | Layout 2 | `0124cb366656`  |
| 3321   | Layout 2 | `0124cb366656`  |
| 3314   | Layout 2 | `0124cb366656`  |
| 3303   | Layout 2 | `0124cb366656`  |
| 3302   | Layout 2 | `0124cb366656`  |
| 3293   | Layout 2 | `0124cb366656`  |
| 3283   | Layout 2 | `0124cb366656`  |
| 3275   | Layout 2 | `0124cb366656`  |
| 3267   | Layout 2 | `0124cb366656`  |
| 3258   | Layout 2 | `0124cb366656`  |
| 3251   | Layout 2 | `0124cb366656`  |
| 3242   | Layout 2 | `0124cb366656`  |
| 3235   | Layout 2 | `0124cb366656`  |
| 3229   | Layout 2 | `0124cb366656`  |
| 3212   | Layout 2 | `0124cb366656`  |
| 3203   | Layout 2 | `0124cb366656`  |
| 3193   | Layout 2 | `0124cb366656`  |
| 3186   | Layout 2 | `0124cb366656`  |
| 3177   | Layout 2 | `0124cb366656`  |
| 3169   | Layout 2 | `0124cb366656`  |
| 3158   | Layout 2 | `0124cb366656`  |
| 3151   | Layout 2 | `0124cb366656`  |
| 3144   | Layout 2 | `0124cb366656`  |
| 3133   | Layout 2 | `0124cb366656`  |
| 3125   | Layout 2 | `0124cb366656`  |
| 3118   | Layout 2 | `0124cb366656`  |
| 3111   | Layout 2 | `0124cb366656`  |
| 3103   | Layout 2 | `0124cb366656`  |
| 3095   | Layout 2 | `0124cb366656`  |
| 3086   | Layout 2 | `0124cb366656`  |
| 3072   | Layout 2 | `0124cb366656`  |
| 3062   | Layout 2 | `0124cb366656`  |
| 3052   | Layout 2 | `0124cb366656`  |
| 3045   | Layout 2 | `0124cb366656`  |
| 3037   | Layout 2 | `0124cb366656`  |
| 3030   | Layout 2 | `0124cb366656`  |
| 3021   | Layout 2 | `0124cb366656`  |
| 3012   | Layout 2 | `0124cb366656`  |
| 3002   | Layout 2 | `0124cb366656`  |
| 2995   | Layout 2 | `0124cb366656`  |
| 2987   | Layout 2 | `0124cb366656`  |
| 2978   | Layout 2 | `0124cb366656`  |
| 2970   | Layout 2 | `0124cb366656`  |
| 2959   | Layout 2 | `0124cb366656`  |
| 2951   | Layout 2 | `0124cb366656`  |
| 2942   | Layout 2 | `0124cb366656`  |
| 2935   | Layout 2 | `0124cb366656`  |
| 2932   | Layout 2 | `0124cb366656`  |
| 2923   | Layout 2 | `0124cb366656`  |
| 2919   | Layout 2 | `0124cb366656`  |
| 2907   | Layout 2 | `0124cb366656`  |
| 2900   | Layout 2 | `0124cb366656`  |
| 2891   | Layout 2 | `0124cb366656`  |
| 2882   | Layout 2 | `0124cb366656`  |
| 2872   | Layout 2 | `0124cb366656`  |
| 2863   | Layout 2 | `0124cb366656`  |
| 2855   | Layout 2 | `0124cb366656`  |
| 2849   | Layout 2 | `0124cb366656`  |
| 2844   | Layout 2 | `0124cb366656`  |
| 2834   | Layout 2 | `0124cb366656`  |
| 2825   | Layout 2 | `0124cb366656`  |
| 2819   | Layout 2 | `0124cb366656`  |
| 2811   | Layout 2 | `0124cb366656`  |
| 2803   | Layout 2 | `0124cb366656`  |
| 2794   | Layout 2 | `0124cb366656`  |
| 2783   | Layout 2 | `0124cb366656`  |
| 2774   | Layout 2 | `0124cb366656`  |
| 2765   | Layout 2 | `0124cb366656`  |
| 2756   | Layout 2 | `0124cb366656`  |
| 2750   | Layout 2 | `0124cb366656`  |
| 2743   | Layout 2 | `0124cb366656`  |
| 2736   | Layout 2 | `0124cb366656`  |
| 2726   | Layout 2 | `0124cb366656`  |
| 2717   | Layout 2 | `0124cb366656`  |
| 2709   | Layout 2 | `0124cb366656`  |
| 2703   | Layout 2 | `0124cb366656`  |
| 2695   | Layout 2 | `0124cb366656`  |
| 2684   | Layout 2 | `0124cb366656`  |
| 2672   | Layout 2 | `0124cb366656`  |
| 2665   | Layout 2 | `0124cb366656`  |
| 2657   | Layout 2 | `0124cb366656`  |
| 2649   | Layout 2 | `0124cb366656`  |
| 2644   | Layout 2 | `0124cb366656`  |
| 2637   | Layout 2 | `0124cb366656`  |
| 2629   | Layout 2 | `0124cb366656`  |
| 2619   | Layout 2 | `0124cb366656`  |
| 2612   | Layout 2 | `0124cb366656`  |
| 2606   | Layout 2 | `0124cb366656`  |
| 2602   | Layout 2 | `0124cb366656`  |
| 2601   | Layout 2 | `0124cb366656`  |
| 2592   | Layout 2 | `0124cb366656`  |
| 2583   | Layout 2 | `0124cb366656`  |
| 2575   | Layout 2 | `0124cb366656`  |
| 2567   | Layout 2 | `0124cb366656`  |
| 2560   | Layout 2 | `0124cb366656`  |
| 2553   | Layout 2 | `0124cb366656`  |
| 2545   | Layout 2 | `0124cb366656`  |
| 2538   | Layout 2 | `0124cb366656`  |
| 2529   | Layout 2 | `0124cb366656`  |
| 2519   | Layout 2 | `0124cb366656`  |
| 2513   | Layout 2 | `0124cb366656`  |
| 2510   | Layout 2 | `0124cb366656`  |
| 2507   | Layout 2 | `0124cb366656`  |
| 2503   | Layout 2 | `0124cb366656`  |
| 2498   | Layout 2 | `0124cb366656`  |
| 2492   | Layout 2 | `0124cb366656`  |
| 2487   | Layout 2 | `0124cb366656`  |
| 2480   | Layout 2 | `0124cb366656`  |
| 2474   | Layout 2 | `0124cb366656`  |
| 2468   | Layout 2 | `0124cb366656`  |
| 2460   | Layout 1 | `0124cb366656`  |
| 2453   | Layout 1 | `0124cb366656`  |
| 2444   | Layout 1 | `0124cb366656`  |
| 2438   | Layout 1 | `0124cb366656`  |
| 2434   | Layout 1 | `0124cb366656`  |
| 2429   | Layout 1 | `0124cb366656`  |
| 2421   | Layout 1 | `0124cb366656`  |
| 2414   | Layout 1 | `0124cb366656`  |
| 2407   | Layout 1 | `0124cb366656`  |
| 2401   | Layout 1 | `0124cb366656`  |
| 2397   | Layout 1 | `0124cb366656`  |
| 2393   | Layout 1 | `0124cb366656`  |
| 2384   | Layout 1 | `0124cb366656`  |
| 2378   | Layout 1 | `0124cb366656`  |
| 2372   | Layout 1 | `0124cb366656`  |
| 2358   | Layout 1 | `0124cb366656`  |
| 2352   | Layout 1 | `0124cb366656`  |
| 2347   | Layout 1 | `0124cb366656`  |
| 2343   | Layout 1 | `0124cb366656`  |
| 2335   | Layout 1 | `0124cb366656`  |
| 2327   | Layout 1 | `0124cb366656`  |
| 2324   | Layout 1 | `0124cb366656`  |
| 2319   | Layout 1 | `0124cb366656`  |
| 2313   | Layout 1 | `0124cb366656`  |
| 2308   | Layout 1 | `0124cb366656`  |
| 2302   | Layout 1 | `0124cb366656`  |
| 2295   | Layout 1 | `0124cb366656`  |
| 2290   | Layout 1 | `0124cb366656`  |
| 2284   | Layout 1 | `0124cb366656`  |
| 2276   | Layout 1 | `0124cb366656`  |
| 2269   | Layout 1 | `0124cb366656`  |
| 2259   | Layout 1 | `0124cb366656`  |
| 2250   | Layout 1 | `0124cb366656`  |
| 2243   | Layout 1 | `0124cb366656`  |
| 2235   | Layout 1 | `0124cb366656`  |
| 2229   | Layout 1 | `0124cb366656`  |
| 2224   | Layout 1 | `0124cb366656`  |
| 2218   | Layout 1 | `0124cb366656`  |
| 2215   | Layout 1 | `0124cb366656`  |
| 2207   | Layout 1 | `0124cb366656`  |
| 2203   | Layout 1 | `0124cb366656`  |
| 2196   | Layout 1 | `0124cb366656`  |
| 2192   | Layout 1 | `0124cb366656`  |
| 2189   | Layout 1 | `0124cb366656`  |
| 2183   | Layout 1 | `0124cb366656`  |
| 2179   | Layout 1 | `0124cb366656`  |
| 2171   | Layout 1 | `0124cb366656`  |
| 2163   | Layout 1 | `0124cb366656`  |
| 2156   | Layout 1 | `0124cb366656`  |
| 2151   | Layout 1 | `0124cb366656`  |
| 2147   | Layout 1 | `0124cb366656`  |
| 2142   | Layout 1 | `0124cb366656`  |
| 2138   | Layout 1 | `0124cb366656`  |
| 2134   | Layout 1 | `0124cb366656`  |
| 2130   | Layout 1 | `0124cb366656`  |
| 2122   | Layout 1 | `0124cb366656`  |
| 2107   | Layout 1 | `0124cb366656`  |
| 2098   | Layout 1 | `0124cb366656`  |
| 2089   | Layout 1 | `0124cb366656`  |
| 2081   | Layout 1 | `0124cb366656`  |
| 2073   | Layout 1 | `0124cb366656`  |
| 2067   | Layout 1 | `0124cb366656`  |
| 2063   | Layout 1 | `0124cb366656`  |
| 2059   | Layout 1 | `0124cb366656`  |
| 2052   | Layout 1 | `0124cb366656`  |
| 2044   | Layout 1 | `0124cb366656`  |
| 2039   | Layout 1 | `0124cb366656`  |
| 2032   | Layout 1 | `0124cb366656`  |
| 2025   | Layout 1 | `0124cb366656`  |
| 2011   | Layout 1 | `0124cb366656`  |
| 2005   | Layout 1 | `0124cb366656`  |
| 2000   | Layout 1 | `0124cb366656`  |
| 1996   | Layout 1 | `0124cb366656`  |
| 1991   | Layout 1 | `0124cb366656`  |
| 1985   | Layout 1 | `0124cb366656`  |
| 1980   | Layout 1 | `0124cb366656`  |
| 1969   | Layout 1 | `0124cb366656`  |
| 1964   | Layout 1 | `0124cb366656`  |
| 1958   | Layout 1 | `0124cb366656`  |
| 1950   | Layout 1 | `0124cb366656`  |
| 1945   | Layout 1 | `0124cb366656`  |
| 1937   | Layout 1 | `0124cb366656`  |
| 1933   | Layout 1 | `0124cb366656`  |
| 1927   | Layout 1 | `0124cb366656`  |
| 1921   | Layout 1 | `0124cb366656`  |
| 1914   | Layout 1 | `0124cb366656`  |
| 1908   | Layout 1 | `0124cb366656`  |
| 1897   | Layout 1 | `0124cb366656`  |
| 1892   | Layout 1 | `0124cb366656`  |
| 1886   | Layout 1 | `0124cb366656`  |
| 1881   | Layout 1 | `0124cb366656`  |
| 1871   | Layout 1 | `0124cb366656`  |
| 1866   | Layout 1 | `0124cb366656`  |
| 1862   | Layout 1 | `0124cb366656`  |
| 1854   | Layout 1 | `0124cb366656`  |
| 1846   | Layout 1 | `0124cb366656`  |
| 1838   | Layout 1 | `0124cb366656`  |
| 1832   | Layout 1 | `0124cb366656`  |
| 1826   | Layout 1 | `0124cb366656`  |
| 1822   | Layout 1 | `0124cb366656`  |
| 1818   | Layout 1 | `0124cb366656`  |
| 1804   | Layout 1 | `0124cb366656`  |
| 1794   | Layout 1 | `0124cb366656`  |
| 1790   | Layout 1 | `0124cb366656`  |
| 1784   | Layout 1 | `0124cb366656`  |
| 1774   | Layout 1 | `0124cb366656`  |
| 1771   | Layout 1 | `0124cb366656`  |
| 1762   | Layout 1 | `0124cb366656`  |
| 1759   | No file  | `0124cb366656`  |
| 1754   | No file  | `0124cb366656`  |
| 1749   | No file  | `0124cb366656`  |
| 1743   | No file  | `0124cb366656`  |
| 1737   | No file  | `0124cb366656`  |
| 1731   | No file  | `0124cb366656`  |
| 1725   | No file  | `0124cb366656`  |
| 1717   | No file  | `0124cb366656`  |
| 1710   | No file  | `0124cb366656`  |
| 1704   | No file  | `0124cb366656`  |
| 1698   | No file  | `0124cb366656`  |
| 1690   | No file  | `0124cb366656`  |
| 1685   | No file  | `0124cb366656`  |
| 1680   | No file  | `0124cb366656`  |
| 1674   | No file  | `0124cb366656`  |
| 1668   | No file  | `0124cb366656`  |
| 1659   | No file  | `0124cb366656`  |
| 1649   | No file  | `0124cb366656`  |
| 1642   | No file  | `0124cb366656`  |
| 1636   | No file  | `0124cb366656`  |
| 1628   | No file  | `0124cb366656`  |
| 1622   | No file  | `0124cb366656`  |
| 1614   | No file  | `0124cb366656`  |
| 1608   | No file  | `0124cb366656`  |
| 1602   | No file  | `0124cb366656`  |
| 1598   | No file  | `0124cb366656`  |
| 1594   | No file  | `0124cb366656`  |
| 1590   | No file  | `0124cb366656`  |
| 1587   | No file  | `0124cb366656`  |
| 1584   | No file  | `0124cb366656`  |
| 1579   | No file  | `0124cb366656`  |
| 1572   | No file  | `0124cb366656`  |
| 1565   | No file  | `0124cb366656`  |
| 1559   | No file  | `0124cb366656`  |
| 1554   | No file  | `0124cb366656`  |
| 1547   | No file  | `0124cb366656`  |
| 1537   | No file  | `0124cb366656`  |
| 1529   | No file  | `0124cb366656`  |
| 1524   | No file  | `0124cb366656`  |
| 1519   | No file  | `0124cb366656`  |
| 1509   | No file  | `0124cb366656`  |
| 1506   | No file  | `0124cb366656`  |
| 1504   | No file  | `0124cb366656`  |
| 1500   | No file  | `0124cb366656`  |
| 1493   | No file  | `0124cb366656`  |
| 1489   | No file  | `0124cb366656`  |
| 1485   | No file  | `0124cb366656`  |
| 1481   | No file  | `0124cb366656`  |
| 1474   | No file  | `0124cb366656`  |
| 1466   | No file  | `0124cb366656`  |
| 1462   | No file  | `0124cb366656`  |
| 1459   | No file  | `0124cb366656`  |
| 1453   | No file  | `0124cb366656`  |
| 1450   | No file  | `0124cb366656`  |
| 1445   | No file  | `0124cb366656`  |
| 1439   | No file  | `0124cb366656`  |
| 1433   | No file  | `0124cb366656`  |
| 1430   | No file  | `0124cb366656`  |
| 1426   | No file  | `0124cb366656`  |
| 1421   | No file  | `0124cb366656`  |
| 1417   | No file  | `0124cb366656`  |
| 1416   | No file  | `0124cb366656`  |
| 1409   | No file  | `0124cb366656`  |
| 1405   | No file  | `0124cb366656`  |
| 1401   | No file  | `0124cb366656`  |
| 1396   | No file  | `0124cb366656`  |
| 1391   | No file  | `0124cb366656`  |
| 1390   | No file  | `0124cb366656`  |
| 1386   | No file  | `0124cb366656`  |
| 1381   | No file  | `0124cb366656`  |
| 1379   | No file  | `0124cb366656`  |
| 1372   | No file  | `0124cb366656`  |
| 1366   | No file  | `0124cb366656`  |
| 1364   | No file  | `0124cb366656`  |
| 1363   | No file  | `0124cb366656`  |
| 1360   | No file  | `0124cb366656`  |
| 1358   | No file  | `0124cb366656`  |
| 1355   | No file  | `0124cb366656`  |
| 1351   | No file  | `0124cb366656`  |
| 1348   | No file  | `0124cb366656`  |
| 1346   | No file  | `0124cb366656`  |
| 1341   | No file  | `0124cb366656`  |
| 1340   | No file  | `0124cb366656`  |
| 1338   | No file  | `0124cb366656`  |
| 1335   | No file  | `0124cb366656`  |
| 1333   | No file  | `0124cb366656`  |
| 1329   | No file  | `0124cb366656`  |
| 1327   | No file  | `0124cb366656`  |
| 1324   | No file  | `0124cb366656`  |
| 1321   | No file  | `0124cb366656`  |
| 1319   | No file  | `0124cb366656`  |
| 1318   | No file  | `0124cb366656`  |
| 1316   | No file  | `0124cb366656`  |
| 1313   | No file  | `0124cb366656`  |
| 1311   | No file  | `0124cb366656`  |
| 1309   | No file  | `0124cb366656`  |
| 1304   | No file  | `0124cb366656`  |
| 1292   | No file  | `0124cb366656`  |
| 1286   | No file  | `0124cb366656`  |
| 1280   | No file  | `0124cb366656`  |
| 1276   | No file  | `0124cb366656`  |
| 1267   | No file  | `0124cb366656`  |
| 1261   | No file  | `0124cb366656`  |
| 1256   | No file  | `0124cb366656`  |
| 1250   | No file  | `0124cb366656`  |
| 1246   | No file  | `0124cb366656`  |
| 1239   | No file  | `0124cb366656`  |
| 1230   | No file  | `0124cb366656`  |
| 1226   | No file  | `0124cb366656`  |
| 1220   | No file  | `0124cb366656`  |
| 1217   | No file  | `0124cb366656`  |
| 1211   | No file  | `0124cb366656`  |
| 1210   | No file  | `0124cb366656`  |
| 1208   | No file  | `0124cb366656`  |
| 1203   | No file  | `0124cb366656`  |
| 1197   | No file  | `0124cb366656`  |
| 1194   | No file  | `0124cb366656`  |
| 1192   | No file  | `0124cb366656`  |
| 1187   | No file  | `0124cb366656`  |
| 1183   | No file  | `0124cb366656`  |
| 1177   | No file  | `0124cb366656`  |
| 1173   | No file  | `0124cb366656`  |
| 1167   | No file  | `0124cb366656`  |
| 1164   | No file  | `0124cb366656`  |
| 1156   | No file  | `0124cb366656`  |
| 1149   | No file  | `0124cb366656`  |
| 1144   | No file  | `0124cb366656`  |
| 1137   | No file  | `0124cb366656`  |
| 1132   | No file  | `0124cb366656`  |
| 1127   | No file  | `0124cb366656`  |
| 1122   | No file  | `0124cb366656`  |
| 1118   | No file  | `0124cb366656`  |
| 1114   | No file  | `0124cb366656`  |
| 1109   | No file  | `0124cb366656`  |
| 1102   | No file  | `0124cb366656`  |
| 1096   | No file  | `0124cb366656`  |
| 1088   | No file  | `0124cb366656`  |
| 1081   | No file  | `0124cb366656`  |
| 1076   | No file  | `0124cb366656`  |
| 1069   | No file  | `0124cb366656`  |
| 1064   | No file  | `0124cb366656`  |
| 1058   | No file  | `0124cb366656`  |
| 1051   | No file  | `0124cb366656`  |
| 1044   | No file  | `0124cb366656`  |
| 1036   | No file  | `0124cb366656`  |
| 1026   | No file  | `0124cb366656`  |
| 1016   | No file  | `0124cb366656`  |
| 1009   | No file  | `0124cb366656`  |
| 1005   | No file  | `0124cb366656`  |
| 1000   | No file  | `0124cb366656`  |
| 998    | No file  | `0124cb366656`  |
| 990    | No file  | `0124cb366656`  |
| 979    | No file  | `0124cb366656`  |
| 972    | No file  | `0124cb366656`  |
| 963    | No file  | `0124cb366656`  |
| 955    | No file  | `0124cb366656`  |
| 946    | No file  | `0124cb366656`  |
| 938    | No file  | `0124cb366656`  |
| 927    | No file  | `0124cb366656`  |
| 911    | No file  | `0124cb366656`  |
| 904    | No file  | `0124cb366656`  |
| 899    | No file  | `0124cb366656`  |
| 894    | No file  | `0124cb366656`  |
| 885    | No file  | `0124cb366656`  |
| 879    | No file  | `0124cb366656`  |
| 872    | No file  | `0124cb366656`  |
| 864    | No file  | `0124cb366656`  |
| 855    | No file  | `0124cb366656`  |
| 853    | No file  | `0124cb366656`  |
| 845    | No file  | `0124cb366656`  |
| 837    | No file  | `0124cb366656`  |
| 829    | No file  | `0124cb366656`  |
| 822    | No file  | `0124cb366656`  |
| 814    | No file  | `0124cb366656`  |
| 805    | No file  | `0124cb366656`  |
| 794    | No file  | `0124cb366656`  |
| 787    | No file  | `0124cb366656`  |
| 780    | No file  | `0124cb366656`  |
| 771    | No file  | `0124cb366656`  |
| 760    | No file  | `0124cb366656`  |
| 748    | No file  | `0124cb366656`  |
| 741    | No file  | `0124cb366656`  |
| 736    | No file  | `0124cb366656`  |
| 731    | No file  | `0124cb366656`  |
| 723    | No file  | `0124cb366656`  |
| 711    | No file  | `0124cb366656`  |
| 707    | No file  | `0124cb366656`  |
| 697    | No file  | `0124cb366656`  |
| 689    | No file  | `0124cb366656`  |
| 683    | No file  | `0124cb366656`  |
| 678    | No file  | `0124cb366656`  |
| 670    | No file  | `0124cb366656`  |
| 661    | No file  | `0124cb366656`  |
| 656    | No file  | `0124cb366656`  |
| 652    | No file  | `0124cb366656`  |
| 643    | No file  | `0124cb366656`  |
| 637    | No file  | `0124cb366656`  |
| 630    | No file  | `0124cb366656`  |
| 627    | No file  | `0124cb366656`  |
| 621    | No file  | `0124cb366656`  |
| 617    | No file  | `0124cb366656`  |
| 615    | No file  | `0124cb366656`  |
| 606    | No file  | `0124cb366656`  |
| 599    | No file  | `0124cb366656`  |
| 592    | No file  | `0124cb366656`  |
| 586    | No file  | `0124cb366656`  |
| 577    | No file  | `0124cb366656`  |
| 569    | No file  | `0124cb366656`  |
| 561    | No file  | `0124cb366656`  |
| 554    | No file  | `0124cb366656`  |
| 542    | No file  | `0124cb366656`  |
| 532    | No file  | `0124cb366656`  |
| 531    | No file  | `0124cb366656`  |
| 526    | No file  | `0124cb366656`  |
| 521    | No file  | `0124cb366656`  |
| 517    | No file  | `0124cb366656`  |
| 510    | No file  | `0124cb366656`  |
| 508    | No file  | `0124cb366656`  |
| 504    | No file  | `0124cb366656`  |
| 497    | No file  | `0124cb366656`  |
| 491    | No file  | `0124cb366656`  |
| 485    | No file  | `0124cb366656`  |
| 478    | No file  | `0124cb366656`  |
| 472    | No file  | `0124cb366656`  |
| 466    | No file  | `0124cb366656`  |
| 457    | No file  | `0124cb366656`  |
| 452    | No file  | `0124cb366656`  |
| 449    | No file  | `0124cb366656`  |
| 435    | No file  | `0124cb366656`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role |
| ---------------------------- | -------- | ---- |
| `languagedata_en.loc`        | Optional | Servant names (LOC type 6) and the shown breed title (LOC type 111, `str_id1` = `character_id`) |
| `characterstaticoffset.dbss` | Optional | Every `characterstatic.dbss` key, so a `character_id` without a row shows as plain text instead of a link |

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened `character_id`, a character key, to a u32.

### File Layout

| Offset              | Type              | Field              | Notes                                         |
| ------------------- | ----------------- | ------------------ | --------------------------------------------- |
| `+0x00`             | char[4]           | magic              | `PABR`                                        |
| `+0x04`             | u32               | record_count       | 254 on client 3537                            |
| `+0x08`             | Row[record_count] | records            | See Row                                       |
| `records+0x00`      | String Table      | string_table       | The titles                                    |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`             |
| `string_table+0x04` | u32               | zero               | `0`                                           |

### Row (8 bytes)

| Offset  | Type | Field        | Notes |
| ------- | ---- | ------------ | ----- |
| `+0x00` | u32  | character_id | Servant character, as in `servant.bss`; unique |
| `+0x04` | u32  | title_name   | Index into `strings` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | 24 on client 3537 |
| `+0x04` | pstr[string_count] | strings      | `품종 1번` to `품종 24번`, wide (`is_wide` 1) |

## Layout 3

`character_id` is a u16.

### Row (6 bytes)

| Offset  | Type | Field        | Notes |
| ------- | ---- | ------------ | ----- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u32  | title_name | |

## Layout 2

Client 3537 drops `contents_option`. All 254 rows of client 3482 have the
same `character_id` and `title_name` on client 3537, the 6 rows with a
contents group among them.

### Row (10 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u16  | character_id    | |
| `+0x02` | u32  | title_name      | |
| `+0x06` | u32  | contents_option | `0`, or a contents group key: 258, 590, 751, 828, 2168 on 6 rows (client 3474) |

## Layout 1

Client 1784 repeats `character_id` and has 166 rows and 20 titles; its
`contents_option` is `0` on every row.

### Row (12 bytes)

| Offset  | Type | Field            | Notes |
| ------- | ---- | ---------------- | ----- |
| `+0x00` | u16  | character_id     | |
| `+0x02` | u16  | character_id_dup | Equals `character_id` on every row |
| `+0x04` | u32  | title_name       | |
| `+0x08` | u32  | contents_option  | |

## Field Names

The names follow the `ServantTitleName_Table` sheet of the version 1784
server datasheets (`CharacterKey`, `TitleName`, `ContentsOption`), matched
value by value:

| Column | Field | Equal (client 1784) | Equal (client 3474) |
| ------ | ----- | ------------------- | ------------------- |
| `CharacterKey` | `character_id` | 166 of 166 | 166 of 254 |
| `TitleName` | the string `title_name` points at | 166 | 165 |
| `ContentsOption` | `contents_option` | 166 | 166 |

The sheet's `ContentsOption` is empty on every row, so the column match
rests on the zeros. The 6 non-zero client 3474 values are all keys of
[contentsgroupoptionstaticstatusmanager.bss](contentsgroupoptionstaticstatusmanager_bss.md),
open on that client, and sit on servants newer than the sheet: Krogdalo
(31595), Voltarion (31611, 31612) and Mythical Arduanatt, Diné and Doom
(31619 to 31621).

## Notes

- Rows are in neither key nor title order. The string table holds each title
  once; client 1784 lists them in first-use order (`품종 1번`, `품종 10번`,
  `품종 4번`, ...), client 3474 in number order.
- The title shows in the horse windows as Base Coat (LOC type 37 `Base
  Coat`), for example "Base Coat: Breed 11" on a tier 6 stallion that the
  `vehicleskillowner.dbss` learn chances identify as 9953 (`품종 11번`), and
  "Breed 2" on 9915 (`품종 2번`), and "Breed 13" on a Mythical horse, which
  only 31619 (`품종 13번`, tier 9) can be; checked in game on client 3474. The
  displayed text is "Breed N", not the Korean string: LOC type 111 holds it
  per character (`str_id1` = `character_id`, `str_id4` 0), "Breed 11" for
  9953. On client 3474 all 254 rows have that text, and its number is the
  one in the row's `품종 N번`.
