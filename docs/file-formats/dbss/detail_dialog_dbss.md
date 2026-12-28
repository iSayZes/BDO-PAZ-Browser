# `detail_dialog.dbss` Format

## Purpose

Stores the NPC dialog trees: for each character and dialog index, the greeting text and the list of dialog options the player can pick (quest turn-ins, knowledge, exchanges, cutscenes, leases and more). Each option carries a condition script, a Korean title, the NPC's answer text and an action script that the client runs when the option is chosen.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes      | Records                                                                                            | Row bytes                        |
| ------ | -------------- | -------------------------- | ---------- | -------------------------------------------------------------------------------------------------- | -------------------------------- |
| 6      | 3561 and later | `detail_dialog.dbss`       | 29,287,928 | 35,883 Option, 60,028 Dialog Record, 60,028 Record, 12,740 Conditional Greeting, 197 Greeting Line | 66 to 611,337, 480 on average    |
| 6      | 3561 and later | `detail_dialogoffset.dbss` | 960,468    | 60,028 Index Row                                                                                   | 16                               |
| 5      | 2959 to 2978   | `detail_dialog.dbss`       | 29,087,044 | 39,268 Option, 57,021 Dialog Record, 57,021 Record, 10,317 Conditional Greeting, 197 Greeting Line | 58 to 1,407,777, 506 on average  |
| 5      | 2959 to 2978   | `detail_dialogoffset.dbss` | 684,272    | 57,021 Index Row                                                                                   | 12                               |
| 4      | 1784 to 3537   | `detail_dialog.dbss`       | 28,257,553 | 35,813 Option, 60,017 Dialog Record, 60,017 Record, 12,705 Conditional Greeting, 197 Greeting Line | 56 to 603,491, 467 on average    |
| 4      | 1784 to 3537   | `detail_dialogoffset.dbss` | 720,224    | 60,017 Index Row                                                                                   | 12                               |
| 3      | 1346 to 1774   | `detail_dialog.dbss`       | 27,468,758 | 21,379 Option, 34,397 Dialog Record, 34,397 Record, 2,819 Conditional Greeting                     | 432 to 1,308,149, 795 on average |
| 3      | 1346 to 1774   | `detail_dialogoffset.dbss` | 412,784    | 34,397 Index Row                                                                                   | 12                               |
| 2      | 1217 to 1341   | `detail_dialog.dbss`       | 16,796,461 | 11,552 Option, 27,749 Dialog Record, 1,277 Conditional Greeting                                    | 376 to 138,446, 605 on average   |
| 2      | 1217 to 1341   | `detail_dialogoffset.dbss` | 333,008    | 27,749 Index Row                                                                                   | 12                               |
| 1      | 1210 to 1211   | `detail_dialog.dbss`       | 16,034,255 | 11,167 Option, 27,068 Dialog Record, 1,160 Conditional Greeting                                    | 372 to 127,796, 592 on average   |
| 1      | 1210 to 1211   | `detail_dialogoffset.dbss` | 324,836    | 27,068 Index Row                                                                                   | 12                               |

