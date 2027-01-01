# `worldmapmonster.dbss` Format

## Purpose

The monster markers of the world map: hunting zones, field and world bosses,
Black Shrine bosses, Abyssal Wells and the Pilgrim's Sanctum spots. One
variable-length record per marker with two Korean label lines and a name, the
world position, the marker illustration and an optional condition script.
LOC type 40 holds the translations.

Client 3537 ships the file as `worldmapmonsterstaticstatusmanager.bss`, in
Layout 3, and no longer ships `worldmapmonsteroffset.dbss`: the records
follow the count back to back, without the key copy in front of each. Clients
up to 3483 ship `worldmapmonster.dbss` and its offset file.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                     | Bytes  | Records                       | Row bytes                  |
| ------ | -------------- | ---------------------------------------- | ------ | ----------------------------- | -------------------------- |
| 3      | 3537 and later | `worldmapmonsterstaticstatusmanager.bss` | 38,153 | 211 Marker Record             | 134 to 273, 181 on average |
| 2      | 3251 to 3483   | `worldmapmonster.dbss`                   | 43,034 | 231 Marker Record, 231 Record | 138 to 277, 184 on average |
| 2      | 3251 to 3483   | `worldmapmonsteroffset.dbss`             | 2,314  | 231 Offset Row                | 10                         |
| 1      | 1565 to 1908   | `worldmapmonster.dbss`                   | 18,285 | 119 Marker Record, 119 Record | 124 to 214, 152 on average |
| 1      | 1565 to 1908   | `worldmapmonsteroffset.dbss`             | 1,194  | 119 Offset Row                | 10                         |

