# `baseobject.bss` Format

## Purpose

One row per placeable world object (furniture, crops, houses, tents,
barricades and siege buildings), keyed by the object's character ID: its
armor material, object kind, installation type, collision and siege tent
flags, the six
placement flags, the two world transforms and `hosueholdall.xml` index of
a house, and the house hull: floor layers of convex hulls, each hull a
list of planes. It
holds the numeric part of the 2016 `gc::ObjectStaticStatus`; the model
paths, icons and Korean house text of the same objects are in
[`characterobject.dbss`](../dbss/characterobject_dbss.md), which has a record for
every character ID here.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes     | Records                                              | Row bytes |
| ------ | -------------- | ---------------- | --------- | ---------------------------------------------------- | --------- |
| 6      | 3561 and later | `baseobject.bss` | 2,754,580 | 5,140 Row, 1,080 Hull Layer, 2,322 Hull, 28,214 Face | 68        |
| 5      | 3537           | `baseobject.bss` | 2,733,864 | 5,139 Row, 28,214 Face, 2,322 Hull, 1,080 Hull Layer | 68        |
| 4      | 1762 to 3483   | `baseobject.bss` | 4,762,336 | 5,131 Row, 28,202 Face, 2,321 Hull, 1,079 Hull Layer | 140       |
| 3      | 1333 to 1759   | `baseobject.bss` | 4,060,119 | 3,461 Row, 25,082 Face, 2,063 Hull, 978 Hull Layer   | 140       |
| 2      | 1316 to 1329   | `baseobject.bss` | 3,898,475 | 2,983 Row, 24,586 Face, 2,021 Hull, 966 Hull Layer   | 140       |
| 1      | 1267 to 1313   | `baseobject.bss` | 403,815   | 2,905 Row                                            | 139       |

