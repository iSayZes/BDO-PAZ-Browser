# `alchemystonechange.dbss` Format

## Purpose

The Growth recipes for items that grow into a higher tier: alchemy stones,
Vell's and Khan's Hearts and Behelit's Hearts with Brimming Essence of Aether
at Alchemy Apprentice 1, and Totems of the Sea with a Black Stone at a
Fishing level. A row is the item, its Growth material and count, the life
skill condition as an inline script, and the item it grows into.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes  | Records       | Row bytes |
| ------ | -------------- | ------------------------------- | ------ | ------------- | --------- |
| 2      | 3045 and later | `alchemystonechange.dbss`       | 12,506 | 133 Row       | 94        |
| 2      | 3045 and later | `alchemystonechangeoffset.dbss` | 1,600  | 133 Index Row | 12        |
| 1      | 1346 to 2717   | `alchemystonechange.dbss`       | 13,732 | 176 Row       | 78        |
| 1      | 1346 to 2717   | `alchemystonechangeoffset.dbss` | 2,116  | 176 Index Row | 12        |

| Layout | File                            | Known            | Unknown         |
| ------ | ------------------------------- | ---------------- | --------------- |
| 2      | `alchemystonechange.dbss`       | 8,782 B (70.2%)  | 3,724 B (29.8%) |
| 2      | `alchemystonechangeoffset.dbss` | 1,600 B (100.0%) | 0 B (0.0%)      |
| 1      | `alchemystonechange.dbss`       | 13,028 B (94.9%) | 704 B (5.1%)    |
| 1      | `alchemystonechangeoffset.dbss` | 2,116 B (100.0%) | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `c99510953277`  |
| 3537   | Layout 2             | `c99510953277`  |
| 3483   | Layout 2             | `c99510953277`  |
| 3482   | Layout 2             | `c99510953277`  |
| 3474   | Layout 2             | `c99510953277`  |
| 3473   | Layout 2             | `c99510953277`  |
| 3464   | Layout 2             | `c99510953277`  |
| 3458   | Layout 2             | `c99510953277`  |
| 3454   | Layout 2             | `c99510953277`  |
| 3444   | Layout 2             | `c99510953277`  |
| 3435   | Layout 2             | `c99510953277`  |
| 3426   | Layout 2             | `c99510953277`  |
| 3418   | Layout 2             | `c99510953277`  |
| 3412   | Layout 2             | `c99510953277`  |
| 3402   | Layout 2             | `c99510953277`  |
| 3396   | Layout 2             | `c99510953277`  |
| 3387   | Layout 2             | `c99510953277`  |
| 3381   | Layout 2             | `c99510953277`  |
| 3373   | Layout 2             | `c99510953277`  |
| 3364   | Layout 2             | `c99510953277`  |
| 3356   | Layout 2             | `c99510953277`  |
| 3349   | Layout 2             | `c99510953277`  |
| 3342   | Layout 2             | `c99510953277`  |
| 3335   | Layout 2             | `c99510953277`  |
| 3326   | Layout 2             | `c99510953277`  |
| 3321   | Layout 2             | `c99510953277`  |
| 3314   | Layout 2             | `c99510953277`  |
| 3303   | Layout 2             | `c99510953277`  |
| 3302   | Layout 2             | `c99510953277`  |
| 3293   | Layout 2             | `c99510953277`  |
| 3283   | Layout 2             | `c99510953277`  |
| 3275   | Layout 2             | `c99510953277`  |
| 3267   | Layout 2             | `c99510953277`  |
| 3258   | Layout 2             | `c99510953277`  |
| 3251   | Layout 2             | `c99510953277`  |
| 3242   | Layout 2             | `c99510953277`  |
| 3235   | Layout 2             | `c99510953277`  |
| 3229   | Layout 2             | `c99510953277`  |
| 3212   | Layout 2             | `c99510953277`  |
| 3203   | Layout 2             | `c99510953277`  |
| 3193   | Layout 2             | `c99510953277`  |
| 3186   | Layout 2             | `c99510953277`  |
| 3177   | Layout 2             | `c99510953277`  |
| 3169   | Layout 2             | `c99510953277`  |
| 3158   | Layout 2             | `c99510953277`  |
| 3151   | Layout 2             | `c99510953277`  |
| 3144   | Layout 2             | `c99510953277`  |
| 3133   | Layout 2             | `c99510953277`  |
| 3125   | Layout 2             | `c99510953277`  |
| 3118   | Layout 2             | `c99510953277`  |
| 3111   | Layout 2             | `c99510953277`  |
| 3103   | Layout 2             | `c99510953277`  |
| 3095   | Layout 2             | `c99510953277`  |
| 3086   | Layout 2             | `c99510953277`  |
| 3072   | Layout 2             | `c99510953277`  |
| 3062   | Layout 2             | `c99510953277`  |
| 3052   | Layout 2             | `c99510953277`  |
| 3045   | Layout 2             | `c99510953277`  |
| 3037   | No documented layout | `c99510953277`  |
| 3030   | No documented layout | `c99510953277`  |
| 3021   | No documented layout | `c99510953277`  |
| 3012   | No documented layout | `c99510953277`  |
| 3002   | No documented layout | `c99510953277`  |
| 2995   | No documented layout | `c99510953277`  |
| 2987   | No documented layout | `c99510953277`  |
| 2978   | No documented layout | `c99510953277`  |
| 2970   | No documented layout | `c99510953277`  |
| 2959   | No documented layout | `c99510953277`  |
| 2951   | No documented layout | `c99510953277`  |
| 2942   | No documented layout | `c99510953277`  |
| 2935   | No documented layout | `c99510953277`  |
| 2932   | No documented layout | `c99510953277`  |
| 2923   | No documented layout | `c99510953277`  |
| 2919   | No documented layout | `c99510953277`  |
| 2907   | No documented layout | `c99510953277`  |
| 2900   | No documented layout | `c99510953277`  |
| 2891   | No documented layout | `c99510953277`  |
| 2882   | No documented layout | `c99510953277`  |
| 2872   | No documented layout | `c99510953277`  |
| 2863   | No documented layout | `c99510953277`  |
| 2855   | No documented layout | `c99510953277`  |
| 2849   | No documented layout | `c99510953277`  |
| 2844   | No documented layout | `c99510953277`  |
| 2834   | No documented layout | `c99510953277`  |
| 2825   | No documented layout | `c99510953277`  |
| 2819   | No documented layout | `c99510953277`  |
| 2811   | No documented layout | `c99510953277`  |
| 2803   | No documented layout | `c99510953277`  |
| 2794   | No documented layout | `c99510953277`  |
| 2783   | No documented layout | `c99510953277`  |
| 2774   | No documented layout | `c99510953277`  |
| 2765   | No documented layout | `c99510953277`  |
| 2756   | No documented layout | `c99510953277`  |
| 2750   | No documented layout | `c99510953277`  |
| 2743   | No documented layout | `c99510953277`  |
| 2736   | No documented layout | `c99510953277`  |
| 2726   | No documented layout | `c99510953277`  |
| 2717   | Layout 1             | `c99510953277`  |
| 2709   | Layout 1             | `c99510953277`  |
| 2703   | Layout 1             | `c99510953277`  |
| 2695   | Layout 1             | `c99510953277`  |
| 2684   | Layout 1             | `c99510953277`  |
| 2672   | Layout 1             | `c99510953277`  |
| 2665   | Layout 1             | `c99510953277`  |
| 2657   | Layout 1             | `c99510953277`  |
| 2649   | Layout 1             | `c99510953277`  |
| 2644   | Layout 1             | `c99510953277`  |
| 2637   | Layout 1             | `c99510953277`  |
| 2629   | Layout 1             | `c99510953277`  |
| 2619   | Layout 1             | `c99510953277`  |
| 2612   | Layout 1             | `c99510953277`  |
| 2606   | Layout 1             | `c99510953277`  |
| 2602   | Layout 1             | `c99510953277`  |
| 2601   | Layout 1             | `c99510953277`  |
| 2592   | Layout 1             | `c99510953277`  |
| 2583   | Layout 1             | `c99510953277`  |
| 2575   | Layout 1             | `c99510953277`  |
| 2567   | Layout 1             | `c99510953277`  |
| 2560   | Layout 1             | `c99510953277`  |
| 2553   | Layout 1             | `c99510953277`  |
| 2545   | Layout 1             | `c99510953277`  |
| 2538   | Layout 1             | `c99510953277`  |
| 2529   | Layout 1             | `c99510953277`  |
| 2519   | Layout 1             | `c99510953277`  |
| 2513   | Layout 1             | `c99510953277`  |
| 2510   | Layout 1             | `c99510953277`  |
| 2507   | Layout 1             | `c99510953277`  |
| 2503   | Layout 1             | `c99510953277`  |
| 2498   | Layout 1             | `c99510953277`  |
| 2492   | Layout 1             | `c99510953277`  |
| 2487   | Layout 1             | `c99510953277`  |
| 2480   | Layout 1             | `c99510953277`  |
| 2474   | Layout 1             | `c99510953277`  |
| 2468   | Layout 1             | `c99510953277`  |
| 2460   | Layout 1             | `c99510953277`  |
| 2453   | Layout 1             | `c99510953277`  |
| 2444   | Layout 1             | `c99510953277`  |
| 2438   | Layout 1             | `c99510953277`  |
| 2434   | Layout 1             | `c99510953277`  |
| 2429   | Layout 1             | `c99510953277`  |
| 2421   | Layout 1             | `c99510953277`  |
| 2414   | Layout 1             | `c99510953277`  |
| 2407   | Layout 1             | `c99510953277`  |
| 2401   | Layout 1             | `c99510953277`  |
| 2397   | Layout 1             | `c99510953277`  |
| 2393   | Layout 1             | `c99510953277`  |
| 2384   | Layout 1             | `c99510953277`  |
| 2378   | Layout 1             | `c99510953277`  |
| 2372   | Layout 1             | `c99510953277`  |
| 2358   | Layout 1             | `c99510953277`  |
| 2352   | Layout 1             | `c99510953277`  |
| 2347   | Layout 1             | `c99510953277`  |
| 2343   | Layout 1             | `c99510953277`  |
| 2335   | Layout 1             | `c99510953277`  |
| 2327   | Layout 1             | `c99510953277`  |
| 2324   | Layout 1             | `c99510953277`  |
| 2319   | Layout 1             | `c99510953277`  |
| 2313   | Layout 1             | `c99510953277`  |
| 2308   | Layout 1             | `c99510953277`  |
| 2302   | Layout 1             | `c99510953277`  |
| 2295   | Layout 1             | `c99510953277`  |
| 2290   | Layout 1             | `c99510953277`  |
| 2284   | Layout 1             | `c99510953277`  |
| 2276   | Layout 1             | `c99510953277`  |
| 2269   | Layout 1             | `c99510953277`  |
| 2259   | Layout 1             | `c99510953277`  |
| 2250   | Layout 1             | `c99510953277`  |
| 2243   | Layout 1             | `c99510953277`  |
| 2235   | Layout 1             | `c99510953277`  |
| 2229   | Layout 1             | `c99510953277`  |
| 2224   | Layout 1             | `c99510953277`  |
| 2218   | Layout 1             | `c99510953277`  |
| 2215   | Layout 1             | `c99510953277`  |
| 2207   | Layout 1             | `c99510953277`  |
| 2203   | Layout 1             | `c99510953277`  |
| 2196   | Layout 1             | `c99510953277`  |
| 2192   | Layout 1             | `c99510953277`  |
| 2189   | Layout 1             | `c99510953277`  |
| 2183   | Layout 1             | `c99510953277`  |
| 2179   | Layout 1             | `c99510953277`  |
| 2171   | Layout 1             | `c99510953277`  |
| 2163   | Layout 1             | `c99510953277`  |
| 2156   | Layout 1             | `c99510953277`  |
| 2151   | Layout 1             | `c99510953277`  |
| 2147   | Layout 1             | `c99510953277`  |
| 2142   | Layout 1             | `c99510953277`  |
| 2138   | Layout 1             | `c99510953277`  |
| 2134   | Layout 1             | `c99510953277`  |
| 2130   | Layout 1             | `c99510953277`  |
| 2122   | Layout 1             | `c99510953277`  |
| 2107   | Layout 1             | `c99510953277`  |
| 2098   | Layout 1             | `c99510953277`  |
| 2089   | Layout 1             | `c99510953277`  |
| 2081   | Layout 1             | `c99510953277`  |
| 2073   | Layout 1             | `c99510953277`  |
| 2067   | Layout 1             | `c99510953277`  |
| 2063   | Layout 1             | `c99510953277`  |
| 2059   | Layout 1             | `c99510953277`  |
| 2052   | Layout 1             | `c99510953277`  |
| 2044   | Layout 1             | `c99510953277`  |
| 2039   | Layout 1             | `c99510953277`  |
| 2032   | Layout 1             | `c99510953277`  |
| 2025   | Layout 1             | `c99510953277`  |
| 2011   | Layout 1             | `c99510953277`  |
| 2005   | Layout 1             | `c99510953277`  |
| 2000   | Layout 1             | `c99510953277`  |
| 1996   | Layout 1             | `c99510953277`  |
| 1991   | Layout 1             | `c99510953277`  |
| 1985   | Layout 1             | `c99510953277`  |
| 1980   | Layout 1             | `c99510953277`  |
| 1969   | Layout 1             | `c99510953277`  |
| 1964   | Layout 1             | `c99510953277`  |
| 1958   | Layout 1             | `c99510953277`  |
| 1950   | Layout 1             | `c99510953277`  |
| 1945   | Layout 1             | `c99510953277`  |
| 1937   | Layout 1             | `c99510953277`  |
| 1933   | Layout 1             | `c99510953277`  |
| 1927   | Layout 1             | `c99510953277`  |
| 1921   | Layout 1             | `c99510953277`  |
| 1914   | Layout 1             | `c99510953277`  |
| 1908   | Layout 1             | `c99510953277`  |
| 1897   | Layout 1             | `c99510953277`  |
| 1892   | Layout 1             | `c99510953277`  |
| 1886   | Layout 1             | `c99510953277`  |
| 1881   | Layout 1             | `c99510953277`  |
| 1871   | Layout 1             | `c99510953277`  |
| 1866   | Layout 1             | `c99510953277`  |
| 1862   | Layout 1             | `c99510953277`  |
| 1854   | Layout 1             | `c99510953277`  |
| 1846   | Layout 1             | `c99510953277`  |
| 1838   | Layout 1             | `c99510953277`  |
| 1832   | Layout 1             | `c99510953277`  |
| 1826   | Layout 1             | `c99510953277`  |
| 1822   | Layout 1             | `c99510953277`  |
| 1818   | Layout 1             | `c99510953277`  |
| 1804   | Layout 1             | `c99510953277`  |
| 1794   | Layout 1             | `c99510953277`  |
| 1790   | Layout 1             | `c99510953277`  |
| 1784   | Layout 1             | `c99510953277`  |
| 1774   | Layout 1             | `c99510953277`  |
| 1771   | Layout 1             | `c99510953277`  |
| 1762   | Layout 1             | `c99510953277`  |
| 1759   | Layout 1             | `c99510953277`  |
| 1754   | Layout 1             | `c99510953277`  |
| 1749   | Layout 1             | `c99510953277`  |
| 1743   | Layout 1             | `c99510953277`  |
| 1737   | Layout 1             | `c99510953277`  |
| 1731   | Layout 1             | `c99510953277`  |
| 1725   | Layout 1             | `c99510953277`  |
| 1717   | Layout 1             | `c99510953277`  |
| 1710   | Layout 1             | `c99510953277`  |
| 1704   | Layout 1             | `c99510953277`  |
| 1698   | Layout 1             | `c99510953277`  |
| 1690   | Layout 1             | `c99510953277`  |
| 1685   | Layout 1             | `c99510953277`  |
| 1680   | Layout 1             | `c99510953277`  |
| 1674   | Layout 1             | `c99510953277`  |
| 1668   | Layout 1             | `c99510953277`  |
| 1659   | Layout 1             | `c99510953277`  |
| 1649   | Layout 1             | `c99510953277`  |
| 1642   | Layout 1             | `c99510953277`  |
| 1636   | Layout 1             | `c99510953277`  |
| 1628   | Layout 1             | `c99510953277`  |
| 1622   | Layout 1             | `c99510953277`  |
| 1614   | Layout 1             | `c99510953277`  |
| 1608   | Layout 1             | `c99510953277`  |
| 1602   | Layout 1             | `c99510953277`  |
| 1598   | Layout 1             | `c99510953277`  |
| 1594   | Layout 1             | `c99510953277`  |
| 1590   | Layout 1             | `c99510953277`  |
| 1587   | Layout 1             | `c99510953277`  |
| 1584   | Layout 1             | `c99510953277`  |
| 1579   | Layout 1             | `c99510953277`  |
| 1572   | Layout 1             | `c99510953277`  |
| 1565   | Layout 1             | `c99510953277`  |
| 1559   | Layout 1             | `c99510953277`  |
| 1554   | Layout 1             | `c99510953277`  |
| 1547   | Layout 1             | `c99510953277`  |
| 1537   | Layout 1             | `c99510953277`  |
| 1529   | Layout 1             | `c99510953277`  |
| 1524   | Layout 1             | `c99510953277`  |
| 1519   | Layout 1             | `c99510953277`  |
| 1509   | Layout 1             | `c99510953277`  |
| 1506   | Layout 1             | `c99510953277`  |
| 1504   | Layout 1             | `c99510953277`  |
| 1500   | Layout 1             | `c99510953277`  |
| 1493   | Layout 1             | `c99510953277`  |
| 1489   | Layout 1             | `c99510953277`  |
| 1485   | Layout 1             | `c99510953277`  |
| 1481   | Layout 1             | `c99510953277`  |
| 1474   | Layout 1             | `c99510953277`  |
| 1466   | Layout 1             | `c99510953277`  |
| 1462   | Layout 1             | `c99510953277`  |
| 1459   | Layout 1             | `c99510953277`  |
| 1453   | Layout 1             | `c99510953277`  |
| 1450   | Layout 1             | `c99510953277`  |
| 1445   | Layout 1             | `c99510953277`  |
| 1439   | Layout 1             | `c99510953277`  |
| 1433   | Layout 1             | `c99510953277`  |
| 1430   | Layout 1             | `c99510953277`  |
| 1426   | Layout 1             | `c99510953277`  |
| 1421   | Layout 1             | `c99510953277`  |
| 1417   | Layout 1             | `c99510953277`  |
| 1416   | Layout 1             | `c99510953277`  |
| 1409   | Layout 1             | `c99510953277`  |
| 1405   | Layout 1             | `c99510953277`  |
| 1401   | Layout 1             | `c99510953277`  |
| 1396   | Layout 1             | `c99510953277`  |
| 1391   | Layout 1             | `c99510953277`  |
| 1390   | Layout 1             | `c99510953277`  |
| 1386   | Layout 1             | `c99510953277`  |
| 1381   | Layout 1             | `c99510953277`  |
| 1379   | Layout 1             | `c99510953277`  |
| 1372   | Layout 1             | `c99510953277`  |
| 1366   | Layout 1             | `c99510953277`  |
| 1364   | Layout 1             | `c99510953277`  |
| 1363   | Layout 1             | `c99510953277`  |
| 1360   | Layout 1             | `c99510953277`  |
| 1358   | Layout 1             | `c99510953277`  |
| 1355   | Layout 1             | `c99510953277`  |
| 1351   | Layout 1             | `c99510953277`  |
| 1348   | Layout 1             | `c99510953277`  |
| 1346   | Layout 1             | `c99510953277`  |
| 1341   | No documented layout | `c99510953277`  |
| 1340   | No documented layout | `c99510953277`  |
| 1338   | No documented layout | `c99510953277`  |
| 1335   | No documented layout | `c99510953277`  |
| 1333   | No documented layout | `c99510953277`  |
| 1329   | No documented layout | `c99510953277`  |
| 1327   | No documented layout | `c99510953277`  |
| 1324   | No documented layout | `c99510953277`  |
| 1321   | No documented layout | `c99510953277`  |
| 1319   | No documented layout | `c99510953277`  |
| 1318   | No documented layout | `c99510953277`  |
| 1316   | No documented layout | `c99510953277`  |
| 1313   | No documented layout | `c99510953277`  |
| 1311   | No documented layout | `c99510953277`  |
| 1309   | No documented layout | `c99510953277`  |
| 1304   | No documented layout | `c99510953277`  |
| 1292   | No documented layout | `c99510953277`  |
| 1286   | No documented layout | `c99510953277`  |
| 1280   | No documented layout | `c99510953277`  |
| 1276   | No documented layout | `c99510953277`  |
| 1267   | No documented layout | `c99510953277`  |
| 1261   | No documented layout | `c99510953277`  |
| 1256   | No documented layout | `c99510953277`  |
| 1250   | No file              | `c99510953277`  |
| 1246   | No file              | `c99510953277`  |
| 1239   | No file              | `c99510953277`  |
| 1230   | No file              | `c99510953277`  |
| 1226   | No file              | `c99510953277`  |
| 1220   | No file              | `c99510953277`  |
| 1217   | No file              | `c99510953277`  |
| 1211   | No file              | `c99510953277`  |
| 1210   | No file              | `c99510953277`  |
| 1208   | No file              | `c99510953277`  |
| 1203   | No file              | `c99510953277`  |
| 1197   | No file              | `c99510953277`  |
| 1194   | No file              | `c99510953277`  |
| 1192   | No file              | `c99510953277`  |
| 1187   | No file              | `c99510953277`  |
| 1183   | No file              | `c99510953277`  |
| 1177   | No file              | `c99510953277`  |
| 1173   | No file              | `c99510953277`  |
| 1167   | No file              | `c99510953277`  |
| 1164   | No file              | `c99510953277`  |
| 1156   | No file              | `c99510953277`  |
| 1149   | No file              | `c99510953277`  |
| 1144   | No file              | `c99510953277`  |
| 1137   | No file              | `c99510953277`  |
| 1132   | No file              | `c99510953277`  |
| 1127   | No file              | `c99510953277`  |
| 1122   | No file              | `c99510953277`  |
| 1118   | No file              | `c99510953277`  |
| 1114   | No file              | `c99510953277`  |
| 1109   | No file              | `c99510953277`  |
| 1102   | No file              | `c99510953277`  |
| 1096   | No file              | `c99510953277`  |
| 1088   | No file              | `c99510953277`  |
| 1081   | No file              | `c99510953277`  |
| 1076   | No file              | `c99510953277`  |
| 1069   | No file              | `c99510953277`  |
| 1064   | No file              | `c99510953277`  |
| 1058   | No file              | `c99510953277`  |
| 1051   | No file              | `c99510953277`  |
| 1044   | No file              | `c99510953277`  |
| 1036   | No file              | `c99510953277`  |
| 1026   | No file              | `c99510953277`  |
| 1016   | No file              | `c99510953277`  |
| 1009   | No file              | `c99510953277`  |
| 1005   | No file              | `c99510953277`  |
| 1000   | No file              | `c99510953277`  |
| 998    | No file              | `c99510953277`  |
| 990    | No file              | `c99510953277`  |
| 979    | No file              | `c99510953277`  |
| 972    | No file              | `c99510953277`  |
| 963    | No file              | `c99510953277`  |
| 955    | No file              | `c99510953277`  |
| 946    | No file              | `c99510953277`  |
| 938    | No file              | `c99510953277`  |
| 927    | No file              | `c99510953277`  |
| 911    | No file              | `c99510953277`  |
| 904    | No file              | `c99510953277`  |
| 899    | No file              | `c99510953277`  |
| 894    | No file              | `c99510953277`  |
| 885    | No file              | `c99510953277`  |
| 879    | No file              | `c99510953277`  |
| 872    | No file              | `c99510953277`  |
| 864    | No file              | `c99510953277`  |
| 855    | No file              | `c99510953277`  |
| 853    | No file              | `c99510953277`  |
| 845    | No file              | `c99510953277`  |
| 837    | No file              | `c99510953277`  |
| 829    | No file              | `c99510953277`  |
| 822    | No file              | `c99510953277`  |
| 814    | No file              | `c99510953277`  |
| 805    | No file              | `c99510953277`  |
| 794    | No file              | `c99510953277`  |
| 787    | No file              | `c99510953277`  |
| 780    | No file              | `c99510953277`  |
| 771    | No file              | `c99510953277`  |
| 760    | No file              | `c99510953277`  |
| 748    | No file              | `c99510953277`  |
| 741    | No file              | `c99510953277`  |
| 736    | No file              | `c99510953277`  |
| 731    | No file              | `c99510953277`  |
| 723    | No file              | `c99510953277`  |
| 711    | No file              | `c99510953277`  |
| 707    | No file              | `c99510953277`  |
| 697    | No file              | `c99510953277`  |
| 689    | No file              | `c99510953277`  |
| 683    | No file              | `c99510953277`  |
| 678    | No file              | `c99510953277`  |
| 670    | No file              | `c99510953277`  |
| 661    | No file              | `c99510953277`  |
| 656    | No file              | `c99510953277`  |
| 652    | No file              | `c99510953277`  |
| 643    | No file              | `c99510953277`  |
| 637    | No file              | `c99510953277`  |
| 630    | No file              | `c99510953277`  |
| 627    | No file              | `c99510953277`  |
| 621    | No file              | `c99510953277`  |
| 617    | No file              | `c99510953277`  |
| 615    | No file              | `c99510953277`  |
| 606    | No file              | `c99510953277`  |
| 599    | No file              | `c99510953277`  |
| 592    | No file              | `c99510953277`  |
| 586    | No file              | `c99510953277`  |
| 577    | No file              | `c99510953277`  |
| 569    | No file              | `c99510953277`  |
| 561    | No file              | `c99510953277`  |
| 554    | No file              | `c99510953277`  |
| 542    | No file              | `c99510953277`  |
| 532    | No file              | `c99510953277`  |
| 531    | No file              | `c99510953277`  |
| 526    | No file              | `c99510953277`  |
| 521    | No file              | `c99510953277`  |
| 517    | No file              | `c99510953277`  |
| 510    | No file              | `c99510953277`  |
| 508    | No file              | `c99510953277`  |
| 504    | No file              | `c99510953277`  |
| 497    | No file              | `c99510953277`  |
| 491    | No file              | `c99510953277`  |
| 485    | No file              | `c99510953277`  |
| 478    | No file              | `c99510953277`  |
| 472    | No file              | `c99510953277`  |
| 466    | No file              | `c99510953277`  |
| 457    | No file              | `c99510953277`  |
| 452    | No file              | `c99510953277`  |
| 449    | No file              | `c99510953277`  |
| 435    | No file              | `c99510953277`  |

