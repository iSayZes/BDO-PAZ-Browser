# `houseinforeceipe.dbss` Format

## Purpose

The house uses ("receipes" in the client) a node house can be set to:
Residence, Lodging, Storage, Horse Ranch, the workshops, the processing and
packing workshops, the Shipyard and the Guild Storage levels. A row is the
receipe key, its Korean name, the house use type and icon type the client
enums name, the `houseinfoneeditem.dbss` group that prices each level, and
the item exchange recipes the house unlocks at each level.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes  | Records                 | Row bytes               |
| ------ | -------------- | ----------------------------- | ------ | ----------------------- | ----------------------- |
| 4      | 2726 and later | `houseinforeceipe.dbss`       | 26,174 | 132 Row, 660 Level List | 4 to 376, 31 on average |
| 4      | 2726 and later | `houseinforeceipeoffset.dbss` | 1,588  | 132 Index Row           | 12                      |
| 3      | 2207 to 2717   | `houseinforeceipe.dbss`       | 16,612 | 645 Level List, 129 Row | 4 to 166, 17 on average |
| 3      | 2207 to 2717   | `houseinforeceipeoffset.dbss` | 1,552  | 129 Index Row           | 12                      |
| 2      | 2142 to 2203   | `houseinforeceipe.dbss`       | 13,974 | 530 Level List, 106 Row | 4 to 156, 18 on average |
| 2      | 2142 to 2203   | `houseinforeceipeoffset.dbss` | 1,276  | 106 Index Row           | 12                      |
| 1      | 1304 to 2138   | `houseinforeceipe.dbss`       | 12,533 | 515 Level List, 103 Row | 4 to 156, 18 on average |
| 1      | 1304 to 2138   | `houseinforeceipeoffset.dbss` | 1,240  | 103 Index Row           | 12                      |

