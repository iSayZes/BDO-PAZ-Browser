# `itemsubgroup.dbss` Format

## Purpose

Item subgroups: named lists of items that other tables hand out as a group. Each record is one subgroup key followed by its item entries. Worker production reaches it through [`plantexchangegroup.bss`](../bss/plantexchangegroup_bss.md) (`exchange_key`), its `itemexchangesource.bss` exchange and that exchange's [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) drop groups; NPC shops and trade managers reach theirs through [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) groups; the other subgroups belong to tables not decoded yet (drops, boxes, trade goods). `itemsubgroupoffset.dbss` is required to address the variable-length records.

The record header and the item ID position match [iDevelopThings/bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor) (`FORMATS.md`, "Worker-production item tables"), which leaves the rest of each 135-byte entry unmapped. Their "0-100 items" range does not hold: subgroup 52001 has 11,560 entries.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes      | Records                                    | Row bytes |
| ------ | -------------- | ------------------------- | ---------- | ------------------------------------------ | --------- |
| 2      | 3537 and later | `itemsubgroup.dbss`       | 14,414,104 | 104,236 Item Entry, 17,112 Subgroup Record | 135       |
| 2      | 3537 and later | `itemsubgroupoffset.dbss` | 205,364    | 17,112 Offset Row                          | 12        |
| 1      | 1529 to 3483   | `itemsubgroup.dbss`       | 13,963,261 | 101,183 Item Entry, 16,864 Subgroup Record | 135       |
| 1      | 1529 to 3483   | `itemsubgroupoffset.dbss` | 168,660    | 16,864 Offset Row                          | 10        |

