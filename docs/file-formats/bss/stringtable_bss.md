# `stringtable.bss` Format

## Purpose

The Korean source of the client's keyed UI strings. Each row pairs a string key
(`LUA_WIDGET_TOWNNPCNAVI_NPCTYPETEXT_6`) with its Korean text and a 32-bit key
hash. The hash is the LOC type `37` `str_id1`, so this file is how a key the
client scripts use turns into the translated text in `languagedata_*.loc`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes     | Records                    | Row bytes                   |
| ------ | -------------- | ----------------- | --------- | -------------------------- | --------------------------- |
| 3      | 1286 and later | `stringtable.bss` | 7,391,030 | 51,457 String Row, 8 Sheet | 16                          |
| 2      | 805 to 1280    | `stringtable.bss` | 3,486,767 | 25,408 String Row, 7 Sheet | 12                          |
| 1      | 435 to 794     | `stringtable.bss` | 3,496,300 | 20,210 String Row, 7 Sheet | 44 to 2,742, 173 on average |

| Layout | File              | Known                | Unknown          |
| ------ | ----------------- | -------------------- | ---------------- |
| 3      | `stringtable.bss` | 7,185,202 B (97.2%)  | 205,828 B (2.8%) |
| 2      | `stringtable.bss` | 3,486,767 B (100.0%) | 0 B (0.0%)       |
| 1      | `stringtable.bss` | 3,496,300 B (100.0%) | 0 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `91c4e5ce1c98`  |
| 3537   | Layout 3 | `91c4e5ce1c98`  |
| 3483   | Layout 3 | `91c4e5ce1c98`  |
| 3482   | Layout 3 | `91c4e5ce1c98`  |
| 3474   | Layout 3 | `91c4e5ce1c98`  |
| 3473   | Layout 3 | `91c4e5ce1c98`  |
| 3464   | Layout 3 | `91c4e5ce1c98`  |
| 3458   | Layout 3 | `91c4e5ce1c98`  |
| 3454   | Layout 3 | `91c4e5ce1c98`  |
| 3444   | Layout 3 | `91c4e5ce1c98`  |
| 3435   | Layout 3 | `91c4e5ce1c98`  |
| 3426   | Layout 3 | `91c4e5ce1c98`  |
| 3418   | Layout 3 | `91c4e5ce1c98`  |
| 3412   | Layout 3 | `91c4e5ce1c98`  |
| 3402   | Layout 3 | `91c4e5ce1c98`  |
| 3396   | Layout 3 | `91c4e5ce1c98`  |
| 3387   | Layout 3 | `91c4e5ce1c98`  |
| 3381   | Layout 3 | `91c4e5ce1c98`  |
| 3373   | Layout 3 | `91c4e5ce1c98`  |
| 3364   | Layout 3 | `91c4e5ce1c98`  |
| 3356   | Layout 3 | `91c4e5ce1c98`  |
| 3349   | Layout 3 | `91c4e5ce1c98`  |
| 3342   | Layout 3 | `91c4e5ce1c98`  |
| 3335   | Layout 3 | `91c4e5ce1c98`  |
| 3326   | Layout 3 | `91c4e5ce1c98`  |
| 3321   | Layout 3 | `91c4e5ce1c98`  |
| 3314   | Layout 3 | `91c4e5ce1c98`  |
| 3303   | Layout 3 | `91c4e5ce1c98`  |
| 3302   | Layout 3 | `91c4e5ce1c98`  |
| 3293   | Layout 3 | `91c4e5ce1c98`  |
| 3283   | Layout 3 | `91c4e5ce1c98`  |
| 3275   | Layout 3 | `91c4e5ce1c98`  |
| 3267   | Layout 3 | `91c4e5ce1c98`  |
| 3258   | Layout 3 | `91c4e5ce1c98`  |
| 3251   | Layout 3 | `91c4e5ce1c98`  |
| 3242   | Layout 3 | `91c4e5ce1c98`  |
| 3235   | Layout 3 | `91c4e5ce1c98`  |
| 3229   | Layout 3 | `91c4e5ce1c98`  |
| 3212   | Layout 3 | `91c4e5ce1c98`  |
| 3203   | Layout 3 | `91c4e5ce1c98`  |
| 3193   | Layout 3 | `91c4e5ce1c98`  |
| 3186   | Layout 3 | `91c4e5ce1c98`  |
| 3177   | Layout 3 | `91c4e5ce1c98`  |
| 3169   | Layout 3 | `91c4e5ce1c98`  |
| 3158   | Layout 3 | `91c4e5ce1c98`  |
| 3151   | Layout 3 | `91c4e5ce1c98`  |
| 3144   | Layout 3 | `91c4e5ce1c98`  |
| 3133   | Layout 3 | `91c4e5ce1c98`  |
| 3125   | Layout 3 | `91c4e5ce1c98`  |
| 3118   | Layout 3 | `91c4e5ce1c98`  |
| 3111   | Layout 3 | `91c4e5ce1c98`  |
| 3103   | Layout 3 | `91c4e5ce1c98`  |
| 3095   | Layout 3 | `91c4e5ce1c98`  |
| 3086   | Layout 3 | `91c4e5ce1c98`  |
| 3072   | Layout 3 | `91c4e5ce1c98`  |
| 3062   | Layout 3 | `91c4e5ce1c98`  |
| 3052   | Layout 3 | `91c4e5ce1c98`  |
| 3045   | Layout 3 | `91c4e5ce1c98`  |
| 3037   | Layout 3 | `91c4e5ce1c98`  |
| 3030   | Layout 3 | `91c4e5ce1c98`  |
| 3021   | Layout 3 | `91c4e5ce1c98`  |
| 3012   | Layout 3 | `91c4e5ce1c98`  |
| 3002   | Layout 3 | `91c4e5ce1c98`  |
| 2995   | Layout 3 | `91c4e5ce1c98`  |
| 2987   | Layout 3 | `91c4e5ce1c98`  |
| 2978   | Layout 3 | `91c4e5ce1c98`  |
| 2970   | Layout 3 | `91c4e5ce1c98`  |
| 2959   | Layout 3 | `91c4e5ce1c98`  |
| 2951   | Layout 3 | `91c4e5ce1c98`  |
| 2942   | Layout 3 | `91c4e5ce1c98`  |
| 2935   | Layout 3 | `91c4e5ce1c98`  |
| 2932   | Layout 3 | `91c4e5ce1c98`  |
| 2923   | Layout 3 | `91c4e5ce1c98`  |
| 2919   | Layout 3 | `91c4e5ce1c98`  |
| 2907   | Layout 3 | `91c4e5ce1c98`  |
| 2900   | Layout 3 | `91c4e5ce1c98`  |
| 2891   | Layout 3 | `91c4e5ce1c98`  |
| 2882   | Layout 3 | `91c4e5ce1c98`  |
| 2872   | Layout 3 | `91c4e5ce1c98`  |
| 2863   | Layout 3 | `91c4e5ce1c98`  |
| 2855   | Layout 3 | `91c4e5ce1c98`  |
| 2849   | Layout 3 | `91c4e5ce1c98`  |
| 2844   | Layout 3 | `91c4e5ce1c98`  |
| 2834   | Layout 3 | `91c4e5ce1c98`  |
| 2825   | Layout 3 | `91c4e5ce1c98`  |
| 2819   | Layout 3 | `91c4e5ce1c98`  |
| 2811   | Layout 3 | `91c4e5ce1c98`  |
| 2803   | Layout 3 | `91c4e5ce1c98`  |
| 2794   | Layout 3 | `91c4e5ce1c98`  |
| 2783   | Layout 3 | `91c4e5ce1c98`  |
| 2774   | Layout 3 | `91c4e5ce1c98`  |
| 2765   | Layout 3 | `91c4e5ce1c98`  |
| 2756   | Layout 3 | `91c4e5ce1c98`  |
| 2750   | Layout 3 | `91c4e5ce1c98`  |
| 2743   | Layout 3 | `91c4e5ce1c98`  |
| 2736   | Layout 3 | `91c4e5ce1c98`  |
| 2726   | Layout 3 | `91c4e5ce1c98`  |
| 2717   | Layout 3 | `91c4e5ce1c98`  |
| 2709   | Layout 3 | `91c4e5ce1c98`  |
| 2703   | Layout 3 | `91c4e5ce1c98`  |
| 2695   | Layout 3 | `91c4e5ce1c98`  |
| 2684   | Layout 3 | `91c4e5ce1c98`  |
| 2672   | Layout 3 | `91c4e5ce1c98`  |
| 2665   | Layout 3 | `91c4e5ce1c98`  |
| 2657   | Layout 3 | `91c4e5ce1c98`  |
| 2649   | Layout 3 | `91c4e5ce1c98`  |
| 2644   | Layout 3 | `91c4e5ce1c98`  |
| 2637   | Layout 3 | `91c4e5ce1c98`  |
| 2629   | Layout 3 | `91c4e5ce1c98`  |
| 2619   | Layout 3 | `91c4e5ce1c98`  |
| 2612   | Layout 3 | `91c4e5ce1c98`  |
| 2606   | Layout 3 | `91c4e5ce1c98`  |
| 2602   | Layout 3 | `91c4e5ce1c98`  |
| 2601   | Layout 3 | `91c4e5ce1c98`  |
| 2592   | Layout 3 | `91c4e5ce1c98`  |
| 2583   | Layout 3 | `91c4e5ce1c98`  |
| 2575   | Layout 3 | `91c4e5ce1c98`  |
| 2567   | Layout 3 | `91c4e5ce1c98`  |
| 2560   | Layout 3 | `91c4e5ce1c98`  |
| 2553   | Layout 3 | `91c4e5ce1c98`  |
| 2545   | Layout 3 | `91c4e5ce1c98`  |
| 2538   | Layout 3 | `91c4e5ce1c98`  |
| 2529   | Layout 3 | `91c4e5ce1c98`  |
| 2519   | Layout 3 | `91c4e5ce1c98`  |
| 2513   | Layout 3 | `91c4e5ce1c98`  |
| 2510   | Layout 3 | `91c4e5ce1c98`  |
| 2507   | Layout 3 | `91c4e5ce1c98`  |
| 2503   | Layout 3 | `91c4e5ce1c98`  |
| 2498   | Layout 3 | `91c4e5ce1c98`  |
| 2492   | Layout 3 | `91c4e5ce1c98`  |
| 2487   | Layout 3 | `91c4e5ce1c98`  |
| 2480   | Layout 3 | `91c4e5ce1c98`  |
| 2474   | Layout 3 | `91c4e5ce1c98`  |
| 2468   | Layout 3 | `91c4e5ce1c98`  |
| 2460   | Layout 3 | `91c4e5ce1c98`  |
| 2453   | Layout 3 | `91c4e5ce1c98`  |
| 2444   | Layout 3 | `91c4e5ce1c98`  |
| 2438   | Layout 3 | `91c4e5ce1c98`  |
| 2434   | Layout 3 | `91c4e5ce1c98`  |
| 2429   | Layout 3 | `91c4e5ce1c98`  |
| 2421   | Layout 3 | `91c4e5ce1c98`  |
| 2414   | Layout 3 | `91c4e5ce1c98`  |
| 2407   | Layout 3 | `91c4e5ce1c98`  |
| 2401   | Layout 3 | `91c4e5ce1c98`  |
| 2397   | Layout 3 | `91c4e5ce1c98`  |
| 2393   | Layout 3 | `91c4e5ce1c98`  |
| 2384   | Layout 3 | `91c4e5ce1c98`  |
| 2378   | Layout 3 | `91c4e5ce1c98`  |
| 2372   | Layout 3 | `91c4e5ce1c98`  |
| 2358   | Layout 3 | `91c4e5ce1c98`  |
| 2352   | Layout 3 | `91c4e5ce1c98`  |
| 2347   | Layout 3 | `91c4e5ce1c98`  |
| 2343   | Layout 3 | `91c4e5ce1c98`  |
| 2335   | Layout 3 | `91c4e5ce1c98`  |
| 2327   | Layout 3 | `91c4e5ce1c98`  |
| 2324   | Layout 3 | `91c4e5ce1c98`  |
| 2319   | Layout 3 | `91c4e5ce1c98`  |
| 2313   | Layout 3 | `91c4e5ce1c98`  |
| 2308   | Layout 3 | `91c4e5ce1c98`  |
| 2302   | Layout 3 | `91c4e5ce1c98`  |
| 2295   | Layout 3 | `91c4e5ce1c98`  |
| 2290   | Layout 3 | `91c4e5ce1c98`  |
| 2284   | Layout 3 | `91c4e5ce1c98`  |
| 2276   | Layout 3 | `91c4e5ce1c98`  |
| 2269   | Layout 3 | `91c4e5ce1c98`  |
| 2259   | Layout 3 | `91c4e5ce1c98`  |
| 2250   | Layout 3 | `91c4e5ce1c98`  |
| 2243   | Layout 3 | `91c4e5ce1c98`  |
| 2235   | Layout 3 | `91c4e5ce1c98`  |
| 2229   | Layout 3 | `91c4e5ce1c98`  |
| 2224   | Layout 3 | `91c4e5ce1c98`  |
| 2218   | Layout 3 | `91c4e5ce1c98`  |
| 2215   | Layout 3 | `91c4e5ce1c98`  |
| 2207   | Layout 3 | `91c4e5ce1c98`  |
| 2203   | Layout 3 | `91c4e5ce1c98`  |
| 2196   | Layout 3 | `91c4e5ce1c98`  |
| 2192   | Layout 3 | `91c4e5ce1c98`  |
| 2189   | Layout 3 | `91c4e5ce1c98`  |
| 2183   | Layout 3 | `91c4e5ce1c98`  |
| 2179   | Layout 3 | `91c4e5ce1c98`  |
| 2171   | Layout 3 | `91c4e5ce1c98`  |
| 2163   | Layout 3 | `91c4e5ce1c98`  |
| 2156   | Layout 3 | `91c4e5ce1c98`  |
| 2151   | Layout 3 | `91c4e5ce1c98`  |
| 2147   | Layout 3 | `91c4e5ce1c98`  |
| 2142   | Layout 3 | `91c4e5ce1c98`  |
| 2138   | Layout 3 | `91c4e5ce1c98`  |
| 2134   | Layout 3 | `91c4e5ce1c98`  |
| 2130   | Layout 3 | `91c4e5ce1c98`  |
| 2122   | Layout 3 | `91c4e5ce1c98`  |
| 2107   | Layout 3 | `91c4e5ce1c98`  |
| 2098   | Layout 3 | `91c4e5ce1c98`  |
| 2089   | Layout 3 | `91c4e5ce1c98`  |
| 2081   | Layout 3 | `91c4e5ce1c98`  |
| 2073   | Layout 3 | `91c4e5ce1c98`  |
| 2067   | Layout 3 | `91c4e5ce1c98`  |
| 2063   | Layout 3 | `91c4e5ce1c98`  |
| 2059   | Layout 3 | `91c4e5ce1c98`  |
| 2052   | Layout 3 | `91c4e5ce1c98`  |
| 2044   | Layout 3 | `91c4e5ce1c98`  |
| 2039   | Layout 3 | `91c4e5ce1c98`  |
| 2032   | Layout 3 | `91c4e5ce1c98`  |
| 2025   | Layout 3 | `91c4e5ce1c98`  |
| 2011   | Layout 3 | `91c4e5ce1c98`  |
| 2005   | Layout 3 | `91c4e5ce1c98`  |
| 2000   | Layout 3 | `91c4e5ce1c98`  |
| 1996   | Layout 3 | `91c4e5ce1c98`  |
| 1991   | Layout 3 | `91c4e5ce1c98`  |
| 1985   | Layout 3 | `91c4e5ce1c98`  |
| 1980   | Layout 3 | `91c4e5ce1c98`  |
| 1969   | Layout 3 | `91c4e5ce1c98`  |
| 1964   | Layout 3 | `91c4e5ce1c98`  |
| 1958   | Layout 3 | `91c4e5ce1c98`  |
| 1950   | Layout 3 | `91c4e5ce1c98`  |
| 1945   | Layout 3 | `91c4e5ce1c98`  |
| 1937   | Layout 3 | `91c4e5ce1c98`  |
| 1933   | Layout 3 | `91c4e5ce1c98`  |
| 1927   | Layout 3 | `91c4e5ce1c98`  |
| 1921   | Layout 3 | `91c4e5ce1c98`  |
| 1914   | Layout 3 | `91c4e5ce1c98`  |
| 1908   | Layout 3 | `91c4e5ce1c98`  |
| 1897   | Layout 3 | `91c4e5ce1c98`  |
| 1892   | Layout 3 | `91c4e5ce1c98`  |
| 1886   | Layout 3 | `91c4e5ce1c98`  |
| 1881   | Layout 3 | `91c4e5ce1c98`  |
| 1871   | Layout 3 | `91c4e5ce1c98`  |
| 1866   | Layout 3 | `91c4e5ce1c98`  |
| 1862   | Layout 3 | `91c4e5ce1c98`  |
| 1854   | Layout 3 | `91c4e5ce1c98`  |
| 1846   | Layout 3 | `91c4e5ce1c98`  |
| 1838   | Layout 3 | `91c4e5ce1c98`  |
| 1832   | Layout 3 | `91c4e5ce1c98`  |
| 1826   | Layout 3 | `91c4e5ce1c98`  |
| 1822   | Layout 3 | `91c4e5ce1c98`  |
| 1818   | Layout 3 | `91c4e5ce1c98`  |
| 1804   | Layout 3 | `91c4e5ce1c98`  |
| 1794   | Layout 3 | `91c4e5ce1c98`  |
| 1790   | Layout 3 | `91c4e5ce1c98`  |
| 1784   | Layout 3 | `91c4e5ce1c98`  |
| 1774   | Layout 3 | `91c4e5ce1c98`  |
| 1771   | Layout 3 | `91c4e5ce1c98`  |
| 1762   | Layout 3 | `91c4e5ce1c98`  |
| 1759   | Layout 3 | `91c4e5ce1c98`  |
| 1754   | Layout 3 | `91c4e5ce1c98`  |
| 1749   | Layout 3 | `91c4e5ce1c98`  |
| 1743   | Layout 3 | `91c4e5ce1c98`  |
| 1737   | Layout 3 | `91c4e5ce1c98`  |
| 1731   | Layout 3 | `91c4e5ce1c98`  |
| 1725   | Layout 3 | `91c4e5ce1c98`  |
| 1717   | Layout 3 | `91c4e5ce1c98`  |
| 1710   | Layout 3 | `91c4e5ce1c98`  |
| 1704   | Layout 3 | `91c4e5ce1c98`  |
| 1698   | Layout 3 | `91c4e5ce1c98`  |
| 1690   | Layout 3 | `91c4e5ce1c98`  |
| 1685   | Layout 3 | `91c4e5ce1c98`  |
| 1680   | Layout 3 | `91c4e5ce1c98`  |
| 1674   | Layout 3 | `91c4e5ce1c98`  |
| 1668   | Layout 3 | `91c4e5ce1c98`  |
| 1659   | Layout 3 | `91c4e5ce1c98`  |
| 1649   | Layout 3 | `91c4e5ce1c98`  |
| 1642   | Layout 3 | `91c4e5ce1c98`  |
| 1636   | Layout 3 | `91c4e5ce1c98`  |
| 1628   | Layout 3 | `91c4e5ce1c98`  |
| 1622   | Layout 3 | `91c4e5ce1c98`  |
| 1614   | Layout 3 | `91c4e5ce1c98`  |
| 1608   | Layout 3 | `91c4e5ce1c98`  |
| 1602   | Layout 3 | `91c4e5ce1c98`  |
| 1598   | Layout 3 | `91c4e5ce1c98`  |
| 1594   | Layout 3 | `91c4e5ce1c98`  |
| 1590   | Layout 3 | `91c4e5ce1c98`  |
| 1587   | Layout 3 | `91c4e5ce1c98`  |
| 1584   | Layout 3 | `91c4e5ce1c98`  |
| 1579   | Layout 3 | `91c4e5ce1c98`  |
| 1572   | Layout 3 | `91c4e5ce1c98`  |
| 1565   | Layout 3 | `91c4e5ce1c98`  |
| 1559   | Layout 3 | `91c4e5ce1c98`  |
| 1554   | Layout 3 | `91c4e5ce1c98`  |
| 1547   | Layout 3 | `91c4e5ce1c98`  |
| 1537   | Layout 3 | `91c4e5ce1c98`  |
| 1529   | Layout 3 | `91c4e5ce1c98`  |
| 1524   | Layout 3 | `91c4e5ce1c98`  |
| 1519   | Layout 3 | `91c4e5ce1c98`  |
| 1509   | Layout 3 | `91c4e5ce1c98`  |
| 1506   | Layout 3 | `91c4e5ce1c98`  |
| 1504   | Layout 3 | `91c4e5ce1c98`  |
| 1500   | Layout 3 | `91c4e5ce1c98`  |
| 1493   | Layout 3 | `91c4e5ce1c98`  |
| 1489   | Layout 3 | `91c4e5ce1c98`  |
| 1485   | Layout 3 | `91c4e5ce1c98`  |
| 1481   | Layout 3 | `91c4e5ce1c98`  |
| 1474   | Layout 3 | `91c4e5ce1c98`  |
| 1466   | Layout 3 | `91c4e5ce1c98`  |
| 1462   | Layout 3 | `91c4e5ce1c98`  |
| 1459   | Layout 3 | `91c4e5ce1c98`  |
| 1453   | Layout 3 | `91c4e5ce1c98`  |
| 1450   | Layout 3 | `91c4e5ce1c98`  |
| 1445   | Layout 3 | `91c4e5ce1c98`  |
| 1439   | Layout 3 | `91c4e5ce1c98`  |
| 1433   | Layout 3 | `91c4e5ce1c98`  |
| 1430   | Layout 3 | `91c4e5ce1c98`  |
| 1426   | Layout 3 | `91c4e5ce1c98`  |
| 1421   | Layout 3 | `91c4e5ce1c98`  |
| 1417   | Layout 3 | `91c4e5ce1c98`  |
| 1416   | Layout 3 | `91c4e5ce1c98`  |
| 1409   | Layout 3 | `91c4e5ce1c98`  |
| 1405   | Layout 3 | `91c4e5ce1c98`  |
| 1401   | Layout 3 | `91c4e5ce1c98`  |
| 1396   | Layout 3 | `91c4e5ce1c98`  |
| 1391   | Layout 3 | `91c4e5ce1c98`  |
| 1390   | Layout 3 | `91c4e5ce1c98`  |
| 1386   | Layout 3 | `91c4e5ce1c98`  |
| 1381   | Layout 3 | `91c4e5ce1c98`  |
| 1379   | Layout 3 | `91c4e5ce1c98`  |
| 1372   | Layout 3 | `91c4e5ce1c98`  |
| 1366   | Layout 3 | `91c4e5ce1c98`  |
| 1364   | Layout 3 | `91c4e5ce1c98`  |
| 1363   | Layout 3 | `91c4e5ce1c98`  |
| 1360   | Layout 3 | `91c4e5ce1c98`  |
| 1358   | Layout 3 | `91c4e5ce1c98`  |
| 1355   | Layout 3 | `91c4e5ce1c98`  |
| 1351   | Layout 3 | `91c4e5ce1c98`  |
| 1348   | Layout 3 | `91c4e5ce1c98`  |
| 1346   | Layout 3 | `91c4e5ce1c98`  |
| 1341   | Layout 3 | `91c4e5ce1c98`  |
| 1340   | Layout 3 | `91c4e5ce1c98`  |
| 1338   | Layout 3 | `91c4e5ce1c98`  |
| 1335   | Layout 3 | `91c4e5ce1c98`  |
| 1333   | Layout 3 | `91c4e5ce1c98`  |
| 1329   | Layout 3 | `91c4e5ce1c98`  |
| 1327   | Layout 3 | `91c4e5ce1c98`  |
| 1324   | Layout 3 | `91c4e5ce1c98`  |
| 1321   | Layout 3 | `91c4e5ce1c98`  |
| 1319   | Layout 3 | `91c4e5ce1c98`  |
| 1318   | Layout 3 | `91c4e5ce1c98`  |
| 1316   | Layout 3 | `91c4e5ce1c98`  |
| 1313   | Layout 3 | `91c4e5ce1c98`  |
| 1311   | Layout 3 | `91c4e5ce1c98`  |
| 1309   | Layout 3 | `91c4e5ce1c98`  |
| 1304   | Layout 3 | `91c4e5ce1c98`  |
| 1292   | Layout 3 | `91c4e5ce1c98`  |
| 1286   | Layout 3 | `91c4e5ce1c98`  |
| 1280   | Layout 2 | `91c4e5ce1c98`  |
| 1276   | Layout 2 | `91c4e5ce1c98`  |
| 1267   | Layout 2 | `91c4e5ce1c98`  |
| 1261   | Layout 2 | `91c4e5ce1c98`  |
| 1256   | Layout 2 | `91c4e5ce1c98`  |
| 1250   | Layout 2 | `91c4e5ce1c98`  |
| 1246   | Layout 2 | `91c4e5ce1c98`  |
| 1239   | Layout 2 | `91c4e5ce1c98`  |
| 1230   | Layout 2 | `91c4e5ce1c98`  |
| 1226   | Layout 2 | `91c4e5ce1c98`  |
| 1220   | Layout 2 | `91c4e5ce1c98`  |
| 1217   | Layout 2 | `91c4e5ce1c98`  |
| 1211   | Layout 2 | `91c4e5ce1c98`  |
| 1210   | Layout 2 | `91c4e5ce1c98`  |
| 1208   | Layout 2 | `91c4e5ce1c98`  |
| 1203   | Layout 2 | `91c4e5ce1c98`  |
| 1197   | Layout 2 | `91c4e5ce1c98`  |
| 1194   | Layout 2 | `91c4e5ce1c98`  |
| 1192   | Layout 2 | `91c4e5ce1c98`  |
| 1187   | Layout 2 | `91c4e5ce1c98`  |
| 1183   | Layout 2 | `91c4e5ce1c98`  |
| 1177   | Layout 2 | `91c4e5ce1c98`  |
| 1173   | Layout 2 | `91c4e5ce1c98`  |
| 1167   | Layout 2 | `91c4e5ce1c98`  |
| 1164   | Layout 2 | `91c4e5ce1c98`  |
| 1156   | Layout 2 | `91c4e5ce1c98`  |
| 1149   | Layout 2 | `91c4e5ce1c98`  |
| 1144   | Layout 2 | `91c4e5ce1c98`  |
| 1137   | Layout 2 | `91c4e5ce1c98`  |
| 1132   | Layout 2 | `91c4e5ce1c98`  |
| 1127   | Layout 2 | `91c4e5ce1c98`  |
| 1122   | Layout 2 | `91c4e5ce1c98`  |
| 1118   | Layout 2 | `91c4e5ce1c98`  |
| 1114   | Layout 2 | `91c4e5ce1c98`  |
| 1109   | Layout 2 | `91c4e5ce1c98`  |
| 1102   | Layout 2 | `91c4e5ce1c98`  |
| 1096   | Layout 2 | `91c4e5ce1c98`  |
| 1088   | Layout 2 | `91c4e5ce1c98`  |
| 1081   | Layout 2 | `91c4e5ce1c98`  |
| 1076   | Layout 2 | `91c4e5ce1c98`  |
| 1069   | Layout 2 | `91c4e5ce1c98`  |
| 1064   | Layout 2 | `91c4e5ce1c98`  |
| 1058   | Layout 2 | `91c4e5ce1c98`  |
| 1051   | Layout 2 | `91c4e5ce1c98`  |
| 1044   | Layout 2 | `91c4e5ce1c98`  |
| 1036   | Layout 2 | `91c4e5ce1c98`  |
| 1026   | Layout 2 | `91c4e5ce1c98`  |
| 1016   | Layout 2 | `91c4e5ce1c98`  |
| 1009   | Layout 2 | `91c4e5ce1c98`  |
| 1005   | Layout 2 | `91c4e5ce1c98`  |
| 1000   | Layout 2 | `91c4e5ce1c98`  |
| 998    | Layout 2 | `91c4e5ce1c98`  |
| 990    | Layout 2 | `91c4e5ce1c98`  |
| 979    | Layout 2 | `91c4e5ce1c98`  |
| 972    | Layout 2 | `91c4e5ce1c98`  |
| 963    | Layout 2 | `91c4e5ce1c98`  |
| 955    | Layout 2 | `91c4e5ce1c98`  |
| 946    | Layout 2 | `91c4e5ce1c98`  |
| 938    | Layout 2 | `91c4e5ce1c98`  |
| 927    | Layout 2 | `91c4e5ce1c98`  |
| 911    | Layout 2 | `91c4e5ce1c98`  |
| 904    | Layout 2 | `91c4e5ce1c98`  |
| 899    | Layout 2 | `91c4e5ce1c98`  |
| 894    | Layout 2 | `91c4e5ce1c98`  |
| 885    | Layout 2 | `91c4e5ce1c98`  |
| 879    | Layout 2 | `91c4e5ce1c98`  |
| 872    | Layout 2 | `91c4e5ce1c98`  |
| 864    | Layout 2 | `91c4e5ce1c98`  |
| 855    | Layout 2 | `91c4e5ce1c98`  |
| 853    | Layout 2 | `91c4e5ce1c98`  |
| 845    | Layout 2 | `91c4e5ce1c98`  |
| 837    | Layout 2 | `91c4e5ce1c98`  |
| 829    | Layout 2 | `91c4e5ce1c98`  |
| 822    | Layout 2 | `91c4e5ce1c98`  |
| 814    | Layout 2 | `91c4e5ce1c98`  |
| 805    | Layout 2 | `91c4e5ce1c98`  |
| 794    | Layout 1 | `91c4e5ce1c98`  |
| 787    | Layout 1 | `91c4e5ce1c98`  |
| 780    | Layout 1 | `91c4e5ce1c98`  |
| 771    | Layout 1 | `91c4e5ce1c98`  |
| 760    | Layout 1 | `91c4e5ce1c98`  |
| 748    | Layout 1 | `91c4e5ce1c98`  |
| 741    | Layout 1 | `91c4e5ce1c98`  |
| 736    | Layout 1 | `91c4e5ce1c98`  |
| 731    | Layout 1 | `91c4e5ce1c98`  |
| 723    | Layout 1 | `91c4e5ce1c98`  |
| 711    | Layout 1 | `91c4e5ce1c98`  |
| 707    | Layout 1 | `91c4e5ce1c98`  |
| 697    | Layout 1 | `91c4e5ce1c98`  |
| 689    | Layout 1 | `91c4e5ce1c98`  |
| 683    | Layout 1 | `91c4e5ce1c98`  |
| 678    | Layout 1 | `91c4e5ce1c98`  |
| 670    | Layout 1 | `91c4e5ce1c98`  |
| 661    | Layout 1 | `91c4e5ce1c98`  |
| 656    | Layout 1 | `91c4e5ce1c98`  |
| 652    | Layout 1 | `91c4e5ce1c98`  |
| 643    | Layout 1 | `91c4e5ce1c98`  |
| 637    | Layout 1 | `91c4e5ce1c98`  |
| 630    | Layout 1 | `91c4e5ce1c98`  |
| 627    | Layout 1 | `91c4e5ce1c98`  |
| 621    | Layout 1 | `91c4e5ce1c98`  |
| 617    | Layout 1 | `91c4e5ce1c98`  |
| 615    | Layout 1 | `91c4e5ce1c98`  |
| 606    | Layout 1 | `91c4e5ce1c98`  |
| 599    | Layout 1 | `91c4e5ce1c98`  |
| 592    | Layout 1 | `91c4e5ce1c98`  |
| 586    | Layout 1 | `91c4e5ce1c98`  |
| 577    | Layout 1 | `91c4e5ce1c98`  |
| 569    | Layout 1 | `91c4e5ce1c98`  |
| 561    | Layout 1 | `91c4e5ce1c98`  |
| 554    | Layout 1 | `91c4e5ce1c98`  |
| 542    | Layout 1 | `91c4e5ce1c98`  |
| 532    | Layout 1 | `91c4e5ce1c98`  |
| 531    | Layout 1 | `91c4e5ce1c98`  |
| 526    | Layout 1 | `91c4e5ce1c98`  |
| 521    | Layout 1 | `91c4e5ce1c98`  |
| 517    | Layout 1 | `91c4e5ce1c98`  |
| 510    | Layout 1 | `91c4e5ce1c98`  |
| 508    | Layout 1 | `91c4e5ce1c98`  |
| 504    | Layout 1 | `91c4e5ce1c98`  |
| 497    | Layout 1 | `91c4e5ce1c98`  |
| 491    | Layout 1 | `91c4e5ce1c98`  |
| 485    | Layout 1 | `91c4e5ce1c98`  |
| 478    | Layout 1 | `91c4e5ce1c98`  |
| 472    | Layout 1 | `91c4e5ce1c98`  |
| 466    | Layout 1 | `91c4e5ce1c98`  |
| 457    | Layout 1 | `91c4e5ce1c98`  |
| 452    | Layout 1 | `91c4e5ce1c98`  |
| 449    | Layout 1 | `91c4e5ce1c98`  |
| 435    | Layout 1 | `91c4e5ce1c98`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                       |
| --------------------- | -------- | ---------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Translated text, type `37` keyed by the row hash and sheet |

