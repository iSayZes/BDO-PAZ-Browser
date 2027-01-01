# `characterspawntype.dbss` Format

## Purpose

NPC role flags. Each record gives one character (NPC, monster, object) independent 0/1 bytes, one per value of the client's `CppEnums.SpawnType`: skill trainer, warehouse, stable, node manager (`Explorer`), shop merchant and so on. The client uses them for NPC services and town navigation.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes     | Records             | Row bytes |
| ------ | -------------- | ------------------------------- | --------- | ------------------- | --------- |
| 3      | 3561 and later | `characterspawntype.dbss`       | 1,250,779 | 24,525 Record       | 51        |
| 3      | 3561 and later | `characterspawntypeoffset.dbss` | 294,212   | 24,516 Index Record | 12        |
| 2      | 2335 to 3537   | `characterspawntype.dbss`       | 1,178,068 | 24,543 Record       | 48        |
| 2      | 2335 to 3537   | `characterspawntypeoffset.dbss` | 245,450   | 24,543 Index Record | 10        |
| 1      | 1421 to 1892   | `characterspawntype.dbss`       | 722,220   | 16,414 Record       | 44        |
| 1      | 1421 to 1892   | `characterspawntypeoffset.dbss` | 164,160   | 16,414 Index Record | 10        |

| Layout | File                            | Known                | Unknown    |
| ------ | ------------------------------- | -------------------- | ---------- |
| 3      | `characterspawntype.dbss`       | 1,250,779 B (100.0%) | 0 B (0.0%) |
| 3      | `characterspawntypeoffset.dbss` | 294,212 B (100.0%)   | 0 B (0.0%) |
| 2      | `characterspawntype.dbss`       | 1,178,068 B (100.0%) | 0 B (0.0%) |
| 2      | `characterspawntypeoffset.dbss` | 245,450 B (100.0%)   | 0 B (0.0%) |
| 1      | `characterspawntype.dbss`       | 722,220 B (100.0%)   | 0 B (0.0%) |
| 1      | `characterspawntypeoffset.dbss` | 164,160 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `baef38c6a98c`  |
| 3561   | Layout 3             | `baef38c6a98c`  |
| 3537   | Layout 2             | `baef38c6a98c`  |
| 3483   | Layout 2             | `baef38c6a98c`  |
| 3482   | Layout 2             | `baef38c6a98c`  |
| 3474   | Layout 2             | `baef38c6a98c`  |
| 3473   | Layout 2             | `baef38c6a98c`  |
| 3464   | Layout 2             | `baef38c6a98c`  |
| 3458   | Layout 2             | `baef38c6a98c`  |
| 3454   | Layout 2             | `baef38c6a98c`  |
| 3444   | Layout 2             | `baef38c6a98c`  |
| 3435   | Layout 2             | `baef38c6a98c`  |
| 3426   | Layout 2             | `baef38c6a98c`  |
| 3418   | Layout 2             | `baef38c6a98c`  |
| 3412   | Layout 2             | `baef38c6a98c`  |
| 3402   | Layout 2             | `baef38c6a98c`  |
| 3396   | Layout 2             | `baef38c6a98c`  |
| 3387   | Layout 2             | `baef38c6a98c`  |
| 3381   | Layout 2             | `baef38c6a98c`  |
| 3373   | Layout 2             | `baef38c6a98c`  |
| 3364   | Layout 2             | `baef38c6a98c`  |
| 3356   | Layout 2             | `baef38c6a98c`  |
| 3349   | Layout 2             | `baef38c6a98c`  |
| 3342   | Layout 2             | `baef38c6a98c`  |
| 3335   | Layout 2             | `baef38c6a98c`  |
| 3326   | Layout 2             | `baef38c6a98c`  |
| 3321   | Layout 2             | `baef38c6a98c`  |
| 3314   | Layout 2             | `baef38c6a98c`  |
| 3303   | Layout 2             | `baef38c6a98c`  |
| 3302   | Layout 2             | `baef38c6a98c`  |
| 3293   | Layout 2             | `baef38c6a98c`  |
| 3283   | Layout 2             | `baef38c6a98c`  |
| 3275   | Layout 2             | `baef38c6a98c`  |
| 3267   | Layout 2             | `baef38c6a98c`  |
| 3258   | Layout 2             | `baef38c6a98c`  |
| 3251   | Layout 2             | `baef38c6a98c`  |
| 3242   | Layout 2             | `baef38c6a98c`  |
| 3235   | Layout 2             | `baef38c6a98c`  |
| 3229   | Layout 2             | `baef38c6a98c`  |
| 3212   | Layout 2             | `baef38c6a98c`  |
| 3203   | Layout 2             | `baef38c6a98c`  |
| 3193   | Layout 2             | `baef38c6a98c`  |
| 3186   | Layout 2             | `baef38c6a98c`  |
| 3177   | Layout 2             | `baef38c6a98c`  |
| 3169   | Layout 2             | `baef38c6a98c`  |
| 3158   | Layout 2             | `baef38c6a98c`  |
| 3151   | Layout 2             | `baef38c6a98c`  |
| 3144   | Layout 2             | `baef38c6a98c`  |
| 3133   | Layout 2             | `baef38c6a98c`  |
| 3125   | Layout 2             | `baef38c6a98c`  |
| 3118   | Layout 2             | `baef38c6a98c`  |
| 3111   | Layout 2             | `baef38c6a98c`  |
| 3103   | Layout 2             | `baef38c6a98c`  |
| 3095   | Layout 2             | `baef38c6a98c`  |
| 3086   | Layout 2             | `baef38c6a98c`  |
| 3072   | Layout 2             | `baef38c6a98c`  |
| 3062   | Layout 2             | `baef38c6a98c`  |
| 3052   | Layout 2             | `baef38c6a98c`  |
| 3045   | Layout 2             | `baef38c6a98c`  |
| 3037   | Layout 2             | `baef38c6a98c`  |
| 3030   | Layout 2             | `baef38c6a98c`  |
| 3021   | Layout 2             | `baef38c6a98c`  |
| 3012   | Layout 2             | `baef38c6a98c`  |
| 3002   | Layout 2             | `baef38c6a98c`  |
| 2995   | Layout 2             | `baef38c6a98c`  |
| 2987   | Layout 2             | `baef38c6a98c`  |
| 2978   | Layout 2             | `baef38c6a98c`  |
| 2970   | Layout 2             | `baef38c6a98c`  |
| 2959   | Layout 2             | `baef38c6a98c`  |
| 2951   | Layout 2             | `baef38c6a98c`  |
| 2942   | Layout 2             | `baef38c6a98c`  |
| 2935   | Layout 2             | `baef38c6a98c`  |
| 2932   | Layout 2             | `baef38c6a98c`  |
| 2923   | Layout 2             | `baef38c6a98c`  |
| 2919   | Layout 2             | `baef38c6a98c`  |
| 2907   | Layout 2             | `baef38c6a98c`  |
| 2900   | Layout 2             | `baef38c6a98c`  |
| 2891   | Layout 2             | `baef38c6a98c`  |
| 2882   | Layout 2             | `baef38c6a98c`  |
| 2872   | Layout 2             | `baef38c6a98c`  |
| 2863   | Layout 2             | `baef38c6a98c`  |
| 2855   | Layout 2             | `baef38c6a98c`  |
| 2849   | Layout 2             | `baef38c6a98c`  |
| 2844   | Layout 2             | `baef38c6a98c`  |
| 2834   | Layout 2             | `baef38c6a98c`  |
| 2825   | Layout 2             | `baef38c6a98c`  |
| 2819   | Layout 2             | `baef38c6a98c`  |
| 2811   | Layout 2             | `baef38c6a98c`  |
| 2803   | Layout 2             | `baef38c6a98c`  |
| 2794   | Layout 2             | `baef38c6a98c`  |
| 2783   | Layout 2             | `baef38c6a98c`  |
| 2774   | Layout 2             | `baef38c6a98c`  |
| 2765   | Layout 2             | `baef38c6a98c`  |
| 2756   | Layout 2             | `baef38c6a98c`  |
| 2750   | Layout 2             | `baef38c6a98c`  |
| 2743   | Layout 2             | `baef38c6a98c`  |
| 2736   | Layout 2             | `baef38c6a98c`  |
| 2726   | Layout 2             | `baef38c6a98c`  |
| 2717   | Layout 2             | `baef38c6a98c`  |
| 2709   | Layout 2             | `baef38c6a98c`  |
| 2703   | Layout 2             | `baef38c6a98c`  |
| 2695   | Layout 2             | `baef38c6a98c`  |
| 2684   | Layout 2             | `baef38c6a98c`  |
| 2672   | Layout 2             | `baef38c6a98c`  |
| 2665   | Layout 2             | `baef38c6a98c`  |
| 2657   | Layout 2             | `baef38c6a98c`  |
| 2649   | Layout 2             | `baef38c6a98c`  |
| 2644   | Layout 2             | `baef38c6a98c`  |
| 2637   | Layout 2             | `baef38c6a98c`  |
| 2629   | Layout 2             | `baef38c6a98c`  |
| 2619   | Layout 2             | `baef38c6a98c`  |
| 2612   | Layout 2             | `baef38c6a98c`  |
| 2606   | Layout 2             | `baef38c6a98c`  |
| 2602   | Layout 2             | `baef38c6a98c`  |
| 2601   | Layout 2             | `baef38c6a98c`  |
| 2592   | Layout 2             | `baef38c6a98c`  |
| 2583   | Layout 2             | `baef38c6a98c`  |
| 2575   | Layout 2             | `baef38c6a98c`  |
| 2567   | Layout 2             | `baef38c6a98c`  |
| 2560   | Layout 2             | `baef38c6a98c`  |
| 2553   | Layout 2             | `baef38c6a98c`  |
| 2545   | Layout 2             | `baef38c6a98c`  |
| 2538   | Layout 2             | `baef38c6a98c`  |
| 2529   | Layout 2             | `baef38c6a98c`  |
| 2519   | Layout 2             | `baef38c6a98c`  |
| 2513   | Layout 2             | `baef38c6a98c`  |
| 2510   | Layout 2             | `baef38c6a98c`  |
| 2507   | Layout 2             | `baef38c6a98c`  |
| 2503   | Layout 2             | `baef38c6a98c`  |
| 2498   | Layout 2             | `baef38c6a98c`  |
| 2492   | Layout 2             | `baef38c6a98c`  |
| 2487   | Layout 2             | `baef38c6a98c`  |
| 2480   | Layout 2             | `baef38c6a98c`  |
| 2474   | Layout 2             | `baef38c6a98c`  |
| 2468   | Layout 2             | `baef38c6a98c`  |
| 2460   | Layout 2             | `baef38c6a98c`  |
| 2453   | Layout 2             | `baef38c6a98c`  |
| 2444   | Layout 2             | `baef38c6a98c`  |
| 2438   | Layout 2             | `baef38c6a98c`  |
| 2434   | Layout 2             | `baef38c6a98c`  |
| 2429   | Layout 2             | `baef38c6a98c`  |
| 2421   | Layout 2             | `baef38c6a98c`  |
| 2414   | Layout 2             | `baef38c6a98c`  |
| 2407   | Layout 2             | `baef38c6a98c`  |
| 2401   | Layout 2             | `baef38c6a98c`  |
| 2397   | Layout 2             | `baef38c6a98c`  |
| 2393   | Layout 2             | `baef38c6a98c`  |
| 2384   | Layout 2             | `baef38c6a98c`  |
| 2378   | Layout 2             | `baef38c6a98c`  |
| 2372   | Layout 2             | `baef38c6a98c`  |
| 2358   | Layout 2             | `baef38c6a98c`  |
| 2352   | Layout 2             | `baef38c6a98c`  |
| 2347   | Layout 2             | `baef38c6a98c`  |
| 2343   | Layout 2             | `baef38c6a98c`  |
| 2335   | Layout 2             | `baef38c6a98c`  |
| 2327   | No documented layout | `baef38c6a98c`  |
| 2324   | No documented layout | `baef38c6a98c`  |
| 2319   | No documented layout | `baef38c6a98c`  |
| 2313   | No documented layout | `baef38c6a98c`  |
| 2308   | No documented layout | `baef38c6a98c`  |
| 2302   | No documented layout | `baef38c6a98c`  |
| 2295   | No documented layout | `baef38c6a98c`  |
| 2290   | No documented layout | `baef38c6a98c`  |
| 2284   | No documented layout | `baef38c6a98c`  |
| 2276   | No documented layout | `baef38c6a98c`  |
| 2269   | No documented layout | `baef38c6a98c`  |
| 2259   | No documented layout | `baef38c6a98c`  |
| 2250   | No documented layout | `baef38c6a98c`  |
| 2243   | No documented layout | `baef38c6a98c`  |
| 2235   | No documented layout | `baef38c6a98c`  |
| 2229   | No documented layout | `baef38c6a98c`  |
| 2224   | No documented layout | `baef38c6a98c`  |
| 2218   | No documented layout | `baef38c6a98c`  |
| 2215   | No documented layout | `baef38c6a98c`  |
| 2207   | No documented layout | `baef38c6a98c`  |
| 2203   | No documented layout | `baef38c6a98c`  |
| 2196   | No documented layout | `baef38c6a98c`  |
| 2192   | No documented layout | `baef38c6a98c`  |
| 2189   | No documented layout | `baef38c6a98c`  |
| 2183   | No documented layout | `baef38c6a98c`  |
| 2179   | No documented layout | `baef38c6a98c`  |
| 2171   | No documented layout | `baef38c6a98c`  |
| 2163   | No documented layout | `baef38c6a98c`  |
| 2156   | No documented layout | `baef38c6a98c`  |
| 2151   | No documented layout | `baef38c6a98c`  |
| 2147   | No documented layout | `baef38c6a98c`  |
| 2142   | No documented layout | `baef38c6a98c`  |
| 2138   | No documented layout | `baef38c6a98c`  |
| 2134   | No documented layout | `baef38c6a98c`  |
| 2130   | No documented layout | `baef38c6a98c`  |
| 2122   | No documented layout | `baef38c6a98c`  |
| 2107   | No documented layout | `baef38c6a98c`  |
| 2098   | No documented layout | `baef38c6a98c`  |
| 2089   | No documented layout | `baef38c6a98c`  |
| 2081   | No documented layout | `baef38c6a98c`  |
| 2073   | No documented layout | `baef38c6a98c`  |
| 2067   | No documented layout | `baef38c6a98c`  |
| 2063   | No documented layout | `baef38c6a98c`  |
| 2059   | No documented layout | `baef38c6a98c`  |
| 2052   | No documented layout | `baef38c6a98c`  |
| 2044   | No documented layout | `baef38c6a98c`  |
| 2039   | No documented layout | `baef38c6a98c`  |
| 2032   | No documented layout | `baef38c6a98c`  |
| 2025   | No documented layout | `baef38c6a98c`  |
| 2011   | No documented layout | `baef38c6a98c`  |
| 2005   | No documented layout | `baef38c6a98c`  |
| 2000   | No documented layout | `baef38c6a98c`  |
| 1996   | No documented layout | `baef38c6a98c`  |
| 1991   | No documented layout | `baef38c6a98c`  |
| 1985   | No documented layout | `baef38c6a98c`  |
| 1980   | No documented layout | `baef38c6a98c`  |
| 1969   | No documented layout | `baef38c6a98c`  |
| 1964   | No documented layout | `baef38c6a98c`  |
| 1958   | No documented layout | `baef38c6a98c`  |
| 1950   | No documented layout | `baef38c6a98c`  |
| 1945   | No documented layout | `baef38c6a98c`  |
| 1937   | No documented layout | `baef38c6a98c`  |
| 1933   | No documented layout | `baef38c6a98c`  |
| 1927   | No documented layout | `baef38c6a98c`  |
| 1921   | No documented layout | `baef38c6a98c`  |
| 1914   | No documented layout | `baef38c6a98c`  |
| 1908   | No documented layout | `baef38c6a98c`  |
| 1897   | No documented layout | `baef38c6a98c`  |
| 1892   | Layout 1             | `baef38c6a98c`  |
| 1886   | Layout 1             | `baef38c6a98c`  |
| 1881   | Layout 1             | `baef38c6a98c`  |
| 1871   | Layout 1             | `baef38c6a98c`  |
| 1866   | Layout 1             | `baef38c6a98c`  |
| 1862   | Layout 1             | `baef38c6a98c`  |
| 1854   | Layout 1             | `baef38c6a98c`  |
| 1846   | Layout 1             | `baef38c6a98c`  |
| 1838   | Layout 1             | `baef38c6a98c`  |
| 1832   | Layout 1             | `baef38c6a98c`  |
| 1826   | Layout 1             | `baef38c6a98c`  |
| 1822   | Layout 1             | `baef38c6a98c`  |
| 1818   | Layout 1             | `baef38c6a98c`  |
| 1804   | Layout 1             | `baef38c6a98c`  |
| 1794   | Layout 1             | `baef38c6a98c`  |
| 1790   | Layout 1             | `baef38c6a98c`  |
| 1784   | Layout 1             | `baef38c6a98c`  |
| 1774   | Layout 1             | `baef38c6a98c`  |
| 1771   | Layout 1             | `baef38c6a98c`  |
| 1762   | Layout 1             | `baef38c6a98c`  |
| 1759   | Layout 1             | `baef38c6a98c`  |
| 1754   | Layout 1             | `baef38c6a98c`  |
| 1749   | Layout 1             | `baef38c6a98c`  |
| 1743   | Layout 1             | `baef38c6a98c`  |
| 1737   | Layout 1             | `baef38c6a98c`  |
| 1731   | Layout 1             | `baef38c6a98c`  |
| 1725   | Layout 1             | `baef38c6a98c`  |
| 1717   | Layout 1             | `baef38c6a98c`  |
| 1710   | Layout 1             | `baef38c6a98c`  |
| 1704   | Layout 1             | `baef38c6a98c`  |
| 1698   | Layout 1             | `baef38c6a98c`  |
| 1690   | Layout 1             | `baef38c6a98c`  |
| 1685   | Layout 1             | `baef38c6a98c`  |
| 1680   | Layout 1             | `baef38c6a98c`  |
| 1674   | Layout 1             | `baef38c6a98c`  |
| 1668   | Layout 1             | `baef38c6a98c`  |
| 1659   | Layout 1             | `baef38c6a98c`  |
| 1649   | Layout 1             | `baef38c6a98c`  |
| 1642   | Layout 1             | `baef38c6a98c`  |
| 1636   | Layout 1             | `baef38c6a98c`  |
| 1628   | Layout 1             | `baef38c6a98c`  |
| 1622   | Layout 1             | `baef38c6a98c`  |
| 1614   | Layout 1             | `baef38c6a98c`  |
| 1608   | Layout 1             | `baef38c6a98c`  |
| 1602   | Layout 1             | `baef38c6a98c`  |
| 1598   | Layout 1             | `baef38c6a98c`  |
| 1594   | Layout 1             | `baef38c6a98c`  |
| 1590   | Layout 1             | `baef38c6a98c`  |
| 1587   | Layout 1             | `baef38c6a98c`  |
| 1584   | Layout 1             | `baef38c6a98c`  |
| 1579   | Layout 1             | `baef38c6a98c`  |
| 1572   | Layout 1             | `baef38c6a98c`  |
| 1565   | Layout 1             | `baef38c6a98c`  |
| 1559   | Layout 1             | `baef38c6a98c`  |
| 1554   | Layout 1             | `baef38c6a98c`  |
| 1547   | Layout 1             | `baef38c6a98c`  |
| 1537   | Layout 1             | `baef38c6a98c`  |
| 1529   | Layout 1             | `baef38c6a98c`  |
| 1524   | Layout 1             | `baef38c6a98c`  |
| 1519   | Layout 1             | `baef38c6a98c`  |
| 1509   | Layout 1             | `baef38c6a98c`  |
| 1506   | Layout 1             | `baef38c6a98c`  |
| 1504   | Layout 1             | `baef38c6a98c`  |
| 1500   | Layout 1             | `baef38c6a98c`  |
| 1493   | Layout 1             | `baef38c6a98c`  |
| 1489   | Layout 1             | `baef38c6a98c`  |
| 1485   | Layout 1             | `baef38c6a98c`  |
| 1481   | Layout 1             | `baef38c6a98c`  |
| 1474   | Layout 1             | `baef38c6a98c`  |
| 1466   | Layout 1             | `baef38c6a98c`  |
| 1462   | Layout 1             | `baef38c6a98c`  |
| 1459   | Layout 1             | `baef38c6a98c`  |
| 1453   | Layout 1             | `baef38c6a98c`  |
| 1450   | Layout 1             | `baef38c6a98c`  |
| 1445   | Layout 1             | `baef38c6a98c`  |
| 1439   | Layout 1             | `baef38c6a98c`  |
| 1433   | Layout 1             | `baef38c6a98c`  |
| 1430   | Layout 1             | `baef38c6a98c`  |
| 1426   | Layout 1             | `baef38c6a98c`  |
| 1421   | Layout 1             | `baef38c6a98c`  |
| 1417   | No documented layout | `baef38c6a98c`  |
| 1416   | No documented layout | `baef38c6a98c`  |
| 1409   | No documented layout | `baef38c6a98c`  |
| 1405   | No documented layout | `baef38c6a98c`  |
| 1401   | No documented layout | `baef38c6a98c`  |
| 1396   | No documented layout | `baef38c6a98c`  |
| 1391   | No documented layout | `baef38c6a98c`  |
| 1390   | No documented layout | `baef38c6a98c`  |
| 1386   | No documented layout | `baef38c6a98c`  |
| 1381   | No documented layout | `baef38c6a98c`  |
| 1379   | No documented layout | `baef38c6a98c`  |
| 1372   | No documented layout | `baef38c6a98c`  |
| 1366   | No documented layout | `baef38c6a98c`  |
| 1364   | No documented layout | `baef38c6a98c`  |
| 1363   | No documented layout | `baef38c6a98c`  |
| 1360   | No documented layout | `baef38c6a98c`  |
| 1358   | No documented layout | `baef38c6a98c`  |
| 1355   | No documented layout | `baef38c6a98c`  |
| 1351   | No documented layout | `baef38c6a98c`  |
| 1348   | No documented layout | `baef38c6a98c`  |
| 1346   | No documented layout | `baef38c6a98c`  |
| 1341   | No documented layout | `baef38c6a98c`  |
| 1340   | No documented layout | `baef38c6a98c`  |
| 1338   | No documented layout | `baef38c6a98c`  |
| 1335   | No documented layout | `baef38c6a98c`  |
| 1333   | No documented layout | `baef38c6a98c`  |
| 1329   | No documented layout | `baef38c6a98c`  |
| 1327   | No documented layout | `baef38c6a98c`  |
| 1324   | No documented layout | `baef38c6a98c`  |
| 1321   | No documented layout | `baef38c6a98c`  |
| 1319   | No documented layout | `baef38c6a98c`  |
| 1318   | No documented layout | `baef38c6a98c`  |
| 1316   | No documented layout | `baef38c6a98c`  |
| 1313   | No documented layout | `baef38c6a98c`  |
| 1311   | No documented layout | `baef38c6a98c`  |
| 1309   | No documented layout | `baef38c6a98c`  |
| 1304   | No documented layout | `baef38c6a98c`  |
| 1292   | No documented layout | `baef38c6a98c`  |
| 1286   | No documented layout | `baef38c6a98c`  |
| 1280   | No documented layout | `baef38c6a98c`  |
| 1276   | No documented layout | `baef38c6a98c`  |
| 1267   | No documented layout | `baef38c6a98c`  |
| 1261   | No documented layout | `baef38c6a98c`  |
| 1256   | No documented layout | `baef38c6a98c`  |
| 1250   | No documented layout | `baef38c6a98c`  |
| 1246   | No documented layout | `baef38c6a98c`  |
| 1239   | No file              | `baef38c6a98c`  |
| 1230   | No file              | `baef38c6a98c`  |
| 1226   | No file              | `baef38c6a98c`  |
| 1220   | No file              | `baef38c6a98c`  |
| 1217   | No file              | `baef38c6a98c`  |
| 1211   | No file              | `baef38c6a98c`  |
| 1210   | No file              | `baef38c6a98c`  |
| 1208   | No file              | `baef38c6a98c`  |
| 1203   | No file              | `baef38c6a98c`  |
| 1197   | No file              | `baef38c6a98c`  |
| 1194   | No file              | `baef38c6a98c`  |
| 1192   | No file              | `baef38c6a98c`  |
| 1187   | No file              | `baef38c6a98c`  |
| 1183   | No file              | `baef38c6a98c`  |
| 1177   | No file              | `baef38c6a98c`  |
| 1173   | No file              | `baef38c6a98c`  |
| 1167   | No file              | `baef38c6a98c`  |
| 1164   | No file              | `baef38c6a98c`  |
| 1156   | No file              | `baef38c6a98c`  |
| 1149   | No file              | `baef38c6a98c`  |
| 1144   | No file              | `baef38c6a98c`  |
| 1137   | No file              | `baef38c6a98c`  |
| 1132   | No file              | `baef38c6a98c`  |
| 1127   | No file              | `baef38c6a98c`  |
| 1122   | No file              | `baef38c6a98c`  |
| 1118   | No file              | `baef38c6a98c`  |
| 1114   | No file              | `baef38c6a98c`  |
| 1109   | No file              | `baef38c6a98c`  |
| 1102   | No file              | `baef38c6a98c`  |
| 1096   | No file              | `baef38c6a98c`  |
| 1088   | No file              | `baef38c6a98c`  |
| 1081   | No file              | `baef38c6a98c`  |
| 1076   | No file              | `baef38c6a98c`  |
| 1069   | No file              | `baef38c6a98c`  |
| 1064   | No file              | `baef38c6a98c`  |
| 1058   | No file              | `baef38c6a98c`  |
| 1051   | No file              | `baef38c6a98c`  |
| 1044   | No file              | `baef38c6a98c`  |
| 1036   | No file              | `baef38c6a98c`  |
| 1026   | No file              | `baef38c6a98c`  |
| 1016   | No file              | `baef38c6a98c`  |
| 1009   | No file              | `baef38c6a98c`  |
| 1005   | No file              | `baef38c6a98c`  |
| 1000   | No file              | `baef38c6a98c`  |
| 998    | No file              | `baef38c6a98c`  |
| 990    | No file              | `baef38c6a98c`  |
| 979    | No file              | `baef38c6a98c`  |
| 972    | No file              | `baef38c6a98c`  |
| 963    | No file              | `baef38c6a98c`  |
| 955    | No file              | `baef38c6a98c`  |
| 946    | No file              | `baef38c6a98c`  |
| 938    | No file              | `baef38c6a98c`  |
| 927    | No file              | `baef38c6a98c`  |
| 911    | No file              | `baef38c6a98c`  |
| 904    | No file              | `baef38c6a98c`  |
| 899    | No file              | `baef38c6a98c`  |
| 894    | No file              | `baef38c6a98c`  |
| 885    | No file              | `baef38c6a98c`  |
| 879    | No file              | `baef38c6a98c`  |
| 872    | No file              | `baef38c6a98c`  |
| 864    | No file              | `baef38c6a98c`  |
| 855    | No file              | `baef38c6a98c`  |
| 853    | No file              | `baef38c6a98c`  |
| 845    | No file              | `baef38c6a98c`  |
| 837    | No file              | `baef38c6a98c`  |
| 829    | No file              | `baef38c6a98c`  |
| 822    | No file              | `baef38c6a98c`  |
| 814    | No file              | `baef38c6a98c`  |
| 805    | No file              | `baef38c6a98c`  |
| 794    | No file              | `baef38c6a98c`  |
| 787    | No file              | `baef38c6a98c`  |
| 780    | No file              | `baef38c6a98c`  |
| 771    | No file              | `baef38c6a98c`  |
| 760    | No file              | `baef38c6a98c`  |
| 748    | No file              | `baef38c6a98c`  |
| 741    | No file              | `baef38c6a98c`  |
| 736    | No file              | `baef38c6a98c`  |
| 731    | No file              | `baef38c6a98c`  |
| 723    | No file              | `baef38c6a98c`  |
| 711    | No file              | `baef38c6a98c`  |
| 707    | No file              | `baef38c6a98c`  |
| 697    | No file              | `baef38c6a98c`  |
| 689    | No file              | `baef38c6a98c`  |
| 683    | No file              | `baef38c6a98c`  |
| 678    | No file              | `baef38c6a98c`  |
| 670    | No file              | `baef38c6a98c`  |
| 661    | No file              | `baef38c6a98c`  |
| 656    | No file              | `baef38c6a98c`  |
| 652    | No file              | `baef38c6a98c`  |
| 643    | No file              | `baef38c6a98c`  |
| 637    | No file              | `baef38c6a98c`  |
| 630    | No file              | `baef38c6a98c`  |
| 627    | No file              | `baef38c6a98c`  |
| 621    | No file              | `baef38c6a98c`  |
| 617    | No file              | `baef38c6a98c`  |
| 615    | No file              | `baef38c6a98c`  |
| 606    | No file              | `baef38c6a98c`  |
| 599    | No file              | `baef38c6a98c`  |
| 592    | No file              | `baef38c6a98c`  |
| 586    | No file              | `baef38c6a98c`  |
| 577    | No file              | `baef38c6a98c`  |
| 569    | No file              | `baef38c6a98c`  |
| 561    | No file              | `baef38c6a98c`  |
| 554    | No file              | `baef38c6a98c`  |
| 542    | No file              | `baef38c6a98c`  |
| 532    | No file              | `baef38c6a98c`  |
| 531    | No file              | `baef38c6a98c`  |
| 526    | No file              | `baef38c6a98c`  |
| 521    | No file              | `baef38c6a98c`  |
| 517    | No file              | `baef38c6a98c`  |
| 510    | No file              | `baef38c6a98c`  |
| 508    | No file              | `baef38c6a98c`  |
| 504    | No file              | `baef38c6a98c`  |
| 497    | No file              | `baef38c6a98c`  |
| 491    | No file              | `baef38c6a98c`  |
| 485    | No file              | `baef38c6a98c`  |
| 478    | No file              | `baef38c6a98c`  |
| 472    | No file              | `baef38c6a98c`  |
| 466    | No file              | `baef38c6a98c`  |
| 457    | No file              | `baef38c6a98c`  |
| 452    | No file              | `baef38c6a98c`  |
| 449    | No file              | `baef38c6a98c`  |
| 435    | No file              | `baef38c6a98c`  |