| Layout | File                                     | Known            | Unknown        |
| ------ | ---------------------------------------- | ---------------- | -------------- |
| 3      | `worldmapmonsterstaticstatusmanager.bss` | 35,832 B (93.9%) | 2,321 B (6.1%) |
| 2      | `worldmapmonster.dbss`                   | 40,493 B (94.1%) | 2,541 B (5.9%) |
| 2      | `worldmapmonsteroffset.dbss`             | 2,314 B (100.0%) | 0 B (0.0%)     |
| 1      | `worldmapmonster.dbss`                   | 17,809 B (97.4%) | 476 B (2.6%)   |
| 1      | `worldmapmonsteroffset.dbss`             | 1,194 B (100.0%) | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `c03cc7bf16d7`  |
| 3561   | Layout 3             | `c03cc7bf16d7`  |
| 3537   | Layout 3             | `c03cc7bf16d7`  |
| 3483   | Layout 2             | `c03cc7bf16d7`  |
| 3482   | Layout 2             | `c03cc7bf16d7`  |
| 3474   | Layout 2             | `c03cc7bf16d7`  |
| 3473   | Layout 2             | `c03cc7bf16d7`  |
| 3464   | Layout 2             | `c03cc7bf16d7`  |
| 3458   | Layout 2             | `c03cc7bf16d7`  |
| 3454   | Layout 2             | `c03cc7bf16d7`  |
| 3444   | Layout 2             | `c03cc7bf16d7`  |
| 3435   | Layout 2             | `c03cc7bf16d7`  |
| 3426   | Layout 2             | `c03cc7bf16d7`  |
| 3418   | Layout 2             | `c03cc7bf16d7`  |
| 3412   | Layout 2             | `c03cc7bf16d7`  |
| 3402   | Layout 2             | `c03cc7bf16d7`  |
| 3396   | Layout 2             | `c03cc7bf16d7`  |
| 3387   | Layout 2             | `c03cc7bf16d7`  |
| 3381   | Layout 2             | `c03cc7bf16d7`  |
| 3373   | Layout 2             | `c03cc7bf16d7`  |
| 3364   | Layout 2             | `c03cc7bf16d7`  |
| 3356   | Layout 2             | `c03cc7bf16d7`  |
| 3349   | Layout 2             | `c03cc7bf16d7`  |
| 3342   | Layout 2             | `c03cc7bf16d7`  |
| 3335   | Layout 2             | `c03cc7bf16d7`  |
| 3326   | Layout 2             | `c03cc7bf16d7`  |
| 3321   | Layout 2             | `c03cc7bf16d7`  |
| 3314   | Layout 2             | `c03cc7bf16d7`  |
| 3303   | Layout 2             | `c03cc7bf16d7`  |
| 3302   | Layout 2             | `c03cc7bf16d7`  |
| 3293   | Layout 2             | `c03cc7bf16d7`  |
| 3283   | Layout 2             | `c03cc7bf16d7`  |
| 3275   | Layout 2             | `c03cc7bf16d7`  |
| 3267   | Layout 2             | `c03cc7bf16d7`  |
| 3258   | Layout 2             | `c03cc7bf16d7`  |
| 3251   | Layout 2             | `c03cc7bf16d7`  |
| 3242   | No documented layout | `c03cc7bf16d7`  |
| 3235   | No documented layout | `c03cc7bf16d7`  |
| 3229   | No documented layout | `c03cc7bf16d7`  |
| 3212   | No documented layout | `c03cc7bf16d7`  |
| 3203   | No documented layout | `c03cc7bf16d7`  |
| 3193   | No documented layout | `c03cc7bf16d7`  |
| 3186   | No documented layout | `c03cc7bf16d7`  |
| 3177   | No documented layout | `c03cc7bf16d7`  |
| 3169   | No documented layout | `c03cc7bf16d7`  |
| 3158   | No documented layout | `c03cc7bf16d7`  |
| 3151   | No documented layout | `c03cc7bf16d7`  |
| 3144   | No documented layout | `c03cc7bf16d7`  |
| 3133   | No documented layout | `c03cc7bf16d7`  |
| 3125   | No documented layout | `c03cc7bf16d7`  |
| 3118   | No documented layout | `c03cc7bf16d7`  |
| 3111   | No documented layout | `c03cc7bf16d7`  |
| 3103   | No documented layout | `c03cc7bf16d7`  |
| 3095   | No documented layout | `c03cc7bf16d7`  |
| 3086   | No documented layout | `c03cc7bf16d7`  |
| 3072   | No documented layout | `c03cc7bf16d7`  |
| 3062   | No documented layout | `c03cc7bf16d7`  |
| 3052   | No documented layout | `c03cc7bf16d7`  |
| 3045   | No documented layout | `c03cc7bf16d7`  |
| 3037   | No documented layout | `c03cc7bf16d7`  |
| 3030   | No documented layout | `c03cc7bf16d7`  |
| 3021   | No documented layout | `c03cc7bf16d7`  |
| 3012   | No documented layout | `c03cc7bf16d7`  |
| 3002   | No documented layout | `c03cc7bf16d7`  |
| 2995   | No documented layout | `c03cc7bf16d7`  |
| 2987   | No documented layout | `c03cc7bf16d7`  |
| 2978   | No documented layout | `c03cc7bf16d7`  |
| 2970   | No documented layout | `c03cc7bf16d7`  |
| 2959   | No documented layout | `c03cc7bf16d7`  |
| 2951   | No documented layout | `c03cc7bf16d7`  |
| 2942   | No documented layout | `c03cc7bf16d7`  |
| 2935   | No documented layout | `c03cc7bf16d7`  |
| 2932   | No documented layout | `c03cc7bf16d7`  |
| 2923   | No documented layout | `c03cc7bf16d7`  |
| 2919   | No documented layout | `c03cc7bf16d7`  |
| 2907   | No documented layout | `c03cc7bf16d7`  |
| 2900   | No documented layout | `c03cc7bf16d7`  |
| 2891   | No documented layout | `c03cc7bf16d7`  |
| 2882   | No documented layout | `c03cc7bf16d7`  |
| 2872   | No documented layout | `c03cc7bf16d7`  |
| 2863   | No documented layout | `c03cc7bf16d7`  |
| 2855   | No documented layout | `c03cc7bf16d7`  |
| 2849   | No documented layout | `c03cc7bf16d7`  |
| 2844   | No documented layout | `c03cc7bf16d7`  |
| 2834   | No documented layout | `c03cc7bf16d7`  |
| 2825   | No documented layout | `c03cc7bf16d7`  |
| 2819   | No documented layout | `c03cc7bf16d7`  |
| 2811   | No documented layout | `c03cc7bf16d7`  |
| 2803   | No documented layout | `c03cc7bf16d7`  |
| 2794   | No documented layout | `c03cc7bf16d7`  |
| 2783   | No documented layout | `c03cc7bf16d7`  |
| 2774   | No documented layout | `c03cc7bf16d7`  |
| 2765   | No documented layout | `c03cc7bf16d7`  |
| 2756   | No documented layout | `c03cc7bf16d7`  |
| 2750   | No documented layout | `c03cc7bf16d7`  |
| 2743   | No documented layout | `c03cc7bf16d7`  |
| 2736   | No documented layout | `c03cc7bf16d7`  |
| 2726   | No documented layout | `c03cc7bf16d7`  |
| 2717   | No documented layout | `c03cc7bf16d7`  |
| 2709   | No documented layout | `c03cc7bf16d7`  |
| 2703   | No documented layout | `c03cc7bf16d7`  |
| 2695   | No documented layout | `c03cc7bf16d7`  |
| 2684   | No documented layout | `c03cc7bf16d7`  |
| 2672   | No documented layout | `c03cc7bf16d7`  |
| 2665   | No documented layout | `c03cc7bf16d7`  |
| 2657   | No documented layout | `c03cc7bf16d7`  |
| 2649   | No documented layout | `c03cc7bf16d7`  |
| 2644   | No documented layout | `c03cc7bf16d7`  |
| 2637   | No documented layout | `c03cc7bf16d7`  |
| 2629   | No documented layout | `c03cc7bf16d7`  |
| 2619   | No documented layout | `c03cc7bf16d7`  |
| 2612   | No documented layout | `c03cc7bf16d7`  |
| 2606   | No documented layout | `c03cc7bf16d7`  |
| 2602   | No documented layout | `c03cc7bf16d7`  |
| 2601   | No documented layout | `c03cc7bf16d7`  |
| 2592   | No documented layout | `c03cc7bf16d7`  |
| 2583   | No documented layout | `c03cc7bf16d7`  |
| 2575   | No documented layout | `c03cc7bf16d7`  |
| 2567   | No documented layout | `c03cc7bf16d7`  |
| 2560   | No documented layout | `c03cc7bf16d7`  |
| 2553   | No documented layout | `c03cc7bf16d7`  |
| 2545   | No documented layout | `c03cc7bf16d7`  |
| 2538   | No documented layout | `c03cc7bf16d7`  |
| 2529   | No documented layout | `c03cc7bf16d7`  |
| 2519   | No documented layout | `c03cc7bf16d7`  |
| 2513   | No documented layout | `c03cc7bf16d7`  |
| 2510   | No documented layout | `c03cc7bf16d7`  |
| 2507   | No documented layout | `c03cc7bf16d7`  |
| 2503   | No documented layout | `c03cc7bf16d7`  |
| 2498   | No documented layout | `c03cc7bf16d7`  |
| 2492   | No documented layout | `c03cc7bf16d7`  |
| 2487   | No documented layout | `c03cc7bf16d7`  |
| 2480   | No documented layout | `c03cc7bf16d7`  |
| 2474   | No documented layout | `c03cc7bf16d7`  |
| 2468   | No documented layout | `c03cc7bf16d7`  |
| 2460   | No documented layout | `c03cc7bf16d7`  |
| 2453   | No documented layout | `c03cc7bf16d7`  |
| 2444   | No documented layout | `c03cc7bf16d7`  |
| 2438   | No documented layout | `c03cc7bf16d7`  |
| 2434   | No documented layout | `c03cc7bf16d7`  |
| 2429   | No documented layout | `c03cc7bf16d7`  |
| 2421   | No documented layout | `c03cc7bf16d7`  |
| 2414   | No documented layout | `c03cc7bf16d7`  |
| 2407   | No documented layout | `c03cc7bf16d7`  |
| 2401   | No documented layout | `c03cc7bf16d7`  |
| 2397   | No documented layout | `c03cc7bf16d7`  |
| 2393   | No documented layout | `c03cc7bf16d7`  |
| 2384   | No documented layout | `c03cc7bf16d7`  |
| 2378   | No documented layout | `c03cc7bf16d7`  |
| 2372   | No documented layout | `c03cc7bf16d7`  |
| 2358   | No documented layout | `c03cc7bf16d7`  |
| 2352   | No documented layout | `c03cc7bf16d7`  |
| 2347   | No documented layout | `c03cc7bf16d7`  |
| 2343   | No documented layout | `c03cc7bf16d7`  |
| 2335   | No documented layout | `c03cc7bf16d7`  |
| 2327   | No documented layout | `c03cc7bf16d7`  |
| 2324   | No documented layout | `c03cc7bf16d7`  |
| 2319   | No documented layout | `c03cc7bf16d7`  |
| 2313   | No documented layout | `c03cc7bf16d7`  |
| 2308   | No documented layout | `c03cc7bf16d7`  |
| 2302   | No documented layout | `c03cc7bf16d7`  |
| 2295   | No documented layout | `c03cc7bf16d7`  |
| 2290   | No documented layout | `c03cc7bf16d7`  |
| 2284   | No documented layout | `c03cc7bf16d7`  |
| 2276   | No documented layout | `c03cc7bf16d7`  |
| 2269   | No documented layout | `c03cc7bf16d7`  |
| 2259   | No documented layout | `c03cc7bf16d7`  |
| 2250   | No documented layout | `c03cc7bf16d7`  |
| 2243   | No documented layout | `c03cc7bf16d7`  |
| 2235   | No documented layout | `c03cc7bf16d7`  |
| 2229   | No documented layout | `c03cc7bf16d7`  |
| 2224   | No documented layout | `c03cc7bf16d7`  |
| 2218   | No documented layout | `c03cc7bf16d7`  |
| 2215   | No documented layout | `c03cc7bf16d7`  |
| 2207   | No documented layout | `c03cc7bf16d7`  |
| 2203   | No documented layout | `c03cc7bf16d7`  |
| 2196   | No documented layout | `c03cc7bf16d7`  |
| 2192   | No documented layout | `c03cc7bf16d7`  |
| 2189   | No documented layout | `c03cc7bf16d7`  |
| 2183   | No documented layout | `c03cc7bf16d7`  |
| 2179   | No documented layout | `c03cc7bf16d7`  |
| 2171   | No documented layout | `c03cc7bf16d7`  |
| 2163   | No documented layout | `c03cc7bf16d7`  |
| 2156   | No documented layout | `c03cc7bf16d7`  |
| 2151   | No documented layout | `c03cc7bf16d7`  |
| 2147   | No documented layout | `c03cc7bf16d7`  |
| 2142   | No documented layout | `c03cc7bf16d7`  |
| 2138   | No documented layout | `c03cc7bf16d7`  |
| 2134   | No documented layout | `c03cc7bf16d7`  |
| 2130   | No documented layout | `c03cc7bf16d7`  |
| 2122   | No documented layout | `c03cc7bf16d7`  |
| 2107   | No documented layout | `c03cc7bf16d7`  |
| 2098   | No documented layout | `c03cc7bf16d7`  |
| 2089   | No documented layout | `c03cc7bf16d7`  |
| 2081   | No documented layout | `c03cc7bf16d7`  |
| 2073   | No documented layout | `c03cc7bf16d7`  |
| 2067   | No documented layout | `c03cc7bf16d7`  |
| 2063   | No documented layout | `c03cc7bf16d7`  |
| 2059   | No documented layout | `c03cc7bf16d7`  |
| 2052   | No documented layout | `c03cc7bf16d7`  |
| 2044   | No documented layout | `c03cc7bf16d7`  |
| 2039   | No documented layout | `c03cc7bf16d7`  |
| 2032   | No documented layout | `c03cc7bf16d7`  |
| 2025   | No documented layout | `c03cc7bf16d7`  |
| 2011   | No documented layout | `c03cc7bf16d7`  |
| 2005   | No documented layout | `c03cc7bf16d7`  |
| 2000   | No documented layout | `c03cc7bf16d7`  |
| 1996   | No documented layout | `c03cc7bf16d7`  |
| 1991   | No documented layout | `c03cc7bf16d7`  |
| 1985   | No documented layout | `c03cc7bf16d7`  |
| 1980   | No documented layout | `c03cc7bf16d7`  |
| 1969   | No documented layout | `c03cc7bf16d7`  |
| 1964   | No documented layout | `c03cc7bf16d7`  |
| 1958   | No documented layout | `c03cc7bf16d7`  |
| 1950   | No documented layout | `c03cc7bf16d7`  |
| 1945   | No documented layout | `c03cc7bf16d7`  |
| 1937   | No documented layout | `c03cc7bf16d7`  |
| 1933   | No documented layout | `c03cc7bf16d7`  |
| 1927   | No documented layout | `c03cc7bf16d7`  |
| 1921   | No documented layout | `c03cc7bf16d7`  |
| 1914   | No documented layout | `c03cc7bf16d7`  |
| 1908   | Layout 1             | `c03cc7bf16d7`  |
| 1897   | Layout 1             | `c03cc7bf16d7`  |
| 1892   | Layout 1             | `c03cc7bf16d7`  |
| 1886   | Layout 1             | `c03cc7bf16d7`  |
| 1881   | Layout 1             | `c03cc7bf16d7`  |
| 1871   | Layout 1             | `c03cc7bf16d7`  |
| 1866   | Layout 1             | `c03cc7bf16d7`  |
| 1862   | Layout 1             | `c03cc7bf16d7`  |
| 1854   | Layout 1             | `c03cc7bf16d7`  |
| 1846   | Layout 1             | `c03cc7bf16d7`  |
| 1838   | Layout 1             | `c03cc7bf16d7`  |
| 1832   | Layout 1             | `c03cc7bf16d7`  |
| 1826   | Layout 1             | `c03cc7bf16d7`  |
| 1822   | Layout 1             | `c03cc7bf16d7`  |
| 1818   | Layout 1             | `c03cc7bf16d7`  |
| 1804   | Layout 1             | `c03cc7bf16d7`  |
| 1794   | Layout 1             | `c03cc7bf16d7`  |
| 1790   | Layout 1             | `c03cc7bf16d7`  |
| 1784   | Layout 1             | `c03cc7bf16d7`  |
| 1774   | Layout 1             | `c03cc7bf16d7`  |
| 1771   | Layout 1             | `c03cc7bf16d7`  |
| 1762   | Layout 1             | `c03cc7bf16d7`  |
| 1759   | Layout 1             | `c03cc7bf16d7`  |
| 1754   | Layout 1             | `c03cc7bf16d7`  |
| 1749   | Layout 1             | `c03cc7bf16d7`  |
| 1743   | Layout 1             | `c03cc7bf16d7`  |
| 1737   | Layout 1             | `c03cc7bf16d7`  |
| 1731   | Layout 1             | `c03cc7bf16d7`  |
| 1725   | Layout 1             | `c03cc7bf16d7`  |
| 1717   | Layout 1             | `c03cc7bf16d7`  |
| 1710   | Layout 1             | `c03cc7bf16d7`  |
| 1704   | Layout 1             | `c03cc7bf16d7`  |
| 1698   | Layout 1             | `c03cc7bf16d7`  |
| 1690   | Layout 1             | `c03cc7bf16d7`  |
| 1685   | Layout 1             | `c03cc7bf16d7`  |
| 1680   | Layout 1             | `c03cc7bf16d7`  |
| 1674   | Layout 1             | `c03cc7bf16d7`  |
| 1668   | Layout 1             | `c03cc7bf16d7`  |
| 1659   | Layout 1             | `c03cc7bf16d7`  |
| 1649   | Layout 1             | `c03cc7bf16d7`  |
| 1642   | Layout 1             | `c03cc7bf16d7`  |
| 1636   | Layout 1             | `c03cc7bf16d7`  |
| 1628   | Layout 1             | `c03cc7bf16d7`  |
| 1622   | Layout 1             | `c03cc7bf16d7`  |
| 1614   | Layout 1             | `c03cc7bf16d7`  |
| 1608   | Layout 1             | `c03cc7bf16d7`  |
| 1602   | Layout 1             | `c03cc7bf16d7`  |
| 1598   | Layout 1             | `c03cc7bf16d7`  |
| 1594   | Layout 1             | `c03cc7bf16d7`  |
| 1590   | Layout 1             | `c03cc7bf16d7`  |
| 1587   | Layout 1             | `c03cc7bf16d7`  |
| 1584   | Layout 1             | `c03cc7bf16d7`  |
| 1579   | Layout 1             | `c03cc7bf16d7`  |
| 1572   | Layout 1             | `c03cc7bf16d7`  |
| 1565   | Layout 1             | `c03cc7bf16d7`  |
| 1559   | No documented layout | `c03cc7bf16d7`  |
| 1554   | No documented layout | `c03cc7bf16d7`  |
| 1547   | No documented layout | `c03cc7bf16d7`  |
| 1537   | No documented layout | `c03cc7bf16d7`  |
| 1529   | No documented layout | `c03cc7bf16d7`  |
| 1524   | No documented layout | `c03cc7bf16d7`  |
| 1519   | No documented layout | `c03cc7bf16d7`  |
| 1509   | No documented layout | `c03cc7bf16d7`  |
| 1506   | No documented layout | `c03cc7bf16d7`  |
| 1504   | No documented layout | `c03cc7bf16d7`  |
| 1500   | No documented layout | `c03cc7bf16d7`  |
| 1493   | No documented layout | `c03cc7bf16d7`  |
| 1489   | No documented layout | `c03cc7bf16d7`  |
| 1485   | No documented layout | `c03cc7bf16d7`  |
| 1481   | No documented layout | `c03cc7bf16d7`  |
| 1474   | No documented layout | `c03cc7bf16d7`  |
| 1466   | No documented layout | `c03cc7bf16d7`  |
| 1462   | No documented layout | `c03cc7bf16d7`  |
| 1459   | No documented layout | `c03cc7bf16d7`  |
| 1453   | No documented layout | `c03cc7bf16d7`  |
| 1450   | No documented layout | `c03cc7bf16d7`  |
| 1445   | No documented layout | `c03cc7bf16d7`  |
| 1439   | No documented layout | `c03cc7bf16d7`  |
| 1433   | No documented layout | `c03cc7bf16d7`  |
| 1430   | No documented layout | `c03cc7bf16d7`  |
| 1426   | No documented layout | `c03cc7bf16d7`  |
| 1421   | No documented layout | `c03cc7bf16d7`  |
| 1417   | No documented layout | `c03cc7bf16d7`  |
| 1416   | No documented layout | `c03cc7bf16d7`  |
| 1409   | No documented layout | `c03cc7bf16d7`  |
| 1405   | No documented layout | `c03cc7bf16d7`  |
| 1401   | No documented layout | `c03cc7bf16d7`  |
| 1396   | No documented layout | `c03cc7bf16d7`  |
| 1391   | No documented layout | `c03cc7bf16d7`  |
| 1390   | No documented layout | `c03cc7bf16d7`  |
| 1386   | No documented layout | `c03cc7bf16d7`  |
| 1381   | No documented layout | `c03cc7bf16d7`  |
| 1379   | No documented layout | `c03cc7bf16d7`  |
| 1372   | No documented layout | `c03cc7bf16d7`  |
| 1366   | No documented layout | `c03cc7bf16d7`  |
| 1364   | No documented layout | `c03cc7bf16d7`  |
| 1363   | No documented layout | `c03cc7bf16d7`  |
| 1360   | No documented layout | `c03cc7bf16d7`  |
| 1358   | No documented layout | `c03cc7bf16d7`  |
| 1355   | No documented layout | `c03cc7bf16d7`  |
| 1351   | No documented layout | `c03cc7bf16d7`  |
| 1348   | No documented layout | `c03cc7bf16d7`  |
| 1346   | No documented layout | `c03cc7bf16d7`  |
| 1341   | No documented layout | `c03cc7bf16d7`  |
| 1340   | No documented layout | `c03cc7bf16d7`  |
| 1338   | No documented layout | `c03cc7bf16d7`  |
| 1335   | No documented layout | `c03cc7bf16d7`  |
| 1333   | No documented layout | `c03cc7bf16d7`  |
| 1329   | No documented layout | `c03cc7bf16d7`  |
| 1327   | No documented layout | `c03cc7bf16d7`  |
| 1324   | No documented layout | `c03cc7bf16d7`  |
| 1321   | No documented layout | `c03cc7bf16d7`  |
| 1319   | No documented layout | `c03cc7bf16d7`  |
| 1318   | No documented layout | `c03cc7bf16d7`  |
| 1316   | No documented layout | `c03cc7bf16d7`  |
| 1313   | No documented layout | `c03cc7bf16d7`  |
| 1311   | No documented layout | `c03cc7bf16d7`  |
| 1309   | No documented layout | `c03cc7bf16d7`  |
| 1304   | No documented layout | `c03cc7bf16d7`  |
| 1292   | No documented layout | `c03cc7bf16d7`  |
| 1286   | No documented layout | `c03cc7bf16d7`  |
| 1280   | No documented layout | `c03cc7bf16d7`  |
| 1276   | No file              | `c03cc7bf16d7`  |
| 1267   | No file              | `c03cc7bf16d7`  |
| 1261   | No file              | `c03cc7bf16d7`  |
| 1256   | No file              | `c03cc7bf16d7`  |
| 1250   | No file              | `c03cc7bf16d7`  |
| 1246   | No file              | `c03cc7bf16d7`  |
| 1239   | No file              | `c03cc7bf16d7`  |
| 1230   | No file              | `c03cc7bf16d7`  |
| 1226   | No file              | `c03cc7bf16d7`  |
| 1220   | No file              | `c03cc7bf16d7`  |
| 1217   | No file              | `c03cc7bf16d7`  |
| 1211   | No file              | `c03cc7bf16d7`  |
| 1210   | No file              | `c03cc7bf16d7`  |
| 1208   | No file              | `c03cc7bf16d7`  |
| 1203   | No file              | `c03cc7bf16d7`  |
| 1197   | No file              | `c03cc7bf16d7`  |
| 1194   | No file              | `c03cc7bf16d7`  |
| 1192   | No file              | `c03cc7bf16d7`  |
| 1187   | No file              | `c03cc7bf16d7`  |
| 1183   | No file              | `c03cc7bf16d7`  |
| 1177   | No file              | `c03cc7bf16d7`  |
| 1173   | No file              | `c03cc7bf16d7`  |
| 1167   | No file              | `c03cc7bf16d7`  |
| 1164   | No file              | `c03cc7bf16d7`  |
| 1156   | No file              | `c03cc7bf16d7`  |
| 1149   | No file              | `c03cc7bf16d7`  |
| 1144   | No file              | `c03cc7bf16d7`  |
| 1137   | No file              | `c03cc7bf16d7`  |
| 1132   | No file              | `c03cc7bf16d7`  |
| 1127   | No file              | `c03cc7bf16d7`  |
| 1122   | No file              | `c03cc7bf16d7`  |
| 1118   | No file              | `c03cc7bf16d7`  |
| 1114   | No file              | `c03cc7bf16d7`  |
| 1109   | No file              | `c03cc7bf16d7`  |
| 1102   | No file              | `c03cc7bf16d7`  |
| 1096   | No file              | `c03cc7bf16d7`  |
| 1088   | No file              | `c03cc7bf16d7`  |
| 1081   | No file              | `c03cc7bf16d7`  |
| 1076   | No file              | `c03cc7bf16d7`  |
| 1069   | No file              | `c03cc7bf16d7`  |
| 1064   | No file              | `c03cc7bf16d7`  |
| 1058   | No file              | `c03cc7bf16d7`  |
| 1051   | No file              | `c03cc7bf16d7`  |
| 1044   | No file              | `c03cc7bf16d7`  |
| 1036   | No file              | `c03cc7bf16d7`  |
| 1026   | No file              | `c03cc7bf16d7`  |
| 1016   | No file              | `c03cc7bf16d7`  |
| 1009   | No file              | `c03cc7bf16d7`  |
| 1005   | No file              | `c03cc7bf16d7`  |
| 1000   | No file              | `c03cc7bf16d7`  |
| 998    | No file              | `c03cc7bf16d7`  |
| 990    | No file              | `c03cc7bf16d7`  |
| 979    | No file              | `c03cc7bf16d7`  |
| 972    | No file              | `c03cc7bf16d7`  |
| 963    | No file              | `c03cc7bf16d7`  |
| 955    | No file              | `c03cc7bf16d7`  |
| 946    | No file              | `c03cc7bf16d7`  |
| 938    | No file              | `c03cc7bf16d7`  |
| 927    | No file              | `c03cc7bf16d7`  |
| 911    | No file              | `c03cc7bf16d7`  |
| 904    | No file              | `c03cc7bf16d7`  |
| 899    | No file              | `c03cc7bf16d7`  |
| 894    | No file              | `c03cc7bf16d7`  |
| 885    | No file              | `c03cc7bf16d7`  |
| 879    | No file              | `c03cc7bf16d7`  |
| 872    | No file              | `c03cc7bf16d7`  |
| 864    | No file              | `c03cc7bf16d7`  |
| 855    | No file              | `c03cc7bf16d7`  |
| 853    | No file              | `c03cc7bf16d7`  |
| 845    | No file              | `c03cc7bf16d7`  |
| 837    | No file              | `c03cc7bf16d7`  |
| 829    | No file              | `c03cc7bf16d7`  |
| 822    | No file              | `c03cc7bf16d7`  |
| 814    | No file              | `c03cc7bf16d7`  |
| 805    | No file              | `c03cc7bf16d7`  |
| 794    | No file              | `c03cc7bf16d7`  |
| 787    | No file              | `c03cc7bf16d7`  |
| 780    | No file              | `c03cc7bf16d7`  |
| 771    | No file              | `c03cc7bf16d7`  |
| 760    | No file              | `c03cc7bf16d7`  |
| 748    | No file              | `c03cc7bf16d7`  |
| 741    | No file              | `c03cc7bf16d7`  |
| 736    | No file              | `c03cc7bf16d7`  |
| 731    | No file              | `c03cc7bf16d7`  |
| 723    | No file              | `c03cc7bf16d7`  |
| 711    | No file              | `c03cc7bf16d7`  |
| 707    | No file              | `c03cc7bf16d7`  |
| 697    | No file              | `c03cc7bf16d7`  |
| 689    | No file              | `c03cc7bf16d7`  |
| 683    | No file              | `c03cc7bf16d7`  |
| 678    | No file              | `c03cc7bf16d7`  |
| 670    | No file              | `c03cc7bf16d7`  |
| 661    | No file              | `c03cc7bf16d7`  |
| 656    | No file              | `c03cc7bf16d7`  |
| 652    | No file              | `c03cc7bf16d7`  |
| 643    | No file              | `c03cc7bf16d7`  |
| 637    | No file              | `c03cc7bf16d7`  |
| 630    | No file              | `c03cc7bf16d7`  |
| 627    | No file              | `c03cc7bf16d7`  |
| 621    | No file              | `c03cc7bf16d7`  |
| 617    | No file              | `c03cc7bf16d7`  |
| 615    | No file              | `c03cc7bf16d7`  |
| 606    | No file              | `c03cc7bf16d7`  |
| 599    | No file              | `c03cc7bf16d7`  |
| 592    | No file              | `c03cc7bf16d7`  |
| 586    | No file              | `c03cc7bf16d7`  |
| 577    | No file              | `c03cc7bf16d7`  |
| 569    | No file              | `c03cc7bf16d7`  |
| 561    | No file              | `c03cc7bf16d7`  |
| 554    | No file              | `c03cc7bf16d7`  |
| 542    | No file              | `c03cc7bf16d7`  |
| 532    | No file              | `c03cc7bf16d7`  |
| 531    | No file              | `c03cc7bf16d7`  |
| 526    | No file              | `c03cc7bf16d7`  |
| 521    | No file              | `c03cc7bf16d7`  |
| 517    | No file              | `c03cc7bf16d7`  |
| 510    | No file              | `c03cc7bf16d7`  |
| 508    | No file              | `c03cc7bf16d7`  |
| 504    | No file              | `c03cc7bf16d7`  |
| 497    | No file              | `c03cc7bf16d7`  |
| 491    | No file              | `c03cc7bf16d7`  |
| 485    | No file              | `c03cc7bf16d7`  |
| 478    | No file              | `c03cc7bf16d7`  |
| 472    | No file              | `c03cc7bf16d7`  |
| 466    | No file              | `c03cc7bf16d7`  |
| 457    | No file              | `c03cc7bf16d7`  |
| 452    | No file              | `c03cc7bf16d7`  |
| 449    | No file              | `c03cc7bf16d7`  |
| 435    | No file              | `c03cc7bf16d7`  |

