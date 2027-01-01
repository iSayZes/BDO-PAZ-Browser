# `itemmesh.dbss` Format

## Purpose

The item mesh table of older clients: per mesh key the `.pac` model an
equipped item shows, with its materials, its age rating and whether the model
changes by enhancement level. Newer clients ship the table as
[`itemmeshstaticstatus.bss`](../bss/itemmeshstaticstatus_bss.md), with the
same fields in another order. Companion `itemmeshoffset.dbss` lists where
every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes     | Records           | Row bytes               |
| ------ | -------------- | --------------------- | --------- | ----------------- | ----------------------- |
| 2      | 1197 and later | `itemmesh.dbss`       | 1,608,304 | 22,414 Row        | 61 to 98, 72 on average |
| 2      | 1197 and later | `itemmeshoffset.dbss` | 224,160   | 22,414 Offset Row | 10                      |
| 1      | 1109 to 1194   | `itemmesh.dbss`       | 550,926   | 8,578 Row         | 15                      |
| 1      | 1109 to 1194   | `itemmeshoffset.dbss` | 85,800    | 8,578 Offset Row  | 10                      |

| Layout | File                  | Known                | Unknown    |
| ------ | --------------------- | -------------------- | ---------- |
| 2      | `itemmesh.dbss`       | 1,608,304 B (100.0%) | 0 B (0.0%) |
| 2      | `itemmeshoffset.dbss` | 224,160 B (100.0%)   | 0 B (0.0%) |
| 1      | `itemmesh.dbss`       | 550,926 B (100.0%)   | 0 B (0.0%) |
| 1      | `itemmeshoffset.dbss` | 85,800 B (100.0%)    | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `be1f037e76f2`  |
| 3561   | No file  | `be1f037e76f2`  |
| 3537   | No file  | `be1f037e76f2`  |
| 3483   | No file  | `be1f037e76f2`  |
| 3482   | No file  | `be1f037e76f2`  |
| 3474   | No file  | `be1f037e76f2`  |
| 3473   | No file  | `be1f037e76f2`  |
| 3464   | No file  | `be1f037e76f2`  |
| 3458   | No file  | `be1f037e76f2`  |
| 3454   | No file  | `be1f037e76f2`  |
| 3444   | No file  | `be1f037e76f2`  |
| 3435   | No file  | `be1f037e76f2`  |
| 3426   | No file  | `be1f037e76f2`  |
| 3418   | No file  | `be1f037e76f2`  |
| 3412   | No file  | `be1f037e76f2`  |
| 3402   | No file  | `be1f037e76f2`  |
| 3396   | No file  | `be1f037e76f2`  |
| 3387   | No file  | `be1f037e76f2`  |
| 3381   | No file  | `be1f037e76f2`  |
| 3373   | No file  | `be1f037e76f2`  |
| 3364   | No file  | `be1f037e76f2`  |
| 3356   | No file  | `be1f037e76f2`  |
| 3349   | No file  | `be1f037e76f2`  |
| 3342   | No file  | `be1f037e76f2`  |
| 3335   | No file  | `be1f037e76f2`  |
| 3326   | No file  | `be1f037e76f2`  |
| 3321   | No file  | `be1f037e76f2`  |
| 3314   | No file  | `be1f037e76f2`  |
| 3303   | No file  | `be1f037e76f2`  |
| 3302   | No file  | `be1f037e76f2`  |
| 3293   | No file  | `be1f037e76f2`  |
| 3283   | No file  | `be1f037e76f2`  |
| 3275   | No file  | `be1f037e76f2`  |
| 3267   | No file  | `be1f037e76f2`  |
| 3258   | No file  | `be1f037e76f2`  |
| 3251   | No file  | `be1f037e76f2`  |
| 3242   | No file  | `be1f037e76f2`  |
| 3235   | No file  | `be1f037e76f2`  |
| 3229   | No file  | `be1f037e76f2`  |
| 3212   | No file  | `be1f037e76f2`  |
| 3203   | No file  | `be1f037e76f2`  |
| 3193   | No file  | `be1f037e76f2`  |
| 3186   | No file  | `be1f037e76f2`  |
| 3177   | No file  | `be1f037e76f2`  |
| 3169   | No file  | `be1f037e76f2`  |
| 3158   | No file  | `be1f037e76f2`  |
| 3151   | No file  | `be1f037e76f2`  |
| 3144   | No file  | `be1f037e76f2`  |
| 3133   | No file  | `be1f037e76f2`  |
| 3125   | No file  | `be1f037e76f2`  |
| 3118   | No file  | `be1f037e76f2`  |
| 3111   | No file  | `be1f037e76f2`  |
| 3103   | No file  | `be1f037e76f2`  |
| 3095   | No file  | `be1f037e76f2`  |
| 3086   | No file  | `be1f037e76f2`  |
| 3072   | No file  | `be1f037e76f2`  |
| 3062   | No file  | `be1f037e76f2`  |
| 3052   | No file  | `be1f037e76f2`  |
| 3045   | Layout 2 | `be1f037e76f2`  |
| 3037   | Layout 2 | `be1f037e76f2`  |
| 3030   | Layout 2 | `be1f037e76f2`  |
| 3021   | Layout 2 | `be1f037e76f2`  |
| 3012   | Layout 2 | `be1f037e76f2`  |
| 3002   | Layout 2 | `be1f037e76f2`  |
| 2995   | Layout 2 | `be1f037e76f2`  |
| 2987   | Layout 2 | `be1f037e76f2`  |
| 2978   | Layout 2 | `be1f037e76f2`  |
| 2970   | Layout 2 | `be1f037e76f2`  |
| 2959   | Layout 2 | `be1f037e76f2`  |
| 2951   | Layout 2 | `be1f037e76f2`  |
| 2942   | Layout 2 | `be1f037e76f2`  |
| 2935   | Layout 2 | `be1f037e76f2`  |
| 2932   | Layout 2 | `be1f037e76f2`  |
| 2923   | Layout 2 | `be1f037e76f2`  |
| 2919   | Layout 2 | `be1f037e76f2`  |
| 2907   | Layout 2 | `be1f037e76f2`  |
| 2900   | Layout 2 | `be1f037e76f2`  |
| 2891   | Layout 2 | `be1f037e76f2`  |
| 2882   | Layout 2 | `be1f037e76f2`  |
| 2872   | Layout 2 | `be1f037e76f2`  |
| 2863   | Layout 2 | `be1f037e76f2`  |
| 2855   | Layout 2 | `be1f037e76f2`  |
| 2849   | Layout 2 | `be1f037e76f2`  |
| 2844   | Layout 2 | `be1f037e76f2`  |
| 2834   | Layout 2 | `be1f037e76f2`  |
| 2825   | Layout 2 | `be1f037e76f2`  |
| 2819   | Layout 2 | `be1f037e76f2`  |
| 2811   | Layout 2 | `be1f037e76f2`  |
| 2803   | Layout 2 | `be1f037e76f2`  |
| 2794   | Layout 2 | `be1f037e76f2`  |
| 2783   | Layout 2 | `be1f037e76f2`  |
| 2774   | Layout 2 | `be1f037e76f2`  |
| 2765   | Layout 2 | `be1f037e76f2`  |
| 2756   | Layout 2 | `be1f037e76f2`  |
| 2750   | Layout 2 | `be1f037e76f2`  |
| 2743   | Layout 2 | `be1f037e76f2`  |
| 2736   | Layout 2 | `be1f037e76f2`  |
| 2726   | Layout 2 | `be1f037e76f2`  |
| 2717   | Layout 2 | `be1f037e76f2`  |
| 2709   | Layout 2 | `be1f037e76f2`  |
| 2703   | Layout 2 | `be1f037e76f2`  |
| 2695   | Layout 2 | `be1f037e76f2`  |
| 2684   | Layout 2 | `be1f037e76f2`  |
| 2672   | Layout 2 | `be1f037e76f2`  |
| 2665   | Layout 2 | `be1f037e76f2`  |
| 2657   | Layout 2 | `be1f037e76f2`  |
| 2649   | Layout 2 | `be1f037e76f2`  |
| 2644   | Layout 2 | `be1f037e76f2`  |
| 2637   | Layout 2 | `be1f037e76f2`  |
| 2629   | Layout 2 | `be1f037e76f2`  |
| 2619   | Layout 2 | `be1f037e76f2`  |
| 2612   | Layout 2 | `be1f037e76f2`  |
| 2606   | Layout 2 | `be1f037e76f2`  |
| 2602   | Layout 2 | `be1f037e76f2`  |
| 2601   | Layout 2 | `be1f037e76f2`  |
| 2592   | Layout 2 | `be1f037e76f2`  |
| 2583   | Layout 2 | `be1f037e76f2`  |
| 2575   | Layout 2 | `be1f037e76f2`  |
| 2567   | Layout 2 | `be1f037e76f2`  |
| 2560   | Layout 2 | `be1f037e76f2`  |
| 2553   | Layout 2 | `be1f037e76f2`  |
| 2545   | Layout 2 | `be1f037e76f2`  |
| 2538   | Layout 2 | `be1f037e76f2`  |
| 2529   | Layout 2 | `be1f037e76f2`  |
| 2519   | Layout 2 | `be1f037e76f2`  |
| 2513   | Layout 2 | `be1f037e76f2`  |
| 2510   | Layout 2 | `be1f037e76f2`  |
| 2507   | Layout 2 | `be1f037e76f2`  |
| 2503   | Layout 2 | `be1f037e76f2`  |
| 2498   | Layout 2 | `be1f037e76f2`  |
| 2492   | Layout 2 | `be1f037e76f2`  |
| 2487   | Layout 2 | `be1f037e76f2`  |
| 2480   | Layout 2 | `be1f037e76f2`  |
| 2474   | Layout 2 | `be1f037e76f2`  |
| 2468   | Layout 2 | `be1f037e76f2`  |
| 2460   | Layout 2 | `be1f037e76f2`  |
| 2453   | Layout 2 | `be1f037e76f2`  |
| 2444   | Layout 2 | `be1f037e76f2`  |
| 2438   | Layout 2 | `be1f037e76f2`  |
| 2434   | Layout 2 | `be1f037e76f2`  |
| 2429   | Layout 2 | `be1f037e76f2`  |
| 2421   | Layout 2 | `be1f037e76f2`  |
| 2414   | Layout 2 | `be1f037e76f2`  |
| 2407   | Layout 2 | `be1f037e76f2`  |
| 2401   | Layout 2 | `be1f037e76f2`  |
| 2397   | Layout 2 | `be1f037e76f2`  |
| 2393   | Layout 2 | `be1f037e76f2`  |
| 2384   | Layout 2 | `be1f037e76f2`  |
| 2378   | Layout 2 | `be1f037e76f2`  |
| 2372   | Layout 2 | `be1f037e76f2`  |
| 2358   | Layout 2 | `be1f037e76f2`  |
| 2352   | Layout 2 | `be1f037e76f2`  |
| 2347   | Layout 2 | `be1f037e76f2`  |
| 2343   | Layout 2 | `be1f037e76f2`  |
| 2335   | Layout 2 | `be1f037e76f2`  |
| 2327   | Layout 2 | `be1f037e76f2`  |
| 2324   | Layout 2 | `be1f037e76f2`  |
| 2319   | Layout 2 | `be1f037e76f2`  |
| 2313   | Layout 2 | `be1f037e76f2`  |
| 2308   | Layout 2 | `be1f037e76f2`  |
| 2302   | Layout 2 | `be1f037e76f2`  |
| 2295   | Layout 2 | `be1f037e76f2`  |
| 2290   | Layout 2 | `be1f037e76f2`  |
| 2284   | Layout 2 | `be1f037e76f2`  |
| 2276   | Layout 2 | `be1f037e76f2`  |
| 2269   | Layout 2 | `be1f037e76f2`  |
| 2259   | Layout 2 | `be1f037e76f2`  |
| 2250   | Layout 2 | `be1f037e76f2`  |
| 2243   | Layout 2 | `be1f037e76f2`  |
| 2235   | Layout 2 | `be1f037e76f2`  |
| 2229   | Layout 2 | `be1f037e76f2`  |
| 2224   | Layout 2 | `be1f037e76f2`  |
| 2218   | Layout 2 | `be1f037e76f2`  |
| 2215   | Layout 2 | `be1f037e76f2`  |
| 2207   | Layout 2 | `be1f037e76f2`  |
| 2203   | Layout 2 | `be1f037e76f2`  |
| 2196   | Layout 2 | `be1f037e76f2`  |
| 2192   | Layout 2 | `be1f037e76f2`  |
| 2189   | Layout 2 | `be1f037e76f2`  |
| 2183   | Layout 2 | `be1f037e76f2`  |
| 2179   | Layout 2 | `be1f037e76f2`  |
| 2171   | Layout 2 | `be1f037e76f2`  |
| 2163   | Layout 2 | `be1f037e76f2`  |
| 2156   | Layout 2 | `be1f037e76f2`  |
| 2151   | Layout 2 | `be1f037e76f2`  |
| 2147   | Layout 2 | `be1f037e76f2`  |
| 2142   | Layout 2 | `be1f037e76f2`  |
| 2138   | Layout 2 | `be1f037e76f2`  |
| 2134   | Layout 2 | `be1f037e76f2`  |
| 2130   | Layout 2 | `be1f037e76f2`  |
| 2122   | Layout 2 | `be1f037e76f2`  |
| 2107   | Layout 2 | `be1f037e76f2`  |
| 2098   | Layout 2 | `be1f037e76f2`  |
| 2089   | Layout 2 | `be1f037e76f2`  |
| 2081   | Layout 2 | `be1f037e76f2`  |
| 2073   | Layout 2 | `be1f037e76f2`  |
| 2067   | Layout 2 | `be1f037e76f2`  |
| 2063   | Layout 2 | `be1f037e76f2`  |
| 2059   | Layout 2 | `be1f037e76f2`  |
| 2052   | Layout 2 | `be1f037e76f2`  |
| 2044   | Layout 2 | `be1f037e76f2`  |
| 2039   | Layout 2 | `be1f037e76f2`  |
| 2032   | Layout 2 | `be1f037e76f2`  |
| 2025   | Layout 2 | `be1f037e76f2`  |
| 2011   | Layout 2 | `be1f037e76f2`  |
| 2005   | Layout 2 | `be1f037e76f2`  |
| 2000   | Layout 2 | `be1f037e76f2`  |
| 1996   | Layout 2 | `be1f037e76f2`  |
| 1991   | Layout 2 | `be1f037e76f2`  |
| 1985   | Layout 2 | `be1f037e76f2`  |
| 1980   | Layout 2 | `be1f037e76f2`  |
| 1969   | Layout 2 | `be1f037e76f2`  |
| 1964   | Layout 2 | `be1f037e76f2`  |
| 1958   | Layout 2 | `be1f037e76f2`  |
| 1950   | Layout 2 | `be1f037e76f2`  |
| 1945   | Layout 2 | `be1f037e76f2`  |
| 1937   | Layout 2 | `be1f037e76f2`  |
| 1933   | Layout 2 | `be1f037e76f2`  |
| 1927   | Layout 2 | `be1f037e76f2`  |
| 1921   | Layout 2 | `be1f037e76f2`  |
| 1914   | Layout 2 | `be1f037e76f2`  |
| 1908   | Layout 2 | `be1f037e76f2`  |
| 1897   | Layout 2 | `be1f037e76f2`  |
| 1892   | Layout 2 | `be1f037e76f2`  |
| 1886   | Layout 2 | `be1f037e76f2`  |
| 1881   | Layout 2 | `be1f037e76f2`  |
| 1871   | Layout 2 | `be1f037e76f2`  |
| 1866   | Layout 2 | `be1f037e76f2`  |
| 1862   | Layout 2 | `be1f037e76f2`  |
| 1854   | Layout 2 | `be1f037e76f2`  |
| 1846   | Layout 2 | `be1f037e76f2`  |
| 1838   | Layout 2 | `be1f037e76f2`  |
| 1832   | Layout 2 | `be1f037e76f2`  |
| 1826   | Layout 2 | `be1f037e76f2`  |
| 1822   | Layout 2 | `be1f037e76f2`  |
| 1818   | Layout 2 | `be1f037e76f2`  |
| 1804   | Layout 2 | `be1f037e76f2`  |
| 1794   | Layout 2 | `be1f037e76f2`  |
| 1790   | Layout 2 | `be1f037e76f2`  |
| 1784   | Layout 2 | `be1f037e76f2`  |
| 1774   | Layout 2 | `be1f037e76f2`  |
| 1771   | Layout 2 | `be1f037e76f2`  |
| 1762   | Layout 2 | `be1f037e76f2`  |
| 1759   | Layout 2 | `be1f037e76f2`  |
| 1754   | Layout 2 | `be1f037e76f2`  |
| 1749   | Layout 2 | `be1f037e76f2`  |
| 1743   | Layout 2 | `be1f037e76f2`  |
| 1737   | Layout 2 | `be1f037e76f2`  |
| 1731   | Layout 2 | `be1f037e76f2`  |
| 1725   | Layout 2 | `be1f037e76f2`  |
| 1717   | Layout 2 | `be1f037e76f2`  |
| 1710   | Layout 2 | `be1f037e76f2`  |
| 1704   | Layout 2 | `be1f037e76f2`  |
| 1698   | Layout 2 | `be1f037e76f2`  |
| 1690   | Layout 2 | `be1f037e76f2`  |
| 1685   | Layout 2 | `be1f037e76f2`  |
| 1680   | Layout 2 | `be1f037e76f2`  |
| 1674   | Layout 2 | `be1f037e76f2`  |
| 1668   | Layout 2 | `be1f037e76f2`  |
| 1659   | Layout 2 | `be1f037e76f2`  |
| 1649   | Layout 2 | `be1f037e76f2`  |
| 1642   | Layout 2 | `be1f037e76f2`  |
| 1636   | Layout 2 | `be1f037e76f2`  |
| 1628   | Layout 2 | `be1f037e76f2`  |
| 1622   | Layout 2 | `be1f037e76f2`  |
| 1614   | Layout 2 | `be1f037e76f2`  |
| 1608   | Layout 2 | `be1f037e76f2`  |
| 1602   | Layout 2 | `be1f037e76f2`  |
| 1598   | Layout 2 | `be1f037e76f2`  |
| 1594   | Layout 2 | `be1f037e76f2`  |
| 1590   | Layout 2 | `be1f037e76f2`  |
| 1587   | Layout 2 | `be1f037e76f2`  |
| 1584   | Layout 2 | `be1f037e76f2`  |
| 1579   | Layout 2 | `be1f037e76f2`  |
| 1572   | Layout 2 | `be1f037e76f2`  |
| 1565   | Layout 2 | `be1f037e76f2`  |
| 1559   | Layout 2 | `be1f037e76f2`  |
| 1554   | Layout 2 | `be1f037e76f2`  |
| 1547   | Layout 2 | `be1f037e76f2`  |
| 1537   | Layout 2 | `be1f037e76f2`  |
| 1529   | Layout 2 | `be1f037e76f2`  |
| 1524   | Layout 2 | `be1f037e76f2`  |
| 1519   | Layout 2 | `be1f037e76f2`  |
| 1509   | Layout 2 | `be1f037e76f2`  |
| 1506   | Layout 2 | `be1f037e76f2`  |
| 1504   | Layout 2 | `be1f037e76f2`  |
| 1500   | Layout 2 | `be1f037e76f2`  |
| 1493   | Layout 2 | `be1f037e76f2`  |
| 1489   | Layout 2 | `be1f037e76f2`  |
| 1485   | Layout 2 | `be1f037e76f2`  |
| 1481   | Layout 2 | `be1f037e76f2`  |
| 1474   | Layout 2 | `be1f037e76f2`  |
| 1466   | Layout 2 | `be1f037e76f2`  |
| 1462   | Layout 2 | `be1f037e76f2`  |
| 1459   | Layout 2 | `be1f037e76f2`  |
| 1453   | Layout 2 | `be1f037e76f2`  |
| 1450   | Layout 2 | `be1f037e76f2`  |
| 1445   | Layout 2 | `be1f037e76f2`  |
| 1439   | Layout 2 | `be1f037e76f2`  |
| 1433   | Layout 2 | `be1f037e76f2`  |
| 1430   | Layout 2 | `be1f037e76f2`  |
| 1426   | Layout 2 | `be1f037e76f2`  |
| 1421   | Layout 2 | `be1f037e76f2`  |
| 1417   | Layout 2 | `be1f037e76f2`  |
| 1416   | Layout 2 | `be1f037e76f2`  |
| 1409   | Layout 2 | `be1f037e76f2`  |
| 1405   | Layout 2 | `be1f037e76f2`  |
| 1401   | Layout 2 | `be1f037e76f2`  |
| 1396   | Layout 2 | `be1f037e76f2`  |
| 1391   | Layout 2 | `be1f037e76f2`  |
| 1390   | Layout 2 | `be1f037e76f2`  |
| 1386   | Layout 2 | `be1f037e76f2`  |
| 1381   | Layout 2 | `be1f037e76f2`  |
| 1379   | Layout 2 | `be1f037e76f2`  |
| 1372   | Layout 2 | `be1f037e76f2`  |
| 1366   | Layout 2 | `be1f037e76f2`  |
| 1364   | Layout 2 | `be1f037e76f2`  |
| 1363   | Layout 2 | `be1f037e76f2`  |
| 1360   | Layout 2 | `be1f037e76f2`  |
| 1358   | Layout 2 | `be1f037e76f2`  |
| 1355   | Layout 2 | `be1f037e76f2`  |
| 1351   | Layout 2 | `be1f037e76f2`  |
| 1348   | Layout 2 | `be1f037e76f2`  |
| 1346   | Layout 2 | `be1f037e76f2`  |
| 1341   | No file  | `be1f037e76f2`  |
| 1340   | No file  | `be1f037e76f2`  |
| 1338   | No file  | `be1f037e76f2`  |
| 1335   | No file  | `be1f037e76f2`  |
| 1333   | No file  | `be1f037e76f2`  |
| 1329   | No file  | `be1f037e76f2`  |
| 1327   | No file  | `be1f037e76f2`  |
| 1324   | No file  | `be1f037e76f2`  |
| 1321   | No file  | `be1f037e76f2`  |
| 1319   | No file  | `be1f037e76f2`  |
| 1318   | No file  | `be1f037e76f2`  |
| 1316   | No file  | `be1f037e76f2`  |
| 1313   | No file  | `be1f037e76f2`  |
| 1311   | No file  | `be1f037e76f2`  |
| 1309   | Layout 2 | `be1f037e76f2`  |
| 1304   | Layout 2 | `be1f037e76f2`  |
| 1292   | Layout 2 | `be1f037e76f2`  |
| 1286   | Layout 2 | `be1f037e76f2`  |
| 1280   | Layout 2 | `be1f037e76f2`  |
| 1276   | Layout 2 | `be1f037e76f2`  |
| 1267   | Layout 2 | `be1f037e76f2`  |
| 1261   | Layout 2 | `be1f037e76f2`  |
| 1256   | Layout 2 | `be1f037e76f2`  |
| 1250   | Layout 2 | `be1f037e76f2`  |
| 1246   | Layout 2 | `be1f037e76f2`  |
| 1239   | Layout 2 | `be1f037e76f2`  |
| 1230   | Layout 2 | `be1f037e76f2`  |
| 1226   | Layout 2 | `be1f037e76f2`  |
| 1220   | Layout 2 | `be1f037e76f2`  |
| 1217   | Layout 2 | `be1f037e76f2`  |
| 1211   | Layout 2 | `be1f037e76f2`  |
| 1210   | Layout 2 | `be1f037e76f2`  |
| 1208   | Layout 2 | `be1f037e76f2`  |
| 1203   | Layout 2 | `be1f037e76f2`  |
| 1197   | Layout 2 | `be1f037e76f2`  |
| 1194   | Layout 1 | `be1f037e76f2`  |
| 1192   | Layout 1 | `be1f037e76f2`  |
| 1187   | Layout 1 | `be1f037e76f2`  |
| 1183   | Layout 1 | `be1f037e76f2`  |
| 1177   | Layout 1 | `be1f037e76f2`  |
| 1173   | Layout 1 | `be1f037e76f2`  |
| 1167   | Layout 1 | `be1f037e76f2`  |
| 1164   | Layout 1 | `be1f037e76f2`  |
| 1156   | Layout 1 | `be1f037e76f2`  |
| 1149   | Layout 1 | `be1f037e76f2`  |
| 1144   | Layout 1 | `be1f037e76f2`  |
| 1137   | Layout 1 | `be1f037e76f2`  |
| 1132   | Layout 1 | `be1f037e76f2`  |
| 1127   | Layout 1 | `be1f037e76f2`  |
| 1122   | Layout 1 | `be1f037e76f2`  |
| 1118   | Layout 1 | `be1f037e76f2`  |
| 1114   | No file  | `be1f037e76f2`  |
| 1109   | Layout 1 | `be1f037e76f2`  |
| 1102   | No file  | `be1f037e76f2`  |
| 1096   | No file  | `be1f037e76f2`  |
| 1088   | No file  | `be1f037e76f2`  |
| 1081   | No file  | `be1f037e76f2`  |
| 1076   | No file  | `be1f037e76f2`  |
| 1069   | No file  | `be1f037e76f2`  |
| 1064   | No file  | `be1f037e76f2`  |
| 1058   | No file  | `be1f037e76f2`  |
| 1051   | No file  | `be1f037e76f2`  |
| 1044   | No file  | `be1f037e76f2`  |
| 1036   | No file  | `be1f037e76f2`  |
| 1026   | No file  | `be1f037e76f2`  |
| 1016   | No file  | `be1f037e76f2`  |
| 1009   | No file  | `be1f037e76f2`  |
| 1005   | No file  | `be1f037e76f2`  |
| 1000   | No file  | `be1f037e76f2`  |
| 998    | No file  | `be1f037e76f2`  |
| 990    | No file  | `be1f037e76f2`  |
| 979    | No file  | `be1f037e76f2`  |
| 972    | No file  | `be1f037e76f2`  |
| 963    | No file  | `be1f037e76f2`  |
| 955    | No file  | `be1f037e76f2`  |
| 946    | No file  | `be1f037e76f2`  |
| 938    | No file  | `be1f037e76f2`  |
| 927    | No file  | `be1f037e76f2`  |
| 911    | No file  | `be1f037e76f2`  |
| 904    | No file  | `be1f037e76f2`  |
| 899    | No file  | `be1f037e76f2`  |
| 894    | No file  | `be1f037e76f2`  |
| 885    | No file  | `be1f037e76f2`  |
| 879    | No file  | `be1f037e76f2`  |
| 872    | No file  | `be1f037e76f2`  |
| 864    | No file  | `be1f037e76f2`  |
| 855    | No file  | `be1f037e76f2`  |
| 853    | No file  | `be1f037e76f2`  |
| 845    | No file  | `be1f037e76f2`  |
| 837    | No file  | `be1f037e76f2`  |
| 829    | No file  | `be1f037e76f2`  |
| 822    | No file  | `be1f037e76f2`  |
| 814    | No file  | `be1f037e76f2`  |
| 805    | No file  | `be1f037e76f2`  |
| 794    | No file  | `be1f037e76f2`  |
| 787    | No file  | `be1f037e76f2`  |
| 780    | No file  | `be1f037e76f2`  |
| 771    | No file  | `be1f037e76f2`  |
| 760    | No file  | `be1f037e76f2`  |
| 748    | No file  | `be1f037e76f2`  |
| 741    | No file  | `be1f037e76f2`  |
| 736    | No file  | `be1f037e76f2`  |
| 731    | No file  | `be1f037e76f2`  |
| 723    | No file  | `be1f037e76f2`  |
| 711    | No file  | `be1f037e76f2`  |
| 707    | No file  | `be1f037e76f2`  |
| 697    | No file  | `be1f037e76f2`  |
| 689    | No file  | `be1f037e76f2`  |
| 683    | No file  | `be1f037e76f2`  |
| 678    | No file  | `be1f037e76f2`  |
| 670    | No file  | `be1f037e76f2`  |
| 661    | No file  | `be1f037e76f2`  |
| 656    | No file  | `be1f037e76f2`  |
| 652    | No file  | `be1f037e76f2`  |
| 643    | No file  | `be1f037e76f2`  |
| 637    | No file  | `be1f037e76f2`  |
| 630    | No file  | `be1f037e76f2`  |
| 627    | No file  | `be1f037e76f2`  |
| 621    | No file  | `be1f037e76f2`  |
| 617    | No file  | `be1f037e76f2`  |
| 615    | No file  | `be1f037e76f2`  |
| 606    | No file  | `be1f037e76f2`  |
| 599    | No file  | `be1f037e76f2`  |
| 592    | No file  | `be1f037e76f2`  |
| 586    | No file  | `be1f037e76f2`  |
| 577    | No file  | `be1f037e76f2`  |
| 569    | No file  | `be1f037e76f2`  |
| 561    | No file  | `be1f037e76f2`  |
| 554    | No file  | `be1f037e76f2`  |
| 542    | No file  | `be1f037e76f2`  |
| 532    | No file  | `be1f037e76f2`  |
| 531    | No file  | `be1f037e76f2`  |
| 526    | No file  | `be1f037e76f2`  |
| 521    | No file  | `be1f037e76f2`  |
| 517    | No file  | `be1f037e76f2`  |
| 510    | No file  | `be1f037e76f2`  |
| 508    | No file  | `be1f037e76f2`  |
| 504    | No file  | `be1f037e76f2`  |
| 497    | No file  | `be1f037e76f2`  |
| 491    | No file  | `be1f037e76f2`  |
| 485    | No file  | `be1f037e76f2`  |
| 478    | No file  | `be1f037e76f2`  |
| 472    | No file  | `be1f037e76f2`  |
| 466    | No file  | `be1f037e76f2`  |
| 457    | No file  | `be1f037e76f2`  |
| 452    | No file  | `be1f037e76f2`  |
| 449    | No file  | `be1f037e76f2`  |
| 435    | No file  | `be1f037e76f2`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                             |
| --------------------- | -------- | -------------------------------------------------------------------------------- |
| `itemmeshoffset.dbss` | Optional | `mesh_key -> (data_offset, data_size)` of every row. The parser works without it |

