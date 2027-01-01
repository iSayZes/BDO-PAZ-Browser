# `servantchecktitle.bss` Format

## Purpose

A title tied to owning a servant: the PABR magic, a u16, a `title.dbss`
title and a servant character key, then an empty string table. On client
3474 it holds title `2705` Captain Epheria ("Title Requirement: Exchange
Epheria Galleon Ship License") and character `31020` Epheria Galleon.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------------- | ----- | -------------- | --------- |
| 2      | 3561 and later | `servantchecktitle.bss` | 26    | 1 String Table | 4         |
| 1      | 2138 to 3537   | `servantchecktitle.bss` | 24    | 1 String Table | 4         |

| Layout | File                    | Known        | Unknown    |
| ------ | ----------------------- | ------------ | ---------- |
| 2      | `servantchecktitle.bss` | 24 B (92.3%) | 2 B (7.7%) |
| 1      | `servantchecktitle.bss` | 22 B (91.7%) | 2 B (8.3%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `170c4729cd4c`  |
| 3561   | Layout 2 | `170c4729cd4c`  |
| 3537   | Layout 1 | `170c4729cd4c`  |
| 3483   | Layout 1 | `170c4729cd4c`  |
| 3482   | Layout 1 | `170c4729cd4c`  |
| 3474   | Layout 1 | `170c4729cd4c`  |
| 3473   | Layout 1 | `170c4729cd4c`  |
| 3464   | Layout 1 | `170c4729cd4c`  |
| 3458   | Layout 1 | `170c4729cd4c`  |
| 3454   | Layout 1 | `170c4729cd4c`  |
| 3444   | Layout 1 | `170c4729cd4c`  |
| 3435   | Layout 1 | `170c4729cd4c`  |
| 3426   | Layout 1 | `170c4729cd4c`  |
| 3418   | Layout 1 | `170c4729cd4c`  |
| 3412   | Layout 1 | `170c4729cd4c`  |
| 3402   | Layout 1 | `170c4729cd4c`  |
| 3396   | Layout 1 | `170c4729cd4c`  |
| 3387   | Layout 1 | `170c4729cd4c`  |
| 3381   | Layout 1 | `170c4729cd4c`  |
| 3373   | Layout 1 | `170c4729cd4c`  |
| 3364   | Layout 1 | `170c4729cd4c`  |
| 3356   | Layout 1 | `170c4729cd4c`  |
| 3349   | Layout 1 | `170c4729cd4c`  |
| 3342   | Layout 1 | `170c4729cd4c`  |
| 3335   | Layout 1 | `170c4729cd4c`  |
| 3326   | Layout 1 | `170c4729cd4c`  |
| 3321   | Layout 1 | `170c4729cd4c`  |
| 3314   | Layout 1 | `170c4729cd4c`  |
| 3303   | Layout 1 | `170c4729cd4c`  |
| 3302   | Layout 1 | `170c4729cd4c`  |
| 3293   | Layout 1 | `170c4729cd4c`  |
| 3283   | Layout 1 | `170c4729cd4c`  |
| 3275   | Layout 1 | `170c4729cd4c`  |
| 3267   | Layout 1 | `170c4729cd4c`  |
| 3258   | Layout 1 | `170c4729cd4c`  |
| 3251   | Layout 1 | `170c4729cd4c`  |
| 3242   | Layout 1 | `170c4729cd4c`  |
| 3235   | Layout 1 | `170c4729cd4c`  |
| 3229   | Layout 1 | `170c4729cd4c`  |
| 3212   | Layout 1 | `170c4729cd4c`  |
| 3203   | Layout 1 | `170c4729cd4c`  |
| 3193   | Layout 1 | `170c4729cd4c`  |
| 3186   | Layout 1 | `170c4729cd4c`  |
| 3177   | Layout 1 | `170c4729cd4c`  |
| 3169   | Layout 1 | `170c4729cd4c`  |
| 3158   | Layout 1 | `170c4729cd4c`  |
| 3151   | Layout 1 | `170c4729cd4c`  |
| 3144   | Layout 1 | `170c4729cd4c`  |
| 3133   | Layout 1 | `170c4729cd4c`  |
| 3125   | Layout 1 | `170c4729cd4c`  |
| 3118   | Layout 1 | `170c4729cd4c`  |
| 3111   | Layout 1 | `170c4729cd4c`  |
| 3103   | Layout 1 | `170c4729cd4c`  |
| 3095   | Layout 1 | `170c4729cd4c`  |
| 3086   | Layout 1 | `170c4729cd4c`  |
| 3072   | Layout 1 | `170c4729cd4c`  |
| 3062   | Layout 1 | `170c4729cd4c`  |
| 3052   | Layout 1 | `170c4729cd4c`  |
| 3045   | Layout 1 | `170c4729cd4c`  |
| 3037   | Layout 1 | `170c4729cd4c`  |
| 3030   | Layout 1 | `170c4729cd4c`  |
| 3021   | Layout 1 | `170c4729cd4c`  |
| 3012   | Layout 1 | `170c4729cd4c`  |
| 3002   | Layout 1 | `170c4729cd4c`  |
| 2995   | Layout 1 | `170c4729cd4c`  |
| 2987   | Layout 1 | `170c4729cd4c`  |
| 2978   | Layout 1 | `170c4729cd4c`  |
| 2970   | Layout 1 | `170c4729cd4c`  |
| 2959   | Layout 1 | `170c4729cd4c`  |
| 2951   | Layout 1 | `170c4729cd4c`  |
| 2942   | Layout 1 | `170c4729cd4c`  |
| 2935   | Layout 1 | `170c4729cd4c`  |
| 2932   | Layout 1 | `170c4729cd4c`  |
| 2923   | Layout 1 | `170c4729cd4c`  |
| 2919   | Layout 1 | `170c4729cd4c`  |
| 2907   | Layout 1 | `170c4729cd4c`  |
| 2900   | Layout 1 | `170c4729cd4c`  |
| 2891   | Layout 1 | `170c4729cd4c`  |
| 2882   | Layout 1 | `170c4729cd4c`  |
| 2872   | Layout 1 | `170c4729cd4c`  |
| 2863   | Layout 1 | `170c4729cd4c`  |
| 2855   | Layout 1 | `170c4729cd4c`  |
| 2849   | Layout 1 | `170c4729cd4c`  |
| 2844   | Layout 1 | `170c4729cd4c`  |
| 2834   | Layout 1 | `170c4729cd4c`  |
| 2825   | Layout 1 | `170c4729cd4c`  |
| 2819   | Layout 1 | `170c4729cd4c`  |
| 2811   | Layout 1 | `170c4729cd4c`  |
| 2803   | Layout 1 | `170c4729cd4c`  |
| 2794   | Layout 1 | `170c4729cd4c`  |
| 2783   | Layout 1 | `170c4729cd4c`  |
| 2774   | Layout 1 | `170c4729cd4c`  |
| 2765   | Layout 1 | `170c4729cd4c`  |
| 2756   | Layout 1 | `170c4729cd4c`  |
| 2750   | Layout 1 | `170c4729cd4c`  |
| 2743   | Layout 1 | `170c4729cd4c`  |
| 2736   | Layout 1 | `170c4729cd4c`  |
| 2726   | Layout 1 | `170c4729cd4c`  |
| 2717   | Layout 1 | `170c4729cd4c`  |
| 2709   | Layout 1 | `170c4729cd4c`  |
| 2703   | Layout 1 | `170c4729cd4c`  |
| 2695   | Layout 1 | `170c4729cd4c`  |
| 2684   | Layout 1 | `170c4729cd4c`  |
| 2672   | Layout 1 | `170c4729cd4c`  |
| 2665   | Layout 1 | `170c4729cd4c`  |
| 2657   | Layout 1 | `170c4729cd4c`  |
| 2649   | Layout 1 | `170c4729cd4c`  |
| 2644   | Layout 1 | `170c4729cd4c`  |
| 2637   | Layout 1 | `170c4729cd4c`  |
| 2629   | Layout 1 | `170c4729cd4c`  |
| 2619   | Layout 1 | `170c4729cd4c`  |
| 2612   | Layout 1 | `170c4729cd4c`  |
| 2606   | Layout 1 | `170c4729cd4c`  |
| 2602   | Layout 1 | `170c4729cd4c`  |
| 2601   | Layout 1 | `170c4729cd4c`  |
| 2592   | Layout 1 | `170c4729cd4c`  |
| 2583   | Layout 1 | `170c4729cd4c`  |
| 2575   | Layout 1 | `170c4729cd4c`  |
| 2567   | Layout 1 | `170c4729cd4c`  |
| 2560   | Layout 1 | `170c4729cd4c`  |
| 2553   | Layout 1 | `170c4729cd4c`  |
| 2545   | Layout 1 | `170c4729cd4c`  |
| 2538   | Layout 1 | `170c4729cd4c`  |
| 2529   | Layout 1 | `170c4729cd4c`  |
| 2519   | Layout 1 | `170c4729cd4c`  |
| 2513   | Layout 1 | `170c4729cd4c`  |
| 2510   | Layout 1 | `170c4729cd4c`  |
| 2507   | Layout 1 | `170c4729cd4c`  |
| 2503   | Layout 1 | `170c4729cd4c`  |
| 2498   | Layout 1 | `170c4729cd4c`  |
| 2492   | Layout 1 | `170c4729cd4c`  |
| 2487   | Layout 1 | `170c4729cd4c`  |
| 2480   | Layout 1 | `170c4729cd4c`  |
| 2474   | Layout 1 | `170c4729cd4c`  |
| 2468   | Layout 1 | `170c4729cd4c`  |
| 2460   | Layout 1 | `170c4729cd4c`  |
| 2453   | Layout 1 | `170c4729cd4c`  |
| 2444   | Layout 1 | `170c4729cd4c`  |
| 2438   | Layout 1 | `170c4729cd4c`  |
| 2434   | Layout 1 | `170c4729cd4c`  |
| 2429   | Layout 1 | `170c4729cd4c`  |
| 2421   | Layout 1 | `170c4729cd4c`  |
| 2414   | Layout 1 | `170c4729cd4c`  |
| 2407   | Layout 1 | `170c4729cd4c`  |
| 2401   | Layout 1 | `170c4729cd4c`  |
| 2397   | Layout 1 | `170c4729cd4c`  |
| 2393   | Layout 1 | `170c4729cd4c`  |
| 2384   | Layout 1 | `170c4729cd4c`  |
| 2378   | Layout 1 | `170c4729cd4c`  |
| 2372   | Layout 1 | `170c4729cd4c`  |
| 2358   | Layout 1 | `170c4729cd4c`  |
| 2352   | Layout 1 | `170c4729cd4c`  |
| 2347   | Layout 1 | `170c4729cd4c`  |
| 2343   | Layout 1 | `170c4729cd4c`  |
| 2335   | Layout 1 | `170c4729cd4c`  |
| 2327   | Layout 1 | `170c4729cd4c`  |
| 2324   | Layout 1 | `170c4729cd4c`  |
| 2319   | Layout 1 | `170c4729cd4c`  |
| 2313   | Layout 1 | `170c4729cd4c`  |
| 2308   | Layout 1 | `170c4729cd4c`  |
| 2302   | Layout 1 | `170c4729cd4c`  |
| 2295   | Layout 1 | `170c4729cd4c`  |
| 2290   | Layout 1 | `170c4729cd4c`  |
| 2284   | Layout 1 | `170c4729cd4c`  |
| 2276   | Layout 1 | `170c4729cd4c`  |
| 2269   | Layout 1 | `170c4729cd4c`  |
| 2259   | Layout 1 | `170c4729cd4c`  |
| 2250   | Layout 1 | `170c4729cd4c`  |
| 2243   | Layout 1 | `170c4729cd4c`  |
| 2235   | Layout 1 | `170c4729cd4c`  |
| 2229   | Layout 1 | `170c4729cd4c`  |
| 2224   | Layout 1 | `170c4729cd4c`  |
| 2218   | Layout 1 | `170c4729cd4c`  |
| 2215   | Layout 1 | `170c4729cd4c`  |
| 2207   | Layout 1 | `170c4729cd4c`  |
| 2203   | Layout 1 | `170c4729cd4c`  |
| 2196   | Layout 1 | `170c4729cd4c`  |
| 2192   | Layout 1 | `170c4729cd4c`  |
| 2189   | Layout 1 | `170c4729cd4c`  |
| 2183   | Layout 1 | `170c4729cd4c`  |
| 2179   | Layout 1 | `170c4729cd4c`  |
| 2171   | Layout 1 | `170c4729cd4c`  |
| 2163   | Layout 1 | `170c4729cd4c`  |
| 2156   | Layout 1 | `170c4729cd4c`  |
| 2151   | Layout 1 | `170c4729cd4c`  |
| 2147   | Layout 1 | `170c4729cd4c`  |
| 2142   | Layout 1 | `170c4729cd4c`  |
| 2138   | Layout 1 | `170c4729cd4c`  |
| 2134   | No file  | `170c4729cd4c`  |
| 2130   | No file  | `170c4729cd4c`  |
| 2122   | No file  | `170c4729cd4c`  |
| 2107   | No file  | `170c4729cd4c`  |
| 2098   | No file  | `170c4729cd4c`  |
| 2089   | No file  | `170c4729cd4c`  |
| 2081   | No file  | `170c4729cd4c`  |
| 2073   | No file  | `170c4729cd4c`  |
| 2067   | No file  | `170c4729cd4c`  |
| 2063   | No file  | `170c4729cd4c`  |
| 2059   | No file  | `170c4729cd4c`  |
| 2052   | No file  | `170c4729cd4c`  |
| 2044   | No file  | `170c4729cd4c`  |
| 2039   | No file  | `170c4729cd4c`  |
| 2032   | No file  | `170c4729cd4c`  |
| 2025   | No file  | `170c4729cd4c`  |
| 2011   | No file  | `170c4729cd4c`  |
| 2005   | No file  | `170c4729cd4c`  |
| 2000   | No file  | `170c4729cd4c`  |
| 1996   | No file  | `170c4729cd4c`  |
| 1991   | No file  | `170c4729cd4c`  |
| 1985   | No file  | `170c4729cd4c`  |
| 1980   | No file  | `170c4729cd4c`  |
| 1969   | No file  | `170c4729cd4c`  |
| 1964   | No file  | `170c4729cd4c`  |
| 1958   | No file  | `170c4729cd4c`  |
| 1950   | No file  | `170c4729cd4c`  |
| 1945   | No file  | `170c4729cd4c`  |
| 1937   | No file  | `170c4729cd4c`  |
| 1933   | No file  | `170c4729cd4c`  |
| 1927   | No file  | `170c4729cd4c`  |
| 1921   | No file  | `170c4729cd4c`  |
| 1914   | No file  | `170c4729cd4c`  |
| 1908   | No file  | `170c4729cd4c`  |
| 1897   | No file  | `170c4729cd4c`  |
| 1892   | No file  | `170c4729cd4c`  |
| 1886   | No file  | `170c4729cd4c`  |
| 1881   | No file  | `170c4729cd4c`  |
| 1871   | No file  | `170c4729cd4c`  |
| 1866   | No file  | `170c4729cd4c`  |
| 1862   | No file  | `170c4729cd4c`  |
| 1854   | No file  | `170c4729cd4c`  |
| 1846   | No file  | `170c4729cd4c`  |
| 1838   | No file  | `170c4729cd4c`  |
| 1832   | No file  | `170c4729cd4c`  |
| 1826   | No file  | `170c4729cd4c`  |
| 1822   | No file  | `170c4729cd4c`  |
| 1818   | No file  | `170c4729cd4c`  |
| 1804   | No file  | `170c4729cd4c`  |
| 1794   | No file  | `170c4729cd4c`  |
| 1790   | No file  | `170c4729cd4c`  |
| 1784   | No file  | `170c4729cd4c`  |
| 1774   | No file  | `170c4729cd4c`  |
| 1771   | No file  | `170c4729cd4c`  |
| 1762   | No file  | `170c4729cd4c`  |
| 1759   | No file  | `170c4729cd4c`  |
| 1754   | No file  | `170c4729cd4c`  |
| 1749   | No file  | `170c4729cd4c`  |
| 1743   | No file  | `170c4729cd4c`  |
| 1737   | No file  | `170c4729cd4c`  |
| 1731   | No file  | `170c4729cd4c`  |
| 1725   | No file  | `170c4729cd4c`  |
| 1717   | No file  | `170c4729cd4c`  |
| 1710   | No file  | `170c4729cd4c`  |
| 1704   | No file  | `170c4729cd4c`  |
| 1698   | No file  | `170c4729cd4c`  |
| 1690   | No file  | `170c4729cd4c`  |
| 1685   | No file  | `170c4729cd4c`  |
| 1680   | No file  | `170c4729cd4c`  |
| 1674   | No file  | `170c4729cd4c`  |
| 1668   | No file  | `170c4729cd4c`  |
| 1659   | No file  | `170c4729cd4c`  |
| 1649   | No file  | `170c4729cd4c`  |
| 1642   | No file  | `170c4729cd4c`  |
| 1636   | No file  | `170c4729cd4c`  |
| 1628   | No file  | `170c4729cd4c`  |
| 1622   | No file  | `170c4729cd4c`  |
| 1614   | No file  | `170c4729cd4c`  |
| 1608   | No file  | `170c4729cd4c`  |
| 1602   | No file  | `170c4729cd4c`  |
| 1598   | No file  | `170c4729cd4c`  |
| 1594   | No file  | `170c4729cd4c`  |
| 1590   | No file  | `170c4729cd4c`  |
| 1587   | No file  | `170c4729cd4c`  |
| 1584   | No file  | `170c4729cd4c`  |
| 1579   | No file  | `170c4729cd4c`  |
| 1572   | No file  | `170c4729cd4c`  |
| 1565   | No file  | `170c4729cd4c`  |
| 1559   | No file  | `170c4729cd4c`  |
| 1554   | No file  | `170c4729cd4c`  |
| 1547   | No file  | `170c4729cd4c`  |
| 1537   | No file  | `170c4729cd4c`  |
| 1529   | No file  | `170c4729cd4c`  |
| 1524   | No file  | `170c4729cd4c`  |
| 1519   | No file  | `170c4729cd4c`  |
| 1509   | No file  | `170c4729cd4c`  |
| 1506   | No file  | `170c4729cd4c`  |
| 1504   | No file  | `170c4729cd4c`  |
| 1500   | No file  | `170c4729cd4c`  |
| 1493   | No file  | `170c4729cd4c`  |
| 1489   | No file  | `170c4729cd4c`  |
| 1485   | No file  | `170c4729cd4c`  |
| 1481   | No file  | `170c4729cd4c`  |
| 1474   | No file  | `170c4729cd4c`  |
| 1466   | No file  | `170c4729cd4c`  |
| 1462   | No file  | `170c4729cd4c`  |
| 1459   | No file  | `170c4729cd4c`  |
| 1453   | No file  | `170c4729cd4c`  |
| 1450   | No file  | `170c4729cd4c`  |
| 1445   | No file  | `170c4729cd4c`  |
| 1439   | No file  | `170c4729cd4c`  |
| 1433   | No file  | `170c4729cd4c`  |
| 1430   | No file  | `170c4729cd4c`  |
| 1426   | No file  | `170c4729cd4c`  |
| 1421   | No file  | `170c4729cd4c`  |
| 1417   | No file  | `170c4729cd4c`  |
| 1416   | No file  | `170c4729cd4c`  |
| 1409   | No file  | `170c4729cd4c`  |
| 1405   | No file  | `170c4729cd4c`  |
| 1401   | No file  | `170c4729cd4c`  |
| 1396   | No file  | `170c4729cd4c`  |
| 1391   | No file  | `170c4729cd4c`  |
| 1390   | No file  | `170c4729cd4c`  |
| 1386   | No file  | `170c4729cd4c`  |
| 1381   | No file  | `170c4729cd4c`  |
| 1379   | No file  | `170c4729cd4c`  |
| 1372   | No file  | `170c4729cd4c`  |
| 1366   | No file  | `170c4729cd4c`  |
| 1364   | No file  | `170c4729cd4c`  |
| 1363   | No file  | `170c4729cd4c`  |
| 1360   | No file  | `170c4729cd4c`  |
| 1358   | No file  | `170c4729cd4c`  |
| 1355   | No file  | `170c4729cd4c`  |
| 1351   | No file  | `170c4729cd4c`  |
| 1348   | No file  | `170c4729cd4c`  |
| 1346   | No file  | `170c4729cd4c`  |
| 1341   | No file  | `170c4729cd4c`  |
| 1340   | No file  | `170c4729cd4c`  |
| 1338   | No file  | `170c4729cd4c`  |
| 1335   | No file  | `170c4729cd4c`  |
| 1333   | No file  | `170c4729cd4c`  |
| 1329   | No file  | `170c4729cd4c`  |
| 1327   | No file  | `170c4729cd4c`  |
| 1324   | No file  | `170c4729cd4c`  |
| 1321   | No file  | `170c4729cd4c`  |
| 1319   | No file  | `170c4729cd4c`  |
| 1318   | No file  | `170c4729cd4c`  |
| 1316   | No file  | `170c4729cd4c`  |
| 1313   | No file  | `170c4729cd4c`  |
| 1311   | No file  | `170c4729cd4c`  |
| 1309   | No file  | `170c4729cd4c`  |
| 1304   | No file  | `170c4729cd4c`  |
| 1292   | No file  | `170c4729cd4c`  |
| 1286   | No file  | `170c4729cd4c`  |
| 1280   | No file  | `170c4729cd4c`  |
| 1276   | No file  | `170c4729cd4c`  |
| 1267   | No file  | `170c4729cd4c`  |
| 1261   | No file  | `170c4729cd4c`  |
| 1256   | No file  | `170c4729cd4c`  |
| 1250   | No file  | `170c4729cd4c`  |
| 1246   | No file  | `170c4729cd4c`  |
| 1239   | No file  | `170c4729cd4c`  |
| 1230   | No file  | `170c4729cd4c`  |
| 1226   | No file  | `170c4729cd4c`  |
| 1220   | No file  | `170c4729cd4c`  |
| 1217   | No file  | `170c4729cd4c`  |
| 1211   | No file  | `170c4729cd4c`  |
| 1210   | No file  | `170c4729cd4c`  |
| 1208   | No file  | `170c4729cd4c`  |
| 1203   | No file  | `170c4729cd4c`  |
| 1197   | No file  | `170c4729cd4c`  |
| 1194   | No file  | `170c4729cd4c`  |
| 1192   | No file  | `170c4729cd4c`  |
| 1187   | No file  | `170c4729cd4c`  |
| 1183   | No file  | `170c4729cd4c`  |
| 1177   | No file  | `170c4729cd4c`  |
| 1173   | No file  | `170c4729cd4c`  |
| 1167   | No file  | `170c4729cd4c`  |
| 1164   | No file  | `170c4729cd4c`  |
| 1156   | No file  | `170c4729cd4c`  |
| 1149   | No file  | `170c4729cd4c`  |
| 1144   | No file  | `170c4729cd4c`  |
| 1137   | No file  | `170c4729cd4c`  |
| 1132   | No file  | `170c4729cd4c`  |
| 1127   | No file  | `170c4729cd4c`  |
| 1122   | No file  | `170c4729cd4c`  |
| 1118   | No file  | `170c4729cd4c`  |
| 1114   | No file  | `170c4729cd4c`  |
| 1109   | No file  | `170c4729cd4c`  |
| 1102   | No file  | `170c4729cd4c`  |
| 1096   | No file  | `170c4729cd4c`  |
| 1088   | No file  | `170c4729cd4c`  |
| 1081   | No file  | `170c4729cd4c`  |
| 1076   | No file  | `170c4729cd4c`  |
| 1069   | No file  | `170c4729cd4c`  |
| 1064   | No file  | `170c4729cd4c`  |
| 1058   | No file  | `170c4729cd4c`  |
| 1051   | No file  | `170c4729cd4c`  |
| 1044   | No file  | `170c4729cd4c`  |
| 1036   | No file  | `170c4729cd4c`  |
| 1026   | No file  | `170c4729cd4c`  |
| 1016   | No file  | `170c4729cd4c`  |
| 1009   | No file  | `170c4729cd4c`  |
| 1005   | No file  | `170c4729cd4c`  |
| 1000   | No file  | `170c4729cd4c`  |
| 998    | No file  | `170c4729cd4c`  |
| 990    | No file  | `170c4729cd4c`  |
| 979    | No file  | `170c4729cd4c`  |
| 972    | No file  | `170c4729cd4c`  |
| 963    | No file  | `170c4729cd4c`  |
| 955    | No file  | `170c4729cd4c`  |
| 946    | No file  | `170c4729cd4c`  |
| 938    | No file  | `170c4729cd4c`  |
| 927    | No file  | `170c4729cd4c`  |
| 911    | No file  | `170c4729cd4c`  |
| 904    | No file  | `170c4729cd4c`  |
| 899    | No file  | `170c4729cd4c`  |
| 894    | No file  | `170c4729cd4c`  |
| 885    | No file  | `170c4729cd4c`  |
| 879    | No file  | `170c4729cd4c`  |
| 872    | No file  | `170c4729cd4c`  |
| 864    | No file  | `170c4729cd4c`  |
| 855    | No file  | `170c4729cd4c`  |
| 853    | No file  | `170c4729cd4c`  |
| 845    | No file  | `170c4729cd4c`  |
| 837    | No file  | `170c4729cd4c`  |
| 829    | No file  | `170c4729cd4c`  |
| 822    | No file  | `170c4729cd4c`  |
| 814    | No file  | `170c4729cd4c`  |
| 805    | No file  | `170c4729cd4c`  |
| 794    | No file  | `170c4729cd4c`  |
| 787    | No file  | `170c4729cd4c`  |
| 780    | No file  | `170c4729cd4c`  |
| 771    | No file  | `170c4729cd4c`  |
| 760    | No file  | `170c4729cd4c`  |
| 748    | No file  | `170c4729cd4c`  |
| 741    | No file  | `170c4729cd4c`  |
| 736    | No file  | `170c4729cd4c`  |
| 731    | No file  | `170c4729cd4c`  |
| 723    | No file  | `170c4729cd4c`  |
| 711    | No file  | `170c4729cd4c`  |
| 707    | No file  | `170c4729cd4c`  |
| 697    | No file  | `170c4729cd4c`  |
| 689    | No file  | `170c4729cd4c`  |
| 683    | No file  | `170c4729cd4c`  |
| 678    | No file  | `170c4729cd4c`  |
| 670    | No file  | `170c4729cd4c`  |
| 661    | No file  | `170c4729cd4c`  |
| 656    | No file  | `170c4729cd4c`  |
| 652    | No file  | `170c4729cd4c`  |
| 643    | No file  | `170c4729cd4c`  |
| 637    | No file  | `170c4729cd4c`  |
| 630    | No file  | `170c4729cd4c`  |
| 627    | No file  | `170c4729cd4c`  |
| 621    | No file  | `170c4729cd4c`  |
| 617    | No file  | `170c4729cd4c`  |
| 615    | No file  | `170c4729cd4c`  |
| 606    | No file  | `170c4729cd4c`  |
| 599    | No file  | `170c4729cd4c`  |
| 592    | No file  | `170c4729cd4c`  |
| 586    | No file  | `170c4729cd4c`  |
| 577    | No file  | `170c4729cd4c`  |
| 569    | No file  | `170c4729cd4c`  |
| 561    | No file  | `170c4729cd4c`  |
| 554    | No file  | `170c4729cd4c`  |
| 542    | No file  | `170c4729cd4c`  |
| 532    | No file  | `170c4729cd4c`  |
| 531    | No file  | `170c4729cd4c`  |
| 526    | No file  | `170c4729cd4c`  |
| 521    | No file  | `170c4729cd4c`  |
| 517    | No file  | `170c4729cd4c`  |
| 510    | No file  | `170c4729cd4c`  |
| 508    | No file  | `170c4729cd4c`  |
| 504    | No file  | `170c4729cd4c`  |
| 497    | No file  | `170c4729cd4c`  |
| 491    | No file  | `170c4729cd4c`  |
| 485    | No file  | `170c4729cd4c`  |
| 478    | No file  | `170c4729cd4c`  |
| 472    | No file  | `170c4729cd4c`  |
| 466    | No file  | `170c4729cd4c`  |
| 457    | No file  | `170c4729cd4c`  |
| 452    | No file  | `170c4729cd4c`  |
| 449    | No file  | `170c4729cd4c`  |
| 435    | No file  | `170c4729cd4c`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                  |
| --------------------- | -------- | ----------------------------------------------------- |
| `languagedata_en.loc` | Optional | Title names (LOC type 1), character names (LOC type 6) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type         | Field         | Notes                                                             |
| ------------------- | ------------ | ------------- | ----------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic         | ASCII `PABR`                                                      |
| `+0x04`             | u16          | unknown_04    | `1` on every client checked; see Open Questions                   |
| `+0x06`             | u32          | title_id      | `title.dbss` title; the handler shows its LOC type 1 name          |
| `+0x0A`             | u32          | character_key | Servant character key; the handler shows its LOC type 6 name      |
| `+0x0E`             | String Table | string_table  | See String Table                                                  |
| `string_table+0x00` | u32          | table_start   | Offset of the string table; `0x0E` on client 3561        |
| `string_table+0x04` | u32          | zero          | Always `0`                                                        |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### File Layout

| Offset              | Type         | Field         | Notes                                                             |
| ------------------- | ------------ | ------------- | ----------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic | |
| `+0x04`             | u16          | unknown_04 | |
| `+0x06`             | u32          | title_id | |
| `+0x0A`             | u16          | character_key | |
| `+0x0C`             | String Table | string_table | |
| `string_table+0x00` | u32          | table_start | |
| `string_table+0x04` | u32          | zero | |

## Field Names

The file is newer than client 1784: no sheet of the version 1784 server
datasheets and no string of the decompiled version 1784 server code has
`CheckTitle` in the name. The two names come from the values, which agree with
each other: `2705` is a `title.dbss` title whose LOC type 1 requirement text
reads "Exchange Epheria Galleon Ship License", and `31020` is the LOC type 6
name Epheria Galleon.

## Notes

- Raw bytes on clients 2519 to 3474:
  `50 41 42 52 01 00 91 0A 00 00 2C 79 00 00 00 00 0C 00 00 00 00 00 00 00`
  (24 bytes). The file is not in the archives of clients 794 to 2107.
- No client Lua file on client 3474 has `ServantCheckTitle` or
  `CheckTitle` in a function name.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/tables.py`. The
  parser reads one entry and raises when the file holds more bytes.

## Open Questions

### The Leading u16

`unknown_04` is `1`. It reads as a count of (title, servant) entries,
with one entry on every client checked, or as a value of its own such as
a servant type (the Epheria Galleon is a ship). A file with two entries
would settle it.
