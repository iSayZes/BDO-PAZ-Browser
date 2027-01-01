# `mainquest.bss` Format

## Purpose

Defines the main-quest list: quest IDs grouped into main-quest chains, each group named by LOC type 43, with per quest a condition line (where and when it can be accepted) and two condition scripts. 120 groups and 3,268 quest references on client 3458. All text sits in a string table at the end of the file (Korean group names, Korean condition lines, scripts).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File            | Bytes   | Records                             | Row bytes |
| ------ | -------------- | --------------- | ------- | ----------------------------------- | --------- |
| 1      | 1304 and later | `mainquest.bss` | 257,689 | 56 Group, 1,627 Quest Reference Row | 17        |

| Layout | File            | Known              | Unknown    |
| ------ | --------------- | ------------------ | ---------- |
| 1      | `mainquest.bss` | 257,689 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `9b693a328452`  |
| 3561   | Layout 1             | `9b693a328452`  |
| 3537   | Layout 1             | `9b693a328452`  |
| 3483   | Layout 1             | `9b693a328452`  |
| 3482   | Layout 1             | `9b693a328452`  |
| 3474   | Layout 1             | `9b693a328452`  |
| 3473   | Layout 1             | `9b693a328452`  |
| 3464   | Layout 1             | `9b693a328452`  |
| 3458   | Layout 1             | `9b693a328452`  |
| 3454   | Layout 1             | `9b693a328452`  |
| 3444   | Layout 1             | `9b693a328452`  |
| 3435   | Layout 1             | `9b693a328452`  |
| 3426   | Layout 1             | `9b693a328452`  |
| 3418   | Layout 1             | `9b693a328452`  |
| 3412   | Layout 1             | `9b693a328452`  |
| 3402   | Layout 1             | `9b693a328452`  |
| 3396   | Layout 1             | `9b693a328452`  |
| 3387   | Layout 1             | `9b693a328452`  |
| 3381   | Layout 1             | `9b693a328452`  |
| 3373   | Layout 1             | `9b693a328452`  |
| 3364   | Layout 1             | `9b693a328452`  |
| 3356   | Layout 1             | `9b693a328452`  |
| 3349   | Layout 1             | `9b693a328452`  |
| 3342   | Layout 1             | `9b693a328452`  |
| 3335   | Layout 1             | `9b693a328452`  |
| 3326   | Layout 1             | `9b693a328452`  |
| 3321   | Layout 1             | `9b693a328452`  |
| 3314   | Layout 1             | `9b693a328452`  |
| 3303   | Layout 1             | `9b693a328452`  |
| 3302   | Layout 1             | `9b693a328452`  |
| 3293   | Layout 1             | `9b693a328452`  |
| 3283   | Layout 1             | `9b693a328452`  |
| 3275   | Layout 1             | `9b693a328452`  |
| 3267   | Layout 1             | `9b693a328452`  |
| 3258   | Layout 1             | `9b693a328452`  |
| 3251   | Layout 1             | `9b693a328452`  |
| 3242   | Layout 1             | `9b693a328452`  |
| 3235   | Layout 1             | `9b693a328452`  |
| 3229   | Layout 1             | `9b693a328452`  |
| 3212   | Layout 1             | `9b693a328452`  |
| 3203   | Layout 1             | `9b693a328452`  |
| 3193   | Layout 1             | `9b693a328452`  |
| 3186   | Layout 1             | `9b693a328452`  |
| 3177   | Layout 1             | `9b693a328452`  |
| 3169   | Layout 1             | `9b693a328452`  |
| 3158   | Layout 1             | `9b693a328452`  |
| 3151   | Layout 1             | `9b693a328452`  |
| 3144   | Layout 1             | `9b693a328452`  |
| 3133   | Layout 1             | `9b693a328452`  |
| 3125   | Layout 1             | `9b693a328452`  |
| 3118   | Layout 1             | `9b693a328452`  |
| 3111   | Layout 1             | `9b693a328452`  |
| 3103   | Layout 1             | `9b693a328452`  |
| 3095   | Layout 1             | `9b693a328452`  |
| 3086   | Layout 1             | `9b693a328452`  |
| 3072   | Layout 1             | `9b693a328452`  |
| 3062   | Layout 1             | `9b693a328452`  |
| 3052   | Layout 1             | `9b693a328452`  |
| 3045   | Layout 1             | `9b693a328452`  |
| 3037   | Layout 1             | `9b693a328452`  |
| 3030   | Layout 1             | `9b693a328452`  |
| 3021   | Layout 1             | `9b693a328452`  |
| 3012   | Layout 1             | `9b693a328452`  |
| 3002   | Layout 1             | `9b693a328452`  |
| 2995   | Layout 1             | `9b693a328452`  |
| 2987   | Layout 1             | `9b693a328452`  |
| 2978   | Layout 1             | `9b693a328452`  |
| 2970   | Layout 1             | `9b693a328452`  |
| 2959   | Layout 1             | `9b693a328452`  |
| 2951   | Layout 1             | `9b693a328452`  |
| 2942   | Layout 1             | `9b693a328452`  |
| 2935   | Layout 1             | `9b693a328452`  |
| 2932   | Layout 1             | `9b693a328452`  |
| 2923   | Layout 1             | `9b693a328452`  |
| 2919   | Layout 1             | `9b693a328452`  |
| 2907   | Layout 1             | `9b693a328452`  |
| 2900   | Layout 1             | `9b693a328452`  |
| 2891   | Layout 1             | `9b693a328452`  |
| 2882   | Layout 1             | `9b693a328452`  |
| 2872   | Layout 1             | `9b693a328452`  |
| 2863   | Layout 1             | `9b693a328452`  |
| 2855   | Layout 1             | `9b693a328452`  |
| 2849   | Layout 1             | `9b693a328452`  |
| 2844   | Layout 1             | `9b693a328452`  |
| 2834   | Layout 1             | `9b693a328452`  |
| 2825   | Layout 1             | `9b693a328452`  |
| 2819   | Layout 1             | `9b693a328452`  |
| 2811   | Layout 1             | `9b693a328452`  |
| 2803   | Layout 1             | `9b693a328452`  |
| 2794   | Layout 1             | `9b693a328452`  |
| 2783   | Layout 1             | `9b693a328452`  |
| 2774   | Layout 1             | `9b693a328452`  |
| 2765   | Layout 1             | `9b693a328452`  |
| 2756   | Layout 1             | `9b693a328452`  |
| 2750   | Layout 1             | `9b693a328452`  |
| 2743   | Layout 1             | `9b693a328452`  |
| 2736   | Layout 1             | `9b693a328452`  |
| 2726   | Layout 1             | `9b693a328452`  |
| 2717   | Layout 1             | `9b693a328452`  |
| 2709   | Layout 1             | `9b693a328452`  |
| 2703   | Layout 1             | `9b693a328452`  |
| 2695   | Layout 1             | `9b693a328452`  |
| 2684   | Layout 1             | `9b693a328452`  |
| 2672   | Layout 1             | `9b693a328452`  |
| 2665   | Layout 1             | `9b693a328452`  |
| 2657   | Layout 1             | `9b693a328452`  |
| 2649   | Layout 1             | `9b693a328452`  |
| 2644   | Layout 1             | `9b693a328452`  |
| 2637   | Layout 1             | `9b693a328452`  |
| 2629   | Layout 1             | `9b693a328452`  |
| 2619   | Layout 1             | `9b693a328452`  |
| 2612   | Layout 1             | `9b693a328452`  |
| 2606   | Layout 1             | `9b693a328452`  |
| 2602   | Layout 1             | `9b693a328452`  |
| 2601   | Layout 1             | `9b693a328452`  |
| 2592   | Layout 1             | `9b693a328452`  |
| 2583   | Layout 1             | `9b693a328452`  |
| 2575   | Layout 1             | `9b693a328452`  |
| 2567   | Layout 1             | `9b693a328452`  |
| 2560   | Layout 1             | `9b693a328452`  |
| 2553   | Layout 1             | `9b693a328452`  |
| 2545   | Layout 1             | `9b693a328452`  |
| 2538   | Layout 1             | `9b693a328452`  |
| 2529   | Layout 1             | `9b693a328452`  |
| 2519   | Layout 1             | `9b693a328452`  |
| 2513   | Layout 1             | `9b693a328452`  |
| 2510   | Layout 1             | `9b693a328452`  |
| 2507   | Layout 1             | `9b693a328452`  |
| 2503   | Layout 1             | `9b693a328452`  |
| 2498   | Layout 1             | `9b693a328452`  |
| 2492   | Layout 1             | `9b693a328452`  |
| 2487   | Layout 1             | `9b693a328452`  |
| 2480   | Layout 1             | `9b693a328452`  |
| 2474   | Layout 1             | `9b693a328452`  |
| 2468   | Layout 1             | `9b693a328452`  |
| 2460   | Layout 1             | `9b693a328452`  |
| 2453   | Layout 1             | `9b693a328452`  |
| 2444   | Layout 1             | `9b693a328452`  |
| 2438   | Layout 1             | `9b693a328452`  |
| 2434   | Layout 1             | `9b693a328452`  |
| 2429   | Layout 1             | `9b693a328452`  |
| 2421   | Layout 1             | `9b693a328452`  |
| 2414   | Layout 1             | `9b693a328452`  |
| 2407   | Layout 1             | `9b693a328452`  |
| 2401   | Layout 1             | `9b693a328452`  |
| 2397   | Layout 1             | `9b693a328452`  |
| 2393   | Layout 1             | `9b693a328452`  |
| 2384   | Layout 1             | `9b693a328452`  |
| 2378   | Layout 1             | `9b693a328452`  |
| 2372   | Layout 1             | `9b693a328452`  |
| 2358   | Layout 1             | `9b693a328452`  |
| 2352   | Layout 1             | `9b693a328452`  |
| 2347   | Layout 1             | `9b693a328452`  |
| 2343   | Layout 1             | `9b693a328452`  |
| 2335   | Layout 1             | `9b693a328452`  |
| 2327   | Layout 1             | `9b693a328452`  |
| 2324   | Layout 1             | `9b693a328452`  |
| 2319   | Layout 1             | `9b693a328452`  |
| 2313   | Layout 1             | `9b693a328452`  |
| 2308   | Layout 1             | `9b693a328452`  |
| 2302   | Layout 1             | `9b693a328452`  |
| 2295   | Layout 1             | `9b693a328452`  |
| 2290   | Layout 1             | `9b693a328452`  |
| 2284   | Layout 1             | `9b693a328452`  |
| 2276   | Layout 1             | `9b693a328452`  |
| 2269   | Layout 1             | `9b693a328452`  |
| 2259   | Layout 1             | `9b693a328452`  |
| 2250   | Layout 1             | `9b693a328452`  |
| 2243   | Layout 1             | `9b693a328452`  |
| 2235   | Layout 1             | `9b693a328452`  |
| 2229   | Layout 1             | `9b693a328452`  |
| 2224   | Layout 1             | `9b693a328452`  |
| 2218   | Layout 1             | `9b693a328452`  |
| 2215   | Layout 1             | `9b693a328452`  |
| 2207   | Layout 1             | `9b693a328452`  |
| 2203   | Layout 1             | `9b693a328452`  |
| 2196   | Layout 1             | `9b693a328452`  |
| 2192   | Layout 1             | `9b693a328452`  |
| 2189   | Layout 1             | `9b693a328452`  |
| 2183   | Layout 1             | `9b693a328452`  |
| 2179   | Layout 1             | `9b693a328452`  |
| 2171   | Layout 1             | `9b693a328452`  |
| 2163   | Layout 1             | `9b693a328452`  |
| 2156   | Layout 1             | `9b693a328452`  |
| 2151   | Layout 1             | `9b693a328452`  |
| 2147   | Layout 1             | `9b693a328452`  |
| 2142   | Layout 1             | `9b693a328452`  |
| 2138   | Layout 1             | `9b693a328452`  |
| 2134   | Layout 1             | `9b693a328452`  |
| 2130   | Layout 1             | `9b693a328452`  |
| 2122   | Layout 1             | `9b693a328452`  |
| 2107   | Layout 1             | `9b693a328452`  |
| 2098   | Layout 1             | `9b693a328452`  |
| 2089   | Layout 1             | `9b693a328452`  |
| 2081   | Layout 1             | `9b693a328452`  |
| 2073   | Layout 1             | `9b693a328452`  |
| 2067   | Layout 1             | `9b693a328452`  |
| 2063   | Layout 1             | `9b693a328452`  |
| 2059   | Layout 1             | `9b693a328452`  |
| 2052   | Layout 1             | `9b693a328452`  |
| 2044   | Layout 1             | `9b693a328452`  |
| 2039   | Layout 1             | `9b693a328452`  |
| 2032   | Layout 1             | `9b693a328452`  |
| 2025   | Layout 1             | `9b693a328452`  |
| 2011   | Layout 1             | `9b693a328452`  |
| 2005   | Layout 1             | `9b693a328452`  |
| 2000   | Layout 1             | `9b693a328452`  |
| 1996   | Layout 1             | `9b693a328452`  |
| 1991   | Layout 1             | `9b693a328452`  |
| 1985   | Layout 1             | `9b693a328452`  |
| 1980   | Layout 1             | `9b693a328452`  |
| 1969   | Layout 1             | `9b693a328452`  |
| 1964   | Layout 1             | `9b693a328452`  |
| 1958   | Layout 1             | `9b693a328452`  |
| 1950   | Layout 1             | `9b693a328452`  |
| 1945   | Layout 1             | `9b693a328452`  |
| 1937   | Layout 1             | `9b693a328452`  |
| 1933   | Layout 1             | `9b693a328452`  |
| 1927   | Layout 1             | `9b693a328452`  |
| 1921   | Layout 1             | `9b693a328452`  |
| 1914   | Layout 1             | `9b693a328452`  |
| 1908   | Layout 1             | `9b693a328452`  |
| 1897   | Layout 1             | `9b693a328452`  |
| 1892   | Layout 1             | `9b693a328452`  |
| 1886   | Layout 1             | `9b693a328452`  |
| 1881   | Layout 1             | `9b693a328452`  |
| 1871   | Layout 1             | `9b693a328452`  |
| 1866   | Layout 1             | `9b693a328452`  |
| 1862   | Layout 1             | `9b693a328452`  |
| 1854   | Layout 1             | `9b693a328452`  |
| 1846   | Layout 1             | `9b693a328452`  |
| 1838   | Layout 1             | `9b693a328452`  |
| 1832   | Layout 1             | `9b693a328452`  |
| 1826   | Layout 1             | `9b693a328452`  |
| 1822   | Layout 1             | `9b693a328452`  |
| 1818   | Layout 1             | `9b693a328452`  |
| 1804   | Layout 1             | `9b693a328452`  |
| 1794   | Layout 1             | `9b693a328452`  |
| 1790   | Layout 1             | `9b693a328452`  |
| 1784   | Layout 1             | `9b693a328452`  |
| 1774   | Layout 1             | `9b693a328452`  |
| 1771   | Layout 1             | `9b693a328452`  |
| 1762   | Layout 1             | `9b693a328452`  |
| 1759   | Layout 1             | `9b693a328452`  |
| 1754   | Layout 1             | `9b693a328452`  |
| 1749   | Layout 1             | `9b693a328452`  |
| 1743   | Layout 1             | `9b693a328452`  |
| 1737   | Layout 1             | `9b693a328452`  |
| 1731   | Layout 1             | `9b693a328452`  |
| 1725   | Layout 1             | `9b693a328452`  |
| 1717   | Layout 1             | `9b693a328452`  |
| 1710   | Layout 1             | `9b693a328452`  |
| 1704   | Layout 1             | `9b693a328452`  |
| 1698   | Layout 1             | `9b693a328452`  |
| 1690   | Layout 1             | `9b693a328452`  |
| 1685   | Layout 1             | `9b693a328452`  |
| 1680   | Layout 1             | `9b693a328452`  |
| 1674   | Layout 1             | `9b693a328452`  |
| 1668   | Layout 1             | `9b693a328452`  |
| 1659   | Layout 1             | `9b693a328452`  |
| 1649   | Layout 1             | `9b693a328452`  |
| 1642   | Layout 1             | `9b693a328452`  |
| 1636   | Layout 1             | `9b693a328452`  |
| 1628   | Layout 1             | `9b693a328452`  |
| 1622   | Layout 1             | `9b693a328452`  |
| 1614   | Layout 1             | `9b693a328452`  |
| 1608   | Layout 1             | `9b693a328452`  |
| 1602   | Layout 1             | `9b693a328452`  |
| 1598   | Layout 1             | `9b693a328452`  |
| 1594   | Layout 1             | `9b693a328452`  |
| 1590   | Layout 1             | `9b693a328452`  |
| 1587   | Layout 1             | `9b693a328452`  |
| 1584   | Layout 1             | `9b693a328452`  |
| 1579   | Layout 1             | `9b693a328452`  |
| 1572   | Layout 1             | `9b693a328452`  |
| 1565   | Layout 1             | `9b693a328452`  |
| 1559   | Layout 1             | `9b693a328452`  |
| 1554   | Layout 1             | `9b693a328452`  |
| 1547   | Layout 1             | `9b693a328452`  |
| 1537   | Layout 1             | `9b693a328452`  |
| 1529   | Layout 1             | `9b693a328452`  |
| 1524   | Layout 1             | `9b693a328452`  |
| 1519   | Layout 1             | `9b693a328452`  |
| 1509   | Layout 1             | `9b693a328452`  |
| 1506   | Layout 1             | `9b693a328452`  |
| 1504   | Layout 1             | `9b693a328452`  |
| 1500   | Layout 1             | `9b693a328452`  |
| 1493   | Layout 1             | `9b693a328452`  |
| 1489   | Layout 1             | `9b693a328452`  |
| 1485   | Layout 1             | `9b693a328452`  |
| 1481   | Layout 1             | `9b693a328452`  |
| 1474   | Layout 1             | `9b693a328452`  |
| 1466   | Layout 1             | `9b693a328452`  |
| 1462   | Layout 1             | `9b693a328452`  |
| 1459   | Layout 1             | `9b693a328452`  |
| 1453   | Layout 1             | `9b693a328452`  |
| 1450   | Layout 1             | `9b693a328452`  |
| 1445   | Layout 1             | `9b693a328452`  |
| 1439   | Layout 1             | `9b693a328452`  |
| 1433   | Layout 1             | `9b693a328452`  |
| 1430   | Layout 1             | `9b693a328452`  |
| 1426   | Layout 1             | `9b693a328452`  |
| 1421   | Layout 1             | `9b693a328452`  |
| 1417   | Layout 1             | `9b693a328452`  |
| 1416   | Layout 1             | `9b693a328452`  |
| 1409   | Layout 1             | `9b693a328452`  |
| 1405   | Layout 1             | `9b693a328452`  |
| 1401   | Layout 1             | `9b693a328452`  |
| 1396   | Layout 1             | `9b693a328452`  |
| 1391   | Layout 1             | `9b693a328452`  |
| 1390   | Layout 1             | `9b693a328452`  |
| 1386   | Layout 1             | `9b693a328452`  |
| 1381   | Layout 1             | `9b693a328452`  |
| 1379   | Layout 1             | `9b693a328452`  |
| 1372   | Layout 1             | `9b693a328452`  |
| 1366   | Layout 1             | `9b693a328452`  |
| 1364   | Layout 1             | `9b693a328452`  |
| 1363   | Layout 1             | `9b693a328452`  |
| 1360   | Layout 1             | `9b693a328452`  |
| 1358   | Layout 1             | `9b693a328452`  |
| 1355   | Layout 1             | `9b693a328452`  |
| 1351   | Layout 1             | `9b693a328452`  |
| 1348   | Layout 1             | `9b693a328452`  |
| 1346   | Layout 1             | `9b693a328452`  |
| 1341   | Layout 1             | `9b693a328452`  |
| 1340   | Layout 1             | `9b693a328452`  |
| 1338   | Layout 1             | `9b693a328452`  |
| 1335   | Layout 1             | `9b693a328452`  |
| 1333   | Layout 1             | `9b693a328452`  |
| 1329   | Layout 1             | `9b693a328452`  |
| 1327   | Layout 1             | `9b693a328452`  |
| 1324   | Layout 1             | `9b693a328452`  |
| 1321   | Layout 1             | `9b693a328452`  |
| 1319   | Layout 1             | `9b693a328452`  |
| 1318   | Layout 1             | `9b693a328452`  |
| 1316   | Layout 1             | `9b693a328452`  |
| 1313   | Layout 1             | `9b693a328452`  |
| 1311   | Layout 1             | `9b693a328452`  |
| 1309   | Layout 1             | `9b693a328452`  |
| 1304   | Layout 1             | `9b693a328452`  |
| 1292   | No documented layout | `9b693a328452`  |
| 1286   | No documented layout | `9b693a328452`  |
| 1280   | No documented layout | `9b693a328452`  |
| 1276   | No documented layout | `9b693a328452`  |
| 1267   | No documented layout | `9b693a328452`  |
| 1261   | No documented layout | `9b693a328452`  |
| 1256   | No documented layout | `9b693a328452`  |
| 1250   | No documented layout | `9b693a328452`  |
| 1246   | No documented layout | `9b693a328452`  |
| 1239   | No documented layout | `9b693a328452`  |
| 1230   | No documented layout | `9b693a328452`  |
| 1226   | No documented layout | `9b693a328452`  |
| 1220   | No documented layout | `9b693a328452`  |
| 1217   | No documented layout | `9b693a328452`  |
| 1211   | No documented layout | `9b693a328452`  |
| 1210   | No documented layout | `9b693a328452`  |
| 1208   | No documented layout | `9b693a328452`  |
| 1203   | No documented layout | `9b693a328452`  |
| 1197   | No documented layout | `9b693a328452`  |
| 1194   | No documented layout | `9b693a328452`  |
| 1192   | No documented layout | `9b693a328452`  |
| 1187   | No documented layout | `9b693a328452`  |
| 1183   | No documented layout | `9b693a328452`  |
| 1177   | No documented layout | `9b693a328452`  |
| 1173   | No documented layout | `9b693a328452`  |
| 1167   | No documented layout | `9b693a328452`  |
| 1164   | No documented layout | `9b693a328452`  |
| 1156   | No documented layout | `9b693a328452`  |
| 1149   | No documented layout | `9b693a328452`  |
| 1144   | No documented layout | `9b693a328452`  |
| 1137   | No documented layout | `9b693a328452`  |
| 1132   | No documented layout | `9b693a328452`  |
| 1127   | No documented layout | `9b693a328452`  |
| 1122   | No documented layout | `9b693a328452`  |
| 1118   | No documented layout | `9b693a328452`  |
| 1114   | No documented layout | `9b693a328452`  |
| 1109   | No documented layout | `9b693a328452`  |
| 1102   | No documented layout | `9b693a328452`  |
| 1096   | No documented layout | `9b693a328452`  |
| 1088   | No documented layout | `9b693a328452`  |
| 1081   | No documented layout | `9b693a328452`  |
| 1076   | No documented layout | `9b693a328452`  |
| 1069   | No documented layout | `9b693a328452`  |
| 1064   | No documented layout | `9b693a328452`  |
| 1058   | No documented layout | `9b693a328452`  |
| 1051   | No documented layout | `9b693a328452`  |
| 1044   | No documented layout | `9b693a328452`  |
| 1036   | No documented layout | `9b693a328452`  |
| 1026   | No documented layout | `9b693a328452`  |
| 1016   | No documented layout | `9b693a328452`  |
| 1009   | No documented layout | `9b693a328452`  |
| 1005   | No documented layout | `9b693a328452`  |
| 1000   | No documented layout | `9b693a328452`  |
| 998    | No documented layout | `9b693a328452`  |
| 990    | No documented layout | `9b693a328452`  |
| 979    | No documented layout | `9b693a328452`  |
| 972    | No documented layout | `9b693a328452`  |
| 963    | No documented layout | `9b693a328452`  |
| 955    | No documented layout | `9b693a328452`  |
| 946    | No documented layout | `9b693a328452`  |
| 938    | No documented layout | `9b693a328452`  |
| 927    | No documented layout | `9b693a328452`  |
| 911    | No documented layout | `9b693a328452`  |
| 904    | No documented layout | `9b693a328452`  |
| 899    | No documented layout | `9b693a328452`  |
| 894    | No documented layout | `9b693a328452`  |
| 885    | No documented layout | `9b693a328452`  |
| 879    | No documented layout | `9b693a328452`  |
| 872    | No documented layout | `9b693a328452`  |
| 864    | No documented layout | `9b693a328452`  |
| 855    | No documented layout | `9b693a328452`  |
| 853    | No documented layout | `9b693a328452`  |
| 845    | No documented layout | `9b693a328452`  |
| 837    | No documented layout | `9b693a328452`  |
| 829    | No documented layout | `9b693a328452`  |
| 822    | No documented layout | `9b693a328452`  |
| 814    | No documented layout | `9b693a328452`  |
| 805    | No documented layout | `9b693a328452`  |
| 794    | No documented layout | `9b693a328452`  |
| 787    | No documented layout | `9b693a328452`  |
| 780    | No documented layout | `9b693a328452`  |
| 771    | No documented layout | `9b693a328452`  |
| 760    | No documented layout | `9b693a328452`  |
| 748    | No documented layout | `9b693a328452`  |
| 741    | No documented layout | `9b693a328452`  |
| 736    | No documented layout | `9b693a328452`  |
| 731    | No documented layout | `9b693a328452`  |
| 723    | No documented layout | `9b693a328452`  |
| 711    | No documented layout | `9b693a328452`  |
| 707    | No documented layout | `9b693a328452`  |
| 697    | No documented layout | `9b693a328452`  |
| 689    | No documented layout | `9b693a328452`  |
| 683    | No documented layout | `9b693a328452`  |
| 678    | No documented layout | `9b693a328452`  |
| 670    | No documented layout | `9b693a328452`  |
| 661    | No documented layout | `9b693a328452`  |
| 656    | No documented layout | `9b693a328452`  |
| 652    | No documented layout | `9b693a328452`  |
| 643    | No documented layout | `9b693a328452`  |
| 637    | No documented layout | `9b693a328452`  |
| 630    | No documented layout | `9b693a328452`  |
| 627    | No documented layout | `9b693a328452`  |
| 621    | No documented layout | `9b693a328452`  |
| 617    | No documented layout | `9b693a328452`  |
| 615    | No documented layout | `9b693a328452`  |
| 606    | No documented layout | `9b693a328452`  |
| 599    | No documented layout | `9b693a328452`  |
| 592    | No documented layout | `9b693a328452`  |
| 586    | No documented layout | `9b693a328452`  |
| 577    | No documented layout | `9b693a328452`  |
| 569    | No documented layout | `9b693a328452`  |
| 561    | No documented layout | `9b693a328452`  |
| 554    | No documented layout | `9b693a328452`  |
| 542    | No documented layout | `9b693a328452`  |
| 532    | No documented layout | `9b693a328452`  |
| 531    | No documented layout | `9b693a328452`  |
| 526    | No documented layout | `9b693a328452`  |
| 521    | No documented layout | `9b693a328452`  |
| 517    | No documented layout | `9b693a328452`  |
| 510    | No documented layout | `9b693a328452`  |
| 508    | No documented layout | `9b693a328452`  |
| 504    | No documented layout | `9b693a328452`  |
| 497    | No documented layout | `9b693a328452`  |
| 491    | No documented layout | `9b693a328452`  |
| 485    | No documented layout | `9b693a328452`  |
| 478    | No documented layout | `9b693a328452`  |
| 472    | No documented layout | `9b693a328452`  |
| 466    | No documented layout | `9b693a328452`  |
| 457    | No documented layout | `9b693a328452`  |
| 452    | No documented layout | `9b693a328452`  |
| 449    | No documented layout | `9b693a328452`  |
| 435    | No documented layout | `9b693a328452`  |

