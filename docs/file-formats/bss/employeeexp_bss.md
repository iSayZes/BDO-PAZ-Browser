# `employeeexp.bss` Format

## Purpose

Sailor levelling table. One row per sailor (employee) and level holds the EXP
the sailor needs to reach the next level and, per employee ability, a dice
expression from the trailing string table (`1D2`, `1D5+30`) rolled for that
ability on level-up. The top level of each sailor has no growth and a
placeholder EXP value.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes  | Records | Row bytes |
| ------ | -------------- | ----------------- | ------ | ------- | --------- |
| 3      | 2743 and later | `employeeexp.bss` | 21,081 | 230 Row | 89        |
| 2      | 1340 to 2736   | `employeeexp.bss` | 19,237 | 230 Row | 81        |
| 1      | 1239 to 1338   | `employeeexp.bss` | 15,594 | 210 Row | 73        |

| Layout | File              | Known             | Unknown    |
| ------ | ----------------- | ----------------- | ---------- |
| 3      | `employeeexp.bss` | 21,077 B (100.0%) | 4 B (0.0%) |
| 2      | `employeeexp.bss` | 19,237 B (100.0%) | 0 B (0.0%) |
| 1      | `employeeexp.bss` | 15,594 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `21ea155fe9ed`  |
| 3561   | Layout 3 | `21ea155fe9ed`  |
| 3537   | Layout 3 | `21ea155fe9ed`  |
| 3483   | Layout 3 | `21ea155fe9ed`  |
| 3482   | Layout 3 | `21ea155fe9ed`  |
| 3474   | Layout 3 | `21ea155fe9ed`  |
| 3473   | Layout 3 | `21ea155fe9ed`  |
| 3464   | Layout 3 | `21ea155fe9ed`  |
| 3458   | Layout 3 | `21ea155fe9ed`  |
| 3454   | Layout 3 | `21ea155fe9ed`  |
| 3444   | Layout 3 | `21ea155fe9ed`  |
| 3435   | Layout 3 | `21ea155fe9ed`  |
| 3426   | Layout 3 | `21ea155fe9ed`  |
| 3418   | Layout 3 | `21ea155fe9ed`  |
| 3412   | Layout 3 | `21ea155fe9ed`  |
| 3402   | Layout 3 | `21ea155fe9ed`  |
| 3396   | Layout 3 | `21ea155fe9ed`  |
| 3387   | Layout 3 | `21ea155fe9ed`  |
| 3381   | Layout 3 | `21ea155fe9ed`  |
| 3373   | Layout 3 | `21ea155fe9ed`  |
| 3364   | Layout 3 | `21ea155fe9ed`  |
| 3356   | Layout 3 | `21ea155fe9ed`  |
| 3349   | Layout 3 | `21ea155fe9ed`  |
| 3342   | Layout 3 | `21ea155fe9ed`  |
| 3335   | Layout 3 | `21ea155fe9ed`  |
| 3326   | Layout 3 | `21ea155fe9ed`  |
| 3321   | Layout 3 | `21ea155fe9ed`  |
| 3314   | Layout 3 | `21ea155fe9ed`  |
| 3303   | Layout 3 | `21ea155fe9ed`  |
| 3302   | Layout 3 | `21ea155fe9ed`  |
| 3293   | Layout 3 | `21ea155fe9ed`  |
| 3283   | Layout 3 | `21ea155fe9ed`  |
| 3275   | Layout 3 | `21ea155fe9ed`  |
| 3267   | Layout 3 | `21ea155fe9ed`  |
| 3258   | Layout 3 | `21ea155fe9ed`  |
| 3251   | Layout 3 | `21ea155fe9ed`  |
| 3242   | Layout 3 | `21ea155fe9ed`  |
| 3235   | Layout 3 | `21ea155fe9ed`  |
| 3229   | Layout 3 | `21ea155fe9ed`  |
| 3212   | Layout 3 | `21ea155fe9ed`  |
| 3203   | Layout 3 | `21ea155fe9ed`  |
| 3193   | Layout 3 | `21ea155fe9ed`  |
| 3186   | Layout 3 | `21ea155fe9ed`  |
| 3177   | Layout 3 | `21ea155fe9ed`  |
| 3169   | Layout 3 | `21ea155fe9ed`  |
| 3158   | Layout 3 | `21ea155fe9ed`  |
| 3151   | Layout 3 | `21ea155fe9ed`  |
| 3144   | Layout 3 | `21ea155fe9ed`  |
| 3133   | Layout 3 | `21ea155fe9ed`  |
| 3125   | Layout 3 | `21ea155fe9ed`  |
| 3118   | Layout 3 | `21ea155fe9ed`  |
| 3111   | Layout 3 | `21ea155fe9ed`  |
| 3103   | Layout 3 | `21ea155fe9ed`  |
| 3095   | Layout 3 | `21ea155fe9ed`  |
| 3086   | Layout 3 | `21ea155fe9ed`  |
| 3072   | Layout 3 | `21ea155fe9ed`  |
| 3062   | Layout 3 | `21ea155fe9ed`  |
| 3052   | Layout 3 | `21ea155fe9ed`  |
| 3045   | Layout 3 | `21ea155fe9ed`  |
| 3037   | Layout 3 | `21ea155fe9ed`  |
| 3030   | Layout 3 | `21ea155fe9ed`  |
| 3021   | Layout 3 | `21ea155fe9ed`  |
| 3012   | Layout 3 | `21ea155fe9ed`  |
| 3002   | Layout 3 | `21ea155fe9ed`  |
| 2995   | Layout 3 | `21ea155fe9ed`  |
| 2987   | Layout 3 | `21ea155fe9ed`  |
| 2978   | Layout 3 | `21ea155fe9ed`  |
| 2970   | Layout 3 | `21ea155fe9ed`  |
| 2959   | Layout 3 | `21ea155fe9ed`  |
| 2951   | Layout 3 | `21ea155fe9ed`  |
| 2942   | Layout 3 | `21ea155fe9ed`  |
| 2935   | Layout 3 | `21ea155fe9ed`  |
| 2932   | Layout 3 | `21ea155fe9ed`  |
| 2923   | Layout 3 | `21ea155fe9ed`  |
| 2919   | Layout 3 | `21ea155fe9ed`  |
| 2907   | Layout 3 | `21ea155fe9ed`  |
| 2900   | Layout 3 | `21ea155fe9ed`  |
| 2891   | Layout 3 | `21ea155fe9ed`  |
| 2882   | Layout 3 | `21ea155fe9ed`  |
| 2872   | Layout 3 | `21ea155fe9ed`  |
| 2863   | Layout 3 | `21ea155fe9ed`  |
| 2855   | Layout 3 | `21ea155fe9ed`  |
| 2849   | Layout 3 | `21ea155fe9ed`  |
| 2844   | Layout 3 | `21ea155fe9ed`  |
| 2834   | Layout 3 | `21ea155fe9ed`  |
| 2825   | Layout 3 | `21ea155fe9ed`  |
| 2819   | Layout 3 | `21ea155fe9ed`  |
| 2811   | Layout 3 | `21ea155fe9ed`  |
| 2803   | Layout 3 | `21ea155fe9ed`  |
| 2794   | Layout 3 | `21ea155fe9ed`  |
| 2783   | Layout 3 | `21ea155fe9ed`  |
| 2774   | Layout 3 | `21ea155fe9ed`  |
| 2765   | Layout 3 | `21ea155fe9ed`  |
| 2756   | Layout 3 | `21ea155fe9ed`  |
| 2750   | Layout 3 | `21ea155fe9ed`  |
| 2743   | Layout 3 | `21ea155fe9ed`  |
| 2736   | Layout 2 | `21ea155fe9ed`  |
| 2726   | Layout 2 | `21ea155fe9ed`  |
| 2717   | Layout 2 | `21ea155fe9ed`  |
| 2709   | Layout 2 | `21ea155fe9ed`  |
| 2703   | Layout 2 | `21ea155fe9ed`  |
| 2695   | Layout 2 | `21ea155fe9ed`  |
| 2684   | Layout 2 | `21ea155fe9ed`  |
| 2672   | Layout 2 | `21ea155fe9ed`  |
| 2665   | Layout 2 | `21ea155fe9ed`  |
| 2657   | Layout 2 | `21ea155fe9ed`  |
| 2649   | Layout 2 | `21ea155fe9ed`  |
| 2644   | Layout 2 | `21ea155fe9ed`  |
| 2637   | Layout 2 | `21ea155fe9ed`  |
| 2629   | Layout 2 | `21ea155fe9ed`  |
| 2619   | Layout 2 | `21ea155fe9ed`  |
| 2612   | Layout 2 | `21ea155fe9ed`  |
| 2606   | Layout 2 | `21ea155fe9ed`  |
| 2602   | Layout 2 | `21ea155fe9ed`  |
| 2601   | Layout 2 | `21ea155fe9ed`  |
| 2592   | Layout 2 | `21ea155fe9ed`  |
| 2583   | Layout 2 | `21ea155fe9ed`  |
| 2575   | Layout 2 | `21ea155fe9ed`  |
| 2567   | Layout 2 | `21ea155fe9ed`  |
| 2560   | Layout 2 | `21ea155fe9ed`  |
| 2553   | Layout 2 | `21ea155fe9ed`  |
| 2545   | Layout 2 | `21ea155fe9ed`  |
| 2538   | Layout 2 | `21ea155fe9ed`  |
| 2529   | Layout 2 | `21ea155fe9ed`  |
| 2519   | Layout 2 | `21ea155fe9ed`  |
| 2513   | Layout 2 | `21ea155fe9ed`  |
| 2510   | Layout 2 | `21ea155fe9ed`  |
| 2507   | Layout 2 | `21ea155fe9ed`  |
| 2503   | Layout 2 | `21ea155fe9ed`  |
| 2498   | Layout 2 | `21ea155fe9ed`  |
| 2492   | Layout 2 | `21ea155fe9ed`  |
| 2487   | Layout 2 | `21ea155fe9ed`  |
| 2480   | Layout 2 | `21ea155fe9ed`  |
| 2474   | Layout 2 | `21ea155fe9ed`  |
| 2468   | Layout 2 | `21ea155fe9ed`  |
| 2460   | Layout 2 | `21ea155fe9ed`  |
| 2453   | Layout 2 | `21ea155fe9ed`  |
| 2444   | Layout 2 | `21ea155fe9ed`  |
| 2438   | Layout 2 | `21ea155fe9ed`  |
| 2434   | Layout 2 | `21ea155fe9ed`  |
| 2429   | Layout 2 | `21ea155fe9ed`  |
| 2421   | Layout 2 | `21ea155fe9ed`  |
| 2414   | Layout 2 | `21ea155fe9ed`  |
| 2407   | Layout 2 | `21ea155fe9ed`  |
| 2401   | Layout 2 | `21ea155fe9ed`  |
| 2397   | Layout 2 | `21ea155fe9ed`  |
| 2393   | Layout 2 | `21ea155fe9ed`  |
| 2384   | Layout 2 | `21ea155fe9ed`  |
| 2378   | Layout 2 | `21ea155fe9ed`  |
| 2372   | Layout 2 | `21ea155fe9ed`  |
| 2358   | Layout 2 | `21ea155fe9ed`  |
| 2352   | Layout 2 | `21ea155fe9ed`  |
| 2347   | Layout 2 | `21ea155fe9ed`  |
| 2343   | Layout 2 | `21ea155fe9ed`  |
| 2335   | Layout 2 | `21ea155fe9ed`  |
| 2327   | Layout 2 | `21ea155fe9ed`  |
| 2324   | Layout 2 | `21ea155fe9ed`  |
| 2319   | Layout 2 | `21ea155fe9ed`  |
| 2313   | Layout 2 | `21ea155fe9ed`  |
| 2308   | Layout 2 | `21ea155fe9ed`  |
| 2302   | Layout 2 | `21ea155fe9ed`  |
| 2295   | Layout 2 | `21ea155fe9ed`  |
| 2290   | Layout 2 | `21ea155fe9ed`  |
| 2284   | Layout 2 | `21ea155fe9ed`  |
| 2276   | Layout 2 | `21ea155fe9ed`  |
| 2269   | Layout 2 | `21ea155fe9ed`  |
| 2259   | Layout 2 | `21ea155fe9ed`  |
| 2250   | Layout 2 | `21ea155fe9ed`  |
| 2243   | Layout 2 | `21ea155fe9ed`  |
| 2235   | Layout 2 | `21ea155fe9ed`  |
| 2229   | Layout 2 | `21ea155fe9ed`  |
| 2224   | Layout 2 | `21ea155fe9ed`  |
| 2218   | Layout 2 | `21ea155fe9ed`  |
| 2215   | Layout 2 | `21ea155fe9ed`  |
| 2207   | Layout 2 | `21ea155fe9ed`  |
| 2203   | Layout 2 | `21ea155fe9ed`  |
| 2196   | Layout 2 | `21ea155fe9ed`  |
| 2192   | Layout 2 | `21ea155fe9ed`  |
| 2189   | Layout 2 | `21ea155fe9ed`  |
| 2183   | Layout 2 | `21ea155fe9ed`  |
| 2179   | Layout 2 | `21ea155fe9ed`  |
| 2171   | Layout 2 | `21ea155fe9ed`  |
| 2163   | Layout 2 | `21ea155fe9ed`  |
| 2156   | Layout 2 | `21ea155fe9ed`  |
| 2151   | Layout 2 | `21ea155fe9ed`  |
| 2147   | Layout 2 | `21ea155fe9ed`  |
| 2142   | Layout 2 | `21ea155fe9ed`  |
| 2138   | Layout 2 | `21ea155fe9ed`  |
| 2134   | Layout 2 | `21ea155fe9ed`  |
| 2130   | Layout 2 | `21ea155fe9ed`  |
| 2122   | Layout 2 | `21ea155fe9ed`  |
| 2107   | Layout 2 | `21ea155fe9ed`  |
| 2098   | Layout 2 | `21ea155fe9ed`  |
| 2089   | Layout 2 | `21ea155fe9ed`  |
| 2081   | Layout 2 | `21ea155fe9ed`  |
| 2073   | Layout 2 | `21ea155fe9ed`  |
| 2067   | Layout 2 | `21ea155fe9ed`  |
| 2063   | Layout 2 | `21ea155fe9ed`  |
| 2059   | Layout 2 | `21ea155fe9ed`  |
| 2052   | Layout 2 | `21ea155fe9ed`  |
| 2044   | Layout 2 | `21ea155fe9ed`  |
| 2039   | Layout 2 | `21ea155fe9ed`  |
| 2032   | Layout 2 | `21ea155fe9ed`  |
| 2025   | Layout 2 | `21ea155fe9ed`  |
| 2011   | Layout 2 | `21ea155fe9ed`  |
| 2005   | Layout 2 | `21ea155fe9ed`  |
| 2000   | Layout 2 | `21ea155fe9ed`  |
| 1996   | Layout 2 | `21ea155fe9ed`  |
| 1991   | Layout 2 | `21ea155fe9ed`  |
| 1985   | Layout 2 | `21ea155fe9ed`  |
| 1980   | Layout 2 | `21ea155fe9ed`  |
| 1969   | Layout 2 | `21ea155fe9ed`  |
| 1964   | Layout 2 | `21ea155fe9ed`  |
| 1958   | Layout 2 | `21ea155fe9ed`  |
| 1950   | Layout 2 | `21ea155fe9ed`  |
| 1945   | Layout 2 | `21ea155fe9ed`  |
| 1937   | Layout 2 | `21ea155fe9ed`  |
| 1933   | Layout 2 | `21ea155fe9ed`  |
| 1927   | Layout 2 | `21ea155fe9ed`  |
| 1921   | Layout 2 | `21ea155fe9ed`  |
| 1914   | Layout 2 | `21ea155fe9ed`  |
| 1908   | Layout 2 | `21ea155fe9ed`  |
| 1897   | Layout 2 | `21ea155fe9ed`  |
| 1892   | Layout 2 | `21ea155fe9ed`  |
| 1886   | Layout 2 | `21ea155fe9ed`  |
| 1881   | Layout 2 | `21ea155fe9ed`  |
| 1871   | Layout 2 | `21ea155fe9ed`  |
| 1866   | Layout 2 | `21ea155fe9ed`  |
| 1862   | Layout 2 | `21ea155fe9ed`  |
| 1854   | Layout 2 | `21ea155fe9ed`  |
| 1846   | Layout 2 | `21ea155fe9ed`  |
| 1838   | Layout 2 | `21ea155fe9ed`  |
| 1832   | Layout 2 | `21ea155fe9ed`  |
| 1826   | Layout 2 | `21ea155fe9ed`  |
| 1822   | Layout 2 | `21ea155fe9ed`  |
| 1818   | Layout 2 | `21ea155fe9ed`  |
| 1804   | Layout 2 | `21ea155fe9ed`  |
| 1794   | Layout 2 | `21ea155fe9ed`  |
| 1790   | Layout 2 | `21ea155fe9ed`  |
| 1784   | Layout 2 | `21ea155fe9ed`  |
| 1774   | Layout 2 | `21ea155fe9ed`  |
| 1771   | Layout 2 | `21ea155fe9ed`  |
| 1762   | Layout 2 | `21ea155fe9ed`  |
| 1759   | Layout 2 | `21ea155fe9ed`  |
| 1754   | Layout 2 | `21ea155fe9ed`  |
| 1749   | Layout 2 | `21ea155fe9ed`  |
| 1743   | Layout 2 | `21ea155fe9ed`  |
| 1737   | Layout 2 | `21ea155fe9ed`  |
| 1731   | Layout 2 | `21ea155fe9ed`  |
| 1725   | Layout 2 | `21ea155fe9ed`  |
| 1717   | Layout 2 | `21ea155fe9ed`  |
| 1710   | Layout 2 | `21ea155fe9ed`  |
| 1704   | Layout 2 | `21ea155fe9ed`  |
| 1698   | Layout 2 | `21ea155fe9ed`  |
| 1690   | Layout 2 | `21ea155fe9ed`  |
| 1685   | Layout 2 | `21ea155fe9ed`  |
| 1680   | Layout 2 | `21ea155fe9ed`  |
| 1674   | Layout 2 | `21ea155fe9ed`  |
| 1668   | Layout 2 | `21ea155fe9ed`  |
| 1659   | Layout 2 | `21ea155fe9ed`  |
| 1649   | Layout 2 | `21ea155fe9ed`  |
| 1642   | Layout 2 | `21ea155fe9ed`  |
| 1636   | Layout 2 | `21ea155fe9ed`  |
| 1628   | Layout 2 | `21ea155fe9ed`  |
| 1622   | Layout 2 | `21ea155fe9ed`  |
| 1614   | Layout 2 | `21ea155fe9ed`  |
| 1608   | Layout 2 | `21ea155fe9ed`  |
| 1602   | Layout 2 | `21ea155fe9ed`  |
| 1598   | Layout 2 | `21ea155fe9ed`  |
| 1594   | Layout 2 | `21ea155fe9ed`  |
| 1590   | Layout 2 | `21ea155fe9ed`  |
| 1587   | Layout 2 | `21ea155fe9ed`  |
| 1584   | Layout 2 | `21ea155fe9ed`  |
| 1579   | Layout 2 | `21ea155fe9ed`  |
| 1572   | Layout 2 | `21ea155fe9ed`  |
| 1565   | Layout 2 | `21ea155fe9ed`  |
| 1559   | Layout 2 | `21ea155fe9ed`  |
| 1554   | Layout 2 | `21ea155fe9ed`  |
| 1547   | Layout 2 | `21ea155fe9ed`  |
| 1537   | Layout 2 | `21ea155fe9ed`  |
| 1529   | Layout 2 | `21ea155fe9ed`  |
| 1524   | Layout 2 | `21ea155fe9ed`  |
| 1519   | Layout 2 | `21ea155fe9ed`  |
| 1509   | Layout 2 | `21ea155fe9ed`  |
| 1506   | Layout 2 | `21ea155fe9ed`  |
| 1504   | Layout 2 | `21ea155fe9ed`  |
| 1500   | Layout 2 | `21ea155fe9ed`  |
| 1493   | Layout 2 | `21ea155fe9ed`  |
| 1489   | Layout 2 | `21ea155fe9ed`  |
| 1485   | Layout 2 | `21ea155fe9ed`  |
| 1481   | Layout 2 | `21ea155fe9ed`  |
| 1474   | Layout 2 | `21ea155fe9ed`  |
| 1466   | Layout 2 | `21ea155fe9ed`  |
| 1462   | Layout 2 | `21ea155fe9ed`  |
| 1459   | Layout 2 | `21ea155fe9ed`  |
| 1453   | Layout 2 | `21ea155fe9ed`  |
| 1450   | Layout 2 | `21ea155fe9ed`  |
| 1445   | Layout 2 | `21ea155fe9ed`  |
| 1439   | Layout 2 | `21ea155fe9ed`  |
| 1433   | Layout 2 | `21ea155fe9ed`  |
| 1430   | Layout 2 | `21ea155fe9ed`  |
| 1426   | Layout 2 | `21ea155fe9ed`  |
| 1421   | Layout 2 | `21ea155fe9ed`  |
| 1417   | Layout 2 | `21ea155fe9ed`  |
| 1416   | Layout 2 | `21ea155fe9ed`  |
| 1409   | Layout 2 | `21ea155fe9ed`  |
| 1405   | Layout 2 | `21ea155fe9ed`  |
| 1401   | Layout 2 | `21ea155fe9ed`  |
| 1396   | Layout 2 | `21ea155fe9ed`  |
| 1391   | Layout 2 | `21ea155fe9ed`  |
| 1390   | Layout 2 | `21ea155fe9ed`  |
| 1386   | Layout 2 | `21ea155fe9ed`  |
| 1381   | Layout 2 | `21ea155fe9ed`  |
| 1379   | Layout 2 | `21ea155fe9ed`  |
| 1372   | Layout 2 | `21ea155fe9ed`  |
| 1366   | Layout 2 | `21ea155fe9ed`  |
| 1364   | Layout 2 | `21ea155fe9ed`  |
| 1363   | Layout 2 | `21ea155fe9ed`  |
| 1360   | Layout 2 | `21ea155fe9ed`  |
| 1358   | Layout 2 | `21ea155fe9ed`  |
| 1355   | Layout 2 | `21ea155fe9ed`  |
| 1351   | Layout 2 | `21ea155fe9ed`  |
| 1348   | Layout 2 | `21ea155fe9ed`  |
| 1346   | Layout 2 | `21ea155fe9ed`  |
| 1341   | Layout 2 | `21ea155fe9ed`  |
| 1340   | Layout 2 | `21ea155fe9ed`  |
| 1338   | Layout 1 | `21ea155fe9ed`  |
| 1335   | Layout 1 | `21ea155fe9ed`  |
| 1333   | Layout 1 | `21ea155fe9ed`  |
| 1329   | Layout 1 | `21ea155fe9ed`  |
| 1327   | Layout 1 | `21ea155fe9ed`  |
| 1324   | Layout 1 | `21ea155fe9ed`  |
| 1321   | Layout 1 | `21ea155fe9ed`  |
| 1319   | Layout 1 | `21ea155fe9ed`  |
| 1318   | Layout 1 | `21ea155fe9ed`  |
| 1316   | Layout 1 | `21ea155fe9ed`  |
| 1313   | Layout 1 | `21ea155fe9ed`  |
| 1311   | Layout 1 | `21ea155fe9ed`  |
| 1309   | Layout 1 | `21ea155fe9ed`  |
| 1304   | Layout 1 | `21ea155fe9ed`  |
| 1292   | Layout 1 | `21ea155fe9ed`  |
| 1286   | Layout 1 | `21ea155fe9ed`  |
| 1280   | Layout 1 | `21ea155fe9ed`  |
| 1276   | Layout 1 | `21ea155fe9ed`  |
| 1267   | Layout 1 | `21ea155fe9ed`  |
| 1261   | Layout 1 | `21ea155fe9ed`  |
| 1256   | Layout 1 | `21ea155fe9ed`  |
| 1250   | Layout 1 | `21ea155fe9ed`  |
| 1246   | Layout 1 | `21ea155fe9ed`  |
| 1239   | Layout 1 | `21ea155fe9ed`  |
| 1230   | No file  | `21ea155fe9ed`  |
| 1226   | No file  | `21ea155fe9ed`  |
| 1220   | No file  | `21ea155fe9ed`  |
| 1217   | No file  | `21ea155fe9ed`  |
| 1211   | No file  | `21ea155fe9ed`  |
| 1210   | No file  | `21ea155fe9ed`  |
| 1208   | No file  | `21ea155fe9ed`  |
| 1203   | No file  | `21ea155fe9ed`  |
| 1197   | No file  | `21ea155fe9ed`  |
| 1194   | No file  | `21ea155fe9ed`  |
| 1192   | No file  | `21ea155fe9ed`  |
| 1187   | No file  | `21ea155fe9ed`  |
| 1183   | No file  | `21ea155fe9ed`  |
| 1177   | No file  | `21ea155fe9ed`  |
| 1173   | No file  | `21ea155fe9ed`  |
| 1167   | No file  | `21ea155fe9ed`  |
| 1164   | No file  | `21ea155fe9ed`  |
| 1156   | No file  | `21ea155fe9ed`  |
| 1149   | No file  | `21ea155fe9ed`  |
| 1144   | No file  | `21ea155fe9ed`  |
| 1137   | No file  | `21ea155fe9ed`  |
| 1132   | No file  | `21ea155fe9ed`  |
| 1127   | No file  | `21ea155fe9ed`  |
| 1122   | No file  | `21ea155fe9ed`  |
| 1118   | No file  | `21ea155fe9ed`  |
| 1114   | No file  | `21ea155fe9ed`  |
| 1109   | No file  | `21ea155fe9ed`  |
| 1102   | No file  | `21ea155fe9ed`  |
| 1096   | No file  | `21ea155fe9ed`  |
| 1088   | No file  | `21ea155fe9ed`  |
| 1081   | No file  | `21ea155fe9ed`  |
| 1076   | No file  | `21ea155fe9ed`  |
| 1069   | No file  | `21ea155fe9ed`  |
| 1064   | No file  | `21ea155fe9ed`  |
| 1058   | No file  | `21ea155fe9ed`  |
| 1051   | No file  | `21ea155fe9ed`  |
| 1044   | No file  | `21ea155fe9ed`  |
| 1036   | No file  | `21ea155fe9ed`  |
| 1026   | No file  | `21ea155fe9ed`  |
| 1016   | No file  | `21ea155fe9ed`  |
| 1009   | No file  | `21ea155fe9ed`  |
| 1005   | No file  | `21ea155fe9ed`  |
| 1000   | No file  | `21ea155fe9ed`  |
| 998    | No file  | `21ea155fe9ed`  |
| 990    | No file  | `21ea155fe9ed`  |
| 979    | No file  | `21ea155fe9ed`  |
| 972    | No file  | `21ea155fe9ed`  |
| 963    | No file  | `21ea155fe9ed`  |
| 955    | No file  | `21ea155fe9ed`  |
| 946    | No file  | `21ea155fe9ed`  |
| 938    | No file  | `21ea155fe9ed`  |
| 927    | No file  | `21ea155fe9ed`  |
| 911    | No file  | `21ea155fe9ed`  |
| 904    | No file  | `21ea155fe9ed`  |
| 899    | No file  | `21ea155fe9ed`  |
| 894    | No file  | `21ea155fe9ed`  |
| 885    | No file  | `21ea155fe9ed`  |
| 879    | No file  | `21ea155fe9ed`  |
| 872    | No file  | `21ea155fe9ed`  |
| 864    | No file  | `21ea155fe9ed`  |
| 855    | No file  | `21ea155fe9ed`  |
| 853    | No file  | `21ea155fe9ed`  |
| 845    | No file  | `21ea155fe9ed`  |
| 837    | No file  | `21ea155fe9ed`  |
| 829    | No file  | `21ea155fe9ed`  |
| 822    | No file  | `21ea155fe9ed`  |
| 814    | No file  | `21ea155fe9ed`  |
| 805    | No file  | `21ea155fe9ed`  |
| 794    | No file  | `21ea155fe9ed`  |
| 787    | No file  | `21ea155fe9ed`  |
| 780    | No file  | `21ea155fe9ed`  |
| 771    | No file  | `21ea155fe9ed`  |
| 760    | No file  | `21ea155fe9ed`  |
| 748    | No file  | `21ea155fe9ed`  |
| 741    | No file  | `21ea155fe9ed`  |
| 736    | No file  | `21ea155fe9ed`  |
| 731    | No file  | `21ea155fe9ed`  |
| 723    | No file  | `21ea155fe9ed`  |
| 711    | No file  | `21ea155fe9ed`  |
| 707    | No file  | `21ea155fe9ed`  |
| 697    | No file  | `21ea155fe9ed`  |
| 689    | No file  | `21ea155fe9ed`  |
| 683    | No file  | `21ea155fe9ed`  |
| 678    | No file  | `21ea155fe9ed`  |
| 670    | No file  | `21ea155fe9ed`  |
| 661    | No file  | `21ea155fe9ed`  |
| 656    | No file  | `21ea155fe9ed`  |
| 652    | No file  | `21ea155fe9ed`  |
| 643    | No file  | `21ea155fe9ed`  |
| 637    | No file  | `21ea155fe9ed`  |
| 630    | No file  | `21ea155fe9ed`  |
| 627    | No file  | `21ea155fe9ed`  |
| 621    | No file  | `21ea155fe9ed`  |
| 617    | No file  | `21ea155fe9ed`  |
| 615    | No file  | `21ea155fe9ed`  |
| 606    | No file  | `21ea155fe9ed`  |
| 599    | No file  | `21ea155fe9ed`  |
| 592    | No file  | `21ea155fe9ed`  |
| 586    | No file  | `21ea155fe9ed`  |
| 577    | No file  | `21ea155fe9ed`  |
| 569    | No file  | `21ea155fe9ed`  |
| 561    | No file  | `21ea155fe9ed`  |
| 554    | No file  | `21ea155fe9ed`  |
| 542    | No file  | `21ea155fe9ed`  |
| 532    | No file  | `21ea155fe9ed`  |
| 531    | No file  | `21ea155fe9ed`  |
| 526    | No file  | `21ea155fe9ed`  |
| 521    | No file  | `21ea155fe9ed`  |
| 517    | No file  | `21ea155fe9ed`  |
| 510    | No file  | `21ea155fe9ed`  |
| 508    | No file  | `21ea155fe9ed`  |
| 504    | No file  | `21ea155fe9ed`  |
| 497    | No file  | `21ea155fe9ed`  |
| 491    | No file  | `21ea155fe9ed`  |
| 485    | No file  | `21ea155fe9ed`  |
| 478    | No file  | `21ea155fe9ed`  |
| 472    | No file  | `21ea155fe9ed`  |
| 466    | No file  | `21ea155fe9ed`  |
| 457    | No file  | `21ea155fe9ed`  |
| 452    | No file  | `21ea155fe9ed`  |
| 449    | No file  | `21ea155fe9ed`  |
| 435    | No file  | `21ea155fe9ed`  |

