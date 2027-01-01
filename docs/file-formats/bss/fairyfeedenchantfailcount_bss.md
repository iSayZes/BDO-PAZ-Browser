# `fairyfeedenchantfailcount.bss` Format

## Purpose

The equipment feeding table, compiled from the `FairyFeed_Table` developer
sheet. Each record holds the entries of one `fairy_feed_key`, one entry per
enhancement level of the fed equipment. Up to client 3212 an entry holds what
feeding that item gives. From client 3229 on it holds only the range of fail
stacks it applies in, and the gain per stack is in
[`enchantfailcountexpstaticstatus.bss`](enchantfailcountexpstaticstatus_bss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                   | Bytes | Records                        | Row bytes |
| ------ | -------------- | -------------------------------------- | ----- | ------------------------------ | --------- |
| 6      | 3229 and later | `fairyfeedenchantfailcount.bss`        | 147   | 7 Record, 9 Entry              | 11        |
| 5      | 3212           | `fairyfeedenchantfailcount.dbss`       | 737   | 31 Entry, 5 Record             | 23        |
| 5      | 3212           | `fairyfeedenchantfailcountoffset.dbss` | 313   | 31 Offset Row, 5 Offset Record | 9         |
| 4      | 1980 to 3203   | `fairyfeedenchantfailcount.dbss`       | 613   | 31 Entry, 5 Record             | 19        |
| 4      | 1980 to 3203   | `fairyfeedenchantfailcountoffset.dbss` | 313   | 31 Offset Row, 5 Offset Record | 9         |
| 3      | 1081 to 1280   | `fairyfeedenchantfailcount.bss`        | 448   | 28 Entry, 2 Record             | 15        |
| 3      | 1346 to 1969   | `fairyfeedenchantfailcount.dbss`       | 432   | 28 Entry, 2 Record             | 15        |
| 3      | 1346 to 1969   | `fairyfeedenchantfailcountoffset.dbss` | 268   | 28 Offset Row, 2 Offset Record | 9         |
| 2      | 1261 to 1341   | `fairyfeedenchantfailcount.dbss`       | 420   | 28 Entry                       | 15        |
| 2      | 1261 to 1341   | `fairyfeedenchantfailcountoffset.dbss` | 268   | 28 Offset Row, 2 Offset Record | 9         |
| 1      | 1036 to 1076   | `fairyfeedenchantfailcount.bss`        | 224   | 28 Entry, 2 Record             | 7         |

| Layout | File                                   | Known          | Unknown    |
| ------ | -------------------------------------- | -------------- | ---------- |
| 6      | `fairyfeedenchantfailcount.bss`        | 147 B (100.0%) | 0 B (0.0%) |
| 5      | `fairyfeedenchantfailcount.dbss`       | 737 B (100.0%) | 0 B (0.0%) |
| 5      | `fairyfeedenchantfailcountoffset.dbss` | 313 B (100.0%) | 0 B (0.0%) |
| 4      | `fairyfeedenchantfailcount.dbss`       | 613 B (100.0%) | 0 B (0.0%) |
| 4      | `fairyfeedenchantfailcountoffset.dbss` | 313 B (100.0%) | 0 B (0.0%) |
| 3      | `fairyfeedenchantfailcount.bss`        | 448 B (100.0%) | 0 B (0.0%) |
| 3      | `fairyfeedenchantfailcount.dbss`       | 432 B (100.0%) | 0 B (0.0%) |
| 3      | `fairyfeedenchantfailcountoffset.dbss` | 268 B (100.0%) | 0 B (0.0%) |
| 2      | `fairyfeedenchantfailcount.dbss`       | 420 B (100.0%) | 0 B (0.0%) |
| 2      | `fairyfeedenchantfailcountoffset.dbss` | 268 B (100.0%) | 0 B (0.0%) |
| 1      | `fairyfeedenchantfailcount.bss`        | 224 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 6 | `9ccb83b3a17f`  |
| 3561   | Layout 6 | `9ccb83b3a17f`  |
| 3537   | Layout 6 | `9ccb83b3a17f`  |
| 3483   | Layout 6 | `9ccb83b3a17f`  |
| 3482   | Layout 6 | `9ccb83b3a17f`  |
| 3474   | Layout 6 | `9ccb83b3a17f`  |
| 3473   | Layout 6 | `9ccb83b3a17f`  |
| 3464   | Layout 6 | `9ccb83b3a17f`  |
| 3458   | Layout 6 | `9ccb83b3a17f`  |
| 3454   | Layout 6 | `9ccb83b3a17f`  |
| 3444   | Layout 6 | `9ccb83b3a17f`  |
| 3435   | Layout 6 | `9ccb83b3a17f`  |
| 3426   | Layout 6 | `9ccb83b3a17f`  |
| 3418   | Layout 6 | `9ccb83b3a17f`  |
| 3412   | Layout 6 | `9ccb83b3a17f`  |
| 3402   | Layout 6 | `9ccb83b3a17f`  |
| 3396   | Layout 6 | `9ccb83b3a17f`  |
| 3387   | Layout 6 | `9ccb83b3a17f`  |
| 3381   | Layout 6 | `9ccb83b3a17f`  |
| 3373   | Layout 6 | `9ccb83b3a17f`  |
| 3364   | Layout 6 | `9ccb83b3a17f`  |
| 3356   | Layout 6 | `9ccb83b3a17f`  |
| 3349   | Layout 6 | `9ccb83b3a17f`  |
| 3342   | Layout 6 | `9ccb83b3a17f`  |
| 3335   | Layout 6 | `9ccb83b3a17f`  |
| 3326   | Layout 6 | `9ccb83b3a17f`  |
| 3321   | Layout 6 | `9ccb83b3a17f`  |
| 3314   | Layout 6 | `9ccb83b3a17f`  |
| 3303   | Layout 6 | `9ccb83b3a17f`  |
| 3302   | Layout 6 | `9ccb83b3a17f`  |
| 3293   | Layout 6 | `9ccb83b3a17f`  |
| 3283   | Layout 6 | `9ccb83b3a17f`  |
| 3275   | Layout 6 | `9ccb83b3a17f`  |
| 3267   | Layout 6 | `9ccb83b3a17f`  |
| 3258   | Layout 6 | `9ccb83b3a17f`  |
| 3251   | Layout 6 | `9ccb83b3a17f`  |
| 3242   | Layout 6 | `9ccb83b3a17f`  |
| 3235   | Layout 6 | `9ccb83b3a17f`  |
| 3229   | Layout 6 | `9ccb83b3a17f`  |
| 3212   | Layout 5 | `9ccb83b3a17f`  |
| 3203   | Layout 4 | `9ccb83b3a17f`  |
| 3193   | Layout 4 | `9ccb83b3a17f`  |
| 3186   | Layout 4 | `9ccb83b3a17f`  |
| 3177   | Layout 4 | `9ccb83b3a17f`  |
| 3169   | Layout 4 | `9ccb83b3a17f`  |
| 3158   | Layout 4 | `9ccb83b3a17f`  |
| 3151   | Layout 4 | `9ccb83b3a17f`  |
| 3144   | Layout 4 | `9ccb83b3a17f`  |
| 3133   | Layout 4 | `9ccb83b3a17f`  |
| 3125   | Layout 4 | `9ccb83b3a17f`  |
| 3118   | Layout 4 | `9ccb83b3a17f`  |
| 3111   | Layout 4 | `9ccb83b3a17f`  |
| 3103   | Layout 4 | `9ccb83b3a17f`  |
| 3095   | Layout 4 | `9ccb83b3a17f`  |
| 3086   | Layout 4 | `9ccb83b3a17f`  |
| 3072   | Layout 4 | `9ccb83b3a17f`  |
| 3062   | Layout 4 | `9ccb83b3a17f`  |
| 3052   | Layout 4 | `9ccb83b3a17f`  |
| 3045   | Layout 4 | `9ccb83b3a17f`  |
| 3037   | Layout 4 | `9ccb83b3a17f`  |
| 3030   | Layout 4 | `9ccb83b3a17f`  |
| 3021   | Layout 4 | `9ccb83b3a17f`  |
| 3012   | Layout 4 | `9ccb83b3a17f`  |
| 3002   | Layout 4 | `9ccb83b3a17f`  |
| 2995   | Layout 4 | `9ccb83b3a17f`  |
| 2987   | Layout 4 | `9ccb83b3a17f`  |
| 2978   | Layout 4 | `9ccb83b3a17f`  |
| 2970   | Layout 4 | `9ccb83b3a17f`  |
| 2959   | Layout 4 | `9ccb83b3a17f`  |
| 2951   | Layout 4 | `9ccb83b3a17f`  |
| 2942   | Layout 4 | `9ccb83b3a17f`  |
| 2935   | Layout 4 | `9ccb83b3a17f`  |
| 2932   | Layout 4 | `9ccb83b3a17f`  |
| 2923   | Layout 4 | `9ccb83b3a17f`  |
| 2919   | Layout 4 | `9ccb83b3a17f`  |
| 2907   | Layout 4 | `9ccb83b3a17f`  |
| 2900   | Layout 4 | `9ccb83b3a17f`  |
| 2891   | Layout 4 | `9ccb83b3a17f`  |
| 2882   | Layout 4 | `9ccb83b3a17f`  |
| 2872   | Layout 4 | `9ccb83b3a17f`  |
| 2863   | Layout 4 | `9ccb83b3a17f`  |
| 2855   | Layout 4 | `9ccb83b3a17f`  |
| 2849   | Layout 4 | `9ccb83b3a17f`  |
| 2844   | Layout 4 | `9ccb83b3a17f`  |
| 2834   | Layout 4 | `9ccb83b3a17f`  |
| 2825   | Layout 4 | `9ccb83b3a17f`  |
| 2819   | Layout 4 | `9ccb83b3a17f`  |
| 2811   | Layout 4 | `9ccb83b3a17f`  |
| 2803   | Layout 4 | `9ccb83b3a17f`  |
| 2794   | Layout 4 | `9ccb83b3a17f`  |
| 2783   | Layout 4 | `9ccb83b3a17f`  |
| 2774   | Layout 4 | `9ccb83b3a17f`  |
| 2765   | Layout 4 | `9ccb83b3a17f`  |
| 2756   | Layout 4 | `9ccb83b3a17f`  |
| 2750   | Layout 4 | `9ccb83b3a17f`  |
| 2743   | Layout 4 | `9ccb83b3a17f`  |
| 2736   | Layout 4 | `9ccb83b3a17f`  |
| 2726   | Layout 4 | `9ccb83b3a17f`  |
| 2717   | Layout 4 | `9ccb83b3a17f`  |
| 2709   | Layout 4 | `9ccb83b3a17f`  |
| 2703   | Layout 4 | `9ccb83b3a17f`  |
| 2695   | Layout 4 | `9ccb83b3a17f`  |
| 2684   | Layout 4 | `9ccb83b3a17f`  |
| 2672   | Layout 4 | `9ccb83b3a17f`  |
| 2665   | Layout 4 | `9ccb83b3a17f`  |
| 2657   | Layout 4 | `9ccb83b3a17f`  |
| 2649   | Layout 4 | `9ccb83b3a17f`  |
| 2644   | Layout 4 | `9ccb83b3a17f`  |
| 2637   | Layout 4 | `9ccb83b3a17f`  |
| 2629   | Layout 4 | `9ccb83b3a17f`  |
| 2619   | Layout 4 | `9ccb83b3a17f`  |
| 2612   | Layout 4 | `9ccb83b3a17f`  |
| 2606   | Layout 4 | `9ccb83b3a17f`  |
| 2602   | Layout 4 | `9ccb83b3a17f`  |
| 2601   | Layout 4 | `9ccb83b3a17f`  |
| 2592   | Layout 4 | `9ccb83b3a17f`  |
| 2583   | Layout 4 | `9ccb83b3a17f`  |
| 2575   | Layout 4 | `9ccb83b3a17f`  |
| 2567   | Layout 4 | `9ccb83b3a17f`  |
| 2560   | Layout 4 | `9ccb83b3a17f`  |
| 2553   | Layout 4 | `9ccb83b3a17f`  |
| 2545   | Layout 4 | `9ccb83b3a17f`  |
| 2538   | Layout 4 | `9ccb83b3a17f`  |
| 2529   | Layout 4 | `9ccb83b3a17f`  |
| 2519   | Layout 4 | `9ccb83b3a17f`  |
| 2513   | Layout 4 | `9ccb83b3a17f`  |
| 2510   | Layout 4 | `9ccb83b3a17f`  |
| 2507   | Layout 4 | `9ccb83b3a17f`  |
| 2503   | Layout 4 | `9ccb83b3a17f`  |
| 2498   | Layout 4 | `9ccb83b3a17f`  |
| 2492   | Layout 4 | `9ccb83b3a17f`  |
| 2487   | Layout 4 | `9ccb83b3a17f`  |
| 2480   | Layout 4 | `9ccb83b3a17f`  |
| 2474   | Layout 4 | `9ccb83b3a17f`  |
| 2468   | Layout 4 | `9ccb83b3a17f`  |
| 2460   | Layout 4 | `9ccb83b3a17f`  |
| 2453   | Layout 4 | `9ccb83b3a17f`  |
| 2444   | Layout 4 | `9ccb83b3a17f`  |
| 2438   | Layout 4 | `9ccb83b3a17f`  |
| 2434   | Layout 4 | `9ccb83b3a17f`  |
| 2429   | Layout 4 | `9ccb83b3a17f`  |
| 2421   | Layout 4 | `9ccb83b3a17f`  |
| 2414   | Layout 4 | `9ccb83b3a17f`  |
| 2407   | Layout 4 | `9ccb83b3a17f`  |
| 2401   | Layout 4 | `9ccb83b3a17f`  |
| 2397   | Layout 4 | `9ccb83b3a17f`  |
| 2393   | Layout 4 | `9ccb83b3a17f`  |
| 2384   | Layout 4 | `9ccb83b3a17f`  |
| 2378   | Layout 4 | `9ccb83b3a17f`  |
| 2372   | Layout 4 | `9ccb83b3a17f`  |
| 2358   | Layout 4 | `9ccb83b3a17f`  |
| 2352   | Layout 4 | `9ccb83b3a17f`  |
| 2347   | Layout 4 | `9ccb83b3a17f`  |
| 2343   | Layout 4 | `9ccb83b3a17f`  |
| 2335   | Layout 4 | `9ccb83b3a17f`  |
| 2327   | Layout 4 | `9ccb83b3a17f`  |
| 2324   | Layout 4 | `9ccb83b3a17f`  |
| 2319   | Layout 4 | `9ccb83b3a17f`  |
| 2313   | Layout 4 | `9ccb83b3a17f`  |
| 2308   | Layout 4 | `9ccb83b3a17f`  |
| 2302   | Layout 4 | `9ccb83b3a17f`  |
| 2295   | Layout 4 | `9ccb83b3a17f`  |
| 2290   | Layout 4 | `9ccb83b3a17f`  |
| 2284   | Layout 4 | `9ccb83b3a17f`  |
| 2276   | Layout 4 | `9ccb83b3a17f`  |
| 2269   | Layout 4 | `9ccb83b3a17f`  |
| 2259   | Layout 4 | `9ccb83b3a17f`  |
| 2250   | Layout 4 | `9ccb83b3a17f`  |
| 2243   | Layout 4 | `9ccb83b3a17f`  |
| 2235   | Layout 4 | `9ccb83b3a17f`  |
| 2229   | Layout 4 | `9ccb83b3a17f`  |
| 2224   | Layout 4 | `9ccb83b3a17f`  |
| 2218   | Layout 4 | `9ccb83b3a17f`  |
| 2215   | Layout 4 | `9ccb83b3a17f`  |
| 2207   | Layout 4 | `9ccb83b3a17f`  |
| 2203   | Layout 4 | `9ccb83b3a17f`  |
| 2196   | Layout 4 | `9ccb83b3a17f`  |
| 2192   | Layout 4 | `9ccb83b3a17f`  |
| 2189   | Layout 4 | `9ccb83b3a17f`  |
| 2183   | Layout 4 | `9ccb83b3a17f`  |
| 2179   | Layout 4 | `9ccb83b3a17f`  |
| 2171   | Layout 4 | `9ccb83b3a17f`  |
| 2163   | Layout 4 | `9ccb83b3a17f`  |
| 2156   | Layout 4 | `9ccb83b3a17f`  |
| 2151   | Layout 4 | `9ccb83b3a17f`  |
| 2147   | Layout 4 | `9ccb83b3a17f`  |
| 2142   | Layout 4 | `9ccb83b3a17f`  |
| 2138   | Layout 4 | `9ccb83b3a17f`  |
| 2134   | Layout 4 | `9ccb83b3a17f`  |
| 2130   | Layout 4 | `9ccb83b3a17f`  |
| 2122   | Layout 4 | `9ccb83b3a17f`  |
| 2107   | Layout 4 | `9ccb83b3a17f`  |
| 2098   | Layout 4 | `9ccb83b3a17f`  |
| 2089   | Layout 4 | `9ccb83b3a17f`  |
| 2081   | Layout 4 | `9ccb83b3a17f`  |
| 2073   | Layout 4 | `9ccb83b3a17f`  |
| 2067   | Layout 4 | `9ccb83b3a17f`  |
| 2063   | Layout 4 | `9ccb83b3a17f`  |
| 2059   | Layout 4 | `9ccb83b3a17f`  |
| 2052   | Layout 4 | `9ccb83b3a17f`  |
| 2044   | Layout 4 | `9ccb83b3a17f`  |
| 2039   | Layout 4 | `9ccb83b3a17f`  |
| 2032   | Layout 4 | `9ccb83b3a17f`  |
| 2025   | Layout 4 | `9ccb83b3a17f`  |
| 2011   | Layout 4 | `9ccb83b3a17f`  |
| 2005   | Layout 4 | `9ccb83b3a17f`  |
| 2000   | Layout 4 | `9ccb83b3a17f`  |
| 1996   | Layout 4 | `9ccb83b3a17f`  |
| 1991   | Layout 4 | `9ccb83b3a17f`  |
| 1985   | Layout 4 | `9ccb83b3a17f`  |
| 1980   | Layout 4 | `9ccb83b3a17f`  |
| 1969   | Layout 3 | `9ccb83b3a17f`  |
| 1964   | Layout 3 | `9ccb83b3a17f`  |
| 1958   | Layout 3 | `9ccb83b3a17f`  |
| 1950   | Layout 3 | `9ccb83b3a17f`  |
| 1945   | Layout 3 | `9ccb83b3a17f`  |
| 1937   | Layout 3 | `9ccb83b3a17f`  |
| 1933   | Layout 3 | `9ccb83b3a17f`  |
| 1927   | Layout 3 | `9ccb83b3a17f`  |
| 1921   | Layout 3 | `9ccb83b3a17f`  |
| 1914   | Layout 3 | `9ccb83b3a17f`  |
| 1908   | Layout 3 | `9ccb83b3a17f`  |
| 1897   | Layout 3 | `9ccb83b3a17f`  |
| 1892   | Layout 3 | `9ccb83b3a17f`  |
| 1886   | Layout 3 | `9ccb83b3a17f`  |
| 1881   | Layout 3 | `9ccb83b3a17f`  |
| 1871   | Layout 3 | `9ccb83b3a17f`  |
| 1866   | Layout 3 | `9ccb83b3a17f`  |
| 1862   | Layout 3 | `9ccb83b3a17f`  |
| 1854   | Layout 3 | `9ccb83b3a17f`  |
| 1846   | Layout 3 | `9ccb83b3a17f`  |
| 1838   | Layout 3 | `9ccb83b3a17f`  |
| 1832   | Layout 3 | `9ccb83b3a17f`  |
| 1826   | Layout 3 | `9ccb83b3a17f`  |
| 1822   | Layout 3 | `9ccb83b3a17f`  |
| 1818   | Layout 3 | `9ccb83b3a17f`  |
| 1804   | Layout 3 | `9ccb83b3a17f`  |
| 1794   | Layout 3 | `9ccb83b3a17f`  |
| 1790   | Layout 3 | `9ccb83b3a17f`  |
| 1784   | Layout 3 | `9ccb83b3a17f`  |
| 1774   | Layout 3 | `9ccb83b3a17f`  |
| 1771   | Layout 3 | `9ccb83b3a17f`  |
| 1762   | Layout 3 | `9ccb83b3a17f`  |
| 1759   | Layout 3 | `9ccb83b3a17f`  |
| 1754   | Layout 3 | `9ccb83b3a17f`  |
| 1749   | Layout 3 | `9ccb83b3a17f`  |
| 1743   | Layout 3 | `9ccb83b3a17f`  |
| 1737   | Layout 3 | `9ccb83b3a17f`  |
| 1731   | Layout 3 | `9ccb83b3a17f`  |
| 1725   | Layout 3 | `9ccb83b3a17f`  |
| 1717   | Layout 3 | `9ccb83b3a17f`  |
| 1710   | Layout 3 | `9ccb83b3a17f`  |
| 1704   | Layout 3 | `9ccb83b3a17f`  |
| 1698   | Layout 3 | `9ccb83b3a17f`  |
| 1690   | Layout 3 | `9ccb83b3a17f`  |
| 1685   | Layout 3 | `9ccb83b3a17f`  |
| 1680   | Layout 3 | `9ccb83b3a17f`  |
| 1674   | Layout 3 | `9ccb83b3a17f`  |
| 1668   | Layout 3 | `9ccb83b3a17f`  |
| 1659   | Layout 3 | `9ccb83b3a17f`  |
| 1649   | Layout 3 | `9ccb83b3a17f`  |
| 1642   | Layout 3 | `9ccb83b3a17f`  |
| 1636   | Layout 3 | `9ccb83b3a17f`  |
| 1628   | Layout 3 | `9ccb83b3a17f`  |
| 1622   | Layout 3 | `9ccb83b3a17f`  |
| 1614   | Layout 3 | `9ccb83b3a17f`  |
| 1608   | Layout 3 | `9ccb83b3a17f`  |
| 1602   | Layout 3 | `9ccb83b3a17f`  |
| 1598   | Layout 3 | `9ccb83b3a17f`  |
| 1594   | Layout 3 | `9ccb83b3a17f`  |
| 1590   | Layout 3 | `9ccb83b3a17f`  |
| 1587   | Layout 3 | `9ccb83b3a17f`  |
| 1584   | Layout 3 | `9ccb83b3a17f`  |
| 1579   | Layout 3 | `9ccb83b3a17f`  |
| 1572   | Layout 3 | `9ccb83b3a17f`  |
| 1565   | Layout 3 | `9ccb83b3a17f`  |
| 1559   | Layout 3 | `9ccb83b3a17f`  |
| 1554   | Layout 3 | `9ccb83b3a17f`  |
| 1547   | Layout 3 | `9ccb83b3a17f`  |
| 1537   | Layout 3 | `9ccb83b3a17f`  |
| 1529   | Layout 3 | `9ccb83b3a17f`  |
| 1524   | Layout 3 | `9ccb83b3a17f`  |
| 1519   | Layout 3 | `9ccb83b3a17f`  |
| 1509   | Layout 3 | `9ccb83b3a17f`  |
| 1506   | Layout 3 | `9ccb83b3a17f`  |
| 1504   | Layout 3 | `9ccb83b3a17f`  |
| 1500   | Layout 3 | `9ccb83b3a17f`  |
| 1493   | Layout 3 | `9ccb83b3a17f`  |
| 1489   | Layout 3 | `9ccb83b3a17f`  |
| 1485   | Layout 3 | `9ccb83b3a17f`  |
| 1481   | Layout 3 | `9ccb83b3a17f`  |
| 1474   | Layout 3 | `9ccb83b3a17f`  |
| 1466   | Layout 3 | `9ccb83b3a17f`  |
| 1462   | Layout 3 | `9ccb83b3a17f`  |
| 1459   | Layout 3 | `9ccb83b3a17f`  |
| 1453   | Layout 3 | `9ccb83b3a17f`  |
| 1450   | Layout 3 | `9ccb83b3a17f`  |
| 1445   | Layout 3 | `9ccb83b3a17f`  |
| 1439   | Layout 3 | `9ccb83b3a17f`  |
| 1433   | Layout 3 | `9ccb83b3a17f`  |
| 1430   | Layout 3 | `9ccb83b3a17f`  |
| 1426   | Layout 3 | `9ccb83b3a17f`  |
| 1421   | Layout 3 | `9ccb83b3a17f`  |
| 1417   | Layout 3 | `9ccb83b3a17f`  |
| 1416   | Layout 3 | `9ccb83b3a17f`  |
| 1409   | Layout 3 | `9ccb83b3a17f`  |
| 1405   | Layout 3 | `9ccb83b3a17f`  |
| 1401   | Layout 3 | `9ccb83b3a17f`  |
| 1396   | Layout 3 | `9ccb83b3a17f`  |
| 1391   | Layout 3 | `9ccb83b3a17f`  |
| 1390   | Layout 3 | `9ccb83b3a17f`  |
| 1386   | Layout 3 | `9ccb83b3a17f`  |
| 1381   | Layout 3 | `9ccb83b3a17f`  |
| 1379   | Layout 3 | `9ccb83b3a17f`  |
| 1372   | Layout 3 | `9ccb83b3a17f`  |
| 1366   | Layout 3 | `9ccb83b3a17f`  |
| 1364   | Layout 3 | `9ccb83b3a17f`  |
| 1363   | Layout 3 | `9ccb83b3a17f`  |
| 1360   | Layout 3 | `9ccb83b3a17f`  |
| 1358   | Layout 3 | `9ccb83b3a17f`  |
| 1355   | Layout 3 | `9ccb83b3a17f`  |
| 1351   | Layout 3 | `9ccb83b3a17f`  |
| 1348   | Layout 3 | `9ccb83b3a17f`  |
| 1346   | Layout 3 | `9ccb83b3a17f`  |
| 1341   | Layout 2 | `9ccb83b3a17f`  |
| 1340   | Layout 2 | `9ccb83b3a17f`  |
| 1338   | Layout 2 | `9ccb83b3a17f`  |
| 1335   | Layout 2 | `9ccb83b3a17f`  |
| 1333   | Layout 2 | `9ccb83b3a17f`  |
| 1329   | Layout 2 | `9ccb83b3a17f`  |
| 1327   | Layout 2 | `9ccb83b3a17f`  |
| 1324   | Layout 2 | `9ccb83b3a17f`  |
| 1321   | Layout 2 | `9ccb83b3a17f`  |
| 1319   | Layout 2 | `9ccb83b3a17f`  |
| 1318   | Layout 2 | `9ccb83b3a17f`  |
| 1316   | Layout 2 | `9ccb83b3a17f`  |
| 1313   | Layout 2 | `9ccb83b3a17f`  |
| 1311   | Layout 2 | `9ccb83b3a17f`  |
| 1309   | Layout 2 | `9ccb83b3a17f`  |
| 1304   | Layout 2 | `9ccb83b3a17f`  |
| 1292   | Layout 2 | `9ccb83b3a17f`  |
| 1286   | Layout 2 | `9ccb83b3a17f`  |
| 1280   | Layout 3 | `9ccb83b3a17f`  |
| 1276   | Layout 3 | `9ccb83b3a17f`  |
| 1267   | Layout 2 | `9ccb83b3a17f`  |
| 1261   | Layout 2 | `9ccb83b3a17f`  |
| 1256   | Layout 3 | `9ccb83b3a17f`  |
| 1250   | Layout 3 | `9ccb83b3a17f`  |
| 1246   | Layout 3 | `9ccb83b3a17f`  |
| 1239   | Layout 3 | `9ccb83b3a17f`  |
| 1230   | Layout 3 | `9ccb83b3a17f`  |
| 1226   | Layout 3 | `9ccb83b3a17f`  |
| 1220   | Layout 3 | `9ccb83b3a17f`  |
| 1217   | Layout 3 | `9ccb83b3a17f`  |
| 1211   | Layout 3 | `9ccb83b3a17f`  |
| 1210   | Layout 3 | `9ccb83b3a17f`  |
| 1208   | Layout 3 | `9ccb83b3a17f`  |
| 1203   | Layout 3 | `9ccb83b3a17f`  |
| 1197   | Layout 3 | `9ccb83b3a17f`  |
| 1194   | Layout 3 | `9ccb83b3a17f`  |
| 1192   | Layout 3 | `9ccb83b3a17f`  |
| 1187   | Layout 3 | `9ccb83b3a17f`  |
| 1183   | Layout 3 | `9ccb83b3a17f`  |
| 1177   | Layout 3 | `9ccb83b3a17f`  |
| 1173   | Layout 3 | `9ccb83b3a17f`  |
| 1167   | Layout 3 | `9ccb83b3a17f`  |
| 1164   | Layout 3 | `9ccb83b3a17f`  |
| 1156   | Layout 3 | `9ccb83b3a17f`  |
| 1149   | Layout 3 | `9ccb83b3a17f`  |
| 1144   | Layout 3 | `9ccb83b3a17f`  |
| 1137   | Layout 3 | `9ccb83b3a17f`  |
| 1132   | Layout 3 | `9ccb83b3a17f`  |
| 1127   | Layout 3 | `9ccb83b3a17f`  |
| 1122   | Layout 3 | `9ccb83b3a17f`  |
| 1118   | Layout 3 | `9ccb83b3a17f`  |
| 1114   | Layout 3 | `9ccb83b3a17f`  |
| 1109   | Layout 3 | `9ccb83b3a17f`  |
| 1102   | Layout 3 | `9ccb83b3a17f`  |
| 1096   | Layout 3 | `9ccb83b3a17f`  |
| 1088   | Layout 3 | `9ccb83b3a17f`  |
| 1081   | Layout 3 | `9ccb83b3a17f`  |
| 1076   | Layout 1 | `9ccb83b3a17f`  |
| 1069   | Layout 1 | `9ccb83b3a17f`  |
| 1064   | Layout 1 | `9ccb83b3a17f`  |
| 1058   | Layout 1 | `9ccb83b3a17f`  |
| 1051   | Layout 1 | `9ccb83b3a17f`  |
| 1044   | Layout 1 | `9ccb83b3a17f`  |
| 1036   | Layout 1 | `9ccb83b3a17f`  |
| 1026   | No file  | `9ccb83b3a17f`  |
| 1016   | No file  | `9ccb83b3a17f`  |
| 1009   | No file  | `9ccb83b3a17f`  |
| 1005   | No file  | `9ccb83b3a17f`  |
| 1000   | No file  | `9ccb83b3a17f`  |
| 998    | No file  | `9ccb83b3a17f`  |
| 990    | No file  | `9ccb83b3a17f`  |
| 979    | No file  | `9ccb83b3a17f`  |
| 972    | No file  | `9ccb83b3a17f`  |
| 963    | No file  | `9ccb83b3a17f`  |
| 955    | No file  | `9ccb83b3a17f`  |
| 946    | No file  | `9ccb83b3a17f`  |
| 938    | No file  | `9ccb83b3a17f`  |
| 927    | No file  | `9ccb83b3a17f`  |
| 911    | No file  | `9ccb83b3a17f`  |
| 904    | No file  | `9ccb83b3a17f`  |
| 899    | No file  | `9ccb83b3a17f`  |
| 894    | No file  | `9ccb83b3a17f`  |
| 885    | No file  | `9ccb83b3a17f`  |
| 879    | No file  | `9ccb83b3a17f`  |
| 872    | No file  | `9ccb83b3a17f`  |
| 864    | No file  | `9ccb83b3a17f`  |
| 855    | No file  | `9ccb83b3a17f`  |
| 853    | No file  | `9ccb83b3a17f`  |
| 845    | No file  | `9ccb83b3a17f`  |
| 837    | No file  | `9ccb83b3a17f`  |
| 829    | No file  | `9ccb83b3a17f`  |
| 822    | No file  | `9ccb83b3a17f`  |
| 814    | No file  | `9ccb83b3a17f`  |
| 805    | No file  | `9ccb83b3a17f`  |
| 794    | No file  | `9ccb83b3a17f`  |
| 787    | No file  | `9ccb83b3a17f`  |
| 780    | No file  | `9ccb83b3a17f`  |
| 771    | No file  | `9ccb83b3a17f`  |
| 760    | No file  | `9ccb83b3a17f`  |
| 748    | No file  | `9ccb83b3a17f`  |
| 741    | No file  | `9ccb83b3a17f`  |
| 736    | No file  | `9ccb83b3a17f`  |
| 731    | No file  | `9ccb83b3a17f`  |
| 723    | No file  | `9ccb83b3a17f`  |
| 711    | No file  | `9ccb83b3a17f`  |
| 707    | No file  | `9ccb83b3a17f`  |
| 697    | No file  | `9ccb83b3a17f`  |
| 689    | No file  | `9ccb83b3a17f`  |
| 683    | No file  | `9ccb83b3a17f`  |
| 678    | No file  | `9ccb83b3a17f`  |
| 670    | No file  | `9ccb83b3a17f`  |
| 661    | No file  | `9ccb83b3a17f`  |
| 656    | No file  | `9ccb83b3a17f`  |
| 652    | No file  | `9ccb83b3a17f`  |
| 643    | No file  | `9ccb83b3a17f`  |
| 637    | No file  | `9ccb83b3a17f`  |
| 630    | No file  | `9ccb83b3a17f`  |
| 627    | No file  | `9ccb83b3a17f`  |
| 621    | No file  | `9ccb83b3a17f`  |
| 617    | No file  | `9ccb83b3a17f`  |
| 615    | No file  | `9ccb83b3a17f`  |
| 606    | No file  | `9ccb83b3a17f`  |
| 599    | No file  | `9ccb83b3a17f`  |
| 592    | No file  | `9ccb83b3a17f`  |
| 586    | No file  | `9ccb83b3a17f`  |
| 577    | No file  | `9ccb83b3a17f`  |
| 569    | No file  | `9ccb83b3a17f`  |
| 561    | No file  | `9ccb83b3a17f`  |
| 554    | No file  | `9ccb83b3a17f`  |
| 542    | No file  | `9ccb83b3a17f`  |
| 532    | No file  | `9ccb83b3a17f`  |
| 531    | No file  | `9ccb83b3a17f`  |
| 526    | No file  | `9ccb83b3a17f`  |
| 521    | No file  | `9ccb83b3a17f`  |
| 517    | No file  | `9ccb83b3a17f`  |
| 510    | No file  | `9ccb83b3a17f`  |
| 508    | No file  | `9ccb83b3a17f`  |
| 504    | No file  | `9ccb83b3a17f`  |
| 497    | No file  | `9ccb83b3a17f`  |
| 491    | No file  | `9ccb83b3a17f`  |
| 485    | No file  | `9ccb83b3a17f`  |
| 478    | No file  | `9ccb83b3a17f`  |
| 472    | No file  | `9ccb83b3a17f`  |
| 466    | No file  | `9ccb83b3a17f`  |
| 457    | No file  | `9ccb83b3a17f`  |
| 452    | No file  | `9ccb83b3a17f`  |
| 449    | No file  | `9ccb83b3a17f`  |
| 435    | No file  | `9ccb83b3a17f`  |

<!-- versions:end -->

## Companion Files

None on client 3229 and later. The `.dbss` form of clients 1261 to 3212 comes
with the index `fairyfeedenchantfailcountoffset.dbss` (Layout 5), which is not
needed to read it.

All multi-byte values are little-endian.

## Layout 6

### File Layout

| Offset              | Type          | Field          | Notes                                       |
| ------------------- | ------------- | -------------- | ------------------------------------------- |
| `+0x00`             | char[4]       | magic          | `PABR` (ASCII)                              |
| `+0x04`             | u32           | count          | Number of records, 7 on client 3474         |
| `+0x08`             | Record[count] | records        | One per feed key                            |
| `records+0x00`      | String Table  | string_table   | The PABR string table, here with no strings |
| `string_table+0x00` | u32           | end_of_records | File offset of `string_table`               |
| `string_table+0x04` | u32           | zero           | Always `0`                                  |

### Record (variable: 4 bytes + entries)

| Offset  | Type               | Field       | Notes                                                   |
| ------- | ------------------ | ----------- | ------------------------------------------------------- |
| `+0x00` | u32                | entry_count | 2 under keys 1 and 2, 1 under keys 3 to 7 (client 3474) |
| `+0x04` | Entry[entry_count] | entries     | See Entry                                               |

### Entry (11 bytes)

| Offset  | Type | Field          | Notes                                                                                     |
| ------- | ---- | -------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u16  | fairy_feed_key | `FairyFeedKey`, the same for every entry of a record                                      |
| `+0x02` | u8   | enchant_level  | `EnchantValue`, enhancement level of the fed item (19 TET, 20 PEN). `0` under keys 3 to 7 |
| `+0x03` | u32  | start_stack    | First fail stack the entry applies at, see Stack Range                                    |
| `+0x07` | u32  | end_stack      | One past the last fail stack, see Stack Range                                             |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 5

The table is a `.dbss` with no magic and an offset file. The entry has every
field.

### `fairyfeedenchantfailcount.dbss`

| Offset  | Type          | Field   | Notes             |
| ------- | ------------- | ------- | ----------------- |
| `+0x00` | u32           | count   | Number of records |
| `+0x04` | Record[count] | records | One per feed key  |

### Entry (23 bytes)

| Offset  | Type | Field          | Notes                                                    |
| ------- | ---- | -------------- | -------------------------------------------------------- |
| `+0x00` | u16  | fairy_feed_key |                                                          |
| `+0x02` | u8   | enchant_level  |                                                          |
| `+0x03` | u32  | feed_value     | `FeedValue`: the fail stacks an item of that level gives |
| `+0x07` | i64  | equip_exp      | `EquipExp`                                               |
| `+0x0F` | u32  | start_stack    | First fail stack the entry applies at, see Stack Range   |
| `+0x13` | u32  | end_stack      | One past the last fail stack, see Stack Range            |

### `fairyfeedenchantfailcountoffset.dbss`

| Offset  | Type                     | Field     | Notes               |
| ------- | ------------------------ | --------- | ------------------- |
| `+0x00` | u32                      | key_count | Number of feed keys |
| `+0x04` | Offset Record[key_count] | records   | See Offset Record   |

### Offset Record (variable: 6 bytes + rows)

| Offset  | Type                  | Field          | Notes                        |
| ------- | --------------------- | -------------- | ---------------------------- |
| `+0x00` | u16                   | fairy_feed_key |                              |
| `+0x02` | u32                   | row_count      | Number of entries of the key |
| `+0x06` | Offset Row[row_count] | rows           | See Offset Row               |

### Offset Row (9 bytes)

| Offset  | Type | Field         | Notes                  |
| ------- | ---- | ------------- | ---------------------- |
| `+0x00` | u8   | enchant_level |                        |
| `+0x01` | u32  | offset        | Where the entry starts |
| `+0x05` | u32  | size          | Size of the entry      |

## Layout 4

The entry ends at `start_stack`.

### Entry (19 bytes)

| Offset  | Type | Field          | Notes                                                    |
| ------- | ---- | -------------- | -------------------------------------------------------- |
| `+0x00` | u16  | fairy_feed_key |                                                          |
| `+0x02` | u8   | enchant_level  |                                                          |
| `+0x03` | u32  | feed_value     | `FeedValue`: the fail stacks an item of that level gives |
| `+0x07` | i64  | equip_exp      | `EquipExp`                                               |
| `+0x0F` | u32  | start_stack    | First fail stack the entry applies at, see Stack Range   |

## Layout 3

The entry ends at `equip_exp`. Clients 1081 to 1256, 1276 and 1280 have it in
the `.bss`, clients 1346 to 1969 in the `.dbss`.

### Entry (15 bytes)

| Offset  | Type | Field          | Notes                                                    |
| ------- | ---- | -------------- | -------------------------------------------------------- |
| `+0x00` | u16  | fairy_feed_key |                                                          |
| `+0x02` | u8   | enchant_level  |                                                          |
| `+0x03` | u32  | feed_value     | `FeedValue`: the fail stacks an item of that level gives |
| `+0x07` | i64  | equip_exp      | `EquipExp`                                               |

## Layout 2

The `.dbss` has no counts: the entries fill the file. The offset file is the
one of the newer layouts.

### `fairyfeedenchantfailcount.dbss`

| Offset  | Type         | Field   | Notes     |
| ------- | ------------ | ------- | --------- |
| `+0x00` | Entry[..end] | entries | See Entry |

## Layout 1

The entry of the `.bss` ends at `feed_value`.

### Entry (7 bytes)

| Offset  | Type | Field          | Notes                                                    |
| ------- | ---- | -------------- | -------------------------------------------------------- |
| `+0x00` | u16  | fairy_feed_key |                                                          |
| `+0x02` | u8   | enchant_level  |                                                          |
| `+0x03` | u32  | feed_value     | `FeedValue`: the fail stacks an item of that level gives |

## Decoded Table

All entries on client 3474:

| fairy_feed_key | enchant_level | start_stack | end_stack |
| -------------- | ------------- | ----------- | --------- |
| 1              | 19 (TET)      | 0           | 200       |
| 1              | 20 (PEN)      | 0           | 300       |
| 2              | 19 (TET)      | 0           | 200       |
| 2              | 20 (PEN)      | 0           | 300       |
| 3              | 0             | 100         | 300       |
| 4              | 0             | 100         | 300       |
| 5              | 0             | 100         | 300       |
| 6              | 0             | 100         | 300       |
| 7              | 0             | 300         | 350       |

Client 3212, the last one with the item values, has 31 entries. Key 1 covers
levels 8 to 20 and key 2 levels 6 to 20:

| fairy_feed_key | enchant_level | feed_value | equip_exp | start_stack | end_stack |
| -------------- | ------------- | ---------- | --------- | ----------- | --------- |
| 1              | 8             | 4          | 330       | 0           | 300       |
| 1              | 19 (TET)      | 53         | 575,250   | 0           | 300       |
| 1              | 20 (PEN)      | 75         | 1,830,510 | 0           | 300       |
| 2              | 6             | 3          | 200       | 0           | 300       |
| 2              | 19 (TET)      | 50         | 434,760   | 0           | 300       |
| 2              | 20 (PEN)      | 70         | 1,521,360 | 0           | 300       |
| 3              | 0             | 61         | 1,060,000 | 100         | 300       |
| 4              | 0             | 85         | 5,220,000 | 100         | 300       |
| 5              | 0             | 67         | 2,465,000 | 100         | 300       |

## Stack Range

`start_stack` and `end_stack` are the first fail stack an entry applies at and
one past the last:

- `start_stack` came with client 1980 together with key 3. It is `0` on every
  entry of keys 1 and 2 and `100` on keys 3 to 5 up to client 3212.
- `end_stack` came with client 3212. Client 3229 then dropped `feed_value` and
  `equip_exp` and kept the two range fields: PEN under keys 1 and 2 and all of
  keys 3 to 5 have the same range on both clients. The end for TET went from
  300 to 200.
- `enchantfailcountexpstaticstatus.bss` holds a non-zero value for a key and
  level exactly at the stacks from `start_stack` up to below `end_stack`: 0
  misses over 3,200 values on client 3229 and 3,600 on client 3537. Client
  3242 has one miss, a `1` for key 7 at stack 350. That value is the stacks an
  item adds, worked out from the last `equip_exp` this table held (see Stacks
  per Item there).
- The client Lua titles the groups of the enchant stack list with
  `ToClient_GetStartStackByIndex` and `ToClient_GetEndStackByIndex`, which I
  took the names from. The developer sheet of client 1784 has neither column.

## Field Names

`fairy_feed_key`, `enchant_level`, `feed_value` and `equip_exp` are the
columns `FairyFeedKey`, `EnchantValue`, `FeedValue` and `EquipExp` of the
`FairyFeed_Table` sheet of the version 1784 server datasheets. All 28 rows
equal the client's `.dbss` in every column. The game code of client 1784
reads the entry in that order, with `equip_exp` as 8 bytes.

The sheet's cell comments (an English translation in this copy, dated
2019-01-08) say that `FairyFeedKey` matches the column of the same name in
the item sheet, which marks the equipment that can be fed to the Black
Spirit. `EnchantValue` is the enhancement level, and `FeedValue` is the "potential breakthrough stack" an item at that level gives when fed.
`EquipExp` has no comment. The sheet's `#Description` column names the rows
("Weapon potential breakthrough +8" up to PEN for key 1, armor from +6 for
key 2) and is not in the file.

