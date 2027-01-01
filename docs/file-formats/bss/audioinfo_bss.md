# `audioinfo.bss` Format

## Purpose

The world's background music and ambience by area: per area colour of
the audio map image (`AudioMap.bmp`, the `audio_map_index` `7` of
[`fieldinfo.bss`](fieldinfo_bss.md)) the four Wwise `BGM` states
the area plays and its ambience index. Since the Wwise sound system
(client 1866) the file also lists the `BGM` states of a few special
situations and the radio channels of the radio player. Client 1784 holds
the older layout with sound bank and music numbers per situation.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File            | Bytes   | Records                                   | Row bytes |
| ------ | -------------- | --------------- | ------- | ----------------------------------------- | --------- |
| 11     | 2665 and later | `audioinfo.bss` | 40,977  | 1,256 Row, 10 State Entry, 10 Radio Entry | 28        |
| 10     | 2000 to 2657   | `audioinfo.bss` | 36,534  | 1,113 Row, 10 State Entry, 10 Radio Entry | 28        |
| 9      | 1958 to 1996   | `audioinfo.bss` | 28,374  | 831 Row, 9 State Entry, 10 Radio Entry    | 28        |
| 8      | 1945 to 1950   | `audioinfo.bss` | 28,329  | 831 Row, 8 State Entry, 10 Radio Entry    | 28        |
| 7      | 1914 to 1937   | `audioinfo.bss` | 27,671  | 831 Row, 8 State Entry                    | 28        |
| 6      | 1866 to 1908   | `audioinfo.bss` | 27,546  | 831 Row, 5 State Entry                    | 28        |
| 5      | 1069 to 1862   | `audioinfo.bss` | 132,980 | 831 Row                                   | 160       |
| 4      | 1064           | `audioinfo.bss` | 121,012 | 796 Row                                   | 152       |
| 3      | 979 to 1058    | `audioinfo.bss` | 108,276 | 796 Row                                   | 136       |
| 2      | 805 to 972     | `audioinfo.bss` | 98,068  | 766 Row                                   | 128       |
| 1      | 435 to 794     | `audioinfo.bss` | 80,284  | 669 Row                                   | 120       |

| Layout | File            | Known             | Unknown      |
| ------ | --------------- | ----------------- | ------------ |
| 11     | `audioinfo.bss` | 40,846 B (99.7%)  | 131 B (0.3%) |
| 10     | `audioinfo.bss` | 36,443 B (99.8%)  | 91 B (0.2%)  |
| 9      | `audioinfo.bss` | 28,285 B (99.7%)  | 89 B (0.3%)  |
| 8      | `audioinfo.bss` | 28,242 B (99.7%)  | 87 B (0.3%)  |
| 7      | `audioinfo.bss` | 27,655 B (99.9%)  | 16 B (0.1%)  |
| 6      | `audioinfo.bss` | 27,536 B (100.0%) | 10 B (0.0%)  |
| 5      | `audioinfo.bss` | 132,149 B (99.4%) | 831 B (0.6%) |
| 4      | `audioinfo.bss` | 120,216 B (99.3%) | 796 B (0.7%) |
| 3      | `audioinfo.bss` | 107,480 B (99.3%) | 796 B (0.7%) |
| 2      | `audioinfo.bss` | 97,302 B (99.2%)  | 766 B (0.8%) |
| 1      | `audioinfo.bss` | 79,615 B (99.2%)  | 669 B (0.8%) |

Every client the doc check read, and the layout its files fit.

