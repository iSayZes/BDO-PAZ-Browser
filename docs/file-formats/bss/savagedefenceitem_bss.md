# `savagedefenceitem.bss` Format

## Purpose

The shop of the Savage Rift: the items a player buys during the defence and
their price, such as `[Savage] Barricade` for 15. The last client with the
file is 3186.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                    | Bytes | Records | Row bytes |
| ------ | ------------- | ----------------------- | ----- | ------- | --------- |
| 2      | 805 and later | `savagedefenceitem.bss` | 188   | 14 Row  | 12        |
| 1      | 435 to 794    | `savagedefenceitem.bss` | 184   | 15 Row  | 12        |

| Layout | File                    | Known          | Unknown    |
| ------ | ----------------------- | -------------- | ---------- |
| 2      | `savagedefenceitem.bss` | 188 B (100.0%) | 0 B (0.0%) |
| 1      | `savagedefenceitem.bss` | 184 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `44590617a8fe`  |
| 3561   | No file  | `44590617a8fe`  |
| 3537   | No file  | `44590617a8fe`  |
| 3483   | No file  | `44590617a8fe`  |
| 3482   | No file  | `44590617a8fe`  |
| 3474   | No file  | `44590617a8fe`  |
| 3473   | No file  | `44590617a8fe`  |
| 3464   | No file  | `44590617a8fe`  |
| 3458   | No file  | `44590617a8fe`  |
| 3454   | No file  | `44590617a8fe`  |
| 3444   | No file  | `44590617a8fe`  |
| 3435   | No file  | `44590617a8fe`  |
| 3426   | No file  | `44590617a8fe`  |
| 3418   | No file  | `44590617a8fe`  |
| 3412   | No file  | `44590617a8fe`  |
| 3402   | No file  | `44590617a8fe`  |
| 3396   | No file  | `44590617a8fe`  |
| 3387   | No file  | `44590617a8fe`  |
| 3381   | No file  | `44590617a8fe`  |
| 3373   | No file  | `44590617a8fe`  |
| 3364   | No file  | `44590617a8fe`  |
| 3356   | No file  | `44590617a8fe`  |
| 3349   | No file  | `44590617a8fe`  |
| 3342   | No file  | `44590617a8fe`  |
| 3335   | No file  | `44590617a8fe`  |
| 3326   | No file  | `44590617a8fe`  |
| 3321   | No file  | `44590617a8fe`  |
| 3314   | No file  | `44590617a8fe`  |
| 3303   | No file  | `44590617a8fe`  |
| 3302   | No file  | `44590617a8fe`  |
| 3293   | No file  | `44590617a8fe`  |
| 3283   | No file  | `44590617a8fe`  |
| 3275   | No file  | `44590617a8fe`  |
| 3267   | No file  | `44590617a8fe`  |
| 3258   | No file  | `44590617a8fe`  |
| 3251   | No file  | `44590617a8fe`  |
| 3242   | No file  | `44590617a8fe`  |
| 3235   | No file  | `44590617a8fe`  |
| 3229   | No file  | `44590617a8fe`  |
| 3212   | No file  | `44590617a8fe`  |
| 3203   | No file  | `44590617a8fe`  |
| 3193   | No file  | `44590617a8fe`  |
| 3186   | Layout 2 | `44590617a8fe`  |
| 3177   | Layout 2 | `44590617a8fe`  |
| 3169   | Layout 2 | `44590617a8fe`  |
| 3158   | Layout 2 | `44590617a8fe`  |
| 3151   | Layout 2 | `44590617a8fe`  |
| 3144   | Layout 2 | `44590617a8fe`  |
| 3133   | Layout 2 | `44590617a8fe`  |
| 3125   | Layout 2 | `44590617a8fe`  |
| 3118   | Layout 2 | `44590617a8fe`  |
| 3111   | Layout 2 | `44590617a8fe`  |
| 3103   | Layout 2 | `44590617a8fe`  |
| 3095   | Layout 2 | `44590617a8fe`  |
| 3086   | Layout 2 | `44590617a8fe`  |
| 3072   | Layout 2 | `44590617a8fe`  |
| 3062   | Layout 2 | `44590617a8fe`  |
| 3052   | Layout 2 | `44590617a8fe`  |
| 3045   | Layout 2 | `44590617a8fe`  |
| 3037   | Layout 2 | `44590617a8fe`  |
| 3030   | Layout 2 | `44590617a8fe`  |
| 3021   | Layout 2 | `44590617a8fe`  |
| 3012   | Layout 2 | `44590617a8fe`  |
| 3002   | Layout 2 | `44590617a8fe`  |
| 2995   | Layout 2 | `44590617a8fe`  |
| 2987   | Layout 2 | `44590617a8fe`  |
| 2978   | Layout 2 | `44590617a8fe`  |
| 2970   | Layout 2 | `44590617a8fe`  |
| 2959   | Layout 2 | `44590617a8fe`  |
| 2951   | Layout 2 | `44590617a8fe`  |
| 2942   | Layout 2 | `44590617a8fe`  |
| 2935   | Layout 2 | `44590617a8fe`  |
| 2932   | Layout 2 | `44590617a8fe`  |
| 2923   | Layout 2 | `44590617a8fe`  |
| 2919   | Layout 2 | `44590617a8fe`  |
| 2907   | Layout 2 | `44590617a8fe`  |
| 2900   | Layout 2 | `44590617a8fe`  |
| 2891   | Layout 2 | `44590617a8fe`  |
| 2882   | Layout 2 | `44590617a8fe`  |
| 2872   | Layout 2 | `44590617a8fe`  |
| 2863   | Layout 2 | `44590617a8fe`  |
| 2855   | Layout 2 | `44590617a8fe`  |
| 2849   | Layout 2 | `44590617a8fe`  |
| 2844   | Layout 2 | `44590617a8fe`  |
| 2834   | Layout 2 | `44590617a8fe`  |
| 2825   | Layout 2 | `44590617a8fe`  |
| 2819   | Layout 2 | `44590617a8fe`  |
| 2811   | Layout 2 | `44590617a8fe`  |
| 2803   | Layout 2 | `44590617a8fe`  |
| 2794   | Layout 2 | `44590617a8fe`  |
| 2783   | Layout 2 | `44590617a8fe`  |
| 2774   | Layout 2 | `44590617a8fe`  |
| 2765   | Layout 2 | `44590617a8fe`  |
| 2756   | Layout 2 | `44590617a8fe`  |
| 2750   | Layout 2 | `44590617a8fe`  |
| 2743   | Layout 2 | `44590617a8fe`  |
| 2736   | Layout 2 | `44590617a8fe`  |
| 2726   | Layout 2 | `44590617a8fe`  |
| 2717   | Layout 2 | `44590617a8fe`  |
| 2709   | Layout 2 | `44590617a8fe`  |
| 2703   | Layout 2 | `44590617a8fe`  |
| 2695   | Layout 2 | `44590617a8fe`  |
| 2684   | Layout 2 | `44590617a8fe`  |
| 2672   | Layout 2 | `44590617a8fe`  |
| 2665   | Layout 2 | `44590617a8fe`  |
| 2657   | Layout 2 | `44590617a8fe`  |
| 2649   | Layout 2 | `44590617a8fe`  |
| 2644   | Layout 2 | `44590617a8fe`  |
| 2637   | Layout 2 | `44590617a8fe`  |
| 2629   | Layout 2 | `44590617a8fe`  |
| 2619   | Layout 2 | `44590617a8fe`  |
| 2612   | Layout 2 | `44590617a8fe`  |
| 2606   | Layout 2 | `44590617a8fe`  |
| 2602   | Layout 2 | `44590617a8fe`  |
| 2601   | Layout 2 | `44590617a8fe`  |
| 2592   | Layout 2 | `44590617a8fe`  |
| 2583   | Layout 2 | `44590617a8fe`  |
| 2575   | Layout 2 | `44590617a8fe`  |
| 2567   | Layout 2 | `44590617a8fe`  |
| 2560   | Layout 2 | `44590617a8fe`  |
| 2553   | Layout 2 | `44590617a8fe`  |
| 2545   | Layout 2 | `44590617a8fe`  |
| 2538   | Layout 2 | `44590617a8fe`  |
| 2529   | Layout 2 | `44590617a8fe`  |
| 2519   | Layout 2 | `44590617a8fe`  |
| 2513   | Layout 2 | `44590617a8fe`  |
| 2510   | Layout 2 | `44590617a8fe`  |
| 2507   | Layout 2 | `44590617a8fe`  |
| 2503   | Layout 2 | `44590617a8fe`  |
| 2498   | Layout 2 | `44590617a8fe`  |
| 2492   | Layout 2 | `44590617a8fe`  |
| 2487   | Layout 2 | `44590617a8fe`  |
| 2480   | Layout 2 | `44590617a8fe`  |
| 2474   | Layout 2 | `44590617a8fe`  |
| 2468   | Layout 2 | `44590617a8fe`  |
| 2460   | Layout 2 | `44590617a8fe`  |
| 2453   | Layout 2 | `44590617a8fe`  |
| 2444   | Layout 2 | `44590617a8fe`  |
| 2438   | Layout 2 | `44590617a8fe`  |
| 2434   | Layout 2 | `44590617a8fe`  |
| 2429   | Layout 2 | `44590617a8fe`  |
| 2421   | Layout 2 | `44590617a8fe`  |
| 2414   | Layout 2 | `44590617a8fe`  |
| 2407   | Layout 2 | `44590617a8fe`  |
| 2401   | Layout 2 | `44590617a8fe`  |
| 2397   | Layout 2 | `44590617a8fe`  |
| 2393   | Layout 2 | `44590617a8fe`  |
| 2384   | Layout 2 | `44590617a8fe`  |
| 2378   | Layout 2 | `44590617a8fe`  |
| 2372   | Layout 2 | `44590617a8fe`  |
| 2358   | Layout 2 | `44590617a8fe`  |
| 2352   | Layout 2 | `44590617a8fe`  |
| 2347   | Layout 2 | `44590617a8fe`  |
| 2343   | Layout 2 | `44590617a8fe`  |
| 2335   | Layout 2 | `44590617a8fe`  |
| 2327   | Layout 2 | `44590617a8fe`  |
| 2324   | Layout 2 | `44590617a8fe`  |
| 2319   | Layout 2 | `44590617a8fe`  |
| 2313   | Layout 2 | `44590617a8fe`  |
| 2308   | Layout 2 | `44590617a8fe`  |
| 2302   | Layout 2 | `44590617a8fe`  |
| 2295   | Layout 2 | `44590617a8fe`  |
| 2290   | Layout 2 | `44590617a8fe`  |
| 2284   | Layout 2 | `44590617a8fe`  |
| 2276   | Layout 2 | `44590617a8fe`  |
| 2269   | Layout 2 | `44590617a8fe`  |
| 2259   | Layout 2 | `44590617a8fe`  |
| 2250   | Layout 2 | `44590617a8fe`  |
| 2243   | Layout 2 | `44590617a8fe`  |
| 2235   | Layout 2 | `44590617a8fe`  |
| 2229   | Layout 2 | `44590617a8fe`  |
| 2224   | Layout 2 | `44590617a8fe`  |
| 2218   | Layout 2 | `44590617a8fe`  |
| 2215   | Layout 2 | `44590617a8fe`  |
| 2207   | Layout 2 | `44590617a8fe`  |
| 2203   | Layout 2 | `44590617a8fe`  |
| 2196   | Layout 2 | `44590617a8fe`  |
| 2192   | Layout 2 | `44590617a8fe`  |
| 2189   | Layout 2 | `44590617a8fe`  |
| 2183   | Layout 2 | `44590617a8fe`  |
| 2179   | Layout 2 | `44590617a8fe`  |
| 2171   | Layout 2 | `44590617a8fe`  |
| 2163   | Layout 2 | `44590617a8fe`  |
| 2156   | Layout 2 | `44590617a8fe`  |
| 2151   | Layout 2 | `44590617a8fe`  |
| 2147   | Layout 2 | `44590617a8fe`  |
| 2142   | Layout 2 | `44590617a8fe`  |
| 2138   | Layout 2 | `44590617a8fe`  |
| 2134   | Layout 2 | `44590617a8fe`  |
| 2130   | Layout 2 | `44590617a8fe`  |
| 2122   | Layout 2 | `44590617a8fe`  |
| 2107   | Layout 2 | `44590617a8fe`  |
| 2098   | Layout 2 | `44590617a8fe`  |
| 2089   | Layout 2 | `44590617a8fe`  |
| 2081   | Layout 2 | `44590617a8fe`  |
| 2073   | Layout 2 | `44590617a8fe`  |
| 2067   | Layout 2 | `44590617a8fe`  |
| 2063   | Layout 2 | `44590617a8fe`  |
| 2059   | Layout 2 | `44590617a8fe`  |
| 2052   | Layout 2 | `44590617a8fe`  |
| 2044   | Layout 2 | `44590617a8fe`  |
| 2039   | Layout 2 | `44590617a8fe`  |
| 2032   | Layout 2 | `44590617a8fe`  |
| 2025   | Layout 2 | `44590617a8fe`  |
| 2011   | Layout 2 | `44590617a8fe`  |
| 2005   | Layout 2 | `44590617a8fe`  |
| 2000   | Layout 2 | `44590617a8fe`  |
| 1996   | Layout 2 | `44590617a8fe`  |
| 1991   | Layout 2 | `44590617a8fe`  |
| 1985   | Layout 2 | `44590617a8fe`  |
| 1980   | Layout 2 | `44590617a8fe`  |
| 1969   | Layout 2 | `44590617a8fe`  |
| 1964   | Layout 2 | `44590617a8fe`  |
| 1958   | Layout 2 | `44590617a8fe`  |
| 1950   | Layout 2 | `44590617a8fe`  |
| 1945   | Layout 2 | `44590617a8fe`  |
| 1937   | Layout 2 | `44590617a8fe`  |
| 1933   | Layout 2 | `44590617a8fe`  |
| 1927   | Layout 2 | `44590617a8fe`  |
| 1921   | Layout 2 | `44590617a8fe`  |
| 1914   | Layout 2 | `44590617a8fe`  |
| 1908   | Layout 2 | `44590617a8fe`  |
| 1897   | Layout 2 | `44590617a8fe`  |
| 1892   | Layout 2 | `44590617a8fe`  |
| 1886   | Layout 2 | `44590617a8fe`  |
| 1881   | Layout 2 | `44590617a8fe`  |
| 1871   | Layout 2 | `44590617a8fe`  |
| 1866   | Layout 2 | `44590617a8fe`  |
| 1862   | Layout 2 | `44590617a8fe`  |
| 1854   | Layout 2 | `44590617a8fe`  |
| 1846   | Layout 2 | `44590617a8fe`  |
| 1838   | Layout 2 | `44590617a8fe`  |
| 1832   | Layout 2 | `44590617a8fe`  |
| 1826   | Layout 2 | `44590617a8fe`  |
| 1822   | Layout 2 | `44590617a8fe`  |
| 1818   | Layout 2 | `44590617a8fe`  |
| 1804   | Layout 2 | `44590617a8fe`  |
| 1794   | Layout 2 | `44590617a8fe`  |
| 1790   | Layout 2 | `44590617a8fe`  |
| 1784   | Layout 2 | `44590617a8fe`  |
| 1774   | Layout 2 | `44590617a8fe`  |
| 1771   | Layout 2 | `44590617a8fe`  |
| 1762   | Layout 2 | `44590617a8fe`  |
| 1759   | Layout 2 | `44590617a8fe`  |
| 1754   | Layout 2 | `44590617a8fe`  |
| 1749   | Layout 2 | `44590617a8fe`  |
| 1743   | Layout 2 | `44590617a8fe`  |
| 1737   | Layout 2 | `44590617a8fe`  |
| 1731   | Layout 2 | `44590617a8fe`  |
| 1725   | Layout 2 | `44590617a8fe`  |
| 1717   | Layout 2 | `44590617a8fe`  |
| 1710   | Layout 2 | `44590617a8fe`  |
| 1704   | Layout 2 | `44590617a8fe`  |
| 1698   | Layout 2 | `44590617a8fe`  |
| 1690   | Layout 2 | `44590617a8fe`  |
| 1685   | Layout 2 | `44590617a8fe`  |
| 1680   | Layout 2 | `44590617a8fe`  |
| 1674   | Layout 2 | `44590617a8fe`  |
| 1668   | Layout 2 | `44590617a8fe`  |
| 1659   | Layout 2 | `44590617a8fe`  |
| 1649   | Layout 2 | `44590617a8fe`  |
| 1642   | Layout 2 | `44590617a8fe`  |
| 1636   | Layout 2 | `44590617a8fe`  |
| 1628   | Layout 2 | `44590617a8fe`  |
| 1622   | Layout 2 | `44590617a8fe`  |
| 1614   | Layout 2 | `44590617a8fe`  |
| 1608   | Layout 2 | `44590617a8fe`  |
| 1602   | Layout 2 | `44590617a8fe`  |
| 1598   | Layout 2 | `44590617a8fe`  |
| 1594   | Layout 2 | `44590617a8fe`  |
| 1590   | Layout 2 | `44590617a8fe`  |
| 1587   | Layout 2 | `44590617a8fe`  |
| 1584   | Layout 2 | `44590617a8fe`  |
| 1579   | Layout 2 | `44590617a8fe`  |
| 1572   | Layout 2 | `44590617a8fe`  |
| 1565   | Layout 2 | `44590617a8fe`  |
| 1559   | Layout 2 | `44590617a8fe`  |
| 1554   | Layout 2 | `44590617a8fe`  |
| 1547   | Layout 2 | `44590617a8fe`  |
| 1537   | Layout 2 | `44590617a8fe`  |
| 1529   | Layout 2 | `44590617a8fe`  |
| 1524   | Layout 2 | `44590617a8fe`  |
| 1519   | Layout 2 | `44590617a8fe`  |
| 1509   | Layout 2 | `44590617a8fe`  |
| 1506   | Layout 2 | `44590617a8fe`  |
| 1504   | Layout 2 | `44590617a8fe`  |
| 1500   | Layout 2 | `44590617a8fe`  |
| 1493   | Layout 2 | `44590617a8fe`  |
| 1489   | Layout 2 | `44590617a8fe`  |
| 1485   | Layout 2 | `44590617a8fe`  |
| 1481   | Layout 2 | `44590617a8fe`  |
| 1474   | Layout 2 | `44590617a8fe`  |
| 1466   | Layout 2 | `44590617a8fe`  |
| 1462   | Layout 2 | `44590617a8fe`  |
| 1459   | Layout 2 | `44590617a8fe`  |
| 1453   | Layout 2 | `44590617a8fe`  |
| 1450   | Layout 2 | `44590617a8fe`  |
| 1445   | Layout 2 | `44590617a8fe`  |
| 1439   | Layout 2 | `44590617a8fe`  |
| 1433   | Layout 2 | `44590617a8fe`  |
| 1430   | Layout 2 | `44590617a8fe`  |
| 1426   | Layout 2 | `44590617a8fe`  |
| 1421   | Layout 2 | `44590617a8fe`  |
| 1417   | Layout 2 | `44590617a8fe`  |
| 1416   | Layout 2 | `44590617a8fe`  |
| 1409   | Layout 2 | `44590617a8fe`  |
| 1405   | Layout 2 | `44590617a8fe`  |
| 1401   | Layout 2 | `44590617a8fe`  |
| 1396   | Layout 2 | `44590617a8fe`  |
| 1391   | Layout 2 | `44590617a8fe`  |
| 1390   | Layout 2 | `44590617a8fe`  |
| 1386   | Layout 2 | `44590617a8fe`  |
| 1381   | Layout 2 | `44590617a8fe`  |
| 1379   | Layout 2 | `44590617a8fe`  |
| 1372   | Layout 2 | `44590617a8fe`  |
| 1366   | Layout 2 | `44590617a8fe`  |
| 1364   | Layout 2 | `44590617a8fe`  |
| 1363   | Layout 2 | `44590617a8fe`  |
| 1360   | Layout 2 | `44590617a8fe`  |
| 1358   | Layout 2 | `44590617a8fe`  |
| 1355   | Layout 2 | `44590617a8fe`  |
| 1351   | Layout 2 | `44590617a8fe`  |
| 1348   | Layout 2 | `44590617a8fe`  |
| 1346   | Layout 2 | `44590617a8fe`  |
| 1341   | Layout 2 | `44590617a8fe`  |
| 1340   | Layout 2 | `44590617a8fe`  |
| 1338   | Layout 2 | `44590617a8fe`  |
| 1335   | Layout 2 | `44590617a8fe`  |
| 1333   | Layout 2 | `44590617a8fe`  |
| 1329   | Layout 2 | `44590617a8fe`  |
| 1327   | Layout 2 | `44590617a8fe`  |
| 1324   | Layout 2 | `44590617a8fe`  |
| 1321   | Layout 2 | `44590617a8fe`  |
| 1319   | Layout 2 | `44590617a8fe`  |
| 1318   | Layout 2 | `44590617a8fe`  |
| 1316   | Layout 2 | `44590617a8fe`  |
| 1313   | Layout 2 | `44590617a8fe`  |
| 1311   | Layout 2 | `44590617a8fe`  |
| 1309   | Layout 2 | `44590617a8fe`  |
| 1304   | Layout 2 | `44590617a8fe`  |
| 1292   | Layout 2 | `44590617a8fe`  |
| 1286   | Layout 2 | `44590617a8fe`  |
| 1280   | Layout 2 | `44590617a8fe`  |
| 1276   | Layout 2 | `44590617a8fe`  |
| 1267   | Layout 2 | `44590617a8fe`  |
| 1261   | Layout 2 | `44590617a8fe`  |
| 1256   | Layout 2 | `44590617a8fe`  |
| 1250   | Layout 2 | `44590617a8fe`  |
| 1246   | Layout 2 | `44590617a8fe`  |
| 1239   | Layout 2 | `44590617a8fe`  |
| 1230   | Layout 2 | `44590617a8fe`  |
| 1226   | Layout 2 | `44590617a8fe`  |
| 1220   | Layout 2 | `44590617a8fe`  |
| 1217   | Layout 2 | `44590617a8fe`  |
| 1211   | Layout 2 | `44590617a8fe`  |
| 1210   | Layout 2 | `44590617a8fe`  |
| 1208   | Layout 2 | `44590617a8fe`  |
| 1203   | Layout 2 | `44590617a8fe`  |
| 1197   | Layout 2 | `44590617a8fe`  |
| 1194   | Layout 2 | `44590617a8fe`  |
| 1192   | Layout 2 | `44590617a8fe`  |
| 1187   | Layout 2 | `44590617a8fe`  |
| 1183   | Layout 2 | `44590617a8fe`  |
| 1177   | Layout 2 | `44590617a8fe`  |
| 1173   | Layout 2 | `44590617a8fe`  |
| 1167   | Layout 2 | `44590617a8fe`  |
| 1164   | Layout 2 | `44590617a8fe`  |
| 1156   | Layout 2 | `44590617a8fe`  |
| 1149   | Layout 2 | `44590617a8fe`  |
| 1144   | Layout 2 | `44590617a8fe`  |
| 1137   | Layout 2 | `44590617a8fe`  |
| 1132   | Layout 2 | `44590617a8fe`  |
| 1127   | Layout 2 | `44590617a8fe`  |
| 1122   | Layout 2 | `44590617a8fe`  |
| 1118   | Layout 2 | `44590617a8fe`  |
| 1114   | Layout 2 | `44590617a8fe`  |
| 1109   | Layout 2 | `44590617a8fe`  |
| 1102   | Layout 2 | `44590617a8fe`  |
| 1096   | Layout 2 | `44590617a8fe`  |
| 1088   | Layout 2 | `44590617a8fe`  |
| 1081   | Layout 2 | `44590617a8fe`  |
| 1076   | Layout 2 | `44590617a8fe`  |
| 1069   | Layout 2 | `44590617a8fe`  |
| 1064   | Layout 2 | `44590617a8fe`  |
| 1058   | Layout 2 | `44590617a8fe`  |
| 1051   | Layout 2 | `44590617a8fe`  |
| 1044   | Layout 2 | `44590617a8fe`  |
| 1036   | Layout 2 | `44590617a8fe`  |
| 1026   | Layout 2 | `44590617a8fe`  |
| 1016   | Layout 2 | `44590617a8fe`  |
| 1009   | Layout 2 | `44590617a8fe`  |
| 1005   | Layout 2 | `44590617a8fe`  |
| 1000   | Layout 2 | `44590617a8fe`  |
| 998    | Layout 2 | `44590617a8fe`  |
| 990    | Layout 2 | `44590617a8fe`  |
| 979    | Layout 2 | `44590617a8fe`  |
| 972    | Layout 2 | `44590617a8fe`  |
| 963    | Layout 2 | `44590617a8fe`  |
| 955    | Layout 2 | `44590617a8fe`  |
| 946    | Layout 2 | `44590617a8fe`  |
| 938    | Layout 2 | `44590617a8fe`  |
| 927    | Layout 2 | `44590617a8fe`  |
| 911    | Layout 2 | `44590617a8fe`  |
| 904    | Layout 2 | `44590617a8fe`  |
| 899    | Layout 2 | `44590617a8fe`  |
| 894    | Layout 2 | `44590617a8fe`  |
| 885    | Layout 2 | `44590617a8fe`  |
| 879    | Layout 2 | `44590617a8fe`  |
| 872    | Layout 2 | `44590617a8fe`  |
| 864    | Layout 2 | `44590617a8fe`  |
| 855    | Layout 2 | `44590617a8fe`  |
| 853    | Layout 2 | `44590617a8fe`  |
| 845    | Layout 2 | `44590617a8fe`  |
| 837    | Layout 2 | `44590617a8fe`  |
| 829    | Layout 2 | `44590617a8fe`  |
| 822    | Layout 2 | `44590617a8fe`  |
| 814    | Layout 2 | `44590617a8fe`  |
| 805    | Layout 2 | `44590617a8fe`  |
| 794    | Layout 1 | `44590617a8fe`  |
| 787    | Layout 1 | `44590617a8fe`  |
| 780    | Layout 1 | `44590617a8fe`  |
| 771    | Layout 1 | `44590617a8fe`  |
| 760    | Layout 1 | `44590617a8fe`  |
| 748    | Layout 1 | `44590617a8fe`  |
| 741    | Layout 1 | `44590617a8fe`  |
| 736    | Layout 1 | `44590617a8fe`  |
| 731    | Layout 1 | `44590617a8fe`  |
| 723    | Layout 1 | `44590617a8fe`  |
| 711    | Layout 1 | `44590617a8fe`  |
| 707    | Layout 1 | `44590617a8fe`  |
| 697    | Layout 1 | `44590617a8fe`  |
| 689    | Layout 1 | `44590617a8fe`  |
| 683    | Layout 1 | `44590617a8fe`  |
| 678    | Layout 1 | `44590617a8fe`  |
| 670    | Layout 1 | `44590617a8fe`  |
| 661    | Layout 1 | `44590617a8fe`  |
| 656    | Layout 1 | `44590617a8fe`  |
| 652    | Layout 1 | `44590617a8fe`  |
| 643    | Layout 1 | `44590617a8fe`  |
| 637    | Layout 1 | `44590617a8fe`  |
| 630    | Layout 1 | `44590617a8fe`  |
| 627    | Layout 1 | `44590617a8fe`  |
| 621    | Layout 1 | `44590617a8fe`  |
| 617    | Layout 1 | `44590617a8fe`  |
| 615    | Layout 1 | `44590617a8fe`  |
| 606    | Layout 1 | `44590617a8fe`  |
| 599    | Layout 1 | `44590617a8fe`  |
| 592    | Layout 1 | `44590617a8fe`  |
| 586    | Layout 1 | `44590617a8fe`  |
| 577    | Layout 1 | `44590617a8fe`  |
| 569    | Layout 1 | `44590617a8fe`  |
| 561    | Layout 1 | `44590617a8fe`  |
| 554    | Layout 1 | `44590617a8fe`  |
| 542    | Layout 1 | `44590617a8fe`  |
| 532    | Layout 1 | `44590617a8fe`  |
| 531    | Layout 1 | `44590617a8fe`  |
| 526    | Layout 1 | `44590617a8fe`  |
| 521    | Layout 1 | `44590617a8fe`  |
| 517    | Layout 1 | `44590617a8fe`  |
| 510    | Layout 1 | `44590617a8fe`  |
| 508    | Layout 1 | `44590617a8fe`  |
| 504    | Layout 1 | `44590617a8fe`  |
| 497    | Layout 1 | `44590617a8fe`  |
| 491    | Layout 1 | `44590617a8fe`  |
| 485    | Layout 1 | `44590617a8fe`  |
| 478    | Layout 1 | `44590617a8fe`  |
| 472    | Layout 1 | `44590617a8fe`  |
| 466    | Layout 1 | `44590617a8fe`  |
| 457    | Layout 1 | `44590617a8fe`  |
| 452    | Layout 1 | `44590617a8fe`  |
| 449    | Layout 1 | `44590617a8fe`  |
| 435    | Layout 1 | `44590617a8fe`  |

<!-- versions:end -->

## Companion Files

| File | Required | Role |
| ---- | -------- | ---- |
| `languagedata_en.loc` | Optional | Item names (type 0) |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | `PABR` |
| `+0x04` | u32 | count | Number of rows, `14` on client 1784 |
| `+0x08` | Row[count] | rows | See Row |
| `rows+0x00` | String Table | string_table | See String Table |
| `string_table+0x00` | u32 | table_start | Offset of `string_count` |
| `string_table+0x04` | u32 | zero | `0` |

### Row (12 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | item_key | |
| `+0x04` | i64 | price | `1` to `350` on client 1784 |

### String Table (variable: 4 bytes + strings)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | string_count | `0` on every client |
| `+0x04` | pstr[string_count] | strings | No field reads a string |

## Layout 1

A bare table: the same rows with no magic, string table or trailer.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | count | Number of rows, `11` on client 435 and `15` on client 794 |
| `+0x04` | Row[count] | rows | Row of Layout 2 |

## Field Names

The names are columns of the `DefenceShopTable` sheet of the version 1784
server datasheets. All 14 pairs of `ItemKey` and `price` equal the file, in
another order. The sheet's `Index` is not in the file.

## Notes

- The handler for the small option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `instancefield_tables.py`.
