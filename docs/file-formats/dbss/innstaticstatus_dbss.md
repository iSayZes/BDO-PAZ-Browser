# `innstaticstatus.dbss` Format

## Purpose

The inns and their rooms: one row per inn with a list of room characters.
On clients 1784 and 3482 the file holds one inn, key `1`, whose rooms are
every house character of [`householdlist.bss`](../bss/householdlist_bss.md) in
another order: 865 on client 3482, 801 on client 1784. Companion
`innstaticstatusoffset.dbss` lists where the row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                         | Bytes | Records      | Row bytes |
| ------ | -------------- | ---------------------------- | ----- | ------------ | --------- |
| 2      | 3561 and later | `innstaticstatus.dbss`       | 3,470 | 1 Row        | 3,466     |
| 2      | 3561 and later | `innstaticstatusoffset.dbss` | 14    | 1 Offset Row | 10        |
| 1      | 1346 to 3537   | `innstaticstatus.dbss`       | 1,740 | 1 Row        | 1,736     |
| 1      | 1346 to 3537   | `innstaticstatusoffset.dbss` | 14    | 1 Offset Row | 10        |

| Layout | File                         | Known            | Unknown    |
| ------ | ---------------------------- | ---------------- | ---------- |
| 2      | `innstaticstatus.dbss`       | 3,470 B (100.0%) | 0 B (0.0%) |
| 2      | `innstaticstatusoffset.dbss` | 14 B (100.0%)    | 0 B (0.0%) |
| 1      | `innstaticstatus.dbss`       | 1,740 B (100.0%) | 0 B (0.0%) |
| 1      | `innstaticstatusoffset.dbss` | 14 B (100.0%)    | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `8cb0fced3ca7`  |
| 3561   | Layout 2             | `8cb0fced3ca7`  |
| 3537   | Layout 1             | `8cb0fced3ca7`  |
| 3483   | Layout 1             | `8cb0fced3ca7`  |
| 3482   | Layout 1             | `8cb0fced3ca7`  |
| 3474   | Layout 1             | `8cb0fced3ca7`  |
| 3473   | Layout 1             | `8cb0fced3ca7`  |
| 3464   | Layout 1             | `8cb0fced3ca7`  |
| 3458   | Layout 1             | `8cb0fced3ca7`  |
| 3454   | Layout 1             | `8cb0fced3ca7`  |
| 3444   | Layout 1             | `8cb0fced3ca7`  |
| 3435   | Layout 1             | `8cb0fced3ca7`  |
| 3426   | Layout 1             | `8cb0fced3ca7`  |
| 3418   | Layout 1             | `8cb0fced3ca7`  |
| 3412   | Layout 1             | `8cb0fced3ca7`  |
| 3402   | Layout 1             | `8cb0fced3ca7`  |
| 3396   | Layout 1             | `8cb0fced3ca7`  |
| 3387   | Layout 1             | `8cb0fced3ca7`  |
| 3381   | Layout 1             | `8cb0fced3ca7`  |
| 3373   | Layout 1             | `8cb0fced3ca7`  |
| 3364   | Layout 1             | `8cb0fced3ca7`  |
| 3356   | Layout 1             | `8cb0fced3ca7`  |
| 3349   | Layout 1             | `8cb0fced3ca7`  |
| 3342   | Layout 1             | `8cb0fced3ca7`  |
| 3335   | Layout 1             | `8cb0fced3ca7`  |
| 3326   | Layout 1             | `8cb0fced3ca7`  |
| 3321   | Layout 1             | `8cb0fced3ca7`  |
| 3314   | Layout 1             | `8cb0fced3ca7`  |
| 3303   | Layout 1             | `8cb0fced3ca7`  |
| 3302   | Layout 1             | `8cb0fced3ca7`  |
| 3293   | Layout 1             | `8cb0fced3ca7`  |
| 3283   | Layout 1             | `8cb0fced3ca7`  |
| 3275   | Layout 1             | `8cb0fced3ca7`  |
| 3267   | Layout 1             | `8cb0fced3ca7`  |
| 3258   | Layout 1             | `8cb0fced3ca7`  |
| 3251   | Layout 1             | `8cb0fced3ca7`  |
| 3242   | Layout 1             | `8cb0fced3ca7`  |
| 3235   | Layout 1             | `8cb0fced3ca7`  |
| 3229   | Layout 1             | `8cb0fced3ca7`  |
| 3212   | Layout 1             | `8cb0fced3ca7`  |
| 3203   | Layout 1             | `8cb0fced3ca7`  |
| 3193   | Layout 1             | `8cb0fced3ca7`  |
| 3186   | Layout 1             | `8cb0fced3ca7`  |
| 3177   | Layout 1             | `8cb0fced3ca7`  |
| 3169   | Layout 1             | `8cb0fced3ca7`  |
| 3158   | Layout 1             | `8cb0fced3ca7`  |
| 3151   | Layout 1             | `8cb0fced3ca7`  |
| 3144   | Layout 1             | `8cb0fced3ca7`  |
| 3133   | Layout 1             | `8cb0fced3ca7`  |
| 3125   | Layout 1             | `8cb0fced3ca7`  |
| 3118   | Layout 1             | `8cb0fced3ca7`  |
| 3111   | Layout 1             | `8cb0fced3ca7`  |
| 3103   | Layout 1             | `8cb0fced3ca7`  |
| 3095   | Layout 1             | `8cb0fced3ca7`  |
| 3086   | Layout 1             | `8cb0fced3ca7`  |
| 3072   | Layout 1             | `8cb0fced3ca7`  |
| 3062   | Layout 1             | `8cb0fced3ca7`  |
| 3052   | Layout 1             | `8cb0fced3ca7`  |
| 3045   | Layout 1             | `8cb0fced3ca7`  |
| 3037   | Layout 1             | `8cb0fced3ca7`  |
| 3030   | Layout 1             | `8cb0fced3ca7`  |
| 3021   | Layout 1             | `8cb0fced3ca7`  |
| 3012   | Layout 1             | `8cb0fced3ca7`  |
| 3002   | Layout 1             | `8cb0fced3ca7`  |
| 2995   | Layout 1             | `8cb0fced3ca7`  |
| 2987   | Layout 1             | `8cb0fced3ca7`  |
| 2978   | Layout 1             | `8cb0fced3ca7`  |
| 2970   | Layout 1             | `8cb0fced3ca7`  |
| 2959   | Layout 1             | `8cb0fced3ca7`  |
| 2951   | Layout 1             | `8cb0fced3ca7`  |
| 2942   | Layout 1             | `8cb0fced3ca7`  |
| 2935   | Layout 1             | `8cb0fced3ca7`  |
| 2932   | Layout 1             | `8cb0fced3ca7`  |
| 2923   | Layout 1             | `8cb0fced3ca7`  |
| 2919   | Layout 1             | `8cb0fced3ca7`  |
| 2907   | Layout 1             | `8cb0fced3ca7`  |
| 2900   | Layout 1             | `8cb0fced3ca7`  |
| 2891   | Layout 1             | `8cb0fced3ca7`  |
| 2882   | Layout 1             | `8cb0fced3ca7`  |
| 2872   | Layout 1             | `8cb0fced3ca7`  |
| 2863   | Layout 1             | `8cb0fced3ca7`  |
| 2855   | Layout 1             | `8cb0fced3ca7`  |
| 2849   | Layout 1             | `8cb0fced3ca7`  |
| 2844   | Layout 1             | `8cb0fced3ca7`  |
| 2834   | Layout 1             | `8cb0fced3ca7`  |
| 2825   | Layout 1             | `8cb0fced3ca7`  |
| 2819   | Layout 1             | `8cb0fced3ca7`  |
| 2811   | Layout 1             | `8cb0fced3ca7`  |
| 2803   | Layout 1             | `8cb0fced3ca7`  |
| 2794   | Layout 1             | `8cb0fced3ca7`  |
| 2783   | Layout 1             | `8cb0fced3ca7`  |
| 2774   | Layout 1             | `8cb0fced3ca7`  |
| 2765   | Layout 1             | `8cb0fced3ca7`  |
| 2756   | Layout 1             | `8cb0fced3ca7`  |
| 2750   | Layout 1             | `8cb0fced3ca7`  |
| 2743   | Layout 1             | `8cb0fced3ca7`  |
| 2736   | Layout 1             | `8cb0fced3ca7`  |
| 2726   | Layout 1             | `8cb0fced3ca7`  |
| 2717   | Layout 1             | `8cb0fced3ca7`  |
| 2709   | Layout 1             | `8cb0fced3ca7`  |
| 2703   | Layout 1             | `8cb0fced3ca7`  |
| 2695   | Layout 1             | `8cb0fced3ca7`  |
| 2684   | Layout 1             | `8cb0fced3ca7`  |
| 2672   | Layout 1             | `8cb0fced3ca7`  |
| 2665   | Layout 1             | `8cb0fced3ca7`  |
| 2657   | Layout 1             | `8cb0fced3ca7`  |
| 2649   | Layout 1             | `8cb0fced3ca7`  |
| 2644   | Layout 1             | `8cb0fced3ca7`  |
| 2637   | Layout 1             | `8cb0fced3ca7`  |
| 2629   | Layout 1             | `8cb0fced3ca7`  |
| 2619   | Layout 1             | `8cb0fced3ca7`  |
| 2612   | Layout 1             | `8cb0fced3ca7`  |
| 2606   | Layout 1             | `8cb0fced3ca7`  |
| 2602   | Layout 1             | `8cb0fced3ca7`  |
| 2601   | Layout 1             | `8cb0fced3ca7`  |
| 2592   | Layout 1             | `8cb0fced3ca7`  |
| 2583   | Layout 1             | `8cb0fced3ca7`  |
| 2575   | Layout 1             | `8cb0fced3ca7`  |
| 2567   | Layout 1             | `8cb0fced3ca7`  |
| 2560   | Layout 1             | `8cb0fced3ca7`  |
| 2553   | Layout 1             | `8cb0fced3ca7`  |
| 2545   | Layout 1             | `8cb0fced3ca7`  |
| 2538   | Layout 1             | `8cb0fced3ca7`  |
| 2529   | Layout 1             | `8cb0fced3ca7`  |
| 2519   | Layout 1             | `8cb0fced3ca7`  |
| 2513   | Layout 1             | `8cb0fced3ca7`  |
| 2510   | Layout 1             | `8cb0fced3ca7`  |
| 2507   | Layout 1             | `8cb0fced3ca7`  |
| 2503   | Layout 1             | `8cb0fced3ca7`  |
| 2498   | Layout 1             | `8cb0fced3ca7`  |
| 2492   | Layout 1             | `8cb0fced3ca7`  |
| 2487   | Layout 1             | `8cb0fced3ca7`  |
| 2480   | Layout 1             | `8cb0fced3ca7`  |
| 2474   | Layout 1             | `8cb0fced3ca7`  |
| 2468   | Layout 1             | `8cb0fced3ca7`  |
| 2460   | Layout 1             | `8cb0fced3ca7`  |
| 2453   | Layout 1             | `8cb0fced3ca7`  |
| 2444   | Layout 1             | `8cb0fced3ca7`  |
| 2438   | Layout 1             | `8cb0fced3ca7`  |
| 2434   | Layout 1             | `8cb0fced3ca7`  |
| 2429   | Layout 1             | `8cb0fced3ca7`  |
| 2421   | Layout 1             | `8cb0fced3ca7`  |
| 2414   | Layout 1             | `8cb0fced3ca7`  |
| 2407   | Layout 1             | `8cb0fced3ca7`  |
| 2401   | Layout 1             | `8cb0fced3ca7`  |
| 2397   | Layout 1             | `8cb0fced3ca7`  |
| 2393   | Layout 1             | `8cb0fced3ca7`  |
| 2384   | Layout 1             | `8cb0fced3ca7`  |
| 2378   | Layout 1             | `8cb0fced3ca7`  |
| 2372   | Layout 1             | `8cb0fced3ca7`  |
| 2358   | Layout 1             | `8cb0fced3ca7`  |
| 2352   | Layout 1             | `8cb0fced3ca7`  |
| 2347   | Layout 1             | `8cb0fced3ca7`  |
| 2343   | Layout 1             | `8cb0fced3ca7`  |
| 2335   | Layout 1             | `8cb0fced3ca7`  |
| 2327   | Layout 1             | `8cb0fced3ca7`  |
| 2324   | Layout 1             | `8cb0fced3ca7`  |
| 2319   | Layout 1             | `8cb0fced3ca7`  |
| 2313   | Layout 1             | `8cb0fced3ca7`  |
| 2308   | Layout 1             | `8cb0fced3ca7`  |
| 2302   | Layout 1             | `8cb0fced3ca7`  |
| 2295   | Layout 1             | `8cb0fced3ca7`  |
| 2290   | Layout 1             | `8cb0fced3ca7`  |
| 2284   | Layout 1             | `8cb0fced3ca7`  |
| 2276   | Layout 1             | `8cb0fced3ca7`  |
| 2269   | Layout 1             | `8cb0fced3ca7`  |
| 2259   | Layout 1             | `8cb0fced3ca7`  |
| 2250   | Layout 1             | `8cb0fced3ca7`  |
| 2243   | Layout 1             | `8cb0fced3ca7`  |
| 2235   | Layout 1             | `8cb0fced3ca7`  |
| 2229   | Layout 1             | `8cb0fced3ca7`  |
| 2224   | Layout 1             | `8cb0fced3ca7`  |
| 2218   | Layout 1             | `8cb0fced3ca7`  |
| 2215   | Layout 1             | `8cb0fced3ca7`  |
| 2207   | Layout 1             | `8cb0fced3ca7`  |
| 2203   | Layout 1             | `8cb0fced3ca7`  |
| 2196   | Layout 1             | `8cb0fced3ca7`  |
| 2192   | Layout 1             | `8cb0fced3ca7`  |
| 2189   | Layout 1             | `8cb0fced3ca7`  |
| 2183   | Layout 1             | `8cb0fced3ca7`  |
| 2179   | Layout 1             | `8cb0fced3ca7`  |
| 2171   | Layout 1             | `8cb0fced3ca7`  |
| 2163   | Layout 1             | `8cb0fced3ca7`  |
| 2156   | Layout 1             | `8cb0fced3ca7`  |
| 2151   | Layout 1             | `8cb0fced3ca7`  |
| 2147   | Layout 1             | `8cb0fced3ca7`  |
| 2142   | Layout 1             | `8cb0fced3ca7`  |
| 2138   | Layout 1             | `8cb0fced3ca7`  |
| 2134   | Layout 1             | `8cb0fced3ca7`  |
| 2130   | Layout 1             | `8cb0fced3ca7`  |
| 2122   | Layout 1             | `8cb0fced3ca7`  |
| 2107   | Layout 1             | `8cb0fced3ca7`  |
| 2098   | Layout 1             | `8cb0fced3ca7`  |
| 2089   | Layout 1             | `8cb0fced3ca7`  |
| 2081   | Layout 1             | `8cb0fced3ca7`  |
| 2073   | Layout 1             | `8cb0fced3ca7`  |
| 2067   | Layout 1             | `8cb0fced3ca7`  |
| 2063   | Layout 1             | `8cb0fced3ca7`  |
| 2059   | Layout 1             | `8cb0fced3ca7`  |
| 2052   | Layout 1             | `8cb0fced3ca7`  |
| 2044   | Layout 1             | `8cb0fced3ca7`  |
| 2039   | Layout 1             | `8cb0fced3ca7`  |
| 2032   | Layout 1             | `8cb0fced3ca7`  |
| 2025   | Layout 1             | `8cb0fced3ca7`  |
| 2011   | Layout 1             | `8cb0fced3ca7`  |
| 2005   | Layout 1             | `8cb0fced3ca7`  |
| 2000   | Layout 1             | `8cb0fced3ca7`  |
| 1996   | Layout 1             | `8cb0fced3ca7`  |
| 1991   | Layout 1             | `8cb0fced3ca7`  |
| 1985   | Layout 1             | `8cb0fced3ca7`  |
| 1980   | Layout 1             | `8cb0fced3ca7`  |
| 1969   | Layout 1             | `8cb0fced3ca7`  |
| 1964   | Layout 1             | `8cb0fced3ca7`  |
| 1958   | Layout 1             | `8cb0fced3ca7`  |
| 1950   | Layout 1             | `8cb0fced3ca7`  |
| 1945   | Layout 1             | `8cb0fced3ca7`  |
| 1937   | Layout 1             | `8cb0fced3ca7`  |
| 1933   | Layout 1             | `8cb0fced3ca7`  |
| 1927   | Layout 1             | `8cb0fced3ca7`  |
| 1921   | Layout 1             | `8cb0fced3ca7`  |
| 1914   | Layout 1             | `8cb0fced3ca7`  |
| 1908   | Layout 1             | `8cb0fced3ca7`  |
| 1897   | Layout 1             | `8cb0fced3ca7`  |
| 1892   | Layout 1             | `8cb0fced3ca7`  |
| 1886   | Layout 1             | `8cb0fced3ca7`  |
| 1881   | Layout 1             | `8cb0fced3ca7`  |
| 1871   | Layout 1             | `8cb0fced3ca7`  |
| 1866   | Layout 1             | `8cb0fced3ca7`  |
| 1862   | Layout 1             | `8cb0fced3ca7`  |
| 1854   | Layout 1             | `8cb0fced3ca7`  |
| 1846   | Layout 1             | `8cb0fced3ca7`  |
| 1838   | Layout 1             | `8cb0fced3ca7`  |
| 1832   | Layout 1             | `8cb0fced3ca7`  |
| 1826   | Layout 1             | `8cb0fced3ca7`  |
| 1822   | Layout 1             | `8cb0fced3ca7`  |
| 1818   | Layout 1             | `8cb0fced3ca7`  |
| 1804   | Layout 1             | `8cb0fced3ca7`  |
| 1794   | Layout 1             | `8cb0fced3ca7`  |
| 1790   | Layout 1             | `8cb0fced3ca7`  |
| 1784   | Layout 1             | `8cb0fced3ca7`  |
| 1774   | Layout 1             | `8cb0fced3ca7`  |
| 1771   | Layout 1             | `8cb0fced3ca7`  |
| 1762   | Layout 1             | `8cb0fced3ca7`  |
| 1759   | Layout 1             | `8cb0fced3ca7`  |
| 1754   | Layout 1             | `8cb0fced3ca7`  |
| 1749   | Layout 1             | `8cb0fced3ca7`  |
| 1743   | Layout 1             | `8cb0fced3ca7`  |
| 1737   | Layout 1             | `8cb0fced3ca7`  |
| 1731   | Layout 1             | `8cb0fced3ca7`  |
| 1725   | Layout 1             | `8cb0fced3ca7`  |
| 1717   | Layout 1             | `8cb0fced3ca7`  |
| 1710   | Layout 1             | `8cb0fced3ca7`  |
| 1704   | Layout 1             | `8cb0fced3ca7`  |
| 1698   | Layout 1             | `8cb0fced3ca7`  |
| 1690   | Layout 1             | `8cb0fced3ca7`  |
| 1685   | Layout 1             | `8cb0fced3ca7`  |
| 1680   | Layout 1             | `8cb0fced3ca7`  |
| 1674   | Layout 1             | `8cb0fced3ca7`  |
| 1668   | Layout 1             | `8cb0fced3ca7`  |
| 1659   | Layout 1             | `8cb0fced3ca7`  |
| 1649   | Layout 1             | `8cb0fced3ca7`  |
| 1642   | Layout 1             | `8cb0fced3ca7`  |
| 1636   | Layout 1             | `8cb0fced3ca7`  |
| 1628   | Layout 1             | `8cb0fced3ca7`  |
| 1622   | Layout 1             | `8cb0fced3ca7`  |
| 1614   | Layout 1             | `8cb0fced3ca7`  |
| 1608   | Layout 1             | `8cb0fced3ca7`  |
| 1602   | Layout 1             | `8cb0fced3ca7`  |
| 1598   | Layout 1             | `8cb0fced3ca7`  |
| 1594   | Layout 1             | `8cb0fced3ca7`  |
| 1590   | Layout 1             | `8cb0fced3ca7`  |
| 1587   | Layout 1             | `8cb0fced3ca7`  |
| 1584   | Layout 1             | `8cb0fced3ca7`  |
| 1579   | Layout 1             | `8cb0fced3ca7`  |
| 1572   | Layout 1             | `8cb0fced3ca7`  |
| 1565   | Layout 1             | `8cb0fced3ca7`  |
| 1559   | Layout 1             | `8cb0fced3ca7`  |
| 1554   | Layout 1             | `8cb0fced3ca7`  |
| 1547   | Layout 1             | `8cb0fced3ca7`  |
| 1537   | Layout 1             | `8cb0fced3ca7`  |
| 1529   | Layout 1             | `8cb0fced3ca7`  |
| 1524   | Layout 1             | `8cb0fced3ca7`  |
| 1519   | Layout 1             | `8cb0fced3ca7`  |
| 1509   | Layout 1             | `8cb0fced3ca7`  |
| 1506   | Layout 1             | `8cb0fced3ca7`  |
| 1504   | Layout 1             | `8cb0fced3ca7`  |
| 1500   | Layout 1             | `8cb0fced3ca7`  |
| 1493   | Layout 1             | `8cb0fced3ca7`  |
| 1489   | Layout 1             | `8cb0fced3ca7`  |
| 1485   | Layout 1             | `8cb0fced3ca7`  |
| 1481   | Layout 1             | `8cb0fced3ca7`  |
| 1474   | Layout 1             | `8cb0fced3ca7`  |
| 1466   | Layout 1             | `8cb0fced3ca7`  |
| 1462   | Layout 1             | `8cb0fced3ca7`  |
| 1459   | Layout 1             | `8cb0fced3ca7`  |
| 1453   | Layout 1             | `8cb0fced3ca7`  |
| 1450   | Layout 1             | `8cb0fced3ca7`  |
| 1445   | Layout 1             | `8cb0fced3ca7`  |
| 1439   | Layout 1             | `8cb0fced3ca7`  |
| 1433   | Layout 1             | `8cb0fced3ca7`  |
| 1430   | Layout 1             | `8cb0fced3ca7`  |
| 1426   | Layout 1             | `8cb0fced3ca7`  |
| 1421   | Layout 1             | `8cb0fced3ca7`  |
| 1417   | Layout 1             | `8cb0fced3ca7`  |
| 1416   | Layout 1             | `8cb0fced3ca7`  |
| 1409   | Layout 1             | `8cb0fced3ca7`  |
| 1405   | Layout 1             | `8cb0fced3ca7`  |
| 1401   | Layout 1             | `8cb0fced3ca7`  |
| 1396   | Layout 1             | `8cb0fced3ca7`  |
| 1391   | Layout 1             | `8cb0fced3ca7`  |
| 1390   | Layout 1             | `8cb0fced3ca7`  |
| 1386   | Layout 1             | `8cb0fced3ca7`  |
| 1381   | Layout 1             | `8cb0fced3ca7`  |
| 1379   | Layout 1             | `8cb0fced3ca7`  |
| 1372   | Layout 1             | `8cb0fced3ca7`  |
| 1366   | Layout 1             | `8cb0fced3ca7`  |
| 1364   | Layout 1             | `8cb0fced3ca7`  |
| 1363   | Layout 1             | `8cb0fced3ca7`  |
| 1360   | Layout 1             | `8cb0fced3ca7`  |
| 1358   | Layout 1             | `8cb0fced3ca7`  |
| 1355   | Layout 1             | `8cb0fced3ca7`  |
| 1351   | Layout 1             | `8cb0fced3ca7`  |
| 1348   | Layout 1             | `8cb0fced3ca7`  |
| 1346   | Layout 1             | `8cb0fced3ca7`  |
| 1341   | No documented layout | `8cb0fced3ca7`  |
| 1340   | No documented layout | `8cb0fced3ca7`  |
| 1338   | No documented layout | `8cb0fced3ca7`  |
| 1335   | No documented layout | `8cb0fced3ca7`  |
| 1333   | No documented layout | `8cb0fced3ca7`  |
| 1329   | No documented layout | `8cb0fced3ca7`  |
| 1327   | No documented layout | `8cb0fced3ca7`  |
| 1324   | No documented layout | `8cb0fced3ca7`  |
| 1321   | No documented layout | `8cb0fced3ca7`  |
| 1319   | No documented layout | `8cb0fced3ca7`  |
| 1318   | No documented layout | `8cb0fced3ca7`  |
| 1316   | No documented layout | `8cb0fced3ca7`  |
| 1313   | No documented layout | `8cb0fced3ca7`  |
| 1311   | No documented layout | `8cb0fced3ca7`  |
| 1309   | No documented layout | `8cb0fced3ca7`  |
| 1304   | No documented layout | `8cb0fced3ca7`  |
| 1292   | No documented layout | `8cb0fced3ca7`  |
| 1286   | No documented layout | `8cb0fced3ca7`  |
| 1280   | No documented layout | `8cb0fced3ca7`  |
| 1276   | No file              | `8cb0fced3ca7`  |
| 1267   | No file              | `8cb0fced3ca7`  |
| 1261   | No file              | `8cb0fced3ca7`  |
| 1256   | No file              | `8cb0fced3ca7`  |
| 1250   | No file              | `8cb0fced3ca7`  |
| 1246   | No file              | `8cb0fced3ca7`  |
| 1239   | No file              | `8cb0fced3ca7`  |
| 1230   | No file              | `8cb0fced3ca7`  |
| 1226   | No file              | `8cb0fced3ca7`  |
| 1220   | No file              | `8cb0fced3ca7`  |
| 1217   | No file              | `8cb0fced3ca7`  |
| 1211   | No file              | `8cb0fced3ca7`  |
| 1210   | No file              | `8cb0fced3ca7`  |
| 1208   | No file              | `8cb0fced3ca7`  |
| 1203   | No file              | `8cb0fced3ca7`  |
| 1197   | No file              | `8cb0fced3ca7`  |
| 1194   | No file              | `8cb0fced3ca7`  |
| 1192   | No file              | `8cb0fced3ca7`  |
| 1187   | No file              | `8cb0fced3ca7`  |
| 1183   | No file              | `8cb0fced3ca7`  |
| 1177   | No file              | `8cb0fced3ca7`  |
| 1173   | No file              | `8cb0fced3ca7`  |
| 1167   | No file              | `8cb0fced3ca7`  |
| 1164   | No file              | `8cb0fced3ca7`  |
| 1156   | No file              | `8cb0fced3ca7`  |
| 1149   | No file              | `8cb0fced3ca7`  |
| 1144   | No file              | `8cb0fced3ca7`  |
| 1137   | No file              | `8cb0fced3ca7`  |
| 1132   | No file              | `8cb0fced3ca7`  |
| 1127   | No file              | `8cb0fced3ca7`  |
| 1122   | No file              | `8cb0fced3ca7`  |
| 1118   | No file              | `8cb0fced3ca7`  |
| 1114   | No file              | `8cb0fced3ca7`  |
| 1109   | No file              | `8cb0fced3ca7`  |
| 1102   | No file              | `8cb0fced3ca7`  |
| 1096   | No file              | `8cb0fced3ca7`  |
| 1088   | No file              | `8cb0fced3ca7`  |
| 1081   | No file              | `8cb0fced3ca7`  |
| 1076   | No file              | `8cb0fced3ca7`  |
| 1069   | No file              | `8cb0fced3ca7`  |
| 1064   | No file              | `8cb0fced3ca7`  |
| 1058   | No file              | `8cb0fced3ca7`  |
| 1051   | No file              | `8cb0fced3ca7`  |
| 1044   | No file              | `8cb0fced3ca7`  |
| 1036   | No file              | `8cb0fced3ca7`  |
| 1026   | No file              | `8cb0fced3ca7`  |
| 1016   | No file              | `8cb0fced3ca7`  |
| 1009   | No file              | `8cb0fced3ca7`  |
| 1005   | No file              | `8cb0fced3ca7`  |
| 1000   | No file              | `8cb0fced3ca7`  |
| 998    | No file              | `8cb0fced3ca7`  |
| 990    | No file              | `8cb0fced3ca7`  |
| 979    | No file              | `8cb0fced3ca7`  |
| 972    | No file              | `8cb0fced3ca7`  |
| 963    | No file              | `8cb0fced3ca7`  |
| 955    | No file              | `8cb0fced3ca7`  |
| 946    | No file              | `8cb0fced3ca7`  |
| 938    | No file              | `8cb0fced3ca7`  |
| 927    | No file              | `8cb0fced3ca7`  |
| 911    | No file              | `8cb0fced3ca7`  |
| 904    | No file              | `8cb0fced3ca7`  |
| 899    | No file              | `8cb0fced3ca7`  |
| 894    | No file              | `8cb0fced3ca7`  |
| 885    | No file              | `8cb0fced3ca7`  |
| 879    | No file              | `8cb0fced3ca7`  |
| 872    | No file              | `8cb0fced3ca7`  |
| 864    | No file              | `8cb0fced3ca7`  |
| 855    | No file              | `8cb0fced3ca7`  |
| 853    | No file              | `8cb0fced3ca7`  |
| 845    | No file              | `8cb0fced3ca7`  |
| 837    | No file              | `8cb0fced3ca7`  |
| 829    | No file              | `8cb0fced3ca7`  |
| 822    | No file              | `8cb0fced3ca7`  |
| 814    | No file              | `8cb0fced3ca7`  |
| 805    | No file              | `8cb0fced3ca7`  |
| 794    | No file              | `8cb0fced3ca7`  |
| 787    | No file              | `8cb0fced3ca7`  |
| 780    | No file              | `8cb0fced3ca7`  |
| 771    | No file              | `8cb0fced3ca7`  |
| 760    | No file              | `8cb0fced3ca7`  |
| 748    | No file              | `8cb0fced3ca7`  |
| 741    | No file              | `8cb0fced3ca7`  |
| 736    | No file              | `8cb0fced3ca7`  |
| 731    | No file              | `8cb0fced3ca7`  |
| 723    | No file              | `8cb0fced3ca7`  |
| 711    | No file              | `8cb0fced3ca7`  |
| 707    | No file              | `8cb0fced3ca7`  |
| 697    | No file              | `8cb0fced3ca7`  |
| 689    | No file              | `8cb0fced3ca7`  |
| 683    | No file              | `8cb0fced3ca7`  |
| 678    | No file              | `8cb0fced3ca7`  |
| 670    | No file              | `8cb0fced3ca7`  |
| 661    | No file              | `8cb0fced3ca7`  |
| 656    | No file              | `8cb0fced3ca7`  |
| 652    | No file              | `8cb0fced3ca7`  |
| 643    | No file              | `8cb0fced3ca7`  |
| 637    | No file              | `8cb0fced3ca7`  |
| 630    | No file              | `8cb0fced3ca7`  |
| 627    | No file              | `8cb0fced3ca7`  |
| 621    | No file              | `8cb0fced3ca7`  |
| 617    | No file              | `8cb0fced3ca7`  |
| 615    | No file              | `8cb0fced3ca7`  |
| 606    | No file              | `8cb0fced3ca7`  |
| 599    | No file              | `8cb0fced3ca7`  |
| 592    | No file              | `8cb0fced3ca7`  |
| 586    | No file              | `8cb0fced3ca7`  |
| 577    | No file              | `8cb0fced3ca7`  |
| 569    | No file              | `8cb0fced3ca7`  |
| 561    | No file              | `8cb0fced3ca7`  |
| 554    | No file              | `8cb0fced3ca7`  |
| 542    | No file              | `8cb0fced3ca7`  |
| 532    | No file              | `8cb0fced3ca7`  |
| 531    | No file              | `8cb0fced3ca7`  |
| 526    | No file              | `8cb0fced3ca7`  |
| 521    | No file              | `8cb0fced3ca7`  |
| 517    | No file              | `8cb0fced3ca7`  |
| 510    | No file              | `8cb0fced3ca7`  |
| 508    | No file              | `8cb0fced3ca7`  |
| 504    | No file              | `8cb0fced3ca7`  |
| 497    | No file              | `8cb0fced3ca7`  |
| 491    | No file              | `8cb0fced3ca7`  |
| 485    | No file              | `8cb0fced3ca7`  |
| 478    | No file              | `8cb0fced3ca7`  |
| 472    | No file              | `8cb0fced3ca7`  |
| 466    | No file              | `8cb0fced3ca7`  |
| 457    | No file              | `8cb0fced3ca7`  |
| 452    | No file              | `8cb0fced3ca7`  |
| 449    | No file              | `8cb0fced3ca7`  |
| 435    | No file              | `8cb0fced3ca7`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                          |
| ---------------------------- | -------- | ----------------------------------------------------------------------------- |
| `innstaticstatusoffset.dbss` | Optional | `inn_key -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `houseinfo.bss`              | Optional | The node house rows, for the House link and the Town column                    |
| `guildhouseinfo.dbss`        | Optional | The guild house rows, for the House link and the Town column                   |
| `languagedata_en.loc`        | Optional | House names (type 6) and town names (type 17)                                  |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the entries of `room_keys`, which are character keys, to
u32.

### File Layout

| Offset  | Type       | Field | Notes                                  |
| ------- | ---------- | ----- | -------------------------------------- |
| `+0x00` | u32        | count | Number of inns; `1` on clients 1784 and 3482 |
| `+0x04` | Row[count] | rows  | See Row                                |

With one inn the file is `4 + 6 + 4 * room_count` bytes.

### Row (variable: 6 bytes + room keys)

| Offset  | Type            | Field      | Notes                                                                    |
| ------- | --------------- | ---------- | ------------------------------------------------------------------------ |
| `+0x00` | u16             | inn_key    | Row key; `1`                                                              |
| `+0x02` | u32             | room_count | Number of `room_keys`                                                     |
| `+0x06` | u32[room_count] | room_keys  | House characters, `characterstatic.dbss` keys; each key once             |

### `innstaticstatusoffset.dbss`

Bare offset table into `innstaticstatus.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                   |
| ------- | ----------------- | ----- | --------------------------------------- |
| `+0x00` | u32               | count | Equals the `innstaticstatus.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                          |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                    |
| ------- | ---- | ----------- | -------------------------------------------------------- |
| `+0x00` | u16  | inn_key     | Key of the row it points at                              |
| `+0x02` | u32  | data_offset | Row start + 2, at `room_count`                           |
| `+0x06` | u32  | data_size   | The row less its key: `4 + 4 * room_count` |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`.

