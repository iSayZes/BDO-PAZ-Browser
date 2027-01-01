# `form.dbss` Format

## Purpose

The forms (looks) of horses and other mounts that the look change windows
offer: one row per form with its type, the action chart index the model
uses, the horse tier, two UI icons and, on newer clients, the characters
that can take the form. On client 3482 the file holds 297 forms (272 on
client 1784): 115 with `type` `0`, all with a horse icon, and 182 with
`type` `1`: 119 more horses, ships and boats, carriages, donkeys, elephants
and a few others. Companion `formoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes  | Records        | Row bytes                 |
| ------ | -------------- | ----------------- | ------ | -------------- | ------------------------- |
| 3      | 3561 and later | `form.dbss`       | 79,439 | 309 Row        | 31 to 269, 257 on average |
| 3      | 3561 and later | `formoffset.dbss` | 3,094  | 309 Offset Row | 10                        |
| 2      | 1996 to 3537   | `form.dbss`       | 77,620 | 302 Row        | 31 to 269, 257 on average |
| 2      | 1996 to 3537   | `formoffset.dbss` | 3,024  | 302 Offset Row | 10                        |
| 1      | 1346 to 1991   | `form.dbss`       | 70,234 | 278 Row        | 27 to 265, 253 on average |
| 1      | 1346 to 1991   | `formoffset.dbss` | 2,784  | 278 Offset Row | 10                        |

| Layout | File              | Known             | Unknown    |
| ------ | ----------------- | ----------------- | ---------- |
| 3      | `form.dbss`       | 79,439 B (100.0%) | 0 B (0.0%) |
| 3      | `formoffset.dbss` | 3,094 B (100.0%)  | 0 B (0.0%) |
| 2      | `form.dbss`       | 77,620 B (100.0%) | 0 B (0.0%) |
| 2      | `formoffset.dbss` | 3,024 B (100.0%)  | 0 B (0.0%) |
| 1      | `form.dbss`       | 70,234 B (100.0%) | 0 B (0.0%) |
| 1      | `formoffset.dbss` | 2,784 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `45f5f5a84dc8`  |
| 3561   | Layout 3             | `45f5f5a84dc8`  |
| 3537   | Layout 2             | `45f5f5a84dc8`  |
| 3483   | Layout 2             | `45f5f5a84dc8`  |
| 3482   | Layout 2             | `45f5f5a84dc8`  |
| 3474   | Layout 2             | `45f5f5a84dc8`  |
| 3473   | Layout 2             | `45f5f5a84dc8`  |
| 3464   | Layout 2             | `45f5f5a84dc8`  |
| 3458   | Layout 2             | `45f5f5a84dc8`  |
| 3454   | Layout 2             | `45f5f5a84dc8`  |
| 3444   | Layout 2             | `45f5f5a84dc8`  |
| 3435   | Layout 2             | `45f5f5a84dc8`  |
| 3426   | Layout 2             | `45f5f5a84dc8`  |
| 3418   | Layout 2             | `45f5f5a84dc8`  |
| 3412   | Layout 2             | `45f5f5a84dc8`  |
| 3402   | Layout 2             | `45f5f5a84dc8`  |
| 3396   | Layout 2             | `45f5f5a84dc8`  |
| 3387   | Layout 2             | `45f5f5a84dc8`  |
| 3381   | Layout 2             | `45f5f5a84dc8`  |
| 3373   | Layout 2             | `45f5f5a84dc8`  |
| 3364   | Layout 2             | `45f5f5a84dc8`  |
| 3356   | Layout 2             | `45f5f5a84dc8`  |
| 3349   | Layout 2             | `45f5f5a84dc8`  |
| 3342   | Layout 2             | `45f5f5a84dc8`  |
| 3335   | Layout 2             | `45f5f5a84dc8`  |
| 3326   | Layout 2             | `45f5f5a84dc8`  |
| 3321   | Layout 2             | `45f5f5a84dc8`  |
| 3314   | Layout 2             | `45f5f5a84dc8`  |
| 3303   | Layout 2             | `45f5f5a84dc8`  |
| 3302   | Layout 2             | `45f5f5a84dc8`  |
| 3293   | Layout 2             | `45f5f5a84dc8`  |
| 3283   | Layout 2             | `45f5f5a84dc8`  |
| 3275   | Layout 2             | `45f5f5a84dc8`  |
| 3267   | Layout 2             | `45f5f5a84dc8`  |
| 3258   | Layout 2             | `45f5f5a84dc8`  |
| 3251   | Layout 2             | `45f5f5a84dc8`  |
| 3242   | Layout 2             | `45f5f5a84dc8`  |
| 3235   | Layout 2             | `45f5f5a84dc8`  |
| 3229   | Layout 2             | `45f5f5a84dc8`  |
| 3212   | Layout 2             | `45f5f5a84dc8`  |
| 3203   | Layout 2             | `45f5f5a84dc8`  |
| 3193   | Layout 2             | `45f5f5a84dc8`  |
| 3186   | Layout 2             | `45f5f5a84dc8`  |
| 3177   | Layout 2             | `45f5f5a84dc8`  |
| 3169   | Layout 2             | `45f5f5a84dc8`  |
| 3158   | Layout 2             | `45f5f5a84dc8`  |
| 3151   | Layout 2             | `45f5f5a84dc8`  |
| 3144   | Layout 2             | `45f5f5a84dc8`  |
| 3133   | Layout 2             | `45f5f5a84dc8`  |
| 3125   | Layout 2             | `45f5f5a84dc8`  |
| 3118   | Layout 2             | `45f5f5a84dc8`  |
| 3111   | Layout 2             | `45f5f5a84dc8`  |
| 3103   | Layout 2             | `45f5f5a84dc8`  |
| 3095   | Layout 2             | `45f5f5a84dc8`  |
| 3086   | Layout 2             | `45f5f5a84dc8`  |
| 3072   | Layout 2             | `45f5f5a84dc8`  |
| 3062   | Layout 2             | `45f5f5a84dc8`  |
| 3052   | Layout 2             | `45f5f5a84dc8`  |
| 3045   | Layout 2             | `45f5f5a84dc8`  |
| 3037   | Layout 2             | `45f5f5a84dc8`  |
| 3030   | Layout 2             | `45f5f5a84dc8`  |
| 3021   | Layout 2             | `45f5f5a84dc8`  |
| 3012   | Layout 2             | `45f5f5a84dc8`  |
| 3002   | Layout 2             | `45f5f5a84dc8`  |
| 2995   | Layout 2             | `45f5f5a84dc8`  |
| 2987   | Layout 2             | `45f5f5a84dc8`  |
| 2978   | Layout 2             | `45f5f5a84dc8`  |
| 2970   | Layout 2             | `45f5f5a84dc8`  |
| 2959   | Layout 2             | `45f5f5a84dc8`  |
| 2951   | Layout 2             | `45f5f5a84dc8`  |
| 2942   | Layout 2             | `45f5f5a84dc8`  |
| 2935   | Layout 2             | `45f5f5a84dc8`  |
| 2932   | Layout 2             | `45f5f5a84dc8`  |
| 2923   | Layout 2             | `45f5f5a84dc8`  |
| 2919   | Layout 2             | `45f5f5a84dc8`  |
| 2907   | Layout 2             | `45f5f5a84dc8`  |
| 2900   | Layout 2             | `45f5f5a84dc8`  |
| 2891   | Layout 2             | `45f5f5a84dc8`  |
| 2882   | Layout 2             | `45f5f5a84dc8`  |
| 2872   | Layout 2             | `45f5f5a84dc8`  |
| 2863   | Layout 2             | `45f5f5a84dc8`  |
| 2855   | Layout 2             | `45f5f5a84dc8`  |
| 2849   | Layout 2             | `45f5f5a84dc8`  |
| 2844   | Layout 2             | `45f5f5a84dc8`  |
| 2834   | Layout 2             | `45f5f5a84dc8`  |
| 2825   | Layout 2             | `45f5f5a84dc8`  |
| 2819   | Layout 2             | `45f5f5a84dc8`  |
| 2811   | Layout 2             | `45f5f5a84dc8`  |
| 2803   | Layout 2             | `45f5f5a84dc8`  |
| 2794   | Layout 2             | `45f5f5a84dc8`  |
| 2783   | Layout 2             | `45f5f5a84dc8`  |
| 2774   | Layout 2             | `45f5f5a84dc8`  |
| 2765   | Layout 2             | `45f5f5a84dc8`  |
| 2756   | Layout 2             | `45f5f5a84dc8`  |
| 2750   | Layout 2             | `45f5f5a84dc8`  |
| 2743   | Layout 2             | `45f5f5a84dc8`  |
| 2736   | Layout 2             | `45f5f5a84dc8`  |
| 2726   | Layout 2             | `45f5f5a84dc8`  |
| 2717   | Layout 2             | `45f5f5a84dc8`  |
| 2709   | Layout 2             | `45f5f5a84dc8`  |
| 2703   | Layout 2             | `45f5f5a84dc8`  |
| 2695   | Layout 2             | `45f5f5a84dc8`  |
| 2684   | Layout 2             | `45f5f5a84dc8`  |
| 2672   | Layout 2             | `45f5f5a84dc8`  |
| 2665   | Layout 2             | `45f5f5a84dc8`  |
| 2657   | Layout 2             | `45f5f5a84dc8`  |
| 2649   | Layout 2             | `45f5f5a84dc8`  |
| 2644   | Layout 2             | `45f5f5a84dc8`  |
| 2637   | Layout 2             | `45f5f5a84dc8`  |
| 2629   | Layout 2             | `45f5f5a84dc8`  |
| 2619   | Layout 2             | `45f5f5a84dc8`  |
| 2612   | Layout 2             | `45f5f5a84dc8`  |
| 2606   | Layout 2             | `45f5f5a84dc8`  |
| 2602   | Layout 2             | `45f5f5a84dc8`  |
| 2601   | Layout 2             | `45f5f5a84dc8`  |
| 2592   | Layout 2             | `45f5f5a84dc8`  |
| 2583   | Layout 2             | `45f5f5a84dc8`  |
| 2575   | Layout 2             | `45f5f5a84dc8`  |
| 2567   | Layout 2             | `45f5f5a84dc8`  |
| 2560   | Layout 2             | `45f5f5a84dc8`  |
| 2553   | Layout 2             | `45f5f5a84dc8`  |
| 2545   | Layout 2             | `45f5f5a84dc8`  |
| 2538   | Layout 2             | `45f5f5a84dc8`  |
| 2529   | Layout 2             | `45f5f5a84dc8`  |
| 2519   | Layout 2             | `45f5f5a84dc8`  |
| 2513   | Layout 2             | `45f5f5a84dc8`  |
| 2510   | Layout 2             | `45f5f5a84dc8`  |
| 2507   | Layout 2             | `45f5f5a84dc8`  |
| 2503   | Layout 2             | `45f5f5a84dc8`  |
| 2498   | Layout 2             | `45f5f5a84dc8`  |
| 2492   | Layout 2             | `45f5f5a84dc8`  |
| 2487   | Layout 2             | `45f5f5a84dc8`  |
| 2480   | Layout 2             | `45f5f5a84dc8`  |
| 2474   | Layout 2             | `45f5f5a84dc8`  |
| 2468   | Layout 2             | `45f5f5a84dc8`  |
| 2460   | Layout 2             | `45f5f5a84dc8`  |
| 2453   | Layout 2             | `45f5f5a84dc8`  |
| 2444   | Layout 2             | `45f5f5a84dc8`  |
| 2438   | Layout 2             | `45f5f5a84dc8`  |
| 2434   | Layout 2             | `45f5f5a84dc8`  |
| 2429   | Layout 2             | `45f5f5a84dc8`  |
| 2421   | Layout 2             | `45f5f5a84dc8`  |
| 2414   | Layout 2             | `45f5f5a84dc8`  |
| 2407   | Layout 2             | `45f5f5a84dc8`  |
| 2401   | Layout 2             | `45f5f5a84dc8`  |
| 2397   | Layout 2             | `45f5f5a84dc8`  |
| 2393   | Layout 2             | `45f5f5a84dc8`  |
| 2384   | Layout 2             | `45f5f5a84dc8`  |
| 2378   | Layout 2             | `45f5f5a84dc8`  |
| 2372   | Layout 2             | `45f5f5a84dc8`  |
| 2358   | Layout 2             | `45f5f5a84dc8`  |
| 2352   | Layout 2             | `45f5f5a84dc8`  |
| 2347   | Layout 2             | `45f5f5a84dc8`  |
| 2343   | Layout 2             | `45f5f5a84dc8`  |
| 2335   | Layout 2             | `45f5f5a84dc8`  |
| 2327   | Layout 2             | `45f5f5a84dc8`  |
| 2324   | Layout 2             | `45f5f5a84dc8`  |
| 2319   | Layout 2             | `45f5f5a84dc8`  |
| 2313   | Layout 2             | `45f5f5a84dc8`  |
| 2308   | Layout 2             | `45f5f5a84dc8`  |
| 2302   | Layout 2             | `45f5f5a84dc8`  |
| 2295   | Layout 2             | `45f5f5a84dc8`  |
| 2290   | Layout 2             | `45f5f5a84dc8`  |
| 2284   | Layout 2             | `45f5f5a84dc8`  |
| 2276   | Layout 2             | `45f5f5a84dc8`  |
| 2269   | Layout 2             | `45f5f5a84dc8`  |
| 2259   | Layout 2             | `45f5f5a84dc8`  |
| 2250   | Layout 2             | `45f5f5a84dc8`  |
| 2243   | Layout 2             | `45f5f5a84dc8`  |
| 2235   | Layout 2             | `45f5f5a84dc8`  |
| 2229   | Layout 2             | `45f5f5a84dc8`  |
| 2224   | Layout 2             | `45f5f5a84dc8`  |
| 2218   | Layout 2             | `45f5f5a84dc8`  |
| 2215   | Layout 2             | `45f5f5a84dc8`  |
| 2207   | Layout 2             | `45f5f5a84dc8`  |
| 2203   | Layout 2             | `45f5f5a84dc8`  |
| 2196   | Layout 2             | `45f5f5a84dc8`  |
| 2192   | Layout 2             | `45f5f5a84dc8`  |
| 2189   | Layout 2             | `45f5f5a84dc8`  |
| 2183   | Layout 2             | `45f5f5a84dc8`  |
| 2179   | Layout 2             | `45f5f5a84dc8`  |
| 2171   | Layout 2             | `45f5f5a84dc8`  |
| 2163   | Layout 2             | `45f5f5a84dc8`  |
| 2156   | Layout 2             | `45f5f5a84dc8`  |
| 2151   | Layout 2             | `45f5f5a84dc8`  |
| 2147   | Layout 2             | `45f5f5a84dc8`  |
| 2142   | Layout 2             | `45f5f5a84dc8`  |
| 2138   | Layout 2             | `45f5f5a84dc8`  |
| 2134   | Layout 2             | `45f5f5a84dc8`  |
| 2130   | Layout 2             | `45f5f5a84dc8`  |
| 2122   | Layout 2             | `45f5f5a84dc8`  |
| 2107   | Layout 2             | `45f5f5a84dc8`  |
| 2098   | Layout 2             | `45f5f5a84dc8`  |
| 2089   | Layout 2             | `45f5f5a84dc8`  |
| 2081   | Layout 2             | `45f5f5a84dc8`  |
| 2073   | Layout 2             | `45f5f5a84dc8`  |
| 2067   | Layout 2             | `45f5f5a84dc8`  |
| 2063   | Layout 2             | `45f5f5a84dc8`  |
| 2059   | Layout 2             | `45f5f5a84dc8`  |
| 2052   | Layout 2             | `45f5f5a84dc8`  |
| 2044   | Layout 2             | `45f5f5a84dc8`  |
| 2039   | Layout 2             | `45f5f5a84dc8`  |
| 2032   | Layout 2             | `45f5f5a84dc8`  |
| 2025   | Layout 2             | `45f5f5a84dc8`  |
| 2011   | Layout 2             | `45f5f5a84dc8`  |
| 2005   | Layout 2             | `45f5f5a84dc8`  |
| 2000   | Layout 2             | `45f5f5a84dc8`  |
| 1996   | Layout 2             | `45f5f5a84dc8`  |
| 1991   | Layout 1             | `45f5f5a84dc8`  |
| 1985   | Layout 1             | `45f5f5a84dc8`  |
| 1980   | Layout 1             | `45f5f5a84dc8`  |
| 1969   | Layout 1             | `45f5f5a84dc8`  |
| 1964   | Layout 1             | `45f5f5a84dc8`  |
| 1958   | Layout 1             | `45f5f5a84dc8`  |
| 1950   | Layout 1             | `45f5f5a84dc8`  |
| 1945   | Layout 1             | `45f5f5a84dc8`  |
| 1937   | Layout 1             | `45f5f5a84dc8`  |
| 1933   | Layout 1             | `45f5f5a84dc8`  |
| 1927   | Layout 1             | `45f5f5a84dc8`  |
| 1921   | Layout 1             | `45f5f5a84dc8`  |
| 1914   | Layout 1             | `45f5f5a84dc8`  |
| 1908   | Layout 1             | `45f5f5a84dc8`  |
| 1897   | Layout 1             | `45f5f5a84dc8`  |
| 1892   | Layout 1             | `45f5f5a84dc8`  |
| 1886   | Layout 1             | `45f5f5a84dc8`  |
| 1881   | Layout 1             | `45f5f5a84dc8`  |
| 1871   | Layout 1             | `45f5f5a84dc8`  |
| 1866   | Layout 1             | `45f5f5a84dc8`  |
| 1862   | Layout 1             | `45f5f5a84dc8`  |
| 1854   | Layout 1             | `45f5f5a84dc8`  |
| 1846   | Layout 1             | `45f5f5a84dc8`  |
| 1838   | Layout 1             | `45f5f5a84dc8`  |
| 1832   | Layout 1             | `45f5f5a84dc8`  |
| 1826   | Layout 1             | `45f5f5a84dc8`  |
| 1822   | Layout 1             | `45f5f5a84dc8`  |
| 1818   | Layout 1             | `45f5f5a84dc8`  |
| 1804   | Layout 1             | `45f5f5a84dc8`  |
| 1794   | Layout 1             | `45f5f5a84dc8`  |
| 1790   | Layout 1             | `45f5f5a84dc8`  |
| 1784   | Layout 1             | `45f5f5a84dc8`  |
| 1774   | Layout 1             | `45f5f5a84dc8`  |
| 1771   | Layout 1             | `45f5f5a84dc8`  |
| 1762   | Layout 1             | `45f5f5a84dc8`  |
| 1759   | Layout 1             | `45f5f5a84dc8`  |
| 1754   | Layout 1             | `45f5f5a84dc8`  |
| 1749   | Layout 1             | `45f5f5a84dc8`  |
| 1743   | Layout 1             | `45f5f5a84dc8`  |
| 1737   | Layout 1             | `45f5f5a84dc8`  |
| 1731   | Layout 1             | `45f5f5a84dc8`  |
| 1725   | Layout 1             | `45f5f5a84dc8`  |
| 1717   | Layout 1             | `45f5f5a84dc8`  |
| 1710   | Layout 1             | `45f5f5a84dc8`  |
| 1704   | Layout 1             | `45f5f5a84dc8`  |
| 1698   | Layout 1             | `45f5f5a84dc8`  |
| 1690   | Layout 1             | `45f5f5a84dc8`  |
| 1685   | Layout 1             | `45f5f5a84dc8`  |
| 1680   | Layout 1             | `45f5f5a84dc8`  |
| 1674   | Layout 1             | `45f5f5a84dc8`  |
| 1668   | Layout 1             | `45f5f5a84dc8`  |
| 1659   | Layout 1             | `45f5f5a84dc8`  |
| 1649   | Layout 1             | `45f5f5a84dc8`  |
| 1642   | Layout 1             | `45f5f5a84dc8`  |
| 1636   | Layout 1             | `45f5f5a84dc8`  |
| 1628   | Layout 1             | `45f5f5a84dc8`  |
| 1622   | Layout 1             | `45f5f5a84dc8`  |
| 1614   | Layout 1             | `45f5f5a84dc8`  |
| 1608   | Layout 1             | `45f5f5a84dc8`  |
| 1602   | Layout 1             | `45f5f5a84dc8`  |
| 1598   | Layout 1             | `45f5f5a84dc8`  |
| 1594   | Layout 1             | `45f5f5a84dc8`  |
| 1590   | Layout 1             | `45f5f5a84dc8`  |
| 1587   | Layout 1             | `45f5f5a84dc8`  |
| 1584   | Layout 1             | `45f5f5a84dc8`  |
| 1579   | Layout 1             | `45f5f5a84dc8`  |
| 1572   | Layout 1             | `45f5f5a84dc8`  |
| 1565   | Layout 1             | `45f5f5a84dc8`  |
| 1559   | Layout 1             | `45f5f5a84dc8`  |
| 1554   | Layout 1             | `45f5f5a84dc8`  |
| 1547   | Layout 1             | `45f5f5a84dc8`  |
| 1537   | Layout 1             | `45f5f5a84dc8`  |
| 1529   | Layout 1             | `45f5f5a84dc8`  |
| 1524   | Layout 1             | `45f5f5a84dc8`  |
| 1519   | Layout 1             | `45f5f5a84dc8`  |
| 1509   | Layout 1             | `45f5f5a84dc8`  |
| 1506   | Layout 1             | `45f5f5a84dc8`  |
| 1504   | Layout 1             | `45f5f5a84dc8`  |
| 1500   | Layout 1             | `45f5f5a84dc8`  |
| 1493   | Layout 1             | `45f5f5a84dc8`  |
| 1489   | Layout 1             | `45f5f5a84dc8`  |
| 1485   | Layout 1             | `45f5f5a84dc8`  |
| 1481   | Layout 1             | `45f5f5a84dc8`  |
| 1474   | Layout 1             | `45f5f5a84dc8`  |
| 1466   | Layout 1             | `45f5f5a84dc8`  |
| 1462   | Layout 1             | `45f5f5a84dc8`  |
| 1459   | Layout 1             | `45f5f5a84dc8`  |
| 1453   | Layout 1             | `45f5f5a84dc8`  |
| 1450   | Layout 1             | `45f5f5a84dc8`  |
| 1445   | Layout 1             | `45f5f5a84dc8`  |
| 1439   | Layout 1             | `45f5f5a84dc8`  |
| 1433   | Layout 1             | `45f5f5a84dc8`  |
| 1430   | Layout 1             | `45f5f5a84dc8`  |
| 1426   | Layout 1             | `45f5f5a84dc8`  |
| 1421   | Layout 1             | `45f5f5a84dc8`  |
| 1417   | Layout 1             | `45f5f5a84dc8`  |
| 1416   | Layout 1             | `45f5f5a84dc8`  |
| 1409   | Layout 1             | `45f5f5a84dc8`  |
| 1405   | Layout 1             | `45f5f5a84dc8`  |
| 1401   | Layout 1             | `45f5f5a84dc8`  |
| 1396   | Layout 1             | `45f5f5a84dc8`  |
| 1391   | Layout 1             | `45f5f5a84dc8`  |
| 1390   | Layout 1             | `45f5f5a84dc8`  |
| 1386   | Layout 1             | `45f5f5a84dc8`  |
| 1381   | Layout 1             | `45f5f5a84dc8`  |
| 1379   | Layout 1             | `45f5f5a84dc8`  |
| 1372   | Layout 1             | `45f5f5a84dc8`  |
| 1366   | Layout 1             | `45f5f5a84dc8`  |
| 1364   | Layout 1             | `45f5f5a84dc8`  |
| 1363   | Layout 1             | `45f5f5a84dc8`  |
| 1360   | Layout 1             | `45f5f5a84dc8`  |
| 1358   | Layout 1             | `45f5f5a84dc8`  |
| 1355   | Layout 1             | `45f5f5a84dc8`  |
| 1351   | Layout 1             | `45f5f5a84dc8`  |
| 1348   | Layout 1             | `45f5f5a84dc8`  |
| 1346   | Layout 1             | `45f5f5a84dc8`  |
| 1341   | No documented layout | `45f5f5a84dc8`  |
| 1340   | No documented layout | `45f5f5a84dc8`  |
| 1338   | No documented layout | `45f5f5a84dc8`  |
| 1335   | No documented layout | `45f5f5a84dc8`  |
| 1333   | No documented layout | `45f5f5a84dc8`  |
| 1329   | No documented layout | `45f5f5a84dc8`  |
| 1327   | No documented layout | `45f5f5a84dc8`  |
| 1324   | No documented layout | `45f5f5a84dc8`  |
| 1321   | No documented layout | `45f5f5a84dc8`  |
| 1319   | No documented layout | `45f5f5a84dc8`  |
| 1318   | No documented layout | `45f5f5a84dc8`  |
| 1316   | No documented layout | `45f5f5a84dc8`  |
| 1313   | No documented layout | `45f5f5a84dc8`  |
| 1311   | No documented layout | `45f5f5a84dc8`  |
| 1309   | No documented layout | `45f5f5a84dc8`  |
| 1304   | No documented layout | `45f5f5a84dc8`  |
| 1292   | No documented layout | `45f5f5a84dc8`  |
| 1286   | No documented layout | `45f5f5a84dc8`  |
| 1280   | No documented layout | `45f5f5a84dc8`  |
| 1276   | No documented layout | `45f5f5a84dc8`  |
| 1267   | No file              | `45f5f5a84dc8`  |
| 1261   | No file              | `45f5f5a84dc8`  |
| 1256   | No documented layout | `45f5f5a84dc8`  |
| 1250   | No file              | `45f5f5a84dc8`  |
| 1246   | No file              | `45f5f5a84dc8`  |
| 1239   | No file              | `45f5f5a84dc8`  |
| 1230   | No file              | `45f5f5a84dc8`  |
| 1226   | No file              | `45f5f5a84dc8`  |
| 1220   | No file              | `45f5f5a84dc8`  |
| 1217   | No file              | `45f5f5a84dc8`  |
| 1211   | No file              | `45f5f5a84dc8`  |
| 1210   | No file              | `45f5f5a84dc8`  |
| 1208   | No file              | `45f5f5a84dc8`  |
| 1203   | No file              | `45f5f5a84dc8`  |
| 1197   | No file              | `45f5f5a84dc8`  |
| 1194   | No file              | `45f5f5a84dc8`  |
| 1192   | No file              | `45f5f5a84dc8`  |
| 1187   | No file              | `45f5f5a84dc8`  |
| 1183   | No file              | `45f5f5a84dc8`  |
| 1177   | No file              | `45f5f5a84dc8`  |
| 1173   | No file              | `45f5f5a84dc8`  |
| 1167   | No file              | `45f5f5a84dc8`  |
| 1164   | No file              | `45f5f5a84dc8`  |
| 1156   | No file              | `45f5f5a84dc8`  |
| 1149   | No file              | `45f5f5a84dc8`  |
| 1144   | No file              | `45f5f5a84dc8`  |
| 1137   | No file              | `45f5f5a84dc8`  |
| 1132   | No file              | `45f5f5a84dc8`  |
| 1127   | No file              | `45f5f5a84dc8`  |
| 1122   | No file              | `45f5f5a84dc8`  |
| 1118   | No file              | `45f5f5a84dc8`  |
| 1114   | No file              | `45f5f5a84dc8`  |
| 1109   | No file              | `45f5f5a84dc8`  |
| 1102   | No file              | `45f5f5a84dc8`  |
| 1096   | No file              | `45f5f5a84dc8`  |
| 1088   | No file              | `45f5f5a84dc8`  |
| 1081   | No file              | `45f5f5a84dc8`  |
| 1076   | No file              | `45f5f5a84dc8`  |
| 1069   | No file              | `45f5f5a84dc8`  |
| 1064   | No file              | `45f5f5a84dc8`  |
| 1058   | No file              | `45f5f5a84dc8`  |
| 1051   | No file              | `45f5f5a84dc8`  |
| 1044   | No file              | `45f5f5a84dc8`  |
| 1036   | No file              | `45f5f5a84dc8`  |
| 1026   | No file              | `45f5f5a84dc8`  |
| 1016   | No file              | `45f5f5a84dc8`  |
| 1009   | No file              | `45f5f5a84dc8`  |
| 1005   | No file              | `45f5f5a84dc8`  |
| 1000   | No file              | `45f5f5a84dc8`  |
| 998    | No file              | `45f5f5a84dc8`  |
| 990    | No file              | `45f5f5a84dc8`  |
| 979    | No file              | `45f5f5a84dc8`  |
| 972    | No file              | `45f5f5a84dc8`  |
| 963    | No file              | `45f5f5a84dc8`  |
| 955    | No file              | `45f5f5a84dc8`  |
| 946    | No file              | `45f5f5a84dc8`  |
| 938    | No file              | `45f5f5a84dc8`  |
| 927    | No file              | `45f5f5a84dc8`  |
| 911    | No file              | `45f5f5a84dc8`  |
| 904    | No file              | `45f5f5a84dc8`  |
| 899    | No file              | `45f5f5a84dc8`  |
| 894    | No file              | `45f5f5a84dc8`  |
| 885    | No file              | `45f5f5a84dc8`  |
| 879    | No file              | `45f5f5a84dc8`  |
| 872    | No file              | `45f5f5a84dc8`  |
| 864    | No file              | `45f5f5a84dc8`  |
| 855    | No file              | `45f5f5a84dc8`  |
| 853    | No file              | `45f5f5a84dc8`  |
| 845    | No file              | `45f5f5a84dc8`  |
| 837    | No file              | `45f5f5a84dc8`  |
| 829    | No file              | `45f5f5a84dc8`  |
| 822    | No file              | `45f5f5a84dc8`  |
| 814    | No file              | `45f5f5a84dc8`  |
| 805    | No file              | `45f5f5a84dc8`  |
| 794    | No file              | `45f5f5a84dc8`  |
| 787    | No file              | `45f5f5a84dc8`  |
| 780    | No file              | `45f5f5a84dc8`  |
| 771    | No file              | `45f5f5a84dc8`  |
| 760    | No file              | `45f5f5a84dc8`  |
| 748    | No file              | `45f5f5a84dc8`  |
| 741    | No file              | `45f5f5a84dc8`  |
| 736    | No file              | `45f5f5a84dc8`  |
| 731    | No file              | `45f5f5a84dc8`  |
| 723    | No file              | `45f5f5a84dc8`  |
| 711    | No file              | `45f5f5a84dc8`  |
| 707    | No file              | `45f5f5a84dc8`  |
| 697    | No file              | `45f5f5a84dc8`  |
| 689    | No file              | `45f5f5a84dc8`  |
| 683    | No file              | `45f5f5a84dc8`  |
| 678    | No file              | `45f5f5a84dc8`  |
| 670    | No file              | `45f5f5a84dc8`  |
| 661    | No file              | `45f5f5a84dc8`  |
| 656    | No file              | `45f5f5a84dc8`  |
| 652    | No file              | `45f5f5a84dc8`  |
| 643    | No file              | `45f5f5a84dc8`  |
| 637    | No file              | `45f5f5a84dc8`  |
| 630    | No file              | `45f5f5a84dc8`  |
| 627    | No file              | `45f5f5a84dc8`  |
| 621    | No file              | `45f5f5a84dc8`  |
| 617    | No file              | `45f5f5a84dc8`  |
| 615    | No file              | `45f5f5a84dc8`  |
| 606    | No file              | `45f5f5a84dc8`  |
| 599    | No file              | `45f5f5a84dc8`  |
| 592    | No file              | `45f5f5a84dc8`  |
| 586    | No file              | `45f5f5a84dc8`  |
| 577    | No file              | `45f5f5a84dc8`  |
| 569    | No file              | `45f5f5a84dc8`  |
| 561    | No file              | `45f5f5a84dc8`  |
| 554    | No file              | `45f5f5a84dc8`  |
| 542    | No file              | `45f5f5a84dc8`  |
| 532    | No file              | `45f5f5a84dc8`  |
| 531    | No file              | `45f5f5a84dc8`  |
| 526    | No file              | `45f5f5a84dc8`  |
| 521    | No file              | `45f5f5a84dc8`  |
| 517    | No file              | `45f5f5a84dc8`  |
| 510    | No file              | `45f5f5a84dc8`  |
| 508    | No file              | `45f5f5a84dc8`  |
| 504    | No file              | `45f5f5a84dc8`  |
| 497    | No file              | `45f5f5a84dc8`  |
| 491    | No file              | `45f5f5a84dc8`  |
| 485    | No file              | `45f5f5a84dc8`  |
| 478    | No file              | `45f5f5a84dc8`  |
| 472    | No file              | `45f5f5a84dc8`  |
| 466    | No file              | `45f5f5a84dc8`  |
| 457    | No file              | `45f5f5a84dc8`  |
| 452    | No file              | `45f5f5a84dc8`  |
| 449    | No file              | `45f5f5a84dc8`  |
| 435    | No file              | `45f5f5a84dc8`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                                      |
| ---------------------------- | -------- | ----------------------------------------------------------------------------------------- |
| `formoffset.dbss`            | Optional | `index -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so a listed character without a row shows as plain text   |
| `languagedata_en.loc`        | Optional | Names of the listed characters, LOC type 6                                                |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened the entries of `character_keys` to u32. The row key is a
form, so it stays a u16.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 31 bytes + icon texts + character keys)

