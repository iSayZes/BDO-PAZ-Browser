# `servantinteraction.dbss` Format

## Purpose

Which horse interactions (Horse Communion) each servant offers: one record
per servant character with a cooldown and a list of
[servantbuff.dbss](servantbuff_dbss.md) keys. On client 3474 the file has
311 records, and every one holds cooldown 1,200,000 and the buff keys 1, 2
and 3.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes  | Records        | Row bytes |
| ------ | -------------- | ------------------------------- | ------ | -------------- | --------- |
| 3      | 3561 and later | `servantinteraction.dbss`       | 11,200 | 311 Record     | 36        |
| 3      | 3561 and later | `servantinteractionoffset.dbss` | 3,736  | 311 Offset Row | 12        |
| 2      | 3464 to 3537   | `servantinteraction.dbss`       | 9,956  | 311 Record     | 32        |
| 2      | 3464 to 3537   | `servantinteractionoffset.dbss` | 3,114  | 311 Offset Row | 10        |
| 1      | 1346 to 3458   | `servantinteraction.dbss`       | 8,090  | 311 Record     | 26        |
| 1      | 1346 to 3458   | `servantinteractionoffset.dbss` | 3,114  | 311 Offset Row | 10        |

| Layout | File                            | Known             | Unknown    |
| ------ | ------------------------------- | ----------------- | ---------- |
| 3      | `servantinteraction.dbss`       | 11,200 B (100.0%) | 0 B (0.0%) |
| 3      | `servantinteractionoffset.dbss` | 3,736 B (100.0%)  | 0 B (0.0%) |
| 2      | `servantinteraction.dbss`       | 9,956 B (100.0%)  | 0 B (0.0%) |
| 2      | `servantinteractionoffset.dbss` | 3,114 B (100.0%)  | 0 B (0.0%) |
| 1      | `servantinteraction.dbss`       | 8,090 B (100.0%)  | 0 B (0.0%) |
| 1      | `servantinteractionoffset.dbss` | 3,114 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `0f18ff8ea717`  |
| 3561   | Layout 3             | `0f18ff8ea717`  |
| 3537   | Layout 2             | `0f18ff8ea717`  |
| 3483   | Layout 2             | `0f18ff8ea717`  |
| 3482   | Layout 2             | `0f18ff8ea717`  |
| 3474   | Layout 2             | `0f18ff8ea717`  |
| 3473   | Layout 2             | `0f18ff8ea717`  |
| 3464   | Layout 2             | `0f18ff8ea717`  |
| 3458   | Layout 1             | `0f18ff8ea717`  |
| 3454   | Layout 1             | `0f18ff8ea717`  |
| 3444   | Layout 1             | `0f18ff8ea717`  |
| 3435   | Layout 1             | `0f18ff8ea717`  |
| 3426   | Layout 1             | `0f18ff8ea717`  |
| 3418   | Layout 1             | `0f18ff8ea717`  |
| 3412   | Layout 1             | `0f18ff8ea717`  |
| 3402   | Layout 1             | `0f18ff8ea717`  |
| 3396   | Layout 1             | `0f18ff8ea717`  |
| 3387   | Layout 1             | `0f18ff8ea717`  |
| 3381   | Layout 1             | `0f18ff8ea717`  |
| 3373   | Layout 1             | `0f18ff8ea717`  |
| 3364   | Layout 1             | `0f18ff8ea717`  |
| 3356   | Layout 1             | `0f18ff8ea717`  |
| 3349   | Layout 1             | `0f18ff8ea717`  |
| 3342   | Layout 1             | `0f18ff8ea717`  |
| 3335   | Layout 1             | `0f18ff8ea717`  |
| 3326   | Layout 1             | `0f18ff8ea717`  |
| 3321   | Layout 1             | `0f18ff8ea717`  |
| 3314   | Layout 1             | `0f18ff8ea717`  |
| 3303   | Layout 1             | `0f18ff8ea717`  |
| 3302   | Layout 1             | `0f18ff8ea717`  |
| 3293   | Layout 1             | `0f18ff8ea717`  |
| 3283   | Layout 1             | `0f18ff8ea717`  |
| 3275   | Layout 1             | `0f18ff8ea717`  |
| 3267   | Layout 1             | `0f18ff8ea717`  |
| 3258   | Layout 1             | `0f18ff8ea717`  |
| 3251   | Layout 1             | `0f18ff8ea717`  |
| 3242   | Layout 1             | `0f18ff8ea717`  |
| 3235   | Layout 1             | `0f18ff8ea717`  |
| 3229   | Layout 1             | `0f18ff8ea717`  |
| 3212   | Layout 1             | `0f18ff8ea717`  |
| 3203   | Layout 1             | `0f18ff8ea717`  |
| 3193   | Layout 1             | `0f18ff8ea717`  |
| 3186   | Layout 1             | `0f18ff8ea717`  |
| 3177   | Layout 1             | `0f18ff8ea717`  |
| 3169   | Layout 1             | `0f18ff8ea717`  |
| 3158   | Layout 1             | `0f18ff8ea717`  |
| 3151   | Layout 1             | `0f18ff8ea717`  |
| 3144   | Layout 1             | `0f18ff8ea717`  |
| 3133   | Layout 1             | `0f18ff8ea717`  |
| 3125   | Layout 1             | `0f18ff8ea717`  |
| 3118   | Layout 1             | `0f18ff8ea717`  |
| 3111   | Layout 1             | `0f18ff8ea717`  |
| 3103   | Layout 1             | `0f18ff8ea717`  |
| 3095   | Layout 1             | `0f18ff8ea717`  |
| 3086   | Layout 1             | `0f18ff8ea717`  |
| 3072   | Layout 1             | `0f18ff8ea717`  |
| 3062   | Layout 1             | `0f18ff8ea717`  |
| 3052   | Layout 1             | `0f18ff8ea717`  |
| 3045   | Layout 1             | `0f18ff8ea717`  |
| 3037   | Layout 1             | `0f18ff8ea717`  |
| 3030   | Layout 1             | `0f18ff8ea717`  |
| 3021   | Layout 1             | `0f18ff8ea717`  |
| 3012   | Layout 1             | `0f18ff8ea717`  |
| 3002   | Layout 1             | `0f18ff8ea717`  |
| 2995   | Layout 1             | `0f18ff8ea717`  |
| 2987   | Layout 1             | `0f18ff8ea717`  |
| 2978   | Layout 1             | `0f18ff8ea717`  |
| 2970   | Layout 1             | `0f18ff8ea717`  |
| 2959   | Layout 1             | `0f18ff8ea717`  |
| 2951   | Layout 1             | `0f18ff8ea717`  |
| 2942   | Layout 1             | `0f18ff8ea717`  |
| 2935   | Layout 1             | `0f18ff8ea717`  |
| 2932   | Layout 1             | `0f18ff8ea717`  |
| 2923   | Layout 1             | `0f18ff8ea717`  |
| 2919   | Layout 1             | `0f18ff8ea717`  |
| 2907   | Layout 1             | `0f18ff8ea717`  |
| 2900   | Layout 1             | `0f18ff8ea717`  |
| 2891   | Layout 1             | `0f18ff8ea717`  |
| 2882   | Layout 1             | `0f18ff8ea717`  |
| 2872   | Layout 1             | `0f18ff8ea717`  |
| 2863   | Layout 1             | `0f18ff8ea717`  |
| 2855   | Layout 1             | `0f18ff8ea717`  |
| 2849   | Layout 1             | `0f18ff8ea717`  |
| 2844   | Layout 1             | `0f18ff8ea717`  |
| 2834   | Layout 1             | `0f18ff8ea717`  |
| 2825   | Layout 1             | `0f18ff8ea717`  |
| 2819   | Layout 1             | `0f18ff8ea717`  |
| 2811   | Layout 1             | `0f18ff8ea717`  |
| 2803   | Layout 1             | `0f18ff8ea717`  |
| 2794   | Layout 1             | `0f18ff8ea717`  |
| 2783   | Layout 1             | `0f18ff8ea717`  |
| 2774   | Layout 1             | `0f18ff8ea717`  |
| 2765   | Layout 1             | `0f18ff8ea717`  |
| 2756   | Layout 1             | `0f18ff8ea717`  |
| 2750   | Layout 1             | `0f18ff8ea717`  |
| 2743   | Layout 1             | `0f18ff8ea717`  |
| 2736   | Layout 1             | `0f18ff8ea717`  |
| 2726   | Layout 1             | `0f18ff8ea717`  |
| 2717   | Layout 1             | `0f18ff8ea717`  |
| 2709   | Layout 1             | `0f18ff8ea717`  |
| 2703   | Layout 1             | `0f18ff8ea717`  |
| 2695   | Layout 1             | `0f18ff8ea717`  |
| 2684   | Layout 1             | `0f18ff8ea717`  |
| 2672   | Layout 1             | `0f18ff8ea717`  |
| 2665   | Layout 1             | `0f18ff8ea717`  |
| 2657   | Layout 1             | `0f18ff8ea717`  |
| 2649   | Layout 1             | `0f18ff8ea717`  |
| 2644   | Layout 1             | `0f18ff8ea717`  |
| 2637   | Layout 1             | `0f18ff8ea717`  |
| 2629   | Layout 1             | `0f18ff8ea717`  |
| 2619   | Layout 1             | `0f18ff8ea717`  |
| 2612   | Layout 1             | `0f18ff8ea717`  |
| 2606   | Layout 1             | `0f18ff8ea717`  |
| 2602   | Layout 1             | `0f18ff8ea717`  |
| 2601   | Layout 1             | `0f18ff8ea717`  |
| 2592   | Layout 1             | `0f18ff8ea717`  |
| 2583   | Layout 1             | `0f18ff8ea717`  |
| 2575   | Layout 1             | `0f18ff8ea717`  |
| 2567   | Layout 1             | `0f18ff8ea717`  |
| 2560   | Layout 1             | `0f18ff8ea717`  |
| 2553   | Layout 1             | `0f18ff8ea717`  |
| 2545   | Layout 1             | `0f18ff8ea717`  |
| 2538   | Layout 1             | `0f18ff8ea717`  |
| 2529   | Layout 1             | `0f18ff8ea717`  |
| 2519   | Layout 1             | `0f18ff8ea717`  |
| 2513   | Layout 1             | `0f18ff8ea717`  |
| 2510   | Layout 1             | `0f18ff8ea717`  |
| 2507   | Layout 1             | `0f18ff8ea717`  |
| 2503   | Layout 1             | `0f18ff8ea717`  |
| 2498   | Layout 1             | `0f18ff8ea717`  |
| 2492   | Layout 1             | `0f18ff8ea717`  |
| 2487   | Layout 1             | `0f18ff8ea717`  |
| 2480   | Layout 1             | `0f18ff8ea717`  |
| 2474   | Layout 1             | `0f18ff8ea717`  |
| 2468   | Layout 1             | `0f18ff8ea717`  |
| 2460   | Layout 1             | `0f18ff8ea717`  |
| 2453   | Layout 1             | `0f18ff8ea717`  |
| 2444   | Layout 1             | `0f18ff8ea717`  |
| 2438   | Layout 1             | `0f18ff8ea717`  |
| 2434   | Layout 1             | `0f18ff8ea717`  |
| 2429   | Layout 1             | `0f18ff8ea717`  |
| 2421   | Layout 1             | `0f18ff8ea717`  |
| 2414   | Layout 1             | `0f18ff8ea717`  |
| 2407   | Layout 1             | `0f18ff8ea717`  |
| 2401   | Layout 1             | `0f18ff8ea717`  |
| 2397   | Layout 1             | `0f18ff8ea717`  |
| 2393   | Layout 1             | `0f18ff8ea717`  |
| 2384   | Layout 1             | `0f18ff8ea717`  |
| 2378   | Layout 1             | `0f18ff8ea717`  |
| 2372   | Layout 1             | `0f18ff8ea717`  |
| 2358   | Layout 1             | `0f18ff8ea717`  |
| 2352   | Layout 1             | `0f18ff8ea717`  |
| 2347   | Layout 1             | `0f18ff8ea717`  |
| 2343   | Layout 1             | `0f18ff8ea717`  |
| 2335   | Layout 1             | `0f18ff8ea717`  |
| 2327   | Layout 1             | `0f18ff8ea717`  |
| 2324   | Layout 1             | `0f18ff8ea717`  |
| 2319   | Layout 1             | `0f18ff8ea717`  |
| 2313   | Layout 1             | `0f18ff8ea717`  |
| 2308   | Layout 1             | `0f18ff8ea717`  |
| 2302   | Layout 1             | `0f18ff8ea717`  |
| 2295   | Layout 1             | `0f18ff8ea717`  |
| 2290   | Layout 1             | `0f18ff8ea717`  |
| 2284   | Layout 1             | `0f18ff8ea717`  |
| 2276   | Layout 1             | `0f18ff8ea717`  |
| 2269   | Layout 1             | `0f18ff8ea717`  |
| 2259   | Layout 1             | `0f18ff8ea717`  |
| 2250   | Layout 1             | `0f18ff8ea717`  |
| 2243   | Layout 1             | `0f18ff8ea717`  |
| 2235   | Layout 1             | `0f18ff8ea717`  |
| 2229   | Layout 1             | `0f18ff8ea717`  |
| 2224   | Layout 1             | `0f18ff8ea717`  |
| 2218   | Layout 1             | `0f18ff8ea717`  |
| 2215   | Layout 1             | `0f18ff8ea717`  |
| 2207   | Layout 1             | `0f18ff8ea717`  |
| 2203   | Layout 1             | `0f18ff8ea717`  |
| 2196   | Layout 1             | `0f18ff8ea717`  |
| 2192   | Layout 1             | `0f18ff8ea717`  |
| 2189   | Layout 1             | `0f18ff8ea717`  |
| 2183   | Layout 1             | `0f18ff8ea717`  |
| 2179   | Layout 1             | `0f18ff8ea717`  |
| 2171   | Layout 1             | `0f18ff8ea717`  |
| 2163   | Layout 1             | `0f18ff8ea717`  |
| 2156   | Layout 1             | `0f18ff8ea717`  |
| 2151   | Layout 1             | `0f18ff8ea717`  |
| 2147   | Layout 1             | `0f18ff8ea717`  |
| 2142   | Layout 1             | `0f18ff8ea717`  |
| 2138   | Layout 1             | `0f18ff8ea717`  |
| 2134   | Layout 1             | `0f18ff8ea717`  |
| 2130   | Layout 1             | `0f18ff8ea717`  |
| 2122   | Layout 1             | `0f18ff8ea717`  |
| 2107   | Layout 1             | `0f18ff8ea717`  |
| 2098   | Layout 1             | `0f18ff8ea717`  |
| 2089   | Layout 1             | `0f18ff8ea717`  |
| 2081   | Layout 1             | `0f18ff8ea717`  |
| 2073   | Layout 1             | `0f18ff8ea717`  |
| 2067   | Layout 1             | `0f18ff8ea717`  |
| 2063   | Layout 1             | `0f18ff8ea717`  |
| 2059   | Layout 1             | `0f18ff8ea717`  |
| 2052   | Layout 1             | `0f18ff8ea717`  |
| 2044   | Layout 1             | `0f18ff8ea717`  |
| 2039   | Layout 1             | `0f18ff8ea717`  |
| 2032   | Layout 1             | `0f18ff8ea717`  |
| 2025   | Layout 1             | `0f18ff8ea717`  |
| 2011   | Layout 1             | `0f18ff8ea717`  |
| 2005   | Layout 1             | `0f18ff8ea717`  |
| 2000   | Layout 1             | `0f18ff8ea717`  |
| 1996   | Layout 1             | `0f18ff8ea717`  |
| 1991   | Layout 1             | `0f18ff8ea717`  |
| 1985   | Layout 1             | `0f18ff8ea717`  |
| 1980   | Layout 1             | `0f18ff8ea717`  |
| 1969   | Layout 1             | `0f18ff8ea717`  |
| 1964   | Layout 1             | `0f18ff8ea717`  |
| 1958   | Layout 1             | `0f18ff8ea717`  |
| 1950   | Layout 1             | `0f18ff8ea717`  |
| 1945   | Layout 1             | `0f18ff8ea717`  |
| 1937   | Layout 1             | `0f18ff8ea717`  |
| 1933   | Layout 1             | `0f18ff8ea717`  |
| 1927   | Layout 1             | `0f18ff8ea717`  |
| 1921   | Layout 1             | `0f18ff8ea717`  |
| 1914   | Layout 1             | `0f18ff8ea717`  |
| 1908   | Layout 1             | `0f18ff8ea717`  |
| 1897   | Layout 1             | `0f18ff8ea717`  |
| 1892   | Layout 1             | `0f18ff8ea717`  |
| 1886   | Layout 1             | `0f18ff8ea717`  |
| 1881   | Layout 1             | `0f18ff8ea717`  |
| 1871   | Layout 1             | `0f18ff8ea717`  |
| 1866   | Layout 1             | `0f18ff8ea717`  |
| 1862   | Layout 1             | `0f18ff8ea717`  |
| 1854   | Layout 1             | `0f18ff8ea717`  |
| 1846   | Layout 1             | `0f18ff8ea717`  |
| 1838   | Layout 1             | `0f18ff8ea717`  |
| 1832   | Layout 1             | `0f18ff8ea717`  |
| 1826   | Layout 1             | `0f18ff8ea717`  |
| 1822   | Layout 1             | `0f18ff8ea717`  |
| 1818   | Layout 1             | `0f18ff8ea717`  |
| 1804   | Layout 1             | `0f18ff8ea717`  |
| 1794   | Layout 1             | `0f18ff8ea717`  |
| 1790   | Layout 1             | `0f18ff8ea717`  |
| 1784   | Layout 1             | `0f18ff8ea717`  |
| 1774   | Layout 1             | `0f18ff8ea717`  |
| 1771   | Layout 1             | `0f18ff8ea717`  |
| 1762   | Layout 1             | `0f18ff8ea717`  |
| 1759   | Layout 1             | `0f18ff8ea717`  |
| 1754   | Layout 1             | `0f18ff8ea717`  |
| 1749   | Layout 1             | `0f18ff8ea717`  |
| 1743   | Layout 1             | `0f18ff8ea717`  |
| 1737   | Layout 1             | `0f18ff8ea717`  |
| 1731   | Layout 1             | `0f18ff8ea717`  |
| 1725   | Layout 1             | `0f18ff8ea717`  |
| 1717   | Layout 1             | `0f18ff8ea717`  |
| 1710   | Layout 1             | `0f18ff8ea717`  |
| 1704   | Layout 1             | `0f18ff8ea717`  |
| 1698   | Layout 1             | `0f18ff8ea717`  |
| 1690   | Layout 1             | `0f18ff8ea717`  |
| 1685   | Layout 1             | `0f18ff8ea717`  |
| 1680   | Layout 1             | `0f18ff8ea717`  |
| 1674   | Layout 1             | `0f18ff8ea717`  |
| 1668   | Layout 1             | `0f18ff8ea717`  |
| 1659   | Layout 1             | `0f18ff8ea717`  |
| 1649   | Layout 1             | `0f18ff8ea717`  |
| 1642   | Layout 1             | `0f18ff8ea717`  |
| 1636   | Layout 1             | `0f18ff8ea717`  |
| 1628   | Layout 1             | `0f18ff8ea717`  |
| 1622   | Layout 1             | `0f18ff8ea717`  |
| 1614   | Layout 1             | `0f18ff8ea717`  |
| 1608   | Layout 1             | `0f18ff8ea717`  |
| 1602   | Layout 1             | `0f18ff8ea717`  |
| 1598   | Layout 1             | `0f18ff8ea717`  |
| 1594   | Layout 1             | `0f18ff8ea717`  |
| 1590   | Layout 1             | `0f18ff8ea717`  |
| 1587   | Layout 1             | `0f18ff8ea717`  |
| 1584   | Layout 1             | `0f18ff8ea717`  |
| 1579   | Layout 1             | `0f18ff8ea717`  |
| 1572   | Layout 1             | `0f18ff8ea717`  |
| 1565   | Layout 1             | `0f18ff8ea717`  |
| 1559   | Layout 1             | `0f18ff8ea717`  |
| 1554   | Layout 1             | `0f18ff8ea717`  |
| 1547   | Layout 1             | `0f18ff8ea717`  |
| 1537   | Layout 1             | `0f18ff8ea717`  |
| 1529   | Layout 1             | `0f18ff8ea717`  |
| 1524   | Layout 1             | `0f18ff8ea717`  |
| 1519   | Layout 1             | `0f18ff8ea717`  |
| 1509   | Layout 1             | `0f18ff8ea717`  |
| 1506   | Layout 1             | `0f18ff8ea717`  |
| 1504   | Layout 1             | `0f18ff8ea717`  |
| 1500   | Layout 1             | `0f18ff8ea717`  |
| 1493   | Layout 1             | `0f18ff8ea717`  |
| 1489   | Layout 1             | `0f18ff8ea717`  |
| 1485   | Layout 1             | `0f18ff8ea717`  |
| 1481   | Layout 1             | `0f18ff8ea717`  |
| 1474   | Layout 1             | `0f18ff8ea717`  |
| 1466   | Layout 1             | `0f18ff8ea717`  |
| 1462   | Layout 1             | `0f18ff8ea717`  |
| 1459   | Layout 1             | `0f18ff8ea717`  |
| 1453   | Layout 1             | `0f18ff8ea717`  |
| 1450   | Layout 1             | `0f18ff8ea717`  |
| 1445   | Layout 1             | `0f18ff8ea717`  |
| 1439   | Layout 1             | `0f18ff8ea717`  |
| 1433   | Layout 1             | `0f18ff8ea717`  |
| 1430   | Layout 1             | `0f18ff8ea717`  |
| 1426   | Layout 1             | `0f18ff8ea717`  |
| 1421   | Layout 1             | `0f18ff8ea717`  |
| 1417   | Layout 1             | `0f18ff8ea717`  |
| 1416   | Layout 1             | `0f18ff8ea717`  |
| 1409   | Layout 1             | `0f18ff8ea717`  |
| 1405   | Layout 1             | `0f18ff8ea717`  |
| 1401   | Layout 1             | `0f18ff8ea717`  |
| 1396   | Layout 1             | `0f18ff8ea717`  |
| 1391   | Layout 1             | `0f18ff8ea717`  |
| 1390   | Layout 1             | `0f18ff8ea717`  |
| 1386   | Layout 1             | `0f18ff8ea717`  |
| 1381   | Layout 1             | `0f18ff8ea717`  |
| 1379   | Layout 1             | `0f18ff8ea717`  |
| 1372   | Layout 1             | `0f18ff8ea717`  |
| 1366   | Layout 1             | `0f18ff8ea717`  |
| 1364   | Layout 1             | `0f18ff8ea717`  |
| 1363   | Layout 1             | `0f18ff8ea717`  |
| 1360   | Layout 1             | `0f18ff8ea717`  |
| 1358   | Layout 1             | `0f18ff8ea717`  |
| 1355   | Layout 1             | `0f18ff8ea717`  |
| 1351   | Layout 1             | `0f18ff8ea717`  |
| 1348   | Layout 1             | `0f18ff8ea717`  |
| 1346   | Layout 1             | `0f18ff8ea717`  |
| 1341   | No documented layout | `0f18ff8ea717`  |
| 1340   | No documented layout | `0f18ff8ea717`  |
| 1338   | No documented layout | `0f18ff8ea717`  |
| 1335   | No documented layout | `0f18ff8ea717`  |
| 1333   | No documented layout | `0f18ff8ea717`  |
| 1329   | No documented layout | `0f18ff8ea717`  |
| 1327   | No documented layout | `0f18ff8ea717`  |
| 1324   | No documented layout | `0f18ff8ea717`  |
| 1321   | No documented layout | `0f18ff8ea717`  |
| 1319   | No documented layout | `0f18ff8ea717`  |
| 1318   | No documented layout | `0f18ff8ea717`  |
| 1316   | No documented layout | `0f18ff8ea717`  |
| 1313   | No documented layout | `0f18ff8ea717`  |
| 1311   | No documented layout | `0f18ff8ea717`  |
| 1309   | No documented layout | `0f18ff8ea717`  |
| 1304   | No documented layout | `0f18ff8ea717`  |
| 1292   | No documented layout | `0f18ff8ea717`  |
| 1286   | No documented layout | `0f18ff8ea717`  |
| 1280   | No documented layout | `0f18ff8ea717`  |
| 1276   | No documented layout | `0f18ff8ea717`  |
| 1267   | No file              | `0f18ff8ea717`  |
| 1261   | No file              | `0f18ff8ea717`  |
| 1256   | No documented layout | `0f18ff8ea717`  |
| 1250   | No file              | `0f18ff8ea717`  |
| 1246   | No file              | `0f18ff8ea717`  |
| 1239   | No file              | `0f18ff8ea717`  |
| 1230   | No file              | `0f18ff8ea717`  |
| 1226   | No file              | `0f18ff8ea717`  |
| 1220   | No file              | `0f18ff8ea717`  |
| 1217   | No file              | `0f18ff8ea717`  |
| 1211   | No file              | `0f18ff8ea717`  |
| 1210   | No file              | `0f18ff8ea717`  |
| 1208   | No file              | `0f18ff8ea717`  |
| 1203   | No file              | `0f18ff8ea717`  |
| 1197   | No file              | `0f18ff8ea717`  |
| 1194   | No file              | `0f18ff8ea717`  |
| 1192   | No file              | `0f18ff8ea717`  |
| 1187   | No file              | `0f18ff8ea717`  |
| 1183   | No file              | `0f18ff8ea717`  |
| 1177   | No file              | `0f18ff8ea717`  |
| 1173   | No file              | `0f18ff8ea717`  |
| 1167   | No file              | `0f18ff8ea717`  |
| 1164   | No file              | `0f18ff8ea717`  |
| 1156   | No file              | `0f18ff8ea717`  |
| 1149   | No file              | `0f18ff8ea717`  |
| 1144   | No file              | `0f18ff8ea717`  |
| 1137   | No file              | `0f18ff8ea717`  |
| 1132   | No file              | `0f18ff8ea717`  |
| 1127   | No file              | `0f18ff8ea717`  |
| 1122   | No file              | `0f18ff8ea717`  |
| 1118   | No file              | `0f18ff8ea717`  |
| 1114   | No file              | `0f18ff8ea717`  |
| 1109   | No file              | `0f18ff8ea717`  |
| 1102   | No file              | `0f18ff8ea717`  |
| 1096   | No file              | `0f18ff8ea717`  |
| 1088   | No file              | `0f18ff8ea717`  |
| 1081   | No file              | `0f18ff8ea717`  |
| 1076   | No file              | `0f18ff8ea717`  |
| 1069   | No file              | `0f18ff8ea717`  |
| 1064   | No file              | `0f18ff8ea717`  |
| 1058   | No file              | `0f18ff8ea717`  |
| 1051   | No file              | `0f18ff8ea717`  |
| 1044   | No file              | `0f18ff8ea717`  |
| 1036   | No file              | `0f18ff8ea717`  |
| 1026   | No file              | `0f18ff8ea717`  |
| 1016   | No file              | `0f18ff8ea717`  |
| 1009   | No file              | `0f18ff8ea717`  |
| 1005   | No file              | `0f18ff8ea717`  |
| 1000   | No file              | `0f18ff8ea717`  |
| 998    | No file              | `0f18ff8ea717`  |
| 990    | No file              | `0f18ff8ea717`  |
| 979    | No file              | `0f18ff8ea717`  |
| 972    | No file              | `0f18ff8ea717`  |
| 963    | No file              | `0f18ff8ea717`  |
| 955    | No file              | `0f18ff8ea717`  |
| 946    | No file              | `0f18ff8ea717`  |
| 938    | No file              | `0f18ff8ea717`  |
| 927    | No file              | `0f18ff8ea717`  |
| 911    | No file              | `0f18ff8ea717`  |
| 904    | No file              | `0f18ff8ea717`  |
| 899    | No file              | `0f18ff8ea717`  |
| 894    | No file              | `0f18ff8ea717`  |
| 885    | No file              | `0f18ff8ea717`  |
| 879    | No file              | `0f18ff8ea717`  |
| 872    | No file              | `0f18ff8ea717`  |
| 864    | No file              | `0f18ff8ea717`  |
| 855    | No file              | `0f18ff8ea717`  |
| 853    | No file              | `0f18ff8ea717`  |
| 845    | No file              | `0f18ff8ea717`  |
| 837    | No file              | `0f18ff8ea717`  |
| 829    | No file              | `0f18ff8ea717`  |
| 822    | No file              | `0f18ff8ea717`  |
| 814    | No file              | `0f18ff8ea717`  |
| 805    | No file              | `0f18ff8ea717`  |
| 794    | No file              | `0f18ff8ea717`  |
| 787    | No file              | `0f18ff8ea717`  |
| 780    | No file              | `0f18ff8ea717`  |
| 771    | No file              | `0f18ff8ea717`  |
| 760    | No file              | `0f18ff8ea717`  |
| 748    | No file              | `0f18ff8ea717`  |
| 741    | No file              | `0f18ff8ea717`  |
| 736    | No file              | `0f18ff8ea717`  |
| 731    | No file              | `0f18ff8ea717`  |
| 723    | No file              | `0f18ff8ea717`  |
| 711    | No file              | `0f18ff8ea717`  |
| 707    | No file              | `0f18ff8ea717`  |
| 697    | No file              | `0f18ff8ea717`  |
| 689    | No file              | `0f18ff8ea717`  |
| 683    | No file              | `0f18ff8ea717`  |
| 678    | No file              | `0f18ff8ea717`  |
| 670    | No file              | `0f18ff8ea717`  |
| 661    | No file              | `0f18ff8ea717`  |
| 656    | No file              | `0f18ff8ea717`  |
| 652    | No file              | `0f18ff8ea717`  |
| 643    | No file              | `0f18ff8ea717`  |
| 637    | No file              | `0f18ff8ea717`  |
| 630    | No file              | `0f18ff8ea717`  |
| 627    | No file              | `0f18ff8ea717`  |
| 621    | No file              | `0f18ff8ea717`  |
| 617    | No file              | `0f18ff8ea717`  |
| 615    | No file              | `0f18ff8ea717`  |
| 606    | No file              | `0f18ff8ea717`  |
| 599    | No file              | `0f18ff8ea717`  |
| 592    | No file              | `0f18ff8ea717`  |
| 586    | No file              | `0f18ff8ea717`  |
| 577    | No file              | `0f18ff8ea717`  |
| 569    | No file              | `0f18ff8ea717`  |
| 561    | No file              | `0f18ff8ea717`  |
| 554    | No file              | `0f18ff8ea717`  |
| 542    | No file              | `0f18ff8ea717`  |
| 532    | No file              | `0f18ff8ea717`  |
| 531    | No file              | `0f18ff8ea717`  |
| 526    | No file              | `0f18ff8ea717`  |
| 521    | No file              | `0f18ff8ea717`  |
| 517    | No file              | `0f18ff8ea717`  |
| 510    | No file              | `0f18ff8ea717`  |
| 508    | No file              | `0f18ff8ea717`  |
| 504    | No file              | `0f18ff8ea717`  |
| 497    | No file              | `0f18ff8ea717`  |
| 491    | No file              | `0f18ff8ea717`  |
| 485    | No file              | `0f18ff8ea717`  |
| 478    | No file              | `0f18ff8ea717`  |
| 472    | No file              | `0f18ff8ea717`  |
| 466    | No file              | `0f18ff8ea717`  |
| 457    | No file              | `0f18ff8ea717`  |
| 452    | No file              | `0f18ff8ea717`  |
| 449    | No file              | `0f18ff8ea717`  |
| 435    | No file              | `0f18ff8ea717`  |

