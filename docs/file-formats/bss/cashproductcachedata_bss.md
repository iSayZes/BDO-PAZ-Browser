# `cashproductcachedata.bss` Format

## Purpose

A fixed-size digest of every Pearl Shop product: per product its price type
and price, its three category paths, offer group, display order, the first
item it grants, the class mask and the purchase condition. The client reads
it next to [`cashproduct.dbss`](../dbss/cashproduct_dbss.md), whose blocks
hold the same values and the names, descriptions and icons. On client 1784 it
holds one row for each of the 11,517 products of `cashproduct.dbss`. The live
client ships the file with no rows.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes     | Records                            | Row bytes |
| ------ | -------------- | -------------------------- | --------- | ---------------------------------- | --------- |
| 6      | 2352 and later | `cashproductcachedata.bss` | 20        | 1 String Table                     | 4         |
| 5      | 1950 to 2347   | `cashproductcachedata.bss` | 2,033,904 | 46,194 Coupon Category, 15,398 Row | 10        |
| 4      | 1602 to 1945   | `cashproductcachedata.bss` | 1,648,656 | 37,737 Coupon Category, 12,579 Row | 10        |
| 3      | 1346 to 1598   | `cashproductcachedata.bss` | 1,237,165 | 28,539 Coupon Category, 9,513 Row  | 10        |
| 2      | 1327 to 1341   | `cashproductcachedata.bss` | 901,736   | 22,170 Coupon Category, 7,390 Row  | 10        |
| 1      | 1286 to 1324   | `cashproductcachedata.bss` | 854,358   | 21,717 Coupon Category, 7,239 Row  | 10        |