| Client | Result    | Checked against |
| ------ | --------- | --------------- |
| 3569   | Layout 11 | `fef9612f717e`  |
| 3561   | Layout 11 | `fef9612f717e`  |
| 3537   | Layout 11 | `fef9612f717e`  |
| 3483   | Layout 11 | `fef9612f717e`  |
| 3482   | Layout 11 | `fef9612f717e`  |
| 3474   | Layout 11 | `fef9612f717e`  |
| 3473   | Layout 11 | `fef9612f717e`  |
| 3464   | Layout 11 | `fef9612f717e`  |
| 3458   | Layout 11 | `fef9612f717e`  |
| 3454   | Layout 11 | `fef9612f717e`  |
| 3444   | Layout 11 | `fef9612f717e`  |
| 3435   | Layout 11 | `fef9612f717e`  |
| 3426   | Layout 11 | `fef9612f717e`  |
| 3418   | Layout 11 | `fef9612f717e`  |
| 3412   | Layout 11 | `fef9612f717e`  |
| 3402   | Layout 11 | `fef9612f717e`  |
| 3396   | Layout 11 | `fef9612f717e`  |
| 3387   | Layout 11 | `fef9612f717e`  |
| 3381   | Layout 11 | `fef9612f717e`  |
| 3373   | Layout 11 | `fef9612f717e`  |
| 3364   | Layout 11 | `fef9612f717e`  |
| 3356   | Layout 11 | `fef9612f717e`  |
| 3349   | Layout 11 | `fef9612f717e`  |
| 3342   | Layout 11 | `fef9612f717e`  |
| 3335   | Layout 11 | `fef9612f717e`  |
| 3326   | Layout 11 | `fef9612f717e`  |
| 3321   | Layout 11 | `fef9612f717e`  |
| 3314   | Layout 11 | `fef9612f717e`  |
| 3303   | Layout 11 | `fef9612f717e`  |
| 3302   | Layout 11 | `fef9612f717e`  |
| 3293   | Layout 11 | `fef9612f717e`  |
| 3283   | Layout 11 | `fef9612f717e`  |
| 3275   | Layout 11 | `fef9612f717e`  |
| 3267   | Layout 11 | `fef9612f717e`  |
| 3258   | Layout 11 | `fef9612f717e`  |
| 3251   | Layout 11 | `fef9612f717e`  |
| 3242   | Layout 11 | `fef9612f717e`  |
| 3235   | Layout 11 | `fef9612f717e`  |
| 3229   | Layout 11 | `fef9612f717e`  |
| 3212   | Layout 11 | `fef9612f717e`  |
| 3203   | Layout 11 | `fef9612f717e`  |
| 3193   | Layout 11 | `fef9612f717e`  |
| 3186   | Layout 11 | `fef9612f717e`  |
| 3177   | Layout 11 | `fef9612f717e`  |
| 3169   | Layout 11 | `fef9612f717e`  |
| 3158   | Layout 11 | `fef9612f717e`  |
| 3151   | Layout 11 | `fef9612f717e`  |
| 3144   | Layout 11 | `fef9612f717e`  |
| 3133   | Layout 11 | `fef9612f717e`  |
| 3125   | Layout 11 | `fef9612f717e`  |
| 3118   | Layout 11 | `fef9612f717e`  |
| 3111   | Layout 11 | `fef9612f717e`  |
| 3103   | Layout 11 | `fef9612f717e`  |
| 3095   | Layout 11 | `fef9612f717e`  |
| 3086   | Layout 11 | `fef9612f717e`  |
| 3072   | Layout 11 | `fef9612f717e`  |
| 3062   | Layout 11 | `fef9612f717e`  |
| 3052   | Layout 11 | `fef9612f717e`  |
| 3045   | Layout 11 | `fef9612f717e`  |
| 3037   | Layout 11 | `fef9612f717e`  |
| 3030   | Layout 11 | `fef9612f717e`  |
| 3021   | Layout 11 | `fef9612f717e`  |
| 3012   | Layout 11 | `fef9612f717e`  |
| 3002   | Layout 11 | `fef9612f717e`  |
| 2995   | Layout 11 | `fef9612f717e`  |
| 2987   | Layout 11 | `fef9612f717e`  |
| 2978   | Layout 11 | `fef9612f717e`  |
| 2970   | Layout 11 | `fef9612f717e`  |
| 2959   | Layout 11 | `fef9612f717e`  |
| 2951   | Layout 11 | `fef9612f717e`  |
| 2942   | Layout 11 | `fef9612f717e`  |
| 2935   | Layout 11 | `fef9612f717e`  |
| 2932   | Layout 11 | `fef9612f717e`  |
| 2923   | Layout 11 | `fef9612f717e`  |
| 2919   | Layout 11 | `fef9612f717e`  |
| 2907   | Layout 11 | `fef9612f717e`  |
| 2900   | Layout 11 | `fef9612f717e`  |
| 2891   | Layout 11 | `fef9612f717e`  |
| 2882   | Layout 11 | `fef9612f717e`  |
| 2872   | Layout 11 | `fef9612f717e`  |
| 2863   | Layout 11 | `fef9612f717e`  |
| 2855   | Layout 11 | `fef9612f717e`  |
| 2849   | Layout 11 | `fef9612f717e`  |
| 2844   | Layout 11 | `fef9612f717e`  |
| 2834   | Layout 11 | `fef9612f717e`  |
| 2825   | Layout 11 | `fef9612f717e`  |
| 2819   | Layout 11 | `fef9612f717e`  |
| 2811   | Layout 11 | `fef9612f717e`  |
| 2803   | Layout 11 | `fef9612f717e`  |
| 2794   | Layout 11 | `fef9612f717e`  |
| 2783   | Layout 11 | `fef9612f717e`  |
| 2774   | Layout 11 | `fef9612f717e`  |
| 2765   | Layout 11 | `fef9612f717e`  |
| 2756   | Layout 11 | `fef9612f717e`  |
| 2750   | Layout 11 | `fef9612f717e`  |
| 2743   | Layout 11 | `fef9612f717e`  |
| 2736   | Layout 11 | `fef9612f717e`  |
| 2726   | Layout 11 | `fef9612f717e`  |
| 2717   | Layout 11 | `fef9612f717e`  |
| 2709   | Layout 11 | `fef9612f717e`  |
| 2703   | Layout 11 | `fef9612f717e`  |
| 2695   | Layout 11 | `fef9612f717e`  |
| 2684   | Layout 11 | `fef9612f717e`  |
| 2672   | Layout 11 | `fef9612f717e`  |
| 2665   | Layout 11 | `fef9612f717e`  |
| 2657   | Layout 10 | `fef9612f717e`  |
| 2649   | Layout 10 | `fef9612f717e`  |
| 2644   | Layout 10 | `fef9612f717e`  |
| 2637   | Layout 10 | `fef9612f717e`  |
| 2629   | Layout 10 | `fef9612f717e`  |
| 2619   | Layout 10 | `fef9612f717e`  |
| 2612   | Layout 10 | `fef9612f717e`  |
| 2606   | Layout 10 | `fef9612f717e`  |
| 2602   | Layout 10 | `fef9612f717e`  |
| 2601   | Layout 10 | `fef9612f717e`  |
| 2592   | Layout 10 | `fef9612f717e`  |
| 2583   | Layout 10 | `fef9612f717e`  |
| 2575   | Layout 10 | `fef9612f717e`  |
| 2567   | Layout 10 | `fef9612f717e`  |
| 2560   | Layout 10 | `fef9612f717e`  |
| 2553   | Layout 10 | `fef9612f717e`  |
| 2545   | Layout 10 | `fef9612f717e`  |
| 2538   | Layout 10 | `fef9612f717e`  |
| 2529   | Layout 10 | `fef9612f717e`  |
| 2519   | Layout 10 | `fef9612f717e`  |
| 2513   | Layout 10 | `fef9612f717e`  |
| 2510   | Layout 10 | `fef9612f717e`  |
| 2507   | Layout 10 | `fef9612f717e`  |
| 2503   | Layout 10 | `fef9612f717e`  |
| 2498   | Layout 10 | `fef9612f717e`  |
| 2492   | Layout 10 | `fef9612f717e`  |
| 2487   | Layout 10 | `fef9612f717e`  |
| 2480   | Layout 10 | `fef9612f717e`  |
| 2474   | Layout 10 | `fef9612f717e`  |
| 2468   | Layout 10 | `fef9612f717e`  |
| 2460   | Layout 10 | `fef9612f717e`  |
| 2453   | Layout 10 | `fef9612f717e`  |
| 2444   | Layout 10 | `fef9612f717e`  |
| 2438   | Layout 10 | `fef9612f717e`  |
| 2434   | Layout 10 | `fef9612f717e`  |
| 2429   | Layout 10 | `fef9612f717e`  |
| 2421   | Layout 10 | `fef9612f717e`  |
| 2414   | Layout 10 | `fef9612f717e`  |
| 2407   | Layout 10 | `fef9612f717e`  |
| 2401   | Layout 10 | `fef9612f717e`  |
| 2397   | Layout 10 | `fef9612f717e`  |
| 2393   | Layout 10 | `fef9612f717e`  |
| 2384   | Layout 10 | `fef9612f717e`  |
| 2378   | Layout 10 | `fef9612f717e`  |
| 2372   | Layout 10 | `fef9612f717e`  |
| 2358   | Layout 10 | `fef9612f717e`  |
| 2352   | Layout 10 | `fef9612f717e`  |
| 2347   | Layout 10 | `fef9612f717e`  |
| 2343   | Layout 10 | `fef9612f717e`  |
| 2335   | Layout 10 | `fef9612f717e`  |
| 2327   | Layout 10 | `fef9612f717e`  |
| 2324   | Layout 10 | `fef9612f717e`  |
| 2319   | Layout 10 | `fef9612f717e`  |
| 2313   | Layout 10 | `fef9612f717e`  |
| 2308   | Layout 10 | `fef9612f717e`  |
| 2302   | Layout 10 | `fef9612f717e`  |
| 2295   | Layout 10 | `fef9612f717e`  |
| 2290   | Layout 10 | `fef9612f717e`  |
| 2284   | Layout 10 | `fef9612f717e`  |
| 2276   | Layout 10 | `fef9612f717e`  |
| 2269   | Layout 10 | `fef9612f717e`  |
| 2259   | Layout 10 | `fef9612f717e`  |
| 2250   | Layout 10 | `fef9612f717e`  |
| 2243   | Layout 10 | `fef9612f717e`  |
| 2235   | Layout 10 | `fef9612f717e`  |
| 2229   | Layout 10 | `fef9612f717e`  |
| 2224   | Layout 10 | `fef9612f717e`  |
| 2218   | Layout 10 | `fef9612f717e`  |
| 2215   | Layout 10 | `fef9612f717e`  |
| 2207   | Layout 10 | `fef9612f717e`  |
| 2203   | Layout 10 | `fef9612f717e`  |
| 2196   | Layout 10 | `fef9612f717e`  |
| 2192   | Layout 10 | `fef9612f717e`  |
| 2189   | Layout 10 | `fef9612f717e`  |
| 2183   | Layout 10 | `fef9612f717e`  |
| 2179   | Layout 10 | `fef9612f717e`  |
| 2171   | Layout 10 | `fef9612f717e`  |
| 2163   | Layout 10 | `fef9612f717e`  |
| 2156   | Layout 10 | `fef9612f717e`  |
| 2151   | Layout 10 | `fef9612f717e`  |
| 2147   | Layout 10 | `fef9612f717e`  |
| 2142   | Layout 10 | `fef9612f717e`  |
| 2138   | Layout 10 | `fef9612f717e`  |
| 2134   | Layout 10 | `fef9612f717e`  |
| 2130   | Layout 10 | `fef9612f717e`  |
| 2122   | Layout 10 | `fef9612f717e`  |
| 2107   | Layout 10 | `fef9612f717e`  |
| 2098   | Layout 10 | `fef9612f717e`  |
| 2089   | Layout 10 | `fef9612f717e`  |
| 2081   | Layout 10 | `fef9612f717e`  |
| 2073   | Layout 10 | `fef9612f717e`  |
| 2067   | Layout 10 | `fef9612f717e`  |
| 2063   | Layout 10 | `fef9612f717e`  |
| 2059   | Layout 10 | `fef9612f717e`  |
| 2052   | Layout 10 | `fef9612f717e`  |
| 2044   | Layout 10 | `fef9612f717e`  |
| 2039   | Layout 10 | `fef9612f717e`  |
| 2032   | Layout 10 | `fef9612f717e`  |
| 2025   | Layout 10 | `fef9612f717e`  |
| 2011   | Layout 10 | `fef9612f717e`  |
| 2005   | Layout 10 | `fef9612f717e`  |
| 2000   | Layout 10 | `fef9612f717e`  |
| 1996   | Layout 9  | `fef9612f717e`  |
| 1991   | Layout 9  | `fef9612f717e`  |
| 1985   | Layout 9  | `fef9612f717e`  |
| 1980   | Layout 9  | `fef9612f717e`  |
| 1969   | Layout 9  | `fef9612f717e`  |
| 1964   | Layout 9  | `fef9612f717e`  |
| 1958   | Layout 9  | `fef9612f717e`  |
| 1950   | Layout 8  | `fef9612f717e`  |
| 1945   | Layout 8  | `fef9612f717e`  |
| 1937   | Layout 7  | `fef9612f717e`  |
| 1933   | Layout 7  | `fef9612f717e`  |
| 1927   | Layout 7  | `fef9612f717e`  |
| 1921   | Layout 7  | `fef9612f717e`  |
| 1914   | Layout 7  | `fef9612f717e`  |
| 1908   | Layout 6  | `fef9612f717e`  |
| 1897   | Layout 6  | `fef9612f717e`  |
| 1892   | Layout 6  | `fef9612f717e`  |
| 1886   | Layout 6  | `fef9612f717e`  |
| 1881   | Layout 6  | `fef9612f717e`  |
| 1871   | Layout 6  | `fef9612f717e`  |
| 1866   | Layout 6  | `fef9612f717e`  |
| 1862   | Layout 5  | `fef9612f717e`  |
| 1854   | Layout 5  | `fef9612f717e`  |
| 1846   | Layout 5  | `fef9612f717e`  |
| 1838   | Layout 5  | `fef9612f717e`  |
| 1832   | Layout 5  | `fef9612f717e`  |
| 1826   | Layout 5  | `fef9612f717e`  |
| 1822   | Layout 5  | `fef9612f717e`  |
| 1818   | Layout 5  | `fef9612f717e`  |
| 1804   | Layout 5  | `fef9612f717e`  |
| 1794   | Layout 5  | `fef9612f717e`  |
| 1790   | Layout 5  | `fef9612f717e`  |
| 1784   | Layout 5  | `fef9612f717e`  |
| 1774   | Layout 5  | `fef9612f717e`  |
| 1771   | Layout 5  | `fef9612f717e`  |
| 1762   | Layout 5  | `fef9612f717e`  |
| 1759   | Layout 5  | `fef9612f717e`  |
| 1754   | Layout 5  | `fef9612f717e`  |
| 1749   | Layout 5  | `fef9612f717e`  |
| 1743   | Layout 5  | `fef9612f717e`  |
| 1737   | Layout 5  | `fef9612f717e`  |
| 1731   | Layout 5  | `fef9612f717e`  |
| 1725   | Layout 5  | `fef9612f717e`  |
| 1717   | Layout 5  | `fef9612f717e`  |
| 1710   | Layout 5  | `fef9612f717e`  |
| 1704   | Layout 5  | `fef9612f717e`  |
| 1698   | Layout 5  | `fef9612f717e`  |
| 1690   | Layout 5  | `fef9612f717e`  |
| 1685   | Layout 5  | `fef9612f717e`  |
| 1680   | Layout 5  | `fef9612f717e`  |
| 1674   | Layout 5  | `fef9612f717e`  |
| 1668   | Layout 5  | `fef9612f717e`  |
| 1659   | Layout 5  | `fef9612f717e`  |
| 1649   | Layout 5  | `fef9612f717e`  |
| 1642   | Layout 5  | `fef9612f717e`  |
| 1636   | Layout 5  | `fef9612f717e`  |
| 1628   | Layout 5  | `fef9612f717e`  |
| 1622   | Layout 5  | `fef9612f717e`  |
| 1614   | Layout 5  | `fef9612f717e`  |
| 1608   | Layout 5  | `fef9612f717e`  |
| 1602   | Layout 5  | `fef9612f717e`  |
| 1598   | Layout 5  | `fef9612f717e`  |
| 1594   | Layout 5  | `fef9612f717e`  |
| 1590   | Layout 5  | `fef9612f717e`  |
| 1587   | Layout 5  | `fef9612f717e`  |
| 1584   | Layout 5  | `fef9612f717e`  |
| 1579   | Layout 5  | `fef9612f717e`  |
| 1572   | Layout 5  | `fef9612f717e`  |
| 1565   | Layout 5  | `fef9612f717e`  |
| 1559   | Layout 5  | `fef9612f717e`  |
| 1554   | Layout 5  | `fef9612f717e`  |
| 1547   | Layout 5  | `fef9612f717e`  |
| 1537   | Layout 5  | `fef9612f717e`  |
| 1529   | Layout 5  | `fef9612f717e`  |
| 1524   | Layout 5  | `fef9612f717e`  |
| 1519   | Layout 5  | `fef9612f717e`  |
| 1509   | Layout 5  | `fef9612f717e`  |
| 1506   | Layout 5  | `fef9612f717e`  |
| 1504   | Layout 5  | `fef9612f717e`  |
| 1500   | Layout 5  | `fef9612f717e`  |
| 1493   | Layout 5  | `fef9612f717e`  |
| 1489   | Layout 5  | `fef9612f717e`  |
| 1485   | Layout 5  | `fef9612f717e`  |
| 1481   | Layout 5  | `fef9612f717e`  |
| 1474   | Layout 5  | `fef9612f717e`  |
| 1466   | Layout 5  | `fef9612f717e`  |
| 1462   | Layout 5  | `fef9612f717e`  |
| 1459   | Layout 5  | `fef9612f717e`  |
| 1453   | Layout 5  | `fef9612f717e`  |
| 1450   | Layout 5  | `fef9612f717e`  |
| 1445   | Layout 5  | `fef9612f717e`  |
| 1439   | Layout 5  | `fef9612f717e`  |
| 1433   | Layout 5  | `fef9612f717e`  |
| 1430   | Layout 5  | `fef9612f717e`  |
| 1426   | Layout 5  | `fef9612f717e`  |
| 1421   | Layout 5  | `fef9612f717e`  |
| 1417   | Layout 5  | `fef9612f717e`  |
| 1416   | Layout 5  | `fef9612f717e`  |
| 1409   | Layout 5  | `fef9612f717e`  |
| 1405   | Layout 5  | `fef9612f717e`  |
| 1401   | Layout 5  | `fef9612f717e`  |
| 1396   | Layout 5  | `fef9612f717e`  |
| 1391   | Layout 5  | `fef9612f717e`  |
| 1390   | Layout 5  | `fef9612f717e`  |
| 1386   | Layout 5  | `fef9612f717e`  |
| 1381   | Layout 5  | `fef9612f717e`  |
| 1379   | Layout 5  | `fef9612f717e`  |
| 1372   | Layout 5  | `fef9612f717e`  |
| 1366   | Layout 5  | `fef9612f717e`  |
| 1364   | Layout 5  | `fef9612f717e`  |
| 1363   | Layout 5  | `fef9612f717e`  |
| 1360   | Layout 5  | `fef9612f717e`  |
| 1358   | Layout 5  | `fef9612f717e`  |
| 1355   | Layout 5  | `fef9612f717e`  |
| 1351   | Layout 5  | `fef9612f717e`  |
| 1348   | Layout 5  | `fef9612f717e`  |
| 1346   | Layout 5  | `fef9612f717e`  |
| 1341   | Layout 5  | `fef9612f717e`  |
| 1340   | Layout 5  | `fef9612f717e`  |
| 1338   | Layout 5  | `fef9612f717e`  |
| 1335   | Layout 5  | `fef9612f717e`  |
| 1333   | Layout 5  | `fef9612f717e`  |
| 1329   | Layout 5  | `fef9612f717e`  |
| 1327   | Layout 5  | `fef9612f717e`  |
| 1324   | Layout 5  | `fef9612f717e`  |
| 1321   | Layout 5  | `fef9612f717e`  |
| 1319   | Layout 5  | `fef9612f717e`  |
| 1318   | Layout 5  | `fef9612f717e`  |
| 1316   | Layout 5  | `fef9612f717e`  |
| 1313   | Layout 5  | `fef9612f717e`  |
| 1311   | Layout 5  | `fef9612f717e`  |
| 1309   | Layout 5  | `fef9612f717e`  |
| 1304   | Layout 5  | `fef9612f717e`  |
| 1292   | Layout 5  | `fef9612f717e`  |
| 1286   | Layout 5  | `fef9612f717e`  |
| 1280   | Layout 5  | `fef9612f717e`  |
| 1276   | Layout 5  | `fef9612f717e`  |
| 1267   | Layout 5  | `fef9612f717e`  |
| 1261   | Layout 5  | `fef9612f717e`  |
| 1256   | Layout 5  | `fef9612f717e`  |
| 1250   | Layout 5  | `fef9612f717e`  |
| 1246   | Layout 5  | `fef9612f717e`  |
| 1239   | Layout 5  | `fef9612f717e`  |
| 1230   | Layout 5  | `fef9612f717e`  |
| 1226   | Layout 5  | `fef9612f717e`  |
| 1220   | Layout 5  | `fef9612f717e`  |
| 1217   | Layout 5  | `fef9612f717e`  |
| 1211   | Layout 5  | `fef9612f717e`  |
| 1210   | Layout 5  | `fef9612f717e`  |
| 1208   | Layout 5  | `fef9612f717e`  |
| 1203   | Layout 5  | `fef9612f717e`  |
| 1197   | Layout 5  | `fef9612f717e`  |
| 1194   | Layout 5  | `fef9612f717e`  |
| 1192   | Layout 5  | `fef9612f717e`  |
| 1187   | Layout 5  | `fef9612f717e`  |
| 1183   | Layout 5  | `fef9612f717e`  |
| 1177   | Layout 5  | `fef9612f717e`  |
| 1173   | Layout 5  | `fef9612f717e`  |
| 1167   | Layout 5  | `fef9612f717e`  |
| 1164   | Layout 5  | `fef9612f717e`  |
| 1156   | Layout 5  | `fef9612f717e`  |
| 1149   | Layout 5  | `fef9612f717e`  |
| 1144   | Layout 5  | `fef9612f717e`  |
| 1137   | Layout 5  | `fef9612f717e`  |
| 1132   | Layout 5  | `fef9612f717e`  |
| 1127   | Layout 5  | `fef9612f717e`  |
| 1122   | Layout 5  | `fef9612f717e`  |
| 1118   | Layout 5  | `fef9612f717e`  |
| 1114   | Layout 5  | `fef9612f717e`  |
| 1109   | Layout 5  | `fef9612f717e`  |
| 1102   | Layout 5  | `fef9612f717e`  |
| 1096   | Layout 5  | `fef9612f717e`  |
| 1088   | Layout 5  | `fef9612f717e`  |
| 1081   | Layout 5  | `fef9612f717e`  |
| 1076   | Layout 5  | `fef9612f717e`  |
| 1069   | Layout 5  | `fef9612f717e`  |
| 1064   | Layout 4  | `fef9612f717e`  |
| 1058   | Layout 3  | `fef9612f717e`  |
| 1051   | Layout 3  | `fef9612f717e`  |
| 1044   | Layout 3  | `fef9612f717e`  |
| 1036   | Layout 3  | `fef9612f717e`  |
| 1026   | Layout 3  | `fef9612f717e`  |
| 1016   | Layout 3  | `fef9612f717e`  |
| 1009   | Layout 3  | `fef9612f717e`  |
| 1005   | Layout 3  | `fef9612f717e`  |
| 1000   | Layout 3  | `fef9612f717e`  |
| 998    | Layout 3  | `fef9612f717e`  |
| 990    | Layout 3  | `fef9612f717e`  |
| 979    | Layout 3  | `fef9612f717e`  |
| 972    | Layout 2  | `fef9612f717e`  |
| 963    | Layout 2  | `fef9612f717e`  |
| 955    | Layout 2  | `fef9612f717e`  |
| 946    | Layout 2  | `fef9612f717e`  |
| 938    | Layout 2  | `fef9612f717e`  |
| 927    | Layout 2  | `fef9612f717e`  |
| 911    | Layout 2  | `fef9612f717e`  |
| 904    | Layout 2  | `fef9612f717e`  |
| 899    | Layout 2  | `fef9612f717e`  |
| 894    | Layout 2  | `fef9612f717e`  |
| 885    | Layout 2  | `fef9612f717e`  |
| 879    | Layout 2  | `fef9612f717e`  |
| 872    | Layout 2  | `fef9612f717e`  |
| 864    | Layout 2  | `fef9612f717e`  |
| 855    | Layout 2  | `fef9612f717e`  |
| 853    | Layout 2  | `fef9612f717e`  |
| 845    | Layout 2  | `fef9612f717e`  |
| 837    | Layout 2  | `fef9612f717e`  |
| 829    | Layout 2  | `fef9612f717e`  |
| 822    | Layout 2  | `fef9612f717e`  |
| 814    | Layout 2  | `fef9612f717e`  |
| 805    | Layout 2  | `fef9612f717e`  |
| 794    | Layout 1  | `fef9612f717e`  |
| 787    | Layout 1  | `fef9612f717e`  |
| 780    | Layout 1  | `fef9612f717e`  |
| 771    | Layout 1  | `fef9612f717e`  |
| 760    | Layout 1  | `fef9612f717e`  |
| 748    | Layout 1  | `fef9612f717e`  |
| 741    | Layout 1  | `fef9612f717e`  |
| 736    | Layout 1  | `fef9612f717e`  |
| 731    | Layout 1  | `fef9612f717e`  |
| 723    | Layout 1  | `fef9612f717e`  |
| 711    | Layout 1  | `fef9612f717e`  |
| 707    | Layout 1  | `fef9612f717e`  |
| 697    | Layout 1  | `fef9612f717e`  |
| 689    | Layout 1  | `fef9612f717e`  |
| 683    | Layout 1  | `fef9612f717e`  |
| 678    | Layout 1  | `fef9612f717e`  |
| 670    | Layout 1  | `fef9612f717e`  |
| 661    | Layout 1  | `fef9612f717e`  |
| 656    | Layout 1  | `fef9612f717e`  |
| 652    | Layout 1  | `fef9612f717e`  |
| 643    | Layout 1  | `fef9612f717e`  |
| 637    | Layout 1  | `fef9612f717e`  |
| 630    | Layout 1  | `fef9612f717e`  |
| 627    | Layout 1  | `fef9612f717e`  |
| 621    | Layout 1  | `fef9612f717e`  |
| 617    | Layout 1  | `fef9612f717e`  |
| 615    | Layout 1  | `fef9612f717e`  |
| 606    | Layout 1  | `fef9612f717e`  |
| 599    | Layout 1  | `fef9612f717e`  |
| 592    | Layout 1  | `fef9612f717e`  |
| 586    | Layout 1  | `fef9612f717e`  |
| 577    | Layout 1  | `fef9612f717e`  |
| 569    | Layout 1  | `fef9612f717e`  |
| 561    | Layout 1  | `fef9612f717e`  |
| 554    | Layout 1  | `fef9612f717e`  |
| 542    | Layout 1  | `fef9612f717e`  |
| 532    | Layout 1  | `fef9612f717e`  |
| 531    | Layout 1  | `fef9612f717e`  |
| 526    | Layout 1  | `fef9612f717e`  |
| 521    | Layout 1  | `fef9612f717e`  |
| 517    | Layout 1  | `fef9612f717e`  |
| 510    | Layout 1  | `fef9612f717e`  |
| 508    | Layout 1  | `fef9612f717e`  |
| 504    | Layout 1  | `fef9612f717e`  |
| 497    | Layout 1  | `fef9612f717e`  |
| 491    | Layout 1  | `fef9612f717e`  |
| 485    | Layout 1  | `fef9612f717e`  |
| 478    | Layout 1  | `fef9612f717e`  |
| 472    | Layout 1  | `fef9612f717e`  |
| 466    | Layout 1  | `fef9612f717e`  |
| 457    | Layout 1  | `fef9612f717e`  |
| 452    | Layout 1  | `fef9612f717e`  |
| 449    | Layout 1  | `fef9612f717e`  |
| 435    | Layout 1  | `fef9612f717e`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 11