| Layout | File                      | Known                | Unknown             |
| ------ | ------------------------- | -------------------- | ------------------- |
| 2      | `itemsubgroup.dbss`       | 11,394,388 B (79.1%) | 3,019,716 B (20.9%) |
| 2      | `itemsubgroupoffset.dbss` | 205,356 B (100.0%)   | 8 B (0.0%)          |
| 1      | `itemsubgroup.dbss`       | 11,062,680 B (79.2%) | 2,900,581 B (20.8%) |
| 1      | `itemsubgroupoffset.dbss` | 168,652 B (100.0%)   | 8 B (0.0%)          |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `3a2546136de1`  |
| 3537   | Layout 2             | `3a2546136de1`  |
| 3483   | Layout 1             | `3a2546136de1`  |
| 3482   | Layout 1             | `3a2546136de1`  |
| 3474   | Layout 1             | `3a2546136de1`  |
| 3473   | Layout 1             | `3a2546136de1`  |
| 3464   | Layout 1             | `3a2546136de1`  |
| 3458   | Layout 1             | `3a2546136de1`  |
| 3454   | Layout 1             | `3a2546136de1`  |
| 3444   | Layout 1             | `3a2546136de1`  |
| 3435   | Layout 1             | `3a2546136de1`  |
| 3426   | Layout 1             | `3a2546136de1`  |
| 3418   | Layout 1             | `3a2546136de1`  |
| 3412   | Layout 1             | `3a2546136de1`  |
| 3402   | Layout 1             | `3a2546136de1`  |
| 3396   | Layout 1             | `3a2546136de1`  |
| 3387   | Layout 1             | `3a2546136de1`  |
| 3381   | Layout 1             | `3a2546136de1`  |
| 3373   | Layout 1             | `3a2546136de1`  |
| 3364   | Layout 1             | `3a2546136de1`  |
| 3356   | Layout 1             | `3a2546136de1`  |
| 3349   | Layout 1             | `3a2546136de1`  |
| 3342   | Layout 1             | `3a2546136de1`  |
| 3335   | Layout 1             | `3a2546136de1`  |
| 3326   | Layout 1             | `3a2546136de1`  |
| 3321   | Layout 1             | `3a2546136de1`  |
| 3314   | Layout 1             | `3a2546136de1`  |
| 3303   | Layout 1             | `3a2546136de1`  |
| 3302   | Layout 1             | `3a2546136de1`  |
| 3293   | Layout 1             | `3a2546136de1`  |
| 3283   | Layout 1             | `3a2546136de1`  |
| 3275   | Layout 1             | `3a2546136de1`  |
| 3267   | Layout 1             | `3a2546136de1`  |
| 3258   | Layout 1             | `3a2546136de1`  |
| 3251   | Layout 1             | `3a2546136de1`  |
| 3242   | Layout 1             | `3a2546136de1`  |
| 3235   | Layout 1             | `3a2546136de1`  |
| 3229   | Layout 1             | `3a2546136de1`  |
| 3212   | Layout 1             | `3a2546136de1`  |
| 3203   | Layout 1             | `3a2546136de1`  |
| 3193   | Layout 1             | `3a2546136de1`  |
| 3186   | Layout 1             | `3a2546136de1`  |
| 3177   | Layout 1             | `3a2546136de1`  |
| 3169   | Layout 1             | `3a2546136de1`  |
| 3158   | Layout 1             | `3a2546136de1`  |
| 3151   | Layout 1             | `3a2546136de1`  |
| 3144   | Layout 1             | `3a2546136de1`  |
| 3133   | Layout 1             | `3a2546136de1`  |
| 3125   | Layout 1             | `3a2546136de1`  |
| 3118   | Layout 1             | `3a2546136de1`  |
| 3111   | Layout 1             | `3a2546136de1`  |
| 3103   | Layout 1             | `3a2546136de1`  |
| 3095   | Layout 1             | `3a2546136de1`  |
| 3086   | Layout 1             | `3a2546136de1`  |
| 3072   | Layout 1             | `3a2546136de1`  |
| 3062   | Layout 1             | `3a2546136de1`  |
| 3052   | Layout 1             | `3a2546136de1`  |
| 3045   | Layout 1             | `3a2546136de1`  |
| 3037   | Layout 1             | `3a2546136de1`  |
| 3030   | Layout 1             | `3a2546136de1`  |
| 3021   | Layout 1             | `3a2546136de1`  |
| 3012   | Layout 1             | `3a2546136de1`  |
| 3002   | Layout 1             | `3a2546136de1`  |
| 2995   | Layout 1             | `3a2546136de1`  |
| 2987   | Layout 1             | `3a2546136de1`  |
| 2978   | Layout 1             | `3a2546136de1`  |
| 2970   | Layout 1             | `3a2546136de1`  |
| 2959   | Layout 1             | `3a2546136de1`  |
| 2951   | Layout 1             | `3a2546136de1`  |
| 2942   | Layout 1             | `3a2546136de1`  |
| 2935   | Layout 1             | `3a2546136de1`  |
| 2932   | Layout 1             | `3a2546136de1`  |
| 2923   | Layout 1             | `3a2546136de1`  |
| 2919   | Layout 1             | `3a2546136de1`  |
| 2907   | Layout 1             | `3a2546136de1`  |
| 2900   | Layout 1             | `3a2546136de1`  |
| 2891   | Layout 1             | `3a2546136de1`  |
| 2882   | Layout 1             | `3a2546136de1`  |
| 2872   | Layout 1             | `3a2546136de1`  |
| 2863   | Layout 1             | `3a2546136de1`  |
| 2855   | Layout 1             | `3a2546136de1`  |
| 2849   | Layout 1             | `3a2546136de1`  |
| 2844   | Layout 1             | `3a2546136de1`  |
| 2834   | Layout 1             | `3a2546136de1`  |
| 2825   | Layout 1             | `3a2546136de1`  |
| 2819   | Layout 1             | `3a2546136de1`  |
| 2811   | Layout 1             | `3a2546136de1`  |
| 2803   | Layout 1             | `3a2546136de1`  |
| 2794   | Layout 1             | `3a2546136de1`  |
| 2783   | Layout 1             | `3a2546136de1`  |
| 2774   | Layout 1             | `3a2546136de1`  |
| 2765   | Layout 1             | `3a2546136de1`  |
| 2756   | Layout 1             | `3a2546136de1`  |
| 2750   | Layout 1             | `3a2546136de1`  |
| 2743   | Layout 1             | `3a2546136de1`  |
| 2736   | Layout 1             | `3a2546136de1`  |
| 2726   | Layout 1             | `3a2546136de1`  |
| 2717   | Layout 1             | `3a2546136de1`  |
| 2709   | Layout 1             | `3a2546136de1`  |
| 2703   | Layout 1             | `3a2546136de1`  |
| 2695   | Layout 1             | `3a2546136de1`  |
| 2684   | Layout 1             | `3a2546136de1`  |
| 2672   | Layout 1             | `3a2546136de1`  |
| 2665   | Layout 1             | `3a2546136de1`  |
| 2657   | Layout 1             | `3a2546136de1`  |
| 2649   | Layout 1             | `3a2546136de1`  |
| 2644   | Layout 1             | `3a2546136de1`  |
| 2637   | Layout 1             | `3a2546136de1`  |
| 2629   | Layout 1             | `3a2546136de1`  |
| 2619   | Layout 1             | `3a2546136de1`  |
| 2612   | Layout 1             | `3a2546136de1`  |
| 2606   | Layout 1             | `3a2546136de1`  |
| 2602   | Layout 1             | `3a2546136de1`  |
| 2601   | Layout 1             | `3a2546136de1`  |
| 2592   | Layout 1             | `3a2546136de1`  |
| 2583   | Layout 1             | `3a2546136de1`  |
| 2575   | Layout 1             | `3a2546136de1`  |
| 2567   | Layout 1             | `3a2546136de1`  |
| 2560   | Layout 1             | `3a2546136de1`  |
| 2553   | Layout 1             | `3a2546136de1`  |
| 2545   | Layout 1             | `3a2546136de1`  |
| 2538   | Layout 1             | `3a2546136de1`  |
| 2529   | Layout 1             | `3a2546136de1`  |
| 2519   | Layout 1             | `3a2546136de1`  |
| 2513   | Layout 1             | `3a2546136de1`  |
| 2510   | Layout 1             | `3a2546136de1`  |
| 2507   | Layout 1             | `3a2546136de1`  |
| 2503   | Layout 1             | `3a2546136de1`  |
| 2498   | Layout 1             | `3a2546136de1`  |
| 2492   | Layout 1             | `3a2546136de1`  |
| 2487   | Layout 1             | `3a2546136de1`  |
| 2480   | Layout 1             | `3a2546136de1`  |
| 2474   | Layout 1             | `3a2546136de1`  |
| 2468   | Layout 1             | `3a2546136de1`  |
| 2460   | Layout 1             | `3a2546136de1`  |
| 2453   | Layout 1             | `3a2546136de1`  |
| 2444   | Layout 1             | `3a2546136de1`  |
| 2438   | Layout 1             | `3a2546136de1`  |
| 2434   | Layout 1             | `3a2546136de1`  |
| 2429   | Layout 1             | `3a2546136de1`  |
| 2421   | Layout 1             | `3a2546136de1`  |
| 2414   | Layout 1             | `3a2546136de1`  |
| 2407   | Layout 1             | `3a2546136de1`  |
| 2401   | Layout 1             | `3a2546136de1`  |
| 2397   | Layout 1             | `3a2546136de1`  |
| 2393   | Layout 1             | `3a2546136de1`  |
| 2384   | Layout 1             | `3a2546136de1`  |
| 2378   | Layout 1             | `3a2546136de1`  |
| 2372   | Layout 1             | `3a2546136de1`  |
| 2358   | Layout 1             | `3a2546136de1`  |
| 2352   | Layout 1             | `3a2546136de1`  |
| 2347   | Layout 1             | `3a2546136de1`  |
| 2343   | Layout 1             | `3a2546136de1`  |
| 2335   | Layout 1             | `3a2546136de1`  |
| 2327   | Layout 1             | `3a2546136de1`  |
| 2324   | Layout 1             | `3a2546136de1`  |
| 2319   | Layout 1             | `3a2546136de1`  |
| 2313   | Layout 1             | `3a2546136de1`  |
| 2308   | Layout 1             | `3a2546136de1`  |
| 2302   | Layout 1             | `3a2546136de1`  |
| 2295   | Layout 1             | `3a2546136de1`  |
| 2290   | Layout 1             | `3a2546136de1`  |
| 2284   | Layout 1             | `3a2546136de1`  |
| 2276   | Layout 1             | `3a2546136de1`  |
| 2269   | Layout 1             | `3a2546136de1`  |
| 2259   | Layout 1             | `3a2546136de1`  |
| 2250   | Layout 1             | `3a2546136de1`  |
| 2243   | Layout 1             | `3a2546136de1`  |
| 2235   | Layout 1             | `3a2546136de1`  |
| 2229   | Layout 1             | `3a2546136de1`  |
| 2224   | Layout 1             | `3a2546136de1`  |
| 2218   | Layout 1             | `3a2546136de1`  |
| 2215   | Layout 1             | `3a2546136de1`  |
| 2207   | Layout 1             | `3a2546136de1`  |
| 2203   | Layout 1             | `3a2546136de1`  |
| 2196   | Layout 1             | `3a2546136de1`  |
| 2192   | Layout 1             | `3a2546136de1`  |
| 2189   | Layout 1             | `3a2546136de1`  |
| 2183   | Layout 1             | `3a2546136de1`  |
| 2179   | Layout 1             | `3a2546136de1`  |
| 2171   | Layout 1             | `3a2546136de1`  |
| 2163   | Layout 1             | `3a2546136de1`  |
| 2156   | Layout 1             | `3a2546136de1`  |
| 2151   | Layout 1             | `3a2546136de1`  |
| 2147   | Layout 1             | `3a2546136de1`  |
| 2142   | Layout 1             | `3a2546136de1`  |
| 2138   | Layout 1             | `3a2546136de1`  |
| 2134   | Layout 1             | `3a2546136de1`  |
| 2130   | Layout 1             | `3a2546136de1`  |
| 2122   | Layout 1             | `3a2546136de1`  |
| 2107   | Layout 1             | `3a2546136de1`  |
| 2098   | Layout 1             | `3a2546136de1`  |
| 2089   | Layout 1             | `3a2546136de1`  |
| 2081   | Layout 1             | `3a2546136de1`  |
| 2073   | Layout 1             | `3a2546136de1`  |
| 2067   | Layout 1             | `3a2546136de1`  |
| 2063   | Layout 1             | `3a2546136de1`  |
| 2059   | Layout 1             | `3a2546136de1`  |
| 2052   | Layout 1             | `3a2546136de1`  |
| 2044   | Layout 1             | `3a2546136de1`  |
| 2039   | Layout 1             | `3a2546136de1`  |
| 2032   | Layout 1             | `3a2546136de1`  |
| 2025   | Layout 1             | `3a2546136de1`  |
| 2011   | Layout 1             | `3a2546136de1`  |
| 2005   | Layout 1             | `3a2546136de1`  |
| 2000   | Layout 1             | `3a2546136de1`  |
| 1996   | Layout 1             | `3a2546136de1`  |
| 1991   | Layout 1             | `3a2546136de1`  |
| 1985   | Layout 1             | `3a2546136de1`  |
| 1980   | Layout 1             | `3a2546136de1`  |
| 1969   | Layout 1             | `3a2546136de1`  |
| 1964   | Layout 1             | `3a2546136de1`  |
| 1958   | Layout 1             | `3a2546136de1`  |
| 1950   | Layout 1             | `3a2546136de1`  |
| 1945   | Layout 1             | `3a2546136de1`  |
| 1937   | Layout 1             | `3a2546136de1`  |
| 1933   | Layout 1             | `3a2546136de1`  |
| 1927   | Layout 1             | `3a2546136de1`  |
| 1921   | Layout 1             | `3a2546136de1`  |
| 1914   | Layout 1             | `3a2546136de1`  |
| 1908   | Layout 1             | `3a2546136de1`  |
| 1897   | Layout 1             | `3a2546136de1`  |
| 1892   | Layout 1             | `3a2546136de1`  |
| 1886   | Layout 1             | `3a2546136de1`  |
| 1881   | Layout 1             | `3a2546136de1`  |
| 1871   | Layout 1             | `3a2546136de1`  |
| 1866   | Layout 1             | `3a2546136de1`  |
| 1862   | Layout 1             | `3a2546136de1`  |
| 1854   | Layout 1             | `3a2546136de1`  |
| 1846   | Layout 1             | `3a2546136de1`  |
| 1838   | Layout 1             | `3a2546136de1`  |
| 1832   | Layout 1             | `3a2546136de1`  |
| 1826   | Layout 1             | `3a2546136de1`  |
| 1822   | Layout 1             | `3a2546136de1`  |
| 1818   | Layout 1             | `3a2546136de1`  |
| 1804   | Layout 1             | `3a2546136de1`  |
| 1794   | Layout 1             | `3a2546136de1`  |
| 1790   | Layout 1             | `3a2546136de1`  |
| 1784   | Layout 1             | `3a2546136de1`  |
| 1774   | Layout 1             | `3a2546136de1`  |
| 1771   | Layout 1             | `3a2546136de1`  |
| 1762   | Layout 1             | `3a2546136de1`  |
| 1759   | Layout 1             | `3a2546136de1`  |
| 1754   | Layout 1             | `3a2546136de1`  |
| 1749   | Layout 1             | `3a2546136de1`  |
| 1743   | Layout 1             | `3a2546136de1`  |
| 1737   | Layout 1             | `3a2546136de1`  |
| 1731   | Layout 1             | `3a2546136de1`  |
| 1725   | Layout 1             | `3a2546136de1`  |
| 1717   | Layout 1             | `3a2546136de1`  |
| 1710   | Layout 1             | `3a2546136de1`  |
| 1704   | Layout 1             | `3a2546136de1`  |
| 1698   | Layout 1             | `3a2546136de1`  |
| 1690   | Layout 1             | `3a2546136de1`  |
| 1685   | Layout 1             | `3a2546136de1`  |
| 1680   | Layout 1             | `3a2546136de1`  |
| 1674   | Layout 1             | `3a2546136de1`  |
| 1668   | Layout 1             | `3a2546136de1`  |
| 1659   | Layout 1             | `3a2546136de1`  |
| 1649   | Layout 1             | `3a2546136de1`  |
| 1642   | Layout 1             | `3a2546136de1`  |
| 1636   | Layout 1             | `3a2546136de1`  |
| 1628   | Layout 1             | `3a2546136de1`  |
| 1622   | Layout 1             | `3a2546136de1`  |
| 1614   | Layout 1             | `3a2546136de1`  |
| 1608   | Layout 1             | `3a2546136de1`  |
| 1602   | Layout 1             | `3a2546136de1`  |
| 1598   | Layout 1             | `3a2546136de1`  |
| 1594   | Layout 1             | `3a2546136de1`  |
| 1590   | Layout 1             | `3a2546136de1`  |
| 1587   | Layout 1             | `3a2546136de1`  |
| 1584   | Layout 1             | `3a2546136de1`  |
| 1579   | Layout 1             | `3a2546136de1`  |
| 1572   | Layout 1             | `3a2546136de1`  |
| 1565   | Layout 1             | `3a2546136de1`  |
| 1559   | Layout 1             | `3a2546136de1`  |
| 1554   | Layout 1             | `3a2546136de1`  |
| 1547   | Layout 1             | `3a2546136de1`  |
| 1537   | Layout 1             | `3a2546136de1`  |
| 1529   | Layout 1             | `3a2546136de1`  |
| 1524   | No documented layout | `3a2546136de1`  |
| 1519   | No documented layout | `3a2546136de1`  |
| 1509   | No documented layout | `3a2546136de1`  |
| 1506   | No documented layout | `3a2546136de1`  |
| 1504   | No documented layout | `3a2546136de1`  |
| 1500   | No documented layout | `3a2546136de1`  |
| 1493   | No documented layout | `3a2546136de1`  |
| 1489   | No documented layout | `3a2546136de1`  |
| 1485   | No documented layout | `3a2546136de1`  |
| 1481   | No documented layout | `3a2546136de1`  |
| 1474   | No documented layout | `3a2546136de1`  |
| 1466   | No documented layout | `3a2546136de1`  |
| 1462   | No documented layout | `3a2546136de1`  |
| 1459   | No documented layout | `3a2546136de1`  |
| 1453   | No documented layout | `3a2546136de1`  |
| 1450   | No documented layout | `3a2546136de1`  |
| 1445   | No documented layout | `3a2546136de1`  |
| 1439   | No documented layout | `3a2546136de1`  |
| 1433   | No documented layout | `3a2546136de1`  |
| 1430   | No documented layout | `3a2546136de1`  |
| 1426   | No documented layout | `3a2546136de1`  |
| 1421   | No documented layout | `3a2546136de1`  |
| 1417   | No documented layout | `3a2546136de1`  |
| 1416   | No documented layout | `3a2546136de1`  |
| 1409   | No documented layout | `3a2546136de1`  |
| 1405   | No documented layout | `3a2546136de1`  |
| 1401   | No documented layout | `3a2546136de1`  |
| 1396   | No documented layout | `3a2546136de1`  |
| 1391   | No documented layout | `3a2546136de1`  |
| 1390   | No documented layout | `3a2546136de1`  |
| 1386   | No documented layout | `3a2546136de1`  |
| 1381   | No documented layout | `3a2546136de1`  |
| 1379   | No documented layout | `3a2546136de1`  |
| 1372   | No documented layout | `3a2546136de1`  |
| 1366   | No documented layout | `3a2546136de1`  |
| 1364   | No documented layout | `3a2546136de1`  |
| 1363   | No documented layout | `3a2546136de1`  |
| 1360   | No documented layout | `3a2546136de1`  |
| 1358   | No documented layout | `3a2546136de1`  |
| 1355   | No documented layout | `3a2546136de1`  |
| 1351   | No documented layout | `3a2546136de1`  |
| 1348   | No documented layout | `3a2546136de1`  |
| 1346   | No documented layout | `3a2546136de1`  |
| 1341   | No documented layout | `3a2546136de1`  |
| 1340   | No documented layout | `3a2546136de1`  |
| 1338   | No documented layout | `3a2546136de1`  |
| 1335   | No documented layout | `3a2546136de1`  |
| 1333   | No documented layout | `3a2546136de1`  |
| 1329   | No documented layout | `3a2546136de1`  |
| 1327   | No file              | `3a2546136de1`  |
| 1324   | No file              | `3a2546136de1`  |
| 1321   | No file              | `3a2546136de1`  |
| 1319   | No file              | `3a2546136de1`  |
| 1318   | No file              | `3a2546136de1`  |
| 1316   | No file              | `3a2546136de1`  |
| 1313   | No file              | `3a2546136de1`  |
| 1311   | No documented layout | `3a2546136de1`  |
| 1309   | No documented layout | `3a2546136de1`  |
| 1304   | No documented layout | `3a2546136de1`  |
| 1292   | No documented layout | `3a2546136de1`  |
| 1286   | No documented layout | `3a2546136de1`  |
| 1280   | No documented layout | `3a2546136de1`  |
| 1276   | No documented layout | `3a2546136de1`  |
| 1267   | No documented layout | `3a2546136de1`  |
| 1261   | No documented layout | `3a2546136de1`  |
| 1256   | No documented layout | `3a2546136de1`  |
| 1250   | No documented layout | `3a2546136de1`  |
| 1246   | No documented layout | `3a2546136de1`  |
| 1239   | No file              | `3a2546136de1`  |
| 1230   | No file              | `3a2546136de1`  |
| 1226   | No file              | `3a2546136de1`  |
| 1220   | No file              | `3a2546136de1`  |
| 1217   | No file              | `3a2546136de1`  |
| 1211   | No file              | `3a2546136de1`  |
| 1210   | No file              | `3a2546136de1`  |
| 1208   | No file              | `3a2546136de1`  |
| 1203   | No file              | `3a2546136de1`  |
| 1197   | No file              | `3a2546136de1`  |
| 1194   | No file              | `3a2546136de1`  |
| 1192   | No file              | `3a2546136de1`  |
| 1187   | No file              | `3a2546136de1`  |
| 1183   | No file              | `3a2546136de1`  |
| 1177   | No file              | `3a2546136de1`  |
| 1173   | No file              | `3a2546136de1`  |
| 1167   | No file              | `3a2546136de1`  |
| 1164   | No file              | `3a2546136de1`  |
| 1156   | No file              | `3a2546136de1`  |
| 1149   | No file              | `3a2546136de1`  |
| 1144   | No file              | `3a2546136de1`  |
| 1137   | No file              | `3a2546136de1`  |
| 1132   | No file              | `3a2546136de1`  |
| 1127   | No file              | `3a2546136de1`  |
| 1122   | No file              | `3a2546136de1`  |
| 1118   | No file              | `3a2546136de1`  |
| 1114   | No file              | `3a2546136de1`  |
| 1109   | No file              | `3a2546136de1`  |
| 1102   | No file              | `3a2546136de1`  |
| 1096   | No file              | `3a2546136de1`  |
| 1088   | No file              | `3a2546136de1`  |
| 1081   | No file              | `3a2546136de1`  |
| 1076   | No file              | `3a2546136de1`  |
| 1069   | No file              | `3a2546136de1`  |
| 1064   | No file              | `3a2546136de1`  |
| 1058   | No file              | `3a2546136de1`  |
| 1051   | No file              | `3a2546136de1`  |
| 1044   | No file              | `3a2546136de1`  |
| 1036   | No file              | `3a2546136de1`  |
| 1026   | No file              | `3a2546136de1`  |
| 1016   | No file              | `3a2546136de1`  |
| 1009   | No file              | `3a2546136de1`  |
| 1005   | No file              | `3a2546136de1`  |
| 1000   | No file              | `3a2546136de1`  |
| 998    | No file              | `3a2546136de1`  |
| 990    | No file              | `3a2546136de1`  |
| 979    | No file              | `3a2546136de1`  |
| 972    | No file              | `3a2546136de1`  |
| 963    | No file              | `3a2546136de1`  |
| 955    | No file              | `3a2546136de1`  |
| 946    | No file              | `3a2546136de1`  |
| 938    | No file              | `3a2546136de1`  |
| 927    | No file              | `3a2546136de1`  |
| 911    | No file              | `3a2546136de1`  |
| 904    | No file              | `3a2546136de1`  |
| 899    | No file              | `3a2546136de1`  |
| 894    | No file              | `3a2546136de1`  |
| 885    | No file              | `3a2546136de1`  |
| 879    | No file              | `3a2546136de1`  |
| 872    | No file              | `3a2546136de1`  |
| 864    | No file              | `3a2546136de1`  |
| 855    | No file              | `3a2546136de1`  |
| 853    | No file              | `3a2546136de1`  |
| 845    | No file              | `3a2546136de1`  |
| 837    | No file              | `3a2546136de1`  |
| 829    | No file              | `3a2546136de1`  |
| 822    | No file              | `3a2546136de1`  |
| 814    | No file              | `3a2546136de1`  |
| 805    | No file              | `3a2546136de1`  |
| 794    | No file              | `3a2546136de1`  |
| 787    | No file              | `3a2546136de1`  |
| 780    | No file              | `3a2546136de1`  |
| 771    | No file              | `3a2546136de1`  |
| 760    | No file              | `3a2546136de1`  |
| 748    | No file              | `3a2546136de1`  |
| 741    | No file              | `3a2546136de1`  |
| 736    | No file              | `3a2546136de1`  |
| 731    | No file              | `3a2546136de1`  |
| 723    | No file              | `3a2546136de1`  |
| 711    | No file              | `3a2546136de1`  |
| 707    | No file              | `3a2546136de1`  |
| 697    | No file              | `3a2546136de1`  |
| 689    | No file              | `3a2546136de1`  |
| 683    | No file              | `3a2546136de1`  |
| 678    | No file              | `3a2546136de1`  |
| 670    | No file              | `3a2546136de1`  |
| 661    | No file              | `3a2546136de1`  |
| 656    | No file              | `3a2546136de1`  |
| 652    | No file              | `3a2546136de1`  |
| 643    | No file              | `3a2546136de1`  |
| 637    | No file              | `3a2546136de1`  |
| 630    | No file              | `3a2546136de1`  |
| 627    | No file              | `3a2546136de1`  |
| 621    | No file              | `3a2546136de1`  |
| 617    | No file              | `3a2546136de1`  |
| 615    | No file              | `3a2546136de1`  |
| 606    | No file              | `3a2546136de1`  |
| 599    | No file              | `3a2546136de1`  |
| 592    | No file              | `3a2546136de1`  |
| 586    | No file              | `3a2546136de1`  |
| 577    | No file              | `3a2546136de1`  |
| 569    | No file              | `3a2546136de1`  |
| 561    | No file              | `3a2546136de1`  |
| 554    | No file              | `3a2546136de1`  |
| 542    | No file              | `3a2546136de1`  |
| 532    | No file              | `3a2546136de1`  |
| 531    | No file              | `3a2546136de1`  |
| 526    | No file              | `3a2546136de1`  |
| 521    | No file              | `3a2546136de1`  |
| 517    | No file              | `3a2546136de1`  |
| 510    | No file              | `3a2546136de1`  |
| 508    | No file              | `3a2546136de1`  |
| 504    | No file              | `3a2546136de1`  |
| 497    | No file              | `3a2546136de1`  |
| 491    | No file              | `3a2546136de1`  |
| 485    | No file              | `3a2546136de1`  |
| 478    | No file              | `3a2546136de1`  |
| 472    | No file              | `3a2546136de1`  |
| 466    | No file              | `3a2546136de1`  |
| 457    | No file              | `3a2546136de1`  |
| 452    | No file              | `3a2546136de1`  |
| 449    | No file              | `3a2546136de1`  |
| 435    | No file              | `3a2546136de1`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                  |
| ------------------------- | -------- | ----------------------------------------------------- |
| `itemsubgroupoffset.dbss` | Required | Maps subgroup key to byte offset and record byte count |
| `languagedata_en.loc`     | Optional | Item names, LOC type 0 at `str_id1=item_id`           |

