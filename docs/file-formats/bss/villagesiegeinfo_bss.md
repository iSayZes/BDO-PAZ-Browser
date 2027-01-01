# `villagesiegeinfo.bss` Format

## Purpose

The areas of the Node War (village siege) region map, one row per colour
of `ui_texture/minimap/area/villagesiegemap_2024.bmp`: the colour, a copy
of it, the node war region the area covers and the area number that the
[`worldmapsiegeregionforconquest.bss`](worldmapgrid_bss.md) grid stores
in its cells. Client 3482 has 41 rows: 36 node war nodes,
the four capitals and the `0d0d0d` row with no region. The rows have the
shape of the [`oceansiegeinfo.bss`](oceansiegeinfo_bss.md) rows.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records | Row bytes               |
| ------ | -------------- | ---------------------- | ----- | ------- | ----------------------- |
| 3      | 2978 and later | `villagesiegeinfo.bss` | 674   | 41 Row  | 14 to 16, 16 on average |
| 2      | 1276 to 2970   | `villagesiegeinfo.bss` | 1,820 | 59 Row  | 22 to 24, 24 on average |
| 1      | 805 to 1267    | `villagesiegeinfo.bss` | 1,537 | 33 Row  | 20 to 30, 28 on average |

| Layout | File                   | Known            | Unknown    |
| ------ | ---------------------- | ---------------- | ---------- |
| 3      | `villagesiegeinfo.bss` | 674 B (100.0%)   | 0 B (0.0%) |
| 2      | `villagesiegeinfo.bss` | 1,820 B (100.0%) | 0 B (0.0%) |
| 1      | `villagesiegeinfo.bss` | 1,537 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `dff409d07a68`  |
| 3561   | Layout 3             | `dff409d07a68`  |
| 3537   | Layout 3             | `dff409d07a68`  |
| 3483   | Layout 3             | `dff409d07a68`  |
| 3482   | Layout 3             | `dff409d07a68`  |
| 3474   | Layout 3             | `dff409d07a68`  |
| 3473   | Layout 3             | `dff409d07a68`  |
| 3464   | Layout 3             | `dff409d07a68`  |
| 3458   | Layout 3             | `dff409d07a68`  |
| 3454   | Layout 3             | `dff409d07a68`  |
| 3444   | Layout 3             | `dff409d07a68`  |
| 3435   | Layout 3             | `dff409d07a68`  |
| 3426   | Layout 3             | `dff409d07a68`  |
| 3418   | Layout 3             | `dff409d07a68`  |
| 3412   | Layout 3             | `dff409d07a68`  |
| 3402   | Layout 3             | `dff409d07a68`  |
| 3396   | Layout 3             | `dff409d07a68`  |
| 3387   | Layout 3             | `dff409d07a68`  |
| 3381   | Layout 3             | `dff409d07a68`  |
| 3373   | Layout 3             | `dff409d07a68`  |
| 3364   | Layout 3             | `dff409d07a68`  |
| 3356   | Layout 3             | `dff409d07a68`  |
| 3349   | Layout 3             | `dff409d07a68`  |
| 3342   | Layout 3             | `dff409d07a68`  |
| 3335   | Layout 3             | `dff409d07a68`  |
| 3326   | Layout 3             | `dff409d07a68`  |
| 3321   | Layout 3             | `dff409d07a68`  |
| 3314   | Layout 3             | `dff409d07a68`  |
| 3303   | Layout 3             | `dff409d07a68`  |
| 3302   | Layout 3             | `dff409d07a68`  |
| 3293   | Layout 3             | `dff409d07a68`  |
| 3283   | Layout 3             | `dff409d07a68`  |
| 3275   | Layout 3             | `dff409d07a68`  |
| 3267   | Layout 3             | `dff409d07a68`  |
| 3258   | Layout 3             | `dff409d07a68`  |
| 3251   | Layout 3             | `dff409d07a68`  |
| 3242   | Layout 3             | `dff409d07a68`  |
| 3235   | Layout 3             | `dff409d07a68`  |
| 3229   | Layout 3             | `dff409d07a68`  |
| 3212   | Layout 3             | `dff409d07a68`  |
| 3203   | Layout 3             | `dff409d07a68`  |
| 3193   | Layout 3             | `dff409d07a68`  |
| 3186   | Layout 3             | `dff409d07a68`  |
| 3177   | Layout 3             | `dff409d07a68`  |
| 3169   | Layout 3             | `dff409d07a68`  |
| 3158   | Layout 3             | `dff409d07a68`  |
| 3151   | Layout 3             | `dff409d07a68`  |
| 3144   | Layout 3             | `dff409d07a68`  |
| 3133   | Layout 3             | `dff409d07a68`  |
| 3125   | Layout 3             | `dff409d07a68`  |
| 3118   | Layout 3             | `dff409d07a68`  |
| 3111   | Layout 3             | `dff409d07a68`  |
| 3103   | Layout 3             | `dff409d07a68`  |
| 3095   | Layout 3             | `dff409d07a68`  |
| 3086   | Layout 3             | `dff409d07a68`  |
| 3072   | Layout 3             | `dff409d07a68`  |
| 3062   | Layout 3             | `dff409d07a68`  |
| 3052   | Layout 3             | `dff409d07a68`  |
| 3045   | Layout 3             | `dff409d07a68`  |
| 3037   | Layout 3             | `dff409d07a68`  |
| 3030   | Layout 3             | `dff409d07a68`  |
| 3021   | Layout 3             | `dff409d07a68`  |
| 3012   | Layout 3             | `dff409d07a68`  |
| 3002   | Layout 3             | `dff409d07a68`  |
| 2995   | Layout 3             | `dff409d07a68`  |
| 2987   | Layout 3             | `dff409d07a68`  |
| 2978   | Layout 3             | `dff409d07a68`  |
| 2970   | Layout 2             | `dff409d07a68`  |
| 2959   | Layout 2             | `dff409d07a68`  |
| 2951   | Layout 2             | `dff409d07a68`  |
| 2942   | Layout 2             | `dff409d07a68`  |
| 2935   | Layout 2             | `dff409d07a68`  |
| 2932   | Layout 2             | `dff409d07a68`  |
| 2923   | Layout 2             | `dff409d07a68`  |
| 2919   | Layout 2             | `dff409d07a68`  |
| 2907   | Layout 2             | `dff409d07a68`  |
| 2900   | Layout 2             | `dff409d07a68`  |
| 2891   | Layout 2             | `dff409d07a68`  |
| 2882   | Layout 2             | `dff409d07a68`  |
| 2872   | Layout 2             | `dff409d07a68`  |
| 2863   | Layout 2             | `dff409d07a68`  |
| 2855   | Layout 2             | `dff409d07a68`  |
| 2849   | Layout 2             | `dff409d07a68`  |
| 2844   | Layout 2             | `dff409d07a68`  |
| 2834   | Layout 2             | `dff409d07a68`  |
| 2825   | Layout 2             | `dff409d07a68`  |
| 2819   | Layout 2             | `dff409d07a68`  |
| 2811   | Layout 2             | `dff409d07a68`  |
| 2803   | Layout 2             | `dff409d07a68`  |
| 2794   | Layout 2             | `dff409d07a68`  |
| 2783   | Layout 2             | `dff409d07a68`  |
| 2774   | Layout 2             | `dff409d07a68`  |
| 2765   | Layout 2             | `dff409d07a68`  |
| 2756   | Layout 2             | `dff409d07a68`  |
| 2750   | Layout 2             | `dff409d07a68`  |
| 2743   | Layout 2             | `dff409d07a68`  |
| 2736   | Layout 2             | `dff409d07a68`  |
| 2726   | Layout 2             | `dff409d07a68`  |
| 2717   | Layout 2             | `dff409d07a68`  |
| 2709   | Layout 2             | `dff409d07a68`  |
| 2703   | Layout 2             | `dff409d07a68`  |
| 2695   | Layout 2             | `dff409d07a68`  |
| 2684   | Layout 2             | `dff409d07a68`  |
| 2672   | Layout 2             | `dff409d07a68`  |
| 2665   | Layout 2             | `dff409d07a68`  |
| 2657   | Layout 2             | `dff409d07a68`  |
| 2649   | Layout 2             | `dff409d07a68`  |
| 2644   | Layout 2             | `dff409d07a68`  |
| 2637   | Layout 2             | `dff409d07a68`  |
| 2629   | Layout 2             | `dff409d07a68`  |
| 2619   | Layout 2             | `dff409d07a68`  |
| 2612   | Layout 2             | `dff409d07a68`  |
| 2606   | Layout 2             | `dff409d07a68`  |
| 2602   | Layout 2             | `dff409d07a68`  |
| 2601   | Layout 2             | `dff409d07a68`  |
| 2592   | Layout 2             | `dff409d07a68`  |
| 2583   | Layout 2             | `dff409d07a68`  |
| 2575   | Layout 2             | `dff409d07a68`  |
| 2567   | Layout 2             | `dff409d07a68`  |
| 2560   | Layout 2             | `dff409d07a68`  |
| 2553   | Layout 2             | `dff409d07a68`  |
| 2545   | Layout 2             | `dff409d07a68`  |
| 2538   | Layout 2             | `dff409d07a68`  |
| 2529   | Layout 2             | `dff409d07a68`  |
| 2519   | Layout 2             | `dff409d07a68`  |
| 2513   | Layout 2             | `dff409d07a68`  |
| 2510   | Layout 2             | `dff409d07a68`  |
| 2507   | Layout 2             | `dff409d07a68`  |
| 2503   | Layout 2             | `dff409d07a68`  |
| 2498   | Layout 2             | `dff409d07a68`  |
| 2492   | Layout 2             | `dff409d07a68`  |
| 2487   | Layout 2             | `dff409d07a68`  |
| 2480   | Layout 2             | `dff409d07a68`  |
| 2474   | Layout 2             | `dff409d07a68`  |
| 2468   | Layout 2             | `dff409d07a68`  |
| 2460   | Layout 2             | `dff409d07a68`  |
| 2453   | Layout 2             | `dff409d07a68`  |
| 2444   | Layout 2             | `dff409d07a68`  |
| 2438   | Layout 2             | `dff409d07a68`  |
| 2434   | Layout 2             | `dff409d07a68`  |
| 2429   | Layout 2             | `dff409d07a68`  |
| 2421   | Layout 2             | `dff409d07a68`  |
| 2414   | Layout 2             | `dff409d07a68`  |
| 2407   | Layout 2             | `dff409d07a68`  |
| 2401   | Layout 2             | `dff409d07a68`  |
| 2397   | Layout 2             | `dff409d07a68`  |
| 2393   | Layout 2             | `dff409d07a68`  |
| 2384   | Layout 2             | `dff409d07a68`  |
| 2378   | Layout 2             | `dff409d07a68`  |
| 2372   | Layout 2             | `dff409d07a68`  |
| 2358   | Layout 2             | `dff409d07a68`  |
| 2352   | Layout 2             | `dff409d07a68`  |
| 2347   | Layout 2             | `dff409d07a68`  |
| 2343   | Layout 2             | `dff409d07a68`  |
| 2335   | Layout 2             | `dff409d07a68`  |
| 2327   | Layout 2             | `dff409d07a68`  |
| 2324   | Layout 2             | `dff409d07a68`  |
| 2319   | Layout 2             | `dff409d07a68`  |
| 2313   | Layout 2             | `dff409d07a68`  |
| 2308   | Layout 2             | `dff409d07a68`  |
| 2302   | Layout 2             | `dff409d07a68`  |
| 2295   | Layout 2             | `dff409d07a68`  |
| 2290   | Layout 2             | `dff409d07a68`  |
| 2284   | Layout 2             | `dff409d07a68`  |
| 2276   | Layout 2             | `dff409d07a68`  |
| 2269   | Layout 2             | `dff409d07a68`  |
| 2259   | Layout 2             | `dff409d07a68`  |
| 2250   | Layout 2             | `dff409d07a68`  |
| 2243   | Layout 2             | `dff409d07a68`  |
| 2235   | Layout 2             | `dff409d07a68`  |
| 2229   | Layout 2             | `dff409d07a68`  |
| 2224   | Layout 2             | `dff409d07a68`  |
| 2218   | Layout 2             | `dff409d07a68`  |
| 2215   | Layout 2             | `dff409d07a68`  |
| 2207   | Layout 2             | `dff409d07a68`  |
| 2203   | Layout 2             | `dff409d07a68`  |
| 2196   | Layout 2             | `dff409d07a68`  |
| 2192   | Layout 2             | `dff409d07a68`  |
| 2189   | Layout 2             | `dff409d07a68`  |
| 2183   | Layout 2             | `dff409d07a68`  |
| 2179   | Layout 2             | `dff409d07a68`  |
| 2171   | Layout 2             | `dff409d07a68`  |
| 2163   | Layout 2             | `dff409d07a68`  |
| 2156   | Layout 2             | `dff409d07a68`  |
| 2151   | Layout 2             | `dff409d07a68`  |
| 2147   | Layout 2             | `dff409d07a68`  |
| 2142   | Layout 2             | `dff409d07a68`  |
| 2138   | Layout 2             | `dff409d07a68`  |
| 2134   | Layout 2             | `dff409d07a68`  |
| 2130   | Layout 2             | `dff409d07a68`  |
| 2122   | Layout 2             | `dff409d07a68`  |
| 2107   | Layout 2             | `dff409d07a68`  |
| 2098   | Layout 2             | `dff409d07a68`  |
| 2089   | Layout 2             | `dff409d07a68`  |
| 2081   | Layout 2             | `dff409d07a68`  |
| 2073   | Layout 2             | `dff409d07a68`  |
| 2067   | Layout 2             | `dff409d07a68`  |
| 2063   | Layout 2             | `dff409d07a68`  |
| 2059   | Layout 2             | `dff409d07a68`  |
| 2052   | Layout 2             | `dff409d07a68`  |
| 2044   | Layout 2             | `dff409d07a68`  |
| 2039   | Layout 2             | `dff409d07a68`  |
| 2032   | Layout 2             | `dff409d07a68`  |
| 2025   | Layout 2             | `dff409d07a68`  |
| 2011   | Layout 2             | `dff409d07a68`  |
| 2005   | Layout 2             | `dff409d07a68`  |
| 2000   | Layout 2             | `dff409d07a68`  |
| 1996   | Layout 2             | `dff409d07a68`  |
| 1991   | Layout 2             | `dff409d07a68`  |
| 1985   | Layout 2             | `dff409d07a68`  |
| 1980   | Layout 2             | `dff409d07a68`  |
| 1969   | Layout 2             | `dff409d07a68`  |
| 1964   | Layout 2             | `dff409d07a68`  |
| 1958   | Layout 2             | `dff409d07a68`  |
| 1950   | Layout 2             | `dff409d07a68`  |
| 1945   | Layout 2             | `dff409d07a68`  |
| 1937   | Layout 2             | `dff409d07a68`  |
| 1933   | Layout 2             | `dff409d07a68`  |
| 1927   | Layout 2             | `dff409d07a68`  |
| 1921   | Layout 2             | `dff409d07a68`  |
| 1914   | Layout 2             | `dff409d07a68`  |
| 1908   | Layout 2             | `dff409d07a68`  |
| 1897   | Layout 2             | `dff409d07a68`  |
| 1892   | Layout 2             | `dff409d07a68`  |
| 1886   | Layout 2             | `dff409d07a68`  |
| 1881   | Layout 2             | `dff409d07a68`  |
| 1871   | Layout 2             | `dff409d07a68`  |
| 1866   | Layout 2             | `dff409d07a68`  |
| 1862   | Layout 2             | `dff409d07a68`  |
| 1854   | Layout 2             | `dff409d07a68`  |
| 1846   | Layout 2             | `dff409d07a68`  |
| 1838   | Layout 2             | `dff409d07a68`  |
| 1832   | Layout 2             | `dff409d07a68`  |
| 1826   | Layout 2             | `dff409d07a68`  |
| 1822   | Layout 2             | `dff409d07a68`  |
| 1818   | Layout 2             | `dff409d07a68`  |
| 1804   | Layout 2             | `dff409d07a68`  |
| 1794   | Layout 2             | `dff409d07a68`  |
| 1790   | Layout 2             | `dff409d07a68`  |
| 1784   | Layout 2             | `dff409d07a68`  |
| 1774   | Layout 2             | `dff409d07a68`  |
| 1771   | Layout 2             | `dff409d07a68`  |
| 1762   | Layout 2             | `dff409d07a68`  |
| 1759   | Layout 2             | `dff409d07a68`  |
| 1754   | Layout 2             | `dff409d07a68`  |
| 1749   | Layout 2             | `dff409d07a68`  |
| 1743   | Layout 2             | `dff409d07a68`  |
| 1737   | Layout 2             | `dff409d07a68`  |
| 1731   | Layout 2             | `dff409d07a68`  |
| 1725   | Layout 2             | `dff409d07a68`  |
| 1717   | Layout 2             | `dff409d07a68`  |
| 1710   | Layout 2             | `dff409d07a68`  |
| 1704   | Layout 2             | `dff409d07a68`  |
| 1698   | Layout 2             | `dff409d07a68`  |
| 1690   | Layout 2             | `dff409d07a68`  |
| 1685   | Layout 2             | `dff409d07a68`  |
| 1680   | Layout 2             | `dff409d07a68`  |
| 1674   | Layout 2             | `dff409d07a68`  |
| 1668   | Layout 2             | `dff409d07a68`  |
| 1659   | Layout 2             | `dff409d07a68`  |
| 1649   | Layout 2             | `dff409d07a68`  |
| 1642   | Layout 2             | `dff409d07a68`  |
| 1636   | Layout 2             | `dff409d07a68`  |
| 1628   | Layout 2             | `dff409d07a68`  |
| 1622   | Layout 2             | `dff409d07a68`  |
| 1614   | Layout 2             | `dff409d07a68`  |
| 1608   | Layout 2             | `dff409d07a68`  |
| 1602   | Layout 2             | `dff409d07a68`  |
| 1598   | Layout 2             | `dff409d07a68`  |
| 1594   | Layout 2             | `dff409d07a68`  |
| 1590   | Layout 2             | `dff409d07a68`  |
| 1587   | Layout 2             | `dff409d07a68`  |
| 1584   | Layout 2             | `dff409d07a68`  |
| 1579   | Layout 2             | `dff409d07a68`  |
| 1572   | Layout 2             | `dff409d07a68`  |
| 1565   | Layout 2             | `dff409d07a68`  |
| 1559   | Layout 2             | `dff409d07a68`  |
| 1554   | Layout 2             | `dff409d07a68`  |
| 1547   | Layout 2             | `dff409d07a68`  |
| 1537   | Layout 2             | `dff409d07a68`  |
| 1529   | Layout 2             | `dff409d07a68`  |
| 1524   | Layout 2             | `dff409d07a68`  |
| 1519   | Layout 2             | `dff409d07a68`  |
| 1509   | Layout 2             | `dff409d07a68`  |
| 1506   | Layout 2             | `dff409d07a68`  |
| 1504   | Layout 2             | `dff409d07a68`  |
| 1500   | Layout 2             | `dff409d07a68`  |
| 1493   | Layout 2             | `dff409d07a68`  |
| 1489   | Layout 2             | `dff409d07a68`  |
| 1485   | Layout 2             | `dff409d07a68`  |
| 1481   | Layout 2             | `dff409d07a68`  |
| 1474   | Layout 2             | `dff409d07a68`  |
| 1466   | Layout 2             | `dff409d07a68`  |
| 1462   | Layout 2             | `dff409d07a68`  |
| 1459   | Layout 2             | `dff409d07a68`  |
| 1453   | Layout 2             | `dff409d07a68`  |
| 1450   | Layout 2             | `dff409d07a68`  |
| 1445   | Layout 2             | `dff409d07a68`  |
| 1439   | Layout 2             | `dff409d07a68`  |
| 1433   | Layout 2             | `dff409d07a68`  |
| 1430   | Layout 2             | `dff409d07a68`  |
| 1426   | Layout 2             | `dff409d07a68`  |
| 1421   | Layout 2             | `dff409d07a68`  |
| 1417   | Layout 2             | `dff409d07a68`  |
| 1416   | Layout 2             | `dff409d07a68`  |
| 1409   | Layout 2             | `dff409d07a68`  |
| 1405   | Layout 2             | `dff409d07a68`  |
| 1401   | Layout 2             | `dff409d07a68`  |
| 1396   | Layout 2             | `dff409d07a68`  |
| 1391   | Layout 2             | `dff409d07a68`  |
| 1390   | Layout 2             | `dff409d07a68`  |
| 1386   | Layout 2             | `dff409d07a68`  |
| 1381   | Layout 2             | `dff409d07a68`  |
| 1379   | Layout 2             | `dff409d07a68`  |
| 1372   | Layout 2             | `dff409d07a68`  |
| 1366   | Layout 2             | `dff409d07a68`  |
| 1364   | Layout 2             | `dff409d07a68`  |
| 1363   | Layout 2             | `dff409d07a68`  |
| 1360   | Layout 2             | `dff409d07a68`  |
| 1358   | Layout 2             | `dff409d07a68`  |
| 1355   | Layout 2             | `dff409d07a68`  |
| 1351   | Layout 2             | `dff409d07a68`  |
| 1348   | Layout 2             | `dff409d07a68`  |
| 1346   | Layout 2             | `dff409d07a68`  |
| 1341   | Layout 2             | `dff409d07a68`  |
| 1340   | Layout 2             | `dff409d07a68`  |
| 1338   | Layout 2             | `dff409d07a68`  |
| 1335   | Layout 2             | `dff409d07a68`  |
| 1333   | Layout 2             | `dff409d07a68`  |
| 1329   | Layout 2             | `dff409d07a68`  |
| 1327   | Layout 2             | `dff409d07a68`  |
| 1324   | Layout 2             | `dff409d07a68`  |
| 1321   | Layout 2             | `dff409d07a68`  |
| 1319   | Layout 2             | `dff409d07a68`  |
| 1318   | Layout 2             | `dff409d07a68`  |
| 1316   | Layout 2             | `dff409d07a68`  |
| 1313   | Layout 2             | `dff409d07a68`  |
| 1311   | Layout 2             | `dff409d07a68`  |
| 1309   | Layout 2             | `dff409d07a68`  |
| 1304   | Layout 2             | `dff409d07a68`  |
| 1292   | Layout 2             | `dff409d07a68`  |
| 1286   | Layout 2             | `dff409d07a68`  |
| 1280   | Layout 2             | `dff409d07a68`  |
| 1276   | Layout 2             | `dff409d07a68`  |
| 1267   | Layout 1             | `dff409d07a68`  |
| 1261   | Layout 1             | `dff409d07a68`  |
| 1256   | Layout 1             | `dff409d07a68`  |
| 1250   | Layout 1             | `dff409d07a68`  |
| 1246   | Layout 1             | `dff409d07a68`  |
| 1239   | Layout 1             | `dff409d07a68`  |
| 1230   | Layout 1             | `dff409d07a68`  |
| 1226   | Layout 1             | `dff409d07a68`  |
| 1220   | Layout 1             | `dff409d07a68`  |
| 1217   | Layout 1             | `dff409d07a68`  |
| 1211   | Layout 1             | `dff409d07a68`  |
| 1210   | Layout 1             | `dff409d07a68`  |
| 1208   | Layout 1             | `dff409d07a68`  |
| 1203   | Layout 1             | `dff409d07a68`  |
| 1197   | Layout 1             | `dff409d07a68`  |
| 1194   | Layout 1             | `dff409d07a68`  |
| 1192   | Layout 1             | `dff409d07a68`  |
| 1187   | Layout 1             | `dff409d07a68`  |
| 1183   | Layout 1             | `dff409d07a68`  |
| 1177   | Layout 1             | `dff409d07a68`  |
| 1173   | Layout 1             | `dff409d07a68`  |
| 1167   | Layout 1             | `dff409d07a68`  |
| 1164   | Layout 1             | `dff409d07a68`  |
| 1156   | Layout 1             | `dff409d07a68`  |
| 1149   | Layout 1             | `dff409d07a68`  |
| 1144   | Layout 1             | `dff409d07a68`  |
| 1137   | Layout 1             | `dff409d07a68`  |
| 1132   | Layout 1             | `dff409d07a68`  |
| 1127   | Layout 1             | `dff409d07a68`  |
| 1122   | Layout 1             | `dff409d07a68`  |
| 1118   | Layout 1             | `dff409d07a68`  |
| 1114   | Layout 1             | `dff409d07a68`  |
| 1109   | Layout 1             | `dff409d07a68`  |
| 1102   | Layout 1             | `dff409d07a68`  |
| 1096   | Layout 1             | `dff409d07a68`  |
| 1088   | Layout 1             | `dff409d07a68`  |
| 1081   | Layout 1             | `dff409d07a68`  |
| 1076   | Layout 1             | `dff409d07a68`  |
| 1069   | Layout 1             | `dff409d07a68`  |
| 1064   | Layout 1             | `dff409d07a68`  |
| 1058   | Layout 1             | `dff409d07a68`  |
| 1051   | Layout 1             | `dff409d07a68`  |
| 1044   | Layout 1             | `dff409d07a68`  |
| 1036   | Layout 1             | `dff409d07a68`  |
| 1026   | Layout 1             | `dff409d07a68`  |
| 1016   | Layout 1             | `dff409d07a68`  |
| 1009   | Layout 1             | `dff409d07a68`  |
| 1005   | Layout 1             | `dff409d07a68`  |
| 1000   | Layout 1             | `dff409d07a68`  |
| 998    | Layout 1             | `dff409d07a68`  |
| 990    | Layout 1             | `dff409d07a68`  |
| 979    | Layout 1             | `dff409d07a68`  |
| 972    | Layout 1             | `dff409d07a68`  |
| 963    | Layout 1             | `dff409d07a68`  |
| 955    | Layout 1             | `dff409d07a68`  |
| 946    | Layout 1             | `dff409d07a68`  |
| 938    | Layout 1             | `dff409d07a68`  |
| 927    | Layout 1             | `dff409d07a68`  |
| 911    | Layout 1             | `dff409d07a68`  |
| 904    | Layout 1             | `dff409d07a68`  |
| 899    | Layout 1             | `dff409d07a68`  |
| 894    | Layout 1             | `dff409d07a68`  |
| 885    | Layout 1             | `dff409d07a68`  |
| 879    | Layout 1             | `dff409d07a68`  |
| 872    | Layout 1             | `dff409d07a68`  |
| 864    | Layout 1             | `dff409d07a68`  |
| 855    | Layout 1             | `dff409d07a68`  |
| 853    | Layout 1             | `dff409d07a68`  |
| 845    | Layout 1             | `dff409d07a68`  |
| 837    | Layout 1             | `dff409d07a68`  |
| 829    | Layout 1             | `dff409d07a68`  |
| 822    | Layout 1             | `dff409d07a68`  |
| 814    | Layout 1             | `dff409d07a68`  |
| 805    | Layout 1             | `dff409d07a68`  |
| 794    | No documented layout | `dff409d07a68`  |
| 787    | No documented layout | `dff409d07a68`  |
| 780    | No documented layout | `dff409d07a68`  |
| 771    | No documented layout | `dff409d07a68`  |
| 760    | No documented layout | `dff409d07a68`  |
| 748    | No documented layout | `dff409d07a68`  |
| 741    | No documented layout | `dff409d07a68`  |
| 736    | No documented layout | `dff409d07a68`  |
| 731    | No documented layout | `dff409d07a68`  |
| 723    | No documented layout | `dff409d07a68`  |
| 711    | No documented layout | `dff409d07a68`  |
| 707    | No documented layout | `dff409d07a68`  |
| 697    | No documented layout | `dff409d07a68`  |
| 689    | No documented layout | `dff409d07a68`  |
| 683    | No documented layout | `dff409d07a68`  |
| 678    | No documented layout | `dff409d07a68`  |
| 670    | No documented layout | `dff409d07a68`  |
| 661    | No documented layout | `dff409d07a68`  |
| 656    | No documented layout | `dff409d07a68`  |
| 652    | No documented layout | `dff409d07a68`  |
| 643    | No documented layout | `dff409d07a68`  |
| 637    | No documented layout | `dff409d07a68`  |
| 630    | No documented layout | `dff409d07a68`  |
| 627    | No documented layout | `dff409d07a68`  |
| 621    | No documented layout | `dff409d07a68`  |
| 617    | No documented layout | `dff409d07a68`  |
| 615    | No documented layout | `dff409d07a68`  |
| 606    | No documented layout | `dff409d07a68`  |
| 599    | No documented layout | `dff409d07a68`  |
| 592    | No documented layout | `dff409d07a68`  |
| 586    | No documented layout | `dff409d07a68`  |
| 577    | No documented layout | `dff409d07a68`  |
| 569    | No documented layout | `dff409d07a68`  |
| 561    | No documented layout | `dff409d07a68`  |
| 554    | No documented layout | `dff409d07a68`  |
| 542    | No documented layout | `dff409d07a68`  |
| 532    | No documented layout | `dff409d07a68`  |
| 531    | No documented layout | `dff409d07a68`  |
| 526    | No documented layout | `dff409d07a68`  |
| 521    | No documented layout | `dff409d07a68`  |
| 517    | No documented layout | `dff409d07a68`  |
| 510    | No documented layout | `dff409d07a68`  |
| 508    | No documented layout | `dff409d07a68`  |
| 504    | No documented layout | `dff409d07a68`  |
| 497    | No documented layout | `dff409d07a68`  |
| 491    | No documented layout | `dff409d07a68`  |
| 485    | No documented layout | `dff409d07a68`  |
| 478    | No documented layout | `dff409d07a68`  |
| 472    | No documented layout | `dff409d07a68`  |
| 466    | No documented layout | `dff409d07a68`  |
| 457    | No documented layout | `dff409d07a68`  |
| 452    | No documented layout | `dff409d07a68`  |
| 449    | No documented layout | `dff409d07a68`  |
| 435    | No documented layout | `dff409d07a68`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                  |
| --------------------- | -------- | ----------------------------------------------------- |
| `languagedata_en.loc` | Optional | Region names, LOC type 17, for the `region_keys` cell |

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

