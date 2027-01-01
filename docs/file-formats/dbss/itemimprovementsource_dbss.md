# `itemimprovementsource.dbss` Format

## Purpose

The reform stones of Gear Reform, see
[`itemimprovement.dbss`](itemimprovement_dbss.md). A record is a stone item
with a stone category and a reform group; the gear records of the same group
are what the stone reforms.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes | Records       | Row bytes |
| ------ | -------------- | ---------------------------------- | ----- | ------------- | --------- |
| 4      | 2507 and later | `itemimprovementsource.dbss`       | 4,246 | 101 Record    | 42        |
| 4      | 2507 and later | `itemimprovementsourceoffset.dbss` | 1,216 | 101 Index Row | 12        |
| 3      | 1504 to 2503   | `itemimprovementsource.dbss`       | 3,858 | 94 Record     | 41        |
| 3      | 1504 to 2503   | `itemimprovementsourceoffset.dbss` | 1,132 | 94 Index Row  | 12        |
| 2      | 1346 to 1500   | `itemimprovementsource.dbss`       | 844   | 21 Record     | 40        |
| 2      | 1346 to 1500   | `itemimprovementsourceoffset.dbss` | 256   | 21 Index Row  | 12        |
| 1      | 1280 to 1341   | `itemimprovementsource.dbss`       | 328   | 9 Record      | 36        |
| 1      | 1280 to 1341   | `itemimprovementsourceoffset.dbss` | 112   | 9 Index Row   | 12        |

