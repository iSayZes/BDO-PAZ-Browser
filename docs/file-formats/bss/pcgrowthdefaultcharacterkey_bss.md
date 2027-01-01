# `pcgrowthdefaultcharacterkey.bss` Format

## Purpose

A PABR file holding one character key, `47` on client 3464. It sits next to [pcgrowth](../dbss/pcgrowth_dbss.md) and [pcgrowthsimply](pcgrowthsimply_bss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------------------- | ----- | -------------- | --------- |
| 2      | 3561 and later | `pcgrowthdefaultcharacterkey.bss` | 20    | 1 String Table | 4         |
| 1      | 1217 to 3537   | `pcgrowthdefaultcharacterkey.bss` | 18    | 1 String Table | 4         |

| Layout | File                              | Known         | Unknown    |
| ------ | --------------------------------- | ------------- | ---------- |
| 2      | `pcgrowthdefaultcharacterkey.bss` | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `pcgrowthdefaultcharacterkey.bss` | 18 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `b0291b6a61f8`  |
| 3561   | Layout 2 | `b0291b6a61f8`  |
| 3537   | Layout 1 | `b0291b6a61f8`  |
| 3483   | Layout 1 | `b0291b6a61f8`  |
| 3482   | Layout 1 | `b0291b6a61f8`  |
| 3474   | Layout 1 | `b0291b6a61f8`  |
| 3473   | Layout 1 | `b0291b6a61f8`  |
| 3464   | Layout 1 | `b0291b6a61f8`  |
| 3458   | Layout 1 | `b0291b6a61f8`  |
| 3454   | Layout 1 | `b0291b6a61f8`  |
| 3444   | Layout 1 | `b0291b6a61f8`  |
| 3435   | Layout 1 | `b0291b6a61f8`  |
| 3426   | Layout 1 | `b0291b6a61f8`  |
| 3418   | Layout 1 | `b0291b6a61f8`  |
| 3412   | Layout 1 | `b0291b6a61f8`  |
| 3402   | Layout 1 | `b0291b6a61f8`  |
| 3396   | Layout 1 | `b0291b6a61f8`  |
| 3387   | Layout 1 | `b0291b6a61f8`  |
| 3381   | Layout 1 | `b0291b6a61f8`  |
| 3373   | Layout 1 | `b0291b6a61f8`  |
| 3364   | Layout 1 | `b0291b6a61f8`  |
| 3356   | Layout 1 | `b0291b6a61f8`  |
| 3349   | Layout 1 | `b0291b6a61f8`  |
| 3342   | Layout 1 | `b0291b6a61f8`  |
| 3335   | Layout 1 | `b0291b6a61f8`  |
| 3326   | Layout 1 | `b0291b6a61f8`  |
| 3321   | Layout 1 | `b0291b6a61f8`  |
| 3314   | Layout 1 | `b0291b6a61f8`  |
| 3303   | Layout 1 | `b0291b6a61f8`  |
| 3302   | Layout 1 | `b0291b6a61f8`  |
| 3293   | Layout 1 | `b0291b6a61f8`  |
| 3283   | Layout 1 | `b0291b6a61f8`  |
| 3275   | Layout 1 | `b0291b6a61f8`  |
| 3267   | Layout 1 | `b0291b6a61f8`  |
| 3258   | Layout 1 | `b0291b6a61f8`  |
| 3251   | Layout 1 | `b0291b6a61f8`  |
| 3242   | Layout 1 | `b0291b6a61f8`  |
| 3235   | Layout 1 | `b0291b6a61f8`  |
| 3229   | Layout 1 | `b0291b6a61f8`  |
| 3212   | Layout 1 | `b0291b6a61f8`  |
| 3203   | Layout 1 | `b0291b6a61f8`  |
| 3193   | Layout 1 | `b0291b6a61f8`  |
| 3186   | Layout 1 | `b0291b6a61f8`  |
| 3177   | Layout 1 | `b0291b6a61f8`  |
| 3169   | Layout 1 | `b0291b6a61f8`  |
| 3158   | Layout 1 | `b0291b6a61f8`  |
| 3151   | Layout 1 | `b0291b6a61f8`  |
| 3144   | Layout 1 | `b0291b6a61f8`  |
| 3133   | Layout 1 | `b0291b6a61f8`  |
| 3125   | Layout 1 | `b0291b6a61f8`  |
| 3118   | Layout 1 | `b0291b6a61f8`  |
| 3111   | Layout 1 | `b0291b6a61f8`  |
| 3103   | Layout 1 | `b0291b6a61f8`  |
| 3095   | Layout 1 | `b0291b6a61f8`  |
| 3086   | Layout 1 | `b0291b6a61f8`  |
| 3072   | Layout 1 | `b0291b6a61f8`  |
| 3062   | Layout 1 | `b0291b6a61f8`  |
| 3052   | Layout 1 | `b0291b6a61f8`  |
| 3045   | Layout 1 | `b0291b6a61f8`  |
| 3037   | Layout 1 | `b0291b6a61f8`  |
| 3030   | Layout 1 | `b0291b6a61f8`  |
| 3021   | Layout 1 | `b0291b6a61f8`  |
| 3012   | Layout 1 | `b0291b6a61f8`  |
| 3002   | Layout 1 | `b0291b6a61f8`  |
| 2995   | Layout 1 | `b0291b6a61f8`  |
| 2987   | Layout 1 | `b0291b6a61f8`  |
| 2978   | Layout 1 | `b0291b6a61f8`  |
| 2970   | Layout 1 | `b0291b6a61f8`  |
| 2959   | Layout 1 | `b0291b6a61f8`  |
| 2951   | Layout 1 | `b0291b6a61f8`  |
| 2942   | Layout 1 | `b0291b6a61f8`  |
| 2935   | Layout 1 | `b0291b6a61f8`  |
| 2932   | Layout 1 | `b0291b6a61f8`  |
| 2923   | Layout 1 | `b0291b6a61f8`  |
| 2919   | Layout 1 | `b0291b6a61f8`  |
| 2907   | Layout 1 | `b0291b6a61f8`  |
| 2900   | Layout 1 | `b0291b6a61f8`  |
| 2891   | Layout 1 | `b0291b6a61f8`  |
| 2882   | Layout 1 | `b0291b6a61f8`  |
| 2872   | Layout 1 | `b0291b6a61f8`  |
| 2863   | Layout 1 | `b0291b6a61f8`  |
| 2855   | Layout 1 | `b0291b6a61f8`  |
| 2849   | Layout 1 | `b0291b6a61f8`  |
| 2844   | Layout 1 | `b0291b6a61f8`  |
| 2834   | Layout 1 | `b0291b6a61f8`  |
| 2825   | Layout 1 | `b0291b6a61f8`  |
| 2819   | Layout 1 | `b0291b6a61f8`  |
| 2811   | Layout 1 | `b0291b6a61f8`  |
| 2803   | Layout 1 | `b0291b6a61f8`  |
| 2794   | Layout 1 | `b0291b6a61f8`  |
| 2783   | Layout 1 | `b0291b6a61f8`  |
| 2774   | Layout 1 | `b0291b6a61f8`  |
| 2765   | Layout 1 | `b0291b6a61f8`  |
| 2756   | Layout 1 | `b0291b6a61f8`  |
| 2750   | Layout 1 | `b0291b6a61f8`  |
| 2743   | Layout 1 | `b0291b6a61f8`  |
| 2736   | Layout 1 | `b0291b6a61f8`  |
| 2726   | Layout 1 | `b0291b6a61f8`  |
| 2717   | Layout 1 | `b0291b6a61f8`  |
| 2709   | Layout 1 | `b0291b6a61f8`  |
| 2703   | Layout 1 | `b0291b6a61f8`  |
| 2695   | Layout 1 | `b0291b6a61f8`  |
| 2684   | Layout 1 | `b0291b6a61f8`  |
| 2672   | Layout 1 | `b0291b6a61f8`  |
| 2665   | Layout 1 | `b0291b6a61f8`  |
| 2657   | Layout 1 | `b0291b6a61f8`  |
| 2649   | Layout 1 | `b0291b6a61f8`  |
| 2644   | Layout 1 | `b0291b6a61f8`  |
| 2637   | Layout 1 | `b0291b6a61f8`  |
| 2629   | Layout 1 | `b0291b6a61f8`  |
| 2619   | Layout 1 | `b0291b6a61f8`  |
| 2612   | Layout 1 | `b0291b6a61f8`  |
| 2606   | Layout 1 | `b0291b6a61f8`  |
| 2602   | Layout 1 | `b0291b6a61f8`  |
| 2601   | Layout 1 | `b0291b6a61f8`  |
| 2592   | Layout 1 | `b0291b6a61f8`  |
| 2583   | Layout 1 | `b0291b6a61f8`  |
| 2575   | Layout 1 | `b0291b6a61f8`  |
| 2567   | Layout 1 | `b0291b6a61f8`  |
| 2560   | Layout 1 | `b0291b6a61f8`  |
| 2553   | Layout 1 | `b0291b6a61f8`  |
| 2545   | Layout 1 | `b0291b6a61f8`  |
| 2538   | Layout 1 | `b0291b6a61f8`  |
| 2529   | Layout 1 | `b0291b6a61f8`  |
| 2519   | Layout 1 | `b0291b6a61f8`  |
| 2513   | Layout 1 | `b0291b6a61f8`  |
| 2510   | Layout 1 | `b0291b6a61f8`  |
| 2507   | Layout 1 | `b0291b6a61f8`  |
| 2503   | Layout 1 | `b0291b6a61f8`  |
| 2498   | Layout 1 | `b0291b6a61f8`  |
| 2492   | Layout 1 | `b0291b6a61f8`  |
| 2487   | Layout 1 | `b0291b6a61f8`  |
| 2480   | Layout 1 | `b0291b6a61f8`  |
| 2474   | Layout 1 | `b0291b6a61f8`  |
| 2468   | Layout 1 | `b0291b6a61f8`  |
| 2460   | Layout 1 | `b0291b6a61f8`  |
| 2453   | Layout 1 | `b0291b6a61f8`  |
| 2444   | Layout 1 | `b0291b6a61f8`  |
| 2438   | Layout 1 | `b0291b6a61f8`  |
| 2434   | Layout 1 | `b0291b6a61f8`  |
| 2429   | Layout 1 | `b0291b6a61f8`  |
| 2421   | Layout 1 | `b0291b6a61f8`  |
| 2414   | Layout 1 | `b0291b6a61f8`  |
| 2407   | Layout 1 | `b0291b6a61f8`  |
| 2401   | Layout 1 | `b0291b6a61f8`  |
| 2397   | Layout 1 | `b0291b6a61f8`  |
| 2393   | Layout 1 | `b0291b6a61f8`  |
| 2384   | Layout 1 | `b0291b6a61f8`  |
| 2378   | Layout 1 | `b0291b6a61f8`  |
| 2372   | Layout 1 | `b0291b6a61f8`  |
| 2358   | Layout 1 | `b0291b6a61f8`  |
| 2352   | Layout 1 | `b0291b6a61f8`  |
| 2347   | Layout 1 | `b0291b6a61f8`  |
| 2343   | Layout 1 | `b0291b6a61f8`  |
| 2335   | Layout 1 | `b0291b6a61f8`  |
| 2327   | Layout 1 | `b0291b6a61f8`  |
| 2324   | Layout 1 | `b0291b6a61f8`  |
| 2319   | Layout 1 | `b0291b6a61f8`  |
| 2313   | Layout 1 | `b0291b6a61f8`  |
| 2308   | Layout 1 | `b0291b6a61f8`  |
| 2302   | Layout 1 | `b0291b6a61f8`  |
| 2295   | Layout 1 | `b0291b6a61f8`  |
| 2290   | Layout 1 | `b0291b6a61f8`  |
| 2284   | Layout 1 | `b0291b6a61f8`  |
| 2276   | Layout 1 | `b0291b6a61f8`  |
| 2269   | Layout 1 | `b0291b6a61f8`  |
| 2259   | Layout 1 | `b0291b6a61f8`  |
| 2250   | Layout 1 | `b0291b6a61f8`  |
| 2243   | Layout 1 | `b0291b6a61f8`  |
| 2235   | Layout 1 | `b0291b6a61f8`  |
| 2229   | Layout 1 | `b0291b6a61f8`  |
| 2224   | Layout 1 | `b0291b6a61f8`  |
| 2218   | Layout 1 | `b0291b6a61f8`  |
| 2215   | Layout 1 | `b0291b6a61f8`  |
| 2207   | Layout 1 | `b0291b6a61f8`  |
| 2203   | Layout 1 | `b0291b6a61f8`  |
| 2196   | Layout 1 | `b0291b6a61f8`  |
| 2192   | Layout 1 | `b0291b6a61f8`  |
| 2189   | Layout 1 | `b0291b6a61f8`  |
| 2183   | Layout 1 | `b0291b6a61f8`  |
| 2179   | Layout 1 | `b0291b6a61f8`  |
| 2171   | Layout 1 | `b0291b6a61f8`  |
| 2163   | Layout 1 | `b0291b6a61f8`  |
| 2156   | Layout 1 | `b0291b6a61f8`  |
| 2151   | Layout 1 | `b0291b6a61f8`  |
| 2147   | Layout 1 | `b0291b6a61f8`  |
| 2142   | Layout 1 | `b0291b6a61f8`  |
| 2138   | Layout 1 | `b0291b6a61f8`  |
| 2134   | Layout 1 | `b0291b6a61f8`  |
| 2130   | Layout 1 | `b0291b6a61f8`  |
| 2122   | Layout 1 | `b0291b6a61f8`  |
| 2107   | Layout 1 | `b0291b6a61f8`  |
| 2098   | Layout 1 | `b0291b6a61f8`  |
| 2089   | Layout 1 | `b0291b6a61f8`  |
| 2081   | Layout 1 | `b0291b6a61f8`  |
| 2073   | Layout 1 | `b0291b6a61f8`  |
| 2067   | Layout 1 | `b0291b6a61f8`  |
| 2063   | Layout 1 | `b0291b6a61f8`  |
| 2059   | Layout 1 | `b0291b6a61f8`  |
| 2052   | Layout 1 | `b0291b6a61f8`  |
| 2044   | Layout 1 | `b0291b6a61f8`  |
| 2039   | Layout 1 | `b0291b6a61f8`  |
| 2032   | Layout 1 | `b0291b6a61f8`  |
| 2025   | Layout 1 | `b0291b6a61f8`  |
| 2011   | Layout 1 | `b0291b6a61f8`  |
| 2005   | Layout 1 | `b0291b6a61f8`  |
| 2000   | Layout 1 | `b0291b6a61f8`  |
| 1996   | Layout 1 | `b0291b6a61f8`  |
| 1991   | Layout 1 | `b0291b6a61f8`  |
| 1985   | Layout 1 | `b0291b6a61f8`  |
| 1980   | Layout 1 | `b0291b6a61f8`  |
| 1969   | Layout 1 | `b0291b6a61f8`  |
| 1964   | Layout 1 | `b0291b6a61f8`  |
| 1958   | Layout 1 | `b0291b6a61f8`  |
| 1950   | Layout 1 | `b0291b6a61f8`  |
| 1945   | Layout 1 | `b0291b6a61f8`  |
| 1937   | Layout 1 | `b0291b6a61f8`  |
| 1933   | Layout 1 | `b0291b6a61f8`  |
| 1927   | Layout 1 | `b0291b6a61f8`  |
| 1921   | Layout 1 | `b0291b6a61f8`  |
| 1914   | Layout 1 | `b0291b6a61f8`  |
| 1908   | Layout 1 | `b0291b6a61f8`  |
| 1897   | Layout 1 | `b0291b6a61f8`  |
| 1892   | Layout 1 | `b0291b6a61f8`  |
| 1886   | Layout 1 | `b0291b6a61f8`  |
| 1881   | Layout 1 | `b0291b6a61f8`  |
| 1871   | Layout 1 | `b0291b6a61f8`  |
| 1866   | Layout 1 | `b0291b6a61f8`  |
| 1862   | Layout 1 | `b0291b6a61f8`  |
| 1854   | Layout 1 | `b0291b6a61f8`  |
| 1846   | Layout 1 | `b0291b6a61f8`  |
| 1838   | Layout 1 | `b0291b6a61f8`  |
| 1832   | Layout 1 | `b0291b6a61f8`  |
| 1826   | Layout 1 | `b0291b6a61f8`  |
| 1822   | Layout 1 | `b0291b6a61f8`  |
| 1818   | Layout 1 | `b0291b6a61f8`  |
| 1804   | Layout 1 | `b0291b6a61f8`  |
| 1794   | Layout 1 | `b0291b6a61f8`  |
| 1790   | Layout 1 | `b0291b6a61f8`  |
| 1784   | Layout 1 | `b0291b6a61f8`  |
| 1774   | Layout 1 | `b0291b6a61f8`  |
| 1771   | Layout 1 | `b0291b6a61f8`  |
| 1762   | Layout 1 | `b0291b6a61f8`  |
| 1759   | Layout 1 | `b0291b6a61f8`  |
| 1754   | Layout 1 | `b0291b6a61f8`  |
| 1749   | Layout 1 | `b0291b6a61f8`  |
| 1743   | Layout 1 | `b0291b6a61f8`  |
| 1737   | Layout 1 | `b0291b6a61f8`  |
| 1731   | Layout 1 | `b0291b6a61f8`  |
| 1725   | Layout 1 | `b0291b6a61f8`  |
| 1717   | Layout 1 | `b0291b6a61f8`  |
| 1710   | Layout 1 | `b0291b6a61f8`  |
| 1704   | Layout 1 | `b0291b6a61f8`  |
| 1698   | Layout 1 | `b0291b6a61f8`  |
| 1690   | Layout 1 | `b0291b6a61f8`  |
| 1685   | Layout 1 | `b0291b6a61f8`  |
| 1680   | Layout 1 | `b0291b6a61f8`  |
| 1674   | Layout 1 | `b0291b6a61f8`  |
| 1668   | Layout 1 | `b0291b6a61f8`  |
| 1659   | Layout 1 | `b0291b6a61f8`  |
| 1649   | Layout 1 | `b0291b6a61f8`  |
| 1642   | Layout 1 | `b0291b6a61f8`  |
| 1636   | Layout 1 | `b0291b6a61f8`  |
| 1628   | Layout 1 | `b0291b6a61f8`  |
| 1622   | Layout 1 | `b0291b6a61f8`  |
| 1614   | Layout 1 | `b0291b6a61f8`  |
| 1608   | Layout 1 | `b0291b6a61f8`  |
| 1602   | Layout 1 | `b0291b6a61f8`  |
| 1598   | Layout 1 | `b0291b6a61f8`  |
| 1594   | Layout 1 | `b0291b6a61f8`  |
| 1590   | Layout 1 | `b0291b6a61f8`  |
| 1587   | Layout 1 | `b0291b6a61f8`  |
| 1584   | Layout 1 | `b0291b6a61f8`  |
| 1579   | Layout 1 | `b0291b6a61f8`  |
| 1572   | Layout 1 | `b0291b6a61f8`  |
| 1565   | Layout 1 | `b0291b6a61f8`  |
| 1559   | Layout 1 | `b0291b6a61f8`  |
| 1554   | Layout 1 | `b0291b6a61f8`  |
| 1547   | Layout 1 | `b0291b6a61f8`  |
| 1537   | Layout 1 | `b0291b6a61f8`  |
| 1529   | Layout 1 | `b0291b6a61f8`  |
| 1524   | Layout 1 | `b0291b6a61f8`  |
| 1519   | Layout 1 | `b0291b6a61f8`  |
| 1509   | Layout 1 | `b0291b6a61f8`  |
| 1506   | Layout 1 | `b0291b6a61f8`  |
| 1504   | Layout 1 | `b0291b6a61f8`  |
| 1500   | Layout 1 | `b0291b6a61f8`  |
| 1493   | Layout 1 | `b0291b6a61f8`  |
| 1489   | Layout 1 | `b0291b6a61f8`  |
| 1485   | Layout 1 | `b0291b6a61f8`  |
| 1481   | Layout 1 | `b0291b6a61f8`  |
| 1474   | Layout 1 | `b0291b6a61f8`  |
| 1466   | Layout 1 | `b0291b6a61f8`  |
| 1462   | Layout 1 | `b0291b6a61f8`  |
| 1459   | Layout 1 | `b0291b6a61f8`  |
| 1453   | Layout 1 | `b0291b6a61f8`  |
| 1450   | Layout 1 | `b0291b6a61f8`  |
| 1445   | Layout 1 | `b0291b6a61f8`  |
| 1439   | Layout 1 | `b0291b6a61f8`  |
| 1433   | Layout 1 | `b0291b6a61f8`  |
| 1430   | Layout 1 | `b0291b6a61f8`  |
| 1426   | Layout 1 | `b0291b6a61f8`  |
| 1421   | Layout 1 | `b0291b6a61f8`  |
| 1417   | Layout 1 | `b0291b6a61f8`  |
| 1416   | Layout 1 | `b0291b6a61f8`  |
| 1409   | Layout 1 | `b0291b6a61f8`  |
| 1405   | Layout 1 | `b0291b6a61f8`  |
| 1401   | Layout 1 | `b0291b6a61f8`  |
| 1396   | Layout 1 | `b0291b6a61f8`  |
| 1391   | Layout 1 | `b0291b6a61f8`  |
| 1390   | Layout 1 | `b0291b6a61f8`  |
| 1386   | Layout 1 | `b0291b6a61f8`  |
| 1381   | Layout 1 | `b0291b6a61f8`  |
| 1379   | Layout 1 | `b0291b6a61f8`  |
| 1372   | Layout 1 | `b0291b6a61f8`  |
| 1366   | Layout 1 | `b0291b6a61f8`  |
| 1364   | Layout 1 | `b0291b6a61f8`  |
| 1363   | Layout 1 | `b0291b6a61f8`  |
| 1360   | Layout 1 | `b0291b6a61f8`  |
| 1358   | Layout 1 | `b0291b6a61f8`  |
| 1355   | Layout 1 | `b0291b6a61f8`  |
| 1351   | Layout 1 | `b0291b6a61f8`  |
| 1348   | Layout 1 | `b0291b6a61f8`  |
| 1346   | Layout 1 | `b0291b6a61f8`  |
| 1341   | Layout 1 | `b0291b6a61f8`  |
| 1340   | Layout 1 | `b0291b6a61f8`  |
| 1338   | Layout 1 | `b0291b6a61f8`  |
| 1335   | Layout 1 | `b0291b6a61f8`  |
| 1333   | Layout 1 | `b0291b6a61f8`  |
| 1329   | Layout 1 | `b0291b6a61f8`  |
| 1327   | Layout 1 | `b0291b6a61f8`  |
| 1324   | Layout 1 | `b0291b6a61f8`  |
| 1321   | Layout 1 | `b0291b6a61f8`  |
| 1319   | Layout 1 | `b0291b6a61f8`  |
| 1318   | Layout 1 | `b0291b6a61f8`  |
| 1316   | Layout 1 | `b0291b6a61f8`  |
| 1313   | Layout 1 | `b0291b6a61f8`  |
| 1311   | Layout 1 | `b0291b6a61f8`  |
| 1309   | Layout 1 | `b0291b6a61f8`  |
| 1304   | Layout 1 | `b0291b6a61f8`  |
| 1292   | Layout 1 | `b0291b6a61f8`  |
| 1286   | Layout 1 | `b0291b6a61f8`  |
| 1280   | Layout 1 | `b0291b6a61f8`  |
| 1276   | Layout 1 | `b0291b6a61f8`  |
| 1267   | Layout 1 | `b0291b6a61f8`  |
| 1261   | Layout 1 | `b0291b6a61f8`  |
| 1256   | Layout 1 | `b0291b6a61f8`  |
| 1250   | Layout 1 | `b0291b6a61f8`  |
| 1246   | Layout 1 | `b0291b6a61f8`  |
| 1239   | Layout 1 | `b0291b6a61f8`  |
| 1230   | Layout 1 | `b0291b6a61f8`  |
| 1226   | Layout 1 | `b0291b6a61f8`  |
| 1220   | Layout 1 | `b0291b6a61f8`  |
| 1217   | Layout 1 | `b0291b6a61f8`  |
| 1211   | No file  | `b0291b6a61f8`  |
| 1210   | No file  | `b0291b6a61f8`  |
| 1208   | No file  | `b0291b6a61f8`  |
| 1203   | No file  | `b0291b6a61f8`  |
| 1197   | No file  | `b0291b6a61f8`  |
| 1194   | No file  | `b0291b6a61f8`  |
| 1192   | No file  | `b0291b6a61f8`  |
| 1187   | No file  | `b0291b6a61f8`  |
| 1183   | No file  | `b0291b6a61f8`  |
| 1177   | No file  | `b0291b6a61f8`  |
| 1173   | No file  | `b0291b6a61f8`  |
| 1167   | No file  | `b0291b6a61f8`  |
| 1164   | No file  | `b0291b6a61f8`  |
| 1156   | No file  | `b0291b6a61f8`  |
| 1149   | No file  | `b0291b6a61f8`  |
| 1144   | No file  | `b0291b6a61f8`  |
| 1137   | No file  | `b0291b6a61f8`  |
| 1132   | No file  | `b0291b6a61f8`  |
| 1127   | No file  | `b0291b6a61f8`  |
| 1122   | No file  | `b0291b6a61f8`  |
| 1118   | No file  | `b0291b6a61f8`  |
| 1114   | No file  | `b0291b6a61f8`  |
| 1109   | No file  | `b0291b6a61f8`  |
| 1102   | No file  | `b0291b6a61f8`  |
| 1096   | No file  | `b0291b6a61f8`  |
| 1088   | No file  | `b0291b6a61f8`  |
| 1081   | No file  | `b0291b6a61f8`  |
| 1076   | No file  | `b0291b6a61f8`  |
| 1069   | No file  | `b0291b6a61f8`  |
| 1064   | No file  | `b0291b6a61f8`  |
| 1058   | No file  | `b0291b6a61f8`  |
| 1051   | No file  | `b0291b6a61f8`  |
| 1044   | No file  | `b0291b6a61f8`  |
| 1036   | No file  | `b0291b6a61f8`  |
| 1026   | No file  | `b0291b6a61f8`  |
| 1016   | No file  | `b0291b6a61f8`  |
| 1009   | No file  | `b0291b6a61f8`  |
| 1005   | No file  | `b0291b6a61f8`  |
| 1000   | No file  | `b0291b6a61f8`  |
| 998    | No file  | `b0291b6a61f8`  |
| 990    | No file  | `b0291b6a61f8`  |
| 979    | No file  | `b0291b6a61f8`  |
| 972    | No file  | `b0291b6a61f8`  |
| 963    | No file  | `b0291b6a61f8`  |
| 955    | No file  | `b0291b6a61f8`  |
| 946    | No file  | `b0291b6a61f8`  |
| 938    | No file  | `b0291b6a61f8`  |
| 927    | No file  | `b0291b6a61f8`  |
| 911    | No file  | `b0291b6a61f8`  |
| 904    | No file  | `b0291b6a61f8`  |
| 899    | No file  | `b0291b6a61f8`  |
| 894    | No file  | `b0291b6a61f8`  |
| 885    | No file  | `b0291b6a61f8`  |
| 879    | No file  | `b0291b6a61f8`  |
| 872    | No file  | `b0291b6a61f8`  |
| 864    | No file  | `b0291b6a61f8`  |
| 855    | No file  | `b0291b6a61f8`  |
| 853    | No file  | `b0291b6a61f8`  |
| 845    | No file  | `b0291b6a61f8`  |
| 837    | No file  | `b0291b6a61f8`  |
| 829    | No file  | `b0291b6a61f8`  |
| 822    | No file  | `b0291b6a61f8`  |
| 814    | No file  | `b0291b6a61f8`  |
| 805    | No file  | `b0291b6a61f8`  |
| 794    | No file  | `b0291b6a61f8`  |
| 787    | No file  | `b0291b6a61f8`  |
| 780    | No file  | `b0291b6a61f8`  |
| 771    | No file  | `b0291b6a61f8`  |
| 760    | No file  | `b0291b6a61f8`  |
| 748    | No file  | `b0291b6a61f8`  |
| 741    | No file  | `b0291b6a61f8`  |
| 736    | No file  | `b0291b6a61f8`  |
| 731    | No file  | `b0291b6a61f8`  |
| 723    | No file  | `b0291b6a61f8`  |
| 711    | No file  | `b0291b6a61f8`  |
| 707    | No file  | `b0291b6a61f8`  |
| 697    | No file  | `b0291b6a61f8`  |
| 689    | No file  | `b0291b6a61f8`  |
| 683    | No file  | `b0291b6a61f8`  |
| 678    | No file  | `b0291b6a61f8`  |
| 670    | No file  | `b0291b6a61f8`  |
| 661    | No file  | `b0291b6a61f8`  |
| 656    | No file  | `b0291b6a61f8`  |
| 652    | No file  | `b0291b6a61f8`  |
| 643    | No file  | `b0291b6a61f8`  |
| 637    | No file  | `b0291b6a61f8`  |
| 630    | No file  | `b0291b6a61f8`  |
| 627    | No file  | `b0291b6a61f8`  |
| 621    | No file  | `b0291b6a61f8`  |
| 617    | No file  | `b0291b6a61f8`  |
| 615    | No file  | `b0291b6a61f8`  |
| 606    | No file  | `b0291b6a61f8`  |
| 599    | No file  | `b0291b6a61f8`  |
| 592    | No file  | `b0291b6a61f8`  |
| 586    | No file  | `b0291b6a61f8`  |
| 577    | No file  | `b0291b6a61f8`  |
| 569    | No file  | `b0291b6a61f8`  |
| 561    | No file  | `b0291b6a61f8`  |
| 554    | No file  | `b0291b6a61f8`  |
| 542    | No file  | `b0291b6a61f8`  |
| 532    | No file  | `b0291b6a61f8`  |
| 531    | No file  | `b0291b6a61f8`  |
| 526    | No file  | `b0291b6a61f8`  |
| 521    | No file  | `b0291b6a61f8`  |
| 517    | No file  | `b0291b6a61f8`  |
| 510    | No file  | `b0291b6a61f8`  |
| 508    | No file  | `b0291b6a61f8`  |
| 504    | No file  | `b0291b6a61f8`  |
| 497    | No file  | `b0291b6a61f8`  |
| 491    | No file  | `b0291b6a61f8`  |
| 485    | No file  | `b0291b6a61f8`  |
| 478    | No file  | `b0291b6a61f8`  |
| 472    | No file  | `b0291b6a61f8`  |
| 466    | No file  | `b0291b6a61f8`  |
| 457    | No file  | `b0291b6a61f8`  |
| 452    | No file  | `b0291b6a61f8`  |
| 449    | No file  | `b0291b6a61f8`  |
| 435    | No file  | `b0291b6a61f8`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type         | Field              | Notes               |
| ------------------- | ------------ | ------------------ | ------------------- |
| `+0x00`             | char[4]      | magic              | `PABR`              |
| `+0x04`             | u32          | character_key      | `47` on client 3464 |
| `+0x08`             | String Table | string_table       | See String Table    |
| `string_table+0x00` | u32          | string_table_start | `8` |
| `string_table+0x04` | u32          | zero               | `0`                 |

The string table starts at `+0x08`, so the rows end after the single key.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 1

`character_key` is a u16, so the string table starts at `+0x06`.

### File Layout

| Offset              | Type         | Field              | Notes               |
| ------------------- | ------------ | ------------------ | ------------------- |
| `+0x00`             | char[4]      | magic | |
| `+0x04`             | u16          | character_key | |
| `+0x06`             | String Table | string_table | |
| `string_table+0x00` | u32          | string_table_start | |
| `string_table+0x04` | u32          | zero | |

## Notes

- `47` is the character key of class type 46 (`PYFW5`, LOC type 6 `PYFW5`) in `pcgrowth.dbss`, and also the row count of `pcgrowth.dbss`, `pcgrowthoffset.dbss` and `pcgrowthsimply.bss`.
- On client 1784 the file holds `65050`, a key of that client's `characterstaticoffset.dbss`, while its `pcgrowthoffset.dbss` declares 82 rows. The value is a character key on both clients; the match with the class count on client 3464 does not hold on client 1784.
