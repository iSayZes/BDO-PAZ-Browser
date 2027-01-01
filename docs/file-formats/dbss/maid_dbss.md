# `maid.dbss` Format

## Purpose

The maids and butlers a player can own: per character key the warehouse
and marketplace duties, the cooldown, the PC room flag, the head maid flags
and the list icons. Companion `maidoffset.dbss` lists where every row
sits. [`pcroommaid.bss`](../bss/pcroommaid_bss.md) lists the keys whose
`pc_room_type` is set.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes | Records                    | Row bytes                |
| ------ | -------------- | ----------------- | ----- | -------------------------- | ------------------------ |
| 5      | 3561 and later | `maid.dbss`       | 2,674 | 27 Record, 27 Row, 15 Form | 40 to 146, 99 on average |
| 5      | 3561 and later | `maidoffset.dbss` | 328   | 27 Offset Row              | 12                       |
| 4      | 1636 to 3537   | `maid.dbss`       | 2,566 | 27 Row, 27 Record, 15 Form | 34 to 140, 93 on average |
| 4      | 1636 to 3537   | `maidoffset.dbss` | 274   | 27 Offset Row              | 10                       |
| 3      | 1594 to 1628   | `maid.dbss`       | 1,835 | 11 Form, 19 Row, 19 Record | 33 to 139, 94 on average |
| 3      | 1594 to 1628   | `maidoffset.dbss` | 194   | 19 Offset Row              | 10                       |
| 2      | 1346 to 1590   | `maid.dbss`       | 1,536 | 9 Form, 17 Row, 17 Record  | 32 to 138, 88 on average |
| 2      | 1346 to 1590   | `maidoffset.dbss` | 174   | 17 Offset Row              | 10                       |
| 1      | 1267 to 1341   | `maid.dbss`       | 1,502 | 9 Form, 17 Row             | 32 to 138, 88 on average |
| 1      | 1267 to 1341   | `maidoffset.dbss` | 174   | 17 Offset Row              | 10                       |

