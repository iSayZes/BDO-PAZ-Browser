# `detail_dialog.dbss` Format

## Purpose

Stores the NPC dialog trees: for each character and dialog index, the greeting text and the list of dialog options the player can pick (quest turn-ins, knowledge, exchanges, cutscenes, leases and more). Each option carries a condition script, a Korean title, the NPC's answer text and an action script that the client runs when the option is chosen.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes      | Records                                                                                            | Row bytes                        |
| ------ | -------------- | -------------------------- | ---------- | -------------------------------------------------------------------------------------------------- | -------------------------------- |
| 6      | 3561 and later | `detail_dialog.dbss`       | 29,292,250 | 60,028 Record, 60,028 Dialog Record, 197 Greeting Line, 35,891 Option, 12,740 Conditional Greeting | 74 to 611,345, 488 on average    |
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

| Layout | File                       | Known                 | Unknown    |
| ------ | -------------------------- | --------------------- | ---------- |
| 6      | `detail_dialog.dbss`       | 29,292,250 B (100.0%) | 0 B (0.0%) |
| 6      | `detail_dialogoffset.dbss` | 960,468 B (100.0%)    | 0 B (0.0%) |
| 5      | `detail_dialog.dbss`       | 29,087,044 B (100.0%) | 0 B (0.0%) |
| 5      | `detail_dialogoffset.dbss` | 684,272 B (100.0%)    | 0 B (0.0%) |
| 4      | `detail_dialog.dbss`       | 28,257,553 B (100.0%) | 0 B (0.0%) |
| 4      | `detail_dialogoffset.dbss` | 720,224 B (100.0%)    | 0 B (0.0%) |
| 3      | `detail_dialog.dbss`       | 27,468,758 B (100.0%) | 0 B (0.0%) |
| 3      | `detail_dialogoffset.dbss` | 412,784 B (100.0%)    | 0 B (0.0%) |
| 2      | `detail_dialog.dbss`       | 16,796,461 B (100.0%) | 0 B (0.0%) |
| 2      | `detail_dialogoffset.dbss` | 333,008 B (100.0%)    | 0 B (0.0%) |
| 1      | `detail_dialog.dbss`       | 16,034,255 B (100.0%) | 0 B (0.0%) |
| 1      | `detail_dialogoffset.dbss` | 324,836 B (100.0%)    | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 6 | `f72cef429401`  |
| 3561   | Layout 6 | `f72cef429401`  |
| 3537   | Layout 4 | `f72cef429401`  |
| 3483   | Layout 4 | `f72cef429401`  |
| 3482   | Layout 4 | `f72cef429401`  |
| 3474   | Layout 4 | `f72cef429401`  |
| 3473   | Layout 4 | `f72cef429401`  |
| 3464   | Layout 4 | `f72cef429401`  |
| 3458   | Layout 4 | `f72cef429401`  |
| 3454   | Layout 4 | `f72cef429401`  |
| 3444   | Layout 4 | `f72cef429401`  |
| 3435   | Layout 4 | `f72cef429401`  |
| 3426   | Layout 4 | `f72cef429401`  |
| 3418   | Layout 4 | `f72cef429401`  |
| 3412   | Layout 4 | `f72cef429401`  |
| 3402   | Layout 4 | `f72cef429401`  |
| 3396   | Layout 4 | `f72cef429401`  |
| 3387   | Layout 4 | `f72cef429401`  |
| 3381   | Layout 4 | `f72cef429401`  |
| 3373   | Layout 4 | `f72cef429401`  |
| 3364   | Layout 4 | `f72cef429401`  |
| 3356   | Layout 4 | `f72cef429401`  |
| 3349   | Layout 4 | `f72cef429401`  |
| 3342   | Layout 4 | `f72cef429401`  |
| 3335   | Layout 4 | `f72cef429401`  |
| 3326   | Layout 4 | `f72cef429401`  |
| 3321   | Layout 4 | `f72cef429401`  |
| 3314   | Layout 4 | `f72cef429401`  |
| 3303   | Layout 4 | `f72cef429401`  |
| 3302   | Layout 4 | `f72cef429401`  |
| 3293   | Layout 4 | `f72cef429401`  |
| 3283   | Layout 4 | `f72cef429401`  |
| 3275   | Layout 4 | `f72cef429401`  |
| 3267   | Layout 4 | `f72cef429401`  |
| 3258   | Layout 4 | `f72cef429401`  |
| 3251   | Layout 4 | `f72cef429401`  |
| 3242   | Layout 4 | `f72cef429401`  |
| 3235   | Layout 4 | `f72cef429401`  |
| 3229   | Layout 4 | `f72cef429401`  |
| 3212   | Layout 4 | `f72cef429401`  |
| 3203   | Layout 4 | `f72cef429401`  |
| 3193   | Layout 4 | `f72cef429401`  |
| 3186   | Layout 4 | `f72cef429401`  |
| 3177   | Layout 4 | `f72cef429401`  |
| 3169   | Layout 4 | `f72cef429401`  |
| 3158   | Layout 4 | `f72cef429401`  |
| 3151   | Layout 4 | `f72cef429401`  |
| 3144   | Layout 4 | `f72cef429401`  |
| 3133   | Layout 4 | `f72cef429401`  |
| 3125   | Layout 4 | `f72cef429401`  |
| 3118   | Layout 4 | `f72cef429401`  |
| 3111   | Layout 4 | `f72cef429401`  |
| 3103   | Layout 4 | `f72cef429401`  |
| 3095   | Layout 4 | `f72cef429401`  |
| 3086   | Layout 4 | `f72cef429401`  |
| 3072   | Layout 4 | `f72cef429401`  |
| 3062   | Layout 4 | `f72cef429401`  |
| 3052   | Layout 4 | `f72cef429401`  |
| 3045   | Layout 4 | `f72cef429401`  |
| 3037   | Layout 4 | `f72cef429401`  |
| 3030   | Layout 4 | `f72cef429401`  |
| 3021   | Layout 4 | `f72cef429401`  |
| 3012   | Layout 4 | `f72cef429401`  |
| 3002   | Layout 4 | `f72cef429401`  |
| 2995   | Layout 4 | `f72cef429401`  |
| 2987   | Layout 4 | `f72cef429401`  |
| 2978   | Layout 5 | `f72cef429401`  |
| 2970   | Layout 5 | `f72cef429401`  |
| 2959   | Layout 5 | `f72cef429401`  |
| 2951   | Layout 4 | `f72cef429401`  |
| 2942   | Layout 4 | `f72cef429401`  |
| 2935   | Layout 4 | `f72cef429401`  |
| 2932   | Layout 4 | `f72cef429401`  |
| 2923   | Layout 4 | `f72cef429401`  |
| 2919   | Layout 4 | `f72cef429401`  |
| 2907   | Layout 4 | `f72cef429401`  |
| 2900   | Layout 4 | `f72cef429401`  |
| 2891   | Layout 4 | `f72cef429401`  |
| 2882   | Layout 4 | `f72cef429401`  |
| 2872   | Layout 4 | `f72cef429401`  |
| 2863   | Layout 4 | `f72cef429401`  |
| 2855   | Layout 4 | `f72cef429401`  |
| 2849   | Layout 4 | `f72cef429401`  |
| 2844   | Layout 4 | `f72cef429401`  |
| 2834   | Layout 4 | `f72cef429401`  |
| 2825   | Layout 4 | `f72cef429401`  |
| 2819   | Layout 4 | `f72cef429401`  |
| 2811   | Layout 4 | `f72cef429401`  |
| 2803   | Layout 4 | `f72cef429401`  |
| 2794   | Layout 4 | `f72cef429401`  |
| 2783   | Layout 4 | `f72cef429401`  |
| 2774   | Layout 4 | `f72cef429401`  |
| 2765   | Layout 4 | `f72cef429401`  |
| 2756   | Layout 4 | `f72cef429401`  |
| 2750   | Layout 4 | `f72cef429401`  |
| 2743   | Layout 4 | `f72cef429401`  |
| 2736   | Layout 4 | `f72cef429401`  |
| 2726   | Layout 4 | `f72cef429401`  |
| 2717   | Layout 4 | `f72cef429401`  |
| 2709   | Layout 4 | `f72cef429401`  |
| 2703   | Layout 4 | `f72cef429401`  |
| 2695   | Layout 4 | `f72cef429401`  |
| 2684   | Layout 4 | `f72cef429401`  |
| 2672   | Layout 4 | `f72cef429401`  |
| 2665   | Layout 4 | `f72cef429401`  |
| 2657   | Layout 4 | `f72cef429401`  |
| 2649   | Layout 4 | `f72cef429401`  |
| 2644   | Layout 4 | `f72cef429401`  |
| 2637   | Layout 4 | `f72cef429401`  |
| 2629   | Layout 4 | `f72cef429401`  |
| 2619   | Layout 4 | `f72cef429401`  |
| 2612   | Layout 4 | `f72cef429401`  |
| 2606   | Layout 4 | `f72cef429401`  |
| 2602   | Layout 4 | `f72cef429401`  |
| 2601   | Layout 4 | `f72cef429401`  |
| 2592   | Layout 4 | `f72cef429401`  |
| 2583   | Layout 4 | `f72cef429401`  |
| 2575   | Layout 4 | `f72cef429401`  |
| 2567   | Layout 4 | `f72cef429401`  |
| 2560   | Layout 4 | `f72cef429401`  |
| 2553   | Layout 4 | `f72cef429401`  |
| 2545   | Layout 4 | `f72cef429401`  |
| 2538   | Layout 4 | `f72cef429401`  |
| 2529   | Layout 4 | `f72cef429401`  |
| 2519   | Layout 4 | `f72cef429401`  |
| 2513   | Layout 4 | `f72cef429401`  |
| 2510   | Layout 4 | `f72cef429401`  |
| 2507   | Layout 4 | `f72cef429401`  |
| 2503   | Layout 4 | `f72cef429401`  |
| 2498   | Layout 4 | `f72cef429401`  |
| 2492   | Layout 4 | `f72cef429401`  |
| 2487   | Layout 4 | `f72cef429401`  |
| 2480   | Layout 4 | `f72cef429401`  |
| 2474   | Layout 4 | `f72cef429401`  |
| 2468   | Layout 4 | `f72cef429401`  |
| 2460   | Layout 4 | `f72cef429401`  |
| 2453   | Layout 4 | `f72cef429401`  |
| 2444   | Layout 4 | `f72cef429401`  |
| 2438   | Layout 4 | `f72cef429401`  |
| 2434   | Layout 4 | `f72cef429401`  |
| 2429   | Layout 4 | `f72cef429401`  |
| 2421   | Layout 4 | `f72cef429401`  |
| 2414   | Layout 4 | `f72cef429401`  |
| 2407   | Layout 4 | `f72cef429401`  |
| 2401   | Layout 4 | `f72cef429401`  |
| 2397   | Layout 4 | `f72cef429401`  |
| 2393   | Layout 4 | `f72cef429401`  |
| 2384   | Layout 4 | `f72cef429401`  |
| 2378   | Layout 4 | `f72cef429401`  |
| 2372   | Layout 4 | `f72cef429401`  |
| 2358   | Layout 4 | `f72cef429401`  |
| 2352   | Layout 4 | `f72cef429401`  |
| 2347   | Layout 4 | `f72cef429401`  |
| 2343   | Layout 4 | `f72cef429401`  |
| 2335   | Layout 4 | `f72cef429401`  |
| 2327   | Layout 4 | `f72cef429401`  |
| 2324   | Layout 4 | `f72cef429401`  |
| 2319   | Layout 4 | `f72cef429401`  |
| 2313   | Layout 4 | `f72cef429401`  |
| 2308   | Layout 4 | `f72cef429401`  |
| 2302   | Layout 4 | `f72cef429401`  |
| 2295   | Layout 4 | `f72cef429401`  |
| 2290   | Layout 4 | `f72cef429401`  |
| 2284   | Layout 4 | `f72cef429401`  |
| 2276   | Layout 4 | `f72cef429401`  |
| 2269   | Layout 4 | `f72cef429401`  |
| 2259   | Layout 4 | `f72cef429401`  |
| 2250   | Layout 4 | `f72cef429401`  |
| 2243   | Layout 4 | `f72cef429401`  |
| 2235   | Layout 4 | `f72cef429401`  |
| 2229   | Layout 4 | `f72cef429401`  |
| 2224   | Layout 4 | `f72cef429401`  |
| 2218   | Layout 4 | `f72cef429401`  |
| 2215   | Layout 4 | `f72cef429401`  |
| 2207   | Layout 4 | `f72cef429401`  |
| 2203   | Layout 4 | `f72cef429401`  |
| 2196   | Layout 4 | `f72cef429401`  |
| 2192   | Layout 4 | `f72cef429401`  |
| 2189   | Layout 4 | `f72cef429401`  |
| 2183   | Layout 4 | `f72cef429401`  |
| 2179   | Layout 4 | `f72cef429401`  |
| 2171   | Layout 4 | `f72cef429401`  |
| 2163   | Layout 4 | `f72cef429401`  |
| 2156   | Layout 4 | `f72cef429401`  |
| 2151   | Layout 4 | `f72cef429401`  |
| 2147   | Layout 4 | `f72cef429401`  |
| 2142   | Layout 4 | `f72cef429401`  |
| 2138   | Layout 4 | `f72cef429401`  |
| 2134   | Layout 4 | `f72cef429401`  |
| 2130   | Layout 4 | `f72cef429401`  |
| 2122   | Layout 4 | `f72cef429401`  |
| 2107   | Layout 4 | `f72cef429401`  |
| 2098   | Layout 4 | `f72cef429401`  |
| 2089   | Layout 4 | `f72cef429401`  |
| 2081   | Layout 4 | `f72cef429401`  |
| 2073   | Layout 4 | `f72cef429401`  |
| 2067   | Layout 4 | `f72cef429401`  |
| 2063   | Layout 4 | `f72cef429401`  |
| 2059   | Layout 4 | `f72cef429401`  |
| 2052   | Layout 4 | `f72cef429401`  |
| 2044   | Layout 4 | `f72cef429401`  |
| 2039   | Layout 4 | `f72cef429401`  |
| 2032   | Layout 4 | `f72cef429401`  |
| 2025   | Layout 4 | `f72cef429401`  |
| 2011   | Layout 4 | `f72cef429401`  |
| 2005   | Layout 4 | `f72cef429401`  |
| 2000   | Layout 4 | `f72cef429401`  |
| 1996   | Layout 4 | `f72cef429401`  |
| 1991   | Layout 4 | `f72cef429401`  |
| 1985   | Layout 4 | `f72cef429401`  |
| 1980   | Layout 4 | `f72cef429401`  |
| 1969   | Layout 4 | `f72cef429401`  |
| 1964   | Layout 4 | `f72cef429401`  |
| 1958   | Layout 4 | `f72cef429401`  |
| 1950   | Layout 4 | `f72cef429401`  |
| 1945   | Layout 4 | `f72cef429401`  |
| 1937   | Layout 4 | `f72cef429401`  |
| 1933   | Layout 4 | `f72cef429401`  |
| 1927   | Layout 4 | `f72cef429401`  |
| 1921   | Layout 4 | `f72cef429401`  |
| 1914   | Layout 4 | `f72cef429401`  |
| 1908   | Layout 4 | `f72cef429401`  |
| 1897   | Layout 4 | `f72cef429401`  |
| 1892   | Layout 4 | `f72cef429401`  |
| 1886   | Layout 4 | `f72cef429401`  |
| 1881   | Layout 4 | `f72cef429401`  |
| 1871   | Layout 4 | `f72cef429401`  |
| 1866   | Layout 4 | `f72cef429401`  |
| 1862   | Layout 4 | `f72cef429401`  |
| 1854   | Layout 4 | `f72cef429401`  |
| 1846   | Layout 4 | `f72cef429401`  |
| 1838   | Layout 4 | `f72cef429401`  |
| 1832   | Layout 4 | `f72cef429401`  |
| 1826   | Layout 4 | `f72cef429401`  |
| 1822   | Layout 4 | `f72cef429401`  |
| 1818   | Layout 4 | `f72cef429401`  |
| 1804   | Layout 4 | `f72cef429401`  |
| 1794   | Layout 4 | `f72cef429401`  |
| 1790   | Layout 4 | `f72cef429401`  |
| 1784   | Layout 4 | `f72cef429401`  |
| 1774   | Layout 3 | `f72cef429401`  |
| 1771   | Layout 3 | `f72cef429401`  |
| 1762   | Layout 3 | `f72cef429401`  |
| 1759   | Layout 3 | `f72cef429401`  |
| 1754   | Layout 3 | `f72cef429401`  |
| 1749   | Layout 3 | `f72cef429401`  |
| 1743   | Layout 3 | `f72cef429401`  |
| 1737   | Layout 3 | `f72cef429401`  |
| 1731   | Layout 3 | `f72cef429401`  |
| 1725   | Layout 3 | `f72cef429401`  |
| 1717   | Layout 3 | `f72cef429401`  |
| 1710   | Layout 3 | `f72cef429401`  |
| 1704   | Layout 3 | `f72cef429401`  |
| 1698   | Layout 3 | `f72cef429401`  |
| 1690   | Layout 3 | `f72cef429401`  |
| 1685   | Layout 3 | `f72cef429401`  |
| 1680   | Layout 3 | `f72cef429401`  |
| 1674   | Layout 3 | `f72cef429401`  |
| 1668   | Layout 3 | `f72cef429401`  |
| 1659   | Layout 3 | `f72cef429401`  |
| 1649   | Layout 3 | `f72cef429401`  |
| 1642   | Layout 3 | `f72cef429401`  |
| 1636   | Layout 3 | `f72cef429401`  |
| 1628   | Layout 3 | `f72cef429401`  |
| 1622   | Layout 3 | `f72cef429401`  |
| 1614   | Layout 3 | `f72cef429401`  |
| 1608   | Layout 3 | `f72cef429401`  |
| 1602   | Layout 3 | `f72cef429401`  |
| 1598   | Layout 3 | `f72cef429401`  |
| 1594   | Layout 3 | `f72cef429401`  |
| 1590   | Layout 3 | `f72cef429401`  |
| 1587   | Layout 3 | `f72cef429401`  |
| 1584   | Layout 3 | `f72cef429401`  |
| 1579   | Layout 3 | `f72cef429401`  |
| 1572   | Layout 3 | `f72cef429401`  |
| 1565   | Layout 3 | `f72cef429401`  |
| 1559   | Layout 3 | `f72cef429401`  |
| 1554   | Layout 3 | `f72cef429401`  |
| 1547   | Layout 3 | `f72cef429401`  |
| 1537   | Layout 3 | `f72cef429401`  |
| 1529   | Layout 3 | `f72cef429401`  |
| 1524   | Layout 3 | `f72cef429401`  |
| 1519   | Layout 3 | `f72cef429401`  |
| 1509   | Layout 3 | `f72cef429401`  |
| 1506   | Layout 3 | `f72cef429401`  |
| 1504   | Layout 3 | `f72cef429401`  |
| 1500   | Layout 3 | `f72cef429401`  |
| 1493   | Layout 3 | `f72cef429401`  |
| 1489   | Layout 3 | `f72cef429401`  |
| 1485   | Layout 3 | `f72cef429401`  |
| 1481   | Layout 3 | `f72cef429401`  |
| 1474   | Layout 3 | `f72cef429401`  |
| 1466   | Layout 3 | `f72cef429401`  |
| 1462   | Layout 3 | `f72cef429401`  |
| 1459   | Layout 3 | `f72cef429401`  |
| 1453   | Layout 3 | `f72cef429401`  |
| 1450   | Layout 3 | `f72cef429401`  |
| 1445   | Layout 3 | `f72cef429401`  |
| 1439   | Layout 3 | `f72cef429401`  |
| 1433   | Layout 3 | `f72cef429401`  |
| 1430   | Layout 3 | `f72cef429401`  |
| 1426   | Layout 3 | `f72cef429401`  |
| 1421   | Layout 3 | `f72cef429401`  |
| 1417   | Layout 3 | `f72cef429401`  |
| 1416   | Layout 3 | `f72cef429401`  |
| 1409   | Layout 3 | `f72cef429401`  |
| 1405   | Layout 3 | `f72cef429401`  |
| 1401   | Layout 3 | `f72cef429401`  |
| 1396   | Layout 3 | `f72cef429401`  |
| 1391   | Layout 3 | `f72cef429401`  |
| 1390   | Layout 3 | `f72cef429401`  |
| 1386   | Layout 3 | `f72cef429401`  |
| 1381   | Layout 3 | `f72cef429401`  |
| 1379   | Layout 3 | `f72cef429401`  |
| 1372   | Layout 3 | `f72cef429401`  |
| 1366   | Layout 3 | `f72cef429401`  |
| 1364   | Layout 3 | `f72cef429401`  |
| 1363   | Layout 3 | `f72cef429401`  |
| 1360   | Layout 3 | `f72cef429401`  |
| 1358   | Layout 3 | `f72cef429401`  |
| 1355   | Layout 3 | `f72cef429401`  |
| 1351   | Layout 3 | `f72cef429401`  |
| 1348   | Layout 3 | `f72cef429401`  |
| 1346   | Layout 3 | `f72cef429401`  |
| 1341   | Layout 2 | `f72cef429401`  |
| 1340   | Layout 2 | `f72cef429401`  |
| 1338   | Layout 2 | `f72cef429401`  |
| 1335   | Layout 2 | `f72cef429401`  |
| 1333   | Layout 2 | `f72cef429401`  |
| 1329   | Layout 2 | `f72cef429401`  |
| 1327   | Layout 2 | `f72cef429401`  |
| 1324   | Layout 2 | `f72cef429401`  |
| 1321   | Layout 2 | `f72cef429401`  |
| 1319   | Layout 2 | `f72cef429401`  |
| 1318   | Layout 2 | `f72cef429401`  |
| 1316   | Layout 2 | `f72cef429401`  |
| 1313   | Layout 2 | `f72cef429401`  |
| 1311   | Layout 2 | `f72cef429401`  |
| 1309   | Layout 2 | `f72cef429401`  |
| 1304   | Layout 2 | `f72cef429401`  |
| 1292   | Layout 2 | `f72cef429401`  |
| 1286   | Layout 2 | `f72cef429401`  |
| 1280   | Layout 2 | `f72cef429401`  |
| 1276   | Layout 2 | `f72cef429401`  |
| 1267   | Layout 2 | `f72cef429401`  |
| 1261   | Layout 2 | `f72cef429401`  |
| 1256   | Layout 2 | `f72cef429401`  |
| 1250   | Layout 2 | `f72cef429401`  |
| 1246   | Layout 2 | `f72cef429401`  |
| 1239   | Layout 2 | `f72cef429401`  |
| 1230   | Layout 2 | `f72cef429401`  |
| 1226   | Layout 2 | `f72cef429401`  |
| 1220   | Layout 2 | `f72cef429401`  |
| 1217   | Layout 2 | `f72cef429401`  |
| 1211   | Layout 1 | `f72cef429401`  |
| 1210   | Layout 1 | `f72cef429401`  |
| 1208   | No file  | `f72cef429401`  |
| 1203   | No file  | `f72cef429401`  |
| 1197   | No file  | `f72cef429401`  |
| 1194   | No file  | `f72cef429401`  |
| 1192   | No file  | `f72cef429401`  |
| 1187   | No file  | `f72cef429401`  |
| 1183   | No file  | `f72cef429401`  |
| 1177   | No file  | `f72cef429401`  |
| 1173   | No file  | `f72cef429401`  |
| 1167   | No file  | `f72cef429401`  |
| 1164   | No file  | `f72cef429401`  |
| 1156   | No file  | `f72cef429401`  |
| 1149   | No file  | `f72cef429401`  |
| 1144   | No file  | `f72cef429401`  |
| 1137   | No file  | `f72cef429401`  |
| 1132   | No file  | `f72cef429401`  |
| 1127   | No file  | `f72cef429401`  |
| 1122   | No file  | `f72cef429401`  |
| 1118   | No file  | `f72cef429401`  |
| 1114   | No file  | `f72cef429401`  |
| 1109   | No file  | `f72cef429401`  |
| 1102   | No file  | `f72cef429401`  |
| 1096   | No file  | `f72cef429401`  |
| 1088   | No file  | `f72cef429401`  |
| 1081   | No file  | `f72cef429401`  |
| 1076   | No file  | `f72cef429401`  |
| 1069   | No file  | `f72cef429401`  |
| 1064   | No file  | `f72cef429401`  |
| 1058   | No file  | `f72cef429401`  |
| 1051   | No file  | `f72cef429401`  |
| 1044   | No file  | `f72cef429401`  |
| 1036   | No file  | `f72cef429401`  |
| 1026   | No file  | `f72cef429401`  |
| 1016   | No file  | `f72cef429401`  |
| 1009   | No file  | `f72cef429401`  |
| 1005   | No file  | `f72cef429401`  |
| 1000   | No file  | `f72cef429401`  |
| 998    | No file  | `f72cef429401`  |
| 990    | No file  | `f72cef429401`  |
| 979    | No file  | `f72cef429401`  |
| 972    | No file  | `f72cef429401`  |
| 963    | No file  | `f72cef429401`  |
| 955    | No file  | `f72cef429401`  |
| 946    | No file  | `f72cef429401`  |
| 938    | No file  | `f72cef429401`  |
| 927    | No file  | `f72cef429401`  |
| 911    | No file  | `f72cef429401`  |
| 904    | No file  | `f72cef429401`  |
| 899    | No file  | `f72cef429401`  |
| 894    | No file  | `f72cef429401`  |
| 885    | No file  | `f72cef429401`  |
| 879    | No file  | `f72cef429401`  |
| 872    | No file  | `f72cef429401`  |
| 864    | No file  | `f72cef429401`  |
| 855    | No file  | `f72cef429401`  |
| 853    | No file  | `f72cef429401`  |
| 845    | No file  | `f72cef429401`  |
| 837    | No file  | `f72cef429401`  |
| 829    | No file  | `f72cef429401`  |
| 822    | No file  | `f72cef429401`  |
| 814    | No file  | `f72cef429401`  |
| 805    | No file  | `f72cef429401`  |
| 794    | No file  | `f72cef429401`  |
| 787    | No file  | `f72cef429401`  |
| 780    | No file  | `f72cef429401`  |
| 771    | No file  | `f72cef429401`  |
| 760    | No file  | `f72cef429401`  |
| 748    | No file  | `f72cef429401`  |
| 741    | No file  | `f72cef429401`  |
| 736    | No file  | `f72cef429401`  |
| 731    | No file  | `f72cef429401`  |
| 723    | No file  | `f72cef429401`  |
| 711    | No file  | `f72cef429401`  |
| 707    | No file  | `f72cef429401`  |
| 697    | No file  | `f72cef429401`  |
| 689    | No file  | `f72cef429401`  |
| 683    | No file  | `f72cef429401`  |
| 678    | No file  | `f72cef429401`  |
| 670    | No file  | `f72cef429401`  |
| 661    | No file  | `f72cef429401`  |
| 656    | No file  | `f72cef429401`  |
| 652    | No file  | `f72cef429401`  |
| 643    | No file  | `f72cef429401`  |
| 637    | No file  | `f72cef429401`  |
| 630    | No file  | `f72cef429401`  |
| 627    | No file  | `f72cef429401`  |
| 621    | No file  | `f72cef429401`  |
| 617    | No file  | `f72cef429401`  |
| 615    | No file  | `f72cef429401`  |
| 606    | No file  | `f72cef429401`  |
| 599    | No file  | `f72cef429401`  |
| 592    | No file  | `f72cef429401`  |
| 586    | No file  | `f72cef429401`  |
| 577    | No file  | `f72cef429401`  |
| 569    | No file  | `f72cef429401`  |
| 561    | No file  | `f72cef429401`  |
| 554    | No file  | `f72cef429401`  |
| 542    | No file  | `f72cef429401`  |
| 532    | No file  | `f72cef429401`  |
| 531    | No file  | `f72cef429401`  |
| 526    | No file  | `f72cef429401`  |
| 521    | No file  | `f72cef429401`  |
| 517    | No file  | `f72cef429401`  |
| 510    | No file  | `f72cef429401`  |
| 508    | No file  | `f72cef429401`  |
| 504    | No file  | `f72cef429401`  |
| 497    | No file  | `f72cef429401`  |
| 491    | No file  | `f72cef429401`  |
| 485    | No file  | `f72cef429401`  |
| 478    | No file  | `f72cef429401`  |
| 472    | No file  | `f72cef429401`  |
| 466    | No file  | `f72cef429401`  |
| 457    | No file  | `f72cef429401`  |
| 452    | No file  | `f72cef429401`  |
| 449    | No file  | `f72cef429401`  |
| 435    | No file  | `f72cef429401`  |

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
`portrait`. The parser packs the character ID and the dialog index into
`dialog_index << 16 | character_id`, which LOC type 39 of client 3561 still uses.