| Layout | File                          | Known             | Unknown      |
| ------ | ----------------------------- | ----------------- | ------------ |
| 4      | `houseinforeceipe.dbss`       | 26,042 B (99.5%)  | 132 B (0.5%) |
| 4      | `houseinforeceipeoffset.dbss` | 1,588 B (100.0%)  | 0 B (0.0%)   |
| 3      | `houseinforeceipe.dbss`       | 16,483 B (99.2%)  | 129 B (0.8%) |
| 3      | `houseinforeceipeoffset.dbss` | 1,552 B (100.0%)  | 0 B (0.0%)   |
| 2      | `houseinforeceipe.dbss`       | 13,974 B (100.0%) | 0 B (0.0%)   |
| 2      | `houseinforeceipeoffset.dbss` | 1,276 B (100.0%)  | 0 B (0.0%)   |
| 1      | `houseinforeceipe.dbss`       | 12,533 B (100.0%) | 0 B (0.0%)   |
| 1      | `houseinforeceipeoffset.dbss` | 1,240 B (100.0%)  | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `4faf87dc9480`  |
| 3561   | Layout 4 | `4faf87dc9480`  |
| 3537   | Layout 4 | `4faf87dc9480`  |
| 3483   | Layout 4 | `4faf87dc9480`  |
| 3482   | Layout 4 | `4faf87dc9480`  |
| 3474   | Layout 4 | `4faf87dc9480`  |
| 3473   | Layout 4 | `4faf87dc9480`  |
| 3464   | Layout 4 | `4faf87dc9480`  |
| 3458   | Layout 4 | `4faf87dc9480`  |
| 3454   | Layout 4 | `4faf87dc9480`  |
| 3444   | Layout 4 | `4faf87dc9480`  |
| 3435   | Layout 4 | `4faf87dc9480`  |
| 3426   | Layout 4 | `4faf87dc9480`  |
| 3418   | Layout 4 | `4faf87dc9480`  |
| 3412   | Layout 4 | `4faf87dc9480`  |
| 3402   | Layout 4 | `4faf87dc9480`  |
| 3396   | Layout 4 | `4faf87dc9480`  |
| 3387   | Layout 4 | `4faf87dc9480`  |
| 3381   | Layout 4 | `4faf87dc9480`  |
| 3373   | Layout 4 | `4faf87dc9480`  |
| 3364   | Layout 4 | `4faf87dc9480`  |
| 3356   | Layout 4 | `4faf87dc9480`  |
| 3349   | Layout 4 | `4faf87dc9480`  |
| 3342   | Layout 4 | `4faf87dc9480`  |
| 3335   | Layout 4 | `4faf87dc9480`  |
| 3326   | Layout 4 | `4faf87dc9480`  |
| 3321   | Layout 4 | `4faf87dc9480`  |
| 3314   | Layout 4 | `4faf87dc9480`  |
| 3303   | Layout 4 | `4faf87dc9480`  |
| 3302   | Layout 4 | `4faf87dc9480`  |
| 3293   | Layout 4 | `4faf87dc9480`  |
| 3283   | Layout 4 | `4faf87dc9480`  |
| 3275   | Layout 4 | `4faf87dc9480`  |
| 3267   | Layout 4 | `4faf87dc9480`  |
| 3258   | Layout 4 | `4faf87dc9480`  |
| 3251   | Layout 4 | `4faf87dc9480`  |
| 3242   | Layout 4 | `4faf87dc9480`  |
| 3235   | Layout 4 | `4faf87dc9480`  |
| 3229   | Layout 4 | `4faf87dc9480`  |
| 3212   | Layout 4 | `4faf87dc9480`  |
| 3203   | Layout 4 | `4faf87dc9480`  |
| 3193   | Layout 4 | `4faf87dc9480`  |
| 3186   | Layout 4 | `4faf87dc9480`  |
| 3177   | Layout 4 | `4faf87dc9480`  |
| 3169   | Layout 4 | `4faf87dc9480`  |
| 3158   | Layout 4 | `4faf87dc9480`  |
| 3151   | Layout 4 | `4faf87dc9480`  |
| 3144   | Layout 4 | `4faf87dc9480`  |
| 3133   | Layout 4 | `4faf87dc9480`  |
| 3125   | Layout 4 | `4faf87dc9480`  |
| 3118   | Layout 4 | `4faf87dc9480`  |
| 3111   | Layout 4 | `4faf87dc9480`  |
| 3103   | Layout 4 | `4faf87dc9480`  |
| 3095   | Layout 4 | `4faf87dc9480`  |
| 3086   | Layout 4 | `4faf87dc9480`  |
| 3072   | Layout 4 | `4faf87dc9480`  |
| 3062   | Layout 4 | `4faf87dc9480`  |
| 3052   | Layout 4 | `4faf87dc9480`  |
| 3045   | Layout 4 | `4faf87dc9480`  |
| 3037   | Layout 4 | `4faf87dc9480`  |
| 3030   | Layout 4 | `4faf87dc9480`  |
| 3021   | Layout 4 | `4faf87dc9480`  |
| 3012   | Layout 4 | `4faf87dc9480`  |
| 3002   | Layout 4 | `4faf87dc9480`  |
| 2995   | Layout 4 | `4faf87dc9480`  |
| 2987   | Layout 4 | `4faf87dc9480`  |
| 2978   | Layout 4 | `4faf87dc9480`  |
| 2970   | Layout 4 | `4faf87dc9480`  |
| 2959   | Layout 4 | `4faf87dc9480`  |
| 2951   | Layout 4 | `4faf87dc9480`  |
| 2942   | Layout 4 | `4faf87dc9480`  |
| 2935   | Layout 4 | `4faf87dc9480`  |
| 2932   | Layout 4 | `4faf87dc9480`  |
| 2923   | Layout 4 | `4faf87dc9480`  |
| 2919   | Layout 4 | `4faf87dc9480`  |
| 2907   | Layout 4 | `4faf87dc9480`  |
| 2900   | Layout 4 | `4faf87dc9480`  |
| 2891   | Layout 4 | `4faf87dc9480`  |
| 2882   | Layout 4 | `4faf87dc9480`  |
| 2872   | Layout 4 | `4faf87dc9480`  |
| 2863   | Layout 4 | `4faf87dc9480`  |
| 2855   | Layout 4 | `4faf87dc9480`  |
| 2849   | Layout 4 | `4faf87dc9480`  |
| 2844   | Layout 4 | `4faf87dc9480`  |
| 2834   | Layout 4 | `4faf87dc9480`  |
| 2825   | Layout 4 | `4faf87dc9480`  |
| 2819   | Layout 4 | `4faf87dc9480`  |
| 2811   | Layout 4 | `4faf87dc9480`  |
| 2803   | Layout 4 | `4faf87dc9480`  |
| 2794   | Layout 4 | `4faf87dc9480`  |
| 2783   | Layout 4 | `4faf87dc9480`  |
| 2774   | Layout 4 | `4faf87dc9480`  |
| 2765   | Layout 4 | `4faf87dc9480`  |
| 2756   | Layout 4 | `4faf87dc9480`  |
| 2750   | Layout 4 | `4faf87dc9480`  |
| 2743   | Layout 4 | `4faf87dc9480`  |
| 2736   | Layout 4 | `4faf87dc9480`  |
| 2726   | Layout 4 | `4faf87dc9480`  |
| 2717   | Layout 3 | `4faf87dc9480`  |
| 2709   | Layout 3 | `4faf87dc9480`  |
| 2703   | Layout 3 | `4faf87dc9480`  |
| 2695   | Layout 3 | `4faf87dc9480`  |
| 2684   | Layout 3 | `4faf87dc9480`  |
| 2672   | Layout 3 | `4faf87dc9480`  |
| 2665   | Layout 3 | `4faf87dc9480`  |
| 2657   | Layout 3 | `4faf87dc9480`  |
| 2649   | Layout 3 | `4faf87dc9480`  |
| 2644   | Layout 3 | `4faf87dc9480`  |
| 2637   | Layout 3 | `4faf87dc9480`  |
| 2629   | Layout 3 | `4faf87dc9480`  |
| 2619   | Layout 3 | `4faf87dc9480`  |
| 2612   | Layout 3 | `4faf87dc9480`  |
| 2606   | Layout 3 | `4faf87dc9480`  |
| 2602   | Layout 3 | `4faf87dc9480`  |
| 2601   | Layout 3 | `4faf87dc9480`  |
| 2592   | Layout 3 | `4faf87dc9480`  |
| 2583   | Layout 3 | `4faf87dc9480`  |
| 2575   | Layout 3 | `4faf87dc9480`  |
| 2567   | Layout 3 | `4faf87dc9480`  |
| 2560   | Layout 3 | `4faf87dc9480`  |
| 2553   | Layout 3 | `4faf87dc9480`  |
| 2545   | Layout 3 | `4faf87dc9480`  |
| 2538   | Layout 3 | `4faf87dc9480`  |
| 2529   | Layout 3 | `4faf87dc9480`  |
| 2519   | Layout 3 | `4faf87dc9480`  |
| 2513   | Layout 3 | `4faf87dc9480`  |
| 2510   | Layout 3 | `4faf87dc9480`  |
| 2507   | Layout 3 | `4faf87dc9480`  |
| 2503   | Layout 3 | `4faf87dc9480`  |
| 2498   | Layout 3 | `4faf87dc9480`  |
| 2492   | Layout 3 | `4faf87dc9480`  |
| 2487   | Layout 3 | `4faf87dc9480`  |
| 2480   | Layout 3 | `4faf87dc9480`  |
| 2474   | Layout 3 | `4faf87dc9480`  |
| 2468   | Layout 3 | `4faf87dc9480`  |
| 2460   | Layout 3 | `4faf87dc9480`  |
| 2453   | Layout 3 | `4faf87dc9480`  |
| 2444   | Layout 3 | `4faf87dc9480`  |
| 2438   | Layout 3 | `4faf87dc9480`  |
| 2434   | Layout 3 | `4faf87dc9480`  |
| 2429   | Layout 3 | `4faf87dc9480`  |
| 2421   | Layout 3 | `4faf87dc9480`  |
| 2414   | Layout 3 | `4faf87dc9480`  |
| 2407   | Layout 3 | `4faf87dc9480`  |
| 2401   | Layout 3 | `4faf87dc9480`  |
| 2397   | Layout 3 | `4faf87dc9480`  |
| 2393   | Layout 3 | `4faf87dc9480`  |
| 2384   | Layout 3 | `4faf87dc9480`  |
| 2378   | Layout 3 | `4faf87dc9480`  |
| 2372   | Layout 3 | `4faf87dc9480`  |
| 2358   | Layout 3 | `4faf87dc9480`  |
| 2352   | Layout 3 | `4faf87dc9480`  |
| 2347   | Layout 3 | `4faf87dc9480`  |
| 2343   | Layout 3 | `4faf87dc9480`  |
| 2335   | Layout 3 | `4faf87dc9480`  |
| 2327   | Layout 3 | `4faf87dc9480`  |
| 2324   | Layout 3 | `4faf87dc9480`  |
| 2319   | Layout 3 | `4faf87dc9480`  |
| 2313   | Layout 3 | `4faf87dc9480`  |
| 2308   | Layout 3 | `4faf87dc9480`  |
| 2302   | Layout 3 | `4faf87dc9480`  |
| 2295   | Layout 3 | `4faf87dc9480`  |
| 2290   | Layout 3 | `4faf87dc9480`  |
| 2284   | Layout 3 | `4faf87dc9480`  |
| 2276   | Layout 3 | `4faf87dc9480`  |
| 2269   | Layout 3 | `4faf87dc9480`  |
| 2259   | Layout 3 | `4faf87dc9480`  |
| 2250   | Layout 3 | `4faf87dc9480`  |
| 2243   | Layout 3 | `4faf87dc9480`  |
| 2235   | Layout 3 | `4faf87dc9480`  |
| 2229   | Layout 3 | `4faf87dc9480`  |
| 2224   | Layout 3 | `4faf87dc9480`  |
| 2218   | Layout 3 | `4faf87dc9480`  |
| 2215   | Layout 3 | `4faf87dc9480`  |
| 2207   | Layout 3 | `4faf87dc9480`  |
| 2203   | Layout 2 | `4faf87dc9480`  |
| 2196   | Layout 2 | `4faf87dc9480`  |
| 2192   | Layout 2 | `4faf87dc9480`  |
| 2189   | Layout 2 | `4faf87dc9480`  |
| 2183   | Layout 2 | `4faf87dc9480`  |
| 2179   | Layout 2 | `4faf87dc9480`  |
| 2171   | Layout 2 | `4faf87dc9480`  |
| 2163   | Layout 2 | `4faf87dc9480`  |
| 2156   | Layout 2 | `4faf87dc9480`  |
| 2151   | Layout 2 | `4faf87dc9480`  |
| 2147   | Layout 2 | `4faf87dc9480`  |
| 2142   | Layout 2 | `4faf87dc9480`  |
| 2138   | Layout 1 | `4faf87dc9480`  |
| 2134   | Layout 1 | `4faf87dc9480`  |
| 2130   | Layout 1 | `4faf87dc9480`  |
| 2122   | Layout 1 | `4faf87dc9480`  |
| 2107   | Layout 1 | `4faf87dc9480`  |
| 2098   | Layout 1 | `4faf87dc9480`  |
| 2089   | Layout 1 | `4faf87dc9480`  |
| 2081   | Layout 1 | `4faf87dc9480`  |
| 2073   | Layout 1 | `4faf87dc9480`  |
| 2067   | Layout 1 | `4faf87dc9480`  |
| 2063   | Layout 1 | `4faf87dc9480`  |
| 2059   | Layout 1 | `4faf87dc9480`  |
| 2052   | Layout 1 | `4faf87dc9480`  |
| 2044   | Layout 1 | `4faf87dc9480`  |
| 2039   | Layout 1 | `4faf87dc9480`  |
| 2032   | Layout 1 | `4faf87dc9480`  |
| 2025   | Layout 1 | `4faf87dc9480`  |
| 2011   | Layout 1 | `4faf87dc9480`  |
| 2005   | Layout 1 | `4faf87dc9480`  |
| 2000   | Layout 1 | `4faf87dc9480`  |
| 1996   | Layout 1 | `4faf87dc9480`  |
| 1991   | Layout 1 | `4faf87dc9480`  |
| 1985   | Layout 1 | `4faf87dc9480`  |
| 1980   | Layout 1 | `4faf87dc9480`  |
| 1969   | Layout 1 | `4faf87dc9480`  |
| 1964   | Layout 1 | `4faf87dc9480`  |
| 1958   | Layout 1 | `4faf87dc9480`  |
| 1950   | Layout 1 | `4faf87dc9480`  |
| 1945   | Layout 1 | `4faf87dc9480`  |
| 1937   | Layout 1 | `4faf87dc9480`  |
| 1933   | Layout 1 | `4faf87dc9480`  |
| 1927   | Layout 1 | `4faf87dc9480`  |
| 1921   | Layout 1 | `4faf87dc9480`  |
| 1914   | Layout 1 | `4faf87dc9480`  |
| 1908   | Layout 1 | `4faf87dc9480`  |
| 1897   | Layout 1 | `4faf87dc9480`  |
| 1892   | Layout 1 | `4faf87dc9480`  |
| 1886   | Layout 1 | `4faf87dc9480`  |
| 1881   | Layout 1 | `4faf87dc9480`  |
| 1871   | Layout 1 | `4faf87dc9480`  |
| 1866   | Layout 1 | `4faf87dc9480`  |
| 1862   | Layout 1 | `4faf87dc9480`  |
| 1854   | Layout 1 | `4faf87dc9480`  |
| 1846   | Layout 1 | `4faf87dc9480`  |
| 1838   | Layout 1 | `4faf87dc9480`  |
| 1832   | Layout 1 | `4faf87dc9480`  |
| 1826   | Layout 1 | `4faf87dc9480`  |
| 1822   | Layout 1 | `4faf87dc9480`  |
| 1818   | Layout 1 | `4faf87dc9480`  |
| 1804   | Layout 1 | `4faf87dc9480`  |
| 1794   | Layout 1 | `4faf87dc9480`  |
| 1790   | Layout 1 | `4faf87dc9480`  |
| 1784   | Layout 1 | `4faf87dc9480`  |
| 1774   | Layout 1 | `4faf87dc9480`  |
| 1771   | Layout 1 | `4faf87dc9480`  |
| 1762   | Layout 1 | `4faf87dc9480`  |
| 1759   | Layout 1 | `4faf87dc9480`  |
| 1754   | Layout 1 | `4faf87dc9480`  |
| 1749   | Layout 1 | `4faf87dc9480`  |
| 1743   | Layout 1 | `4faf87dc9480`  |
| 1737   | Layout 1 | `4faf87dc9480`  |
| 1731   | Layout 1 | `4faf87dc9480`  |
| 1725   | Layout 1 | `4faf87dc9480`  |
| 1717   | Layout 1 | `4faf87dc9480`  |
| 1710   | Layout 1 | `4faf87dc9480`  |
| 1704   | Layout 1 | `4faf87dc9480`  |
| 1698   | Layout 1 | `4faf87dc9480`  |
| 1690   | Layout 1 | `4faf87dc9480`  |
| 1685   | Layout 1 | `4faf87dc9480`  |
| 1680   | Layout 1 | `4faf87dc9480`  |
| 1674   | Layout 1 | `4faf87dc9480`  |
| 1668   | Layout 1 | `4faf87dc9480`  |
| 1659   | Layout 1 | `4faf87dc9480`  |
| 1649   | Layout 1 | `4faf87dc9480`  |
| 1642   | Layout 1 | `4faf87dc9480`  |
| 1636   | Layout 1 | `4faf87dc9480`  |
| 1628   | Layout 1 | `4faf87dc9480`  |
| 1622   | Layout 1 | `4faf87dc9480`  |
| 1614   | Layout 1 | `4faf87dc9480`  |
| 1608   | Layout 1 | `4faf87dc9480`  |
| 1602   | Layout 1 | `4faf87dc9480`  |
| 1598   | Layout 1 | `4faf87dc9480`  |
| 1594   | Layout 1 | `4faf87dc9480`  |
| 1590   | Layout 1 | `4faf87dc9480`  |
| 1587   | Layout 1 | `4faf87dc9480`  |
| 1584   | Layout 1 | `4faf87dc9480`  |
| 1579   | Layout 1 | `4faf87dc9480`  |
| 1572   | Layout 1 | `4faf87dc9480`  |
| 1565   | Layout 1 | `4faf87dc9480`  |
| 1559   | Layout 1 | `4faf87dc9480`  |
| 1554   | Layout 1 | `4faf87dc9480`  |
| 1547   | Layout 1 | `4faf87dc9480`  |
| 1537   | Layout 1 | `4faf87dc9480`  |
| 1529   | Layout 1 | `4faf87dc9480`  |
| 1524   | Layout 1 | `4faf87dc9480`  |
| 1519   | Layout 1 | `4faf87dc9480`  |
| 1509   | Layout 1 | `4faf87dc9480`  |
| 1506   | Layout 1 | `4faf87dc9480`  |
| 1504   | Layout 1 | `4faf87dc9480`  |
| 1500   | Layout 1 | `4faf87dc9480`  |
| 1493   | Layout 1 | `4faf87dc9480`  |
| 1489   | Layout 1 | `4faf87dc9480`  |
| 1485   | Layout 1 | `4faf87dc9480`  |
| 1481   | Layout 1 | `4faf87dc9480`  |
| 1474   | Layout 1 | `4faf87dc9480`  |
| 1466   | Layout 1 | `4faf87dc9480`  |
| 1462   | Layout 1 | `4faf87dc9480`  |
| 1459   | Layout 1 | `4faf87dc9480`  |
| 1453   | Layout 1 | `4faf87dc9480`  |
| 1450   | Layout 1 | `4faf87dc9480`  |
| 1445   | Layout 1 | `4faf87dc9480`  |
| 1439   | Layout 1 | `4faf87dc9480`  |
| 1433   | Layout 1 | `4faf87dc9480`  |
| 1430   | Layout 1 | `4faf87dc9480`  |
| 1426   | Layout 1 | `4faf87dc9480`  |
| 1421   | Layout 1 | `4faf87dc9480`  |
| 1417   | Layout 1 | `4faf87dc9480`  |
| 1416   | Layout 1 | `4faf87dc9480`  |
| 1409   | Layout 1 | `4faf87dc9480`  |
| 1405   | Layout 1 | `4faf87dc9480`  |
| 1401   | Layout 1 | `4faf87dc9480`  |
| 1396   | Layout 1 | `4faf87dc9480`  |
| 1391   | Layout 1 | `4faf87dc9480`  |
| 1390   | Layout 1 | `4faf87dc9480`  |
| 1386   | Layout 1 | `4faf87dc9480`  |
| 1381   | Layout 1 | `4faf87dc9480`  |
| 1379   | Layout 1 | `4faf87dc9480`  |
| 1372   | Layout 1 | `4faf87dc9480`  |
| 1366   | Layout 1 | `4faf87dc9480`  |
| 1364   | Layout 1 | `4faf87dc9480`  |
| 1363   | Layout 1 | `4faf87dc9480`  |
| 1360   | Layout 1 | `4faf87dc9480`  |
| 1358   | Layout 1 | `4faf87dc9480`  |
| 1355   | Layout 1 | `4faf87dc9480`  |
| 1351   | Layout 1 | `4faf87dc9480`  |
| 1348   | Layout 1 | `4faf87dc9480`  |
| 1346   | Layout 1 | `4faf87dc9480`  |
| 1341   | Layout 1 | `4faf87dc9480`  |
| 1340   | Layout 1 | `4faf87dc9480`  |
| 1338   | Layout 1 | `4faf87dc9480`  |
| 1335   | Layout 1 | `4faf87dc9480`  |
| 1333   | Layout 1 | `4faf87dc9480`  |
| 1329   | Layout 1 | `4faf87dc9480`  |
| 1327   | Layout 1 | `4faf87dc9480`  |
| 1324   | Layout 1 | `4faf87dc9480`  |
| 1321   | Layout 1 | `4faf87dc9480`  |
| 1319   | Layout 1 | `4faf87dc9480`  |
| 1318   | Layout 1 | `4faf87dc9480`  |
| 1316   | Layout 1 | `4faf87dc9480`  |
| 1313   | Layout 1 | `4faf87dc9480`  |
| 1311   | Layout 1 | `4faf87dc9480`  |
| 1309   | Layout 1 | `4faf87dc9480`  |
| 1304   | Layout 1 | `4faf87dc9480`  |
| 1292   | No file  | `4faf87dc9480`  |
| 1286   | No file  | `4faf87dc9480`  |
| 1280   | No file  | `4faf87dc9480`  |
| 1276   | No file  | `4faf87dc9480`  |
| 1267   | No file  | `4faf87dc9480`  |
| 1261   | No file  | `4faf87dc9480`  |
| 1256   | No file  | `4faf87dc9480`  |
| 1250   | No file  | `4faf87dc9480`  |
| 1246   | No file  | `4faf87dc9480`  |
| 1239   | No file  | `4faf87dc9480`  |
| 1230   | No file  | `4faf87dc9480`  |
| 1226   | No file  | `4faf87dc9480`  |
| 1220   | No file  | `4faf87dc9480`  |
| 1217   | No file  | `4faf87dc9480`  |
| 1211   | No file  | `4faf87dc9480`  |
| 1210   | No file  | `4faf87dc9480`  |
| 1208   | No file  | `4faf87dc9480`  |
| 1203   | No file  | `4faf87dc9480`  |
| 1197   | No file  | `4faf87dc9480`  |
| 1194   | No file  | `4faf87dc9480`  |
| 1192   | No file  | `4faf87dc9480`  |
| 1187   | No file  | `4faf87dc9480`  |
| 1183   | No file  | `4faf87dc9480`  |
| 1177   | No file  | `4faf87dc9480`  |
| 1173   | No file  | `4faf87dc9480`  |
| 1167   | No file  | `4faf87dc9480`  |
| 1164   | No file  | `4faf87dc9480`  |
| 1156   | No file  | `4faf87dc9480`  |
| 1149   | No file  | `4faf87dc9480`  |
| 1144   | No file  | `4faf87dc9480`  |
| 1137   | No file  | `4faf87dc9480`  |
| 1132   | No file  | `4faf87dc9480`  |
| 1127   | No file  | `4faf87dc9480`  |
| 1122   | No file  | `4faf87dc9480`  |
| 1118   | No file  | `4faf87dc9480`  |
| 1114   | No file  | `4faf87dc9480`  |
| 1109   | No file  | `4faf87dc9480`  |
| 1102   | No file  | `4faf87dc9480`  |
| 1096   | No file  | `4faf87dc9480`  |
| 1088   | No file  | `4faf87dc9480`  |
| 1081   | No file  | `4faf87dc9480`  |
| 1076   | No file  | `4faf87dc9480`  |
| 1069   | No file  | `4faf87dc9480`  |
| 1064   | No file  | `4faf87dc9480`  |
| 1058   | No file  | `4faf87dc9480`  |
| 1051   | No file  | `4faf87dc9480`  |
| 1044   | No file  | `4faf87dc9480`  |
| 1036   | No file  | `4faf87dc9480`  |
| 1026   | No file  | `4faf87dc9480`  |
| 1016   | No file  | `4faf87dc9480`  |
| 1009   | No file  | `4faf87dc9480`  |
| 1005   | No file  | `4faf87dc9480`  |
| 1000   | No file  | `4faf87dc9480`  |
| 998    | No file  | `4faf87dc9480`  |
| 990    | No file  | `4faf87dc9480`  |
| 979    | No file  | `4faf87dc9480`  |
| 972    | No file  | `4faf87dc9480`  |
| 963    | No file  | `4faf87dc9480`  |
| 955    | No file  | `4faf87dc9480`  |
| 946    | No file  | `4faf87dc9480`  |
| 938    | No file  | `4faf87dc9480`  |
| 927    | No file  | `4faf87dc9480`  |
| 911    | No file  | `4faf87dc9480`  |
| 904    | No file  | `4faf87dc9480`  |
| 899    | No file  | `4faf87dc9480`  |
| 894    | No file  | `4faf87dc9480`  |
| 885    | No file  | `4faf87dc9480`  |
| 879    | No file  | `4faf87dc9480`  |
| 872    | No file  | `4faf87dc9480`  |
| 864    | No file  | `4faf87dc9480`  |
| 855    | No file  | `4faf87dc9480`  |
| 853    | No file  | `4faf87dc9480`  |
| 845    | No file  | `4faf87dc9480`  |
| 837    | No file  | `4faf87dc9480`  |
| 829    | No file  | `4faf87dc9480`  |
| 822    | No file  | `4faf87dc9480`  |
| 814    | No file  | `4faf87dc9480`  |
| 805    | No file  | `4faf87dc9480`  |
| 794    | No file  | `4faf87dc9480`  |
| 787    | No file  | `4faf87dc9480`  |
| 780    | No file  | `4faf87dc9480`  |
| 771    | No file  | `4faf87dc9480`  |
| 760    | No file  | `4faf87dc9480`  |
| 748    | No file  | `4faf87dc9480`  |
| 741    | No file  | `4faf87dc9480`  |
| 736    | No file  | `4faf87dc9480`  |
| 731    | No file  | `4faf87dc9480`  |
| 723    | No file  | `4faf87dc9480`  |
| 711    | No file  | `4faf87dc9480`  |
| 707    | No file  | `4faf87dc9480`  |
| 697    | No file  | `4faf87dc9480`  |
| 689    | No file  | `4faf87dc9480`  |
| 683    | No file  | `4faf87dc9480`  |
| 678    | No file  | `4faf87dc9480`  |
| 670    | No file  | `4faf87dc9480`  |
| 661    | No file  | `4faf87dc9480`  |
| 656    | No file  | `4faf87dc9480`  |
| 652    | No file  | `4faf87dc9480`  |
| 643    | No file  | `4faf87dc9480`  |
| 637    | No file  | `4faf87dc9480`  |
| 630    | No file  | `4faf87dc9480`  |
| 627    | No file  | `4faf87dc9480`  |
| 621    | No file  | `4faf87dc9480`  |
| 617    | No file  | `4faf87dc9480`  |
| 615    | No file  | `4faf87dc9480`  |
| 606    | No file  | `4faf87dc9480`  |
| 599    | No file  | `4faf87dc9480`  |
| 592    | No file  | `4faf87dc9480`  |
| 586    | No file  | `4faf87dc9480`  |
| 577    | No file  | `4faf87dc9480`  |
| 569    | No file  | `4faf87dc9480`  |
| 561    | No file  | `4faf87dc9480`  |
| 554    | No file  | `4faf87dc9480`  |
| 542    | No file  | `4faf87dc9480`  |
| 532    | No file  | `4faf87dc9480`  |
| 531    | No file  | `4faf87dc9480`  |
| 526    | No file  | `4faf87dc9480`  |
| 521    | No file  | `4faf87dc9480`  |
| 517    | No file  | `4faf87dc9480`  |
| 510    | No file  | `4faf87dc9480`  |
| 508    | No file  | `4faf87dc9480`  |
| 504    | No file  | `4faf87dc9480`  |
| 497    | No file  | `4faf87dc9480`  |
| 491    | No file  | `4faf87dc9480`  |
| 485    | No file  | `4faf87dc9480`  |
| 478    | No file  | `4faf87dc9480`  |
| 472    | No file  | `4faf87dc9480`  |
| 466    | No file  | `4faf87dc9480`  |
| 457    | No file  | `4faf87dc9480`  |
| 452    | No file  | `4faf87dc9480`  |
| 449    | No file  | `4faf87dc9480`  |
| 435    | No file  | `4faf87dc9480`  |

