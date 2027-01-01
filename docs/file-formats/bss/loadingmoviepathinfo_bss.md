# `loadingmoviepathinfo.bss` Format

## Purpose

The movies and images of special loading screens: per content type a Bink
movie, a web movie and an image. Client 1784 has two rows, the wormhole loop
and the Hadum screen. Client 2011 and later do not ship the file.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records               | Row bytes |
| ------ | -------------- | -------------------------- | ----- | --------------------- | --------- |
| 2      | 1608 and later | `loadingmoviepathinfo.bss` | 138   | 1 Row, 1 String Table | 13        |
| 1      | 1504           | `loadingmoviepathinfo.bss` | 188   | 4 Row                 | 9         |

| Layout | File                       | Known          | Unknown     |
| ------ | -------------------------- | -------------- | ----------- |
| 2      | `loadingmoviepathinfo.bss` | 138 B (100.0%) | 0 B (0.0%)  |
| 1      | `loadingmoviepathinfo.bss` | 172 B (91.5%)  | 16 B (8.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `430c86525aec`  |
| 3561   | No file  | `430c86525aec`  |
| 3537   | No file  | `430c86525aec`  |
| 3483   | No file  | `430c86525aec`  |
| 3482   | No file  | `430c86525aec`  |
| 3474   | No file  | `430c86525aec`  |
| 3473   | No file  | `430c86525aec`  |
| 3464   | No file  | `430c86525aec`  |
| 3458   | No file  | `430c86525aec`  |
| 3454   | No file  | `430c86525aec`  |
| 3444   | No file  | `430c86525aec`  |
| 3435   | No file  | `430c86525aec`  |
| 3426   | No file  | `430c86525aec`  |
| 3418   | No file  | `430c86525aec`  |
| 3412   | No file  | `430c86525aec`  |
| 3402   | No file  | `430c86525aec`  |
| 3396   | No file  | `430c86525aec`  |
| 3387   | No file  | `430c86525aec`  |
| 3381   | No file  | `430c86525aec`  |
| 3373   | No file  | `430c86525aec`  |
| 3364   | No file  | `430c86525aec`  |
| 3356   | No file  | `430c86525aec`  |
| 3349   | No file  | `430c86525aec`  |
| 3342   | No file  | `430c86525aec`  |
| 3335   | No file  | `430c86525aec`  |
| 3326   | No file  | `430c86525aec`  |
| 3321   | No file  | `430c86525aec`  |
| 3314   | No file  | `430c86525aec`  |
| 3303   | No file  | `430c86525aec`  |
| 3302   | No file  | `430c86525aec`  |
| 3293   | No file  | `430c86525aec`  |
| 3283   | No file  | `430c86525aec`  |
| 3275   | No file  | `430c86525aec`  |
| 3267   | No file  | `430c86525aec`  |
| 3258   | No file  | `430c86525aec`  |
| 3251   | No file  | `430c86525aec`  |
| 3242   | No file  | `430c86525aec`  |
| 3235   | No file  | `430c86525aec`  |
| 3229   | No file  | `430c86525aec`  |
| 3212   | No file  | `430c86525aec`  |
| 3203   | No file  | `430c86525aec`  |
| 3193   | No file  | `430c86525aec`  |
| 3186   | No file  | `430c86525aec`  |
| 3177   | No file  | `430c86525aec`  |
| 3169   | No file  | `430c86525aec`  |
| 3158   | No file  | `430c86525aec`  |
| 3151   | No file  | `430c86525aec`  |
| 3144   | No file  | `430c86525aec`  |
| 3133   | No file  | `430c86525aec`  |
| 3125   | No file  | `430c86525aec`  |
| 3118   | No file  | `430c86525aec`  |
| 3111   | No file  | `430c86525aec`  |
| 3103   | No file  | `430c86525aec`  |
| 3095   | No file  | `430c86525aec`  |
| 3086   | No file  | `430c86525aec`  |
| 3072   | No file  | `430c86525aec`  |
| 3062   | No file  | `430c86525aec`  |
| 3052   | No file  | `430c86525aec`  |
| 3045   | No file  | `430c86525aec`  |
| 3037   | No file  | `430c86525aec`  |
| 3030   | No file  | `430c86525aec`  |
| 3021   | No file  | `430c86525aec`  |
| 3012   | No file  | `430c86525aec`  |
| 3002   | No file  | `430c86525aec`  |
| 2995   | No file  | `430c86525aec`  |
| 2987   | No file  | `430c86525aec`  |
| 2978   | No file  | `430c86525aec`  |
| 2970   | No file  | `430c86525aec`  |
| 2959   | No file  | `430c86525aec`  |
| 2951   | No file  | `430c86525aec`  |
| 2942   | No file  | `430c86525aec`  |
| 2935   | No file  | `430c86525aec`  |
| 2932   | No file  | `430c86525aec`  |
| 2923   | No file  | `430c86525aec`  |
| 2919   | No file  | `430c86525aec`  |
| 2907   | No file  | `430c86525aec`  |
| 2900   | No file  | `430c86525aec`  |
| 2891   | No file  | `430c86525aec`  |
| 2882   | No file  | `430c86525aec`  |
| 2872   | No file  | `430c86525aec`  |
| 2863   | No file  | `430c86525aec`  |
| 2855   | No file  | `430c86525aec`  |
| 2849   | No file  | `430c86525aec`  |
| 2844   | No file  | `430c86525aec`  |
| 2834   | No file  | `430c86525aec`  |
| 2825   | No file  | `430c86525aec`  |
| 2819   | No file  | `430c86525aec`  |
| 2811   | No file  | `430c86525aec`  |
| 2803   | No file  | `430c86525aec`  |
| 2794   | No file  | `430c86525aec`  |
| 2783   | No file  | `430c86525aec`  |
| 2774   | No file  | `430c86525aec`  |
| 2765   | No file  | `430c86525aec`  |
| 2756   | No file  | `430c86525aec`  |
| 2750   | No file  | `430c86525aec`  |
| 2743   | No file  | `430c86525aec`  |
| 2736   | No file  | `430c86525aec`  |
| 2726   | No file  | `430c86525aec`  |
| 2717   | No file  | `430c86525aec`  |
| 2709   | No file  | `430c86525aec`  |
| 2703   | No file  | `430c86525aec`  |
| 2695   | No file  | `430c86525aec`  |
| 2684   | No file  | `430c86525aec`  |
| 2672   | No file  | `430c86525aec`  |
| 2665   | No file  | `430c86525aec`  |
| 2657   | No file  | `430c86525aec`  |
| 2649   | No file  | `430c86525aec`  |
| 2644   | No file  | `430c86525aec`  |
| 2637   | No file  | `430c86525aec`  |
| 2629   | No file  | `430c86525aec`  |
| 2619   | No file  | `430c86525aec`  |
| 2612   | No file  | `430c86525aec`  |
| 2606   | No file  | `430c86525aec`  |
| 2602   | No file  | `430c86525aec`  |
| 2601   | No file  | `430c86525aec`  |
| 2592   | No file  | `430c86525aec`  |
| 2583   | No file  | `430c86525aec`  |
| 2575   | No file  | `430c86525aec`  |
| 2567   | No file  | `430c86525aec`  |
| 2560   | No file  | `430c86525aec`  |
| 2553   | No file  | `430c86525aec`  |
| 2545   | No file  | `430c86525aec`  |
| 2538   | No file  | `430c86525aec`  |
| 2529   | No file  | `430c86525aec`  |
| 2519   | No file  | `430c86525aec`  |
| 2513   | No file  | `430c86525aec`  |
| 2510   | No file  | `430c86525aec`  |
| 2507   | No file  | `430c86525aec`  |
| 2503   | No file  | `430c86525aec`  |
| 2498   | No file  | `430c86525aec`  |
| 2492   | No file  | `430c86525aec`  |
| 2487   | No file  | `430c86525aec`  |
| 2480   | No file  | `430c86525aec`  |
| 2474   | No file  | `430c86525aec`  |
| 2468   | No file  | `430c86525aec`  |
| 2460   | No file  | `430c86525aec`  |
| 2453   | No file  | `430c86525aec`  |
| 2444   | No file  | `430c86525aec`  |
| 2438   | No file  | `430c86525aec`  |
| 2434   | No file  | `430c86525aec`  |
| 2429   | No file  | `430c86525aec`  |
| 2421   | No file  | `430c86525aec`  |
| 2414   | No file  | `430c86525aec`  |
| 2407   | No file  | `430c86525aec`  |
| 2401   | No file  | `430c86525aec`  |
| 2397   | No file  | `430c86525aec`  |
| 2393   | No file  | `430c86525aec`  |
| 2384   | No file  | `430c86525aec`  |
| 2378   | No file  | `430c86525aec`  |
| 2372   | No file  | `430c86525aec`  |
| 2358   | No file  | `430c86525aec`  |
| 2352   | No file  | `430c86525aec`  |
| 2347   | No file  | `430c86525aec`  |
| 2343   | No file  | `430c86525aec`  |
| 2335   | No file  | `430c86525aec`  |
| 2327   | No file  | `430c86525aec`  |
| 2324   | No file  | `430c86525aec`  |
| 2319   | No file  | `430c86525aec`  |
| 2313   | No file  | `430c86525aec`  |
| 2308   | No file  | `430c86525aec`  |
| 2302   | No file  | `430c86525aec`  |
| 2295   | No file  | `430c86525aec`  |
| 2290   | No file  | `430c86525aec`  |
| 2284   | No file  | `430c86525aec`  |
| 2276   | No file  | `430c86525aec`  |
| 2269   | No file  | `430c86525aec`  |
| 2259   | No file  | `430c86525aec`  |
| 2250   | No file  | `430c86525aec`  |
| 2243   | No file  | `430c86525aec`  |
| 2235   | No file  | `430c86525aec`  |
| 2229   | No file  | `430c86525aec`  |
| 2224   | No file  | `430c86525aec`  |
| 2218   | No file  | `430c86525aec`  |
| 2215   | No file  | `430c86525aec`  |
| 2207   | No file  | `430c86525aec`  |
| 2203   | No file  | `430c86525aec`  |
| 2196   | No file  | `430c86525aec`  |
| 2192   | No file  | `430c86525aec`  |
| 2189   | No file  | `430c86525aec`  |
| 2183   | No file  | `430c86525aec`  |
| 2179   | No file  | `430c86525aec`  |
| 2171   | No file  | `430c86525aec`  |
| 2163   | No file  | `430c86525aec`  |
| 2156   | No file  | `430c86525aec`  |
| 2151   | No file  | `430c86525aec`  |
| 2147   | No file  | `430c86525aec`  |
| 2142   | No file  | `430c86525aec`  |
| 2138   | No file  | `430c86525aec`  |
| 2134   | No file  | `430c86525aec`  |
| 2130   | No file  | `430c86525aec`  |
| 2122   | No file  | `430c86525aec`  |
| 2107   | No file  | `430c86525aec`  |
| 2098   | No file  | `430c86525aec`  |
| 2089   | No file  | `430c86525aec`  |
| 2081   | No file  | `430c86525aec`  |
| 2073   | No file  | `430c86525aec`  |
| 2067   | No file  | `430c86525aec`  |
| 2063   | No file  | `430c86525aec`  |
| 2059   | No file  | `430c86525aec`  |
| 2052   | No file  | `430c86525aec`  |
| 2044   | No file  | `430c86525aec`  |
| 2039   | No file  | `430c86525aec`  |
| 2032   | No file  | `430c86525aec`  |
| 2025   | No file  | `430c86525aec`  |
| 2011   | No file  | `430c86525aec`  |
| 2005   | Layout 2 | `430c86525aec`  |
| 2000   | Layout 2 | `430c86525aec`  |
| 1996   | Layout 2 | `430c86525aec`  |
| 1991   | Layout 2 | `430c86525aec`  |
| 1985   | Layout 2 | `430c86525aec`  |
| 1980   | Layout 2 | `430c86525aec`  |
| 1969   | Layout 2 | `430c86525aec`  |
| 1964   | Layout 2 | `430c86525aec`  |
| 1958   | Layout 2 | `430c86525aec`  |
| 1950   | Layout 2 | `430c86525aec`  |
| 1945   | Layout 2 | `430c86525aec`  |
| 1937   | Layout 2 | `430c86525aec`  |
| 1933   | Layout 2 | `430c86525aec`  |
| 1927   | Layout 2 | `430c86525aec`  |
| 1921   | Layout 2 | `430c86525aec`  |
| 1914   | Layout 2 | `430c86525aec`  |
| 1908   | Layout 2 | `430c86525aec`  |
| 1897   | Layout 2 | `430c86525aec`  |
| 1892   | Layout 2 | `430c86525aec`  |
| 1886   | Layout 2 | `430c86525aec`  |
| 1881   | Layout 2 | `430c86525aec`  |
| 1871   | Layout 2 | `430c86525aec`  |
| 1866   | Layout 2 | `430c86525aec`  |
| 1862   | Layout 2 | `430c86525aec`  |
| 1854   | Layout 2 | `430c86525aec`  |
| 1846   | Layout 2 | `430c86525aec`  |
| 1838   | Layout 2 | `430c86525aec`  |
| 1832   | Layout 2 | `430c86525aec`  |
| 1826   | Layout 2 | `430c86525aec`  |
| 1822   | Layout 2 | `430c86525aec`  |
| 1818   | Layout 2 | `430c86525aec`  |
| 1804   | Layout 2 | `430c86525aec`  |
| 1794   | Layout 2 | `430c86525aec`  |
| 1790   | Layout 2 | `430c86525aec`  |
| 1784   | Layout 2 | `430c86525aec`  |
| 1774   | Layout 2 | `430c86525aec`  |
| 1771   | Layout 2 | `430c86525aec`  |
| 1762   | Layout 2 | `430c86525aec`  |
| 1759   | Layout 2 | `430c86525aec`  |
| 1754   | Layout 2 | `430c86525aec`  |
| 1749   | Layout 2 | `430c86525aec`  |
| 1743   | Layout 2 | `430c86525aec`  |
| 1737   | Layout 2 | `430c86525aec`  |
| 1731   | Layout 2 | `430c86525aec`  |
| 1725   | Layout 2 | `430c86525aec`  |
| 1717   | Layout 2 | `430c86525aec`  |
| 1710   | Layout 2 | `430c86525aec`  |
| 1704   | Layout 2 | `430c86525aec`  |
| 1698   | Layout 2 | `430c86525aec`  |
| 1690   | Layout 2 | `430c86525aec`  |
| 1685   | Layout 2 | `430c86525aec`  |
| 1680   | Layout 2 | `430c86525aec`  |
| 1674   | Layout 2 | `430c86525aec`  |
| 1668   | Layout 2 | `430c86525aec`  |
| 1659   | Layout 2 | `430c86525aec`  |
| 1649   | Layout 2 | `430c86525aec`  |
| 1642   | Layout 2 | `430c86525aec`  |
| 1636   | Layout 2 | `430c86525aec`  |
| 1628   | Layout 2 | `430c86525aec`  |
| 1622   | Layout 2 | `430c86525aec`  |
| 1614   | Layout 2 | `430c86525aec`  |
| 1608   | Layout 2 | `430c86525aec`  |
| 1602   | No file  | `430c86525aec`  |
| 1598   | No file  | `430c86525aec`  |
| 1594   | No file  | `430c86525aec`  |
| 1590   | No file  | `430c86525aec`  |
| 1587   | No file  | `430c86525aec`  |
| 1584   | No file  | `430c86525aec`  |
| 1579   | No file  | `430c86525aec`  |
| 1572   | No file  | `430c86525aec`  |
| 1565   | No file  | `430c86525aec`  |
| 1559   | No file  | `430c86525aec`  |
| 1554   | No file  | `430c86525aec`  |
| 1547   | No file  | `430c86525aec`  |
| 1537   | No file  | `430c86525aec`  |
| 1529   | No file  | `430c86525aec`  |
| 1524   | No file  | `430c86525aec`  |
| 1519   | No file  | `430c86525aec`  |
| 1509   | No file  | `430c86525aec`  |
| 1506   | No file  | `430c86525aec`  |
| 1504   | Layout 1 | `430c86525aec`  |
| 1500   | No file  | `430c86525aec`  |
| 1493   | No file  | `430c86525aec`  |
| 1489   | No file  | `430c86525aec`  |
| 1485   | No file  | `430c86525aec`  |
| 1481   | No file  | `430c86525aec`  |
| 1474   | No file  | `430c86525aec`  |
| 1466   | No file  | `430c86525aec`  |
| 1462   | No file  | `430c86525aec`  |
| 1459   | No file  | `430c86525aec`  |
| 1453   | No file  | `430c86525aec`  |
| 1450   | No file  | `430c86525aec`  |
| 1445   | No file  | `430c86525aec`  |
| 1439   | No file  | `430c86525aec`  |
| 1433   | No file  | `430c86525aec`  |
| 1430   | No file  | `430c86525aec`  |
| 1426   | No file  | `430c86525aec`  |
| 1421   | No file  | `430c86525aec`  |
| 1417   | No file  | `430c86525aec`  |
| 1416   | No file  | `430c86525aec`  |
| 1409   | No file  | `430c86525aec`  |
| 1405   | No file  | `430c86525aec`  |
| 1401   | No file  | `430c86525aec`  |
| 1396   | No file  | `430c86525aec`  |
| 1391   | No file  | `430c86525aec`  |
| 1390   | No file  | `430c86525aec`  |
| 1386   | No file  | `430c86525aec`  |
| 1381   | No file  | `430c86525aec`  |
| 1379   | No file  | `430c86525aec`  |
| 1372   | No file  | `430c86525aec`  |
| 1366   | No file  | `430c86525aec`  |
| 1364   | No file  | `430c86525aec`  |
| 1363   | No file  | `430c86525aec`  |
| 1360   | No file  | `430c86525aec`  |
| 1358   | No file  | `430c86525aec`  |
| 1355   | No file  | `430c86525aec`  |
| 1351   | No file  | `430c86525aec`  |
| 1348   | No file  | `430c86525aec`  |
| 1346   | No file  | `430c86525aec`  |
| 1341   | No file  | `430c86525aec`  |
| 1340   | No file  | `430c86525aec`  |
| 1338   | No file  | `430c86525aec`  |
| 1335   | No file  | `430c86525aec`  |
| 1333   | No file  | `430c86525aec`  |
| 1329   | No file  | `430c86525aec`  |
| 1327   | No file  | `430c86525aec`  |
| 1324   | No file  | `430c86525aec`  |
| 1321   | No file  | `430c86525aec`  |
| 1319   | No file  | `430c86525aec`  |
| 1318   | No file  | `430c86525aec`  |
| 1316   | No file  | `430c86525aec`  |
| 1313   | No file  | `430c86525aec`  |
| 1311   | No file  | `430c86525aec`  |
| 1309   | No file  | `430c86525aec`  |
| 1304   | No file  | `430c86525aec`  |
| 1292   | No file  | `430c86525aec`  |
| 1286   | No file  | `430c86525aec`  |
| 1280   | No file  | `430c86525aec`  |
| 1276   | No file  | `430c86525aec`  |
| 1267   | No file  | `430c86525aec`  |
| 1261   | No file  | `430c86525aec`  |
| 1256   | No file  | `430c86525aec`  |
| 1250   | No file  | `430c86525aec`  |
| 1246   | No file  | `430c86525aec`  |
| 1239   | No file  | `430c86525aec`  |
| 1230   | No file  | `430c86525aec`  |
| 1226   | No file  | `430c86525aec`  |
| 1220   | No file  | `430c86525aec`  |
| 1217   | No file  | `430c86525aec`  |
| 1211   | No file  | `430c86525aec`  |
| 1210   | No file  | `430c86525aec`  |
| 1208   | No file  | `430c86525aec`  |
| 1203   | No file  | `430c86525aec`  |
| 1197   | No file  | `430c86525aec`  |
| 1194   | No file  | `430c86525aec`  |
| 1192   | No file  | `430c86525aec`  |
| 1187   | No file  | `430c86525aec`  |
| 1183   | No file  | `430c86525aec`  |
| 1177   | No file  | `430c86525aec`  |
| 1173   | No file  | `430c86525aec`  |
| 1167   | No file  | `430c86525aec`  |
| 1164   | No file  | `430c86525aec`  |
| 1156   | No file  | `430c86525aec`  |
| 1149   | No file  | `430c86525aec`  |
| 1144   | No file  | `430c86525aec`  |
| 1137   | No file  | `430c86525aec`  |
| 1132   | No file  | `430c86525aec`  |
| 1127   | No file  | `430c86525aec`  |
| 1122   | No file  | `430c86525aec`  |
| 1118   | No file  | `430c86525aec`  |
| 1114   | No file  | `430c86525aec`  |
| 1109   | No file  | `430c86525aec`  |
| 1102   | No file  | `430c86525aec`  |
| 1096   | No file  | `430c86525aec`  |
| 1088   | No file  | `430c86525aec`  |
| 1081   | No file  | `430c86525aec`  |
| 1076   | No file  | `430c86525aec`  |
| 1069   | No file  | `430c86525aec`  |
| 1064   | No file  | `430c86525aec`  |
| 1058   | No file  | `430c86525aec`  |
| 1051   | No file  | `430c86525aec`  |
| 1044   | No file  | `430c86525aec`  |
| 1036   | No file  | `430c86525aec`  |
| 1026   | No file  | `430c86525aec`  |
| 1016   | No file  | `430c86525aec`  |
| 1009   | No file  | `430c86525aec`  |
| 1005   | No file  | `430c86525aec`  |
| 1000   | No file  | `430c86525aec`  |
| 998    | No file  | `430c86525aec`  |
| 990    | No file  | `430c86525aec`  |
| 979    | No file  | `430c86525aec`  |
| 972    | No file  | `430c86525aec`  |
| 963    | No file  | `430c86525aec`  |
| 955    | No file  | `430c86525aec`  |
| 946    | No file  | `430c86525aec`  |
| 938    | No file  | `430c86525aec`  |
| 927    | No file  | `430c86525aec`  |
| 911    | No file  | `430c86525aec`  |
| 904    | No file  | `430c86525aec`  |
| 899    | No file  | `430c86525aec`  |
| 894    | No file  | `430c86525aec`  |
| 885    | No file  | `430c86525aec`  |
| 879    | No file  | `430c86525aec`  |
| 872    | No file  | `430c86525aec`  |
| 864    | No file  | `430c86525aec`  |
| 855    | No file  | `430c86525aec`  |
| 853    | No file  | `430c86525aec`  |
| 845    | No file  | `430c86525aec`  |
| 837    | No file  | `430c86525aec`  |
| 829    | No file  | `430c86525aec`  |
| 822    | No file  | `430c86525aec`  |
| 814    | No file  | `430c86525aec`  |
| 805    | No file  | `430c86525aec`  |
| 794    | No file  | `430c86525aec`  |
| 787    | No file  | `430c86525aec`  |
| 780    | No file  | `430c86525aec`  |
| 771    | No file  | `430c86525aec`  |
| 760    | No file  | `430c86525aec`  |
| 748    | No file  | `430c86525aec`  |
| 741    | No file  | `430c86525aec`  |
| 736    | No file  | `430c86525aec`  |
| 731    | No file  | `430c86525aec`  |
| 723    | No file  | `430c86525aec`  |
| 711    | No file  | `430c86525aec`  |
| 707    | No file  | `430c86525aec`  |
| 697    | No file  | `430c86525aec`  |
| 689    | No file  | `430c86525aec`  |
| 683    | No file  | `430c86525aec`  |
| 678    | No file  | `430c86525aec`  |
| 670    | No file  | `430c86525aec`  |
| 661    | No file  | `430c86525aec`  |
| 656    | No file  | `430c86525aec`  |
| 652    | No file  | `430c86525aec`  |
| 643    | No file  | `430c86525aec`  |
| 637    | No file  | `430c86525aec`  |
| 630    | No file  | `430c86525aec`  |
| 627    | No file  | `430c86525aec`  |
| 621    | No file  | `430c86525aec`  |
| 617    | No file  | `430c86525aec`  |
| 615    | No file  | `430c86525aec`  |
| 606    | No file  | `430c86525aec`  |
| 599    | No file  | `430c86525aec`  |
| 592    | No file  | `430c86525aec`  |
| 586    | No file  | `430c86525aec`  |
| 577    | No file  | `430c86525aec`  |
| 569    | No file  | `430c86525aec`  |
| 561    | No file  | `430c86525aec`  |
| 554    | No file  | `430c86525aec`  |
| 542    | No file  | `430c86525aec`  |
| 532    | No file  | `430c86525aec`  |
| 531    | No file  | `430c86525aec`  |
| 526    | No file  | `430c86525aec`  |
| 521    | No file  | `430c86525aec`  |
| 517    | No file  | `430c86525aec`  |
| 510    | No file  | `430c86525aec`  |
| 508    | No file  | `430c86525aec`  |
| 504    | No file  | `430c86525aec`  |
| 497    | No file  | `430c86525aec`  |
| 491    | No file  | `430c86525aec`  |
| 485    | No file  | `430c86525aec`  |
| 478    | No file  | `430c86525aec`  |
| 472    | No file  | `430c86525aec`  |
| 466    | No file  | `430c86525aec`  |
| 457    | No file  | `430c86525aec`  |
| 452    | No file  | `430c86525aec`  |
| 449    | No file  | `430c86525aec`  |
| 435    | No file  | `430c86525aec`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type         | Field        | Notes                                          |
| ------------------- | ------------ | ------------ | ---------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                   |
| `+0x04`             | u32          | count        | Number of rows                                |
| `+0x08`             | Row[count]   | rows         | See Row                                        |
| `rows+0x00`         | String Table | string_table | See String Table                               |
| `string_table+0x00` | u32          | table_start  | Offset of the string table, where the rows end |
| `string_table+0x04` | u32          | zero         | Always `0`                                     |

### Row (13 bytes)

| Offset  | Type | Field               | Notes                                                                       |
| ------- | ---- | ------------------- | --------------------------------------------------------------------------- |
| `+0x00` | u8   | movie_contents_type | Row key. `7` is the wormhole movie, `11` the Hadum screen                   |
| `+0x01` | u32  | bink_path_ref       | String table index of the `.bk2` movie (`UI_Movie/Loading/Hadum_Fade2.bk2`) |
| `+0x05` | u32  | web_path_ref        | String table index of the `coui://` `.webm` movie, empty for type `11`      |
| `+0x09` | u32  | image_path_ref      | String table index of the image (`Combine/Loading/Hadum.dds`), empty for type `7` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | UTF-8 or UTF-16 text |

## Layout 1

One string index follows the Bink movie, not two. Only the Row differs from
Layout 2.

### Row (9 bytes)

| Offset  | Type | Field               | Notes                                                       |
| ------- | ---- | ------------------- | ----------------------------------------------------------- |
| `+0x00` | u8   | movie_contents_type | `0`, `6`, `7` and `11`. The wormhole movie is type `6` here |
| `+0x01` | u32  | bink_path_ref       |                                                             |
| `+0x05` | u32  | unknown_str_ref     | String table index, the empty string on all four rows       |

## Field Names

The `LoadingMoviePath` sheet of the version 1784 server datasheets has the
columns `MovieContentsType`, `BinkPath`, `WebPath` and `ImagePath`. Both
rows of the client 1784 file equal it. The sheet's other 14 rows have no
path, and the file leaves them out.

## Rows

| Clients      | Types     | Difference                                                       |
| ------------ | --------- | ---------------------------------------------------------------- |
| 1504         | 0, 6, 7, 11 | Types 0 and 7 play `UI_Movie/O_01.bk2` and `UI_Movie/O_03.bk2` |
| 1608 to 1945 | 7, 11     | 1914 to 1927 have type 7 only                                    |
| 1950 to 1964 | 7, 11     | Type 11 shows `Combine/Loading/Character/Loading_1.dds`          |
| 1969 to 2005 | 7         |                                                                  |

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/scene_tables.py`.

## Open Questions

### Names of the Content Types

The paths name the use of types `7` and `11`. No sheet and no string names
the other types of the enum, and the wormhole movie changed its number
between clients 1504 and 1608.

### The Second String of Layout 1

`unknown_str_ref` is empty on every row of client 1504, so it can be
`web_path_ref` or `image_path_ref`. A client between 1504 and 1608 with a
filled string would tell.
