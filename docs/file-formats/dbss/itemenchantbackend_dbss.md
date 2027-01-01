# `itemenchantbackend.dbss` Format

## Purpose

The back part of every [`itemenchant.dbss`](itemenchant_dbss.md) block: for
each (item, enchant level) the bytes from Message Tail `+0x2B` to the end of
the block. They hold the item fields the `itemenchant.dbss` header does not:
the market price limits, the crystal and gathering fields, the expiration
period, the window the item opens when used (`connect_ui`), the enhancement
difficulty, the use condition script, the Korean description, six counted
lists, the packed key and the crystal group. The front part, from the key to
`life_restrict_type`, is in
[`itemenchantbackendtest.dbss`](itemenchantbackendtest_dbss.md); that doc
has how the three files fit together. `itemenchantbackendoffset.dbss` indexes
the blocks with the keys of `itemenchantoffset.dbss`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes       | Records                                                                            | Row bytes                    |
| ------ | -------------- | ------------------------------- | ----------- | ---------------------------------------------------------------------------------- | ---------------------------- |
| 2      | 3561 and later | `itemenchantbackend.dbss`       | 128,858,422 | 171,466 Block, 1,044 Jewel Need Item, 114 Popup Result Item, 5,561 Character Entry | 321 to 4,485, 752 on average |
| 2      | 3561 and later | `itemenchantbackendoffset.dbss` | 2,057,168   | 171,429 Offset Row                                                                 | 12                           |
| 1      | 3412 to 3537   | `itemenchantbackend.dbss`       | 127,378,364 | 170,053 Block, 5,556 Character Entry, 114 Popup Result Item, 1,044 Jewel Need Item | 320 to 4,484, 749 on average |
| 1      | 3412 to 3537   | `itemenchantbackendoffset.dbss` | 2,040,656   | 170,053 Offset Row                                                                 | 12                           |

