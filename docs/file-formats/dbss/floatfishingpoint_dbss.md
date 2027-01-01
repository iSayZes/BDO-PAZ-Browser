# `floatfishingpoint.dbss` Format

## Purpose

The fishing points that float on open water: per point its size, a start
and an end position, the fish drop group of
[`floatfishing.dbss`](floatfishing_dbss.md) it uses, and the character it
spawns there (`917` Fishing Point or `915` Clearwater Fishing Point) with an
action index. Companion `floatfishingpointoffset.dbss` lists where every row
sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes  | Records        | Row bytes |
| ------ | -------------- | ------------------------------ | ------ | -------------- | --------- |
| 2      | 3561 and later | `floatfishingpoint.dbss`       | 17,692 | 402 Row        | 44        |
| 2      | 3561 and later | `floatfishingpointoffset.dbss` | 4,024  | 402 Offset Row | 10        |
| 1      | 1267 to 3537   | `floatfishingpoint.dbss`       | 16,888 | 402 Row        | 42        |
| 1      | 1267 to 3537   | `floatfishingpointoffset.dbss` | 4,024  | 402 Offset Row | 10        |

| Layout | File                           | Known             | Unknown    |
| ------ | ------------------------------ | ----------------- | ---------- |
| 2      | `floatfishingpoint.dbss`       | 17,692 B (100.0%) | 0 B (0.0%) |
| 2      | `floatfishingpointoffset.dbss` | 4,024 B (100.0%)  | 0 B (0.0%) |
| 1      | `floatfishingpoint.dbss`       | 16,888 B (100.0%) | 0 B (0.0%) |
| 1      | `floatfishingpointoffset.dbss` | 4,024 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `2747331850e1`  |
| 3561   | Layout 2 | `2747331850e1`  |
| 3537   | Layout 1 | `2747331850e1`  |
| 3483   | Layout 1 | `2747331850e1`  |
| 3482   | Layout 1 | `2747331850e1`  |
| 3474   | Layout 1 | `2747331850e1`  |
| 3473   | Layout 1 | `2747331850e1`  |
| 3464   | Layout 1 | `2747331850e1`  |
| 3458   | Layout 1 | `2747331850e1`  |
| 3454   | Layout 1 | `2747331850e1`  |
| 3444   | Layout 1 | `2747331850e1`  |
| 3435   | Layout 1 | `2747331850e1`  |
| 3426   | Layout 1 | `2747331850e1`  |
| 3418   | Layout 1 | `2747331850e1`  |
| 3412   | Layout 1 | `2747331850e1`  |
| 3402   | Layout 1 | `2747331850e1`  |
| 3396   | Layout 1 | `2747331850e1`  |
| 3387   | Layout 1 | `2747331850e1`  |
| 3381   | Layout 1 | `2747331850e1`  |
| 3373   | Layout 1 | `2747331850e1`  |
| 3364   | Layout 1 | `2747331850e1`  |
| 3356   | Layout 1 | `2747331850e1`  |
| 3349   | Layout 1 | `2747331850e1`  |
| 3342   | Layout 1 | `2747331850e1`  |
| 3335   | Layout 1 | `2747331850e1`  |
| 3326   | Layout 1 | `2747331850e1`  |
| 3321   | Layout 1 | `2747331850e1`  |
| 3314   | Layout 1 | `2747331850e1`  |
| 3303   | Layout 1 | `2747331850e1`  |
| 3302   | Layout 1 | `2747331850e1`  |
| 3293   | Layout 1 | `2747331850e1`  |
| 3283   | Layout 1 | `2747331850e1`  |
| 3275   | Layout 1 | `2747331850e1`  |
| 3267   | Layout 1 | `2747331850e1`  |
| 3258   | Layout 1 | `2747331850e1`  |
| 3251   | Layout 1 | `2747331850e1`  |
| 3242   | Layout 1 | `2747331850e1`  |
| 3235   | Layout 1 | `2747331850e1`  |
| 3229   | Layout 1 | `2747331850e1`  |
| 3212   | Layout 1 | `2747331850e1`  |
| 3203   | Layout 1 | `2747331850e1`  |
| 3193   | Layout 1 | `2747331850e1`  |
| 3186   | Layout 1 | `2747331850e1`  |
| 3177   | Layout 1 | `2747331850e1`  |
| 3169   | Layout 1 | `2747331850e1`  |
| 3158   | Layout 1 | `2747331850e1`  |
| 3151   | Layout 1 | `2747331850e1`  |
| 3144   | Layout 1 | `2747331850e1`  |
| 3133   | Layout 1 | `2747331850e1`  |
| 3125   | Layout 1 | `2747331850e1`  |
| 3118   | Layout 1 | `2747331850e1`  |
| 3111   | Layout 1 | `2747331850e1`  |
| 3103   | Layout 1 | `2747331850e1`  |
| 3095   | Layout 1 | `2747331850e1`  |
| 3086   | Layout 1 | `2747331850e1`  |
| 3072   | Layout 1 | `2747331850e1`  |
| 3062   | Layout 1 | `2747331850e1`  |
| 3052   | Layout 1 | `2747331850e1`  |
| 3045   | Layout 1 | `2747331850e1`  |
| 3037   | Layout 1 | `2747331850e1`  |
| 3030   | Layout 1 | `2747331850e1`  |
| 3021   | Layout 1 | `2747331850e1`  |
| 3012   | Layout 1 | `2747331850e1`  |
| 3002   | Layout 1 | `2747331850e1`  |
| 2995   | Layout 1 | `2747331850e1`  |
| 2987   | Layout 1 | `2747331850e1`  |
| 2978   | Layout 1 | `2747331850e1`  |
| 2970   | Layout 1 | `2747331850e1`  |
| 2959   | Layout 1 | `2747331850e1`  |
| 2951   | Layout 1 | `2747331850e1`  |
| 2942   | Layout 1 | `2747331850e1`  |
| 2935   | Layout 1 | `2747331850e1`  |
| 2932   | Layout 1 | `2747331850e1`  |
| 2923   | Layout 1 | `2747331850e1`  |
| 2919   | Layout 1 | `2747331850e1`  |
| 2907   | Layout 1 | `2747331850e1`  |
| 2900   | Layout 1 | `2747331850e1`  |
| 2891   | Layout 1 | `2747331850e1`  |
| 2882   | Layout 1 | `2747331850e1`  |
| 2872   | Layout 1 | `2747331850e1`  |
| 2863   | Layout 1 | `2747331850e1`  |
| 2855   | Layout 1 | `2747331850e1`  |
| 2849   | Layout 1 | `2747331850e1`  |
| 2844   | Layout 1 | `2747331850e1`  |
| 2834   | Layout 1 | `2747331850e1`  |
| 2825   | Layout 1 | `2747331850e1`  |
| 2819   | Layout 1 | `2747331850e1`  |
| 2811   | Layout 1 | `2747331850e1`  |
| 2803   | Layout 1 | `2747331850e1`  |
| 2794   | Layout 1 | `2747331850e1`  |
| 2783   | Layout 1 | `2747331850e1`  |
| 2774   | Layout 1 | `2747331850e1`  |
| 2765   | Layout 1 | `2747331850e1`  |
| 2756   | Layout 1 | `2747331850e1`  |
| 2750   | Layout 1 | `2747331850e1`  |
| 2743   | Layout 1 | `2747331850e1`  |
| 2736   | Layout 1 | `2747331850e1`  |
| 2726   | Layout 1 | `2747331850e1`  |
| 2717   | Layout 1 | `2747331850e1`  |
| 2709   | Layout 1 | `2747331850e1`  |
| 2703   | Layout 1 | `2747331850e1`  |
| 2695   | Layout 1 | `2747331850e1`  |
| 2684   | Layout 1 | `2747331850e1`  |
| 2672   | Layout 1 | `2747331850e1`  |
| 2665   | Layout 1 | `2747331850e1`  |
| 2657   | Layout 1 | `2747331850e1`  |
| 2649   | Layout 1 | `2747331850e1`  |
| 2644   | Layout 1 | `2747331850e1`  |
| 2637   | Layout 1 | `2747331850e1`  |
| 2629   | Layout 1 | `2747331850e1`  |
| 2619   | Layout 1 | `2747331850e1`  |
| 2612   | Layout 1 | `2747331850e1`  |
| 2606   | Layout 1 | `2747331850e1`  |
| 2602   | Layout 1 | `2747331850e1`  |
| 2601   | Layout 1 | `2747331850e1`  |
| 2592   | Layout 1 | `2747331850e1`  |
| 2583   | Layout 1 | `2747331850e1`  |
| 2575   | Layout 1 | `2747331850e1`  |
| 2567   | Layout 1 | `2747331850e1`  |
| 2560   | Layout 1 | `2747331850e1`  |
| 2553   | Layout 1 | `2747331850e1`  |
| 2545   | Layout 1 | `2747331850e1`  |
| 2538   | Layout 1 | `2747331850e1`  |
| 2529   | Layout 1 | `2747331850e1`  |
| 2519   | Layout 1 | `2747331850e1`  |
| 2513   | Layout 1 | `2747331850e1`  |
| 2510   | Layout 1 | `2747331850e1`  |
| 2507   | Layout 1 | `2747331850e1`  |
| 2503   | Layout 1 | `2747331850e1`  |
| 2498   | Layout 1 | `2747331850e1`  |
| 2492   | Layout 1 | `2747331850e1`  |
| 2487   | Layout 1 | `2747331850e1`  |
| 2480   | Layout 1 | `2747331850e1`  |
| 2474   | Layout 1 | `2747331850e1`  |
| 2468   | Layout 1 | `2747331850e1`  |
| 2460   | Layout 1 | `2747331850e1`  |
| 2453   | Layout 1 | `2747331850e1`  |
| 2444   | Layout 1 | `2747331850e1`  |
| 2438   | Layout 1 | `2747331850e1`  |
| 2434   | Layout 1 | `2747331850e1`  |
| 2429   | Layout 1 | `2747331850e1`  |
| 2421   | Layout 1 | `2747331850e1`  |
| 2414   | Layout 1 | `2747331850e1`  |
| 2407   | Layout 1 | `2747331850e1`  |
| 2401   | Layout 1 | `2747331850e1`  |
| 2397   | Layout 1 | `2747331850e1`  |
| 2393   | Layout 1 | `2747331850e1`  |
| 2384   | Layout 1 | `2747331850e1`  |
| 2378   | Layout 1 | `2747331850e1`  |
| 2372   | Layout 1 | `2747331850e1`  |
| 2358   | Layout 1 | `2747331850e1`  |
| 2352   | Layout 1 | `2747331850e1`  |
| 2347   | Layout 1 | `2747331850e1`  |
| 2343   | Layout 1 | `2747331850e1`  |
| 2335   | Layout 1 | `2747331850e1`  |
| 2327   | Layout 1 | `2747331850e1`  |
| 2324   | Layout 1 | `2747331850e1`  |
| 2319   | Layout 1 | `2747331850e1`  |
| 2313   | Layout 1 | `2747331850e1`  |
| 2308   | Layout 1 | `2747331850e1`  |
| 2302   | Layout 1 | `2747331850e1`  |
| 2295   | Layout 1 | `2747331850e1`  |
| 2290   | Layout 1 | `2747331850e1`  |
| 2284   | Layout 1 | `2747331850e1`  |
| 2276   | Layout 1 | `2747331850e1`  |
| 2269   | Layout 1 | `2747331850e1`  |
| 2259   | Layout 1 | `2747331850e1`  |
| 2250   | Layout 1 | `2747331850e1`  |
| 2243   | Layout 1 | `2747331850e1`  |
| 2235   | Layout 1 | `2747331850e1`  |
| 2229   | Layout 1 | `2747331850e1`  |
| 2224   | Layout 1 | `2747331850e1`  |
| 2218   | Layout 1 | `2747331850e1`  |
| 2215   | Layout 1 | `2747331850e1`  |
| 2207   | Layout 1 | `2747331850e1`  |
| 2203   | Layout 1 | `2747331850e1`  |
| 2196   | Layout 1 | `2747331850e1`  |
| 2192   | Layout 1 | `2747331850e1`  |
| 2189   | Layout 1 | `2747331850e1`  |
| 2183   | Layout 1 | `2747331850e1`  |
| 2179   | Layout 1 | `2747331850e1`  |
| 2171   | Layout 1 | `2747331850e1`  |
| 2163   | Layout 1 | `2747331850e1`  |
| 2156   | Layout 1 | `2747331850e1`  |
| 2151   | Layout 1 | `2747331850e1`  |
| 2147   | Layout 1 | `2747331850e1`  |
| 2142   | Layout 1 | `2747331850e1`  |
| 2138   | Layout 1 | `2747331850e1`  |
| 2134   | Layout 1 | `2747331850e1`  |
| 2130   | Layout 1 | `2747331850e1`  |
| 2122   | Layout 1 | `2747331850e1`  |
| 2107   | Layout 1 | `2747331850e1`  |
| 2098   | Layout 1 | `2747331850e1`  |
| 2089   | Layout 1 | `2747331850e1`  |
| 2081   | Layout 1 | `2747331850e1`  |
| 2073   | Layout 1 | `2747331850e1`  |
| 2067   | Layout 1 | `2747331850e1`  |
| 2063   | Layout 1 | `2747331850e1`  |
| 2059   | Layout 1 | `2747331850e1`  |
| 2052   | Layout 1 | `2747331850e1`  |
| 2044   | Layout 1 | `2747331850e1`  |
| 2039   | Layout 1 | `2747331850e1`  |
| 2032   | Layout 1 | `2747331850e1`  |
| 2025   | Layout 1 | `2747331850e1`  |
| 2011   | Layout 1 | `2747331850e1`  |
| 2005   | Layout 1 | `2747331850e1`  |
| 2000   | Layout 1 | `2747331850e1`  |
| 1996   | Layout 1 | `2747331850e1`  |
| 1991   | Layout 1 | `2747331850e1`  |
| 1985   | Layout 1 | `2747331850e1`  |
| 1980   | Layout 1 | `2747331850e1`  |
| 1969   | Layout 1 | `2747331850e1`  |
| 1964   | Layout 1 | `2747331850e1`  |
| 1958   | Layout 1 | `2747331850e1`  |
| 1950   | Layout 1 | `2747331850e1`  |
| 1945   | Layout 1 | `2747331850e1`  |
| 1937   | Layout 1 | `2747331850e1`  |
| 1933   | Layout 1 | `2747331850e1`  |
| 1927   | Layout 1 | `2747331850e1`  |
| 1921   | Layout 1 | `2747331850e1`  |
| 1914   | Layout 1 | `2747331850e1`  |
| 1908   | Layout 1 | `2747331850e1`  |
| 1897   | Layout 1 | `2747331850e1`  |
| 1892   | Layout 1 | `2747331850e1`  |
| 1886   | Layout 1 | `2747331850e1`  |
| 1881   | Layout 1 | `2747331850e1`  |
| 1871   | Layout 1 | `2747331850e1`  |
| 1866   | Layout 1 | `2747331850e1`  |
| 1862   | Layout 1 | `2747331850e1`  |
| 1854   | Layout 1 | `2747331850e1`  |
| 1846   | Layout 1 | `2747331850e1`  |
| 1838   | Layout 1 | `2747331850e1`  |
| 1832   | Layout 1 | `2747331850e1`  |
| 1826   | Layout 1 | `2747331850e1`  |
| 1822   | Layout 1 | `2747331850e1`  |
| 1818   | Layout 1 | `2747331850e1`  |
| 1804   | Layout 1 | `2747331850e1`  |
| 1794   | Layout 1 | `2747331850e1`  |
| 1790   | Layout 1 | `2747331850e1`  |
| 1784   | Layout 1 | `2747331850e1`  |
| 1774   | Layout 1 | `2747331850e1`  |
| 1771   | Layout 1 | `2747331850e1`  |
| 1762   | Layout 1 | `2747331850e1`  |
| 1759   | Layout 1 | `2747331850e1`  |
| 1754   | Layout 1 | `2747331850e1`  |
| 1749   | Layout 1 | `2747331850e1`  |
| 1743   | Layout 1 | `2747331850e1`  |
| 1737   | Layout 1 | `2747331850e1`  |
| 1731   | Layout 1 | `2747331850e1`  |
| 1725   | Layout 1 | `2747331850e1`  |
| 1717   | Layout 1 | `2747331850e1`  |
| 1710   | Layout 1 | `2747331850e1`  |
| 1704   | Layout 1 | `2747331850e1`  |
| 1698   | Layout 1 | `2747331850e1`  |
| 1690   | Layout 1 | `2747331850e1`  |
| 1685   | Layout 1 | `2747331850e1`  |
| 1680   | Layout 1 | `2747331850e1`  |
| 1674   | Layout 1 | `2747331850e1`  |
| 1668   | Layout 1 | `2747331850e1`  |
| 1659   | Layout 1 | `2747331850e1`  |
| 1649   | Layout 1 | `2747331850e1`  |
| 1642   | Layout 1 | `2747331850e1`  |
| 1636   | Layout 1 | `2747331850e1`  |
| 1628   | Layout 1 | `2747331850e1`  |
| 1622   | Layout 1 | `2747331850e1`  |
| 1614   | Layout 1 | `2747331850e1`  |
| 1608   | Layout 1 | `2747331850e1`  |
| 1602   | Layout 1 | `2747331850e1`  |
| 1598   | Layout 1 | `2747331850e1`  |
| 1594   | Layout 1 | `2747331850e1`  |
| 1590   | Layout 1 | `2747331850e1`  |
| 1587   | Layout 1 | `2747331850e1`  |
| 1584   | Layout 1 | `2747331850e1`  |
| 1579   | Layout 1 | `2747331850e1`  |
| 1572   | Layout 1 | `2747331850e1`  |
| 1565   | Layout 1 | `2747331850e1`  |
| 1559   | Layout 1 | `2747331850e1`  |
| 1554   | Layout 1 | `2747331850e1`  |
| 1547   | Layout 1 | `2747331850e1`  |
| 1537   | Layout 1 | `2747331850e1`  |
| 1529   | Layout 1 | `2747331850e1`  |
| 1524   | Layout 1 | `2747331850e1`  |
| 1519   | Layout 1 | `2747331850e1`  |
| 1509   | Layout 1 | `2747331850e1`  |
| 1506   | Layout 1 | `2747331850e1`  |
| 1504   | Layout 1 | `2747331850e1`  |
| 1500   | Layout 1 | `2747331850e1`  |
| 1493   | Layout 1 | `2747331850e1`  |
| 1489   | Layout 1 | `2747331850e1`  |
| 1485   | Layout 1 | `2747331850e1`  |
| 1481   | Layout 1 | `2747331850e1`  |
| 1474   | Layout 1 | `2747331850e1`  |
| 1466   | Layout 1 | `2747331850e1`  |
| 1462   | Layout 1 | `2747331850e1`  |
| 1459   | Layout 1 | `2747331850e1`  |
| 1453   | Layout 1 | `2747331850e1`  |
| 1450   | Layout 1 | `2747331850e1`  |
| 1445   | Layout 1 | `2747331850e1`  |
| 1439   | Layout 1 | `2747331850e1`  |
| 1433   | Layout 1 | `2747331850e1`  |
| 1430   | Layout 1 | `2747331850e1`  |
| 1426   | Layout 1 | `2747331850e1`  |
| 1421   | Layout 1 | `2747331850e1`  |
| 1417   | Layout 1 | `2747331850e1`  |
| 1416   | Layout 1 | `2747331850e1`  |
| 1409   | Layout 1 | `2747331850e1`  |
| 1405   | Layout 1 | `2747331850e1`  |
| 1401   | Layout 1 | `2747331850e1`  |
| 1396   | Layout 1 | `2747331850e1`  |
| 1391   | Layout 1 | `2747331850e1`  |
| 1390   | Layout 1 | `2747331850e1`  |
| 1386   | Layout 1 | `2747331850e1`  |
| 1381   | Layout 1 | `2747331850e1`  |
| 1379   | Layout 1 | `2747331850e1`  |
| 1372   | Layout 1 | `2747331850e1`  |
| 1366   | Layout 1 | `2747331850e1`  |
| 1364   | Layout 1 | `2747331850e1`  |
| 1363   | Layout 1 | `2747331850e1`  |
| 1360   | Layout 1 | `2747331850e1`  |
| 1358   | Layout 1 | `2747331850e1`  |
| 1355   | Layout 1 | `2747331850e1`  |
| 1351   | Layout 1 | `2747331850e1`  |
| 1348   | Layout 1 | `2747331850e1`  |
| 1346   | Layout 1 | `2747331850e1`  |
| 1341   | Layout 1 | `2747331850e1`  |
| 1340   | Layout 1 | `2747331850e1`  |
| 1338   | Layout 1 | `2747331850e1`  |
| 1335   | Layout 1 | `2747331850e1`  |
| 1333   | Layout 1 | `2747331850e1`  |
| 1329   | Layout 1 | `2747331850e1`  |
| 1327   | Layout 1 | `2747331850e1`  |
| 1324   | Layout 1 | `2747331850e1`  |
| 1321   | Layout 1 | `2747331850e1`  |
| 1319   | Layout 1 | `2747331850e1`  |
| 1318   | Layout 1 | `2747331850e1`  |
| 1316   | Layout 1 | `2747331850e1`  |
| 1313   | Layout 1 | `2747331850e1`  |
| 1311   | Layout 1 | `2747331850e1`  |
| 1309   | Layout 1 | `2747331850e1`  |
| 1304   | Layout 1 | `2747331850e1`  |
| 1292   | Layout 1 | `2747331850e1`  |
| 1286   | Layout 1 | `2747331850e1`  |
| 1280   | Layout 1 | `2747331850e1`  |
| 1276   | Layout 1 | `2747331850e1`  |
| 1267   | Layout 1 | `2747331850e1`  |
| 1261   | No file  | `2747331850e1`  |
| 1256   | No file  | `2747331850e1`  |
| 1250   | No file  | `2747331850e1`  |
| 1246   | No file  | `2747331850e1`  |
| 1239   | No file  | `2747331850e1`  |
| 1230   | No file  | `2747331850e1`  |
| 1226   | No file  | `2747331850e1`  |
| 1220   | No file  | `2747331850e1`  |
| 1217   | No file  | `2747331850e1`  |
| 1211   | No file  | `2747331850e1`  |
| 1210   | No file  | `2747331850e1`  |
| 1208   | No file  | `2747331850e1`  |
| 1203   | No file  | `2747331850e1`  |
| 1197   | No file  | `2747331850e1`  |
| 1194   | No file  | `2747331850e1`  |
| 1192   | No file  | `2747331850e1`  |
| 1187   | No file  | `2747331850e1`  |
| 1183   | No file  | `2747331850e1`  |
| 1177   | No file  | `2747331850e1`  |
| 1173   | No file  | `2747331850e1`  |
| 1167   | No file  | `2747331850e1`  |
| 1164   | No file  | `2747331850e1`  |
| 1156   | No file  | `2747331850e1`  |
| 1149   | No file  | `2747331850e1`  |
| 1144   | No file  | `2747331850e1`  |
| 1137   | No file  | `2747331850e1`  |
| 1132   | No file  | `2747331850e1`  |
| 1127   | No file  | `2747331850e1`  |
| 1122   | No file  | `2747331850e1`  |
| 1118   | No file  | `2747331850e1`  |
| 1114   | No file  | `2747331850e1`  |
| 1109   | No file  | `2747331850e1`  |
| 1102   | No file  | `2747331850e1`  |
| 1096   | No file  | `2747331850e1`  |
| 1088   | No file  | `2747331850e1`  |
| 1081   | No file  | `2747331850e1`  |
| 1076   | No file  | `2747331850e1`  |
| 1069   | No file  | `2747331850e1`  |
| 1064   | No file  | `2747331850e1`  |
| 1058   | No file  | `2747331850e1`  |
| 1051   | No file  | `2747331850e1`  |
| 1044   | No file  | `2747331850e1`  |
| 1036   | No file  | `2747331850e1`  |
| 1026   | No file  | `2747331850e1`  |
| 1016   | No file  | `2747331850e1`  |
| 1009   | No file  | `2747331850e1`  |
| 1005   | No file  | `2747331850e1`  |
| 1000   | No file  | `2747331850e1`  |
| 998    | No file  | `2747331850e1`  |
| 990    | No file  | `2747331850e1`  |
| 979    | No file  | `2747331850e1`  |
| 972    | No file  | `2747331850e1`  |
| 963    | No file  | `2747331850e1`  |
| 955    | No file  | `2747331850e1`  |
| 946    | No file  | `2747331850e1`  |
| 938    | No file  | `2747331850e1`  |
| 927    | No file  | `2747331850e1`  |
| 911    | No file  | `2747331850e1`  |
| 904    | No file  | `2747331850e1`  |
| 899    | No file  | `2747331850e1`  |
| 894    | No file  | `2747331850e1`  |
| 885    | No file  | `2747331850e1`  |
| 879    | No file  | `2747331850e1`  |
| 872    | No file  | `2747331850e1`  |
| 864    | No file  | `2747331850e1`  |
| 855    | No file  | `2747331850e1`  |
| 853    | No file  | `2747331850e1`  |
| 845    | No file  | `2747331850e1`  |
| 837    | No file  | `2747331850e1`  |
| 829    | No file  | `2747331850e1`  |
| 822    | No file  | `2747331850e1`  |
| 814    | No file  | `2747331850e1`  |
| 805    | No file  | `2747331850e1`  |
| 794    | No file  | `2747331850e1`  |
| 787    | No file  | `2747331850e1`  |
| 780    | No file  | `2747331850e1`  |
| 771    | No file  | `2747331850e1`  |
| 760    | No file  | `2747331850e1`  |
| 748    | No file  | `2747331850e1`  |
| 741    | No file  | `2747331850e1`  |
| 736    | No file  | `2747331850e1`  |
| 731    | No file  | `2747331850e1`  |
| 723    | No file  | `2747331850e1`  |
| 711    | No file  | `2747331850e1`  |
| 707    | No file  | `2747331850e1`  |
| 697    | No file  | `2747331850e1`  |
| 689    | No file  | `2747331850e1`  |
| 683    | No file  | `2747331850e1`  |
| 678    | No file  | `2747331850e1`  |
| 670    | No file  | `2747331850e1`  |
| 661    | No file  | `2747331850e1`  |
| 656    | No file  | `2747331850e1`  |
| 652    | No file  | `2747331850e1`  |
| 643    | No file  | `2747331850e1`  |
| 637    | No file  | `2747331850e1`  |
| 630    | No file  | `2747331850e1`  |
| 627    | No file  | `2747331850e1`  |
| 621    | No file  | `2747331850e1`  |
| 617    | No file  | `2747331850e1`  |
| 615    | No file  | `2747331850e1`  |
| 606    | No file  | `2747331850e1`  |
| 599    | No file  | `2747331850e1`  |
| 592    | No file  | `2747331850e1`  |
| 586    | No file  | `2747331850e1`  |
| 577    | No file  | `2747331850e1`  |
| 569    | No file  | `2747331850e1`  |
| 561    | No file  | `2747331850e1`  |
| 554    | No file  | `2747331850e1`  |
| 542    | No file  | `2747331850e1`  |
| 532    | No file  | `2747331850e1`  |
| 531    | No file  | `2747331850e1`  |
| 526    | No file  | `2747331850e1`  |
| 521    | No file  | `2747331850e1`  |
| 517    | No file  | `2747331850e1`  |
| 510    | No file  | `2747331850e1`  |
| 508    | No file  | `2747331850e1`  |
| 504    | No file  | `2747331850e1`  |
| 497    | No file  | `2747331850e1`  |
| 491    | No file  | `2747331850e1`  |
| 485    | No file  | `2747331850e1`  |
| 478    | No file  | `2747331850e1`  |
| 472    | No file  | `2747331850e1`  |
| 466    | No file  | `2747331850e1`  |
| 457    | No file  | `2747331850e1`  |
| 452    | No file  | `2747331850e1`  |
| 449    | No file  | `2747331850e1`  |
| 435    | No file  | `2747331850e1`  |

