# `title.dbss` Format

## Purpose

Stores title metadata, the raw Korean title text, raw Korean requirement text,
category, and optional inline PAColor markup for special title names.

`title.dbss` is block-addressed by `titleoffset.dbss`; it is not a flat fixed
record table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes   | Records          | Row bytes                  |
| ------ | -------------- | ------------------ | ------- | ---------------- | -------------------------- |
| 2      | 1698 and later | `title.dbss`       | 873,478 | 3,190 Record     | 200 to 870, 274 on average |
| 2      | 1698 and later | `titleoffset.dbss` | 38,236  | 3,186 Offset Row | 12                         |
| 1      | 1230 to 1690   | `title.dbss`       | 506,150 | 1,924 Record     | 192 to 432, 263 on average |
| 1      | 1230 to 1690   | `titleoffset.dbss` | 23,092  | 1,924 Offset Row | 12                         |

| Layout | File               | Known             | Unknown         |
| ------ | ------------------ | ----------------- | --------------- |
| 2      | `title.dbss`       | 860,718 B (98.5%) | 12,760 B (1.5%) |
| 2      | `titleoffset.dbss` | 38,236 B (100.0%) | 0 B (0.0%)      |
| 1      | `title.dbss`       | 498,454 B (98.5%) | 7,696 B (1.5%)  |
| 1      | `titleoffset.dbss` | 23,092 B (100.0%) | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `e11df45b15cf`  |
| 3561   | Layout 2 | `e11df45b15cf`  |
| 3537   | Layout 2 | `e11df45b15cf`  |
| 3483   | Layout 2 | `e11df45b15cf`  |
| 3482   | Layout 2 | `e11df45b15cf`  |
| 3474   | Layout 2 | `e11df45b15cf`  |
| 3473   | Layout 2 | `e11df45b15cf`  |
| 3464   | Layout 2 | `e11df45b15cf`  |
| 3458   | Layout 2 | `e11df45b15cf`  |
| 3454   | Layout 2 | `e11df45b15cf`  |
| 3444   | Layout 2 | `e11df45b15cf`  |
| 3435   | Layout 2 | `e11df45b15cf`  |
| 3426   | Layout 2 | `e11df45b15cf`  |
| 3418   | Layout 2 | `e11df45b15cf`  |
| 3412   | Layout 2 | `e11df45b15cf`  |
| 3402   | Layout 2 | `e11df45b15cf`  |
| 3396   | Layout 2 | `e11df45b15cf`  |
| 3387   | Layout 2 | `e11df45b15cf`  |
| 3381   | Layout 2 | `e11df45b15cf`  |
| 3373   | Layout 2 | `e11df45b15cf`  |
| 3364   | Layout 2 | `e11df45b15cf`  |
| 3356   | Layout 2 | `e11df45b15cf`  |
| 3349   | Layout 2 | `e11df45b15cf`  |
| 3342   | Layout 2 | `e11df45b15cf`  |
| 3335   | Layout 2 | `e11df45b15cf`  |
| 3326   | Layout 2 | `e11df45b15cf`  |
| 3321   | Layout 2 | `e11df45b15cf`  |
| 3314   | Layout 2 | `e11df45b15cf`  |
| 3303   | Layout 2 | `e11df45b15cf`  |
| 3302   | Layout 2 | `e11df45b15cf`  |
| 3293   | Layout 2 | `e11df45b15cf`  |
| 3283   | Layout 2 | `e11df45b15cf`  |
| 3275   | Layout 2 | `e11df45b15cf`  |
| 3267   | Layout 2 | `e11df45b15cf`  |
| 3258   | Layout 2 | `e11df45b15cf`  |
| 3251   | Layout 2 | `e11df45b15cf`  |
| 3242   | Layout 2 | `e11df45b15cf`  |
| 3235   | Layout 2 | `e11df45b15cf`  |
| 3229   | Layout 2 | `e11df45b15cf`  |
| 3212   | Layout 2 | `e11df45b15cf`  |
| 3203   | Layout 2 | `e11df45b15cf`  |
| 3193   | Layout 2 | `e11df45b15cf`  |
| 3186   | Layout 2 | `e11df45b15cf`  |
| 3177   | Layout 2 | `e11df45b15cf`  |
| 3169   | Layout 2 | `e11df45b15cf`  |
| 3158   | Layout 2 | `e11df45b15cf`  |
| 3151   | Layout 2 | `e11df45b15cf`  |
| 3144   | Layout 2 | `e11df45b15cf`  |
| 3133   | Layout 2 | `e11df45b15cf`  |
| 3125   | Layout 2 | `e11df45b15cf`  |
| 3118   | Layout 2 | `e11df45b15cf`  |
| 3111   | Layout 2 | `e11df45b15cf`  |
| 3103   | Layout 2 | `e11df45b15cf`  |
| 3095   | Layout 2 | `e11df45b15cf`  |
| 3086   | Layout 2 | `e11df45b15cf`  |
| 3072   | Layout 2 | `e11df45b15cf`  |
| 3062   | Layout 2 | `e11df45b15cf`  |
| 3052   | Layout 2 | `e11df45b15cf`  |
| 3045   | Layout 2 | `e11df45b15cf`  |
| 3037   | Layout 2 | `e11df45b15cf`  |
| 3030   | Layout 2 | `e11df45b15cf`  |
| 3021   | Layout 2 | `e11df45b15cf`  |
| 3012   | Layout 2 | `e11df45b15cf`  |
| 3002   | Layout 2 | `e11df45b15cf`  |
| 2995   | Layout 2 | `e11df45b15cf`  |
| 2987   | Layout 2 | `e11df45b15cf`  |
| 2978   | Layout 2 | `e11df45b15cf`  |
| 2970   | Layout 2 | `e11df45b15cf`  |
| 2959   | Layout 2 | `e11df45b15cf`  |
| 2951   | Layout 2 | `e11df45b15cf`  |
| 2942   | Layout 2 | `e11df45b15cf`  |
| 2935   | Layout 2 | `e11df45b15cf`  |
| 2932   | Layout 2 | `e11df45b15cf`  |
| 2923   | Layout 2 | `e11df45b15cf`  |
| 2919   | Layout 2 | `e11df45b15cf`  |
| 2907   | Layout 2 | `e11df45b15cf`  |
| 2900   | Layout 2 | `e11df45b15cf`  |
| 2891   | Layout 2 | `e11df45b15cf`  |
| 2882   | Layout 2 | `e11df45b15cf`  |
| 2872   | Layout 2 | `e11df45b15cf`  |
| 2863   | Layout 2 | `e11df45b15cf`  |
| 2855   | Layout 2 | `e11df45b15cf`  |
| 2849   | Layout 2 | `e11df45b15cf`  |
| 2844   | Layout 2 | `e11df45b15cf`  |
| 2834   | Layout 2 | `e11df45b15cf`  |
| 2825   | Layout 2 | `e11df45b15cf`  |
| 2819   | Layout 2 | `e11df45b15cf`  |
| 2811   | Layout 2 | `e11df45b15cf`  |
| 2803   | Layout 2 | `e11df45b15cf`  |
| 2794   | Layout 2 | `e11df45b15cf`  |
| 2783   | Layout 2 | `e11df45b15cf`  |
| 2774   | Layout 2 | `e11df45b15cf`  |
| 2765   | Layout 2 | `e11df45b15cf`  |
| 2756   | Layout 2 | `e11df45b15cf`  |
| 2750   | Layout 2 | `e11df45b15cf`  |
| 2743   | Layout 2 | `e11df45b15cf`  |
| 2736   | Layout 2 | `e11df45b15cf`  |
| 2726   | Layout 2 | `e11df45b15cf`  |
| 2717   | Layout 2 | `e11df45b15cf`  |
| 2709   | Layout 2 | `e11df45b15cf`  |
| 2703   | Layout 2 | `e11df45b15cf`  |
| 2695   | Layout 2 | `e11df45b15cf`  |
| 2684   | Layout 2 | `e11df45b15cf`  |
| 2672   | Layout 2 | `e11df45b15cf`  |
| 2665   | Layout 2 | `e11df45b15cf`  |
| 2657   | Layout 2 | `e11df45b15cf`  |
| 2649   | Layout 2 | `e11df45b15cf`  |
| 2644   | Layout 2 | `e11df45b15cf`  |
| 2637   | Layout 2 | `e11df45b15cf`  |
| 2629   | Layout 2 | `e11df45b15cf`  |
| 2619   | Layout 2 | `e11df45b15cf`  |
| 2612   | Layout 2 | `e11df45b15cf`  |
| 2606   | Layout 2 | `e11df45b15cf`  |
| 2602   | Layout 2 | `e11df45b15cf`  |
| 2601   | Layout 2 | `e11df45b15cf`  |
| 2592   | Layout 2 | `e11df45b15cf`  |
| 2583   | Layout 2 | `e11df45b15cf`  |
| 2575   | Layout 2 | `e11df45b15cf`  |
| 2567   | Layout 2 | `e11df45b15cf`  |
| 2560   | Layout 2 | `e11df45b15cf`  |
| 2553   | Layout 2 | `e11df45b15cf`  |
| 2545   | Layout 2 | `e11df45b15cf`  |
| 2538   | Layout 2 | `e11df45b15cf`  |
| 2529   | Layout 2 | `e11df45b15cf`  |
| 2519   | Layout 2 | `e11df45b15cf`  |
| 2513   | Layout 2 | `e11df45b15cf`  |
| 2510   | Layout 2 | `e11df45b15cf`  |
| 2507   | Layout 2 | `e11df45b15cf`  |
| 2503   | Layout 2 | `e11df45b15cf`  |
| 2498   | Layout 2 | `e11df45b15cf`  |
| 2492   | Layout 2 | `e11df45b15cf`  |
| 2487   | Layout 2 | `e11df45b15cf`  |
| 2480   | Layout 2 | `e11df45b15cf`  |
| 2474   | Layout 2 | `e11df45b15cf`  |
| 2468   | Layout 2 | `e11df45b15cf`  |
| 2460   | Layout 2 | `e11df45b15cf`  |
| 2453   | Layout 2 | `e11df45b15cf`  |
| 2444   | Layout 2 | `e11df45b15cf`  |
| 2438   | Layout 2 | `e11df45b15cf`  |
| 2434   | Layout 2 | `e11df45b15cf`  |
| 2429   | Layout 2 | `e11df45b15cf`  |
| 2421   | Layout 2 | `e11df45b15cf`  |
| 2414   | Layout 2 | `e11df45b15cf`  |
| 2407   | Layout 2 | `e11df45b15cf`  |
| 2401   | Layout 2 | `e11df45b15cf`  |
| 2397   | Layout 2 | `e11df45b15cf`  |
| 2393   | Layout 2 | `e11df45b15cf`  |
| 2384   | Layout 2 | `e11df45b15cf`  |
| 2378   | Layout 2 | `e11df45b15cf`  |
| 2372   | Layout 2 | `e11df45b15cf`  |
| 2358   | Layout 2 | `e11df45b15cf`  |
| 2352   | Layout 2 | `e11df45b15cf`  |
| 2347   | Layout 2 | `e11df45b15cf`  |
| 2343   | Layout 2 | `e11df45b15cf`  |
| 2335   | Layout 2 | `e11df45b15cf`  |
| 2327   | Layout 2 | `e11df45b15cf`  |
| 2324   | Layout 2 | `e11df45b15cf`  |
| 2319   | Layout 2 | `e11df45b15cf`  |
| 2313   | Layout 2 | `e11df45b15cf`  |
| 2308   | Layout 2 | `e11df45b15cf`  |
| 2302   | Layout 2 | `e11df45b15cf`  |
| 2295   | Layout 2 | `e11df45b15cf`  |
| 2290   | Layout 2 | `e11df45b15cf`  |
| 2284   | Layout 2 | `e11df45b15cf`  |
| 2276   | Layout 2 | `e11df45b15cf`  |
| 2269   | Layout 2 | `e11df45b15cf`  |
| 2259   | Layout 2 | `e11df45b15cf`  |
| 2250   | Layout 2 | `e11df45b15cf`  |
| 2243   | Layout 2 | `e11df45b15cf`  |
| 2235   | Layout 2 | `e11df45b15cf`  |
| 2229   | Layout 2 | `e11df45b15cf`  |
| 2224   | Layout 2 | `e11df45b15cf`  |
| 2218   | Layout 2 | `e11df45b15cf`  |
| 2215   | Layout 2 | `e11df45b15cf`  |
| 2207   | Layout 2 | `e11df45b15cf`  |
| 2203   | Layout 2 | `e11df45b15cf`  |
| 2196   | Layout 2 | `e11df45b15cf`  |
| 2192   | Layout 2 | `e11df45b15cf`  |
| 2189   | Layout 2 | `e11df45b15cf`  |
| 2183   | Layout 2 | `e11df45b15cf`  |
| 2179   | Layout 2 | `e11df45b15cf`  |
| 2171   | Layout 2 | `e11df45b15cf`  |
| 2163   | Layout 2 | `e11df45b15cf`  |
| 2156   | Layout 2 | `e11df45b15cf`  |
| 2151   | Layout 2 | `e11df45b15cf`  |
| 2147   | Layout 2 | `e11df45b15cf`  |
| 2142   | Layout 2 | `e11df45b15cf`  |
| 2138   | Layout 2 | `e11df45b15cf`  |
| 2134   | Layout 2 | `e11df45b15cf`  |
| 2130   | Layout 2 | `e11df45b15cf`  |
| 2122   | Layout 2 | `e11df45b15cf`  |
| 2107   | Layout 2 | `e11df45b15cf`  |
| 2098   | Layout 2 | `e11df45b15cf`  |
| 2089   | Layout 2 | `e11df45b15cf`  |
| 2081   | Layout 2 | `e11df45b15cf`  |
| 2073   | Layout 2 | `e11df45b15cf`  |
| 2067   | Layout 2 | `e11df45b15cf`  |
| 2063   | Layout 2 | `e11df45b15cf`  |
| 2059   | Layout 2 | `e11df45b15cf`  |
| 2052   | Layout 2 | `e11df45b15cf`  |
| 2044   | Layout 2 | `e11df45b15cf`  |
| 2039   | Layout 2 | `e11df45b15cf`  |
| 2032   | Layout 2 | `e11df45b15cf`  |
| 2025   | Layout 2 | `e11df45b15cf`  |
| 2011   | Layout 2 | `e11df45b15cf`  |
| 2005   | Layout 2 | `e11df45b15cf`  |
| 2000   | Layout 2 | `e11df45b15cf`  |
| 1996   | Layout 2 | `e11df45b15cf`  |
| 1991   | Layout 2 | `e11df45b15cf`  |
| 1985   | Layout 2 | `e11df45b15cf`  |
| 1980   | Layout 2 | `e11df45b15cf`  |
| 1969   | Layout 2 | `e11df45b15cf`  |
| 1964   | Layout 2 | `e11df45b15cf`  |
| 1958   | Layout 2 | `e11df45b15cf`  |
| 1950   | Layout 2 | `e11df45b15cf`  |
| 1945   | Layout 2 | `e11df45b15cf`  |
| 1937   | Layout 2 | `e11df45b15cf`  |
| 1933   | Layout 2 | `e11df45b15cf`  |
| 1927   | Layout 2 | `e11df45b15cf`  |
| 1921   | Layout 2 | `e11df45b15cf`  |
| 1914   | Layout 2 | `e11df45b15cf`  |
| 1908   | Layout 2 | `e11df45b15cf`  |
| 1897   | Layout 2 | `e11df45b15cf`  |
| 1892   | Layout 2 | `e11df45b15cf`  |
| 1886   | Layout 2 | `e11df45b15cf`  |
| 1881   | Layout 2 | `e11df45b15cf`  |
| 1871   | Layout 2 | `e11df45b15cf`  |
| 1866   | Layout 2 | `e11df45b15cf`  |
| 1862   | Layout 2 | `e11df45b15cf`  |
| 1854   | Layout 2 | `e11df45b15cf`  |
| 1846   | Layout 2 | `e11df45b15cf`  |
| 1838   | Layout 2 | `e11df45b15cf`  |
| 1832   | Layout 2 | `e11df45b15cf`  |
| 1826   | Layout 2 | `e11df45b15cf`  |
| 1822   | Layout 2 | `e11df45b15cf`  |
| 1818   | Layout 2 | `e11df45b15cf`  |
| 1804   | Layout 2 | `e11df45b15cf`  |
| 1794   | Layout 2 | `e11df45b15cf`  |
| 1790   | Layout 2 | `e11df45b15cf`  |
| 1784   | Layout 2 | `e11df45b15cf`  |
| 1774   | Layout 2 | `e11df45b15cf`  |
| 1771   | Layout 2 | `e11df45b15cf`  |
| 1762   | Layout 2 | `e11df45b15cf`  |
| 1759   | Layout 2 | `e11df45b15cf`  |
| 1754   | Layout 2 | `e11df45b15cf`  |
| 1749   | Layout 2 | `e11df45b15cf`  |
| 1743   | Layout 2 | `e11df45b15cf`  |
| 1737   | Layout 2 | `e11df45b15cf`  |
| 1731   | Layout 2 | `e11df45b15cf`  |
| 1725   | Layout 2 | `e11df45b15cf`  |
| 1717   | Layout 2 | `e11df45b15cf`  |
| 1710   | Layout 2 | `e11df45b15cf`  |
| 1704   | Layout 2 | `e11df45b15cf`  |
| 1698   | Layout 2 | `e11df45b15cf`  |
| 1690   | Layout 1 | `e11df45b15cf`  |
| 1685   | Layout 1 | `e11df45b15cf`  |
| 1680   | Layout 1 | `e11df45b15cf`  |
| 1674   | Layout 1 | `e11df45b15cf`  |
| 1668   | Layout 1 | `e11df45b15cf`  |
| 1659   | Layout 1 | `e11df45b15cf`  |
| 1649   | Layout 1 | `e11df45b15cf`  |
| 1642   | Layout 1 | `e11df45b15cf`  |
| 1636   | Layout 1 | `e11df45b15cf`  |
| 1628   | Layout 1 | `e11df45b15cf`  |
| 1622   | Layout 1 | `e11df45b15cf`  |
| 1614   | Layout 1 | `e11df45b15cf`  |
| 1608   | Layout 1 | `e11df45b15cf`  |
| 1602   | Layout 1 | `e11df45b15cf`  |
| 1598   | Layout 1 | `e11df45b15cf`  |
| 1594   | Layout 1 | `e11df45b15cf`  |
| 1590   | Layout 1 | `e11df45b15cf`  |
| 1587   | Layout 1 | `e11df45b15cf`  |
| 1584   | Layout 1 | `e11df45b15cf`  |
| 1579   | Layout 1 | `e11df45b15cf`  |
| 1572   | Layout 1 | `e11df45b15cf`  |
| 1565   | Layout 1 | `e11df45b15cf`  |
| 1559   | Layout 1 | `e11df45b15cf`  |
| 1554   | Layout 1 | `e11df45b15cf`  |
| 1547   | Layout 1 | `e11df45b15cf`  |
| 1537   | Layout 1 | `e11df45b15cf`  |
| 1529   | Layout 1 | `e11df45b15cf`  |
| 1524   | Layout 1 | `e11df45b15cf`  |
| 1519   | Layout 1 | `e11df45b15cf`  |
| 1509   | Layout 1 | `e11df45b15cf`  |
| 1506   | Layout 1 | `e11df45b15cf`  |
| 1504   | Layout 1 | `e11df45b15cf`  |
| 1500   | Layout 1 | `e11df45b15cf`  |
| 1493   | Layout 1 | `e11df45b15cf`  |
| 1489   | Layout 1 | `e11df45b15cf`  |
| 1485   | Layout 1 | `e11df45b15cf`  |
| 1481   | Layout 1 | `e11df45b15cf`  |
| 1474   | Layout 1 | `e11df45b15cf`  |
| 1466   | Layout 1 | `e11df45b15cf`  |
| 1462   | Layout 1 | `e11df45b15cf`  |
| 1459   | Layout 1 | `e11df45b15cf`  |
| 1453   | Layout 1 | `e11df45b15cf`  |
| 1450   | Layout 1 | `e11df45b15cf`  |
| 1445   | Layout 1 | `e11df45b15cf`  |
| 1439   | Layout 1 | `e11df45b15cf`  |
| 1433   | Layout 1 | `e11df45b15cf`  |
| 1430   | Layout 1 | `e11df45b15cf`  |
| 1426   | Layout 1 | `e11df45b15cf`  |
| 1421   | Layout 1 | `e11df45b15cf`  |
| 1417   | Layout 1 | `e11df45b15cf`  |
| 1416   | Layout 1 | `e11df45b15cf`  |
| 1409   | Layout 1 | `e11df45b15cf`  |
| 1405   | Layout 1 | `e11df45b15cf`  |
| 1401   | Layout 1 | `e11df45b15cf`  |
| 1396   | Layout 1 | `e11df45b15cf`  |
| 1391   | Layout 1 | `e11df45b15cf`  |
| 1390   | Layout 1 | `e11df45b15cf`  |
| 1386   | Layout 1 | `e11df45b15cf`  |
| 1381   | Layout 1 | `e11df45b15cf`  |
| 1379   | Layout 1 | `e11df45b15cf`  |
| 1372   | Layout 1 | `e11df45b15cf`  |
| 1366   | Layout 1 | `e11df45b15cf`  |
| 1364   | Layout 1 | `e11df45b15cf`  |
| 1363   | Layout 1 | `e11df45b15cf`  |
| 1360   | Layout 1 | `e11df45b15cf`  |
| 1358   | Layout 1 | `e11df45b15cf`  |
| 1355   | Layout 1 | `e11df45b15cf`  |
| 1351   | Layout 1 | `e11df45b15cf`  |
| 1348   | Layout 1 | `e11df45b15cf`  |
| 1346   | Layout 1 | `e11df45b15cf`  |
| 1341   | Layout 1 | `e11df45b15cf`  |
| 1340   | Layout 1 | `e11df45b15cf`  |
| 1338   | Layout 1 | `e11df45b15cf`  |
| 1335   | Layout 1 | `e11df45b15cf`  |
| 1333   | Layout 1 | `e11df45b15cf`  |
| 1329   | Layout 1 | `e11df45b15cf`  |
| 1327   | Layout 1 | `e11df45b15cf`  |
| 1324   | Layout 1 | `e11df45b15cf`  |
| 1321   | Layout 1 | `e11df45b15cf`  |
| 1319   | Layout 1 | `e11df45b15cf`  |
| 1318   | Layout 1 | `e11df45b15cf`  |
| 1316   | Layout 1 | `e11df45b15cf`  |
| 1313   | Layout 1 | `e11df45b15cf`  |
| 1311   | Layout 1 | `e11df45b15cf`  |
| 1309   | Layout 1 | `e11df45b15cf`  |
| 1304   | Layout 1 | `e11df45b15cf`  |
| 1292   | Layout 1 | `e11df45b15cf`  |
| 1286   | Layout 1 | `e11df45b15cf`  |
| 1280   | Layout 1 | `e11df45b15cf`  |
| 1276   | Layout 1 | `e11df45b15cf`  |
| 1267   | Layout 1 | `e11df45b15cf`  |
| 1261   | Layout 1 | `e11df45b15cf`  |
| 1256   | Layout 1 | `e11df45b15cf`  |
| 1250   | Layout 1 | `e11df45b15cf`  |
| 1246   | Layout 1 | `e11df45b15cf`  |
| 1239   | Layout 1 | `e11df45b15cf`  |
| 1230   | Layout 1 | `e11df45b15cf`  |
| 1226   | No file  | `e11df45b15cf`  |
| 1220   | No file  | `e11df45b15cf`  |
| 1217   | No file  | `e11df45b15cf`  |
| 1211   | No file  | `e11df45b15cf`  |
| 1210   | No file  | `e11df45b15cf`  |
| 1208   | No file  | `e11df45b15cf`  |
| 1203   | No file  | `e11df45b15cf`  |
| 1197   | No file  | `e11df45b15cf`  |
| 1194   | No file  | `e11df45b15cf`  |
| 1192   | No file  | `e11df45b15cf`  |
| 1187   | No file  | `e11df45b15cf`  |
| 1183   | No file  | `e11df45b15cf`  |
| 1177   | No file  | `e11df45b15cf`  |
| 1173   | No file  | `e11df45b15cf`  |
| 1167   | No file  | `e11df45b15cf`  |
| 1164   | No file  | `e11df45b15cf`  |
| 1156   | No file  | `e11df45b15cf`  |
| 1149   | No file  | `e11df45b15cf`  |
| 1144   | No file  | `e11df45b15cf`  |
| 1137   | No file  | `e11df45b15cf`  |
| 1132   | No file  | `e11df45b15cf`  |
| 1127   | No file  | `e11df45b15cf`  |
| 1122   | No file  | `e11df45b15cf`  |
| 1118   | No file  | `e11df45b15cf`  |
| 1114   | No file  | `e11df45b15cf`  |
| 1109   | No file  | `e11df45b15cf`  |
| 1102   | No file  | `e11df45b15cf`  |
| 1096   | No file  | `e11df45b15cf`  |
| 1088   | No file  | `e11df45b15cf`  |
| 1081   | No file  | `e11df45b15cf`  |
| 1076   | No file  | `e11df45b15cf`  |
| 1069   | No file  | `e11df45b15cf`  |
| 1064   | No file  | `e11df45b15cf`  |
| 1058   | No file  | `e11df45b15cf`  |
| 1051   | No file  | `e11df45b15cf`  |
| 1044   | No file  | `e11df45b15cf`  |
| 1036   | No file  | `e11df45b15cf`  |
| 1026   | No file  | `e11df45b15cf`  |
| 1016   | No file  | `e11df45b15cf`  |
| 1009   | No file  | `e11df45b15cf`  |
| 1005   | No file  | `e11df45b15cf`  |
| 1000   | No file  | `e11df45b15cf`  |
| 998    | No file  | `e11df45b15cf`  |
| 990    | No file  | `e11df45b15cf`  |
| 979    | No file  | `e11df45b15cf`  |
| 972    | No file  | `e11df45b15cf`  |
| 963    | No file  | `e11df45b15cf`  |
| 955    | No file  | `e11df45b15cf`  |
| 946    | No file  | `e11df45b15cf`  |
| 938    | No file  | `e11df45b15cf`  |
| 927    | No file  | `e11df45b15cf`  |
| 911    | No file  | `e11df45b15cf`  |
| 904    | No file  | `e11df45b15cf`  |
| 899    | No file  | `e11df45b15cf`  |
| 894    | No file  | `e11df45b15cf`  |
| 885    | No file  | `e11df45b15cf`  |
| 879    | No file  | `e11df45b15cf`  |
| 872    | No file  | `e11df45b15cf`  |
| 864    | No file  | `e11df45b15cf`  |
| 855    | No file  | `e11df45b15cf`  |
| 853    | No file  | `e11df45b15cf`  |
| 845    | No file  | `e11df45b15cf`  |
| 837    | No file  | `e11df45b15cf`  |
| 829    | No file  | `e11df45b15cf`  |
| 822    | No file  | `e11df45b15cf`  |
| 814    | No file  | `e11df45b15cf`  |
| 805    | No file  | `e11df45b15cf`  |
| 794    | No file  | `e11df45b15cf`  |
| 787    | No file  | `e11df45b15cf`  |
| 780    | No file  | `e11df45b15cf`  |
| 771    | No file  | `e11df45b15cf`  |
| 760    | No file  | `e11df45b15cf`  |
| 748    | No file  | `e11df45b15cf`  |
| 741    | No file  | `e11df45b15cf`  |
| 736    | No file  | `e11df45b15cf`  |
| 731    | No file  | `e11df45b15cf`  |
| 723    | No file  | `e11df45b15cf`  |
| 711    | No file  | `e11df45b15cf`  |
| 707    | No file  | `e11df45b15cf`  |
| 697    | No file  | `e11df45b15cf`  |
| 689    | No file  | `e11df45b15cf`  |
| 683    | No file  | `e11df45b15cf`  |
| 678    | No file  | `e11df45b15cf`  |
| 670    | No file  | `e11df45b15cf`  |
| 661    | No file  | `e11df45b15cf`  |
| 656    | No file  | `e11df45b15cf`  |
| 652    | No file  | `e11df45b15cf`  |
| 643    | No file  | `e11df45b15cf`  |
| 637    | No file  | `e11df45b15cf`  |
| 630    | No file  | `e11df45b15cf`  |
| 627    | No file  | `e11df45b15cf`  |
| 621    | No file  | `e11df45b15cf`  |
| 617    | No file  | `e11df45b15cf`  |
| 615    | No file  | `e11df45b15cf`  |
| 606    | No file  | `e11df45b15cf`  |
| 599    | No file  | `e11df45b15cf`  |
| 592    | No file  | `e11df45b15cf`  |
| 586    | No file  | `e11df45b15cf`  |
| 577    | No file  | `e11df45b15cf`  |
| 569    | No file  | `e11df45b15cf`  |
| 561    | No file  | `e11df45b15cf`  |
| 554    | No file  | `e11df45b15cf`  |
| 542    | No file  | `e11df45b15cf`  |
| 532    | No file  | `e11df45b15cf`  |
| 531    | No file  | `e11df45b15cf`  |
| 526    | No file  | `e11df45b15cf`  |
| 521    | No file  | `e11df45b15cf`  |
| 517    | No file  | `e11df45b15cf`  |
| 510    | No file  | `e11df45b15cf`  |
| 508    | No file  | `e11df45b15cf`  |
| 504    | No file  | `e11df45b15cf`  |
| 497    | No file  | `e11df45b15cf`  |
| 491    | No file  | `e11df45b15cf`  |
| 485    | No file  | `e11df45b15cf`  |
| 478    | No file  | `e11df45b15cf`  |
| 472    | No file  | `e11df45b15cf`  |
| 466    | No file  | `e11df45b15cf`  |
| 457    | No file  | `e11df45b15cf`  |
| 452    | No file  | `e11df45b15cf`  |
| 449    | No file  | `e11df45b15cf`  |
| 435    | No file  | `e11df45b15cf`  |