### Row (variable: 14 bytes + region keys)

| Offset             | Type                  | Field            | Notes |
| ------------------ | --------------------- | ---------------- | ----- |
| `+0x00`            | u32                   | map_color        | Region map colour as `0x00rrggbb`, unique per row. See Map Colours |
| `+0x04`            | u32                   | map_color_dup    | Equals `map_color` on every row. See Field Names |
| `+0x08`            | u32                   | region_key_count | Number of `region_keys`; `0` or `1` on client 3482 |
| `+0x0C`            | u16[region_key_count] | region_keys      | `regioninfo.bss` region keys, LOC type 17 names. See Map Colours |
| `region_keys+0x00` | u16                   | area_number      | Cell value of `worldmapsiegeregionforconquest.bss` for this area; `0` to `40` on client 3482, unique per row. See Area Number |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                      |
| ------- | ------------------ | ------------ | ---------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on client 3482, `27` on client 1784 |
| `+0x04` | pstr[string_count] | strings      | Read by `area_name_index` in Layouts 1 and 2 only          |

## Layout 2

### Row (variable: 22 bytes + region keys)

| Offset             | Type                  | Field            | Notes                                                                                            |
| ------------------ | --------------------- | ---------------- | ------------------------------------------------------------------------------------------------ |
| `+0x00`            | u32                   | map_color        |                                                                                                  |
| `+0x04`            | u32                   | map_color_dup    |                                                                                                  |
| `+0x08`            | u32                   | region_key_count |                                                                                                  |
| `+0x0C`            | u16[region_key_count] | region_keys      |                                                                                                  |
| `region_keys+0x00` | u32                   | area_name_index  | Index into the string table, Korean: 27 town names on client 1784. See Area Name                 |
| `region_keys+0x04` | u16                   | area_number      | `0` to `81` on client 1784, unique per row                                                       |
| `region_keys+0x06` | u32                   | text_no          | Row number of the area name in `Head_LanguageData` (LOC type 11), `0` for none. `0` on every row |