<!-- versions:end -->

## Companion Files

| File                          | Required | Role                                                                               |
| ----------------------------- | -------- | ---------------------------------------------------------------------------------- |
| `houseinforeceipeoffset.dbss` | Optional | Index `receipe_key -> (offset, size)`, see below; the handler walks the rows in order and does not load it |
| `languagedata_en.loc`         | Optional | LOC type 16, `str_id1` = `receipe_key`: the English receipe name                   |
| `houseinfoneeditem.dbss`      | Optional | Per-level need items, joined by `need_item_key`; see [`houseinfoneeditem.dbss`](houseinfoneeditem_dbss.md) |
| `itemexchangesource.bss`      | Optional | The item exchange recipes the level lists key into; see [`itemexchangesource.bss`](../bss/itemexchangesource_bss.md). The handler reads their names from the `EXCHANGE_NAME_KR` lookup index and LOC type 24 (see `docs/handler.md`) and does not open the file |

All multi-byte values are little-endian.

## Layout 4

### File Layout

No `PABR` magic and no string table. A row count, then the rows back to
back; the file ends after the last row.

| Offset  | Type           | Field     | Notes                |
| ------- | -------------- | --------- | -------------------- |
| `+0x00` | u32            | row_count | `132` on client 3464 |
| `+0x04` | Row[row_count] | rows      | See Row              |

