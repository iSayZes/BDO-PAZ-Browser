# `itemexchangesource.bss` Format

## Purpose

Item exchanges: one row per recipe a worker, a house, a guild house or a garden carries out, and per item box the client opens. A row lists the material items with their counts, the product category and work time, and the two [`itemmaingroup.bss`](itemmaingroup_bss.md) groups it hands out: the product and the worker luck drop. Worker production ([`plantexchangegroup.bss`](plantexchangegroup_bss.md)), house crafting ([`houseinforeceipe.dbss`](../dbss/houseinforeceipe_dbss.md)) and Guild Crafting ([`guildmanufacture.dbss`](../dbss/guildmanufacture_dbss.md)) point at rows by their key. The plain PABR file holds the rows, then a string table of the Korean names, descriptions and icon paths.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes     | Records                     | Row bytes |
| ------ | -------------- | ------------------------ | --------- | --------------------------- | --------- |
| 3      | 3561 and later | `itemexchangesource.bss` | 3,296,137 | 14,466 Row, 78,702 Material | 12        |
| 2      | 2726 to 3537   | `itemexchangesource.bss` | 3,248,431 | 78,257 Material, 14,378 Row | 12        |
| 1      | 1280 to 2717   | `itemexchangesource.bss` | 2,466,879 | 61,907 Material, 11,188 Row | 12        |