## Layout 1

The row has no `text_no`.

### Row (variable: 18 bytes + region keys)

| Offset             | Type                  | Field            | Notes |
| ------------------ | --------------------- | ---------------- | ----- |
| `+0x00`            | u32                   | map_color        |       |
| `+0x04`            | u32                   | map_color_dup    |       |
| `+0x08`            | u32                   | region_key_count |       |
| `+0x0C`            | u16[region_key_count] | region_keys      |       |
| `region_keys+0x00` | u32                   | area_name_index  |       |
| `region_keys+0x04` | u16                   | area_number      |       |

## Map Colours

Client 3482, in file order: `map_color` read as `rrggbb`, the region,
its territory in `regioninfo.bss` and the area number. The `.rid`
position is the colour's place in `villagesiegemap_2024.bmp.rid` (2024),
or for the four capitals in `villagesiegemap.bmp.rid` (old map).

| `map_color` | `region_keys`                 | Territory    | `area_number` | Position in `.rid` |
| ----------- | ----------------------------- | ------------ | ------------- | ------------------ |
| `3c784b`    | 1556 Great Red Spot           | Outer Edania | 39            | 2024: 5            |
| `781ecd`    | 12 Forest of Plunder          | Balenos      | 2             | 2024: 16           |
| `0d0d0d`    | none                          |              | 0             | 2024: 1            |
| `1ecdcd`    | 16 Bartali Farm               | Balenos      | 3             | 2024: 20           |
| `3cc8c8`    | 1574 Great White Spot         | Outer Edania | 36            | 2024: 6            |
| `d5ffa4`    | 32 Heidel                     | Serendia     | 26            | old map: 19        |
| `1e2dcd`    | 15 Cron Castle                | Balenos      | 1             | 2024: 14           |
| `a573cd`    | 343 Wolf Hills                | Balenos      | 4             | 2024: 15           |
| `9696fa`    | 186 Quint Hill                | Calpheon     | 17            | 2024: 18           |
| `7878fa`    | 113 Hexe Sanctuary            | Calpheon     | 16            | 2024: 31           |
| `e6e6fa`    | 290 Longleaf Tree Sentry Post | Calpheon     | 15            | 2024: 30           |
| `782dcd`    | 7 Altar of Agris              | Balenos      | 5             | 2024: 17           |
| `78787d`    | 73 Biraghi Den                | Serendia     | 7             | 2024: 24           |
| `6464cd`    | 9 Western Guard Camp          | Balenos      | 6             | 2024: 19           |
| `5680c1`    | 1349 City of the Dead         | Ulukita      | 34            | 2024: 35           |
| `4b4b7d`    | 37 Glish Swamp                | Serendia     | 12            | 2024: 25           |
| `a5a57d`    | 60 Alejandro Farm             | Serendia     | 8             | 2024: 22           |
| `e1e17d`    | 67 Bloody Monastery           | Serendia     | 9             | 2024: 29           |
| `b4b47d`    | 71 Castle Ruins               | Serendia     | 10            | 2024: 26           |
| `ffe4f6`    | 5 Velia                       | Balenos      | 25            | old map: 7         |
| `c8c87d`    | 74 Orc Camp                   | Serendia     | 11            | 2024: 27           |
| `b4b4fa`    | 198 Khuruto Cave              | Calpheon     | 13            | 2024: 21           |
| `8c2323`    | 638 Altas Farmland            | Valencia     | 24            | 2024: 9            |
| `fafafa`    | 247 Calpheon Castle Site      | Calpheon     | 14            | 2024: 23           |
| `e1e1fa`    | 127 Trina Fort                | Calpheon     | 18            | 2024: 28           |
| `8ce6e6`    | 616 Rakshan Observatory       | Valencia     | 23            | 2024: 11           |
| `8c9696`    | 692 Areha Palm Forest         | Valencia     | 19            | 2024: 12           |
| `8c5050`    | 682 Ancado Coast              | Valencia     | 20            | 2024: 8            |
| `8ca5a5`    | 615 Pilgrim's Sanctum: Fast   | Valencia     | 21            | 2024: 13           |
| `561e0c`    | 1379 Karasi Canyon            | Ulukita      | 32            | 2024: 36           |
| `8cfafa`    | 617 Valencia Castle           | Valencia     | 22            | 2024: 10           |
| `fefec7`    | 202 Altinova                  | Mediah       | 27            | old map: 12        |
| `ffc8ff`    | 229 Valencia City             | Valencia     | 28            | old map: 2         |
| `560032`    | 1347 Atessahra                | Ulukita      | 30            | 2024: 32           |
| `563c96`    | 1367 Neruda Plain             | Ulukita      | 29            | 2024: 33           |
| `5600c8`    | 1350 Tungrad Ruins            | Ulukita      | 31            | 2024: 34           |
| `561e70`    | 1381 Shakhtar Wilds           | Ulukita      | 33            | 2024: 37           |
| `3ca032`    | 1559 Neftak Outpost           | Outer Edania | 35            | 2024: 4            |
| `3c6464`    | 1563 Escar Mountains          | Outer Edania | 37            | 2024: 7            |
| `3cf0d2`    | 1599 Crossroads of Defiance   | Outer Edania | 38            | 2024: 3            |
| `3cb4f0`    | 1584 Azure Battlefield        | Outer Edania | 40            | 2024: 2            |