<!-- versions:end -->

## Companion Files

- `titleoffset.dbss` - required. Provides `title_id -> (offset, size)` block
  lookup.
- `languagedata_en.loc` - optional for English title/requirement display.

## Layout 2

### File Layout

A record count, then the records back to back; `titleoffset.dbss` addresses
each one.

| Offset  | Type          | Field   | Notes                                           |
| ------- | ------------- | ------- | ----------------------------------------------- |
| `+0x00` | u32           | count   | Number of records; equals the `titleoffset.dbss` count |
| `+0x04` | Record[count] | records | See Record                                      |

### Record (variable: 100 bytes + text)

All inspected records fit one generalized header. The older A/B/C layouts are
just `contents_group_count` values 1, 2, and 3. The tail after `requirement_text_kr`
reads the same on all 3,177 records of client 3473; the offsets in the tail field names count from the end of `requirement_text_kr`.

| Offset                     | Type           | Field                     | Notes                                                             |
| -------------------------- | -------------- | ------------------------- | ----------------------------------------------------------------- |
| `+0x00`                    | u32            | contents_group_count      | Number of contents groups                                         |
| `+0x04`                    | u32[contents_group_count] | contents_group_hashes | The title's contents groups as the client's string hash of their decimal text, `0` for none. See Field Names |
| `contents_group_hashes+0x00` | u32          | title_id                  | Matches offset entry and loc string ID                            |
| `contents_group_hashes+0x04` | str16        | title_text_kr             | Korean title, PAColor-tagged on the styled title records, see Styled Title Records |
| `title_text_kr+0x00`       | str16          | requirement_text_kr       | Korean requirement, usually with PAColor tags                     |
| `requirement_text_kr+0x00` | u32            | title_type                | What earns the title, `0` on every record, see Title Condition    |
| `requirement_text_kr+0x04` | u32            | category_id               | See Category IDs; `0` on 1,321 records, `1` on 900, `2` on 197, `3` on 759 (client 3473) |
| `requirement_text_kr+0x08` | u32            | parameter_1               | `0` on every record, see Title Condition                          |
| `requirement_text_kr+0x0C` | u32            | parameter_2               | `0` on every record, see Title Condition                          |
| `requirement_text_kr+0x10` | u32            | parameter_3               | `0` on every record, see Title Condition                          |
| `requirement_text_kr+0x14` | u32            | need_key                  | `0` on every record, see Title Condition                          |
| `requirement_text_kr+0x18` | u32            | need_count                | `0` on every record, see Title Condition                          |
| `requirement_text_kr+0x1C` | i64            | acquired_expiration_date  | Seconds after which an acquired title expires, `0` for never. Set on 75 records, `3600` to `7776000` (client 3561) |
| `requirement_text_kr+0x24` | i64            | apply_expiration_date     | Seconds after which an applied title expires, `0` for never. Set on 95 records, `604800` to `15552000` (client 3561) |
| `requirement_text_kr+0x2C` | str8           | effect_name               | Aura/effect name, e.g. `vCalsutain_Buff_Aura_02A`; empty on 3,105 records (client 3473) |
| `effect_name+0x00`         | str8           | color_argb                | ASCII hex, e.g. `FFFF7124`; 8 characters on 365 records, else empty (client 3473) |
| `color_argb+0x00`          | u32            | color_value               | Same value as little-endian integer; `0` when `color_argb` is empty |
| `color_argb+0x04`          | u32            | unknown_after_color_value | `0` on every record                                               |
| `color_argb+0x08`          | u64            | authority_pointer         | Slot the client fills after loading, `0` in the file, see Field Names |

