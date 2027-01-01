# `yachtdice.dbss` Format

## Purpose

The dice of Yar!: each row is one die, the six
[`yachtbasecard.dbss`](yachtbasecard_dbss.md) cards on its faces. A roll
shows one face, so a die decides which cards a player can draw.
[`yachtdicepreset.dbss`](yachtdicepreset_dbss.md) groups five dice into a
preset. `yachtdiceoffset.dbss` is the index into it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records       | Row bytes |
| ------ | -------------- | ---------------------- | ----- | ------------- | --------- |
| 1      | 1614 and later | `yachtdice.dbss`       | 484   | 15 Row        | 32        |
| 1      | 1614 and later | `yachtdiceoffset.dbss` | 184   | 15 Offset Row | 12        |

| Layout | File                   | Known          | Unknown    |
| ------ | ---------------------- | -------------- | ---------- |
| 1      | `yachtdice.dbss`       | 484 B (100.0%) | 0 B (0.0%) |
| 1      | `yachtdiceoffset.dbss` | 184 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `52ea61b29f6a`  |
| 3561   | Layout 1 | `52ea61b29f6a`  |
| 3537   | Layout 1 | `52ea61b29f6a`  |
| 3483   | Layout 1 | `52ea61b29f6a`  |
| 3482   | Layout 1 | `52ea61b29f6a`  |
| 3474   | Layout 1 | `52ea61b29f6a`  |
| 3473   | Layout 1 | `52ea61b29f6a`  |
| 3464   | Layout 1 | `52ea61b29f6a`  |
| 3458   | Layout 1 | `52ea61b29f6a`  |
| 3454   | Layout 1 | `52ea61b29f6a`  |
| 3444   | Layout 1 | `52ea61b29f6a`  |
| 3435   | Layout 1 | `52ea61b29f6a`  |
| 3426   | Layout 1 | `52ea61b29f6a`  |
| 3418   | Layout 1 | `52ea61b29f6a`  |
| 3412   | Layout 1 | `52ea61b29f6a`  |
| 3402   | Layout 1 | `52ea61b29f6a`  |
| 3396   | Layout 1 | `52ea61b29f6a`  |
| 3387   | Layout 1 | `52ea61b29f6a`  |
| 3381   | Layout 1 | `52ea61b29f6a`  |
| 3373   | Layout 1 | `52ea61b29f6a`  |
| 3364   | Layout 1 | `52ea61b29f6a`  |
| 3356   | Layout 1 | `52ea61b29f6a`  |
| 3349   | Layout 1 | `52ea61b29f6a`  |
| 3342   | Layout 1 | `52ea61b29f6a`  |
| 3335   | Layout 1 | `52ea61b29f6a`  |
| 3326   | Layout 1 | `52ea61b29f6a`  |
| 3321   | Layout 1 | `52ea61b29f6a`  |
| 3314   | Layout 1 | `52ea61b29f6a`  |
| 3303   | Layout 1 | `52ea61b29f6a`  |
| 3302   | Layout 1 | `52ea61b29f6a`  |
| 3293   | Layout 1 | `52ea61b29f6a`  |
| 3283   | Layout 1 | `52ea61b29f6a`  |
| 3275   | Layout 1 | `52ea61b29f6a`  |
| 3267   | Layout 1 | `52ea61b29f6a`  |
| 3258   | Layout 1 | `52ea61b29f6a`  |
| 3251   | Layout 1 | `52ea61b29f6a`  |
| 3242   | Layout 1 | `52ea61b29f6a`  |
| 3235   | Layout 1 | `52ea61b29f6a`  |
| 3229   | Layout 1 | `52ea61b29f6a`  |
| 3212   | Layout 1 | `52ea61b29f6a`  |
| 3203   | Layout 1 | `52ea61b29f6a`  |
| 3193   | Layout 1 | `52ea61b29f6a`  |
| 3186   | Layout 1 | `52ea61b29f6a`  |
| 3177   | Layout 1 | `52ea61b29f6a`  |
| 3169   | Layout 1 | `52ea61b29f6a`  |
| 3158   | Layout 1 | `52ea61b29f6a`  |
| 3151   | Layout 1 | `52ea61b29f6a`  |
| 3144   | Layout 1 | `52ea61b29f6a`  |
| 3133   | Layout 1 | `52ea61b29f6a`  |
| 3125   | Layout 1 | `52ea61b29f6a`  |
| 3118   | Layout 1 | `52ea61b29f6a`  |
| 3111   | Layout 1 | `52ea61b29f6a`  |
| 3103   | Layout 1 | `52ea61b29f6a`  |
| 3095   | Layout 1 | `52ea61b29f6a`  |
| 3086   | Layout 1 | `52ea61b29f6a`  |
| 3072   | Layout 1 | `52ea61b29f6a`  |
| 3062   | Layout 1 | `52ea61b29f6a`  |
| 3052   | Layout 1 | `52ea61b29f6a`  |
| 3045   | Layout 1 | `52ea61b29f6a`  |
| 3037   | Layout 1 | `52ea61b29f6a`  |
| 3030   | Layout 1 | `52ea61b29f6a`  |
| 3021   | Layout 1 | `52ea61b29f6a`  |
| 3012   | Layout 1 | `52ea61b29f6a`  |
| 3002   | Layout 1 | `52ea61b29f6a`  |
| 2995   | Layout 1 | `52ea61b29f6a`  |
| 2987   | Layout 1 | `52ea61b29f6a`  |
| 2978   | Layout 1 | `52ea61b29f6a`  |
| 2970   | Layout 1 | `52ea61b29f6a`  |
| 2959   | Layout 1 | `52ea61b29f6a`  |
| 2951   | Layout 1 | `52ea61b29f6a`  |
| 2942   | Layout 1 | `52ea61b29f6a`  |
| 2935   | Layout 1 | `52ea61b29f6a`  |
| 2932   | Layout 1 | `52ea61b29f6a`  |
| 2923   | Layout 1 | `52ea61b29f6a`  |
| 2919   | Layout 1 | `52ea61b29f6a`  |
| 2907   | Layout 1 | `52ea61b29f6a`  |
| 2900   | Layout 1 | `52ea61b29f6a`  |
| 2891   | Layout 1 | `52ea61b29f6a`  |
| 2882   | Layout 1 | `52ea61b29f6a`  |
| 2872   | Layout 1 | `52ea61b29f6a`  |
| 2863   | Layout 1 | `52ea61b29f6a`  |
| 2855   | Layout 1 | `52ea61b29f6a`  |
| 2849   | Layout 1 | `52ea61b29f6a`  |
| 2844   | Layout 1 | `52ea61b29f6a`  |
| 2834   | Layout 1 | `52ea61b29f6a`  |
| 2825   | Layout 1 | `52ea61b29f6a`  |
| 2819   | Layout 1 | `52ea61b29f6a`  |
| 2811   | Layout 1 | `52ea61b29f6a`  |
| 2803   | Layout 1 | `52ea61b29f6a`  |
| 2794   | Layout 1 | `52ea61b29f6a`  |
| 2783   | Layout 1 | `52ea61b29f6a`  |
| 2774   | Layout 1 | `52ea61b29f6a`  |
| 2765   | Layout 1 | `52ea61b29f6a`  |
| 2756   | Layout 1 | `52ea61b29f6a`  |
| 2750   | Layout 1 | `52ea61b29f6a`  |
| 2743   | Layout 1 | `52ea61b29f6a`  |
| 2736   | Layout 1 | `52ea61b29f6a`  |
| 2726   | Layout 1 | `52ea61b29f6a`  |
| 2717   | Layout 1 | `52ea61b29f6a`  |
| 2709   | Layout 1 | `52ea61b29f6a`  |
| 2703   | Layout 1 | `52ea61b29f6a`  |
| 2695   | Layout 1 | `52ea61b29f6a`  |
| 2684   | Layout 1 | `52ea61b29f6a`  |
| 2672   | Layout 1 | `52ea61b29f6a`  |
| 2665   | Layout 1 | `52ea61b29f6a`  |
| 2657   | Layout 1 | `52ea61b29f6a`  |
| 2649   | Layout 1 | `52ea61b29f6a`  |
| 2644   | Layout 1 | `52ea61b29f6a`  |
| 2637   | Layout 1 | `52ea61b29f6a`  |
| 2629   | Layout 1 | `52ea61b29f6a`  |
| 2619   | Layout 1 | `52ea61b29f6a`  |
| 2612   | Layout 1 | `52ea61b29f6a`  |
| 2606   | Layout 1 | `52ea61b29f6a`  |
| 2602   | Layout 1 | `52ea61b29f6a`  |
| 2601   | Layout 1 | `52ea61b29f6a`  |
| 2592   | Layout 1 | `52ea61b29f6a`  |
| 2583   | Layout 1 | `52ea61b29f6a`  |
| 2575   | Layout 1 | `52ea61b29f6a`  |
| 2567   | Layout 1 | `52ea61b29f6a`  |
| 2560   | Layout 1 | `52ea61b29f6a`  |
| 2553   | Layout 1 | `52ea61b29f6a`  |
| 2545   | Layout 1 | `52ea61b29f6a`  |
| 2538   | Layout 1 | `52ea61b29f6a`  |
| 2529   | Layout 1 | `52ea61b29f6a`  |
| 2519   | Layout 1 | `52ea61b29f6a`  |
| 2513   | Layout 1 | `52ea61b29f6a`  |
| 2510   | Layout 1 | `52ea61b29f6a`  |
| 2507   | Layout 1 | `52ea61b29f6a`  |
| 2503   | Layout 1 | `52ea61b29f6a`  |
| 2498   | Layout 1 | `52ea61b29f6a`  |
| 2492   | Layout 1 | `52ea61b29f6a`  |
| 2487   | Layout 1 | `52ea61b29f6a`  |
| 2480   | Layout 1 | `52ea61b29f6a`  |
| 2474   | Layout 1 | `52ea61b29f6a`  |
| 2468   | Layout 1 | `52ea61b29f6a`  |
| 2460   | Layout 1 | `52ea61b29f6a`  |
| 2453   | Layout 1 | `52ea61b29f6a`  |
| 2444   | Layout 1 | `52ea61b29f6a`  |
| 2438   | Layout 1 | `52ea61b29f6a`  |
| 2434   | Layout 1 | `52ea61b29f6a`  |
| 2429   | Layout 1 | `52ea61b29f6a`  |
| 2421   | Layout 1 | `52ea61b29f6a`  |
| 2414   | Layout 1 | `52ea61b29f6a`  |
| 2407   | Layout 1 | `52ea61b29f6a`  |
| 2401   | Layout 1 | `52ea61b29f6a`  |
| 2397   | Layout 1 | `52ea61b29f6a`  |
| 2393   | Layout 1 | `52ea61b29f6a`  |
| 2384   | Layout 1 | `52ea61b29f6a`  |
| 2378   | Layout 1 | `52ea61b29f6a`  |
| 2372   | Layout 1 | `52ea61b29f6a`  |
| 2358   | Layout 1 | `52ea61b29f6a`  |
| 2352   | Layout 1 | `52ea61b29f6a`  |
| 2347   | Layout 1 | `52ea61b29f6a`  |
| 2343   | Layout 1 | `52ea61b29f6a`  |
| 2335   | Layout 1 | `52ea61b29f6a`  |
| 2327   | Layout 1 | `52ea61b29f6a`  |
| 2324   | Layout 1 | `52ea61b29f6a`  |
| 2319   | Layout 1 | `52ea61b29f6a`  |
| 2313   | Layout 1 | `52ea61b29f6a`  |
| 2308   | Layout 1 | `52ea61b29f6a`  |
| 2302   | Layout 1 | `52ea61b29f6a`  |
| 2295   | Layout 1 | `52ea61b29f6a`  |
| 2290   | Layout 1 | `52ea61b29f6a`  |
| 2284   | Layout 1 | `52ea61b29f6a`  |
| 2276   | Layout 1 | `52ea61b29f6a`  |
| 2269   | Layout 1 | `52ea61b29f6a`  |
| 2259   | Layout 1 | `52ea61b29f6a`  |
| 2250   | Layout 1 | `52ea61b29f6a`  |
| 2243   | Layout 1 | `52ea61b29f6a`  |
| 2235   | Layout 1 | `52ea61b29f6a`  |
| 2229   | Layout 1 | `52ea61b29f6a`  |
| 2224   | Layout 1 | `52ea61b29f6a`  |
| 2218   | Layout 1 | `52ea61b29f6a`  |
| 2215   | Layout 1 | `52ea61b29f6a`  |
| 2207   | Layout 1 | `52ea61b29f6a`  |
| 2203   | Layout 1 | `52ea61b29f6a`  |
| 2196   | Layout 1 | `52ea61b29f6a`  |
| 2192   | Layout 1 | `52ea61b29f6a`  |
| 2189   | Layout 1 | `52ea61b29f6a`  |
| 2183   | Layout 1 | `52ea61b29f6a`  |
| 2179   | Layout 1 | `52ea61b29f6a`  |
| 2171   | Layout 1 | `52ea61b29f6a`  |
| 2163   | Layout 1 | `52ea61b29f6a`  |
| 2156   | Layout 1 | `52ea61b29f6a`  |
| 2151   | Layout 1 | `52ea61b29f6a`  |
| 2147   | Layout 1 | `52ea61b29f6a`  |
| 2142   | Layout 1 | `52ea61b29f6a`  |
| 2138   | Layout 1 | `52ea61b29f6a`  |
| 2134   | Layout 1 | `52ea61b29f6a`  |
| 2130   | Layout 1 | `52ea61b29f6a`  |
| 2122   | Layout 1 | `52ea61b29f6a`  |
| 2107   | Layout 1 | `52ea61b29f6a`  |
| 2098   | Layout 1 | `52ea61b29f6a`  |
| 2089   | Layout 1 | `52ea61b29f6a`  |
| 2081   | Layout 1 | `52ea61b29f6a`  |
| 2073   | Layout 1 | `52ea61b29f6a`  |
| 2067   | Layout 1 | `52ea61b29f6a`  |
| 2063   | Layout 1 | `52ea61b29f6a`  |
| 2059   | Layout 1 | `52ea61b29f6a`  |
| 2052   | Layout 1 | `52ea61b29f6a`  |
| 2044   | Layout 1 | `52ea61b29f6a`  |
| 2039   | Layout 1 | `52ea61b29f6a`  |
| 2032   | Layout 1 | `52ea61b29f6a`  |
| 2025   | Layout 1 | `52ea61b29f6a`  |
| 2011   | Layout 1 | `52ea61b29f6a`  |
| 2005   | Layout 1 | `52ea61b29f6a`  |
| 2000   | Layout 1 | `52ea61b29f6a`  |
| 1996   | Layout 1 | `52ea61b29f6a`  |
| 1991   | Layout 1 | `52ea61b29f6a`  |
| 1985   | Layout 1 | `52ea61b29f6a`  |
| 1980   | Layout 1 | `52ea61b29f6a`  |
| 1969   | Layout 1 | `52ea61b29f6a`  |
| 1964   | Layout 1 | `52ea61b29f6a`  |
| 1958   | Layout 1 | `52ea61b29f6a`  |
| 1950   | Layout 1 | `52ea61b29f6a`  |
| 1945   | Layout 1 | `52ea61b29f6a`  |
| 1937   | Layout 1 | `52ea61b29f6a`  |
| 1933   | Layout 1 | `52ea61b29f6a`  |
| 1927   | Layout 1 | `52ea61b29f6a`  |
| 1921   | Layout 1 | `52ea61b29f6a`  |
| 1914   | Layout 1 | `52ea61b29f6a`  |
| 1908   | Layout 1 | `52ea61b29f6a`  |
| 1897   | Layout 1 | `52ea61b29f6a`  |
| 1892   | Layout 1 | `52ea61b29f6a`  |
| 1886   | Layout 1 | `52ea61b29f6a`  |
| 1881   | Layout 1 | `52ea61b29f6a`  |
| 1871   | Layout 1 | `52ea61b29f6a`  |
| 1866   | Layout 1 | `52ea61b29f6a`  |
| 1862   | Layout 1 | `52ea61b29f6a`  |
| 1854   | Layout 1 | `52ea61b29f6a`  |
| 1846   | Layout 1 | `52ea61b29f6a`  |
| 1838   | Layout 1 | `52ea61b29f6a`  |
| 1832   | Layout 1 | `52ea61b29f6a`  |
| 1826   | Layout 1 | `52ea61b29f6a`  |
| 1822   | Layout 1 | `52ea61b29f6a`  |
| 1818   | Layout 1 | `52ea61b29f6a`  |
| 1804   | Layout 1 | `52ea61b29f6a`  |
| 1794   | Layout 1 | `52ea61b29f6a`  |
| 1790   | Layout 1 | `52ea61b29f6a`  |
| 1784   | Layout 1 | `52ea61b29f6a`  |
| 1774   | Layout 1 | `52ea61b29f6a`  |
| 1771   | Layout 1 | `52ea61b29f6a`  |
| 1762   | Layout 1 | `52ea61b29f6a`  |
| 1759   | Layout 1 | `52ea61b29f6a`  |
| 1754   | Layout 1 | `52ea61b29f6a`  |
| 1749   | Layout 1 | `52ea61b29f6a`  |
| 1743   | Layout 1 | `52ea61b29f6a`  |
| 1737   | Layout 1 | `52ea61b29f6a`  |
| 1731   | Layout 1 | `52ea61b29f6a`  |
| 1725   | Layout 1 | `52ea61b29f6a`  |
| 1717   | Layout 1 | `52ea61b29f6a`  |
| 1710   | Layout 1 | `52ea61b29f6a`  |
| 1704   | Layout 1 | `52ea61b29f6a`  |
| 1698   | Layout 1 | `52ea61b29f6a`  |
| 1690   | Layout 1 | `52ea61b29f6a`  |
| 1685   | Layout 1 | `52ea61b29f6a`  |
| 1680   | Layout 1 | `52ea61b29f6a`  |
| 1674   | Layout 1 | `52ea61b29f6a`  |
| 1668   | Layout 1 | `52ea61b29f6a`  |
| 1659   | Layout 1 | `52ea61b29f6a`  |
| 1649   | Layout 1 | `52ea61b29f6a`  |
| 1642   | Layout 1 | `52ea61b29f6a`  |
| 1636   | Layout 1 | `52ea61b29f6a`  |
| 1628   | Layout 1 | `52ea61b29f6a`  |
| 1622   | Layout 1 | `52ea61b29f6a`  |
| 1614   | Layout 1 | `52ea61b29f6a`  |
| 1608   | No file  | `52ea61b29f6a`  |
| 1602   | No file  | `52ea61b29f6a`  |
| 1598   | No file  | `52ea61b29f6a`  |
| 1594   | No file  | `52ea61b29f6a`  |
| 1590   | No file  | `52ea61b29f6a`  |
| 1587   | No file  | `52ea61b29f6a`  |
| 1584   | No file  | `52ea61b29f6a`  |
| 1579   | No file  | `52ea61b29f6a`  |
| 1572   | No file  | `52ea61b29f6a`  |
| 1565   | No file  | `52ea61b29f6a`  |
| 1559   | No file  | `52ea61b29f6a`  |
| 1554   | No file  | `52ea61b29f6a`  |
| 1547   | No file  | `52ea61b29f6a`  |
| 1537   | No file  | `52ea61b29f6a`  |
| 1529   | No file  | `52ea61b29f6a`  |
| 1524   | No file  | `52ea61b29f6a`  |
| 1519   | No file  | `52ea61b29f6a`  |
| 1509   | No file  | `52ea61b29f6a`  |
| 1506   | No file  | `52ea61b29f6a`  |
| 1504   | No file  | `52ea61b29f6a`  |
| 1500   | No file  | `52ea61b29f6a`  |
| 1493   | No file  | `52ea61b29f6a`  |
| 1489   | No file  | `52ea61b29f6a`  |
| 1485   | No file  | `52ea61b29f6a`  |
| 1481   | No file  | `52ea61b29f6a`  |
| 1474   | No file  | `52ea61b29f6a`  |
| 1466   | No file  | `52ea61b29f6a`  |
| 1462   | No file  | `52ea61b29f6a`  |
| 1459   | No file  | `52ea61b29f6a`  |
| 1453   | No file  | `52ea61b29f6a`  |
| 1450   | No file  | `52ea61b29f6a`  |
| 1445   | No file  | `52ea61b29f6a`  |
| 1439   | No file  | `52ea61b29f6a`  |
| 1433   | No file  | `52ea61b29f6a`  |
| 1430   | No file  | `52ea61b29f6a`  |
| 1426   | No file  | `52ea61b29f6a`  |
| 1421   | No file  | `52ea61b29f6a`  |
| 1417   | No file  | `52ea61b29f6a`  |
| 1416   | No file  | `52ea61b29f6a`  |
| 1409   | No file  | `52ea61b29f6a`  |
| 1405   | No file  | `52ea61b29f6a`  |
| 1401   | No file  | `52ea61b29f6a`  |
| 1396   | No file  | `52ea61b29f6a`  |
| 1391   | No file  | `52ea61b29f6a`  |
| 1390   | No file  | `52ea61b29f6a`  |
| 1386   | No file  | `52ea61b29f6a`  |
| 1381   | No file  | `52ea61b29f6a`  |
| 1379   | No file  | `52ea61b29f6a`  |
| 1372   | No file  | `52ea61b29f6a`  |
| 1366   | No file  | `52ea61b29f6a`  |
| 1364   | No file  | `52ea61b29f6a`  |
| 1363   | No file  | `52ea61b29f6a`  |
| 1360   | No file  | `52ea61b29f6a`  |
| 1358   | No file  | `52ea61b29f6a`  |
| 1355   | No file  | `52ea61b29f6a`  |
| 1351   | No file  | `52ea61b29f6a`  |
| 1348   | No file  | `52ea61b29f6a`  |
| 1346   | No file  | `52ea61b29f6a`  |
| 1341   | No file  | `52ea61b29f6a`  |
| 1340   | No file  | `52ea61b29f6a`  |
| 1338   | No file  | `52ea61b29f6a`  |
| 1335   | No file  | `52ea61b29f6a`  |
| 1333   | No file  | `52ea61b29f6a`  |
| 1329   | No file  | `52ea61b29f6a`  |
| 1327   | No file  | `52ea61b29f6a`  |
| 1324   | No file  | `52ea61b29f6a`  |
| 1321   | No file  | `52ea61b29f6a`  |
| 1319   | No file  | `52ea61b29f6a`  |
| 1318   | No file  | `52ea61b29f6a`  |
| 1316   | No file  | `52ea61b29f6a`  |
| 1313   | No file  | `52ea61b29f6a`  |
| 1311   | No file  | `52ea61b29f6a`  |
| 1309   | No file  | `52ea61b29f6a`  |
| 1304   | No file  | `52ea61b29f6a`  |
| 1292   | No file  | `52ea61b29f6a`  |
| 1286   | No file  | `52ea61b29f6a`  |
| 1280   | No file  | `52ea61b29f6a`  |
| 1276   | No file  | `52ea61b29f6a`  |
| 1267   | No file  | `52ea61b29f6a`  |
| 1261   | No file  | `52ea61b29f6a`  |
| 1256   | No file  | `52ea61b29f6a`  |
| 1250   | No file  | `52ea61b29f6a`  |
| 1246   | No file  | `52ea61b29f6a`  |
| 1239   | No file  | `52ea61b29f6a`  |
| 1230   | No file  | `52ea61b29f6a`  |
| 1226   | No file  | `52ea61b29f6a`  |
| 1220   | No file  | `52ea61b29f6a`  |
| 1217   | No file  | `52ea61b29f6a`  |
| 1211   | No file  | `52ea61b29f6a`  |
| 1210   | No file  | `52ea61b29f6a`  |
| 1208   | No file  | `52ea61b29f6a`  |
| 1203   | No file  | `52ea61b29f6a`  |
| 1197   | No file  | `52ea61b29f6a`  |
| 1194   | No file  | `52ea61b29f6a`  |
| 1192   | No file  | `52ea61b29f6a`  |
| 1187   | No file  | `52ea61b29f6a`  |
| 1183   | No file  | `52ea61b29f6a`  |
| 1177   | No file  | `52ea61b29f6a`  |
| 1173   | No file  | `52ea61b29f6a`  |
| 1167   | No file  | `52ea61b29f6a`  |
| 1164   | No file  | `52ea61b29f6a`  |
| 1156   | No file  | `52ea61b29f6a`  |
| 1149   | No file  | `52ea61b29f6a`  |
| 1144   | No file  | `52ea61b29f6a`  |
| 1137   | No file  | `52ea61b29f6a`  |
| 1132   | No file  | `52ea61b29f6a`  |
| 1127   | No file  | `52ea61b29f6a`  |
| 1122   | No file  | `52ea61b29f6a`  |
| 1118   | No file  | `52ea61b29f6a`  |
| 1114   | No file  | `52ea61b29f6a`  |
| 1109   | No file  | `52ea61b29f6a`  |
| 1102   | No file  | `52ea61b29f6a`  |
| 1096   | No file  | `52ea61b29f6a`  |
| 1088   | No file  | `52ea61b29f6a`  |
| 1081   | No file  | `52ea61b29f6a`  |
| 1076   | No file  | `52ea61b29f6a`  |
| 1069   | No file  | `52ea61b29f6a`  |
| 1064   | No file  | `52ea61b29f6a`  |
| 1058   | No file  | `52ea61b29f6a`  |
| 1051   | No file  | `52ea61b29f6a`  |
| 1044   | No file  | `52ea61b29f6a`  |
| 1036   | No file  | `52ea61b29f6a`  |
| 1026   | No file  | `52ea61b29f6a`  |
| 1016   | No file  | `52ea61b29f6a`  |
| 1009   | No file  | `52ea61b29f6a`  |
| 1005   | No file  | `52ea61b29f6a`  |
| 1000   | No file  | `52ea61b29f6a`  |
| 998    | No file  | `52ea61b29f6a`  |
| 990    | No file  | `52ea61b29f6a`  |
| 979    | No file  | `52ea61b29f6a`  |
| 972    | No file  | `52ea61b29f6a`  |
| 963    | No file  | `52ea61b29f6a`  |
| 955    | No file  | `52ea61b29f6a`  |
| 946    | No file  | `52ea61b29f6a`  |
| 938    | No file  | `52ea61b29f6a`  |
| 927    | No file  | `52ea61b29f6a`  |
| 911    | No file  | `52ea61b29f6a`  |
| 904    | No file  | `52ea61b29f6a`  |
| 899    | No file  | `52ea61b29f6a`  |
| 894    | No file  | `52ea61b29f6a`  |
| 885    | No file  | `52ea61b29f6a`  |
| 879    | No file  | `52ea61b29f6a`  |
| 872    | No file  | `52ea61b29f6a`  |
| 864    | No file  | `52ea61b29f6a`  |
| 855    | No file  | `52ea61b29f6a`  |
| 853    | No file  | `52ea61b29f6a`  |
| 845    | No file  | `52ea61b29f6a`  |
| 837    | No file  | `52ea61b29f6a`  |
| 829    | No file  | `52ea61b29f6a`  |
| 822    | No file  | `52ea61b29f6a`  |
| 814    | No file  | `52ea61b29f6a`  |
| 805    | No file  | `52ea61b29f6a`  |
| 794    | No file  | `52ea61b29f6a`  |
| 787    | No file  | `52ea61b29f6a`  |
| 780    | No file  | `52ea61b29f6a`  |
| 771    | No file  | `52ea61b29f6a`  |
| 760    | No file  | `52ea61b29f6a`  |
| 748    | No file  | `52ea61b29f6a`  |
| 741    | No file  | `52ea61b29f6a`  |
| 736    | No file  | `52ea61b29f6a`  |
| 731    | No file  | `52ea61b29f6a`  |
| 723    | No file  | `52ea61b29f6a`  |
| 711    | No file  | `52ea61b29f6a`  |
| 707    | No file  | `52ea61b29f6a`  |
| 697    | No file  | `52ea61b29f6a`  |
| 689    | No file  | `52ea61b29f6a`  |
| 683    | No file  | `52ea61b29f6a`  |
| 678    | No file  | `52ea61b29f6a`  |
| 670    | No file  | `52ea61b29f6a`  |
| 661    | No file  | `52ea61b29f6a`  |
| 656    | No file  | `52ea61b29f6a`  |
| 652    | No file  | `52ea61b29f6a`  |
| 643    | No file  | `52ea61b29f6a`  |
| 637    | No file  | `52ea61b29f6a`  |
| 630    | No file  | `52ea61b29f6a`  |
| 627    | No file  | `52ea61b29f6a`  |
| 621    | No file  | `52ea61b29f6a`  |
| 617    | No file  | `52ea61b29f6a`  |
| 615    | No file  | `52ea61b29f6a`  |
| 606    | No file  | `52ea61b29f6a`  |
| 599    | No file  | `52ea61b29f6a`  |
| 592    | No file  | `52ea61b29f6a`  |
| 586    | No file  | `52ea61b29f6a`  |
| 577    | No file  | `52ea61b29f6a`  |
| 569    | No file  | `52ea61b29f6a`  |
| 561    | No file  | `52ea61b29f6a`  |
| 554    | No file  | `52ea61b29f6a`  |
| 542    | No file  | `52ea61b29f6a`  |
| 532    | No file  | `52ea61b29f6a`  |
| 531    | No file  | `52ea61b29f6a`  |
| 526    | No file  | `52ea61b29f6a`  |
| 521    | No file  | `52ea61b29f6a`  |
| 517    | No file  | `52ea61b29f6a`  |
| 510    | No file  | `52ea61b29f6a`  |
| 508    | No file  | `52ea61b29f6a`  |
| 504    | No file  | `52ea61b29f6a`  |
| 497    | No file  | `52ea61b29f6a`  |
| 491    | No file  | `52ea61b29f6a`  |
| 485    | No file  | `52ea61b29f6a`  |
| 478    | No file  | `52ea61b29f6a`  |
| 472    | No file  | `52ea61b29f6a`  |
| 466    | No file  | `52ea61b29f6a`  |
| 457    | No file  | `52ea61b29f6a`  |
| 452    | No file  | `52ea61b29f6a`  |
| 449    | No file  | `52ea61b29f6a`  |
| 435    | No file  | `52ea61b29f6a`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                                     |
| --------------------- | -------- | ---------------------------------------------------------------------------------------- |
| `yachtdiceoffset.dbss` | Optional | `key -> (data_offset, data_size)` of every row; the rows have one fixed size and can be walked without it |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type       | Field | Notes                                        |
| ------- | ---------- | ----- | -------------------------------------------- |
| `+0x00` | u32        | count | Number of rows; `15` on client 3474          |
| `+0x04` | Row[count] | rows  | Back to back to the end of the file; see Row |

