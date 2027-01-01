# `findpartymaincategory.dbss` and `findpartysubcategory.dbss` Format

## Purpose

The categories of the party finder: a key and a Korean name per row. The two
files share the format:

| File                         | Sheet                | Rows (client 1784) |
| ---------------------------- | -------------------- | ------------------ |
| `findpartymaincategory.dbss` | `Group_MainCategory` | 5                  |
| `findpartysubcategory.dbss`  | `Sub_Category`       | 7                  |

Client 2959 is the last one with the files.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes | Records      | Row bytes               |
| ------ | -------------- | ---------------------------------- | ----- | ------------ | ----------------------- |
| 3      | 1280 and later | `findpartymaincategory.dbss`       | 108   | 5 Row        | 20 to 22, 21 on average |
| 3      | 1280 and later | `findpartymaincategoryoffset.dbss` | 64    | 5 Offset Row | 12                      |
| 3      | 1280 and later | `findpartysubcategory.dbss`        | 158   | 7 Row        | 20 to 24, 22 on average |
| 3      | 1280 and later | `findpartysubcategoryoffset.dbss`  | 88    | 7 Offset Row | 12                      |
| 2      | 1267 to 1276   | `findpartymaincategory.dbss`       | 88    | 5 Row        | 16 to 18, 17 on average |
| 2      | 1267 to 1276   | `findpartymaincategoryoffset.dbss` | 64    | 5 Offset Row | 12                      |
| 2      | 1267 to 1276   | `findpartysubcategory.dbss`        | 130   | 7 Row        | 16 to 20, 18 on average |
| 2      | 1267 to 1276   | `findpartysubcategoryoffset.dbss`  | 88    | 7 Offset Row | 12                      |
| 1      | 1164 to 1261   | `findpartymaincategory.bss`        | 109   | 5 Row        | 8                       |
| 1      | 1164 to 1261   | `findpartysubcategory.bss`         | 153   | 7 Row        | 8                       |

