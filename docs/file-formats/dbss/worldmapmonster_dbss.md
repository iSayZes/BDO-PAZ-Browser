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
| 3      | 3537 and later | `worldmapmonsterstaticstatusmanager.bss` | 38,308 | 212 Marker Record             | 134 to 273, 181 on average |
| 2      | 3251 to 3483   | `worldmapmonster.dbss`                   | 43,034 | 231 Marker Record, 231 Record | 138 to 277, 184 on average |
| 2      | 3251 to 3483   | `worldmapmonsteroffset.dbss`             | 2,314  | 231 Offset Row                | 10                         |
| 1      | 1565 to 1908   | `worldmapmonster.dbss`                   | 18,285 | 119 Marker Record, 119 Record | 124 to 214, 152 on average |
| 1      | 1565 to 1908   | `worldmapmonsteroffset.dbss`             | 1,194  | 119 Offset Row                | 10                         |

| Layout | File                                     | Known            | Unknown        |
| ------ | ---------------------------------------- | ---------------- | -------------- |
| 3      | `worldmapmonsterstaticstatusmanager.bss` | 35,976 B (93.9%) | 2,332 B (6.1%) |
| 2      | `worldmapmonster.dbss`                   | 39,569 B (91.9%) | 3,465 B (8.1%) |
| 2      | `worldmapmonsteroffset.dbss`             | 2,314 B (100.0%) | 0 B (0.0%)     |
| 1      | `worldmapmonster.dbss`                   | 17,333 B (94.8%) | 952 B (5.2%)   |
| 1      | `worldmapmonsteroffset.dbss`             | 1,194 B (100.0%) | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `42aadc98c748`  |
| 3537   | Layout 3             | `42aadc98c748`  |
| 3483   | Layout 2             | `42aadc98c748`  |
| 3482   | Layout 2             | `42aadc98c748`  |
| 3474   | Layout 2             | `42aadc98c748`  |
| 3473   | Layout 2             | `42aadc98c748`  |
| 3464   | Layout 2             | `42aadc98c748`  |
| 3458   | Layout 2             | `42aadc98c748`  |
| 3454   | Layout 2             | `42aadc98c748`  |
| 3444   | Layout 2             | `42aadc98c748`  |
| 3435   | Layout 2             | `42aadc98c748`  |
| 3426   | Layout 2             | `42aadc98c748`  |
| 3418   | Layout 2             | `42aadc98c748`  |
| 3412   | Layout 2             | `42aadc98c748`  |
| 3402   | Layout 2             | `42aadc98c748`  |
| 3396   | Layout 2             | `42aadc98c748`  |
| 3387   | Layout 2             | `42aadc98c748`  |
| 3381   | Layout 2             | `42aadc98c748`  |
| 3373   | Layout 2             | `42aadc98c748`  |
| 3364   | Layout 2             | `42aadc98c748`  |
| 3356   | Layout 2             | `42aadc98c748`  |
| 3349   | Layout 2             | `42aadc98c748`  |
| 3342   | Layout 2             | `42aadc98c748`  |
| 3335   | Layout 2             | `42aadc98c748`  |
| 3326   | Layout 2             | `42aadc98c748`  |
| 3321   | Layout 2             | `42aadc98c748`  |
| 3314   | Layout 2             | `42aadc98c748`  |
| 3303   | Layout 2             | `42aadc98c748`  |
| 3302   | Layout 2             | `42aadc98c748`  |
| 3293   | Layout 2             | `42aadc98c748`  |
| 3283   | Layout 2             | `42aadc98c748`  |
| 3275   | Layout 2             | `42aadc98c748`  |
| 3267   | Layout 2             | `42aadc98c748`  |
| 3258   | Layout 2             | `42aadc98c748`  |
| 3251   | Layout 2             | `42aadc98c748`  |
| 3242   | No documented layout | `42aadc98c748`  |
| 3235   | No documented layout | `42aadc98c748`  |
| 3229   | No documented layout | `42aadc98c748`  |
| 3212   | No documented layout | `42aadc98c748`  |
| 3203   | No documented layout | `42aadc98c748`  |
| 3193   | No documented layout | `42aadc98c748`  |
| 3186   | No documented layout | `42aadc98c748`  |
| 3177   | No documented layout | `42aadc98c748`  |
| 3169   | No documented layout | `42aadc98c748`  |
| 3158   | No documented layout | `42aadc98c748`  |
| 3151   | No documented layout | `42aadc98c748`  |
| 3144   | No documented layout | `42aadc98c748`  |
| 3133   | No documented layout | `42aadc98c748`  |
| 3125   | No documented layout | `42aadc98c748`  |
| 3118   | No documented layout | `42aadc98c748`  |
| 3111   | No documented layout | `42aadc98c748`  |
| 3103   | No documented layout | `42aadc98c748`  |
| 3095   | No documented layout | `42aadc98c748`  |
| 3086   | No documented layout | `42aadc98c748`  |
| 3072   | No documented layout | `42aadc98c748`  |
| 3062   | No documented layout | `42aadc98c748`  |
| 3052   | No documented layout | `42aadc98c748`  |
| 3045   | No documented layout | `42aadc98c748`  |
| 3037   | No documented layout | `42aadc98c748`  |
| 3030   | No documented layout | `42aadc98c748`  |
| 3021   | No documented layout | `42aadc98c748`  |
| 3012   | No documented layout | `42aadc98c748`  |
| 3002   | No documented layout | `42aadc98c748`  |
| 2995   | No documented layout | `42aadc98c748`  |
| 2987   | No documented layout | `42aadc98c748`  |
| 2978   | No documented layout | `42aadc98c748`  |
| 2970   | No documented layout | `42aadc98c748`  |
| 2959   | No documented layout | `42aadc98c748`  |
| 2951   | No documented layout | `42aadc98c748`  |
| 2942   | No documented layout | `42aadc98c748`  |
| 2935   | No documented layout | `42aadc98c748`  |
| 2932   | No documented layout | `42aadc98c748`  |
| 2923   | No documented layout | `42aadc98c748`  |
| 2919   | No documented layout | `42aadc98c748`  |
| 2907   | No documented layout | `42aadc98c748`  |
| 2900   | No documented layout | `42aadc98c748`  |
| 2891   | No documented layout | `42aadc98c748`  |
| 2882   | No documented layout | `42aadc98c748`  |
| 2872   | No documented layout | `42aadc98c748`  |
| 2863   | No documented layout | `42aadc98c748`  |
| 2855   | No documented layout | `42aadc98c748`  |
| 2849   | No documented layout | `42aadc98c748`  |
| 2844   | No documented layout | `42aadc98c748`  |
| 2834   | No documented layout | `42aadc98c748`  |
| 2825   | No documented layout | `42aadc98c748`  |
| 2819   | No documented layout | `42aadc98c748`  |
| 2811   | No documented layout | `42aadc98c748`  |
| 2803   | No documented layout | `42aadc98c748`  |
| 2794   | No documented layout | `42aadc98c748`  |
| 2783   | No documented layout | `42aadc98c748`  |
| 2774   | No documented layout | `42aadc98c748`  |
| 2765   | No documented layout | `42aadc98c748`  |
| 2756   | No documented layout | `42aadc98c748`  |
| 2750   | No documented layout | `42aadc98c748`  |
| 2743   | No documented layout | `42aadc98c748`  |
| 2736   | No documented layout | `42aadc98c748`  |
| 2726   | No documented layout | `42aadc98c748`  |
| 2717   | No documented layout | `42aadc98c748`  |
| 2709   | No documented layout | `42aadc98c748`  |
| 2703   | No documented layout | `42aadc98c748`  |
| 2695   | No documented layout | `42aadc98c748`  |
| 2684   | No documented layout | `42aadc98c748`  |
| 2672   | No documented layout | `42aadc98c748`  |
| 2665   | No documented layout | `42aadc98c748`  |
| 2657   | No documented layout | `42aadc98c748`  |
| 2649   | No documented layout | `42aadc98c748`  |
| 2644   | No documented layout | `42aadc98c748`  |
| 2637   | No documented layout | `42aadc98c748`  |
| 2629   | No documented layout | `42aadc98c748`  |
| 2619   | No documented layout | `42aadc98c748`  |
| 2612   | No documented layout | `42aadc98c748`  |
| 2606   | No documented layout | `42aadc98c748`  |
| 2602   | No documented layout | `42aadc98c748`  |
| 2601   | No documented layout | `42aadc98c748`  |
| 2592   | No documented layout | `42aadc98c748`  |
| 2583   | No documented layout | `42aadc98c748`  |
| 2575   | No documented layout | `42aadc98c748`  |
| 2567   | No documented layout | `42aadc98c748`  |
| 2560   | No documented layout | `42aadc98c748`  |
| 2553   | No documented layout | `42aadc98c748`  |
| 2545   | No documented layout | `42aadc98c748`  |
| 2538   | No documented layout | `42aadc98c748`  |
| 2529   | No documented layout | `42aadc98c748`  |
| 2519   | No documented layout | `42aadc98c748`  |
| 2513   | No documented layout | `42aadc98c748`  |
| 2510   | No documented layout | `42aadc98c748`  |
| 2507   | No documented layout | `42aadc98c748`  |
| 2503   | No documented layout | `42aadc98c748`  |
| 2498   | No documented layout | `42aadc98c748`  |
| 2492   | No documented layout | `42aadc98c748`  |
| 2487   | No documented layout | `42aadc98c748`  |
| 2480   | No documented layout | `42aadc98c748`  |
| 2474   | No documented layout | `42aadc98c748`  |
| 2468   | No documented layout | `42aadc98c748`  |
| 2460   | No documented layout | `42aadc98c748`  |
| 2453   | No documented layout | `42aadc98c748`  |
| 2444   | No documented layout | `42aadc98c748`  |
| 2438   | No documented layout | `42aadc98c748`  |
| 2434   | No documented layout | `42aadc98c748`  |
| 2429   | No documented layout | `42aadc98c748`  |
| 2421   | No documented layout | `42aadc98c748`  |
| 2414   | No documented layout | `42aadc98c748`  |
| 2407   | No documented layout | `42aadc98c748`  |
| 2401   | No documented layout | `42aadc98c748`  |
| 2397   | No documented layout | `42aadc98c748`  |
| 2393   | No documented layout | `42aadc98c748`  |
| 2384   | No documented layout | `42aadc98c748`  |
| 2378   | No documented layout | `42aadc98c748`  |
| 2372   | No documented layout | `42aadc98c748`  |
| 2358   | No documented layout | `42aadc98c748`  |
| 2352   | No documented layout | `42aadc98c748`  |
| 2347   | No documented layout | `42aadc98c748`  |
| 2343   | No documented layout | `42aadc98c748`  |
| 2335   | No documented layout | `42aadc98c748`  |
| 2327   | No documented layout | `42aadc98c748`  |
| 2324   | No documented layout | `42aadc98c748`  |
| 2319   | No documented layout | `42aadc98c748`  |
| 2313   | No documented layout | `42aadc98c748`  |
| 2308   | No documented layout | `42aadc98c748`  |
| 2302   | No documented layout | `42aadc98c748`  |
| 2295   | No documented layout | `42aadc98c748`  |
| 2290   | No documented layout | `42aadc98c748`  |
| 2284   | No documented layout | `42aadc98c748`  |
| 2276   | No documented layout | `42aadc98c748`  |
| 2269   | No documented layout | `42aadc98c748`  |
| 2259   | No documented layout | `42aadc98c748`  |
| 2250   | No documented layout | `42aadc98c748`  |
| 2243   | No documented layout | `42aadc98c748`  |
| 2235   | No documented layout | `42aadc98c748`  |
| 2229   | No documented layout | `42aadc98c748`  |
| 2224   | No documented layout | `42aadc98c748`  |
| 2218   | No documented layout | `42aadc98c748`  |
| 2215   | No documented layout | `42aadc98c748`  |
| 2207   | No documented layout | `42aadc98c748`  |
| 2203   | No documented layout | `42aadc98c748`  |
| 2196   | No documented layout | `42aadc98c748`  |
| 2192   | No documented layout | `42aadc98c748`  |
| 2189   | No documented layout | `42aadc98c748`  |
| 2183   | No documented layout | `42aadc98c748`  |
| 2179   | No documented layout | `42aadc98c748`  |
| 2171   | No documented layout | `42aadc98c748`  |
| 2163   | No documented layout | `42aadc98c748`  |
| 2156   | No documented layout | `42aadc98c748`  |
| 2151   | No documented layout | `42aadc98c748`  |
| 2147   | No documented layout | `42aadc98c748`  |
| 2142   | No documented layout | `42aadc98c748`  |
| 2138   | No documented layout | `42aadc98c748`  |
| 2134   | No documented layout | `42aadc98c748`  |
| 2130   | No documented layout | `42aadc98c748`  |
| 2122   | No documented layout | `42aadc98c748`  |
| 2107   | No documented layout | `42aadc98c748`  |
| 2098   | No documented layout | `42aadc98c748`  |
| 2089   | No documented layout | `42aadc98c748`  |
| 2081   | No documented layout | `42aadc98c748`  |
| 2073   | No documented layout | `42aadc98c748`  |
| 2067   | No documented layout | `42aadc98c748`  |
| 2063   | No documented layout | `42aadc98c748`  |
| 2059   | No documented layout | `42aadc98c748`  |
| 2052   | No documented layout | `42aadc98c748`  |
| 2044   | No documented layout | `42aadc98c748`  |
| 2039   | No documented layout | `42aadc98c748`  |
| 2032   | No documented layout | `42aadc98c748`  |
| 2025   | No documented layout | `42aadc98c748`  |
| 2011   | No documented layout | `42aadc98c748`  |
| 2005   | No documented layout | `42aadc98c748`  |
| 2000   | No documented layout | `42aadc98c748`  |
| 1996   | No documented layout | `42aadc98c748`  |
| 1991   | No documented layout | `42aadc98c748`  |
| 1985   | No documented layout | `42aadc98c748`  |
| 1980   | No documented layout | `42aadc98c748`  |
| 1969   | No documented layout | `42aadc98c748`  |
| 1964   | No documented layout | `42aadc98c748`  |
| 1958   | No documented layout | `42aadc98c748`  |
| 1950   | No documented layout | `42aadc98c748`  |
| 1945   | No documented layout | `42aadc98c748`  |
| 1937   | No documented layout | `42aadc98c748`  |
| 1933   | No documented layout | `42aadc98c748`  |
| 1927   | No documented layout | `42aadc98c748`  |
| 1921   | No documented layout | `42aadc98c748`  |
| 1914   | No documented layout | `42aadc98c748`  |
| 1908   | Layout 1             | `42aadc98c748`  |
| 1897   | Layout 1             | `42aadc98c748`  |
| 1892   | Layout 1             | `42aadc98c748`  |
| 1886   | Layout 1             | `42aadc98c748`  |
| 1881   | Layout 1             | `42aadc98c748`  |
| 1871   | Layout 1             | `42aadc98c748`  |
| 1866   | Layout 1             | `42aadc98c748`  |
| 1862   | Layout 1             | `42aadc98c748`  |
| 1854   | Layout 1             | `42aadc98c748`  |
| 1846   | Layout 1             | `42aadc98c748`  |
| 1838   | Layout 1             | `42aadc98c748`  |
| 1832   | Layout 1             | `42aadc98c748`  |
| 1826   | Layout 1             | `42aadc98c748`  |
| 1822   | Layout 1             | `42aadc98c748`  |
| 1818   | Layout 1             | `42aadc98c748`  |
| 1804   | Layout 1             | `42aadc98c748`  |
| 1794   | Layout 1             | `42aadc98c748`  |
| 1790   | Layout 1             | `42aadc98c748`  |
| 1784   | Layout 1             | `42aadc98c748`  |
| 1774   | Layout 1             | `42aadc98c748`  |
| 1771   | Layout 1             | `42aadc98c748`  |
| 1762   | Layout 1             | `42aadc98c748`  |
| 1759   | Layout 1             | `42aadc98c748`  |
| 1754   | Layout 1             | `42aadc98c748`  |
| 1749   | Layout 1             | `42aadc98c748`  |
| 1743   | Layout 1             | `42aadc98c748`  |
| 1737   | Layout 1             | `42aadc98c748`  |
| 1731   | Layout 1             | `42aadc98c748`  |
| 1725   | Layout 1             | `42aadc98c748`  |
| 1717   | Layout 1             | `42aadc98c748`  |
| 1710   | Layout 1             | `42aadc98c748`  |
| 1704   | Layout 1             | `42aadc98c748`  |
| 1698   | Layout 1             | `42aadc98c748`  |
| 1690   | Layout 1             | `42aadc98c748`  |
| 1685   | Layout 1             | `42aadc98c748`  |
| 1680   | Layout 1             | `42aadc98c748`  |
| 1674   | Layout 1             | `42aadc98c748`  |
| 1668   | Layout 1             | `42aadc98c748`  |
| 1659   | Layout 1             | `42aadc98c748`  |
| 1649   | Layout 1             | `42aadc98c748`  |
| 1642   | Layout 1             | `42aadc98c748`  |
| 1636   | Layout 1             | `42aadc98c748`  |
| 1628   | Layout 1             | `42aadc98c748`  |
| 1622   | Layout 1             | `42aadc98c748`  |
| 1614   | Layout 1             | `42aadc98c748`  |
| 1608   | Layout 1             | `42aadc98c748`  |
| 1602   | Layout 1             | `42aadc98c748`  |
| 1598   | Layout 1             | `42aadc98c748`  |
| 1594   | Layout 1             | `42aadc98c748`  |
| 1590   | Layout 1             | `42aadc98c748`  |
| 1587   | Layout 1             | `42aadc98c748`  |
| 1584   | Layout 1             | `42aadc98c748`  |
| 1579   | Layout 1             | `42aadc98c748`  |
| 1572   | Layout 1             | `42aadc98c748`  |
| 1565   | Layout 1             | `42aadc98c748`  |
| 1559   | No documented layout | `42aadc98c748`  |
| 1554   | No documented layout | `42aadc98c748`  |
| 1547   | No documented layout | `42aadc98c748`  |
| 1537   | No documented layout | `42aadc98c748`  |
| 1529   | No documented layout | `42aadc98c748`  |
| 1524   | No documented layout | `42aadc98c748`  |
| 1519   | No documented layout | `42aadc98c748`  |
| 1509   | No documented layout | `42aadc98c748`  |
| 1506   | No documented layout | `42aadc98c748`  |
| 1504   | No documented layout | `42aadc98c748`  |
| 1500   | No documented layout | `42aadc98c748`  |
| 1493   | No documented layout | `42aadc98c748`  |
| 1489   | No documented layout | `42aadc98c748`  |
| 1485   | No documented layout | `42aadc98c748`  |
| 1481   | No documented layout | `42aadc98c748`  |
| 1474   | No documented layout | `42aadc98c748`  |
| 1466   | No documented layout | `42aadc98c748`  |
| 1462   | No documented layout | `42aadc98c748`  |
| 1459   | No documented layout | `42aadc98c748`  |
| 1453   | No documented layout | `42aadc98c748`  |
| 1450   | No documented layout | `42aadc98c748`  |
| 1445   | No documented layout | `42aadc98c748`  |
| 1439   | No documented layout | `42aadc98c748`  |
| 1433   | No documented layout | `42aadc98c748`  |
| 1430   | No documented layout | `42aadc98c748`  |
| 1426   | No documented layout | `42aadc98c748`  |
| 1421   | No documented layout | `42aadc98c748`  |
| 1417   | No documented layout | `42aadc98c748`  |
| 1416   | No documented layout | `42aadc98c748`  |
| 1409   | No documented layout | `42aadc98c748`  |
| 1405   | No documented layout | `42aadc98c748`  |
| 1401   | No documented layout | `42aadc98c748`  |
| 1396   | No documented layout | `42aadc98c748`  |
| 1391   | No documented layout | `42aadc98c748`  |
| 1390   | No documented layout | `42aadc98c748`  |
| 1386   | No documented layout | `42aadc98c748`  |
| 1381   | No documented layout | `42aadc98c748`  |
| 1379   | No documented layout | `42aadc98c748`  |
| 1372   | No documented layout | `42aadc98c748`  |
| 1366   | No documented layout | `42aadc98c748`  |
| 1364   | No documented layout | `42aadc98c748`  |
| 1363   | No documented layout | `42aadc98c748`  |
| 1360   | No documented layout | `42aadc98c748`  |
| 1358   | No documented layout | `42aadc98c748`  |
| 1355   | No documented layout | `42aadc98c748`  |
| 1351   | No documented layout | `42aadc98c748`  |
| 1348   | No documented layout | `42aadc98c748`  |
| 1346   | No documented layout | `42aadc98c748`  |
| 1341   | No documented layout | `42aadc98c748`  |
| 1340   | No documented layout | `42aadc98c748`  |
| 1338   | No documented layout | `42aadc98c748`  |
| 1335   | No documented layout | `42aadc98c748`  |
| 1333   | No documented layout | `42aadc98c748`  |
| 1329   | No documented layout | `42aadc98c748`  |
| 1327   | No documented layout | `42aadc98c748`  |
| 1324   | No documented layout | `42aadc98c748`  |
| 1321   | No documented layout | `42aadc98c748`  |
| 1319   | No documented layout | `42aadc98c748`  |
| 1318   | No documented layout | `42aadc98c748`  |
| 1316   | No documented layout | `42aadc98c748`  |
| 1313   | No documented layout | `42aadc98c748`  |
| 1311   | No documented layout | `42aadc98c748`  |
| 1309   | No documented layout | `42aadc98c748`  |
| 1304   | No documented layout | `42aadc98c748`  |
| 1292   | No documented layout | `42aadc98c748`  |
| 1286   | No documented layout | `42aadc98c748`  |
| 1280   | No documented layout | `42aadc98c748`  |
| 1276   | No file              | `42aadc98c748`  |
| 1267   | No file              | `42aadc98c748`  |
| 1261   | No file              | `42aadc98c748`  |
| 1256   | No file              | `42aadc98c748`  |
| 1250   | No file              | `42aadc98c748`  |
| 1246   | No file              | `42aadc98c748`  |
| 1239   | No file              | `42aadc98c748`  |
| 1230   | No file              | `42aadc98c748`  |
| 1226   | No file              | `42aadc98c748`  |
| 1220   | No file              | `42aadc98c748`  |
| 1217   | No file              | `42aadc98c748`  |
| 1211   | No file              | `42aadc98c748`  |
| 1210   | No file              | `42aadc98c748`  |
| 1208   | No file              | `42aadc98c748`  |
| 1203   | No file              | `42aadc98c748`  |
| 1197   | No file              | `42aadc98c748`  |
| 1194   | No file              | `42aadc98c748`  |
| 1192   | No file              | `42aadc98c748`  |
| 1187   | No file              | `42aadc98c748`  |
| 1183   | No file              | `42aadc98c748`  |
| 1177   | No file              | `42aadc98c748`  |
| 1173   | No file              | `42aadc98c748`  |
| 1167   | No file              | `42aadc98c748`  |
| 1164   | No file              | `42aadc98c748`  |
| 1156   | No file              | `42aadc98c748`  |
| 1149   | No file              | `42aadc98c748`  |
| 1144   | No file              | `42aadc98c748`  |
| 1137   | No file              | `42aadc98c748`  |
| 1132   | No file              | `42aadc98c748`  |
| 1127   | No file              | `42aadc98c748`  |
| 1122   | No file              | `42aadc98c748`  |
| 1118   | No file              | `42aadc98c748`  |
| 1114   | No file              | `42aadc98c748`  |
| 1109   | No file              | `42aadc98c748`  |
| 1102   | No file              | `42aadc98c748`  |
| 1096   | No file              | `42aadc98c748`  |
| 1088   | No file              | `42aadc98c748`  |
| 1081   | No file              | `42aadc98c748`  |
| 1076   | No file              | `42aadc98c748`  |
| 1069   | No file              | `42aadc98c748`  |
| 1064   | No file              | `42aadc98c748`  |
| 1058   | No file              | `42aadc98c748`  |
| 1051   | No file              | `42aadc98c748`  |
| 1044   | No file              | `42aadc98c748`  |
| 1036   | No file              | `42aadc98c748`  |
| 1026   | No file              | `42aadc98c748`  |
| 1016   | No file              | `42aadc98c748`  |
| 1009   | No file              | `42aadc98c748`  |
| 1005   | No file              | `42aadc98c748`  |
| 1000   | No file              | `42aadc98c748`  |
| 998    | No file              | `42aadc98c748`  |
| 990    | No file              | `42aadc98c748`  |
| 979    | No file              | `42aadc98c748`  |
| 972    | No file              | `42aadc98c748`  |
| 963    | No file              | `42aadc98c748`  |
| 955    | No file              | `42aadc98c748`  |
| 946    | No file              | `42aadc98c748`  |
| 938    | No file              | `42aadc98c748`  |
| 927    | No file              | `42aadc98c748`  |
| 911    | No file              | `42aadc98c748`  |
| 904    | No file              | `42aadc98c748`  |
| 899    | No file              | `42aadc98c748`  |
| 894    | No file              | `42aadc98c748`  |
| 885    | No file              | `42aadc98c748`  |
| 879    | No file              | `42aadc98c748`  |
| 872    | No file              | `42aadc98c748`  |
| 864    | No file              | `42aadc98c748`  |
| 855    | No file              | `42aadc98c748`  |
| 853    | No file              | `42aadc98c748`  |
| 845    | No file              | `42aadc98c748`  |
| 837    | No file              | `42aadc98c748`  |
| 829    | No file              | `42aadc98c748`  |
| 822    | No file              | `42aadc98c748`  |
| 814    | No file              | `42aadc98c748`  |
| 805    | No file              | `42aadc98c748`  |
| 794    | No file              | `42aadc98c748`  |
| 787    | No file              | `42aadc98c748`  |
| 780    | No file              | `42aadc98c748`  |
| 771    | No file              | `42aadc98c748`  |
| 760    | No file              | `42aadc98c748`  |
| 748    | No file              | `42aadc98c748`  |
| 741    | No file              | `42aadc98c748`  |
| 736    | No file              | `42aadc98c748`  |
| 731    | No file              | `42aadc98c748`  |
| 723    | No file              | `42aadc98c748`  |
| 711    | No file              | `42aadc98c748`  |
| 707    | No file              | `42aadc98c748`  |
| 697    | No file              | `42aadc98c748`  |
| 689    | No file              | `42aadc98c748`  |
| 683    | No file              | `42aadc98c748`  |
| 678    | No file              | `42aadc98c748`  |
| 670    | No file              | `42aadc98c748`  |
| 661    | No file              | `42aadc98c748`  |
| 656    | No file              | `42aadc98c748`  |
| 652    | No file              | `42aadc98c748`  |
| 643    | No file              | `42aadc98c748`  |
| 637    | No file              | `42aadc98c748`  |
| 630    | No file              | `42aadc98c748`  |
| 627    | No file              | `42aadc98c748`  |
| 621    | No file              | `42aadc98c748`  |
| 617    | No file              | `42aadc98c748`  |
| 615    | No file              | `42aadc98c748`  |
| 606    | No file              | `42aadc98c748`  |
| 599    | No file              | `42aadc98c748`  |
| 592    | No file              | `42aadc98c748`  |
| 586    | No file              | `42aadc98c748`  |
| 577    | No file              | `42aadc98c748`  |
| 569    | No file              | `42aadc98c748`  |
| 561    | No file              | `42aadc98c748`  |
| 554    | No file              | `42aadc98c748`  |
| 542    | No file              | `42aadc98c748`  |
| 532    | No file              | `42aadc98c748`  |
| 531    | No file              | `42aadc98c748`  |
| 526    | No file              | `42aadc98c748`  |
| 521    | No file              | `42aadc98c748`  |
| 517    | No file              | `42aadc98c748`  |
| 510    | No file              | `42aadc98c748`  |
| 508    | No file              | `42aadc98c748`  |
| 504    | No file              | `42aadc98c748`  |
| 497    | No file              | `42aadc98c748`  |
| 491    | No file              | `42aadc98c748`  |
| 485    | No file              | `42aadc98c748`  |
| 478    | No file              | `42aadc98c748`  |
| 472    | No file              | `42aadc98c748`  |
| 466    | No file              | `42aadc98c748`  |
| 457    | No file              | `42aadc98c748`  |
| 452    | No file              | `42aadc98c748`  |
| 449    | No file              | `42aadc98c748`  |
| 435    | No file              | `42aadc98c748`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                 |
| ---------------------------- | -------- | -------------------------------------------------------------------- |
| `worldmapmonsteroffset.dbss` | Required for Layouts 1 and 2 | Bare u16-keyed index: marker key -> record offset and size; Layout 3 has none |
| `languagedata_en.loc`        | Optional | LOC type 40, `str_id1` = key, `str_id4` 0 / 1 / 2 = name / line 1 / line 2 |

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

