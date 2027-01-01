# `itemimprovement.dbss` Format

## Purpose

Gear Reform (`LUA_IMPROVEMENT_TITLE` "Reform"): the Black Spirit window where
a piece of gear and a reform stone turn into the next grade of that gear. A
record names the result and the gear it is made from, and a reform group that
ties it to the stones of
[`itemimprovementsource.dbss`](itemimprovementsource_dbss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                         | Bytes   | Records         | Row bytes               |
| ------ | -------------- | ---------------------------- | ------- | --------------- | ----------------------- |
| 4      | 2507 and later | `itemimprovement.dbss`       | 176,285 | 3,949 Record    | 29 to 45, 45 on average |
| 4      | 2507 and later | `itemimprovementoffset.dbss` | 47,392  | 3,949 Index Row | 12                      |
| 3      | 1346 to 2498   | `itemimprovement.dbss`       | 121,142 | 3,274 Record    | 37                      |
| 3      | 1346 to 2498   | `itemimprovementoffset.dbss` | 39,292  | 3,274 Index Row | 12                      |
| 2      | 1396 to 1445   | `itemimprovement.dbss`       | 16,268  | 428 Record      | 38                      |
| 2      | 1396 to 1445   | `itemimprovementoffset.dbss` | 5,140   | 428 Index Row   | 12                      |
| 1      | 1280 to 1341   | `itemimprovement.dbss`       | 9,343   | 283 Record      | 33                      |
| 1      | 1280 to 1341   | `itemimprovementoffset.dbss` | 3,400   | 283 Index Row   | 12                      |

| Layout | File                         | Known              | Unknown      |
| ------ | ---------------------------- | ------------------ | ------------ |
| 4      | `itemimprovement.dbss`       | 176,285 B (100.0%) | 0 B (0.0%)   |
| 4      | `itemimprovementoffset.dbss` | 47,392 B (100.0%)  | 0 B (0.0%)   |
| 3      | `itemimprovement.dbss`       | 121,142 B (100.0%) | 0 B (0.0%)   |
| 3      | `itemimprovementoffset.dbss` | 39,292 B (100.0%)  | 0 B (0.0%)   |
| 2      | `itemimprovement.dbss`       | 15,840 B (97.4%)   | 428 B (2.6%) |
| 2      | `itemimprovementoffset.dbss` | 5,140 B (100.0%)   | 0 B (0.0%)   |
| 1      | `itemimprovement.dbss`       | 9,343 B (100.0%)   | 0 B (0.0%)   |
| 1      | `itemimprovementoffset.dbss` | 3,400 B (100.0%)   | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 4             | `362743d13668`  |
| 3561   | Layout 4             | `362743d13668`  |
| 3537   | Layout 4             | `362743d13668`  |
| 3483   | Layout 4             | `362743d13668`  |
| 3482   | Layout 4             | `362743d13668`  |
| 3474   | Layout 4             | `362743d13668`  |
| 3473   | Layout 4             | `362743d13668`  |
| 3464   | Layout 4             | `362743d13668`  |
| 3458   | Layout 4             | `362743d13668`  |
| 3454   | Layout 4             | `362743d13668`  |
| 3444   | Layout 4             | `362743d13668`  |
| 3435   | Layout 4             | `362743d13668`  |
| 3426   | Layout 4             | `362743d13668`  |
| 3418   | Layout 4             | `362743d13668`  |
| 3412   | Layout 4             | `362743d13668`  |
| 3402   | Layout 4             | `362743d13668`  |
| 3396   | Layout 4             | `362743d13668`  |
| 3387   | Layout 4             | `362743d13668`  |
| 3381   | Layout 4             | `362743d13668`  |
| 3373   | Layout 4             | `362743d13668`  |
| 3364   | Layout 4             | `362743d13668`  |
| 3356   | Layout 4             | `362743d13668`  |
| 3349   | Layout 4             | `362743d13668`  |
| 3342   | Layout 4             | `362743d13668`  |
| 3335   | Layout 4             | `362743d13668`  |
| 3326   | Layout 4             | `362743d13668`  |
| 3321   | Layout 4             | `362743d13668`  |
| 3314   | Layout 4             | `362743d13668`  |
| 3303   | Layout 4             | `362743d13668`  |
| 3302   | Layout 4             | `362743d13668`  |
| 3293   | Layout 4             | `362743d13668`  |
| 3283   | Layout 4             | `362743d13668`  |
| 3275   | Layout 4             | `362743d13668`  |
| 3267   | Layout 4             | `362743d13668`  |
| 3258   | Layout 4             | `362743d13668`  |
| 3251   | Layout 4             | `362743d13668`  |
| 3242   | Layout 4             | `362743d13668`  |
| 3235   | Layout 4             | `362743d13668`  |
| 3229   | Layout 4             | `362743d13668`  |
| 3212   | Layout 4             | `362743d13668`  |
| 3203   | Layout 4             | `362743d13668`  |
| 3193   | Layout 4             | `362743d13668`  |
| 3186   | Layout 4             | `362743d13668`  |
| 3177   | Layout 4             | `362743d13668`  |
| 3169   | Layout 4             | `362743d13668`  |
| 3158   | Layout 4             | `362743d13668`  |
| 3151   | Layout 4             | `362743d13668`  |
| 3144   | Layout 4             | `362743d13668`  |
| 3133   | Layout 4             | `362743d13668`  |
| 3125   | Layout 4             | `362743d13668`  |
| 3118   | Layout 4             | `362743d13668`  |
| 3111   | Layout 4             | `362743d13668`  |
| 3103   | Layout 4             | `362743d13668`  |
| 3095   | Layout 4             | `362743d13668`  |
| 3086   | Layout 4             | `362743d13668`  |
| 3072   | Layout 4             | `362743d13668`  |
| 3062   | Layout 4             | `362743d13668`  |
| 3052   | Layout 4             | `362743d13668`  |
| 3045   | Layout 4             | `362743d13668`  |
| 3037   | Layout 4             | `362743d13668`  |
| 3030   | Layout 4             | `362743d13668`  |
| 3021   | Layout 4             | `362743d13668`  |
| 3012   | Layout 4             | `362743d13668`  |
| 3002   | Layout 4             | `362743d13668`  |
| 2995   | Layout 4             | `362743d13668`  |
| 2987   | Layout 4             | `362743d13668`  |
| 2978   | Layout 4             | `362743d13668`  |
| 2970   | Layout 4             | `362743d13668`  |
| 2959   | Layout 4             | `362743d13668`  |
| 2951   | Layout 4             | `362743d13668`  |
| 2942   | Layout 4             | `362743d13668`  |
| 2935   | Layout 4             | `362743d13668`  |
| 2932   | Layout 4             | `362743d13668`  |
| 2923   | Layout 4             | `362743d13668`  |
| 2919   | Layout 4             | `362743d13668`  |
| 2907   | Layout 4             | `362743d13668`  |
| 2900   | Layout 4             | `362743d13668`  |
| 2891   | Layout 4             | `362743d13668`  |
| 2882   | Layout 4             | `362743d13668`  |
| 2872   | Layout 4             | `362743d13668`  |
| 2863   | Layout 4             | `362743d13668`  |
| 2855   | Layout 4             | `362743d13668`  |
| 2849   | Layout 4             | `362743d13668`  |
| 2844   | Layout 4             | `362743d13668`  |
| 2834   | Layout 4             | `362743d13668`  |
| 2825   | Layout 4             | `362743d13668`  |
| 2819   | Layout 4             | `362743d13668`  |
| 2811   | Layout 4             | `362743d13668`  |
| 2803   | Layout 4             | `362743d13668`  |
| 2794   | Layout 4             | `362743d13668`  |
| 2783   | Layout 4             | `362743d13668`  |
| 2774   | Layout 4             | `362743d13668`  |
| 2765   | Layout 4             | `362743d13668`  |
| 2756   | Layout 4             | `362743d13668`  |
| 2750   | Layout 4             | `362743d13668`  |
| 2743   | Layout 4             | `362743d13668`  |
| 2736   | Layout 4             | `362743d13668`  |
| 2726   | Layout 4             | `362743d13668`  |
| 2717   | Layout 4             | `362743d13668`  |
| 2709   | Layout 4             | `362743d13668`  |
| 2703   | Layout 4             | `362743d13668`  |
| 2695   | Layout 4             | `362743d13668`  |
| 2684   | Layout 4             | `362743d13668`  |
| 2672   | Layout 4             | `362743d13668`  |
| 2665   | Layout 4             | `362743d13668`  |
| 2657   | Layout 4             | `362743d13668`  |
| 2649   | Layout 4             | `362743d13668`  |
| 2644   | Layout 4             | `362743d13668`  |
| 2637   | Layout 4             | `362743d13668`  |
| 2629   | Layout 4             | `362743d13668`  |
| 2619   | Layout 4             | `362743d13668`  |
| 2612   | Layout 4             | `362743d13668`  |
| 2606   | Layout 4             | `362743d13668`  |
| 2602   | Layout 4             | `362743d13668`  |
| 2601   | Layout 4             | `362743d13668`  |
| 2592   | Layout 4             | `362743d13668`  |
| 2583   | Layout 4             | `362743d13668`  |
| 2575   | Layout 4             | `362743d13668`  |
| 2567   | Layout 4             | `362743d13668`  |
| 2560   | Layout 4             | `362743d13668`  |
| 2553   | Layout 4             | `362743d13668`  |
| 2545   | Layout 4             | `362743d13668`  |
| 2538   | Layout 4             | `362743d13668`  |
| 2529   | Layout 4             | `362743d13668`  |
| 2519   | Layout 4             | `362743d13668`  |
| 2513   | Layout 4             | `362743d13668`  |
| 2510   | Layout 4             | `362743d13668`  |
| 2507   | Layout 4             | `362743d13668`  |
| 2503   | No documented layout | `362743d13668`  |
| 2498   | Layout 3             | `362743d13668`  |
| 2492   | Layout 3             | `362743d13668`  |
| 2487   | Layout 3             | `362743d13668`  |
| 2480   | Layout 3             | `362743d13668`  |
| 2474   | Layout 3             | `362743d13668`  |
| 2468   | Layout 3             | `362743d13668`  |
| 2460   | Layout 3             | `362743d13668`  |
| 2453   | Layout 3             | `362743d13668`  |
| 2444   | Layout 3             | `362743d13668`  |
| 2438   | Layout 3             | `362743d13668`  |
| 2434   | Layout 3             | `362743d13668`  |
| 2429   | Layout 3             | `362743d13668`  |
| 2421   | Layout 3             | `362743d13668`  |
| 2414   | Layout 3             | `362743d13668`  |
| 2407   | Layout 3             | `362743d13668`  |
| 2401   | Layout 3             | `362743d13668`  |
| 2397   | Layout 3             | `362743d13668`  |
| 2393   | Layout 3             | `362743d13668`  |
| 2384   | Layout 3             | `362743d13668`  |
| 2378   | Layout 3             | `362743d13668`  |
| 2372   | Layout 3             | `362743d13668`  |
| 2358   | Layout 3             | `362743d13668`  |
| 2352   | Layout 3             | `362743d13668`  |
| 2347   | Layout 3             | `362743d13668`  |
| 2343   | Layout 3             | `362743d13668`  |
| 2335   | Layout 3             | `362743d13668`  |
| 2327   | Layout 3             | `362743d13668`  |
| 2324   | Layout 3             | `362743d13668`  |
| 2319   | Layout 3             | `362743d13668`  |
| 2313   | Layout 3             | `362743d13668`  |
| 2308   | Layout 3             | `362743d13668`  |
| 2302   | Layout 3             | `362743d13668`  |
| 2295   | Layout 3             | `362743d13668`  |
| 2290   | Layout 3             | `362743d13668`  |
| 2284   | Layout 3             | `362743d13668`  |
| 2276   | Layout 3             | `362743d13668`  |
| 2269   | Layout 3             | `362743d13668`  |
| 2259   | Layout 3             | `362743d13668`  |
| 2250   | Layout 3             | `362743d13668`  |
| 2243   | Layout 3             | `362743d13668`  |
| 2235   | Layout 3             | `362743d13668`  |
| 2229   | Layout 3             | `362743d13668`  |
| 2224   | Layout 3             | `362743d13668`  |
| 2218   | Layout 3             | `362743d13668`  |
| 2215   | Layout 3             | `362743d13668`  |
| 2207   | Layout 3             | `362743d13668`  |
| 2203   | Layout 3             | `362743d13668`  |
| 2196   | Layout 3             | `362743d13668`  |
| 2192   | Layout 3             | `362743d13668`  |
| 2189   | Layout 3             | `362743d13668`  |
| 2183   | Layout 3             | `362743d13668`  |
| 2179   | Layout 3             | `362743d13668`  |
| 2171   | Layout 3             | `362743d13668`  |
| 2163   | Layout 3             | `362743d13668`  |
| 2156   | Layout 3             | `362743d13668`  |
| 2151   | Layout 3             | `362743d13668`  |
| 2147   | Layout 3             | `362743d13668`  |
| 2142   | Layout 3             | `362743d13668`  |
| 2138   | Layout 3             | `362743d13668`  |
| 2134   | Layout 3             | `362743d13668`  |
| 2130   | Layout 3             | `362743d13668`  |
| 2122   | Layout 3             | `362743d13668`  |
| 2107   | Layout 3             | `362743d13668`  |
| 2098   | Layout 3             | `362743d13668`  |
| 2089   | Layout 3             | `362743d13668`  |
| 2081   | Layout 3             | `362743d13668`  |
| 2073   | Layout 3             | `362743d13668`  |
| 2067   | Layout 3             | `362743d13668`  |
| 2063   | Layout 3             | `362743d13668`  |
| 2059   | Layout 3             | `362743d13668`  |
| 2052   | Layout 3             | `362743d13668`  |
| 2044   | Layout 3             | `362743d13668`  |
| 2039   | Layout 3             | `362743d13668`  |
| 2032   | Layout 3             | `362743d13668`  |
| 2025   | Layout 3             | `362743d13668`  |
| 2011   | Layout 3             | `362743d13668`  |
| 2005   | Layout 3             | `362743d13668`  |
| 2000   | Layout 3             | `362743d13668`  |
| 1996   | Layout 3             | `362743d13668`  |
| 1991   | Layout 3             | `362743d13668`  |
| 1985   | Layout 3             | `362743d13668`  |
| 1980   | Layout 3             | `362743d13668`  |
| 1969   | Layout 3             | `362743d13668`  |
| 1964   | Layout 3             | `362743d13668`  |
| 1958   | Layout 3             | `362743d13668`  |
| 1950   | Layout 3             | `362743d13668`  |
| 1945   | Layout 3             | `362743d13668`  |
| 1937   | Layout 3             | `362743d13668`  |
| 1933   | Layout 3             | `362743d13668`  |
| 1927   | Layout 3             | `362743d13668`  |
| 1921   | Layout 3             | `362743d13668`  |
| 1914   | Layout 3             | `362743d13668`  |
| 1908   | Layout 3             | `362743d13668`  |
| 1897   | Layout 3             | `362743d13668`  |
| 1892   | Layout 3             | `362743d13668`  |
| 1886   | Layout 3             | `362743d13668`  |
| 1881   | Layout 3             | `362743d13668`  |
| 1871   | Layout 3             | `362743d13668`  |
| 1866   | Layout 3             | `362743d13668`  |
| 1862   | Layout 3             | `362743d13668`  |
| 1854   | Layout 3             | `362743d13668`  |
| 1846   | Layout 3             | `362743d13668`  |
| 1838   | Layout 3             | `362743d13668`  |
| 1832   | Layout 3             | `362743d13668`  |
| 1826   | Layout 3             | `362743d13668`  |
| 1822   | Layout 3             | `362743d13668`  |
| 1818   | Layout 3             | `362743d13668`  |
| 1804   | Layout 3             | `362743d13668`  |
| 1794   | Layout 3             | `362743d13668`  |
| 1790   | Layout 3             | `362743d13668`  |
| 1784   | Layout 3             | `362743d13668`  |
| 1774   | Layout 3             | `362743d13668`  |
| 1771   | Layout 3             | `362743d13668`  |
| 1762   | Layout 3             | `362743d13668`  |
| 1759   | Layout 3             | `362743d13668`  |
| 1754   | Layout 3             | `362743d13668`  |
| 1749   | Layout 3             | `362743d13668`  |
| 1743   | Layout 3             | `362743d13668`  |
| 1737   | Layout 3             | `362743d13668`  |
| 1731   | Layout 3             | `362743d13668`  |
| 1725   | Layout 3             | `362743d13668`  |
| 1717   | Layout 3             | `362743d13668`  |
| 1710   | Layout 3             | `362743d13668`  |
| 1704   | Layout 3             | `362743d13668`  |
| 1698   | Layout 3             | `362743d13668`  |
| 1690   | Layout 3             | `362743d13668`  |
| 1685   | Layout 3             | `362743d13668`  |
| 1680   | Layout 3             | `362743d13668`  |
| 1674   | Layout 3             | `362743d13668`  |
| 1668   | Layout 3             | `362743d13668`  |
| 1659   | Layout 3             | `362743d13668`  |
| 1649   | Layout 3             | `362743d13668`  |
| 1642   | Layout 3             | `362743d13668`  |
| 1636   | Layout 3             | `362743d13668`  |
| 1628   | Layout 3             | `362743d13668`  |
| 1622   | Layout 3             | `362743d13668`  |
| 1614   | Layout 3             | `362743d13668`  |
| 1608   | Layout 3             | `362743d13668`  |
| 1602   | Layout 3             | `362743d13668`  |
| 1598   | Layout 3             | `362743d13668`  |
| 1594   | Layout 3             | `362743d13668`  |
| 1590   | Layout 3             | `362743d13668`  |
| 1587   | Layout 3             | `362743d13668`  |
| 1584   | Layout 3             | `362743d13668`  |
| 1579   | Layout 3             | `362743d13668`  |
| 1572   | Layout 3             | `362743d13668`  |
| 1565   | Layout 3             | `362743d13668`  |
| 1559   | Layout 3             | `362743d13668`  |
| 1554   | Layout 3             | `362743d13668`  |
| 1547   | Layout 3             | `362743d13668`  |
| 1537   | Layout 3             | `362743d13668`  |
| 1529   | Layout 3             | `362743d13668`  |
| 1524   | Layout 3             | `362743d13668`  |
| 1519   | Layout 3             | `362743d13668`  |
| 1509   | Layout 3             | `362743d13668`  |
| 1506   | Layout 3             | `362743d13668`  |
| 1504   | Layout 3             | `362743d13668`  |
| 1500   | Layout 3             | `362743d13668`  |
| 1493   | Layout 3             | `362743d13668`  |
| 1489   | Layout 3             | `362743d13668`  |
| 1485   | Layout 3             | `362743d13668`  |
| 1481   | Layout 3             | `362743d13668`  |
| 1474   | Layout 3             | `362743d13668`  |
| 1466   | Layout 3             | `362743d13668`  |
| 1462   | Layout 3             | `362743d13668`  |
| 1459   | Layout 3             | `362743d13668`  |
| 1453   | Layout 3             | `362743d13668`  |
| 1450   | Layout 3             | `362743d13668`  |
| 1445   | Layout 2             | `362743d13668`  |
| 1439   | Layout 2             | `362743d13668`  |
| 1433   | Layout 2             | `362743d13668`  |
| 1430   | Layout 2             | `362743d13668`  |
| 1426   | Layout 2             | `362743d13668`  |
| 1421   | Layout 2             | `362743d13668`  |
| 1417   | Layout 2             | `362743d13668`  |
| 1416   | Layout 2             | `362743d13668`  |
| 1409   | Layout 2             | `362743d13668`  |
| 1405   | Layout 2             | `362743d13668`  |
| 1401   | Layout 2             | `362743d13668`  |
| 1396   | Layout 2             | `362743d13668`  |
| 1391   | Layout 3             | `362743d13668`  |
| 1390   | Layout 3             | `362743d13668`  |
| 1386   | Layout 3             | `362743d13668`  |
| 1381   | Layout 3             | `362743d13668`  |
| 1379   | Layout 3             | `362743d13668`  |
| 1372   | Layout 3             | `362743d13668`  |
| 1366   | Layout 3             | `362743d13668`  |
| 1364   | Layout 3             | `362743d13668`  |
| 1363   | Layout 3             | `362743d13668`  |
| 1360   | Layout 3             | `362743d13668`  |
| 1358   | Layout 3             | `362743d13668`  |
| 1355   | Layout 3             | `362743d13668`  |
| 1351   | Layout 3             | `362743d13668`  |
| 1348   | Layout 3             | `362743d13668`  |
| 1346   | Layout 3             | `362743d13668`  |
| 1341   | Layout 1             | `362743d13668`  |
| 1340   | Layout 1             | `362743d13668`  |
| 1338   | Layout 1             | `362743d13668`  |
| 1335   | Layout 1             | `362743d13668`  |
| 1333   | Layout 1             | `362743d13668`  |
| 1329   | Layout 1             | `362743d13668`  |
| 1327   | Layout 1             | `362743d13668`  |
| 1324   | Layout 1             | `362743d13668`  |
| 1321   | Layout 1             | `362743d13668`  |
| 1319   | Layout 1             | `362743d13668`  |
| 1318   | Layout 1             | `362743d13668`  |
| 1316   | Layout 1             | `362743d13668`  |
| 1313   | Layout 1             | `362743d13668`  |
| 1311   | Layout 1             | `362743d13668`  |
| 1309   | Layout 1             | `362743d13668`  |
| 1304   | Layout 1             | `362743d13668`  |
| 1292   | Layout 1             | `362743d13668`  |
| 1286   | Layout 1             | `362743d13668`  |
| 1280   | Layout 1             | `362743d13668`  |
| 1276   | No file              | `362743d13668`  |
| 1267   | No file              | `362743d13668`  |
| 1261   | No file              | `362743d13668`  |
| 1256   | No file              | `362743d13668`  |
| 1250   | No file              | `362743d13668`  |
| 1246   | No file              | `362743d13668`  |
| 1239   | No file              | `362743d13668`  |
| 1230   | No file              | `362743d13668`  |
| 1226   | No file              | `362743d13668`  |
| 1220   | No file              | `362743d13668`  |
| 1217   | No file              | `362743d13668`  |
| 1211   | No file              | `362743d13668`  |
| 1210   | No file              | `362743d13668`  |
| 1208   | No file              | `362743d13668`  |
| 1203   | No file              | `362743d13668`  |
| 1197   | No file              | `362743d13668`  |
| 1194   | No file              | `362743d13668`  |
| 1192   | No file              | `362743d13668`  |
| 1187   | No file              | `362743d13668`  |
| 1183   | No file              | `362743d13668`  |
| 1177   | No file              | `362743d13668`  |
| 1173   | No file              | `362743d13668`  |
| 1167   | No file              | `362743d13668`  |
| 1164   | No file              | `362743d13668`  |
| 1156   | No file              | `362743d13668`  |
| 1149   | No file              | `362743d13668`  |
| 1144   | No file              | `362743d13668`  |
| 1137   | No file              | `362743d13668`  |
| 1132   | No file              | `362743d13668`  |
| 1127   | No file              | `362743d13668`  |
| 1122   | No file              | `362743d13668`  |
| 1118   | No file              | `362743d13668`  |
| 1114   | No file              | `362743d13668`  |
| 1109   | No file              | `362743d13668`  |
| 1102   | No file              | `362743d13668`  |
| 1096   | No file              | `362743d13668`  |
| 1088   | No file              | `362743d13668`  |
| 1081   | No file              | `362743d13668`  |
| 1076   | No file              | `362743d13668`  |
| 1069   | No file              | `362743d13668`  |
| 1064   | No file              | `362743d13668`  |
| 1058   | No file              | `362743d13668`  |
| 1051   | No file              | `362743d13668`  |
| 1044   | No file              | `362743d13668`  |
| 1036   | No file              | `362743d13668`  |
| 1026   | No file              | `362743d13668`  |
| 1016   | No file              | `362743d13668`  |
| 1009   | No file              | `362743d13668`  |
| 1005   | No file              | `362743d13668`  |
| 1000   | No file              | `362743d13668`  |
| 998    | No file              | `362743d13668`  |
| 990    | No file              | `362743d13668`  |
| 979    | No file              | `362743d13668`  |
| 972    | No file              | `362743d13668`  |
| 963    | No file              | `362743d13668`  |
| 955    | No file              | `362743d13668`  |
| 946    | No file              | `362743d13668`  |
| 938    | No file              | `362743d13668`  |
| 927    | No file              | `362743d13668`  |
| 911    | No file              | `362743d13668`  |
| 904    | No file              | `362743d13668`  |
| 899    | No file              | `362743d13668`  |
| 894    | No file              | `362743d13668`  |
| 885    | No file              | `362743d13668`  |
| 879    | No file              | `362743d13668`  |
| 872    | No file              | `362743d13668`  |
| 864    | No file              | `362743d13668`  |
| 855    | No file              | `362743d13668`  |
| 853    | No file              | `362743d13668`  |
| 845    | No file              | `362743d13668`  |
| 837    | No file              | `362743d13668`  |
| 829    | No file              | `362743d13668`  |
| 822    | No file              | `362743d13668`  |
| 814    | No file              | `362743d13668`  |
| 805    | No file              | `362743d13668`  |
| 794    | No file              | `362743d13668`  |
| 787    | No file              | `362743d13668`  |
| 780    | No file              | `362743d13668`  |
| 771    | No file              | `362743d13668`  |
| 760    | No file              | `362743d13668`  |
| 748    | No file              | `362743d13668`  |
| 741    | No file              | `362743d13668`  |
| 736    | No file              | `362743d13668`  |
| 731    | No file              | `362743d13668`  |
| 723    | No file              | `362743d13668`  |
| 711    | No file              | `362743d13668`  |
| 707    | No file              | `362743d13668`  |
| 697    | No file              | `362743d13668`  |
| 689    | No file              | `362743d13668`  |
| 683    | No file              | `362743d13668`  |
| 678    | No file              | `362743d13668`  |
| 670    | No file              | `362743d13668`  |
| 661    | No file              | `362743d13668`  |
| 656    | No file              | `362743d13668`  |
| 652    | No file              | `362743d13668`  |
| 643    | No file              | `362743d13668`  |
| 637    | No file              | `362743d13668`  |
| 630    | No file              | `362743d13668`  |
| 627    | No file              | `362743d13668`  |
| 621    | No file              | `362743d13668`  |
| 617    | No file              | `362743d13668`  |
| 615    | No file              | `362743d13668`  |
| 606    | No file              | `362743d13668`  |
| 599    | No file              | `362743d13668`  |
| 592    | No file              | `362743d13668`  |
| 586    | No file              | `362743d13668`  |
| 577    | No file              | `362743d13668`  |
| 569    | No file              | `362743d13668`  |
| 561    | No file              | `362743d13668`  |
| 554    | No file              | `362743d13668`  |
| 542    | No file              | `362743d13668`  |
| 532    | No file              | `362743d13668`  |
| 531    | No file              | `362743d13668`  |
| 526    | No file              | `362743d13668`  |
| 521    | No file              | `362743d13668`  |
| 517    | No file              | `362743d13668`  |
| 510    | No file              | `362743d13668`  |
| 508    | No file              | `362743d13668`  |
| 504    | No file              | `362743d13668`  |
| 497    | No file              | `362743d13668`  |
| 491    | No file              | `362743d13668`  |
| 485    | No file              | `362743d13668`  |
| 478    | No file              | `362743d13668`  |
| 472    | No file              | `362743d13668`  |
| 466    | No file              | `362743d13668`  |
| 457    | No file              | `362743d13668`  |
| 452    | No file              | `362743d13668`  |
| 449    | No file              | `362743d13668`  |
| 435    | No file              | `362743d13668`  |

<!-- versions:end -->

## Companion Files

| File                              | Required | Role                                                     |
| --------------------------------- | -------- | -------------------------------------------------------- |
| `itemimprovementoffset.dbss`      | Optional | `key -> (data_offset, data_size)` index, see below. The handler walks the records without it, but Layout 1 has the key only here |
| `itemimprovementsource.dbss`      | Optional | The reform stones, see [`itemimprovementsource.dbss`](itemimprovementsource_dbss.md) |
| `itemimprovementsourceoffset.dbss` | Optional | The item IDs of the stones on clients 1280 to 1341, whose records do not store them |

Item names come from LOC type 0 and icons from the `ITEM_ICON` lookup index.

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset  | Type           | Field   | Notes                                                       |
| ------- | -------------- | ------- | ----------------------------------------------------------- |
| `+0x00` | u32            | count   | Number of records; `3,904` on client 3464                   |
| `+0x04` | Record[count]  | records | Back to back to the end of the file; see Record             |

### Record (variable: 25 bytes + item IDs)

| Offset          | Type                          | Field                    | Notes                                                                          |
| --------------- | ----------------------------- | ------------------------ | ------------------------------------------------------------------------------ |
| `+0x00`         | u32                           | key                      | Record key, `1` to `4,949` with gaps; the index's `data_offset` points past it |
| `+0x04`         | u64                           | item_count               | `5` or `1`                                                                     |
| `+0x0C`         | u32[item_count]               | item_ids                 | `item_count` item IDs, see below                                               |
| `item_ids+0x00` | u8                            | needs_certain_stone      | `0` in every record, see Field Names                                           |
| `item_ids+0x01` | u32                           | group                    | Reform group, `1` to `37`. Matches `group` of the stones                       |
| `item_ids+0x05` | u64                           | contents_group_key_count | `0` in every record of clients 3258 to 3561                                    |
| `item_ids+0x0D` | u16[contents_group_key_count] | contents_group_keys      | Contents groups the reform needs, see Field Names                              |

With 5 items, `item_ids[0]` is the result and `item_ids[1]` to `[4]` the input
gear, the same ID four times in all 3,816 such records (client 3464).
Kharazad Necklace (`11697`) to Dawnbound Kharazad Necklace (`11698`) is
stored as `[11698, 11697, 11697, 11697, 11697]`, and Kutum Clavis (`743327`)
to Earthshaking Kutum Clavis (`737423`) as `[737423, 743327 x4]`. The 88
records with 1 item hold 87 Tuvala items, mostly in groups 3, 4 and 5 (Tuvala
Clavis `695190` in groups 4 and 5); see Open Questions.

An item can be the input of several records with different groups and
results; 1,528 items are a result in one record and an input in another.

### `itemimprovementoffset.dbss`

| Offset  | Type             | Field | Notes                                      |
| ------- | ---------------- | ----- | ------------------------------------------ |
| `+0x00` | u32              | count | Equals the `itemimprovement.dbss` count    |
| `+0x04` | Index Row[count] | rows  | No magic, no trailer; see Index Row        |

### Index Row (12 bytes)

| Offset  | Type | Field       | Notes                                   |
| ------- | ---- | ----------- | --------------------------------------- |
| `+0x00` | u32  | key         | Record key                              |
| `+0x04` | u32  | data_offset | Record start + 4, past `key`            |
| `+0x08` | u32  | data_size   | Record size - 4: `41` or `25`           |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`. The rows
are not in file order; on client 3464 every row matches the record walked
from the start of the file.

## Layout 3

The record ends after `group`. Only the Record differs from Layout 4.

### Record (variable: 17 bytes + item IDs)

| Offset          | Type            | Field               | Notes                                   |
| --------------- | --------------- | ------------------- | --------------------------------------- |
| `+0x00`         | u32             | key                 |                                         |
| `+0x04`         | u64             | item_count          | `5` in all 2,006 records on client 1784 |
| `+0x0C`         | u32[item_count] | item_ids            |                                         |
| `item_ids+0x00` | u8              | needs_certain_stone |                                         |
| `item_ids+0x01` | u32             | group               |                                         |

## Layout 2

A u8 follows `group`. Only the Record differs from Layout 3.

### Record (variable: 18 bytes + item IDs)

| Offset          | Type            | Field               | Notes                                                        |
| --------------- | --------------- | ------------------- | ------------------------------------------------------------ |
| `+0x00`         | u32             | key                 |                                                              |
| `+0x04`         | u64             | item_count          |                                                              |
| `+0x0C`         | u32[item_count] | item_ids            |                                                              |
| `item_ids+0x00` | u8              | needs_certain_stone |                                                              |
| `item_ids+0x01` | u32             | group               |                                                              |
| `item_ids+0x05` | u8              | unknown_tail_5      | `1` on every record of groups 3 to 6 and on one record each of groups 1 and 2, else `0` |

## Layout 1

The record has no key, so the `data_offset` of an index row is the start of
the record. Only the Record differs from Layout 2.

### Record (variable: 13 bytes + item IDs)

| Offset          | Type            | Field               | Notes                                                        |
| --------------- | --------------- | ------------------- | ------------------------------------------------------------ |
| `+0x00`         | u64             | item_count          | `0` on some records of clients 1280 to 1324, which name no item |
| `+0x08`         | u32[item_count] | item_ids            |                                                              |
| `item_ids+0x00` | u8              | needs_certain_stone |                                                              |
| `item_ids+0x01` | u32             | group               |                                                              |

## Field Names

`group` is the column `Grade` of the `Item_ImprovementResult_Table` sheet and
`item_ids` are its columns `groupItem0` to `groupItem4`, checked in the game
code of client 1784. `needs_certain_stone` has no column: the code that loads the
sheet sets it to `1` when a row has exactly two items, and no record has two.
Before a reform the client accepts such a record only when the stone's first rate
is 1,000,000, which makes the first result certain. The name is mine.

`contents_group_keys` has values on clients 2507 to 3251 only, on 736 records of
group 36 on client 3251, which are gone from client 3258. 368 of them turn a
Blackstar weapon into its Godr-Ayed weapon and hold `19` and `1300`. The other 368
go the opposite way and hold `5125`. `19` and `1300` are groups of
[`contentsgroupoptionstaticstatusmanager.bss`](../bss/contentsgroupoptionstaticstatusmanager_bss.md),
both open on clients 3086 to 3473, and
[`global_contentsoptions.luac`](../lua/global_contentsoptions_luac.md) reads
`1300` as `_ContentsGroup_BlackStarWeapon`. `5125` is no group of that table, so
the way back never opens. No sheet column or getter names the list.

## Notes

- The window is `panel_improvement_all` (`Panel_Window_Improvement_All`). It
  lists gear whose item static status says `isImprovable()`, and stones that
  `getImproveInformation():checkIsValidSubItem(slot)` accepts; both checks run
  in the client, so the Lua does not show how a stone is matched to gear.
- The window text: "You can use Reform Stones to level up gear to the next
  grade. The higher the grade of the Reform stone, the higher the chances of
  acquiring higher grade gear." (`LUA_IMPROVEMENT_DESC_RENEW`).
- [bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor)
  (`internal/tables/itemimprovement.go`) reads the record body as `u32 disc`,
  `u32 0`, result, four bases, a `flag` that is "always N x 256" and 9 zero
  bytes, and drops the 25-byte records. Its `disc` and `0` are the u64
  `item_count` (`5` or `1`, the number of IDs that follow), and its `flag` is
  `group` read as a u32 from one byte early: `0x2100` is group `33`.
- Client 2503 fits no layout: its records end in one more `0` byte than those
  of Layout 4.

## Open Questions

### Which Stone a Record Takes

Several stones share a `group`; they differ in `category` (see
[`itemimprovementsource.dbss`](itemimprovementsource_dbss.md)). Mapping the
input gear's `itemenchant.dbss` `category` byte (`+0x05`) to a stone category,
`1` and `2` (weapons) to `1`, `3` (armor) to `2`, `4` (accessories) to `3` and
`0` (alchemy stones) to `4`, every one of the 3,904 records (client 3464) has
a stone with its group and that category, and the names agree: Behelit's
Heart (`761877`, group 3) meets Crimson Behelit Alchemy Stone Appearance
(category 4, group 3). Whether the client matches by this pair, and what
stone category `5` (Flawless Herald's Crystal) takes, is open.

### Records With One Item

The 88 records with one item ID name Tuvala gear and no result. Groups 3, 4
and 5 are also the groups of the `[Season] Tuvala ... Conversion Stone`
items, so these may be conversions whose result is not one fixed item. What
the client does with them is open.
