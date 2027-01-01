# `skillclasstypelist.bss` Format

## Purpose

One row for every level `1` skill key of a non-guild skill: the skill key
followed by a u64 `class_mask`, the class types that get the skill. The keys
are the keys of [`publicskill.bss`](publicskill_bss.md) and
[`privateskill.bss`](privateskill_bss.md) together, item, active and
passive skills in one list. The client tests the mask only for item and
production skills ([How the Client Uses It](#how-the-client-uses-it)), and
every row sets every class bit.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes   | Records    | Row bytes |
| ------ | -------------- | ------------------------ | ------- | ---------- | --------- |
| 2      | 1267 and later | `skillclasstypelist.bss` | 358,484 | 29,872 Row | 12        |
| 1      | 1226 to 1261   | `skillclasstypelist.bss` | 656,012 | 18,222 Row | 36        |

| Layout | File                     | Known              | Unknown    |
| ------ | ------------------------ | ------------------ | ---------- |
| 2      | `skillclasstypelist.bss` | 358,484 B (100.0%) | 0 B (0.0%) |
| 1      | `skillclasstypelist.bss` | 656,012 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `3f55d3deb69c`  |
| 3561   | Layout 2 | `3f55d3deb69c`  |
| 3537   | Layout 2 | `3f55d3deb69c`  |
| 3483   | Layout 2 | `3f55d3deb69c`  |
| 3482   | Layout 2 | `3f55d3deb69c`  |
| 3474   | Layout 2 | `3f55d3deb69c`  |
| 3473   | Layout 2 | `3f55d3deb69c`  |
| 3464   | Layout 2 | `3f55d3deb69c`  |
| 3458   | Layout 2 | `3f55d3deb69c`  |
| 3454   | Layout 2 | `3f55d3deb69c`  |
| 3444   | Layout 2 | `3f55d3deb69c`  |
| 3435   | Layout 2 | `3f55d3deb69c`  |
| 3426   | Layout 2 | `3f55d3deb69c`  |
| 3418   | Layout 2 | `3f55d3deb69c`  |
| 3412   | Layout 2 | `3f55d3deb69c`  |
| 3402   | Layout 2 | `3f55d3deb69c`  |
| 3396   | Layout 2 | `3f55d3deb69c`  |
| 3387   | Layout 2 | `3f55d3deb69c`  |
| 3381   | Layout 2 | `3f55d3deb69c`  |
| 3373   | Layout 2 | `3f55d3deb69c`  |
| 3364   | Layout 2 | `3f55d3deb69c`  |
| 3356   | Layout 2 | `3f55d3deb69c`  |
| 3349   | Layout 2 | `3f55d3deb69c`  |
| 3342   | Layout 2 | `3f55d3deb69c`  |
| 3335   | Layout 2 | `3f55d3deb69c`  |
| 3326   | Layout 2 | `3f55d3deb69c`  |
| 3321   | Layout 2 | `3f55d3deb69c`  |
| 3314   | Layout 2 | `3f55d3deb69c`  |
| 3303   | Layout 2 | `3f55d3deb69c`  |
| 3302   | Layout 2 | `3f55d3deb69c`  |
| 3293   | Layout 2 | `3f55d3deb69c`  |
| 3283   | Layout 2 | `3f55d3deb69c`  |
| 3275   | Layout 2 | `3f55d3deb69c`  |
| 3267   | Layout 2 | `3f55d3deb69c`  |
| 3258   | Layout 2 | `3f55d3deb69c`  |
| 3251   | Layout 2 | `3f55d3deb69c`  |
| 3242   | Layout 2 | `3f55d3deb69c`  |
| 3235   | Layout 2 | `3f55d3deb69c`  |
| 3229   | Layout 2 | `3f55d3deb69c`  |
| 3212   | Layout 2 | `3f55d3deb69c`  |
| 3203   | Layout 2 | `3f55d3deb69c`  |
| 3193   | Layout 2 | `3f55d3deb69c`  |
| 3186   | Layout 2 | `3f55d3deb69c`  |
| 3177   | Layout 2 | `3f55d3deb69c`  |
| 3169   | Layout 2 | `3f55d3deb69c`  |
| 3158   | Layout 2 | `3f55d3deb69c`  |
| 3151   | Layout 2 | `3f55d3deb69c`  |
| 3144   | Layout 2 | `3f55d3deb69c`  |
| 3133   | Layout 2 | `3f55d3deb69c`  |
| 3125   | Layout 2 | `3f55d3deb69c`  |
| 3118   | Layout 2 | `3f55d3deb69c`  |
| 3111   | Layout 2 | `3f55d3deb69c`  |
| 3103   | Layout 2 | `3f55d3deb69c`  |
| 3095   | Layout 2 | `3f55d3deb69c`  |
| 3086   | Layout 2 | `3f55d3deb69c`  |
| 3072   | Layout 2 | `3f55d3deb69c`  |
| 3062   | Layout 2 | `3f55d3deb69c`  |
| 3052   | Layout 2 | `3f55d3deb69c`  |
| 3045   | Layout 2 | `3f55d3deb69c`  |
| 3037   | Layout 2 | `3f55d3deb69c`  |
| 3030   | Layout 2 | `3f55d3deb69c`  |
| 3021   | Layout 2 | `3f55d3deb69c`  |
| 3012   | Layout 2 | `3f55d3deb69c`  |
| 3002   | Layout 2 | `3f55d3deb69c`  |
| 2995   | Layout 2 | `3f55d3deb69c`  |
| 2987   | Layout 2 | `3f55d3deb69c`  |
| 2978   | Layout 2 | `3f55d3deb69c`  |
| 2970   | Layout 2 | `3f55d3deb69c`  |
| 2959   | Layout 2 | `3f55d3deb69c`  |
| 2951   | Layout 2 | `3f55d3deb69c`  |
| 2942   | Layout 2 | `3f55d3deb69c`  |
| 2935   | Layout 2 | `3f55d3deb69c`  |
| 2932   | Layout 2 | `3f55d3deb69c`  |
| 2923   | Layout 2 | `3f55d3deb69c`  |
| 2919   | Layout 2 | `3f55d3deb69c`  |
| 2907   | Layout 2 | `3f55d3deb69c`  |
| 2900   | Layout 2 | `3f55d3deb69c`  |
| 2891   | Layout 2 | `3f55d3deb69c`  |
| 2882   | Layout 2 | `3f55d3deb69c`  |
| 2872   | Layout 2 | `3f55d3deb69c`  |
| 2863   | Layout 2 | `3f55d3deb69c`  |
| 2855   | Layout 2 | `3f55d3deb69c`  |
| 2849   | Layout 2 | `3f55d3deb69c`  |
| 2844   | Layout 2 | `3f55d3deb69c`  |
| 2834   | Layout 2 | `3f55d3deb69c`  |
| 2825   | Layout 2 | `3f55d3deb69c`  |
| 2819   | Layout 2 | `3f55d3deb69c`  |
| 2811   | Layout 2 | `3f55d3deb69c`  |
| 2803   | Layout 2 | `3f55d3deb69c`  |
| 2794   | Layout 2 | `3f55d3deb69c`  |
| 2783   | Layout 2 | `3f55d3deb69c`  |
| 2774   | Layout 2 | `3f55d3deb69c`  |
| 2765   | Layout 2 | `3f55d3deb69c`  |
| 2756   | Layout 2 | `3f55d3deb69c`  |
| 2750   | Layout 2 | `3f55d3deb69c`  |
| 2743   | Layout 2 | `3f55d3deb69c`  |
| 2736   | Layout 2 | `3f55d3deb69c`  |
| 2726   | Layout 2 | `3f55d3deb69c`  |
| 2717   | Layout 2 | `3f55d3deb69c`  |
| 2709   | Layout 2 | `3f55d3deb69c`  |
| 2703   | Layout 2 | `3f55d3deb69c`  |
| 2695   | Layout 2 | `3f55d3deb69c`  |
| 2684   | Layout 2 | `3f55d3deb69c`  |
| 2672   | Layout 2 | `3f55d3deb69c`  |
| 2665   | Layout 2 | `3f55d3deb69c`  |
| 2657   | Layout 2 | `3f55d3deb69c`  |
| 2649   | Layout 2 | `3f55d3deb69c`  |
| 2644   | Layout 2 | `3f55d3deb69c`  |
| 2637   | Layout 2 | `3f55d3deb69c`  |
| 2629   | Layout 2 | `3f55d3deb69c`  |
| 2619   | Layout 2 | `3f55d3deb69c`  |
| 2612   | Layout 2 | `3f55d3deb69c`  |
| 2606   | Layout 2 | `3f55d3deb69c`  |
| 2602   | Layout 2 | `3f55d3deb69c`  |
| 2601   | Layout 2 | `3f55d3deb69c`  |
| 2592   | Layout 2 | `3f55d3deb69c`  |
| 2583   | Layout 2 | `3f55d3deb69c`  |
| 2575   | Layout 2 | `3f55d3deb69c`  |
| 2567   | Layout 2 | `3f55d3deb69c`  |
| 2560   | Layout 2 | `3f55d3deb69c`  |
| 2553   | Layout 2 | `3f55d3deb69c`  |
| 2545   | Layout 2 | `3f55d3deb69c`  |
| 2538   | Layout 2 | `3f55d3deb69c`  |
| 2529   | Layout 2 | `3f55d3deb69c`  |
| 2519   | Layout 2 | `3f55d3deb69c`  |
| 2513   | Layout 2 | `3f55d3deb69c`  |
| 2510   | Layout 2 | `3f55d3deb69c`  |
| 2507   | Layout 2 | `3f55d3deb69c`  |
| 2503   | Layout 2 | `3f55d3deb69c`  |
| 2498   | Layout 2 | `3f55d3deb69c`  |
| 2492   | Layout 2 | `3f55d3deb69c`  |
| 2487   | Layout 2 | `3f55d3deb69c`  |
| 2480   | Layout 2 | `3f55d3deb69c`  |
| 2474   | Layout 2 | `3f55d3deb69c`  |
| 2468   | Layout 2 | `3f55d3deb69c`  |
| 2460   | Layout 2 | `3f55d3deb69c`  |
| 2453   | Layout 2 | `3f55d3deb69c`  |
| 2444   | Layout 2 | `3f55d3deb69c`  |
| 2438   | Layout 2 | `3f55d3deb69c`  |
| 2434   | Layout 2 | `3f55d3deb69c`  |
| 2429   | Layout 2 | `3f55d3deb69c`  |
| 2421   | Layout 2 | `3f55d3deb69c`  |
| 2414   | Layout 2 | `3f55d3deb69c`  |
| 2407   | Layout 2 | `3f55d3deb69c`  |
| 2401   | Layout 2 | `3f55d3deb69c`  |
| 2397   | Layout 2 | `3f55d3deb69c`  |
| 2393   | Layout 2 | `3f55d3deb69c`  |
| 2384   | Layout 2 | `3f55d3deb69c`  |
| 2378   | Layout 2 | `3f55d3deb69c`  |
| 2372   | Layout 2 | `3f55d3deb69c`  |
| 2358   | Layout 2 | `3f55d3deb69c`  |
| 2352   | Layout 2 | `3f55d3deb69c`  |
| 2347   | Layout 2 | `3f55d3deb69c`  |
| 2343   | Layout 2 | `3f55d3deb69c`  |
| 2335   | Layout 2 | `3f55d3deb69c`  |
| 2327   | Layout 2 | `3f55d3deb69c`  |
| 2324   | Layout 2 | `3f55d3deb69c`  |
| 2319   | Layout 2 | `3f55d3deb69c`  |
| 2313   | Layout 2 | `3f55d3deb69c`  |
| 2308   | Layout 2 | `3f55d3deb69c`  |
| 2302   | Layout 2 | `3f55d3deb69c`  |
| 2295   | Layout 2 | `3f55d3deb69c`  |
| 2290   | Layout 2 | `3f55d3deb69c`  |
| 2284   | Layout 2 | `3f55d3deb69c`  |
| 2276   | Layout 2 | `3f55d3deb69c`  |
| 2269   | Layout 2 | `3f55d3deb69c`  |
| 2259   | Layout 2 | `3f55d3deb69c`  |
| 2250   | Layout 2 | `3f55d3deb69c`  |
| 2243   | Layout 2 | `3f55d3deb69c`  |
| 2235   | Layout 2 | `3f55d3deb69c`  |
| 2229   | Layout 2 | `3f55d3deb69c`  |
| 2224   | Layout 2 | `3f55d3deb69c`  |
| 2218   | Layout 2 | `3f55d3deb69c`  |
| 2215   | Layout 2 | `3f55d3deb69c`  |
| 2207   | Layout 2 | `3f55d3deb69c`  |
| 2203   | Layout 2 | `3f55d3deb69c`  |
| 2196   | Layout 2 | `3f55d3deb69c`  |
| 2192   | Layout 2 | `3f55d3deb69c`  |
| 2189   | Layout 2 | `3f55d3deb69c`  |
| 2183   | Layout 2 | `3f55d3deb69c`  |
| 2179   | Layout 2 | `3f55d3deb69c`  |
| 2171   | Layout 2 | `3f55d3deb69c`  |
| 2163   | Layout 2 | `3f55d3deb69c`  |
| 2156   | Layout 2 | `3f55d3deb69c`  |
| 2151   | Layout 2 | `3f55d3deb69c`  |
| 2147   | Layout 2 | `3f55d3deb69c`  |
| 2142   | Layout 2 | `3f55d3deb69c`  |
| 2138   | Layout 2 | `3f55d3deb69c`  |
| 2134   | Layout 2 | `3f55d3deb69c`  |
| 2130   | Layout 2 | `3f55d3deb69c`  |
| 2122   | Layout 2 | `3f55d3deb69c`  |
| 2107   | Layout 2 | `3f55d3deb69c`  |
| 2098   | Layout 2 | `3f55d3deb69c`  |
| 2089   | Layout 2 | `3f55d3deb69c`  |
| 2081   | Layout 2 | `3f55d3deb69c`  |
| 2073   | Layout 2 | `3f55d3deb69c`  |
| 2067   | Layout 2 | `3f55d3deb69c`  |
| 2063   | Layout 2 | `3f55d3deb69c`  |
| 2059   | Layout 2 | `3f55d3deb69c`  |
| 2052   | Layout 2 | `3f55d3deb69c`  |
| 2044   | Layout 2 | `3f55d3deb69c`  |
| 2039   | Layout 2 | `3f55d3deb69c`  |
| 2032   | Layout 2 | `3f55d3deb69c`  |
| 2025   | Layout 2 | `3f55d3deb69c`  |
| 2011   | Layout 2 | `3f55d3deb69c`  |
| 2005   | Layout 2 | `3f55d3deb69c`  |
| 2000   | Layout 2 | `3f55d3deb69c`  |
| 1996   | Layout 2 | `3f55d3deb69c`  |
| 1991   | Layout 2 | `3f55d3deb69c`  |
| 1985   | Layout 2 | `3f55d3deb69c`  |
| 1980   | Layout 2 | `3f55d3deb69c`  |
| 1969   | Layout 2 | `3f55d3deb69c`  |
| 1964   | Layout 2 | `3f55d3deb69c`  |
| 1958   | Layout 2 | `3f55d3deb69c`  |
| 1950   | Layout 2 | `3f55d3deb69c`  |
| 1945   | Layout 2 | `3f55d3deb69c`  |
| 1937   | Layout 2 | `3f55d3deb69c`  |
| 1933   | Layout 2 | `3f55d3deb69c`  |
| 1927   | Layout 2 | `3f55d3deb69c`  |
| 1921   | Layout 2 | `3f55d3deb69c`  |
| 1914   | Layout 2 | `3f55d3deb69c`  |
| 1908   | Layout 2 | `3f55d3deb69c`  |
| 1897   | Layout 2 | `3f55d3deb69c`  |
| 1892   | Layout 2 | `3f55d3deb69c`  |
| 1886   | Layout 2 | `3f55d3deb69c`  |
| 1881   | Layout 2 | `3f55d3deb69c`  |
| 1871   | Layout 2 | `3f55d3deb69c`  |
| 1866   | Layout 2 | `3f55d3deb69c`  |
| 1862   | Layout 2 | `3f55d3deb69c`  |
| 1854   | Layout 2 | `3f55d3deb69c`  |
| 1846   | Layout 2 | `3f55d3deb69c`  |
| 1838   | Layout 2 | `3f55d3deb69c`  |
| 1832   | Layout 2 | `3f55d3deb69c`  |
| 1826   | Layout 2 | `3f55d3deb69c`  |
| 1822   | Layout 2 | `3f55d3deb69c`  |
| 1818   | Layout 2 | `3f55d3deb69c`  |
| 1804   | Layout 2 | `3f55d3deb69c`  |
| 1794   | Layout 2 | `3f55d3deb69c`  |
| 1790   | Layout 2 | `3f55d3deb69c`  |
| 1784   | Layout 2 | `3f55d3deb69c`  |
| 1774   | Layout 2 | `3f55d3deb69c`  |
| 1771   | Layout 2 | `3f55d3deb69c`  |
| 1762   | Layout 2 | `3f55d3deb69c`  |
| 1759   | Layout 2 | `3f55d3deb69c`  |
| 1754   | Layout 2 | `3f55d3deb69c`  |
| 1749   | Layout 2 | `3f55d3deb69c`  |
| 1743   | Layout 2 | `3f55d3deb69c`  |
| 1737   | Layout 2 | `3f55d3deb69c`  |
| 1731   | Layout 2 | `3f55d3deb69c`  |
| 1725   | Layout 2 | `3f55d3deb69c`  |
| 1717   | Layout 2 | `3f55d3deb69c`  |
| 1710   | Layout 2 | `3f55d3deb69c`  |
| 1704   | Layout 2 | `3f55d3deb69c`  |
| 1698   | Layout 2 | `3f55d3deb69c`  |
| 1690   | Layout 2 | `3f55d3deb69c`  |
| 1685   | Layout 2 | `3f55d3deb69c`  |
| 1680   | Layout 2 | `3f55d3deb69c`  |
| 1674   | Layout 2 | `3f55d3deb69c`  |
| 1668   | Layout 2 | `3f55d3deb69c`  |
| 1659   | Layout 2 | `3f55d3deb69c`  |
| 1649   | Layout 2 | `3f55d3deb69c`  |
| 1642   | Layout 2 | `3f55d3deb69c`  |
| 1636   | Layout 2 | `3f55d3deb69c`  |
| 1628   | Layout 2 | `3f55d3deb69c`  |
| 1622   | Layout 2 | `3f55d3deb69c`  |
| 1614   | Layout 2 | `3f55d3deb69c`  |
| 1608   | Layout 2 | `3f55d3deb69c`  |
| 1602   | Layout 2 | `3f55d3deb69c`  |
| 1598   | Layout 2 | `3f55d3deb69c`  |
| 1594   | Layout 2 | `3f55d3deb69c`  |
| 1590   | Layout 2 | `3f55d3deb69c`  |
| 1587   | Layout 2 | `3f55d3deb69c`  |
| 1584   | Layout 2 | `3f55d3deb69c`  |
| 1579   | Layout 2 | `3f55d3deb69c`  |
| 1572   | Layout 2 | `3f55d3deb69c`  |
| 1565   | Layout 2 | `3f55d3deb69c`  |
| 1559   | Layout 2 | `3f55d3deb69c`  |
| 1554   | Layout 2 | `3f55d3deb69c`  |
| 1547   | Layout 2 | `3f55d3deb69c`  |
| 1537   | Layout 2 | `3f55d3deb69c`  |
| 1529   | Layout 2 | `3f55d3deb69c`  |
| 1524   | Layout 2 | `3f55d3deb69c`  |
| 1519   | Layout 2 | `3f55d3deb69c`  |
| 1509   | Layout 2 | `3f55d3deb69c`  |
| 1506   | Layout 2 | `3f55d3deb69c`  |
| 1504   | Layout 2 | `3f55d3deb69c`  |
| 1500   | Layout 2 | `3f55d3deb69c`  |
| 1493   | Layout 2 | `3f55d3deb69c`  |
| 1489   | Layout 2 | `3f55d3deb69c`  |
| 1485   | Layout 2 | `3f55d3deb69c`  |
| 1481   | Layout 2 | `3f55d3deb69c`  |
| 1474   | Layout 2 | `3f55d3deb69c`  |
| 1466   | Layout 2 | `3f55d3deb69c`  |
| 1462   | Layout 2 | `3f55d3deb69c`  |
| 1459   | Layout 2 | `3f55d3deb69c`  |
| 1453   | Layout 2 | `3f55d3deb69c`  |
| 1450   | Layout 2 | `3f55d3deb69c`  |
| 1445   | Layout 2 | `3f55d3deb69c`  |
| 1439   | Layout 2 | `3f55d3deb69c`  |
| 1433   | Layout 2 | `3f55d3deb69c`  |
| 1430   | Layout 2 | `3f55d3deb69c`  |
| 1426   | Layout 2 | `3f55d3deb69c`  |
| 1421   | Layout 2 | `3f55d3deb69c`  |
| 1417   | Layout 2 | `3f55d3deb69c`  |
| 1416   | Layout 2 | `3f55d3deb69c`  |
| 1409   | Layout 2 | `3f55d3deb69c`  |
| 1405   | Layout 2 | `3f55d3deb69c`  |
| 1401   | Layout 2 | `3f55d3deb69c`  |
| 1396   | Layout 2 | `3f55d3deb69c`  |
| 1391   | Layout 2 | `3f55d3deb69c`  |
| 1390   | Layout 2 | `3f55d3deb69c`  |
| 1386   | Layout 2 | `3f55d3deb69c`  |
| 1381   | Layout 2 | `3f55d3deb69c`  |
| 1379   | Layout 2 | `3f55d3deb69c`  |
| 1372   | Layout 2 | `3f55d3deb69c`  |
| 1366   | Layout 2 | `3f55d3deb69c`  |
| 1364   | Layout 2 | `3f55d3deb69c`  |
| 1363   | Layout 2 | `3f55d3deb69c`  |
| 1360   | Layout 2 | `3f55d3deb69c`  |
| 1358   | Layout 2 | `3f55d3deb69c`  |
| 1355   | Layout 2 | `3f55d3deb69c`  |
| 1351   | Layout 2 | `3f55d3deb69c`  |
| 1348   | Layout 2 | `3f55d3deb69c`  |
| 1346   | Layout 2 | `3f55d3deb69c`  |
| 1341   | Layout 2 | `3f55d3deb69c`  |
| 1340   | Layout 2 | `3f55d3deb69c`  |
| 1338   | Layout 2 | `3f55d3deb69c`  |
| 1335   | Layout 2 | `3f55d3deb69c`  |
| 1333   | Layout 2 | `3f55d3deb69c`  |
| 1329   | Layout 2 | `3f55d3deb69c`  |
| 1327   | Layout 2 | `3f55d3deb69c`  |
| 1324   | Layout 2 | `3f55d3deb69c`  |
| 1321   | Layout 2 | `3f55d3deb69c`  |
| 1319   | Layout 2 | `3f55d3deb69c`  |
| 1318   | Layout 2 | `3f55d3deb69c`  |
| 1316   | Layout 2 | `3f55d3deb69c`  |
| 1313   | Layout 2 | `3f55d3deb69c`  |
| 1311   | Layout 2 | `3f55d3deb69c`  |
| 1309   | Layout 2 | `3f55d3deb69c`  |
| 1304   | Layout 2 | `3f55d3deb69c`  |
| 1292   | Layout 2 | `3f55d3deb69c`  |
| 1286   | Layout 2 | `3f55d3deb69c`  |
| 1280   | Layout 2 | `3f55d3deb69c`  |
| 1276   | Layout 2 | `3f55d3deb69c`  |
| 1267   | Layout 2 | `3f55d3deb69c`  |
| 1261   | Layout 1 | `3f55d3deb69c`  |
| 1256   | Layout 1 | `3f55d3deb69c`  |
| 1250   | Layout 1 | `3f55d3deb69c`  |
| 1246   | Layout 1 | `3f55d3deb69c`  |
| 1239   | Layout 1 | `3f55d3deb69c`  |
| 1230   | Layout 1 | `3f55d3deb69c`  |
| 1226   | Layout 1 | `3f55d3deb69c`  |
| 1220   | No file  | `3f55d3deb69c`  |
| 1217   | No file  | `3f55d3deb69c`  |
| 1211   | No file  | `3f55d3deb69c`  |
| 1210   | No file  | `3f55d3deb69c`  |
| 1208   | No file  | `3f55d3deb69c`  |
| 1203   | No file  | `3f55d3deb69c`  |
| 1197   | No file  | `3f55d3deb69c`  |
| 1194   | No file  | `3f55d3deb69c`  |
| 1192   | No file  | `3f55d3deb69c`  |
| 1187   | No file  | `3f55d3deb69c`  |
| 1183   | No file  | `3f55d3deb69c`  |
| 1177   | No file  | `3f55d3deb69c`  |
| 1173   | No file  | `3f55d3deb69c`  |
| 1167   | No file  | `3f55d3deb69c`  |
| 1164   | No file  | `3f55d3deb69c`  |
| 1156   | No file  | `3f55d3deb69c`  |
| 1149   | No file  | `3f55d3deb69c`  |
| 1144   | No file  | `3f55d3deb69c`  |
| 1137   | No file  | `3f55d3deb69c`  |
| 1132   | No file  | `3f55d3deb69c`  |
| 1127   | No file  | `3f55d3deb69c`  |
| 1122   | No file  | `3f55d3deb69c`  |
| 1118   | No file  | `3f55d3deb69c`  |
| 1114   | No file  | `3f55d3deb69c`  |
| 1109   | No file  | `3f55d3deb69c`  |
| 1102   | No file  | `3f55d3deb69c`  |
| 1096   | No file  | `3f55d3deb69c`  |
| 1088   | No file  | `3f55d3deb69c`  |
| 1081   | No file  | `3f55d3deb69c`  |
| 1076   | No file  | `3f55d3deb69c`  |
| 1069   | No file  | `3f55d3deb69c`  |
| 1064   | No file  | `3f55d3deb69c`  |
| 1058   | No file  | `3f55d3deb69c`  |
| 1051   | No file  | `3f55d3deb69c`  |
| 1044   | No file  | `3f55d3deb69c`  |
| 1036   | No file  | `3f55d3deb69c`  |
| 1026   | No file  | `3f55d3deb69c`  |
| 1016   | No file  | `3f55d3deb69c`  |
| 1009   | No file  | `3f55d3deb69c`  |
| 1005   | No file  | `3f55d3deb69c`  |
| 1000   | No file  | `3f55d3deb69c`  |
| 998    | No file  | `3f55d3deb69c`  |
| 990    | No file  | `3f55d3deb69c`  |
| 979    | No file  | `3f55d3deb69c`  |
| 972    | No file  | `3f55d3deb69c`  |
| 963    | No file  | `3f55d3deb69c`  |
| 955    | No file  | `3f55d3deb69c`  |
| 946    | No file  | `3f55d3deb69c`  |
| 938    | No file  | `3f55d3deb69c`  |
| 927    | No file  | `3f55d3deb69c`  |
| 911    | No file  | `3f55d3deb69c`  |
| 904    | No file  | `3f55d3deb69c`  |
| 899    | No file  | `3f55d3deb69c`  |
| 894    | No file  | `3f55d3deb69c`  |
| 885    | No file  | `3f55d3deb69c`  |
| 879    | No file  | `3f55d3deb69c`  |
| 872    | No file  | `3f55d3deb69c`  |
| 864    | No file  | `3f55d3deb69c`  |
| 855    | No file  | `3f55d3deb69c`  |
| 853    | No file  | `3f55d3deb69c`  |
| 845    | No file  | `3f55d3deb69c`  |
| 837    | No file  | `3f55d3deb69c`  |
| 829    | No file  | `3f55d3deb69c`  |
| 822    | No file  | `3f55d3deb69c`  |
| 814    | No file  | `3f55d3deb69c`  |
| 805    | No file  | `3f55d3deb69c`  |
| 794    | No file  | `3f55d3deb69c`  |
| 787    | No file  | `3f55d3deb69c`  |
| 780    | No file  | `3f55d3deb69c`  |
| 771    | No file  | `3f55d3deb69c`  |
| 760    | No file  | `3f55d3deb69c`  |
| 748    | No file  | `3f55d3deb69c`  |
| 741    | No file  | `3f55d3deb69c`  |
| 736    | No file  | `3f55d3deb69c`  |
| 731    | No file  | `3f55d3deb69c`  |
| 723    | No file  | `3f55d3deb69c`  |
| 711    | No file  | `3f55d3deb69c`  |
| 707    | No file  | `3f55d3deb69c`  |
| 697    | No file  | `3f55d3deb69c`  |
| 689    | No file  | `3f55d3deb69c`  |
| 683    | No file  | `3f55d3deb69c`  |
| 678    | No file  | `3f55d3deb69c`  |
| 670    | No file  | `3f55d3deb69c`  |
| 661    | No file  | `3f55d3deb69c`  |
| 656    | No file  | `3f55d3deb69c`  |
| 652    | No file  | `3f55d3deb69c`  |
| 643    | No file  | `3f55d3deb69c`  |
| 637    | No file  | `3f55d3deb69c`  |
| 630    | No file  | `3f55d3deb69c`  |
| 627    | No file  | `3f55d3deb69c`  |
| 621    | No file  | `3f55d3deb69c`  |
| 617    | No file  | `3f55d3deb69c`  |
| 615    | No file  | `3f55d3deb69c`  |
| 606    | No file  | `3f55d3deb69c`  |
| 599    | No file  | `3f55d3deb69c`  |
| 592    | No file  | `3f55d3deb69c`  |
| 586    | No file  | `3f55d3deb69c`  |
| 577    | No file  | `3f55d3deb69c`  |
| 569    | No file  | `3f55d3deb69c`  |
| 561    | No file  | `3f55d3deb69c`  |
| 554    | No file  | `3f55d3deb69c`  |
| 542    | No file  | `3f55d3deb69c`  |
| 532    | No file  | `3f55d3deb69c`  |
| 531    | No file  | `3f55d3deb69c`  |
| 526    | No file  | `3f55d3deb69c`  |
| 521    | No file  | `3f55d3deb69c`  |
| 517    | No file  | `3f55d3deb69c`  |
| 510    | No file  | `3f55d3deb69c`  |
| 508    | No file  | `3f55d3deb69c`  |
| 504    | No file  | `3f55d3deb69c`  |
| 497    | No file  | `3f55d3deb69c`  |
| 491    | No file  | `3f55d3deb69c`  |
| 485    | No file  | `3f55d3deb69c`  |
| 478    | No file  | `3f55d3deb69c`  |
| 472    | No file  | `3f55d3deb69c`  |
| 466    | No file  | `3f55d3deb69c`  |
| 457    | No file  | `3f55d3deb69c`  |
| 452    | No file  | `3f55d3deb69c`  |
| 449    | No file  | `3f55d3deb69c`  |
| 435    | No file  | `3f55d3deb69c`  |

<!-- versions:end -->

## Companion Files

The file is self-contained. The handler reads names through the shared LOC
lookup and the skill icons through the skill icon index:

| File                  | Required | Role                                                  |
| --------------------- | -------- | ----------------------------------------------------- |
| `languagedata_en.loc` | Optional | Skill names (LOC type `10`, `str_id1` = skill number) |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type           | Field        | Notes                                                |
| ------------------- | -------------- | ------------ | ---------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                         |
| `+0x04`             | u32            | skill_count  | Number of rows; `29699` on client 3483               |
| `+0x08`             | Row[skill_count] | rows       | See Row                                              |
| `rows+0x00`         | String Table   | string_table | Empty: `string_count` is `0`                         |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends        |
| `string_table+0x04` | u32            | zero         | Always `0`                                           |

On client 3483 the rows end at `0x5702C`, the stored `table_start`, and the
file is 356,408 bytes. The parser rejects a file whose rows do not end
there.

### Row (12 bytes)

| Offset  | Type | Field      | Notes                                                                 |
| ------- | ---- | ---------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | skill_key  | `skill_no << 16 \| level`; level `1` on every row, each skill once    |
| `+0x04` | u64  | class_mask | Bit `n` set: class type `n` (LOC type `21`) gets the skill; every class bit on every row, see [`class_mask` Values](#class_mask-values) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                        |
| ------- | ------------------ | ------------ | ---------------------------- |
| `+0x00` | u32                | string_count | `0` on clients 1784 and 3483 |
| `+0x04` | pstr[string_count] | strings      | No field reads a string      |

## Layout 1

The File Layout and String Table of Layout 2, with a 36-byte Row:
`class_mask` is 32 bytes, one byte per class type, as in Layout 1 of
[`privateskill.bss`](privateskill_bss.md).

### Row (36 bytes)

| Offset  | Type   | Field      | Notes                                                             |
| ------- | ------ | ---------- | ----------------------------------------------------------------- |
| `+0x00` | u32    | skill_key  | `skill_no << 16 \| level`; level `1` on every row                 |
| `+0x04` | u8[32] | class_mask | Byte `n` is `1` when class type `n` gets the skill; every byte `1` on every row of client 1230 |

On client 1230 the file holds 17,607 rows, every row level `1` with all 32
bytes `1`.

## Skill Keys

On client 3483 the 29,699 keys are exactly the 14,405 keys of
`publicskill.bss` and the 10,044 active and 5,250 passive keys of
`privateskill.bss`, each once. They are every level `1` key of
[`skillsimply.dbss`](../dbss/skillsimply_dbss.md) whose `skill_owner_type` is `0`;
the 766 guild skills (`skill_owner_type` `1`) are left out. Client 1784
has the same split: 22,160 rows, the 11,327 keys of its `publicskill.bss`
and the 10,833 of its `privateskill.bss`, with the 724 guild skills left
out.

The rows are in no key order, and not in the order of the two other files
either: the first keys are `57005`, `57004`, `57007` and `57006`, as in
`publicskill.bss`, but from the 88th row on (client 3483) keys of the two
files mix.

## `class_mask` Values

Every row holds the mask `skillsimply.dbss` `class_mask` stores for a skill
every class can learn, on both checked clients:

| Client | `class_mask` on every row      | `skillsimply.dbss` every-class value |
| ------ | ------------------------------ | ------------------------------------ |
| 3483   | `0x7FFFFFFFFFFF` (47 bits)     | `0x7FFFFFFFFFFF`                     |
| 1784   | `0xFFFFFFFFFFFFFFFF` (64 bits) | `0xFFFFFFFFFFFFFFFF`                 |

It is not the learning mask of the skill: on client 3483 it equals the
`skillsimply.dbss` `class_mask` of the same key on 17,572 of 29,699 rows,
the skills every class learns. The other 12,127 rows, such as the Warrior
skill `216` Ground Roar, have one class or none there. The mask that limits a
skill to its class is in [`privateskill.bss`](privateskill_bss.md#class_mask).

The 64 bits of client 1784 are the sign-widened 32-bit mask that
`privateskill.bss` also stores up to client 2243: the client 1784 export sets
bit `n` with a 32-bit shift, so bit 31 fills bits 31 to 63.

## How the Client Uses It

The client 1784 executable loads the file in
`SkillStaticStatusManager::readFromBinary()` (log text `skillClassTypeList
Read Failed.`): a u32 count, then that many u32 key and u64 mask pairs, kept
sorted by key. One function reads the list. It takes a skill key and a class
type and returns false for a key the list does not hold, true for class
types `51` to `100`, and otherwise bit `n` of `class_mask` for class type `n`.

Two lists of the same manager go through that test, both without a class
mask of their own: the item skills (`skillsimply.dbss` `kind` `0`, the keys of
`publicskill.bss`) and the production skills (`kind` `3`). When the server
sends a character's skill list, and when a player actor is set up, the client
walks the item skills and keeps those whose mask has the character's class
bit. The active and passive lists of `privateskill.bss` carry their own
`class_mask` and do not use this file.

The export (the same manager's link step, before `writeToBinary()`) builds
the list from every level `1` skill whose `skill_owner_type` is not `1`. For
class types `0` to `31` it sets the class bit without checking the skill's
own class mask, which the steps for `privateskill.bss` do check. So every
row holds every class bit, and every class gets every item skill.

## Field Names

No sheet of the version 1784 server datasheets has a skill class type name, no
string of that server's executable names the file, the 2016 PDB has no type of
that name, and no `.luac` on client 3482 holds a name with `SkillClassType` in
it. The client 1784 executable names the file (`skillClassTypeList`) and reads
the field as a class bit mask. The `binary/` folder of a private server on
client 1784 holds the file, 26,806 rows in the same layout, every row level `1`
and `0xFFFFFFFFFFFFFFFF`.

| Field     | Source                                                                  |
| --------- | ----------------------------------------------------------------------- |
| skill_key | The `skill_no << 16 \| level` key of every skill table; 29,699 of 29,699 keys are `skillsimply.dbss` keys (client 3483) |
| class_mask | The client 1784 reader tests bit `n` for class type `n` ([How the Client Uses It](#how-the-client-uses-it)); the name and bit order of `privateskill.bss` `class_mask` |

## Notes

- The handler shows one row per key: the skill number linked to its
  `skill.dbss` row, then the skill icon and LOC type `10` name, as the
  `publicskill.bss` handler does.
