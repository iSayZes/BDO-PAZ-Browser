# `fieldboss.dbss` Format

## Purpose

A list of character IDs, one per row, under the name "field boss". On client
3464 the 694 rows are world bosses (Garmoth, Karanda, Vell), field, node and
guild boss variants, event bosses, Atoraxion and Hadum bosses, and a few
characters that are not bosses by name: the GM war summons (`8996` Shadow
Knight, `8997` Ogre, `8998` Muraka) and `59670` Military Supply Wagon. Every
ID exists in `characterstatic.dbss`. Besides the ID, a row holds three lists of
drop groups, which hold no drop group on any client.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes  | Records                 | Row bytes |
| ------ | -------------- | ---------------------- | ------ | ----------------------- | --------- |
| 5      | 3561 and later | `fieldboss.dbss`       | 25,719 | 695 Row, 695 Drop Group | 37        |
| 5      | 3561 and later | `fieldbossoffset.dbss` | 8,344  | 695 Index Row           | 12        |
| 4      | 2726 to 3537   | `fieldboss.dbss`       | 22,906 | 694 Drop Group, 694 Row | 8         |
| 4      | 2726 to 3537   | `fieldbossoffset.dbss` | 6,944  | 694 Index Row           | 10        |
| 3      | 1636 to 2717   | `fieldboss.dbss`       | 20,588 | 664 Drop Group, 664 Row | 6         |
| 3      | 1636 to 2717   | `fieldbossoffset.dbss` | 6,644  | 664 Index Row           | 10        |
| 2      | 1346 to 1628   | `fieldboss.dbss`       | 10,124 | 440 Drop Group, 440 Row | 6         |
| 2      | 1346 to 1628   | `fieldbossoffset.dbss` | 4,404  | 440 Index Row           | 10        |
| 1      | 1276 to 1341   | `fieldboss.dbss`       | 5,296  | 252 Drop Group, 252 Row | 6         |
| 1      | 1276 to 1341   | `fieldbossoffset.dbss` | 2,524  | 252 Index Row           | 10        |