| Layout | File                       | Known                 | Unknown          |
| ------ | -------------------------- | --------------------- | ---------------- |
| 6      | `detail_dialog.dbss`       | 28,807,646 B (98.4%)  | 480,282 B (1.6%) |
| 6      | `detail_dialogoffset.dbss` | 960,468 B (100.0%)    | 0 B (0.0%)       |
| 5      | `detail_dialog.dbss`       | 29,087,044 B (100.0%) | 0 B (0.0%)       |
| 5      | `detail_dialogoffset.dbss` | 684,272 B (100.0%)    | 0 B (0.0%)       |
| 4      | `detail_dialog.dbss`       | 28,257,553 B (100.0%) | 0 B (0.0%)       |
| 4      | `detail_dialogoffset.dbss` | 720,224 B (100.0%)    | 0 B (0.0%)       |
| 3      | `detail_dialog.dbss`       | 27,468,758 B (100.0%) | 0 B (0.0%)       |
| 3      | `detail_dialogoffset.dbss` | 412,784 B (100.0%)    | 0 B (0.0%)       |
| 2      | `detail_dialog.dbss`       | 16,796,461 B (100.0%) | 0 B (0.0%)       |
| 2      | `detail_dialogoffset.dbss` | 333,008 B (100.0%)    | 0 B (0.0%)       |
| 1      | `detail_dialog.dbss`       | 16,034,255 B (100.0%) | 0 B (0.0%)       |
| 1      | `detail_dialogoffset.dbss` | 324,836 B (100.0%)    | 0 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 6 | `42fe6ee6403c`  |
| 3537   | Layout 4 | `42fe6ee6403c`  |
| 3483   | Layout 4 | `42fe6ee6403c`  |
| 3482   | Layout 4 | `42fe6ee6403c`  |
| 3474   | Layout 4 | `42fe6ee6403c`  |
| 3473   | Layout 4 | `42fe6ee6403c`  |
| 3464   | Layout 4 | `42fe6ee6403c`  |
| 3458   | Layout 4 | `42fe6ee6403c`  |
| 3454   | Layout 4 | `42fe6ee6403c`  |
| 3444   | Layout 4 | `42fe6ee6403c`  |
| 3435   | Layout 4 | `42fe6ee6403c`  |
| 3426   | Layout 4 | `42fe6ee6403c`  |
| 3418   | Layout 4 | `42fe6ee6403c`  |
| 3412   | Layout 4 | `42fe6ee6403c`  |
| 3402   | Layout 4 | `42fe6ee6403c`  |
| 3396   | Layout 4 | `42fe6ee6403c`  |
| 3387   | Layout 4 | `42fe6ee6403c`  |
| 3381   | Layout 4 | `42fe6ee6403c`  |
| 3373   | Layout 4 | `42fe6ee6403c`  |
| 3364   | Layout 4 | `42fe6ee6403c`  |
| 3356   | Layout 4 | `42fe6ee6403c`  |
| 3349   | Layout 4 | `42fe6ee6403c`  |
| 3342   | Layout 4 | `42fe6ee6403c`  |
| 3335   | Layout 4 | `42fe6ee6403c`  |
| 3326   | Layout 4 | `42fe6ee6403c`  |
| 3321   | Layout 4 | `42fe6ee6403c`  |
| 3314   | Layout 4 | `42fe6ee6403c`  |
| 3303   | Layout 4 | `42fe6ee6403c`  |
| 3302   | Layout 4 | `42fe6ee6403c`  |
| 3293   | Layout 4 | `42fe6ee6403c`  |
| 3283   | Layout 4 | `42fe6ee6403c`  |
| 3275   | Layout 4 | `42fe6ee6403c`  |
| 3267   | Layout 4 | `42fe6ee6403c`  |
| 3258   | Layout 4 | `42fe6ee6403c`  |
| 3251   | Layout 4 | `42fe6ee6403c`  |
| 3242   | Layout 4 | `42fe6ee6403c`  |
| 3235   | Layout 4 | `42fe6ee6403c`  |
| 3229   | Layout 4 | `42fe6ee6403c`  |
| 3212   | Layout 4 | `42fe6ee6403c`  |
| 3203   | Layout 4 | `42fe6ee6403c`  |
| 3193   | Layout 4 | `42fe6ee6403c`  |
| 3186   | Layout 4 | `42fe6ee6403c`  |
| 3177   | Layout 4 | `42fe6ee6403c`  |
| 3169   | Layout 4 | `42fe6ee6403c`  |
| 3158   | Layout 4 | `42fe6ee6403c`  |
| 3151   | Layout 4 | `42fe6ee6403c`  |
| 3144   | Layout 4 | `42fe6ee6403c`  |
| 3133   | Layout 4 | `42fe6ee6403c`  |
| 3125   | Layout 4 | `42fe6ee6403c`  |
| 3118   | Layout 4 | `42fe6ee6403c`  |
| 3111   | Layout 4 | `42fe6ee6403c`  |
| 3103   | Layout 4 | `42fe6ee6403c`  |
| 3095   | Layout 4 | `42fe6ee6403c`  |
| 3086   | Layout 4 | `42fe6ee6403c`  |
| 3072   | Layout 4 | `42fe6ee6403c`  |
| 3062   | Layout 4 | `42fe6ee6403c`  |
| 3052   | Layout 4 | `42fe6ee6403c`  |
| 3045   | Layout 4 | `42fe6ee6403c`  |
| 3037   | Layout 4 | `42fe6ee6403c`  |
| 3030   | Layout 4 | `42fe6ee6403c`  |
| 3021   | Layout 4 | `42fe6ee6403c`  |
| 3012   | Layout 4 | `42fe6ee6403c`  |
| 3002   | Layout 4 | `42fe6ee6403c`  |
| 2995   | Layout 4 | `42fe6ee6403c`  |
| 2987   | Layout 4 | `42fe6ee6403c`  |
| 2978   | Layout 5 | `42fe6ee6403c`  |
| 2970   | Layout 5 | `42fe6ee6403c`  |
| 2959   | Layout 5 | `42fe6ee6403c`  |
| 2951   | Layout 4 | `42fe6ee6403c`  |
| 2942   | Layout 4 | `42fe6ee6403c`  |
| 2935   | Layout 4 | `42fe6ee6403c`  |
| 2932   | Layout 4 | `42fe6ee6403c`  |
| 2923   | Layout 4 | `42fe6ee6403c`  |
| 2919   | Layout 4 | `42fe6ee6403c`  |
| 2907   | Layout 4 | `42fe6ee6403c`  |
| 2900   | Layout 4 | `42fe6ee6403c`  |
| 2891   | Layout 4 | `42fe6ee6403c`  |
| 2882   | Layout 4 | `42fe6ee6403c`  |
| 2872   | Layout 4 | `42fe6ee6403c`  |
| 2863   | Layout 4 | `42fe6ee6403c`  |
| 2855   | Layout 4 | `42fe6ee6403c`  |
| 2849   | Layout 4 | `42fe6ee6403c`  |
| 2844   | Layout 4 | `42fe6ee6403c`  |
| 2834   | Layout 4 | `42fe6ee6403c`  |
| 2825   | Layout 4 | `42fe6ee6403c`  |
| 2819   | Layout 4 | `42fe6ee6403c`  |
| 2811   | Layout 4 | `42fe6ee6403c`  |
| 2803   | Layout 4 | `42fe6ee6403c`  |
| 2794   | Layout 4 | `42fe6ee6403c`  |
| 2783   | Layout 4 | `42fe6ee6403c`  |
| 2774   | Layout 4 | `42fe6ee6403c`  |
| 2765   | Layout 4 | `42fe6ee6403c`  |
| 2756   | Layout 4 | `42fe6ee6403c`  |
| 2750   | Layout 4 | `42fe6ee6403c`  |
| 2743   | Layout 4 | `42fe6ee6403c`  |
| 2736   | Layout 4 | `42fe6ee6403c`  |
| 2726   | Layout 4 | `42fe6ee6403c`  |
| 2717   | Layout 4 | `42fe6ee6403c`  |
| 2709   | Layout 4 | `42fe6ee6403c`  |
| 2703   | Layout 4 | `42fe6ee6403c`  |
| 2695   | Layout 4 | `42fe6ee6403c`  |
| 2684   | Layout 4 | `42fe6ee6403c`  |
| 2672   | Layout 4 | `42fe6ee6403c`  |
| 2665   | Layout 4 | `42fe6ee6403c`  |
| 2657   | Layout 4 | `42fe6ee6403c`  |
| 2649   | Layout 4 | `42fe6ee6403c`  |
| 2644   | Layout 4 | `42fe6ee6403c`  |
| 2637   | Layout 4 | `42fe6ee6403c`  |
| 2629   | Layout 4 | `42fe6ee6403c`  |
| 2619   | Layout 4 | `42fe6ee6403c`  |
| 2612   | Layout 4 | `42fe6ee6403c`  |
| 2606   | Layout 4 | `42fe6ee6403c`  |
| 2602   | Layout 4 | `42fe6ee6403c`  |
| 2601   | Layout 4 | `42fe6ee6403c`  |
| 2592   | Layout 4 | `42fe6ee6403c`  |
| 2583   | Layout 4 | `42fe6ee6403c`  |
| 2575   | Layout 4 | `42fe6ee6403c`  |
| 2567   | Layout 4 | `42fe6ee6403c`  |
| 2560   | Layout 4 | `42fe6ee6403c`  |
| 2553   | Layout 4 | `42fe6ee6403c`  |
| 2545   | Layout 4 | `42fe6ee6403c`  |
| 2538   | Layout 4 | `42fe6ee6403c`  |
| 2529   | Layout 4 | `42fe6ee6403c`  |
| 2519   | Layout 4 | `42fe6ee6403c`  |
| 2513   | Layout 4 | `42fe6ee6403c`  |
| 2510   | Layout 4 | `42fe6ee6403c`  |
| 2507   | Layout 4 | `42fe6ee6403c`  |
| 2503   | Layout 4 | `42fe6ee6403c`  |
| 2498   | Layout 4 | `42fe6ee6403c`  |
| 2492   | Layout 4 | `42fe6ee6403c`  |
| 2487   | Layout 4 | `42fe6ee6403c`  |
| 2480   | Layout 4 | `42fe6ee6403c`  |
| 2474   | Layout 4 | `42fe6ee6403c`  |
| 2468   | Layout 4 | `42fe6ee6403c`  |
| 2460   | Layout 4 | `42fe6ee6403c`  |
| 2453   | Layout 4 | `42fe6ee6403c`  |
| 2444   | Layout 4 | `42fe6ee6403c`  |
| 2438   | Layout 4 | `42fe6ee6403c`  |
| 2434   | Layout 4 | `42fe6ee6403c`  |
| 2429   | Layout 4 | `42fe6ee6403c`  |
| 2421   | Layout 4 | `42fe6ee6403c`  |
| 2414   | Layout 4 | `42fe6ee6403c`  |
| 2407   | Layout 4 | `42fe6ee6403c`  |
| 2401   | Layout 4 | `42fe6ee6403c`  |
| 2397   | Layout 4 | `42fe6ee6403c`  |
| 2393   | Layout 4 | `42fe6ee6403c`  |
| 2384   | Layout 4 | `42fe6ee6403c`  |
| 2378   | Layout 4 | `42fe6ee6403c`  |
| 2372   | Layout 4 | `42fe6ee6403c`  |
| 2358   | Layout 4 | `42fe6ee6403c`  |
| 2352   | Layout 4 | `42fe6ee6403c`  |
| 2347   | Layout 4 | `42fe6ee6403c`  |
| 2343   | Layout 4 | `42fe6ee6403c`  |
| 2335   | Layout 4 | `42fe6ee6403c`  |
| 2327   | Layout 4 | `42fe6ee6403c`  |
| 2324   | Layout 4 | `42fe6ee6403c`  |
| 2319   | Layout 4 | `42fe6ee6403c`  |
| 2313   | Layout 4 | `42fe6ee6403c`  |
| 2308   | Layout 4 | `42fe6ee6403c`  |
| 2302   | Layout 4 | `42fe6ee6403c`  |
| 2295   | Layout 4 | `42fe6ee6403c`  |
| 2290   | Layout 4 | `42fe6ee6403c`  |
| 2284   | Layout 4 | `42fe6ee6403c`  |
| 2276   | Layout 4 | `42fe6ee6403c`  |
| 2269   | Layout 4 | `42fe6ee6403c`  |
| 2259   | Layout 4 | `42fe6ee6403c`  |
| 2250   | Layout 4 | `42fe6ee6403c`  |
| 2243   | Layout 4 | `42fe6ee6403c`  |
| 2235   | Layout 4 | `42fe6ee6403c`  |
| 2229   | Layout 4 | `42fe6ee6403c`  |
| 2224   | Layout 4 | `42fe6ee6403c`  |
| 2218   | Layout 4 | `42fe6ee6403c`  |
| 2215   | Layout 4 | `42fe6ee6403c`  |
| 2207   | Layout 4 | `42fe6ee6403c`  |
| 2203   | Layout 4 | `42fe6ee6403c`  |
| 2196   | Layout 4 | `42fe6ee6403c`  |
| 2192   | Layout 4 | `42fe6ee6403c`  |
| 2189   | Layout 4 | `42fe6ee6403c`  |
| 2183   | Layout 4 | `42fe6ee6403c`  |
| 2179   | Layout 4 | `42fe6ee6403c`  |
| 2171   | Layout 4 | `42fe6ee6403c`  |
| 2163   | Layout 4 | `42fe6ee6403c`  |
| 2156   | Layout 4 | `42fe6ee6403c`  |
| 2151   | Layout 4 | `42fe6ee6403c`  |
| 2147   | Layout 4 | `42fe6ee6403c`  |
| 2142   | Layout 4 | `42fe6ee6403c`  |
| 2138   | Layout 4 | `42fe6ee6403c`  |
| 2134   | Layout 4 | `42fe6ee6403c`  |
| 2130   | Layout 4 | `42fe6ee6403c`  |
| 2122   | Layout 4 | `42fe6ee6403c`  |
| 2107   | Layout 4 | `42fe6ee6403c`  |
| 2098   | Layout 4 | `42fe6ee6403c`  |
| 2089   | Layout 4 | `42fe6ee6403c`  |
| 2081   | Layout 4 | `42fe6ee6403c`  |
| 2073   | Layout 4 | `42fe6ee6403c`  |
| 2067   | Layout 4 | `42fe6ee6403c`  |
| 2063   | Layout 4 | `42fe6ee6403c`  |
| 2059   | Layout 4 | `42fe6ee6403c`  |
| 2052   | Layout 4 | `42fe6ee6403c`  |
| 2044   | Layout 4 | `42fe6ee6403c`  |
| 2039   | Layout 4 | `42fe6ee6403c`  |
| 2032   | Layout 4 | `42fe6ee6403c`  |
| 2025   | Layout 4 | `42fe6ee6403c`  |
| 2011   | Layout 4 | `42fe6ee6403c`  |
| 2005   | Layout 4 | `42fe6ee6403c`  |
| 2000   | Layout 4 | `42fe6ee6403c`  |
| 1996   | Layout 4 | `42fe6ee6403c`  |
| 1991   | Layout 4 | `42fe6ee6403c`  |
| 1985   | Layout 4 | `42fe6ee6403c`  |
| 1980   | Layout 4 | `42fe6ee6403c`  |
| 1969   | Layout 4 | `42fe6ee6403c`  |
| 1964   | Layout 4 | `42fe6ee6403c`  |
| 1958   | Layout 4 | `42fe6ee6403c`  |
| 1950   | Layout 4 | `42fe6ee6403c`  |
| 1945   | Layout 4 | `42fe6ee6403c`  |
| 1937   | Layout 4 | `42fe6ee6403c`  |
| 1933   | Layout 4 | `42fe6ee6403c`  |
| 1927   | Layout 4 | `42fe6ee6403c`  |
| 1921   | Layout 4 | `42fe6ee6403c`  |
| 1914   | Layout 4 | `42fe6ee6403c`  |
| 1908   | Layout 4 | `42fe6ee6403c`  |
| 1897   | Layout 4 | `42fe6ee6403c`  |
| 1892   | Layout 4 | `42fe6ee6403c`  |
| 1886   | Layout 4 | `42fe6ee6403c`  |
| 1881   | Layout 4 | `42fe6ee6403c`  |
| 1871   | Layout 4 | `42fe6ee6403c`  |
| 1866   | Layout 4 | `42fe6ee6403c`  |
| 1862   | Layout 4 | `42fe6ee6403c`  |
| 1854   | Layout 4 | `42fe6ee6403c`  |
| 1846   | Layout 4 | `42fe6ee6403c`  |
| 1838   | Layout 4 | `42fe6ee6403c`  |
| 1832   | Layout 4 | `42fe6ee6403c`  |
| 1826   | Layout 4 | `42fe6ee6403c`  |
| 1822   | Layout 4 | `42fe6ee6403c`  |
| 1818   | Layout 4 | `42fe6ee6403c`  |
| 1804   | Layout 4 | `42fe6ee6403c`  |
| 1794   | Layout 4 | `42fe6ee6403c`  |
| 1790   | Layout 4 | `42fe6ee6403c`  |
| 1784   | Layout 4 | `42fe6ee6403c`  |
| 1774   | Layout 3 | `42fe6ee6403c`  |
| 1771   | Layout 3 | `42fe6ee6403c`  |
| 1762   | Layout 3 | `42fe6ee6403c`  |
| 1759   | Layout 3 | `42fe6ee6403c`  |
| 1754   | Layout 3 | `42fe6ee6403c`  |
| 1749   | Layout 3 | `42fe6ee6403c`  |
| 1743   | Layout 3 | `42fe6ee6403c`  |
| 1737   | Layout 3 | `42fe6ee6403c`  |
| 1731   | Layout 3 | `42fe6ee6403c`  |
| 1725   | Layout 3 | `42fe6ee6403c`  |
| 1717   | Layout 3 | `42fe6ee6403c`  |
| 1710   | Layout 3 | `42fe6ee6403c`  |
| 1704   | Layout 3 | `42fe6ee6403c`  |
| 1698   | Layout 3 | `42fe6ee6403c`  |
| 1690   | Layout 3 | `42fe6ee6403c`  |
| 1685   | Layout 3 | `42fe6ee6403c`  |
| 1680   | Layout 3 | `42fe6ee6403c`  |
| 1674   | Layout 3 | `42fe6ee6403c`  |
| 1668   | Layout 3 | `42fe6ee6403c`  |
| 1659   | Layout 3 | `42fe6ee6403c`  |
| 1649   | Layout 3 | `42fe6ee6403c`  |
| 1642   | Layout 3 | `42fe6ee6403c`  |
| 1636   | Layout 3 | `42fe6ee6403c`  |
| 1628   | Layout 3 | `42fe6ee6403c`  |
| 1622   | Layout 3 | `42fe6ee6403c`  |
| 1614   | Layout 3 | `42fe6ee6403c`  |
| 1608   | Layout 3 | `42fe6ee6403c`  |
| 1602   | Layout 3 | `42fe6ee6403c`  |
| 1598   | Layout 3 | `42fe6ee6403c`  |
| 1594   | Layout 3 | `42fe6ee6403c`  |
| 1590   | Layout 3 | `42fe6ee6403c`  |
| 1587   | Layout 3 | `42fe6ee6403c`  |
| 1584   | Layout 3 | `42fe6ee6403c`  |
| 1579   | Layout 3 | `42fe6ee6403c`  |
| 1572   | Layout 3 | `42fe6ee6403c`  |
| 1565   | Layout 3 | `42fe6ee6403c`  |
| 1559   | Layout 3 | `42fe6ee6403c`  |
| 1554   | Layout 3 | `42fe6ee6403c`  |
| 1547   | Layout 3 | `42fe6ee6403c`  |
| 1537   | Layout 3 | `42fe6ee6403c`  |
| 1529   | Layout 3 | `42fe6ee6403c`  |
| 1524   | Layout 3 | `42fe6ee6403c`  |
| 1519   | Layout 3 | `42fe6ee6403c`  |
| 1509   | Layout 3 | `42fe6ee6403c`  |
| 1506   | Layout 3 | `42fe6ee6403c`  |
| 1504   | Layout 3 | `42fe6ee6403c`  |
| 1500   | Layout 3 | `42fe6ee6403c`  |
| 1493   | Layout 3 | `42fe6ee6403c`  |
| 1489   | Layout 3 | `42fe6ee6403c`  |
| 1485   | Layout 3 | `42fe6ee6403c`  |
| 1481   | Layout 3 | `42fe6ee6403c`  |
| 1474   | Layout 3 | `42fe6ee6403c`  |
| 1466   | Layout 3 | `42fe6ee6403c`  |
| 1462   | Layout 3 | `42fe6ee6403c`  |
| 1459   | Layout 3 | `42fe6ee6403c`  |
| 1453   | Layout 3 | `42fe6ee6403c`  |
| 1450   | Layout 3 | `42fe6ee6403c`  |
| 1445   | Layout 3 | `42fe6ee6403c`  |
| 1439   | Layout 3 | `42fe6ee6403c`  |
| 1433   | Layout 3 | `42fe6ee6403c`  |
| 1430   | Layout 3 | `42fe6ee6403c`  |
| 1426   | Layout 3 | `42fe6ee6403c`  |
| 1421   | Layout 3 | `42fe6ee6403c`  |
| 1417   | Layout 3 | `42fe6ee6403c`  |
| 1416   | Layout 3 | `42fe6ee6403c`  |
| 1409   | Layout 3 | `42fe6ee6403c`  |
| 1405   | Layout 3 | `42fe6ee6403c`  |
| 1401   | Layout 3 | `42fe6ee6403c`  |
| 1396   | Layout 3 | `42fe6ee6403c`  |
| 1391   | Layout 3 | `42fe6ee6403c`  |
| 1390   | Layout 3 | `42fe6ee6403c`  |
| 1386   | Layout 3 | `42fe6ee6403c`  |
| 1381   | Layout 3 | `42fe6ee6403c`  |
| 1379   | Layout 3 | `42fe6ee6403c`  |
| 1372   | Layout 3 | `42fe6ee6403c`  |
| 1366   | Layout 3 | `42fe6ee6403c`  |
| 1364   | Layout 3 | `42fe6ee6403c`  |
| 1363   | Layout 3 | `42fe6ee6403c`  |
| 1360   | Layout 3 | `42fe6ee6403c`  |
| 1358   | Layout 3 | `42fe6ee6403c`  |
| 1355   | Layout 3 | `42fe6ee6403c`  |
| 1351   | Layout 3 | `42fe6ee6403c`  |
| 1348   | Layout 3 | `42fe6ee6403c`  |
| 1346   | Layout 3 | `42fe6ee6403c`  |
| 1341   | Layout 2 | `42fe6ee6403c`  |
| 1340   | Layout 2 | `42fe6ee6403c`  |
| 1338   | Layout 2 | `42fe6ee6403c`  |
| 1335   | Layout 2 | `42fe6ee6403c`  |
| 1333   | Layout 2 | `42fe6ee6403c`  |
| 1329   | Layout 2 | `42fe6ee6403c`  |
| 1327   | Layout 2 | `42fe6ee6403c`  |
| 1324   | Layout 2 | `42fe6ee6403c`  |
| 1321   | Layout 2 | `42fe6ee6403c`  |
| 1319   | Layout 2 | `42fe6ee6403c`  |
| 1318   | Layout 2 | `42fe6ee6403c`  |
| 1316   | Layout 2 | `42fe6ee6403c`  |
| 1313   | Layout 2 | `42fe6ee6403c`  |
| 1311   | Layout 2 | `42fe6ee6403c`  |
| 1309   | Layout 2 | `42fe6ee6403c`  |
| 1304   | Layout 2 | `42fe6ee6403c`  |
| 1292   | Layout 2 | `42fe6ee6403c`  |
| 1286   | Layout 2 | `42fe6ee6403c`  |
| 1280   | Layout 2 | `42fe6ee6403c`  |
| 1276   | Layout 2 | `42fe6ee6403c`  |
| 1267   | Layout 2 | `42fe6ee6403c`  |
| 1261   | Layout 2 | `42fe6ee6403c`  |
| 1256   | Layout 2 | `42fe6ee6403c`  |
| 1250   | Layout 2 | `42fe6ee6403c`  |
| 1246   | Layout 2 | `42fe6ee6403c`  |
| 1239   | Layout 2 | `42fe6ee6403c`  |
| 1230   | Layout 2 | `42fe6ee6403c`  |
| 1226   | Layout 2 | `42fe6ee6403c`  |
| 1220   | Layout 2 | `42fe6ee6403c`  |
| 1217   | Layout 2 | `42fe6ee6403c`  |
| 1211   | Layout 1 | `42fe6ee6403c`  |
| 1210   | Layout 1 | `42fe6ee6403c`  |
| 1208   | No file  | `42fe6ee6403c`  |
| 1203   | No file  | `42fe6ee6403c`  |
| 1197   | No file  | `42fe6ee6403c`  |
| 1194   | No file  | `42fe6ee6403c`  |
| 1192   | No file  | `42fe6ee6403c`  |
| 1187   | No file  | `42fe6ee6403c`  |
| 1183   | No file  | `42fe6ee6403c`  |
| 1177   | No file  | `42fe6ee6403c`  |
| 1173   | No file  | `42fe6ee6403c`  |
| 1167   | No file  | `42fe6ee6403c`  |
| 1164   | No file  | `42fe6ee6403c`  |
| 1156   | No file  | `42fe6ee6403c`  |
| 1149   | No file  | `42fe6ee6403c`  |
| 1144   | No file  | `42fe6ee6403c`  |
| 1137   | No file  | `42fe6ee6403c`  |
| 1132   | No file  | `42fe6ee6403c`  |
| 1127   | No file  | `42fe6ee6403c`  |
| 1122   | No file  | `42fe6ee6403c`  |
| 1118   | No file  | `42fe6ee6403c`  |
| 1114   | No file  | `42fe6ee6403c`  |
| 1109   | No file  | `42fe6ee6403c`  |
| 1102   | No file  | `42fe6ee6403c`  |
| 1096   | No file  | `42fe6ee6403c`  |
| 1088   | No file  | `42fe6ee6403c`  |
| 1081   | No file  | `42fe6ee6403c`  |
| 1076   | No file  | `42fe6ee6403c`  |
| 1069   | No file  | `42fe6ee6403c`  |
| 1064   | No file  | `42fe6ee6403c`  |
| 1058   | No file  | `42fe6ee6403c`  |
| 1051   | No file  | `42fe6ee6403c`  |
| 1044   | No file  | `42fe6ee6403c`  |
| 1036   | No file  | `42fe6ee6403c`  |
| 1026   | No file  | `42fe6ee6403c`  |
| 1016   | No file  | `42fe6ee6403c`  |
| 1009   | No file  | `42fe6ee6403c`  |
| 1005   | No file  | `42fe6ee6403c`  |
| 1000   | No file  | `42fe6ee6403c`  |
| 998    | No file  | `42fe6ee6403c`  |
| 990    | No file  | `42fe6ee6403c`  |
| 979    | No file  | `42fe6ee6403c`  |
| 972    | No file  | `42fe6ee6403c`  |
| 963    | No file  | `42fe6ee6403c`  |
| 955    | No file  | `42fe6ee6403c`  |
| 946    | No file  | `42fe6ee6403c`  |
| 938    | No file  | `42fe6ee6403c`  |
| 927    | No file  | `42fe6ee6403c`  |
| 911    | No file  | `42fe6ee6403c`  |
| 904    | No file  | `42fe6ee6403c`  |
| 899    | No file  | `42fe6ee6403c`  |
| 894    | No file  | `42fe6ee6403c`  |
| 885    | No file  | `42fe6ee6403c`  |
| 879    | No file  | `42fe6ee6403c`  |
| 872    | No file  | `42fe6ee6403c`  |
| 864    | No file  | `42fe6ee6403c`  |
| 855    | No file  | `42fe6ee6403c`  |
| 853    | No file  | `42fe6ee6403c`  |
| 845    | No file  | `42fe6ee6403c`  |
| 837    | No file  | `42fe6ee6403c`  |
| 829    | No file  | `42fe6ee6403c`  |
| 822    | No file  | `42fe6ee6403c`  |
| 814    | No file  | `42fe6ee6403c`  |
| 805    | No file  | `42fe6ee6403c`  |
| 794    | No file  | `42fe6ee6403c`  |
| 787    | No file  | `42fe6ee6403c`  |
| 780    | No file  | `42fe6ee6403c`  |
| 771    | No file  | `42fe6ee6403c`  |
| 760    | No file  | `42fe6ee6403c`  |
| 748    | No file  | `42fe6ee6403c`  |
| 741    | No file  | `42fe6ee6403c`  |
| 736    | No file  | `42fe6ee6403c`  |
| 731    | No file  | `42fe6ee6403c`  |
| 723    | No file  | `42fe6ee6403c`  |
| 711    | No file  | `42fe6ee6403c`  |
| 707    | No file  | `42fe6ee6403c`  |
| 697    | No file  | `42fe6ee6403c`  |
| 689    | No file  | `42fe6ee6403c`  |
| 683    | No file  | `42fe6ee6403c`  |
| 678    | No file  | `42fe6ee6403c`  |
| 670    | No file  | `42fe6ee6403c`  |
| 661    | No file  | `42fe6ee6403c`  |
| 656    | No file  | `42fe6ee6403c`  |
| 652    | No file  | `42fe6ee6403c`  |
| 643    | No file  | `42fe6ee6403c`  |
| 637    | No file  | `42fe6ee6403c`  |
| 630    | No file  | `42fe6ee6403c`  |
| 627    | No file  | `42fe6ee6403c`  |
| 621    | No file  | `42fe6ee6403c`  |
| 617    | No file  | `42fe6ee6403c`  |
| 615    | No file  | `42fe6ee6403c`  |
| 606    | No file  | `42fe6ee6403c`  |
| 599    | No file  | `42fe6ee6403c`  |
| 592    | No file  | `42fe6ee6403c`  |
| 586    | No file  | `42fe6ee6403c`  |
| 577    | No file  | `42fe6ee6403c`  |
| 569    | No file  | `42fe6ee6403c`  |
| 561    | No file  | `42fe6ee6403c`  |
| 554    | No file  | `42fe6ee6403c`  |
| 542    | No file  | `42fe6ee6403c`  |
| 532    | No file  | `42fe6ee6403c`  |
| 531    | No file  | `42fe6ee6403c`  |
| 526    | No file  | `42fe6ee6403c`  |
| 521    | No file  | `42fe6ee6403c`  |
| 517    | No file  | `42fe6ee6403c`  |
| 510    | No file  | `42fe6ee6403c`  |
| 508    | No file  | `42fe6ee6403c`  |
| 504    | No file  | `42fe6ee6403c`  |
| 497    | No file  | `42fe6ee6403c`  |
| 491    | No file  | `42fe6ee6403c`  |
| 485    | No file  | `42fe6ee6403c`  |
| 478    | No file  | `42fe6ee6403c`  |
| 472    | No file  | `42fe6ee6403c`  |
| 466    | No file  | `42fe6ee6403c`  |
| 457    | No file  | `42fe6ee6403c`  |
| 452    | No file  | `42fe6ee6403c`  |
| 449    | No file  | `42fe6ee6403c`  |
| 435    | No file  | `42fe6ee6403c`  |