All multi-byte values are little-endian unless noted otherwise.

## Layout 2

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
| `+0x04` | bytes[12]               | unknown_04   | Always all zero                                                |
| `+0x10` | u32                     | entry_count  | Number of entries; `1`-`11,560`, never `0`                     |
| `+0x14` | Item Entry[entry_count] | entries      | See Item Entry                                                 |

`20 + 135 * entry_count` equals the offset row `data_size` on all 17,027 records of client 3537.

### Item Entry (135 bytes)

103,797 entries on client 3537, which the counts below come from. Most set only `item_key` and `price_option`. Field Names has the source of each name.

| Offset  | Type      | Field      | Notes                                                                  |
| ------- | --------- | ---------- | ---------------------------------------------------------------------- |
| `+0x00` | u32       | item_key   | `(enchant_level << 24) \| item_id`, the same packing as the `itemenchant.dbss` key; see `item_key` Packing |
| `+0x04` | bytes[12] | unknown_04 | Always `0`                                                             |
| `+0x10` | u8        | do_pet_add_drop | `1` on one entry (subgroup 4181, item 65741), else `0` |
| `+0x11` | u8        | unknown_11 | `1` on the 247 entries of subgroups 54001 and 55000, else `0`          |
| `+0x12` | i64       | min_count  | `-1` on 21,199 entries (subgroups 32xxx, 50xxx to 52xxx, 54001, 55xxx and 1300001), else `0`. See Field Names |
| `+0x1A` | i64       | max_count  | Same as `min_count` on every entry                                     |
| `+0x22` | i32       | intimacy_variation | Amity change of the purchase: `0` on 102,876 entries, negative on 921 (`-200` on 426, then `-370`, `-470`, `-50`, `-25`, `-100`, `-500`, `-300` and a few others) |
| `+0x26` | u8        | exploration_point | `2` or `4` on the 247 entries of subgroups 54001 and 55000, else `0`. In 55000 `4` is every packaged dried fish, `2` everything else |
| `+0x27` | bytes[7]  | unknown_27 | Always `0`                                                             |
| `+0x2E` | u8        | is_apply_random_price | `1` on 794 entries, else `0`                                |
| `+0x2F` | u8        | rent_time  | `1`, `2` or `3` on three entries, else `0`                             |
| `+0x30` | bytes[3]  | unknown_30 | Always `0`                                                             |
| `+0x33` | u32       | price_option | The item's price in this list, in millionths of its [itemenchant.dbss](itemenchant_dbss.md) price (Shop Prices): `1,000,000` on 102,941 entries, 226 below and 383 above it (up to `9,000,000`), and `0` on the 247 trade goods entries. Unaligned |
| `+0x37` | u8        | unknown_37 | `1` on the 247 entries of subgroups 54001 and 55000, else `0`          |
| `+0x38` | u8        | unknown_38 | Same as `unknown_37`                                                   |
| `+0x39` | bytes[2]  | unknown_39 | Always `0`                                                             |
| `+0x3B` | i64       | need_amount_for_stock | Stock at which the price is 100% (`1800` for Pepper Crate). Set on the 247 trade goods entries only, as are the next four fields and `get_exp_rate`. See Trade Goods Stock |
| `+0x43` | i64       | min_remain_amount_for_stock | Lowest stock: 30%, 65%, 75%, 85% or 95% of `need_amount_for_stock` (`1350` for Pepper Crate) |
| `+0x4B` | i64       | max_remain_amount_for_stock | Highest stock: 130% of `need_amount_for_stock` in 55000 (`2340` for Pepper Crate), 110% on the one entry of 54001 |
| `+0x53` | i64       | varied_amount_per_tick_for_stock | Stock change per tick (`117` for Pepper Crate, `-78` for Garlic Crate). The sign alternates +, - down the entries sorted by item ID |
| `+0x5B` | i64       | trading_count_unit_for_stock | Stock change that moves the price by 1%, always 1% of `need_amount_for_stock` (`18` for Pepper Crate) |
| `+0x63` | i64       | max_count_of_buy_from_npc_for_stock | Always `0` |
| `+0x6B` | i64       | reverse_amount_for_stock | Always `0` |
| `+0x73` | i64       | min_steady_amount_for_stock | Always `0` |
| `+0x7B` | i64       | max_steady_amount_for_stock | Always `0` |
| `+0x83` | u32       | get_exp_rate | EXP rate of the trade good (`640000` for Pepper Crate), `1,000,000` at most. Unaligned |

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

