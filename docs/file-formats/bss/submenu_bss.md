# `submenu.bss` Format

## Purpose

The entries of the main menu (Esc menu) categories in
[`menu.bss`](menu_bss.md): one 49-byte entry per menu item, grouped by
category, with its title as a UI string key and its icon as a region of a
shared sprite sheet.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File          | Bytes  | Records                  | Row bytes |
| ------ | -------------- | ------------- | ------ | ------------------------ | --------- |
| 1      | 1466 and later | `submenu.bss` | 13,055 | 12 Group, 157 Menu Entry | 49        |

| Layout | File          | Known             | Unknown    |
| ------ | ------------- | ----------------- | ---------- |
| 1      | `submenu.bss` | 13,055 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `417ea500afa5`  |
| 3561   | Layout 1 | `417ea500afa5`  |
| 3537   | Layout 1 | `417ea500afa5`  |
| 3483   | Layout 1 | `417ea500afa5`  |
| 3482   | Layout 1 | `417ea500afa5`  |
| 3474   | Layout 1 | `417ea500afa5`  |
| 3473   | Layout 1 | `417ea500afa5`  |
| 3464   | Layout 1 | `417ea500afa5`  |
| 3458   | Layout 1 | `417ea500afa5`  |
| 3454   | Layout 1 | `417ea500afa5`  |
| 3444   | Layout 1 | `417ea500afa5`  |
| 3435   | Layout 1 | `417ea500afa5`  |
| 3426   | Layout 1 | `417ea500afa5`  |
| 3418   | Layout 1 | `417ea500afa5`  |
| 3412   | Layout 1 | `417ea500afa5`  |
| 3402   | Layout 1 | `417ea500afa5`  |
| 3396   | Layout 1 | `417ea500afa5`  |
| 3387   | Layout 1 | `417ea500afa5`  |
| 3381   | Layout 1 | `417ea500afa5`  |
| 3373   | Layout 1 | `417ea500afa5`  |
| 3364   | Layout 1 | `417ea500afa5`  |
| 3356   | Layout 1 | `417ea500afa5`  |
| 3349   | Layout 1 | `417ea500afa5`  |
| 3342   | Layout 1 | `417ea500afa5`  |
| 3335   | Layout 1 | `417ea500afa5`  |
| 3326   | Layout 1 | `417ea500afa5`  |
| 3321   | Layout 1 | `417ea500afa5`  |
| 3314   | Layout 1 | `417ea500afa5`  |
| 3303   | Layout 1 | `417ea500afa5`  |
| 3302   | Layout 1 | `417ea500afa5`  |
| 3293   | Layout 1 | `417ea500afa5`  |
| 3283   | Layout 1 | `417ea500afa5`  |
| 3275   | Layout 1 | `417ea500afa5`  |
| 3267   | Layout 1 | `417ea500afa5`  |
| 3258   | Layout 1 | `417ea500afa5`  |
| 3251   | Layout 1 | `417ea500afa5`  |
| 3242   | Layout 1 | `417ea500afa5`  |
| 3235   | Layout 1 | `417ea500afa5`  |
| 3229   | Layout 1 | `417ea500afa5`  |
| 3212   | Layout 1 | `417ea500afa5`  |
| 3203   | Layout 1 | `417ea500afa5`  |
| 3193   | Layout 1 | `417ea500afa5`  |
| 3186   | Layout 1 | `417ea500afa5`  |
| 3177   | Layout 1 | `417ea500afa5`  |
| 3169   | Layout 1 | `417ea500afa5`  |
| 3158   | Layout 1 | `417ea500afa5`  |
| 3151   | Layout 1 | `417ea500afa5`  |
| 3144   | Layout 1 | `417ea500afa5`  |
| 3133   | Layout 1 | `417ea500afa5`  |
| 3125   | Layout 1 | `417ea500afa5`  |
| 3118   | Layout 1 | `417ea500afa5`  |
| 3111   | Layout 1 | `417ea500afa5`  |
| 3103   | Layout 1 | `417ea500afa5`  |
| 3095   | Layout 1 | `417ea500afa5`  |
| 3086   | Layout 1 | `417ea500afa5`  |
| 3072   | Layout 1 | `417ea500afa5`  |
| 3062   | Layout 1 | `417ea500afa5`  |
| 3052   | Layout 1 | `417ea500afa5`  |
| 3045   | Layout 1 | `417ea500afa5`  |
| 3037   | Layout 1 | `417ea500afa5`  |
| 3030   | Layout 1 | `417ea500afa5`  |
| 3021   | Layout 1 | `417ea500afa5`  |
| 3012   | Layout 1 | `417ea500afa5`  |
| 3002   | Layout 1 | `417ea500afa5`  |
| 2995   | Layout 1 | `417ea500afa5`  |
| 2987   | Layout 1 | `417ea500afa5`  |
| 2978   | Layout 1 | `417ea500afa5`  |
| 2970   | Layout 1 | `417ea500afa5`  |
| 2959   | Layout 1 | `417ea500afa5`  |
| 2951   | Layout 1 | `417ea500afa5`  |
| 2942   | Layout 1 | `417ea500afa5`  |
| 2935   | Layout 1 | `417ea500afa5`  |
| 2932   | Layout 1 | `417ea500afa5`  |
| 2923   | Layout 1 | `417ea500afa5`  |
| 2919   | Layout 1 | `417ea500afa5`  |
| 2907   | Layout 1 | `417ea500afa5`  |
| 2900   | Layout 1 | `417ea500afa5`  |
| 2891   | Layout 1 | `417ea500afa5`  |
| 2882   | Layout 1 | `417ea500afa5`  |
| 2872   | Layout 1 | `417ea500afa5`  |
| 2863   | Layout 1 | `417ea500afa5`  |
| 2855   | Layout 1 | `417ea500afa5`  |
| 2849   | Layout 1 | `417ea500afa5`  |
| 2844   | Layout 1 | `417ea500afa5`  |
| 2834   | Layout 1 | `417ea500afa5`  |
| 2825   | Layout 1 | `417ea500afa5`  |
| 2819   | Layout 1 | `417ea500afa5`  |
| 2811   | Layout 1 | `417ea500afa5`  |
| 2803   | Layout 1 | `417ea500afa5`  |
| 2794   | Layout 1 | `417ea500afa5`  |
| 2783   | Layout 1 | `417ea500afa5`  |
| 2774   | Layout 1 | `417ea500afa5`  |
| 2765   | Layout 1 | `417ea500afa5`  |
| 2756   | Layout 1 | `417ea500afa5`  |
| 2750   | Layout 1 | `417ea500afa5`  |
| 2743   | Layout 1 | `417ea500afa5`  |
| 2736   | Layout 1 | `417ea500afa5`  |
| 2726   | Layout 1 | `417ea500afa5`  |
| 2717   | Layout 1 | `417ea500afa5`  |
| 2709   | Layout 1 | `417ea500afa5`  |
| 2703   | Layout 1 | `417ea500afa5`  |
| 2695   | Layout 1 | `417ea500afa5`  |
| 2684   | Layout 1 | `417ea500afa5`  |
| 2672   | Layout 1 | `417ea500afa5`  |
| 2665   | Layout 1 | `417ea500afa5`  |
| 2657   | Layout 1 | `417ea500afa5`  |
| 2649   | Layout 1 | `417ea500afa5`  |
| 2644   | Layout 1 | `417ea500afa5`  |
| 2637   | Layout 1 | `417ea500afa5`  |
| 2629   | Layout 1 | `417ea500afa5`  |
| 2619   | Layout 1 | `417ea500afa5`  |
| 2612   | Layout 1 | `417ea500afa5`  |
| 2606   | Layout 1 | `417ea500afa5`  |
| 2602   | Layout 1 | `417ea500afa5`  |
| 2601   | Layout 1 | `417ea500afa5`  |
| 2592   | Layout 1 | `417ea500afa5`  |
| 2583   | Layout 1 | `417ea500afa5`  |
| 2575   | Layout 1 | `417ea500afa5`  |
| 2567   | Layout 1 | `417ea500afa5`  |
| 2560   | Layout 1 | `417ea500afa5`  |
| 2553   | Layout 1 | `417ea500afa5`  |
| 2545   | Layout 1 | `417ea500afa5`  |
| 2538   | Layout 1 | `417ea500afa5`  |
| 2529   | Layout 1 | `417ea500afa5`  |
| 2519   | Layout 1 | `417ea500afa5`  |
| 2513   | Layout 1 | `417ea500afa5`  |
| 2510   | Layout 1 | `417ea500afa5`  |
| 2507   | Layout 1 | `417ea500afa5`  |
| 2503   | Layout 1 | `417ea500afa5`  |
| 2498   | Layout 1 | `417ea500afa5`  |
| 2492   | Layout 1 | `417ea500afa5`  |
| 2487   | Layout 1 | `417ea500afa5`  |
| 2480   | Layout 1 | `417ea500afa5`  |
| 2474   | Layout 1 | `417ea500afa5`  |
| 2468   | Layout 1 | `417ea500afa5`  |
| 2460   | Layout 1 | `417ea500afa5`  |
| 2453   | Layout 1 | `417ea500afa5`  |
| 2444   | Layout 1 | `417ea500afa5`  |
| 2438   | Layout 1 | `417ea500afa5`  |
| 2434   | Layout 1 | `417ea500afa5`  |
| 2429   | Layout 1 | `417ea500afa5`  |
| 2421   | Layout 1 | `417ea500afa5`  |
| 2414   | Layout 1 | `417ea500afa5`  |
| 2407   | Layout 1 | `417ea500afa5`  |
| 2401   | Layout 1 | `417ea500afa5`  |
| 2397   | Layout 1 | `417ea500afa5`  |
| 2393   | Layout 1 | `417ea500afa5`  |
| 2384   | Layout 1 | `417ea500afa5`  |
| 2378   | Layout 1 | `417ea500afa5`  |
| 2372   | Layout 1 | `417ea500afa5`  |
| 2358   | Layout 1 | `417ea500afa5`  |
| 2352   | Layout 1 | `417ea500afa5`  |
| 2347   | Layout 1 | `417ea500afa5`  |
| 2343   | Layout 1 | `417ea500afa5`  |
| 2335   | Layout 1 | `417ea500afa5`  |
| 2327   | Layout 1 | `417ea500afa5`  |
| 2324   | Layout 1 | `417ea500afa5`  |
| 2319   | Layout 1 | `417ea500afa5`  |
| 2313   | Layout 1 | `417ea500afa5`  |
| 2308   | Layout 1 | `417ea500afa5`  |
| 2302   | Layout 1 | `417ea500afa5`  |
| 2295   | Layout 1 | `417ea500afa5`  |
| 2290   | Layout 1 | `417ea500afa5`  |
| 2284   | Layout 1 | `417ea500afa5`  |
| 2276   | Layout 1 | `417ea500afa5`  |
| 2269   | Layout 1 | `417ea500afa5`  |
| 2259   | Layout 1 | `417ea500afa5`  |
| 2250   | Layout 1 | `417ea500afa5`  |
| 2243   | Layout 1 | `417ea500afa5`  |
| 2235   | Layout 1 | `417ea500afa5`  |
| 2229   | Layout 1 | `417ea500afa5`  |
| 2224   | Layout 1 | `417ea500afa5`  |
| 2218   | Layout 1 | `417ea500afa5`  |
| 2215   | Layout 1 | `417ea500afa5`  |
| 2207   | Layout 1 | `417ea500afa5`  |
| 2203   | Layout 1 | `417ea500afa5`  |
| 2196   | Layout 1 | `417ea500afa5`  |
| 2192   | Layout 1 | `417ea500afa5`  |
| 2189   | Layout 1 | `417ea500afa5`  |
| 2183   | Layout 1 | `417ea500afa5`  |
| 2179   | Layout 1 | `417ea500afa5`  |
| 2171   | Layout 1 | `417ea500afa5`  |
| 2163   | Layout 1 | `417ea500afa5`  |
| 2156   | Layout 1 | `417ea500afa5`  |
| 2151   | Layout 1 | `417ea500afa5`  |
| 2147   | Layout 1 | `417ea500afa5`  |
| 2142   | Layout 1 | `417ea500afa5`  |
| 2138   | Layout 1 | `417ea500afa5`  |
| 2134   | Layout 1 | `417ea500afa5`  |
| 2130   | Layout 1 | `417ea500afa5`  |
| 2122   | Layout 1 | `417ea500afa5`  |
| 2107   | Layout 1 | `417ea500afa5`  |
| 2098   | Layout 1 | `417ea500afa5`  |
| 2089   | Layout 1 | `417ea500afa5`  |
| 2081   | Layout 1 | `417ea500afa5`  |
| 2073   | Layout 1 | `417ea500afa5`  |
| 2067   | Layout 1 | `417ea500afa5`  |
| 2063   | Layout 1 | `417ea500afa5`  |
| 2059   | Layout 1 | `417ea500afa5`  |
| 2052   | Layout 1 | `417ea500afa5`  |
| 2044   | Layout 1 | `417ea500afa5`  |
| 2039   | Layout 1 | `417ea500afa5`  |
| 2032   | Layout 1 | `417ea500afa5`  |
| 2025   | Layout 1 | `417ea500afa5`  |
| 2011   | Layout 1 | `417ea500afa5`  |
| 2005   | Layout 1 | `417ea500afa5`  |
| 2000   | Layout 1 | `417ea500afa5`  |
| 1996   | Layout 1 | `417ea500afa5`  |
| 1991   | Layout 1 | `417ea500afa5`  |
| 1985   | Layout 1 | `417ea500afa5`  |
| 1980   | Layout 1 | `417ea500afa5`  |
| 1969   | Layout 1 | `417ea500afa5`  |
| 1964   | Layout 1 | `417ea500afa5`  |
| 1958   | Layout 1 | `417ea500afa5`  |
| 1950   | Layout 1 | `417ea500afa5`  |
| 1945   | Layout 1 | `417ea500afa5`  |
| 1937   | Layout 1 | `417ea500afa5`  |
| 1933   | Layout 1 | `417ea500afa5`  |
| 1927   | Layout 1 | `417ea500afa5`  |
| 1921   | Layout 1 | `417ea500afa5`  |
| 1914   | Layout 1 | `417ea500afa5`  |
| 1908   | Layout 1 | `417ea500afa5`  |
| 1897   | Layout 1 | `417ea500afa5`  |
| 1892   | Layout 1 | `417ea500afa5`  |
| 1886   | Layout 1 | `417ea500afa5`  |
| 1881   | Layout 1 | `417ea500afa5`  |
| 1871   | Layout 1 | `417ea500afa5`  |
| 1866   | Layout 1 | `417ea500afa5`  |
| 1862   | Layout 1 | `417ea500afa5`  |
| 1854   | Layout 1 | `417ea500afa5`  |
| 1846   | Layout 1 | `417ea500afa5`  |
| 1838   | Layout 1 | `417ea500afa5`  |
| 1832   | Layout 1 | `417ea500afa5`  |
| 1826   | Layout 1 | `417ea500afa5`  |
| 1822   | Layout 1 | `417ea500afa5`  |
| 1818   | Layout 1 | `417ea500afa5`  |
| 1804   | Layout 1 | `417ea500afa5`  |
| 1794   | Layout 1 | `417ea500afa5`  |
| 1790   | Layout 1 | `417ea500afa5`  |
| 1784   | Layout 1 | `417ea500afa5`  |
| 1774   | Layout 1 | `417ea500afa5`  |
| 1771   | Layout 1 | `417ea500afa5`  |
| 1762   | Layout 1 | `417ea500afa5`  |
| 1759   | Layout 1 | `417ea500afa5`  |
| 1754   | Layout 1 | `417ea500afa5`  |
| 1749   | Layout 1 | `417ea500afa5`  |
| 1743   | Layout 1 | `417ea500afa5`  |
| 1737   | Layout 1 | `417ea500afa5`  |
| 1731   | Layout 1 | `417ea500afa5`  |
| 1725   | Layout 1 | `417ea500afa5`  |
| 1717   | Layout 1 | `417ea500afa5`  |
| 1710   | Layout 1 | `417ea500afa5`  |
| 1704   | Layout 1 | `417ea500afa5`  |
| 1698   | Layout 1 | `417ea500afa5`  |
| 1690   | Layout 1 | `417ea500afa5`  |
| 1685   | Layout 1 | `417ea500afa5`  |
| 1680   | Layout 1 | `417ea500afa5`  |
| 1674   | Layout 1 | `417ea500afa5`  |
| 1668   | Layout 1 | `417ea500afa5`  |
| 1659   | Layout 1 | `417ea500afa5`  |
| 1649   | Layout 1 | `417ea500afa5`  |
| 1642   | Layout 1 | `417ea500afa5`  |
| 1636   | Layout 1 | `417ea500afa5`  |
| 1628   | Layout 1 | `417ea500afa5`  |
| 1622   | Layout 1 | `417ea500afa5`  |
| 1614   | Layout 1 | `417ea500afa5`  |
| 1608   | Layout 1 | `417ea500afa5`  |
| 1602   | Layout 1 | `417ea500afa5`  |
| 1598   | Layout 1 | `417ea500afa5`  |
| 1594   | Layout 1 | `417ea500afa5`  |
| 1590   | Layout 1 | `417ea500afa5`  |
| 1587   | Layout 1 | `417ea500afa5`  |
| 1584   | Layout 1 | `417ea500afa5`  |
| 1579   | Layout 1 | `417ea500afa5`  |
| 1572   | Layout 1 | `417ea500afa5`  |
| 1565   | Layout 1 | `417ea500afa5`  |
| 1559   | Layout 1 | `417ea500afa5`  |
| 1554   | Layout 1 | `417ea500afa5`  |
| 1547   | Layout 1 | `417ea500afa5`  |
| 1537   | Layout 1 | `417ea500afa5`  |
| 1529   | Layout 1 | `417ea500afa5`  |
| 1524   | Layout 1 | `417ea500afa5`  |
| 1519   | Layout 1 | `417ea500afa5`  |
| 1509   | Layout 1 | `417ea500afa5`  |
| 1506   | Layout 1 | `417ea500afa5`  |
| 1504   | Layout 1 | `417ea500afa5`  |
| 1500   | Layout 1 | `417ea500afa5`  |
| 1493   | Layout 1 | `417ea500afa5`  |
| 1489   | Layout 1 | `417ea500afa5`  |
| 1485   | Layout 1 | `417ea500afa5`  |
| 1481   | Layout 1 | `417ea500afa5`  |
| 1474   | Layout 1 | `417ea500afa5`  |
| 1466   | Layout 1 | `417ea500afa5`  |
| 1462   | No file  | `417ea500afa5`  |
| 1459   | No file  | `417ea500afa5`  |
| 1453   | No file  | `417ea500afa5`  |
| 1450   | No file  | `417ea500afa5`  |
| 1445   | No file  | `417ea500afa5`  |
| 1439   | No file  | `417ea500afa5`  |
| 1433   | No file  | `417ea500afa5`  |
| 1430   | No file  | `417ea500afa5`  |
| 1426   | No file  | `417ea500afa5`  |
| 1421   | No file  | `417ea500afa5`  |
| 1417   | No file  | `417ea500afa5`  |
| 1416   | No file  | `417ea500afa5`  |
| 1409   | No file  | `417ea500afa5`  |
| 1405   | No file  | `417ea500afa5`  |
| 1401   | No file  | `417ea500afa5`  |
| 1396   | No file  | `417ea500afa5`  |
| 1391   | No file  | `417ea500afa5`  |
| 1390   | No file  | `417ea500afa5`  |
| 1386   | No file  | `417ea500afa5`  |
| 1381   | No file  | `417ea500afa5`  |
| 1379   | No file  | `417ea500afa5`  |
| 1372   | No file  | `417ea500afa5`  |
| 1366   | No file  | `417ea500afa5`  |
| 1364   | No file  | `417ea500afa5`  |
| 1363   | No file  | `417ea500afa5`  |
| 1360   | No file  | `417ea500afa5`  |
| 1358   | No file  | `417ea500afa5`  |
| 1355   | No file  | `417ea500afa5`  |
| 1351   | No file  | `417ea500afa5`  |
| 1348   | No file  | `417ea500afa5`  |
| 1346   | No file  | `417ea500afa5`  |
| 1341   | No file  | `417ea500afa5`  |
| 1340   | No file  | `417ea500afa5`  |
| 1338   | No file  | `417ea500afa5`  |
| 1335   | No file  | `417ea500afa5`  |
| 1333   | No file  | `417ea500afa5`  |
| 1329   | No file  | `417ea500afa5`  |
| 1327   | No file  | `417ea500afa5`  |
| 1324   | No file  | `417ea500afa5`  |
| 1321   | No file  | `417ea500afa5`  |
| 1319   | No file  | `417ea500afa5`  |
| 1318   | No file  | `417ea500afa5`  |
| 1316   | No file  | `417ea500afa5`  |
| 1313   | No file  | `417ea500afa5`  |
| 1311   | No file  | `417ea500afa5`  |
| 1309   | No file  | `417ea500afa5`  |
| 1304   | No file  | `417ea500afa5`  |
| 1292   | No file  | `417ea500afa5`  |
| 1286   | No file  | `417ea500afa5`  |
| 1280   | No file  | `417ea500afa5`  |
| 1276   | No file  | `417ea500afa5`  |
| 1267   | No file  | `417ea500afa5`  |
| 1261   | No file  | `417ea500afa5`  |
| 1256   | No file  | `417ea500afa5`  |
| 1250   | No file  | `417ea500afa5`  |
| 1246   | No file  | `417ea500afa5`  |
| 1239   | No file  | `417ea500afa5`  |
| 1230   | No file  | `417ea500afa5`  |
| 1226   | No file  | `417ea500afa5`  |
| 1220   | No file  | `417ea500afa5`  |
| 1217   | No file  | `417ea500afa5`  |
| 1211   | No file  | `417ea500afa5`  |
| 1210   | No file  | `417ea500afa5`  |
| 1208   | No file  | `417ea500afa5`  |
| 1203   | No file  | `417ea500afa5`  |
| 1197   | No file  | `417ea500afa5`  |
| 1194   | No file  | `417ea500afa5`  |
| 1192   | No file  | `417ea500afa5`  |
| 1187   | No file  | `417ea500afa5`  |
| 1183   | No file  | `417ea500afa5`  |
| 1177   | No file  | `417ea500afa5`  |
| 1173   | No file  | `417ea500afa5`  |
| 1167   | No file  | `417ea500afa5`  |
| 1164   | No file  | `417ea500afa5`  |
| 1156   | No file  | `417ea500afa5`  |
| 1149   | No file  | `417ea500afa5`  |
| 1144   | No file  | `417ea500afa5`  |
| 1137   | No file  | `417ea500afa5`  |
| 1132   | No file  | `417ea500afa5`  |
| 1127   | No file  | `417ea500afa5`  |
| 1122   | No file  | `417ea500afa5`  |
| 1118   | No file  | `417ea500afa5`  |
| 1114   | No file  | `417ea500afa5`  |
| 1109   | No file  | `417ea500afa5`  |
| 1102   | No file  | `417ea500afa5`  |
| 1096   | No file  | `417ea500afa5`  |
| 1088   | No file  | `417ea500afa5`  |
| 1081   | No file  | `417ea500afa5`  |
| 1076   | No file  | `417ea500afa5`  |
| 1069   | No file  | `417ea500afa5`  |
| 1064   | No file  | `417ea500afa5`  |
| 1058   | No file  | `417ea500afa5`  |
| 1051   | No file  | `417ea500afa5`  |
| 1044   | No file  | `417ea500afa5`  |
| 1036   | No file  | `417ea500afa5`  |
| 1026   | No file  | `417ea500afa5`  |
| 1016   | No file  | `417ea500afa5`  |
| 1009   | No file  | `417ea500afa5`  |
| 1005   | No file  | `417ea500afa5`  |
| 1000   | No file  | `417ea500afa5`  |
| 998    | No file  | `417ea500afa5`  |
| 990    | No file  | `417ea500afa5`  |
| 979    | No file  | `417ea500afa5`  |
| 972    | No file  | `417ea500afa5`  |
| 963    | No file  | `417ea500afa5`  |
| 955    | No file  | `417ea500afa5`  |
| 946    | No file  | `417ea500afa5`  |
| 938    | No file  | `417ea500afa5`  |
| 927    | No file  | `417ea500afa5`  |
| 911    | No file  | `417ea500afa5`  |
| 904    | No file  | `417ea500afa5`  |
| 899    | No file  | `417ea500afa5`  |
| 894    | No file  | `417ea500afa5`  |
| 885    | No file  | `417ea500afa5`  |
| 879    | No file  | `417ea500afa5`  |
| 872    | No file  | `417ea500afa5`  |
| 864    | No file  | `417ea500afa5`  |
| 855    | No file  | `417ea500afa5`  |
| 853    | No file  | `417ea500afa5`  |
| 845    | No file  | `417ea500afa5`  |
| 837    | No file  | `417ea500afa5`  |
| 829    | No file  | `417ea500afa5`  |
| 822    | No file  | `417ea500afa5`  |
| 814    | No file  | `417ea500afa5`  |
| 805    | No file  | `417ea500afa5`  |
| 794    | No file  | `417ea500afa5`  |
| 787    | No file  | `417ea500afa5`  |
| 780    | No file  | `417ea500afa5`  |
| 771    | No file  | `417ea500afa5`  |
| 760    | No file  | `417ea500afa5`  |
| 748    | No file  | `417ea500afa5`  |
| 741    | No file  | `417ea500afa5`  |
| 736    | No file  | `417ea500afa5`  |
| 731    | No file  | `417ea500afa5`  |
| 723    | No file  | `417ea500afa5`  |
| 711    | No file  | `417ea500afa5`  |
| 707    | No file  | `417ea500afa5`  |
| 697    | No file  | `417ea500afa5`  |
| 689    | No file  | `417ea500afa5`  |
| 683    | No file  | `417ea500afa5`  |
| 678    | No file  | `417ea500afa5`  |
| 670    | No file  | `417ea500afa5`  |
| 661    | No file  | `417ea500afa5`  |
| 656    | No file  | `417ea500afa5`  |
| 652    | No file  | `417ea500afa5`  |
| 643    | No file  | `417ea500afa5`  |
| 637    | No file  | `417ea500afa5`  |
| 630    | No file  | `417ea500afa5`  |
| 627    | No file  | `417ea500afa5`  |
| 621    | No file  | `417ea500afa5`  |
| 617    | No file  | `417ea500afa5`  |
| 615    | No file  | `417ea500afa5`  |
| 606    | No file  | `417ea500afa5`  |
| 599    | No file  | `417ea500afa5`  |
| 592    | No file  | `417ea500afa5`  |
| 586    | No file  | `417ea500afa5`  |
| 577    | No file  | `417ea500afa5`  |
| 569    | No file  | `417ea500afa5`  |
| 561    | No file  | `417ea500afa5`  |
| 554    | No file  | `417ea500afa5`  |
| 542    | No file  | `417ea500afa5`  |
| 532    | No file  | `417ea500afa5`  |
| 531    | No file  | `417ea500afa5`  |
| 526    | No file  | `417ea500afa5`  |
| 521    | No file  | `417ea500afa5`  |
| 517    | No file  | `417ea500afa5`  |
| 510    | No file  | `417ea500afa5`  |
| 508    | No file  | `417ea500afa5`  |
| 504    | No file  | `417ea500afa5`  |
| 497    | No file  | `417ea500afa5`  |
| 491    | No file  | `417ea500afa5`  |
| 485    | No file  | `417ea500afa5`  |
| 478    | No file  | `417ea500afa5`  |
| 472    | No file  | `417ea500afa5`  |
| 466    | No file  | `417ea500afa5`  |
| 457    | No file  | `417ea500afa5`  |
| 452    | No file  | `417ea500afa5`  |
| 449    | No file  | `417ea500afa5`  |
| 435    | No file  | `417ea500afa5`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                     |
| --------------------- | -------- | ------------------------------------------------------------------------ |
| `menu.bss`            | Optional | Category titles; `menu_id` names its row                                 |
| `stringtable.bss`     | Optional | Hash of the title key in its sheet, for the LOC lookup                   |
| `languagedata_en.loc` | Optional | Title text, LOC type 37 (`str_id1` = key hash, `str_id2` = sheet)        |