<!-- versions:end -->

## Companion Files

| File                         | Required                     | Role                                                                          |
| ---------------------------- | ---------------------------- | ----------------------------------------------------------------------------- |
| `worldmapmonsteroffset.dbss` | Required for Layouts 1 and 2 | Bare u16-keyed index: marker key -> record offset and size; Layout 3 has none |
| `languagedata_en.loc`        | Optional                     | LOC type 40, `str_id1` = key, `str_id4` 0 / 1 / 2 = name / line 1 / line 2    |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset  | Type                 | Field   | Notes                                            |
| ------- | -------------------- | ------- | ------------------------------------------------ |
| `+0x00` | u32                  | count   | Number of markers                                |
| `+0x04` | Marker Record[count] | markers | See Marker Record, back to back with no key copy |

### Marker Record (variable: 65 bytes + text)

Strings are a u64 unit count followed by the text, with no terminator: UTF-16LE
for the wide ones, ASCII for the icon path (`RecordReader`).

| Offset           | Type   | Field                | Notes                                                                                                                |
| ---------------- | ------ | -------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `+0x00`          | u16    | key                  | Marker key                                                                                                           |
| `+0x02`          | str16  | line1_kr             | First label line: a level range (`Lv 12~15`), a recommended AP, or a category (`월드 우두머리`, world boss)                |
| `line1_kr+0x00`  | str16  | line2_kr             | Second label line: the final AP, or the same text as line 1 (123 of 210 records on client 3537)                      |
| `line2_kr+0x00`  | str16  | name_kr              | Zone or boss name                                                                                                    |
| `name_kr+0x00`   | f32[3] | position             | World position; the second value is the height                                                                       |
| `name_kr+0x0C`   | str8   | icon                 | Marker illustration relative to `ui_texture/`; empty on the 16 Abyssal Wells (client 3537)                           |
| `icon+0x00`      | str16  | condition            | Condition script, empty on 146 of 210 records on client 3537 (`getknowledge(1464);`, `!checkFieldType(hadumField);`) |
| `condition+0x00` | i32    | unknown_ref          | `-1` on 101 of 210 records on client 3537; on hunting zones the drop window hunting ground ID, see Notes             |
| `condition+0x04` | u8     | unknown_flag         | Always `1`                                                                                                           |
| `condition+0x05` | u8     | unknown_condition_05 | Always `0` on client 3537                                                                                            |
| `condition+0x06` | u8     | unknown_kind         | 0 to 4, groups the markers; see Open Questions                                                                       |
| `condition+0x07` | u32    | unknown_end          | Always `0` on client 3537                                                                                            |