All multi-byte values are little-endian unless noted otherwise.

## Layout 3

### File Layout

A PABR file of eight sheets, followed by the same counted string table and
8-byte trailer as [`npcsimply.bss`](npcsimply_bss.md#string-table-variable-4-bytes--strings). Every
string in the table is UTF-16LE (`is_wide=1`).

| Offset              | Type               | Field              | Notes                                                |
| ------------------- | ------------------ | ------------------ | ---------------------------------------------------- |
| `+0x00`             | char[4]            | magic              | ASCII `PABR`                                         |
| `+0x04`             | u32                | sheet_count        | `8` on client 3458                                   |
| `+0x08`             | Sheet[sheet_count] | sheets             | Sheets back to back, see Sheet                       |
| `sheets+0x00`       | String Table       | string_table       | See String Table                                     |
| `string_table+0x00` | u32                | string_table_start | Where the last sheet ends (`0xC6DD8` on client 3458) |
| `string_table+0x04` | u32                | zero               | Always `0`                                           |

### Sheet (variable: 12 bytes + rows)

A 12-byte sheet header, then the sheet's rows.

| Offset  | Type                  | Field      | Notes                                                          |
| ------- | --------------------- | ---------- | -------------------------------------------------------------- |
| `+0x00` | u32                   | sheet_hash | Key hash of the sheet name (see Key Hash)                      |
| `+0x04` | u32                   | name_ref   | String table index of the sheet name (`GAME`, `RESOURCE`, ...) |
| `+0x08` | u32                   | row_count  | Number of 16-byte rows that follow                             |
| `+0x0C` | String Row[row_count] | rows       | See String Row                                                 |

### String Row (16 bytes)

| Offset  | Type | Field      | Notes                                                                  |
| ------- | ---- | ---------- | ---------------------------------------------------------------------- |
| `+0x00` | u32  | key_hash   | Key hash of the key string (see Key Hash); the LOC type `37` `str_id1` |
| `+0x04` | u32  | key_ref    | String table index of the key, e.g. `NPCSHOP_BUY`                      |
| `+0x08` | u32  | value_ref  | String table index of the Korean text; never empty, 7 are one space    |
| `+0x0C` | u32  | unknown_0c | Always `0`                                                             |

Rows are not sorted by hash or key. The string table is interned: each string
is stored once, in the order the sheets first use it (sheet name, then key
and value of each row), and later uses point back. No key repeats within a
sheet; 6,553 values reuse an earlier text such as `"확인"`.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                 |
| ------- | ------------------ | ------------ | ------------------------------------- |
| `+0x00` | u32                | string_count | `95,195` strings on client 3458       |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries, all UTF-16LE     |

## Layout 2

### String Row (12 bytes)

| Offset  | Type | Field     | Notes                                       |
| ------- | ---- | --------- | ------------------------------------------- |
| `+0x00` | u32  | key_hash  | See Layout 3                                |
| `+0x04` | u32  | key_ref   | See Layout 3                                |
| `+0x08` | u32  | value_ref | See Layout 3. The row has no fourth u32 yet |

## Layout 1

A file without the PABR magic, string table and trailer. Every string is
stored where it is used.

### File Layout

| Offset  | Type               | Field       | Notes                          |
| ------- | ------------------ | ----------- | ------------------------------ |
| `+0x00` | u32                | sheet_count | `7` on clients 435 to 794      |
| `+0x04` | Sheet[sheet_count] | sheets      | Back to back, to the file's end |

### Sheet (variable: 16 bytes + name + rows)

| Offset      | Type                  | Field      | Notes                                 |
| ----------- | --------------------- | ---------- | ------------------------------------- |
| `+0x00`     | u32                   | sheet_hash | Key hash of the sheet name            |
| `+0x04`     | str16                 | name       | The sheet name (`GAME`)               |
| `name+0x00` | u32                   | row_count  | Number of rows that follow            |
| `name+0x04` | String Row[row_count] | rows       | See String Row                        |

### String Row (variable: 20 bytes + strings)

| Offset     | Type  | Field    | Notes                                                              |
| ---------- | ----- | -------- | ------------------------------------------------------------------ |
| `+0x00`    | u32   | key_hash | Key hash of the key string, as in Layout 3                         |
| `+0x04`    | str16 | key      | The key, e.g. `LUA_CHARACTERINFO_TXT_DESC_1`                       |
| `key+0x00` | str16 | value    | The text, English or Korean in the NA files of these clients      |

## Key Hash

`key_hash` and `sheet_hash` are Bob Jenkins' lookup3 `hashlittle()` over the
UTF-16LE string without a terminator, seed `0xC5EDE`:
`LUA_GROWTHPASS_WIDGET_ICON_NOTICE_NEW_DESC` -> `1517777731`, `GAME` ->
`3183609639`. It matches all 50,992 key hashes and all 8 sheet hashes on
client 3464 (`test_every_key_hash_is_the_key_hash_of_its_key` and
`test_every_sheet_hash_is_the_key_hash_of_its_name`). The same function keys
the LOC type 59 TextBind texts (see `languagedata_loc.md`, Type 59). The
browser computes it with `key_hash()` in `_common/string_hash.py`.

## Sheets

The sheet order is fixed on client 3458. `loc str_id2` is the LOC type `37`
`str_id2` that every LOC row of that sheet's keys carries.

| # | Name          | Hash         | Rows   | `loc str_id2` | Holds                                                      |
| - | ------------- | ------------ | ------ | ------------- | ---------------------------------------------------------- |
| 0 | `GAME`        | `0xBDC20727` | 22,936 | `1`           | Lua UI strings (`LUA_*`, `WEBHELPER_*`), labels and tooltips |
| 1 | `SymbolNo`    | `0xA9B8EA3C` | 4,529  | `6`           | Server error and result messages (`eErrNo*`)               |
| 2 | `IMAGESLIDE`  | `0x8AD0A01B` | 204    | `7`           | Image slide subtitles (`SEQUENCE_SUBTITLE_IMAGE_SLIDE_*`)  |
| 3 | `ACTIONCHART` | `0x138A8C63` | 2,000  | `3`           | Speech bubbles and action lines (`Bubble_*`, `Trade_*`)     |
| 4 | `RESOURCE`    | `0x9C44332D` | 9,525  | `2`           | UI panel resources (`PANEL_*`)                             |
| 5 | `CUTSCENE`    | `0x08342431` | 8,564  | `0`           | Cutscene subtitles (`CS_*`)                                |
| 6 | `TOOL`        | `0xE09F9402` | 785    | `4`           | Enum labels (`eSymNo*`), e.g. chat types, log reasons      |
| 7 | `WEB`         | `0xA5AA1B9E` | 2,360  | `5`           | In-game web page strings (`WEB_*`)                         |

This settles which LOC type `37` `str_id2` is which sheet (the old
"Type 37 sheet names" question in
[`languagedata_loc.md`](../other/languagedata_loc.md)).

## LOC Join

Look up a key's translated text as LOC type `37`, `str_id1 = key_hash`,
`str_id2 = ` the sheet's `loc str_id2`, `str_id3 = 0`, `str_id4 = 0`.

- 50,779 of the 50,903 rows have a LOC row on client 3458. The other 124
  (62 `GAME`, 33 `CUTSCENE`, 17 `RESOURCE`, 12 `SymbolNo`) have Korean text
  only; they read like newer content not yet translated, so fall back to
  the Korean `value_ref` text.
- 44 keys sit in two sheets (`NPCSHOP_BUY` in `GAME` and `RESOURCE`). Both
  rows carry the same hash and share the key string, and LOC keeps them
  apart by `str_id2`, which can hold different text (`ALCHEMY_MANUFACTURE_BTN_MANUFACTURE`:
  `GAME` "Start", `RESOURCE` "Start Crafting"). So the hash depends on the
  key alone, not on the sheet.
- 3,027 LOC type `37` `str_id1` values have no row here; keys dropped from
  the client whose translations LOC still carries.
- 352 LOC rows use `str_id3 = 1` as a second variant of a key, mostly
  regional URLs (`WEBHELPER_*_EN`) and date lines (`*_GMT`, `*_UTC`). 164 keys
  have only the `str_id3 = 1` row, so a lookup should try `str_id3 = 0` first
  and then `1`. `str_id4` is always `0`.

### Town NPC Navigation Types

The `GAME` sheet holds the town NPC navigation labels as
`LUA_WIDGET_TOWNNPCNAVI_NPCTYPETEXT_1` to `_39`, one per number with no gaps.
The client picks them by `SpawnType`, and the suffix is not always the
`SpawnType` value; the full mapping is the Navi label column of
[`characterspawntype.dbss` SpawnType](../dbss/characterspawntype_dbss.md#spawntype).
A few, as the English LOC text:

| Key suffix | Korean        | English (LOC)              | SpawnType          |
| ---------- | ------------- | -------------------------- | ------------------ |
| `_1`       | 기술 교관     | Skill Instructor           | `SkillTrainer` (1) |
| `_6`       | 창고          | Storage                    | `WareHouse` (6)    |
| `_25`      | 아이템 거래소 | Central Market             | `ItemMarket` (25)  |
| `_35`      | 악기 상인     | Instruments                | `Instrument` (40)  |
| `_39`      | 황실제작 납품 | Imperial Crafting Delivery | `SupplyShop` (33)  |

The client reads these through `PAGetString(Defines.StringSheet_GAME, key)`,
so a script's `StringSheet_<name>` picks the sheet and with it the LOC
`str_id2`.

## Notes

- Seven `GAME` values are a single space (`LUA_JOIN_LOCALWAR_RULE7`,
  `LUA_LOCALWARINFO_DESC_RULETEXT_9` and others on client 3458), unused rule
  and condition lines; the table shows them as a dash when LOC has no text.
- Some values forward to another text rather than holding it, e.g.
  `ALCHEMY_COOK_TEXT_DESCRPITION` = `{TextBind:TEXTBIND_ALCHEMY_COOK_TEXT_DESCRPITION}`,
  and the LOC text keeps the same placeholder. The text it names is LOC type
  59, keyed by the key hash of the name (`languagedata_loc.md`, Type 59), or
  the Korean `textbind.dbss` record of that key. The Text column shows it
  filled; the Korean column keeps the value as stored. 460 values hold a
  placeholder on client 3464. Values also carry `<PAColor...>` tags and
  `{name}` placeholders.
- bdo-data-extractor names the sheets `GAME`, `RESOURCE`, `ACTIONCHART` and
  others; the names are stored in this file, so that part is now confirmed.

## Open Questions

### `str_id3 = 1` Variants

352 LOC type `37` rows use `str_id3 = 1`. Most look like a second,
region-specific text of the key (a newer URL, a UTC instead of GMT date line),
but some keys have only the `str_id3 = 1` row. Which condition makes the client
pick variant `1` is not known.