<!-- versions:end -->

## Companion Files

| File                            | Required | Role                                           |
| ------------------------------- | -------- | ---------------------------------------------- |
| `characterspawntypeoffset.dbss` | Optional | Maps `character_id` to the record offset; the main file can be walked without it |

The Spawn Regions and Spawns columns come from [`regionclientdata_en_.xml`](../other/regionclientdata_xml.md), which places 4,522 of the 24,516 characters (client 3561).

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_id`, a character key, to a u32. `roles` holds one
more byte, for a `SpawnType` value `46`. That byte is `0` on all 24,516 records
of client 3561, and `CppEnums.SpawnType` of that client still ends at `45`.

### File Layout

| Offset  | Type          | Field   | Notes                                  |
| ------- | ------------- | ------- | -------------------------------------- |
| `+0x00` | u32           | count   | Number of records; observed `24,017` in the pre-2026-09-27 fixture, `24,551` in the 2026-09-27 client |
| `+0x04` | Record[count] | records | See Record                             |

### Record (51 bytes)

| Offset  | Type   | Field        | Notes                                                        |
| ------- | ------ | ------------ | ------------------------------------------------------------ |
| `+0x00` | u32    | character_id | Unique; equals the offset-table key                          |
| `+0x04` | u8[47] | roles        | One byte per `SpawnType` value, each `0` or `1`; see Enum Values |

### `characterspawntypeoffset.dbss`

A parallel lookup index with one entry per main-file record.

| Offset              | Type                | Field          | Notes                                            |
| ------------------- | ------------------- | -------------- | ------------------------------------------------ |
| `+0x00`             | char[4]             | magic          | `PABR` (ASCII)                                   |
| `+0x04`             | u32                 | count          | Number of index records; matches main file count |
| `+0x08`             | Index Record[count] | records        | See Index Record                                 |
| `records+0x00`      | String Table        | string_table   | The 12-byte trailer starts here; see String Table |
| `string_table+0x00` | u32                 | end_of_records | Byte offset of end-of-records in this file       |
| `string_table+0x04` | u32                 | zero           | Always `0`                                       |

### Index Record (12 bytes)

| Offset  | Type | Field        | Notes                                      |
| ------- | ---- | ------------ | ------------------------------------------ |
| `+0x00` | u32  | character_id | Equals the record's own `character_id`     |
| `+0x04` | u32  | offset       | Byte offset into `characterspawntype.dbss` |
| `+0x08` | u32  | size         | Record byte count; always 51               |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 2

`character_id` is a u16 and `roles` holds 46 bytes, `SpawnType` values `0` to
`45`. The index `size` is `48`.

### Record (48 bytes)

| Offset  | Type   | Field        | Notes                                                        |
| ------- | ------ | ------------ | ------------------------------------------------------------ |
| `+0x00` | u16    | character_id | |
| `+0x02` | u8[46] | roles | |

### Index Record (10 bytes)

| Offset  | Type | Field        | Notes                                      |
| ------- | ---- | ------------ | ------------------------------------------ |
| `+0x00` | u16  | character_id | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Layout 1

On client 1784 `roles` holds 42 bytes, `SpawnType` values `0` to `41`, and
the record is 44 bytes. Values `42` to `45` came later. On the 15,449
characters clients 1784 and 3473 both hold, each of the 42 bytes agrees
with the same value on client 3473 for at least 15,422 of them. Only the
Record differs from Layout 2. The index `size` is `44`.

### Record (44 bytes)

| Offset  | Type   | Field        | Notes                          |
| ------- | ------ | ------------ | ------------------------------ |
| `+0x00` | u16    | character_id |                                |
| `+0x02` | u8[42] | roles        | `SpawnType` values `0` to `41` |

## Enum Values

### SpawnType

Names come from `CppEnums.SpawnType` in `luacscript/x64/include/global_define_cpp_enum.luac`, in the client's spelling without the `eSpawnType_` prefix. The enum has no name for value `41`, although one record sets it. Counts and examples are from the pre-2026-09-27 fixture.

The Navi label is the text the town NPC navigation widget shows for the role: `luacscript/x64/widget/townnpcnavi/panel_widget_townnpcnavi.luac` builds its label table as `SpawnType.<name>` -> `PAGetString(Defines.StringSheet_GAME, "LUA_WIDGET_TOWNNPCNAVI_NPCTYPETEXT_<n>")`, read from the Lua 5.1 bytecode on client 3458. The column shows `_<n>` and its English LOC text (type `37`, see [`stringtable.bss`](../bss/stringtable_bss.md)). 35 values have a label; values 1 to 32 use their own number, `SupplyShop` uses `_39`, `RandomShopDay` `_34` and `Instrument` `_35`. The widget uses no key for the rest, and keys `_33`, `_36`, `_37` and `_38` (Delivery, Black Spirit's Training, Abyssal Well, Silver (Church) Buffs) are not in its table. Three of those name roles the widget leaves out, so the handler uses them too (marked *not in widget* below): `_36` for `TraningVehicleShop` (its holder Hiznak is titled `<Black Spirit's Training>`), `_37` for `AbyssOneEnterPosGuide` and `_38` for `ChurchBuff`. `_33` fits no role clearly. The hash function is unknown but depends on the key string alone, so the handler stores the 38 key hashes (`navi_labels.py`) and a test checks them against `stringtable.bss`.