| Layout | File                               | Known            | Unknown    |
| ------ | ---------------------------------- | ---------------- | ---------- |
| 4      | `itemimprovementsource.dbss`       | 4,246 B (100.0%) | 0 B (0.0%) |
| 4      | `itemimprovementsourceoffset.dbss` | 1,216 B (100.0%) | 0 B (0.0%) |
| 3      | `itemimprovementsource.dbss`       | 3,858 B (100.0%) | 0 B (0.0%) |
| 3      | `itemimprovementsourceoffset.dbss` | 1,132 B (100.0%) | 0 B (0.0%) |
| 2      | `itemimprovementsource.dbss`       | 844 B (100.0%)   | 0 B (0.0%) |
| 2      | `itemimprovementsourceoffset.dbss` | 256 B (100.0%)   | 0 B (0.0%) |
| 1      | `itemimprovementsource.dbss`       | 328 B (100.0%)   | 0 B (0.0%) |
| 1      | `itemimprovementsourceoffset.dbss` | 112 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `4d76d4760272`  |
| 3561   | Layout 4 | `4d76d4760272`  |
| 3537   | Layout 4 | `4d76d4760272`  |
| 3483   | Layout 4 | `4d76d4760272`  |
| 3482   | Layout 4 | `4d76d4760272`  |
| 3474   | Layout 4 | `4d76d4760272`  |
| 3473   | Layout 4 | `4d76d4760272`  |
| 3464   | Layout 4 | `4d76d4760272`  |
| 3458   | Layout 4 | `4d76d4760272`  |
| 3454   | Layout 4 | `4d76d4760272`  |
| 3444   | Layout 4 | `4d76d4760272`  |
| 3435   | Layout 4 | `4d76d4760272`  |
| 3426   | Layout 4 | `4d76d4760272`  |
| 3418   | Layout 4 | `4d76d4760272`  |
| 3412   | Layout 4 | `4d76d4760272`  |
| 3402   | Layout 4 | `4d76d4760272`  |
| 3396   | Layout 4 | `4d76d4760272`  |
| 3387   | Layout 4 | `4d76d4760272`  |
| 3381   | Layout 4 | `4d76d4760272`  |
| 3373   | Layout 4 | `4d76d4760272`  |
| 3364   | Layout 4 | `4d76d4760272`  |
| 3356   | Layout 4 | `4d76d4760272`  |
| 3349   | Layout 4 | `4d76d4760272`  |
| 3342   | Layout 4 | `4d76d4760272`  |
| 3335   | Layout 4 | `4d76d4760272`  |
| 3326   | Layout 4 | `4d76d4760272`  |
| 3321   | Layout 4 | `4d76d4760272`  |
| 3314   | Layout 4 | `4d76d4760272`  |
| 3303   | Layout 4 | `4d76d4760272`  |
| 3302   | Layout 4 | `4d76d4760272`  |
| 3293   | Layout 4 | `4d76d4760272`  |
| 3283   | Layout 4 | `4d76d4760272`  |
| 3275   | Layout 4 | `4d76d4760272`  |
| 3267   | Layout 4 | `4d76d4760272`  |
| 3258   | Layout 4 | `4d76d4760272`  |
| 3251   | Layout 4 | `4d76d4760272`  |
| 3242   | Layout 4 | `4d76d4760272`  |
| 3235   | Layout 4 | `4d76d4760272`  |
| 3229   | Layout 4 | `4d76d4760272`  |
| 3212   | Layout 4 | `4d76d4760272`  |
| 3203   | Layout 4 | `4d76d4760272`  |
| 3193   | Layout 4 | `4d76d4760272`  |
| 3186   | Layout 4 | `4d76d4760272`  |
| 3177   | Layout 4 | `4d76d4760272`  |
| 3169   | Layout 4 | `4d76d4760272`  |
| 3158   | Layout 4 | `4d76d4760272`  |
| 3151   | Layout 4 | `4d76d4760272`  |
| 3144   | Layout 4 | `4d76d4760272`  |
| 3133   | Layout 4 | `4d76d4760272`  |
| 3125   | Layout 4 | `4d76d4760272`  |
| 3118   | Layout 4 | `4d76d4760272`  |
| 3111   | Layout 4 | `4d76d4760272`  |
| 3103   | Layout 4 | `4d76d4760272`  |
| 3095   | Layout 4 | `4d76d4760272`  |
| 3086   | Layout 4 | `4d76d4760272`  |
| 3072   | Layout 4 | `4d76d4760272`  |
| 3062   | Layout 4 | `4d76d4760272`  |
| 3052   | Layout 4 | `4d76d4760272`  |
| 3045   | Layout 4 | `4d76d4760272`  |
| 3037   | Layout 4 | `4d76d4760272`  |
| 3030   | Layout 4 | `4d76d4760272`  |
| 3021   | Layout 4 | `4d76d4760272`  |
| 3012   | Layout 4 | `4d76d4760272`  |
| 3002   | Layout 4 | `4d76d4760272`  |
| 2995   | Layout 4 | `4d76d4760272`  |
| 2987   | Layout 4 | `4d76d4760272`  |
| 2978   | Layout 4 | `4d76d4760272`  |
| 2970   | Layout 4 | `4d76d4760272`  |
| 2959   | Layout 4 | `4d76d4760272`  |
| 2951   | Layout 4 | `4d76d4760272`  |
| 2942   | Layout 4 | `4d76d4760272`  |
| 2935   | Layout 4 | `4d76d4760272`  |
| 2932   | Layout 4 | `4d76d4760272`  |
| 2923   | Layout 4 | `4d76d4760272`  |
| 2919   | Layout 4 | `4d76d4760272`  |
| 2907   | Layout 4 | `4d76d4760272`  |
| 2900   | Layout 4 | `4d76d4760272`  |
| 2891   | Layout 4 | `4d76d4760272`  |
| 2882   | Layout 4 | `4d76d4760272`  |
| 2872   | Layout 4 | `4d76d4760272`  |
| 2863   | Layout 4 | `4d76d4760272`  |
| 2855   | Layout 4 | `4d76d4760272`  |
| 2849   | Layout 4 | `4d76d4760272`  |
| 2844   | Layout 4 | `4d76d4760272`  |
| 2834   | Layout 4 | `4d76d4760272`  |
| 2825   | Layout 4 | `4d76d4760272`  |
| 2819   | Layout 4 | `4d76d4760272`  |
| 2811   | Layout 4 | `4d76d4760272`  |
| 2803   | Layout 4 | `4d76d4760272`  |
| 2794   | Layout 4 | `4d76d4760272`  |
| 2783   | Layout 4 | `4d76d4760272`  |
| 2774   | Layout 4 | `4d76d4760272`  |
| 2765   | Layout 4 | `4d76d4760272`  |
| 2756   | Layout 4 | `4d76d4760272`  |
| 2750   | Layout 4 | `4d76d4760272`  |
| 2743   | Layout 4 | `4d76d4760272`  |
| 2736   | Layout 4 | `4d76d4760272`  |
| 2726   | Layout 4 | `4d76d4760272`  |
| 2717   | Layout 4 | `4d76d4760272`  |
| 2709   | Layout 4 | `4d76d4760272`  |
| 2703   | Layout 4 | `4d76d4760272`  |
| 2695   | Layout 4 | `4d76d4760272`  |
| 2684   | Layout 4 | `4d76d4760272`  |
| 2672   | Layout 4 | `4d76d4760272`  |
| 2665   | Layout 4 | `4d76d4760272`  |
| 2657   | Layout 4 | `4d76d4760272`  |
| 2649   | Layout 4 | `4d76d4760272`  |
| 2644   | Layout 4 | `4d76d4760272`  |
| 2637   | Layout 4 | `4d76d4760272`  |
| 2629   | Layout 4 | `4d76d4760272`  |
| 2619   | Layout 4 | `4d76d4760272`  |
| 2612   | Layout 4 | `4d76d4760272`  |
| 2606   | Layout 4 | `4d76d4760272`  |
| 2602   | Layout 4 | `4d76d4760272`  |
| 2601   | Layout 4 | `4d76d4760272`  |
| 2592   | Layout 4 | `4d76d4760272`  |
| 2583   | Layout 4 | `4d76d4760272`  |
| 2575   | Layout 4 | `4d76d4760272`  |
| 2567   | Layout 4 | `4d76d4760272`  |
| 2560   | Layout 4 | `4d76d4760272`  |
| 2553   | Layout 4 | `4d76d4760272`  |
| 2545   | Layout 4 | `4d76d4760272`  |
| 2538   | Layout 4 | `4d76d4760272`  |
| 2529   | Layout 4 | `4d76d4760272`  |
| 2519   | Layout 4 | `4d76d4760272`  |
| 2513   | Layout 4 | `4d76d4760272`  |
| 2510   | Layout 4 | `4d76d4760272`  |
| 2507   | Layout 4 | `4d76d4760272`  |
| 2503   | Layout 3 | `4d76d4760272`  |
| 2498   | Layout 3 | `4d76d4760272`  |
| 2492   | Layout 3 | `4d76d4760272`  |
| 2487   | Layout 3 | `4d76d4760272`  |
| 2480   | Layout 3 | `4d76d4760272`  |
| 2474   | Layout 3 | `4d76d4760272`  |
| 2468   | Layout 3 | `4d76d4760272`  |
| 2460   | Layout 3 | `4d76d4760272`  |
| 2453   | Layout 3 | `4d76d4760272`  |
| 2444   | Layout 3 | `4d76d4760272`  |
| 2438   | Layout 3 | `4d76d4760272`  |
| 2434   | Layout 3 | `4d76d4760272`  |
| 2429   | Layout 3 | `4d76d4760272`  |
| 2421   | Layout 3 | `4d76d4760272`  |
| 2414   | Layout 3 | `4d76d4760272`  |
| 2407   | Layout 3 | `4d76d4760272`  |
| 2401   | Layout 3 | `4d76d4760272`  |
| 2397   | Layout 3 | `4d76d4760272`  |
| 2393   | Layout 3 | `4d76d4760272`  |
| 2384   | Layout 3 | `4d76d4760272`  |
| 2378   | Layout 3 | `4d76d4760272`  |
| 2372   | Layout 3 | `4d76d4760272`  |
| 2358   | Layout 3 | `4d76d4760272`  |
| 2352   | Layout 3 | `4d76d4760272`  |
| 2347   | Layout 3 | `4d76d4760272`  |
| 2343   | Layout 3 | `4d76d4760272`  |
| 2335   | Layout 3 | `4d76d4760272`  |
| 2327   | Layout 3 | `4d76d4760272`  |
| 2324   | Layout 3 | `4d76d4760272`  |
| 2319   | Layout 3 | `4d76d4760272`  |
| 2313   | Layout 3 | `4d76d4760272`  |
| 2308   | Layout 3 | `4d76d4760272`  |
| 2302   | Layout 3 | `4d76d4760272`  |
| 2295   | Layout 3 | `4d76d4760272`  |
| 2290   | Layout 3 | `4d76d4760272`  |
| 2284   | Layout 3 | `4d76d4760272`  |
| 2276   | Layout 3 | `4d76d4760272`  |
| 2269   | Layout 3 | `4d76d4760272`  |
| 2259   | Layout 3 | `4d76d4760272`  |
| 2250   | Layout 3 | `4d76d4760272`  |
| 2243   | Layout 3 | `4d76d4760272`  |
| 2235   | Layout 3 | `4d76d4760272`  |
| 2229   | Layout 3 | `4d76d4760272`  |
| 2224   | Layout 3 | `4d76d4760272`  |
| 2218   | Layout 3 | `4d76d4760272`  |
| 2215   | Layout 3 | `4d76d4760272`  |
| 2207   | Layout 3 | `4d76d4760272`  |
| 2203   | Layout 3 | `4d76d4760272`  |
| 2196   | Layout 3 | `4d76d4760272`  |
| 2192   | Layout 3 | `4d76d4760272`  |
| 2189   | Layout 3 | `4d76d4760272`  |
| 2183   | Layout 3 | `4d76d4760272`  |
| 2179   | Layout 3 | `4d76d4760272`  |
| 2171   | Layout 3 | `4d76d4760272`  |
| 2163   | Layout 3 | `4d76d4760272`  |
| 2156   | Layout 3 | `4d76d4760272`  |
| 2151   | Layout 3 | `4d76d4760272`  |
| 2147   | Layout 3 | `4d76d4760272`  |
| 2142   | Layout 3 | `4d76d4760272`  |
| 2138   | Layout 3 | `4d76d4760272`  |
| 2134   | Layout 3 | `4d76d4760272`  |
| 2130   | Layout 3 | `4d76d4760272`  |
| 2122   | Layout 3 | `4d76d4760272`  |
| 2107   | Layout 3 | `4d76d4760272`  |
| 2098   | Layout 3 | `4d76d4760272`  |
| 2089   | Layout 3 | `4d76d4760272`  |
| 2081   | Layout 3 | `4d76d4760272`  |
| 2073   | Layout 3 | `4d76d4760272`  |
| 2067   | Layout 3 | `4d76d4760272`  |
| 2063   | Layout 3 | `4d76d4760272`  |
| 2059   | Layout 3 | `4d76d4760272`  |
| 2052   | Layout 3 | `4d76d4760272`  |
| 2044   | Layout 3 | `4d76d4760272`  |
| 2039   | Layout 3 | `4d76d4760272`  |
| 2032   | Layout 3 | `4d76d4760272`  |
| 2025   | Layout 3 | `4d76d4760272`  |
| 2011   | Layout 3 | `4d76d4760272`  |
| 2005   | Layout 3 | `4d76d4760272`  |
| 2000   | Layout 3 | `4d76d4760272`  |
| 1996   | Layout 3 | `4d76d4760272`  |
| 1991   | Layout 3 | `4d76d4760272`  |
| 1985   | Layout 3 | `4d76d4760272`  |
| 1980   | Layout 3 | `4d76d4760272`  |
| 1969   | Layout 3 | `4d76d4760272`  |
| 1964   | Layout 3 | `4d76d4760272`  |
| 1958   | Layout 3 | `4d76d4760272`  |
| 1950   | Layout 3 | `4d76d4760272`  |
| 1945   | Layout 3 | `4d76d4760272`  |
| 1937   | Layout 3 | `4d76d4760272`  |
| 1933   | Layout 3 | `4d76d4760272`  |
| 1927   | Layout 3 | `4d76d4760272`  |
| 1921   | Layout 3 | `4d76d4760272`  |
| 1914   | Layout 3 | `4d76d4760272`  |
| 1908   | Layout 3 | `4d76d4760272`  |
| 1897   | Layout 3 | `4d76d4760272`  |
| 1892   | Layout 3 | `4d76d4760272`  |
| 1886   | Layout 3 | `4d76d4760272`  |
| 1881   | Layout 3 | `4d76d4760272`  |
| 1871   | Layout 3 | `4d76d4760272`  |
| 1866   | Layout 3 | `4d76d4760272`  |
| 1862   | Layout 3 | `4d76d4760272`  |
| 1854   | Layout 3 | `4d76d4760272`  |
| 1846   | Layout 3 | `4d76d4760272`  |
| 1838   | Layout 3 | `4d76d4760272`  |
| 1832   | Layout 3 | `4d76d4760272`  |
| 1826   | Layout 3 | `4d76d4760272`  |
| 1822   | Layout 3 | `4d76d4760272`  |
| 1818   | Layout 3 | `4d76d4760272`  |
| 1804   | Layout 3 | `4d76d4760272`  |
| 1794   | Layout 3 | `4d76d4760272`  |
| 1790   | Layout 3 | `4d76d4760272`  |
| 1784   | Layout 3 | `4d76d4760272`  |
| 1774   | Layout 3 | `4d76d4760272`  |
| 1771   | Layout 3 | `4d76d4760272`  |
| 1762   | Layout 3 | `4d76d4760272`  |
| 1759   | Layout 3 | `4d76d4760272`  |
| 1754   | Layout 3 | `4d76d4760272`  |
| 1749   | Layout 3 | `4d76d4760272`  |
| 1743   | Layout 3 | `4d76d4760272`  |
| 1737   | Layout 3 | `4d76d4760272`  |
| 1731   | Layout 3 | `4d76d4760272`  |
| 1725   | Layout 3 | `4d76d4760272`  |
| 1717   | Layout 3 | `4d76d4760272`  |
| 1710   | Layout 3 | `4d76d4760272`  |
| 1704   | Layout 3 | `4d76d4760272`  |
| 1698   | Layout 3 | `4d76d4760272`  |
| 1690   | Layout 3 | `4d76d4760272`  |
| 1685   | Layout 3 | `4d76d4760272`  |
| 1680   | Layout 3 | `4d76d4760272`  |
| 1674   | Layout 3 | `4d76d4760272`  |
| 1668   | Layout 3 | `4d76d4760272`  |
| 1659   | Layout 3 | `4d76d4760272`  |
| 1649   | Layout 3 | `4d76d4760272`  |
| 1642   | Layout 3 | `4d76d4760272`  |
| 1636   | Layout 3 | `4d76d4760272`  |
| 1628   | Layout 3 | `4d76d4760272`  |
| 1622   | Layout 3 | `4d76d4760272`  |
| 1614   | Layout 3 | `4d76d4760272`  |
| 1608   | Layout 3 | `4d76d4760272`  |
| 1602   | Layout 3 | `4d76d4760272`  |
| 1598   | Layout 3 | `4d76d4760272`  |
| 1594   | Layout 3 | `4d76d4760272`  |
| 1590   | Layout 3 | `4d76d4760272`  |
| 1587   | Layout 3 | `4d76d4760272`  |
| 1584   | Layout 3 | `4d76d4760272`  |
| 1579   | Layout 3 | `4d76d4760272`  |
| 1572   | Layout 3 | `4d76d4760272`  |
| 1565   | Layout 3 | `4d76d4760272`  |
| 1559   | Layout 3 | `4d76d4760272`  |
| 1554   | Layout 3 | `4d76d4760272`  |
| 1547   | Layout 3 | `4d76d4760272`  |
| 1537   | Layout 3 | `4d76d4760272`  |
| 1529   | Layout 3 | `4d76d4760272`  |
| 1524   | Layout 3 | `4d76d4760272`  |
| 1519   | Layout 3 | `4d76d4760272`  |
| 1509   | Layout 3 | `4d76d4760272`  |
| 1506   | Layout 3 | `4d76d4760272`  |
| 1504   | Layout 3 | `4d76d4760272`  |
| 1500   | Layout 2 | `4d76d4760272`  |
| 1493   | Layout 2 | `4d76d4760272`  |
| 1489   | Layout 2 | `4d76d4760272`  |
| 1485   | Layout 2 | `4d76d4760272`  |
| 1481   | Layout 2 | `4d76d4760272`  |
| 1474   | Layout 2 | `4d76d4760272`  |
| 1466   | Layout 2 | `4d76d4760272`  |
| 1462   | Layout 2 | `4d76d4760272`  |
| 1459   | Layout 2 | `4d76d4760272`  |
| 1453   | Layout 2 | `4d76d4760272`  |
| 1450   | Layout 2 | `4d76d4760272`  |
| 1445   | Layout 2 | `4d76d4760272`  |
| 1439   | Layout 2 | `4d76d4760272`  |
| 1433   | Layout 2 | `4d76d4760272`  |
| 1430   | Layout 2 | `4d76d4760272`  |
| 1426   | Layout 2 | `4d76d4760272`  |
| 1421   | Layout 2 | `4d76d4760272`  |
| 1417   | Layout 2 | `4d76d4760272`  |
| 1416   | Layout 2 | `4d76d4760272`  |
| 1409   | Layout 2 | `4d76d4760272`  |
| 1405   | Layout 2 | `4d76d4760272`  |
| 1401   | Layout 2 | `4d76d4760272`  |
| 1396   | Layout 2 | `4d76d4760272`  |
| 1391   | Layout 2 | `4d76d4760272`  |
| 1390   | Layout 2 | `4d76d4760272`  |
| 1386   | Layout 2 | `4d76d4760272`  |
| 1381   | Layout 2 | `4d76d4760272`  |
| 1379   | Layout 2 | `4d76d4760272`  |
| 1372   | Layout 2 | `4d76d4760272`  |
| 1366   | Layout 2 | `4d76d4760272`  |
| 1364   | Layout 2 | `4d76d4760272`  |
| 1363   | Layout 2 | `4d76d4760272`  |
| 1360   | Layout 2 | `4d76d4760272`  |
| 1358   | Layout 2 | `4d76d4760272`  |
| 1355   | Layout 2 | `4d76d4760272`  |
| 1351   | Layout 2 | `4d76d4760272`  |
| 1348   | Layout 2 | `4d76d4760272`  |
| 1346   | Layout 2 | `4d76d4760272`  |
| 1341   | Layout 1 | `4d76d4760272`  |
| 1340   | Layout 1 | `4d76d4760272`  |
| 1338   | Layout 1 | `4d76d4760272`  |
| 1335   | Layout 1 | `4d76d4760272`  |
| 1333   | Layout 1 | `4d76d4760272`  |
| 1329   | Layout 1 | `4d76d4760272`  |
| 1327   | Layout 1 | `4d76d4760272`  |
| 1324   | Layout 1 | `4d76d4760272`  |
| 1321   | Layout 1 | `4d76d4760272`  |
| 1319   | Layout 1 | `4d76d4760272`  |
| 1318   | Layout 1 | `4d76d4760272`  |
| 1316   | Layout 1 | `4d76d4760272`  |
| 1313   | Layout 1 | `4d76d4760272`  |
| 1311   | Layout 1 | `4d76d4760272`  |
| 1309   | Layout 1 | `4d76d4760272`  |
| 1304   | Layout 1 | `4d76d4760272`  |
| 1292   | Layout 1 | `4d76d4760272`  |
| 1286   | Layout 1 | `4d76d4760272`  |
| 1280   | Layout 1 | `4d76d4760272`  |
| 1276   | No file  | `4d76d4760272`  |
| 1267   | No file  | `4d76d4760272`  |
| 1261   | No file  | `4d76d4760272`  |
| 1256   | No file  | `4d76d4760272`  |
| 1250   | No file  | `4d76d4760272`  |
| 1246   | No file  | `4d76d4760272`  |
| 1239   | No file  | `4d76d4760272`  |
| 1230   | No file  | `4d76d4760272`  |
| 1226   | No file  | `4d76d4760272`  |
| 1220   | No file  | `4d76d4760272`  |
| 1217   | No file  | `4d76d4760272`  |
| 1211   | No file  | `4d76d4760272`  |
| 1210   | No file  | `4d76d4760272`  |
| 1208   | No file  | `4d76d4760272`  |
| 1203   | No file  | `4d76d4760272`  |
| 1197   | No file  | `4d76d4760272`  |
| 1194   | No file  | `4d76d4760272`  |
| 1192   | No file  | `4d76d4760272`  |
| 1187   | No file  | `4d76d4760272`  |
| 1183   | No file  | `4d76d4760272`  |
| 1177   | No file  | `4d76d4760272`  |
| 1173   | No file  | `4d76d4760272`  |
| 1167   | No file  | `4d76d4760272`  |
| 1164   | No file  | `4d76d4760272`  |
| 1156   | No file  | `4d76d4760272`  |
| 1149   | No file  | `4d76d4760272`  |
| 1144   | No file  | `4d76d4760272`  |
| 1137   | No file  | `4d76d4760272`  |
| 1132   | No file  | `4d76d4760272`  |
| 1127   | No file  | `4d76d4760272`  |
| 1122   | No file  | `4d76d4760272`  |
| 1118   | No file  | `4d76d4760272`  |
| 1114   | No file  | `4d76d4760272`  |
| 1109   | No file  | `4d76d4760272`  |
| 1102   | No file  | `4d76d4760272`  |
| 1096   | No file  | `4d76d4760272`  |
| 1088   | No file  | `4d76d4760272`  |
| 1081   | No file  | `4d76d4760272`  |
| 1076   | No file  | `4d76d4760272`  |
| 1069   | No file  | `4d76d4760272`  |
| 1064   | No file  | `4d76d4760272`  |
| 1058   | No file  | `4d76d4760272`  |
| 1051   | No file  | `4d76d4760272`  |
| 1044   | No file  | `4d76d4760272`  |
| 1036   | No file  | `4d76d4760272`  |
| 1026   | No file  | `4d76d4760272`  |
| 1016   | No file  | `4d76d4760272`  |
| 1009   | No file  | `4d76d4760272`  |
| 1005   | No file  | `4d76d4760272`  |
| 1000   | No file  | `4d76d4760272`  |
| 998    | No file  | `4d76d4760272`  |
| 990    | No file  | `4d76d4760272`  |
| 979    | No file  | `4d76d4760272`  |
| 972    | No file  | `4d76d4760272`  |
| 963    | No file  | `4d76d4760272`  |
| 955    | No file  | `4d76d4760272`  |
| 946    | No file  | `4d76d4760272`  |
| 938    | No file  | `4d76d4760272`  |
| 927    | No file  | `4d76d4760272`  |
| 911    | No file  | `4d76d4760272`  |
| 904    | No file  | `4d76d4760272`  |
| 899    | No file  | `4d76d4760272`  |
| 894    | No file  | `4d76d4760272`  |
| 885    | No file  | `4d76d4760272`  |
| 879    | No file  | `4d76d4760272`  |
| 872    | No file  | `4d76d4760272`  |
| 864    | No file  | `4d76d4760272`  |
| 855    | No file  | `4d76d4760272`  |
| 853    | No file  | `4d76d4760272`  |
| 845    | No file  | `4d76d4760272`  |
| 837    | No file  | `4d76d4760272`  |
| 829    | No file  | `4d76d4760272`  |
| 822    | No file  | `4d76d4760272`  |
| 814    | No file  | `4d76d4760272`  |
| 805    | No file  | `4d76d4760272`  |
| 794    | No file  | `4d76d4760272`  |
| 787    | No file  | `4d76d4760272`  |
| 780    | No file  | `4d76d4760272`  |
| 771    | No file  | `4d76d4760272`  |
| 760    | No file  | `4d76d4760272`  |
| 748    | No file  | `4d76d4760272`  |
| 741    | No file  | `4d76d4760272`  |
| 736    | No file  | `4d76d4760272`  |
| 731    | No file  | `4d76d4760272`  |
| 723    | No file  | `4d76d4760272`  |
| 711    | No file  | `4d76d4760272`  |
| 707    | No file  | `4d76d4760272`  |
| 697    | No file  | `4d76d4760272`  |
| 689    | No file  | `4d76d4760272`  |
| 683    | No file  | `4d76d4760272`  |
| 678    | No file  | `4d76d4760272`  |
| 670    | No file  | `4d76d4760272`  |
| 661    | No file  | `4d76d4760272`  |
| 656    | No file  | `4d76d4760272`  |
| 652    | No file  | `4d76d4760272`  |
| 643    | No file  | `4d76d4760272`  |
| 637    | No file  | `4d76d4760272`  |
| 630    | No file  | `4d76d4760272`  |
| 627    | No file  | `4d76d4760272`  |
| 621    | No file  | `4d76d4760272`  |
| 617    | No file  | `4d76d4760272`  |
| 615    | No file  | `4d76d4760272`  |
| 606    | No file  | `4d76d4760272`  |
| 599    | No file  | `4d76d4760272`  |
| 592    | No file  | `4d76d4760272`  |
| 586    | No file  | `4d76d4760272`  |
| 577    | No file  | `4d76d4760272`  |
| 569    | No file  | `4d76d4760272`  |
| 561    | No file  | `4d76d4760272`  |
| 554    | No file  | `4d76d4760272`  |
| 542    | No file  | `4d76d4760272`  |
| 532    | No file  | `4d76d4760272`  |
| 531    | No file  | `4d76d4760272`  |
| 526    | No file  | `4d76d4760272`  |
| 521    | No file  | `4d76d4760272`  |
| 517    | No file  | `4d76d4760272`  |
| 510    | No file  | `4d76d4760272`  |
| 508    | No file  | `4d76d4760272`  |
| 504    | No file  | `4d76d4760272`  |
| 497    | No file  | `4d76d4760272`  |
| 491    | No file  | `4d76d4760272`  |
| 485    | No file  | `4d76d4760272`  |
| 478    | No file  | `4d76d4760272`  |
| 472    | No file  | `4d76d4760272`  |
| 466    | No file  | `4d76d4760272`  |
| 457    | No file  | `4d76d4760272`  |
| 452    | No file  | `4d76d4760272`  |
| 449    | No file  | `4d76d4760272`  |
| 435    | No file  | `4d76d4760272`  |