| Layout | File                   | Known             | Unknown    |
| ------ | ---------------------- | ----------------- | ---------- |
| 5      | `fieldboss.dbss`       | 25,719 B (100.0%) | 0 B (0.0%) |
| 5      | `fieldbossoffset.dbss` | 8,344 B (100.0%)  | 0 B (0.0%) |
| 4      | `fieldboss.dbss`       | 22,906 B (100.0%) | 0 B (0.0%) |
| 4      | `fieldbossoffset.dbss` | 6,944 B (100.0%)  | 0 B (0.0%) |
| 3      | `fieldboss.dbss`       | 20,588 B (100.0%) | 0 B (0.0%) |
| 3      | `fieldbossoffset.dbss` | 6,644 B (100.0%)  | 0 B (0.0%) |
| 2      | `fieldboss.dbss`       | 10,124 B (100.0%) | 0 B (0.0%) |
| 2      | `fieldbossoffset.dbss` | 4,404 B (100.0%)  | 0 B (0.0%) |
| 1      | `fieldboss.dbss`       | 5,296 B (100.0%)  | 0 B (0.0%) |
| 1      | `fieldbossoffset.dbss` | 2,524 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 5 | `54d94e45dba9`  |
| 3561   | Layout 5 | `54d94e45dba9`  |
| 3537   | Layout 4 | `54d94e45dba9`  |
| 3483   | Layout 4 | `54d94e45dba9`  |
| 3482   | Layout 4 | `54d94e45dba9`  |
| 3474   | Layout 4 | `54d94e45dba9`  |
| 3473   | Layout 4 | `54d94e45dba9`  |
| 3464   | Layout 4 | `54d94e45dba9`  |
| 3458   | Layout 4 | `54d94e45dba9`  |
| 3454   | Layout 4 | `54d94e45dba9`  |
| 3444   | Layout 4 | `54d94e45dba9`  |
| 3435   | Layout 4 | `54d94e45dba9`  |
| 3426   | Layout 4 | `54d94e45dba9`  |
| 3418   | Layout 4 | `54d94e45dba9`  |
| 3412   | Layout 4 | `54d94e45dba9`  |
| 3402   | Layout 4 | `54d94e45dba9`  |
| 3396   | Layout 4 | `54d94e45dba9`  |
| 3387   | Layout 4 | `54d94e45dba9`  |
| 3381   | Layout 4 | `54d94e45dba9`  |
| 3373   | Layout 4 | `54d94e45dba9`  |
| 3364   | Layout 4 | `54d94e45dba9`  |
| 3356   | Layout 4 | `54d94e45dba9`  |
| 3349   | Layout 4 | `54d94e45dba9`  |
| 3342   | Layout 4 | `54d94e45dba9`  |
| 3335   | Layout 4 | `54d94e45dba9`  |
| 3326   | Layout 4 | `54d94e45dba9`  |
| 3321   | Layout 4 | `54d94e45dba9`  |
| 3314   | Layout 4 | `54d94e45dba9`  |
| 3303   | Layout 4 | `54d94e45dba9`  |
| 3302   | Layout 4 | `54d94e45dba9`  |
| 3293   | Layout 4 | `54d94e45dba9`  |
| 3283   | Layout 4 | `54d94e45dba9`  |
| 3275   | Layout 4 | `54d94e45dba9`  |
| 3267   | Layout 4 | `54d94e45dba9`  |
| 3258   | Layout 4 | `54d94e45dba9`  |
| 3251   | Layout 4 | `54d94e45dba9`  |
| 3242   | Layout 4 | `54d94e45dba9`  |
| 3235   | Layout 4 | `54d94e45dba9`  |
| 3229   | Layout 4 | `54d94e45dba9`  |
| 3212   | Layout 4 | `54d94e45dba9`  |
| 3203   | Layout 4 | `54d94e45dba9`  |
| 3193   | Layout 4 | `54d94e45dba9`  |
| 3186   | Layout 4 | `54d94e45dba9`  |
| 3177   | Layout 4 | `54d94e45dba9`  |
| 3169   | Layout 4 | `54d94e45dba9`  |
| 3158   | Layout 4 | `54d94e45dba9`  |
| 3151   | Layout 4 | `54d94e45dba9`  |
| 3144   | Layout 4 | `54d94e45dba9`  |
| 3133   | Layout 4 | `54d94e45dba9`  |
| 3125   | Layout 4 | `54d94e45dba9`  |
| 3118   | Layout 4 | `54d94e45dba9`  |
| 3111   | Layout 4 | `54d94e45dba9`  |
| 3103   | Layout 4 | `54d94e45dba9`  |
| 3095   | Layout 4 | `54d94e45dba9`  |
| 3086   | Layout 4 | `54d94e45dba9`  |
| 3072   | Layout 4 | `54d94e45dba9`  |
| 3062   | Layout 4 | `54d94e45dba9`  |
| 3052   | Layout 4 | `54d94e45dba9`  |
| 3045   | Layout 4 | `54d94e45dba9`  |
| 3037   | Layout 4 | `54d94e45dba9`  |
| 3030   | Layout 4 | `54d94e45dba9`  |
| 3021   | Layout 4 | `54d94e45dba9`  |
| 3012   | Layout 4 | `54d94e45dba9`  |
| 3002   | Layout 4 | `54d94e45dba9`  |
| 2995   | Layout 4 | `54d94e45dba9`  |
| 2987   | Layout 4 | `54d94e45dba9`  |
| 2978   | Layout 4 | `54d94e45dba9`  |
| 2970   | Layout 4 | `54d94e45dba9`  |
| 2959   | Layout 4 | `54d94e45dba9`  |
| 2951   | Layout 4 | `54d94e45dba9`  |
| 2942   | Layout 4 | `54d94e45dba9`  |
| 2935   | Layout 4 | `54d94e45dba9`  |
| 2932   | Layout 4 | `54d94e45dba9`  |
| 2923   | Layout 4 | `54d94e45dba9`  |
| 2919   | Layout 4 | `54d94e45dba9`  |
| 2907   | Layout 4 | `54d94e45dba9`  |
| 2900   | Layout 4 | `54d94e45dba9`  |
| 2891   | Layout 4 | `54d94e45dba9`  |
| 2882   | Layout 4 | `54d94e45dba9`  |
| 2872   | Layout 4 | `54d94e45dba9`  |
| 2863   | Layout 4 | `54d94e45dba9`  |
| 2855   | Layout 4 | `54d94e45dba9`  |
| 2849   | Layout 4 | `54d94e45dba9`  |
| 2844   | Layout 4 | `54d94e45dba9`  |
| 2834   | Layout 4 | `54d94e45dba9`  |
| 2825   | Layout 4 | `54d94e45dba9`  |
| 2819   | Layout 4 | `54d94e45dba9`  |
| 2811   | Layout 4 | `54d94e45dba9`  |
| 2803   | Layout 4 | `54d94e45dba9`  |
| 2794   | Layout 4 | `54d94e45dba9`  |
| 2783   | Layout 4 | `54d94e45dba9`  |
| 2774   | Layout 4 | `54d94e45dba9`  |
| 2765   | Layout 4 | `54d94e45dba9`  |
| 2756   | Layout 4 | `54d94e45dba9`  |
| 2750   | Layout 4 | `54d94e45dba9`  |
| 2743   | Layout 4 | `54d94e45dba9`  |
| 2736   | Layout 4 | `54d94e45dba9`  |
| 2726   | Layout 4 | `54d94e45dba9`  |
| 2717   | Layout 3 | `54d94e45dba9`  |
| 2709   | Layout 3 | `54d94e45dba9`  |
| 2703   | Layout 3 | `54d94e45dba9`  |
| 2695   | Layout 3 | `54d94e45dba9`  |
| 2684   | Layout 3 | `54d94e45dba9`  |
| 2672   | Layout 3 | `54d94e45dba9`  |
| 2665   | Layout 3 | `54d94e45dba9`  |
| 2657   | Layout 3 | `54d94e45dba9`  |
| 2649   | Layout 3 | `54d94e45dba9`  |
| 2644   | Layout 3 | `54d94e45dba9`  |
| 2637   | Layout 3 | `54d94e45dba9`  |
| 2629   | Layout 3 | `54d94e45dba9`  |
| 2619   | Layout 3 | `54d94e45dba9`  |
| 2612   | Layout 3 | `54d94e45dba9`  |
| 2606   | Layout 3 | `54d94e45dba9`  |
| 2602   | Layout 3 | `54d94e45dba9`  |
| 2601   | Layout 3 | `54d94e45dba9`  |
| 2592   | Layout 3 | `54d94e45dba9`  |
| 2583   | Layout 3 | `54d94e45dba9`  |
| 2575   | Layout 3 | `54d94e45dba9`  |
| 2567   | Layout 3 | `54d94e45dba9`  |
| 2560   | Layout 3 | `54d94e45dba9`  |
| 2553   | Layout 3 | `54d94e45dba9`  |
| 2545   | Layout 3 | `54d94e45dba9`  |
| 2538   | Layout 3 | `54d94e45dba9`  |
| 2529   | Layout 3 | `54d94e45dba9`  |
| 2519   | Layout 3 | `54d94e45dba9`  |
| 2513   | Layout 3 | `54d94e45dba9`  |
| 2510   | Layout 3 | `54d94e45dba9`  |
| 2507   | Layout 3 | `54d94e45dba9`  |
| 2503   | Layout 3 | `54d94e45dba9`  |
| 2498   | Layout 3 | `54d94e45dba9`  |
| 2492   | Layout 3 | `54d94e45dba9`  |
| 2487   | Layout 3 | `54d94e45dba9`  |
| 2480   | Layout 3 | `54d94e45dba9`  |
| 2474   | Layout 3 | `54d94e45dba9`  |
| 2468   | Layout 3 | `54d94e45dba9`  |
| 2460   | Layout 3 | `54d94e45dba9`  |
| 2453   | Layout 3 | `54d94e45dba9`  |
| 2444   | Layout 3 | `54d94e45dba9`  |
| 2438   | Layout 3 | `54d94e45dba9`  |
| 2434   | Layout 3 | `54d94e45dba9`  |
| 2429   | Layout 3 | `54d94e45dba9`  |
| 2421   | Layout 3 | `54d94e45dba9`  |
| 2414   | Layout 3 | `54d94e45dba9`  |
| 2407   | Layout 3 | `54d94e45dba9`  |
| 2401   | Layout 3 | `54d94e45dba9`  |
| 2397   | Layout 3 | `54d94e45dba9`  |
| 2393   | Layout 3 | `54d94e45dba9`  |
| 2384   | Layout 3 | `54d94e45dba9`  |
| 2378   | Layout 3 | `54d94e45dba9`  |
| 2372   | Layout 3 | `54d94e45dba9`  |
| 2358   | Layout 3 | `54d94e45dba9`  |
| 2352   | Layout 3 | `54d94e45dba9`  |
| 2347   | Layout 3 | `54d94e45dba9`  |
| 2343   | Layout 3 | `54d94e45dba9`  |
| 2335   | Layout 3 | `54d94e45dba9`  |
| 2327   | Layout 3 | `54d94e45dba9`  |
| 2324   | Layout 3 | `54d94e45dba9`  |
| 2319   | Layout 3 | `54d94e45dba9`  |
| 2313   | Layout 3 | `54d94e45dba9`  |
| 2308   | Layout 3 | `54d94e45dba9`  |
| 2302   | Layout 3 | `54d94e45dba9`  |
| 2295   | Layout 3 | `54d94e45dba9`  |
| 2290   | Layout 3 | `54d94e45dba9`  |
| 2284   | Layout 3 | `54d94e45dba9`  |
| 2276   | Layout 3 | `54d94e45dba9`  |
| 2269   | Layout 3 | `54d94e45dba9`  |
| 2259   | Layout 3 | `54d94e45dba9`  |
| 2250   | Layout 3 | `54d94e45dba9`  |
| 2243   | Layout 3 | `54d94e45dba9`  |
| 2235   | Layout 3 | `54d94e45dba9`  |
| 2229   | Layout 3 | `54d94e45dba9`  |
| 2224   | Layout 3 | `54d94e45dba9`  |
| 2218   | Layout 3 | `54d94e45dba9`  |
| 2215   | Layout 3 | `54d94e45dba9`  |
| 2207   | Layout 3 | `54d94e45dba9`  |
| 2203   | Layout 3 | `54d94e45dba9`  |
| 2196   | Layout 3 | `54d94e45dba9`  |
| 2192   | Layout 3 | `54d94e45dba9`  |
| 2189   | Layout 3 | `54d94e45dba9`  |
| 2183   | Layout 3 | `54d94e45dba9`  |
| 2179   | Layout 3 | `54d94e45dba9`  |
| 2171   | Layout 3 | `54d94e45dba9`  |
| 2163   | Layout 3 | `54d94e45dba9`  |
| 2156   | Layout 3 | `54d94e45dba9`  |
| 2151   | Layout 3 | `54d94e45dba9`  |
| 2147   | Layout 3 | `54d94e45dba9`  |
| 2142   | Layout 3 | `54d94e45dba9`  |
| 2138   | Layout 3 | `54d94e45dba9`  |
| 2134   | Layout 3 | `54d94e45dba9`  |
| 2130   | Layout 3 | `54d94e45dba9`  |
| 2122   | Layout 3 | `54d94e45dba9`  |
| 2107   | Layout 3 | `54d94e45dba9`  |
| 2098   | Layout 3 | `54d94e45dba9`  |
| 2089   | Layout 3 | `54d94e45dba9`  |
| 2081   | Layout 3 | `54d94e45dba9`  |
| 2073   | Layout 3 | `54d94e45dba9`  |
| 2067   | Layout 3 | `54d94e45dba9`  |
| 2063   | Layout 3 | `54d94e45dba9`  |
| 2059   | Layout 3 | `54d94e45dba9`  |
| 2052   | Layout 3 | `54d94e45dba9`  |
| 2044   | Layout 3 | `54d94e45dba9`  |
| 2039   | Layout 3 | `54d94e45dba9`  |
| 2032   | Layout 3 | `54d94e45dba9`  |
| 2025   | Layout 3 | `54d94e45dba9`  |
| 2011   | Layout 3 | `54d94e45dba9`  |
| 2005   | Layout 3 | `54d94e45dba9`  |
| 2000   | Layout 3 | `54d94e45dba9`  |
| 1996   | Layout 3 | `54d94e45dba9`  |
| 1991   | Layout 3 | `54d94e45dba9`  |
| 1985   | Layout 3 | `54d94e45dba9`  |
| 1980   | Layout 3 | `54d94e45dba9`  |
| 1969   | Layout 3 | `54d94e45dba9`  |
| 1964   | Layout 3 | `54d94e45dba9`  |
| 1958   | Layout 3 | `54d94e45dba9`  |
| 1950   | Layout 3 | `54d94e45dba9`  |
| 1945   | Layout 3 | `54d94e45dba9`  |
| 1937   | Layout 3 | `54d94e45dba9`  |
| 1933   | Layout 3 | `54d94e45dba9`  |
| 1927   | Layout 3 | `54d94e45dba9`  |
| 1921   | Layout 3 | `54d94e45dba9`  |
| 1914   | Layout 3 | `54d94e45dba9`  |
| 1908   | Layout 3 | `54d94e45dba9`  |
| 1897   | Layout 3 | `54d94e45dba9`  |
| 1892   | Layout 3 | `54d94e45dba9`  |
| 1886   | Layout 3 | `54d94e45dba9`  |
| 1881   | Layout 3 | `54d94e45dba9`  |
| 1871   | Layout 3 | `54d94e45dba9`  |
| 1866   | Layout 3 | `54d94e45dba9`  |
| 1862   | Layout 3 | `54d94e45dba9`  |
| 1854   | Layout 3 | `54d94e45dba9`  |
| 1846   | Layout 3 | `54d94e45dba9`  |
| 1838   | Layout 3 | `54d94e45dba9`  |
| 1832   | Layout 3 | `54d94e45dba9`  |
| 1826   | Layout 3 | `54d94e45dba9`  |
| 1822   | Layout 3 | `54d94e45dba9`  |
| 1818   | Layout 3 | `54d94e45dba9`  |
| 1804   | Layout 3 | `54d94e45dba9`  |
| 1794   | Layout 3 | `54d94e45dba9`  |
| 1790   | Layout 3 | `54d94e45dba9`  |
| 1784   | Layout 3 | `54d94e45dba9`  |
| 1774   | Layout 3 | `54d94e45dba9`  |
| 1771   | Layout 3 | `54d94e45dba9`  |
| 1762   | Layout 3 | `54d94e45dba9`  |
| 1759   | Layout 3 | `54d94e45dba9`  |
| 1754   | Layout 3 | `54d94e45dba9`  |
| 1749   | Layout 3 | `54d94e45dba9`  |
| 1743   | Layout 3 | `54d94e45dba9`  |
| 1737   | Layout 3 | `54d94e45dba9`  |
| 1731   | Layout 3 | `54d94e45dba9`  |
| 1725   | Layout 3 | `54d94e45dba9`  |
| 1717   | Layout 3 | `54d94e45dba9`  |
| 1710   | Layout 3 | `54d94e45dba9`  |
| 1704   | Layout 3 | `54d94e45dba9`  |
| 1698   | Layout 3 | `54d94e45dba9`  |
| 1690   | Layout 3 | `54d94e45dba9`  |
| 1685   | Layout 3 | `54d94e45dba9`  |
| 1680   | Layout 3 | `54d94e45dba9`  |
| 1674   | Layout 3 | `54d94e45dba9`  |
| 1668   | Layout 3 | `54d94e45dba9`  |
| 1659   | Layout 3 | `54d94e45dba9`  |
| 1649   | Layout 3 | `54d94e45dba9`  |
| 1642   | Layout 3 | `54d94e45dba9`  |
| 1636   | Layout 3 | `54d94e45dba9`  |
| 1628   | Layout 2 | `54d94e45dba9`  |
| 1622   | Layout 2 | `54d94e45dba9`  |
| 1614   | Layout 2 | `54d94e45dba9`  |
| 1608   | Layout 2 | `54d94e45dba9`  |
| 1602   | Layout 2 | `54d94e45dba9`  |
| 1598   | Layout 2 | `54d94e45dba9`  |
| 1594   | Layout 2 | `54d94e45dba9`  |
| 1590   | Layout 2 | `54d94e45dba9`  |
| 1587   | Layout 2 | `54d94e45dba9`  |
| 1584   | Layout 2 | `54d94e45dba9`  |
| 1579   | Layout 2 | `54d94e45dba9`  |
| 1572   | Layout 2 | `54d94e45dba9`  |
| 1565   | Layout 2 | `54d94e45dba9`  |
| 1559   | Layout 2 | `54d94e45dba9`  |
| 1554   | Layout 2 | `54d94e45dba9`  |
| 1547   | Layout 2 | `54d94e45dba9`  |
| 1537   | Layout 2 | `54d94e45dba9`  |
| 1529   | Layout 2 | `54d94e45dba9`  |
| 1524   | Layout 2 | `54d94e45dba9`  |
| 1519   | Layout 2 | `54d94e45dba9`  |
| 1509   | Layout 2 | `54d94e45dba9`  |
| 1506   | Layout 2 | `54d94e45dba9`  |
| 1504   | Layout 2 | `54d94e45dba9`  |
| 1500   | Layout 2 | `54d94e45dba9`  |
| 1493   | Layout 2 | `54d94e45dba9`  |
| 1489   | Layout 2 | `54d94e45dba9`  |
| 1485   | Layout 2 | `54d94e45dba9`  |
| 1481   | Layout 2 | `54d94e45dba9`  |
| 1474   | Layout 2 | `54d94e45dba9`  |
| 1466   | Layout 2 | `54d94e45dba9`  |
| 1462   | Layout 2 | `54d94e45dba9`  |
| 1459   | Layout 2 | `54d94e45dba9`  |
| 1453   | Layout 2 | `54d94e45dba9`  |
| 1450   | Layout 2 | `54d94e45dba9`  |
| 1445   | Layout 2 | `54d94e45dba9`  |
| 1439   | Layout 2 | `54d94e45dba9`  |
| 1433   | Layout 2 | `54d94e45dba9`  |
| 1430   | Layout 2 | `54d94e45dba9`  |
| 1426   | Layout 2 | `54d94e45dba9`  |
| 1421   | Layout 2 | `54d94e45dba9`  |
| 1417   | Layout 2 | `54d94e45dba9`  |
| 1416   | Layout 2 | `54d94e45dba9`  |
| 1409   | Layout 2 | `54d94e45dba9`  |
| 1405   | Layout 2 | `54d94e45dba9`  |
| 1401   | Layout 2 | `54d94e45dba9`  |
| 1396   | Layout 2 | `54d94e45dba9`  |
| 1391   | Layout 2 | `54d94e45dba9`  |
| 1390   | Layout 2 | `54d94e45dba9`  |
| 1386   | Layout 2 | `54d94e45dba9`  |
| 1381   | Layout 2 | `54d94e45dba9`  |
| 1379   | Layout 2 | `54d94e45dba9`  |
| 1372   | Layout 2 | `54d94e45dba9`  |
| 1366   | Layout 2 | `54d94e45dba9`  |
| 1364   | Layout 2 | `54d94e45dba9`  |
| 1363   | Layout 2 | `54d94e45dba9`  |
| 1360   | Layout 2 | `54d94e45dba9`  |
| 1358   | Layout 2 | `54d94e45dba9`  |
| 1355   | Layout 2 | `54d94e45dba9`  |
| 1351   | Layout 2 | `54d94e45dba9`  |
| 1348   | Layout 2 | `54d94e45dba9`  |
| 1346   | Layout 2 | `54d94e45dba9`  |
| 1341   | Layout 1 | `54d94e45dba9`  |
| 1340   | Layout 1 | `54d94e45dba9`  |
| 1338   | Layout 1 | `54d94e45dba9`  |
| 1335   | Layout 1 | `54d94e45dba9`  |
| 1333   | Layout 1 | `54d94e45dba9`  |
| 1329   | Layout 1 | `54d94e45dba9`  |
| 1327   | Layout 1 | `54d94e45dba9`  |
| 1324   | Layout 1 | `54d94e45dba9`  |
| 1321   | Layout 1 | `54d94e45dba9`  |
| 1319   | Layout 1 | `54d94e45dba9`  |
| 1318   | Layout 1 | `54d94e45dba9`  |
| 1316   | Layout 1 | `54d94e45dba9`  |
| 1313   | Layout 1 | `54d94e45dba9`  |
| 1311   | Layout 1 | `54d94e45dba9`  |
| 1309   | Layout 1 | `54d94e45dba9`  |
| 1304   | Layout 1 | `54d94e45dba9`  |
| 1292   | Layout 1 | `54d94e45dba9`  |
| 1286   | Layout 1 | `54d94e45dba9`  |
| 1280   | Layout 1 | `54d94e45dba9`  |
| 1276   | Layout 1 | `54d94e45dba9`  |
| 1267   | No file  | `54d94e45dba9`  |
| 1261   | No file  | `54d94e45dba9`  |
| 1256   | No file  | `54d94e45dba9`  |
| 1250   | No file  | `54d94e45dba9`  |
| 1246   | No file  | `54d94e45dba9`  |
| 1239   | No file  | `54d94e45dba9`  |
| 1230   | No file  | `54d94e45dba9`  |
| 1226   | No file  | `54d94e45dba9`  |
| 1220   | No file  | `54d94e45dba9`  |
| 1217   | No file  | `54d94e45dba9`  |
| 1211   | No file  | `54d94e45dba9`  |
| 1210   | No file  | `54d94e45dba9`  |
| 1208   | No file  | `54d94e45dba9`  |
| 1203   | No file  | `54d94e45dba9`  |
| 1197   | No file  | `54d94e45dba9`  |
| 1194   | No file  | `54d94e45dba9`  |
| 1192   | No file  | `54d94e45dba9`  |
| 1187   | No file  | `54d94e45dba9`  |
| 1183   | No file  | `54d94e45dba9`  |
| 1177   | No file  | `54d94e45dba9`  |
| 1173   | No file  | `54d94e45dba9`  |
| 1167   | No file  | `54d94e45dba9`  |
| 1164   | No file  | `54d94e45dba9`  |
| 1156   | No file  | `54d94e45dba9`  |
| 1149   | No file  | `54d94e45dba9`  |
| 1144   | No file  | `54d94e45dba9`  |
| 1137   | No file  | `54d94e45dba9`  |
| 1132   | No file  | `54d94e45dba9`  |
| 1127   | No file  | `54d94e45dba9`  |
| 1122   | No file  | `54d94e45dba9`  |
| 1118   | No file  | `54d94e45dba9`  |
| 1114   | No file  | `54d94e45dba9`  |
| 1109   | No file  | `54d94e45dba9`  |
| 1102   | No file  | `54d94e45dba9`  |
| 1096   | No file  | `54d94e45dba9`  |
| 1088   | No file  | `54d94e45dba9`  |
| 1081   | No file  | `54d94e45dba9`  |
| 1076   | No file  | `54d94e45dba9`  |
| 1069   | No file  | `54d94e45dba9`  |
| 1064   | No file  | `54d94e45dba9`  |
| 1058   | No file  | `54d94e45dba9`  |
| 1051   | No file  | `54d94e45dba9`  |
| 1044   | No file  | `54d94e45dba9`  |
| 1036   | No file  | `54d94e45dba9`  |
| 1026   | No file  | `54d94e45dba9`  |
| 1016   | No file  | `54d94e45dba9`  |
| 1009   | No file  | `54d94e45dba9`  |
| 1005   | No file  | `54d94e45dba9`  |
| 1000   | No file  | `54d94e45dba9`  |
| 998    | No file  | `54d94e45dba9`  |
| 990    | No file  | `54d94e45dba9`  |
| 979    | No file  | `54d94e45dba9`  |
| 972    | No file  | `54d94e45dba9`  |
| 963    | No file  | `54d94e45dba9`  |
| 955    | No file  | `54d94e45dba9`  |
| 946    | No file  | `54d94e45dba9`  |
| 938    | No file  | `54d94e45dba9`  |
| 927    | No file  | `54d94e45dba9`  |
| 911    | No file  | `54d94e45dba9`  |
| 904    | No file  | `54d94e45dba9`  |
| 899    | No file  | `54d94e45dba9`  |
| 894    | No file  | `54d94e45dba9`  |
| 885    | No file  | `54d94e45dba9`  |
| 879    | No file  | `54d94e45dba9`  |
| 872    | No file  | `54d94e45dba9`  |
| 864    | No file  | `54d94e45dba9`  |
| 855    | No file  | `54d94e45dba9`  |
| 853    | No file  | `54d94e45dba9`  |
| 845    | No file  | `54d94e45dba9`  |
| 837    | No file  | `54d94e45dba9`  |
| 829    | No file  | `54d94e45dba9`  |
| 822    | No file  | `54d94e45dba9`  |
| 814    | No file  | `54d94e45dba9`  |
| 805    | No file  | `54d94e45dba9`  |
| 794    | No file  | `54d94e45dba9`  |
| 787    | No file  | `54d94e45dba9`  |
| 780    | No file  | `54d94e45dba9`  |
| 771    | No file  | `54d94e45dba9`  |
| 760    | No file  | `54d94e45dba9`  |
| 748    | No file  | `54d94e45dba9`  |
| 741    | No file  | `54d94e45dba9`  |
| 736    | No file  | `54d94e45dba9`  |
| 731    | No file  | `54d94e45dba9`  |
| 723    | No file  | `54d94e45dba9`  |
| 711    | No file  | `54d94e45dba9`  |
| 707    | No file  | `54d94e45dba9`  |
| 697    | No file  | `54d94e45dba9`  |
| 689    | No file  | `54d94e45dba9`  |
| 683    | No file  | `54d94e45dba9`  |
| 678    | No file  | `54d94e45dba9`  |
| 670    | No file  | `54d94e45dba9`  |
| 661    | No file  | `54d94e45dba9`  |
| 656    | No file  | `54d94e45dba9`  |
| 652    | No file  | `54d94e45dba9`  |
| 643    | No file  | `54d94e45dba9`  |
| 637    | No file  | `54d94e45dba9`  |
| 630    | No file  | `54d94e45dba9`  |
| 627    | No file  | `54d94e45dba9`  |
| 621    | No file  | `54d94e45dba9`  |
| 617    | No file  | `54d94e45dba9`  |
| 615    | No file  | `54d94e45dba9`  |
| 606    | No file  | `54d94e45dba9`  |
| 599    | No file  | `54d94e45dba9`  |
| 592    | No file  | `54d94e45dba9`  |
| 586    | No file  | `54d94e45dba9`  |
| 577    | No file  | `54d94e45dba9`  |
| 569    | No file  | `54d94e45dba9`  |
| 561    | No file  | `54d94e45dba9`  |
| 554    | No file  | `54d94e45dba9`  |
| 542    | No file  | `54d94e45dba9`  |
| 532    | No file  | `54d94e45dba9`  |
| 531    | No file  | `54d94e45dba9`  |
| 526    | No file  | `54d94e45dba9`  |
| 521    | No file  | `54d94e45dba9`  |
| 517    | No file  | `54d94e45dba9`  |
| 510    | No file  | `54d94e45dba9`  |
| 508    | No file  | `54d94e45dba9`  |
| 504    | No file  | `54d94e45dba9`  |
| 497    | No file  | `54d94e45dba9`  |
| 491    | No file  | `54d94e45dba9`  |
| 485    | No file  | `54d94e45dba9`  |
| 478    | No file  | `54d94e45dba9`  |
| 472    | No file  | `54d94e45dba9`  |
| 466    | No file  | `54d94e45dba9`  |
| 457    | No file  | `54d94e45dba9`  |
| 452    | No file  | `54d94e45dba9`  |
| 449    | No file  | `54d94e45dba9`  |
| 435    | No file  | `54d94e45dba9`  |