## Layout 1

The entries of `room_keys` are u16, and the index `data_size` is `4 + 2 *
room_count`.

### Row (variable: 6 bytes + room keys)

| Offset  | Type            | Field      | Notes                                                                    |
| ------- | --------------- | ---------- | ------------------------------------------------------------------------ |
| `+0x00` | u16             | inn_key | |
| `+0x02` | u32             | room_count | |
| `+0x06` | u16[room_count] | room_keys | |

## Field Names

No sheet of the version 1784 server datasheets is named after the file. The
2016 `gc::InnStaticStatus` holds one member, `_innRoomList`, a list of
`CharacterStaticStatus` pointers, and `gc::InnStaticStatusManager` keys the
inns by a u16; so the list is `room_keys` and the key `inn_key`. Every key
of the list resolves to a house name (LOC type 6).

## Notes

- On client 3482 the 865 rooms are the 823 node houses of
  [`houseinfo.bss`](../bss/houseinfo_bss.md), the 23 guild houses of
  [`guildhouseinfo.dbss`](guildhouseinfo_dbss.md), Grána (`3520`) and
  O'draxxia (`3806`) Guild Houses and the 17 villas `3371` to `3387`
  (Kunid's Villa to Oberin's Villa).
- The list opens with `3121` (Valencia 15-1, 1F) and the Calpheon slum
  houses `2410`, `2415`, `2420`. [`householdlist.bss`](../bss/householdlist_bss.md)
  holds the same keys in another order.
- The house Lua asks `isInnRoom()` of a house's object static status
  (`panel_housing.luac`, `panel_window_installationmode_house_renew.luac`
  and 12 more), next to `isFixedHouse()` and `isMansionLand()`. The decompiled
  version 1784 server code has the transactions `TrRentInnRoomReq` and
  `TrUpdateExpiredInnRoomReq`. The view shows one row per room, with a link
  to the room's `houseinfo.bss` or `guildhouseinfo.dbss` row.

## Open Questions

### What Makes a House an Inn Room

`isInnRoom()` reads as a flag that sets a house apart, yet the one inn
lists every house character. Whether `isInnRoom()` reads this list, and
what a rentable inn room is in game, is open.