### File Layout

| Offset                    | Type                     | Field              | Notes                                                    |
| ------------------------- | ------------------------ | ------------------ | -------------------------------------------------------- |
| `+0x00`                   | char[4]                  | magic              | ASCII `PABR`                                             |
| `+0x04`                   | u32                      | row_count          | Number of area colours                                   |
| `+0x08`                   | Row[row_count]           | rows               | See Row                                                  |
| `rows+0x00`               | State Entry[10]          | state_entries      | No count in the file; see State Entry Count             |
| `rows+0x64`               | u32                      | radio_count        | Number of `radio_entries`                                |
| `rows+0x68`               | Radio Entry[radio_count] | radio_entries      | See Radio Entry                                          |
| `radio_entries+0x00`      | u32                      | unknown_tail_count | Number of `unknown_tail` bytes                           |
| `radio_entries+0x04`      | u8[unknown_tail_count]   | unknown_tail       | 17 values from `0` to `60` in rising order on client 3482 |
| `unknown_tail+0x00`       | String Table             | string_table       | See String Table                                         |
| `string_table+0x00`       | u32                      | string_table_start | Offset of the string table, where `unknown_tail` ends    |
| `string_table+0x04`       | u32                      | zero               | `0`                                                      |

### Row (28 bytes)

| Offset  | Type   | Field               | Notes                                                                                     |
| ------- | ------ | ------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u32    | color               | Area colour as `0x00RRGGBB`; each colour once                                             |
| `+0x04` | u32    | color_dup           | Equals `color` on every row                                                               |
| `+0x08` | u32[4] | bgm_states          | Indexes into `strings`: four states of the Wwise `BGM` state group (`W01_Balenos_Exploration_Motivated`); see BGM State Slots |
| `+0x18` | u32    | bank_no_environment | Ambience: the Wwise `ENV_INDEX_<n>` state; `0` on 226 of 1,256 rows (client 3482)         |

