# `worldmapdeco.dbss` Format

## Purpose

The decoration models of the world map: per row a `.pam` model (town houses,
castles, farms, temples) with its world position, scale and rotation. From
client 2987 on the table ships as
[`worldmapdecostaticstatusmanager.bss`](../bss/worldmapdecostaticstatusmanager_bss.md),
with the key stored once and no index file. `worldmapdecooffset.dbss` is the
index into this one.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes  | Records        | Row bytes               |
| ------ | -------------- | ------------------------- | ------ | -------------- | ----------------------- |
| 3      | 2138 and later | `worldmapdeco.dbss`       | 38,901 | 604 Row        | 51 to 80, 64 on average |
| 3      | 2138 and later | `worldmapdecooffset.dbss` | 6,044  | 604 Offset Row | 10                      |
| 2      | 1346 to 2134   | `worldmapdeco.dbss`       | 30,458 | 492 Row        | 49 to 78, 62 on average |
| 2      | 1346 to 2134   | `worldmapdecooffset.dbss` | 4,924  | 492 Offset Row | 10                      |
| 1      | 1256 to 1341   | `worldmapdeco.dbss`       | 28,775 | 480 Row        | 47 to 76, 60 on average |
| 1      | 1256 to 1341   | `worldmapdecooffset.dbss` | 4,804  | 480 Offset Row | 10                      |