<!-- versions:end -->

## Companion Files

The format is self-contained: no offset table, the dice text lives in the
file's own string table.

| File                       | Required | Role                                                                                 |
| -------------------------- | -------- | ------------------------------------------------------------------------------------ |
| `employeestaticstatus.bss` | Optional | Same 230 `(level, employee_key)` keys; its rows link `employee_key` to the sailor's character key |

All multi-byte values are little-endian.

## Layout 3

### File Layout

The shared PABR string table tail of `npcsimply.bss` and `plantexchangegroup.bss`
(`_common/pabr_strings.py`), with one empty u32 between the rows and the table.

| Offset              | Type         | Field              | Notes                                                                         |
| ------------------- | ------------ | ------------------ | ----------------------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                                                                  |
| `+0x04`             | u32          | count              | Number of rows; 230 on client 3458 (23 sailors x 10 levels)                   |
| `+0x08`             | Row[count]   | rows               | See Row                                                                       |
| `rows+0x00`         | u32          | unknown_after_rows | Always `0`; read as an empty counted table, like the `exploration.bss` footer |
| `rows+0x04`         | String Table | string_table       | See String Table                                                              |
| `string_table+0x00` | u32          | string_table_start | Offset of the string table; equals the end of `unknown_after_rows`            |
| `string_table+0x04` | u32          | zero               | Always 0                                                                      |