<!-- versions:end -->

## Companion Files

| File                       | Required | Role                                                  |
| -------------------------- | -------- | ----------------------------------------------------- |
| `detail_dialogoffset.dbss` | Required | Maps each dialog key to its record offset and size    |
| `languagedata_*.loc`       | Optional | The dialog text in the user's language (type `39`, see Localization) and character names (type `6`) |

All multi-byte values are little-endian. [base_dialog.dbss](base_dialog_dbss.md) holds the same 59,776 keys in the same order with a short base record each (display name and short lines).

## Layout 6

A dialog key is a u32 character ID and a u32 dialog index in the offset file and
before a record, and a u32 and a u16 inside it. Every option has a quest key, and a record ends with
one more name. The parser packs the character ID and the dialog index into
`dialog_index << 16 | character_id`, which LOC type 39 of client 3561 still uses.

All 60,028 records of client 3561 end exactly at their index size.

### File Layout

| Offset  | Type          | Field   | Notes                                                        |
| ------- | ------------- | ------- | ------------------------------------------------------------ |
| `+0x00` | u32           | count   | Number of records; matches the offset file                   |
| `+0x04` | Record[count] | records | Each record is preceded by a repeated copy of its key; see Record |

The records tile the file: every record starts 8 bytes after the previous one ends (the repeated key), the first at `12`, and the last ends at end of file.

