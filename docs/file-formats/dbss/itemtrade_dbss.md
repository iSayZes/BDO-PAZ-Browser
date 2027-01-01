# `itemtrade.dbss` Format

## Purpose

The character keys of the NPCs that buy trade goods: trade managers, node
managers with a trade counter and a few quest-area traders. A row is the
character key and nothing else.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records       | Row bytes |
| ------ | -------------- | ---------------------- | ----- | ------------- | --------- |
| 2      | 3561 and later | `itemtrade.dbss`       | 508   | 126 Row       | 4         |
| 2      | 3561 and later | `itemtradeoffset.dbss` | 1,516 | 126 Index Row | 12        |
| 1      | 1276 to 3537   | `itemtrade.dbss`       | 256   | 126 Row       | 2         |
| 1      | 1276 to 3537   | `itemtradeoffset.dbss` | 1,264 | 126 Index Row | 10        |

| Layout | File                   | Known            | Unknown    |
| ------ | ---------------------- | ---------------- | ---------- |
| 2      | `itemtrade.dbss`       | 508 B (100.0%)   | 0 B (0.0%) |
| 2      | `itemtradeoffset.dbss` | 1,516 B (100.0%) | 0 B (0.0%) |
| 1      | `itemtrade.dbss`       | 256 B (100.0%)   | 0 B (0.0%) |
| 1      | `itemtradeoffset.dbss` | 1,264 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `bb8c152f0859`  |
| 3561   | Layout 2 | `bb8c152f0859`  |
| 3537   | Layout 1 | `bb8c152f0859`  |
| 3483   | Layout 1 | `bb8c152f0859`  |
| 3482   | Layout 1 | `bb8c152f0859`  |
| 3474   | Layout 1 | `bb8c152f0859`  |
| 3473   | Layout 1 | `bb8c152f0859`  |
| 3464   | Layout 1 | `bb8c152f0859`  |
| 3458   | Layout 1 | `bb8c152f0859`  |
| 3454   | Layout 1 | `bb8c152f0859`  |
| 3444   | Layout 1 | `bb8c152f0859`  |
| 3435   | Layout 1 | `bb8c152f0859`  |
| 3426   | Layout 1 | `bb8c152f0859`  |
| 3418   | Layout 1 | `bb8c152f0859`  |
| 3412   | Layout 1 | `bb8c152f0859`  |
| 3402   | Layout 1 | `bb8c152f0859`  |
| 3396   | Layout 1 | `bb8c152f0859`  |
| 3387   | Layout 1 | `bb8c152f0859`  |
| 3381   | Layout 1 | `bb8c152f0859`  |
| 3373   | Layout 1 | `bb8c152f0859`  |
| 3364   | Layout 1 | `bb8c152f0859`  |
| 3356   | Layout 1 | `bb8c152f0859`  |
| 3349   | Layout 1 | `bb8c152f0859`  |
| 3342   | Layout 1 | `bb8c152f0859`  |
| 3335   | Layout 1 | `bb8c152f0859`  |
| 3326   | Layout 1 | `bb8c152f0859`  |
| 3321   | Layout 1 | `bb8c152f0859`  |
| 3314   | Layout 1 | `bb8c152f0859`  |
| 3303   | Layout 1 | `bb8c152f0859`  |
| 3302   | Layout 1 | `bb8c152f0859`  |
| 3293   | Layout 1 | `bb8c152f0859`  |
| 3283   | Layout 1 | `bb8c152f0859`  |
| 3275   | Layout 1 | `bb8c152f0859`  |
| 3267   | Layout 1 | `bb8c152f0859`  |
| 3258   | Layout 1 | `bb8c152f0859`  |
| 3251   | Layout 1 | `bb8c152f0859`  |
| 3242   | Layout 1 | `bb8c152f0859`  |
| 3235   | Layout 1 | `bb8c152f0859`  |
| 3229   | Layout 1 | `bb8c152f0859`  |
| 3212   | Layout 1 | `bb8c152f0859`  |
| 3203   | Layout 1 | `bb8c152f0859`  |
| 3193   | Layout 1 | `bb8c152f0859`  |
| 3186   | Layout 1 | `bb8c152f0859`  |
| 3177   | Layout 1 | `bb8c152f0859`  |
| 3169   | Layout 1 | `bb8c152f0859`  |
| 3158   | Layout 1 | `bb8c152f0859`  |
| 3151   | Layout 1 | `bb8c152f0859`  |
| 3144   | Layout 1 | `bb8c152f0859`  |
| 3133   | Layout 1 | `bb8c152f0859`  |
| 3125   | Layout 1 | `bb8c152f0859`  |
| 3118   | Layout 1 | `bb8c152f0859`  |
| 3111   | Layout 1 | `bb8c152f0859`  |
| 3103   | Layout 1 | `bb8c152f0859`  |
| 3095   | Layout 1 | `bb8c152f0859`  |
| 3086   | Layout 1 | `bb8c152f0859`  |
| 3072   | Layout 1 | `bb8c152f0859`  |
| 3062   | Layout 1 | `bb8c152f0859`  |
| 3052   | Layout 1 | `bb8c152f0859`  |
| 3045   | Layout 1 | `bb8c152f0859`  |
| 3037   | Layout 1 | `bb8c152f0859`  |
| 3030   | Layout 1 | `bb8c152f0859`  |
| 3021   | Layout 1 | `bb8c152f0859`  |
| 3012   | Layout 1 | `bb8c152f0859`  |
| 3002   | Layout 1 | `bb8c152f0859`  |
| 2995   | Layout 1 | `bb8c152f0859`  |
| 2987   | Layout 1 | `bb8c152f0859`  |
| 2978   | Layout 1 | `bb8c152f0859`  |
| 2970   | Layout 1 | `bb8c152f0859`  |
| 2959   | Layout 1 | `bb8c152f0859`  |
| 2951   | Layout 1 | `bb8c152f0859`  |
| 2942   | Layout 1 | `bb8c152f0859`  |
| 2935   | Layout 1 | `bb8c152f0859`  |
| 2932   | Layout 1 | `bb8c152f0859`  |
| 2923   | Layout 1 | `bb8c152f0859`  |
| 2919   | Layout 1 | `bb8c152f0859`  |
| 2907   | Layout 1 | `bb8c152f0859`  |
| 2900   | Layout 1 | `bb8c152f0859`  |
| 2891   | Layout 1 | `bb8c152f0859`  |
| 2882   | Layout 1 | `bb8c152f0859`  |
| 2872   | Layout 1 | `bb8c152f0859`  |
| 2863   | Layout 1 | `bb8c152f0859`  |
| 2855   | Layout 1 | `bb8c152f0859`  |
| 2849   | Layout 1 | `bb8c152f0859`  |
| 2844   | Layout 1 | `bb8c152f0859`  |
| 2834   | Layout 1 | `bb8c152f0859`  |
| 2825   | Layout 1 | `bb8c152f0859`  |
| 2819   | Layout 1 | `bb8c152f0859`  |
| 2811   | Layout 1 | `bb8c152f0859`  |
| 2803   | Layout 1 | `bb8c152f0859`  |
| 2794   | Layout 1 | `bb8c152f0859`  |
| 2783   | Layout 1 | `bb8c152f0859`  |
| 2774   | Layout 1 | `bb8c152f0859`  |
| 2765   | Layout 1 | `bb8c152f0859`  |
| 2756   | Layout 1 | `bb8c152f0859`  |
| 2750   | Layout 1 | `bb8c152f0859`  |
| 2743   | Layout 1 | `bb8c152f0859`  |
| 2736   | Layout 1 | `bb8c152f0859`  |
| 2726   | Layout 1 | `bb8c152f0859`  |
| 2717   | Layout 1 | `bb8c152f0859`  |
| 2709   | Layout 1 | `bb8c152f0859`  |
| 2703   | Layout 1 | `bb8c152f0859`  |
| 2695   | Layout 1 | `bb8c152f0859`  |
| 2684   | Layout 1 | `bb8c152f0859`  |
| 2672   | Layout 1 | `bb8c152f0859`  |
| 2665   | Layout 1 | `bb8c152f0859`  |
| 2657   | Layout 1 | `bb8c152f0859`  |
| 2649   | Layout 1 | `bb8c152f0859`  |
| 2644   | Layout 1 | `bb8c152f0859`  |
| 2637   | Layout 1 | `bb8c152f0859`  |
| 2629   | Layout 1 | `bb8c152f0859`  |
| 2619   | Layout 1 | `bb8c152f0859`  |
| 2612   | Layout 1 | `bb8c152f0859`  |
| 2606   | Layout 1 | `bb8c152f0859`  |
| 2602   | Layout 1 | `bb8c152f0859`  |
| 2601   | Layout 1 | `bb8c152f0859`  |
| 2592   | Layout 1 | `bb8c152f0859`  |
| 2583   | Layout 1 | `bb8c152f0859`  |
| 2575   | Layout 1 | `bb8c152f0859`  |
| 2567   | Layout 1 | `bb8c152f0859`  |
| 2560   | Layout 1 | `bb8c152f0859`  |
| 2553   | Layout 1 | `bb8c152f0859`  |
| 2545   | Layout 1 | `bb8c152f0859`  |
| 2538   | Layout 1 | `bb8c152f0859`  |
| 2529   | Layout 1 | `bb8c152f0859`  |
| 2519   | Layout 1 | `bb8c152f0859`  |
| 2513   | Layout 1 | `bb8c152f0859`  |
| 2510   | Layout 1 | `bb8c152f0859`  |
| 2507   | Layout 1 | `bb8c152f0859`  |
| 2503   | Layout 1 | `bb8c152f0859`  |
| 2498   | Layout 1 | `bb8c152f0859`  |
| 2492   | Layout 1 | `bb8c152f0859`  |
| 2487   | Layout 1 | `bb8c152f0859`  |
| 2480   | Layout 1 | `bb8c152f0859`  |
| 2474   | Layout 1 | `bb8c152f0859`  |
| 2468   | Layout 1 | `bb8c152f0859`  |
| 2460   | Layout 1 | `bb8c152f0859`  |
| 2453   | Layout 1 | `bb8c152f0859`  |
| 2444   | Layout 1 | `bb8c152f0859`  |
| 2438   | Layout 1 | `bb8c152f0859`  |
| 2434   | Layout 1 | `bb8c152f0859`  |
| 2429   | Layout 1 | `bb8c152f0859`  |
| 2421   | Layout 1 | `bb8c152f0859`  |
| 2414   | Layout 1 | `bb8c152f0859`  |
| 2407   | Layout 1 | `bb8c152f0859`  |
| 2401   | Layout 1 | `bb8c152f0859`  |
| 2397   | Layout 1 | `bb8c152f0859`  |
| 2393   | Layout 1 | `bb8c152f0859`  |
| 2384   | Layout 1 | `bb8c152f0859`  |
| 2378   | Layout 1 | `bb8c152f0859`  |
| 2372   | Layout 1 | `bb8c152f0859`  |
| 2358   | Layout 1 | `bb8c152f0859`  |
| 2352   | Layout 1 | `bb8c152f0859`  |
| 2347   | Layout 1 | `bb8c152f0859`  |
| 2343   | Layout 1 | `bb8c152f0859`  |
| 2335   | Layout 1 | `bb8c152f0859`  |
| 2327   | Layout 1 | `bb8c152f0859`  |
| 2324   | Layout 1 | `bb8c152f0859`  |
| 2319   | Layout 1 | `bb8c152f0859`  |
| 2313   | Layout 1 | `bb8c152f0859`  |
| 2308   | Layout 1 | `bb8c152f0859`  |
| 2302   | Layout 1 | `bb8c152f0859`  |
| 2295   | Layout 1 | `bb8c152f0859`  |
| 2290   | Layout 1 | `bb8c152f0859`  |
| 2284   | Layout 1 | `bb8c152f0859`  |
| 2276   | Layout 1 | `bb8c152f0859`  |
| 2269   | Layout 1 | `bb8c152f0859`  |
| 2259   | Layout 1 | `bb8c152f0859`  |
| 2250   | Layout 1 | `bb8c152f0859`  |
| 2243   | Layout 1 | `bb8c152f0859`  |
| 2235   | Layout 1 | `bb8c152f0859`  |
| 2229   | Layout 1 | `bb8c152f0859`  |
| 2224   | Layout 1 | `bb8c152f0859`  |
| 2218   | Layout 1 | `bb8c152f0859`  |
| 2215   | Layout 1 | `bb8c152f0859`  |
| 2207   | Layout 1 | `bb8c152f0859`  |
| 2203   | Layout 1 | `bb8c152f0859`  |
| 2196   | Layout 1 | `bb8c152f0859`  |
| 2192   | Layout 1 | `bb8c152f0859`  |
| 2189   | Layout 1 | `bb8c152f0859`  |
| 2183   | Layout 1 | `bb8c152f0859`  |
| 2179   | Layout 1 | `bb8c152f0859`  |
| 2171   | Layout 1 | `bb8c152f0859`  |
| 2163   | Layout 1 | `bb8c152f0859`  |
| 2156   | Layout 1 | `bb8c152f0859`  |
| 2151   | Layout 1 | `bb8c152f0859`  |
| 2147   | Layout 1 | `bb8c152f0859`  |
| 2142   | Layout 1 | `bb8c152f0859`  |
| 2138   | Layout 1 | `bb8c152f0859`  |
| 2134   | Layout 1 | `bb8c152f0859`  |
| 2130   | Layout 1 | `bb8c152f0859`  |
| 2122   | Layout 1 | `bb8c152f0859`  |
| 2107   | Layout 1 | `bb8c152f0859`  |
| 2098   | Layout 1 | `bb8c152f0859`  |
| 2089   | Layout 1 | `bb8c152f0859`  |
| 2081   | Layout 1 | `bb8c152f0859`  |
| 2073   | Layout 1 | `bb8c152f0859`  |
| 2067   | Layout 1 | `bb8c152f0859`  |
| 2063   | Layout 1 | `bb8c152f0859`  |
| 2059   | Layout 1 | `bb8c152f0859`  |
| 2052   | Layout 1 | `bb8c152f0859`  |
| 2044   | Layout 1 | `bb8c152f0859`  |
| 2039   | Layout 1 | `bb8c152f0859`  |
| 2032   | Layout 1 | `bb8c152f0859`  |
| 2025   | Layout 1 | `bb8c152f0859`  |
| 2011   | Layout 1 | `bb8c152f0859`  |
| 2005   | Layout 1 | `bb8c152f0859`  |
| 2000   | Layout 1 | `bb8c152f0859`  |
| 1996   | Layout 1 | `bb8c152f0859`  |
| 1991   | Layout 1 | `bb8c152f0859`  |
| 1985   | Layout 1 | `bb8c152f0859`  |
| 1980   | Layout 1 | `bb8c152f0859`  |
| 1969   | Layout 1 | `bb8c152f0859`  |
| 1964   | Layout 1 | `bb8c152f0859`  |
| 1958   | Layout 1 | `bb8c152f0859`  |
| 1950   | Layout 1 | `bb8c152f0859`  |
| 1945   | Layout 1 | `bb8c152f0859`  |
| 1937   | Layout 1 | `bb8c152f0859`  |
| 1933   | Layout 1 | `bb8c152f0859`  |
| 1927   | Layout 1 | `bb8c152f0859`  |
| 1921   | Layout 1 | `bb8c152f0859`  |
| 1914   | Layout 1 | `bb8c152f0859`  |
| 1908   | Layout 1 | `bb8c152f0859`  |
| 1897   | Layout 1 | `bb8c152f0859`  |
| 1892   | Layout 1 | `bb8c152f0859`  |
| 1886   | Layout 1 | `bb8c152f0859`  |
| 1881   | Layout 1 | `bb8c152f0859`  |
| 1871   | Layout 1 | `bb8c152f0859`  |
| 1866   | Layout 1 | `bb8c152f0859`  |
| 1862   | Layout 1 | `bb8c152f0859`  |
| 1854   | Layout 1 | `bb8c152f0859`  |
| 1846   | Layout 1 | `bb8c152f0859`  |
| 1838   | Layout 1 | `bb8c152f0859`  |
| 1832   | Layout 1 | `bb8c152f0859`  |
| 1826   | Layout 1 | `bb8c152f0859`  |
| 1822   | Layout 1 | `bb8c152f0859`  |
| 1818   | Layout 1 | `bb8c152f0859`  |
| 1804   | Layout 1 | `bb8c152f0859`  |
| 1794   | Layout 1 | `bb8c152f0859`  |
| 1790   | Layout 1 | `bb8c152f0859`  |
| 1784   | Layout 1 | `bb8c152f0859`  |
| 1774   | Layout 1 | `bb8c152f0859`  |
| 1771   | Layout 1 | `bb8c152f0859`  |
| 1762   | Layout 1 | `bb8c152f0859`  |
| 1759   | Layout 1 | `bb8c152f0859`  |
| 1754   | Layout 1 | `bb8c152f0859`  |
| 1749   | Layout 1 | `bb8c152f0859`  |
| 1743   | Layout 1 | `bb8c152f0859`  |
| 1737   | Layout 1 | `bb8c152f0859`  |
| 1731   | Layout 1 | `bb8c152f0859`  |
| 1725   | Layout 1 | `bb8c152f0859`  |
| 1717   | Layout 1 | `bb8c152f0859`  |
| 1710   | Layout 1 | `bb8c152f0859`  |
| 1704   | Layout 1 | `bb8c152f0859`  |
| 1698   | Layout 1 | `bb8c152f0859`  |
| 1690   | Layout 1 | `bb8c152f0859`  |
| 1685   | Layout 1 | `bb8c152f0859`  |
| 1680   | Layout 1 | `bb8c152f0859`  |
| 1674   | Layout 1 | `bb8c152f0859`  |
| 1668   | Layout 1 | `bb8c152f0859`  |
| 1659   | Layout 1 | `bb8c152f0859`  |
| 1649   | Layout 1 | `bb8c152f0859`  |
| 1642   | Layout 1 | `bb8c152f0859`  |
| 1636   | Layout 1 | `bb8c152f0859`  |
| 1628   | Layout 1 | `bb8c152f0859`  |
| 1622   | Layout 1 | `bb8c152f0859`  |
| 1614   | Layout 1 | `bb8c152f0859`  |
| 1608   | Layout 1 | `bb8c152f0859`  |
| 1602   | Layout 1 | `bb8c152f0859`  |
| 1598   | Layout 1 | `bb8c152f0859`  |
| 1594   | Layout 1 | `bb8c152f0859`  |
| 1590   | Layout 1 | `bb8c152f0859`  |
| 1587   | Layout 1 | `bb8c152f0859`  |
| 1584   | Layout 1 | `bb8c152f0859`  |
| 1579   | Layout 1 | `bb8c152f0859`  |
| 1572   | Layout 1 | `bb8c152f0859`  |
| 1565   | Layout 1 | `bb8c152f0859`  |
| 1559   | Layout 1 | `bb8c152f0859`  |
| 1554   | Layout 1 | `bb8c152f0859`  |
| 1547   | Layout 1 | `bb8c152f0859`  |
| 1537   | Layout 1 | `bb8c152f0859`  |
| 1529   | Layout 1 | `bb8c152f0859`  |
| 1524   | Layout 1 | `bb8c152f0859`  |
| 1519   | Layout 1 | `bb8c152f0859`  |
| 1509   | Layout 1 | `bb8c152f0859`  |
| 1506   | Layout 1 | `bb8c152f0859`  |
| 1504   | Layout 1 | `bb8c152f0859`  |
| 1500   | Layout 1 | `bb8c152f0859`  |
| 1493   | Layout 1 | `bb8c152f0859`  |
| 1489   | Layout 1 | `bb8c152f0859`  |
| 1485   | Layout 1 | `bb8c152f0859`  |
| 1481   | Layout 1 | `bb8c152f0859`  |
| 1474   | Layout 1 | `bb8c152f0859`  |
| 1466   | Layout 1 | `bb8c152f0859`  |
| 1462   | Layout 1 | `bb8c152f0859`  |
| 1459   | Layout 1 | `bb8c152f0859`  |
| 1453   | Layout 1 | `bb8c152f0859`  |
| 1450   | Layout 1 | `bb8c152f0859`  |
| 1445   | Layout 1 | `bb8c152f0859`  |
| 1439   | Layout 1 | `bb8c152f0859`  |
| 1433   | Layout 1 | `bb8c152f0859`  |
| 1430   | Layout 1 | `bb8c152f0859`  |
| 1426   | Layout 1 | `bb8c152f0859`  |
| 1421   | Layout 1 | `bb8c152f0859`  |
| 1417   | Layout 1 | `bb8c152f0859`  |
| 1416   | Layout 1 | `bb8c152f0859`  |
| 1409   | Layout 1 | `bb8c152f0859`  |
| 1405   | Layout 1 | `bb8c152f0859`  |
| 1401   | Layout 1 | `bb8c152f0859`  |
| 1396   | Layout 1 | `bb8c152f0859`  |
| 1391   | Layout 1 | `bb8c152f0859`  |
| 1390   | Layout 1 | `bb8c152f0859`  |
| 1386   | Layout 1 | `bb8c152f0859`  |
| 1381   | Layout 1 | `bb8c152f0859`  |
| 1379   | Layout 1 | `bb8c152f0859`  |
| 1372   | Layout 1 | `bb8c152f0859`  |
| 1366   | Layout 1 | `bb8c152f0859`  |
| 1364   | Layout 1 | `bb8c152f0859`  |
| 1363   | Layout 1 | `bb8c152f0859`  |
| 1360   | Layout 1 | `bb8c152f0859`  |
| 1358   | Layout 1 | `bb8c152f0859`  |
| 1355   | Layout 1 | `bb8c152f0859`  |
| 1351   | Layout 1 | `bb8c152f0859`  |
| 1348   | Layout 1 | `bb8c152f0859`  |
| 1346   | Layout 1 | `bb8c152f0859`  |
| 1341   | Layout 1 | `bb8c152f0859`  |
| 1340   | Layout 1 | `bb8c152f0859`  |
| 1338   | Layout 1 | `bb8c152f0859`  |
| 1335   | Layout 1 | `bb8c152f0859`  |
| 1333   | Layout 1 | `bb8c152f0859`  |
| 1329   | Layout 1 | `bb8c152f0859`  |
| 1327   | No file  | `bb8c152f0859`  |
| 1324   | No file  | `bb8c152f0859`  |
| 1321   | No file  | `bb8c152f0859`  |
| 1319   | No file  | `bb8c152f0859`  |
| 1318   | No file  | `bb8c152f0859`  |
| 1316   | No file  | `bb8c152f0859`  |
| 1313   | No file  | `bb8c152f0859`  |
| 1311   | Layout 1 | `bb8c152f0859`  |
| 1309   | Layout 1 | `bb8c152f0859`  |
| 1304   | Layout 1 | `bb8c152f0859`  |
| 1292   | Layout 1 | `bb8c152f0859`  |
| 1286   | Layout 1 | `bb8c152f0859`  |
| 1280   | Layout 1 | `bb8c152f0859`  |
| 1276   | Layout 1 | `bb8c152f0859`  |
| 1267   | No file  | `bb8c152f0859`  |
| 1261   | No file  | `bb8c152f0859`  |
| 1256   | No file  | `bb8c152f0859`  |
| 1250   | No file  | `bb8c152f0859`  |
| 1246   | No file  | `bb8c152f0859`  |
| 1239   | No file  | `bb8c152f0859`  |
| 1230   | No file  | `bb8c152f0859`  |
| 1226   | No file  | `bb8c152f0859`  |
| 1220   | No file  | `bb8c152f0859`  |
| 1217   | No file  | `bb8c152f0859`  |
| 1211   | No file  | `bb8c152f0859`  |
| 1210   | No file  | `bb8c152f0859`  |
| 1208   | No file  | `bb8c152f0859`  |
| 1203   | No file  | `bb8c152f0859`  |
| 1197   | No file  | `bb8c152f0859`  |
| 1194   | No file  | `bb8c152f0859`  |
| 1192   | No file  | `bb8c152f0859`  |
| 1187   | No file  | `bb8c152f0859`  |
| 1183   | No file  | `bb8c152f0859`  |
| 1177   | No file  | `bb8c152f0859`  |
| 1173   | No file  | `bb8c152f0859`  |
| 1167   | No file  | `bb8c152f0859`  |
| 1164   | No file  | `bb8c152f0859`  |
| 1156   | No file  | `bb8c152f0859`  |
| 1149   | No file  | `bb8c152f0859`  |
| 1144   | No file  | `bb8c152f0859`  |
| 1137   | No file  | `bb8c152f0859`  |
| 1132   | No file  | `bb8c152f0859`  |
| 1127   | No file  | `bb8c152f0859`  |
| 1122   | No file  | `bb8c152f0859`  |
| 1118   | No file  | `bb8c152f0859`  |
| 1114   | No file  | `bb8c152f0859`  |
| 1109   | No file  | `bb8c152f0859`  |
| 1102   | No file  | `bb8c152f0859`  |
| 1096   | No file  | `bb8c152f0859`  |
| 1088   | No file  | `bb8c152f0859`  |
| 1081   | No file  | `bb8c152f0859`  |
| 1076   | No file  | `bb8c152f0859`  |
| 1069   | No file  | `bb8c152f0859`  |
| 1064   | No file  | `bb8c152f0859`  |
| 1058   | No file  | `bb8c152f0859`  |
| 1051   | No file  | `bb8c152f0859`  |
| 1044   | No file  | `bb8c152f0859`  |
| 1036   | No file  | `bb8c152f0859`  |
| 1026   | No file  | `bb8c152f0859`  |
| 1016   | No file  | `bb8c152f0859`  |
| 1009   | No file  | `bb8c152f0859`  |
| 1005   | No file  | `bb8c152f0859`  |
| 1000   | No file  | `bb8c152f0859`  |
| 998    | No file  | `bb8c152f0859`  |
| 990    | No file  | `bb8c152f0859`  |
| 979    | No file  | `bb8c152f0859`  |
| 972    | No file  | `bb8c152f0859`  |
| 963    | No file  | `bb8c152f0859`  |
| 955    | No file  | `bb8c152f0859`  |
| 946    | No file  | `bb8c152f0859`  |
| 938    | No file  | `bb8c152f0859`  |
| 927    | No file  | `bb8c152f0859`  |
| 911    | No file  | `bb8c152f0859`  |
| 904    | No file  | `bb8c152f0859`  |
| 899    | No file  | `bb8c152f0859`  |
| 894    | No file  | `bb8c152f0859`  |
| 885    | No file  | `bb8c152f0859`  |
| 879    | No file  | `bb8c152f0859`  |
| 872    | No file  | `bb8c152f0859`  |
| 864    | No file  | `bb8c152f0859`  |
| 855    | No file  | `bb8c152f0859`  |
| 853    | No file  | `bb8c152f0859`  |
| 845    | No file  | `bb8c152f0859`  |
| 837    | No file  | `bb8c152f0859`  |
| 829    | No file  | `bb8c152f0859`  |
| 822    | No file  | `bb8c152f0859`  |
| 814    | No file  | `bb8c152f0859`  |
| 805    | No file  | `bb8c152f0859`  |
| 794    | No file  | `bb8c152f0859`  |
| 787    | No file  | `bb8c152f0859`  |
| 780    | No file  | `bb8c152f0859`  |
| 771    | No file  | `bb8c152f0859`  |
| 760    | No file  | `bb8c152f0859`  |
| 748    | No file  | `bb8c152f0859`  |
| 741    | No file  | `bb8c152f0859`  |
| 736    | No file  | `bb8c152f0859`  |
| 731    | No file  | `bb8c152f0859`  |
| 723    | No file  | `bb8c152f0859`  |
| 711    | No file  | `bb8c152f0859`  |
| 707    | No file  | `bb8c152f0859`  |
| 697    | No file  | `bb8c152f0859`  |
| 689    | No file  | `bb8c152f0859`  |
| 683    | No file  | `bb8c152f0859`  |
| 678    | No file  | `bb8c152f0859`  |
| 670    | No file  | `bb8c152f0859`  |
| 661    | No file  | `bb8c152f0859`  |
| 656    | No file  | `bb8c152f0859`  |
| 652    | No file  | `bb8c152f0859`  |
| 643    | No file  | `bb8c152f0859`  |
| 637    | No file  | `bb8c152f0859`  |
| 630    | No file  | `bb8c152f0859`  |
| 627    | No file  | `bb8c152f0859`  |
| 621    | No file  | `bb8c152f0859`  |
| 617    | No file  | `bb8c152f0859`  |
| 615    | No file  | `bb8c152f0859`  |
| 606    | No file  | `bb8c152f0859`  |
| 599    | No file  | `bb8c152f0859`  |
| 592    | No file  | `bb8c152f0859`  |
| 586    | No file  | `bb8c152f0859`  |
| 577    | No file  | `bb8c152f0859`  |
| 569    | No file  | `bb8c152f0859`  |
| 561    | No file  | `bb8c152f0859`  |
| 554    | No file  | `bb8c152f0859`  |
| 542    | No file  | `bb8c152f0859`  |
| 532    | No file  | `bb8c152f0859`  |
| 531    | No file  | `bb8c152f0859`  |
| 526    | No file  | `bb8c152f0859`  |
| 521    | No file  | `bb8c152f0859`  |
| 517    | No file  | `bb8c152f0859`  |
| 510    | No file  | `bb8c152f0859`  |
| 508    | No file  | `bb8c152f0859`  |
| 504    | No file  | `bb8c152f0859`  |
| 497    | No file  | `bb8c152f0859`  |
| 491    | No file  | `bb8c152f0859`  |
| 485    | No file  | `bb8c152f0859`  |
| 478    | No file  | `bb8c152f0859`  |
| 472    | No file  | `bb8c152f0859`  |
| 466    | No file  | `bb8c152f0859`  |
| 457    | No file  | `bb8c152f0859`  |
| 452    | No file  | `bb8c152f0859`  |
| 449    | No file  | `bb8c152f0859`  |
| 435    | No file  | `bb8c152f0859`  |

