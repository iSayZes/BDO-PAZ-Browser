# `regiondropitem.dbss` Format

## Purpose

The drop items of a hunting ground: per row the regions it covers, the items
that drop there and the AP the ground asks for. `regiondropitemoffset.dbss`
is the index into it, and
[`regiondropitemsortedregionkey.bss`](../bss/regiondropitemsortedregionkey_bss.md)
lists the row keys in display order. Client 2970 and later ship none of the
three, and neither do clients 1313 to 1327.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes | Records       | Row bytes                |
| ------ | -------------- | --------------------------- | ----- | ------------- | ------------------------ |
| 1      | 1246 and later | `regiondropitem.dbss`       | 6,488 | 68 Row        | 46 to 160, 95 on average |
| 1      | 1246 and later | `regiondropitemoffset.dbss` | 684   | 68 Offset Row | 10                       |

| Layout | File                        | Known            | Unknown    |
| ------ | --------------------------- | ---------------- | ---------- |
| 1      | `regiondropitem.dbss`       | 6,488 B (100.0%) | 0 B (0.0%) |
| 1      | `regiondropitemoffset.dbss` | 684 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `9d2c6c568c15`  |
| 3561   | No file  | `9d2c6c568c15`  |
| 3537   | No file  | `9d2c6c568c15`  |
| 3483   | No file  | `9d2c6c568c15`  |
| 3482   | No file  | `9d2c6c568c15`  |
| 3474   | No file  | `9d2c6c568c15`  |
| 3473   | No file  | `9d2c6c568c15`  |
| 3464   | No file  | `9d2c6c568c15`  |
| 3458   | No file  | `9d2c6c568c15`  |
| 3454   | No file  | `9d2c6c568c15`  |
| 3444   | No file  | `9d2c6c568c15`  |
| 3435   | No file  | `9d2c6c568c15`  |
| 3426   | No file  | `9d2c6c568c15`  |
| 3418   | No file  | `9d2c6c568c15`  |
| 3412   | No file  | `9d2c6c568c15`  |
| 3402   | No file  | `9d2c6c568c15`  |
| 3396   | No file  | `9d2c6c568c15`  |
| 3387   | No file  | `9d2c6c568c15`  |
| 3381   | No file  | `9d2c6c568c15`  |
| 3373   | No file  | `9d2c6c568c15`  |
| 3364   | No file  | `9d2c6c568c15`  |
| 3356   | No file  | `9d2c6c568c15`  |
| 3349   | No file  | `9d2c6c568c15`  |
| 3342   | No file  | `9d2c6c568c15`  |
| 3335   | No file  | `9d2c6c568c15`  |
| 3326   | No file  | `9d2c6c568c15`  |
| 3321   | No file  | `9d2c6c568c15`  |
| 3314   | No file  | `9d2c6c568c15`  |
| 3303   | No file  | `9d2c6c568c15`  |
| 3302   | No file  | `9d2c6c568c15`  |
| 3293   | No file  | `9d2c6c568c15`  |
| 3283   | No file  | `9d2c6c568c15`  |
| 3275   | No file  | `9d2c6c568c15`  |
| 3267   | No file  | `9d2c6c568c15`  |
| 3258   | No file  | `9d2c6c568c15`  |
| 3251   | No file  | `9d2c6c568c15`  |
| 3242   | No file  | `9d2c6c568c15`  |
| 3235   | No file  | `9d2c6c568c15`  |
| 3229   | No file  | `9d2c6c568c15`  |
| 3212   | No file  | `9d2c6c568c15`  |
| 3203   | No file  | `9d2c6c568c15`  |
| 3193   | No file  | `9d2c6c568c15`  |
| 3186   | No file  | `9d2c6c568c15`  |
| 3177   | No file  | `9d2c6c568c15`  |
| 3169   | No file  | `9d2c6c568c15`  |
| 3158   | No file  | `9d2c6c568c15`  |
| 3151   | No file  | `9d2c6c568c15`  |
| 3144   | No file  | `9d2c6c568c15`  |
| 3133   | No file  | `9d2c6c568c15`  |
| 3125   | No file  | `9d2c6c568c15`  |
| 3118   | No file  | `9d2c6c568c15`  |
| 3111   | No file  | `9d2c6c568c15`  |
| 3103   | No file  | `9d2c6c568c15`  |
| 3095   | No file  | `9d2c6c568c15`  |
| 3086   | No file  | `9d2c6c568c15`  |
| 3072   | No file  | `9d2c6c568c15`  |
| 3062   | No file  | `9d2c6c568c15`  |
| 3052   | No file  | `9d2c6c568c15`  |
| 3045   | No file  | `9d2c6c568c15`  |
| 3037   | No file  | `9d2c6c568c15`  |
| 3030   | No file  | `9d2c6c568c15`  |
| 3021   | No file  | `9d2c6c568c15`  |
| 3012   | No file  | `9d2c6c568c15`  |
| 3002   | No file  | `9d2c6c568c15`  |
| 2995   | No file  | `9d2c6c568c15`  |
| 2987   | No file  | `9d2c6c568c15`  |
| 2978   | No file  | `9d2c6c568c15`  |
| 2970   | No file  | `9d2c6c568c15`  |
| 2959   | Layout 1 | `9d2c6c568c15`  |
| 2951   | Layout 1 | `9d2c6c568c15`  |
| 2942   | Layout 1 | `9d2c6c568c15`  |
| 2935   | Layout 1 | `9d2c6c568c15`  |
| 2932   | Layout 1 | `9d2c6c568c15`  |
| 2923   | Layout 1 | `9d2c6c568c15`  |
| 2919   | Layout 1 | `9d2c6c568c15`  |
| 2907   | Layout 1 | `9d2c6c568c15`  |
| 2900   | Layout 1 | `9d2c6c568c15`  |
| 2891   | Layout 1 | `9d2c6c568c15`  |
| 2882   | Layout 1 | `9d2c6c568c15`  |
| 2872   | Layout 1 | `9d2c6c568c15`  |
| 2863   | Layout 1 | `9d2c6c568c15`  |
| 2855   | Layout 1 | `9d2c6c568c15`  |
| 2849   | Layout 1 | `9d2c6c568c15`  |
| 2844   | Layout 1 | `9d2c6c568c15`  |
| 2834   | Layout 1 | `9d2c6c568c15`  |
| 2825   | Layout 1 | `9d2c6c568c15`  |
| 2819   | Layout 1 | `9d2c6c568c15`  |
| 2811   | Layout 1 | `9d2c6c568c15`  |
| 2803   | Layout 1 | `9d2c6c568c15`  |
| 2794   | Layout 1 | `9d2c6c568c15`  |
| 2783   | Layout 1 | `9d2c6c568c15`  |
| 2774   | Layout 1 | `9d2c6c568c15`  |
| 2765   | Layout 1 | `9d2c6c568c15`  |
| 2756   | Layout 1 | `9d2c6c568c15`  |
| 2750   | Layout 1 | `9d2c6c568c15`  |
| 2743   | Layout 1 | `9d2c6c568c15`  |
| 2736   | Layout 1 | `9d2c6c568c15`  |
| 2726   | Layout 1 | `9d2c6c568c15`  |
| 2717   | Layout 1 | `9d2c6c568c15`  |
| 2709   | Layout 1 | `9d2c6c568c15`  |
| 2703   | Layout 1 | `9d2c6c568c15`  |
| 2695   | Layout 1 | `9d2c6c568c15`  |
| 2684   | Layout 1 | `9d2c6c568c15`  |
| 2672   | Layout 1 | `9d2c6c568c15`  |
| 2665   | Layout 1 | `9d2c6c568c15`  |
| 2657   | Layout 1 | `9d2c6c568c15`  |
| 2649   | Layout 1 | `9d2c6c568c15`  |
| 2644   | Layout 1 | `9d2c6c568c15`  |
| 2637   | Layout 1 | `9d2c6c568c15`  |
| 2629   | Layout 1 | `9d2c6c568c15`  |
| 2619   | Layout 1 | `9d2c6c568c15`  |
| 2612   | Layout 1 | `9d2c6c568c15`  |
| 2606   | Layout 1 | `9d2c6c568c15`  |
| 2602   | Layout 1 | `9d2c6c568c15`  |
| 2601   | Layout 1 | `9d2c6c568c15`  |
| 2592   | Layout 1 | `9d2c6c568c15`  |
| 2583   | Layout 1 | `9d2c6c568c15`  |
| 2575   | Layout 1 | `9d2c6c568c15`  |
| 2567   | Layout 1 | `9d2c6c568c15`  |
| 2560   | Layout 1 | `9d2c6c568c15`  |
| 2553   | Layout 1 | `9d2c6c568c15`  |
| 2545   | Layout 1 | `9d2c6c568c15`  |
| 2538   | Layout 1 | `9d2c6c568c15`  |
| 2529   | Layout 1 | `9d2c6c568c15`  |
| 2519   | Layout 1 | `9d2c6c568c15`  |
| 2513   | Layout 1 | `9d2c6c568c15`  |
| 2510   | Layout 1 | `9d2c6c568c15`  |
| 2507   | Layout 1 | `9d2c6c568c15`  |
| 2503   | Layout 1 | `9d2c6c568c15`  |
| 2498   | Layout 1 | `9d2c6c568c15`  |
| 2492   | Layout 1 | `9d2c6c568c15`  |
| 2487   | Layout 1 | `9d2c6c568c15`  |
| 2480   | Layout 1 | `9d2c6c568c15`  |
| 2474   | Layout 1 | `9d2c6c568c15`  |
| 2468   | Layout 1 | `9d2c6c568c15`  |
| 2460   | Layout 1 | `9d2c6c568c15`  |
| 2453   | Layout 1 | `9d2c6c568c15`  |
| 2444   | Layout 1 | `9d2c6c568c15`  |
| 2438   | Layout 1 | `9d2c6c568c15`  |
| 2434   | Layout 1 | `9d2c6c568c15`  |
| 2429   | Layout 1 | `9d2c6c568c15`  |
| 2421   | Layout 1 | `9d2c6c568c15`  |
| 2414   | Layout 1 | `9d2c6c568c15`  |
| 2407   | Layout 1 | `9d2c6c568c15`  |
| 2401   | Layout 1 | `9d2c6c568c15`  |
| 2397   | Layout 1 | `9d2c6c568c15`  |
| 2393   | Layout 1 | `9d2c6c568c15`  |
| 2384   | Layout 1 | `9d2c6c568c15`  |
| 2378   | Layout 1 | `9d2c6c568c15`  |
| 2372   | Layout 1 | `9d2c6c568c15`  |
| 2358   | Layout 1 | `9d2c6c568c15`  |
| 2352   | Layout 1 | `9d2c6c568c15`  |
| 2347   | Layout 1 | `9d2c6c568c15`  |
| 2343   | Layout 1 | `9d2c6c568c15`  |
| 2335   | Layout 1 | `9d2c6c568c15`  |
| 2327   | Layout 1 | `9d2c6c568c15`  |
| 2324   | Layout 1 | `9d2c6c568c15`  |
| 2319   | Layout 1 | `9d2c6c568c15`  |
| 2313   | Layout 1 | `9d2c6c568c15`  |
| 2308   | Layout 1 | `9d2c6c568c15`  |
| 2302   | Layout 1 | `9d2c6c568c15`  |
| 2295   | Layout 1 | `9d2c6c568c15`  |
| 2290   | Layout 1 | `9d2c6c568c15`  |
| 2284   | Layout 1 | `9d2c6c568c15`  |
| 2276   | Layout 1 | `9d2c6c568c15`  |
| 2269   | Layout 1 | `9d2c6c568c15`  |
| 2259   | Layout 1 | `9d2c6c568c15`  |
| 2250   | Layout 1 | `9d2c6c568c15`  |
| 2243   | Layout 1 | `9d2c6c568c15`  |
| 2235   | Layout 1 | `9d2c6c568c15`  |
| 2229   | Layout 1 | `9d2c6c568c15`  |
| 2224   | Layout 1 | `9d2c6c568c15`  |
| 2218   | Layout 1 | `9d2c6c568c15`  |
| 2215   | Layout 1 | `9d2c6c568c15`  |
| 2207   | Layout 1 | `9d2c6c568c15`  |
| 2203   | Layout 1 | `9d2c6c568c15`  |
| 2196   | Layout 1 | `9d2c6c568c15`  |
| 2192   | Layout 1 | `9d2c6c568c15`  |
| 2189   | Layout 1 | `9d2c6c568c15`  |
| 2183   | Layout 1 | `9d2c6c568c15`  |
| 2179   | Layout 1 | `9d2c6c568c15`  |
| 2171   | Layout 1 | `9d2c6c568c15`  |
| 2163   | Layout 1 | `9d2c6c568c15`  |
| 2156   | Layout 1 | `9d2c6c568c15`  |
| 2151   | Layout 1 | `9d2c6c568c15`  |
| 2147   | Layout 1 | `9d2c6c568c15`  |
| 2142   | Layout 1 | `9d2c6c568c15`  |
| 2138   | Layout 1 | `9d2c6c568c15`  |
| 2134   | Layout 1 | `9d2c6c568c15`  |
| 2130   | Layout 1 | `9d2c6c568c15`  |
| 2122   | Layout 1 | `9d2c6c568c15`  |
| 2107   | Layout 1 | `9d2c6c568c15`  |
| 2098   | Layout 1 | `9d2c6c568c15`  |
| 2089   | Layout 1 | `9d2c6c568c15`  |
| 2081   | Layout 1 | `9d2c6c568c15`  |
| 2073   | Layout 1 | `9d2c6c568c15`  |
| 2067   | Layout 1 | `9d2c6c568c15`  |
| 2063   | Layout 1 | `9d2c6c568c15`  |
| 2059   | Layout 1 | `9d2c6c568c15`  |
| 2052   | Layout 1 | `9d2c6c568c15`  |
| 2044   | Layout 1 | `9d2c6c568c15`  |
| 2039   | Layout 1 | `9d2c6c568c15`  |
| 2032   | Layout 1 | `9d2c6c568c15`  |
| 2025   | Layout 1 | `9d2c6c568c15`  |
| 2011   | Layout 1 | `9d2c6c568c15`  |
| 2005   | Layout 1 | `9d2c6c568c15`  |
| 2000   | Layout 1 | `9d2c6c568c15`  |
| 1996   | Layout 1 | `9d2c6c568c15`  |
| 1991   | Layout 1 | `9d2c6c568c15`  |
| 1985   | Layout 1 | `9d2c6c568c15`  |
| 1980   | Layout 1 | `9d2c6c568c15`  |
| 1969   | Layout 1 | `9d2c6c568c15`  |
| 1964   | Layout 1 | `9d2c6c568c15`  |
| 1958   | Layout 1 | `9d2c6c568c15`  |
| 1950   | Layout 1 | `9d2c6c568c15`  |
| 1945   | Layout 1 | `9d2c6c568c15`  |
| 1937   | Layout 1 | `9d2c6c568c15`  |
| 1933   | Layout 1 | `9d2c6c568c15`  |
| 1927   | Layout 1 | `9d2c6c568c15`  |
| 1921   | Layout 1 | `9d2c6c568c15`  |
| 1914   | Layout 1 | `9d2c6c568c15`  |
| 1908   | Layout 1 | `9d2c6c568c15`  |
| 1897   | Layout 1 | `9d2c6c568c15`  |
| 1892   | Layout 1 | `9d2c6c568c15`  |
| 1886   | Layout 1 | `9d2c6c568c15`  |
| 1881   | Layout 1 | `9d2c6c568c15`  |
| 1871   | Layout 1 | `9d2c6c568c15`  |
| 1866   | Layout 1 | `9d2c6c568c15`  |
| 1862   | Layout 1 | `9d2c6c568c15`  |
| 1854   | Layout 1 | `9d2c6c568c15`  |
| 1846   | Layout 1 | `9d2c6c568c15`  |
| 1838   | Layout 1 | `9d2c6c568c15`  |
| 1832   | Layout 1 | `9d2c6c568c15`  |
| 1826   | Layout 1 | `9d2c6c568c15`  |
| 1822   | Layout 1 | `9d2c6c568c15`  |
| 1818   | Layout 1 | `9d2c6c568c15`  |
| 1804   | Layout 1 | `9d2c6c568c15`  |
| 1794   | Layout 1 | `9d2c6c568c15`  |
| 1790   | Layout 1 | `9d2c6c568c15`  |
| 1784   | Layout 1 | `9d2c6c568c15`  |
| 1774   | Layout 1 | `9d2c6c568c15`  |
| 1771   | Layout 1 | `9d2c6c568c15`  |
| 1762   | Layout 1 | `9d2c6c568c15`  |
| 1759   | Layout 1 | `9d2c6c568c15`  |
| 1754   | Layout 1 | `9d2c6c568c15`  |
| 1749   | Layout 1 | `9d2c6c568c15`  |
| 1743   | Layout 1 | `9d2c6c568c15`  |
| 1737   | Layout 1 | `9d2c6c568c15`  |
| 1731   | Layout 1 | `9d2c6c568c15`  |
| 1725   | Layout 1 | `9d2c6c568c15`  |
| 1717   | Layout 1 | `9d2c6c568c15`  |
| 1710   | Layout 1 | `9d2c6c568c15`  |
| 1704   | Layout 1 | `9d2c6c568c15`  |
| 1698   | Layout 1 | `9d2c6c568c15`  |
| 1690   | Layout 1 | `9d2c6c568c15`  |
| 1685   | Layout 1 | `9d2c6c568c15`  |
| 1680   | Layout 1 | `9d2c6c568c15`  |
| 1674   | Layout 1 | `9d2c6c568c15`  |
| 1668   | Layout 1 | `9d2c6c568c15`  |
| 1659   | Layout 1 | `9d2c6c568c15`  |
| 1649   | Layout 1 | `9d2c6c568c15`  |
| 1642   | Layout 1 | `9d2c6c568c15`  |
| 1636   | Layout 1 | `9d2c6c568c15`  |
| 1628   | Layout 1 | `9d2c6c568c15`  |
| 1622   | Layout 1 | `9d2c6c568c15`  |
| 1614   | Layout 1 | `9d2c6c568c15`  |
| 1608   | Layout 1 | `9d2c6c568c15`  |
| 1602   | Layout 1 | `9d2c6c568c15`  |
| 1598   | Layout 1 | `9d2c6c568c15`  |
| 1594   | Layout 1 | `9d2c6c568c15`  |
| 1590   | Layout 1 | `9d2c6c568c15`  |
| 1587   | Layout 1 | `9d2c6c568c15`  |
| 1584   | Layout 1 | `9d2c6c568c15`  |
| 1579   | Layout 1 | `9d2c6c568c15`  |
| 1572   | Layout 1 | `9d2c6c568c15`  |
| 1565   | Layout 1 | `9d2c6c568c15`  |
| 1559   | Layout 1 | `9d2c6c568c15`  |
| 1554   | Layout 1 | `9d2c6c568c15`  |
| 1547   | Layout 1 | `9d2c6c568c15`  |
| 1537   | Layout 1 | `9d2c6c568c15`  |
| 1529   | Layout 1 | `9d2c6c568c15`  |
| 1524   | Layout 1 | `9d2c6c568c15`  |
| 1519   | Layout 1 | `9d2c6c568c15`  |
| 1509   | Layout 1 | `9d2c6c568c15`  |
| 1506   | Layout 1 | `9d2c6c568c15`  |
| 1504   | Layout 1 | `9d2c6c568c15`  |
| 1500   | Layout 1 | `9d2c6c568c15`  |
| 1493   | Layout 1 | `9d2c6c568c15`  |
| 1489   | Layout 1 | `9d2c6c568c15`  |
| 1485   | Layout 1 | `9d2c6c568c15`  |
| 1481   | Layout 1 | `9d2c6c568c15`  |
| 1474   | Layout 1 | `9d2c6c568c15`  |
| 1466   | Layout 1 | `9d2c6c568c15`  |
| 1462   | Layout 1 | `9d2c6c568c15`  |
| 1459   | Layout 1 | `9d2c6c568c15`  |
| 1453   | Layout 1 | `9d2c6c568c15`  |
| 1450   | Layout 1 | `9d2c6c568c15`  |
| 1445   | Layout 1 | `9d2c6c568c15`  |
| 1439   | Layout 1 | `9d2c6c568c15`  |
| 1433   | Layout 1 | `9d2c6c568c15`  |
| 1430   | Layout 1 | `9d2c6c568c15`  |
| 1426   | Layout 1 | `9d2c6c568c15`  |
| 1421   | Layout 1 | `9d2c6c568c15`  |
| 1417   | Layout 1 | `9d2c6c568c15`  |
| 1416   | Layout 1 | `9d2c6c568c15`  |
| 1409   | Layout 1 | `9d2c6c568c15`  |
| 1405   | Layout 1 | `9d2c6c568c15`  |
| 1401   | Layout 1 | `9d2c6c568c15`  |
| 1396   | Layout 1 | `9d2c6c568c15`  |
| 1391   | Layout 1 | `9d2c6c568c15`  |
| 1390   | Layout 1 | `9d2c6c568c15`  |
| 1386   | Layout 1 | `9d2c6c568c15`  |
| 1381   | Layout 1 | `9d2c6c568c15`  |
| 1379   | Layout 1 | `9d2c6c568c15`  |
| 1372   | Layout 1 | `9d2c6c568c15`  |
| 1366   | Layout 1 | `9d2c6c568c15`  |
| 1364   | Layout 1 | `9d2c6c568c15`  |
| 1363   | Layout 1 | `9d2c6c568c15`  |
| 1360   | Layout 1 | `9d2c6c568c15`  |
| 1358   | Layout 1 | `9d2c6c568c15`  |
| 1355   | Layout 1 | `9d2c6c568c15`  |
| 1351   | Layout 1 | `9d2c6c568c15`  |
| 1348   | Layout 1 | `9d2c6c568c15`  |
| 1346   | Layout 1 | `9d2c6c568c15`  |
| 1341   | Layout 1 | `9d2c6c568c15`  |
| 1340   | Layout 1 | `9d2c6c568c15`  |
| 1338   | Layout 1 | `9d2c6c568c15`  |
| 1335   | Layout 1 | `9d2c6c568c15`  |
| 1333   | Layout 1 | `9d2c6c568c15`  |
| 1329   | Layout 1 | `9d2c6c568c15`  |
| 1327   | No file  | `9d2c6c568c15`  |
| 1324   | No file  | `9d2c6c568c15`  |
| 1321   | No file  | `9d2c6c568c15`  |
| 1319   | No file  | `9d2c6c568c15`  |
| 1318   | No file  | `9d2c6c568c15`  |
| 1316   | No file  | `9d2c6c568c15`  |
| 1313   | No file  | `9d2c6c568c15`  |
| 1311   | Layout 1 | `9d2c6c568c15`  |
| 1309   | Layout 1 | `9d2c6c568c15`  |
| 1304   | Layout 1 | `9d2c6c568c15`  |
| 1292   | Layout 1 | `9d2c6c568c15`  |
| 1286   | Layout 1 | `9d2c6c568c15`  |
| 1280   | Layout 1 | `9d2c6c568c15`  |
| 1276   | Layout 1 | `9d2c6c568c15`  |
| 1267   | Layout 1 | `9d2c6c568c15`  |
| 1261   | Layout 1 | `9d2c6c568c15`  |
| 1256   | Layout 1 | `9d2c6c568c15`  |
| 1250   | Layout 1 | `9d2c6c568c15`  |
| 1246   | Layout 1 | `9d2c6c568c15`  |
| 1239   | No file  | `9d2c6c568c15`  |
| 1230   | No file  | `9d2c6c568c15`  |
| 1226   | No file  | `9d2c6c568c15`  |
| 1220   | No file  | `9d2c6c568c15`  |
| 1217   | No file  | `9d2c6c568c15`  |
| 1211   | No file  | `9d2c6c568c15`  |
| 1210   | No file  | `9d2c6c568c15`  |
| 1208   | No file  | `9d2c6c568c15`  |
| 1203   | No file  | `9d2c6c568c15`  |
| 1197   | No file  | `9d2c6c568c15`  |
| 1194   | No file  | `9d2c6c568c15`  |
| 1192   | No file  | `9d2c6c568c15`  |
| 1187   | No file  | `9d2c6c568c15`  |
| 1183   | No file  | `9d2c6c568c15`  |
| 1177   | No file  | `9d2c6c568c15`  |
| 1173   | No file  | `9d2c6c568c15`  |
| 1167   | No file  | `9d2c6c568c15`  |
| 1164   | No file  | `9d2c6c568c15`  |
| 1156   | No file  | `9d2c6c568c15`  |
| 1149   | No file  | `9d2c6c568c15`  |
| 1144   | No file  | `9d2c6c568c15`  |
| 1137   | No file  | `9d2c6c568c15`  |
| 1132   | No file  | `9d2c6c568c15`  |
| 1127   | No file  | `9d2c6c568c15`  |
| 1122   | No file  | `9d2c6c568c15`  |
| 1118   | No file  | `9d2c6c568c15`  |
| 1114   | No file  | `9d2c6c568c15`  |
| 1109   | No file  | `9d2c6c568c15`  |
| 1102   | No file  | `9d2c6c568c15`  |
| 1096   | No file  | `9d2c6c568c15`  |
| 1088   | No file  | `9d2c6c568c15`  |
| 1081   | No file  | `9d2c6c568c15`  |
| 1076   | No file  | `9d2c6c568c15`  |
| 1069   | No file  | `9d2c6c568c15`  |
| 1064   | No file  | `9d2c6c568c15`  |
| 1058   | No file  | `9d2c6c568c15`  |
| 1051   | No file  | `9d2c6c568c15`  |
| 1044   | No file  | `9d2c6c568c15`  |
| 1036   | No file  | `9d2c6c568c15`  |
| 1026   | No file  | `9d2c6c568c15`  |
| 1016   | No file  | `9d2c6c568c15`  |
| 1009   | No file  | `9d2c6c568c15`  |
| 1005   | No file  | `9d2c6c568c15`  |
| 1000   | No file  | `9d2c6c568c15`  |
| 998    | No file  | `9d2c6c568c15`  |
| 990    | No file  | `9d2c6c568c15`  |
| 979    | No file  | `9d2c6c568c15`  |
| 972    | No file  | `9d2c6c568c15`  |
| 963    | No file  | `9d2c6c568c15`  |
| 955    | No file  | `9d2c6c568c15`  |
| 946    | No file  | `9d2c6c568c15`  |
| 938    | No file  | `9d2c6c568c15`  |
| 927    | No file  | `9d2c6c568c15`  |
| 911    | No file  | `9d2c6c568c15`  |
| 904    | No file  | `9d2c6c568c15`  |
| 899    | No file  | `9d2c6c568c15`  |
| 894    | No file  | `9d2c6c568c15`  |
| 885    | No file  | `9d2c6c568c15`  |
| 879    | No file  | `9d2c6c568c15`  |
| 872    | No file  | `9d2c6c568c15`  |
| 864    | No file  | `9d2c6c568c15`  |
| 855    | No file  | `9d2c6c568c15`  |
| 853    | No file  | `9d2c6c568c15`  |
| 845    | No file  | `9d2c6c568c15`  |
| 837    | No file  | `9d2c6c568c15`  |
| 829    | No file  | `9d2c6c568c15`  |
| 822    | No file  | `9d2c6c568c15`  |
| 814    | No file  | `9d2c6c568c15`  |
| 805    | No file  | `9d2c6c568c15`  |
| 794    | No file  | `9d2c6c568c15`  |
| 787    | No file  | `9d2c6c568c15`  |
| 780    | No file  | `9d2c6c568c15`  |
| 771    | No file  | `9d2c6c568c15`  |
| 760    | No file  | `9d2c6c568c15`  |
| 748    | No file  | `9d2c6c568c15`  |
| 741    | No file  | `9d2c6c568c15`  |
| 736    | No file  | `9d2c6c568c15`  |
| 731    | No file  | `9d2c6c568c15`  |
| 723    | No file  | `9d2c6c568c15`  |
| 711    | No file  | `9d2c6c568c15`  |
| 707    | No file  | `9d2c6c568c15`  |
| 697    | No file  | `9d2c6c568c15`  |
| 689    | No file  | `9d2c6c568c15`  |
| 683    | No file  | `9d2c6c568c15`  |
| 678    | No file  | `9d2c6c568c15`  |
| 670    | No file  | `9d2c6c568c15`  |
| 661    | No file  | `9d2c6c568c15`  |
| 656    | No file  | `9d2c6c568c15`  |
| 652    | No file  | `9d2c6c568c15`  |
| 643    | No file  | `9d2c6c568c15`  |
| 637    | No file  | `9d2c6c568c15`  |
| 630    | No file  | `9d2c6c568c15`  |
| 627    | No file  | `9d2c6c568c15`  |
| 621    | No file  | `9d2c6c568c15`  |
| 617    | No file  | `9d2c6c568c15`  |
| 615    | No file  | `9d2c6c568c15`  |
| 606    | No file  | `9d2c6c568c15`  |
| 599    | No file  | `9d2c6c568c15`  |
| 592    | No file  | `9d2c6c568c15`  |
| 586    | No file  | `9d2c6c568c15`  |
| 577    | No file  | `9d2c6c568c15`  |
| 569    | No file  | `9d2c6c568c15`  |
| 561    | No file  | `9d2c6c568c15`  |
| 554    | No file  | `9d2c6c568c15`  |
| 542    | No file  | `9d2c6c568c15`  |
| 532    | No file  | `9d2c6c568c15`  |
| 531    | No file  | `9d2c6c568c15`  |
| 526    | No file  | `9d2c6c568c15`  |
| 521    | No file  | `9d2c6c568c15`  |
| 517    | No file  | `9d2c6c568c15`  |
| 510    | No file  | `9d2c6c568c15`  |
| 508    | No file  | `9d2c6c568c15`  |
| 504    | No file  | `9d2c6c568c15`  |
| 497    | No file  | `9d2c6c568c15`  |
| 491    | No file  | `9d2c6c568c15`  |
| 485    | No file  | `9d2c6c568c15`  |
| 478    | No file  | `9d2c6c568c15`  |
| 472    | No file  | `9d2c6c568c15`  |
| 466    | No file  | `9d2c6c568c15`  |
| 457    | No file  | `9d2c6c568c15`  |
| 452    | No file  | `9d2c6c568c15`  |
| 449    | No file  | `9d2c6c568c15`  |
| 435    | No file  | `9d2c6c568c15`  |

