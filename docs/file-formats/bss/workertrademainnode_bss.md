# `workertrademainnode.bss` Format

## Purpose

The prices of the worker trade goods in each trade city of older clients: what
a company pays for an item there and what the city pays for it. The goods are
the rows of [`workertradeitem.bss`](workertradeitem_bss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                      | Bytes | Records          | Row bytes |
| ------ | ------------- | ------------------------- | ----- | ---------------- | --------- |
| 2      | 805 and later | `workertrademainnode.bss` | 3,440 | 140 Item, 5 Node | 24        |
| 1      | 435 to 794    | `workertrademainnode.bss` | 3,424 | 140 Item, 5 Node | 24        |

| Layout | File                      | Known            | Unknown    |
| ------ | ------------------------- | ---------------- | ---------- |
| 2      | `workertrademainnode.bss` | 3,440 B (100.0%) | 0 B (0.0%) |
| 1      | `workertrademainnode.bss` | 3,424 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `8d4015240378`  |
| 3561   | No file  | `8d4015240378`  |
| 3537   | No file  | `8d4015240378`  |
| 3483   | No file  | `8d4015240378`  |
| 3482   | No file  | `8d4015240378`  |
| 3474   | No file  | `8d4015240378`  |
| 3473   | No file  | `8d4015240378`  |
| 3464   | No file  | `8d4015240378`  |
| 3458   | No file  | `8d4015240378`  |
| 3454   | No file  | `8d4015240378`  |
| 3444   | No file  | `8d4015240378`  |
| 3435   | No file  | `8d4015240378`  |
| 3426   | No file  | `8d4015240378`  |
| 3418   | No file  | `8d4015240378`  |
| 3412   | No file  | `8d4015240378`  |
| 3402   | No file  | `8d4015240378`  |
| 3396   | No file  | `8d4015240378`  |
| 3387   | No file  | `8d4015240378`  |
| 3381   | No file  | `8d4015240378`  |
| 3373   | No file  | `8d4015240378`  |
| 3364   | No file  | `8d4015240378`  |
| 3356   | No file  | `8d4015240378`  |
| 3349   | No file  | `8d4015240378`  |
| 3342   | No file  | `8d4015240378`  |
| 3335   | No file  | `8d4015240378`  |
| 3326   | No file  | `8d4015240378`  |
| 3321   | No file  | `8d4015240378`  |
| 3314   | No file  | `8d4015240378`  |
| 3303   | No file  | `8d4015240378`  |
| 3302   | No file  | `8d4015240378`  |
| 3293   | No file  | `8d4015240378`  |
| 3283   | No file  | `8d4015240378`  |
| 3275   | No file  | `8d4015240378`  |
| 3267   | No file  | `8d4015240378`  |
| 3258   | No file  | `8d4015240378`  |
| 3251   | No file  | `8d4015240378`  |
| 3242   | No file  | `8d4015240378`  |
| 3235   | No file  | `8d4015240378`  |
| 3229   | No file  | `8d4015240378`  |
| 3212   | No file  | `8d4015240378`  |
| 3203   | No file  | `8d4015240378`  |
| 3193   | No file  | `8d4015240378`  |
| 3186   | No file  | `8d4015240378`  |
| 3177   | No file  | `8d4015240378`  |
| 3169   | No file  | `8d4015240378`  |
| 3158   | No file  | `8d4015240378`  |
| 3151   | No file  | `8d4015240378`  |
| 3144   | Layout 2 | `8d4015240378`  |
| 3133   | Layout 2 | `8d4015240378`  |
| 3125   | Layout 2 | `8d4015240378`  |
| 3118   | Layout 2 | `8d4015240378`  |
| 3111   | Layout 2 | `8d4015240378`  |
| 3103   | Layout 2 | `8d4015240378`  |
| 3095   | Layout 2 | `8d4015240378`  |
| 3086   | Layout 2 | `8d4015240378`  |
| 3072   | Layout 2 | `8d4015240378`  |
| 3062   | Layout 2 | `8d4015240378`  |
| 3052   | Layout 2 | `8d4015240378`  |
| 3045   | Layout 2 | `8d4015240378`  |
| 3037   | Layout 2 | `8d4015240378`  |
| 3030   | Layout 2 | `8d4015240378`  |
| 3021   | Layout 2 | `8d4015240378`  |
| 3012   | Layout 2 | `8d4015240378`  |
| 3002   | Layout 2 | `8d4015240378`  |
| 2995   | Layout 2 | `8d4015240378`  |
| 2987   | Layout 2 | `8d4015240378`  |
| 2978   | Layout 2 | `8d4015240378`  |
| 2970   | Layout 2 | `8d4015240378`  |
| 2959   | Layout 2 | `8d4015240378`  |
| 2951   | Layout 2 | `8d4015240378`  |
| 2942   | Layout 2 | `8d4015240378`  |
| 2935   | Layout 2 | `8d4015240378`  |
| 2932   | Layout 2 | `8d4015240378`  |
| 2923   | Layout 2 | `8d4015240378`  |
| 2919   | Layout 2 | `8d4015240378`  |
| 2907   | Layout 2 | `8d4015240378`  |
| 2900   | Layout 2 | `8d4015240378`  |
| 2891   | Layout 2 | `8d4015240378`  |
| 2882   | Layout 2 | `8d4015240378`  |
| 2872   | Layout 2 | `8d4015240378`  |
| 2863   | Layout 2 | `8d4015240378`  |
| 2855   | Layout 2 | `8d4015240378`  |
| 2849   | Layout 2 | `8d4015240378`  |
| 2844   | Layout 2 | `8d4015240378`  |
| 2834   | Layout 2 | `8d4015240378`  |
| 2825   | Layout 2 | `8d4015240378`  |
| 2819   | Layout 2 | `8d4015240378`  |
| 2811   | Layout 2 | `8d4015240378`  |
| 2803   | Layout 2 | `8d4015240378`  |
| 2794   | Layout 2 | `8d4015240378`  |
| 2783   | Layout 2 | `8d4015240378`  |
| 2774   | Layout 2 | `8d4015240378`  |
| 2765   | Layout 2 | `8d4015240378`  |
| 2756   | Layout 2 | `8d4015240378`  |
| 2750   | Layout 2 | `8d4015240378`  |
| 2743   | Layout 2 | `8d4015240378`  |
| 2736   | Layout 2 | `8d4015240378`  |
| 2726   | Layout 2 | `8d4015240378`  |
| 2717   | Layout 2 | `8d4015240378`  |
| 2709   | Layout 2 | `8d4015240378`  |
| 2703   | Layout 2 | `8d4015240378`  |
| 2695   | Layout 2 | `8d4015240378`  |
| 2684   | Layout 2 | `8d4015240378`  |
| 2672   | Layout 2 | `8d4015240378`  |
| 2665   | Layout 2 | `8d4015240378`  |
| 2657   | Layout 2 | `8d4015240378`  |
| 2649   | Layout 2 | `8d4015240378`  |
| 2644   | Layout 2 | `8d4015240378`  |
| 2637   | Layout 2 | `8d4015240378`  |
| 2629   | Layout 2 | `8d4015240378`  |
| 2619   | Layout 2 | `8d4015240378`  |
| 2612   | Layout 2 | `8d4015240378`  |
| 2606   | Layout 2 | `8d4015240378`  |
| 2602   | Layout 2 | `8d4015240378`  |
| 2601   | Layout 2 | `8d4015240378`  |
| 2592   | Layout 2 | `8d4015240378`  |
| 2583   | Layout 2 | `8d4015240378`  |
| 2575   | Layout 2 | `8d4015240378`  |
| 2567   | Layout 2 | `8d4015240378`  |
| 2560   | Layout 2 | `8d4015240378`  |
| 2553   | Layout 2 | `8d4015240378`  |
| 2545   | Layout 2 | `8d4015240378`  |
| 2538   | Layout 2 | `8d4015240378`  |
| 2529   | Layout 2 | `8d4015240378`  |
| 2519   | Layout 2 | `8d4015240378`  |
| 2513   | Layout 2 | `8d4015240378`  |
| 2510   | Layout 2 | `8d4015240378`  |
| 2507   | Layout 2 | `8d4015240378`  |
| 2503   | Layout 2 | `8d4015240378`  |
| 2498   | Layout 2 | `8d4015240378`  |
| 2492   | Layout 2 | `8d4015240378`  |
| 2487   | Layout 2 | `8d4015240378`  |
| 2480   | Layout 2 | `8d4015240378`  |
| 2474   | Layout 2 | `8d4015240378`  |
| 2468   | Layout 2 | `8d4015240378`  |
| 2460   | Layout 2 | `8d4015240378`  |
| 2453   | Layout 2 | `8d4015240378`  |
| 2444   | Layout 2 | `8d4015240378`  |
| 2438   | Layout 2 | `8d4015240378`  |
| 2434   | Layout 2 | `8d4015240378`  |
| 2429   | Layout 2 | `8d4015240378`  |
| 2421   | Layout 2 | `8d4015240378`  |
| 2414   | Layout 2 | `8d4015240378`  |
| 2407   | Layout 2 | `8d4015240378`  |
| 2401   | Layout 2 | `8d4015240378`  |
| 2397   | Layout 2 | `8d4015240378`  |
| 2393   | Layout 2 | `8d4015240378`  |
| 2384   | Layout 2 | `8d4015240378`  |
| 2378   | Layout 2 | `8d4015240378`  |
| 2372   | Layout 2 | `8d4015240378`  |
| 2358   | Layout 2 | `8d4015240378`  |
| 2352   | Layout 2 | `8d4015240378`  |
| 2347   | Layout 2 | `8d4015240378`  |
| 2343   | Layout 2 | `8d4015240378`  |
| 2335   | Layout 2 | `8d4015240378`  |
| 2327   | Layout 2 | `8d4015240378`  |
| 2324   | Layout 2 | `8d4015240378`  |
| 2319   | Layout 2 | `8d4015240378`  |
| 2313   | Layout 2 | `8d4015240378`  |
| 2308   | Layout 2 | `8d4015240378`  |
| 2302   | Layout 2 | `8d4015240378`  |
| 2295   | Layout 2 | `8d4015240378`  |
| 2290   | Layout 2 | `8d4015240378`  |
| 2284   | Layout 2 | `8d4015240378`  |
| 2276   | Layout 2 | `8d4015240378`  |
| 2269   | Layout 2 | `8d4015240378`  |
| 2259   | Layout 2 | `8d4015240378`  |
| 2250   | Layout 2 | `8d4015240378`  |
| 2243   | Layout 2 | `8d4015240378`  |
| 2235   | Layout 2 | `8d4015240378`  |
| 2229   | Layout 2 | `8d4015240378`  |
| 2224   | Layout 2 | `8d4015240378`  |
| 2218   | Layout 2 | `8d4015240378`  |
| 2215   | Layout 2 | `8d4015240378`  |
| 2207   | Layout 2 | `8d4015240378`  |
| 2203   | Layout 2 | `8d4015240378`  |
| 2196   | Layout 2 | `8d4015240378`  |
| 2192   | Layout 2 | `8d4015240378`  |
| 2189   | Layout 2 | `8d4015240378`  |
| 2183   | Layout 2 | `8d4015240378`  |
| 2179   | Layout 2 | `8d4015240378`  |
| 2171   | Layout 2 | `8d4015240378`  |
| 2163   | Layout 2 | `8d4015240378`  |
| 2156   | Layout 2 | `8d4015240378`  |
| 2151   | Layout 2 | `8d4015240378`  |
| 2147   | Layout 2 | `8d4015240378`  |
| 2142   | Layout 2 | `8d4015240378`  |
| 2138   | Layout 2 | `8d4015240378`  |
| 2134   | Layout 2 | `8d4015240378`  |
| 2130   | Layout 2 | `8d4015240378`  |
| 2122   | Layout 2 | `8d4015240378`  |
| 2107   | Layout 2 | `8d4015240378`  |
| 2098   | Layout 2 | `8d4015240378`  |
| 2089   | Layout 2 | `8d4015240378`  |
| 2081   | Layout 2 | `8d4015240378`  |
| 2073   | Layout 2 | `8d4015240378`  |
| 2067   | Layout 2 | `8d4015240378`  |
| 2063   | Layout 2 | `8d4015240378`  |
| 2059   | Layout 2 | `8d4015240378`  |
| 2052   | Layout 2 | `8d4015240378`  |
| 2044   | Layout 2 | `8d4015240378`  |
| 2039   | Layout 2 | `8d4015240378`  |
| 2032   | Layout 2 | `8d4015240378`  |
| 2025   | Layout 2 | `8d4015240378`  |
| 2011   | Layout 2 | `8d4015240378`  |
| 2005   | Layout 2 | `8d4015240378`  |
| 2000   | Layout 2 | `8d4015240378`  |
| 1996   | Layout 2 | `8d4015240378`  |
| 1991   | Layout 2 | `8d4015240378`  |
| 1985   | Layout 2 | `8d4015240378`  |
| 1980   | Layout 2 | `8d4015240378`  |
| 1969   | Layout 2 | `8d4015240378`  |
| 1964   | Layout 2 | `8d4015240378`  |
| 1958   | Layout 2 | `8d4015240378`  |
| 1950   | Layout 2 | `8d4015240378`  |
| 1945   | Layout 2 | `8d4015240378`  |
| 1937   | Layout 2 | `8d4015240378`  |
| 1933   | Layout 2 | `8d4015240378`  |
| 1927   | Layout 2 | `8d4015240378`  |
| 1921   | Layout 2 | `8d4015240378`  |
| 1914   | Layout 2 | `8d4015240378`  |
| 1908   | Layout 2 | `8d4015240378`  |
| 1897   | Layout 2 | `8d4015240378`  |
| 1892   | Layout 2 | `8d4015240378`  |
| 1886   | Layout 2 | `8d4015240378`  |
| 1881   | Layout 2 | `8d4015240378`  |
| 1871   | Layout 2 | `8d4015240378`  |
| 1866   | Layout 2 | `8d4015240378`  |
| 1862   | Layout 2 | `8d4015240378`  |
| 1854   | Layout 2 | `8d4015240378`  |
| 1846   | Layout 2 | `8d4015240378`  |
| 1838   | Layout 2 | `8d4015240378`  |
| 1832   | Layout 2 | `8d4015240378`  |
| 1826   | Layout 2 | `8d4015240378`  |
| 1822   | Layout 2 | `8d4015240378`  |
| 1818   | Layout 2 | `8d4015240378`  |
| 1804   | Layout 2 | `8d4015240378`  |
| 1794   | Layout 2 | `8d4015240378`  |
| 1790   | Layout 2 | `8d4015240378`  |
| 1784   | Layout 2 | `8d4015240378`  |
| 1774   | Layout 2 | `8d4015240378`  |
| 1771   | Layout 2 | `8d4015240378`  |
| 1762   | Layout 2 | `8d4015240378`  |
| 1759   | Layout 2 | `8d4015240378`  |
| 1754   | Layout 2 | `8d4015240378`  |
| 1749   | Layout 2 | `8d4015240378`  |
| 1743   | Layout 2 | `8d4015240378`  |
| 1737   | Layout 2 | `8d4015240378`  |
| 1731   | Layout 2 | `8d4015240378`  |
| 1725   | Layout 2 | `8d4015240378`  |
| 1717   | Layout 2 | `8d4015240378`  |
| 1710   | Layout 2 | `8d4015240378`  |
| 1704   | Layout 2 | `8d4015240378`  |
| 1698   | Layout 2 | `8d4015240378`  |
| 1690   | Layout 2 | `8d4015240378`  |
| 1685   | Layout 2 | `8d4015240378`  |
| 1680   | Layout 2 | `8d4015240378`  |
| 1674   | Layout 2 | `8d4015240378`  |
| 1668   | Layout 2 | `8d4015240378`  |
| 1659   | Layout 2 | `8d4015240378`  |
| 1649   | Layout 2 | `8d4015240378`  |
| 1642   | Layout 2 | `8d4015240378`  |
| 1636   | Layout 2 | `8d4015240378`  |
| 1628   | Layout 2 | `8d4015240378`  |
| 1622   | Layout 2 | `8d4015240378`  |
| 1614   | Layout 2 | `8d4015240378`  |
| 1608   | Layout 2 | `8d4015240378`  |
| 1602   | Layout 2 | `8d4015240378`  |
| 1598   | Layout 2 | `8d4015240378`  |
| 1594   | Layout 2 | `8d4015240378`  |
| 1590   | Layout 2 | `8d4015240378`  |
| 1587   | Layout 2 | `8d4015240378`  |
| 1584   | Layout 2 | `8d4015240378`  |
| 1579   | Layout 2 | `8d4015240378`  |
| 1572   | Layout 2 | `8d4015240378`  |
| 1565   | Layout 2 | `8d4015240378`  |
| 1559   | Layout 2 | `8d4015240378`  |
| 1554   | Layout 2 | `8d4015240378`  |
| 1547   | Layout 2 | `8d4015240378`  |
| 1537   | Layout 2 | `8d4015240378`  |
| 1529   | Layout 2 | `8d4015240378`  |
| 1524   | Layout 2 | `8d4015240378`  |
| 1519   | Layout 2 | `8d4015240378`  |
| 1509   | Layout 2 | `8d4015240378`  |
| 1506   | Layout 2 | `8d4015240378`  |
| 1504   | Layout 2 | `8d4015240378`  |
| 1500   | Layout 2 | `8d4015240378`  |
| 1493   | Layout 2 | `8d4015240378`  |
| 1489   | Layout 2 | `8d4015240378`  |
| 1485   | Layout 2 | `8d4015240378`  |
| 1481   | Layout 2 | `8d4015240378`  |
| 1474   | Layout 2 | `8d4015240378`  |
| 1466   | Layout 2 | `8d4015240378`  |
| 1462   | Layout 2 | `8d4015240378`  |
| 1459   | Layout 2 | `8d4015240378`  |
| 1453   | Layout 2 | `8d4015240378`  |
| 1450   | Layout 2 | `8d4015240378`  |
| 1445   | Layout 2 | `8d4015240378`  |
| 1439   | Layout 2 | `8d4015240378`  |
| 1433   | Layout 2 | `8d4015240378`  |
| 1430   | Layout 2 | `8d4015240378`  |
| 1426   | Layout 2 | `8d4015240378`  |
| 1421   | Layout 2 | `8d4015240378`  |
| 1417   | Layout 2 | `8d4015240378`  |
| 1416   | Layout 2 | `8d4015240378`  |
| 1409   | Layout 2 | `8d4015240378`  |
| 1405   | Layout 2 | `8d4015240378`  |
| 1401   | Layout 2 | `8d4015240378`  |
| 1396   | Layout 2 | `8d4015240378`  |
| 1391   | Layout 2 | `8d4015240378`  |
| 1390   | Layout 2 | `8d4015240378`  |
| 1386   | Layout 2 | `8d4015240378`  |
| 1381   | Layout 2 | `8d4015240378`  |
| 1379   | Layout 2 | `8d4015240378`  |
| 1372   | Layout 2 | `8d4015240378`  |
| 1366   | Layout 2 | `8d4015240378`  |
| 1364   | Layout 2 | `8d4015240378`  |
| 1363   | Layout 2 | `8d4015240378`  |
| 1360   | Layout 2 | `8d4015240378`  |
| 1358   | Layout 2 | `8d4015240378`  |
| 1355   | Layout 2 | `8d4015240378`  |
| 1351   | Layout 2 | `8d4015240378`  |
| 1348   | Layout 2 | `8d4015240378`  |
| 1346   | Layout 2 | `8d4015240378`  |
| 1341   | Layout 2 | `8d4015240378`  |
| 1340   | Layout 2 | `8d4015240378`  |
| 1338   | Layout 2 | `8d4015240378`  |
| 1335   | Layout 2 | `8d4015240378`  |
| 1333   | Layout 2 | `8d4015240378`  |
| 1329   | Layout 2 | `8d4015240378`  |
| 1327   | Layout 2 | `8d4015240378`  |
| 1324   | Layout 2 | `8d4015240378`  |
| 1321   | Layout 2 | `8d4015240378`  |
| 1319   | Layout 2 | `8d4015240378`  |
| 1318   | Layout 2 | `8d4015240378`  |
| 1316   | Layout 2 | `8d4015240378`  |
| 1313   | Layout 2 | `8d4015240378`  |
| 1311   | Layout 2 | `8d4015240378`  |
| 1309   | Layout 2 | `8d4015240378`  |
| 1304   | Layout 2 | `8d4015240378`  |
| 1292   | Layout 2 | `8d4015240378`  |
| 1286   | Layout 2 | `8d4015240378`  |
| 1280   | Layout 2 | `8d4015240378`  |
| 1276   | Layout 2 | `8d4015240378`  |
| 1267   | Layout 2 | `8d4015240378`  |
| 1261   | Layout 2 | `8d4015240378`  |
| 1256   | Layout 2 | `8d4015240378`  |
| 1250   | Layout 2 | `8d4015240378`  |
| 1246   | Layout 2 | `8d4015240378`  |
| 1239   | Layout 2 | `8d4015240378`  |
| 1230   | Layout 2 | `8d4015240378`  |
| 1226   | Layout 2 | `8d4015240378`  |
| 1220   | Layout 2 | `8d4015240378`  |
| 1217   | Layout 2 | `8d4015240378`  |
| 1211   | Layout 2 | `8d4015240378`  |
| 1210   | Layout 2 | `8d4015240378`  |
| 1208   | Layout 2 | `8d4015240378`  |
| 1203   | Layout 2 | `8d4015240378`  |
| 1197   | Layout 2 | `8d4015240378`  |
| 1194   | Layout 2 | `8d4015240378`  |
| 1192   | Layout 2 | `8d4015240378`  |
| 1187   | Layout 2 | `8d4015240378`  |
| 1183   | Layout 2 | `8d4015240378`  |
| 1177   | Layout 2 | `8d4015240378`  |
| 1173   | Layout 2 | `8d4015240378`  |
| 1167   | Layout 2 | `8d4015240378`  |
| 1164   | Layout 2 | `8d4015240378`  |
| 1156   | Layout 2 | `8d4015240378`  |
| 1149   | Layout 2 | `8d4015240378`  |
| 1144   | Layout 2 | `8d4015240378`  |
| 1137   | Layout 2 | `8d4015240378`  |
| 1132   | Layout 2 | `8d4015240378`  |
| 1127   | Layout 2 | `8d4015240378`  |
| 1122   | Layout 2 | `8d4015240378`  |
| 1118   | Layout 2 | `8d4015240378`  |
| 1114   | Layout 2 | `8d4015240378`  |
| 1109   | Layout 2 | `8d4015240378`  |
| 1102   | Layout 2 | `8d4015240378`  |
| 1096   | Layout 2 | `8d4015240378`  |
| 1088   | Layout 2 | `8d4015240378`  |
| 1081   | Layout 2 | `8d4015240378`  |
| 1076   | Layout 2 | `8d4015240378`  |
| 1069   | Layout 2 | `8d4015240378`  |
| 1064   | Layout 2 | `8d4015240378`  |
| 1058   | Layout 2 | `8d4015240378`  |
| 1051   | Layout 2 | `8d4015240378`  |
| 1044   | Layout 2 | `8d4015240378`  |
| 1036   | Layout 2 | `8d4015240378`  |
| 1026   | Layout 2 | `8d4015240378`  |
| 1016   | Layout 2 | `8d4015240378`  |
| 1009   | Layout 2 | `8d4015240378`  |
| 1005   | Layout 2 | `8d4015240378`  |
| 1000   | Layout 2 | `8d4015240378`  |
| 998    | Layout 2 | `8d4015240378`  |
| 990    | Layout 2 | `8d4015240378`  |
| 979    | Layout 2 | `8d4015240378`  |
| 972    | Layout 2 | `8d4015240378`  |
| 963    | Layout 2 | `8d4015240378`  |
| 955    | Layout 2 | `8d4015240378`  |
| 946    | Layout 2 | `8d4015240378`  |
| 938    | Layout 2 | `8d4015240378`  |
| 927    | Layout 2 | `8d4015240378`  |
| 911    | Layout 2 | `8d4015240378`  |
| 904    | Layout 2 | `8d4015240378`  |
| 899    | Layout 2 | `8d4015240378`  |
| 894    | Layout 2 | `8d4015240378`  |
| 885    | Layout 2 | `8d4015240378`  |
| 879    | Layout 2 | `8d4015240378`  |
| 872    | Layout 2 | `8d4015240378`  |
| 864    | Layout 2 | `8d4015240378`  |
| 855    | Layout 2 | `8d4015240378`  |
| 853    | Layout 2 | `8d4015240378`  |
| 845    | Layout 2 | `8d4015240378`  |
| 837    | Layout 2 | `8d4015240378`  |
| 829    | Layout 2 | `8d4015240378`  |
| 822    | Layout 2 | `8d4015240378`  |
| 814    | Layout 2 | `8d4015240378`  |
| 805    | Layout 2 | `8d4015240378`  |
| 794    | Layout 1 | `8d4015240378`  |
| 787    | Layout 1 | `8d4015240378`  |
| 780    | Layout 1 | `8d4015240378`  |
| 771    | Layout 1 | `8d4015240378`  |
| 760    | Layout 1 | `8d4015240378`  |
| 748    | Layout 1 | `8d4015240378`  |
| 741    | Layout 1 | `8d4015240378`  |
| 736    | Layout 1 | `8d4015240378`  |
| 731    | Layout 1 | `8d4015240378`  |
| 723    | Layout 1 | `8d4015240378`  |
| 711    | Layout 1 | `8d4015240378`  |
| 707    | Layout 1 | `8d4015240378`  |
| 697    | Layout 1 | `8d4015240378`  |
| 689    | Layout 1 | `8d4015240378`  |
| 683    | Layout 1 | `8d4015240378`  |
| 678    | Layout 1 | `8d4015240378`  |
| 670    | Layout 1 | `8d4015240378`  |
| 661    | Layout 1 | `8d4015240378`  |
| 656    | Layout 1 | `8d4015240378`  |
| 652    | Layout 1 | `8d4015240378`  |
| 643    | Layout 1 | `8d4015240378`  |
| 637    | Layout 1 | `8d4015240378`  |
| 630    | Layout 1 | `8d4015240378`  |
| 627    | Layout 1 | `8d4015240378`  |
| 621    | Layout 1 | `8d4015240378`  |
| 617    | Layout 1 | `8d4015240378`  |
| 615    | Layout 1 | `8d4015240378`  |
| 606    | Layout 1 | `8d4015240378`  |
| 599    | Layout 1 | `8d4015240378`  |
| 592    | Layout 1 | `8d4015240378`  |
| 586    | Layout 1 | `8d4015240378`  |
| 577    | Layout 1 | `8d4015240378`  |
| 569    | Layout 1 | `8d4015240378`  |
| 561    | Layout 1 | `8d4015240378`  |
| 554    | Layout 1 | `8d4015240378`  |
| 542    | Layout 1 | `8d4015240378`  |
| 532    | Layout 1 | `8d4015240378`  |
| 531    | Layout 1 | `8d4015240378`  |
| 526    | Layout 1 | `8d4015240378`  |
| 521    | Layout 1 | `8d4015240378`  |
| 517    | Layout 1 | `8d4015240378`  |
| 510    | Layout 1 | `8d4015240378`  |
| 508    | Layout 1 | `8d4015240378`  |
| 504    | Layout 1 | `8d4015240378`  |
| 497    | Layout 1 | `8d4015240378`  |
| 491    | Layout 1 | `8d4015240378`  |
| 485    | Layout 1 | `8d4015240378`  |
| 478    | Layout 1 | `8d4015240378`  |
| 472    | Layout 1 | `8d4015240378`  |
| 466    | Layout 1 | `8d4015240378`  |
| 457    | Layout 1 | `8d4015240378`  |
| 452    | Layout 1 | `8d4015240378`  |
| 449    | Layout 1 | `8d4015240378`  |
| 435    | Layout 1 | `8d4015240378`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                               |
| --------------------- | -------- | ---------------------------------- |
| `workertradeitem.bss` | Optional | The Korean name of each trade item |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type         | Field              | Notes                             |
| ------------------- | ------------ | ------------------ | --------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                      |
| `+0x04`             | u32          | count              | Number of trade cities            |
| `+0x08`             | Node[count]  | rows               | See Node                          |
| `rows+0x00`         | String Table | string_table       | See String Table                  |
| `string_table+0x00` | u32          | string_table_start | Absolute offset of `string_count` |
| `string_table+0x04` | u32          | zero               | Always `0`                        |

### Node (variable: 12 bytes + items)

| Offset  | Type             | Field            | Notes                                                                                                     |
| ------- | ---------------- | ---------------- | --------------------------------------------------------------------------------------------------------- |
| `+0x00` | u32              | waypoint_key     | Node key: `1` Velia, `1101` Altinova, `301` Heidel, `601` Calpheon and `1301` Valencia City (client 1784) |
| `+0x04` | u32              | waypoint_key_dup | Equals `waypoint_key`                                                                                     |
| `+0x08` | u32              | item_count       | `28` on every node (client 1784)                                                                          |
| `+0x0C` | Item[item_count] | items            | See Item                                                                                                  |

### Item (24 bytes)

| Offset  | Type | Field                 | Notes                                                                         |
| ------- | ---- | --------------------- | ----------------------------------------------------------------------------- |
| `+0x00` | u32  | trade_item_key        | [`workertradeitem.bss`](workertradeitem_bss.md) key                           |
| `+0x04` | u32  | trade_item_key_dup    | Equals `trade_item_key`                                                       |
| `+0x08` | i64  | buy_price_from_system | What the company pays, the item's `standard_price` on every row (client 1784) |
| `+0x10` | i64  | sell_price_to_system  | Base of what the city pays, see Notes                                         |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 1

The same nodes with no `PABR` magic, string table or trailer.

### File Layout

No `PABR` magic, no string table and no trailer.

| Offset  | Type        | Field | Notes          |
| ------- | ----------- | ----- | -------------- |
| `+0x00` | u32         | count | Number of rows |
| `+0x04` | Node[count] | rows  | See Node       |

## Field Names

The names are the columns of the `TradeMainNode_Table` sheet of the version 1784
server datasheets (`Waypoint`, `TradeItemKey`, `BuyPriceFromSystem`,
`SellPriceToSystem`). All 140 items of client 1784 equal the sheet in every
column.

## Notes

- The developer comment on `SellPriceToSystem`, dated 2017-02-13, gives the
  selling price as `SellPriceToSystem` plus a random 0 to 100% of it.
- On client 1784 the two prices are equal on all 28 items of Altinova. The other
  112 rows sell for more than they cost.
