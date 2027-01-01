# `petexp.dbss` Format

## Purpose

Defines pet experience curves keyed by EXP table ID. Each record stores a maximum pet level and per-level u64 EXP thresholds. Companion `petexpoffset.dbss` provides keyed lookup into this fixed-size record stream.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                | Bytes | Records                  | Row bytes |
| ------ | -------------- | ------------------- | ----- | ------------------------ | --------- |
| 3      | 1964 and later | `petexp.dbss`       | 3,676 | 9 Record, 9 Data Payload | 408       |
| 3      | 1964 and later | `petexpoffset.dbss` | 94    | 9 Offset Row             | 10        |
| 2      | 1346 to 1958   | `petexp.dbss`       | 2,956 | 9 Data Payload, 9 Record | 326       |
| 2      | 1346 to 1958   | `petexpoffset.dbss` | 94    | 9 Offset Row             | 10        |
| 1      | 1261 to 1341   | `petexp.dbss`       | 2,938 | 9 Data Payload           | 326       |
| 1      | 1261 to 1341   | `petexpoffset.dbss` | 94    | 9 Offset Row             | 10        |

| Layout | File                | Known            | Unknown    |
| ------ | ------------------- | ---------------- | ---------- |
| 3      | `petexp.dbss`       | 3,676 B (100.0%) | 0 B (0.0%) |
| 3      | `petexpoffset.dbss` | 94 B (100.0%)    | 0 B (0.0%) |
| 2      | `petexp.dbss`       | 2,956 B (100.0%) | 0 B (0.0%) |
| 2      | `petexpoffset.dbss` | 94 B (100.0%)    | 0 B (0.0%) |
| 1      | `petexp.dbss`       | 2,938 B (100.0%) | 0 B (0.0%) |
| 1      | `petexpoffset.dbss` | 94 B (100.0%)    | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `0832777d2901`  |
| 3561   | Layout 3 | `0832777d2901`  |
| 3537   | Layout 3 | `0832777d2901`  |
| 3483   | Layout 3 | `0832777d2901`  |
| 3482   | Layout 3 | `0832777d2901`  |
| 3474   | Layout 3 | `0832777d2901`  |
| 3473   | Layout 3 | `0832777d2901`  |
| 3464   | Layout 3 | `0832777d2901`  |
| 3458   | Layout 3 | `0832777d2901`  |
| 3454   | Layout 3 | `0832777d2901`  |
| 3444   | Layout 3 | `0832777d2901`  |
| 3435   | Layout 3 | `0832777d2901`  |
| 3426   | Layout 3 | `0832777d2901`  |
| 3418   | Layout 3 | `0832777d2901`  |
| 3412   | Layout 3 | `0832777d2901`  |
| 3402   | Layout 3 | `0832777d2901`  |
| 3396   | Layout 3 | `0832777d2901`  |
| 3387   | Layout 3 | `0832777d2901`  |
| 3381   | Layout 3 | `0832777d2901`  |
| 3373   | Layout 3 | `0832777d2901`  |
| 3364   | Layout 3 | `0832777d2901`  |
| 3356   | Layout 3 | `0832777d2901`  |
| 3349   | Layout 3 | `0832777d2901`  |
| 3342   | Layout 3 | `0832777d2901`  |
| 3335   | Layout 3 | `0832777d2901`  |
| 3326   | Layout 3 | `0832777d2901`  |
| 3321   | Layout 3 | `0832777d2901`  |
| 3314   | Layout 3 | `0832777d2901`  |
| 3303   | Layout 3 | `0832777d2901`  |
| 3302   | Layout 3 | `0832777d2901`  |
| 3293   | Layout 3 | `0832777d2901`  |
| 3283   | Layout 3 | `0832777d2901`  |
| 3275   | Layout 3 | `0832777d2901`  |
| 3267   | Layout 3 | `0832777d2901`  |
| 3258   | Layout 3 | `0832777d2901`  |
| 3251   | Layout 3 | `0832777d2901`  |
| 3242   | Layout 3 | `0832777d2901`  |
| 3235   | Layout 3 | `0832777d2901`  |
| 3229   | Layout 3 | `0832777d2901`  |
| 3212   | Layout 3 | `0832777d2901`  |
| 3203   | Layout 3 | `0832777d2901`  |
| 3193   | Layout 3 | `0832777d2901`  |
| 3186   | Layout 3 | `0832777d2901`  |
| 3177   | Layout 3 | `0832777d2901`  |
| 3169   | Layout 3 | `0832777d2901`  |
| 3158   | Layout 3 | `0832777d2901`  |
| 3151   | Layout 3 | `0832777d2901`  |
| 3144   | Layout 3 | `0832777d2901`  |
| 3133   | Layout 3 | `0832777d2901`  |
| 3125   | Layout 3 | `0832777d2901`  |
| 3118   | Layout 3 | `0832777d2901`  |
| 3111   | Layout 3 | `0832777d2901`  |
| 3103   | Layout 3 | `0832777d2901`  |
| 3095   | Layout 3 | `0832777d2901`  |
| 3086   | Layout 3 | `0832777d2901`  |
| 3072   | Layout 3 | `0832777d2901`  |
| 3062   | Layout 3 | `0832777d2901`  |
| 3052   | Layout 3 | `0832777d2901`  |
| 3045   | Layout 3 | `0832777d2901`  |
| 3037   | Layout 3 | `0832777d2901`  |
| 3030   | Layout 3 | `0832777d2901`  |
| 3021   | Layout 3 | `0832777d2901`  |
| 3012   | Layout 3 | `0832777d2901`  |
| 3002   | Layout 3 | `0832777d2901`  |
| 2995   | Layout 3 | `0832777d2901`  |
| 2987   | Layout 3 | `0832777d2901`  |
| 2978   | Layout 3 | `0832777d2901`  |
| 2970   | Layout 3 | `0832777d2901`  |
| 2959   | Layout 3 | `0832777d2901`  |
| 2951   | Layout 3 | `0832777d2901`  |
| 2942   | Layout 3 | `0832777d2901`  |
| 2935   | Layout 3 | `0832777d2901`  |
| 2932   | Layout 3 | `0832777d2901`  |
| 2923   | Layout 3 | `0832777d2901`  |
| 2919   | Layout 3 | `0832777d2901`  |
| 2907   | Layout 3 | `0832777d2901`  |
| 2900   | Layout 3 | `0832777d2901`  |
| 2891   | Layout 3 | `0832777d2901`  |
| 2882   | Layout 3 | `0832777d2901`  |
| 2872   | Layout 3 | `0832777d2901`  |
| 2863   | Layout 3 | `0832777d2901`  |
| 2855   | Layout 3 | `0832777d2901`  |
| 2849   | Layout 3 | `0832777d2901`  |
| 2844   | Layout 3 | `0832777d2901`  |
| 2834   | Layout 3 | `0832777d2901`  |
| 2825   | Layout 3 | `0832777d2901`  |
| 2819   | Layout 3 | `0832777d2901`  |
| 2811   | Layout 3 | `0832777d2901`  |
| 2803   | Layout 3 | `0832777d2901`  |
| 2794   | Layout 3 | `0832777d2901`  |
| 2783   | Layout 3 | `0832777d2901`  |
| 2774   | Layout 3 | `0832777d2901`  |
| 2765   | Layout 3 | `0832777d2901`  |
| 2756   | Layout 3 | `0832777d2901`  |
| 2750   | Layout 3 | `0832777d2901`  |
| 2743   | Layout 3 | `0832777d2901`  |
| 2736   | Layout 3 | `0832777d2901`  |
| 2726   | Layout 3 | `0832777d2901`  |
| 2717   | Layout 3 | `0832777d2901`  |
| 2709   | Layout 3 | `0832777d2901`  |
| 2703   | Layout 3 | `0832777d2901`  |
| 2695   | Layout 3 | `0832777d2901`  |
| 2684   | Layout 3 | `0832777d2901`  |
| 2672   | Layout 3 | `0832777d2901`  |
| 2665   | Layout 3 | `0832777d2901`  |
| 2657   | Layout 3 | `0832777d2901`  |
| 2649   | Layout 3 | `0832777d2901`  |
| 2644   | Layout 3 | `0832777d2901`  |
| 2637   | Layout 3 | `0832777d2901`  |
| 2629   | Layout 3 | `0832777d2901`  |
| 2619   | Layout 3 | `0832777d2901`  |
| 2612   | Layout 3 | `0832777d2901`  |
| 2606   | Layout 3 | `0832777d2901`  |
| 2602   | Layout 3 | `0832777d2901`  |
| 2601   | Layout 3 | `0832777d2901`  |
| 2592   | Layout 3 | `0832777d2901`  |
| 2583   | Layout 3 | `0832777d2901`  |
| 2575   | Layout 3 | `0832777d2901`  |
| 2567   | Layout 3 | `0832777d2901`  |
| 2560   | Layout 3 | `0832777d2901`  |
| 2553   | Layout 3 | `0832777d2901`  |
| 2545   | Layout 3 | `0832777d2901`  |
| 2538   | Layout 3 | `0832777d2901`  |
| 2529   | Layout 3 | `0832777d2901`  |
| 2519   | Layout 3 | `0832777d2901`  |
| 2513   | Layout 3 | `0832777d2901`  |
| 2510   | Layout 3 | `0832777d2901`  |
| 2507   | Layout 3 | `0832777d2901`  |
| 2503   | Layout 3 | `0832777d2901`  |
| 2498   | Layout 3 | `0832777d2901`  |
| 2492   | Layout 3 | `0832777d2901`  |
| 2487   | Layout 3 | `0832777d2901`  |
| 2480   | Layout 3 | `0832777d2901`  |
| 2474   | Layout 3 | `0832777d2901`  |
| 2468   | Layout 3 | `0832777d2901`  |
| 2460   | Layout 3 | `0832777d2901`  |
| 2453   | Layout 3 | `0832777d2901`  |
| 2444   | Layout 3 | `0832777d2901`  |
| 2438   | Layout 3 | `0832777d2901`  |
| 2434   | Layout 3 | `0832777d2901`  |
| 2429   | Layout 3 | `0832777d2901`  |
| 2421   | Layout 3 | `0832777d2901`  |
| 2414   | Layout 3 | `0832777d2901`  |
| 2407   | Layout 3 | `0832777d2901`  |
| 2401   | Layout 3 | `0832777d2901`  |
| 2397   | Layout 3 | `0832777d2901`  |
| 2393   | Layout 3 | `0832777d2901`  |
| 2384   | Layout 3 | `0832777d2901`  |
| 2378   | Layout 3 | `0832777d2901`  |
| 2372   | Layout 3 | `0832777d2901`  |
| 2358   | Layout 3 | `0832777d2901`  |
| 2352   | Layout 3 | `0832777d2901`  |
| 2347   | Layout 3 | `0832777d2901`  |
| 2343   | Layout 3 | `0832777d2901`  |
| 2335   | Layout 3 | `0832777d2901`  |
| 2327   | Layout 3 | `0832777d2901`  |
| 2324   | Layout 3 | `0832777d2901`  |
| 2319   | Layout 3 | `0832777d2901`  |
| 2313   | Layout 3 | `0832777d2901`  |
| 2308   | Layout 3 | `0832777d2901`  |
| 2302   | Layout 3 | `0832777d2901`  |
| 2295   | Layout 3 | `0832777d2901`  |
| 2290   | Layout 3 | `0832777d2901`  |
| 2284   | Layout 3 | `0832777d2901`  |
| 2276   | Layout 3 | `0832777d2901`  |
| 2269   | Layout 3 | `0832777d2901`  |
| 2259   | Layout 3 | `0832777d2901`  |
| 2250   | Layout 3 | `0832777d2901`  |
| 2243   | Layout 3 | `0832777d2901`  |
| 2235   | Layout 3 | `0832777d2901`  |
| 2229   | Layout 3 | `0832777d2901`  |
| 2224   | Layout 3 | `0832777d2901`  |
| 2218   | Layout 3 | `0832777d2901`  |
| 2215   | Layout 3 | `0832777d2901`  |
| 2207   | Layout 3 | `0832777d2901`  |
| 2203   | Layout 3 | `0832777d2901`  |
| 2196   | Layout 3 | `0832777d2901`  |
| 2192   | Layout 3 | `0832777d2901`  |
| 2189   | Layout 3 | `0832777d2901`  |
| 2183   | Layout 3 | `0832777d2901`  |
| 2179   | Layout 3 | `0832777d2901`  |
| 2171   | Layout 3 | `0832777d2901`  |
| 2163   | Layout 3 | `0832777d2901`  |
| 2156   | Layout 3 | `0832777d2901`  |
| 2151   | Layout 3 | `0832777d2901`  |
| 2147   | Layout 3 | `0832777d2901`  |
| 2142   | Layout 3 | `0832777d2901`  |
| 2138   | Layout 3 | `0832777d2901`  |
| 2134   | Layout 3 | `0832777d2901`  |
| 2130   | Layout 3 | `0832777d2901`  |
| 2122   | Layout 3 | `0832777d2901`  |
| 2107   | Layout 3 | `0832777d2901`  |
| 2098   | Layout 3 | `0832777d2901`  |
| 2089   | Layout 3 | `0832777d2901`  |
| 2081   | Layout 3 | `0832777d2901`  |
| 2073   | Layout 3 | `0832777d2901`  |
| 2067   | Layout 3 | `0832777d2901`  |
| 2063   | Layout 3 | `0832777d2901`  |
| 2059   | Layout 3 | `0832777d2901`  |
| 2052   | Layout 3 | `0832777d2901`  |
| 2044   | Layout 3 | `0832777d2901`  |
| 2039   | Layout 3 | `0832777d2901`  |
| 2032   | Layout 3 | `0832777d2901`  |
| 2025   | Layout 3 | `0832777d2901`  |
| 2011   | Layout 3 | `0832777d2901`  |
| 2005   | Layout 3 | `0832777d2901`  |
| 2000   | Layout 3 | `0832777d2901`  |
| 1996   | Layout 3 | `0832777d2901`  |
| 1991   | Layout 3 | `0832777d2901`  |
| 1985   | Layout 3 | `0832777d2901`  |
| 1980   | Layout 3 | `0832777d2901`  |
| 1969   | Layout 3 | `0832777d2901`  |
| 1964   | Layout 3 | `0832777d2901`  |
| 1958   | Layout 2 | `0832777d2901`  |
| 1950   | Layout 2 | `0832777d2901`  |
| 1945   | Layout 2 | `0832777d2901`  |
| 1937   | Layout 2 | `0832777d2901`  |
| 1933   | Layout 2 | `0832777d2901`  |
| 1927   | Layout 2 | `0832777d2901`  |
| 1921   | Layout 2 | `0832777d2901`  |
| 1914   | Layout 2 | `0832777d2901`  |
| 1908   | Layout 2 | `0832777d2901`  |
| 1897   | Layout 2 | `0832777d2901`  |
| 1892   | Layout 2 | `0832777d2901`  |
| 1886   | Layout 2 | `0832777d2901`  |
| 1881   | Layout 2 | `0832777d2901`  |
| 1871   | Layout 2 | `0832777d2901`  |
| 1866   | Layout 2 | `0832777d2901`  |
| 1862   | Layout 2 | `0832777d2901`  |
| 1854   | Layout 2 | `0832777d2901`  |
| 1846   | Layout 2 | `0832777d2901`  |
| 1838   | Layout 2 | `0832777d2901`  |
| 1832   | Layout 2 | `0832777d2901`  |
| 1826   | Layout 2 | `0832777d2901`  |
| 1822   | Layout 2 | `0832777d2901`  |
| 1818   | Layout 2 | `0832777d2901`  |
| 1804   | Layout 2 | `0832777d2901`  |
| 1794   | Layout 2 | `0832777d2901`  |
| 1790   | Layout 2 | `0832777d2901`  |
| 1784   | Layout 2 | `0832777d2901`  |
| 1774   | Layout 2 | `0832777d2901`  |
| 1771   | Layout 2 | `0832777d2901`  |
| 1762   | Layout 2 | `0832777d2901`  |
| 1759   | Layout 2 | `0832777d2901`  |
| 1754   | Layout 2 | `0832777d2901`  |
| 1749   | Layout 2 | `0832777d2901`  |
| 1743   | Layout 2 | `0832777d2901`  |
| 1737   | Layout 2 | `0832777d2901`  |
| 1731   | Layout 2 | `0832777d2901`  |
| 1725   | Layout 2 | `0832777d2901`  |
| 1717   | Layout 2 | `0832777d2901`  |
| 1710   | Layout 2 | `0832777d2901`  |
| 1704   | Layout 2 | `0832777d2901`  |
| 1698   | Layout 2 | `0832777d2901`  |
| 1690   | Layout 2 | `0832777d2901`  |
| 1685   | Layout 2 | `0832777d2901`  |
| 1680   | Layout 2 | `0832777d2901`  |
| 1674   | Layout 2 | `0832777d2901`  |
| 1668   | Layout 2 | `0832777d2901`  |
| 1659   | Layout 2 | `0832777d2901`  |
| 1649   | Layout 2 | `0832777d2901`  |
| 1642   | Layout 2 | `0832777d2901`  |
| 1636   | Layout 2 | `0832777d2901`  |
| 1628   | Layout 2 | `0832777d2901`  |
| 1622   | Layout 2 | `0832777d2901`  |
| 1614   | Layout 2 | `0832777d2901`  |
| 1608   | Layout 2 | `0832777d2901`  |
| 1602   | Layout 2 | `0832777d2901`  |
| 1598   | Layout 2 | `0832777d2901`  |
| 1594   | Layout 2 | `0832777d2901`  |
| 1590   | Layout 2 | `0832777d2901`  |
| 1587   | Layout 2 | `0832777d2901`  |
| 1584   | Layout 2 | `0832777d2901`  |
| 1579   | Layout 2 | `0832777d2901`  |
| 1572   | Layout 2 | `0832777d2901`  |
| 1565   | Layout 2 | `0832777d2901`  |
| 1559   | Layout 2 | `0832777d2901`  |
| 1554   | Layout 2 | `0832777d2901`  |
| 1547   | Layout 2 | `0832777d2901`  |
| 1537   | Layout 2 | `0832777d2901`  |
| 1529   | Layout 2 | `0832777d2901`  |
| 1524   | Layout 2 | `0832777d2901`  |
| 1519   | Layout 2 | `0832777d2901`  |
| 1509   | Layout 2 | `0832777d2901`  |
| 1506   | Layout 2 | `0832777d2901`  |
| 1504   | Layout 2 | `0832777d2901`  |
| 1500   | Layout 2 | `0832777d2901`  |
| 1493   | Layout 2 | `0832777d2901`  |
| 1489   | Layout 2 | `0832777d2901`  |
| 1485   | Layout 2 | `0832777d2901`  |
| 1481   | Layout 2 | `0832777d2901`  |
| 1474   | Layout 2 | `0832777d2901`  |
| 1466   | Layout 2 | `0832777d2901`  |
| 1462   | Layout 2 | `0832777d2901`  |
| 1459   | Layout 2 | `0832777d2901`  |
| 1453   | Layout 2 | `0832777d2901`  |
| 1450   | Layout 2 | `0832777d2901`  |
| 1445   | Layout 2 | `0832777d2901`  |
| 1439   | Layout 2 | `0832777d2901`  |
| 1433   | Layout 2 | `0832777d2901`  |
| 1430   | Layout 2 | `0832777d2901`  |
| 1426   | Layout 2 | `0832777d2901`  |
| 1421   | Layout 2 | `0832777d2901`  |
| 1417   | Layout 2 | `0832777d2901`  |
| 1416   | Layout 2 | `0832777d2901`  |
| 1409   | Layout 2 | `0832777d2901`  |
| 1405   | Layout 2 | `0832777d2901`  |
| 1401   | Layout 2 | `0832777d2901`  |
| 1396   | Layout 2 | `0832777d2901`  |
| 1391   | Layout 2 | `0832777d2901`  |
| 1390   | Layout 2 | `0832777d2901`  |
| 1386   | Layout 2 | `0832777d2901`  |
| 1381   | Layout 2 | `0832777d2901`  |
| 1379   | Layout 2 | `0832777d2901`  |
| 1372   | Layout 2 | `0832777d2901`  |
| 1366   | Layout 2 | `0832777d2901`  |
| 1364   | Layout 2 | `0832777d2901`  |
| 1363   | Layout 2 | `0832777d2901`  |
| 1360   | Layout 2 | `0832777d2901`  |
| 1358   | Layout 2 | `0832777d2901`  |
| 1355   | Layout 2 | `0832777d2901`  |
| 1351   | Layout 2 | `0832777d2901`  |
| 1348   | Layout 2 | `0832777d2901`  |
| 1346   | Layout 2 | `0832777d2901`  |
| 1341   | Layout 1 | `0832777d2901`  |
| 1340   | Layout 1 | `0832777d2901`  |
| 1338   | Layout 1 | `0832777d2901`  |
| 1335   | Layout 1 | `0832777d2901`  |
| 1333   | Layout 1 | `0832777d2901`  |
| 1329   | Layout 1 | `0832777d2901`  |
| 1327   | Layout 1 | `0832777d2901`  |
| 1324   | Layout 1 | `0832777d2901`  |
| 1321   | Layout 1 | `0832777d2901`  |
| 1319   | Layout 1 | `0832777d2901`  |
| 1318   | Layout 1 | `0832777d2901`  |
| 1316   | Layout 1 | `0832777d2901`  |
| 1313   | Layout 1 | `0832777d2901`  |
| 1311   | Layout 1 | `0832777d2901`  |
| 1309   | Layout 1 | `0832777d2901`  |
| 1304   | Layout 1 | `0832777d2901`  |
| 1292   | Layout 1 | `0832777d2901`  |
| 1286   | Layout 1 | `0832777d2901`  |
| 1280   | No file  | `0832777d2901`  |
| 1276   | No file  | `0832777d2901`  |
| 1267   | Layout 1 | `0832777d2901`  |
| 1261   | Layout 1 | `0832777d2901`  |
| 1256   | No file  | `0832777d2901`  |
| 1250   | No file  | `0832777d2901`  |
| 1246   | No file  | `0832777d2901`  |
| 1239   | No file  | `0832777d2901`  |
| 1230   | No file  | `0832777d2901`  |
| 1226   | No file  | `0832777d2901`  |
| 1220   | No file  | `0832777d2901`  |
| 1217   | No file  | `0832777d2901`  |
| 1211   | No file  | `0832777d2901`  |
| 1210   | No file  | `0832777d2901`  |
| 1208   | No file  | `0832777d2901`  |
| 1203   | No file  | `0832777d2901`  |
| 1197   | No file  | `0832777d2901`  |
| 1194   | No file  | `0832777d2901`  |
| 1192   | No file  | `0832777d2901`  |
| 1187   | No file  | `0832777d2901`  |
| 1183   | No file  | `0832777d2901`  |
| 1177   | No file  | `0832777d2901`  |
| 1173   | No file  | `0832777d2901`  |
| 1167   | No file  | `0832777d2901`  |
| 1164   | No file  | `0832777d2901`  |
| 1156   | No file  | `0832777d2901`  |
| 1149   | No file  | `0832777d2901`  |
| 1144   | No file  | `0832777d2901`  |
| 1137   | No file  | `0832777d2901`  |
| 1132   | No file  | `0832777d2901`  |
| 1127   | No file  | `0832777d2901`  |
| 1122   | No file  | `0832777d2901`  |
| 1118   | No file  | `0832777d2901`  |
| 1114   | No file  | `0832777d2901`  |
| 1109   | No file  | `0832777d2901`  |
| 1102   | No file  | `0832777d2901`  |
| 1096   | No file  | `0832777d2901`  |
| 1088   | No file  | `0832777d2901`  |
| 1081   | No file  | `0832777d2901`  |
| 1076   | No file  | `0832777d2901`  |
| 1069   | No file  | `0832777d2901`  |
| 1064   | No file  | `0832777d2901`  |
| 1058   | No file  | `0832777d2901`  |
| 1051   | No file  | `0832777d2901`  |
| 1044   | No file  | `0832777d2901`  |
| 1036   | No file  | `0832777d2901`  |
| 1026   | No file  | `0832777d2901`  |
| 1016   | No file  | `0832777d2901`  |
| 1009   | No file  | `0832777d2901`  |
| 1005   | No file  | `0832777d2901`  |
| 1000   | No file  | `0832777d2901`  |
| 998    | No file  | `0832777d2901`  |
| 990    | No file  | `0832777d2901`  |
| 979    | No file  | `0832777d2901`  |
| 972    | No file  | `0832777d2901`  |
| 963    | No file  | `0832777d2901`  |
| 955    | No file  | `0832777d2901`  |
| 946    | No file  | `0832777d2901`  |
| 938    | No file  | `0832777d2901`  |
| 927    | No file  | `0832777d2901`  |
| 911    | No file  | `0832777d2901`  |
| 904    | No file  | `0832777d2901`  |
| 899    | No file  | `0832777d2901`  |
| 894    | No file  | `0832777d2901`  |
| 885    | No file  | `0832777d2901`  |
| 879    | No file  | `0832777d2901`  |
| 872    | No file  | `0832777d2901`  |
| 864    | No file  | `0832777d2901`  |
| 855    | No file  | `0832777d2901`  |
| 853    | No file  | `0832777d2901`  |
| 845    | No file  | `0832777d2901`  |
| 837    | No file  | `0832777d2901`  |
| 829    | No file  | `0832777d2901`  |
| 822    | No file  | `0832777d2901`  |
| 814    | No file  | `0832777d2901`  |
| 805    | No file  | `0832777d2901`  |
| 794    | No file  | `0832777d2901`  |
| 787    | No file  | `0832777d2901`  |
| 780    | No file  | `0832777d2901`  |
| 771    | No file  | `0832777d2901`  |
| 760    | No file  | `0832777d2901`  |
| 748    | No file  | `0832777d2901`  |
| 741    | No file  | `0832777d2901`  |
| 736    | No file  | `0832777d2901`  |
| 731    | No file  | `0832777d2901`  |
| 723    | No file  | `0832777d2901`  |
| 711    | No file  | `0832777d2901`  |
| 707    | No file  | `0832777d2901`  |
| 697    | No file  | `0832777d2901`  |
| 689    | No file  | `0832777d2901`  |
| 683    | No file  | `0832777d2901`  |
| 678    | No file  | `0832777d2901`  |
| 670    | No file  | `0832777d2901`  |
| 661    | No file  | `0832777d2901`  |
| 656    | No file  | `0832777d2901`  |
| 652    | No file  | `0832777d2901`  |
| 643    | No file  | `0832777d2901`  |
| 637    | No file  | `0832777d2901`  |
| 630    | No file  | `0832777d2901`  |
| 627    | No file  | `0832777d2901`  |
| 621    | No file  | `0832777d2901`  |
| 617    | No file  | `0832777d2901`  |
| 615    | No file  | `0832777d2901`  |
| 606    | No file  | `0832777d2901`  |
| 599    | No file  | `0832777d2901`  |
| 592    | No file  | `0832777d2901`  |
| 586    | No file  | `0832777d2901`  |
| 577    | No file  | `0832777d2901`  |
| 569    | No file  | `0832777d2901`  |
| 561    | No file  | `0832777d2901`  |
| 554    | No file  | `0832777d2901`  |
| 542    | No file  | `0832777d2901`  |
| 532    | No file  | `0832777d2901`  |
| 531    | No file  | `0832777d2901`  |
| 526    | No file  | `0832777d2901`  |
| 521    | No file  | `0832777d2901`  |
| 517    | No file  | `0832777d2901`  |
| 510    | No file  | `0832777d2901`  |
| 508    | No file  | `0832777d2901`  |
| 504    | No file  | `0832777d2901`  |
| 497    | No file  | `0832777d2901`  |
| 491    | No file  | `0832777d2901`  |
| 485    | No file  | `0832777d2901`  |
| 478    | No file  | `0832777d2901`  |
| 472    | No file  | `0832777d2901`  |
| 466    | No file  | `0832777d2901`  |
| 457    | No file  | `0832777d2901`  |
| 452    | No file  | `0832777d2901`  |
| 449    | No file  | `0832777d2901`  |
| 435    | No file  | `0832777d2901`  |