The file tiles with no gaps: the rows end 4 bytes before `string_table_start`,
and the string table ends exactly at EOF - 8. The parser rejects a file where
this does not hold, since every field would then be suspect. Earlier versions
of this doc called `unknown_after_rows` `footer`.

Rows run level by level (all level 1 rows, then level 2, ...); inside a level
the `employee_key` order is 23 down to 8, then 1 up to 7.

### Row (89 bytes)

Fields are unaligned.

| Offset  | Type    | Field             | Notes                                                                                                                      |
| ------- | ------- | ----------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `+0x00` | u8      | category          | `0` (Sailor) on every row of every client, as in `employeestaticstatus.bss` |
| `+0x01` | u16     | level             | 1 to 10                                                                                                                    |
| `+0x03` | u16     | employee_key      | Sailor key, 1 to 23; together with `level` unique per row                                                                  |
| `+0x05` | i64     | exp_to_next_level | EXP from this level to the next; `1000` on level 10, see Notes. The highest value is `631800` on every client |
| `+0x0D` | u32[19] | growth_ref        | String table index per employee ability (slot = ability index 0 to 18); `0` is the empty string, the ability does not grow |

### String Table (variable: 4 bytes + strings)

41 strings on client 3458. Index 0 is the empty string, every other entry is a
dice expression `<n>D<sides>` with an optional `+<bonus>` (`1D1`, `1D3+7`,
`1D15+25`). All are stored wide (UTF-16LE).

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | 41 on client 3458   |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries |

