# `fairyfeedingitem.dbss` Format

## Purpose

The list of items a fairy accepts in the Growth window, with the fairy EXP one
item grants. Each record keys one item ID. `fairyfeedingitemoffset.dbss` is the
item-keyed index into it. Client 3569 ships the table as `fairyfeedingitem.bss`,
without the index.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes  | Records          | Row bytes |
| ------ | -------------- | ----------------------------- | ------ | ---------------- | --------- |
| 2      | 3569 and later | `fairyfeedingitem.dbss`       | 45,104 | 2,255 Record     | 20        |
| 1      | 1346 to 3561   | `fairyfeedingitem.dbss`       | 63,144 | 2,255 Record     | 28        |
| 1      | 1346 to 3561   | `fairyfeedingitemoffset.dbss` | 27,064 | 2,255 Offset Row | 12        |

| Layout | File                          | Known             | Unknown    |
| ------ | ----------------------------- | ----------------- | ---------- |
| 2      | `fairyfeedingitem.dbss`       | 45,104 B (100.0%) | 0 B (0.0%) |
| 1      | `fairyfeedingitem.dbss`       | 63,144 B (100.0%) | 0 B (0.0%) |
| 1      | `fairyfeedingitemoffset.dbss` | 27,064 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `885b0b70da46`  |
| 3561   | Layout 1             | `885b0b70da46`  |
| 3537   | Layout 1             | `885b0b70da46`  |
| 3483   | Layout 1             | `885b0b70da46`  |
| 3482   | Layout 1             | `885b0b70da46`  |
| 3474   | Layout 1             | `885b0b70da46`  |
| 3473   | Layout 1             | `885b0b70da46`  |
| 3464   | Layout 1             | `885b0b70da46`  |
| 3458   | Layout 1             | `885b0b70da46`  |
| 3454   | Layout 1             | `885b0b70da46`  |
| 3444   | Layout 1             | `885b0b70da46`  |
| 3435   | Layout 1             | `885b0b70da46`  |
| 3426   | Layout 1             | `885b0b70da46`  |
| 3418   | Layout 1             | `885b0b70da46`  |
| 3412   | Layout 1             | `885b0b70da46`  |
| 3402   | Layout 1             | `885b0b70da46`  |
| 3396   | Layout 1             | `885b0b70da46`  |
| 3387   | Layout 1             | `885b0b70da46`  |
| 3381   | Layout 1             | `885b0b70da46`  |
| 3373   | Layout 1             | `885b0b70da46`  |
| 3364   | Layout 1             | `885b0b70da46`  |
| 3356   | Layout 1             | `885b0b70da46`  |
| 3349   | Layout 1             | `885b0b70da46`  |
| 3342   | Layout 1             | `885b0b70da46`  |
| 3335   | Layout 1             | `885b0b70da46`  |
| 3326   | Layout 1             | `885b0b70da46`  |
| 3321   | Layout 1             | `885b0b70da46`  |
| 3314   | Layout 1             | `885b0b70da46`  |
| 3303   | Layout 1             | `885b0b70da46`  |
| 3302   | Layout 1             | `885b0b70da46`  |
| 3293   | Layout 1             | `885b0b70da46`  |
| 3283   | Layout 1             | `885b0b70da46`  |
| 3275   | Layout 1             | `885b0b70da46`  |
| 3267   | Layout 1             | `885b0b70da46`  |
| 3258   | Layout 1             | `885b0b70da46`  |
| 3251   | Layout 1             | `885b0b70da46`  |
| 3242   | Layout 1             | `885b0b70da46`  |
| 3235   | Layout 1             | `885b0b70da46`  |
| 3229   | Layout 1             | `885b0b70da46`  |
| 3212   | Layout 1             | `885b0b70da46`  |
| 3203   | Layout 1             | `885b0b70da46`  |
| 3193   | Layout 1             | `885b0b70da46`  |
| 3186   | Layout 1             | `885b0b70da46`  |
| 3177   | Layout 1             | `885b0b70da46`  |
| 3169   | Layout 1             | `885b0b70da46`  |
| 3158   | Layout 1             | `885b0b70da46`  |
| 3151   | Layout 1             | `885b0b70da46`  |
| 3144   | Layout 1             | `885b0b70da46`  |
| 3133   | Layout 1             | `885b0b70da46`  |
| 3125   | Layout 1             | `885b0b70da46`  |
| 3118   | Layout 1             | `885b0b70da46`  |
| 3111   | Layout 1             | `885b0b70da46`  |
| 3103   | Layout 1             | `885b0b70da46`  |
| 3095   | Layout 1             | `885b0b70da46`  |
| 3086   | Layout 1             | `885b0b70da46`  |
| 3072   | Layout 1             | `885b0b70da46`  |
| 3062   | Layout 1             | `885b0b70da46`  |
| 3052   | Layout 1             | `885b0b70da46`  |
| 3045   | Layout 1             | `885b0b70da46`  |
| 3037   | Layout 1             | `885b0b70da46`  |
| 3030   | Layout 1             | `885b0b70da46`  |
| 3021   | Layout 1             | `885b0b70da46`  |
| 3012   | Layout 1             | `885b0b70da46`  |
| 3002   | Layout 1             | `885b0b70da46`  |
| 2995   | Layout 1             | `885b0b70da46`  |
| 2987   | Layout 1             | `885b0b70da46`  |
| 2978   | Layout 1             | `885b0b70da46`  |
| 2970   | Layout 1             | `885b0b70da46`  |
| 2959   | Layout 1             | `885b0b70da46`  |
| 2951   | Layout 1             | `885b0b70da46`  |
| 2942   | Layout 1             | `885b0b70da46`  |
| 2935   | Layout 1             | `885b0b70da46`  |
| 2932   | Layout 1             | `885b0b70da46`  |
| 2923   | Layout 1             | `885b0b70da46`  |
| 2919   | Layout 1             | `885b0b70da46`  |
| 2907   | Layout 1             | `885b0b70da46`  |
| 2900   | Layout 1             | `885b0b70da46`  |
| 2891   | Layout 1             | `885b0b70da46`  |
| 2882   | Layout 1             | `885b0b70da46`  |
| 2872   | Layout 1             | `885b0b70da46`  |
| 2863   | Layout 1             | `885b0b70da46`  |
| 2855   | Layout 1             | `885b0b70da46`  |
| 2849   | Layout 1             | `885b0b70da46`  |
| 2844   | Layout 1             | `885b0b70da46`  |
| 2834   | Layout 1             | `885b0b70da46`  |
| 2825   | Layout 1             | `885b0b70da46`  |
| 2819   | Layout 1             | `885b0b70da46`  |
| 2811   | Layout 1             | `885b0b70da46`  |
| 2803   | Layout 1             | `885b0b70da46`  |
| 2794   | Layout 1             | `885b0b70da46`  |
| 2783   | Layout 1             | `885b0b70da46`  |
| 2774   | Layout 1             | `885b0b70da46`  |
| 2765   | Layout 1             | `885b0b70da46`  |
| 2756   | Layout 1             | `885b0b70da46`  |
| 2750   | Layout 1             | `885b0b70da46`  |
| 2743   | Layout 1             | `885b0b70da46`  |
| 2736   | Layout 1             | `885b0b70da46`  |
| 2726   | Layout 1             | `885b0b70da46`  |
| 2717   | Layout 1             | `885b0b70da46`  |
| 2709   | Layout 1             | `885b0b70da46`  |
| 2703   | Layout 1             | `885b0b70da46`  |
| 2695   | Layout 1             | `885b0b70da46`  |
| 2684   | Layout 1             | `885b0b70da46`  |
| 2672   | Layout 1             | `885b0b70da46`  |
| 2665   | Layout 1             | `885b0b70da46`  |
| 2657   | Layout 1             | `885b0b70da46`  |
| 2649   | Layout 1             | `885b0b70da46`  |
| 2644   | Layout 1             | `885b0b70da46`  |
| 2637   | Layout 1             | `885b0b70da46`  |
| 2629   | Layout 1             | `885b0b70da46`  |
| 2619   | Layout 1             | `885b0b70da46`  |
| 2612   | Layout 1             | `885b0b70da46`  |
| 2606   | Layout 1             | `885b0b70da46`  |
| 2602   | Layout 1             | `885b0b70da46`  |
| 2601   | Layout 1             | `885b0b70da46`  |
| 2592   | Layout 1             | `885b0b70da46`  |
| 2583   | Layout 1             | `885b0b70da46`  |
| 2575   | Layout 1             | `885b0b70da46`  |
| 2567   | Layout 1             | `885b0b70da46`  |
| 2560   | Layout 1             | `885b0b70da46`  |
| 2553   | Layout 1             | `885b0b70da46`  |
| 2545   | Layout 1             | `885b0b70da46`  |
| 2538   | Layout 1             | `885b0b70da46`  |
| 2529   | Layout 1             | `885b0b70da46`  |
| 2519   | Layout 1             | `885b0b70da46`  |
| 2513   | Layout 1             | `885b0b70da46`  |
| 2510   | Layout 1             | `885b0b70da46`  |
| 2507   | Layout 1             | `885b0b70da46`  |
| 2503   | Layout 1             | `885b0b70da46`  |
| 2498   | Layout 1             | `885b0b70da46`  |
| 2492   | Layout 1             | `885b0b70da46`  |
| 2487   | Layout 1             | `885b0b70da46`  |
| 2480   | Layout 1             | `885b0b70da46`  |
| 2474   | Layout 1             | `885b0b70da46`  |
| 2468   | Layout 1             | `885b0b70da46`  |
| 2460   | Layout 1             | `885b0b70da46`  |
| 2453   | Layout 1             | `885b0b70da46`  |
| 2444   | Layout 1             | `885b0b70da46`  |
| 2438   | Layout 1             | `885b0b70da46`  |
| 2434   | Layout 1             | `885b0b70da46`  |
| 2429   | Layout 1             | `885b0b70da46`  |
| 2421   | Layout 1             | `885b0b70da46`  |
| 2414   | Layout 1             | `885b0b70da46`  |
| 2407   | Layout 1             | `885b0b70da46`  |
| 2401   | Layout 1             | `885b0b70da46`  |
| 2397   | Layout 1             | `885b0b70da46`  |
| 2393   | Layout 1             | `885b0b70da46`  |
| 2384   | Layout 1             | `885b0b70da46`  |
| 2378   | Layout 1             | `885b0b70da46`  |
| 2372   | Layout 1             | `885b0b70da46`  |
| 2358   | Layout 1             | `885b0b70da46`  |
| 2352   | Layout 1             | `885b0b70da46`  |
| 2347   | Layout 1             | `885b0b70da46`  |
| 2343   | Layout 1             | `885b0b70da46`  |
| 2335   | Layout 1             | `885b0b70da46`  |
| 2327   | Layout 1             | `885b0b70da46`  |
| 2324   | Layout 1             | `885b0b70da46`  |
| 2319   | Layout 1             | `885b0b70da46`  |
| 2313   | Layout 1             | `885b0b70da46`  |
| 2308   | Layout 1             | `885b0b70da46`  |
| 2302   | Layout 1             | `885b0b70da46`  |
| 2295   | Layout 1             | `885b0b70da46`  |
| 2290   | Layout 1             | `885b0b70da46`  |
| 2284   | Layout 1             | `885b0b70da46`  |
| 2276   | Layout 1             | `885b0b70da46`  |
| 2269   | Layout 1             | `885b0b70da46`  |
| 2259   | Layout 1             | `885b0b70da46`  |
| 2250   | Layout 1             | `885b0b70da46`  |
| 2243   | Layout 1             | `885b0b70da46`  |
| 2235   | Layout 1             | `885b0b70da46`  |
| 2229   | Layout 1             | `885b0b70da46`  |
| 2224   | Layout 1             | `885b0b70da46`  |
| 2218   | Layout 1             | `885b0b70da46`  |
| 2215   | Layout 1             | `885b0b70da46`  |
| 2207   | Layout 1             | `885b0b70da46`  |
| 2203   | Layout 1             | `885b0b70da46`  |
| 2196   | Layout 1             | `885b0b70da46`  |
| 2192   | Layout 1             | `885b0b70da46`  |
| 2189   | Layout 1             | `885b0b70da46`  |
| 2183   | Layout 1             | `885b0b70da46`  |
| 2179   | Layout 1             | `885b0b70da46`  |
| 2171   | Layout 1             | `885b0b70da46`  |
| 2163   | Layout 1             | `885b0b70da46`  |
| 2156   | Layout 1             | `885b0b70da46`  |
| 2151   | Layout 1             | `885b0b70da46`  |
| 2147   | Layout 1             | `885b0b70da46`  |
| 2142   | Layout 1             | `885b0b70da46`  |
| 2138   | Layout 1             | `885b0b70da46`  |
| 2134   | Layout 1             | `885b0b70da46`  |
| 2130   | Layout 1             | `885b0b70da46`  |
| 2122   | Layout 1             | `885b0b70da46`  |
| 2107   | Layout 1             | `885b0b70da46`  |
| 2098   | Layout 1             | `885b0b70da46`  |
| 2089   | Layout 1             | `885b0b70da46`  |
| 2081   | Layout 1             | `885b0b70da46`  |
| 2073   | Layout 1             | `885b0b70da46`  |
| 2067   | Layout 1             | `885b0b70da46`  |
| 2063   | Layout 1             | `885b0b70da46`  |
| 2059   | Layout 1             | `885b0b70da46`  |
| 2052   | Layout 1             | `885b0b70da46`  |
| 2044   | Layout 1             | `885b0b70da46`  |
| 2039   | Layout 1             | `885b0b70da46`  |
| 2032   | Layout 1             | `885b0b70da46`  |
| 2025   | Layout 1             | `885b0b70da46`  |
| 2011   | Layout 1             | `885b0b70da46`  |
| 2005   | Layout 1             | `885b0b70da46`  |
| 2000   | Layout 1             | `885b0b70da46`  |
| 1996   | Layout 1             | `885b0b70da46`  |
| 1991   | Layout 1             | `885b0b70da46`  |
| 1985   | Layout 1             | `885b0b70da46`  |
| 1980   | Layout 1             | `885b0b70da46`  |
| 1969   | Layout 1             | `885b0b70da46`  |
| 1964   | Layout 1             | `885b0b70da46`  |
| 1958   | Layout 1             | `885b0b70da46`  |
| 1950   | Layout 1             | `885b0b70da46`  |
| 1945   | Layout 1             | `885b0b70da46`  |
| 1937   | Layout 1             | `885b0b70da46`  |
| 1933   | Layout 1             | `885b0b70da46`  |
| 1927   | Layout 1             | `885b0b70da46`  |
| 1921   | Layout 1             | `885b0b70da46`  |
| 1914   | Layout 1             | `885b0b70da46`  |
| 1908   | Layout 1             | `885b0b70da46`  |
| 1897   | Layout 1             | `885b0b70da46`  |
| 1892   | Layout 1             | `885b0b70da46`  |
| 1886   | Layout 1             | `885b0b70da46`  |
| 1881   | Layout 1             | `885b0b70da46`  |
| 1871   | Layout 1             | `885b0b70da46`  |
| 1866   | Layout 1             | `885b0b70da46`  |
| 1862   | Layout 1             | `885b0b70da46`  |
| 1854   | Layout 1             | `885b0b70da46`  |
| 1846   | Layout 1             | `885b0b70da46`  |
| 1838   | Layout 1             | `885b0b70da46`  |
| 1832   | Layout 1             | `885b0b70da46`  |
| 1826   | Layout 1             | `885b0b70da46`  |
| 1822   | Layout 1             | `885b0b70da46`  |
| 1818   | Layout 1             | `885b0b70da46`  |
| 1804   | Layout 1             | `885b0b70da46`  |
| 1794   | Layout 1             | `885b0b70da46`  |
| 1790   | Layout 1             | `885b0b70da46`  |
| 1784   | Layout 1             | `885b0b70da46`  |
| 1774   | Layout 1             | `885b0b70da46`  |
| 1771   | Layout 1             | `885b0b70da46`  |
| 1762   | Layout 1             | `885b0b70da46`  |
| 1759   | Layout 1             | `885b0b70da46`  |
| 1754   | Layout 1             | `885b0b70da46`  |
| 1749   | Layout 1             | `885b0b70da46`  |
| 1743   | Layout 1             | `885b0b70da46`  |
| 1737   | Layout 1             | `885b0b70da46`  |
| 1731   | Layout 1             | `885b0b70da46`  |
| 1725   | Layout 1             | `885b0b70da46`  |
| 1717   | Layout 1             | `885b0b70da46`  |
| 1710   | Layout 1             | `885b0b70da46`  |
| 1704   | Layout 1             | `885b0b70da46`  |
| 1698   | Layout 1             | `885b0b70da46`  |
| 1690   | Layout 1             | `885b0b70da46`  |
| 1685   | Layout 1             | `885b0b70da46`  |
| 1680   | Layout 1             | `885b0b70da46`  |
| 1674   | Layout 1             | `885b0b70da46`  |
| 1668   | Layout 1             | `885b0b70da46`  |
| 1659   | Layout 1             | `885b0b70da46`  |
| 1649   | Layout 1             | `885b0b70da46`  |
| 1642   | Layout 1             | `885b0b70da46`  |
| 1636   | Layout 1             | `885b0b70da46`  |
| 1628   | Layout 1             | `885b0b70da46`  |
| 1622   | Layout 1             | `885b0b70da46`  |
| 1614   | Layout 1             | `885b0b70da46`  |
| 1608   | Layout 1             | `885b0b70da46`  |
| 1602   | Layout 1             | `885b0b70da46`  |
| 1598   | Layout 1             | `885b0b70da46`  |
| 1594   | Layout 1             | `885b0b70da46`  |
| 1590   | Layout 1             | `885b0b70da46`  |
| 1587   | Layout 1             | `885b0b70da46`  |
| 1584   | Layout 1             | `885b0b70da46`  |
| 1579   | Layout 1             | `885b0b70da46`  |
| 1572   | Layout 1             | `885b0b70da46`  |
| 1565   | Layout 1             | `885b0b70da46`  |
| 1559   | Layout 1             | `885b0b70da46`  |
| 1554   | Layout 1             | `885b0b70da46`  |
| 1547   | Layout 1             | `885b0b70da46`  |
| 1537   | Layout 1             | `885b0b70da46`  |
| 1529   | Layout 1             | `885b0b70da46`  |
| 1524   | Layout 1             | `885b0b70da46`  |
| 1519   | Layout 1             | `885b0b70da46`  |
| 1509   | Layout 1             | `885b0b70da46`  |
| 1506   | Layout 1             | `885b0b70da46`  |
| 1504   | Layout 1             | `885b0b70da46`  |
| 1500   | Layout 1             | `885b0b70da46`  |
| 1493   | Layout 1             | `885b0b70da46`  |
| 1489   | Layout 1             | `885b0b70da46`  |
| 1485   | Layout 1             | `885b0b70da46`  |
| 1481   | Layout 1             | `885b0b70da46`  |
| 1474   | Layout 1             | `885b0b70da46`  |
| 1466   | Layout 1             | `885b0b70da46`  |
| 1462   | Layout 1             | `885b0b70da46`  |
| 1459   | Layout 1             | `885b0b70da46`  |
| 1453   | Layout 1             | `885b0b70da46`  |
| 1450   | Layout 1             | `885b0b70da46`  |
| 1445   | Layout 1             | `885b0b70da46`  |
| 1439   | Layout 1             | `885b0b70da46`  |
| 1433   | Layout 1             | `885b0b70da46`  |
| 1430   | Layout 1             | `885b0b70da46`  |
| 1426   | Layout 1             | `885b0b70da46`  |
| 1421   | Layout 1             | `885b0b70da46`  |
| 1417   | Layout 1             | `885b0b70da46`  |
| 1416   | Layout 1             | `885b0b70da46`  |
| 1409   | Layout 1             | `885b0b70da46`  |
| 1405   | Layout 1             | `885b0b70da46`  |
| 1401   | Layout 1             | `885b0b70da46`  |
| 1396   | Layout 1             | `885b0b70da46`  |
| 1391   | Layout 1             | `885b0b70da46`  |
| 1390   | Layout 1             | `885b0b70da46`  |
| 1386   | Layout 1             | `885b0b70da46`  |
| 1381   | Layout 1             | `885b0b70da46`  |
| 1379   | Layout 1             | `885b0b70da46`  |
| 1372   | Layout 1             | `885b0b70da46`  |
| 1366   | Layout 1             | `885b0b70da46`  |
| 1364   | Layout 1             | `885b0b70da46`  |
| 1363   | Layout 1             | `885b0b70da46`  |
| 1360   | Layout 1             | `885b0b70da46`  |
| 1358   | Layout 1             | `885b0b70da46`  |
| 1355   | Layout 1             | `885b0b70da46`  |
| 1351   | Layout 1             | `885b0b70da46`  |
| 1348   | Layout 1             | `885b0b70da46`  |
| 1346   | Layout 1             | `885b0b70da46`  |
| 1341   | No documented layout | `885b0b70da46`  |
| 1340   | No documented layout | `885b0b70da46`  |
| 1338   | No documented layout | `885b0b70da46`  |
| 1335   | No documented layout | `885b0b70da46`  |
| 1333   | No documented layout | `885b0b70da46`  |
| 1329   | No documented layout | `885b0b70da46`  |
| 1327   | No documented layout | `885b0b70da46`  |
| 1324   | No documented layout | `885b0b70da46`  |
| 1321   | No documented layout | `885b0b70da46`  |
| 1319   | No documented layout | `885b0b70da46`  |
| 1318   | No documented layout | `885b0b70da46`  |
| 1316   | No documented layout | `885b0b70da46`  |
| 1313   | No documented layout | `885b0b70da46`  |
| 1311   | No documented layout | `885b0b70da46`  |
| 1309   | No documented layout | `885b0b70da46`  |
| 1304   | No documented layout | `885b0b70da46`  |
| 1292   | No documented layout | `885b0b70da46`  |
| 1286   | No documented layout | `885b0b70da46`  |
| 1280   | No file              | `885b0b70da46`  |
| 1276   | No file              | `885b0b70da46`  |
| 1267   | No documented layout | `885b0b70da46`  |
| 1261   | No documented layout | `885b0b70da46`  |
| 1256   | No file              | `885b0b70da46`  |
| 1250   | No file              | `885b0b70da46`  |
| 1246   | No file              | `885b0b70da46`  |
| 1239   | No file              | `885b0b70da46`  |
| 1230   | No file              | `885b0b70da46`  |
| 1226   | No file              | `885b0b70da46`  |
| 1220   | No file              | `885b0b70da46`  |
| 1217   | No file              | `885b0b70da46`  |
| 1211   | No file              | `885b0b70da46`  |
| 1210   | No file              | `885b0b70da46`  |
| 1208   | No file              | `885b0b70da46`  |
| 1203   | No file              | `885b0b70da46`  |
| 1197   | No file              | `885b0b70da46`  |
| 1194   | No file              | `885b0b70da46`  |
| 1192   | No file              | `885b0b70da46`  |
| 1187   | No file              | `885b0b70da46`  |
| 1183   | No file              | `885b0b70da46`  |
| 1177   | No file              | `885b0b70da46`  |
| 1173   | No file              | `885b0b70da46`  |
| 1167   | No file              | `885b0b70da46`  |
| 1164   | No file              | `885b0b70da46`  |
| 1156   | No file              | `885b0b70da46`  |
| 1149   | No file              | `885b0b70da46`  |
| 1144   | No file              | `885b0b70da46`  |
| 1137   | No file              | `885b0b70da46`  |
| 1132   | No file              | `885b0b70da46`  |
| 1127   | No file              | `885b0b70da46`  |
| 1122   | No file              | `885b0b70da46`  |
| 1118   | No file              | `885b0b70da46`  |
| 1114   | No file              | `885b0b70da46`  |
| 1109   | No file              | `885b0b70da46`  |
| 1102   | No file              | `885b0b70da46`  |
| 1096   | No file              | `885b0b70da46`  |
| 1088   | No file              | `885b0b70da46`  |
| 1081   | No file              | `885b0b70da46`  |
| 1076   | No file              | `885b0b70da46`  |
| 1069   | No file              | `885b0b70da46`  |
| 1064   | No file              | `885b0b70da46`  |
| 1058   | No file              | `885b0b70da46`  |
| 1051   | No file              | `885b0b70da46`  |
| 1044   | No file              | `885b0b70da46`  |
| 1036   | No file              | `885b0b70da46`  |
| 1026   | No file              | `885b0b70da46`  |
| 1016   | No file              | `885b0b70da46`  |
| 1009   | No file              | `885b0b70da46`  |
| 1005   | No file              | `885b0b70da46`  |
| 1000   | No file              | `885b0b70da46`  |
| 998    | No file              | `885b0b70da46`  |
| 990    | No file              | `885b0b70da46`  |
| 979    | No file              | `885b0b70da46`  |
| 972    | No file              | `885b0b70da46`  |
| 963    | No file              | `885b0b70da46`  |
| 955    | No file              | `885b0b70da46`  |
| 946    | No file              | `885b0b70da46`  |
| 938    | No file              | `885b0b70da46`  |
| 927    | No file              | `885b0b70da46`  |
| 911    | No file              | `885b0b70da46`  |
| 904    | No file              | `885b0b70da46`  |
| 899    | No file              | `885b0b70da46`  |
| 894    | No file              | `885b0b70da46`  |
| 885    | No file              | `885b0b70da46`  |
| 879    | No file              | `885b0b70da46`  |
| 872    | No file              | `885b0b70da46`  |
| 864    | No file              | `885b0b70da46`  |
| 855    | No file              | `885b0b70da46`  |
| 853    | No file              | `885b0b70da46`  |
| 845    | No file              | `885b0b70da46`  |
| 837    | No file              | `885b0b70da46`  |
| 829    | No file              | `885b0b70da46`  |
| 822    | No file              | `885b0b70da46`  |
| 814    | No file              | `885b0b70da46`  |
| 805    | No file              | `885b0b70da46`  |
| 794    | No file              | `885b0b70da46`  |
| 787    | No file              | `885b0b70da46`  |
| 780    | No file              | `885b0b70da46`  |
| 771    | No file              | `885b0b70da46`  |
| 760    | No file              | `885b0b70da46`  |
| 748    | No file              | `885b0b70da46`  |
| 741    | No file              | `885b0b70da46`  |
| 736    | No file              | `885b0b70da46`  |
| 731    | No file              | `885b0b70da46`  |
| 723    | No file              | `885b0b70da46`  |
| 711    | No file              | `885b0b70da46`  |
| 707    | No file              | `885b0b70da46`  |
| 697    | No file              | `885b0b70da46`  |
| 689    | No file              | `885b0b70da46`  |
| 683    | No file              | `885b0b70da46`  |
| 678    | No file              | `885b0b70da46`  |
| 670    | No file              | `885b0b70da46`  |
| 661    | No file              | `885b0b70da46`  |
| 656    | No file              | `885b0b70da46`  |
| 652    | No file              | `885b0b70da46`  |
| 643    | No file              | `885b0b70da46`  |
| 637    | No file              | `885b0b70da46`  |
| 630    | No file              | `885b0b70da46`  |
| 627    | No file              | `885b0b70da46`  |
| 621    | No file              | `885b0b70da46`  |
| 617    | No file              | `885b0b70da46`  |
| 615    | No file              | `885b0b70da46`  |
| 606    | No file              | `885b0b70da46`  |
| 599    | No file              | `885b0b70da46`  |
| 592    | No file              | `885b0b70da46`  |
| 586    | No file              | `885b0b70da46`  |
| 577    | No file              | `885b0b70da46`  |
| 569    | No file              | `885b0b70da46`  |
| 561    | No file              | `885b0b70da46`  |
| 554    | No file              | `885b0b70da46`  |
| 542    | No file              | `885b0b70da46`  |
| 532    | No file              | `885b0b70da46`  |
| 531    | No file              | `885b0b70da46`  |
| 526    | No file              | `885b0b70da46`  |
| 521    | No file              | `885b0b70da46`  |
| 517    | No file              | `885b0b70da46`  |
| 510    | No file              | `885b0b70da46`  |
| 508    | No file              | `885b0b70da46`  |
| 504    | No file              | `885b0b70da46`  |
| 497    | No file              | `885b0b70da46`  |
| 491    | No file              | `885b0b70da46`  |
| 485    | No file              | `885b0b70da46`  |
| 478    | No file              | `885b0b70da46`  |
| 472    | No file              | `885b0b70da46`  |
| 466    | No file              | `885b0b70da46`  |
| 457    | No file              | `885b0b70da46`  |
| 452    | No file              | `885b0b70da46`  |
| 449    | No file              | `885b0b70da46`  |
| 435    | No file              | `885b0b70da46`  |

