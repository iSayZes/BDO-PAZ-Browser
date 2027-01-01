# `hardcorechannelinfo.bss` Format

## Purpose

The colours of the Hardcore channel's region map, one 9-byte row each: the
colour, a copy of it, and a u8 from `0` to `4`. The 15 colours on client
3474 are the 15 that `ui_texture/minimap/area/hardcorechannelmap.bmp.rid`
lists for the map bitmap of the same name, so each row ties one area of that
map to a value. The rows have the shape of
[`edaniaregioninfo.bss`](edaniaregioninfo_bss.md),
[`rosewarinfo.bss`](rosewarinfo_bss.md) and
[`snowboardcourseinfo.bss`](snowboardcourseinfo_bss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------- | ----- | ------- | --------- |
| 1      | 2834 and later | `hardcorechannelinfo.bss` | 155   | 15 Row  | 9         |

| Layout | File                      | Known         | Unknown     |
| ------ | ------------------------- | ------------- | ----------- |
| 1      | `hardcorechannelinfo.bss` | 140 B (90.3%) | 15 B (9.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `eee21d2e58b7`  |
| 3561   | Layout 1 | `eee21d2e58b7`  |
| 3537   | Layout 1 | `eee21d2e58b7`  |
| 3483   | Layout 1 | `eee21d2e58b7`  |
| 3482   | Layout 1 | `eee21d2e58b7`  |
| 3474   | Layout 1 | `eee21d2e58b7`  |
| 3473   | Layout 1 | `eee21d2e58b7`  |
| 3464   | Layout 1 | `eee21d2e58b7`  |
| 3458   | Layout 1 | `eee21d2e58b7`  |
| 3454   | Layout 1 | `eee21d2e58b7`  |
| 3444   | Layout 1 | `eee21d2e58b7`  |
| 3435   | Layout 1 | `eee21d2e58b7`  |
| 3426   | Layout 1 | `eee21d2e58b7`  |
| 3418   | Layout 1 | `eee21d2e58b7`  |
| 3412   | Layout 1 | `eee21d2e58b7`  |
| 3402   | Layout 1 | `eee21d2e58b7`  |
| 3396   | Layout 1 | `eee21d2e58b7`  |
| 3387   | Layout 1 | `eee21d2e58b7`  |
| 3381   | Layout 1 | `eee21d2e58b7`  |
| 3373   | Layout 1 | `eee21d2e58b7`  |
| 3364   | Layout 1 | `eee21d2e58b7`  |
| 3356   | Layout 1 | `eee21d2e58b7`  |
| 3349   | Layout 1 | `eee21d2e58b7`  |
| 3342   | Layout 1 | `eee21d2e58b7`  |
| 3335   | Layout 1 | `eee21d2e58b7`  |
| 3326   | Layout 1 | `eee21d2e58b7`  |
| 3321   | Layout 1 | `eee21d2e58b7`  |
| 3314   | Layout 1 | `eee21d2e58b7`  |
| 3303   | Layout 1 | `eee21d2e58b7`  |
| 3302   | Layout 1 | `eee21d2e58b7`  |
| 3293   | Layout 1 | `eee21d2e58b7`  |
| 3283   | Layout 1 | `eee21d2e58b7`  |
| 3275   | Layout 1 | `eee21d2e58b7`  |
| 3267   | Layout 1 | `eee21d2e58b7`  |
| 3258   | Layout 1 | `eee21d2e58b7`  |
| 3251   | Layout 1 | `eee21d2e58b7`  |
| 3242   | Layout 1 | `eee21d2e58b7`  |
| 3235   | Layout 1 | `eee21d2e58b7`  |
| 3229   | Layout 1 | `eee21d2e58b7`  |
| 3212   | Layout 1 | `eee21d2e58b7`  |
| 3203   | Layout 1 | `eee21d2e58b7`  |
| 3193   | Layout 1 | `eee21d2e58b7`  |
| 3186   | Layout 1 | `eee21d2e58b7`  |
| 3177   | Layout 1 | `eee21d2e58b7`  |
| 3169   | Layout 1 | `eee21d2e58b7`  |
| 3158   | Layout 1 | `eee21d2e58b7`  |
| 3151   | Layout 1 | `eee21d2e58b7`  |
| 3144   | Layout 1 | `eee21d2e58b7`  |
| 3133   | Layout 1 | `eee21d2e58b7`  |
| 3125   | Layout 1 | `eee21d2e58b7`  |
| 3118   | Layout 1 | `eee21d2e58b7`  |
| 3111   | Layout 1 | `eee21d2e58b7`  |
| 3103   | Layout 1 | `eee21d2e58b7`  |
| 3095   | Layout 1 | `eee21d2e58b7`  |
| 3086   | Layout 1 | `eee21d2e58b7`  |
| 3072   | Layout 1 | `eee21d2e58b7`  |
| 3062   | Layout 1 | `eee21d2e58b7`  |
| 3052   | Layout 1 | `eee21d2e58b7`  |
| 3045   | Layout 1 | `eee21d2e58b7`  |
| 3037   | Layout 1 | `eee21d2e58b7`  |
| 3030   | Layout 1 | `eee21d2e58b7`  |
| 3021   | Layout 1 | `eee21d2e58b7`  |
| 3012   | Layout 1 | `eee21d2e58b7`  |
| 3002   | Layout 1 | `eee21d2e58b7`  |
| 2995   | Layout 1 | `eee21d2e58b7`  |
| 2987   | Layout 1 | `eee21d2e58b7`  |
| 2978   | Layout 1 | `eee21d2e58b7`  |
| 2970   | Layout 1 | `eee21d2e58b7`  |
| 2959   | Layout 1 | `eee21d2e58b7`  |
| 2951   | Layout 1 | `eee21d2e58b7`  |
| 2942   | Layout 1 | `eee21d2e58b7`  |
| 2935   | Layout 1 | `eee21d2e58b7`  |
| 2932   | Layout 1 | `eee21d2e58b7`  |
| 2923   | Layout 1 | `eee21d2e58b7`  |
| 2919   | Layout 1 | `eee21d2e58b7`  |
| 2907   | Layout 1 | `eee21d2e58b7`  |
| 2900   | Layout 1 | `eee21d2e58b7`  |
| 2891   | Layout 1 | `eee21d2e58b7`  |
| 2882   | Layout 1 | `eee21d2e58b7`  |
| 2872   | Layout 1 | `eee21d2e58b7`  |
| 2863   | Layout 1 | `eee21d2e58b7`  |
| 2855   | Layout 1 | `eee21d2e58b7`  |
| 2849   | Layout 1 | `eee21d2e58b7`  |
| 2844   | Layout 1 | `eee21d2e58b7`  |
| 2834   | Layout 1 | `eee21d2e58b7`  |
| 2825   | No file  | `eee21d2e58b7`  |
| 2819   | No file  | `eee21d2e58b7`  |
| 2811   | No file  | `eee21d2e58b7`  |
| 2803   | No file  | `eee21d2e58b7`  |
| 2794   | No file  | `eee21d2e58b7`  |
| 2783   | No file  | `eee21d2e58b7`  |
| 2774   | No file  | `eee21d2e58b7`  |
| 2765   | No file  | `eee21d2e58b7`  |
| 2756   | No file  | `eee21d2e58b7`  |
| 2750   | No file  | `eee21d2e58b7`  |
| 2743   | No file  | `eee21d2e58b7`  |
| 2736   | No file  | `eee21d2e58b7`  |
| 2726   | No file  | `eee21d2e58b7`  |
| 2717   | No file  | `eee21d2e58b7`  |
| 2709   | No file  | `eee21d2e58b7`  |
| 2703   | No file  | `eee21d2e58b7`  |
| 2695   | No file  | `eee21d2e58b7`  |
| 2684   | No file  | `eee21d2e58b7`  |
| 2672   | No file  | `eee21d2e58b7`  |
| 2665   | No file  | `eee21d2e58b7`  |
| 2657   | No file  | `eee21d2e58b7`  |
| 2649   | No file  | `eee21d2e58b7`  |
| 2644   | No file  | `eee21d2e58b7`  |
| 2637   | No file  | `eee21d2e58b7`  |
| 2629   | No file  | `eee21d2e58b7`  |
| 2619   | No file  | `eee21d2e58b7`  |
| 2612   | No file  | `eee21d2e58b7`  |
| 2606   | No file  | `eee21d2e58b7`  |
| 2602   | No file  | `eee21d2e58b7`  |
| 2601   | No file  | `eee21d2e58b7`  |
| 2592   | No file  | `eee21d2e58b7`  |
| 2583   | No file  | `eee21d2e58b7`  |
| 2575   | No file  | `eee21d2e58b7`  |
| 2567   | No file  | `eee21d2e58b7`  |
| 2560   | No file  | `eee21d2e58b7`  |
| 2553   | No file  | `eee21d2e58b7`  |
| 2545   | No file  | `eee21d2e58b7`  |
| 2538   | No file  | `eee21d2e58b7`  |
| 2529   | No file  | `eee21d2e58b7`  |
| 2519   | No file  | `eee21d2e58b7`  |
| 2513   | No file  | `eee21d2e58b7`  |
| 2510   | No file  | `eee21d2e58b7`  |
| 2507   | No file  | `eee21d2e58b7`  |
| 2503   | No file  | `eee21d2e58b7`  |
| 2498   | No file  | `eee21d2e58b7`  |
| 2492   | No file  | `eee21d2e58b7`  |
| 2487   | No file  | `eee21d2e58b7`  |
| 2480   | No file  | `eee21d2e58b7`  |
| 2474   | No file  | `eee21d2e58b7`  |
| 2468   | No file  | `eee21d2e58b7`  |
| 2460   | No file  | `eee21d2e58b7`  |
| 2453   | No file  | `eee21d2e58b7`  |
| 2444   | No file  | `eee21d2e58b7`  |
| 2438   | No file  | `eee21d2e58b7`  |
| 2434   | No file  | `eee21d2e58b7`  |
| 2429   | No file  | `eee21d2e58b7`  |
| 2421   | No file  | `eee21d2e58b7`  |
| 2414   | No file  | `eee21d2e58b7`  |
| 2407   | No file  | `eee21d2e58b7`  |
| 2401   | No file  | `eee21d2e58b7`  |
| 2397   | No file  | `eee21d2e58b7`  |
| 2393   | No file  | `eee21d2e58b7`  |
| 2384   | No file  | `eee21d2e58b7`  |
| 2378   | No file  | `eee21d2e58b7`  |
| 2372   | No file  | `eee21d2e58b7`  |
| 2358   | No file  | `eee21d2e58b7`  |
| 2352   | No file  | `eee21d2e58b7`  |
| 2347   | No file  | `eee21d2e58b7`  |
| 2343   | No file  | `eee21d2e58b7`  |
| 2335   | No file  | `eee21d2e58b7`  |
| 2327   | No file  | `eee21d2e58b7`  |
| 2324   | No file  | `eee21d2e58b7`  |
| 2319   | No file  | `eee21d2e58b7`  |
| 2313   | No file  | `eee21d2e58b7`  |
| 2308   | No file  | `eee21d2e58b7`  |
| 2302   | No file  | `eee21d2e58b7`  |
| 2295   | No file  | `eee21d2e58b7`  |
| 2290   | No file  | `eee21d2e58b7`  |
| 2284   | No file  | `eee21d2e58b7`  |
| 2276   | No file  | `eee21d2e58b7`  |
| 2269   | No file  | `eee21d2e58b7`  |
| 2259   | No file  | `eee21d2e58b7`  |
| 2250   | No file  | `eee21d2e58b7`  |
| 2243   | No file  | `eee21d2e58b7`  |
| 2235   | No file  | `eee21d2e58b7`  |
| 2229   | No file  | `eee21d2e58b7`  |
| 2224   | No file  | `eee21d2e58b7`  |
| 2218   | No file  | `eee21d2e58b7`  |
| 2215   | No file  | `eee21d2e58b7`  |
| 2207   | No file  | `eee21d2e58b7`  |
| 2203   | No file  | `eee21d2e58b7`  |
| 2196   | No file  | `eee21d2e58b7`  |
| 2192   | No file  | `eee21d2e58b7`  |
| 2189   | No file  | `eee21d2e58b7`  |
| 2183   | No file  | `eee21d2e58b7`  |
| 2179   | No file  | `eee21d2e58b7`  |
| 2171   | No file  | `eee21d2e58b7`  |
| 2163   | No file  | `eee21d2e58b7`  |
| 2156   | No file  | `eee21d2e58b7`  |
| 2151   | No file  | `eee21d2e58b7`  |
| 2147   | No file  | `eee21d2e58b7`  |
| 2142   | No file  | `eee21d2e58b7`  |
| 2138   | No file  | `eee21d2e58b7`  |
| 2134   | No file  | `eee21d2e58b7`  |
| 2130   | No file  | `eee21d2e58b7`  |
| 2122   | No file  | `eee21d2e58b7`  |
| 2107   | No file  | `eee21d2e58b7`  |
| 2098   | No file  | `eee21d2e58b7`  |
| 2089   | No file  | `eee21d2e58b7`  |
| 2081   | No file  | `eee21d2e58b7`  |
| 2073   | No file  | `eee21d2e58b7`  |
| 2067   | No file  | `eee21d2e58b7`  |
| 2063   | No file  | `eee21d2e58b7`  |
| 2059   | No file  | `eee21d2e58b7`  |
| 2052   | No file  | `eee21d2e58b7`  |
| 2044   | No file  | `eee21d2e58b7`  |
| 2039   | No file  | `eee21d2e58b7`  |
| 2032   | No file  | `eee21d2e58b7`  |
| 2025   | No file  | `eee21d2e58b7`  |
| 2011   | No file  | `eee21d2e58b7`  |
| 2005   | No file  | `eee21d2e58b7`  |
| 2000   | No file  | `eee21d2e58b7`  |
| 1996   | No file  | `eee21d2e58b7`  |
| 1991   | No file  | `eee21d2e58b7`  |
| 1985   | No file  | `eee21d2e58b7`  |
| 1980   | No file  | `eee21d2e58b7`  |
| 1969   | No file  | `eee21d2e58b7`  |
| 1964   | No file  | `eee21d2e58b7`  |
| 1958   | No file  | `eee21d2e58b7`  |
| 1950   | No file  | `eee21d2e58b7`  |
| 1945   | No file  | `eee21d2e58b7`  |
| 1937   | No file  | `eee21d2e58b7`  |
| 1933   | No file  | `eee21d2e58b7`  |
| 1927   | No file  | `eee21d2e58b7`  |
| 1921   | No file  | `eee21d2e58b7`  |
| 1914   | No file  | `eee21d2e58b7`  |
| 1908   | No file  | `eee21d2e58b7`  |
| 1897   | No file  | `eee21d2e58b7`  |
| 1892   | No file  | `eee21d2e58b7`  |
| 1886   | No file  | `eee21d2e58b7`  |
| 1881   | No file  | `eee21d2e58b7`  |
| 1871   | No file  | `eee21d2e58b7`  |
| 1866   | No file  | `eee21d2e58b7`  |
| 1862   | No file  | `eee21d2e58b7`  |
| 1854   | No file  | `eee21d2e58b7`  |
| 1846   | No file  | `eee21d2e58b7`  |
| 1838   | No file  | `eee21d2e58b7`  |
| 1832   | No file  | `eee21d2e58b7`  |
| 1826   | No file  | `eee21d2e58b7`  |
| 1822   | No file  | `eee21d2e58b7`  |
| 1818   | No file  | `eee21d2e58b7`  |
| 1804   | No file  | `eee21d2e58b7`  |
| 1794   | No file  | `eee21d2e58b7`  |
| 1790   | No file  | `eee21d2e58b7`  |
| 1784   | No file  | `eee21d2e58b7`  |
| 1774   | No file  | `eee21d2e58b7`  |
| 1771   | No file  | `eee21d2e58b7`  |
| 1762   | No file  | `eee21d2e58b7`  |
| 1759   | No file  | `eee21d2e58b7`  |
| 1754   | No file  | `eee21d2e58b7`  |
| 1749   | No file  | `eee21d2e58b7`  |
| 1743   | No file  | `eee21d2e58b7`  |
| 1737   | No file  | `eee21d2e58b7`  |
| 1731   | No file  | `eee21d2e58b7`  |
| 1725   | No file  | `eee21d2e58b7`  |
| 1717   | No file  | `eee21d2e58b7`  |
| 1710   | No file  | `eee21d2e58b7`  |
| 1704   | No file  | `eee21d2e58b7`  |
| 1698   | No file  | `eee21d2e58b7`  |
| 1690   | No file  | `eee21d2e58b7`  |
| 1685   | No file  | `eee21d2e58b7`  |
| 1680   | No file  | `eee21d2e58b7`  |
| 1674   | No file  | `eee21d2e58b7`  |
| 1668   | No file  | `eee21d2e58b7`  |
| 1659   | No file  | `eee21d2e58b7`  |
| 1649   | No file  | `eee21d2e58b7`  |
| 1642   | No file  | `eee21d2e58b7`  |
| 1636   | No file  | `eee21d2e58b7`  |
| 1628   | No file  | `eee21d2e58b7`  |
| 1622   | No file  | `eee21d2e58b7`  |
| 1614   | No file  | `eee21d2e58b7`  |
| 1608   | No file  | `eee21d2e58b7`  |
| 1602   | No file  | `eee21d2e58b7`  |
| 1598   | No file  | `eee21d2e58b7`  |
| 1594   | No file  | `eee21d2e58b7`  |
| 1590   | No file  | `eee21d2e58b7`  |
| 1587   | No file  | `eee21d2e58b7`  |
| 1584   | No file  | `eee21d2e58b7`  |
| 1579   | No file  | `eee21d2e58b7`  |
| 1572   | No file  | `eee21d2e58b7`  |
| 1565   | No file  | `eee21d2e58b7`  |
| 1559   | No file  | `eee21d2e58b7`  |
| 1554   | No file  | `eee21d2e58b7`  |
| 1547   | No file  | `eee21d2e58b7`  |
| 1537   | No file  | `eee21d2e58b7`  |
| 1529   | No file  | `eee21d2e58b7`  |
| 1524   | No file  | `eee21d2e58b7`  |
| 1519   | No file  | `eee21d2e58b7`  |
| 1509   | No file  | `eee21d2e58b7`  |
| 1506   | No file  | `eee21d2e58b7`  |
| 1504   | No file  | `eee21d2e58b7`  |
| 1500   | No file  | `eee21d2e58b7`  |
| 1493   | No file  | `eee21d2e58b7`  |
| 1489   | No file  | `eee21d2e58b7`  |
| 1485   | No file  | `eee21d2e58b7`  |
| 1481   | No file  | `eee21d2e58b7`  |
| 1474   | No file  | `eee21d2e58b7`  |
| 1466   | No file  | `eee21d2e58b7`  |
| 1462   | No file  | `eee21d2e58b7`  |
| 1459   | No file  | `eee21d2e58b7`  |
| 1453   | No file  | `eee21d2e58b7`  |
| 1450   | No file  | `eee21d2e58b7`  |
| 1445   | No file  | `eee21d2e58b7`  |
| 1439   | No file  | `eee21d2e58b7`  |
| 1433   | No file  | `eee21d2e58b7`  |
| 1430   | No file  | `eee21d2e58b7`  |
| 1426   | No file  | `eee21d2e58b7`  |
| 1421   | No file  | `eee21d2e58b7`  |
| 1417   | No file  | `eee21d2e58b7`  |
| 1416   | No file  | `eee21d2e58b7`  |
| 1409   | No file  | `eee21d2e58b7`  |
| 1405   | No file  | `eee21d2e58b7`  |
| 1401   | No file  | `eee21d2e58b7`  |
| 1396   | No file  | `eee21d2e58b7`  |
| 1391   | No file  | `eee21d2e58b7`  |
| 1390   | No file  | `eee21d2e58b7`  |
| 1386   | No file  | `eee21d2e58b7`  |
| 1381   | No file  | `eee21d2e58b7`  |
| 1379   | No file  | `eee21d2e58b7`  |
| 1372   | No file  | `eee21d2e58b7`  |
| 1366   | No file  | `eee21d2e58b7`  |
| 1364   | No file  | `eee21d2e58b7`  |
| 1363   | No file  | `eee21d2e58b7`  |
| 1360   | No file  | `eee21d2e58b7`  |
| 1358   | No file  | `eee21d2e58b7`  |
| 1355   | No file  | `eee21d2e58b7`  |
| 1351   | No file  | `eee21d2e58b7`  |
| 1348   | No file  | `eee21d2e58b7`  |
| 1346   | No file  | `eee21d2e58b7`  |
| 1341   | No file  | `eee21d2e58b7`  |
| 1340   | No file  | `eee21d2e58b7`  |
| 1338   | No file  | `eee21d2e58b7`  |
| 1335   | No file  | `eee21d2e58b7`  |
| 1333   | No file  | `eee21d2e58b7`  |
| 1329   | No file  | `eee21d2e58b7`  |
| 1327   | No file  | `eee21d2e58b7`  |
| 1324   | No file  | `eee21d2e58b7`  |
| 1321   | No file  | `eee21d2e58b7`  |
| 1319   | No file  | `eee21d2e58b7`  |
| 1318   | No file  | `eee21d2e58b7`  |
| 1316   | No file  | `eee21d2e58b7`  |
| 1313   | No file  | `eee21d2e58b7`  |
| 1311   | No file  | `eee21d2e58b7`  |
| 1309   | No file  | `eee21d2e58b7`  |
| 1304   | No file  | `eee21d2e58b7`  |
| 1292   | No file  | `eee21d2e58b7`  |
| 1286   | No file  | `eee21d2e58b7`  |
| 1280   | No file  | `eee21d2e58b7`  |
| 1276   | No file  | `eee21d2e58b7`  |
| 1267   | No file  | `eee21d2e58b7`  |
| 1261   | No file  | `eee21d2e58b7`  |
| 1256   | No file  | `eee21d2e58b7`  |
| 1250   | No file  | `eee21d2e58b7`  |
| 1246   | No file  | `eee21d2e58b7`  |
| 1239   | No file  | `eee21d2e58b7`  |
| 1230   | No file  | `eee21d2e58b7`  |
| 1226   | No file  | `eee21d2e58b7`  |
| 1220   | No file  | `eee21d2e58b7`  |
| 1217   | No file  | `eee21d2e58b7`  |
| 1211   | No file  | `eee21d2e58b7`  |
| 1210   | No file  | `eee21d2e58b7`  |
| 1208   | No file  | `eee21d2e58b7`  |
| 1203   | No file  | `eee21d2e58b7`  |
| 1197   | No file  | `eee21d2e58b7`  |
| 1194   | No file  | `eee21d2e58b7`  |
| 1192   | No file  | `eee21d2e58b7`  |
| 1187   | No file  | `eee21d2e58b7`  |
| 1183   | No file  | `eee21d2e58b7`  |
| 1177   | No file  | `eee21d2e58b7`  |
| 1173   | No file  | `eee21d2e58b7`  |
| 1167   | No file  | `eee21d2e58b7`  |
| 1164   | No file  | `eee21d2e58b7`  |
| 1156   | No file  | `eee21d2e58b7`  |
| 1149   | No file  | `eee21d2e58b7`  |
| 1144   | No file  | `eee21d2e58b7`  |
| 1137   | No file  | `eee21d2e58b7`  |
| 1132   | No file  | `eee21d2e58b7`  |
| 1127   | No file  | `eee21d2e58b7`  |
| 1122   | No file  | `eee21d2e58b7`  |
| 1118   | No file  | `eee21d2e58b7`  |
| 1114   | No file  | `eee21d2e58b7`  |
| 1109   | No file  | `eee21d2e58b7`  |
| 1102   | No file  | `eee21d2e58b7`  |
| 1096   | No file  | `eee21d2e58b7`  |
| 1088   | No file  | `eee21d2e58b7`  |
| 1081   | No file  | `eee21d2e58b7`  |
| 1076   | No file  | `eee21d2e58b7`  |
| 1069   | No file  | `eee21d2e58b7`  |
| 1064   | No file  | `eee21d2e58b7`  |
| 1058   | No file  | `eee21d2e58b7`  |
| 1051   | No file  | `eee21d2e58b7`  |
| 1044   | No file  | `eee21d2e58b7`  |
| 1036   | No file  | `eee21d2e58b7`  |
| 1026   | No file  | `eee21d2e58b7`  |
| 1016   | No file  | `eee21d2e58b7`  |
| 1009   | No file  | `eee21d2e58b7`  |
| 1005   | No file  | `eee21d2e58b7`  |
| 1000   | No file  | `eee21d2e58b7`  |
| 998    | No file  | `eee21d2e58b7`  |
| 990    | No file  | `eee21d2e58b7`  |
| 979    | No file  | `eee21d2e58b7`  |
| 972    | No file  | `eee21d2e58b7`  |
| 963    | No file  | `eee21d2e58b7`  |
| 955    | No file  | `eee21d2e58b7`  |
| 946    | No file  | `eee21d2e58b7`  |
| 938    | No file  | `eee21d2e58b7`  |
| 927    | No file  | `eee21d2e58b7`  |
| 911    | No file  | `eee21d2e58b7`  |
| 904    | No file  | `eee21d2e58b7`  |
| 899    | No file  | `eee21d2e58b7`  |
| 894    | No file  | `eee21d2e58b7`  |
| 885    | No file  | `eee21d2e58b7`  |
| 879    | No file  | `eee21d2e58b7`  |
| 872    | No file  | `eee21d2e58b7`  |
| 864    | No file  | `eee21d2e58b7`  |
| 855    | No file  | `eee21d2e58b7`  |
| 853    | No file  | `eee21d2e58b7`  |
| 845    | No file  | `eee21d2e58b7`  |
| 837    | No file  | `eee21d2e58b7`  |
| 829    | No file  | `eee21d2e58b7`  |
| 822    | No file  | `eee21d2e58b7`  |
| 814    | No file  | `eee21d2e58b7`  |
| 805    | No file  | `eee21d2e58b7`  |
| 794    | No file  | `eee21d2e58b7`  |
| 787    | No file  | `eee21d2e58b7`  |
| 780    | No file  | `eee21d2e58b7`  |
| 771    | No file  | `eee21d2e58b7`  |
| 760    | No file  | `eee21d2e58b7`  |
| 748    | No file  | `eee21d2e58b7`  |
| 741    | No file  | `eee21d2e58b7`  |
| 736    | No file  | `eee21d2e58b7`  |
| 731    | No file  | `eee21d2e58b7`  |
| 723    | No file  | `eee21d2e58b7`  |
| 711    | No file  | `eee21d2e58b7`  |
| 707    | No file  | `eee21d2e58b7`  |
| 697    | No file  | `eee21d2e58b7`  |
| 689    | No file  | `eee21d2e58b7`  |
| 683    | No file  | `eee21d2e58b7`  |
| 678    | No file  | `eee21d2e58b7`  |
| 670    | No file  | `eee21d2e58b7`  |
| 661    | No file  | `eee21d2e58b7`  |
| 656    | No file  | `eee21d2e58b7`  |
| 652    | No file  | `eee21d2e58b7`  |
| 643    | No file  | `eee21d2e58b7`  |
| 637    | No file  | `eee21d2e58b7`  |
| 630    | No file  | `eee21d2e58b7`  |
| 627    | No file  | `eee21d2e58b7`  |
| 621    | No file  | `eee21d2e58b7`  |
| 617    | No file  | `eee21d2e58b7`  |
| 615    | No file  | `eee21d2e58b7`  |
| 606    | No file  | `eee21d2e58b7`  |
| 599    | No file  | `eee21d2e58b7`  |
| 592    | No file  | `eee21d2e58b7`  |
| 586    | No file  | `eee21d2e58b7`  |
| 577    | No file  | `eee21d2e58b7`  |
| 569    | No file  | `eee21d2e58b7`  |
| 561    | No file  | `eee21d2e58b7`  |
| 554    | No file  | `eee21d2e58b7`  |
| 542    | No file  | `eee21d2e58b7`  |
| 532    | No file  | `eee21d2e58b7`  |
| 531    | No file  | `eee21d2e58b7`  |
| 526    | No file  | `eee21d2e58b7`  |
| 521    | No file  | `eee21d2e58b7`  |
| 517    | No file  | `eee21d2e58b7`  |
| 510    | No file  | `eee21d2e58b7`  |
| 508    | No file  | `eee21d2e58b7`  |
| 504    | No file  | `eee21d2e58b7`  |
| 497    | No file  | `eee21d2e58b7`  |
| 491    | No file  | `eee21d2e58b7`  |
| 485    | No file  | `eee21d2e58b7`  |
| 478    | No file  | `eee21d2e58b7`  |
| 472    | No file  | `eee21d2e58b7`  |
| 466    | No file  | `eee21d2e58b7`  |
| 457    | No file  | `eee21d2e58b7`  |
| 452    | No file  | `eee21d2e58b7`  |
| 449    | No file  | `eee21d2e58b7`  |
| 435    | No file  | `eee21d2e58b7`  |

<!-- versions:end -->

## Companion Files

None.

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

### Row (9 bytes)

| Offset  | Type | Field         | Notes                                                              |
| ------- | ---- | ------------- | ------------------------------------------------------------------ |
| `+0x00` | u32  | map_color     | Region map colour as `0x00rrggbb`, unique per row. See Map Colours |
| `+0x04` | u32  | map_color_dup | Equals `map_color` on every row. See Field Names                   |
| `+0x08` | u8   | unknown_08    | `0` to `4`; several rows share a value. See Open Questions         |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Map Colours

`map_color` read as `rrggbb`, with `unknown_08`, in file order (client
3474). The `.rid` order is the order of the region map's palette file.

| `map_color` | `unknown_08` | Position in `hardcorechannelmap.bmp.rid` |
| ----------- | ------------ | ---------------------------------------- |
| `ff14ff`    | `3`          | 4                                        |
| `14ff14`    | `3`          | 9                                        |
| `ffff14`    | `3`          | 12                                       |
| `14ffff`    | `3`          | 13                                       |
| `c800ff`    | `4`          | 11                                       |
| `6414ff`    | `3`          | 6                                        |
| `1464ff`    | `3`          | 10                                       |
| `c80000`    | `4`          | 8                                        |
| `c8c800`    | `4`          | 5                                        |
| `00c8ff`    | `4`          | 14                                       |
| `000096`    | `4`          | 3                                        |
| `009696`    | `4`          | 7                                        |
| `6464ff`    | `2`          | 15                                       |
| `181be8`    | `1`          | 2                                        |
| `100d10`    | `0`          | 1                                        |

## Field Names

The Hardcore channel is newer than client 1784: no sheet of the version 1784
server datasheets and no string of the decompiled version 1784 server code has
`HardCore` in the name. `map_color` follows the region map files. The client
has one `<name>map.bmp.bkd` and `<name>map.bmp.rid` pair per region map in
`ui_texture/minimap/area/`, and each of these [`.rid`](../other/mapcolor_rid.md) files is a PABR file holding a u32
count and that many 4-byte colours (the 3 colour bytes and a zero byte, in
this file's byte order). On client 3474 four `.rid` files list exactly the
colours of the four 9-byte-row tables:

| Map file                 | Colours | Table                                                                                         |
| ------------------------ | ------- | --------------------------------------------------------------------------------------------- |
| `hardcorechannelmap.bmp` | 15      | `hardcorechannelinfo.bss`                                                                     |
| `edaniaregionmap.bmp`    | 11      | [`edaniaregioninfo.bss`](edaniaregioninfo_bss.md)                                             |
| `elfwar_siegemap.bmp`    | 2       | [`rosewarinfo.bss`](rosewarinfo_bss.md) (the Rose War is `ElfWar` in the client's file names) |
| `snowboardcoursemap.bmp` | 2       | [`snowboardcourseinfo.bss`](snowboardcourseinfo_bss.md)                                       |

Every `.rid` lists `10 0D 10` first. This file, `rosewarinfo.bss` and
`snowboardcourseinfo.bss` give it the u8 `0`, `edaniaregioninfo.bss` the
`_Count` value `10` ("no Edania region").

The file has the row shape of [`siegeinfo.bss`](siegeinfo_bss.md), where the
colour is there twice because the file stores a map: first the key, then the
record, and the record starts with the same colour. The top byte is `0` on
every row.

## Notes

- The file is byte-identical on clients 3002, 3251 and 3474; clients 1784
  and 2519 do not ship it.
- The `rosewarinfo.bss` row `E8 1B 18` with `1` and the shared `10 0D 10`
  row with `0` are the last two rows here as well.
- Only `000096` equals a `regioninfo.bss` `color`, that of region 264
  (Epheria Valley).
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/hardcore_tables.py`:
  `map_color` as `rrggbb`.

## Open Questions

### The Value of Each Colour

What `unknown_08` stands for. The client Lua of client 3474 checks the
player's area with `ToClient_HardCoreSelfplayerRegionCheck(__eHardCoreChannelRegionSafe)`
(`ui_widget_skillcommand.luac`), so the value may be an
`__eHardCoreChannelRegion*` area type, but `Safe` is the only member the Lua
names and none of the values. Five rows hold `3`, seven `4`, one each `0`,
`1` and `2`.