## Layout 2

Each record has a copy of its key in front, an offset file gives its place,
the Marker Record has a u32 and a list of quests after `condition`, and the tail holds
`unknown_kind` before `unknown_flag`.

### File Layout

| Offset  | Type          | Field   | Notes                          |
| ------- | ------------- | ------- | ------------------------------ |
| `+0x00` | u32           | count   | Same count as the offset table |
| `+0x04` | Record[count] | records | See Record                     |

### Record (variable: 2 bytes + marker text)

Each record is preceded by a copy of its u16 key. The offset of a row points
past that preceding copy, at the record's own key.

| Offset  | Type          | Field      | Notes                                                      |
| ------- | ------------- | ---------- | ---------------------------------------------------------- |
| `+0x00` | u16           | key_prefix | Copy of the marker's `key`                                 |
| `+0x02` | Marker Record | marker     | `size` bytes of the offset row; the offset row points here |

### Marker Record (variable: 69 bytes + text)

| Offset              | Type                      | Field                | Notes                                                                                                             |
| ------------------- | ------------------------- | -------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `+0x00`             | u16                       | key                  | Same as the offset row                                                                                            |
| `+0x02`             | str16                     | line1_kr             | First label line: a level range (`Lv 12~15`), a recommended AP, or a category (`월드 우두머리`, world boss)             |
| `line1_kr+0x00`     | str16                     | line2_kr             | Second label line: the final AP, or the same text as line 1 (142 records)                                         |
| `line2_kr+0x00`     | str16                     | name_kr              | Zone or boss name                                                                                                 |
| `name_kr+0x00`      | f32[3]                    | position             | World position; the second value is the height                                                                    |
| `name_kr+0x0C`      | str8                      | icon                 | Marker illustration relative to `ui_texture/`; empty on the 16 Abyssal Wells                                      |
| `icon+0x00`         | str16                     | condition            | Condition script, empty on 165 records (`getknowledge(10497);`, `!checkFieldType(hadumField);`, `getlevel()>59;`) |
| `condition+0x00`    | u32                       | unknown_condition_00 | Always `0`, no sheet column fills it                                                                              |
| `condition+0x04`    | u32                       | fever_quest_count    | Always `0`                                                                                                        |
| `condition+0x08`    | u16[fever_quest_count][2] | fever_quests         | `FeverQuestGroup`: quest group and quest number of each quest. Empty on every record                              |
| `fever_quests+0x00` | i32                       | unknown_ref          | `-1` on 120 records; on hunting zones the drop window hunting ground ID, see Notes                                |
| `fever_quests+0x04` | u8                        | unknown_kind         | 0 to 4, groups the markers; see Open Questions                                                                    |
| `fever_quests+0x05` | u8                        | unknown_flag         | Always `1`                                                                                                        |
| `fever_quests+0x06` | u8                        | unknown_end          | Always `0`                                                                                                        |