<!-- versions:end -->

## Companion Files

None. The handler reads the rows in file order and does not need
`fieldbossoffset.dbss` (see below). Names and titles come from LOC type 6,
else the Korean `characterstatic.dbss` ones (`_common/character.py`).

All multi-byte values are little-endian.

## Layout 5

Client 3561 widened `key` and `character_id`, which are character keys, to u32.
The index key grew with them.

### File Layout

No `PABR` magic and no string table. A row count, then the rows. The file ends
after the last row.

| Offset  | Type           | Field     | Notes                    |
| ------- | -------------- | --------- | ------------------------ |
| `+0x00` | u32            | row_count | `694` on client 3464     |
| `+0x04` | Row[row_count] | rows      | See Row                  |

### Row (variable: 29 bytes + drop groups)

| Offset                     | Type                     | Field              | Notes                                                 |
| -------------------------- | ------------------------ | ------------------ | ----------------------------------------------------- |
| `+0x00`                    | u32                      | key                | Row key; equals `character_id` on every row           |
| `+0x04`                    | u8                       | is_linked          | `1` on every row. See Field Names                     |
| `+0x05`                    | u32                      | character_id       | `characterstatic.dbss` character ID, LOC type 6       |
| `+0x09`                    | i64                      | type_3_rank        | `Rank` of the character's sheet row with `Type` 3. `0` on every row of every client |
| `+0x11`                    | u32                      | type_1_count       | Sheet rows with `Type` 1. `0` on every row            |
| `+0x15`                    | Drop Group[type_1_count] | type_1_drop_groups | See Drop Group                                        |
| `type_1_drop_groups+0x00`  | u32                      | type_0_count       | Sheet rows with `Type` 0. `1` on every row            |
| `type_1_drop_groups+0x04`  | Drop Group[type_0_count] | type_0_drop_groups |                                                       |
| `type_0_drop_groups+0x00`  | u32                      | type_2_count       | Sheet rows with `Type` 2. `0` on every row            |
| `type_0_drop_groups+0x04`  | Drop Group[type_2_count] | type_2_drop_groups |                                                       |

