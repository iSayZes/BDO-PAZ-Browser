# `plantexchangegroup.bss` Format

## Purpose

Worker production groups. Each row is one production key: `plantzone.dbss` points at it from `production_key`, and the row names the [`itemexchangesource.bss`](itemexchangesource_bss.md) exchange the node works, whose product and luck drop groups list the items it produces. Each row also carries a Korean label of the form "node - work type".

The row size and the join fields match [iDevelopThings/bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor) (`FORMATS.md`, "Worker-production item tables"), which leaves the `+0x5A` tail unmapped; it is the label's string table index.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes  | Records                  | Row bytes                |
| ------ | -------------- | ------------------------ | ------ | ------------------------ | ------------------------ |
| 3      | 2726 and later | `plantexchangegroup.bss` | 45,631 | 403 Production Group Row | 94                       |
| 2      | 805 to 2717    | `plantexchangegroup.bss` | 24,665 | 350 Production Group Row | 52                       |
| 1      | 435 to 794     | `plantexchangegroup.bss` | 19,152 | 252 Production Group Row | 66 to 106, 76 on average |

| Layout | File                     | Known             | Unknown    |
| ------ | ------------------------ | ----------------- | ---------- |
| 3      | `plantexchangegroup.bss` | 45,631 B (100.0%) | 0 B (0.0%) |
| 2      | `plantexchangegroup.bss` | 24,665 B (100.0%) | 0 B (0.0%) |
| 1      | `plantexchangegroup.bss` | 19,152 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `a744e3621fd5`  |
| 3561   | Layout 3 | `a744e3621fd5`  |
| 3537   | Layout 3 | `a744e3621fd5`  |
| 3483   | Layout 3 | `a744e3621fd5`  |
| 3482   | Layout 3 | `a744e3621fd5`  |
| 3474   | Layout 3 | `a744e3621fd5`  |
| 3473   | Layout 3 | `a744e3621fd5`  |
| 3464   | Layout 3 | `a744e3621fd5`  |
| 3458   | Layout 3 | `a744e3621fd5`  |
| 3454   | Layout 3 | `a744e3621fd5`  |
| 3444   | Layout 3 | `a744e3621fd5`  |
| 3435   | Layout 3 | `a744e3621fd5`  |
| 3426   | Layout 3 | `a744e3621fd5`  |
| 3418   | Layout 3 | `a744e3621fd5`  |
| 3412   | Layout 3 | `a744e3621fd5`  |
| 3402   | Layout 3 | `a744e3621fd5`  |
| 3396   | Layout 3 | `a744e3621fd5`  |
| 3387   | Layout 3 | `a744e3621fd5`  |
| 3381   | Layout 3 | `a744e3621fd5`  |
| 3373   | Layout 3 | `a744e3621fd5`  |
| 3364   | Layout 3 | `a744e3621fd5`  |
| 3356   | Layout 3 | `a744e3621fd5`  |
| 3349   | Layout 3 | `a744e3621fd5`  |
| 3342   | Layout 3 | `a744e3621fd5`  |
| 3335   | Layout 3 | `a744e3621fd5`  |
| 3326   | Layout 3 | `a744e3621fd5`  |
| 3321   | Layout 3 | `a744e3621fd5`  |
| 3314   | Layout 3 | `a744e3621fd5`  |
| 3303   | Layout 3 | `a744e3621fd5`  |
| 3302   | Layout 3 | `a744e3621fd5`  |
| 3293   | Layout 3 | `a744e3621fd5`  |
| 3283   | Layout 3 | `a744e3621fd5`  |
| 3275   | Layout 3 | `a744e3621fd5`  |
| 3267   | Layout 3 | `a744e3621fd5`  |
| 3258   | Layout 3 | `a744e3621fd5`  |
| 3251   | Layout 3 | `a744e3621fd5`  |
| 3242   | Layout 3 | `a744e3621fd5`  |
| 3235   | Layout 3 | `a744e3621fd5`  |
| 3229   | Layout 3 | `a744e3621fd5`  |
| 3212   | Layout 3 | `a744e3621fd5`  |
| 3203   | Layout 3 | `a744e3621fd5`  |
| 3193   | Layout 3 | `a744e3621fd5`  |
| 3186   | Layout 3 | `a744e3621fd5`  |
| 3177   | Layout 3 | `a744e3621fd5`  |
| 3169   | Layout 3 | `a744e3621fd5`  |
| 3158   | Layout 3 | `a744e3621fd5`  |
| 3151   | Layout 3 | `a744e3621fd5`  |
| 3144   | Layout 3 | `a744e3621fd5`  |
| 3133   | Layout 3 | `a744e3621fd5`  |
| 3125   | Layout 3 | `a744e3621fd5`  |
| 3118   | Layout 3 | `a744e3621fd5`  |
| 3111   | Layout 3 | `a744e3621fd5`  |
| 3103   | Layout 3 | `a744e3621fd5`  |
| 3095   | Layout 3 | `a744e3621fd5`  |
| 3086   | Layout 3 | `a744e3621fd5`  |
| 3072   | Layout 3 | `a744e3621fd5`  |
| 3062   | Layout 3 | `a744e3621fd5`  |
| 3052   | Layout 3 | `a744e3621fd5`  |
| 3045   | Layout 3 | `a744e3621fd5`  |
| 3037   | Layout 3 | `a744e3621fd5`  |
| 3030   | Layout 3 | `a744e3621fd5`  |
| 3021   | Layout 3 | `a744e3621fd5`  |
| 3012   | Layout 3 | `a744e3621fd5`  |
| 3002   | Layout 3 | `a744e3621fd5`  |
| 2995   | Layout 3 | `a744e3621fd5`  |
| 2987   | Layout 3 | `a744e3621fd5`  |
| 2978   | Layout 3 | `a744e3621fd5`  |
| 2970   | Layout 3 | `a744e3621fd5`  |
| 2959   | Layout 3 | `a744e3621fd5`  |
| 2951   | Layout 3 | `a744e3621fd5`  |
| 2942   | Layout 3 | `a744e3621fd5`  |
| 2935   | Layout 3 | `a744e3621fd5`  |
| 2932   | Layout 3 | `a744e3621fd5`  |
| 2923   | Layout 3 | `a744e3621fd5`  |
| 2919   | Layout 3 | `a744e3621fd5`  |
| 2907   | Layout 3 | `a744e3621fd5`  |
| 2900   | Layout 3 | `a744e3621fd5`  |
| 2891   | Layout 3 | `a744e3621fd5`  |
| 2882   | Layout 3 | `a744e3621fd5`  |
| 2872   | Layout 3 | `a744e3621fd5`  |
| 2863   | Layout 3 | `a744e3621fd5`  |
| 2855   | Layout 3 | `a744e3621fd5`  |
| 2849   | Layout 3 | `a744e3621fd5`  |
| 2844   | Layout 3 | `a744e3621fd5`  |
| 2834   | Layout 3 | `a744e3621fd5`  |
| 2825   | Layout 3 | `a744e3621fd5`  |
| 2819   | Layout 3 | `a744e3621fd5`  |
| 2811   | Layout 3 | `a744e3621fd5`  |
| 2803   | Layout 3 | `a744e3621fd5`  |
| 2794   | Layout 3 | `a744e3621fd5`  |
| 2783   | Layout 3 | `a744e3621fd5`  |
| 2774   | Layout 3 | `a744e3621fd5`  |
| 2765   | Layout 3 | `a744e3621fd5`  |
| 2756   | Layout 3 | `a744e3621fd5`  |
| 2750   | Layout 3 | `a744e3621fd5`  |
| 2743   | Layout 3 | `a744e3621fd5`  |
| 2736   | Layout 3 | `a744e3621fd5`  |
| 2726   | Layout 3 | `a744e3621fd5`  |
| 2717   | Layout 2 | `a744e3621fd5`  |
| 2709   | Layout 2 | `a744e3621fd5`  |
| 2703   | Layout 2 | `a744e3621fd5`  |
| 2695   | Layout 2 | `a744e3621fd5`  |
| 2684   | Layout 2 | `a744e3621fd5`  |
| 2672   | Layout 2 | `a744e3621fd5`  |
| 2665   | Layout 2 | `a744e3621fd5`  |
| 2657   | Layout 2 | `a744e3621fd5`  |
| 2649   | Layout 2 | `a744e3621fd5`  |
| 2644   | Layout 2 | `a744e3621fd5`  |
| 2637   | Layout 2 | `a744e3621fd5`  |
| 2629   | Layout 2 | `a744e3621fd5`  |
| 2619   | Layout 2 | `a744e3621fd5`  |
| 2612   | Layout 2 | `a744e3621fd5`  |
| 2606   | Layout 2 | `a744e3621fd5`  |
| 2602   | Layout 2 | `a744e3621fd5`  |
| 2601   | Layout 2 | `a744e3621fd5`  |
| 2592   | Layout 2 | `a744e3621fd5`  |
| 2583   | Layout 2 | `a744e3621fd5`  |
| 2575   | Layout 2 | `a744e3621fd5`  |
| 2567   | Layout 2 | `a744e3621fd5`  |
| 2560   | Layout 2 | `a744e3621fd5`  |
| 2553   | Layout 2 | `a744e3621fd5`  |
| 2545   | Layout 2 | `a744e3621fd5`  |
| 2538   | Layout 2 | `a744e3621fd5`  |
| 2529   | Layout 2 | `a744e3621fd5`  |
| 2519   | Layout 2 | `a744e3621fd5`  |
| 2513   | Layout 2 | `a744e3621fd5`  |
| 2510   | Layout 2 | `a744e3621fd5`  |
| 2507   | Layout 2 | `a744e3621fd5`  |
| 2503   | Layout 2 | `a744e3621fd5`  |
| 2498   | Layout 2 | `a744e3621fd5`  |
| 2492   | Layout 2 | `a744e3621fd5`  |
| 2487   | Layout 2 | `a744e3621fd5`  |
| 2480   | Layout 2 | `a744e3621fd5`  |
| 2474   | Layout 2 | `a744e3621fd5`  |
| 2468   | Layout 2 | `a744e3621fd5`  |
| 2460   | Layout 2 | `a744e3621fd5`  |
| 2453   | Layout 2 | `a744e3621fd5`  |
| 2444   | Layout 2 | `a744e3621fd5`  |
| 2438   | Layout 2 | `a744e3621fd5`  |
| 2434   | Layout 2 | `a744e3621fd5`  |
| 2429   | Layout 2 | `a744e3621fd5`  |
| 2421   | Layout 2 | `a744e3621fd5`  |
| 2414   | Layout 2 | `a744e3621fd5`  |
| 2407   | Layout 2 | `a744e3621fd5`  |
| 2401   | Layout 2 | `a744e3621fd5`  |
| 2397   | Layout 2 | `a744e3621fd5`  |
| 2393   | Layout 2 | `a744e3621fd5`  |
| 2384   | Layout 2 | `a744e3621fd5`  |
| 2378   | Layout 2 | `a744e3621fd5`  |
| 2372   | Layout 2 | `a744e3621fd5`  |
| 2358   | Layout 2 | `a744e3621fd5`  |
| 2352   | Layout 2 | `a744e3621fd5`  |
| 2347   | Layout 2 | `a744e3621fd5`  |
| 2343   | Layout 2 | `a744e3621fd5`  |
| 2335   | Layout 2 | `a744e3621fd5`  |
| 2327   | Layout 2 | `a744e3621fd5`  |
| 2324   | Layout 2 | `a744e3621fd5`  |
| 2319   | Layout 2 | `a744e3621fd5`  |
| 2313   | Layout 2 | `a744e3621fd5`  |
| 2308   | Layout 2 | `a744e3621fd5`  |
| 2302   | Layout 2 | `a744e3621fd5`  |
| 2295   | Layout 2 | `a744e3621fd5`  |
| 2290   | Layout 2 | `a744e3621fd5`  |
| 2284   | Layout 2 | `a744e3621fd5`  |
| 2276   | Layout 2 | `a744e3621fd5`  |
| 2269   | Layout 2 | `a744e3621fd5`  |
| 2259   | Layout 2 | `a744e3621fd5`  |
| 2250   | Layout 2 | `a744e3621fd5`  |
| 2243   | Layout 2 | `a744e3621fd5`  |
| 2235   | Layout 2 | `a744e3621fd5`  |
| 2229   | Layout 2 | `a744e3621fd5`  |
| 2224   | Layout 2 | `a744e3621fd5`  |
| 2218   | Layout 2 | `a744e3621fd5`  |
| 2215   | Layout 2 | `a744e3621fd5`  |
| 2207   | Layout 2 | `a744e3621fd5`  |
| 2203   | Layout 2 | `a744e3621fd5`  |
| 2196   | Layout 2 | `a744e3621fd5`  |
| 2192   | Layout 2 | `a744e3621fd5`  |
| 2189   | Layout 2 | `a744e3621fd5`  |
| 2183   | Layout 2 | `a744e3621fd5`  |
| 2179   | Layout 2 | `a744e3621fd5`  |
| 2171   | Layout 2 | `a744e3621fd5`  |
| 2163   | Layout 2 | `a744e3621fd5`  |
| 2156   | Layout 2 | `a744e3621fd5`  |
| 2151   | Layout 2 | `a744e3621fd5`  |
| 2147   | Layout 2 | `a744e3621fd5`  |
| 2142   | Layout 2 | `a744e3621fd5`  |
| 2138   | Layout 2 | `a744e3621fd5`  |
| 2134   | Layout 2 | `a744e3621fd5`  |
| 2130   | Layout 2 | `a744e3621fd5`  |
| 2122   | Layout 2 | `a744e3621fd5`  |
| 2107   | Layout 2 | `a744e3621fd5`  |
| 2098   | Layout 2 | `a744e3621fd5`  |
| 2089   | Layout 2 | `a744e3621fd5`  |
| 2081   | Layout 2 | `a744e3621fd5`  |
| 2073   | Layout 2 | `a744e3621fd5`  |
| 2067   | Layout 2 | `a744e3621fd5`  |
| 2063   | Layout 2 | `a744e3621fd5`  |
| 2059   | Layout 2 | `a744e3621fd5`  |
| 2052   | Layout 2 | `a744e3621fd5`  |
| 2044   | Layout 2 | `a744e3621fd5`  |
| 2039   | Layout 2 | `a744e3621fd5`  |
| 2032   | Layout 2 | `a744e3621fd5`  |
| 2025   | Layout 2 | `a744e3621fd5`  |
| 2011   | Layout 2 | `a744e3621fd5`  |
| 2005   | Layout 2 | `a744e3621fd5`  |
| 2000   | Layout 2 | `a744e3621fd5`  |
| 1996   | Layout 2 | `a744e3621fd5`  |
| 1991   | Layout 2 | `a744e3621fd5`  |
| 1985   | Layout 2 | `a744e3621fd5`  |
| 1980   | Layout 2 | `a744e3621fd5`  |
| 1969   | Layout 2 | `a744e3621fd5`  |
| 1964   | Layout 2 | `a744e3621fd5`  |
| 1958   | Layout 2 | `a744e3621fd5`  |
| 1950   | Layout 2 | `a744e3621fd5`  |
| 1945   | Layout 2 | `a744e3621fd5`  |
| 1937   | Layout 2 | `a744e3621fd5`  |
| 1933   | Layout 2 | `a744e3621fd5`  |
| 1927   | Layout 2 | `a744e3621fd5`  |
| 1921   | Layout 2 | `a744e3621fd5`  |
| 1914   | Layout 2 | `a744e3621fd5`  |
| 1908   | Layout 2 | `a744e3621fd5`  |
| 1897   | Layout 2 | `a744e3621fd5`  |
| 1892   | Layout 2 | `a744e3621fd5`  |
| 1886   | Layout 2 | `a744e3621fd5`  |
| 1881   | Layout 2 | `a744e3621fd5`  |
| 1871   | Layout 2 | `a744e3621fd5`  |
| 1866   | Layout 2 | `a744e3621fd5`  |
| 1862   | Layout 2 | `a744e3621fd5`  |
| 1854   | Layout 2 | `a744e3621fd5`  |
| 1846   | Layout 2 | `a744e3621fd5`  |
| 1838   | Layout 2 | `a744e3621fd5`  |
| 1832   | Layout 2 | `a744e3621fd5`  |
| 1826   | Layout 2 | `a744e3621fd5`  |
| 1822   | Layout 2 | `a744e3621fd5`  |
| 1818   | Layout 2 | `a744e3621fd5`  |
| 1804   | Layout 2 | `a744e3621fd5`  |
| 1794   | Layout 2 | `a744e3621fd5`  |
| 1790   | Layout 2 | `a744e3621fd5`  |
| 1784   | Layout 2 | `a744e3621fd5`  |
| 1774   | Layout 2 | `a744e3621fd5`  |
| 1771   | Layout 2 | `a744e3621fd5`  |
| 1762   | Layout 2 | `a744e3621fd5`  |
| 1759   | Layout 2 | `a744e3621fd5`  |
| 1754   | Layout 2 | `a744e3621fd5`  |
| 1749   | Layout 2 | `a744e3621fd5`  |
| 1743   | Layout 2 | `a744e3621fd5`  |
| 1737   | Layout 2 | `a744e3621fd5`  |
| 1731   | Layout 2 | `a744e3621fd5`  |
| 1725   | Layout 2 | `a744e3621fd5`  |
| 1717   | Layout 2 | `a744e3621fd5`  |
| 1710   | Layout 2 | `a744e3621fd5`  |
| 1704   | Layout 2 | `a744e3621fd5`  |
| 1698   | Layout 2 | `a744e3621fd5`  |
| 1690   | Layout 2 | `a744e3621fd5`  |
| 1685   | Layout 2 | `a744e3621fd5`  |
| 1680   | Layout 2 | `a744e3621fd5`  |
| 1674   | Layout 2 | `a744e3621fd5`  |
| 1668   | Layout 2 | `a744e3621fd5`  |
| 1659   | Layout 2 | `a744e3621fd5`  |
| 1649   | Layout 2 | `a744e3621fd5`  |
| 1642   | Layout 2 | `a744e3621fd5`  |
| 1636   | Layout 2 | `a744e3621fd5`  |
| 1628   | Layout 2 | `a744e3621fd5`  |
| 1622   | Layout 2 | `a744e3621fd5`  |
| 1614   | Layout 2 | `a744e3621fd5`  |
| 1608   | Layout 2 | `a744e3621fd5`  |
| 1602   | Layout 2 | `a744e3621fd5`  |
| 1598   | Layout 2 | `a744e3621fd5`  |
| 1594   | Layout 2 | `a744e3621fd5`  |
| 1590   | Layout 2 | `a744e3621fd5`  |
| 1587   | Layout 2 | `a744e3621fd5`  |
| 1584   | Layout 2 | `a744e3621fd5`  |
| 1579   | Layout 2 | `a744e3621fd5`  |
| 1572   | Layout 2 | `a744e3621fd5`  |
| 1565   | Layout 2 | `a744e3621fd5`  |
| 1559   | Layout 2 | `a744e3621fd5`  |
| 1554   | Layout 2 | `a744e3621fd5`  |
| 1547   | Layout 2 | `a744e3621fd5`  |
| 1537   | Layout 2 | `a744e3621fd5`  |
| 1529   | Layout 2 | `a744e3621fd5`  |
| 1524   | Layout 2 | `a744e3621fd5`  |
| 1519   | Layout 2 | `a744e3621fd5`  |
| 1509   | Layout 2 | `a744e3621fd5`  |
| 1506   | Layout 2 | `a744e3621fd5`  |
| 1504   | Layout 2 | `a744e3621fd5`  |
| 1500   | Layout 2 | `a744e3621fd5`  |
| 1493   | Layout 2 | `a744e3621fd5`  |
| 1489   | Layout 2 | `a744e3621fd5`  |
| 1485   | Layout 2 | `a744e3621fd5`  |
| 1481   | Layout 2 | `a744e3621fd5`  |
| 1474   | Layout 2 | `a744e3621fd5`  |
| 1466   | Layout 2 | `a744e3621fd5`  |
| 1462   | Layout 2 | `a744e3621fd5`  |
| 1459   | Layout 2 | `a744e3621fd5`  |
| 1453   | Layout 2 | `a744e3621fd5`  |
| 1450   | Layout 2 | `a744e3621fd5`  |
| 1445   | Layout 2 | `a744e3621fd5`  |
| 1439   | Layout 2 | `a744e3621fd5`  |
| 1433   | Layout 2 | `a744e3621fd5`  |
| 1430   | Layout 2 | `a744e3621fd5`  |
| 1426   | Layout 2 | `a744e3621fd5`  |
| 1421   | Layout 2 | `a744e3621fd5`  |
| 1417   | Layout 2 | `a744e3621fd5`  |
| 1416   | Layout 2 | `a744e3621fd5`  |
| 1409   | Layout 2 | `a744e3621fd5`  |
| 1405   | Layout 2 | `a744e3621fd5`  |
| 1401   | Layout 2 | `a744e3621fd5`  |
| 1396   | Layout 2 | `a744e3621fd5`  |
| 1391   | Layout 2 | `a744e3621fd5`  |
| 1390   | Layout 2 | `a744e3621fd5`  |
| 1386   | Layout 2 | `a744e3621fd5`  |
| 1381   | Layout 2 | `a744e3621fd5`  |
| 1379   | Layout 2 | `a744e3621fd5`  |
| 1372   | Layout 2 | `a744e3621fd5`  |
| 1366   | Layout 2 | `a744e3621fd5`  |
| 1364   | Layout 2 | `a744e3621fd5`  |
| 1363   | Layout 2 | `a744e3621fd5`  |
| 1360   | Layout 2 | `a744e3621fd5`  |
| 1358   | Layout 2 | `a744e3621fd5`  |
| 1355   | Layout 2 | `a744e3621fd5`  |
| 1351   | Layout 2 | `a744e3621fd5`  |
| 1348   | Layout 2 | `a744e3621fd5`  |
| 1346   | Layout 2 | `a744e3621fd5`  |
| 1341   | Layout 2 | `a744e3621fd5`  |
| 1340   | Layout 2 | `a744e3621fd5`  |
| 1338   | Layout 2 | `a744e3621fd5`  |
| 1335   | Layout 2 | `a744e3621fd5`  |
| 1333   | Layout 2 | `a744e3621fd5`  |
| 1329   | Layout 2 | `a744e3621fd5`  |
| 1327   | Layout 2 | `a744e3621fd5`  |
| 1324   | Layout 2 | `a744e3621fd5`  |
| 1321   | Layout 2 | `a744e3621fd5`  |
| 1319   | Layout 2 | `a744e3621fd5`  |
| 1318   | Layout 2 | `a744e3621fd5`  |
| 1316   | Layout 2 | `a744e3621fd5`  |
| 1313   | Layout 2 | `a744e3621fd5`  |
| 1311   | Layout 2 | `a744e3621fd5`  |
| 1309   | Layout 2 | `a744e3621fd5`  |
| 1304   | Layout 2 | `a744e3621fd5`  |
| 1292   | Layout 2 | `a744e3621fd5`  |
| 1286   | Layout 2 | `a744e3621fd5`  |
| 1280   | Layout 2 | `a744e3621fd5`  |
| 1276   | Layout 2 | `a744e3621fd5`  |
| 1267   | Layout 2 | `a744e3621fd5`  |
| 1261   | Layout 2 | `a744e3621fd5`  |
| 1256   | Layout 2 | `a744e3621fd5`  |
| 1250   | Layout 2 | `a744e3621fd5`  |
| 1246   | Layout 2 | `a744e3621fd5`  |
| 1239   | Layout 2 | `a744e3621fd5`  |
| 1230   | Layout 2 | `a744e3621fd5`  |
| 1226   | Layout 2 | `a744e3621fd5`  |
| 1220   | Layout 2 | `a744e3621fd5`  |
| 1217   | Layout 2 | `a744e3621fd5`  |
| 1211   | Layout 2 | `a744e3621fd5`  |
| 1210   | Layout 2 | `a744e3621fd5`  |
| 1208   | Layout 2 | `a744e3621fd5`  |
| 1203   | Layout 2 | `a744e3621fd5`  |
| 1197   | Layout 2 | `a744e3621fd5`  |
| 1194   | Layout 2 | `a744e3621fd5`  |
| 1192   | Layout 2 | `a744e3621fd5`  |
| 1187   | Layout 2 | `a744e3621fd5`  |
| 1183   | Layout 2 | `a744e3621fd5`  |
| 1177   | Layout 2 | `a744e3621fd5`  |
| 1173   | Layout 2 | `a744e3621fd5`  |
| 1167   | Layout 2 | `a744e3621fd5`  |
| 1164   | Layout 2 | `a744e3621fd5`  |
| 1156   | Layout 2 | `a744e3621fd5`  |
| 1149   | Layout 2 | `a744e3621fd5`  |
| 1144   | Layout 2 | `a744e3621fd5`  |
| 1137   | Layout 2 | `a744e3621fd5`  |
| 1132   | Layout 2 | `a744e3621fd5`  |
| 1127   | Layout 2 | `a744e3621fd5`  |
| 1122   | Layout 2 | `a744e3621fd5`  |
| 1118   | Layout 2 | `a744e3621fd5`  |
| 1114   | Layout 2 | `a744e3621fd5`  |
| 1109   | Layout 2 | `a744e3621fd5`  |
| 1102   | Layout 2 | `a744e3621fd5`  |
| 1096   | Layout 2 | `a744e3621fd5`  |
| 1088   | Layout 2 | `a744e3621fd5`  |
| 1081   | Layout 2 | `a744e3621fd5`  |
| 1076   | Layout 2 | `a744e3621fd5`  |
| 1069   | Layout 2 | `a744e3621fd5`  |
| 1064   | Layout 2 | `a744e3621fd5`  |
| 1058   | Layout 2 | `a744e3621fd5`  |
| 1051   | Layout 2 | `a744e3621fd5`  |
| 1044   | Layout 2 | `a744e3621fd5`  |
| 1036   | Layout 2 | `a744e3621fd5`  |
| 1026   | Layout 2 | `a744e3621fd5`  |
| 1016   | Layout 2 | `a744e3621fd5`  |
| 1009   | Layout 2 | `a744e3621fd5`  |
| 1005   | Layout 2 | `a744e3621fd5`  |
| 1000   | Layout 2 | `a744e3621fd5`  |
| 998    | Layout 2 | `a744e3621fd5`  |
| 990    | Layout 2 | `a744e3621fd5`  |
| 979    | Layout 2 | `a744e3621fd5`  |
| 972    | Layout 2 | `a744e3621fd5`  |
| 963    | Layout 2 | `a744e3621fd5`  |
| 955    | Layout 2 | `a744e3621fd5`  |
| 946    | Layout 2 | `a744e3621fd5`  |
| 938    | Layout 2 | `a744e3621fd5`  |
| 927    | Layout 2 | `a744e3621fd5`  |
| 911    | Layout 2 | `a744e3621fd5`  |
| 904    | Layout 2 | `a744e3621fd5`  |
| 899    | Layout 2 | `a744e3621fd5`  |
| 894    | Layout 2 | `a744e3621fd5`  |
| 885    | Layout 2 | `a744e3621fd5`  |
| 879    | Layout 2 | `a744e3621fd5`  |
| 872    | Layout 2 | `a744e3621fd5`  |
| 864    | Layout 2 | `a744e3621fd5`  |
| 855    | Layout 2 | `a744e3621fd5`  |
| 853    | Layout 2 | `a744e3621fd5`  |
| 845    | Layout 2 | `a744e3621fd5`  |
| 837    | Layout 2 | `a744e3621fd5`  |
| 829    | Layout 2 | `a744e3621fd5`  |
| 822    | Layout 2 | `a744e3621fd5`  |
| 814    | Layout 2 | `a744e3621fd5`  |
| 805    | Layout 2 | `a744e3621fd5`  |
| 794    | Layout 1 | `a744e3621fd5`  |
| 787    | Layout 1 | `a744e3621fd5`  |
| 780    | Layout 1 | `a744e3621fd5`  |
| 771    | Layout 1 | `a744e3621fd5`  |
| 760    | Layout 1 | `a744e3621fd5`  |
| 748    | Layout 1 | `a744e3621fd5`  |
| 741    | Layout 1 | `a744e3621fd5`  |
| 736    | Layout 1 | `a744e3621fd5`  |
| 731    | Layout 1 | `a744e3621fd5`  |
| 723    | Layout 1 | `a744e3621fd5`  |
| 711    | Layout 1 | `a744e3621fd5`  |
| 707    | Layout 1 | `a744e3621fd5`  |
| 697    | Layout 1 | `a744e3621fd5`  |
| 689    | Layout 1 | `a744e3621fd5`  |
| 683    | Layout 1 | `a744e3621fd5`  |
| 678    | Layout 1 | `a744e3621fd5`  |
| 670    | Layout 1 | `a744e3621fd5`  |
| 661    | Layout 1 | `a744e3621fd5`  |
| 656    | Layout 1 | `a744e3621fd5`  |
| 652    | Layout 1 | `a744e3621fd5`  |
| 643    | Layout 1 | `a744e3621fd5`  |
| 637    | Layout 1 | `a744e3621fd5`  |
| 630    | Layout 1 | `a744e3621fd5`  |
| 627    | Layout 1 | `a744e3621fd5`  |
| 621    | Layout 1 | `a744e3621fd5`  |
| 617    | Layout 1 | `a744e3621fd5`  |
| 615    | Layout 1 | `a744e3621fd5`  |
| 606    | Layout 1 | `a744e3621fd5`  |
| 599    | Layout 1 | `a744e3621fd5`  |
| 592    | Layout 1 | `a744e3621fd5`  |
| 586    | Layout 1 | `a744e3621fd5`  |
| 577    | Layout 1 | `a744e3621fd5`  |
| 569    | Layout 1 | `a744e3621fd5`  |
| 561    | Layout 1 | `a744e3621fd5`  |
| 554    | Layout 1 | `a744e3621fd5`  |
| 542    | Layout 1 | `a744e3621fd5`  |
| 532    | Layout 1 | `a744e3621fd5`  |
| 531    | Layout 1 | `a744e3621fd5`  |
| 526    | Layout 1 | `a744e3621fd5`  |
| 521    | Layout 1 | `a744e3621fd5`  |
| 517    | Layout 1 | `a744e3621fd5`  |
| 510    | Layout 1 | `a744e3621fd5`  |
| 508    | Layout 1 | `a744e3621fd5`  |
| 504    | Layout 1 | `a744e3621fd5`  |
| 497    | Layout 1 | `a744e3621fd5`  |
| 491    | Layout 1 | `a744e3621fd5`  |
| 485    | Layout 1 | `a744e3621fd5`  |
| 478    | Layout 1 | `a744e3621fd5`  |
| 472    | Layout 1 | `a744e3621fd5`  |
| 466    | Layout 1 | `a744e3621fd5`  |
| 457    | Layout 1 | `a744e3621fd5`  |
| 452    | Layout 1 | `a744e3621fd5`  |
| 449    | Layout 1 | `a744e3621fd5`  |
| 435    | Layout 1 | `a744e3621fd5`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                                              |
| ---------------------- | -------- | ----------------------------------------------------------------- |
| `plantzone.dbss`       | Optional | The zones that use each production key, for the English name      |
| `plantzoneoffset.dbss` | Optional | Index into `plantzone.dbss`                                       |
| `languagedata_en.loc`  | Optional | Node names (LOC type 29) and item names (LOC type 0)              |

