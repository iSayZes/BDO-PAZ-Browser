# `enchantfailcountexpstaticstatus.bss` Format

## Purpose

How many enhancement fail stacks a fed item adds, by the stack it is fed at.
Each record holds one `stack` and, for every feed key and enhancement level of
[fairyfeedenchantfailcount.bss](fairyfeedenchantfailcount_bss.md), the stacks
gained (`feed_value`). The gain falls as the stack rises and is non-zero only
inside that entry's stack range (see Stack Ranges). Client 1784 ships a different
table under the same stem: the EXP needed per fail stack, from the
`FairyFeed_Range` developer sheet (Layout 1).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                         | Bytes  | Records                              | Row bytes |
| ------ | -------------- | -------------------------------------------- | ------ | ------------------------------------ | --------- |
| 2      | 1081 and later | `enchantfailcountexpstaticstatus.bss`        | 39,620 | 400 Record, 2,800 Group, 3,600 Entry | 5         |
| 1      | 1286 to 3212   | `enchantfailcountexpstaticstatus.dbss`       | 5,140  | 321 Row                              | 16        |
| 1      | 1286 to 3212   | `enchantfailcountexpstaticstatusoffset.dbss` | 5,140  | 321 Offset Row                       | 16        |

| Layout | File                                         | Known             | Unknown    |
| ------ | -------------------------------------------- | ----------------- | ---------- |
| 2      | `enchantfailcountexpstaticstatus.bss`        | 39,620 B (100.0%) | 0 B (0.0%) |
| 1      | `enchantfailcountexpstaticstatus.dbss`       | 5,140 B (100.0%)  | 0 B (0.0%) |
| 1      | `enchantfailcountexpstaticstatusoffset.dbss` | 5,140 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `da70dc5b63cb`  |
| 3561   | Layout 2             | `da70dc5b63cb`  |
| 3537   | Layout 2             | `da70dc5b63cb`  |
| 3483   | Layout 2             | `da70dc5b63cb`  |
| 3482   | Layout 2             | `da70dc5b63cb`  |
| 3474   | Layout 2             | `da70dc5b63cb`  |
| 3473   | Layout 2             | `da70dc5b63cb`  |
| 3464   | Layout 2             | `da70dc5b63cb`  |
| 3458   | Layout 2             | `da70dc5b63cb`  |
| 3454   | Layout 2             | `da70dc5b63cb`  |
| 3444   | Layout 2             | `da70dc5b63cb`  |
| 3435   | Layout 2             | `da70dc5b63cb`  |
| 3426   | Layout 2             | `da70dc5b63cb`  |
| 3418   | Layout 2             | `da70dc5b63cb`  |
| 3412   | Layout 2             | `da70dc5b63cb`  |
| 3402   | Layout 2             | `da70dc5b63cb`  |
| 3396   | Layout 2             | `da70dc5b63cb`  |
| 3387   | Layout 2             | `da70dc5b63cb`  |
| 3381   | Layout 2             | `da70dc5b63cb`  |
| 3373   | Layout 2             | `da70dc5b63cb`  |
| 3364   | Layout 2             | `da70dc5b63cb`  |
| 3356   | Layout 2             | `da70dc5b63cb`  |
| 3349   | Layout 2             | `da70dc5b63cb`  |
| 3342   | Layout 2             | `da70dc5b63cb`  |
| 3335   | Layout 2             | `da70dc5b63cb`  |
| 3326   | Layout 2             | `da70dc5b63cb`  |
| 3321   | Layout 2             | `da70dc5b63cb`  |
| 3314   | Layout 2             | `da70dc5b63cb`  |
| 3303   | Layout 2             | `da70dc5b63cb`  |
| 3302   | Layout 2             | `da70dc5b63cb`  |
| 3293   | Layout 2             | `da70dc5b63cb`  |
| 3283   | Layout 2             | `da70dc5b63cb`  |
| 3275   | Layout 2             | `da70dc5b63cb`  |
| 3267   | Layout 2             | `da70dc5b63cb`  |
| 3258   | Layout 2             | `da70dc5b63cb`  |
| 3251   | Layout 2             | `da70dc5b63cb`  |
| 3242   | Layout 2             | `da70dc5b63cb`  |
| 3235   | Layout 2             | `da70dc5b63cb`  |
| 3229   | Layout 2             | `da70dc5b63cb`  |
| 3212   | Layout 1             | `da70dc5b63cb`  |
| 3203   | Layout 1             | `da70dc5b63cb`  |
| 3193   | Layout 1             | `da70dc5b63cb`  |
| 3186   | Layout 1             | `da70dc5b63cb`  |
| 3177   | Layout 1             | `da70dc5b63cb`  |
| 3169   | Layout 1             | `da70dc5b63cb`  |
| 3158   | Layout 1             | `da70dc5b63cb`  |
| 3151   | Layout 1             | `da70dc5b63cb`  |
| 3144   | Layout 1             | `da70dc5b63cb`  |
| 3133   | Layout 1             | `da70dc5b63cb`  |
| 3125   | Layout 1             | `da70dc5b63cb`  |
| 3118   | Layout 1             | `da70dc5b63cb`  |
| 3111   | Layout 1             | `da70dc5b63cb`  |
| 3103   | Layout 1             | `da70dc5b63cb`  |
| 3095   | Layout 1             | `da70dc5b63cb`  |
| 3086   | Layout 1             | `da70dc5b63cb`  |
| 3072   | Layout 1             | `da70dc5b63cb`  |
| 3062   | Layout 1             | `da70dc5b63cb`  |
| 3052   | Layout 1             | `da70dc5b63cb`  |
| 3045   | Layout 1             | `da70dc5b63cb`  |
| 3037   | Layout 1             | `da70dc5b63cb`  |
| 3030   | Layout 1             | `da70dc5b63cb`  |
| 3021   | Layout 1             | `da70dc5b63cb`  |
| 3012   | Layout 1             | `da70dc5b63cb`  |
| 3002   | Layout 1             | `da70dc5b63cb`  |
| 2995   | Layout 1             | `da70dc5b63cb`  |
| 2987   | Layout 1             | `da70dc5b63cb`  |
| 2978   | Layout 1             | `da70dc5b63cb`  |
| 2970   | Layout 1             | `da70dc5b63cb`  |
| 2959   | Layout 1             | `da70dc5b63cb`  |
| 2951   | Layout 1             | `da70dc5b63cb`  |
| 2942   | Layout 1             | `da70dc5b63cb`  |
| 2935   | Layout 1             | `da70dc5b63cb`  |
| 2932   | Layout 1             | `da70dc5b63cb`  |
| 2923   | Layout 1             | `da70dc5b63cb`  |
| 2919   | Layout 1             | `da70dc5b63cb`  |
| 2907   | Layout 1             | `da70dc5b63cb`  |
| 2900   | Layout 1             | `da70dc5b63cb`  |
| 2891   | Layout 1             | `da70dc5b63cb`  |
| 2882   | Layout 1             | `da70dc5b63cb`  |
| 2872   | Layout 1             | `da70dc5b63cb`  |
| 2863   | Layout 1             | `da70dc5b63cb`  |
| 2855   | Layout 1             | `da70dc5b63cb`  |
| 2849   | Layout 1             | `da70dc5b63cb`  |
| 2844   | Layout 1             | `da70dc5b63cb`  |
| 2834   | Layout 1             | `da70dc5b63cb`  |
| 2825   | Layout 1             | `da70dc5b63cb`  |
| 2819   | Layout 1             | `da70dc5b63cb`  |
| 2811   | Layout 1             | `da70dc5b63cb`  |
| 2803   | Layout 1             | `da70dc5b63cb`  |
| 2794   | Layout 1             | `da70dc5b63cb`  |
| 2783   | Layout 1             | `da70dc5b63cb`  |
| 2774   | Layout 1             | `da70dc5b63cb`  |
| 2765   | Layout 1             | `da70dc5b63cb`  |
| 2756   | Layout 1             | `da70dc5b63cb`  |
| 2750   | Layout 1             | `da70dc5b63cb`  |
| 2743   | Layout 1             | `da70dc5b63cb`  |
| 2736   | Layout 1             | `da70dc5b63cb`  |
| 2726   | Layout 1             | `da70dc5b63cb`  |
| 2717   | Layout 1             | `da70dc5b63cb`  |
| 2709   | Layout 1             | `da70dc5b63cb`  |
| 2703   | Layout 1             | `da70dc5b63cb`  |
| 2695   | Layout 1             | `da70dc5b63cb`  |
| 2684   | Layout 1             | `da70dc5b63cb`  |
| 2672   | Layout 1             | `da70dc5b63cb`  |
| 2665   | Layout 1             | `da70dc5b63cb`  |
| 2657   | Layout 1             | `da70dc5b63cb`  |
| 2649   | Layout 1             | `da70dc5b63cb`  |
| 2644   | Layout 1             | `da70dc5b63cb`  |
| 2637   | Layout 1             | `da70dc5b63cb`  |
| 2629   | Layout 1             | `da70dc5b63cb`  |
| 2619   | Layout 1             | `da70dc5b63cb`  |
| 2612   | Layout 1             | `da70dc5b63cb`  |
| 2606   | Layout 1             | `da70dc5b63cb`  |
| 2602   | Layout 1             | `da70dc5b63cb`  |
| 2601   | Layout 1             | `da70dc5b63cb`  |
| 2592   | Layout 1             | `da70dc5b63cb`  |
| 2583   | Layout 1             | `da70dc5b63cb`  |
| 2575   | Layout 1             | `da70dc5b63cb`  |
| 2567   | Layout 1             | `da70dc5b63cb`  |
| 2560   | Layout 1             | `da70dc5b63cb`  |
| 2553   | Layout 1             | `da70dc5b63cb`  |
| 2545   | Layout 1             | `da70dc5b63cb`  |
| 2538   | Layout 1             | `da70dc5b63cb`  |
| 2529   | Layout 1             | `da70dc5b63cb`  |
| 2519   | Layout 1             | `da70dc5b63cb`  |
| 2513   | Layout 1             | `da70dc5b63cb`  |
| 2510   | Layout 1             | `da70dc5b63cb`  |
| 2507   | Layout 1             | `da70dc5b63cb`  |
| 2503   | Layout 1             | `da70dc5b63cb`  |
| 2498   | Layout 1             | `da70dc5b63cb`  |
| 2492   | Layout 1             | `da70dc5b63cb`  |
| 2487   | Layout 1             | `da70dc5b63cb`  |
| 2480   | Layout 1             | `da70dc5b63cb`  |
| 2474   | Layout 1             | `da70dc5b63cb`  |
| 2468   | Layout 1             | `da70dc5b63cb`  |
| 2460   | Layout 1             | `da70dc5b63cb`  |
| 2453   | Layout 1             | `da70dc5b63cb`  |
| 2444   | Layout 1             | `da70dc5b63cb`  |
| 2438   | Layout 1             | `da70dc5b63cb`  |
| 2434   | Layout 1             | `da70dc5b63cb`  |
| 2429   | Layout 1             | `da70dc5b63cb`  |
| 2421   | Layout 1             | `da70dc5b63cb`  |
| 2414   | Layout 1             | `da70dc5b63cb`  |
| 2407   | Layout 1             | `da70dc5b63cb`  |
| 2401   | Layout 1             | `da70dc5b63cb`  |
| 2397   | Layout 1             | `da70dc5b63cb`  |
| 2393   | Layout 1             | `da70dc5b63cb`  |
| 2384   | Layout 1             | `da70dc5b63cb`  |
| 2378   | Layout 1             | `da70dc5b63cb`  |
| 2372   | Layout 1             | `da70dc5b63cb`  |
| 2358   | Layout 1             | `da70dc5b63cb`  |
| 2352   | Layout 1             | `da70dc5b63cb`  |
| 2347   | Layout 1             | `da70dc5b63cb`  |
| 2343   | Layout 1             | `da70dc5b63cb`  |
| 2335   | Layout 1             | `da70dc5b63cb`  |
| 2327   | Layout 1             | `da70dc5b63cb`  |
| 2324   | Layout 1             | `da70dc5b63cb`  |
| 2319   | Layout 1             | `da70dc5b63cb`  |
| 2313   | Layout 1             | `da70dc5b63cb`  |
| 2308   | Layout 1             | `da70dc5b63cb`  |
| 2302   | Layout 1             | `da70dc5b63cb`  |
| 2295   | Layout 1             | `da70dc5b63cb`  |
| 2290   | Layout 1             | `da70dc5b63cb`  |
| 2284   | Layout 1             | `da70dc5b63cb`  |
| 2276   | Layout 1             | `da70dc5b63cb`  |
| 2269   | Layout 1             | `da70dc5b63cb`  |
| 2259   | Layout 1             | `da70dc5b63cb`  |
| 2250   | Layout 1             | `da70dc5b63cb`  |
| 2243   | Layout 1             | `da70dc5b63cb`  |
| 2235   | Layout 1             | `da70dc5b63cb`  |
| 2229   | Layout 1             | `da70dc5b63cb`  |
| 2224   | Layout 1             | `da70dc5b63cb`  |
| 2218   | Layout 1             | `da70dc5b63cb`  |
| 2215   | Layout 1             | `da70dc5b63cb`  |
| 2207   | Layout 1             | `da70dc5b63cb`  |
| 2203   | Layout 1             | `da70dc5b63cb`  |
| 2196   | Layout 1             | `da70dc5b63cb`  |
| 2192   | Layout 1             | `da70dc5b63cb`  |
| 2189   | Layout 1             | `da70dc5b63cb`  |
| 2183   | Layout 1             | `da70dc5b63cb`  |
| 2179   | Layout 1             | `da70dc5b63cb`  |
| 2171   | Layout 1             | `da70dc5b63cb`  |
| 2163   | Layout 1             | `da70dc5b63cb`  |
| 2156   | Layout 1             | `da70dc5b63cb`  |
| 2151   | Layout 1             | `da70dc5b63cb`  |
| 2147   | Layout 1             | `da70dc5b63cb`  |
| 2142   | Layout 1             | `da70dc5b63cb`  |
| 2138   | Layout 1             | `da70dc5b63cb`  |
| 2134   | Layout 1             | `da70dc5b63cb`  |
| 2130   | Layout 1             | `da70dc5b63cb`  |
| 2122   | Layout 1             | `da70dc5b63cb`  |
| 2107   | Layout 1             | `da70dc5b63cb`  |
| 2098   | Layout 1             | `da70dc5b63cb`  |
| 2089   | Layout 1             | `da70dc5b63cb`  |
| 2081   | Layout 1             | `da70dc5b63cb`  |
| 2073   | Layout 1             | `da70dc5b63cb`  |
| 2067   | Layout 1             | `da70dc5b63cb`  |
| 2063   | Layout 1             | `da70dc5b63cb`  |
| 2059   | Layout 1             | `da70dc5b63cb`  |
| 2052   | Layout 1             | `da70dc5b63cb`  |
| 2044   | Layout 1             | `da70dc5b63cb`  |
| 2039   | Layout 1             | `da70dc5b63cb`  |
| 2032   | Layout 1             | `da70dc5b63cb`  |
| 2025   | Layout 1             | `da70dc5b63cb`  |
| 2011   | Layout 1             | `da70dc5b63cb`  |
| 2005   | Layout 1             | `da70dc5b63cb`  |
| 2000   | Layout 1             | `da70dc5b63cb`  |
| 1996   | Layout 1             | `da70dc5b63cb`  |
| 1991   | Layout 1             | `da70dc5b63cb`  |
| 1985   | Layout 1             | `da70dc5b63cb`  |
| 1980   | Layout 1             | `da70dc5b63cb`  |
| 1969   | Layout 1             | `da70dc5b63cb`  |
| 1964   | Layout 1             | `da70dc5b63cb`  |
| 1958   | Layout 1             | `da70dc5b63cb`  |
| 1950   | Layout 1             | `da70dc5b63cb`  |
| 1945   | Layout 1             | `da70dc5b63cb`  |
| 1937   | Layout 1             | `da70dc5b63cb`  |
| 1933   | Layout 1             | `da70dc5b63cb`  |
| 1927   | Layout 1             | `da70dc5b63cb`  |
| 1921   | Layout 1             | `da70dc5b63cb`  |
| 1914   | Layout 1             | `da70dc5b63cb`  |
| 1908   | Layout 1             | `da70dc5b63cb`  |
| 1897   | Layout 1             | `da70dc5b63cb`  |
| 1892   | Layout 1             | `da70dc5b63cb`  |
| 1886   | Layout 1             | `da70dc5b63cb`  |
| 1881   | Layout 1             | `da70dc5b63cb`  |
| 1871   | Layout 1             | `da70dc5b63cb`  |
| 1866   | Layout 1             | `da70dc5b63cb`  |
| 1862   | Layout 1             | `da70dc5b63cb`  |
| 1854   | Layout 1             | `da70dc5b63cb`  |
| 1846   | Layout 1             | `da70dc5b63cb`  |
| 1838   | Layout 1             | `da70dc5b63cb`  |
| 1832   | Layout 1             | `da70dc5b63cb`  |
| 1826   | Layout 1             | `da70dc5b63cb`  |
| 1822   | Layout 1             | `da70dc5b63cb`  |
| 1818   | Layout 1             | `da70dc5b63cb`  |
| 1804   | Layout 1             | `da70dc5b63cb`  |
| 1794   | Layout 1             | `da70dc5b63cb`  |
| 1790   | Layout 1             | `da70dc5b63cb`  |
| 1784   | Layout 1             | `da70dc5b63cb`  |
| 1774   | Layout 1             | `da70dc5b63cb`  |
| 1771   | Layout 1             | `da70dc5b63cb`  |
| 1762   | Layout 1             | `da70dc5b63cb`  |
| 1759   | Layout 1             | `da70dc5b63cb`  |
| 1754   | Layout 1             | `da70dc5b63cb`  |
| 1749   | Layout 1             | `da70dc5b63cb`  |
| 1743   | Layout 1             | `da70dc5b63cb`  |
| 1737   | Layout 1             | `da70dc5b63cb`  |
| 1731   | Layout 1             | `da70dc5b63cb`  |
| 1725   | Layout 1             | `da70dc5b63cb`  |
| 1717   | Layout 1             | `da70dc5b63cb`  |
| 1710   | Layout 1             | `da70dc5b63cb`  |
| 1704   | Layout 1             | `da70dc5b63cb`  |
| 1698   | Layout 1             | `da70dc5b63cb`  |
| 1690   | Layout 1             | `da70dc5b63cb`  |
| 1685   | Layout 1             | `da70dc5b63cb`  |
| 1680   | Layout 1             | `da70dc5b63cb`  |
| 1674   | Layout 1             | `da70dc5b63cb`  |
| 1668   | Layout 1             | `da70dc5b63cb`  |
| 1659   | Layout 1             | `da70dc5b63cb`  |
| 1649   | Layout 1             | `da70dc5b63cb`  |
| 1642   | Layout 1             | `da70dc5b63cb`  |
| 1636   | Layout 1             | `da70dc5b63cb`  |
| 1628   | Layout 1             | `da70dc5b63cb`  |
| 1622   | Layout 1             | `da70dc5b63cb`  |
| 1614   | Layout 1             | `da70dc5b63cb`  |
| 1608   | Layout 1             | `da70dc5b63cb`  |
| 1602   | Layout 1             | `da70dc5b63cb`  |
| 1598   | Layout 1             | `da70dc5b63cb`  |
| 1594   | Layout 1             | `da70dc5b63cb`  |
| 1590   | Layout 1             | `da70dc5b63cb`  |
| 1587   | Layout 1             | `da70dc5b63cb`  |
| 1584   | Layout 1             | `da70dc5b63cb`  |
| 1579   | Layout 1             | `da70dc5b63cb`  |
| 1572   | Layout 1             | `da70dc5b63cb`  |
| 1565   | Layout 1             | `da70dc5b63cb`  |
| 1559   | Layout 1             | `da70dc5b63cb`  |
| 1554   | Layout 1             | `da70dc5b63cb`  |
| 1547   | Layout 1             | `da70dc5b63cb`  |
| 1537   | Layout 1             | `da70dc5b63cb`  |
| 1529   | Layout 1             | `da70dc5b63cb`  |
| 1524   | Layout 1             | `da70dc5b63cb`  |
| 1519   | Layout 1             | `da70dc5b63cb`  |
| 1509   | Layout 1             | `da70dc5b63cb`  |
| 1506   | Layout 1             | `da70dc5b63cb`  |
| 1504   | Layout 1             | `da70dc5b63cb`  |
| 1500   | Layout 1             | `da70dc5b63cb`  |
| 1493   | Layout 1             | `da70dc5b63cb`  |
| 1489   | Layout 1             | `da70dc5b63cb`  |
| 1485   | Layout 1             | `da70dc5b63cb`  |
| 1481   | Layout 1             | `da70dc5b63cb`  |
| 1474   | Layout 1             | `da70dc5b63cb`  |
| 1466   | Layout 1             | `da70dc5b63cb`  |
| 1462   | Layout 1             | `da70dc5b63cb`  |
| 1459   | Layout 1             | `da70dc5b63cb`  |
| 1453   | Layout 1             | `da70dc5b63cb`  |
| 1450   | Layout 1             | `da70dc5b63cb`  |
| 1445   | Layout 1             | `da70dc5b63cb`  |
| 1439   | Layout 1             | `da70dc5b63cb`  |
| 1433   | Layout 1             | `da70dc5b63cb`  |
| 1430   | Layout 1             | `da70dc5b63cb`  |
| 1426   | Layout 1             | `da70dc5b63cb`  |
| 1421   | Layout 1             | `da70dc5b63cb`  |
| 1417   | Layout 1             | `da70dc5b63cb`  |
| 1416   | Layout 1             | `da70dc5b63cb`  |
| 1409   | Layout 1             | `da70dc5b63cb`  |
| 1405   | Layout 1             | `da70dc5b63cb`  |
| 1401   | Layout 1             | `da70dc5b63cb`  |
| 1396   | Layout 1             | `da70dc5b63cb`  |
| 1391   | Layout 1             | `da70dc5b63cb`  |
| 1390   | Layout 1             | `da70dc5b63cb`  |
| 1386   | Layout 1             | `da70dc5b63cb`  |
| 1381   | Layout 1             | `da70dc5b63cb`  |
| 1379   | Layout 1             | `da70dc5b63cb`  |
| 1372   | Layout 1             | `da70dc5b63cb`  |
| 1366   | Layout 1             | `da70dc5b63cb`  |
| 1364   | Layout 1             | `da70dc5b63cb`  |
| 1363   | Layout 1             | `da70dc5b63cb`  |
| 1360   | Layout 1             | `da70dc5b63cb`  |
| 1358   | Layout 1             | `da70dc5b63cb`  |
| 1355   | Layout 1             | `da70dc5b63cb`  |
| 1351   | Layout 1             | `da70dc5b63cb`  |
| 1348   | Layout 1             | `da70dc5b63cb`  |
| 1346   | Layout 1             | `da70dc5b63cb`  |
| 1341   | Layout 1             | `da70dc5b63cb`  |
| 1340   | Layout 1             | `da70dc5b63cb`  |
| 1338   | Layout 1             | `da70dc5b63cb`  |
| 1335   | Layout 1             | `da70dc5b63cb`  |
| 1333   | Layout 1             | `da70dc5b63cb`  |
| 1329   | Layout 1             | `da70dc5b63cb`  |
| 1327   | Layout 1             | `da70dc5b63cb`  |
| 1324   | Layout 1             | `da70dc5b63cb`  |
| 1321   | Layout 1             | `da70dc5b63cb`  |
| 1319   | Layout 1             | `da70dc5b63cb`  |
| 1318   | Layout 1             | `da70dc5b63cb`  |
| 1316   | Layout 1             | `da70dc5b63cb`  |
| 1313   | Layout 1             | `da70dc5b63cb`  |
| 1311   | Layout 1             | `da70dc5b63cb`  |
| 1309   | Layout 1             | `da70dc5b63cb`  |
| 1304   | Layout 1             | `da70dc5b63cb`  |
| 1292   | Layout 1             | `da70dc5b63cb`  |
| 1286   | Layout 1             | `da70dc5b63cb`  |
| 1280   | No documented layout | `da70dc5b63cb`  |
| 1276   | No documented layout | `da70dc5b63cb`  |
| 1267   | No documented layout | `da70dc5b63cb`  |
| 1261   | No documented layout | `da70dc5b63cb`  |
| 1256   | No documented layout | `da70dc5b63cb`  |
| 1250   | No documented layout | `da70dc5b63cb`  |
| 1246   | No documented layout | `da70dc5b63cb`  |
| 1239   | No documented layout | `da70dc5b63cb`  |
| 1230   | No documented layout | `da70dc5b63cb`  |
| 1226   | No documented layout | `da70dc5b63cb`  |
| 1220   | No documented layout | `da70dc5b63cb`  |
| 1217   | No documented layout | `da70dc5b63cb`  |
| 1211   | No documented layout | `da70dc5b63cb`  |
| 1210   | No documented layout | `da70dc5b63cb`  |
| 1208   | No documented layout | `da70dc5b63cb`  |
| 1203   | No documented layout | `da70dc5b63cb`  |
| 1197   | No documented layout | `da70dc5b63cb`  |
| 1194   | No documented layout | `da70dc5b63cb`  |
| 1192   | No documented layout | `da70dc5b63cb`  |
| 1187   | No documented layout | `da70dc5b63cb`  |
| 1183   | No documented layout | `da70dc5b63cb`  |
| 1177   | Layout 2             | `da70dc5b63cb`  |
| 1173   | Layout 2             | `da70dc5b63cb`  |
| 1167   | Layout 2             | `da70dc5b63cb`  |
| 1164   | Layout 2             | `da70dc5b63cb`  |
| 1156   | Layout 2             | `da70dc5b63cb`  |
| 1149   | Layout 2             | `da70dc5b63cb`  |
| 1144   | Layout 2             | `da70dc5b63cb`  |
| 1137   | Layout 2             | `da70dc5b63cb`  |
| 1132   | Layout 2             | `da70dc5b63cb`  |
| 1127   | Layout 2             | `da70dc5b63cb`  |
| 1122   | Layout 2             | `da70dc5b63cb`  |
| 1118   | Layout 2             | `da70dc5b63cb`  |
| 1114   | Layout 2             | `da70dc5b63cb`  |
| 1109   | Layout 2             | `da70dc5b63cb`  |
| 1102   | Layout 2             | `da70dc5b63cb`  |
| 1096   | Layout 2             | `da70dc5b63cb`  |
| 1088   | Layout 2             | `da70dc5b63cb`  |
| 1081   | Layout 2             | `da70dc5b63cb`  |
| 1076   | No file              | `da70dc5b63cb`  |
| 1069   | No file              | `da70dc5b63cb`  |
| 1064   | No file              | `da70dc5b63cb`  |
| 1058   | No file              | `da70dc5b63cb`  |
| 1051   | No file              | `da70dc5b63cb`  |
| 1044   | No file              | `da70dc5b63cb`  |
| 1036   | No file              | `da70dc5b63cb`  |
| 1026   | No file              | `da70dc5b63cb`  |
| 1016   | No file              | `da70dc5b63cb`  |
| 1009   | No file              | `da70dc5b63cb`  |
| 1005   | No file              | `da70dc5b63cb`  |
| 1000   | No file              | `da70dc5b63cb`  |
| 998    | No file              | `da70dc5b63cb`  |
| 990    | No file              | `da70dc5b63cb`  |
| 979    | No file              | `da70dc5b63cb`  |
| 972    | No file              | `da70dc5b63cb`  |
| 963    | No file              | `da70dc5b63cb`  |
| 955    | No file              | `da70dc5b63cb`  |
| 946    | No file              | `da70dc5b63cb`  |
| 938    | No file              | `da70dc5b63cb`  |
| 927    | No file              | `da70dc5b63cb`  |
| 911    | No file              | `da70dc5b63cb`  |
| 904    | No file              | `da70dc5b63cb`  |
| 899    | No file              | `da70dc5b63cb`  |
| 894    | No file              | `da70dc5b63cb`  |
| 885    | No file              | `da70dc5b63cb`  |
| 879    | No file              | `da70dc5b63cb`  |
| 872    | No file              | `da70dc5b63cb`  |
| 864    | No file              | `da70dc5b63cb`  |
| 855    | No file              | `da70dc5b63cb`  |
| 853    | No file              | `da70dc5b63cb`  |
| 845    | No file              | `da70dc5b63cb`  |
| 837    | No file              | `da70dc5b63cb`  |
| 829    | No file              | `da70dc5b63cb`  |
| 822    | No file              | `da70dc5b63cb`  |
| 814    | No file              | `da70dc5b63cb`  |
| 805    | No file              | `da70dc5b63cb`  |
| 794    | No file              | `da70dc5b63cb`  |
| 787    | No file              | `da70dc5b63cb`  |
| 780    | No file              | `da70dc5b63cb`  |
| 771    | No file              | `da70dc5b63cb`  |
| 760    | No file              | `da70dc5b63cb`  |
| 748    | No file              | `da70dc5b63cb`  |
| 741    | No file              | `da70dc5b63cb`  |
| 736    | No file              | `da70dc5b63cb`  |
| 731    | No file              | `da70dc5b63cb`  |
| 723    | No file              | `da70dc5b63cb`  |
| 711    | No file              | `da70dc5b63cb`  |
| 707    | No file              | `da70dc5b63cb`  |
| 697    | No file              | `da70dc5b63cb`  |
| 689    | No file              | `da70dc5b63cb`  |
| 683    | No file              | `da70dc5b63cb`  |
| 678    | No file              | `da70dc5b63cb`  |
| 670    | No file              | `da70dc5b63cb`  |
| 661    | No file              | `da70dc5b63cb`  |
| 656    | No file              | `da70dc5b63cb`  |
| 652    | No file              | `da70dc5b63cb`  |
| 643    | No file              | `da70dc5b63cb`  |
| 637    | No file              | `da70dc5b63cb`  |
| 630    | No file              | `da70dc5b63cb`  |
| 627    | No file              | `da70dc5b63cb`  |
| 621    | No file              | `da70dc5b63cb`  |
| 617    | No file              | `da70dc5b63cb`  |
| 615    | No file              | `da70dc5b63cb`  |
| 606    | No file              | `da70dc5b63cb`  |
| 599    | No file              | `da70dc5b63cb`  |
| 592    | No file              | `da70dc5b63cb`  |
| 586    | No file              | `da70dc5b63cb`  |
| 577    | No file              | `da70dc5b63cb`  |
| 569    | No file              | `da70dc5b63cb`  |
| 561    | No file              | `da70dc5b63cb`  |
| 554    | No file              | `da70dc5b63cb`  |
| 542    | No file              | `da70dc5b63cb`  |
| 532    | No file              | `da70dc5b63cb`  |
| 531    | No file              | `da70dc5b63cb`  |
| 526    | No file              | `da70dc5b63cb`  |
| 521    | No file              | `da70dc5b63cb`  |
| 517    | No file              | `da70dc5b63cb`  |
| 510    | No file              | `da70dc5b63cb`  |
| 508    | No file              | `da70dc5b63cb`  |
| 504    | No file              | `da70dc5b63cb`  |
| 497    | No file              | `da70dc5b63cb`  |
| 491    | No file              | `da70dc5b63cb`  |
| 485    | No file              | `da70dc5b63cb`  |
| 478    | No file              | `da70dc5b63cb`  |
| 472    | No file              | `da70dc5b63cb`  |
| 466    | No file              | `da70dc5b63cb`  |
| 457    | No file              | `da70dc5b63cb`  |
| 452    | No file              | `da70dc5b63cb`  |
| 449    | No file              | `da70dc5b63cb`  |
| 435    | No file              | `da70dc5b63cb`  |