| Layout | File                            | Known                 | Unknown            |
| ------ | ------------------------------- | --------------------- | ------------------ |
| 2      | `itemenchantbackend.dbss`       | 125,767,858 B (97.6%) | 3,090,564 B (2.4%) |
| 2      | `itemenchantbackendoffset.dbss` | 2,057,168 B (100.0%)  | 0 B (0.0%)         |
| 1      | `itemenchantbackend.dbss`       | 124,313,234 B (97.6%) | 3,065,130 B (2.4%) |
| 1      | `itemenchantbackendoffset.dbss` | 2,040,656 B (100.0%)  | 0 B (0.0%)         |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `8ca9f42fd2b5`  |
| 3561   | Layout 2             | `8ca9f42fd2b5`  |
| 3537   | Layout 1             | `8ca9f42fd2b5`  |
| 3483   | Layout 1             | `8ca9f42fd2b5`  |
| 3482   | Layout 1             | `8ca9f42fd2b5`  |
| 3474   | Layout 1             | `8ca9f42fd2b5`  |
| 3473   | Layout 1             | `8ca9f42fd2b5`  |
| 3464   | Layout 1             | `8ca9f42fd2b5`  |
| 3458   | Layout 1             | `8ca9f42fd2b5`  |
| 3454   | Layout 1             | `8ca9f42fd2b5`  |
| 3444   | Layout 1             | `8ca9f42fd2b5`  |
| 3435   | Layout 1             | `8ca9f42fd2b5`  |
| 3426   | Layout 1             | `8ca9f42fd2b5`  |
| 3418   | Layout 1             | `8ca9f42fd2b5`  |
| 3412   | Layout 1             | `8ca9f42fd2b5`  |
| 3402   | No documented layout | `8ca9f42fd2b5`  |
| 3396   | No documented layout | `8ca9f42fd2b5`  |
| 3387   | No documented layout | `8ca9f42fd2b5`  |
| 3381   | No documented layout | `8ca9f42fd2b5`  |
| 3373   | No documented layout | `8ca9f42fd2b5`  |
| 3364   | No documented layout | `8ca9f42fd2b5`  |
| 3356   | No documented layout | `8ca9f42fd2b5`  |
| 3349   | No documented layout | `8ca9f42fd2b5`  |
| 3342   | No documented layout | `8ca9f42fd2b5`  |
| 3335   | No documented layout | `8ca9f42fd2b5`  |
| 3326   | No documented layout | `8ca9f42fd2b5`  |
| 3321   | No documented layout | `8ca9f42fd2b5`  |
| 3314   | No documented layout | `8ca9f42fd2b5`  |
| 3303   | No documented layout | `8ca9f42fd2b5`  |
| 3302   | No documented layout | `8ca9f42fd2b5`  |
| 3293   | No documented layout | `8ca9f42fd2b5`  |
| 3283   | No documented layout | `8ca9f42fd2b5`  |
| 3275   | No documented layout | `8ca9f42fd2b5`  |
| 3267   | No documented layout | `8ca9f42fd2b5`  |
| 3258   | No documented layout | `8ca9f42fd2b5`  |
| 3251   | No documented layout | `8ca9f42fd2b5`  |
| 3242   | No documented layout | `8ca9f42fd2b5`  |
| 3235   | No documented layout | `8ca9f42fd2b5`  |
| 3229   | No documented layout | `8ca9f42fd2b5`  |
| 3212   | No documented layout | `8ca9f42fd2b5`  |
| 3203   | No documented layout | `8ca9f42fd2b5`  |
| 3193   | No documented layout | `8ca9f42fd2b5`  |
| 3186   | No documented layout | `8ca9f42fd2b5`  |
| 3177   | No documented layout | `8ca9f42fd2b5`  |
| 3169   | No documented layout | `8ca9f42fd2b5`  |
| 3158   | No documented layout | `8ca9f42fd2b5`  |
| 3151   | No documented layout | `8ca9f42fd2b5`  |
| 3144   | No documented layout | `8ca9f42fd2b5`  |
| 3133   | No documented layout | `8ca9f42fd2b5`  |
| 3125   | No documented layout | `8ca9f42fd2b5`  |
| 3118   | No documented layout | `8ca9f42fd2b5`  |
| 3111   | No documented layout | `8ca9f42fd2b5`  |
| 3103   | No documented layout | `8ca9f42fd2b5`  |
| 3095   | No documented layout | `8ca9f42fd2b5`  |
| 3086   | No documented layout | `8ca9f42fd2b5`  |
| 3072   | No documented layout | `8ca9f42fd2b5`  |
| 3062   | No documented layout | `8ca9f42fd2b5`  |
| 3052   | No documented layout | `8ca9f42fd2b5`  |
| 3045   | No documented layout | `8ca9f42fd2b5`  |
| 3037   | No documented layout | `8ca9f42fd2b5`  |
| 3030   | No documented layout | `8ca9f42fd2b5`  |
| 3021   | No documented layout | `8ca9f42fd2b5`  |
| 3012   | No documented layout | `8ca9f42fd2b5`  |
| 3002   | No documented layout | `8ca9f42fd2b5`  |
| 2995   | No documented layout | `8ca9f42fd2b5`  |
| 2987   | No documented layout | `8ca9f42fd2b5`  |
| 2978   | No documented layout | `8ca9f42fd2b5`  |
| 2970   | No documented layout | `8ca9f42fd2b5`  |
| 2959   | No documented layout | `8ca9f42fd2b5`  |
| 2951   | No documented layout | `8ca9f42fd2b5`  |
| 2942   | No documented layout | `8ca9f42fd2b5`  |
| 2935   | No documented layout | `8ca9f42fd2b5`  |
| 2932   | No documented layout | `8ca9f42fd2b5`  |
| 2923   | No documented layout | `8ca9f42fd2b5`  |
| 2919   | No documented layout | `8ca9f42fd2b5`  |
| 2907   | No documented layout | `8ca9f42fd2b5`  |
| 2900   | No documented layout | `8ca9f42fd2b5`  |
| 2891   | No documented layout | `8ca9f42fd2b5`  |
| 2882   | No documented layout | `8ca9f42fd2b5`  |
| 2872   | No documented layout | `8ca9f42fd2b5`  |
| 2863   | No documented layout | `8ca9f42fd2b5`  |
| 2855   | No documented layout | `8ca9f42fd2b5`  |
| 2849   | No documented layout | `8ca9f42fd2b5`  |
| 2844   | No documented layout | `8ca9f42fd2b5`  |
| 2834   | No documented layout | `8ca9f42fd2b5`  |
| 2825   | No documented layout | `8ca9f42fd2b5`  |
| 2819   | No documented layout | `8ca9f42fd2b5`  |
| 2811   | No documented layout | `8ca9f42fd2b5`  |
| 2803   | No documented layout | `8ca9f42fd2b5`  |
| 2794   | No documented layout | `8ca9f42fd2b5`  |
| 2783   | No documented layout | `8ca9f42fd2b5`  |
| 2774   | No documented layout | `8ca9f42fd2b5`  |
| 2765   | No documented layout | `8ca9f42fd2b5`  |
| 2756   | No documented layout | `8ca9f42fd2b5`  |
| 2750   | No documented layout | `8ca9f42fd2b5`  |
| 2743   | No documented layout | `8ca9f42fd2b5`  |
| 2736   | No documented layout | `8ca9f42fd2b5`  |
| 2726   | No documented layout | `8ca9f42fd2b5`  |
| 2717   | No documented layout | `8ca9f42fd2b5`  |
| 2709   | No documented layout | `8ca9f42fd2b5`  |
| 2703   | No documented layout | `8ca9f42fd2b5`  |
| 2695   | No documented layout | `8ca9f42fd2b5`  |
| 2684   | No documented layout | `8ca9f42fd2b5`  |
| 2672   | No documented layout | `8ca9f42fd2b5`  |
| 2665   | No documented layout | `8ca9f42fd2b5`  |
| 2657   | No documented layout | `8ca9f42fd2b5`  |
| 2649   | No documented layout | `8ca9f42fd2b5`  |
| 2644   | No documented layout | `8ca9f42fd2b5`  |
| 2637   | No documented layout | `8ca9f42fd2b5`  |
| 2629   | No documented layout | `8ca9f42fd2b5`  |
| 2619   | No documented layout | `8ca9f42fd2b5`  |
| 2612   | No documented layout | `8ca9f42fd2b5`  |
| 2606   | No documented layout | `8ca9f42fd2b5`  |
| 2602   | No documented layout | `8ca9f42fd2b5`  |
| 2601   | No documented layout | `8ca9f42fd2b5`  |
| 2592   | No documented layout | `8ca9f42fd2b5`  |
| 2583   | No documented layout | `8ca9f42fd2b5`  |
| 2575   | No documented layout | `8ca9f42fd2b5`  |
| 2567   | No documented layout | `8ca9f42fd2b5`  |
| 2560   | No documented layout | `8ca9f42fd2b5`  |
| 2553   | No documented layout | `8ca9f42fd2b5`  |
| 2545   | No documented layout | `8ca9f42fd2b5`  |
| 2538   | No documented layout | `8ca9f42fd2b5`  |
| 2529   | No documented layout | `8ca9f42fd2b5`  |
| 2519   | No documented layout | `8ca9f42fd2b5`  |
| 2513   | No documented layout | `8ca9f42fd2b5`  |
| 2510   | No documented layout | `8ca9f42fd2b5`  |
| 2507   | No documented layout | `8ca9f42fd2b5`  |
| 2503   | No documented layout | `8ca9f42fd2b5`  |
| 2498   | No documented layout | `8ca9f42fd2b5`  |
| 2492   | No documented layout | `8ca9f42fd2b5`  |
| 2487   | No documented layout | `8ca9f42fd2b5`  |
| 2480   | No documented layout | `8ca9f42fd2b5`  |
| 2474   | No documented layout | `8ca9f42fd2b5`  |
| 2468   | No documented layout | `8ca9f42fd2b5`  |
| 2460   | No documented layout | `8ca9f42fd2b5`  |
| 2453   | No documented layout | `8ca9f42fd2b5`  |
| 2444   | No documented layout | `8ca9f42fd2b5`  |
| 2438   | No documented layout | `8ca9f42fd2b5`  |
| 2434   | No documented layout | `8ca9f42fd2b5`  |
| 2429   | No documented layout | `8ca9f42fd2b5`  |
| 2421   | No documented layout | `8ca9f42fd2b5`  |
| 2414   | No documented layout | `8ca9f42fd2b5`  |
| 2407   | No documented layout | `8ca9f42fd2b5`  |
| 2401   | No documented layout | `8ca9f42fd2b5`  |
| 2397   | No documented layout | `8ca9f42fd2b5`  |
| 2393   | No documented layout | `8ca9f42fd2b5`  |
| 2384   | No documented layout | `8ca9f42fd2b5`  |
| 2378   | No documented layout | `8ca9f42fd2b5`  |
| 2372   | No documented layout | `8ca9f42fd2b5`  |
| 2358   | No documented layout | `8ca9f42fd2b5`  |
| 2352   | No documented layout | `8ca9f42fd2b5`  |
| 2347   | No documented layout | `8ca9f42fd2b5`  |
| 2343   | No documented layout | `8ca9f42fd2b5`  |
| 2335   | No documented layout | `8ca9f42fd2b5`  |
| 2327   | No documented layout | `8ca9f42fd2b5`  |
| 2324   | No documented layout | `8ca9f42fd2b5`  |
| 2319   | No documented layout | `8ca9f42fd2b5`  |
| 2313   | No documented layout | `8ca9f42fd2b5`  |
| 2308   | No documented layout | `8ca9f42fd2b5`  |
| 2302   | No documented layout | `8ca9f42fd2b5`  |
| 2295   | No documented layout | `8ca9f42fd2b5`  |
| 2290   | No documented layout | `8ca9f42fd2b5`  |
| 2284   | No documented layout | `8ca9f42fd2b5`  |
| 2276   | No documented layout | `8ca9f42fd2b5`  |
| 2269   | No documented layout | `8ca9f42fd2b5`  |
| 2259   | No documented layout | `8ca9f42fd2b5`  |
| 2250   | No documented layout | `8ca9f42fd2b5`  |
| 2243   | No documented layout | `8ca9f42fd2b5`  |
| 2235   | No documented layout | `8ca9f42fd2b5`  |
| 2229   | No documented layout | `8ca9f42fd2b5`  |
| 2224   | No documented layout | `8ca9f42fd2b5`  |
| 2218   | No documented layout | `8ca9f42fd2b5`  |
| 2215   | No documented layout | `8ca9f42fd2b5`  |
| 2207   | No documented layout | `8ca9f42fd2b5`  |
| 2203   | No documented layout | `8ca9f42fd2b5`  |
| 2196   | No documented layout | `8ca9f42fd2b5`  |
| 2192   | No documented layout | `8ca9f42fd2b5`  |
| 2189   | No documented layout | `8ca9f42fd2b5`  |
| 2183   | No documented layout | `8ca9f42fd2b5`  |
| 2179   | No documented layout | `8ca9f42fd2b5`  |
| 2171   | No documented layout | `8ca9f42fd2b5`  |
| 2163   | No documented layout | `8ca9f42fd2b5`  |
| 2156   | No documented layout | `8ca9f42fd2b5`  |
| 2151   | No documented layout | `8ca9f42fd2b5`  |
| 2147   | No documented layout | `8ca9f42fd2b5`  |
| 2142   | No documented layout | `8ca9f42fd2b5`  |
| 2138   | No documented layout | `8ca9f42fd2b5`  |
| 2134   | No documented layout | `8ca9f42fd2b5`  |
| 2130   | No documented layout | `8ca9f42fd2b5`  |
| 2122   | No documented layout | `8ca9f42fd2b5`  |
| 2107   | No documented layout | `8ca9f42fd2b5`  |
| 2098   | No documented layout | `8ca9f42fd2b5`  |
| 2089   | No documented layout | `8ca9f42fd2b5`  |
| 2081   | No documented layout | `8ca9f42fd2b5`  |
| 2073   | No documented layout | `8ca9f42fd2b5`  |
| 2067   | No documented layout | `8ca9f42fd2b5`  |
| 2063   | No documented layout | `8ca9f42fd2b5`  |
| 2059   | No documented layout | `8ca9f42fd2b5`  |
| 2052   | No documented layout | `8ca9f42fd2b5`  |
| 2044   | No documented layout | `8ca9f42fd2b5`  |
| 2039   | No documented layout | `8ca9f42fd2b5`  |
| 2032   | No documented layout | `8ca9f42fd2b5`  |
| 2025   | No documented layout | `8ca9f42fd2b5`  |
| 2011   | No documented layout | `8ca9f42fd2b5`  |
| 2005   | No documented layout | `8ca9f42fd2b5`  |
| 2000   | No documented layout | `8ca9f42fd2b5`  |
| 1996   | No documented layout | `8ca9f42fd2b5`  |
| 1991   | No documented layout | `8ca9f42fd2b5`  |
| 1985   | No documented layout | `8ca9f42fd2b5`  |
| 1980   | No documented layout | `8ca9f42fd2b5`  |
| 1969   | No documented layout | `8ca9f42fd2b5`  |
| 1964   | No documented layout | `8ca9f42fd2b5`  |
| 1958   | No file              | `8ca9f42fd2b5`  |
| 1950   | No file              | `8ca9f42fd2b5`  |
| 1945   | No file              | `8ca9f42fd2b5`  |
| 1937   | No file              | `8ca9f42fd2b5`  |
| 1933   | No file              | `8ca9f42fd2b5`  |
| 1927   | No file              | `8ca9f42fd2b5`  |
| 1921   | No file              | `8ca9f42fd2b5`  |
| 1914   | No file              | `8ca9f42fd2b5`  |
| 1908   | No file              | `8ca9f42fd2b5`  |
| 1897   | No file              | `8ca9f42fd2b5`  |
| 1892   | No file              | `8ca9f42fd2b5`  |
| 1886   | No file              | `8ca9f42fd2b5`  |
| 1881   | No file              | `8ca9f42fd2b5`  |
| 1871   | No file              | `8ca9f42fd2b5`  |
| 1866   | No file              | `8ca9f42fd2b5`  |
| 1862   | No file              | `8ca9f42fd2b5`  |
| 1854   | No file              | `8ca9f42fd2b5`  |
| 1846   | No file              | `8ca9f42fd2b5`  |
| 1838   | No file              | `8ca9f42fd2b5`  |
| 1832   | No file              | `8ca9f42fd2b5`  |
| 1826   | No file              | `8ca9f42fd2b5`  |
| 1822   | No file              | `8ca9f42fd2b5`  |
| 1818   | No file              | `8ca9f42fd2b5`  |
| 1804   | No file              | `8ca9f42fd2b5`  |
| 1794   | No file              | `8ca9f42fd2b5`  |
| 1790   | No file              | `8ca9f42fd2b5`  |
| 1784   | No file              | `8ca9f42fd2b5`  |
| 1774   | No file              | `8ca9f42fd2b5`  |
| 1771   | No file              | `8ca9f42fd2b5`  |
| 1762   | No file              | `8ca9f42fd2b5`  |
| 1759   | No file              | `8ca9f42fd2b5`  |
| 1754   | No file              | `8ca9f42fd2b5`  |
| 1749   | No file              | `8ca9f42fd2b5`  |
| 1743   | No file              | `8ca9f42fd2b5`  |
| 1737   | No file              | `8ca9f42fd2b5`  |
| 1731   | No file              | `8ca9f42fd2b5`  |
| 1725   | No file              | `8ca9f42fd2b5`  |
| 1717   | No file              | `8ca9f42fd2b5`  |
| 1710   | No file              | `8ca9f42fd2b5`  |
| 1704   | No file              | `8ca9f42fd2b5`  |
| 1698   | No file              | `8ca9f42fd2b5`  |
| 1690   | No file              | `8ca9f42fd2b5`  |
| 1685   | No file              | `8ca9f42fd2b5`  |
| 1680   | No file              | `8ca9f42fd2b5`  |
| 1674   | No file              | `8ca9f42fd2b5`  |
| 1668   | No file              | `8ca9f42fd2b5`  |
| 1659   | No file              | `8ca9f42fd2b5`  |
| 1649   | No file              | `8ca9f42fd2b5`  |
| 1642   | No file              | `8ca9f42fd2b5`  |
| 1636   | No file              | `8ca9f42fd2b5`  |
| 1628   | No file              | `8ca9f42fd2b5`  |
| 1622   | No file              | `8ca9f42fd2b5`  |
| 1614   | No file              | `8ca9f42fd2b5`  |
| 1608   | No file              | `8ca9f42fd2b5`  |
| 1602   | No file              | `8ca9f42fd2b5`  |
| 1598   | No file              | `8ca9f42fd2b5`  |
| 1594   | No file              | `8ca9f42fd2b5`  |
| 1590   | No file              | `8ca9f42fd2b5`  |
| 1587   | No file              | `8ca9f42fd2b5`  |
| 1584   | No file              | `8ca9f42fd2b5`  |
| 1579   | No file              | `8ca9f42fd2b5`  |
| 1572   | No file              | `8ca9f42fd2b5`  |
| 1565   | No file              | `8ca9f42fd2b5`  |
| 1559   | No file              | `8ca9f42fd2b5`  |
| 1554   | No file              | `8ca9f42fd2b5`  |
| 1547   | No file              | `8ca9f42fd2b5`  |
| 1537   | No file              | `8ca9f42fd2b5`  |
| 1529   | No file              | `8ca9f42fd2b5`  |
| 1524   | No file              | `8ca9f42fd2b5`  |
| 1519   | No file              | `8ca9f42fd2b5`  |
| 1509   | No file              | `8ca9f42fd2b5`  |
| 1506   | No file              | `8ca9f42fd2b5`  |
| 1504   | No file              | `8ca9f42fd2b5`  |
| 1500   | No file              | `8ca9f42fd2b5`  |
| 1493   | No file              | `8ca9f42fd2b5`  |
| 1489   | No file              | `8ca9f42fd2b5`  |
| 1485   | No file              | `8ca9f42fd2b5`  |
| 1481   | No file              | `8ca9f42fd2b5`  |
| 1474   | No file              | `8ca9f42fd2b5`  |
| 1466   | No file              | `8ca9f42fd2b5`  |
| 1462   | No file              | `8ca9f42fd2b5`  |
| 1459   | No file              | `8ca9f42fd2b5`  |
| 1453   | No file              | `8ca9f42fd2b5`  |
| 1450   | No file              | `8ca9f42fd2b5`  |
| 1445   | No file              | `8ca9f42fd2b5`  |
| 1439   | No file              | `8ca9f42fd2b5`  |
| 1433   | No file              | `8ca9f42fd2b5`  |
| 1430   | No file              | `8ca9f42fd2b5`  |
| 1426   | No file              | `8ca9f42fd2b5`  |
| 1421   | No file              | `8ca9f42fd2b5`  |
| 1417   | No file              | `8ca9f42fd2b5`  |
| 1416   | No file              | `8ca9f42fd2b5`  |
| 1409   | No file              | `8ca9f42fd2b5`  |
| 1405   | No file              | `8ca9f42fd2b5`  |
| 1401   | No file              | `8ca9f42fd2b5`  |
| 1396   | No file              | `8ca9f42fd2b5`  |
| 1391   | No file              | `8ca9f42fd2b5`  |
| 1390   | No file              | `8ca9f42fd2b5`  |
| 1386   | No file              | `8ca9f42fd2b5`  |
| 1381   | No file              | `8ca9f42fd2b5`  |
| 1379   | No file              | `8ca9f42fd2b5`  |
| 1372   | No file              | `8ca9f42fd2b5`  |
| 1366   | No file              | `8ca9f42fd2b5`  |
| 1364   | No file              | `8ca9f42fd2b5`  |
| 1363   | No file              | `8ca9f42fd2b5`  |
| 1360   | No file              | `8ca9f42fd2b5`  |
| 1358   | No file              | `8ca9f42fd2b5`  |
| 1355   | No file              | `8ca9f42fd2b5`  |
| 1351   | No file              | `8ca9f42fd2b5`  |
| 1348   | No file              | `8ca9f42fd2b5`  |
| 1346   | No file              | `8ca9f42fd2b5`  |
| 1341   | No file              | `8ca9f42fd2b5`  |
| 1340   | No file              | `8ca9f42fd2b5`  |
| 1338   | No file              | `8ca9f42fd2b5`  |
| 1335   | No file              | `8ca9f42fd2b5`  |
| 1333   | No file              | `8ca9f42fd2b5`  |
| 1329   | No file              | `8ca9f42fd2b5`  |
| 1327   | No file              | `8ca9f42fd2b5`  |
| 1324   | No file              | `8ca9f42fd2b5`  |
| 1321   | No file              | `8ca9f42fd2b5`  |
| 1319   | No file              | `8ca9f42fd2b5`  |
| 1318   | No file              | `8ca9f42fd2b5`  |
| 1316   | No file              | `8ca9f42fd2b5`  |
| 1313   | No file              | `8ca9f42fd2b5`  |
| 1311   | No file              | `8ca9f42fd2b5`  |
| 1309   | No file              | `8ca9f42fd2b5`  |
| 1304   | No file              | `8ca9f42fd2b5`  |
| 1292   | No file              | `8ca9f42fd2b5`  |
| 1286   | No file              | `8ca9f42fd2b5`  |
| 1280   | No file              | `8ca9f42fd2b5`  |
| 1276   | No file              | `8ca9f42fd2b5`  |
| 1267   | No file              | `8ca9f42fd2b5`  |
| 1261   | No file              | `8ca9f42fd2b5`  |
| 1256   | No file              | `8ca9f42fd2b5`  |
| 1250   | No file              | `8ca9f42fd2b5`  |
| 1246   | No file              | `8ca9f42fd2b5`  |
| 1239   | No file              | `8ca9f42fd2b5`  |
| 1230   | No file              | `8ca9f42fd2b5`  |
| 1226   | No file              | `8ca9f42fd2b5`  |
| 1220   | No file              | `8ca9f42fd2b5`  |
| 1217   | No file              | `8ca9f42fd2b5`  |
| 1211   | No file              | `8ca9f42fd2b5`  |
| 1210   | No file              | `8ca9f42fd2b5`  |
| 1208   | No file              | `8ca9f42fd2b5`  |
| 1203   | No file              | `8ca9f42fd2b5`  |
| 1197   | No file              | `8ca9f42fd2b5`  |
| 1194   | No file              | `8ca9f42fd2b5`  |
| 1192   | No file              | `8ca9f42fd2b5`  |
| 1187   | No file              | `8ca9f42fd2b5`  |
| 1183   | No file              | `8ca9f42fd2b5`  |
| 1177   | No file              | `8ca9f42fd2b5`  |
| 1173   | No file              | `8ca9f42fd2b5`  |
| 1167   | No file              | `8ca9f42fd2b5`  |
| 1164   | No file              | `8ca9f42fd2b5`  |
| 1156   | No file              | `8ca9f42fd2b5`  |
| 1149   | No file              | `8ca9f42fd2b5`  |
| 1144   | No file              | `8ca9f42fd2b5`  |
| 1137   | No file              | `8ca9f42fd2b5`  |
| 1132   | No file              | `8ca9f42fd2b5`  |
| 1127   | No file              | `8ca9f42fd2b5`  |
| 1122   | No file              | `8ca9f42fd2b5`  |
| 1118   | No file              | `8ca9f42fd2b5`  |
| 1114   | No file              | `8ca9f42fd2b5`  |
| 1109   | No file              | `8ca9f42fd2b5`  |
| 1102   | No file              | `8ca9f42fd2b5`  |
| 1096   | No file              | `8ca9f42fd2b5`  |
| 1088   | No file              | `8ca9f42fd2b5`  |
| 1081   | No file              | `8ca9f42fd2b5`  |
| 1076   | No file              | `8ca9f42fd2b5`  |
| 1069   | No file              | `8ca9f42fd2b5`  |
| 1064   | No file              | `8ca9f42fd2b5`  |
| 1058   | No file              | `8ca9f42fd2b5`  |
| 1051   | No file              | `8ca9f42fd2b5`  |
| 1044   | No file              | `8ca9f42fd2b5`  |
| 1036   | No file              | `8ca9f42fd2b5`  |
| 1026   | No file              | `8ca9f42fd2b5`  |
| 1016   | No file              | `8ca9f42fd2b5`  |
| 1009   | No file              | `8ca9f42fd2b5`  |
| 1005   | No file              | `8ca9f42fd2b5`  |
| 1000   | No file              | `8ca9f42fd2b5`  |
| 998    | No file              | `8ca9f42fd2b5`  |
| 990    | No file              | `8ca9f42fd2b5`  |
| 979    | No file              | `8ca9f42fd2b5`  |
| 972    | No file              | `8ca9f42fd2b5`  |
| 963    | No file              | `8ca9f42fd2b5`  |
| 955    | No file              | `8ca9f42fd2b5`  |
| 946    | No file              | `8ca9f42fd2b5`  |
| 938    | No file              | `8ca9f42fd2b5`  |
| 927    | No file              | `8ca9f42fd2b5`  |
| 911    | No file              | `8ca9f42fd2b5`  |
| 904    | No file              | `8ca9f42fd2b5`  |
| 899    | No file              | `8ca9f42fd2b5`  |
| 894    | No file              | `8ca9f42fd2b5`  |
| 885    | No file              | `8ca9f42fd2b5`  |
| 879    | No file              | `8ca9f42fd2b5`  |
| 872    | No file              | `8ca9f42fd2b5`  |
| 864    | No file              | `8ca9f42fd2b5`  |
| 855    | No file              | `8ca9f42fd2b5`  |
| 853    | No file              | `8ca9f42fd2b5`  |
| 845    | No file              | `8ca9f42fd2b5`  |
| 837    | No file              | `8ca9f42fd2b5`  |
| 829    | No file              | `8ca9f42fd2b5`  |
| 822    | No file              | `8ca9f42fd2b5`  |
| 814    | No file              | `8ca9f42fd2b5`  |
| 805    | No file              | `8ca9f42fd2b5`  |
| 794    | No file              | `8ca9f42fd2b5`  |
| 787    | No file              | `8ca9f42fd2b5`  |
| 780    | No file              | `8ca9f42fd2b5`  |
| 771    | No file              | `8ca9f42fd2b5`  |
| 760    | No file              | `8ca9f42fd2b5`  |
| 748    | No file              | `8ca9f42fd2b5`  |
| 741    | No file              | `8ca9f42fd2b5`  |
| 736    | No file              | `8ca9f42fd2b5`  |
| 731    | No file              | `8ca9f42fd2b5`  |
| 723    | No file              | `8ca9f42fd2b5`  |
| 711    | No file              | `8ca9f42fd2b5`  |
| 707    | No file              | `8ca9f42fd2b5`  |
| 697    | No file              | `8ca9f42fd2b5`  |
| 689    | No file              | `8ca9f42fd2b5`  |
| 683    | No file              | `8ca9f42fd2b5`  |
| 678    | No file              | `8ca9f42fd2b5`  |
| 670    | No file              | `8ca9f42fd2b5`  |
| 661    | No file              | `8ca9f42fd2b5`  |
| 656    | No file              | `8ca9f42fd2b5`  |
| 652    | No file              | `8ca9f42fd2b5`  |
| 643    | No file              | `8ca9f42fd2b5`  |
| 637    | No file              | `8ca9f42fd2b5`  |
| 630    | No file              | `8ca9f42fd2b5`  |
| 627    | No file              | `8ca9f42fd2b5`  |
| 621    | No file              | `8ca9f42fd2b5`  |
| 617    | No file              | `8ca9f42fd2b5`  |
| 615    | No file              | `8ca9f42fd2b5`  |
| 606    | No file              | `8ca9f42fd2b5`  |
| 599    | No file              | `8ca9f42fd2b5`  |
| 592    | No file              | `8ca9f42fd2b5`  |
| 586    | No file              | `8ca9f42fd2b5`  |
| 577    | No file              | `8ca9f42fd2b5`  |
| 569    | No file              | `8ca9f42fd2b5`  |
| 561    | No file              | `8ca9f42fd2b5`  |
| 554    | No file              | `8ca9f42fd2b5`  |
| 542    | No file              | `8ca9f42fd2b5`  |
| 532    | No file              | `8ca9f42fd2b5`  |
| 531    | No file              | `8ca9f42fd2b5`  |
| 526    | No file              | `8ca9f42fd2b5`  |
| 521    | No file              | `8ca9f42fd2b5`  |
| 517    | No file              | `8ca9f42fd2b5`  |
| 510    | No file              | `8ca9f42fd2b5`  |
| 508    | No file              | `8ca9f42fd2b5`  |
| 504    | No file              | `8ca9f42fd2b5`  |
| 497    | No file              | `8ca9f42fd2b5`  |
| 491    | No file              | `8ca9f42fd2b5`  |
| 485    | No file              | `8ca9f42fd2b5`  |
| 478    | No file              | `8ca9f42fd2b5`  |
| 472    | No file              | `8ca9f42fd2b5`  |
| 466    | No file              | `8ca9f42fd2b5`  |
| 457    | No file              | `8ca9f42fd2b5`  |
| 452    | No file              | `8ca9f42fd2b5`  |
| 449    | No file              | `8ca9f42fd2b5`  |
| 435    | No file              | `8ca9f42fd2b5`  |

