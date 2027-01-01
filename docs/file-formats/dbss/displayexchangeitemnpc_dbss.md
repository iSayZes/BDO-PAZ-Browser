# `displayexchangeitemnpc.dbss` Format

## Purpose

The item exchanges an NPC dialog lists in its exchange window: each row
names an NPC and one of its dialogs, and lists the `itemexchangebynpc.dbss`
keys (need item and count, result item and count) the window shows.
`displayexchangeitemnpcoffset.dbss` is the index into it, keyed by
`dialog_index << 16 | npc_character_key`, the same key
[`detail_dialog.dbss`](detail_dialog_dbss.md) uses for the dialog.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records        | Row bytes               |
| ------ | -------------- | ----------------------------------- | ----- | -------------- | ----------------------- |
| 2      | 3561 and later | `displayexchangeitemnpc.dbss`       | 3,688 | 124 Row        | 24 to 66, 30 on average |
| 2      | 3561 and later | `displayexchangeitemnpcoffset.dbss` | 1,988 | 124 Offset Row | 16                      |
| 1      | 1346 to 3537   | `displayexchangeitemnpc.dbss`       | 2,944 | 124 Row        | 18 to 60, 24 on average |
| 1      | 1346 to 3537   | `displayexchangeitemnpcoffset.dbss` | 1,492 | 124 Offset Row | 12                      |