## Layout 1

The index key is a u16 and the record has 10 zero bytes before
`entry_count`, so no subgroup key is above `65535`. The Item Entry is the
same as in Layout 2; which two of the 12 zero bytes Layout 2 added is open,
as all of them are zero in both layouts. 16,826 of the 16,864 subgroups
of client 3482 hold the same entries byte for byte on client 3537; the
other 38 changed items.

### Subgroup Record (variable: 18 bytes + entries)

| Offset  | Type                    | Field        | Notes                                     |
| ------- | ----------------------- | ------------ | ----------------------------------------- |
| `+0x00` | u32                     | subgroup_key | `1309`-`65535`                            |
| `+0x04` | bytes[10]               | unknown_04   | Always all zero                           |
| `+0x0E` | u32                     | entry_count  | Unaligned                                 |
| `+0x12` | Item Entry[entry_count] | entries      |                                           |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                       |
| ------- | ---- | ----------- | ------------------------------------------- |
| `+0x00` | u16  | record_id   |                                             |
| `+0x02` | u32  | data_offset |                                             |
| `+0x06` | u32  | data_size   | Record byte count, `18 + 135 * entry_count` |

`end_of_rows` equals `8 + count * 10` (`166,908` on the 2026-09-27 client).

## `item_key` Packing