The rows are in no colour order.

### State Entry (10 bytes)

| Offset  | Type | Field       | Notes                                                                             |
| ------- | ---- | ----------- | --------------------------------------------------------------------------------- |
| `+0x00` | u8   | unknown_00  | `0` to `9`, each once, in no order (client 3482)                                  |
| `+0x01` | u8   | unknown_01  | `51` to `55`, or `255` on four entries                                             |
| `+0x02` | u32  | state_group | Index into `strings`: the Wwise state group, `BGM` on every entry                 |
| `+0x06` | u32  | state_name  | Index into `strings`: the state (`W00_ArenaOfSolare_Round_Start`)                 |

### Radio Entry (17 bytes)

| Offset  | Type | Field        | Notes                                                                                   |
| ------- | ---- | ------------ | --------------------------------------------------------------------------------------- |
| `+0x00` | u32  | unknown_00   | `1` to `10` in file order on client 3482                                                |
| `+0x04` | u32  | unknown_04   | Index into `strings`: `Game_Start`, `Radio_Off` or an empty string                      |
| `+0x08` | u32  | channel_name | Index into `strings`: the channel title (`City Jazz Vibes (feat. Jazz in Black Desert)`), UTF-16LE; empty for entries 1 and 2 |
| `+0x0C` | u32  | event_name   | Index into `strings`: the Wwise event (`BGM_Radio_Chanel_01`, `BGM_Radio_off`)           |
| `+0x10` | u8   | unknown_10   | `1` on the eight channels, `0` on entries 1 and 2                                       |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                                  |
| ------- | ------------------ | ------------ | ---------------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                                                      |
| `+0x04` | pstr[string_count] | strings      | State and event names, UTF-8; the channel titles and one empty string UTF-16LE; a string several rows use is stored once |