With one type 0 drop group a row is 37 bytes.

### Drop Group (8 bytes)

| Offset  | Type | Field          | Notes               |
| ------- | ---- | -------------- | ------------------- |
| `+0x00` | u32  | rank           | `0` on every row    |
| `+0x04` | u32  | drop_group_key | `0` on every row    |

### `fieldbossoffset.dbss`

A u32 row count (equal to the main file's), then 12-byte rows
(`parse_bare_offset_rows()`).

| Offset  | Type                 | Field     | Notes                              |
| ------- | -------------------- | --------- | ---------------------------------- |
| `+0x00` | u32                  | row_count | Equals the main file's `row_count` |
| `+0x04` | Index Row[row_count] | rows      | See Index Row                      |

Every index row points at the main row with the same key. The index rows are
not in the main file's order (the first one points at main row 0, the second
at main row 596).

### Index Row (12 bytes)

| Offset  | Type | Field        | Notes                                                      |
| ------- | ---- | ------------ | ---------------------------------------------------------- |
| `+0x00` | u32  | character_id | Row key, the main row's `key`                              |
| `+0x04` | u32  | offset       | Start of the row in `fieldboss.dbss` plus 4, at `is_linked` |
| `+0x08` | u32  | size         | `33`, the row size minus the 4-byte `key`                  |

