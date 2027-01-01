# `npcgiftetc.bss` Format

## Purpose

The global values of the NPC gift and confession system: the Energy cost of a gift and of a confession, the lowest amity for a confession and the highest item price a gift may have. The file is one fixed-size `PABR` block with no row count or companion offset table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes | Records        | Row bytes |
| ------ | -------------- | ---------------- | ----- | -------------- | --------- |
| 1      | 1246 and later | `npcgiftetc.bss` | 32    | 1 String Table | 4         |

| Layout | File             | Known         | Unknown    |
| ------ | ---------------- | ------------- | ---------- |
| 1      | `npcgiftetc.bss` | 32 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `012ee51f6081`  |
| 3561   | Layout 1 | `012ee51f6081`  |
| 3537   | Layout 1 | `012ee51f6081`  |
| 3483   | Layout 1 | `012ee51f6081`  |
| 3482   | Layout 1 | `012ee51f6081`  |
| 3474   | Layout 1 | `012ee51f6081`  |
| 3473   | Layout 1 | `012ee51f6081`  |
| 3464   | Layout 1 | `012ee51f6081`  |
| 3458   | Layout 1 | `012ee51f6081`  |
| 3454   | Layout 1 | `012ee51f6081`  |
| 3444   | Layout 1 | `012ee51f6081`  |
| 3435   | Layout 1 | `012ee51f6081`  |
| 3426   | Layout 1 | `012ee51f6081`  |
| 3418   | Layout 1 | `012ee51f6081`  |
| 3412   | Layout 1 | `012ee51f6081`  |
| 3402   | Layout 1 | `012ee51f6081`  |
| 3396   | Layout 1 | `012ee51f6081`  |
| 3387   | Layout 1 | `012ee51f6081`  |
| 3381   | Layout 1 | `012ee51f6081`  |
| 3373   | Layout 1 | `012ee51f6081`  |
| 3364   | Layout 1 | `012ee51f6081`  |
| 3356   | Layout 1 | `012ee51f6081`  |
| 3349   | Layout 1 | `012ee51f6081`  |
| 3342   | Layout 1 | `012ee51f6081`  |
| 3335   | Layout 1 | `012ee51f6081`  |
| 3326   | Layout 1 | `012ee51f6081`  |
| 3321   | Layout 1 | `012ee51f6081`  |
| 3314   | Layout 1 | `012ee51f6081`  |
| 3303   | Layout 1 | `012ee51f6081`  |
| 3302   | Layout 1 | `012ee51f6081`  |
| 3293   | Layout 1 | `012ee51f6081`  |
| 3283   | Layout 1 | `012ee51f6081`  |
| 3275   | Layout 1 | `012ee51f6081`  |
| 3267   | Layout 1 | `012ee51f6081`  |
| 3258   | Layout 1 | `012ee51f6081`  |
| 3251   | Layout 1 | `012ee51f6081`  |
| 3242   | Layout 1 | `012ee51f6081`  |
| 3235   | Layout 1 | `012ee51f6081`  |
| 3229   | Layout 1 | `012ee51f6081`  |
| 3212   | Layout 1 | `012ee51f6081`  |
| 3203   | Layout 1 | `012ee51f6081`  |
| 3193   | Layout 1 | `012ee51f6081`  |
| 3186   | Layout 1 | `012ee51f6081`  |
| 3177   | Layout 1 | `012ee51f6081`  |
| 3169   | Layout 1 | `012ee51f6081`  |
| 3158   | Layout 1 | `012ee51f6081`  |
| 3151   | Layout 1 | `012ee51f6081`  |
| 3144   | Layout 1 | `012ee51f6081`  |
| 3133   | Layout 1 | `012ee51f6081`  |
| 3125   | Layout 1 | `012ee51f6081`  |
| 3118   | Layout 1 | `012ee51f6081`  |
| 3111   | Layout 1 | `012ee51f6081`  |
| 3103   | Layout 1 | `012ee51f6081`  |
| 3095   | Layout 1 | `012ee51f6081`  |
| 3086   | Layout 1 | `012ee51f6081`  |
| 3072   | Layout 1 | `012ee51f6081`  |
| 3062   | Layout 1 | `012ee51f6081`  |
| 3052   | Layout 1 | `012ee51f6081`  |
| 3045   | Layout 1 | `012ee51f6081`  |
| 3037   | Layout 1 | `012ee51f6081`  |
| 3030   | Layout 1 | `012ee51f6081`  |
| 3021   | Layout 1 | `012ee51f6081`  |
| 3012   | Layout 1 | `012ee51f6081`  |
| 3002   | Layout 1 | `012ee51f6081`  |
| 2995   | Layout 1 | `012ee51f6081`  |
| 2987   | Layout 1 | `012ee51f6081`  |
| 2978   | Layout 1 | `012ee51f6081`  |
| 2970   | Layout 1 | `012ee51f6081`  |
| 2959   | Layout 1 | `012ee51f6081`  |
| 2951   | Layout 1 | `012ee51f6081`  |
| 2942   | Layout 1 | `012ee51f6081`  |
| 2935   | Layout 1 | `012ee51f6081`  |
| 2932   | Layout 1 | `012ee51f6081`  |
| 2923   | Layout 1 | `012ee51f6081`  |
| 2919   | Layout 1 | `012ee51f6081`  |
| 2907   | Layout 1 | `012ee51f6081`  |
| 2900   | Layout 1 | `012ee51f6081`  |
| 2891   | Layout 1 | `012ee51f6081`  |
| 2882   | Layout 1 | `012ee51f6081`  |
| 2872   | Layout 1 | `012ee51f6081`  |
| 2863   | Layout 1 | `012ee51f6081`  |
| 2855   | Layout 1 | `012ee51f6081`  |
| 2849   | Layout 1 | `012ee51f6081`  |
| 2844   | Layout 1 | `012ee51f6081`  |
| 2834   | Layout 1 | `012ee51f6081`  |
| 2825   | Layout 1 | `012ee51f6081`  |
| 2819   | Layout 1 | `012ee51f6081`  |
| 2811   | Layout 1 | `012ee51f6081`  |
| 2803   | Layout 1 | `012ee51f6081`  |
| 2794   | Layout 1 | `012ee51f6081`  |
| 2783   | Layout 1 | `012ee51f6081`  |
| 2774   | Layout 1 | `012ee51f6081`  |
| 2765   | Layout 1 | `012ee51f6081`  |
| 2756   | Layout 1 | `012ee51f6081`  |
| 2750   | Layout 1 | `012ee51f6081`  |
| 2743   | Layout 1 | `012ee51f6081`  |
| 2736   | Layout 1 | `012ee51f6081`  |
| 2726   | Layout 1 | `012ee51f6081`  |
| 2717   | Layout 1 | `012ee51f6081`  |
| 2709   | Layout 1 | `012ee51f6081`  |
| 2703   | Layout 1 | `012ee51f6081`  |
| 2695   | Layout 1 | `012ee51f6081`  |
| 2684   | Layout 1 | `012ee51f6081`  |
| 2672   | Layout 1 | `012ee51f6081`  |
| 2665   | Layout 1 | `012ee51f6081`  |
| 2657   | Layout 1 | `012ee51f6081`  |
| 2649   | Layout 1 | `012ee51f6081`  |
| 2644   | Layout 1 | `012ee51f6081`  |
| 2637   | Layout 1 | `012ee51f6081`  |
| 2629   | Layout 1 | `012ee51f6081`  |
| 2619   | Layout 1 | `012ee51f6081`  |
| 2612   | Layout 1 | `012ee51f6081`  |
| 2606   | Layout 1 | `012ee51f6081`  |
| 2602   | Layout 1 | `012ee51f6081`  |
| 2601   | Layout 1 | `012ee51f6081`  |
| 2592   | Layout 1 | `012ee51f6081`  |
| 2583   | Layout 1 | `012ee51f6081`  |
| 2575   | Layout 1 | `012ee51f6081`  |
| 2567   | Layout 1 | `012ee51f6081`  |
| 2560   | Layout 1 | `012ee51f6081`  |
| 2553   | Layout 1 | `012ee51f6081`  |
| 2545   | Layout 1 | `012ee51f6081`  |
| 2538   | Layout 1 | `012ee51f6081`  |
| 2529   | Layout 1 | `012ee51f6081`  |
| 2519   | Layout 1 | `012ee51f6081`  |
| 2513   | Layout 1 | `012ee51f6081`  |
| 2510   | Layout 1 | `012ee51f6081`  |
| 2507   | Layout 1 | `012ee51f6081`  |
| 2503   | Layout 1 | `012ee51f6081`  |
| 2498   | Layout 1 | `012ee51f6081`  |
| 2492   | Layout 1 | `012ee51f6081`  |
| 2487   | Layout 1 | `012ee51f6081`  |
| 2480   | Layout 1 | `012ee51f6081`  |
| 2474   | Layout 1 | `012ee51f6081`  |
| 2468   | Layout 1 | `012ee51f6081`  |
| 2460   | Layout 1 | `012ee51f6081`  |
| 2453   | Layout 1 | `012ee51f6081`  |
| 2444   | Layout 1 | `012ee51f6081`  |
| 2438   | Layout 1 | `012ee51f6081`  |
| 2434   | Layout 1 | `012ee51f6081`  |
| 2429   | Layout 1 | `012ee51f6081`  |
| 2421   | Layout 1 | `012ee51f6081`  |
| 2414   | Layout 1 | `012ee51f6081`  |
| 2407   | Layout 1 | `012ee51f6081`  |
| 2401   | Layout 1 | `012ee51f6081`  |
| 2397   | Layout 1 | `012ee51f6081`  |
| 2393   | Layout 1 | `012ee51f6081`  |
| 2384   | Layout 1 | `012ee51f6081`  |
| 2378   | Layout 1 | `012ee51f6081`  |
| 2372   | Layout 1 | `012ee51f6081`  |
| 2358   | Layout 1 | `012ee51f6081`  |
| 2352   | Layout 1 | `012ee51f6081`  |
| 2347   | Layout 1 | `012ee51f6081`  |
| 2343   | Layout 1 | `012ee51f6081`  |
| 2335   | Layout 1 | `012ee51f6081`  |
| 2327   | Layout 1 | `012ee51f6081`  |
| 2324   | Layout 1 | `012ee51f6081`  |
| 2319   | Layout 1 | `012ee51f6081`  |
| 2313   | Layout 1 | `012ee51f6081`  |
| 2308   | Layout 1 | `012ee51f6081`  |
| 2302   | Layout 1 | `012ee51f6081`  |
| 2295   | Layout 1 | `012ee51f6081`  |
| 2290   | Layout 1 | `012ee51f6081`  |
| 2284   | Layout 1 | `012ee51f6081`  |
| 2276   | Layout 1 | `012ee51f6081`  |
| 2269   | Layout 1 | `012ee51f6081`  |
| 2259   | Layout 1 | `012ee51f6081`  |
| 2250   | Layout 1 | `012ee51f6081`  |
| 2243   | Layout 1 | `012ee51f6081`  |
| 2235   | Layout 1 | `012ee51f6081`  |
| 2229   | Layout 1 | `012ee51f6081`  |
| 2224   | Layout 1 | `012ee51f6081`  |
| 2218   | Layout 1 | `012ee51f6081`  |
| 2215   | Layout 1 | `012ee51f6081`  |
| 2207   | Layout 1 | `012ee51f6081`  |
| 2203   | Layout 1 | `012ee51f6081`  |
| 2196   | Layout 1 | `012ee51f6081`  |
| 2192   | Layout 1 | `012ee51f6081`  |
| 2189   | Layout 1 | `012ee51f6081`  |
| 2183   | Layout 1 | `012ee51f6081`  |
| 2179   | Layout 1 | `012ee51f6081`  |
| 2171   | Layout 1 | `012ee51f6081`  |
| 2163   | Layout 1 | `012ee51f6081`  |
| 2156   | Layout 1 | `012ee51f6081`  |
| 2151   | Layout 1 | `012ee51f6081`  |
| 2147   | Layout 1 | `012ee51f6081`  |
| 2142   | Layout 1 | `012ee51f6081`  |
| 2138   | Layout 1 | `012ee51f6081`  |
| 2134   | Layout 1 | `012ee51f6081`  |
| 2130   | Layout 1 | `012ee51f6081`  |
| 2122   | Layout 1 | `012ee51f6081`  |
| 2107   | Layout 1 | `012ee51f6081`  |
| 2098   | Layout 1 | `012ee51f6081`  |
| 2089   | Layout 1 | `012ee51f6081`  |
| 2081   | Layout 1 | `012ee51f6081`  |
| 2073   | Layout 1 | `012ee51f6081`  |
| 2067   | Layout 1 | `012ee51f6081`  |
| 2063   | Layout 1 | `012ee51f6081`  |
| 2059   | Layout 1 | `012ee51f6081`  |
| 2052   | Layout 1 | `012ee51f6081`  |
| 2044   | Layout 1 | `012ee51f6081`  |
| 2039   | Layout 1 | `012ee51f6081`  |
| 2032   | Layout 1 | `012ee51f6081`  |
| 2025   | Layout 1 | `012ee51f6081`  |
| 2011   | Layout 1 | `012ee51f6081`  |
| 2005   | Layout 1 | `012ee51f6081`  |
| 2000   | Layout 1 | `012ee51f6081`  |
| 1996   | Layout 1 | `012ee51f6081`  |
| 1991   | Layout 1 | `012ee51f6081`  |
| 1985   | Layout 1 | `012ee51f6081`  |
| 1980   | Layout 1 | `012ee51f6081`  |
| 1969   | Layout 1 | `012ee51f6081`  |
| 1964   | Layout 1 | `012ee51f6081`  |
| 1958   | Layout 1 | `012ee51f6081`  |
| 1950   | Layout 1 | `012ee51f6081`  |
| 1945   | Layout 1 | `012ee51f6081`  |
| 1937   | Layout 1 | `012ee51f6081`  |
| 1933   | Layout 1 | `012ee51f6081`  |
| 1927   | Layout 1 | `012ee51f6081`  |
| 1921   | Layout 1 | `012ee51f6081`  |
| 1914   | Layout 1 | `012ee51f6081`  |
| 1908   | Layout 1 | `012ee51f6081`  |
| 1897   | Layout 1 | `012ee51f6081`  |
| 1892   | Layout 1 | `012ee51f6081`  |
| 1886   | Layout 1 | `012ee51f6081`  |
| 1881   | Layout 1 | `012ee51f6081`  |
| 1871   | Layout 1 | `012ee51f6081`  |
| 1866   | Layout 1 | `012ee51f6081`  |
| 1862   | Layout 1 | `012ee51f6081`  |
| 1854   | Layout 1 | `012ee51f6081`  |
| 1846   | Layout 1 | `012ee51f6081`  |
| 1838   | Layout 1 | `012ee51f6081`  |
| 1832   | Layout 1 | `012ee51f6081`  |
| 1826   | Layout 1 | `012ee51f6081`  |
| 1822   | Layout 1 | `012ee51f6081`  |
| 1818   | Layout 1 | `012ee51f6081`  |
| 1804   | Layout 1 | `012ee51f6081`  |
| 1794   | Layout 1 | `012ee51f6081`  |
| 1790   | Layout 1 | `012ee51f6081`  |
| 1784   | Layout 1 | `012ee51f6081`  |
| 1774   | Layout 1 | `012ee51f6081`  |
| 1771   | Layout 1 | `012ee51f6081`  |
| 1762   | Layout 1 | `012ee51f6081`  |
| 1759   | Layout 1 | `012ee51f6081`  |
| 1754   | Layout 1 | `012ee51f6081`  |
| 1749   | Layout 1 | `012ee51f6081`  |
| 1743   | Layout 1 | `012ee51f6081`  |
| 1737   | Layout 1 | `012ee51f6081`  |
| 1731   | Layout 1 | `012ee51f6081`  |
| 1725   | Layout 1 | `012ee51f6081`  |
| 1717   | Layout 1 | `012ee51f6081`  |
| 1710   | Layout 1 | `012ee51f6081`  |
| 1704   | Layout 1 | `012ee51f6081`  |
| 1698   | Layout 1 | `012ee51f6081`  |
| 1690   | Layout 1 | `012ee51f6081`  |
| 1685   | Layout 1 | `012ee51f6081`  |
| 1680   | Layout 1 | `012ee51f6081`  |
| 1674   | Layout 1 | `012ee51f6081`  |
| 1668   | Layout 1 | `012ee51f6081`  |
| 1659   | Layout 1 | `012ee51f6081`  |
| 1649   | Layout 1 | `012ee51f6081`  |
| 1642   | Layout 1 | `012ee51f6081`  |
| 1636   | Layout 1 | `012ee51f6081`  |
| 1628   | Layout 1 | `012ee51f6081`  |
| 1622   | Layout 1 | `012ee51f6081`  |
| 1614   | Layout 1 | `012ee51f6081`  |
| 1608   | Layout 1 | `012ee51f6081`  |
| 1602   | Layout 1 | `012ee51f6081`  |
| 1598   | Layout 1 | `012ee51f6081`  |
| 1594   | Layout 1 | `012ee51f6081`  |
| 1590   | Layout 1 | `012ee51f6081`  |
| 1587   | Layout 1 | `012ee51f6081`  |
| 1584   | Layout 1 | `012ee51f6081`  |
| 1579   | Layout 1 | `012ee51f6081`  |
| 1572   | Layout 1 | `012ee51f6081`  |
| 1565   | Layout 1 | `012ee51f6081`  |
| 1559   | Layout 1 | `012ee51f6081`  |
| 1554   | Layout 1 | `012ee51f6081`  |
| 1547   | Layout 1 | `012ee51f6081`  |
| 1537   | Layout 1 | `012ee51f6081`  |
| 1529   | Layout 1 | `012ee51f6081`  |
| 1524   | Layout 1 | `012ee51f6081`  |
| 1519   | Layout 1 | `012ee51f6081`  |
| 1509   | Layout 1 | `012ee51f6081`  |
| 1506   | Layout 1 | `012ee51f6081`  |
| 1504   | Layout 1 | `012ee51f6081`  |
| 1500   | Layout 1 | `012ee51f6081`  |
| 1493   | Layout 1 | `012ee51f6081`  |
| 1489   | Layout 1 | `012ee51f6081`  |
| 1485   | Layout 1 | `012ee51f6081`  |
| 1481   | Layout 1 | `012ee51f6081`  |
| 1474   | Layout 1 | `012ee51f6081`  |
| 1466   | Layout 1 | `012ee51f6081`  |
| 1462   | Layout 1 | `012ee51f6081`  |
| 1459   | Layout 1 | `012ee51f6081`  |
| 1453   | Layout 1 | `012ee51f6081`  |
| 1450   | Layout 1 | `012ee51f6081`  |
| 1445   | Layout 1 | `012ee51f6081`  |
| 1439   | Layout 1 | `012ee51f6081`  |
| 1433   | Layout 1 | `012ee51f6081`  |
| 1430   | Layout 1 | `012ee51f6081`  |
| 1426   | Layout 1 | `012ee51f6081`  |
| 1421   | Layout 1 | `012ee51f6081`  |
| 1417   | Layout 1 | `012ee51f6081`  |
| 1416   | Layout 1 | `012ee51f6081`  |
| 1409   | Layout 1 | `012ee51f6081`  |
| 1405   | Layout 1 | `012ee51f6081`  |
| 1401   | Layout 1 | `012ee51f6081`  |
| 1396   | Layout 1 | `012ee51f6081`  |
| 1391   | Layout 1 | `012ee51f6081`  |
| 1390   | Layout 1 | `012ee51f6081`  |
| 1386   | Layout 1 | `012ee51f6081`  |
| 1381   | Layout 1 | `012ee51f6081`  |
| 1379   | Layout 1 | `012ee51f6081`  |
| 1372   | Layout 1 | `012ee51f6081`  |
| 1366   | Layout 1 | `012ee51f6081`  |
| 1364   | Layout 1 | `012ee51f6081`  |
| 1363   | Layout 1 | `012ee51f6081`  |
| 1360   | Layout 1 | `012ee51f6081`  |
| 1358   | Layout 1 | `012ee51f6081`  |
| 1355   | Layout 1 | `012ee51f6081`  |
| 1351   | Layout 1 | `012ee51f6081`  |
| 1348   | Layout 1 | `012ee51f6081`  |
| 1346   | Layout 1 | `012ee51f6081`  |
| 1341   | Layout 1 | `012ee51f6081`  |
| 1340   | Layout 1 | `012ee51f6081`  |
| 1338   | Layout 1 | `012ee51f6081`  |
| 1335   | Layout 1 | `012ee51f6081`  |
| 1333   | Layout 1 | `012ee51f6081`  |
| 1329   | Layout 1 | `012ee51f6081`  |
| 1327   | Layout 1 | `012ee51f6081`  |
| 1324   | Layout 1 | `012ee51f6081`  |
| 1321   | Layout 1 | `012ee51f6081`  |
| 1319   | Layout 1 | `012ee51f6081`  |
| 1318   | Layout 1 | `012ee51f6081`  |
| 1316   | Layout 1 | `012ee51f6081`  |
| 1313   | Layout 1 | `012ee51f6081`  |
| 1311   | Layout 1 | `012ee51f6081`  |
| 1309   | Layout 1 | `012ee51f6081`  |
| 1304   | Layout 1 | `012ee51f6081`  |
| 1292   | Layout 1 | `012ee51f6081`  |
| 1286   | Layout 1 | `012ee51f6081`  |
| 1280   | Layout 1 | `012ee51f6081`  |
| 1276   | Layout 1 | `012ee51f6081`  |
| 1267   | Layout 1 | `012ee51f6081`  |
| 1261   | Layout 1 | `012ee51f6081`  |
| 1256   | Layout 1 | `012ee51f6081`  |
| 1250   | Layout 1 | `012ee51f6081`  |
| 1246   | Layout 1 | `012ee51f6081`  |
| 1239   | No file  | `012ee51f6081`  |
| 1230   | No file  | `012ee51f6081`  |
| 1226   | No file  | `012ee51f6081`  |
| 1220   | No file  | `012ee51f6081`  |
| 1217   | No file  | `012ee51f6081`  |
| 1211   | No file  | `012ee51f6081`  |
| 1210   | No file  | `012ee51f6081`  |
| 1208   | No file  | `012ee51f6081`  |
| 1203   | No file  | `012ee51f6081`  |
| 1197   | No file  | `012ee51f6081`  |
| 1194   | No file  | `012ee51f6081`  |
| 1192   | No file  | `012ee51f6081`  |
| 1187   | No file  | `012ee51f6081`  |
| 1183   | No file  | `012ee51f6081`  |
| 1177   | No file  | `012ee51f6081`  |
| 1173   | No file  | `012ee51f6081`  |
| 1167   | No file  | `012ee51f6081`  |
| 1164   | No file  | `012ee51f6081`  |
| 1156   | No file  | `012ee51f6081`  |
| 1149   | No file  | `012ee51f6081`  |
| 1144   | No file  | `012ee51f6081`  |
| 1137   | No file  | `012ee51f6081`  |
| 1132   | No file  | `012ee51f6081`  |
| 1127   | No file  | `012ee51f6081`  |
| 1122   | No file  | `012ee51f6081`  |
| 1118   | No file  | `012ee51f6081`  |
| 1114   | No file  | `012ee51f6081`  |
| 1109   | No file  | `012ee51f6081`  |
| 1102   | No file  | `012ee51f6081`  |
| 1096   | No file  | `012ee51f6081`  |
| 1088   | No file  | `012ee51f6081`  |
| 1081   | No file  | `012ee51f6081`  |
| 1076   | No file  | `012ee51f6081`  |
| 1069   | No file  | `012ee51f6081`  |
| 1064   | No file  | `012ee51f6081`  |
| 1058   | No file  | `012ee51f6081`  |
| 1051   | No file  | `012ee51f6081`  |
| 1044   | No file  | `012ee51f6081`  |
| 1036   | No file  | `012ee51f6081`  |
| 1026   | No file  | `012ee51f6081`  |
| 1016   | No file  | `012ee51f6081`  |
| 1009   | No file  | `012ee51f6081`  |
| 1005   | No file  | `012ee51f6081`  |
| 1000   | No file  | `012ee51f6081`  |
| 998    | No file  | `012ee51f6081`  |
| 990    | No file  | `012ee51f6081`  |
| 979    | No file  | `012ee51f6081`  |
| 972    | No file  | `012ee51f6081`  |
| 963    | No file  | `012ee51f6081`  |
| 955    | No file  | `012ee51f6081`  |
| 946    | No file  | `012ee51f6081`  |
| 938    | No file  | `012ee51f6081`  |
| 927    | No file  | `012ee51f6081`  |
| 911    | No file  | `012ee51f6081`  |
| 904    | No file  | `012ee51f6081`  |
| 899    | No file  | `012ee51f6081`  |
| 894    | No file  | `012ee51f6081`  |
| 885    | No file  | `012ee51f6081`  |
| 879    | No file  | `012ee51f6081`  |
| 872    | No file  | `012ee51f6081`  |
| 864    | No file  | `012ee51f6081`  |
| 855    | No file  | `012ee51f6081`  |
| 853    | No file  | `012ee51f6081`  |
| 845    | No file  | `012ee51f6081`  |
| 837    | No file  | `012ee51f6081`  |
| 829    | No file  | `012ee51f6081`  |
| 822    | No file  | `012ee51f6081`  |
| 814    | No file  | `012ee51f6081`  |
| 805    | No file  | `012ee51f6081`  |
| 794    | No file  | `012ee51f6081`  |
| 787    | No file  | `012ee51f6081`  |
| 780    | No file  | `012ee51f6081`  |
| 771    | No file  | `012ee51f6081`  |
| 760    | No file  | `012ee51f6081`  |
| 748    | No file  | `012ee51f6081`  |
| 741    | No file  | `012ee51f6081`  |
| 736    | No file  | `012ee51f6081`  |
| 731    | No file  | `012ee51f6081`  |
| 723    | No file  | `012ee51f6081`  |
| 711    | No file  | `012ee51f6081`  |
| 707    | No file  | `012ee51f6081`  |
| 697    | No file  | `012ee51f6081`  |
| 689    | No file  | `012ee51f6081`  |
| 683    | No file  | `012ee51f6081`  |
| 678    | No file  | `012ee51f6081`  |
| 670    | No file  | `012ee51f6081`  |
| 661    | No file  | `012ee51f6081`  |
| 656    | No file  | `012ee51f6081`  |
| 652    | No file  | `012ee51f6081`  |
| 643    | No file  | `012ee51f6081`  |
| 637    | No file  | `012ee51f6081`  |
| 630    | No file  | `012ee51f6081`  |
| 627    | No file  | `012ee51f6081`  |
| 621    | No file  | `012ee51f6081`  |
| 617    | No file  | `012ee51f6081`  |
| 615    | No file  | `012ee51f6081`  |
| 606    | No file  | `012ee51f6081`  |
| 599    | No file  | `012ee51f6081`  |
| 592    | No file  | `012ee51f6081`  |
| 586    | No file  | `012ee51f6081`  |
| 577    | No file  | `012ee51f6081`  |
| 569    | No file  | `012ee51f6081`  |
| 561    | No file  | `012ee51f6081`  |
| 554    | No file  | `012ee51f6081`  |
| 542    | No file  | `012ee51f6081`  |
| 532    | No file  | `012ee51f6081`  |
| 531    | No file  | `012ee51f6081`  |
| 526    | No file  | `012ee51f6081`  |
| 521    | No file  | `012ee51f6081`  |
| 517    | No file  | `012ee51f6081`  |
| 510    | No file  | `012ee51f6081`  |
| 508    | No file  | `012ee51f6081`  |
| 504    | No file  | `012ee51f6081`  |
| 497    | No file  | `012ee51f6081`  |
| 491    | No file  | `012ee51f6081`  |
| 485    | No file  | `012ee51f6081`  |
| 478    | No file  | `012ee51f6081`  |
| 472    | No file  | `012ee51f6081`  |
| 466    | No file  | `012ee51f6081`  |
| 457    | No file  | `012ee51f6081`  |
| 452    | No file  | `012ee51f6081`  |
| 449    | No file  | `012ee51f6081`  |
| 435    | No file  | `012ee51f6081`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