| Layout | File                       | Known               | Unknown         |
| ------ | -------------------------- | ------------------- | --------------- |
| 6      | `cashproductcachedata.bss` | 20 B (100.0%)       | 0 B (0.0%)      |
| 5      | `cashproductcachedata.bss` | 1,987,710 B (97.7%) | 46,194 B (2.3%) |
| 4      | `cashproductcachedata.bss` | 1,610,919 B (97.7%) | 37,737 B (2.3%) |
| 3      | `cashproductcachedata.bss` | 1,208,626 B (97.7%) | 28,539 B (2.3%) |
| 2      | `cashproductcachedata.bss` | 879,566 B (97.5%)   | 22,170 B (2.5%) |
| 1      | `cashproductcachedata.bss` | 832,641 B (97.5%)   | 21,717 B (2.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `db204357f7b9`  |
| 3561   | Layout 6 | `db204357f7b9`  |
| 3537   | Layout 6 | `db204357f7b9`  |
| 3483   | Layout 6 | `db204357f7b9`  |
| 3482   | Layout 6 | `db204357f7b9`  |
| 3474   | Layout 6 | `db204357f7b9`  |
| 3473   | Layout 6 | `db204357f7b9`  |
| 3464   | Layout 6 | `db204357f7b9`  |
| 3458   | Layout 6 | `db204357f7b9`  |
| 3454   | Layout 6 | `db204357f7b9`  |
| 3444   | Layout 6 | `db204357f7b9`  |
| 3435   | Layout 6 | `db204357f7b9`  |
| 3426   | Layout 6 | `db204357f7b9`  |
| 3418   | Layout 6 | `db204357f7b9`  |
| 3412   | Layout 6 | `db204357f7b9`  |
| 3402   | Layout 6 | `db204357f7b9`  |
| 3396   | Layout 6 | `db204357f7b9`  |
| 3387   | Layout 6 | `db204357f7b9`  |
| 3381   | Layout 6 | `db204357f7b9`  |
| 3373   | Layout 6 | `db204357f7b9`  |
| 3364   | Layout 6 | `db204357f7b9`  |
| 3356   | Layout 6 | `db204357f7b9`  |
| 3349   | Layout 6 | `db204357f7b9`  |
| 3342   | Layout 6 | `db204357f7b9`  |
| 3335   | Layout 6 | `db204357f7b9`  |
| 3326   | Layout 6 | `db204357f7b9`  |
| 3321   | Layout 6 | `db204357f7b9`  |
| 3314   | Layout 6 | `db204357f7b9`  |
| 3303   | Layout 6 | `db204357f7b9`  |
| 3302   | Layout 6 | `db204357f7b9`  |
| 3293   | Layout 6 | `db204357f7b9`  |
| 3283   | Layout 6 | `db204357f7b9`  |
| 3275   | Layout 6 | `db204357f7b9`  |
| 3267   | Layout 6 | `db204357f7b9`  |
| 3258   | Layout 6 | `db204357f7b9`  |
| 3251   | Layout 6 | `db204357f7b9`  |
| 3242   | Layout 6 | `db204357f7b9`  |
| 3235   | Layout 6 | `db204357f7b9`  |
| 3229   | Layout 6 | `db204357f7b9`  |
| 3212   | Layout 6 | `db204357f7b9`  |
| 3203   | Layout 6 | `db204357f7b9`  |
| 3193   | Layout 6 | `db204357f7b9`  |
| 3186   | Layout 6 | `db204357f7b9`  |
| 3177   | Layout 6 | `db204357f7b9`  |
| 3169   | Layout 6 | `db204357f7b9`  |
| 3158   | Layout 6 | `db204357f7b9`  |
| 3151   | Layout 6 | `db204357f7b9`  |
| 3144   | Layout 6 | `db204357f7b9`  |
| 3133   | Layout 6 | `db204357f7b9`  |
| 3125   | Layout 6 | `db204357f7b9`  |
| 3118   | Layout 6 | `db204357f7b9`  |
| 3111   | Layout 6 | `db204357f7b9`  |
| 3103   | Layout 6 | `db204357f7b9`  |
| 3095   | Layout 6 | `db204357f7b9`  |
| 3086   | Layout 6 | `db204357f7b9`  |
| 3072   | Layout 6 | `db204357f7b9`  |
| 3062   | Layout 6 | `db204357f7b9`  |
| 3052   | Layout 6 | `db204357f7b9`  |
| 3045   | Layout 6 | `db204357f7b9`  |
| 3037   | Layout 6 | `db204357f7b9`  |
| 3030   | Layout 6 | `db204357f7b9`  |
| 3021   | Layout 6 | `db204357f7b9`  |
| 3012   | Layout 6 | `db204357f7b9`  |
| 3002   | Layout 6 | `db204357f7b9`  |
| 2995   | Layout 6 | `db204357f7b9`  |
| 2987   | Layout 6 | `db204357f7b9`  |
| 2978   | Layout 6 | `db204357f7b9`  |
| 2970   | Layout 6 | `db204357f7b9`  |
| 2959   | Layout 6 | `db204357f7b9`  |
| 2951   | Layout 6 | `db204357f7b9`  |
| 2942   | Layout 6 | `db204357f7b9`  |
| 2935   | Layout 6 | `db204357f7b9`  |
| 2932   | Layout 6 | `db204357f7b9`  |
| 2923   | Layout 6 | `db204357f7b9`  |
| 2919   | Layout 6 | `db204357f7b9`  |
| 2907   | Layout 6 | `db204357f7b9`  |
| 2900   | Layout 6 | `db204357f7b9`  |
| 2891   | Layout 6 | `db204357f7b9`  |
| 2882   | Layout 6 | `db204357f7b9`  |
| 2872   | Layout 6 | `db204357f7b9`  |
| 2863   | Layout 6 | `db204357f7b9`  |
| 2855   | Layout 6 | `db204357f7b9`  |
| 2849   | Layout 6 | `db204357f7b9`  |
| 2844   | Layout 6 | `db204357f7b9`  |
| 2834   | Layout 6 | `db204357f7b9`  |
| 2825   | Layout 6 | `db204357f7b9`  |
| 2819   | Layout 6 | `db204357f7b9`  |
| 2811   | Layout 6 | `db204357f7b9`  |
| 2803   | Layout 6 | `db204357f7b9`  |
| 2794   | Layout 6 | `db204357f7b9`  |
| 2783   | Layout 6 | `db204357f7b9`  |
| 2774   | Layout 6 | `db204357f7b9`  |
| 2765   | Layout 6 | `db204357f7b9`  |
| 2756   | Layout 6 | `db204357f7b9`  |
| 2750   | Layout 6 | `db204357f7b9`  |
| 2743   | Layout 6 | `db204357f7b9`  |
| 2736   | Layout 6 | `db204357f7b9`  |
| 2726   | Layout 6 | `db204357f7b9`  |
| 2717   | Layout 6 | `db204357f7b9`  |
| 2709   | Layout 6 | `db204357f7b9`  |
| 2703   | Layout 6 | `db204357f7b9`  |
| 2695   | Layout 6 | `db204357f7b9`  |
| 2684   | Layout 6 | `db204357f7b9`  |
| 2672   | Layout 6 | `db204357f7b9`  |
| 2665   | Layout 6 | `db204357f7b9`  |
| 2657   | Layout 6 | `db204357f7b9`  |
| 2649   | Layout 6 | `db204357f7b9`  |
| 2644   | Layout 6 | `db204357f7b9`  |
| 2637   | Layout 6 | `db204357f7b9`  |
| 2629   | Layout 6 | `db204357f7b9`  |
| 2619   | Layout 6 | `db204357f7b9`  |
| 2612   | Layout 6 | `db204357f7b9`  |
| 2606   | Layout 6 | `db204357f7b9`  |
| 2602   | Layout 6 | `db204357f7b9`  |
| 2601   | Layout 6 | `db204357f7b9`  |
| 2592   | Layout 6 | `db204357f7b9`  |
| 2583   | Layout 6 | `db204357f7b9`  |
| 2575   | Layout 6 | `db204357f7b9`  |
| 2567   | Layout 6 | `db204357f7b9`  |
| 2560   | Layout 6 | `db204357f7b9`  |
| 2553   | Layout 6 | `db204357f7b9`  |
| 2545   | Layout 6 | `db204357f7b9`  |
| 2538   | Layout 6 | `db204357f7b9`  |
| 2529   | Layout 6 | `db204357f7b9`  |
| 2519   | Layout 6 | `db204357f7b9`  |
| 2513   | Layout 6 | `db204357f7b9`  |
| 2510   | Layout 6 | `db204357f7b9`  |
| 2507   | Layout 6 | `db204357f7b9`  |
| 2503   | Layout 6 | `db204357f7b9`  |
| 2498   | Layout 6 | `db204357f7b9`  |
| 2492   | Layout 6 | `db204357f7b9`  |
| 2487   | Layout 6 | `db204357f7b9`  |
| 2480   | Layout 6 | `db204357f7b9`  |
| 2474   | Layout 6 | `db204357f7b9`  |
| 2468   | Layout 6 | `db204357f7b9`  |
| 2460   | Layout 6 | `db204357f7b9`  |
| 2453   | Layout 6 | `db204357f7b9`  |
| 2444   | Layout 6 | `db204357f7b9`  |
| 2438   | Layout 6 | `db204357f7b9`  |
| 2434   | Layout 6 | `db204357f7b9`  |
| 2429   | Layout 6 | `db204357f7b9`  |
| 2421   | Layout 6 | `db204357f7b9`  |
| 2414   | Layout 6 | `db204357f7b9`  |
| 2407   | Layout 6 | `db204357f7b9`  |
| 2401   | Layout 6 | `db204357f7b9`  |
| 2397   | Layout 6 | `db204357f7b9`  |
| 2393   | Layout 6 | `db204357f7b9`  |
| 2384   | Layout 6 | `db204357f7b9`  |
| 2378   | Layout 6 | `db204357f7b9`  |
| 2372   | Layout 6 | `db204357f7b9`  |
| 2358   | Layout 6 | `db204357f7b9`  |
| 2352   | Layout 6 | `db204357f7b9`  |
| 2347   | Layout 5 | `db204357f7b9`  |
| 2343   | Layout 5 | `db204357f7b9`  |
| 2335   | Layout 5 | `db204357f7b9`  |
| 2327   | Layout 5 | `db204357f7b9`  |
| 2324   | Layout 5 | `db204357f7b9`  |
| 2319   | Layout 5 | `db204357f7b9`  |
| 2313   | Layout 5 | `db204357f7b9`  |
| 2308   | Layout 5 | `db204357f7b9`  |
| 2302   | Layout 5 | `db204357f7b9`  |
| 2295   | Layout 5 | `db204357f7b9`  |
| 2290   | Layout 5 | `db204357f7b9`  |
| 2284   | Layout 5 | `db204357f7b9`  |
| 2276   | Layout 5 | `db204357f7b9`  |
| 2269   | Layout 5 | `db204357f7b9`  |
| 2259   | Layout 5 | `db204357f7b9`  |
| 2250   | Layout 5 | `db204357f7b9`  |
| 2243   | Layout 5 | `db204357f7b9`  |
| 2235   | Layout 5 | `db204357f7b9`  |
| 2229   | Layout 5 | `db204357f7b9`  |
| 2224   | Layout 5 | `db204357f7b9`  |
| 2218   | Layout 5 | `db204357f7b9`  |
| 2215   | Layout 5 | `db204357f7b9`  |
| 2207   | Layout 5 | `db204357f7b9`  |
| 2203   | Layout 5 | `db204357f7b9`  |
| 2196   | Layout 5 | `db204357f7b9`  |
| 2192   | Layout 5 | `db204357f7b9`  |
| 2189   | Layout 5 | `db204357f7b9`  |
| 2183   | Layout 5 | `db204357f7b9`  |
| 2179   | Layout 5 | `db204357f7b9`  |
| 2171   | Layout 5 | `db204357f7b9`  |
| 2163   | Layout 5 | `db204357f7b9`  |
| 2156   | Layout 5 | `db204357f7b9`  |
| 2151   | Layout 5 | `db204357f7b9`  |
| 2147   | Layout 5 | `db204357f7b9`  |
| 2142   | Layout 5 | `db204357f7b9`  |
| 2138   | Layout 5 | `db204357f7b9`  |
| 2134   | Layout 5 | `db204357f7b9`  |
| 2130   | Layout 5 | `db204357f7b9`  |
| 2122   | Layout 5 | `db204357f7b9`  |
| 2107   | Layout 5 | `db204357f7b9`  |
| 2098   | Layout 5 | `db204357f7b9`  |
| 2089   | Layout 5 | `db204357f7b9`  |
| 2081   | Layout 5 | `db204357f7b9`  |
| 2073   | Layout 5 | `db204357f7b9`  |
| 2067   | Layout 5 | `db204357f7b9`  |
| 2063   | Layout 5 | `db204357f7b9`  |
| 2059   | Layout 5 | `db204357f7b9`  |
| 2052   | Layout 5 | `db204357f7b9`  |
| 2044   | Layout 5 | `db204357f7b9`  |
| 2039   | Layout 5 | `db204357f7b9`  |
| 2032   | Layout 5 | `db204357f7b9`  |
| 2025   | Layout 5 | `db204357f7b9`  |
| 2011   | Layout 5 | `db204357f7b9`  |
| 2005   | Layout 5 | `db204357f7b9`  |
| 2000   | Layout 5 | `db204357f7b9`  |
| 1996   | Layout 5 | `db204357f7b9`  |
| 1991   | Layout 5 | `db204357f7b9`  |
| 1985   | Layout 5 | `db204357f7b9`  |
| 1980   | Layout 5 | `db204357f7b9`  |
| 1969   | Layout 5 | `db204357f7b9`  |
| 1964   | Layout 5 | `db204357f7b9`  |
| 1958   | Layout 5 | `db204357f7b9`  |
| 1950   | Layout 5 | `db204357f7b9`  |
| 1945   | Layout 4 | `db204357f7b9`  |
| 1937   | Layout 4 | `db204357f7b9`  |
| 1933   | Layout 4 | `db204357f7b9`  |
| 1927   | Layout 4 | `db204357f7b9`  |
| 1921   | Layout 4 | `db204357f7b9`  |
| 1914   | Layout 4 | `db204357f7b9`  |
| 1908   | Layout 4 | `db204357f7b9`  |
| 1897   | Layout 4 | `db204357f7b9`  |
| 1892   | Layout 4 | `db204357f7b9`  |
| 1886   | Layout 4 | `db204357f7b9`  |
| 1881   | Layout 4 | `db204357f7b9`  |
| 1871   | Layout 4 | `db204357f7b9`  |
| 1866   | Layout 4 | `db204357f7b9`  |
| 1862   | Layout 4 | `db204357f7b9`  |
| 1854   | Layout 4 | `db204357f7b9`  |
| 1846   | Layout 4 | `db204357f7b9`  |
| 1838   | Layout 4 | `db204357f7b9`  |
| 1832   | Layout 4 | `db204357f7b9`  |
| 1826   | Layout 4 | `db204357f7b9`  |
| 1822   | Layout 4 | `db204357f7b9`  |
| 1818   | Layout 4 | `db204357f7b9`  |
| 1804   | Layout 4 | `db204357f7b9`  |
| 1794   | Layout 4 | `db204357f7b9`  |
| 1790   | Layout 4 | `db204357f7b9`  |
| 1784   | Layout 4 | `db204357f7b9`  |
| 1774   | Layout 4 | `db204357f7b9`  |
| 1771   | Layout 4 | `db204357f7b9`  |
| 1762   | Layout 4 | `db204357f7b9`  |
| 1759   | Layout 4 | `db204357f7b9`  |
| 1754   | Layout 4 | `db204357f7b9`  |
| 1749   | Layout 4 | `db204357f7b9`  |
| 1743   | Layout 4 | `db204357f7b9`  |
| 1737   | Layout 4 | `db204357f7b9`  |
| 1731   | Layout 4 | `db204357f7b9`  |
| 1725   | Layout 4 | `db204357f7b9`  |
| 1717   | Layout 4 | `db204357f7b9`  |
| 1710   | Layout 4 | `db204357f7b9`  |
| 1704   | Layout 4 | `db204357f7b9`  |
| 1698   | Layout 4 | `db204357f7b9`  |
| 1690   | Layout 4 | `db204357f7b9`  |
| 1685   | Layout 4 | `db204357f7b9`  |
| 1680   | Layout 4 | `db204357f7b9`  |
| 1674   | Layout 4 | `db204357f7b9`  |
| 1668   | Layout 4 | `db204357f7b9`  |
| 1659   | Layout 4 | `db204357f7b9`  |
| 1649   | Layout 4 | `db204357f7b9`  |
| 1642   | Layout 4 | `db204357f7b9`  |
| 1636   | Layout 4 | `db204357f7b9`  |
| 1628   | Layout 4 | `db204357f7b9`  |
| 1622   | Layout 4 | `db204357f7b9`  |
| 1614   | Layout 4 | `db204357f7b9`  |
| 1608   | Layout 4 | `db204357f7b9`  |
| 1602   | Layout 4 | `db204357f7b9`  |
| 1598   | Layout 3 | `db204357f7b9`  |
| 1594   | Layout 3 | `db204357f7b9`  |
| 1590   | Layout 3 | `db204357f7b9`  |
| 1587   | Layout 3 | `db204357f7b9`  |
| 1584   | Layout 3 | `db204357f7b9`  |
| 1579   | Layout 3 | `db204357f7b9`  |
| 1572   | Layout 3 | `db204357f7b9`  |
| 1565   | Layout 3 | `db204357f7b9`  |
| 1559   | Layout 3 | `db204357f7b9`  |
| 1554   | Layout 3 | `db204357f7b9`  |
| 1547   | Layout 3 | `db204357f7b9`  |
| 1537   | Layout 3 | `db204357f7b9`  |
| 1529   | Layout 3 | `db204357f7b9`  |
| 1524   | Layout 3 | `db204357f7b9`  |
| 1519   | Layout 3 | `db204357f7b9`  |
| 1509   | Layout 3 | `db204357f7b9`  |
| 1506   | Layout 3 | `db204357f7b9`  |
| 1504   | Layout 3 | `db204357f7b9`  |
| 1500   | Layout 3 | `db204357f7b9`  |
| 1493   | Layout 3 | `db204357f7b9`  |
| 1489   | Layout 3 | `db204357f7b9`  |
| 1485   | Layout 3 | `db204357f7b9`  |
| 1481   | Layout 3 | `db204357f7b9`  |
| 1474   | Layout 3 | `db204357f7b9`  |
| 1466   | Layout 3 | `db204357f7b9`  |
| 1462   | Layout 3 | `db204357f7b9`  |
| 1459   | Layout 3 | `db204357f7b9`  |
| 1453   | Layout 3 | `db204357f7b9`  |
| 1450   | Layout 3 | `db204357f7b9`  |
| 1445   | Layout 3 | `db204357f7b9`  |
| 1439   | Layout 3 | `db204357f7b9`  |
| 1433   | Layout 3 | `db204357f7b9`  |
| 1430   | Layout 3 | `db204357f7b9`  |
| 1426   | Layout 3 | `db204357f7b9`  |
| 1421   | Layout 3 | `db204357f7b9`  |
| 1417   | Layout 3 | `db204357f7b9`  |
| 1416   | Layout 3 | `db204357f7b9`  |
| 1409   | Layout 3 | `db204357f7b9`  |
| 1405   | Layout 3 | `db204357f7b9`  |
| 1401   | Layout 3 | `db204357f7b9`  |
| 1396   | Layout 3 | `db204357f7b9`  |
| 1391   | Layout 3 | `db204357f7b9`  |
| 1390   | Layout 3 | `db204357f7b9`  |
| 1386   | Layout 3 | `db204357f7b9`  |
| 1381   | Layout 3 | `db204357f7b9`  |
| 1379   | Layout 3 | `db204357f7b9`  |
| 1372   | Layout 3 | `db204357f7b9`  |
| 1366   | Layout 3 | `db204357f7b9`  |
| 1364   | Layout 3 | `db204357f7b9`  |
| 1363   | Layout 3 | `db204357f7b9`  |
| 1360   | Layout 3 | `db204357f7b9`  |
| 1358   | Layout 3 | `db204357f7b9`  |
| 1355   | Layout 3 | `db204357f7b9`  |
| 1351   | Layout 3 | `db204357f7b9`  |
| 1348   | Layout 3 | `db204357f7b9`  |
| 1346   | Layout 3 | `db204357f7b9`  |
| 1341   | Layout 2 | `db204357f7b9`  |
| 1340   | Layout 2 | `db204357f7b9`  |
| 1338   | Layout 2 | `db204357f7b9`  |
| 1335   | Layout 2 | `db204357f7b9`  |
| 1333   | Layout 2 | `db204357f7b9`  |
| 1329   | Layout 2 | `db204357f7b9`  |
| 1327   | Layout 2 | `db204357f7b9`  |
| 1324   | Layout 1 | `db204357f7b9`  |
| 1321   | Layout 1 | `db204357f7b9`  |
| 1319   | Layout 1 | `db204357f7b9`  |
| 1318   | Layout 1 | `db204357f7b9`  |
| 1316   | Layout 1 | `db204357f7b9`  |
| 1313   | Layout 1 | `db204357f7b9`  |
| 1311   | Layout 1 | `db204357f7b9`  |
| 1309   | Layout 1 | `db204357f7b9`  |
| 1304   | Layout 1 | `db204357f7b9`  |
| 1292   | Layout 1 | `db204357f7b9`  |
| 1286   | Layout 1 | `db204357f7b9`  |
| 1280   | No file  | `db204357f7b9`  |
| 1276   | No file  | `db204357f7b9`  |
| 1267   | No file  | `db204357f7b9`  |
| 1261   | No file  | `db204357f7b9`  |
| 1256   | No file  | `db204357f7b9`  |
| 1250   | No file  | `db204357f7b9`  |
| 1246   | No file  | `db204357f7b9`  |
| 1239   | No file  | `db204357f7b9`  |
| 1230   | No file  | `db204357f7b9`  |
| 1226   | No file  | `db204357f7b9`  |
| 1220   | No file  | `db204357f7b9`  |
| 1217   | No file  | `db204357f7b9`  |
| 1211   | No file  | `db204357f7b9`  |
| 1210   | No file  | `db204357f7b9`  |
| 1208   | No file  | `db204357f7b9`  |
| 1203   | No file  | `db204357f7b9`  |
| 1197   | No file  | `db204357f7b9`  |
| 1194   | No file  | `db204357f7b9`  |
| 1192   | No file  | `db204357f7b9`  |
| 1187   | No file  | `db204357f7b9`  |
| 1183   | No file  | `db204357f7b9`  |
| 1177   | No file  | `db204357f7b9`  |
| 1173   | No file  | `db204357f7b9`  |
| 1167   | No file  | `db204357f7b9`  |
| 1164   | No file  | `db204357f7b9`  |
| 1156   | No file  | `db204357f7b9`  |
| 1149   | No file  | `db204357f7b9`  |
| 1144   | No file  | `db204357f7b9`  |
| 1137   | No file  | `db204357f7b9`  |
| 1132   | No file  | `db204357f7b9`  |
| 1127   | No file  | `db204357f7b9`  |
| 1122   | No file  | `db204357f7b9`  |
| 1118   | No file  | `db204357f7b9`  |
| 1114   | No file  | `db204357f7b9`  |
| 1109   | No file  | `db204357f7b9`  |
| 1102   | No file  | `db204357f7b9`  |
| 1096   | No file  | `db204357f7b9`  |
| 1088   | No file  | `db204357f7b9`  |
| 1081   | No file  | `db204357f7b9`  |
| 1076   | No file  | `db204357f7b9`  |
| 1069   | No file  | `db204357f7b9`  |
| 1064   | No file  | `db204357f7b9`  |
| 1058   | No file  | `db204357f7b9`  |
| 1051   | No file  | `db204357f7b9`  |
| 1044   | No file  | `db204357f7b9`  |
| 1036   | No file  | `db204357f7b9`  |
| 1026   | No file  | `db204357f7b9`  |
| 1016   | No file  | `db204357f7b9`  |
| 1009   | No file  | `db204357f7b9`  |
| 1005   | No file  | `db204357f7b9`  |
| 1000   | No file  | `db204357f7b9`  |
| 998    | No file  | `db204357f7b9`  |
| 990    | No file  | `db204357f7b9`  |
| 979    | No file  | `db204357f7b9`  |
| 972    | No file  | `db204357f7b9`  |
| 963    | No file  | `db204357f7b9`  |
| 955    | No file  | `db204357f7b9`  |
| 946    | No file  | `db204357f7b9`  |
| 938    | No file  | `db204357f7b9`  |
| 927    | No file  | `db204357f7b9`  |
| 911    | No file  | `db204357f7b9`  |
| 904    | No file  | `db204357f7b9`  |
| 899    | No file  | `db204357f7b9`  |
| 894    | No file  | `db204357f7b9`  |
| 885    | No file  | `db204357f7b9`  |
| 879    | No file  | `db204357f7b9`  |
| 872    | No file  | `db204357f7b9`  |
| 864    | No file  | `db204357f7b9`  |
| 855    | No file  | `db204357f7b9`  |
| 853    | No file  | `db204357f7b9`  |
| 845    | No file  | `db204357f7b9`  |
| 837    | No file  | `db204357f7b9`  |
| 829    | No file  | `db204357f7b9`  |
| 822    | No file  | `db204357f7b9`  |
| 814    | No file  | `db204357f7b9`  |
| 805    | No file  | `db204357f7b9`  |
| 794    | No file  | `db204357f7b9`  |
| 787    | No file  | `db204357f7b9`  |
| 780    | No file  | `db204357f7b9`  |
| 771    | No file  | `db204357f7b9`  |
| 760    | No file  | `db204357f7b9`  |
| 748    | No file  | `db204357f7b9`  |
| 741    | No file  | `db204357f7b9`  |
| 736    | No file  | `db204357f7b9`  |
| 731    | No file  | `db204357f7b9`  |
| 723    | No file  | `db204357f7b9`  |
| 711    | No file  | `db204357f7b9`  |
| 707    | No file  | `db204357f7b9`  |
| 697    | No file  | `db204357f7b9`  |
| 689    | No file  | `db204357f7b9`  |
| 683    | No file  | `db204357f7b9`  |
| 678    | No file  | `db204357f7b9`  |
| 670    | No file  | `db204357f7b9`  |
| 661    | No file  | `db204357f7b9`  |
| 656    | No file  | `db204357f7b9`  |
| 652    | No file  | `db204357f7b9`  |
| 643    | No file  | `db204357f7b9`  |
| 637    | No file  | `db204357f7b9`  |
| 630    | No file  | `db204357f7b9`  |
| 627    | No file  | `db204357f7b9`  |
| 621    | No file  | `db204357f7b9`  |
| 617    | No file  | `db204357f7b9`  |
| 615    | No file  | `db204357f7b9`  |
| 606    | No file  | `db204357f7b9`  |
| 599    | No file  | `db204357f7b9`  |
| 592    | No file  | `db204357f7b9`  |
| 586    | No file  | `db204357f7b9`  |
| 577    | No file  | `db204357f7b9`  |
| 569    | No file  | `db204357f7b9`  |
| 561    | No file  | `db204357f7b9`  |
| 554    | No file  | `db204357f7b9`  |
| 542    | No file  | `db204357f7b9`  |
| 532    | No file  | `db204357f7b9`  |
| 531    | No file  | `db204357f7b9`  |
| 526    | No file  | `db204357f7b9`  |
| 521    | No file  | `db204357f7b9`  |
| 517    | No file  | `db204357f7b9`  |
| 510    | No file  | `db204357f7b9`  |
| 508    | No file  | `db204357f7b9`  |
| 504    | No file  | `db204357f7b9`  |
| 497    | No file  | `db204357f7b9`  |
| 491    | No file  | `db204357f7b9`  |
| 485    | No file  | `db204357f7b9`  |
| 478    | No file  | `db204357f7b9`  |
| 472    | No file  | `db204357f7b9`  |
| 466    | No file  | `db204357f7b9`  |
| 457    | No file  | `db204357f7b9`  |
| 452    | No file  | `db204357f7b9`  |
| 449    | No file  | `db204357f7b9`  |
| 435    | No file  | `db204357f7b9`  |

<!-- versions:end -->

## Companion Files

| File                             | Required | Role                                                                     |
| -------------------------------- | -------- | ------------------------------------------------------------------------ |
| `languagedata_en.loc`            | Optional | Product names (LOC type 50), category names (type 51), item names (type 0) |

All multi-byte values are little-endian.

## Layout 6

The live client ships the table with no rows: the PABR header, a count of
`0`, an empty string table and the trailer, the 20 bytes of the
[empty tables](empty_bss.md).

### File Layout

| Offset              | Type         | Field        | Notes                                            |
| ------------------- | ------------ | ------------ | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                     |
| `+0x04`             | u32          | count        | Number of rows. `0`                              |
| `+0x08`             | String Table | string_table | See String Table                                 |
| `string_table+0x00` | u32          | table_start  | Offset of the string table. `0x08`               |
| `string_table+0x04` | u32          | zero         | Always `0`                                       |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                           |
| ------- | ------------------ | ------------ | --------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings. `0` on the live client                       |
| `+0x04` | pstr[string_count] | strings      | The purchase conditions `buy_condition_index` points at, UTF-8 |

## Layout 5

Clients up to 2347 fill the table: `count` rows sit between the count and the
string table (15,398 rows on client 2347). The String Table is the same as in
Layout 6.

### File Layout

| Offset              | Type         | Field        | Notes                                         |
| ------------------- | ------------ | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32          | count        | Number of rows                                |
| `+0x08`             | Row[count]   | rows         | See Row                                       |
| `rows+0x00`         | String Table | string_table | See String Table                              |
| `string_table+0x00` | u32          | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32          | zero         | Always `0`                                    |

### Row (132 bytes)

The map key, then the client's product record in read order (see Field
Names). Value counts are from client 1784 (Layout 4), if a note names no other.

