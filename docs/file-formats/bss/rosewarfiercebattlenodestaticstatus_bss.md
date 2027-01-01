# `rosewarfiercebattlenodestaticstatus.bss` Format

## Purpose

The links between the Rose War sanctums: one row per fierce battle key with
four u64-counted lists of fierce battle keys, the key itself last. The
first two lists hold the neighbouring sanctums toward the Kamasylvia end
(sanctum `1`) and toward the O'dyllita end (sanctum `11`). On client 3474
sanctums `1` to `7` and `11` to `17` form two lanes per side that meet at
`4`, `7`, `14` and `17`; `8` to `10`, `18` to `20` and the gimmick
sanctums `21` and `22` have empty lists.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                      | Bytes | Records | Row bytes               |
| ------ | -------------- | ----------------------------------------- | ----- | ------- | ----------------------- |
| 2      | 3561 and later | `rosewarfiercebattlenodestaticstatus.bss` | 1,036 | 22 Row  | 36 to 56, 46 on average |
| 1      | 2575 to 3537   | `rosewarfiercebattlenodestaticstatus.bss` | 880   | 22 Row  | 34 to 44, 39 on average |

| Layout | File                                      | Known         | Unknown       |
| ------ | ----------------------------------------- | ------------- | ------------- |
| 2      | `rosewarfiercebattlenodestaticstatus.bss` | 588 B (56.8%) | 448 B (43.2%) |
| 1      | `rosewarfiercebattlenodestaticstatus.bss` | 480 B (54.5%) | 400 B (45.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `c20e03f6c3e5`  |
| 3561   | Layout 2             | `c20e03f6c3e5`  |
| 3537   | Layout 1             | `c20e03f6c3e5`  |
| 3483   | Layout 1             | `c20e03f6c3e5`  |
| 3482   | Layout 1             | `c20e03f6c3e5`  |
| 3474   | Layout 1             | `c20e03f6c3e5`  |
| 3473   | Layout 1             | `c20e03f6c3e5`  |
| 3464   | Layout 1             | `c20e03f6c3e5`  |
| 3458   | Layout 1             | `c20e03f6c3e5`  |
| 3454   | Layout 1             | `c20e03f6c3e5`  |
| 3444   | Layout 1             | `c20e03f6c3e5`  |
| 3435   | Layout 1             | `c20e03f6c3e5`  |
| 3426   | Layout 1             | `c20e03f6c3e5`  |
| 3418   | Layout 1             | `c20e03f6c3e5`  |
| 3412   | Layout 1             | `c20e03f6c3e5`  |
| 3402   | Layout 1             | `c20e03f6c3e5`  |
| 3396   | Layout 1             | `c20e03f6c3e5`  |
| 3387   | Layout 1             | `c20e03f6c3e5`  |
| 3381   | Layout 1             | `c20e03f6c3e5`  |
| 3373   | Layout 1             | `c20e03f6c3e5`  |
| 3364   | Layout 1             | `c20e03f6c3e5`  |
| 3356   | Layout 1             | `c20e03f6c3e5`  |
| 3349   | Layout 1             | `c20e03f6c3e5`  |
| 3342   | Layout 1             | `c20e03f6c3e5`  |
| 3335   | Layout 1             | `c20e03f6c3e5`  |
| 3326   | Layout 1             | `c20e03f6c3e5`  |
| 3321   | Layout 1             | `c20e03f6c3e5`  |
| 3314   | Layout 1             | `c20e03f6c3e5`  |
| 3303   | Layout 1             | `c20e03f6c3e5`  |
| 3302   | Layout 1             | `c20e03f6c3e5`  |
| 3293   | Layout 1             | `c20e03f6c3e5`  |
| 3283   | Layout 1             | `c20e03f6c3e5`  |
| 3275   | Layout 1             | `c20e03f6c3e5`  |
| 3267   | Layout 1             | `c20e03f6c3e5`  |
| 3258   | Layout 1             | `c20e03f6c3e5`  |
| 3251   | Layout 1             | `c20e03f6c3e5`  |
| 3242   | Layout 1             | `c20e03f6c3e5`  |
| 3235   | Layout 1             | `c20e03f6c3e5`  |
| 3229   | Layout 1             | `c20e03f6c3e5`  |
| 3212   | Layout 1             | `c20e03f6c3e5`  |
| 3203   | Layout 1             | `c20e03f6c3e5`  |
| 3193   | Layout 1             | `c20e03f6c3e5`  |
| 3186   | Layout 1             | `c20e03f6c3e5`  |
| 3177   | Layout 1             | `c20e03f6c3e5`  |
| 3169   | Layout 1             | `c20e03f6c3e5`  |
| 3158   | Layout 1             | `c20e03f6c3e5`  |
| 3151   | Layout 1             | `c20e03f6c3e5`  |
| 3144   | Layout 1             | `c20e03f6c3e5`  |
| 3133   | Layout 1             | `c20e03f6c3e5`  |
| 3125   | Layout 1             | `c20e03f6c3e5`  |
| 3118   | Layout 1             | `c20e03f6c3e5`  |
| 3111   | Layout 1             | `c20e03f6c3e5`  |
| 3103   | Layout 1             | `c20e03f6c3e5`  |
| 3095   | Layout 1             | `c20e03f6c3e5`  |
| 3086   | Layout 1             | `c20e03f6c3e5`  |
| 3072   | Layout 1             | `c20e03f6c3e5`  |
| 3062   | Layout 1             | `c20e03f6c3e5`  |
| 3052   | Layout 1             | `c20e03f6c3e5`  |
| 3045   | Layout 1             | `c20e03f6c3e5`  |
| 3037   | Layout 1             | `c20e03f6c3e5`  |
| 3030   | Layout 1             | `c20e03f6c3e5`  |
| 3021   | Layout 1             | `c20e03f6c3e5`  |
| 3012   | Layout 1             | `c20e03f6c3e5`  |
| 3002   | Layout 1             | `c20e03f6c3e5`  |
| 2995   | Layout 1             | `c20e03f6c3e5`  |
| 2987   | Layout 1             | `c20e03f6c3e5`  |
| 2978   | Layout 1             | `c20e03f6c3e5`  |
| 2970   | Layout 1             | `c20e03f6c3e5`  |
| 2959   | Layout 1             | `c20e03f6c3e5`  |
| 2951   | Layout 1             | `c20e03f6c3e5`  |
| 2942   | Layout 1             | `c20e03f6c3e5`  |
| 2935   | Layout 1             | `c20e03f6c3e5`  |
| 2932   | Layout 1             | `c20e03f6c3e5`  |
| 2923   | Layout 1             | `c20e03f6c3e5`  |
| 2919   | Layout 1             | `c20e03f6c3e5`  |
| 2907   | Layout 1             | `c20e03f6c3e5`  |
| 2900   | Layout 1             | `c20e03f6c3e5`  |
| 2891   | Layout 1             | `c20e03f6c3e5`  |
| 2882   | Layout 1             | `c20e03f6c3e5`  |
| 2872   | Layout 1             | `c20e03f6c3e5`  |
| 2863   | Layout 1             | `c20e03f6c3e5`  |
| 2855   | Layout 1             | `c20e03f6c3e5`  |
| 2849   | Layout 1             | `c20e03f6c3e5`  |
| 2844   | Layout 1             | `c20e03f6c3e5`  |
| 2834   | Layout 1             | `c20e03f6c3e5`  |
| 2825   | Layout 1             | `c20e03f6c3e5`  |
| 2819   | Layout 1             | `c20e03f6c3e5`  |
| 2811   | Layout 1             | `c20e03f6c3e5`  |
| 2803   | Layout 1             | `c20e03f6c3e5`  |
| 2794   | Layout 1             | `c20e03f6c3e5`  |
| 2783   | Layout 1             | `c20e03f6c3e5`  |
| 2774   | Layout 1             | `c20e03f6c3e5`  |
| 2765   | Layout 1             | `c20e03f6c3e5`  |
| 2756   | Layout 1             | `c20e03f6c3e5`  |
| 2750   | Layout 1             | `c20e03f6c3e5`  |
| 2743   | Layout 1             | `c20e03f6c3e5`  |
| 2736   | Layout 1             | `c20e03f6c3e5`  |
| 2726   | Layout 1             | `c20e03f6c3e5`  |
| 2717   | Layout 1             | `c20e03f6c3e5`  |
| 2709   | Layout 1             | `c20e03f6c3e5`  |
| 2703   | Layout 1             | `c20e03f6c3e5`  |
| 2695   | Layout 1             | `c20e03f6c3e5`  |
| 2684   | Layout 1             | `c20e03f6c3e5`  |
| 2672   | Layout 1             | `c20e03f6c3e5`  |
| 2665   | Layout 1             | `c20e03f6c3e5`  |
| 2657   | Layout 1             | `c20e03f6c3e5`  |
| 2649   | Layout 1             | `c20e03f6c3e5`  |
| 2644   | Layout 1             | `c20e03f6c3e5`  |
| 2637   | Layout 1             | `c20e03f6c3e5`  |
| 2629   | Layout 1             | `c20e03f6c3e5`  |
| 2619   | Layout 1             | `c20e03f6c3e5`  |
| 2612   | Layout 1             | `c20e03f6c3e5`  |
| 2606   | Layout 1             | `c20e03f6c3e5`  |
| 2602   | Layout 1             | `c20e03f6c3e5`  |
| 2601   | Layout 1             | `c20e03f6c3e5`  |
| 2592   | Layout 1             | `c20e03f6c3e5`  |
| 2583   | Layout 1             | `c20e03f6c3e5`  |
| 2575   | Layout 1             | `c20e03f6c3e5`  |
| 2567   | No documented layout | `c20e03f6c3e5`  |
| 2560   | No documented layout | `c20e03f6c3e5`  |
| 2553   | No documented layout | `c20e03f6c3e5`  |
| 2545   | No documented layout | `c20e03f6c3e5`  |
| 2538   | No file              | `c20e03f6c3e5`  |
| 2529   | No file              | `c20e03f6c3e5`  |
| 2519   | No file              | `c20e03f6c3e5`  |
| 2513   | No file              | `c20e03f6c3e5`  |
| 2510   | No file              | `c20e03f6c3e5`  |
| 2507   | No file              | `c20e03f6c3e5`  |
| 2503   | No file              | `c20e03f6c3e5`  |
| 2498   | No file              | `c20e03f6c3e5`  |
| 2492   | No file              | `c20e03f6c3e5`  |
| 2487   | No file              | `c20e03f6c3e5`  |
| 2480   | No file              | `c20e03f6c3e5`  |
| 2474   | No file              | `c20e03f6c3e5`  |
| 2468   | No file              | `c20e03f6c3e5`  |
| 2460   | No file              | `c20e03f6c3e5`  |
| 2453   | No file              | `c20e03f6c3e5`  |
| 2444   | No file              | `c20e03f6c3e5`  |
| 2438   | No file              | `c20e03f6c3e5`  |
| 2434   | No file              | `c20e03f6c3e5`  |
| 2429   | No file              | `c20e03f6c3e5`  |
| 2421   | No file              | `c20e03f6c3e5`  |
| 2414   | No file              | `c20e03f6c3e5`  |
| 2407   | No file              | `c20e03f6c3e5`  |
| 2401   | No file              | `c20e03f6c3e5`  |
| 2397   | No file              | `c20e03f6c3e5`  |
| 2393   | No file              | `c20e03f6c3e5`  |
| 2384   | No file              | `c20e03f6c3e5`  |
| 2378   | No file              | `c20e03f6c3e5`  |
| 2372   | No file              | `c20e03f6c3e5`  |
| 2358   | No file              | `c20e03f6c3e5`  |
| 2352   | No file              | `c20e03f6c3e5`  |
| 2347   | No file              | `c20e03f6c3e5`  |
| 2343   | No file              | `c20e03f6c3e5`  |
| 2335   | No file              | `c20e03f6c3e5`  |
| 2327   | No file              | `c20e03f6c3e5`  |
| 2324   | No file              | `c20e03f6c3e5`  |
| 2319   | No file              | `c20e03f6c3e5`  |
| 2313   | No file              | `c20e03f6c3e5`  |
| 2308   | No file              | `c20e03f6c3e5`  |
| 2302   | No file              | `c20e03f6c3e5`  |
| 2295   | No file              | `c20e03f6c3e5`  |
| 2290   | No file              | `c20e03f6c3e5`  |
| 2284   | No file              | `c20e03f6c3e5`  |
| 2276   | No file              | `c20e03f6c3e5`  |
| 2269   | No file              | `c20e03f6c3e5`  |
| 2259   | No file              | `c20e03f6c3e5`  |
| 2250   | No file              | `c20e03f6c3e5`  |
| 2243   | No file              | `c20e03f6c3e5`  |
| 2235   | No file              | `c20e03f6c3e5`  |
| 2229   | No file              | `c20e03f6c3e5`  |
| 2224   | No file              | `c20e03f6c3e5`  |
| 2218   | No file              | `c20e03f6c3e5`  |
| 2215   | No file              | `c20e03f6c3e5`  |
| 2207   | No file              | `c20e03f6c3e5`  |
| 2203   | No file              | `c20e03f6c3e5`  |
| 2196   | No file              | `c20e03f6c3e5`  |
| 2192   | No file              | `c20e03f6c3e5`  |
| 2189   | No file              | `c20e03f6c3e5`  |
| 2183   | No file              | `c20e03f6c3e5`  |
| 2179   | No file              | `c20e03f6c3e5`  |
| 2171   | No file              | `c20e03f6c3e5`  |
| 2163   | No file              | `c20e03f6c3e5`  |
| 2156   | No file              | `c20e03f6c3e5`  |
| 2151   | No file              | `c20e03f6c3e5`  |
| 2147   | No file              | `c20e03f6c3e5`  |
| 2142   | No file              | `c20e03f6c3e5`  |
| 2138   | No file              | `c20e03f6c3e5`  |
| 2134   | No file              | `c20e03f6c3e5`  |
| 2130   | No file              | `c20e03f6c3e5`  |
| 2122   | No file              | `c20e03f6c3e5`  |
| 2107   | No file              | `c20e03f6c3e5`  |
| 2098   | No file              | `c20e03f6c3e5`  |
| 2089   | No file              | `c20e03f6c3e5`  |
| 2081   | No file              | `c20e03f6c3e5`  |
| 2073   | No file              | `c20e03f6c3e5`  |
| 2067   | No file              | `c20e03f6c3e5`  |
| 2063   | No file              | `c20e03f6c3e5`  |
| 2059   | No file              | `c20e03f6c3e5`  |
| 2052   | No file              | `c20e03f6c3e5`  |
| 2044   | No file              | `c20e03f6c3e5`  |
| 2039   | No file              | `c20e03f6c3e5`  |
| 2032   | No file              | `c20e03f6c3e5`  |
| 2025   | No file              | `c20e03f6c3e5`  |
| 2011   | No file              | `c20e03f6c3e5`  |
| 2005   | No file              | `c20e03f6c3e5`  |
| 2000   | No file              | `c20e03f6c3e5`  |
| 1996   | No file              | `c20e03f6c3e5`  |
| 1991   | No file              | `c20e03f6c3e5`  |
| 1985   | No file              | `c20e03f6c3e5`  |
| 1980   | No file              | `c20e03f6c3e5`  |
| 1969   | No file              | `c20e03f6c3e5`  |
| 1964   | No file              | `c20e03f6c3e5`  |
| 1958   | No file              | `c20e03f6c3e5`  |
| 1950   | No file              | `c20e03f6c3e5`  |
| 1945   | No file              | `c20e03f6c3e5`  |
| 1937   | No file              | `c20e03f6c3e5`  |
| 1933   | No file              | `c20e03f6c3e5`  |
| 1927   | No file              | `c20e03f6c3e5`  |
| 1921   | No file              | `c20e03f6c3e5`  |
| 1914   | No file              | `c20e03f6c3e5`  |
| 1908   | No file              | `c20e03f6c3e5`  |
| 1897   | No file              | `c20e03f6c3e5`  |
| 1892   | No file              | `c20e03f6c3e5`  |
| 1886   | No file              | `c20e03f6c3e5`  |
| 1881   | No file              | `c20e03f6c3e5`  |
| 1871   | No file              | `c20e03f6c3e5`  |
| 1866   | No file              | `c20e03f6c3e5`  |
| 1862   | No file              | `c20e03f6c3e5`  |
| 1854   | No file              | `c20e03f6c3e5`  |
| 1846   | No file              | `c20e03f6c3e5`  |
| 1838   | No file              | `c20e03f6c3e5`  |
| 1832   | No file              | `c20e03f6c3e5`  |
| 1826   | No file              | `c20e03f6c3e5`  |
| 1822   | No file              | `c20e03f6c3e5`  |
| 1818   | No file              | `c20e03f6c3e5`  |
| 1804   | No file              | `c20e03f6c3e5`  |
| 1794   | No file              | `c20e03f6c3e5`  |
| 1790   | No file              | `c20e03f6c3e5`  |
| 1784   | No file              | `c20e03f6c3e5`  |
| 1774   | No file              | `c20e03f6c3e5`  |
| 1771   | No file              | `c20e03f6c3e5`  |
| 1762   | No file              | `c20e03f6c3e5`  |
| 1759   | No file              | `c20e03f6c3e5`  |
| 1754   | No file              | `c20e03f6c3e5`  |
| 1749   | No file              | `c20e03f6c3e5`  |
| 1743   | No file              | `c20e03f6c3e5`  |
| 1737   | No file              | `c20e03f6c3e5`  |
| 1731   | No file              | `c20e03f6c3e5`  |
| 1725   | No file              | `c20e03f6c3e5`  |
| 1717   | No file              | `c20e03f6c3e5`  |
| 1710   | No file              | `c20e03f6c3e5`  |
| 1704   | No file              | `c20e03f6c3e5`  |
| 1698   | No file              | `c20e03f6c3e5`  |
| 1690   | No file              | `c20e03f6c3e5`  |
| 1685   | No file              | `c20e03f6c3e5`  |
| 1680   | No file              | `c20e03f6c3e5`  |
| 1674   | No file              | `c20e03f6c3e5`  |
| 1668   | No file              | `c20e03f6c3e5`  |
| 1659   | No file              | `c20e03f6c3e5`  |
| 1649   | No file              | `c20e03f6c3e5`  |
| 1642   | No file              | `c20e03f6c3e5`  |
| 1636   | No file              | `c20e03f6c3e5`  |
| 1628   | No file              | `c20e03f6c3e5`  |
| 1622   | No file              | `c20e03f6c3e5`  |
| 1614   | No file              | `c20e03f6c3e5`  |
| 1608   | No file              | `c20e03f6c3e5`  |
| 1602   | No file              | `c20e03f6c3e5`  |
| 1598   | No file              | `c20e03f6c3e5`  |
| 1594   | No file              | `c20e03f6c3e5`  |
| 1590   | No file              | `c20e03f6c3e5`  |
| 1587   | No file              | `c20e03f6c3e5`  |
| 1584   | No file              | `c20e03f6c3e5`  |
| 1579   | No file              | `c20e03f6c3e5`  |
| 1572   | No file              | `c20e03f6c3e5`  |
| 1565   | No file              | `c20e03f6c3e5`  |
| 1559   | No file              | `c20e03f6c3e5`  |
| 1554   | No file              | `c20e03f6c3e5`  |
| 1547   | No file              | `c20e03f6c3e5`  |
| 1537   | No file              | `c20e03f6c3e5`  |
| 1529   | No file              | `c20e03f6c3e5`  |
| 1524   | No file              | `c20e03f6c3e5`  |
| 1519   | No file              | `c20e03f6c3e5`  |
| 1509   | No file              | `c20e03f6c3e5`  |
| 1506   | No file              | `c20e03f6c3e5`  |
| 1504   | No file              | `c20e03f6c3e5`  |
| 1500   | No file              | `c20e03f6c3e5`  |
| 1493   | No file              | `c20e03f6c3e5`  |
| 1489   | No file              | `c20e03f6c3e5`  |
| 1485   | No file              | `c20e03f6c3e5`  |
| 1481   | No file              | `c20e03f6c3e5`  |
| 1474   | No file              | `c20e03f6c3e5`  |
| 1466   | No file              | `c20e03f6c3e5`  |
| 1462   | No file              | `c20e03f6c3e5`  |
| 1459   | No file              | `c20e03f6c3e5`  |
| 1453   | No file              | `c20e03f6c3e5`  |
| 1450   | No file              | `c20e03f6c3e5`  |
| 1445   | No file              | `c20e03f6c3e5`  |
| 1439   | No file              | `c20e03f6c3e5`  |
| 1433   | No file              | `c20e03f6c3e5`  |
| 1430   | No file              | `c20e03f6c3e5`  |
| 1426   | No file              | `c20e03f6c3e5`  |
| 1421   | No file              | `c20e03f6c3e5`  |
| 1417   | No file              | `c20e03f6c3e5`  |
| 1416   | No file              | `c20e03f6c3e5`  |
| 1409   | No file              | `c20e03f6c3e5`  |
| 1405   | No file              | `c20e03f6c3e5`  |
| 1401   | No file              | `c20e03f6c3e5`  |
| 1396   | No file              | `c20e03f6c3e5`  |
| 1391   | No file              | `c20e03f6c3e5`  |
| 1390   | No file              | `c20e03f6c3e5`  |
| 1386   | No file              | `c20e03f6c3e5`  |
| 1381   | No file              | `c20e03f6c3e5`  |
| 1379   | No file              | `c20e03f6c3e5`  |
| 1372   | No file              | `c20e03f6c3e5`  |
| 1366   | No file              | `c20e03f6c3e5`  |
| 1364   | No file              | `c20e03f6c3e5`  |
| 1363   | No file              | `c20e03f6c3e5`  |
| 1360   | No file              | `c20e03f6c3e5`  |
| 1358   | No file              | `c20e03f6c3e5`  |
| 1355   | No file              | `c20e03f6c3e5`  |
| 1351   | No file              | `c20e03f6c3e5`  |
| 1348   | No file              | `c20e03f6c3e5`  |
| 1346   | No file              | `c20e03f6c3e5`  |
| 1341   | No file              | `c20e03f6c3e5`  |
| 1340   | No file              | `c20e03f6c3e5`  |
| 1338   | No file              | `c20e03f6c3e5`  |
| 1335   | No file              | `c20e03f6c3e5`  |
| 1333   | No file              | `c20e03f6c3e5`  |
| 1329   | No file              | `c20e03f6c3e5`  |
| 1327   | No file              | `c20e03f6c3e5`  |
| 1324   | No file              | `c20e03f6c3e5`  |
| 1321   | No file              | `c20e03f6c3e5`  |
| 1319   | No file              | `c20e03f6c3e5`  |
| 1318   | No file              | `c20e03f6c3e5`  |
| 1316   | No file              | `c20e03f6c3e5`  |
| 1313   | No file              | `c20e03f6c3e5`  |
| 1311   | No file              | `c20e03f6c3e5`  |
| 1309   | No file              | `c20e03f6c3e5`  |
| 1304   | No file              | `c20e03f6c3e5`  |
| 1292   | No file              | `c20e03f6c3e5`  |
| 1286   | No file              | `c20e03f6c3e5`  |
| 1280   | No file              | `c20e03f6c3e5`  |
| 1276   | No file              | `c20e03f6c3e5`  |
| 1267   | No file              | `c20e03f6c3e5`  |
| 1261   | No file              | `c20e03f6c3e5`  |
| 1256   | No file              | `c20e03f6c3e5`  |
| 1250   | No file              | `c20e03f6c3e5`  |
| 1246   | No file              | `c20e03f6c3e5`  |
| 1239   | No file              | `c20e03f6c3e5`  |
| 1230   | No file              | `c20e03f6c3e5`  |
| 1226   | No file              | `c20e03f6c3e5`  |
| 1220   | No file              | `c20e03f6c3e5`  |
| 1217   | No file              | `c20e03f6c3e5`  |
| 1211   | No file              | `c20e03f6c3e5`  |
| 1210   | No file              | `c20e03f6c3e5`  |
| 1208   | No file              | `c20e03f6c3e5`  |
| 1203   | No file              | `c20e03f6c3e5`  |
| 1197   | No file              | `c20e03f6c3e5`  |
| 1194   | No file              | `c20e03f6c3e5`  |
| 1192   | No file              | `c20e03f6c3e5`  |
| 1187   | No file              | `c20e03f6c3e5`  |
| 1183   | No file              | `c20e03f6c3e5`  |
| 1177   | No file              | `c20e03f6c3e5`  |
| 1173   | No file              | `c20e03f6c3e5`  |
| 1167   | No file              | `c20e03f6c3e5`  |
| 1164   | No file              | `c20e03f6c3e5`  |
| 1156   | No file              | `c20e03f6c3e5`  |
| 1149   | No file              | `c20e03f6c3e5`  |
| 1144   | No file              | `c20e03f6c3e5`  |
| 1137   | No file              | `c20e03f6c3e5`  |
| 1132   | No file              | `c20e03f6c3e5`  |
| 1127   | No file              | `c20e03f6c3e5`  |
| 1122   | No file              | `c20e03f6c3e5`  |
| 1118   | No file              | `c20e03f6c3e5`  |
| 1114   | No file              | `c20e03f6c3e5`  |
| 1109   | No file              | `c20e03f6c3e5`  |
| 1102   | No file              | `c20e03f6c3e5`  |
| 1096   | No file              | `c20e03f6c3e5`  |
| 1088   | No file              | `c20e03f6c3e5`  |
| 1081   | No file              | `c20e03f6c3e5`  |
| 1076   | No file              | `c20e03f6c3e5`  |
| 1069   | No file              | `c20e03f6c3e5`  |
| 1064   | No file              | `c20e03f6c3e5`  |
| 1058   | No file              | `c20e03f6c3e5`  |
| 1051   | No file              | `c20e03f6c3e5`  |
| 1044   | No file              | `c20e03f6c3e5`  |
| 1036   | No file              | `c20e03f6c3e5`  |
| 1026   | No file              | `c20e03f6c3e5`  |
| 1016   | No file              | `c20e03f6c3e5`  |
| 1009   | No file              | `c20e03f6c3e5`  |
| 1005   | No file              | `c20e03f6c3e5`  |
| 1000   | No file              | `c20e03f6c3e5`  |
| 998    | No file              | `c20e03f6c3e5`  |
| 990    | No file              | `c20e03f6c3e5`  |
| 979    | No file              | `c20e03f6c3e5`  |
| 972    | No file              | `c20e03f6c3e5`  |
| 963    | No file              | `c20e03f6c3e5`  |
| 955    | No file              | `c20e03f6c3e5`  |
| 946    | No file              | `c20e03f6c3e5`  |
| 938    | No file              | `c20e03f6c3e5`  |
| 927    | No file              | `c20e03f6c3e5`  |
| 911    | No file              | `c20e03f6c3e5`  |
| 904    | No file              | `c20e03f6c3e5`  |
| 899    | No file              | `c20e03f6c3e5`  |
| 894    | No file              | `c20e03f6c3e5`  |
| 885    | No file              | `c20e03f6c3e5`  |
| 879    | No file              | `c20e03f6c3e5`  |
| 872    | No file              | `c20e03f6c3e5`  |
| 864    | No file              | `c20e03f6c3e5`  |
| 855    | No file              | `c20e03f6c3e5`  |
| 853    | No file              | `c20e03f6c3e5`  |
| 845    | No file              | `c20e03f6c3e5`  |
| 837    | No file              | `c20e03f6c3e5`  |
| 829    | No file              | `c20e03f6c3e5`  |
| 822    | No file              | `c20e03f6c3e5`  |
| 814    | No file              | `c20e03f6c3e5`  |
| 805    | No file              | `c20e03f6c3e5`  |
| 794    | No file              | `c20e03f6c3e5`  |
| 787    | No file              | `c20e03f6c3e5`  |
| 780    | No file              | `c20e03f6c3e5`  |
| 771    | No file              | `c20e03f6c3e5`  |
| 760    | No file              | `c20e03f6c3e5`  |
| 748    | No file              | `c20e03f6c3e5`  |
| 741    | No file              | `c20e03f6c3e5`  |
| 736    | No file              | `c20e03f6c3e5`  |
| 731    | No file              | `c20e03f6c3e5`  |
| 723    | No file              | `c20e03f6c3e5`  |
| 711    | No file              | `c20e03f6c3e5`  |
| 707    | No file              | `c20e03f6c3e5`  |
| 697    | No file              | `c20e03f6c3e5`  |
| 689    | No file              | `c20e03f6c3e5`  |
| 683    | No file              | `c20e03f6c3e5`  |
| 678    | No file              | `c20e03f6c3e5`  |
| 670    | No file              | `c20e03f6c3e5`  |
| 661    | No file              | `c20e03f6c3e5`  |
| 656    | No file              | `c20e03f6c3e5`  |
| 652    | No file              | `c20e03f6c3e5`  |
| 643    | No file              | `c20e03f6c3e5`  |
| 637    | No file              | `c20e03f6c3e5`  |
| 630    | No file              | `c20e03f6c3e5`  |
| 627    | No file              | `c20e03f6c3e5`  |
| 621    | No file              | `c20e03f6c3e5`  |
| 617    | No file              | `c20e03f6c3e5`  |
| 615    | No file              | `c20e03f6c3e5`  |
| 606    | No file              | `c20e03f6c3e5`  |
| 599    | No file              | `c20e03f6c3e5`  |
| 592    | No file              | `c20e03f6c3e5`  |
| 586    | No file              | `c20e03f6c3e5`  |
| 577    | No file              | `c20e03f6c3e5`  |
| 569    | No file              | `c20e03f6c3e5`  |
| 561    | No file              | `c20e03f6c3e5`  |
| 554    | No file              | `c20e03f6c3e5`  |
| 542    | No file              | `c20e03f6c3e5`  |
| 532    | No file              | `c20e03f6c3e5`  |
| 531    | No file              | `c20e03f6c3e5`  |
| 526    | No file              | `c20e03f6c3e5`  |
| 521    | No file              | `c20e03f6c3e5`  |
| 517    | No file              | `c20e03f6c3e5`  |
| 510    | No file              | `c20e03f6c3e5`  |
| 508    | No file              | `c20e03f6c3e5`  |
| 504    | No file              | `c20e03f6c3e5`  |
| 497    | No file              | `c20e03f6c3e5`  |
| 491    | No file              | `c20e03f6c3e5`  |
| 485    | No file              | `c20e03f6c3e5`  |
| 478    | No file              | `c20e03f6c3e5`  |
| 472    | No file              | `c20e03f6c3e5`  |
| 466    | No file              | `c20e03f6c3e5`  |
| 457    | No file              | `c20e03f6c3e5`  |
| 452    | No file              | `c20e03f6c3e5`  |
| 449    | No file              | `c20e03f6c3e5`  |
| 435    | No file              | `c20e03f6c3e5`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the sanctum keys, `fierce_battle_key` and the keys of the
four lists, to u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 36 bytes + key lists)