| Layout | File                                | Known            | Unknown    |
| ------ | ----------------------------------- | ---------------- | ---------- |
| 2      | `displayexchangeitemnpc.dbss`       | 3,688 B (100.0%) | 0 B (0.0%) |
| 2      | `displayexchangeitemnpcoffset.dbss` | 1,988 B (100.0%) | 0 B (0.0%) |
| 1      | `displayexchangeitemnpc.dbss`       | 2,944 B (100.0%) | 0 B (0.0%) |
| 1      | `displayexchangeitemnpcoffset.dbss` | 1,492 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `05a9f4193a7c`  |
| 3561   | Layout 2             | `05a9f4193a7c`  |
| 3537   | Layout 1             | `05a9f4193a7c`  |
| 3483   | Layout 1             | `05a9f4193a7c`  |
| 3482   | Layout 1             | `05a9f4193a7c`  |
| 3474   | Layout 1             | `05a9f4193a7c`  |
| 3473   | Layout 1             | `05a9f4193a7c`  |
| 3464   | Layout 1             | `05a9f4193a7c`  |
| 3458   | Layout 1             | `05a9f4193a7c`  |
| 3454   | Layout 1             | `05a9f4193a7c`  |
| 3444   | Layout 1             | `05a9f4193a7c`  |
| 3435   | Layout 1             | `05a9f4193a7c`  |
| 3426   | Layout 1             | `05a9f4193a7c`  |
| 3418   | Layout 1             | `05a9f4193a7c`  |
| 3412   | Layout 1             | `05a9f4193a7c`  |
| 3402   | Layout 1             | `05a9f4193a7c`  |
| 3396   | Layout 1             | `05a9f4193a7c`  |
| 3387   | Layout 1             | `05a9f4193a7c`  |
| 3381   | Layout 1             | `05a9f4193a7c`  |
| 3373   | Layout 1             | `05a9f4193a7c`  |
| 3364   | Layout 1             | `05a9f4193a7c`  |
| 3356   | Layout 1             | `05a9f4193a7c`  |
| 3349   | Layout 1             | `05a9f4193a7c`  |
| 3342   | Layout 1             | `05a9f4193a7c`  |
| 3335   | Layout 1             | `05a9f4193a7c`  |
| 3326   | Layout 1             | `05a9f4193a7c`  |
| 3321   | Layout 1             | `05a9f4193a7c`  |
| 3314   | Layout 1             | `05a9f4193a7c`  |
| 3303   | Layout 1             | `05a9f4193a7c`  |
| 3302   | Layout 1             | `05a9f4193a7c`  |
| 3293   | Layout 1             | `05a9f4193a7c`  |
| 3283   | Layout 1             | `05a9f4193a7c`  |
| 3275   | Layout 1             | `05a9f4193a7c`  |
| 3267   | Layout 1             | `05a9f4193a7c`  |
| 3258   | Layout 1             | `05a9f4193a7c`  |
| 3251   | Layout 1             | `05a9f4193a7c`  |
| 3242   | Layout 1             | `05a9f4193a7c`  |
| 3235   | Layout 1             | `05a9f4193a7c`  |
| 3229   | Layout 1             | `05a9f4193a7c`  |
| 3212   | Layout 1             | `05a9f4193a7c`  |
| 3203   | Layout 1             | `05a9f4193a7c`  |
| 3193   | Layout 1             | `05a9f4193a7c`  |
| 3186   | Layout 1             | `05a9f4193a7c`  |
| 3177   | Layout 1             | `05a9f4193a7c`  |
| 3169   | Layout 1             | `05a9f4193a7c`  |
| 3158   | Layout 1             | `05a9f4193a7c`  |
| 3151   | Layout 1             | `05a9f4193a7c`  |
| 3144   | Layout 1             | `05a9f4193a7c`  |
| 3133   | Layout 1             | `05a9f4193a7c`  |
| 3125   | Layout 1             | `05a9f4193a7c`  |
| 3118   | Layout 1             | `05a9f4193a7c`  |
| 3111   | Layout 1             | `05a9f4193a7c`  |
| 3103   | Layout 1             | `05a9f4193a7c`  |
| 3095   | Layout 1             | `05a9f4193a7c`  |
| 3086   | Layout 1             | `05a9f4193a7c`  |
| 3072   | Layout 1             | `05a9f4193a7c`  |
| 3062   | Layout 1             | `05a9f4193a7c`  |
| 3052   | Layout 1             | `05a9f4193a7c`  |
| 3045   | Layout 1             | `05a9f4193a7c`  |
| 3037   | Layout 1             | `05a9f4193a7c`  |
| 3030   | Layout 1             | `05a9f4193a7c`  |
| 3021   | Layout 1             | `05a9f4193a7c`  |
| 3012   | Layout 1             | `05a9f4193a7c`  |
| 3002   | Layout 1             | `05a9f4193a7c`  |
| 2995   | Layout 1             | `05a9f4193a7c`  |
| 2987   | Layout 1             | `05a9f4193a7c`  |
| 2978   | Layout 1             | `05a9f4193a7c`  |
| 2970   | Layout 1             | `05a9f4193a7c`  |
| 2959   | Layout 1             | `05a9f4193a7c`  |
| 2951   | Layout 1             | `05a9f4193a7c`  |
| 2942   | Layout 1             | `05a9f4193a7c`  |
| 2935   | Layout 1             | `05a9f4193a7c`  |
| 2932   | Layout 1             | `05a9f4193a7c`  |
| 2923   | Layout 1             | `05a9f4193a7c`  |
| 2919   | Layout 1             | `05a9f4193a7c`  |
| 2907   | Layout 1             | `05a9f4193a7c`  |
| 2900   | Layout 1             | `05a9f4193a7c`  |
| 2891   | Layout 1             | `05a9f4193a7c`  |
| 2882   | Layout 1             | `05a9f4193a7c`  |
| 2872   | Layout 1             | `05a9f4193a7c`  |
| 2863   | Layout 1             | `05a9f4193a7c`  |
| 2855   | Layout 1             | `05a9f4193a7c`  |
| 2849   | Layout 1             | `05a9f4193a7c`  |
| 2844   | Layout 1             | `05a9f4193a7c`  |
| 2834   | Layout 1             | `05a9f4193a7c`  |
| 2825   | Layout 1             | `05a9f4193a7c`  |
| 2819   | Layout 1             | `05a9f4193a7c`  |
| 2811   | Layout 1             | `05a9f4193a7c`  |
| 2803   | Layout 1             | `05a9f4193a7c`  |
| 2794   | Layout 1             | `05a9f4193a7c`  |
| 2783   | Layout 1             | `05a9f4193a7c`  |
| 2774   | Layout 1             | `05a9f4193a7c`  |
| 2765   | Layout 1             | `05a9f4193a7c`  |
| 2756   | Layout 1             | `05a9f4193a7c`  |
| 2750   | Layout 1             | `05a9f4193a7c`  |
| 2743   | Layout 1             | `05a9f4193a7c`  |
| 2736   | Layout 1             | `05a9f4193a7c`  |
| 2726   | Layout 1             | `05a9f4193a7c`  |
| 2717   | Layout 1             | `05a9f4193a7c`  |
| 2709   | Layout 1             | `05a9f4193a7c`  |
| 2703   | Layout 1             | `05a9f4193a7c`  |
| 2695   | Layout 1             | `05a9f4193a7c`  |
| 2684   | Layout 1             | `05a9f4193a7c`  |
| 2672   | Layout 1             | `05a9f4193a7c`  |
| 2665   | Layout 1             | `05a9f4193a7c`  |
| 2657   | Layout 1             | `05a9f4193a7c`  |
| 2649   | Layout 1             | `05a9f4193a7c`  |
| 2644   | Layout 1             | `05a9f4193a7c`  |
| 2637   | Layout 1             | `05a9f4193a7c`  |
| 2629   | Layout 1             | `05a9f4193a7c`  |
| 2619   | Layout 1             | `05a9f4193a7c`  |
| 2612   | Layout 1             | `05a9f4193a7c`  |
| 2606   | Layout 1             | `05a9f4193a7c`  |
| 2602   | Layout 1             | `05a9f4193a7c`  |
| 2601   | Layout 1             | `05a9f4193a7c`  |
| 2592   | Layout 1             | `05a9f4193a7c`  |
| 2583   | Layout 1             | `05a9f4193a7c`  |
| 2575   | Layout 1             | `05a9f4193a7c`  |
| 2567   | Layout 1             | `05a9f4193a7c`  |
| 2560   | Layout 1             | `05a9f4193a7c`  |
| 2553   | Layout 1             | `05a9f4193a7c`  |
| 2545   | Layout 1             | `05a9f4193a7c`  |
| 2538   | Layout 1             | `05a9f4193a7c`  |
| 2529   | Layout 1             | `05a9f4193a7c`  |
| 2519   | Layout 1             | `05a9f4193a7c`  |
| 2513   | Layout 1             | `05a9f4193a7c`  |
| 2510   | Layout 1             | `05a9f4193a7c`  |
| 2507   | Layout 1             | `05a9f4193a7c`  |
| 2503   | Layout 1             | `05a9f4193a7c`  |
| 2498   | Layout 1             | `05a9f4193a7c`  |
| 2492   | Layout 1             | `05a9f4193a7c`  |
| 2487   | Layout 1             | `05a9f4193a7c`  |
| 2480   | Layout 1             | `05a9f4193a7c`  |
| 2474   | Layout 1             | `05a9f4193a7c`  |
| 2468   | Layout 1             | `05a9f4193a7c`  |
| 2460   | Layout 1             | `05a9f4193a7c`  |
| 2453   | Layout 1             | `05a9f4193a7c`  |
| 2444   | Layout 1             | `05a9f4193a7c`  |
| 2438   | Layout 1             | `05a9f4193a7c`  |
| 2434   | Layout 1             | `05a9f4193a7c`  |
| 2429   | Layout 1             | `05a9f4193a7c`  |
| 2421   | Layout 1             | `05a9f4193a7c`  |
| 2414   | Layout 1             | `05a9f4193a7c`  |
| 2407   | Layout 1             | `05a9f4193a7c`  |
| 2401   | Layout 1             | `05a9f4193a7c`  |
| 2397   | Layout 1             | `05a9f4193a7c`  |
| 2393   | Layout 1             | `05a9f4193a7c`  |
| 2384   | Layout 1             | `05a9f4193a7c`  |
| 2378   | Layout 1             | `05a9f4193a7c`  |
| 2372   | Layout 1             | `05a9f4193a7c`  |
| 2358   | Layout 1             | `05a9f4193a7c`  |
| 2352   | Layout 1             | `05a9f4193a7c`  |
| 2347   | Layout 1             | `05a9f4193a7c`  |
| 2343   | Layout 1             | `05a9f4193a7c`  |
| 2335   | Layout 1             | `05a9f4193a7c`  |
| 2327   | Layout 1             | `05a9f4193a7c`  |
| 2324   | Layout 1             | `05a9f4193a7c`  |
| 2319   | Layout 1             | `05a9f4193a7c`  |
| 2313   | Layout 1             | `05a9f4193a7c`  |
| 2308   | Layout 1             | `05a9f4193a7c`  |
| 2302   | Layout 1             | `05a9f4193a7c`  |
| 2295   | Layout 1             | `05a9f4193a7c`  |
| 2290   | Layout 1             | `05a9f4193a7c`  |
| 2284   | Layout 1             | `05a9f4193a7c`  |
| 2276   | Layout 1             | `05a9f4193a7c`  |
| 2269   | Layout 1             | `05a9f4193a7c`  |
| 2259   | Layout 1             | `05a9f4193a7c`  |
| 2250   | Layout 1             | `05a9f4193a7c`  |
| 2243   | Layout 1             | `05a9f4193a7c`  |
| 2235   | Layout 1             | `05a9f4193a7c`  |
| 2229   | Layout 1             | `05a9f4193a7c`  |
| 2224   | Layout 1             | `05a9f4193a7c`  |
| 2218   | Layout 1             | `05a9f4193a7c`  |
| 2215   | Layout 1             | `05a9f4193a7c`  |
| 2207   | Layout 1             | `05a9f4193a7c`  |
| 2203   | Layout 1             | `05a9f4193a7c`  |
| 2196   | Layout 1             | `05a9f4193a7c`  |
| 2192   | Layout 1             | `05a9f4193a7c`  |
| 2189   | Layout 1             | `05a9f4193a7c`  |
| 2183   | Layout 1             | `05a9f4193a7c`  |
| 2179   | Layout 1             | `05a9f4193a7c`  |
| 2171   | Layout 1             | `05a9f4193a7c`  |
| 2163   | Layout 1             | `05a9f4193a7c`  |
| 2156   | Layout 1             | `05a9f4193a7c`  |
| 2151   | Layout 1             | `05a9f4193a7c`  |
| 2147   | Layout 1             | `05a9f4193a7c`  |
| 2142   | Layout 1             | `05a9f4193a7c`  |
| 2138   | Layout 1             | `05a9f4193a7c`  |
| 2134   | Layout 1             | `05a9f4193a7c`  |
| 2130   | Layout 1             | `05a9f4193a7c`  |
| 2122   | Layout 1             | `05a9f4193a7c`  |
| 2107   | Layout 1             | `05a9f4193a7c`  |
| 2098   | Layout 1             | `05a9f4193a7c`  |
| 2089   | Layout 1             | `05a9f4193a7c`  |
| 2081   | Layout 1             | `05a9f4193a7c`  |
| 2073   | Layout 1             | `05a9f4193a7c`  |
| 2067   | Layout 1             | `05a9f4193a7c`  |
| 2063   | Layout 1             | `05a9f4193a7c`  |
| 2059   | Layout 1             | `05a9f4193a7c`  |
| 2052   | Layout 1             | `05a9f4193a7c`  |
| 2044   | Layout 1             | `05a9f4193a7c`  |
| 2039   | Layout 1             | `05a9f4193a7c`  |
| 2032   | Layout 1             | `05a9f4193a7c`  |
| 2025   | Layout 1             | `05a9f4193a7c`  |
| 2011   | Layout 1             | `05a9f4193a7c`  |
| 2005   | Layout 1             | `05a9f4193a7c`  |
| 2000   | Layout 1             | `05a9f4193a7c`  |
| 1996   | Layout 1             | `05a9f4193a7c`  |
| 1991   | Layout 1             | `05a9f4193a7c`  |
| 1985   | Layout 1             | `05a9f4193a7c`  |
| 1980   | Layout 1             | `05a9f4193a7c`  |
| 1969   | Layout 1             | `05a9f4193a7c`  |
| 1964   | Layout 1             | `05a9f4193a7c`  |
| 1958   | Layout 1             | `05a9f4193a7c`  |
| 1950   | Layout 1             | `05a9f4193a7c`  |
| 1945   | Layout 1             | `05a9f4193a7c`  |
| 1937   | Layout 1             | `05a9f4193a7c`  |
| 1933   | Layout 1             | `05a9f4193a7c`  |
| 1927   | Layout 1             | `05a9f4193a7c`  |
| 1921   | Layout 1             | `05a9f4193a7c`  |
| 1914   | Layout 1             | `05a9f4193a7c`  |
| 1908   | Layout 1             | `05a9f4193a7c`  |
| 1897   | Layout 1             | `05a9f4193a7c`  |
| 1892   | Layout 1             | `05a9f4193a7c`  |
| 1886   | Layout 1             | `05a9f4193a7c`  |
| 1881   | Layout 1             | `05a9f4193a7c`  |
| 1871   | Layout 1             | `05a9f4193a7c`  |
| 1866   | Layout 1             | `05a9f4193a7c`  |
| 1862   | Layout 1             | `05a9f4193a7c`  |
| 1854   | Layout 1             | `05a9f4193a7c`  |
| 1846   | Layout 1             | `05a9f4193a7c`  |
| 1838   | Layout 1             | `05a9f4193a7c`  |
| 1832   | Layout 1             | `05a9f4193a7c`  |
| 1826   | Layout 1             | `05a9f4193a7c`  |
| 1822   | Layout 1             | `05a9f4193a7c`  |
| 1818   | Layout 1             | `05a9f4193a7c`  |
| 1804   | Layout 1             | `05a9f4193a7c`  |
| 1794   | Layout 1             | `05a9f4193a7c`  |
| 1790   | Layout 1             | `05a9f4193a7c`  |
| 1784   | Layout 1             | `05a9f4193a7c`  |
| 1774   | Layout 1             | `05a9f4193a7c`  |
| 1771   | Layout 1             | `05a9f4193a7c`  |
| 1762   | Layout 1             | `05a9f4193a7c`  |
| 1759   | Layout 1             | `05a9f4193a7c`  |
| 1754   | Layout 1             | `05a9f4193a7c`  |
| 1749   | Layout 1             | `05a9f4193a7c`  |
| 1743   | Layout 1             | `05a9f4193a7c`  |
| 1737   | Layout 1             | `05a9f4193a7c`  |
| 1731   | Layout 1             | `05a9f4193a7c`  |
| 1725   | Layout 1             | `05a9f4193a7c`  |
| 1717   | Layout 1             | `05a9f4193a7c`  |
| 1710   | Layout 1             | `05a9f4193a7c`  |
| 1704   | Layout 1             | `05a9f4193a7c`  |
| 1698   | Layout 1             | `05a9f4193a7c`  |
| 1690   | Layout 1             | `05a9f4193a7c`  |
| 1685   | Layout 1             | `05a9f4193a7c`  |
| 1680   | Layout 1             | `05a9f4193a7c`  |
| 1674   | Layout 1             | `05a9f4193a7c`  |
| 1668   | Layout 1             | `05a9f4193a7c`  |
| 1659   | Layout 1             | `05a9f4193a7c`  |
| 1649   | Layout 1             | `05a9f4193a7c`  |
| 1642   | Layout 1             | `05a9f4193a7c`  |
| 1636   | Layout 1             | `05a9f4193a7c`  |
| 1628   | Layout 1             | `05a9f4193a7c`  |
| 1622   | Layout 1             | `05a9f4193a7c`  |
| 1614   | Layout 1             | `05a9f4193a7c`  |
| 1608   | Layout 1             | `05a9f4193a7c`  |
| 1602   | Layout 1             | `05a9f4193a7c`  |
| 1598   | Layout 1             | `05a9f4193a7c`  |
| 1594   | Layout 1             | `05a9f4193a7c`  |
| 1590   | Layout 1             | `05a9f4193a7c`  |
| 1587   | Layout 1             | `05a9f4193a7c`  |
| 1584   | Layout 1             | `05a9f4193a7c`  |
| 1579   | Layout 1             | `05a9f4193a7c`  |
| 1572   | Layout 1             | `05a9f4193a7c`  |
| 1565   | Layout 1             | `05a9f4193a7c`  |
| 1559   | Layout 1             | `05a9f4193a7c`  |
| 1554   | Layout 1             | `05a9f4193a7c`  |
| 1547   | Layout 1             | `05a9f4193a7c`  |
| 1537   | Layout 1             | `05a9f4193a7c`  |
| 1529   | Layout 1             | `05a9f4193a7c`  |
| 1524   | Layout 1             | `05a9f4193a7c`  |
| 1519   | Layout 1             | `05a9f4193a7c`  |
| 1509   | Layout 1             | `05a9f4193a7c`  |
| 1506   | Layout 1             | `05a9f4193a7c`  |
| 1504   | Layout 1             | `05a9f4193a7c`  |
| 1500   | Layout 1             | `05a9f4193a7c`  |
| 1493   | Layout 1             | `05a9f4193a7c`  |
| 1489   | Layout 1             | `05a9f4193a7c`  |
| 1485   | Layout 1             | `05a9f4193a7c`  |
| 1481   | Layout 1             | `05a9f4193a7c`  |
| 1474   | Layout 1             | `05a9f4193a7c`  |
| 1466   | Layout 1             | `05a9f4193a7c`  |
| 1462   | Layout 1             | `05a9f4193a7c`  |
| 1459   | Layout 1             | `05a9f4193a7c`  |
| 1453   | Layout 1             | `05a9f4193a7c`  |
| 1450   | Layout 1             | `05a9f4193a7c`  |
| 1445   | Layout 1             | `05a9f4193a7c`  |
| 1439   | Layout 1             | `05a9f4193a7c`  |
| 1433   | Layout 1             | `05a9f4193a7c`  |
| 1430   | Layout 1             | `05a9f4193a7c`  |
| 1426   | Layout 1             | `05a9f4193a7c`  |
| 1421   | Layout 1             | `05a9f4193a7c`  |
| 1417   | Layout 1             | `05a9f4193a7c`  |
| 1416   | Layout 1             | `05a9f4193a7c`  |
| 1409   | Layout 1             | `05a9f4193a7c`  |
| 1405   | Layout 1             | `05a9f4193a7c`  |
| 1401   | Layout 1             | `05a9f4193a7c`  |
| 1396   | Layout 1             | `05a9f4193a7c`  |
| 1391   | Layout 1             | `05a9f4193a7c`  |
| 1390   | Layout 1             | `05a9f4193a7c`  |
| 1386   | Layout 1             | `05a9f4193a7c`  |
| 1381   | Layout 1             | `05a9f4193a7c`  |
| 1379   | Layout 1             | `05a9f4193a7c`  |
| 1372   | Layout 1             | `05a9f4193a7c`  |
| 1366   | Layout 1             | `05a9f4193a7c`  |
| 1364   | Layout 1             | `05a9f4193a7c`  |
| 1363   | Layout 1             | `05a9f4193a7c`  |
| 1360   | Layout 1             | `05a9f4193a7c`  |
| 1358   | Layout 1             | `05a9f4193a7c`  |
| 1355   | Layout 1             | `05a9f4193a7c`  |
| 1351   | Layout 1             | `05a9f4193a7c`  |
| 1348   | Layout 1             | `05a9f4193a7c`  |
| 1346   | Layout 1             | `05a9f4193a7c`  |
| 1341   | No documented layout | `05a9f4193a7c`  |
| 1340   | No documented layout | `05a9f4193a7c`  |
| 1338   | No documented layout | `05a9f4193a7c`  |
| 1335   | No documented layout | `05a9f4193a7c`  |
| 1333   | No documented layout | `05a9f4193a7c`  |
| 1329   | No documented layout | `05a9f4193a7c`  |
| 1327   | No documented layout | `05a9f4193a7c`  |
| 1324   | No documented layout | `05a9f4193a7c`  |
| 1321   | No documented layout | `05a9f4193a7c`  |
| 1319   | No documented layout | `05a9f4193a7c`  |
| 1318   | No documented layout | `05a9f4193a7c`  |
| 1316   | No documented layout | `05a9f4193a7c`  |
| 1313   | No documented layout | `05a9f4193a7c`  |
| 1311   | No documented layout | `05a9f4193a7c`  |
| 1309   | No documented layout | `05a9f4193a7c`  |
| 1304   | No documented layout | `05a9f4193a7c`  |
| 1292   | No documented layout | `05a9f4193a7c`  |
| 1286   | No documented layout | `05a9f4193a7c`  |
| 1280   | No documented layout | `05a9f4193a7c`  |
| 1276   | No documented layout | `05a9f4193a7c`  |
| 1267   | No file              | `05a9f4193a7c`  |
| 1261   | No file              | `05a9f4193a7c`  |
| 1256   | No file              | `05a9f4193a7c`  |
| 1250   | No file              | `05a9f4193a7c`  |
| 1246   | No file              | `05a9f4193a7c`  |
| 1239   | No file              | `05a9f4193a7c`  |
| 1230   | No file              | `05a9f4193a7c`  |
| 1226   | No file              | `05a9f4193a7c`  |
| 1220   | No file              | `05a9f4193a7c`  |
| 1217   | No file              | `05a9f4193a7c`  |
| 1211   | No file              | `05a9f4193a7c`  |
| 1210   | No file              | `05a9f4193a7c`  |
| 1208   | No file              | `05a9f4193a7c`  |
| 1203   | No file              | `05a9f4193a7c`  |
| 1197   | No file              | `05a9f4193a7c`  |
| 1194   | No file              | `05a9f4193a7c`  |
| 1192   | No file              | `05a9f4193a7c`  |
| 1187   | No file              | `05a9f4193a7c`  |
| 1183   | No file              | `05a9f4193a7c`  |
| 1177   | No file              | `05a9f4193a7c`  |
| 1173   | No file              | `05a9f4193a7c`  |
| 1167   | No file              | `05a9f4193a7c`  |
| 1164   | No file              | `05a9f4193a7c`  |
| 1156   | No file              | `05a9f4193a7c`  |
| 1149   | No file              | `05a9f4193a7c`  |
| 1144   | No file              | `05a9f4193a7c`  |
| 1137   | No file              | `05a9f4193a7c`  |
| 1132   | No file              | `05a9f4193a7c`  |
| 1127   | No file              | `05a9f4193a7c`  |
| 1122   | No file              | `05a9f4193a7c`  |
| 1118   | No file              | `05a9f4193a7c`  |
| 1114   | No file              | `05a9f4193a7c`  |
| 1109   | No file              | `05a9f4193a7c`  |
| 1102   | No file              | `05a9f4193a7c`  |
| 1096   | No file              | `05a9f4193a7c`  |
| 1088   | No file              | `05a9f4193a7c`  |
| 1081   | No file              | `05a9f4193a7c`  |
| 1076   | No file              | `05a9f4193a7c`  |
| 1069   | No file              | `05a9f4193a7c`  |
| 1064   | No file              | `05a9f4193a7c`  |
| 1058   | No file              | `05a9f4193a7c`  |
| 1051   | No file              | `05a9f4193a7c`  |
| 1044   | No file              | `05a9f4193a7c`  |
| 1036   | No file              | `05a9f4193a7c`  |
| 1026   | No file              | `05a9f4193a7c`  |
| 1016   | No file              | `05a9f4193a7c`  |
| 1009   | No file              | `05a9f4193a7c`  |
| 1005   | No file              | `05a9f4193a7c`  |
| 1000   | No file              | `05a9f4193a7c`  |
| 998    | No file              | `05a9f4193a7c`  |
| 990    | No file              | `05a9f4193a7c`  |
| 979    | No file              | `05a9f4193a7c`  |
| 972    | No file              | `05a9f4193a7c`  |
| 963    | No file              | `05a9f4193a7c`  |
| 955    | No file              | `05a9f4193a7c`  |
| 946    | No file              | `05a9f4193a7c`  |
| 938    | No file              | `05a9f4193a7c`  |
| 927    | No file              | `05a9f4193a7c`  |
| 911    | No file              | `05a9f4193a7c`  |
| 904    | No file              | `05a9f4193a7c`  |
| 899    | No file              | `05a9f4193a7c`  |
| 894    | No file              | `05a9f4193a7c`  |
| 885    | No file              | `05a9f4193a7c`  |
| 879    | No file              | `05a9f4193a7c`  |
| 872    | No file              | `05a9f4193a7c`  |
| 864    | No file              | `05a9f4193a7c`  |
| 855    | No file              | `05a9f4193a7c`  |
| 853    | No file              | `05a9f4193a7c`  |
| 845    | No file              | `05a9f4193a7c`  |
| 837    | No file              | `05a9f4193a7c`  |
| 829    | No file              | `05a9f4193a7c`  |
| 822    | No file              | `05a9f4193a7c`  |
| 814    | No file              | `05a9f4193a7c`  |
| 805    | No file              | `05a9f4193a7c`  |
| 794    | No file              | `05a9f4193a7c`  |
| 787    | No file              | `05a9f4193a7c`  |
| 780    | No file              | `05a9f4193a7c`  |
| 771    | No file              | `05a9f4193a7c`  |
| 760    | No file              | `05a9f4193a7c`  |
| 748    | No file              | `05a9f4193a7c`  |
| 741    | No file              | `05a9f4193a7c`  |
| 736    | No file              | `05a9f4193a7c`  |
| 731    | No file              | `05a9f4193a7c`  |
| 723    | No file              | `05a9f4193a7c`  |
| 711    | No file              | `05a9f4193a7c`  |
| 707    | No file              | `05a9f4193a7c`  |
| 697    | No file              | `05a9f4193a7c`  |
| 689    | No file              | `05a9f4193a7c`  |
| 683    | No file              | `05a9f4193a7c`  |
| 678    | No file              | `05a9f4193a7c`  |
| 670    | No file              | `05a9f4193a7c`  |
| 661    | No file              | `05a9f4193a7c`  |
| 656    | No file              | `05a9f4193a7c`  |
| 652    | No file              | `05a9f4193a7c`  |
| 643    | No file              | `05a9f4193a7c`  |
| 637    | No file              | `05a9f4193a7c`  |
| 630    | No file              | `05a9f4193a7c`  |
| 627    | No file              | `05a9f4193a7c`  |
| 621    | No file              | `05a9f4193a7c`  |
| 617    | No file              | `05a9f4193a7c`  |
| 615    | No file              | `05a9f4193a7c`  |
| 606    | No file              | `05a9f4193a7c`  |
| 599    | No file              | `05a9f4193a7c`  |
| 592    | No file              | `05a9f4193a7c`  |
| 586    | No file              | `05a9f4193a7c`  |
| 577    | No file              | `05a9f4193a7c`  |
| 569    | No file              | `05a9f4193a7c`  |
| 561    | No file              | `05a9f4193a7c`  |
| 554    | No file              | `05a9f4193a7c`  |
| 542    | No file              | `05a9f4193a7c`  |
| 532    | No file              | `05a9f4193a7c`  |
| 531    | No file              | `05a9f4193a7c`  |
| 526    | No file              | `05a9f4193a7c`  |
| 521    | No file              | `05a9f4193a7c`  |
| 517    | No file              | `05a9f4193a7c`  |
| 510    | No file              | `05a9f4193a7c`  |
| 508    | No file              | `05a9f4193a7c`  |
| 504    | No file              | `05a9f4193a7c`  |
| 497    | No file              | `05a9f4193a7c`  |
| 491    | No file              | `05a9f4193a7c`  |
| 485    | No file              | `05a9f4193a7c`  |
| 478    | No file              | `05a9f4193a7c`  |
| 472    | No file              | `05a9f4193a7c`  |
| 466    | No file              | `05a9f4193a7c`  |
| 457    | No file              | `05a9f4193a7c`  |
| 452    | No file              | `05a9f4193a7c`  |
| 449    | No file              | `05a9f4193a7c`  |
| 435    | No file              | `05a9f4193a7c`  |

