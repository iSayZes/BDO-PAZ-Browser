# `edaniaregioninfo.bss` Format

## Purpose

Holds one row per Edania region, the ten castle domains that guilds hold in Edania (Aetherion to Voidekaia), plus a row for the "no region" value. Each row stores the client's `__eEdaniaRegion` value and its colour in the Edania region map (`ui_texture/minimap/area/edaniaregionmap.bmp`), twice; for the five castles with a region of their own the colour equals that region's `regioninfo.bss` `color`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records | Row bytes |
| ------ | -------------- | ---------------------- | ----- | ------- | --------- |
| 1      | 3002 and later | `edaniaregioninfo.bss` | 119   | 11 Row  | 9         |

| Layout | File                   | Known          | Unknown    |
| ------ | ---------------------- | -------------- | ---------- |
| 1      | `edaniaregioninfo.bss` | 119 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `1758f4705338`  |
| 3561   | Layout 1 | `1758f4705338`  |
| 3537   | Layout 1 | `1758f4705338`  |
| 3483   | Layout 1 | `1758f4705338`  |
| 3482   | Layout 1 | `1758f4705338`  |
| 3474   | Layout 1 | `1758f4705338`  |
| 3473   | Layout 1 | `1758f4705338`  |
| 3464   | Layout 1 | `1758f4705338`  |
| 3458   | Layout 1 | `1758f4705338`  |
| 3454   | Layout 1 | `1758f4705338`  |
| 3444   | Layout 1 | `1758f4705338`  |
| 3435   | Layout 1 | `1758f4705338`  |
| 3426   | Layout 1 | `1758f4705338`  |
| 3418   | Layout 1 | `1758f4705338`  |
| 3412   | Layout 1 | `1758f4705338`  |
| 3402   | Layout 1 | `1758f4705338`  |
| 3396   | Layout 1 | `1758f4705338`  |
| 3387   | Layout 1 | `1758f4705338`  |
| 3381   | Layout 1 | `1758f4705338`  |
| 3373   | Layout 1 | `1758f4705338`  |
| 3364   | Layout 1 | `1758f4705338`  |
| 3356   | Layout 1 | `1758f4705338`  |
| 3349   | Layout 1 | `1758f4705338`  |
| 3342   | Layout 1 | `1758f4705338`  |
| 3335   | Layout 1 | `1758f4705338`  |
| 3326   | Layout 1 | `1758f4705338`  |
| 3321   | Layout 1 | `1758f4705338`  |
| 3314   | Layout 1 | `1758f4705338`  |
| 3303   | Layout 1 | `1758f4705338`  |
| 3302   | Layout 1 | `1758f4705338`  |
| 3293   | Layout 1 | `1758f4705338`  |
| 3283   | Layout 1 | `1758f4705338`  |
| 3275   | Layout 1 | `1758f4705338`  |
| 3267   | Layout 1 | `1758f4705338`  |
| 3258   | Layout 1 | `1758f4705338`  |
| 3251   | Layout 1 | `1758f4705338`  |
| 3242   | Layout 1 | `1758f4705338`  |
| 3235   | Layout 1 | `1758f4705338`  |
| 3229   | Layout 1 | `1758f4705338`  |
| 3212   | Layout 1 | `1758f4705338`  |
| 3203   | Layout 1 | `1758f4705338`  |
| 3193   | Layout 1 | `1758f4705338`  |
| 3186   | Layout 1 | `1758f4705338`  |
| 3177   | Layout 1 | `1758f4705338`  |
| 3169   | Layout 1 | `1758f4705338`  |
| 3158   | Layout 1 | `1758f4705338`  |
| 3151   | Layout 1 | `1758f4705338`  |
| 3144   | Layout 1 | `1758f4705338`  |
| 3133   | Layout 1 | `1758f4705338`  |
| 3125   | Layout 1 | `1758f4705338`  |
| 3118   | Layout 1 | `1758f4705338`  |
| 3111   | Layout 1 | `1758f4705338`  |
| 3103   | Layout 1 | `1758f4705338`  |
| 3095   | Layout 1 | `1758f4705338`  |
| 3086   | Layout 1 | `1758f4705338`  |
| 3072   | Layout 1 | `1758f4705338`  |
| 3062   | Layout 1 | `1758f4705338`  |
| 3052   | Layout 1 | `1758f4705338`  |
| 3045   | Layout 1 | `1758f4705338`  |
| 3037   | Layout 1 | `1758f4705338`  |
| 3030   | Layout 1 | `1758f4705338`  |
| 3021   | Layout 1 | `1758f4705338`  |
| 3012   | Layout 1 | `1758f4705338`  |
| 3002   | Layout 1 | `1758f4705338`  |
| 2995   | No file  | `1758f4705338`  |
| 2987   | No file  | `1758f4705338`  |
| 2978   | No file  | `1758f4705338`  |
| 2970   | No file  | `1758f4705338`  |
| 2959   | No file  | `1758f4705338`  |
| 2951   | No file  | `1758f4705338`  |
| 2942   | No file  | `1758f4705338`  |
| 2935   | No file  | `1758f4705338`  |
| 2932   | No file  | `1758f4705338`  |
| 2923   | No file  | `1758f4705338`  |
| 2919   | No file  | `1758f4705338`  |
| 2907   | No file  | `1758f4705338`  |
| 2900   | No file  | `1758f4705338`  |
| 2891   | No file  | `1758f4705338`  |
| 2882   | No file  | `1758f4705338`  |
| 2872   | No file  | `1758f4705338`  |
| 2863   | No file  | `1758f4705338`  |
| 2855   | No file  | `1758f4705338`  |
| 2849   | No file  | `1758f4705338`  |
| 2844   | No file  | `1758f4705338`  |
| 2834   | No file  | `1758f4705338`  |
| 2825   | No file  | `1758f4705338`  |
| 2819   | No file  | `1758f4705338`  |
| 2811   | No file  | `1758f4705338`  |
| 2803   | No file  | `1758f4705338`  |
| 2794   | No file  | `1758f4705338`  |
| 2783   | No file  | `1758f4705338`  |
| 2774   | No file  | `1758f4705338`  |
| 2765   | No file  | `1758f4705338`  |
| 2756   | No file  | `1758f4705338`  |
| 2750   | No file  | `1758f4705338`  |
| 2743   | No file  | `1758f4705338`  |
| 2736   | No file  | `1758f4705338`  |
| 2726   | No file  | `1758f4705338`  |
| 2717   | No file  | `1758f4705338`  |
| 2709   | No file  | `1758f4705338`  |
| 2703   | No file  | `1758f4705338`  |
| 2695   | No file  | `1758f4705338`  |
| 2684   | No file  | `1758f4705338`  |
| 2672   | No file  | `1758f4705338`  |
| 2665   | No file  | `1758f4705338`  |
| 2657   | No file  | `1758f4705338`  |
| 2649   | No file  | `1758f4705338`  |
| 2644   | No file  | `1758f4705338`  |
| 2637   | No file  | `1758f4705338`  |
| 2629   | No file  | `1758f4705338`  |
| 2619   | No file  | `1758f4705338`  |
| 2612   | No file  | `1758f4705338`  |
| 2606   | No file  | `1758f4705338`  |
| 2602   | No file  | `1758f4705338`  |
| 2601   | No file  | `1758f4705338`  |
| 2592   | No file  | `1758f4705338`  |
| 2583   | No file  | `1758f4705338`  |
| 2575   | No file  | `1758f4705338`  |
| 2567   | No file  | `1758f4705338`  |
| 2560   | No file  | `1758f4705338`  |
| 2553   | No file  | `1758f4705338`  |
| 2545   | No file  | `1758f4705338`  |
| 2538   | No file  | `1758f4705338`  |
| 2529   | No file  | `1758f4705338`  |
| 2519   | No file  | `1758f4705338`  |
| 2513   | No file  | `1758f4705338`  |
| 2510   | No file  | `1758f4705338`  |
| 2507   | No file  | `1758f4705338`  |
| 2503   | No file  | `1758f4705338`  |
| 2498   | No file  | `1758f4705338`  |
| 2492   | No file  | `1758f4705338`  |
| 2487   | No file  | `1758f4705338`  |
| 2480   | No file  | `1758f4705338`  |
| 2474   | No file  | `1758f4705338`  |
| 2468   | No file  | `1758f4705338`  |
| 2460   | No file  | `1758f4705338`  |
| 2453   | No file  | `1758f4705338`  |
| 2444   | No file  | `1758f4705338`  |
| 2438   | No file  | `1758f4705338`  |
| 2434   | No file  | `1758f4705338`  |
| 2429   | No file  | `1758f4705338`  |
| 2421   | No file  | `1758f4705338`  |
| 2414   | No file  | `1758f4705338`  |
| 2407   | No file  | `1758f4705338`  |
| 2401   | No file  | `1758f4705338`  |
| 2397   | No file  | `1758f4705338`  |
| 2393   | No file  | `1758f4705338`  |
| 2384   | No file  | `1758f4705338`  |
| 2378   | No file  | `1758f4705338`  |
| 2372   | No file  | `1758f4705338`  |
| 2358   | No file  | `1758f4705338`  |
| 2352   | No file  | `1758f4705338`  |
| 2347   | No file  | `1758f4705338`  |
| 2343   | No file  | `1758f4705338`  |
| 2335   | No file  | `1758f4705338`  |
| 2327   | No file  | `1758f4705338`  |
| 2324   | No file  | `1758f4705338`  |
| 2319   | No file  | `1758f4705338`  |
| 2313   | No file  | `1758f4705338`  |
| 2308   | No file  | `1758f4705338`  |
| 2302   | No file  | `1758f4705338`  |
| 2295   | No file  | `1758f4705338`  |
| 2290   | No file  | `1758f4705338`  |
| 2284   | No file  | `1758f4705338`  |
| 2276   | No file  | `1758f4705338`  |
| 2269   | No file  | `1758f4705338`  |
| 2259   | No file  | `1758f4705338`  |
| 2250   | No file  | `1758f4705338`  |
| 2243   | No file  | `1758f4705338`  |
| 2235   | No file  | `1758f4705338`  |
| 2229   | No file  | `1758f4705338`  |
| 2224   | No file  | `1758f4705338`  |
| 2218   | No file  | `1758f4705338`  |
| 2215   | No file  | `1758f4705338`  |
| 2207   | No file  | `1758f4705338`  |
| 2203   | No file  | `1758f4705338`  |
| 2196   | No file  | `1758f4705338`  |
| 2192   | No file  | `1758f4705338`  |
| 2189   | No file  | `1758f4705338`  |
| 2183   | No file  | `1758f4705338`  |
| 2179   | No file  | `1758f4705338`  |
| 2171   | No file  | `1758f4705338`  |
| 2163   | No file  | `1758f4705338`  |
| 2156   | No file  | `1758f4705338`  |
| 2151   | No file  | `1758f4705338`  |
| 2147   | No file  | `1758f4705338`  |
| 2142   | No file  | `1758f4705338`  |
| 2138   | No file  | `1758f4705338`  |
| 2134   | No file  | `1758f4705338`  |
| 2130   | No file  | `1758f4705338`  |
| 2122   | No file  | `1758f4705338`  |
| 2107   | No file  | `1758f4705338`  |
| 2098   | No file  | `1758f4705338`  |
| 2089   | No file  | `1758f4705338`  |
| 2081   | No file  | `1758f4705338`  |
| 2073   | No file  | `1758f4705338`  |
| 2067   | No file  | `1758f4705338`  |
| 2063   | No file  | `1758f4705338`  |
| 2059   | No file  | `1758f4705338`  |
| 2052   | No file  | `1758f4705338`  |
| 2044   | No file  | `1758f4705338`  |
| 2039   | No file  | `1758f4705338`  |
| 2032   | No file  | `1758f4705338`  |
| 2025   | No file  | `1758f4705338`  |
| 2011   | No file  | `1758f4705338`  |
| 2005   | No file  | `1758f4705338`  |
| 2000   | No file  | `1758f4705338`  |
| 1996   | No file  | `1758f4705338`  |
| 1991   | No file  | `1758f4705338`  |
| 1985   | No file  | `1758f4705338`  |
| 1980   | No file  | `1758f4705338`  |
| 1969   | No file  | `1758f4705338`  |
| 1964   | No file  | `1758f4705338`  |
| 1958   | No file  | `1758f4705338`  |
| 1950   | No file  | `1758f4705338`  |
| 1945   | No file  | `1758f4705338`  |
| 1937   | No file  | `1758f4705338`  |
| 1933   | No file  | `1758f4705338`  |
| 1927   | No file  | `1758f4705338`  |
| 1921   | No file  | `1758f4705338`  |
| 1914   | No file  | `1758f4705338`  |
| 1908   | No file  | `1758f4705338`  |
| 1897   | No file  | `1758f4705338`  |
| 1892   | No file  | `1758f4705338`  |
| 1886   | No file  | `1758f4705338`  |
| 1881   | No file  | `1758f4705338`  |
| 1871   | No file  | `1758f4705338`  |
| 1866   | No file  | `1758f4705338`  |
| 1862   | No file  | `1758f4705338`  |
| 1854   | No file  | `1758f4705338`  |
| 1846   | No file  | `1758f4705338`  |
| 1838   | No file  | `1758f4705338`  |
| 1832   | No file  | `1758f4705338`  |
| 1826   | No file  | `1758f4705338`  |
| 1822   | No file  | `1758f4705338`  |
| 1818   | No file  | `1758f4705338`  |
| 1804   | No file  | `1758f4705338`  |
| 1794   | No file  | `1758f4705338`  |
| 1790   | No file  | `1758f4705338`  |
| 1784   | No file  | `1758f4705338`  |
| 1774   | No file  | `1758f4705338`  |
| 1771   | No file  | `1758f4705338`  |
| 1762   | No file  | `1758f4705338`  |
| 1759   | No file  | `1758f4705338`  |
| 1754   | No file  | `1758f4705338`  |
| 1749   | No file  | `1758f4705338`  |
| 1743   | No file  | `1758f4705338`  |
| 1737   | No file  | `1758f4705338`  |
| 1731   | No file  | `1758f4705338`  |
| 1725   | No file  | `1758f4705338`  |
| 1717   | No file  | `1758f4705338`  |
| 1710   | No file  | `1758f4705338`  |
| 1704   | No file  | `1758f4705338`  |
| 1698   | No file  | `1758f4705338`  |
| 1690   | No file  | `1758f4705338`  |
| 1685   | No file  | `1758f4705338`  |
| 1680   | No file  | `1758f4705338`  |
| 1674   | No file  | `1758f4705338`  |
| 1668   | No file  | `1758f4705338`  |
| 1659   | No file  | `1758f4705338`  |
| 1649   | No file  | `1758f4705338`  |
| 1642   | No file  | `1758f4705338`  |
| 1636   | No file  | `1758f4705338`  |
| 1628   | No file  | `1758f4705338`  |
| 1622   | No file  | `1758f4705338`  |
| 1614   | No file  | `1758f4705338`  |
| 1608   | No file  | `1758f4705338`  |
| 1602   | No file  | `1758f4705338`  |
| 1598   | No file  | `1758f4705338`  |
| 1594   | No file  | `1758f4705338`  |
| 1590   | No file  | `1758f4705338`  |
| 1587   | No file  | `1758f4705338`  |
| 1584   | No file  | `1758f4705338`  |
| 1579   | No file  | `1758f4705338`  |
| 1572   | No file  | `1758f4705338`  |
| 1565   | No file  | `1758f4705338`  |
| 1559   | No file  | `1758f4705338`  |
| 1554   | No file  | `1758f4705338`  |
| 1547   | No file  | `1758f4705338`  |
| 1537   | No file  | `1758f4705338`  |
| 1529   | No file  | `1758f4705338`  |
| 1524   | No file  | `1758f4705338`  |
| 1519   | No file  | `1758f4705338`  |
| 1509   | No file  | `1758f4705338`  |
| 1506   | No file  | `1758f4705338`  |
| 1504   | No file  | `1758f4705338`  |
| 1500   | No file  | `1758f4705338`  |
| 1493   | No file  | `1758f4705338`  |
| 1489   | No file  | `1758f4705338`  |
| 1485   | No file  | `1758f4705338`  |
| 1481   | No file  | `1758f4705338`  |
| 1474   | No file  | `1758f4705338`  |
| 1466   | No file  | `1758f4705338`  |
| 1462   | No file  | `1758f4705338`  |
| 1459   | No file  | `1758f4705338`  |
| 1453   | No file  | `1758f4705338`  |
| 1450   | No file  | `1758f4705338`  |
| 1445   | No file  | `1758f4705338`  |
| 1439   | No file  | `1758f4705338`  |
| 1433   | No file  | `1758f4705338`  |
| 1430   | No file  | `1758f4705338`  |
| 1426   | No file  | `1758f4705338`  |
| 1421   | No file  | `1758f4705338`  |
| 1417   | No file  | `1758f4705338`  |
| 1416   | No file  | `1758f4705338`  |
| 1409   | No file  | `1758f4705338`  |
| 1405   | No file  | `1758f4705338`  |
| 1401   | No file  | `1758f4705338`  |
| 1396   | No file  | `1758f4705338`  |
| 1391   | No file  | `1758f4705338`  |
| 1390   | No file  | `1758f4705338`  |
| 1386   | No file  | `1758f4705338`  |
| 1381   | No file  | `1758f4705338`  |
| 1379   | No file  | `1758f4705338`  |
| 1372   | No file  | `1758f4705338`  |
| 1366   | No file  | `1758f4705338`  |
| 1364   | No file  | `1758f4705338`  |
| 1363   | No file  | `1758f4705338`  |
| 1360   | No file  | `1758f4705338`  |
| 1358   | No file  | `1758f4705338`  |
| 1355   | No file  | `1758f4705338`  |
| 1351   | No file  | `1758f4705338`  |
| 1348   | No file  | `1758f4705338`  |
| 1346   | No file  | `1758f4705338`  |
| 1341   | No file  | `1758f4705338`  |
| 1340   | No file  | `1758f4705338`  |
| 1338   | No file  | `1758f4705338`  |
| 1335   | No file  | `1758f4705338`  |
| 1333   | No file  | `1758f4705338`  |
| 1329   | No file  | `1758f4705338`  |
| 1327   | No file  | `1758f4705338`  |
| 1324   | No file  | `1758f4705338`  |
| 1321   | No file  | `1758f4705338`  |
| 1319   | No file  | `1758f4705338`  |
| 1318   | No file  | `1758f4705338`  |
| 1316   | No file  | `1758f4705338`  |
| 1313   | No file  | `1758f4705338`  |
| 1311   | No file  | `1758f4705338`  |
| 1309   | No file  | `1758f4705338`  |
| 1304   | No file  | `1758f4705338`  |
| 1292   | No file  | `1758f4705338`  |
| 1286   | No file  | `1758f4705338`  |
| 1280   | No file  | `1758f4705338`  |
| 1276   | No file  | `1758f4705338`  |
| 1267   | No file  | `1758f4705338`  |
| 1261   | No file  | `1758f4705338`  |
| 1256   | No file  | `1758f4705338`  |
| 1250   | No file  | `1758f4705338`  |
| 1246   | No file  | `1758f4705338`  |
| 1239   | No file  | `1758f4705338`  |
| 1230   | No file  | `1758f4705338`  |
| 1226   | No file  | `1758f4705338`  |
| 1220   | No file  | `1758f4705338`  |
| 1217   | No file  | `1758f4705338`  |
| 1211   | No file  | `1758f4705338`  |
| 1210   | No file  | `1758f4705338`  |
| 1208   | No file  | `1758f4705338`  |
| 1203   | No file  | `1758f4705338`  |
| 1197   | No file  | `1758f4705338`  |
| 1194   | No file  | `1758f4705338`  |
| 1192   | No file  | `1758f4705338`  |
| 1187   | No file  | `1758f4705338`  |
| 1183   | No file  | `1758f4705338`  |
| 1177   | No file  | `1758f4705338`  |
| 1173   | No file  | `1758f4705338`  |
| 1167   | No file  | `1758f4705338`  |
| 1164   | No file  | `1758f4705338`  |
| 1156   | No file  | `1758f4705338`  |
| 1149   | No file  | `1758f4705338`  |
| 1144   | No file  | `1758f4705338`  |
| 1137   | No file  | `1758f4705338`  |
| 1132   | No file  | `1758f4705338`  |
| 1127   | No file  | `1758f4705338`  |
| 1122   | No file  | `1758f4705338`  |
| 1118   | No file  | `1758f4705338`  |
| 1114   | No file  | `1758f4705338`  |
| 1109   | No file  | `1758f4705338`  |
| 1102   | No file  | `1758f4705338`  |
| 1096   | No file  | `1758f4705338`  |
| 1088   | No file  | `1758f4705338`  |
| 1081   | No file  | `1758f4705338`  |
| 1076   | No file  | `1758f4705338`  |
| 1069   | No file  | `1758f4705338`  |
| 1064   | No file  | `1758f4705338`  |
| 1058   | No file  | `1758f4705338`  |
| 1051   | No file  | `1758f4705338`  |
| 1044   | No file  | `1758f4705338`  |
| 1036   | No file  | `1758f4705338`  |
| 1026   | No file  | `1758f4705338`  |
| 1016   | No file  | `1758f4705338`  |
| 1009   | No file  | `1758f4705338`  |
| 1005   | No file  | `1758f4705338`  |
| 1000   | No file  | `1758f4705338`  |
| 998    | No file  | `1758f4705338`  |
| 990    | No file  | `1758f4705338`  |
| 979    | No file  | `1758f4705338`  |
| 972    | No file  | `1758f4705338`  |
| 963    | No file  | `1758f4705338`  |
| 955    | No file  | `1758f4705338`  |
| 946    | No file  | `1758f4705338`  |
| 938    | No file  | `1758f4705338`  |
| 927    | No file  | `1758f4705338`  |
| 911    | No file  | `1758f4705338`  |
| 904    | No file  | `1758f4705338`  |
| 899    | No file  | `1758f4705338`  |
| 894    | No file  | `1758f4705338`  |
| 885    | No file  | `1758f4705338`  |
| 879    | No file  | `1758f4705338`  |
| 872    | No file  | `1758f4705338`  |
| 864    | No file  | `1758f4705338`  |
| 855    | No file  | `1758f4705338`  |
| 853    | No file  | `1758f4705338`  |
| 845    | No file  | `1758f4705338`  |
| 837    | No file  | `1758f4705338`  |
| 829    | No file  | `1758f4705338`  |
| 822    | No file  | `1758f4705338`  |
| 814    | No file  | `1758f4705338`  |
| 805    | No file  | `1758f4705338`  |
| 794    | No file  | `1758f4705338`  |
| 787    | No file  | `1758f4705338`  |
| 780    | No file  | `1758f4705338`  |
| 771    | No file  | `1758f4705338`  |
| 760    | No file  | `1758f4705338`  |
| 748    | No file  | `1758f4705338`  |
| 741    | No file  | `1758f4705338`  |
| 736    | No file  | `1758f4705338`  |
| 731    | No file  | `1758f4705338`  |
| 723    | No file  | `1758f4705338`  |
| 711    | No file  | `1758f4705338`  |
| 707    | No file  | `1758f4705338`  |
| 697    | No file  | `1758f4705338`  |
| 689    | No file  | `1758f4705338`  |
| 683    | No file  | `1758f4705338`  |
| 678    | No file  | `1758f4705338`  |
| 670    | No file  | `1758f4705338`  |
| 661    | No file  | `1758f4705338`  |
| 656    | No file  | `1758f4705338`  |
| 652    | No file  | `1758f4705338`  |
| 643    | No file  | `1758f4705338`  |
| 637    | No file  | `1758f4705338`  |
| 630    | No file  | `1758f4705338`  |
| 627    | No file  | `1758f4705338`  |
| 621    | No file  | `1758f4705338`  |
| 617    | No file  | `1758f4705338`  |
| 615    | No file  | `1758f4705338`  |
| 606    | No file  | `1758f4705338`  |
| 599    | No file  | `1758f4705338`  |
| 592    | No file  | `1758f4705338`  |
| 586    | No file  | `1758f4705338`  |
| 577    | No file  | `1758f4705338`  |
| 569    | No file  | `1758f4705338`  |
| 561    | No file  | `1758f4705338`  |
| 554    | No file  | `1758f4705338`  |
| 542    | No file  | `1758f4705338`  |
| 532    | No file  | `1758f4705338`  |
| 531    | No file  | `1758f4705338`  |
| 526    | No file  | `1758f4705338`  |
| 521    | No file  | `1758f4705338`  |
| 517    | No file  | `1758f4705338`  |
| 510    | No file  | `1758f4705338`  |
| 508    | No file  | `1758f4705338`  |
| 504    | No file  | `1758f4705338`  |
| 497    | No file  | `1758f4705338`  |
| 491    | No file  | `1758f4705338`  |
| 485    | No file  | `1758f4705338`  |
| 478    | No file  | `1758f4705338`  |
| 472    | No file  | `1758f4705338`  |
| 466    | No file  | `1758f4705338`  |
| 457    | No file  | `1758f4705338`  |
| 452    | No file  | `1758f4705338`  |
| 449    | No file  | `1758f4705338`  |
| 435    | No file  | `1758f4705338`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                                                        |
| --------------------- | -------- | ----------------------------------------------------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Castle name text (LOC type 37, keyed by the hash of the GAME sheet key `LUA_EDANIA_SYSTEM_CASTLE_NAME_<n>`) |