| Layout | File                      | Known             | Unknown        |
| ------ | ------------------------- | ----------------- | -------------- |
| 3      | `worldmapdeco.dbss`       | 37,693 B (96.9%)  | 1,208 B (3.1%) |
| 3      | `worldmapdecooffset.dbss` | 6,044 B (100.0%)  | 0 B (0.0%)     |
| 2      | `worldmapdeco.dbss`       | 30,458 B (100.0%) | 0 B (0.0%)     |
| 2      | `worldmapdecooffset.dbss` | 4,924 B (100.0%)  | 0 B (0.0%)     |
| 1      | `worldmapdeco.dbss`       | 28,775 B (100.0%) | 0 B (0.0%)     |
| 1      | `worldmapdecooffset.dbss` | 4,804 B (100.0%)  | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `433237a32588`  |
| 3561   | No file  | `433237a32588`  |
| 3537   | No file  | `433237a32588`  |
| 3483   | No file  | `433237a32588`  |
| 3482   | No file  | `433237a32588`  |
| 3474   | No file  | `433237a32588`  |
| 3473   | No file  | `433237a32588`  |
| 3464   | No file  | `433237a32588`  |
| 3458   | No file  | `433237a32588`  |
| 3454   | No file  | `433237a32588`  |
| 3444   | No file  | `433237a32588`  |
| 3435   | No file  | `433237a32588`  |
| 3426   | No file  | `433237a32588`  |
| 3418   | No file  | `433237a32588`  |
| 3412   | No file  | `433237a32588`  |
| 3402   | No file  | `433237a32588`  |
| 3396   | No file  | `433237a32588`  |
| 3387   | No file  | `433237a32588`  |
| 3381   | No file  | `433237a32588`  |
| 3373   | No file  | `433237a32588`  |
| 3364   | No file  | `433237a32588`  |
| 3356   | No file  | `433237a32588`  |
| 3349   | No file  | `433237a32588`  |
| 3342   | No file  | `433237a32588`  |
| 3335   | No file  | `433237a32588`  |
| 3326   | No file  | `433237a32588`  |
| 3321   | No file  | `433237a32588`  |
| 3314   | No file  | `433237a32588`  |
| 3303   | No file  | `433237a32588`  |
| 3302   | No file  | `433237a32588`  |
| 3293   | No file  | `433237a32588`  |
| 3283   | No file  | `433237a32588`  |
| 3275   | No file  | `433237a32588`  |
| 3267   | No file  | `433237a32588`  |
| 3258   | No file  | `433237a32588`  |
| 3251   | No file  | `433237a32588`  |
| 3242   | No file  | `433237a32588`  |
| 3235   | No file  | `433237a32588`  |
| 3229   | No file  | `433237a32588`  |
| 3212   | No file  | `433237a32588`  |
| 3203   | No file  | `433237a32588`  |
| 3193   | No file  | `433237a32588`  |
| 3186   | No file  | `433237a32588`  |
| 3177   | No file  | `433237a32588`  |
| 3169   | No file  | `433237a32588`  |
| 3158   | No file  | `433237a32588`  |
| 3151   | No file  | `433237a32588`  |
| 3144   | No file  | `433237a32588`  |
| 3133   | No file  | `433237a32588`  |
| 3125   | No file  | `433237a32588`  |
| 3118   | No file  | `433237a32588`  |
| 3111   | No file  | `433237a32588`  |
| 3103   | No file  | `433237a32588`  |
| 3095   | No file  | `433237a32588`  |
| 3086   | No file  | `433237a32588`  |
| 3072   | No file  | `433237a32588`  |
| 3062   | No file  | `433237a32588`  |
| 3052   | No file  | `433237a32588`  |
| 3045   | No file  | `433237a32588`  |
| 3037   | No file  | `433237a32588`  |
| 3030   | No file  | `433237a32588`  |
| 3021   | No file  | `433237a32588`  |
| 3012   | No file  | `433237a32588`  |
| 3002   | No file  | `433237a32588`  |
| 2995   | No file  | `433237a32588`  |
| 2987   | No file  | `433237a32588`  |
| 2978   | Layout 3 | `433237a32588`  |
| 2970   | Layout 3 | `433237a32588`  |
| 2959   | Layout 3 | `433237a32588`  |
| 2951   | Layout 3 | `433237a32588`  |
| 2942   | Layout 3 | `433237a32588`  |
| 2935   | Layout 3 | `433237a32588`  |
| 2932   | Layout 3 | `433237a32588`  |
| 2923   | Layout 3 | `433237a32588`  |
| 2919   | Layout 3 | `433237a32588`  |
| 2907   | Layout 3 | `433237a32588`  |
| 2900   | Layout 3 | `433237a32588`  |
| 2891   | Layout 3 | `433237a32588`  |
| 2882   | Layout 3 | `433237a32588`  |
| 2872   | Layout 3 | `433237a32588`  |
| 2863   | Layout 3 | `433237a32588`  |
| 2855   | Layout 3 | `433237a32588`  |
| 2849   | Layout 3 | `433237a32588`  |
| 2844   | Layout 3 | `433237a32588`  |
| 2834   | Layout 3 | `433237a32588`  |
| 2825   | Layout 3 | `433237a32588`  |
| 2819   | Layout 3 | `433237a32588`  |
| 2811   | Layout 3 | `433237a32588`  |
| 2803   | Layout 3 | `433237a32588`  |
| 2794   | Layout 3 | `433237a32588`  |
| 2783   | Layout 3 | `433237a32588`  |
| 2774   | Layout 3 | `433237a32588`  |
| 2765   | Layout 3 | `433237a32588`  |
| 2756   | Layout 3 | `433237a32588`  |
| 2750   | Layout 3 | `433237a32588`  |
| 2743   | Layout 3 | `433237a32588`  |
| 2736   | Layout 3 | `433237a32588`  |
| 2726   | Layout 3 | `433237a32588`  |
| 2717   | Layout 3 | `433237a32588`  |
| 2709   | Layout 3 | `433237a32588`  |
| 2703   | Layout 3 | `433237a32588`  |
| 2695   | Layout 3 | `433237a32588`  |
| 2684   | Layout 3 | `433237a32588`  |
| 2672   | Layout 3 | `433237a32588`  |
| 2665   | Layout 3 | `433237a32588`  |
| 2657   | Layout 3 | `433237a32588`  |
| 2649   | Layout 3 | `433237a32588`  |
| 2644   | Layout 3 | `433237a32588`  |
| 2637   | Layout 3 | `433237a32588`  |
| 2629   | Layout 3 | `433237a32588`  |
| 2619   | Layout 3 | `433237a32588`  |
| 2612   | Layout 3 | `433237a32588`  |
| 2606   | Layout 3 | `433237a32588`  |
| 2602   | Layout 3 | `433237a32588`  |
| 2601   | Layout 3 | `433237a32588`  |
| 2592   | Layout 3 | `433237a32588`  |
| 2583   | Layout 3 | `433237a32588`  |
| 2575   | Layout 3 | `433237a32588`  |
| 2567   | Layout 3 | `433237a32588`  |
| 2560   | Layout 3 | `433237a32588`  |
| 2553   | Layout 3 | `433237a32588`  |
| 2545   | Layout 3 | `433237a32588`  |
| 2538   | Layout 3 | `433237a32588`  |
| 2529   | Layout 3 | `433237a32588`  |
| 2519   | Layout 3 | `433237a32588`  |
| 2513   | Layout 3 | `433237a32588`  |
| 2510   | Layout 3 | `433237a32588`  |
| 2507   | Layout 3 | `433237a32588`  |
| 2503   | Layout 3 | `433237a32588`  |
| 2498   | Layout 3 | `433237a32588`  |
| 2492   | Layout 3 | `433237a32588`  |
| 2487   | Layout 3 | `433237a32588`  |
| 2480   | Layout 3 | `433237a32588`  |
| 2474   | Layout 3 | `433237a32588`  |
| 2468   | Layout 3 | `433237a32588`  |
| 2460   | Layout 3 | `433237a32588`  |
| 2453   | Layout 3 | `433237a32588`  |
| 2444   | Layout 3 | `433237a32588`  |
| 2438   | Layout 3 | `433237a32588`  |
| 2434   | Layout 3 | `433237a32588`  |
| 2429   | Layout 3 | `433237a32588`  |
| 2421   | Layout 3 | `433237a32588`  |
| 2414   | Layout 3 | `433237a32588`  |
| 2407   | Layout 3 | `433237a32588`  |
| 2401   | Layout 3 | `433237a32588`  |
| 2397   | Layout 3 | `433237a32588`  |
| 2393   | Layout 3 | `433237a32588`  |
| 2384   | Layout 3 | `433237a32588`  |
| 2378   | Layout 3 | `433237a32588`  |
| 2372   | Layout 3 | `433237a32588`  |
| 2358   | Layout 3 | `433237a32588`  |
| 2352   | Layout 3 | `433237a32588`  |
| 2347   | Layout 3 | `433237a32588`  |
| 2343   | Layout 3 | `433237a32588`  |
| 2335   | Layout 3 | `433237a32588`  |
| 2327   | Layout 3 | `433237a32588`  |
| 2324   | Layout 3 | `433237a32588`  |
| 2319   | Layout 3 | `433237a32588`  |
| 2313   | Layout 3 | `433237a32588`  |
| 2308   | Layout 3 | `433237a32588`  |
| 2302   | Layout 3 | `433237a32588`  |
| 2295   | Layout 3 | `433237a32588`  |
| 2290   | Layout 3 | `433237a32588`  |
| 2284   | Layout 3 | `433237a32588`  |
| 2276   | Layout 3 | `433237a32588`  |
| 2269   | Layout 3 | `433237a32588`  |
| 2259   | Layout 3 | `433237a32588`  |
| 2250   | Layout 3 | `433237a32588`  |
| 2243   | Layout 3 | `433237a32588`  |
| 2235   | Layout 3 | `433237a32588`  |
| 2229   | Layout 3 | `433237a32588`  |
| 2224   | Layout 3 | `433237a32588`  |
| 2218   | Layout 3 | `433237a32588`  |
| 2215   | Layout 3 | `433237a32588`  |
| 2207   | Layout 3 | `433237a32588`  |
| 2203   | Layout 3 | `433237a32588`  |
| 2196   | Layout 3 | `433237a32588`  |
| 2192   | Layout 3 | `433237a32588`  |
| 2189   | Layout 3 | `433237a32588`  |
| 2183   | Layout 3 | `433237a32588`  |
| 2179   | Layout 3 | `433237a32588`  |
| 2171   | Layout 3 | `433237a32588`  |
| 2163   | Layout 3 | `433237a32588`  |
| 2156   | Layout 3 | `433237a32588`  |
| 2151   | Layout 3 | `433237a32588`  |
| 2147   | Layout 3 | `433237a32588`  |
| 2142   | Layout 3 | `433237a32588`  |
| 2138   | Layout 3 | `433237a32588`  |
| 2134   | Layout 2 | `433237a32588`  |
| 2130   | Layout 2 | `433237a32588`  |
| 2122   | Layout 2 | `433237a32588`  |
| 2107   | Layout 2 | `433237a32588`  |
| 2098   | Layout 2 | `433237a32588`  |
| 2089   | Layout 2 | `433237a32588`  |
| 2081   | Layout 2 | `433237a32588`  |
| 2073   | Layout 2 | `433237a32588`  |
| 2067   | Layout 2 | `433237a32588`  |
| 2063   | Layout 2 | `433237a32588`  |
| 2059   | Layout 2 | `433237a32588`  |
| 2052   | Layout 2 | `433237a32588`  |
| 2044   | Layout 2 | `433237a32588`  |
| 2039   | Layout 2 | `433237a32588`  |
| 2032   | Layout 2 | `433237a32588`  |
| 2025   | Layout 2 | `433237a32588`  |
| 2011   | Layout 2 | `433237a32588`  |
| 2005   | Layout 2 | `433237a32588`  |
| 2000   | Layout 2 | `433237a32588`  |
| 1996   | Layout 2 | `433237a32588`  |
| 1991   | Layout 2 | `433237a32588`  |
| 1985   | Layout 2 | `433237a32588`  |
| 1980   | Layout 2 | `433237a32588`  |
| 1969   | Layout 2 | `433237a32588`  |
| 1964   | Layout 2 | `433237a32588`  |
| 1958   | Layout 2 | `433237a32588`  |
| 1950   | Layout 2 | `433237a32588`  |
| 1945   | Layout 2 | `433237a32588`  |
| 1937   | Layout 2 | `433237a32588`  |
| 1933   | Layout 2 | `433237a32588`  |
| 1927   | Layout 2 | `433237a32588`  |
| 1921   | Layout 2 | `433237a32588`  |
| 1914   | Layout 2 | `433237a32588`  |
| 1908   | Layout 2 | `433237a32588`  |
| 1897   | Layout 2 | `433237a32588`  |
| 1892   | Layout 2 | `433237a32588`  |
| 1886   | Layout 2 | `433237a32588`  |
| 1881   | Layout 2 | `433237a32588`  |
| 1871   | Layout 2 | `433237a32588`  |
| 1866   | Layout 2 | `433237a32588`  |
| 1862   | Layout 2 | `433237a32588`  |
| 1854   | Layout 2 | `433237a32588`  |
| 1846   | Layout 2 | `433237a32588`  |
| 1838   | Layout 2 | `433237a32588`  |
| 1832   | Layout 2 | `433237a32588`  |
| 1826   | Layout 2 | `433237a32588`  |
| 1822   | Layout 2 | `433237a32588`  |
| 1818   | Layout 2 | `433237a32588`  |
| 1804   | Layout 2 | `433237a32588`  |
| 1794   | Layout 2 | `433237a32588`  |
| 1790   | Layout 2 | `433237a32588`  |
| 1784   | Layout 2 | `433237a32588`  |
| 1774   | Layout 2 | `433237a32588`  |
| 1771   | Layout 2 | `433237a32588`  |
| 1762   | Layout 2 | `433237a32588`  |
| 1759   | Layout 2 | `433237a32588`  |
| 1754   | Layout 2 | `433237a32588`  |
| 1749   | Layout 2 | `433237a32588`  |
| 1743   | Layout 2 | `433237a32588`  |
| 1737   | Layout 2 | `433237a32588`  |
| 1731   | Layout 2 | `433237a32588`  |
| 1725   | Layout 2 | `433237a32588`  |
| 1717   | Layout 2 | `433237a32588`  |
| 1710   | Layout 2 | `433237a32588`  |
| 1704   | Layout 2 | `433237a32588`  |
| 1698   | Layout 2 | `433237a32588`  |
| 1690   | Layout 2 | `433237a32588`  |
| 1685   | Layout 2 | `433237a32588`  |
| 1680   | Layout 2 | `433237a32588`  |
| 1674   | Layout 2 | `433237a32588`  |
| 1668   | Layout 2 | `433237a32588`  |
| 1659   | Layout 2 | `433237a32588`  |
| 1649   | Layout 2 | `433237a32588`  |
| 1642   | Layout 2 | `433237a32588`  |
| 1636   | Layout 2 | `433237a32588`  |
| 1628   | Layout 2 | `433237a32588`  |
| 1622   | Layout 2 | `433237a32588`  |
| 1614   | Layout 2 | `433237a32588`  |
| 1608   | Layout 2 | `433237a32588`  |
| 1602   | Layout 2 | `433237a32588`  |
| 1598   | Layout 2 | `433237a32588`  |
| 1594   | Layout 2 | `433237a32588`  |
| 1590   | Layout 2 | `433237a32588`  |
| 1587   | Layout 2 | `433237a32588`  |
| 1584   | Layout 2 | `433237a32588`  |
| 1579   | Layout 2 | `433237a32588`  |
| 1572   | Layout 2 | `433237a32588`  |
| 1565   | Layout 2 | `433237a32588`  |
| 1559   | Layout 2 | `433237a32588`  |
| 1554   | Layout 2 | `433237a32588`  |
| 1547   | Layout 2 | `433237a32588`  |
| 1537   | Layout 2 | `433237a32588`  |
| 1529   | Layout 2 | `433237a32588`  |
| 1524   | Layout 2 | `433237a32588`  |
| 1519   | Layout 2 | `433237a32588`  |
| 1509   | Layout 2 | `433237a32588`  |
| 1506   | Layout 2 | `433237a32588`  |
| 1504   | Layout 2 | `433237a32588`  |
| 1500   | Layout 2 | `433237a32588`  |
| 1493   | Layout 2 | `433237a32588`  |
| 1489   | Layout 2 | `433237a32588`  |
| 1485   | Layout 2 | `433237a32588`  |
| 1481   | Layout 2 | `433237a32588`  |
| 1474   | Layout 2 | `433237a32588`  |
| 1466   | Layout 2 | `433237a32588`  |
| 1462   | Layout 2 | `433237a32588`  |
| 1459   | Layout 2 | `433237a32588`  |
| 1453   | Layout 2 | `433237a32588`  |
| 1450   | Layout 2 | `433237a32588`  |
| 1445   | Layout 2 | `433237a32588`  |
| 1439   | Layout 2 | `433237a32588`  |
| 1433   | Layout 2 | `433237a32588`  |
| 1430   | Layout 2 | `433237a32588`  |
| 1426   | Layout 2 | `433237a32588`  |
| 1421   | Layout 2 | `433237a32588`  |
| 1417   | Layout 2 | `433237a32588`  |
| 1416   | Layout 2 | `433237a32588`  |
| 1409   | Layout 2 | `433237a32588`  |
| 1405   | Layout 2 | `433237a32588`  |
| 1401   | Layout 2 | `433237a32588`  |
| 1396   | Layout 2 | `433237a32588`  |
| 1391   | Layout 2 | `433237a32588`  |
| 1390   | Layout 2 | `433237a32588`  |
| 1386   | Layout 2 | `433237a32588`  |
| 1381   | Layout 2 | `433237a32588`  |
| 1379   | Layout 2 | `433237a32588`  |
| 1372   | Layout 2 | `433237a32588`  |
| 1366   | Layout 2 | `433237a32588`  |
| 1364   | Layout 2 | `433237a32588`  |
| 1363   | Layout 2 | `433237a32588`  |
| 1360   | Layout 2 | `433237a32588`  |
| 1358   | Layout 2 | `433237a32588`  |
| 1355   | Layout 2 | `433237a32588`  |
| 1351   | Layout 2 | `433237a32588`  |
| 1348   | Layout 2 | `433237a32588`  |
| 1346   | Layout 2 | `433237a32588`  |
| 1341   | Layout 1 | `433237a32588`  |
| 1340   | Layout 1 | `433237a32588`  |
| 1338   | Layout 1 | `433237a32588`  |
| 1335   | Layout 1 | `433237a32588`  |
| 1333   | Layout 1 | `433237a32588`  |
| 1329   | Layout 1 | `433237a32588`  |
| 1327   | Layout 1 | `433237a32588`  |
| 1324   | Layout 1 | `433237a32588`  |
| 1321   | Layout 1 | `433237a32588`  |
| 1319   | Layout 1 | `433237a32588`  |
| 1318   | Layout 1 | `433237a32588`  |
| 1316   | Layout 1 | `433237a32588`  |
| 1313   | Layout 1 | `433237a32588`  |
| 1311   | Layout 1 | `433237a32588`  |
| 1309   | Layout 1 | `433237a32588`  |
| 1304   | Layout 1 | `433237a32588`  |
| 1292   | Layout 1 | `433237a32588`  |
| 1286   | Layout 1 | `433237a32588`  |
| 1280   | Layout 1 | `433237a32588`  |
| 1276   | Layout 1 | `433237a32588`  |
| 1267   | Layout 1 | `433237a32588`  |
| 1261   | Layout 1 | `433237a32588`  |
| 1256   | Layout 1 | `433237a32588`  |
| 1250   | No file  | `433237a32588`  |
| 1246   | No file  | `433237a32588`  |
| 1239   | No file  | `433237a32588`  |
| 1230   | No file  | `433237a32588`  |
| 1226   | No file  | `433237a32588`  |
| 1220   | No file  | `433237a32588`  |
| 1217   | No file  | `433237a32588`  |
| 1211   | No file  | `433237a32588`  |
| 1210   | No file  | `433237a32588`  |
| 1208   | No file  | `433237a32588`  |
| 1203   | No file  | `433237a32588`  |
| 1197   | No file  | `433237a32588`  |
| 1194   | No file  | `433237a32588`  |
| 1192   | No file  | `433237a32588`  |
| 1187   | No file  | `433237a32588`  |
| 1183   | No file  | `433237a32588`  |
| 1177   | No file  | `433237a32588`  |
| 1173   | No file  | `433237a32588`  |
| 1167   | No file  | `433237a32588`  |
| 1164   | No file  | `433237a32588`  |
| 1156   | No file  | `433237a32588`  |
| 1149   | No file  | `433237a32588`  |
| 1144   | No file  | `433237a32588`  |
| 1137   | No file  | `433237a32588`  |
| 1132   | No file  | `433237a32588`  |
| 1127   | No file  | `433237a32588`  |
| 1122   | No file  | `433237a32588`  |
| 1118   | No file  | `433237a32588`  |
| 1114   | No file  | `433237a32588`  |
| 1109   | No file  | `433237a32588`  |
| 1102   | No file  | `433237a32588`  |
| 1096   | No file  | `433237a32588`  |
| 1088   | No file  | `433237a32588`  |
| 1081   | No file  | `433237a32588`  |
| 1076   | No file  | `433237a32588`  |
| 1069   | No file  | `433237a32588`  |
| 1064   | No file  | `433237a32588`  |
| 1058   | No file  | `433237a32588`  |
| 1051   | No file  | `433237a32588`  |
| 1044   | No file  | `433237a32588`  |
| 1036   | No file  | `433237a32588`  |
| 1026   | No file  | `433237a32588`  |
| 1016   | No file  | `433237a32588`  |
| 1009   | No file  | `433237a32588`  |
| 1005   | No file  | `433237a32588`  |
| 1000   | No file  | `433237a32588`  |
| 998    | No file  | `433237a32588`  |
| 990    | No file  | `433237a32588`  |
| 979    | No file  | `433237a32588`  |
| 972    | No file  | `433237a32588`  |
| 963    | No file  | `433237a32588`  |
| 955    | No file  | `433237a32588`  |
| 946    | No file  | `433237a32588`  |
| 938    | No file  | `433237a32588`  |
| 927    | No file  | `433237a32588`  |
| 911    | No file  | `433237a32588`  |
| 904    | No file  | `433237a32588`  |
| 899    | No file  | `433237a32588`  |
| 894    | No file  | `433237a32588`  |
| 885    | No file  | `433237a32588`  |
| 879    | No file  | `433237a32588`  |
| 872    | No file  | `433237a32588`  |
| 864    | No file  | `433237a32588`  |
| 855    | No file  | `433237a32588`  |
| 853    | No file  | `433237a32588`  |
| 845    | No file  | `433237a32588`  |
| 837    | No file  | `433237a32588`  |
| 829    | No file  | `433237a32588`  |
| 822    | No file  | `433237a32588`  |
| 814    | No file  | `433237a32588`  |
| 805    | No file  | `433237a32588`  |
| 794    | No file  | `433237a32588`  |
| 787    | No file  | `433237a32588`  |
| 780    | No file  | `433237a32588`  |
| 771    | No file  | `433237a32588`  |
| 760    | No file  | `433237a32588`  |
| 748    | No file  | `433237a32588`  |
| 741    | No file  | `433237a32588`  |
| 736    | No file  | `433237a32588`  |
| 731    | No file  | `433237a32588`  |
| 723    | No file  | `433237a32588`  |
| 711    | No file  | `433237a32588`  |
| 707    | No file  | `433237a32588`  |
| 697    | No file  | `433237a32588`  |
| 689    | No file  | `433237a32588`  |
| 683    | No file  | `433237a32588`  |
| 678    | No file  | `433237a32588`  |
| 670    | No file  | `433237a32588`  |
| 661    | No file  | `433237a32588`  |
| 656    | No file  | `433237a32588`  |
| 652    | No file  | `433237a32588`  |
| 643    | No file  | `433237a32588`  |
| 637    | No file  | `433237a32588`  |
| 630    | No file  | `433237a32588`  |
| 627    | No file  | `433237a32588`  |
| 621    | No file  | `433237a32588`  |
| 617    | No file  | `433237a32588`  |
| 615    | No file  | `433237a32588`  |
| 606    | No file  | `433237a32588`  |
| 599    | No file  | `433237a32588`  |
| 592    | No file  | `433237a32588`  |
| 586    | No file  | `433237a32588`  |
| 577    | No file  | `433237a32588`  |
| 569    | No file  | `433237a32588`  |
| 561    | No file  | `433237a32588`  |
| 554    | No file  | `433237a32588`  |
| 542    | No file  | `433237a32588`  |
| 532    | No file  | `433237a32588`  |
| 531    | No file  | `433237a32588`  |
| 526    | No file  | `433237a32588`  |
| 521    | No file  | `433237a32588`  |
| 517    | No file  | `433237a32588`  |
| 510    | No file  | `433237a32588`  |
| 508    | No file  | `433237a32588`  |
| 504    | No file  | `433237a32588`  |
| 497    | No file  | `433237a32588`  |
| 491    | No file  | `433237a32588`  |
| 485    | No file  | `433237a32588`  |
| 478    | No file  | `433237a32588`  |
| 472    | No file  | `433237a32588`  |
| 466    | No file  | `433237a32588`  |
| 457    | No file  | `433237a32588`  |
| 452    | No file  | `433237a32588`  |
| 449    | No file  | `433237a32588`  |
| 435    | No file  | `433237a32588`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                                                 |
| ------------------------- | -------- | ------------------------------------------------------------------------------------ |
| `worldmapdecooffset.dbss` | Optional | `key -> (data_offset, data_size)` of every row. The rows can be walked without it     |