<!-- versions:end -->

## Companion Files

| File                                | Required | Role                                                     |
| ----------------------------------- | -------- | -------------------------------------------------------- |
| `displayexchangeitemnpcoffset.dbss` | Optional | `dialog_key -> (data_offset, data_size)` index; the rows carry their own counts and can be walked without it |
| `characterstaticoffset.dbss`        | Optional | Every `characterstatic.dbss` key, so an NPC key without a row shows as plain text instead of a link |
| [`itemexchangebynpc.dbss`](itemexchangebynpc_dbss.md) | Optional | The need and result item and count of each listed key |
| `languagedata_en.loc`               | Optional | NPC name (type `6`) and the name the NPC shows in the dialog (type `38`, keyed `npc_character_key`, `dialog_index`) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the NPC key to a u32. `dialog_index` is a u32 before the
list and in the offset file, and a u16 after the list.

### File Layout

| Offset  | Type       | Field | Notes                                        |
| ------- | ---------- | ----- | -------------------------------------------- |
| `+0x00` | u32        | count | Number of rows; `124` on client 3474         |
| `+0x04` | Row[count] | rows  | Back to back to the end of the file; see Row |

### Row (variable: 22 bytes + exchange keys)

| Offset                    | Type                     | Field                 | Notes                                                        |
| ------------------------- | ------------------------ | --------------------- | ------------------------------------------------------------ |
| `+0x00`                   | u32                      | npc_character_key     | NPC, a `characterstatic.dbss` key                            |
| `+0x04`                   | u32                      | dialog_index          | The NPC's dialog; with `npc_character_key` the `detail_dialog.dbss` key `dialog_index << 16 \| npc_character_key`, unique per row |
| `+0x08`                   | u64                      | item_exchange_count   | Number of `item_exchange_keys`; `1` to `22`, never `0` (client 3474) |
| `+0x10`                   | u16[item_exchange_count] | item_exchange_keys    | `itemexchangebynpc.dbss` keys in window order, not sorted    |
| `item_exchange_keys+0x00` | u32                      | npc_character_key_dup | Equal to `npc_character_key` in every row                    |
| `item_exchange_keys+0x04` | u16                      | dialog_index_dup      | Equal to `dialog_index` in every row                         |

