# `hardcorecharacterstatstaticstatus.bss` Format

## Purpose

One stat body per class type, in the layout of the
[experience.bss](experience_bss.md) level records. The name ties it to the
Hardcore server (`ToClient_isHardCoreCharacter` in the client Lua), which LOC
type 37 says needs a level 60+ character on a normal server. On client 3464
every row equals the `experience.bss` level 60 body: AP `+1` and DP `+1`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                    | Bytes  | Records                                       | Row bytes |
| ------ | -------------- | --------------------------------------- | ------ | --------------------------------------------- | --------- |
| 5      | 3561 and later | `hardcorecharacterstatstaticstatus.bss` | 10,226 | 47 Row, 47 Stat Body, 141 Attack, 141 Defense | 8         |
| 4      | 3326 to 3537   | `hardcorecharacterstatstaticstatus.bss` | 9,474  | 47 Stat Body, 141 Attack, 141 Defense, 47 Row | 8         |
| 3      | 3030 to 3321   | `hardcorecharacterstatstaticstatus.bss` | 7,316  | 37 Stat Body, 111 Attack, 111 Defense, 37 Row | 8         |
| 2      | 2919 to 3021   | `hardcorecharacterstatstaticstatus.bss` | 7,760  | 37 Stat Body, 111 Attack, 111 Defense, 37 Row | 8         |
| 1      | 2834 to 2907   | `hardcorecharacterstatstaticstatus.bss` | 7,982  | 37 Stat Body, 111 Attack, 111 Defense, 37 Row | 8         |

