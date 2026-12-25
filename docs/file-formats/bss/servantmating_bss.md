# `servantmating.bss` Format

## Purpose

Horse breeding grade table: one row per band of the parents' average grade,
with the lowest and highest grade a foal of that band can get. Client 3474
adds the Imperial Steed and the band's chance to breed it (Breeding
Results). On client 3474 the file has 34 rows, keys 1 to 36 without 29 and
30.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records       | Row bytes |
| ------ | -------------- | -------------------------- | ----- | ------------- | --------- |
| 3      | 3561 and later | `servantmating.bss`        | 752   | 34 Row        | 22        |
| 2      | 2794 to 3537   | `servantmating.bss`        | 684   | 34 Row        | 20        |
| 1      | 435 to 794     | `servantmating.bss`        | 298   | 21 Row        | 14        |
| 1      | 1346 to 2460   | `servantmating.dbss`       | 340   | 24 Row        | 14        |
| 1      | 1346 to 2460   | `servantmatingoffset.dbss` | 292   | 24 Offset Row | 12        |

| Layout | File                       | Known          | Unknown    |
| ------ | -------------------------- | -------------- | ---------- |
| 3      | `servantmating.bss`        | 752 B (100.0%) | 0 B (0.0%) |
| 2      | `servantmating.bss`        | 684 B (100.0%) | 0 B (0.0%) |
| 1      | `servantmating.bss`        | 298 B (100.0%) | 0 B (0.0%) |
| 1      | `servantmating.dbss`       | 340 B (100.0%) | 0 B (0.0%) |
| 1      | `servantmatingoffset.dbss` | 292 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `7fe547757524`  |
| 3537   | Layout 2             | `7fe547757524`  |
| 3483   | Layout 2             | `7fe547757524`  |
| 3482   | Layout 2             | `7fe547757524`  |
| 3474   | Layout 2             | `7fe547757524`  |
| 3473   | Layout 2             | `7fe547757524`  |
| 3464   | Layout 2             | `7fe547757524`  |
| 3458   | Layout 2             | `7fe547757524`  |
| 3454   | Layout 2             | `7fe547757524`  |
| 3444   | Layout 2             | `7fe547757524`  |
| 3435   | Layout 2             | `7fe547757524`  |
| 3426   | Layout 2             | `7fe547757524`  |
| 3418   | Layout 2             | `7fe547757524`  |
| 3412   | Layout 2             | `7fe547757524`  |
| 3402   | Layout 2             | `7fe547757524`  |
| 3396   | Layout 2             | `7fe547757524`  |
| 3387   | Layout 2             | `7fe547757524`  |
| 3381   | Layout 2             | `7fe547757524`  |
| 3373   | Layout 2             | `7fe547757524`  |
| 3364   | Layout 2             | `7fe547757524`  |
| 3356   | Layout 2             | `7fe547757524`  |
| 3349   | Layout 2             | `7fe547757524`  |
| 3342   | Layout 2             | `7fe547757524`  |
| 3335   | Layout 2             | `7fe547757524`  |
| 3326   | Layout 2             | `7fe547757524`  |
| 3321   | Layout 2             | `7fe547757524`  |
| 3314   | Layout 2             | `7fe547757524`  |
| 3303   | Layout 2             | `7fe547757524`  |
| 3302   | Layout 2             | `7fe547757524`  |
| 3293   | Layout 2             | `7fe547757524`  |
| 3283   | Layout 2             | `7fe547757524`  |
| 3275   | Layout 2             | `7fe547757524`  |
| 3267   | Layout 2             | `7fe547757524`  |
| 3258   | Layout 2             | `7fe547757524`  |
| 3251   | Layout 2             | `7fe547757524`  |
| 3242   | Layout 2             | `7fe547757524`  |
| 3235   | Layout 2             | `7fe547757524`  |
| 3229   | Layout 2             | `7fe547757524`  |
| 3212   | Layout 2             | `7fe547757524`  |
| 3203   | Layout 2             | `7fe547757524`  |
| 3193   | Layout 2             | `7fe547757524`  |
| 3186   | Layout 2             | `7fe547757524`  |
| 3177   | Layout 2             | `7fe547757524`  |
| 3169   | Layout 2             | `7fe547757524`  |
| 3158   | Layout 2             | `7fe547757524`  |
| 3151   | Layout 2             | `7fe547757524`  |
| 3144   | Layout 2             | `7fe547757524`  |
| 3133   | Layout 2             | `7fe547757524`  |
| 3125   | Layout 2             | `7fe547757524`  |
| 3118   | Layout 2             | `7fe547757524`  |
| 3111   | Layout 2             | `7fe547757524`  |
| 3103   | Layout 2             | `7fe547757524`  |
| 3095   | Layout 2             | `7fe547757524`  |
| 3086   | Layout 2             | `7fe547757524`  |
| 3072   | Layout 2             | `7fe547757524`  |
| 3062   | Layout 2             | `7fe547757524`  |
| 3052   | Layout 2             | `7fe547757524`  |
| 3045   | Layout 2             | `7fe547757524`  |
| 3037   | Layout 2             | `7fe547757524`  |
| 3030   | Layout 2             | `7fe547757524`  |
| 3021   | Layout 2             | `7fe547757524`  |
| 3012   | Layout 2             | `7fe547757524`  |
| 3002   | Layout 2             | `7fe547757524`  |
| 2995   | Layout 2             | `7fe547757524`  |
| 2987   | Layout 2             | `7fe547757524`  |
| 2978   | Layout 2             | `7fe547757524`  |
| 2970   | Layout 2             | `7fe547757524`  |
| 2959   | Layout 2             | `7fe547757524`  |
| 2951   | Layout 2             | `7fe547757524`  |
| 2942   | Layout 2             | `7fe547757524`  |
| 2935   | Layout 2             | `7fe547757524`  |
| 2932   | Layout 2             | `7fe547757524`  |
| 2923   | Layout 2             | `7fe547757524`  |
| 2919   | Layout 2             | `7fe547757524`  |
| 2907   | Layout 2             | `7fe547757524`  |
| 2900   | Layout 2             | `7fe547757524`  |
| 2891   | Layout 2             | `7fe547757524`  |
| 2882   | Layout 2             | `7fe547757524`  |
| 2872   | Layout 2             | `7fe547757524`  |
| 2863   | Layout 2             | `7fe547757524`  |
| 2855   | Layout 2             | `7fe547757524`  |
| 2849   | Layout 2             | `7fe547757524`  |
| 2844   | Layout 2             | `7fe547757524`  |
| 2834   | Layout 2             | `7fe547757524`  |
| 2825   | Layout 2             | `7fe547757524`  |
| 2819   | Layout 2             | `7fe547757524`  |
| 2811   | Layout 2             | `7fe547757524`  |
| 2803   | Layout 2             | `7fe547757524`  |
| 2794   | Layout 2             | `7fe547757524`  |
| 2783   | No documented layout | `7fe547757524`  |
| 2774   | No documented layout | `7fe547757524`  |
| 2765   | No documented layout | `7fe547757524`  |
| 2756   | No documented layout | `7fe547757524`  |
| 2750   | No documented layout | `7fe547757524`  |
| 2743   | No documented layout | `7fe547757524`  |
| 2736   | No documented layout | `7fe547757524`  |
| 2726   | No documented layout | `7fe547757524`  |
| 2717   | No documented layout | `7fe547757524`  |
| 2709   | No documented layout | `7fe547757524`  |
| 2703   | No documented layout | `7fe547757524`  |
| 2695   | No documented layout | `7fe547757524`  |
| 2684   | No documented layout | `7fe547757524`  |
| 2672   | No documented layout | `7fe547757524`  |
| 2665   | No documented layout | `7fe547757524`  |
| 2657   | No documented layout | `7fe547757524`  |
| 2649   | No documented layout | `7fe547757524`  |
| 2644   | No documented layout | `7fe547757524`  |
| 2637   | No documented layout | `7fe547757524`  |
| 2629   | No documented layout | `7fe547757524`  |
| 2619   | No documented layout | `7fe547757524`  |
| 2612   | No documented layout | `7fe547757524`  |
| 2606   | No documented layout | `7fe547757524`  |
| 2602   | No documented layout | `7fe547757524`  |
| 2601   | No documented layout | `7fe547757524`  |
| 2592   | No documented layout | `7fe547757524`  |
| 2583   | No documented layout | `7fe547757524`  |
| 2575   | No documented layout | `7fe547757524`  |
| 2567   | No documented layout | `7fe547757524`  |
| 2560   | No documented layout | `7fe547757524`  |
| 2553   | No documented layout | `7fe547757524`  |
| 2545   | No documented layout | `7fe547757524`  |
| 2538   | No documented layout | `7fe547757524`  |
| 2529   | No documented layout | `7fe547757524`  |
| 2519   | No documented layout | `7fe547757524`  |
| 2513   | No documented layout | `7fe547757524`  |
| 2510   | No documented layout | `7fe547757524`  |
| 2507   | No documented layout | `7fe547757524`  |
| 2503   | No documented layout | `7fe547757524`  |
| 2498   | No documented layout | `7fe547757524`  |
| 2492   | No documented layout | `7fe547757524`  |
| 2487   | No documented layout | `7fe547757524`  |
| 2480   | No documented layout | `7fe547757524`  |
| 2474   | No documented layout | `7fe547757524`  |
| 2468   | No documented layout | `7fe547757524`  |
| 2460   | Layout 1             | `7fe547757524`  |
| 2453   | Layout 1             | `7fe547757524`  |
| 2444   | Layout 1             | `7fe547757524`  |
| 2438   | Layout 1             | `7fe547757524`  |
| 2434   | Layout 1             | `7fe547757524`  |
| 2429   | Layout 1             | `7fe547757524`  |
| 2421   | Layout 1             | `7fe547757524`  |
| 2414   | Layout 1             | `7fe547757524`  |
| 2407   | Layout 1             | `7fe547757524`  |
| 2401   | Layout 1             | `7fe547757524`  |
| 2397   | Layout 1             | `7fe547757524`  |
| 2393   | Layout 1             | `7fe547757524`  |
| 2384   | Layout 1             | `7fe547757524`  |
| 2378   | Layout 1             | `7fe547757524`  |
| 2372   | Layout 1             | `7fe547757524`  |
| 2358   | Layout 1             | `7fe547757524`  |
| 2352   | Layout 1             | `7fe547757524`  |
| 2347   | Layout 1             | `7fe547757524`  |
| 2343   | Layout 1             | `7fe547757524`  |
| 2335   | Layout 1             | `7fe547757524`  |
| 2327   | Layout 1             | `7fe547757524`  |
| 2324   | Layout 1             | `7fe547757524`  |
| 2319   | Layout 1             | `7fe547757524`  |
| 2313   | Layout 1             | `7fe547757524`  |
| 2308   | Layout 1             | `7fe547757524`  |
| 2302   | Layout 1             | `7fe547757524`  |
| 2295   | Layout 1             | `7fe547757524`  |
| 2290   | Layout 1             | `7fe547757524`  |
| 2284   | Layout 1             | `7fe547757524`  |
| 2276   | Layout 1             | `7fe547757524`  |
| 2269   | Layout 1             | `7fe547757524`  |
| 2259   | Layout 1             | `7fe547757524`  |
| 2250   | Layout 1             | `7fe547757524`  |
| 2243   | Layout 1             | `7fe547757524`  |
| 2235   | Layout 1             | `7fe547757524`  |
| 2229   | Layout 1             | `7fe547757524`  |
| 2224   | Layout 1             | `7fe547757524`  |
| 2218   | Layout 1             | `7fe547757524`  |
| 2215   | Layout 1             | `7fe547757524`  |
| 2207   | Layout 1             | `7fe547757524`  |
| 2203   | Layout 1             | `7fe547757524`  |
| 2196   | Layout 1             | `7fe547757524`  |
| 2192   | Layout 1             | `7fe547757524`  |
| 2189   | Layout 1             | `7fe547757524`  |
| 2183   | Layout 1             | `7fe547757524`  |
| 2179   | Layout 1             | `7fe547757524`  |
| 2171   | Layout 1             | `7fe547757524`  |
| 2163   | Layout 1             | `7fe547757524`  |
| 2156   | Layout 1             | `7fe547757524`  |
| 2151   | Layout 1             | `7fe547757524`  |
| 2147   | Layout 1             | `7fe547757524`  |
| 2142   | Layout 1             | `7fe547757524`  |
| 2138   | Layout 1             | `7fe547757524`  |
| 2134   | Layout 1             | `7fe547757524`  |
| 2130   | Layout 1             | `7fe547757524`  |
| 2122   | Layout 1             | `7fe547757524`  |
| 2107   | Layout 1             | `7fe547757524`  |
| 2098   | Layout 1             | `7fe547757524`  |
| 2089   | Layout 1             | `7fe547757524`  |
| 2081   | Layout 1             | `7fe547757524`  |
| 2073   | Layout 1             | `7fe547757524`  |
| 2067   | Layout 1             | `7fe547757524`  |
| 2063   | Layout 1             | `7fe547757524`  |
| 2059   | Layout 1             | `7fe547757524`  |
| 2052   | Layout 1             | `7fe547757524`  |
| 2044   | Layout 1             | `7fe547757524`  |
| 2039   | Layout 1             | `7fe547757524`  |
| 2032   | Layout 1             | `7fe547757524`  |
| 2025   | Layout 1             | `7fe547757524`  |
| 2011   | Layout 1             | `7fe547757524`  |
| 2005   | Layout 1             | `7fe547757524`  |
| 2000   | Layout 1             | `7fe547757524`  |
| 1996   | Layout 1             | `7fe547757524`  |
| 1991   | Layout 1             | `7fe547757524`  |
| 1985   | Layout 1             | `7fe547757524`  |
| 1980   | Layout 1             | `7fe547757524`  |
| 1969   | Layout 1             | `7fe547757524`  |
| 1964   | Layout 1             | `7fe547757524`  |
| 1958   | Layout 1             | `7fe547757524`  |
| 1950   | Layout 1             | `7fe547757524`  |
| 1945   | Layout 1             | `7fe547757524`  |
| 1937   | Layout 1             | `7fe547757524`  |
| 1933   | Layout 1             | `7fe547757524`  |
| 1927   | Layout 1             | `7fe547757524`  |
| 1921   | Layout 1             | `7fe547757524`  |
| 1914   | Layout 1             | `7fe547757524`  |
| 1908   | Layout 1             | `7fe547757524`  |
| 1897   | Layout 1             | `7fe547757524`  |
| 1892   | Layout 1             | `7fe547757524`  |
| 1886   | Layout 1             | `7fe547757524`  |
| 1881   | Layout 1             | `7fe547757524`  |
| 1871   | Layout 1             | `7fe547757524`  |
| 1866   | Layout 1             | `7fe547757524`  |
| 1862   | Layout 1             | `7fe547757524`  |
| 1854   | Layout 1             | `7fe547757524`  |
| 1846   | Layout 1             | `7fe547757524`  |
| 1838   | Layout 1             | `7fe547757524`  |
| 1832   | Layout 1             | `7fe547757524`  |
| 1826   | Layout 1             | `7fe547757524`  |
| 1822   | Layout 1             | `7fe547757524`  |
| 1818   | Layout 1             | `7fe547757524`  |
| 1804   | Layout 1             | `7fe547757524`  |
| 1794   | Layout 1             | `7fe547757524`  |
| 1790   | Layout 1             | `7fe547757524`  |
| 1784   | Layout 1             | `7fe547757524`  |
| 1774   | Layout 1             | `7fe547757524`  |
| 1771   | Layout 1             | `7fe547757524`  |
| 1762   | Layout 1             | `7fe547757524`  |
| 1759   | Layout 1             | `7fe547757524`  |
| 1754   | Layout 1             | `7fe547757524`  |
| 1749   | Layout 1             | `7fe547757524`  |
| 1743   | Layout 1             | `7fe547757524`  |
| 1737   | Layout 1             | `7fe547757524`  |
| 1731   | Layout 1             | `7fe547757524`  |
| 1725   | Layout 1             | `7fe547757524`  |
| 1717   | Layout 1             | `7fe547757524`  |
| 1710   | Layout 1             | `7fe547757524`  |
| 1704   | Layout 1             | `7fe547757524`  |
| 1698   | Layout 1             | `7fe547757524`  |
| 1690   | Layout 1             | `7fe547757524`  |
| 1685   | Layout 1             | `7fe547757524`  |
| 1680   | Layout 1             | `7fe547757524`  |
| 1674   | Layout 1             | `7fe547757524`  |
| 1668   | Layout 1             | `7fe547757524`  |
| 1659   | Layout 1             | `7fe547757524`  |
| 1649   | Layout 1             | `7fe547757524`  |
| 1642   | Layout 1             | `7fe547757524`  |
| 1636   | Layout 1             | `7fe547757524`  |
| 1628   | Layout 1             | `7fe547757524`  |
| 1622   | Layout 1             | `7fe547757524`  |
| 1614   | Layout 1             | `7fe547757524`  |
| 1608   | Layout 1             | `7fe547757524`  |
| 1602   | Layout 1             | `7fe547757524`  |
| 1598   | Layout 1             | `7fe547757524`  |
| 1594   | Layout 1             | `7fe547757524`  |
| 1590   | Layout 1             | `7fe547757524`  |
| 1587   | Layout 1             | `7fe547757524`  |
| 1584   | Layout 1             | `7fe547757524`  |
| 1579   | Layout 1             | `7fe547757524`  |
| 1572   | Layout 1             | `7fe547757524`  |
| 1565   | Layout 1             | `7fe547757524`  |
| 1559   | Layout 1             | `7fe547757524`  |
| 1554   | Layout 1             | `7fe547757524`  |
| 1547   | Layout 1             | `7fe547757524`  |
| 1537   | Layout 1             | `7fe547757524`  |
| 1529   | Layout 1             | `7fe547757524`  |
| 1524   | Layout 1             | `7fe547757524`  |
| 1519   | Layout 1             | `7fe547757524`  |
| 1509   | Layout 1             | `7fe547757524`  |
| 1506   | Layout 1             | `7fe547757524`  |
| 1504   | Layout 1             | `7fe547757524`  |
| 1500   | Layout 1             | `7fe547757524`  |
| 1493   | Layout 1             | `7fe547757524`  |
| 1489   | Layout 1             | `7fe547757524`  |
| 1485   | Layout 1             | `7fe547757524`  |
| 1481   | Layout 1             | `7fe547757524`  |
| 1474   | Layout 1             | `7fe547757524`  |
| 1466   | Layout 1             | `7fe547757524`  |
| 1462   | Layout 1             | `7fe547757524`  |
| 1459   | Layout 1             | `7fe547757524`  |
| 1453   | Layout 1             | `7fe547757524`  |
| 1450   | Layout 1             | `7fe547757524`  |
| 1445   | Layout 1             | `7fe547757524`  |
| 1439   | Layout 1             | `7fe547757524`  |
| 1433   | Layout 1             | `7fe547757524`  |
| 1430   | Layout 1             | `7fe547757524`  |
| 1426   | Layout 1             | `7fe547757524`  |
| 1421   | Layout 1             | `7fe547757524`  |
| 1417   | Layout 1             | `7fe547757524`  |
| 1416   | Layout 1             | `7fe547757524`  |
| 1409   | Layout 1             | `7fe547757524`  |
| 1405   | Layout 1             | `7fe547757524`  |
| 1401   | Layout 1             | `7fe547757524`  |
| 1396   | Layout 1             | `7fe547757524`  |
| 1391   | Layout 1             | `7fe547757524`  |
| 1390   | Layout 1             | `7fe547757524`  |
| 1386   | Layout 1             | `7fe547757524`  |
| 1381   | Layout 1             | `7fe547757524`  |
| 1379   | Layout 1             | `7fe547757524`  |
| 1372   | Layout 1             | `7fe547757524`  |
| 1366   | Layout 1             | `7fe547757524`  |
| 1364   | Layout 1             | `7fe547757524`  |
| 1363   | Layout 1             | `7fe547757524`  |
| 1360   | Layout 1             | `7fe547757524`  |
| 1358   | Layout 1             | `7fe547757524`  |
| 1355   | Layout 1             | `7fe547757524`  |
| 1351   | Layout 1             | `7fe547757524`  |
| 1348   | Layout 1             | `7fe547757524`  |
| 1346   | Layout 1             | `7fe547757524`  |
| 1341   | No documented layout | `7fe547757524`  |
| 1340   | No documented layout | `7fe547757524`  |
| 1338   | No documented layout | `7fe547757524`  |
| 1335   | No documented layout | `7fe547757524`  |
| 1333   | No documented layout | `7fe547757524`  |
| 1329   | No documented layout | `7fe547757524`  |
| 1327   | No documented layout | `7fe547757524`  |
| 1324   | No documented layout | `7fe547757524`  |
| 1321   | No documented layout | `7fe547757524`  |
| 1319   | No documented layout | `7fe547757524`  |
| 1318   | No documented layout | `7fe547757524`  |
| 1316   | No documented layout | `7fe547757524`  |
| 1313   | No documented layout | `7fe547757524`  |
| 1311   | No documented layout | `7fe547757524`  |
| 1309   | No documented layout | `7fe547757524`  |
| 1304   | No documented layout | `7fe547757524`  |
| 1292   | No documented layout | `7fe547757524`  |
| 1286   | No documented layout | `7fe547757524`  |
| 1280   | No documented layout | `7fe547757524`  |
| 1276   | No documented layout | `7fe547757524`  |
| 1267   | No documented layout | `7fe547757524`  |
| 1261   | No documented layout | `7fe547757524`  |
| 1256   | No documented layout | `7fe547757524`  |
| 1250   | No documented layout | `7fe547757524`  |
| 1246   | No documented layout | `7fe547757524`  |
| 1239   | No documented layout | `7fe547757524`  |
| 1230   | No documented layout | `7fe547757524`  |
| 1226   | No documented layout | `7fe547757524`  |
| 1220   | No documented layout | `7fe547757524`  |
| 1217   | No documented layout | `7fe547757524`  |
| 1211   | No documented layout | `7fe547757524`  |
| 1210   | No documented layout | `7fe547757524`  |
| 1208   | No documented layout | `7fe547757524`  |
| 1203   | No documented layout | `7fe547757524`  |
| 1197   | No documented layout | `7fe547757524`  |
| 1194   | No documented layout | `7fe547757524`  |
| 1192   | No documented layout | `7fe547757524`  |
| 1187   | No documented layout | `7fe547757524`  |
| 1183   | No documented layout | `7fe547757524`  |
| 1177   | No documented layout | `7fe547757524`  |
| 1173   | No documented layout | `7fe547757524`  |
| 1167   | No documented layout | `7fe547757524`  |
| 1164   | No documented layout | `7fe547757524`  |
| 1156   | No documented layout | `7fe547757524`  |
| 1149   | No documented layout | `7fe547757524`  |
| 1144   | No documented layout | `7fe547757524`  |
| 1137   | No documented layout | `7fe547757524`  |
| 1132   | No documented layout | `7fe547757524`  |
| 1127   | No documented layout | `7fe547757524`  |
| 1122   | No documented layout | `7fe547757524`  |
| 1118   | No documented layout | `7fe547757524`  |
| 1114   | No documented layout | `7fe547757524`  |
| 1109   | No documented layout | `7fe547757524`  |
| 1102   | No documented layout | `7fe547757524`  |
| 1096   | No documented layout | `7fe547757524`  |
| 1088   | No documented layout | `7fe547757524`  |
| 1081   | No documented layout | `7fe547757524`  |
| 1076   | No documented layout | `7fe547757524`  |
| 1069   | No documented layout | `7fe547757524`  |
| 1064   | No documented layout | `7fe547757524`  |
| 1058   | No documented layout | `7fe547757524`  |
| 1051   | No documented layout | `7fe547757524`  |
| 1044   | No documented layout | `7fe547757524`  |
| 1036   | No documented layout | `7fe547757524`  |
| 1026   | No documented layout | `7fe547757524`  |
| 1016   | No documented layout | `7fe547757524`  |
| 1009   | No documented layout | `7fe547757524`  |
| 1005   | No documented layout | `7fe547757524`  |
| 1000   | No documented layout | `7fe547757524`  |
| 998    | No documented layout | `7fe547757524`  |
| 990    | No documented layout | `7fe547757524`  |
| 979    | No documented layout | `7fe547757524`  |
| 972    | No documented layout | `7fe547757524`  |
| 963    | No documented layout | `7fe547757524`  |
| 955    | No documented layout | `7fe547757524`  |
| 946    | No documented layout | `7fe547757524`  |
| 938    | No documented layout | `7fe547757524`  |
| 927    | No documented layout | `7fe547757524`  |
| 911    | No documented layout | `7fe547757524`  |
| 904    | No documented layout | `7fe547757524`  |
| 899    | No documented layout | `7fe547757524`  |
| 894    | No documented layout | `7fe547757524`  |
| 885    | No documented layout | `7fe547757524`  |
| 879    | No documented layout | `7fe547757524`  |
| 872    | No documented layout | `7fe547757524`  |
| 864    | No documented layout | `7fe547757524`  |
| 855    | No documented layout | `7fe547757524`  |
| 853    | No documented layout | `7fe547757524`  |
| 845    | No documented layout | `7fe547757524`  |
| 837    | No documented layout | `7fe547757524`  |
| 829    | No documented layout | `7fe547757524`  |
| 822    | No documented layout | `7fe547757524`  |
| 814    | No documented layout | `7fe547757524`  |
| 805    | No documented layout | `7fe547757524`  |
| 794    | Layout 1             | `7fe547757524`  |
| 787    | Layout 1             | `7fe547757524`  |
| 780    | Layout 1             | `7fe547757524`  |
| 771    | Layout 1             | `7fe547757524`  |
| 760    | Layout 1             | `7fe547757524`  |
| 748    | Layout 1             | `7fe547757524`  |
| 741    | Layout 1             | `7fe547757524`  |
| 736    | Layout 1             | `7fe547757524`  |
| 731    | Layout 1             | `7fe547757524`  |
| 723    | Layout 1             | `7fe547757524`  |
| 711    | Layout 1             | `7fe547757524`  |
| 707    | Layout 1             | `7fe547757524`  |
| 697    | Layout 1             | `7fe547757524`  |
| 689    | Layout 1             | `7fe547757524`  |
| 683    | Layout 1             | `7fe547757524`  |
| 678    | Layout 1             | `7fe547757524`  |
| 670    | Layout 1             | `7fe547757524`  |
| 661    | Layout 1             | `7fe547757524`  |
| 656    | Layout 1             | `7fe547757524`  |
| 652    | Layout 1             | `7fe547757524`  |
| 643    | Layout 1             | `7fe547757524`  |
| 637    | Layout 1             | `7fe547757524`  |
| 630    | Layout 1             | `7fe547757524`  |
| 627    | Layout 1             | `7fe547757524`  |
| 621    | Layout 1             | `7fe547757524`  |
| 617    | Layout 1             | `7fe547757524`  |
| 615    | Layout 1             | `7fe547757524`  |
| 606    | Layout 1             | `7fe547757524`  |
| 599    | Layout 1             | `7fe547757524`  |
| 592    | Layout 1             | `7fe547757524`  |
| 586    | Layout 1             | `7fe547757524`  |
| 577    | Layout 1             | `7fe547757524`  |
| 569    | Layout 1             | `7fe547757524`  |
| 561    | Layout 1             | `7fe547757524`  |
| 554    | Layout 1             | `7fe547757524`  |
| 542    | Layout 1             | `7fe547757524`  |
| 532    | Layout 1             | `7fe547757524`  |
| 531    | Layout 1             | `7fe547757524`  |
| 526    | Layout 1             | `7fe547757524`  |
| 521    | Layout 1             | `7fe547757524`  |
| 517    | Layout 1             | `7fe547757524`  |
| 510    | Layout 1             | `7fe547757524`  |
| 508    | Layout 1             | `7fe547757524`  |
| 504    | Layout 1             | `7fe547757524`  |
| 497    | Layout 1             | `7fe547757524`  |
| 491    | Layout 1             | `7fe547757524`  |
| 485    | Layout 1             | `7fe547757524`  |
| 478    | Layout 1             | `7fe547757524`  |
| 472    | Layout 1             | `7fe547757524`  |
| 466    | Layout 1             | `7fe547757524`  |
| 457    | Layout 1             | `7fe547757524`  |
| 452    | Layout 1             | `7fe547757524`  |
| 449    | Layout 1             | `7fe547757524`  |
| 435    | Layout 1             | `7fe547757524`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role |
| ---------------------------- | -------- | ---- |
| `languagedata_en.loc`        | Optional | The Imperial Steed's name (LOC type 6, `str_id1` = `imperial_steed_character_id`) |
| `characterstaticoffset.dbss` | Optional | Every `characterstatic.dbss` key, so an `imperial_steed_character_id` without a row shows as plain text instead of a link |