### `worldmapmonsteroffset.dbss`

No magic and no trailer (`parse_bare_offset_rows()`).

| Offset  | Type              | Field | Notes                              |
| ------- | ----------------- | ----- | ---------------------------------- |
| `+0x00` | u32               | count | Number of rows; 229 on client 3458 |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                     |

The rows are not in file order: they interleave the regular keys (1 to 249)
with the 20 keys from 10001 to 10020, both counting down.

### Offset Row (10 bytes)

| Offset  | Type | Field  | Notes                                                                   |
| ------- | ---- | ------ | ----------------------------------------------------------------------- |
| `+0x00` | u16  | key    | Marker key                                                              |
| `+0x02` | u32  | offset | Start of the marker record in `worldmapmonster.dbss`, past the key copy |
| `+0x06` | u32  | size   | Length of the marker record, the key copy left out                      |

## Layout 1

On client 1784 a Marker Record held one label line: the zone or boss name
followed `line1_kr` directly, without `line2_kr`, and the record ended after
`fever_quests`, without `unknown_ref`, `unknown_kind`, `unknown_flag` and
`unknown_end`. Only the Marker Record differs from Layout 2. On client 1784
the file holds 127 records.

### Marker Record (variable: 54 bytes + text)

| Offset           | Type                      | Field                | Notes |
| ---------------- | ------------------------- | -------------------- | ----- |
| `+0x00`          | u16                       | key                  |       |
| `+0x02`          | str16                     | line1_kr             |       |
| `line1_kr+0x00`  | str16                     | name_kr              |       |
| `name_kr+0x00`   | f32[3]                    | position             |       |
| `name_kr+0x0C`   | str8                      | icon                 |       |
| `icon+0x00`      | str16                     | condition            |       |
| `condition+0x00` | u32                       | unknown_condition_00 |       |
| `condition+0x04` | u32                       | fever_quest_count    |       |
| `condition+0x08` | u16[fever_quest_count][2] | fever_quests         |       |