Observed `contents_group_count` distribution:

| contents_group_count | Count | Former Layout  |
| -------------------- | ----- | -------------- |
| 1                    | 2,844 | A              |
| 2                    | 175   | B              |
| 3                    | 15    | C              |
| 4                    | 1     | Previously `?` |
| 6                    | 13    | Previously `?` |

Earlier versions of this doc read the count of `title_text_kr` as a u32
`style_or_title_len` and a u32 `zero`, and the count of
`requirement_text_kr` as a u16 `requirement_text_length` and three u16 `0`.
Both are the u64 count of a `str16`.

### `titleoffset.dbss`

| Offset  | Type              | Field | Notes       |
| ------- | ----------------- | ----- | ----------- |
| `+0x00` | u32               | count | Entry count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row |

Observed entries: 3,048 in the pre-2026-09-27 test fixture, 3,172 in the
2026-09-27 client. The largest `offset + size` equals the `title.dbss` byte
length, so the offset table accounts for the full file.

### Offset Row (12 bytes)

| Offset  | Type | Field    | Notes                                                |
| ------- | ---- | -------- | ---------------------------------------------------- |
| `+0x00` | u32  | title_id | Title ID                                             |
| `+0x04` | u32  | offset   | Offset into `title.dbss`, at the start of the record |
| `+0x08` | u32  | size     | Block size                                           |