<!-- versions:end -->

## Companion Files

| File                 | Required | Role                                                     |
| -------------------- | -------- | -------------------------------------------------------- |
| `petexpoffset.dbss`  | Required | `exp_table_id -> (data_offset, data_size)` lookup index |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset  | Type          | Field   | Notes                                     |
| ------- | ------------- | ------- | ----------------------------------------- |
| `+0x00` | u32           | count   | Number of EXP table records (observed: 9) |
| `+0x04` | Record[count] | records | See Record                                |

Records begin immediately after the u32 count. The two bytes at `+0x04` are
the first record's key prefix (`first_record_key` in earlier versions of this
doc), not header payload.

### Record (408 bytes)

Each record is stored as `[u16 key_prefix][data_bytes]`. The companion offset points to `data_bytes`, so `record_start = data_offset - 2`.

| Offset  | Type         | Field      | Notes                                               |
| ------- | ------------ | ---------- | --------------------------------------------------- |
| `+0x00` | u16          | key_prefix | Equals `exp_table_id` in the following data payload |
| `+0x02` | Data Payload | data_bytes | 406-byte payload; see Data Payload                  |

### Data Payload (406 bytes)

Offsets are relative to `data_offset` from `petexpoffset.dbss`.

| Offset  | Type    | Field        | Notes                                                                                  |
| ------- | ------- | ------------ | -------------------------------------------------------------------------------------- |
| `+0x00` | u16     | exp_table_id | Matches the 2-byte key prefix and the companion offset key                              |
| `+0x02` | u32     | max_level    | Number of valid EXP thresholds in `level_exp` (observed: 10, 20, 30, 50)               |
| `+0x06` | u64[50] | level_exp    | Fixed-capacity threshold array; only first `max_level` values are populated            |

