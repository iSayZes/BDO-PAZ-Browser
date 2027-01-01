# `interaction.bss` Format

## Purpose

Interactions set on single characters, one row per interaction: the
interaction type, a value the interaction executes and the character key. On client
3474 the file has 2 rows, both `InteractionType_Awake` (`61`) on the two
Mirumok Offin characters (`23751` Mirumok Watcher Offin, `23767` Mirumok
Destroyer Offin) with the value `40414`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes | Records | Row bytes |
| ------ | -------------- | ----------------- | ----- | ------- | --------- |
| 3      | 3561 and later | `interaction.bss` | 46    | 2 Row   | 13        |
| 2      | 805 to 3537    | `interaction.bss` | 42    | 2 Row   | 11        |
| 1      | 517 to 794     | `interaction.bss` | 26    | 2 Row   | 11        |

| Layout | File              | Known         | Unknown    |
| ------ | ----------------- | ------------- | ---------- |
| 3      | `interaction.bss` | 46 B (100.0%) | 0 B (0.0%) |
| 2      | `interaction.bss` | 42 B (100.0%) | 0 B (0.0%) |
| 1      | `interaction.bss` | 26 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `04f97400d004`  |
| 3561   | Layout 3 | `04f97400d004`  |
| 3537   | Layout 2 | `04f97400d004`  |
| 3483   | Layout 2 | `04f97400d004`  |
| 3482   | Layout 2 | `04f97400d004`  |
| 3474   | Layout 2 | `04f97400d004`  |
| 3473   | Layout 2 | `04f97400d004`  |
| 3464   | Layout 2 | `04f97400d004`  |
| 3458   | Layout 2 | `04f97400d004`  |
| 3454   | Layout 2 | `04f97400d004`  |
| 3444   | Layout 2 | `04f97400d004`  |
| 3435   | Layout 2 | `04f97400d004`  |
| 3426   | Layout 2 | `04f97400d004`  |
| 3418   | Layout 2 | `04f97400d004`  |
| 3412   | Layout 2 | `04f97400d004`  |
| 3402   | Layout 2 | `04f97400d004`  |
| 3396   | Layout 2 | `04f97400d004`  |
| 3387   | Layout 2 | `04f97400d004`  |
| 3381   | Layout 2 | `04f97400d004`  |
| 3373   | Layout 2 | `04f97400d004`  |
| 3364   | Layout 2 | `04f97400d004`  |
| 3356   | Layout 2 | `04f97400d004`  |
| 3349   | Layout 2 | `04f97400d004`  |
| 3342   | Layout 2 | `04f97400d004`  |
| 3335   | Layout 2 | `04f97400d004`  |
| 3326   | Layout 2 | `04f97400d004`  |
| 3321   | Layout 2 | `04f97400d004`  |
| 3314   | Layout 2 | `04f97400d004`  |
| 3303   | Layout 2 | `04f97400d004`  |
| 3302   | Layout 2 | `04f97400d004`  |
| 3293   | Layout 2 | `04f97400d004`  |
| 3283   | Layout 2 | `04f97400d004`  |
| 3275   | Layout 2 | `04f97400d004`  |
| 3267   | Layout 2 | `04f97400d004`  |
| 3258   | Layout 2 | `04f97400d004`  |
| 3251   | Layout 2 | `04f97400d004`  |
| 3242   | Layout 2 | `04f97400d004`  |
| 3235   | Layout 2 | `04f97400d004`  |
| 3229   | Layout 2 | `04f97400d004`  |
| 3212   | Layout 2 | `04f97400d004`  |
| 3203   | Layout 2 | `04f97400d004`  |
| 3193   | Layout 2 | `04f97400d004`  |
| 3186   | Layout 2 | `04f97400d004`  |
| 3177   | Layout 2 | `04f97400d004`  |
| 3169   | Layout 2 | `04f97400d004`  |
| 3158   | Layout 2 | `04f97400d004`  |
| 3151   | Layout 2 | `04f97400d004`  |
| 3144   | Layout 2 | `04f97400d004`  |
| 3133   | Layout 2 | `04f97400d004`  |
| 3125   | Layout 2 | `04f97400d004`  |
| 3118   | Layout 2 | `04f97400d004`  |
| 3111   | Layout 2 | `04f97400d004`  |
| 3103   | Layout 2 | `04f97400d004`  |
| 3095   | Layout 2 | `04f97400d004`  |
| 3086   | Layout 2 | `04f97400d004`  |
| 3072   | Layout 2 | `04f97400d004`  |
| 3062   | Layout 2 | `04f97400d004`  |
| 3052   | Layout 2 | `04f97400d004`  |
| 3045   | Layout 2 | `04f97400d004`  |
| 3037   | Layout 2 | `04f97400d004`  |
| 3030   | Layout 2 | `04f97400d004`  |
| 3021   | Layout 2 | `04f97400d004`  |
| 3012   | Layout 2 | `04f97400d004`  |
| 3002   | Layout 2 | `04f97400d004`  |
| 2995   | Layout 2 | `04f97400d004`  |
| 2987   | Layout 2 | `04f97400d004`  |
| 2978   | Layout 2 | `04f97400d004`  |
| 2970   | Layout 2 | `04f97400d004`  |
| 2959   | Layout 2 | `04f97400d004`  |
| 2951   | Layout 2 | `04f97400d004`  |
| 2942   | Layout 2 | `04f97400d004`  |
| 2935   | Layout 2 | `04f97400d004`  |
| 2932   | Layout 2 | `04f97400d004`  |
| 2923   | Layout 2 | `04f97400d004`  |
| 2919   | Layout 2 | `04f97400d004`  |
| 2907   | Layout 2 | `04f97400d004`  |
| 2900   | Layout 2 | `04f97400d004`  |
| 2891   | Layout 2 | `04f97400d004`  |
| 2882   | Layout 2 | `04f97400d004`  |
| 2872   | Layout 2 | `04f97400d004`  |
| 2863   | Layout 2 | `04f97400d004`  |
| 2855   | Layout 2 | `04f97400d004`  |
| 2849   | Layout 2 | `04f97400d004`  |
| 2844   | Layout 2 | `04f97400d004`  |
| 2834   | Layout 2 | `04f97400d004`  |
| 2825   | Layout 2 | `04f97400d004`  |
| 2819   | Layout 2 | `04f97400d004`  |
| 2811   | Layout 2 | `04f97400d004`  |
| 2803   | Layout 2 | `04f97400d004`  |
| 2794   | Layout 2 | `04f97400d004`  |
| 2783   | Layout 2 | `04f97400d004`  |
| 2774   | Layout 2 | `04f97400d004`  |
| 2765   | Layout 2 | `04f97400d004`  |
| 2756   | Layout 2 | `04f97400d004`  |
| 2750   | Layout 2 | `04f97400d004`  |
| 2743   | Layout 2 | `04f97400d004`  |
| 2736   | Layout 2 | `04f97400d004`  |
| 2726   | Layout 2 | `04f97400d004`  |
| 2717   | Layout 2 | `04f97400d004`  |
| 2709   | Layout 2 | `04f97400d004`  |
| 2703   | Layout 2 | `04f97400d004`  |
| 2695   | Layout 2 | `04f97400d004`  |
| 2684   | Layout 2 | `04f97400d004`  |
| 2672   | Layout 2 | `04f97400d004`  |
| 2665   | Layout 2 | `04f97400d004`  |
| 2657   | Layout 2 | `04f97400d004`  |
| 2649   | Layout 2 | `04f97400d004`  |
| 2644   | Layout 2 | `04f97400d004`  |
| 2637   | Layout 2 | `04f97400d004`  |
| 2629   | Layout 2 | `04f97400d004`  |
| 2619   | Layout 2 | `04f97400d004`  |
| 2612   | Layout 2 | `04f97400d004`  |
| 2606   | Layout 2 | `04f97400d004`  |
| 2602   | Layout 2 | `04f97400d004`  |
| 2601   | Layout 2 | `04f97400d004`  |
| 2592   | Layout 2 | `04f97400d004`  |
| 2583   | Layout 2 | `04f97400d004`  |
| 2575   | Layout 2 | `04f97400d004`  |
| 2567   | Layout 2 | `04f97400d004`  |
| 2560   | Layout 2 | `04f97400d004`  |
| 2553   | Layout 2 | `04f97400d004`  |
| 2545   | Layout 2 | `04f97400d004`  |
| 2538   | Layout 2 | `04f97400d004`  |
| 2529   | Layout 2 | `04f97400d004`  |
| 2519   | Layout 2 | `04f97400d004`  |
| 2513   | Layout 2 | `04f97400d004`  |
| 2510   | Layout 2 | `04f97400d004`  |
| 2507   | Layout 2 | `04f97400d004`  |
| 2503   | Layout 2 | `04f97400d004`  |
| 2498   | Layout 2 | `04f97400d004`  |
| 2492   | Layout 2 | `04f97400d004`  |
| 2487   | Layout 2 | `04f97400d004`  |
| 2480   | Layout 2 | `04f97400d004`  |
| 2474   | Layout 2 | `04f97400d004`  |
| 2468   | Layout 2 | `04f97400d004`  |
| 2460   | Layout 2 | `04f97400d004`  |
| 2453   | Layout 2 | `04f97400d004`  |
| 2444   | Layout 2 | `04f97400d004`  |
| 2438   | Layout 2 | `04f97400d004`  |
| 2434   | Layout 2 | `04f97400d004`  |
| 2429   | Layout 2 | `04f97400d004`  |
| 2421   | Layout 2 | `04f97400d004`  |
| 2414   | Layout 2 | `04f97400d004`  |
| 2407   | Layout 2 | `04f97400d004`  |
| 2401   | Layout 2 | `04f97400d004`  |
| 2397   | Layout 2 | `04f97400d004`  |
| 2393   | Layout 2 | `04f97400d004`  |
| 2384   | Layout 2 | `04f97400d004`  |
| 2378   | Layout 2 | `04f97400d004`  |
| 2372   | Layout 2 | `04f97400d004`  |
| 2358   | Layout 2 | `04f97400d004`  |
| 2352   | Layout 2 | `04f97400d004`  |
| 2347   | Layout 2 | `04f97400d004`  |
| 2343   | Layout 2 | `04f97400d004`  |
| 2335   | Layout 2 | `04f97400d004`  |
| 2327   | Layout 2 | `04f97400d004`  |
| 2324   | Layout 2 | `04f97400d004`  |
| 2319   | Layout 2 | `04f97400d004`  |
| 2313   | Layout 2 | `04f97400d004`  |
| 2308   | Layout 2 | `04f97400d004`  |
| 2302   | Layout 2 | `04f97400d004`  |
| 2295   | Layout 2 | `04f97400d004`  |
| 2290   | Layout 2 | `04f97400d004`  |
| 2284   | Layout 2 | `04f97400d004`  |
| 2276   | Layout 2 | `04f97400d004`  |
| 2269   | Layout 2 | `04f97400d004`  |
| 2259   | Layout 2 | `04f97400d004`  |
| 2250   | Layout 2 | `04f97400d004`  |
| 2243   | Layout 2 | `04f97400d004`  |
| 2235   | Layout 2 | `04f97400d004`  |
| 2229   | Layout 2 | `04f97400d004`  |
| 2224   | Layout 2 | `04f97400d004`  |
| 2218   | Layout 2 | `04f97400d004`  |
| 2215   | Layout 2 | `04f97400d004`  |
| 2207   | Layout 2 | `04f97400d004`  |
| 2203   | Layout 2 | `04f97400d004`  |
| 2196   | Layout 2 | `04f97400d004`  |
| 2192   | Layout 2 | `04f97400d004`  |
| 2189   | Layout 2 | `04f97400d004`  |
| 2183   | Layout 2 | `04f97400d004`  |
| 2179   | Layout 2 | `04f97400d004`  |
| 2171   | Layout 2 | `04f97400d004`  |
| 2163   | Layout 2 | `04f97400d004`  |
| 2156   | Layout 2 | `04f97400d004`  |
| 2151   | Layout 2 | `04f97400d004`  |
| 2147   | Layout 2 | `04f97400d004`  |
| 2142   | Layout 2 | `04f97400d004`  |
| 2138   | Layout 2 | `04f97400d004`  |
| 2134   | Layout 2 | `04f97400d004`  |
| 2130   | Layout 2 | `04f97400d004`  |
| 2122   | Layout 2 | `04f97400d004`  |
| 2107   | Layout 2 | `04f97400d004`  |
| 2098   | Layout 2 | `04f97400d004`  |
| 2089   | Layout 2 | `04f97400d004`  |
| 2081   | Layout 2 | `04f97400d004`  |
| 2073   | Layout 2 | `04f97400d004`  |
| 2067   | Layout 2 | `04f97400d004`  |
| 2063   | Layout 2 | `04f97400d004`  |
| 2059   | Layout 2 | `04f97400d004`  |
| 2052   | Layout 2 | `04f97400d004`  |
| 2044   | Layout 2 | `04f97400d004`  |
| 2039   | Layout 2 | `04f97400d004`  |
| 2032   | Layout 2 | `04f97400d004`  |
| 2025   | Layout 2 | `04f97400d004`  |
| 2011   | Layout 2 | `04f97400d004`  |
| 2005   | Layout 2 | `04f97400d004`  |
| 2000   | Layout 2 | `04f97400d004`  |
| 1996   | Layout 2 | `04f97400d004`  |
| 1991   | Layout 2 | `04f97400d004`  |
| 1985   | Layout 2 | `04f97400d004`  |
| 1980   | Layout 2 | `04f97400d004`  |
| 1969   | Layout 2 | `04f97400d004`  |
| 1964   | Layout 2 | `04f97400d004`  |
| 1958   | Layout 2 | `04f97400d004`  |
| 1950   | Layout 2 | `04f97400d004`  |
| 1945   | Layout 2 | `04f97400d004`  |
| 1937   | Layout 2 | `04f97400d004`  |
| 1933   | Layout 2 | `04f97400d004`  |
| 1927   | Layout 2 | `04f97400d004`  |
| 1921   | Layout 2 | `04f97400d004`  |
| 1914   | Layout 2 | `04f97400d004`  |
| 1908   | Layout 2 | `04f97400d004`  |
| 1897   | Layout 2 | `04f97400d004`  |
| 1892   | Layout 2 | `04f97400d004`  |
| 1886   | Layout 2 | `04f97400d004`  |
| 1881   | Layout 2 | `04f97400d004`  |
| 1871   | Layout 2 | `04f97400d004`  |
| 1866   | Layout 2 | `04f97400d004`  |
| 1862   | Layout 2 | `04f97400d004`  |
| 1854   | Layout 2 | `04f97400d004`  |
| 1846   | Layout 2 | `04f97400d004`  |
| 1838   | Layout 2 | `04f97400d004`  |
| 1832   | Layout 2 | `04f97400d004`  |
| 1826   | Layout 2 | `04f97400d004`  |
| 1822   | Layout 2 | `04f97400d004`  |
| 1818   | Layout 2 | `04f97400d004`  |
| 1804   | Layout 2 | `04f97400d004`  |
| 1794   | Layout 2 | `04f97400d004`  |
| 1790   | Layout 2 | `04f97400d004`  |
| 1784   | Layout 2 | `04f97400d004`  |
| 1774   | Layout 2 | `04f97400d004`  |
| 1771   | Layout 2 | `04f97400d004`  |
| 1762   | Layout 2 | `04f97400d004`  |
| 1759   | Layout 2 | `04f97400d004`  |
| 1754   | Layout 2 | `04f97400d004`  |
| 1749   | Layout 2 | `04f97400d004`  |
| 1743   | Layout 2 | `04f97400d004`  |
| 1737   | Layout 2 | `04f97400d004`  |
| 1731   | Layout 2 | `04f97400d004`  |
| 1725   | Layout 2 | `04f97400d004`  |
| 1717   | Layout 2 | `04f97400d004`  |
| 1710   | Layout 2 | `04f97400d004`  |
| 1704   | Layout 2 | `04f97400d004`  |
| 1698   | Layout 2 | `04f97400d004`  |
| 1690   | Layout 2 | `04f97400d004`  |
| 1685   | Layout 2 | `04f97400d004`  |
| 1680   | Layout 2 | `04f97400d004`  |
| 1674   | Layout 2 | `04f97400d004`  |
| 1668   | Layout 2 | `04f97400d004`  |
| 1659   | Layout 2 | `04f97400d004`  |
| 1649   | Layout 2 | `04f97400d004`  |
| 1642   | Layout 2 | `04f97400d004`  |
| 1636   | Layout 2 | `04f97400d004`  |
| 1628   | Layout 2 | `04f97400d004`  |
| 1622   | Layout 2 | `04f97400d004`  |
| 1614   | Layout 2 | `04f97400d004`  |
| 1608   | Layout 2 | `04f97400d004`  |
| 1602   | Layout 2 | `04f97400d004`  |
| 1598   | Layout 2 | `04f97400d004`  |
| 1594   | Layout 2 | `04f97400d004`  |
| 1590   | Layout 2 | `04f97400d004`  |
| 1587   | Layout 2 | `04f97400d004`  |
| 1584   | Layout 2 | `04f97400d004`  |
| 1579   | Layout 2 | `04f97400d004`  |
| 1572   | Layout 2 | `04f97400d004`  |
| 1565   | Layout 2 | `04f97400d004`  |
| 1559   | Layout 2 | `04f97400d004`  |
| 1554   | Layout 2 | `04f97400d004`  |
| 1547   | Layout 2 | `04f97400d004`  |
| 1537   | Layout 2 | `04f97400d004`  |
| 1529   | Layout 2 | `04f97400d004`  |
| 1524   | Layout 2 | `04f97400d004`  |
| 1519   | Layout 2 | `04f97400d004`  |
| 1509   | Layout 2 | `04f97400d004`  |
| 1506   | Layout 2 | `04f97400d004`  |
| 1504   | Layout 2 | `04f97400d004`  |
| 1500   | Layout 2 | `04f97400d004`  |
| 1493   | Layout 2 | `04f97400d004`  |
| 1489   | Layout 2 | `04f97400d004`  |
| 1485   | Layout 2 | `04f97400d004`  |
| 1481   | Layout 2 | `04f97400d004`  |
| 1474   | Layout 2 | `04f97400d004`  |
| 1466   | Layout 2 | `04f97400d004`  |
| 1462   | Layout 2 | `04f97400d004`  |
| 1459   | Layout 2 | `04f97400d004`  |
| 1453   | Layout 2 | `04f97400d004`  |
| 1450   | Layout 2 | `04f97400d004`  |
| 1445   | Layout 2 | `04f97400d004`  |
| 1439   | Layout 2 | `04f97400d004`  |
| 1433   | Layout 2 | `04f97400d004`  |
| 1430   | Layout 2 | `04f97400d004`  |
| 1426   | Layout 2 | `04f97400d004`  |
| 1421   | Layout 2 | `04f97400d004`  |
| 1417   | Layout 2 | `04f97400d004`  |
| 1416   | Layout 2 | `04f97400d004`  |
| 1409   | Layout 2 | `04f97400d004`  |
| 1405   | Layout 2 | `04f97400d004`  |
| 1401   | Layout 2 | `04f97400d004`  |
| 1396   | Layout 2 | `04f97400d004`  |
| 1391   | Layout 2 | `04f97400d004`  |
| 1390   | Layout 2 | `04f97400d004`  |
| 1386   | Layout 2 | `04f97400d004`  |
| 1381   | Layout 2 | `04f97400d004`  |
| 1379   | Layout 2 | `04f97400d004`  |
| 1372   | Layout 2 | `04f97400d004`  |
| 1366   | Layout 2 | `04f97400d004`  |
| 1364   | Layout 2 | `04f97400d004`  |
| 1363   | Layout 2 | `04f97400d004`  |
| 1360   | Layout 2 | `04f97400d004`  |
| 1358   | Layout 2 | `04f97400d004`  |
| 1355   | Layout 2 | `04f97400d004`  |
| 1351   | Layout 2 | `04f97400d004`  |
| 1348   | Layout 2 | `04f97400d004`  |
| 1346   | Layout 2 | `04f97400d004`  |
| 1341   | Layout 2 | `04f97400d004`  |
| 1340   | Layout 2 | `04f97400d004`  |
| 1338   | Layout 2 | `04f97400d004`  |
| 1335   | Layout 2 | `04f97400d004`  |
| 1333   | Layout 2 | `04f97400d004`  |
| 1329   | Layout 2 | `04f97400d004`  |
| 1327   | Layout 2 | `04f97400d004`  |
| 1324   | Layout 2 | `04f97400d004`  |
| 1321   | Layout 2 | `04f97400d004`  |
| 1319   | Layout 2 | `04f97400d004`  |
| 1318   | Layout 2 | `04f97400d004`  |
| 1316   | Layout 2 | `04f97400d004`  |
| 1313   | Layout 2 | `04f97400d004`  |
| 1311   | Layout 2 | `04f97400d004`  |
| 1309   | Layout 2 | `04f97400d004`  |
| 1304   | Layout 2 | `04f97400d004`  |
| 1292   | Layout 2 | `04f97400d004`  |
| 1286   | Layout 2 | `04f97400d004`  |
| 1280   | Layout 2 | `04f97400d004`  |
| 1276   | Layout 2 | `04f97400d004`  |
| 1267   | Layout 2 | `04f97400d004`  |
| 1261   | Layout 2 | `04f97400d004`  |
| 1256   | Layout 2 | `04f97400d004`  |
| 1250   | Layout 2 | `04f97400d004`  |
| 1246   | Layout 2 | `04f97400d004`  |
| 1239   | Layout 2 | `04f97400d004`  |
| 1230   | Layout 2 | `04f97400d004`  |
| 1226   | Layout 2 | `04f97400d004`  |
| 1220   | Layout 2 | `04f97400d004`  |
| 1217   | Layout 2 | `04f97400d004`  |
| 1211   | Layout 2 | `04f97400d004`  |
| 1210   | Layout 2 | `04f97400d004`  |
| 1208   | Layout 2 | `04f97400d004`  |
| 1203   | Layout 2 | `04f97400d004`  |
| 1197   | Layout 2 | `04f97400d004`  |
| 1194   | Layout 2 | `04f97400d004`  |
| 1192   | Layout 2 | `04f97400d004`  |
| 1187   | Layout 2 | `04f97400d004`  |
| 1183   | Layout 2 | `04f97400d004`  |
| 1177   | Layout 2 | `04f97400d004`  |
| 1173   | Layout 2 | `04f97400d004`  |
| 1167   | Layout 2 | `04f97400d004`  |
| 1164   | Layout 2 | `04f97400d004`  |
| 1156   | Layout 2 | `04f97400d004`  |
| 1149   | Layout 2 | `04f97400d004`  |
| 1144   | Layout 2 | `04f97400d004`  |
| 1137   | Layout 2 | `04f97400d004`  |
| 1132   | Layout 2 | `04f97400d004`  |
| 1127   | Layout 2 | `04f97400d004`  |
| 1122   | Layout 2 | `04f97400d004`  |
| 1118   | Layout 2 | `04f97400d004`  |
| 1114   | Layout 2 | `04f97400d004`  |
| 1109   | Layout 2 | `04f97400d004`  |
| 1102   | Layout 2 | `04f97400d004`  |
| 1096   | Layout 2 | `04f97400d004`  |
| 1088   | Layout 2 | `04f97400d004`  |
| 1081   | Layout 2 | `04f97400d004`  |
| 1076   | Layout 2 | `04f97400d004`  |
| 1069   | Layout 2 | `04f97400d004`  |
| 1064   | Layout 2 | `04f97400d004`  |
| 1058   | Layout 2 | `04f97400d004`  |
| 1051   | Layout 2 | `04f97400d004`  |
| 1044   | Layout 2 | `04f97400d004`  |
| 1036   | Layout 2 | `04f97400d004`  |
| 1026   | Layout 2 | `04f97400d004`  |
| 1016   | Layout 2 | `04f97400d004`  |
| 1009   | Layout 2 | `04f97400d004`  |
| 1005   | Layout 2 | `04f97400d004`  |
| 1000   | Layout 2 | `04f97400d004`  |
| 998    | Layout 2 | `04f97400d004`  |
| 990    | Layout 2 | `04f97400d004`  |
| 979    | Layout 2 | `04f97400d004`  |
| 972    | Layout 2 | `04f97400d004`  |
| 963    | Layout 2 | `04f97400d004`  |
| 955    | Layout 2 | `04f97400d004`  |
| 946    | Layout 2 | `04f97400d004`  |
| 938    | Layout 2 | `04f97400d004`  |
| 927    | Layout 2 | `04f97400d004`  |
| 911    | Layout 2 | `04f97400d004`  |
| 904    | Layout 2 | `04f97400d004`  |
| 899    | Layout 2 | `04f97400d004`  |
| 894    | Layout 2 | `04f97400d004`  |
| 885    | Layout 2 | `04f97400d004`  |
| 879    | Layout 2 | `04f97400d004`  |
| 872    | Layout 2 | `04f97400d004`  |
| 864    | Layout 2 | `04f97400d004`  |
| 855    | Layout 2 | `04f97400d004`  |
| 853    | Layout 2 | `04f97400d004`  |
| 845    | Layout 2 | `04f97400d004`  |
| 837    | Layout 2 | `04f97400d004`  |
| 829    | Layout 2 | `04f97400d004`  |
| 822    | Layout 2 | `04f97400d004`  |
| 814    | Layout 2 | `04f97400d004`  |
| 805    | Layout 2 | `04f97400d004`  |
| 794    | Layout 1 | `04f97400d004`  |
| 787    | Layout 1 | `04f97400d004`  |
| 780    | Layout 1 | `04f97400d004`  |
| 771    | Layout 1 | `04f97400d004`  |
| 760    | Layout 1 | `04f97400d004`  |
| 748    | Layout 1 | `04f97400d004`  |
| 741    | Layout 1 | `04f97400d004`  |
| 736    | Layout 1 | `04f97400d004`  |
| 731    | Layout 1 | `04f97400d004`  |
| 723    | Layout 1 | `04f97400d004`  |
| 711    | Layout 1 | `04f97400d004`  |
| 707    | Layout 1 | `04f97400d004`  |
| 697    | Layout 1 | `04f97400d004`  |
| 689    | Layout 1 | `04f97400d004`  |
| 683    | Layout 1 | `04f97400d004`  |
| 678    | Layout 1 | `04f97400d004`  |
| 670    | Layout 1 | `04f97400d004`  |
| 661    | Layout 1 | `04f97400d004`  |
| 656    | Layout 1 | `04f97400d004`  |
| 652    | Layout 1 | `04f97400d004`  |
| 643    | Layout 1 | `04f97400d004`  |
| 637    | Layout 1 | `04f97400d004`  |
| 630    | Layout 1 | `04f97400d004`  |
| 627    | Layout 1 | `04f97400d004`  |
| 621    | Layout 1 | `04f97400d004`  |
| 617    | Layout 1 | `04f97400d004`  |
| 615    | Layout 1 | `04f97400d004`  |
| 606    | Layout 1 | `04f97400d004`  |
| 599    | Layout 1 | `04f97400d004`  |
| 592    | Layout 1 | `04f97400d004`  |
| 586    | Layout 1 | `04f97400d004`  |
| 577    | Layout 1 | `04f97400d004`  |
| 569    | Layout 1 | `04f97400d004`  |
| 561    | Layout 1 | `04f97400d004`  |
| 554    | Layout 1 | `04f97400d004`  |
| 542    | Layout 1 | `04f97400d004`  |
| 532    | Layout 1 | `04f97400d004`  |
| 531    | Layout 1 | `04f97400d004`  |
| 526    | Layout 1 | `04f97400d004`  |
| 521    | Layout 1 | `04f97400d004`  |
| 517    | Layout 1 | `04f97400d004`  |
| 510    | No file  | `04f97400d004`  |
| 508    | No file  | `04f97400d004`  |
| 504    | No file  | `04f97400d004`  |
| 497    | No file  | `04f97400d004`  |
| 491    | No file  | `04f97400d004`  |
| 485    | No file  | `04f97400d004`  |
| 478    | No file  | `04f97400d004`  |
| 472    | No file  | `04f97400d004`  |
| 466    | No file  | `04f97400d004`  |
| 457    | No file  | `04f97400d004`  |
| 452    | No file  | `04f97400d004`  |
| 449    | No file  | `04f97400d004`  |
| 435    | No file  | `04f97400d004`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                            |
| --------------------- | -------- | ------------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6     |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type            | Field        | Notes                                                      |
| ------------------- | --------------- | ------------ | ---------------------------------------------------------- |
| `+0x00`             | char[4]         | magic        | ASCII `PABR`                                               |
| `+0x04`             | u32             | row_count    | Number of rows                                             |
| `+0x08`             | Row[row_count]  | rows         | See Row; byte-packed                                       |
| `rows+0x00`         | String Table    | string_table | See String Table                                           |
| `string_table+0x00` | u32             | table_start  | Offset of the string table, where `rows` ends              |
| `string_table+0x04` | u32             | zero         | Always `0`                                                 |

