# `regioninfo.bss` Format

## Purpose

Stores every world region: towns, hunting grounds, castles, arenas, caves and sea areas. The primary key is a region key that resolves through LOC `str_type=17` (the region name). Each record also carries the region type, the node war day, the territory and its capital, the region group, the worldmap node the region belongs to, the zone flags (safe zone, sea, desert, prison and others), the region buff skills by day and night, the return point and, for 20 port regions, the Guild Wharf Manager NPC.

The layout follows [iDevelopThings/bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor) (`FORMATS.md`, section 11). I walked it against the client 3458 file: every record tiles exactly up to the string table and every span it calls reserved is zero in all 1594 records. One tail field is split wrongly there (see Region Tail). Field meanings marked confirmed below were checked against LOC, the client's Lua enums and the linked tables; the extractor's other names stay `unknown_*` here.

Most of the zone flags and keys are named from two more sources (see Field Names below): the 2016 client's debug symbols, whose `gc::RegionInfo` lists its members in the order this record stores them, and the server-side `Region_Table` of the version 519 server emulator, whose columns match these offsets value for value. Five more of the extractor's names turned out wrong that way (`+0x0E`, `+0x10`, `+0x11`, `+0x1B`, `+0x66`).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes   | Records                                            | Row bytes                  |
| ------ | -------------- | ---------------- | ------- | -------------------------------------------------- | -------------------------- |
| 3      | 3561 and later | `regioninfo.bss` | 675,569 | 1,595 Region, 1,595 Region Head, 1,595 Region Tail | 409 to 497, 411 on average |
| 2      | 2978 to 3537   | `regioninfo.bss` | 643,669 | 1,595 Region Head, 1,595 Region Tail, 1,595 Region | 210                        |
| 1      | 1762 to 1838   | `regioninfo.bss` | 555,972 | 1,063 Region Head, 1,063 Region Tail, 1,063 Region | 361                        |