| Offset           | Type   | Field                | Notes                                                                 |
| ---------------- | ------ | -------------------- | --------------------------------------------------------------------- |
| `+0x00`          | u16    | key                  | Marker key                                                            |
| `+0x02`          | str16  | line1_kr             | First label line: a level range (`Lv 12~15`), a recommended AP, or a category (`월드 우두머리`, world boss) |
| `line1_kr+0x00`  | str16  | line2_kr             | Second label line: the final AP, or the same text as line 1 (123 of 210 records on client 3537) |
| `line2_kr+0x00`  | str16  | name_kr              | Zone or boss name                                                     |
| `name_kr+0x00`   | f32[3] | position             | World position; the second value is the height                        |
| `name_kr+0x0C`   | str8   | icon                 | Marker illustration relative to `ui_texture/`; empty on the 16 Abyssal Wells (client 3537) |
| `icon+0x00`      | str16  | condition            | Condition script, empty on 146 of 210 records on client 3537 (`getknowledge(1464);`, `!checkFieldType(hadumField);`) |
| `condition+0x00` | i32    | unknown_ref          | `-1` on 101 of 210 records on client 3537; on hunting zones the drop window hunting ground ID, see Notes |
| `condition+0x04` | u8     | unknown_flag         | Always `1`                                                            |
| `condition+0x05` | u8     | unknown_condition_05 | Always `0` on client 3537                                             |
| `condition+0x06` | u8     | unknown_kind         | 0 to 4, groups the markers; see Open Questions                        |
| `condition+0x07` | u32    | unknown_end          | Always `0` on client 3537                                             |

