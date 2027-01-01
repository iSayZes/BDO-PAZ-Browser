# `itemtradegrouptonpc.dbss` Format

## Purpose

Trade goods per trade NPC: the goods players sell to the NPC, built from the
server's `SellingToNpc_Table` (see [Field Names](#field-names)). The file holds one group per character key of
[`itemtrade.dbss`](itemtrade_dbss.md) (the same 126 keys on client 3464, in another order), and
each group lists items with their trade category. On client 3464 every group
holds one item except 40075 Fish Dad, whose group holds 1,501: trash loot,
fish, trade crates and the old regional trade goods.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes   | Records                     | Row bytes |
| ------ | -------------- | -------------------------------- | ------- | --------------------------- | --------- |
| 3      | 3561 and later | `itemtradegrouptonpc.dbss`       | 210,766 | 126 Group, 1,626 Item Entry | 129       |
| 3      | 3561 and later | `itemtradegrouptonpcoffset.dbss` | 1,516   | 126 Index Row               | 12        |
| 2      | 2726 to 3537   | `itemtradegrouptonpc.dbss`       | 207,262 | 1,626 Item Entry, 126 Group | 127       |
| 2      | 2726 to 3537   | `itemtradegrouptonpcoffset.dbss` | 1,264   | 126 Index Row               | 10        |
| 1      | 1329 to 2717   | `itemtradegrouptonpc.dbss`       | 192,751 | 1,561 Item Entry, 124 Group | 123       |
| 1      | 1329 to 2717   | `itemtradegrouptonpcoffset.dbss` | 1,244   | 124 Index Row               | 10        |