All 60,028 records of client 3561 end exactly at their index size.

### File Layout

| Offset  | Type          | Field   | Notes                                                        |
| ------- | ------------- | ------- | ------------------------------------------------------------ |
| `+0x00` | u32           | count   | Number of records; matches the offset file                   |
| `+0x04` | Record[count] | records | Each record is preceded by a repeated copy of its key; see Record |

The records tile the file: every record starts 8 bytes after the previous one ends (the repeated key), the first at `12`, and the last ends at end of file.

Strings are a `u64` count followed by that many units: UTF-16LE for text and scripts, single-byte ASCII for the scene names and `portrait`. There is no terminator.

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
| `default_voice+0x04` | str8 | portrait       | Sprite ID of the portrait the remote dialog window shows, see Field Names. `Combine_Etc_DialogueNpc_01_06` and `_07` on one record each, empty on the rest (client 3561). The record ends here |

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

`portrait` came with client 3561, the client whose
[`panel_dialog_simple_all_1.luac`](../lua/panel_dialog_simple_all_1_luac.md)
first calls `Dialog_getPortrait()`. The script passes the result to
`ChangeTextureInfoTextureIDAsync` for the NPC portrait of a remote dialog and
takes `Combine_Etc_DialogueNpc_01_04` when there is none. The two filled records
hold sprite IDs of the same sheet: `Combine_Etc_DialogueNpc_01_06` on character
`62481` (Olvia Academy) and `Combine_Etc_DialogueNpc_01_07` on dialog `0` of
character `0` (the Black Spirit).

Earlier versions of this doc called them `internal_name`, `unknown_name_2` and
`unknown_list`, `text_no` `unknown_end` (`unknown_tail_00` on client 3561) and
`portrait` `unknown_name_3`.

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

### Which Sound Each `default_voice` Is

The client plays this voice when the dialog opens (game code of client 1784). The
first number is the switch `Character_VoiceCallType_<n>` (`0` to `3`) and the
second `Audio_Index_<n>` (`0` to `199`) of the sound engine. It plays nothing for
an NPC without a voice event or more than 5,000 units away. The name of call type `2` and the sound
of each index are open.
