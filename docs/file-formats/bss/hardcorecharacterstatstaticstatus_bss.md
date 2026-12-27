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
| 5      | 3561 and later | `hardcorecharacterstatstaticstatus.bss` | 10,226 | 47 Stat Body, 141 Attack, 141 Defense, 47 Row | 8         |
| 4      | 3326 to 3537   | `hardcorecharacterstatstaticstatus.bss` | 9,474  | 47 Stat Body, 141 Attack, 141 Defense, 47 Row | 8         |
| 3      | 3030 to 3321   | `hardcorecharacterstatstaticstatus.bss` | 7,316  | 37 Stat Body, 111 Attack, 111 Defense, 37 Row | 8         |
| 2      | 2919 to 3021   | `hardcorecharacterstatstaticstatus.bss` | 7,760  | 37 Stat Body, 111 Attack, 111 Defense, 37 Row | 8         |
| 1      | 2834 to 2907   | `hardcorecharacterstatstaticstatus.bss` | 7,982  | 37 Stat Body, 111 Attack, 111 Defense, 37 Row | 8         |

| Layout | File                                    | Known           | Unknown         |
| ------ | --------------------------------------- | --------------- | --------------- |
| 5      | `hardcorecharacterstatstaticstatus.bss` | 8,346 B (81.6%) | 1,880 B (18.4%) |
| 4      | `hardcorecharacterstatstaticstatus.bss` | 8,346 B (88.1%) | 1,128 B (11.9%) |
| 3      | `hardcorecharacterstatstaticstatus.bss` | 6,576 B (89.9%) | 740 B (10.1%)   |
| 2      | `hardcorecharacterstatstaticstatus.bss` | 7,020 B (90.5%) | 740 B (9.5%)    |
| 1      | `hardcorecharacterstatstaticstatus.bss` | 7,242 B (90.7%) | 740 B (9.3%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 5 | `b19e00113ff6`  |
| 3537   | Layout 4 | `b19e00113ff6`  |
| 3483   | Layout 4 | `b19e00113ff6`  |
| 3482   | Layout 4 | `b19e00113ff6`  |
| 3474   | Layout 4 | `b19e00113ff6`  |
| 3473   | Layout 4 | `b19e00113ff6`  |
| 3464   | Layout 4 | `b19e00113ff6`  |
| 3458   | Layout 4 | `b19e00113ff6`  |
| 3454   | Layout 4 | `b19e00113ff6`  |
| 3444   | Layout 4 | `b19e00113ff6`  |
| 3435   | Layout 4 | `b19e00113ff6`  |
| 3426   | Layout 4 | `b19e00113ff6`  |
| 3418   | Layout 4 | `b19e00113ff6`  |
| 3412   | Layout 4 | `b19e00113ff6`  |
| 3402   | Layout 4 | `b19e00113ff6`  |
| 3396   | Layout 4 | `b19e00113ff6`  |
| 3387   | Layout 4 | `b19e00113ff6`  |
| 3381   | Layout 4 | `b19e00113ff6`  |
| 3373   | Layout 4 | `b19e00113ff6`  |
| 3364   | Layout 4 | `b19e00113ff6`  |
| 3356   | Layout 4 | `b19e00113ff6`  |
| 3349   | Layout 4 | `b19e00113ff6`  |
| 3342   | Layout 4 | `b19e00113ff6`  |
| 3335   | Layout 4 | `b19e00113ff6`  |
| 3326   | Layout 4 | `b19e00113ff6`  |
| 3321   | Layout 3 | `b19e00113ff6`  |
| 3314   | Layout 3 | `b19e00113ff6`  |
| 3303   | Layout 3 | `b19e00113ff6`  |
| 3302   | Layout 3 | `b19e00113ff6`  |
| 3293   | Layout 3 | `b19e00113ff6`  |
| 3283   | Layout 3 | `b19e00113ff6`  |
| 3275   | Layout 3 | `b19e00113ff6`  |
| 3267   | Layout 3 | `b19e00113ff6`  |
| 3258   | Layout 3 | `b19e00113ff6`  |
| 3251   | Layout 3 | `b19e00113ff6`  |
| 3242   | Layout 3 | `b19e00113ff6`  |
| 3235   | Layout 3 | `b19e00113ff6`  |
| 3229   | Layout 3 | `b19e00113ff6`  |
| 3212   | Layout 3 | `b19e00113ff6`  |
| 3203   | Layout 3 | `b19e00113ff6`  |
| 3193   | Layout 3 | `b19e00113ff6`  |
| 3186   | Layout 3 | `b19e00113ff6`  |
| 3177   | Layout 3 | `b19e00113ff6`  |
| 3169   | Layout 3 | `b19e00113ff6`  |
| 3158   | Layout 3 | `b19e00113ff6`  |
| 3151   | Layout 3 | `b19e00113ff6`  |
| 3144   | Layout 3 | `b19e00113ff6`  |
| 3133   | Layout 3 | `b19e00113ff6`  |
| 3125   | Layout 3 | `b19e00113ff6`  |
| 3118   | Layout 3 | `b19e00113ff6`  |
| 3111   | Layout 3 | `b19e00113ff6`  |
| 3103   | Layout 3 | `b19e00113ff6`  |
| 3095   | Layout 3 | `b19e00113ff6`  |
| 3086   | Layout 3 | `b19e00113ff6`  |
| 3072   | Layout 3 | `b19e00113ff6`  |
| 3062   | Layout 3 | `b19e00113ff6`  |
| 3052   | Layout 3 | `b19e00113ff6`  |
| 3045   | Layout 3 | `b19e00113ff6`  |
| 3037   | Layout 3 | `b19e00113ff6`  |
| 3030   | Layout 3 | `b19e00113ff6`  |
| 3021   | Layout 2 | `b19e00113ff6`  |
| 3012   | Layout 2 | `b19e00113ff6`  |
| 3002   | Layout 2 | `b19e00113ff6`  |
| 2995   | Layout 2 | `b19e00113ff6`  |
| 2987   | Layout 2 | `b19e00113ff6`  |
| 2978   | Layout 2 | `b19e00113ff6`  |
| 2970   | Layout 2 | `b19e00113ff6`  |
| 2959   | Layout 2 | `b19e00113ff6`  |
| 2951   | Layout 2 | `b19e00113ff6`  |
| 2942   | Layout 2 | `b19e00113ff6`  |
| 2935   | Layout 2 | `b19e00113ff6`  |
| 2932   | Layout 2 | `b19e00113ff6`  |
| 2923   | Layout 2 | `b19e00113ff6`  |
| 2919   | Layout 2 | `b19e00113ff6`  |
| 2907   | Layout 1 | `b19e00113ff6`  |
| 2900   | Layout 1 | `b19e00113ff6`  |
| 2891   | Layout 1 | `b19e00113ff6`  |
| 2882   | Layout 1 | `b19e00113ff6`  |
| 2872   | Layout 1 | `b19e00113ff6`  |
| 2863   | Layout 1 | `b19e00113ff6`  |
| 2855   | Layout 1 | `b19e00113ff6`  |
| 2849   | Layout 1 | `b19e00113ff6`  |
| 2844   | Layout 1 | `b19e00113ff6`  |
| 2834   | Layout 1 | `b19e00113ff6`  |
| 2825   | No file  | `b19e00113ff6`  |
| 2819   | No file  | `b19e00113ff6`  |
| 2811   | No file  | `b19e00113ff6`  |
| 2803   | No file  | `b19e00113ff6`  |
| 2794   | No file  | `b19e00113ff6`  |
| 2783   | No file  | `b19e00113ff6`  |
| 2774   | No file  | `b19e00113ff6`  |
| 2765   | No file  | `b19e00113ff6`  |
| 2756   | No file  | `b19e00113ff6`  |
| 2750   | No file  | `b19e00113ff6`  |
| 2743   | No file  | `b19e00113ff6`  |
| 2736   | No file  | `b19e00113ff6`  |
| 2726   | No file  | `b19e00113ff6`  |
| 2717   | No file  | `b19e00113ff6`  |
| 2709   | No file  | `b19e00113ff6`  |
| 2703   | No file  | `b19e00113ff6`  |
| 2695   | No file  | `b19e00113ff6`  |
| 2684   | No file  | `b19e00113ff6`  |
| 2672   | No file  | `b19e00113ff6`  |
| 2665   | No file  | `b19e00113ff6`  |
| 2657   | No file  | `b19e00113ff6`  |
| 2649   | No file  | `b19e00113ff6`  |
| 2644   | No file  | `b19e00113ff6`  |
| 2637   | No file  | `b19e00113ff6`  |
| 2629   | No file  | `b19e00113ff6`  |
| 2619   | No file  | `b19e00113ff6`  |
| 2612   | No file  | `b19e00113ff6`  |
| 2606   | No file  | `b19e00113ff6`  |
| 2602   | No file  | `b19e00113ff6`  |
| 2601   | No file  | `b19e00113ff6`  |
| 2592   | No file  | `b19e00113ff6`  |
| 2583   | No file  | `b19e00113ff6`  |
| 2575   | No file  | `b19e00113ff6`  |
| 2567   | No file  | `b19e00113ff6`  |
| 2560   | No file  | `b19e00113ff6`  |
| 2553   | No file  | `b19e00113ff6`  |
| 2545   | No file  | `b19e00113ff6`  |
| 2538   | No file  | `b19e00113ff6`  |
| 2529   | No file  | `b19e00113ff6`  |
| 2519   | No file  | `b19e00113ff6`  |
| 2513   | No file  | `b19e00113ff6`  |
| 2510   | No file  | `b19e00113ff6`  |
| 2507   | No file  | `b19e00113ff6`  |
| 2503   | No file  | `b19e00113ff6`  |
| 2498   | No file  | `b19e00113ff6`  |
| 2492   | No file  | `b19e00113ff6`  |
| 2487   | No file  | `b19e00113ff6`  |
| 2480   | No file  | `b19e00113ff6`  |
| 2474   | No file  | `b19e00113ff6`  |
| 2468   | No file  | `b19e00113ff6`  |
| 2460   | No file  | `b19e00113ff6`  |
| 2453   | No file  | `b19e00113ff6`  |
| 2444   | No file  | `b19e00113ff6`  |
| 2438   | No file  | `b19e00113ff6`  |
| 2434   | No file  | `b19e00113ff6`  |
| 2429   | No file  | `b19e00113ff6`  |
| 2421   | No file  | `b19e00113ff6`  |
| 2414   | No file  | `b19e00113ff6`  |
| 2407   | No file  | `b19e00113ff6`  |
| 2401   | No file  | `b19e00113ff6`  |
| 2397   | No file  | `b19e00113ff6`  |
| 2393   | No file  | `b19e00113ff6`  |
| 2384   | No file  | `b19e00113ff6`  |
| 2378   | No file  | `b19e00113ff6`  |
| 2372   | No file  | `b19e00113ff6`  |
| 2358   | No file  | `b19e00113ff6`  |
| 2352   | No file  | `b19e00113ff6`  |
| 2347   | No file  | `b19e00113ff6`  |
| 2343   | No file  | `b19e00113ff6`  |
| 2335   | No file  | `b19e00113ff6`  |
| 2327   | No file  | `b19e00113ff6`  |
| 2324   | No file  | `b19e00113ff6`  |
| 2319   | No file  | `b19e00113ff6`  |
| 2313   | No file  | `b19e00113ff6`  |
| 2308   | No file  | `b19e00113ff6`  |
| 2302   | No file  | `b19e00113ff6`  |
| 2295   | No file  | `b19e00113ff6`  |
| 2290   | No file  | `b19e00113ff6`  |
| 2284   | No file  | `b19e00113ff6`  |
| 2276   | No file  | `b19e00113ff6`  |
| 2269   | No file  | `b19e00113ff6`  |
| 2259   | No file  | `b19e00113ff6`  |
| 2250   | No file  | `b19e00113ff6`  |
| 2243   | No file  | `b19e00113ff6`  |
| 2235   | No file  | `b19e00113ff6`  |
| 2229   | No file  | `b19e00113ff6`  |
| 2224   | No file  | `b19e00113ff6`  |
| 2218   | No file  | `b19e00113ff6`  |
| 2215   | No file  | `b19e00113ff6`  |
| 2207   | No file  | `b19e00113ff6`  |
| 2203   | No file  | `b19e00113ff6`  |
| 2196   | No file  | `b19e00113ff6`  |
| 2192   | No file  | `b19e00113ff6`  |
| 2189   | No file  | `b19e00113ff6`  |
| 2183   | No file  | `b19e00113ff6`  |
| 2179   | No file  | `b19e00113ff6`  |
| 2171   | No file  | `b19e00113ff6`  |
| 2163   | No file  | `b19e00113ff6`  |
| 2156   | No file  | `b19e00113ff6`  |
| 2151   | No file  | `b19e00113ff6`  |
| 2147   | No file  | `b19e00113ff6`  |
| 2142   | No file  | `b19e00113ff6`  |
| 2138   | No file  | `b19e00113ff6`  |
| 2134   | No file  | `b19e00113ff6`  |
| 2130   | No file  | `b19e00113ff6`  |
| 2122   | No file  | `b19e00113ff6`  |
| 2107   | No file  | `b19e00113ff6`  |
| 2098   | No file  | `b19e00113ff6`  |
| 2089   | No file  | `b19e00113ff6`  |
| 2081   | No file  | `b19e00113ff6`  |
| 2073   | No file  | `b19e00113ff6`  |
| 2067   | No file  | `b19e00113ff6`  |
| 2063   | No file  | `b19e00113ff6`  |
| 2059   | No file  | `b19e00113ff6`  |
| 2052   | No file  | `b19e00113ff6`  |
| 2044   | No file  | `b19e00113ff6`  |
| 2039   | No file  | `b19e00113ff6`  |
| 2032   | No file  | `b19e00113ff6`  |
| 2025   | No file  | `b19e00113ff6`  |
| 2011   | No file  | `b19e00113ff6`  |
| 2005   | No file  | `b19e00113ff6`  |
| 2000   | No file  | `b19e00113ff6`  |
| 1996   | No file  | `b19e00113ff6`  |
| 1991   | No file  | `b19e00113ff6`  |
| 1985   | No file  | `b19e00113ff6`  |
| 1980   | No file  | `b19e00113ff6`  |
| 1969   | No file  | `b19e00113ff6`  |
| 1964   | No file  | `b19e00113ff6`  |
| 1958   | No file  | `b19e00113ff6`  |
| 1950   | No file  | `b19e00113ff6`  |
| 1945   | No file  | `b19e00113ff6`  |
| 1937   | No file  | `b19e00113ff6`  |
| 1933   | No file  | `b19e00113ff6`  |
| 1927   | No file  | `b19e00113ff6`  |
| 1921   | No file  | `b19e00113ff6`  |
| 1914   | No file  | `b19e00113ff6`  |
| 1908   | No file  | `b19e00113ff6`  |
| 1897   | No file  | `b19e00113ff6`  |
| 1892   | No file  | `b19e00113ff6`  |
| 1886   | No file  | `b19e00113ff6`  |
| 1881   | No file  | `b19e00113ff6`  |
| 1871   | No file  | `b19e00113ff6`  |
| 1866   | No file  | `b19e00113ff6`  |
| 1862   | No file  | `b19e00113ff6`  |
| 1854   | No file  | `b19e00113ff6`  |
| 1846   | No file  | `b19e00113ff6`  |
| 1838   | No file  | `b19e00113ff6`  |
| 1832   | No file  | `b19e00113ff6`  |
| 1826   | No file  | `b19e00113ff6`  |
| 1822   | No file  | `b19e00113ff6`  |
| 1818   | No file  | `b19e00113ff6`  |
| 1804   | No file  | `b19e00113ff6`  |
| 1794   | No file  | `b19e00113ff6`  |
| 1790   | No file  | `b19e00113ff6`  |
| 1784   | No file  | `b19e00113ff6`  |
| 1774   | No file  | `b19e00113ff6`  |
| 1771   | No file  | `b19e00113ff6`  |
| 1762   | No file  | `b19e00113ff6`  |
| 1759   | No file  | `b19e00113ff6`  |
| 1754   | No file  | `b19e00113ff6`  |
| 1749   | No file  | `b19e00113ff6`  |
| 1743   | No file  | `b19e00113ff6`  |
| 1737   | No file  | `b19e00113ff6`  |
| 1731   | No file  | `b19e00113ff6`  |
| 1725   | No file  | `b19e00113ff6`  |
| 1717   | No file  | `b19e00113ff6`  |
| 1710   | No file  | `b19e00113ff6`  |
| 1704   | No file  | `b19e00113ff6`  |
| 1698   | No file  | `b19e00113ff6`  |
| 1690   | No file  | `b19e00113ff6`  |
| 1685   | No file  | `b19e00113ff6`  |
| 1680   | No file  | `b19e00113ff6`  |
| 1674   | No file  | `b19e00113ff6`  |
| 1668   | No file  | `b19e00113ff6`  |
| 1659   | No file  | `b19e00113ff6`  |
| 1649   | No file  | `b19e00113ff6`  |
| 1642   | No file  | `b19e00113ff6`  |
| 1636   | No file  | `b19e00113ff6`  |
| 1628   | No file  | `b19e00113ff6`  |
| 1622   | No file  | `b19e00113ff6`  |
| 1614   | No file  | `b19e00113ff6`  |
| 1608   | No file  | `b19e00113ff6`  |
| 1602   | No file  | `b19e00113ff6`  |
| 1598   | No file  | `b19e00113ff6`  |
| 1594   | No file  | `b19e00113ff6`  |
| 1590   | No file  | `b19e00113ff6`  |
| 1587   | No file  | `b19e00113ff6`  |
| 1584   | No file  | `b19e00113ff6`  |
| 1579   | No file  | `b19e00113ff6`  |
| 1572   | No file  | `b19e00113ff6`  |
| 1565   | No file  | `b19e00113ff6`  |
| 1559   | No file  | `b19e00113ff6`  |
| 1554   | No file  | `b19e00113ff6`  |
| 1547   | No file  | `b19e00113ff6`  |
| 1537   | No file  | `b19e00113ff6`  |
| 1529   | No file  | `b19e00113ff6`  |
| 1524   | No file  | `b19e00113ff6`  |
| 1519   | No file  | `b19e00113ff6`  |
| 1509   | No file  | `b19e00113ff6`  |
| 1506   | No file  | `b19e00113ff6`  |
| 1504   | No file  | `b19e00113ff6`  |
| 1500   | No file  | `b19e00113ff6`  |
| 1493   | No file  | `b19e00113ff6`  |
| 1489   | No file  | `b19e00113ff6`  |
| 1485   | No file  | `b19e00113ff6`  |
| 1481   | No file  | `b19e00113ff6`  |
| 1474   | No file  | `b19e00113ff6`  |
| 1466   | No file  | `b19e00113ff6`  |
| 1462   | No file  | `b19e00113ff6`  |
| 1459   | No file  | `b19e00113ff6`  |
| 1453   | No file  | `b19e00113ff6`  |
| 1450   | No file  | `b19e00113ff6`  |
| 1445   | No file  | `b19e00113ff6`  |
| 1439   | No file  | `b19e00113ff6`  |
| 1433   | No file  | `b19e00113ff6`  |
| 1430   | No file  | `b19e00113ff6`  |
| 1426   | No file  | `b19e00113ff6`  |
| 1421   | No file  | `b19e00113ff6`  |
| 1417   | No file  | `b19e00113ff6`  |
| 1416   | No file  | `b19e00113ff6`  |
| 1409   | No file  | `b19e00113ff6`  |
| 1405   | No file  | `b19e00113ff6`  |
| 1401   | No file  | `b19e00113ff6`  |
| 1396   | No file  | `b19e00113ff6`  |
| 1391   | No file  | `b19e00113ff6`  |
| 1390   | No file  | `b19e00113ff6`  |
| 1386   | No file  | `b19e00113ff6`  |
| 1381   | No file  | `b19e00113ff6`  |
| 1379   | No file  | `b19e00113ff6`  |
| 1372   | No file  | `b19e00113ff6`  |
| 1366   | No file  | `b19e00113ff6`  |
| 1364   | No file  | `b19e00113ff6`  |
| 1363   | No file  | `b19e00113ff6`  |
| 1360   | No file  | `b19e00113ff6`  |
| 1358   | No file  | `b19e00113ff6`  |
| 1355   | No file  | `b19e00113ff6`  |
| 1351   | No file  | `b19e00113ff6`  |
| 1348   | No file  | `b19e00113ff6`  |
| 1346   | No file  | `b19e00113ff6`  |
| 1341   | No file  | `b19e00113ff6`  |
| 1340   | No file  | `b19e00113ff6`  |
| 1338   | No file  | `b19e00113ff6`  |
| 1335   | No file  | `b19e00113ff6`  |
| 1333   | No file  | `b19e00113ff6`  |
| 1329   | No file  | `b19e00113ff6`  |
| 1327   | No file  | `b19e00113ff6`  |
| 1324   | No file  | `b19e00113ff6`  |
| 1321   | No file  | `b19e00113ff6`  |
| 1319   | No file  | `b19e00113ff6`  |
| 1318   | No file  | `b19e00113ff6`  |
| 1316   | No file  | `b19e00113ff6`  |
| 1313   | No file  | `b19e00113ff6`  |
| 1311   | No file  | `b19e00113ff6`  |
| 1309   | No file  | `b19e00113ff6`  |
| 1304   | No file  | `b19e00113ff6`  |
| 1292   | No file  | `b19e00113ff6`  |
| 1286   | No file  | `b19e00113ff6`  |
| 1280   | No file  | `b19e00113ff6`  |
| 1276   | No file  | `b19e00113ff6`  |
| 1267   | No file  | `b19e00113ff6`  |
| 1261   | No file  | `b19e00113ff6`  |
| 1256   | No file  | `b19e00113ff6`  |
| 1250   | No file  | `b19e00113ff6`  |
| 1246   | No file  | `b19e00113ff6`  |
| 1239   | No file  | `b19e00113ff6`  |
| 1230   | No file  | `b19e00113ff6`  |
| 1226   | No file  | `b19e00113ff6`  |
| 1220   | No file  | `b19e00113ff6`  |
| 1217   | No file  | `b19e00113ff6`  |
| 1211   | No file  | `b19e00113ff6`  |
| 1210   | No file  | `b19e00113ff6`  |
| 1208   | No file  | `b19e00113ff6`  |
| 1203   | No file  | `b19e00113ff6`  |
| 1197   | No file  | `b19e00113ff6`  |
| 1194   | No file  | `b19e00113ff6`  |
| 1192   | No file  | `b19e00113ff6`  |
| 1187   | No file  | `b19e00113ff6`  |
| 1183   | No file  | `b19e00113ff6`  |
| 1177   | No file  | `b19e00113ff6`  |
| 1173   | No file  | `b19e00113ff6`  |
| 1167   | No file  | `b19e00113ff6`  |
| 1164   | No file  | `b19e00113ff6`  |
| 1156   | No file  | `b19e00113ff6`  |
| 1149   | No file  | `b19e00113ff6`  |
| 1144   | No file  | `b19e00113ff6`  |
| 1137   | No file  | `b19e00113ff6`  |
| 1132   | No file  | `b19e00113ff6`  |
| 1127   | No file  | `b19e00113ff6`  |
| 1122   | No file  | `b19e00113ff6`  |
| 1118   | No file  | `b19e00113ff6`  |
| 1114   | No file  | `b19e00113ff6`  |
| 1109   | No file  | `b19e00113ff6`  |
| 1102   | No file  | `b19e00113ff6`  |
| 1096   | No file  | `b19e00113ff6`  |
| 1088   | No file  | `b19e00113ff6`  |
| 1081   | No file  | `b19e00113ff6`  |
| 1076   | No file  | `b19e00113ff6`  |
| 1069   | No file  | `b19e00113ff6`  |
| 1064   | No file  | `b19e00113ff6`  |
| 1058   | No file  | `b19e00113ff6`  |
| 1051   | No file  | `b19e00113ff6`  |
| 1044   | No file  | `b19e00113ff6`  |
| 1036   | No file  | `b19e00113ff6`  |
| 1026   | No file  | `b19e00113ff6`  |
| 1016   | No file  | `b19e00113ff6`  |
| 1009   | No file  | `b19e00113ff6`  |
| 1005   | No file  | `b19e00113ff6`  |
| 1000   | No file  | `b19e00113ff6`  |
| 998    | No file  | `b19e00113ff6`  |
| 990    | No file  | `b19e00113ff6`  |
| 979    | No file  | `b19e00113ff6`  |
| 972    | No file  | `b19e00113ff6`  |
| 963    | No file  | `b19e00113ff6`  |
| 955    | No file  | `b19e00113ff6`  |
| 946    | No file  | `b19e00113ff6`  |
| 938    | No file  | `b19e00113ff6`  |
| 927    | No file  | `b19e00113ff6`  |
| 911    | No file  | `b19e00113ff6`  |
| 904    | No file  | `b19e00113ff6`  |
| 899    | No file  | `b19e00113ff6`  |
| 894    | No file  | `b19e00113ff6`  |
| 885    | No file  | `b19e00113ff6`  |
| 879    | No file  | `b19e00113ff6`  |
| 872    | No file  | `b19e00113ff6`  |
| 864    | No file  | `b19e00113ff6`  |
| 855    | No file  | `b19e00113ff6`  |
| 853    | No file  | `b19e00113ff6`  |
| 845    | No file  | `b19e00113ff6`  |
| 837    | No file  | `b19e00113ff6`  |
| 829    | No file  | `b19e00113ff6`  |
| 822    | No file  | `b19e00113ff6`  |
| 814    | No file  | `b19e00113ff6`  |
| 805    | No file  | `b19e00113ff6`  |
| 794    | No file  | `b19e00113ff6`  |
| 787    | No file  | `b19e00113ff6`  |
| 780    | No file  | `b19e00113ff6`  |
| 771    | No file  | `b19e00113ff6`  |
| 760    | No file  | `b19e00113ff6`  |
| 748    | No file  | `b19e00113ff6`  |
| 741    | No file  | `b19e00113ff6`  |
| 736    | No file  | `b19e00113ff6`  |
| 731    | No file  | `b19e00113ff6`  |
| 723    | No file  | `b19e00113ff6`  |
| 711    | No file  | `b19e00113ff6`  |
| 707    | No file  | `b19e00113ff6`  |
| 697    | No file  | `b19e00113ff6`  |
| 689    | No file  | `b19e00113ff6`  |
| 683    | No file  | `b19e00113ff6`  |
| 678    | No file  | `b19e00113ff6`  |
| 670    | No file  | `b19e00113ff6`  |
| 661    | No file  | `b19e00113ff6`  |
| 656    | No file  | `b19e00113ff6`  |
| 652    | No file  | `b19e00113ff6`  |
| 643    | No file  | `b19e00113ff6`  |
| 637    | No file  | `b19e00113ff6`  |
| 630    | No file  | `b19e00113ff6`  |
| 627    | No file  | `b19e00113ff6`  |
| 621    | No file  | `b19e00113ff6`  |
| 617    | No file  | `b19e00113ff6`  |
| 615    | No file  | `b19e00113ff6`  |
| 606    | No file  | `b19e00113ff6`  |
| 599    | No file  | `b19e00113ff6`  |
| 592    | No file  | `b19e00113ff6`  |
| 586    | No file  | `b19e00113ff6`  |
| 577    | No file  | `b19e00113ff6`  |
| 569    | No file  | `b19e00113ff6`  |
| 561    | No file  | `b19e00113ff6`  |
| 554    | No file  | `b19e00113ff6`  |
| 542    | No file  | `b19e00113ff6`  |
| 532    | No file  | `b19e00113ff6`  |
| 531    | No file  | `b19e00113ff6`  |
| 526    | No file  | `b19e00113ff6`  |
| 521    | No file  | `b19e00113ff6`  |
| 517    | No file  | `b19e00113ff6`  |
| 510    | No file  | `b19e00113ff6`  |
| 508    | No file  | `b19e00113ff6`  |
| 504    | No file  | `b19e00113ff6`  |
| 497    | No file  | `b19e00113ff6`  |
| 491    | No file  | `b19e00113ff6`  |
| 485    | No file  | `b19e00113ff6`  |
| 478    | No file  | `b19e00113ff6`  |
| 472    | No file  | `b19e00113ff6`  |
| 466    | No file  | `b19e00113ff6`  |
| 457    | No file  | `b19e00113ff6`  |
| 452    | No file  | `b19e00113ff6`  |
| 449    | No file  | `b19e00113ff6`  |
| 435    | No file  | `b19e00113ff6`  |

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
| `+0x08` | i32       | sub_resource_point              | `0` on every row |
| `+0x0C` | bytes[16] | unknown_0c                      | Always `0` |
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
| `+0x08` | i32       | sub_resource_point              | |
| `+0x0C` | bytes[16] | unknown_0c                      | |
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
| `+0x08` | i32       | sub_resource_point              | |
| `+0x0C` | bytes[16] | unknown_0c                      | |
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
| `+0x08` | i32       | sub_resource_point              | |
| `+0x0C` | bytes[16] | unknown_0c                      | |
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
| `+0x0A` | i32       | sub_resource_point              | |
| `+0x0E` | bytes[16] | unknown_0c                      | |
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