All multi-byte values are little-endian.

## Layout 1

### File Layout

Groups of entries instead of fixed rows, then the shared PABR string table
(`_common/pabr_strings.py`).

| Offset              | Type               | Field        | Notes                                                            |
| ------------------- | ------------------ | ------------ | ---------------------------------------------------------------- |
| `+0x00`             | char[4]            | magic        | ASCII `PABR`                                                     |
| `+0x04`             | u32                | group_count  | Number of groups; 12 on client 3458, the same as `menu.bss` rows |
| `+0x08`             | Group[group_count] | groups       | See Group                                                        |
| `groups+0x00`       | String Table       | string_table | See String Table                                                 |
| `string_table+0x00` | u32                | table_start  | Offset of the string table, where the groups end                 |
| `string_table+0x04` | u32                | zero         | Always 0                                                         |

The groups follow the `menu.bss` categories from Information (menu 2) on;
the last group is empty. Recently Used (menu 1) has no group of its own, so
group `i` holds the entries of menu `i + 2`.

### Group (variable: 4 bytes + entries)

| Offset  | Type                    | Field       | Notes                         |
| ------- | ----------------------- | ----------- | ----------------------------- |
| `+0x00` | u32                     | entry_count | Number of entries that follow |
| `+0x04` | Menu Entry[entry_count] | entries     | See Menu Entry                |