Client 1784 ships the table as `servantmating.dbss` with the index
`servantmatingoffset.dbss` (Layout 1).

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `imperial_steed_character_id`, a character key, to a u32.

### File Layout

| Offset  | Type       | Field | Notes                                   |
| ------- | ---------- | ----- | --------------------------------------- |
| `+0x00` | u32        | count | 34 on client 3474                       |
| `+0x04` | Row[count] | rows  | `count` rows of 22 bytes, ending at EOF |

### Row (22 bytes)

| Offset  | Type | Field            | Notes |
| ------- | ---- | ---------------- | ----- |
| `+0x00` | u32  | key              | Band index; not in key order (36 to 32, 15 to 1, 31 to 16 on client 3474) |
| `+0x04` | u32  | key_dup          | Equals `key` on every row |
| `+0x08` | u16  | average_grade    | Lower end of the band: 0 to 1,150 in steps of 50 for keys 1 to 24, then 1,160 to 1,250 in steps of 10 (client 3474) |
| `+0x0A` | u16  | result_max_grade | 520 to 660 on client 3474 |
| `+0x0C` | u16  | result_min_grade | 460 to 615 on client 3474 |
| `+0x0E` | u32  | imperial_steed_character_id | 31594 on every row (client 3474), the Imperial Steed in `servant.bss` |
| `+0x12` | u32  | imperial_steed_rate | Millionths: 1,600 (0.16%) to 70,000 (7%), rising with `average_grade` (client 3474) |