| Layout | File                               | Known          | Unknown      |
| ------ | ---------------------------------- | -------------- | ------------ |
| 3      | `findpartymaincategory.dbss`       | 88 B (81.5%)   | 20 B (18.5%) |
| 3      | `findpartymaincategoryoffset.dbss` | 64 B (100.0%)  | 0 B (0.0%)   |
| 3      | `findpartysubcategory.dbss`        | 130 B (82.3%)  | 28 B (17.7%) |
| 3      | `findpartysubcategoryoffset.dbss`  | 88 B (100.0%)  | 0 B (0.0%)   |
| 2      | `findpartymaincategory.dbss`       | 88 B (100.0%)  | 0 B (0.0%)   |
| 2      | `findpartymaincategoryoffset.dbss` | 64 B (100.0%)  | 0 B (0.0%)   |
| 2      | `findpartysubcategory.dbss`        | 130 B (100.0%) | 0 B (0.0%)   |
| 2      | `findpartysubcategoryoffset.dbss`  | 88 B (100.0%)  | 0 B (0.0%)   |
| 1      | `findpartymaincategory.bss`        | 109 B (100.0%) | 0 B (0.0%)   |
| 1      | `findpartysubcategory.bss`         | 153 B (100.0%) | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `1c6fe2c364e8`  |
| 3561   | No file  | `1c6fe2c364e8`  |
| 3537   | No file  | `1c6fe2c364e8`  |
| 3483   | No file  | `1c6fe2c364e8`  |
| 3482   | No file  | `1c6fe2c364e8`  |
| 3474   | No file  | `1c6fe2c364e8`  |
| 3473   | No file  | `1c6fe2c364e8`  |
| 3464   | No file  | `1c6fe2c364e8`  |
| 3458   | No file  | `1c6fe2c364e8`  |
| 3454   | No file  | `1c6fe2c364e8`  |
| 3444   | No file  | `1c6fe2c364e8`  |
| 3435   | No file  | `1c6fe2c364e8`  |
| 3426   | No file  | `1c6fe2c364e8`  |
| 3418   | No file  | `1c6fe2c364e8`  |
| 3412   | No file  | `1c6fe2c364e8`  |
| 3402   | No file  | `1c6fe2c364e8`  |
| 3396   | No file  | `1c6fe2c364e8`  |
| 3387   | No file  | `1c6fe2c364e8`  |
| 3381   | No file  | `1c6fe2c364e8`  |
| 3373   | No file  | `1c6fe2c364e8`  |
| 3364   | No file  | `1c6fe2c364e8`  |
| 3356   | No file  | `1c6fe2c364e8`  |
| 3349   | No file  | `1c6fe2c364e8`  |
| 3342   | No file  | `1c6fe2c364e8`  |
| 3335   | No file  | `1c6fe2c364e8`  |
| 3326   | No file  | `1c6fe2c364e8`  |
| 3321   | No file  | `1c6fe2c364e8`  |
| 3314   | No file  | `1c6fe2c364e8`  |
| 3303   | No file  | `1c6fe2c364e8`  |
| 3302   | No file  | `1c6fe2c364e8`  |
| 3293   | No file  | `1c6fe2c364e8`  |
| 3283   | No file  | `1c6fe2c364e8`  |
| 3275   | No file  | `1c6fe2c364e8`  |
| 3267   | No file  | `1c6fe2c364e8`  |
| 3258   | No file  | `1c6fe2c364e8`  |
| 3251   | No file  | `1c6fe2c364e8`  |
| 3242   | No file  | `1c6fe2c364e8`  |
| 3235   | No file  | `1c6fe2c364e8`  |
| 3229   | No file  | `1c6fe2c364e8`  |
| 3212   | No file  | `1c6fe2c364e8`  |
| 3203   | No file  | `1c6fe2c364e8`  |
| 3193   | No file  | `1c6fe2c364e8`  |
| 3186   | No file  | `1c6fe2c364e8`  |
| 3177   | No file  | `1c6fe2c364e8`  |
| 3169   | No file  | `1c6fe2c364e8`  |
| 3158   | No file  | `1c6fe2c364e8`  |
| 3151   | No file  | `1c6fe2c364e8`  |
| 3144   | No file  | `1c6fe2c364e8`  |
| 3133   | No file  | `1c6fe2c364e8`  |
| 3125   | No file  | `1c6fe2c364e8`  |
| 3118   | No file  | `1c6fe2c364e8`  |
| 3111   | No file  | `1c6fe2c364e8`  |
| 3103   | No file  | `1c6fe2c364e8`  |
| 3095   | No file  | `1c6fe2c364e8`  |
| 3086   | No file  | `1c6fe2c364e8`  |
| 3072   | No file  | `1c6fe2c364e8`  |
| 3062   | No file  | `1c6fe2c364e8`  |
| 3052   | No file  | `1c6fe2c364e8`  |
| 3045   | No file  | `1c6fe2c364e8`  |
| 3037   | No file  | `1c6fe2c364e8`  |
| 3030   | No file  | `1c6fe2c364e8`  |
| 3021   | No file  | `1c6fe2c364e8`  |
| 3012   | No file  | `1c6fe2c364e8`  |
| 3002   | No file  | `1c6fe2c364e8`  |
| 2995   | No file  | `1c6fe2c364e8`  |
| 2987   | No file  | `1c6fe2c364e8`  |
| 2978   | No file  | `1c6fe2c364e8`  |
| 2970   | No file  | `1c6fe2c364e8`  |
| 2959   | Layout 3 | `1c6fe2c364e8`  |
| 2951   | Layout 3 | `1c6fe2c364e8`  |
| 2942   | Layout 3 | `1c6fe2c364e8`  |
| 2935   | Layout 3 | `1c6fe2c364e8`  |
| 2932   | Layout 3 | `1c6fe2c364e8`  |
| 2923   | Layout 3 | `1c6fe2c364e8`  |
| 2919   | Layout 3 | `1c6fe2c364e8`  |
| 2907   | Layout 3 | `1c6fe2c364e8`  |
| 2900   | Layout 3 | `1c6fe2c364e8`  |
| 2891   | Layout 3 | `1c6fe2c364e8`  |
| 2882   | Layout 3 | `1c6fe2c364e8`  |
| 2872   | Layout 3 | `1c6fe2c364e8`  |
| 2863   | Layout 3 | `1c6fe2c364e8`  |
| 2855   | Layout 3 | `1c6fe2c364e8`  |
| 2849   | Layout 3 | `1c6fe2c364e8`  |
| 2844   | Layout 3 | `1c6fe2c364e8`  |
| 2834   | Layout 3 | `1c6fe2c364e8`  |
| 2825   | Layout 3 | `1c6fe2c364e8`  |
| 2819   | Layout 3 | `1c6fe2c364e8`  |
| 2811   | Layout 3 | `1c6fe2c364e8`  |
| 2803   | Layout 3 | `1c6fe2c364e8`  |
| 2794   | Layout 3 | `1c6fe2c364e8`  |
| 2783   | Layout 3 | `1c6fe2c364e8`  |
| 2774   | Layout 3 | `1c6fe2c364e8`  |
| 2765   | Layout 3 | `1c6fe2c364e8`  |
| 2756   | Layout 3 | `1c6fe2c364e8`  |
| 2750   | Layout 3 | `1c6fe2c364e8`  |
| 2743   | Layout 3 | `1c6fe2c364e8`  |
| 2736   | Layout 3 | `1c6fe2c364e8`  |
| 2726   | Layout 3 | `1c6fe2c364e8`  |
| 2717   | Layout 3 | `1c6fe2c364e8`  |
| 2709   | Layout 3 | `1c6fe2c364e8`  |
| 2703   | Layout 3 | `1c6fe2c364e8`  |
| 2695   | Layout 3 | `1c6fe2c364e8`  |
| 2684   | Layout 3 | `1c6fe2c364e8`  |
| 2672   | Layout 3 | `1c6fe2c364e8`  |
| 2665   | Layout 3 | `1c6fe2c364e8`  |
| 2657   | Layout 3 | `1c6fe2c364e8`  |
| 2649   | Layout 3 | `1c6fe2c364e8`  |
| 2644   | Layout 3 | `1c6fe2c364e8`  |
| 2637   | Layout 3 | `1c6fe2c364e8`  |
| 2629   | Layout 3 | `1c6fe2c364e8`  |
| 2619   | Layout 3 | `1c6fe2c364e8`  |
| 2612   | Layout 3 | `1c6fe2c364e8`  |
| 2606   | Layout 3 | `1c6fe2c364e8`  |
| 2602   | Layout 3 | `1c6fe2c364e8`  |
| 2601   | Layout 3 | `1c6fe2c364e8`  |
| 2592   | Layout 3 | `1c6fe2c364e8`  |
| 2583   | Layout 3 | `1c6fe2c364e8`  |
| 2575   | Layout 3 | `1c6fe2c364e8`  |
| 2567   | Layout 3 | `1c6fe2c364e8`  |
| 2560   | Layout 3 | `1c6fe2c364e8`  |
| 2553   | Layout 3 | `1c6fe2c364e8`  |
| 2545   | Layout 3 | `1c6fe2c364e8`  |
| 2538   | Layout 3 | `1c6fe2c364e8`  |
| 2529   | Layout 3 | `1c6fe2c364e8`  |
| 2519   | Layout 3 | `1c6fe2c364e8`  |
| 2513   | Layout 3 | `1c6fe2c364e8`  |
| 2510   | Layout 3 | `1c6fe2c364e8`  |
| 2507   | Layout 3 | `1c6fe2c364e8`  |
| 2503   | Layout 3 | `1c6fe2c364e8`  |
| 2498   | Layout 3 | `1c6fe2c364e8`  |
| 2492   | Layout 3 | `1c6fe2c364e8`  |
| 2487   | Layout 3 | `1c6fe2c364e8`  |
| 2480   | Layout 3 | `1c6fe2c364e8`  |
| 2474   | Layout 3 | `1c6fe2c364e8`  |
| 2468   | Layout 3 | `1c6fe2c364e8`  |
| 2460   | Layout 3 | `1c6fe2c364e8`  |
| 2453   | Layout 3 | `1c6fe2c364e8`  |
| 2444   | Layout 3 | `1c6fe2c364e8`  |
| 2438   | Layout 3 | `1c6fe2c364e8`  |
| 2434   | Layout 3 | `1c6fe2c364e8`  |
| 2429   | Layout 3 | `1c6fe2c364e8`  |
| 2421   | Layout 3 | `1c6fe2c364e8`  |
| 2414   | Layout 3 | `1c6fe2c364e8`  |
| 2407   | Layout 3 | `1c6fe2c364e8`  |
| 2401   | Layout 3 | `1c6fe2c364e8`  |
| 2397   | Layout 3 | `1c6fe2c364e8`  |
| 2393   | Layout 3 | `1c6fe2c364e8`  |
| 2384   | Layout 3 | `1c6fe2c364e8`  |
| 2378   | Layout 3 | `1c6fe2c364e8`  |
| 2372   | Layout 3 | `1c6fe2c364e8`  |
| 2358   | Layout 3 | `1c6fe2c364e8`  |
| 2352   | Layout 3 | `1c6fe2c364e8`  |
| 2347   | Layout 3 | `1c6fe2c364e8`  |
| 2343   | Layout 3 | `1c6fe2c364e8`  |
| 2335   | Layout 3 | `1c6fe2c364e8`  |
| 2327   | Layout 3 | `1c6fe2c364e8`  |
| 2324   | Layout 3 | `1c6fe2c364e8`  |
| 2319   | Layout 3 | `1c6fe2c364e8`  |
| 2313   | Layout 3 | `1c6fe2c364e8`  |
| 2308   | Layout 3 | `1c6fe2c364e8`  |
| 2302   | Layout 3 | `1c6fe2c364e8`  |
| 2295   | Layout 3 | `1c6fe2c364e8`  |
| 2290   | Layout 3 | `1c6fe2c364e8`  |
| 2284   | Layout 3 | `1c6fe2c364e8`  |
| 2276   | Layout 3 | `1c6fe2c364e8`  |
| 2269   | Layout 3 | `1c6fe2c364e8`  |
| 2259   | Layout 3 | `1c6fe2c364e8`  |
| 2250   | Layout 3 | `1c6fe2c364e8`  |
| 2243   | Layout 3 | `1c6fe2c364e8`  |
| 2235   | Layout 3 | `1c6fe2c364e8`  |
| 2229   | Layout 3 | `1c6fe2c364e8`  |
| 2224   | Layout 3 | `1c6fe2c364e8`  |
| 2218   | Layout 3 | `1c6fe2c364e8`  |
| 2215   | Layout 3 | `1c6fe2c364e8`  |
| 2207   | Layout 3 | `1c6fe2c364e8`  |
| 2203   | Layout 3 | `1c6fe2c364e8`  |
| 2196   | Layout 3 | `1c6fe2c364e8`  |
| 2192   | Layout 3 | `1c6fe2c364e8`  |
| 2189   | Layout 3 | `1c6fe2c364e8`  |
| 2183   | Layout 3 | `1c6fe2c364e8`  |
| 2179   | Layout 3 | `1c6fe2c364e8`  |
| 2171   | Layout 3 | `1c6fe2c364e8`  |
| 2163   | Layout 3 | `1c6fe2c364e8`  |
| 2156   | Layout 3 | `1c6fe2c364e8`  |
| 2151   | Layout 3 | `1c6fe2c364e8`  |
| 2147   | Layout 3 | `1c6fe2c364e8`  |
| 2142   | Layout 3 | `1c6fe2c364e8`  |
| 2138   | Layout 3 | `1c6fe2c364e8`  |
| 2134   | Layout 3 | `1c6fe2c364e8`  |
| 2130   | Layout 3 | `1c6fe2c364e8`  |
| 2122   | Layout 3 | `1c6fe2c364e8`  |
| 2107   | Layout 3 | `1c6fe2c364e8`  |
| 2098   | Layout 3 | `1c6fe2c364e8`  |
| 2089   | Layout 3 | `1c6fe2c364e8`  |
| 2081   | Layout 3 | `1c6fe2c364e8`  |
| 2073   | Layout 3 | `1c6fe2c364e8`  |
| 2067   | Layout 3 | `1c6fe2c364e8`  |
| 2063   | Layout 3 | `1c6fe2c364e8`  |
| 2059   | Layout 3 | `1c6fe2c364e8`  |
| 2052   | Layout 3 | `1c6fe2c364e8`  |
| 2044   | Layout 3 | `1c6fe2c364e8`  |
| 2039   | Layout 3 | `1c6fe2c364e8`  |
| 2032   | Layout 3 | `1c6fe2c364e8`  |
| 2025   | Layout 3 | `1c6fe2c364e8`  |
| 2011   | Layout 3 | `1c6fe2c364e8`  |
| 2005   | Layout 3 | `1c6fe2c364e8`  |
| 2000   | Layout 3 | `1c6fe2c364e8`  |
| 1996   | Layout 3 | `1c6fe2c364e8`  |
| 1991   | Layout 3 | `1c6fe2c364e8`  |
| 1985   | Layout 3 | `1c6fe2c364e8`  |
| 1980   | Layout 3 | `1c6fe2c364e8`  |
| 1969   | Layout 3 | `1c6fe2c364e8`  |
| 1964   | Layout 3 | `1c6fe2c364e8`  |
| 1958   | Layout 3 | `1c6fe2c364e8`  |
| 1950   | Layout 3 | `1c6fe2c364e8`  |
| 1945   | Layout 3 | `1c6fe2c364e8`  |
| 1937   | Layout 3 | `1c6fe2c364e8`  |
| 1933   | Layout 3 | `1c6fe2c364e8`  |
| 1927   | Layout 3 | `1c6fe2c364e8`  |
| 1921   | Layout 3 | `1c6fe2c364e8`  |
| 1914   | Layout 3 | `1c6fe2c364e8`  |
| 1908   | Layout 3 | `1c6fe2c364e8`  |
| 1897   | Layout 3 | `1c6fe2c364e8`  |
| 1892   | Layout 3 | `1c6fe2c364e8`  |
| 1886   | Layout 3 | `1c6fe2c364e8`  |
| 1881   | Layout 3 | `1c6fe2c364e8`  |
| 1871   | Layout 3 | `1c6fe2c364e8`  |
| 1866   | Layout 3 | `1c6fe2c364e8`  |
| 1862   | Layout 3 | `1c6fe2c364e8`  |
| 1854   | Layout 3 | `1c6fe2c364e8`  |
| 1846   | Layout 3 | `1c6fe2c364e8`  |
| 1838   | Layout 3 | `1c6fe2c364e8`  |
| 1832   | Layout 3 | `1c6fe2c364e8`  |
| 1826   | Layout 3 | `1c6fe2c364e8`  |
| 1822   | Layout 3 | `1c6fe2c364e8`  |
| 1818   | Layout 3 | `1c6fe2c364e8`  |
| 1804   | Layout 3 | `1c6fe2c364e8`  |
| 1794   | Layout 3 | `1c6fe2c364e8`  |
| 1790   | Layout 3 | `1c6fe2c364e8`  |
| 1784   | Layout 3 | `1c6fe2c364e8`  |
| 1774   | Layout 3 | `1c6fe2c364e8`  |
| 1771   | Layout 3 | `1c6fe2c364e8`  |
| 1762   | Layout 3 | `1c6fe2c364e8`  |
| 1759   | Layout 3 | `1c6fe2c364e8`  |
| 1754   | Layout 3 | `1c6fe2c364e8`  |
| 1749   | Layout 3 | `1c6fe2c364e8`  |
| 1743   | Layout 3 | `1c6fe2c364e8`  |
| 1737   | Layout 3 | `1c6fe2c364e8`  |
| 1731   | Layout 3 | `1c6fe2c364e8`  |
| 1725   | Layout 3 | `1c6fe2c364e8`  |
| 1717   | Layout 3 | `1c6fe2c364e8`  |
| 1710   | Layout 3 | `1c6fe2c364e8`  |
| 1704   | Layout 3 | `1c6fe2c364e8`  |
| 1698   | Layout 3 | `1c6fe2c364e8`  |
| 1690   | Layout 3 | `1c6fe2c364e8`  |
| 1685   | Layout 3 | `1c6fe2c364e8`  |
| 1680   | Layout 3 | `1c6fe2c364e8`  |
| 1674   | Layout 3 | `1c6fe2c364e8`  |
| 1668   | Layout 3 | `1c6fe2c364e8`  |
| 1659   | Layout 3 | `1c6fe2c364e8`  |
| 1649   | Layout 3 | `1c6fe2c364e8`  |
| 1642   | Layout 3 | `1c6fe2c364e8`  |
| 1636   | Layout 3 | `1c6fe2c364e8`  |
| 1628   | Layout 3 | `1c6fe2c364e8`  |
| 1622   | Layout 3 | `1c6fe2c364e8`  |
| 1614   | Layout 3 | `1c6fe2c364e8`  |
| 1608   | Layout 3 | `1c6fe2c364e8`  |
| 1602   | Layout 3 | `1c6fe2c364e8`  |
| 1598   | Layout 3 | `1c6fe2c364e8`  |
| 1594   | Layout 3 | `1c6fe2c364e8`  |
| 1590   | Layout 3 | `1c6fe2c364e8`  |
| 1587   | Layout 3 | `1c6fe2c364e8`  |
| 1584   | Layout 3 | `1c6fe2c364e8`  |
| 1579   | Layout 3 | `1c6fe2c364e8`  |
| 1572   | Layout 3 | `1c6fe2c364e8`  |
| 1565   | Layout 3 | `1c6fe2c364e8`  |
| 1559   | Layout 3 | `1c6fe2c364e8`  |
| 1554   | Layout 3 | `1c6fe2c364e8`  |
| 1547   | Layout 3 | `1c6fe2c364e8`  |
| 1537   | Layout 3 | `1c6fe2c364e8`  |
| 1529   | Layout 3 | `1c6fe2c364e8`  |
| 1524   | Layout 3 | `1c6fe2c364e8`  |
| 1519   | Layout 3 | `1c6fe2c364e8`  |
| 1509   | Layout 3 | `1c6fe2c364e8`  |
| 1506   | Layout 3 | `1c6fe2c364e8`  |
| 1504   | Layout 3 | `1c6fe2c364e8`  |
| 1500   | Layout 3 | `1c6fe2c364e8`  |
| 1493   | Layout 3 | `1c6fe2c364e8`  |
| 1489   | Layout 3 | `1c6fe2c364e8`  |
| 1485   | Layout 3 | `1c6fe2c364e8`  |
| 1481   | Layout 3 | `1c6fe2c364e8`  |
| 1474   | Layout 3 | `1c6fe2c364e8`  |
| 1466   | Layout 3 | `1c6fe2c364e8`  |
| 1462   | Layout 3 | `1c6fe2c364e8`  |
| 1459   | Layout 3 | `1c6fe2c364e8`  |
| 1453   | Layout 3 | `1c6fe2c364e8`  |
| 1450   | Layout 3 | `1c6fe2c364e8`  |
| 1445   | Layout 3 | `1c6fe2c364e8`  |
| 1439   | Layout 3 | `1c6fe2c364e8`  |
| 1433   | Layout 3 | `1c6fe2c364e8`  |
| 1430   | Layout 3 | `1c6fe2c364e8`  |
| 1426   | Layout 3 | `1c6fe2c364e8`  |
| 1421   | Layout 3 | `1c6fe2c364e8`  |
| 1417   | Layout 3 | `1c6fe2c364e8`  |
| 1416   | Layout 3 | `1c6fe2c364e8`  |
| 1409   | Layout 3 | `1c6fe2c364e8`  |
| 1405   | Layout 3 | `1c6fe2c364e8`  |
| 1401   | Layout 3 | `1c6fe2c364e8`  |
| 1396   | Layout 3 | `1c6fe2c364e8`  |
| 1391   | Layout 3 | `1c6fe2c364e8`  |
| 1390   | Layout 3 | `1c6fe2c364e8`  |
| 1386   | Layout 3 | `1c6fe2c364e8`  |
| 1381   | Layout 3 | `1c6fe2c364e8`  |
| 1379   | Layout 3 | `1c6fe2c364e8`  |
| 1372   | Layout 3 | `1c6fe2c364e8`  |
| 1366   | Layout 3 | `1c6fe2c364e8`  |
| 1364   | Layout 3 | `1c6fe2c364e8`  |
| 1363   | Layout 3 | `1c6fe2c364e8`  |
| 1360   | Layout 3 | `1c6fe2c364e8`  |
| 1358   | Layout 3 | `1c6fe2c364e8`  |
| 1355   | Layout 3 | `1c6fe2c364e8`  |
| 1351   | Layout 3 | `1c6fe2c364e8`  |
| 1348   | Layout 3 | `1c6fe2c364e8`  |
| 1346   | Layout 3 | `1c6fe2c364e8`  |
| 1341   | Layout 3 | `1c6fe2c364e8`  |
| 1340   | Layout 3 | `1c6fe2c364e8`  |
| 1338   | Layout 3 | `1c6fe2c364e8`  |
| 1335   | Layout 3 | `1c6fe2c364e8`  |
| 1333   | Layout 3 | `1c6fe2c364e8`  |
| 1329   | Layout 3 | `1c6fe2c364e8`  |
| 1327   | Layout 3 | `1c6fe2c364e8`  |
| 1324   | Layout 3 | `1c6fe2c364e8`  |
| 1321   | Layout 3 | `1c6fe2c364e8`  |
| 1319   | Layout 3 | `1c6fe2c364e8`  |
| 1318   | Layout 3 | `1c6fe2c364e8`  |
| 1316   | Layout 3 | `1c6fe2c364e8`  |
| 1313   | Layout 3 | `1c6fe2c364e8`  |
| 1311   | Layout 3 | `1c6fe2c364e8`  |
| 1309   | Layout 3 | `1c6fe2c364e8`  |
| 1304   | Layout 3 | `1c6fe2c364e8`  |
| 1292   | Layout 3 | `1c6fe2c364e8`  |
| 1286   | Layout 3 | `1c6fe2c364e8`  |
| 1280   | Layout 3 | `1c6fe2c364e8`  |
| 1276   | Layout 2 | `1c6fe2c364e8`  |
| 1267   | Layout 2 | `1c6fe2c364e8`  |
| 1261   | Layout 1 | `1c6fe2c364e8`  |
| 1256   | Layout 1 | `1c6fe2c364e8`  |
| 1250   | Layout 1 | `1c6fe2c364e8`  |
| 1246   | Layout 1 | `1c6fe2c364e8`  |
| 1239   | Layout 1 | `1c6fe2c364e8`  |
| 1230   | Layout 1 | `1c6fe2c364e8`  |
| 1226   | Layout 1 | `1c6fe2c364e8`  |
| 1220   | Layout 1 | `1c6fe2c364e8`  |
| 1217   | Layout 1 | `1c6fe2c364e8`  |
| 1211   | Layout 1 | `1c6fe2c364e8`  |
| 1210   | Layout 1 | `1c6fe2c364e8`  |
| 1208   | Layout 1 | `1c6fe2c364e8`  |
| 1203   | Layout 1 | `1c6fe2c364e8`  |
| 1197   | Layout 1 | `1c6fe2c364e8`  |
| 1194   | Layout 1 | `1c6fe2c364e8`  |
| 1192   | Layout 1 | `1c6fe2c364e8`  |
| 1187   | Layout 1 | `1c6fe2c364e8`  |
| 1183   | Layout 1 | `1c6fe2c364e8`  |
| 1177   | Layout 1 | `1c6fe2c364e8`  |
| 1173   | Layout 1 | `1c6fe2c364e8`  |
| 1167   | Layout 1 | `1c6fe2c364e8`  |
| 1164   | Layout 1 | `1c6fe2c364e8`  |
| 1156   | No file  | `1c6fe2c364e8`  |
| 1149   | No file  | `1c6fe2c364e8`  |
| 1144   | No file  | `1c6fe2c364e8`  |
| 1137   | No file  | `1c6fe2c364e8`  |
| 1132   | No file  | `1c6fe2c364e8`  |
| 1127   | No file  | `1c6fe2c364e8`  |
| 1122   | No file  | `1c6fe2c364e8`  |
| 1118   | No file  | `1c6fe2c364e8`  |
| 1114   | No file  | `1c6fe2c364e8`  |
| 1109   | No file  | `1c6fe2c364e8`  |
| 1102   | No file  | `1c6fe2c364e8`  |
| 1096   | No file  | `1c6fe2c364e8`  |
| 1088   | No file  | `1c6fe2c364e8`  |
| 1081   | No file  | `1c6fe2c364e8`  |
| 1076   | No file  | `1c6fe2c364e8`  |
| 1069   | No file  | `1c6fe2c364e8`  |
| 1064   | No file  | `1c6fe2c364e8`  |
| 1058   | No file  | `1c6fe2c364e8`  |
| 1051   | No file  | `1c6fe2c364e8`  |
| 1044   | No file  | `1c6fe2c364e8`  |
| 1036   | No file  | `1c6fe2c364e8`  |
| 1026   | No file  | `1c6fe2c364e8`  |
| 1016   | No file  | `1c6fe2c364e8`  |
| 1009   | No file  | `1c6fe2c364e8`  |
| 1005   | No file  | `1c6fe2c364e8`  |
| 1000   | No file  | `1c6fe2c364e8`  |
| 998    | No file  | `1c6fe2c364e8`  |
| 990    | No file  | `1c6fe2c364e8`  |
| 979    | No file  | `1c6fe2c364e8`  |
| 972    | No file  | `1c6fe2c364e8`  |
| 963    | No file  | `1c6fe2c364e8`  |
| 955    | No file  | `1c6fe2c364e8`  |
| 946    | No file  | `1c6fe2c364e8`  |
| 938    | No file  | `1c6fe2c364e8`  |
| 927    | No file  | `1c6fe2c364e8`  |
| 911    | No file  | `1c6fe2c364e8`  |
| 904    | No file  | `1c6fe2c364e8`  |
| 899    | No file  | `1c6fe2c364e8`  |
| 894    | No file  | `1c6fe2c364e8`  |
| 885    | No file  | `1c6fe2c364e8`  |
| 879    | No file  | `1c6fe2c364e8`  |
| 872    | No file  | `1c6fe2c364e8`  |
| 864    | No file  | `1c6fe2c364e8`  |
| 855    | No file  | `1c6fe2c364e8`  |
| 853    | No file  | `1c6fe2c364e8`  |
| 845    | No file  | `1c6fe2c364e8`  |
| 837    | No file  | `1c6fe2c364e8`  |
| 829    | No file  | `1c6fe2c364e8`  |
| 822    | No file  | `1c6fe2c364e8`  |
| 814    | No file  | `1c6fe2c364e8`  |
| 805    | No file  | `1c6fe2c364e8`  |
| 794    | No file  | `1c6fe2c364e8`  |
| 787    | No file  | `1c6fe2c364e8`  |
| 780    | No file  | `1c6fe2c364e8`  |
| 771    | No file  | `1c6fe2c364e8`  |
| 760    | No file  | `1c6fe2c364e8`  |
| 748    | No file  | `1c6fe2c364e8`  |
| 741    | No file  | `1c6fe2c364e8`  |
| 736    | No file  | `1c6fe2c364e8`  |
| 731    | No file  | `1c6fe2c364e8`  |
| 723    | No file  | `1c6fe2c364e8`  |
| 711    | No file  | `1c6fe2c364e8`  |
| 707    | No file  | `1c6fe2c364e8`  |
| 697    | No file  | `1c6fe2c364e8`  |
| 689    | No file  | `1c6fe2c364e8`  |
| 683    | No file  | `1c6fe2c364e8`  |
| 678    | No file  | `1c6fe2c364e8`  |
| 670    | No file  | `1c6fe2c364e8`  |
| 661    | No file  | `1c6fe2c364e8`  |
| 656    | No file  | `1c6fe2c364e8`  |
| 652    | No file  | `1c6fe2c364e8`  |
| 643    | No file  | `1c6fe2c364e8`  |
| 637    | No file  | `1c6fe2c364e8`  |
| 630    | No file  | `1c6fe2c364e8`  |
| 627    | No file  | `1c6fe2c364e8`  |
| 621    | No file  | `1c6fe2c364e8`  |
| 617    | No file  | `1c6fe2c364e8`  |
| 615    | No file  | `1c6fe2c364e8`  |
| 606    | No file  | `1c6fe2c364e8`  |
| 599    | No file  | `1c6fe2c364e8`  |
| 592    | No file  | `1c6fe2c364e8`  |
| 586    | No file  | `1c6fe2c364e8`  |
| 577    | No file  | `1c6fe2c364e8`  |
| 569    | No file  | `1c6fe2c364e8`  |
| 561    | No file  | `1c6fe2c364e8`  |
| 554    | No file  | `1c6fe2c364e8`  |
| 542    | No file  | `1c6fe2c364e8`  |
| 532    | No file  | `1c6fe2c364e8`  |
| 531    | No file  | `1c6fe2c364e8`  |
| 526    | No file  | `1c6fe2c364e8`  |
| 521    | No file  | `1c6fe2c364e8`  |
| 517    | No file  | `1c6fe2c364e8`  |
| 510    | No file  | `1c6fe2c364e8`  |
| 508    | No file  | `1c6fe2c364e8`  |
| 504    | No file  | `1c6fe2c364e8`  |
| 497    | No file  | `1c6fe2c364e8`  |
| 491    | No file  | `1c6fe2c364e8`  |
| 485    | No file  | `1c6fe2c364e8`  |
| 478    | No file  | `1c6fe2c364e8`  |
| 472    | No file  | `1c6fe2c364e8`  |
| 466    | No file  | `1c6fe2c364e8`  |
| 457    | No file  | `1c6fe2c364e8`  |
| 452    | No file  | `1c6fe2c364e8`  |
| 449    | No file  | `1c6fe2c364e8`  |
| 435    | No file  | `1c6fe2c364e8`  |