## Layout 1

The record has no `authority_pointer`, so it ends 8 bytes earlier.

### Record (variable: 92 bytes + text)

| Offset                     | Type           | Field                     | Notes      |
| -------------------------- | -------------- | ------------------------- | ---------- |
| `+0x00`                    | u32            | contents_group_count      |            |
| `+0x04`                    | u32[contents_group_count] | contents_group_hashes |     |
| `contents_group_hashes+0x00` | u32          | title_id                  |            |
| `contents_group_hashes+0x04` | str16        | title_text_kr             |            |
| `title_text_kr+0x00`       | str16          | requirement_text_kr       |            |
| `requirement_text_kr+0x00` | u32            | title_type                |            |
| `requirement_text_kr+0x04` | u32            | category_id               |            |
| `requirement_text_kr+0x08` | u32            | parameter_1               |            |
| `requirement_text_kr+0x0C` | u32            | parameter_2               |            |
| `requirement_text_kr+0x10` | u32            | parameter_3               |            |
| `requirement_text_kr+0x14` | u32            | need_key                  |            |
| `requirement_text_kr+0x18` | u32            | need_count                |            |
| `requirement_text_kr+0x1C` | i64            | acquired_expiration_date  |            |
| `requirement_text_kr+0x24` | i64            | apply_expiration_date     |            |
| `requirement_text_kr+0x2C` | str8           | effect_name               |            |
| `effect_name+0x00`         | str8           | color_argb                |            |
| `color_argb+0x00`          | u32            | color_value               |            |
| `color_argb+0x04`          | u32            | unknown_after_color_value |            |