## Field Names

`fever_quests` is the `FeverQuestGroup` column of the `WorldmapMonster` sheet:
the client splits it into quest group and quest number pairs and looks each
one up as a quest (checked in the game code of client 1784). The column is
empty on every row of the `WorldmapMonster` sheet of the version 1784 server
datasheets, and the count is `0` on every record of the clients Layouts 1 and
2 read.

## Notes

- All 229 records walk to exactly their offset-table size with Layout 2 on
  client 3458.
- Client 3537 (Layout 3) drops 22 markers of client 3482: keys 124 and 250
  and the 20 `unknown_kind` 3 keys from 10001. It adds key 251
  (`절망에 잠식된 칼크`). The 209 markers both clients hold keep their names,
  position, condition, `unknown_ref` and `unknown_kind`. Its records are in
  neither key nor offset-table order: key 65 comes first, then 1, 66, 2.
- The markers are the world map monster icons the drop item window links to
  (`window/dropitem/panel_window_renewdropitem_all_1` registers
  `FromClient_Worldmap_LinkedDropUI_MouseOn` / `MouseOut` / `MouseClick` for
  them).
- LOC type 40 names all 229 markers and has both label lines for each.
- All 191 distinct icons exist once resolved under `ui_texture/` and
  lowercased: `combine/etc/worldmapboss/` for the zone and boss art,
  `combine/icon/` for the portal, sanctum, Griffon platform and Sea Palace
  markers, and
  `combine/etc/combine_etc_ocean_change02.dds` for the Margoria sea markers.
