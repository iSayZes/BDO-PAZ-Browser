# `plantzone.dbss` Format

## Purpose

Defines worker production zones. Each record belongs to one worldmap production sub-node (`record_id` is an `exploration.bss` node key, named through LOC type 29), stores the worker's work animation type, links to a production key in `plantexchangegroup.bss` with a capacity level, and lists a set of worker species per zone (not a worker lock; its use is unknown, see Open Questions). `plantzoneoffset.dbss` is required to address the variable-length records.

Observed records: 394 in the pre-2026-09-27 fixture, 439 in the 2026-09-27 client (45 more 37-byte zones). Record payloads are 32, 34, or 37 bytes depending on the worker-species list length.

The production-key reading and the worker-species field boundaries follow [iDevelopThings/bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor) (`FORMATS.md`, "Worker-production item tables"), checked against the current client files below.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes  | Records               | Row bytes               |
| ------ | -------------- | ---------------------- | ------ | --------------------- | ----------------------- |
| 2      | 2142 and later | `plantzone.dbss`       | 16,111 | 439 Plant Zone Record | 32 to 37, 37 on average |
| 2      | 2142 and later | `plantzoneoffset.dbss` | 5,272  | 439 Offset Row        | 12                      |
| 1      | 1261 to 2138   | `plantzone.dbss`       | 8,725  | 323 Plant Zone Record | 27                      |
| 1      | 1261 to 2138   | `plantzoneoffset.dbss` | 3,880  | 323 Offset Row        | 12                      |