## Layout 2

On client 1784 `growth_ref` holds 17 slots (abilities 0 to 16), so the row
is 81 bytes, and the string table follows the rows with no
`unknown_after_rows`. The File Layout and the Row differ from Layout 3.

### File Layout

| Offset              | Type         | Field              | Notes                                                |
| ------------------- | ------------ | ------------------ | ---------------------------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                                         |
| `+0x04`             | u32          | count              | 230 on client 1784                                   |
| `+0x08`             | Row[count]   | rows               | See Row                                              |
| `rows+0x00`         | String Table | string_table       |                                                      |
| `string_table+0x00` | u32          | string_table_start | Offset of the string table; equals the end of `rows` |
| `string_table+0x04` | u32          | zero               |                                                      |

### Row (81 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | category | |
| `+0x01` | u16 | level | |
| `+0x03` | u16 | employee_key | |
| `+0x05` | i64 | exp_to_next_level | |
| `+0x0D` | u32[17] | growth_ref | Slots 0 to 16 |

On client 1784 every slot but 15 holds the same strings as on client 3473,
and `exp_to_next_level` is the same on every row.

## Layout 1

`growth_ref` holds 15 slots.

### Row (73 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u8 | category | |
| `+0x01` | u16 | level | |
| `+0x03` | u16 | employee_key | |
| `+0x05` | i64 | exp_to_next_level | |
| `+0x0D` | u32[15] | growth_ref | Slots 0 to 14 |

