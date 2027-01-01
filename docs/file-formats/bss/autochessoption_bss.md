# `autochessoption.bss` Format

## Purpose

The settings of the auto chess minigame of Crios and Papus: its battle,
start, selection and delay times, the round and character limits and the
experience gained. One record. Every value is `0` on clients 1164 to
1360, and the file is gone from client 2567.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------- | ----- | -------------- | --------- |
| 1      | 1164 and later | `autochessoption.bss` | 68    | 1 String Table | 4         |

| Layout | File                  | Known         | Unknown    |
| ------ | --------------------- | ------------- | ---------- |
| 1      | `autochessoption.bss` | 68 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `dbbb62246d55`  |
| 3561   | No file  | `dbbb62246d55`  |
| 3537   | No file  | `dbbb62246d55`  |
| 3483   | No file  | `dbbb62246d55`  |
| 3482   | No file  | `dbbb62246d55`  |
| 3474   | No file  | `dbbb62246d55`  |
| 3473   | No file  | `dbbb62246d55`  |
| 3464   | No file  | `dbbb62246d55`  |
| 3458   | No file  | `dbbb62246d55`  |
| 3454   | No file  | `dbbb62246d55`  |
| 3444   | No file  | `dbbb62246d55`  |
| 3435   | No file  | `dbbb62246d55`  |
| 3426   | No file  | `dbbb62246d55`  |
| 3418   | No file  | `dbbb62246d55`  |
| 3412   | No file  | `dbbb62246d55`  |
| 3402   | No file  | `dbbb62246d55`  |
| 3396   | No file  | `dbbb62246d55`  |
| 3387   | No file  | `dbbb62246d55`  |
| 3381   | No file  | `dbbb62246d55`  |
| 3373   | No file  | `dbbb62246d55`  |
| 3364   | No file  | `dbbb62246d55`  |
| 3356   | No file  | `dbbb62246d55`  |
| 3349   | No file  | `dbbb62246d55`  |
| 3342   | No file  | `dbbb62246d55`  |
| 3335   | No file  | `dbbb62246d55`  |
| 3326   | No file  | `dbbb62246d55`  |
| 3321   | No file  | `dbbb62246d55`  |
| 3314   | No file  | `dbbb62246d55`  |
| 3303   | No file  | `dbbb62246d55`  |
| 3302   | No file  | `dbbb62246d55`  |
| 3293   | No file  | `dbbb62246d55`  |
| 3283   | No file  | `dbbb62246d55`  |
| 3275   | No file  | `dbbb62246d55`  |
| 3267   | No file  | `dbbb62246d55`  |
| 3258   | No file  | `dbbb62246d55`  |
| 3251   | No file  | `dbbb62246d55`  |
| 3242   | No file  | `dbbb62246d55`  |
| 3235   | No file  | `dbbb62246d55`  |
| 3229   | No file  | `dbbb62246d55`  |
| 3212   | No file  | `dbbb62246d55`  |
| 3203   | No file  | `dbbb62246d55`  |
| 3193   | No file  | `dbbb62246d55`  |
| 3186   | No file  | `dbbb62246d55`  |
| 3177   | No file  | `dbbb62246d55`  |
| 3169   | No file  | `dbbb62246d55`  |
| 3158   | No file  | `dbbb62246d55`  |
| 3151   | No file  | `dbbb62246d55`  |
| 3144   | No file  | `dbbb62246d55`  |
| 3133   | No file  | `dbbb62246d55`  |
| 3125   | No file  | `dbbb62246d55`  |
| 3118   | No file  | `dbbb62246d55`  |
| 3111   | No file  | `dbbb62246d55`  |
| 3103   | No file  | `dbbb62246d55`  |
| 3095   | No file  | `dbbb62246d55`  |
| 3086   | No file  | `dbbb62246d55`  |
| 3072   | No file  | `dbbb62246d55`  |
| 3062   | No file  | `dbbb62246d55`  |
| 3052   | No file  | `dbbb62246d55`  |
| 3045   | No file  | `dbbb62246d55`  |
| 3037   | No file  | `dbbb62246d55`  |
| 3030   | No file  | `dbbb62246d55`  |
| 3021   | No file  | `dbbb62246d55`  |
| 3012   | No file  | `dbbb62246d55`  |
| 3002   | No file  | `dbbb62246d55`  |
| 2995   | No file  | `dbbb62246d55`  |
| 2987   | No file  | `dbbb62246d55`  |
| 2978   | No file  | `dbbb62246d55`  |
| 2970   | No file  | `dbbb62246d55`  |
| 2959   | No file  | `dbbb62246d55`  |
| 2951   | No file  | `dbbb62246d55`  |
| 2942   | No file  | `dbbb62246d55`  |
| 2935   | No file  | `dbbb62246d55`  |
| 2932   | No file  | `dbbb62246d55`  |
| 2923   | No file  | `dbbb62246d55`  |
| 2919   | No file  | `dbbb62246d55`  |
| 2907   | No file  | `dbbb62246d55`  |
| 2900   | No file  | `dbbb62246d55`  |
| 2891   | No file  | `dbbb62246d55`  |
| 2882   | No file  | `dbbb62246d55`  |
| 2872   | No file  | `dbbb62246d55`  |
| 2863   | No file  | `dbbb62246d55`  |
| 2855   | No file  | `dbbb62246d55`  |
| 2849   | No file  | `dbbb62246d55`  |
| 2844   | No file  | `dbbb62246d55`  |
| 2834   | No file  | `dbbb62246d55`  |
| 2825   | No file  | `dbbb62246d55`  |
| 2819   | No file  | `dbbb62246d55`  |
| 2811   | No file  | `dbbb62246d55`  |
| 2803   | No file  | `dbbb62246d55`  |
| 2794   | No file  | `dbbb62246d55`  |
| 2783   | No file  | `dbbb62246d55`  |
| 2774   | No file  | `dbbb62246d55`  |
| 2765   | No file  | `dbbb62246d55`  |
| 2756   | No file  | `dbbb62246d55`  |
| 2750   | No file  | `dbbb62246d55`  |
| 2743   | No file  | `dbbb62246d55`  |
| 2736   | No file  | `dbbb62246d55`  |
| 2726   | No file  | `dbbb62246d55`  |
| 2717   | No file  | `dbbb62246d55`  |
| 2709   | No file  | `dbbb62246d55`  |
| 2703   | No file  | `dbbb62246d55`  |
| 2695   | No file  | `dbbb62246d55`  |
| 2684   | No file  | `dbbb62246d55`  |
| 2672   | No file  | `dbbb62246d55`  |
| 2665   | No file  | `dbbb62246d55`  |
| 2657   | No file  | `dbbb62246d55`  |
| 2649   | No file  | `dbbb62246d55`  |
| 2644   | No file  | `dbbb62246d55`  |
| 2637   | No file  | `dbbb62246d55`  |
| 2629   | No file  | `dbbb62246d55`  |
| 2619   | No file  | `dbbb62246d55`  |
| 2612   | No file  | `dbbb62246d55`  |
| 2606   | No file  | `dbbb62246d55`  |
| 2602   | No file  | `dbbb62246d55`  |
| 2601   | No file  | `dbbb62246d55`  |
| 2592   | No file  | `dbbb62246d55`  |
| 2583   | No file  | `dbbb62246d55`  |
| 2575   | No file  | `dbbb62246d55`  |
| 2567   | No file  | `dbbb62246d55`  |
| 2560   | Layout 1 | `dbbb62246d55`  |
| 2553   | Layout 1 | `dbbb62246d55`  |
| 2545   | Layout 1 | `dbbb62246d55`  |
| 2538   | Layout 1 | `dbbb62246d55`  |
| 2529   | Layout 1 | `dbbb62246d55`  |
| 2519   | Layout 1 | `dbbb62246d55`  |
| 2513   | Layout 1 | `dbbb62246d55`  |
| 2510   | Layout 1 | `dbbb62246d55`  |
| 2507   | Layout 1 | `dbbb62246d55`  |
| 2503   | Layout 1 | `dbbb62246d55`  |
| 2498   | Layout 1 | `dbbb62246d55`  |
| 2492   | Layout 1 | `dbbb62246d55`  |
| 2487   | Layout 1 | `dbbb62246d55`  |
| 2480   | Layout 1 | `dbbb62246d55`  |
| 2474   | Layout 1 | `dbbb62246d55`  |
| 2468   | Layout 1 | `dbbb62246d55`  |
| 2460   | Layout 1 | `dbbb62246d55`  |
| 2453   | Layout 1 | `dbbb62246d55`  |
| 2444   | Layout 1 | `dbbb62246d55`  |
| 2438   | Layout 1 | `dbbb62246d55`  |
| 2434   | Layout 1 | `dbbb62246d55`  |
| 2429   | Layout 1 | `dbbb62246d55`  |
| 2421   | Layout 1 | `dbbb62246d55`  |
| 2414   | Layout 1 | `dbbb62246d55`  |
| 2407   | Layout 1 | `dbbb62246d55`  |
| 2401   | Layout 1 | `dbbb62246d55`  |
| 2397   | Layout 1 | `dbbb62246d55`  |
| 2393   | Layout 1 | `dbbb62246d55`  |
| 2384   | Layout 1 | `dbbb62246d55`  |
| 2378   | Layout 1 | `dbbb62246d55`  |
| 2372   | Layout 1 | `dbbb62246d55`  |
| 2358   | Layout 1 | `dbbb62246d55`  |
| 2352   | Layout 1 | `dbbb62246d55`  |
| 2347   | Layout 1 | `dbbb62246d55`  |
| 2343   | Layout 1 | `dbbb62246d55`  |
| 2335   | Layout 1 | `dbbb62246d55`  |
| 2327   | Layout 1 | `dbbb62246d55`  |
| 2324   | Layout 1 | `dbbb62246d55`  |
| 2319   | Layout 1 | `dbbb62246d55`  |
| 2313   | Layout 1 | `dbbb62246d55`  |
| 2308   | Layout 1 | `dbbb62246d55`  |
| 2302   | Layout 1 | `dbbb62246d55`  |
| 2295   | Layout 1 | `dbbb62246d55`  |
| 2290   | Layout 1 | `dbbb62246d55`  |
| 2284   | Layout 1 | `dbbb62246d55`  |
| 2276   | Layout 1 | `dbbb62246d55`  |
| 2269   | Layout 1 | `dbbb62246d55`  |
| 2259   | Layout 1 | `dbbb62246d55`  |
| 2250   | Layout 1 | `dbbb62246d55`  |
| 2243   | Layout 1 | `dbbb62246d55`  |
| 2235   | Layout 1 | `dbbb62246d55`  |
| 2229   | Layout 1 | `dbbb62246d55`  |
| 2224   | Layout 1 | `dbbb62246d55`  |
| 2218   | Layout 1 | `dbbb62246d55`  |
| 2215   | Layout 1 | `dbbb62246d55`  |
| 2207   | Layout 1 | `dbbb62246d55`  |
| 2203   | Layout 1 | `dbbb62246d55`  |
| 2196   | Layout 1 | `dbbb62246d55`  |
| 2192   | Layout 1 | `dbbb62246d55`  |
| 2189   | Layout 1 | `dbbb62246d55`  |
| 2183   | Layout 1 | `dbbb62246d55`  |
| 2179   | Layout 1 | `dbbb62246d55`  |
| 2171   | Layout 1 | `dbbb62246d55`  |
| 2163   | Layout 1 | `dbbb62246d55`  |
| 2156   | Layout 1 | `dbbb62246d55`  |
| 2151   | Layout 1 | `dbbb62246d55`  |
| 2147   | Layout 1 | `dbbb62246d55`  |
| 2142   | Layout 1 | `dbbb62246d55`  |
| 2138   | Layout 1 | `dbbb62246d55`  |
| 2134   | Layout 1 | `dbbb62246d55`  |
| 2130   | Layout 1 | `dbbb62246d55`  |
| 2122   | Layout 1 | `dbbb62246d55`  |
| 2107   | Layout 1 | `dbbb62246d55`  |
| 2098   | Layout 1 | `dbbb62246d55`  |
| 2089   | Layout 1 | `dbbb62246d55`  |
| 2081   | Layout 1 | `dbbb62246d55`  |
| 2073   | Layout 1 | `dbbb62246d55`  |
| 2067   | Layout 1 | `dbbb62246d55`  |
| 2063   | Layout 1 | `dbbb62246d55`  |
| 2059   | Layout 1 | `dbbb62246d55`  |
| 2052   | Layout 1 | `dbbb62246d55`  |
| 2044   | Layout 1 | `dbbb62246d55`  |
| 2039   | Layout 1 | `dbbb62246d55`  |
| 2032   | Layout 1 | `dbbb62246d55`  |
| 2025   | Layout 1 | `dbbb62246d55`  |
| 2011   | Layout 1 | `dbbb62246d55`  |
| 2005   | Layout 1 | `dbbb62246d55`  |
| 2000   | Layout 1 | `dbbb62246d55`  |
| 1996   | Layout 1 | `dbbb62246d55`  |
| 1991   | Layout 1 | `dbbb62246d55`  |
| 1985   | Layout 1 | `dbbb62246d55`  |
| 1980   | Layout 1 | `dbbb62246d55`  |
| 1969   | Layout 1 | `dbbb62246d55`  |
| 1964   | Layout 1 | `dbbb62246d55`  |
| 1958   | Layout 1 | `dbbb62246d55`  |
| 1950   | Layout 1 | `dbbb62246d55`  |
| 1945   | Layout 1 | `dbbb62246d55`  |
| 1937   | Layout 1 | `dbbb62246d55`  |
| 1933   | Layout 1 | `dbbb62246d55`  |
| 1927   | Layout 1 | `dbbb62246d55`  |
| 1921   | Layout 1 | `dbbb62246d55`  |
| 1914   | Layout 1 | `dbbb62246d55`  |
| 1908   | Layout 1 | `dbbb62246d55`  |
| 1897   | Layout 1 | `dbbb62246d55`  |
| 1892   | Layout 1 | `dbbb62246d55`  |
| 1886   | Layout 1 | `dbbb62246d55`  |
| 1881   | Layout 1 | `dbbb62246d55`  |
| 1871   | Layout 1 | `dbbb62246d55`  |
| 1866   | Layout 1 | `dbbb62246d55`  |
| 1862   | Layout 1 | `dbbb62246d55`  |
| 1854   | Layout 1 | `dbbb62246d55`  |
| 1846   | Layout 1 | `dbbb62246d55`  |
| 1838   | Layout 1 | `dbbb62246d55`  |
| 1832   | Layout 1 | `dbbb62246d55`  |
| 1826   | Layout 1 | `dbbb62246d55`  |
| 1822   | Layout 1 | `dbbb62246d55`  |
| 1818   | Layout 1 | `dbbb62246d55`  |
| 1804   | Layout 1 | `dbbb62246d55`  |
| 1794   | Layout 1 | `dbbb62246d55`  |
| 1790   | Layout 1 | `dbbb62246d55`  |
| 1784   | Layout 1 | `dbbb62246d55`  |
| 1774   | Layout 1 | `dbbb62246d55`  |
| 1771   | Layout 1 | `dbbb62246d55`  |
| 1762   | Layout 1 | `dbbb62246d55`  |
| 1759   | Layout 1 | `dbbb62246d55`  |
| 1754   | Layout 1 | `dbbb62246d55`  |
| 1749   | Layout 1 | `dbbb62246d55`  |
| 1743   | Layout 1 | `dbbb62246d55`  |
| 1737   | Layout 1 | `dbbb62246d55`  |
| 1731   | Layout 1 | `dbbb62246d55`  |
| 1725   | Layout 1 | `dbbb62246d55`  |
| 1717   | Layout 1 | `dbbb62246d55`  |
| 1710   | Layout 1 | `dbbb62246d55`  |
| 1704   | Layout 1 | `dbbb62246d55`  |
| 1698   | Layout 1 | `dbbb62246d55`  |
| 1690   | Layout 1 | `dbbb62246d55`  |
| 1685   | Layout 1 | `dbbb62246d55`  |
| 1680   | Layout 1 | `dbbb62246d55`  |
| 1674   | Layout 1 | `dbbb62246d55`  |
| 1668   | Layout 1 | `dbbb62246d55`  |
| 1659   | Layout 1 | `dbbb62246d55`  |
| 1649   | Layout 1 | `dbbb62246d55`  |
| 1642   | Layout 1 | `dbbb62246d55`  |
| 1636   | Layout 1 | `dbbb62246d55`  |
| 1628   | Layout 1 | `dbbb62246d55`  |
| 1622   | Layout 1 | `dbbb62246d55`  |
| 1614   | Layout 1 | `dbbb62246d55`  |
| 1608   | Layout 1 | `dbbb62246d55`  |
| 1602   | Layout 1 | `dbbb62246d55`  |
| 1598   | Layout 1 | `dbbb62246d55`  |
| 1594   | Layout 1 | `dbbb62246d55`  |
| 1590   | Layout 1 | `dbbb62246d55`  |
| 1587   | Layout 1 | `dbbb62246d55`  |
| 1584   | Layout 1 | `dbbb62246d55`  |
| 1579   | Layout 1 | `dbbb62246d55`  |
| 1572   | Layout 1 | `dbbb62246d55`  |
| 1565   | Layout 1 | `dbbb62246d55`  |
| 1559   | Layout 1 | `dbbb62246d55`  |
| 1554   | Layout 1 | `dbbb62246d55`  |
| 1547   | Layout 1 | `dbbb62246d55`  |
| 1537   | Layout 1 | `dbbb62246d55`  |
| 1529   | Layout 1 | `dbbb62246d55`  |
| 1524   | Layout 1 | `dbbb62246d55`  |
| 1519   | Layout 1 | `dbbb62246d55`  |
| 1509   | Layout 1 | `dbbb62246d55`  |
| 1506   | Layout 1 | `dbbb62246d55`  |
| 1504   | Layout 1 | `dbbb62246d55`  |
| 1500   | Layout 1 | `dbbb62246d55`  |
| 1493   | Layout 1 | `dbbb62246d55`  |
| 1489   | Layout 1 | `dbbb62246d55`  |
| 1485   | Layout 1 | `dbbb62246d55`  |
| 1481   | Layout 1 | `dbbb62246d55`  |
| 1474   | Layout 1 | `dbbb62246d55`  |
| 1466   | Layout 1 | `dbbb62246d55`  |
| 1462   | Layout 1 | `dbbb62246d55`  |
| 1459   | Layout 1 | `dbbb62246d55`  |
| 1453   | Layout 1 | `dbbb62246d55`  |
| 1450   | Layout 1 | `dbbb62246d55`  |
| 1445   | Layout 1 | `dbbb62246d55`  |
| 1439   | Layout 1 | `dbbb62246d55`  |
| 1433   | Layout 1 | `dbbb62246d55`  |
| 1430   | Layout 1 | `dbbb62246d55`  |
| 1426   | Layout 1 | `dbbb62246d55`  |
| 1421   | Layout 1 | `dbbb62246d55`  |
| 1417   | Layout 1 | `dbbb62246d55`  |
| 1416   | Layout 1 | `dbbb62246d55`  |
| 1409   | Layout 1 | `dbbb62246d55`  |
| 1405   | Layout 1 | `dbbb62246d55`  |
| 1401   | Layout 1 | `dbbb62246d55`  |
| 1396   | Layout 1 | `dbbb62246d55`  |
| 1391   | Layout 1 | `dbbb62246d55`  |
| 1390   | Layout 1 | `dbbb62246d55`  |
| 1386   | Layout 1 | `dbbb62246d55`  |
| 1381   | Layout 1 | `dbbb62246d55`  |
| 1379   | Layout 1 | `dbbb62246d55`  |
| 1372   | Layout 1 | `dbbb62246d55`  |
| 1366   | Layout 1 | `dbbb62246d55`  |
| 1364   | Layout 1 | `dbbb62246d55`  |
| 1363   | Layout 1 | `dbbb62246d55`  |
| 1360   | Layout 1 | `dbbb62246d55`  |
| 1358   | Layout 1 | `dbbb62246d55`  |
| 1355   | Layout 1 | `dbbb62246d55`  |
| 1351   | Layout 1 | `dbbb62246d55`  |
| 1348   | Layout 1 | `dbbb62246d55`  |
| 1346   | Layout 1 | `dbbb62246d55`  |
| 1341   | Layout 1 | `dbbb62246d55`  |
| 1340   | Layout 1 | `dbbb62246d55`  |
| 1338   | Layout 1 | `dbbb62246d55`  |
| 1335   | Layout 1 | `dbbb62246d55`  |
| 1333   | Layout 1 | `dbbb62246d55`  |
| 1329   | Layout 1 | `dbbb62246d55`  |
| 1327   | Layout 1 | `dbbb62246d55`  |
| 1324   | Layout 1 | `dbbb62246d55`  |
| 1321   | Layout 1 | `dbbb62246d55`  |
| 1319   | Layout 1 | `dbbb62246d55`  |
| 1318   | Layout 1 | `dbbb62246d55`  |
| 1316   | Layout 1 | `dbbb62246d55`  |
| 1313   | Layout 1 | `dbbb62246d55`  |
| 1311   | Layout 1 | `dbbb62246d55`  |
| 1309   | Layout 1 | `dbbb62246d55`  |
| 1304   | Layout 1 | `dbbb62246d55`  |
| 1292   | Layout 1 | `dbbb62246d55`  |
| 1286   | Layout 1 | `dbbb62246d55`  |
| 1280   | Layout 1 | `dbbb62246d55`  |
| 1276   | Layout 1 | `dbbb62246d55`  |
| 1267   | Layout 1 | `dbbb62246d55`  |
| 1261   | Layout 1 | `dbbb62246d55`  |
| 1256   | Layout 1 | `dbbb62246d55`  |
| 1250   | Layout 1 | `dbbb62246d55`  |
| 1246   | Layout 1 | `dbbb62246d55`  |
| 1239   | Layout 1 | `dbbb62246d55`  |
| 1230   | Layout 1 | `dbbb62246d55`  |
| 1226   | Layout 1 | `dbbb62246d55`  |
| 1220   | Layout 1 | `dbbb62246d55`  |
| 1217   | Layout 1 | `dbbb62246d55`  |
| 1211   | Layout 1 | `dbbb62246d55`  |
| 1210   | Layout 1 | `dbbb62246d55`  |
| 1208   | Layout 1 | `dbbb62246d55`  |
| 1203   | Layout 1 | `dbbb62246d55`  |
| 1197   | Layout 1 | `dbbb62246d55`  |
| 1194   | Layout 1 | `dbbb62246d55`  |
| 1192   | Layout 1 | `dbbb62246d55`  |
| 1187   | Layout 1 | `dbbb62246d55`  |
| 1183   | Layout 1 | `dbbb62246d55`  |
| 1177   | Layout 1 | `dbbb62246d55`  |
| 1173   | Layout 1 | `dbbb62246d55`  |
| 1167   | Layout 1 | `dbbb62246d55`  |
| 1164   | Layout 1 | `dbbb62246d55`  |
| 1156   | No file  | `dbbb62246d55`  |
| 1149   | No file  | `dbbb62246d55`  |
| 1144   | No file  | `dbbb62246d55`  |
| 1137   | No file  | `dbbb62246d55`  |
| 1132   | No file  | `dbbb62246d55`  |
| 1127   | No file  | `dbbb62246d55`  |
| 1122   | No file  | `dbbb62246d55`  |
| 1118   | No file  | `dbbb62246d55`  |
| 1114   | No file  | `dbbb62246d55`  |
| 1109   | No file  | `dbbb62246d55`  |
| 1102   | No file  | `dbbb62246d55`  |
| 1096   | No file  | `dbbb62246d55`  |
| 1088   | No file  | `dbbb62246d55`  |
| 1081   | No file  | `dbbb62246d55`  |
| 1076   | No file  | `dbbb62246d55`  |
| 1069   | No file  | `dbbb62246d55`  |
| 1064   | No file  | `dbbb62246d55`  |
| 1058   | No file  | `dbbb62246d55`  |
| 1051   | No file  | `dbbb62246d55`  |
| 1044   | No file  | `dbbb62246d55`  |
| 1036   | No file  | `dbbb62246d55`  |
| 1026   | No file  | `dbbb62246d55`  |
| 1016   | No file  | `dbbb62246d55`  |
| 1009   | No file  | `dbbb62246d55`  |
| 1005   | No file  | `dbbb62246d55`  |
| 1000   | No file  | `dbbb62246d55`  |
| 998    | No file  | `dbbb62246d55`  |
| 990    | No file  | `dbbb62246d55`  |
| 979    | No file  | `dbbb62246d55`  |
| 972    | No file  | `dbbb62246d55`  |
| 963    | No file  | `dbbb62246d55`  |
| 955    | No file  | `dbbb62246d55`  |
| 946    | No file  | `dbbb62246d55`  |
| 938    | No file  | `dbbb62246d55`  |
| 927    | No file  | `dbbb62246d55`  |
| 911    | No file  | `dbbb62246d55`  |
| 904    | No file  | `dbbb62246d55`  |
| 899    | No file  | `dbbb62246d55`  |
| 894    | No file  | `dbbb62246d55`  |
| 885    | No file  | `dbbb62246d55`  |
| 879    | No file  | `dbbb62246d55`  |
| 872    | No file  | `dbbb62246d55`  |
| 864    | No file  | `dbbb62246d55`  |
| 855    | No file  | `dbbb62246d55`  |
| 853    | No file  | `dbbb62246d55`  |
| 845    | No file  | `dbbb62246d55`  |
| 837    | No file  | `dbbb62246d55`  |
| 829    | No file  | `dbbb62246d55`  |
| 822    | No file  | `dbbb62246d55`  |
| 814    | No file  | `dbbb62246d55`  |
| 805    | No file  | `dbbb62246d55`  |
| 794    | No file  | `dbbb62246d55`  |
| 787    | No file  | `dbbb62246d55`  |
| 780    | No file  | `dbbb62246d55`  |
| 771    | No file  | `dbbb62246d55`  |
| 760    | No file  | `dbbb62246d55`  |
| 748    | No file  | `dbbb62246d55`  |
| 741    | No file  | `dbbb62246d55`  |
| 736    | No file  | `dbbb62246d55`  |
| 731    | No file  | `dbbb62246d55`  |
| 723    | No file  | `dbbb62246d55`  |
| 711    | No file  | `dbbb62246d55`  |
| 707    | No file  | `dbbb62246d55`  |
| 697    | No file  | `dbbb62246d55`  |
| 689    | No file  | `dbbb62246d55`  |
| 683    | No file  | `dbbb62246d55`  |
| 678    | No file  | `dbbb62246d55`  |
| 670    | No file  | `dbbb62246d55`  |
| 661    | No file  | `dbbb62246d55`  |
| 656    | No file  | `dbbb62246d55`  |
| 652    | No file  | `dbbb62246d55`  |
| 643    | No file  | `dbbb62246d55`  |
| 637    | No file  | `dbbb62246d55`  |
| 630    | No file  | `dbbb62246d55`  |
| 627    | No file  | `dbbb62246d55`  |
| 621    | No file  | `dbbb62246d55`  |
| 617    | No file  | `dbbb62246d55`  |
| 615    | No file  | `dbbb62246d55`  |
| 606    | No file  | `dbbb62246d55`  |
| 599    | No file  | `dbbb62246d55`  |
| 592    | No file  | `dbbb62246d55`  |
| 586    | No file  | `dbbb62246d55`  |
| 577    | No file  | `dbbb62246d55`  |
| 569    | No file  | `dbbb62246d55`  |
| 561    | No file  | `dbbb62246d55`  |
| 554    | No file  | `dbbb62246d55`  |
| 542    | No file  | `dbbb62246d55`  |
| 532    | No file  | `dbbb62246d55`  |
| 531    | No file  | `dbbb62246d55`  |
| 526    | No file  | `dbbb62246d55`  |
| 521    | No file  | `dbbb62246d55`  |
| 517    | No file  | `dbbb62246d55`  |
| 510    | No file  | `dbbb62246d55`  |
| 508    | No file  | `dbbb62246d55`  |
| 504    | No file  | `dbbb62246d55`  |
| 497    | No file  | `dbbb62246d55`  |
| 491    | No file  | `dbbb62246d55`  |
| 485    | No file  | `dbbb62246d55`  |
| 478    | No file  | `dbbb62246d55`  |
| 472    | No file  | `dbbb62246d55`  |
| 466    | No file  | `dbbb62246d55`  |
| 457    | No file  | `dbbb62246d55`  |
| 452    | No file  | `dbbb62246d55`  |
| 449    | No file  | `dbbb62246d55`  |
| 435    | No file  | `dbbb62246d55`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone. The minigame's other tables are
[`autochesscharacter.dbss`](../dbss/autochesscharacter_dbss.md),
[`autochessexperience.dbss`](../dbss/autochessexperience_dbss.md) and
[`autochessbuff.dbss`](../dbss/autochessbuff_dbss.md).

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type         | Field                        | Notes                                            |
| ------------------- | ------------ | ---------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                        | ASCII `PABR`                                     |
| `+0x04`             | i64          | battle_time                  | `BattleTime`: `60`                               |
| `+0x0C`             | i64          | start_time                   | `StartTime`: `60`                                |
| `+0x14`             | i64          | select_time                  | `SelectTime`: `30`                               |
| `+0x1C`             | i64          | delay_time                   | `DelayTime`: `5`                                 |
| `+0x24`             | u32          | round_max_count              | `RoundMaxCount`: `5`                             |
| `+0x28`             | u32          | max_character_count_on_round | `MaxCharacterCountOnRound`: `3`                  |
| `+0x2C`             | i64          | acquire_experience           | `AcquireExperience`: `100`                       |
| `+0x34`             | u32          | max_character_count_on_game  | `MaxCharacterCountOnGame`: `9`                   |
| `+0x38`             | String Table | string_table                 | See String Table                                 |
| `string_table+0x00` | u32          | table_start                  | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                         | Always `0`                                       |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Field Names

The names are the columns of the `PapuCrioBattleOption` sheet of the version
1784 server datasheets, a sheet of one row. Every field equals its column.
`BattleTime` and `StartTime` are both `60`, so their order was checked in
the game code of client 1784: the sheet loader stores each column where the
file reader stores the field.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/autochess_tables.py`.