| Layout | File                                    | Known           | Unknown         |
| ------ | --------------------------------------- | --------------- | --------------- |
| 5      | `hardcorecharacterstatstaticstatus.bss` | 9,098 B (89.0%) | 1,128 B (11.0%) |
| 4      | `hardcorecharacterstatstaticstatus.bss` | 9,098 B (96.0%) | 376 B (4.0%)    |
| 3      | `hardcorecharacterstatstaticstatus.bss` | 7,168 B (98.0%) | 148 B (2.0%)    |
| 2      | `hardcorecharacterstatstaticstatus.bss` | 7,612 B (98.1%) | 148 B (1.9%)    |
| 1      | `hardcorecharacterstatstaticstatus.bss` | 7,834 B (98.1%) | 148 B (1.9%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 5 | `1cff356f6d64`  |
| 3561   | Layout 5 | `1cff356f6d64`  |
| 3537   | Layout 4 | `1cff356f6d64`  |
| 3483   | Layout 4 | `1cff356f6d64`  |
| 3482   | Layout 4 | `1cff356f6d64`  |
| 3474   | Layout 4 | `1cff356f6d64`  |
| 3473   | Layout 4 | `1cff356f6d64`  |
| 3464   | Layout 4 | `1cff356f6d64`  |
| 3458   | Layout 4 | `1cff356f6d64`  |
| 3454   | Layout 4 | `1cff356f6d64`  |
| 3444   | Layout 4 | `1cff356f6d64`  |
| 3435   | Layout 4 | `1cff356f6d64`  |
| 3426   | Layout 4 | `1cff356f6d64`  |
| 3418   | Layout 4 | `1cff356f6d64`  |
| 3412   | Layout 4 | `1cff356f6d64`  |
| 3402   | Layout 4 | `1cff356f6d64`  |
| 3396   | Layout 4 | `1cff356f6d64`  |
| 3387   | Layout 4 | `1cff356f6d64`  |
| 3381   | Layout 4 | `1cff356f6d64`  |
| 3373   | Layout 4 | `1cff356f6d64`  |
| 3364   | Layout 4 | `1cff356f6d64`  |
| 3356   | Layout 4 | `1cff356f6d64`  |
| 3349   | Layout 4 | `1cff356f6d64`  |
| 3342   | Layout 4 | `1cff356f6d64`  |
| 3335   | Layout 4 | `1cff356f6d64`  |
| 3326   | Layout 4 | `1cff356f6d64`  |
| 3321   | Layout 3 | `1cff356f6d64`  |
| 3314   | Layout 3 | `1cff356f6d64`  |
| 3303   | Layout 3 | `1cff356f6d64`  |
| 3302   | Layout 3 | `1cff356f6d64`  |
| 3293   | Layout 3 | `1cff356f6d64`  |
| 3283   | Layout 3 | `1cff356f6d64`  |
| 3275   | Layout 3 | `1cff356f6d64`  |
| 3267   | Layout 3 | `1cff356f6d64`  |
| 3258   | Layout 3 | `1cff356f6d64`  |
| 3251   | Layout 3 | `1cff356f6d64`  |
| 3242   | Layout 3 | `1cff356f6d64`  |
| 3235   | Layout 3 | `1cff356f6d64`  |
| 3229   | Layout 3 | `1cff356f6d64`  |
| 3212   | Layout 3 | `1cff356f6d64`  |
| 3203   | Layout 3 | `1cff356f6d64`  |
| 3193   | Layout 3 | `1cff356f6d64`  |
| 3186   | Layout 3 | `1cff356f6d64`  |
| 3177   | Layout 3 | `1cff356f6d64`  |
| 3169   | Layout 3 | `1cff356f6d64`  |
| 3158   | Layout 3 | `1cff356f6d64`  |
| 3151   | Layout 3 | `1cff356f6d64`  |
| 3144   | Layout 3 | `1cff356f6d64`  |
| 3133   | Layout 3 | `1cff356f6d64`  |
| 3125   | Layout 3 | `1cff356f6d64`  |
| 3118   | Layout 3 | `1cff356f6d64`  |
| 3111   | Layout 3 | `1cff356f6d64`  |
| 3103   | Layout 3 | `1cff356f6d64`  |
| 3095   | Layout 3 | `1cff356f6d64`  |
| 3086   | Layout 3 | `1cff356f6d64`  |
| 3072   | Layout 3 | `1cff356f6d64`  |
| 3062   | Layout 3 | `1cff356f6d64`  |
| 3052   | Layout 3 | `1cff356f6d64`  |
| 3045   | Layout 3 | `1cff356f6d64`  |
| 3037   | Layout 3 | `1cff356f6d64`  |
| 3030   | Layout 3 | `1cff356f6d64`  |
| 3021   | Layout 2 | `1cff356f6d64`  |
| 3012   | Layout 2 | `1cff356f6d64`  |
| 3002   | Layout 2 | `1cff356f6d64`  |
| 2995   | Layout 2 | `1cff356f6d64`  |
| 2987   | Layout 2 | `1cff356f6d64`  |
| 2978   | Layout 2 | `1cff356f6d64`  |
| 2970   | Layout 2 | `1cff356f6d64`  |
| 2959   | Layout 2 | `1cff356f6d64`  |
| 2951   | Layout 2 | `1cff356f6d64`  |
| 2942   | Layout 2 | `1cff356f6d64`  |
| 2935   | Layout 2 | `1cff356f6d64`  |
| 2932   | Layout 2 | `1cff356f6d64`  |
| 2923   | Layout 2 | `1cff356f6d64`  |
| 2919   | Layout 2 | `1cff356f6d64`  |
| 2907   | Layout 1 | `1cff356f6d64`  |
| 2900   | Layout 1 | `1cff356f6d64`  |
| 2891   | Layout 1 | `1cff356f6d64`  |
| 2882   | Layout 1 | `1cff356f6d64`  |
| 2872   | Layout 1 | `1cff356f6d64`  |
| 2863   | Layout 1 | `1cff356f6d64`  |
| 2855   | Layout 1 | `1cff356f6d64`  |
| 2849   | Layout 1 | `1cff356f6d64`  |
| 2844   | Layout 1 | `1cff356f6d64`  |
| 2834   | Layout 1 | `1cff356f6d64`  |
| 2825   | No file  | `1cff356f6d64`  |
| 2819   | No file  | `1cff356f6d64`  |
| 2811   | No file  | `1cff356f6d64`  |
| 2803   | No file  | `1cff356f6d64`  |
| 2794   | No file  | `1cff356f6d64`  |
| 2783   | No file  | `1cff356f6d64`  |
| 2774   | No file  | `1cff356f6d64`  |
| 2765   | No file  | `1cff356f6d64`  |
| 2756   | No file  | `1cff356f6d64`  |
| 2750   | No file  | `1cff356f6d64`  |
| 2743   | No file  | `1cff356f6d64`  |
| 2736   | No file  | `1cff356f6d64`  |
| 2726   | No file  | `1cff356f6d64`  |
| 2717   | No file  | `1cff356f6d64`  |
| 2709   | No file  | `1cff356f6d64`  |
| 2703   | No file  | `1cff356f6d64`  |
| 2695   | No file  | `1cff356f6d64`  |
| 2684   | No file  | `1cff356f6d64`  |
| 2672   | No file  | `1cff356f6d64`  |
| 2665   | No file  | `1cff356f6d64`  |
| 2657   | No file  | `1cff356f6d64`  |
| 2649   | No file  | `1cff356f6d64`  |
| 2644   | No file  | `1cff356f6d64`  |
| 2637   | No file  | `1cff356f6d64`  |
| 2629   | No file  | `1cff356f6d64`  |
| 2619   | No file  | `1cff356f6d64`  |
| 2612   | No file  | `1cff356f6d64`  |
| 2606   | No file  | `1cff356f6d64`  |
| 2602   | No file  | `1cff356f6d64`  |
| 2601   | No file  | `1cff356f6d64`  |
| 2592   | No file  | `1cff356f6d64`  |
| 2583   | No file  | `1cff356f6d64`  |
| 2575   | No file  | `1cff356f6d64`  |
| 2567   | No file  | `1cff356f6d64`  |
| 2560   | No file  | `1cff356f6d64`  |
| 2553   | No file  | `1cff356f6d64`  |
| 2545   | No file  | `1cff356f6d64`  |
| 2538   | No file  | `1cff356f6d64`  |
| 2529   | No file  | `1cff356f6d64`  |
| 2519   | No file  | `1cff356f6d64`  |
| 2513   | No file  | `1cff356f6d64`  |
| 2510   | No file  | `1cff356f6d64`  |
| 2507   | No file  | `1cff356f6d64`  |
| 2503   | No file  | `1cff356f6d64`  |
| 2498   | No file  | `1cff356f6d64`  |
| 2492   | No file  | `1cff356f6d64`  |
| 2487   | No file  | `1cff356f6d64`  |
| 2480   | No file  | `1cff356f6d64`  |
| 2474   | No file  | `1cff356f6d64`  |
| 2468   | No file  | `1cff356f6d64`  |
| 2460   | No file  | `1cff356f6d64`  |
| 2453   | No file  | `1cff356f6d64`  |
| 2444   | No file  | `1cff356f6d64`  |
| 2438   | No file  | `1cff356f6d64`  |
| 2434   | No file  | `1cff356f6d64`  |
| 2429   | No file  | `1cff356f6d64`  |
| 2421   | No file  | `1cff356f6d64`  |
| 2414   | No file  | `1cff356f6d64`  |
| 2407   | No file  | `1cff356f6d64`  |
| 2401   | No file  | `1cff356f6d64`  |
| 2397   | No file  | `1cff356f6d64`  |
| 2393   | No file  | `1cff356f6d64`  |
| 2384   | No file  | `1cff356f6d64`  |
| 2378   | No file  | `1cff356f6d64`  |
| 2372   | No file  | `1cff356f6d64`  |
| 2358   | No file  | `1cff356f6d64`  |
| 2352   | No file  | `1cff356f6d64`  |
| 2347   | No file  | `1cff356f6d64`  |
| 2343   | No file  | `1cff356f6d64`  |
| 2335   | No file  | `1cff356f6d64`  |
| 2327   | No file  | `1cff356f6d64`  |
| 2324   | No file  | `1cff356f6d64`  |
| 2319   | No file  | `1cff356f6d64`  |
| 2313   | No file  | `1cff356f6d64`  |
| 2308   | No file  | `1cff356f6d64`  |
| 2302   | No file  | `1cff356f6d64`  |
| 2295   | No file  | `1cff356f6d64`  |
| 2290   | No file  | `1cff356f6d64`  |
| 2284   | No file  | `1cff356f6d64`  |
| 2276   | No file  | `1cff356f6d64`  |
| 2269   | No file  | `1cff356f6d64`  |
| 2259   | No file  | `1cff356f6d64`  |
| 2250   | No file  | `1cff356f6d64`  |
| 2243   | No file  | `1cff356f6d64`  |
| 2235   | No file  | `1cff356f6d64`  |
| 2229   | No file  | `1cff356f6d64`  |
| 2224   | No file  | `1cff356f6d64`  |
| 2218   | No file  | `1cff356f6d64`  |
| 2215   | No file  | `1cff356f6d64`  |
| 2207   | No file  | `1cff356f6d64`  |
| 2203   | No file  | `1cff356f6d64`  |
| 2196   | No file  | `1cff356f6d64`  |
| 2192   | No file  | `1cff356f6d64`  |
| 2189   | No file  | `1cff356f6d64`  |
| 2183   | No file  | `1cff356f6d64`  |
| 2179   | No file  | `1cff356f6d64`  |
| 2171   | No file  | `1cff356f6d64`  |
| 2163   | No file  | `1cff356f6d64`  |
| 2156   | No file  | `1cff356f6d64`  |
| 2151   | No file  | `1cff356f6d64`  |
| 2147   | No file  | `1cff356f6d64`  |
| 2142   | No file  | `1cff356f6d64`  |
| 2138   | No file  | `1cff356f6d64`  |
| 2134   | No file  | `1cff356f6d64`  |
| 2130   | No file  | `1cff356f6d64`  |
| 2122   | No file  | `1cff356f6d64`  |
| 2107   | No file  | `1cff356f6d64`  |
| 2098   | No file  | `1cff356f6d64`  |
| 2089   | No file  | `1cff356f6d64`  |
| 2081   | No file  | `1cff356f6d64`  |
| 2073   | No file  | `1cff356f6d64`  |
| 2067   | No file  | `1cff356f6d64`  |
| 2063   | No file  | `1cff356f6d64`  |
| 2059   | No file  | `1cff356f6d64`  |
| 2052   | No file  | `1cff356f6d64`  |
| 2044   | No file  | `1cff356f6d64`  |
| 2039   | No file  | `1cff356f6d64`  |
| 2032   | No file  | `1cff356f6d64`  |
| 2025   | No file  | `1cff356f6d64`  |
| 2011   | No file  | `1cff356f6d64`  |
| 2005   | No file  | `1cff356f6d64`  |
| 2000   | No file  | `1cff356f6d64`  |
| 1996   | No file  | `1cff356f6d64`  |
| 1991   | No file  | `1cff356f6d64`  |
| 1985   | No file  | `1cff356f6d64`  |
| 1980   | No file  | `1cff356f6d64`  |
| 1969   | No file  | `1cff356f6d64`  |
| 1964   | No file  | `1cff356f6d64`  |
| 1958   | No file  | `1cff356f6d64`  |
| 1950   | No file  | `1cff356f6d64`  |
| 1945   | No file  | `1cff356f6d64`  |
| 1937   | No file  | `1cff356f6d64`  |
| 1933   | No file  | `1cff356f6d64`  |
| 1927   | No file  | `1cff356f6d64`  |
| 1921   | No file  | `1cff356f6d64`  |
| 1914   | No file  | `1cff356f6d64`  |
| 1908   | No file  | `1cff356f6d64`  |
| 1897   | No file  | `1cff356f6d64`  |
| 1892   | No file  | `1cff356f6d64`  |
| 1886   | No file  | `1cff356f6d64`  |
| 1881   | No file  | `1cff356f6d64`  |
| 1871   | No file  | `1cff356f6d64`  |
| 1866   | No file  | `1cff356f6d64`  |
| 1862   | No file  | `1cff356f6d64`  |
| 1854   | No file  | `1cff356f6d64`  |
| 1846   | No file  | `1cff356f6d64`  |
| 1838   | No file  | `1cff356f6d64`  |
| 1832   | No file  | `1cff356f6d64`  |
| 1826   | No file  | `1cff356f6d64`  |
| 1822   | No file  | `1cff356f6d64`  |
| 1818   | No file  | `1cff356f6d64`  |
| 1804   | No file  | `1cff356f6d64`  |
| 1794   | No file  | `1cff356f6d64`  |
| 1790   | No file  | `1cff356f6d64`  |
| 1784   | No file  | `1cff356f6d64`  |
| 1774   | No file  | `1cff356f6d64`  |
| 1771   | No file  | `1cff356f6d64`  |
| 1762   | No file  | `1cff356f6d64`  |
| 1759   | No file  | `1cff356f6d64`  |
| 1754   | No file  | `1cff356f6d64`  |
| 1749   | No file  | `1cff356f6d64`  |
| 1743   | No file  | `1cff356f6d64`  |
| 1737   | No file  | `1cff356f6d64`  |
| 1731   | No file  | `1cff356f6d64`  |
| 1725   | No file  | `1cff356f6d64`  |
| 1717   | No file  | `1cff356f6d64`  |
| 1710   | No file  | `1cff356f6d64`  |
| 1704   | No file  | `1cff356f6d64`  |
| 1698   | No file  | `1cff356f6d64`  |
| 1690   | No file  | `1cff356f6d64`  |
| 1685   | No file  | `1cff356f6d64`  |
| 1680   | No file  | `1cff356f6d64`  |
| 1674   | No file  | `1cff356f6d64`  |
| 1668   | No file  | `1cff356f6d64`  |
| 1659   | No file  | `1cff356f6d64`  |
| 1649   | No file  | `1cff356f6d64`  |
| 1642   | No file  | `1cff356f6d64`  |
| 1636   | No file  | `1cff356f6d64`  |
| 1628   | No file  | `1cff356f6d64`  |
| 1622   | No file  | `1cff356f6d64`  |
| 1614   | No file  | `1cff356f6d64`  |
| 1608   | No file  | `1cff356f6d64`  |
| 1602   | No file  | `1cff356f6d64`  |
| 1598   | No file  | `1cff356f6d64`  |
| 1594   | No file  | `1cff356f6d64`  |
| 1590   | No file  | `1cff356f6d64`  |
| 1587   | No file  | `1cff356f6d64`  |
| 1584   | No file  | `1cff356f6d64`  |
| 1579   | No file  | `1cff356f6d64`  |
| 1572   | No file  | `1cff356f6d64`  |
| 1565   | No file  | `1cff356f6d64`  |
| 1559   | No file  | `1cff356f6d64`  |
| 1554   | No file  | `1cff356f6d64`  |
| 1547   | No file  | `1cff356f6d64`  |
| 1537   | No file  | `1cff356f6d64`  |
| 1529   | No file  | `1cff356f6d64`  |
| 1524   | No file  | `1cff356f6d64`  |
| 1519   | No file  | `1cff356f6d64`  |
| 1509   | No file  | `1cff356f6d64`  |
| 1506   | No file  | `1cff356f6d64`  |
| 1504   | No file  | `1cff356f6d64`  |
| 1500   | No file  | `1cff356f6d64`  |
| 1493   | No file  | `1cff356f6d64`  |
| 1489   | No file  | `1cff356f6d64`  |
| 1485   | No file  | `1cff356f6d64`  |
| 1481   | No file  | `1cff356f6d64`  |
| 1474   | No file  | `1cff356f6d64`  |
| 1466   | No file  | `1cff356f6d64`  |
| 1462   | No file  | `1cff356f6d64`  |
| 1459   | No file  | `1cff356f6d64`  |
| 1453   | No file  | `1cff356f6d64`  |
| 1450   | No file  | `1cff356f6d64`  |
| 1445   | No file  | `1cff356f6d64`  |
| 1439   | No file  | `1cff356f6d64`  |
| 1433   | No file  | `1cff356f6d64`  |
| 1430   | No file  | `1cff356f6d64`  |
| 1426   | No file  | `1cff356f6d64`  |
| 1421   | No file  | `1cff356f6d64`  |
| 1417   | No file  | `1cff356f6d64`  |
| 1416   | No file  | `1cff356f6d64`  |
| 1409   | No file  | `1cff356f6d64`  |
| 1405   | No file  | `1cff356f6d64`  |
| 1401   | No file  | `1cff356f6d64`  |
| 1396   | No file  | `1cff356f6d64`  |
| 1391   | No file  | `1cff356f6d64`  |
| 1390   | No file  | `1cff356f6d64`  |
| 1386   | No file  | `1cff356f6d64`  |
| 1381   | No file  | `1cff356f6d64`  |
| 1379   | No file  | `1cff356f6d64`  |
| 1372   | No file  | `1cff356f6d64`  |
| 1366   | No file  | `1cff356f6d64`  |
| 1364   | No file  | `1cff356f6d64`  |
| 1363   | No file  | `1cff356f6d64`  |
| 1360   | No file  | `1cff356f6d64`  |
| 1358   | No file  | `1cff356f6d64`  |
| 1355   | No file  | `1cff356f6d64`  |
| 1351   | No file  | `1cff356f6d64`  |
| 1348   | No file  | `1cff356f6d64`  |
| 1346   | No file  | `1cff356f6d64`  |
| 1341   | No file  | `1cff356f6d64`  |
| 1340   | No file  | `1cff356f6d64`  |
| 1338   | No file  | `1cff356f6d64`  |
| 1335   | No file  | `1cff356f6d64`  |
| 1333   | No file  | `1cff356f6d64`  |
| 1329   | No file  | `1cff356f6d64`  |
| 1327   | No file  | `1cff356f6d64`  |
| 1324   | No file  | `1cff356f6d64`  |
| 1321   | No file  | `1cff356f6d64`  |
| 1319   | No file  | `1cff356f6d64`  |
| 1318   | No file  | `1cff356f6d64`  |
| 1316   | No file  | `1cff356f6d64`  |
| 1313   | No file  | `1cff356f6d64`  |
| 1311   | No file  | `1cff356f6d64`  |
| 1309   | No file  | `1cff356f6d64`  |
| 1304   | No file  | `1cff356f6d64`  |
| 1292   | No file  | `1cff356f6d64`  |
| 1286   | No file  | `1cff356f6d64`  |
| 1280   | No file  | `1cff356f6d64`  |
| 1276   | No file  | `1cff356f6d64`  |
| 1267   | No file  | `1cff356f6d64`  |
| 1261   | No file  | `1cff356f6d64`  |
| 1256   | No file  | `1cff356f6d64`  |
| 1250   | No file  | `1cff356f6d64`  |
| 1246   | No file  | `1cff356f6d64`  |
| 1239   | No file  | `1cff356f6d64`  |
| 1230   | No file  | `1cff356f6d64`  |
| 1226   | No file  | `1cff356f6d64`  |
| 1220   | No file  | `1cff356f6d64`  |
| 1217   | No file  | `1cff356f6d64`  |
| 1211   | No file  | `1cff356f6d64`  |
| 1210   | No file  | `1cff356f6d64`  |
| 1208   | No file  | `1cff356f6d64`  |
| 1203   | No file  | `1cff356f6d64`  |
| 1197   | No file  | `1cff356f6d64`  |
| 1194   | No file  | `1cff356f6d64`  |
| 1192   | No file  | `1cff356f6d64`  |
| 1187   | No file  | `1cff356f6d64`  |
| 1183   | No file  | `1cff356f6d64`  |
| 1177   | No file  | `1cff356f6d64`  |
| 1173   | No file  | `1cff356f6d64`  |
| 1167   | No file  | `1cff356f6d64`  |
| 1164   | No file  | `1cff356f6d64`  |
| 1156   | No file  | `1cff356f6d64`  |
| 1149   | No file  | `1cff356f6d64`  |
| 1144   | No file  | `1cff356f6d64`  |
| 1137   | No file  | `1cff356f6d64`  |
| 1132   | No file  | `1cff356f6d64`  |
| 1127   | No file  | `1cff356f6d64`  |
| 1122   | No file  | `1cff356f6d64`  |
| 1118   | No file  | `1cff356f6d64`  |
| 1114   | No file  | `1cff356f6d64`  |
| 1109   | No file  | `1cff356f6d64`  |
| 1102   | No file  | `1cff356f6d64`  |
| 1096   | No file  | `1cff356f6d64`  |
| 1088   | No file  | `1cff356f6d64`  |
| 1081   | No file  | `1cff356f6d64`  |
| 1076   | No file  | `1cff356f6d64`  |
| 1069   | No file  | `1cff356f6d64`  |
| 1064   | No file  | `1cff356f6d64`  |
| 1058   | No file  | `1cff356f6d64`  |
| 1051   | No file  | `1cff356f6d64`  |
| 1044   | No file  | `1cff356f6d64`  |
| 1036   | No file  | `1cff356f6d64`  |
| 1026   | No file  | `1cff356f6d64`  |
| 1016   | No file  | `1cff356f6d64`  |
| 1009   | No file  | `1cff356f6d64`  |
| 1005   | No file  | `1cff356f6d64`  |
| 1000   | No file  | `1cff356f6d64`  |
| 998    | No file  | `1cff356f6d64`  |
| 990    | No file  | `1cff356f6d64`  |
| 979    | No file  | `1cff356f6d64`  |
| 972    | No file  | `1cff356f6d64`  |
| 963    | No file  | `1cff356f6d64`  |
| 955    | No file  | `1cff356f6d64`  |
| 946    | No file  | `1cff356f6d64`  |
| 938    | No file  | `1cff356f6d64`  |
| 927    | No file  | `1cff356f6d64`  |
| 911    | No file  | `1cff356f6d64`  |
| 904    | No file  | `1cff356f6d64`  |
| 899    | No file  | `1cff356f6d64`  |
| 894    | No file  | `1cff356f6d64`  |
| 885    | No file  | `1cff356f6d64`  |
| 879    | No file  | `1cff356f6d64`  |
| 872    | No file  | `1cff356f6d64`  |
| 864    | No file  | `1cff356f6d64`  |
| 855    | No file  | `1cff356f6d64`  |
| 853    | No file  | `1cff356f6d64`  |
| 845    | No file  | `1cff356f6d64`  |
| 837    | No file  | `1cff356f6d64`  |
| 829    | No file  | `1cff356f6d64`  |
| 822    | No file  | `1cff356f6d64`  |
| 814    | No file  | `1cff356f6d64`  |
| 805    | No file  | `1cff356f6d64`  |
| 794    | No file  | `1cff356f6d64`  |
| 787    | No file  | `1cff356f6d64`  |
| 780    | No file  | `1cff356f6d64`  |
| 771    | No file  | `1cff356f6d64`  |
| 760    | No file  | `1cff356f6d64`  |
| 748    | No file  | `1cff356f6d64`  |
| 741    | No file  | `1cff356f6d64`  |
| 736    | No file  | `1cff356f6d64`  |
| 731    | No file  | `1cff356f6d64`  |
| 723    | No file  | `1cff356f6d64`  |
| 711    | No file  | `1cff356f6d64`  |
| 707    | No file  | `1cff356f6d64`  |
| 697    | No file  | `1cff356f6d64`  |
| 689    | No file  | `1cff356f6d64`  |
| 683    | No file  | `1cff356f6d64`  |
| 678    | No file  | `1cff356f6d64`  |
| 670    | No file  | `1cff356f6d64`  |
| 661    | No file  | `1cff356f6d64`  |
| 656    | No file  | `1cff356f6d64`  |
| 652    | No file  | `1cff356f6d64`  |
| 643    | No file  | `1cff356f6d64`  |
| 637    | No file  | `1cff356f6d64`  |
| 630    | No file  | `1cff356f6d64`  |
| 627    | No file  | `1cff356f6d64`  |
| 621    | No file  | `1cff356f6d64`  |
| 617    | No file  | `1cff356f6d64`  |
| 615    | No file  | `1cff356f6d64`  |
| 606    | No file  | `1cff356f6d64`  |
| 599    | No file  | `1cff356f6d64`  |
| 592    | No file  | `1cff356f6d64`  |
| 586    | No file  | `1cff356f6d64`  |
| 577    | No file  | `1cff356f6d64`  |
| 569    | No file  | `1cff356f6d64`  |
| 561    | No file  | `1cff356f6d64`  |
| 554    | No file  | `1cff356f6d64`  |
| 542    | No file  | `1cff356f6d64`  |
| 532    | No file  | `1cff356f6d64`  |
| 531    | No file  | `1cff356f6d64`  |
| 526    | No file  | `1cff356f6d64`  |
| 521    | No file  | `1cff356f6d64`  |
| 517    | No file  | `1cff356f6d64`  |
| 510    | No file  | `1cff356f6d64`  |
| 508    | No file  | `1cff356f6d64`  |
| 504    | No file  | `1cff356f6d64`  |
| 497    | No file  | `1cff356f6d64`  |
| 491    | No file  | `1cff356f6d64`  |
| 485    | No file  | `1cff356f6d64`  |
| 478    | No file  | `1cff356f6d64`  |
| 472    | No file  | `1cff356f6d64`  |
| 466    | No file  | `1cff356f6d64`  |
| 457    | No file  | `1cff356f6d64`  |
| 452    | No file  | `1cff356f6d64`  |
| 449    | No file  | `1cff356f6d64`  |
| 435    | No file  | `1cff356f6d64`  |

<!-- versions:end -->

## Companion Files

The file is self-contained. The handler reads class names through the shared
LOC lookup:

| File                  | Required | Role                                              |
| --------------------- | -------- | ------------------------------------------------- |
| `languagedata_en.loc` | Optional | Class names (LOC type 21, `str_id1` = class type) |

All multi-byte values are little-endian.

## Layout 5

Client 3561 added 16 bytes to the Stat Body: 8 zero bytes after
`varied_speed_rate` and 8 after `max_varied_speed`. Without them, all 47 rows
are the same on clients 3537 and 3561.

### File Layout

A PABR file with no row count after the magic: the rows start at `+0x04`
and fill the space up to the string table.

| Offset              | Type               | Field        | Notes                                                  |
| ------------------- | ------------------ | ------------ | ------------------------------------------------------ |
| `+0x00`             | char[4]            | magic        | ASCII `PABR`                                           |
| `+0x04`             | Row[..table_start] | rows         | 47 rows (class types 0 to 46) on client 3464; see Row  |
| `rows+0x00`         | String Table       | string_table | See String Table                                       |
| `EOF-0x08`          | u32                | table_start  | Offset of the string table, where the rows end         |
| `EOF-0x04`          | u32                | zero         | Always 0                                               |

The string table holds one wide string, `1D1`, as in `experience.bss`.

### Row (217 bytes)

| Offset  | Type       | Field      | Notes |
| ------- | ---------- | ---------- | ----- |
| `+0x00` | u8         | class_type | Equals the row index; the class type `getClassType()` returns |
| `+0x01` | u32        | unknown_01 | `0` on every row |
| `+0x05` | Stat Body  | stats      | The [experience.bss](experience_bss.md) Stat Body |
| `+0x91` | Attack[3]  | attacks    | Direct, ranged and magic attack, see Attack |
| `+0xA9` | Defense[3] | defenses   | Against direct, ranged and magic attacks, see Defense |

### Stat Body (140 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | `1.0` placeholder |
| `+0x04` | i32       | max_mp                          | `1` placeholder |
| `+0x08` | i32[5]    | sub_resource_point              | One per sub resource kind, see [Sub Resource Points](experience_bss.md#sub-resource-points). Always `0` |
| `+0x1C` | f32       | hp_regen                        | `1.0` on every row |
| `+0x20` | i32       | mp_regen                        | `0` on every row |
| `+0x24` | i32       | ap_regen                        | `0` on every row |
| `+0x28` | i32       | regen_sub_resource_point        | `0` on every row |
| `+0x2C` | i32       | active_regen_sub_resource_point | `0` on every row |
| `+0x30` | i32       | critical_rate                   | `0` on every row |
| `+0x34` | i32       | max_critical_rate               | `0` on every row |
| `+0x38` | i32       | max_drop_item_luck              | `5` on every row |
| `+0x3C` | i32       | max_fishing_luck                | `5` on every row |
| `+0x40` | i32       | max_collection_luck             | `5` on every row |
| `+0x44` | i64       | max_weight                      | `0` on every row |
| `+0x4C` | f32       | production_hit                  | `1.0` on every row |
| `+0x50` | i32       | suspension                      | `0` on every row |
| `+0x54` | i32[3]    | varied_speed_rate               | Attack, movement and casting speed, `0` on every row |
| `+0x60` | bytes[8]  | unknown_60                      | Always `0` |
| `+0x68` | i32[3]    | max_varied_speed                | Attack, movement and casting speed limits, `5, 5, 5` on every row |
| `+0x74` | bytes[8]  | unknown_74                      | Always `0` |
| `+0x7C` | f32       | injury_hp_regen                 | `1.0` on every row |
| `+0x80` | f32       | ap_bonus                        | AP `+1` on every row |
| `+0x84` | f32       | dp_bonus                        | DP `+1` on every row |
| `+0x88` | bytes[4]  | unknown_88                      | Always `0` |

The names come from the [experience.bss](experience_bss.md#field-names) Field
Names. The values are from client 3464, those of the runs at `+0x60` and
`+0x74` from client 3561.

### Attack (8 bytes)

| Offset  | Type | Field    | Notes |
| ------- | ---- | -------- | ----- |
| `+0x00` | u32  | dice_ref | String index of the damage dice, `0` on every row |
| `+0x04` | f32  | accuracy | Always `0` |

### Defense (16 bytes)

| Offset  | Type | Field                   | Notes |
| ------- | ---- | ----------------------- | ----- |
| `+0x00` | f32  | evasion                 | Always `0` |
| `+0x04` | f32  | hidden_evasion          | Always `0` |
| `+0x08` | f32  | damage_reduction        | Always `0` |
| `+0x0C` | f32  | hidden_damage_reduction | Always `0` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                      |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries                    |

## Layout 4

The two 8-byte runs around `max_varied_speed` do not exist. The file has no row
count, so the parser tells the layouts apart by `class_type`, which counts up
from `0`.

### Row (201 bytes)

| Offset  | Type       | Field      | Notes |
| ------- | ---------- | ---------- | ----- |
| `+0x00` | u8         | class_type | |
| `+0x01` | u32        | unknown_01 | |
| `+0x05` | Stat Body  | stats      | |
| `+0x81` | Attack[3]  | attacks    | |
| `+0x99` | Defense[3] | defenses   | |

### Stat Body (124 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i32[5]    | sub_resource_point              | |
| `+0x1C` | f32       | hp_regen                        | |
| `+0x20` | i32       | mp_regen                        | |
| `+0x24` | i32       | ap_regen                        | |
| `+0x28` | i32       | regen_sub_resource_point        | |
| `+0x2C` | i32       | active_regen_sub_resource_point | |
| `+0x30` | i32       | critical_rate                   | |
| `+0x34` | i32       | max_critical_rate               | |
| `+0x38` | i32       | max_drop_item_luck              | |
| `+0x3C` | i32       | max_fishing_luck                | |
| `+0x40` | i32       | max_collection_luck             | |
| `+0x44` | i64       | max_weight                      | |
| `+0x4C` | f32       | production_hit                  | |
| `+0x50` | i32       | suspension                      | |
| `+0x54` | i32[3]    | varied_speed_rate               | |
| `+0x60` | i32[3]    | max_varied_speed                | |
| `+0x6C` | f32       | injury_hp_regen                 | |
| `+0x70` | f32       | ap_bonus                        | |
| `+0x74` | f32       | dp_bonus                        | |
| `+0x78` | bytes[4]  | unknown_88                      | |

## Layout 3

No 4 bytes after `dp_bonus`.

### Row (197 bytes)

| Offset  | Type       | Field      | Notes |
| ------- | ---------- | ---------- | ----- |
| `+0x00` | u8         | class_type | |
| `+0x01` | u32        | unknown_01 | |
| `+0x05` | Stat Body  | stats      | |
| `+0x7D` | Attack[3]  | attacks    | |
| `+0x95` | Defense[3] | defenses   | |

### Stat Body (120 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i32[5]    | sub_resource_point              | |
| `+0x1C` | f32       | hp_regen                        | |
| `+0x20` | i32       | mp_regen                        | |
| `+0x24` | i32       | ap_regen                        | |
| `+0x28` | i32       | regen_sub_resource_point        | |
| `+0x2C` | i32       | active_regen_sub_resource_point | |
| `+0x30` | i32       | critical_rate                   | |
| `+0x34` | i32       | max_critical_rate               | |
| `+0x38` | i32       | max_drop_item_luck              | |
| `+0x3C` | i32       | max_fishing_luck                | |
| `+0x40` | i32       | max_collection_luck             | |
| `+0x44` | i64       | max_weight                      | |
| `+0x4C` | f32       | production_hit                  | |
| `+0x50` | i32       | suspension                      | |
| `+0x54` | i32[3]    | varied_speed_rate               | |
| `+0x60` | i32[3]    | max_varied_speed                | |
| `+0x6C` | f32       | injury_hp_regen                 | |
| `+0x70` | f32       | ap_bonus                        | |
| `+0x74` | f32       | dp_bonus                        | |

## Layout 2

`damage_resistance` sits before `varied_speed_rate`.

### Row (209 bytes)

| Offset  | Type       | Field      | Notes |
| ------- | ---------- | ---------- | ----- |
| `+0x00` | u8         | class_type | |
| `+0x01` | u32        | unknown_01 | |
| `+0x05` | Stat Body  | stats      | |
| `+0x89` | Attack[3]  | attacks    | |
| `+0xA1` | Defense[3] | defenses   | |

### Stat Body (132 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i32[5]    | sub_resource_point              | |
| `+0x1C` | f32       | hp_regen                        | |
| `+0x20` | i32       | mp_regen                        | |
| `+0x24` | i32       | ap_regen                        | |
| `+0x28` | i32       | regen_sub_resource_point        | |
| `+0x2C` | i32       | active_regen_sub_resource_point | |
| `+0x30` | i32       | critical_rate                   | |
| `+0x34` | i32       | max_critical_rate               | |
| `+0x38` | i32       | max_drop_item_luck              | |
| `+0x3C` | i32       | max_fishing_luck                | |
| `+0x40` | i32       | max_collection_luck             | |
| `+0x44` | i64       | max_weight                      | |
| `+0x4C` | f32       | production_hit                  | |
| `+0x50` | i32       | suspension                      | |
| `+0x54` | i32[3]    | damage_resistance               | Direct, ranged, magic: `0` on every row |
| `+0x60` | i32[3]    | varied_speed_rate               | |
| `+0x6C` | i32[3]    | max_varied_speed                | |
| `+0x78` | f32       | injury_hp_regen                 | |
| `+0x7C` | f32       | ap_bonus                        | |
| `+0x80` | f32       | dp_bonus                        | |

## Layout 1

The Stat Body has a `stun_gauge`, and a damage rate ends the row.

### Row (215 bytes)

| Offset  | Type       | Field       | Notes |
| ------- | ---------- | ----------- | ----- |
| `+0x00` | u8         | class_type  | |
| `+0x01` | u32        | unknown_01  | |
| `+0x05` | Stat Body  | stats       | |
| `+0x8B` | Attack[3]  | attacks     | |
| `+0xA3` | Defense[3] | defenses    | |
| `+0xD3` | i32        | damage_rate | The rate of the damage dice in millionths, as in [experience.bss](experience_bss.md) |

### Stat Body (134 bytes)

| Offset  | Type      | Field                           | Notes |
| ------- | --------- | ------------------------------- | ----- |
| `+0x00` | f32       | max_hp                          | |
| `+0x04` | i32       | max_mp                          | |
| `+0x08` | i16       | stun_gauge                      | |
| `+0x0A` | i32[5]    | sub_resource_point              | |
| `+0x1E` | f32       | hp_regen                        | |
| `+0x22` | i32       | mp_regen                        | |
| `+0x26` | i32       | ap_regen                        | |
| `+0x2A` | i32       | regen_sub_resource_point        | |
| `+0x2E` | i32       | active_regen_sub_resource_point | |
| `+0x32` | i32       | critical_rate                   | |
| `+0x36` | i32       | max_critical_rate               | |
| `+0x3A` | i32       | max_drop_item_luck              | |
| `+0x3E` | i32       | max_fishing_luck                | |
| `+0x42` | i32       | max_collection_luck             | |
| `+0x46` | i64       | max_weight                      | |
| `+0x4E` | f32       | production_hit                  | |
| `+0x52` | i32       | suspension                      | |
| `+0x56` | i32[3]    | damage_resistance               | |
| `+0x62` | i32[3]    | varied_speed_rate               | |
| `+0x6E` | i32[3]    | max_varied_speed                | |
| `+0x7A` | f32       | injury_hp_regen                 | |
| `+0x7E` | f32       | ap_bonus                        | |
| `+0x82` | f32       | dp_bonus                        | |

## Notes

- On client 3464 all 47 bodies are byte-identical and equal the
  `experience.bss` level 60 to 130 body, the one with both bonuses.
- The table has a row for every class type, while the LOC type 37 server
  text (id `970407542`) opens Hardcore characters to four classes: Warrior,
  Ranger, Sorceress and Berserker. The class list that
  `ToClient_getHardCorePossbieClassFromIndex()` returns in
  `panel_lobby_classselect_renew.lua` is the `possible_class_types` list of
  [`hardcorechanneletcoptionstaticstatus.bss`](hardcorechanneletcoptionstaticstatus_bss.md),
  29 class types on client 3474.
- The two `5, 5, 5` triads are the drop item, fishing and collection luck
  limits and `max_varied_speed`, named in the
  [experience.bss](experience_bss.md#field-names) Field Names.
- bdo-data-extractor describes the same 201-byte rows and the level 60
  match.
- The parser is `_bss/hardcorecharacterstatstaticstatus/parser.py`; it reads
  the body through `_common/stat_body.py`.

## Open Questions

### What Reads the Table

No client Lua names the file or a function that returns its values. The
Hardcore basic info panel (`panel_characterinfo_hardcore_basic_all_3.lua`,
`FromClient_CharInfoBasic_HardCore_All_BattleStatUpdate`) shows total AP and
DP through `ToClient_getOffence()` and `ToClient_getDefence()`, the same
getters the normal panel calls, so a Hardcore character's totals do not show
whether the server adds this row in place of the `experience.bss` record.
Garmoth's Hardcore PvP Server guide (pre-season, March 2025) lists a level 63
start and Combat EXP as unavailable. Level 63 falls in the `experience.bss`
level 60 to 130 range, whose body equals every row here, so both readings give
the same AP and DP. The client data holds no starting level: the lobby reads
the entry level from `ToClient_isHardCoreChannelEnterPossibleLevel()`.