| Offset  | Type            | Field                 | Notes                                                        |
| ------- | --------------- | --------------------- | ------------------------------------------------------------ |
| `+0x00` | u32             | product_no            | Map key: the [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) product ID |
| `+0x04` | u32             | product_no_dup        | The record's own product number. Equals `product_no` in every row |
| `+0x08` | i64             | discount_price        | `DiscountPrice`. `0` on clients 1286 to 2347                 |
| `+0x10` | i64             | start_sell_time       | Start of the sale in Unix seconds, `getStartSellTime()`. `-2` (none) on clients 1286 to 2347 |
| `+0x18` | i64             | end_sell_time         | End of the sale, `getEndSellTime()`. `-2`, as `start_sell_time` |
| `+0x20` | i64             | start_discount_time   | Start of the discount, `getStartDiscountTime()`. `-2`, as `start_sell_time` |
| `+0x28` | i64             | end_discount_time     | End of the discount, `getEndDiscountTime()`. `-2`, as `start_sell_time` |
| `+0x30` | u8              | is_mall_display       | `1` on 7,856 rows, `0` on 3,661                              |
| `+0x31` | u8              | price_type            | See Price Types                                              |
| `+0x32` | u64             | price                 | Price in the `price_type` currency, `1` to `100000000`       |
| `+0x3A` | u8              | has_sales_day_of_week | `1` when `SalesdayOfWeek` is set. `0` on clients 1346 to 2347 |
| `+0x3B` | u8[7]           | sales_day_of_week     | `SalesdayOfWeek`: one flag per weekday. `0` on clients 1346 to 2347 |
| `+0x42` | u8              | policy_able           | `1` on 11,468 rows, `0` on 49                                |
| `+0x43` | u8              | is_gallery            | `isGallery`: `1` on 5,307 of 12,634 rows of client 1950      |
| `+0x44` | u8              | is_main_product       | The product that stands for its `offer_group`, see Notes. `1` on 5,545 rows, `0` on 5,972 |
| `+0x45` | Coupon Category | coupon_category       | The product's category path                                  |
| `+0x4F` | Coupon Category | coupon_category_sub1  | A second category path. `main` `-1` (none) on 11,290 rows    |
| `+0x59` | Coupon Category | coupon_category_sub2  | A third category path. `main` `-1` (none) on 5,815 rows      |
| `+0x63` | u8              | product_tag           | Tag on the product's icon, `0` for none, `getTag()`, see Notes |
| `+0x64` | u32             | offer_group           | The `offer_group` of [`cashproduct_grouplist.bss`](cashproduct_grouplist_bss.md). `0` (none) on 4,606 rows |
| `+0x68` | u32             | display_order         | Sort position in the shop list                               |
| `+0x6C` | u16             | display_filter        | `0` to `16`, and `16681` on product 82217                    |
| `+0x6E` | u32             | product_item_count    | How many items the product grants, `0` to `10`               |
| `+0x72` | u32             | product_item_key0     | The first item the product grants (LOC type 0). `0` on the 345 rows with `product_item_count` `0` |
| `+0x76` | u8              | is_random_box         | `1` on 192 rows                                              |
| `+0x77` | u8              | adult                 | `1` on 10,846 rows, `0` on 671                               |
| `+0x78` | u64             | class_mask            | Bit `n` is class type `n`. The upper half repeats bit 31 (577 rows have it). `0` on 3,704 rows |
| `+0x80` | u32             | buy_condition_index   | Index into `strings`: the purchase condition. String `0` is empty, the value on 11,426 rows |