## Layout 2

Each record has a copy of its key in front, an offset file gives its place,
the Marker Record has `unknown_str` after `condition`, and the tail holds
`unknown_kind` before `unknown_flag`.

### File Layout

| Offset  | Type          | Field   | Notes                          |
| ------- | ------------- | ------- | ------------------------------ |
| `+0x00` | u32           | count   | Same count as the offset table |
| `+0x04` | Record[count] | records | See Record                     |

### Record (variable: 2 bytes + marker text)

Each record is preceded by a copy of its u16 key. The offset of a row points
past that preceding copy, at the record's own key.

| Offset  | Type          | Field      | Notes                                                    |
| ------- | ------------- | ---------- | -------------------------------------------------------- |
| `+0x00` | u16           | key_prefix | Copy of the marker's `key`                               |
| `+0x02` | Marker Record | marker     | `size` bytes of the offset row; the offset row points here |

### Marker Record (variable: 69 bytes + text)

| Offset             | Type   | Field        | Notes                                                                 |
| ------------------ | ------ | ------------ | --------------------------------------------------------------------- |
| `+0x00`            | u16    | key          | Same as the offset row                                                |
| `+0x02`            | str16  | line1_kr     | First label line: a level range (`Lv 12~15`), a recommended AP, or a category (`월드 우두머리`, world boss) |
| `line1_kr+0x00`    | str16  | line2_kr     | Second label line: the final AP, or the same text as line 1 (142 records) |
| `line2_kr+0x00`    | str16  | name_kr      | Zone or boss name                                                     |
| `name_kr+0x00`     | f32[3] | position     | World position; the second value is the height                        |
| `name_kr+0x0C`     | str8   | icon         | Marker illustration relative to `ui_texture/`; empty on the 16 Abyssal Wells |
| `icon+0x00`        | str16  | condition    | Condition script, empty on 165 records (`getknowledge(10497);`, `!checkFieldType(hadumField);`, `getlevel()>59;`) |
| `condition+0x00`   | str16  | unknown_str  | Always empty                                                          |
| `unknown_str+0x00` | i32    | unknown_ref  | `-1` on 120 records; on hunting zones the drop window hunting ground ID, see Notes |
| `unknown_str+0x04` | u8     | unknown_kind | 0 to 4, groups the markers; see Open Questions                        |
| `unknown_str+0x05` | u8     | unknown_flag | Always `1`                                                            |
| `unknown_str+0x06` | u8     | unknown_end  | Always `0`                                                            |