| Layout | File             | Known                | Unknown        |
| ------ | ---------------- | -------------------- | -------------- |
| 6      | `baseobject.bss` | 2,749,440 B (99.8%)  | 5,140 B (0.2%) |
| 5      | `baseobject.bss` | 2,728,725 B (99.8%)  | 5,139 B (0.2%) |
| 4      | `baseobject.bss` | 4,757,205 B (99.9%)  | 5,131 B (0.1%) |
| 3      | `baseobject.bss` | 4,060,119 B (100.0%) | 0 B (0.0%)     |
| 2      | `baseobject.bss` | 3,898,475 B (100.0%) | 0 B (0.0%)     |
| 1      | `baseobject.bss` | 403,815 B (100.0%)   | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 6 | `e32632e9fa1a`  |
| 3561   | Layout 6 | `e32632e9fa1a`  |
| 3537   | Layout 5 | `e32632e9fa1a`  |
| 3483   | Layout 4 | `e32632e9fa1a`  |
| 3482   | Layout 4 | `e32632e9fa1a`  |
| 3474   | Layout 4 | `e32632e9fa1a`  |
| 3473   | Layout 4 | `e32632e9fa1a`  |
| 3464   | Layout 4 | `e32632e9fa1a`  |
| 3458   | Layout 4 | `e32632e9fa1a`  |
| 3454   | Layout 4 | `e32632e9fa1a`  |
| 3444   | Layout 4 | `e32632e9fa1a`  |
| 3435   | Layout 4 | `e32632e9fa1a`  |
| 3426   | Layout 4 | `e32632e9fa1a`  |
| 3418   | Layout 4 | `e32632e9fa1a`  |
| 3412   | Layout 4 | `e32632e9fa1a`  |
| 3402   | Layout 4 | `e32632e9fa1a`  |
| 3396   | Layout 4 | `e32632e9fa1a`  |
| 3387   | Layout 4 | `e32632e9fa1a`  |
| 3381   | Layout 4 | `e32632e9fa1a`  |
| 3373   | Layout 4 | `e32632e9fa1a`  |
| 3364   | Layout 4 | `e32632e9fa1a`  |
| 3356   | Layout 4 | `e32632e9fa1a`  |
| 3349   | Layout 4 | `e32632e9fa1a`  |
| 3342   | Layout 4 | `e32632e9fa1a`  |
| 3335   | Layout 4 | `e32632e9fa1a`  |
| 3326   | Layout 4 | `e32632e9fa1a`  |
| 3321   | Layout 4 | `e32632e9fa1a`  |
| 3314   | Layout 4 | `e32632e9fa1a`  |
| 3303   | Layout 4 | `e32632e9fa1a`  |
| 3302   | Layout 4 | `e32632e9fa1a`  |
| 3293   | Layout 4 | `e32632e9fa1a`  |
| 3283   | Layout 4 | `e32632e9fa1a`  |
| 3275   | Layout 4 | `e32632e9fa1a`  |
| 3267   | Layout 4 | `e32632e9fa1a`  |
| 3258   | Layout 4 | `e32632e9fa1a`  |
| 3251   | Layout 4 | `e32632e9fa1a`  |
| 3242   | Layout 4 | `e32632e9fa1a`  |
| 3235   | Layout 4 | `e32632e9fa1a`  |
| 3229   | Layout 4 | `e32632e9fa1a`  |
| 3212   | Layout 4 | `e32632e9fa1a`  |
| 3203   | Layout 4 | `e32632e9fa1a`  |
| 3193   | Layout 4 | `e32632e9fa1a`  |
| 3186   | Layout 4 | `e32632e9fa1a`  |
| 3177   | Layout 4 | `e32632e9fa1a`  |
| 3169   | Layout 4 | `e32632e9fa1a`  |
| 3158   | Layout 4 | `e32632e9fa1a`  |
| 3151   | Layout 4 | `e32632e9fa1a`  |
| 3144   | Layout 4 | `e32632e9fa1a`  |
| 3133   | Layout 4 | `e32632e9fa1a`  |
| 3125   | Layout 4 | `e32632e9fa1a`  |
| 3118   | Layout 4 | `e32632e9fa1a`  |
| 3111   | Layout 4 | `e32632e9fa1a`  |
| 3103   | Layout 4 | `e32632e9fa1a`  |
| 3095   | Layout 4 | `e32632e9fa1a`  |
| 3086   | Layout 4 | `e32632e9fa1a`  |
| 3072   | Layout 4 | `e32632e9fa1a`  |
| 3062   | Layout 4 | `e32632e9fa1a`  |
| 3052   | Layout 4 | `e32632e9fa1a`  |
| 3045   | Layout 4 | `e32632e9fa1a`  |
| 3037   | Layout 4 | `e32632e9fa1a`  |
| 3030   | Layout 4 | `e32632e9fa1a`  |
| 3021   | Layout 4 | `e32632e9fa1a`  |
| 3012   | Layout 4 | `e32632e9fa1a`  |
| 3002   | Layout 4 | `e32632e9fa1a`  |
| 2995   | Layout 4 | `e32632e9fa1a`  |
| 2987   | Layout 4 | `e32632e9fa1a`  |
| 2978   | Layout 4 | `e32632e9fa1a`  |
| 2970   | Layout 4 | `e32632e9fa1a`  |
| 2959   | Layout 4 | `e32632e9fa1a`  |
| 2951   | Layout 4 | `e32632e9fa1a`  |
| 2942   | Layout 4 | `e32632e9fa1a`  |
| 2935   | Layout 4 | `e32632e9fa1a`  |
| 2932   | Layout 4 | `e32632e9fa1a`  |
| 2923   | Layout 4 | `e32632e9fa1a`  |
| 2919   | Layout 4 | `e32632e9fa1a`  |
| 2907   | Layout 4 | `e32632e9fa1a`  |
| 2900   | Layout 4 | `e32632e9fa1a`  |
| 2891   | Layout 4 | `e32632e9fa1a`  |
| 2882   | Layout 4 | `e32632e9fa1a`  |
| 2872   | Layout 4 | `e32632e9fa1a`  |
| 2863   | Layout 4 | `e32632e9fa1a`  |
| 2855   | Layout 4 | `e32632e9fa1a`  |
| 2849   | Layout 4 | `e32632e9fa1a`  |
| 2844   | Layout 4 | `e32632e9fa1a`  |
| 2834   | Layout 4 | `e32632e9fa1a`  |
| 2825   | Layout 4 | `e32632e9fa1a`  |
| 2819   | Layout 4 | `e32632e9fa1a`  |
| 2811   | Layout 4 | `e32632e9fa1a`  |
| 2803   | Layout 4 | `e32632e9fa1a`  |
| 2794   | Layout 4 | `e32632e9fa1a`  |
| 2783   | Layout 4 | `e32632e9fa1a`  |
| 2774   | Layout 4 | `e32632e9fa1a`  |
| 2765   | Layout 4 | `e32632e9fa1a`  |
| 2756   | Layout 4 | `e32632e9fa1a`  |
| 2750   | Layout 4 | `e32632e9fa1a`  |
| 2743   | Layout 4 | `e32632e9fa1a`  |
| 2736   | Layout 4 | `e32632e9fa1a`  |
| 2726   | Layout 4 | `e32632e9fa1a`  |
| 2717   | Layout 4 | `e32632e9fa1a`  |
| 2709   | Layout 4 | `e32632e9fa1a`  |
| 2703   | Layout 4 | `e32632e9fa1a`  |
| 2695   | Layout 4 | `e32632e9fa1a`  |
| 2684   | Layout 4 | `e32632e9fa1a`  |
| 2672   | Layout 4 | `e32632e9fa1a`  |
| 2665   | Layout 4 | `e32632e9fa1a`  |
| 2657   | Layout 4 | `e32632e9fa1a`  |
| 2649   | Layout 4 | `e32632e9fa1a`  |
| 2644   | Layout 4 | `e32632e9fa1a`  |
| 2637   | Layout 4 | `e32632e9fa1a`  |
| 2629   | Layout 4 | `e32632e9fa1a`  |
| 2619   | Layout 4 | `e32632e9fa1a`  |
| 2612   | Layout 4 | `e32632e9fa1a`  |
| 2606   | Layout 4 | `e32632e9fa1a`  |
| 2602   | Layout 4 | `e32632e9fa1a`  |
| 2601   | Layout 4 | `e32632e9fa1a`  |
| 2592   | Layout 4 | `e32632e9fa1a`  |
| 2583   | Layout 4 | `e32632e9fa1a`  |
| 2575   | Layout 4 | `e32632e9fa1a`  |
| 2567   | Layout 4 | `e32632e9fa1a`  |
| 2560   | Layout 4 | `e32632e9fa1a`  |
| 2553   | Layout 4 | `e32632e9fa1a`  |
| 2545   | Layout 4 | `e32632e9fa1a`  |
| 2538   | Layout 4 | `e32632e9fa1a`  |
| 2529   | Layout 4 | `e32632e9fa1a`  |
| 2519   | Layout 4 | `e32632e9fa1a`  |
| 2513   | Layout 4 | `e32632e9fa1a`  |
| 2510   | Layout 4 | `e32632e9fa1a`  |
| 2507   | Layout 4 | `e32632e9fa1a`  |
| 2503   | Layout 4 | `e32632e9fa1a`  |
| 2498   | Layout 4 | `e32632e9fa1a`  |
| 2492   | Layout 4 | `e32632e9fa1a`  |
| 2487   | Layout 4 | `e32632e9fa1a`  |
| 2480   | Layout 4 | `e32632e9fa1a`  |
| 2474   | Layout 4 | `e32632e9fa1a`  |
| 2468   | Layout 4 | `e32632e9fa1a`  |
| 2460   | Layout 4 | `e32632e9fa1a`  |
| 2453   | Layout 4 | `e32632e9fa1a`  |
| 2444   | Layout 4 | `e32632e9fa1a`  |
| 2438   | Layout 4 | `e32632e9fa1a`  |
| 2434   | Layout 4 | `e32632e9fa1a`  |
| 2429   | Layout 4 | `e32632e9fa1a`  |
| 2421   | Layout 4 | `e32632e9fa1a`  |
| 2414   | Layout 4 | `e32632e9fa1a`  |
| 2407   | Layout 4 | `e32632e9fa1a`  |
| 2401   | Layout 4 | `e32632e9fa1a`  |
| 2397   | Layout 4 | `e32632e9fa1a`  |
| 2393   | Layout 4 | `e32632e9fa1a`  |
| 2384   | Layout 4 | `e32632e9fa1a`  |
| 2378   | Layout 4 | `e32632e9fa1a`  |
| 2372   | Layout 4 | `e32632e9fa1a`  |
| 2358   | Layout 4 | `e32632e9fa1a`  |
| 2352   | Layout 4 | `e32632e9fa1a`  |
| 2347   | Layout 4 | `e32632e9fa1a`  |
| 2343   | Layout 4 | `e32632e9fa1a`  |
| 2335   | Layout 4 | `e32632e9fa1a`  |
| 2327   | Layout 4 | `e32632e9fa1a`  |
| 2324   | Layout 4 | `e32632e9fa1a`  |
| 2319   | Layout 4 | `e32632e9fa1a`  |
| 2313   | Layout 4 | `e32632e9fa1a`  |
| 2308   | Layout 4 | `e32632e9fa1a`  |
| 2302   | Layout 4 | `e32632e9fa1a`  |
| 2295   | Layout 4 | `e32632e9fa1a`  |
| 2290   | Layout 4 | `e32632e9fa1a`  |
| 2284   | Layout 4 | `e32632e9fa1a`  |
| 2276   | Layout 4 | `e32632e9fa1a`  |
| 2269   | Layout 4 | `e32632e9fa1a`  |
| 2259   | Layout 4 | `e32632e9fa1a`  |
| 2250   | Layout 4 | `e32632e9fa1a`  |
| 2243   | Layout 4 | `e32632e9fa1a`  |
| 2235   | Layout 4 | `e32632e9fa1a`  |
| 2229   | Layout 4 | `e32632e9fa1a`  |
| 2224   | Layout 4 | `e32632e9fa1a`  |
| 2218   | Layout 4 | `e32632e9fa1a`  |
| 2215   | Layout 4 | `e32632e9fa1a`  |
| 2207   | Layout 4 | `e32632e9fa1a`  |
| 2203   | Layout 4 | `e32632e9fa1a`  |
| 2196   | Layout 4 | `e32632e9fa1a`  |
| 2192   | Layout 4 | `e32632e9fa1a`  |
| 2189   | Layout 4 | `e32632e9fa1a`  |
| 2183   | Layout 4 | `e32632e9fa1a`  |
| 2179   | Layout 4 | `e32632e9fa1a`  |
| 2171   | Layout 4 | `e32632e9fa1a`  |
| 2163   | Layout 4 | `e32632e9fa1a`  |
| 2156   | Layout 4 | `e32632e9fa1a`  |
| 2151   | Layout 4 | `e32632e9fa1a`  |
| 2147   | Layout 4 | `e32632e9fa1a`  |
| 2142   | Layout 4 | `e32632e9fa1a`  |
| 2138   | Layout 4 | `e32632e9fa1a`  |
| 2134   | Layout 4 | `e32632e9fa1a`  |
| 2130   | Layout 4 | `e32632e9fa1a`  |
| 2122   | Layout 4 | `e32632e9fa1a`  |
| 2107   | Layout 4 | `e32632e9fa1a`  |
| 2098   | Layout 4 | `e32632e9fa1a`  |
| 2089   | Layout 4 | `e32632e9fa1a`  |
| 2081   | Layout 4 | `e32632e9fa1a`  |
| 2073   | Layout 4 | `e32632e9fa1a`  |
| 2067   | Layout 4 | `e32632e9fa1a`  |
| 2063   | Layout 4 | `e32632e9fa1a`  |
| 2059   | Layout 4 | `e32632e9fa1a`  |
| 2052   | Layout 4 | `e32632e9fa1a`  |
| 2044   | Layout 4 | `e32632e9fa1a`  |
| 2039   | Layout 4 | `e32632e9fa1a`  |
| 2032   | Layout 4 | `e32632e9fa1a`  |
| 2025   | Layout 4 | `e32632e9fa1a`  |
| 2011   | Layout 4 | `e32632e9fa1a`  |
| 2005   | Layout 4 | `e32632e9fa1a`  |
| 2000   | Layout 4 | `e32632e9fa1a`  |
| 1996   | Layout 4 | `e32632e9fa1a`  |
| 1991   | Layout 4 | `e32632e9fa1a`  |
| 1985   | Layout 4 | `e32632e9fa1a`  |
| 1980   | Layout 4 | `e32632e9fa1a`  |
| 1969   | Layout 4 | `e32632e9fa1a`  |
| 1964   | Layout 4 | `e32632e9fa1a`  |
| 1958   | Layout 4 | `e32632e9fa1a`  |
| 1950   | Layout 4 | `e32632e9fa1a`  |
| 1945   | Layout 4 | `e32632e9fa1a`  |
| 1937   | Layout 4 | `e32632e9fa1a`  |
| 1933   | Layout 4 | `e32632e9fa1a`  |
| 1927   | Layout 4 | `e32632e9fa1a`  |
| 1921   | Layout 4 | `e32632e9fa1a`  |
| 1914   | Layout 4 | `e32632e9fa1a`  |
| 1908   | Layout 4 | `e32632e9fa1a`  |
| 1897   | Layout 4 | `e32632e9fa1a`  |
| 1892   | Layout 4 | `e32632e9fa1a`  |
| 1886   | Layout 4 | `e32632e9fa1a`  |
| 1881   | Layout 4 | `e32632e9fa1a`  |
| 1871   | Layout 4 | `e32632e9fa1a`  |
| 1866   | Layout 4 | `e32632e9fa1a`  |
| 1862   | Layout 4 | `e32632e9fa1a`  |
| 1854   | Layout 4 | `e32632e9fa1a`  |
| 1846   | Layout 4 | `e32632e9fa1a`  |
| 1838   | Layout 4 | `e32632e9fa1a`  |
| 1832   | Layout 4 | `e32632e9fa1a`  |
| 1826   | Layout 4 | `e32632e9fa1a`  |
| 1822   | Layout 4 | `e32632e9fa1a`  |
| 1818   | Layout 4 | `e32632e9fa1a`  |
| 1804   | Layout 4 | `e32632e9fa1a`  |
| 1794   | Layout 4 | `e32632e9fa1a`  |
| 1790   | Layout 4 | `e32632e9fa1a`  |
| 1784   | Layout 4 | `e32632e9fa1a`  |
| 1774   | Layout 4 | `e32632e9fa1a`  |
| 1771   | Layout 4 | `e32632e9fa1a`  |
| 1762   | Layout 4 | `e32632e9fa1a`  |
| 1759   | Layout 3 | `e32632e9fa1a`  |
| 1754   | Layout 3 | `e32632e9fa1a`  |
| 1749   | Layout 3 | `e32632e9fa1a`  |
| 1743   | Layout 3 | `e32632e9fa1a`  |
| 1737   | Layout 3 | `e32632e9fa1a`  |
| 1731   | Layout 3 | `e32632e9fa1a`  |
| 1725   | Layout 3 | `e32632e9fa1a`  |
| 1717   | Layout 3 | `e32632e9fa1a`  |
| 1710   | Layout 3 | `e32632e9fa1a`  |
| 1704   | Layout 3 | `e32632e9fa1a`  |
| 1698   | Layout 3 | `e32632e9fa1a`  |
| 1690   | Layout 3 | `e32632e9fa1a`  |
| 1685   | Layout 3 | `e32632e9fa1a`  |
| 1680   | Layout 3 | `e32632e9fa1a`  |
| 1674   | Layout 3 | `e32632e9fa1a`  |
| 1668   | Layout 3 | `e32632e9fa1a`  |
| 1659   | Layout 3 | `e32632e9fa1a`  |
| 1649   | Layout 3 | `e32632e9fa1a`  |
| 1642   | Layout 3 | `e32632e9fa1a`  |
| 1636   | Layout 3 | `e32632e9fa1a`  |
| 1628   | Layout 3 | `e32632e9fa1a`  |
| 1622   | Layout 3 | `e32632e9fa1a`  |
| 1614   | Layout 3 | `e32632e9fa1a`  |
| 1608   | Layout 3 | `e32632e9fa1a`  |
| 1602   | Layout 3 | `e32632e9fa1a`  |
| 1598   | Layout 3 | `e32632e9fa1a`  |
| 1594   | Layout 3 | `e32632e9fa1a`  |
| 1590   | Layout 3 | `e32632e9fa1a`  |
| 1587   | Layout 3 | `e32632e9fa1a`  |
| 1584   | Layout 3 | `e32632e9fa1a`  |
| 1579   | Layout 3 | `e32632e9fa1a`  |
| 1572   | Layout 3 | `e32632e9fa1a`  |
| 1565   | Layout 3 | `e32632e9fa1a`  |
| 1559   | Layout 3 | `e32632e9fa1a`  |
| 1554   | Layout 3 | `e32632e9fa1a`  |
| 1547   | Layout 3 | `e32632e9fa1a`  |
| 1537   | Layout 3 | `e32632e9fa1a`  |
| 1529   | Layout 3 | `e32632e9fa1a`  |
| 1524   | Layout 3 | `e32632e9fa1a`  |
| 1519   | Layout 3 | `e32632e9fa1a`  |
| 1509   | Layout 3 | `e32632e9fa1a`  |
| 1506   | Layout 3 | `e32632e9fa1a`  |
| 1504   | Layout 3 | `e32632e9fa1a`  |
| 1500   | Layout 3 | `e32632e9fa1a`  |
| 1493   | Layout 3 | `e32632e9fa1a`  |
| 1489   | Layout 3 | `e32632e9fa1a`  |
| 1485   | Layout 3 | `e32632e9fa1a`  |
| 1481   | Layout 3 | `e32632e9fa1a`  |
| 1474   | Layout 3 | `e32632e9fa1a`  |
| 1466   | Layout 3 | `e32632e9fa1a`  |
| 1462   | Layout 3 | `e32632e9fa1a`  |
| 1459   | Layout 3 | `e32632e9fa1a`  |
| 1453   | Layout 3 | `e32632e9fa1a`  |
| 1450   | Layout 3 | `e32632e9fa1a`  |
| 1445   | Layout 3 | `e32632e9fa1a`  |
| 1439   | Layout 3 | `e32632e9fa1a`  |
| 1433   | Layout 3 | `e32632e9fa1a`  |
| 1430   | Layout 3 | `e32632e9fa1a`  |
| 1426   | Layout 3 | `e32632e9fa1a`  |
| 1421   | Layout 3 | `e32632e9fa1a`  |
| 1417   | Layout 3 | `e32632e9fa1a`  |
| 1416   | Layout 3 | `e32632e9fa1a`  |
| 1409   | Layout 3 | `e32632e9fa1a`  |
| 1405   | Layout 3 | `e32632e9fa1a`  |
| 1401   | Layout 3 | `e32632e9fa1a`  |
| 1396   | Layout 3 | `e32632e9fa1a`  |
| 1391   | Layout 3 | `e32632e9fa1a`  |
| 1390   | Layout 3 | `e32632e9fa1a`  |
| 1386   | Layout 3 | `e32632e9fa1a`  |
| 1381   | Layout 3 | `e32632e9fa1a`  |
| 1379   | Layout 3 | `e32632e9fa1a`  |
| 1372   | Layout 3 | `e32632e9fa1a`  |
| 1366   | Layout 3 | `e32632e9fa1a`  |
| 1364   | Layout 3 | `e32632e9fa1a`  |
| 1363   | Layout 3 | `e32632e9fa1a`  |
| 1360   | Layout 3 | `e32632e9fa1a`  |
| 1358   | Layout 3 | `e32632e9fa1a`  |
| 1355   | Layout 3 | `e32632e9fa1a`  |
| 1351   | Layout 3 | `e32632e9fa1a`  |
| 1348   | Layout 3 | `e32632e9fa1a`  |
| 1346   | Layout 3 | `e32632e9fa1a`  |
| 1341   | Layout 3 | `e32632e9fa1a`  |
| 1340   | Layout 3 | `e32632e9fa1a`  |
| 1338   | Layout 3 | `e32632e9fa1a`  |
| 1335   | Layout 3 | `e32632e9fa1a`  |
| 1333   | Layout 3 | `e32632e9fa1a`  |
| 1329   | Layout 2 | `e32632e9fa1a`  |
| 1327   | Layout 2 | `e32632e9fa1a`  |
| 1324   | Layout 2 | `e32632e9fa1a`  |
| 1321   | Layout 2 | `e32632e9fa1a`  |
| 1319   | Layout 2 | `e32632e9fa1a`  |
| 1318   | Layout 2 | `e32632e9fa1a`  |
| 1316   | Layout 2 | `e32632e9fa1a`  |
| 1313   | Layout 1 | `e32632e9fa1a`  |
| 1311   | Layout 1 | `e32632e9fa1a`  |
| 1309   | Layout 1 | `e32632e9fa1a`  |
| 1304   | Layout 1 | `e32632e9fa1a`  |
| 1292   | Layout 1 | `e32632e9fa1a`  |
| 1286   | Layout 1 | `e32632e9fa1a`  |
| 1280   | Layout 1 | `e32632e9fa1a`  |
| 1276   | Layout 1 | `e32632e9fa1a`  |
| 1267   | Layout 1 | `e32632e9fa1a`  |
| 1261   | No file  | `e32632e9fa1a`  |
| 1256   | No file  | `e32632e9fa1a`  |
| 1250   | No file  | `e32632e9fa1a`  |
| 1246   | No file  | `e32632e9fa1a`  |
| 1239   | No file  | `e32632e9fa1a`  |
| 1230   | No file  | `e32632e9fa1a`  |
| 1226   | No file  | `e32632e9fa1a`  |
| 1220   | No file  | `e32632e9fa1a`  |
| 1217   | No file  | `e32632e9fa1a`  |
| 1211   | No file  | `e32632e9fa1a`  |
| 1210   | No file  | `e32632e9fa1a`  |
| 1208   | No file  | `e32632e9fa1a`  |
| 1203   | No file  | `e32632e9fa1a`  |
| 1197   | No file  | `e32632e9fa1a`  |
| 1194   | No file  | `e32632e9fa1a`  |
| 1192   | No file  | `e32632e9fa1a`  |
| 1187   | No file  | `e32632e9fa1a`  |
| 1183   | No file  | `e32632e9fa1a`  |
| 1177   | No file  | `e32632e9fa1a`  |
| 1173   | No file  | `e32632e9fa1a`  |
| 1167   | No file  | `e32632e9fa1a`  |
| 1164   | No file  | `e32632e9fa1a`  |
| 1156   | No file  | `e32632e9fa1a`  |
| 1149   | No file  | `e32632e9fa1a`  |
| 1144   | No file  | `e32632e9fa1a`  |
| 1137   | No file  | `e32632e9fa1a`  |
| 1132   | No file  | `e32632e9fa1a`  |
| 1127   | No file  | `e32632e9fa1a`  |
| 1122   | No file  | `e32632e9fa1a`  |
| 1118   | No file  | `e32632e9fa1a`  |
| 1114   | No file  | `e32632e9fa1a`  |
| 1109   | No file  | `e32632e9fa1a`  |
| 1102   | No file  | `e32632e9fa1a`  |
| 1096   | No file  | `e32632e9fa1a`  |
| 1088   | No file  | `e32632e9fa1a`  |
| 1081   | No file  | `e32632e9fa1a`  |
| 1076   | No file  | `e32632e9fa1a`  |
| 1069   | No file  | `e32632e9fa1a`  |
| 1064   | No file  | `e32632e9fa1a`  |
| 1058   | No file  | `e32632e9fa1a`  |
| 1051   | No file  | `e32632e9fa1a`  |
| 1044   | No file  | `e32632e9fa1a`  |
| 1036   | No file  | `e32632e9fa1a`  |
| 1026   | No file  | `e32632e9fa1a`  |
| 1016   | No file  | `e32632e9fa1a`  |
| 1009   | No file  | `e32632e9fa1a`  |
| 1005   | No file  | `e32632e9fa1a`  |
| 1000   | No file  | `e32632e9fa1a`  |
| 998    | No file  | `e32632e9fa1a`  |
| 990    | No file  | `e32632e9fa1a`  |
| 979    | No file  | `e32632e9fa1a`  |
| 972    | No file  | `e32632e9fa1a`  |
| 963    | No file  | `e32632e9fa1a`  |
| 955    | No file  | `e32632e9fa1a`  |
| 946    | No file  | `e32632e9fa1a`  |
| 938    | No file  | `e32632e9fa1a`  |
| 927    | No file  | `e32632e9fa1a`  |
| 911    | No file  | `e32632e9fa1a`  |
| 904    | No file  | `e32632e9fa1a`  |
| 899    | No file  | `e32632e9fa1a`  |
| 894    | No file  | `e32632e9fa1a`  |
| 885    | No file  | `e32632e9fa1a`  |
| 879    | No file  | `e32632e9fa1a`  |
| 872    | No file  | `e32632e9fa1a`  |
| 864    | No file  | `e32632e9fa1a`  |
| 855    | No file  | `e32632e9fa1a`  |
| 853    | No file  | `e32632e9fa1a`  |
| 845    | No file  | `e32632e9fa1a`  |
| 837    | No file  | `e32632e9fa1a`  |
| 829    | No file  | `e32632e9fa1a`  |
| 822    | No file  | `e32632e9fa1a`  |
| 814    | No file  | `e32632e9fa1a`  |
| 805    | No file  | `e32632e9fa1a`  |
| 794    | No file  | `e32632e9fa1a`  |
| 787    | No file  | `e32632e9fa1a`  |
| 780    | No file  | `e32632e9fa1a`  |
| 771    | No file  | `e32632e9fa1a`  |
| 760    | No file  | `e32632e9fa1a`  |
| 748    | No file  | `e32632e9fa1a`  |
| 741    | No file  | `e32632e9fa1a`  |
| 736    | No file  | `e32632e9fa1a`  |
| 731    | No file  | `e32632e9fa1a`  |
| 723    | No file  | `e32632e9fa1a`  |
| 711    | No file  | `e32632e9fa1a`  |
| 707    | No file  | `e32632e9fa1a`  |
| 697    | No file  | `e32632e9fa1a`  |
| 689    | No file  | `e32632e9fa1a`  |
| 683    | No file  | `e32632e9fa1a`  |
| 678    | No file  | `e32632e9fa1a`  |
| 670    | No file  | `e32632e9fa1a`  |
| 661    | No file  | `e32632e9fa1a`  |
| 656    | No file  | `e32632e9fa1a`  |
| 652    | No file  | `e32632e9fa1a`  |
| 643    | No file  | `e32632e9fa1a`  |
| 637    | No file  | `e32632e9fa1a`  |
| 630    | No file  | `e32632e9fa1a`  |
| 627    | No file  | `e32632e9fa1a`  |
| 621    | No file  | `e32632e9fa1a`  |
| 617    | No file  | `e32632e9fa1a`  |
| 615    | No file  | `e32632e9fa1a`  |
| 606    | No file  | `e32632e9fa1a`  |
| 599    | No file  | `e32632e9fa1a`  |
| 592    | No file  | `e32632e9fa1a`  |
| 586    | No file  | `e32632e9fa1a`  |
| 577    | No file  | `e32632e9fa1a`  |
| 569    | No file  | `e32632e9fa1a`  |
| 561    | No file  | `e32632e9fa1a`  |
| 554    | No file  | `e32632e9fa1a`  |
| 542    | No file  | `e32632e9fa1a`  |
| 532    | No file  | `e32632e9fa1a`  |
| 531    | No file  | `e32632e9fa1a`  |
| 526    | No file  | `e32632e9fa1a`  |
| 521    | No file  | `e32632e9fa1a`  |
| 517    | No file  | `e32632e9fa1a`  |
| 510    | No file  | `e32632e9fa1a`  |
| 508    | No file  | `e32632e9fa1a`  |
| 504    | No file  | `e32632e9fa1a`  |
| 497    | No file  | `e32632e9fa1a`  |
| 491    | No file  | `e32632e9fa1a`  |
| 485    | No file  | `e32632e9fa1a`  |
| 478    | No file  | `e32632e9fa1a`  |
| 472    | No file  | `e32632e9fa1a`  |
| 466    | No file  | `e32632e9fa1a`  |
| 457    | No file  | `e32632e9fa1a`  |
| 452    | No file  | `e32632e9fa1a`  |
| 449    | No file  | `e32632e9fa1a`  |
| 435    | No file  | `e32632e9fa1a`  |

