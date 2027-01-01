# `greatsea.bss` Format

## Purpose

The areas of the Great Ocean map: one row per colour of
`ui_texture/minimap/area/greatseamap.bmp`, with three f32 values, a
magnification, a list of vehicle types, a restricted area state and a
wind impact value. On client 3482 two rows list vehicle types, the same
five ship types of `CppEnums.VehicleType` from `Type_Carrack` to
`Type_SailingBoat`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File           | Bytes | Records | Row bytes               |
| ------ | -------------- | -------------- | ----- | ------- | ----------------------- |
| 1      | 1239 and later | `greatsea.bss` | 5,173 | 139 Row | 37 to 42, 37 on average |

| Layout | File           | Known            | Unknown    |
| ------ | -------------- | ---------------- | ---------- |
| 1      | `greatsea.bss` | 5,173 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `4f6506075437`  |
| 3561   | Layout 1 | `4f6506075437`  |
| 3537   | Layout 1 | `4f6506075437`  |
| 3483   | Layout 1 | `4f6506075437`  |
| 3482   | Layout 1 | `4f6506075437`  |
| 3474   | Layout 1 | `4f6506075437`  |
| 3473   | Layout 1 | `4f6506075437`  |
| 3464   | Layout 1 | `4f6506075437`  |
| 3458   | Layout 1 | `4f6506075437`  |
| 3454   | Layout 1 | `4f6506075437`  |
| 3444   | Layout 1 | `4f6506075437`  |
| 3435   | Layout 1 | `4f6506075437`  |
| 3426   | Layout 1 | `4f6506075437`  |
| 3418   | Layout 1 | `4f6506075437`  |
| 3412   | Layout 1 | `4f6506075437`  |
| 3402   | Layout 1 | `4f6506075437`  |
| 3396   | Layout 1 | `4f6506075437`  |
| 3387   | Layout 1 | `4f6506075437`  |
| 3381   | Layout 1 | `4f6506075437`  |
| 3373   | Layout 1 | `4f6506075437`  |
| 3364   | Layout 1 | `4f6506075437`  |
| 3356   | Layout 1 | `4f6506075437`  |
| 3349   | Layout 1 | `4f6506075437`  |
| 3342   | Layout 1 | `4f6506075437`  |
| 3335   | Layout 1 | `4f6506075437`  |
| 3326   | Layout 1 | `4f6506075437`  |
| 3321   | Layout 1 | `4f6506075437`  |
| 3314   | Layout 1 | `4f6506075437`  |
| 3303   | Layout 1 | `4f6506075437`  |
| 3302   | Layout 1 | `4f6506075437`  |
| 3293   | Layout 1 | `4f6506075437`  |
| 3283   | Layout 1 | `4f6506075437`  |
| 3275   | Layout 1 | `4f6506075437`  |
| 3267   | Layout 1 | `4f6506075437`  |
| 3258   | Layout 1 | `4f6506075437`  |
| 3251   | Layout 1 | `4f6506075437`  |
| 3242   | Layout 1 | `4f6506075437`  |
| 3235   | Layout 1 | `4f6506075437`  |
| 3229   | Layout 1 | `4f6506075437`  |
| 3212   | Layout 1 | `4f6506075437`  |
| 3203   | Layout 1 | `4f6506075437`  |
| 3193   | Layout 1 | `4f6506075437`  |
| 3186   | Layout 1 | `4f6506075437`  |
| 3177   | Layout 1 | `4f6506075437`  |
| 3169   | Layout 1 | `4f6506075437`  |
| 3158   | Layout 1 | `4f6506075437`  |
| 3151   | Layout 1 | `4f6506075437`  |
| 3144   | Layout 1 | `4f6506075437`  |
| 3133   | Layout 1 | `4f6506075437`  |
| 3125   | Layout 1 | `4f6506075437`  |
| 3118   | Layout 1 | `4f6506075437`  |
| 3111   | Layout 1 | `4f6506075437`  |
| 3103   | Layout 1 | `4f6506075437`  |
| 3095   | Layout 1 | `4f6506075437`  |
| 3086   | Layout 1 | `4f6506075437`  |
| 3072   | Layout 1 | `4f6506075437`  |
| 3062   | Layout 1 | `4f6506075437`  |
| 3052   | Layout 1 | `4f6506075437`  |
| 3045   | Layout 1 | `4f6506075437`  |
| 3037   | Layout 1 | `4f6506075437`  |
| 3030   | Layout 1 | `4f6506075437`  |
| 3021   | Layout 1 | `4f6506075437`  |
| 3012   | Layout 1 | `4f6506075437`  |
| 3002   | Layout 1 | `4f6506075437`  |
| 2995   | Layout 1 | `4f6506075437`  |
| 2987   | Layout 1 | `4f6506075437`  |
| 2978   | Layout 1 | `4f6506075437`  |
| 2970   | Layout 1 | `4f6506075437`  |
| 2959   | Layout 1 | `4f6506075437`  |
| 2951   | Layout 1 | `4f6506075437`  |
| 2942   | Layout 1 | `4f6506075437`  |
| 2935   | Layout 1 | `4f6506075437`  |
| 2932   | Layout 1 | `4f6506075437`  |
| 2923   | Layout 1 | `4f6506075437`  |
| 2919   | Layout 1 | `4f6506075437`  |
| 2907   | Layout 1 | `4f6506075437`  |
| 2900   | Layout 1 | `4f6506075437`  |
| 2891   | Layout 1 | `4f6506075437`  |
| 2882   | Layout 1 | `4f6506075437`  |
| 2872   | Layout 1 | `4f6506075437`  |
| 2863   | Layout 1 | `4f6506075437`  |
| 2855   | Layout 1 | `4f6506075437`  |
| 2849   | Layout 1 | `4f6506075437`  |
| 2844   | Layout 1 | `4f6506075437`  |
| 2834   | Layout 1 | `4f6506075437`  |
| 2825   | Layout 1 | `4f6506075437`  |
| 2819   | Layout 1 | `4f6506075437`  |
| 2811   | Layout 1 | `4f6506075437`  |
| 2803   | Layout 1 | `4f6506075437`  |
| 2794   | Layout 1 | `4f6506075437`  |
| 2783   | Layout 1 | `4f6506075437`  |
| 2774   | Layout 1 | `4f6506075437`  |
| 2765   | Layout 1 | `4f6506075437`  |
| 2756   | Layout 1 | `4f6506075437`  |
| 2750   | Layout 1 | `4f6506075437`  |
| 2743   | Layout 1 | `4f6506075437`  |
| 2736   | Layout 1 | `4f6506075437`  |
| 2726   | Layout 1 | `4f6506075437`  |
| 2717   | Layout 1 | `4f6506075437`  |
| 2709   | Layout 1 | `4f6506075437`  |
| 2703   | Layout 1 | `4f6506075437`  |
| 2695   | Layout 1 | `4f6506075437`  |
| 2684   | Layout 1 | `4f6506075437`  |
| 2672   | Layout 1 | `4f6506075437`  |
| 2665   | Layout 1 | `4f6506075437`  |
| 2657   | Layout 1 | `4f6506075437`  |
| 2649   | Layout 1 | `4f6506075437`  |
| 2644   | Layout 1 | `4f6506075437`  |
| 2637   | Layout 1 | `4f6506075437`  |
| 2629   | Layout 1 | `4f6506075437`  |
| 2619   | Layout 1 | `4f6506075437`  |
| 2612   | Layout 1 | `4f6506075437`  |
| 2606   | Layout 1 | `4f6506075437`  |
| 2602   | Layout 1 | `4f6506075437`  |
| 2601   | Layout 1 | `4f6506075437`  |
| 2592   | Layout 1 | `4f6506075437`  |
| 2583   | Layout 1 | `4f6506075437`  |
| 2575   | Layout 1 | `4f6506075437`  |
| 2567   | Layout 1 | `4f6506075437`  |
| 2560   | Layout 1 | `4f6506075437`  |
| 2553   | Layout 1 | `4f6506075437`  |
| 2545   | Layout 1 | `4f6506075437`  |
| 2538   | Layout 1 | `4f6506075437`  |
| 2529   | Layout 1 | `4f6506075437`  |
| 2519   | Layout 1 | `4f6506075437`  |
| 2513   | Layout 1 | `4f6506075437`  |
| 2510   | Layout 1 | `4f6506075437`  |
| 2507   | Layout 1 | `4f6506075437`  |
| 2503   | Layout 1 | `4f6506075437`  |
| 2498   | Layout 1 | `4f6506075437`  |
| 2492   | Layout 1 | `4f6506075437`  |
| 2487   | Layout 1 | `4f6506075437`  |
| 2480   | Layout 1 | `4f6506075437`  |
| 2474   | Layout 1 | `4f6506075437`  |
| 2468   | Layout 1 | `4f6506075437`  |
| 2460   | Layout 1 | `4f6506075437`  |
| 2453   | Layout 1 | `4f6506075437`  |
| 2444   | Layout 1 | `4f6506075437`  |
| 2438   | Layout 1 | `4f6506075437`  |
| 2434   | Layout 1 | `4f6506075437`  |
| 2429   | Layout 1 | `4f6506075437`  |
| 2421   | Layout 1 | `4f6506075437`  |
| 2414   | Layout 1 | `4f6506075437`  |
| 2407   | Layout 1 | `4f6506075437`  |
| 2401   | Layout 1 | `4f6506075437`  |
| 2397   | Layout 1 | `4f6506075437`  |
| 2393   | Layout 1 | `4f6506075437`  |
| 2384   | Layout 1 | `4f6506075437`  |
| 2378   | Layout 1 | `4f6506075437`  |
| 2372   | Layout 1 | `4f6506075437`  |
| 2358   | Layout 1 | `4f6506075437`  |
| 2352   | Layout 1 | `4f6506075437`  |
| 2347   | Layout 1 | `4f6506075437`  |
| 2343   | Layout 1 | `4f6506075437`  |
| 2335   | Layout 1 | `4f6506075437`  |
| 2327   | Layout 1 | `4f6506075437`  |
| 2324   | Layout 1 | `4f6506075437`  |
| 2319   | Layout 1 | `4f6506075437`  |
| 2313   | Layout 1 | `4f6506075437`  |
| 2308   | Layout 1 | `4f6506075437`  |
| 2302   | Layout 1 | `4f6506075437`  |
| 2295   | Layout 1 | `4f6506075437`  |
| 2290   | Layout 1 | `4f6506075437`  |
| 2284   | Layout 1 | `4f6506075437`  |
| 2276   | Layout 1 | `4f6506075437`  |
| 2269   | Layout 1 | `4f6506075437`  |
| 2259   | Layout 1 | `4f6506075437`  |
| 2250   | Layout 1 | `4f6506075437`  |
| 2243   | Layout 1 | `4f6506075437`  |
| 2235   | Layout 1 | `4f6506075437`  |
| 2229   | Layout 1 | `4f6506075437`  |
| 2224   | Layout 1 | `4f6506075437`  |
| 2218   | Layout 1 | `4f6506075437`  |
| 2215   | Layout 1 | `4f6506075437`  |
| 2207   | Layout 1 | `4f6506075437`  |
| 2203   | Layout 1 | `4f6506075437`  |
| 2196   | Layout 1 | `4f6506075437`  |
| 2192   | Layout 1 | `4f6506075437`  |
| 2189   | Layout 1 | `4f6506075437`  |
| 2183   | Layout 1 | `4f6506075437`  |
| 2179   | Layout 1 | `4f6506075437`  |
| 2171   | Layout 1 | `4f6506075437`  |
| 2163   | Layout 1 | `4f6506075437`  |
| 2156   | Layout 1 | `4f6506075437`  |
| 2151   | Layout 1 | `4f6506075437`  |
| 2147   | Layout 1 | `4f6506075437`  |
| 2142   | Layout 1 | `4f6506075437`  |
| 2138   | Layout 1 | `4f6506075437`  |
| 2134   | Layout 1 | `4f6506075437`  |
| 2130   | Layout 1 | `4f6506075437`  |
| 2122   | Layout 1 | `4f6506075437`  |
| 2107   | Layout 1 | `4f6506075437`  |
| 2098   | Layout 1 | `4f6506075437`  |
| 2089   | Layout 1 | `4f6506075437`  |
| 2081   | Layout 1 | `4f6506075437`  |
| 2073   | Layout 1 | `4f6506075437`  |
| 2067   | Layout 1 | `4f6506075437`  |
| 2063   | Layout 1 | `4f6506075437`  |
| 2059   | Layout 1 | `4f6506075437`  |
| 2052   | Layout 1 | `4f6506075437`  |
| 2044   | Layout 1 | `4f6506075437`  |
| 2039   | Layout 1 | `4f6506075437`  |
| 2032   | Layout 1 | `4f6506075437`  |
| 2025   | Layout 1 | `4f6506075437`  |
| 2011   | Layout 1 | `4f6506075437`  |
| 2005   | Layout 1 | `4f6506075437`  |
| 2000   | Layout 1 | `4f6506075437`  |
| 1996   | Layout 1 | `4f6506075437`  |
| 1991   | Layout 1 | `4f6506075437`  |
| 1985   | Layout 1 | `4f6506075437`  |
| 1980   | Layout 1 | `4f6506075437`  |
| 1969   | Layout 1 | `4f6506075437`  |
| 1964   | Layout 1 | `4f6506075437`  |
| 1958   | Layout 1 | `4f6506075437`  |
| 1950   | Layout 1 | `4f6506075437`  |
| 1945   | Layout 1 | `4f6506075437`  |
| 1937   | Layout 1 | `4f6506075437`  |
| 1933   | Layout 1 | `4f6506075437`  |
| 1927   | Layout 1 | `4f6506075437`  |
| 1921   | Layout 1 | `4f6506075437`  |
| 1914   | Layout 1 | `4f6506075437`  |
| 1908   | Layout 1 | `4f6506075437`  |
| 1897   | Layout 1 | `4f6506075437`  |
| 1892   | Layout 1 | `4f6506075437`  |
| 1886   | Layout 1 | `4f6506075437`  |
| 1881   | Layout 1 | `4f6506075437`  |
| 1871   | Layout 1 | `4f6506075437`  |
| 1866   | Layout 1 | `4f6506075437`  |
| 1862   | Layout 1 | `4f6506075437`  |
| 1854   | Layout 1 | `4f6506075437`  |
| 1846   | Layout 1 | `4f6506075437`  |
| 1838   | Layout 1 | `4f6506075437`  |
| 1832   | Layout 1 | `4f6506075437`  |
| 1826   | Layout 1 | `4f6506075437`  |
| 1822   | Layout 1 | `4f6506075437`  |
| 1818   | Layout 1 | `4f6506075437`  |
| 1804   | Layout 1 | `4f6506075437`  |
| 1794   | Layout 1 | `4f6506075437`  |
| 1790   | Layout 1 | `4f6506075437`  |
| 1784   | Layout 1 | `4f6506075437`  |
| 1774   | Layout 1 | `4f6506075437`  |
| 1771   | Layout 1 | `4f6506075437`  |
| 1762   | Layout 1 | `4f6506075437`  |
| 1759   | Layout 1 | `4f6506075437`  |
| 1754   | Layout 1 | `4f6506075437`  |
| 1749   | Layout 1 | `4f6506075437`  |
| 1743   | Layout 1 | `4f6506075437`  |
| 1737   | Layout 1 | `4f6506075437`  |
| 1731   | Layout 1 | `4f6506075437`  |
| 1725   | Layout 1 | `4f6506075437`  |
| 1717   | Layout 1 | `4f6506075437`  |
| 1710   | Layout 1 | `4f6506075437`  |
| 1704   | Layout 1 | `4f6506075437`  |
| 1698   | Layout 1 | `4f6506075437`  |
| 1690   | Layout 1 | `4f6506075437`  |
| 1685   | Layout 1 | `4f6506075437`  |
| 1680   | Layout 1 | `4f6506075437`  |
| 1674   | Layout 1 | `4f6506075437`  |
| 1668   | Layout 1 | `4f6506075437`  |
| 1659   | Layout 1 | `4f6506075437`  |
| 1649   | Layout 1 | `4f6506075437`  |
| 1642   | Layout 1 | `4f6506075437`  |
| 1636   | Layout 1 | `4f6506075437`  |
| 1628   | Layout 1 | `4f6506075437`  |
| 1622   | Layout 1 | `4f6506075437`  |
| 1614   | Layout 1 | `4f6506075437`  |
| 1608   | Layout 1 | `4f6506075437`  |
| 1602   | Layout 1 | `4f6506075437`  |
| 1598   | Layout 1 | `4f6506075437`  |
| 1594   | Layout 1 | `4f6506075437`  |
| 1590   | Layout 1 | `4f6506075437`  |
| 1587   | Layout 1 | `4f6506075437`  |
| 1584   | Layout 1 | `4f6506075437`  |
| 1579   | Layout 1 | `4f6506075437`  |
| 1572   | Layout 1 | `4f6506075437`  |
| 1565   | Layout 1 | `4f6506075437`  |
| 1559   | Layout 1 | `4f6506075437`  |
| 1554   | Layout 1 | `4f6506075437`  |
| 1547   | Layout 1 | `4f6506075437`  |
| 1537   | Layout 1 | `4f6506075437`  |
| 1529   | Layout 1 | `4f6506075437`  |
| 1524   | Layout 1 | `4f6506075437`  |
| 1519   | Layout 1 | `4f6506075437`  |
| 1509   | Layout 1 | `4f6506075437`  |
| 1506   | Layout 1 | `4f6506075437`  |
| 1504   | Layout 1 | `4f6506075437`  |
| 1500   | Layout 1 | `4f6506075437`  |
| 1493   | Layout 1 | `4f6506075437`  |
| 1489   | Layout 1 | `4f6506075437`  |
| 1485   | Layout 1 | `4f6506075437`  |
| 1481   | Layout 1 | `4f6506075437`  |
| 1474   | Layout 1 | `4f6506075437`  |
| 1466   | Layout 1 | `4f6506075437`  |
| 1462   | Layout 1 | `4f6506075437`  |
| 1459   | Layout 1 | `4f6506075437`  |
| 1453   | Layout 1 | `4f6506075437`  |
| 1450   | Layout 1 | `4f6506075437`  |
| 1445   | Layout 1 | `4f6506075437`  |
| 1439   | Layout 1 | `4f6506075437`  |
| 1433   | Layout 1 | `4f6506075437`  |
| 1430   | Layout 1 | `4f6506075437`  |
| 1426   | Layout 1 | `4f6506075437`  |
| 1421   | Layout 1 | `4f6506075437`  |
| 1417   | Layout 1 | `4f6506075437`  |
| 1416   | Layout 1 | `4f6506075437`  |
| 1409   | Layout 1 | `4f6506075437`  |
| 1405   | Layout 1 | `4f6506075437`  |
| 1401   | Layout 1 | `4f6506075437`  |
| 1396   | Layout 1 | `4f6506075437`  |
| 1391   | Layout 1 | `4f6506075437`  |
| 1390   | Layout 1 | `4f6506075437`  |
| 1386   | Layout 1 | `4f6506075437`  |
| 1381   | Layout 1 | `4f6506075437`  |
| 1379   | Layout 1 | `4f6506075437`  |
| 1372   | Layout 1 | `4f6506075437`  |
| 1366   | Layout 1 | `4f6506075437`  |
| 1364   | Layout 1 | `4f6506075437`  |
| 1363   | Layout 1 | `4f6506075437`  |
| 1360   | Layout 1 | `4f6506075437`  |
| 1358   | Layout 1 | `4f6506075437`  |
| 1355   | Layout 1 | `4f6506075437`  |
| 1351   | Layout 1 | `4f6506075437`  |
| 1348   | Layout 1 | `4f6506075437`  |
| 1346   | Layout 1 | `4f6506075437`  |
| 1341   | Layout 1 | `4f6506075437`  |
| 1340   | Layout 1 | `4f6506075437`  |
| 1338   | Layout 1 | `4f6506075437`  |
| 1335   | Layout 1 | `4f6506075437`  |
| 1333   | Layout 1 | `4f6506075437`  |
| 1329   | Layout 1 | `4f6506075437`  |
| 1327   | Layout 1 | `4f6506075437`  |
| 1324   | Layout 1 | `4f6506075437`  |
| 1321   | Layout 1 | `4f6506075437`  |
| 1319   | Layout 1 | `4f6506075437`  |
| 1318   | Layout 1 | `4f6506075437`  |
| 1316   | Layout 1 | `4f6506075437`  |
| 1313   | Layout 1 | `4f6506075437`  |
| 1311   | Layout 1 | `4f6506075437`  |
| 1309   | Layout 1 | `4f6506075437`  |
| 1304   | Layout 1 | `4f6506075437`  |
| 1292   | Layout 1 | `4f6506075437`  |
| 1286   | Layout 1 | `4f6506075437`  |
| 1280   | Layout 1 | `4f6506075437`  |
| 1276   | Layout 1 | `4f6506075437`  |
| 1267   | Layout 1 | `4f6506075437`  |
| 1261   | Layout 1 | `4f6506075437`  |
| 1256   | Layout 1 | `4f6506075437`  |
| 1250   | Layout 1 | `4f6506075437`  |
| 1246   | Layout 1 | `4f6506075437`  |
| 1239   | Layout 1 | `4f6506075437`  |
| 1230   | No file  | `4f6506075437`  |
| 1226   | No file  | `4f6506075437`  |
| 1220   | No file  | `4f6506075437`  |
| 1217   | No file  | `4f6506075437`  |
| 1211   | No file  | `4f6506075437`  |
| 1210   | No file  | `4f6506075437`  |
| 1208   | No file  | `4f6506075437`  |
| 1203   | No file  | `4f6506075437`  |
| 1197   | No file  | `4f6506075437`  |
| 1194   | No file  | `4f6506075437`  |
| 1192   | No file  | `4f6506075437`  |
| 1187   | No file  | `4f6506075437`  |
| 1183   | No file  | `4f6506075437`  |
| 1177   | No file  | `4f6506075437`  |
| 1173   | No file  | `4f6506075437`  |
| 1167   | No file  | `4f6506075437`  |
| 1164   | No file  | `4f6506075437`  |
| 1156   | No file  | `4f6506075437`  |
| 1149   | No file  | `4f6506075437`  |
| 1144   | No file  | `4f6506075437`  |
| 1137   | No file  | `4f6506075437`  |
| 1132   | No file  | `4f6506075437`  |
| 1127   | No file  | `4f6506075437`  |
| 1122   | No file  | `4f6506075437`  |
| 1118   | No file  | `4f6506075437`  |
| 1114   | No file  | `4f6506075437`  |
| 1109   | No file  | `4f6506075437`  |
| 1102   | No file  | `4f6506075437`  |
| 1096   | No file  | `4f6506075437`  |
| 1088   | No file  | `4f6506075437`  |
| 1081   | No file  | `4f6506075437`  |
| 1076   | No file  | `4f6506075437`  |
| 1069   | No file  | `4f6506075437`  |
| 1064   | No file  | `4f6506075437`  |
| 1058   | No file  | `4f6506075437`  |
| 1051   | No file  | `4f6506075437`  |
| 1044   | No file  | `4f6506075437`  |
| 1036   | No file  | `4f6506075437`  |
| 1026   | No file  | `4f6506075437`  |
| 1016   | No file  | `4f6506075437`  |
| 1009   | No file  | `4f6506075437`  |
| 1005   | No file  | `4f6506075437`  |
| 1000   | No file  | `4f6506075437`  |
| 998    | No file  | `4f6506075437`  |
| 990    | No file  | `4f6506075437`  |
| 979    | No file  | `4f6506075437`  |
| 972    | No file  | `4f6506075437`  |
| 963    | No file  | `4f6506075437`  |
| 955    | No file  | `4f6506075437`  |
| 946    | No file  | `4f6506075437`  |
| 938    | No file  | `4f6506075437`  |
| 927    | No file  | `4f6506075437`  |
| 911    | No file  | `4f6506075437`  |
| 904    | No file  | `4f6506075437`  |
| 899    | No file  | `4f6506075437`  |
| 894    | No file  | `4f6506075437`  |
| 885    | No file  | `4f6506075437`  |
| 879    | No file  | `4f6506075437`  |
| 872    | No file  | `4f6506075437`  |
| 864    | No file  | `4f6506075437`  |
| 855    | No file  | `4f6506075437`  |
| 853    | No file  | `4f6506075437`  |
| 845    | No file  | `4f6506075437`  |
| 837    | No file  | `4f6506075437`  |
| 829    | No file  | `4f6506075437`  |
| 822    | No file  | `4f6506075437`  |
| 814    | No file  | `4f6506075437`  |
| 805    | No file  | `4f6506075437`  |
| 794    | No file  | `4f6506075437`  |
| 787    | No file  | `4f6506075437`  |
| 780    | No file  | `4f6506075437`  |
| 771    | No file  | `4f6506075437`  |
| 760    | No file  | `4f6506075437`  |
| 748    | No file  | `4f6506075437`  |
| 741    | No file  | `4f6506075437`  |
| 736    | No file  | `4f6506075437`  |
| 731    | No file  | `4f6506075437`  |
| 723    | No file  | `4f6506075437`  |
| 711    | No file  | `4f6506075437`  |
| 707    | No file  | `4f6506075437`  |
| 697    | No file  | `4f6506075437`  |
| 689    | No file  | `4f6506075437`  |
| 683    | No file  | `4f6506075437`  |
| 678    | No file  | `4f6506075437`  |
| 670    | No file  | `4f6506075437`  |
| 661    | No file  | `4f6506075437`  |
| 656    | No file  | `4f6506075437`  |
| 652    | No file  | `4f6506075437`  |
| 643    | No file  | `4f6506075437`  |
| 637    | No file  | `4f6506075437`  |
| 630    | No file  | `4f6506075437`  |
| 627    | No file  | `4f6506075437`  |
| 621    | No file  | `4f6506075437`  |
| 617    | No file  | `4f6506075437`  |
| 615    | No file  | `4f6506075437`  |
| 606    | No file  | `4f6506075437`  |
| 599    | No file  | `4f6506075437`  |
| 592    | No file  | `4f6506075437`  |
| 586    | No file  | `4f6506075437`  |
| 577    | No file  | `4f6506075437`  |
| 569    | No file  | `4f6506075437`  |
| 561    | No file  | `4f6506075437`  |
| 554    | No file  | `4f6506075437`  |
| 542    | No file  | `4f6506075437`  |
| 532    | No file  | `4f6506075437`  |
| 531    | No file  | `4f6506075437`  |
| 526    | No file  | `4f6506075437`  |
| 521    | No file  | `4f6506075437`  |
| 517    | No file  | `4f6506075437`  |
| 510    | No file  | `4f6506075437`  |
| 508    | No file  | `4f6506075437`  |
| 504    | No file  | `4f6506075437`  |
| 497    | No file  | `4f6506075437`  |
| 491    | No file  | `4f6506075437`  |
| 485    | No file  | `4f6506075437`  |
| 478    | No file  | `4f6506075437`  |
| 472    | No file  | `4f6506075437`  |
| 466    | No file  | `4f6506075437`  |
| 457    | No file  | `4f6506075437`  |
| 452    | No file  | `4f6506075437`  |
| 449    | No file  | `4f6506075437`  |
| 435    | No file  | `4f6506075437`  |