### Menu Entry (49 bytes)

Fields are unaligned.

| Offset  | Type | Field       | Notes                                                                 |
| ------- | ---- | ----------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | entry_id    | Unique; 155 values on client 3458, not in group order                 |
| `+0x04` | u32  | menu_id     | The `menu.bss` category                                               |
| `+0x08` | u32  | position    | Position in the category, from 1                                      |
| `+0x0C` | u8   | tag         | Badge of the entry, see Tags |
| `+0x0D` | i64  | date        | When the badge ends, in seconds. `0` where `tag` is `0`, see Tags     |
| `+0x15` | u32  | icon_ref    | String table index of the sprite sheet, relative to `ui_texture/`     |
| `+0x19` | u32  | icon_x1     | Left edge of the icon region in the sheet, in pixels                  |
| `+0x1D` | u32  | icon_y1     | Top edge                                                              |
| `+0x21` | u32  | icon_x2     | Right edge; 151 of 155 regions are 55 x 55                            |
| `+0x25` | u32  | icon_y2     | Bottom edge                                                           |
| `+0x29` | u32  | sheet_ref   | String table index of the title key's sheet (`GAME` or `RESOURCE`)   |
| `+0x2D` | u32  | key_ref     | String table index of the title key (`LUA_MENU_REMAKE_MENU_HELP`)    |

