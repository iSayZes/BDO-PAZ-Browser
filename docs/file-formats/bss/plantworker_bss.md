# `plantworker.bss` Format

## Purpose

Worker definition table. The file stores one fixed-size record per worker type/grade, with worker IDs, LOC-backed display names, basic worker stats, upgrade links, and a shared DDS icon path table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes  | Records           | Row bytes |
| ------ | -------------- | ----------------- | ------ | ----------------- | --------- |
| 3      | 3561 and later | `plantworker.bss` | 99,908 | 106 Worker Record | 916       |
| 2      | 2726 to 3537   | `plantworker.bss` | 99,484 | 106 Worker Record | 912       |
| 1      | 805 to 2138    | `plantworker.bss` | 66,794 | 91 Worker Record  | 707       |

| Layout | File              | Known          | Unknown          |
| ------ | ----------------- | -------------- | ---------------- |
| 3      | `plantworker.bss` | 6,204 B (6.2%) | 93,704 B (93.8%) |
| 2      | `plantworker.bss` | 5,780 B (5.8%) | 93,704 B (94.2%) |
| 1      | `plantworker.bss` | 4,823 B (7.2%) | 61,971 B (92.8%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `1552779906f2`  |
| 3537   | Layout 2             | `1552779906f2`  |
| 3483   | Layout 2             | `1552779906f2`  |
| 3482   | Layout 2             | `1552779906f2`  |
| 3474   | Layout 2             | `1552779906f2`  |
| 3473   | Layout 2             | `1552779906f2`  |
| 3464   | Layout 2             | `1552779906f2`  |
| 3458   | Layout 2             | `1552779906f2`  |
| 3454   | Layout 2             | `1552779906f2`  |
| 3444   | Layout 2             | `1552779906f2`  |
| 3435   | Layout 2             | `1552779906f2`  |
| 3426   | Layout 2             | `1552779906f2`  |
| 3418   | Layout 2             | `1552779906f2`  |
| 3412   | Layout 2             | `1552779906f2`  |
| 3402   | Layout 2             | `1552779906f2`  |
| 3396   | Layout 2             | `1552779906f2`  |
| 3387   | Layout 2             | `1552779906f2`  |
| 3381   | Layout 2             | `1552779906f2`  |
| 3373   | Layout 2             | `1552779906f2`  |
| 3364   | Layout 2             | `1552779906f2`  |
| 3356   | Layout 2             | `1552779906f2`  |
| 3349   | Layout 2             | `1552779906f2`  |
| 3342   | Layout 2             | `1552779906f2`  |
| 3335   | Layout 2             | `1552779906f2`  |
| 3326   | Layout 2             | `1552779906f2`  |
| 3321   | Layout 2             | `1552779906f2`  |
| 3314   | Layout 2             | `1552779906f2`  |
| 3303   | Layout 2             | `1552779906f2`  |
| 3302   | Layout 2             | `1552779906f2`  |
| 3293   | Layout 2             | `1552779906f2`  |
| 3283   | Layout 2             | `1552779906f2`  |
| 3275   | Layout 2             | `1552779906f2`  |
| 3267   | Layout 2             | `1552779906f2`  |
| 3258   | Layout 2             | `1552779906f2`  |
| 3251   | Layout 2             | `1552779906f2`  |
| 3242   | Layout 2             | `1552779906f2`  |
| 3235   | Layout 2             | `1552779906f2`  |
| 3229   | Layout 2             | `1552779906f2`  |
| 3212   | Layout 2             | `1552779906f2`  |
| 3203   | Layout 2             | `1552779906f2`  |
| 3193   | Layout 2             | `1552779906f2`  |
| 3186   | Layout 2             | `1552779906f2`  |
| 3177   | Layout 2             | `1552779906f2`  |
| 3169   | Layout 2             | `1552779906f2`  |
| 3158   | Layout 2             | `1552779906f2`  |
| 3151   | Layout 2             | `1552779906f2`  |
| 3144   | Layout 2             | `1552779906f2`  |
| 3133   | Layout 2             | `1552779906f2`  |
| 3125   | Layout 2             | `1552779906f2`  |
| 3118   | Layout 2             | `1552779906f2`  |
| 3111   | Layout 2             | `1552779906f2`  |
| 3103   | Layout 2             | `1552779906f2`  |
| 3095   | Layout 2             | `1552779906f2`  |
| 3086   | Layout 2             | `1552779906f2`  |
| 3072   | Layout 2             | `1552779906f2`  |
| 3062   | Layout 2             | `1552779906f2`  |
| 3052   | Layout 2             | `1552779906f2`  |
| 3045   | Layout 2             | `1552779906f2`  |
| 3037   | Layout 2             | `1552779906f2`  |
| 3030   | Layout 2             | `1552779906f2`  |
| 3021   | Layout 2             | `1552779906f2`  |
| 3012   | Layout 2             | `1552779906f2`  |
| 3002   | Layout 2             | `1552779906f2`  |
| 2995   | Layout 2             | `1552779906f2`  |
| 2987   | Layout 2             | `1552779906f2`  |
| 2978   | Layout 2             | `1552779906f2`  |
| 2970   | Layout 2             | `1552779906f2`  |
| 2959   | Layout 2             | `1552779906f2`  |
| 2951   | Layout 2             | `1552779906f2`  |
| 2942   | Layout 2             | `1552779906f2`  |
| 2935   | Layout 2             | `1552779906f2`  |
| 2932   | Layout 2             | `1552779906f2`  |
| 2923   | Layout 2             | `1552779906f2`  |
| 2919   | Layout 2             | `1552779906f2`  |
| 2907   | Layout 2             | `1552779906f2`  |
| 2900   | Layout 2             | `1552779906f2`  |
| 2891   | Layout 2             | `1552779906f2`  |
| 2882   | Layout 2             | `1552779906f2`  |
| 2872   | Layout 2             | `1552779906f2`  |
| 2863   | Layout 2             | `1552779906f2`  |
| 2855   | Layout 2             | `1552779906f2`  |
| 2849   | Layout 2             | `1552779906f2`  |
| 2844   | Layout 2             | `1552779906f2`  |
| 2834   | Layout 2             | `1552779906f2`  |
| 2825   | Layout 2             | `1552779906f2`  |
| 2819   | Layout 2             | `1552779906f2`  |
| 2811   | Layout 2             | `1552779906f2`  |
| 2803   | Layout 2             | `1552779906f2`  |
| 2794   | Layout 2             | `1552779906f2`  |
| 2783   | Layout 2             | `1552779906f2`  |
| 2774   | Layout 2             | `1552779906f2`  |
| 2765   | Layout 2             | `1552779906f2`  |
| 2756   | Layout 2             | `1552779906f2`  |
| 2750   | Layout 2             | `1552779906f2`  |
| 2743   | Layout 2             | `1552779906f2`  |
| 2736   | Layout 2             | `1552779906f2`  |
| 2726   | Layout 2             | `1552779906f2`  |
| 2717   | No documented layout | `1552779906f2`  |
| 2709   | No documented layout | `1552779906f2`  |
| 2703   | No documented layout | `1552779906f2`  |
| 2695   | No documented layout | `1552779906f2`  |
| 2684   | No documented layout | `1552779906f2`  |
| 2672   | No documented layout | `1552779906f2`  |
| 2665   | No documented layout | `1552779906f2`  |
| 2657   | No documented layout | `1552779906f2`  |
| 2649   | No documented layout | `1552779906f2`  |
| 2644   | No documented layout | `1552779906f2`  |
| 2637   | No documented layout | `1552779906f2`  |
| 2629   | No documented layout | `1552779906f2`  |
| 2619   | No documented layout | `1552779906f2`  |
| 2612   | No documented layout | `1552779906f2`  |
| 2606   | No documented layout | `1552779906f2`  |
| 2602   | No documented layout | `1552779906f2`  |
| 2601   | No documented layout | `1552779906f2`  |
| 2592   | No documented layout | `1552779906f2`  |
| 2583   | No documented layout | `1552779906f2`  |
| 2575   | No documented layout | `1552779906f2`  |
| 2567   | No documented layout | `1552779906f2`  |
| 2560   | No documented layout | `1552779906f2`  |
| 2553   | No documented layout | `1552779906f2`  |
| 2545   | No documented layout | `1552779906f2`  |
| 2538   | No documented layout | `1552779906f2`  |
| 2529   | No documented layout | `1552779906f2`  |
| 2519   | No documented layout | `1552779906f2`  |
| 2513   | No documented layout | `1552779906f2`  |
| 2510   | No documented layout | `1552779906f2`  |
| 2507   | No documented layout | `1552779906f2`  |
| 2503   | No documented layout | `1552779906f2`  |
| 2498   | No documented layout | `1552779906f2`  |
| 2492   | No documented layout | `1552779906f2`  |
| 2487   | No documented layout | `1552779906f2`  |
| 2480   | No documented layout | `1552779906f2`  |
| 2474   | No documented layout | `1552779906f2`  |
| 2468   | No documented layout | `1552779906f2`  |
| 2460   | No documented layout | `1552779906f2`  |
| 2453   | No documented layout | `1552779906f2`  |
| 2444   | No documented layout | `1552779906f2`  |
| 2438   | No documented layout | `1552779906f2`  |
| 2434   | No documented layout | `1552779906f2`  |
| 2429   | No documented layout | `1552779906f2`  |
| 2421   | No documented layout | `1552779906f2`  |
| 2414   | No documented layout | `1552779906f2`  |
| 2407   | No documented layout | `1552779906f2`  |
| 2401   | No documented layout | `1552779906f2`  |
| 2397   | No documented layout | `1552779906f2`  |
| 2393   | No documented layout | `1552779906f2`  |
| 2384   | No documented layout | `1552779906f2`  |
| 2378   | No documented layout | `1552779906f2`  |
| 2372   | No documented layout | `1552779906f2`  |
| 2358   | No documented layout | `1552779906f2`  |
| 2352   | No documented layout | `1552779906f2`  |
| 2347   | No documented layout | `1552779906f2`  |
| 2343   | No documented layout | `1552779906f2`  |
| 2335   | No documented layout | `1552779906f2`  |
| 2327   | No documented layout | `1552779906f2`  |
| 2324   | No documented layout | `1552779906f2`  |
| 2319   | No documented layout | `1552779906f2`  |
| 2313   | No documented layout | `1552779906f2`  |
| 2308   | No documented layout | `1552779906f2`  |
| 2302   | No documented layout | `1552779906f2`  |
| 2295   | No documented layout | `1552779906f2`  |
| 2290   | No documented layout | `1552779906f2`  |
| 2284   | No documented layout | `1552779906f2`  |
| 2276   | No documented layout | `1552779906f2`  |
| 2269   | No documented layout | `1552779906f2`  |
| 2259   | No documented layout | `1552779906f2`  |
| 2250   | No documented layout | `1552779906f2`  |
| 2243   | No documented layout | `1552779906f2`  |
| 2235   | No documented layout | `1552779906f2`  |
| 2229   | No documented layout | `1552779906f2`  |
| 2224   | No documented layout | `1552779906f2`  |
| 2218   | No documented layout | `1552779906f2`  |
| 2215   | No documented layout | `1552779906f2`  |
| 2207   | No documented layout | `1552779906f2`  |
| 2203   | No documented layout | `1552779906f2`  |
| 2196   | No documented layout | `1552779906f2`  |
| 2192   | No documented layout | `1552779906f2`  |
| 2189   | No documented layout | `1552779906f2`  |
| 2183   | No documented layout | `1552779906f2`  |
| 2179   | No documented layout | `1552779906f2`  |
| 2171   | No documented layout | `1552779906f2`  |
| 2163   | No documented layout | `1552779906f2`  |
| 2156   | No documented layout | `1552779906f2`  |
| 2151   | No documented layout | `1552779906f2`  |
| 2147   | No documented layout | `1552779906f2`  |
| 2142   | No documented layout | `1552779906f2`  |
| 2138   | Layout 1             | `1552779906f2`  |
| 2134   | Layout 1             | `1552779906f2`  |
| 2130   | Layout 1             | `1552779906f2`  |
| 2122   | Layout 1             | `1552779906f2`  |
| 2107   | Layout 1             | `1552779906f2`  |
| 2098   | Layout 1             | `1552779906f2`  |
| 2089   | Layout 1             | `1552779906f2`  |
| 2081   | Layout 1             | `1552779906f2`  |
| 2073   | Layout 1             | `1552779906f2`  |
| 2067   | Layout 1             | `1552779906f2`  |
| 2063   | Layout 1             | `1552779906f2`  |
| 2059   | Layout 1             | `1552779906f2`  |
| 2052   | Layout 1             | `1552779906f2`  |
| 2044   | Layout 1             | `1552779906f2`  |
| 2039   | Layout 1             | `1552779906f2`  |
| 2032   | Layout 1             | `1552779906f2`  |
| 2025   | Layout 1             | `1552779906f2`  |
| 2011   | Layout 1             | `1552779906f2`  |
| 2005   | Layout 1             | `1552779906f2`  |
| 2000   | Layout 1             | `1552779906f2`  |
| 1996   | Layout 1             | `1552779906f2`  |
| 1991   | Layout 1             | `1552779906f2`  |
| 1985   | Layout 1             | `1552779906f2`  |
| 1980   | Layout 1             | `1552779906f2`  |
| 1969   | Layout 1             | `1552779906f2`  |
| 1964   | Layout 1             | `1552779906f2`  |
| 1958   | Layout 1             | `1552779906f2`  |
| 1950   | Layout 1             | `1552779906f2`  |
| 1945   | Layout 1             | `1552779906f2`  |
| 1937   | Layout 1             | `1552779906f2`  |
| 1933   | Layout 1             | `1552779906f2`  |
| 1927   | Layout 1             | `1552779906f2`  |
| 1921   | Layout 1             | `1552779906f2`  |
| 1914   | Layout 1             | `1552779906f2`  |
| 1908   | Layout 1             | `1552779906f2`  |
| 1897   | Layout 1             | `1552779906f2`  |
| 1892   | Layout 1             | `1552779906f2`  |
| 1886   | Layout 1             | `1552779906f2`  |
| 1881   | Layout 1             | `1552779906f2`  |
| 1871   | Layout 1             | `1552779906f2`  |
| 1866   | Layout 1             | `1552779906f2`  |
| 1862   | Layout 1             | `1552779906f2`  |
| 1854   | Layout 1             | `1552779906f2`  |
| 1846   | Layout 1             | `1552779906f2`  |
| 1838   | Layout 1             | `1552779906f2`  |
| 1832   | Layout 1             | `1552779906f2`  |
| 1826   | Layout 1             | `1552779906f2`  |
| 1822   | Layout 1             | `1552779906f2`  |
| 1818   | Layout 1             | `1552779906f2`  |
| 1804   | Layout 1             | `1552779906f2`  |
| 1794   | Layout 1             | `1552779906f2`  |
| 1790   | Layout 1             | `1552779906f2`  |
| 1784   | Layout 1             | `1552779906f2`  |
| 1774   | Layout 1             | `1552779906f2`  |
| 1771   | Layout 1             | `1552779906f2`  |
| 1762   | Layout 1             | `1552779906f2`  |
| 1759   | Layout 1             | `1552779906f2`  |
| 1754   | Layout 1             | `1552779906f2`  |
| 1749   | Layout 1             | `1552779906f2`  |
| 1743   | Layout 1             | `1552779906f2`  |
| 1737   | Layout 1             | `1552779906f2`  |
| 1731   | Layout 1             | `1552779906f2`  |
| 1725   | Layout 1             | `1552779906f2`  |
| 1717   | Layout 1             | `1552779906f2`  |
| 1710   | Layout 1             | `1552779906f2`  |
| 1704   | Layout 1             | `1552779906f2`  |
| 1698   | Layout 1             | `1552779906f2`  |
| 1690   | Layout 1             | `1552779906f2`  |
| 1685   | Layout 1             | `1552779906f2`  |
| 1680   | Layout 1             | `1552779906f2`  |
| 1674   | Layout 1             | `1552779906f2`  |
| 1668   | Layout 1             | `1552779906f2`  |
| 1659   | Layout 1             | `1552779906f2`  |
| 1649   | Layout 1             | `1552779906f2`  |
| 1642   | Layout 1             | `1552779906f2`  |
| 1636   | Layout 1             | `1552779906f2`  |
| 1628   | Layout 1             | `1552779906f2`  |
| 1622   | Layout 1             | `1552779906f2`  |
| 1614   | Layout 1             | `1552779906f2`  |
| 1608   | Layout 1             | `1552779906f2`  |
| 1602   | Layout 1             | `1552779906f2`  |
| 1598   | Layout 1             | `1552779906f2`  |
| 1594   | Layout 1             | `1552779906f2`  |
| 1590   | Layout 1             | `1552779906f2`  |
| 1587   | Layout 1             | `1552779906f2`  |
| 1584   | Layout 1             | `1552779906f2`  |
| 1579   | Layout 1             | `1552779906f2`  |
| 1572   | Layout 1             | `1552779906f2`  |
| 1565   | Layout 1             | `1552779906f2`  |
| 1559   | Layout 1             | `1552779906f2`  |
| 1554   | Layout 1             | `1552779906f2`  |
| 1547   | Layout 1             | `1552779906f2`  |
| 1537   | Layout 1             | `1552779906f2`  |
| 1529   | Layout 1             | `1552779906f2`  |
| 1524   | Layout 1             | `1552779906f2`  |
| 1519   | Layout 1             | `1552779906f2`  |
| 1509   | Layout 1             | `1552779906f2`  |
| 1506   | Layout 1             | `1552779906f2`  |
| 1504   | Layout 1             | `1552779906f2`  |
| 1500   | Layout 1             | `1552779906f2`  |
| 1493   | Layout 1             | `1552779906f2`  |
| 1489   | Layout 1             | `1552779906f2`  |
| 1485   | Layout 1             | `1552779906f2`  |
| 1481   | Layout 1             | `1552779906f2`  |
| 1474   | Layout 1             | `1552779906f2`  |
| 1466   | Layout 1             | `1552779906f2`  |
| 1462   | Layout 1             | `1552779906f2`  |
| 1459   | Layout 1             | `1552779906f2`  |
| 1453   | Layout 1             | `1552779906f2`  |
| 1450   | Layout 1             | `1552779906f2`  |
| 1445   | Layout 1             | `1552779906f2`  |
| 1439   | Layout 1             | `1552779906f2`  |
| 1433   | Layout 1             | `1552779906f2`  |
| 1430   | Layout 1             | `1552779906f2`  |
| 1426   | Layout 1             | `1552779906f2`  |
| 1421   | Layout 1             | `1552779906f2`  |
| 1417   | Layout 1             | `1552779906f2`  |
| 1416   | Layout 1             | `1552779906f2`  |
| 1409   | Layout 1             | `1552779906f2`  |
| 1405   | Layout 1             | `1552779906f2`  |
| 1401   | Layout 1             | `1552779906f2`  |
| 1396   | Layout 1             | `1552779906f2`  |
| 1391   | Layout 1             | `1552779906f2`  |
| 1390   | Layout 1             | `1552779906f2`  |
| 1386   | Layout 1             | `1552779906f2`  |
| 1381   | Layout 1             | `1552779906f2`  |
| 1379   | Layout 1             | `1552779906f2`  |
| 1372   | Layout 1             | `1552779906f2`  |
| 1366   | Layout 1             | `1552779906f2`  |
| 1364   | Layout 1             | `1552779906f2`  |
| 1363   | Layout 1             | `1552779906f2`  |
| 1360   | Layout 1             | `1552779906f2`  |
| 1358   | Layout 1             | `1552779906f2`  |
| 1355   | Layout 1             | `1552779906f2`  |
| 1351   | Layout 1             | `1552779906f2`  |
| 1348   | Layout 1             | `1552779906f2`  |
| 1346   | Layout 1             | `1552779906f2`  |
| 1341   | Layout 1             | `1552779906f2`  |
| 1340   | Layout 1             | `1552779906f2`  |
| 1338   | Layout 1             | `1552779906f2`  |
| 1335   | Layout 1             | `1552779906f2`  |
| 1333   | Layout 1             | `1552779906f2`  |
| 1329   | Layout 1             | `1552779906f2`  |
| 1327   | Layout 1             | `1552779906f2`  |
| 1324   | Layout 1             | `1552779906f2`  |
| 1321   | Layout 1             | `1552779906f2`  |
| 1319   | Layout 1             | `1552779906f2`  |
| 1318   | Layout 1             | `1552779906f2`  |
| 1316   | Layout 1             | `1552779906f2`  |
| 1313   | Layout 1             | `1552779906f2`  |
| 1311   | Layout 1             | `1552779906f2`  |
| 1309   | Layout 1             | `1552779906f2`  |
| 1304   | Layout 1             | `1552779906f2`  |
| 1292   | Layout 1             | `1552779906f2`  |
| 1286   | Layout 1             | `1552779906f2`  |
| 1280   | Layout 1             | `1552779906f2`  |
| 1276   | Layout 1             | `1552779906f2`  |
| 1267   | Layout 1             | `1552779906f2`  |
| 1261   | Layout 1             | `1552779906f2`  |
| 1256   | Layout 1             | `1552779906f2`  |
| 1250   | Layout 1             | `1552779906f2`  |
| 1246   | Layout 1             | `1552779906f2`  |
| 1239   | Layout 1             | `1552779906f2`  |
| 1230   | Layout 1             | `1552779906f2`  |
| 1226   | Layout 1             | `1552779906f2`  |
| 1220   | Layout 1             | `1552779906f2`  |
| 1217   | Layout 1             | `1552779906f2`  |
| 1211   | Layout 1             | `1552779906f2`  |
| 1210   | Layout 1             | `1552779906f2`  |
| 1208   | Layout 1             | `1552779906f2`  |
| 1203   | Layout 1             | `1552779906f2`  |
| 1197   | Layout 1             | `1552779906f2`  |
| 1194   | Layout 1             | `1552779906f2`  |
| 1192   | Layout 1             | `1552779906f2`  |
| 1187   | Layout 1             | `1552779906f2`  |
| 1183   | Layout 1             | `1552779906f2`  |
| 1177   | Layout 1             | `1552779906f2`  |
| 1173   | Layout 1             | `1552779906f2`  |
| 1167   | Layout 1             | `1552779906f2`  |
| 1164   | Layout 1             | `1552779906f2`  |
| 1156   | Layout 1             | `1552779906f2`  |
| 1149   | Layout 1             | `1552779906f2`  |
| 1144   | Layout 1             | `1552779906f2`  |
| 1137   | Layout 1             | `1552779906f2`  |
| 1132   | Layout 1             | `1552779906f2`  |
| 1127   | Layout 1             | `1552779906f2`  |
| 1122   | Layout 1             | `1552779906f2`  |
| 1118   | Layout 1             | `1552779906f2`  |
| 1114   | Layout 1             | `1552779906f2`  |
| 1109   | Layout 1             | `1552779906f2`  |
| 1102   | Layout 1             | `1552779906f2`  |
| 1096   | Layout 1             | `1552779906f2`  |
| 1088   | Layout 1             | `1552779906f2`  |
| 1081   | Layout 1             | `1552779906f2`  |
| 1076   | Layout 1             | `1552779906f2`  |
| 1069   | Layout 1             | `1552779906f2`  |
| 1064   | Layout 1             | `1552779906f2`  |
| 1058   | Layout 1             | `1552779906f2`  |
| 1051   | Layout 1             | `1552779906f2`  |
| 1044   | Layout 1             | `1552779906f2`  |
| 1036   | Layout 1             | `1552779906f2`  |
| 1026   | Layout 1             | `1552779906f2`  |
| 1016   | Layout 1             | `1552779906f2`  |
| 1009   | Layout 1             | `1552779906f2`  |
| 1005   | Layout 1             | `1552779906f2`  |
| 1000   | Layout 1             | `1552779906f2`  |
| 998    | Layout 1             | `1552779906f2`  |
| 990    | Layout 1             | `1552779906f2`  |
| 979    | Layout 1             | `1552779906f2`  |
| 972    | Layout 1             | `1552779906f2`  |
| 963    | Layout 1             | `1552779906f2`  |
| 955    | Layout 1             | `1552779906f2`  |
| 946    | Layout 1             | `1552779906f2`  |
| 938    | Layout 1             | `1552779906f2`  |
| 927    | Layout 1             | `1552779906f2`  |
| 911    | Layout 1             | `1552779906f2`  |
| 904    | Layout 1             | `1552779906f2`  |
| 899    | Layout 1             | `1552779906f2`  |
| 894    | Layout 1             | `1552779906f2`  |
| 885    | Layout 1             | `1552779906f2`  |
| 879    | Layout 1             | `1552779906f2`  |
| 872    | Layout 1             | `1552779906f2`  |
| 864    | Layout 1             | `1552779906f2`  |
| 855    | Layout 1             | `1552779906f2`  |
| 853    | Layout 1             | `1552779906f2`  |
| 845    | Layout 1             | `1552779906f2`  |
| 837    | Layout 1             | `1552779906f2`  |
| 829    | Layout 1             | `1552779906f2`  |
| 822    | Layout 1             | `1552779906f2`  |
| 814    | Layout 1             | `1552779906f2`  |
| 805    | Layout 1             | `1552779906f2`  |
| 794    | No documented layout | `1552779906f2`  |
| 787    | No documented layout | `1552779906f2`  |
| 780    | No documented layout | `1552779906f2`  |
| 771    | No documented layout | `1552779906f2`  |
| 760    | No documented layout | `1552779906f2`  |
| 748    | No documented layout | `1552779906f2`  |
| 741    | No documented layout | `1552779906f2`  |
| 736    | No documented layout | `1552779906f2`  |
| 731    | No documented layout | `1552779906f2`  |
| 723    | No documented layout | `1552779906f2`  |
| 711    | No documented layout | `1552779906f2`  |
| 707    | No documented layout | `1552779906f2`  |
| 697    | No documented layout | `1552779906f2`  |
| 689    | No documented layout | `1552779906f2`  |
| 683    | No documented layout | `1552779906f2`  |
| 678    | No documented layout | `1552779906f2`  |
| 670    | No documented layout | `1552779906f2`  |
| 661    | No documented layout | `1552779906f2`  |
| 656    | No documented layout | `1552779906f2`  |
| 652    | No documented layout | `1552779906f2`  |
| 643    | No documented layout | `1552779906f2`  |
| 637    | No documented layout | `1552779906f2`  |
| 630    | No documented layout | `1552779906f2`  |
| 627    | No documented layout | `1552779906f2`  |
| 621    | No documented layout | `1552779906f2`  |
| 617    | No documented layout | `1552779906f2`  |
| 615    | No documented layout | `1552779906f2`  |
| 606    | No documented layout | `1552779906f2`  |
| 599    | No documented layout | `1552779906f2`  |
| 592    | No documented layout | `1552779906f2`  |
| 586    | No documented layout | `1552779906f2`  |
| 577    | No documented layout | `1552779906f2`  |
| 569    | No documented layout | `1552779906f2`  |
| 561    | No documented layout | `1552779906f2`  |
| 554    | No documented layout | `1552779906f2`  |
| 542    | No documented layout | `1552779906f2`  |
| 532    | No documented layout | `1552779906f2`  |
| 531    | No documented layout | `1552779906f2`  |
| 526    | No documented layout | `1552779906f2`  |
| 521    | No documented layout | `1552779906f2`  |
| 517    | No documented layout | `1552779906f2`  |
| 510    | No documented layout | `1552779906f2`  |
| 508    | No documented layout | `1552779906f2`  |
| 504    | No documented layout | `1552779906f2`  |
| 497    | No documented layout | `1552779906f2`  |
| 491    | No documented layout | `1552779906f2`  |
| 485    | No documented layout | `1552779906f2`  |
| 478    | No documented layout | `1552779906f2`  |
| 472    | No documented layout | `1552779906f2`  |
| 466    | No documented layout | `1552779906f2`  |
| 457    | No documented layout | `1552779906f2`  |
| 452    | No documented layout | `1552779906f2`  |
| 449    | No documented layout | `1552779906f2`  |
| 435    | No documented layout | `1552779906f2`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                        |
| --------------------- | -------- | ----------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Provides worker display names via LOC type `6`, `str_id4=0` |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `worker_id` and `next_worker_id`, which are character keys,
to u32. The hex in an `unknown_<hex>` name is the offset in Layout 2.

### File Layout

The shared PABR string table layout (`_common/pabr_strings.py`): the header,
the fixed-size worker records, the icon path table and the 8-byte trailer.

| Offset             | Type                  | Field       | Notes                                                  |
| ------------------ | --------------------- | ----------- | ------------------------------------------------------ |
| `+0x00`            | char[4]               | magic       | `PABR` (ASCII)                                         |
| `+0x04`            | u32                   | count       | Number of worker records; observed `106`               |
| `+0x08`            | Worker Record[count]  | records     | See Worker Record                                      |
| `records+0x00`     | Icon Path Table       | icon_paths  | See Icon Path Table                                    |
| `icon_paths+0x00`  | u32                   | table_start | Offset of the icon path table, where the records end   |
| `icon_paths+0x04`  | u32                   | zero        | Always 0                                               |

The first record begins at offset `0x08`, immediately after the header.

### Icon Path Table (variable: 4 bytes + strings)

Follows the worker record block.

| Offset  | Type        | Field | Notes                                      |
| ------- | ----------- | ----- | ------------------------------------------ |
| `+0x00` | u32         | count | Number of icon path entries; observed `38` |
| `+0x04` | pstr[count] | paths | UTF-8/ASCII DDS paths                      |

Each icon entry has one leading zero byte before the length (the `is_wide`
byte of a `pstr`, observed `0`). The length is the byte count including the
trailing NUL.

### Worker Record (916 bytes)

| Offset   | Type       | Field           | Notes                                              |
| -------- | ---------- | --------------- | -------------------------------------------------- |
| `+0x00`  | u32        | worker_id       | Worker/NPC ID; LOC type `6` name key               |
| `+0x04`  | u32        | next_worker_id  | Next-grade/linked worker ID, or `0`                |
| `+0x08`  | u16        | unknown_04      | Non-zero on 34 of 106 records on client 3473 (1011, 2001 to 2018), `0` on the rest |
| `+0x0A`  | u32        | grade_class     | Grade the game colors the name by, see Grade Class |
| `+0x0E`  | u32        | unknown_0a      | Always `grade_class + 5`; meaning unresolved       |
| `+0x12`  | u32        | move_speed      | Move speed × 100 (`200` is 2.00 in game)            |
| `+0x16`  | u32        | stamina         | Worker stamina                                     |
| `+0x1A`  | u32        | luck            | Luck × 10,000 (`50000` is 5.00 in game)             |
| `+0x1E`  | u8         | unknown_1a      |                                                    |
| `+0x1F`  | u32        | icon_index      | Zero-based index into the trailing icon path table |
| `+0x23`  | bytes[336] | unknown_1f      | See Open Questions                                 |
| `+0x173` | u32        | base_work_speed | Work speed × 1,000,000 (`30000000` is 30.00)        |
| `+0x177` | bytes[541] | unknown_173     | See Open Questions                                 |

Records are fixed-size `0x394` byte structs. Remaining bytes contain many stat/progression values that are not fully named yet.

Earlier versions of this doc called `grade_class` `unknown_06`, and before that `unknown_loc_a`; `unknown_0a` was `unknown_loc_b`.

## Layout 2

`worker_id` and `next_worker_id` are u16.

### Worker Record (912 bytes)

| Offset   | Type       | Field           | Notes                                              |
| -------- | ---------- | --------------- | -------------------------------------------------- |
| `+0x00`  | u16        | worker_id | |
| `+0x02`  | u16        | next_worker_id | |
| `+0x04`  | u16        | unknown_04 | |
| `+0x06`  | u32        | grade_class | |
| `+0x0A`  | u32        | unknown_0a | |
| `+0x0E`  | u32        | move_speed | |
| `+0x12`  | u32        | stamina | |
| `+0x16`  | u32        | luck | |
| `+0x1A`  | u8         | unknown_1a | |
| `+0x1B`  | u32        | icon_index | |
| `+0x1F`  | bytes[336] | unknown_1f | |
| `+0x16F` | u32        | base_work_speed | |
| `+0x173` | bytes[541] | unknown_173 | |

## Layout 1

On client 1784 a Worker Record was 707 bytes: `grade_class` and
`unknown_0a` were u16, which moved every later field 4 bytes earlier, and
the two unknown blocks were shorter (`unknown_1f` 256 bytes instead of 336,
`unknown_173` 420 instead of 541). Only the Worker Record differs from
Layout 2. Field names keep Layout 2's offsets, so `icon_index` sits at
`+0x17` here. On client 1784 the file holds 89 records.

### Worker Record (707 bytes)

| Offset   | Type       | Field           | Notes |
| -------- | ---------- | --------------- | ----- |
| `+0x00`  | u16        | worker_id       |       |
| `+0x02`  | u16        | next_worker_id  |       |
| `+0x04`  | u16        | unknown_04      |       |
| `+0x06`  | u16        | grade_class     |       |
| `+0x08`  | u16        | unknown_0a      |       |
| `+0x0A`  | u32        | move_speed      |       |
| `+0x0E`  | u32        | stamina         |       |
| `+0x12`  | u32        | luck            |       |
| `+0x16`  | u8         | unknown_1a      |       |
| `+0x17`  | u32        | icon_index      |       |
| `+0x1B`  | bytes[256] | unknown_1f      |       |
| `+0x11B` | u32        | base_work_speed |       |
| `+0x11F` | bytes[420] | unknown_173     |       |

## Grade Class

`grade_class` takes five values, one per name color in game (checked against the worker names on 2026-09-28):

| `grade_class` | Grade          | Color  | Workers (2026-09-27 client)                                      |
| ------------- | -------------- | ------ | ---------------------------------------------------------------- |
| `28023`       | Base or Naive  | green, white for Naive | 27: every plain `... Worker`, every `Naive ...` and the dev workers |
| `28024`       | Skilled        | blue   | 15, including `Demibeast Worker` (`8007`), which is white         |
| `28025`       | Professional   | yellow | 15                                                                |
| `28026`       | Artisan        | red    | 20, including the 115 WS Torres, Darifu, Zobadi and Afuaru        |
| `28027`       | Named          | yellow | 29 named workers such as Acher, Tirol and Tiny Nose               |

Naive and base workers share `28023`, and no other field in the record tells them apart, so inside that class the handler checks the English name for `Naive`. The five dev workers (`7996` QA Worker: Time, `7997` QA Worker: Luck, `7998` Grand Chamberlain, `7999` Temporary Laborer, `8000` QA Super Worker) are also `28023` but white in game, and `Demibeast Worker` (`8007`) is `28024` but white too: it is an unused worker with a goblin icon that upgrades into `Artisan Fadus Worker` (`8006`), per [BDO Codex](https://bdocodex.com/us/npc/8007/). The handler lists these six by ID. The values are not LOC keys: LOC type 6 rows with these IDs are unrelated monsters (`28023` Goblin Thrower).

Derived fields:

```text
name = LOC type 6, str_id1=worker_id, str_id4=0
icon_path = icon_paths[icon_index]
```

## Reference Rows

| Slot | Worker ID | Name           | Next Tier | Move | Stamina | Luck  | Icon Index | Base Work Speed |
| ---- | --------- | -------------- | --------- | ---- | ------- | ----- | ---------- | --------------- |
| 0    | `8047`    | Dokkebi Worker | `8048`    | 350  | 8       | 50000 | 0          | 60000000        |
| 100  | `7502`    | Giant Worker   | `7551`    | 200  | 25      | 50000 | 10         | 30000000        |
| 105  | `7504`    | Goblin Worker  | `7552`    | 350  | 8       | 50000 | 2          | 60000000        |

## Notes

- Observed decompressed size is `99,484` bytes, byte-identical in the pre-2026-09-27 fixture and the 2026-09-27 client.
- File size matches `8 + (106 * 0x390) + 4 + encoded icon path table`.
- The trailing icon table contains `38` DDS paths under `New_UI_Common_forLua/Widget/WorldMap/WorkerIcon/`.

## Open Questions

### Remaining Progression/Stat Arrays

The arrays between `+0x20` and `+0x38F` are not fully identified.

### `unknown_0a` Meaning

`unknown_0a` is always `grade_class + 5` (`28028` to `28032`). It resolves to unrelated LOC rows, and no other worker file references either value.