| Layout | File              | Known            | Unknown    |
| ------ | ----------------- | ---------------- | ---------- |
| 5      | `maid.dbss`       | 2,674 B (100.0%) | 0 B (0.0%) |
| 5      | `maidoffset.dbss` | 328 B (100.0%)   | 0 B (0.0%) |
| 4      | `maid.dbss`       | 2,566 B (100.0%) | 0 B (0.0%) |
| 4      | `maidoffset.dbss` | 274 B (100.0%)   | 0 B (0.0%) |
| 3      | `maid.dbss`       | 1,835 B (100.0%) | 0 B (0.0%) |
| 3      | `maidoffset.dbss` | 194 B (100.0%)   | 0 B (0.0%) |
| 2      | `maid.dbss`       | 1,536 B (100.0%) | 0 B (0.0%) |
| 2      | `maidoffset.dbss` | 174 B (100.0%)   | 0 B (0.0%) |
| 1      | `maid.dbss`       | 1,502 B (100.0%) | 0 B (0.0%) |
| 1      | `maidoffset.dbss` | 174 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 5 | `ecabc7953bff`  |
| 3561   | Layout 5 | `ecabc7953bff`  |
| 3537   | Layout 4 | `ecabc7953bff`  |
| 3483   | Layout 4 | `ecabc7953bff`  |
| 3482   | Layout 4 | `ecabc7953bff`  |
| 3474   | Layout 4 | `ecabc7953bff`  |
| 3473   | Layout 4 | `ecabc7953bff`  |
| 3464   | Layout 4 | `ecabc7953bff`  |
| 3458   | Layout 4 | `ecabc7953bff`  |
| 3454   | Layout 4 | `ecabc7953bff`  |
| 3444   | Layout 4 | `ecabc7953bff`  |
| 3435   | Layout 4 | `ecabc7953bff`  |
| 3426   | Layout 4 | `ecabc7953bff`  |
| 3418   | Layout 4 | `ecabc7953bff`  |
| 3412   | Layout 4 | `ecabc7953bff`  |
| 3402   | Layout 4 | `ecabc7953bff`  |
| 3396   | Layout 4 | `ecabc7953bff`  |
| 3387   | Layout 4 | `ecabc7953bff`  |
| 3381   | Layout 4 | `ecabc7953bff`  |
| 3373   | Layout 4 | `ecabc7953bff`  |
| 3364   | Layout 4 | `ecabc7953bff`  |
| 3356   | Layout 4 | `ecabc7953bff`  |
| 3349   | Layout 4 | `ecabc7953bff`  |
| 3342   | Layout 4 | `ecabc7953bff`  |
| 3335   | Layout 4 | `ecabc7953bff`  |
| 3326   | Layout 4 | `ecabc7953bff`  |
| 3321   | Layout 4 | `ecabc7953bff`  |
| 3314   | Layout 4 | `ecabc7953bff`  |
| 3303   | Layout 4 | `ecabc7953bff`  |
| 3302   | Layout 4 | `ecabc7953bff`  |
| 3293   | Layout 4 | `ecabc7953bff`  |
| 3283   | Layout 4 | `ecabc7953bff`  |
| 3275   | Layout 4 | `ecabc7953bff`  |
| 3267   | Layout 4 | `ecabc7953bff`  |
| 3258   | Layout 4 | `ecabc7953bff`  |
| 3251   | Layout 4 | `ecabc7953bff`  |
| 3242   | Layout 4 | `ecabc7953bff`  |
| 3235   | Layout 4 | `ecabc7953bff`  |
| 3229   | Layout 4 | `ecabc7953bff`  |
| 3212   | Layout 4 | `ecabc7953bff`  |
| 3203   | Layout 4 | `ecabc7953bff`  |
| 3193   | Layout 4 | `ecabc7953bff`  |
| 3186   | Layout 4 | `ecabc7953bff`  |
| 3177   | Layout 4 | `ecabc7953bff`  |
| 3169   | Layout 4 | `ecabc7953bff`  |
| 3158   | Layout 4 | `ecabc7953bff`  |
| 3151   | Layout 4 | `ecabc7953bff`  |
| 3144   | Layout 4 | `ecabc7953bff`  |
| 3133   | Layout 4 | `ecabc7953bff`  |
| 3125   | Layout 4 | `ecabc7953bff`  |
| 3118   | Layout 4 | `ecabc7953bff`  |
| 3111   | Layout 4 | `ecabc7953bff`  |
| 3103   | Layout 4 | `ecabc7953bff`  |
| 3095   | Layout 4 | `ecabc7953bff`  |
| 3086   | Layout 4 | `ecabc7953bff`  |
| 3072   | Layout 4 | `ecabc7953bff`  |
| 3062   | Layout 4 | `ecabc7953bff`  |
| 3052   | Layout 4 | `ecabc7953bff`  |
| 3045   | Layout 4 | `ecabc7953bff`  |
| 3037   | Layout 4 | `ecabc7953bff`  |
| 3030   | Layout 4 | `ecabc7953bff`  |
| 3021   | Layout 4 | `ecabc7953bff`  |
| 3012   | Layout 4 | `ecabc7953bff`  |
| 3002   | Layout 4 | `ecabc7953bff`  |
| 2995   | Layout 4 | `ecabc7953bff`  |
| 2987   | Layout 4 | `ecabc7953bff`  |
| 2978   | Layout 4 | `ecabc7953bff`  |
| 2970   | Layout 4 | `ecabc7953bff`  |
| 2959   | Layout 4 | `ecabc7953bff`  |
| 2951   | Layout 4 | `ecabc7953bff`  |
| 2942   | Layout 4 | `ecabc7953bff`  |
| 2935   | Layout 4 | `ecabc7953bff`  |
| 2932   | Layout 4 | `ecabc7953bff`  |
| 2923   | Layout 4 | `ecabc7953bff`  |
| 2919   | Layout 4 | `ecabc7953bff`  |
| 2907   | Layout 4 | `ecabc7953bff`  |
| 2900   | Layout 4 | `ecabc7953bff`  |
| 2891   | Layout 4 | `ecabc7953bff`  |
| 2882   | Layout 4 | `ecabc7953bff`  |
| 2872   | Layout 4 | `ecabc7953bff`  |
| 2863   | Layout 4 | `ecabc7953bff`  |
| 2855   | Layout 4 | `ecabc7953bff`  |
| 2849   | Layout 4 | `ecabc7953bff`  |
| 2844   | Layout 4 | `ecabc7953bff`  |
| 2834   | Layout 4 | `ecabc7953bff`  |
| 2825   | Layout 4 | `ecabc7953bff`  |
| 2819   | Layout 4 | `ecabc7953bff`  |
| 2811   | Layout 4 | `ecabc7953bff`  |
| 2803   | Layout 4 | `ecabc7953bff`  |
| 2794   | Layout 4 | `ecabc7953bff`  |
| 2783   | Layout 4 | `ecabc7953bff`  |
| 2774   | Layout 4 | `ecabc7953bff`  |
| 2765   | Layout 4 | `ecabc7953bff`  |
| 2756   | Layout 4 | `ecabc7953bff`  |
| 2750   | Layout 4 | `ecabc7953bff`  |
| 2743   | Layout 4 | `ecabc7953bff`  |
| 2736   | Layout 4 | `ecabc7953bff`  |
| 2726   | Layout 4 | `ecabc7953bff`  |
| 2717   | Layout 4 | `ecabc7953bff`  |
| 2709   | Layout 4 | `ecabc7953bff`  |
| 2703   | Layout 4 | `ecabc7953bff`  |
| 2695   | Layout 4 | `ecabc7953bff`  |
| 2684   | Layout 4 | `ecabc7953bff`  |
| 2672   | Layout 4 | `ecabc7953bff`  |
| 2665   | Layout 4 | `ecabc7953bff`  |
| 2657   | Layout 4 | `ecabc7953bff`  |
| 2649   | Layout 4 | `ecabc7953bff`  |
| 2644   | Layout 4 | `ecabc7953bff`  |
| 2637   | Layout 4 | `ecabc7953bff`  |
| 2629   | Layout 4 | `ecabc7953bff`  |
| 2619   | Layout 4 | `ecabc7953bff`  |
| 2612   | Layout 4 | `ecabc7953bff`  |
| 2606   | Layout 4 | `ecabc7953bff`  |
| 2602   | Layout 4 | `ecabc7953bff`  |
| 2601   | Layout 4 | `ecabc7953bff`  |
| 2592   | Layout 4 | `ecabc7953bff`  |
| 2583   | Layout 4 | `ecabc7953bff`  |
| 2575   | Layout 4 | `ecabc7953bff`  |
| 2567   | Layout 4 | `ecabc7953bff`  |
| 2560   | Layout 4 | `ecabc7953bff`  |
| 2553   | Layout 4 | `ecabc7953bff`  |
| 2545   | Layout 4 | `ecabc7953bff`  |
| 2538   | Layout 4 | `ecabc7953bff`  |
| 2529   | Layout 4 | `ecabc7953bff`  |
| 2519   | Layout 4 | `ecabc7953bff`  |
| 2513   | Layout 4 | `ecabc7953bff`  |
| 2510   | Layout 4 | `ecabc7953bff`  |
| 2507   | Layout 4 | `ecabc7953bff`  |
| 2503   | Layout 4 | `ecabc7953bff`  |
| 2498   | Layout 4 | `ecabc7953bff`  |
| 2492   | Layout 4 | `ecabc7953bff`  |
| 2487   | Layout 4 | `ecabc7953bff`  |
| 2480   | Layout 4 | `ecabc7953bff`  |
| 2474   | Layout 4 | `ecabc7953bff`  |
| 2468   | Layout 4 | `ecabc7953bff`  |
| 2460   | Layout 4 | `ecabc7953bff`  |
| 2453   | Layout 4 | `ecabc7953bff`  |
| 2444   | Layout 4 | `ecabc7953bff`  |
| 2438   | Layout 4 | `ecabc7953bff`  |
| 2434   | Layout 4 | `ecabc7953bff`  |
| 2429   | Layout 4 | `ecabc7953bff`  |
| 2421   | Layout 4 | `ecabc7953bff`  |
| 2414   | Layout 4 | `ecabc7953bff`  |
| 2407   | Layout 4 | `ecabc7953bff`  |
| 2401   | Layout 4 | `ecabc7953bff`  |
| 2397   | Layout 4 | `ecabc7953bff`  |
| 2393   | Layout 4 | `ecabc7953bff`  |
| 2384   | Layout 4 | `ecabc7953bff`  |
| 2378   | Layout 4 | `ecabc7953bff`  |
| 2372   | Layout 4 | `ecabc7953bff`  |
| 2358   | Layout 4 | `ecabc7953bff`  |
| 2352   | Layout 4 | `ecabc7953bff`  |
| 2347   | Layout 4 | `ecabc7953bff`  |
| 2343   | Layout 4 | `ecabc7953bff`  |
| 2335   | Layout 4 | `ecabc7953bff`  |
| 2327   | Layout 4 | `ecabc7953bff`  |
| 2324   | Layout 4 | `ecabc7953bff`  |
| 2319   | Layout 4 | `ecabc7953bff`  |
| 2313   | Layout 4 | `ecabc7953bff`  |
| 2308   | Layout 4 | `ecabc7953bff`  |
| 2302   | Layout 4 | `ecabc7953bff`  |
| 2295   | Layout 4 | `ecabc7953bff`  |
| 2290   | Layout 4 | `ecabc7953bff`  |
| 2284   | Layout 4 | `ecabc7953bff`  |
| 2276   | Layout 4 | `ecabc7953bff`  |
| 2269   | Layout 4 | `ecabc7953bff`  |
| 2259   | Layout 4 | `ecabc7953bff`  |
| 2250   | Layout 4 | `ecabc7953bff`  |
| 2243   | Layout 4 | `ecabc7953bff`  |
| 2235   | Layout 4 | `ecabc7953bff`  |
| 2229   | Layout 4 | `ecabc7953bff`  |
| 2224   | Layout 4 | `ecabc7953bff`  |
| 2218   | Layout 4 | `ecabc7953bff`  |
| 2215   | Layout 4 | `ecabc7953bff`  |
| 2207   | Layout 4 | `ecabc7953bff`  |
| 2203   | Layout 4 | `ecabc7953bff`  |
| 2196   | Layout 4 | `ecabc7953bff`  |
| 2192   | Layout 4 | `ecabc7953bff`  |
| 2189   | Layout 4 | `ecabc7953bff`  |
| 2183   | Layout 4 | `ecabc7953bff`  |
| 2179   | Layout 4 | `ecabc7953bff`  |
| 2171   | Layout 4 | `ecabc7953bff`  |
| 2163   | Layout 4 | `ecabc7953bff`  |
| 2156   | Layout 4 | `ecabc7953bff`  |
| 2151   | Layout 4 | `ecabc7953bff`  |
| 2147   | Layout 4 | `ecabc7953bff`  |
| 2142   | Layout 4 | `ecabc7953bff`  |
| 2138   | Layout 4 | `ecabc7953bff`  |
| 2134   | Layout 4 | `ecabc7953bff`  |
| 2130   | Layout 4 | `ecabc7953bff`  |
| 2122   | Layout 4 | `ecabc7953bff`  |
| 2107   | Layout 4 | `ecabc7953bff`  |
| 2098   | Layout 4 | `ecabc7953bff`  |
| 2089   | Layout 4 | `ecabc7953bff`  |
| 2081   | Layout 4 | `ecabc7953bff`  |
| 2073   | Layout 4 | `ecabc7953bff`  |
| 2067   | Layout 4 | `ecabc7953bff`  |
| 2063   | Layout 4 | `ecabc7953bff`  |
| 2059   | Layout 4 | `ecabc7953bff`  |
| 2052   | Layout 4 | `ecabc7953bff`  |
| 2044   | Layout 4 | `ecabc7953bff`  |
| 2039   | Layout 4 | `ecabc7953bff`  |
| 2032   | Layout 4 | `ecabc7953bff`  |
| 2025   | Layout 4 | `ecabc7953bff`  |
| 2011   | Layout 4 | `ecabc7953bff`  |
| 2005   | Layout 4 | `ecabc7953bff`  |
| 2000   | Layout 4 | `ecabc7953bff`  |
| 1996   | Layout 4 | `ecabc7953bff`  |
| 1991   | Layout 4 | `ecabc7953bff`  |
| 1985   | Layout 4 | `ecabc7953bff`  |
| 1980   | Layout 4 | `ecabc7953bff`  |
| 1969   | Layout 4 | `ecabc7953bff`  |
| 1964   | Layout 4 | `ecabc7953bff`  |
| 1958   | Layout 4 | `ecabc7953bff`  |
| 1950   | Layout 4 | `ecabc7953bff`  |
| 1945   | Layout 4 | `ecabc7953bff`  |
| 1937   | Layout 4 | `ecabc7953bff`  |
| 1933   | Layout 4 | `ecabc7953bff`  |
| 1927   | Layout 4 | `ecabc7953bff`  |
| 1921   | Layout 4 | `ecabc7953bff`  |
| 1914   | Layout 4 | `ecabc7953bff`  |
| 1908   | Layout 4 | `ecabc7953bff`  |
| 1897   | Layout 4 | `ecabc7953bff`  |
| 1892   | Layout 4 | `ecabc7953bff`  |
| 1886   | Layout 4 | `ecabc7953bff`  |
| 1881   | Layout 4 | `ecabc7953bff`  |
| 1871   | Layout 4 | `ecabc7953bff`  |
| 1866   | Layout 4 | `ecabc7953bff`  |
| 1862   | Layout 4 | `ecabc7953bff`  |
| 1854   | Layout 4 | `ecabc7953bff`  |
| 1846   | Layout 4 | `ecabc7953bff`  |
| 1838   | Layout 4 | `ecabc7953bff`  |
| 1832   | Layout 4 | `ecabc7953bff`  |
| 1826   | Layout 4 | `ecabc7953bff`  |
| 1822   | Layout 4 | `ecabc7953bff`  |
| 1818   | Layout 4 | `ecabc7953bff`  |
| 1804   | Layout 4 | `ecabc7953bff`  |
| 1794   | Layout 4 | `ecabc7953bff`  |
| 1790   | Layout 4 | `ecabc7953bff`  |
| 1784   | Layout 4 | `ecabc7953bff`  |
| 1774   | Layout 4 | `ecabc7953bff`  |
| 1771   | Layout 4 | `ecabc7953bff`  |
| 1762   | Layout 4 | `ecabc7953bff`  |
| 1759   | Layout 4 | `ecabc7953bff`  |
| 1754   | Layout 4 | `ecabc7953bff`  |
| 1749   | Layout 4 | `ecabc7953bff`  |
| 1743   | Layout 4 | `ecabc7953bff`  |
| 1737   | Layout 4 | `ecabc7953bff`  |
| 1731   | Layout 4 | `ecabc7953bff`  |
| 1725   | Layout 4 | `ecabc7953bff`  |
| 1717   | Layout 4 | `ecabc7953bff`  |
| 1710   | Layout 4 | `ecabc7953bff`  |
| 1704   | Layout 4 | `ecabc7953bff`  |
| 1698   | Layout 4 | `ecabc7953bff`  |
| 1690   | Layout 4 | `ecabc7953bff`  |
| 1685   | Layout 4 | `ecabc7953bff`  |
| 1680   | Layout 4 | `ecabc7953bff`  |
| 1674   | Layout 4 | `ecabc7953bff`  |
| 1668   | Layout 4 | `ecabc7953bff`  |
| 1659   | Layout 4 | `ecabc7953bff`  |
| 1649   | Layout 4 | `ecabc7953bff`  |
| 1642   | Layout 4 | `ecabc7953bff`  |
| 1636   | Layout 4 | `ecabc7953bff`  |
| 1628   | Layout 3 | `ecabc7953bff`  |
| 1622   | Layout 3 | `ecabc7953bff`  |
| 1614   | Layout 3 | `ecabc7953bff`  |
| 1608   | Layout 3 | `ecabc7953bff`  |
| 1602   | Layout 3 | `ecabc7953bff`  |
| 1598   | Layout 3 | `ecabc7953bff`  |
| 1594   | Layout 3 | `ecabc7953bff`  |
| 1590   | Layout 2 | `ecabc7953bff`  |
| 1587   | Layout 2 | `ecabc7953bff`  |
| 1584   | Layout 2 | `ecabc7953bff`  |
| 1579   | Layout 2 | `ecabc7953bff`  |
| 1572   | Layout 2 | `ecabc7953bff`  |
| 1565   | Layout 2 | `ecabc7953bff`  |
| 1559   | Layout 2 | `ecabc7953bff`  |
| 1554   | Layout 2 | `ecabc7953bff`  |
| 1547   | Layout 2 | `ecabc7953bff`  |
| 1537   | Layout 2 | `ecabc7953bff`  |
| 1529   | Layout 2 | `ecabc7953bff`  |
| 1524   | Layout 2 | `ecabc7953bff`  |
| 1519   | Layout 2 | `ecabc7953bff`  |
| 1509   | Layout 2 | `ecabc7953bff`  |
| 1506   | Layout 2 | `ecabc7953bff`  |
| 1504   | Layout 2 | `ecabc7953bff`  |
| 1500   | Layout 2 | `ecabc7953bff`  |
| 1493   | Layout 2 | `ecabc7953bff`  |
| 1489   | Layout 2 | `ecabc7953bff`  |
| 1485   | Layout 2 | `ecabc7953bff`  |
| 1481   | Layout 2 | `ecabc7953bff`  |
| 1474   | Layout 2 | `ecabc7953bff`  |
| 1466   | Layout 2 | `ecabc7953bff`  |
| 1462   | Layout 2 | `ecabc7953bff`  |
| 1459   | Layout 2 | `ecabc7953bff`  |
| 1453   | Layout 2 | `ecabc7953bff`  |
| 1450   | Layout 2 | `ecabc7953bff`  |
| 1445   | Layout 2 | `ecabc7953bff`  |
| 1439   | Layout 2 | `ecabc7953bff`  |
| 1433   | Layout 2 | `ecabc7953bff`  |
| 1430   | Layout 2 | `ecabc7953bff`  |
| 1426   | Layout 2 | `ecabc7953bff`  |
| 1421   | Layout 2 | `ecabc7953bff`  |
| 1417   | Layout 2 | `ecabc7953bff`  |
| 1416   | Layout 2 | `ecabc7953bff`  |
| 1409   | Layout 2 | `ecabc7953bff`  |
| 1405   | Layout 2 | `ecabc7953bff`  |
| 1401   | Layout 2 | `ecabc7953bff`  |
| 1396   | Layout 2 | `ecabc7953bff`  |
| 1391   | Layout 2 | `ecabc7953bff`  |
| 1390   | Layout 2 | `ecabc7953bff`  |
| 1386   | Layout 2 | `ecabc7953bff`  |
| 1381   | Layout 2 | `ecabc7953bff`  |
| 1379   | Layout 2 | `ecabc7953bff`  |
| 1372   | Layout 2 | `ecabc7953bff`  |
| 1366   | Layout 2 | `ecabc7953bff`  |
| 1364   | Layout 2 | `ecabc7953bff`  |
| 1363   | Layout 2 | `ecabc7953bff`  |
| 1360   | Layout 2 | `ecabc7953bff`  |
| 1358   | Layout 2 | `ecabc7953bff`  |
| 1355   | Layout 2 | `ecabc7953bff`  |
| 1351   | Layout 2 | `ecabc7953bff`  |
| 1348   | Layout 2 | `ecabc7953bff`  |
| 1346   | Layout 2 | `ecabc7953bff`  |
| 1341   | Layout 1 | `ecabc7953bff`  |
| 1340   | Layout 1 | `ecabc7953bff`  |
| 1338   | Layout 1 | `ecabc7953bff`  |
| 1335   | Layout 1 | `ecabc7953bff`  |
| 1333   | Layout 1 | `ecabc7953bff`  |
| 1329   | Layout 1 | `ecabc7953bff`  |
| 1327   | Layout 1 | `ecabc7953bff`  |
| 1324   | Layout 1 | `ecabc7953bff`  |
| 1321   | Layout 1 | `ecabc7953bff`  |
| 1319   | Layout 1 | `ecabc7953bff`  |
| 1318   | Layout 1 | `ecabc7953bff`  |
| 1316   | Layout 1 | `ecabc7953bff`  |
| 1313   | Layout 1 | `ecabc7953bff`  |
| 1311   | Layout 1 | `ecabc7953bff`  |
| 1309   | Layout 1 | `ecabc7953bff`  |
| 1304   | Layout 1 | `ecabc7953bff`  |
| 1292   | Layout 1 | `ecabc7953bff`  |
| 1286   | Layout 1 | `ecabc7953bff`  |
| 1280   | Layout 1 | `ecabc7953bff`  |
| 1276   | Layout 1 | `ecabc7953bff`  |
| 1267   | Layout 1 | `ecabc7953bff`  |
| 1261   | No file  | `ecabc7953bff`  |
| 1256   | No file  | `ecabc7953bff`  |
| 1250   | No file  | `ecabc7953bff`  |
| 1246   | No file  | `ecabc7953bff`  |
| 1239   | No file  | `ecabc7953bff`  |
| 1230   | No file  | `ecabc7953bff`  |
| 1226   | No file  | `ecabc7953bff`  |
| 1220   | No file  | `ecabc7953bff`  |
| 1217   | No file  | `ecabc7953bff`  |
| 1211   | No file  | `ecabc7953bff`  |
| 1210   | No file  | `ecabc7953bff`  |
| 1208   | No file  | `ecabc7953bff`  |
| 1203   | No file  | `ecabc7953bff`  |
| 1197   | No file  | `ecabc7953bff`  |
| 1194   | No file  | `ecabc7953bff`  |
| 1192   | No file  | `ecabc7953bff`  |
| 1187   | No file  | `ecabc7953bff`  |
| 1183   | No file  | `ecabc7953bff`  |
| 1177   | No file  | `ecabc7953bff`  |
| 1173   | No file  | `ecabc7953bff`  |
| 1167   | No file  | `ecabc7953bff`  |
| 1164   | No file  | `ecabc7953bff`  |
| 1156   | No file  | `ecabc7953bff`  |
| 1149   | No file  | `ecabc7953bff`  |
| 1144   | No file  | `ecabc7953bff`  |
| 1137   | No file  | `ecabc7953bff`  |
| 1132   | No file  | `ecabc7953bff`  |
| 1127   | No file  | `ecabc7953bff`  |
| 1122   | No file  | `ecabc7953bff`  |
| 1118   | No file  | `ecabc7953bff`  |
| 1114   | No file  | `ecabc7953bff`  |
| 1109   | No file  | `ecabc7953bff`  |
| 1102   | No file  | `ecabc7953bff`  |
| 1096   | No file  | `ecabc7953bff`  |
| 1088   | No file  | `ecabc7953bff`  |
| 1081   | No file  | `ecabc7953bff`  |
| 1076   | No file  | `ecabc7953bff`  |
| 1069   | No file  | `ecabc7953bff`  |
| 1064   | No file  | `ecabc7953bff`  |
| 1058   | No file  | `ecabc7953bff`  |
| 1051   | No file  | `ecabc7953bff`  |
| 1044   | No file  | `ecabc7953bff`  |
| 1036   | No file  | `ecabc7953bff`  |
| 1026   | No file  | `ecabc7953bff`  |
| 1016   | No file  | `ecabc7953bff`  |
| 1009   | No file  | `ecabc7953bff`  |
| 1005   | No file  | `ecabc7953bff`  |
| 1000   | No file  | `ecabc7953bff`  |
| 998    | No file  | `ecabc7953bff`  |
| 990    | No file  | `ecabc7953bff`  |
| 979    | No file  | `ecabc7953bff`  |
| 972    | No file  | `ecabc7953bff`  |
| 963    | No file  | `ecabc7953bff`  |
| 955    | No file  | `ecabc7953bff`  |
| 946    | No file  | `ecabc7953bff`  |
| 938    | No file  | `ecabc7953bff`  |
| 927    | No file  | `ecabc7953bff`  |
| 911    | No file  | `ecabc7953bff`  |
| 904    | No file  | `ecabc7953bff`  |
| 899    | No file  | `ecabc7953bff`  |
| 894    | No file  | `ecabc7953bff`  |
| 885    | No file  | `ecabc7953bff`  |
| 879    | No file  | `ecabc7953bff`  |
| 872    | No file  | `ecabc7953bff`  |
| 864    | No file  | `ecabc7953bff`  |
| 855    | No file  | `ecabc7953bff`  |
| 853    | No file  | `ecabc7953bff`  |
| 845    | No file  | `ecabc7953bff`  |
| 837    | No file  | `ecabc7953bff`  |
| 829    | No file  | `ecabc7953bff`  |
| 822    | No file  | `ecabc7953bff`  |
| 814    | No file  | `ecabc7953bff`  |
| 805    | No file  | `ecabc7953bff`  |
| 794    | No file  | `ecabc7953bff`  |
| 787    | No file  | `ecabc7953bff`  |
| 780    | No file  | `ecabc7953bff`  |
| 771    | No file  | `ecabc7953bff`  |
| 760    | No file  | `ecabc7953bff`  |
| 748    | No file  | `ecabc7953bff`  |
| 741    | No file  | `ecabc7953bff`  |
| 736    | No file  | `ecabc7953bff`  |
| 731    | No file  | `ecabc7953bff`  |
| 723    | No file  | `ecabc7953bff`  |
| 711    | No file  | `ecabc7953bff`  |
| 707    | No file  | `ecabc7953bff`  |
| 697    | No file  | `ecabc7953bff`  |
| 689    | No file  | `ecabc7953bff`  |
| 683    | No file  | `ecabc7953bff`  |
| 678    | No file  | `ecabc7953bff`  |
| 670    | No file  | `ecabc7953bff`  |
| 661    | No file  | `ecabc7953bff`  |
| 656    | No file  | `ecabc7953bff`  |
| 652    | No file  | `ecabc7953bff`  |
| 643    | No file  | `ecabc7953bff`  |
| 637    | No file  | `ecabc7953bff`  |
| 630    | No file  | `ecabc7953bff`  |
| 627    | No file  | `ecabc7953bff`  |
| 621    | No file  | `ecabc7953bff`  |
| 617    | No file  | `ecabc7953bff`  |
| 615    | No file  | `ecabc7953bff`  |
| 606    | No file  | `ecabc7953bff`  |
| 599    | No file  | `ecabc7953bff`  |
| 592    | No file  | `ecabc7953bff`  |
| 586    | No file  | `ecabc7953bff`  |
| 577    | No file  | `ecabc7953bff`  |
| 569    | No file  | `ecabc7953bff`  |
| 561    | No file  | `ecabc7953bff`  |
| 554    | No file  | `ecabc7953bff`  |
| 542    | No file  | `ecabc7953bff`  |
| 532    | No file  | `ecabc7953bff`  |
| 531    | No file  | `ecabc7953bff`  |
| 526    | No file  | `ecabc7953bff`  |
| 521    | No file  | `ecabc7953bff`  |
| 517    | No file  | `ecabc7953bff`  |
| 510    | No file  | `ecabc7953bff`  |
| 508    | No file  | `ecabc7953bff`  |
| 504    | No file  | `ecabc7953bff`  |
| 497    | No file  | `ecabc7953bff`  |
| 491    | No file  | `ecabc7953bff`  |
| 485    | No file  | `ecabc7953bff`  |
| 478    | No file  | `ecabc7953bff`  |
| 472    | No file  | `ecabc7953bff`  |
| 466    | No file  | `ecabc7953bff`  |
| 457    | No file  | `ecabc7953bff`  |
| 452    | No file  | `ecabc7953bff`  |
| 449    | No file  | `ecabc7953bff`  |
| 435    | No file  | `ecabc7953bff`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                                      |
| ---------------------------- | -------- | ----------------------------------------------------------------------------------------- |
| `maidoffset.dbss`            | Optional | `character_key -> (offset, size)` of every row; the parser walks the main file without it |
| `characterstaticoffset.dbss` | Optional | Tells which keys have a [`characterstatic.dbss`](characterstatic_dbss.md) row, for the key link |
| `languagedata_*.loc`         | Optional | Character names, LOC type 6, keyed by `character_key`                                     |