### Row (13 bytes)

| Offset  | Type | Field            | Notes                                                                    |
| ------- | ---- | ---------------- | ------------------------------------------------------------------------ |
| `+0x00` | u8   | interaction_type | `CppEnums.InteractionType` value; see Interaction Types                   |
| `+0x01` | u32  | condition        | A number, not a string reference; `0` on every row, the empty `Condition` cell of the sheet |
| `+0x05` | u32  | execute          | Item key the interaction uses; `40414` on every row, see Notes           |
| `+0x09` | u32  | character_key    | `characterstatic.dbss` key; the handler shows its LOC type 6 name         |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 2

`character_key` is a u16.

### Row (11 bytes)

| Offset  | Type | Field            | Notes                                                                    |
| ------- | ---- | ---------------- | ------------------------------------------------------------------------ |
| `+0x00` | u8   | interaction_type | |
| `+0x01` | u32  | condition | |
| `+0x05` | u32  | execute | |
| `+0x09` | u16  | character_key | |

## Layout 1

The same rows without the PABR frame: the file ends after the last row.

### File Layout

| Offset  | Type           | Field     | Notes |
| ------- | -------------- | --------- | ----- |
| `+0x00` | u32            | row_count | |
| `+0x04` | Row[row_count] | rows      | The Row of Layout 2 |