All multi-byte values are little-endian.

## Layout 3

### File Layout

No `PABR` magic and no string table: a row count, then the rows back to
back to the end of the file.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 34 bytes + model name)

| Offset                       | Type | Field                            | Notes                                                                 |
| ---------------------------- | ---- | -------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                      | u16  | deco_index                       | Row key, each key once                                                |
| `+0x02`                      | u16  | deco_index_dup                   | Equals `deco_index` on every row. The index file points here          |
| `+0x04`                      | str8 | world_map_object_file            | Model file name (`WorldMap_Valencia_VolcanoCave_02.pam`)              |
| `world_map_object_file+0x00` | f32  | location_x                       | World position                                                        |
| `world_map_object_file+0x04` | f32  | location_y                       | World position, height                                                |
| `world_map_object_file+0x08` | f32  | location_z                       | World position                                                        |
| `world_map_object_file+0x0C` | f32  | scale                            | Percent                                                               |
| `world_map_object_file+0x10` | f32  | rotation                         | Degrees                                                               |
| `world_map_object_file+0x14` | u16  | unknown_world_map_object_file_14 | `1` on every row of every client checked                              |

### `worldmapdecooffset.dbss`

| Offset  | Type              | Field | Notes                                |
| ------- | ----------------- | ----- | ------------------------------------ |
| `+0x00` | u32               | count | Equals the `worldmapdeco.dbss` count |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer, see Offset Row |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes |
| ------- | ---- | ----------- | ----- |
| `+0x00` | u16  | key         | `deco_index` of the row it points at |
| `+0x02` | u32  | data_offset | Row start + 2, at `deco_index_dup` |
| `+0x06` | u32  | data_size   | The row without its leading key |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are not in file order, and each one points at the row with its key.