| Layout | File                             | Known              | Unknown          |
| ------ | -------------------------------- | ------------------ | ---------------- |
| 3      | `itemtradegrouptonpc.dbss`       | 186,376 B (88.4%)  | 24,390 B (11.6%) |
| 3      | `itemtradegrouptonpcoffset.dbss` | 1,516 B (100.0%)   | 0 B (0.0%)       |
| 2      | `itemtradegrouptonpc.dbss`       | 182,872 B (88.2%)  | 24,390 B (11.8%) |
| 2      | `itemtradegrouptonpcoffset.dbss` | 1,264 B (100.0%)   | 0 B (0.0%)       |
| 1      | `itemtradegrouptonpc.dbss`       | 192,751 B (100.0%) | 0 B (0.0%)       |
| 1      | `itemtradegrouptonpcoffset.dbss` | 1,244 B (100.0%)   | 0 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `57e257e1a4b1`  |
| 3561   | Layout 3             | `57e257e1a4b1`  |
| 3537   | Layout 2             | `57e257e1a4b1`  |
| 3483   | Layout 2             | `57e257e1a4b1`  |
| 3482   | Layout 2             | `57e257e1a4b1`  |
| 3474   | Layout 2             | `57e257e1a4b1`  |
| 3473   | Layout 2             | `57e257e1a4b1`  |
| 3464   | Layout 2             | `57e257e1a4b1`  |
| 3458   | Layout 2             | `57e257e1a4b1`  |
| 3454   | Layout 2             | `57e257e1a4b1`  |
| 3444   | Layout 2             | `57e257e1a4b1`  |
| 3435   | Layout 2             | `57e257e1a4b1`  |
| 3426   | Layout 2             | `57e257e1a4b1`  |
| 3418   | Layout 2             | `57e257e1a4b1`  |
| 3412   | Layout 2             | `57e257e1a4b1`  |
| 3402   | Layout 2             | `57e257e1a4b1`  |
| 3396   | Layout 2             | `57e257e1a4b1`  |
| 3387   | Layout 2             | `57e257e1a4b1`  |
| 3381   | Layout 2             | `57e257e1a4b1`  |
| 3373   | Layout 2             | `57e257e1a4b1`  |
| 3364   | Layout 2             | `57e257e1a4b1`  |
| 3356   | Layout 2             | `57e257e1a4b1`  |
| 3349   | Layout 2             | `57e257e1a4b1`  |
| 3342   | Layout 2             | `57e257e1a4b1`  |
| 3335   | Layout 2             | `57e257e1a4b1`  |
| 3326   | Layout 2             | `57e257e1a4b1`  |
| 3321   | Layout 2             | `57e257e1a4b1`  |
| 3314   | Layout 2             | `57e257e1a4b1`  |
| 3303   | Layout 2             | `57e257e1a4b1`  |
| 3302   | Layout 2             | `57e257e1a4b1`  |
| 3293   | Layout 2             | `57e257e1a4b1`  |
| 3283   | Layout 2             | `57e257e1a4b1`  |
| 3275   | Layout 2             | `57e257e1a4b1`  |
| 3267   | Layout 2             | `57e257e1a4b1`  |
| 3258   | Layout 2             | `57e257e1a4b1`  |
| 3251   | Layout 2             | `57e257e1a4b1`  |
| 3242   | Layout 2             | `57e257e1a4b1`  |
| 3235   | Layout 2             | `57e257e1a4b1`  |
| 3229   | Layout 2             | `57e257e1a4b1`  |
| 3212   | Layout 2             | `57e257e1a4b1`  |
| 3203   | Layout 2             | `57e257e1a4b1`  |
| 3193   | Layout 2             | `57e257e1a4b1`  |
| 3186   | Layout 2             | `57e257e1a4b1`  |
| 3177   | Layout 2             | `57e257e1a4b1`  |
| 3169   | Layout 2             | `57e257e1a4b1`  |
| 3158   | Layout 2             | `57e257e1a4b1`  |
| 3151   | Layout 2             | `57e257e1a4b1`  |
| 3144   | Layout 2             | `57e257e1a4b1`  |
| 3133   | Layout 2             | `57e257e1a4b1`  |
| 3125   | Layout 2             | `57e257e1a4b1`  |
| 3118   | Layout 2             | `57e257e1a4b1`  |
| 3111   | Layout 2             | `57e257e1a4b1`  |
| 3103   | Layout 2             | `57e257e1a4b1`  |
| 3095   | Layout 2             | `57e257e1a4b1`  |
| 3086   | Layout 2             | `57e257e1a4b1`  |
| 3072   | Layout 2             | `57e257e1a4b1`  |
| 3062   | Layout 2             | `57e257e1a4b1`  |
| 3052   | Layout 2             | `57e257e1a4b1`  |
| 3045   | Layout 2             | `57e257e1a4b1`  |
| 3037   | Layout 2             | `57e257e1a4b1`  |
| 3030   | Layout 2             | `57e257e1a4b1`  |
| 3021   | Layout 2             | `57e257e1a4b1`  |
| 3012   | Layout 2             | `57e257e1a4b1`  |
| 3002   | Layout 2             | `57e257e1a4b1`  |
| 2995   | Layout 2             | `57e257e1a4b1`  |
| 2987   | Layout 2             | `57e257e1a4b1`  |
| 2978   | Layout 2             | `57e257e1a4b1`  |
| 2970   | Layout 2             | `57e257e1a4b1`  |
| 2959   | Layout 2             | `57e257e1a4b1`  |
| 2951   | Layout 2             | `57e257e1a4b1`  |
| 2942   | Layout 2             | `57e257e1a4b1`  |
| 2935   | Layout 2             | `57e257e1a4b1`  |
| 2932   | Layout 2             | `57e257e1a4b1`  |
| 2923   | Layout 2             | `57e257e1a4b1`  |
| 2919   | Layout 2             | `57e257e1a4b1`  |
| 2907   | Layout 2             | `57e257e1a4b1`  |
| 2900   | Layout 2             | `57e257e1a4b1`  |
| 2891   | Layout 2             | `57e257e1a4b1`  |
| 2882   | Layout 2             | `57e257e1a4b1`  |
| 2872   | Layout 2             | `57e257e1a4b1`  |
| 2863   | Layout 2             | `57e257e1a4b1`  |
| 2855   | Layout 2             | `57e257e1a4b1`  |
| 2849   | Layout 2             | `57e257e1a4b1`  |
| 2844   | Layout 2             | `57e257e1a4b1`  |
| 2834   | Layout 2             | `57e257e1a4b1`  |
| 2825   | Layout 2             | `57e257e1a4b1`  |
| 2819   | Layout 2             | `57e257e1a4b1`  |
| 2811   | Layout 2             | `57e257e1a4b1`  |
| 2803   | Layout 2             | `57e257e1a4b1`  |
| 2794   | Layout 2             | `57e257e1a4b1`  |
| 2783   | Layout 2             | `57e257e1a4b1`  |
| 2774   | Layout 2             | `57e257e1a4b1`  |
| 2765   | Layout 2             | `57e257e1a4b1`  |
| 2756   | Layout 2             | `57e257e1a4b1`  |
| 2750   | Layout 2             | `57e257e1a4b1`  |
| 2743   | Layout 2             | `57e257e1a4b1`  |
| 2736   | Layout 2             | `57e257e1a4b1`  |
| 2726   | Layout 2             | `57e257e1a4b1`  |
| 2717   | Layout 1             | `57e257e1a4b1`  |
| 2709   | Layout 1             | `57e257e1a4b1`  |
| 2703   | Layout 1             | `57e257e1a4b1`  |
| 2695   | Layout 1             | `57e257e1a4b1`  |
| 2684   | Layout 1             | `57e257e1a4b1`  |
| 2672   | Layout 1             | `57e257e1a4b1`  |
| 2665   | Layout 1             | `57e257e1a4b1`  |
| 2657   | Layout 1             | `57e257e1a4b1`  |
| 2649   | Layout 1             | `57e257e1a4b1`  |
| 2644   | Layout 1             | `57e257e1a4b1`  |
| 2637   | Layout 1             | `57e257e1a4b1`  |
| 2629   | Layout 1             | `57e257e1a4b1`  |
| 2619   | Layout 1             | `57e257e1a4b1`  |
| 2612   | Layout 1             | `57e257e1a4b1`  |
| 2606   | Layout 1             | `57e257e1a4b1`  |
| 2602   | Layout 1             | `57e257e1a4b1`  |
| 2601   | Layout 1             | `57e257e1a4b1`  |
| 2592   | Layout 1             | `57e257e1a4b1`  |
| 2583   | Layout 1             | `57e257e1a4b1`  |
| 2575   | Layout 1             | `57e257e1a4b1`  |
| 2567   | Layout 1             | `57e257e1a4b1`  |
| 2560   | Layout 1             | `57e257e1a4b1`  |
| 2553   | Layout 1             | `57e257e1a4b1`  |
| 2545   | Layout 1             | `57e257e1a4b1`  |
| 2538   | Layout 1             | `57e257e1a4b1`  |
| 2529   | Layout 1             | `57e257e1a4b1`  |
| 2519   | Layout 1             | `57e257e1a4b1`  |
| 2513   | Layout 1             | `57e257e1a4b1`  |
| 2510   | Layout 1             | `57e257e1a4b1`  |
| 2507   | Layout 1             | `57e257e1a4b1`  |
| 2503   | Layout 1             | `57e257e1a4b1`  |
| 2498   | Layout 1             | `57e257e1a4b1`  |
| 2492   | Layout 1             | `57e257e1a4b1`  |
| 2487   | Layout 1             | `57e257e1a4b1`  |
| 2480   | Layout 1             | `57e257e1a4b1`  |
| 2474   | Layout 1             | `57e257e1a4b1`  |
| 2468   | Layout 1             | `57e257e1a4b1`  |
| 2460   | Layout 1             | `57e257e1a4b1`  |
| 2453   | Layout 1             | `57e257e1a4b1`  |
| 2444   | Layout 1             | `57e257e1a4b1`  |
| 2438   | Layout 1             | `57e257e1a4b1`  |
| 2434   | Layout 1             | `57e257e1a4b1`  |
| 2429   | Layout 1             | `57e257e1a4b1`  |
| 2421   | Layout 1             | `57e257e1a4b1`  |
| 2414   | Layout 1             | `57e257e1a4b1`  |
| 2407   | Layout 1             | `57e257e1a4b1`  |
| 2401   | Layout 1             | `57e257e1a4b1`  |
| 2397   | Layout 1             | `57e257e1a4b1`  |
| 2393   | Layout 1             | `57e257e1a4b1`  |
| 2384   | Layout 1             | `57e257e1a4b1`  |
| 2378   | Layout 1             | `57e257e1a4b1`  |
| 2372   | Layout 1             | `57e257e1a4b1`  |
| 2358   | Layout 1             | `57e257e1a4b1`  |
| 2352   | Layout 1             | `57e257e1a4b1`  |
| 2347   | Layout 1             | `57e257e1a4b1`  |
| 2343   | Layout 1             | `57e257e1a4b1`  |
| 2335   | Layout 1             | `57e257e1a4b1`  |
| 2327   | Layout 1             | `57e257e1a4b1`  |
| 2324   | Layout 1             | `57e257e1a4b1`  |
| 2319   | Layout 1             | `57e257e1a4b1`  |
| 2313   | Layout 1             | `57e257e1a4b1`  |
| 2308   | Layout 1             | `57e257e1a4b1`  |
| 2302   | Layout 1             | `57e257e1a4b1`  |
| 2295   | Layout 1             | `57e257e1a4b1`  |
| 2290   | Layout 1             | `57e257e1a4b1`  |
| 2284   | Layout 1             | `57e257e1a4b1`  |
| 2276   | Layout 1             | `57e257e1a4b1`  |
| 2269   | Layout 1             | `57e257e1a4b1`  |
| 2259   | Layout 1             | `57e257e1a4b1`  |
| 2250   | Layout 1             | `57e257e1a4b1`  |
| 2243   | Layout 1             | `57e257e1a4b1`  |
| 2235   | Layout 1             | `57e257e1a4b1`  |
| 2229   | Layout 1             | `57e257e1a4b1`  |
| 2224   | Layout 1             | `57e257e1a4b1`  |
| 2218   | Layout 1             | `57e257e1a4b1`  |
| 2215   | Layout 1             | `57e257e1a4b1`  |
| 2207   | Layout 1             | `57e257e1a4b1`  |
| 2203   | Layout 1             | `57e257e1a4b1`  |
| 2196   | Layout 1             | `57e257e1a4b1`  |
| 2192   | Layout 1             | `57e257e1a4b1`  |
| 2189   | Layout 1             | `57e257e1a4b1`  |
| 2183   | Layout 1             | `57e257e1a4b1`  |
| 2179   | Layout 1             | `57e257e1a4b1`  |
| 2171   | Layout 1             | `57e257e1a4b1`  |
| 2163   | Layout 1             | `57e257e1a4b1`  |
| 2156   | Layout 1             | `57e257e1a4b1`  |
| 2151   | Layout 1             | `57e257e1a4b1`  |
| 2147   | Layout 1             | `57e257e1a4b1`  |
| 2142   | Layout 1             | `57e257e1a4b1`  |
| 2138   | Layout 1             | `57e257e1a4b1`  |
| 2134   | Layout 1             | `57e257e1a4b1`  |
| 2130   | Layout 1             | `57e257e1a4b1`  |
| 2122   | Layout 1             | `57e257e1a4b1`  |
| 2107   | Layout 1             | `57e257e1a4b1`  |
| 2098   | Layout 1             | `57e257e1a4b1`  |
| 2089   | Layout 1             | `57e257e1a4b1`  |
| 2081   | Layout 1             | `57e257e1a4b1`  |
| 2073   | Layout 1             | `57e257e1a4b1`  |
| 2067   | Layout 1             | `57e257e1a4b1`  |
| 2063   | Layout 1             | `57e257e1a4b1`  |
| 2059   | Layout 1             | `57e257e1a4b1`  |
| 2052   | Layout 1             | `57e257e1a4b1`  |
| 2044   | Layout 1             | `57e257e1a4b1`  |
| 2039   | Layout 1             | `57e257e1a4b1`  |
| 2032   | Layout 1             | `57e257e1a4b1`  |
| 2025   | Layout 1             | `57e257e1a4b1`  |
| 2011   | Layout 1             | `57e257e1a4b1`  |
| 2005   | Layout 1             | `57e257e1a4b1`  |
| 2000   | Layout 1             | `57e257e1a4b1`  |
| 1996   | Layout 1             | `57e257e1a4b1`  |
| 1991   | Layout 1             | `57e257e1a4b1`  |
| 1985   | Layout 1             | `57e257e1a4b1`  |
| 1980   | Layout 1             | `57e257e1a4b1`  |
| 1969   | Layout 1             | `57e257e1a4b1`  |
| 1964   | Layout 1             | `57e257e1a4b1`  |
| 1958   | Layout 1             | `57e257e1a4b1`  |
| 1950   | Layout 1             | `57e257e1a4b1`  |
| 1945   | Layout 1             | `57e257e1a4b1`  |
| 1937   | Layout 1             | `57e257e1a4b1`  |
| 1933   | Layout 1             | `57e257e1a4b1`  |
| 1927   | Layout 1             | `57e257e1a4b1`  |
| 1921   | Layout 1             | `57e257e1a4b1`  |
| 1914   | Layout 1             | `57e257e1a4b1`  |
| 1908   | Layout 1             | `57e257e1a4b1`  |
| 1897   | Layout 1             | `57e257e1a4b1`  |
| 1892   | Layout 1             | `57e257e1a4b1`  |
| 1886   | Layout 1             | `57e257e1a4b1`  |
| 1881   | Layout 1             | `57e257e1a4b1`  |
| 1871   | Layout 1             | `57e257e1a4b1`  |
| 1866   | Layout 1             | `57e257e1a4b1`  |
| 1862   | Layout 1             | `57e257e1a4b1`  |
| 1854   | Layout 1             | `57e257e1a4b1`  |
| 1846   | Layout 1             | `57e257e1a4b1`  |
| 1838   | Layout 1             | `57e257e1a4b1`  |
| 1832   | Layout 1             | `57e257e1a4b1`  |
| 1826   | Layout 1             | `57e257e1a4b1`  |
| 1822   | Layout 1             | `57e257e1a4b1`  |
| 1818   | Layout 1             | `57e257e1a4b1`  |
| 1804   | Layout 1             | `57e257e1a4b1`  |
| 1794   | Layout 1             | `57e257e1a4b1`  |
| 1790   | Layout 1             | `57e257e1a4b1`  |
| 1784   | Layout 1             | `57e257e1a4b1`  |
| 1774   | Layout 1             | `57e257e1a4b1`  |
| 1771   | Layout 1             | `57e257e1a4b1`  |
| 1762   | Layout 1             | `57e257e1a4b1`  |
| 1759   | Layout 1             | `57e257e1a4b1`  |
| 1754   | Layout 1             | `57e257e1a4b1`  |
| 1749   | Layout 1             | `57e257e1a4b1`  |
| 1743   | Layout 1             | `57e257e1a4b1`  |
| 1737   | Layout 1             | `57e257e1a4b1`  |
| 1731   | Layout 1             | `57e257e1a4b1`  |
| 1725   | Layout 1             | `57e257e1a4b1`  |
| 1717   | Layout 1             | `57e257e1a4b1`  |
| 1710   | Layout 1             | `57e257e1a4b1`  |
| 1704   | Layout 1             | `57e257e1a4b1`  |
| 1698   | Layout 1             | `57e257e1a4b1`  |
| 1690   | Layout 1             | `57e257e1a4b1`  |
| 1685   | Layout 1             | `57e257e1a4b1`  |
| 1680   | Layout 1             | `57e257e1a4b1`  |
| 1674   | Layout 1             | `57e257e1a4b1`  |
| 1668   | Layout 1             | `57e257e1a4b1`  |
| 1659   | Layout 1             | `57e257e1a4b1`  |
| 1649   | Layout 1             | `57e257e1a4b1`  |
| 1642   | Layout 1             | `57e257e1a4b1`  |
| 1636   | Layout 1             | `57e257e1a4b1`  |
| 1628   | Layout 1             | `57e257e1a4b1`  |
| 1622   | Layout 1             | `57e257e1a4b1`  |
| 1614   | Layout 1             | `57e257e1a4b1`  |
| 1608   | Layout 1             | `57e257e1a4b1`  |
| 1602   | Layout 1             | `57e257e1a4b1`  |
| 1598   | Layout 1             | `57e257e1a4b1`  |
| 1594   | Layout 1             | `57e257e1a4b1`  |
| 1590   | Layout 1             | `57e257e1a4b1`  |
| 1587   | Layout 1             | `57e257e1a4b1`  |
| 1584   | Layout 1             | `57e257e1a4b1`  |
| 1579   | Layout 1             | `57e257e1a4b1`  |
| 1572   | Layout 1             | `57e257e1a4b1`  |
| 1565   | Layout 1             | `57e257e1a4b1`  |
| 1559   | Layout 1             | `57e257e1a4b1`  |
| 1554   | Layout 1             | `57e257e1a4b1`  |
| 1547   | Layout 1             | `57e257e1a4b1`  |
| 1537   | Layout 1             | `57e257e1a4b1`  |
| 1529   | Layout 1             | `57e257e1a4b1`  |
| 1524   | Layout 1             | `57e257e1a4b1`  |
| 1519   | Layout 1             | `57e257e1a4b1`  |
| 1509   | Layout 1             | `57e257e1a4b1`  |
| 1506   | Layout 1             | `57e257e1a4b1`  |
| 1504   | Layout 1             | `57e257e1a4b1`  |
| 1500   | Layout 1             | `57e257e1a4b1`  |
| 1493   | Layout 1             | `57e257e1a4b1`  |
| 1489   | Layout 1             | `57e257e1a4b1`  |
| 1485   | Layout 1             | `57e257e1a4b1`  |
| 1481   | Layout 1             | `57e257e1a4b1`  |
| 1474   | Layout 1             | `57e257e1a4b1`  |
| 1466   | Layout 1             | `57e257e1a4b1`  |
| 1462   | Layout 1             | `57e257e1a4b1`  |
| 1459   | Layout 1             | `57e257e1a4b1`  |
| 1453   | Layout 1             | `57e257e1a4b1`  |
| 1450   | Layout 1             | `57e257e1a4b1`  |
| 1445   | Layout 1             | `57e257e1a4b1`  |
| 1439   | Layout 1             | `57e257e1a4b1`  |
| 1433   | Layout 1             | `57e257e1a4b1`  |
| 1430   | Layout 1             | `57e257e1a4b1`  |
| 1426   | Layout 1             | `57e257e1a4b1`  |
| 1421   | Layout 1             | `57e257e1a4b1`  |
| 1417   | Layout 1             | `57e257e1a4b1`  |
| 1416   | Layout 1             | `57e257e1a4b1`  |
| 1409   | Layout 1             | `57e257e1a4b1`  |
| 1405   | Layout 1             | `57e257e1a4b1`  |
| 1401   | Layout 1             | `57e257e1a4b1`  |
| 1396   | Layout 1             | `57e257e1a4b1`  |
| 1391   | Layout 1             | `57e257e1a4b1`  |
| 1390   | Layout 1             | `57e257e1a4b1`  |
| 1386   | Layout 1             | `57e257e1a4b1`  |
| 1381   | Layout 1             | `57e257e1a4b1`  |
| 1379   | Layout 1             | `57e257e1a4b1`  |
| 1372   | Layout 1             | `57e257e1a4b1`  |
| 1366   | Layout 1             | `57e257e1a4b1`  |
| 1364   | Layout 1             | `57e257e1a4b1`  |
| 1363   | Layout 1             | `57e257e1a4b1`  |
| 1360   | Layout 1             | `57e257e1a4b1`  |
| 1358   | Layout 1             | `57e257e1a4b1`  |
| 1355   | Layout 1             | `57e257e1a4b1`  |
| 1351   | Layout 1             | `57e257e1a4b1`  |
| 1348   | Layout 1             | `57e257e1a4b1`  |
| 1346   | Layout 1             | `57e257e1a4b1`  |
| 1341   | Layout 1             | `57e257e1a4b1`  |
| 1340   | Layout 1             | `57e257e1a4b1`  |
| 1338   | Layout 1             | `57e257e1a4b1`  |
| 1335   | Layout 1             | `57e257e1a4b1`  |
| 1333   | Layout 1             | `57e257e1a4b1`  |
| 1329   | Layout 1             | `57e257e1a4b1`  |
| 1327   | No file              | `57e257e1a4b1`  |
| 1324   | No file              | `57e257e1a4b1`  |
| 1321   | No file              | `57e257e1a4b1`  |
| 1319   | No file              | `57e257e1a4b1`  |
| 1318   | No file              | `57e257e1a4b1`  |
| 1316   | No file              | `57e257e1a4b1`  |
| 1313   | No file              | `57e257e1a4b1`  |
| 1311   | No documented layout | `57e257e1a4b1`  |
| 1309   | No documented layout | `57e257e1a4b1`  |
| 1304   | No documented layout | `57e257e1a4b1`  |
| 1292   | No documented layout | `57e257e1a4b1`  |
| 1286   | No documented layout | `57e257e1a4b1`  |
| 1280   | No documented layout | `57e257e1a4b1`  |
| 1276   | No documented layout | `57e257e1a4b1`  |
| 1267   | No file              | `57e257e1a4b1`  |
| 1261   | No file              | `57e257e1a4b1`  |
| 1256   | No file              | `57e257e1a4b1`  |
| 1250   | No file              | `57e257e1a4b1`  |
| 1246   | No file              | `57e257e1a4b1`  |
| 1239   | No file              | `57e257e1a4b1`  |
| 1230   | No file              | `57e257e1a4b1`  |
| 1226   | No file              | `57e257e1a4b1`  |
| 1220   | No file              | `57e257e1a4b1`  |
| 1217   | No file              | `57e257e1a4b1`  |
| 1211   | No file              | `57e257e1a4b1`  |
| 1210   | No file              | `57e257e1a4b1`  |
| 1208   | No file              | `57e257e1a4b1`  |
| 1203   | No file              | `57e257e1a4b1`  |
| 1197   | No file              | `57e257e1a4b1`  |
| 1194   | No file              | `57e257e1a4b1`  |
| 1192   | No file              | `57e257e1a4b1`  |
| 1187   | No file              | `57e257e1a4b1`  |
| 1183   | No file              | `57e257e1a4b1`  |
| 1177   | No file              | `57e257e1a4b1`  |
| 1173   | No file              | `57e257e1a4b1`  |
| 1167   | No file              | `57e257e1a4b1`  |
| 1164   | No file              | `57e257e1a4b1`  |
| 1156   | No file              | `57e257e1a4b1`  |
| 1149   | No file              | `57e257e1a4b1`  |
| 1144   | No file              | `57e257e1a4b1`  |
| 1137   | No file              | `57e257e1a4b1`  |
| 1132   | No file              | `57e257e1a4b1`  |
| 1127   | No file              | `57e257e1a4b1`  |
| 1122   | No file              | `57e257e1a4b1`  |
| 1118   | No file              | `57e257e1a4b1`  |
| 1114   | No file              | `57e257e1a4b1`  |
| 1109   | No file              | `57e257e1a4b1`  |
| 1102   | No file              | `57e257e1a4b1`  |
| 1096   | No file              | `57e257e1a4b1`  |
| 1088   | No file              | `57e257e1a4b1`  |
| 1081   | No file              | `57e257e1a4b1`  |
| 1076   | No file              | `57e257e1a4b1`  |
| 1069   | No file              | `57e257e1a4b1`  |
| 1064   | No file              | `57e257e1a4b1`  |
| 1058   | No file              | `57e257e1a4b1`  |
| 1051   | No file              | `57e257e1a4b1`  |
| 1044   | No file              | `57e257e1a4b1`  |
| 1036   | No file              | `57e257e1a4b1`  |
| 1026   | No file              | `57e257e1a4b1`  |
| 1016   | No file              | `57e257e1a4b1`  |
| 1009   | No file              | `57e257e1a4b1`  |
| 1005   | No file              | `57e257e1a4b1`  |
| 1000   | No file              | `57e257e1a4b1`  |
| 998    | No file              | `57e257e1a4b1`  |
| 990    | No file              | `57e257e1a4b1`  |
| 979    | No file              | `57e257e1a4b1`  |
| 972    | No file              | `57e257e1a4b1`  |
| 963    | No file              | `57e257e1a4b1`  |
| 955    | No file              | `57e257e1a4b1`  |
| 946    | No file              | `57e257e1a4b1`  |
| 938    | No file              | `57e257e1a4b1`  |
| 927    | No file              | `57e257e1a4b1`  |
| 911    | No file              | `57e257e1a4b1`  |
| 904    | No file              | `57e257e1a4b1`  |
| 899    | No file              | `57e257e1a4b1`  |
| 894    | No file              | `57e257e1a4b1`  |
| 885    | No file              | `57e257e1a4b1`  |
| 879    | No file              | `57e257e1a4b1`  |
| 872    | No file              | `57e257e1a4b1`  |
| 864    | No file              | `57e257e1a4b1`  |
| 855    | No file              | `57e257e1a4b1`  |
| 853    | No file              | `57e257e1a4b1`  |
| 845    | No file              | `57e257e1a4b1`  |
| 837    | No file              | `57e257e1a4b1`  |
| 829    | No file              | `57e257e1a4b1`  |
| 822    | No file              | `57e257e1a4b1`  |
| 814    | No file              | `57e257e1a4b1`  |
| 805    | No file              | `57e257e1a4b1`  |
| 794    | No file              | `57e257e1a4b1`  |
| 787    | No file              | `57e257e1a4b1`  |
| 780    | No file              | `57e257e1a4b1`  |
| 771    | No file              | `57e257e1a4b1`  |
| 760    | No file              | `57e257e1a4b1`  |
| 748    | No file              | `57e257e1a4b1`  |
| 741    | No file              | `57e257e1a4b1`  |
| 736    | No file              | `57e257e1a4b1`  |
| 731    | No file              | `57e257e1a4b1`  |
| 723    | No file              | `57e257e1a4b1`  |
| 711    | No file              | `57e257e1a4b1`  |
| 707    | No file              | `57e257e1a4b1`  |
| 697    | No file              | `57e257e1a4b1`  |
| 689    | No file              | `57e257e1a4b1`  |
| 683    | No file              | `57e257e1a4b1`  |
| 678    | No file              | `57e257e1a4b1`  |
| 670    | No file              | `57e257e1a4b1`  |
| 661    | No file              | `57e257e1a4b1`  |
| 656    | No file              | `57e257e1a4b1`  |
| 652    | No file              | `57e257e1a4b1`  |
| 643    | No file              | `57e257e1a4b1`  |
| 637    | No file              | `57e257e1a4b1`  |
| 630    | No file              | `57e257e1a4b1`  |
| 627    | No file              | `57e257e1a4b1`  |
| 621    | No file              | `57e257e1a4b1`  |
| 617    | No file              | `57e257e1a4b1`  |
| 615    | No file              | `57e257e1a4b1`  |
| 606    | No file              | `57e257e1a4b1`  |
| 599    | No file              | `57e257e1a4b1`  |
| 592    | No file              | `57e257e1a4b1`  |
| 586    | No file              | `57e257e1a4b1`  |
| 577    | No file              | `57e257e1a4b1`  |
| 569    | No file              | `57e257e1a4b1`  |
| 561    | No file              | `57e257e1a4b1`  |
| 554    | No file              | `57e257e1a4b1`  |
| 542    | No file              | `57e257e1a4b1`  |
| 532    | No file              | `57e257e1a4b1`  |
| 531    | No file              | `57e257e1a4b1`  |
| 526    | No file              | `57e257e1a4b1`  |
| 521    | No file              | `57e257e1a4b1`  |
| 517    | No file              | `57e257e1a4b1`  |
| 510    | No file              | `57e257e1a4b1`  |
| 508    | No file              | `57e257e1a4b1`  |
| 504    | No file              | `57e257e1a4b1`  |
| 497    | No file              | `57e257e1a4b1`  |
| 491    | No file              | `57e257e1a4b1`  |
| 485    | No file              | `57e257e1a4b1`  |
| 478    | No file              | `57e257e1a4b1`  |
| 472    | No file              | `57e257e1a4b1`  |
| 466    | No file              | `57e257e1a4b1`  |
| 457    | No file              | `57e257e1a4b1`  |
| 452    | No file              | `57e257e1a4b1`  |
| 449    | No file              | `57e257e1a4b1`  |
| 435    | No file              | `57e257e1a4b1`  |