## Text Payload

Most records have a plain Korean title followed by the Korean requirement
string.

The count of `requirement_text_kr` is the UTF-16 code-unit length of the tagged
requirement string, not the visible text length after stripping PA tags.

Example, title ID `44`:

| Field                     | Value                    |
| ------------------------- | ------------------------ |
| English title             | `Stoneback Crab Artisan` |
| Korean title              | `돌멘게 공예가`          |
| Requirement length marker | `66`                     |
| Tagged requirement length | `66`                     |
| Plain requirement length  | `35`                     |
| Category                  | `1` / Combat             |

## Styled Title Records

Thirty records, title IDs `3645..3674`, begin their text payload with a PAColor
tag. These are class "MASTER ..." titles. For these records, as for every
other, the header field after `title_id` is the count of `title_text_kr`, here
the length of the styled title payload.

Example, title ID `3645`:

| Field                            | Value                   |
| -------------------------------- | ----------------------- |
| Header field                     | `231`                   |
| Styled title payload length      | `231` UTF-16 code units |
| Plain title after stripping tags | `MASTER WARRIOR`        |
| Requirement length marker        | `115`                   |
| Category                         | `0` / World             |

An earlier version of this doc read the styled title payload as 232 code units,
the header field plus one, with the requirement length marker as its final code
unit. That last unit is the low half of the `requirement_text_kr` count.

