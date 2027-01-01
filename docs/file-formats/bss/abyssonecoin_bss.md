# `abyssonecoin.bss` Format

## Purpose

The coins that open each Magnus (`AbyssOne`) map: rows of a map key and a u64
amount, with no PABR magic. On client 3482 the keys are `4001` (`A1_001`) to
`4071`, one row each, and the amount grows with the key from `50` to `690` in
steps of `10`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------ | ----- | ------- | --------- |
| 2      | 2011 and later | `abyssonecoin.bss` | 714   | 71 Row  | 10        |
| 1      | 2005           | `abyssonecoin.bss` | 1,030 | 57 Row  | 18        |

| Layout | File               | Known            | Unknown    |
| ------ | ------------------ | ---------------- | ---------- |
| 2      | `abyssonecoin.bss` | 714 B (100.0%)   | 0 B (0.0%) |
| 1      | `abyssonecoin.bss` | 1,030 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `35ab588d02a3`  |
| 3561   | Layout 2 | `35ab588d02a3`  |
| 3537   | Layout 2 | `35ab588d02a3`  |
| 3483   | Layout 2 | `35ab588d02a3`  |
| 3482   | Layout 2 | `35ab588d02a3`  |
| 3474   | Layout 2 | `35ab588d02a3`  |
| 3473   | Layout 2 | `35ab588d02a3`  |
| 3464   | Layout 2 | `35ab588d02a3`  |
| 3458   | Layout 2 | `35ab588d02a3`  |
| 3454   | Layout 2 | `35ab588d02a3`  |
| 3444   | Layout 2 | `35ab588d02a3`  |
| 3435   | Layout 2 | `35ab588d02a3`  |
| 3426   | Layout 2 | `35ab588d02a3`  |
| 3418   | Layout 2 | `35ab588d02a3`  |
| 3412   | Layout 2 | `35ab588d02a3`  |
| 3402   | Layout 2 | `35ab588d02a3`  |
| 3396   | Layout 2 | `35ab588d02a3`  |
| 3387   | Layout 2 | `35ab588d02a3`  |
| 3381   | Layout 2 | `35ab588d02a3`  |
| 3373   | Layout 2 | `35ab588d02a3`  |
| 3364   | Layout 2 | `35ab588d02a3`  |
| 3356   | Layout 2 | `35ab588d02a3`  |
| 3349   | Layout 2 | `35ab588d02a3`  |
| 3342   | Layout 2 | `35ab588d02a3`  |
| 3335   | Layout 2 | `35ab588d02a3`  |
| 3326   | Layout 2 | `35ab588d02a3`  |
| 3321   | Layout 2 | `35ab588d02a3`  |
| 3314   | Layout 2 | `35ab588d02a3`  |
| 3303   | Layout 2 | `35ab588d02a3`  |
| 3302   | Layout 2 | `35ab588d02a3`  |
| 3293   | Layout 2 | `35ab588d02a3`  |
| 3283   | Layout 2 | `35ab588d02a3`  |
| 3275   | Layout 2 | `35ab588d02a3`  |
| 3267   | Layout 2 | `35ab588d02a3`  |
| 3258   | Layout 2 | `35ab588d02a3`  |
| 3251   | Layout 2 | `35ab588d02a3`  |
| 3242   | Layout 2 | `35ab588d02a3`  |
| 3235   | Layout 2 | `35ab588d02a3`  |
| 3229   | Layout 2 | `35ab588d02a3`  |
| 3212   | Layout 2 | `35ab588d02a3`  |
| 3203   | Layout 2 | `35ab588d02a3`  |
| 3193   | Layout 2 | `35ab588d02a3`  |
| 3186   | Layout 2 | `35ab588d02a3`  |
| 3177   | Layout 2 | `35ab588d02a3`  |
| 3169   | Layout 2 | `35ab588d02a3`  |
| 3158   | Layout 2 | `35ab588d02a3`  |
| 3151   | Layout 2 | `35ab588d02a3`  |
| 3144   | Layout 2 | `35ab588d02a3`  |
| 3133   | Layout 2 | `35ab588d02a3`  |
| 3125   | Layout 2 | `35ab588d02a3`  |
| 3118   | Layout 2 | `35ab588d02a3`  |
| 3111   | Layout 2 | `35ab588d02a3`  |
| 3103   | Layout 2 | `35ab588d02a3`  |
| 3095   | Layout 2 | `35ab588d02a3`  |
| 3086   | Layout 2 | `35ab588d02a3`  |
| 3072   | Layout 2 | `35ab588d02a3`  |
| 3062   | Layout 2 | `35ab588d02a3`  |
| 3052   | Layout 2 | `35ab588d02a3`  |
| 3045   | Layout 2 | `35ab588d02a3`  |
| 3037   | Layout 2 | `35ab588d02a3`  |
| 3030   | Layout 2 | `35ab588d02a3`  |
| 3021   | Layout 2 | `35ab588d02a3`  |
| 3012   | Layout 2 | `35ab588d02a3`  |
| 3002   | Layout 2 | `35ab588d02a3`  |
| 2995   | Layout 2 | `35ab588d02a3`  |
| 2987   | Layout 2 | `35ab588d02a3`  |
| 2978   | Layout 2 | `35ab588d02a3`  |
| 2970   | Layout 2 | `35ab588d02a3`  |
| 2959   | Layout 2 | `35ab588d02a3`  |
| 2951   | Layout 2 | `35ab588d02a3`  |
| 2942   | Layout 2 | `35ab588d02a3`  |
| 2935   | Layout 2 | `35ab588d02a3`  |
| 2932   | Layout 2 | `35ab588d02a3`  |
| 2923   | Layout 2 | `35ab588d02a3`  |
| 2919   | Layout 2 | `35ab588d02a3`  |
| 2907   | Layout 2 | `35ab588d02a3`  |
| 2900   | Layout 2 | `35ab588d02a3`  |
| 2891   | Layout 2 | `35ab588d02a3`  |
| 2882   | Layout 2 | `35ab588d02a3`  |
| 2872   | Layout 2 | `35ab588d02a3`  |
| 2863   | Layout 2 | `35ab588d02a3`  |
| 2855   | Layout 2 | `35ab588d02a3`  |
| 2849   | Layout 2 | `35ab588d02a3`  |
| 2844   | Layout 2 | `35ab588d02a3`  |
| 2834   | Layout 2 | `35ab588d02a3`  |
| 2825   | Layout 2 | `35ab588d02a3`  |
| 2819   | Layout 2 | `35ab588d02a3`  |
| 2811   | Layout 2 | `35ab588d02a3`  |
| 2803   | Layout 2 | `35ab588d02a3`  |
| 2794   | Layout 2 | `35ab588d02a3`  |
| 2783   | Layout 2 | `35ab588d02a3`  |
| 2774   | Layout 2 | `35ab588d02a3`  |
| 2765   | Layout 2 | `35ab588d02a3`  |
| 2756   | Layout 2 | `35ab588d02a3`  |
| 2750   | Layout 2 | `35ab588d02a3`  |
| 2743   | Layout 2 | `35ab588d02a3`  |
| 2736   | Layout 2 | `35ab588d02a3`  |
| 2726   | Layout 2 | `35ab588d02a3`  |
| 2717   | Layout 2 | `35ab588d02a3`  |
| 2709   | Layout 2 | `35ab588d02a3`  |
| 2703   | Layout 2 | `35ab588d02a3`  |
| 2695   | Layout 2 | `35ab588d02a3`  |
| 2684   | Layout 2 | `35ab588d02a3`  |
| 2672   | Layout 2 | `35ab588d02a3`  |
| 2665   | Layout 2 | `35ab588d02a3`  |
| 2657   | Layout 2 | `35ab588d02a3`  |
| 2649   | Layout 2 | `35ab588d02a3`  |
| 2644   | Layout 2 | `35ab588d02a3`  |
| 2637   | Layout 2 | `35ab588d02a3`  |
| 2629   | Layout 2 | `35ab588d02a3`  |
| 2619   | Layout 2 | `35ab588d02a3`  |
| 2612   | Layout 2 | `35ab588d02a3`  |
| 2606   | Layout 2 | `35ab588d02a3`  |
| 2602   | Layout 2 | `35ab588d02a3`  |
| 2601   | Layout 2 | `35ab588d02a3`  |
| 2592   | Layout 2 | `35ab588d02a3`  |
| 2583   | Layout 2 | `35ab588d02a3`  |
| 2575   | Layout 2 | `35ab588d02a3`  |
| 2567   | Layout 2 | `35ab588d02a3`  |
| 2560   | Layout 2 | `35ab588d02a3`  |
| 2553   | Layout 2 | `35ab588d02a3`  |
| 2545   | Layout 2 | `35ab588d02a3`  |
| 2538   | Layout 2 | `35ab588d02a3`  |
| 2529   | Layout 2 | `35ab588d02a3`  |
| 2519   | Layout 2 | `35ab588d02a3`  |
| 2513   | Layout 2 | `35ab588d02a3`  |
| 2510   | Layout 2 | `35ab588d02a3`  |
| 2507   | Layout 2 | `35ab588d02a3`  |
| 2503   | Layout 2 | `35ab588d02a3`  |
| 2498   | Layout 2 | `35ab588d02a3`  |
| 2492   | Layout 2 | `35ab588d02a3`  |
| 2487   | Layout 2 | `35ab588d02a3`  |
| 2480   | Layout 2 | `35ab588d02a3`  |
| 2474   | Layout 2 | `35ab588d02a3`  |
| 2468   | Layout 2 | `35ab588d02a3`  |
| 2460   | Layout 2 | `35ab588d02a3`  |
| 2453   | Layout 2 | `35ab588d02a3`  |
| 2444   | Layout 2 | `35ab588d02a3`  |
| 2438   | Layout 2 | `35ab588d02a3`  |
| 2434   | Layout 2 | `35ab588d02a3`  |
| 2429   | Layout 2 | `35ab588d02a3`  |
| 2421   | Layout 2 | `35ab588d02a3`  |
| 2414   | Layout 2 | `35ab588d02a3`  |
| 2407   | Layout 2 | `35ab588d02a3`  |
| 2401   | Layout 2 | `35ab588d02a3`  |
| 2397   | Layout 2 | `35ab588d02a3`  |
| 2393   | Layout 2 | `35ab588d02a3`  |
| 2384   | Layout 2 | `35ab588d02a3`  |
| 2378   | Layout 2 | `35ab588d02a3`  |
| 2372   | Layout 2 | `35ab588d02a3`  |
| 2358   | Layout 2 | `35ab588d02a3`  |
| 2352   | Layout 2 | `35ab588d02a3`  |
| 2347   | Layout 2 | `35ab588d02a3`  |
| 2343   | Layout 2 | `35ab588d02a3`  |
| 2335   | Layout 2 | `35ab588d02a3`  |
| 2327   | Layout 2 | `35ab588d02a3`  |
| 2324   | Layout 2 | `35ab588d02a3`  |
| 2319   | Layout 2 | `35ab588d02a3`  |
| 2313   | Layout 2 | `35ab588d02a3`  |
| 2308   | Layout 2 | `35ab588d02a3`  |
| 2302   | Layout 2 | `35ab588d02a3`  |
| 2295   | Layout 2 | `35ab588d02a3`  |
| 2290   | Layout 2 | `35ab588d02a3`  |
| 2284   | Layout 2 | `35ab588d02a3`  |
| 2276   | Layout 2 | `35ab588d02a3`  |
| 2269   | Layout 2 | `35ab588d02a3`  |
| 2259   | Layout 2 | `35ab588d02a3`  |
| 2250   | Layout 2 | `35ab588d02a3`  |
| 2243   | Layout 2 | `35ab588d02a3`  |
| 2235   | Layout 2 | `35ab588d02a3`  |
| 2229   | Layout 2 | `35ab588d02a3`  |
| 2224   | Layout 2 | `35ab588d02a3`  |
| 2218   | Layout 2 | `35ab588d02a3`  |
| 2215   | Layout 2 | `35ab588d02a3`  |
| 2207   | Layout 2 | `35ab588d02a3`  |
| 2203   | Layout 2 | `35ab588d02a3`  |
| 2196   | Layout 2 | `35ab588d02a3`  |
| 2192   | Layout 2 | `35ab588d02a3`  |
| 2189   | Layout 2 | `35ab588d02a3`  |
| 2183   | Layout 2 | `35ab588d02a3`  |
| 2179   | Layout 2 | `35ab588d02a3`  |
| 2171   | Layout 2 | `35ab588d02a3`  |
| 2163   | Layout 2 | `35ab588d02a3`  |
| 2156   | Layout 2 | `35ab588d02a3`  |
| 2151   | Layout 2 | `35ab588d02a3`  |
| 2147   | Layout 2 | `35ab588d02a3`  |
| 2142   | Layout 2 | `35ab588d02a3`  |
| 2138   | Layout 2 | `35ab588d02a3`  |
| 2134   | Layout 2 | `35ab588d02a3`  |
| 2130   | Layout 2 | `35ab588d02a3`  |
| 2122   | Layout 2 | `35ab588d02a3`  |
| 2107   | Layout 2 | `35ab588d02a3`  |
| 2098   | Layout 2 | `35ab588d02a3`  |
| 2089   | Layout 2 | `35ab588d02a3`  |
| 2081   | Layout 2 | `35ab588d02a3`  |
| 2073   | Layout 2 | `35ab588d02a3`  |
| 2067   | Layout 2 | `35ab588d02a3`  |
| 2063   | Layout 2 | `35ab588d02a3`  |
| 2059   | Layout 2 | `35ab588d02a3`  |
| 2052   | Layout 2 | `35ab588d02a3`  |
| 2044   | Layout 2 | `35ab588d02a3`  |
| 2039   | Layout 2 | `35ab588d02a3`  |
| 2032   | Layout 2 | `35ab588d02a3`  |
| 2025   | Layout 2 | `35ab588d02a3`  |
| 2011   | Layout 2 | `35ab588d02a3`  |
| 2005   | Layout 1 | `35ab588d02a3`  |
| 2000   | No file  | `35ab588d02a3`  |
| 1996   | No file  | `35ab588d02a3`  |
| 1991   | No file  | `35ab588d02a3`  |
| 1985   | No file  | `35ab588d02a3`  |
| 1980   | No file  | `35ab588d02a3`  |
| 1969   | No file  | `35ab588d02a3`  |
| 1964   | No file  | `35ab588d02a3`  |
| 1958   | No file  | `35ab588d02a3`  |
| 1950   | No file  | `35ab588d02a3`  |
| 1945   | No file  | `35ab588d02a3`  |
| 1937   | No file  | `35ab588d02a3`  |
| 1933   | No file  | `35ab588d02a3`  |
| 1927   | No file  | `35ab588d02a3`  |
| 1921   | No file  | `35ab588d02a3`  |
| 1914   | No file  | `35ab588d02a3`  |
| 1908   | No file  | `35ab588d02a3`  |
| 1897   | No file  | `35ab588d02a3`  |
| 1892   | No file  | `35ab588d02a3`  |
| 1886   | No file  | `35ab588d02a3`  |
| 1881   | No file  | `35ab588d02a3`  |
| 1871   | No file  | `35ab588d02a3`  |
| 1866   | No file  | `35ab588d02a3`  |
| 1862   | No file  | `35ab588d02a3`  |
| 1854   | No file  | `35ab588d02a3`  |
| 1846   | No file  | `35ab588d02a3`  |
| 1838   | No file  | `35ab588d02a3`  |
| 1832   | No file  | `35ab588d02a3`  |
| 1826   | No file  | `35ab588d02a3`  |
| 1822   | No file  | `35ab588d02a3`  |
| 1818   | No file  | `35ab588d02a3`  |
| 1804   | No file  | `35ab588d02a3`  |
| 1794   | No file  | `35ab588d02a3`  |
| 1790   | No file  | `35ab588d02a3`  |
| 1784   | No file  | `35ab588d02a3`  |
| 1774   | No file  | `35ab588d02a3`  |
| 1771   | No file  | `35ab588d02a3`  |
| 1762   | No file  | `35ab588d02a3`  |
| 1759   | No file  | `35ab588d02a3`  |
| 1754   | No file  | `35ab588d02a3`  |
| 1749   | No file  | `35ab588d02a3`  |
| 1743   | No file  | `35ab588d02a3`  |
| 1737   | No file  | `35ab588d02a3`  |
| 1731   | No file  | `35ab588d02a3`  |
| 1725   | No file  | `35ab588d02a3`  |
| 1717   | No file  | `35ab588d02a3`  |
| 1710   | No file  | `35ab588d02a3`  |
| 1704   | No file  | `35ab588d02a3`  |
| 1698   | No file  | `35ab588d02a3`  |
| 1690   | No file  | `35ab588d02a3`  |
| 1685   | No file  | `35ab588d02a3`  |
| 1680   | No file  | `35ab588d02a3`  |
| 1674   | No file  | `35ab588d02a3`  |
| 1668   | No file  | `35ab588d02a3`  |
| 1659   | No file  | `35ab588d02a3`  |
| 1649   | No file  | `35ab588d02a3`  |
| 1642   | No file  | `35ab588d02a3`  |
| 1636   | No file  | `35ab588d02a3`  |
| 1628   | No file  | `35ab588d02a3`  |
| 1622   | No file  | `35ab588d02a3`  |
| 1614   | No file  | `35ab588d02a3`  |
| 1608   | No file  | `35ab588d02a3`  |
| 1602   | No file  | `35ab588d02a3`  |
| 1598   | No file  | `35ab588d02a3`  |
| 1594   | No file  | `35ab588d02a3`  |
| 1590   | No file  | `35ab588d02a3`  |
| 1587   | No file  | `35ab588d02a3`  |
| 1584   | No file  | `35ab588d02a3`  |
| 1579   | No file  | `35ab588d02a3`  |
| 1572   | No file  | `35ab588d02a3`  |
| 1565   | No file  | `35ab588d02a3`  |
| 1559   | No file  | `35ab588d02a3`  |
| 1554   | No file  | `35ab588d02a3`  |
| 1547   | No file  | `35ab588d02a3`  |
| 1537   | No file  | `35ab588d02a3`  |
| 1529   | No file  | `35ab588d02a3`  |
| 1524   | No file  | `35ab588d02a3`  |
| 1519   | No file  | `35ab588d02a3`  |
| 1509   | No file  | `35ab588d02a3`  |
| 1506   | No file  | `35ab588d02a3`  |
| 1504   | No file  | `35ab588d02a3`  |
| 1500   | No file  | `35ab588d02a3`  |
| 1493   | No file  | `35ab588d02a3`  |
| 1489   | No file  | `35ab588d02a3`  |
| 1485   | No file  | `35ab588d02a3`  |
| 1481   | No file  | `35ab588d02a3`  |
| 1474   | No file  | `35ab588d02a3`  |
| 1466   | No file  | `35ab588d02a3`  |
| 1462   | No file  | `35ab588d02a3`  |
| 1459   | No file  | `35ab588d02a3`  |
| 1453   | No file  | `35ab588d02a3`  |
| 1450   | No file  | `35ab588d02a3`  |
| 1445   | No file  | `35ab588d02a3`  |
| 1439   | No file  | `35ab588d02a3`  |
| 1433   | No file  | `35ab588d02a3`  |
| 1430   | No file  | `35ab588d02a3`  |
| 1426   | No file  | `35ab588d02a3`  |
| 1421   | No file  | `35ab588d02a3`  |
| 1417   | No file  | `35ab588d02a3`  |
| 1416   | No file  | `35ab588d02a3`  |
| 1409   | No file  | `35ab588d02a3`  |
| 1405   | No file  | `35ab588d02a3`  |
| 1401   | No file  | `35ab588d02a3`  |
| 1396   | No file  | `35ab588d02a3`  |
| 1391   | No file  | `35ab588d02a3`  |
| 1390   | No file  | `35ab588d02a3`  |
| 1386   | No file  | `35ab588d02a3`  |
| 1381   | No file  | `35ab588d02a3`  |
| 1379   | No file  | `35ab588d02a3`  |
| 1372   | No file  | `35ab588d02a3`  |
| 1366   | No file  | `35ab588d02a3`  |
| 1364   | No file  | `35ab588d02a3`  |
| 1363   | No file  | `35ab588d02a3`  |
| 1360   | No file  | `35ab588d02a3`  |
| 1358   | No file  | `35ab588d02a3`  |
| 1355   | No file  | `35ab588d02a3`  |
| 1351   | No file  | `35ab588d02a3`  |
| 1348   | No file  | `35ab588d02a3`  |
| 1346   | No file  | `35ab588d02a3`  |
| 1341   | No file  | `35ab588d02a3`  |
| 1340   | No file  | `35ab588d02a3`  |
| 1338   | No file  | `35ab588d02a3`  |
| 1335   | No file  | `35ab588d02a3`  |
| 1333   | No file  | `35ab588d02a3`  |
| 1329   | No file  | `35ab588d02a3`  |
| 1327   | No file  | `35ab588d02a3`  |
| 1324   | No file  | `35ab588d02a3`  |
| 1321   | No file  | `35ab588d02a3`  |
| 1319   | No file  | `35ab588d02a3`  |
| 1318   | No file  | `35ab588d02a3`  |
| 1316   | No file  | `35ab588d02a3`  |
| 1313   | No file  | `35ab588d02a3`  |
| 1311   | No file  | `35ab588d02a3`  |
| 1309   | No file  | `35ab588d02a3`  |
| 1304   | No file  | `35ab588d02a3`  |
| 1292   | No file  | `35ab588d02a3`  |
| 1286   | No file  | `35ab588d02a3`  |
| 1280   | No file  | `35ab588d02a3`  |
| 1276   | No file  | `35ab588d02a3`  |
| 1267   | No file  | `35ab588d02a3`  |
| 1261   | No file  | `35ab588d02a3`  |
| 1256   | No file  | `35ab588d02a3`  |
| 1250   | No file  | `35ab588d02a3`  |
| 1246   | No file  | `35ab588d02a3`  |
| 1239   | No file  | `35ab588d02a3`  |
| 1230   | No file  | `35ab588d02a3`  |
| 1226   | No file  | `35ab588d02a3`  |
| 1220   | No file  | `35ab588d02a3`  |
| 1217   | No file  | `35ab588d02a3`  |
| 1211   | No file  | `35ab588d02a3`  |
| 1210   | No file  | `35ab588d02a3`  |
| 1208   | No file  | `35ab588d02a3`  |
| 1203   | No file  | `35ab588d02a3`  |
| 1197   | No file  | `35ab588d02a3`  |
| 1194   | No file  | `35ab588d02a3`  |
| 1192   | No file  | `35ab588d02a3`  |
| 1187   | No file  | `35ab588d02a3`  |
| 1183   | No file  | `35ab588d02a3`  |
| 1177   | No file  | `35ab588d02a3`  |
| 1173   | No file  | `35ab588d02a3`  |
| 1167   | No file  | `35ab588d02a3`  |
| 1164   | No file  | `35ab588d02a3`  |
| 1156   | No file  | `35ab588d02a3`  |
| 1149   | No file  | `35ab588d02a3`  |
| 1144   | No file  | `35ab588d02a3`  |
| 1137   | No file  | `35ab588d02a3`  |
| 1132   | No file  | `35ab588d02a3`  |
| 1127   | No file  | `35ab588d02a3`  |
| 1122   | No file  | `35ab588d02a3`  |
| 1118   | No file  | `35ab588d02a3`  |
| 1114   | No file  | `35ab588d02a3`  |
| 1109   | No file  | `35ab588d02a3`  |
| 1102   | No file  | `35ab588d02a3`  |
| 1096   | No file  | `35ab588d02a3`  |
| 1088   | No file  | `35ab588d02a3`  |
| 1081   | No file  | `35ab588d02a3`  |
| 1076   | No file  | `35ab588d02a3`  |
| 1069   | No file  | `35ab588d02a3`  |
| 1064   | No file  | `35ab588d02a3`  |
| 1058   | No file  | `35ab588d02a3`  |
| 1051   | No file  | `35ab588d02a3`  |
| 1044   | No file  | `35ab588d02a3`  |
| 1036   | No file  | `35ab588d02a3`  |
| 1026   | No file  | `35ab588d02a3`  |
| 1016   | No file  | `35ab588d02a3`  |
| 1009   | No file  | `35ab588d02a3`  |
| 1005   | No file  | `35ab588d02a3`  |
| 1000   | No file  | `35ab588d02a3`  |
| 998    | No file  | `35ab588d02a3`  |
| 990    | No file  | `35ab588d02a3`  |
| 979    | No file  | `35ab588d02a3`  |
| 972    | No file  | `35ab588d02a3`  |
| 963    | No file  | `35ab588d02a3`  |
| 955    | No file  | `35ab588d02a3`  |
| 946    | No file  | `35ab588d02a3`  |
| 938    | No file  | `35ab588d02a3`  |
| 927    | No file  | `35ab588d02a3`  |
| 911    | No file  | `35ab588d02a3`  |
| 904    | No file  | `35ab588d02a3`  |
| 899    | No file  | `35ab588d02a3`  |
| 894    | No file  | `35ab588d02a3`  |
| 885    | No file  | `35ab588d02a3`  |
| 879    | No file  | `35ab588d02a3`  |
| 872    | No file  | `35ab588d02a3`  |
| 864    | No file  | `35ab588d02a3`  |
| 855    | No file  | `35ab588d02a3`  |
| 853    | No file  | `35ab588d02a3`  |
| 845    | No file  | `35ab588d02a3`  |
| 837    | No file  | `35ab588d02a3`  |
| 829    | No file  | `35ab588d02a3`  |
| 822    | No file  | `35ab588d02a3`  |
| 814    | No file  | `35ab588d02a3`  |
| 805    | No file  | `35ab588d02a3`  |
| 794    | No file  | `35ab588d02a3`  |
| 787    | No file  | `35ab588d02a3`  |
| 780    | No file  | `35ab588d02a3`  |
| 771    | No file  | `35ab588d02a3`  |
| 760    | No file  | `35ab588d02a3`  |
| 748    | No file  | `35ab588d02a3`  |
| 741    | No file  | `35ab588d02a3`  |
| 736    | No file  | `35ab588d02a3`  |
| 731    | No file  | `35ab588d02a3`  |
| 723    | No file  | `35ab588d02a3`  |
| 711    | No file  | `35ab588d02a3`  |
| 707    | No file  | `35ab588d02a3`  |
| 697    | No file  | `35ab588d02a3`  |
| 689    | No file  | `35ab588d02a3`  |
| 683    | No file  | `35ab588d02a3`  |
| 678    | No file  | `35ab588d02a3`  |
| 670    | No file  | `35ab588d02a3`  |
| 661    | No file  | `35ab588d02a3`  |
| 656    | No file  | `35ab588d02a3`  |
| 652    | No file  | `35ab588d02a3`  |
| 643    | No file  | `35ab588d02a3`  |
| 637    | No file  | `35ab588d02a3`  |
| 630    | No file  | `35ab588d02a3`  |
| 627    | No file  | `35ab588d02a3`  |
| 621    | No file  | `35ab588d02a3`  |
| 617    | No file  | `35ab588d02a3`  |
| 615    | No file  | `35ab588d02a3`  |
| 606    | No file  | `35ab588d02a3`  |
| 599    | No file  | `35ab588d02a3`  |
| 592    | No file  | `35ab588d02a3`  |
| 586    | No file  | `35ab588d02a3`  |
| 577    | No file  | `35ab588d02a3`  |
| 569    | No file  | `35ab588d02a3`  |
| 561    | No file  | `35ab588d02a3`  |
| 554    | No file  | `35ab588d02a3`  |
| 542    | No file  | `35ab588d02a3`  |
| 532    | No file  | `35ab588d02a3`  |
| 531    | No file  | `35ab588d02a3`  |
| 526    | No file  | `35ab588d02a3`  |
| 521    | No file  | `35ab588d02a3`  |
| 517    | No file  | `35ab588d02a3`  |
| 510    | No file  | `35ab588d02a3`  |
| 508    | No file  | `35ab588d02a3`  |
| 504    | No file  | `35ab588d02a3`  |
| 497    | No file  | `35ab588d02a3`  |
| 491    | No file  | `35ab588d02a3`  |
| 485    | No file  | `35ab588d02a3`  |
| 478    | No file  | `35ab588d02a3`  |
| 472    | No file  | `35ab588d02a3`  |
| 466    | No file  | `35ab588d02a3`  |
| 457    | No file  | `35ab588d02a3`  |
| 452    | No file  | `35ab588d02a3`  |
| 449    | No file  | `35ab588d02a3`  |
| 435    | No file  | `35ab588d02a3`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type           | Field     | Notes          |
| ------- | -------------- | --------- | -------------- |
| `+0x00` | u32            | row_count | Number of rows |
| `+0x04` | Row[row_count] | rows      | See Row        |