<!-- versions:end -->

## Companion Files

| File                            | Required | Role                                                                                     |
| ------------------------------- | -------- | ---------------------------------------------------------------------------------------- |
| `itemenchantbackendoffset.dbss` | Required | Maps the packed key to a block offset and size                                           |
| `languagedata_en.loc`           | Optional | Item name for the item ID (`str_type=0`)                                                 |
| `jewelgroupstaticstatus.bss`    | Optional | Crystal group name and preset limit for `crystal_group`; without it the column shows the number |

All multi-byte values are little-endian.

## Layout 2

Client 3561 added an equipment slot: the slot list at the start has 47 entries,
filled with `0x78`, and everything after it sits a byte later. A Character Entry
is two u32. The hex in an `unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset  | Type         | Field  | Notes |
| ------- | ------------ | ------ | ----- |
| `+0x00` | u32          | count  | Block count, matching the companion |
| `+0x04` | Block[count] | blocks | Contiguous, in the order of the companion rows; the last block ends at the end of the file |

### Block (variable: 317 bytes + lists and strings, size from `itemenchantbackendoffset.dbss`)

The offsets in `itemenchant.dbss` are Message Tail `+0x2B` for `occupied_equip_types`
and `+0x5B` for `item_access_level`. Seven counted lists move the fields after
them; the hex in an `unknown_<hex>` name after a list is the offset in a
block whose lists are empty. On client 3483 every one of the 169,345 blocks
walks to its last byte by this table, and the key it ends with is the key of
its offset row.

The value counts are over the 70,826 base blocks of client 3483. "Client
1784" is the field of the same name in Layout 30 of
[`itemenchant_dbss.md`](itemenchant_dbss.md), compared on the 41,408 base
items both clients have; the `Item_Table` column of each is in Field Names.

| Offset                     | Type                                       | Field                              | Notes |
| -------------------------- | ------------------------------------------ | ---------------------------------- | ----- |
| `+0x00`                    | u8[47]                                     | occupied_equip_types               | The equip types whose slots the item fills besides its own, up to three, the rest filled with `0x78` (`0x77` in Layout 1), the equip type count. `extended_slots` holds the slot of each. See Header Values, `equip_type` |
| `+0x2F`                    | u8                                         | is_dual_wield                      | `0` on every base block (client 3561) |
| `+0x30`                    | u8                                         | item_access_level                  | 2016 `_itemAccessLevel`, see Field Names in `itemenchant_dbss.md`: `0` (31,713 base items), `1` (21,179), `10` (12,389), `99` (3,204), `20` (2,298), and `15`, `19` and `40` on 41 more. Client 1784 value on 98.2% |
| `+0x31`                    | i32[3]                                     | original_price_rates               | `1000000` in all six rates of 69,637 base blocks. Both hold the client 1784 value on every shared item |
| `+0x3D`                    | i32[3]                                     | price_rates                        | |
| `+0x49`                    | i64                                        | repair_time                        | Set in 9,754 base blocks; client 1784 `repair_time` on every shared item but one |
| `+0x51`                    | i64                                        | max_price                          | Central Market price limits: `base_price_for_item_market` plus 5% on 14,142 of the 15,649 base items with a base price (client 3561), see [Market Prices](itemenchant_dbss.md#market-prices) |
| `+0x59`                    | i64                                        | min_price                          | The base price less 5% |
| `+0x61`                    | i64                                        | maxest_price                       | The base price plus `maxest_percent_for_item_market` |
| `+0x69`                    | i64                                        | minest_price                       | The base price less `minest_percent_for_item_market` |
| `+0x71`                    | i32                                        | maxest_percent_for_item_market     | `0` in 55,226 base blocks, `150000` in 9,980; client 1784 value on 98.0% |
| `+0x75`                    | i32                                        | minest_percent_for_item_market     | Client 1784 value on 98.8% |
| `+0x79`                    | i64                                        | base_price_for_item_market         | Client 1784 value on 83.2%; prices change between patches |
| `+0x81`                    | u16                                        | max_register_count_for_item_market | `0` (56,725 base items), `1` (12,353), `500` (1,021); client 1784 value on 99.1% |
| `+0x83`                    | i64                                        | sell_count_for_world_market        | `0` in 58,378 base items, `10` in 9,406, `100` in 1,926 (client 3561) |
| `+0x8B`                    | i64[2]                                     | add_buy_counts_for_world_market    | The sheet writes the pair in one cell (`1000;1000`). Set in 1,172 base items (client 3561), `10000, 5000` on 724 |
| `+0x9B`                    | u64                                        | jewel_need_item_count              | `1` in 86 base blocks and `2` in 479 |
| `+0xA3`                    | Jewel Need Item[jewel_need_item_count]     | jewel_need_items                   | Items needed to take the crystal out of its socket, see Jewel Need Item |
| `jewel_need_items+0x00`    | u8                                         | jewel_equip_type                   | `19` in 70,256 base blocks, `0` to `18` in the other 570. Client 1784 value on all 225 shared items it does not store `18` on; client 1784 stores `18` where client 3483 stores `19` |
| `jewel_need_items+0x01`    | u8                                         | jewel_color_type                   | `6` in 70,256 base blocks, `0` to `5` in the other 570; client 1784 value on every shared item |
| `jewel_need_items+0x02`    | i32                                        | jewel_demolition_rate              | Set in 533 base blocks (`1000000`, `900000`, `700000` and lower); client 1784 value on every shared item |
| `jewel_need_items+0x06`    | u8                                         | collect_tool_type                  | `19` in 70,622 base blocks, `1` to `18` on the others. Client 1784 value on all 169 shared items it does not store `15` on |
| `jewel_need_items+0x07`    | i64                                        | collect_time                       | Set in 204 base blocks; client 1784 value on every shared item but seven |
| `jewel_need_items+0x0F`    | i32                                        | drop_rate_by_kill                  | `0` in every base block |
| `jewel_need_items+0x13`    | i16                                        | need_contribute                    | `0` in 70,586 base blocks, `50` in 120, `30` in 79; client 1784 value on every shared item |
| `jewel_need_items+0x15`    | u8                                         | is_sell_from_npc                   | `1` in 2,502 base items (client 3561), all of them in a shop list of [itemsubgroup.dbss](itemsubgroup_dbss.md) |
| `jewel_need_items+0x16`    | u8                                         | avatar_type                        | `0` in 153 base items, else `1` (client 3561): the sheet's `AvatarType` turned around, `0` for its `1` |
| `jewel_need_items+0x17`    | u8                                         | target_type                        | `1` in 28 base blocks; client 1784 value on every shared item |
| `jewel_need_items+0x18`    | u32                                        | quest_no                           | `0` in every base block |
| `jewel_need_items+0x1C`    | i32                                        | destroy_probability                | `0` in every base block |
| `jewel_need_items+0x20`    | u32                                        | popup_result_item_count            | `1` in 12 base blocks and `3` in 34 |
| `jewel_need_items+0x24`    | Popup Result Item[popup_result_item_count] | popup_result_items                 | See Popup Result Item |
| `popup_result_items+0x00`  | u64                                        | popup_result_buff_count            | Entry count of `popup_result_buffs`. `0` in every base block |
| `popup_result_items+0x08`  | u16[popup_result_buff_count]               | popup_result_buffs                 | |
| `popup_result_buffs+0x00`  | u64                                        | character_entry_count              | Entry count of `character_entries`. Set in 1,152 base blocks, `1` in 671 and `10` in 329 |
| `popup_result_buffs+0x08`  | Character Entry[character_entry_count]     | character_entries                  | See Character Entry. Client 1784 value on 99.9% |
| `character_entries+0x00`   | u16                                        | set_option_key                     | The item set, a [setoption.dbss](setoption_dbss.md) `set_key`, on all 519 base items that set it (client 3561). `0` when none |
| `character_entries+0x02`   | bytes[7]                                   | unknown_d8                         | `0` in every base block |
| `character_entries+0x09`   | u8                                         | enchant_difficulty                 | `0` (64,420 base items), `3` (3,633), `2` (2,182), `4` (586), `1` (5). The tooltip's enhancement difficulty line, see Enchant Difficulty. Client 1784 value on every shared item |
| `character_entries+0x0A`   | u8                                         | expiration_period_type             | `2` in 70,789 base blocks, `0` in 30 and `1` in 7; client 1784 value on every shared item |
| `character_entries+0x0B`   | i32                                        | expiration_period_param1           | `-1` in all 70,789 base blocks with type `2`, `0` to `5` with the others; client 1784 value on every shared item |
| `character_entries+0x0F`   | i64                                        | expiration_period_param2           | Client 1784 value on every shared item |
| `character_entries+0x17`   | i32                                        | connect_ui                         | The window the item opens when used, an `eConnectUiType` value; `-1` (`eConnectUi_Undefined`) in 68,785 base blocks. See Connect UI. Client 1784 value on every shared item |
| `character_entries+0x1B`   | u8                                         | market_filter_1                    | `0` in 62,005 base blocks, else `1` to `31`; client 1784 value on 99.6% |
| `character_entries+0x1C`   | u8                                         | market_filter_2                    | `1` in 604 base blocks, `4` in 19; client 1784 value on every shared item |
| `character_entries+0x1D`   | i32                                        | attack_type                        | A bit mask of the sheet's `AttackType`, bit `n` for value `n`. `1` in every base block |
| `character_entries+0x21`   | u8                                         | item_properties                    | Set in 195 base blocks (`153` to `155` in 56 each); client 1784 value on all 139 shared items that set it |
| `character_entries+0x22`   | u8                                         | unknown_f8                         | `0` in every base block |
| `character_entries+0x23`   | u32                                        | contents_group_key_count           | Entry count: `1` (60,559 base items) to `8` |
| `character_entries+0x27`   | u32[contents_group_key_count]              | contents_group_keys                | Hashes of the sheet's `ContentsGroupKey` numbers. `0x6016CFF7` stands for `0` |
| `contents_group_keys+0x00` | u32                                        | item_wear_skill_type               | `9` when the item has no such skill (71,096 base items, client 3561), else `0` to `7` |
| `contents_group_keys+0x04` | u32                                        | item_wear_skill_value              | `0` on the items without one, `100` on the others and `500` on five (client 3561) |
| `contents_group_keys+0x08` | u32                                        | drop_mesh_key                      | `142` on item 720904, `0` on every other |
| `contents_group_keys+0x0C` | u16                                        | fairy_feed_key                     | `1` in 2,761 base blocks, `2` in 323, `3` to `7` in 6. Client 1784 `fairy_feed_key` on 99.8% |
| `contents_group_keys+0x0E` | str16                                      | use_condition                      | A condition script such as `!checkcompetition()` (970 base items) or `getlevel()>55;`. Empty in 42,884. Client 1784 `use_condition` |
| `use_condition+0x00`       | str8                                       | acquire_action                     | `ITEM_BIC_HIT_1` to `ITEM_BIC_HIT_4` (9,330 base items) and `ITEM_BIC_HIT_6` (1); the `second_string` of the `itemenchant.dbss` parser |
| `acquire_action+0x00`      | str16                                      | description_kr                     | Korean item description; empty in 7,851 base blocks |
| `description_kr+0x00`      | u32                                        | cash_product_key_count             | |
| `description_kr+0x04`      | u32[cash_product_key_count]                | cash_product_keys                  | The Pearl Shop products that hold the item, [cashproduct.dbss](cashproduct_dbss.md) `product_id` values: all 117,899 entries of the base blocks are one (client 3561) |
| `cash_product_keys+0x00`   | u8                                         | restore_type                       | `1` in 5,935 base blocks. Client 1784 `restore_type` on 97.1% |
| `cash_product_keys+0x01`   | u32                                        | equip_group_key_count              | Entry count: `1` in 1,110 base blocks, `2` in 31, `3` in 48 |
| `cash_product_keys+0x05`   | u16[equip_group_key_count]                 | equip_group_keys                   | The [itemequipgroup.bss](../bss/itemequipgroup_bss.md) groups that list the item. The same groups as there on every base item (client 3561) |
| `equip_group_keys+0x00`    | bytes[10]                                  | unknown_after_equip_group_keys     | Only the third byte is set: `3` (30,095 base blocks), `100` (9,863), `1`, `50`. No client 1784 field holds it |
| `equip_group_keys+0x0A`    | u32                                        | key                                | The packed key of the offset row, `enchant_level << 24 \| item_id`, in every block (client 3483). `key_dup` in `itemenchant.dbss` |
| `equip_group_keys+0x0E`    | u16                                        | crystal_group                      | The crystal's [jewelgroupstaticstatus.bss](../bss/jewelgroupstaticstatus_bss.md) group. `0xFFFF` on everything else and on every higher level |

### Jewel Need Item (16 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u32  | item_id    | The 479 crystals with two entries all list `16000` and `17000` |
| `+0x04` | u32  | unknown_04 | `0` in all 1,044 entries of the base blocks |
| `+0x08` | i64  | count      | `1` in 1,042 of the 1,044 entries of the base blocks, `100` in 2 |

### Character Entry (8 bytes)

On client 3561, 5,523 of the 5,541 IDs are `characterstatic.dbss` keys.

| Offset  | Type | Field        | Notes |
| ------- | ---- | ------------ | ----- |
| `+0x00` | u32  | character_id | A `characterstatic.dbss` key |
| `+0x04` | u32  | dialog_index | The dialog of the NPC the item is exchanged in, `getDialogIndexByIdx()`. `1` in 5,267 entries of client 3561, else `0` to `104` |

### Popup Result Item (12 bytes)

| Offset  | Type | Field   | Notes |
| ------- | ---- | ------- | ----- |
| `+0x00` | i64  | count   | `1000000` in the 12 base blocks with one entry; the 34 with three entries hold `0` in all of them |
| `+0x08` | u32  | item_id | `1` in the 12 base blocks with one entry |

### `itemenchantbackendoffset.dbss`

The layout of `itemenchantoffset.dbss`, with the same keys in the same
order (169,345 rows on client 3483).

| Offset              | Type              | Field        | Notes |
| ------------------- | ----------------- | ------------ | ----- |
| `+0x00`             | char[4]           | magic        | `PABR` (ASCII) |
| `+0x04`             | u32               | count        | Number of rows |
| `+0x08`             | Offset Row[count] | rows         | `count` × 12-byte rows |
| `rows+0x00`         | String Table      | string_table | The PABR string table, here with no strings |
| `string_table+0x00` | u32               | end_of_rows  | Equals `8 + count × 12` |
| `string_table+0x04` | u32               | zero         | Always zero |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes |
| ------- | ---- | ----------- | ----- |
| `+0x00` | u32  | key         | Packed item ID and enchant level, see Key Packing in `itemenchant_dbss.md` |
| `+0x04` | u32  | data_offset | Byte offset of the block in `itemenchantbackend.dbss` |
| `+0x08` | u32  | data_size   | Block length in bytes |

Rows are contiguous: `data_offset + data_size` of one row equals the next
row's `data_offset`. For every key, `data_size` is the `itemenchant.dbss`
block size less the `itemenchantbackendtest.dbss` block size (client 3483).

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0` in observed data |
| `+0x04` | pstr[string_count] | strings      | PABR string-table entries |