## Category IDs

`title.dbss` itself carries a category field after the requirement text.

| ID  | Name       |
| --- | ---------- |
| 0   | World      |
| 1   | Combat     |
| 2   | Life Skill |
| 3   | Fishing    |

## Extra Payload And Title Color

Most default-color titles have no non-zero payload after the category field.
Most non-default-color titles have a 64-byte or 88-byte extra payload. The title
color is encoded near the end of that payload as both an ASCII `AARRGGBB`
string and the same value as a little-endian u32.

The extra payload is the Record tail from `parameter_1` to
`unknown_after_color_value` with its trailing zeros cut: 64 bytes when
`effect_name` is empty and `color_argb` holds 8 characters, 88 bytes when
`effect_name` holds 24. `color_argb` is the `color_len` and `color_argb` of
earlier versions of this doc, and `effect_name` their `effect_len` and
`effect_name`.

Example:

```text
46 46 46 46 37 31 32 34 24 71 ff ff
F  F  F  F  7  1  2  4  packed 0xFFFF7124
```

This decodes to `0xFFFF7124`, displayed in CSS as `#FF7124`.

88-byte payloads add an aura/effect string before the color. The name is
probably misspelled data (`Calsutain` instead of `Calustian` or similar), so
parsers should preserve it exactly.