<!-- versions:end -->

## Companion Files

| File                           | Required | Role                                                                                 |
| ------------------------------ | -------- | ------------------------------------------------------------------------------------ |
| `floatfishingpointoffset.dbss` | Optional | `point_key -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `languagedata_en.loc`          | Optional | Names of the spawned characters (type `6`)                                           |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `spawn_character_key`, a character key, to a u32. The offset
file keeps its u16 `point_key`.

### File Layout

No `PABR` magic and no string table. A row count, then 44-byte rows; the
file ends after the last row.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

The file is 4 + 44 x `count` bytes.

### Row (44 bytes)

| Offset  | Type     | Field               | Notes                                                                              |
| ------- | -------- | ------------------- | ---------------------------------------------------------------------------------- |
| `+0x00` | u16      | point_key           | Unique; `1` to `426` on client 3474                                                |
| `+0x02` | u32      | point_size          | `2000` on the 229 rows that spawn `917`, `1000` on the 173 that spawn `915` (client 3474) |
| `+0x06` | f32      | start_position_x    | World position of one end of the point's line                                      |
| `+0x0A` | f32      | start_position_y    | Height; `-8241.4` to `4003.35` on client 3474                                      |
| `+0x0E` | f32      | start_position_z    |                                                                                    |
| `+0x12` | f32      | end_position_x      | World position of the other end                                                    |
| `+0x16` | f32      | end_position_y      | `0` on every row of every client. The sheet has no column for it                   |
| `+0x1A` | f32      | end_position_z      |                                                                                    |
| `+0x1E` | u16      | fishing_group_key   | Drop group in [`floatfishing.dbss`](floatfishing_dbss.md); equals `point_key` on every row of clients 1784 and 3474 |
| `+0x20` | u32      | spawn_rate          | `0` on every row of every client, see Field Names                                  |
| `+0x24` | u32      | spawn_character_key | Character spawned at the point: `917` Fishing Point or `915` Clearwater Fishing Point (LOC type 6) |
| `+0x28` | u32      | spawn_action_index  | `1` to `7` (no `6`); `1` on 203 rows (client 3474)                                 |

The rows are not sorted by key.

### `floatfishingpointoffset.dbss`

Bare offset table into `floatfishingpoint.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                     |
| ------- | ----------------- | ----- | ----------------------------------------- |
| `+0x00` | u32               | count | Equals the `floatfishingpoint.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                            |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                              |
| ------- | ---- | ----------- | ------------------------------------------------------------------ |
| `+0x00` | u16  | point_key   | Key of the row it points at                                        |
| `+0x02` | u32  | data_offset | Absolute offset of the row in `floatfishingpoint.dbss`, at its key |
| `+0x06` | u32  | data_size   | `44` on every row: the whole row                                   |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in file order, and on clients 1784 and 3474 every one points at
the row with its key.

## Layout 1

`spawn_character_key` is a u16, so a row and its `data_size` are 42 bytes.

### Row (42 bytes)

| Offset  | Type     | Field               | Notes                                                                              |
| ------- | -------- | ------------------- | ---------------------------------------------------------------------------------- |
| `+0x00` | u16      | point_key | |
| `+0x02` | u32      | point_size | |
| `+0x06` | f32      | start_position_x | |
| `+0x0A` | f32      | start_position_y | |
| `+0x0E` | f32      | start_position_z | |
| `+0x12` | f32      | end_position_x | |
| `+0x16` | f32      | end_position_y | |
| `+0x1A` | f32      | end_position_z | |
| `+0x1E` | u16      | fishing_group_key | |
| `+0x20` | u32      | spawn_rate | |
| `+0x24` | u16      | spawn_character_key | |
| `+0x26` | u32      | spawn_action_index | |

## Field Names

The `FloatFishingPoint_Table` sheet of the version 1784 server datasheets has
the columns `PointKey`, `PointSize`, `StartPositionX`, `StartPositionY`,
`StartPositionZ`, `EndPositionX`, `EndPositionZ`, `FishingGroupKey`,
`SpawnRate`, `SpawnCharacterKey`, `SpawnActionIndex` and `ContentsGroupKey`,
in the order of the named fields above. Its 402 rows with `ContentsGroupKey`
`0` match the 402 rows of client 1784 on the key and all nine named values
(the positions to 0.1), 402 of 402. The developer comments in
`datasheet_regiondatatable.xlsm` call `PointSize` the point size,
`FishingGroupKey` the fish drop group, `SpawnCharacterKey` the character to
spawn at the point and `SpawnActionIndex` its action index.

`end_position_y`, `spawn_rate` and the u32 width of `spawn_action_index` were
checked in the game code of client 1784, which writes the end position as one
vector of three f32. `SpawnRate` is `0` in the server's `DataSheets.bexcel`,
as in the client file. In `datasheet_regiondatatable.xlsm` it carries the `%`
(server-only) prefix and holds `220000` on point 1.

## Notes

- The sheet's eight rows with `ContentsGroupKey` `1633` (points `432` to
  `439`) are not in the client file; their groups are in `floatfishing.dbss`.
- Client 3474 holds the same 402 rows as client 1784, byte for byte.