- The `unknown_kind` groups on client 3458: `0` hunting zones (161, the level
  and AP labels), `1` Abyssal Wells (16, no icon), `2` Black Shrine bosses
  (17), `3` the keys from 10001 (20, Pilgrim's Sanctum and the Offering Site
  markers, whose icons are named `Combine_WorldMap_HardcoreServer_*`; the drop
  item window checks `ToClient_HardCoreChannelWithContensOption`), `4` world, field and hunting field bosses (15).
- On hunting zones (`unknown_kind` 0) `unknown_ref` is the hunting ground ID
  of [`dropuihuntinggroundinfo.bss`](../bss/dropuihuntinggroundinfo_bss.md), the drop item window's hunting ground
  table. All 92 hunting zones that set it point at the row of the same place
  on client 3458: 87 by name (`바실리스크 소굴` -> hunting ground 35,
  `바실리스크 소굴`), the other five under another name for that place
  (`하스라 고대 유적` -> `하스라 절벽`, `트롤 서식지` -> `귄트 언덕 [엘비아]`,
  `시크라이아 해저 유적` -> `시크라이아 유적 상층부`, `카드리 무리` ->
  `카드리 폐허`, `외눈박이 거인` -> `외눈박이 땅 [데키아의 등불]`). The other 69
  hunting zones store `-1`: the older level-range markers that a newer AP
  marker replaced (Biraghi Den is key 8 with `-1` and key 115 with hunting
  ground 62), the sea zones (Margoria, sea monster habitats), the god and
  demonlord markers, and a few single zones such as Lyngbakr Habitat and the
  Griffon Stations. Field name kept as `unknown_ref` because it means something else
  on the Black Shrine markers (`unknown_kind` 2): `1` to `9` on the nine
  Black Shrine bosses and `0` on the eight Land of the Morning Light world
  and party bosses.