## Layout 2

`imperial_steed_character_id` is a u16.

### Row (20 bytes)

| Offset  | Type | Field            | Notes |
| ------- | ---- | ---------------- | ----- |
| `+0x00` | u32  | key | |
| `+0x04` | u32  | key_dup | |
| `+0x08` | u16  | average_grade | |
| `+0x0A` | u16  | result_max_grade | |
| `+0x0C` | u16  | result_min_grade | |
| `+0x0E` | u16  | imperial_steed_character_id | |
| `+0x10` | u32  | imperial_steed_rate | |

## Layout 1

### `servantmating.dbss`

| Offset  | Type       | Field | Notes                                   |
| ------- | ---------- | ----- | --------------------------------------- |
| `+0x00` | u32        | count | 24 on client 1784                       |
| `+0x04` | Row[count] | rows  | `count` rows of 14 bytes, ending at EOF |

### Row (14 bytes)

| Offset  | Type | Field            | Notes |
| ------- | ---- | ---------------- | ----- |
| `+0x00` | u32  | key              | 15 down to 1, then 24 down to 16 |
| `+0x04` | u32  | key_dup          | Equals `key` on every row |
| `+0x08` | u16  | average_grade    | |
| `+0x0A` | u16  | result_max_grade | |
| `+0x0C` | u16  | result_min_grade | |