The version 519 server emulator has the same sheet without `EquipExp`, as
Layout 1 has the entry. Its feeding code takes weapons from +8 and armor from
+6, which are keys 1 and 2, and adds a fail count by level to the player's
enchant fail count.

The sibling sheet `FairyFeed_Range` (`Stack`, `StackExp`) is
`enchantfailcountexpstaticstatus.dbss` on client 1784.

## Notes

- The entry is unaligned: the first u32 starts at `+0x03`.
- Records have no key of their own. On client 3474 the `fairy_feed_key` of the
  entries equals the record index plus one.
- Up to client 1969 the file holds keys 1 and 2 only. Key 4 came with client
  2290, key 5 with 2695, key 6 is there on client 3229 and key 7 on 3242.
- `feed_value` and `equip_exp` changed on some clients: PEN under key 1 has
  781,740 `equip_exp` on client 1081 and 1,830,510 from client 1088 on.
- The file stem says fairy, and the sheet comments say the equipment is fed to
  the Black Spirit. Nothing in this file links it to
  [`fairyupgraderate.bss`](fairyupgraderate_bss.md) or
  [`fairyfeedingitem.dbss`](../dbss/fairyfeedingitem_dbss.md).

## Open Questions

### Items Under Keys 3 to 7

Keys 1 and 2 are weapons and armor on clients 519 to 1784. Keys 3 to 7 have
`enchant_level` 0, so they key items fed at no particular level. The item
sheet's `FairyFeedKey` column has not been found in a client item file, so
which items carry these keys is open.
