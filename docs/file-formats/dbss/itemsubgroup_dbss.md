# `itemsubgroup.dbss` Format

## Purpose

Item subgroups: named lists of items that other tables hand out as a group. Each record is one subgroup key followed by its item entries. Worker production reaches it through [`plantexchangegroup.bss`](../bss/plantexchangegroup_bss.md) (`exchange_key`), its `itemexchangesource.bss` exchange and that exchange's [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) drop groups; NPC shops and trade managers reach theirs through [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) groups; the other subgroups belong to tables not decoded yet (drops, boxes, trade goods). `itemsubgroupoffset.dbss` is required to address the variable-length records.

The record header and the item ID position match [iDevelopThings/bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor) (`FORMATS.md`, "Worker-production item tables"), which leaves the rest of each entry unmapped. Their "0-100 items" range does not hold: subgroup 52001 has 11,560 entries.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes      | Records                                    | Row bytes |
| ------ | -------------- | ------------------------- | ---------- | ------------------------------------------ | --------- |
| 3      | 3537 and later | `itemsubgroup.dbss`       | 14,417,789 | 17,114 Subgroup Record, 104,263 Item Entry | 135       |
| 3      | 3537 and later | `itemsubgroupoffset.dbss` | 205,364    | 17,112 Offset Row                          | 12        |
| 2      | 1529 to 3483   | `itemsubgroup.dbss`       | 13,963,261 | 101,183 Item Entry, 16,864 Subgroup Record | 135       |
| 2      | 1529 to 3483   | `itemsubgroupoffset.dbss` | 168,660    | 16,864 Offset Row                          | 10        |
| 1      | 1246 to 1524   | `itemsubgroup.dbss`       | 6,171,068  | 44,930 Item Entry, 8,358 Subgroup Record   | 134       |
| 1      | 1246 to 1524   | `itemsubgroupoffset.dbss` | 83,600     | 8,358 Offset Row                           | 10        |