<!-- versions:end -->

## Companion Files

| File                                | Required | Role                                                                              |
| ----------------------------------- | -------- | --------------------------------------------------------------------------------- |
| `regiondropitemoffset.dbss`         | Optional | `key -> (data_offset, data_size)` of every row. The rows can be walked without it |
| `regiondropitemsortedregionkey.bss` | Optional | The row keys sorted by `index`                                                    |
| `languagedata_en.loc`               | Optional | Item names, LOC type 0, and region names, LOC type 17                             |

All multi-byte values are little-endian.

## Layout 1

### File Layout

No `PABR` magic and no string table: a row count, then the rows back to
back to the end of the file.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 26 bytes + lists)

| Offset             | Type              | Field             | Notes                                                                     |
| ------------------ | ----------------- | ----------------- | ------------------------------------------------------------------------- |
| `+0x00`            | u32               | index             | Display order, each index once. The index file points here                |
| `+0x04`            | u16               | region_key        | Row key, equal to the first entry of `region_keys`                        |
| `+0x06`            | u64               | region_count      | `1` or `2` on every client checked                                        |
| `+0x0E`            | u16[region_count] | region_keys       | [`regioninfo.bss`](../bss/regioninfo_bss.md) keys                         |
| `region_keys+0x00` | u64               | item_count        | Number of items                                                           |
| `region_keys+0x08` | u32[item_count]   | item_keys         | `itemenchant.dbss` item IDs                                               |
| `item_keys+0x00`   | u32               | need_attack_point | AP the hunting ground asks for                                            |

The key is stored inside the row and not in front of it.

### `regiondropitemoffset.dbss`

| Offset  | Type              | Field | Notes                                |
| ------- | ----------------- | ----- | ------------------------------------ |
| `+0x00` | u32               | count | Equals the `regiondropitem.dbss` count |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer, see Offset Row |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes |
| ------- | ---- | ----------- | ----- |
| `+0x00` | u16  | key         | `region_key` of the row it points at |
| `+0x02` | u32  | data_offset | Row start, at `index` |
| `+0x06` | u32  | data_size   | The whole row |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are not in file order, and each one points at the row with its key.

## Field Names

The `RegionDropItem` sheet of the version 1784 server datasheets has the
columns `Index`, `RegionKey`, `Itemkey`, `NeedAttackPoint` and
`ContentsGroupKey`. The regions and the AP match on all 59 rows of the client
1784 file. The item lists match on 16 rows, and the sheet has five more rows
than the file, so it was edited after the file was built. No field of the
file holds `ContentsGroupKey`.
