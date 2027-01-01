# `autoquest.bss` Format

## Purpose

Quests with an auto quest type. Each row is one quest, by main and sub ID,
and a type of 0, 1 or 2. The table is the `AutoQuest_Table` developer sheet.
Client 2995 is the last one with the file.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File            | Bytes | Records | Row bytes |
| ------ | ------------- | --------------- | ----- | ------- | --------- |
| 3      | 805 and later | `autoquest.bss` | 4,073 | 193 Row | 21        |
| 2      | 485 to 794    | `autoquest.bss` | 4,057 | 193 Row | 21        |
| 1      | 472 to 478    | `autoquest.bss` | 969   | 193 Row | 5         |

| Layout | File            | Known          | Unknown         |
| ------ | --------------- | -------------- | --------------- |
| 3      | `autoquest.bss` | 985 B (24.2%)  | 3,088 B (75.8%) |
| 2      | `autoquest.bss` | 969 B (23.9%)  | 3,088 B (76.1%) |
| 1      | `autoquest.bss` | 969 B (100.0%) | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `15cba2017097`  |
| 3561   | No file  | `15cba2017097`  |
| 3537   | No file  | `15cba2017097`  |
| 3483   | No file  | `15cba2017097`  |
| 3482   | No file  | `15cba2017097`  |
| 3474   | No file  | `15cba2017097`  |
| 3473   | No file  | `15cba2017097`  |
| 3464   | No file  | `15cba2017097`  |
| 3458   | No file  | `15cba2017097`  |
| 3454   | No file  | `15cba2017097`  |
| 3444   | No file  | `15cba2017097`  |
| 3435   | No file  | `15cba2017097`  |
| 3426   | No file  | `15cba2017097`  |
| 3418   | No file  | `15cba2017097`  |
| 3412   | No file  | `15cba2017097`  |
| 3402   | No file  | `15cba2017097`  |
| 3396   | No file  | `15cba2017097`  |
| 3387   | No file  | `15cba2017097`  |
| 3381   | No file  | `15cba2017097`  |
| 3373   | No file  | `15cba2017097`  |
| 3364   | No file  | `15cba2017097`  |
| 3356   | No file  | `15cba2017097`  |
| 3349   | No file  | `15cba2017097`  |
| 3342   | No file  | `15cba2017097`  |
| 3335   | No file  | `15cba2017097`  |
| 3326   | No file  | `15cba2017097`  |
| 3321   | No file  | `15cba2017097`  |
| 3314   | No file  | `15cba2017097`  |
| 3303   | No file  | `15cba2017097`  |
| 3302   | No file  | `15cba2017097`  |
| 3293   | No file  | `15cba2017097`  |
| 3283   | No file  | `15cba2017097`  |
| 3275   | No file  | `15cba2017097`  |
| 3267   | No file  | `15cba2017097`  |
| 3258   | No file  | `15cba2017097`  |
| 3251   | No file  | `15cba2017097`  |
| 3242   | No file  | `15cba2017097`  |
| 3235   | No file  | `15cba2017097`  |
| 3229   | No file  | `15cba2017097`  |
| 3212   | No file  | `15cba2017097`  |
| 3203   | No file  | `15cba2017097`  |
| 3193   | No file  | `15cba2017097`  |
| 3186   | No file  | `15cba2017097`  |
| 3177   | No file  | `15cba2017097`  |
| 3169   | No file  | `15cba2017097`  |
| 3158   | No file  | `15cba2017097`  |
| 3151   | No file  | `15cba2017097`  |
| 3144   | No file  | `15cba2017097`  |
| 3133   | No file  | `15cba2017097`  |
| 3125   | No file  | `15cba2017097`  |
| 3118   | No file  | `15cba2017097`  |
| 3111   | No file  | `15cba2017097`  |
| 3103   | No file  | `15cba2017097`  |
| 3095   | No file  | `15cba2017097`  |
| 3086   | No file  | `15cba2017097`  |
| 3072   | No file  | `15cba2017097`  |
| 3062   | No file  | `15cba2017097`  |
| 3052   | No file  | `15cba2017097`  |
| 3045   | No file  | `15cba2017097`  |
| 3037   | No file  | `15cba2017097`  |
| 3030   | No file  | `15cba2017097`  |
| 3021   | No file  | `15cba2017097`  |
| 3012   | No file  | `15cba2017097`  |
| 3002   | No file  | `15cba2017097`  |
| 2995   | Layout 3 | `15cba2017097`  |
| 2987   | Layout 3 | `15cba2017097`  |
| 2978   | Layout 3 | `15cba2017097`  |
| 2970   | Layout 3 | `15cba2017097`  |
| 2959   | Layout 3 | `15cba2017097`  |
| 2951   | Layout 3 | `15cba2017097`  |
| 2942   | Layout 3 | `15cba2017097`  |
| 2935   | Layout 3 | `15cba2017097`  |
| 2932   | Layout 3 | `15cba2017097`  |
| 2923   | Layout 3 | `15cba2017097`  |
| 2919   | Layout 3 | `15cba2017097`  |
| 2907   | Layout 3 | `15cba2017097`  |
| 2900   | Layout 3 | `15cba2017097`  |
| 2891   | Layout 3 | `15cba2017097`  |
| 2882   | Layout 3 | `15cba2017097`  |
| 2872   | Layout 3 | `15cba2017097`  |
| 2863   | Layout 3 | `15cba2017097`  |
| 2855   | Layout 3 | `15cba2017097`  |
| 2849   | Layout 3 | `15cba2017097`  |
| 2844   | Layout 3 | `15cba2017097`  |
| 2834   | Layout 3 | `15cba2017097`  |
| 2825   | Layout 3 | `15cba2017097`  |
| 2819   | Layout 3 | `15cba2017097`  |
| 2811   | Layout 3 | `15cba2017097`  |
| 2803   | Layout 3 | `15cba2017097`  |
| 2794   | Layout 3 | `15cba2017097`  |
| 2783   | Layout 3 | `15cba2017097`  |
| 2774   | Layout 3 | `15cba2017097`  |
| 2765   | Layout 3 | `15cba2017097`  |
| 2756   | Layout 3 | `15cba2017097`  |
| 2750   | Layout 3 | `15cba2017097`  |
| 2743   | Layout 3 | `15cba2017097`  |
| 2736   | Layout 3 | `15cba2017097`  |
| 2726   | Layout 3 | `15cba2017097`  |
| 2717   | Layout 3 | `15cba2017097`  |
| 2709   | Layout 3 | `15cba2017097`  |
| 2703   | Layout 3 | `15cba2017097`  |
| 2695   | Layout 3 | `15cba2017097`  |
| 2684   | Layout 3 | `15cba2017097`  |
| 2672   | Layout 3 | `15cba2017097`  |
| 2665   | Layout 3 | `15cba2017097`  |
| 2657   | Layout 3 | `15cba2017097`  |
| 2649   | Layout 3 | `15cba2017097`  |
| 2644   | Layout 3 | `15cba2017097`  |
| 2637   | Layout 3 | `15cba2017097`  |
| 2629   | Layout 3 | `15cba2017097`  |
| 2619   | Layout 3 | `15cba2017097`  |
| 2612   | Layout 3 | `15cba2017097`  |
| 2606   | Layout 3 | `15cba2017097`  |
| 2602   | Layout 3 | `15cba2017097`  |
| 2601   | Layout 3 | `15cba2017097`  |
| 2592   | Layout 3 | `15cba2017097`  |
| 2583   | Layout 3 | `15cba2017097`  |
| 2575   | Layout 3 | `15cba2017097`  |
| 2567   | Layout 3 | `15cba2017097`  |
| 2560   | Layout 3 | `15cba2017097`  |
| 2553   | Layout 3 | `15cba2017097`  |
| 2545   | Layout 3 | `15cba2017097`  |
| 2538   | Layout 3 | `15cba2017097`  |
| 2529   | Layout 3 | `15cba2017097`  |
| 2519   | Layout 3 | `15cba2017097`  |
| 2513   | Layout 3 | `15cba2017097`  |
| 2510   | Layout 3 | `15cba2017097`  |
| 2507   | Layout 3 | `15cba2017097`  |
| 2503   | Layout 3 | `15cba2017097`  |
| 2498   | Layout 3 | `15cba2017097`  |
| 2492   | Layout 3 | `15cba2017097`  |
| 2487   | Layout 3 | `15cba2017097`  |
| 2480   | Layout 3 | `15cba2017097`  |
| 2474   | Layout 3 | `15cba2017097`  |
| 2468   | Layout 3 | `15cba2017097`  |
| 2460   | Layout 3 | `15cba2017097`  |
| 2453   | Layout 3 | `15cba2017097`  |
| 2444   | Layout 3 | `15cba2017097`  |
| 2438   | Layout 3 | `15cba2017097`  |
| 2434   | Layout 3 | `15cba2017097`  |
| 2429   | Layout 3 | `15cba2017097`  |
| 2421   | Layout 3 | `15cba2017097`  |
| 2414   | Layout 3 | `15cba2017097`  |
| 2407   | Layout 3 | `15cba2017097`  |
| 2401   | Layout 3 | `15cba2017097`  |
| 2397   | Layout 3 | `15cba2017097`  |
| 2393   | Layout 3 | `15cba2017097`  |
| 2384   | Layout 3 | `15cba2017097`  |
| 2378   | Layout 3 | `15cba2017097`  |
| 2372   | Layout 3 | `15cba2017097`  |
| 2358   | Layout 3 | `15cba2017097`  |
| 2352   | Layout 3 | `15cba2017097`  |
| 2347   | Layout 3 | `15cba2017097`  |
| 2343   | Layout 3 | `15cba2017097`  |
| 2335   | Layout 3 | `15cba2017097`  |
| 2327   | Layout 3 | `15cba2017097`  |
| 2324   | Layout 3 | `15cba2017097`  |
| 2319   | Layout 3 | `15cba2017097`  |
| 2313   | Layout 3 | `15cba2017097`  |
| 2308   | Layout 3 | `15cba2017097`  |
| 2302   | Layout 3 | `15cba2017097`  |
| 2295   | Layout 3 | `15cba2017097`  |
| 2290   | Layout 3 | `15cba2017097`  |
| 2284   | Layout 3 | `15cba2017097`  |
| 2276   | Layout 3 | `15cba2017097`  |
| 2269   | Layout 3 | `15cba2017097`  |
| 2259   | Layout 3 | `15cba2017097`  |
| 2250   | Layout 3 | `15cba2017097`  |
| 2243   | Layout 3 | `15cba2017097`  |
| 2235   | Layout 3 | `15cba2017097`  |
| 2229   | Layout 3 | `15cba2017097`  |
| 2224   | Layout 3 | `15cba2017097`  |
| 2218   | Layout 3 | `15cba2017097`  |
| 2215   | Layout 3 | `15cba2017097`  |
| 2207   | Layout 3 | `15cba2017097`  |
| 2203   | Layout 3 | `15cba2017097`  |
| 2196   | Layout 3 | `15cba2017097`  |
| 2192   | Layout 3 | `15cba2017097`  |
| 2189   | Layout 3 | `15cba2017097`  |
| 2183   | Layout 3 | `15cba2017097`  |
| 2179   | Layout 3 | `15cba2017097`  |
| 2171   | Layout 3 | `15cba2017097`  |
| 2163   | Layout 3 | `15cba2017097`  |
| 2156   | Layout 3 | `15cba2017097`  |
| 2151   | Layout 3 | `15cba2017097`  |
| 2147   | Layout 3 | `15cba2017097`  |
| 2142   | Layout 3 | `15cba2017097`  |
| 2138   | Layout 3 | `15cba2017097`  |
| 2134   | Layout 3 | `15cba2017097`  |
| 2130   | Layout 3 | `15cba2017097`  |
| 2122   | Layout 3 | `15cba2017097`  |
| 2107   | Layout 3 | `15cba2017097`  |
| 2098   | Layout 3 | `15cba2017097`  |
| 2089   | Layout 3 | `15cba2017097`  |
| 2081   | Layout 3 | `15cba2017097`  |
| 2073   | Layout 3 | `15cba2017097`  |
| 2067   | Layout 3 | `15cba2017097`  |
| 2063   | Layout 3 | `15cba2017097`  |
| 2059   | Layout 3 | `15cba2017097`  |
| 2052   | Layout 3 | `15cba2017097`  |
| 2044   | Layout 3 | `15cba2017097`  |
| 2039   | Layout 3 | `15cba2017097`  |
| 2032   | Layout 3 | `15cba2017097`  |
| 2025   | Layout 3 | `15cba2017097`  |
| 2011   | Layout 3 | `15cba2017097`  |
| 2005   | Layout 3 | `15cba2017097`  |
| 2000   | Layout 3 | `15cba2017097`  |
| 1996   | Layout 3 | `15cba2017097`  |
| 1991   | Layout 3 | `15cba2017097`  |
| 1985   | Layout 3 | `15cba2017097`  |
| 1980   | Layout 3 | `15cba2017097`  |
| 1969   | Layout 3 | `15cba2017097`  |
| 1964   | Layout 3 | `15cba2017097`  |
| 1958   | Layout 3 | `15cba2017097`  |
| 1950   | Layout 3 | `15cba2017097`  |
| 1945   | Layout 3 | `15cba2017097`  |
| 1937   | Layout 3 | `15cba2017097`  |
| 1933   | Layout 3 | `15cba2017097`  |
| 1927   | Layout 3 | `15cba2017097`  |
| 1921   | Layout 3 | `15cba2017097`  |
| 1914   | Layout 3 | `15cba2017097`  |
| 1908   | Layout 3 | `15cba2017097`  |
| 1897   | Layout 3 | `15cba2017097`  |
| 1892   | Layout 3 | `15cba2017097`  |
| 1886   | Layout 3 | `15cba2017097`  |
| 1881   | Layout 3 | `15cba2017097`  |
| 1871   | Layout 3 | `15cba2017097`  |
| 1866   | Layout 3 | `15cba2017097`  |
| 1862   | Layout 3 | `15cba2017097`  |
| 1854   | Layout 3 | `15cba2017097`  |
| 1846   | Layout 3 | `15cba2017097`  |
| 1838   | Layout 3 | `15cba2017097`  |
| 1832   | Layout 3 | `15cba2017097`  |
| 1826   | Layout 3 | `15cba2017097`  |
| 1822   | Layout 3 | `15cba2017097`  |
| 1818   | Layout 3 | `15cba2017097`  |
| 1804   | Layout 3 | `15cba2017097`  |
| 1794   | Layout 3 | `15cba2017097`  |
| 1790   | Layout 3 | `15cba2017097`  |
| 1784   | Layout 3 | `15cba2017097`  |
| 1774   | Layout 3 | `15cba2017097`  |
| 1771   | Layout 3 | `15cba2017097`  |
| 1762   | Layout 3 | `15cba2017097`  |
| 1759   | Layout 3 | `15cba2017097`  |
| 1754   | Layout 3 | `15cba2017097`  |
| 1749   | Layout 3 | `15cba2017097`  |
| 1743   | Layout 3 | `15cba2017097`  |
| 1737   | Layout 3 | `15cba2017097`  |
| 1731   | Layout 3 | `15cba2017097`  |
| 1725   | Layout 3 | `15cba2017097`  |
| 1717   | Layout 3 | `15cba2017097`  |
| 1710   | Layout 3 | `15cba2017097`  |
| 1704   | Layout 3 | `15cba2017097`  |
| 1698   | Layout 3 | `15cba2017097`  |
| 1690   | Layout 3 | `15cba2017097`  |
| 1685   | Layout 3 | `15cba2017097`  |
| 1680   | Layout 3 | `15cba2017097`  |
| 1674   | Layout 3 | `15cba2017097`  |
| 1668   | Layout 3 | `15cba2017097`  |
| 1659   | Layout 3 | `15cba2017097`  |
| 1649   | Layout 3 | `15cba2017097`  |
| 1642   | Layout 3 | `15cba2017097`  |
| 1636   | Layout 3 | `15cba2017097`  |
| 1628   | Layout 3 | `15cba2017097`  |
| 1622   | Layout 3 | `15cba2017097`  |
| 1614   | Layout 3 | `15cba2017097`  |
| 1608   | Layout 3 | `15cba2017097`  |
| 1602   | Layout 3 | `15cba2017097`  |
| 1598   | Layout 3 | `15cba2017097`  |
| 1594   | Layout 3 | `15cba2017097`  |
| 1590   | Layout 3 | `15cba2017097`  |
| 1587   | Layout 3 | `15cba2017097`  |
| 1584   | Layout 3 | `15cba2017097`  |
| 1579   | Layout 3 | `15cba2017097`  |
| 1572   | Layout 3 | `15cba2017097`  |
| 1565   | Layout 3 | `15cba2017097`  |
| 1559   | Layout 3 | `15cba2017097`  |
| 1554   | Layout 3 | `15cba2017097`  |
| 1547   | Layout 3 | `15cba2017097`  |
| 1537   | Layout 3 | `15cba2017097`  |
| 1529   | Layout 3 | `15cba2017097`  |
| 1524   | Layout 3 | `15cba2017097`  |
| 1519   | Layout 3 | `15cba2017097`  |
| 1509   | Layout 3 | `15cba2017097`  |
| 1506   | Layout 3 | `15cba2017097`  |
| 1504   | Layout 3 | `15cba2017097`  |
| 1500   | Layout 3 | `15cba2017097`  |
| 1493   | Layout 3 | `15cba2017097`  |
| 1489   | Layout 3 | `15cba2017097`  |
| 1485   | Layout 3 | `15cba2017097`  |
| 1481   | Layout 3 | `15cba2017097`  |
| 1474   | Layout 3 | `15cba2017097`  |
| 1466   | Layout 3 | `15cba2017097`  |
| 1462   | Layout 3 | `15cba2017097`  |
| 1459   | Layout 3 | `15cba2017097`  |
| 1453   | Layout 3 | `15cba2017097`  |
| 1450   | Layout 3 | `15cba2017097`  |
| 1445   | Layout 3 | `15cba2017097`  |
| 1439   | Layout 3 | `15cba2017097`  |
| 1433   | Layout 3 | `15cba2017097`  |
| 1430   | Layout 3 | `15cba2017097`  |
| 1426   | Layout 3 | `15cba2017097`  |
| 1421   | Layout 3 | `15cba2017097`  |
| 1417   | Layout 3 | `15cba2017097`  |
| 1416   | Layout 3 | `15cba2017097`  |
| 1409   | Layout 3 | `15cba2017097`  |
| 1405   | Layout 3 | `15cba2017097`  |
| 1401   | Layout 3 | `15cba2017097`  |
| 1396   | Layout 3 | `15cba2017097`  |
| 1391   | Layout 3 | `15cba2017097`  |
| 1390   | Layout 3 | `15cba2017097`  |
| 1386   | Layout 3 | `15cba2017097`  |
| 1381   | Layout 3 | `15cba2017097`  |
| 1379   | Layout 3 | `15cba2017097`  |
| 1372   | Layout 3 | `15cba2017097`  |
| 1366   | Layout 3 | `15cba2017097`  |
| 1364   | Layout 3 | `15cba2017097`  |
| 1363   | Layout 3 | `15cba2017097`  |
| 1360   | Layout 3 | `15cba2017097`  |
| 1358   | Layout 3 | `15cba2017097`  |
| 1355   | Layout 3 | `15cba2017097`  |
| 1351   | Layout 3 | `15cba2017097`  |
| 1348   | Layout 3 | `15cba2017097`  |
| 1346   | Layout 3 | `15cba2017097`  |
| 1341   | Layout 3 | `15cba2017097`  |
| 1340   | Layout 3 | `15cba2017097`  |
| 1338   | Layout 3 | `15cba2017097`  |
| 1335   | Layout 3 | `15cba2017097`  |
| 1333   | Layout 3 | `15cba2017097`  |
| 1329   | Layout 3 | `15cba2017097`  |
| 1327   | Layout 3 | `15cba2017097`  |
| 1324   | Layout 3 | `15cba2017097`  |
| 1321   | Layout 3 | `15cba2017097`  |
| 1319   | Layout 3 | `15cba2017097`  |
| 1318   | Layout 3 | `15cba2017097`  |
| 1316   | Layout 3 | `15cba2017097`  |
| 1313   | Layout 3 | `15cba2017097`  |
| 1311   | Layout 3 | `15cba2017097`  |
| 1309   | Layout 3 | `15cba2017097`  |
| 1304   | Layout 3 | `15cba2017097`  |
| 1292   | Layout 3 | `15cba2017097`  |
| 1286   | Layout 3 | `15cba2017097`  |
| 1280   | Layout 3 | `15cba2017097`  |
| 1276   | Layout 3 | `15cba2017097`  |
| 1267   | Layout 3 | `15cba2017097`  |
| 1261   | Layout 3 | `15cba2017097`  |
| 1256   | Layout 3 | `15cba2017097`  |
| 1250   | Layout 3 | `15cba2017097`  |
| 1246   | Layout 3 | `15cba2017097`  |
| 1239   | Layout 3 | `15cba2017097`  |
| 1230   | Layout 3 | `15cba2017097`  |
| 1226   | Layout 3 | `15cba2017097`  |
| 1220   | Layout 3 | `15cba2017097`  |
| 1217   | Layout 3 | `15cba2017097`  |
| 1211   | Layout 3 | `15cba2017097`  |
| 1210   | Layout 3 | `15cba2017097`  |
| 1208   | Layout 3 | `15cba2017097`  |
| 1203   | Layout 3 | `15cba2017097`  |
| 1197   | Layout 3 | `15cba2017097`  |
| 1194   | Layout 3 | `15cba2017097`  |
| 1192   | Layout 3 | `15cba2017097`  |
| 1187   | Layout 3 | `15cba2017097`  |
| 1183   | Layout 3 | `15cba2017097`  |
| 1177   | Layout 3 | `15cba2017097`  |
| 1173   | Layout 3 | `15cba2017097`  |
| 1167   | Layout 3 | `15cba2017097`  |
| 1164   | Layout 3 | `15cba2017097`  |
| 1156   | Layout 3 | `15cba2017097`  |
| 1149   | Layout 3 | `15cba2017097`  |
| 1144   | Layout 3 | `15cba2017097`  |
| 1137   | Layout 3 | `15cba2017097`  |
| 1132   | Layout 3 | `15cba2017097`  |
| 1127   | Layout 3 | `15cba2017097`  |
| 1122   | Layout 3 | `15cba2017097`  |
| 1118   | Layout 3 | `15cba2017097`  |
| 1114   | Layout 3 | `15cba2017097`  |
| 1109   | Layout 3 | `15cba2017097`  |
| 1102   | Layout 3 | `15cba2017097`  |
| 1096   | Layout 3 | `15cba2017097`  |
| 1088   | Layout 3 | `15cba2017097`  |
| 1081   | Layout 3 | `15cba2017097`  |
| 1076   | Layout 3 | `15cba2017097`  |
| 1069   | Layout 3 | `15cba2017097`  |
| 1064   | Layout 3 | `15cba2017097`  |
| 1058   | Layout 3 | `15cba2017097`  |
| 1051   | Layout 3 | `15cba2017097`  |
| 1044   | Layout 3 | `15cba2017097`  |
| 1036   | Layout 3 | `15cba2017097`  |
| 1026   | Layout 3 | `15cba2017097`  |
| 1016   | Layout 3 | `15cba2017097`  |
| 1009   | Layout 3 | `15cba2017097`  |
| 1005   | Layout 3 | `15cba2017097`  |
| 1000   | Layout 3 | `15cba2017097`  |
| 998    | Layout 3 | `15cba2017097`  |
| 990    | Layout 3 | `15cba2017097`  |
| 979    | Layout 3 | `15cba2017097`  |
| 972    | Layout 3 | `15cba2017097`  |
| 963    | Layout 3 | `15cba2017097`  |
| 955    | Layout 3 | `15cba2017097`  |
| 946    | Layout 3 | `15cba2017097`  |
| 938    | Layout 3 | `15cba2017097`  |
| 927    | Layout 3 | `15cba2017097`  |
| 911    | Layout 3 | `15cba2017097`  |
| 904    | Layout 3 | `15cba2017097`  |
| 899    | Layout 3 | `15cba2017097`  |
| 894    | Layout 3 | `15cba2017097`  |
| 885    | Layout 3 | `15cba2017097`  |
| 879    | Layout 3 | `15cba2017097`  |
| 872    | Layout 3 | `15cba2017097`  |
| 864    | Layout 3 | `15cba2017097`  |
| 855    | Layout 3 | `15cba2017097`  |
| 853    | Layout 3 | `15cba2017097`  |
| 845    | Layout 3 | `15cba2017097`  |
| 837    | Layout 3 | `15cba2017097`  |
| 829    | Layout 3 | `15cba2017097`  |
| 822    | Layout 3 | `15cba2017097`  |
| 814    | Layout 3 | `15cba2017097`  |
| 805    | Layout 3 | `15cba2017097`  |
| 794    | Layout 2 | `15cba2017097`  |
| 787    | Layout 2 | `15cba2017097`  |
| 780    | Layout 2 | `15cba2017097`  |
| 771    | Layout 2 | `15cba2017097`  |
| 760    | Layout 2 | `15cba2017097`  |
| 748    | Layout 2 | `15cba2017097`  |
| 741    | Layout 2 | `15cba2017097`  |
| 736    | Layout 2 | `15cba2017097`  |
| 731    | Layout 2 | `15cba2017097`  |
| 723    | Layout 2 | `15cba2017097`  |
| 711    | Layout 2 | `15cba2017097`  |
| 707    | Layout 2 | `15cba2017097`  |
| 697    | Layout 2 | `15cba2017097`  |
| 689    | Layout 2 | `15cba2017097`  |
| 683    | Layout 2 | `15cba2017097`  |
| 678    | Layout 2 | `15cba2017097`  |
| 670    | Layout 2 | `15cba2017097`  |
| 661    | Layout 2 | `15cba2017097`  |
| 656    | Layout 2 | `15cba2017097`  |
| 652    | Layout 2 | `15cba2017097`  |
| 643    | Layout 2 | `15cba2017097`  |
| 637    | Layout 2 | `15cba2017097`  |
| 630    | Layout 2 | `15cba2017097`  |
| 627    | Layout 2 | `15cba2017097`  |
| 621    | Layout 2 | `15cba2017097`  |
| 617    | Layout 2 | `15cba2017097`  |
| 615    | Layout 2 | `15cba2017097`  |
| 606    | Layout 2 | `15cba2017097`  |
| 599    | Layout 2 | `15cba2017097`  |
| 592    | Layout 2 | `15cba2017097`  |
| 586    | Layout 2 | `15cba2017097`  |
| 577    | Layout 2 | `15cba2017097`  |
| 569    | Layout 2 | `15cba2017097`  |
| 561    | Layout 2 | `15cba2017097`  |
| 554    | Layout 2 | `15cba2017097`  |
| 542    | Layout 2 | `15cba2017097`  |
| 532    | Layout 2 | `15cba2017097`  |
| 531    | Layout 2 | `15cba2017097`  |
| 526    | Layout 2 | `15cba2017097`  |
| 521    | Layout 2 | `15cba2017097`  |
| 517    | Layout 2 | `15cba2017097`  |
| 510    | Layout 2 | `15cba2017097`  |
| 508    | Layout 2 | `15cba2017097`  |
| 504    | Layout 2 | `15cba2017097`  |
| 497    | Layout 2 | `15cba2017097`  |
| 491    | Layout 2 | `15cba2017097`  |
| 485    | Layout 2 | `15cba2017097`  |
| 478    | Layout 1 | `15cba2017097`  |
| 472    | Layout 1 | `15cba2017097`  |
| 466    | No file  | `15cba2017097`  |
| 457    | No file  | `15cba2017097`  |
| 452    | No file  | `15cba2017097`  |
| 449    | No file  | `15cba2017097`  |
| 435    | No file  | `15cba2017097`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                       |
| --------------------- | -------- | -------------------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Quest title, LOC type 18, `str_id1 = quest_chain_id`, `str_id2 = quest_id` |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field              | Notes                                       |
| ------------------- | -------------- | ------------------ | ------------------------------------------- |
| `+0x00`             | char[4]        | magic              | `PABR` (ASCII)                              |
| `+0x04`             | u32            | row_count          | Number of rows                              |
| `+0x08`             | Row[row_count] | rows               | See Row                                     |
| `rows+0x00`         | String Table   | string_table       | The PABR string table, here with no strings |
| `string_table+0x00` | u32            | string_table_start | File offset of `string_table`               |
| `string_table+0x04` | u32            | zero               | Always `0`                                  |

