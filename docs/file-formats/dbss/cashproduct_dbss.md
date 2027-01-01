# `cashproduct.dbss` Format

## Purpose

The Pearl Shop product catalog. One variable-length block per cash product,
keyed by product ID through a required offset companion. A block holds the
Korean texts, the shop tile, the price, the category paths, up to ten items
with their counts, the purchase limit and the condition to buy it.

The stored icon is the Pearl Shop tile for the product, **not** the item's own
icon. 17,171 of the 30,289 products of client 3561 share a tile with another
product, and 480 of them use `loyalties.dds`. For an item icon, follow the
item key into [`itemenchant.dbss`](itemenchant_dbss.md) instead.

Product IDs are a separate ID space from items because a purchase is not an
item: one product can grant several items, and several products can sell the
same item.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes      | Records                                                   | Row bytes                    |
| ------ | -------------- | ------------------------ | ---------- | --------------------------------------------------------- | ---------------------------- |
| 5      | 3561 and later | `cashproduct.dbss`       | 31,301,897 | 30,379 Block, 30,379 Coupon Category, 60,758 Sub Category | 6                            |
| 5      | 3561 and later | `cashproductoffset.dbss` | 363,472    | 30,289 Offset Row                                         | 12                           |
| 4      | 2794 to 3537   | `cashproduct.dbss`       | 30,922,216 | 30,068 Coupon Category, 60,136 Sub Category, 30,068 Block | 6                            |
| 4      | 2794 to 3537   | `cashproductoffset.dbss` | 360,820    | 30,068 Offset Row                                         | 12                           |
| 3      | 1950 to 2783   | `cashproduct.dbss`       | 19,214,375 | 19,518 Coupon Category, 39,036 Sub Category, 19,518 Block | 6                            |
| 3      | 1950 to 2783   | `cashproductoffset.dbss` | 234,220    | 19,518 Offset Row                                         | 12                           |
| 2      | 1649 to 1945   | `cashproduct.dbss`       | 11,330,881 | 12,579 Coupon Category, 25,158 Sub Category, 12,579 Block | 6                            |
| 2      | 1649 to 1945   | `cashproductoffset.dbss` | 150,952    | 12,579 Offset Row                                         | 12                           |
| 1      | 1327 to 1642   | `cashproduct.dbss`       | 6,995,313  | 9,880 Block                                               | 455 to 1,706, 708 on average |
| 1      | 1327 to 1642   | `cashproductoffset.dbss` | 118,564    | 9,880 Offset Row                                          | 12                           |