### Coupon Category (10 bytes)

A category path of [`cashproductcategory.dbss`](../dbss/cashproductcategory_dbss.md):
`(main, middle, small)` names one of its categories, `-1` ends the path.

| Offset  | Type | Field      | Notes                                                                                   |
| ------- | ---- | ---------- | --------------------------------------------------------------------------------------- |
| `+0x00` | i16  | main       | Main category key. `-1` for no path                                                     |
| `+0x02` | i16  | middle     | Middle category key, or `-1`                                                            |
| `+0x04` | i16  | small      | Small category key, or `-1`                                                             |
| `+0x06` | i16  | tiny       | `-1` on 11,401 rows of `coupon_category`, and in every row of the two others            |
| `+0x08` | u8   | unknown_08 | `0` on clients 1430 to 2347, other values in older clients, see Open Questions  |
| `+0x09` | u8   | padding_09 | Alignment byte, never written, see Notes                                                |

## Layout 4

There is no `is_gallery`. Only the Row differs from Layout 5.

### Row (131 bytes)

| Offset  | Type            | Field                 | Notes |
| ------- | --------------- | --------------------- | ----- |
| `+0x00` | u32             | product_no            |       |
| `+0x04` | u32             | product_no_dup        |       |
| `+0x08` | i64             | discount_price        |       |
| `+0x10` | i64             | start_sell_time       |       |
| `+0x18` | i64             | end_sell_time         |       |
| `+0x20` | i64             | start_discount_time   |       |
| `+0x28` | i64             | end_discount_time     |       |
| `+0x30` | u8              | is_mall_display       |       |
| `+0x31` | u8              | price_type            |       |
| `+0x32` | u64             | price                 |       |
| `+0x3A` | u8              | has_sales_day_of_week |       |
| `+0x3B` | u8[7]           | sales_day_of_week     |       |
| `+0x42` | u8              | policy_able           |       |
| `+0x43` | u8              | is_main_product       |       |
| `+0x44` | Coupon Category | coupon_category       |       |
| `+0x4E` | Coupon Category | coupon_category_sub1  |       |
| `+0x58` | Coupon Category | coupon_category_sub2  |       |
| `+0x62` | u8              | product_tag           |       |
| `+0x63` | u32             | offer_group           |       |
| `+0x67` | u32             | display_order         |       |
| `+0x6B` | u16             | display_filter        |       |
| `+0x6D` | u32             | product_item_count    |       |
| `+0x71` | u32             | product_item_key0     |       |
| `+0x75` | u8              | is_random_box         |       |
| `+0x76` | u8              | adult                 |       |
| `+0x77` | u64             | class_mask            |       |
| `+0x7F` | u32             | buy_condition_index   |       |