<!-- versions:end -->

## Companion Files

None. The handler names each vehicle type with its `CppEnums.VehicleType`
member name.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 37 bytes + vehicle types)

| Offset               | Type                    | Field                 | Notes                                                                                 |
| -------------------- | ----------------------- | --------------------- | ------------------------------------------------------------------------------------- |
| `+0x00`              | u32                     | map_color             | Great Ocean map colour as `0x00RRGGBB`, unique per row                                |
| `+0x04`              | u32                     | map_color_dup         | Equals `map_color` on every row of every client                                       |
| `+0x08`              | f32                     | x                     | `-6` to `6` on client 3482                                                            |
| `+0x0C`              | f32                     | y                     | `0` to `71` on client 3482                                                            |
| `+0x10`              | f32                     | z                     | `-6` to `6` on client 3482                                                            |
| `+0x14`              | f32                     | magnification         | `1`, `1.25` or `1.7` on client 3482                                                   |
| `+0x18`              | u64                     | vehicle_type_count    | Number of `vehicle_types`; `0` or `5` on client 3482                                  |
| `+0x20`              | u8[vehicle_type_count]  | vehicle_types         | `CppEnums.VehicleType` values; `60, 56, 46, 44, 34` on both rows that have a list     |
| `vehicle_types+0x00` | u8                      | restricted_area_state | `0` on 137 rows, `1` and `2` on the two rows with vehicle types (client 3482)         |
| `vehicle_types+0x01` | u32                     | wind_impact           | Six values from `20000` to `500000` on client 3482                                    |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Field Names