## Layout 1

Clients up to 3537 have 46 entries in the slot list, and a Character Entry is
two u16.

### Block (variable: 316 bytes + lists and strings, size from `itemenchantbackendoffset.dbss`)

| Offset                     | Type                                       | Field                              | Notes |
| -------------------------- | ------------------------------------------ | ---------------------------------- | ----- |
| `+0x00`                    | u8[46]                                     | occupied_equip_types               | |
| `+0x2E`                    | u8                                         | is_dual_wield                      | |
| `+0x2F`                    | u8                                         | item_access_level                  | |
| `+0x30`                    | i32[3]                                     | original_price_rates               | |
| `+0x3C`                    | i32[3]                                     | price_rates                        | |
| `+0x48`                    | i64                                        | repair_time                        | |
| `+0x50`                    | i64                                        | max_price                          | |
| `+0x58`                    | i64                                        | min_price                          | |
| `+0x60`                    | i64                                        | maxest_price                       | |
| `+0x68`                    | i64                                        | minest_price                       | |
| `+0x70`                    | i32                                        | maxest_percent_for_item_market     | |
| `+0x74`                    | i32                                        | minest_percent_for_item_market     | |
| `+0x78`                    | i64                                        | base_price_for_item_market         | |
| `+0x80`                    | u16                                        | max_register_count_for_item_market | |
| `+0x82`                    | i64                                        | sell_count_for_world_market        | |
| `+0x8A`                    | i64[2]                                     | add_buy_counts_for_world_market    | |
| `+0x9A`                    | u64                                        | jewel_need_item_count              | |
| `+0xA2`                    | Jewel Need Item[jewel_need_item_count]     | jewel_need_items                   | |
| `jewel_need_items+0x00`    | u8                                         | jewel_equip_type                   | |
| `jewel_need_items+0x01`    | u8                                         | jewel_color_type                   | |
| `jewel_need_items+0x02`    | i32                                        | jewel_demolition_rate              | |
| `jewel_need_items+0x06`    | u8                                         | collect_tool_type                  | |
| `jewel_need_items+0x07`    | i64                                        | collect_time                       | |
| `jewel_need_items+0x0F`    | i32                                        | drop_rate_by_kill                  | |
| `jewel_need_items+0x13`    | i16                                        | need_contribute                    | |
| `jewel_need_items+0x15`    | u8                                         | is_sell_from_npc                   | |
| `jewel_need_items+0x16`    | u8                                         | avatar_type                        | |
| `jewel_need_items+0x17`    | u8                                         | target_type                        | |
| `jewel_need_items+0x18`    | u32                                        | quest_no                           | |
| `jewel_need_items+0x1C`    | i32                                        | destroy_probability                | |
| `jewel_need_items+0x20`    | u32                                        | popup_result_item_count            | |
| `jewel_need_items+0x24`    | Popup Result Item[popup_result_item_count] | popup_result_items                 | |
| `popup_result_items+0x00`  | u64                                        | popup_result_buff_count            | |
| `popup_result_items+0x08`  | u16[popup_result_buff_count]               | popup_result_buffs                 | |
| `popup_result_buffs+0x00`  | u64                                        | character_entry_count              | |
| `popup_result_buffs+0x08`  | Character Entry[character_entry_count]     | character_entries                  | |
| `character_entries+0x00`   | u16                                        | set_option_key                     | |
| `character_entries+0x02`   | bytes[7]                                   | unknown_d8                         | |
| `character_entries+0x09`   | u8                                         | enchant_difficulty                 | |
| `character_entries+0x0A`   | u8                                         | expiration_period_type             | |
| `character_entries+0x0B`   | i32                                        | expiration_period_param1           | |
| `character_entries+0x0F`   | i64                                        | expiration_period_param2           | |
| `character_entries+0x17`   | i32                                        | connect_ui                         | |
| `character_entries+0x1B`   | u8                                         | market_filter_1                    | |
| `character_entries+0x1C`   | u8                                         | market_filter_2                    | |
| `character_entries+0x1D`   | i32                                        | attack_type                        | |
| `character_entries+0x21`   | u8                                         | item_properties                    | |
| `character_entries+0x22`   | u8                                         | unknown_f8                         | |
| `character_entries+0x23`   | u32                                        | contents_group_key_count           | |
| `character_entries+0x27`   | u32[contents_group_key_count]              | contents_group_keys                | |
| `contents_group_keys+0x00` | u32                                        | item_wear_skill_type               | |
| `contents_group_keys+0x04` | u32                                        | item_wear_skill_value              | |
| `contents_group_keys+0x08` | u32                                        | drop_mesh_key                      | |
| `contents_group_keys+0x0C` | u16                                        | fairy_feed_key                     | |
| `contents_group_keys+0x0E` | str16                                      | use_condition                      | |
| `use_condition+0x00`       | str8                                       | acquire_action                     | |
| `acquire_action+0x00`      | str16                                      | description_kr                     | |
| `description_kr+0x00`      | u32                                        | cash_product_key_count             | |
| `description_kr+0x04`      | u32[cash_product_key_count]                | cash_product_keys                  | |
| `cash_product_keys+0x00`   | u8                                         | restore_type                       | |
| `cash_product_keys+0x01`   | u32                                        | equip_group_key_count              | |
| `cash_product_keys+0x05`   | u16[equip_group_key_count]                 | equip_group_keys                   | |
| `equip_group_keys+0x00`    | bytes[10]                                  | unknown_after_equip_group_keys     | |
| `equip_group_keys+0x0A`    | u32                                        | key                                | |
| `equip_group_keys+0x0E`    | u16                                        | crystal_group                      | |