In the current extracted sample, 335 records decode a title color from this
payload. For example, title ID `3451` (`Fisher`) has the same `0xFFAFEEEE`
payload color as `Angel`. This was visually confirmed in-game.

Other visual confirmations:

| Titles                                                           | Payload Color | Result                                |
| ---------------------------------------------------------------- | ------------- | ------------------------------------- |
| `The Greatest Guardian`, `#BDORemastered`, `One of the Greatest` | `0xFFFF7124`  | Same color                            |
| `REBOOT`                                                         | `0xFFFF7124`  | Same color family as the titles above |
| `Nouverikant`                                                    | `0xFFFFB400`  | Not the same as `REBOOT`              |

These confirmations support using the DBSS payload color as the precise source
for individual non-default title display.

## PAColor Tags

Requirement text commonly starts with:

```text
<PAColor0xFFf32200>칭호 조건<PAOldColor>:
```

This default requirement label color is not the visible title-name color.
The English requirement (LOC type 1, `str_id4` 1) carries the same tag on its
`Title Requirement` label in all 3,322 rows on client 3458. The parser keeps the
tags in `requirement_text_kr`, and the table draws them.

Special "MASTER ..." title names are different: their title payload itself is
PAColor-tagged, so those PAColor tags are part of the displayed title name. The
tags draw a gradient, one colour per letter pair: `MASTER WARRIOR` goes from
`0xffffffff` on `MA` down to `0xff424242` on `R`, as in game. The parser keeps
the tags in `title_text_kr`, and the English LOC name (type 1) carries the same
tags. Two more LOC names are tagged without a styled payload (`Seasonal
Sensation!`, `Rise Above the Disorder`); title 1348 `Lights, Camera, Action!`
has a stored payload colour and a different LOC tag colour; the table draws the
tag colour (unchecked in game).