The rows are not sorted by key.

### `displayexchangeitemnpcoffset.dbss`

| Offset  | Type              | Field | Notes                                           |
| ------- | ----------------- | ----- | ----------------------------------------------- |
| `+0x00` | u32               | count | Equals the `displayexchangeitemnpc.dbss` count  |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer; see Offset Row            |

### Offset Row (16 bytes)

| Offset  | Type | Field       | Notes                                                      |
| ------- | ---- | ----------- | ---------------------------------------------------------- |
| `+0x00` | u32  | npc_character_key | `npc_character_key` of the row |
| `+0x04` | u32 | dialog_index | `dialog_index` of the row |
| `+0x08` | u32  | data_offset | Row start + 8, at `item_exchange_count` |
| `+0x0C` | u32  | data_size   | Row size - 8: `14 + 2 * item_exchange_count` |

Read by `bare_dialog_offset_rows()` in `_common/quest/dialog_key.py`. The index
rows are not in file order; on clients 1784 and 3474 every index row points
at the row with its key.

## Layout 1

The NPC key and the dialog index are u16, packed into one u32 in the offset
file.

### Row (variable: 16 bytes + exchange keys)

| Offset                    | Type                     | Field                 | Notes                                                        |
| ------------------------- | ------------------------ | --------------------- | ------------------------------------------------------------ |
| `+0x00`                   | u16                      | npc_character_key | |
| `+0x02`                   | u16                      | dialog_index | |
| `+0x04`                   | u64                      | item_exchange_count | |
| `+0x0C`                   | u16[item_exchange_count] | item_exchange_keys | |
| `item_exchange_keys+0x00` | u16                      | npc_character_key_dup | |
| `item_exchange_keys+0x02` | u16                      | dialog_index_dup | |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                      |
| ------- | ---- | ----------- | ---------------------------------------------------------- |
| `+0x00` | u32  | dialog_key | |
| `+0x04` | u32  | data_offset | |
| `+0x08` | u32  | data_size | |