<!-- versions:end -->

## Companion Files

None. The handler reads the rows in file order and does not need
`alchemystonechangeoffset.dbss` (see below). Item names come from LOC type 0
and icons from the `ITEM_ICON` lookup index.

All multi-byte values are little-endian.

## Layout 2

### File Layout

No `PABR` magic and no string table. A row count, then the rows back to
back; the file ends after the last row.

| Offset  | Type           | Field     | Notes                |
| ------- | -------------- | --------- | -------------------- |
| `+0x00` | u32            | row_count | `133` on client 3464 |
| `+0x04` | Row[row_count] | rows      | See Row              |

### Row (variable: 56 bytes + condition text)

A fixed head, an inline condition script and a 12-byte tail. Every
condition on client 3464 is 19 characters long, so every row is 94 bytes
there; a reader takes the length from the count of `condition`.

| Offset           | Type      | Field            | Notes                                                    |
| ---------------- | --------- | ---------------- | -------------------------------------------------------- |
| `+0x00`          | u32       | key              | Row key; equals `item_id` on every row                   |
| `+0x04`          | u32       | item_id          | The item that grows; unique per row                      |
| `+0x08`          | u32       | unknown_08       | `0` on every row (client 3464)                           |
| `+0x0C`          | u32       | material_item_id | Growth material                                          |
| `+0x10`          | u32       | material_count   | Material units one Growth attempt takes                  |
| `+0x14`          | bytes[16] | unknown_14       | All zero on every row (client 3464)                      |
| `+0x24`          | str16     | condition        | Client condition script, see Conditions                  |
| `condition+0x00` | u32       | result_item_id   | The item a successful Growth gives; `0` on Totem rows    |
| `condition+0x04` | u32       | unknown_tail_04  | Falls with the stone tier; see Open Questions            |
| `condition+0x08` | u32       | unknown_tail_08  | `0` on every row (client 3464)                           |