<!-- versions:end -->

## Companion Files

None on client 3474: the file has no offset index, and no companion is
needed to parse it. Clients 1286 to 3212 ship the table as
`enchantfailcountexpstaticstatus.dbss` with the index
`enchantfailcountexpstaticstatusoffset.dbss` (Layout 1). The handler shows
both, the index as a table of its own.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type          | Field          | Notes                                       |
| ------------------- | ------------- | -------------- | ------------------------------------------- |
| `+0x00`             | char[4]       | magic          | `PABR` (ASCII)                              |
| `+0x04`             | u32           | count          | Number of records; 400 on client 3474       |
| `+0x08`             | Record[count] | records        | Variable-length records, back to back       |
| `records+0x00`      | String Table  | string_table   | The PABR string table, here with no strings |
| `string_table+0x00` | u32           | end_of_records | Byte offset just past the last record       |
| `string_table+0x04` | u32           | zero           | Always `0`                                  |

### Record (variable: 12 bytes + groups)

| Offset        | Type               | Field       | Notes                                              |
| ------------- | ------------------ | ----------- | -------------------------------------------------- |
| `+0x00`       | u32                | group_count | 7 on every record (client 3474)                    |
| `+0x04`       | Group[group_count] | groups      | One per `fairy_feed_key`                           |
| `groups+0x00` | u64                | stack       | `Stack`; the record key, after the groups; 0 to 399 on client 3474 |