The offsets are those of Layout 3. In the older layouts `character_id` is a
u16, so each offset is 2 lower.

| Value | Offset  | SpawnType | Navi label | Records | Example |
| ----: | ------- | --------- | ---------- | ------: | ------- |
| 0 | `+0x04` | `NormalNpc` |  | 21,561 | Weakkebi (`47183`) |
| 1 | `+0x05` | `SkillTrainer` | `_1` Skill Instructor | 52 | Valks (`47653`) |
| 2 | `+0x06` | `ItemRepairer` | `_2` Repair | 255 | Alper (`47659`) |
| 3 | `+0x07` | `ShopMerchant` | `_3` General Shop | 299 | Jackson (`47727`) |
| 4 | `+0x08` | `ImportantNpc` | `_4` Important Conversation | 2,272 | Edania Merchant (`47759`) |
| 5 | `+0x09` | `TradeMerchant` | `_5` Trade Manager | 124 | Roig Mills (`47651`) |
| 6 | `+0x0A` | `WareHouse` | `_6` Storage | 33 | Erdin (`47665`) |
| 7 | `+0x0B` | `Stable` | `_7` Stable | 91 | Alper (`47659`) |
| 8 | `+0x0C` | `Wharf` | `_8` Wharf | 38 | Akin (`47670`) |
| 9 | `+0x0D` | `Transfer` | `_9` Transport | 31 | Erdin (`47665`) |
| 10 | `+0x0E` | `Intimacy` | `_10` Conversation | 2,145 | Jackson (`47727`) |
| 11 | `+0x0F` | `Guild` | `_11` Guild | 16 | Selim (`47666`) |
| 12 | `+0x10` | `Explorer` | `_12` Exploration | 494 | Zaid (`47741`) |
| 13 | `+0x11` | `Inn` | `_13` Inn | 0 |  |
| 14 | `+0x12` | `Auction` | `_14` Auction | 38 | Taner (`47657`) |
| 15 | `+0x13` | `Mating` | `_15` Merchant | 45 | Alper (`47659`) |
| 16 | `+0x14` | `Potion` | `_16` General Goods | 141 | Eileen (`47649`) |
| 17 | `+0x15` | `Weapon` | `_17` Weapons/Armor | 99 | Ferit (`47658`) |
| 18 | `+0x16` | `Jewel` | `_18` Jeweler | 15 | Emet (`47662`) |
| 19 | `+0x17` | `Furniture` | `_19` Furniture | 38 | Ergin (`47656`) |
| 20 | `+0x18` | `Collect` | `_20` Material | 58 | Daon (`47301`) |
| 21 | `+0x19` | `Fish` | `_21` Fishing Vendor | 37 | Akin (`47670`) |
| 22 | `+0x1A` | `Worker` | `_22` Work Supervisor | 30 | Serdar (`47671`) |
| 23 | `+0x1B` | `Alchemy` | `_23` Alchemist | 0 |  |
| 24 | `+0x1C` | `GuildShop` | `_24` Guild Shop | 59 | Zafer (`47661`) |
| 25 | `+0x1D` | `ItemMarket` | `_25` Central Market | 21 | Taner (`47657`) |
| 26 | `+0x1E` | `TerritorySupply` | `_26` Imperial Delivery | 7 | Heira (`46010`) |
| 27 | `+0x1F` | `TerritoryTrade` | `_27` Imperial Trading | 0 |  |
| 28 | `+0x20` | `Smuggle` | `_28` Smuggle | 0 |  |
| 29 | `+0x21` | `Cook` | `_29` Cooking | 34 | Vargas (`47740`) |
| 30 | `+0x22` | `PC` | `_30` Oasis Vendor | 0 |  |
| 31 | `+0x23` | `Grocery` | `_31` Stable Merchant | 79 | Alper (`47659`) |
| 32 | `+0x24` | `RandomShop` | `_32` Random Shop | 22 | Patrigio (`47673`), the night vendor |
| 33 | `+0x25` | `SupplyShop` | `_39` Imperial Crafting Delivery | 12 | Faruk (`47663`) |
| 34 | `+0x26` | `RandomShopDay` | `_34` Random Shop | 10 | Morco (`47466`), the day vendor |
| 35 | `+0x27` | `FishSupplyShop` |  | 12 | Burak (`47668`) |
| 36 | `+0x28` | `GuildSupplyShop` |  | 0 |  |
| 37 | `+0x29` | `GuildStable` |  | 17 | Zafer (`47661`) |
| 38 | `+0x2A` | `GuildWharf` |  | 19 | Vedat (`47669`) |
| 39 | `+0x2B` | `PcRoomStable` |  | 0 |  |
| 40 | `+0x2C` | `Instrument` | `_35` Instruments | 4 | Artina (`59267`) |
| 41 | `+0x2D` | `Unknown41` |  | 1 | Miles (`59279`), the Grand Prix quest giver |
| 42 | `+0x2E` | `TraningVehicleShop` | `_36` Black Spirit's Training (not in widget) | 9 | Hiznak (`47022`) |
| 43 | `+0x2F` | `AbyssOneEnterPosGuide` | `_37` Abyssal Well (not in widget) | 15 | The Magnus Entrance - Well (`61263`) |
| 44 | `+0x30` | `ChangeMarniStone` |  | 1 | Wacky Toshi (`44638`) |
| 45 | `+0x31` | `ChurchBuff` | `_38` Silver (Church) Buffs (not in widget) | 21 | Edania Merchant (`47766`) |