<!-- versions:end -->

## Companion Files

| File                          | Required | Role                                                     |
| ----------------------------- | -------- | -------------------------------------------------------- |
| `fairyfeedingitemoffset.dbss` | Optional | `item_id -> (data_offset, data_size)` index              |
| `languagedata_en.loc`         | Optional | Item name for `item_id` (`str_type=0`, `str_id1=item_id`) |

The main file has a fixed record stride and a count in its header, so the
handler reads it without the offset companion.

All multi-byte values are little-endian.

## Layout 2

Client 3569 dropped the u64 `load_tick_count` at the end of the record.

### File Layout

| Offset  | Type          | Field   | Notes                             |
| ------- | ------------- | ------- | --------------------------------- |
| `+0x00` | u32           | count   | Number of records                 |
| `+0x04` | Record[count] | records | See Record                        |

On client 3569 the file is 45,104 bytes: 4 + 2,255 records of 20 bytes.

### Record (20 bytes)

| Offset  | Type     | Field           | Notes                                                      |
| ------- | -------- | --------------- | ---------------------------------------------------------- |
| `+0x00` | u32      | key             | Record key; equals `item_id` in every record               |
| `+0x04` | u32      | item_id         | Item fed to the fairy                                      |
| `+0x08` | bytes[4] | padding_08      | Aligns `exp` to 8 bytes, never written. See Notes          |
| `+0x0C` | u64      | exp             | Fairy EXP granted per item                                 |