Strings are a `u64` count followed by that many units: UTF-16LE for text and scripts, single-byte ASCII for the two internal names. There is no terminator.

### Record (variable: 8 bytes + dialog record)

| Offset  | Type          | Field      | Notes                                                       |
| ------- | ------------- | ---------- | ----------------------------------------------------------- |
| `+0x00` | u32           | character_id_prefix | Repeated copy of the index row's `character_id` |
| `+0x04` | u32 | dialog_index_prefix | Repeated copy of the index row's `dialog_index` |
| `+0x08` | Dialog Record | dialog     | `size` bytes; the index row's `offset` points at this field |

### Dialog Record (variable: 64 bytes + text and lists)

| Offset                | Type                                    | Field              | Notes |
| --------------------- | --------------------------------------- | ------------------ | ----- |
| `+0x00`               | u32                                     | character_id       | Same as in the index row |
| `+0x04` | u16 | dialog_index | Same as in the index row, a u16 here |
| `+0x06`               | u16                                     | text_id            | LOC text ID of the greeting and its lines, see Localization; `1` on 3,193 records. Increases with the dialog index inside a character (`1233`, `1235`, `1238`, ...) |
| `+0x08`               | str8                                    | main_scene         | Camera scene of the dialog, e.g. `Martina`, `IgorBartali1`, `Social_Low_Front_01`. Empty on 7,071 records (client 3561) |
| `main_scene+0x00`     | str8                                    | func_scene         | A second scene name, `FuncScene` in the sheet. Set on 325 records (client 3561): `Social_*` names, and the text `2,0` on 101, which looks like a `default_voice` cell in the wrong column |
| `func_scene+0x00`     | str16                                   | greeting           | The NPC's opening line, Korean |
| `greeting+0x00`       | u32                                     | line_count         | Extra greeting lines that follow; `0` on all but 136 records |
| `greeting+0x04`       | Greeting Line[line_count]               | lines              | See Greeting Line |
| `lines+0x00`          | u32                                     | option_count       | `0` on 49,710 records; up to 1,522 (`0x0001AE99`, Dorin Morgrim) |
| `lines+0x04`          | Option[option_count]                    | options            | 36,276 options in all |
| `options+0x00`        | u32                                     | conditional_count  | Conditional greetings that follow; `0` on 55,202 records |
| `options+0x04`        | Conditional Greeting[conditional_count] | conditionals       | See Conditional Greeting |
| `conditionals+0x00`   | u64                                     | default_voice_count | `2` or `0` |
| `conditionals+0x08`   | u16[default_voice_count]                | default_voice      | Two numbers, `DefaultVoice` in the sheet (a cell such as `2,0`). `2, 0` on 57,635 records, empty on 2,389, `2, 1` on 3 and `2, 9` on 1 (client 3561) |
| `default_voice+0x00`  | u32                                     | text_no            | Row of the record's texts in the client's split translation file `Head_LanguageData_*.dbss` (LOC type 39), `0` = no row. One leftover value per file, not a row. See [Text Number](#text-number). `0x473819D0` on every record of client 3561 |
| `default_voice+0x04` | str8 | unknown_name_3 | `Combine_Etc_DialogueNpc_01_06` and `_07` on one record each, empty on the rest. The record ends here |

### Greeting Line (variable: 9 bytes + text)

| Offset  | Type  | Field         | Notes |
| ------- | ----- | ------------- | ----- |
| `+0x00` | u8    | contents_type | The NPC function the line belongs to, a client `CppEnums.ContentsType` value (see Notes); `2` (`Contents_Shop`) on 120 of 197 lines (client 3458), otherwise `3` to `39` |
| `+0x01` | str16 | text          | Korean |

### Option (variable: 42 bytes + text)

| Offset           | Type  | Field              | Notes |
| ---------------- | ----- | ------------------ | ----- |
| `+0x00`          | str16 | condition          | Client script that must hold for the option to show, e.g. `!getitemcount(3001,0)>0;`; may be empty |
| `condition+0x00` | str16 | title              | Korean option label; many start with a bracketed category such as `[교환]` (exchange) or `[대여]` (lease) |
| `title+0x00`     | u32   | dialog_button_type | A client `CppEnums.DialogButtonType` value, `0` to `7`, or `99`; see Notes |
| `title+0x04`     | str16 | text               | The NPC's answer, Korean |
| `text+0x00`      | str16 | action             | Client script run when the option is picked, e.g. `buyItemByPoint(58010,0,1,5,3)`; may be empty |
| `action+0x00`    | u16   | text_id            | LOC text ID of the title and text, see Localization |
| `action+0x02` | u32 | quest_key | Packed ID (`quest_id << 16 \| quest_chain_id`) of the quest the option belongs to, `0` without one. Set on 19,133 options, every one a `quest.dbss` quest (client 3561) |

### Conditional Greeting (variable: 18 bytes + text)

| Offset           | Type  | Field     | Notes |
| ---------------- | ----- | --------- | ----- |
| `+0x00`          | str16 | condition | E.g. `clearquest(8541,3);` or `checkclass(20);` |
| `condition+0x00` | str16 | text      | Korean |
| `text+0x00`      | u16   | text_id   | LOC text ID of the text, see Localization |

### `detail_dialogoffset.dbss`

| Offset              | Type             | Field        | Notes                                        |
| ------------------- | ---------------- | ------------ | -------------------------------------------- |
| `+0x00`             | char[4]          | magic        | `PABR`                                       |
| `+0x04`             | u32              | count        | Number of index rows; `59776` in client 3458 |
| `+0x08`             | Index Row[count] | rows         | See Index Row                                |
| `rows+0x00`         | String Table     | string_table | See String Table                             |
| `string_table+0x00` | u32              | rows_end     | End offset of the rows (`8 + 16 * count`)    |
| `string_table+0x04` | u32              | zero         | Always `0`                                   |

### Index Row (16 bytes)

| Offset  | Type | Field  | Notes                                             |
| ------- | ---- | ------ | ------------------------------------------------- |
| `+0x00` | u32  | character_id | Character ID, a `characterstatic.dbss` key |
| `+0x04` | u32 | dialog_index | The dialog of that character |
| `+0x08` | u32  | offset | Byte offset of the record in `detail_dialog.dbss` |
| `+0x0C` | u32  | size   | Record size in bytes                              |

### String Table (variable: 4 bytes + strings)

The 12-byte trailer of the offset file is an empty PABR string table, the end offset of the rows and `zero`.

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 5

Clients 2959 to 2978 only. The key is one u32, `dialog_index << 16 |
character_id`, in all three places, and an option has no `quest_key`. Every
`text_id` is a u32 on these three clients. Clients 2951 and 2987 have the u16 of
Layout 4. The records end with `text_no`.

### Record (variable: 4 bytes + dialog record)

| Offset  | Type          | Field      | Notes                                                       |
| ------- | ------------- | ---------- | ----------------------------------------------------------- |
| `+0x00` | u32           | key_prefix | |
| `+0x04` | Dialog Record | dialog | |

### Dialog Record (variable: 56 bytes + text and lists)

| Offset                | Type                                    | Field              | Notes |
| --------------------- | --------------------------------------- | ------------------ | ----- |
| `+0x00`               | u32                                     | key | |
| `+0x04`               | u32                                     | text_id | |
| `+0x08`               | str8                                    | main_scene | |
| `main_scene+0x00`     | str8                                    | func_scene | |
| `func_scene+0x00`     | str16                                   | greeting | |
| `greeting+0x00`       | u32                                     | line_count | |
| `greeting+0x04`       | Greeting Line[line_count]               | lines |  |
| `lines+0x00`          | u32                                     | option_count | |
| `lines+0x04`          | Option[option_count]                    | options | |
| `options+0x00`        | u32                                     | conditional_count | |
| `options+0x04`        | Conditional Greeting[conditional_count] | conditionals | |
| `conditionals+0x00`   | u64                                     | default_voice_count | |
| `conditionals+0x08`   | u16[default_voice_count]                | default_voice | |
| `default_voice+0x00`  | u32                                     | text_no | |

### Option (variable: 40 bytes + text)

| Offset           | Type  | Field              | Notes |
| ---------------- | ----- | ------------------ | ----- |
| `+0x00`          | str16 | condition | |
| `condition+0x00` | str16 | title | |
| `title+0x00`     | u32   | dialog_button_type | |
| `title+0x04`     | str16 | text | |
| `text+0x00`      | str16 | action | |
| `action+0x00`    | u32   | text_id | |

### Conditional Greeting (variable: 20 bytes + text)

| Offset           | Type  | Field     | Notes |
| ---------------- | ----- | --------- | ----- |
| `+0x00`          | str16 | condition | |
| `condition+0x00` | str16 | text | |
| `text+0x00`      | u32   | text_id | |

### Index Row (12 bytes)

| Offset  | Type | Field  | Notes                                             |
| ------- | ---- | ------ | ------------------------------------------------- |
| `+0x00` | u32  | key | |
| `+0x04` | u32  | offset | |
| `+0x08` | u32  | size | |

## Layout 4

Every `text_id` is a u16.

### Dialog Record (variable: 54 bytes + text and lists)

| Offset                | Type                                    | Field              | Notes |
| --------------------- | --------------------------------------- | ------------------ | ----- |
| `+0x00`               | u32                                     | key | |
| `+0x04`               | u16                                     | text_id | |
| `+0x06`               | str8                                    | main_scene | |
| `main_scene+0x00`     | str8                                    | func_scene | |
| `func_scene+0x00`     | str16                                   | greeting | |
| `greeting+0x00`       | u32                                     | line_count | |
| `greeting+0x04`       | Greeting Line[line_count]               | lines |  |
| `lines+0x00`          | u32                                     | option_count | |
| `lines+0x04`          | Option[option_count]                    | options | |
| `options+0x00`        | u32                                     | conditional_count | |
| `options+0x04`        | Conditional Greeting[conditional_count] | conditionals | |
| `conditionals+0x00`   | u64                                     | default_voice_count | |
| `conditionals+0x08`   | u16[default_voice_count]                | default_voice | |
| `default_voice+0x00`  | u32                                     | text_no | |

### Option (variable: 38 bytes + text)

| Offset           | Type  | Field              | Notes |
| ---------------- | ----- | ------------------ | ----- |
| `+0x00`          | str16 | condition | |
| `condition+0x00` | str16 | title | |
| `title+0x00`     | u32   | dialog_button_type | |
| `title+0x04`     | str16 | text | |
| `text+0x00`      | str16 | action | |
| `action+0x00`    | u16   | text_id | |

### Conditional Greeting (variable: 18 bytes + text)

| Offset           | Type  | Field     | Notes |
| ---------------- | ----- | --------- | ----- |
| `+0x00`          | str16 | condition | |
| `condition+0x00` | str16 | text | |
| `text+0x00`      | u16   | text_id | |

## Layout 3

The greeting lines store no `contents_type`. Every record has one line per
`CppEnums.ContentsType` value, in that order, and an NPC without a line for a
function has an empty string there.

### Dialog Record (variable: 54 bytes + text and lists)

| Offset                | Type                                    | Field              | Notes |
| --------------------- | --------------------------------------- | ------------------ | ----- |
| `+0x00`               | u32                                     | key | |
| `+0x04`               | u16                                     | text_id | |
| `+0x06`               | str8                                    | main_scene | |
| `main_scene+0x00`     | str8                                    | func_scene | |
| `func_scene+0x00`     | str16                                   | greeting | |
| `greeting+0x00`       | u32                                     | line_count | |
| `greeting+0x04`       | str16[line_count]                       | lines | Line `n` belongs to contents type `n`; `40` lines on client 1346, `47` on client 1774 |
| `lines+0x00`          | u32                                     | option_count | |
| `lines+0x04`          | Option[option_count]                    | options | |
| `options+0x00`        | u32                                     | conditional_count | |
| `options+0x04`        | Conditional Greeting[conditional_count] | conditionals | |
| `conditionals+0x00`   | u64                                     | default_voice_count | |
| `conditionals+0x08`   | u16[default_voice_count]                | default_voice | |
| `default_voice+0x00`  | u32                                     | text_no | |

## Layout 2

No key precedes a record: the records tile the file from `4`, and the index row's
`offset` points at the record start.

### File Layout

| Offset  | Type                 | Field   | Notes |
| ------- | -------------------- | ------- | ----- |
| `+0x00` | u32                  | count   | |
| `+0x04` | Dialog Record[count] | records | The Dialog Record of Layout 3 |

## Layout 1

The record ends with `default_voice`, without `text_no`.

### Dialog Record (variable: 50 bytes + text and lists)

| Offset                | Type                                    | Field              | Notes |
| --------------------- | --------------------------------------- | ------------------ | ----- |
| `+0x00`               | u32                                     | key | |
| `+0x04`               | u16                                     | text_id | |
| `+0x06`               | str8                                    | main_scene | |
| `main_scene+0x00`     | str8                                    | func_scene | |
| `func_scene+0x00`     | str16                                   | greeting | |
| `greeting+0x00`       | u32                                     | line_count | |
| `greeting+0x04`       | str16[line_count]                       | lines |  |
| `lines+0x00`          | u32                                     | option_count | |
| `lines+0x04`          | Option[option_count]                    | options | |
| `options+0x00`        | u32                                     | conditional_count | |
| `options+0x04`        | Conditional Greeting[conditional_count] | conditionals | |
| `conditionals+0x00`   | u64                                     | default_voice_count | |
| `conditionals+0x08`   | u16[default_voice_count]                | default_voice | |

## Text Number

`text_no` belongs to a client that reads its translations from split files: it opens
row `text_no` of `Head_LanguageData_*.dbss` and takes the texts from there (checked in
the game code of client 1784). No sheet column fills it. In this file the value is the
same on all records and changes from build to build: `0x91CF73A0` on client 1784,
`0xFFFFFFFF` on client 2142, `0` on clients 1980 and 3537 and `0x473819D0` on client
3561. It fits no row number, so I read it as memory the build left behind.

## Field Names

`main_scene`, `func_scene` and `default_voice` are the columns `MainScene`,
`FuncScene` and `DefaultVoice` of the `Dialog_Table` sheet of the version 1784
server datasheets. Matched on `Npc` and `DialogIndex` with the first row that
has no `Button`, for all 34,396 dialogs of the official client 1784 file:

| Field           | Column         | Same value (client 1784) |
| --------------- | -------------- | ------------------------ |
| `main_scene`    | `MainScene`    | 34,317 of 34,396         |
| `func_scene`    | `FuncScene`    | 34,383 of 34,396         |
| `default_voice` | `DefaultVoice` | 34,395 of 34,396         |

Earlier versions of this doc called them `internal_name`, `unknown_name_2` and
`unknown_list`, and `text_no` `unknown_end` (`unknown_tail_00` on client 3561).

## Localization

The Korean strings are localized in LOC type `39`, keyed by the record's `key`, a `text_id` and a field (`str_id1 = key`, `str_id2 = text_id`, `str_id3 = 0`, `str_id4 = field`):

| Field | String | Coverage in client 3458 |
| ----: | ------ | ----------------------- |
| `0` | `greeting`, with the record's `text_id` | 59,680 of 59,770 non-empty greetings |
| `1` | The greeting lines, with the record's `text_id`, packed in one string as `function>text;` per line, e.g. `shop>Excellent choice!;` | Records with lines |
| `2` | Option `title`, with the option's `text_id` | 36,117 of 36,276 options |
| `3` | Option `text`, with the option's `text_id` | 36,112 of 36,276 options |
| `4` | Conditional greeting `text`, with its `text_id` | 12,796 of 12,796 |

For Martina Finto (`0x00019C58`), field `0` of text ID `689` reads "It's so lonely here, all by myself... David doesn't...", and option text ID `42` field `2` reads `[Rent] Small Fence`. The function names of field `1` (`shop`, `repair`, `extract`, `weakenItem`, `talk`, `exchange`) name what `contents_type` picks: `2` `shop`, `4` `repair`, `19` `extract`, `33` `weakenItem`, `38` `talk`, `39` `exchange` and the others in Notes.

## Lease Options

A lease is an option whose `action` is `buyItemByPoint(item, 0, 1, 5, cost)`: the item key, `0`, `1`, `5` and the contribution point cost. Client 3458 has 184 lease options on 63 characters, all with `dialog_button_type` `0` (Normal) and titled `[대여] <item>` ("[Lease]"). `npcsimply.bss` repeats the first lease option of 58 of these characters (`lease_item_id`, `lease_cost`, `has_lease_condition`); the file lists all of them, such as the 84 Nesser gear leases of Sahazad Nesser (`45006`), the 25 Kaia weapons of Kanobas (`42152`) and the Small Fence of Wale (`40605`), who has no lease in `npcsimply.bss`. See `npcsimply_bss.md` for the cost check in game.

## Notes

- The key's low 16 bits are a character ID: 49,252 of the 59,776 records resolve to a LOC type `6` name, and 10,153 of the other 10,524 are shared social dialogs (`Social_Low_Front_01` and similar), many on low IDs such as `817` to `864`. The high 16 bits number the dialogs of one character from `0` up; the main NPC dialog is usually index `1` (`0x00019C58` Martina Finto, `0x00019C51` Igor Bartali). 3,788 of 4,569 characters have one record.
- In option and greeting conditions, the first argument of `checkequipitemgroup(group,min,max)` and `checkinventoryitemgroup(group,min,max)` is a group key in [itemequipgroup.bss](../bss/itemequipgroup_bss.md).
- The main dialog's `main_scene` is often the NPC's name plus a digit (`IgorBartali1`, `OttavioFerre1`).
- A greeting can be the tag `{GetRandomText(<name>)}`, which picks a line from the pool of that name in [dialogtext.dbss](dialogtext_dbss.md), e.g. `{GetRandomText(PEDU_47759_1)}`.
- `dialog_button_type` is the client's `CppEnums.DialogButtonType` (`global_define_cpp_enum.luac`), listed in order from `0`: `eDialogButton_Normal`, `_Knowledge`, `_Function`, `_CutScene`, `_Exchange`, `_ExceptExchange`, `_TimeAttack`, `_Sequence`, `_Count`. The data fits that order by the title prefixes and actions: `1` knowledge (지식, `pushknowledge`), `3` cutscenes and videos (회상, 이야기, `showCutScene`, `showVideo`), `4` and `5` exchanges (교환, `ExchangeItem...`), `6` time-limited quests (시간 제한, `resettimeattackquest`) and `7` sequences (`playsequence`). `0` (Normal, 21,252 options on client 3458) and `2` (Function, 4,185) mix quest turn-ins, returns and leases; `99` (options with an empty action) is not in the enum. The dialog list Lua (`panel_dialog_list_all_1.luac`) reads it as `_dialogButtonType`: it starts the cutscene for `eDialogButton_CutScene` and the sequence state for `eDialogButton_Sequence`, and `panel_dialog_exchangelist_all_2.luac` checks `eDialogButton_Exchange` and `eDialogButton_ExceptExchange` for the exchange list.
- `contents_type` is the client's `CppEnums.ContentsType`, listed in order from `0` (`Contents_Quest`, `Contents_NewQuest`, `Contents_Shop`, `Contents_Skill`, `Contents_Repair`, `Contents_Auction`, `Contents_Inn`, `Contents_Warehouse`, `Contents_IntimacyGame`, `Contents_Stable`, `Contents_Transfer`, ...). The values match the function names in LOC type `39` field `1` on 135 of the 136 records with lines (client 3458): `2` `shop`, `3` `skill`, `4` `repair`, `5` `auction`, `6` `inn`, `7` `warehouse`, `9` `stable`, `10` `transfer`, `19` `extract` (`Contents_Extract`), `33` `weakenItem` (`Contents_WeakenEnchant`), `38` `talk` and `39` `exchange`. The exception is Ambrosia (`0x0001A075`, character `41077`, the `<Stable Keeper>` in Glish), which stores `9` where LOC says `shop`. The stored value is right: in game she has Repair, Stable and Conversation buttons and no Shop, and her line's camera tag is `Ambrosia_Stable_Camera_01`, so the LOC function word is the error. The LOC string does not keep the record's line order: `0x0001B7B1` stores `39, 38, 33, 4, 2, 19` and LOC lists `shop`, `repair`, `extract`, `weakenItem`, `talk`, `exchange`.
- The whole file walks in about 0.5 s after decompression. The `CHARACTER_LEASES` lookup index (see `docs/handler.md`) collects every lease option per character from it for the `npcsimply.bss` Leases column.

## Open Questions

### What Names `unknown_name_3`?

The last string of a Layout 6 record is empty on all but two records of client 3561,
which hold `Combine_Etc_DialogueNpc_01_06` and `Combine_Etc_DialogueNpc_01_07`. The
version 1784 server sheet has no such column.

### Which Sound Each `default_voice` Is

The client plays this voice when the dialog opens (game code of client 1784). The
first number is the switch `Character_VoiceCallType_<n>` (`0` to `3`) and the
second `Audio_Index_<n>` (`0` to `199`) of the sound engine. It plays nothing for
an NPC without a voice event or more than 5,000 units away. The name of call type `2` and the sound
of each index are open.
