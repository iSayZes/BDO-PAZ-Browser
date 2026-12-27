# `itemsubgroup.dbss` Format

## Purpose

Item subgroups: named lists of items that other tables hand out as a group. Each record is one subgroup key followed by its item entries. Worker production reaches it through [`plantexchangegroup.bss`](../bss/plantexchangegroup_bss.md) (`exchange_key`), its `itemexchangesource.bss` exchange and that exchange's [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) drop groups; NPC shops and trade managers reach theirs through [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) groups; the other subgroups belong to tables not decoded yet (drops, boxes, trade goods). `itemsubgroupoffset.dbss` is required to address the variable-length records.

The record header and the item ID position match [iDevelopThings/bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor) (`FORMATS.md`, "Worker-production item tables"), which leaves the rest of each entry unmapped. Their "0-100 items" range does not hold: subgroup 52001 has 11,560 entries.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes      | Records                                    | Row bytes |
| ------ | -------------- | ------------------------- | ---------- | ------------------------------------------ | --------- |
| 3      | 3537 and later | `itemsubgroup.dbss`       | 14,414,104 | 104,236 Item Entry, 17,112 Subgroup Record | 135       |
| 3      | 3537 and later | `itemsubgroupoffset.dbss` | 205,364    | 17,112 Offset Row                          | 12        |
| 2      | 1529 to 3483   | `itemsubgroup.dbss`       | 13,963,261 | 101,183 Item Entry, 16,864 Subgroup Record | 135       |
| 2      | 1529 to 3483   | `itemsubgroupoffset.dbss` | 168,660    | 16,864 Offset Row                          | 10        |
| 1      | 1246 to 1524   | `itemsubgroup.dbss`       | 6,171,068  | 44,930 Item Entry, 8,358 Subgroup Record   | 134       |
| 1      | 1246 to 1524   | `itemsubgroupoffset.dbss` | 83,600     | 8,358 Offset Row                           | 10        |