`item_id` has a zero top byte in every record, so it reads the same as an item
key with enhancement level 0 (`item_key = enchant_level << 24 | item_id`, see
`_common/item_key.py`).

## Layout 1

The record ends with `load_tick_count`, and the offset file points at it.

### Record (28 bytes)

| Offset  | Type     | Field           | Notes                                               |
| ------- | -------- | --------------- | --------------------------------------------------- |
| `+0x00` | u32      | key             |                                                     |
| `+0x04` | u32      | item_id         |                                                     |
| `+0x08` | bytes[4] | padding_08      | Aligns `exp` to 8 bytes, never written. See Notes   |
| `+0x0C` | u64      | exp             |                                                     |
| `+0x14` | u64      | load_tick_count | Runtime field, `0` in every record. See Field Names |

The offset companion points at `record_start + 4`, so the addressable payload
is the 24 bytes after the key.

### `fairyfeedingitemoffset.dbss`

| Offset  | Type              | Field | Notes                                        |
| ------- | ----------------- | ----- | -------------------------------------------- |
| `+0x00` | u32               | count | Equals the `fairyfeedingitem.dbss` count     |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                               |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                 |
| ------- | ---- | ----------- | ----------------------------------------------------- |
| `+0x00` | u32  | item_id     | Record key                                            |
| `+0x04` | u32  | data_offset | Absolute offset in the main file, past the 4-byte key |
| `+0x08` | u32  | data_size   | Always `24` (`28 - 4-byte key prefix`)                |