## Layout 3

There is no `policy_able`. Only the Row differs from Layout 4.

### Row (130 bytes)

| Offset  | Type            | Field                 | Notes |
| ------- | --------------- | --------------------- | ----- |
| `+0x00` | u32             | product_no            |       |
| `+0x04` | u32             | product_no_dup        |       |
| `+0x08` | i64             | discount_price        |       |
| `+0x10` | i64             | start_sell_time       |       |
| `+0x18` | i64             | end_sell_time         |       |
| `+0x20` | i64             | start_discount_time   |       |
| `+0x28` | i64             | end_discount_time     |       |
| `+0x30` | u8              | is_mall_display       |       |
| `+0x31` | u8              | price_type            |       |
| `+0x32` | u64             | price                 |       |
| `+0x3A` | u8              | has_sales_day_of_week |       |
| `+0x3B` | u8[7]           | sales_day_of_week     |       |
| `+0x42` | u8              | is_main_product       |       |
| `+0x43` | Coupon Category | coupon_category       |       |
| `+0x4D` | Coupon Category | coupon_category_sub1  |       |
| `+0x57` | Coupon Category | coupon_category_sub2  |       |
| `+0x61` | u8              | product_tag           |       |
| `+0x62` | u32             | offer_group           |       |
| `+0x66` | u32             | display_order         |       |
| `+0x6A` | u16             | display_filter        |       |
| `+0x6C` | u32             | product_item_count    |       |
| `+0x70` | u32             | product_item_key0     |       |
| `+0x74` | u8              | is_random_box         |       |
| `+0x75` | u8              | adult                 |       |
| `+0x76` | u64             | class_mask            |       |
| `+0x7E` | u32             | buy_condition_index   |       |