On client 3464 the rows fall into two families:

| Rows | Items                                                                 | Material                          | material_count   | condition              |
| ---- | --------------------------------------------------------------------- | --------------------------------- | ---------------- | ---------------------- |
| 53   | Alchemy stones (45201 Imperfect to 45292 Splendid), Blessed and Exalted alchemy stones (768181 to 768512), Vell's, Khan's and Behelit's Hearts (761839 to 761876) | 821322 Brimming Essence of Aether | `2` to `30`      | `getLifeLevel(4)>10;`  |
| 80   | Totems of the Sea (54201 to 54292)                                    | 16001 Black Stone                 | `1`              | `getLifeLevel(1)>30;`, `>40;` or `>50;` |

`material_count` and `unknown_tail_04` follow the tier the stone grows into
(client 3464):

| Growth                | material_count | unknown_tail_04 |
| --------------------- | -------------- | --------------- |
| Imperfect to Sturdy   | `2`            | `455000`        |
| Sturdy to Sharp       | `3`            | `176000`        |
| Sharp to Resplendent  | `10`           | `31400`         |
| Resplendent to Splendid | `20`         | `12000`         |
| Splendid to Shining   | `30`           | `3870`          |

The Blessed, Exalted and Heart chains use the same pairs for the same tier
step. Imperfect stones grow straight to Sturdy (45201 to 45216, 45233 to
45248, 45265 to 45280); no row starts at a Rough stone.