Every row points at the record with the same key, and every main-file record
has one row. Neither file is sorted by item ID, and the row order differs
from the record order: on client 3464 the third and fourth rows point at the
fourth and third records. Recover the full record with
`record_start = data_offset - 4`.

## EXP Values

The EXP field is confirmed against the client's own tooltip. The English item
description of Ornette's Dark Honey Wine (LOC `str_type=0`, `str_id1=18448`,
`str_id4=1`) says one wine takes a Faint, Glimmering or Radiant fairy from
Lv. 1 (0.00%) to Lv. 5 (98.84%), and a Brilliant fairy to Lv. 6 (58.36%).
Spending this file's `13,300` (client 3464) on the [petexp.dbss](petexp_dbss.md) curves
gives Lv. 5 at 98.836% on tables 6, 7 and 9 (10, 20 and 50 levels) and Lv. 6
at 58.363% on table 8 (30 levels).

On client 3464 `exp` runs from `12` (Styd Crossbow) to `375,000` (109 items,
all named `Fiery ...`), over 121 distinct values. The two growth wines
that [fairyupgraderate.bss](../bss/fairyupgraderate_bss.md) also uses are in the list:
Sweet Honey Wine (`2,000`) and Ornette's Dark Honey Wine (`13,300`).

The [Garmoth fairy guide](https://garmoth.com/guides/post/fairy-laila-companion)
lists rounded values for the same items (client 3464 values in brackets):
boss armor 47,500 (`47,499`), Liverto weapons 3,000 (`2,999`), Ultimate
awakening weapons 13,000 (`12,999`), Lemoria armor 3,300, Black Spirit's
Claw 1,500 and Fiery Kutum / Nouver 375,000 (Garmoth calls them "Blazing").
It gives Ornette's Dark Honey Wine as 13,000; this file and the client
tooltip above give `13,300`.

## Field Names

The record is the `Fairy_FeedingItem_Table` sheet of the version 1784 server
datasheets, with the columns `ItemKey` and `Exp`. The decompiled version 1784
server code reads the client file by copying the 24 bytes after the key into a
`FairyItemInfo` in one block, so the payload is that struct's memory image. Its
sheet loader builds the same struct in `set()`: a u32 `ItemKey` at `+0`, an
8-byte `Exp` at `+8` and a literal 8-byte `0` at `+0x10`. Nothing writes `+4` to
`+7`.

| Field             | Struct member | Sheet column |
| ----------------- | ------------- | ------------ |
| `item_id`         | u32 `+0x00`   | `ItemKey`    |
| `padding_08`      | `+0x04`       | none         |
| `exp`             | u64 `+0x08`   | `Exp`        |
| `load_tick_count` | u64 `+0x10`   | none         |

`padding_08` is the gap the compiler leaves before the 8-byte `exp`. Its
bytes are what the builder's stack held: `576` (`0x240`) on all but one
record of client 3464, `0x200` or `0x201` on client 3474 and `2` on client
1784, with the Agerian Helmet (item 10809), the sheet's first row, as the
odd one out on all three. Client 3569 has `13` on every record.

`load_tick_count` (Layout 1) has no sheet column and `set()` writes `0`, so the file never
holds a value. The decompiled version 1784 server code and the decompiled version
1784 game code both write the current tick count there each time they load or look
up a record. The name is mine. Client 3569 stores the record without it: its
2,255 records have the `key`, `item_id` and `exp` of client 3561.

The sheet and a private server's own file hold the same 1,864 items. On all
of them `item_id` equals `ItemKey` and `exp` equals `Exp` with its fraction
dropped (`176.75` becomes `176`); client 3474 has the same `exp` on the
1,864 items it shares. Earlier versions of this doc read `exp` as a u32 and
the 12 bytes after it as one zero field; the upper half of `exp` is `0` on
every record, so every EXP reads as before.

## Notes

- `padding_08` is alignment filler: in the decompiled version 1784 server code
  the record is a `FairyItemInfo` with a u32 item key at `+0` and an 8-byte
  `exp` at `+8`, so `+4` to `+7` align `exp` to 8 bytes, and the struct's
  builder `set()` never writes them (Field Names).
- The Growth window (`panel_window_fairy_all_3.luac`,
  `PaGlobal_FairyGrowth_All`) lists inventory items for which
  `itemWrapper:isFairyFeedItem()` is true, skips item 54030, and shows Sweet
  Honey Wine (54030) and Ornette's Dark Honey Wine (18448) as two fixed slots
  instead. The EXP preview comes from `ToClient_CalculateUpgradeExp` and the
  feed itself from `ToClient_FairyFeedingRequest`; both take an item enchant
  key, so the Lua never reads this file's fields directly.
- On client 3464 every `item_id` has an English LOC item name.
- Keys are base item IDs: the enhancement byte (`item_key >> 24`) is `0` on
  every record, and there is one row per item instead of one per level as in
  `itemenchant.dbss`. Whether enhanced gear can be fed is decided outside this
  file. The [Dottz Gaming beginner fairy guide](https://dottzgaming.com/other-games/bdo-beginner-fairy-guide/)
  says the Growth window takes unenhanced equipment only; the Growth window Lua
  checks no enhancement level itself (it asks the client's
  `isFairyFeedItem()`), and no English LOC string states the rule.