| Offset                       | Type                     | Field               | Notes                                                                                      |
| ---------------------------- | ------------------------ | ------------------- | ------------------------------------------------------------------------------------------ |
| `+0x00`                      | u16                      | index               | Row key: the form                                                                          |
| `+0x02`                      | u16                      | index_dup           | Equal to `index` on every row; the offset index points here                               |
| `+0x04`                      | u8                       | type                | `gc::FormType`: `0` horse, `1` the enum count, where the sheet leaves it blank; see Form Types |
| `+0x05`                      | u32                      | action_index        | Action chart index of the look; `0` on 48 rows (client 3482)                               |
| `+0x09`                      | u16                      | tier                | Horse tier `1` to `9`; `0` on 72 rows (client 3482)                                         |
| `+0x0B`                      | str16                    | icon_1              | Stable icon under `ui_texture/` (`New_UI_Common_forLua\Window\Stable\Horse_01.dds`); empty on form `9` |
| `icon_1+0x00`                | str16                    | icon_2              | Second icon: `UI_Main_Mercenary_Icon_Horse.dds` on 295 rows, the goat icon on form `33`, empty on form `9` (client 3482) |
| `icon_2+0x00`                | u32                      | character_key_count | Number of `character_keys`; `0` on 295 of 297 rows (client 3482)                           |
| `icon_2+0x04`                | u32[character_key_count] | character_keys      | `characterstatic.dbss` characters that can take this form                                 |