### `alchemystonechangeoffset.dbss`

A row count equal to the main file's, then one index row per main row.

| Offset  | Type                 | Field     | Notes                              |
| ------- | -------------------- | --------- | ---------------------------------- |
| `+0x00` | u32                  | row_count | Equals the main file's `row_count` |
| `+0x04` | Index Row[row_count] | rows      | See Index Row                      |

Every index row points at the main row with the same key. The index rows are
not in the main file's order (the first three keys are 768512, 54205,
768189 where the main file has 768512, 768189, 768188).

### Index Row (12 bytes)

| Offset  | Type | Field   | Notes                                                    |
| ------- | ---- | ------- | -------------------------------------------------------- |
| `+0x00` | u32  | item_id | Row key, the main row's `key`                            |
| `+0x04` | u32  | offset  | Start of the row in `alchemystonechange.dbss` plus 4, at its `item_id` |
| `+0x08` | u32  | size    | Row length minus the 4-byte `key`; `90` on every row (client 3464) |

## Layout 1

The row has the u16 `main_group` at `+0x08` where Layout 2 has the u32
`unknown_08`, three u32 and a u16 before `condition` where Layout 2 has 16
unknown bytes, and no 12-byte tail after `condition`. Only the Row differs
from Layout 2.

### Row (variable: 40 bytes + condition text)