<!-- versions:end -->

## Companion Files

| File                               | Required | Role                                                                |
| ---------------------------------- | -------- | ------------------------------------------------------------------- |
| `findpartymaincategoryoffset.dbss` | Optional | `category_key -> (offset, size)` of each row of the main categories |
| `findpartysubcategoryoffset.dbss`  | Optional | The same for the sub categories                                     |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset  | Type           | Field     | Notes          |
| ------- | -------------- | --------- | -------------- |
| `+0x00` | u32            | row_count | Number of rows |
| `+0x04` | Row[row_count] | rows      | See Row        |

### Row (variable: 16 bytes + name)

| Offset                  | Type  | Field                       | Notes                                                                     |
| ----------------------- | ----- | --------------------------- | ------------------------------------------------------------------------- |
| `+0x00`                 | u32   | category_key                | `MainCategoryGroupKey` or `SubCategoryGroupKey` in the sheet, from `1` up |
| `+0x04`                 | str16 | category_name_kr            | `MainCategoryGroupName` or `SubCategoryGroupName` in the sheet            |
| `category_name_kr+0x00` | u32   | unknown_category_name_kr_00 | `0` on every row of both files                                            |

### `findpartymaincategoryoffset.dbss`

| Offset  | Type                  | Field     | Notes                                                    |
| ------- | --------------------- | --------- | -------------------------------------------------------- |
| `+0x00` | u32                   | row_count | Equal to the `row_count` of `findpartymaincategory.dbss` |
| `+0x04` | Offset Row[row_count] | rows      | See Offset Row                                           |