<!-- versions:end -->

## Observed Values

Same layout as [`newquest.bss`](newquest_bss.md), the layout reference: an 8-byte `PABR` header with a group count; per group an 11-byte header, 17-byte quest reference rows and a 12-byte trailer; a string table; an 8-byte file trailer. One handler reads all four quest lists. Values seen on client 3458:

| Field                                  | Observed                                              |
| -------------------------------------- | ----------------------------------------------------- |
| `group_count`                          | `120`                                                 |
| First group                            | key `104`, `14` rows                                  |
| Group header `group_type`              | `0`, except `1` on key 101 `[Invitation from I] Someone Beckons` |
| Group trailer start / end index        | Index `2`, the empty string: no event period          |
| Row `is_sub_quest`                       | `0`, except `1` on 7 rows, see Open Questions         |
| Row `hide_conditions_index`                   | Empty string on 2,667 rows, a script on 601           |
| Row `visible_conditions_index`                   | Empty string on 1,348 rows, a script on 1,920         |
| String table                           | `3,490` strings; `string_count` at `0x0000E3D4`       |

The scripts check prerequisite quests (`clearquest`, `progressquest`), class (`checkClass`), level and content groups (`isContentsGroupOpen`); see String Table in the `newquest.bss` doc for the two script roles.

```text
packed_quest_id = (quest_id << 16) | quest_chain_id
```

