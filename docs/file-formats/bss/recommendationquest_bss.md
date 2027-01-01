# `recommendationquest.bss` Format

## Purpose

Defines the recommended-quest list: quest IDs grouped under recommendations such as `[ADV Support] Inventory Expansion!` or `[Life 101] The Adventurer That Does It All`, each group named by LOC type 28, with a condition line per quest. 122 groups and 1,291 quest references on client 3458. All text sits in a string table at the end of the file (Korean group names, Korean condition lines, scripts).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes   | Records                              | Row bytes |
| ------ | -------------- | ------------------------- | ------- | ------------------------------------ | --------- |
| 1      | 1304 and later | `recommendationquest.bss` | 533,633 | 182 Group, 3,715 Quest Reference Row | 17        |

| Layout | File                      | Known              | Unknown    |
| ------ | ------------------------- | ------------------ | ---------- |
| 1      | `recommendationquest.bss` | 533,633 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `8ed39fafd6f6`  |
| 3561   | Layout 1             | `8ed39fafd6f6`  |
| 3537   | Layout 1             | `8ed39fafd6f6`  |
| 3483   | Layout 1             | `8ed39fafd6f6`  |
| 3482   | Layout 1             | `8ed39fafd6f6`  |
| 3474   | Layout 1             | `8ed39fafd6f6`  |
| 3473   | Layout 1             | `8ed39fafd6f6`  |
| 3464   | Layout 1             | `8ed39fafd6f6`  |
| 3458   | Layout 1             | `8ed39fafd6f6`  |
| 3454   | Layout 1             | `8ed39fafd6f6`  |
| 3444   | Layout 1             | `8ed39fafd6f6`  |
| 3435   | Layout 1             | `8ed39fafd6f6`  |
| 3426   | Layout 1             | `8ed39fafd6f6`  |
| 3418   | Layout 1             | `8ed39fafd6f6`  |
| 3412   | Layout 1             | `8ed39fafd6f6`  |
| 3402   | Layout 1             | `8ed39fafd6f6`  |
| 3396   | Layout 1             | `8ed39fafd6f6`  |
| 3387   | Layout 1             | `8ed39fafd6f6`  |
| 3381   | Layout 1             | `8ed39fafd6f6`  |
| 3373   | Layout 1             | `8ed39fafd6f6`  |
| 3364   | Layout 1             | `8ed39fafd6f6`  |
| 3356   | Layout 1             | `8ed39fafd6f6`  |
| 3349   | Layout 1             | `8ed39fafd6f6`  |
| 3342   | Layout 1             | `8ed39fafd6f6`  |
| 3335   | Layout 1             | `8ed39fafd6f6`  |
| 3326   | Layout 1             | `8ed39fafd6f6`  |
| 3321   | Layout 1             | `8ed39fafd6f6`  |
| 3314   | Layout 1             | `8ed39fafd6f6`  |
| 3303   | Layout 1             | `8ed39fafd6f6`  |
| 3302   | Layout 1             | `8ed39fafd6f6`  |
| 3293   | Layout 1             | `8ed39fafd6f6`  |
| 3283   | Layout 1             | `8ed39fafd6f6`  |
| 3275   | Layout 1             | `8ed39fafd6f6`  |
| 3267   | Layout 1             | `8ed39fafd6f6`  |
| 3258   | Layout 1             | `8ed39fafd6f6`  |
| 3251   | Layout 1             | `8ed39fafd6f6`  |
| 3242   | Layout 1             | `8ed39fafd6f6`  |
| 3235   | Layout 1             | `8ed39fafd6f6`  |
| 3229   | Layout 1             | `8ed39fafd6f6`  |
| 3212   | Layout 1             | `8ed39fafd6f6`  |
| 3203   | Layout 1             | `8ed39fafd6f6`  |
| 3193   | Layout 1             | `8ed39fafd6f6`  |
| 3186   | Layout 1             | `8ed39fafd6f6`  |
| 3177   | Layout 1             | `8ed39fafd6f6`  |
| 3169   | Layout 1             | `8ed39fafd6f6`  |
| 3158   | Layout 1             | `8ed39fafd6f6`  |
| 3151   | Layout 1             | `8ed39fafd6f6`  |
| 3144   | Layout 1             | `8ed39fafd6f6`  |
| 3133   | Layout 1             | `8ed39fafd6f6`  |
| 3125   | Layout 1             | `8ed39fafd6f6`  |
| 3118   | Layout 1             | `8ed39fafd6f6`  |
| 3111   | Layout 1             | `8ed39fafd6f6`  |
| 3103   | Layout 1             | `8ed39fafd6f6`  |
| 3095   | Layout 1             | `8ed39fafd6f6`  |
| 3086   | Layout 1             | `8ed39fafd6f6`  |
| 3072   | Layout 1             | `8ed39fafd6f6`  |
| 3062   | Layout 1             | `8ed39fafd6f6`  |
| 3052   | Layout 1             | `8ed39fafd6f6`  |
| 3045   | Layout 1             | `8ed39fafd6f6`  |
| 3037   | Layout 1             | `8ed39fafd6f6`  |
| 3030   | Layout 1             | `8ed39fafd6f6`  |
| 3021   | Layout 1             | `8ed39fafd6f6`  |
| 3012   | Layout 1             | `8ed39fafd6f6`  |
| 3002   | Layout 1             | `8ed39fafd6f6`  |
| 2995   | Layout 1             | `8ed39fafd6f6`  |
| 2987   | Layout 1             | `8ed39fafd6f6`  |
| 2978   | Layout 1             | `8ed39fafd6f6`  |
| 2970   | Layout 1             | `8ed39fafd6f6`  |
| 2959   | Layout 1             | `8ed39fafd6f6`  |
| 2951   | Layout 1             | `8ed39fafd6f6`  |
| 2942   | Layout 1             | `8ed39fafd6f6`  |
| 2935   | Layout 1             | `8ed39fafd6f6`  |
| 2932   | Layout 1             | `8ed39fafd6f6`  |
| 2923   | Layout 1             | `8ed39fafd6f6`  |
| 2919   | Layout 1             | `8ed39fafd6f6`  |
| 2907   | Layout 1             | `8ed39fafd6f6`  |
| 2900   | Layout 1             | `8ed39fafd6f6`  |
| 2891   | Layout 1             | `8ed39fafd6f6`  |
| 2882   | Layout 1             | `8ed39fafd6f6`  |
| 2872   | Layout 1             | `8ed39fafd6f6`  |
| 2863   | Layout 1             | `8ed39fafd6f6`  |
| 2855   | Layout 1             | `8ed39fafd6f6`  |
| 2849   | Layout 1             | `8ed39fafd6f6`  |
| 2844   | Layout 1             | `8ed39fafd6f6`  |
| 2834   | Layout 1             | `8ed39fafd6f6`  |
| 2825   | Layout 1             | `8ed39fafd6f6`  |
| 2819   | Layout 1             | `8ed39fafd6f6`  |
| 2811   | Layout 1             | `8ed39fafd6f6`  |
| 2803   | Layout 1             | `8ed39fafd6f6`  |
| 2794   | Layout 1             | `8ed39fafd6f6`  |
| 2783   | Layout 1             | `8ed39fafd6f6`  |
| 2774   | Layout 1             | `8ed39fafd6f6`  |
| 2765   | Layout 1             | `8ed39fafd6f6`  |
| 2756   | Layout 1             | `8ed39fafd6f6`  |
| 2750   | Layout 1             | `8ed39fafd6f6`  |
| 2743   | Layout 1             | `8ed39fafd6f6`  |
| 2736   | Layout 1             | `8ed39fafd6f6`  |
| 2726   | Layout 1             | `8ed39fafd6f6`  |
| 2717   | Layout 1             | `8ed39fafd6f6`  |
| 2709   | Layout 1             | `8ed39fafd6f6`  |
| 2703   | Layout 1             | `8ed39fafd6f6`  |
| 2695   | Layout 1             | `8ed39fafd6f6`  |
| 2684   | Layout 1             | `8ed39fafd6f6`  |
| 2672   | Layout 1             | `8ed39fafd6f6`  |
| 2665   | Layout 1             | `8ed39fafd6f6`  |
| 2657   | Layout 1             | `8ed39fafd6f6`  |
| 2649   | Layout 1             | `8ed39fafd6f6`  |
| 2644   | Layout 1             | `8ed39fafd6f6`  |
| 2637   | Layout 1             | `8ed39fafd6f6`  |
| 2629   | Layout 1             | `8ed39fafd6f6`  |
| 2619   | Layout 1             | `8ed39fafd6f6`  |
| 2612   | Layout 1             | `8ed39fafd6f6`  |
| 2606   | Layout 1             | `8ed39fafd6f6`  |
| 2602   | Layout 1             | `8ed39fafd6f6`  |
| 2601   | Layout 1             | `8ed39fafd6f6`  |
| 2592   | Layout 1             | `8ed39fafd6f6`  |
| 2583   | Layout 1             | `8ed39fafd6f6`  |
| 2575   | Layout 1             | `8ed39fafd6f6`  |
| 2567   | Layout 1             | `8ed39fafd6f6`  |
| 2560   | Layout 1             | `8ed39fafd6f6`  |
| 2553   | Layout 1             | `8ed39fafd6f6`  |
| 2545   | Layout 1             | `8ed39fafd6f6`  |
| 2538   | Layout 1             | `8ed39fafd6f6`  |
| 2529   | Layout 1             | `8ed39fafd6f6`  |
| 2519   | Layout 1             | `8ed39fafd6f6`  |
| 2513   | Layout 1             | `8ed39fafd6f6`  |
| 2510   | Layout 1             | `8ed39fafd6f6`  |
| 2507   | Layout 1             | `8ed39fafd6f6`  |
| 2503   | Layout 1             | `8ed39fafd6f6`  |
| 2498   | Layout 1             | `8ed39fafd6f6`  |
| 2492   | Layout 1             | `8ed39fafd6f6`  |
| 2487   | Layout 1             | `8ed39fafd6f6`  |
| 2480   | Layout 1             | `8ed39fafd6f6`  |
| 2474   | Layout 1             | `8ed39fafd6f6`  |
| 2468   | Layout 1             | `8ed39fafd6f6`  |
| 2460   | Layout 1             | `8ed39fafd6f6`  |
| 2453   | Layout 1             | `8ed39fafd6f6`  |
| 2444   | Layout 1             | `8ed39fafd6f6`  |
| 2438   | Layout 1             | `8ed39fafd6f6`  |
| 2434   | Layout 1             | `8ed39fafd6f6`  |
| 2429   | Layout 1             | `8ed39fafd6f6`  |
| 2421   | Layout 1             | `8ed39fafd6f6`  |
| 2414   | Layout 1             | `8ed39fafd6f6`  |
| 2407   | Layout 1             | `8ed39fafd6f6`  |
| 2401   | Layout 1             | `8ed39fafd6f6`  |
| 2397   | Layout 1             | `8ed39fafd6f6`  |
| 2393   | Layout 1             | `8ed39fafd6f6`  |
| 2384   | Layout 1             | `8ed39fafd6f6`  |
| 2378   | Layout 1             | `8ed39fafd6f6`  |
| 2372   | Layout 1             | `8ed39fafd6f6`  |
| 2358   | Layout 1             | `8ed39fafd6f6`  |
| 2352   | Layout 1             | `8ed39fafd6f6`  |
| 2347   | Layout 1             | `8ed39fafd6f6`  |
| 2343   | Layout 1             | `8ed39fafd6f6`  |
| 2335   | Layout 1             | `8ed39fafd6f6`  |
| 2327   | Layout 1             | `8ed39fafd6f6`  |
| 2324   | Layout 1             | `8ed39fafd6f6`  |
| 2319   | Layout 1             | `8ed39fafd6f6`  |
| 2313   | Layout 1             | `8ed39fafd6f6`  |
| 2308   | Layout 1             | `8ed39fafd6f6`  |
| 2302   | Layout 1             | `8ed39fafd6f6`  |
| 2295   | Layout 1             | `8ed39fafd6f6`  |
| 2290   | Layout 1             | `8ed39fafd6f6`  |
| 2284   | Layout 1             | `8ed39fafd6f6`  |
| 2276   | Layout 1             | `8ed39fafd6f6`  |
| 2269   | Layout 1             | `8ed39fafd6f6`  |
| 2259   | Layout 1             | `8ed39fafd6f6`  |
| 2250   | Layout 1             | `8ed39fafd6f6`  |
| 2243   | Layout 1             | `8ed39fafd6f6`  |
| 2235   | Layout 1             | `8ed39fafd6f6`  |
| 2229   | Layout 1             | `8ed39fafd6f6`  |
| 2224   | Layout 1             | `8ed39fafd6f6`  |
| 2218   | Layout 1             | `8ed39fafd6f6`  |
| 2215   | Layout 1             | `8ed39fafd6f6`  |
| 2207   | Layout 1             | `8ed39fafd6f6`  |
| 2203   | Layout 1             | `8ed39fafd6f6`  |
| 2196   | Layout 1             | `8ed39fafd6f6`  |
| 2192   | Layout 1             | `8ed39fafd6f6`  |
| 2189   | Layout 1             | `8ed39fafd6f6`  |
| 2183   | Layout 1             | `8ed39fafd6f6`  |
| 2179   | Layout 1             | `8ed39fafd6f6`  |
| 2171   | Layout 1             | `8ed39fafd6f6`  |
| 2163   | Layout 1             | `8ed39fafd6f6`  |
| 2156   | Layout 1             | `8ed39fafd6f6`  |
| 2151   | Layout 1             | `8ed39fafd6f6`  |
| 2147   | Layout 1             | `8ed39fafd6f6`  |
| 2142   | Layout 1             | `8ed39fafd6f6`  |
| 2138   | Layout 1             | `8ed39fafd6f6`  |
| 2134   | Layout 1             | `8ed39fafd6f6`  |
| 2130   | Layout 1             | `8ed39fafd6f6`  |
| 2122   | Layout 1             | `8ed39fafd6f6`  |
| 2107   | Layout 1             | `8ed39fafd6f6`  |
| 2098   | Layout 1             | `8ed39fafd6f6`  |
| 2089   | Layout 1             | `8ed39fafd6f6`  |
| 2081   | Layout 1             | `8ed39fafd6f6`  |
| 2073   | Layout 1             | `8ed39fafd6f6`  |
| 2067   | Layout 1             | `8ed39fafd6f6`  |
| 2063   | Layout 1             | `8ed39fafd6f6`  |
| 2059   | Layout 1             | `8ed39fafd6f6`  |
| 2052   | Layout 1             | `8ed39fafd6f6`  |
| 2044   | Layout 1             | `8ed39fafd6f6`  |
| 2039   | Layout 1             | `8ed39fafd6f6`  |
| 2032   | Layout 1             | `8ed39fafd6f6`  |
| 2025   | Layout 1             | `8ed39fafd6f6`  |
| 2011   | Layout 1             | `8ed39fafd6f6`  |
| 2005   | Layout 1             | `8ed39fafd6f6`  |
| 2000   | Layout 1             | `8ed39fafd6f6`  |
| 1996   | Layout 1             | `8ed39fafd6f6`  |
| 1991   | Layout 1             | `8ed39fafd6f6`  |
| 1985   | Layout 1             | `8ed39fafd6f6`  |
| 1980   | Layout 1             | `8ed39fafd6f6`  |
| 1969   | Layout 1             | `8ed39fafd6f6`  |
| 1964   | Layout 1             | `8ed39fafd6f6`  |
| 1958   | Layout 1             | `8ed39fafd6f6`  |
| 1950   | Layout 1             | `8ed39fafd6f6`  |
| 1945   | Layout 1             | `8ed39fafd6f6`  |
| 1937   | Layout 1             | `8ed39fafd6f6`  |
| 1933   | Layout 1             | `8ed39fafd6f6`  |
| 1927   | Layout 1             | `8ed39fafd6f6`  |
| 1921   | Layout 1             | `8ed39fafd6f6`  |
| 1914   | Layout 1             | `8ed39fafd6f6`  |
| 1908   | Layout 1             | `8ed39fafd6f6`  |
| 1897   | Layout 1             | `8ed39fafd6f6`  |
| 1892   | Layout 1             | `8ed39fafd6f6`  |
| 1886   | Layout 1             | `8ed39fafd6f6`  |
| 1881   | Layout 1             | `8ed39fafd6f6`  |
| 1871   | Layout 1             | `8ed39fafd6f6`  |
| 1866   | Layout 1             | `8ed39fafd6f6`  |
| 1862   | Layout 1             | `8ed39fafd6f6`  |
| 1854   | Layout 1             | `8ed39fafd6f6`  |
| 1846   | Layout 1             | `8ed39fafd6f6`  |
| 1838   | Layout 1             | `8ed39fafd6f6`  |
| 1832   | Layout 1             | `8ed39fafd6f6`  |
| 1826   | Layout 1             | `8ed39fafd6f6`  |
| 1822   | Layout 1             | `8ed39fafd6f6`  |
| 1818   | Layout 1             | `8ed39fafd6f6`  |
| 1804   | Layout 1             | `8ed39fafd6f6`  |
| 1794   | Layout 1             | `8ed39fafd6f6`  |
| 1790   | Layout 1             | `8ed39fafd6f6`  |
| 1784   | Layout 1             | `8ed39fafd6f6`  |
| 1774   | Layout 1             | `8ed39fafd6f6`  |
| 1771   | Layout 1             | `8ed39fafd6f6`  |
| 1762   | Layout 1             | `8ed39fafd6f6`  |
| 1759   | Layout 1             | `8ed39fafd6f6`  |
| 1754   | Layout 1             | `8ed39fafd6f6`  |
| 1749   | Layout 1             | `8ed39fafd6f6`  |
| 1743   | Layout 1             | `8ed39fafd6f6`  |
| 1737   | Layout 1             | `8ed39fafd6f6`  |
| 1731   | Layout 1             | `8ed39fafd6f6`  |
| 1725   | Layout 1             | `8ed39fafd6f6`  |
| 1717   | Layout 1             | `8ed39fafd6f6`  |
| 1710   | Layout 1             | `8ed39fafd6f6`  |
| 1704   | Layout 1             | `8ed39fafd6f6`  |
| 1698   | Layout 1             | `8ed39fafd6f6`  |
| 1690   | Layout 1             | `8ed39fafd6f6`  |
| 1685   | Layout 1             | `8ed39fafd6f6`  |
| 1680   | Layout 1             | `8ed39fafd6f6`  |
| 1674   | Layout 1             | `8ed39fafd6f6`  |
| 1668   | Layout 1             | `8ed39fafd6f6`  |
| 1659   | Layout 1             | `8ed39fafd6f6`  |
| 1649   | Layout 1             | `8ed39fafd6f6`  |
| 1642   | Layout 1             | `8ed39fafd6f6`  |
| 1636   | Layout 1             | `8ed39fafd6f6`  |
| 1628   | Layout 1             | `8ed39fafd6f6`  |
| 1622   | Layout 1             | `8ed39fafd6f6`  |
| 1614   | Layout 1             | `8ed39fafd6f6`  |
| 1608   | Layout 1             | `8ed39fafd6f6`  |
| 1602   | Layout 1             | `8ed39fafd6f6`  |
| 1598   | Layout 1             | `8ed39fafd6f6`  |
| 1594   | Layout 1             | `8ed39fafd6f6`  |
| 1590   | Layout 1             | `8ed39fafd6f6`  |
| 1587   | Layout 1             | `8ed39fafd6f6`  |
| 1584   | Layout 1             | `8ed39fafd6f6`  |
| 1579   | Layout 1             | `8ed39fafd6f6`  |
| 1572   | Layout 1             | `8ed39fafd6f6`  |
| 1565   | Layout 1             | `8ed39fafd6f6`  |
| 1559   | Layout 1             | `8ed39fafd6f6`  |
| 1554   | Layout 1             | `8ed39fafd6f6`  |
| 1547   | Layout 1             | `8ed39fafd6f6`  |
| 1537   | Layout 1             | `8ed39fafd6f6`  |
| 1529   | Layout 1             | `8ed39fafd6f6`  |
| 1524   | Layout 1             | `8ed39fafd6f6`  |
| 1519   | Layout 1             | `8ed39fafd6f6`  |
| 1509   | Layout 1             | `8ed39fafd6f6`  |
| 1506   | Layout 1             | `8ed39fafd6f6`  |
| 1504   | Layout 1             | `8ed39fafd6f6`  |
| 1500   | Layout 1             | `8ed39fafd6f6`  |
| 1493   | Layout 1             | `8ed39fafd6f6`  |
| 1489   | Layout 1             | `8ed39fafd6f6`  |
| 1485   | Layout 1             | `8ed39fafd6f6`  |
| 1481   | Layout 1             | `8ed39fafd6f6`  |
| 1474   | Layout 1             | `8ed39fafd6f6`  |
| 1466   | Layout 1             | `8ed39fafd6f6`  |
| 1462   | Layout 1             | `8ed39fafd6f6`  |
| 1459   | Layout 1             | `8ed39fafd6f6`  |
| 1453   | Layout 1             | `8ed39fafd6f6`  |
| 1450   | Layout 1             | `8ed39fafd6f6`  |
| 1445   | Layout 1             | `8ed39fafd6f6`  |
| 1439   | Layout 1             | `8ed39fafd6f6`  |
| 1433   | Layout 1             | `8ed39fafd6f6`  |
| 1430   | Layout 1             | `8ed39fafd6f6`  |
| 1426   | Layout 1             | `8ed39fafd6f6`  |
| 1421   | Layout 1             | `8ed39fafd6f6`  |
| 1417   | Layout 1             | `8ed39fafd6f6`  |
| 1416   | Layout 1             | `8ed39fafd6f6`  |
| 1409   | Layout 1             | `8ed39fafd6f6`  |
| 1405   | Layout 1             | `8ed39fafd6f6`  |
| 1401   | Layout 1             | `8ed39fafd6f6`  |
| 1396   | Layout 1             | `8ed39fafd6f6`  |
| 1391   | Layout 1             | `8ed39fafd6f6`  |
| 1390   | Layout 1             | `8ed39fafd6f6`  |
| 1386   | Layout 1             | `8ed39fafd6f6`  |
| 1381   | Layout 1             | `8ed39fafd6f6`  |
| 1379   | Layout 1             | `8ed39fafd6f6`  |
| 1372   | Layout 1             | `8ed39fafd6f6`  |
| 1366   | Layout 1             | `8ed39fafd6f6`  |
| 1364   | Layout 1             | `8ed39fafd6f6`  |
| 1363   | Layout 1             | `8ed39fafd6f6`  |
| 1360   | Layout 1             | `8ed39fafd6f6`  |
| 1358   | Layout 1             | `8ed39fafd6f6`  |
| 1355   | Layout 1             | `8ed39fafd6f6`  |
| 1351   | Layout 1             | `8ed39fafd6f6`  |
| 1348   | Layout 1             | `8ed39fafd6f6`  |
| 1346   | Layout 1             | `8ed39fafd6f6`  |
| 1341   | Layout 1             | `8ed39fafd6f6`  |
| 1340   | Layout 1             | `8ed39fafd6f6`  |
| 1338   | Layout 1             | `8ed39fafd6f6`  |
| 1335   | Layout 1             | `8ed39fafd6f6`  |
| 1333   | Layout 1             | `8ed39fafd6f6`  |
| 1329   | Layout 1             | `8ed39fafd6f6`  |
| 1327   | Layout 1             | `8ed39fafd6f6`  |
| 1324   | Layout 1             | `8ed39fafd6f6`  |
| 1321   | Layout 1             | `8ed39fafd6f6`  |
| 1319   | Layout 1             | `8ed39fafd6f6`  |
| 1318   | Layout 1             | `8ed39fafd6f6`  |
| 1316   | Layout 1             | `8ed39fafd6f6`  |
| 1313   | Layout 1             | `8ed39fafd6f6`  |
| 1311   | Layout 1             | `8ed39fafd6f6`  |
| 1309   | Layout 1             | `8ed39fafd6f6`  |
| 1304   | Layout 1             | `8ed39fafd6f6`  |
| 1292   | No documented layout | `8ed39fafd6f6`  |
| 1286   | No documented layout | `8ed39fafd6f6`  |
| 1280   | No documented layout | `8ed39fafd6f6`  |
| 1276   | No documented layout | `8ed39fafd6f6`  |
| 1267   | No documented layout | `8ed39fafd6f6`  |
| 1261   | No documented layout | `8ed39fafd6f6`  |
| 1256   | No documented layout | `8ed39fafd6f6`  |
| 1250   | No documented layout | `8ed39fafd6f6`  |
| 1246   | No documented layout | `8ed39fafd6f6`  |
| 1239   | No documented layout | `8ed39fafd6f6`  |
| 1230   | No documented layout | `8ed39fafd6f6`  |
| 1226   | No documented layout | `8ed39fafd6f6`  |
| 1220   | No documented layout | `8ed39fafd6f6`  |
| 1217   | No documented layout | `8ed39fafd6f6`  |
| 1211   | No documented layout | `8ed39fafd6f6`  |
| 1210   | No documented layout | `8ed39fafd6f6`  |
| 1208   | No documented layout | `8ed39fafd6f6`  |
| 1203   | No documented layout | `8ed39fafd6f6`  |
| 1197   | No documented layout | `8ed39fafd6f6`  |
| 1194   | No documented layout | `8ed39fafd6f6`  |
| 1192   | No documented layout | `8ed39fafd6f6`  |
| 1187   | No documented layout | `8ed39fafd6f6`  |
| 1183   | No documented layout | `8ed39fafd6f6`  |
| 1177   | No documented layout | `8ed39fafd6f6`  |
| 1173   | No documented layout | `8ed39fafd6f6`  |
| 1167   | No documented layout | `8ed39fafd6f6`  |
| 1164   | No documented layout | `8ed39fafd6f6`  |
| 1156   | No documented layout | `8ed39fafd6f6`  |
| 1149   | No documented layout | `8ed39fafd6f6`  |
| 1144   | No documented layout | `8ed39fafd6f6`  |
| 1137   | No documented layout | `8ed39fafd6f6`  |
| 1132   | No documented layout | `8ed39fafd6f6`  |
| 1127   | No documented layout | `8ed39fafd6f6`  |
| 1122   | No documented layout | `8ed39fafd6f6`  |
| 1118   | No documented layout | `8ed39fafd6f6`  |
| 1114   | No documented layout | `8ed39fafd6f6`  |
| 1109   | No documented layout | `8ed39fafd6f6`  |
| 1102   | No documented layout | `8ed39fafd6f6`  |
| 1096   | No documented layout | `8ed39fafd6f6`  |
| 1088   | No documented layout | `8ed39fafd6f6`  |
| 1081   | No documented layout | `8ed39fafd6f6`  |
| 1076   | No documented layout | `8ed39fafd6f6`  |
| 1069   | No documented layout | `8ed39fafd6f6`  |
| 1064   | No documented layout | `8ed39fafd6f6`  |
| 1058   | No documented layout | `8ed39fafd6f6`  |
| 1051   | No documented layout | `8ed39fafd6f6`  |
| 1044   | No documented layout | `8ed39fafd6f6`  |
| 1036   | No documented layout | `8ed39fafd6f6`  |
| 1026   | No documented layout | `8ed39fafd6f6`  |
| 1016   | No documented layout | `8ed39fafd6f6`  |
| 1009   | No documented layout | `8ed39fafd6f6`  |
| 1005   | No documented layout | `8ed39fafd6f6`  |
| 1000   | No documented layout | `8ed39fafd6f6`  |
| 998    | No documented layout | `8ed39fafd6f6`  |
| 990    | No documented layout | `8ed39fafd6f6`  |
| 979    | No documented layout | `8ed39fafd6f6`  |
| 972    | No documented layout | `8ed39fafd6f6`  |
| 963    | No documented layout | `8ed39fafd6f6`  |
| 955    | No documented layout | `8ed39fafd6f6`  |
| 946    | No documented layout | `8ed39fafd6f6`  |
| 938    | No documented layout | `8ed39fafd6f6`  |
| 927    | No documented layout | `8ed39fafd6f6`  |
| 911    | No documented layout | `8ed39fafd6f6`  |
| 904    | No documented layout | `8ed39fafd6f6`  |
| 899    | No documented layout | `8ed39fafd6f6`  |
| 894    | No documented layout | `8ed39fafd6f6`  |
| 885    | No documented layout | `8ed39fafd6f6`  |
| 879    | No documented layout | `8ed39fafd6f6`  |
| 872    | No documented layout | `8ed39fafd6f6`  |
| 864    | No documented layout | `8ed39fafd6f6`  |
| 855    | No documented layout | `8ed39fafd6f6`  |
| 853    | No documented layout | `8ed39fafd6f6`  |
| 845    | No documented layout | `8ed39fafd6f6`  |
| 837    | No documented layout | `8ed39fafd6f6`  |
| 829    | No documented layout | `8ed39fafd6f6`  |
| 822    | No documented layout | `8ed39fafd6f6`  |
| 814    | No documented layout | `8ed39fafd6f6`  |
| 805    | No documented layout | `8ed39fafd6f6`  |
| 794    | No documented layout | `8ed39fafd6f6`  |
| 787    | No documented layout | `8ed39fafd6f6`  |
| 780    | No documented layout | `8ed39fafd6f6`  |
| 771    | No documented layout | `8ed39fafd6f6`  |
| 760    | No documented layout | `8ed39fafd6f6`  |
| 748    | No documented layout | `8ed39fafd6f6`  |
| 741    | No documented layout | `8ed39fafd6f6`  |
| 736    | No documented layout | `8ed39fafd6f6`  |
| 731    | No documented layout | `8ed39fafd6f6`  |
| 723    | No documented layout | `8ed39fafd6f6`  |
| 711    | No documented layout | `8ed39fafd6f6`  |
| 707    | No documented layout | `8ed39fafd6f6`  |
| 697    | No documented layout | `8ed39fafd6f6`  |
| 689    | No documented layout | `8ed39fafd6f6`  |
| 683    | No documented layout | `8ed39fafd6f6`  |
| 678    | No documented layout | `8ed39fafd6f6`  |
| 670    | No documented layout | `8ed39fafd6f6`  |
| 661    | No documented layout | `8ed39fafd6f6`  |
| 656    | No documented layout | `8ed39fafd6f6`  |
| 652    | No documented layout | `8ed39fafd6f6`  |
| 643    | No documented layout | `8ed39fafd6f6`  |
| 637    | No documented layout | `8ed39fafd6f6`  |
| 630    | No documented layout | `8ed39fafd6f6`  |
| 627    | No documented layout | `8ed39fafd6f6`  |
| 621    | No documented layout | `8ed39fafd6f6`  |
| 617    | No documented layout | `8ed39fafd6f6`  |
| 615    | No documented layout | `8ed39fafd6f6`  |
| 606    | No documented layout | `8ed39fafd6f6`  |
| 599    | No documented layout | `8ed39fafd6f6`  |
| 592    | No documented layout | `8ed39fafd6f6`  |
| 586    | No documented layout | `8ed39fafd6f6`  |
| 577    | No documented layout | `8ed39fafd6f6`  |
| 569    | No documented layout | `8ed39fafd6f6`  |
| 561    | No documented layout | `8ed39fafd6f6`  |
| 554    | No documented layout | `8ed39fafd6f6`  |
| 542    | No documented layout | `8ed39fafd6f6`  |
| 532    | No documented layout | `8ed39fafd6f6`  |
| 531    | No documented layout | `8ed39fafd6f6`  |
| 526    | No documented layout | `8ed39fafd6f6`  |
| 521    | No documented layout | `8ed39fafd6f6`  |
| 517    | No documented layout | `8ed39fafd6f6`  |
| 510    | No documented layout | `8ed39fafd6f6`  |
| 508    | No documented layout | `8ed39fafd6f6`  |
| 504    | No documented layout | `8ed39fafd6f6`  |
| 497    | No documented layout | `8ed39fafd6f6`  |
| 491    | No documented layout | `8ed39fafd6f6`  |
| 485    | No documented layout | `8ed39fafd6f6`  |
| 478    | No documented layout | `8ed39fafd6f6`  |
| 472    | No documented layout | `8ed39fafd6f6`  |
| 466    | No documented layout | `8ed39fafd6f6`  |
| 457    | No documented layout | `8ed39fafd6f6`  |
| 452    | No documented layout | `8ed39fafd6f6`  |
| 449    | No documented layout | `8ed39fafd6f6`  |
| 435    | No documented layout | `8ed39fafd6f6`  |