### `servantmatingoffset.dbss`

| Offset  | Type              | Field   | Notes                           |
| ------- | ----------------- | ------- | ------------------------------- |
| `+0x00` | u32               | count   | Equals the `servantmating.dbss` count |
| `+0x04` | Offset Row[count] | entries | `count` entries of 12 bytes     |

### Offset Row (12 bytes)

| Offset  | Type | Field  | Notes                                               |
| ------- | ---- | ------ | --------------------------------------------------- |
| `+0x00` | u32  | key    | The row's `key`                                     |
| `+0x04` | u32  | offset | Where the row's `key_dup` starts, 4 bytes into the row |
| `+0x08` | u32  | size   | 10 on every entry: the row from `key_dup` on        |

## Breeding Results

Checked in game on client 3474 (2026-10-20) in the Horse Growth Info
Breed/Exchange Calculator with a tier 8 mare of grade 650 (9890) and a
stallion that puts the pair in band key 12 (`average_grade` 550,
`result_min_grade` 462, `result_max_grade` 535, `imperial_steed_rate`
3,200, the only band with that rate):

- The result grid holds 40 horses in pairs of 2.037% (mare) and 2.963%
  (stallion). `servant.bss` has exactly 40 breeding-result horses
  (`is_mating_result` 1) with a `grade` from 462 to 535: 20 tier 6 mares
  and 20 tier 6 stallions, at grades 490 and 520.
