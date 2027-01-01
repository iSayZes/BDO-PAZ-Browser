# `oceansiegeinfo.bss` Format

## Purpose

The areas of the Blue Battlefield (ocean siege) region map, one row per
colour of `ui_texture/minimap/area/oceansiegemap.bmp`: the colour, a copy
of it, the islands (region keys) the area covers and the area number
that the [`worldmapoceansiegeregionforconquest.bss`](worldmapgrid_bss.md)
grid stores in its cells. The rows open like the 9-byte rows of
[`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md) and its siblings,
with a counted region list and the u16 area number in place of their
last u8.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes               |
| ------ | -------------- | -------------------- | ----- | ------- | ----------------------- |
| 1      | 2978 and later | `oceansiegeinfo.bss` | 480   | 29 Row  | 14 to 16, 16 on average |

| Layout | File                 | Known          | Unknown    |
| ------ | -------------------- | -------------- | ---------- |
| 1      | `oceansiegeinfo.bss` | 480 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `ba83a8605a3c`  |
| 3561   | Layout 1             | `ba83a8605a3c`  |
| 3537   | Layout 1             | `ba83a8605a3c`  |
| 3483   | Layout 1             | `ba83a8605a3c`  |
| 3482   | Layout 1             | `ba83a8605a3c`  |
| 3474   | Layout 1             | `ba83a8605a3c`  |
| 3473   | Layout 1             | `ba83a8605a3c`  |
| 3464   | Layout 1             | `ba83a8605a3c`  |
| 3458   | Layout 1             | `ba83a8605a3c`  |
| 3454   | Layout 1             | `ba83a8605a3c`  |
| 3444   | Layout 1             | `ba83a8605a3c`  |
| 3435   | Layout 1             | `ba83a8605a3c`  |
| 3426   | Layout 1             | `ba83a8605a3c`  |
| 3418   | Layout 1             | `ba83a8605a3c`  |
| 3412   | Layout 1             | `ba83a8605a3c`  |
| 3402   | Layout 1             | `ba83a8605a3c`  |
| 3396   | Layout 1             | `ba83a8605a3c`  |
| 3387   | Layout 1             | `ba83a8605a3c`  |
| 3381   | Layout 1             | `ba83a8605a3c`  |
| 3373   | Layout 1             | `ba83a8605a3c`  |
| 3364   | Layout 1             | `ba83a8605a3c`  |
| 3356   | Layout 1             | `ba83a8605a3c`  |
| 3349   | Layout 1             | `ba83a8605a3c`  |
| 3342   | Layout 1             | `ba83a8605a3c`  |
| 3335   | Layout 1             | `ba83a8605a3c`  |
| 3326   | Layout 1             | `ba83a8605a3c`  |
| 3321   | Layout 1             | `ba83a8605a3c`  |
| 3314   | Layout 1             | `ba83a8605a3c`  |
| 3303   | Layout 1             | `ba83a8605a3c`  |
| 3302   | Layout 1             | `ba83a8605a3c`  |
| 3293   | Layout 1             | `ba83a8605a3c`  |
| 3283   | Layout 1             | `ba83a8605a3c`  |
| 3275   | Layout 1             | `ba83a8605a3c`  |
| 3267   | Layout 1             | `ba83a8605a3c`  |
| 3258   | Layout 1             | `ba83a8605a3c`  |
| 3251   | Layout 1             | `ba83a8605a3c`  |
| 3242   | Layout 1             | `ba83a8605a3c`  |
| 3235   | Layout 1             | `ba83a8605a3c`  |
| 3229   | Layout 1             | `ba83a8605a3c`  |
| 3212   | Layout 1             | `ba83a8605a3c`  |
| 3203   | Layout 1             | `ba83a8605a3c`  |
| 3193   | Layout 1             | `ba83a8605a3c`  |
| 3186   | Layout 1             | `ba83a8605a3c`  |
| 3177   | Layout 1             | `ba83a8605a3c`  |
| 3169   | Layout 1             | `ba83a8605a3c`  |
| 3158   | Layout 1             | `ba83a8605a3c`  |
| 3151   | Layout 1             | `ba83a8605a3c`  |
| 3144   | Layout 1             | `ba83a8605a3c`  |
| 3133   | Layout 1             | `ba83a8605a3c`  |
| 3125   | Layout 1             | `ba83a8605a3c`  |
| 3118   | Layout 1             | `ba83a8605a3c`  |
| 3111   | Layout 1             | `ba83a8605a3c`  |
| 3103   | Layout 1             | `ba83a8605a3c`  |
| 3095   | Layout 1             | `ba83a8605a3c`  |
| 3086   | Layout 1             | `ba83a8605a3c`  |
| 3072   | Layout 1             | `ba83a8605a3c`  |
| 3062   | Layout 1             | `ba83a8605a3c`  |
| 3052   | Layout 1             | `ba83a8605a3c`  |
| 3045   | Layout 1             | `ba83a8605a3c`  |
| 3037   | Layout 1             | `ba83a8605a3c`  |
| 3030   | Layout 1             | `ba83a8605a3c`  |
| 3021   | Layout 1             | `ba83a8605a3c`  |
| 3012   | Layout 1             | `ba83a8605a3c`  |
| 3002   | Layout 1             | `ba83a8605a3c`  |
| 2995   | Layout 1             | `ba83a8605a3c`  |
| 2987   | Layout 1             | `ba83a8605a3c`  |
| 2978   | Layout 1             | `ba83a8605a3c`  |
| 2970   | No documented layout | `ba83a8605a3c`  |
| 2959   | No file              | `ba83a8605a3c`  |
| 2951   | No file              | `ba83a8605a3c`  |
| 2942   | No file              | `ba83a8605a3c`  |
| 2935   | No file              | `ba83a8605a3c`  |
| 2932   | No file              | `ba83a8605a3c`  |
| 2923   | No file              | `ba83a8605a3c`  |
| 2919   | No file              | `ba83a8605a3c`  |
| 2907   | No file              | `ba83a8605a3c`  |
| 2900   | No file              | `ba83a8605a3c`  |
| 2891   | No file              | `ba83a8605a3c`  |
| 2882   | No file              | `ba83a8605a3c`  |
| 2872   | No file              | `ba83a8605a3c`  |
| 2863   | No file              | `ba83a8605a3c`  |
| 2855   | No file              | `ba83a8605a3c`  |
| 2849   | No file              | `ba83a8605a3c`  |
| 2844   | No file              | `ba83a8605a3c`  |
| 2834   | No file              | `ba83a8605a3c`  |
| 2825   | No file              | `ba83a8605a3c`  |
| 2819   | No file              | `ba83a8605a3c`  |
| 2811   | No file              | `ba83a8605a3c`  |
| 2803   | No file              | `ba83a8605a3c`  |
| 2794   | No file              | `ba83a8605a3c`  |
| 2783   | No file              | `ba83a8605a3c`  |
| 2774   | No file              | `ba83a8605a3c`  |
| 2765   | No file              | `ba83a8605a3c`  |
| 2756   | No file              | `ba83a8605a3c`  |
| 2750   | No file              | `ba83a8605a3c`  |
| 2743   | No file              | `ba83a8605a3c`  |
| 2736   | No file              | `ba83a8605a3c`  |
| 2726   | No file              | `ba83a8605a3c`  |
| 2717   | No file              | `ba83a8605a3c`  |
| 2709   | No file              | `ba83a8605a3c`  |
| 2703   | No file              | `ba83a8605a3c`  |
| 2695   | No file              | `ba83a8605a3c`  |
| 2684   | No file              | `ba83a8605a3c`  |
| 2672   | No file              | `ba83a8605a3c`  |
| 2665   | No file              | `ba83a8605a3c`  |
| 2657   | No file              | `ba83a8605a3c`  |
| 2649   | No file              | `ba83a8605a3c`  |
| 2644   | No file              | `ba83a8605a3c`  |
| 2637   | No file              | `ba83a8605a3c`  |
| 2629   | No file              | `ba83a8605a3c`  |
| 2619   | No file              | `ba83a8605a3c`  |
| 2612   | No file              | `ba83a8605a3c`  |
| 2606   | No file              | `ba83a8605a3c`  |
| 2602   | No file              | `ba83a8605a3c`  |
| 2601   | No file              | `ba83a8605a3c`  |
| 2592   | No file              | `ba83a8605a3c`  |
| 2583   | No file              | `ba83a8605a3c`  |
| 2575   | No file              | `ba83a8605a3c`  |
| 2567   | No file              | `ba83a8605a3c`  |
| 2560   | No file              | `ba83a8605a3c`  |
| 2553   | No file              | `ba83a8605a3c`  |
| 2545   | No file              | `ba83a8605a3c`  |
| 2538   | No file              | `ba83a8605a3c`  |
| 2529   | No file              | `ba83a8605a3c`  |
| 2519   | No file              | `ba83a8605a3c`  |
| 2513   | No file              | `ba83a8605a3c`  |
| 2510   | No file              | `ba83a8605a3c`  |
| 2507   | No file              | `ba83a8605a3c`  |
| 2503   | No file              | `ba83a8605a3c`  |
| 2498   | No file              | `ba83a8605a3c`  |
| 2492   | No file              | `ba83a8605a3c`  |
| 2487   | No file              | `ba83a8605a3c`  |
| 2480   | No file              | `ba83a8605a3c`  |
| 2474   | No file              | `ba83a8605a3c`  |
| 2468   | No file              | `ba83a8605a3c`  |
| 2460   | No file              | `ba83a8605a3c`  |
| 2453   | No file              | `ba83a8605a3c`  |
| 2444   | No file              | `ba83a8605a3c`  |
| 2438   | No file              | `ba83a8605a3c`  |
| 2434   | No file              | `ba83a8605a3c`  |
| 2429   | No file              | `ba83a8605a3c`  |
| 2421   | No file              | `ba83a8605a3c`  |
| 2414   | No file              | `ba83a8605a3c`  |
| 2407   | No file              | `ba83a8605a3c`  |
| 2401   | No file              | `ba83a8605a3c`  |
| 2397   | No file              | `ba83a8605a3c`  |
| 2393   | No file              | `ba83a8605a3c`  |
| 2384   | No file              | `ba83a8605a3c`  |
| 2378   | No file              | `ba83a8605a3c`  |
| 2372   | No file              | `ba83a8605a3c`  |
| 2358   | No file              | `ba83a8605a3c`  |
| 2352   | No file              | `ba83a8605a3c`  |
| 2347   | No file              | `ba83a8605a3c`  |
| 2343   | No file              | `ba83a8605a3c`  |
| 2335   | No file              | `ba83a8605a3c`  |
| 2327   | No file              | `ba83a8605a3c`  |
| 2324   | No file              | `ba83a8605a3c`  |
| 2319   | No file              | `ba83a8605a3c`  |
| 2313   | No file              | `ba83a8605a3c`  |
| 2308   | No file              | `ba83a8605a3c`  |
| 2302   | No file              | `ba83a8605a3c`  |
| 2295   | No file              | `ba83a8605a3c`  |
| 2290   | No file              | `ba83a8605a3c`  |
| 2284   | No file              | `ba83a8605a3c`  |
| 2276   | No file              | `ba83a8605a3c`  |
| 2269   | No file              | `ba83a8605a3c`  |
| 2259   | No file              | `ba83a8605a3c`  |
| 2250   | No file              | `ba83a8605a3c`  |
| 2243   | No file              | `ba83a8605a3c`  |
| 2235   | No file              | `ba83a8605a3c`  |
| 2229   | No file              | `ba83a8605a3c`  |
| 2224   | No file              | `ba83a8605a3c`  |
| 2218   | No file              | `ba83a8605a3c`  |
| 2215   | No file              | `ba83a8605a3c`  |
| 2207   | No file              | `ba83a8605a3c`  |
| 2203   | No file              | `ba83a8605a3c`  |
| 2196   | No file              | `ba83a8605a3c`  |
| 2192   | No file              | `ba83a8605a3c`  |
| 2189   | No file              | `ba83a8605a3c`  |
| 2183   | No file              | `ba83a8605a3c`  |
| 2179   | No file              | `ba83a8605a3c`  |
| 2171   | No file              | `ba83a8605a3c`  |
| 2163   | No file              | `ba83a8605a3c`  |
| 2156   | No file              | `ba83a8605a3c`  |
| 2151   | No file              | `ba83a8605a3c`  |
| 2147   | No file              | `ba83a8605a3c`  |
| 2142   | No file              | `ba83a8605a3c`  |
| 2138   | No file              | `ba83a8605a3c`  |
| 2134   | No file              | `ba83a8605a3c`  |
| 2130   | No file              | `ba83a8605a3c`  |
| 2122   | No file              | `ba83a8605a3c`  |
| 2107   | No file              | `ba83a8605a3c`  |
| 2098   | No file              | `ba83a8605a3c`  |
| 2089   | No file              | `ba83a8605a3c`  |
| 2081   | No file              | `ba83a8605a3c`  |
| 2073   | No file              | `ba83a8605a3c`  |
| 2067   | No file              | `ba83a8605a3c`  |
| 2063   | No file              | `ba83a8605a3c`  |
| 2059   | No file              | `ba83a8605a3c`  |
| 2052   | No file              | `ba83a8605a3c`  |
| 2044   | No file              | `ba83a8605a3c`  |
| 2039   | No file              | `ba83a8605a3c`  |
| 2032   | No file              | `ba83a8605a3c`  |
| 2025   | No file              | `ba83a8605a3c`  |
| 2011   | No file              | `ba83a8605a3c`  |
| 2005   | No file              | `ba83a8605a3c`  |
| 2000   | No file              | `ba83a8605a3c`  |
| 1996   | No file              | `ba83a8605a3c`  |
| 1991   | No file              | `ba83a8605a3c`  |
| 1985   | No file              | `ba83a8605a3c`  |
| 1980   | No file              | `ba83a8605a3c`  |
| 1969   | No file              | `ba83a8605a3c`  |
| 1964   | No file              | `ba83a8605a3c`  |
| 1958   | No file              | `ba83a8605a3c`  |
| 1950   | No file              | `ba83a8605a3c`  |
| 1945   | No file              | `ba83a8605a3c`  |
| 1937   | No file              | `ba83a8605a3c`  |
| 1933   | No file              | `ba83a8605a3c`  |
| 1927   | No file              | `ba83a8605a3c`  |
| 1921   | No file              | `ba83a8605a3c`  |
| 1914   | No file              | `ba83a8605a3c`  |
| 1908   | No file              | `ba83a8605a3c`  |
| 1897   | No file              | `ba83a8605a3c`  |
| 1892   | No file              | `ba83a8605a3c`  |
| 1886   | No file              | `ba83a8605a3c`  |
| 1881   | No file              | `ba83a8605a3c`  |
| 1871   | No file              | `ba83a8605a3c`  |
| 1866   | No file              | `ba83a8605a3c`  |
| 1862   | No file              | `ba83a8605a3c`  |
| 1854   | No file              | `ba83a8605a3c`  |
| 1846   | No file              | `ba83a8605a3c`  |
| 1838   | No file              | `ba83a8605a3c`  |
| 1832   | No file              | `ba83a8605a3c`  |
| 1826   | No file              | `ba83a8605a3c`  |
| 1822   | No file              | `ba83a8605a3c`  |
| 1818   | No file              | `ba83a8605a3c`  |
| 1804   | No file              | `ba83a8605a3c`  |
| 1794   | No file              | `ba83a8605a3c`  |
| 1790   | No file              | `ba83a8605a3c`  |
| 1784   | No file              | `ba83a8605a3c`  |
| 1774   | No file              | `ba83a8605a3c`  |
| 1771   | No file              | `ba83a8605a3c`  |
| 1762   | No file              | `ba83a8605a3c`  |
| 1759   | No file              | `ba83a8605a3c`  |
| 1754   | No file              | `ba83a8605a3c`  |
| 1749   | No file              | `ba83a8605a3c`  |
| 1743   | No file              | `ba83a8605a3c`  |
| 1737   | No file              | `ba83a8605a3c`  |
| 1731   | No file              | `ba83a8605a3c`  |
| 1725   | No file              | `ba83a8605a3c`  |
| 1717   | No file              | `ba83a8605a3c`  |
| 1710   | No file              | `ba83a8605a3c`  |
| 1704   | No file              | `ba83a8605a3c`  |
| 1698   | No file              | `ba83a8605a3c`  |
| 1690   | No file              | `ba83a8605a3c`  |
| 1685   | No file              | `ba83a8605a3c`  |
| 1680   | No file              | `ba83a8605a3c`  |
| 1674   | No file              | `ba83a8605a3c`  |
| 1668   | No file              | `ba83a8605a3c`  |
| 1659   | No file              | `ba83a8605a3c`  |
| 1649   | No file              | `ba83a8605a3c`  |
| 1642   | No file              | `ba83a8605a3c`  |
| 1636   | No file              | `ba83a8605a3c`  |
| 1628   | No file              | `ba83a8605a3c`  |
| 1622   | No file              | `ba83a8605a3c`  |
| 1614   | No file              | `ba83a8605a3c`  |
| 1608   | No file              | `ba83a8605a3c`  |
| 1602   | No file              | `ba83a8605a3c`  |
| 1598   | No file              | `ba83a8605a3c`  |
| 1594   | No file              | `ba83a8605a3c`  |
| 1590   | No file              | `ba83a8605a3c`  |
| 1587   | No file              | `ba83a8605a3c`  |
| 1584   | No file              | `ba83a8605a3c`  |
| 1579   | No file              | `ba83a8605a3c`  |
| 1572   | No file              | `ba83a8605a3c`  |
| 1565   | No file              | `ba83a8605a3c`  |
| 1559   | No file              | `ba83a8605a3c`  |
| 1554   | No file              | `ba83a8605a3c`  |
| 1547   | No file              | `ba83a8605a3c`  |
| 1537   | No file              | `ba83a8605a3c`  |
| 1529   | No file              | `ba83a8605a3c`  |
| 1524   | No file              | `ba83a8605a3c`  |
| 1519   | No file              | `ba83a8605a3c`  |
| 1509   | No file              | `ba83a8605a3c`  |
| 1506   | No file              | `ba83a8605a3c`  |
| 1504   | No file              | `ba83a8605a3c`  |
| 1500   | No file              | `ba83a8605a3c`  |
| 1493   | No file              | `ba83a8605a3c`  |
| 1489   | No file              | `ba83a8605a3c`  |
| 1485   | No file              | `ba83a8605a3c`  |
| 1481   | No file              | `ba83a8605a3c`  |
| 1474   | No file              | `ba83a8605a3c`  |
| 1466   | No file              | `ba83a8605a3c`  |
| 1462   | No file              | `ba83a8605a3c`  |
| 1459   | No file              | `ba83a8605a3c`  |
| 1453   | No file              | `ba83a8605a3c`  |
| 1450   | No file              | `ba83a8605a3c`  |
| 1445   | No file              | `ba83a8605a3c`  |
| 1439   | No file              | `ba83a8605a3c`  |
| 1433   | No file              | `ba83a8605a3c`  |
| 1430   | No file              | `ba83a8605a3c`  |
| 1426   | No file              | `ba83a8605a3c`  |
| 1421   | No file              | `ba83a8605a3c`  |
| 1417   | No file              | `ba83a8605a3c`  |
| 1416   | No file              | `ba83a8605a3c`  |
| 1409   | No file              | `ba83a8605a3c`  |
| 1405   | No file              | `ba83a8605a3c`  |
| 1401   | No file              | `ba83a8605a3c`  |
| 1396   | No file              | `ba83a8605a3c`  |
| 1391   | No file              | `ba83a8605a3c`  |
| 1390   | No file              | `ba83a8605a3c`  |
| 1386   | No file              | `ba83a8605a3c`  |
| 1381   | No file              | `ba83a8605a3c`  |
| 1379   | No file              | `ba83a8605a3c`  |
| 1372   | No file              | `ba83a8605a3c`  |
| 1366   | No file              | `ba83a8605a3c`  |
| 1364   | No file              | `ba83a8605a3c`  |
| 1363   | No file              | `ba83a8605a3c`  |
| 1360   | No file              | `ba83a8605a3c`  |
| 1358   | No file              | `ba83a8605a3c`  |
| 1355   | No file              | `ba83a8605a3c`  |
| 1351   | No file              | `ba83a8605a3c`  |
| 1348   | No file              | `ba83a8605a3c`  |
| 1346   | No file              | `ba83a8605a3c`  |
| 1341   | No file              | `ba83a8605a3c`  |
| 1340   | No file              | `ba83a8605a3c`  |
| 1338   | No file              | `ba83a8605a3c`  |
| 1335   | No file              | `ba83a8605a3c`  |
| 1333   | No file              | `ba83a8605a3c`  |
| 1329   | No file              | `ba83a8605a3c`  |
| 1327   | No file              | `ba83a8605a3c`  |
| 1324   | No file              | `ba83a8605a3c`  |
| 1321   | No file              | `ba83a8605a3c`  |
| 1319   | No file              | `ba83a8605a3c`  |
| 1318   | No file              | `ba83a8605a3c`  |
| 1316   | No file              | `ba83a8605a3c`  |
| 1313   | No file              | `ba83a8605a3c`  |
| 1311   | No file              | `ba83a8605a3c`  |
| 1309   | No file              | `ba83a8605a3c`  |
| 1304   | No file              | `ba83a8605a3c`  |
| 1292   | No file              | `ba83a8605a3c`  |
| 1286   | No file              | `ba83a8605a3c`  |
| 1280   | No file              | `ba83a8605a3c`  |
| 1276   | No file              | `ba83a8605a3c`  |
| 1267   | No file              | `ba83a8605a3c`  |
| 1261   | No file              | `ba83a8605a3c`  |
| 1256   | No file              | `ba83a8605a3c`  |
| 1250   | No file              | `ba83a8605a3c`  |
| 1246   | No file              | `ba83a8605a3c`  |
| 1239   | No file              | `ba83a8605a3c`  |
| 1230   | No file              | `ba83a8605a3c`  |
| 1226   | No file              | `ba83a8605a3c`  |
| 1220   | No file              | `ba83a8605a3c`  |
| 1217   | No file              | `ba83a8605a3c`  |
| 1211   | No file              | `ba83a8605a3c`  |
| 1210   | No file              | `ba83a8605a3c`  |
| 1208   | No file              | `ba83a8605a3c`  |
| 1203   | No file              | `ba83a8605a3c`  |
| 1197   | No file              | `ba83a8605a3c`  |
| 1194   | No file              | `ba83a8605a3c`  |
| 1192   | No file              | `ba83a8605a3c`  |
| 1187   | No file              | `ba83a8605a3c`  |
| 1183   | No file              | `ba83a8605a3c`  |
| 1177   | No file              | `ba83a8605a3c`  |
| 1173   | No file              | `ba83a8605a3c`  |
| 1167   | No file              | `ba83a8605a3c`  |
| 1164   | No file              | `ba83a8605a3c`  |
| 1156   | No file              | `ba83a8605a3c`  |
| 1149   | No file              | `ba83a8605a3c`  |
| 1144   | No file              | `ba83a8605a3c`  |
| 1137   | No file              | `ba83a8605a3c`  |
| 1132   | No file              | `ba83a8605a3c`  |
| 1127   | No file              | `ba83a8605a3c`  |
| 1122   | No file              | `ba83a8605a3c`  |
| 1118   | No file              | `ba83a8605a3c`  |
| 1114   | No file              | `ba83a8605a3c`  |
| 1109   | No file              | `ba83a8605a3c`  |
| 1102   | No file              | `ba83a8605a3c`  |
| 1096   | No file              | `ba83a8605a3c`  |
| 1088   | No file              | `ba83a8605a3c`  |
| 1081   | No file              | `ba83a8605a3c`  |
| 1076   | No file              | `ba83a8605a3c`  |
| 1069   | No file              | `ba83a8605a3c`  |
| 1064   | No file              | `ba83a8605a3c`  |
| 1058   | No file              | `ba83a8605a3c`  |
| 1051   | No file              | `ba83a8605a3c`  |
| 1044   | No file              | `ba83a8605a3c`  |
| 1036   | No file              | `ba83a8605a3c`  |
| 1026   | No file              | `ba83a8605a3c`  |
| 1016   | No file              | `ba83a8605a3c`  |
| 1009   | No file              | `ba83a8605a3c`  |
| 1005   | No file              | `ba83a8605a3c`  |
| 1000   | No file              | `ba83a8605a3c`  |
| 998    | No file              | `ba83a8605a3c`  |
| 990    | No file              | `ba83a8605a3c`  |
| 979    | No file              | `ba83a8605a3c`  |
| 972    | No file              | `ba83a8605a3c`  |
| 963    | No file              | `ba83a8605a3c`  |
| 955    | No file              | `ba83a8605a3c`  |
| 946    | No file              | `ba83a8605a3c`  |
| 938    | No file              | `ba83a8605a3c`  |
| 927    | No file              | `ba83a8605a3c`  |
| 911    | No file              | `ba83a8605a3c`  |
| 904    | No file              | `ba83a8605a3c`  |
| 899    | No file              | `ba83a8605a3c`  |
| 894    | No file              | `ba83a8605a3c`  |
| 885    | No file              | `ba83a8605a3c`  |
| 879    | No file              | `ba83a8605a3c`  |
| 872    | No file              | `ba83a8605a3c`  |
| 864    | No file              | `ba83a8605a3c`  |
| 855    | No file              | `ba83a8605a3c`  |
| 853    | No file              | `ba83a8605a3c`  |
| 845    | No file              | `ba83a8605a3c`  |
| 837    | No file              | `ba83a8605a3c`  |
| 829    | No file              | `ba83a8605a3c`  |
| 822    | No file              | `ba83a8605a3c`  |
| 814    | No file              | `ba83a8605a3c`  |
| 805    | No file              | `ba83a8605a3c`  |
| 794    | No file              | `ba83a8605a3c`  |
| 787    | No file              | `ba83a8605a3c`  |
| 780    | No file              | `ba83a8605a3c`  |
| 771    | No file              | `ba83a8605a3c`  |
| 760    | No file              | `ba83a8605a3c`  |
| 748    | No file              | `ba83a8605a3c`  |
| 741    | No file              | `ba83a8605a3c`  |
| 736    | No file              | `ba83a8605a3c`  |
| 731    | No file              | `ba83a8605a3c`  |
| 723    | No file              | `ba83a8605a3c`  |
| 711    | No file              | `ba83a8605a3c`  |
| 707    | No file              | `ba83a8605a3c`  |
| 697    | No file              | `ba83a8605a3c`  |
| 689    | No file              | `ba83a8605a3c`  |
| 683    | No file              | `ba83a8605a3c`  |
| 678    | No file              | `ba83a8605a3c`  |
| 670    | No file              | `ba83a8605a3c`  |
| 661    | No file              | `ba83a8605a3c`  |
| 656    | No file              | `ba83a8605a3c`  |
| 652    | No file              | `ba83a8605a3c`  |
| 643    | No file              | `ba83a8605a3c`  |
| 637    | No file              | `ba83a8605a3c`  |
| 630    | No file              | `ba83a8605a3c`  |
| 627    | No file              | `ba83a8605a3c`  |
| 621    | No file              | `ba83a8605a3c`  |
| 617    | No file              | `ba83a8605a3c`  |
| 615    | No file              | `ba83a8605a3c`  |
| 606    | No file              | `ba83a8605a3c`  |
| 599    | No file              | `ba83a8605a3c`  |
| 592    | No file              | `ba83a8605a3c`  |
| 586    | No file              | `ba83a8605a3c`  |
| 577    | No file              | `ba83a8605a3c`  |
| 569    | No file              | `ba83a8605a3c`  |
| 561    | No file              | `ba83a8605a3c`  |
| 554    | No file              | `ba83a8605a3c`  |
| 542    | No file              | `ba83a8605a3c`  |
| 532    | No file              | `ba83a8605a3c`  |
| 531    | No file              | `ba83a8605a3c`  |
| 526    | No file              | `ba83a8605a3c`  |
| 521    | No file              | `ba83a8605a3c`  |
| 517    | No file              | `ba83a8605a3c`  |
| 510    | No file              | `ba83a8605a3c`  |
| 508    | No file              | `ba83a8605a3c`  |
| 504    | No file              | `ba83a8605a3c`  |
| 497    | No file              | `ba83a8605a3c`  |
| 491    | No file              | `ba83a8605a3c`  |
| 485    | No file              | `ba83a8605a3c`  |
| 478    | No file              | `ba83a8605a3c`  |
| 472    | No file              | `ba83a8605a3c`  |
| 466    | No file              | `ba83a8605a3c`  |
| 457    | No file              | `ba83a8605a3c`  |
| 452    | No file              | `ba83a8605a3c`  |
| 449    | No file              | `ba83a8605a3c`  |
| 435    | No file              | `ba83a8605a3c`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                  |
| --------------------- | -------- | ----------------------------------------------------- |
| `languagedata_en.loc` | Optional | Region names, LOC type 17, for the `region_keys` cell |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 14 bytes + region keys)

| Offset             | Type                  | Field            | Notes |
| ------------------ | --------------------- | ---------------- | ----- |
| `+0x00`            | u32                   | map_color        | Region map colour as `0x00rrggbb`, unique per row. See Map Colours |
| `+0x04`            | u32                   | map_color_dup    | Equals `map_color` on every row. See Field Names |
| `+0x08`            | u32                   | region_key_count | Number of `region_keys`; `0` or `1` on every client checked |
| `+0x0C`            | u16[region_key_count] | region_keys      | `regioninfo.bss` region keys, LOC type 17 names; each an island. See Map Colours |
| `region_keys+0x00` | u16                   | area_number      | Cell value of `worldmapoceansiegeregionforconquest.bss` for this area; `0` to `28` on client 3482, unique per row. See Area Number |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Map Colours

Client 3482, in file order: `map_color` read as `rrggbb`, the island,
its territory in `regioninfo.bss` and the area number. The `.rid`
position is the colour's place in `oceansiegemap.bmp.rid`.

| `map_color` | `region_keys`        | Territory | `area_number` | Position in `.rid` |
| ----------- | -------------------- | --------- | ------------- | ------------------ |
| `dd0b0b`    | 365 Balvege Island   | Balenos   | 7             | 10                 |
| `100d10`    | none                 |           | 0             | 1                  |
| `59d1c9`    | 394 Louruve Island   | Balenos   | 4             | 13                 |
| `739bd7`    | none                 |           | 1             | not listed         |
| `0f735f`    | 373 Invernen Island  | Balenos   | 2             | 4                  |
| `9bb642`    | 392 Narvo Island     | Balenos   | 3             | 2                  |
| `f6f340`    | 393 Marka Island     | Balenos   | 5             | 12                 |
| `f06432`    | 407 Theonil Island   | Calpheon  | 26            | 25                 |
| `1334b9`    | 366 Angie Island     | Balenos   | 6             | 14                 |
| `617ac3`    | 364 Marlene Island   | Balenos   | 8             | 7                  |
| `eea342`    | 367 Duch Island      | Balenos   | 9             | 21                 |
| `61c3a9`    | 368 Eveto Island     | Balenos   | 10            | 19                 |
| `c3b061`    | 371 Mariveno Island  | Balenos   | 11            | 18                 |
| `ef4ccb`    | 369 Luivano Island   | Balenos   | 12            | 22                 |
| `71c361`    | 377 Baremi Island    | Balenos   | 13            | 5                  |
| `a661c3`    | 378 Weita Island     | Balenos   | 14            | 11                 |
| `96c83c`    | 403 Albresser Island | Calpheon  | 20            | 20                 |
| `42ee7e`    | 379 Paratama Island  | Balenos   | 15            | 15                 |
| `3c3834`    | 388 Al-Naha Island   | Balenos   | 16            | 3                  |
| `aa321e`    | 566 Arita Island     | Calpheon  | 17            | 6                  |
| `fabe64`    | 564 Padix Island     | Calpheon  | 18            | 8                  |
| `1ec80a`    | 400 Oben Island      | Calpheon  | 21            | 17                 |
| `fafa64`    | 565 Teste Island     | Calpheon  | 19            | 9                  |
| `50fac8`    | 398 Daton Island     | Calpheon  | 22            | 16                 |
| `0aaaf0`    | 396 Randis Island    | Calpheon  | 23            | 26                 |
| `0a32f0`    | 405 Ginburrey Island | Calpheon  | 24            | 24                 |
| `c80af0`    | 409 Baeza Island     | Calpheon  | 25            | 27                 |
| `f00aaa`    | 406 Rameda Island    | Calpheon  | 27            | 23                 |
| `e62850`    | 410 Teyamal Island   | Calpheon  | 28            | 28                 |

## Field Names

The file has the row shape of [`siegeinfo.bss`](siegeinfo_bss.md), where the
colour is there twice because the file stores a map: first the key, then the
record, and the record starts with the same colour. The top byte is `0` on
every row.

The Blue Battlefield is newer than client 1784: the file is not in its
archives and no sheet of the version 1784 server datasheets has `Ocean` and
`Siege` in its name. `map_color` follows
[`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md), Field Names: on
client 3482 `oceansiegemap.bmp.rid` lists 28 colours, and all 28 are
`map_color` values of this file, `10 0D 10` first. `region_keys` are
`regioninfo.bss` keys: all 27 are islands (region type Hunting, node war day
Friday), 15 in Balenos and 12 in Calpheon, the two territories of
`CppEnums.OceanSiegeTerritoryName` in `global_define_cpp_enum.luac` (client
3482). `area_number` is named from the grid that stores it; see Area Number.