### `findpartysubcategoryoffset.dbss`

| Offset  | Type                  | Field     | Notes                                                   |
| ------- | --------------------- | --------- | ------------------------------------------------------- |
| `+0x00` | u32                   | row_count | Equal to the `row_count` of `findpartysubcategory.dbss` |
| `+0x04` | Offset Row[row_count] | rows      | See Offset Row                                          |

### Offset Row (12 bytes)

| Offset  | Type | Field        | Notes                |
| ------- | ---- | ------------ | -------------------- |
| `+0x00` | u32  | category_key |                      |
| `+0x04` | u32  | offset       | Where the row starts |
| `+0x08` | u32  | size         | Size of the row      |

## Layout 2

The row ends at its name.

### Row (variable: 12 bytes + name)

| Offset  | Type  | Field            | Notes |
| ------- | ----- | ---------------- | ----- |
| `+0x00` | u32   | category_key     |       |
| `+0x04` | str16 | category_name_kr |       |

## Layout 1

The tables are `.bss` files with a string table, and there are no offset files.

### `findpartymaincategory.bss`

| Offset              | Type           | Field              | Notes                         |
| ------------------- | -------------- | ------------------ | ----------------------------- |
| `+0x00`             | char[4]        | magic              | `PABR` (ASCII)                |
| `+0x04`             | u32            | row_count          | Number of rows                |
| `+0x08`             | Row[row_count] | rows               | See Row                       |
| `rows+0x00`         | String Table   | string_table       | The category names            |
| `string_table+0x00` | u32            | string_table_start | File offset of `string_table` |
| `string_table+0x04` | u32            | zero               | Always `0`                    |