| Layout | File                      | Known                | Unknown          |
| ------ | ------------------------- | -------------------- | ---------------- |
| 3      | `itemsubgroup.dbss`       | 14,000,288 B (97.1%) | 413,816 B (2.9%) |
| 3      | `itemsubgroupoffset.dbss` | 205,356 B (100.0%)   | 8 B (0.0%)       |
| 2      | `itemsubgroup.dbss`       | 13,558,527 B (97.1%) | 404,734 B (2.9%) |
| 2      | `itemsubgroupoffset.dbss` | 168,652 B (100.0%)   | 8 B (0.0%)       |
| 1      | `itemsubgroup.dbss`       | 5,980,912 B (96.9%)  | 190,156 B (3.1%) |
| 1      | `itemsubgroupoffset.dbss` | 83,592 B (100.0%)    | 8 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `79784af743c6`  |
| 3537   | Layout 3 | `79784af743c6`  |
| 3483   | Layout 2 | `79784af743c6`  |
| 3482   | Layout 2 | `79784af743c6`  |
| 3474   | Layout 2 | `79784af743c6`  |
| 3473   | Layout 2 | `79784af743c6`  |
| 3464   | Layout 2 | `79784af743c6`  |
| 3458   | Layout 2 | `79784af743c6`  |
| 3454   | Layout 2 | `79784af743c6`  |
| 3444   | Layout 2 | `79784af743c6`  |
| 3435   | Layout 2 | `79784af743c6`  |
| 3426   | Layout 2 | `79784af743c6`  |
| 3418   | Layout 2 | `79784af743c6`  |
| 3412   | Layout 2 | `79784af743c6`  |
| 3402   | Layout 2 | `79784af743c6`  |
| 3396   | Layout 2 | `79784af743c6`  |
| 3387   | Layout 2 | `79784af743c6`  |
| 3381   | Layout 2 | `79784af743c6`  |
| 3373   | Layout 2 | `79784af743c6`  |
| 3364   | Layout 2 | `79784af743c6`  |
| 3356   | Layout 2 | `79784af743c6`  |
| 3349   | Layout 2 | `79784af743c6`  |
| 3342   | Layout 2 | `79784af743c6`  |
| 3335   | Layout 2 | `79784af743c6`  |
| 3326   | Layout 2 | `79784af743c6`  |
| 3321   | Layout 2 | `79784af743c6`  |
| 3314   | Layout 2 | `79784af743c6`  |
| 3303   | Layout 2 | `79784af743c6`  |
| 3302   | Layout 2 | `79784af743c6`  |
| 3293   | Layout 2 | `79784af743c6`  |
| 3283   | Layout 2 | `79784af743c6`  |
| 3275   | Layout 2 | `79784af743c6`  |
| 3267   | Layout 2 | `79784af743c6`  |
| 3258   | Layout 2 | `79784af743c6`  |
| 3251   | Layout 2 | `79784af743c6`  |
| 3242   | Layout 2 | `79784af743c6`  |
| 3235   | Layout 2 | `79784af743c6`  |
| 3229   | Layout 2 | `79784af743c6`  |
| 3212   | Layout 2 | `79784af743c6`  |
| 3203   | Layout 2 | `79784af743c6`  |
| 3193   | Layout 2 | `79784af743c6`  |
| 3186   | Layout 2 | `79784af743c6`  |
| 3177   | Layout 2 | `79784af743c6`  |
| 3169   | Layout 2 | `79784af743c6`  |
| 3158   | Layout 2 | `79784af743c6`  |
| 3151   | Layout 2 | `79784af743c6`  |
| 3144   | Layout 2 | `79784af743c6`  |
| 3133   | Layout 2 | `79784af743c6`  |
| 3125   | Layout 2 | `79784af743c6`  |
| 3118   | Layout 2 | `79784af743c6`  |
| 3111   | Layout 2 | `79784af743c6`  |
| 3103   | Layout 2 | `79784af743c6`  |
| 3095   | Layout 2 | `79784af743c6`  |
| 3086   | Layout 2 | `79784af743c6`  |
| 3072   | Layout 2 | `79784af743c6`  |
| 3062   | Layout 2 | `79784af743c6`  |
| 3052   | Layout 2 | `79784af743c6`  |
| 3045   | Layout 2 | `79784af743c6`  |
| 3037   | Layout 2 | `79784af743c6`  |
| 3030   | Layout 2 | `79784af743c6`  |
| 3021   | Layout 2 | `79784af743c6`  |
| 3012   | Layout 2 | `79784af743c6`  |
| 3002   | Layout 2 | `79784af743c6`  |
| 2995   | Layout 2 | `79784af743c6`  |
| 2987   | Layout 2 | `79784af743c6`  |
| 2978   | Layout 2 | `79784af743c6`  |
| 2970   | Layout 2 | `79784af743c6`  |
| 2959   | Layout 2 | `79784af743c6`  |
| 2951   | Layout 2 | `79784af743c6`  |
| 2942   | Layout 2 | `79784af743c6`  |
| 2935   | Layout 2 | `79784af743c6`  |
| 2932   | Layout 2 | `79784af743c6`  |
| 2923   | Layout 2 | `79784af743c6`  |
| 2919   | Layout 2 | `79784af743c6`  |
| 2907   | Layout 2 | `79784af743c6`  |
| 2900   | Layout 2 | `79784af743c6`  |
| 2891   | Layout 2 | `79784af743c6`  |
| 2882   | Layout 2 | `79784af743c6`  |
| 2872   | Layout 2 | `79784af743c6`  |
| 2863   | Layout 2 | `79784af743c6`  |
| 2855   | Layout 2 | `79784af743c6`  |
| 2849   | Layout 2 | `79784af743c6`  |
| 2844   | Layout 2 | `79784af743c6`  |
| 2834   | Layout 2 | `79784af743c6`  |
| 2825   | Layout 2 | `79784af743c6`  |
| 2819   | Layout 2 | `79784af743c6`  |
| 2811   | Layout 2 | `79784af743c6`  |
| 2803   | Layout 2 | `79784af743c6`  |
| 2794   | Layout 2 | `79784af743c6`  |
| 2783   | Layout 2 | `79784af743c6`  |
| 2774   | Layout 2 | `79784af743c6`  |
| 2765   | Layout 2 | `79784af743c6`  |
| 2756   | Layout 2 | `79784af743c6`  |
| 2750   | Layout 2 | `79784af743c6`  |
| 2743   | Layout 2 | `79784af743c6`  |
| 2736   | Layout 2 | `79784af743c6`  |
| 2726   | Layout 2 | `79784af743c6`  |
| 2717   | Layout 2 | `79784af743c6`  |
| 2709   | Layout 2 | `79784af743c6`  |
| 2703   | Layout 2 | `79784af743c6`  |
| 2695   | Layout 2 | `79784af743c6`  |
| 2684   | Layout 2 | `79784af743c6`  |
| 2672   | Layout 2 | `79784af743c6`  |
| 2665   | Layout 2 | `79784af743c6`  |
| 2657   | Layout 2 | `79784af743c6`  |
| 2649   | Layout 2 | `79784af743c6`  |
| 2644   | Layout 2 | `79784af743c6`  |
| 2637   | Layout 2 | `79784af743c6`  |
| 2629   | Layout 2 | `79784af743c6`  |
| 2619   | Layout 2 | `79784af743c6`  |
| 2612   | Layout 2 | `79784af743c6`  |
| 2606   | Layout 2 | `79784af743c6`  |
| 2602   | Layout 2 | `79784af743c6`  |
| 2601   | Layout 2 | `79784af743c6`  |
| 2592   | Layout 2 | `79784af743c6`  |
| 2583   | Layout 2 | `79784af743c6`  |
| 2575   | Layout 2 | `79784af743c6`  |
| 2567   | Layout 2 | `79784af743c6`  |
| 2560   | Layout 2 | `79784af743c6`  |
| 2553   | Layout 2 | `79784af743c6`  |
| 2545   | Layout 2 | `79784af743c6`  |
| 2538   | Layout 2 | `79784af743c6`  |
| 2529   | Layout 2 | `79784af743c6`  |
| 2519   | Layout 2 | `79784af743c6`  |
| 2513   | Layout 2 | `79784af743c6`  |
| 2510   | Layout 2 | `79784af743c6`  |
| 2507   | Layout 2 | `79784af743c6`  |
| 2503   | Layout 2 | `79784af743c6`  |
| 2498   | Layout 2 | `79784af743c6`  |
| 2492   | Layout 2 | `79784af743c6`  |
| 2487   | Layout 2 | `79784af743c6`  |
| 2480   | Layout 2 | `79784af743c6`  |
| 2474   | Layout 2 | `79784af743c6`  |
| 2468   | Layout 2 | `79784af743c6`  |
| 2460   | Layout 2 | `79784af743c6`  |
| 2453   | Layout 2 | `79784af743c6`  |
| 2444   | Layout 2 | `79784af743c6`  |
| 2438   | Layout 2 | `79784af743c6`  |
| 2434   | Layout 2 | `79784af743c6`  |
| 2429   | Layout 2 | `79784af743c6`  |
| 2421   | Layout 2 | `79784af743c6`  |
| 2414   | Layout 2 | `79784af743c6`  |
| 2407   | Layout 2 | `79784af743c6`  |
| 2401   | Layout 2 | `79784af743c6`  |
| 2397   | Layout 2 | `79784af743c6`  |
| 2393   | Layout 2 | `79784af743c6`  |
| 2384   | Layout 2 | `79784af743c6`  |
| 2378   | Layout 2 | `79784af743c6`  |
| 2372   | Layout 2 | `79784af743c6`  |
| 2358   | Layout 2 | `79784af743c6`  |
| 2352   | Layout 2 | `79784af743c6`  |
| 2347   | Layout 2 | `79784af743c6`  |
| 2343   | Layout 2 | `79784af743c6`  |
| 2335   | Layout 2 | `79784af743c6`  |
| 2327   | Layout 2 | `79784af743c6`  |
| 2324   | Layout 2 | `79784af743c6`  |
| 2319   | Layout 2 | `79784af743c6`  |
| 2313   | Layout 2 | `79784af743c6`  |
| 2308   | Layout 2 | `79784af743c6`  |
| 2302   | Layout 2 | `79784af743c6`  |
| 2295   | Layout 2 | `79784af743c6`  |
| 2290   | Layout 2 | `79784af743c6`  |
| 2284   | Layout 2 | `79784af743c6`  |
| 2276   | Layout 2 | `79784af743c6`  |
| 2269   | Layout 2 | `79784af743c6`  |
| 2259   | Layout 2 | `79784af743c6`  |
| 2250   | Layout 2 | `79784af743c6`  |
| 2243   | Layout 2 | `79784af743c6`  |
| 2235   | Layout 2 | `79784af743c6`  |
| 2229   | Layout 2 | `79784af743c6`  |
| 2224   | Layout 2 | `79784af743c6`  |
| 2218   | Layout 2 | `79784af743c6`  |
| 2215   | Layout 2 | `79784af743c6`  |
| 2207   | Layout 2 | `79784af743c6`  |
| 2203   | Layout 2 | `79784af743c6`  |
| 2196   | Layout 2 | `79784af743c6`  |
| 2192   | Layout 2 | `79784af743c6`  |
| 2189   | Layout 2 | `79784af743c6`  |
| 2183   | Layout 2 | `79784af743c6`  |
| 2179   | Layout 2 | `79784af743c6`  |
| 2171   | Layout 2 | `79784af743c6`  |
| 2163   | Layout 2 | `79784af743c6`  |
| 2156   | Layout 2 | `79784af743c6`  |
| 2151   | Layout 2 | `79784af743c6`  |
| 2147   | Layout 2 | `79784af743c6`  |
| 2142   | Layout 2 | `79784af743c6`  |
| 2138   | Layout 2 | `79784af743c6`  |
| 2134   | Layout 2 | `79784af743c6`  |
| 2130   | Layout 2 | `79784af743c6`  |
| 2122   | Layout 2 | `79784af743c6`  |
| 2107   | Layout 2 | `79784af743c6`  |
| 2098   | Layout 2 | `79784af743c6`  |
| 2089   | Layout 2 | `79784af743c6`  |
| 2081   | Layout 2 | `79784af743c6`  |
| 2073   | Layout 2 | `79784af743c6`  |
| 2067   | Layout 2 | `79784af743c6`  |
| 2063   | Layout 2 | `79784af743c6`  |
| 2059   | Layout 2 | `79784af743c6`  |
| 2052   | Layout 2 | `79784af743c6`  |
| 2044   | Layout 2 | `79784af743c6`  |
| 2039   | Layout 2 | `79784af743c6`  |
| 2032   | Layout 2 | `79784af743c6`  |
| 2025   | Layout 2 | `79784af743c6`  |
| 2011   | Layout 2 | `79784af743c6`  |
| 2005   | Layout 2 | `79784af743c6`  |
| 2000   | Layout 2 | `79784af743c6`  |
| 1996   | Layout 2 | `79784af743c6`  |
| 1991   | Layout 2 | `79784af743c6`  |
| 1985   | Layout 2 | `79784af743c6`  |
| 1980   | Layout 2 | `79784af743c6`  |
| 1969   | Layout 2 | `79784af743c6`  |
| 1964   | Layout 2 | `79784af743c6`  |
| 1958   | Layout 2 | `79784af743c6`  |
| 1950   | Layout 2 | `79784af743c6`  |
| 1945   | Layout 2 | `79784af743c6`  |
| 1937   | Layout 2 | `79784af743c6`  |
| 1933   | Layout 2 | `79784af743c6`  |
| 1927   | Layout 2 | `79784af743c6`  |
| 1921   | Layout 2 | `79784af743c6`  |
| 1914   | Layout 2 | `79784af743c6`  |
| 1908   | Layout 2 | `79784af743c6`  |
| 1897   | Layout 2 | `79784af743c6`  |
| 1892   | Layout 2 | `79784af743c6`  |
| 1886   | Layout 2 | `79784af743c6`  |
| 1881   | Layout 2 | `79784af743c6`  |
| 1871   | Layout 2 | `79784af743c6`  |
| 1866   | Layout 2 | `79784af743c6`  |
| 1862   | Layout 2 | `79784af743c6`  |
| 1854   | Layout 2 | `79784af743c6`  |
| 1846   | Layout 2 | `79784af743c6`  |
| 1838   | Layout 2 | `79784af743c6`  |
| 1832   | Layout 2 | `79784af743c6`  |
| 1826   | Layout 2 | `79784af743c6`  |
| 1822   | Layout 2 | `79784af743c6`  |
| 1818   | Layout 2 | `79784af743c6`  |
| 1804   | Layout 2 | `79784af743c6`  |
| 1794   | Layout 2 | `79784af743c6`  |
| 1790   | Layout 2 | `79784af743c6`  |
| 1784   | Layout 2 | `79784af743c6`  |
| 1774   | Layout 2 | `79784af743c6`  |
| 1771   | Layout 2 | `79784af743c6`  |
| 1762   | Layout 2 | `79784af743c6`  |
| 1759   | Layout 2 | `79784af743c6`  |
| 1754   | Layout 2 | `79784af743c6`  |
| 1749   | Layout 2 | `79784af743c6`  |
| 1743   | Layout 2 | `79784af743c6`  |
| 1737   | Layout 2 | `79784af743c6`  |
| 1731   | Layout 2 | `79784af743c6`  |
| 1725   | Layout 2 | `79784af743c6`  |
| 1717   | Layout 2 | `79784af743c6`  |
| 1710   | Layout 2 | `79784af743c6`  |
| 1704   | Layout 2 | `79784af743c6`  |
| 1698   | Layout 2 | `79784af743c6`  |
| 1690   | Layout 2 | `79784af743c6`  |
| 1685   | Layout 2 | `79784af743c6`  |
| 1680   | Layout 2 | `79784af743c6`  |
| 1674   | Layout 2 | `79784af743c6`  |
| 1668   | Layout 2 | `79784af743c6`  |
| 1659   | Layout 2 | `79784af743c6`  |
| 1649   | Layout 2 | `79784af743c6`  |
| 1642   | Layout 2 | `79784af743c6`  |
| 1636   | Layout 2 | `79784af743c6`  |
| 1628   | Layout 2 | `79784af743c6`  |
| 1622   | Layout 2 | `79784af743c6`  |
| 1614   | Layout 2 | `79784af743c6`  |
| 1608   | Layout 2 | `79784af743c6`  |
| 1602   | Layout 2 | `79784af743c6`  |
| 1598   | Layout 2 | `79784af743c6`  |
| 1594   | Layout 2 | `79784af743c6`  |
| 1590   | Layout 2 | `79784af743c6`  |
| 1587   | Layout 2 | `79784af743c6`  |
| 1584   | Layout 2 | `79784af743c6`  |
| 1579   | Layout 2 | `79784af743c6`  |
| 1572   | Layout 2 | `79784af743c6`  |
| 1565   | Layout 2 | `79784af743c6`  |
| 1559   | Layout 2 | `79784af743c6`  |
| 1554   | Layout 2 | `79784af743c6`  |
| 1547   | Layout 2 | `79784af743c6`  |
| 1537   | Layout 2 | `79784af743c6`  |
| 1529   | Layout 2 | `79784af743c6`  |
| 1524   | Layout 1 | `79784af743c6`  |
| 1519   | Layout 1 | `79784af743c6`  |
| 1509   | Layout 1 | `79784af743c6`  |
| 1506   | Layout 1 | `79784af743c6`  |
| 1504   | Layout 1 | `79784af743c6`  |
| 1500   | Layout 1 | `79784af743c6`  |
| 1493   | Layout 1 | `79784af743c6`  |
| 1489   | Layout 1 | `79784af743c6`  |
| 1485   | Layout 1 | `79784af743c6`  |
| 1481   | Layout 1 | `79784af743c6`  |
| 1474   | Layout 1 | `79784af743c6`  |
| 1466   | Layout 1 | `79784af743c6`  |
| 1462   | Layout 1 | `79784af743c6`  |
| 1459   | Layout 1 | `79784af743c6`  |
| 1453   | Layout 1 | `79784af743c6`  |
| 1450   | Layout 1 | `79784af743c6`  |
| 1445   | Layout 1 | `79784af743c6`  |
| 1439   | Layout 1 | `79784af743c6`  |
| 1433   | Layout 1 | `79784af743c6`  |
| 1430   | Layout 1 | `79784af743c6`  |
| 1426   | Layout 1 | `79784af743c6`  |
| 1421   | Layout 1 | `79784af743c6`  |
| 1417   | Layout 1 | `79784af743c6`  |
| 1416   | Layout 1 | `79784af743c6`  |
| 1409   | Layout 1 | `79784af743c6`  |
| 1405   | Layout 1 | `79784af743c6`  |
| 1401   | Layout 1 | `79784af743c6`  |
| 1396   | Layout 1 | `79784af743c6`  |
| 1391   | Layout 1 | `79784af743c6`  |
| 1390   | Layout 1 | `79784af743c6`  |
| 1386   | Layout 1 | `79784af743c6`  |
| 1381   | Layout 1 | `79784af743c6`  |
| 1379   | Layout 1 | `79784af743c6`  |
| 1372   | Layout 1 | `79784af743c6`  |
| 1366   | Layout 1 | `79784af743c6`  |
| 1364   | Layout 1 | `79784af743c6`  |
| 1363   | Layout 1 | `79784af743c6`  |
| 1360   | Layout 1 | `79784af743c6`  |
| 1358   | Layout 1 | `79784af743c6`  |
| 1355   | Layout 1 | `79784af743c6`  |
| 1351   | Layout 1 | `79784af743c6`  |
| 1348   | Layout 1 | `79784af743c6`  |
| 1346   | Layout 1 | `79784af743c6`  |
| 1341   | Layout 1 | `79784af743c6`  |
| 1340   | Layout 1 | `79784af743c6`  |
| 1338   | Layout 1 | `79784af743c6`  |
| 1335   | Layout 1 | `79784af743c6`  |
| 1333   | Layout 1 | `79784af743c6`  |
| 1329   | Layout 1 | `79784af743c6`  |
| 1327   | No file  | `79784af743c6`  |
| 1324   | No file  | `79784af743c6`  |
| 1321   | No file  | `79784af743c6`  |
| 1319   | No file  | `79784af743c6`  |
| 1318   | No file  | `79784af743c6`  |
| 1316   | No file  | `79784af743c6`  |
| 1313   | No file  | `79784af743c6`  |
| 1311   | Layout 1 | `79784af743c6`  |
| 1309   | Layout 1 | `79784af743c6`  |
| 1304   | Layout 1 | `79784af743c6`  |
| 1292   | Layout 1 | `79784af743c6`  |
| 1286   | Layout 1 | `79784af743c6`  |
| 1280   | Layout 1 | `79784af743c6`  |
| 1276   | Layout 1 | `79784af743c6`  |
| 1267   | Layout 1 | `79784af743c6`  |
| 1261   | Layout 1 | `79784af743c6`  |
| 1256   | Layout 1 | `79784af743c6`  |
| 1250   | Layout 1 | `79784af743c6`  |
| 1246   | Layout 1 | `79784af743c6`  |
| 1239   | No file  | `79784af743c6`  |
| 1230   | No file  | `79784af743c6`  |
| 1226   | No file  | `79784af743c6`  |
| 1220   | No file  | `79784af743c6`  |
| 1217   | No file  | `79784af743c6`  |
| 1211   | No file  | `79784af743c6`  |
| 1210   | No file  | `79784af743c6`  |
| 1208   | No file  | `79784af743c6`  |
| 1203   | No file  | `79784af743c6`  |
| 1197   | No file  | `79784af743c6`  |
| 1194   | No file  | `79784af743c6`  |
| 1192   | No file  | `79784af743c6`  |
| 1187   | No file  | `79784af743c6`  |
| 1183   | No file  | `79784af743c6`  |
| 1177   | No file  | `79784af743c6`  |
| 1173   | No file  | `79784af743c6`  |
| 1167   | No file  | `79784af743c6`  |
| 1164   | No file  | `79784af743c6`  |
| 1156   | No file  | `79784af743c6`  |
| 1149   | No file  | `79784af743c6`  |
| 1144   | No file  | `79784af743c6`  |
| 1137   | No file  | `79784af743c6`  |
| 1132   | No file  | `79784af743c6`  |
| 1127   | No file  | `79784af743c6`  |
| 1122   | No file  | `79784af743c6`  |
| 1118   | No file  | `79784af743c6`  |
| 1114   | No file  | `79784af743c6`  |
| 1109   | No file  | `79784af743c6`  |
| 1102   | No file  | `79784af743c6`  |
| 1096   | No file  | `79784af743c6`  |
| 1088   | No file  | `79784af743c6`  |
| 1081   | No file  | `79784af743c6`  |
| 1076   | No file  | `79784af743c6`  |
| 1069   | No file  | `79784af743c6`  |
| 1064   | No file  | `79784af743c6`  |
| 1058   | No file  | `79784af743c6`  |
| 1051   | No file  | `79784af743c6`  |
| 1044   | No file  | `79784af743c6`  |
| 1036   | No file  | `79784af743c6`  |
| 1026   | No file  | `79784af743c6`  |
| 1016   | No file  | `79784af743c6`  |
| 1009   | No file  | `79784af743c6`  |
| 1005   | No file  | `79784af743c6`  |
| 1000   | No file  | `79784af743c6`  |
| 998    | No file  | `79784af743c6`  |
| 990    | No file  | `79784af743c6`  |
| 979    | No file  | `79784af743c6`  |
| 972    | No file  | `79784af743c6`  |
| 963    | No file  | `79784af743c6`  |
| 955    | No file  | `79784af743c6`  |
| 946    | No file  | `79784af743c6`  |
| 938    | No file  | `79784af743c6`  |
| 927    | No file  | `79784af743c6`  |
| 911    | No file  | `79784af743c6`  |
| 904    | No file  | `79784af743c6`  |
| 899    | No file  | `79784af743c6`  |
| 894    | No file  | `79784af743c6`  |
| 885    | No file  | `79784af743c6`  |
| 879    | No file  | `79784af743c6`  |
| 872    | No file  | `79784af743c6`  |
| 864    | No file  | `79784af743c6`  |
| 855    | No file  | `79784af743c6`  |
| 853    | No file  | `79784af743c6`  |
| 845    | No file  | `79784af743c6`  |
| 837    | No file  | `79784af743c6`  |
| 829    | No file  | `79784af743c6`  |
| 822    | No file  | `79784af743c6`  |
| 814    | No file  | `79784af743c6`  |
| 805    | No file  | `79784af743c6`  |
| 794    | No file  | `79784af743c6`  |
| 787    | No file  | `79784af743c6`  |
| 780    | No file  | `79784af743c6`  |
| 771    | No file  | `79784af743c6`  |
| 760    | No file  | `79784af743c6`  |
| 748    | No file  | `79784af743c6`  |
| 741    | No file  | `79784af743c6`  |
| 736    | No file  | `79784af743c6`  |
| 731    | No file  | `79784af743c6`  |
| 723    | No file  | `79784af743c6`  |
| 711    | No file  | `79784af743c6`  |
| 707    | No file  | `79784af743c6`  |
| 697    | No file  | `79784af743c6`  |
| 689    | No file  | `79784af743c6`  |
| 683    | No file  | `79784af743c6`  |
| 678    | No file  | `79784af743c6`  |
| 670    | No file  | `79784af743c6`  |
| 661    | No file  | `79784af743c6`  |
| 656    | No file  | `79784af743c6`  |
| 652    | No file  | `79784af743c6`  |
| 643    | No file  | `79784af743c6`  |
| 637    | No file  | `79784af743c6`  |
| 630    | No file  | `79784af743c6`  |
| 627    | No file  | `79784af743c6`  |
| 621    | No file  | `79784af743c6`  |
| 617    | No file  | `79784af743c6`  |
| 615    | No file  | `79784af743c6`  |
| 606    | No file  | `79784af743c6`  |
| 599    | No file  | `79784af743c6`  |
| 592    | No file  | `79784af743c6`  |
| 586    | No file  | `79784af743c6`  |
| 577    | No file  | `79784af743c6`  |
| 569    | No file  | `79784af743c6`  |
| 561    | No file  | `79784af743c6`  |
| 554    | No file  | `79784af743c6`  |
| 542    | No file  | `79784af743c6`  |
| 532    | No file  | `79784af743c6`  |
| 531    | No file  | `79784af743c6`  |
| 526    | No file  | `79784af743c6`  |
| 521    | No file  | `79784af743c6`  |
| 517    | No file  | `79784af743c6`  |
| 510    | No file  | `79784af743c6`  |
| 508    | No file  | `79784af743c6`  |
| 504    | No file  | `79784af743c6`  |
| 497    | No file  | `79784af743c6`  |
| 491    | No file  | `79784af743c6`  |
| 485    | No file  | `79784af743c6`  |
| 478    | No file  | `79784af743c6`  |
| 472    | No file  | `79784af743c6`  |
| 466    | No file  | `79784af743c6`  |
| 457    | No file  | `79784af743c6`  |
| 452    | No file  | `79784af743c6`  |
| 449    | No file  | `79784af743c6`  |
| 435    | No file  | `79784af743c6`  |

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
| `+0x04` | str16                   | unknown_text | Empty on every record, see Open Questions                      |
| `unknown_text+0x00` | u32         | unknown_text_00 | `0` on every record, see Open Questions                  |
| `unknown_text+0x04` | u32         | entry_count  | Number of entries. `1`-`11,560`, never `0` (client 3537)       |
| `unknown_text+0x08` | Item Entry[entry_count] | entries | See Item Entry                                          |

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
| `condition+0x27` | u8        | unknown_condition_27 | `1` on the 247 entries of subgroups 54001 and 55000, else `0`. Marks the entries of `TradeItemGroup_Table` |
| `condition+0x28` | u8        | is_buy_item | Same as `unknown_condition_27`                                        |
| `condition+0x29` | u8        | is_selling_item | `0` on every entry                                                |
| `condition+0x2A` | u8        | unknown_condition_2a | `0` on every entry. `1` when the sheet sets `MaxSellCount`   |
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
| `rows+0x00` | u32                      | unknown_trailer_00 | Always `0`                                 |
| `rows+0x04` | u32                      | end_of_rows        | Equals `8 + count * 12` (`204,332` on client 3537) |
| `rows+0x08` | u32                      | unknown_trailer_08 | Always `0`                                 |