The rows are in no key order; client 3482 opens with 239, 238, 237.

### `formoffset.dbss`

Bare offset table into `form.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                        |
| ------- | ----------------- | ----- | ---------------------------- |
| `+0x00` | u32               | count | Equals the `form.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row               |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                   |
| ------- | ---- | ----------- | --------------------------------------- |
| `+0x00` | u16  | index       | Key of the row it points at             |
| `+0x02` | u32  | data_offset | Row start + 2, at `index_dup`           |
| `+0x06` | u32  | data_size   | The row less its leading `index`        |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in file order; on clients 1784 and 3482 every index row points at
the row whose `index` is its key.

## Layout 2

The entries of `character_keys` are u16.

### Row (variable: 31 bytes + icon texts + character keys)

| Offset                       | Type                     | Field               | Notes                                                                                      |
| ---------------------------- | ------------------------ | ------------------- | ------------------------------------------------------------------------------------------ |
| `+0x00`                      | u16                      | index | |
| `+0x02`                      | u16                      | index_dup | |
| `+0x04`                      | u8                       | type | |
| `+0x05`                      | u32                      | action_index | |
| `+0x09`                      | u16                      | tier | |
| `+0x0B`                      | str16                    | icon_1 | |
| `icon_1+0x00`                | str16                    | icon_2 | |
| `icon_2+0x00`                | u32                      | character_key_count | |
| `icon_2+0x04`                | u16[character_key_count] | character_keys | |

