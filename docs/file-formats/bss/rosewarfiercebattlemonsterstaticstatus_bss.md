# `rosewarfiercebattlemonsterstaticstatus.bss` Format

## Purpose

The Rose War sanctums (fierce battles): one row per fierce battle key with
the guardian character of each team, the neutral character, the sanctum's
buff skill and its Korean name. On client 3474 the file has 22 rows: keys
`1` to `10` are the Kamasylvia side sanctums, `11` to `20` the O'dyllita
side ones, and `21` and `22` the two gimmick sanctums, 정령의 제단 and
해양 성소, guarded by Mysterious Statue alone.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                         | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `rosewarfiercebattlemonsterstaticstatus.bss` | 1,004 | 22 Row  | 24        |
| 1      | 2545 to 3537   | `rosewarfiercebattlemonsterstaticstatus.bss` | 828   | 22 Row  | 16        |

| Layout | File                                         | Known         | Unknown     |
| ------ | -------------------------------------------- | ------------- | ----------- |
| 2      | `rosewarfiercebattlemonsterstaticstatus.bss` | 960 B (95.6%) | 44 B (4.4%) |
| 1      | `rosewarfiercebattlemonsterstaticstatus.bss` | 784 B (94.7%) | 44 B (5.3%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `22bb12e13430`  |
| 3561   | Layout 2 | `22bb12e13430`  |
| 3537   | Layout 1 | `22bb12e13430`  |
| 3483   | Layout 1 | `22bb12e13430`  |
| 3482   | Layout 1 | `22bb12e13430`  |
| 3474   | Layout 1 | `22bb12e13430`  |
| 3473   | Layout 1 | `22bb12e13430`  |
| 3464   | Layout 1 | `22bb12e13430`  |
| 3458   | Layout 1 | `22bb12e13430`  |
| 3454   | Layout 1 | `22bb12e13430`  |
| 3444   | Layout 1 | `22bb12e13430`  |
| 3435   | Layout 1 | `22bb12e13430`  |
| 3426   | Layout 1 | `22bb12e13430`  |
| 3418   | Layout 1 | `22bb12e13430`  |
| 3412   | Layout 1 | `22bb12e13430`  |
| 3402   | Layout 1 | `22bb12e13430`  |
| 3396   | Layout 1 | `22bb12e13430`  |
| 3387   | Layout 1 | `22bb12e13430`  |
| 3381   | Layout 1 | `22bb12e13430`  |
| 3373   | Layout 1 | `22bb12e13430`  |
| 3364   | Layout 1 | `22bb12e13430`  |
| 3356   | Layout 1 | `22bb12e13430`  |
| 3349   | Layout 1 | `22bb12e13430`  |
| 3342   | Layout 1 | `22bb12e13430`  |
| 3335   | Layout 1 | `22bb12e13430`  |
| 3326   | Layout 1 | `22bb12e13430`  |
| 3321   | Layout 1 | `22bb12e13430`  |
| 3314   | Layout 1 | `22bb12e13430`  |
| 3303   | Layout 1 | `22bb12e13430`  |
| 3302   | Layout 1 | `22bb12e13430`  |
| 3293   | Layout 1 | `22bb12e13430`  |
| 3283   | Layout 1 | `22bb12e13430`  |
| 3275   | Layout 1 | `22bb12e13430`  |
| 3267   | Layout 1 | `22bb12e13430`  |
| 3258   | Layout 1 | `22bb12e13430`  |
| 3251   | Layout 1 | `22bb12e13430`  |
| 3242   | Layout 1 | `22bb12e13430`  |
| 3235   | Layout 1 | `22bb12e13430`  |
| 3229   | Layout 1 | `22bb12e13430`  |
| 3212   | Layout 1 | `22bb12e13430`  |
| 3203   | Layout 1 | `22bb12e13430`  |
| 3193   | Layout 1 | `22bb12e13430`  |
| 3186   | Layout 1 | `22bb12e13430`  |
| 3177   | Layout 1 | `22bb12e13430`  |
| 3169   | Layout 1 | `22bb12e13430`  |
| 3158   | Layout 1 | `22bb12e13430`  |
| 3151   | Layout 1 | `22bb12e13430`  |
| 3144   | Layout 1 | `22bb12e13430`  |
| 3133   | Layout 1 | `22bb12e13430`  |
| 3125   | Layout 1 | `22bb12e13430`  |
| 3118   | Layout 1 | `22bb12e13430`  |
| 3111   | Layout 1 | `22bb12e13430`  |
| 3103   | Layout 1 | `22bb12e13430`  |
| 3095   | Layout 1 | `22bb12e13430`  |
| 3086   | Layout 1 | `22bb12e13430`  |
| 3072   | Layout 1 | `22bb12e13430`  |
| 3062   | Layout 1 | `22bb12e13430`  |
| 3052   | Layout 1 | `22bb12e13430`  |
| 3045   | Layout 1 | `22bb12e13430`  |
| 3037   | Layout 1 | `22bb12e13430`  |
| 3030   | Layout 1 | `22bb12e13430`  |
| 3021   | Layout 1 | `22bb12e13430`  |
| 3012   | Layout 1 | `22bb12e13430`  |
| 3002   | Layout 1 | `22bb12e13430`  |
| 2995   | Layout 1 | `22bb12e13430`  |
| 2987   | Layout 1 | `22bb12e13430`  |
| 2978   | Layout 1 | `22bb12e13430`  |
| 2970   | Layout 1 | `22bb12e13430`  |
| 2959   | Layout 1 | `22bb12e13430`  |
| 2951   | Layout 1 | `22bb12e13430`  |
| 2942   | Layout 1 | `22bb12e13430`  |
| 2935   | Layout 1 | `22bb12e13430`  |
| 2932   | Layout 1 | `22bb12e13430`  |
| 2923   | Layout 1 | `22bb12e13430`  |
| 2919   | Layout 1 | `22bb12e13430`  |
| 2907   | Layout 1 | `22bb12e13430`  |
| 2900   | Layout 1 | `22bb12e13430`  |
| 2891   | Layout 1 | `22bb12e13430`  |
| 2882   | Layout 1 | `22bb12e13430`  |
| 2872   | Layout 1 | `22bb12e13430`  |
| 2863   | Layout 1 | `22bb12e13430`  |
| 2855   | Layout 1 | `22bb12e13430`  |
| 2849   | Layout 1 | `22bb12e13430`  |
| 2844   | Layout 1 | `22bb12e13430`  |
| 2834   | Layout 1 | `22bb12e13430`  |
| 2825   | Layout 1 | `22bb12e13430`  |
| 2819   | Layout 1 | `22bb12e13430`  |
| 2811   | Layout 1 | `22bb12e13430`  |
| 2803   | Layout 1 | `22bb12e13430`  |
| 2794   | Layout 1 | `22bb12e13430`  |
| 2783   | Layout 1 | `22bb12e13430`  |
| 2774   | Layout 1 | `22bb12e13430`  |
| 2765   | Layout 1 | `22bb12e13430`  |
| 2756   | Layout 1 | `22bb12e13430`  |
| 2750   | Layout 1 | `22bb12e13430`  |
| 2743   | Layout 1 | `22bb12e13430`  |
| 2736   | Layout 1 | `22bb12e13430`  |
| 2726   | Layout 1 | `22bb12e13430`  |
| 2717   | Layout 1 | `22bb12e13430`  |
| 2709   | Layout 1 | `22bb12e13430`  |
| 2703   | Layout 1 | `22bb12e13430`  |
| 2695   | Layout 1 | `22bb12e13430`  |
| 2684   | Layout 1 | `22bb12e13430`  |
| 2672   | Layout 1 | `22bb12e13430`  |
| 2665   | Layout 1 | `22bb12e13430`  |
| 2657   | Layout 1 | `22bb12e13430`  |
| 2649   | Layout 1 | `22bb12e13430`  |
| 2644   | Layout 1 | `22bb12e13430`  |
| 2637   | Layout 1 | `22bb12e13430`  |
| 2629   | Layout 1 | `22bb12e13430`  |
| 2619   | Layout 1 | `22bb12e13430`  |
| 2612   | Layout 1 | `22bb12e13430`  |
| 2606   | Layout 1 | `22bb12e13430`  |
| 2602   | Layout 1 | `22bb12e13430`  |
| 2601   | Layout 1 | `22bb12e13430`  |
| 2592   | Layout 1 | `22bb12e13430`  |
| 2583   | Layout 1 | `22bb12e13430`  |
| 2575   | Layout 1 | `22bb12e13430`  |
| 2567   | Layout 1 | `22bb12e13430`  |
| 2560   | Layout 1 | `22bb12e13430`  |
| 2553   | Layout 1 | `22bb12e13430`  |
| 2545   | Layout 1 | `22bb12e13430`  |
| 2538   | No file  | `22bb12e13430`  |
| 2529   | No file  | `22bb12e13430`  |
| 2519   | No file  | `22bb12e13430`  |
| 2513   | No file  | `22bb12e13430`  |
| 2510   | No file  | `22bb12e13430`  |
| 2507   | No file  | `22bb12e13430`  |
| 2503   | No file  | `22bb12e13430`  |
| 2498   | No file  | `22bb12e13430`  |
| 2492   | No file  | `22bb12e13430`  |
| 2487   | No file  | `22bb12e13430`  |
| 2480   | No file  | `22bb12e13430`  |
| 2474   | No file  | `22bb12e13430`  |
| 2468   | No file  | `22bb12e13430`  |
| 2460   | No file  | `22bb12e13430`  |
| 2453   | No file  | `22bb12e13430`  |
| 2444   | No file  | `22bb12e13430`  |
| 2438   | No file  | `22bb12e13430`  |
| 2434   | No file  | `22bb12e13430`  |
| 2429   | No file  | `22bb12e13430`  |
| 2421   | No file  | `22bb12e13430`  |
| 2414   | No file  | `22bb12e13430`  |
| 2407   | No file  | `22bb12e13430`  |
| 2401   | No file  | `22bb12e13430`  |
| 2397   | No file  | `22bb12e13430`  |
| 2393   | No file  | `22bb12e13430`  |
| 2384   | No file  | `22bb12e13430`  |
| 2378   | No file  | `22bb12e13430`  |
| 2372   | No file  | `22bb12e13430`  |
| 2358   | No file  | `22bb12e13430`  |
| 2352   | No file  | `22bb12e13430`  |
| 2347   | No file  | `22bb12e13430`  |
| 2343   | No file  | `22bb12e13430`  |
| 2335   | No file  | `22bb12e13430`  |
| 2327   | No file  | `22bb12e13430`  |
| 2324   | No file  | `22bb12e13430`  |
| 2319   | No file  | `22bb12e13430`  |
| 2313   | No file  | `22bb12e13430`  |
| 2308   | No file  | `22bb12e13430`  |
| 2302   | No file  | `22bb12e13430`  |
| 2295   | No file  | `22bb12e13430`  |
| 2290   | No file  | `22bb12e13430`  |
| 2284   | No file  | `22bb12e13430`  |
| 2276   | No file  | `22bb12e13430`  |
| 2269   | No file  | `22bb12e13430`  |
| 2259   | No file  | `22bb12e13430`  |
| 2250   | No file  | `22bb12e13430`  |
| 2243   | No file  | `22bb12e13430`  |
| 2235   | No file  | `22bb12e13430`  |
| 2229   | No file  | `22bb12e13430`  |
| 2224   | No file  | `22bb12e13430`  |
| 2218   | No file  | `22bb12e13430`  |
| 2215   | No file  | `22bb12e13430`  |
| 2207   | No file  | `22bb12e13430`  |
| 2203   | No file  | `22bb12e13430`  |
| 2196   | No file  | `22bb12e13430`  |
| 2192   | No file  | `22bb12e13430`  |
| 2189   | No file  | `22bb12e13430`  |
| 2183   | No file  | `22bb12e13430`  |
| 2179   | No file  | `22bb12e13430`  |
| 2171   | No file  | `22bb12e13430`  |
| 2163   | No file  | `22bb12e13430`  |
| 2156   | No file  | `22bb12e13430`  |
| 2151   | No file  | `22bb12e13430`  |
| 2147   | No file  | `22bb12e13430`  |
| 2142   | No file  | `22bb12e13430`  |
| 2138   | No file  | `22bb12e13430`  |
| 2134   | No file  | `22bb12e13430`  |
| 2130   | No file  | `22bb12e13430`  |
| 2122   | No file  | `22bb12e13430`  |
| 2107   | No file  | `22bb12e13430`  |
| 2098   | No file  | `22bb12e13430`  |
| 2089   | No file  | `22bb12e13430`  |
| 2081   | No file  | `22bb12e13430`  |
| 2073   | No file  | `22bb12e13430`  |
| 2067   | No file  | `22bb12e13430`  |
| 2063   | No file  | `22bb12e13430`  |
| 2059   | No file  | `22bb12e13430`  |
| 2052   | No file  | `22bb12e13430`  |
| 2044   | No file  | `22bb12e13430`  |
| 2039   | No file  | `22bb12e13430`  |
| 2032   | No file  | `22bb12e13430`  |
| 2025   | No file  | `22bb12e13430`  |
| 2011   | No file  | `22bb12e13430`  |
| 2005   | No file  | `22bb12e13430`  |
| 2000   | No file  | `22bb12e13430`  |
| 1996   | No file  | `22bb12e13430`  |
| 1991   | No file  | `22bb12e13430`  |
| 1985   | No file  | `22bb12e13430`  |
| 1980   | No file  | `22bb12e13430`  |
| 1969   | No file  | `22bb12e13430`  |
| 1964   | No file  | `22bb12e13430`  |
| 1958   | No file  | `22bb12e13430`  |
| 1950   | No file  | `22bb12e13430`  |
| 1945   | No file  | `22bb12e13430`  |
| 1937   | No file  | `22bb12e13430`  |
| 1933   | No file  | `22bb12e13430`  |
| 1927   | No file  | `22bb12e13430`  |
| 1921   | No file  | `22bb12e13430`  |
| 1914   | No file  | `22bb12e13430`  |
| 1908   | No file  | `22bb12e13430`  |
| 1897   | No file  | `22bb12e13430`  |
| 1892   | No file  | `22bb12e13430`  |
| 1886   | No file  | `22bb12e13430`  |
| 1881   | No file  | `22bb12e13430`  |
| 1871   | No file  | `22bb12e13430`  |
| 1866   | No file  | `22bb12e13430`  |
| 1862   | No file  | `22bb12e13430`  |
| 1854   | No file  | `22bb12e13430`  |
| 1846   | No file  | `22bb12e13430`  |
| 1838   | No file  | `22bb12e13430`  |
| 1832   | No file  | `22bb12e13430`  |
| 1826   | No file  | `22bb12e13430`  |
| 1822   | No file  | `22bb12e13430`  |
| 1818   | No file  | `22bb12e13430`  |
| 1804   | No file  | `22bb12e13430`  |
| 1794   | No file  | `22bb12e13430`  |
| 1790   | No file  | `22bb12e13430`  |
| 1784   | No file  | `22bb12e13430`  |
| 1774   | No file  | `22bb12e13430`  |
| 1771   | No file  | `22bb12e13430`  |
| 1762   | No file  | `22bb12e13430`  |
| 1759   | No file  | `22bb12e13430`  |
| 1754   | No file  | `22bb12e13430`  |
| 1749   | No file  | `22bb12e13430`  |
| 1743   | No file  | `22bb12e13430`  |
| 1737   | No file  | `22bb12e13430`  |
| 1731   | No file  | `22bb12e13430`  |
| 1725   | No file  | `22bb12e13430`  |
| 1717   | No file  | `22bb12e13430`  |
| 1710   | No file  | `22bb12e13430`  |
| 1704   | No file  | `22bb12e13430`  |
| 1698   | No file  | `22bb12e13430`  |
| 1690   | No file  | `22bb12e13430`  |
| 1685   | No file  | `22bb12e13430`  |
| 1680   | No file  | `22bb12e13430`  |
| 1674   | No file  | `22bb12e13430`  |
| 1668   | No file  | `22bb12e13430`  |
| 1659   | No file  | `22bb12e13430`  |
| 1649   | No file  | `22bb12e13430`  |
| 1642   | No file  | `22bb12e13430`  |
| 1636   | No file  | `22bb12e13430`  |
| 1628   | No file  | `22bb12e13430`  |
| 1622   | No file  | `22bb12e13430`  |
| 1614   | No file  | `22bb12e13430`  |
| 1608   | No file  | `22bb12e13430`  |
| 1602   | No file  | `22bb12e13430`  |
| 1598   | No file  | `22bb12e13430`  |
| 1594   | No file  | `22bb12e13430`  |
| 1590   | No file  | `22bb12e13430`  |
| 1587   | No file  | `22bb12e13430`  |
| 1584   | No file  | `22bb12e13430`  |
| 1579   | No file  | `22bb12e13430`  |
| 1572   | No file  | `22bb12e13430`  |
| 1565   | No file  | `22bb12e13430`  |
| 1559   | No file  | `22bb12e13430`  |
| 1554   | No file  | `22bb12e13430`  |
| 1547   | No file  | `22bb12e13430`  |
| 1537   | No file  | `22bb12e13430`  |
| 1529   | No file  | `22bb12e13430`  |
| 1524   | No file  | `22bb12e13430`  |
| 1519   | No file  | `22bb12e13430`  |
| 1509   | No file  | `22bb12e13430`  |
| 1506   | No file  | `22bb12e13430`  |
| 1504   | No file  | `22bb12e13430`  |
| 1500   | No file  | `22bb12e13430`  |
| 1493   | No file  | `22bb12e13430`  |
| 1489   | No file  | `22bb12e13430`  |
| 1485   | No file  | `22bb12e13430`  |
| 1481   | No file  | `22bb12e13430`  |
| 1474   | No file  | `22bb12e13430`  |
| 1466   | No file  | `22bb12e13430`  |
| 1462   | No file  | `22bb12e13430`  |
| 1459   | No file  | `22bb12e13430`  |
| 1453   | No file  | `22bb12e13430`  |
| 1450   | No file  | `22bb12e13430`  |
| 1445   | No file  | `22bb12e13430`  |
| 1439   | No file  | `22bb12e13430`  |
| 1433   | No file  | `22bb12e13430`  |
| 1430   | No file  | `22bb12e13430`  |
| 1426   | No file  | `22bb12e13430`  |
| 1421   | No file  | `22bb12e13430`  |
| 1417   | No file  | `22bb12e13430`  |
| 1416   | No file  | `22bb12e13430`  |
| 1409   | No file  | `22bb12e13430`  |
| 1405   | No file  | `22bb12e13430`  |
| 1401   | No file  | `22bb12e13430`  |
| 1396   | No file  | `22bb12e13430`  |
| 1391   | No file  | `22bb12e13430`  |
| 1390   | No file  | `22bb12e13430`  |
| 1386   | No file  | `22bb12e13430`  |
| 1381   | No file  | `22bb12e13430`  |
| 1379   | No file  | `22bb12e13430`  |
| 1372   | No file  | `22bb12e13430`  |
| 1366   | No file  | `22bb12e13430`  |
| 1364   | No file  | `22bb12e13430`  |
| 1363   | No file  | `22bb12e13430`  |
| 1360   | No file  | `22bb12e13430`  |
| 1358   | No file  | `22bb12e13430`  |
| 1355   | No file  | `22bb12e13430`  |
| 1351   | No file  | `22bb12e13430`  |
| 1348   | No file  | `22bb12e13430`  |
| 1346   | No file  | `22bb12e13430`  |
| 1341   | No file  | `22bb12e13430`  |
| 1340   | No file  | `22bb12e13430`  |
| 1338   | No file  | `22bb12e13430`  |
| 1335   | No file  | `22bb12e13430`  |
| 1333   | No file  | `22bb12e13430`  |
| 1329   | No file  | `22bb12e13430`  |
| 1327   | No file  | `22bb12e13430`  |
| 1324   | No file  | `22bb12e13430`  |
| 1321   | No file  | `22bb12e13430`  |
| 1319   | No file  | `22bb12e13430`  |
| 1318   | No file  | `22bb12e13430`  |
| 1316   | No file  | `22bb12e13430`  |
| 1313   | No file  | `22bb12e13430`  |
| 1311   | No file  | `22bb12e13430`  |
| 1309   | No file  | `22bb12e13430`  |
| 1304   | No file  | `22bb12e13430`  |
| 1292   | No file  | `22bb12e13430`  |
| 1286   | No file  | `22bb12e13430`  |
| 1280   | No file  | `22bb12e13430`  |
| 1276   | No file  | `22bb12e13430`  |
| 1267   | No file  | `22bb12e13430`  |
| 1261   | No file  | `22bb12e13430`  |
| 1256   | No file  | `22bb12e13430`  |
| 1250   | No file  | `22bb12e13430`  |
| 1246   | No file  | `22bb12e13430`  |
| 1239   | No file  | `22bb12e13430`  |
| 1230   | No file  | `22bb12e13430`  |
| 1226   | No file  | `22bb12e13430`  |
| 1220   | No file  | `22bb12e13430`  |
| 1217   | No file  | `22bb12e13430`  |
| 1211   | No file  | `22bb12e13430`  |
| 1210   | No file  | `22bb12e13430`  |
| 1208   | No file  | `22bb12e13430`  |
| 1203   | No file  | `22bb12e13430`  |
| 1197   | No file  | `22bb12e13430`  |
| 1194   | No file  | `22bb12e13430`  |
| 1192   | No file  | `22bb12e13430`  |
| 1187   | No file  | `22bb12e13430`  |
| 1183   | No file  | `22bb12e13430`  |
| 1177   | No file  | `22bb12e13430`  |
| 1173   | No file  | `22bb12e13430`  |
| 1167   | No file  | `22bb12e13430`  |
| 1164   | No file  | `22bb12e13430`  |
| 1156   | No file  | `22bb12e13430`  |
| 1149   | No file  | `22bb12e13430`  |
| 1144   | No file  | `22bb12e13430`  |
| 1137   | No file  | `22bb12e13430`  |
| 1132   | No file  | `22bb12e13430`  |
| 1127   | No file  | `22bb12e13430`  |
| 1122   | No file  | `22bb12e13430`  |
| 1118   | No file  | `22bb12e13430`  |
| 1114   | No file  | `22bb12e13430`  |
| 1109   | No file  | `22bb12e13430`  |
| 1102   | No file  | `22bb12e13430`  |
| 1096   | No file  | `22bb12e13430`  |
| 1088   | No file  | `22bb12e13430`  |
| 1081   | No file  | `22bb12e13430`  |
| 1076   | No file  | `22bb12e13430`  |
| 1069   | No file  | `22bb12e13430`  |
| 1064   | No file  | `22bb12e13430`  |
| 1058   | No file  | `22bb12e13430`  |
| 1051   | No file  | `22bb12e13430`  |
| 1044   | No file  | `22bb12e13430`  |
| 1036   | No file  | `22bb12e13430`  |
| 1026   | No file  | `22bb12e13430`  |
| 1016   | No file  | `22bb12e13430`  |
| 1009   | No file  | `22bb12e13430`  |
| 1005   | No file  | `22bb12e13430`  |
| 1000   | No file  | `22bb12e13430`  |
| 998    | No file  | `22bb12e13430`  |
| 990    | No file  | `22bb12e13430`  |
| 979    | No file  | `22bb12e13430`  |
| 972    | No file  | `22bb12e13430`  |
| 963    | No file  | `22bb12e13430`  |
| 955    | No file  | `22bb12e13430`  |
| 946    | No file  | `22bb12e13430`  |
| 938    | No file  | `22bb12e13430`  |
| 927    | No file  | `22bb12e13430`  |
| 911    | No file  | `22bb12e13430`  |
| 904    | No file  | `22bb12e13430`  |
| 899    | No file  | `22bb12e13430`  |
| 894    | No file  | `22bb12e13430`  |
| 885    | No file  | `22bb12e13430`  |
| 879    | No file  | `22bb12e13430`  |
| 872    | No file  | `22bb12e13430`  |
| 864    | No file  | `22bb12e13430`  |
| 855    | No file  | `22bb12e13430`  |
| 853    | No file  | `22bb12e13430`  |
| 845    | No file  | `22bb12e13430`  |
| 837    | No file  | `22bb12e13430`  |
| 829    | No file  | `22bb12e13430`  |
| 822    | No file  | `22bb12e13430`  |
| 814    | No file  | `22bb12e13430`  |
| 805    | No file  | `22bb12e13430`  |
| 794    | No file  | `22bb12e13430`  |
| 787    | No file  | `22bb12e13430`  |
| 780    | No file  | `22bb12e13430`  |
| 771    | No file  | `22bb12e13430`  |
| 760    | No file  | `22bb12e13430`  |
| 748    | No file  | `22bb12e13430`  |
| 741    | No file  | `22bb12e13430`  |
| 736    | No file  | `22bb12e13430`  |
| 731    | No file  | `22bb12e13430`  |
| 723    | No file  | `22bb12e13430`  |
| 711    | No file  | `22bb12e13430`  |
| 707    | No file  | `22bb12e13430`  |
| 697    | No file  | `22bb12e13430`  |
| 689    | No file  | `22bb12e13430`  |
| 683    | No file  | `22bb12e13430`  |
| 678    | No file  | `22bb12e13430`  |
| 670    | No file  | `22bb12e13430`  |
| 661    | No file  | `22bb12e13430`  |
| 656    | No file  | `22bb12e13430`  |
| 652    | No file  | `22bb12e13430`  |
| 643    | No file  | `22bb12e13430`  |
| 637    | No file  | `22bb12e13430`  |
| 630    | No file  | `22bb12e13430`  |
| 627    | No file  | `22bb12e13430`  |
| 621    | No file  | `22bb12e13430`  |
| 617    | No file  | `22bb12e13430`  |
| 615    | No file  | `22bb12e13430`  |
| 606    | No file  | `22bb12e13430`  |
| 599    | No file  | `22bb12e13430`  |
| 592    | No file  | `22bb12e13430`  |
| 586    | No file  | `22bb12e13430`  |
| 577    | No file  | `22bb12e13430`  |
| 569    | No file  | `22bb12e13430`  |
| 561    | No file  | `22bb12e13430`  |
| 554    | No file  | `22bb12e13430`  |
| 542    | No file  | `22bb12e13430`  |
| 532    | No file  | `22bb12e13430`  |
| 531    | No file  | `22bb12e13430`  |
| 526    | No file  | `22bb12e13430`  |
| 521    | No file  | `22bb12e13430`  |
| 517    | No file  | `22bb12e13430`  |
| 510    | No file  | `22bb12e13430`  |
| 508    | No file  | `22bb12e13430`  |
| 504    | No file  | `22bb12e13430`  |
| 497    | No file  | `22bb12e13430`  |
| 491    | No file  | `22bb12e13430`  |
| 485    | No file  | `22bb12e13430`  |
| 478    | No file  | `22bb12e13430`  |
| 472    | No file  | `22bb12e13430`  |
| 466    | No file  | `22bb12e13430`  |
| 457    | No file  | `22bb12e13430`  |
| 452    | No file  | `22bb12e13430`  |
| 449    | No file  | `22bb12e13430`  |
| 435    | No file  | `22bb12e13430`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                              |
| --------------------- | -------- | ------------------------------------------------- |
| `languagedata_en.loc` | Optional | Character names (LOC type 6), skill names (type 10) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the character keys `kamasylvia_character_key`,
`odyllita_character_key` and `neutral_character_key` to u32. The sanctum key
`fierce_battle_key` grew with them. The hex in an `unknown_<hex>` name is the
offset in Layout 1.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (24 bytes)

| Offset  | Type | Field                    | Notes                                                                                   |
| ------- | ---- | ------------------------ | --------------------------------------------------------------------------------------- |
| `+0x00` | u32  | fierce_battle_key        | Sanctum key, `1` to `22` on client 3474                                                 |
| `+0x04` | u32  | kamasylvia_character_key | Kamasylvia's guardian character (Urugon, Old Mirumok, Fadus Archer); `0` on the gimmick rows |
| `+0x08` | u32  | odyllita_character_key   | O'dyllita's guardian character (Ahib Dark Champion, Turo Berserker, Khalk); `0` on the gimmick rows |
| `+0x0C` | u32  | neutral_character_key    | Neutral character: Faded Relic on the 20 sanctums, Mysterious Statue on the gimmick rows |
| `+0x10` | u8   | unknown_08               | `0` on keys `1` to `20`, `1` on the gimmick rows                                        |
| `+0x11` | u16  | skill_no                 | `skill.dbss` skill number of the sanctum buff, `62814` to `62828`                        |
| `+0x13` | u32  | name_ref                 | String table index of the Korean sanctum name                                           |
| `+0x17` | u8   | unknown_0f               | `0` on keys `1` to `20`, `1` on key `21`, `2` on key `22`                               |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                  |
| ------- | ------------------ | ------------ | ------------------------------------------------------ |
| `+0x00` | u32                | string_count | Number of strings; `22` on client 3474, one per row    |
| `+0x04` | pstr[string_count] | strings      | Wide Korean names in row order (`오네트 제1성소`)      |

## Layout 1

The sanctum key and the three character keys are u16.

### Row (16 bytes)

| Offset  | Type | Field                    | Notes                                                                                   |
| ------- | ---- | ------------------------ | --------------------------------------------------------------------------------------- |
| `+0x00` | u16  | fierce_battle_key | |
| `+0x02` | u16  | kamasylvia_character_key | |
| `+0x04` | u16  | odyllita_character_key | |
| `+0x06` | u16  | neutral_character_key | |
| `+0x08` | u8   | unknown_08 | |
| `+0x09` | u16  | skill_no | |
| `+0x0B` | u32  | name_ref | |
| `+0x0F` | u8   | unknown_0f | |

## Sanctums

Client 3474. The skill names are LOC type 10, which names these buffs by
their effect.

| Keys        | Korean names                          | Guardians (Kamasylvia, O'dyllita)                    | Skills            |
| ----------- | ------------------------------------- | ---------------------------------------------------- | ----------------- |
| `1` to `10` | `오네트 제1성소` to `오네트 제10성소` | Urugon, Ronin, Narc Brishka, Griffon, Old Mirumok, Fadus Archer, Shaman and Warrior; Ahib Salun Wolf Spearmaiden, Ahib Salun Bear Spearmaiden, Ahib Dark Champion | `62814` to `62820` |
| `11` to `20`| `오도어 제1성소` to `오도어 제10성소` | Fadus Archer, Shaman and Warrior; Olun's Golem, Ulutuka, Dark Knight, Khalk, Turo Berserker and the three Ahib | `62821` to `62827` |
| `21`        | `정령의 제단`                         | none; Mysterious Statue `21699`                       | `62828` Spirit's Blessing |
| `22`        | `해양 성소`                           | none; Mysterious Statue `21700`                       | `62828` Spirit's Blessing |

Keys `8` to `10` repeat the skills of `5` to `7`, and `18` to `20` those of
`15` to `17`.

## Field Names

The Rose War is newer than client 1784, so no sheet of the version 1784
server datasheets covers it; the names come from the client Lua and the
companion tables:

- `fierce_battle_key`: the Lua reads a sanctum with
  `ToClient_GetRoseWarFierceBattleObjectInfoWrapper(fierceBattleKey)` and
  loops keys `1` to `20` in the revive window (`panel_rosewar_deadmessage.luac`).
- The three character keys: [`rosewarnodemonsterinfostaicstatus.bss`](rosewarnodemonsterinfostaicstatus_bss.md)
  gives every character a tooltip image. The `+0x02` characters have
  `ElfWar_Kama_*` tooltips, the `+0x04` characters `ElfWar_Odyl_*` ones and
  the `+0x06` characters `ElfWar_Kama_Neutral_Tooltip` or
  `ElfWar_Odyl_Neutral_Tooltip` (`__eRoseWarTeam_Neutral` in the Lua).
- `skill_no`: `ToClient_GetRoseWarFierceBattleObjectSkillNo(fierceBattleKeyRaw)`
  feeds `getSkillStaticStatus(skillNo, 1)` for the sanctum tooltip's buff
  lines (`panel_rosewar_minimap_5.luac`).
- `name_ref`: the Lua shows `fierceBattleStaticStatusWrapper:getName()`;
  the strings are one Korean sanctum name per row.

## Notes

- The file is the same on clients 3002, 3251 and 3474, 828 bytes. It is
  not in the archives of client 1784.
- [`rosewarfiercebattlenodestaticstatus.bss`](rosewarfiercebattlenodestaticstatus_bss.md)
  links the sanctums, and the sanctum revive points of
  [`rosewarrevivepositionstaticstatus.bss`](rosewarrevivepositionstaticstatus_bss.md)
  use the same keys.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/rosewar_tables.py`,
  the key and the Korean name first.

## Open Questions

### The Two Gimmick Flags

`unknown_08` is `1` and `unknown_0f` `1` or `2` on the two gimmick rows
only. The radar Lua (`radar.luac`, client 3474) has two gimmick sanctum
icons, `radarType_RoseWarGimicAdrenalinFierceBattle` and
`radarType_RoseWarGimicConquestFierceBattle`, and the war log has
`_Occupy_GimicAdrenalinFierceBattle` and `_Occupy_GimicConquestFierceBattle`,
which reads as `unknown_0f` holding the gimmick kind, but no Lua ties a
value to either name.