- The drop window groups those hunting grounds the way Garmoth's grind spot
  list does: a region tab per row (13 tabs, Balenos to Inner Edania) and the
  filters of `dropuisubcategoryinfo.bss` (`파티 사냥터` party, `엘비아의 영역`
  Elvia, `마르니의 밀실` Marni's Realm, `데키아의 등불` and `데키아의 등불 II`
  Dehkia, `추천` recommended, `지역 의뢰` regional requests). Every Garmoth
  grind spot found here by name (58 of its 95) is an `unknown_kind` 0 marker
  with a hunting ground.
- The app indexes the marker illustrations by key
  (`IndexKind.WORLDMAP_MARKER_ICON`, read through `IconKind.WORLDMAP_MARKER`)
  from `worldmapmonsterstaticstatusmanager.bss`, or from
  `worldmapmonster.dbss` and its offset file before client 3537; the 16
  Abyssal Wells store none and are left out.

## Open Questions

### What does `unknown_ref` hold on Black Shrine markers?

On hunting zones it is the drop window hunting ground (see Notes). The 17
Black Shrine markers use `0` to `9` instead, `0` on the Land of the Morning
Light world and party bosses and `1` to `9` once each on the Black Shrine
bosses, which reads like a boss order or difficulty step; nothing names it.

### What names the `unknown_kind` values?

The five values line up with the marker groups in Notes, and `0` covers at least
the hunting zones: every marker with a drop window hunting ground is `0`. No Lua
enum or string names the values, and the world map code that reads the file is
engine side. Garmoth's grind spot list only covers hunting zones, so it names
none of the others.

### Where the Layout 3 tail splits

The 7 bytes after `unknown_flag` read `00`, the `unknown_kind` value, then
`00 00 00 00` on all 210 records of client 3537. Matched against client
3482, `unknown_kind` is the byte at `condition+0x06` on all 209 shared
markers. Whether that byte is a u8 followed by a u32, or the low byte of a
u32 followed by a u8, the values cannot tell; the doc reads a u8 and a u32
`unknown_end`. Layout 2 has `fever_quest_count` before the tail, so
`unknown_end` may be that count moved to the end of the record.