### Group (variable: 6 bytes + entries)

| Offset  | Type               | Field          | Notes                                         |
| ------- | ------------------ | -------------- | --------------------------------------------- |
| `+0x00` | u16                | fairy_feed_key | `FairyFeedKey`; 1 to 7 in that order (client 3474) |
| `+0x02` | u32                | entry_count    | 2 under keys 1 and 2, 1 under keys 3 to 7 (client 3474) |
| `+0x06` | Entry[entry_count] | entries        |                                               |

### Entry (5 bytes)

| Offset  | Type | Field         | Notes                                                    |
| ------- | ---- | ------------- | -------------------------------------------------------- |
| `+0x00` | u8   | enchant_level | `EnchantValue`; 19 (TET) and 20 (PEN) under keys 1 and 2, 0 under keys 3 to 7 |
| `+0x01` | u32  | feed_value    | Fail stacks the item adds at `stack`, see Stacks per Item. 0 to 75 on client 3474 |

The entry is unaligned: `feed_value` starts at an odd offset.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Observed | Notes        |
| ------- | ------------------ | ------------ | -------- | ------------ |
| `+0x00` | u32                | string_count | 0        | Always zero  |
| `+0x04` | pstr[string_count] | strings      |          | Empty        |

## Layout 1

### `enchantfailcountexpstaticstatus.dbss`