## Layout 4

The keys are u16, so a row with one drop group is 33 bytes. An index row's
`offset` points 2 bytes into its row, and its `size` is `31`.

### Row (variable: 25 bytes + drop groups)

| Offset                     | Type                     | Field              | Notes |
| -------------------------- | ------------------------ | ------------------ | ----- |
| `+0x00`                    | u16                      | key                |       |
| `+0x02`                    | u8                       | is_linked          |       |
| `+0x03`                    | u16                      | character_id       |       |
| `+0x05`                    | i64                      | type_3_rank        |       |
| `+0x0D`                    | u32                      | type_1_count       |       |
| `+0x11`                    | Drop Group[type_1_count] | type_1_drop_groups |       |
| `type_1_drop_groups+0x00`  | u32                      | type_0_count       |       |
| `type_1_drop_groups+0x04`  | Drop Group[type_0_count] | type_0_drop_groups |       |
| `type_0_drop_groups+0x00`  | u32                      | type_2_count       |       |
| `type_0_drop_groups+0x04`  | Drop Group[type_2_count] | type_2_drop_groups |       |

### Index Row (10 bytes)

| Offset  | Type | Field        | Notes |
| ------- | ---- | ------------ | ----- |
| `+0x00` | u16  | character_id |       |
| `+0x02` | u32  | offset       |       |
| `+0x06` | u32  | size         |       |

