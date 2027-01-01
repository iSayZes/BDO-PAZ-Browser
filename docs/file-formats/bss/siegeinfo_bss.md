# `siegeinfo.bss` Format

## Purpose

The areas of the Conquest War (siege) region map, one row per colour of
`ui_texture/minimap/area/siegemap.bmp`: the colour, a copy of it, whether
the area is a siege area and the territory it belongs to. Client 3482 has
six rows: one per territory from Balenos to Valencia and the `c8c8c8`
row with no territory. The rows open like the 9-byte rows of
[`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md) and its siblings,
with a u8 and a u16 territory key in place of their last u8.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File            | Bytes | Records | Row bytes |
| ------ | -------------- | --------------- | ----- | ------- | --------- |
| 3      | 1749 and later | `siegeinfo.bss` | 86    | 6 Row   | 11        |
| 2      | 805 to 1743    | `siegeinfo.bss` | 74    | 6 Row   | 9         |
| 1      | 435 to 794     | `siegeinfo.bss` | 58    | 6 Row   | 9         |

| Layout | File            | Known         | Unknown    |
| ------ | --------------- | ------------- | ---------- |
| 3      | `siegeinfo.bss` | 86 B (100.0%) | 0 B (0.0%) |
| 2      | `siegeinfo.bss` | 74 B (100.0%) | 0 B (0.0%) |
| 1      | `siegeinfo.bss` | 58 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `cbaf16dc793d`  |
| 3561   | Layout 3 | `cbaf16dc793d`  |
| 3537   | Layout 3 | `cbaf16dc793d`  |
| 3483   | Layout 3 | `cbaf16dc793d`  |
| 3482   | Layout 3 | `cbaf16dc793d`  |
| 3474   | Layout 3 | `cbaf16dc793d`  |
| 3473   | Layout 3 | `cbaf16dc793d`  |
| 3464   | Layout 3 | `cbaf16dc793d`  |
| 3458   | Layout 3 | `cbaf16dc793d`  |
| 3454   | Layout 3 | `cbaf16dc793d`  |
| 3444   | Layout 3 | `cbaf16dc793d`  |
| 3435   | Layout 3 | `cbaf16dc793d`  |
| 3426   | Layout 3 | `cbaf16dc793d`  |
| 3418   | Layout 3 | `cbaf16dc793d`  |
| 3412   | Layout 3 | `cbaf16dc793d`  |
| 3402   | Layout 3 | `cbaf16dc793d`  |
| 3396   | Layout 3 | `cbaf16dc793d`  |
| 3387   | Layout 3 | `cbaf16dc793d`  |
| 3381   | Layout 3 | `cbaf16dc793d`  |
| 3373   | Layout 3 | `cbaf16dc793d`  |
| 3364   | Layout 3 | `cbaf16dc793d`  |
| 3356   | Layout 3 | `cbaf16dc793d`  |
| 3349   | Layout 3 | `cbaf16dc793d`  |
| 3342   | Layout 3 | `cbaf16dc793d`  |
| 3335   | Layout 3 | `cbaf16dc793d`  |
| 3326   | Layout 3 | `cbaf16dc793d`  |
| 3321   | Layout 3 | `cbaf16dc793d`  |
| 3314   | Layout 3 | `cbaf16dc793d`  |
| 3303   | Layout 3 | `cbaf16dc793d`  |
| 3302   | Layout 3 | `cbaf16dc793d`  |
| 3293   | Layout 3 | `cbaf16dc793d`  |
| 3283   | Layout 3 | `cbaf16dc793d`  |
| 3275   | Layout 3 | `cbaf16dc793d`  |
| 3267   | Layout 3 | `cbaf16dc793d`  |
| 3258   | Layout 3 | `cbaf16dc793d`  |
| 3251   | Layout 3 | `cbaf16dc793d`  |
| 3242   | Layout 3 | `cbaf16dc793d`  |
| 3235   | Layout 3 | `cbaf16dc793d`  |
| 3229   | Layout 3 | `cbaf16dc793d`  |
| 3212   | Layout 3 | `cbaf16dc793d`  |
| 3203   | Layout 3 | `cbaf16dc793d`  |
| 3193   | Layout 3 | `cbaf16dc793d`  |
| 3186   | Layout 3 | `cbaf16dc793d`  |
| 3177   | Layout 3 | `cbaf16dc793d`  |
| 3169   | Layout 3 | `cbaf16dc793d`  |
| 3158   | Layout 3 | `cbaf16dc793d`  |
| 3151   | Layout 3 | `cbaf16dc793d`  |
| 3144   | Layout 3 | `cbaf16dc793d`  |
| 3133   | Layout 3 | `cbaf16dc793d`  |
| 3125   | Layout 3 | `cbaf16dc793d`  |
| 3118   | Layout 3 | `cbaf16dc793d`  |
| 3111   | Layout 3 | `cbaf16dc793d`  |
| 3103   | Layout 3 | `cbaf16dc793d`  |
| 3095   | Layout 3 | `cbaf16dc793d`  |
| 3086   | Layout 3 | `cbaf16dc793d`  |
| 3072   | Layout 3 | `cbaf16dc793d`  |
| 3062   | Layout 3 | `cbaf16dc793d`  |
| 3052   | Layout 3 | `cbaf16dc793d`  |
| 3045   | Layout 3 | `cbaf16dc793d`  |
| 3037   | Layout 3 | `cbaf16dc793d`  |
| 3030   | Layout 3 | `cbaf16dc793d`  |
| 3021   | Layout 3 | `cbaf16dc793d`  |
| 3012   | Layout 3 | `cbaf16dc793d`  |
| 3002   | Layout 3 | `cbaf16dc793d`  |
| 2995   | Layout 3 | `cbaf16dc793d`  |
| 2987   | Layout 3 | `cbaf16dc793d`  |
| 2978   | Layout 3 | `cbaf16dc793d`  |
| 2970   | Layout 3 | `cbaf16dc793d`  |
| 2959   | Layout 3 | `cbaf16dc793d`  |
| 2951   | Layout 3 | `cbaf16dc793d`  |
| 2942   | Layout 3 | `cbaf16dc793d`  |
| 2935   | Layout 3 | `cbaf16dc793d`  |
| 2932   | Layout 3 | `cbaf16dc793d`  |
| 2923   | Layout 3 | `cbaf16dc793d`  |
| 2919   | Layout 3 | `cbaf16dc793d`  |
| 2907   | Layout 3 | `cbaf16dc793d`  |
| 2900   | Layout 3 | `cbaf16dc793d`  |
| 2891   | Layout 3 | `cbaf16dc793d`  |
| 2882   | Layout 3 | `cbaf16dc793d`  |
| 2872   | Layout 3 | `cbaf16dc793d`  |
| 2863   | Layout 3 | `cbaf16dc793d`  |
| 2855   | Layout 3 | `cbaf16dc793d`  |
| 2849   | Layout 3 | `cbaf16dc793d`  |
| 2844   | Layout 3 | `cbaf16dc793d`  |
| 2834   | Layout 3 | `cbaf16dc793d`  |
| 2825   | Layout 3 | `cbaf16dc793d`  |
| 2819   | Layout 3 | `cbaf16dc793d`  |
| 2811   | Layout 3 | `cbaf16dc793d`  |
| 2803   | Layout 3 | `cbaf16dc793d`  |
| 2794   | Layout 3 | `cbaf16dc793d`  |
| 2783   | Layout 3 | `cbaf16dc793d`  |
| 2774   | Layout 3 | `cbaf16dc793d`  |
| 2765   | Layout 3 | `cbaf16dc793d`  |
| 2756   | Layout 3 | `cbaf16dc793d`  |
| 2750   | Layout 3 | `cbaf16dc793d`  |
| 2743   | Layout 3 | `cbaf16dc793d`  |
| 2736   | Layout 3 | `cbaf16dc793d`  |
| 2726   | Layout 3 | `cbaf16dc793d`  |
| 2717   | Layout 3 | `cbaf16dc793d`  |
| 2709   | Layout 3 | `cbaf16dc793d`  |
| 2703   | Layout 3 | `cbaf16dc793d`  |
| 2695   | Layout 3 | `cbaf16dc793d`  |
| 2684   | Layout 3 | `cbaf16dc793d`  |
| 2672   | Layout 3 | `cbaf16dc793d`  |
| 2665   | Layout 3 | `cbaf16dc793d`  |
| 2657   | Layout 3 | `cbaf16dc793d`  |
| 2649   | Layout 3 | `cbaf16dc793d`  |
| 2644   | Layout 3 | `cbaf16dc793d`  |
| 2637   | Layout 3 | `cbaf16dc793d`  |
| 2629   | Layout 3 | `cbaf16dc793d`  |
| 2619   | Layout 3 | `cbaf16dc793d`  |
| 2612   | Layout 3 | `cbaf16dc793d`  |
| 2606   | Layout 3 | `cbaf16dc793d`  |
| 2602   | Layout 3 | `cbaf16dc793d`  |
| 2601   | Layout 3 | `cbaf16dc793d`  |
| 2592   | Layout 3 | `cbaf16dc793d`  |
| 2583   | Layout 3 | `cbaf16dc793d`  |
| 2575   | Layout 3 | `cbaf16dc793d`  |
| 2567   | Layout 3 | `cbaf16dc793d`  |
| 2560   | Layout 3 | `cbaf16dc793d`  |
| 2553   | Layout 3 | `cbaf16dc793d`  |
| 2545   | Layout 3 | `cbaf16dc793d`  |
| 2538   | Layout 3 | `cbaf16dc793d`  |
| 2529   | Layout 3 | `cbaf16dc793d`  |
| 2519   | Layout 3 | `cbaf16dc793d`  |
| 2513   | Layout 3 | `cbaf16dc793d`  |
| 2510   | Layout 3 | `cbaf16dc793d`  |
| 2507   | Layout 3 | `cbaf16dc793d`  |
| 2503   | Layout 3 | `cbaf16dc793d`  |
| 2498   | Layout 3 | `cbaf16dc793d`  |
| 2492   | Layout 3 | `cbaf16dc793d`  |
| 2487   | Layout 3 | `cbaf16dc793d`  |
| 2480   | Layout 3 | `cbaf16dc793d`  |
| 2474   | Layout 3 | `cbaf16dc793d`  |
| 2468   | Layout 3 | `cbaf16dc793d`  |
| 2460   | Layout 3 | `cbaf16dc793d`  |
| 2453   | Layout 3 | `cbaf16dc793d`  |
| 2444   | Layout 3 | `cbaf16dc793d`  |
| 2438   | Layout 3 | `cbaf16dc793d`  |
| 2434   | Layout 3 | `cbaf16dc793d`  |
| 2429   | Layout 3 | `cbaf16dc793d`  |
| 2421   | Layout 3 | `cbaf16dc793d`  |
| 2414   | Layout 3 | `cbaf16dc793d`  |
| 2407   | Layout 3 | `cbaf16dc793d`  |
| 2401   | Layout 3 | `cbaf16dc793d`  |
| 2397   | Layout 3 | `cbaf16dc793d`  |
| 2393   | Layout 3 | `cbaf16dc793d`  |
| 2384   | Layout 3 | `cbaf16dc793d`  |
| 2378   | Layout 3 | `cbaf16dc793d`  |
| 2372   | Layout 3 | `cbaf16dc793d`  |
| 2358   | Layout 3 | `cbaf16dc793d`  |
| 2352   | Layout 3 | `cbaf16dc793d`  |
| 2347   | Layout 3 | `cbaf16dc793d`  |
| 2343   | Layout 3 | `cbaf16dc793d`  |
| 2335   | Layout 3 | `cbaf16dc793d`  |
| 2327   | Layout 3 | `cbaf16dc793d`  |
| 2324   | Layout 3 | `cbaf16dc793d`  |
| 2319   | Layout 3 | `cbaf16dc793d`  |
| 2313   | Layout 3 | `cbaf16dc793d`  |
| 2308   | Layout 3 | `cbaf16dc793d`  |
| 2302   | Layout 3 | `cbaf16dc793d`  |
| 2295   | Layout 3 | `cbaf16dc793d`  |
| 2290   | Layout 3 | `cbaf16dc793d`  |
| 2284   | Layout 3 | `cbaf16dc793d`  |
| 2276   | Layout 3 | `cbaf16dc793d`  |
| 2269   | Layout 3 | `cbaf16dc793d`  |
| 2259   | Layout 3 | `cbaf16dc793d`  |
| 2250   | Layout 3 | `cbaf16dc793d`  |
| 2243   | Layout 3 | `cbaf16dc793d`  |
| 2235   | Layout 3 | `cbaf16dc793d`  |
| 2229   | Layout 3 | `cbaf16dc793d`  |
| 2224   | Layout 3 | `cbaf16dc793d`  |
| 2218   | Layout 3 | `cbaf16dc793d`  |
| 2215   | Layout 3 | `cbaf16dc793d`  |
| 2207   | Layout 3 | `cbaf16dc793d`  |
| 2203   | Layout 3 | `cbaf16dc793d`  |
| 2196   | Layout 3 | `cbaf16dc793d`  |
| 2192   | Layout 3 | `cbaf16dc793d`  |
| 2189   | Layout 3 | `cbaf16dc793d`  |
| 2183   | Layout 3 | `cbaf16dc793d`  |
| 2179   | Layout 3 | `cbaf16dc793d`  |
| 2171   | Layout 3 | `cbaf16dc793d`  |
| 2163   | Layout 3 | `cbaf16dc793d`  |
| 2156   | Layout 3 | `cbaf16dc793d`  |
| 2151   | Layout 3 | `cbaf16dc793d`  |
| 2147   | Layout 3 | `cbaf16dc793d`  |
| 2142   | Layout 3 | `cbaf16dc793d`  |
| 2138   | Layout 3 | `cbaf16dc793d`  |
| 2134   | Layout 3 | `cbaf16dc793d`  |
| 2130   | Layout 3 | `cbaf16dc793d`  |
| 2122   | Layout 3 | `cbaf16dc793d`  |
| 2107   | Layout 3 | `cbaf16dc793d`  |
| 2098   | Layout 3 | `cbaf16dc793d`  |
| 2089   | Layout 3 | `cbaf16dc793d`  |
| 2081   | Layout 3 | `cbaf16dc793d`  |
| 2073   | Layout 3 | `cbaf16dc793d`  |
| 2067   | Layout 3 | `cbaf16dc793d`  |
| 2063   | Layout 3 | `cbaf16dc793d`  |
| 2059   | Layout 3 | `cbaf16dc793d`  |
| 2052   | Layout 3 | `cbaf16dc793d`  |
| 2044   | Layout 3 | `cbaf16dc793d`  |
| 2039   | Layout 3 | `cbaf16dc793d`  |
| 2032   | Layout 3 | `cbaf16dc793d`  |
| 2025   | Layout 3 | `cbaf16dc793d`  |
| 2011   | Layout 3 | `cbaf16dc793d`  |
| 2005   | Layout 3 | `cbaf16dc793d`  |
| 2000   | Layout 3 | `cbaf16dc793d`  |
| 1996   | Layout 3 | `cbaf16dc793d`  |
| 1991   | Layout 3 | `cbaf16dc793d`  |
| 1985   | Layout 3 | `cbaf16dc793d`  |
| 1980   | Layout 3 | `cbaf16dc793d`  |
| 1969   | Layout 3 | `cbaf16dc793d`  |
| 1964   | Layout 3 | `cbaf16dc793d`  |
| 1958   | Layout 3 | `cbaf16dc793d`  |
| 1950   | Layout 3 | `cbaf16dc793d`  |
| 1945   | Layout 3 | `cbaf16dc793d`  |
| 1937   | Layout 3 | `cbaf16dc793d`  |
| 1933   | Layout 3 | `cbaf16dc793d`  |
| 1927   | Layout 3 | `cbaf16dc793d`  |
| 1921   | Layout 3 | `cbaf16dc793d`  |
| 1914   | Layout 3 | `cbaf16dc793d`  |
| 1908   | Layout 3 | `cbaf16dc793d`  |
| 1897   | Layout 3 | `cbaf16dc793d`  |
| 1892   | Layout 3 | `cbaf16dc793d`  |
| 1886   | Layout 3 | `cbaf16dc793d`  |
| 1881   | Layout 3 | `cbaf16dc793d`  |
| 1871   | Layout 3 | `cbaf16dc793d`  |
| 1866   | Layout 3 | `cbaf16dc793d`  |
| 1862   | Layout 3 | `cbaf16dc793d`  |
| 1854   | Layout 3 | `cbaf16dc793d`  |
| 1846   | Layout 3 | `cbaf16dc793d`  |
| 1838   | Layout 3 | `cbaf16dc793d`  |
| 1832   | Layout 3 | `cbaf16dc793d`  |
| 1826   | Layout 3 | `cbaf16dc793d`  |
| 1822   | Layout 3 | `cbaf16dc793d`  |
| 1818   | Layout 3 | `cbaf16dc793d`  |
| 1804   | Layout 3 | `cbaf16dc793d`  |
| 1794   | Layout 3 | `cbaf16dc793d`  |
| 1790   | Layout 3 | `cbaf16dc793d`  |
| 1784   | Layout 3 | `cbaf16dc793d`  |
| 1774   | Layout 3 | `cbaf16dc793d`  |
| 1771   | Layout 3 | `cbaf16dc793d`  |
| 1762   | Layout 3 | `cbaf16dc793d`  |
| 1759   | Layout 3 | `cbaf16dc793d`  |
| 1754   | Layout 3 | `cbaf16dc793d`  |
| 1749   | Layout 3 | `cbaf16dc793d`  |
| 1743   | Layout 2 | `cbaf16dc793d`  |
| 1737   | Layout 2 | `cbaf16dc793d`  |
| 1731   | Layout 2 | `cbaf16dc793d`  |
| 1725   | Layout 2 | `cbaf16dc793d`  |
| 1717   | Layout 2 | `cbaf16dc793d`  |
| 1710   | Layout 2 | `cbaf16dc793d`  |
| 1704   | Layout 2 | `cbaf16dc793d`  |
| 1698   | Layout 2 | `cbaf16dc793d`  |
| 1690   | Layout 2 | `cbaf16dc793d`  |
| 1685   | Layout 2 | `cbaf16dc793d`  |
| 1680   | Layout 2 | `cbaf16dc793d`  |
| 1674   | Layout 2 | `cbaf16dc793d`  |
| 1668   | Layout 2 | `cbaf16dc793d`  |
| 1659   | Layout 2 | `cbaf16dc793d`  |
| 1649   | Layout 2 | `cbaf16dc793d`  |
| 1642   | Layout 2 | `cbaf16dc793d`  |
| 1636   | Layout 2 | `cbaf16dc793d`  |
| 1628   | Layout 2 | `cbaf16dc793d`  |
| 1622   | Layout 2 | `cbaf16dc793d`  |
| 1614   | Layout 2 | `cbaf16dc793d`  |
| 1608   | Layout 2 | `cbaf16dc793d`  |
| 1602   | Layout 2 | `cbaf16dc793d`  |
| 1598   | Layout 2 | `cbaf16dc793d`  |
| 1594   | Layout 2 | `cbaf16dc793d`  |
| 1590   | Layout 2 | `cbaf16dc793d`  |
| 1587   | Layout 2 | `cbaf16dc793d`  |
| 1584   | Layout 2 | `cbaf16dc793d`  |
| 1579   | Layout 2 | `cbaf16dc793d`  |
| 1572   | Layout 2 | `cbaf16dc793d`  |
| 1565   | Layout 2 | `cbaf16dc793d`  |
| 1559   | Layout 2 | `cbaf16dc793d`  |
| 1554   | Layout 2 | `cbaf16dc793d`  |
| 1547   | Layout 2 | `cbaf16dc793d`  |
| 1537   | Layout 2 | `cbaf16dc793d`  |
| 1529   | Layout 2 | `cbaf16dc793d`  |
| 1524   | Layout 2 | `cbaf16dc793d`  |
| 1519   | Layout 2 | `cbaf16dc793d`  |
| 1509   | Layout 2 | `cbaf16dc793d`  |
| 1506   | Layout 2 | `cbaf16dc793d`  |
| 1504   | Layout 2 | `cbaf16dc793d`  |
| 1500   | Layout 2 | `cbaf16dc793d`  |
| 1493   | Layout 2 | `cbaf16dc793d`  |
| 1489   | Layout 2 | `cbaf16dc793d`  |
| 1485   | Layout 2 | `cbaf16dc793d`  |
| 1481   | Layout 2 | `cbaf16dc793d`  |
| 1474   | Layout 2 | `cbaf16dc793d`  |
| 1466   | Layout 2 | `cbaf16dc793d`  |
| 1462   | Layout 2 | `cbaf16dc793d`  |
| 1459   | Layout 2 | `cbaf16dc793d`  |
| 1453   | Layout 2 | `cbaf16dc793d`  |
| 1450   | Layout 2 | `cbaf16dc793d`  |
| 1445   | Layout 2 | `cbaf16dc793d`  |
| 1439   | Layout 2 | `cbaf16dc793d`  |
| 1433   | Layout 2 | `cbaf16dc793d`  |
| 1430   | Layout 2 | `cbaf16dc793d`  |
| 1426   | Layout 2 | `cbaf16dc793d`  |
| 1421   | Layout 2 | `cbaf16dc793d`  |
| 1417   | Layout 2 | `cbaf16dc793d`  |
| 1416   | Layout 2 | `cbaf16dc793d`  |
| 1409   | Layout 2 | `cbaf16dc793d`  |
| 1405   | Layout 2 | `cbaf16dc793d`  |
| 1401   | Layout 2 | `cbaf16dc793d`  |
| 1396   | Layout 2 | `cbaf16dc793d`  |
| 1391   | Layout 2 | `cbaf16dc793d`  |
| 1390   | Layout 2 | `cbaf16dc793d`  |
| 1386   | Layout 2 | `cbaf16dc793d`  |
| 1381   | Layout 2 | `cbaf16dc793d`  |
| 1379   | Layout 2 | `cbaf16dc793d`  |
| 1372   | Layout 2 | `cbaf16dc793d`  |
| 1366   | Layout 2 | `cbaf16dc793d`  |
| 1364   | Layout 2 | `cbaf16dc793d`  |
| 1363   | Layout 2 | `cbaf16dc793d`  |
| 1360   | Layout 2 | `cbaf16dc793d`  |
| 1358   | Layout 2 | `cbaf16dc793d`  |
| 1355   | Layout 2 | `cbaf16dc793d`  |
| 1351   | Layout 2 | `cbaf16dc793d`  |
| 1348   | Layout 2 | `cbaf16dc793d`  |
| 1346   | Layout 2 | `cbaf16dc793d`  |
| 1341   | Layout 2 | `cbaf16dc793d`  |
| 1340   | Layout 2 | `cbaf16dc793d`  |
| 1338   | Layout 2 | `cbaf16dc793d`  |
| 1335   | Layout 2 | `cbaf16dc793d`  |
| 1333   | Layout 2 | `cbaf16dc793d`  |
| 1329   | Layout 2 | `cbaf16dc793d`  |
| 1327   | Layout 2 | `cbaf16dc793d`  |
| 1324   | Layout 2 | `cbaf16dc793d`  |
| 1321   | Layout 2 | `cbaf16dc793d`  |
| 1319   | Layout 2 | `cbaf16dc793d`  |
| 1318   | Layout 2 | `cbaf16dc793d`  |
| 1316   | Layout 2 | `cbaf16dc793d`  |
| 1313   | Layout 2 | `cbaf16dc793d`  |
| 1311   | Layout 2 | `cbaf16dc793d`  |
| 1309   | Layout 2 | `cbaf16dc793d`  |
| 1304   | Layout 2 | `cbaf16dc793d`  |
| 1292   | Layout 2 | `cbaf16dc793d`  |
| 1286   | Layout 2 | `cbaf16dc793d`  |
| 1280   | Layout 2 | `cbaf16dc793d`  |
| 1276   | Layout 2 | `cbaf16dc793d`  |
| 1267   | Layout 2 | `cbaf16dc793d`  |
| 1261   | Layout 2 | `cbaf16dc793d`  |
| 1256   | Layout 2 | `cbaf16dc793d`  |
| 1250   | Layout 2 | `cbaf16dc793d`  |
| 1246   | Layout 2 | `cbaf16dc793d`  |
| 1239   | Layout 2 | `cbaf16dc793d`  |
| 1230   | Layout 2 | `cbaf16dc793d`  |
| 1226   | Layout 2 | `cbaf16dc793d`  |
| 1220   | Layout 2 | `cbaf16dc793d`  |
| 1217   | Layout 2 | `cbaf16dc793d`  |
| 1211   | Layout 2 | `cbaf16dc793d`  |
| 1210   | Layout 2 | `cbaf16dc793d`  |
| 1208   | Layout 2 | `cbaf16dc793d`  |
| 1203   | Layout 2 | `cbaf16dc793d`  |
| 1197   | Layout 2 | `cbaf16dc793d`  |
| 1194   | Layout 2 | `cbaf16dc793d`  |
| 1192   | Layout 2 | `cbaf16dc793d`  |
| 1187   | Layout 2 | `cbaf16dc793d`  |
| 1183   | Layout 2 | `cbaf16dc793d`  |
| 1177   | Layout 2 | `cbaf16dc793d`  |
| 1173   | Layout 2 | `cbaf16dc793d`  |
| 1167   | Layout 2 | `cbaf16dc793d`  |
| 1164   | Layout 2 | `cbaf16dc793d`  |
| 1156   | Layout 2 | `cbaf16dc793d`  |
| 1149   | Layout 2 | `cbaf16dc793d`  |
| 1144   | Layout 2 | `cbaf16dc793d`  |
| 1137   | Layout 2 | `cbaf16dc793d`  |
| 1132   | Layout 2 | `cbaf16dc793d`  |
| 1127   | Layout 2 | `cbaf16dc793d`  |
| 1122   | Layout 2 | `cbaf16dc793d`  |
| 1118   | Layout 2 | `cbaf16dc793d`  |
| 1114   | Layout 2 | `cbaf16dc793d`  |
| 1109   | Layout 2 | `cbaf16dc793d`  |
| 1102   | Layout 2 | `cbaf16dc793d`  |
| 1096   | Layout 2 | `cbaf16dc793d`  |
| 1088   | Layout 2 | `cbaf16dc793d`  |
| 1081   | Layout 2 | `cbaf16dc793d`  |
| 1076   | Layout 2 | `cbaf16dc793d`  |
| 1069   | Layout 2 | `cbaf16dc793d`  |
| 1064   | Layout 2 | `cbaf16dc793d`  |
| 1058   | Layout 2 | `cbaf16dc793d`  |
| 1051   | Layout 2 | `cbaf16dc793d`  |
| 1044   | Layout 2 | `cbaf16dc793d`  |
| 1036   | Layout 2 | `cbaf16dc793d`  |
| 1026   | Layout 2 | `cbaf16dc793d`  |
| 1016   | Layout 2 | `cbaf16dc793d`  |
| 1009   | Layout 2 | `cbaf16dc793d`  |
| 1005   | Layout 2 | `cbaf16dc793d`  |
| 1000   | Layout 2 | `cbaf16dc793d`  |
| 998    | Layout 2 | `cbaf16dc793d`  |
| 990    | Layout 2 | `cbaf16dc793d`  |
| 979    | Layout 2 | `cbaf16dc793d`  |
| 972    | Layout 2 | `cbaf16dc793d`  |
| 963    | Layout 2 | `cbaf16dc793d`  |
| 955    | Layout 2 | `cbaf16dc793d`  |
| 946    | Layout 2 | `cbaf16dc793d`  |
| 938    | Layout 2 | `cbaf16dc793d`  |
| 927    | Layout 2 | `cbaf16dc793d`  |
| 911    | Layout 2 | `cbaf16dc793d`  |
| 904    | Layout 2 | `cbaf16dc793d`  |
| 899    | Layout 2 | `cbaf16dc793d`  |
| 894    | Layout 2 | `cbaf16dc793d`  |
| 885    | Layout 2 | `cbaf16dc793d`  |
| 879    | Layout 2 | `cbaf16dc793d`  |
| 872    | Layout 2 | `cbaf16dc793d`  |
| 864    | Layout 2 | `cbaf16dc793d`  |
| 855    | Layout 2 | `cbaf16dc793d`  |
| 853    | Layout 2 | `cbaf16dc793d`  |
| 845    | Layout 2 | `cbaf16dc793d`  |
| 837    | Layout 2 | `cbaf16dc793d`  |
| 829    | Layout 2 | `cbaf16dc793d`  |
| 822    | Layout 2 | `cbaf16dc793d`  |
| 814    | Layout 2 | `cbaf16dc793d`  |
| 805    | Layout 2 | `cbaf16dc793d`  |
| 794    | Layout 1 | `cbaf16dc793d`  |
| 787    | Layout 1 | `cbaf16dc793d`  |
| 780    | Layout 1 | `cbaf16dc793d`  |
| 771    | Layout 1 | `cbaf16dc793d`  |
| 760    | Layout 1 | `cbaf16dc793d`  |
| 748    | Layout 1 | `cbaf16dc793d`  |
| 741    | Layout 1 | `cbaf16dc793d`  |
| 736    | Layout 1 | `cbaf16dc793d`  |
| 731    | Layout 1 | `cbaf16dc793d`  |
| 723    | Layout 1 | `cbaf16dc793d`  |
| 711    | Layout 1 | `cbaf16dc793d`  |
| 707    | Layout 1 | `cbaf16dc793d`  |
| 697    | Layout 1 | `cbaf16dc793d`  |
| 689    | Layout 1 | `cbaf16dc793d`  |
| 683    | Layout 1 | `cbaf16dc793d`  |
| 678    | Layout 1 | `cbaf16dc793d`  |
| 670    | Layout 1 | `cbaf16dc793d`  |
| 661    | Layout 1 | `cbaf16dc793d`  |
| 656    | Layout 1 | `cbaf16dc793d`  |
| 652    | Layout 1 | `cbaf16dc793d`  |
| 643    | Layout 1 | `cbaf16dc793d`  |
| 637    | Layout 1 | `cbaf16dc793d`  |
| 630    | Layout 1 | `cbaf16dc793d`  |
| 627    | Layout 1 | `cbaf16dc793d`  |
| 621    | Layout 1 | `cbaf16dc793d`  |
| 617    | Layout 1 | `cbaf16dc793d`  |
| 615    | Layout 1 | `cbaf16dc793d`  |
| 606    | Layout 1 | `cbaf16dc793d`  |
| 599    | Layout 1 | `cbaf16dc793d`  |
| 592    | Layout 1 | `cbaf16dc793d`  |
| 586    | Layout 1 | `cbaf16dc793d`  |
| 577    | Layout 1 | `cbaf16dc793d`  |
| 569    | Layout 1 | `cbaf16dc793d`  |
| 561    | Layout 1 | `cbaf16dc793d`  |
| 554    | Layout 1 | `cbaf16dc793d`  |
| 542    | Layout 1 | `cbaf16dc793d`  |
| 532    | Layout 1 | `cbaf16dc793d`  |
| 531    | Layout 1 | `cbaf16dc793d`  |
| 526    | Layout 1 | `cbaf16dc793d`  |
| 521    | Layout 1 | `cbaf16dc793d`  |
| 517    | Layout 1 | `cbaf16dc793d`  |
| 510    | Layout 1 | `cbaf16dc793d`  |
| 508    | Layout 1 | `cbaf16dc793d`  |
| 504    | Layout 1 | `cbaf16dc793d`  |
| 497    | Layout 1 | `cbaf16dc793d`  |
| 491    | Layout 1 | `cbaf16dc793d`  |
| 485    | Layout 1 | `cbaf16dc793d`  |
| 478    | Layout 1 | `cbaf16dc793d`  |
| 472    | Layout 1 | `cbaf16dc793d`  |
| 466    | Layout 1 | `cbaf16dc793d`  |
| 457    | Layout 1 | `cbaf16dc793d`  |
| 452    | Layout 1 | `cbaf16dc793d`  |
| 449    | Layout 1 | `cbaf16dc793d`  |
| 435    | Layout 1 | `cbaf16dc793d`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                         |
| --------------------- | -------- | ---------------------------- |
| `languagedata_en.loc` | Optional | Territory names, LOC type 12 |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (11 bytes)

| Offset  | Type | Field         | Notes                                                               |
| ------- | ---- | ------------- | ------------------------------------------------------------------- |
| `+0x00` | u32  | map_color     | Region map colour as `0x00rrggbb`, unique per row. See Map Colours  |
| `+0x04` | u32  | map_color_dup | Equals `map_color` on every row. See Field Names                    |
| `+0x08` | u8   | is_siege      | `1` on the five territory rows, `0` on the `c8c8c8` row             |
| `+0x09` | i16  | territory_key | `territoryinfo.bss` key, LOC type 12 name; `-1` on the `c8c8c8` row |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 2

The row has no `territory_key`.

### Row (9 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u32  | map_color     |       |
| `+0x04` | u32  | map_color_dup |       |
| `+0x08` | u8   | is_siege      |       |

## Layout 1

The file has no PABR magic, string table or trailer. The rows are the Layout 2
rows.

### File Layout

| Offset  | Type           | Field     | Notes          |
| ------- | -------------- | --------- | -------------- |
| `+0x00` | u32            | row_count | Number of rows |
| `+0x04` | Row[row_count] | rows      | See Row        |

## Map Colours

Client 3482, in file order: `map_color` read as `rrggbb`. The `.rid`
position is the colour's place in `siegemap.bmp.rid`, which lists the six
colours in the same order as this file.

| `map_color` | `is_siege` | `territory_key` | Position in `.rid` |
| ----------- | ---------- | --------------- | ------------------ |
| `c8c8c8`    | 0          | -1              | 1                  |
| `323264`    | 1          | 4 Valencia      | 2                  |
| `643232`    | 1          | 3 Mediah        | 3                  |
| `0a0a64`    | 1          | 2 Calpheon      | 4                  |
| `0a640a`    | 1          | 1 Serendia      | 5                  |
| `640a0a`    | 1          | 0 Balenos       | 6                  |

## Field Names

The `Siege_Table` sheet of the version 1784 server datasheets has the
columns `R`, `G`, `B`, `IsSiege` and `TerritoryKey` and six rows. The file
is byte-identical on clients 1784 and 3482, and every sheet row matches one
file row by its colour (6 of 6): `R`, `G` and `B` are the three low bytes of
`map_color`, and `IsSiege` and `TerritoryKey` (`<null>` on the `200, 200,
200` row) are the last two fields. The sheet lists the rows in another order
(territory 0 first).

The colour is there twice because the file stores a map: first the key, then
the record, and the record starts with the same colour (checked in the game
code of client 1784). The
2016 `gc::SiegeInfo` starts with that colour, a 4-byte `pa::Color
_colorKey`, and holds `bool _canSiegeInstall`. It has no territory key yet.
The top byte is `0` on every row, as the client builds the number from the
sheet's `R`, `G` and `B`. `map_color` follows
[`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md), Field Names: on
client 3482 `siegemap.bmp.rid` lists exactly the six `map_color` values.

## Notes

- The file is byte-identical on clients 1784 and 3482. It has six rows on
  every client I read from 435 on.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the shared layout table in
  `_bss/pabr_values/siege_tables.py`: `map_color` as `rrggbb`, `is_siege`
  and the territory with its name.