## Layout 2

There are no `has_sales_day_of_week` and `sales_day_of_week`. Only the Row differs from Layout 3.

### Row (122 bytes)

| Offset  | Type             | Field                | Notes |
| ------- | ---------------- | -------------------- | ----- |
| `+0x00` | u32              | product_no           |  |
| `+0x04` | u32              | product_no_dup       |  |
| `+0x08` | i64              | discount_price       |  |
| `+0x10` | i64              | start_sell_time      |  |
| `+0x18` | i64              | end_sell_time        |  |
| `+0x20` | i64              | start_discount_time  |  |
| `+0x28` | i64              | end_discount_time    |  |
| `+0x30` | u8               | is_mall_display      |  |
| `+0x31` | u8               | price_type           |  |
| `+0x32` | u64              | price                |  |
| `+0x3A` | u8               | is_main_product      |  |
| `+0x3B` | Coupon Category  | coupon_category      |  |
| `+0x45` | Coupon Category  | coupon_category_sub1 |  |
| `+0x4F` | Coupon Category  | coupon_category_sub2 |  |
| `+0x59` | u8               | product_tag          |  |
| `+0x5A` | u32              | offer_group          |  |
| `+0x5E` | u32              | display_order        |  |
| `+0x62` | u16              | display_filter       |  |
| `+0x64` | u32              | product_item_count   |  |
| `+0x68` | u32              | product_item_key0    |  |
| `+0x6C` | u8               | is_random_box        |  |
| `+0x6D` | u8               | adult                |  |
| `+0x6E` | u64              | class_mask           |  |
| `+0x76` | u32              | buy_condition_index  |  |