## Layout 10

The radio entries have no leading `unknown_00`. Only the Radio Entry
differs from Layout 11.

### Radio Entry (13 bytes)

| Offset  | Type | Field        | Notes                                                    |
| ------- | ---- | ------------ | -------------------------------------------------------- |
| `+0x00` | u32  | unknown_04   | Index into `strings`: `Game_Start`, `Radio_Off` or empty |
| `+0x04` | u32  | channel_name | Index into `strings`: the channel title                  |
| `+0x08` | u32  | event_name   | Index into `strings`: the Wwise event                    |
| `+0x0C` | u8   | unknown_10   | `1` on the eight channels                                |

## Layout 9

Nine state entries. Only the File Layout differs from Layout 10.

### File Layout

| Offset                    | Type                     | Field              | Notes                                                    |
| ------------------------- | ------------------------ | ------------------ | -------------------------------------------------------- |
| `+0x00`                   | char[4]                  | magic              | ASCII `PABR`                                             |
| `+0x04`                   | u32                      | row_count          | Number of area colours                                   |
| `+0x08`                   | Row[row_count]           | rows               | See Row                                                  |
| `rows+0x00`               | State Entry[9]           | state_entries      | No count in the file; keys `0` to `8`                    |
| `rows+0x5A`               | u32                      | radio_count        | Number of `radio_entries`                                |
| `rows+0x5E`               | Radio Entry[radio_count] | radio_entries      | See Radio Entry                                          |
| `radio_entries+0x00`      | u32                      | unknown_tail_count | Number of `unknown_tail` bytes                           |
| `radio_entries+0x04`      | u8[unknown_tail_count]   | unknown_tail       | The same 17 values as on client 3482                     |
| `unknown_tail+0x00`       | String Table             | string_table       | See String Table                                         |
| `string_table+0x00`       | u32                      | string_table_start | Offset of the string table                               |
| `string_table+0x04`       | u32                      | zero               | `0`                                                      |