## Field Names

The colour is there twice because the file stores a map: first the key, then
the record, and the record starts with the same colour (checked in the game
code of client 1784).
The 2016 `gc::VillageSiegeInfo` holds that colour, a 4-byte `pa::Color
_colorKey`, and `gc::KeyType<unsigned short> _regionKey`. The region key is a
u32-counted list now. `map_color` follows
[`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md), Field Names: on
client 3482 `villagesiegemap_2024.bmp.rid` lists 37 colours, and all 37
are `map_color` values of this file; the other four rows are the capitals
Velia, Heidel, Altinova and Valencia City, whose colours
`villagesiegemap.bmp.rid` lists. `villagesiegemap_2024.bmp` is the map
`fieldinfo.bss` names in `unknown_73` (`regionmapinfo.bss` key 12).
`region_keys` are `regioninfo.bss` keys: on client 3482 all 40 are regions
with a `max_participants` above `0`, the node war regions and the four
capitals.

The `VillageSiege_Table` sheet of the version 1784 server datasheets
(`VillageSiegeKey`, `R`, `G`, `B`, `RegionKey`, `RegionName`) holds 33 rows
with up to six region keys each. The client 1565 file is that sheet:
`area_number` is `VillageSiegeKey`, `region_keys` is `RegionKey` and
`area_name_index` is `RegionName` on 33 of 33 rows. The client 1784 file has
82 rows with one region each, which the client builds from its siege options
and numbers in sheet order (checked in the game code of client 1784).

## Area Name

`area_name_index` is `RegionName` of the sheet on client 1565. On clients 1762,
1784 and 1838 it is the return point of the row's region,
`return_position_name` in [`regioninfo.bss`](regioninfo_bss.md): equal on 79 of
the 79 rows of client 1784 that have a region. The other 3 rows (areas `0`,
`77` and `78`) have none. `text_no` is the row of that name in the client's
language file for LOC type 11, which replaces the Korean name when it is set.

## Area Number

`area_number` is the value the Node War grid
[`worldmapsiegeregionforconquest.bss`](worldmapgrid_bss.md) stores in
every cell of the area, so the grid joins each cell to its row here.
Each row's region was looked up at its `mapdata_realexplore2.bwp`
waypoint's cell:

| Client | Regions | Cell reads `area_number` | Capital, number not in the grid | Cell reads `0` | Cell reads another area |
| ------ | ------- | ------------------------ | ------------------------------- | -------------- | ----------------------- |
| 3482   | 40      | 30                       | 4 (`25` to `28`)                | 6              | 0                       |
| 1784   | 79      | 68                       | 3 (`79` to `81`)                | 6              | 2                       |

On both clients every value of the grid is the `area_number` of a row.
Client 1784 was checked with its own grid and the client 3482 region
waypoints; its capitals are Calpheon City (77), Altinova (202) and
Valencia City (229), and its numbers
`77` and `78` belong to rows without a region. On client 3482 the
numbers run territory by territory: `1` to `6` the Balenos nodes, `7`
to `12` Serendia, `13` to `18` Calpheon, `19` to `24` Valencia, `25` to
`28` the capitals Velia, Heidel, Altinova and Valencia City, `29` to
`34` Ulukita and `35` to `40` Outer Edania.

## Notes

- Layout 2 has `area_name_index` and `text_no` around `area_number`, and its
  string table holds the Korean town names (`타리프 마을`, `벨리아 마을`,
  `알티노바`, ...). Layout 3 drops both and the strings.
- Clients 435 to 794 store the file without the PABR magic and with the area
  name inline. No layout here reads it yet.
- The `0d0d0d` row, first in the 2024 palette, has no region and
  `area_number` `0`, as the shared first-palette row of the
  other map colour tables.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the shared layout table in
  `_bss/pabr_values/siege_tables.py`: `map_color` as `rrggbb`, the
  region keys with their names and `area_number`. The world map grid
  handler (`_bss/worldmapgrid/kinds.py`) reads this file to name the
  regions of each `worldmapsiegeregionforconquest.bss` cell value.

## Open Questions

### Capitals Outside the Grid

The four capital rows (`25` to `28` on client 3482) have an
`area_number`, but no cell of `worldmapsiegeregionforconquest.bss`
holds it. Which map draws the capital areas (the old
`villagesiegemap.bmp`, whose `.rid` lists their colours, is a lead) is
open.