## Layout 1

The row has no character key list. Only the Row differs from Layout 2.

### Row (variable: 27 bytes + icon texts)

| Offset   | Type  | Field        | Notes                          |
| -------- | ----- | ------------ | ------------------------------ |
| `+0x00`  | u16   | index        | Row key: the form              |
| `+0x02`  | u16   | index_dup    | Equal to `index` on every row  |
| `+0x04`  | u8    | type         | `0` horse, `1` the enum count  |
| `+0x05`  | u32   | action_index | Action chart index of the look |
| `+0x09`  | u16   | tier         | Horse tier                     |
| `+0x0B`  | str16 | icon_1       | Stable icon                    |
| `icon_1+0x00` | str16 | icon_2  | Second icon                    |

## Form Types

The 2016 client's `gc::FormType` (u8) has two values. The `Form_Table`
sheet leaves `Type` blank on 166 rows; the client file holds `1` there.

| Value | Name              | Rows (client 3482) |
| ----- | ----------------- | ------------------ |
| 0     | `eFormType_Horse` | 115                |
| 1     | `eFormType_Count` | 182                |

## Field Names

The 2016 `gc::FormStaticStatus` holds `_index` (u16), `_type`
(`gc::FormType`, u8), `_actionIndex` (u32), `_tier` (u16), `_icon1` and
`_icon2` in this order, the members of Layout 1 packed. The `Form_Table`
sheet of the version 1784 server datasheets has the columns `Index`, `Type`,
`ActionIndex`, `Tier`, `IconImageFile1` and `IconImageFile2`, 274 rows.