| Offset  | Type       | Field | Notes                                   |
| ------- | ---------- | ----- | --------------------------------------- |
| `+0x00` | u32        | count | 251 on client 1784                      |
| `+0x04` | Row[count] | rows  | `count` rows of 16 bytes, ending at EOF |

### Row (16 bytes)

| Offset  | Type | Field     | Notes                                       |
| ------- | ---- | --------- | ------------------------------------------- |
| `+0x00` | u64  | stack     | `Stack`; 0 to 250 in order (client 1784)    |
| `+0x08` | u64  | stack_exp | `StackExp`; 1 at stack 0, 99 at stack 1, 691,830 from stack 240 (client 1784) |

### `enchantfailcountexpstaticstatusoffset.dbss`

| Offset  | Type              | Field   | Notes                                                   |
| ------- | ----------------- | ------- | ------------------------------------------------------- |
| `+0x00` | u32               | count   | Equals the `enchantfailcountexpstaticstatus.dbss` count |
| `+0x04` | Offset Row[count] | entries | `count` entries of 16 bytes                             |

### Offset Row (16 bytes)

| Offset  | Type | Field  | Notes                            |
| ------- | ---- | ------ | -------------------------------- |
| `+0x00` | u64  | stack  | The row's `stack`                |
| `+0x08` | u32  | data_offset | Where the row starts: `4 + 16 × index` |
| `+0x0C` | u32  | data_size | 16 on every entry                |