## Growth by Ability

Only seven ability slots are used on client 3458:

| Ability index | Rows using it | Notes                                                                                   |
| ------------- | ------------- | --------------------------------------------------------------------------------------- |
| 6, 7          | 207           | Endurance, Wits; every row below the top level                                          |
| 8, 9          | 201           | Awareness, Strength; every row below the top level except sailor 18 on levels 1, 2, 4, 5, 7 and 8 |
| 14, 15, 16    | 36            | Focus, Force, Vision; sailors 5, 8, 15 and 20 only; Vision also rolls large dice (`1D5+30`, `1D15+25`)|

The names come from `employeestaticstatus.bss`, where they are checked
against the Manage Sailors window (see that doc). The client Lua names the
abilities (`__eEmployeeAbility_Servant_*` and others) but their numbers live
in the game binary, so the link is that every growing type is one the
`employeestaticstatus.bss` row of the same sailor and level has, and the
level 6 checks in the Notes, where base plus these dice gives the window's
value stat by stat.

## EXP Curves

Every sailor follows one of four curves on client 3458 (level 1 to 9, then the
level 10 placeholder):

| Level 1 EXP | Levels 1 to 9                                                         | Sailors                                   |
| ----------- | --------------------------------------------------------------------- | ----------------------------------------- |
| 700         | 700, 1050, 1575, 3150, 6300, 12600, 37800, 113400, 340200             | 2, 11, 13                                 |
| 1000        | 1000, 1500, 2250, 4500, 9000, 18000, 54000, 162000, 486000            | 1, 4, 7, 10, 17, 19, 21                   |
| 1000        | Same as above but level 9 is 388800                                   | 22, 23                                    |
| 1300        | 1300, 1950, 2925, 5850, 11700, 23400, 70200, 210600, 631800           | 3, 5, 6, 8, 9, 12, 14, 15, 16, 18, 20     |

