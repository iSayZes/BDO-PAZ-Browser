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

| Layout | Clients        | File                     | Bytes      | Records                                                   | Row bytes                      |
| ------ | -------------- | ------------------------ | ---------- | --------------------------------------------------------- | ------------------------------ |
| 3      | 3561 and later | `cashproduct.dbss`       | 31,206,402 | 30,289 Coupon Category, 60,578 Sub Category, 30,289 Block | 6                              |
| 3      | 3561 and later | `cashproductoffset.dbss` | 363,472    | 30,289 Offset Row                                         | 12                             |
| 2      | 1649 to 1945   | `cashproduct.dbss`       | 11,330,881 | 12,579 Coupon Category, 25,158 Sub Category, 12,579 Block | 6                              |
| 2      | 1649 to 1945   | `cashproductoffset.dbss` | 150,952    | 12,579 Offset Row                                         | 12                             |
| 1      | 1327 to 3537   | `cashproduct.dbss`       | 30,922,216 | 30,068 Block                                              | 504 to 1,996, 1,028 on average |
| 1      | 1327 to 3537   | `cashproductoffset.dbss` | 360,820    | 30,068 Offset Row                                         | 12                             |

| Layout | File                     | Known                 | Unknown              |
| ------ | ------------------------ | --------------------- | -------------------- |
| 3      | `cashproduct.dbss`       | 31,206,402 B (100.0%) | 0 B (0.0%)           |
| 3      | `cashproductoffset.dbss` | 363,472 B (100.0%)    | 0 B (0.0%)           |
| 2      | `cashproduct.dbss`       | 11,330,881 B (100.0%) | 0 B (0.0%)           |
| 2      | `cashproductoffset.dbss` | 150,952 B (100.0%)    | 0 B (0.0%)           |
| 1      | `cashproduct.dbss`       | 1,340,148 B (4.3%)    | 29,582,068 B (95.7%) |
| 1      | `cashproductoffset.dbss` | 360,820 B (100.0%)    | 0 B (0.0%)           |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `65791a68de08`  |
| 3537   | Layout 1             | `65791a68de08`  |
| 3483   | Layout 1             | `65791a68de08`  |
| 3482   | Layout 1             | `65791a68de08`  |
| 3474   | Layout 1             | `65791a68de08`  |
| 3473   | Layout 1             | `65791a68de08`  |
| 3464   | Layout 1             | `65791a68de08`  |
| 3458   | Layout 1             | `65791a68de08`  |
| 3454   | Layout 1             | `65791a68de08`  |
| 3444   | Layout 1             | `65791a68de08`  |
| 3435   | Layout 1             | `65791a68de08`  |
| 3426   | Layout 1             | `65791a68de08`  |
| 3418   | Layout 1             | `65791a68de08`  |
| 3412   | Layout 1             | `65791a68de08`  |
| 3402   | Layout 1             | `65791a68de08`  |
| 3396   | Layout 1             | `65791a68de08`  |
| 3387   | Layout 1             | `65791a68de08`  |
| 3381   | Layout 1             | `65791a68de08`  |
| 3373   | Layout 1             | `65791a68de08`  |
| 3364   | Layout 1             | `65791a68de08`  |
| 3356   | Layout 1             | `65791a68de08`  |
| 3349   | Layout 1             | `65791a68de08`  |
| 3342   | Layout 1             | `65791a68de08`  |
| 3335   | Layout 1             | `65791a68de08`  |
| 3326   | Layout 1             | `65791a68de08`  |
| 3321   | Layout 1             | `65791a68de08`  |
| 3314   | Layout 1             | `65791a68de08`  |
| 3303   | Layout 1             | `65791a68de08`  |
| 3302   | Layout 1             | `65791a68de08`  |
| 3293   | Layout 1             | `65791a68de08`  |
| 3283   | Layout 1             | `65791a68de08`  |
| 3275   | Layout 1             | `65791a68de08`  |
| 3267   | Layout 1             | `65791a68de08`  |
| 3258   | Layout 1             | `65791a68de08`  |
| 3251   | Layout 1             | `65791a68de08`  |
| 3242   | Layout 1             | `65791a68de08`  |
| 3235   | Layout 1             | `65791a68de08`  |
| 3229   | Layout 1             | `65791a68de08`  |
| 3212   | Layout 1             | `65791a68de08`  |
| 3203   | Layout 1             | `65791a68de08`  |
| 3193   | Layout 1             | `65791a68de08`  |
| 3186   | Layout 1             | `65791a68de08`  |
| 3177   | Layout 1             | `65791a68de08`  |
| 3169   | Layout 1             | `65791a68de08`  |
| 3158   | Layout 1             | `65791a68de08`  |
| 3151   | Layout 1             | `65791a68de08`  |
| 3144   | Layout 1             | `65791a68de08`  |
| 3133   | Layout 1             | `65791a68de08`  |
| 3125   | Layout 1             | `65791a68de08`  |
| 3118   | Layout 1             | `65791a68de08`  |
| 3111   | Layout 1             | `65791a68de08`  |
| 3103   | Layout 1             | `65791a68de08`  |
| 3095   | Layout 1             | `65791a68de08`  |
| 3086   | Layout 1             | `65791a68de08`  |
| 3072   | Layout 1             | `65791a68de08`  |
| 3062   | Layout 1             | `65791a68de08`  |
| 3052   | Layout 1             | `65791a68de08`  |
| 3045   | Layout 1             | `65791a68de08`  |
| 3037   | Layout 1             | `65791a68de08`  |
| 3030   | Layout 1             | `65791a68de08`  |
| 3021   | Layout 1             | `65791a68de08`  |
| 3012   | Layout 1             | `65791a68de08`  |
| 3002   | Layout 1             | `65791a68de08`  |
| 2995   | Layout 1             | `65791a68de08`  |
| 2987   | Layout 1             | `65791a68de08`  |
| 2978   | Layout 1             | `65791a68de08`  |
| 2970   | Layout 1             | `65791a68de08`  |
| 2959   | Layout 1             | `65791a68de08`  |
| 2951   | Layout 1             | `65791a68de08`  |
| 2942   | Layout 1             | `65791a68de08`  |
| 2935   | Layout 1             | `65791a68de08`  |
| 2932   | Layout 1             | `65791a68de08`  |
| 2923   | Layout 1             | `65791a68de08`  |
| 2919   | Layout 1             | `65791a68de08`  |
| 2907   | Layout 1             | `65791a68de08`  |
| 2900   | Layout 1             | `65791a68de08`  |
| 2891   | Layout 1             | `65791a68de08`  |
| 2882   | Layout 1             | `65791a68de08`  |
| 2872   | Layout 1             | `65791a68de08`  |
| 2863   | Layout 1             | `65791a68de08`  |
| 2855   | Layout 1             | `65791a68de08`  |
| 2849   | Layout 1             | `65791a68de08`  |
| 2844   | Layout 1             | `65791a68de08`  |
| 2834   | Layout 1             | `65791a68de08`  |
| 2825   | Layout 1             | `65791a68de08`  |
| 2819   | Layout 1             | `65791a68de08`  |
| 2811   | Layout 1             | `65791a68de08`  |
| 2803   | Layout 1             | `65791a68de08`  |
| 2794   | Layout 1             | `65791a68de08`  |
| 2783   | Layout 1             | `65791a68de08`  |
| 2774   | Layout 1             | `65791a68de08`  |
| 2765   | Layout 1             | `65791a68de08`  |
| 2756   | Layout 1             | `65791a68de08`  |
| 2750   | Layout 1             | `65791a68de08`  |
| 2743   | Layout 1             | `65791a68de08`  |
| 2736   | Layout 1             | `65791a68de08`  |
| 2726   | Layout 1             | `65791a68de08`  |
| 2717   | Layout 1             | `65791a68de08`  |
| 2709   | Layout 1             | `65791a68de08`  |
| 2703   | Layout 1             | `65791a68de08`  |
| 2695   | Layout 1             | `65791a68de08`  |
| 2684   | Layout 1             | `65791a68de08`  |
| 2672   | Layout 1             | `65791a68de08`  |
| 2665   | Layout 1             | `65791a68de08`  |
| 2657   | Layout 1             | `65791a68de08`  |
| 2649   | Layout 1             | `65791a68de08`  |
| 2644   | Layout 1             | `65791a68de08`  |
| 2637   | Layout 1             | `65791a68de08`  |
| 2629   | Layout 1             | `65791a68de08`  |
| 2619   | Layout 1             | `65791a68de08`  |
| 2612   | Layout 1             | `65791a68de08`  |
| 2606   | Layout 1             | `65791a68de08`  |
| 2602   | Layout 1             | `65791a68de08`  |
| 2601   | Layout 1             | `65791a68de08`  |
| 2592   | Layout 1             | `65791a68de08`  |
| 2583   | Layout 1             | `65791a68de08`  |
| 2575   | Layout 1             | `65791a68de08`  |
| 2567   | Layout 1             | `65791a68de08`  |
| 2560   | Layout 1             | `65791a68de08`  |
| 2553   | Layout 1             | `65791a68de08`  |
| 2545   | Layout 1             | `65791a68de08`  |
| 2538   | Layout 1             | `65791a68de08`  |
| 2529   | Layout 1             | `65791a68de08`  |
| 2519   | Layout 1             | `65791a68de08`  |
| 2513   | Layout 1             | `65791a68de08`  |
| 2510   | Layout 1             | `65791a68de08`  |
| 2507   | Layout 1             | `65791a68de08`  |
| 2503   | Layout 1             | `65791a68de08`  |
| 2498   | Layout 1             | `65791a68de08`  |
| 2492   | Layout 1             | `65791a68de08`  |
| 2487   | Layout 1             | `65791a68de08`  |
| 2480   | Layout 1             | `65791a68de08`  |
| 2474   | Layout 1             | `65791a68de08`  |
| 2468   | Layout 1             | `65791a68de08`  |
| 2460   | Layout 1             | `65791a68de08`  |
| 2453   | Layout 1             | `65791a68de08`  |
| 2444   | Layout 1             | `65791a68de08`  |
| 2438   | Layout 1             | `65791a68de08`  |
| 2434   | Layout 1             | `65791a68de08`  |
| 2429   | Layout 1             | `65791a68de08`  |
| 2421   | Layout 1             | `65791a68de08`  |
| 2414   | Layout 1             | `65791a68de08`  |
| 2407   | Layout 1             | `65791a68de08`  |
| 2401   | Layout 1             | `65791a68de08`  |
| 2397   | Layout 1             | `65791a68de08`  |
| 2393   | Layout 1             | `65791a68de08`  |
| 2384   | Layout 1             | `65791a68de08`  |
| 2378   | Layout 1             | `65791a68de08`  |
| 2372   | Layout 1             | `65791a68de08`  |
| 2358   | Layout 1             | `65791a68de08`  |
| 2352   | Layout 1             | `65791a68de08`  |
| 2347   | Layout 1             | `65791a68de08`  |
| 2343   | Layout 1             | `65791a68de08`  |
| 2335   | Layout 1             | `65791a68de08`  |
| 2327   | Layout 1             | `65791a68de08`  |
| 2324   | Layout 1             | `65791a68de08`  |
| 2319   | Layout 1             | `65791a68de08`  |
| 2313   | Layout 1             | `65791a68de08`  |
| 2308   | Layout 1             | `65791a68de08`  |
| 2302   | Layout 1             | `65791a68de08`  |
| 2295   | Layout 1             | `65791a68de08`  |
| 2290   | Layout 1             | `65791a68de08`  |
| 2284   | Layout 1             | `65791a68de08`  |
| 2276   | Layout 1             | `65791a68de08`  |
| 2269   | Layout 1             | `65791a68de08`  |
| 2259   | Layout 1             | `65791a68de08`  |
| 2250   | Layout 1             | `65791a68de08`  |
| 2243   | Layout 1             | `65791a68de08`  |
| 2235   | Layout 1             | `65791a68de08`  |
| 2229   | Layout 1             | `65791a68de08`  |
| 2224   | Layout 1             | `65791a68de08`  |
| 2218   | Layout 1             | `65791a68de08`  |
| 2215   | Layout 1             | `65791a68de08`  |
| 2207   | Layout 1             | `65791a68de08`  |
| 2203   | Layout 1             | `65791a68de08`  |
| 2196   | Layout 1             | `65791a68de08`  |
| 2192   | Layout 1             | `65791a68de08`  |
| 2189   | Layout 1             | `65791a68de08`  |
| 2183   | Layout 1             | `65791a68de08`  |
| 2179   | Layout 1             | `65791a68de08`  |
| 2171   | Layout 1             | `65791a68de08`  |
| 2163   | Layout 1             | `65791a68de08`  |
| 2156   | Layout 1             | `65791a68de08`  |
| 2151   | Layout 1             | `65791a68de08`  |
| 2147   | Layout 1             | `65791a68de08`  |
| 2142   | Layout 1             | `65791a68de08`  |
| 2138   | Layout 1             | `65791a68de08`  |
| 2134   | Layout 1             | `65791a68de08`  |
| 2130   | Layout 1             | `65791a68de08`  |
| 2122   | Layout 1             | `65791a68de08`  |
| 2107   | Layout 1             | `65791a68de08`  |
| 2098   | Layout 1             | `65791a68de08`  |
| 2089   | Layout 1             | `65791a68de08`  |
| 2081   | Layout 1             | `65791a68de08`  |
| 2073   | Layout 1             | `65791a68de08`  |
| 2067   | Layout 1             | `65791a68de08`  |
| 2063   | Layout 1             | `65791a68de08`  |
| 2059   | Layout 1             | `65791a68de08`  |
| 2052   | Layout 1             | `65791a68de08`  |
| 2044   | Layout 1             | `65791a68de08`  |
| 2039   | Layout 1             | `65791a68de08`  |
| 2032   | Layout 1             | `65791a68de08`  |
| 2025   | Layout 1             | `65791a68de08`  |
| 2011   | Layout 1             | `65791a68de08`  |
| 2005   | Layout 1             | `65791a68de08`  |
| 2000   | Layout 1             | `65791a68de08`  |
| 1996   | Layout 1             | `65791a68de08`  |
| 1991   | Layout 1             | `65791a68de08`  |
| 1985   | Layout 1             | `65791a68de08`  |
| 1980   | Layout 1             | `65791a68de08`  |
| 1969   | Layout 1             | `65791a68de08`  |
| 1964   | Layout 1             | `65791a68de08`  |
| 1958   | Layout 1             | `65791a68de08`  |
| 1950   | Layout 1             | `65791a68de08`  |
| 1945   | Layout 2             | `65791a68de08`  |
| 1937   | Layout 2             | `65791a68de08`  |
| 1933   | Layout 2             | `65791a68de08`  |
| 1927   | Layout 2             | `65791a68de08`  |
| 1921   | Layout 2             | `65791a68de08`  |
| 1914   | Layout 2             | `65791a68de08`  |
| 1908   | Layout 2             | `65791a68de08`  |
| 1897   | Layout 2             | `65791a68de08`  |
| 1892   | Layout 2             | `65791a68de08`  |
| 1886   | Layout 2             | `65791a68de08`  |
| 1881   | Layout 2             | `65791a68de08`  |
| 1871   | Layout 2             | `65791a68de08`  |
| 1866   | Layout 2             | `65791a68de08`  |
| 1862   | Layout 2             | `65791a68de08`  |
| 1854   | Layout 2             | `65791a68de08`  |
| 1846   | Layout 2             | `65791a68de08`  |
| 1838   | Layout 2             | `65791a68de08`  |
| 1832   | Layout 2             | `65791a68de08`  |
| 1826   | Layout 2             | `65791a68de08`  |
| 1822   | Layout 2             | `65791a68de08`  |
| 1818   | Layout 2             | `65791a68de08`  |
| 1804   | Layout 2             | `65791a68de08`  |
| 1794   | Layout 2             | `65791a68de08`  |
| 1790   | Layout 2             | `65791a68de08`  |
| 1784   | Layout 2             | `65791a68de08`  |
| 1774   | Layout 2             | `65791a68de08`  |
| 1771   | Layout 2             | `65791a68de08`  |
| 1762   | Layout 2             | `65791a68de08`  |
| 1759   | Layout 2             | `65791a68de08`  |
| 1754   | Layout 2             | `65791a68de08`  |
| 1749   | Layout 2             | `65791a68de08`  |
| 1743   | Layout 2             | `65791a68de08`  |
| 1737   | Layout 2             | `65791a68de08`  |
| 1731   | Layout 2             | `65791a68de08`  |
| 1725   | Layout 2             | `65791a68de08`  |
| 1717   | Layout 2             | `65791a68de08`  |
| 1710   | Layout 2             | `65791a68de08`  |
| 1704   | Layout 2             | `65791a68de08`  |
| 1698   | Layout 2             | `65791a68de08`  |
| 1690   | Layout 2             | `65791a68de08`  |
| 1685   | Layout 2             | `65791a68de08`  |
| 1680   | Layout 2             | `65791a68de08`  |
| 1674   | Layout 2             | `65791a68de08`  |
| 1668   | Layout 2             | `65791a68de08`  |
| 1659   | Layout 2             | `65791a68de08`  |
| 1649   | Layout 2             | `65791a68de08`  |
| 1642   | Layout 1             | `65791a68de08`  |
| 1636   | Layout 1             | `65791a68de08`  |
| 1628   | Layout 1             | `65791a68de08`  |
| 1622   | Layout 1             | `65791a68de08`  |
| 1614   | Layout 1             | `65791a68de08`  |
| 1608   | Layout 1             | `65791a68de08`  |
| 1602   | Layout 1             | `65791a68de08`  |
| 1598   | Layout 1             | `65791a68de08`  |
| 1594   | Layout 1             | `65791a68de08`  |
| 1590   | Layout 1             | `65791a68de08`  |
| 1587   | Layout 1             | `65791a68de08`  |
| 1584   | Layout 1             | `65791a68de08`  |
| 1579   | Layout 1             | `65791a68de08`  |
| 1572   | Layout 1             | `65791a68de08`  |
| 1565   | Layout 1             | `65791a68de08`  |
| 1559   | Layout 1             | `65791a68de08`  |
| 1554   | Layout 1             | `65791a68de08`  |
| 1547   | Layout 1             | `65791a68de08`  |
| 1537   | Layout 1             | `65791a68de08`  |
| 1529   | Layout 1             | `65791a68de08`  |
| 1524   | Layout 1             | `65791a68de08`  |
| 1519   | Layout 1             | `65791a68de08`  |
| 1509   | Layout 1             | `65791a68de08`  |
| 1506   | Layout 1             | `65791a68de08`  |
| 1504   | Layout 1             | `65791a68de08`  |
| 1500   | Layout 1             | `65791a68de08`  |
| 1493   | Layout 1             | `65791a68de08`  |
| 1489   | Layout 1             | `65791a68de08`  |
| 1485   | Layout 1             | `65791a68de08`  |
| 1481   | Layout 1             | `65791a68de08`  |
| 1474   | Layout 1             | `65791a68de08`  |
| 1466   | Layout 1             | `65791a68de08`  |
| 1462   | Layout 1             | `65791a68de08`  |
| 1459   | Layout 1             | `65791a68de08`  |
| 1453   | Layout 1             | `65791a68de08`  |
| 1450   | Layout 1             | `65791a68de08`  |
| 1445   | Layout 1             | `65791a68de08`  |
| 1439   | Layout 1             | `65791a68de08`  |
| 1433   | Layout 1             | `65791a68de08`  |
| 1430   | Layout 1             | `65791a68de08`  |
| 1426   | Layout 1             | `65791a68de08`  |
| 1421   | Layout 1             | `65791a68de08`  |
| 1417   | Layout 1             | `65791a68de08`  |
| 1416   | Layout 1             | `65791a68de08`  |
| 1409   | Layout 1             | `65791a68de08`  |
| 1405   | Layout 1             | `65791a68de08`  |
| 1401   | Layout 1             | `65791a68de08`  |
| 1396   | Layout 1             | `65791a68de08`  |
| 1391   | Layout 1             | `65791a68de08`  |
| 1390   | Layout 1             | `65791a68de08`  |
| 1386   | Layout 1             | `65791a68de08`  |
| 1381   | Layout 1             | `65791a68de08`  |
| 1379   | Layout 1             | `65791a68de08`  |
| 1372   | Layout 1             | `65791a68de08`  |
| 1366   | Layout 1             | `65791a68de08`  |
| 1364   | Layout 1             | `65791a68de08`  |
| 1363   | Layout 1             | `65791a68de08`  |
| 1360   | Layout 1             | `65791a68de08`  |
| 1358   | Layout 1             | `65791a68de08`  |
| 1355   | Layout 1             | `65791a68de08`  |
| 1351   | Layout 1             | `65791a68de08`  |
| 1348   | Layout 1             | `65791a68de08`  |
| 1346   | Layout 1             | `65791a68de08`  |
| 1341   | Layout 1             | `65791a68de08`  |
| 1340   | Layout 1             | `65791a68de08`  |
| 1338   | Layout 1             | `65791a68de08`  |
| 1335   | Layout 1             | `65791a68de08`  |
| 1333   | Layout 1             | `65791a68de08`  |
| 1329   | Layout 1             | `65791a68de08`  |
| 1327   | Layout 1             | `65791a68de08`  |
| 1324   | No documented layout | `65791a68de08`  |
| 1321   | No documented layout | `65791a68de08`  |
| 1319   | No documented layout | `65791a68de08`  |
| 1318   | No documented layout | `65791a68de08`  |
| 1316   | No documented layout | `65791a68de08`  |
| 1313   | No documented layout | `65791a68de08`  |
| 1311   | No documented layout | `65791a68de08`  |
| 1309   | No documented layout | `65791a68de08`  |
| 1304   | No documented layout | `65791a68de08`  |
| 1292   | No documented layout | `65791a68de08`  |
| 1286   | No documented layout | `65791a68de08`  |
| 1280   | No file              | `65791a68de08`  |
| 1276   | No file              | `65791a68de08`  |
| 1267   | No file              | `65791a68de08`  |
| 1261   | No file              | `65791a68de08`  |
| 1256   | No file              | `65791a68de08`  |
| 1250   | No file              | `65791a68de08`  |
| 1246   | No file              | `65791a68de08`  |
| 1239   | No file              | `65791a68de08`  |
| 1230   | No file              | `65791a68de08`  |
| 1226   | No file              | `65791a68de08`  |
| 1220   | No file              | `65791a68de08`  |
| 1217   | No file              | `65791a68de08`  |
| 1211   | No file              | `65791a68de08`  |
| 1210   | No file              | `65791a68de08`  |
| 1208   | No file              | `65791a68de08`  |
| 1203   | No file              | `65791a68de08`  |
| 1197   | No file              | `65791a68de08`  |
| 1194   | No file              | `65791a68de08`  |
| 1192   | No file              | `65791a68de08`  |
| 1187   | No file              | `65791a68de08`  |
| 1183   | No file              | `65791a68de08`  |
| 1177   | No file              | `65791a68de08`  |
| 1173   | No file              | `65791a68de08`  |
| 1167   | No file              | `65791a68de08`  |
| 1164   | No file              | `65791a68de08`  |
| 1156   | No file              | `65791a68de08`  |
| 1149   | No file              | `65791a68de08`  |
| 1144   | No file              | `65791a68de08`  |
| 1137   | No file              | `65791a68de08`  |
| 1132   | No file              | `65791a68de08`  |
| 1127   | No file              | `65791a68de08`  |
| 1122   | No file              | `65791a68de08`  |
| 1118   | No file              | `65791a68de08`  |
| 1114   | No file              | `65791a68de08`  |
| 1109   | No file              | `65791a68de08`  |
| 1102   | No file              | `65791a68de08`  |
| 1096   | No file              | `65791a68de08`  |
| 1088   | No file              | `65791a68de08`  |
| 1081   | No file              | `65791a68de08`  |
| 1076   | No file              | `65791a68de08`  |
| 1069   | No file              | `65791a68de08`  |
| 1064   | No file              | `65791a68de08`  |
| 1058   | No file              | `65791a68de08`  |
| 1051   | No file              | `65791a68de08`  |
| 1044   | No file              | `65791a68de08`  |
| 1036   | No file              | `65791a68de08`  |
| 1026   | No file              | `65791a68de08`  |
| 1016   | No file              | `65791a68de08`  |
| 1009   | No file              | `65791a68de08`  |
| 1005   | No file              | `65791a68de08`  |
| 1000   | No file              | `65791a68de08`  |
| 998    | No file              | `65791a68de08`  |
| 990    | No file              | `65791a68de08`  |
| 979    | No file              | `65791a68de08`  |
| 972    | No file              | `65791a68de08`  |
| 963    | No file              | `65791a68de08`  |
| 955    | No file              | `65791a68de08`  |
| 946    | No file              | `65791a68de08`  |
| 938    | No file              | `65791a68de08`  |
| 927    | No file              | `65791a68de08`  |
| 911    | No file              | `65791a68de08`  |
| 904    | No file              | `65791a68de08`  |
| 899    | No file              | `65791a68de08`  |
| 894    | No file              | `65791a68de08`  |
| 885    | No file              | `65791a68de08`  |
| 879    | No file              | `65791a68de08`  |
| 872    | No file              | `65791a68de08`  |
| 864    | No file              | `65791a68de08`  |
| 855    | No file              | `65791a68de08`  |
| 853    | No file              | `65791a68de08`  |
| 845    | No file              | `65791a68de08`  |
| 837    | No file              | `65791a68de08`  |
| 829    | No file              | `65791a68de08`  |
| 822    | No file              | `65791a68de08`  |
| 814    | No file              | `65791a68de08`  |
| 805    | No file              | `65791a68de08`  |
| 794    | No file              | `65791a68de08`  |
| 787    | No file              | `65791a68de08`  |
| 780    | No file              | `65791a68de08`  |
| 771    | No file              | `65791a68de08`  |
| 760    | No file              | `65791a68de08`  |
| 748    | No file              | `65791a68de08`  |
| 741    | No file              | `65791a68de08`  |
| 736    | No file              | `65791a68de08`  |
| 731    | No file              | `65791a68de08`  |
| 723    | No file              | `65791a68de08`  |
| 711    | No file              | `65791a68de08`  |
| 707    | No file              | `65791a68de08`  |
| 697    | No file              | `65791a68de08`  |
| 689    | No file              | `65791a68de08`  |
| 683    | No file              | `65791a68de08`  |
| 678    | No file              | `65791a68de08`  |
| 670    | No file              | `65791a68de08`  |
| 661    | No file              | `65791a68de08`  |
| 656    | No file              | `65791a68de08`  |
| 652    | No file              | `65791a68de08`  |
| 643    | No file              | `65791a68de08`  |
| 637    | No file              | `65791a68de08`  |
| 630    | No file              | `65791a68de08`  |
| 627    | No file              | `65791a68de08`  |
| 621    | No file              | `65791a68de08`  |
| 617    | No file              | `65791a68de08`  |
| 615    | No file              | `65791a68de08`  |
| 606    | No file              | `65791a68de08`  |
| 599    | No file              | `65791a68de08`  |
| 592    | No file              | `65791a68de08`  |
| 586    | No file              | `65791a68de08`  |
| 577    | No file              | `65791a68de08`  |
| 569    | No file              | `65791a68de08`  |
| 561    | No file              | `65791a68de08`  |
| 554    | No file              | `65791a68de08`  |
| 542    | No file              | `65791a68de08`  |
| 532    | No file              | `65791a68de08`  |
| 531    | No file              | `65791a68de08`  |
| 526    | No file              | `65791a68de08`  |
| 521    | No file              | `65791a68de08`  |
| 517    | No file              | `65791a68de08`  |
| 510    | No file              | `65791a68de08`  |
| 508    | No file              | `65791a68de08`  |
| 504    | No file              | `65791a68de08`  |
| 497    | No file              | `65791a68de08`  |
| 491    | No file              | `65791a68de08`  |
| 485    | No file              | `65791a68de08`  |
| 478    | No file              | `65791a68de08`  |
| 472    | No file              | `65791a68de08`  |
| 466    | No file              | `65791a68de08`  |
| 457    | No file              | `65791a68de08`  |
| 452    | No file              | `65791a68de08`  |
| 449    | No file              | `65791a68de08`  |
| 435    | No file              | `65791a68de08`  |

<!-- versions:end -->

## Companion Files

| File                     | Required | Role                                           |
| ------------------------ | -------- | ---------------------------------------------- |
| `cashproductoffset.dbss` | Required | Maps product ID to a block offset and size     |
| `languagedata_en.loc`    | Optional | Product name and description (`str_type=50`), name of the linked item (`str_type=0`) |

All multi-byte values are little-endian.

## Layout 3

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

## Layout 2

### Block (variable: 380 bytes + texts, size from `cashproductoffset.dbss`)

`show_window_character_key` is a u16 and the block ends at `policy_able`.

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

The start of the block, for the clients the layouts above do not fit. The full
block of clients 2052 and 2743 is that of Layout 2 with `is_gallery` at the end,
and that of clients 3103 to 3537 is Layout 3 with a u16
`show_window_character_key`.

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
hash. Client 3561
fills both on 1,197 products, such as `styling` with `P1`, and none has only one.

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