## Interaction Types

`interaction_type` is the client's `CppEnums.InteractionType`
(`global_define_cpp_enum.luac`, client 3474), `InteractionType_GamePlay`
`0` to `InteractionType_ImmediatelySwapCharacter` `76`. The only value in
the file:

| Value | Lua name                |
| ----- | ----------------------- |
| `61`  | `InteractionType_Awake` |

## Field Names

The names follow the `Interaction_Table` sheet of the version 1784 server
datasheets, also in that server's `DataSheet_Interaction.xlsm`:
`InteractionType`, `Condition`, `Excute` and `CharacterKey`, in this order.
Its 2 rows (`61`, `<NULL>`, `40414`, `23751` and `61`, `<NULL>`, `40414`,
`23767`) equal the 2 rows of the client 1784 file value by value, and the
client 1784 file is byte for byte a private server's compiled
`binary/interaction.bss`. `execute` spells out the sheet's `Excute`. The
`Condition` column is `<NULL>` on both rows, so its width and place are
checked in the game code of client 1784: a u8 type, then a u32 condition.
Earlier versions of this doc read a u32 type and a u8 `unknown_04`. The
column comments in the workbook belong to another sheet (`0: 퀘스트 전용`, a
dungeon and a desert prison).

## Notes

- Raw bytes on clients 1230 to 3474:
  `50 41 42 52 02 00 00 00 3D 00 00 00 00 DE 9D 00 00 C7 5C 3D 00 00 00 00 DE 9D 00 00 D7 5C 00 00 00 00 1E 00 00 00 00 00 00 00`
  (42 bytes). Clients 517 to 794 hold the count and the same two rows.
- `40414` is the item "[Guild] Ancient Contract: Mirumok Watcher" (LOC type
  0) and the skill "Final Damage 400%+Debuff" (LOC type 10, `skill.dbss`
  skill 40414 level 1). The `charactersimply.bss` interaction condition of
  both characters is `getitemcount(40414,0)>0;` (see
  [charactersimply](charactersimply_bss.md)), so the interaction needs that
  item. The item's own description (LOC type 0, 40414, `str_id4` 1) says
  "It awakens Guild Raid Bosses Mirumok Watcher Offin and Mirumok Destroyer
  Offin", the two characters of the file with `InteractionType_Awake`, so
  `execute` is the item. In game the quest that gives it reads "Talk to the
  Trembling Spirit NPC at Mirumok Ruins to complete the quest and receive
  the item". The handler shows the item's name and icon next to the key.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/tables.py`, one row
  per row of the file.

## Open Questions

### What a Set `condition` Holds

Both rows store `0` on every client, so nothing shows what a set number refers to.