Rows are not sorted by key. On client 3464 the file opens with the Guild
Storage keys 50009 down to 50001 and ends with 28 down to 16.

### Row (variable: 25 bytes + name text and lists)

A fixed head, the inline UTF-16LE name, three bytes, five counted level
lists, a u32 and a counted byte list. Rows differ in length; a reader takes
every length from its count.

| Offset                  | Type                   | Field               | Notes                                                                 |
| ----------------------- | ---------------------- | ------------------- | --------------------------------------------------------------------- |
| `+0x00`                 | u32                    | receipe_key         | Unique row key; LOC type 16 `str_id1`                                 |
| `+0x04`                 | u16                    | need_item_key       | `houseinfoneeditem.dbss` key, see Need Item Join                     |
| `+0x06`                 | str16                  | name                | Korean receipe name, such as `무기 단조 공방`                          |
| `name+0x00`             | u8                     | house_use_type      | `CppEnums.eHouseUseType`, see House Use Type                          |
| `name+0x01`             | u8                     | icon_type           | `CppEnums.eHouseIconType`, see Icon Type                              |
| `name+0x02`             | u8                     | unknown_tail_02     | `0` on every row (client 3464)                                        |
| `name+0x03`             | Level List[5]          | level_exchanges     | Levels 1 to 5, see Level List                                         |
| `level_exchanges+0x00`  | u32                    | text_no             | Row of the name in the LOC text of type 16, `0` (no row) on every row, see Field Names |
| `level_exchanges+0x04`  | u32                    | worker_species_count | Number of `worker_species`                                           |
| `level_exchanges+0x08`  | u8[worker_species_count] | worker_species    | Worker species of the house use, see Worker Species                   |