## Layout 8

Eight state entries. Only the File Layout differs from Layout 9.

### File Layout

| Offset                    | Type                     | Field              | Notes                                                    |
| ------------------------- | ------------------------ | ------------------ | -------------------------------------------------------- |
| `+0x00`                   | char[4]                  | magic              | ASCII `PABR`                                             |
| `+0x04`                   | u32                      | row_count          | Number of area colours                                   |
| `+0x08`                   | Row[row_count]           | rows               | See Row                                                  |
| `rows+0x00`               | State Entry[8]           | state_entries      | No count in the file; keys `0` to `7`                    |
| `rows+0x50`               | u32                      | radio_count        | `7` on client 1945, `10` on client 1950                  |
| `rows+0x54`               | Radio Entry[radio_count] | radio_entries      | See Radio Entry                                          |
| `radio_entries+0x00`      | u32                      | unknown_tail_count | Number of `unknown_tail` bytes                           |
| `radio_entries+0x04`      | u8[unknown_tail_count]   | unknown_tail       | `0, 2, 3, 4, 8` on client 1945, the 17 values of client 3482 on 1950 |
| `unknown_tail+0x00`       | String Table             | string_table       | See String Table                                         |
| `string_table+0x00`       | u32                      | string_table_start | Offset of the string table                               |
| `string_table+0x04`       | u32                      | zero               | `0`                                                      |