| Field        | Column           | Same value (client 1784) | Same value (client 3482) |
| ------------ | ---------------- | ------------------------ | ------------------------ |
| index        | `Index`          | 272 of 272               | 274 of 274               |
| type         | `Type`           | 272 of 272, blank as `1` | 274 of 274, blank as `1` |
| action_index | `ActionIndex`    | 272 of 272               | 274 of 274               |
| tier         | `Tier`           | 272 of 272               | 269 of 274               |
| icon_1       | `IconImageFile1` | 272 of 272               | 274 of 274               |
| icon_2       | `IconImageFile2` | 272 of 272               | 274 of 274               |

On client 3482 forms `265` to `269` hold tier `9` where the sheet has `4`.
The sheet's `#Grade` note column is not compiled.

`character_keys` has no sheet column. The client Lua (3482) looks forms up
by character: `panel_dialog_servant_fantasyskin_all_1.luac` asks
`formManager:getFormCountByCharacterKey(key)` and
`formManager:getFormByCharacterKey(key, 0)` for the horse in the fantasy
skin window, and the three keys the file lists (`31539`, `31558`, `31562`)
are all Mythical Arduanatt (LOC type 6).

## Notes

- The look change window (`panel_dialog_servantlookchange_all_2.luac`)
  reads forms per tier with `formManager:getFormTierSize(tier)` and
  `formManager:getFormTierStaticWrapper(tier, i)`, and compares
  `formInfo:getActionIndex()` with the horse's own action index. The horse
  upgrade window (`panel_window_servantupgrade_1.luac`) shows
  `ToClient_FormStaticStatusWrapper(characterKey):getIcon1()`.
- On client 3482 forms `260` (`31562`) and `275` (`31539`, `31558`) list
  characters; the other 295 rows have an empty list.
- Form `9` has empty icons on clients 1784 and 3482.

## Open Questions

### What Type 0 Changes

All 115 forms with `type` `0` (`eFormType_Horse`) use a `Horse_*.dds`
stable icon, but so do 119 of the 182 forms with `type` `1`, the value the
sheet's blank compiles to. No client Lua (3482) reads the type, so which
window or rule tells the two horse groups apart is open.