### `findpartysubcategory.bss`

| Offset              | Type           | Field              | Notes                         |
| ------------------- | -------------- | ------------------ | ----------------------------- |
| `+0x00`             | char[4]        | magic              | `PABR` (ASCII)                |
| `+0x04`             | u32            | row_count          | Number of rows                |
| `+0x08`             | Row[row_count] | rows               | See Row                       |
| `rows+0x00`         | String Table   | string_table       | The category names            |
| `string_table+0x00` | u32            | string_table_start | File offset of `string_table` |
| `string_table+0x04` | u32            | zero               | Always `0`                    |

### Row (8 bytes)

| Offset  | Type | Field        | Notes                                   |
| ------- | ---- | ------------ | --------------------------------------- |
| `+0x00` | u32  | category_key |                                         |
| `+0x04` | u32  | string_index | String table index of the category name |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes           |
| ------- | ------------------ | ------------ | --------------- |
| `+0x00` | u32                | string_count | Number of names |
| `+0x04` | pstr[string_count] | strings      | Category names  |

## Categories

The names are the same on every client. The English is my translation.

| Key | Main category  | Sub category           |
| --- | -------------- | ---------------------- |
| 1   | 레벨업 (level up) | 발레노스 (Balenos)         |
| 2   | 사냥 (hunting)   | 세렌디아 (Serendia)        |
| 3   | 생활 (life)      | 칼페온 (Calpheon)         |
| 4   | PvP            | 해양 (ocean)             |
| 5   | 자유 (free)      | 우두머리 (boss)            |
| 6   |                | 수렵 (wild game hunting) |
| 7   |                | 기타 (other)             |

## Notes

- Key and name equal the sheets of the version 1784 server datasheets on
  every row.
- LOC has no type with these names on client 1784, so the handler shows the
  Korean text.

## Open Questions

### `unknown_category_name_kr_00`

The u32 after the name came with client 1280 and is `0` on every row. The
sheets have no column left for it.

### Where the Client Uses the Tables

No client Lua string of client 1784 names a party finder category, so how the
window used the two lists is open.