All multi-byte values are little-endian.

## Layout 2

### File Layout

No `PABR` magic and no string table. The file ends after the last row.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 23 bytes + mesh and effect file text)

| Offset             | Type | Field                       | Notes                                                                          |
| ------------------ | ---- | --------------------------- | ------------------------------------------------------------------------------ |
| `+0x00`            | u16  | mesh_key                    | Item mesh key, unique per row                                                  |
| `+0x02`            | str8 | mesh_file                   | Lowercase `.pac` path under `character/model/`                                 |
| `mesh_file+0x00`   | u8   | weapon_material             | Weapon material, see [Materials](../bss/itemmeshstaticstatus_bss.md#materials) |
| `mesh_file+0x01`   | u8   | weapon_material_convert_key | `0` on every row of clients 1784 and 2000, `1` on 11 rows of client 2302       |
| `mesh_file+0x02`   | u8   | armor_material              | Armor material, see the same section                                           |
| `mesh_file+0x03`   | str8 | effect_file                 | Empty on most rows                                                             |
| `effect_file+0x00` | u8   | adult                       | Age rating: `0` all ages, `1` age 19 and over (619 rows, client 1784)          |
| `effect_file+0x01` | u8   | effects_change_type         | `1` when the mesh has a model per enhancement level (69 rows, client 1784)     |

### `itemmeshoffset.dbss`

`PABR` index with 10-byte rows.

| Offset              | Type              | Field              | Notes                                               |
| ------------------- | ----------------- | ------------------ | --------------------------------------------------- |
| `+0x00`             | char[4]           | magic              | ASCII `PABR`                                        |
| `+0x04`             | u32               | count              | Equals the `itemmesh.dbss` count                    |
| `+0x08`             | Offset Row[count] | rows               | See Offset Row                                      |
| `rows+0x00`         | String Table      | string_table       | The PABR string table, present but empty            |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`, `8 + 10 x count` |
| `string_table+0x04` | u32               | zero               | Always `0`                                          |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                            |
| ------- | ---- | ----------- | ---------------------------------------------------------------- |
| `+0x00` | u16  | mesh_key    | Key of the row it points at                                      |
| `+0x02` | u32  | data_offset | Absolute offset of the row in `itemmesh.dbss`, at its `mesh_key` |
| `+0x06` | u32  | data_size   | The whole row, `0` on every row of a Layout 1 client             |

Read by `parse_pabr_offset_rows()` in `_common/pabr_offset.py`.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 1

A `PABR` file. The row holds the same fields in the same order, with the two
texts as string table indexes. The index file is the one of Layout 2 with
`data_size` `0`.

### File Layout

| Offset              | Type         | Field              | Notes                             |
| ------------------- | ------------ | ------------------ | --------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                      |
| `+0x04`             | u32          | count              | Number of rows                    |
| `+0x08`             | Row[count]   | rows               | See Row                           |
| `rows+0x00`         | String Table | string_table       | See String Table                  |
| `string_table+0x00` | u32          | string_table_start | Absolute offset of `string_count` |
| `string_table+0x04` | u32          | zero               | Always `0`                        |

### Row (15 bytes)

| Offset  | Type | Field                       | Notes                                                               |
| ------- | ---- | --------------------------- | ------------------------------------------------------------------- |
| `+0x00` | u16  | mesh_key                    |                                                                     |
| `+0x02` | u32  | mesh_file_ref               | String table index of the `.pac` path                               |
| `+0x06` | u8   | weapon_material             |                                                                     |
| `+0x07` | u8   | weapon_material_convert_key | `0` on every row (clients 1109 and 1194)                            |
| `+0x08` | u8   | armor_material              |                                                                     |
| `+0x09` | u32  | effect_file_ref             | String table index of the effect file, an empty string on most rows |
| `+0x0D` | u8   | adult                       |                                                                     |
| `+0x0E` | u8   | effects_change_type         |                                                                     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                          |
| ------- | ------------------ | ------------ | ------------------------------ |
| `+0x00` | u32                | string_count | Number of strings              |
| `+0x04` | pstr[string_count] | strings      | The mesh and effect file texts |

## Field Names

The names are those of
[`itemmeshstaticstatus.bss`](../bss/itemmeshstaticstatus_bss.md#field-names),
from the `Item_Mesh_Table` sheet of the version 1784 server datasheets. That
sheet has 14,599 rows and shares 12,552 keys with the 12,680 rows of client
1784:

| Field                       | Column                     | Same value (client 1784)        |
| --------------------------- | -------------------------- | ------------------------------- |
| mesh_key                    | `Index`                    | 12,552 shared keys              |
| mesh_file                   | `UseMeshFile`              | 12,549 (compared in lower case) |
| weapon_material             | `WeaponMaterial`           | 12,552                          |
| weapon_material_convert_key | `WeaponMaterialConvertKey` | 12,552                          |
| armor_material              | `ArmorMaterial`            | 12,552                          |
| effect_file                 | `UseEffectFile`            | 12,552 (`<null>` read as empty) |
| adult                       | `Adult`                    | 12,552                          |
| effects_change_type         | `EffectsChangeType`        | 12,552                          |

The three `mesh_file` misses (keys `17822`, `19114` and `48447`) have a
trailing space in the sheet. The developer comment on
`WeaponMaterialConvertKey` calls it the key of the weapon draw and sheathe
sound.

## Notes

- The handler (`_dbss/itemmesh/`) shows the columns of
  `itemmeshstaticstatus.bss` without its Items column. The item list comes
  from an index over `itemenchant.dbss` that has no entries on these clients.