## Area Number

`area_number` is the value the Blue Battlefield grid
[`worldmapoceansiegeregionforconquest.bss`](worldmapgrid_bss.md) stores
in every cell of the area (`255` outside the areas), so the grid joins
each cell to its row here. On client 3482 each island was looked up at
its `mapdata_realexplore2.bwp` waypoint's cell: the 15 Balenos islands
(`2` to `16`) read their row's `area_number`, and the 12 Calpheon islands
(`17` to `28`) read `255`, as the grid holds no number above `16`. Every
grid value other than `255` is the `area_number` of a row. The numbers
follow neither file order (`7, 0, 4, 1, 2, ...`) nor `.rid` order. The
client 3482 Lua walks the ocean siege territories with
`ToClient_GetOceanSiegeTerritoryByIndex(groupIdx, territory_idx)` and
reads no area number.

## Notes

- Clients 3002 and 3251 hold 17 rows (288 bytes): the `100d10` and
  `739bd7` rows and the 15 Balenos islands, each with the same values as on
  client 3482. Client 3482 adds the 12 Calpheon island rows.
- The `100d10` row, first in every region map palette, has no region and
  `area_number` `0`, as the shared `10 0D 10` row of the other
  map colour tables has `0`. The `739bd7` row has no region either and is
  the one colour the `.rid` does not list.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the shared layout table in
  `_bss/pabr_values/oceansiege_tables.py`: `map_color` as `rrggbb`, the
  region keys with their names and `area_number`. The world map grid
  handler (`_bss/worldmapgrid/kinds.py`) reads this file to name the
  islands of each `worldmapoceansiegeregionforconquest.bss` cell value.

## Open Questions

### Calpheon Islands Outside the Grid

On client 3482 the 12 Calpheon island rows have an `area_number` (`17`
to `28`), but no cell of `worldmapoceansiegeregionforconquest.bss` holds
one, and their waypoints read `255`. Whether a later client adds them to
the grid, or the map draws them from another source, is open.