The index row `size` is `74` on every row of client 1784: every condition
there is 19 characters long.

| Offset  | Type  | Field            | Notes                                                                 |
| ------- | ----- | ---------------- | --------------------------------------------------------------------- |
| `+0x00` | u32   | key              |                                                                       |
| `+0x04` | u32   | item_id          |                                                                       |
| `+0x08` | u16   | main_group       | `itemmaingroup.bss` group, `0` on every Totem row (client 1784)       |
| `+0x0A` | u32   | material_item_id | `16001` Black Stone on every row (client 1784)                        |
| `+0x0E` | u32   | material_count   | `1` on every row (client 1784)                                        |
| `+0x12` | u32   | unknown_12       | `0` on every row (client 1784)                                        |
| `+0x16` | u32   | break_rate       | `980000` on 16 Totem rows, else `0` (client 1784)                     |
| `+0x1A` | u32   | down_rate        | `700000` or `850000` on 32 Totem rows, else `0` (client 1784)         |
| `+0x1E` | u16   | down_group       | `itemmaingroup.bss` group, `0` except on 24 alchemy stone rows (client 1784) |
| `+0x20` | str16 | condition        | See Conditions                                                        |

On client 1784 the 84 alchemy stone rows hold `main_group` `item_id + 792`
to `item_id + 800` (45213 Sturdy Alchemy Stone of Destruction: `46013`),
and 24 of them a `down_group` (45213: `46085`).