<!-- versions:end -->

## Observed Values

Same layout as [`newquest.bss`](newquest_bss.md), the layout reference: an 8-byte `PABR` header with a group count; per group an 11-byte header, 17-byte quest reference rows and a 12-byte trailer; a string table; an 8-byte file trailer. One handler reads all four quest lists. Values seen on client 3458:

| Field                                  | Observed                                              |
| -------------------------------------- | ----------------------------------------------------- |
| `group_count`                          | `122`                                                 |
| First group                            | key `165`, `9` rows                                   |
| Group header `group_type`              | `0` to `8`, see Open Questions                        |
| Group trailer start / end index        | Index `2`, the empty string: no event period          |
| Row `is_sub_quest`                       | `0` on every row                                      |
| Row `hide_conditions_index`                   | Empty string on 1,149 rows, a script on 142           |
| Row `visible_conditions_index`                   | Empty string on 1,045 rows, a script on 246           |
| String table                           | `1,456` strings; `string_count` at `0x000060B9`       |

The scripts check prerequisite quests, level, class, content groups, knowledge (`getknowledge(9917);`), items (`getItemCount`) and Olvia Academy enrolment (`checkOlviaAcademyStudent`); see String Table in the `newquest.bss` doc for the two script roles.

```text
packed_quest_id = (quest_id << 16) | quest_chain_id
```