### Character Entry (4 bytes)

| Offset  | Type | Field        | Notes |
| ------- | ---- | ------------ | ----- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u16  | dialog_index | |

## Connect UI

`connect_ui` decides what using the item from the inventory opens. The PC
inventory's right-click handler (`PaGlobalFunc_Inventory_All_SlotRClickXXX`
in [`panel_window_inventory_all_4.luac`](../lua/panel_window_inventory_all_4_luac.md))
reads `itemEnchantWrapper:getConnectUi()` and, when it is not
`eConnectUiType.eConnectUi_Undefined`, calls `ConnectUI(type, itemKey)` from
`connectui.luac`, or `ConnectLetterUI` for `eConnectUi_Letter`. The enum in
`connectui.luac` gives the numbers, and three items fit them: Black Stone
(Weapon) stores `0` (`eConnectUi_BlackStone`, the Black Spirit's
enhancement window), Caphras Stone `28` (`eConnectUi_Caphras`) and Ancient
Spirit's Crystal - Viper `1` (`eConnectUi_Socket`, the crystal preset
window). The eight most common values on client 3483:

| Value | `eConnectUiType`        | Base items |
| ----: | ----------------------- | ---------: |
| -1    | `eConnectUi_Undefined`  | 68,785     |
| 4     | `eConnectUi_DyePalette` | 1,129      |
| 1     | `eConnectUi_Socket`     | 471        |
| 3     | `eConnectUi_Improve`    | 119        |
| 0     | `eConnectUi_BlackStone` | 84         |
| 29    | `eConnectUi_LightStone` | 84         |
| 27    | `eConnectUi_Letter`     | 53         |
| 38    | `eConnectUi_ItemSkillOption` | 22    |