A level list is empty when the house does nothing at that level (Residence,
Lodging, Storage, Horse Ranch and the Guild Storage rows have five empty
lists). The lists fill from level 1 up with no gap: on client 3464, 13 rows
fill no list, and the others fill 1 to 5 levels. The longest list holds 93
keys.

### Level List (variable: 4 bytes + keys)

| Offset  | Type         | Field          | Notes                       |
| ------- | ------------ | -------------- | --------------------------- |
| `+0x00` | u32          | count          | Number of keys              |
| `+0x04` | u32[count]   | exchange_keys  | Item exchange keys          |

### `houseinforeceipeoffset.dbss`

| Offset  | Type                 | Field     | Notes                                               |
| ------- | -------------------- | --------- | --------------------------------------------------- |
| `+0x00` | u32                  | row_count | Equals the main file's `row_count`; `132` on client 3464 |
| `+0x04` | Index Row[row_count] | rows      | See Index Row                                       |

Every index row points at the main row with the same key, and the rows tile
the main file from `0x04` to the end with no gap. The index order is neither
the main file's order nor sorted by key: it opens 50009, 50008, 50007,
50006, 50005, 50004, 50003, 1106, 50002, 1105.

### Index Row (12 bytes)

| Offset  | Type | Field       | Notes                                              |
| ------- | ---- | ----------- | -------------------------------------------------- |
| `+0x00` | u32  | receipe_key | The main row's `receipe_key`                       |
| `+0x04` | u32  | offset      | Start of the row in `houseinforeceipe.dbss`, at its `receipe_key` |
| `+0x08` | u32  | size        | Full row length, key included                      |