<!-- versions:end -->

## Companion Files

None. The handler walks the groups in file order and does not need
`itemtradegrouptonpcoffset.dbss` (see below). NPC names come from LOC type `6`
(`_common/character.py`), item names from LOC type `0`, and the category
names from LOC type `37` under the `RESOURCE` sheet keys listed in
[Commerce Types](#commerce-types).

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_id`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 2.

### File Layout

No `PABR` magic and no string table. The groups fill the file to its last
byte.

| Offset  | Type         | Field  | Notes                                  |
| ------- | ------------ | ------ | -------------------------------------- |
| `+0x00` | u32          | count  | Number of groups; `126` on client 3464 |
| `+0x04` | Group[count] | groups | See Group                              |

### Group (variable: 8 bytes + item entries)

| Offset  | Type                   | Field        | Notes                                  |
| ------- | ---------------------- | ------------ | -------------------------------------- |
| `+0x00` | u32                    | character_id | Character key, LOC type `6`            |
| `+0x04` | u32                    | item_count   | Number of item entries                 |
| `+0x08` | Item Entry[item_count] | entries      | See Item Entry                         |

### Item Entry (129 bytes)

| Offset  | Type      | Field                            | Notes                                                              |
| ------- | --------- | -------------------------------- | ------------------------------------------------------------------ |
| `+0x00` | u32       | character_id                     | Repeats the group key                                              |
| `+0x04` | u32       | item_id                          | Item key, LOC type `0`; the top byte is `0` in every entry         |
| `+0x08` | u64       | condition_length                 | `0` in every entry on client 3474: the count of the `condition` string of Layout 1, with no text after it |
| `+0x10` | i32       | max_price_rate                   | `0` in every entry on client 3474, as is every field up to `trade_group_type` |
| `+0x14` | i32       | event_max_price_rate             |                                                                    |
| `+0x18` | i32       | min_price_rate                   |                                                                    |
| `+0x1C` | i32       | steady_price_rate                |                                                                    |
| `+0x20` | i32       | vary_amount_rate_per_sell_or_buy |                                                                    |
| `+0x24` | i32       | vary_amount_rate_per_tick        |                                                                    |
| `+0x28` | i32       | event_price_rate_per_tick        |                                                                    |
| `+0x2C` | i32       | price_maintain_tick              |                                                                    |
| `+0x30` | i64       | steady_price_tick_count          |                                                                    |
| `+0x38` | u8        | trade_group_type                 | `1`, `2`, `3` or `99`, see [Trade Group Types](#trade-group-types) |
| `+0x39` | u8        | is_sell_to_npc                   | `1` in every entry (`test_every_entry_is_sold_to_the_npc`)         |
| `+0x3A` | i64       | min_price                        | `0` in every entry on client 3474, as is every field up to `territory_supply_no` |
| `+0x42` | i64       | max_price                        |                                                                    |
| `+0x4A` | i64       | buyable_stock_amount_per_tick    |                                                                    |
| `+0x52` | i32       | intimacy_variation               |                                                                    |
| `+0x56` | u8        | is_individual                    |                                                                    |
| `+0x57` | i16       | exploration_point                |                                                                    |
| `+0x59` | i32       | get_exp_rate                     |                                                                    |
| `+0x5D` | i64       | min_stock_amount                 |                                                                    |
| `+0x65` | i64       | max_stock_amount                 |                                                                    |
| `+0x6D` | u16       | territory_supply_no              | `0` or a three-digit code, see Open Questions                      |
| `+0x6F` | bytes[15] | unknown_6d                       | All `0` on client 3474; Layout 1 has 11 bytes here, see [Field Names](#field-names) |
| `+0x7E` | u8        | trade_type                       | The item's `trade_type` in [`itemenchant.dbss`](itemenchant_dbss.md), `0` when it has none (`test_trade_type_is_the_item_trade_type`) |
| `+0x7F` | u8        | commerce_type                    | Trade category, see [Commerce Types](#commerce-types)              |
| `+0x80` | u8        | price_type                       | The item's price type; `0` in every entry on client 3474           |

### `itemtradegrouptonpcoffset.dbss`

The bare index layout of `petexpoffset.dbss` with a u32 key, read by
`parse_bare_offset_rows()` in `_common/pabr_offset.py`.

| Offset  | Type             | Field | Notes                                       |
| ------- | ---------------- | ----- | ------------------------------------------- |
| `+0x00` | u32              | count | Equals the `itemtradegrouptonpc.dbss` count |
| `+0x04` | Index Row[count] | rows  | See Index Row; no trailer                   |

### Index Row (12 bytes)

| Offset  | Type | Field        | Notes                                               |
| ------- | ---- | ------------ | --------------------------------------------------- |
| `+0x00` | u32  | character_id | Group key                                           |
| `+0x04` | u32  | offset       | Start of the group header in the data file          |
| `+0x08` | u32  | size         | Whole group: `8 + 129 * item_count`                 |

The index rows are in neither key nor file order; each points at its own
group (`test_every_offset_row_points_at_its_group`).

## Layout 2

`character_id` is a u16 in the group, the item entry and the index row, and the
index `size` is `6 + 127 * item_count`.

### Group (variable: 6 bytes + item entries)

| Offset  | Type                   | Field        | Notes                                  |
| ------- | ---------------------- | ------------ | -------------------------------------- |
| `+0x00` | u16                    | character_id | |
| `+0x02` | u32                    | item_count | |
| `+0x06` | Item Entry[item_count] | entries | |

### Item Entry (127 bytes)

| Offset  | Type      | Field                            | Notes                                                              |
| ------- | --------- | -------------------------------- | ------------------------------------------------------------------ |
| `+0x00` | u16       | character_id | |
| `+0x02` | u32       | item_id | |
| `+0x06` | u64       | condition_length | |
| `+0x0E` | i32       | max_price_rate | |
| `+0x12` | i32       | event_max_price_rate | |
| `+0x16` | i32       | min_price_rate | |
| `+0x1A` | i32       | steady_price_rate | |
| `+0x1E` | i32       | vary_amount_rate_per_sell_or_buy | |
| `+0x22` | i32       | vary_amount_rate_per_tick | |
| `+0x26` | i32       | event_price_rate_per_tick | |
| `+0x2A` | i32       | price_maintain_tick | |
| `+0x2E` | i64       | steady_price_tick_count | |
| `+0x36` | u8        | trade_group_type | |
| `+0x37` | u8        | is_sell_to_npc | |
| `+0x38` | i64       | min_price | |
| `+0x40` | i64       | max_price | |
| `+0x48` | i64       | buyable_stock_amount_per_tick | |
| `+0x50` | i32       | intimacy_variation | |
| `+0x54` | u8        | is_individual | |
| `+0x55` | i16       | exploration_point | |
| `+0x57` | i32       | get_exp_rate | |
| `+0x5B` | i64       | min_stock_amount | |
| `+0x63` | i64       | max_stock_amount | |
| `+0x6B` | u16       | territory_supply_no | |
| `+0x6D` | bytes[15] | unknown_6d | |
| `+0x7C` | u8        | trade_type | |
| `+0x7D` | u8        | commerce_type | |
| `+0x7E` | u8        | price_type | |

### Index Row (10 bytes)

| Offset  | Type | Field        | Notes                                               |
| ------- | ---- | ------------ | --------------------------------------------------- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Layout 1

Client 1784 item entries hold a `condition` string at `+0x06`, and the 11
bytes after `territory_supply_no` are 15 bytes on client 3473. On client
1784, 33 entries in 11 groups hold a condition such as
`!checkTerritory(229)`; the other 1,107 hold an empty one, the 8 zero bytes of
`condition_length` in Layout 2. Only the Item Entry differs from Layout 2.

### Item Entry (variable: 123 bytes + condition text)

| Offset           | Type  | Field                            | Notes                                                        |
| ---------------- | ----- | -------------------------------- | ------------------------------------------------------------ |
| `+0x00`          | u16   | character_id                     |                                                              |
| `+0x02`          | u32   | item_id                          |                                                              |
| `+0x06`          | str16 | condition                        | Empty, or `!checkTerritory(N)` with a territory key          |
| `condition+0x00` | i32   | max_price_rate                   | `0` in every entry on client 1784, as is every field up to `trade_group_type` |
| `condition+0x04` | i32   | event_max_price_rate             |                                                              |
| `condition+0x08` | i32   | min_price_rate                   |                                                              |
| `condition+0x0C` | i32   | steady_price_rate                |                                                              |
| `condition+0x10` | i32   | vary_amount_rate_per_sell_or_buy |                                                              |
| `condition+0x14` | i32   | vary_amount_rate_per_tick        |                                                              |
| `condition+0x18` | i32   | event_price_rate_per_tick        |                                                              |
| `condition+0x1C` | i32   | price_maintain_tick              |                                                              |
| `condition+0x20` | i64   | steady_price_tick_count          |                                                              |
| `condition+0x28` | u8    | trade_group_type                 |                                                              |
| `condition+0x29` | u8    | is_sell_to_npc                   | `1` in every entry                                           |
| `condition+0x2A` | i64   | min_price                        | `0` in every entry on client 1784, as is every field up to `territory_supply_no` |
| `condition+0x32` | i64   | max_price                        |                                                              |
| `condition+0x3A` | i64   | buyable_stock_amount_per_tick    |                                                              |
| `condition+0x42` | i32   | intimacy_variation               |                                                              |
| `condition+0x46` | u8    | is_individual                    |                                                              |
| `condition+0x47` | i16   | exploration_point                |                                                              |
| `condition+0x49` | i32   | get_exp_rate                     |                                                              |
| `condition+0x4D` | i64   | min_stock_amount                 |                                                              |
| `condition+0x55` | i64   | max_stock_amount                 |                                                              |
| `condition+0x5D` | u16   | territory_supply_no              |                                                              |
| `condition+0x5F` | u16   | territory_trade_no               | `0` in every entry on client 1784, as is every field up to `trade_type` |
| `condition+0x61` | i32   | get_selling_trade_exp_rate       |                                                              |
| `condition+0x65` | i32   | event_price_rate_per_sell        |                                                              |
| `condition+0x69` | u8    | is_for_magnate                   |                                                              |
| `condition+0x6A` | u8    | trade_type                       |                                                              |
| `condition+0x6B` | u8    | commerce_type                    |                                                              |
| `condition+0x6C` | u8    | price_type                       | `0` in every entry on client 1784                            |

## Field Names

The decompiled version 1784 server code reads the client file
into `ItemTradeGroupStaticStatus` rows of 184 bytes:
`ItemTradeGroupToNpcStaticStatusManager::readFromBinarybyDynamic()` calls the
group reader, which reads each entry with the row reader. The row reader copies
the fields above in file order into members `+0x00` to `+0xb7`. The 2016
client's debug symbols (`BlackDesert64.pdb`) list the same members in the same
order as `gc::ItemTradeGroupValue` up to `_eventPriceRatePerSell`; that struct
also holds an item pointer and the parsed condition list. The sheet loader fills
the members from the `SellingToNpc_Table` sheet, or from `BuyingFromNpc_Table`
when its flag argument is set:

| Field                              | Member  | 2016 member                    | Sheet column                 |
| ---------------------------------- | ------- | ------------------------------ | ---------------------------- |
| `character_id`                     | `+0x00` | `_npcKey`                      | `NPCKey`                     |
| `item_id`                          | `+0x04` | `_itemKey`                     | `ItemKey`                    |
| `condition`                        | `+0x08` | `_conditionString`             | `Condition`                  |
| `max_price_rate`                   | `+0x40` | `_maxPriceRate`                | `MaxPriceRate`               |
| `event_max_price_rate`             | `+0x44` | `_eventMaxPriceRate`           | `EvnetMaxPriceRate`          |
| `min_price_rate`                   | `+0x48` | `_minPriceRate`                | `MinPriceRate`               |
| `steady_price_rate`                | `+0x4c` | `_steadyPriceRate`             | `SteadyPriceRate`            |
| `vary_amount_rate_per_sell_or_buy` | `+0x50` | `_varyAmountRatePerSellOrBuy`  | `varyAmountRatePerSellOrBuy` |
| `vary_amount_rate_per_tick`        | `+0x54` | `_varyAmountRatePerTick`       | `varyAmountRatePerTick`      |
| `event_price_rate_per_tick`        | `+0x58` | `_eventvaryAmountRatePerTick`  | `EvnetPriceRatePerTick`      |
| `price_maintain_tick`              | `+0x5c` | `_priceMaintainTick`           | `PriceMaintainTick`          |
| `steady_price_tick_count`          | `+0x60` | `_steadyPriceTickCount`        | `SteadyPriceTickCount`       |
| `trade_group_type`                 | `+0x68` | `_tradeGroupType`              | `TradeGroupType`             |
| `is_sell_to_npc`                   | `+0x69` | `_isSellToNpc`                 | none                         |
| `min_price`                        | `+0x70` | `_minPrice`                    | none                         |
| `max_price`                        | `+0x78` | `_maxPrice`                    | none                         |
| `buyable_stock_amount_per_tick`    | `+0x80` | `_buyableStockAmountPerTick`   | `BuyableStockAmountPerTick`  |
| `intimacy_variation`               | `+0x88` | `_intimacyVariation`           | `IntimacyVariation`          |
| `is_individual`                    | `+0x8c` | `_isIndividual`                | none                         |
| `exploration_point`                | `+0x8e` | `_explorationPoint`            | `ExplorationPoint`           |
| `get_exp_rate`                     | `+0x90` | `_getExpRate`                  | `GetExpRate`                 |
| `min_stock_amount`                 | `+0x98` | `_minStockAmount`              | `MinStockAmount`             |
| `max_stock_amount`                 | `+0xa0` | `_maxStockAmount`              | `MaxStockAmount`             |
| `territory_supply_no`              | `+0xa8` | `_territorySupplyNo`           | `TerritorySupply_No`         |
| `territory_trade_no`               | `+0xaa` | `_territoryTradeNo`            | `TerritoryTrade_No`          |
| `get_selling_trade_exp_rate`       | `+0xac` | `_getSellingTradeExpRate`      | `GetSellingTradeExpRate`     |
| `event_price_rate_per_sell`        | `+0xb0` | `_eventPriceRatePerSell`       | `EventPriceRatePerSell`      |
| `is_for_magnate`                   | `+0xb4` | none                           | `IsForMagnate`               |
| `trade_type`                       | `+0xb5` | none                           | `Item_Table` `TradeType`     |
| `commerce_type`                    | `+0xb6` | none                           | `Item_Table` `CommerceType`  |
| `price_type`                       | `+0xb7` | none                           | `Item_Table` `PriceType`     |

The members without a sheet column are set in code:

- For `SellingToNpc_Table` the loader writes `1` to `is_sell_to_npc` after
  the last column. For both sheets it sets `is_individual` when
  `BuyableStockAmountPerTick` is above `0`.
- The loader reads `BuyableStockAmountPerTick`, `IntimacyVariation`,
  `TerritoryTrade_No` and `IsForMagnate` only from `BuyingFromNpc_Table`, and
  `EvnetMaxPriceRate`, `EventPriceRatePerSell`, `EvnetPriceRatePerTick`,
  `ExplorationPoint`, `GetExpRate`, `MinStockAmount`, `MaxStockAmount`,
  `TerritorySupply_No`, `GetSellingTradeExpRate` and `TradeGroupType` only from
  `SellingToNpc_Table`.
- After reading the file, the reader calls a function that sets `min_price` and
  `max_price` from `MinPriceRate` and `MaxPriceRate` times the item's
  `OriginalPrice`, and copies three item members into `+0xb5` to `+0xb7`. The
  `Item_Table` loader writes `TradeType` to the item's `+0x40c`, `PriceType` to
  `+0x415` and `CommerceType` to `+0x419`. The loader does not read the
  `commerceType` column of `SellingToNpc_Table`.

The names that rest on values:

- `condition`, `trade_group_type` and `territory_supply_no` equal the
  `Condition`, `TradeGroupType` and `TerritorySupply_No` columns of the
  `SellingToNpc_Table` sheet of the version 1784 server datasheets on all
  1,140 entries of the official client 1784 file, joined on `NPCKey` and
  `ItemKey`.
- `trade_type` and `commerce_type` equal `TradeType` and `CommerceType` of
  the entry's item in the server's `Item_Table` on all 1,140 entries. On
  client 3474, `trade_type` equals the item's `trade_type` in
  `itemenchant.dbss` on all 1,626 entries.
- `is_sell_to_npc` is `1` in every entry of this file on clients 1784 and
  3474. The same byte is `0` in every entry of the client 1784
  `itemtradegroupfromnpc.dbss`, the table the `BuyingFromNpc_Table` side
  fills.
- On client 3474, the 142 items that carry a `territory_supply_no` on both
  clients carry the same code as on client 1784.

The other fields are `0` in every entry of both clients, so their names rest
on the member order and widths of the row reader alone. Their columns in the
developer sheet (`datasheet_tradedatatable.xlsm`) are server-only (`%`), or
belong to `BuyingFromNpc_Table` only, or the member has no column. The
client 1784 [`itemtradegroupfromnpc.dbss`](itemtradegroupfromnpc_dbss.md#field-names),
read by the same row reader, fills `territory_trade_no` and `is_for_magnate`
from `BuyingFromNpc_Table` and matches both columns on all 451 entries, which
places the Layout 1 members after `territory_supply_no` by value. In Layout
2, every field up to `territory_supply_no` sits where Layout 1 has it after
an empty `condition`, and the last three bytes keep their order; the names of
the zero fields there rest on that order. Layout 2 has 4 more bytes in
`unknown_6d`, so where `territory_trade_no`, `get_selling_trade_exp_rate`,
`event_price_rate_per_sell` and `is_for_magnate` sit in it is open. The sheets of
about client 2052 have three columns that client 1784 lacks,
`AcceptBonusPointByTradeLevel`, `TradeRegionGroupType` and `ContentsGroupKey`, but
the bytes are `0` on every entry, so none of them can be placed.

## Commerce Types

`panel_tooltip_item.luac` defines `enCommerceType` and names each value with a
`RESOURCE` sheet key of `stringtable.bss`; the item tooltip adds that name
after `Trade Item`, and the trade market tabs use the same keys. Every
`commerce_type` on client 3464 is `1` to `9`.

| Value | Enum name            | Key                                           | English          |
| ----- | -------------------- | --------------------------------------------- | ---------------- |
| 1     | Luxury_Miscellaneous | `TRADEMARKET_GRAPH_BTN_MISCELL`               | General Goods    |
| 2     | Luxury               | `TRADEMARKET_GRAPH_BTN_LUXURY`                | Luxury           |
| 3     | Grocery              | `TRADEMARKET_GRAPH_BTN_GROCERY`               | Food             |
| 4     | Medicine             | `TRADEMARKET_GRAPH_BTN_MEDICINE`              | Medicine         |
| 5     | MilitarySupplies     | `PANEL_TRADEMARKET_GRAPH_BTN_MILITARYSUPPLIES` | Military Supply  |
| 6     | ObjectSaint          | `TRADEMARKET_GRAPH_BTN_OBJECT`                | Relic            |
| 7     | Cloth                | `PANEL_TRADEMARKET_GRAPH_BTN_CLOTH`           | Clothes          |
| 8     | SeaFood              | `TRADEMARKET_GRAPH_BTN_SEAFOOD`               | Seafood          |
| 9     | RawMaterial          | `PANEL_TRADEMARKET_GRAPH_BTN_RAWMATERIAL`     | Raw Material     |

`10` is `enCommerceType_Max`. The handler stores the key hashes in
`commerce_types.py`, and `test_commerce_type_hashes_match_stringtable` checks
them against `stringtable.bss`.

## Trade Group Types

`trade_group_type` is the code that
[`itemtradeetc.bss`](../bss/itemtradeetc_bss.md) pairs for the desert trade buff:
the trade sell list (`panel_dialog_trade_mybasket_all_1.luac`) passes the
trade item's `getTradeGroupType()` and the trade NPC's to
`ToClient_TradeGroupFromToAddPercent` and `ToClient_TradeGroupFromToDistance`,
and `itemtradeetc.bss` holds pairs of exactly these four codes. The client
does not name the codes. On client 3464:

| Code | Entries (client 3464)                                                                    |
| ---- | ---------------------------------------------------------------------------------------- |
| 1    | 122 of the 125 one-item groups; 233 Fish Dad entries, the regional goods 55101 to 55402  |
| 2    | The groups of 45011 Yis Kunjamin and 45012 Burita Allon, the Valencia City trade managers |
| 3    | The group of 45209 Shuriar, the Ibellab Oasis trade manager                              |
| 99   | The other 1,268 Fish Dad entries, such as 55001 Ancient Gold Coin and 8201 Mudskipper    |

Valencia City and Ibellab Oasis are the two places the client's text gives
the desert trade bonus (see the `itemtradeetc.bss` notes).

The labels the tables show with each code (`1 Other Regions`,
`2 Valencia City`, `3 Ibellab Oasis`, `99 Shared Goods`) are our wording, not
the game's: the client has no name for any code. The place names use the
client's words for the two places; `Other Regions` and `Shared Goods` are
ours. The labels live in `_common/lang/` (`tradeGroups`).

## Notes

- On client 3464 the 125 one-item groups hold items from 810442 to 810559,
  and every one of their LOC descriptions ends `This item is currently
  unavailable.` Their names read as variants of the old regional goods in
  the Fish Dad group: 40010 Bahar has 810442 Fragrant Grape Wine, which
  shows the icon of 55102 Velian Wine. Some groups share an item: 810533
  Gem-Laden Dagger sits under 47747 Isobelle Encarotia, 47651 Roig Mills,
  62137 Kario and 45306 Sophia.
- The 40075 Fish Dad group on client 3464, by `commerce_type`: 159 General
  Goods, 75 Luxury, 664 Food, 89 Medicine, 22 Military Supply, 15 Relic, 25
  Clothes, 309 Seafood, 143 Raw Material. It holds 1,481 distinct items: the
  20 items 810560 to 810579 (`Packaged Dried Leaffish` to `Packaged Dried
  Redfin Anthias`) appear twice, byte for byte.
- Its items include 55001 Ancient Gold Coin, whose description reads
  `Trade Managers would buy this for a high price.`, fish such as 8201
  Mudskipper, the Imperial cooking and alchemy boxes (9801 to 9871) and the
  six `[Guild]` trade crates (9921 to 9925 and 9943).
- `trade_type` is `0` on every one-item group. On the Fish Dad group (client
  3464) it is `3` on the 54 Imperial cooking and alchemy boxes, `4` on 108
  fish such as 8202 Tuna and `5` on the six `[Guild]` trade crates; the
  [`itemenchant.dbss`](itemenchant_dbss.md) notes list what each value means.
- `itemtradegroupfromnpc.dbss` and its offset table are empty on client
  3473 and hold groups of this file's Layout 1 shape on client 1784 (see
  [itemtradegroupfromnpc](itemtradegroupfromnpc_dbss.md)).
- The parser reads both layouts. Nothing in the file names its layout, so
  it keeps the first one, in client order, whose groups end at the last
  byte. `condition`, `territory_trade_no` and `is_for_magnate` are None on
  Layout 2, which does not store them. `itemtradegroupfromnpc.dbss` reads its
  entries with the same Layout 1 reader (`read_layout_1_entry()`).

## Open Questions

### What the territory_supply_no Code Means

The server names the field `TerritorySupply_No` (see
[Field Names](#field-names)). It is a decimal code: `0`, or hundreds `0` to
`7` with the last two digits `11` to `15` (`11`, `111`, `213`, `515`,
`714`). An NPC group and the Fish Dad goods of the same town share a code:
40010 Bahar (Velia) and Velian Smoked Chicken, Velian Wine and Velian Plank
carry `111`; 41090 Larc and the Fogan and Glish goods carry `213`. On client
3464, 70 of the 125 one-item groups carry a code (19 of them `515`) and 142
of the 1,501 Fish Dad entries. The server's `CharacterFunction_Table` names
the NPCs with a `TerritorySupplyName` "황실 납품" (Imperial Delivery) and gives
each a `TerritoryKeyForTerritorySupply` of `0` to `8`. Which territory or
delivery the hundreds digit and the last two digits select is open.

### Why Fish Dad Holds the Shared List

40075 Fish Dad has no `characterfunction.dbss` or `npcsimply.bss` record (see
the `itemtrade.dbss` notes), yet its group holds the trash loot, fish and
crates trade managers take. Whether the client applies this group to every
trade NPC is open.