### Row (21 bytes)

| Offset  | Type      | Field          | Notes                                       |
| ------- | --------- | -------------- | ------------------------------------------- |
| `+0x00` | u16       | quest_chain_id | Main quest ID, `QuestGroup` in the sheet    |
| `+0x02` | u16       | quest_id       | Sub quest ID, `QuestID` in the sheet        |
| `+0x04` | u8        | type           | `Type` in the sheet, `0` to `2` (see Types) |
| `+0x05` | bytes[16] | unknown_05     | `0` on every row of every client            |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 2

The same rows with no `PABR` magic and no string table.

### File Layout

| Offset  | Type           | Field     | Notes          |
| ------- | -------------- | --------- | -------------- |
| `+0x00` | u32            | row_count | Number of rows |
| `+0x04` | Row[row_count] | rows      | See Row        |

## Layout 1

The row ends at `type`.

### Row (5 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u16  | quest_chain_id |       |
| `+0x02` | u16  | quest_id       |       |
| `+0x04` | u8   | type           |       |

## Types

The 193 rows of client 1784, and of every other client with the file, hold
the same quests and types:

| Type | Rows | Quests (main/sub)                                      |
| ---- | ---- | ------------------------------------------------------ |
| 0    | 169  |                                                        |
| 1    | 20   | In main IDs 650 to 669, such as 650/2, 653/6 and 658/2 |
| 2    | 4    | 658/8, 659/5, 664/5, 671/3                             |

## Notes

- `quest_chain_id`, `quest_id` and `type` equal the `AutoQuest_Table` sheet
  of the version 1784 server datasheets on all 193 rows.
- Client 531 keeps the file in `gamecommondata/binary/en/`, and clients 837
  to 1102 ship only its `#na#` copy.

## Open Questions

### What `type` Does

The sheet names the column `Type` and has no comment on it. No client Lua
string of client 1784 or 3412 names the table: `testAutoQuestStart` in
`autoframecheckmanager.luac` is a frame rate test.

### `unknown_05`

After `Type` the sheet has the columns `Position` and `NpcKey`. A position of
three f32 and a u32 key would fill the 16 bytes, but both columns are empty in
the sheet and the bytes are `0` in every file, so the values cannot confirm it.