## Layout 1

`product_no` and `product_no_dup` are u16. Only the Row differs from Layout 2.

### Row (118 bytes)

| Offset  | Type             | Field                | Notes |
| ------- | ---------------- | -------------------- | ----- |
| `+0x00` | u16              | product_no           |  |
| `+0x02` | u16              | product_no_dup       |  |
| `+0x04` | i64              | discount_price       |  |
| `+0x0C` | i64              | start_sell_time      |  |
| `+0x14` | i64              | end_sell_time        |  |
| `+0x1C` | i64              | start_discount_time  |  |
| `+0x24` | i64              | end_discount_time    |  |
| `+0x2C` | u8               | is_mall_display      |  |
| `+0x2D` | u8               | price_type           |  |
| `+0x2E` | u64              | price                |  |
| `+0x36` | u8               | is_main_product      |  |
| `+0x37` | Coupon Category  | coupon_category      |  |
| `+0x41` | Coupon Category  | coupon_category_sub1 |  |
| `+0x4B` | Coupon Category  | coupon_category_sub2 |  |
| `+0x55` | u8               | product_tag          |  |
| `+0x56` | u32              | offer_group          |  |
| `+0x5A` | u32              | display_order        |  |
| `+0x5E` | u16              | display_filter       |  |
| `+0x60` | u32              | product_item_count   |  |
| `+0x64` | u32              | product_item_key0    |  |
| `+0x68` | u8               | is_random_box        |  |
| `+0x69` | u8               | adult                |  |
| `+0x6A` | u64              | class_mask           |  |
| `+0x72` | u32              | buy_condition_index  |  |

## Price Types