### Row (32 bytes)

| Offset  | Type   | Field        | Notes                                                       |
| ------- | ------ | ------------ | ----------------------------------------------------------- |
| `+0x00` | u32    | dice_key     | Dice key; unique per row                                    |
| `+0x04` | u32    | dice_key_dup | Equal to `dice_key` in every row; the offset file points here |
| `+0x08` | u32[6] | card_keys    | Keys of `yachtbasecard.dbss`, one per face, in sheet order  |

The rows run from key 15 down to 1 (clients 1784 and 3474).

### `yachtdiceoffset.dbss`

| Offset  | Type              | Field | Notes                                 |
| ------- | ----------------- | ----- | ------------------------------------- |
| `+0x00` | u32               | count | Equals the `yachtdice.dbss` count     |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer; see Offset Row  |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                          |
| ------- | ---- | ----------- | ---------------------------------------------- |
| `+0x00` | u32  | key         | Key of the row it points at                    |
| `+0x04` | u32  | data_offset | Row start + 4, at `dice_key_dup`               |
| `+0x08` | u32  | data_size   | The row without its leading key: `28`          |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`. The
index rows are in file order, and every index row points at the row with
its key (clients 1784 and 3474).

## Dice

On client 3474 dice 1 to 4 each carry the six cards of one symbol (eyes 1
to 6), die 5 the six cards `25` to `30`, dice 6 to 11 one card of each
symbol and dice 12 to 15 the odd or even eyes of two symbols.

| Dice    | Cards                                   |
| ------- | --------------------------------------- |
| 1 to 4  | Symbol 1 to 4, eyes 1 to 6              |
| 5       | `25` to `30`                            |
| 6 to 11 | Mixed: `1, 7, 13, 19, 25, 26` for die 6 |
| 12, 14  | Odd (12) or even (14) eyes of symbols 1 and 2 |
| 13, 15  | Odd (13) or even (15) eyes of symbols 3 and 4 |

## Field Names

The `DiceList` sheet of the version 1784 server workbook
`datasheet_minigame.xlsm` has the columns `DiceIndex` (`dice_key`) and
`DiceCardIndex` (`card_keys`, one comma-separated list). Its 15 rows match
the 15 rows of clients 1784 and 3474, card order included. The note column
`#주사위 참고` names dice 1 to 4 after their symbol (`해 특화`: sun only) and die 5
`ETC..`. The file writes the key twice: once as the index key, once inside
the row.

## Notes

- Clients 1784 and 3474 ship the same `yachtdice.dbss` and
  `yachtdiceoffset.dbss`, byte for byte.
- The match window reads a die through `ToClient_getYachtDiceWrapper()`
  (`getCurrentFaceIndex()`, `isKeep()`) and the card on its face through
  `ToClient_getYachtDiceCardWrapper(index, faceIndex, isMyTurn)`
  (`panel_window_minigame_yachtdice_1.luac`).