## Stack Ranges

On client 3474 every record holds the same nine (`fairy_feed_key`,
`enchant_level`) pairs, in the order of the nine entries of
`fairyfeedenchantfailcount.bss`. For each pair, `feed_value` is non-zero
exactly when `stack` is at least that entry's `start_stack` and below its
`end_stack`: 0 misses over the 3,600 values. Within a range the value never
rises as `stack` rises. Keys 1 and 2 hold the same values at every stack.

| `stack` (client 3474) | Key 1, 2 TET | Key 1, 2 PEN | Key 3 | Key 4 | Key 5 | Key 6 | Key 7 |
| --------------------- | ------------ | ------------ | ----- | ----- | ----- | ----- | ----- |
| Range                 | 0 to 199     | 0 to 299     | 100 to 299 | 100 to 299 | 100 to 299 | 100 to 299 | 300 to 349 |
| 0                     | 55           | 75           | 0     | 0     | 0     | 0     | 0     |
| 50                    | 13           | 30           | 0     | 0     | 0     | 0     | 0     |
| 100                   | 4            | 10           | 6     | 26    | 13    | 52    | 0     |
| 150                   | 2            | 5            | 3     | 15    | 7     | 30    | 0     |
| 199                   | 1            | 3            | 2     | 10    | 5     | 20    | 0     |
| 250                   | 0            | 2            | 1     | 7     | 3     | 14    | 0     |
| 299                   | 0            | 1            | 1     | 1     | 1     | 1     | 0     |
| 300 to 349            | 0            | 0            | 0     | 0     | 0     | 0     | 1     |
| 350 to 399            | 0            | 0            | 0     | 0     | 0     | 0     | 0     |