The file is exactly 32 bytes. Unlike DBSS records, it does not start with a record count; the first four bytes are the ASCII magic `PABR`.

| Offset  | Type    | Field                | Client 3473 | Notes                                                 |
| ------- | ------- | -------------------- | ----------- | ----------------------------------------------------- |
| `+0x00` | char[4] | magic                | `PABR`      | Fixed ASCII file signature                            |
| `+0x04` | u16     | use_gift_wp          | 5           | Energy spent on one gift (`UseGiftWp`)                |
| `+0x06` | u16     | use_propose_wp       | 5           | Energy spent on one confession (`UseProposeWp`)       |
| `+0x08` | u32     | min_propose_intimacy | 1000        | Lowest amity for a confession (`MinProposeIntimacy`)  |
| `+0x0C` | u64     | limit_gift_price     | 50000000    | Highest item price a gift may have (`LimitGiftPrice`) |
| `+0x14` | String Table | string_table    | empty       | See String Table                                      |
| `string_table+0x00` | u32 | table_start  | 20          | Offset of the string table (`0x14`)                   |
| `string_table+0x04` | u32 | zero         | 0           | Always `0`                                            |

### String Table (variable: 4 bytes + strings)

The empty string table and the 8 bytes after it are the end every PABR file has.

| Offset  | Type               | Field        | Notes                  |
| ------- | ------------------ | ------------ | ---------------------- |
| `+0x00` | u32                | string_count | Always `0`             |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Field Names