### Row (10 bytes)

| Offset  | Type | Field          | Notes                                                        |
| ------- | ---- | -------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | map_key        | [`instancefieldmapinfo.bss`](instancefieldmapinfo_bss.md) key, `4001` to `4071` on client 3482, unique per row |
| `+0x02` | u64  | open_need_coin | Coins to open the map, `50` to `690` on client 3482, see Values |

## Layout 1

The row holds the two rewards for clearing the map. `open_need_coin` took their
place.

### Row (18 bytes)

| Offset  | Type | Field            | Notes                                               |
| ------- | ---- | ---------------- | --------------------------------------------------- |
| `+0x00` | u16  | map_key          |                                                     |
| `+0x02` | u64  | first_clear_coin | Coins for the first clear, `100` on `4001`          |
| `+0x0A` | u64  | add_clear_coin   | Coins for a later clear by its name, `10` on `4001` |

## Values

On client 3482 `open_need_coin` is `(map_key - 4001) x 10 + 50` for the
keys `4001` to `4061`. `4062` repeats the `650` of `4061`, so `4063` to
`4066` run one step behind (`660` to `690`), and `4067` to `4071` hold
`690` as well. The rows are not in key order: they run down from `4071` in blocks
(`4071` to `4064`, `4047` to `4032`, `4063` to `4048`, `4015` to `4001`,
`4031` to `4016`).

| Client | Rows | Keys           | Values      |
| ------ | ---- | -------------- | ----------- |
| 2107   | 66   | `4001`-`4066`  | `50`-`690`  |
| 3482   | 71   | `4001`-`4071`  | `50`-`690`  |

## Field Names

The names come from the `AbyssCoinData` sheet of a set of server sheets from
about client 2052. Its columns `mapkey` and `OpenNeedCoin` equal all 66 rows of
client 2052, and `mapkey`, `firstClearCoin` and `addClearCoin` all 57 rows of
client 2005. All 66 keys of client 2052 are keys of `instancefieldmapinfo.bss`.
On client 3561 key `4071` is there too, but has no field name (`A1_071` is only
its title key). The Magnus is newer than client 1784, so that client has no
such file.

## Notes

- The u64 value fits the Magnus coin type: the equipment preset Lua reads
  its coin price as an s64 (`presetEquipSSW:getAbyssCoin()`,
  `panel_abyssone_equippresetlist.luac`), and
  [`abyssoneequipmentpreset.bss`](abyssoneequipmentpreset_bss.md) stores
  that price as a u64.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/abyssone_tables.py`. The
  columns are those of Layout 2.