## Enchant Difficulty

The item tooltip (`Panel_Tooltip_Item_ShowInfo` in
[`panel_tooltip_item.luac`](../lua/panel_tooltip_item_luac.md)) reads
`itemSSW:get():getEnchantDifficulty()` and shows a difficulty line when the
value is above `__eEnchantDifficulty_None`: Easy, Normal, or Hard for both
`__eEnchantDifficulty_Hard` and `__eEnchantDifficulty_NotExtractHard`. The
older `CppEnums.EnchantDifficulty` in `global_define_cpp_enum.luac` numbers
the first four, on client 3561 too, and `NotExtractHard` is the only name left
for the only other value items store. The `ExtractBlackStone` sheet names `1` to
`3` the same way ([Difficulties](../bss/extractblackstone_bss.md#difficulties)).
Counts of client 3561:

| Value | Name             | Base items | Example               |
| ----: | ---------------- | ---------: | --------------------- |
| 0     | `None`           | 65,440     | Caphras Stone         |
| 1     | `Easy`           | 5          | Forest Key            |
| 2     | `Normal`         | 2,188      |                       |
| 3     | `Hard`           | 3,672      | Kzarka Gauntlet       |
| 4     | `NotExtractHard` | 595        | Blackstar Sacramentum |

The tooltip of client 3561 words the line as "Enhancement Type: Flexible" for
Easy and Normal and "Enhancement Type: Fixed" for the two Hard ones.

## Notes

- The doc check walks every block of client 3483 to its last byte by
  Layout 1. The `itemenchant.dbss` blocks hold these bytes after Message Tail
  `+0x2A`, so the fields above have the same names in that doc.
- Clients 1964 to 3402 store the blocks in an older layout that is not
  documented here. On client 3402 the Black Stone (Weapon) block is 19
  bytes longer than on client 3412: 2 more bytes before
  `item_access_level`, and the rest spread over the zero runs between
  `jewel_need_items` and `acquire_action`.
- The order follows the client 1784 record of `itemenchant.dbss` (Layout 29
  there) from `item_access_level` on, without the fields client 3483 keeps in
  the `itemenchant.dbss` header, Icon Tail or Message Tail, such as the
  prices, `contents_event_type`, the skill keys and the Tail fields. Client
  1784 has no field for `sell_count_for_world_market`,
  `add_buy_counts_for_world_market` and `unknown_after_equip_group_keys`.
- The lists that hold item IDs match their `Item_Table` columns of the
  version 1784 server datasheets: `jewel_need_items` lists the items of
  `JewelSubtractionNeedItem` with the count of
  `JewelSubtractionNeedItemCount` on all 279 items the sheet and client 3483
  share that set it, and `popup_result_items` holds the `item:count` pairs of
  `PopupResultItem` (`1:1000000`) on all 12.
- Why the client data stores these blocks a second time, split from their
  front part, is the Which File the Client Reads question of
  `itemenchantbackendtest_dbss.md`.

## Field Names

Each name is the `Item_Table` column of the version 1784 server datasheets
that the field holds, taken from the client 1784 field at the same place:
its column in Layout 1 of `itemenchant_dbss.md`, or the row field the
decompiled version 1784 server code's record reader reads it into. The client
3483 value matches the client 1784 value on the share the Block table gives, so
the names rest on the live file as well as on the server sheet. The lists and
strings were matched with the sheet directly (Notes).

| Field | `Item_Table` column | Other evidence |
| ----- | ------------------- | -------------- |
| original_price_rates | `OriginalPriceRate_0` to `_2` | |
| price_rates | `PriceRate_0` to `_2` | |
| repair_time | `RepairTime` | read as a time |
| maxest_percent_for_item_market | `maxestPercentForItemMarket` | |
| minest_percent_for_item_market | `minestPercentForItemMarket` | |
| base_price_for_item_market | `basePriceForItemMarket` | |
| max_register_count_for_item_market | `maxRegisterCountForItemMarket` | |
| jewel_need_items | `JewelSubtractionNeedItem`, `JewelSubtractionNeedItemCount` | 2016 `_needItemListToPopJewel` at this place |
| jewel_equip_type | `JewelEquipType` | |
| jewel_color_type | `JewelColorType` | |
| jewel_demolition_rate | `JewelDemolitionRate` | |
| collect_tool_type | `CollectToolType` | |
| collect_time | `CollectTime` | |
| need_contribute | `NeedContribute` | |
| target_type | `TargetType` | |
| popup_result_items | `PopupResultItem` | |
| enchant_difficulty | `EnchantDifficulty` | `getEnchantDifficulty()`, see Enchant Difficulty |
| expiration_period_type | `ExpirationPeriod Type` | |
| expiration_period_param1 | `ExpirationPeriod Param1` | |
| expiration_period_param2 | `ExpirationPeriod Param2` | |
| connect_ui | `ConnectUi` | `getConnectUi()`, see Connect UI |
| market_filter_1 | `MarketFilter1` | |
| market_filter_2 | `MarketFilter2` | |
| item_properties | `ItemProperties` | |
| fairy_feed_key | `FairyFeedKey` | |
| use_condition | `UseCondition` | 2016 `_useConditionString` at this place |
| acquire_action | `AcquireAction` | the sheet text on 3,237 of the 4,431 shared items that set it |
| description_kr | `Description` | Korean text |
| restore_type | `RestoreType` | |

The other fields have their evidence in
[`itemenchant_dbss.md`](itemenchant_dbss.md#fields-named-from-the-1784-sheet) and
the sections after it:

| Field | Source |
| ----- | ------ |
| occupied_equip_types | `Item_Table` `OccupiedEquipNo` |
| is_dual_wield | `Item_Table` `IsDualWield` |
| max_price, min_price, maxest_price, minest_price | 2016 `_maxPrice`, `_minPrice`, `_maxestPrice` and `_minestPrice`, see [Market Prices](itemenchant_dbss.md#market-prices) |
| sell_count_for_world_market | `Item_Table` `sellCountForWorldMarket` of about client 2052 |
| add_buy_counts_for_world_market | `Item_Table` `addBuyCountForWorldMarket` of about client 2052 |
| drop_rate_by_kill | `Item_Table` `DropRateByKill` |
| is_sell_from_npc | 2016 `_isSellFromNpc`, and the shop lists of `itemsubgroup.dbss` |
| avatar_type | `Item_Table` `AvatarType`, turned around |
| quest_no | 2016 `_questNo` |
| destroy_probability | `Item_Table` `DestroyProbability` |
| popup_result_buffs | `Item_Table` `PopupResultBuff` |
| character_entries | `Item_Table` `ExchangePosition` |
| set_option_key | `_setOptionKey` in the client's Lua, and the keys of `setoption.dbss` |
| attack_type | `Item_Table` `AttackType` |
| contents_group_keys | `Item_Table` `ContentsGroupKey` |
| item_wear_skill_type, item_wear_skill_value | `Item_Table` `ItemWearSkill` |
| drop_mesh_key | `Item_Table` `DropMeshKey` |
| cash_product_keys | `getCashProductNoAt()`, and the keys of `cashproduct.dbss` |
| equip_group_keys | The groups of `itemequipgroup.bss` |

## Open Questions

### Alchemy and Manufacture Flags

`unknown_d8` is seven zero bytes where the `itemenchant.dbss` blocks of clients up
to 3402 have nine: `is_alchemy_key_item`, `alchemy_material_no`,
`alchemy_material_quality`, `is_manufacture_item` and three bytes without a name.
Which two bytes client 3412 dropped or moved is open. `unknown_f8` is zero too, and is either
`limit_damage_siege_object` or the upper half of a u16 `item_properties`.

### The Number After the Equip Groups

`unknown_after_equip_group_keys` holds one number in its third byte: `3`, `100`,
`1`, `50` or `0`. Client 2052 stores `10`, `500`, `1` and `200` there. No
`Item_Table` column of about client 2052 holds it.

### Buy Counts

`add_buy_counts_for_world_market` is a pair, and its second number is half of the
first on most items (client 3561). What sets the two apart is open.