## Layout 3

`drop_group_key` is a u16, so a row with one drop group is 31 bytes and the
index `size` is `29`. Only the Drop Group differs from Layout 4.

### Drop Group (6 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u32  | rank           |       |
| `+0x04` | u16  | drop_group_key |       |

## Layout 2

The row has no `type_3_rank`: 23 bytes with one drop group, and an index `size`
of `21`. Only the Row differs from Layout 3.

### Row (variable: 17 bytes + drop groups)

| Offset                     | Type                     | Field              | Notes |
| -------------------------- | ------------------------ | ------------------ | ----- |
| `+0x00`                    | u16                      | key                |       |
| `+0x02`                    | u8                       | is_linked          |       |
| `+0x03`                    | u16                      | character_id       |       |
| `+0x05`                    | u32                      | type_1_count       |       |
| `+0x09`                    | Drop Group[type_1_count] | type_1_drop_groups |       |
| `type_1_drop_groups+0x00`  | u32                      | type_0_count       |       |
| `type_1_drop_groups+0x04`  | Drop Group[type_0_count] | type_0_drop_groups |       |
| `type_0_drop_groups+0x00`  | u32                      | type_2_count       |       |
| `type_0_drop_groups+0x04`  | Drop Group[type_2_count] | type_2_drop_groups |       |