```text
item_id = item_key & 0xFFFFFF
enchant_level = item_key >> 24
```

`enchant_level` is `0` on 95,166 entries and `1`-`20` on the other 2,642: the entry hands out the item at that enhancement level. All 2,642 non-zero keys exist as `itemenchant.dbss` keys, and the levels fit the items: Manos Necklace at `1`-`5` (PRI to PEN), Kzarka Longsword at `15`, Blackstar Helmet at `19` (TET), Dim Tree Spirit's Armor at `20` (PEN).

## Shop Prices

An NPC shop sells an item for `trunc(price_option / 1,000,000 x buy_price)` and buys one for `trunc(price_option / 1,000,000 x sell_price)`, with `buy_price` and `sell_price` from the item's [itemenchant.dbss](itemenchant_dbss.md) block. I checked this in the game code of client 1784.

`price_option` is not a drop weight. The weights (`SelectRate_0` to `SelectRate_2`) are server-only columns of the same sheet and are not in this file (Field Names).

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

The entry fields are named from two sources. The 2016 client (build of 2016-01-11) ships with debug symbols, and its `gc::ItemGroupValue` holds `_itemKey`, `_selectRate`, a condition, `_isPetAddDrop`, `_minCount` (i64), `_maxCount` (i64), `_intimacy`, `_explorationExperience`, `_isApplyRandomPrice`, four more flags, nine i64 stock fields (`_needAmountForStock`, `_minRemainAmountForStock`, `_maxRemainAmountForStock`, `_variedAmountPerTickForStock`, `_tradingCountUnitForStock`, `_maxCountOfBuyFromNpcForStock`, `_reverseAmountForStock`, `_minSteadyAmountForStock`, `_maxSteadyAmountForStock`) and `_experience`. Its `gc::ItemSubGroupStaticStatus` keeps a `_totalPercent` next to the entry list. `_selectRate` and `_totalPercent` are not in this file.