| Layout | File                      | Known                 | Unknown    |
| ------ | ------------------------- | --------------------- | ---------- |
| 3      | `itemsubgroup.dbss`       | 14,417,789 B (100.0%) | 0 B (0.0%) |
| 3      | `itemsubgroupoffset.dbss` | 205,364 B (100.0%)    | 0 B (0.0%) |
| 2      | `itemsubgroup.dbss`       | 13,963,261 B (100.0%) | 0 B (0.0%) |
| 2      | `itemsubgroupoffset.dbss` | 168,660 B (100.0%)    | 0 B (0.0%) |
| 1      | `itemsubgroup.dbss`       | 6,171,068 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemsubgroupoffset.dbss` | 83,600 B (100.0%)     | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `e93b8f2b5eba`  |
| 3561   | Layout 3 | `e93b8f2b5eba`  |
| 3537   | Layout 3 | `e93b8f2b5eba`  |
| 3483   | Layout 2 | `e93b8f2b5eba`  |
| 3482   | Layout 2 | `e93b8f2b5eba`  |
| 3474   | Layout 2 | `e93b8f2b5eba`  |
| 3473   | Layout 2 | `e93b8f2b5eba`  |
| 3464   | Layout 2 | `e93b8f2b5eba`  |
| 3458   | Layout 2 | `e93b8f2b5eba`  |
| 3454   | Layout 2 | `e93b8f2b5eba`  |
| 3444   | Layout 2 | `e93b8f2b5eba`  |
| 3435   | Layout 2 | `e93b8f2b5eba`  |
| 3426   | Layout 2 | `e93b8f2b5eba`  |
| 3418   | Layout 2 | `e93b8f2b5eba`  |
| 3412   | Layout 2 | `e93b8f2b5eba`  |
| 3402   | Layout 2 | `e93b8f2b5eba`  |
| 3396   | Layout 2 | `e93b8f2b5eba`  |
| 3387   | Layout 2 | `e93b8f2b5eba`  |
| 3381   | Layout 2 | `e93b8f2b5eba`  |
| 3373   | Layout 2 | `e93b8f2b5eba`  |
| 3364   | Layout 2 | `e93b8f2b5eba`  |
| 3356   | Layout 2 | `e93b8f2b5eba`  |
| 3349   | Layout 2 | `e93b8f2b5eba`  |
| 3342   | Layout 2 | `e93b8f2b5eba`  |
| 3335   | Layout 2 | `e93b8f2b5eba`  |
| 3326   | Layout 2 | `e93b8f2b5eba`  |
| 3321   | Layout 2 | `e93b8f2b5eba`  |
| 3314   | Layout 2 | `e93b8f2b5eba`  |
| 3303   | Layout 2 | `e93b8f2b5eba`  |
| 3302   | Layout 2 | `e93b8f2b5eba`  |
| 3293   | Layout 2 | `e93b8f2b5eba`  |
| 3283   | Layout 2 | `e93b8f2b5eba`  |
| 3275   | Layout 2 | `e93b8f2b5eba`  |
| 3267   | Layout 2 | `e93b8f2b5eba`  |
| 3258   | Layout 2 | `e93b8f2b5eba`  |
| 3251   | Layout 2 | `e93b8f2b5eba`  |
| 3242   | Layout 2 | `e93b8f2b5eba`  |
| 3235   | Layout 2 | `e93b8f2b5eba`  |
| 3229   | Layout 2 | `e93b8f2b5eba`  |
| 3212   | Layout 2 | `e93b8f2b5eba`  |
| 3203   | Layout 2 | `e93b8f2b5eba`  |
| 3193   | Layout 2 | `e93b8f2b5eba`  |
| 3186   | Layout 2 | `e93b8f2b5eba`  |
| 3177   | Layout 2 | `e93b8f2b5eba`  |
| 3169   | Layout 2 | `e93b8f2b5eba`  |
| 3158   | Layout 2 | `e93b8f2b5eba`  |
| 3151   | Layout 2 | `e93b8f2b5eba`  |
| 3144   | Layout 2 | `e93b8f2b5eba`  |
| 3133   | Layout 2 | `e93b8f2b5eba`  |
| 3125   | Layout 2 | `e93b8f2b5eba`  |
| 3118   | Layout 2 | `e93b8f2b5eba`  |
| 3111   | Layout 2 | `e93b8f2b5eba`  |
| 3103   | Layout 2 | `e93b8f2b5eba`  |
| 3095   | Layout 2 | `e93b8f2b5eba`  |
| 3086   | Layout 2 | `e93b8f2b5eba`  |
| 3072   | Layout 2 | `e93b8f2b5eba`  |
| 3062   | Layout 2 | `e93b8f2b5eba`  |
| 3052   | Layout 2 | `e93b8f2b5eba`  |
| 3045   | Layout 2 | `e93b8f2b5eba`  |
| 3037   | Layout 2 | `e93b8f2b5eba`  |
| 3030   | Layout 2 | `e93b8f2b5eba`  |
| 3021   | Layout 2 | `e93b8f2b5eba`  |
| 3012   | Layout 2 | `e93b8f2b5eba`  |
| 3002   | Layout 2 | `e93b8f2b5eba`  |
| 2995   | Layout 2 | `e93b8f2b5eba`  |
| 2987   | Layout 2 | `e93b8f2b5eba`  |
| 2978   | Layout 2 | `e93b8f2b5eba`  |
| 2970   | Layout 2 | `e93b8f2b5eba`  |
| 2959   | Layout 2 | `e93b8f2b5eba`  |
| 2951   | Layout 2 | `e93b8f2b5eba`  |
| 2942   | Layout 2 | `e93b8f2b5eba`  |
| 2935   | Layout 2 | `e93b8f2b5eba`  |
| 2932   | Layout 2 | `e93b8f2b5eba`  |
| 2923   | Layout 2 | `e93b8f2b5eba`  |
| 2919   | Layout 2 | `e93b8f2b5eba`  |
| 2907   | Layout 2 | `e93b8f2b5eba`  |
| 2900   | Layout 2 | `e93b8f2b5eba`  |
| 2891   | Layout 2 | `e93b8f2b5eba`  |
| 2882   | Layout 2 | `e93b8f2b5eba`  |
| 2872   | Layout 2 | `e93b8f2b5eba`  |
| 2863   | Layout 2 | `e93b8f2b5eba`  |
| 2855   | Layout 2 | `e93b8f2b5eba`  |
| 2849   | Layout 2 | `e93b8f2b5eba`  |
| 2844   | Layout 2 | `e93b8f2b5eba`  |
| 2834   | Layout 2 | `e93b8f2b5eba`  |
| 2825   | Layout 2 | `e93b8f2b5eba`  |
| 2819   | Layout 2 | `e93b8f2b5eba`  |
| 2811   | Layout 2 | `e93b8f2b5eba`  |
| 2803   | Layout 2 | `e93b8f2b5eba`  |
| 2794   | Layout 2 | `e93b8f2b5eba`  |
| 2783   | Layout 2 | `e93b8f2b5eba`  |
| 2774   | Layout 2 | `e93b8f2b5eba`  |
| 2765   | Layout 2 | `e93b8f2b5eba`  |
| 2756   | Layout 2 | `e93b8f2b5eba`  |
| 2750   | Layout 2 | `e93b8f2b5eba`  |
| 2743   | Layout 2 | `e93b8f2b5eba`  |
| 2736   | Layout 2 | `e93b8f2b5eba`  |
| 2726   | Layout 2 | `e93b8f2b5eba`  |
| 2717   | Layout 2 | `e93b8f2b5eba`  |
| 2709   | Layout 2 | `e93b8f2b5eba`  |
| 2703   | Layout 2 | `e93b8f2b5eba`  |
| 2695   | Layout 2 | `e93b8f2b5eba`  |
| 2684   | Layout 2 | `e93b8f2b5eba`  |
| 2672   | Layout 2 | `e93b8f2b5eba`  |
| 2665   | Layout 2 | `e93b8f2b5eba`  |
| 2657   | Layout 2 | `e93b8f2b5eba`  |
| 2649   | Layout 2 | `e93b8f2b5eba`  |
| 2644   | Layout 2 | `e93b8f2b5eba`  |
| 2637   | Layout 2 | `e93b8f2b5eba`  |
| 2629   | Layout 2 | `e93b8f2b5eba`  |
| 2619   | Layout 2 | `e93b8f2b5eba`  |
| 2612   | Layout 2 | `e93b8f2b5eba`  |
| 2606   | Layout 2 | `e93b8f2b5eba`  |
| 2602   | Layout 2 | `e93b8f2b5eba`  |
| 2601   | Layout 2 | `e93b8f2b5eba`  |
| 2592   | Layout 2 | `e93b8f2b5eba`  |
| 2583   | Layout 2 | `e93b8f2b5eba`  |
| 2575   | Layout 2 | `e93b8f2b5eba`  |
| 2567   | Layout 2 | `e93b8f2b5eba`  |
| 2560   | Layout 2 | `e93b8f2b5eba`  |
| 2553   | Layout 2 | `e93b8f2b5eba`  |
| 2545   | Layout 2 | `e93b8f2b5eba`  |
| 2538   | Layout 2 | `e93b8f2b5eba`  |
| 2529   | Layout 2 | `e93b8f2b5eba`  |
| 2519   | Layout 2 | `e93b8f2b5eba`  |
| 2513   | Layout 2 | `e93b8f2b5eba`  |
| 2510   | Layout 2 | `e93b8f2b5eba`  |
| 2507   | Layout 2 | `e93b8f2b5eba`  |
| 2503   | Layout 2 | `e93b8f2b5eba`  |
| 2498   | Layout 2 | `e93b8f2b5eba`  |
| 2492   | Layout 2 | `e93b8f2b5eba`  |
| 2487   | Layout 2 | `e93b8f2b5eba`  |
| 2480   | Layout 2 | `e93b8f2b5eba`  |
| 2474   | Layout 2 | `e93b8f2b5eba`  |
| 2468   | Layout 2 | `e93b8f2b5eba`  |
| 2460   | Layout 2 | `e93b8f2b5eba`  |
| 2453   | Layout 2 | `e93b8f2b5eba`  |
| 2444   | Layout 2 | `e93b8f2b5eba`  |
| 2438   | Layout 2 | `e93b8f2b5eba`  |
| 2434   | Layout 2 | `e93b8f2b5eba`  |
| 2429   | Layout 2 | `e93b8f2b5eba`  |
| 2421   | Layout 2 | `e93b8f2b5eba`  |
| 2414   | Layout 2 | `e93b8f2b5eba`  |
| 2407   | Layout 2 | `e93b8f2b5eba`  |
| 2401   | Layout 2 | `e93b8f2b5eba`  |
| 2397   | Layout 2 | `e93b8f2b5eba`  |
| 2393   | Layout 2 | `e93b8f2b5eba`  |
| 2384   | Layout 2 | `e93b8f2b5eba`  |
| 2378   | Layout 2 | `e93b8f2b5eba`  |
| 2372   | Layout 2 | `e93b8f2b5eba`  |
| 2358   | Layout 2 | `e93b8f2b5eba`  |
| 2352   | Layout 2 | `e93b8f2b5eba`  |
| 2347   | Layout 2 | `e93b8f2b5eba`  |
| 2343   | Layout 2 | `e93b8f2b5eba`  |
| 2335   | Layout 2 | `e93b8f2b5eba`  |
| 2327   | Layout 2 | `e93b8f2b5eba`  |
| 2324   | Layout 2 | `e93b8f2b5eba`  |
| 2319   | Layout 2 | `e93b8f2b5eba`  |
| 2313   | Layout 2 | `e93b8f2b5eba`  |
| 2308   | Layout 2 | `e93b8f2b5eba`  |
| 2302   | Layout 2 | `e93b8f2b5eba`  |
| 2295   | Layout 2 | `e93b8f2b5eba`  |
| 2290   | Layout 2 | `e93b8f2b5eba`  |
| 2284   | Layout 2 | `e93b8f2b5eba`  |
| 2276   | Layout 2 | `e93b8f2b5eba`  |
| 2269   | Layout 2 | `e93b8f2b5eba`  |
| 2259   | Layout 2 | `e93b8f2b5eba`  |
| 2250   | Layout 2 | `e93b8f2b5eba`  |
| 2243   | Layout 2 | `e93b8f2b5eba`  |
| 2235   | Layout 2 | `e93b8f2b5eba`  |
| 2229   | Layout 2 | `e93b8f2b5eba`  |
| 2224   | Layout 2 | `e93b8f2b5eba`  |
| 2218   | Layout 2 | `e93b8f2b5eba`  |
| 2215   | Layout 2 | `e93b8f2b5eba`  |
| 2207   | Layout 2 | `e93b8f2b5eba`  |
| 2203   | Layout 2 | `e93b8f2b5eba`  |
| 2196   | Layout 2 | `e93b8f2b5eba`  |
| 2192   | Layout 2 | `e93b8f2b5eba`  |
| 2189   | Layout 2 | `e93b8f2b5eba`  |
| 2183   | Layout 2 | `e93b8f2b5eba`  |
| 2179   | Layout 2 | `e93b8f2b5eba`  |
| 2171   | Layout 2 | `e93b8f2b5eba`  |
| 2163   | Layout 2 | `e93b8f2b5eba`  |
| 2156   | Layout 2 | `e93b8f2b5eba`  |
| 2151   | Layout 2 | `e93b8f2b5eba`  |
| 2147   | Layout 2 | `e93b8f2b5eba`  |
| 2142   | Layout 2 | `e93b8f2b5eba`  |
| 2138   | Layout 2 | `e93b8f2b5eba`  |
| 2134   | Layout 2 | `e93b8f2b5eba`  |
| 2130   | Layout 2 | `e93b8f2b5eba`  |
| 2122   | Layout 2 | `e93b8f2b5eba`  |
| 2107   | Layout 2 | `e93b8f2b5eba`  |
| 2098   | Layout 2 | `e93b8f2b5eba`  |
| 2089   | Layout 2 | `e93b8f2b5eba`  |
| 2081   | Layout 2 | `e93b8f2b5eba`  |
| 2073   | Layout 2 | `e93b8f2b5eba`  |
| 2067   | Layout 2 | `e93b8f2b5eba`  |
| 2063   | Layout 2 | `e93b8f2b5eba`  |
| 2059   | Layout 2 | `e93b8f2b5eba`  |
| 2052   | Layout 2 | `e93b8f2b5eba`  |
| 2044   | Layout 2 | `e93b8f2b5eba`  |
| 2039   | Layout 2 | `e93b8f2b5eba`  |
| 2032   | Layout 2 | `e93b8f2b5eba`  |
| 2025   | Layout 2 | `e93b8f2b5eba`  |
| 2011   | Layout 2 | `e93b8f2b5eba`  |
| 2005   | Layout 2 | `e93b8f2b5eba`  |
| 2000   | Layout 2 | `e93b8f2b5eba`  |
| 1996   | Layout 2 | `e93b8f2b5eba`  |
| 1991   | Layout 2 | `e93b8f2b5eba`  |
| 1985   | Layout 2 | `e93b8f2b5eba`  |
| 1980   | Layout 2 | `e93b8f2b5eba`  |
| 1969   | Layout 2 | `e93b8f2b5eba`  |
| 1964   | Layout 2 | `e93b8f2b5eba`  |
| 1958   | Layout 2 | `e93b8f2b5eba`  |
| 1950   | Layout 2 | `e93b8f2b5eba`  |
| 1945   | Layout 2 | `e93b8f2b5eba`  |
| 1937   | Layout 2 | `e93b8f2b5eba`  |
| 1933   | Layout 2 | `e93b8f2b5eba`  |
| 1927   | Layout 2 | `e93b8f2b5eba`  |
| 1921   | Layout 2 | `e93b8f2b5eba`  |
| 1914   | Layout 2 | `e93b8f2b5eba`  |
| 1908   | Layout 2 | `e93b8f2b5eba`  |
| 1897   | Layout 2 | `e93b8f2b5eba`  |
| 1892   | Layout 2 | `e93b8f2b5eba`  |
| 1886   | Layout 2 | `e93b8f2b5eba`  |
| 1881   | Layout 2 | `e93b8f2b5eba`  |
| 1871   | Layout 2 | `e93b8f2b5eba`  |
| 1866   | Layout 2 | `e93b8f2b5eba`  |
| 1862   | Layout 2 | `e93b8f2b5eba`  |
| 1854   | Layout 2 | `e93b8f2b5eba`  |
| 1846   | Layout 2 | `e93b8f2b5eba`  |
| 1838   | Layout 2 | `e93b8f2b5eba`  |
| 1832   | Layout 2 | `e93b8f2b5eba`  |
| 1826   | Layout 2 | `e93b8f2b5eba`  |
| 1822   | Layout 2 | `e93b8f2b5eba`  |
| 1818   | Layout 2 | `e93b8f2b5eba`  |
| 1804   | Layout 2 | `e93b8f2b5eba`  |
| 1794   | Layout 2 | `e93b8f2b5eba`  |
| 1790   | Layout 2 | `e93b8f2b5eba`  |
| 1784   | Layout 2 | `e93b8f2b5eba`  |
| 1774   | Layout 2 | `e93b8f2b5eba`  |
| 1771   | Layout 2 | `e93b8f2b5eba`  |
| 1762   | Layout 2 | `e93b8f2b5eba`  |
| 1759   | Layout 2 | `e93b8f2b5eba`  |
| 1754   | Layout 2 | `e93b8f2b5eba`  |
| 1749   | Layout 2 | `e93b8f2b5eba`  |
| 1743   | Layout 2 | `e93b8f2b5eba`  |
| 1737   | Layout 2 | `e93b8f2b5eba`  |
| 1731   | Layout 2 | `e93b8f2b5eba`  |
| 1725   | Layout 2 | `e93b8f2b5eba`  |
| 1717   | Layout 2 | `e93b8f2b5eba`  |
| 1710   | Layout 2 | `e93b8f2b5eba`  |
| 1704   | Layout 2 | `e93b8f2b5eba`  |
| 1698   | Layout 2 | `e93b8f2b5eba`  |
| 1690   | Layout 2 | `e93b8f2b5eba`  |
| 1685   | Layout 2 | `e93b8f2b5eba`  |
| 1680   | Layout 2 | `e93b8f2b5eba`  |
| 1674   | Layout 2 | `e93b8f2b5eba`  |
| 1668   | Layout 2 | `e93b8f2b5eba`  |
| 1659   | Layout 2 | `e93b8f2b5eba`  |
| 1649   | Layout 2 | `e93b8f2b5eba`  |
| 1642   | Layout 2 | `e93b8f2b5eba`  |
| 1636   | Layout 2 | `e93b8f2b5eba`  |
| 1628   | Layout 2 | `e93b8f2b5eba`  |
| 1622   | Layout 2 | `e93b8f2b5eba`  |
| 1614   | Layout 2 | `e93b8f2b5eba`  |
| 1608   | Layout 2 | `e93b8f2b5eba`  |
| 1602   | Layout 2 | `e93b8f2b5eba`  |
| 1598   | Layout 2 | `e93b8f2b5eba`  |
| 1594   | Layout 2 | `e93b8f2b5eba`  |
| 1590   | Layout 2 | `e93b8f2b5eba`  |
| 1587   | Layout 2 | `e93b8f2b5eba`  |
| 1584   | Layout 2 | `e93b8f2b5eba`  |
| 1579   | Layout 2 | `e93b8f2b5eba`  |
| 1572   | Layout 2 | `e93b8f2b5eba`  |
| 1565   | Layout 2 | `e93b8f2b5eba`  |
| 1559   | Layout 2 | `e93b8f2b5eba`  |
| 1554   | Layout 2 | `e93b8f2b5eba`  |
| 1547   | Layout 2 | `e93b8f2b5eba`  |
| 1537   | Layout 2 | `e93b8f2b5eba`  |
| 1529   | Layout 2 | `e93b8f2b5eba`  |
| 1524   | Layout 1 | `e93b8f2b5eba`  |
| 1519   | Layout 1 | `e93b8f2b5eba`  |
| 1509   | Layout 1 | `e93b8f2b5eba`  |
| 1506   | Layout 1 | `e93b8f2b5eba`  |
| 1504   | Layout 1 | `e93b8f2b5eba`  |
| 1500   | Layout 1 | `e93b8f2b5eba`  |
| 1493   | Layout 1 | `e93b8f2b5eba`  |
| 1489   | Layout 1 | `e93b8f2b5eba`  |
| 1485   | Layout 1 | `e93b8f2b5eba`  |
| 1481   | Layout 1 | `e93b8f2b5eba`  |
| 1474   | Layout 1 | `e93b8f2b5eba`  |
| 1466   | Layout 1 | `e93b8f2b5eba`  |
| 1462   | Layout 1 | `e93b8f2b5eba`  |
| 1459   | Layout 1 | `e93b8f2b5eba`  |
| 1453   | Layout 1 | `e93b8f2b5eba`  |
| 1450   | Layout 1 | `e93b8f2b5eba`  |
| 1445   | Layout 1 | `e93b8f2b5eba`  |
| 1439   | Layout 1 | `e93b8f2b5eba`  |
| 1433   | Layout 1 | `e93b8f2b5eba`  |
| 1430   | Layout 1 | `e93b8f2b5eba`  |
| 1426   | Layout 1 | `e93b8f2b5eba`  |
| 1421   | Layout 1 | `e93b8f2b5eba`  |
| 1417   | Layout 1 | `e93b8f2b5eba`  |
| 1416   | Layout 1 | `e93b8f2b5eba`  |
| 1409   | Layout 1 | `e93b8f2b5eba`  |
| 1405   | Layout 1 | `e93b8f2b5eba`  |
| 1401   | Layout 1 | `e93b8f2b5eba`  |
| 1396   | Layout 1 | `e93b8f2b5eba`  |
| 1391   | Layout 1 | `e93b8f2b5eba`  |
| 1390   | Layout 1 | `e93b8f2b5eba`  |
| 1386   | Layout 1 | `e93b8f2b5eba`  |
| 1381   | Layout 1 | `e93b8f2b5eba`  |
| 1379   | Layout 1 | `e93b8f2b5eba`  |
| 1372   | Layout 1 | `e93b8f2b5eba`  |
| 1366   | Layout 1 | `e93b8f2b5eba`  |
| 1364   | Layout 1 | `e93b8f2b5eba`  |
| 1363   | Layout 1 | `e93b8f2b5eba`  |
| 1360   | Layout 1 | `e93b8f2b5eba`  |
| 1358   | Layout 1 | `e93b8f2b5eba`  |
| 1355   | Layout 1 | `e93b8f2b5eba`  |
| 1351   | Layout 1 | `e93b8f2b5eba`  |
| 1348   | Layout 1 | `e93b8f2b5eba`  |
| 1346   | Layout 1 | `e93b8f2b5eba`  |
| 1341   | Layout 1 | `e93b8f2b5eba`  |
| 1340   | Layout 1 | `e93b8f2b5eba`  |
| 1338   | Layout 1 | `e93b8f2b5eba`  |
| 1335   | Layout 1 | `e93b8f2b5eba`  |
| 1333   | Layout 1 | `e93b8f2b5eba`  |
| 1329   | Layout 1 | `e93b8f2b5eba`  |
| 1327   | No file  | `e93b8f2b5eba`  |
| 1324   | No file  | `e93b8f2b5eba`  |
| 1321   | No file  | `e93b8f2b5eba`  |
| 1319   | No file  | `e93b8f2b5eba`  |
| 1318   | No file  | `e93b8f2b5eba`  |
| 1316   | No file  | `e93b8f2b5eba`  |
| 1313   | No file  | `e93b8f2b5eba`  |
| 1311   | Layout 1 | `e93b8f2b5eba`  |
| 1309   | Layout 1 | `e93b8f2b5eba`  |
| 1304   | Layout 1 | `e93b8f2b5eba`  |
| 1292   | Layout 1 | `e93b8f2b5eba`  |
| 1286   | Layout 1 | `e93b8f2b5eba`  |
| 1280   | Layout 1 | `e93b8f2b5eba`  |
| 1276   | Layout 1 | `e93b8f2b5eba`  |
| 1267   | Layout 1 | `e93b8f2b5eba`  |
| 1261   | Layout 1 | `e93b8f2b5eba`  |
| 1256   | Layout 1 | `e93b8f2b5eba`  |
| 1250   | Layout 1 | `e93b8f2b5eba`  |
| 1246   | Layout 1 | `e93b8f2b5eba`  |
| 1239   | No file  | `e93b8f2b5eba`  |
| 1230   | No file  | `e93b8f2b5eba`  |
| 1226   | No file  | `e93b8f2b5eba`  |
| 1220   | No file  | `e93b8f2b5eba`  |
| 1217   | No file  | `e93b8f2b5eba`  |
| 1211   | No file  | `e93b8f2b5eba`  |
| 1210   | No file  | `e93b8f2b5eba`  |
| 1208   | No file  | `e93b8f2b5eba`  |
| 1203   | No file  | `e93b8f2b5eba`  |
| 1197   | No file  | `e93b8f2b5eba`  |
| 1194   | No file  | `e93b8f2b5eba`  |
| 1192   | No file  | `e93b8f2b5eba`  |
| 1187   | No file  | `e93b8f2b5eba`  |
| 1183   | No file  | `e93b8f2b5eba`  |
| 1177   | No file  | `e93b8f2b5eba`  |
| 1173   | No file  | `e93b8f2b5eba`  |
| 1167   | No file  | `e93b8f2b5eba`  |
| 1164   | No file  | `e93b8f2b5eba`  |
| 1156   | No file  | `e93b8f2b5eba`  |
| 1149   | No file  | `e93b8f2b5eba`  |
| 1144   | No file  | `e93b8f2b5eba`  |
| 1137   | No file  | `e93b8f2b5eba`  |
| 1132   | No file  | `e93b8f2b5eba`  |
| 1127   | No file  | `e93b8f2b5eba`  |
| 1122   | No file  | `e93b8f2b5eba`  |
| 1118   | No file  | `e93b8f2b5eba`  |
| 1114   | No file  | `e93b8f2b5eba`  |
| 1109   | No file  | `e93b8f2b5eba`  |
| 1102   | No file  | `e93b8f2b5eba`  |
| 1096   | No file  | `e93b8f2b5eba`  |
| 1088   | No file  | `e93b8f2b5eba`  |
| 1081   | No file  | `e93b8f2b5eba`  |
| 1076   | No file  | `e93b8f2b5eba`  |
| 1069   | No file  | `e93b8f2b5eba`  |
| 1064   | No file  | `e93b8f2b5eba`  |
| 1058   | No file  | `e93b8f2b5eba`  |
| 1051   | No file  | `e93b8f2b5eba`  |
| 1044   | No file  | `e93b8f2b5eba`  |
| 1036   | No file  | `e93b8f2b5eba`  |
| 1026   | No file  | `e93b8f2b5eba`  |
| 1016   | No file  | `e93b8f2b5eba`  |
| 1009   | No file  | `e93b8f2b5eba`  |
| 1005   | No file  | `e93b8f2b5eba`  |
| 1000   | No file  | `e93b8f2b5eba`  |
| 998    | No file  | `e93b8f2b5eba`  |
| 990    | No file  | `e93b8f2b5eba`  |
| 979    | No file  | `e93b8f2b5eba`  |
| 972    | No file  | `e93b8f2b5eba`  |
| 963    | No file  | `e93b8f2b5eba`  |
| 955    | No file  | `e93b8f2b5eba`  |
| 946    | No file  | `e93b8f2b5eba`  |
| 938    | No file  | `e93b8f2b5eba`  |
| 927    | No file  | `e93b8f2b5eba`  |
| 911    | No file  | `e93b8f2b5eba`  |
| 904    | No file  | `e93b8f2b5eba`  |
| 899    | No file  | `e93b8f2b5eba`  |
| 894    | No file  | `e93b8f2b5eba`  |
| 885    | No file  | `e93b8f2b5eba`  |
| 879    | No file  | `e93b8f2b5eba`  |
| 872    | No file  | `e93b8f2b5eba`  |
| 864    | No file  | `e93b8f2b5eba`  |
| 855    | No file  | `e93b8f2b5eba`  |
| 853    | No file  | `e93b8f2b5eba`  |
| 845    | No file  | `e93b8f2b5eba`  |
| 837    | No file  | `e93b8f2b5eba`  |
| 829    | No file  | `e93b8f2b5eba`  |
| 822    | No file  | `e93b8f2b5eba`  |
| 814    | No file  | `e93b8f2b5eba`  |
| 805    | No file  | `e93b8f2b5eba`  |
| 794    | No file  | `e93b8f2b5eba`  |
| 787    | No file  | `e93b8f2b5eba`  |
| 780    | No file  | `e93b8f2b5eba`  |
| 771    | No file  | `e93b8f2b5eba`  |
| 760    | No file  | `e93b8f2b5eba`  |
| 748    | No file  | `e93b8f2b5eba`  |
| 741    | No file  | `e93b8f2b5eba`  |
| 736    | No file  | `e93b8f2b5eba`  |
| 731    | No file  | `e93b8f2b5eba`  |
| 723    | No file  | `e93b8f2b5eba`  |
| 711    | No file  | `e93b8f2b5eba`  |
| 707    | No file  | `e93b8f2b5eba`  |
| 697    | No file  | `e93b8f2b5eba`  |
| 689    | No file  | `e93b8f2b5eba`  |
| 683    | No file  | `e93b8f2b5eba`  |
| 678    | No file  | `e93b8f2b5eba`  |
| 670    | No file  | `e93b8f2b5eba`  |
| 661    | No file  | `e93b8f2b5eba`  |
| 656    | No file  | `e93b8f2b5eba`  |
| 652    | No file  | `e93b8f2b5eba`  |
| 643    | No file  | `e93b8f2b5eba`  |
| 637    | No file  | `e93b8f2b5eba`  |
| 630    | No file  | `e93b8f2b5eba`  |
| 627    | No file  | `e93b8f2b5eba`  |
| 621    | No file  | `e93b8f2b5eba`  |
| 617    | No file  | `e93b8f2b5eba`  |
| 615    | No file  | `e93b8f2b5eba`  |
| 606    | No file  | `e93b8f2b5eba`  |
| 599    | No file  | `e93b8f2b5eba`  |
| 592    | No file  | `e93b8f2b5eba`  |
| 586    | No file  | `e93b8f2b5eba`  |
| 577    | No file  | `e93b8f2b5eba`  |
| 569    | No file  | `e93b8f2b5eba`  |
| 561    | No file  | `e93b8f2b5eba`  |
| 554    | No file  | `e93b8f2b5eba`  |
| 542    | No file  | `e93b8f2b5eba`  |
| 532    | No file  | `e93b8f2b5eba`  |
| 531    | No file  | `e93b8f2b5eba`  |
| 526    | No file  | `e93b8f2b5eba`  |
| 521    | No file  | `e93b8f2b5eba`  |
| 517    | No file  | `e93b8f2b5eba`  |
| 510    | No file  | `e93b8f2b5eba`  |
| 508    | No file  | `e93b8f2b5eba`  |
| 504    | No file  | `e93b8f2b5eba`  |
| 497    | No file  | `e93b8f2b5eba`  |
| 491    | No file  | `e93b8f2b5eba`  |
| 485    | No file  | `e93b8f2b5eba`  |
| 478    | No file  | `e93b8f2b5eba`  |
| 472    | No file  | `e93b8f2b5eba`  |
| 466    | No file  | `e93b8f2b5eba`  |
| 457    | No file  | `e93b8f2b5eba`  |
| 452    | No file  | `e93b8f2b5eba`  |
| 449    | No file  | `e93b8f2b5eba`  |
| 435    | No file  | `e93b8f2b5eba`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                  |
| ------------------------- | -------- | ----------------------------------------------------- |
| `itemsubgroupoffset.dbss` | Required | Maps subgroup key to byte offset and record byte count |
| `languagedata_en.loc`     | Optional | Item names, LOC type 0 at `str_id1=item_id`           |

All multi-byte values are little-endian unless noted otherwise.

## Layout 3

### File Layout

| Offset  | Type                           | Field         | Notes                                                  |
| ------- | ------------------------------ | ------------- | ------------------------------------------------------ |
| `+0x00` | u32                            | record_count  | Number of subgroups; `16,690` on the 2026-09-27 client |
| `+0x04` | Subgroup Record[record_count]  | record_stream | Variable-length records, packed back-to-back           |

Sorted by `data_offset`, the offset rows cover every byte from `+0x04` to EOF with no gaps or overlaps.

### Subgroup Record (variable: 20 bytes + entries)

| Offset  | Type                    | Field        | Notes                                                          |
| ------- | ----------------------- | ------------ | -------------------------------------------------------------- |
| `+0x00` | u32                     | subgroup_key | Equals the offset row `record_id` on every record; `1309` to `4100000000` on client 3537 |
| `+0x04` | str8                    | item_list_text | Empty on every record, see Field Names |
| `item_list_text+0x00` | i32         | total_percent   | `0` on every record, see Field Names |
| `item_list_text+0x04` | u32         | entry_count  | Number of entries. `1`-`11,560`, never `0` (client 3537)       |
| `item_list_text+0x08` | Item Entry[entry_count] | entries | See Item Entry                                          |

With both texts empty, `20 + 135 * entry_count` equals the offset row `data_size` on all 17,027 records of client 3537.

### Item Entry (variable: 135 bytes + condition text)

103,797 entries on client 3537, which the counts below come from. Most set only `item_key` and `price_option`. Field Names has the source of each name.

| Offset  | Type      | Field      | Notes                                                                  |
| ------- | --------- | ---------- | ---------------------------------------------------------------------- |
| `+0x00` | u32       | item_key   | `(enchant_level << 24) \| item_id`, the same packing as the `itemenchant.dbss` key; see `item_key` Packing |
| `+0x04` | u32       | select_rate | `0` on every entry. The drop weight, which only the server has        |
| `+0x08` | str16     | condition  | Empty on every entry                                                   |
| `condition+0x00` | u8        | do_pet_add_drop | `1` on one entry (subgroup 4181, item 65741), else `0` |
| `condition+0x01` | u8        | do_sechi_add_drop | `1` on the 247 entries of subgroups 54001 and 55000, else `0`          |
| `condition+0x02` | i64       | min_count  | `-1` on 21,199 entries (subgroups 32xxx, 50xxx to 52xxx, 54001, 55xxx and 1300001), else `0`. See Field Names |
| `condition+0x0A` | i64       | max_count  | Same as `min_count` on every entry                                     |
| `condition+0x12` | i32       | intimacy_variation | Amity change of the purchase: `0` on 102,876 entries, negative on 921 (`-200` on 426, then `-370`, `-470`, `-50`, `-25`, `-100`, `-500`, `-300` and a few others) |
| `condition+0x16` | i64       | exploration_point | `2` or `4` on the 247 entries of subgroups 54001 and 55000, else `0`. In 55000 `4` is every packaged dried fish, `2` everything else |
| `condition+0x1E` | u8        | is_apply_random_price | `1` on 794 entries, else `0`                                |
| `condition+0x1F` | i32       | rent_time  | `1`, `2` or `3` on three entries, else `0`                             |
| `condition+0x23` | u32       | price_option | The item's price in this list, in millionths of its [itemenchant.dbss](itemenchant_dbss.md) price (Shop Prices): `1,000,000` on 102,941 entries, 226 below and 383 above it (up to `9,000,000`), and `0` on the 247 trade goods entries. Unaligned |
| `condition+0x27` | u8        | is_trade             | `1` on the 247 entries of subgroups 54001 and 55000, else `0`. Marks the entries of `TradeItemGroup_Table` |
| `condition+0x28` | u8        | is_buy_item | Same as `is_trade`                                        |
| `condition+0x29` | u8        | is_selling_item | `0` on every entry                                                |
| `condition+0x2A` | u8        | is_individual        | `0` on every entry. `1` when the sheet sets `MaxSellCount` |
| `condition+0x2B` | i64       | need_amount_for_stock | Stock at which the price is 100% (`1800` for Pepper Crate). Set on the 247 trade goods entries only, as are the next four fields and `get_exp_rate`. See Trade Goods Stock |
| `condition+0x33` | i64       | min_remain_amount_for_stock | Lowest stock: 30%, 65%, 75%, 85% or 95% of `need_amount_for_stock` (`1350` for Pepper Crate) |
| `condition+0x3B` | i64       | max_remain_amount_for_stock | Highest stock: 130% of `need_amount_for_stock` in 55000 (`2340` for Pepper Crate), 110% on the one entry of 54001 |
| `condition+0x43` | i64       | varied_amount_per_tick_for_stock | Stock change per tick (`117` for Pepper Crate, `-78` for Garlic Crate). The sign alternates +, - down the entries sorted by item ID |
| `condition+0x4B` | i64       | trading_count_unit_for_stock | Stock change that moves the price by 1%, always 1% of `need_amount_for_stock` (`18` for Pepper Crate) |
| `condition+0x53` | i64       | max_count_of_buy_from_npc_for_stock | Always `0` |
| `condition+0x5B` | i64       | reverse_amount_for_stock | Always `0` |
| `condition+0x63` | i64       | min_steady_amount_for_stock | Always `0` |
| `condition+0x6B` | i64       | max_steady_amount_for_stock | Always `0` |
| `condition+0x73` | u32       | get_exp_rate | EXP rate of the trade good (`640000` for Pepper Crate), `1,000,000` at most. Unaligned |

### `itemsubgroupoffset.dbss`

Standard PABR offset companion with 12-byte rows, read by `parse_pabr_u32_offset_rows` (`handlers/_common/pabr_offset.py`).

| Offset      | Type                     | Field              | Notes                                      |
| ----------- | ------------------------ | ------------------ | ------------------------------------------ |
| `+0x00`     | char[4]                  | magic              | ASCII `PABR`                               |
| `+0x04`     | u32                      | record_count       | Equals `itemsubgroup.dbss` `record_count`  |
| `+0x08`     | Offset Row[record_count] | rows               | See Offset Row                             |
| `rows+0x00` | String Table             | string_table       | See String Table                           |
| `string_table+0x00` | u32              | end_of_rows        | Equals `8 + count * 12` (`204,332` on client 3537) |
| `string_table+0x04` | u32              | zero               | Always `0`                                 |

### String Table (variable: 4 bytes + strings)

The offset file ends with an empty PABR string table, as
[`itemenchantoffset.dbss`](itemenchant_dbss.md) does.

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                               |
| ------- | ---- | ----------- | --------------------------------------------------- |
| `+0x00` | u32  | record_id   | Subgroup key; equals the record's `subgroup_key`    |
| `+0x04` | u32  | data_offset | Absolute offset of the record, at its inline key    |
| `+0x08` | u32  | data_size   | Record byte count, `20 + 135 * entry_count`         |

Client 3537 has four subgroup keys above `65535`: 1300001, 10000000, 100000000 and 4100000000, each the key of an [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) group of the same number.

## Layout 2

The subgroup key is a u16 in the record and in the index, so no key is above
`65535`. The Item Entry is the same as in Layout 3. 16,826 of the 16,864
subgroups of client 3482 hold the same entries byte for byte on client 3537;
the other 38 changed items.

### Subgroup Record (variable: 18 bytes + entries)

| Offset  | Type                    | Field        | Notes                                     |
| ------- | ----------------------- | ------------ | ----------------------------------------- |
| `+0x00` | u16                     | subgroup_key | `1309`-`65535` (client 3482)              |
| `+0x02` | str8                    | item_list_text |                                           |
| `item_list_text+0x00` | i32         | total_percent   |                                     |
| `item_list_text+0x04` | u32         | entry_count  |                                           |
| `item_list_text+0x08` | Item Entry[entry_count] | entries |                                    |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                       |
| ------- | ---- | ----------- | ------------------------------------------- |
| `+0x00` | u16  | record_id   |                                             |
| `+0x02` | u32  | data_offset |                                             |
| `+0x06` | u32  | data_size   | Record byte count, `18 + 135 * entry_count` |

`end_of_rows` equals `8 + count * 10` (`166,908` on the 2026-09-27 client).

## Layout 1

The Item Entry has no `do_sechi_add_drop`, so it is one byte shorter. Only
the Item Entry differs from Layout 2.

### Item Entry (variable: 134 bytes + condition text)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | item_key | |
| `+0x04` | u32 | select_rate | |
| `+0x08` | str16 | condition | |
| `condition+0x00` | u8 | do_pet_add_drop | |
| `condition+0x01` | i64 | min_count | |
| `condition+0x09` | i64 | max_count | |
| `condition+0x11` | i32 | intimacy_variation | |
| `condition+0x15` | i64 | exploration_point | |
| `condition+0x1D` | u8 | is_apply_random_price | |
| `condition+0x1E` | i32 | rent_time | |
| `condition+0x22` | u32 | price_option | |
| `condition+0x26` | u8 | is_trade             | |
| `condition+0x27` | u8 | is_buy_item | |
| `condition+0x28` | u8 | is_selling_item | |
| `condition+0x29` | u8 | is_individual        | |
| `condition+0x2A` | i64 | need_amount_for_stock | |
| `condition+0x32` | i64 | min_remain_amount_for_stock | |
| `condition+0x3A` | i64 | max_remain_amount_for_stock | |
| `condition+0x42` | i64 | varied_amount_per_tick_for_stock | |
| `condition+0x4A` | i64 | trading_count_unit_for_stock | |
| `condition+0x52` | i64 | max_count_of_buy_from_npc_for_stock | |
| `condition+0x5A` | i64 | reverse_amount_for_stock | |
| `condition+0x62` | i64 | min_steady_amount_for_stock | |
| `condition+0x6A` | i64 | max_steady_amount_for_stock | |
| `condition+0x72` | u32 | get_exp_rate | |

## `item_key` Packing

```text
item_id = item_key & 0xFFFFFF
enchant_level = item_key >> 24
```

`enchant_level` is `0` on 95,166 entries and `1`-`20` on the other 2,642: the entry hands out the item at that enhancement level. All 2,642 non-zero keys exist as `itemenchant.dbss` keys, and the levels fit the items: Manos Necklace at `1`-`5` (PRI to PEN), Kzarka Longsword at `15`, Blackstar Helmet at `19` (TET), Dim Tree Spirit's Armor at `20` (PEN).

## Shop Prices

An NPC shop sells an item for `trunc(price_option / 1,000,000 x buy_price)` and buys one for `trunc(price_option / 1,000,000 x sell_price)`, with `buy_price` and `sell_price` from the item's [itemenchant.dbss](itemenchant_dbss.md) block. I checked this in the game code of client 1784.

`price_option` is not a drop weight. The weights (`SelectRate_0` to `SelectRate_2`) are server-only columns of the same sheet, and `select_rate` is `0` on every entry (Field Names).

## Trade Goods Stock

The trade goods of subgroups 54001 and 55000 are priced by stock. The comment columns of their sheet give the rule: `trading_count_unit_for_stock` is the stock change for a 1% price change, so the price runs between these two limits, which match the sheet's own maximum and minimum on all 271 rows:

```text
highest price % = 100 + (need_amount_for_stock - min_remain_amount_for_stock) / trading_count_unit_for_stock
lowest price %  = 100 - (max_remain_amount_for_stock - need_amount_for_stock) / trading_count_unit_for_stock
```

Pepper Crate (`1800`, `1350`, `2340`, `18`) runs from 70% to 125%, Ancient Gold Coin (`900`, `270`, `1170`, `9`) from 70% to 170%.

## Notes

- Worker production subgroups use one entry shape only: `enchant_level=0`, `price_option=1,000,000`, every other field zero (815 entries in 364 subgroups). 278 of their 281 distinct item IDs have an English LOC type 0 name; 4016, 4017 and 4415 have none.
- Subgroup 55000 (246 entries) lists trade goods: crates such as Pepper Crate (7401) and Garlic Crate (7402), packaged dried fish such as Packaged Dried Dace (55947), and items such as Mansha Goblin Mask (55026), and 54001 holds one entry (item 55151). They are the only subgroups that set `exploration_point`, the stock fields and `get_exp_rate`, and the only ones with a `price_option` of `0`.
- The largest subgroups are 52001 (11,560 entries), 32001 (707) and 52003 (391).
- The 36 subgroup keys that `plantzone.dbss` zones reach but this index lacks (41208-41212, 43183-43195, 44059, 44060, 44860-44874, 45018) have no record in `bartersubgroup.bss` or `limiteditemsubgroup.bss` either (45018 matches bytes in `limiteditemsubgroup.bss` only inside unrelated rows). They are item exchange keys, not subgroup keys: each exchange's drop key is an [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) group, which lists the subgroups (see [`plantexchangegroup.bss` Field Names](../bss/plantexchangegroup_bss.md#field-names)). 44059 and 44060 are also group IDs themselves, pointing at subgroups 42339 and 42340 (client 3464).

## Field Names

The entry fields are named from two sources. The 2016 client (build of 2016-01-11) ships with debug symbols, and its `gc::ItemGroupValue` holds `_itemKey`, `_selectRate`, a condition, `_isPetAddDrop`, `_minCount` (i64), `_maxCount` (i64), `_intimacy`, `_explorationExperience`, `_isApplyRandomPrice`, four more flags (`_isTrade`, `_doSellToNpc`, `_doBuyFromNpc`, `_isIndividual`), nine i64 stock fields (`_needAmountForStock`, `_minRemainAmountForStock`, `_maxRemainAmountForStock`, `_variedAmountPerTickForStock`, `_tradingCountUnitForStock`, `_maxCountOfBuyFromNpcForStock`, `_reverseAmountForStock`, `_minSteadyAmountForStock`, `_maxSteadyAmountForStock`) and `_experience`.

The record fields are named from the 2016 `gc::ItemSubGroupStaticStatus`: `_key`, the entry list, `_itemListText` (an 8-bit string) and `_totalPercent` (an int). The decompiled version 1784 server code and the game code of client 1784 read the record into a struct of the same order: the key, an 8-bit string into the member after the list, a u32 into the one after it, then the entries. Both are empty in every record of clients 1246 to 3561. Earlier versions of this doc called them `unknown_text`, read as a str16, and `unknown_text_00`.

The names and meanings come from the developer sheets of client 1784, joined on subgroup, item and enchant level. `ItemSubGroup_Table` sits in one workbook per use (shops, drops, house crafting, quest rewards and more). The trade goods are in `TradeItemGroup_Table`. A `%` before a column name marks it server-only: the sheet compiler leaves it out of the client's file.

| Field                 | `ItemSubGroup_Table` column | Client 1784 rows  | Client 3537 rows |
| --------------------- | --------------------------- | ----------------- | ---------------- |
| price_option          | `PriceOption`               | 49,666 of 49,666  | 46,103 of 46,113 |
| intimacy_variation    | `IntimacyVariation`         | 49,665 of 49,666  | 46,112 of 46,113 |
| is_apply_random_price | `ApplyRandomPrice`          | 49,654 of 49,666  | 46,103 of 46,113 |
| rent_time             | `RentTime`                  | 49,666 of 49,666  | 46,113 of 46,113 |
| do_pet_add_drop       | `DoPetAddDrop`              | 49,666 of 49,666  | 46,113 of 46,113 |

`select_rate`, `condition` and `do_sechi_add_drop` are the columns `SelectRate`, `Condition` and `DoSechiAddDrop`, checked in the game code of client 1784. `DoSechiAddDrop` defaults to `1`. The code that loads `TradeItemGroup_Table` does not read that column, so the trade goods keep the `1`.

`%SelectRate_0` differs from `PriceOption` on 14,298 of the client 1784 rows, and the file holds `PriceOption` on every one of them. The `ApplyRandomPrice` misses are rows of subgroup 64037, where the sheet counts up from `2` and the file holds `1`.

| Field                            | `TradeItemGroup_Table` column            |
| -------------------------------- | ---------------------------------------- |
| exploration_point                | `ExplorationPoint`                       |
| need_amount_for_stock            | `NeedAmountForStock`                     |
| min_remain_amount_for_stock      | `MinRemainAmountForStock`                |
| max_remain_amount_for_stock      | `MaxRemainAmountForStock`                |
| varied_amount_per_tick_for_stock | `VariedAmountPerTickForStock`            |
| trading_count_unit_for_stock     | a comment column, "stock change (1% price change)" |
| get_exp_rate                     | `GetExpRate`                             |
| is_buy_item                      | `isBuyItem`                              |
| is_selling_item                  | `isSellingItem`                          |
| max_count_of_buy_from_npc_for_stock | `MaxSellCount`                        |

The first seven match on all 271 trade goods rows of client 1784 and all 247 of client 3537. The last three, and the two flags no column holds, are checked in the game code of client 1784: `is_trade` is set to `1` for every row of `TradeItemGroup_Table`, and `is_individual` to `1` when `MaxSellCount` is above `0`. The two take their names from the 2016 struct, whose four flags after `_isApplyRandomPrice` stand in the same places: `_isTrade`, the two for buying and selling, `_isIndividual`. Earlier versions of this doc called them `unknown_condition_27` and `unknown_condition_2a`. The nine i64 stock members of the 2016 struct fill `condition+0x2B` to `condition+0x72` in their member order, and `_experience` is the u32 after them. The four that are always `0` are named by that order. The sheet has `%ReverseAmountForStock`, `%MinSteadyAmountForStock` and `%MaxSteadyAmountForStock` as server-only columns, which fits the zeros.

`min_count` and `max_count` sit where the 2016 struct has `_minCount` and `_maxCount`, just before `_intimacy`. The `ItemSubGroup_Table` of the version 519 server emulator has `-1` in `MinCount_0` and `MaxCount_0` on 6,720 rows where this file does too (client 3464). Where that sheet has a count (`1`, `20` to `40` ...) this file stores `0`: the version 1784 server sheets mark both columns server-only.