<!-- versions:end -->

## Companion Files

| File                             | Required | Role                                                     |
| -------------------------------- | -------- | -------------------------------------------------------- |
| `itemimprovementsourceoffset.dbss` | Optional | `item_id -> (data_offset, data_size)` index, see below. The handler walks the records without it, but Layout 1 has the stone's item ID only here |

Item names come from LOC type 0 and icons from the `ITEM_ICON` lookup index.

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset  | Type          | Field   | Notes                                                |
| ------- | ------------- | ------- | ---------------------------------------------------- |
| `+0x00` | u32           | count   | Number of records; `101` on client 3464              |
| `+0x04` | Record[count] | records | Back to back to the end of the file; see Record      |

### Record (variable: 22 bytes + values)

| Offset            | Type             | Field              | Notes                                                    |
| ----------------- | ---------------- | ------------------ | -------------------------------------------------------- |
| `+0x00`           | u32              | item_id            | The stone; the index's `data_offset` points past it      |
| `+0x04`           | u64              | value_count        | `5` in every record                                      |
| `+0x0C`           | u32[value_count] | results            | `1,000,000` in every slot of every record (client 3474); see Field Names |
| `results+0x00`    | u32              | category           | Gear the stone takes, see below                          |
| `results+0x04`    | u32              | group              | Reform group, `1` to `48`; matches `group` of the gear records |
| `results+0x08`    | u16              | is_default_display | `1` for the 24 stones of [`itemimprovementdefaultdisplaylist.bss`](../bss/itemimprovementdefaultdisplaylist_bss.md), else `0` |