## Field Names

The row is the 2016 `gc::DisplayExchangeItemNpcStaticStatus`:
`_itemExchangeByNpcList` (a `pa_vector` of u16 `gc::KeyType`),
`_npcCharacterKey` (u16) and `_dialogIndex` (a u32 in memory, two bytes in
the file). The file writes the key pair before the list as the index key and
again after it. The 2016 `ge::wrapper::DisplayExchangeItemNpcStaticStatusWrapper`
holds a `gc::ItemExchangeByNpcStaticStatus` per list entry, whose
`_itemExchangeByNpcKey` is the u16 key of `itemexchangebynpc.dbss`.

The values match the `DisplayExchangeItemNpc` sheet of the version 1784
server datasheets by `NPC` and `DialogIndex`:

| Field              | Column            | Same value (client 1784) | Same value (client 3474) |
| ------------------ | ----------------- | ------------------------ | ------------------------ |
| npc_character_key  | `NPC`             | 124 of 124 rows          | 124 of 124 rows          |
| dialog_index       | `DialogIndex`     | 124 of 124               | 124 of 124               |
| item_exchange_keys | `SetItemExchange` | 124 of 124               | 114 of 124               |

The 10 rows that differ on client 3474 drop keys from the sheet's list and
add none: `1` (Freharau `41081`), `3` (Andria `43002`, Mansha `50459`,
Thyshelle Arms `44106`), `56` (Gula `44307`) and `238`, `239` (Duncan
`40744`, dialogs `1` to `5`).