| Offset                      | Type                              | Field                     | Notes                                                                        |
| --------------------------- | --------------------------------- | ------------------------- | ---------------------------------------------------------------------------- |
| `+0x00`                     | u64                               | kamasylvia_side_key_count | Number of `kamasylvia_side_keys`                                             |
| `+0x08`                     | u32[kamasylvia_side_key_count]    | kamasylvia_side_keys      | Linked sanctums one step toward sanctum `1`; empty on sanctum `1`            |
| `kamasylvia_side_keys+0x00` | u64                               | odyllita_side_key_count   | Number of `odyllita_side_keys`                                               |
| `kamasylvia_side_keys+0x08` | u32[odyllita_side_key_count]      | odyllita_side_keys        | Linked sanctums one step toward sanctum `11`; empty on sanctum `11`          |
| `odyllita_side_keys+0x00`   | u64                               | unknown_list_3_count      | Number of `unknown_list_3`                                                   |
| `odyllita_side_keys+0x08`   | u32[unknown_list_3_count]         | unknown_list_3            | One key of `odyllita_side_keys`, or empty; see Open Questions                |
| `unknown_list_3+0x00`       | u64                               | unknown_list_4_count      | Number of `unknown_list_4`                                                   |
| `unknown_list_3+0x08`       | u32[unknown_list_4_count]         | unknown_list_4            | One key of `kamasylvia_side_keys`, or empty                                  |
| `unknown_list_4+0x00`       | u32                               | fierce_battle_key         | The sanctum the row is for, as in the monster table                          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