## Layout 7

Eight state entries and no radio entries or tail. Only the File Layout
differs from Layout 8.

### File Layout

| Offset                    | Type                     | Field              | Notes                                                    |
| ------------------------- | ------------------------ | ------------------ | -------------------------------------------------------- |
| `+0x00`                   | char[4]                  | magic              | ASCII `PABR`                                             |
| `+0x04`                   | u32                      | row_count          | Number of area colours                                   |
| `+0x08`                   | Row[row_count]           | rows               | See Row                                                  |
| `rows+0x00`               | State Entry[8]           | state_entries      | No count in the file; keys `0` to `7`                    |
| `rows+0x50`               | String Table             | string_table       | See String Table                                         |
| `string_table+0x00`       | u32                      | string_table_start | Offset of the string table                               |
| `string_table+0x04`       | u32                      | zero               | `0`                                                      |

## Layout 6

Five state entries and no radio entries or tail. Only the File Layout
differs from Layout 7.

### File Layout

| Offset                    | Type                     | Field              | Notes                                                    |
| ------------------------- | ------------------------ | ------------------ | -------------------------------------------------------- |
| `+0x00`                   | char[4]                  | magic              | ASCII `PABR`                                             |
| `+0x04`                   | u32                      | row_count          | Number of area colours                                   |
| `+0x08`                   | Row[row_count]           | rows               | See Row                                                  |
| `rows+0x00`               | State Entry[5]           | state_entries      | No count in the file; keys `0` to `4`                    |
| `rows+0x32`               | String Table             | string_table       | See String Table                                         |
| `string_table+0x00`       | u32                      | string_table_start | Offset of the string table                               |
| `string_table+0x04`       | u32                      | zero               | `0`                                                      |

## Layout 5

The sound bank system before Wwise: per area colour a sound bank and a
music number for each of 18 situations, and no state entries. The string
table is empty. The File Layout and the Row differ from Layout 6.

### File Layout

| Offset              | Type           | Field              | Notes                                   |
| ------------------- | -------------- | ------------------ | --------------------------------------- |
| `+0x00`             | char[4]        | magic              | ASCII `PABR`                            |
| `+0x04`             | u32            | row_count          | Number of area colours                  |
| `+0x08`             | Row[row_count] | rows               | See Row                                 |
| `rows+0x00`         | String Table   | string_table       | `string_count` `0` on client 1784       |
| `string_table+0x00` | u32            | string_table_start | Offset of the string table              |
| `string_table+0x04` | u32            | zero               | `0`                                     |

### Row (160 bytes)

| Offset  | Type    | Field               | Notes                                                           |
| ------- | ------- | ------------------- | --------------------------------------------------------------- |
| `+0x00` | u32     | color               | Area colour as `0x00RRGGBB`; each colour once                   |
| `+0x04` | u32     | color_dup           | Equals `color` on every row                                     |
| `+0x08` | u32[18] | bank_nos            | Sound bank per situation, in the order of Situations            |
| `+0x50` | u32[18] | music_indexes       | Music number in that bank per situation, same order             |
| `+0x98` | u8      | unknown_98          | `1` on every row of every client. See Open Questions            |
| `+0x99` | bytes[3] | padding_99         | `0`, alignment to the next u32                                  |
| `+0x9C` | u32     | bank_no_environment | Ambience bank                                                   |

## Layout 4

17 situations: slots 0 to 15 of Situations, then `Undersea`. Only the Row
differs from Layout 5.

### Row (152 bytes)

| Offset  | Type     | Field               | Notes |
| ------- | -------- | ------------------- | ----- |
| `+0x00` | u32      | color               |       |
| `+0x04` | u32      | color_dup           |       |
| `+0x08` | u32[17]  | bank_nos            |       |
| `+0x4C` | u32[17]  | music_indexes       |       |
| `+0x90` | u8       | unknown_98          |       |
| `+0x91` | bytes[3] | padding_99          | Alignment |
| `+0x94` | u32      | bank_no_environment |       |

## Layout 3

15 situations: slots 0 to 13 of Situations, then `Undersea`. Only the Row
differs from Layout 4.

### Row (136 bytes)

| Offset  | Type     | Field               | Notes |
| ------- | -------- | ------------------- | ----- |
| `+0x00` | u32      | color               |       |
| `+0x04` | u32      | color_dup           |       |
| `+0x08` | u32[15]  | bank_nos            |       |
| `+0x44` | u32[15]  | music_indexes       |       |
| `+0x80` | u8       | unknown_98          |       |
| `+0x81` | bytes[3] | padding_99          | Alignment |
| `+0x84` | u32      | bank_no_environment |       |

## Layout 2

14 situations: slots 0 to 12 of Situations, then `Undersea`. Only the Row
differs from Layout 3.

### Row (128 bytes)

| Offset  | Type     | Field               | Notes |
| ------- | -------- | ------------------- | ----- |
| `+0x00` | u32      | color               |       |
| `+0x04` | u32      | color_dup           |       |
| `+0x08` | u32[14]  | bank_nos            |       |
| `+0x40` | u32[14]  | music_indexes       |       |
| `+0x78` | u8       | unknown_98          |       |
| `+0x79` | bytes[3] | padding_99          | Alignment |
| `+0x7C` | u32      | bank_no_environment |       |

## Layout 1

A row count and the rows, with no `PABR` magic and no string table. A row has
13 situations: slots 0 to 11 of Situations, then `Undersea`.

### File Layout

| Offset  | Type           | Field     | Notes                                                |
| ------- | -------------- | --------- | ---------------------------------------------------- |
| `+0x00` | u32            | row_count | Number of area colours                               |
| `+0x04` | Row[row_count] | rows      | See Row. The file ends after the last row            |

### Row (120 bytes)