- Under the heading Imperial Steed it shows one mare at 0.32%: 3,200
  millionths, `imperial_steed_rate` of the band. 31594 is a mare
  (`is_male` 0); the calculators' horse list shows it with 31565 under the
  same heading.

The 40 pair chances add up to 100% without the Imperial Steed's 0.32%. How
the client splits mare and stallion chances (40.74% to 59.26% of each
pair here) is not in this file.

## Field Names

The names follow the `ServantMating_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784 (24 rows, `Index`, `AverageGrade`,
`ResultMinGrade`, `ResultMaxGrade`), matched value by value:

| Column | Field | Equal (client 1784) | Equal (client 3474) |
| ------ | ----- | ------------------- | ------------------- |
| `Index` | `key` | 24 of 24 | 24 of 24 |
| `AverageGrade` | `average_grade` | 24 | 24 |
| `ResultMaxGrade` | `result_max_grade` | 24 | 10 |
| `ResultMinGrade` | `result_min_grade` | 24 | 8 |

The client 3474 misses are rebalances: band 15 (average 700) gives 468 to
600 against 435 to 600 on client 1784, and keys 1 to 11 all give 460 to 520
where client 1784 starts at 155 to 166. The 2016 `gc::ServantMatingStaticStatus`
holds `_key`, `_grade`, `_gradeByMin` and `_gradeByMax`; the file stores the
maximum before the minimum. The sheet has no column for
`imperial_steed_character_id` and `imperial_steed_rate`; their names come
from the in-game check in Breeding Results.