| Layout | File                     | Known                 | Unknown             |
| ------ | ------------------------ | --------------------- | ------------------- |
| 5      | `cashproduct.dbss`       | 31,301,897 B (100.0%) | 0 B (0.0%)          |
| 5      | `cashproductoffset.dbss` | 363,472 B (100.0%)    | 0 B (0.0%)          |
| 4      | `cashproduct.dbss`       | 30,922,216 B (100.0%) | 0 B (0.0%)          |
| 4      | `cashproductoffset.dbss` | 360,820 B (100.0%)    | 0 B (0.0%)          |
| 3      | `cashproduct.dbss`       | 19,214,375 B (100.0%) | 0 B (0.0%)          |
| 3      | `cashproductoffset.dbss` | 234,220 B (100.0%)    | 0 B (0.0%)          |
| 2      | `cashproduct.dbss`       | 11,330,881 B (100.0%) | 0 B (0.0%)          |
| 2      | `cashproductoffset.dbss` | 150,952 B (100.0%)    | 0 B (0.0%)          |
| 1      | `cashproduct.dbss`       | 427,612 B (6.1%)      | 6,567,701 B (93.9%) |
| 1      | `cashproductoffset.dbss` | 118,564 B (100.0%)    | 0 B (0.0%)          |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 5             | `35a7a720e268`  |
| 3561   | Layout 5             | `35a7a720e268`  |
| 3537   | Layout 4             | `35a7a720e268`  |
| 3483   | Layout 4             | `35a7a720e268`  |
| 3482   | Layout 4             | `35a7a720e268`  |
| 3474   | Layout 4             | `35a7a720e268`  |
| 3473   | Layout 4             | `35a7a720e268`  |
| 3464   | Layout 4             | `35a7a720e268`  |
| 3458   | Layout 4             | `35a7a720e268`  |
| 3454   | Layout 4             | `35a7a720e268`  |
| 3444   | Layout 4             | `35a7a720e268`  |
| 3435   | Layout 4             | `35a7a720e268`  |
| 3426   | Layout 4             | `35a7a720e268`  |
| 3418   | Layout 4             | `35a7a720e268`  |
| 3412   | Layout 4             | `35a7a720e268`  |
| 3402   | Layout 4             | `35a7a720e268`  |
| 3396   | Layout 4             | `35a7a720e268`  |
| 3387   | Layout 4             | `35a7a720e268`  |
| 3381   | Layout 4             | `35a7a720e268`  |
| 3373   | Layout 4             | `35a7a720e268`  |
| 3364   | Layout 4             | `35a7a720e268`  |
| 3356   | Layout 4             | `35a7a720e268`  |
| 3349   | Layout 4             | `35a7a720e268`  |
| 3342   | Layout 4             | `35a7a720e268`  |
| 3335   | Layout 4             | `35a7a720e268`  |
| 3326   | Layout 4             | `35a7a720e268`  |
| 3321   | Layout 4             | `35a7a720e268`  |
| 3314   | Layout 4             | `35a7a720e268`  |
| 3303   | Layout 4             | `35a7a720e268`  |
| 3302   | Layout 4             | `35a7a720e268`  |
| 3293   | Layout 4             | `35a7a720e268`  |
| 3283   | Layout 4             | `35a7a720e268`  |
| 3275   | Layout 4             | `35a7a720e268`  |
| 3267   | Layout 4             | `35a7a720e268`  |
| 3258   | Layout 4             | `35a7a720e268`  |
| 3251   | Layout 4             | `35a7a720e268`  |
| 3242   | Layout 4             | `35a7a720e268`  |
| 3235   | Layout 4             | `35a7a720e268`  |
| 3229   | Layout 4             | `35a7a720e268`  |
| 3212   | Layout 4             | `35a7a720e268`  |
| 3203   | Layout 4             | `35a7a720e268`  |
| 3193   | Layout 4             | `35a7a720e268`  |
| 3186   | Layout 4             | `35a7a720e268`  |
| 3177   | Layout 4             | `35a7a720e268`  |
| 3169   | Layout 4             | `35a7a720e268`  |
| 3158   | Layout 4             | `35a7a720e268`  |
| 3151   | Layout 4             | `35a7a720e268`  |
| 3144   | Layout 4             | `35a7a720e268`  |
| 3133   | Layout 4             | `35a7a720e268`  |
| 3125   | Layout 4             | `35a7a720e268`  |
| 3118   | Layout 4             | `35a7a720e268`  |
| 3111   | Layout 4             | `35a7a720e268`  |
| 3103   | Layout 4             | `35a7a720e268`  |
| 3095   | Layout 4             | `35a7a720e268`  |
| 3086   | Layout 4             | `35a7a720e268`  |
| 3072   | Layout 4             | `35a7a720e268`  |
| 3062   | Layout 4             | `35a7a720e268`  |
| 3052   | Layout 4             | `35a7a720e268`  |
| 3045   | Layout 4             | `35a7a720e268`  |
| 3037   | Layout 4             | `35a7a720e268`  |
| 3030   | Layout 4             | `35a7a720e268`  |
| 3021   | Layout 4             | `35a7a720e268`  |
| 3012   | Layout 4             | `35a7a720e268`  |
| 3002   | Layout 4             | `35a7a720e268`  |
| 2995   | Layout 4             | `35a7a720e268`  |
| 2987   | Layout 4             | `35a7a720e268`  |
| 2978   | Layout 4             | `35a7a720e268`  |
| 2970   | Layout 4             | `35a7a720e268`  |
| 2959   | Layout 4             | `35a7a720e268`  |
| 2951   | Layout 4             | `35a7a720e268`  |
| 2942   | Layout 4             | `35a7a720e268`  |
| 2935   | Layout 4             | `35a7a720e268`  |
| 2932   | Layout 4             | `35a7a720e268`  |
| 2923   | Layout 4             | `35a7a720e268`  |
| 2919   | Layout 4             | `35a7a720e268`  |
| 2907   | Layout 4             | `35a7a720e268`  |
| 2900   | Layout 4             | `35a7a720e268`  |
| 2891   | Layout 4             | `35a7a720e268`  |
| 2882   | Layout 4             | `35a7a720e268`  |
| 2872   | Layout 4             | `35a7a720e268`  |
| 2863   | Layout 4             | `35a7a720e268`  |
| 2855   | Layout 4             | `35a7a720e268`  |
| 2849   | Layout 4             | `35a7a720e268`  |
| 2844   | Layout 4             | `35a7a720e268`  |
| 2834   | Layout 4             | `35a7a720e268`  |
| 2825   | Layout 4             | `35a7a720e268`  |
| 2819   | Layout 4             | `35a7a720e268`  |
| 2811   | Layout 4             | `35a7a720e268`  |
| 2803   | Layout 4             | `35a7a720e268`  |
| 2794   | Layout 4             | `35a7a720e268`  |
| 2783   | Layout 3             | `35a7a720e268`  |
| 2774   | Layout 3             | `35a7a720e268`  |
| 2765   | Layout 3             | `35a7a720e268`  |
| 2756   | Layout 3             | `35a7a720e268`  |
| 2750   | Layout 3             | `35a7a720e268`  |
| 2743   | Layout 3             | `35a7a720e268`  |
| 2736   | Layout 3             | `35a7a720e268`  |
| 2726   | Layout 3             | `35a7a720e268`  |
| 2717   | Layout 3             | `35a7a720e268`  |
| 2709   | Layout 3             | `35a7a720e268`  |
| 2703   | Layout 3             | `35a7a720e268`  |
| 2695   | Layout 3             | `35a7a720e268`  |
| 2684   | Layout 3             | `35a7a720e268`  |
| 2672   | Layout 3             | `35a7a720e268`  |
| 2665   | Layout 3             | `35a7a720e268`  |
| 2657   | Layout 3             | `35a7a720e268`  |
| 2649   | Layout 3             | `35a7a720e268`  |
| 2644   | Layout 3             | `35a7a720e268`  |
| 2637   | Layout 3             | `35a7a720e268`  |
| 2629   | Layout 3             | `35a7a720e268`  |
| 2619   | Layout 3             | `35a7a720e268`  |
| 2612   | Layout 3             | `35a7a720e268`  |
| 2606   | Layout 3             | `35a7a720e268`  |
| 2602   | Layout 3             | `35a7a720e268`  |
| 2601   | Layout 3             | `35a7a720e268`  |
| 2592   | Layout 3             | `35a7a720e268`  |
| 2583   | Layout 3             | `35a7a720e268`  |
| 2575   | Layout 3             | `35a7a720e268`  |
| 2567   | Layout 3             | `35a7a720e268`  |
| 2560   | Layout 3             | `35a7a720e268`  |
| 2553   | Layout 3             | `35a7a720e268`  |
| 2545   | Layout 3             | `35a7a720e268`  |
| 2538   | Layout 3             | `35a7a720e268`  |
| 2529   | Layout 3             | `35a7a720e268`  |
| 2519   | Layout 3             | `35a7a720e268`  |
| 2513   | Layout 3             | `35a7a720e268`  |
| 2510   | Layout 3             | `35a7a720e268`  |
| 2507   | Layout 3             | `35a7a720e268`  |
| 2503   | Layout 3             | `35a7a720e268`  |
| 2498   | Layout 3             | `35a7a720e268`  |
| 2492   | Layout 3             | `35a7a720e268`  |
| 2487   | Layout 3             | `35a7a720e268`  |
| 2480   | Layout 3             | `35a7a720e268`  |
| 2474   | Layout 3             | `35a7a720e268`  |
| 2468   | Layout 3             | `35a7a720e268`  |
| 2460   | Layout 3             | `35a7a720e268`  |
| 2453   | Layout 3             | `35a7a720e268`  |
| 2444   | Layout 3             | `35a7a720e268`  |
| 2438   | Layout 3             | `35a7a720e268`  |
| 2434   | Layout 3             | `35a7a720e268`  |
| 2429   | Layout 3             | `35a7a720e268`  |
| 2421   | Layout 3             | `35a7a720e268`  |
| 2414   | Layout 3             | `35a7a720e268`  |
| 2407   | Layout 3             | `35a7a720e268`  |
| 2401   | Layout 3             | `35a7a720e268`  |
| 2397   | Layout 3             | `35a7a720e268`  |
| 2393   | Layout 3             | `35a7a720e268`  |
| 2384   | Layout 3             | `35a7a720e268`  |
| 2378   | Layout 3             | `35a7a720e268`  |
| 2372   | Layout 3             | `35a7a720e268`  |
| 2358   | Layout 3             | `35a7a720e268`  |
| 2352   | Layout 3             | `35a7a720e268`  |
| 2347   | Layout 3             | `35a7a720e268`  |
| 2343   | Layout 3             | `35a7a720e268`  |
| 2335   | Layout 3             | `35a7a720e268`  |
| 2327   | Layout 3             | `35a7a720e268`  |
| 2324   | Layout 3             | `35a7a720e268`  |
| 2319   | Layout 3             | `35a7a720e268`  |
| 2313   | Layout 3             | `35a7a720e268`  |
| 2308   | Layout 3             | `35a7a720e268`  |
| 2302   | Layout 3             | `35a7a720e268`  |
| 2295   | Layout 3             | `35a7a720e268`  |
| 2290   | Layout 3             | `35a7a720e268`  |
| 2284   | Layout 3             | `35a7a720e268`  |
| 2276   | Layout 3             | `35a7a720e268`  |
| 2269   | Layout 3             | `35a7a720e268`  |
| 2259   | Layout 3             | `35a7a720e268`  |
| 2250   | Layout 3             | `35a7a720e268`  |
| 2243   | Layout 3             | `35a7a720e268`  |
| 2235   | Layout 3             | `35a7a720e268`  |
| 2229   | Layout 3             | `35a7a720e268`  |
| 2224   | Layout 3             | `35a7a720e268`  |
| 2218   | Layout 3             | `35a7a720e268`  |
| 2215   | Layout 3             | `35a7a720e268`  |
| 2207   | Layout 3             | `35a7a720e268`  |
| 2203   | Layout 3             | `35a7a720e268`  |
| 2196   | Layout 3             | `35a7a720e268`  |
| 2192   | Layout 3             | `35a7a720e268`  |
| 2189   | Layout 3             | `35a7a720e268`  |
| 2183   | Layout 3             | `35a7a720e268`  |
| 2179   | Layout 3             | `35a7a720e268`  |
| 2171   | Layout 3             | `35a7a720e268`  |
| 2163   | Layout 3             | `35a7a720e268`  |
| 2156   | Layout 3             | `35a7a720e268`  |
| 2151   | Layout 3             | `35a7a720e268`  |
| 2147   | Layout 3             | `35a7a720e268`  |
| 2142   | Layout 3             | `35a7a720e268`  |
| 2138   | Layout 3             | `35a7a720e268`  |
| 2134   | Layout 3             | `35a7a720e268`  |
| 2130   | Layout 3             | `35a7a720e268`  |
| 2122   | Layout 3             | `35a7a720e268`  |
| 2107   | Layout 3             | `35a7a720e268`  |
| 2098   | Layout 3             | `35a7a720e268`  |
| 2089   | Layout 3             | `35a7a720e268`  |
| 2081   | Layout 3             | `35a7a720e268`  |
| 2073   | Layout 3             | `35a7a720e268`  |
| 2067   | Layout 3             | `35a7a720e268`  |
| 2063   | Layout 3             | `35a7a720e268`  |
| 2059   | Layout 3             | `35a7a720e268`  |
| 2052   | Layout 3             | `35a7a720e268`  |
| 2044   | Layout 3             | `35a7a720e268`  |
| 2039   | Layout 3             | `35a7a720e268`  |
| 2032   | Layout 3             | `35a7a720e268`  |
| 2025   | Layout 3             | `35a7a720e268`  |
| 2011   | Layout 3             | `35a7a720e268`  |
| 2005   | Layout 3             | `35a7a720e268`  |
| 2000   | Layout 3             | `35a7a720e268`  |
| 1996   | Layout 3             | `35a7a720e268`  |
| 1991   | Layout 3             | `35a7a720e268`  |
| 1985   | Layout 3             | `35a7a720e268`  |
| 1980   | Layout 3             | `35a7a720e268`  |
| 1969   | Layout 3             | `35a7a720e268`  |
| 1964   | Layout 3             | `35a7a720e268`  |
| 1958   | Layout 3             | `35a7a720e268`  |
| 1950   | Layout 3             | `35a7a720e268`  |
| 1945   | Layout 2             | `35a7a720e268`  |
| 1937   | Layout 2             | `35a7a720e268`  |
| 1933   | Layout 2             | `35a7a720e268`  |
| 1927   | Layout 2             | `35a7a720e268`  |
| 1921   | Layout 2             | `35a7a720e268`  |
| 1914   | Layout 2             | `35a7a720e268`  |
| 1908   | Layout 2             | `35a7a720e268`  |
| 1897   | Layout 2             | `35a7a720e268`  |
| 1892   | Layout 2             | `35a7a720e268`  |
| 1886   | Layout 2             | `35a7a720e268`  |
| 1881   | Layout 2             | `35a7a720e268`  |
| 1871   | Layout 2             | `35a7a720e268`  |
| 1866   | Layout 2             | `35a7a720e268`  |
| 1862   | Layout 2             | `35a7a720e268`  |
| 1854   | Layout 2             | `35a7a720e268`  |
| 1846   | Layout 2             | `35a7a720e268`  |
| 1838   | Layout 2             | `35a7a720e268`  |
| 1832   | Layout 2             | `35a7a720e268`  |
| 1826   | Layout 2             | `35a7a720e268`  |
| 1822   | Layout 2             | `35a7a720e268`  |
| 1818   | Layout 2             | `35a7a720e268`  |
| 1804   | Layout 2             | `35a7a720e268`  |
| 1794   | Layout 2             | `35a7a720e268`  |
| 1790   | Layout 2             | `35a7a720e268`  |
| 1784   | Layout 2             | `35a7a720e268`  |
| 1774   | Layout 2             | `35a7a720e268`  |
| 1771   | Layout 2             | `35a7a720e268`  |
| 1762   | Layout 2             | `35a7a720e268`  |
| 1759   | Layout 2             | `35a7a720e268`  |
| 1754   | Layout 2             | `35a7a720e268`  |
| 1749   | Layout 2             | `35a7a720e268`  |
| 1743   | Layout 2             | `35a7a720e268`  |
| 1737   | Layout 2             | `35a7a720e268`  |
| 1731   | Layout 2             | `35a7a720e268`  |
| 1725   | Layout 2             | `35a7a720e268`  |
| 1717   | Layout 2             | `35a7a720e268`  |
| 1710   | Layout 2             | `35a7a720e268`  |
| 1704   | Layout 2             | `35a7a720e268`  |
| 1698   | Layout 2             | `35a7a720e268`  |
| 1690   | Layout 2             | `35a7a720e268`  |
| 1685   | Layout 2             | `35a7a720e268`  |
| 1680   | Layout 2             | `35a7a720e268`  |
| 1674   | Layout 2             | `35a7a720e268`  |
| 1668   | Layout 2             | `35a7a720e268`  |
| 1659   | Layout 2             | `35a7a720e268`  |
| 1649   | Layout 2             | `35a7a720e268`  |
| 1642   | Layout 1             | `35a7a720e268`  |
| 1636   | Layout 1             | `35a7a720e268`  |
| 1628   | Layout 1             | `35a7a720e268`  |
| 1622   | Layout 1             | `35a7a720e268`  |
| 1614   | Layout 1             | `35a7a720e268`  |
| 1608   | Layout 1             | `35a7a720e268`  |
| 1602   | Layout 1             | `35a7a720e268`  |
| 1598   | Layout 1             | `35a7a720e268`  |
| 1594   | Layout 1             | `35a7a720e268`  |
| 1590   | Layout 1             | `35a7a720e268`  |
| 1587   | Layout 1             | `35a7a720e268`  |
| 1584   | Layout 1             | `35a7a720e268`  |
| 1579   | Layout 1             | `35a7a720e268`  |
| 1572   | Layout 1             | `35a7a720e268`  |
| 1565   | Layout 1             | `35a7a720e268`  |
| 1559   | Layout 1             | `35a7a720e268`  |
| 1554   | Layout 1             | `35a7a720e268`  |
| 1547   | Layout 1             | `35a7a720e268`  |
| 1537   | Layout 1             | `35a7a720e268`  |
| 1529   | Layout 1             | `35a7a720e268`  |
| 1524   | Layout 1             | `35a7a720e268`  |
| 1519   | Layout 1             | `35a7a720e268`  |
| 1509   | Layout 1             | `35a7a720e268`  |
| 1506   | Layout 1             | `35a7a720e268`  |
| 1504   | Layout 1             | `35a7a720e268`  |
| 1500   | Layout 1             | `35a7a720e268`  |
| 1493   | Layout 1             | `35a7a720e268`  |
| 1489   | Layout 1             | `35a7a720e268`  |
| 1485   | Layout 1             | `35a7a720e268`  |
| 1481   | Layout 1             | `35a7a720e268`  |
| 1474   | Layout 1             | `35a7a720e268`  |
| 1466   | Layout 1             | `35a7a720e268`  |
| 1462   | Layout 1             | `35a7a720e268`  |
| 1459   | Layout 1             | `35a7a720e268`  |
| 1453   | Layout 1             | `35a7a720e268`  |
| 1450   | Layout 1             | `35a7a720e268`  |
| 1445   | Layout 1             | `35a7a720e268`  |
| 1439   | Layout 1             | `35a7a720e268`  |
| 1433   | Layout 1             | `35a7a720e268`  |
| 1430   | Layout 1             | `35a7a720e268`  |
| 1426   | Layout 1             | `35a7a720e268`  |
| 1421   | Layout 1             | `35a7a720e268`  |
| 1417   | Layout 1             | `35a7a720e268`  |
| 1416   | Layout 1             | `35a7a720e268`  |
| 1409   | Layout 1             | `35a7a720e268`  |
| 1405   | Layout 1             | `35a7a720e268`  |
| 1401   | Layout 1             | `35a7a720e268`  |
| 1396   | Layout 1             | `35a7a720e268`  |
| 1391   | Layout 1             | `35a7a720e268`  |
| 1390   | Layout 1             | `35a7a720e268`  |
| 1386   | Layout 1             | `35a7a720e268`  |
| 1381   | Layout 1             | `35a7a720e268`  |
| 1379   | Layout 1             | `35a7a720e268`  |
| 1372   | Layout 1             | `35a7a720e268`  |
| 1366   | Layout 1             | `35a7a720e268`  |
| 1364   | Layout 1             | `35a7a720e268`  |
| 1363   | Layout 1             | `35a7a720e268`  |
| 1360   | Layout 1             | `35a7a720e268`  |
| 1358   | Layout 1             | `35a7a720e268`  |
| 1355   | Layout 1             | `35a7a720e268`  |
| 1351   | Layout 1             | `35a7a720e268`  |
| 1348   | Layout 1             | `35a7a720e268`  |
| 1346   | Layout 1             | `35a7a720e268`  |
| 1341   | Layout 1             | `35a7a720e268`  |
| 1340   | Layout 1             | `35a7a720e268`  |
| 1338   | Layout 1             | `35a7a720e268`  |
| 1335   | Layout 1             | `35a7a720e268`  |
| 1333   | Layout 1             | `35a7a720e268`  |
| 1329   | Layout 1             | `35a7a720e268`  |
| 1327   | Layout 1             | `35a7a720e268`  |
| 1324   | No documented layout | `35a7a720e268`  |
| 1321   | No documented layout | `35a7a720e268`  |
| 1319   | No documented layout | `35a7a720e268`  |
| 1318   | No documented layout | `35a7a720e268`  |
| 1316   | No documented layout | `35a7a720e268`  |
| 1313   | No documented layout | `35a7a720e268`  |
| 1311   | No documented layout | `35a7a720e268`  |
| 1309   | No documented layout | `35a7a720e268`  |
| 1304   | No documented layout | `35a7a720e268`  |
| 1292   | No documented layout | `35a7a720e268`  |
| 1286   | No documented layout | `35a7a720e268`  |
| 1280   | No file              | `35a7a720e268`  |
| 1276   | No file              | `35a7a720e268`  |
| 1267   | No file              | `35a7a720e268`  |
| 1261   | No file              | `35a7a720e268`  |
| 1256   | No file              | `35a7a720e268`  |
| 1250   | No file              | `35a7a720e268`  |
| 1246   | No file              | `35a7a720e268`  |
| 1239   | No file              | `35a7a720e268`  |
| 1230   | No file              | `35a7a720e268`  |
| 1226   | No file              | `35a7a720e268`  |
| 1220   | No file              | `35a7a720e268`  |
| 1217   | No file              | `35a7a720e268`  |
| 1211   | No file              | `35a7a720e268`  |
| 1210   | No file              | `35a7a720e268`  |
| 1208   | No file              | `35a7a720e268`  |
| 1203   | No file              | `35a7a720e268`  |
| 1197   | No file              | `35a7a720e268`  |
| 1194   | No file              | `35a7a720e268`  |
| 1192   | No file              | `35a7a720e268`  |
| 1187   | No file              | `35a7a720e268`  |
| 1183   | No file              | `35a7a720e268`  |
| 1177   | No file              | `35a7a720e268`  |
| 1173   | No file              | `35a7a720e268`  |
| 1167   | No file              | `35a7a720e268`  |
| 1164   | No file              | `35a7a720e268`  |
| 1156   | No file              | `35a7a720e268`  |
| 1149   | No file              | `35a7a720e268`  |
| 1144   | No file              | `35a7a720e268`  |
| 1137   | No file              | `35a7a720e268`  |
| 1132   | No file              | `35a7a720e268`  |
| 1127   | No file              | `35a7a720e268`  |
| 1122   | No file              | `35a7a720e268`  |
| 1118   | No file              | `35a7a720e268`  |
| 1114   | No file              | `35a7a720e268`  |
| 1109   | No file              | `35a7a720e268`  |
| 1102   | No file              | `35a7a720e268`  |
| 1096   | No file              | `35a7a720e268`  |
| 1088   | No file              | `35a7a720e268`  |
| 1081   | No file              | `35a7a720e268`  |
| 1076   | No file              | `35a7a720e268`  |
| 1069   | No file              | `35a7a720e268`  |
| 1064   | No file              | `35a7a720e268`  |
| 1058   | No file              | `35a7a720e268`  |
| 1051   | No file              | `35a7a720e268`  |
| 1044   | No file              | `35a7a720e268`  |
| 1036   | No file              | `35a7a720e268`  |
| 1026   | No file              | `35a7a720e268`  |
| 1016   | No file              | `35a7a720e268`  |
| 1009   | No file              | `35a7a720e268`  |
| 1005   | No file              | `35a7a720e268`  |
| 1000   | No file              | `35a7a720e268`  |
| 998    | No file              | `35a7a720e268`  |
| 990    | No file              | `35a7a720e268`  |
| 979    | No file              | `35a7a720e268`  |
| 972    | No file              | `35a7a720e268`  |
| 963    | No file              | `35a7a720e268`  |
| 955    | No file              | `35a7a720e268`  |
| 946    | No file              | `35a7a720e268`  |
| 938    | No file              | `35a7a720e268`  |
| 927    | No file              | `35a7a720e268`  |
| 911    | No file              | `35a7a720e268`  |
| 904    | No file              | `35a7a720e268`  |
| 899    | No file              | `35a7a720e268`  |
| 894    | No file              | `35a7a720e268`  |
| 885    | No file              | `35a7a720e268`  |
| 879    | No file              | `35a7a720e268`  |
| 872    | No file              | `35a7a720e268`  |
| 864    | No file              | `35a7a720e268`  |
| 855    | No file              | `35a7a720e268`  |
| 853    | No file              | `35a7a720e268`  |
| 845    | No file              | `35a7a720e268`  |
| 837    | No file              | `35a7a720e268`  |
| 829    | No file              | `35a7a720e268`  |
| 822    | No file              | `35a7a720e268`  |
| 814    | No file              | `35a7a720e268`  |
| 805    | No file              | `35a7a720e268`  |
| 794    | No file              | `35a7a720e268`  |
| 787    | No file              | `35a7a720e268`  |
| 780    | No file              | `35a7a720e268`  |
| 771    | No file              | `35a7a720e268`  |
| 760    | No file              | `35a7a720e268`  |
| 748    | No file              | `35a7a720e268`  |
| 741    | No file              | `35a7a720e268`  |
| 736    | No file              | `35a7a720e268`  |
| 731    | No file              | `35a7a720e268`  |
| 723    | No file              | `35a7a720e268`  |
| 711    | No file              | `35a7a720e268`  |
| 707    | No file              | `35a7a720e268`  |
| 697    | No file              | `35a7a720e268`  |
| 689    | No file              | `35a7a720e268`  |
| 683    | No file              | `35a7a720e268`  |
| 678    | No file              | `35a7a720e268`  |
| 670    | No file              | `35a7a720e268`  |
| 661    | No file              | `35a7a720e268`  |
| 656    | No file              | `35a7a720e268`  |
| 652    | No file              | `35a7a720e268`  |
| 643    | No file              | `35a7a720e268`  |
| 637    | No file              | `35a7a720e268`  |
| 630    | No file              | `35a7a720e268`  |
| 627    | No file              | `35a7a720e268`  |
| 621    | No file              | `35a7a720e268`  |
| 617    | No file              | `35a7a720e268`  |
| 615    | No file              | `35a7a720e268`  |
| 606    | No file              | `35a7a720e268`  |
| 599    | No file              | `35a7a720e268`  |
| 592    | No file              | `35a7a720e268`  |
| 586    | No file              | `35a7a720e268`  |
| 577    | No file              | `35a7a720e268`  |
| 569    | No file              | `35a7a720e268`  |
| 561    | No file              | `35a7a720e268`  |
| 554    | No file              | `35a7a720e268`  |
| 542    | No file              | `35a7a720e268`  |
| 532    | No file              | `35a7a720e268`  |
| 531    | No file              | `35a7a720e268`  |
| 526    | No file              | `35a7a720e268`  |
| 521    | No file              | `35a7a720e268`  |
| 517    | No file              | `35a7a720e268`  |
| 510    | No file              | `35a7a720e268`  |
| 508    | No file              | `35a7a720e268`  |
| 504    | No file              | `35a7a720e268`  |
| 497    | No file              | `35a7a720e268`  |
| 491    | No file              | `35a7a720e268`  |
| 485    | No file              | `35a7a720e268`  |
| 478    | No file              | `35a7a720e268`  |
| 472    | No file              | `35a7a720e268`  |
| 466    | No file              | `35a7a720e268`  |
| 457    | No file              | `35a7a720e268`  |
| 452    | No file              | `35a7a720e268`  |
| 449    | No file              | `35a7a720e268`  |
| 435    | No file              | `35a7a720e268`  |