## Localization

LOC type `28` holds the English text of this list, keyed by the group's `group_key`:

| Key                                                               | Text                                                 |
| ----------------------------------------------------------------- | ---------------------------------------------------- |
| `str_id1 = group_key`, `str_id4 = 0`                              | Group name, e.g. key 165 `[Life 101] The Adventurer That Does It All` |
| `str_id1 = packed_quest_id`, `str_id2 = group_key`, `str_id4 = 1` | The quest's condition line, e.g. `<PAColor0xfff3d900>from Lv. 60<PAOldColor>, via <PAColor0xfff3d900>Fughar<PAOldColor>` |

On client 3458 all 122 groups have a name (type 28 has 192, keys 1 to 200, so some belong to groups no longer in the file) and all 1,291 rows have a condition line. Condition lines carry `<PAColor>` tags (all but 2); group names do not. The string table holds the Korean source of both, which the handler shows where LOC has no row.

## Notes

- Decompressed size is `203,307` bytes on client 3458.
- 23 quests sit in two groups, with a condition line under each key: quest 7215 / 1 is in key 13 (`[ADV Support] [Lv. 53] Legendary Leveling with Chenga and Quests`) and key 155 (`[Social Action] Please Read Quietly!`).

## Open Questions

### Group Header Byte `group_type`

`0` on 65 of 122 groups and `1` to `8` on the rest, grouped by theme: 1 holds Olvia Academy and `[ADV Support] [Lv. 53]` leveling groups, 2 mounts and outfits (`[Mount] Shai - Fwuzzy Alpaca`), 3 `[The Great Expedition]`, 4 to 7 the `[Life] [Leap]` gurus split by life skill (cooking and alchemy at 5, hunting at 7) and 8 a mix (`[ADV Support] Inventory Expansion!`, `[Music] ...`). It may be the category tab of the recommendation window; the server calls it `RecommendationQuestType` and sets the same value on 17 of the 19 shared groups where it is not `0`, but no Lua getter reads it.

### Shared Fields

What `group_type` selects is open for all four lists; see the Open Questions of [`newquest.bss`](newquest_bss.md).