The client Lua has the same ranges. `panel_window_enchantstack_all_1.lua`
groups the items of the enchant stack list by `getStartEndStackIndex()` and
titles each group with `PANEL_ENCHANT_RENEWAL_STACK_RANGE`, filled from
`ToClient_GetStartStackByIndex` and `ToClient_GetEndStackByIndex`. An item
with `isPredation()` opens a number pad whose maximum is
`ToClient_GetAvailablePredationStack(index)`. No Lua call reads this table's
values directly.

## Field Names

The decompiled version 1784 server code loads this table into
`EnchantFailCountExpStaticStatusManager` and logs "Insert Fail Stack(%#) ,
NeedExp(%#)". The `FairyFeed_Range` sheet of the same server's
`DataSheets.bexcel` has the columns `Stack` and `StackExp`: the client 1784
`.dbss` matches it on 251 of 251 rows, both columns.

On client 3474 the record key is again a u64 stack, 0 to 399, so it keeps
the name `stack`. The client 3474 file has no `StackExp` column.
`fairy_feed_key` and `enchant_level` hold the nine (key, level) pairs of
`fairyfeedenchantfailcount.bss` on the same client, in the same order and
widths, so they take that doc's names. `feed_value` takes the name of that
table's `FeedValue` column, the stacks one item adds, which client 3229 dropped
there when this table got its present form. Stacks per Item shows that both count
the same thing.

## Stacks per Item

The value follows from the two tables it replaced. On client 3212 Layout 1 gives
the EXP each stack needs (`stack_exp`), and `fairyfeedenchantfailcount.dbss` the EXP
an item is worth (`equip_exp`). Spend `equip_exp` on `stack_exp` from the current
stack upward, count the stacks it pays for in full, and stop at `end_stack`:

```text
feed_value = largest n with
             stack_exp[stack] + ... + stack_exp[stack + n - 1] <= equip_exp
             and stack + n <= end_stack
```

With the values of client 3212 this gives the `feed_value` of client 3229 and of
client 3561 on every stack of the four entries whose `equip_exp` did not change:

| Entry        | Stacks | Equal |
| ------------ | ------ | ----- |
| Key 1, PEN   | 300    | 300   |
| Key 3        | 200    | 200   |
| Key 4        | 200    | 200   |
| Key 5        | 200    | 200   |

TET under keys 1 and 2 got one shared value with client 3229. All 200 of its stacks
fit one `equip_exp` between 689,280 and 690,889. PEN under key 2 equals PEN
under key 1.

## Notes

- The record stream ends at `end_of_records`: 400 records of
  `4 + 7 × 6 + 9 × 5 + 8 = 99` bytes are 39,600 bytes after the 8-byte header
  (client 3474), and the 12-byte trailer closes the file.
- `stack` sits after the groups, at the end of each record. The first record
  starts with `group_count` right after the header, and the last `stack`
  (398) sits right before the string table.
- Records are not in `stack` order: 399, 0, 1, 393, 2, 3 at the start of the
  file (client 3474).
- The `.bss` keeps the stem of the client 1784 `.dbss`, but none of its
  values: there is no EXP column and the record count went from 251 to 400.

## Open Questions

### Items Under Keys 3 to 7

Same open point as in
[fairyfeedenchantfailcount.bss](fairyfeedenchantfailcount_bss.md): which
items carry `FairyFeedKey` 3 to 7 is not known, so the item behind each
column of Stack Ranges is open for those keys.