All multi-byte values are little-endian.

## Layout 5

Client 3561 widened `character_key` and `key_prefix`, its copy, to u32.

### File Layout

| Offset  | Type          | Field   | Notes          |
| ------- | ------------- | ------- | -------------- |
| `+0x00` | u32           | count   | Number of rows |
| `+0x04` | Record[count] | records | See Record     |

### Record (variable: 4 bytes + row)

| Offset  | Type | Field      | Notes                                                 |
| ------- | ---- | ---------- | ----------------------------------------------------- |
| `+0x00` | u32  | key_prefix | Equals the row's `character_key`                      |
| `+0x04` | Row  | row        | `maidoffset.dbss` points here, at the `character_key` |

### Row (variable: 36 bytes + forms)

| Offset        | Type             | Field                 | Notes                                                                      |
| ------------- | ---------------- | --------------------- | -------------------------------------------------------------------------- |
| `+0x00`       | u32              | character_key         | Row key; a LOC type 6 character name                                       |
| `+0x04`       | u32              | max_action_index      | `0` on every row                                                           |
| `+0x08`       | i64              | cool_time             | Milliseconds; `1200000` (20 minutes) on every row                          |
| `+0x10`       | u8               | is_able_in_warehouse  | `1` on the warehouse maids: stores items                                   |
| `+0x11`       | u8               | is_able_out_warehouse | `1` on the warehouse maids: takes items out                                |
| `+0x12`       | u8               | is_able_submit_market | `1` on the marketplace maids: registers items                              |
| `+0x13`       | u8               | is_able_buy_market    | `1` on the marketplace maids                                               |
| `+0x14`       | u8               | is_able_repair        | `0` on every row                                                           |
| `+0x15`       | u8               | pc_room_type          | `1` on the PC room maids, the keys of `pcroommaid.bss`                     |
| `+0x16`       | u32              | skill_0               | `0` on every row (an empty sheet cell); see Field Names                    |
| `+0x1A`       | u32              | skill_1               | `0` on every row (an empty sheet cell)                                     |
| `+0x1E`       | u32              | form_count            | `0` or `1`                                                                 |
| `+0x22`       | Form[form_count] | forms                 | See Form                                                                   |
| `forms+0x00`  | u8               | is_maid_chief         | `1` on the two warehouse head maids                                        |
| `forms+0x01`  | u8               | is_maid_chief_market  | `1` on the two marketplace head maids                                      |