| Layout | File             | Known             | Unknown         |
| ------ | ---------------- | ----------------- | --------------- |
| 3      | `regioninfo.bss` | 630,873 B (93.4%) | 44,696 B (6.6%) |
| 2      | `regioninfo.bss` | 608,543 B (94.5%) | 35,126 B (5.5%) |
| 1      | `regioninfo.bss` | 552,747 B (99.4%) | 3,225 B (0.6%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `401af5dc5ab7`  |
| 3561   | Layout 3             | `401af5dc5ab7`  |
| 3537   | Layout 2             | `401af5dc5ab7`  |
| 3483   | Layout 2             | `401af5dc5ab7`  |
| 3482   | Layout 2             | `401af5dc5ab7`  |
| 3474   | Layout 2             | `401af5dc5ab7`  |
| 3473   | Layout 2             | `401af5dc5ab7`  |
| 3464   | Layout 2             | `401af5dc5ab7`  |
| 3458   | Layout 2             | `401af5dc5ab7`  |
| 3454   | Layout 2             | `401af5dc5ab7`  |
| 3444   | Layout 2             | `401af5dc5ab7`  |
| 3435   | Layout 2             | `401af5dc5ab7`  |
| 3426   | Layout 2             | `401af5dc5ab7`  |
| 3418   | Layout 2             | `401af5dc5ab7`  |
| 3412   | Layout 2             | `401af5dc5ab7`  |
| 3402   | Layout 2             | `401af5dc5ab7`  |
| 3396   | Layout 2             | `401af5dc5ab7`  |
| 3387   | Layout 2             | `401af5dc5ab7`  |
| 3381   | Layout 2             | `401af5dc5ab7`  |
| 3373   | Layout 2             | `401af5dc5ab7`  |
| 3364   | Layout 2             | `401af5dc5ab7`  |
| 3356   | Layout 2             | `401af5dc5ab7`  |
| 3349   | Layout 2             | `401af5dc5ab7`  |
| 3342   | Layout 2             | `401af5dc5ab7`  |
| 3335   | Layout 2             | `401af5dc5ab7`  |
| 3326   | Layout 2             | `401af5dc5ab7`  |
| 3321   | Layout 2             | `401af5dc5ab7`  |
| 3314   | Layout 2             | `401af5dc5ab7`  |
| 3303   | Layout 2             | `401af5dc5ab7`  |
| 3302   | Layout 2             | `401af5dc5ab7`  |
| 3293   | Layout 2             | `401af5dc5ab7`  |
| 3283   | Layout 2             | `401af5dc5ab7`  |
| 3275   | Layout 2             | `401af5dc5ab7`  |
| 3267   | Layout 2             | `401af5dc5ab7`  |
| 3258   | Layout 2             | `401af5dc5ab7`  |
| 3251   | Layout 2             | `401af5dc5ab7`  |
| 3242   | Layout 2             | `401af5dc5ab7`  |
| 3235   | Layout 2             | `401af5dc5ab7`  |
| 3229   | Layout 2             | `401af5dc5ab7`  |
| 3212   | Layout 2             | `401af5dc5ab7`  |
| 3203   | Layout 2             | `401af5dc5ab7`  |
| 3193   | Layout 2             | `401af5dc5ab7`  |
| 3186   | Layout 2             | `401af5dc5ab7`  |
| 3177   | Layout 2             | `401af5dc5ab7`  |
| 3169   | Layout 2             | `401af5dc5ab7`  |
| 3158   | Layout 2             | `401af5dc5ab7`  |
| 3151   | Layout 2             | `401af5dc5ab7`  |
| 3144   | Layout 2             | `401af5dc5ab7`  |
| 3133   | Layout 2             | `401af5dc5ab7`  |
| 3125   | Layout 2             | `401af5dc5ab7`  |
| 3118   | Layout 2             | `401af5dc5ab7`  |
| 3111   | Layout 2             | `401af5dc5ab7`  |
| 3103   | Layout 2             | `401af5dc5ab7`  |
| 3095   | Layout 2             | `401af5dc5ab7`  |
| 3086   | Layout 2             | `401af5dc5ab7`  |
| 3072   | Layout 2             | `401af5dc5ab7`  |
| 3062   | Layout 2             | `401af5dc5ab7`  |
| 3052   | Layout 2             | `401af5dc5ab7`  |
| 3045   | Layout 2             | `401af5dc5ab7`  |
| 3037   | Layout 2             | `401af5dc5ab7`  |
| 3030   | Layout 2             | `401af5dc5ab7`  |
| 3021   | Layout 2             | `401af5dc5ab7`  |
| 3012   | Layout 2             | `401af5dc5ab7`  |
| 3002   | Layout 2             | `401af5dc5ab7`  |
| 2995   | Layout 2             | `401af5dc5ab7`  |
| 2987   | Layout 2             | `401af5dc5ab7`  |
| 2978   | Layout 2             | `401af5dc5ab7`  |
| 2970   | No documented layout | `401af5dc5ab7`  |
| 2959   | No documented layout | `401af5dc5ab7`  |
| 2951   | No documented layout | `401af5dc5ab7`  |
| 2942   | No documented layout | `401af5dc5ab7`  |
| 2935   | No documented layout | `401af5dc5ab7`  |
| 2932   | No documented layout | `401af5dc5ab7`  |
| 2923   | No documented layout | `401af5dc5ab7`  |
| 2919   | No documented layout | `401af5dc5ab7`  |
| 2907   | No documented layout | `401af5dc5ab7`  |
| 2900   | No documented layout | `401af5dc5ab7`  |
| 2891   | No documented layout | `401af5dc5ab7`  |
| 2882   | No documented layout | `401af5dc5ab7`  |
| 2872   | No documented layout | `401af5dc5ab7`  |
| 2863   | No documented layout | `401af5dc5ab7`  |
| 2855   | No documented layout | `401af5dc5ab7`  |
| 2849   | No documented layout | `401af5dc5ab7`  |
| 2844   | No documented layout | `401af5dc5ab7`  |
| 2834   | No documented layout | `401af5dc5ab7`  |
| 2825   | No documented layout | `401af5dc5ab7`  |
| 2819   | No documented layout | `401af5dc5ab7`  |
| 2811   | No documented layout | `401af5dc5ab7`  |
| 2803   | No documented layout | `401af5dc5ab7`  |
| 2794   | No documented layout | `401af5dc5ab7`  |
| 2783   | No documented layout | `401af5dc5ab7`  |
| 2774   | No documented layout | `401af5dc5ab7`  |
| 2765   | No documented layout | `401af5dc5ab7`  |
| 2756   | No documented layout | `401af5dc5ab7`  |
| 2750   | No documented layout | `401af5dc5ab7`  |
| 2743   | No documented layout | `401af5dc5ab7`  |
| 2736   | No documented layout | `401af5dc5ab7`  |
| 2726   | No documented layout | `401af5dc5ab7`  |
| 2717   | No documented layout | `401af5dc5ab7`  |
| 2709   | No documented layout | `401af5dc5ab7`  |
| 2703   | No documented layout | `401af5dc5ab7`  |
| 2695   | No documented layout | `401af5dc5ab7`  |
| 2684   | No documented layout | `401af5dc5ab7`  |
| 2672   | No documented layout | `401af5dc5ab7`  |
| 2665   | No documented layout | `401af5dc5ab7`  |
| 2657   | No documented layout | `401af5dc5ab7`  |
| 2649   | No documented layout | `401af5dc5ab7`  |
| 2644   | No documented layout | `401af5dc5ab7`  |
| 2637   | No documented layout | `401af5dc5ab7`  |
| 2629   | No documented layout | `401af5dc5ab7`  |
| 2619   | No documented layout | `401af5dc5ab7`  |
| 2612   | No documented layout | `401af5dc5ab7`  |
| 2606   | No documented layout | `401af5dc5ab7`  |
| 2602   | No documented layout | `401af5dc5ab7`  |
| 2601   | No documented layout | `401af5dc5ab7`  |
| 2592   | No documented layout | `401af5dc5ab7`  |
| 2583   | No documented layout | `401af5dc5ab7`  |
| 2575   | No documented layout | `401af5dc5ab7`  |
| 2567   | No documented layout | `401af5dc5ab7`  |
| 2560   | No documented layout | `401af5dc5ab7`  |
| 2553   | No documented layout | `401af5dc5ab7`  |
| 2545   | No documented layout | `401af5dc5ab7`  |
| 2538   | No documented layout | `401af5dc5ab7`  |
| 2529   | No documented layout | `401af5dc5ab7`  |
| 2519   | No documented layout | `401af5dc5ab7`  |
| 2513   | No documented layout | `401af5dc5ab7`  |
| 2510   | No documented layout | `401af5dc5ab7`  |
| 2507   | No documented layout | `401af5dc5ab7`  |
| 2503   | No documented layout | `401af5dc5ab7`  |
| 2498   | No documented layout | `401af5dc5ab7`  |
| 2492   | No documented layout | `401af5dc5ab7`  |
| 2487   | No documented layout | `401af5dc5ab7`  |
| 2480   | No documented layout | `401af5dc5ab7`  |
| 2474   | No documented layout | `401af5dc5ab7`  |
| 2468   | No documented layout | `401af5dc5ab7`  |
| 2460   | No documented layout | `401af5dc5ab7`  |
| 2453   | No documented layout | `401af5dc5ab7`  |
| 2444   | No documented layout | `401af5dc5ab7`  |
| 2438   | No documented layout | `401af5dc5ab7`  |
| 2434   | No documented layout | `401af5dc5ab7`  |
| 2429   | No documented layout | `401af5dc5ab7`  |
| 2421   | No documented layout | `401af5dc5ab7`  |
| 2414   | No documented layout | `401af5dc5ab7`  |
| 2407   | No documented layout | `401af5dc5ab7`  |
| 2401   | No documented layout | `401af5dc5ab7`  |
| 2397   | No documented layout | `401af5dc5ab7`  |
| 2393   | No documented layout | `401af5dc5ab7`  |
| 2384   | No documented layout | `401af5dc5ab7`  |
| 2378   | No documented layout | `401af5dc5ab7`  |
| 2372   | No documented layout | `401af5dc5ab7`  |
| 2358   | No documented layout | `401af5dc5ab7`  |
| 2352   | No documented layout | `401af5dc5ab7`  |
| 2347   | No documented layout | `401af5dc5ab7`  |
| 2343   | No documented layout | `401af5dc5ab7`  |
| 2335   | No documented layout | `401af5dc5ab7`  |
| 2327   | No documented layout | `401af5dc5ab7`  |
| 2324   | No documented layout | `401af5dc5ab7`  |
| 2319   | No documented layout | `401af5dc5ab7`  |
| 2313   | No documented layout | `401af5dc5ab7`  |
| 2308   | No documented layout | `401af5dc5ab7`  |
| 2302   | No documented layout | `401af5dc5ab7`  |
| 2295   | No documented layout | `401af5dc5ab7`  |
| 2290   | No documented layout | `401af5dc5ab7`  |
| 2284   | No documented layout | `401af5dc5ab7`  |
| 2276   | No documented layout | `401af5dc5ab7`  |
| 2269   | No documented layout | `401af5dc5ab7`  |
| 2259   | No documented layout | `401af5dc5ab7`  |
| 2250   | No documented layout | `401af5dc5ab7`  |
| 2243   | No documented layout | `401af5dc5ab7`  |
| 2235   | No documented layout | `401af5dc5ab7`  |
| 2229   | No documented layout | `401af5dc5ab7`  |
| 2224   | No documented layout | `401af5dc5ab7`  |
| 2218   | No documented layout | `401af5dc5ab7`  |
| 2215   | No documented layout | `401af5dc5ab7`  |
| 2207   | No documented layout | `401af5dc5ab7`  |
| 2203   | No documented layout | `401af5dc5ab7`  |
| 2196   | No documented layout | `401af5dc5ab7`  |
| 2192   | No documented layout | `401af5dc5ab7`  |
| 2189   | No documented layout | `401af5dc5ab7`  |
| 2183   | No documented layout | `401af5dc5ab7`  |
| 2179   | No documented layout | `401af5dc5ab7`  |
| 2171   | No documented layout | `401af5dc5ab7`  |
| 2163   | No documented layout | `401af5dc5ab7`  |
| 2156   | No documented layout | `401af5dc5ab7`  |
| 2151   | No documented layout | `401af5dc5ab7`  |
| 2147   | No documented layout | `401af5dc5ab7`  |
| 2142   | No documented layout | `401af5dc5ab7`  |
| 2138   | No documented layout | `401af5dc5ab7`  |
| 2134   | No documented layout | `401af5dc5ab7`  |
| 2130   | No documented layout | `401af5dc5ab7`  |
| 2122   | No documented layout | `401af5dc5ab7`  |
| 2107   | No documented layout | `401af5dc5ab7`  |
| 2098   | No documented layout | `401af5dc5ab7`  |
| 2089   | No documented layout | `401af5dc5ab7`  |
| 2081   | No documented layout | `401af5dc5ab7`  |
| 2073   | No documented layout | `401af5dc5ab7`  |
| 2067   | No documented layout | `401af5dc5ab7`  |
| 2063   | No documented layout | `401af5dc5ab7`  |
| 2059   | No documented layout | `401af5dc5ab7`  |
| 2052   | No documented layout | `401af5dc5ab7`  |
| 2044   | No documented layout | `401af5dc5ab7`  |
| 2039   | No documented layout | `401af5dc5ab7`  |
| 2032   | No documented layout | `401af5dc5ab7`  |
| 2025   | No documented layout | `401af5dc5ab7`  |
| 2011   | No documented layout | `401af5dc5ab7`  |
| 2005   | No documented layout | `401af5dc5ab7`  |
| 2000   | No documented layout | `401af5dc5ab7`  |
| 1996   | No documented layout | `401af5dc5ab7`  |
| 1991   | No documented layout | `401af5dc5ab7`  |
| 1985   | No documented layout | `401af5dc5ab7`  |
| 1980   | No documented layout | `401af5dc5ab7`  |
| 1969   | No documented layout | `401af5dc5ab7`  |
| 1964   | No documented layout | `401af5dc5ab7`  |
| 1958   | No documented layout | `401af5dc5ab7`  |
| 1950   | No documented layout | `401af5dc5ab7`  |
| 1945   | No documented layout | `401af5dc5ab7`  |
| 1937   | No documented layout | `401af5dc5ab7`  |
| 1933   | No documented layout | `401af5dc5ab7`  |
| 1927   | No documented layout | `401af5dc5ab7`  |
| 1921   | No documented layout | `401af5dc5ab7`  |
| 1914   | No documented layout | `401af5dc5ab7`  |
| 1908   | No documented layout | `401af5dc5ab7`  |
| 1897   | No documented layout | `401af5dc5ab7`  |
| 1892   | No documented layout | `401af5dc5ab7`  |
| 1886   | No documented layout | `401af5dc5ab7`  |
| 1881   | No documented layout | `401af5dc5ab7`  |
| 1871   | No documented layout | `401af5dc5ab7`  |
| 1866   | No documented layout | `401af5dc5ab7`  |
| 1862   | No documented layout | `401af5dc5ab7`  |
| 1854   | No documented layout | `401af5dc5ab7`  |
| 1846   | No documented layout | `401af5dc5ab7`  |
| 1838   | Layout 1             | `401af5dc5ab7`  |
| 1832   | Layout 1             | `401af5dc5ab7`  |
| 1826   | Layout 1             | `401af5dc5ab7`  |
| 1822   | Layout 1             | `401af5dc5ab7`  |
| 1818   | Layout 1             | `401af5dc5ab7`  |
| 1804   | Layout 1             | `401af5dc5ab7`  |
| 1794   | Layout 1             | `401af5dc5ab7`  |
| 1790   | Layout 1             | `401af5dc5ab7`  |
| 1784   | Layout 1             | `401af5dc5ab7`  |
| 1774   | Layout 1             | `401af5dc5ab7`  |
| 1771   | Layout 1             | `401af5dc5ab7`  |
| 1762   | Layout 1             | `401af5dc5ab7`  |
| 1759   | No documented layout | `401af5dc5ab7`  |
| 1754   | No documented layout | `401af5dc5ab7`  |
| 1749   | No documented layout | `401af5dc5ab7`  |
| 1743   | No documented layout | `401af5dc5ab7`  |
| 1737   | No documented layout | `401af5dc5ab7`  |
| 1731   | No documented layout | `401af5dc5ab7`  |
| 1725   | No documented layout | `401af5dc5ab7`  |
| 1717   | No documented layout | `401af5dc5ab7`  |
| 1710   | No documented layout | `401af5dc5ab7`  |
| 1704   | No documented layout | `401af5dc5ab7`  |
| 1698   | No documented layout | `401af5dc5ab7`  |
| 1690   | No documented layout | `401af5dc5ab7`  |
| 1685   | No documented layout | `401af5dc5ab7`  |
| 1680   | No documented layout | `401af5dc5ab7`  |
| 1674   | No documented layout | `401af5dc5ab7`  |
| 1668   | No documented layout | `401af5dc5ab7`  |
| 1659   | No documented layout | `401af5dc5ab7`  |
| 1649   | No documented layout | `401af5dc5ab7`  |
| 1642   | No documented layout | `401af5dc5ab7`  |
| 1636   | No documented layout | `401af5dc5ab7`  |
| 1628   | No documented layout | `401af5dc5ab7`  |
| 1622   | No documented layout | `401af5dc5ab7`  |
| 1614   | No documented layout | `401af5dc5ab7`  |
| 1608   | No documented layout | `401af5dc5ab7`  |
| 1602   | No documented layout | `401af5dc5ab7`  |
| 1598   | No documented layout | `401af5dc5ab7`  |
| 1594   | No documented layout | `401af5dc5ab7`  |
| 1590   | No documented layout | `401af5dc5ab7`  |
| 1587   | No documented layout | `401af5dc5ab7`  |
| 1584   | No documented layout | `401af5dc5ab7`  |
| 1579   | No documented layout | `401af5dc5ab7`  |
| 1572   | No documented layout | `401af5dc5ab7`  |
| 1565   | No documented layout | `401af5dc5ab7`  |
| 1559   | No documented layout | `401af5dc5ab7`  |
| 1554   | No documented layout | `401af5dc5ab7`  |
| 1547   | No documented layout | `401af5dc5ab7`  |
| 1537   | No documented layout | `401af5dc5ab7`  |
| 1529   | No documented layout | `401af5dc5ab7`  |
| 1524   | No documented layout | `401af5dc5ab7`  |
| 1519   | No documented layout | `401af5dc5ab7`  |
| 1509   | No documented layout | `401af5dc5ab7`  |
| 1506   | No documented layout | `401af5dc5ab7`  |
| 1504   | No documented layout | `401af5dc5ab7`  |
| 1500   | No documented layout | `401af5dc5ab7`  |
| 1493   | No documented layout | `401af5dc5ab7`  |
| 1489   | No documented layout | `401af5dc5ab7`  |
| 1485   | No documented layout | `401af5dc5ab7`  |
| 1481   | No documented layout | `401af5dc5ab7`  |
| 1474   | No documented layout | `401af5dc5ab7`  |
| 1466   | No documented layout | `401af5dc5ab7`  |
| 1462   | No documented layout | `401af5dc5ab7`  |
| 1459   | No documented layout | `401af5dc5ab7`  |
| 1453   | No documented layout | `401af5dc5ab7`  |
| 1450   | No documented layout | `401af5dc5ab7`  |
| 1445   | No documented layout | `401af5dc5ab7`  |
| 1439   | No documented layout | `401af5dc5ab7`  |
| 1433   | No documented layout | `401af5dc5ab7`  |
| 1430   | No documented layout | `401af5dc5ab7`  |
| 1426   | No documented layout | `401af5dc5ab7`  |
| 1421   | No documented layout | `401af5dc5ab7`  |
| 1417   | No documented layout | `401af5dc5ab7`  |
| 1416   | No documented layout | `401af5dc5ab7`  |
| 1409   | No documented layout | `401af5dc5ab7`  |
| 1405   | No documented layout | `401af5dc5ab7`  |
| 1401   | No documented layout | `401af5dc5ab7`  |
| 1396   | No documented layout | `401af5dc5ab7`  |
| 1391   | No documented layout | `401af5dc5ab7`  |
| 1390   | No documented layout | `401af5dc5ab7`  |
| 1386   | No documented layout | `401af5dc5ab7`  |
| 1381   | No documented layout | `401af5dc5ab7`  |
| 1379   | No documented layout | `401af5dc5ab7`  |
| 1372   | No documented layout | `401af5dc5ab7`  |
| 1366   | No documented layout | `401af5dc5ab7`  |
| 1364   | No documented layout | `401af5dc5ab7`  |
| 1363   | No documented layout | `401af5dc5ab7`  |
| 1360   | No documented layout | `401af5dc5ab7`  |
| 1358   | No documented layout | `401af5dc5ab7`  |
| 1355   | No documented layout | `401af5dc5ab7`  |
| 1351   | No documented layout | `401af5dc5ab7`  |
| 1348   | No documented layout | `401af5dc5ab7`  |
| 1346   | No documented layout | `401af5dc5ab7`  |
| 1341   | No documented layout | `401af5dc5ab7`  |
| 1340   | No documented layout | `401af5dc5ab7`  |
| 1338   | No documented layout | `401af5dc5ab7`  |
| 1335   | No documented layout | `401af5dc5ab7`  |
| 1333   | No documented layout | `401af5dc5ab7`  |
| 1329   | No documented layout | `401af5dc5ab7`  |
| 1327   | No documented layout | `401af5dc5ab7`  |
| 1324   | No documented layout | `401af5dc5ab7`  |
| 1321   | No documented layout | `401af5dc5ab7`  |
| 1319   | No documented layout | `401af5dc5ab7`  |
| 1318   | No documented layout | `401af5dc5ab7`  |
| 1316   | No documented layout | `401af5dc5ab7`  |
| 1313   | No documented layout | `401af5dc5ab7`  |
| 1311   | No documented layout | `401af5dc5ab7`  |
| 1309   | No documented layout | `401af5dc5ab7`  |
| 1304   | No documented layout | `401af5dc5ab7`  |
| 1292   | No documented layout | `401af5dc5ab7`  |
| 1286   | No documented layout | `401af5dc5ab7`  |
| 1280   | No documented layout | `401af5dc5ab7`  |
| 1276   | No documented layout | `401af5dc5ab7`  |
| 1267   | No documented layout | `401af5dc5ab7`  |
| 1261   | No documented layout | `401af5dc5ab7`  |
| 1256   | No documented layout | `401af5dc5ab7`  |
| 1250   | No documented layout | `401af5dc5ab7`  |
| 1246   | No documented layout | `401af5dc5ab7`  |
| 1239   | No documented layout | `401af5dc5ab7`  |
| 1230   | No documented layout | `401af5dc5ab7`  |
| 1226   | No documented layout | `401af5dc5ab7`  |
| 1220   | No documented layout | `401af5dc5ab7`  |
| 1217   | No documented layout | `401af5dc5ab7`  |
| 1211   | No documented layout | `401af5dc5ab7`  |
| 1210   | No documented layout | `401af5dc5ab7`  |
| 1208   | No documented layout | `401af5dc5ab7`  |
| 1203   | No documented layout | `401af5dc5ab7`  |
| 1197   | No documented layout | `401af5dc5ab7`  |
| 1194   | No documented layout | `401af5dc5ab7`  |
| 1192   | No documented layout | `401af5dc5ab7`  |
| 1187   | No documented layout | `401af5dc5ab7`  |
| 1183   | No documented layout | `401af5dc5ab7`  |
| 1177   | No documented layout | `401af5dc5ab7`  |
| 1173   | No documented layout | `401af5dc5ab7`  |
| 1167   | No documented layout | `401af5dc5ab7`  |
| 1164   | No documented layout | `401af5dc5ab7`  |
| 1156   | No documented layout | `401af5dc5ab7`  |
| 1149   | No documented layout | `401af5dc5ab7`  |
| 1144   | No documented layout | `401af5dc5ab7`  |
| 1137   | No documented layout | `401af5dc5ab7`  |
| 1132   | No documented layout | `401af5dc5ab7`  |
| 1127   | No documented layout | `401af5dc5ab7`  |
| 1122   | No documented layout | `401af5dc5ab7`  |
| 1118   | No documented layout | `401af5dc5ab7`  |
| 1114   | No documented layout | `401af5dc5ab7`  |
| 1109   | No documented layout | `401af5dc5ab7`  |
| 1102   | No documented layout | `401af5dc5ab7`  |
| 1096   | No documented layout | `401af5dc5ab7`  |
| 1088   | No documented layout | `401af5dc5ab7`  |
| 1081   | No documented layout | `401af5dc5ab7`  |
| 1076   | No documented layout | `401af5dc5ab7`  |
| 1069   | No documented layout | `401af5dc5ab7`  |
| 1064   | No documented layout | `401af5dc5ab7`  |
| 1058   | No documented layout | `401af5dc5ab7`  |
| 1051   | No documented layout | `401af5dc5ab7`  |
| 1044   | No documented layout | `401af5dc5ab7`  |
| 1036   | No documented layout | `401af5dc5ab7`  |
| 1026   | No documented layout | `401af5dc5ab7`  |
| 1016   | No documented layout | `401af5dc5ab7`  |
| 1009   | No documented layout | `401af5dc5ab7`  |
| 1005   | No documented layout | `401af5dc5ab7`  |
| 1000   | No documented layout | `401af5dc5ab7`  |
| 998    | No documented layout | `401af5dc5ab7`  |
| 990    | No documented layout | `401af5dc5ab7`  |
| 979    | No documented layout | `401af5dc5ab7`  |
| 972    | No documented layout | `401af5dc5ab7`  |
| 963    | No documented layout | `401af5dc5ab7`  |
| 955    | No documented layout | `401af5dc5ab7`  |
| 946    | No documented layout | `401af5dc5ab7`  |
| 938    | No documented layout | `401af5dc5ab7`  |
| 927    | No documented layout | `401af5dc5ab7`  |
| 911    | No documented layout | `401af5dc5ab7`  |
| 904    | No documented layout | `401af5dc5ab7`  |
| 899    | No documented layout | `401af5dc5ab7`  |
| 894    | No documented layout | `401af5dc5ab7`  |
| 885    | No documented layout | `401af5dc5ab7`  |
| 879    | No documented layout | `401af5dc5ab7`  |
| 872    | No documented layout | `401af5dc5ab7`  |
| 864    | No documented layout | `401af5dc5ab7`  |
| 855    | No documented layout | `401af5dc5ab7`  |
| 853    | No documented layout | `401af5dc5ab7`  |
| 845    | No documented layout | `401af5dc5ab7`  |
| 837    | No documented layout | `401af5dc5ab7`  |
| 829    | No documented layout | `401af5dc5ab7`  |
| 822    | No documented layout | `401af5dc5ab7`  |
| 814    | No documented layout | `401af5dc5ab7`  |
| 805    | No documented layout | `401af5dc5ab7`  |
| 794    | No documented layout | `401af5dc5ab7`  |
| 787    | No documented layout | `401af5dc5ab7`  |
| 780    | No documented layout | `401af5dc5ab7`  |
| 771    | No documented layout | `401af5dc5ab7`  |
| 760    | No documented layout | `401af5dc5ab7`  |
| 748    | No documented layout | `401af5dc5ab7`  |
| 741    | No documented layout | `401af5dc5ab7`  |
| 736    | No documented layout | `401af5dc5ab7`  |
| 731    | No documented layout | `401af5dc5ab7`  |
| 723    | No documented layout | `401af5dc5ab7`  |
| 711    | No documented layout | `401af5dc5ab7`  |
| 707    | No documented layout | `401af5dc5ab7`  |
| 697    | No documented layout | `401af5dc5ab7`  |
| 689    | No documented layout | `401af5dc5ab7`  |
| 683    | No documented layout | `401af5dc5ab7`  |
| 678    | No documented layout | `401af5dc5ab7`  |
| 670    | No documented layout | `401af5dc5ab7`  |
| 661    | No documented layout | `401af5dc5ab7`  |
| 656    | No documented layout | `401af5dc5ab7`  |
| 652    | No documented layout | `401af5dc5ab7`  |
| 643    | No documented layout | `401af5dc5ab7`  |
| 637    | No documented layout | `401af5dc5ab7`  |
| 630    | No documented layout | `401af5dc5ab7`  |
| 627    | No documented layout | `401af5dc5ab7`  |
| 621    | No documented layout | `401af5dc5ab7`  |
| 617    | No documented layout | `401af5dc5ab7`  |
| 615    | No documented layout | `401af5dc5ab7`  |
| 606    | No documented layout | `401af5dc5ab7`  |
| 599    | No documented layout | `401af5dc5ab7`  |
| 592    | No documented layout | `401af5dc5ab7`  |
| 586    | No documented layout | `401af5dc5ab7`  |
| 577    | No documented layout | `401af5dc5ab7`  |
| 569    | No documented layout | `401af5dc5ab7`  |
| 561    | No documented layout | `401af5dc5ab7`  |
| 554    | No documented layout | `401af5dc5ab7`  |
| 542    | No documented layout | `401af5dc5ab7`  |
| 532    | No documented layout | `401af5dc5ab7`  |
| 531    | No documented layout | `401af5dc5ab7`  |
| 526    | No documented layout | `401af5dc5ab7`  |
| 521    | No documented layout | `401af5dc5ab7`  |
| 517    | No documented layout | `401af5dc5ab7`  |
| 510    | No documented layout | `401af5dc5ab7`  |
| 508    | No documented layout | `401af5dc5ab7`  |
| 504    | No documented layout | `401af5dc5ab7`  |
| 497    | No documented layout | `401af5dc5ab7`  |
| 491    | No documented layout | `401af5dc5ab7`  |
| 485    | No documented layout | `401af5dc5ab7`  |
| 478    | No documented layout | `401af5dc5ab7`  |
| 472    | No documented layout | `401af5dc5ab7`  |
| 466    | No documented layout | `401af5dc5ab7`  |
| 457    | No documented layout | `401af5dc5ab7`  |
| 452    | No documented layout | `401af5dc5ab7`  |
| 449    | No documented layout | `401af5dc5ab7`  |
| 435    | No documented layout | `401af5dc5ab7`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                                        |
| --------------------- | -------- | ------------------------------------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Region names (type 17), territory names (type 12), node names (type 29), NPC names (type 6) |

All multi-byte values are little-endian unless noted otherwise.

## Layout 3

Client 3561 widened the seven NPC keys to u32 and added one more NPC after the
stable keeper. The hex in an `unknown_<hex>` name is the offset in Layout 2.

### File Layout

| Offset              | Type                 | Field              | Notes                                                              |
| ------------------- | -------------------- | ------------------ | ------------------------------------------------------------------ |
| `+0x00`             | char[4]              | magic              | `PABR` (ASCII)                                                     |
| `+0x04`             | u32                  | record_count       | Observed `1594` (client 3458; the extractor documents `1572`)      |
| `+0x08`             | Region[record_count] | records            | Variable records packed back-to-back with no alignment; see Region |
| `records+0x00`      | String Table         | string_table       | Korean strings (shared `pabr_strings` layout); see String Table    |
| `string_table+0x00` | u32                  | string_table_start | Absolute file offset of `string_table.count`; observed `623714`    |
| `string_table+0x04` | u32                  | zero               | Observed `0`                                                       |

A record is a 228-byte head with an empty position list in it, two counted lists and a 173-byte tail, so its size is `409 + 2 * key_count + 12 * vector_count`. The walk ends exactly at `string_table_start`; the parser raises an error when it does not.

### Region (variable: 181 bytes + head, key and vector lists)

| Offset                         | Type                 | Field                   | Notes |
| ------------------------------ | -------------------- | ----------------------- | ----- |
| `+0x00`                        | Region Head          | head                    | See Region Head |
| `head+0x00`                    | u32                  | key_count               |       |
| `head+0x04`                    | u16[key_count]       | pc_delivery_region_keys | Regions a character can be sent to by PC delivery; set on 58 town regions and always includes the region itself (Field Names). Velia's list holds the mainland towns from Velia to Muzgar; Hakinza Sanctuary's holds Altinova, Asparkan, Shakatu, Sand Grain Bazaar, Muzgar, Velandir, Aal's Revelation and Angavu Outpost |
| `pc_delivery_region_keys+0x00` | u32                  | vector_count            |       |
| `pc_delivery_region_keys+0x04` | f32[vector_count][3] | unknown_d2_vectors      | World positions; only The Great Desert of Valencia (region 230) has any (3) |
| `unknown_d2_vectors+0x00`      | Region Tail          | tail                    | See Region Tail |

### Region Head (variable: 228 bytes + positions)

Offsets are hex; the extractor's decimal offset is in the notes where it named the field.

| Offset                    | Type                 | Field                             | Notes |
| ------------------------- | -------------------- | --------------------------------- | ----- |
| `+0x00`                   | u16                  | region_key                        | LOC `str_type=17`, `str_id1=region_key`; unique; all 1594 resolve |
| `+0x02`                   | u32                  | color                             | Region colour as `0x00rrggbb`, a 4-byte `pa::Color` (`_colorKey`) in the 2016 PDB (Velia `820000`). `edaniaregioninfo.bss` stores the same value for the five first-group Edania castles |
| `+0x06`                   | u8                   | region_type                       | `CppEnums.RegionType`; see Enum Values |
| `+0x07`                   | u32                  | node_war_day                      | `CppEnums.VillageSiegeType`, Sunday `0` to Saturday `6`; `7` (the enum's `_Count`) for no node war |
| `+0x0B`                   | u8                   | conquest_siege_type               | The client's `getConquestSiegeType()`: `0`, `1`, `3`, `4`; `3` on Velia, Heidel, Altinova and Valencia City, `1` where `is_village_war_zone` is set, `4` where `unknown_16` is |
| `+0x0C`                   | u8                   | is_safe_zone                      | Set on 318 regions, among them Velia, Glish, Ossuary, Heidel Castle and Lake Flondor |
| `+0x0D`                   | u8                   | is_arena_zone                     | Set on the 9 arena regions. Named from the 2016 member order (`_isArenaZone` between `_isSafeZone` and `_isSea`); the client Lua reads `isArenaZone` |
| `+0x0E`                   | u8                   | is_sea                            | Set on 199 regions, mostly islands and sea. The extractor calls it `ocean` |
| `+0x0F`                   | u8                   | is_desert                         | Set on 43 regions, all in Valencia (territory 4): the Great Desert, the sand dunes, Pilgrim's Sanctums, Cantusa, Aakman |
| `+0x10`                   | u8                   | is_not_dig                        | Set on 8 desert regions: Aakman Temple, Scarlet Sand Chamber, Ibellab Oasis, Hystria Ruins, Roud Sulfur Mine, Pila Ku Jail, Muiquun, Jail. The extractor calls it `prison`. Likely turns off Shabby Shovel digging, see Notes |
| `+0x11`                   | u8                   | is_ocean                          | Set on 62 regions: Sea, Margoria, Oquilla's Eye, Crow Merchants' Vessel. The extractor calls it `sea`; the client Lua has `isOceanZone` next to the sea checks |
| `+0x12`                   | u8                   | is_prison                         | Set on Jail (697) only |
| `+0x13`                   | u8                   | is_king_war_zone_only             | `1` on region types Siege and CastleInSiege; see [Town and War Flags](#town-and-war-flags) |
| `+0x14`                   | u8                   | is_lord_war_zone_only             | `1` on region type Fortress; see [Town and War Flags](#town-and-war-flags) |
| `+0x15`                   | u8                   | is_village_war_zone               | The client's `isVillageWarZone()`; 36 of the 63 node war regions on client 3537 |
| `+0x16`                   | u8                   | unknown_16                        | `1` on the other 27 node war regions of client 3537, the ones with `conquest_siege_type` `4` |
| `+0x17`                   | u8                   | is_king_or_lord_war_zone          | `isKingOrLordWarZone()`: region types Siege, Fortress and CastleInSiege |
| `+0x18`                   | u8                   | is_main_town                      | `isMainTown()`: region type MainTown |
| `+0x19`                   | u8                   | is_minor_town                     | `isMinorTown()`: region type MinorTown |
| `+0x1A`                   | u8                   | is_main_or_minor_town             | `isMainOrMinorTown()`: either town type |
| `+0x1B`                   | u8                   | is_accessible_area                | Set on 1514 regions. The extractor calls it `locator`; the client Lua reads `isAccessibleArea` |
| `+0x1C`                   | u8                   | is_node_access                    | Set on 118 regions |
| `+0x1D`                   | u8                   | village_tax_level                 | `1` to `3` on the node war regions, `5` to `7` on the four siege capitals; see [Tax Level](#tax-level) |
| `+0x1E`                   | u16                  | village_tax_rate                  | `250`, `300` or `400` by `village_tax_level`, `0` elsewhere |
| `+0x20`                   | u32                  | village_tax_rate_sum              | The sum of `village_tax_rate` over all records, the same in every record: `22130` on client 1784, `21850` on clients 2978 and 3251, `22950` on client 3483 |
| `+0x24`                   | u8                   | drop_group_reroll_count_of_sieger | `DropGroupRerollCountOfSieger`, always `0`; the client's `getDropGroupRerollCountOfSieger()` |
| `+0x25`                   | u8                   | is_locator                        |       |
| `+0x26`                   | u32                  | villain_respawn_node_key          | Exploration node key where an outlaw respawns. Set on 204 records, all exploration node keys (Muiquun for several desert regions) |
| `+0x2A`                   | f32[3]               | villain_respawn_position          | The position paired with `villain_respawn_node_key`. Named from the 2016 member order (`_villainRespawnPosition` follows the key); no server column to check it against |
| `+0x36`                   | u8                   | is_ancient_dungeon                | Set on Aakman Temple (688) and Hystria Ruins (689) |
| `+0x37`                   | u8                   | is_escape                         | Set on most regions; clear on Atoraxion, the arenas and battlefields, Oquilla's Eye, Kamasylvia, Duvencrune, Muiquun and a few caves |
| `+0x38`                   | u8                   | is_special_zone                   | Set on Atoraxion, the arenas and battlefields, Sea Palace, Mountain of Eternal Winter, Pit of the Undying, Aakman Temple, Hystria Ruins, Ruins of Tzol |
| `+0x39`                   | u8                   | is_vehicle_dead_zone              | Set only on `is_special_zone` regions |
| `+0x3A`                   | u16                  | skill_level                       | `1` where `skill_no` is set. The two are one u32, the skill number above its level |
| `+0x3C`                   | u16                  | skill_no                          | Region buff skill by day; see Notes |
| `+0x3E`                   | u32                  | skill_apply_rate                  | Apply rate of `skill_no` |
| `+0x42`                   | u16                  | skill_level_2                     | `1` where `skill_no_2` is set. The two are one u32, the skill number above its level |
| `+0x44`                   | u16                  | skill_no_2                        | A second region skill; set on the Margoria regions only |
| `+0x46`                   | u32                  | skill_apply_rate_2                | Apply rate of `skill_no_2` |
| `+0x4A`                   | u16                  | skill_level_3                     | Always `0`. The third skill has the shape of the other two |
| `+0x4C`                   | u16                  | skill_no_3                        | `SkillNo3`, always `0` |
| `+0x4E`                   | u32                  | skill_apply_rate_3                | `SkillApplyRate3`, always `0` |
| `+0x52`                   | u16                  | night_skill_level                 | `1` where `night_skill_no` is set. The two are one u32, the skill number above its level |
| `+0x54`                   | u16                  | night_skill_no                    | Region buff skill at night; see Notes |
| `+0x56`                   | u32                  | night_skill_apply_rate            | Apply rate of `night_skill_no` |
| `+0x5A`                   | u16                  | territory_key                     | Territory 0 to 13; LOC `str_type=12`, `str_id4=1` names it (Balenos, Serendia ... Inner Edania). The key of `territoryinfo.bss` |
| `+0x5C`                   | u32                  | name_index                        | Index into `string_table`; the region's Korean name (`벨리아 마을` for Velia) |
| `+0x60`                   | u32                  | return_position_name              | Index into `string_table`; the Korean name of the region's return point, see Notes. The extractor calls it the capital's name, which it is not |
| `+0x64`                   | u16                  | capital_region_key                | Region key of the territory capital: the same in every region of a territory and always that territory's `MainTown` (Velia, Heidel, Calpheon City ... Angavu Outpost) |
| `+0x66`                   | u16                  | trade_origin_region_key           | A region key: the trade origin (`getTradeOriginRegion` in the client Lua). The extractor calls it the affiliated town. Often the region itself or a nearby town, but also non-town regions (Evergart Falls points to 417) |
| `+0x68`                   | u16                  | region_group_key                  | Key of `regiongroupinfo.bss`: the file has 250 records and this field 250 distinct values (`0` on 32 regions) |
| `+0x6A`                   | u8                   | unknown_6a                        | Always `0`. Neither the sheet nor the game code of client 1784 sets it |
| `+0x6B`                   | u32                  | waypoint_key                      | Non-zero on 628 records; equals `node_key` on 873 (zero included) |
| `+0x6F`                   | u32                  | node_key                          | `exploration.bss` node key; non-zero on 1331 records and every one is a node. The node that covers the region (Lumbering 1 -> Trent) |
| `+0x73`                   | u32                  | region_attribute_type             | `1` on Velia (5) and Velia Beach (444), `0` elsewhere (client 3464) |
| `+0x77`                   | f32[3]               | territory_center                  | Mean position of a territory's nodes, on its capital region only; see [Territory Center](#territory-center) |
| `+0x83`                   | f32[3]               | return_position                   | The return point's world position, shared by many regions; pairs with `return_position_name`, see Notes. The extractor calls it the region position, which it is not |
| `+0x8F`                   | u32                  | vector_count                      | Always `0` |
| `+0x93`                   | f32[vector_count][3] | unknown_93_vectors                | World positions. Empty in every file, and nothing in the client fills it |
| `unknown_93_vectors+0x00` | u16                  | exploration_point                 | `1` except on Velia (1), Sea (2), Deep Sea (175) and Valencia City (229) (client 3464) |
| `unknown_93_vectors+0x02` | u8                   | has_region_weather                | Always `1`: the region has a `RegionWeather_Table` row |
| `unknown_93_vectors+0x03` | bytes[3]             | padding_96                        | Aligns `temperature` in the client's struct. Never set, so it holds one odd value per client version |
| `unknown_93_vectors+0x06` | f32                  | temperature                       | `-100` to `85`; Velia `45` |
| `unknown_93_vectors+0x0A` | f32                  | humidity                          | `0` to `100`; Velia `38` |
| `unknown_93_vectors+0x0E` | f32                  | oil_rate                          | Velia `0` |
| `unknown_93_vectors+0x12` | f32                  | water_rate                        | Velia `55` |
| `unknown_93_vectors+0x16` | f32                  | rain_amount                       | Velia `0.6` |
| `unknown_93_vectors+0x1A` | u32                  | rain_tick_ready                   |       |
| `unknown_93_vectors+0x1E` | u32                  | rain_tick_keep                    |       |
| `unknown_93_vectors+0x22` | i32                  | select_weather_time               | `SelectWeatherTime`, `-1` in every record: the sheet's cell is empty on every row |
| `unknown_93_vectors+0x26` | u32                  | warehouse_npc_key                 | Character key of the storage keeper, `0` for none; `hasWareHouseNpc()`; see [Town NPCs](#town-npcs) |
| `unknown_93_vectors+0x2A` | u16                  | warehouse_npc_dialog_index        | The NPC's `dialogIndex`, `0` without an NPC, see [Town NPCs](#town-npcs) |
| `unknown_93_vectors+0x2C` | u32                  | worker_npc_key                    | Work supervisor; `hasNpcWorkerNpc()` |
| `unknown_93_vectors+0x30` | u16                  | worker_npc_dialog_index           | As `warehouse_npc_dialog_index` |
| `unknown_93_vectors+0x32` | u32                  | stable_npc_key                    | Stable keeper; `hasStableNpc()` |
| `unknown_93_vectors+0x36` | u16                  | stable_npc_dialog_index           | As `warehouse_npc_dialog_index` |
| `unknown_93_vectors+0x38` | u32                  | unknown_layout_3_cb               | `0` in every record: a character key like the others, of an NPC no region has yet |
| `unknown_93_vectors+0x3C` | u16                  | unknown_layout_3_cf               | `0` in every record |
| `unknown_93_vectors+0x3E` | u32                  | wharf_npc_key                     | Wharf manager; no Lua getter, named from the titles of its NPCs |
| `unknown_93_vectors+0x42` | u16                  | wharf_npc_dialog_index            | As `warehouse_npc_dialog_index` |
| `unknown_93_vectors+0x44` | u32                  | item_market_npc_key               | Marketplace director; `hasItemMarketNpc()` |
| `unknown_93_vectors+0x48` | u16                  | item_market_npc_dialog_index      | As `warehouse_npc_dialog_index` |
| `unknown_93_vectors+0x4A` | u32                  | delivery_npc_key                  | NPC that takes deliveries, a storage keeper; `hasDeliveryNpc()` |
| `unknown_93_vectors+0x4E` | u16                  | delivery_npc_dialog_index         | As `warehouse_npc_dialog_index` |
| `unknown_93_vectors+0x50` | u8                   | is_free_revival_area              | The client Lua reads `isFreeRevivalArea` |

### Region Tail (173 bytes)

Offsets are relative to the start of the tail. The parser keeps every field that is not zero in all records; the unconfirmed ones are `unknown_tail_<offset>`, kept on the record for search and CSV export but not shown in the table.

I walked the extractor's tail list (`unknownTail1` to `unknownTail162`, 46 values once its arrays are counted out) against client 3458. Its reserved spans at tail `+0x00`, `+0x50`, `+0x8A` (7 bytes), `+0x92` (8 bytes) and `+0xA6` (3 bytes) are zero in every record, and five of its fields are too (`+0x16`, `+0x31`, `+0x41`, `+0x87`, `+0x9E`). One split is wrong: the extractor reads `+0x4D` as a u16, a u8 (`unknownTail79`, which looks like a tier 1 to 4 or 15) and a reserved byte, but the four bytes are one u32 (`70000`, `140000`, `220000`, `280000`, `1000000`); the "tier" byte is just its third byte.

`FLT_MAX` and `0x7FFFFFFF` mean "no value" in several fields below. They are set on every region except a group of 67: the 63 node war regions (`node_war_day` 0 to 6) and the territory capitals Velia, Heidel, Altinova and Valencia City. I call this group the siege regions below.

| Offset  | Type     | Field                                | Notes |
| ------- | -------- | ------------------------------------ | ----- |
| `+0x00` | u8       | is_challenge_siege                   | `IsChallengeSiege`, always `0` |
| `+0x01` | u16      | min_participants                     | The minimum of `LimitMemberAtSiege`, whose cell reads `min,max`. `0xFFFF` in every record: a cell with one number sets only `max_participants`. The client's `getMinMemberAtSiege()` |
| `+0x03` | u16      | max_participants                     | Node war participant cap: `0` except on the siege regions, `30` to `80` on node war regions, `100` on the four capitals. Matches the published per-node participant table on all 24 Calpheon, Ulukita, Valencia and Edania nodes; the game can override it (City of the Dead: `35` here and in that table, `40` in its tooltip) |
| `+0x05` | f32      | siege_ap_limit                       | Node war AP limit; `FLT_MAX` (no limit) except on the siege regions. See Notes for the five sets |
| `+0x09` | f32      | siege_dr_limit                       | Node war damage reduction (DP) limit |
| `+0x0D` | f32      | siege_evasion_limit                  | Node war evasion limit |
| `+0x11` | u32      | siege_evasion_rate_limit             | Node war evasion rate limit, `1000000` = 100%: `150000`, `200000` or `1000000`, `0` on Velia and Heidel; `0x7FFFFFFF` except on the siege regions. Always equal to `siege_accuracy_rate_limit` |
| `+0x15` | u16      | siege_volunteer_limit                | Max war heroes of a guild: `3` on the 63 node war regions, `5` elsewhere |
| `+0x17` | u8       | siege_option_type                    | The client's `getSiegeOptionTypeByRegion()`; `3`, the value of an empty cell, in every record |
| `+0x18` | u8       | is_world_boss_reward                 | Set on Margoria (Vell's Realm) (871) only |
| `+0x19` | f32[3]   | escape_point                         | World position, `(0, 0, 0)` for none. Set on 116 regions (client 3537). `Region_Table.EscapePoint` |
| `+0x25` | f32[3]   | revive_point                         | World position, `(0, 0, 0)` for none. Set on 86 regions, equal to `escape_point` on 84 of them (client 3537). A player who dies in the region and picks the nearest node comes back here. `Region_Table.RevivePoint` |
| `+0x31` | u64      | siege_node_link_count                | Always `0`: no list follows |
| `+0x39` | f32      | siege_horse_ap_limit                 | `FLT_MAX`, or on the siege regions the same value as `siege_ap_limit` |
| `+0x3D` | f32      | siege_ship_ap_limit                  | `FLT_MAX`, or `100000000` on the siege regions |
| `+0x41` | u32      | text_no                              | Row number of the region name and the return point name in `Head_LanguageData` (LOC type 17), `0` for none. `0` on every record |
| `+0x45` | u8       | is_pve_arena_zone                    | The client's `isPVEArenaZone()`; set on exactly the region type 7 records (Pit of the Undying 950 and 1070) |
| `+0x46` | u8       | unknown_tail_46                      | `1` on region type 8 only, as `is_pve_arena_zone` on type 7 |
| `+0x47` | u32      | village_siege_score                  | `10011` on the 63 node war regions, `0` elsewhere |
| `+0x4B` | u16      | instance_map_key                     | Key of [`instancefieldmapinfo.bss`](instancefieldmapinfo_bss.md), `0xFFFF` for none. Set on the 40 Atoraxion regions: `151` on Vaha's areas, `153` on Syca's, `155` on Yolu's, `157` on Orze's; two dungeon regions break the pattern (Sycrakea `151`, Orzekea `153`). `Region_Table.InstanceMapKey` |
| `+0x4D` | u32      | siege_dr_rate_limit                  | Node war damage reduction rate limit, `1000000` = 100%. `658` on every other region |
| `+0x51` | f32      | siege_accuracy_limit                 | Node war accuracy limit |
| `+0x55` | u32      | siege_accuracy_rate_limit            | Node war accuracy rate limit, see `siege_evasion_rate_limit` |
| `+0x59` | u32[4]   | siege_resistance_limits              | Node war resistance limits, `1000000` = 100%; stun, grapple, knockdown and knockback; the four values are equal in every record |
| `+0x69` | u32      | siege_special_evasion_limit          | `0x7FFFFFFF`, or `0` on the siege regions |
| `+0x6D` | u8       | is_premium_character_possible_region | Set on 7 separated PvP areas: both Battle Arenas of type 6 (436, 437), Battle Arena 1072, Arena of Arsha, Battlefield of Honor, The Red Battlefield, Undiscovered Area (435) |
| `+0x6E` | f32[3]   | town_point                           | World position on 49 instance regions, `(0, 0, 0)` for none. A player who dies in the region and picks the nearest town comes back here: all Atoraxion regions point to Velia's `(-1226, -7012, 81647)`, the Oquilla's Eye regions and the Land of the Morning Light houses to their own town. `Region_Table.TownPoint` |
| `+0x7A` | f32[3]   | siege_freecam_position               | A distinct world position on 36 node war regions, Altinova and Valencia City |
| `+0x86` | u8       | unknown_tail_86                      | On the siege regions only: `100` on the capitals; on node war regions `0`, `5` or `15` |
| `+0x87` | u8       | unknown_tail_87                      | Always `0` |
| `+0x88` | u8       | unknown_tail_88                      | Set on the 63 node war regions |
| `+0x89` | i64      | unknown_tail_89                      | `10` on the 63 node war regions |
| `+0x91` | i64      | unknown_tail_91                      | `49` on the 63 node war regions |
| `+0x99` | i64      | min_siege_tax                        | Lowest taxes in silver the guild that holds the region collects, `0` except on the siege regions. See [Siege Tax](#siege-tax) |
| `+0xA1` | i64      | max_siege_tax                        | Highest taxes in silver |
| `+0xA9` | u32      | guild_wharf_manager_key              | NPC character key; set on 20 regions and every NPC is titled `<Guild Wharf Manager>` in LOC (Robert in Velia, Sebastian in Port Epheria, Elro in Oquilla's Eye) |


### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                   |
| ------- | ------------------ | ------------ | ----------------------- |
| `+0x00` | u32                | string_count | Observed `1108` entries |
| `+0x04` | pstr[string_count] | strings      | Korean strings          |

## Layout 2

The NPC keys are u16.

### Region (variable: 179 bytes + head, key and vector lists)

| Offset                         | Type                 | Field                   | Notes |
| ------------------------------ | -------------------- | ----------------------- | ----- |
| `+0x00`                        | Region Head          | head                    |       |
| `head+0x00`                    | u32                  | key_count               |       |
| `head+0x04`                    | u16[key_count]       | pc_delivery_region_keys |       |
| `pc_delivery_region_keys+0x00` | u32                  | vector_count            |       |
| `pc_delivery_region_keys+0x04` | f32[vector_count][3] | unknown_d2_vectors      |       |
| `unknown_d2_vectors+0x00`      | Region Tail          | tail                    |       |

### Region Head (variable: 210 bytes + positions)

| Offset                    | Type                 | Field                             | Notes                |
| ------------------------- | -------------------- | --------------------------------- | -------------------- |
| `+0x00`                   | u16                  | region_key                        |                      |
| `+0x02`                   | u32                  | color                             |                      |
| `+0x06`                   | u8                   | region_type                       |                      |
| `+0x07`                   | u32                  | node_war_day                      |                      |
| `+0x0B`                   | u8                   | conquest_siege_type               |                      |
| `+0x0C`                   | u8                   | is_safe_zone                      |                      |
| `+0x0D`                   | u8                   | is_arena_zone                     |                      |
| `+0x0E`                   | u8                   | is_sea                            |                      |
| `+0x0F`                   | u8                   | is_desert                         |                      |
| `+0x10`                   | u8                   | is_not_dig                        |                      |
| `+0x11`                   | u8                   | is_ocean                          |                      |
| `+0x12`                   | u8                   | is_prison                         |                      |
| `+0x13`                   | u8                   | is_king_war_zone_only             |                      |
| `+0x14`                   | u8                   | is_lord_war_zone_only             |                      |
| `+0x15`                   | u8                   | is_village_war_zone               |                      |
| `+0x16`                   | u8                   | unknown_16                        |                      |
| `+0x17`                   | u8                   | is_king_or_lord_war_zone          |                      |
| `+0x18`                   | u8                   | is_main_town                      |                      |
| `+0x19`                   | u8                   | is_minor_town                     |                      |
| `+0x1A`                   | u8                   | is_main_or_minor_town             |                      |
| `+0x1B`                   | u8                   | is_accessible_area                |                      |
| `+0x1C`                   | u8                   | is_node_access                    |                      |
| `+0x1D`                   | u8                   | village_tax_level                 |                      |
| `+0x1E`                   | u16                  | village_tax_rate                  |                      |
| `+0x20`                   | u32                  | village_tax_rate_sum              |                      |
| `+0x24`                   | u8                   | drop_group_reroll_count_of_sieger |                      |
| `+0x25`                   | u8                   | is_locator                        |                      |
| `+0x26`                   | u32                  | villain_respawn_node_key          |                      |
| `+0x2A`                   | f32[3]               | villain_respawn_position          |                      |
| `+0x36`                   | u8                   | is_ancient_dungeon                |                      |
| `+0x37`                   | u8                   | is_escape                         |                      |
| `+0x38`                   | u8                   | is_special_zone                   |                      |
| `+0x39`                   | u8                   | is_vehicle_dead_zone              |                      |
| `+0x3A`                   | u16                  | skill_level                       |                      |
| `+0x3C`                   | u16                  | skill_no                          |                      |
| `+0x3E`                   | u32                  | skill_apply_rate                  |                      |
| `+0x42`                   | u16                  | skill_level_2                     |                      |
| `+0x44`                   | u16                  | skill_no_2                        |                      |
| `+0x46`                   | u32                  | skill_apply_rate_2                |                      |
| `+0x4A`                   | u16                  | skill_level_3                     |                      |
| `+0x4C`                   | u16                  | skill_no_3                        |                      |
| `+0x4E`                   | u32                  | skill_apply_rate_3                |                      |
| `+0x52`                   | u16                  | night_skill_level                 |                      |
| `+0x54`                   | u16                  | night_skill_no                    |                      |
| `+0x56`                   | u32                  | night_skill_apply_rate            |                      |
| `+0x5A`                   | u16                  | territory_key                     |                      |
| `+0x5C`                   | u32                  | name_index                        |                      |
| `+0x60`                   | u32                  | return_position_name              |                      |
| `+0x64`                   | u16                  | capital_region_key                |                      |
| `+0x66`                   | u16                  | trade_origin_region_key           |                      |
| `+0x68`                   | u16                  | region_group_key                  |                      |
| `+0x6A`                   | u8                   | unknown_6a                        |                      |
| `+0x6B`                   | u32                  | waypoint_key                      |                      |
| `+0x6F`                   | u32                  | node_key                          |                      |
| `+0x73`                   | u32                  | region_attribute_type             |                      |
| `+0x77`                   | f32[3]               | territory_center                  |                      |
| `+0x83`                   | f32[3]               | return_position                   |                      |
| `+0x8F`                   | u32                  | vector_count                      |                      |
| `+0x93`                   | f32[vector_count][3] | unknown_93_vectors                |                      |
| `unknown_93_vectors+0x00` | u16                  | exploration_point                 |                      |
| `unknown_93_vectors+0x02` | u8                   | has_region_weather                |                      |
| `unknown_93_vectors+0x03` | bytes[3]             | padding_96                        | Aligns `temperature` |
| `unknown_93_vectors+0x06` | f32                  | temperature                       |                      |
| `unknown_93_vectors+0x0A` | f32                  | humidity                          |                      |
| `unknown_93_vectors+0x0E` | f32                  | oil_rate                          |                      |
| `unknown_93_vectors+0x12` | f32                  | water_rate                        |                      |
| `unknown_93_vectors+0x16` | f32                  | rain_amount                       |                      |
| `unknown_93_vectors+0x1A` | u32                  | rain_tick_ready                   |                      |
| `unknown_93_vectors+0x1E` | u32                  | rain_tick_keep                    |                      |
| `unknown_93_vectors+0x22` | i32                  | select_weather_time               |                      |
| `unknown_93_vectors+0x26` | u16                  | warehouse_npc_key                 |                      |
| `unknown_93_vectors+0x28` | u16                  | warehouse_npc_dialog_index        |                      |
| `unknown_93_vectors+0x2A` | u16                  | worker_npc_key                    |                      |
| `unknown_93_vectors+0x2C` | u16                  | worker_npc_dialog_index           |                      |
| `unknown_93_vectors+0x2E` | u16                  | stable_npc_key                    |                      |
| `unknown_93_vectors+0x30` | u16                  | stable_npc_dialog_index           |                      |
| `unknown_93_vectors+0x32` | u16                  | wharf_npc_key                     |                      |
| `unknown_93_vectors+0x34` | u16                  | wharf_npc_dialog_index            |                      |
| `unknown_93_vectors+0x36` | u16                  | item_market_npc_key               |                      |
| `unknown_93_vectors+0x38` | u16                  | item_market_npc_dialog_index      |                      |
| `unknown_93_vectors+0x3A` | u16                  | delivery_npc_key                  |                      |
| `unknown_93_vectors+0x3C` | u16                  | delivery_npc_dialog_index         |                      |
| `unknown_93_vectors+0x3E` | u8                   | is_free_revival_area              |                      |

### Region Tail (171 bytes)

| Offset  | Type     | Field                                | Notes |
| ------- | -------- | ------------------------------------ | ----- |
| `+0x00` | u8       | is_challenge_siege                   |       |
| `+0x01` | u16      | min_participants                     |       |
| `+0x03` | u16      | max_participants                     |       |
| `+0x05` | f32      | siege_ap_limit                       |       |
| `+0x09` | f32      | siege_dr_limit                       |       |
| `+0x0D` | f32      | siege_evasion_limit                  |       |
| `+0x11` | u32      | siege_evasion_rate_limit             |       |
| `+0x15` | u16      | siege_volunteer_limit                |       |
| `+0x17` | u8       | siege_option_type                    |       |
| `+0x18` | u8       | is_world_boss_reward                 |       |
| `+0x19` | f32[3]   | escape_point                         |       |
| `+0x25` | f32[3]   | revive_point                         |       |
| `+0x31` | u64      | siege_node_link_count                |       |
| `+0x39` | f32      | siege_horse_ap_limit                 |       |
| `+0x3D` | f32      | siege_ship_ap_limit                  |       |
| `+0x41` | u32      | text_no                              |       |
| `+0x45` | u8       | is_pve_arena_zone                    |       |
| `+0x46` | u8       | unknown_tail_46                      |       |
| `+0x47` | u32      | village_siege_score                  |       |
| `+0x4B` | u16      | instance_map_key                     |       |
| `+0x4D` | u32      | siege_dr_rate_limit                  |       |
| `+0x51` | f32      | siege_accuracy_limit                 |       |
| `+0x55` | u32      | siege_accuracy_rate_limit            |       |
| `+0x59` | u32[4]   | siege_resistance_limits              |       |
| `+0x69` | u32      | siege_special_evasion_limit          |       |
| `+0x6D` | u8       | is_premium_character_possible_region |       |
| `+0x6E` | f32[3]   | town_point                           |       |
| `+0x7A` | f32[3]   | siege_freecam_position               |       |
| `+0x86` | u8       | unknown_tail_86                      |       |
| `+0x87` | u8       | unknown_tail_87                      |       |
| `+0x88` | u8       | unknown_tail_88                      |       |
| `+0x89` | i64      | unknown_tail_89                      |       |
| `+0x91` | i64      | unknown_tail_91                      |       |
| `+0x99` | i64      | min_siege_tax                        |       |
| `+0xA1` | i64      | max_siege_tax                        |       |
| `+0xA9` | u16      | guild_wharf_manager_key              |       |

## Layout 1

On client 1784 the head has no `unknown_16`, so the fields from
`is_king_or_lord_war_zone` sit 1 byte earlier, and the music columns, 152
bytes with their padding, sit between `select_weather_time` and
`warehouse_npc_key`. In the tail, `siege_node_link_count` (always `0`
in Layout 2) counts a list of u16 region keys that follows it, and the
fields after the list have a u8 and an f32 more before `is_pve_arena_zone`
and end after `siege_freecam_position`, without the 37 bytes from
`unknown_tail_86` to `guild_wharf_manager_key`.

The parser reads both layouts and names every field by its Layout 2 offset,
so a field keeps its name in both. A Layout 1 record has
`guild_wharf_manager_key` None and adds `bank_no_environment`, `bank_nos`,
`music_indexes`, `siege_node_link_region_keys`, `siege_occupy_guild_war` and
`siege_guild_total_cost`.

### Region (variable: 8 bytes + head, tail, key and vector lists)

| Offset                         | Type                 | Field                   | Notes           |
| ------------------------------ | -------------------- | ----------------------- | --------------- |
| `+0x00`                        | Region Head          | head                    | See Region Head |
| `head+0x00`                    | u32                  | key_count               |                 |
| `head+0x04`                    | u16[key_count]       | pc_delivery_region_keys |                 |
| `pc_delivery_region_keys+0x00` | u32                  | vector_count            |                 |
| `pc_delivery_region_keys+0x04` | f32[vector_count][3] | unknown_d2_vectors      |                 |
| `unknown_d2_vectors+0x00`      | Region Tail          | tail                    | See Region Tail |

### Region Head (variable: 361 bytes + positions)

| Offset                    | Type                 | Field                             | Notes                                                                                    |
| ------------------------- | -------------------- | --------------------------------- | ---------------------------------------------------------------------------------------- |
| `+0x00`                   | u16                  | region_key                        |                                                                                          |
| `+0x02`                   | u32                  | color                             |                                                                                          |
| `+0x06`                   | u8                   | region_type                       |                                                                                          |
| `+0x07`                   | u32                  | node_war_day                      |                                                                                          |
| `+0x0B`                   | u8                   | conquest_siege_type               |                                                                                          |
| `+0x0C`                   | u8                   | is_safe_zone                      |                                                                                          |
| `+0x0D`                   | u8                   | is_arena_zone                     |                                                                                          |
| `+0x0E`                   | u8                   | is_sea                            |                                                                                          |
| `+0x0F`                   | u8                   | is_desert                         |                                                                                          |
| `+0x10`                   | u8                   | is_not_dig                        |                                                                                          |
| `+0x11`                   | u8                   | is_ocean                          |                                                                                          |
| `+0x12`                   | u8                   | is_prison                         |                                                                                          |
| `+0x13`                   | u8                   | is_king_war_zone_only             |                                                                                          |
| `+0x14`                   | u8                   | is_lord_war_zone_only             |                                                                                          |
| `+0x15`                   | u8                   | is_village_war_zone               |                                                                                          |
| `+0x16`                   | u8                   | is_king_or_lord_war_zone          |                                                                                          |
| `+0x17`                   | u8                   | is_main_town                      |                                                                                          |
| `+0x18`                   | u8                   | is_minor_town                     |                                                                                          |
| `+0x19`                   | u8                   | is_main_or_minor_town             |                                                                                          |
| `+0x1A`                   | u8                   | is_accessible_area                |                                                                                          |
| `+0x1B`                   | u8                   | is_node_access                    |                                                                                          |
| `+0x1C`                   | u8                   | village_tax_level                 |                                                                                          |
| `+0x1D`                   | u16                  | village_tax_rate                  |                                                                                          |
| `+0x1F`                   | u32                  | village_tax_rate_sum              |                                                                                          |
| `+0x23`                   | u8                   | drop_group_reroll_count_of_sieger |                                                                                          |
| `+0x24`                   | u8                   | is_locator                        |                                                                                          |
| `+0x25`                   | u32                  | villain_respawn_node_key          |                                                                                          |
| `+0x29`                   | f32[3]               | villain_respawn_position          |                                                                                          |
| `+0x35`                   | u8                   | is_ancient_dungeon                |                                                                                          |
| `+0x36`                   | u8                   | is_escape                         |                                                                                          |
| `+0x37`                   | u8                   | is_special_zone                   |                                                                                          |
| `+0x38`                   | u8                   | is_vehicle_dead_zone              |                                                                                          |
| `+0x39`                   | u16                  | skill_level                       |                                                                                          |
| `+0x3B`                   | u16                  | skill_no                          |                                                                                          |
| `+0x3D`                   | u32                  | skill_apply_rate                  |                                                                                          |
| `+0x41`                   | u16                  | skill_level_2                     |                                                                                          |
| `+0x43`                   | u16                  | skill_no_2                        |                                                                                          |
| `+0x45`                   | u32                  | skill_apply_rate_2                |                                                                                          |
| `+0x49`                   | u16                  | skill_level_3                     |                                                                                          |
| `+0x4B`                   | u16                  | skill_no_3                        |                                                                                          |
| `+0x4D`                   | u32                  | skill_apply_rate_3                |                                                                                          |
| `+0x51`                   | u16                  | night_skill_level                 |                                                                                          |
| `+0x53`                   | u16                  | night_skill_no                    |                                                                                          |
| `+0x55`                   | u32                  | night_skill_apply_rate            |                                                                                          |
| `+0x59`                   | u16                  | territory_key                     |                                                                                          |
| `+0x5B`                   | u32                  | name_index                        |                                                                                          |
| `+0x5F`                   | u32                  | return_position_name              |                                                                                          |
| `+0x63`                   | u16                  | capital_region_key                |                                                                                          |
| `+0x65`                   | u16                  | trade_origin_region_key           |                                                                                          |
| `+0x67`                   | u16                  | region_group_key                  |                                                                                          |
| `+0x69`                   | u8                   | unknown_6a                        |                                                                                          |
| `+0x6A`                   | u32                  | waypoint_key                      |                                                                                          |
| `+0x6E`                   | u32                  | node_key                          |                                                                                          |
| `+0x72`                   | u32                  | region_attribute_type             |                                                                                          |
| `+0x76`                   | f32[3]               | territory_center                  |                                                                                          |
| `+0x82`                   | f32[3]               | return_position                   |                                                                                          |
| `+0x8E`                   | u32                  | vector_count                      |                                                                                          |
| `+0x92`                   | f32[vector_count][3] | unknown_93_vectors                |                                                                                          |
| `unknown_93_vectors+0x00` | u16                  | exploration_point                 |                                                                                          |
| `unknown_93_vectors+0x02` | u8                   | has_region_weather                |                                                                                          |
| `unknown_93_vectors+0x03` | bytes[3]             | padding_96                        | Aligns `temperature`                                                                     |
| `unknown_93_vectors+0x06` | f32                  | temperature                       |                                                                                          |
| `unknown_93_vectors+0x0A` | f32                  | humidity                          |                                                                                          |
| `unknown_93_vectors+0x0E` | f32                  | oil_rate                          |                                                                                          |
| `unknown_93_vectors+0x12` | f32                  | water_rate                        |                                                                                          |
| `unknown_93_vectors+0x16` | f32                  | rain_amount                       |                                                                                          |
| `unknown_93_vectors+0x1A` | u32                  | rain_tick_ready                   |                                                                                          |
| `unknown_93_vectors+0x1E` | u32                  | rain_tick_keep                    |                                                                                          |
| `unknown_93_vectors+0x22` | i32                  | select_weather_time               |                                                                                          |
| `unknown_93_vectors+0x26` | u32                  | bank_no_environment               | `BankNo_Environment`, `0` to `43`                                                        |
| `unknown_93_vectors+0x2A` | u32[18]              | bank_nos                          | `BankNo_*` in slot order, `0` or `1001` to `8001`. See [Music Slots](#music-slots)       |
| `unknown_93_vectors+0x72` | u32[18]              | music_indexes                     | `MusicIdx_*` in slot order, `0` to `265`                                                 |
| `unknown_93_vectors+0xBA` | u8                   | unknown_14c                       | `1` in every record. The client sets it when it makes the record, no column fills it |
| `unknown_93_vectors+0xBB` | bytes[3]             | padding_14d                       | Aligns the next member in the client's struct, never set                                 |
| `unknown_93_vectors+0xBE` | u16                  | warehouse_npc_key                 |                                                                                          |
| `unknown_93_vectors+0xC0` | u16                  | warehouse_npc_dialog_index        |                                                                                          |
| `unknown_93_vectors+0xC2` | u16                  | worker_npc_key                    |                                                                                          |
| `unknown_93_vectors+0xC4` | u16                  | worker_npc_dialog_index           |                                                                                          |
| `unknown_93_vectors+0xC6` | u16                  | stable_npc_key                    |                                                                                          |
| `unknown_93_vectors+0xC8` | u16                  | stable_npc_dialog_index           |                                                                                          |
| `unknown_93_vectors+0xCA` | u16                  | wharf_npc_key                     |                                                                                          |
| `unknown_93_vectors+0xCC` | u16                  | wharf_npc_dialog_index            |                                                                                          |
| `unknown_93_vectors+0xCE` | u16                  | item_market_npc_key               |                                                                                          |
| `unknown_93_vectors+0xD0` | u16                  | item_market_npc_dialog_index      |                                                                                          |
| `unknown_93_vectors+0xD2` | u16                  | delivery_npc_key                  |                                                                                          |
| `unknown_93_vectors+0xD4` | u16                  | delivery_npc_dialog_index         |                                                                                          |
| `unknown_93_vectors+0xD6` | u8                   | is_free_revival_area              |                                                                                          |

### Region Tail (variable: 139 bytes + region keys)

| Offset                             | Type                       | Field                                | Notes |
| ---------------------------------- | -------------------------- | ------------------------------------ | ----- |
| `+0x00`                            | u8                         | is_challenge_siege                   |       |
| `+0x01`                            | u16                        | min_participants                     |       |
| `+0x03`                            | u16                        | max_participants                     |       |
| `+0x05`                            | f32                        | siege_ap_limit                       |       |
| `+0x09`                            | f32                        | siege_dr_limit                       |       |
| `+0x0D`                            | f32                        | siege_evasion_limit                  |       |
| `+0x11`                            | u32                        | siege_evasion_rate_limit             |       |
| `+0x15`                            | u16                        | siege_volunteer_limit                |       |
| `+0x17`                            | u8                         | siege_option_type                    |       |
| `+0x18`                            | u8                         | is_world_boss_reward                 |       |
| `+0x19`                            | f32[3]                     | escape_point                         |       |
| `+0x25`                            | f32[3]                     | revive_point                         |       |
| `+0x31`                            | u64                        | siege_node_link_count                | Count of `siege_node_link_region_keys`; `0` to `7` on client 1784 |
| `+0x39`                            | u16[siege_node_link_count] | siege_node_link_region_keys          | Region keys, mostly neighbours: region 214 holds `211, 212, 213`; set on 77 regions. Matches `SiegeNodeLink`, see Field Names |
| `siege_node_link_region_keys+0x00` | f32                        | siege_horse_ap_limit                 |       |
| `siege_node_link_region_keys+0x04` | f32                        | siege_ship_ap_limit                  |       |
| `siege_node_link_region_keys+0x08` | u32                        | text_no                              |       |
| `siege_node_link_region_keys+0x0C` | u8                         | siege_occupy_guild_war               | Set on regions 78, 203 and 230 |
| `siege_node_link_region_keys+0x0D` | f32                        | siege_guild_total_cost               | `1000.0` on 82 regions, all with `node_war_day` `7`, else `0` |
| `siege_node_link_region_keys+0x11` | u8                         | is_pve_arena_zone                    | Set on regions 950 and 1070 |
| `siege_node_link_region_keys+0x12` | u8                         | unknown_tail_46                      | Set on region 1072 |
| `siege_node_link_region_keys+0x13` | u32                        | village_siege_score                  | `0`, `100`, `1001`, `10011` or `100111` |
| `siege_node_link_region_keys+0x17` | u16                        | instance_map_key                     | `151` and `153` on client 1784 |
| `siege_node_link_region_keys+0x19` | u32                        | siege_dr_rate_limit                  |       |
| `siege_node_link_region_keys+0x1D` | f32                        | siege_accuracy_limit                 |       |
| `siege_node_link_region_keys+0x21` | u32                        | siege_accuracy_rate_limit            |       |
| `siege_node_link_region_keys+0x25` | u32[4]                     | siege_resistance_limits              |       |
| `siege_node_link_region_keys+0x35` | u32                        | siege_special_evasion_limit          |       |
| `siege_node_link_region_keys+0x39` | u8                         | is_premium_character_possible_region |       |
| `siege_node_link_region_keys+0x3A` | f32[3]                     | town_point                           |       |
| `siege_node_link_region_keys+0x46` | f32[3]                     | siege_freecam_position               |       |

On client 1784 the file holds 1,062 records. Of the 1,056 region keys it
shares with client 3473, at least 932 hold the same value in each field
named here, apart from the string indices, `village_tax_rate_sum`, `padding_96` and
`siege_dr_rate_limit`.

## Field Names

Two sources name most of the head fields:

- The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::RegionInfo` lists the members `_regionKey`, `_colorKey`, `_regionType`, `_isSafeZone`, `_isArenaZone`, `_isSea`, `_isDesert`, `_isPrison`, seven town and war flags, `_accessibleArea`, `_villageTaxLevel`, `_dropGroupRerollCountOfSieger`, `_isLocator`, `_villainRespawnExploreKey`, `_villainRespawnPosition`, `_isAncientDungeon`, `_isEscape`, the day and night region skills, `_territoryKey`, `_areaName`, `_returnRegionName`, `_tradeOriginRegionKey`, `_regionGroupKey`, `_waypointKey`, `_exploreKey`, `_regionAttributeType`, `_returnPosition`, `_explorationPoint` ... `_isFreeRevivalArea` in this order. Today's record stores them in the same order without padding or pointers, with newer fields in between. Its loader, `GameCommonParameterLoaderFromExcel::LoadRegionInformation`, reads them from the columns of `Region_Table`.
- The version 519 server emulator ships the developers' `Region_Table` with its original column names and values. I matched every column against every head and tail offset over the 896 region keys it shares with the client file.

Matches on client 3464 (896 shared region keys). The mismatches are regions changed since 2021:

| Offset       | Field                    | `Region_Table` column      | Matching regions |
| ------------ | ------------------------ | -------------------------- | ---------------- |
| `+0x02`      | color                    | `B`, `G`, `R`              | 895              |
| `+0x0C`      | is_safe_zone             | `IsSafe`                   | 889              |
| `+0x0E`      | is_sea                   | `IsSea`                    | 893              |
| `+0x0F`      | is_desert                | `IsDesert`                 | 896              |
| `+0x10`      | is_not_dig               | `IsNotDig`                 | 896              |
| `+0x11`      | is_ocean                 | `IsOcean`                  | 895              |
| `+0x12`      | is_prison                | `IsPrison`                 | 896              |
| `+0x1B`      | is_accessible_area       | `AccessibleArea`           | 867              |
| `+0x1C`      | is_node_access           | `isNodeAccess`             | 891              |
| `+0x25`      | is_locator               | `Locator`                  | 894              |
| `+0x26`      | villain_respawn_node_key | `VillainRespawnExploreKey` | 822              |
| `+0x36`      | is_ancient_dungeon       | `IsAncientDungeon`         | 896              |
| `+0x37`      | is_escape                | `Isescape`                 | 895              |
| `+0x38`      | is_special_zone          | `IsSpecialZone`            | 896              |
| `+0x39`      | is_vehicle_dead_zone     | `VehicleDeadZone`          | 896              |
| `+0x3C`      | skill_no                 | `SkillNo`                  | 896              |
| `+0x3E`      | skill_apply_rate         | `SkillApplyRate`           | 896              |
| `+0x44`      | skill_no_2               | `SkillNo2`                 | 896              |
| `+0x46`      | skill_apply_rate_2       | `SkillApplyRate2`          | 896              |
| `+0x54`      | night_skill_no           | `NightSkillNo`             | 896              |
| `+0x56`      | night_skill_apply_rate   | `NightSkillApplyRate`      | 896              |
| `+0x5A`      | territory_key            | `TerritoryKey`             | 886              |
| `+0x5C`      | name_index               | `AreaName`                 | 838              |
| `+0x60`      | return_position_name     | `ReturnPositionName`       | 752              |
| `+0x66`      | trade_origin_region_key  | `TradeOriginRegion`        | 868              |
| `+0x68`      | region_group_key         | `RegionGroupKey`           | 890              |
| `+0x6B`      | waypoint_key             | `WaypointKey`              | 890              |
| `+0x6F`      | node_key                 | `ExploreKey`               | 889              |
| `+0x73`      | region_attribute_type    | `RegionAttributeType`      | 896              |
| `+0x83`      | return_position          | `ReturnPositionX`, `Y`     | 838              |
| `+0x93`      | exploration_point        | `ExplorationPoint`         | 896              |
| `+0xD1`      | is_free_revival_area     | `FreeRevivalArea`          | 884              |
| tail `+0x18` | is_world_boss_reward     | `WorldBossReward`          | 896              |

`villain_respawn_node_key` matches less often because the node keys were renumbered: the server's `1001` is `1727` here. The server's `ReturnPositionZ` column holds place-name text, so only X and Y were compared. Columns with no match in this file: the music columns (`BankNo_*`, `MusicIdx_*`, which only Layout 1 stores), `Temperature`, `Humility`, `WindDir`, `OilRate`, `WaterRate` (the file takes its weather from another sheet, see [Weather](#weather)), `VillageTaxLevel`, `LimitMemberAtSiege`, `MonsterGroupForTotem` and the node war day (`VillageSiegeType`, changed since 2021; `node_war_day` stays on the client Lua enum).

`is_arena_zone` (`+0x0D`) and `villain_respawn_position` (`+0x2A`) have no column; they are named from their place in the 2016 member order between two matched fields.


`pc_delivery_region_keys` is the 2016 `gc::RegionInfo`
`_pcDeliveryRegionKeyList`; the version 1784 server builds it from waypoint
paths and checks a PC delivery request against it, see
[`regioninfo_linkandcheckvalid2.bss`](regioninfo_linkandcheckvalid2_bss.md)
Field Names. The extractor's "warehouse group" reading does not fit that
use.

Layout 1 matches the sheets of the version 1784 server datasheets. Its
`Region_Table` has 1,062 rows, one per record of the client 1784 file. Every
named head field of Layout 1 and `is_world_boss_reward` match their columns
in the table above on all 1,062 rows, and `color` matches `R`, `G`, `B`.
`name_index` and `is_accessible_area` match on all rows but the 95 records
the client file names `UnKnown`. Its `SiegeOptionRegion` sheet has one row
per node war region (82, keyed by region key) and matches the node war
fields: `siege_ap_limit` is `SiegeMaxDD`, `siege_dr_limit` `SiegeMaxPV`,
`siege_evasion_limit` `SiegeMaxDV`, `siege_accuracy_limit` `SiegeMaxHit`,
`siege_dr_rate_limit` `SiegeDamageReduction` and `siege_resistance_limits`
the four `SiegeMaxResist*` columns (equal in every row). Where a row is
empty the file holds the `FLT_MAX` or `0x7FFFFFFF` filler.

The names below come from the same sheets and from the game code of client
1784, where I checked that the reader stores each field in the slot the sheet
loader fills with that column. Rows are the ones with a filled cell:

| Field                         | Sheet               | Column                                                       | Rows equal (client 1784) |
| ----------------------------- | ------------------- | ------------------------------------------------------------ | ------------------------ |
| `siege_evasion_rate_limit`    | `SiegeOptionRegion` | `SiegeMaxDVRate`                                             | 81 of 81                 |
| `siege_accuracy_rate_limit`   | `SiegeOptionRegion` | `SiegeMaxHitRate`                                            | 81 of 81                 |
| `siege_resistance_limits`     | `SiegeOptionRegion` | `SiegeMaxResistStun`, `Catch`, `Knockdown`, `Knockback`      | 81 of 81                 |
| `siege_horse_ap_limit`        | `SiegeOptionRegion` | `SiegeHorseMaxDD`                                            | 81 of 81                 |
| `siege_ship_ap_limit`         | `SiegeOptionRegion` | `SiegeShipMaxDD` (`99999999`, stored as the f32 `100000000`) | 81 of 81                 |
| `siege_special_evasion_limit` | `SiegeOptionRegion` | `SiegeSpecialAvoidance`                                      | 81 of 81                 |
| `siege_option_type`           | `SiegeOptionRegion` | `SiegeOptionType`, `3` for an empty cell                     | 21 of 21                 |
| `siege_guild_total_cost`      | `SiegeOptionRegion` | `SiegeGuildTotalCost` (`1000`, `0` without a row)            | 82 of 82                 |
| `siege_node_link_region_keys` | `SiegeOptionRegion` | `SiegeNodeLink`                                              | 82 of 82                 |
| `siege_freecam_position`      | `SiegeOptionRegion` | `SiegeFreecamPosition`                                       | 82 of 82                 |
| `max_participants`            | `SiegeOptionRegion` | `LimitMemberAtSiege`, see below                              | 21 of 82                 |
| `siege_volunteer_limit`       | `SiegeOptionRegion` | `SiegeGuildVolunteerLimitCount`                              | 25 of 82                 |
| `village_tax_level`           | `SiegeOptionRegion` | `VillageTaxLevel`                                            | 43 of 82                 |
| `village_tax_rate`            | `SiegeOptionRegion` | `VillageTaxRateByLevel`                                      | 38 of 77                 |
| `village_siege_score`         | `SiegeOptionRegion` | `VillageSiegeScore`                                          | 38 of 77                 |
| `siege_occupy_guild_war`      | `Region_Table`      | `SiegeOccupyGuildWar`                                        | 3 of 3                   |

The evasion rate and accuracy rate limits hold the same value in every row, and
so do the horse limit and `siege_ap_limit`, so the order in the game code tells
them apart, not the values. The last five `SiegeOptionRegion` columns differ on
many rows because the sheet was edited later. `siege_volunteer_limit` also holds
the 3 max war heroes the node tooltip shows, on all 63 node war regions of
client 3537.

`max_participants` comes from the siege sheets, not from the `LimitMemberAtSiege`
column of `Region_Table`. The decompiled version 1784 server code first reads
the column `LimitMemberAtSiege_<service type>`, such as `LimitMemberAtSiege_24`,
and takes `LimitMemberAtSiege` when the sheet has no such column. It does this
for `SiegeOptionRegion`, whose cell is one number, and for
`SiegeOptionByRegion`, whose cell may also read `min,max`. The client reads it
through `getMaxMemberAtSiege()`.

More fields hold one value on every record, so only the game code of client
1784 names them:

| Field                               | Source                                                                                               |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `skill_no_3`, `skill_apply_rate_3`  | `Region_Table` `SkillNo3` and `SkillApplyRate3`                                                      |
| `drop_group_reroll_count_of_sieger` | `Region_Table` `DropGroupRerollCountOfSieger`                                                        |
| `is_challenge_siege`                | `Region_Table` `IsChallengeSiege`. The version 1784 server sheet sets it on some rows, the file on none |
| `select_weather_time`               | `RegionWeather_Table` `SelectWeatherTime`                                                            |
| `min_participants`                  | The first number of `LimitMemberAtSiege` in `SiegeOptionByRegion`                                    |
| `text_no`                           | Row of LOC type 17, which replaces the region name and the return point name when it is set          |

`is_village_war_zone` is `Region_Table` `IsVillageWarArea`, equal on 992 of
the 1,062 rows of client 1784.

### Siege Tax

`min_siege_tax` and `max_siege_tax` are the range of the taxes a siege pays to
the guild that holds the region. The official patch notes of April 30, 2026 list
the taxes a lord collects as 30 to 40 billion silver for tier 1, 50 to 60
billion for tier 2 and 60 to 70 billion for tier 3. They name Balenos as tier 1,
Serendia as tier 2, and Mediah and Valencia as the unlimited territories. The
capitals of clients 3302 to 3483 hold exactly these ranges: Velia 30 to 40,
Heidel 50 to 60, Altinova and Valencia City 60 to 70. Client 3537 moved the
tiers. Heidel now has 30 to 40, Velia 50 to 60, and Calpheon City took the place
of Altinova. `village_tax_level` and the limit set moved with the range: level
`5` is tier 1, `6` tier 2 and `7` tier 3.

The node war regions have a range of their own, 2 billion wide. On client 3561:

| Regions                          | Range in billion silver |
| -------------------------------- | ----------------------- |
| Balenos and Serendia, land nodes | 4 to 6                  |
| Valencia and Edania              | 7 to 9                  |
| Calpheon and Ulukita, land nodes | 10 to 12                |
| Islands, `village_tax_level` 1   | 4 to 6                  |
| Islands, `village_tax_level` 2   | 5 to 7                  |
| Islands, `village_tax_level` 3   | 6 to 8                  |

The patch notes give no number for a node, so the name of the node war ranges
rests on the capitals and on the island steps, which follow `village_tax_level`.

### Tax Level

`village_tax_level`, `village_tax_rate` and `village_siege_score` move
together on client 1784:

| Level | Rate           | Score    | Regions (client 1784) |
| ----- | -------------- | -------- | --------------------- |
| `0`   | `120` or `180` | `100`    | 20                    |
| `1`   | `250`          | `1001`   | 13                    |
| `2`   | `300`          | `10011`  | 15                    |
| `3`   | `400`          | `100111` | 28                    |

On client 3537 the 63 node war regions keep the rates `250`, `300` and `400`
of levels `1` to `3`, but all store the score `10011`. The four siege capitals
hold levels `5` to `7` and rate `0`.

`village_tax_rate_sum` is the sum of `village_tax_rate` over the whole file. The
client adds the rates up again while it loads the file and compares the two
(checked in the game code of client 1784).

### Town and War Flags

The 2016 `gc::RegionInfo` has seven flags in this place: `_isKingWarZoneOnly`,
`_isLordWarZoneOnly`, `_isVillageWarZone`, `_isKingOrLordWarZone`,
`_isMainTown`, `_isMinorTown` and `_isMainOrMinorTown`. Client 1784 has the
same seven, and its Lua getters name the last five.

The client sets the first two from `region_type` (checked in the game code of
client 1784): `is_king_war_zone_only` for types 3 and 5, `is_lord_war_zone_only`
for type 4. Both rules hold on every record of clients 1762, 1784, 1838, 2978,
3251, 3483, 3537 and 3561. The client
copies them to the region's territory, where they are `is_king_territory_only` and
`is_lord_territory_only` of [`territoryinfo.bss`](territoryinfo_bss.md).

### Weather

The 36 bytes from `has_region_weather` to `select_weather_time` are the region's row of
`RegionWeather_Table`, not of `Region_Table`. `temperature`, `humidity`
(`Humility`), `oil_rate`, `water_rate`, `rain_amount`, `rain_tick_ready` and
`rain_tick_keep` match their columns on all 1,062 rows of client 1784.
`SelectWeatherTime` is empty in the sheet, and the file has `-1`. The client sets
`has_region_weather` on every region with a row in the sheet.

### Town NPCs

`warehouse_npc_key` to `delivery_npc_key` are character keys. The client reads
them through `hasWareHouseNpc()`, `hasNpcWorkerNpc()`, `hasStableNpc()`,
`hasItemMarketNpc()` and `hasDeliveryNpc()`, and no getter reads the fourth.
It fills them by `CppEnums.SpawnType`: `6`, `22`, `7`, `8`, `25` and `9` in file
order (checked in the game code of client 1784).
The Korean titles of the NPCs agree on clients 1784 and 3537: storage keepers
(`창고지기`), work supervisors (`작업감독관`), stable keepers (`마구간지기`),
wharf managers (`나루터지기`), marketplace directors (`거래소장`) and storage
keepers again.

The u16 after each key is the NPC's `dialogIndex` from its `<SpawnInfo>` in
`regionclientdata_*.xml`, the value [`npcsimply.bss`](npcsimply_bss.md#dialog-index)
stores as `dialog_index`. On the same eight clients as in
[Town and War Flags](#town-and-war-flags) the two are equal for every NPC both files hold, except character 40071 on clients 2978 and 3251 (`123` here,
`1` there).

### Territory Center

`territory_center` is set only on regions that are their own
`capital_region_key`: 10 on client 1784 and 14 on client 3537. No sheet column
holds it. The game code of client 1784 works it out from all regions with that
capital, as the mean of

- the position of each region's own waypoint, when it has one, and
- the position of every node inside the region, the same waypoint included.

So a region's main node counts twice. The world map moves to this point when
the player picks a territory. On client 1784 the rule gives the stored
position within 0.3 units on 7 of the 10 capitals, on 4 of them only after
counting one node differently. See
[Open Questions](#which-nodes-does-territory_center-count).

### Music Slots

`bank_nos` and `music_indexes` (Layout 1) hold the `BankNo_*` and `MusicIdx_*`
columns of `Region_Table`, both in this order:

| Slot | Column suffix    | Slot | Column suffix  | Slot | Column suffix            |
| ---- | ---------------- | ---- | -------------- | ---- | ------------------------ |
| 0    | `NormaiDay`      | 6    | `CombatBoss`   | 12   | `GuildTeamBattle`        |
| 1    | `NormaiNight`    | 7    | `CombatHpLow`  | 13   | `BattleRoyale`           |
| 2    | `CombatLv1`      | 8    | `Riding`       | 14   | `BattleRoyaleLobby`      |
| 3    | `CombatLv2`      | 9    | `Racing`       | 15   | `BattleRoyaleLostRegion` |
| 4    | `CombatNightLv1` | 10   | `VillageSiege` | 16   | `NationSiegeStart`       |
| 5    | `CombatNightLv2` | 11   | `Siegewarfare` | 17   | `Undersea`               |

All 37 columns, `BankNo_Environment` included, equal the sheet on 1,062 of
1,062 rows of client 1784. Slots 12 to 16 hold the same values in every row, so
their order comes from the game code of client 1784.

### Points and Instance Maps

`is_premium_character_possible_region` matches `Region_Table`
`PremiumCharacterPossibleRegion` on all 1,062 rows of client 1784 and on the
live client: all 1,056 region keys the sheet shares with the client 3537
file.

`escape_point`, `revive_point`, `town_point` and `instance_map_key` match the
`Region_Table` columns `EscapePoint`, `RevivePoint`, `TownPoint` and
`InstanceMapKey` too. The sheet writes a point as the text `x, y, z` with `y`
the height, and the file stores an empty cell as three zeros. I compared all
1,062 region keys of client 1784, and the 1,060 the sheet shares with client
3537:

| Field              | Rows equal (client 1784) | Cells the sheet fills, equal (client 1784) | Rows equal (client 3537) | Cells the sheet fills, equal (client 3537) |
| ------------------ | ------------------------ | ------------------------------------------ | ------------------------ | ------------------------------------------ |
| `escape_point`     | 997                      | 74 of 75                                   | 1,048                    | 65 of 73                                   |
| `revive_point`     | 997                      | 43 of 44                                   | 1,050                    | 38 of 42                                   |
| `town_point`       | 1,058                    | 25 of 25                                   | 1,055                    | 25 of 25                                   |
| `instance_map_key` | 1,062                    | 20 of 20                                   | 1,057                    | 20 of 20                                   |

On client 1784 every row that differs is one of the 95 records the file names
`UnKnown`. I checked the use of the points in the game code of client 1784: a
player who dies and picks the nearest node comes back at the region's
`revive_point` when it has one, whatever node is near, and the nearest town
works the same way with `town_point`. Nothing there reads `escape_point`, so
its use rests on the name.

## Enum Values

### `region_type` (`CppEnums.RegionType`)

Names from `global_define_cpp_enum.luac`, without the `eRegionType_` prefix. The enum ends with `_Count` = 7, but the file also uses 7 and 8; no client Lua names them, so the table shows the number (see Open Questions).

| ID  | Name          | Records | Examples                                                                    |
| --- | ------------- | ------- | --------------------------------------------------------------------------- |
| 0   | MinorTown     | 45      | Glish, Olvia, Keplan, Port Epheria, Western Guard Camp                      |
| 1   | MainTown      | 14      | The territory capitals: Velia, Heidel, Calpheon City ... Angavu Outpost     |
| 2   | Hunting       | 1489    | Every field region                                                          |
| 3   | Siege         | 14      | Calpheon Castle Site, Lake Kaia, Mediah Shore, Treant Forest                |
| 4   | Fortress      | 8       | Balenos Forest, Southern Neutral Zone, Naga Marsh                           |
| 5   | CastleInSiege | 13      | Calpheon Castle, Mediah Castle, Kamasylvia Castle, Duvencrune               |
| 6   | Arena         | 8       | Velia Duel Arena, Battle Arena, Valencia Arena                              |
| 7   | (not in enum) | 2       | Pit of the Undying (950, 1070); `is_pve_arena_zone` is set on exactly these |
| 8   | (not in enum) | 1       | Battle Arena (1072); `unknown_tail_46` is set on exactly this one           |

### `node_war_day` (`CppEnums.VillageSiegeType`)

`0` Sunday, `1` Monday, `2` Tuesday, `3` Wednesday, `4` Thursday, `5` Friday, `6` Saturday, `7` none. Client 3458 has 6 regions on each day from Sunday to Thursday, 33 on Friday (most of them Margoria islands) and none on Saturday, the conquest war day.

## Notes

- **LOC type 17 is the region name.** All 1594 region keys resolve in LOC type 17, which has 1658 IDs; the other 64 (750, 807 to 809, 821, 1177, 1178, 1417 ...) have no region in this client and look like retired regions. The `plantworkerselect.bss` selection IDs are region keys too: all 31 are towns of type `MainTown` or `MinorTown`. So both readings hold: type 17 names regions, and the worker-selection towns are regions; the `buff.dbss` town keys name towns through the same type. [`languagedata_loc.md`](../other/languagedata_loc.md) says so.
- **`region_info.xml`** (`gamecommondata/`) keys its boxes by the same region key: `<box region_index=...>` matches `region_key`, and every one of its 183 region keys exists here. It is not a box per region: it holds 721 boxes (AABB plus an oriented box, `fieldNo="1"` on all) for 183 regions, nearly all caves, interiors and other small enclosed regions (Ossuary, Coastal Cave, Imp Cave, Secret Cave, Basement Cellar). Each box has a `property_index` into a 187-entry `propertyArray` of `WeatherTable`/`WeatherTime` values, and a `binArray` of 10626 grid cells indexes the boxes spatially. The `return_position` falls inside the region's own boxes for only 18 of the 183, so it is not the region position.
- **The return point.** `return_position_name` and `return_position` are `Region_Table`'s `ReturnPositionName` and `ReturnPositionX/Y/Z` (`_returnRegionName` and `_returnPosition` in the 2016 client). Grouping the records by the position gives 230 groups, and 214 of them share a single name: 90 regions point to `벨리아 마을` (Velia) at `(-1226, -7012, 81647)`, 107 to `하킨자 성전` (Hakinza Sanctuary), 81 to `알티노바` (Altinova). The name is often the territory capital or the `trade_origin_region_key` region, but matches neither consistently (463 and 470 of 1594, client 3458).
- The node war regions are field regions plus a few castles and towns: each day from Sunday to Thursday lists one region from each of six territories, for example Sunday holds Forest of Plunder, Orc Camp, Quint Hill, Valencia Castle, Neruda Plain and Neftak Outpost.
- Several flag bytes repeat `region_type` (see [Town and War Flags](#town-and-war-flags)). The tail does the same for the two types past the enum: `is_pve_arena_zone` marks type 7 and `unknown_tail_46` type 8.
- **Region buff skills.** `skill_no` applies by day and `night_skill_no` at night, each with its apply rate. On client 3464 the set records are: the Valencia desert regions with `40338` Debuff Desert Morning (rate `50000`) by day and `40339` Debuff Desert Evening (`45000`) at night; Mountain of Eternal Winter with `41517` (no LOC skill name) by day and `40339` at night; the Margoria regions and the Crow Merchants' Vessel with `40434` Summon Phantom Ship by day and night, plus `40452` Summon Margoria Grim Reaper in `skill_no_2`. The scale of the apply rates is not known.
- **`is_not_dig` and the Shabby Shovel.** The Shabby Shovel (item `16139`, sold by the Valencia material vendors) says "You can dig the sand with this in the desert" and yields a Bag of Muddy Water (`6657`). Every `is_not_dig` region also has `is_desert` set, and all eight are enclosed or special spots inside the desert (temples, ruins, a mine, two jails, the Ibellab Oasis, Muiquun). So the flag likely turns off shovel digging where `is_desert` would allow it. Neither the client Lua nor the server code reads it, so this rests on the region list; see In-Game Checks.
- **The siege block in the tail.** `max_participants`, the `siege_*` limits, `unknown_tail_86` and the siege tax range are filled only on the 63 node war regions and the four capitals Velia, Heidel, Altinova and Valencia City; every other region carries `FLT_MAX`, `0x7FFFFFFF` or `0` there, and `+0x4D` holds `658`; the parser leaves every `siege_*` limit `None` where `max_participants` is 0. The client reads the same limits per region through `ToClient_getLimitSiegeDDByRegionKey`, `...HitByRegionKey`, `...DVByRegionKey`, `...PVByRegionKey`, `...DVRateByRegionKey`, `...HitRateByRegionKey` and `...StunResistByRegionKey` (`panel_worldmap_nodetooltip_villagewar_all_1.luac`, `new_worldmap_territorytooltip.luac`), and the participant cap through `getMaxMemberAtSiege`.
- **How the limit fields were mapped.** The node war regions use five fixed limit sets:

  | AP   | DR   | Evasion | Accuracy | DR rate | Acc. / eva. rate | Resistance |
  | ---- | ---- | ------- | -------- | ------- | ---------------- | ---------- |
  | 245  | 223  | 741     | 645      | 7%      | 15% / 15%        | 20%        |
  | 362  | 327  | 847     | 715      | 14%     | 15% / 15%        | 30%        |
  | 485  | 365  | 913     | 781      | 22%     | 20% / 20%        | 50%        |
  | 540  | 407  | 966     | 824      | 28%     | 100% / 100%      | 100%       |
  | 9999 | 9999 | 9999    | 9999     | 100%    | 100% / 100%      | 100%       |

  Black Desert Foundry's node war guide lists the old Tier 1 Beginner limits as AP 245, damage reduction 223, accuracy 645, evasion 741, damage reduction rate 7%, accuracy and evasion rate 15% and resistance 20%: the first set, field for field. Its Tier 1 Intermediate rates (14%, 15%, 15%, 30%) match the second set, whose flat values have been raised since. The `9999` set is the uncapped one. Velia (`560 / 410 / 768 / 680`) and Heidel (`680 / 530 / 908 / 820`) have their own. The sets no longer follow today's node tiers (Hexe Sanctuary and Longleaf Tree Sentry Post are both Tier 4 but use the 485 and 362 sets), and neither the tier nor the 550 / 720 gear score limit of the construction mode node wars is stored in this file.
- **The capital records hold the live limits.** In game, Trina Fort (Calpheon) and City of the Dead (Ulukita) both show AP limit 680, damage reduction 530, evasion 908, accuracy 820 and damage reduction rate 30%: exactly Heidel's record, not their own `9999` and `540` sets. So the four capital records look like the limit sets per territory pair of the construction mode node wars: Heidel for Calpheon and Ulukita (gear score limit 720, confirmed by both nodes), Altinova and Valencia City (`9999`, uncapped) for Valencia and Edania (no gear score limit, consistent but not checked in game), Velia (`560` set) unconfirmed. The per-node sets in the table above look like leftovers from the older tier system. Both tooltips also show an HP limit of 11,000, which this file has no field for.
- **Occupation mode overrides these values.** Balenos and Serendia run their node wars in occupation mode, and there the in-game node tooltip ignores this file: Castle Ruins, Glish Swamp, Orc Camp and Wolf Hills all show AP limit 395, evasion 738, damage reduction 335, damage reduction rate 20%, accuracy 650, 25 max participants and 3 max war heroes, while this file gives them four different limit sets and 55, 45, 65 and 80 participants. [`siegeterritoryoptionstaticstatus.bss`](siegeterritoryoptionstaticstatus_bss.md) holds them: its Balenos and Serendia row has HP 6,500, AP 395, damage reduction 335, accuracy 650, evasion 738 and damage reduction rate 20%, and its Calpheon and Ulukita row has HP 11,000 and Heidel's set. The tooltip also lists limits this file has no field for (critical hit rate and damage, back / down / air attack damage at 20%, HP 6,500, HP recovery 5, Black Spirit's Rage 100% and its recovery 0.15%, stamina 2,100).
- `unknown_tail_86` (`0`, `5`, `15`) follows the territory pairs of the construction mode node wars on the land nodes: `0` on Balenos and Serendia (gear score limit 550), `5` on Calpheon and Ulukita (720), `15` on Valencia and Edania (no limit). Client 3537 swapped the last two pairs. The island nodes carry `0` in every territory.
- [`regionclientdata_<code>_.xml`](../other/regionclientdata_xml.md) places NPCs per region, keyed by the same region key (`<RegionInfo Key=...>`).
- [`regioninfo_linkandcheckvalid2.bss`](regioninfo_linkandcheckvalid2_bss.md) stores `pc_delivery_region_keys` again, one record per region; its lists equal this file's in every record of client 3458, and the links are mutual (when A lists B, B lists A).

## Open Questions

### Where the live node war values come from

Several values the node tooltip shows are not in this file, or differ from it:

- **Participant cap.** City of the Dead shows 40 max participants in game, while `max_participants` and the published construction mode table both say 35. Something overrides the cap per node.
- **Limits with no field here.** Critical hit rate and damage, back / down / air attack damage, Black Spirit's Rage and its recovery. HP, HP recovery and stamina are in [`siegeterritoryoptionstaticstatus.bss`](siegeterritoryoptionstaticstatus_bss.md), per territory group.

The remaining tooltip limits may be among the unnamed tail values of [`siegeterritoryoptionstaticstatus.bss`](siegeterritoryoptionstaticstatus_bss.md).

### Other tail fields

`unknown_tail_89` (`10`) and `unknown_tail_91` (`49`) are constant across the node war regions and `0` on the capitals. `unknown_tail_88` is `1` on the node war regions only. `unknown_tail_86` (`0`, `5`, `15`, and `100` on the capitals) follows the territory pairs (see Notes). Client 1784 does not have any of them, no sheet from about client 2052 has a column for them, and no client Lua names them.

`unknown_tail_46` is `1` for region type 8. On client 1784 the client asks the
server to teleport a player who enters such a region (checked in the game code).
What the type is for is still an in-game check below.

### The Flag `unknown_16`

Layouts 2 and 3 have a flag between `is_village_war_zone` and
`is_king_or_lord_war_zone` that marks the node war regions with
`conquest_siege_type` `4`. The seven flags of the 2016 `gc::RegionInfo` do not
have it, and no getter reads it.

### Which nodes does `territory_center` count?

On client 1784 the rule in [Territory Center](#territory-center) misses the stored position of Calpheon City by 332 units, Velia by 4,785 and Port Ratt by 14,117. Velia and Port Ratt have the sea nodes, so the set of nodes counted there most likely differs.

### Remaining Unknown Head Fields

`unknown_6a` is always `0` and `unknown_14c` always `1`, and nothing names them.
The three points of `unknown_d2_vectors` on region 230 come from no sheet: the
client of 1784 only checks that each lies in a region. `unknown_layout_3_cb` and
`unknown_layout_3_cf` look like the key and the dialog index of an NPC kind no
region has yet.

## In-Game Checks

### Shabby Shovel in a No-Dig Region

This checks whether `is_not_dig` turns off desert digging.

1. Buy a Shabby Shovel from a material vendor in Valencia.
2. Use it in the open desert, for example in the Great Desert of Valencia. Note that you get a Bag of Muddy Water.
3. Go to Ibellab Oasis or Roud Sulfur Mine (both have `is_not_dig` set) and use it again.

Expected result: the shovel works in step 2 and is refused or yields nothing in step 3. If it works in step 3 too, the flag does something else.

### Region Types 7 and 8

Needs zone (all):

- Pit of the Undying (`950` or `1070`, type 7)
- Battle Arena (`1072`, type 8)

`CppEnums.RegionType` ends at Arena (6) with `_Count` = 7, but Pit of the Undying (950, 1070) has type 7 and one Battle Arena (1072) type 8. I searched all 3060 client Lua scripts: no `eRegionType_` value past Arena exists, and the only scripts that touch region types compare against `Siege`, `Fortress` and `MinorTown`.

What the client does have are region getters that fit the two types: `isPVEArenaZone` (used by the death message, game exit, manufacture and Morning Land boss panels) next to `isArenaZone` and `isArenaArea`. Pit of the Undying is a PvE arena, so type 7 is probably a PvE arena. `is_arena_zone` is set on every type 6 arena and on 1072, not on Pit of the Undying. Type 8 is a third Battle Arena on Rema Island next to 436 and 437 (type 6); the only differences from 436 in the record are the type, the colour and `unknown_tail_46` (437 also sets `is_safe_zone`), so I cannot tell what sets it apart. Possibly the Battle Arena that Trial Characters are locked into.

Enter both and note the death message and the exit prompt. If Pit of the Undying shows the PvE arena handling that `isPVEArenaZone` drives, type 7 is the PvE arena. If 1072 shows the same as Battle Arena 436, the difference of type 8 is not visible there; anything else (for example a Trial Character notice) names it.

### Node War Limits Outside Calpheon and Ulukita

Needs zone (any one):

- a node war node in Valencia
- a node war node in Edania

Heidel's limit set is what Calpheon and Ulukita nodes show in game (see Notes). Read the node tooltip of one Valencia or Edania node. The expected result is the uncapped set of Altinova and Valencia City (`9999`). That would confirm the capital records as the limits per territory pair, and `unknown_tail_86` (`5` on Calpheon and Ulukita, `15` on Valencia and Edania) as the key that picks which capital's set a node uses. Velia's set (AP 560, damage reduction 410, evasion 768, accuracy 680, damage reduction rate 20%) matches no node seen so far: the occupation mode nodes of Balenos and Serendia show other values. Note any node that shows it.