The names and meanings come from the developer sheets of client 1784, joined on subgroup, item and enchant level. `ItemSubGroup_Table` sits in one workbook per use (shops, drops, house crafting, quest rewards and more). The trade goods are in `TradeItemGroup_Table`. A `%` before a column name marks it server-only: the sheet compiler leaves it out of the client's file.

| Field                 | `ItemSubGroup_Table` column | Client 1784 rows  | Client 3537 rows |
| --------------------- | --------------------------- | ----------------- | ---------------- |
| price_option          | `PriceOption`               | 49,666 of 49,666  | 46,103 of 46,113 |
| intimacy_variation    | `IntimacyVariation`         | 49,665 of 49,666  | 46,112 of 46,113 |
| is_apply_random_price | `ApplyRandomPrice`          | 49,654 of 49,666  | 46,103 of 46,113 |
| rent_time             | `RentTime`                  | 49,666 of 49,666  | 46,113 of 46,113 |
| do_pet_add_drop       | `DoPetAddDrop`              | 49,666 of 49,666  | 46,113 of 46,113 |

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

These seven match on all 271 trade goods rows of client 1784 and all 247 of client 3537. The nine i64 stock members of the 2016 struct fill `+0x3B` to `+0x82` in their member order, and `_experience` is the u32 after them. The four that are always `0` are named by that order. The sheet has `%ReverseAmountForStock`, `%MinSteadyAmountForStock` and `%MaxSteadyAmountForStock` as server-only columns, which fits the zeros.

`min_count` and `max_count` sit where the 2016 struct has `_minCount` and `_maxCount`, just before `_intimacy`. The `ItemSubGroup_Table` of a private server on client 519 has `-1` in `MinCount_0` and `MaxCount_0` on 6,720 rows where this file does too (client 3464). Where that sheet has a count (`1`, `20` to `40` ...) this file stores `0`: the client 1784 sheets mark both columns server-only.

## Open Questions

### The Trade Goods Flags

`unknown_11`, `unknown_37` and `unknown_38` are `1` on every entry of subgroups 54001 and 55000 and `0` everywhere else. The sheet's `isBuyItem` is `1` on the same rows, and `isSellingItem` is `0`, so the data does not tell which of the three is `isBuyItem` and what the other two are.