The sanctum keys are u16.

### Row (variable: 34 bytes + key lists)

| Offset                      | Type                              | Field                     | Notes                                                                        |
| --------------------------- | --------------------------------- | ------------------------- | ---------------------------------------------------------------------------- |
| `+0x00`                     | u64                               | kamasylvia_side_key_count | |
| `+0x08`                     | u16[kamasylvia_side_key_count]    | kamasylvia_side_keys | |
| `kamasylvia_side_keys+0x00` | u64                               | odyllita_side_key_count | |
| `kamasylvia_side_keys+0x08` | u16[odyllita_side_key_count]      | odyllita_side_keys | |
| `odyllita_side_keys+0x00`   | u64                               | unknown_list_3_count | |
| `odyllita_side_keys+0x08`   | u16[unknown_list_3_count]         | unknown_list_3 | |
| `unknown_list_3+0x00`       | u64                               | unknown_list_4_count | |
| `unknown_list_3+0x08`       | u16[unknown_list_4_count]         | unknown_list_4 | |
| `unknown_list_4+0x00`       | u16                               | fierce_battle_key | |

## Sanctum Links

Client 3474, by `fierce_battle_key`:

| Key  | `kamasylvia_side_keys` | `odyllita_side_keys` | `unknown_list_3` | `unknown_list_4` |
| ---- | ---------------------- | -------------------- | ---------------- | ---------------- |
| `1`  |                        | `2`, `5`             |                  |                  |
| `2`  | `1`                    | `3`                  | `3`              | `1`              |
| `3`  | `2`                    | `4`                  | `4`              | `2`              |
| `4`  | `3`                    | `14`, `17`           | `14`             | `3`              |
| `5`  | `1`                    | `6`                  | `6`              | `1`              |
| `6`  | `5`                    | `7`                  | `7`              | `5`              |
| `7`  | `6`                    | `14`, `17`           | `17`             | `6`              |
| `11` | `12`, `15`             |                      |                  |                  |
| `12` | `13`                   | `11`                 | `11`             | `13`             |
| `13` | `14`                   | `12`                 | `12`             | `14`             |
| `14` | `4`, `7`               | `13`                 | `13`             | `4`              |
| `15` | `16`                   | `11`                 | `11`             | `16`             |
| `16` | `17`                   | `15`                 | `15`             | `17`             |
| `17` | `4`, `7`               | `16`                 | `16`             | `7`              |