Each curve steps x1.5, x1.5, x2, x2, x2, x3, x3, x3 from level 1.

## Field Names

The names were checked in the game code of client 1784, whose loader reads
the `Employee_Exp` sheet: `Category`, `Type` (`employee_key`), `Level`,
`MaxToExp` (`exp_to_next_level`, read as an i64) and `param0` to `param16`
(`growth_ref`).

## Notes

- The game calls employees sailors: `employeename.dbss` holds sailor names
  (Guile, Tails), and the client Lua (`panel_window_sailormanager_all*.luac`)
  reads them through `ToClient_getEmployeeWrapperByIndex`, `getLevel` and
  `getExperienceRate`.
- `employee_key` maps to a character key through `employeestaticstatus.bss`:
  sailors 1 to 20 are the plain `Sailor` NPCs 59053 to 59072, 21 is Arkahn
  (59101), 22 is Hetario (59227) and 23 is Pacuna (59228). Every level row of a
  sailor there carries the same character key, which is why `employee_key` is
  the sailor and `level` the level, not the other way round.
- Level 10 is the top level: it is the last row of every sailor, its
  `exp_to_next_level` is `1000` for all 23 sailors, which breaks every curve,
  and it has no growth dice. Read as a placeholder.
- The abilities that grow are always a subset of the abilities the same
  `(level, employee_key)` row of `employeestaticstatus.bss` gives a nonzero
  value. That file stores abilities as `[u8 ability index][u32 value]` pairs
  using the same indices 0 to 18, with 19 as the empty slot; this is what ties
  `growth_ref` slot N to ability index N.
- The dice are rolls added to the ability on each level-up, one point = 0.1%
  (stored `1000` in `employeestaticstatus.bss`). The row for level N is
  rolled when reaching level N + 1, and the static file keeps the level 1
  base on every level. Checked in game on two level 6 sailors (2026-10-06):
  base plus the level 1 to 5 dice gives the window's value on all eight
  ship stats, e.g. Confident (`9`) Awareness 3.0% plus
  `1D2+2, 1D2+2, 1D3+2, 1D2+3, 1D2+3` (1.7 to 2.3) reads 5.0%, and
  Treasure-Seeking (`7`) Awareness 4.0% plus `1, 1, 1D2+1, 1D2, 1D2` (0.6
  to 0.9) reads 4.7%.

## Open Questions

### unknown_after_rows

The zero u32 between the rows and the string table came with client 2743, the
client on which [`employeestaticstatus.bss`](employeestaticstatus_bss.md) got
its First Mate list behind the sailor rows. It may be the row count of the
same second list, with no First Mate row in it. A patch that gives First Mates
EXP rows would show it.

### Sailor Names

The table shows `employee_key`. A name column needs the character key from
`employeestaticstatus.bss` (a shared sailor key to character lookup) and LOC
type 6 for that key.