<!-- versions:end -->

## Companion Files

| File                            | Required | Role                                                  |
| ------------------------------- | -------- | ----------------------------------------------------- |
| `servantinteractionoffset.dbss` | Optional | Index: character ID to the record's offset and size   |
| `servantbuff.dbss`              | Optional | The interactions `buff_keys` point at                 |
| `characterstaticoffset.dbss`    | Optional | Every `characterstatic.dbss` key, so a `character_id` without a row shows as plain text instead of a link |
| `languagedata_en.loc`           | Optional | Servant names (LOC type 6, `str_id1` = `character_id`) |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_id` and `character_id_dup`, which are character
keys, to u32.

### File Layout

| Offset  | Type          | Field   | Notes                                  |
| ------- | ------------- | ------- | -------------------------------------- |
| `+0x00` | u32           | count   | 311 on client 3474                     |
| `+0x04` | Record[count] | records | Back to back, variable size, up to EOF |

### Record (variable: 24 bytes + buff keys)

| Offset  | Type             | Field            | Notes |
| ------- | ---------------- | ---------------- | ----- |
| `+0x00` | u32              | character_id     | Servant character, as in `servant.bss` |
| `+0x04` | u32              | character_id_dup | Equals `character_id` on every record |
| `+0x08` | u64              | cool_time        | Milliseconds ([Notes](#notes)); 1,200,000 (20 minutes) on every record (client 3474) |
| `+0x10` | u64              | buff_count       | 3 on every record (client 3474) |
| `+0x18` | u32[buff_count]  | buff_keys        | `servantbuff.dbss` keys; 1, 2, 3 on every record (client 3474) |

### `servantinteractionoffset.dbss`

| Offset  | Type              | Field   | Notes                          |
| ------- | ----------------- | ------- | ------------------------------ |
| `+0x00` | u32               | count   | Equals the main file's count   |
| `+0x04` | Offset Row[count] | entries | `count` entries of 12 bytes; not in file order |

### Offset Row (12 bytes)

| Offset  | Type | Field        | Notes                                                        |
| ------- | ---- | ------------ | ------------------------------------------------------------ |
| `+0x00` | u32  | character_id | The record's `character_id`                                  |
| `+0x04` | u32  | offset       | Where the record's `character_id_dup` starts, 4 bytes into the record |
| `+0x08` | u32  | size         | Record size minus 4 |

## Layout 2

`character_id` and `character_id_dup` are u16. `offset` points 2 bytes into the
record and `size` is the record size minus 2.

### Record (variable: 20 bytes + buff keys)

| Offset  | Type             | Field            | Notes |
| ------- | ---------------- | ---------------- | ----- |
| `+0x00` | u16              | character_id | |
| `+0x02` | u16              | character_id_dup | |
| `+0x04` | u64              | cool_time | |
| `+0x0C` | u64              | buff_count | |
| `+0x14` | u32[buff_count]  | buff_keys | |

### Offset Row (10 bytes)

| Offset  | Type | Field        | Notes                                                        |
| ------- | ---- | ------------ | ------------------------------------------------------------ |
| `+0x00` | u16  | character_id | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Layout 1

Client 1784 stores the buff keys as u16, as `servantbuff.dbss` does its keys
there; it has 255 records.

### Record (variable: 20 bytes + buff keys)

| Offset  | Type             | Field            | Notes |
| ------- | ---------------- | ---------------- | ----- |
| `+0x00` | u16              | character_id     | |
| `+0x02` | u16              | character_id_dup | |
| `+0x04` | u64              | cool_time        | |
| `+0x0C` | u64              | buff_count       | |
| `+0x14` | u16[buff_count]  | buff_keys        | |

## Field Names

The names follow the `ServantInteraction_Table` sheet of the version 1784
server datasheets (`CharacterKey`, `BuffList`, `CoolTime`): all 255 records
of client 1784 and the 258 client 3474 records in the sheet match in every
column. The 2016 `gc::ServantInteractionStaticStatus` holds `_key`,
`_buffKeyList` and `_coolTime`; the file stores the cooldown before the
list.

## Notes

- `cool_time` is in milliseconds: the interaction panel
  (`panel_interaction.luac`) shows the remaining Horse Communion cooldown
  from `vehicleWrapper:getSympatheticCoolTime()` through
  `convertStringFromMillisecondtime`.
- On client 3474, 20 records name a character that is not in
  [servant.bss](../bss/servant_bss.md): 9033, 9884 to 9886, 9900, 9986, 31518,
  31534, 31535, 31537, 31538, 31540 to 31543, 31546, 31547, 31561, 31593
  and 35129. All but 9033, 9986 and 35129 have no `characterstatic.dbss`
  row either.
