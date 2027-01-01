# `rosewarteamnostaticstatus.bss` Format

## Purpose

The Rose War team of each team character: one row per character key with
its team number. On client 3474 the file has 31 rows: 15 on team `0`
(the Lemoria units, Sylineo, Sylane, Sylana and Syluna, Light of
Kamasylvia, Narchillan's Blessing and four siege objects) and 16 on team
`1` (the Ahib units, Deleneo, Delane, Delana and Delura, Darkness of
O'dyllita, Sephir's Blessing and four siege objects).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `rosewarteamnostaticstatus.bss` | 268   | 31 Row  | 8         |
| 1      | 2545 to 3537   | `rosewarteamnostaticstatus.bss` | 206   | 31 Row  | 6         |

| Layout | File                            | Known          | Unknown    |
| ------ | ------------------------------- | -------------- | ---------- |
| 2      | `rosewarteamnostaticstatus.bss` | 268 B (100.0%) | 0 B (0.0%) |
| 1      | `rosewarteamnostaticstatus.bss` | 206 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `bd25af0a1673`  |
| 3561   | Layout 2 | `bd25af0a1673`  |
| 3537   | Layout 1 | `bd25af0a1673`  |
| 3483   | Layout 1 | `bd25af0a1673`  |
| 3482   | Layout 1 | `bd25af0a1673`  |
| 3474   | Layout 1 | `bd25af0a1673`  |
| 3473   | Layout 1 | `bd25af0a1673`  |
| 3464   | Layout 1 | `bd25af0a1673`  |
| 3458   | Layout 1 | `bd25af0a1673`  |
| 3454   | Layout 1 | `bd25af0a1673`  |
| 3444   | Layout 1 | `bd25af0a1673`  |
| 3435   | Layout 1 | `bd25af0a1673`  |
| 3426   | Layout 1 | `bd25af0a1673`  |
| 3418   | Layout 1 | `bd25af0a1673`  |
| 3412   | Layout 1 | `bd25af0a1673`  |
| 3402   | Layout 1 | `bd25af0a1673`  |
| 3396   | Layout 1 | `bd25af0a1673`  |
| 3387   | Layout 1 | `bd25af0a1673`  |
| 3381   | Layout 1 | `bd25af0a1673`  |
| 3373   | Layout 1 | `bd25af0a1673`  |
| 3364   | Layout 1 | `bd25af0a1673`  |
| 3356   | Layout 1 | `bd25af0a1673`  |
| 3349   | Layout 1 | `bd25af0a1673`  |
| 3342   | Layout 1 | `bd25af0a1673`  |
| 3335   | Layout 1 | `bd25af0a1673`  |
| 3326   | Layout 1 | `bd25af0a1673`  |
| 3321   | Layout 1 | `bd25af0a1673`  |
| 3314   | Layout 1 | `bd25af0a1673`  |
| 3303   | Layout 1 | `bd25af0a1673`  |
| 3302   | Layout 1 | `bd25af0a1673`  |
| 3293   | Layout 1 | `bd25af0a1673`  |
| 3283   | Layout 1 | `bd25af0a1673`  |
| 3275   | Layout 1 | `bd25af0a1673`  |
| 3267   | Layout 1 | `bd25af0a1673`  |
| 3258   | Layout 1 | `bd25af0a1673`  |
| 3251   | Layout 1 | `bd25af0a1673`  |
| 3242   | Layout 1 | `bd25af0a1673`  |
| 3235   | Layout 1 | `bd25af0a1673`  |
| 3229   | Layout 1 | `bd25af0a1673`  |
| 3212   | Layout 1 | `bd25af0a1673`  |
| 3203   | Layout 1 | `bd25af0a1673`  |
| 3193   | Layout 1 | `bd25af0a1673`  |
| 3186   | Layout 1 | `bd25af0a1673`  |
| 3177   | Layout 1 | `bd25af0a1673`  |
| 3169   | Layout 1 | `bd25af0a1673`  |
| 3158   | Layout 1 | `bd25af0a1673`  |
| 3151   | Layout 1 | `bd25af0a1673`  |
| 3144   | Layout 1 | `bd25af0a1673`  |
| 3133   | Layout 1 | `bd25af0a1673`  |
| 3125   | Layout 1 | `bd25af0a1673`  |
| 3118   | Layout 1 | `bd25af0a1673`  |
| 3111   | Layout 1 | `bd25af0a1673`  |
| 3103   | Layout 1 | `bd25af0a1673`  |
| 3095   | Layout 1 | `bd25af0a1673`  |
| 3086   | Layout 1 | `bd25af0a1673`  |
| 3072   | Layout 1 | `bd25af0a1673`  |
| 3062   | Layout 1 | `bd25af0a1673`  |
| 3052   | Layout 1 | `bd25af0a1673`  |
| 3045   | Layout 1 | `bd25af0a1673`  |
| 3037   | Layout 1 | `bd25af0a1673`  |
| 3030   | Layout 1 | `bd25af0a1673`  |
| 3021   | Layout 1 | `bd25af0a1673`  |
| 3012   | Layout 1 | `bd25af0a1673`  |
| 3002   | Layout 1 | `bd25af0a1673`  |
| 2995   | Layout 1 | `bd25af0a1673`  |
| 2987   | Layout 1 | `bd25af0a1673`  |
| 2978   | Layout 1 | `bd25af0a1673`  |
| 2970   | Layout 1 | `bd25af0a1673`  |
| 2959   | Layout 1 | `bd25af0a1673`  |
| 2951   | Layout 1 | `bd25af0a1673`  |
| 2942   | Layout 1 | `bd25af0a1673`  |
| 2935   | Layout 1 | `bd25af0a1673`  |
| 2932   | Layout 1 | `bd25af0a1673`  |
| 2923   | Layout 1 | `bd25af0a1673`  |
| 2919   | Layout 1 | `bd25af0a1673`  |
| 2907   | Layout 1 | `bd25af0a1673`  |
| 2900   | Layout 1 | `bd25af0a1673`  |
| 2891   | Layout 1 | `bd25af0a1673`  |
| 2882   | Layout 1 | `bd25af0a1673`  |
| 2872   | Layout 1 | `bd25af0a1673`  |
| 2863   | Layout 1 | `bd25af0a1673`  |
| 2855   | Layout 1 | `bd25af0a1673`  |
| 2849   | Layout 1 | `bd25af0a1673`  |
| 2844   | Layout 1 | `bd25af0a1673`  |
| 2834   | Layout 1 | `bd25af0a1673`  |
| 2825   | Layout 1 | `bd25af0a1673`  |
| 2819   | Layout 1 | `bd25af0a1673`  |
| 2811   | Layout 1 | `bd25af0a1673`  |
| 2803   | Layout 1 | `bd25af0a1673`  |
| 2794   | Layout 1 | `bd25af0a1673`  |
| 2783   | Layout 1 | `bd25af0a1673`  |
| 2774   | Layout 1 | `bd25af0a1673`  |
| 2765   | Layout 1 | `bd25af0a1673`  |
| 2756   | Layout 1 | `bd25af0a1673`  |
| 2750   | Layout 1 | `bd25af0a1673`  |
| 2743   | Layout 1 | `bd25af0a1673`  |
| 2736   | Layout 1 | `bd25af0a1673`  |
| 2726   | Layout 1 | `bd25af0a1673`  |
| 2717   | Layout 1 | `bd25af0a1673`  |
| 2709   | Layout 1 | `bd25af0a1673`  |
| 2703   | Layout 1 | `bd25af0a1673`  |
| 2695   | Layout 1 | `bd25af0a1673`  |
| 2684   | Layout 1 | `bd25af0a1673`  |
| 2672   | Layout 1 | `bd25af0a1673`  |
| 2665   | Layout 1 | `bd25af0a1673`  |
| 2657   | Layout 1 | `bd25af0a1673`  |
| 2649   | Layout 1 | `bd25af0a1673`  |
| 2644   | Layout 1 | `bd25af0a1673`  |
| 2637   | Layout 1 | `bd25af0a1673`  |
| 2629   | Layout 1 | `bd25af0a1673`  |
| 2619   | Layout 1 | `bd25af0a1673`  |
| 2612   | Layout 1 | `bd25af0a1673`  |
| 2606   | Layout 1 | `bd25af0a1673`  |
| 2602   | Layout 1 | `bd25af0a1673`  |
| 2601   | Layout 1 | `bd25af0a1673`  |
| 2592   | Layout 1 | `bd25af0a1673`  |
| 2583   | Layout 1 | `bd25af0a1673`  |
| 2575   | Layout 1 | `bd25af0a1673`  |
| 2567   | Layout 1 | `bd25af0a1673`  |
| 2560   | Layout 1 | `bd25af0a1673`  |
| 2553   | Layout 1 | `bd25af0a1673`  |
| 2545   | Layout 1 | `bd25af0a1673`  |
| 2538   | No file  | `bd25af0a1673`  |
| 2529   | No file  | `bd25af0a1673`  |
| 2519   | No file  | `bd25af0a1673`  |
| 2513   | No file  | `bd25af0a1673`  |
| 2510   | No file  | `bd25af0a1673`  |
| 2507   | No file  | `bd25af0a1673`  |
| 2503   | No file  | `bd25af0a1673`  |
| 2498   | No file  | `bd25af0a1673`  |
| 2492   | No file  | `bd25af0a1673`  |
| 2487   | No file  | `bd25af0a1673`  |
| 2480   | No file  | `bd25af0a1673`  |
| 2474   | No file  | `bd25af0a1673`  |
| 2468   | No file  | `bd25af0a1673`  |
| 2460   | No file  | `bd25af0a1673`  |
| 2453   | No file  | `bd25af0a1673`  |
| 2444   | No file  | `bd25af0a1673`  |
| 2438   | No file  | `bd25af0a1673`  |
| 2434   | No file  | `bd25af0a1673`  |
| 2429   | No file  | `bd25af0a1673`  |
| 2421   | No file  | `bd25af0a1673`  |
| 2414   | No file  | `bd25af0a1673`  |
| 2407   | No file  | `bd25af0a1673`  |
| 2401   | No file  | `bd25af0a1673`  |
| 2397   | No file  | `bd25af0a1673`  |
| 2393   | No file  | `bd25af0a1673`  |
| 2384   | No file  | `bd25af0a1673`  |
| 2378   | No file  | `bd25af0a1673`  |
| 2372   | No file  | `bd25af0a1673`  |
| 2358   | No file  | `bd25af0a1673`  |
| 2352   | No file  | `bd25af0a1673`  |
| 2347   | No file  | `bd25af0a1673`  |
| 2343   | No file  | `bd25af0a1673`  |
| 2335   | No file  | `bd25af0a1673`  |
| 2327   | No file  | `bd25af0a1673`  |
| 2324   | No file  | `bd25af0a1673`  |
| 2319   | No file  | `bd25af0a1673`  |
| 2313   | No file  | `bd25af0a1673`  |
| 2308   | No file  | `bd25af0a1673`  |
| 2302   | No file  | `bd25af0a1673`  |
| 2295   | No file  | `bd25af0a1673`  |
| 2290   | No file  | `bd25af0a1673`  |
| 2284   | No file  | `bd25af0a1673`  |
| 2276   | No file  | `bd25af0a1673`  |
| 2269   | No file  | `bd25af0a1673`  |
| 2259   | No file  | `bd25af0a1673`  |
| 2250   | No file  | `bd25af0a1673`  |
| 2243   | No file  | `bd25af0a1673`  |
| 2235   | No file  | `bd25af0a1673`  |
| 2229   | No file  | `bd25af0a1673`  |
| 2224   | No file  | `bd25af0a1673`  |
| 2218   | No file  | `bd25af0a1673`  |
| 2215   | No file  | `bd25af0a1673`  |
| 2207   | No file  | `bd25af0a1673`  |
| 2203   | No file  | `bd25af0a1673`  |
| 2196   | No file  | `bd25af0a1673`  |
| 2192   | No file  | `bd25af0a1673`  |
| 2189   | No file  | `bd25af0a1673`  |
| 2183   | No file  | `bd25af0a1673`  |
| 2179   | No file  | `bd25af0a1673`  |
| 2171   | No file  | `bd25af0a1673`  |
| 2163   | No file  | `bd25af0a1673`  |
| 2156   | No file  | `bd25af0a1673`  |
| 2151   | No file  | `bd25af0a1673`  |
| 2147   | No file  | `bd25af0a1673`  |
| 2142   | No file  | `bd25af0a1673`  |
| 2138   | No file  | `bd25af0a1673`  |
| 2134   | No file  | `bd25af0a1673`  |
| 2130   | No file  | `bd25af0a1673`  |
| 2122   | No file  | `bd25af0a1673`  |
| 2107   | No file  | `bd25af0a1673`  |
| 2098   | No file  | `bd25af0a1673`  |
| 2089   | No file  | `bd25af0a1673`  |
| 2081   | No file  | `bd25af0a1673`  |
| 2073   | No file  | `bd25af0a1673`  |
| 2067   | No file  | `bd25af0a1673`  |
| 2063   | No file  | `bd25af0a1673`  |
| 2059   | No file  | `bd25af0a1673`  |
| 2052   | No file  | `bd25af0a1673`  |
| 2044   | No file  | `bd25af0a1673`  |
| 2039   | No file  | `bd25af0a1673`  |
| 2032   | No file  | `bd25af0a1673`  |
| 2025   | No file  | `bd25af0a1673`  |
| 2011   | No file  | `bd25af0a1673`  |
| 2005   | No file  | `bd25af0a1673`  |
| 2000   | No file  | `bd25af0a1673`  |
| 1996   | No file  | `bd25af0a1673`  |
| 1991   | No file  | `bd25af0a1673`  |
| 1985   | No file  | `bd25af0a1673`  |
| 1980   | No file  | `bd25af0a1673`  |
| 1969   | No file  | `bd25af0a1673`  |
| 1964   | No file  | `bd25af0a1673`  |
| 1958   | No file  | `bd25af0a1673`  |
| 1950   | No file  | `bd25af0a1673`  |
| 1945   | No file  | `bd25af0a1673`  |
| 1937   | No file  | `bd25af0a1673`  |
| 1933   | No file  | `bd25af0a1673`  |
| 1927   | No file  | `bd25af0a1673`  |
| 1921   | No file  | `bd25af0a1673`  |
| 1914   | No file  | `bd25af0a1673`  |
| 1908   | No file  | `bd25af0a1673`  |
| 1897   | No file  | `bd25af0a1673`  |
| 1892   | No file  | `bd25af0a1673`  |
| 1886   | No file  | `bd25af0a1673`  |
| 1881   | No file  | `bd25af0a1673`  |
| 1871   | No file  | `bd25af0a1673`  |
| 1866   | No file  | `bd25af0a1673`  |
| 1862   | No file  | `bd25af0a1673`  |
| 1854   | No file  | `bd25af0a1673`  |
| 1846   | No file  | `bd25af0a1673`  |
| 1838   | No file  | `bd25af0a1673`  |
| 1832   | No file  | `bd25af0a1673`  |
| 1826   | No file  | `bd25af0a1673`  |
| 1822   | No file  | `bd25af0a1673`  |
| 1818   | No file  | `bd25af0a1673`  |
| 1804   | No file  | `bd25af0a1673`  |
| 1794   | No file  | `bd25af0a1673`  |
| 1790   | No file  | `bd25af0a1673`  |
| 1784   | No file  | `bd25af0a1673`  |
| 1774   | No file  | `bd25af0a1673`  |
| 1771   | No file  | `bd25af0a1673`  |
| 1762   | No file  | `bd25af0a1673`  |
| 1759   | No file  | `bd25af0a1673`  |
| 1754   | No file  | `bd25af0a1673`  |
| 1749   | No file  | `bd25af0a1673`  |
| 1743   | No file  | `bd25af0a1673`  |
| 1737   | No file  | `bd25af0a1673`  |
| 1731   | No file  | `bd25af0a1673`  |
| 1725   | No file  | `bd25af0a1673`  |
| 1717   | No file  | `bd25af0a1673`  |
| 1710   | No file  | `bd25af0a1673`  |
| 1704   | No file  | `bd25af0a1673`  |
| 1698   | No file  | `bd25af0a1673`  |
| 1690   | No file  | `bd25af0a1673`  |
| 1685   | No file  | `bd25af0a1673`  |
| 1680   | No file  | `bd25af0a1673`  |
| 1674   | No file  | `bd25af0a1673`  |
| 1668   | No file  | `bd25af0a1673`  |
| 1659   | No file  | `bd25af0a1673`  |
| 1649   | No file  | `bd25af0a1673`  |
| 1642   | No file  | `bd25af0a1673`  |
| 1636   | No file  | `bd25af0a1673`  |
| 1628   | No file  | `bd25af0a1673`  |
| 1622   | No file  | `bd25af0a1673`  |
| 1614   | No file  | `bd25af0a1673`  |
| 1608   | No file  | `bd25af0a1673`  |
| 1602   | No file  | `bd25af0a1673`  |
| 1598   | No file  | `bd25af0a1673`  |
| 1594   | No file  | `bd25af0a1673`  |
| 1590   | No file  | `bd25af0a1673`  |
| 1587   | No file  | `bd25af0a1673`  |
| 1584   | No file  | `bd25af0a1673`  |
| 1579   | No file  | `bd25af0a1673`  |
| 1572   | No file  | `bd25af0a1673`  |
| 1565   | No file  | `bd25af0a1673`  |
| 1559   | No file  | `bd25af0a1673`  |
| 1554   | No file  | `bd25af0a1673`  |
| 1547   | No file  | `bd25af0a1673`  |
| 1537   | No file  | `bd25af0a1673`  |
| 1529   | No file  | `bd25af0a1673`  |
| 1524   | No file  | `bd25af0a1673`  |
| 1519   | No file  | `bd25af0a1673`  |
| 1509   | No file  | `bd25af0a1673`  |
| 1506   | No file  | `bd25af0a1673`  |
| 1504   | No file  | `bd25af0a1673`  |
| 1500   | No file  | `bd25af0a1673`  |
| 1493   | No file  | `bd25af0a1673`  |
| 1489   | No file  | `bd25af0a1673`  |
| 1485   | No file  | `bd25af0a1673`  |
| 1481   | No file  | `bd25af0a1673`  |
| 1474   | No file  | `bd25af0a1673`  |
| 1466   | No file  | `bd25af0a1673`  |
| 1462   | No file  | `bd25af0a1673`  |
| 1459   | No file  | `bd25af0a1673`  |
| 1453   | No file  | `bd25af0a1673`  |
| 1450   | No file  | `bd25af0a1673`  |
| 1445   | No file  | `bd25af0a1673`  |
| 1439   | No file  | `bd25af0a1673`  |
| 1433   | No file  | `bd25af0a1673`  |
| 1430   | No file  | `bd25af0a1673`  |
| 1426   | No file  | `bd25af0a1673`  |
| 1421   | No file  | `bd25af0a1673`  |
| 1417   | No file  | `bd25af0a1673`  |
| 1416   | No file  | `bd25af0a1673`  |
| 1409   | No file  | `bd25af0a1673`  |
| 1405   | No file  | `bd25af0a1673`  |
| 1401   | No file  | `bd25af0a1673`  |
| 1396   | No file  | `bd25af0a1673`  |
| 1391   | No file  | `bd25af0a1673`  |
| 1390   | No file  | `bd25af0a1673`  |
| 1386   | No file  | `bd25af0a1673`  |
| 1381   | No file  | `bd25af0a1673`  |
| 1379   | No file  | `bd25af0a1673`  |
| 1372   | No file  | `bd25af0a1673`  |
| 1366   | No file  | `bd25af0a1673`  |
| 1364   | No file  | `bd25af0a1673`  |
| 1363   | No file  | `bd25af0a1673`  |
| 1360   | No file  | `bd25af0a1673`  |
| 1358   | No file  | `bd25af0a1673`  |
| 1355   | No file  | `bd25af0a1673`  |
| 1351   | No file  | `bd25af0a1673`  |
| 1348   | No file  | `bd25af0a1673`  |
| 1346   | No file  | `bd25af0a1673`  |
| 1341   | No file  | `bd25af0a1673`  |
| 1340   | No file  | `bd25af0a1673`  |
| 1338   | No file  | `bd25af0a1673`  |
| 1335   | No file  | `bd25af0a1673`  |
| 1333   | No file  | `bd25af0a1673`  |
| 1329   | No file  | `bd25af0a1673`  |
| 1327   | No file  | `bd25af0a1673`  |
| 1324   | No file  | `bd25af0a1673`  |
| 1321   | No file  | `bd25af0a1673`  |
| 1319   | No file  | `bd25af0a1673`  |
| 1318   | No file  | `bd25af0a1673`  |
| 1316   | No file  | `bd25af0a1673`  |
| 1313   | No file  | `bd25af0a1673`  |
| 1311   | No file  | `bd25af0a1673`  |
| 1309   | No file  | `bd25af0a1673`  |
| 1304   | No file  | `bd25af0a1673`  |
| 1292   | No file  | `bd25af0a1673`  |
| 1286   | No file  | `bd25af0a1673`  |
| 1280   | No file  | `bd25af0a1673`  |
| 1276   | No file  | `bd25af0a1673`  |
| 1267   | No file  | `bd25af0a1673`  |
| 1261   | No file  | `bd25af0a1673`  |
| 1256   | No file  | `bd25af0a1673`  |
| 1250   | No file  | `bd25af0a1673`  |
| 1246   | No file  | `bd25af0a1673`  |
| 1239   | No file  | `bd25af0a1673`  |
| 1230   | No file  | `bd25af0a1673`  |
| 1226   | No file  | `bd25af0a1673`  |
| 1220   | No file  | `bd25af0a1673`  |
| 1217   | No file  | `bd25af0a1673`  |
| 1211   | No file  | `bd25af0a1673`  |
| 1210   | No file  | `bd25af0a1673`  |
| 1208   | No file  | `bd25af0a1673`  |
| 1203   | No file  | `bd25af0a1673`  |
| 1197   | No file  | `bd25af0a1673`  |
| 1194   | No file  | `bd25af0a1673`  |
| 1192   | No file  | `bd25af0a1673`  |
| 1187   | No file  | `bd25af0a1673`  |
| 1183   | No file  | `bd25af0a1673`  |
| 1177   | No file  | `bd25af0a1673`  |
| 1173   | No file  | `bd25af0a1673`  |
| 1167   | No file  | `bd25af0a1673`  |
| 1164   | No file  | `bd25af0a1673`  |
| 1156   | No file  | `bd25af0a1673`  |
| 1149   | No file  | `bd25af0a1673`  |
| 1144   | No file  | `bd25af0a1673`  |
| 1137   | No file  | `bd25af0a1673`  |
| 1132   | No file  | `bd25af0a1673`  |
| 1127   | No file  | `bd25af0a1673`  |
| 1122   | No file  | `bd25af0a1673`  |
| 1118   | No file  | `bd25af0a1673`  |
| 1114   | No file  | `bd25af0a1673`  |
| 1109   | No file  | `bd25af0a1673`  |
| 1102   | No file  | `bd25af0a1673`  |
| 1096   | No file  | `bd25af0a1673`  |
| 1088   | No file  | `bd25af0a1673`  |
| 1081   | No file  | `bd25af0a1673`  |
| 1076   | No file  | `bd25af0a1673`  |
| 1069   | No file  | `bd25af0a1673`  |
| 1064   | No file  | `bd25af0a1673`  |
| 1058   | No file  | `bd25af0a1673`  |
| 1051   | No file  | `bd25af0a1673`  |
| 1044   | No file  | `bd25af0a1673`  |
| 1036   | No file  | `bd25af0a1673`  |
| 1026   | No file  | `bd25af0a1673`  |
| 1016   | No file  | `bd25af0a1673`  |
| 1009   | No file  | `bd25af0a1673`  |
| 1005   | No file  | `bd25af0a1673`  |
| 1000   | No file  | `bd25af0a1673`  |
| 998    | No file  | `bd25af0a1673`  |
| 990    | No file  | `bd25af0a1673`  |
| 979    | No file  | `bd25af0a1673`  |
| 972    | No file  | `bd25af0a1673`  |
| 963    | No file  | `bd25af0a1673`  |
| 955    | No file  | `bd25af0a1673`  |
| 946    | No file  | `bd25af0a1673`  |
| 938    | No file  | `bd25af0a1673`  |
| 927    | No file  | `bd25af0a1673`  |
| 911    | No file  | `bd25af0a1673`  |
| 904    | No file  | `bd25af0a1673`  |
| 899    | No file  | `bd25af0a1673`  |
| 894    | No file  | `bd25af0a1673`  |
| 885    | No file  | `bd25af0a1673`  |
| 879    | No file  | `bd25af0a1673`  |
| 872    | No file  | `bd25af0a1673`  |
| 864    | No file  | `bd25af0a1673`  |
| 855    | No file  | `bd25af0a1673`  |
| 853    | No file  | `bd25af0a1673`  |
| 845    | No file  | `bd25af0a1673`  |
| 837    | No file  | `bd25af0a1673`  |
| 829    | No file  | `bd25af0a1673`  |
| 822    | No file  | `bd25af0a1673`  |
| 814    | No file  | `bd25af0a1673`  |
| 805    | No file  | `bd25af0a1673`  |
| 794    | No file  | `bd25af0a1673`  |
| 787    | No file  | `bd25af0a1673`  |
| 780    | No file  | `bd25af0a1673`  |
| 771    | No file  | `bd25af0a1673`  |
| 760    | No file  | `bd25af0a1673`  |
| 748    | No file  | `bd25af0a1673`  |
| 741    | No file  | `bd25af0a1673`  |
| 736    | No file  | `bd25af0a1673`  |
| 731    | No file  | `bd25af0a1673`  |
| 723    | No file  | `bd25af0a1673`  |
| 711    | No file  | `bd25af0a1673`  |
| 707    | No file  | `bd25af0a1673`  |
| 697    | No file  | `bd25af0a1673`  |
| 689    | No file  | `bd25af0a1673`  |
| 683    | No file  | `bd25af0a1673`  |
| 678    | No file  | `bd25af0a1673`  |
| 670    | No file  | `bd25af0a1673`  |
| 661    | No file  | `bd25af0a1673`  |
| 656    | No file  | `bd25af0a1673`  |
| 652    | No file  | `bd25af0a1673`  |
| 643    | No file  | `bd25af0a1673`  |
| 637    | No file  | `bd25af0a1673`  |
| 630    | No file  | `bd25af0a1673`  |
| 627    | No file  | `bd25af0a1673`  |
| 621    | No file  | `bd25af0a1673`  |
| 617    | No file  | `bd25af0a1673`  |
| 615    | No file  | `bd25af0a1673`  |
| 606    | No file  | `bd25af0a1673`  |
| 599    | No file  | `bd25af0a1673`  |
| 592    | No file  | `bd25af0a1673`  |
| 586    | No file  | `bd25af0a1673`  |
| 577    | No file  | `bd25af0a1673`  |
| 569    | No file  | `bd25af0a1673`  |
| 561    | No file  | `bd25af0a1673`  |
| 554    | No file  | `bd25af0a1673`  |
| 542    | No file  | `bd25af0a1673`  |
| 532    | No file  | `bd25af0a1673`  |
| 531    | No file  | `bd25af0a1673`  |
| 526    | No file  | `bd25af0a1673`  |
| 521    | No file  | `bd25af0a1673`  |
| 517    | No file  | `bd25af0a1673`  |
| 510    | No file  | `bd25af0a1673`  |
| 508    | No file  | `bd25af0a1673`  |
| 504    | No file  | `bd25af0a1673`  |
| 497    | No file  | `bd25af0a1673`  |
| 491    | No file  | `bd25af0a1673`  |
| 485    | No file  | `bd25af0a1673`  |
| 478    | No file  | `bd25af0a1673`  |
| 472    | No file  | `bd25af0a1673`  |
| 466    | No file  | `bd25af0a1673`  |
| 457    | No file  | `bd25af0a1673`  |
| 452    | No file  | `bd25af0a1673`  |
| 449    | No file  | `bd25af0a1673`  |
| 435    | No file  | `bd25af0a1673`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                            |
| --------------------- | -------- | ------------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6     |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (8 bytes)

| Offset  | Type | Field         | Notes                                                              |
| ------- | ---- | ------------- | ------------------------------------------------------------------ |
| `+0x00` | u32  | character_key | `characterstatic.dbss` key; the handler shows its LOC type 6 name  |
| `+0x04` | u32  | team_no       | `0` Kamasylvia, `1` O'dyllita; see Teams                           |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (6 bytes)

| Offset  | Type | Field         | Notes                                                              |
| ------- | ---- | ------------- | ------------------------------------------------------------------ |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | team_no | |

## Teams

The client Lua names the teams `__eRoseWarTeam_Kamasylvia`,
`__eRoseWarTeam_Odyllita` and `__eRoseWarTeam_Neutral` without their
values, and reads a player's team with `getRoseWarTeamNo()`. The rows fix
the two numbers this file uses (client 3474):

| `team_no` | Characters (LOC type 6)                                                                 | Team       |
| --------- | --------------------------------------------------------------------------------------- | ---------- |
| `0`       | Lemoria Guards, Defenders, Honor Guard(s) and Ranger; Sylineo, Sylane, Sylana, Syluna; Light of Kamasylvia; Narchillan's Blessing | Kamasylvia |
| `1`       | Ahib Spearmaiden, Assassin, Great Blader, Protectors, Dark Mage and Grand Shaman; Deleneo, Delane, Delana, Delura; Darkness of O'dyllita; Sephir's Blessing | O'dyllita  |

Both teams also list Abandoned Cannon, Ancient Chariot, Elephant and
Ballista, one character key each per team (`31117` to `31124`, odd keys on
team `0`, even keys on team `1`).

## Field Names

The Rose War is newer than client 1784, so no sheet of the version 1784
server datasheets covers it. Every key resolves to a LOC type 6 character
name. `team_no` follows the `getRoseWarTeamNo()` Lua name; the Lemoria are
the elves of Kamasylvia and the Ahib those of O'dyllita, which fixes `0` and
`1`. The upper three bytes of `team_no` are `0` on every row, so the width
is the reading, not a confirmed fact.

## Notes

- The file is the same on clients 3002, 3251 and 3474, 206 bytes. It is
  not in the archives of client 1784.
- [`rosewarinfo.bss`](rosewarinfo_bss.md) has one row per team with the
  same `0` and `1` in its `unknown_08`.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/rosewar_tables.py`,
  with the character name and the team's Lua name.