### `worldmapmonsteroffset.dbss`

No magic and no trailer (`parse_bare_offset_rows()`).

| Offset  | Type              | Field | Notes                              |
| ------- | ----------------- | ----- | ---------------------------------- |
| `+0x00` | u32               | count | Number of rows; 229 on client 3458 |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                     |

The rows are not in file order: they interleave the regular keys (1 to 249)
with the 20 keys from 10001 to 10020, both counting down.

### Offset Row (10 bytes)

| Offset  | Type | Field  | Notes                                                       |
| ------- | ---- | ------ | ----------------------------------------------------------- |
| `+0x00` | u16  | key    | Marker key                                                  |
| `+0x02` | u32  | offset | Start of the marker record in `worldmapmonster.dbss`, past the key copy |
| `+0x06` | u32  | size   | Length of the marker record, the key copy left out          |

## Layout 1

On client 1784 a Marker Record held one label line: the zone or boss name
followed `line1_kr` directly, without `line2_kr`, and the record ended after
`unknown_str`, without `unknown_ref`, `unknown_kind`, `unknown_flag` and
`unknown_end`. Only the Marker Record differs from Layout 2. On client 1784
the file holds 127 records.

### Marker Record (variable: 54 bytes + text)

| Offset           | Type   | Field       | Notes                             |
| ---------------- | ------ | ----------- | --------------------------------- |
| `+0x00`          | u16    | key         |                                   |
| `+0x02`          | str16  | line1_kr    |                                   |
| `line1_kr+0x00`  | str16  | name_kr     |                                   |
| `name_kr+0x00`   | f32[3] | position    |                                   |
| `name_kr+0x0C`   | str8   | icon        |                                   |
| `icon+0x00`      | str16  | condition   |                                   |
| `condition+0x00` | str16  | unknown_str | Empty on every record on client 1784 |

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

The five values line up with the marker groups in Notes, and `0` is at least
the hunting zones: every marker with a drop window hunting ground is `0`. No
Lua enum or string names the values, and the world map code that reads the
file is engine side. Garmoth's grind spot list only covers hunting zones, so
it names none of the others.

### Where the Layout 3 tail splits

The 7 bytes after `unknown_flag` read `00`, the `unknown_kind` value, then
`00 00 00 00` on all 210 records of client 3537. Matched against client
3482, `unknown_kind` is the byte at `condition+0x06` on all 209 shared
markers. Whether that byte is a u8 followed by a u32, or the low byte of a
u32 followed by a u8, the values cannot tell; the doc reads a u8 and a u32
`unknown_end`.