| Layout | File                   | Known             | Unknown       |
| ------ | ---------------------- | ----------------- | ------------- |
| 2      | `plantzone.dbss`       | 16,111 B (100.0%) | 0 B (0.0%)    |
| 2      | `plantzoneoffset.dbss` | 4,394 B (83.3%)   | 878 B (16.7%) |
| 1      | `plantzone.dbss`       | 8,725 B (100.0%)  | 0 B (0.0%)    |
| 1      | `plantzoneoffset.dbss` | 3,234 B (83.4%)   | 646 B (16.6%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `cb42159686d0`  |
| 3561   | Layout 2 | `cb42159686d0`  |
| 3537   | Layout 2 | `cb42159686d0`  |
| 3483   | Layout 2 | `cb42159686d0`  |
| 3482   | Layout 2 | `cb42159686d0`  |
| 3474   | Layout 2 | `cb42159686d0`  |
| 3473   | Layout 2 | `cb42159686d0`  |
| 3464   | Layout 2 | `cb42159686d0`  |
| 3458   | Layout 2 | `cb42159686d0`  |
| 3454   | Layout 2 | `cb42159686d0`  |
| 3444   | Layout 2 | `cb42159686d0`  |
| 3435   | Layout 2 | `cb42159686d0`  |
| 3426   | Layout 2 | `cb42159686d0`  |
| 3418   | Layout 2 | `cb42159686d0`  |
| 3412   | Layout 2 | `cb42159686d0`  |
| 3402   | Layout 2 | `cb42159686d0`  |
| 3396   | Layout 2 | `cb42159686d0`  |
| 3387   | Layout 2 | `cb42159686d0`  |
| 3381   | Layout 2 | `cb42159686d0`  |
| 3373   | Layout 2 | `cb42159686d0`  |
| 3364   | Layout 2 | `cb42159686d0`  |
| 3356   | Layout 2 | `cb42159686d0`  |
| 3349   | Layout 2 | `cb42159686d0`  |
| 3342   | Layout 2 | `cb42159686d0`  |
| 3335   | Layout 2 | `cb42159686d0`  |
| 3326   | Layout 2 | `cb42159686d0`  |
| 3321   | Layout 2 | `cb42159686d0`  |
| 3314   | Layout 2 | `cb42159686d0`  |
| 3303   | Layout 2 | `cb42159686d0`  |
| 3302   | Layout 2 | `cb42159686d0`  |
| 3293   | Layout 2 | `cb42159686d0`  |
| 3283   | Layout 2 | `cb42159686d0`  |
| 3275   | Layout 2 | `cb42159686d0`  |
| 3267   | Layout 2 | `cb42159686d0`  |
| 3258   | Layout 2 | `cb42159686d0`  |
| 3251   | Layout 2 | `cb42159686d0`  |
| 3242   | Layout 2 | `cb42159686d0`  |
| 3235   | Layout 2 | `cb42159686d0`  |
| 3229   | Layout 2 | `cb42159686d0`  |
| 3212   | Layout 2 | `cb42159686d0`  |
| 3203   | Layout 2 | `cb42159686d0`  |
| 3193   | Layout 2 | `cb42159686d0`  |
| 3186   | Layout 2 | `cb42159686d0`  |
| 3177   | Layout 2 | `cb42159686d0`  |
| 3169   | Layout 2 | `cb42159686d0`  |
| 3158   | Layout 2 | `cb42159686d0`  |
| 3151   | Layout 2 | `cb42159686d0`  |
| 3144   | Layout 2 | `cb42159686d0`  |
| 3133   | Layout 2 | `cb42159686d0`  |
| 3125   | Layout 2 | `cb42159686d0`  |
| 3118   | Layout 2 | `cb42159686d0`  |
| 3111   | Layout 2 | `cb42159686d0`  |
| 3103   | Layout 2 | `cb42159686d0`  |
| 3095   | Layout 2 | `cb42159686d0`  |
| 3086   | Layout 2 | `cb42159686d0`  |
| 3072   | Layout 2 | `cb42159686d0`  |
| 3062   | Layout 2 | `cb42159686d0`  |
| 3052   | Layout 2 | `cb42159686d0`  |
| 3045   | Layout 2 | `cb42159686d0`  |
| 3037   | Layout 2 | `cb42159686d0`  |
| 3030   | Layout 2 | `cb42159686d0`  |
| 3021   | Layout 2 | `cb42159686d0`  |
| 3012   | Layout 2 | `cb42159686d0`  |
| 3002   | Layout 2 | `cb42159686d0`  |
| 2995   | Layout 2 | `cb42159686d0`  |
| 2987   | Layout 2 | `cb42159686d0`  |
| 2978   | Layout 2 | `cb42159686d0`  |
| 2970   | Layout 2 | `cb42159686d0`  |
| 2959   | Layout 2 | `cb42159686d0`  |
| 2951   | Layout 2 | `cb42159686d0`  |
| 2942   | Layout 2 | `cb42159686d0`  |
| 2935   | Layout 2 | `cb42159686d0`  |
| 2932   | Layout 2 | `cb42159686d0`  |
| 2923   | Layout 2 | `cb42159686d0`  |
| 2919   | Layout 2 | `cb42159686d0`  |
| 2907   | Layout 2 | `cb42159686d0`  |
| 2900   | Layout 2 | `cb42159686d0`  |
| 2891   | Layout 2 | `cb42159686d0`  |
| 2882   | Layout 2 | `cb42159686d0`  |
| 2872   | Layout 2 | `cb42159686d0`  |
| 2863   | Layout 2 | `cb42159686d0`  |
| 2855   | Layout 2 | `cb42159686d0`  |
| 2849   | Layout 2 | `cb42159686d0`  |
| 2844   | Layout 2 | `cb42159686d0`  |
| 2834   | Layout 2 | `cb42159686d0`  |
| 2825   | Layout 2 | `cb42159686d0`  |
| 2819   | Layout 2 | `cb42159686d0`  |
| 2811   | Layout 2 | `cb42159686d0`  |
| 2803   | Layout 2 | `cb42159686d0`  |
| 2794   | Layout 2 | `cb42159686d0`  |
| 2783   | Layout 2 | `cb42159686d0`  |
| 2774   | Layout 2 | `cb42159686d0`  |
| 2765   | Layout 2 | `cb42159686d0`  |
| 2756   | Layout 2 | `cb42159686d0`  |
| 2750   | Layout 2 | `cb42159686d0`  |
| 2743   | Layout 2 | `cb42159686d0`  |
| 2736   | Layout 2 | `cb42159686d0`  |
| 2726   | Layout 2 | `cb42159686d0`  |
| 2717   | Layout 2 | `cb42159686d0`  |
| 2709   | Layout 2 | `cb42159686d0`  |
| 2703   | Layout 2 | `cb42159686d0`  |
| 2695   | Layout 2 | `cb42159686d0`  |
| 2684   | Layout 2 | `cb42159686d0`  |
| 2672   | Layout 2 | `cb42159686d0`  |
| 2665   | Layout 2 | `cb42159686d0`  |
| 2657   | Layout 2 | `cb42159686d0`  |
| 2649   | Layout 2 | `cb42159686d0`  |
| 2644   | Layout 2 | `cb42159686d0`  |
| 2637   | Layout 2 | `cb42159686d0`  |
| 2629   | Layout 2 | `cb42159686d0`  |
| 2619   | Layout 2 | `cb42159686d0`  |
| 2612   | Layout 2 | `cb42159686d0`  |
| 2606   | Layout 2 | `cb42159686d0`  |
| 2602   | Layout 2 | `cb42159686d0`  |
| 2601   | Layout 2 | `cb42159686d0`  |
| 2592   | Layout 2 | `cb42159686d0`  |
| 2583   | Layout 2 | `cb42159686d0`  |
| 2575   | Layout 2 | `cb42159686d0`  |
| 2567   | Layout 2 | `cb42159686d0`  |
| 2560   | Layout 2 | `cb42159686d0`  |
| 2553   | Layout 2 | `cb42159686d0`  |
| 2545   | Layout 2 | `cb42159686d0`  |
| 2538   | Layout 2 | `cb42159686d0`  |
| 2529   | Layout 2 | `cb42159686d0`  |
| 2519   | Layout 2 | `cb42159686d0`  |
| 2513   | Layout 2 | `cb42159686d0`  |
| 2510   | Layout 2 | `cb42159686d0`  |
| 2507   | Layout 2 | `cb42159686d0`  |
| 2503   | Layout 2 | `cb42159686d0`  |
| 2498   | Layout 2 | `cb42159686d0`  |
| 2492   | Layout 2 | `cb42159686d0`  |
| 2487   | Layout 2 | `cb42159686d0`  |
| 2480   | Layout 2 | `cb42159686d0`  |
| 2474   | Layout 2 | `cb42159686d0`  |
| 2468   | Layout 2 | `cb42159686d0`  |
| 2460   | Layout 2 | `cb42159686d0`  |
| 2453   | Layout 2 | `cb42159686d0`  |
| 2444   | Layout 2 | `cb42159686d0`  |
| 2438   | Layout 2 | `cb42159686d0`  |
| 2434   | Layout 2 | `cb42159686d0`  |
| 2429   | Layout 2 | `cb42159686d0`  |
| 2421   | Layout 2 | `cb42159686d0`  |
| 2414   | Layout 2 | `cb42159686d0`  |
| 2407   | Layout 2 | `cb42159686d0`  |
| 2401   | Layout 2 | `cb42159686d0`  |
| 2397   | Layout 2 | `cb42159686d0`  |
| 2393   | Layout 2 | `cb42159686d0`  |
| 2384   | Layout 2 | `cb42159686d0`  |
| 2378   | Layout 2 | `cb42159686d0`  |
| 2372   | Layout 2 | `cb42159686d0`  |
| 2358   | Layout 2 | `cb42159686d0`  |
| 2352   | Layout 2 | `cb42159686d0`  |
| 2347   | Layout 2 | `cb42159686d0`  |
| 2343   | Layout 2 | `cb42159686d0`  |
| 2335   | Layout 2 | `cb42159686d0`  |
| 2327   | Layout 2 | `cb42159686d0`  |
| 2324   | Layout 2 | `cb42159686d0`  |
| 2319   | Layout 2 | `cb42159686d0`  |
| 2313   | Layout 2 | `cb42159686d0`  |
| 2308   | Layout 2 | `cb42159686d0`  |
| 2302   | Layout 2 | `cb42159686d0`  |
| 2295   | Layout 2 | `cb42159686d0`  |
| 2290   | Layout 2 | `cb42159686d0`  |
| 2284   | Layout 2 | `cb42159686d0`  |
| 2276   | Layout 2 | `cb42159686d0`  |
| 2269   | Layout 2 | `cb42159686d0`  |
| 2259   | Layout 2 | `cb42159686d0`  |
| 2250   | Layout 2 | `cb42159686d0`  |
| 2243   | Layout 2 | `cb42159686d0`  |
| 2235   | Layout 2 | `cb42159686d0`  |
| 2229   | Layout 2 | `cb42159686d0`  |
| 2224   | Layout 2 | `cb42159686d0`  |
| 2218   | Layout 2 | `cb42159686d0`  |
| 2215   | Layout 2 | `cb42159686d0`  |
| 2207   | Layout 2 | `cb42159686d0`  |
| 2203   | Layout 2 | `cb42159686d0`  |
| 2196   | Layout 2 | `cb42159686d0`  |
| 2192   | Layout 2 | `cb42159686d0`  |
| 2189   | Layout 2 | `cb42159686d0`  |
| 2183   | Layout 2 | `cb42159686d0`  |
| 2179   | Layout 2 | `cb42159686d0`  |
| 2171   | Layout 2 | `cb42159686d0`  |
| 2163   | Layout 2 | `cb42159686d0`  |
| 2156   | Layout 2 | `cb42159686d0`  |
| 2151   | Layout 2 | `cb42159686d0`  |
| 2147   | Layout 2 | `cb42159686d0`  |
| 2142   | Layout 2 | `cb42159686d0`  |
| 2138   | Layout 1 | `cb42159686d0`  |
| 2134   | Layout 1 | `cb42159686d0`  |
| 2130   | Layout 1 | `cb42159686d0`  |
| 2122   | Layout 1 | `cb42159686d0`  |
| 2107   | Layout 1 | `cb42159686d0`  |
| 2098   | Layout 1 | `cb42159686d0`  |
| 2089   | Layout 1 | `cb42159686d0`  |
| 2081   | Layout 1 | `cb42159686d0`  |
| 2073   | Layout 1 | `cb42159686d0`  |
| 2067   | Layout 1 | `cb42159686d0`  |
| 2063   | Layout 1 | `cb42159686d0`  |
| 2059   | Layout 1 | `cb42159686d0`  |
| 2052   | Layout 1 | `cb42159686d0`  |
| 2044   | Layout 1 | `cb42159686d0`  |
| 2039   | Layout 1 | `cb42159686d0`  |
| 2032   | Layout 1 | `cb42159686d0`  |
| 2025   | Layout 1 | `cb42159686d0`  |
| 2011   | Layout 1 | `cb42159686d0`  |
| 2005   | Layout 1 | `cb42159686d0`  |
| 2000   | Layout 1 | `cb42159686d0`  |
| 1996   | Layout 1 | `cb42159686d0`  |
| 1991   | Layout 1 | `cb42159686d0`  |
| 1985   | Layout 1 | `cb42159686d0`  |
| 1980   | Layout 1 | `cb42159686d0`  |
| 1969   | Layout 1 | `cb42159686d0`  |
| 1964   | Layout 1 | `cb42159686d0`  |
| 1958   | Layout 1 | `cb42159686d0`  |
| 1950   | Layout 1 | `cb42159686d0`  |
| 1945   | Layout 1 | `cb42159686d0`  |
| 1937   | Layout 1 | `cb42159686d0`  |
| 1933   | Layout 1 | `cb42159686d0`  |
| 1927   | Layout 1 | `cb42159686d0`  |
| 1921   | Layout 1 | `cb42159686d0`  |
| 1914   | Layout 1 | `cb42159686d0`  |
| 1908   | Layout 1 | `cb42159686d0`  |
| 1897   | Layout 1 | `cb42159686d0`  |
| 1892   | Layout 1 | `cb42159686d0`  |
| 1886   | Layout 1 | `cb42159686d0`  |
| 1881   | Layout 1 | `cb42159686d0`  |
| 1871   | Layout 1 | `cb42159686d0`  |
| 1866   | Layout 1 | `cb42159686d0`  |
| 1862   | Layout 1 | `cb42159686d0`  |
| 1854   | Layout 1 | `cb42159686d0`  |
| 1846   | Layout 1 | `cb42159686d0`  |
| 1838   | Layout 1 | `cb42159686d0`  |
| 1832   | Layout 1 | `cb42159686d0`  |
| 1826   | Layout 1 | `cb42159686d0`  |
| 1822   | Layout 1 | `cb42159686d0`  |
| 1818   | Layout 1 | `cb42159686d0`  |
| 1804   | Layout 1 | `cb42159686d0`  |
| 1794   | Layout 1 | `cb42159686d0`  |
| 1790   | Layout 1 | `cb42159686d0`  |
| 1784   | Layout 1 | `cb42159686d0`  |
| 1774   | Layout 1 | `cb42159686d0`  |
| 1771   | Layout 1 | `cb42159686d0`  |
| 1762   | Layout 1 | `cb42159686d0`  |
| 1759   | Layout 1 | `cb42159686d0`  |
| 1754   | Layout 1 | `cb42159686d0`  |
| 1749   | Layout 1 | `cb42159686d0`  |
| 1743   | Layout 1 | `cb42159686d0`  |
| 1737   | Layout 1 | `cb42159686d0`  |
| 1731   | Layout 1 | `cb42159686d0`  |
| 1725   | Layout 1 | `cb42159686d0`  |
| 1717   | Layout 1 | `cb42159686d0`  |
| 1710   | Layout 1 | `cb42159686d0`  |
| 1704   | Layout 1 | `cb42159686d0`  |
| 1698   | Layout 1 | `cb42159686d0`  |
| 1690   | Layout 1 | `cb42159686d0`  |
| 1685   | Layout 1 | `cb42159686d0`  |
| 1680   | Layout 1 | `cb42159686d0`  |
| 1674   | Layout 1 | `cb42159686d0`  |
| 1668   | Layout 1 | `cb42159686d0`  |
| 1659   | Layout 1 | `cb42159686d0`  |
| 1649   | Layout 1 | `cb42159686d0`  |
| 1642   | Layout 1 | `cb42159686d0`  |
| 1636   | Layout 1 | `cb42159686d0`  |
| 1628   | Layout 1 | `cb42159686d0`  |
| 1622   | Layout 1 | `cb42159686d0`  |
| 1614   | Layout 1 | `cb42159686d0`  |
| 1608   | Layout 1 | `cb42159686d0`  |
| 1602   | Layout 1 | `cb42159686d0`  |
| 1598   | Layout 1 | `cb42159686d0`  |
| 1594   | Layout 1 | `cb42159686d0`  |
| 1590   | Layout 1 | `cb42159686d0`  |
| 1587   | Layout 1 | `cb42159686d0`  |
| 1584   | Layout 1 | `cb42159686d0`  |
| 1579   | Layout 1 | `cb42159686d0`  |
| 1572   | Layout 1 | `cb42159686d0`  |
| 1565   | Layout 1 | `cb42159686d0`  |
| 1559   | Layout 1 | `cb42159686d0`  |
| 1554   | Layout 1 | `cb42159686d0`  |
| 1547   | Layout 1 | `cb42159686d0`  |
| 1537   | Layout 1 | `cb42159686d0`  |
| 1529   | Layout 1 | `cb42159686d0`  |
| 1524   | Layout 1 | `cb42159686d0`  |
| 1519   | Layout 1 | `cb42159686d0`  |
| 1509   | Layout 1 | `cb42159686d0`  |
| 1506   | Layout 1 | `cb42159686d0`  |
| 1504   | Layout 1 | `cb42159686d0`  |
| 1500   | Layout 1 | `cb42159686d0`  |
| 1493   | Layout 1 | `cb42159686d0`  |
| 1489   | Layout 1 | `cb42159686d0`  |
| 1485   | Layout 1 | `cb42159686d0`  |
| 1481   | Layout 1 | `cb42159686d0`  |
| 1474   | Layout 1 | `cb42159686d0`  |
| 1466   | Layout 1 | `cb42159686d0`  |
| 1462   | Layout 1 | `cb42159686d0`  |
| 1459   | Layout 1 | `cb42159686d0`  |
| 1453   | Layout 1 | `cb42159686d0`  |
| 1450   | Layout 1 | `cb42159686d0`  |
| 1445   | Layout 1 | `cb42159686d0`  |
| 1439   | Layout 1 | `cb42159686d0`  |
| 1433   | Layout 1 | `cb42159686d0`  |
| 1430   | Layout 1 | `cb42159686d0`  |
| 1426   | Layout 1 | `cb42159686d0`  |
| 1421   | Layout 1 | `cb42159686d0`  |
| 1417   | Layout 1 | `cb42159686d0`  |
| 1416   | Layout 1 | `cb42159686d0`  |
| 1409   | Layout 1 | `cb42159686d0`  |
| 1405   | Layout 1 | `cb42159686d0`  |
| 1401   | Layout 1 | `cb42159686d0`  |
| 1396   | Layout 1 | `cb42159686d0`  |
| 1391   | Layout 1 | `cb42159686d0`  |
| 1390   | Layout 1 | `cb42159686d0`  |
| 1386   | Layout 1 | `cb42159686d0`  |
| 1381   | Layout 1 | `cb42159686d0`  |
| 1379   | Layout 1 | `cb42159686d0`  |
| 1372   | Layout 1 | `cb42159686d0`  |
| 1366   | Layout 1 | `cb42159686d0`  |
| 1364   | Layout 1 | `cb42159686d0`  |
| 1363   | Layout 1 | `cb42159686d0`  |
| 1360   | Layout 1 | `cb42159686d0`  |
| 1358   | Layout 1 | `cb42159686d0`  |
| 1355   | Layout 1 | `cb42159686d0`  |
| 1351   | Layout 1 | `cb42159686d0`  |
| 1348   | Layout 1 | `cb42159686d0`  |
| 1346   | Layout 1 | `cb42159686d0`  |
| 1341   | Layout 1 | `cb42159686d0`  |
| 1340   | Layout 1 | `cb42159686d0`  |
| 1338   | Layout 1 | `cb42159686d0`  |
| 1335   | Layout 1 | `cb42159686d0`  |
| 1333   | Layout 1 | `cb42159686d0`  |
| 1329   | Layout 1 | `cb42159686d0`  |
| 1327   | Layout 1 | `cb42159686d0`  |
| 1324   | Layout 1 | `cb42159686d0`  |
| 1321   | Layout 1 | `cb42159686d0`  |
| 1319   | Layout 1 | `cb42159686d0`  |
| 1318   | Layout 1 | `cb42159686d0`  |
| 1316   | Layout 1 | `cb42159686d0`  |
| 1313   | Layout 1 | `cb42159686d0`  |
| 1311   | Layout 1 | `cb42159686d0`  |
| 1309   | Layout 1 | `cb42159686d0`  |
| 1304   | Layout 1 | `cb42159686d0`  |
| 1292   | Layout 1 | `cb42159686d0`  |
| 1286   | Layout 1 | `cb42159686d0`  |
| 1280   | Layout 1 | `cb42159686d0`  |
| 1276   | Layout 1 | `cb42159686d0`  |
| 1267   | Layout 1 | `cb42159686d0`  |
| 1261   | Layout 1 | `cb42159686d0`  |
| 1256   | No file  | `cb42159686d0`  |
| 1250   | No file  | `cb42159686d0`  |
| 1246   | No file  | `cb42159686d0`  |
| 1239   | No file  | `cb42159686d0`  |
| 1230   | No file  | `cb42159686d0`  |
| 1226   | No file  | `cb42159686d0`  |
| 1220   | No file  | `cb42159686d0`  |
| 1217   | No file  | `cb42159686d0`  |
| 1211   | No file  | `cb42159686d0`  |
| 1210   | No file  | `cb42159686d0`  |
| 1208   | No file  | `cb42159686d0`  |
| 1203   | No file  | `cb42159686d0`  |
| 1197   | No file  | `cb42159686d0`  |
| 1194   | No file  | `cb42159686d0`  |
| 1192   | No file  | `cb42159686d0`  |
| 1187   | No file  | `cb42159686d0`  |
| 1183   | No file  | `cb42159686d0`  |
| 1177   | No file  | `cb42159686d0`  |
| 1173   | No file  | `cb42159686d0`  |
| 1167   | No file  | `cb42159686d0`  |
| 1164   | No file  | `cb42159686d0`  |
| 1156   | No file  | `cb42159686d0`  |
| 1149   | No file  | `cb42159686d0`  |
| 1144   | No file  | `cb42159686d0`  |
| 1137   | No file  | `cb42159686d0`  |
| 1132   | No file  | `cb42159686d0`  |
| 1127   | No file  | `cb42159686d0`  |
| 1122   | No file  | `cb42159686d0`  |
| 1118   | No file  | `cb42159686d0`  |
| 1114   | No file  | `cb42159686d0`  |
| 1109   | No file  | `cb42159686d0`  |
| 1102   | No file  | `cb42159686d0`  |
| 1096   | No file  | `cb42159686d0`  |
| 1088   | No file  | `cb42159686d0`  |
| 1081   | No file  | `cb42159686d0`  |
| 1076   | No file  | `cb42159686d0`  |
| 1069   | No file  | `cb42159686d0`  |
| 1064   | No file  | `cb42159686d0`  |
| 1058   | No file  | `cb42159686d0`  |
| 1051   | No file  | `cb42159686d0`  |
| 1044   | No file  | `cb42159686d0`  |
| 1036   | No file  | `cb42159686d0`  |
| 1026   | No file  | `cb42159686d0`  |
| 1016   | No file  | `cb42159686d0`  |
| 1009   | No file  | `cb42159686d0`  |
| 1005   | No file  | `cb42159686d0`  |
| 1000   | No file  | `cb42159686d0`  |
| 998    | No file  | `cb42159686d0`  |
| 990    | No file  | `cb42159686d0`  |
| 979    | No file  | `cb42159686d0`  |
| 972    | No file  | `cb42159686d0`  |
| 963    | No file  | `cb42159686d0`  |
| 955    | No file  | `cb42159686d0`  |
| 946    | No file  | `cb42159686d0`  |
| 938    | No file  | `cb42159686d0`  |
| 927    | No file  | `cb42159686d0`  |
| 911    | No file  | `cb42159686d0`  |
| 904    | No file  | `cb42159686d0`  |
| 899    | No file  | `cb42159686d0`  |
| 894    | No file  | `cb42159686d0`  |
| 885    | No file  | `cb42159686d0`  |
| 879    | No file  | `cb42159686d0`  |
| 872    | No file  | `cb42159686d0`  |
| 864    | No file  | `cb42159686d0`  |
| 855    | No file  | `cb42159686d0`  |
| 853    | No file  | `cb42159686d0`  |
| 845    | No file  | `cb42159686d0`  |
| 837    | No file  | `cb42159686d0`  |
| 829    | No file  | `cb42159686d0`  |
| 822    | No file  | `cb42159686d0`  |
| 814    | No file  | `cb42159686d0`  |
| 805    | No file  | `cb42159686d0`  |
| 794    | No file  | `cb42159686d0`  |
| 787    | No file  | `cb42159686d0`  |
| 780    | No file  | `cb42159686d0`  |
| 771    | No file  | `cb42159686d0`  |
| 760    | No file  | `cb42159686d0`  |
| 748    | No file  | `cb42159686d0`  |
| 741    | No file  | `cb42159686d0`  |
| 736    | No file  | `cb42159686d0`  |
| 731    | No file  | `cb42159686d0`  |
| 723    | No file  | `cb42159686d0`  |
| 711    | No file  | `cb42159686d0`  |
| 707    | No file  | `cb42159686d0`  |
| 697    | No file  | `cb42159686d0`  |
| 689    | No file  | `cb42159686d0`  |
| 683    | No file  | `cb42159686d0`  |
| 678    | No file  | `cb42159686d0`  |
| 670    | No file  | `cb42159686d0`  |
| 661    | No file  | `cb42159686d0`  |
| 656    | No file  | `cb42159686d0`  |
| 652    | No file  | `cb42159686d0`  |
| 643    | No file  | `cb42159686d0`  |
| 637    | No file  | `cb42159686d0`  |
| 630    | No file  | `cb42159686d0`  |
| 627    | No file  | `cb42159686d0`  |
| 621    | No file  | `cb42159686d0`  |
| 617    | No file  | `cb42159686d0`  |
| 615    | No file  | `cb42159686d0`  |
| 606    | No file  | `cb42159686d0`  |
| 599    | No file  | `cb42159686d0`  |
| 592    | No file  | `cb42159686d0`  |
| 586    | No file  | `cb42159686d0`  |
| 577    | No file  | `cb42159686d0`  |
| 569    | No file  | `cb42159686d0`  |
| 561    | No file  | `cb42159686d0`  |
| 554    | No file  | `cb42159686d0`  |
| 542    | No file  | `cb42159686d0`  |
| 532    | No file  | `cb42159686d0`  |
| 531    | No file  | `cb42159686d0`  |
| 526    | No file  | `cb42159686d0`  |
| 521    | No file  | `cb42159686d0`  |
| 517    | No file  | `cb42159686d0`  |
| 510    | No file  | `cb42159686d0`  |
| 508    | No file  | `cb42159686d0`  |
| 504    | No file  | `cb42159686d0`  |
| 497    | No file  | `cb42159686d0`  |
| 491    | No file  | `cb42159686d0`  |
| 485    | No file  | `cb42159686d0`  |
| 478    | No file  | `cb42159686d0`  |
| 472    | No file  | `cb42159686d0`  |
| 466    | No file  | `cb42159686d0`  |
| 457    | No file  | `cb42159686d0`  |
| 452    | No file  | `cb42159686d0`  |
| 449    | No file  | `cb42159686d0`  |
| 435    | No file  | `cb42159686d0`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                                   |
| ---------------------- | -------- | ------------------------------------------------------ |
| `plantzoneoffset.dbss` | Required | Maps `record_id` to byte offset and payload byte count |

All multi-byte values are little-endian unless noted otherwise.

## Layout 2

### File Layout

| Offset  | Type                             | Field         | Notes                                      |
| ------- | -------------------------------- | ------------- | ------------------------------------------ |
| `+0x00` | u32                              | record_count  | Number of records; observed `394` (2026-09-27 client: `439`) |
| `+0x04` | Plant Zone Record[record_count]  | record_stream | Variable-length records, packed back-to-back |

`(file_size - 4) / record_count` is not integral, so records must be sliced with `plantzoneoffset.dbss`.

### Plant Zone Record (variable: 31 bytes + species)

32, 34, or 37 bytes on the observed clients.

| Offset  | Type | Field                | Notes                                                                    |
| ------- | ---- | -------------------- | ------------------------------------------------------------------------ |
| `+0x00` | u32  | record_id            | `exploration.bss` node key; matches `record_id` in `plantzoneoffset.dbss` |
| `+0x04` | u8   | plant_object_kind    | `2` on every record: `ProductCategory_Farm`, see Field Names             |
| `+0x05` | u16  | max_level            | `0` on every record. Note unaligned offset                               |
| `+0x07` | u8   | is_random_recipe_level | `0` on every record                                                    |
| `+0x08` | u32  | workable_count       | `0` on every record                                                      |
| `+0x0C` | u16  | upgrade_resource     | `2` on every record                                                      |
| `+0x0E` | u8   | work_ani_type        | `gc::EWorkAniType`, see below                                            |
| `+0x0F` | u16  | productivity_upgrade_group_index | `PlantUpgradeParam_Table` index; always observed as `101`; note unaligned offset |
| `+0x11` | u16  | luck_productivity_upgrade_group_index | `PlantUpgradeParam_Table` index; always observed as `201`; note unaligned offset |
| `+0x13` | u32  | production_count     | Number of (`production_key`, `max_capacity_level`) pairs; always observed as `1`; note unaligned offset |
| `+0x17` | u16  | production_key       | `plantexchangegroup.bss` key; note unaligned offset                      |
| `+0x19` | u16  | max_capacity_level   | The sheet's `MaxCapacityLevel` minus 1; usually `0`, see below           |
| `+0x1B` | u32  | worker_species_count | Number of trailing `worker_species`; observed `1`, `3`, or `6`           |
| `+0x1F` | u8[worker_species_count] | worker_species | Worker species values, `worker_species_count` bytes; not a worker lock   |

`+0x13` to `+0x1A` is a list: the 2016 client keeps `_productionList`, a map from the exchange group key to a `ProductionInfo` with `_maxCountLevel`. Every zone lists one pair, so the offsets after it are fixed; the parser raises an error on a zone with another count. Earlier versions of this doc read `+0x17` as one u32 `production_key` with an unexplained high word; that high word is `max_capacity_level`. Earlier versions also called `work_ani_type` `variant` and `unknown_0e`.

Observed record-size distribution:

| Size | Count | `worker_species_count` | `worker_species`    | Zones                                     |
| ---- | ----- | ---------------------- | ------------------- | ----------------------------------------- |
| 32   | 2     | 1                      | `06`                | Dokkebi Forest excavation (1807, 1808)    |
| 34   | 42    | 3                      | `06 07 08`          | Land of the Morning Light production nodes |
| 37   | 350   | 6                      | `00 01 02 03 04 05` | All other zones                           |

### `plantzoneoffset.dbss`

Provides the byte ranges for records in `plantzone.dbss`.

| Offset  | Type                     | Field        | Notes                             |
| ------- | ------------------------ | ------------ | --------------------------------- |
| `+0x00` | u32                      | record_count | Must equal `plantzone.dbss` count |
| `+0x04` | Offset Row[record_count] | rows         | 12-byte rows repeated `count` times |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                             |
| ------- | ---- | ----------- | ------------------------------------------------- |
| `+0x00` | u16  | record_id   | Matches `plantzone.dbss` record `+0x00`           |
| `+0x02` | u16  | unknown_02  | Always `0`                                        |
| `+0x04` | u32  | data_offset | Absolute byte offset into `plantzone.dbss`        |
| `+0x08` | u32  | data_size   | Record payload byte count: `32`, `34`, or `37`    |

Offset rows are not sorted by `data_offset`, but sorted rows cover every byte from `plantzone.dbss +0x04` through EOF with no gaps or overlaps. The parser reads `record_id` and `unknown_02` as one u32 (`parse_bare_u32_offset_rows()`).

## Layout 1

On client 1784 a Plant Zone Record was 27 bytes: it ended after
`max_capacity_level`, without `worker_species_count` and `worker_species`.
Only the Plant Zone Record differs from Layout 2; every offset row's
`data_size` is `27`. On client 1784 the file holds 309 records.

### Plant Zone Record (27 bytes)

| Offset  | Type | Field                                 | Notes |
| ------- | ---- | ------------------------------------- | ----- |
| `+0x00` | u32  | record_id                             |       |
| `+0x04` | u8   | plant_object_kind                     |       |
| `+0x05` | u16  | max_level                             |       |
| `+0x07` | u8   | is_random_recipe_level                |       |
| `+0x08` | u32  | workable_count                        |       |
| `+0x0C` | u16  | upgrade_resource                      |       |
| `+0x0E` | u8   | work_ani_type                         |       |
| `+0x0F` | u16  | productivity_upgrade_group_index      |       |
| `+0x11` | u16  | luck_productivity_upgrade_group_index |       |
| `+0x13` | u32  | production_count                      |       |
| `+0x17` | u16  | production_key                        |       |
| `+0x19` | u16  | max_capacity_level                    |       |

## `worker_species` Values

The same byte is the last field of every [`plantworker.bss`](../bss/plantworker_bss.md) record from client 2142 on. Names below come from the LOC type 6 names of the workers carrying each value; the client enum for this byte was not found in `global_define_cpp_enum.luac`.

| Value | Workers                                                  |
| ----- | -------------------------------------------------------- |
| 0     | Goblin workers (plus named special workers such as Torres, Darifu) |
| 1     | Human workers (plus Demibeast workers)                   |
| 2     | Giant workers                                            |
| 3     | Papu workers                                             |
| 4     | Fadus workers                                            |
| 5     | Dwarf workers                                            |
| 6     | Dokkebi workers                                          |
| 7     | Dolswe workers                                           |
| 8     | Shellfolk workers                                        |

The handler shows the list in the Worker Race column, named in the user's
language with the race word of the worker names (`Goblinarbeiter`, `Ouvrier
gobelin`). The header is the client's own text for the race choice in the worker
hire window. A value without a name shows as its number.

The files hold no value for "any worker". The list is empty on every zone of
clients 2142 to 2163, before the client filled it, and the column shows `-`
there and on Layout 1, which has no list.

## `work_ani_type` Values

Names from `gc::EWorkAniType` of the 2016 client's debug symbols. On client 3473 the zones use `0` to `4`; the `exploration.bss` `node_kind` of each zone's node, counted per value:

| Value | Name         | Zones | Node kinds |
| ----- | ------------ | ----- | ---------- |
| 0     | Mining       | 84    | Quarry 79, MonopolyFarm 3, Excavation 1, Logging 1 |
| 1     | Gather       | 80    | Collect 46, Farm 15, Excavation 12, MonopolyFarm 4, Logging 2, Craft 1 |
| 2     | Cultivation  | 63    | Farm 35, Collect 13, MonopolyFarm 11, Quarry 2, Logging 2 |
| 3     | Logging      | 77    | Logging 73, Excavation 3, Quarry 1 |
| 4     | Making       | 135   | FishTrap 41, Excavation 34, MonopolyFarm 25, Finance 24, Craft 7, MinorFinance 2, Logging 1, Quarry 1 |
| 5     | Architecture | 0     | |
| 6     | Hide         | 0     | |
| 7     | HouseParty   | 0     | |
| 8     | Breeding     | 0     | |

The value does not follow the node kind: Farm nodes split between Gather and Cultivation, and Excavation nodes fall under four of the five.

## `max_capacity_level` Values

On client 3473, `max_capacity_level` is `0` on 420 zones and `1` to `7` on 19 (`node_kind` MonopolyFarm 15, Quarry 2, Collect 1, Excavation 1):

| `max_capacity_level` | Zones |
| -------------------- | ----- |
| `0`                  | 420   |
| `1`                  | 3     |
| `2`                  | 6     |
| `3`                  | 2     |
| `4`                  | 2     |
| `5`                  | 2     |
| `6`                  | 2     |
| `7`                  | 2     |

It counts up across consecutive Specialties (MonopolyFarm) node keys: 104-110 (Balenos farms such as Bartali, Finto and Wale Farm) carry `1`-`7`, and 613-619 (Calpheon farms such as Falres Dirt and Dias Farm) carry `1`-`7` again. All `production_key` values are `plantexchangegroup.bss` keys; read together with `max_capacity_level` as a u32, the 19 non-zero ones are not.

## Production Item Chain

```text
production_key -> plantexchangegroup.bss production_key (+0x00)
plantexchangegroup.bss first exchange_keys slot (+0x06) -> itemexchangesource.bss key
itemexchangesource.bss product_drop_key, luck_drop_key -> itemmaingroup.bss group_id
itemmaingroup.bss subgroup keys -> itemsubgroup.dbss entries -> item_key & 0xFFFFFF -> item name (LOC type 0)
```

The tables are documented in [plantexchangegroup_bss.md](../bss/plantexchangegroup_bss.md), [itemexchangesource_bss.md](../bss/itemexchangesource_bss.md), [itemmaingroup_bss.md](../bss/itemmaingroup_bss.md) and [itemsubgroup_dbss.md](itemsubgroup_dbss.md); row counts for the chain are in [`plantexchangegroup.bss` Field Names](../bss/plantexchangegroup_bss.md#field-names). The Produced Items column shows the product drop group, read from the `PRODUCTION_ITEMS` lookup index (see `docs/handler.md`), and the Luck Drops column the luck drop group, read from `PRODUCTION_LUCK_ITEMS`.

Example: zone 2050 (Lumbering) -> production key 1928 -> exchange 42356 -> product group 42356 -> subgroup 42356 -> Elder Tree Timber, Bloody Tree Knot, Elder Tree Sap. On client 3474 all 439 zones resolve to items, and 370 of them also have a luck drop group with items.

Earlier versions of the handler read `+0x06` as an `itemsubgroup.dbss` key, which left 36 zones without items: their exchange key has no subgroup of the same number. All 36 resolve through the exchange. Zone 2051 `Fish Drying Yard` (production key 1929, exchange 45018) is one of them: the exchange drops group 44064 (4 items) with luck group 41165 (2 items), the 4 items plus 2 lucky drops the zone produces in game.

## Field Names

The names of `work_ani_type`, `productivity_upgrade_group_index`, `luck_productivity_upgrade_group_index`, `production_key` and `max_capacity_level` follow the `PlantZone_Table` and `PlantZoneWorking_Table` sheets of the version 1784 server datasheets (columns `WorkAniType`, `ProductivityUpgradeGroupIndex`, `LuckProductivityUpgradeGroupIndex`, `ExchangeGroupIndex`, `MaxCapacityLevel`) and the same tables of the version 519 server emulator. Matched by value over the zone keys (`WaypointKey`) each shares with client 3473:

| Column | Field | Equal (client 1784, 304 keys) | Equal (client 519, 288 keys) |
| ------ | ----- | ------------------------ | ------------------------ |
| `WorkAniType` | `work_ani_type` | 303 | 273 |
| `ExchangeGroupIndex` | `production_key` | 293 | 277 |
| `MaxCapacityLevel` | `max_capacity_level` + 1 | 304 | 288 |

Both sheets store `101` and `201` in the two upgrade-group columns on every row, and `PlantUpgradeParam_Table` has rows with index `101` and `201`. The client Lua enum `CppEnums.PlantZoneLevelType` (`global_define_cpp_enum.luac`) has the two matching levels, `ePlantZoneLevelType_GeneralEfficiency` (`0`) and `ePlantZoneLevelType_LuckEfficiency` (`1`); no other Lua file uses it. The 2016 client (build of 2016-01-11) ships with debug symbols: `gc::PlantZoneStaticStatus` holds `_productCategory`, `_workAniType`, `_productivityParamKey`, `_luckProductivityParamKey` and `_productionList` in this order, the order of `+0x0E` to `+0x1A` here; `GameCommonParameterLoaderFromExcel::LoadPlantZoneStaticInformation` reads `WorkAniType` into `_workAniType` and the two upgrade-group columns into the two param keys. `_productionList` maps the exchange group key to `_maxCountLevel`, filled from `PlantZoneWorking_Table`.

The five fields from `+0x04` to `+0x0D` are the `PlantZone_Table` columns `PlantObjectKind`, `MaxLevel`, `isRandomRecipeLevel`, `WorkableCount` and `UpgradeResource`. Each holds one value on every sheet row and every record, so the values alone fix no order. I checked the order and the widths in the game code of client 1784. The 2016 struct calls them `_productCategory` (`2` is `ProductCategory_Farm`), `_maxLevel`, `_workableCountMax` and `_upgradeResourceKey`.

The file has no field for `ContentsGroupKey` (10 distinct values in the bexcel). A private server's own `plantzone.dbss` (client 1784) has 309 zones of 27 bytes each: the same fields up to `max_capacity_level`, with no worker species list.

## Notes

- `plantzone.dbss` and `plantzoneoffset.dbss` both report `394` records.
- The offset table's `record_id` equals the record payload's first u32 for all records.
- `worker_species_count` always equals the number of trailing bytes.
- Every `record_id` is an `exploration.bss` sub-node (`is_sub_node=1`) of a production kind; only three production sub-nodes have no plant zone (1564 Specialties and the disabled `UnKnown` records 1831 and 1839).
- The reference project reports 425 plant zones with 389 resolving to items; reading `+0x06` of `plantexchangegroup.bss` as a subgroup key, the client file had 394 zones with 358 resolving, and the same 36 unresolved. The exchange chain resolves all of them (see Production Item Chain).
- Worker output quantities are not identified in these tables. The luck bonus drops are the luck drop group of the production key's exchange (see Production Item Chain).

## Open Questions

### What `max_capacity_level` Controls

It is `1` to `7` only on 19 zones, mostly consecutive Specialties nodes. The version 519 server emulator loads `MaxCapacityLevel` into `PlantZoneWorkingT` but never reads it back, and the client Lua has no getter for it.

### What `worker_species` Controls

It is not a per-zone worker lock. In game, which worker types can be hired is
set per town, and any hired worker can work any node connected to its town
(I checked in game, 2026-09-27). The list still differs by region: 350
zones list the six base species (Goblin to Dwarf), the 42 Land of the Morning
Light zones only Dokkebi, Dolswe and Shellfolk, and the two Dokkebi Forest
excavation zones only Dokkebi. The values match the `plantworker.bss` species
byte, but what the client uses the list for (a bonus, a default, a leftover
restriction) is unknown.