The four named fields are the columns of the one-row `NpcGift_Option` sheet, in sheet order, of the version 1784 server datasheets, also in the developer workbook `DataSheet_IntimacyDataTable.xlsm`. The sheet row is `5`, `5`, `1000`, `50000000`, the same values as client 3473, and a private server's own `npcgiftetc.bss` built from the sheet is byte-identical to the client 3473 file. The workbook's Korean column comments give the meanings:

| Column               | Comment             | English                                        |
| -------------------- | ------------------- | ---------------------------------------------- |
| `UseGiftWp`          | 선물 줄 때 기운 소모        | Energy spent when giving a gift                |
| `UseProposeWp`       | 고백 할 때 기운 소모        | Energy spent when confessing                   |
| `MinProposeIntimacy` | 고백 가능 최소 친밀도        | Lowest amity at which a confession is possible |
| `LimitGiftPrice`     | 선물할 수 있는 아이템 가격 한계값 | Price limit of an item that can be given       |

I checked the field widths in the game code of client 1784: it reads two u16, a u32 and a u64 and then expects the string table, so the price is a u64 and the former `unknown_10` is its high half.

Neither the 2016 client with debug symbols nor the code of the version 519 server emulator has a gift option type or loader; the workbook comments date the gift sheets to 2019-04-09. That server's `NpcGift_Option` table holds `0` in every column. The client Lua gift window (`panel_dialog_npcgift_renew.lua`) calls `ToClient_giveNpcGift` and `ToClient_proposeToNpc` and reads none of these values.

## Notes

- `npcgiftetc.bss` is self-contained; no offset companion has been observed.
- The block uses the same `PABR` magic seen in several compact BSS lookup and config files, but this file holds scalar config values, not a repeated table.
- Earlier versions of this doc called `use_gift_wp`, `use_propose_wp`, `min_propose_intimacy`, the low half of `limit_gift_price` and `table_start` `config_a` to `config_e`, and then `unknown_04` to `unknown_18`.
- The file is byte-identical in the pre-2026-09-27 fixture and the 2026-09-27 client.