| Layout | File                     | Known                | Unknown    |
| ------ | ------------------------ | -------------------- | ---------- |
| 3      | `itemexchangesource.bss` | 3,296,137 B (100.0%) | 0 B (0.0%) |
| 2      | `itemexchangesource.bss` | 3,248,431 B (100.0%) | 0 B (0.0%) |
| 1      | `itemexchangesource.bss` | 2,466,879 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `08c7719ee2b1`  |
| 3561   | Layout 3             | `08c7719ee2b1`  |
| 3537   | Layout 2             | `08c7719ee2b1`  |
| 3483   | Layout 2             | `08c7719ee2b1`  |
| 3482   | Layout 2             | `08c7719ee2b1`  |
| 3474   | Layout 2             | `08c7719ee2b1`  |
| 3473   | Layout 2             | `08c7719ee2b1`  |
| 3464   | Layout 2             | `08c7719ee2b1`  |
| 3458   | Layout 2             | `08c7719ee2b1`  |
| 3454   | Layout 2             | `08c7719ee2b1`  |
| 3444   | Layout 2             | `08c7719ee2b1`  |
| 3435   | Layout 2             | `08c7719ee2b1`  |
| 3426   | Layout 2             | `08c7719ee2b1`  |
| 3418   | Layout 2             | `08c7719ee2b1`  |
| 3412   | Layout 2             | `08c7719ee2b1`  |
| 3402   | Layout 2             | `08c7719ee2b1`  |
| 3396   | Layout 2             | `08c7719ee2b1`  |
| 3387   | Layout 2             | `08c7719ee2b1`  |
| 3381   | Layout 2             | `08c7719ee2b1`  |
| 3373   | Layout 2             | `08c7719ee2b1`  |
| 3364   | Layout 2             | `08c7719ee2b1`  |
| 3356   | Layout 2             | `08c7719ee2b1`  |
| 3349   | Layout 2             | `08c7719ee2b1`  |
| 3342   | Layout 2             | `08c7719ee2b1`  |
| 3335   | Layout 2             | `08c7719ee2b1`  |
| 3326   | Layout 2             | `08c7719ee2b1`  |
| 3321   | Layout 2             | `08c7719ee2b1`  |
| 3314   | Layout 2             | `08c7719ee2b1`  |
| 3303   | Layout 2             | `08c7719ee2b1`  |
| 3302   | Layout 2             | `08c7719ee2b1`  |
| 3293   | Layout 2             | `08c7719ee2b1`  |
| 3283   | Layout 2             | `08c7719ee2b1`  |
| 3275   | Layout 2             | `08c7719ee2b1`  |
| 3267   | Layout 2             | `08c7719ee2b1`  |
| 3258   | Layout 2             | `08c7719ee2b1`  |
| 3251   | Layout 2             | `08c7719ee2b1`  |
| 3242   | Layout 2             | `08c7719ee2b1`  |
| 3235   | Layout 2             | `08c7719ee2b1`  |
| 3229   | Layout 2             | `08c7719ee2b1`  |
| 3212   | Layout 2             | `08c7719ee2b1`  |
| 3203   | Layout 2             | `08c7719ee2b1`  |
| 3193   | Layout 2             | `08c7719ee2b1`  |
| 3186   | Layout 2             | `08c7719ee2b1`  |
| 3177   | Layout 2             | `08c7719ee2b1`  |
| 3169   | Layout 2             | `08c7719ee2b1`  |
| 3158   | Layout 2             | `08c7719ee2b1`  |
| 3151   | Layout 2             | `08c7719ee2b1`  |
| 3144   | Layout 2             | `08c7719ee2b1`  |
| 3133   | Layout 2             | `08c7719ee2b1`  |
| 3125   | Layout 2             | `08c7719ee2b1`  |
| 3118   | Layout 2             | `08c7719ee2b1`  |
| 3111   | Layout 2             | `08c7719ee2b1`  |
| 3103   | Layout 2             | `08c7719ee2b1`  |
| 3095   | Layout 2             | `08c7719ee2b1`  |
| 3086   | Layout 2             | `08c7719ee2b1`  |
| 3072   | Layout 2             | `08c7719ee2b1`  |
| 3062   | Layout 2             | `08c7719ee2b1`  |
| 3052   | Layout 2             | `08c7719ee2b1`  |
| 3045   | Layout 2             | `08c7719ee2b1`  |
| 3037   | Layout 2             | `08c7719ee2b1`  |
| 3030   | Layout 2             | `08c7719ee2b1`  |
| 3021   | Layout 2             | `08c7719ee2b1`  |
| 3012   | Layout 2             | `08c7719ee2b1`  |
| 3002   | Layout 2             | `08c7719ee2b1`  |
| 2995   | Layout 2             | `08c7719ee2b1`  |
| 2987   | Layout 2             | `08c7719ee2b1`  |
| 2978   | Layout 2             | `08c7719ee2b1`  |
| 2970   | Layout 2             | `08c7719ee2b1`  |
| 2959   | Layout 2             | `08c7719ee2b1`  |
| 2951   | Layout 2             | `08c7719ee2b1`  |
| 2942   | Layout 2             | `08c7719ee2b1`  |
| 2935   | Layout 2             | `08c7719ee2b1`  |
| 2932   | Layout 2             | `08c7719ee2b1`  |
| 2923   | Layout 2             | `08c7719ee2b1`  |
| 2919   | Layout 2             | `08c7719ee2b1`  |
| 2907   | Layout 2             | `08c7719ee2b1`  |
| 2900   | Layout 2             | `08c7719ee2b1`  |
| 2891   | Layout 2             | `08c7719ee2b1`  |
| 2882   | Layout 2             | `08c7719ee2b1`  |
| 2872   | Layout 2             | `08c7719ee2b1`  |
| 2863   | Layout 2             | `08c7719ee2b1`  |
| 2855   | Layout 2             | `08c7719ee2b1`  |
| 2849   | Layout 2             | `08c7719ee2b1`  |
| 2844   | Layout 2             | `08c7719ee2b1`  |
| 2834   | Layout 2             | `08c7719ee2b1`  |
| 2825   | Layout 2             | `08c7719ee2b1`  |
| 2819   | Layout 2             | `08c7719ee2b1`  |
| 2811   | Layout 2             | `08c7719ee2b1`  |
| 2803   | Layout 2             | `08c7719ee2b1`  |
| 2794   | Layout 2             | `08c7719ee2b1`  |
| 2783   | Layout 2             | `08c7719ee2b1`  |
| 2774   | Layout 2             | `08c7719ee2b1`  |
| 2765   | Layout 2             | `08c7719ee2b1`  |
| 2756   | Layout 2             | `08c7719ee2b1`  |
| 2750   | Layout 2             | `08c7719ee2b1`  |
| 2743   | Layout 2             | `08c7719ee2b1`  |
| 2736   | Layout 2             | `08c7719ee2b1`  |
| 2726   | Layout 2             | `08c7719ee2b1`  |
| 2717   | Layout 1             | `08c7719ee2b1`  |
| 2709   | Layout 1             | `08c7719ee2b1`  |
| 2703   | Layout 1             | `08c7719ee2b1`  |
| 2695   | Layout 1             | `08c7719ee2b1`  |
| 2684   | Layout 1             | `08c7719ee2b1`  |
| 2672   | Layout 1             | `08c7719ee2b1`  |
| 2665   | Layout 1             | `08c7719ee2b1`  |
| 2657   | Layout 1             | `08c7719ee2b1`  |
| 2649   | Layout 1             | `08c7719ee2b1`  |
| 2644   | Layout 1             | `08c7719ee2b1`  |
| 2637   | Layout 1             | `08c7719ee2b1`  |
| 2629   | Layout 1             | `08c7719ee2b1`  |
| 2619   | Layout 1             | `08c7719ee2b1`  |
| 2612   | Layout 1             | `08c7719ee2b1`  |
| 2606   | Layout 1             | `08c7719ee2b1`  |
| 2602   | Layout 1             | `08c7719ee2b1`  |
| 2601   | Layout 1             | `08c7719ee2b1`  |
| 2592   | Layout 1             | `08c7719ee2b1`  |
| 2583   | Layout 1             | `08c7719ee2b1`  |
| 2575   | Layout 1             | `08c7719ee2b1`  |
| 2567   | Layout 1             | `08c7719ee2b1`  |
| 2560   | Layout 1             | `08c7719ee2b1`  |
| 2553   | Layout 1             | `08c7719ee2b1`  |
| 2545   | Layout 1             | `08c7719ee2b1`  |
| 2538   | Layout 1             | `08c7719ee2b1`  |
| 2529   | Layout 1             | `08c7719ee2b1`  |
| 2519   | Layout 1             | `08c7719ee2b1`  |
| 2513   | Layout 1             | `08c7719ee2b1`  |
| 2510   | Layout 1             | `08c7719ee2b1`  |
| 2507   | Layout 1             | `08c7719ee2b1`  |
| 2503   | Layout 1             | `08c7719ee2b1`  |
| 2498   | Layout 1             | `08c7719ee2b1`  |
| 2492   | Layout 1             | `08c7719ee2b1`  |
| 2487   | Layout 1             | `08c7719ee2b1`  |
| 2480   | Layout 1             | `08c7719ee2b1`  |
| 2474   | Layout 1             | `08c7719ee2b1`  |
| 2468   | Layout 1             | `08c7719ee2b1`  |
| 2460   | Layout 1             | `08c7719ee2b1`  |
| 2453   | Layout 1             | `08c7719ee2b1`  |
| 2444   | Layout 1             | `08c7719ee2b1`  |
| 2438   | Layout 1             | `08c7719ee2b1`  |
| 2434   | Layout 1             | `08c7719ee2b1`  |
| 2429   | Layout 1             | `08c7719ee2b1`  |
| 2421   | Layout 1             | `08c7719ee2b1`  |
| 2414   | Layout 1             | `08c7719ee2b1`  |
| 2407   | Layout 1             | `08c7719ee2b1`  |
| 2401   | Layout 1             | `08c7719ee2b1`  |
| 2397   | Layout 1             | `08c7719ee2b1`  |
| 2393   | Layout 1             | `08c7719ee2b1`  |
| 2384   | Layout 1             | `08c7719ee2b1`  |
| 2378   | Layout 1             | `08c7719ee2b1`  |
| 2372   | Layout 1             | `08c7719ee2b1`  |
| 2358   | Layout 1             | `08c7719ee2b1`  |
| 2352   | Layout 1             | `08c7719ee2b1`  |
| 2347   | Layout 1             | `08c7719ee2b1`  |
| 2343   | Layout 1             | `08c7719ee2b1`  |
| 2335   | Layout 1             | `08c7719ee2b1`  |
| 2327   | Layout 1             | `08c7719ee2b1`  |
| 2324   | Layout 1             | `08c7719ee2b1`  |
| 2319   | Layout 1             | `08c7719ee2b1`  |
| 2313   | Layout 1             | `08c7719ee2b1`  |
| 2308   | Layout 1             | `08c7719ee2b1`  |
| 2302   | Layout 1             | `08c7719ee2b1`  |
| 2295   | Layout 1             | `08c7719ee2b1`  |
| 2290   | Layout 1             | `08c7719ee2b1`  |
| 2284   | Layout 1             | `08c7719ee2b1`  |
| 2276   | Layout 1             | `08c7719ee2b1`  |
| 2269   | Layout 1             | `08c7719ee2b1`  |
| 2259   | Layout 1             | `08c7719ee2b1`  |
| 2250   | Layout 1             | `08c7719ee2b1`  |
| 2243   | Layout 1             | `08c7719ee2b1`  |
| 2235   | Layout 1             | `08c7719ee2b1`  |
| 2229   | Layout 1             | `08c7719ee2b1`  |
| 2224   | Layout 1             | `08c7719ee2b1`  |
| 2218   | Layout 1             | `08c7719ee2b1`  |
| 2215   | Layout 1             | `08c7719ee2b1`  |
| 2207   | Layout 1             | `08c7719ee2b1`  |
| 2203   | Layout 1             | `08c7719ee2b1`  |
| 2196   | Layout 1             | `08c7719ee2b1`  |
| 2192   | Layout 1             | `08c7719ee2b1`  |
| 2189   | Layout 1             | `08c7719ee2b1`  |
| 2183   | Layout 1             | `08c7719ee2b1`  |
| 2179   | Layout 1             | `08c7719ee2b1`  |
| 2171   | Layout 1             | `08c7719ee2b1`  |
| 2163   | Layout 1             | `08c7719ee2b1`  |
| 2156   | Layout 1             | `08c7719ee2b1`  |
| 2151   | Layout 1             | `08c7719ee2b1`  |
| 2147   | Layout 1             | `08c7719ee2b1`  |
| 2142   | Layout 1             | `08c7719ee2b1`  |
| 2138   | Layout 1             | `08c7719ee2b1`  |
| 2134   | Layout 1             | `08c7719ee2b1`  |
| 2130   | Layout 1             | `08c7719ee2b1`  |
| 2122   | Layout 1             | `08c7719ee2b1`  |
| 2107   | Layout 1             | `08c7719ee2b1`  |
| 2098   | Layout 1             | `08c7719ee2b1`  |
| 2089   | Layout 1             | `08c7719ee2b1`  |
| 2081   | Layout 1             | `08c7719ee2b1`  |
| 2073   | Layout 1             | `08c7719ee2b1`  |
| 2067   | Layout 1             | `08c7719ee2b1`  |
| 2063   | Layout 1             | `08c7719ee2b1`  |
| 2059   | Layout 1             | `08c7719ee2b1`  |
| 2052   | Layout 1             | `08c7719ee2b1`  |
| 2044   | Layout 1             | `08c7719ee2b1`  |
| 2039   | Layout 1             | `08c7719ee2b1`  |
| 2032   | Layout 1             | `08c7719ee2b1`  |
| 2025   | Layout 1             | `08c7719ee2b1`  |
| 2011   | Layout 1             | `08c7719ee2b1`  |
| 2005   | Layout 1             | `08c7719ee2b1`  |
| 2000   | Layout 1             | `08c7719ee2b1`  |
| 1996   | Layout 1             | `08c7719ee2b1`  |
| 1991   | Layout 1             | `08c7719ee2b1`  |
| 1985   | Layout 1             | `08c7719ee2b1`  |
| 1980   | Layout 1             | `08c7719ee2b1`  |
| 1969   | Layout 1             | `08c7719ee2b1`  |
| 1964   | Layout 1             | `08c7719ee2b1`  |
| 1958   | Layout 1             | `08c7719ee2b1`  |
| 1950   | Layout 1             | `08c7719ee2b1`  |
| 1945   | Layout 1             | `08c7719ee2b1`  |
| 1937   | Layout 1             | `08c7719ee2b1`  |
| 1933   | Layout 1             | `08c7719ee2b1`  |
| 1927   | Layout 1             | `08c7719ee2b1`  |
| 1921   | Layout 1             | `08c7719ee2b1`  |
| 1914   | Layout 1             | `08c7719ee2b1`  |
| 1908   | Layout 1             | `08c7719ee2b1`  |
| 1897   | Layout 1             | `08c7719ee2b1`  |
| 1892   | Layout 1             | `08c7719ee2b1`  |
| 1886   | Layout 1             | `08c7719ee2b1`  |
| 1881   | Layout 1             | `08c7719ee2b1`  |
| 1871   | Layout 1             | `08c7719ee2b1`  |
| 1866   | Layout 1             | `08c7719ee2b1`  |
| 1862   | Layout 1             | `08c7719ee2b1`  |
| 1854   | Layout 1             | `08c7719ee2b1`  |
| 1846   | Layout 1             | `08c7719ee2b1`  |
| 1838   | Layout 1             | `08c7719ee2b1`  |
| 1832   | Layout 1             | `08c7719ee2b1`  |
| 1826   | Layout 1             | `08c7719ee2b1`  |
| 1822   | Layout 1             | `08c7719ee2b1`  |
| 1818   | Layout 1             | `08c7719ee2b1`  |
| 1804   | Layout 1             | `08c7719ee2b1`  |
| 1794   | Layout 1             | `08c7719ee2b1`  |
| 1790   | Layout 1             | `08c7719ee2b1`  |
| 1784   | Layout 1             | `08c7719ee2b1`  |
| 1774   | Layout 1             | `08c7719ee2b1`  |
| 1771   | Layout 1             | `08c7719ee2b1`  |
| 1762   | Layout 1             | `08c7719ee2b1`  |
| 1759   | Layout 1             | `08c7719ee2b1`  |
| 1754   | Layout 1             | `08c7719ee2b1`  |
| 1749   | Layout 1             | `08c7719ee2b1`  |
| 1743   | Layout 1             | `08c7719ee2b1`  |
| 1737   | Layout 1             | `08c7719ee2b1`  |
| 1731   | Layout 1             | `08c7719ee2b1`  |
| 1725   | Layout 1             | `08c7719ee2b1`  |
| 1717   | Layout 1             | `08c7719ee2b1`  |
| 1710   | Layout 1             | `08c7719ee2b1`  |
| 1704   | Layout 1             | `08c7719ee2b1`  |
| 1698   | Layout 1             | `08c7719ee2b1`  |
| 1690   | Layout 1             | `08c7719ee2b1`  |
| 1685   | Layout 1             | `08c7719ee2b1`  |
| 1680   | Layout 1             | `08c7719ee2b1`  |
| 1674   | Layout 1             | `08c7719ee2b1`  |
| 1668   | Layout 1             | `08c7719ee2b1`  |
| 1659   | Layout 1             | `08c7719ee2b1`  |
| 1649   | Layout 1             | `08c7719ee2b1`  |
| 1642   | Layout 1             | `08c7719ee2b1`  |
| 1636   | Layout 1             | `08c7719ee2b1`  |
| 1628   | Layout 1             | `08c7719ee2b1`  |
| 1622   | Layout 1             | `08c7719ee2b1`  |
| 1614   | Layout 1             | `08c7719ee2b1`  |
| 1608   | Layout 1             | `08c7719ee2b1`  |
| 1602   | Layout 1             | `08c7719ee2b1`  |
| 1598   | Layout 1             | `08c7719ee2b1`  |
| 1594   | Layout 1             | `08c7719ee2b1`  |
| 1590   | Layout 1             | `08c7719ee2b1`  |
| 1587   | Layout 1             | `08c7719ee2b1`  |
| 1584   | Layout 1             | `08c7719ee2b1`  |
| 1579   | Layout 1             | `08c7719ee2b1`  |
| 1572   | Layout 1             | `08c7719ee2b1`  |
| 1565   | Layout 1             | `08c7719ee2b1`  |
| 1559   | Layout 1             | `08c7719ee2b1`  |
| 1554   | Layout 1             | `08c7719ee2b1`  |
| 1547   | Layout 1             | `08c7719ee2b1`  |
| 1537   | Layout 1             | `08c7719ee2b1`  |
| 1529   | Layout 1             | `08c7719ee2b1`  |
| 1524   | Layout 1             | `08c7719ee2b1`  |
| 1519   | Layout 1             | `08c7719ee2b1`  |
| 1509   | Layout 1             | `08c7719ee2b1`  |
| 1506   | Layout 1             | `08c7719ee2b1`  |
| 1504   | Layout 1             | `08c7719ee2b1`  |
| 1500   | Layout 1             | `08c7719ee2b1`  |
| 1493   | Layout 1             | `08c7719ee2b1`  |
| 1489   | Layout 1             | `08c7719ee2b1`  |
| 1485   | Layout 1             | `08c7719ee2b1`  |
| 1481   | Layout 1             | `08c7719ee2b1`  |
| 1474   | Layout 1             | `08c7719ee2b1`  |
| 1466   | Layout 1             | `08c7719ee2b1`  |
| 1462   | Layout 1             | `08c7719ee2b1`  |
| 1459   | Layout 1             | `08c7719ee2b1`  |
| 1453   | Layout 1             | `08c7719ee2b1`  |
| 1450   | Layout 1             | `08c7719ee2b1`  |
| 1445   | Layout 1             | `08c7719ee2b1`  |
| 1439   | Layout 1             | `08c7719ee2b1`  |
| 1433   | Layout 1             | `08c7719ee2b1`  |
| 1430   | Layout 1             | `08c7719ee2b1`  |
| 1426   | Layout 1             | `08c7719ee2b1`  |
| 1421   | Layout 1             | `08c7719ee2b1`  |
| 1417   | Layout 1             | `08c7719ee2b1`  |
| 1416   | Layout 1             | `08c7719ee2b1`  |
| 1409   | Layout 1             | `08c7719ee2b1`  |
| 1405   | Layout 1             | `08c7719ee2b1`  |
| 1401   | Layout 1             | `08c7719ee2b1`  |
| 1396   | Layout 1             | `08c7719ee2b1`  |
| 1391   | Layout 1             | `08c7719ee2b1`  |
| 1390   | Layout 1             | `08c7719ee2b1`  |
| 1386   | Layout 1             | `08c7719ee2b1`  |
| 1381   | Layout 1             | `08c7719ee2b1`  |
| 1379   | Layout 1             | `08c7719ee2b1`  |
| 1372   | Layout 1             | `08c7719ee2b1`  |
| 1366   | Layout 1             | `08c7719ee2b1`  |
| 1364   | Layout 1             | `08c7719ee2b1`  |
| 1363   | Layout 1             | `08c7719ee2b1`  |
| 1360   | Layout 1             | `08c7719ee2b1`  |
| 1358   | Layout 1             | `08c7719ee2b1`  |
| 1355   | Layout 1             | `08c7719ee2b1`  |
| 1351   | Layout 1             | `08c7719ee2b1`  |
| 1348   | Layout 1             | `08c7719ee2b1`  |
| 1346   | Layout 1             | `08c7719ee2b1`  |
| 1341   | Layout 1             | `08c7719ee2b1`  |
| 1340   | Layout 1             | `08c7719ee2b1`  |
| 1338   | Layout 1             | `08c7719ee2b1`  |
| 1335   | Layout 1             | `08c7719ee2b1`  |
| 1333   | Layout 1             | `08c7719ee2b1`  |
| 1329   | Layout 1             | `08c7719ee2b1`  |
| 1327   | Layout 1             | `08c7719ee2b1`  |
| 1324   | Layout 1             | `08c7719ee2b1`  |
| 1321   | Layout 1             | `08c7719ee2b1`  |
| 1319   | Layout 1             | `08c7719ee2b1`  |
| 1318   | Layout 1             | `08c7719ee2b1`  |
| 1316   | Layout 1             | `08c7719ee2b1`  |
| 1313   | Layout 1             | `08c7719ee2b1`  |
| 1311   | Layout 1             | `08c7719ee2b1`  |
| 1309   | Layout 1             | `08c7719ee2b1`  |
| 1304   | Layout 1             | `08c7719ee2b1`  |
| 1292   | Layout 1             | `08c7719ee2b1`  |
| 1286   | Layout 1             | `08c7719ee2b1`  |
| 1280   | Layout 1             | `08c7719ee2b1`  |
| 1276   | No documented layout | `08c7719ee2b1`  |
| 1267   | No documented layout | `08c7719ee2b1`  |
| 1261   | No documented layout | `08c7719ee2b1`  |
| 1256   | No documented layout | `08c7719ee2b1`  |
| 1250   | No documented layout | `08c7719ee2b1`  |
| 1246   | No documented layout | `08c7719ee2b1`  |
| 1239   | No documented layout | `08c7719ee2b1`  |
| 1230   | No documented layout | `08c7719ee2b1`  |
| 1226   | No documented layout | `08c7719ee2b1`  |
| 1220   | No documented layout | `08c7719ee2b1`  |
| 1217   | No documented layout | `08c7719ee2b1`  |
| 1211   | No documented layout | `08c7719ee2b1`  |
| 1210   | No documented layout | `08c7719ee2b1`  |
| 1208   | No documented layout | `08c7719ee2b1`  |
| 1203   | No documented layout | `08c7719ee2b1`  |
| 1197   | No documented layout | `08c7719ee2b1`  |
| 1194   | No documented layout | `08c7719ee2b1`  |
| 1192   | No documented layout | `08c7719ee2b1`  |
| 1187   | No documented layout | `08c7719ee2b1`  |
| 1183   | No documented layout | `08c7719ee2b1`  |
| 1177   | No documented layout | `08c7719ee2b1`  |
| 1173   | No documented layout | `08c7719ee2b1`  |
| 1167   | No documented layout | `08c7719ee2b1`  |
| 1164   | No documented layout | `08c7719ee2b1`  |
| 1156   | No documented layout | `08c7719ee2b1`  |
| 1149   | No documented layout | `08c7719ee2b1`  |
| 1144   | No documented layout | `08c7719ee2b1`  |
| 1137   | No documented layout | `08c7719ee2b1`  |
| 1132   | No documented layout | `08c7719ee2b1`  |
| 1127   | No documented layout | `08c7719ee2b1`  |
| 1122   | No documented layout | `08c7719ee2b1`  |
| 1118   | No documented layout | `08c7719ee2b1`  |
| 1114   | No documented layout | `08c7719ee2b1`  |
| 1109   | No documented layout | `08c7719ee2b1`  |
| 1102   | No documented layout | `08c7719ee2b1`  |
| 1096   | No documented layout | `08c7719ee2b1`  |
| 1088   | No documented layout | `08c7719ee2b1`  |
| 1081   | No documented layout | `08c7719ee2b1`  |
| 1076   | No documented layout | `08c7719ee2b1`  |
| 1069   | No documented layout | `08c7719ee2b1`  |
| 1064   | No documented layout | `08c7719ee2b1`  |
| 1058   | No documented layout | `08c7719ee2b1`  |
| 1051   | No documented layout | `08c7719ee2b1`  |
| 1044   | No documented layout | `08c7719ee2b1`  |
| 1036   | No documented layout | `08c7719ee2b1`  |
| 1026   | No documented layout | `08c7719ee2b1`  |
| 1016   | No documented layout | `08c7719ee2b1`  |
| 1009   | No documented layout | `08c7719ee2b1`  |
| 1005   | No documented layout | `08c7719ee2b1`  |
| 1000   | No documented layout | `08c7719ee2b1`  |
| 998    | No documented layout | `08c7719ee2b1`  |
| 990    | No documented layout | `08c7719ee2b1`  |
| 979    | No documented layout | `08c7719ee2b1`  |
| 972    | No documented layout | `08c7719ee2b1`  |
| 963    | No documented layout | `08c7719ee2b1`  |
| 955    | No documented layout | `08c7719ee2b1`  |
| 946    | No documented layout | `08c7719ee2b1`  |
| 938    | No documented layout | `08c7719ee2b1`  |
| 927    | No documented layout | `08c7719ee2b1`  |
| 911    | No documented layout | `08c7719ee2b1`  |
| 904    | No documented layout | `08c7719ee2b1`  |
| 899    | No documented layout | `08c7719ee2b1`  |
| 894    | No documented layout | `08c7719ee2b1`  |
| 885    | No documented layout | `08c7719ee2b1`  |
| 879    | No documented layout | `08c7719ee2b1`  |
| 872    | No documented layout | `08c7719ee2b1`  |
| 864    | No documented layout | `08c7719ee2b1`  |
| 855    | No documented layout | `08c7719ee2b1`  |
| 853    | No documented layout | `08c7719ee2b1`  |
| 845    | No documented layout | `08c7719ee2b1`  |
| 837    | No documented layout | `08c7719ee2b1`  |
| 829    | No documented layout | `08c7719ee2b1`  |
| 822    | No documented layout | `08c7719ee2b1`  |
| 814    | No documented layout | `08c7719ee2b1`  |
| 805    | No documented layout | `08c7719ee2b1`  |
| 794    | No documented layout | `08c7719ee2b1`  |
| 787    | No documented layout | `08c7719ee2b1`  |
| 780    | No documented layout | `08c7719ee2b1`  |
| 771    | No documented layout | `08c7719ee2b1`  |
| 760    | No documented layout | `08c7719ee2b1`  |
| 748    | No documented layout | `08c7719ee2b1`  |
| 741    | No documented layout | `08c7719ee2b1`  |
| 736    | No documented layout | `08c7719ee2b1`  |
| 731    | No documented layout | `08c7719ee2b1`  |
| 723    | No documented layout | `08c7719ee2b1`  |
| 711    | No documented layout | `08c7719ee2b1`  |
| 707    | No documented layout | `08c7719ee2b1`  |
| 697    | No documented layout | `08c7719ee2b1`  |
| 689    | No documented layout | `08c7719ee2b1`  |
| 683    | No documented layout | `08c7719ee2b1`  |
| 678    | No documented layout | `08c7719ee2b1`  |
| 670    | No documented layout | `08c7719ee2b1`  |
| 661    | No documented layout | `08c7719ee2b1`  |
| 656    | No documented layout | `08c7719ee2b1`  |
| 652    | No documented layout | `08c7719ee2b1`  |
| 643    | No documented layout | `08c7719ee2b1`  |
| 637    | No documented layout | `08c7719ee2b1`  |
| 630    | No documented layout | `08c7719ee2b1`  |
| 627    | No documented layout | `08c7719ee2b1`  |
| 621    | No documented layout | `08c7719ee2b1`  |
| 617    | No documented layout | `08c7719ee2b1`  |
| 615    | No documented layout | `08c7719ee2b1`  |
| 606    | No documented layout | `08c7719ee2b1`  |
| 599    | No documented layout | `08c7719ee2b1`  |
| 592    | No documented layout | `08c7719ee2b1`  |
| 586    | No documented layout | `08c7719ee2b1`  |
| 577    | No documented layout | `08c7719ee2b1`  |
| 569    | No documented layout | `08c7719ee2b1`  |
| 561    | No documented layout | `08c7719ee2b1`  |
| 554    | No documented layout | `08c7719ee2b1`  |
| 542    | No documented layout | `08c7719ee2b1`  |
| 532    | No documented layout | `08c7719ee2b1`  |
| 531    | No documented layout | `08c7719ee2b1`  |
| 526    | No documented layout | `08c7719ee2b1`  |
| 521    | No documented layout | `08c7719ee2b1`  |
| 517    | No documented layout | `08c7719ee2b1`  |
| 510    | No documented layout | `08c7719ee2b1`  |
| 508    | No documented layout | `08c7719ee2b1`  |
| 504    | No documented layout | `08c7719ee2b1`  |
| 497    | No documented layout | `08c7719ee2b1`  |
| 491    | No documented layout | `08c7719ee2b1`  |
| 485    | No documented layout | `08c7719ee2b1`  |
| 478    | No documented layout | `08c7719ee2b1`  |
| 472    | No documented layout | `08c7719ee2b1`  |
| 466    | No documented layout | `08c7719ee2b1`  |
| 457    | No documented layout | `08c7719ee2b1`  |
| 452    | No documented layout | `08c7719ee2b1`  |
| 449    | No documented layout | `08c7719ee2b1`  |
| 435    | No documented layout | `08c7719ee2b1`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                                          |
| ------------------------- | -------- | ----------------------------------------------------------------------------- |
| `itemmaingroup.bss`       | Optional | The product and luck drop groups                                              |
| `itemsubgroup.dbss`       | Optional | The items of those groups' subgroups                                          |
| `itemsubgroupoffset.dbss` | Optional | Index into `itemsubgroup.dbss`                                                |
| `languagedata_en.loc`     | Optional | Exchange names and descriptions (type 24), item names (type 0), character names (type 6) |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `craft_character_key` to a u32.