## Layout 1

The row has no `key`: 21 bytes with one drop group. An index row's `offset`
points at the row start, and its `size` is the whole row. Only the Row differs
from Layout 2.

### Row (variable: 15 bytes + drop groups)

| Offset                     | Type                     | Field              | Notes |
| -------------------------- | ------------------------ | ------------------ | ----- |
| `+0x00`                    | u8                       | is_linked          |       |
| `+0x01`                    | u16                      | character_id       |       |
| `+0x03`                    | u32                      | type_1_count       |       |
| `+0x07`                    | Drop Group[type_1_count] | type_1_drop_groups |       |
| `type_1_drop_groups+0x00`  | u32                      | type_0_count       |       |
| `type_1_drop_groups+0x04`  | Drop Group[type_0_count] | type_0_drop_groups |       |
| `type_0_drop_groups+0x00`  | u32                      | type_2_count       |       |
| `type_0_drop_groups+0x04`  | Drop Group[type_2_count] | type_2_drop_groups |       |

## Field Names

The names follow the `FieldBoss_Table` sheet of the version 1784 server
datasheets, columns `CharacterKey`, `Type`, `Rank` and `DropGroupKey`. In the
game code of client 1784 the loader puts each sheet row into the list of its
`Type`. All 833 rows of the sheet have `Type` 0, `Rank` 0 and `DropGroupKey`
0, and so does the one drop group of every file row.