## Style Field

Earlier versions of this doc read the header field after `title_id`
(`style_or_title_len`) as a style/category-like value for normal records, with
common values `2..17`, rare values through `28` and `43`, and a few high values
used only by styled title records. It is the count of `title_text_kr`: the
title's length in UTF-16 code units.

It does not identify the final visible title color. Counterexample: three
titles of 7 code units each.

| Title ID | Title                      | Header Field | Visual Result |
| -------- | -------------------------- | ------------ | ------------- |
| `2117`   | The Greatest Guardian      | `7`          | Special color |
| `44`     | Stoneback Crab Artisan     | `7`          | Normal blue   |
| `45`     | Stoneback Crab Philosopher | `7`          | Normal blue   |

## Field Names

The names from `contents_group_hashes` to `color_value` follow the columns of the
`Title_Table` sheet of the version 1784 server datasheets and the member order of
`gc::TitleStaticStatus` in the 2016 client's debug symbols. The decompiled
version 1784 server and game code read the record in the same order.

- `contents_group_hashes` holds the sheet's `ContentsGroupKey` list, such as
  `2,111`, hashed key by key as in
  [`contentsgroupoptionstaticstatusmanager.bss`](../bss/contentsgroupoptionstaticstatusmanager_bss.md).
  The keys equal the sheet on 1,949 of 1,949 titles of client 1784, and every hash of
  client 3561 belongs to a group key.
- `authority_pointer` is `0` in the file. The decompiled version 1784 game code
  points it at the title's row of the Shadow Arena title authorities once both
  tables are loaded, and `ToClient_CheckTitleAuthority` reads it there. It came with client 1698.

## Title Condition

`title_type`, `parameter_1` to `parameter_3`, `need_key` and `need_count` say
what earns a title. They are `0` in every client file, so the condition is on the
server only and the client shows `requirement_text_kr` in its place.

The version 1784 server sheet has the same fields as `Type` and `Parameter1`
to `Parameter3`, and `Type` equals the file on 1,949 of 1,949 titles, `0` on all. The
decompiled version 1784 server code refuses a type above 22, looks up `need_key` as
the key the type counts, and reads a `need_count` of `0` as 1. The 2016 client's debug
symbols name the types in `gc::TitleStaticStatus::TitleType`:

| Type | Name                       | Type | Name            |
| ---- | -------------------------- | ---- | --------------- |
| 0    | CheckMonsterGroupKillCount | 8    | EventTitle      |
| 1    | MonsterKillCount           | 9    | Level           |
| 2    | KnowledgeCount             | 10   | ExplorePoint    |
| 3    | CollectItemCount           | 11   | Wp              |
| 4    | EnchantResultCount         | 12   | QuestClearNo    |
| 5    | ExplorationCount           | 13   | ItemProduceCount |
| 6    | LifeExperienceLevel        | 14   | EnchantStackCount |
| 7    | QuestClearCount            |      |                 |

## Expiration Dates

`acquired_expiration_date` and `apply_expiration_date` are durations in
seconds, all whole hours or days. The six node and conquest war titles `1134`
to `1139` store 2 hours and 7 days, many event titles 30 days in one or both.
The handler shows them as `2h` and `30d`.

Both names are columns of the `Title_Table` sheet of the version 1784 server
datasheets. `applyExpirationDate` equals the file on 1,949 of 1,949 titles.
`acquiredExpirationDate` equals it on the 1,454 titles whose cell is a
number. The other 495 cells hold text and the file has `0`.

## Recommended Parser Behavior

1. Use `titleoffset.dbss` to slice blocks.
2. Read `contents_group_count`, then `contents_group_hashes` and `title_id`.
3. Read `title_text_kr` and `requirement_text_kr` through their u64 counts.
4. Read `category_id`, then `effect_name`, `color_argb` and `color_value` at
   their Record offsets.
5. A `title_text_kr` that starts with a PAColor tag is a styled title.
6. Strip PA tags only for readable display; keep raw PA tags for debugging.
7. Look up English name/requirement from `languagedata_en.loc`:
   - Name: `str_type=1, str_id1=title_id, str_id4=0`
   - Requirement: `str_type=1, str_id1=title_id, str_id4=1`

## Notes

- The previously unknown `?` layouts are now explained by `contents_group_count` values 4
  and 6.
- The old `u32_14`, `u32_18`, and similar columns can be UTF-16 text fragments,
  not structured integers.
- `titlecategory.bss` is not needed for category display; `title.dbss` carries
  the category after the requirement string.

## Open Questions

### What `unknown_after_color_value` Holds

The u32 after `color_value` is `0` on every record. The decompiled version 1784
server and game code read it, but I found no code that uses it, and no sheet
column is left for it.

### Normal Title Name Color

For titles without an extra color payload, the default visible color is still
not stored as a per-record RGB value in `title.dbss`. Disproven candidates:

- Requirement `_PA_COLOR_MARKER`
- `style_or_title_len` alone (the count of `title_text_kr`)
- A fixed early `u32` field after the title text

Likely sources still to investigate:

- client-side title color table
- UI scripts / title rendering logic
- another DBSS file related to title grade/type/color
- implicit default color chosen by title category/UI code