<!-- versions:end -->

## Companion Files

The handler reads no companion file. Names come from LOC type `6` and icons
from the character icon index, both keyed by `character_id`.

All multi-byte values are little-endian.

## Layout 6

Client 3561 widened `character_id`, a character key, to a u32.
`maid_key` grew the same way. The hex in an `unknown_<hex>` name is the offset
in Layout 5.

### File Layout

| Offset              | Type           | Field              | Notes                                         |
| ------------------- | -------------- | ------------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic              | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count          | Number of rows                                |
| `+0x08`             | Row[row_count] | rows               | See Row                                       |
| `rows+0x00`         | String Table   | string_table       | See String Table                              |
| `string_table+0x00` | u32            | string_table_start | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero               | `0`                                           |

### Row (variable: 160 bytes + hull layers)

| Offset        | Type                    | Field             | Notes                                                                 |
| ------------- | ----------------------- | ----------------- | --------------------------------------------------------------------- |
| `+0x00`       | u32                     | character_id      | Object character; unique, rows not sorted                             |
| `+0x04`       | u8                      | armor_material    | `100` on houses and furniture, `4`, `6`, `7` or `0` on the other kinds; see Notes |
| `+0x05`       | u8                      | object_kind       | Same value as `object_kind` in `characterobject.dbss`; see [Object Kinds](../dbss/characterobject_dbss.md#object-kinds) |
| `+0x06`       | u8                      | installation_type | `CppEnums.InstallationType`; see [Installation Types](#installation-types) |
| `+0x07`       | f32[4][4]               | parent_world_tm   | World transform of the house building; identity except on houses; see [House Transforms](#house-transforms) |
| `+0x47`       | f32[4][4]               | child_world_tm    | World transform of the house's household mesh; identity except on houses |
| `+0x87`       | i32                     | household_index   | Index of the house's `<info>` in `hosueholdall.xml`; `-1` except on houses |
| `+0x8B`       | u8                      | is_collision      | `0` or `1`                                                            |
| `+0x8C`       | u8                      | is_siege_tent     | `1` on 45 rows, all of kinds `4`, `6` and `8` (King, Lord and Village tents), else `0` |
| `+0x8D`       | u8                      | unknown_8b        | `1` on siege buildings, else `0`. Same value as `unknown_04` in `characterobject.dbss`. See Open Questions |
| `+0x8E`       | u32                     | floor_count       | Always equal to `layer_count`                                   |
| `+0x92`       | u32                     | layer_count       | Hull layers that follow, one per floor, `0` to `4`                                         |
| `+0x96`       | Hull Layer[layer_count = floor_count] | layers            | See Hull Layer                                                        |
| `layers+0x00` | u32                     | maid_key          | The row's own `character_id` on 25 maid rows, else `0`. See [Maid Key](#maid-key) |
| `layers+0x04` | u8                      | is_inside         | Place flag: can be placed inside a house                              |
| `layers+0x05` | u8                      | is_outside        | Place flag: can be placed outside                                     |
| `layers+0x06` | u8                      | is_floor          | Place flag                                                            |
| `layers+0x07` | u8                      | is_wall           | Place flag                                                            |
| `layers+0x08` | u8                      | is_on_the_table   | Place flag                                                            |
| `layers+0x09` | u8                      | is_carpet         | Place flag                                                            |

Every field up to `unknown_8b` and the six place flags hold the same value as
the field of that name (`unknown_04` for `unknown_8b`) in the
`characterobject.dbss` record of the same character, on every row of clients
1784, 3483 and 3561.

### Hull Layer (variable: 4 bytes + hulls)

| Offset  | Type             | Field      | Notes                            |
| ------- | ---------------- | ---------- | -------------------------------- |
| `+0x00` | u32              | hull_count | Hulls in this layer; `1` to `17` |
| `+0x04` | Hull[hull_count] | hulls      | See Hull                         |

### Hull (variable: 4 bytes + faces)

| Offset  | Type             | Field      | Notes              |
| ------- | ---------------- | ---------- | ------------------ |
| `+0x00` | u32              | face_count | Faces in this hull |
| `+0x04` | Face[face_count] | faces      | See Face           |

### Face (68 bytes)

One bounding plane of a convex hull.

| Offset  | Type      | Field      | Notes                                                     |
| ------- | --------- | ---------- | --------------------------------------------------------- |
| `+0x00` | f32       | distance   | Plane distance: `-(normal . origin)` on every face        |
| `+0x04` | f32[3]    | normal     | Unit normal (x, y, z) of the plane                        |
| `+0x10` | f32[3]    | origin     | A point on the plane                                      |
| `+0x1C` | f32[3][3] | points     | Three points (x, y, z), all on the plane; the first equals `origin` |
| `+0x40` | i32       | neg_norm_bit_mask | `0` on every face. See [Face Tail](#face-tail)                     |

On client 3537 all 28,214 faces have a unit `normal`, a `distance` equal
to `-(normal . origin)` and three `points` that satisfy the plane
equation. The 2016 `pa::PlaneExtended` holds `_distance`, `_normal`,
`_origin`, a three-point `_pointList` and `_negNormBitMask` in that order,
68 bytes, the size of this face.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                  |
| ------- | ------------------ | ------------ | ---------------------- |
| `+0x00` | u32                | string_count | `0`                    |
| `+0x04` | pstr[string_count] | strings      | Empty; no field points here |

## Layout 5

`character_id` and `maid_key` are u16.

### Row (variable: 156 bytes + hull layers)

| Offset        | Type                    | Field             | Notes                                                                 |
| ------------- | ----------------------- | ----------------- | --------------------------------------------------------------------- |
| `+0x00`       | u16                     | character_id | |
| `+0x02`       | u8                      | armor_material | |
| `+0x03`       | u8                      | object_kind | |
| `+0x04`       | u8                      | installation_type | |
| `+0x05`       | f32[4][4]               | parent_world_tm | |
| `+0x45`       | f32[4][4]               | child_world_tm | |
| `+0x85`       | i32                     | household_index | |
| `+0x89`       | u8                      | is_collision | |
| `+0x8A`       | u8                      | is_siege_tent | |
| `+0x8B`       | u8                      | unknown_8b | |
| `+0x8C`       | u32                     | floor_count | |
| `+0x90`       | u32                     | layer_count | |
| `+0x94`       | Hull Layer[layer_count = floor_count] | layers | |
| `layers+0x00` | u16                     | maid_key          | |
| `layers+0x02` | u8                      | is_inside | |
| `layers+0x03` | u8                      | is_outside | |
| `layers+0x04` | u8                      | is_floor | |
| `layers+0x05` | u8                      | is_wall | |
| `layers+0x06` | u8                      | is_on_the_table | |
| `layers+0x07` | u8                      | is_carpet | |

## Layout 4

A face stores its three points three times, so it is 140 bytes. All 940 rows with hull
layers on client 3482 have the same faces on client 3537 by
`character_id`: each client 3537 face is the client 3482 face without the
two copies of `points`.

### Face (140 bytes)

| Offset  | Type      | Field      | Notes |
| ------- | --------- | ---------- | ----- |
| `+0x00` | f32       | distance   |       |
| `+0x04` | f32[3]    | normal     |       |
| `+0x10` | f32[3]    | origin     |       |
| `+0x1C` | f32[3][3] | points     | Three points (x, y, z), all on the plane. The first equals `origin` |
| `+0x40` | f32[3][3] | points_dup | Same bytes as `points` on all 28,202 faces of client 3483 and 25,082 of client 1784 |
| `+0x64` | f32[3][3] | points_dup2 | Same check |
| `+0x88` | i32       | neg_norm_bit_mask | `0` on every face |

## Layout 3

The row has no `unknown_8b` yet, so it is one byte shorter. Field names
keep Layout 5's offsets.

### Row (variable: 155 bytes + hull layers)

| Offset        | Type                    | Field             | Notes |
| ------------- | ----------------------- | ----------------- | ----- |
| `+0x00`       | u16                     | character_id      |       |
| `+0x02`       | u8                      | armor_material    |       |
| `+0x03`       | u8                      | object_kind       |       |
| `+0x04`       | u8                      | installation_type |       |
| `+0x05`       | f32[4][4]               | parent_world_tm   |       |
| `+0x45`       | f32[4][4]               | child_world_tm    |       |
| `+0x85`       | i32                     | household_index   |       |
| `+0x89`       | u8                      | is_collision      | Same value as on client 1784 on all 3,461 rows client 1759 shares with it |
| `+0x8A`       | u8                      | is_siege_tent     | Same check, 3,461 of 3,461 |
| `+0x8B`       | u32                     | floor_count       |       |
| `+0x8F`       | u32                     | layer_count       |       |
| `+0x93`       | Hull Layer[layer_count = floor_count] | layers            |       |
| `layers+0x00` | u16                     | maid_key          |       |
| `layers+0x02` | u8                      | is_inside         |       |
| `layers+0x03` | u8                      | is_outside        |       |
| `layers+0x04` | u8                      | is_floor          |       |
| `layers+0x05` | u8                      | is_wall           |       |
| `layers+0x06` | u8                      | is_on_the_table   |       |
| `layers+0x07` | u8                      | is_carpet         |       |

## Layout 2

The row ends at `maid_key`: the six place flags come with Layout
3. Every field holds the same value as on client 1333 on all 2,983 rows of
client 1329.

### Row (variable: 149 bytes + hull layers)

| Offset        | Type                    | Field             | Notes |
| ------------- | ----------------------- | ----------------- | ----- |
| `+0x00`       | u16                     | character_id      |       |
| `+0x02`       | u8                      | armor_material    |       |
| `+0x03`       | u8                      | object_kind       |       |
| `+0x04`       | u8                      | installation_type |       |
| `+0x05`       | f32[4][4]               | parent_world_tm   |       |
| `+0x45`       | f32[4][4]               | child_world_tm    |       |
| `+0x85`       | i32                     | household_index   |       |
| `+0x89`       | u8                      | is_collision      |       |
| `+0x8A`       | u8                      | is_siege_tent     |       |
| `+0x8B`       | u32                     | floor_count       |       |
| `+0x8F`       | u32                     | layer_count       |       |
| `+0x93`       | Hull Layer[layer_count = floor_count] | layers            |       |
| `layers+0x00` | u16                     | maid_key          | The row's own `character_id` on the maid dolls 18951 to 18967 (client 1329), else `0` |

## Layout 1

The row has no hull layers and no `maid_key`, so every row is 139
bytes. All 2,905 rows of client 1313 hold the same values as on client
1333 in the fields both layouts have.

### Row (139 bytes)

| Offset  | Type      | Field             | Notes |
| ------- | --------- | ----------------- | ----- |
| `+0x00` | u16       | character_id      |       |
| `+0x02` | u8        | armor_material    |       |
| `+0x03` | u8        | object_kind       |       |
| `+0x04` | u8        | installation_type |       |
| `+0x05` | f32[4][4] | parent_world_tm   |       |
| `+0x45` | f32[4][4] | child_world_tm    |       |
| `+0x85` | i32       | household_index   |       |
| `+0x89` | u8        | is_collision      |       |
| `+0x8A` | u8        | is_siege_tent     |       |

## Installation Types

`CppEnums.InstallationType` in `global_define_cpp_enum.luac` (client 3482)
names the values `0` Default to `39` EventPersonalTent. Rows per value on
client 3483:

| Value | Enum name     | Rows  | Value | Enum name          | Rows |
| ----- | ------------- | ----- | ----- | ------------------ | ---- |
| 0     | Default       | 2,648 | 21    | Alchemy            | 13   |
| 1     | Carpenter     | 78    | 22    | JukeBox            | 58   |
| 2     | Alchemy1      | 72    | 23    | Pet                | 1    |
| 3     | Founding      | 74    | 24    | WallPaper          | 95   |
| 4     | Cooking       | 12    | 25    | FloorMaterial      | 89   |
| 5     | Forging       | 85    | 26    | Chandelier         | 88   |
| 6     | Treasure      | 102   | 27    | Curtain            | 20   |
| 7     | Smithing      | 97    | 28    | Scarecrow          | 1    |
| 8     | Weaving       | 75    | 29    | Waterway           | 1    |
| 9     | Bed           | 73    | 30    | Maid               | 27   |
| 10    | Havest        | 375   | 31    | Curtain_Tied       | 16   |
| 11    | Mortar        | 1     | 32    | LivestockHarvest   | 11   |
| 12    | Anvil         | 1     | 33    | FirePlace          | 3    |
| 13    | Stump         | 1     | 34    | InstanceWater      | 5    |
| 14    | FireBowl      | 1     | 35    | Shelf              | 9    |
| 17    | Buff          | 635   | 36    | Bath               | 3    |
| 19    | Bookcase      | 115   | 38    | MansionTree        | 243  |
| 20    | WarehouseBox  | 2     | 39    | EventPersonalTent  | 1    |

Values `15`, `16` and `18` (`Reserve_15`, `Reserve_16`, `Reserve_18`) and
`37` (`FurnitureWarehouse`) hold no row.

## House Transforms

`parent_world_tm`, `child_world_tm` and `household_index` are set on the
same 865 rows of client 3483, the house kinds `5` (815), `1` (25), `9`
(17) and `36` (8), the kinds whose `characterobject.dbss` record holds
house texts. On the other 4,266 rows both matrices are the identity and
`household_index` is `-1`.

`gamecommondata/hosueholdall.xml` (the client's spelling) holds one
`<info>` per house scene, 872 on client 3483, each with its floors, doors
and windows. `household_index` is the position of the house's `<info>` in
that file, counted from `0`, and that `<info>` has the row's
`character_id` as `_householdHashCode`: 865 of 865 house rows. Morning
Light Nampo 1 (3823) is the first `<info>`, Arehaza 1-1 to 2-2 the last
four (`868` to `871`). No row points at the other 7, `433` to `439`, whose
`_householdHashCode` is no `baseobject.bss` key (`22_Mention/STR/` meshes).

On a house row both matrices are a rotation with a translation in world
coordinates in the fourth row. The first three rows of the two matrices are
the same on every row; the translations are up to 4,539 units apart. The
`<info>` the index points at holds both:

| Field             | `hosueholdall.xml` attribute               | Matching house rows (client 3483) |
| ----------------- | ------------------------------------------ | --------------------------------- |
| `parent_world_tm` | `_matParentInfo.11` to `_matParentInfo.44` | 865 of 865, all 16 values         |
| `child_world_tm`  | `_position.x`, `.y`, `.z`                  | 865 of 865, the translation       |

Morning Light Nampo 1 has its `parent_world_tm` translation at x
`-1290587`, y `-7794`, z `1135967`, where its `<info>` places the building
(`_parentMeshName` `Ori_Str_FarmHouse_01.pam`), and its `child_world_tm`
translation at `-1290747`, `-7526`, `1135993`, the household mesh
(`_householdMeshName` `Ori_Str_FarmHouse_01_HH.pam`). On client 1329 the file
writes `_matParentPos` (the translation only) in place of
`_matParentInfo`, and all 793 house rows match it and `_position` the same
way.

## Field Names

The `Object_Table` sheet of the version 1784 server datasheets shares 3,497
character IDs with client 3483:

| Field             | `Object_Table` column | Matching rows    |
| ----------------- | --------------------- | ---------------- |
| armor_material    | `ArmorMaterial`       | 156 of 157 set cells; `100` in all 3,332 empty ones |
| object_kind       | `ObjectKind`          | 3,497 of 3,497   |
| installation_type | `InstallationType`    | 3,497 of 3,497   |
| is_collision      | `IsCollision`         | 3,497 of 3,497   |
| is_inside         | `IsInside`            | 3,497 of 3,497   |
| is_outside        | `IsOutside`           | 3,497 of 3,497   |
| is_floor          | `IsFloor`             | 3,492 of 3,497   |
| is_wall           | `IsWall`              | 3,497 of 3,497   |
| is_on_the_table   | `IsOnTheTable`        | 3,275 of 3,497   |
| is_carpet         | `IsCarpet`            | 3,497 of 3,497   |

The other nine match on every shared row of the client 1784 `baseobject.bss`
(3,480 rows) and of the `baseobject.bss` a private server compiled from the same
sheets (3,523 rows), so the misses on client 3483 are values changed since.
`ArmorMaterial` is empty on most rows; the compiled file holds `100` for every
empty cell and the cell's value for the other 160. The one miss on client 3483
is Field Command Post (2097): `7` in the sheet, `6` in the client. On 8 house
rows (2111 to 2113, 2229, 2230, 2411 to 2413) the `ArmorMaterial` cell reads as
description text; they are left out of the counts. `is_siege_tent` has no
column; it keeps the name `characterobject.dbss` gives the same byte.
The 2016 `gc::ObjectStaticStatus` holds `_isCollision`,
then `_numberFloor` (`floor_count`) and `_floorBound` (`layers`), a list of lists of `pa::Convex` (each a
list of `pa::PlaneExtended`): the same nesting as layers, hulls and faces.

The house fields have no sheet column; they are named from the client's
`hosueholdall.xml` (see House Transforms) and the 2016 structs. The 2016
`PAHouseSceneBaseInfo` holds `_householdName`, `_householdMeshName`,
`_parentMeshName`, the floor and door lists, `_matParentWorldTM`,
`_householdHashCode` and `_position`, the attributes of an `<info>` (the
XML writes the matrix as `_matParentInfo`). The 2016
`gc::ObjectStaticStatus` points at its house with `_paHouseSceneBaseInfo`,
the field `household_index` stands for, and holds `_matParentWorldTM` and
`_matChildWorldTM`. `parent_world_tm` equals the `<info>` matrix.
`child_world_tm` carries `_position`, and the 2016
`ObjectStaticStatusWrapper::getHousePosX` to `getHousePosZ` return
`_matChildWorldTM` `_41` to `_43`, its translation.

## Notes

- The rows keep no key order.
- The character IDs are the same set as the `characterobject.dbss` keys:
  5,131 on client 3483, with no ID in only one of the two files.
- Furniture rows (kind `2`) have no hull layers. On client 3483, 940 rows
  have layers: `layer_count` is `1` in 820 rows, `2` in 102, `3` in 17 and
  `4` in 1. 2,267 of the 2,321 hulls have 12 faces. The 1,079 layers,
  2,321 hulls and 28,202 faces equal the hull counts of the
  `characterobject.dbss` records on the same client.
- `armor_material` on client 3483 is `100` on 4,815 rows of kinds `1`,
  `2`, `5`, `9` and `36`, and `0` on 21 rows of kinds `2` and `5`; the
  other kinds (siege objects, tents, traps) hold `4`, `6` or `7`. It holds
  the same value as `characterobject.dbss` `armor_material` on every
  furniture row, the byte at the place of `_armorMaterial` in the 2016
  order.

### Maid Key

`maid_key` is the row's own `character_id` on 25 of the 27 installation type
`30` (Maid) rows, the maid dolls 18951 to 18977, and `0` everywhere else. The
decompiled version 1784 game code sets it when the installation type is Maid and
the character in `summon_character` (`characterobject.dbss`) exists. The other
two dolls fit the rule: 18972 and 18973 summon 39825 and 39826, which have no
`characterstatic.dbss` record on client 3561. All 27 dolls are rows of
`maid.dbss`, and the 2016 struct points at such a row with `_maidStaticStatus`.

### Face Tail

`neg_norm_bit_mask` is the last member of the 2016 `pa::PlaneExtended`,
`_negNormBitMask`. The version 1784 game code reads each face into a struct of
the same members and 68 bytes. The 2016 client fills the mask from the signs of
the normal only when it builds a plane from a normal and a distance. The hull
faces are built from three points, and that function leaves the mask at `0`,
so it is `0` on every face of clients 3483 and 3537, although 15,332 of the
28,202 faces of client 3483 have a negative `normal` component.

## Open Questions

### Siege Object Flag

`unknown_8b` comes with Layout 4 (client 1762). The decompiled version 1784 game
code sets it to `1` for the object kinds `3`, `7`, `10` to `24`, `26` and `29` to
`35`, and the rule holds on every row of clients 1784, 3483 and 3561 (193 rows on
client 3561). No sheet column, Lua getter or 2016 member names it. See
[`characterobject.dbss`](../dbss/characterobject_dbss.md#siege-object-flag).