<!-- versions:end -->

## Companion Files

| File                     | Required | Role                                           |
| ------------------------ | -------- | ---------------------------------------------- |
| `cashproductoffset.dbss` | Required | Maps product ID to a block offset and size     |
| `languagedata_en.loc`    | Optional | Product name and description (`str_type=50`), name of the linked item (`str_type=0`) |

All multi-byte values are little-endian.

## Layout 5

### File Layout

| Offset  | Type         | Field  | Notes                                      |
| ------- | ------------ | ------ | ------------------------------------------ |
| `+0x00` | u32          | count  | Block count                                |
| `+0x04` | Block[count] | blocks | Back to back to the end of the file        |

### Block (variable: 399 bytes + texts, size from `cashproductoffset.dbss`)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | product_id | Equals the index key |
| `+0x04` | str16 | name_kr | Product name |
| `name_kr+0x00` | str16 | display_name_kr | Name the shop shows. Repeats `name_kr` where the sheet has none |
| `display_name_kr+0x00` | str16 | display_sub_name_kr | Second name line, often empty |
| `display_sub_name_kr+0x00` | str16 | product_desc_kr | Description, with `<PAColor...>` tags |
| `product_desc_kr+0x00` | u32 | display_order | Order in the shop, `getOrder()` |
| `product_desc_kr+0x04` | u64 | class_mask | Bit `n` set: class type `n` can use the product. `0`: every class |
| `product_desc_kr+0x0C` | u32 | offer_group | Products offered together, `0` for none. A key of [`cashproduct_grouplist.bss`](../bss/cashproduct_grouplist_bss.md) |
| `product_desc_kr+0x10` | u8 | product_tag | Tag on the tile, `getTag()`. Taken from the category, see Values From the Category |
| `product_desc_kr+0x11` | i64 | discount_price | `0` in the file, see Sale Periods |
| `product_desc_kr+0x19` | u8 | is_mall_display | `1`: the shop lists the product |
| `product_desc_kr+0x1A` | str16 | sales_start_period | Empty in the file, see Sale Periods |
| `sales_start_period+0x00` | str16 | sales_end_period | Empty in the file, see Sale Periods |
| `sales_end_period+0x00` | str16 | discount_start_period | Empty in the file, see Sale Periods |
| `discount_start_period+0x00` | str16 | discount_end_period | Empty in the file, see Sale Periods |
| `discount_end_period+0x00` | u8 | has_sales_day_of_week | `0` in the file, see Sale Periods |
| `discount_end_period+0x01` | u8[7] | sales_day_of_week | `0` in the file, see Sale Periods |
| `discount_end_period+0x08` | str8 | package_icon | Shop tile, see Icon Path |
| `package_icon+0x00` | str8 | package_view_icon | Empty in the file |
| `package_view_icon+0x00` | str8 | package_detail_icon | Empty in the file |
| `package_detail_icon+0x00` | u32[10] | product_item_key | Items the product grants, filled from slot 0, `0` in unused slots |
| `package_detail_icon+0x28` | u64[10] | stack_count | Count of the item in the same slot |
| `package_detail_icon+0x78` | u8 | purchase_subject | Who the limit counts for, see Limit Types |
| `package_detail_icon+0x79` | u32 | purchase_count_limit | Purchases allowed, `0` without a limit |
| `package_detail_icon+0x7D` | u32 | purchase_group_no | Group of [`purchaselimitgroup.dbss`](purchaselimitgroup_dbss.md), `0` for none |
| `package_detail_icon+0x81` | u32[3] | related_product_no | Related products. `0` in the file |
| `package_detail_icon+0x8D` | u16 | display_filter | Order within the offer group, see Display Filter |
| `package_detail_icon+0x8F` | u32 | show_window_character_key | Character shown in the preview, a key of [`characterstatic.dbss`](characterstatic_dbss.md), `0` for none |
| `package_detail_icon+0x93` | u16 | required_challenge_key | `0` in the file |
| `package_detail_icon+0x95` | u32 | product_item_count | Filled slots of `product_item_key` |
| `package_detail_icon+0x99` | u32 | reset_hour | Hour at which the limit resets |
| `package_detail_icon+0x9D` | u8 | reset_type | How often the limit resets, see Reset Types |
| `package_detail_icon+0x9E` | Coupon Category | coupon_category | Main category path of the product |
| `package_detail_icon+0xA6` | Sub Category | coupon_category_sub1 | Second path |
| `package_detail_icon+0xAC` | Sub Category | coupon_category_sub2 | Third path |
| `package_detail_icon+0xB2` | u32[3] | sub_cash_product_no | Products this one bundles, `0` in unused slots |
| `package_detail_icon+0xBE` | u64[3] | sub_product_item_count | `product_item_count` of the bundled product in the same slot |
| `package_detail_icon+0xD6` | u32 | sub_item_count | Sum of `sub_product_item_count` |
| `package_detail_icon+0xDA` | u8 | adult | `1`: adult product, `isAdultProduct()` |
| `package_detail_icon+0xDB` | u16 | choose_product | `choose_key` of [`cashchoose.dbss`](cashchoose_dbss.md), `0` for none |
| `package_detail_icon+0xDD` | u8 | event_cart_apply_type | Event carts the product goes in, see Event Cart Types |
| `package_detail_icon+0xDE` | u8 | is_main_product | `1`: main product of its offer group |
| `package_detail_icon+0xDF` | u8 | is_useable | Taken from the category, see Values From the Category |
| `package_detail_icon+0xE0` | u8 | special_category_type | Taken from the category, see Values From the Category |
| `package_detail_icon+0xE1` | i32 | display_percent | Discount shown on the tile in percent, `getDiscountPercent()` |
| `package_detail_icon+0xE5` | u8 | is_random_box | `1`: random box |
| `package_detail_icon+0xE6` | str16 | buy_condition | Condition call such as `getlevel()>55;`, empty for none |
| `buy_condition+0x00` | u8 | price_type | See [Price Types](cashproductcategory_dbss.md#price-types) |
| `buy_condition+0x01` | u64 | price | Price in that currency |
| `buy_condition+0x09` | u32 | text_no | Row of the texts in the split language files. `0` in the file |
| `buy_condition+0x0D` | u32 | guild_product | Key of [`guildgiveaway.bss`](../bss/guildgiveaway_bss.md), `0` for none |
| `buy_condition+0x11` | u8 | policy_able | `isDisplayCashProductPolicy()`: `1` shows the policy text |
| `buy_condition+0x12` | u8 | is_gallery | Column `isGallery`, see Open Questions |
| `buy_condition+0x13` | str16 | web_keyword | Page of the Web button, see Web Page |
| `web_keyword+0x00` | str16 | web_hash_id | Section of that page, see Web Page |

### Coupon Category (8 bytes)

| Offset  | Type | Field  | Notes                                        |
| ------- | ---- | ------ | -------------------------------------------- |
| `+0x00` | i16  | main   | Main category of [`cashproductcategory.dbss`](cashproductcategory_dbss.md) |
| `+0x02` | i16  | middle | Middle category, `-1` for none               |
| `+0x04` | i16  | small  | Small category, `-1` for none                |
| `+0x06` | i16  | tiny   | Tiny category, `-1` for none                 |

### Sub Category (6 bytes)

| Offset  | Type | Field  | Notes                                        |
| ------- | ---- | ------ | -------------------------------------------- |
| `+0x00` | i16  | main   | As in Coupon Category, `-1` without a path   |
| `+0x02` | i16  | middle | As in Coupon Category                        |
| `+0x04` | i16  | small  | `-1` on every product of clients 1784 and 3561 |

### `cashproductoffset.dbss`

Unlike most offset companions this file has no `PABR` magic and no trailer: a
4-byte count and the rows.

| Offset  | Type              | Field | Notes                                               |
| ------- | ----------------- | ----- | --------------------------------------------------- |
| `+0x00` | u32               | count | Number of rows; equals the `cashproduct.dbss` count |
| `+0x04` | Offset Row[count] | rows  | One per block, see Offset Row                              |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                          |
| ------- | ---- | ----------- | ---------------------------------------------- |
| `+0x00` | u32  | product_id  | Cash product ID; repeated at the block start   |
| `+0x04` | u32  | data_offset | Byte offset of the block in `cashproduct.dbss` |
| `+0x08` | u32  | data_size   | Block length in bytes                          |

Rows are contiguous: `data_offset + data_size` equals the next row's
`data_offset`.

## Layout 4

### Block (variable: 397 bytes + texts, size from `cashproductoffset.dbss`)

`show_window_character_key` is a u16.

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | product_id |  |
| `+0x04` | str16 | name_kr |  |
| `name_kr+0x00` | str16 | display_name_kr |  |
| `display_name_kr+0x00` | str16 | display_sub_name_kr |  |
| `display_sub_name_kr+0x00` | str16 | product_desc_kr |  |
| `product_desc_kr+0x00` | u32 | display_order |  |
| `product_desc_kr+0x04` | u64 | class_mask |  |
| `product_desc_kr+0x0C` | u32 | offer_group |  |
| `product_desc_kr+0x10` | u8 | product_tag |  |
| `product_desc_kr+0x11` | i64 | discount_price |  |
| `product_desc_kr+0x19` | u8 | is_mall_display |  |
| `product_desc_kr+0x1A` | str16 | sales_start_period |  |
| `sales_start_period+0x00` | str16 | sales_end_period |  |
| `sales_end_period+0x00` | str16 | discount_start_period |  |
| `discount_start_period+0x00` | str16 | discount_end_period |  |
| `discount_end_period+0x00` | u8 | has_sales_day_of_week |  |
| `discount_end_period+0x01` | u8[7] | sales_day_of_week |  |
| `discount_end_period+0x08` | str8 | package_icon |  |
| `package_icon+0x00` | str8 | package_view_icon |  |
| `package_view_icon+0x00` | str8 | package_detail_icon |  |
| `package_detail_icon+0x00` | u32[10] | product_item_key |  |
| `package_detail_icon+0x28` | u64[10] | stack_count |  |
| `package_detail_icon+0x78` | u8 | purchase_subject |  |
| `package_detail_icon+0x79` | u32 | purchase_count_limit |  |
| `package_detail_icon+0x7D` | u32 | purchase_group_no |  |
| `package_detail_icon+0x81` | u32[3] | related_product_no |  |
| `package_detail_icon+0x8D` | u16 | display_filter |  |
| `package_detail_icon+0x8F` | u16 | show_window_character_key |  |
| `package_detail_icon+0x91` | u16 | required_challenge_key |  |
| `package_detail_icon+0x93` | u32 | product_item_count |  |
| `package_detail_icon+0x97` | u32 | reset_hour |  |
| `package_detail_icon+0x9B` | u8 | reset_type |  |
| `package_detail_icon+0x9C` | Coupon Category | coupon_category |  |
| `package_detail_icon+0xA4` | Sub Category | coupon_category_sub1 |  |
| `package_detail_icon+0xAA` | Sub Category | coupon_category_sub2 |  |
| `package_detail_icon+0xB0` | u32[3] | sub_cash_product_no |  |
| `package_detail_icon+0xBC` | u64[3] | sub_product_item_count |  |
| `package_detail_icon+0xD4` | u32 | sub_item_count |  |
| `package_detail_icon+0xD8` | u8 | adult |  |
| `package_detail_icon+0xD9` | u16 | choose_product |  |
| `package_detail_icon+0xDB` | u8 | event_cart_apply_type |  |
| `package_detail_icon+0xDC` | u8 | is_main_product |  |
| `package_detail_icon+0xDD` | u8 | is_useable |  |
| `package_detail_icon+0xDE` | u8 | special_category_type |  |
| `package_detail_icon+0xDF` | i32 | display_percent |  |
| `package_detail_icon+0xE3` | u8 | is_random_box |  |
| `package_detail_icon+0xE4` | str16 | buy_condition |  |
| `buy_condition+0x00` | u8 | price_type |  |
| `buy_condition+0x01` | u64 | price |  |
| `buy_condition+0x09` | u32 | text_no |  |
| `buy_condition+0x0D` | u32 | guild_product |  |
| `buy_condition+0x11` | u8 | policy_able |  |
| `buy_condition+0x12` | u8 | is_gallery |  |
| `buy_condition+0x13` | str16 | web_keyword |  |
| `web_keyword+0x00` | str16 | web_hash_id |  |

## Layout 3

### Block (variable: 381 bytes + texts, size from `cashproductoffset.dbss`)

No web texts: the block ends at `is_gallery`.

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | product_id |  |
| `+0x04` | str16 | name_kr |  |
| `name_kr+0x00` | str16 | display_name_kr |  |
| `display_name_kr+0x00` | str16 | display_sub_name_kr |  |
| `display_sub_name_kr+0x00` | str16 | product_desc_kr |  |
| `product_desc_kr+0x00` | u32 | display_order |  |
| `product_desc_kr+0x04` | u64 | class_mask |  |
| `product_desc_kr+0x0C` | u32 | offer_group |  |
| `product_desc_kr+0x10` | u8 | product_tag |  |
| `product_desc_kr+0x11` | i64 | discount_price |  |
| `product_desc_kr+0x19` | u8 | is_mall_display |  |
| `product_desc_kr+0x1A` | str16 | sales_start_period |  |
| `sales_start_period+0x00` | str16 | sales_end_period |  |
| `sales_end_period+0x00` | str16 | discount_start_period |  |
| `discount_start_period+0x00` | str16 | discount_end_period |  |
| `discount_end_period+0x00` | u8 | has_sales_day_of_week |  |
| `discount_end_period+0x01` | u8[7] | sales_day_of_week |  |
| `discount_end_period+0x08` | str8 | package_icon |  |
| `package_icon+0x00` | str8 | package_view_icon |  |
| `package_view_icon+0x00` | str8 | package_detail_icon |  |
| `package_detail_icon+0x00` | u32[10] | product_item_key |  |
| `package_detail_icon+0x28` | u64[10] | stack_count |  |
| `package_detail_icon+0x78` | u8 | purchase_subject |  |
| `package_detail_icon+0x79` | u32 | purchase_count_limit |  |
| `package_detail_icon+0x7D` | u32 | purchase_group_no |  |
| `package_detail_icon+0x81` | u32[3] | related_product_no |  |
| `package_detail_icon+0x8D` | u16 | display_filter |  |
| `package_detail_icon+0x8F` | u16 | show_window_character_key |  |
| `package_detail_icon+0x91` | u16 | required_challenge_key |  |
| `package_detail_icon+0x93` | u32 | product_item_count |  |
| `package_detail_icon+0x97` | u32 | reset_hour |  |
| `package_detail_icon+0x9B` | u8 | reset_type |  |
| `package_detail_icon+0x9C` | Coupon Category | coupon_category |  |
| `package_detail_icon+0xA4` | Sub Category | coupon_category_sub1 |  |
| `package_detail_icon+0xAA` | Sub Category | coupon_category_sub2 |  |
| `package_detail_icon+0xB0` | u32[3] | sub_cash_product_no |  |
| `package_detail_icon+0xBC` | u64[3] | sub_product_item_count |  |
| `package_detail_icon+0xD4` | u32 | sub_item_count |  |
| `package_detail_icon+0xD8` | u8 | adult |  |
| `package_detail_icon+0xD9` | u16 | choose_product |  |
| `package_detail_icon+0xDB` | u8 | event_cart_apply_type |  |
| `package_detail_icon+0xDC` | u8 | is_main_product |  |
| `package_detail_icon+0xDD` | u8 | is_useable |  |
| `package_detail_icon+0xDE` | u8 | special_category_type |  |
| `package_detail_icon+0xDF` | i32 | display_percent |  |
| `package_detail_icon+0xE3` | u8 | is_random_box |  |
| `package_detail_icon+0xE4` | str16 | buy_condition |  |
| `buy_condition+0x00` | u8 | price_type |  |
| `buy_condition+0x01` | u64 | price |  |
| `buy_condition+0x09` | u32 | text_no |  |
| `buy_condition+0x0D` | u32 | guild_product |  |
| `buy_condition+0x11` | u8 | policy_able |  |
| `buy_condition+0x12` | u8 | is_gallery |  |

## Layout 2

### Block (variable: 380 bytes + texts, size from `cashproductoffset.dbss`)

No `is_gallery`: the block ends at `policy_able`.

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | product_id |  |
| `+0x04` | str16 | name_kr |  |
| `name_kr+0x00` | str16 | display_name_kr |  |
| `display_name_kr+0x00` | str16 | display_sub_name_kr |  |
| `display_sub_name_kr+0x00` | str16 | product_desc_kr |  |
| `product_desc_kr+0x00` | u32 | display_order |  |
| `product_desc_kr+0x04` | u64 | class_mask |  |
| `product_desc_kr+0x0C` | u32 | offer_group |  |
| `product_desc_kr+0x10` | u8 | product_tag |  |
| `product_desc_kr+0x11` | i64 | discount_price |  |
| `product_desc_kr+0x19` | u8 | is_mall_display |  |
| `product_desc_kr+0x1A` | str16 | sales_start_period |  |
| `sales_start_period+0x00` | str16 | sales_end_period |  |
| `sales_end_period+0x00` | str16 | discount_start_period |  |
| `discount_start_period+0x00` | str16 | discount_end_period |  |
| `discount_end_period+0x00` | u8 | has_sales_day_of_week |  |
| `discount_end_period+0x01` | u8[7] | sales_day_of_week |  |
| `discount_end_period+0x08` | str8 | package_icon |  |
| `package_icon+0x00` | str8 | package_view_icon |  |
| `package_view_icon+0x00` | str8 | package_detail_icon |  |
| `package_detail_icon+0x00` | u32[10] | product_item_key |  |
| `package_detail_icon+0x28` | u64[10] | stack_count |  |
| `package_detail_icon+0x78` | u8 | purchase_subject |  |
| `package_detail_icon+0x79` | u32 | purchase_count_limit |  |
| `package_detail_icon+0x7D` | u32 | purchase_group_no |  |
| `package_detail_icon+0x81` | u32[3] | related_product_no |  |
| `package_detail_icon+0x8D` | u16 | display_filter |  |
| `package_detail_icon+0x8F` | u16 | show_window_character_key |  |
| `package_detail_icon+0x91` | u16 | required_challenge_key |  |
| `package_detail_icon+0x93` | u32 | product_item_count |  |
| `package_detail_icon+0x97` | u32 | reset_hour |  |
| `package_detail_icon+0x9B` | u8 | reset_type |  |
| `package_detail_icon+0x9C` | Coupon Category | coupon_category |  |
| `package_detail_icon+0xA4` | Sub Category | coupon_category_sub1 |  |
| `package_detail_icon+0xAA` | Sub Category | coupon_category_sub2 |  |
| `package_detail_icon+0xB0` | u32[3] | sub_cash_product_no |  |
| `package_detail_icon+0xBC` | u64[3] | sub_product_item_count |  |
| `package_detail_icon+0xD4` | u32 | sub_item_count |  |
| `package_detail_icon+0xD8` | u8 | adult |  |
| `package_detail_icon+0xD9` | u16 | choose_product |  |
| `package_detail_icon+0xDB` | u8 | event_cart_apply_type |  |
| `package_detail_icon+0xDC` | u8 | is_main_product |  |
| `package_detail_icon+0xDD` | u8 | is_useable |  |
| `package_detail_icon+0xDE` | u8 | special_category_type |  |
| `package_detail_icon+0xDF` | i32 | display_percent |  |
| `package_detail_icon+0xE3` | u8 | is_random_box |  |
| `package_detail_icon+0xE4` | str16 | buy_condition |  |
| `buy_condition+0x00` | u8 | price_type |  |
| `buy_condition+0x01` | u64 | price |  |
| `buy_condition+0x09` | u32 | text_no |  |
| `buy_condition+0x0D` | u32 | guild_product |  |
| `buy_condition+0x11` | u8 | policy_able |  |

## Layout 1

The start of the block, for the clients the layouts above do not fit.

### Block (variable: 12 bytes, size from `cashproductoffset.dbss`)

| Offset         | Type        | Field              | Notes                                      |
| -------------- | ----------- | ------------------ | ------------------------------------------ |
| `+0x00`        | u32         | product_id         |                                            |
| `+0x04`        | str16       | name_kr            |                                            |
| `name_kr+0x00` | bytes[rest] | unknown_after_name_kr | Further texts and numbers. The parser finds the icon as the first text with the `(length, 0, ASCII)` shape of a `str8` and the first item as the u32 16 bytes after it |

## Icon Path

Stored paths begin with `Icon/`, so the PAZ path is the stored value
prefixed with `ui_texture/`, matched case-insensitively:

```text
Icon/New_Icon/09_Cash/03_Product/00105099.dds
  -> ui_texture/icon/new_icon/09_cash/03_product/00105099.dds
```

[`itemenchant.dbss`](itemenchant_dbss.md) paths start at `New_Icon/` instead
and take the prefix `ui_texture/icon/`. All 30,289 products of client 3561
have a tile, 15,942 different ones.

## Limit Types

`purchase_subject` holds `CppEnums.CashPurchaseLimitType`, the value of
`getCashPurchaseLimitType()`:

| Value | Name          | Products (client 3561) |
| ----- | ------------- | ---------------------- |
| 0     | `None`        | 23,627                 |
| 1     | `AtCharacter` | 123                    |
| 2     | `AtAccount`   | 6,539                  |

`purchase_count_limit` is `0` on 23,627 products of client 3561, as many as
have no limit type.

## Reset Types

`reset_type` against the `ResetType` text of the version 1784 server sheet:

| Value | Sheet `ResetType` | Products (client 3561) |
| ----- | ----------------- | ---------------------- |
| 0     | `None`            | 4,784                  |
| 1     | `Day`             | 289                    |
| 2     | `Week`            | 1,566                  |
| 3     | `Month`           | 104                    |
| 5     | empty cell        | 23,546                 |

## Event Cart Types

A main category tab can have two events with a cart of their own, a list and
a slot event. [`panel_ingamecashshop.luac`](../lua/panel_ingamecashshop_luac.md)
enables a product's button for them by `getEventCartType()`:

| Value | Enabled event buttons | Products (client 3561) |
| ----- | --------------------- | ---------------------- |
| 0     | List and slot         | 0                      |
| 1     | List                  | 5,413                  |
| 2     | Slot                  | 0                      |
| 3     | None                  | 24,876                 |

## Display Filter

The detail panel of [`panel_ingamecashshop.luac`](../lua/panel_ingamecashshop_luac.md)
lists the products of an offer group sorted by `display_filter`, then by
`display_order`, then by product ID. A product with `1` or `11` gets a large
button with its `display_sub_name_kr`, every other one a small button. Client
3561 holds `0` to `16`, most often `12` (12,866 products), `0` (10,634) and
`11` (5,885).

## Values From the Category

Four fields repeat values of the [`cashproductcategory.dbss`](cashproductcategory_dbss.md)
row of a path. Each rule fits all 30,289 products of client 3561:

| Field                 | Rule                                                                   |
| --------------------- | ---------------------------------------------------------------------- |
| price_type            | `price_type` of the row of `coupon_category`                            |
| special_category_type | `special_category_type` of the same row                                 |
| is_useable            | `is_useable` of the main category's row when that row has the same `price_type`, else `0` |
| product_tag           | `tag_type` of the row of `coupon_category`. When that is `0`, the one of `coupon_category_sub2`, or of `coupon_category_sub1` when there is no third path |

## Sale Periods

`discount_price`, the four periods, `has_sales_day_of_week` and
`sales_day_of_week` are `0` or empty on every product of clients 1784 and
3561. The client reads their sheet columns only when a switch is on, and the
server sends them at run time, see
[`cashproductcachedata.bss`](../bss/cashproductcachedata_bss.md#field-names).

## Web Page

`getWebKeyword()` and `getWebHashID()` return the two web texts.
[`panel_ingamecashshop.luac`](../lua/panel_ingamecashshop_luac.md) shows its
Web button only when both are filled, and
[`panel_window_expiriencewiki_all_2.luac`](../lua/panel_window_expiriencewiki_all_2_luac.md)
opens the page: the keyword goes at the end of the address and the hash ID is its
hash. Client 3561 fills both on 1,197 products, such as `styling` with `P1`, and
none has only one. Client 2794 is the first with the texts in the block, and
fills both on 7 products. Its shop script is also the first to call
`getWebKeyword()`.

## Field Names

The record reader and writer in the decompiled version 1784 server and game
code give the order of the fields, and the `CashProduct_Table` sheet of the
version 1784 server datasheets gives most names. It holds 11,836 products, all
11,517 of client 1784 among them:

| Field                     | Column                                                       | Same value (client 1784) |
| ------------------------- | ------------------------------------------------------------ | ------------------------ |
| product_id                | `ProductNo`                                                  | 11,517 of 11,517         |
| name_kr                   | `ProductName`                                                | 11,498 of 11,517         |
| display_name_kr           | `DisplayName`                                                | 7,126 of 11,517, see below |
| display_sub_name_kr       | `DisplaySubName`                                             | 11,514 of 11,517         |
| product_desc_kr           | `ProductDesc`                                                | 11,437 of 11,517         |
| display_order             | `DisplayOrder`                                               | 11,515 of 11,517         |
| class_mask                | the columns `0` to `31`                                      | 11,517 of 11,517, see below |
| offer_group               | `OfferGroup`                                                 | 11,517 of 11,517         |
| is_mall_display           | `IsMallDisplay`                                              | 10,798 of 11,517         |
| package_icon              | `PackageIcon`                                                | 11,513 of 11,517         |
| product_item_key          | `ProductItemKey0` to `ProductItemKey9`                       | 11,517 of 11,517         |
| stack_count               | `StackCount0` to `StackCount9`                               | 11,497 or more of 11,517 per slot |
| purchase_subject          | `PurchaseSubject`                                            | 11,516 of 11,517         |
| purchase_count_limit      | `PurchaseCountLimit`                                         | 11,516 of 11,517         |
| purchase_group_no         | `PurchaseGroupNo`                                            | 11,517 of 11,517         |
| display_filter            | `DisplayFilter`                                              | 11,516 of 11,517         |
| show_window_character_key | `ShowWindowItemKey`                                          | 11,517 of 11,517         |
| reset_hour                | `ResetHour`                                                  | 11,516 of 11,517         |
| coupon_category           | `CouponCategory_Main`, `_Middle`, `_Small`, `_Tiny`          | 11,517 of 11,517         |
| coupon_category_sub1      | `CouponCategory_Sub1_Main`, `_Sub1_Middle`                   | 11,517 of 11,517         |
| coupon_category_sub2      | `CouponCategory_Sub2_Main`, `_Sub2_Middle`                   | 11,517 of 11,517         |
| sub_cash_product_no       | `SubCashProductNo0` to `SubCashProductNo2`                   | 11,517 of 11,517         |
| adult                     | `Adult`                                                      | 11,517 of 11,517         |
| choose_product            | `ChooseProduct`                                              | 11,517 of 11,517         |
| display_percent           | `DisplayPercent`                                             | 11,471 of 11,517         |
| is_random_box             | `IsRandomBox`                                                | 11,517 of 11,517         |
| buy_condition             | `BuyCondition`                                               | 11,517 of 11,517         |
| price_type                | `PriceType`                                                  | 11,517 of 11,517         |
| price                     | `Price`                                                      | 11,517 of 11,517         |
| policy_able               | `PolicyAble`                                                 | 11,517 of 11,517         |

- A product without a `DisplayName` in the sheet takes its `ProductName`, which
  is why that column matches fewer rows.
- An empty sheet cell is `-1` in the category paths, `3` in
  `event_cart_apply_type` (`EventCartApplyType`, whose 5,434 filled cells all
  match) and `5` in `reset_type`.
- `DisplayFilter` is `82217` on product 82217, which the u16 holds as `16681`.
- 577 products of client 1784 repeat bit 31 of `class_mask` in the upper half.
  On client 3561 bits 32 to 35 are class types of their own.
- The column of `show_window_character_key` says item, but all 1,980 values
  client 3561 fills are character keys. The field grew from u16 to u32 with
  the other character keys.
- The game code of client 1784 also names the fields that are constant or have
  no column: `related_product_no` (`RelatedProductNo0` to `2`,
  `getCashRelatedItemByIndex()`), `required_challenge_key`
  (`RequiredChallengeKey`), `package_view_icon` (`PackageViewIcon`),
  `package_detail_icon` (`PackageDetailIcon`), `product_item_count`
  (`getItemListCount()`), `sub_item_count` (`getSubItemListCount()`),
  `is_main_product` (`isMainProduct()`) and `guild_product`
  (`getGuildGiveawayKey()`).
- `is_gallery` is the `isGallery` column of server sheets from about client
  2052. It equals the byte on 12,634 of 12,634 products of client 1950 and on
  12,997 of 12,999 of client 2052.

## Notes

- `product_item_count` is the number of filled item slots on all 30,289
  products of client 3561, and no product has a gap between its items. 22,878
  products grant one item and 6,523 grant two to ten.
- 888 products of client 3561 have no item. 856 of them have a `choose_product`
  (the buyer picks the contents) and the other 32 bundle products through
  `sub_cash_product_no`.
- On client 3561 `is_main_product` is `1` on every product without an offer
  group and on exactly one product in 3,074 of the 3,506 offer groups. The
  other 432 groups have none.
- All 2,028 `choose_product` values of client 3561 are keys of
  `cashchoose.dbss`.
- Product IDs and item IDs are separate ID spaces. Product 117722 grants item
  340916 and uses icon `00105099`.
- The texts of the block are Korean only. LOC type 50 holds the product's
  name and description, keyed by `product_id` and a service code in
  `str_id3` (see [`languagedata_*.loc`](../other/languagedata_loc.md)). The
  name can differ from the item's: `Polar Bear (Tier 3)` grants
  `[Pet] Polar Bear (Tier 3)`.

## Open Questions

### What `is_gallery` Does

The column names the flag, but I have not found what the shop does with it.
On client 3561 it is `1` on 16,717 products.
