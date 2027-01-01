# `sha_dueltournamentoption.bss` Format

## Purpose

The Shadow Arena duel tournament settings: the hashes of three action
names, the player count and the times of the tournament states. Clients
1366 to 2107 fill the values. From client 2122 every value is `0`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes | Records        | Row bytes |
| ------ | -------------- | ------------------------------ | ----- | -------------- | --------- |
| 4      | 1372 and later | `sha_dueltournamentoption.bss` | 60    | 1 String Table | 4         |
| 3      | 1381           | `sha_dueltournamentoption.bss` | 56    | 1 String Table | 4         |
| 2      | 1379           | `sha_dueltournamentoption.bss` | 64    | 1 String Table | 4         |
| 1      | 1366           | `sha_dueltournamentoption.bss` | 45    | 1 String Table | 4         |

| Layout | File                           | Known         | Unknown      |
| ------ | ------------------------------ | ------------- | ------------ |
| 4      | `sha_dueltournamentoption.bss` | 60 B (100.0%) | 0 B (0.0%)   |
| 3      | `sha_dueltournamentoption.bss` | 56 B (100.0%) | 0 B (0.0%)   |
| 2      | `sha_dueltournamentoption.bss` | 44 B (68.8%)  | 20 B (31.2%) |
| 1      | `sha_dueltournamentoption.bss` | 24 B (53.3%)  | 21 B (46.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `c3e0a2ca9f68`  |
| 3561   | Layout 4 | `c3e0a2ca9f68`  |
| 3537   | Layout 4 | `c3e0a2ca9f68`  |
| 3483   | Layout 4 | `c3e0a2ca9f68`  |
| 3482   | Layout 4 | `c3e0a2ca9f68`  |
| 3474   | Layout 4 | `c3e0a2ca9f68`  |
| 3473   | Layout 4 | `c3e0a2ca9f68`  |
| 3464   | Layout 4 | `c3e0a2ca9f68`  |
| 3458   | Layout 4 | `c3e0a2ca9f68`  |
| 3454   | Layout 4 | `c3e0a2ca9f68`  |
| 3444   | Layout 4 | `c3e0a2ca9f68`  |
| 3435   | Layout 4 | `c3e0a2ca9f68`  |
| 3426   | Layout 4 | `c3e0a2ca9f68`  |
| 3418   | Layout 4 | `c3e0a2ca9f68`  |
| 3412   | Layout 4 | `c3e0a2ca9f68`  |
| 3402   | Layout 4 | `c3e0a2ca9f68`  |
| 3396   | Layout 4 | `c3e0a2ca9f68`  |
| 3387   | Layout 4 | `c3e0a2ca9f68`  |
| 3381   | Layout 4 | `c3e0a2ca9f68`  |
| 3373   | Layout 4 | `c3e0a2ca9f68`  |
| 3364   | Layout 4 | `c3e0a2ca9f68`  |
| 3356   | Layout 4 | `c3e0a2ca9f68`  |
| 3349   | Layout 4 | `c3e0a2ca9f68`  |
| 3342   | Layout 4 | `c3e0a2ca9f68`  |
| 3335   | Layout 4 | `c3e0a2ca9f68`  |
| 3326   | Layout 4 | `c3e0a2ca9f68`  |
| 3321   | Layout 4 | `c3e0a2ca9f68`  |
| 3314   | Layout 4 | `c3e0a2ca9f68`  |
| 3303   | Layout 4 | `c3e0a2ca9f68`  |
| 3302   | Layout 4 | `c3e0a2ca9f68`  |
| 3293   | Layout 4 | `c3e0a2ca9f68`  |
| 3283   | Layout 4 | `c3e0a2ca9f68`  |
| 3275   | Layout 4 | `c3e0a2ca9f68`  |
| 3267   | Layout 4 | `c3e0a2ca9f68`  |
| 3258   | Layout 4 | `c3e0a2ca9f68`  |
| 3251   | Layout 4 | `c3e0a2ca9f68`  |
| 3242   | Layout 4 | `c3e0a2ca9f68`  |
| 3235   | Layout 4 | `c3e0a2ca9f68`  |
| 3229   | Layout 4 | `c3e0a2ca9f68`  |
| 3212   | Layout 4 | `c3e0a2ca9f68`  |
| 3203   | Layout 4 | `c3e0a2ca9f68`  |
| 3193   | Layout 4 | `c3e0a2ca9f68`  |
| 3186   | Layout 4 | `c3e0a2ca9f68`  |
| 3177   | Layout 4 | `c3e0a2ca9f68`  |
| 3169   | Layout 4 | `c3e0a2ca9f68`  |
| 3158   | Layout 4 | `c3e0a2ca9f68`  |
| 3151   | Layout 4 | `c3e0a2ca9f68`  |
| 3144   | Layout 4 | `c3e0a2ca9f68`  |
| 3133   | Layout 4 | `c3e0a2ca9f68`  |
| 3125   | Layout 4 | `c3e0a2ca9f68`  |
| 3118   | Layout 4 | `c3e0a2ca9f68`  |
| 3111   | Layout 4 | `c3e0a2ca9f68`  |
| 3103   | Layout 4 | `c3e0a2ca9f68`  |
| 3095   | Layout 4 | `c3e0a2ca9f68`  |
| 3086   | Layout 4 | `c3e0a2ca9f68`  |
| 3072   | Layout 4 | `c3e0a2ca9f68`  |
| 3062   | Layout 4 | `c3e0a2ca9f68`  |
| 3052   | Layout 4 | `c3e0a2ca9f68`  |
| 3045   | Layout 4 | `c3e0a2ca9f68`  |
| 3037   | Layout 4 | `c3e0a2ca9f68`  |
| 3030   | Layout 4 | `c3e0a2ca9f68`  |
| 3021   | Layout 4 | `c3e0a2ca9f68`  |
| 3012   | Layout 4 | `c3e0a2ca9f68`  |
| 3002   | Layout 4 | `c3e0a2ca9f68`  |
| 2995   | Layout 4 | `c3e0a2ca9f68`  |
| 2987   | Layout 4 | `c3e0a2ca9f68`  |
| 2978   | Layout 4 | `c3e0a2ca9f68`  |
| 2970   | Layout 4 | `c3e0a2ca9f68`  |
| 2959   | Layout 4 | `c3e0a2ca9f68`  |
| 2951   | Layout 4 | `c3e0a2ca9f68`  |
| 2942   | Layout 4 | `c3e0a2ca9f68`  |
| 2935   | Layout 4 | `c3e0a2ca9f68`  |
| 2932   | Layout 4 | `c3e0a2ca9f68`  |
| 2923   | Layout 4 | `c3e0a2ca9f68`  |
| 2919   | Layout 4 | `c3e0a2ca9f68`  |
| 2907   | Layout 4 | `c3e0a2ca9f68`  |
| 2900   | Layout 4 | `c3e0a2ca9f68`  |
| 2891   | Layout 4 | `c3e0a2ca9f68`  |
| 2882   | Layout 4 | `c3e0a2ca9f68`  |
| 2872   | Layout 4 | `c3e0a2ca9f68`  |
| 2863   | Layout 4 | `c3e0a2ca9f68`  |
| 2855   | Layout 4 | `c3e0a2ca9f68`  |
| 2849   | Layout 4 | `c3e0a2ca9f68`  |
| 2844   | Layout 4 | `c3e0a2ca9f68`  |
| 2834   | Layout 4 | `c3e0a2ca9f68`  |
| 2825   | Layout 4 | `c3e0a2ca9f68`  |
| 2819   | Layout 4 | `c3e0a2ca9f68`  |
| 2811   | Layout 4 | `c3e0a2ca9f68`  |
| 2803   | Layout 4 | `c3e0a2ca9f68`  |
| 2794   | Layout 4 | `c3e0a2ca9f68`  |
| 2783   | Layout 4 | `c3e0a2ca9f68`  |
| 2774   | Layout 4 | `c3e0a2ca9f68`  |
| 2765   | Layout 4 | `c3e0a2ca9f68`  |
| 2756   | Layout 4 | `c3e0a2ca9f68`  |
| 2750   | Layout 4 | `c3e0a2ca9f68`  |
| 2743   | Layout 4 | `c3e0a2ca9f68`  |
| 2736   | Layout 4 | `c3e0a2ca9f68`  |
| 2726   | Layout 4 | `c3e0a2ca9f68`  |
| 2717   | Layout 4 | `c3e0a2ca9f68`  |
| 2709   | Layout 4 | `c3e0a2ca9f68`  |
| 2703   | Layout 4 | `c3e0a2ca9f68`  |
| 2695   | Layout 4 | `c3e0a2ca9f68`  |
| 2684   | Layout 4 | `c3e0a2ca9f68`  |
| 2672   | Layout 4 | `c3e0a2ca9f68`  |
| 2665   | Layout 4 | `c3e0a2ca9f68`  |
| 2657   | Layout 4 | `c3e0a2ca9f68`  |
| 2649   | Layout 4 | `c3e0a2ca9f68`  |
| 2644   | Layout 4 | `c3e0a2ca9f68`  |
| 2637   | Layout 4 | `c3e0a2ca9f68`  |
| 2629   | Layout 4 | `c3e0a2ca9f68`  |
| 2619   | Layout 4 | `c3e0a2ca9f68`  |
| 2612   | Layout 4 | `c3e0a2ca9f68`  |
| 2606   | Layout 4 | `c3e0a2ca9f68`  |
| 2602   | Layout 4 | `c3e0a2ca9f68`  |
| 2601   | Layout 4 | `c3e0a2ca9f68`  |
| 2592   | Layout 4 | `c3e0a2ca9f68`  |
| 2583   | Layout 4 | `c3e0a2ca9f68`  |
| 2575   | Layout 4 | `c3e0a2ca9f68`  |
| 2567   | Layout 4 | `c3e0a2ca9f68`  |
| 2560   | Layout 4 | `c3e0a2ca9f68`  |
| 2553   | Layout 4 | `c3e0a2ca9f68`  |
| 2545   | Layout 4 | `c3e0a2ca9f68`  |
| 2538   | Layout 4 | `c3e0a2ca9f68`  |
| 2529   | Layout 4 | `c3e0a2ca9f68`  |
| 2519   | Layout 4 | `c3e0a2ca9f68`  |
| 2513   | Layout 4 | `c3e0a2ca9f68`  |
| 2510   | Layout 4 | `c3e0a2ca9f68`  |
| 2507   | Layout 4 | `c3e0a2ca9f68`  |
| 2503   | Layout 4 | `c3e0a2ca9f68`  |
| 2498   | Layout 4 | `c3e0a2ca9f68`  |
| 2492   | Layout 4 | `c3e0a2ca9f68`  |
| 2487   | Layout 4 | `c3e0a2ca9f68`  |
| 2480   | Layout 4 | `c3e0a2ca9f68`  |
| 2474   | Layout 4 | `c3e0a2ca9f68`  |
| 2468   | Layout 4 | `c3e0a2ca9f68`  |
| 2460   | Layout 4 | `c3e0a2ca9f68`  |
| 2453   | Layout 4 | `c3e0a2ca9f68`  |
| 2444   | Layout 4 | `c3e0a2ca9f68`  |
| 2438   | Layout 4 | `c3e0a2ca9f68`  |
| 2434   | Layout 4 | `c3e0a2ca9f68`  |
| 2429   | Layout 4 | `c3e0a2ca9f68`  |
| 2421   | Layout 4 | `c3e0a2ca9f68`  |
| 2414   | Layout 4 | `c3e0a2ca9f68`  |
| 2407   | Layout 4 | `c3e0a2ca9f68`  |
| 2401   | Layout 4 | `c3e0a2ca9f68`  |
| 2397   | Layout 4 | `c3e0a2ca9f68`  |
| 2393   | Layout 4 | `c3e0a2ca9f68`  |
| 2384   | Layout 4 | `c3e0a2ca9f68`  |
| 2378   | Layout 4 | `c3e0a2ca9f68`  |
| 2372   | Layout 4 | `c3e0a2ca9f68`  |
| 2358   | Layout 4 | `c3e0a2ca9f68`  |
| 2352   | Layout 4 | `c3e0a2ca9f68`  |
| 2347   | Layout 4 | `c3e0a2ca9f68`  |
| 2343   | Layout 4 | `c3e0a2ca9f68`  |
| 2335   | Layout 4 | `c3e0a2ca9f68`  |
| 2327   | Layout 4 | `c3e0a2ca9f68`  |
| 2324   | Layout 4 | `c3e0a2ca9f68`  |
| 2319   | Layout 4 | `c3e0a2ca9f68`  |
| 2313   | Layout 4 | `c3e0a2ca9f68`  |
| 2308   | Layout 4 | `c3e0a2ca9f68`  |
| 2302   | Layout 4 | `c3e0a2ca9f68`  |
| 2295   | Layout 4 | `c3e0a2ca9f68`  |
| 2290   | Layout 4 | `c3e0a2ca9f68`  |
| 2284   | Layout 4 | `c3e0a2ca9f68`  |
| 2276   | Layout 4 | `c3e0a2ca9f68`  |
| 2269   | Layout 4 | `c3e0a2ca9f68`  |
| 2259   | Layout 4 | `c3e0a2ca9f68`  |
| 2250   | Layout 4 | `c3e0a2ca9f68`  |
| 2243   | Layout 4 | `c3e0a2ca9f68`  |
| 2235   | Layout 4 | `c3e0a2ca9f68`  |
| 2229   | Layout 4 | `c3e0a2ca9f68`  |
| 2224   | Layout 4 | `c3e0a2ca9f68`  |
| 2218   | Layout 4 | `c3e0a2ca9f68`  |
| 2215   | Layout 4 | `c3e0a2ca9f68`  |
| 2207   | Layout 4 | `c3e0a2ca9f68`  |
| 2203   | Layout 4 | `c3e0a2ca9f68`  |
| 2196   | Layout 4 | `c3e0a2ca9f68`  |
| 2192   | Layout 4 | `c3e0a2ca9f68`  |
| 2189   | Layout 4 | `c3e0a2ca9f68`  |
| 2183   | Layout 4 | `c3e0a2ca9f68`  |
| 2179   | Layout 4 | `c3e0a2ca9f68`  |
| 2171   | Layout 4 | `c3e0a2ca9f68`  |
| 2163   | Layout 4 | `c3e0a2ca9f68`  |
| 2156   | Layout 4 | `c3e0a2ca9f68`  |
| 2151   | Layout 4 | `c3e0a2ca9f68`  |
| 2147   | Layout 4 | `c3e0a2ca9f68`  |
| 2142   | Layout 4 | `c3e0a2ca9f68`  |
| 2138   | Layout 4 | `c3e0a2ca9f68`  |
| 2134   | Layout 4 | `c3e0a2ca9f68`  |
| 2130   | Layout 4 | `c3e0a2ca9f68`  |
| 2122   | Layout 4 | `c3e0a2ca9f68`  |
| 2107   | Layout 4 | `c3e0a2ca9f68`  |
| 2098   | Layout 4 | `c3e0a2ca9f68`  |
| 2089   | Layout 4 | `c3e0a2ca9f68`  |
| 2081   | Layout 4 | `c3e0a2ca9f68`  |
| 2073   | Layout 4 | `c3e0a2ca9f68`  |
| 2067   | Layout 4 | `c3e0a2ca9f68`  |
| 2063   | Layout 4 | `c3e0a2ca9f68`  |
| 2059   | Layout 4 | `c3e0a2ca9f68`  |
| 2052   | Layout 4 | `c3e0a2ca9f68`  |
| 2044   | Layout 4 | `c3e0a2ca9f68`  |
| 2039   | Layout 4 | `c3e0a2ca9f68`  |
| 2032   | Layout 4 | `c3e0a2ca9f68`  |
| 2025   | Layout 4 | `c3e0a2ca9f68`  |
| 2011   | Layout 4 | `c3e0a2ca9f68`  |
| 2005   | Layout 4 | `c3e0a2ca9f68`  |
| 2000   | Layout 4 | `c3e0a2ca9f68`  |
| 1996   | Layout 4 | `c3e0a2ca9f68`  |
| 1991   | Layout 4 | `c3e0a2ca9f68`  |
| 1985   | Layout 4 | `c3e0a2ca9f68`  |
| 1980   | Layout 4 | `c3e0a2ca9f68`  |
| 1969   | Layout 4 | `c3e0a2ca9f68`  |
| 1964   | Layout 4 | `c3e0a2ca9f68`  |
| 1958   | Layout 4 | `c3e0a2ca9f68`  |
| 1950   | Layout 4 | `c3e0a2ca9f68`  |
| 1945   | Layout 4 | `c3e0a2ca9f68`  |
| 1937   | Layout 4 | `c3e0a2ca9f68`  |
| 1933   | Layout 4 | `c3e0a2ca9f68`  |
| 1927   | Layout 4 | `c3e0a2ca9f68`  |
| 1921   | Layout 4 | `c3e0a2ca9f68`  |
| 1914   | Layout 4 | `c3e0a2ca9f68`  |
| 1908   | Layout 4 | `c3e0a2ca9f68`  |
| 1897   | Layout 4 | `c3e0a2ca9f68`  |
| 1892   | Layout 4 | `c3e0a2ca9f68`  |
| 1886   | Layout 4 | `c3e0a2ca9f68`  |
| 1881   | Layout 4 | `c3e0a2ca9f68`  |
| 1871   | Layout 4 | `c3e0a2ca9f68`  |
| 1866   | Layout 4 | `c3e0a2ca9f68`  |
| 1862   | Layout 4 | `c3e0a2ca9f68`  |
| 1854   | Layout 4 | `c3e0a2ca9f68`  |
| 1846   | Layout 4 | `c3e0a2ca9f68`  |
| 1838   | Layout 4 | `c3e0a2ca9f68`  |
| 1832   | Layout 4 | `c3e0a2ca9f68`  |
| 1826   | Layout 4 | `c3e0a2ca9f68`  |
| 1822   | Layout 4 | `c3e0a2ca9f68`  |
| 1818   | Layout 4 | `c3e0a2ca9f68`  |
| 1804   | Layout 4 | `c3e0a2ca9f68`  |
| 1794   | Layout 4 | `c3e0a2ca9f68`  |
| 1790   | Layout 4 | `c3e0a2ca9f68`  |
| 1784   | Layout 4 | `c3e0a2ca9f68`  |
| 1774   | Layout 4 | `c3e0a2ca9f68`  |
| 1771   | Layout 4 | `c3e0a2ca9f68`  |
| 1762   | Layout 4 | `c3e0a2ca9f68`  |
| 1759   | Layout 4 | `c3e0a2ca9f68`  |
| 1754   | Layout 4 | `c3e0a2ca9f68`  |
| 1749   | Layout 4 | `c3e0a2ca9f68`  |
| 1743   | Layout 4 | `c3e0a2ca9f68`  |
| 1737   | Layout 4 | `c3e0a2ca9f68`  |
| 1731   | Layout 4 | `c3e0a2ca9f68`  |
| 1725   | Layout 4 | `c3e0a2ca9f68`  |
| 1717   | Layout 4 | `c3e0a2ca9f68`  |
| 1710   | Layout 4 | `c3e0a2ca9f68`  |
| 1704   | Layout 4 | `c3e0a2ca9f68`  |
| 1698   | Layout 4 | `c3e0a2ca9f68`  |
| 1690   | Layout 4 | `c3e0a2ca9f68`  |
| 1685   | Layout 4 | `c3e0a2ca9f68`  |
| 1680   | Layout 4 | `c3e0a2ca9f68`  |
| 1674   | Layout 4 | `c3e0a2ca9f68`  |
| 1668   | Layout 4 | `c3e0a2ca9f68`  |
| 1659   | Layout 4 | `c3e0a2ca9f68`  |
| 1649   | Layout 4 | `c3e0a2ca9f68`  |
| 1642   | Layout 4 | `c3e0a2ca9f68`  |
| 1636   | Layout 4 | `c3e0a2ca9f68`  |
| 1628   | Layout 4 | `c3e0a2ca9f68`  |
| 1622   | Layout 4 | `c3e0a2ca9f68`  |
| 1614   | Layout 4 | `c3e0a2ca9f68`  |
| 1608   | Layout 4 | `c3e0a2ca9f68`  |
| 1602   | Layout 4 | `c3e0a2ca9f68`  |
| 1598   | Layout 4 | `c3e0a2ca9f68`  |
| 1594   | Layout 4 | `c3e0a2ca9f68`  |
| 1590   | Layout 4 | `c3e0a2ca9f68`  |
| 1587   | Layout 4 | `c3e0a2ca9f68`  |
| 1584   | Layout 4 | `c3e0a2ca9f68`  |
| 1579   | Layout 4 | `c3e0a2ca9f68`  |
| 1572   | Layout 4 | `c3e0a2ca9f68`  |
| 1565   | Layout 4 | `c3e0a2ca9f68`  |
| 1559   | Layout 4 | `c3e0a2ca9f68`  |
| 1554   | Layout 4 | `c3e0a2ca9f68`  |
| 1547   | Layout 4 | `c3e0a2ca9f68`  |
| 1537   | Layout 4 | `c3e0a2ca9f68`  |
| 1529   | Layout 4 | `c3e0a2ca9f68`  |
| 1524   | Layout 4 | `c3e0a2ca9f68`  |
| 1519   | Layout 4 | `c3e0a2ca9f68`  |
| 1509   | Layout 4 | `c3e0a2ca9f68`  |
| 1506   | Layout 4 | `c3e0a2ca9f68`  |
| 1504   | Layout 4 | `c3e0a2ca9f68`  |
| 1500   | Layout 4 | `c3e0a2ca9f68`  |
| 1493   | Layout 4 | `c3e0a2ca9f68`  |
| 1489   | Layout 4 | `c3e0a2ca9f68`  |
| 1485   | Layout 4 | `c3e0a2ca9f68`  |
| 1481   | Layout 4 | `c3e0a2ca9f68`  |
| 1474   | Layout 4 | `c3e0a2ca9f68`  |
| 1466   | Layout 4 | `c3e0a2ca9f68`  |
| 1462   | Layout 4 | `c3e0a2ca9f68`  |
| 1459   | Layout 4 | `c3e0a2ca9f68`  |
| 1453   | Layout 4 | `c3e0a2ca9f68`  |
| 1450   | Layout 4 | `c3e0a2ca9f68`  |
| 1445   | Layout 4 | `c3e0a2ca9f68`  |
| 1439   | Layout 4 | `c3e0a2ca9f68`  |
| 1433   | Layout 4 | `c3e0a2ca9f68`  |
| 1430   | Layout 4 | `c3e0a2ca9f68`  |
| 1426   | Layout 4 | `c3e0a2ca9f68`  |
| 1421   | Layout 4 | `c3e0a2ca9f68`  |
| 1417   | Layout 4 | `c3e0a2ca9f68`  |
| 1416   | Layout 4 | `c3e0a2ca9f68`  |
| 1409   | Layout 4 | `c3e0a2ca9f68`  |
| 1405   | Layout 4 | `c3e0a2ca9f68`  |
| 1401   | Layout 4 | `c3e0a2ca9f68`  |
| 1396   | Layout 4 | `c3e0a2ca9f68`  |
| 1391   | Layout 4 | `c3e0a2ca9f68`  |
| 1390   | Layout 4 | `c3e0a2ca9f68`  |
| 1386   | Layout 4 | `c3e0a2ca9f68`  |
| 1381   | Layout 3 | `c3e0a2ca9f68`  |
| 1379   | Layout 2 | `c3e0a2ca9f68`  |
| 1372   | Layout 4 | `c3e0a2ca9f68`  |
| 1366   | Layout 1 | `c3e0a2ca9f68`  |
| 1364   | No file  | `c3e0a2ca9f68`  |
| 1363   | No file  | `c3e0a2ca9f68`  |
| 1360   | No file  | `c3e0a2ca9f68`  |
| 1358   | No file  | `c3e0a2ca9f68`  |
| 1355   | No file  | `c3e0a2ca9f68`  |
| 1351   | No file  | `c3e0a2ca9f68`  |
| 1348   | No file  | `c3e0a2ca9f68`  |
| 1346   | No file  | `c3e0a2ca9f68`  |
| 1341   | No file  | `c3e0a2ca9f68`  |
| 1340   | No file  | `c3e0a2ca9f68`  |
| 1338   | No file  | `c3e0a2ca9f68`  |
| 1335   | No file  | `c3e0a2ca9f68`  |
| 1333   | No file  | `c3e0a2ca9f68`  |
| 1329   | No file  | `c3e0a2ca9f68`  |
| 1327   | No file  | `c3e0a2ca9f68`  |
| 1324   | No file  | `c3e0a2ca9f68`  |
| 1321   | No file  | `c3e0a2ca9f68`  |
| 1319   | No file  | `c3e0a2ca9f68`  |
| 1318   | No file  | `c3e0a2ca9f68`  |
| 1316   | No file  | `c3e0a2ca9f68`  |
| 1313   | No file  | `c3e0a2ca9f68`  |
| 1311   | No file  | `c3e0a2ca9f68`  |
| 1309   | No file  | `c3e0a2ca9f68`  |
| 1304   | No file  | `c3e0a2ca9f68`  |
| 1292   | No file  | `c3e0a2ca9f68`  |
| 1286   | No file  | `c3e0a2ca9f68`  |
| 1280   | No file  | `c3e0a2ca9f68`  |
| 1276   | No file  | `c3e0a2ca9f68`  |
| 1267   | No file  | `c3e0a2ca9f68`  |
| 1261   | No file  | `c3e0a2ca9f68`  |
| 1256   | No file  | `c3e0a2ca9f68`  |
| 1250   | No file  | `c3e0a2ca9f68`  |
| 1246   | No file  | `c3e0a2ca9f68`  |
| 1239   | No file  | `c3e0a2ca9f68`  |
| 1230   | No file  | `c3e0a2ca9f68`  |
| 1226   | No file  | `c3e0a2ca9f68`  |
| 1220   | No file  | `c3e0a2ca9f68`  |
| 1217   | No file  | `c3e0a2ca9f68`  |
| 1211   | No file  | `c3e0a2ca9f68`  |
| 1210   | No file  | `c3e0a2ca9f68`  |
| 1208   | No file  | `c3e0a2ca9f68`  |
| 1203   | No file  | `c3e0a2ca9f68`  |
| 1197   | No file  | `c3e0a2ca9f68`  |
| 1194   | No file  | `c3e0a2ca9f68`  |
| 1192   | No file  | `c3e0a2ca9f68`  |
| 1187   | No file  | `c3e0a2ca9f68`  |
| 1183   | No file  | `c3e0a2ca9f68`  |
| 1177   | No file  | `c3e0a2ca9f68`  |
| 1173   | No file  | `c3e0a2ca9f68`  |
| 1167   | No file  | `c3e0a2ca9f68`  |
| 1164   | No file  | `c3e0a2ca9f68`  |
| 1156   | No file  | `c3e0a2ca9f68`  |
| 1149   | No file  | `c3e0a2ca9f68`  |
| 1144   | No file  | `c3e0a2ca9f68`  |
| 1137   | No file  | `c3e0a2ca9f68`  |
| 1132   | No file  | `c3e0a2ca9f68`  |
| 1127   | No file  | `c3e0a2ca9f68`  |
| 1122   | No file  | `c3e0a2ca9f68`  |
| 1118   | No file  | `c3e0a2ca9f68`  |
| 1114   | No file  | `c3e0a2ca9f68`  |
| 1109   | No file  | `c3e0a2ca9f68`  |
| 1102   | No file  | `c3e0a2ca9f68`  |
| 1096   | No file  | `c3e0a2ca9f68`  |
| 1088   | No file  | `c3e0a2ca9f68`  |
| 1081   | No file  | `c3e0a2ca9f68`  |
| 1076   | No file  | `c3e0a2ca9f68`  |
| 1069   | No file  | `c3e0a2ca9f68`  |
| 1064   | No file  | `c3e0a2ca9f68`  |
| 1058   | No file  | `c3e0a2ca9f68`  |
| 1051   | No file  | `c3e0a2ca9f68`  |
| 1044   | No file  | `c3e0a2ca9f68`  |
| 1036   | No file  | `c3e0a2ca9f68`  |
| 1026   | No file  | `c3e0a2ca9f68`  |
| 1016   | No file  | `c3e0a2ca9f68`  |
| 1009   | No file  | `c3e0a2ca9f68`  |
| 1005   | No file  | `c3e0a2ca9f68`  |
| 1000   | No file  | `c3e0a2ca9f68`  |
| 998    | No file  | `c3e0a2ca9f68`  |
| 990    | No file  | `c3e0a2ca9f68`  |
| 979    | No file  | `c3e0a2ca9f68`  |
| 972    | No file  | `c3e0a2ca9f68`  |
| 963    | No file  | `c3e0a2ca9f68`  |
| 955    | No file  | `c3e0a2ca9f68`  |
| 946    | No file  | `c3e0a2ca9f68`  |
| 938    | No file  | `c3e0a2ca9f68`  |
| 927    | No file  | `c3e0a2ca9f68`  |
| 911    | No file  | `c3e0a2ca9f68`  |
| 904    | No file  | `c3e0a2ca9f68`  |
| 899    | No file  | `c3e0a2ca9f68`  |
| 894    | No file  | `c3e0a2ca9f68`  |
| 885    | No file  | `c3e0a2ca9f68`  |
| 879    | No file  | `c3e0a2ca9f68`  |
| 872    | No file  | `c3e0a2ca9f68`  |
| 864    | No file  | `c3e0a2ca9f68`  |
| 855    | No file  | `c3e0a2ca9f68`  |
| 853    | No file  | `c3e0a2ca9f68`  |
| 845    | No file  | `c3e0a2ca9f68`  |
| 837    | No file  | `c3e0a2ca9f68`  |
| 829    | No file  | `c3e0a2ca9f68`  |
| 822    | No file  | `c3e0a2ca9f68`  |
| 814    | No file  | `c3e0a2ca9f68`  |
| 805    | No file  | `c3e0a2ca9f68`  |
| 794    | No file  | `c3e0a2ca9f68`  |
| 787    | No file  | `c3e0a2ca9f68`  |
| 780    | No file  | `c3e0a2ca9f68`  |
| 771    | No file  | `c3e0a2ca9f68`  |
| 760    | No file  | `c3e0a2ca9f68`  |
| 748    | No file  | `c3e0a2ca9f68`  |
| 741    | No file  | `c3e0a2ca9f68`  |
| 736    | No file  | `c3e0a2ca9f68`  |
| 731    | No file  | `c3e0a2ca9f68`  |
| 723    | No file  | `c3e0a2ca9f68`  |
| 711    | No file  | `c3e0a2ca9f68`  |
| 707    | No file  | `c3e0a2ca9f68`  |
| 697    | No file  | `c3e0a2ca9f68`  |
| 689    | No file  | `c3e0a2ca9f68`  |
| 683    | No file  | `c3e0a2ca9f68`  |
| 678    | No file  | `c3e0a2ca9f68`  |
| 670    | No file  | `c3e0a2ca9f68`  |
| 661    | No file  | `c3e0a2ca9f68`  |
| 656    | No file  | `c3e0a2ca9f68`  |
| 652    | No file  | `c3e0a2ca9f68`  |
| 643    | No file  | `c3e0a2ca9f68`  |
| 637    | No file  | `c3e0a2ca9f68`  |
| 630    | No file  | `c3e0a2ca9f68`  |
| 627    | No file  | `c3e0a2ca9f68`  |
| 621    | No file  | `c3e0a2ca9f68`  |
| 617    | No file  | `c3e0a2ca9f68`  |
| 615    | No file  | `c3e0a2ca9f68`  |
| 606    | No file  | `c3e0a2ca9f68`  |
| 599    | No file  | `c3e0a2ca9f68`  |
| 592    | No file  | `c3e0a2ca9f68`  |
| 586    | No file  | `c3e0a2ca9f68`  |
| 577    | No file  | `c3e0a2ca9f68`  |
| 569    | No file  | `c3e0a2ca9f68`  |
| 561    | No file  | `c3e0a2ca9f68`  |
| 554    | No file  | `c3e0a2ca9f68`  |
| 542    | No file  | `c3e0a2ca9f68`  |
| 532    | No file  | `c3e0a2ca9f68`  |
| 531    | No file  | `c3e0a2ca9f68`  |
| 526    | No file  | `c3e0a2ca9f68`  |
| 521    | No file  | `c3e0a2ca9f68`  |
| 517    | No file  | `c3e0a2ca9f68`  |
| 510    | No file  | `c3e0a2ca9f68`  |
| 508    | No file  | `c3e0a2ca9f68`  |
| 504    | No file  | `c3e0a2ca9f68`  |
| 497    | No file  | `c3e0a2ca9f68`  |
| 491    | No file  | `c3e0a2ca9f68`  |
| 485    | No file  | `c3e0a2ca9f68`  |
| 478    | No file  | `c3e0a2ca9f68`  |
| 472    | No file  | `c3e0a2ca9f68`  |
| 466    | No file  | `c3e0a2ca9f68`  |
| 457    | No file  | `c3e0a2ca9f68`  |
| 452    | No file  | `c3e0a2ca9f68`  |
| 449    | No file  | `c3e0a2ca9f68`  |
| 435    | No file  | `c3e0a2ca9f68`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset              | Type         | Field                   | Notes                                                                           |
| ------------------- | ------------ | ----------------------- | ------------------------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic                   | ASCII `PABR`                                                                    |
| `+0x04`             | u32          | game_start_action_hash  | `ascii_key_hash` of the action name: `BS_START` (`0x0E907704`) on client 1784    |
| `+0x08`             | u32          | fight_start_action_hash | `START_CHARACTER` (`0x8640C8B7`) on client 1784                                  |
| `+0x0C`             | u32          | winner_action_hash      | `SHADOW_ENDING_STUN` (`0x4CF4BE41`) on client 1784                               |
| `+0x10`             | u32          | max_player_count        | `6` on client 1784                                                              |
| `+0x14`             | u32          | duel_time_limit         | `180` on client 1784                                                            |
| `+0x18`             | u32          | after_time_ready_state  | `60` on client 1784                                                             |
| `+0x1C`             | u32          | after_time_play_state   | `60` on client 1784                                                             |
| `+0x20`             | u32          | after_time_duel_state   | `10` on client 1784                                                             |
| `+0x24`             | u32          | after_time_wait_state   | `10` on client 1784                                                             |
| `+0x28`             | u32          | after_time_end_state    | `120` on client 1784                                                            |
| `+0x2C`             | u32          | game_force_start_time   | `180` on client 1784                                                            |
| `+0x30`             | String Table | string_table            | See String Table                                                                |
| `string_table+0x00` | u32          | table_start             | Offset of the string table, `0x30`                                              |
| `string_table+0x04` | u32          | zero                    | Always `0`                                                                      |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 3

No `after_time_end_state`. The values are those of client 1381.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | ASCII `PABR` |
| `+0x04` | u32 | game_start_action_hash | `BS_START` |
| `+0x08` | u32 | fight_start_action_hash | `START_CHARACTER` |
| `+0x0C` | u32 | winner_action_hash | `SHADOW_ENDING_STUN` |
| `+0x10` | u32 | max_player_count | `6` |
| `+0x14` | u32 | duel_time_limit | `180` |
| `+0x18` | u32 | after_time_ready_state | `60` |
| `+0x1C` | u32 | after_time_play_state | `60` |
| `+0x20` | u32 | after_time_duel_state | `10` |
| `+0x24` | u32 | after_time_wait_state | `10` |
| `+0x28` | u32 | game_force_start_time | `180` |
| `+0x2C` | String Table | string_table | String Table of Layout 4 |
| `string_table+0x00` | u32 | table_start | Offset of the string table |
| `string_table+0x04` | u32 | zero | Always `0` |

## Layout 2

No winner action, and five other numbers before the times. The values are
those of client 1379. Client 1372 has the same row without
`duel_time_limit`, see Notes.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | ASCII `PABR` |
| `+0x04` | u32 | game_start_action_hash | `BS_START` |
| `+0x08` | u32 | fight_start_action_hash | `START_CHARACTER` |
| `+0x0C` | u32 | unknown_0c | `6`, see Open Questions |
| `+0x10` | u32 | unknown_10 | `6` |
| `+0x14` | u32 | unknown_14 | `1` |
| `+0x18` | u32 | unknown_18 | `1` |
| `+0x1C` | u32 | unknown_1c | `0` |
| `+0x20` | u32 | duel_time_limit | `180` |
| `+0x24` | u32 | after_time_ready_state | `60` |
| `+0x28` | u32 | after_time_play_state | `60` |
| `+0x2C` | u32 | after_time_duel_state | `10` |
| `+0x30` | u32 | after_time_wait_state | `10` |
| `+0x34` | String Table | string_table | String Table of Layout 4 |
| `string_table+0x00` | u32 | table_start | Offset of the string table |
| `string_table+0x04` | u32 | zero | Always `0` |

## Layout 1

Two action hashes and six other numbers. The values are those of client
1366.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | char[4] | magic | ASCII `PABR` |
| `+0x04` | u32 | game_start_action_hash | `BS_START` |
| `+0x08` | u32 | fight_start_action_hash | `START_CHARACTER` |
| `+0x0C` | u32 | unknown_0c | `2`, see Open Questions |
| `+0x10` | u8 | unknown_10 | `3` |
| `+0x11` | u32 | unknown_11 | `2` |
| `+0x15` | u32 | unknown_15 | `10` |
| `+0x19` | u32 | unknown_19 | `5` |
| `+0x1D` | u32 | unknown_1d | `10` |
| `+0x21` | String Table | string_table | String Table of Layout 4 |
| `string_table+0x00` | u32 | table_start | Offset of the string table |
| `string_table+0x04` | u32 | zero | Always `0` |

## Field Names

The names are columns of the `SHA_DuelTournamentOption_Table` sheet of the
version 1784 server datasheets, which has one row. Its `GameStartAction`
`BS_START`, `FightStartAction` `START_CHARACTER` and `WinnerAction`
`SHADOW_ENDING_STUN` give the three hashes of the client 1784 file with
`ascii_key_hash` (lookup3 over the ASCII bytes, seed `0xC5EDE`).

The numbers equal the sheet too: `PlayerMaxCount` 6, `DuelTimeLimit` 180,
`AfterTimeReadyState` 60, `AfterTimePlayState` 60, `AfterTimeDuelState` 10,
`AfterTimeWaitState` 10, `AfterTimeEndState` 120 and `GameForceStartTime`
180. The equal pairs are told apart by the order the fields are read in,
checked in the game code of client 1784.

## Notes

- The files of clients 1372 and 1386 are both 60 bytes with different rows.
  Client 1372 stores `BS_START`, `START_CHARACTER`, `6`, `6`, `1`, `1`, `0`,
  `60`, `60`, `10`, `10`: Layout 2 without `duel_time_limit`. The doc check
  cannot tell the two apart and counts client 1372 as Layout 4. The parser
  picks the row by the client.
- The sheet also has `MaxRound`, `MaxKillCount`, `StartGiveItem`, `ItemKey`
  and `ItemCount`, which the file does not store from client 1381 on.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/pvp_tables.py`, the action
  hashes as hex.

## Open Questions

### Numbers Before Client 1381

What `unknown_0c` to `unknown_1c` of Layout 2 and the numbers of Layout 1
are. The sheet's `MaxRound`, `MaxKillCount` and item columns are candidates.
One of the two `6` values of Layout 2 is the player count, and the values do
not tell which.