### File Layout

| Offset              | Type         | Field              | Notes                                                    |
| ------------------- | ------------ | ------------------ | -------------------------------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                                             |
| `+0x04`             | u32          | count              | Number of rows; `13,848` on client 3474                  |
| `+0x08`             | Row[count]   | rows               | Variable-size rows, back to back; see Row                |
| `rows+0x00`         | String Table | string_table       | See String Table                                         |
| `string_table+0x00` | u32          | string_table_start | Offset of `string_count`, where the rows end             |
| `string_table+0x04` | u32          | zero               | Always `0`                                               |

Walking `count` rows ends exactly at `string_table_start`. The rows are not sorted by key: the file opens with key 965007.

### Row (variable: 198 bytes + materials and lists)

Row counts in the Notes column are from client 3474.

| Offset                        | Type                        | Field                  | Notes                                                                                    |
| ----------------------------- | --------------------------- | ---------------------- | ---------------------------------------------------------------------------------------- |
| `+0x00`                       | u32                         | key                    | Exchange key; unique, `5,001` to `965,010` (client 3474)                                 |
| `+0x04`                       | u32                         | key_dup                | Equals `key` on every row                                                                |
| `+0x08`                       | u8                          | is_blocked_npc_work    | `0` on every row, see Field Names                                                                                     |
| `+0x09`                       | u8                          | exchange_type          | See [Exchange Types](#exchange-types)                                                    |
| `+0x0A`                       | Material                    | crafting_recipe_item   | All `0` on every row |
| `+0x16`                       | Material                    | public_need_item       | All `0` on every row |
| `+0x22`                       | Material                    | private_need_item      | All `0` on every row |
| `+0x2E`                       | u32                         | material_count         | `0` to `6`                                                                               |
| `+0x32`                       | Material[material_count]    | materials              | The items the exchange uses up; see Material                                             |
| `materials+0x00`              | Material                    | source_item            | Copy of the first material on every row that has one; all zero on the 1,214 rows without (client 3474) |
| `materials+0x0C`              | u8                          | product_category       | See [Product Categories](#product-categories)                                            |
| `materials+0x0D`              | i32                         | product_exp_skill_point | `0` on every row |
| `materials+0x11`              | i64                         | exp                    | `0` on every row |
| `materials+0x19`              | u64                         | product_time           | Work time in milliseconds; the worker windows show it divided by 1,000 as the workload   |
| `materials+0x21`              | i16                         | using_endurance        | `0` on every row |
| `materials+0x23`              | u32                         | product_drop_key       | [`itemmaingroup.bss`](itemmaingroup_bss.md) group the exchange hands out; `0` on 223 Gamble rows |
| `materials+0x27`              | u32                         | luck_drop_key          | `itemmaingroup.bss` group of the worker luck drop; set on 414 rows, all worker rows      |
| `materials+0x2B`              | u32                         | craft_character_key    | Character that stands for the work in progress (`9097` "Galley under Construction"); set on 48 rows |
| `materials+0x2F`              | u32                         | icon_ref               | String table index of the icon path under `ui_texture/icon/`; `0` (empty) on most rows   |
| `materials+0x33`              | u32                         | description_ref        | String table index of the Korean name the work windows show                              |
| `materials+0x37`              | u32                         | detail_description_ref | String table index of the Korean description                                             |
| `materials+0x3B`              | i32[15]                     | life_level_condition   | `0` on every row |
| `materials+0x77`              | u8                          | work_ani_type          | Worker animation; see [Work Animations](#work-animations)                                |
| `materials+0x78`              | i32                         | dynamic_enchant_level_index | `-1` on every row. The `ItemIndex0` to `5` slot whose enchant level is dynamic |
| `materials+0x7C`              | u64                         | repeat_group_key_count | `2` on the 915 rows with a repeat group, else `0` (client 3474) |
| `materials+0x84`              | u16[repeat_group_key_count] | repeat_group_keys      | `0`, then the repeat group (`5001` to `5004`, `9001` to `9006`). The `0` has no meaning, see Field Names |
| `repeat_group_keys+0x00`      | i32                         | daily_working_count    | Daily limit of the work. `0` for none, set on 29 Guild Crafting rows |
| `repeat_group_keys+0x04`      | i32                         | first_working_index    | `-1` for none. `1` on keys 7901 and 7927 only (client 3474) |
| `repeat_group_keys+0x08`      | u32                         | contents_group_count   | `1` to `7` |
| `repeat_group_keys+0x0C`      | u32[contents_group_count]   | contents_group_hashes  | One hash per contents group key, as in [`characterstatic.dbss`](../dbss/characterstatic_dbss.md). All 16,145 resolve (client 3474) |
| `contents_group_hashes+0x00`  | u32                         | text_no                | `0` on every row, see Field Names |

### Material (12 bytes)

| Offset  | Type | Field    | Notes                                                       |
| ------- | ---- | -------- | ----------------------------------------------------------- |
| `+0x00` | u32  | item_key | Item key: `enchant_level << 24 \| item_id`                  |
| `+0x04` | u64  | count    | Number of items                                             |

On client 3474 the 13,848 rows hold 20,215 materials, and 54 of them carry an enchant level (`10`). Row 5026 (Azwell Longsword) uses Steel x5, Pure Copper Crystal x1, Fine Tough Hide x1 and Black Stone Powder x5.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                         |
| ------- | ------------------ | ------------ | --------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `3,180` on client 3474     |
| `+0x04` | pstr[string_count] | strings      | String `0` is empty; icon paths are not wide  |

The table has the shape of the [`itemmaingroup.bss` String Table](itemmaingroup_bss.md#string-table-variable-4-bytes--strings). Rows share entries: every row whose name repeats another's points at the same index.

## Layout 2

`craft_character_key` is a u16.

### Row (variable: 196 bytes + materials and lists)

| Offset                        | Type                        | Field                  | Notes                                                                                    |
| ----------------------------- | --------------------------- | ---------------------- | ---------------------------------------------------------------------------------------- |
| `+0x00`                       | u32                         | key | |
| `+0x04`                       | u32                         | key_dup | |
| `+0x08`                       | u8                          | is_blocked_npc_work | |
| `+0x09`                       | u8                          | exchange_type | |
| `+0x0A`                       | Material                    | crafting_recipe_item   | |
| `+0x16`                       | Material                    | public_need_item       | |
| `+0x22`                       | Material                    | private_need_item      | |
| `+0x2E`                       | u32                         | material_count | |
| `+0x32`                       | Material[material_count]    | materials | |
| `materials+0x00`              | Material                    | source_item | |
| `materials+0x0C`              | u8                          | product_category | |
| `materials+0x0D`              | i32                         | product_exp_skill_point | |
| `materials+0x11`              | i64                         | exp                    | |
| `materials+0x19`              | u64                         | product_time | |
| `materials+0x21`              | i16                         | using_endurance        | |
| `materials+0x23`              | u32                         | product_drop_key | |
| `materials+0x27`              | u32                         | luck_drop_key | |
| `materials+0x2B`              | u16                         | craft_character_key | |
| `materials+0x2D`              | u32                         | icon_ref | |
| `materials+0x31`              | u32                         | description_ref | |
| `materials+0x35`              | u32                         | detail_description_ref | |
| `materials+0x39`              | i32[15]                     | life_level_condition   | |
| `materials+0x75`              | u8                          | work_ani_type | |
| `materials+0x76`              | i32                         | dynamic_enchant_level_index | |
| `materials+0x7A`              | u64                         | repeat_group_key_count | |
| `materials+0x82`              | u16[repeat_group_key_count] | repeat_group_keys      | |
| `repeat_group_keys+0x00`      | i32                         | daily_working_count    | |
| `repeat_group_keys+0x04`      | i32                         | first_working_index    | |
| `repeat_group_keys+0x08`      | u32                         | contents_group_count   | |
| `repeat_group_keys+0x0C`      | u32[contents_group_count]   | contents_group_hashes  | |
| `contents_group_hashes+0x00`  | u32                         | text_no                | |

## Layout 1

Layout 1 stores `key`, `key_dup` and both drop keys as u16, so the row head is 4 bytes and the drop keys 4 bytes shorter. Only the Row differs from Layout 2. On client 2717 the keys run up to `65,535`, the u16 limit, and client 2726 has 226 keys above it.

The `ItemExchangeSource` sheet of the version 1784 server datasheets has a row for each of the 7,053 keys of client 1784. Read with this layout, `exchange_type`, `product_category`, `luck_drop_key`, `craft_character_key`, `repeat_group_keys`, `daily_working_count` and `first_working_index` match the sheet on all 7,053 rows, `product_time` on 7,051. `product_drop_key` matches `ItemDropID` on 6,890: the 163 misses are all the Gamble rows the file leaves at `0`.

### Row (variable: 188 bytes + materials and lists)

| Offset                        | Type                        | Field                  | Notes                         |
| ----------------------------- | --------------------------- | ---------------------- | ----------------------------- |
| `+0x00`                       | u16                         | key                    | `7,053` rows (client 1784)    |
| `+0x02`                       | u16                         | key_dup                |                               |
| `+0x04`                       | u8                          | is_blocked_npc_work    |                               |
| `+0x05`                       | u8                          | exchange_type          |                               |
| `+0x06`                       | Material                    | crafting_recipe_item   | |
| `+0x12`                       | Material                    | public_need_item       | |
| `+0x1E`                       | Material                    | private_need_item      | |
| `+0x2A`                       | u32                         | material_count         |                               |
| `+0x2E`                       | Material[material_count]    | materials              |                               |
| `materials+0x00`              | Material                    | source_item            |                               |
| `materials+0x0C`              | u8                          | product_category       |                               |
| `materials+0x0D`              | i32                         | product_exp_skill_point | |
| `materials+0x11`              | i64                         | exp                    | |
| `materials+0x19`              | u64                         | product_time           |                               |
| `materials+0x21`              | i16                         | using_endurance        | |
| `materials+0x23`              | u16                         | product_drop_key       |                               |
| `materials+0x25`              | u16                         | luck_drop_key          |                               |
| `materials+0x27`              | u16                         | craft_character_key    |                               |
| `materials+0x29`              | u32                         | icon_ref               |                               |
| `materials+0x2D`              | u32                         | description_ref        |                               |
| `materials+0x31`              | u32                         | detail_description_ref |                               |
| `materials+0x35`              | i32[15]                     | life_level_condition   | |
| `materials+0x71`              | u8                          | work_ani_type          |                               |
| `materials+0x72`              | i32                         | dynamic_enchant_level_index | |
| `materials+0x76`              | u64                         | repeat_group_key_count | |
| `materials+0x7E`              | u16[repeat_group_key_count] | repeat_group_keys      | |
| `repeat_group_keys+0x00`      | i32                         | daily_working_count    | |
| `repeat_group_keys+0x04`      | i32                         | first_working_index    | |
| `repeat_group_keys+0x08`      | u32                         | contents_group_count   | |
| `repeat_group_keys+0x0C`      | u32[contents_group_count]   | contents_group_hashes  | |
| `contents_group_hashes+0x00`  | u32                         | text_no                | |

## Exchange Types

`exchange_type` values, named after the 2016 `gc::ItemExchangeType::Type` enum (the client Lua of client 3474 has no copy). Rows on client 3474:

| Value | 2016 name            | Rows   | Content on client 3474                                                       |
| ----- | -------------------- | ------ | ---------------------------------------------------------------------------- |
| 3     | Gamble               | 10,001 | One material and a product group: items the player opens (Flameblade's Hardcore Box, outfit sets, Reward Bundle of Regret); `product_time` is `1000` |
| 4     | Plant                | 498    | Worker production at nodes (keys 40001 to 45019); the `plantexchangegroup.bss` exchanges |
| 5     | NonRecipeCraft       | 2,558  | House crafting (5026 Azwell Longsword); 2,364 of the 2,405 `houseinforeceipe.dbss` exchange keys |
| 6     | LargeCraft           | 19     | Ship and wagon registrations built in a house                                |
| 8     | GuildHouseLargeCraft | 29     | Guild Crafting (`[길드]` names, keys 7901 to 9776)                            |
| 9     | Garden               | 733    | Crops (keys 57001 to 58000), no materials                                    |
| 10    | GardenManage         | 10     | Keys 28023 to 28032, no materials and a `product_time` of `0`                |

The 2016 enum also has 0 Undefined, 1 Recipe, 2 Disassemble and 7 Improved; no row uses them.

## Product Categories

`product_category` values, named after `CppEnums.ProductCategory` in the client Lua (`global_define_cpp_enum.luac`, client 3474). The worker windows (`panel_worldmap_housecraft_renew.luac`) pass the row's `_productCategory` to the worker list to rate each worker's work speed.

| Value | Lua name        | Rows on client 3474                           |
| ----- | --------------- | --------------------------------------------- |
| 2     | Farm            | 508: the Plant and GardenManage rows          |
| 3     | Mine            | 10,734: the Gamble and Garden rows            |
| 5     | UseRecipe       | 2,558: the NonRecipeCraft rows                |
| 8     | LargeCraft      | 48: the LargeCraft and GuildHouseLargeCraft rows |

## Work Animations

`work_ani_type` values, named after the 2016 `gc::EWorkAniType` enum. Value 9 is the enum's `eWorkAniType_Count`, the value of every row whose sheet cell is empty (see Field Names).

| Value | 2016 name    | Rows on client 3474 |
| ----- | ------------ | ------------------- |
| 0     | Mining       | 262                 |
| 1     | Gather       | 64                  |
| 2     | Cultivation  | 66                  |
| 3     | Logging      | 66                  |
| 4     | Making       | 2,472               |
| 6     | Hide         | 180                 |
| 8     | Breeding     | 4                   |
| 9     | (none)       | 10,734              |

## Notes

- The exchange name and description are in LOC type 24 as well, keyed by `key` (`str_id4` `0` the name, `1` the description). On client 3474 the 3,104 rows with a Korean name all have a LOC type 24 name, and no other row has one.
- Every `plantexchangegroup.bss` exchange key (`+0x06`) is a key here: on client 3474 all 403 keys are Plant rows, and each one's `product_drop_key` is an `itemmaingroup.bss` group. 335 of them set `luck_drop_key`. Production key 1928 points at exchange 42356 (Lumbering), which drops group 42356 and luck group 44961.
- Every `houseinforeceipe.dbss` level key and every `guildmanufacture.dbss` `exchange_item_key` is a key here. On client 3474 the 2,405 distinct house keys are 2,364 NonRecipeCraft, 19 LargeCraft and 22 GuildHouseLargeCraft rows, and the 16 guild keys are GuildHouseLargeCraft rows.
- Three tables link to rows here without opening this file: the `plantexchangegroup.bss` Exchange column, the `houseinforeceipe.dbss` Exchanges column and the `guildmanufacture.dbss` Exchange Key column show each key as `Name (key)` and open its row. They read the name from LOC type 24, else from the `EXCHANGE_NAME_KR` lookup index, which holds every key with its Korean name (see `docs/handler.md`). The product items of the Plant rows reach `plantexchangegroup.bss` and `plantzone.dbss` through the `PRODUCTION_ITEMS` index, and their luck items reach `plantexchangegroup.bss` through `PRODUCTION_LUCK_ITEMS`.
- On client 3474 every non-zero `product_drop_key` (13,625) and `luck_drop_key` (414) is an `itemmaingroup.bss` group.
- The client Lua reads the row through an exchange wrapper: `getDescription()` and `getDetailDescription()` give the two texts, `getIcon()` the icon path (`"icon/" .. path`), and `_productTime / 1000` the workload (`panel_worldmap_housecraft_renew.luac`, client 3474).

## Field Names

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::ItemExchangeSourceStaticStatus` holds `_key` (u16), `_isBlockedNpcWork`, `_itemExchangeType`, three item slots (`_recipeItem`, `_publicNeedItem`, `_privateNeedItem`; each an item key and an i64 count), the material list, `_distintSourceItem`, `_productCategory`, `_productSkillPointExp`, `_productCharacterExp`, `_productTime`, `_usingEndurance`, `_productItemDropKey`, `_npcWorkerDropKeyForLuck`, `_characterKey`, `_icon`, `_description`, `_detailDescription`, `_lifeNpcWorkingCondition` (i32[9]), `_workAniType`, `_dynamicEnchantLevelIndex`, `_itemExchangeRepatGroupKeyList` (u16 list), `_dailyWorkingCount`, `_firstWorkingIndex` and `_contentsGroupKey`. The file stores them in that order.

The `ItemExchangeSource` sheet of the version 1784 server datasheets shares 7,193 keys with client 3474:

| Field               | Sheet column                                   | Matching keys (client 3474)                                    |
| ------------------- | ---------------------------------------------- | -------------------------------------------------------------- |
| exchange_type       | `ExchangeType`                                 | 7,193 of 7,193                                                 |
| materials           | `ItemIndex0` to `5`, `ItemCount0` to `5`, `ItemIndex0EnchantLevel` to `5` | 6,985 of 7,193 (item keys alone 6,998)  |
| product_category    | `ProductDataType`                              | 7,193 of 7,193                                                 |
| product_time        | `CraftingTime`                                 | 7,177 of 7,193                                                 |
| product_drop_key    | `ItemDropID`                                   | 7,029 of 7,193                                                 |
| luck_drop_key       | `NpcWorkerDropIDForLuck`                       | 6,964 of 7,193; on client 1784, 7,053 of 7,053 with all 150 set keys |
| craft_character_key | `CraftCharacterKey`                            | 7,193 of 7,193 (43 set)                                        |
| icon_ref            | `ReciepeResultIcon`                            | 7,181 of 7,193, as the indexed text                            |
| description_ref     | `PlantDescription`                             | 7,169 of 7,193, as the indexed text                            |
| detail_description_ref | `PlantDetailDescription`                    | 7,177 of 7,193, as the indexed text                            |
| work_ani_type       | `WorkAniType`                                  | 1,872 of the 1,873 set cells; all 5,320 empty cells read `9`   |
| repeat_group_keys   | `ItemExchangeRepatGroupKey`                    | 7,130 of 7,193                                                 |
| daily_working_count | `DailyWorkingCount`                            | 7,193 of 7,193                                                 |
| first_working_index | `FirstWorkingIndex`                            | 7,193 of 7,193; an empty cell reads `-1`                       |
| contents_group_hashes | `ContentsGroupKey`                           | 6,579 of 7,193; the misses are keys the sheet leaves at `0`    |

The `luck_drop_key` misses on client 3474 are renumbered groups: the sheet and client 1784 give exchange 44847 luck group 44947, client 3474 gives it 42013. `source_item` is `_distintSourceItem`; it equals the first material on every row.

These fields are checked in the game code of client 1784. Their sheet columns are empty, and so are the fields on every row of clients 1280 to 3561:

| Field                   | Sheet column                                             |
| ----------------------- | -------------------------------------------------------- |
| crafting_recipe_item    | `CraftingRecipeItemID`                                   |
| public_need_item        | `CraftingPublicNeedItemID`, `CraftingPublicNeedCount`    |
| private_need_item       | `CraftingPrivateNeedItemID`, `CraftingPrivateNeedCount`  |
| product_exp_skill_point | `ProductExpSkillPoint`                                   |
| exp                     | `Exp`                                                    |
| using_endurance         | `UsingEndurance`                                         |
| life_level_condition    | `LifeLevelCondition`, a cell of 15 values                |

`dynamic_enchant_level_index` has no column of its own: it is the number of the `ItemIndex0` to `ItemIndex5` slot with a dynamic enchant level, which only one slot may have.

`repeat_group_keys` is `ItemExchangeRepatGroupKey` as a list. The code that builds the file first makes the list as long as the number of keys, filled with `0`, and then appends the keys, so one key is stored as `0` and the key.

`text_no` is the row number of the exchange's two texts in `Head_LanguageData_*.dbss` (LOC type 24). Any other value than `0` makes the client take the name and description from there.

`is_blocked_npc_work` has no sheet column. The 2016 client's struct starts with `_key`, `_isBlockedNpcWork` and `_itemExchangeType`, and the row has this u8 between `key` and `exchange_type`.