Every link points both ways: a key in another row's `odyllita_side_keys`
has that row's key in its own `kamasylvia_side_keys`, and back.

## Field Names

The Rose War is newer than client 1784, so no sheet of the version 1784 server
datasheets covers it. `fierce_battle_key` matches the keys of
[`rosewarfiercebattlemonsterstaticstatus.bss`](rosewarfiercebattlemonsterstaticstatus_bss.md),
whose keys `1` to `10` are the Kamasylvia side sanctums (`ElfWar_Kama_N1` to
`N10` images) and `11` to `20` the O'dyllita side ones (`ElfWar_Odyl_S1` to
`S10`). The first two lists are named by the side their keys lie on: on every
linked row the first list leads toward sanctum `1` and the second toward sanctum
`11`.

## Notes

- Client 3002 links all 20 sanctums in three lanes per side: sanctum `1`
  opens to `2`, `5` and `8`, sanctum `11` to `12`, `16` and `19`, and the
  lanes cross at `4`, `7`, `10`, `15`, `18` and `20` (940 bytes). Clients
  3251 and 3474 have the two-lane graph above (880 bytes). The file is not
  in the archives of client 1784.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/rosewar_tables.py`,
  the key first.

## Open Questions

### The Third and Fourth Lists

`unknown_list_3` holds one key of `odyllita_side_keys` and `unknown_list_4`
one key of `kamasylvia_side_keys` on every linked row except the two end
sanctums, where both are empty. Where a row has two neighbours on a side,
the pick does not follow the key order (`4` takes `14`, `7` takes `17`,
`17` takes `7`). The revive window checks `canRevive()` per sanctum, and the
lists may be the path a team must hold to revive there, but no Lua reads
them.
