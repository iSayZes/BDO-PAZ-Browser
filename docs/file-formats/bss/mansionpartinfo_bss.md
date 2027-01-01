# `mansionpartinfo.bss` Format

## Purpose

The part pictures of the manors whose parts can be changed in installation
mode: one fixed-size row per manor part with the manor's ID, the part index
and the picture path as a string table index. Each picture is a blueprint of
the whole building, an overhead cutaway render with that part highlighted in
magenta. The rows name buildings, not characters, although the manor ID is the
building's key in `characterstatic.dbss`, where houses are records like NPCs.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records          | Row bytes |
| ------ | -------------- | --------------------- | ----- | ---------------- | --------- |
| 3      | 3561 and later | `mansionpartinfo.bss` | 682   | 9 Manor Part Row | 14        |
| 2      | 2156 to 3537   | `mansionpartinfo.bss` | 664   | 9 Manor Part Row | 12        |
| 1      | 1642 to 2151   | `mansionpartinfo.bss` | 491   | 6 Manor Part Row | 16        |

| Layout | File                  | Known          | Unknown    |
| ------ | --------------------- | -------------- | ---------- |
| 3      | `mansionpartinfo.bss` | 682 B (100.0%) | 0 B (0.0%) |
| 2      | `mansionpartinfo.bss` | 664 B (100.0%) | 0 B (0.0%) |
| 1      | `mansionpartinfo.bss` | 491 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `5dc687815a38`  |
| 3561   | Layout 3 | `5dc687815a38`  |
| 3537   | Layout 2 | `5dc687815a38`  |
| 3483   | Layout 2 | `5dc687815a38`  |
| 3482   | Layout 2 | `5dc687815a38`  |
| 3474   | Layout 2 | `5dc687815a38`  |
| 3473   | Layout 2 | `5dc687815a38`  |
| 3464   | Layout 2 | `5dc687815a38`  |
| 3458   | Layout 2 | `5dc687815a38`  |
| 3454   | Layout 2 | `5dc687815a38`  |
| 3444   | Layout 2 | `5dc687815a38`  |
| 3435   | Layout 2 | `5dc687815a38`  |
| 3426   | Layout 2 | `5dc687815a38`  |
| 3418   | Layout 2 | `5dc687815a38`  |
| 3412   | Layout 2 | `5dc687815a38`  |
| 3402   | Layout 2 | `5dc687815a38`  |
| 3396   | Layout 2 | `5dc687815a38`  |
| 3387   | Layout 2 | `5dc687815a38`  |
| 3381   | Layout 2 | `5dc687815a38`  |
| 3373   | Layout 2 | `5dc687815a38`  |
| 3364   | Layout 2 | `5dc687815a38`  |
| 3356   | Layout 2 | `5dc687815a38`  |
| 3349   | Layout 2 | `5dc687815a38`  |
| 3342   | Layout 2 | `5dc687815a38`  |
| 3335   | Layout 2 | `5dc687815a38`  |
| 3326   | Layout 2 | `5dc687815a38`  |
| 3321   | Layout 2 | `5dc687815a38`  |
| 3314   | Layout 2 | `5dc687815a38`  |
| 3303   | Layout 2 | `5dc687815a38`  |
| 3302   | Layout 2 | `5dc687815a38`  |
| 3293   | Layout 2 | `5dc687815a38`  |
| 3283   | Layout 2 | `5dc687815a38`  |
| 3275   | Layout 2 | `5dc687815a38`  |
| 3267   | Layout 2 | `5dc687815a38`  |
| 3258   | Layout 2 | `5dc687815a38`  |
| 3251   | Layout 2 | `5dc687815a38`  |
| 3242   | Layout 2 | `5dc687815a38`  |
| 3235   | Layout 2 | `5dc687815a38`  |
| 3229   | Layout 2 | `5dc687815a38`  |
| 3212   | Layout 2 | `5dc687815a38`  |
| 3203   | Layout 2 | `5dc687815a38`  |
| 3193   | Layout 2 | `5dc687815a38`  |
| 3186   | Layout 2 | `5dc687815a38`  |
| 3177   | Layout 2 | `5dc687815a38`  |
| 3169   | Layout 2 | `5dc687815a38`  |
| 3158   | Layout 2 | `5dc687815a38`  |
| 3151   | Layout 2 | `5dc687815a38`  |
| 3144   | Layout 2 | `5dc687815a38`  |
| 3133   | Layout 2 | `5dc687815a38`  |
| 3125   | Layout 2 | `5dc687815a38`  |
| 3118   | Layout 2 | `5dc687815a38`  |
| 3111   | Layout 2 | `5dc687815a38`  |
| 3103   | Layout 2 | `5dc687815a38`  |
| 3095   | Layout 2 | `5dc687815a38`  |
| 3086   | Layout 2 | `5dc687815a38`  |
| 3072   | Layout 2 | `5dc687815a38`  |
| 3062   | Layout 2 | `5dc687815a38`  |
| 3052   | Layout 2 | `5dc687815a38`  |
| 3045   | Layout 2 | `5dc687815a38`  |
| 3037   | Layout 2 | `5dc687815a38`  |
| 3030   | Layout 2 | `5dc687815a38`  |
| 3021   | Layout 2 | `5dc687815a38`  |
| 3012   | Layout 2 | `5dc687815a38`  |
| 3002   | Layout 2 | `5dc687815a38`  |
| 2995   | Layout 2 | `5dc687815a38`  |
| 2987   | Layout 2 | `5dc687815a38`  |
| 2978   | Layout 2 | `5dc687815a38`  |
| 2970   | Layout 2 | `5dc687815a38`  |
| 2959   | Layout 2 | `5dc687815a38`  |
| 2951   | Layout 2 | `5dc687815a38`  |
| 2942   | Layout 2 | `5dc687815a38`  |
| 2935   | Layout 2 | `5dc687815a38`  |
| 2932   | Layout 2 | `5dc687815a38`  |
| 2923   | Layout 2 | `5dc687815a38`  |
| 2919   | Layout 2 | `5dc687815a38`  |
| 2907   | Layout 2 | `5dc687815a38`  |
| 2900   | Layout 2 | `5dc687815a38`  |
| 2891   | Layout 2 | `5dc687815a38`  |
| 2882   | Layout 2 | `5dc687815a38`  |
| 2872   | Layout 2 | `5dc687815a38`  |
| 2863   | Layout 2 | `5dc687815a38`  |
| 2855   | Layout 2 | `5dc687815a38`  |
| 2849   | Layout 2 | `5dc687815a38`  |
| 2844   | Layout 2 | `5dc687815a38`  |
| 2834   | Layout 2 | `5dc687815a38`  |
| 2825   | Layout 2 | `5dc687815a38`  |
| 2819   | Layout 2 | `5dc687815a38`  |
| 2811   | Layout 2 | `5dc687815a38`  |
| 2803   | Layout 2 | `5dc687815a38`  |
| 2794   | Layout 2 | `5dc687815a38`  |
| 2783   | Layout 2 | `5dc687815a38`  |
| 2774   | Layout 2 | `5dc687815a38`  |
| 2765   | Layout 2 | `5dc687815a38`  |
| 2756   | Layout 2 | `5dc687815a38`  |
| 2750   | Layout 2 | `5dc687815a38`  |
| 2743   | Layout 2 | `5dc687815a38`  |
| 2736   | Layout 2 | `5dc687815a38`  |
| 2726   | Layout 2 | `5dc687815a38`  |
| 2717   | Layout 2 | `5dc687815a38`  |
| 2709   | Layout 2 | `5dc687815a38`  |
| 2703   | Layout 2 | `5dc687815a38`  |
| 2695   | Layout 2 | `5dc687815a38`  |
| 2684   | Layout 2 | `5dc687815a38`  |
| 2672   | Layout 2 | `5dc687815a38`  |
| 2665   | Layout 2 | `5dc687815a38`  |
| 2657   | Layout 2 | `5dc687815a38`  |
| 2649   | Layout 2 | `5dc687815a38`  |
| 2644   | Layout 2 | `5dc687815a38`  |
| 2637   | Layout 2 | `5dc687815a38`  |
| 2629   | Layout 2 | `5dc687815a38`  |
| 2619   | Layout 2 | `5dc687815a38`  |
| 2612   | Layout 2 | `5dc687815a38`  |
| 2606   | Layout 2 | `5dc687815a38`  |
| 2602   | Layout 2 | `5dc687815a38`  |
| 2601   | Layout 2 | `5dc687815a38`  |
| 2592   | Layout 2 | `5dc687815a38`  |
| 2583   | Layout 2 | `5dc687815a38`  |
| 2575   | Layout 2 | `5dc687815a38`  |
| 2567   | Layout 2 | `5dc687815a38`  |
| 2560   | Layout 2 | `5dc687815a38`  |
| 2553   | Layout 2 | `5dc687815a38`  |
| 2545   | Layout 2 | `5dc687815a38`  |
| 2538   | Layout 2 | `5dc687815a38`  |
| 2529   | Layout 2 | `5dc687815a38`  |
| 2519   | Layout 2 | `5dc687815a38`  |
| 2513   | Layout 2 | `5dc687815a38`  |
| 2510   | Layout 2 | `5dc687815a38`  |
| 2507   | Layout 2 | `5dc687815a38`  |
| 2503   | Layout 2 | `5dc687815a38`  |
| 2498   | Layout 2 | `5dc687815a38`  |
| 2492   | Layout 2 | `5dc687815a38`  |
| 2487   | Layout 2 | `5dc687815a38`  |
| 2480   | Layout 2 | `5dc687815a38`  |
| 2474   | Layout 2 | `5dc687815a38`  |
| 2468   | Layout 2 | `5dc687815a38`  |
| 2460   | Layout 2 | `5dc687815a38`  |
| 2453   | Layout 2 | `5dc687815a38`  |
| 2444   | Layout 2 | `5dc687815a38`  |
| 2438   | Layout 2 | `5dc687815a38`  |
| 2434   | Layout 2 | `5dc687815a38`  |
| 2429   | Layout 2 | `5dc687815a38`  |
| 2421   | Layout 2 | `5dc687815a38`  |
| 2414   | Layout 2 | `5dc687815a38`  |
| 2407   | Layout 2 | `5dc687815a38`  |
| 2401   | Layout 2 | `5dc687815a38`  |
| 2397   | Layout 2 | `5dc687815a38`  |
| 2393   | Layout 2 | `5dc687815a38`  |
| 2384   | Layout 2 | `5dc687815a38`  |
| 2378   | Layout 2 | `5dc687815a38`  |
| 2372   | Layout 2 | `5dc687815a38`  |
| 2358   | Layout 2 | `5dc687815a38`  |
| 2352   | Layout 2 | `5dc687815a38`  |
| 2347   | Layout 2 | `5dc687815a38`  |
| 2343   | Layout 2 | `5dc687815a38`  |
| 2335   | Layout 2 | `5dc687815a38`  |
| 2327   | Layout 2 | `5dc687815a38`  |
| 2324   | Layout 2 | `5dc687815a38`  |
| 2319   | Layout 2 | `5dc687815a38`  |
| 2313   | Layout 2 | `5dc687815a38`  |
| 2308   | Layout 2 | `5dc687815a38`  |
| 2302   | Layout 2 | `5dc687815a38`  |
| 2295   | Layout 2 | `5dc687815a38`  |
| 2290   | Layout 2 | `5dc687815a38`  |
| 2284   | Layout 2 | `5dc687815a38`  |
| 2276   | Layout 2 | `5dc687815a38`  |
| 2269   | Layout 2 | `5dc687815a38`  |
| 2259   | Layout 2 | `5dc687815a38`  |
| 2250   | Layout 2 | `5dc687815a38`  |
| 2243   | Layout 2 | `5dc687815a38`  |
| 2235   | Layout 2 | `5dc687815a38`  |
| 2229   | Layout 2 | `5dc687815a38`  |
| 2224   | Layout 2 | `5dc687815a38`  |
| 2218   | Layout 2 | `5dc687815a38`  |
| 2215   | Layout 2 | `5dc687815a38`  |
| 2207   | Layout 2 | `5dc687815a38`  |
| 2203   | Layout 2 | `5dc687815a38`  |
| 2196   | Layout 2 | `5dc687815a38`  |
| 2192   | Layout 2 | `5dc687815a38`  |
| 2189   | Layout 2 | `5dc687815a38`  |
| 2183   | Layout 2 | `5dc687815a38`  |
| 2179   | Layout 2 | `5dc687815a38`  |
| 2171   | Layout 2 | `5dc687815a38`  |
| 2163   | Layout 2 | `5dc687815a38`  |
| 2156   | Layout 2 | `5dc687815a38`  |
| 2151   | Layout 1 | `5dc687815a38`  |
| 2147   | Layout 1 | `5dc687815a38`  |
| 2142   | Layout 1 | `5dc687815a38`  |
| 2138   | Layout 1 | `5dc687815a38`  |
| 2134   | Layout 1 | `5dc687815a38`  |
| 2130   | Layout 1 | `5dc687815a38`  |
| 2122   | Layout 1 | `5dc687815a38`  |
| 2107   | Layout 1 | `5dc687815a38`  |
| 2098   | Layout 1 | `5dc687815a38`  |
| 2089   | Layout 1 | `5dc687815a38`  |
| 2081   | Layout 1 | `5dc687815a38`  |
| 2073   | Layout 1 | `5dc687815a38`  |
| 2067   | Layout 1 | `5dc687815a38`  |
| 2063   | Layout 1 | `5dc687815a38`  |
| 2059   | Layout 1 | `5dc687815a38`  |
| 2052   | Layout 1 | `5dc687815a38`  |
| 2044   | Layout 1 | `5dc687815a38`  |
| 2039   | Layout 1 | `5dc687815a38`  |
| 2032   | Layout 1 | `5dc687815a38`  |
| 2025   | Layout 1 | `5dc687815a38`  |
| 2011   | Layout 1 | `5dc687815a38`  |
| 2005   | Layout 1 | `5dc687815a38`  |
| 2000   | Layout 1 | `5dc687815a38`  |
| 1996   | Layout 1 | `5dc687815a38`  |
| 1991   | Layout 1 | `5dc687815a38`  |
| 1985   | Layout 1 | `5dc687815a38`  |
| 1980   | Layout 1 | `5dc687815a38`  |
| 1969   | Layout 1 | `5dc687815a38`  |
| 1964   | Layout 1 | `5dc687815a38`  |
| 1958   | Layout 1 | `5dc687815a38`  |
| 1950   | Layout 1 | `5dc687815a38`  |
| 1945   | Layout 1 | `5dc687815a38`  |
| 1937   | Layout 1 | `5dc687815a38`  |
| 1933   | Layout 1 | `5dc687815a38`  |
| 1927   | Layout 1 | `5dc687815a38`  |
| 1921   | Layout 1 | `5dc687815a38`  |
| 1914   | Layout 1 | `5dc687815a38`  |
| 1908   | Layout 1 | `5dc687815a38`  |
| 1897   | Layout 1 | `5dc687815a38`  |
| 1892   | Layout 1 | `5dc687815a38`  |
| 1886   | Layout 1 | `5dc687815a38`  |
| 1881   | Layout 1 | `5dc687815a38`  |
| 1871   | Layout 1 | `5dc687815a38`  |
| 1866   | Layout 1 | `5dc687815a38`  |
| 1862   | Layout 1 | `5dc687815a38`  |
| 1854   | Layout 1 | `5dc687815a38`  |
| 1846   | Layout 1 | `5dc687815a38`  |
| 1838   | Layout 1 | `5dc687815a38`  |
| 1832   | Layout 1 | `5dc687815a38`  |
| 1826   | Layout 1 | `5dc687815a38`  |
| 1822   | Layout 1 | `5dc687815a38`  |
| 1818   | Layout 1 | `5dc687815a38`  |
| 1804   | Layout 1 | `5dc687815a38`  |
| 1794   | Layout 1 | `5dc687815a38`  |
| 1790   | Layout 1 | `5dc687815a38`  |
| 1784   | Layout 1 | `5dc687815a38`  |
| 1774   | Layout 1 | `5dc687815a38`  |
| 1771   | Layout 1 | `5dc687815a38`  |
| 1762   | Layout 1 | `5dc687815a38`  |
| 1759   | Layout 1 | `5dc687815a38`  |
| 1754   | Layout 1 | `5dc687815a38`  |
| 1749   | Layout 1 | `5dc687815a38`  |
| 1743   | Layout 1 | `5dc687815a38`  |
| 1737   | Layout 1 | `5dc687815a38`  |
| 1731   | Layout 1 | `5dc687815a38`  |
| 1725   | Layout 1 | `5dc687815a38`  |
| 1717   | Layout 1 | `5dc687815a38`  |
| 1710   | Layout 1 | `5dc687815a38`  |
| 1704   | Layout 1 | `5dc687815a38`  |
| 1698   | Layout 1 | `5dc687815a38`  |
| 1690   | Layout 1 | `5dc687815a38`  |
| 1685   | Layout 1 | `5dc687815a38`  |
| 1680   | Layout 1 | `5dc687815a38`  |
| 1674   | Layout 1 | `5dc687815a38`  |
| 1668   | Layout 1 | `5dc687815a38`  |
| 1659   | Layout 1 | `5dc687815a38`  |
| 1649   | Layout 1 | `5dc687815a38`  |
| 1642   | Layout 1 | `5dc687815a38`  |
| 1636   | No file  | `5dc687815a38`  |
| 1628   | No file  | `5dc687815a38`  |
| 1622   | No file  | `5dc687815a38`  |
| 1614   | No file  | `5dc687815a38`  |
| 1608   | No file  | `5dc687815a38`  |
| 1602   | No file  | `5dc687815a38`  |
| 1598   | No file  | `5dc687815a38`  |
| 1594   | No file  | `5dc687815a38`  |
| 1590   | No file  | `5dc687815a38`  |
| 1587   | No file  | `5dc687815a38`  |
| 1584   | No file  | `5dc687815a38`  |
| 1579   | No file  | `5dc687815a38`  |
| 1572   | No file  | `5dc687815a38`  |
| 1565   | No file  | `5dc687815a38`  |
| 1559   | No file  | `5dc687815a38`  |
| 1554   | No file  | `5dc687815a38`  |
| 1547   | No file  | `5dc687815a38`  |
| 1537   | No file  | `5dc687815a38`  |
| 1529   | No file  | `5dc687815a38`  |
| 1524   | No file  | `5dc687815a38`  |
| 1519   | No file  | `5dc687815a38`  |
| 1509   | No file  | `5dc687815a38`  |
| 1506   | No file  | `5dc687815a38`  |
| 1504   | No file  | `5dc687815a38`  |
| 1500   | No file  | `5dc687815a38`  |
| 1493   | No file  | `5dc687815a38`  |
| 1489   | No file  | `5dc687815a38`  |
| 1485   | No file  | `5dc687815a38`  |
| 1481   | No file  | `5dc687815a38`  |
| 1474   | No file  | `5dc687815a38`  |
| 1466   | No file  | `5dc687815a38`  |
| 1462   | No file  | `5dc687815a38`  |
| 1459   | No file  | `5dc687815a38`  |
| 1453   | No file  | `5dc687815a38`  |
| 1450   | No file  | `5dc687815a38`  |
| 1445   | No file  | `5dc687815a38`  |
| 1439   | No file  | `5dc687815a38`  |
| 1433   | No file  | `5dc687815a38`  |
| 1430   | No file  | `5dc687815a38`  |
| 1426   | No file  | `5dc687815a38`  |
| 1421   | No file  | `5dc687815a38`  |
| 1417   | No file  | `5dc687815a38`  |
| 1416   | No file  | `5dc687815a38`  |
| 1409   | No file  | `5dc687815a38`  |
| 1405   | No file  | `5dc687815a38`  |
| 1401   | No file  | `5dc687815a38`  |
| 1396   | No file  | `5dc687815a38`  |
| 1391   | No file  | `5dc687815a38`  |
| 1390   | No file  | `5dc687815a38`  |
| 1386   | No file  | `5dc687815a38`  |
| 1381   | No file  | `5dc687815a38`  |
| 1379   | No file  | `5dc687815a38`  |
| 1372   | No file  | `5dc687815a38`  |
| 1366   | No file  | `5dc687815a38`  |
| 1364   | No file  | `5dc687815a38`  |
| 1363   | No file  | `5dc687815a38`  |
| 1360   | No file  | `5dc687815a38`  |
| 1358   | No file  | `5dc687815a38`  |
| 1355   | No file  | `5dc687815a38`  |
| 1351   | No file  | `5dc687815a38`  |
| 1348   | No file  | `5dc687815a38`  |
| 1346   | No file  | `5dc687815a38`  |
| 1341   | No file  | `5dc687815a38`  |
| 1340   | No file  | `5dc687815a38`  |
| 1338   | No file  | `5dc687815a38`  |
| 1335   | No file  | `5dc687815a38`  |
| 1333   | No file  | `5dc687815a38`  |
| 1329   | No file  | `5dc687815a38`  |
| 1327   | No file  | `5dc687815a38`  |
| 1324   | No file  | `5dc687815a38`  |
| 1321   | No file  | `5dc687815a38`  |
| 1319   | No file  | `5dc687815a38`  |
| 1318   | No file  | `5dc687815a38`  |
| 1316   | No file  | `5dc687815a38`  |
| 1313   | No file  | `5dc687815a38`  |
| 1311   | No file  | `5dc687815a38`  |
| 1309   | No file  | `5dc687815a38`  |
| 1304   | No file  | `5dc687815a38`  |
| 1292   | No file  | `5dc687815a38`  |
| 1286   | No file  | `5dc687815a38`  |
| 1280   | No file  | `5dc687815a38`  |
| 1276   | No file  | `5dc687815a38`  |
| 1267   | No file  | `5dc687815a38`  |
| 1261   | No file  | `5dc687815a38`  |
| 1256   | No file  | `5dc687815a38`  |
| 1250   | No file  | `5dc687815a38`  |
| 1246   | No file  | `5dc687815a38`  |
| 1239   | No file  | `5dc687815a38`  |
| 1230   | No file  | `5dc687815a38`  |
| 1226   | No file  | `5dc687815a38`  |
| 1220   | No file  | `5dc687815a38`  |
| 1217   | No file  | `5dc687815a38`  |
| 1211   | No file  | `5dc687815a38`  |
| 1210   | No file  | `5dc687815a38`  |
| 1208   | No file  | `5dc687815a38`  |
| 1203   | No file  | `5dc687815a38`  |
| 1197   | No file  | `5dc687815a38`  |
| 1194   | No file  | `5dc687815a38`  |
| 1192   | No file  | `5dc687815a38`  |
| 1187   | No file  | `5dc687815a38`  |
| 1183   | No file  | `5dc687815a38`  |
| 1177   | No file  | `5dc687815a38`  |
| 1173   | No file  | `5dc687815a38`  |
| 1167   | No file  | `5dc687815a38`  |
| 1164   | No file  | `5dc687815a38`  |
| 1156   | No file  | `5dc687815a38`  |
| 1149   | No file  | `5dc687815a38`  |
| 1144   | No file  | `5dc687815a38`  |
| 1137   | No file  | `5dc687815a38`  |
| 1132   | No file  | `5dc687815a38`  |
| 1127   | No file  | `5dc687815a38`  |
| 1122   | No file  | `5dc687815a38`  |
| 1118   | No file  | `5dc687815a38`  |
| 1114   | No file  | `5dc687815a38`  |
| 1109   | No file  | `5dc687815a38`  |
| 1102   | No file  | `5dc687815a38`  |
| 1096   | No file  | `5dc687815a38`  |
| 1088   | No file  | `5dc687815a38`  |
| 1081   | No file  | `5dc687815a38`  |
| 1076   | No file  | `5dc687815a38`  |
| 1069   | No file  | `5dc687815a38`  |
| 1064   | No file  | `5dc687815a38`  |
| 1058   | No file  | `5dc687815a38`  |
| 1051   | No file  | `5dc687815a38`  |
| 1044   | No file  | `5dc687815a38`  |
| 1036   | No file  | `5dc687815a38`  |
| 1026   | No file  | `5dc687815a38`  |
| 1016   | No file  | `5dc687815a38`  |
| 1009   | No file  | `5dc687815a38`  |
| 1005   | No file  | `5dc687815a38`  |
| 1000   | No file  | `5dc687815a38`  |
| 998    | No file  | `5dc687815a38`  |
| 990    | No file  | `5dc687815a38`  |
| 979    | No file  | `5dc687815a38`  |
| 972    | No file  | `5dc687815a38`  |
| 963    | No file  | `5dc687815a38`  |
| 955    | No file  | `5dc687815a38`  |
| 946    | No file  | `5dc687815a38`  |
| 938    | No file  | `5dc687815a38`  |
| 927    | No file  | `5dc687815a38`  |
| 911    | No file  | `5dc687815a38`  |
| 904    | No file  | `5dc687815a38`  |
| 899    | No file  | `5dc687815a38`  |
| 894    | No file  | `5dc687815a38`  |
| 885    | No file  | `5dc687815a38`  |
| 879    | No file  | `5dc687815a38`  |
| 872    | No file  | `5dc687815a38`  |
| 864    | No file  | `5dc687815a38`  |
| 855    | No file  | `5dc687815a38`  |
| 853    | No file  | `5dc687815a38`  |
| 845    | No file  | `5dc687815a38`  |
| 837    | No file  | `5dc687815a38`  |
| 829    | No file  | `5dc687815a38`  |
| 822    | No file  | `5dc687815a38`  |
| 814    | No file  | `5dc687815a38`  |
| 805    | No file  | `5dc687815a38`  |
| 794    | No file  | `5dc687815a38`  |
| 787    | No file  | `5dc687815a38`  |
| 780    | No file  | `5dc687815a38`  |
| 771    | No file  | `5dc687815a38`  |
| 760    | No file  | `5dc687815a38`  |
| 748    | No file  | `5dc687815a38`  |
| 741    | No file  | `5dc687815a38`  |
| 736    | No file  | `5dc687815a38`  |
| 731    | No file  | `5dc687815a38`  |
| 723    | No file  | `5dc687815a38`  |
| 711    | No file  | `5dc687815a38`  |
| 707    | No file  | `5dc687815a38`  |
| 697    | No file  | `5dc687815a38`  |
| 689    | No file  | `5dc687815a38`  |
| 683    | No file  | `5dc687815a38`  |
| 678    | No file  | `5dc687815a38`  |
| 670    | No file  | `5dc687815a38`  |
| 661    | No file  | `5dc687815a38`  |
| 656    | No file  | `5dc687815a38`  |
| 652    | No file  | `5dc687815a38`  |
| 643    | No file  | `5dc687815a38`  |
| 637    | No file  | `5dc687815a38`  |
| 630    | No file  | `5dc687815a38`  |
| 627    | No file  | `5dc687815a38`  |
| 621    | No file  | `5dc687815a38`  |
| 617    | No file  | `5dc687815a38`  |
| 615    | No file  | `5dc687815a38`  |
| 606    | No file  | `5dc687815a38`  |
| 599    | No file  | `5dc687815a38`  |
| 592    | No file  | `5dc687815a38`  |
| 586    | No file  | `5dc687815a38`  |
| 577    | No file  | `5dc687815a38`  |
| 569    | No file  | `5dc687815a38`  |
| 561    | No file  | `5dc687815a38`  |
| 554    | No file  | `5dc687815a38`  |
| 542    | No file  | `5dc687815a38`  |
| 532    | No file  | `5dc687815a38`  |
| 531    | No file  | `5dc687815a38`  |
| 526    | No file  | `5dc687815a38`  |
| 521    | No file  | `5dc687815a38`  |
| 517    | No file  | `5dc687815a38`  |
| 510    | No file  | `5dc687815a38`  |
| 508    | No file  | `5dc687815a38`  |
| 504    | No file  | `5dc687815a38`  |
| 497    | No file  | `5dc687815a38`  |
| 491    | No file  | `5dc687815a38`  |
| 485    | No file  | `5dc687815a38`  |
| 478    | No file  | `5dc687815a38`  |
| 472    | No file  | `5dc687815a38`  |
| 466    | No file  | `5dc687815a38`  |
| 457    | No file  | `5dc687815a38`  |
| 452    | No file  | `5dc687815a38`  |
| 449    | No file  | `5dc687815a38`  |
| 435    | No file  | `5dc687815a38`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                  |
| --------------------- | -------- | ----------------------------------------------------- |
| `languagedata_en.loc` | Optional | Manor names, LOC type 6 keyed by `character_id`       |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_id`, a character key, to a u32.

### File Layout

The shared PABR string table layout of `buffsimply.bss` and
`specialenchantitem.bss` (`_common/pabr_strings.py`).

| Offset              | Type                  | Field        | Notes                                          |
| ------------------- | --------------------- | ------------ | ---------------------------------------------- |
| `+0x00`             | char[4]               | magic        | ASCII `PABR`                                   |
| `+0x04`             | u32                   | count        | Number of rows; 9 on client 3458               |
| `+0x08`             | Manor Part Row[count] | rows         | See Manor Part Row                             |
| `rows+0x00`         | String Table          | string_table | See String Table                               |
| `string_table+0x00` | u32                   | table_start  | Offset of the string table, where the rows end |
| `string_table+0x04` | u32                   | zero         | Always 0                                       |

Rows are sorted by `character_id`, then `part_index`.

### Manor Part Row (14 bytes)

| Offset  | Type | Field           | Notes                                                                 |
| ------- | ---- | --------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | character_id    | The manor building's key in `characterstatic.dbss` (its house record) |
| `+0x04` | u8   | floor           | Floor of the manor, `1` on every row                                  |
| `+0x05` | u8   | part_index      | Sub-mesh part of the manor, from 0                                    |
| `+0x06` | u32  | icon_ref        | String table index of the part icon, relative to `ui_texture/`        |
| `+0x0A` | u32  | link_texture_ref | String table index of the material name, the empty string on every row |

### String Table (variable: 4 bytes + strings)

10 strings on client 3458: the nine icon paths and, at index 1, an empty
string that every `link_texture_ref` points at.

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries |

## Layout 2

`character_id` is a u16.

### Manor Part Row (12 bytes)

| Offset  | Type | Field           | Notes                                                                 |
| ------- | ---- | --------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u8   | floor | |
| `+0x03` | u8   | part_index | |
| `+0x04` | u32  | icon_ref | |
| `+0x08` | u32  | link_texture_ref | |

## Layout 1

Each row starts with a u32 `index`, so every later field sits 4 bytes later.

### Manor Part Row (16 bytes)

| Offset  | Type | Field           | Notes                                                                       |
| ------- | ---- | --------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32  | index           | Row number, 1, 2, 3, 4, 5, 5 in row order on client 1784                    |
| `+0x04` | u16  | character_id    |                                                                             |
| `+0x06` | u8   | floor           |                                                                             |
| `+0x07` | u8   | part_index      |                                                                             |
| `+0x08` | u32  | icon_ref        |                                                                             |
| `+0x0C` | u32  | link_texture_ref | On client 1784 a material name such as `Mansion_STR_border_01`, or the empty string |

## Field Names

The `MansionPart_Table` sheet of the version 1784 server datasheets has the
columns `Index`, `CharacterKey`, `Floor`, `PartIndex`, `IconImageFile` and
`LinkTextureName`. All 6 rows equal the file of that client, the repeated
`Index` 5 included. `LinkTextureName` is filled on two rows
(`mension_Floor_Plaster_01` and `Mansion_STR_border_01`), and an empty cell is
the empty string in the file. Newer clients keep the field but hold no name in
it.

## Notes

- The files of clients 1642 to 1731 hold no rows, so they fit every layout and
  Versions lists them under Layout 3.
- The installation mode list (`window/housing/panel_house_installationmode_list_all_1`)
  shows these icons on its "BaseMaterial" tab when the visited house is a
  manor: it reads the manor from `ToClient_VisitHouseHoldCharacterKey`, the
  number of parts from `ToClient_GetSubMeshCount`, and each part slot's icon
  from `ToClient_getPartIconPath(characterKey, partIndex)`.
- Client 3458 lists four manors: Blue Maned Lion's Manor (3815, parts 0 to 2,
  `Mantion_In1` to `Mantion_In3`) and the three Land of the Morning Light
  houses Shimhyangje (3842), Solbaram Neowa House (3844) and Hyeollokdang
  (3848), each with a wall and a floor picture. The part order is not fixed
  by kind: Shimhyangje's part 0 is its wall, the other two start with the
  floor. Blue Maned Lion's Manor highlights one wing per picture instead.
- All nine icons exist once resolved under `ui_texture/` and lowercased.
- The app indexes the part icons (`IndexKind.MANOR_PART_ICON`, read through
  `IconKind.MANOR_PART`) by `manor_part_key()`, `part_index << 32 |
  character_id`. They are blueprints of a part, so they never replace the
  manor's own `characterstatic.dbss` icon.
