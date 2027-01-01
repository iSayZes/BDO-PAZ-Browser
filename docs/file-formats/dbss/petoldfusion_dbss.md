# `petoldfusion.dbss` Format

## Purpose

The result tiers of the old pet exchange, one row per fusion key (variant,
species and tier of the main pet, the
[fusion key](pet_dbss.md#fusion-key) of `pet.dbss`): up to four result tiers, each with a chance. It is the
per-species table that [`petfusionnew.dbss`](petfusionnew_dbss.md) (one
row per tier) stands next to. Companion `petoldfusionoffset.dbss` lists
where every row sits. Tiers are stored from 0, as `tier` of
[`pet.dbss`](pet_dbss.md) stores them: `0` is Tier 1. Rates are on the
1,000,000 = 100% scale.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes  | Records        | Row bytes |
| ------ | -------------- | ------------------------- | ------ | -------------- | --------- |
| 2      | 1346 and later | `petoldfusion.dbss`       | 15,364 | 384 Row        | 40        |
| 2      | 1346 and later | `petoldfusionoffset.dbss` | 4,612  | 384 Offset Row | 12        |
| 1      | 1261 to 1341   | `petoldfusion.dbss`       | 13,684 | 380 Row        | 36        |
| 1      | 1261 to 1341   | `petoldfusionoffset.dbss` | 4,564  | 380 Offset Row | 12        |

| Layout | File                      | Known             | Unknown    |
| ------ | ------------------------- | ----------------- | ---------- |
| 2      | `petoldfusion.dbss`       | 15,364 B (100.0%) | 0 B (0.0%) |
| 2      | `petoldfusionoffset.dbss` | 4,612 B (100.0%)  | 0 B (0.0%) |
| 1      | `petoldfusion.dbss`       | 13,684 B (100.0%) | 0 B (0.0%) |
| 1      | `petoldfusionoffset.dbss` | 4,564 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `8e5b16e5ff44`  |
| 3561   | Layout 2 | `8e5b16e5ff44`  |
| 3537   | Layout 2 | `8e5b16e5ff44`  |
| 3483   | Layout 2 | `8e5b16e5ff44`  |
| 3482   | Layout 2 | `8e5b16e5ff44`  |
| 3474   | Layout 2 | `8e5b16e5ff44`  |
| 3473   | Layout 2 | `8e5b16e5ff44`  |
| 3464   | Layout 2 | `8e5b16e5ff44`  |
| 3458   | Layout 2 | `8e5b16e5ff44`  |
| 3454   | Layout 2 | `8e5b16e5ff44`  |
| 3444   | Layout 2 | `8e5b16e5ff44`  |
| 3435   | Layout 2 | `8e5b16e5ff44`  |
| 3426   | Layout 2 | `8e5b16e5ff44`  |
| 3418   | Layout 2 | `8e5b16e5ff44`  |
| 3412   | Layout 2 | `8e5b16e5ff44`  |
| 3402   | Layout 2 | `8e5b16e5ff44`  |
| 3396   | Layout 2 | `8e5b16e5ff44`  |
| 3387   | Layout 2 | `8e5b16e5ff44`  |
| 3381   | Layout 2 | `8e5b16e5ff44`  |
| 3373   | Layout 2 | `8e5b16e5ff44`  |
| 3364   | Layout 2 | `8e5b16e5ff44`  |
| 3356   | Layout 2 | `8e5b16e5ff44`  |
| 3349   | Layout 2 | `8e5b16e5ff44`  |
| 3342   | Layout 2 | `8e5b16e5ff44`  |
| 3335   | Layout 2 | `8e5b16e5ff44`  |
| 3326   | Layout 2 | `8e5b16e5ff44`  |
| 3321   | Layout 2 | `8e5b16e5ff44`  |
| 3314   | Layout 2 | `8e5b16e5ff44`  |
| 3303   | Layout 2 | `8e5b16e5ff44`  |
| 3302   | Layout 2 | `8e5b16e5ff44`  |
| 3293   | Layout 2 | `8e5b16e5ff44`  |
| 3283   | Layout 2 | `8e5b16e5ff44`  |
| 3275   | Layout 2 | `8e5b16e5ff44`  |
| 3267   | Layout 2 | `8e5b16e5ff44`  |
| 3258   | Layout 2 | `8e5b16e5ff44`  |
| 3251   | Layout 2 | `8e5b16e5ff44`  |
| 3242   | Layout 2 | `8e5b16e5ff44`  |
| 3235   | Layout 2 | `8e5b16e5ff44`  |
| 3229   | Layout 2 | `8e5b16e5ff44`  |
| 3212   | Layout 2 | `8e5b16e5ff44`  |
| 3203   | Layout 2 | `8e5b16e5ff44`  |
| 3193   | Layout 2 | `8e5b16e5ff44`  |
| 3186   | Layout 2 | `8e5b16e5ff44`  |
| 3177   | Layout 2 | `8e5b16e5ff44`  |
| 3169   | Layout 2 | `8e5b16e5ff44`  |
| 3158   | Layout 2 | `8e5b16e5ff44`  |
| 3151   | Layout 2 | `8e5b16e5ff44`  |
| 3144   | Layout 2 | `8e5b16e5ff44`  |
| 3133   | Layout 2 | `8e5b16e5ff44`  |
| 3125   | Layout 2 | `8e5b16e5ff44`  |
| 3118   | Layout 2 | `8e5b16e5ff44`  |
| 3111   | Layout 2 | `8e5b16e5ff44`  |
| 3103   | Layout 2 | `8e5b16e5ff44`  |
| 3095   | Layout 2 | `8e5b16e5ff44`  |
| 3086   | Layout 2 | `8e5b16e5ff44`  |
| 3072   | Layout 2 | `8e5b16e5ff44`  |
| 3062   | Layout 2 | `8e5b16e5ff44`  |
| 3052   | Layout 2 | `8e5b16e5ff44`  |
| 3045   | Layout 2 | `8e5b16e5ff44`  |
| 3037   | Layout 2 | `8e5b16e5ff44`  |
| 3030   | Layout 2 | `8e5b16e5ff44`  |
| 3021   | Layout 2 | `8e5b16e5ff44`  |
| 3012   | Layout 2 | `8e5b16e5ff44`  |
| 3002   | Layout 2 | `8e5b16e5ff44`  |
| 2995   | Layout 2 | `8e5b16e5ff44`  |
| 2987   | Layout 2 | `8e5b16e5ff44`  |
| 2978   | Layout 2 | `8e5b16e5ff44`  |
| 2970   | Layout 2 | `8e5b16e5ff44`  |
| 2959   | Layout 2 | `8e5b16e5ff44`  |
| 2951   | Layout 2 | `8e5b16e5ff44`  |
| 2942   | Layout 2 | `8e5b16e5ff44`  |
| 2935   | Layout 2 | `8e5b16e5ff44`  |
| 2932   | Layout 2 | `8e5b16e5ff44`  |
| 2923   | Layout 2 | `8e5b16e5ff44`  |
| 2919   | Layout 2 | `8e5b16e5ff44`  |
| 2907   | Layout 2 | `8e5b16e5ff44`  |
| 2900   | Layout 2 | `8e5b16e5ff44`  |
| 2891   | Layout 2 | `8e5b16e5ff44`  |
| 2882   | Layout 2 | `8e5b16e5ff44`  |
| 2872   | Layout 2 | `8e5b16e5ff44`  |
| 2863   | Layout 2 | `8e5b16e5ff44`  |
| 2855   | Layout 2 | `8e5b16e5ff44`  |
| 2849   | Layout 2 | `8e5b16e5ff44`  |
| 2844   | Layout 2 | `8e5b16e5ff44`  |
| 2834   | Layout 2 | `8e5b16e5ff44`  |
| 2825   | Layout 2 | `8e5b16e5ff44`  |
| 2819   | Layout 2 | `8e5b16e5ff44`  |
| 2811   | Layout 2 | `8e5b16e5ff44`  |
| 2803   | Layout 2 | `8e5b16e5ff44`  |
| 2794   | Layout 2 | `8e5b16e5ff44`  |
| 2783   | Layout 2 | `8e5b16e5ff44`  |
| 2774   | Layout 2 | `8e5b16e5ff44`  |
| 2765   | Layout 2 | `8e5b16e5ff44`  |
| 2756   | Layout 2 | `8e5b16e5ff44`  |
| 2750   | Layout 2 | `8e5b16e5ff44`  |
| 2743   | Layout 2 | `8e5b16e5ff44`  |
| 2736   | Layout 2 | `8e5b16e5ff44`  |
| 2726   | Layout 2 | `8e5b16e5ff44`  |
| 2717   | Layout 2 | `8e5b16e5ff44`  |
| 2709   | Layout 2 | `8e5b16e5ff44`  |
| 2703   | Layout 2 | `8e5b16e5ff44`  |
| 2695   | Layout 2 | `8e5b16e5ff44`  |
| 2684   | Layout 2 | `8e5b16e5ff44`  |
| 2672   | Layout 2 | `8e5b16e5ff44`  |
| 2665   | Layout 2 | `8e5b16e5ff44`  |
| 2657   | Layout 2 | `8e5b16e5ff44`  |
| 2649   | Layout 2 | `8e5b16e5ff44`  |
| 2644   | Layout 2 | `8e5b16e5ff44`  |
| 2637   | Layout 2 | `8e5b16e5ff44`  |
| 2629   | Layout 2 | `8e5b16e5ff44`  |
| 2619   | Layout 2 | `8e5b16e5ff44`  |
| 2612   | Layout 2 | `8e5b16e5ff44`  |
| 2606   | Layout 2 | `8e5b16e5ff44`  |
| 2602   | Layout 2 | `8e5b16e5ff44`  |
| 2601   | Layout 2 | `8e5b16e5ff44`  |
| 2592   | Layout 2 | `8e5b16e5ff44`  |
| 2583   | Layout 2 | `8e5b16e5ff44`  |
| 2575   | Layout 2 | `8e5b16e5ff44`  |
| 2567   | Layout 2 | `8e5b16e5ff44`  |
| 2560   | Layout 2 | `8e5b16e5ff44`  |
| 2553   | Layout 2 | `8e5b16e5ff44`  |
| 2545   | Layout 2 | `8e5b16e5ff44`  |
| 2538   | Layout 2 | `8e5b16e5ff44`  |
| 2529   | Layout 2 | `8e5b16e5ff44`  |
| 2519   | Layout 2 | `8e5b16e5ff44`  |
| 2513   | Layout 2 | `8e5b16e5ff44`  |
| 2510   | Layout 2 | `8e5b16e5ff44`  |
| 2507   | Layout 2 | `8e5b16e5ff44`  |
| 2503   | Layout 2 | `8e5b16e5ff44`  |
| 2498   | Layout 2 | `8e5b16e5ff44`  |
| 2492   | Layout 2 | `8e5b16e5ff44`  |
| 2487   | Layout 2 | `8e5b16e5ff44`  |
| 2480   | Layout 2 | `8e5b16e5ff44`  |
| 2474   | Layout 2 | `8e5b16e5ff44`  |
| 2468   | Layout 2 | `8e5b16e5ff44`  |
| 2460   | Layout 2 | `8e5b16e5ff44`  |
| 2453   | Layout 2 | `8e5b16e5ff44`  |
| 2444   | Layout 2 | `8e5b16e5ff44`  |
| 2438   | Layout 2 | `8e5b16e5ff44`  |
| 2434   | Layout 2 | `8e5b16e5ff44`  |
| 2429   | Layout 2 | `8e5b16e5ff44`  |
| 2421   | Layout 2 | `8e5b16e5ff44`  |
| 2414   | Layout 2 | `8e5b16e5ff44`  |
| 2407   | Layout 2 | `8e5b16e5ff44`  |
| 2401   | Layout 2 | `8e5b16e5ff44`  |
| 2397   | Layout 2 | `8e5b16e5ff44`  |
| 2393   | Layout 2 | `8e5b16e5ff44`  |
| 2384   | Layout 2 | `8e5b16e5ff44`  |
| 2378   | Layout 2 | `8e5b16e5ff44`  |
| 2372   | Layout 2 | `8e5b16e5ff44`  |
| 2358   | Layout 2 | `8e5b16e5ff44`  |
| 2352   | Layout 2 | `8e5b16e5ff44`  |
| 2347   | Layout 2 | `8e5b16e5ff44`  |
| 2343   | Layout 2 | `8e5b16e5ff44`  |
| 2335   | Layout 2 | `8e5b16e5ff44`  |
| 2327   | Layout 2 | `8e5b16e5ff44`  |
| 2324   | Layout 2 | `8e5b16e5ff44`  |
| 2319   | Layout 2 | `8e5b16e5ff44`  |
| 2313   | Layout 2 | `8e5b16e5ff44`  |
| 2308   | Layout 2 | `8e5b16e5ff44`  |
| 2302   | Layout 2 | `8e5b16e5ff44`  |
| 2295   | Layout 2 | `8e5b16e5ff44`  |
| 2290   | Layout 2 | `8e5b16e5ff44`  |
| 2284   | Layout 2 | `8e5b16e5ff44`  |
| 2276   | Layout 2 | `8e5b16e5ff44`  |
| 2269   | Layout 2 | `8e5b16e5ff44`  |
| 2259   | Layout 2 | `8e5b16e5ff44`  |
| 2250   | Layout 2 | `8e5b16e5ff44`  |
| 2243   | Layout 2 | `8e5b16e5ff44`  |
| 2235   | Layout 2 | `8e5b16e5ff44`  |
| 2229   | Layout 2 | `8e5b16e5ff44`  |
| 2224   | Layout 2 | `8e5b16e5ff44`  |
| 2218   | Layout 2 | `8e5b16e5ff44`  |
| 2215   | Layout 2 | `8e5b16e5ff44`  |
| 2207   | Layout 2 | `8e5b16e5ff44`  |
| 2203   | Layout 2 | `8e5b16e5ff44`  |
| 2196   | Layout 2 | `8e5b16e5ff44`  |
| 2192   | Layout 2 | `8e5b16e5ff44`  |
| 2189   | Layout 2 | `8e5b16e5ff44`  |
| 2183   | Layout 2 | `8e5b16e5ff44`  |
| 2179   | Layout 2 | `8e5b16e5ff44`  |
| 2171   | Layout 2 | `8e5b16e5ff44`  |
| 2163   | Layout 2 | `8e5b16e5ff44`  |
| 2156   | Layout 2 | `8e5b16e5ff44`  |
| 2151   | Layout 2 | `8e5b16e5ff44`  |
| 2147   | Layout 2 | `8e5b16e5ff44`  |
| 2142   | Layout 2 | `8e5b16e5ff44`  |
| 2138   | Layout 2 | `8e5b16e5ff44`  |
| 2134   | Layout 2 | `8e5b16e5ff44`  |
| 2130   | Layout 2 | `8e5b16e5ff44`  |
| 2122   | Layout 2 | `8e5b16e5ff44`  |
| 2107   | Layout 2 | `8e5b16e5ff44`  |
| 2098   | Layout 2 | `8e5b16e5ff44`  |
| 2089   | Layout 2 | `8e5b16e5ff44`  |
| 2081   | Layout 2 | `8e5b16e5ff44`  |
| 2073   | Layout 2 | `8e5b16e5ff44`  |
| 2067   | Layout 2 | `8e5b16e5ff44`  |
| 2063   | Layout 2 | `8e5b16e5ff44`  |
| 2059   | Layout 2 | `8e5b16e5ff44`  |
| 2052   | Layout 2 | `8e5b16e5ff44`  |
| 2044   | Layout 2 | `8e5b16e5ff44`  |
| 2039   | Layout 2 | `8e5b16e5ff44`  |
| 2032   | Layout 2 | `8e5b16e5ff44`  |
| 2025   | Layout 2 | `8e5b16e5ff44`  |
| 2011   | Layout 2 | `8e5b16e5ff44`  |
| 2005   | Layout 2 | `8e5b16e5ff44`  |
| 2000   | Layout 2 | `8e5b16e5ff44`  |
| 1996   | Layout 2 | `8e5b16e5ff44`  |
| 1991   | Layout 2 | `8e5b16e5ff44`  |
| 1985   | Layout 2 | `8e5b16e5ff44`  |
| 1980   | Layout 2 | `8e5b16e5ff44`  |
| 1969   | Layout 2 | `8e5b16e5ff44`  |
| 1964   | Layout 2 | `8e5b16e5ff44`  |
| 1958   | Layout 2 | `8e5b16e5ff44`  |
| 1950   | Layout 2 | `8e5b16e5ff44`  |
| 1945   | Layout 2 | `8e5b16e5ff44`  |
| 1937   | Layout 2 | `8e5b16e5ff44`  |
| 1933   | Layout 2 | `8e5b16e5ff44`  |
| 1927   | Layout 2 | `8e5b16e5ff44`  |
| 1921   | Layout 2 | `8e5b16e5ff44`  |
| 1914   | Layout 2 | `8e5b16e5ff44`  |
| 1908   | Layout 2 | `8e5b16e5ff44`  |
| 1897   | Layout 2 | `8e5b16e5ff44`  |
| 1892   | Layout 2 | `8e5b16e5ff44`  |
| 1886   | Layout 2 | `8e5b16e5ff44`  |
| 1881   | Layout 2 | `8e5b16e5ff44`  |
| 1871   | Layout 2 | `8e5b16e5ff44`  |
| 1866   | Layout 2 | `8e5b16e5ff44`  |
| 1862   | Layout 2 | `8e5b16e5ff44`  |
| 1854   | Layout 2 | `8e5b16e5ff44`  |
| 1846   | Layout 2 | `8e5b16e5ff44`  |
| 1838   | Layout 2 | `8e5b16e5ff44`  |
| 1832   | Layout 2 | `8e5b16e5ff44`  |
| 1826   | Layout 2 | `8e5b16e5ff44`  |
| 1822   | Layout 2 | `8e5b16e5ff44`  |
| 1818   | Layout 2 | `8e5b16e5ff44`  |
| 1804   | Layout 2 | `8e5b16e5ff44`  |
| 1794   | Layout 2 | `8e5b16e5ff44`  |
| 1790   | Layout 2 | `8e5b16e5ff44`  |
| 1784   | Layout 2 | `8e5b16e5ff44`  |
| 1774   | Layout 2 | `8e5b16e5ff44`  |
| 1771   | Layout 2 | `8e5b16e5ff44`  |
| 1762   | Layout 2 | `8e5b16e5ff44`  |
| 1759   | Layout 2 | `8e5b16e5ff44`  |
| 1754   | Layout 2 | `8e5b16e5ff44`  |
| 1749   | Layout 2 | `8e5b16e5ff44`  |
| 1743   | Layout 2 | `8e5b16e5ff44`  |
| 1737   | Layout 2 | `8e5b16e5ff44`  |
| 1731   | Layout 2 | `8e5b16e5ff44`  |
| 1725   | Layout 2 | `8e5b16e5ff44`  |
| 1717   | Layout 2 | `8e5b16e5ff44`  |
| 1710   | Layout 2 | `8e5b16e5ff44`  |
| 1704   | Layout 2 | `8e5b16e5ff44`  |
| 1698   | Layout 2 | `8e5b16e5ff44`  |
| 1690   | Layout 2 | `8e5b16e5ff44`  |
| 1685   | Layout 2 | `8e5b16e5ff44`  |
| 1680   | Layout 2 | `8e5b16e5ff44`  |
| 1674   | Layout 2 | `8e5b16e5ff44`  |
| 1668   | Layout 2 | `8e5b16e5ff44`  |
| 1659   | Layout 2 | `8e5b16e5ff44`  |
| 1649   | Layout 2 | `8e5b16e5ff44`  |
| 1642   | Layout 2 | `8e5b16e5ff44`  |
| 1636   | Layout 2 | `8e5b16e5ff44`  |
| 1628   | Layout 2 | `8e5b16e5ff44`  |
| 1622   | Layout 2 | `8e5b16e5ff44`  |
| 1614   | Layout 2 | `8e5b16e5ff44`  |
| 1608   | Layout 2 | `8e5b16e5ff44`  |
| 1602   | Layout 2 | `8e5b16e5ff44`  |
| 1598   | Layout 2 | `8e5b16e5ff44`  |
| 1594   | Layout 2 | `8e5b16e5ff44`  |
| 1590   | Layout 2 | `8e5b16e5ff44`  |
| 1587   | Layout 2 | `8e5b16e5ff44`  |
| 1584   | Layout 2 | `8e5b16e5ff44`  |
| 1579   | Layout 2 | `8e5b16e5ff44`  |
| 1572   | Layout 2 | `8e5b16e5ff44`  |
| 1565   | Layout 2 | `8e5b16e5ff44`  |
| 1559   | Layout 2 | `8e5b16e5ff44`  |
| 1554   | Layout 2 | `8e5b16e5ff44`  |
| 1547   | Layout 2 | `8e5b16e5ff44`  |
| 1537   | Layout 2 | `8e5b16e5ff44`  |
| 1529   | Layout 2 | `8e5b16e5ff44`  |
| 1524   | Layout 2 | `8e5b16e5ff44`  |
| 1519   | Layout 2 | `8e5b16e5ff44`  |
| 1509   | Layout 2 | `8e5b16e5ff44`  |
| 1506   | Layout 2 | `8e5b16e5ff44`  |
| 1504   | Layout 2 | `8e5b16e5ff44`  |
| 1500   | Layout 2 | `8e5b16e5ff44`  |
| 1493   | Layout 2 | `8e5b16e5ff44`  |
| 1489   | Layout 2 | `8e5b16e5ff44`  |
| 1485   | Layout 2 | `8e5b16e5ff44`  |
| 1481   | Layout 2 | `8e5b16e5ff44`  |
| 1474   | Layout 2 | `8e5b16e5ff44`  |
| 1466   | Layout 2 | `8e5b16e5ff44`  |
| 1462   | Layout 2 | `8e5b16e5ff44`  |
| 1459   | Layout 2 | `8e5b16e5ff44`  |
| 1453   | Layout 2 | `8e5b16e5ff44`  |
| 1450   | Layout 2 | `8e5b16e5ff44`  |
| 1445   | Layout 2 | `8e5b16e5ff44`  |
| 1439   | Layout 2 | `8e5b16e5ff44`  |
| 1433   | Layout 2 | `8e5b16e5ff44`  |
| 1430   | Layout 2 | `8e5b16e5ff44`  |
| 1426   | Layout 2 | `8e5b16e5ff44`  |
| 1421   | Layout 2 | `8e5b16e5ff44`  |
| 1417   | Layout 2 | `8e5b16e5ff44`  |
| 1416   | Layout 2 | `8e5b16e5ff44`  |
| 1409   | Layout 2 | `8e5b16e5ff44`  |
| 1405   | Layout 2 | `8e5b16e5ff44`  |
| 1401   | Layout 2 | `8e5b16e5ff44`  |
| 1396   | Layout 2 | `8e5b16e5ff44`  |
| 1391   | Layout 2 | `8e5b16e5ff44`  |
| 1390   | Layout 2 | `8e5b16e5ff44`  |
| 1386   | Layout 2 | `8e5b16e5ff44`  |
| 1381   | Layout 2 | `8e5b16e5ff44`  |
| 1379   | Layout 2 | `8e5b16e5ff44`  |
| 1372   | Layout 2 | `8e5b16e5ff44`  |
| 1366   | Layout 2 | `8e5b16e5ff44`  |
| 1364   | Layout 2 | `8e5b16e5ff44`  |
| 1363   | Layout 2 | `8e5b16e5ff44`  |
| 1360   | Layout 2 | `8e5b16e5ff44`  |
| 1358   | Layout 2 | `8e5b16e5ff44`  |
| 1355   | Layout 2 | `8e5b16e5ff44`  |
| 1351   | Layout 2 | `8e5b16e5ff44`  |
| 1348   | Layout 2 | `8e5b16e5ff44`  |
| 1346   | Layout 2 | `8e5b16e5ff44`  |
| 1341   | Layout 1 | `8e5b16e5ff44`  |
| 1340   | Layout 1 | `8e5b16e5ff44`  |
| 1338   | Layout 1 | `8e5b16e5ff44`  |
| 1335   | Layout 1 | `8e5b16e5ff44`  |
| 1333   | Layout 1 | `8e5b16e5ff44`  |
| 1329   | Layout 1 | `8e5b16e5ff44`  |
| 1327   | Layout 1 | `8e5b16e5ff44`  |
| 1324   | Layout 1 | `8e5b16e5ff44`  |
| 1321   | Layout 1 | `8e5b16e5ff44`  |
| 1319   | Layout 1 | `8e5b16e5ff44`  |
| 1318   | Layout 1 | `8e5b16e5ff44`  |
| 1316   | Layout 1 | `8e5b16e5ff44`  |
| 1313   | Layout 1 | `8e5b16e5ff44`  |
| 1311   | Layout 1 | `8e5b16e5ff44`  |
| 1309   | Layout 1 | `8e5b16e5ff44`  |
| 1304   | Layout 1 | `8e5b16e5ff44`  |
| 1292   | Layout 1 | `8e5b16e5ff44`  |
| 1286   | Layout 1 | `8e5b16e5ff44`  |
| 1280   | No file  | `8e5b16e5ff44`  |
| 1276   | No file  | `8e5b16e5ff44`  |
| 1267   | Layout 1 | `8e5b16e5ff44`  |
| 1261   | Layout 1 | `8e5b16e5ff44`  |
| 1256   | No file  | `8e5b16e5ff44`  |
| 1250   | No file  | `8e5b16e5ff44`  |
| 1246   | No file  | `8e5b16e5ff44`  |
| 1239   | No file  | `8e5b16e5ff44`  |
| 1230   | No file  | `8e5b16e5ff44`  |
| 1226   | No file  | `8e5b16e5ff44`  |
| 1220   | No file  | `8e5b16e5ff44`  |
| 1217   | No file  | `8e5b16e5ff44`  |
| 1211   | No file  | `8e5b16e5ff44`  |
| 1210   | No file  | `8e5b16e5ff44`  |
| 1208   | No file  | `8e5b16e5ff44`  |
| 1203   | No file  | `8e5b16e5ff44`  |
| 1197   | No file  | `8e5b16e5ff44`  |
| 1194   | No file  | `8e5b16e5ff44`  |
| 1192   | No file  | `8e5b16e5ff44`  |
| 1187   | No file  | `8e5b16e5ff44`  |
| 1183   | No file  | `8e5b16e5ff44`  |
| 1177   | No file  | `8e5b16e5ff44`  |
| 1173   | No file  | `8e5b16e5ff44`  |
| 1167   | No file  | `8e5b16e5ff44`  |
| 1164   | No file  | `8e5b16e5ff44`  |
| 1156   | No file  | `8e5b16e5ff44`  |
| 1149   | No file  | `8e5b16e5ff44`  |
| 1144   | No file  | `8e5b16e5ff44`  |
| 1137   | No file  | `8e5b16e5ff44`  |
| 1132   | No file  | `8e5b16e5ff44`  |
| 1127   | No file  | `8e5b16e5ff44`  |
| 1122   | No file  | `8e5b16e5ff44`  |
| 1118   | No file  | `8e5b16e5ff44`  |
| 1114   | No file  | `8e5b16e5ff44`  |
| 1109   | No file  | `8e5b16e5ff44`  |
| 1102   | No file  | `8e5b16e5ff44`  |
| 1096   | No file  | `8e5b16e5ff44`  |
| 1088   | No file  | `8e5b16e5ff44`  |
| 1081   | No file  | `8e5b16e5ff44`  |
| 1076   | No file  | `8e5b16e5ff44`  |
| 1069   | No file  | `8e5b16e5ff44`  |
| 1064   | No file  | `8e5b16e5ff44`  |
| 1058   | No file  | `8e5b16e5ff44`  |
| 1051   | No file  | `8e5b16e5ff44`  |
| 1044   | No file  | `8e5b16e5ff44`  |
| 1036   | No file  | `8e5b16e5ff44`  |
| 1026   | No file  | `8e5b16e5ff44`  |
| 1016   | No file  | `8e5b16e5ff44`  |
| 1009   | No file  | `8e5b16e5ff44`  |
| 1005   | No file  | `8e5b16e5ff44`  |
| 1000   | No file  | `8e5b16e5ff44`  |
| 998    | No file  | `8e5b16e5ff44`  |
| 990    | No file  | `8e5b16e5ff44`  |
| 979    | No file  | `8e5b16e5ff44`  |
| 972    | No file  | `8e5b16e5ff44`  |
| 963    | No file  | `8e5b16e5ff44`  |
| 955    | No file  | `8e5b16e5ff44`  |
| 946    | No file  | `8e5b16e5ff44`  |
| 938    | No file  | `8e5b16e5ff44`  |
| 927    | No file  | `8e5b16e5ff44`  |
| 911    | No file  | `8e5b16e5ff44`  |
| 904    | No file  | `8e5b16e5ff44`  |
| 899    | No file  | `8e5b16e5ff44`  |
| 894    | No file  | `8e5b16e5ff44`  |
| 885    | No file  | `8e5b16e5ff44`  |
| 879    | No file  | `8e5b16e5ff44`  |
| 872    | No file  | `8e5b16e5ff44`  |
| 864    | No file  | `8e5b16e5ff44`  |
| 855    | No file  | `8e5b16e5ff44`  |
| 853    | No file  | `8e5b16e5ff44`  |
| 845    | No file  | `8e5b16e5ff44`  |
| 837    | No file  | `8e5b16e5ff44`  |
| 829    | No file  | `8e5b16e5ff44`  |
| 822    | No file  | `8e5b16e5ff44`  |
| 814    | No file  | `8e5b16e5ff44`  |
| 805    | No file  | `8e5b16e5ff44`  |
| 794    | No file  | `8e5b16e5ff44`  |
| 787    | No file  | `8e5b16e5ff44`  |
| 780    | No file  | `8e5b16e5ff44`  |
| 771    | No file  | `8e5b16e5ff44`  |
| 760    | No file  | `8e5b16e5ff44`  |
| 748    | No file  | `8e5b16e5ff44`  |
| 741    | No file  | `8e5b16e5ff44`  |
| 736    | No file  | `8e5b16e5ff44`  |
| 731    | No file  | `8e5b16e5ff44`  |
| 723    | No file  | `8e5b16e5ff44`  |
| 711    | No file  | `8e5b16e5ff44`  |
| 707    | No file  | `8e5b16e5ff44`  |
| 697    | No file  | `8e5b16e5ff44`  |
| 689    | No file  | `8e5b16e5ff44`  |
| 683    | No file  | `8e5b16e5ff44`  |
| 678    | No file  | `8e5b16e5ff44`  |
| 670    | No file  | `8e5b16e5ff44`  |
| 661    | No file  | `8e5b16e5ff44`  |
| 656    | No file  | `8e5b16e5ff44`  |
| 652    | No file  | `8e5b16e5ff44`  |
| 643    | No file  | `8e5b16e5ff44`  |
| 637    | No file  | `8e5b16e5ff44`  |
| 630    | No file  | `8e5b16e5ff44`  |
| 627    | No file  | `8e5b16e5ff44`  |
| 621    | No file  | `8e5b16e5ff44`  |
| 617    | No file  | `8e5b16e5ff44`  |
| 615    | No file  | `8e5b16e5ff44`  |
| 606    | No file  | `8e5b16e5ff44`  |
| 599    | No file  | `8e5b16e5ff44`  |
| 592    | No file  | `8e5b16e5ff44`  |
| 586    | No file  | `8e5b16e5ff44`  |
| 577    | No file  | `8e5b16e5ff44`  |
| 569    | No file  | `8e5b16e5ff44`  |
| 561    | No file  | `8e5b16e5ff44`  |
| 554    | No file  | `8e5b16e5ff44`  |
| 542    | No file  | `8e5b16e5ff44`  |
| 532    | No file  | `8e5b16e5ff44`  |
| 531    | No file  | `8e5b16e5ff44`  |
| 526    | No file  | `8e5b16e5ff44`  |
| 521    | No file  | `8e5b16e5ff44`  |
| 517    | No file  | `8e5b16e5ff44`  |
| 510    | No file  | `8e5b16e5ff44`  |
| 508    | No file  | `8e5b16e5ff44`  |
| 504    | No file  | `8e5b16e5ff44`  |
| 497    | No file  | `8e5b16e5ff44`  |
| 491    | No file  | `8e5b16e5ff44`  |
| 485    | No file  | `8e5b16e5ff44`  |
| 478    | No file  | `8e5b16e5ff44`  |
| 472    | No file  | `8e5b16e5ff44`  |
| 466    | No file  | `8e5b16e5ff44`  |
| 457    | No file  | `8e5b16e5ff44`  |
| 452    | No file  | `8e5b16e5ff44`  |
| 449    | No file  | `8e5b16e5ff44`  |
| 435    | No file  | `8e5b16e5ff44`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                                       |
| ------------------------- | -------- | -------------------------------------------------------------------------- |
| `petoldfusionoffset.dbss` | Optional | `fusion key -> (offset, size)` of every row; the parser walks the main file without it |
| `pet.dbss` + `petoffset.dbss` | Optional | The LOC names of the pets with the row's fusion key                    |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

On client 3474 the file is 4 + 384 x 40 = 15,364 bytes.

### Row (40 bytes)

A 4-byte copy of the fusion key, then the 36 bytes the offset row
addresses.

| Offset  | Type     | Field         | Notes                                                                     |
| ------- | -------- | ------------- | ------------------------------------------------------------------------- |
| `+0x00` | u32      | key_prefix    | The four bytes from `variant` to `tier` read as one u32                   |
| `+0x04` | u8       | variant       | Fusion key byte 0: `variant` of the main pet in `pet.dbss` (sheet `Kind`) |
| `+0x05` | u8       | species       | Fusion key byte 1: `species` (sheet `Race`)                               |
| `+0x06` | u8       | padding_06    | Unused byte of the u32 fusion key (one u32 in the 2016 PDB). See [Fusion Key](pet_dbss.md#fusion-key) |
| `+0x07` | u8       | tier          | Fusion key byte 3: the main pet's tier, from 0                            |
| `+0x08` | u8       | select_tier_0 | First result tier, from 0                                                 |
| `+0x09` | bytes[3] | padding_09 | Alignment bytes of the `select_tier_0` entry, see Notes |
| `+0x0C` | u32      | select_rate_0 | Chance of `select_tier_0`                                                 |
| `+0x10` | u8       | select_tier_1 | Second result tier, from 0; `0` with `select_rate_1` `0` when unused       |
| `+0x11` | bytes[3] | padding_11 | Alignment bytes of the `select_tier_1` entry |
| `+0x14` | u32      | select_rate_1 | `1000000` when used, else `0`                                             |
| `+0x18` | u8       | select_tier_2 | `0` on every row (client 3474)                                            |
| `+0x19` | bytes[3] | padding_19 | Alignment bytes of the `select_tier_2` entry |
| `+0x1C` | u32      | select_rate_2 | `0` on every row (client 3474)                                            |
| `+0x20` | u8       | select_tier_3 | `0` on every row (client 3474)                                            |
| `+0x21` | bytes[3] | padding_21 | Alignment bytes of the `select_tier_3` entry |
| `+0x24` | u32      | select_rate_3 | `0` on every row (client 3474)                                            |

### `petoldfusionoffset.dbss`

Bare offset table into `petoldfusion.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                  |
| ------- | ----------------- | ----- | -------------------------------------- |
| `+0x00` | u32               | count | Equals the `petoldfusion.dbss` count   |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                         |

### Offset Row (12 bytes)

| Offset  | Type | Field      | Notes                                                                       |
| ------- | ---- | ---------- | --------------------------------------------------------------------------- |
| `+0x00` | u32  | fusion_key | Key of the row it points at, equal to its `key_prefix`                      |
| `+0x04` | u32  | offset     | Absolute byte offset in `petoldfusion.dbss` of the row's `variant`, past the key prefix |
| `+0x08` | u32  | size       | `36` on every row: the row without its key prefix                          |

Both files list the keys in the same order, which is not sorted.

## Layout 1

Clients 1261 to 1341 have no key prefix. The offset rows point at the same
field, `variant`.

### Row (36 bytes)

| Offset  | Type     | Field         | Notes |
| ------- | -------- | ------------- | ----- |
| `+0x00` | u8       | variant       |       |
| `+0x01` | u8       | species       |       |
| `+0x02` | u8       | padding_06    | Unused byte of the u32 fusion key (one u32 in the 2016 PDB) |
| `+0x03` | u8       | tier          |       |
| `+0x04` | u8       | select_tier_0 |       |
| `+0x05` | bytes[3] | padding_09 | Alignment |
| `+0x08` | u32      | select_rate_0 |       |
| `+0x0C` | u8       | select_tier_1 |       |
| `+0x0D` | bytes[3] | padding_11 | Alignment |
| `+0x10` | u32      | select_rate_1 |       |
| `+0x14` | u8       | select_tier_2 |       |
| `+0x15` | bytes[3] | padding_19 | Alignment |
| `+0x18` | u32      | select_rate_2 |       |
| `+0x1C` | u8       | select_tier_3 |       |
| `+0x1D` | bytes[3] | padding_21 | Alignment |
| `+0x20` | u32      | select_rate_3 |       |

## Exchange Results

On client 3474 the 384 rows cover 96 variant and species pairs of 42
species, four tiers each. With tiers as the game numbers them:

| Main pet | First result | Chance | Second result | Rows (client 3474) |
| -------- | ------------ | ------ | ------------- | ------------------ |
| Tier 1   | Tier 3       | 50%    | Tier 2        | 95                 |
| Tier 2   | Tier 3       | 70%    | Tier 2        | 94                 |
| Tier 3   | Tier 4       | 30%    | Tier 3        | 94                 |
| Tier 4   | Tier 4       | 100%   | none          | 96                 |

Five rows differ: one Tier 1 row with Tier 2 at 100%, one Tier 2 row with
Tier 3 at 100%, one Tier 2 row with Tier 3 at 40%, one Tier 3 row with
Tier 4 at 100% and one Tier 3 row with Tier 4 at 10%.

## Field Names

The `Pet_OldFusion_Table` sheet of the version 1784 server datasheets has
the columns `Race`, `Kind`, `Tier`, `SelectRate_0` to `SelectRate_3` and
`SelectTier_0` to `SelectTier_3`, and its 380 rows match the file on all 380
keys (`Race` = `species`, `Kind` = `variant`) and all eight value columns,
on client 1784 (380 rows) and on client 3474 (384 rows; the four more are
species `84`, variant `1`). The file stores each tier before its rate; the
sheet lists the rate first, and its empty cells (`<null>`) are the zeros of
the file. The developer workbook (`datasheet_petdatatable.xlsm`) adds the
note columns `#SelectCharacterName_0` to `#SelectCharacterName_3`, which
name each select tier as a generation (`3세대` for `2`), and `#참조 : 합성 세대 정보`
("reference: fusion generation info") with the tier pairs a row stands for
(`1+1` on tier `0`, `1+2, 2+2` on tier `1`).

The game code of client 1784 keys the rows by `gc::PetFusionKey`. The 2016 client's debug symbols have
`gc::PetFusionKey` as one u32 `_value`, and `gc::PetStaticStatus` stores the
same four bytes as `_fusionKey`. The parts take the names of `pet.dbss`.

## Notes

- `padding_09`, `padding_11`, `padding_19` and `padding_21` are the 3 bytes
  between a u8 tier and its 4-byte aligned rate, as in `petfusionnew.dbss`:
  each select is an 8-byte entry copied whole. On client 3474 they read
  `7F 00 00` in the first three entries and `00 00 00` in the fourth, in
  every row; on client 1784 `00 00 00`, `01 00 00`, `00 00 00` and
  `00 00 00`, while the sheet values are the same.
- Clients 1485, 1784, 2107, 2519, 3002 and 3251 ship both files.
- 20 rows on client 3474, all four tiers of five species and variant pairs
  (species `36` variant `1`, `39` and `6`, `84` and `1`, `99` and `99`,
  `100` and `100`), have no pet with their fusion key in `pet.dbss`; the
  handler's Pets column is empty for them.
- No client Lua reads the file: the exchange window
  (`panel_window_petfusion_all_1.luac`) shows the chances of
  [`petfusionnew.dbss`](petfusionnew_dbss.md) and
  [`petfusionnewaddrateinfo.dbss`](petfusionnewaddrateinfo_dbss.md)
  (`ToClient_getMainFusionRate`, `ToClient_getAddFusionRate`).

## Open Questions

### Whether the Server Still Reads the Table

The live exchange window shows the per-tier chances of `petfusionnew.dbss`,
and Garmoth's pets guide gives chances that match those. Whether the
server still uses the per-species rows here (the name says "old"), and
whether `select_rate_1` `1000000` is a cumulative bound or a chance of its
own, is not in the client data.