`price_type` against the `PriceType` text of the version 1784 server sheet (see
Field Names), the same four values as `price_type` of
[`cashproductcategory.dbss`](../dbss/cashproductcategory_dbss.md#price-types):

| Value | Sheet `PriceType` | Rows (client 1784) |
| ----- | ----------------- | ------------------ |
| 0     | `Silver`          | 136                |
| 1     | `Cash`            | 37                 |
| 2     | `Pearl`           | 10,974             |
| 3     | `Mileage`         | 370                |

## Purchase Conditions

The string table of client 1784 holds 12 strings, the empty one first. The
others are condition calls, such as `checkUserType(2)`,
`getlevel()>55;`, `!checkSteamUser()` and `getPearlUsedMonthly()>4999`. 91
rows point at one of them.

## Field Names

The game code of client 1784 copies each row field by field out of the
product record the shop uses, the one the `CashProduct_Table` sheet and the
Lua getters read. That names the fields whose value is constant:
`discount_price` (column `DiscountPrice`), the four times (`getStartSellTime()`,
`getEndSellTime()`, `getStartDiscountTime()` and `getEndDiscountTime()`, called
by [`panel_ingamecashshop.luac`](../lua/panel_ingamecashshop_luac.md)),
`is_main_product` (`isMainProduct()`, no column) and `product_tag`
(`getTag()`). A time of `-2` is none, the default of the record.

`has_sales_day_of_week` and `sales_day_of_week` come from `SalesdayOfWeek`. The
client reads that column and the sale and discount periods only when a switch is
on, and it is off in the program, so all of them keep their defaults in the file.
The server sends them at run time.

`is_gallery` is the last column of `CashProductTable` in a set of server sheets
from about client 2052. It equals the byte on 12,634 of 12,634 rows of client 1950
and on 12,997 of 12,999 of client 2052.

The `CashProduct_Table` sheet of the version 1784 server datasheets holds
11,836 products, every key of the client 1784 file among them. Sheet rows
against the client 1784 file:

| Field                | Column                                                        | Same value (client 1784) |
| -------------------- | ------------------------------------------------------------- | ------------------------ |
| product_no           | `ProductNo`                                                   | 11,517 of 11,517         |
| is_mall_display      | `IsMallDisplay`                                               | 10,798 of 11,517         |
| price_type           | `PriceType`                                                   | 11,517 of 11,517         |
| price                | `Price`                                                       | 11,517 of 11,517         |
| policy_able          | `PolicyAble`                                                  | 11,517 of 11,517         |
| coupon_category      | `CouponCategory_Main`, `_Middle`, `_Small`, `_Tiny`           | 11,517 of 11,517         |
| coupon_category_sub1 | `CouponCategory_Sub1_Main`, `_Sub1_Middle`                    | 11,517 of 11,517         |
| coupon_category_sub2 | `CouponCategory_Sub2_Main`, `_Sub2_Middle`                    | 11,517 of 11,517         |
| offer_group          | `OfferGroup`                                                  | 11,517 of 11,517         |
| display_order        | `DisplayOrder`                                                | 11,515 of 11,517         |
| display_filter       | `DisplayFilter`                                               | 11,517 of 11,517         |
| product_item_count   | the filled `ProductItemKey0` to `ProductItemKey9`             | 11,517 of 11,517         |
| product_item_key0    | `ProductItemKey0`                                             | 11,517 of 11,517         |
| is_random_box        | `IsRandomBox`                                                 | 11,517 of 11,517         |
| adult                | `Adult`                                                       | 11,517 of 11,517         |
| class_mask           | the columns `0` to `31`, bit `n` set where column `n` is `1`  | 11,517 of 11,517         |
| buy_condition_index  | `BuyCondition`                                                | 11,517 of 11,517         |

An empty sheet cell matches `-1` in the category fields. `DisplayFilter` is
`82217` on product 82217, which the u16 holds as `16681`. A private server's
own compiled `cashproductcachedata.bss` (11,835 rows) matches
`IsMallDisplay` and `DisplayOrder` on every row: it differs from the client
1784 file in `is_mall_display` on exactly the 719 rows the sheet misses and
in `display_order` on the 2 (products 22067 and 22068), so those are a
private server's edits. Every row with a `DisplayClassType` (7,812) has that
class type's bit set in `class_mask`.

The sheet's other columns (names, descriptions, the icon, the other nine
items and their counts, `PurchaseCountLimit`, `ResetType`) match no field.

## Notes

- Every `product_no` of client 1784 is a `cashproduct.dbss` product key
  there, and the two files hold the same 11,517 products.
- Every `(main, middle, small)` path of the three Coupon Category fields
  (17,446 paths with a `main`) is a category of `cashproductcategory.dbss`
  on client 1784.
- Each of the 939 offer groups of `cashproduct_grouplist.bss` on client
  1784 is the `offer_group` of at least one row.
- On client 1784 `is_main_product` is `1` on every product with no offer group
  and on exactly one product in 939 of the 1,298 offer groups. The other 359
  groups have none.
- `product_tag` is the `tag_type` of a
  [`cashproductcategory.dbss`](../dbss/cashproductcategory_dbss.md) row: the one
  of the first path, or when that is `0` the one of the third path, or of the
  second when there is no third. A first path without a category gives `8`. The
  rule fits all 11,517 rows of client 1784 and all 15,398 of client 2347. The
  game code of client 1784 replaces the sheet's `ProductTag` with it.
- `padding_09` is the byte that aligns the 10-byte path (four i16 and a u8) to
  2 bytes, and the client never sets it (game code of client 1784). It is the
  only field that differs on all 11,517 rows between the client 1784 file
  (`0x00`, `0x5C` and `0x01` in the three paths) and a private server's
  compiled file of the same build (`0x50`, `0x00` and `0x00`).
- The handler (`_bss/cashproductcachedata/`) shows one row per product: the
  product number and name, the category path, the price, the tag, the main
  product mark, the display order, the offer group, the first item, the
  classes and the purchase condition.

## Open Questions

### What `is_gallery` Does

The column names the flag, but I have not found what the shop does with it.

### Coupon Category `unknown_08`

The client sets the byte to `0` when it makes a path (game code of client
1784). On clients 1286 to 1421 each of the three paths holds one value on every
row of the file, some of them not `0`: `0xA0` and `0x97` in the second and
third path of client 1286, `0xFF` in the first one of client 1421. They look
like leftover bytes, as in `padding_09`, but no code of those clients confirms
it.