## Notes

- The exchange window Lua (`panel_dialog_exchange_item.luac`) reads the row
  of the open dialog through `getCurrentDisplayExchangeWrapper()`, walks
  `getItemExchangeByNpcListSize()` entries and skips an entry whose
  `getItemExchangeByNpcStaticStatusWrapperAtIndex()` is `nil`. Each shown
  entry gives the need item and `getNeedItemCount_s64()`, the result item
  and `getToItemCount_s64()`.
- On client 3474, 124 rows list 478 keys, 216 of them distinct, from `2` to
  `261`, for 81 NPCs. 80 rows are dialog `1`; Villa Keeper `45351` and Villa
  Butler `45345` have dialogs `1` to `17`, Duncan `40744` and EUROPA Event NPC
  `35633` dialogs `1` to `5` or `7`. Villager `637` dialog `750` (dialog name
  Combatant) is the one dialog index above `17`.
- 12 of the 216 keys have no `itemexchangebynpc.dbss` row on client 3474
  (`2`, `5`, `12`, `24`, `28`, `55`, `166`, `167`, `169`, `170`, `171`,
  `172`); on client 1784 4 of 221 have none (`1`, `2`, `5`, `12`). On client
  3474 every key of five rows has no row: Taphtar `45121` (`55`), Freharau
  `41081` (`2`), Crucio Domongatt `41014` dialog `1` and Dominic Erne
  `42109` dialogs `1` and `2` (`5`, `12`).
- None of the four NPCs of those rows has an exchange button in its main
  dialog (dialog `1`) on client 3474, checked in game: Freharau shows Shop
  and Conversation, Crucio Domongatt Conversation and Lord Information,
  Dominic Erne Conversation and Give Gift, and Taphtar Quest, Trade and
  Conversation. A row whose keys all lack an `itemexchangebynpc.dbss` row
  adds no exchange button. Dominic Erne's dialog `2` (`detail_dialog.dbss`
  key `173181`, option "[Return] Dominic Erne's Carnage Axe") was not seen.
- Taphtar's dialog `1` (`detail_dialog.dbss` key `110657`) also has the
  button type `ExceptExchange` and four `[EXC]` options (Shakatu's Rarity
  Box, Memory Fragment x20, Advice of Valks (+50), Shakatu's Luxury Box).
  They are `detail_dialog.dbss` options, separate from the key `55` this
  table lists for him, and did not show on his main dialog.
- On client 3474, 121 of the 124 rows have a `detail_dialog.dbss` record
  for their dialog key; Anahi `45147`, Hetario `59227` and Pacuna `59228`
  (dialog `1`) have none.