A row without a form is 36 bytes and one with a form 142 bytes, the size
`maidoffset.dbss` gives (client 3561: 12 of 27 rows without, 15 with).

### Form (variable: 12 bytes + icon text)

| Offset  | Type  | Field        | Notes                                                                   |
| ------- | ----- | ------------ | ----------------------------------------------------------------------- |
| `+0x00` | i32   | action_index | `0` on every form                                                       |
| `+0x04` | str16 | icon_path    | Under `ui_texture/`, with backslashes: `New_UI_Common_forLua\Window\Stable\Horse_01.dds` |

### `maidoffset.dbss`

Bare offset table into `maid.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                         |
| ------- | ----------------- | ----- | ----------------------------- |
| `+0x00` | u32               | count | Equals the `maid.dbss` count  |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                                                       |
| ------- | ---- | ------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32  | character_key | Key of the row it points at                                                 |
| `+0x04` | u32  | offset        | Absolute byte offset of the row in `maid.dbss`, at its `character_key`      |
| `+0x08` | u32  | size          | The row without its key prefix: `36` or `142` on client 3561 |

Both files list the keys in the same order, neither sorted nor grouped by
duty: on client 3474 `18977`, `18976`, `18959` down to `18951`, `18975`
down to `18960`.

## Layout 4

`character_key` and `key_prefix` are u16. A row without a form is 34 bytes and
one with a form 140 bytes.

### Record (variable: 2 bytes + row)

| Offset  | Type | Field      | Notes                                                 |
| ------- | ---- | ---------- | ----------------------------------------------------- |
| `+0x00` | u16  | key_prefix | |
| `+0x02` | Row  | row | |

### Row (variable: 34 bytes + forms)

| Offset        | Type             | Field                 | Notes                                                                      |
| ------------- | ---------------- | --------------------- | -------------------------------------------------------------------------- |
| `+0x00`       | u16              | character_key | |
| `+0x02`       | u32              | max_action_index | |
| `+0x06`       | i64              | cool_time | |
| `+0x0E`       | u8               | is_able_in_warehouse | |
| `+0x0F`       | u8               | is_able_out_warehouse | |
| `+0x10`       | u8               | is_able_submit_market | |
| `+0x11`       | u8               | is_able_buy_market | |
| `+0x12`       | u8               | is_able_repair | |
| `+0x13`       | u8               | pc_room_type | |
| `+0x14`       | u32              | skill_0 | |
| `+0x18`       | u32              | skill_1 | |
| `+0x1C`       | u32              | form_count | |
| `+0x20`       | Form[form_count] | forms | |
| `forms+0x00`  | u8               | is_maid_chief | |
| `forms+0x01`  | u8               | is_maid_chief_market | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                                                       |
| ------- | ---- | ------------- | --------------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Layout 3

The row ends after `is_maid_chief`: it has no `is_maid_chief_market`. The flag
is `1` on `18968` and `18969`, which are both warehouse maids here. Client 1636
made `18968` a marketplace maid and set its new `is_maid_chief_market` in place
of `is_maid_chief`. Only the Row differs from Layout 4.

### Row (variable: 33 bytes + forms)

| Offset       | Type             | Field                 | Notes |
| ------------ | ---------------- | --------------------- | ----- |
| `+0x00`      | u16              | character_key         |       |
| `+0x02`      | u32              | max_action_index      |       |
| `+0x06`      | i64              | cool_time             |       |
| `+0x0E`      | u8               | is_able_in_warehouse  |       |
| `+0x0F`      | u8               | is_able_out_warehouse |       |
| `+0x10`      | u8               | is_able_submit_market |       |
| `+0x11`      | u8               | is_able_buy_market    |       |
| `+0x12`      | u8               | is_able_repair        |       |
| `+0x13`      | u8               | pc_room_type          |       |
| `+0x14`      | u32              | skill_0               |       |
| `+0x18`      | u32              | skill_1               |       |
| `+0x1C`      | u32              | form_count            |       |
| `+0x20`      | Form[form_count] | forms                 |       |
| `forms+0x00` | u8               | is_maid_chief         |       |

## Layout 2

### Row (variable: 32 bytes + forms)

The Layout 4 row without the two head maid flags at the end.

| Offset  | Type             | Field                 | Notes                                    |
| ------- | ---------------- | --------------------- | ---------------------------------------- |
| `+0x00` | u16              | character_key         | Row key; a LOC type 6 character name     |
| `+0x02` | u32              | max_action_index      | `0` on every row                         |
| `+0x06` | i64              | cool_time             | Milliseconds; `1200000` on every row     |
| `+0x0E` | u8               | is_able_in_warehouse  | `1` on the warehouse maids               |
| `+0x0F` | u8               | is_able_out_warehouse | `1` on the warehouse maids               |
| `+0x10` | u8               | is_able_submit_market | `1` on the marketplace maids             |
| `+0x11` | u8               | is_able_buy_market    | `1` on the marketplace maids             |
| `+0x12` | u8               | is_able_repair        | `0` on every row                         |
| `+0x13` | u8               | pc_room_type          | `1` on `18964` to `18967`                |
| `+0x14` | u32              | skill_0               | `0` on every row                         |
| `+0x18` | u32              | skill_1               | `0` on every row                         |
| `+0x1C` | u32              | form_count            | `0` or `1`                               |
| `+0x20` | Form[form_count] | forms                 | See Form                                 |

## Layout 1

The rows follow the count with no `key_prefix` in front, and `maidoffset.dbss`
points at the row start. The 17 rows of client 1341 hold the same values as
those of client 1346. Only the File Layout differs from Layout 2.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

## Maids and Butlers

On client 3474 every row has `cool_time` `1200000`, and each key is either
a warehouse maid (`is_able_in_warehouse` and `is_able_out_warehouse` set)
or a marketplace maid (`is_able_submit_market` and `is_able_buy_market`
set). The names are LOC type 6 (client 3474).

| character_key | Name                     | Duty        | Other flags            | Icon           |
| ------------- | ------------------------ | ----------- | ---------------------- | -------------- |
| `18951`       | Fairy Irene              | Warehouse   |                        | `Horse_01.dds` |
| `18952`       | Fairy Irene              | Marketplace |                        | `Horse_02.dds` |
| `18953`       | Fairy Risty              | Warehouse   |                        | `Horse_03.dds` |
| `18954`       | Fairy Risty              | Marketplace |                        | `Horse_04.dds` |
| `18955`       | Fairy Chiara             | Warehouse   |                        | `Horse_05.dds` |
| `18956`       | Fairy Chiara             | Marketplace |                        | `Horse_06.dds` |
| `18957`       | Sandbag                  | Warehouse   |                        | `Horse_01.dds` |
| `18958`       | Goblin Butler            | Warehouse   |                        | `Horse_06.dds` |
| `18959`       | Goblin Butler            | Marketplace |                        | `Horse_01.dds` |
| `18960`       | Ethan the Butler         | Warehouse   |                        | None           |
| `18961`       | Ethan the Butler         | Marketplace |                        | None           |
| `18962`       | Pietro the Butler        | Warehouse   |                        | None           |
| `18963`       | Pietro the Butler        | Marketplace |                        | None           |
| `18964`       | [Oasis] Fairy Chiara     | Warehouse   | `pc_room_type`         | None           |
| `18965`       | [Oasis] Fairy Chiara     | Marketplace | `pc_room_type`         | None           |
| `18966`       | [Oasis] Ethan the Butler | Warehouse   | `pc_room_type`         | None           |
| `18967`       | [Oasis] Ethan the Butler | Marketplace | `pc_room_type`         | None           |
| `18968`       | Cecilia the Maid         | Warehouse   | `is_maid_chief`        | `Horse_06.dds` |
| `18969`       | Sebastian the Butler     | Warehouse   | `is_maid_chief`        | `Horse_01.dds` |
| `18970`       | Cecilia the Maid         | Marketplace | `is_maid_chief_market` | `Horse_06.dds` |
| `18971`       | Butler Sebastian         | Marketplace | `is_maid_chief_market` | `Horse_01.dds` |
| `18972`       | No LOC name              | Warehouse   |                        | `Horse_01.dds` |
| `18973`       | No LOC name              | Marketplace |                        | `Horse_02.dds` |
| `18974`       | [Oasis] Fairy Chiara     | Warehouse   | `pc_room_type`         | None           |
| `18975`       | [Oasis] Fairy Chiara     | Marketplace | `pc_room_type`         | None           |
| `18976`       | [Oasis] Ethan the Butler | Warehouse   | `pc_room_type`         | None           |
| `18977`       | [Oasis] Ethan the Butler | Marketplace | `pc_room_type`         | None           |

Each icon sits in `New_UI_Common_forLua\Window\Stable\`, the stable
window's horse portraits; every one of them is in the client 3474 PAZ.

## Field Names

The `Maid_Table` sheet of the version 1784 server datasheets has the columns
`CharacterKey`, `CoolTime`, `IsAbleInWareHouse`, `IsAbleOutWareHouse`,
`IsAbleSubmitMarket`, `IsAbleBuyMarket`, `IsAbleRepair`, `PcRoomType`,
`IsMaidChief`, `IsMaidChiefMarket`, `MaxActionIndex`, `Skill_0` and
`Skill_1`, and four `IsAble*CoolTime` columns. The `MaidFormList_Table`
sheet has `CharacterKey`, `ActionIndex` and `IconImageFile1`, one row per
form. Matched by value over the 21 keys both hold, on clients 1784 (21 of 21
rows) and 3474 (21 of 27 rows; the sheet lacks `18972` to `18977`):

| Field                   | Column               | Rows matching |
| ----------------------- | -------------------- | ------------- |
| `character_key`         | `CharacterKey`       | 21 of 21      |
| `max_action_index`      | `MaxActionIndex`     | 21 of 21, all `0` |
| `cool_time`             | `CoolTime`           | 21 of 21      |
| `is_able_in_warehouse`  | `IsAbleInWareHouse`  | 21 of 21      |
| `is_able_out_warehouse` | `IsAbleOutWareHouse` | 21 of 21      |
| `is_able_submit_market` | `IsAbleSubmitMarket` | 21 of 21      |
| `is_able_buy_market`    | `IsAbleBuyMarket`    | 21 of 21      |
| `is_able_repair`        | `IsAbleRepair`       | 21 of 21, all `0` |
| `pc_room_type`          | `PcRoomType`         | 21 of 21      |
| `skill_0`, `skill_1`    | `Skill_0`, `Skill_1` | 21 of 21, all empty cells and `0` |
| `forms`                 | `MaidFormList_Table` | 21 of 21 (13 keys with one form, 8 with none) |
| `is_maid_chief`         | `IsMaidChief`        | 21 of 21      |
| `is_maid_chief_market`  | `IsMaidChiefMarket`  | 21 of 21      |

The decompiled version 1784 server code has the loader of `Maid_Table`. It reads
`CharacterKey` with `ReadCellInt` and keeps the low u16, then `MaxActionIndex`
(`ReadColumnInt32B`), `CoolTime` (`ReadColumnTime`, 8 bytes), the six bools
`IsAbleInWareHouse` to `PcRoomType`, `Skill_0` and `Skill_1` (a `Skill_%d` loop
with `ReadColumnInt`, the cell optional), then `IsMaidChief` and
`IsMaidChiefMarket`. The file holds the fields in that order, with the forms
between the skills and the head maid flags. `max_action_index`,
`is_able_repair`, `skill_0` and `skill_1` match only as zeros, so their names
rest on that read order. The four `IsAble*CoolTime` columns are not read and
have no bytes in the file. The `MaidFormList_Table` loader reads `ActionIndex`
with `ReadColumnInt` and `IconImageFile1` with `ReadColumnWString`. The 2016
client's debug symbols have no maid type.

## Notes

- Clients 1784, 2107, 2519, 3002, 3251 and 3474 fit Layout 4; client 1485
  fits Layout 2, the 17 keys `18951` to `18967` with no head maid flags.
  Client 2107 adds `18972` and `18973`, client 2519 `18974` to `18977`.
  Clients 794 and 1230 have no `maid.dbss`; they ship a `maid.bss`
  (`gamecommondata/binary/en/maid.bss` on client 794), which has no doc.
- A private server's own compiled `maid.dbss` and `maidoffset.dbss`
  (client 1784) are the same bytes as the client files.
- `18974` to `18977` are the bytes of `18964` to `18967` with only the key
  changed, as [`pcroommaid.bss`](../bss/pcroommaid_bss.md) notes.
- The client Lua of the maid list (`panel_window_maidlist_all`) sorts each
  maid into the warehouse tab when `isAbleInWarehouse()` or
  `isAbleOutWarehouse()` is true and into the marketplace tab when
  `isAbleSubmitMarket()` is, and marks it as head maid when
  `isMaidChief()` or `isMaidChiefMarket()` is true. Its `getCoolTime()` is
  the time left on an owned maid, not this table's value. No client Lua
  reads the skills, the action index or the icon.

## Open Questions

### What the Skills and the Action Index Hold

`skill_0`, `skill_1`, `max_action_index` and every form's `action_index` are
`0` on all rows of every client checked. The version 1784 server loader
stores a set `Skill_N` cell as `(value << 16) | 1` in a 4-byte slot, so a
set skill would read as an odd u32 here; with no set cell in any sheet row
or file, neither that encoding in the client file nor what the skill numbers
point at can be confirmed.

### What the Form Icons Are For

The forms of 15 rows name a horse portrait of the stable window
(`Horse_01.dds` to `Horse_06.dds`) and 12 rows, among them all PC room
maids and the butlers Ethan and Pietro, have none. No client Lua of the
maid windows (`panel_window_maidlist_all`, `panel_widget_topicon_maid`)
reads the icon, so where the game shows it is not known.