Each `(category, group)` pair belongs to one stone (101 pairs, client 3464).

| category | Stones (client 3464)                                                             |
| -------- | -------------------------------------------------------------------------------- |
| `1`      | Weapon stones: Heart of Kutum, Resplendent Boss Weapon Reform Stone I to V, `[Season] Tuvala Main Weapon Conversion Stone` |
| `2`      | Armor stones: Resplendent Boss Armor Reform Stone I to V, `Combatant's Stone (Armor)`, `[Season] Tuvala Helmet Conversion Stone` |
| `3`      | Accessory stones: Cup of Destined Dawn and the other Cups, `[Season] Tuvala Necklace Conversion Stone` |
| `4`      | Blessed Soul Fragment, Exalted Soul Fragment, Crimson Behelit Alchemy Stone Appearance |
| `5`      | Flawless Herald's Crystal                                                        |

### `itemimprovementsourceoffset.dbss`

| Offset  | Type             | Field | Notes                                            |
| ------- | ---------------- | ----- | ------------------------------------------------ |
| `+0x00` | u32              | count | Equals the `itemimprovementsource.dbss` count    |
| `+0x04` | Index Row[count] | rows  | No magic, no trailer; see Index Row              |

### Index Row (12 bytes)

| Offset  | Type | Field       | Notes                                   |
| ------- | ---- | ----------- | --------------------------------------- |
| `+0x00` | u32  | item_id     | Record key                              |
| `+0x04` | u32  | data_offset | Record start + 4, past `item_id`        |
| `+0x08` | u32  | data_size   | Record size - 4: `38`                   |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`; on client
3464 every row matches the record walked from the start of the file.

## Layout 3

Client 1784 stores `is_default_display` as a u8, so each record is one
byte shorter. Only the Record differs from Layout 4.

### Record (variable: 21 bytes + values)

| Offset            | Type             | Field              | Notes                                       |
| ----------------- | ---------------- | ------------------ | ------------------------------------------- |
| `+0x00`           | u32              | item_id            |                                             |
| `+0x04`           | u64              | value_count        |                                             |
| `+0x0C`           | u32[value_count] | results            |                                             |
| `results+0x00`    | u32              | category           | `1` to `3` on client 1784                   |
| `results+0x04`    | u32              | group              |                                             |
| `results+0x08`    | u8               | is_default_display | `1` on 18 of the 94 records (client 1784)   |

## Layout 2

The record ends after `group`. Only the Record differs from Layout 3.

### Record (variable: 20 bytes + values)

| Offset         | Type             | Field       | Notes |
| -------------- | ---------------- | ----------- | ----- |
| `+0x00`        | u32              | item_id     |       |
| `+0x04`        | u64              | value_count |       |
| `+0x0C`        | u32[value_count] | results     |       |
| `results+0x00` | u32              | category    |       |
| `results+0x04` | u32              | group       |       |

## Layout 1

The record has no `item_id`, so only the index names the stone: the
`data_offset` of an index row is the start of the record. The 9 stones of
client 1341 hold the same values as those of client 1346. Only the Record
differs from Layout 2.

### Record (variable: 16 bytes + values)

| Offset         | Type             | Field       | Notes |
| -------------- | ---------------- | ----------- | ----- |
| `+0x00`        | u64              | value_count |       |
| `+0x08`        | u32[value_count] | results     |       |
| `results+0x00` | u32              | category    |       |
| `results+0x04` | u32              | group       |       |

## Field Names

The record is the `Item_ImprovementSource_Table` sheet of the version 1784
server datasheets. The decompiled version 1784 server code reads the client file
with its row reader: a u64 count and that many u32 values into a list, then
`category`, `group` and `is_default_display`. Its sheet loader fills the same
members:

| Field                | Sheet column                    |
| -------------------- | ------------------------------- |
| `item_id`            | `SourceItemKey`                 |
| `results`            | `result0` to `result4`          |
| `category`           | `equipType`                     |
| `group`              | `Grade`                         |
| `is_default_display` | `SourceItemDisplay`             |

The loader formats the column name `result%d` for `0` to `4`, reads each as a
u32, skips a value above 1,000,000 and appends the rest, so `value_count` is the
number of `result` columns at or under 1,000,000. It accepts `equipType` `1` to
`3` only and a `Grade` above 0.

A private server's own file holds 95 of the sheet's 98 stones; on all 95 the
five `results`, `category`, `group` and `is_default_display` equal the
sheet. On that build six stones (`4906` to `4911`) have a `result0` of
10,000, 20,000 or 50,000, and so do the same six on the official
client 1784. Client 3474 has `1,000,000` in all 505 slots.

## Notes

- `category` follows from the stone names; the gear side of the match is an
  open question in [`itemimprovement.dbss`](itemimprovement_dbss.md#which-stone-a-record-takes).
- 28 groups (`17` to `32`, `36`, `38` to `48`) have stones but no gear record
  on client 3464.
- `is_default_display` and the default display list hold the same 24 stones;
  the Reform window loads the list through
  `ToClient_GetImprovementSourceItemCount()` and
  `ToClient_GetDefaultDisplayImprovementSourceItemByIndex(index)`
  (`panel_improvement_all_1`).

## Open Questions

### What the Five `results` Do

The server caps each value at 1,000,000, the scale of rates elsewhere
(`buff.dbss` `apply_rate`), and the window text says a higher-grade stone
gives a higher chance of higher-grade gear, but nothing in the decompiled
version 1784 server code reads the list after loading it. Whether slot `i` pairs
with the `i`-th result item of [`itemimprovement.dbss`](itemimprovement_dbss.md)
is open.