`is_linked` is my name, no source has one. The sheet loader leaves the byte `0`, and
a later step sets it to `1` once it has found the character and the drop
groups. The file is written after that step.

## Notes

- The client Lua never names this file. Its only field boss reference is the
  chat notice type `CppEnums.EChatNoticeType.FieldBoss = 13`
  (`global_define_cpp_enum`), which `noticealert` turns into a
  `__eNakMessage_FieldBoss` message.
- The list is not what the Boss Info window shows. That window
  (`panel_worldmap_bosslist_all`) reads each boss through
  `ToClient_getBossStaticStatus(index)` (character key, textures, position,
  next spawn time, reward items), which matches the records of
  [`bossinfostaicstatusmanager.bss`](../bss/bossinfostaicstatusmanager_bss.md), not
  this file. The five bosses of its
  Field tab (23069 Dastard Bheg, 23061 Red Nose, 23056 Dim Tree Spirit,
  23055 Giant Mudster, 23144 Katzvariak) are all on this list, but so are
  689 other characters, and 23809 Mirumok Destroyer Offin from the Boss
  Info file is not.
- The list is not every boss: `characterstatic.dbss` has 1,877 characters
  with `boss` in the model path on client 3464, and 319 of them are here.
  375 of the 694 rows have no `boss` in the model path, among them event
  monsters such as `29862` Mischievous Jack.

## Open Questions

### What the List Selects

The client code that reads the file is not in Lua, so it is not known what
being on the list does: a boss HP bar, the field boss chat notice, loot or
contribution rules, or something else. The GM summons and the Military Supply
Wagon rule out "named world and field bosses" as the whole answer, and the
Boss Info window's Field tab comes from another file (see Notes).