## Layout 3

The exchange keys of a Level List are u16.

### Level List (variable: 4 bytes + keys)

| Offset  | Type       | Field         | Notes                                    |
| ------- | ---------- | ------------- | ---------------------------------------- |
| `+0x00` | u32        | count         |                                          |
| `+0x04` | u16[count] | exchange_keys | Item exchange keys, 35013 at most on client 1784 |

## Layout 2

The Row has no `icon_type` and no `unknown_tail_02`.

### Row (variable: 23 bytes + name text and lists)

| Offset                 | Type                     | Field                | Notes |
| ---------------------- | ------------------------ | -------------------- | ----- |
| `+0x00`                | u32                      | receipe_key          |       |
| `+0x04`                | u16                      | need_item_key        |       |
| `+0x06`                | str16                    | name                 |       |
| `name+0x00`            | u8                       | house_use_type       |       |
| `name+0x01`            | Level List[5]            | level_exchanges      |       |
| `level_exchanges+0x00` | u32                      | text_no              |       |
| `level_exchanges+0x04` | u32                      | worker_species_count |       |
| `level_exchanges+0x08` | u8[worker_species_count] | worker_species       |       |

## Layout 1

The Row ends after `text_no`, with no `worker_species`.

### Row (variable: 19 bytes + name text and lists)