Checked in game: Wacky Toshi (`ChangeMarniStone`) exchanges Marni stones, and Miles (value `41`) hands out the Grand Prix quests, `[Daily] Grand Prix, Become the Best` (4549/11) and `[Weekly] Old Moon Grand Prix, Rider of Honor` (4549/10).

The roles fit the NPCs they are set on: stable keepers carry `Stable` and `Mating`, arms dealers `ItemRepairer` and `Weapon`, node managers `Explorer`, and the Magnus entrance wells `AbyssOneEnterPosGuide`.

## Notes

- Every record sets at least one role. 21,561 records set only `NormalNpc` (22,055 in the 2026-09-27 client), and no record sets `NormalNpc` together with another role; the other 2,456 (2,496) are service NPCs.
- Header overrides (`roleLabels` in the handler's `lang/en.json`), for roles without a Navi label or where it is too vague. `role_labels.py` combines them with the Navi labels, and the `npcsimply.bss` Kind column uses the same names:
  - `NormalNpc`: Normal NPC; no game text.
  - `RandomShop` / `RandomShopDay`: Night Vendor / Day Vendor, since both share the Navi label Random Shop (see below).
  - `FishSupplyShop`: Imperial Fishing Delivery, Burak's (`47668`) title and LOC type 32 function label.
  - `GuildStable`: Guild Stable, to match Guild Wharf; Zafer's (`47661`) LOC type 32 function label is "Manage Guild Mounts".
  - `GuildWharf`: Guild Wharf, Vedat's (`47669`) LOC type 32 function label.
  - `41`: Grand Prix, see Value 41.
  - `ChangeMarniStone`: Marni's Stone, Wacky Toshi's (`44638`) LOC type 32 function label.
- On client 3458 the 23 `RandomShop` holders are Patrigio, Dipados and Ruelle, all `<Black Market>` except Patrigio `57157` (`<Cron Gift Shop>`, probably a shop variant), and the game calls Patrigio "the night vendor" in dialogue (LOC type 39). The 10 `RandomShopDay` holders are all Morco, who only spawns in the daytime; LOC titles him `<Crow Merchant Guild>`, but in game he shows `<Day Vendor>`, a title no LOC string holds.
- 103 distinct role patterns occur (102 in the 2026-09-27 client).
- `Inn`, `Alchemy`, `TerritoryTrade`, `Smuggle`, `PC`, `GuildSupplyShop` and `PcRoomStable` are set on no record.
- An earlier version of this doc read `+0x00` as a u32 entity ID and the flags from `+0x04`. That turned the `NormalNpc` and `SkillTrainer` bytes into a fake "entity namespace" in the high 16 bits (entity `82176` is character `16640` with `NormalNpc` set) and shifted every flag index by two.
- Records are stored in offset-table order, not sorted by `character_id`.
- `ChurchBuff` (value `45`) marks the church buff sellers. The NPC's Chat option sells `[Blessing] Adventure's Boon` (120 or 300 minutes; see `buff_dbss.md`). Checked in game on Ottavio Ferre (`40016`, 2026-09-28), and all 16 NPCs in the [Black Desert Foundry, Church Buff Locations guide](https://www.blackdesertfoundry.com/church-buff-locations-guide/) carry `ChurchBuff` in client 3458. The six Land of the Morning Light NPCs among them (`47210`, `47244`, `47276`, `47349`, `47551`, `47596`) also sell the same buff as "Special Revitalizing Gukbap" for Sangpyeong Coins, per the guide. The other four holders are missing from the guide but sell the buff too, checked in game (2026-09-28): Gray Biants (`40606`, Elionian Priest), Bokhee (`47570`, Little Auntie), the Hashashin Statue (`47672`) and Tenochti (`47750`, Priest). So all 20 holders in client 3458 are church buff sellers.
- Earlier versions of this doc took Zario and Resh as `ChurchBuff` examples from the pre-update fixture (the table's example `47766` is from there). The 2026-09-27 update reuses character IDs, and in client 3458 Zario (`47766`) is a Fish Vendor with `Fish` and Resh (`47764`) a Material Vendor with `Collect`, neither with `ChurchBuff`. That matches the game (2026-09-28): Zario sells Ship License: Raft and Breezy Crystal, and Resh runs a shop and an exchange (Magical Lightstone Crystal or Sharp Black Crystal Shard for Margahan's Fragment).

## Open Questions

### Clients 1897 to 2327

Their records fit no layout. The index `size` is `45` on client 1897
and `47` on client 2327, so `roles` holds 43 and 45 bytes there. Which
clients hold which size, and which `SpawnType` values the added bytes are,
is not checked yet.

### Value 46

Client 3561 added a 47th role byte. It is `0` on every record there, and that
client's `CppEnums.SpawnType` ends at `ChurchBuff` (`45`), so its role has no
name yet.

### Value 41

The client enum skips `41`, but Miles (`59279`) sets it, together with `ItemRepairer`, `ImportantNpc` and `Grocery`. In game Miles gives the Grand Prix quests, so `41` is probably a Grand Prix (horse racing) role. As far as I know he is the only Grand Prix NPC (2026-09-27), which fits a single record, but there is no second case to confirm the name. Client 1784 sets `41` on Miles alone too, with `ImportantNpc` and `Grocery`. The table labels the column Grand Prix (`roleLabels`); the parser keeps `Unknown41` because the client enum has no name for it.