Unused `level_exp` slots after `max_level` are zero-filled. Data size is always 406 bytes (`2 + 4 + 50 * 8`) even when `max_level` is less than 50.

### `petexpoffset.dbss`

Provides keyed lookup into `petexp.dbss`.

| Offset  | Type              | Field | Notes                          |
| ------- | ----------------- | ----- | ------------------------------ |
| `+0x00` | u32               | count | Must equal `petexp.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                 |

### Offset Row (10 bytes)

| Offset  | Type | Field        | Notes                                                                               |
| ------- | ---- | ------------ | ----------------------------------------------------------------------------------- |
| `+0x00` | u16  | exp_table_id | Matches `key_prefix` and data payload `exp_table_id`                                |
| `+0x02` | u32  | data_offset  | Absolute byte offset in `petexp.dbss` to the data payload, after the 2-byte prefix  |
| `+0x06` | u32  | data_size    | Size of data payload in bytes (observed: 406 for every record)                      |

Offset records are ordered by descending key: 9, 8, 7, 6, 5, 4, 3, 2, 1.

The rows are the same `[u16 id][u32 offset][u32 size]` rows as a PABR offset table, but the file has no `PABR` magic and no 12-byte trailer (94 bytes = 4 + 9 x 10). The parser reads it with `parse_bare_offset_rows` from `_common/pabr_offset.py`.

## Layout 2

Clients 1346 to 1958: `level_exp` holds 40 slots, so every payload is 326
bytes (`2 + 4 + 40 * 8`) and `data_size` is 326. The Record and Data Payload
differ from Layout 3.

### Record (328 bytes)

| Offset  | Type         | Field      | Notes                                               |
| ------- | ------------ | ---------- | --------------------------------------------------- |
| `+0x00` | u16          | key_prefix | Equals `exp_table_id` in the following data payload |
| `+0x02` | Data Payload | data_bytes | 326-byte payload; see Data Payload                  |

### Data Payload (326 bytes)

| Offset  | Type    | Field        | Notes                                                    |
| ------- | ------- | ------------ | -------------------------------------------------------- |
| `+0x00` | u16     | exp_table_id | Matches the 2-byte key prefix and the companion offset key |
| `+0x02` | u32     | max_level    | 10 to 40 on client 1784                                  |
| `+0x06` | u64[40] | level_exp    | Only the first `max_level` values are populated          |

## Layout 1

Clients 1261 to 1341 have no key prefix in front of the payloads. The offset
rows point at the same field, `exp_table_id`. The payload is the 326 bytes of
Layout 2.

### File Layout

| Offset  | Type                | Field   | Notes |
| ------- | ------------------- | ------- | ----- |
| `+0x00` | u32                 | count   |       |
| `+0x04` | Data Payload[count] | records |       |

## Observed Records

| EXP Table ID | Max Level | First EXP Values                       | Last Populated EXP Values |
| ------------ | --------- | -------------------------------------- | ------------------------- |
| 9            | 50        | 2055, 2260, 2599, 2989, 3437          | 13588, 13724, 13861       |
| 8            | 30        | 1746, 1921, 2209, 2541, 2922          | 9105, 9196, 9288          |
| 7            | 20        | 2055, 2260, 2599, 2989, 3437          | 9328, 9794, 10284         |
| 6            | 10        | 2055, 2260, 2599, 2989, 3437          | 5228, 6012, 6914          |
| 5            | 10        | 100, 300, 500, 700, 900               | 1500, 1700, 1900          |
| 4            | 10        | 300, 450, 660, 860, 860               | 1760, 2020, 3020          |
| 3            | 10        | 216, 324, 468, 612, 756               | 1260, 1440, 2160          |
| 2            | 10        | 144, 216, 312, 408, 504               | 840, 960, 1440            |
| 1            | 10        | 120, 180, 260, 340, 420               | 700, 800, 1200            |

Together the nine tables hold 160 level thresholds. Both files are byte-identical in the pre-2026-09-27 fixture and the 2026-09-27 client.

## Notes

- `pet.dbss` selects the table with `exp_key` (header `+0x0F`, the `Pet_Table` sheet's `RequireEXPType`): keys 1 to 4 for pets, 6 to 9 for Laila. Its `max_level` matches the table's `max_level` on every record.
- Tables 6 to 9 are the fairy curves: 6 Faint, 7 Glimmering, 8 Brilliant, 9 Radiant, matching the grade level caps 10, 20, 30 and 50 in [fairyskillchange.dbss](fairyskillchange_dbss.md). The Ornette's Dark Honey Wine tooltip confirms the split: its `13,300` EXP from [fairyfeedingitem.dbss](fairyfeedingitem_dbss.md) lands on Lv. 5 98.84% on tables 6, 7 and 9 (the tooltip's Faint, Glimmering and Radiant line) and on Lv. 6 58.36% on table 8 (its Brilliant line).
- All nine payloads are the same on clients 1341 and 1346, on both sides of the key prefix.
- Records are fixed-capacity, not variable length. `petexpoffset.dbss` still stores offsets and sizes, following the same keyed-index pattern as other DBSS companions.
- The first bytes after the main count (`09 00`) are the first record key prefix, so the apparent 6-byte header should be treated as u32 count plus record 0 prefix.
