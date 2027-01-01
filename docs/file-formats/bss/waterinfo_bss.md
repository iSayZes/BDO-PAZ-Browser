# `waterinfo.bss` Format

## Purpose

The water kinds of the server's water bitmap. A PABR list of colours; each
row is one colour key of the bitmap, a copy of it and a drop ID. Only
clients 435 to 504 fill the copy and the drop ID, later files have `0` in
both. On client 3482 it holds four
colours, one per water kind of the version 1784 server sheet notes: sea,
freshwater, murky water and clean water.
[`undergroundinfo.bss`](undergroundinfo_bss.md) has the same layout for
the underground bitmap.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File            | Bytes | Records | Row bytes |
| ------ | -------------- | --------------- | ----- | ------- | --------- |
| 3      | 2726 and later | `waterinfo.bss` | 68    | 4 Row   | 12        |
| 2      | 805 to 2717    | `waterinfo.bss` | 60    | 4 Row   | 10        |
| 1      | 435 to 794     | `waterinfo.bss` | 44    | 4 Row   | 10        |

| Layout | File            | Known         | Unknown    |
| ------ | --------------- | ------------- | ---------- |
| 3      | `waterinfo.bss` | 68 B (100.0%) | 0 B (0.0%) |
| 2      | `waterinfo.bss` | 60 B (100.0%) | 0 B (0.0%) |
| 1      | `waterinfo.bss` | 44 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `e16ef04ec906`  |
| 3561   | Layout 3 | `e16ef04ec906`  |
| 3537   | Layout 3 | `e16ef04ec906`  |
| 3483   | Layout 3 | `e16ef04ec906`  |
| 3482   | Layout 3 | `e16ef04ec906`  |
| 3474   | Layout 3 | `e16ef04ec906`  |
| 3473   | Layout 3 | `e16ef04ec906`  |
| 3464   | Layout 3 | `e16ef04ec906`  |
| 3458   | Layout 3 | `e16ef04ec906`  |
| 3454   | Layout 3 | `e16ef04ec906`  |
| 3444   | Layout 3 | `e16ef04ec906`  |
| 3435   | Layout 3 | `e16ef04ec906`  |
| 3426   | Layout 3 | `e16ef04ec906`  |
| 3418   | Layout 3 | `e16ef04ec906`  |
| 3412   | Layout 3 | `e16ef04ec906`  |
| 3402   | Layout 3 | `e16ef04ec906`  |
| 3396   | Layout 3 | `e16ef04ec906`  |
| 3387   | Layout 3 | `e16ef04ec906`  |
| 3381   | Layout 3 | `e16ef04ec906`  |
| 3373   | Layout 3 | `e16ef04ec906`  |
| 3364   | Layout 3 | `e16ef04ec906`  |
| 3356   | Layout 3 | `e16ef04ec906`  |
| 3349   | Layout 3 | `e16ef04ec906`  |
| 3342   | Layout 3 | `e16ef04ec906`  |
| 3335   | Layout 3 | `e16ef04ec906`  |
| 3326   | Layout 3 | `e16ef04ec906`  |
| 3321   | Layout 3 | `e16ef04ec906`  |
| 3314   | Layout 3 | `e16ef04ec906`  |
| 3303   | Layout 3 | `e16ef04ec906`  |
| 3302   | Layout 3 | `e16ef04ec906`  |
| 3293   | Layout 3 | `e16ef04ec906`  |
| 3283   | Layout 3 | `e16ef04ec906`  |
| 3275   | Layout 3 | `e16ef04ec906`  |
| 3267   | Layout 3 | `e16ef04ec906`  |
| 3258   | Layout 3 | `e16ef04ec906`  |
| 3251   | Layout 3 | `e16ef04ec906`  |
| 3242   | Layout 3 | `e16ef04ec906`  |
| 3235   | Layout 3 | `e16ef04ec906`  |
| 3229   | Layout 3 | `e16ef04ec906`  |
| 3212   | Layout 3 | `e16ef04ec906`  |
| 3203   | Layout 3 | `e16ef04ec906`  |
| 3193   | Layout 3 | `e16ef04ec906`  |
| 3186   | Layout 3 | `e16ef04ec906`  |
| 3177   | Layout 3 | `e16ef04ec906`  |
| 3169   | Layout 3 | `e16ef04ec906`  |
| 3158   | Layout 3 | `e16ef04ec906`  |
| 3151   | Layout 3 | `e16ef04ec906`  |
| 3144   | Layout 3 | `e16ef04ec906`  |
| 3133   | Layout 3 | `e16ef04ec906`  |
| 3125   | Layout 3 | `e16ef04ec906`  |
| 3118   | Layout 3 | `e16ef04ec906`  |
| 3111   | Layout 3 | `e16ef04ec906`  |
| 3103   | Layout 3 | `e16ef04ec906`  |
| 3095   | Layout 3 | `e16ef04ec906`  |
| 3086   | Layout 3 | `e16ef04ec906`  |
| 3072   | Layout 3 | `e16ef04ec906`  |
| 3062   | Layout 3 | `e16ef04ec906`  |
| 3052   | Layout 3 | `e16ef04ec906`  |
| 3045   | Layout 3 | `e16ef04ec906`  |
| 3037   | Layout 3 | `e16ef04ec906`  |
| 3030   | Layout 3 | `e16ef04ec906`  |
| 3021   | Layout 3 | `e16ef04ec906`  |
| 3012   | Layout 3 | `e16ef04ec906`  |
| 3002   | Layout 3 | `e16ef04ec906`  |
| 2995   | Layout 3 | `e16ef04ec906`  |
| 2987   | Layout 3 | `e16ef04ec906`  |
| 2978   | Layout 3 | `e16ef04ec906`  |
| 2970   | Layout 3 | `e16ef04ec906`  |
| 2959   | Layout 3 | `e16ef04ec906`  |
| 2951   | Layout 3 | `e16ef04ec906`  |
| 2942   | Layout 3 | `e16ef04ec906`  |
| 2935   | Layout 3 | `e16ef04ec906`  |
| 2932   | Layout 3 | `e16ef04ec906`  |
| 2923   | Layout 3 | `e16ef04ec906`  |
| 2919   | Layout 3 | `e16ef04ec906`  |
| 2907   | Layout 3 | `e16ef04ec906`  |
| 2900   | Layout 3 | `e16ef04ec906`  |
| 2891   | Layout 3 | `e16ef04ec906`  |
| 2882   | Layout 3 | `e16ef04ec906`  |
| 2872   | Layout 3 | `e16ef04ec906`  |
| 2863   | Layout 3 | `e16ef04ec906`  |
| 2855   | Layout 3 | `e16ef04ec906`  |
| 2849   | Layout 3 | `e16ef04ec906`  |
| 2844   | Layout 3 | `e16ef04ec906`  |
| 2834   | Layout 3 | `e16ef04ec906`  |
| 2825   | Layout 3 | `e16ef04ec906`  |
| 2819   | Layout 3 | `e16ef04ec906`  |
| 2811   | Layout 3 | `e16ef04ec906`  |
| 2803   | Layout 3 | `e16ef04ec906`  |
| 2794   | Layout 3 | `e16ef04ec906`  |
| 2783   | Layout 3 | `e16ef04ec906`  |
| 2774   | Layout 3 | `e16ef04ec906`  |
| 2765   | Layout 3 | `e16ef04ec906`  |
| 2756   | Layout 3 | `e16ef04ec906`  |
| 2750   | Layout 3 | `e16ef04ec906`  |
| 2743   | Layout 3 | `e16ef04ec906`  |
| 2736   | Layout 3 | `e16ef04ec906`  |
| 2726   | Layout 3 | `e16ef04ec906`  |
| 2717   | Layout 2 | `e16ef04ec906`  |
| 2709   | Layout 2 | `e16ef04ec906`  |
| 2703   | Layout 2 | `e16ef04ec906`  |
| 2695   | Layout 2 | `e16ef04ec906`  |
| 2684   | Layout 2 | `e16ef04ec906`  |
| 2672   | Layout 2 | `e16ef04ec906`  |
| 2665   | Layout 2 | `e16ef04ec906`  |
| 2657   | Layout 2 | `e16ef04ec906`  |
| 2649   | Layout 2 | `e16ef04ec906`  |
| 2644   | Layout 2 | `e16ef04ec906`  |
| 2637   | Layout 2 | `e16ef04ec906`  |
| 2629   | Layout 2 | `e16ef04ec906`  |
| 2619   | Layout 2 | `e16ef04ec906`  |
| 2612   | Layout 2 | `e16ef04ec906`  |
| 2606   | Layout 2 | `e16ef04ec906`  |
| 2602   | Layout 2 | `e16ef04ec906`  |
| 2601   | Layout 2 | `e16ef04ec906`  |
| 2592   | Layout 2 | `e16ef04ec906`  |
| 2583   | Layout 2 | `e16ef04ec906`  |
| 2575   | Layout 2 | `e16ef04ec906`  |
| 2567   | Layout 2 | `e16ef04ec906`  |
| 2560   | Layout 2 | `e16ef04ec906`  |
| 2553   | Layout 2 | `e16ef04ec906`  |
| 2545   | Layout 2 | `e16ef04ec906`  |
| 2538   | Layout 2 | `e16ef04ec906`  |
| 2529   | Layout 2 | `e16ef04ec906`  |
| 2519   | Layout 2 | `e16ef04ec906`  |
| 2513   | Layout 2 | `e16ef04ec906`  |
| 2510   | Layout 2 | `e16ef04ec906`  |
| 2507   | Layout 2 | `e16ef04ec906`  |
| 2503   | Layout 2 | `e16ef04ec906`  |
| 2498   | Layout 2 | `e16ef04ec906`  |
| 2492   | Layout 2 | `e16ef04ec906`  |
| 2487   | Layout 2 | `e16ef04ec906`  |
| 2480   | Layout 2 | `e16ef04ec906`  |
| 2474   | Layout 2 | `e16ef04ec906`  |
| 2468   | Layout 2 | `e16ef04ec906`  |
| 2460   | Layout 2 | `e16ef04ec906`  |
| 2453   | Layout 2 | `e16ef04ec906`  |
| 2444   | Layout 2 | `e16ef04ec906`  |
| 2438   | Layout 2 | `e16ef04ec906`  |
| 2434   | Layout 2 | `e16ef04ec906`  |
| 2429   | Layout 2 | `e16ef04ec906`  |
| 2421   | Layout 2 | `e16ef04ec906`  |
| 2414   | Layout 2 | `e16ef04ec906`  |
| 2407   | Layout 2 | `e16ef04ec906`  |
| 2401   | Layout 2 | `e16ef04ec906`  |
| 2397   | Layout 2 | `e16ef04ec906`  |
| 2393   | Layout 2 | `e16ef04ec906`  |
| 2384   | Layout 2 | `e16ef04ec906`  |
| 2378   | Layout 2 | `e16ef04ec906`  |
| 2372   | Layout 2 | `e16ef04ec906`  |
| 2358   | Layout 2 | `e16ef04ec906`  |
| 2352   | Layout 2 | `e16ef04ec906`  |
| 2347   | Layout 2 | `e16ef04ec906`  |
| 2343   | Layout 2 | `e16ef04ec906`  |
| 2335   | Layout 2 | `e16ef04ec906`  |
| 2327   | Layout 2 | `e16ef04ec906`  |
| 2324   | Layout 2 | `e16ef04ec906`  |
| 2319   | Layout 2 | `e16ef04ec906`  |
| 2313   | Layout 2 | `e16ef04ec906`  |
| 2308   | Layout 2 | `e16ef04ec906`  |
| 2302   | Layout 2 | `e16ef04ec906`  |
| 2295   | Layout 2 | `e16ef04ec906`  |
| 2290   | Layout 2 | `e16ef04ec906`  |
| 2284   | Layout 2 | `e16ef04ec906`  |
| 2276   | Layout 2 | `e16ef04ec906`  |
| 2269   | Layout 2 | `e16ef04ec906`  |
| 2259   | Layout 2 | `e16ef04ec906`  |
| 2250   | Layout 2 | `e16ef04ec906`  |
| 2243   | Layout 2 | `e16ef04ec906`  |
| 2235   | Layout 2 | `e16ef04ec906`  |
| 2229   | Layout 2 | `e16ef04ec906`  |
| 2224   | Layout 2 | `e16ef04ec906`  |
| 2218   | Layout 2 | `e16ef04ec906`  |
| 2215   | Layout 2 | `e16ef04ec906`  |
| 2207   | Layout 2 | `e16ef04ec906`  |
| 2203   | Layout 2 | `e16ef04ec906`  |
| 2196   | Layout 2 | `e16ef04ec906`  |
| 2192   | Layout 2 | `e16ef04ec906`  |
| 2189   | Layout 2 | `e16ef04ec906`  |
| 2183   | Layout 2 | `e16ef04ec906`  |
| 2179   | Layout 2 | `e16ef04ec906`  |
| 2171   | Layout 2 | `e16ef04ec906`  |
| 2163   | Layout 2 | `e16ef04ec906`  |
| 2156   | Layout 2 | `e16ef04ec906`  |
| 2151   | Layout 2 | `e16ef04ec906`  |
| 2147   | Layout 2 | `e16ef04ec906`  |
| 2142   | Layout 2 | `e16ef04ec906`  |
| 2138   | Layout 2 | `e16ef04ec906`  |
| 2134   | Layout 2 | `e16ef04ec906`  |
| 2130   | Layout 2 | `e16ef04ec906`  |
| 2122   | Layout 2 | `e16ef04ec906`  |
| 2107   | Layout 2 | `e16ef04ec906`  |
| 2098   | Layout 2 | `e16ef04ec906`  |
| 2089   | Layout 2 | `e16ef04ec906`  |
| 2081   | Layout 2 | `e16ef04ec906`  |
| 2073   | Layout 2 | `e16ef04ec906`  |
| 2067   | Layout 2 | `e16ef04ec906`  |
| 2063   | Layout 2 | `e16ef04ec906`  |
| 2059   | Layout 2 | `e16ef04ec906`  |
| 2052   | Layout 2 | `e16ef04ec906`  |
| 2044   | Layout 2 | `e16ef04ec906`  |
| 2039   | Layout 2 | `e16ef04ec906`  |
| 2032   | Layout 2 | `e16ef04ec906`  |
| 2025   | Layout 2 | `e16ef04ec906`  |
| 2011   | Layout 2 | `e16ef04ec906`  |
| 2005   | Layout 2 | `e16ef04ec906`  |
| 2000   | Layout 2 | `e16ef04ec906`  |
| 1996   | Layout 2 | `e16ef04ec906`  |
| 1991   | Layout 2 | `e16ef04ec906`  |
| 1985   | Layout 2 | `e16ef04ec906`  |
| 1980   | Layout 2 | `e16ef04ec906`  |
| 1969   | Layout 2 | `e16ef04ec906`  |
| 1964   | Layout 2 | `e16ef04ec906`  |
| 1958   | Layout 2 | `e16ef04ec906`  |
| 1950   | Layout 2 | `e16ef04ec906`  |
| 1945   | Layout 2 | `e16ef04ec906`  |
| 1937   | Layout 2 | `e16ef04ec906`  |
| 1933   | Layout 2 | `e16ef04ec906`  |
| 1927   | Layout 2 | `e16ef04ec906`  |
| 1921   | Layout 2 | `e16ef04ec906`  |
| 1914   | Layout 2 | `e16ef04ec906`  |
| 1908   | Layout 2 | `e16ef04ec906`  |
| 1897   | Layout 2 | `e16ef04ec906`  |
| 1892   | Layout 2 | `e16ef04ec906`  |
| 1886   | Layout 2 | `e16ef04ec906`  |
| 1881   | Layout 2 | `e16ef04ec906`  |
| 1871   | Layout 2 | `e16ef04ec906`  |
| 1866   | Layout 2 | `e16ef04ec906`  |
| 1862   | Layout 2 | `e16ef04ec906`  |
| 1854   | Layout 2 | `e16ef04ec906`  |
| 1846   | Layout 2 | `e16ef04ec906`  |
| 1838   | Layout 2 | `e16ef04ec906`  |
| 1832   | Layout 2 | `e16ef04ec906`  |
| 1826   | Layout 2 | `e16ef04ec906`  |
| 1822   | Layout 2 | `e16ef04ec906`  |
| 1818   | Layout 2 | `e16ef04ec906`  |
| 1804   | Layout 2 | `e16ef04ec906`  |
| 1794   | Layout 2 | `e16ef04ec906`  |
| 1790   | Layout 2 | `e16ef04ec906`  |
| 1784   | Layout 2 | `e16ef04ec906`  |
| 1774   | Layout 2 | `e16ef04ec906`  |
| 1771   | Layout 2 | `e16ef04ec906`  |
| 1762   | Layout 2 | `e16ef04ec906`  |
| 1759   | Layout 2 | `e16ef04ec906`  |
| 1754   | Layout 2 | `e16ef04ec906`  |
| 1749   | Layout 2 | `e16ef04ec906`  |
| 1743   | Layout 2 | `e16ef04ec906`  |
| 1737   | Layout 2 | `e16ef04ec906`  |
| 1731   | Layout 2 | `e16ef04ec906`  |
| 1725   | Layout 2 | `e16ef04ec906`  |
| 1717   | Layout 2 | `e16ef04ec906`  |
| 1710   | Layout 2 | `e16ef04ec906`  |
| 1704   | Layout 2 | `e16ef04ec906`  |
| 1698   | Layout 2 | `e16ef04ec906`  |
| 1690   | Layout 2 | `e16ef04ec906`  |
| 1685   | Layout 2 | `e16ef04ec906`  |
| 1680   | Layout 2 | `e16ef04ec906`  |
| 1674   | Layout 2 | `e16ef04ec906`  |
| 1668   | Layout 2 | `e16ef04ec906`  |
| 1659   | Layout 2 | `e16ef04ec906`  |
| 1649   | Layout 2 | `e16ef04ec906`  |
| 1642   | Layout 2 | `e16ef04ec906`  |
| 1636   | Layout 2 | `e16ef04ec906`  |
| 1628   | Layout 2 | `e16ef04ec906`  |
| 1622   | Layout 2 | `e16ef04ec906`  |
| 1614   | Layout 2 | `e16ef04ec906`  |
| 1608   | Layout 2 | `e16ef04ec906`  |
| 1602   | Layout 2 | `e16ef04ec906`  |
| 1598   | Layout 2 | `e16ef04ec906`  |
| 1594   | Layout 2 | `e16ef04ec906`  |
| 1590   | Layout 2 | `e16ef04ec906`  |
| 1587   | Layout 2 | `e16ef04ec906`  |
| 1584   | Layout 2 | `e16ef04ec906`  |
| 1579   | Layout 2 | `e16ef04ec906`  |
| 1572   | Layout 2 | `e16ef04ec906`  |
| 1565   | Layout 2 | `e16ef04ec906`  |
| 1559   | Layout 2 | `e16ef04ec906`  |
| 1554   | Layout 2 | `e16ef04ec906`  |
| 1547   | Layout 2 | `e16ef04ec906`  |
| 1537   | Layout 2 | `e16ef04ec906`  |
| 1529   | Layout 2 | `e16ef04ec906`  |
| 1524   | Layout 2 | `e16ef04ec906`  |
| 1519   | Layout 2 | `e16ef04ec906`  |
| 1509   | Layout 2 | `e16ef04ec906`  |
| 1506   | Layout 2 | `e16ef04ec906`  |
| 1504   | Layout 2 | `e16ef04ec906`  |
| 1500   | Layout 2 | `e16ef04ec906`  |
| 1493   | Layout 2 | `e16ef04ec906`  |
| 1489   | Layout 2 | `e16ef04ec906`  |
| 1485   | Layout 2 | `e16ef04ec906`  |
| 1481   | Layout 2 | `e16ef04ec906`  |
| 1474   | Layout 2 | `e16ef04ec906`  |
| 1466   | Layout 2 | `e16ef04ec906`  |
| 1462   | Layout 2 | `e16ef04ec906`  |
| 1459   | Layout 2 | `e16ef04ec906`  |
| 1453   | Layout 2 | `e16ef04ec906`  |
| 1450   | Layout 2 | `e16ef04ec906`  |
| 1445   | Layout 2 | `e16ef04ec906`  |
| 1439   | Layout 2 | `e16ef04ec906`  |
| 1433   | Layout 2 | `e16ef04ec906`  |
| 1430   | Layout 2 | `e16ef04ec906`  |
| 1426   | Layout 2 | `e16ef04ec906`  |
| 1421   | Layout 2 | `e16ef04ec906`  |
| 1417   | Layout 2 | `e16ef04ec906`  |
| 1416   | Layout 2 | `e16ef04ec906`  |
| 1409   | Layout 2 | `e16ef04ec906`  |
| 1405   | Layout 2 | `e16ef04ec906`  |
| 1401   | Layout 2 | `e16ef04ec906`  |
| 1396   | Layout 2 | `e16ef04ec906`  |
| 1391   | Layout 2 | `e16ef04ec906`  |
| 1390   | Layout 2 | `e16ef04ec906`  |
| 1386   | Layout 2 | `e16ef04ec906`  |
| 1381   | Layout 2 | `e16ef04ec906`  |
| 1379   | Layout 2 | `e16ef04ec906`  |
| 1372   | Layout 2 | `e16ef04ec906`  |
| 1366   | Layout 2 | `e16ef04ec906`  |
| 1364   | Layout 2 | `e16ef04ec906`  |
| 1363   | Layout 2 | `e16ef04ec906`  |
| 1360   | Layout 2 | `e16ef04ec906`  |
| 1358   | Layout 2 | `e16ef04ec906`  |
| 1355   | Layout 2 | `e16ef04ec906`  |
| 1351   | Layout 2 | `e16ef04ec906`  |
| 1348   | Layout 2 | `e16ef04ec906`  |
| 1346   | Layout 2 | `e16ef04ec906`  |
| 1341   | Layout 2 | `e16ef04ec906`  |
| 1340   | Layout 2 | `e16ef04ec906`  |
| 1338   | Layout 2 | `e16ef04ec906`  |
| 1335   | Layout 2 | `e16ef04ec906`  |
| 1333   | Layout 2 | `e16ef04ec906`  |
| 1329   | Layout 2 | `e16ef04ec906`  |
| 1327   | Layout 2 | `e16ef04ec906`  |
| 1324   | Layout 2 | `e16ef04ec906`  |
| 1321   | Layout 2 | `e16ef04ec906`  |
| 1319   | Layout 2 | `e16ef04ec906`  |
| 1318   | Layout 2 | `e16ef04ec906`  |
| 1316   | Layout 2 | `e16ef04ec906`  |
| 1313   | Layout 2 | `e16ef04ec906`  |
| 1311   | Layout 2 | `e16ef04ec906`  |
| 1309   | Layout 2 | `e16ef04ec906`  |
| 1304   | Layout 2 | `e16ef04ec906`  |
| 1292   | Layout 2 | `e16ef04ec906`  |
| 1286   | Layout 2 | `e16ef04ec906`  |
| 1280   | Layout 2 | `e16ef04ec906`  |
| 1276   | Layout 2 | `e16ef04ec906`  |
| 1267   | Layout 2 | `e16ef04ec906`  |
| 1261   | Layout 2 | `e16ef04ec906`  |
| 1256   | Layout 2 | `e16ef04ec906`  |
| 1250   | Layout 2 | `e16ef04ec906`  |
| 1246   | Layout 2 | `e16ef04ec906`  |
| 1239   | Layout 2 | `e16ef04ec906`  |
| 1230   | Layout 2 | `e16ef04ec906`  |
| 1226   | Layout 2 | `e16ef04ec906`  |
| 1220   | Layout 2 | `e16ef04ec906`  |
| 1217   | Layout 2 | `e16ef04ec906`  |
| 1211   | Layout 2 | `e16ef04ec906`  |
| 1210   | Layout 2 | `e16ef04ec906`  |
| 1208   | Layout 2 | `e16ef04ec906`  |
| 1203   | Layout 2 | `e16ef04ec906`  |
| 1197   | Layout 2 | `e16ef04ec906`  |
| 1194   | Layout 2 | `e16ef04ec906`  |
| 1192   | Layout 2 | `e16ef04ec906`  |
| 1187   | Layout 2 | `e16ef04ec906`  |
| 1183   | Layout 2 | `e16ef04ec906`  |
| 1177   | Layout 2 | `e16ef04ec906`  |
| 1173   | Layout 2 | `e16ef04ec906`  |
| 1167   | Layout 2 | `e16ef04ec906`  |
| 1164   | Layout 2 | `e16ef04ec906`  |
| 1156   | Layout 2 | `e16ef04ec906`  |
| 1149   | Layout 2 | `e16ef04ec906`  |
| 1144   | Layout 2 | `e16ef04ec906`  |
| 1137   | Layout 2 | `e16ef04ec906`  |
| 1132   | Layout 2 | `e16ef04ec906`  |
| 1127   | Layout 2 | `e16ef04ec906`  |
| 1122   | Layout 2 | `e16ef04ec906`  |
| 1118   | Layout 2 | `e16ef04ec906`  |
| 1114   | Layout 2 | `e16ef04ec906`  |
| 1109   | Layout 2 | `e16ef04ec906`  |
| 1102   | Layout 2 | `e16ef04ec906`  |
| 1096   | Layout 2 | `e16ef04ec906`  |
| 1088   | Layout 2 | `e16ef04ec906`  |
| 1081   | Layout 2 | `e16ef04ec906`  |
| 1076   | Layout 2 | `e16ef04ec906`  |
| 1069   | Layout 2 | `e16ef04ec906`  |
| 1064   | Layout 2 | `e16ef04ec906`  |
| 1058   | Layout 2 | `e16ef04ec906`  |
| 1051   | Layout 2 | `e16ef04ec906`  |
| 1044   | Layout 2 | `e16ef04ec906`  |
| 1036   | Layout 2 | `e16ef04ec906`  |
| 1026   | Layout 2 | `e16ef04ec906`  |
| 1016   | Layout 2 | `e16ef04ec906`  |
| 1009   | Layout 2 | `e16ef04ec906`  |
| 1005   | Layout 2 | `e16ef04ec906`  |
| 1000   | Layout 2 | `e16ef04ec906`  |
| 998    | Layout 2 | `e16ef04ec906`  |
| 990    | Layout 2 | `e16ef04ec906`  |
| 979    | Layout 2 | `e16ef04ec906`  |
| 972    | Layout 2 | `e16ef04ec906`  |
| 963    | Layout 2 | `e16ef04ec906`  |
| 955    | Layout 2 | `e16ef04ec906`  |
| 946    | Layout 2 | `e16ef04ec906`  |
| 938    | Layout 2 | `e16ef04ec906`  |
| 927    | Layout 2 | `e16ef04ec906`  |
| 911    | Layout 2 | `e16ef04ec906`  |
| 904    | Layout 2 | `e16ef04ec906`  |
| 899    | Layout 2 | `e16ef04ec906`  |
| 894    | Layout 2 | `e16ef04ec906`  |
| 885    | Layout 2 | `e16ef04ec906`  |
| 879    | Layout 2 | `e16ef04ec906`  |
| 872    | Layout 2 | `e16ef04ec906`  |
| 864    | Layout 2 | `e16ef04ec906`  |
| 855    | Layout 2 | `e16ef04ec906`  |
| 853    | Layout 2 | `e16ef04ec906`  |
| 845    | Layout 2 | `e16ef04ec906`  |
| 837    | Layout 2 | `e16ef04ec906`  |
| 829    | Layout 2 | `e16ef04ec906`  |
| 822    | Layout 2 | `e16ef04ec906`  |
| 814    | Layout 2 | `e16ef04ec906`  |
| 805    | Layout 2 | `e16ef04ec906`  |
| 794    | Layout 1 | `e16ef04ec906`  |
| 787    | Layout 1 | `e16ef04ec906`  |
| 780    | Layout 1 | `e16ef04ec906`  |
| 771    | Layout 1 | `e16ef04ec906`  |
| 760    | Layout 1 | `e16ef04ec906`  |
| 748    | Layout 1 | `e16ef04ec906`  |
| 741    | Layout 1 | `e16ef04ec906`  |
| 736    | Layout 1 | `e16ef04ec906`  |
| 731    | Layout 1 | `e16ef04ec906`  |
| 723    | Layout 1 | `e16ef04ec906`  |
| 711    | Layout 1 | `e16ef04ec906`  |
| 707    | Layout 1 | `e16ef04ec906`  |
| 697    | Layout 1 | `e16ef04ec906`  |
| 689    | Layout 1 | `e16ef04ec906`  |
| 683    | Layout 1 | `e16ef04ec906`  |
| 678    | Layout 1 | `e16ef04ec906`  |
| 670    | Layout 1 | `e16ef04ec906`  |
| 661    | Layout 1 | `e16ef04ec906`  |
| 656    | Layout 1 | `e16ef04ec906`  |
| 652    | Layout 1 | `e16ef04ec906`  |
| 643    | Layout 1 | `e16ef04ec906`  |
| 637    | Layout 1 | `e16ef04ec906`  |
| 630    | Layout 1 | `e16ef04ec906`  |
| 627    | Layout 1 | `e16ef04ec906`  |
| 621    | Layout 1 | `e16ef04ec906`  |
| 617    | Layout 1 | `e16ef04ec906`  |
| 615    | Layout 1 | `e16ef04ec906`  |
| 606    | Layout 1 | `e16ef04ec906`  |
| 599    | Layout 1 | `e16ef04ec906`  |
| 592    | Layout 1 | `e16ef04ec906`  |
| 586    | Layout 1 | `e16ef04ec906`  |
| 577    | Layout 1 | `e16ef04ec906`  |
| 569    | Layout 1 | `e16ef04ec906`  |
| 561    | Layout 1 | `e16ef04ec906`  |
| 554    | Layout 1 | `e16ef04ec906`  |
| 542    | Layout 1 | `e16ef04ec906`  |
| 532    | Layout 1 | `e16ef04ec906`  |
| 531    | Layout 1 | `e16ef04ec906`  |
| 526    | Layout 1 | `e16ef04ec906`  |
| 521    | Layout 1 | `e16ef04ec906`  |
| 517    | Layout 1 | `e16ef04ec906`  |
| 510    | Layout 1 | `e16ef04ec906`  |
| 508    | Layout 1 | `e16ef04ec906`  |
| 504    | Layout 1 | `e16ef04ec906`  |
| 497    | Layout 1 | `e16ef04ec906`  |
| 491    | Layout 1 | `e16ef04ec906`  |
| 485    | Layout 1 | `e16ef04ec906`  |
| 478    | Layout 1 | `e16ef04ec906`  |
| 472    | Layout 1 | `e16ef04ec906`  |
| 466    | Layout 1 | `e16ef04ec906`  |
| 457    | Layout 1 | `e16ef04ec906`  |
| 452    | Layout 1 | `e16ef04ec906`  |
| 449    | Layout 1 | `e16ef04ec906`  |
| 435    | Layout 1 | `e16ef04ec906`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of colours                             |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (12 bytes)