The 12-byte trailer is the same shape as the `itemenchantoffset.dbss` one.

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
| `+0x02` | str16                   | unknown_text |                                           |
| `unknown_text+0x00` | u32         | unknown_text_00 |                                     |
| `unknown_text+0x04` | u32         | entry_count  |                                           |
| `unknown_text+0x08` | Item Entry[entry_count] | entries |                                    |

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
| `condition+0x26` | u8 | unknown_condition_27 | |
| `condition+0x27` | u8 | is_buy_item | |
| `condition+0x28` | u8 | is_selling_item | |
| `condition+0x29` | u8 | unknown_condition_2a | |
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

The entry fields are named from two sources. The 2016 client (build of 2016-01-11) ships with debug symbols, and its `gc::ItemGroupValue` holds `_itemKey`, `_selectRate`, a condition, `_isPetAddDrop`, `_minCount` (i64), `_maxCount` (i64), `_intimacy`, `_explorationExperience`, `_isApplyRandomPrice`, four more flags, nine i64 stock fields (`_needAmountForStock`, `_minRemainAmountForStock`, `_maxRemainAmountForStock`, `_variedAmountPerTickForStock`, `_tradingCountUnitForStock`, `_maxCountOfBuyFromNpcForStock`, `_reverseAmountForStock`, `_minSteadyAmountForStock`, `_maxSteadyAmountForStock`) and `_experience`. Its `gc::ItemSubGroupStaticStatus` keeps a `_totalPercent` next to the entry list. `_totalPercent` is not in this file.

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

The first seven match on all 271 trade goods rows of client 1784 and all 247 of client 3537. The last three, and the two flags no column holds, are checked in the game code of client 1784: `unknown_condition_27` is set to `1` for every row of `TradeItemGroup_Table`, and `unknown_condition_2a` to `1` when `MaxSellCount` is above `0`. The nine i64 stock members of the 2016 struct fill `condition+0x2B` to `condition+0x72` in their member order, and `_experience` is the u32 after them. The four that are always `0` are named by that order. The sheet has `%ReverseAmountForStock`, `%MinSteadyAmountForStock` and `%MaxSteadyAmountForStock` as server-only columns, which fits the zeros.

`min_count` and `max_count` sit where the 2016 struct has `_minCount` and `_maxCount`, just before `_intimacy`. The `ItemSubGroup_Table` of the version 519 server emulator has `-1` in `MinCount_0` and `MaxCount_0` on 6,720 rows where this file does too (client 3464). Where that sheet has a count (`1`, `20` to `40` ...) this file stores `0`: the version 1784 server sheets mark both columns server-only.

## Open Questions

### The Text Before `entry_count`

A record has a text and a u32 between its key and `entry_count`. Both are
empty in every record of clients 1246 to 3561, and no sheet column I know
fits them.