<!-- versions:end -->

## Companion Files

None. The handler reads the keys in file order and does not need
`itemtradeoffset.dbss` (see below). Names and titles come from LOC type `6`
(`str_id4` `0` and `1`), else the Korean `characterstatic.dbss` ones
(`_common/character.py`).

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_id`, a character key, to a u32.

### File Layout

A bare table: no `PABR` magic and no string table. The file is exactly
`4 + 4 * count` bytes.

| Offset  | Type       | Field | Notes                                        |
| ------- | ---------- | ----- | -------------------------------------------- |
| `+0x00` | u32        | count | Number of keys; `126` on client 3464         |
| `+0x04` | Row[count] | keys  | Character keys, unique, not sorted; see Row  |

### Row (4 bytes)

| Offset  | Type | Field        | Notes                                      |
| ------- | ---- | ------------ | ------------------------------------------ |
| `+0x00` | u32  | character_id | Character key, LOC type `6`                |

### `itemtradeoffset.dbss`

The bare index layout of `petexpoffset.dbss` with a u32 key, read by
`parse_bare_offset_rows()` in `_common/pabr_offset.py`.

| Offset  | Type             | Field | Notes                                 |
| ------- | ---------------- | ----- | ------------------------------------- |
| `+0x00` | u32              | count | Equals the `itemtrade.dbss` count     |
| `+0x04` | Index Row[count] | rows  | No trailer; see Index Row             |

### Index Row (12 bytes)

| Offset  | Type | Field        | Notes                                                    |
| ------- | ---- | ------------ | -------------------------------------------------------- |
| `+0x00` | u32  | character_id | Row key                                                  |
| `+0x04` | u32  | offset       | Start of the key in `itemtrade.dbss` (`4 + 4 * row`)     |
| `+0x08` | u32  | size         | Always `4`, the key itself                               |

The index rows are in neither key nor file order; each points at its own key
in `itemtrade.dbss` (`test_every_offset_row_points_at_its_key`).

## Layout 1

`character_id` is a u16, and the index `size` is `2`.

### Row (2 bytes)

| Offset  | Type | Field        | Notes                                      |
| ------- | ---- | ------------ | ------------------------------------------ |
| `+0x00` | u16  | character_id | |

### Index Row (10 bytes)

| Offset  | Type | Field        | Notes                                                    |
| ------- | ---- | ------------ | -------------------------------------------------------- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Notes

- Titles on client 3464: 57 `<Trade Manager>`, 54 `<Node Management>`, 2
  `<Farm Owner>`, 12 single titles such as `<Acher Trade Manager>`,
  `<Katan Military - Trade Manager>` and `<Trader of Shakatu>`, and one key
  without a title (40075 Fish Dad).
- On client 3464 the file holds every character whose
  `characterfunction.dbss` buttons include Trade (122 keys), plus four more:
  47546 Taeseok, 47563 Gyeonghwan and 47600 Chunsu (`<Trade Manager>`, whose
  LOC type `32` button reads `Trading`) and 40075 Fish Dad.
- [`itemtradegrouptonpc.dbss`](itemtradegrouptonpc_dbss.md) and its offset table hold the same 126 keys on
  client 3464, in a different order.
- No NPC has a character icon in the `CHARACTER_ICON` index, so the table has
  no icon column.
- 40075 Fish Dad has no `characterfunction.dbss` record, no `npcsimply.bss`
  record and no title; `characterstatic.dbss` gives it only the action script
  `getknowledge(19);`. In game it reads as a removed or unused NPC, but in
  `itemtradegrouptonpc.dbss` its key holds 1,501 trade items on client 3464,
  where every other key holds one. I read 40075 as the holder of the default
  trade list; whether every trade NPC uses that list is open in the
  [`itemtradegrouptonpc.dbss`](itemtradegrouptonpc_dbss.md) doc.