## Layout 2

The row ends at `rotation`. Only the Row differs from Layout 3.

### Row (variable: 32 bytes + model name)

| Offset                       | Type | Field                 | Notes |
| ---------------------------- | ---- | --------------------- | ----- |
| `+0x00`                      | u16  | deco_index            |       |
| `+0x02`                      | u16  | deco_index_dup        |       |
| `+0x04`                      | str8 | world_map_object_file |       |
| `world_map_object_file+0x00` | f32  | location_x            |       |
| `world_map_object_file+0x04` | f32  | location_y            |       |
| `world_map_object_file+0x08` | f32  | location_z            |       |
| `world_map_object_file+0x0C` | f32  | scale                 |       |
| `world_map_object_file+0x10` | f32  | rotation              |       |

## Layout 1

The key is stored once. `data_offset` of the index points at the row start
here, and `data_size` counts the key.

### Row (variable: 30 bytes + model name)

| Offset                       | Type | Field                 | Notes |
| ---------------------------- | ---- | --------------------- | ----- |
| `+0x00`                      | u16  | deco_index            |       |
| `+0x02`                      | str8 | world_map_object_file |       |
| `world_map_object_file+0x00` | f32  | location_x            |       |
| `world_map_object_file+0x04` | f32  | location_y            |       |
| `world_map_object_file+0x08` | f32  | location_z            |       |
| `world_map_object_file+0x0C` | f32  | scale                 |       |
| `world_map_object_file+0x10` | f32  | rotation              |       |

## Field Names

The names are those of the `.bss` form. The `WorlmapDeco_Table` sheet (sic)
of the version 1784 server datasheets has the columns `Index`,
`WorldMapObjectFile`, `LocationX`, `LocationY`, `LocationZ`, `Rotation` and
`Scale`. On client 1784 490 of 491 rows equal it in every column. Row `403`
has the text `s` as `Rotation` in the sheet and `0` in the file.

## Open Questions

### Trailing U16

`unknown_world_map_object_file_14` came in between clients 2134 and 2138 and
has no column in the version 1784 server sheet. It is the open question of the
[`.bss` form](../bss/worldmapdecostaticstatusmanager_bss.md#trailing-u16).