### String Table (variable: 4 bytes + strings)

159 strings on client 3458: the two sprite sheets of `menu.bss`, the sheet
names `GAME` (91 entries) and `RESOURCE` (64), and one title key per entry.

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | 159 on client 3458  |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries |

## Tags

`tag` picks the badge the menu draws on the entry. The names come from the
developer workbook of client 1784 and the values the Lua compares
(`__eSubMenuTagType_*` in
[`panel_widget_menu_remake_3.luac`](../lua/panel_widget_menu_remake_3_luac.md)):

| Value | Badge  |
| ----- | ------ |
| 0     | None   |
| 1     | New    |
| 2     | Hot    |
| 3     | Event  |
| 4     | Update |

`date` is the end of the period the badge shows, in Unix seconds. A tag and a
date always come together on clients 1466 to 3561. On client 3458 the Guild
entry has tag `4` until 2026-08-26 06:00.

Up to client 2932 `date` is UTC, nine hours behind the Korean time of the
source sheet. From client 2935 on it is the Korean time itself, stored as if
it were UTC: all 30 dates that clients 2932 and 2935 share moved by nine hours.
The handler shows Korean time for both.

## Field Names

`tag` and `date` are the columns `tag_Overseas` and `date_Overseas` of the
`SubMenu` sheet of the version 1784 server datasheets: `tag` is equal on 120
of 120 rows, and all 9 dates match as Korean time. The sheet has two more
pairs, `tag`/`date` and `tag_Console`/`date_Console`, and the loader picks
one by service (checked in the game code of client 1784).

## Notes

- The groups end exactly where the string table starts, and each group's
  entry count equals the `submenu_count` of its `menu.bss` category.
- 152 of the 155 title keys have LOC type 37 text on client 3458 through
  their sheet's `str_id2` (`GAME` = 1, `RESOURCE` = 2).
- Both sprite sheets ship under `ui_texture/combine/icon/`; four regions are
  not 55 x 55 (55 x 57 twice, 55 x 49, 56 x 55).
- The app indexes the icons by entry ID as a sprite kind:
  `IndexKind.SUBMENU_ICON` holds the sheet path and
  `IndexKind.SUBMENU_ICON_REGION` the `(x1, y1, x2, y2)` region, read through
  `icon_path()` and `icon_region()` with `IconKind.SUBMENU`.