## Localization

LOC type `43` holds the English text of this list, keyed by the group's `group_key`:

| Key                                                               | Text                                                 |
| ----------------------------------------------------------------- | ---------------------------------------------------- |
| `str_id1 = group_key`, `str_id4 = 0`                              | Group name, e.g. key 104 `[Special Growth] Taking My Own Path` |
| `str_id1 = packed_quest_id`, `str_id2 = group_key`, `str_id4 = 1` | The quest's condition line, e.g. `From <PAColor0xfff3d900>Alustin<PAOldColor> in Velia, complete ...` |

On client 3458 all 120 groups have a name (type 43 has 170, keys 1 to 171, so some belong to groups no longer in the file) and all 3,268 rows have a condition line. Condition lines carry `<PAColor>` tags (all but 6); group names do not. The string table holds the Korean source of both, which the handler shows where LOC has no row.

## Notes

- Decompressed size is `447,790` bytes on client 3458.
- No quest appears twice; every group key is unique.
- Earlier versions of this doc read the later group header as 22 bytes starting one byte later, so each row took its leading flag byte from the byte before it; the row values were the same. Up to client 3464 the flag was still read one row late, see the Notes of [`newquest.bss`](newquest_bss.md). Those versions also named the first header's `group_key` `unknown_00` and the later header's `group_key` `unknown_0c`.

## Open Questions

### What Does `is_sub_quest` Change?

`1` on only 7 rows, all in group key 51: quests 6603 / 2 to 8, which share one `hide_conditions` (client 3464). The server's `IsSubQuest` sets the same 7 rows; what the flag changes in the list is not confirmed.

### Shared Fields

What `group_type` selects is open for all four lists; see the Open Questions of [`newquest.bss`](newquest_bss.md).