All multi-byte values are little-endian unless noted otherwise.

## Layout 1

### File Layout

| Offset              | Type              | Field              | Notes                                                     |
| ------------------- | ----------------- | ------------------ | --------------------------------------------------------- |
| `+0x00`             | char[4]           | magic              | `PABR` (ASCII)                                            |
| `+0x04`             | u32               | record_count       | Observed `11`                                             |
| `+0x08`             | Row[record_count] | records            | See Row; byte-packed                                      |
| `records+0x00`      | String Table      | string_table       | The PABR string table, present but empty                  |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`; equals `8 + 9 × count` |
| `string_table+0x04` | u32               | zero               | Always `0`                                                |

The file is `8 + 9 × 11 + 12 = 119` bytes. The parser rejects a file whose rows do not end exactly at `string_table_start`.

### Row (9 bytes)

| Offset  | Type | Field         | Notes                                                                                                                    |
| ------- | ---- | ------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `+0x00` | u32  | map_color     | Region map colour as `0x00rrggbb`, like the `regioninfo.bss` `color`. See Notes                                          |
| `+0x04` | u32  | map_color_dup | Equals `map_color` on every row. See Field Names                                                                         |
| `+0x08` | u8   | edania_region | `__eEdaniaRegion` value, unique; `0` to `9` for the regions, `10` for `__eEdaniaRegion_Count`. Rows are not in key order |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Enum Values

`edania_region` is the client's `__eEdaniaRegion` enum. The Lua lists the names in this order (`panel_characternametag.luac`, `panel_widget_chatmain_2.luac`, `panel_window_edania_contents_all.luac`) and loops `0` to `Zephyros` for the first Edana group and `Aphrodon` to `Count - 1` for the second (`panel_characterinfo_cashbuff_all_1.luac`). The castle name key is the one the Edania window gives each region.

| Value | Enum name  | Castle name key                    | English castle name |
| ----- | ---------- | ---------------------------------- | ------------------- |
| `0`   | Aetherion  | `LUA_EDANIA_SYSTEM_CASTLE_NAME_1`  | Aetherion Castle    |
| `1`   | Nymphamare | `LUA_EDANIA_SYSTEM_CASTLE_NAME_2`  | Nymphamaré Castle   |
| `2`   | Orbita     | `LUA_EDANIA_SYSTEM_CASTLE_NAME_4`  | Orbita Castle       |
| `3`   | Tenebraum  | `LUA_EDANIA_SYSTEM_CASTLE_NAME_3`  | Tenebraum Castle    |
| `4`   | Zephyros   | `LUA_EDANIA_SYSTEM_CASTLE_NAME_5`  | Zephyros Castle     |
| `5`   | Aphrodon   | `LUA_EDANIA_SYSTEM_CASTLE_NAME_6`  | Aphrodon Temple     |
| `6`   | Hermesia   | `LUA_EDANIA_SYSTEM_CASTLE_NAME_7`  | Hermesia Castle     |
| `7`   | Magaia     | `LUA_EDANIA_SYSTEM_CASTLE_NAME_8`  | Magaia Temple       |
| `8`   | Aresion    | `LUA_EDANIA_SYSTEM_CASTLE_NAME_9`  | Aresion Temple      |
| `9`   | Voidekaia  | `LUA_EDANIA_SYSTEM_CASTLE_NAME_10` | Event Horizon       |
| `10`  | _Count     |                                    | none                |

Orbita and Tenebraum swap key numbers 3 and 4. The file confirms the values of the first five: their `map_color` matches the `regioninfo.bss` `color` of exactly one region each, and that region is the castle of the same name (1581 Aetherion Castle, 1621 Nymphamaré Castle, 1571 Orbita Castle, 1611 Tenebraum Castle, 1596 Zephyros Castle).

## Field Names

The file has the row shape of [`siegeinfo.bss`](siegeinfo_bss.md), where the
colour is there twice because the file stores a map: first the key, then the
record, and the record starts with the same colour. The top byte is `0` on
every row.

## Notes

- The client reads a player's Edania region with `ToClient_GetEdaniaRegion(userNo)` and picks the faction icon on the name tag and in chat from it (`Combine_Etc_EdaniaIcon_Jordain_Normal` for Aetherion ... `Combine_Etc_EdaniaIcon_Hadum_Normal` for Voidekaia). `_Count` is the "no Edania region" answer.
- `regioninfo.bss` has regions named after the second-group castles too (Aphrodon Temple, Hermesia Outer and Inner Castle, Magaia Temple, Aresion Temple), but none of them has the colour stored here, so only the first five rows link to a region.
- `map_color` follows `ui_texture/minimap/area/edaniaregionmap.bmp.rid`, the palette of the Edania region map, which lists exactly these 11 colours on client 3474 (`100d10` first); the same holds for the region maps of three other tables of this row shape ([`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md#field-names) Field Names).
- `blizzardregioninfo.bss` is the other small region-variant table. It does not share this layout (26-byte rows keyed by a region key), so the two files have separate parsers.

## In-Game Checks

### Edania Overlay Colours

Needs zone: Edania

This checks whether the world map overlay draws each Edania domain in its `map_color`, the colour of the domain in the Edania region map.

For the five first-group castles `map_color` equals the `regioninfo.bss` `color` of the castle's region, and `regioninfo.bss` stores that colour blue, green, red (its `R`, `G` and `B` match the server-side `Region_Table` on 895 of 896 regions, client 3464). Read the same way, the rows here are Aetherion `0a1cf5` (blue), Orbita `905037` (brown-red) and Event Horizon (Voidekaia) `770868` (purple).

1. Open the world map over Edania.
2. Switch the Edania area overlay on (`ToClient_ToggleEdaniaArea`).
3. Note the colour of the Aetherion, Orbita and Event Horizon domains.

Expected result: the three domains show those colours. A domain colour that matches no row means the overlay takes its colour from somewhere else.