| Offset  | Type     | Field               | Notes |
| ------- | -------- | ------------------- | ----- |
| `+0x00` | u32      | color               |       |
| `+0x04` | u32      | color_dup           |       |
| `+0x08` | u32[13]  | bank_nos            |       |
| `+0x3C` | u32[13]  | music_indexes       |       |
| `+0x70` | u8       | unknown_98          |       |
| `+0x71` | bytes[3] | padding_99          | Alignment |
| `+0x74` | u32      | bank_no_environment |       |

## Situations

The order of `bank_nos` and `music_indexes` in Layout 5, with the column
pair of the version 1784 server sheet each slot matches:

| Slot | Columns                                              |
| ---- | ---------------------------------------------------- |
| 0    | `BankNo_NormaiDay`, `MusicIdx_NormaiDay`             |
| 1    | `BankNo_NormaiNight`, `MusicIdx_NormaiNight`         |
| 2    | `BankNo_CombatLv1`, `MusicIdx_CombatLv1`             |
| 3    | `BankNo_CombatLv2`, `MusicIdx_CombatLv2`             |
| 4    | `BankNo_CombatNightLv1`, `MusicIdx_CombatNightLv1`   |
| 5    | `BankNo_CombatNightLv2`, `MusicIdx_CombatNightLv2`   |
| 6    | `BankNo_CombatBoss`, `MusicIdx_CombatBoss`           |
| 7    | `BankNo_CombatHpLow`, `MusicIdx_CombatHpLow`         |
| 8    | `BankNo_Riding`, `MusicIdx_Riding`                   |
| 9    | `BankNo_Racing`, `MusicIdx_Racing`                   |
| 10   | `BankNo_VillageSiege`, `MusicIdx_VillageSiege`       |
| 11   | `BankNo_Siegewarfare`, `MusicIdx_Siegewarfare`       |
| 12   | `BankNo_GuildTeamBattle`, `MusicIdx_GuildTeamBattle` |
| 13   | `BankNo_BattleRoyale`, `MusicIdx_BattleRoyale`       |
| 14   | `BankNo_BattleRoyaleLobby`, `MusicIdx_BattleRoyaleLobby` |
| 15   | `BankNo_BattleRoyaleLostRegion`, `MusicIdx_BattleRoyaleLostRegion` |
| 16   | `BankNo_NationSiegeStart`, `MusicIdx_NationSiegeStart` |
| 17   | `BankNo_Undersea`, `MusicIdx_Undersea`               |

The app's Bank:Music column lists the pairs of a row as `bank:music` in this
order, with a dash for a situation Layouts 1 to 4 lack. Their slots
are placed by the music numbers. The first colour (`0xBE3232`) holds `21, 23,
22, 22, 22, 22, 237, 246, 221, 223, 243, 244, 245` in slots 0 to 12 on clients
829 and 1109, and `21` in the last slot of clients 794, 829 and 1109. Clients 1058, 1064 and
1069 hold the same 796 colours, and each slot of the two shorter rows has the
same bank and music number as its Layout 5 slot on every colour.

## State Entry Count

No field holds the number of state entries. It grew from 5 (clients 1866
to 1908) to 8 (1914 to 1950), 9 (1958) and 10 (2000 and later), one entry per new
key, so each count is its own layout. A reader can only check a count by
walking the rest of the file to the string table. The parser tries the
layouts in client order and keeps the first whose parts end at the string
table.

## BGM State Slots

The names the four `bgm_states` slots hold most often on client 3482
(the part after the area prefix, `W01_Balenos_`):

| Slot | Most frequent names                                                        |
| ---- | -------------------------------------------------------------------------- |
| 0    | `Exploration_Motivated` (294 rows), `Exploration_Peaceful` (105)           |
| 1    | `Exploration_Motivated` (293), `Exploration_Peaceful` (105), `Battle_General` (84) |
| 2    | `Battle_Boss` (866)                                                        |
| 3    | `Exploration_Motivated` (293), `Exploration_Peaceful` (105), `Diving` (83) |

Areas with combat or underwater music fill slot 1 with a `Battle_General`
and slot 3 with a `Diving` state; elsewhere slots 0, 1 and 3 hold the same
state.

## Field Names

The `AudioMap_Table` sheet of the version 1784 server datasheets has the
columns `Index`, `RegionGroupKey`, `R`, `G`, `B`, `AreaName`,
`BankNo_Environment` and a `BankNo_` and `MusicIdx_` pair per situation.
Joined on `R`, `G`, `B` = `color`, 811 of 811 sheet rows have a Layout 5 row
(client 1784). `bank_no_environment` matches on 811 of 811, the 18
`music_indexes` on 811 of 811 each. `bank_nos` slot 7 matches on 811 of 811
and the other 17 slots on 810: the sheet row `1087` holds bank `109` in them
where the file holds `110`. `Index`, `RegionGroupKey` and the `AreaName`
note are not in the file.

In Layout 11, `bank_no_environment` equals the client 1784 value on 810 of
the 811 colours both clients have (client 3482), and every value is an
`ENV_INDEX_<n>` state of `sound2022/wwise_ids.h`. That header lists the
`bgm_states` and `state_name` strings under the `BGM` state group, and
the radio `event_name` strings under its events. The `AudioRenewal_Table`
sheet of client 1784 has the columns `Index`, `AudioStateGroupName`,
`AudioStateName` and `ContentsGroupKey` and no rows; it fits the State
Entry, but with no rows no value can confirm it.

## Open Questions

### BGM State Slot Meaning

Which situation each `bgm_states` slot plays is not confirmed. The names
point at normal play (slot 0), combat (slot 1), boss fights (slot 2) and
underwater (slot 3), the Layout 5 situations `NormaiDay`, `CombatLv1`,
`CombatBoss` and `Undersea`.

### State Entry Keys

`unknown_00` of the state entries runs `0` to `9` and `unknown_01` holds
`51` to `55` or `255`. The states (`W00_ArenaOfSolare_Round_Start`,
`W00_Ocean_Battle_PVP`, `W01_PapuCrioWar_Default`) suggest a key per
special situation (an arena round, a sea battle); `unknown_01` may be a
contents group or a priority.

### Radio Tail

`unknown_tail` (17 rising values up to `60`) follows the radio entries and
matches no key in the file.

### What Fills the Third Music Source

In the game code of client 1784 the row's constructor sets `unknown_98` to `1`
and the sheet loader has no column for it, so it is `1` on every row. The code
that changes the music takes the bank and music numbers from the row of this
file, from the region row, or from an array of the same blocks for boxes in the
world. It reads the byte for the third source only, where `0` keeps the music
and still changes the environment sound. So the byte has no effect in this
file. Which file fills the array is open.