| Offset  | Type | Field         | Notes                                                                          |
| ------- | ---- | ------------- | ------------------------------------------------------------------------------ |
| `+0x00` | u32  | color_key     | Bitmap colour as `0x00rrggbb`, unique per row. See Colours                     |
| `+0x04` | u32  | color_key_dup | A copy of `color_key` on clients 435 to 504, `0` on every row since client 508 |
| `+0x08` | u32  | drop_id       | `DropID`, `0` on every row. See Field Names                                    |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 2

`drop_id` is a u16.

### Row (10 bytes)

| Offset  | Type | Field         | Notes                             |
| ------- | ---- | ------------- | --------------------------------- |
| `+0x00` | u32  | color_key     |                                   |
| `+0x04` | u32  | color_key_dup |                                   |
| `+0x08` | u16  | drop_id       | Filled on clients 435 to 504 only |

## Layout 1

The file has no PABR magic, string table or trailer; the rows are the
Layout 2 rows.

### File Layout

| Offset  | Type           | Field     | Notes             |
| ------- | -------------- | --------- | ----------------- |
| `+0x00` | u32            | row_count | Number of colours |
| `+0x04` | Row[row_count] | rows      | See Row           |

## Colours

`color_key` read as `rrggbb`, in file order, with the note of the
`Water_Table` sheet in the version 1784 server workbook
`datasheet_regiondatatable.xlsm` and its `DropID`. Clients 1784 and 3482
hold the same four colours in this order, and so do clients 435 and 504,
with these drop IDs in their rows (see Notes).