The `GreatSea_Table` sheet of the version 1784 server datasheets has the
columns `R`, `G`, `B`, `X`, `Y`, `Z`, `Magnification`, `VehicleType`,
`RestrictedAreaState` and `WindImpact` and 139 rows. Keyed by colour, all
139 rows of the client 1784 file match the sheet on every column (139 of
139). `VehicleType` holds the list as text, `60,56,46,44,34`. The decompiled
version 1784 server code names the members `GreatSeaStaticStatus x`, `z`,
`magnitude`, `WindImpact` and `State` in its check messages; the field names
follow the sheet columns.

On client 3482 the same 139 colours carry the same values except
`magnification`: seven rows read `1.25` where the sheet and the client
1784 file have `1`.

The client builds the colour from `R`, `G` and `B` alone, so its top byte is
always `0`. It is in the row twice because the file stores a map, the key
first and then the record, and the record starts with its own colour (checked
in the game code of client 1784).

## Vehicle Types

The two rows with a list name the same five ships, in this order
(`global_define_cpp_enum.luac`, client 3482):

| Value | `CppEnums.VehicleType` |
| ----- | ---------------------- |
| 60    | `Type_Carrack`         |
| 56    | `Type_CashPersonalTradeShip` |
| 46    | `Type_PersonTradeShip` |
| 44    | `Type_PersonalBattleShip` |
| 34    | `Type_SailingBoat`     |

## Notes

- `map_color` follows the region map files, as in
  [`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md#field-names):
  on client 3482 `greatseamap.bmp.rid` lists 103 colours, `32 FF 00`
  first, and all 103 are `map_color` values of this file; the other 36
  rows are colours the `.rid` does not list.
- The two rows with vehicle types are `e0bfbf` (`restricted_area_state`
  `2`) and `e0cccc` (`1`), both with `x`, `y` and `z` `0` and the lowest
  `wind_impact`, `20000`.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/greatsea_tables.py`:
  `map_color` as `rrggbb`, the f32 values, the vehicle types with their
  names and the two values after them.

## Open Questions

### What `x`, `y` and `z` Hold

The three f32 values are small (`-6` to `6`, `0` to `71`), far below world
coordinates, and `y` grows where `x` and `z` move away from `0`. They may
be a wind or current vector per area, which `wind_impact` scales; no
client Lua names a getter for them.

### What the Restricted Area States Mean

Only the two rows with vehicle types have a `restricted_area_state`
(`1` and `2`). Whether the list names the ships allowed into the area or
the ones kept out is not in the client data checked.