## Field Names

The Layout 1 fields match the `AlchemyStoneChange_Table` sheet of a private
server's `DataSheets.bexcel` on client 1784 by `ItemKey`, the `item_id`:
all 164 sheet keys are rows of the client 1784 file. An empty sheet cell
counts as `0`.

| Field            | Column          | Same value (client 1784) |
| ---------------- | --------------- | ------------------------ |
| material_item_id | `NeedItemKey`   | 164 of 164               |
| material_count   | `NeedItemCount` | 164 of 164               |
| main_group       | `MainGroup`     | 84 of 164                |
| break_rate       | `BreakRate`     | 164 of 164               |
| down_rate        | `DownRate`      | 164 of 164               |
| down_group       | `DownGroup`     | 132 of 164               |
| condition        | `Condition`     | 164 of 164               |

The misses are the Totem rows: the file holds `0` where the sheet has the
groups `52101` to `52218` (80 `MainGroup` and 32 `DownGroup` cells). None of
them is a group of the client 3537 `itemmaingroup.bss`, which holds the
alchemy stone groups (`46013`, `46085`). The sheet has no column for
`unknown_12`.

## Conditions

The condition is a client condition script, as in the quest tables
(`getLifeLevel(6)>80;` in `newquest.bss`). `getLifeLevel(n)` reads a life
skill level, and the item tooltips name the skill and the rank each
condition stands for:

| condition             | Tooltip text                                                      |
| --------------------- | ----------------------------------------------------------------- |
| `getLifeLevel(4)>10;` | Alchemy stones: "Growth Attempt: At least Alchemy Apprentice 1"   |
| `getLifeLevel(1)>30;` | 54201 Old Totem of the Sea: "Growth available for Fishing Professional 1 and higher." |
| `getLifeLevel(1)>40;` | 54280 Plain Totem of the Sea [Amberjack]: "Fishing Artisan 1"     |
| `getLifeLevel(1)>50;` | 54287 Refined Totem of the Sea [Amberjack]: "Fishing Master 1"    |

So life skill `4` is Alchemy, `1` is Fishing, and level `10` is Beginner 10
(the condition asks for level 11, Apprentice 1).

## Notes

- The Growth window reads its material from the stone's item key
  (`ToClient_GetAlchemyEvolveNeedItemKey`, `ToClient_GetAlchemyEvolveNeedItemCount`)
  and its result from `getAlchemyEvolveItemStaticStatusWrapper(itemKey, 0)`
  (`panel_window_alchemystoneevolve_all`). The rows agree: 821322 Brimming
  Essence of Aether lists "Usage #1: Alchemy Stone Growth", and every
  `result_item_id` is the next tier of `item_id` (45228 Splendid to 45232
  Shining Alchemy Stone of Destruction).