| `color_key` | Sheet note           | `DropID` on the sheet |
| ----------- | -------------------- | --------------------- |
| `649664`    | `바다` (sea)           | `10056`               |
| `fac8c8`    | `민물` (freshwater)    | `10057`               |
| `643c3c`    | `탁한 물` (murky water) | `10058`               |
| `5050c8`    | `일급수` (clean water)  | `10059`               |

## Field Names

The `Water_Table` sheet of the version 1784 server datasheets has the columns
`R`, `G`, `B` and `DropID` and four rows. All 4 of 4 file colours on clients
1784 and 3482 are sheet rows. The 2016 `gc::WaterInfoManager` holds
`gc::BitmapDropInfo` rows in a map keyed by colour; a `gc::BitmapDropInfo` is
`_colorKey`, a `pa::Color` of the bytes `b`, `g`, `r` and `a`, followed by a u16
`_dropItemKey`. The first field takes that member's name. Each row is that map
written out, the colour as the key and the `gc::BitmapDropInfo` after it. On
clients 435 and 504 `color_key_dup` equals `color_key` and `drop_id` the sheet's
`DropID` on 4 of 4 rows. The game code of client 1784 still writes both fields,
and its sheet has the drop IDs, so the shipped files were written without them.
The `Water_Table` of the version 519 server emulator has the same four colours
and drop IDs.

## Notes

- The client has no water bitmap in `ui_texture/minimap/area/`; the
  2016 `gc::WaterMapInfo` reads an image file into the colour index, so
  the bitmap is a server or tool file.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/server_tables.py`,
  `color_key` as `rrggbb`. It reads every layout, trying first the one
  whose Versions range holds the client.

## Open Questions

### Why the Drop IDs Are Empty

`color_key_dup` and `drop_id` are `0` on every row from client 508 on, although
the client 1784 game code reads and writes both. Why the shipped files leave
them out is open.