| Offset                 | Type                     | Field                | Notes |
| ---------------------- | ------------------------ | -------------------- | ----- |
| `+0x00`                | u32                      | receipe_key          |       |
| `+0x04`                | u16                      | need_item_key        |       |
| `+0x06`                | str16                    | name                 |       |
| `name+0x00`            | u8                       | house_use_type       |       |
| `name+0x01`            | Level List[5]            | level_exchanges      |       |
| `level_exchanges+0x00` | u32                      | text_no              |       |

## House Use Type

`house_use_type` takes the values of `CppEnums.eHouseUseType` in
`global_define_cpp_enum.lua`. The English names in the table are the LOC
type 16 names of the rows that hold each value (client 3464).

| Value | eHouseUseType            | Rows | Receipes                                                                 |
| ----- | ------------------------ | ---- | ------------------------------------------------------------------------ |
| 0     | Empty                    | 1    | Residence                                                                |
| 1     | Lodging                  | 1    | Lodging                                                                  |
| 2     | Depot                    | 10   | Storage, Guild Storage level 2 to 9                                      |
| 3     | Ranch                    | 1    | Horse Ranch                                                              |
| 4     | WeaponForgingWorkshop    | 2    | Weapon Workshop, Duvencrune Weapon Workshop                              |
| 5     | ArmorForgingWorkshop     | 1    | Armor Workshop                                                           |
| 6     | HandMadeWorkshop         | 1    | Handcraft Workshop                                                       |
| 7     | WoodCraftWorkshop        | 2    | Carpentry Workshop, Jangdok Platform                                     |
| 8     | JewelryWorkshop          | 5    | Jeweler, Manos Jeweler, Dokkebi Crystal Workshop, Safe and Risk Asset Management Bank |
| 9     | ToolWorkshop             | 5    | Tool Workshop, Old Moon Workshop, Dokkebi Tool Workshop                  |
| 10    | Refinery                 | 1    | Refinery                                                                 |
| 13    | Shipyard                 | 15   | Shipyard, Guild Shipyard, Mount Part Workshop, the five Specialties Packing rows, Imperial Trade Packing |
| 14    | CarriageWorkshop         | 9    | Wagon Workshop, Elephant Nursery                                         |
| 15    | HorseArmorWorkshop       | 2    | Horse Gear Workshop                                                      |
| 16    | FurnitureWorkshop        | 28   | Furniture Workshop, Old Moon Furniture Workshop, the six town workshops (Florin to O'draxxia) |
| 17    | LocalSpecailtiesWorkshop | 33   | Fish, Mushroom, Crop, Wood and Mineral Workshop                          |
| 18    | Wardrobe                 | 8    | Costume Mill, Old Moon Costume Mill                                      |
| 19    | SiegeWeapons             | 1    | Siege Weapon Workshop                                                    |
| 20    | ShipParts                | 4    | Ship Part Workshop, Iliya, Nampo and Cheongsa Ship Part Workshop         |
| 21    | WagonParts               | 1    | Wagon Part Workshop                                                      |
| 23    | PotteryWorkshop          | 1    | Ceramics Workshop                                                        |

No row holds 11 (ImproveWorkshop), 12 (CannonWorkshop) or 22
(AssetManagementshop); the two Asset Management Bank rows hold 8.

## Icon Type

`icon_type` takes the values of `CppEnums.eHouseIconType`. Values 0 to 23
name the same uses as `eHouseUseType`, and on those rows `icon_type` equals
`house_use_type`. The 40 rows where the two differ all hold an icon past 23
(client 3464):

| icon_type | eHouseIconType       | house_use_type | Receipes                  |
| --------- | -------------------- | -------------- | ------------------------- |
| 24        | Workshop_Florin      | 16             | Florin Workshop           |
| 25        | Workshop_Tarif       | 16             | Tarif Workshop            |
| 26        | Workshop_Arehaza     | 16             | Arehaza Workshop          |
| 27        | Workshop_Duvencrune  | 16             | Duvencrune Workshop       |
| 28        | Workshop_Grana       | 16             | Grána Workshop            |
| 29        | Workshop_Odraxxia    | 16             | O'draxxia Workshop        |
| 30        | Workshop_Fish        | 17             | Fish Workshop (7 rows)    |
| 31        | Workshop_Mushroom    | 17             | Mushroom Workshop (8)     |
| 32        | Workshop_Crop        | 17             | Crop Workshop (7)         |
| 33        | Workshop_Wood        | 17             | Wood Workshop (6)         |
| 34        | Workshop_Mineral     | 17             | Mineral Workshop (5)      |
| 35        | Jangdokdae           | 7              | Jangdok Platform          |

## Need Item Join

`need_item_key` is a key of [`houseinfoneeditem.dbss`](houseinfoneeditem_dbss.md),
whose index holds the u16 keys 1 to 11. Each of its rows holds level slots 0
to 5, and each level a transfer time and a list of (item key, count) pairs;
every item key there is 1 (Silver, LOC type 0).
On client 3464 the receipes use every key except 9, and no row's filled
level lists reach past the last level its group prices:

| need_item_key | Levels priced | Rows | Receipes                                                    |
| ------------- | ------------- | ---- | ----------------------------------------------------------- |
| 1             | 1 to 5        | 2    | Lodging, Horse Ranch                                        |
| 2             | 1 to 5        | 18   | Weapon, Duvencrune Weapon, Armor, Handcraft, Carpentry and Ceramics Workshop, Jeweler, Manos Jeweler, Dokkebi Crystal Workshop, Costume Mill, Old Moon Costume Mill, Jangdok Platform |
| 3             | none          | 1    | Residence                                                   |
| 4             | 2 to 5        | 10   | Storage, Guild Storage level 2 to 9                         |
| 5             | 1 to 2        | 42   | Processing workshops, Specialties Packing, Mount Part Workshop, Asset Management Banks |
| 6             | 1 to 3        | 1    | Refinery                                                    |
| 7             | 1 to 5        | 18   | Shipyard, Guild Shipyard, Wagon Workshop, Siege Weapon Workshop, Elephant Nursery |
| 8             | 1 to 5        | 7    | Ship Part, Wagon Part and Horse Gear Workshops              |
| 10            | 1 to 4        | 5    | Tool Workshop, Old Moon Workshop, Dokkebi Tool Workshop     |
| 11            | 1 to 5        | 28   | Furniture Workshops and the six town workshops              |

The Refinery fills three level lists and its group prices three levels; the
Tool Workshops fill up to four and their group prices four; the processing
workshops fill up to two and group 5 prices two. The house window asks for
the need items by receipe key and level
(`getNeedItemListItemKey(receipeKey, level, index)` and
`getNeedItemListItemCount` in `panel_new_housecontrol.lua`), so the client
needs a receipe-to-group link, and `need_item_key` is the field whose
groups line up with the level lists.

## Worker Species

The list uses the species values of [`plantzone.dbss`](plantzone_dbss.md#worker_species-values),
`0` Goblin to `8` Shellfolk. On client 3464 it is `0` to `5` on 118 rows, `6`,
`7`, `8` on 12 rows (2003 to 2013 and 1416 Old Moon Furniture Workshop) and `6`
alone on 2001 Dokkebi Crystal Workshop and 2002 Dokkebi Tool Workshop. Those are
the three lists the zones of `plantzone.dbss` hold, where `6` alone sits on the
Dokkebi Forest zones and `6`, `7`, `8` on the Land of the Morning Light.

Both tables changed on the same clients: the count appears on client 2142, both
fill it with `0` to `5` on client 2171, and both add `6` and `6`, `7`, `8` on
client 2224. On clients 2142 to 2156 the receipe lists are empty but for six
Guild Storage rows that hold the single value `36`.

The handler shows the list in the Worker Race column, `36` as the bare number
and `-` for an empty list or Layout 1, which has no list.

## Field Names

`text_no` is the row of the name in the language file, LOC type 16, and `0`
means the row has no such text. When it is set, the client shows that text in
place of `name`. I checked this in the game code of client 1784, whose log text
calls the field `textNo`. It is `0` on every row of every checked client.

## Notes

- The house window builds its work list per level: it calls
  `ToClient_getHouseWorkableListByDataOnlySize(receipeKey, 1, level)` once
  per level and starts a new level row when the count is reached, and each
  entry is an item exchange
  (`ToClient_getHouseDataWorkableItemExchangeByIndex` returns a wrapper with
  `getFirstDropGroup`) in `panel_new_housecontrol.lua`. The window draws five
  grade buttons per receipe (`for level = 1, 5`).
- For Lodging, Depot and Ranch the window shows a guide line per level
  (`getWorkerCount`, `getExtendWarehouseCount`, `getExtendStableCount`)
  instead of a work list, which fits their empty level lists.
- `getGroupTypeByIndex` and `rentHouse:getHouseUseType()` return
  `eHouseUseType` values: the tutorial compares the group type with
  `CppEnums.eHouseUseType.Empty` (`tutorial_phase11_worldmapbuyhouse.lua`).
  `getIconType()` feeds `CppEnums.HouseIconType_*Texture[iconType]`.
- On client 3474 all 2,405 distinct exchange keys (5002 to 35015) are
  `itemexchangesource.bss` rows: 2,364 NonRecipeCraft, 19 LargeCraft and 22
  GuildHouseLargeCraft. 5026 (Weapon Workshop level 1) is Azwell Longsword:
  Steel x5, Pure Copper Crystal x1, Fine Tough Hide x1 and Black Stone
  Powder x5. 8801 (Shipyard level 1) is Ship License: Rowboat, starting with
  Usable Scantling x10 and Ash Plywood x20.
- The Exchanges column shows one line per filled level, each exchange as its
  name and key (`Azwell Longsword (5026)`) linked to its
  `itemexchangesource.bss` row; past four per level the rest sit behind a
  hoverable count. The `exchanges` record field holds the same texts for
  search and export.
- LOC type 16 also names 1603 "Chariot Workshop", which has no row on
  client 3464.
- Rows 50006 and 50007 both carry the Korean name `길드 창고 7단계` and the
  English "Guild Storage level 7".

## Open Questions

### What `worker_species` Controls

The values match the species of `plantzone.dbss`, but no client file shows
whether the client limits, pays or only pre-selects workers by the list.

### unknown_tail_02

The byte after `icon_type` is `0` on every row of every checked client.