Each zone's parent node comes from the `NODE_PARENT` lookup index (see `docs/handler.md`), built from `exploration.bss` and the worldmap links, so the preview opens no worldmap companion. The exchange key is resolved through [`itemexchangesource.bss`](itemexchangesource_bss.md), [`itemmaingroup.bss`](itemmaingroup_bss.md) and [`itemsubgroup.dbss`](../dbss/itemsubgroup_dbss.md) (see Field Names); the preview reads the items from the `PRODUCTION_ITEMS` and `PRODUCTION_LUCK_ITEMS` lookup indexes and the exchange name from `EXCHANGE_NAME_KR` (see `docs/handler.md`) instead of opening the 3 MB and 13 MB tables as companions.

All multi-byte values are little-endian unless noted otherwise.

## Layout 3

### File Layout

PABR block with fixed 94-byte rows followed by the same counted string table and 8-byte trailer as [`npcsimply.bss`](npcsimply_bss.md).

| Offset              | Type                        | Field              | Notes                                                 |
| ------------------- | --------------------------- | ------------------ | ----------------------------------------------------- |
| `+0x00`             | char[4]                     | magic              | ASCII `PABR`                                          |
| `+0x04`             | u32                         | count              | Number of rows; `403` on the 2026-09-27 client        |
| `+0x08`             | Production Group Row[count] | rows               | 94-byte rows repeated `count` times                   |
| `rows+0x00`         | String Table                | string_table       | Counted string table, see [`npcsimply.bss` String Table](npcsimply_bss.md#string-table-variable-4-bytes--strings) |
| `string_table+0x00` | u32                         | string_table_start | Equals `8 + count * 94` (`37,890`)                    |
| `string_table+0x04` | u32                         | zero               | Always `0`                                            |

Rows are not sorted by key; the file opens with key 1775 and ends with keys 1, 31, 23, 22, 21.

### Production Group Row (94 bytes)

| Offset  | Type      | Field              | Notes                                                                   |
| ------- | --------- | ------------------ | ----------------------------------------------------------------------- |
| `+0x00` | u16       | production_key     | Join from `plantzone.dbss` `production_key`; unique, observed `1`-`2044` |
| `+0x02` | u16       | production_key_dup | Equals `production_key` on all 403 rows                                  |
| `+0x04` | u16       | last_exchange_slot | Index of the last filled `exchange_keys` slot, `0` on every row         |
| `+0x06` | u32[21]   | exchange_keys      | Item exchange keys, `itemexchangesource.bss` rows. Only the first slot is filled, the exchange key below, observed `40001`-`45019`, see Field Names |
| `+0x5A` | u32       | name_ref           | String table index of the Korean group label; unaligned                 |

`name_ref` covers every one of the 275 strings. Rows that share a label share the index (keys 1773 and 1774 are both "마지막 순례길 - 채집"). Most labels are "node - work type"; some use one phrase with no dash, such as "고대인의 석실 발굴" or "생선 건조장".

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                |
| ------- | ------------------ | ------------ | ------------------------------------ |
| `+0x00` | u32                | string_count | Number of strings                    |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries, Korean labels   |

## Layout 2

The exchange keys are u16.

### Production Group Row (52 bytes)

| Offset  | Type    | Field              | Notes                                        |
| ------- | ------- | ------------------ | -------------------------------------------- |
| `+0x00` | u16     | production_key     |                                              |
| `+0x02` | u16     | production_key_dup |                                              |
| `+0x04` | u16     | last_exchange_slot |                                              |
| `+0x06` | u16[21] | exchange_keys      |                                              |
| `+0x30` | u32     | name_ref           | String table index of the Korean group label |

## Layout 1

The file has no `PABR` frame and no string table. The label sits in the row.

### File Layout

| Offset  | Type                        | Field | Notes                    |
| ------- | --------------------------- | ----- | ------------------------ |
| `+0x00` | u32                         | count | Number of rows           |
| `+0x04` | Production Group Row[count] | rows  | See Production Group Row |

### Production Group Row (variable: 56 bytes + label)

| Offset  | Type    | Field              | Notes              |
| ------- | ------- | ------------------ | ------------------ |
| `+0x00` | u16     | production_key     |                    |
| `+0x02` | u16     | production_key_dup |                    |
| `+0x04` | u16     | last_exchange_slot |                    |
| `+0x06` | u16[21] | exchange_keys      |                    |
| `+0x30` | str16   | name               | Korean group label |

## Exchange Key Values

On client 3474, 401 of the 403 exchange keys are distinct; 42170 is shared by keys 1541 and 1542, 43165 by 1505 and 1930. Every one is an `itemexchangesource.bss` row of `exchange_type` 4 (Plant). The thousands band loosely follows the work type of the label, but every band holds exceptions, so it is not a rule:

| Band    | Mostly                                      |
| ------- | ------------------------------------------- |
| `40xxx` | Farming (재배, 농장) and crop specialties    |
| `41xxx` | Mining (채광, 광산, 광맥)                    |
| `42xxx` | Lumbering (벌목)                            |
| `43xxx` | Gathering (채집)                            |
| `44xxx` | Excavation, drying yards, finance, specialties |
| `45xxx` | Keys 1929 (통발) and 1931 (발굴)               |

The exchange key, its product drop group and that group's subgroup often share one number, but not always: 37 exchange keys have no `itemsubgroup.dbss` subgroup of the same number (client 3474). 36 of them are the exchanges of the 36 `plantzone.dbss` zones that showed no items while the handler read `+0x06` as a subgroup key; the 37th is exchange 45019 of key 1931, which no zone uses. All 37 have a product drop group.

## English Names

No LOC type holds the labels, and the EU client ships no Korean LOC to match them against. The worker manager (`new_worldmap_workmanager_plant.luac`) reads a per-group description through `ToClient_getPlantWorkableItemExchangeDescriptionByIndex` into `_workName` but never shows it; the panel shows the product's item name. The two halves of the label can be rebuilt in English from the worldmap nodes:

```text
production_key -> plantzone.dbss zone record_id (a sub-node) -> LOC type 29 "Lumbering"
zone -> NODE_PARENT (its one link in mapdata_realexplore2.bwp) -> LOC type 29 "Platerra Mountains"
1928 -> "Platerra Mountains - Lumbering"  (Korean: 플라테르 산맥 - 벌목)
```

Every one of the 439 zones is an `exploration.bss` sub-node with exactly one worldmap link (see [`*.bwp`](../other/waypoint_bwp.md)), so `NODE_PARENT` holds all of them and the preview names a zone with `node_with_parent_name()` from `_common/node.py`. A key gets a name only when every zone using it gives the same one; on client 3458 that is 365 of the 403 keys. The rest keep the Korean label: keys no zone uses (1931 and seven more), and keys shared by zones under different nodes, where the Korean label names a region instead (1231 칼페온 채집, Calpheon gathering, over Karanda Ridge and Longleaf Tree Sentry Post). The `exploration.bss` manager family was used before the links and named 324: it has no main node for some families (Godu Village, 1880) and the wrong one for Specialties 1563 (Areha Palm Forest instead of Arehaza, key 992 아레하자 마을 - 특산품). Investment banks read "Altinova - Gulabi Investment Bank" where the Korean label is only the bank name (928 굴라비 자산 관리소). The English halves follow the worldmap names, not the Korean wording: 1545 "가비냐 대분화구 - 티타늄" (titanium) becomes "Gavinya Great Crater - Mining", and 1203 "칼페온 파프리카 재배" (Calpheon paprika farming) becomes "Northern Wheat Plantation - Paprika Farming".

## Notes

- All 439 `plantzone.dbss` zones on the 2026-09-27 client resolve to a row. 8 keys are not used by any zone: 1503, 1675, 1676, 1931, 2015, 2021, 2036, 2037.
- `production_key` equals the zone's `record_id` for 157 of the 439 zones; the two are separate key spaces, and several zones share one key (1521 and 1934 are used by four zones each).
- LOC type 29 at `str_id1=production_key` gives a node name only by coincidence, when the key equals a node key; use the zone's `record_id` for the node name. That name is the sub-node, the work-type half of the label ("Lumbering", "Teff"); see English Names for the node half.
- bdo-data-extractor calls `+0x06` the "normal-output subgroup". The luck drops are not in this file: they hang off the item exchange (see Field Names).

## Field Names

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::PlantExchangeGroupStaticStatus` holds `_key`, `_isBlockedNpcWork`, `_name` and `_exchangeKeyGroup`, an array of 21 item exchange keys. The server-side `PlantExchangeGroup_Table` of the version 519 server emulator has the columns `Index`, `ExchangeGroupName`, `ExchangeKey_0` to `ExchangeKey_20` and `ContentsGroupKey`. It shares 273 production keys with client 3464; on 265 of them `ExchangeKey_0` equals `+0x06`, no other exchange key is set, and `ExchangeGroupName` equals the Korean label. The `PlantExchangeGroup_Table` sheet of the version 1784 server datasheets has the same 21 columns: `ExchangeKey_0` equals the first `exchange_keys` slot on 287 of 287 rows and the other 20 are empty on every row, as in the file.

The exchange key is the key of an [`itemexchangesource.bss`](itemexchangesource_bss.md) row (`gc::ItemExchangeSourceStaticStatus`, server `ItemExchangeSource`), not an item subgroup. That struct holds `_productItemDropKey` and `_npcWorkerDropKeyForLuck` (`product_drop_key` and `luck_drop_key` in the reader), both keys of [`itemmaingroup.bss`](itemmaingroup_bss.md) groups, and each group lists the subgroups. The client chain, which the handler follows, is:

```text
production_key -> first exchange_keys slot (+0x06)
  -> itemexchangesource.bss row -> product_drop_key, luck_drop_key
  -> itemmaingroup.bss group -> itemsubgroup.dbss subgroups -> items
1928 -> exchange 42356 -> product group 42356 (Elder Tree Timber, Bloody Tree Knot, Elder Tree Sap), luck group 44961
```

Earlier versions of the handler read `+0x06` as an `itemsubgroup.dbss` key. That gave the right items on most rows because the exchange key, its drop group and the group's subgroup often share one number, as for 1928 above. On client 3474 the chain changes this against the subgroup reading:

| Rows (client 3474) | Effect of the chain                                                        |
| ------------------ | -------------------------------------------------------------------------- |
| 37                 | Gain items where the subgroup reading found none: the 36 zones of `plantzone.dbss` Open Questions and key 1931 |
| 18                 | Get other items: 1899 "Neruda Plain - Lumbering" (exchange 42194) showed Coal and drops Acacia Timber; 12, 22 and 23 (Excavation) drop group 44013, 44023 and 44025 instead of subgroup 44012, 44022 and 44023 |
| 348                | Keep the same items                                                        |
| 335                | Gain a luck drop group with items                                          |

All 403 exchange keys have a product drop group with items, the Investment Bank rows (keys 901 to 936, 1689, 1690) included. The preview shows the exchange name and links it to its `itemexchangesource.bss` row, then the product items and the luck items.

`last_exchange_slot` is no sheet column. The game code of client 1784 starts it
at `0xFFFF`, stores the index of the last filled `ExchangeKey` slot while it
checks the row, and logs an error when an empty slot comes before a filled one.
It is `0` on every row because only `ExchangeKey_0` is filled. The sheet's
`ContentsGroupKey` has no field in the file.