- The Totem tooltips read "Depending on the amount of EXP, it can be grown
  with Black Stone", which matches the 16001 Black Stone x1 rows.
- The Growth tab lists up to three results per stone
  (`getAlchemyEvolveItemSize`, slots `0` to `2` in `panel_window_alchemystone_all`);
  this file holds one `result_item_id` per row.
- The window shows the Growth chance from `ToClient_requestAlchemyEvolveRate`
  as `rate * 1e-4` with a `%` (`LUA_ALCHEMY_ENCHANT_RATE`), the
  1,000,000 = 100% scale of the Polishing EXP in `alchemyupgrade.dbss`. The
  Lua asks for the rate per stone slot, so it is not read from this file
  directly.

## Open Questions

### Totem Results

The 80 Totem rows hold `result_item_id` `0`, yet each Totem tooltip says it
can be grown. The tier the Totem grows into is not in this file; the
item IDs run in tier blocks per fish (54273 Old, 54280 Plain, 54287 Refined,
54292 Resplendent Totem of the Sea [Amberjack]), but that order is not a
link the client data states.

### unknown_08, unknown_14 and unknown_tail_08

All zero on client 3464. The 16 bytes of `unknown_14` fit two more
(item, count) pairs after `material_item_id` and `material_count`, but no
row fills them. Layout 1 holds `main_group` where Layout 2 has `unknown_08`,
and `unknown_12`, `break_rate`, `down_rate` and `down_group` (14 bytes)
where Layout 2 has the 16 bytes of `unknown_14`. Whether those are the same
fields, widened and all `0` on client 3464, the live file does not show.

## In-Game Checks

### unknown_tail_04 as the Growth Chance

Needs item (all):

- [Splendid Alchemy Stone of Destruction](https://bdocodex.com/us/item/45228/)
- [Brimming Essence of Aether](https://bdocodex.com/us/item/821322/)

`unknown_tail_04` falls with the tier, from `455000` (Imperfect to Sturdy)
to `3870` (Splendid to Shining), and reads as a chance on the 1,000,000 =
100% scale the Growth window uses. Polish the stone to 100% and open Growth.
A chance of 0.387% means `unknown_tail_04` is the Growth chance at 100%
Polishing. Read it again at 80% and 150%: a chance that scales from 0.387%
with Polishing confirms it as the base the client scales.
