# `monstermanager.bss` Format

## Purpose

A PABR list of monster characters, each with two u32 values. On client
3482 it holds six rows: three `Black Spirit's Energy` characters
(`21246`, `20900`, `20899`) and three characters named `Test` (`20885`
to `20883`). The second value is the first plus `1000` to `3000` on every
row. What the two values set is open (see Open Questions).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `monstermanager.bss` | 92    | 6 Row   | 12        |
| 1      | 1937 to 3537   | `monstermanager.bss` | 80    | 6 Row   | 10        |

| Layout | File                 | Known        | Unknown      |
| ------ | -------------------- | ------------ | ------------ |
| 2      | `monstermanager.bss` | 44 B (47.8%) | 48 B (52.2%) |
| 1      | `monstermanager.bss` | 32 B (40.0%) | 48 B (60.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `4da52acfa34d`  |
| 3537   | Layout 1 | `4da52acfa34d`  |
| 3483   | Layout 1 | `b827e9107678`  |
| 3482   | Layout 1 | `4da52acfa34d`  |
| 3474   | Layout 1 | `4da52acfa34d`  |
| 3473   | Layout 1 | `4da52acfa34d`  |
| 3464   | Layout 1 | `4da52acfa34d`  |
| 3458   | Layout 1 | `4da52acfa34d`  |
| 3454   | Layout 1 | `4da52acfa34d`  |
| 3444   | Layout 1 | `4da52acfa34d`  |
| 3435   | Layout 1 | `4da52acfa34d`  |
| 3426   | Layout 1 | `4da52acfa34d`  |
| 3418   | Layout 1 | `4da52acfa34d`  |
| 3412   | Layout 1 | `4da52acfa34d`  |
| 3402   | Layout 1 | `4da52acfa34d`  |
| 3396   | Layout 1 | `4da52acfa34d`  |
| 3387   | Layout 1 | `4da52acfa34d`  |
| 3381   | Layout 1 | `4da52acfa34d`  |
| 3373   | Layout 1 | `4da52acfa34d`  |
| 3364   | Layout 1 | `4da52acfa34d`  |
| 3356   | Layout 1 | `4da52acfa34d`  |
| 3349   | Layout 1 | `4da52acfa34d`  |
| 3342   | Layout 1 | `4da52acfa34d`  |
| 3335   | Layout 1 | `4da52acfa34d`  |
| 3326   | Layout 1 | `4da52acfa34d`  |
| 3321   | Layout 1 | `4da52acfa34d`  |
| 3314   | Layout 1 | `4da52acfa34d`  |
| 3303   | Layout 1 | `4da52acfa34d`  |
| 3302   | Layout 1 | `4da52acfa34d`  |
| 3293   | Layout 1 | `4da52acfa34d`  |
| 3283   | Layout 1 | `4da52acfa34d`  |
| 3275   | Layout 1 | `4da52acfa34d`  |
| 3267   | Layout 1 | `4da52acfa34d`  |
| 3258   | Layout 1 | `4da52acfa34d`  |
| 3251   | Layout 1 | `4da52acfa34d`  |
| 3242   | Layout 1 | `4da52acfa34d`  |
| 3235   | Layout 1 | `4da52acfa34d`  |
| 3229   | Layout 1 | `4da52acfa34d`  |
| 3212   | Layout 1 | `4da52acfa34d`  |
| 3203   | Layout 1 | `4da52acfa34d`  |
| 3193   | Layout 1 | `4da52acfa34d`  |
| 3186   | Layout 1 | `4da52acfa34d`  |
| 3177   | Layout 1 | `4da52acfa34d`  |
| 3169   | Layout 1 | `4da52acfa34d`  |
| 3158   | Layout 1 | `4da52acfa34d`  |
| 3151   | Layout 1 | `4da52acfa34d`  |
| 3144   | Layout 1 | `4da52acfa34d`  |
| 3133   | Layout 1 | `4da52acfa34d`  |
| 3125   | Layout 1 | `4da52acfa34d`  |
| 3118   | Layout 1 | `4da52acfa34d`  |
| 3111   | Layout 1 | `4da52acfa34d`  |
| 3103   | Layout 1 | `4da52acfa34d`  |
| 3095   | Layout 1 | `4da52acfa34d`  |
| 3086   | Layout 1 | `4da52acfa34d`  |
| 3072   | Layout 1 | `4da52acfa34d`  |
| 3062   | Layout 1 | `4da52acfa34d`  |
| 3052   | Layout 1 | `4da52acfa34d`  |
| 3045   | Layout 1 | `4da52acfa34d`  |
| 3037   | Layout 1 | `4da52acfa34d`  |
| 3030   | Layout 1 | `4da52acfa34d`  |
| 3021   | Layout 1 | `4da52acfa34d`  |
| 3012   | Layout 1 | `4da52acfa34d`  |
| 3002   | Layout 1 | `4da52acfa34d`  |
| 2995   | Layout 1 | `4da52acfa34d`  |
| 2987   | Layout 1 | `4da52acfa34d`  |
| 2978   | Layout 1 | `4da52acfa34d`  |
| 2970   | Layout 1 | `4da52acfa34d`  |
| 2959   | Layout 1 | `4da52acfa34d`  |
| 2951   | Layout 1 | `4da52acfa34d`  |
| 2942   | Layout 1 | `4da52acfa34d`  |
| 2935   | Layout 1 | `4da52acfa34d`  |
| 2932   | Layout 1 | `4da52acfa34d`  |
| 2923   | Layout 1 | `4da52acfa34d`  |
| 2919   | Layout 1 | `4da52acfa34d`  |
| 2907   | Layout 1 | `4da52acfa34d`  |
| 2900   | Layout 1 | `4da52acfa34d`  |
| 2891   | Layout 1 | `4da52acfa34d`  |
| 2882   | Layout 1 | `4da52acfa34d`  |
| 2872   | Layout 1 | `4da52acfa34d`  |
| 2863   | Layout 1 | `4da52acfa34d`  |
| 2855   | Layout 1 | `4da52acfa34d`  |
| 2849   | Layout 1 | `4da52acfa34d`  |
| 2844   | Layout 1 | `4da52acfa34d`  |
| 2834   | Layout 1 | `4da52acfa34d`  |
| 2825   | Layout 1 | `4da52acfa34d`  |
| 2819   | Layout 1 | `4da52acfa34d`  |
| 2811   | Layout 1 | `4da52acfa34d`  |
| 2803   | Layout 1 | `4da52acfa34d`  |
| 2794   | Layout 1 | `4da52acfa34d`  |
| 2783   | Layout 1 | `4da52acfa34d`  |
| 2774   | Layout 1 | `4da52acfa34d`  |
| 2765   | Layout 1 | `4da52acfa34d`  |
| 2756   | Layout 1 | `4da52acfa34d`  |
| 2750   | Layout 1 | `4da52acfa34d`  |
| 2743   | Layout 1 | `4da52acfa34d`  |
| 2736   | Layout 1 | `4da52acfa34d`  |
| 2726   | Layout 1 | `4da52acfa34d`  |
| 2717   | Layout 1 | `4da52acfa34d`  |
| 2709   | Layout 1 | `4da52acfa34d`  |
| 2703   | Layout 1 | `4da52acfa34d`  |
| 2695   | Layout 1 | `4da52acfa34d`  |
| 2684   | Layout 1 | `4da52acfa34d`  |
| 2672   | Layout 1 | `4da52acfa34d`  |
| 2665   | Layout 1 | `4da52acfa34d`  |
| 2657   | Layout 1 | `4da52acfa34d`  |
| 2649   | Layout 1 | `4da52acfa34d`  |
| 2644   | Layout 1 | `4da52acfa34d`  |
| 2637   | Layout 1 | `4da52acfa34d`  |
| 2629   | Layout 1 | `4da52acfa34d`  |
| 2619   | Layout 1 | `4da52acfa34d`  |
| 2612   | Layout 1 | `4da52acfa34d`  |
| 2606   | Layout 1 | `4da52acfa34d`  |
| 2602   | Layout 1 | `4da52acfa34d`  |
| 2601   | Layout 1 | `4da52acfa34d`  |
| 2592   | Layout 1 | `4da52acfa34d`  |
| 2583   | Layout 1 | `4da52acfa34d`  |
| 2575   | Layout 1 | `4da52acfa34d`  |
| 2567   | Layout 1 | `4da52acfa34d`  |
| 2560   | Layout 1 | `4da52acfa34d`  |
| 2553   | Layout 1 | `4da52acfa34d`  |
| 2545   | Layout 1 | `4da52acfa34d`  |
| 2538   | Layout 1 | `4da52acfa34d`  |
| 2529   | Layout 1 | `4da52acfa34d`  |
| 2519   | Layout 1 | `4da52acfa34d`  |
| 2513   | Layout 1 | `4da52acfa34d`  |
| 2510   | Layout 1 | `4da52acfa34d`  |
| 2507   | Layout 1 | `4da52acfa34d`  |
| 2503   | Layout 1 | `4da52acfa34d`  |
| 2498   | Layout 1 | `4da52acfa34d`  |
| 2492   | Layout 1 | `4da52acfa34d`  |
| 2487   | Layout 1 | `4da52acfa34d`  |
| 2480   | Layout 1 | `4da52acfa34d`  |
| 2474   | Layout 1 | `4da52acfa34d`  |
| 2468   | Layout 1 | `4da52acfa34d`  |
| 2460   | Layout 1 | `4da52acfa34d`  |
| 2453   | Layout 1 | `4da52acfa34d`  |
| 2444   | Layout 1 | `4da52acfa34d`  |
| 2438   | Layout 1 | `4da52acfa34d`  |
| 2434   | Layout 1 | `4da52acfa34d`  |
| 2429   | Layout 1 | `4da52acfa34d`  |
| 2421   | Layout 1 | `4da52acfa34d`  |
| 2414   | Layout 1 | `4da52acfa34d`  |
| 2407   | Layout 1 | `4da52acfa34d`  |
| 2401   | Layout 1 | `4da52acfa34d`  |
| 2397   | Layout 1 | `4da52acfa34d`  |
| 2393   | Layout 1 | `4da52acfa34d`  |
| 2384   | Layout 1 | `4da52acfa34d`  |
| 2378   | Layout 1 | `4da52acfa34d`  |
| 2372   | Layout 1 | `4da52acfa34d`  |
| 2358   | Layout 1 | `4da52acfa34d`  |
| 2352   | Layout 1 | `4da52acfa34d`  |
| 2347   | Layout 1 | `4da52acfa34d`  |
| 2343   | Layout 1 | `4da52acfa34d`  |
| 2335   | Layout 1 | `4da52acfa34d`  |
| 2327   | Layout 1 | `4da52acfa34d`  |
| 2324   | Layout 1 | `4da52acfa34d`  |
| 2319   | Layout 1 | `4da52acfa34d`  |
| 2313   | Layout 1 | `4da52acfa34d`  |
| 2308   | Layout 1 | `4da52acfa34d`  |
| 2302   | Layout 1 | `4da52acfa34d`  |
| 2295   | Layout 1 | `4da52acfa34d`  |
| 2290   | Layout 1 | `4da52acfa34d`  |
| 2284   | Layout 1 | `4da52acfa34d`  |
| 2276   | Layout 1 | `4da52acfa34d`  |
| 2269   | Layout 1 | `4da52acfa34d`  |
| 2259   | Layout 1 | `4da52acfa34d`  |
| 2250   | Layout 1 | `4da52acfa34d`  |
| 2243   | Layout 1 | `4da52acfa34d`  |
| 2235   | Layout 1 | `4da52acfa34d`  |
| 2229   | Layout 1 | `4da52acfa34d`  |
| 2224   | Layout 1 | `4da52acfa34d`  |
| 2218   | Layout 1 | `4da52acfa34d`  |
| 2215   | Layout 1 | `4da52acfa34d`  |
| 2207   | Layout 1 | `4da52acfa34d`  |
| 2203   | Layout 1 | `4da52acfa34d`  |
| 2196   | Layout 1 | `4da52acfa34d`  |
| 2192   | Layout 1 | `4da52acfa34d`  |
| 2189   | Layout 1 | `4da52acfa34d`  |
| 2183   | Layout 1 | `4da52acfa34d`  |
| 2179   | Layout 1 | `4da52acfa34d`  |
| 2171   | Layout 1 | `4da52acfa34d`  |
| 2163   | Layout 1 | `4da52acfa34d`  |
| 2156   | Layout 1 | `4da52acfa34d`  |
| 2151   | Layout 1 | `4da52acfa34d`  |
| 2147   | Layout 1 | `4da52acfa34d`  |
| 2142   | Layout 1 | `4da52acfa34d`  |
| 2138   | Layout 1 | `4da52acfa34d`  |
| 2134   | Layout 1 | `4da52acfa34d`  |
| 2130   | Layout 1 | `4da52acfa34d`  |
| 2122   | Layout 1 | `4da52acfa34d`  |
| 2107   | Layout 1 | `4da52acfa34d`  |
| 2098   | Layout 1 | `4da52acfa34d`  |
| 2089   | Layout 1 | `4da52acfa34d`  |
| 2081   | Layout 1 | `4da52acfa34d`  |
| 2073   | Layout 1 | `4da52acfa34d`  |
| 2067   | Layout 1 | `4da52acfa34d`  |
| 2063   | Layout 1 | `4da52acfa34d`  |
| 2059   | Layout 1 | `4da52acfa34d`  |
| 2052   | Layout 1 | `4da52acfa34d`  |
| 2044   | Layout 1 | `4da52acfa34d`  |
| 2039   | Layout 1 | `4da52acfa34d`  |
| 2032   | Layout 1 | `4da52acfa34d`  |
| 2025   | Layout 1 | `4da52acfa34d`  |
| 2011   | Layout 1 | `4da52acfa34d`  |
| 2005   | Layout 1 | `4da52acfa34d`  |
| 2000   | Layout 1 | `4da52acfa34d`  |
| 1996   | Layout 1 | `4da52acfa34d`  |
| 1991   | Layout 1 | `4da52acfa34d`  |
| 1985   | Layout 1 | `4da52acfa34d`  |
| 1980   | Layout 1 | `4da52acfa34d`  |
| 1969   | Layout 1 | `4da52acfa34d`  |
| 1964   | Layout 1 | `4da52acfa34d`  |
| 1958   | Layout 1 | `4da52acfa34d`  |
| 1950   | Layout 1 | `4da52acfa34d`  |
| 1945   | Layout 1 | `4da52acfa34d`  |
| 1937   | Layout 1 | `4da52acfa34d`  |
| 1933   | No file  | `4da52acfa34d`  |
| 1927   | No file  | `4da52acfa34d`  |
| 1921   | No file  | `4da52acfa34d`  |
| 1914   | No file  | `4da52acfa34d`  |
| 1908   | No file  | `4da52acfa34d`  |
| 1897   | No file  | `4da52acfa34d`  |
| 1892   | No file  | `4da52acfa34d`  |
| 1886   | No file  | `4da52acfa34d`  |
| 1881   | No file  | `4da52acfa34d`  |
| 1871   | No file  | `4da52acfa34d`  |
| 1866   | No file  | `4da52acfa34d`  |
| 1862   | No file  | `4da52acfa34d`  |
| 1854   | No file  | `4da52acfa34d`  |
| 1846   | No file  | `4da52acfa34d`  |
| 1838   | No file  | `4da52acfa34d`  |
| 1832   | No file  | `4da52acfa34d`  |
| 1826   | No file  | `4da52acfa34d`  |
| 1822   | No file  | `4da52acfa34d`  |
| 1818   | No file  | `4da52acfa34d`  |
| 1804   | No file  | `4da52acfa34d`  |
| 1794   | No file  | `4da52acfa34d`  |
| 1790   | No file  | `4da52acfa34d`  |
| 1784   | No file  | `4da52acfa34d`  |
| 1774   | No file  | `4da52acfa34d`  |
| 1771   | No file  | `4da52acfa34d`  |
| 1762   | No file  | `4da52acfa34d`  |
| 1759   | No file  | `4da52acfa34d`  |
| 1754   | No file  | `4da52acfa34d`  |
| 1749   | No file  | `4da52acfa34d`  |
| 1743   | No file  | `4da52acfa34d`  |
| 1737   | No file  | `4da52acfa34d`  |
| 1731   | No file  | `4da52acfa34d`  |
| 1725   | No file  | `4da52acfa34d`  |
| 1717   | No file  | `4da52acfa34d`  |
| 1710   | No file  | `4da52acfa34d`  |
| 1704   | No file  | `4da52acfa34d`  |
| 1698   | No file  | `4da52acfa34d`  |
| 1690   | No file  | `4da52acfa34d`  |
| 1685   | No file  | `4da52acfa34d`  |
| 1680   | No file  | `4da52acfa34d`  |
| 1674   | No file  | `4da52acfa34d`  |
| 1668   | No file  | `4da52acfa34d`  |
| 1659   | No file  | `4da52acfa34d`  |
| 1649   | No file  | `4da52acfa34d`  |
| 1642   | No file  | `4da52acfa34d`  |
| 1636   | No file  | `4da52acfa34d`  |
| 1628   | No file  | `4da52acfa34d`  |
| 1622   | No file  | `4da52acfa34d`  |
| 1614   | No file  | `4da52acfa34d`  |
| 1608   | No file  | `4da52acfa34d`  |
| 1602   | No file  | `4da52acfa34d`  |
| 1598   | No file  | `4da52acfa34d`  |
| 1594   | No file  | `4da52acfa34d`  |
| 1590   | No file  | `4da52acfa34d`  |
| 1587   | No file  | `4da52acfa34d`  |
| 1584   | No file  | `4da52acfa34d`  |
| 1579   | No file  | `4da52acfa34d`  |
| 1572   | No file  | `4da52acfa34d`  |
| 1565   | No file  | `4da52acfa34d`  |
| 1559   | No file  | `4da52acfa34d`  |
| 1554   | No file  | `4da52acfa34d`  |
| 1547   | No file  | `4da52acfa34d`  |
| 1537   | No file  | `4da52acfa34d`  |
| 1529   | No file  | `4da52acfa34d`  |
| 1524   | No file  | `4da52acfa34d`  |
| 1519   | No file  | `4da52acfa34d`  |
| 1509   | No file  | `4da52acfa34d`  |
| 1506   | No file  | `4da52acfa34d`  |
| 1504   | No file  | `4da52acfa34d`  |
| 1500   | No file  | `4da52acfa34d`  |
| 1493   | No file  | `4da52acfa34d`  |
| 1489   | No file  | `4da52acfa34d`  |
| 1485   | No file  | `4da52acfa34d`  |
| 1481   | No file  | `4da52acfa34d`  |
| 1474   | No file  | `4da52acfa34d`  |
| 1466   | No file  | `4da52acfa34d`  |
| 1462   | No file  | `4da52acfa34d`  |
| 1459   | No file  | `4da52acfa34d`  |
| 1453   | No file  | `4da52acfa34d`  |
| 1450   | No file  | `4da52acfa34d`  |
| 1445   | No file  | `4da52acfa34d`  |
| 1439   | No file  | `4da52acfa34d`  |
| 1433   | No file  | `4da52acfa34d`  |
| 1430   | No file  | `4da52acfa34d`  |
| 1426   | No file  | `4da52acfa34d`  |
| 1421   | No file  | `4da52acfa34d`  |
| 1417   | No file  | `4da52acfa34d`  |
| 1416   | No file  | `4da52acfa34d`  |
| 1409   | No file  | `4da52acfa34d`  |
| 1405   | No file  | `4da52acfa34d`  |
| 1401   | No file  | `4da52acfa34d`  |
| 1396   | No file  | `4da52acfa34d`  |
| 1391   | No file  | `4da52acfa34d`  |
| 1390   | No file  | `4da52acfa34d`  |
| 1386   | No file  | `4da52acfa34d`  |
| 1381   | No file  | `4da52acfa34d`  |
| 1379   | No file  | `4da52acfa34d`  |
| 1372   | No file  | `4da52acfa34d`  |
| 1366   | No file  | `4da52acfa34d`  |
| 1364   | No file  | `4da52acfa34d`  |
| 1363   | No file  | `4da52acfa34d`  |
| 1360   | No file  | `4da52acfa34d`  |
| 1358   | No file  | `4da52acfa34d`  |
| 1355   | No file  | `4da52acfa34d`  |
| 1351   | No file  | `4da52acfa34d`  |
| 1348   | No file  | `4da52acfa34d`  |
| 1346   | No file  | `4da52acfa34d`  |
| 1341   | No file  | `4da52acfa34d`  |
| 1340   | No file  | `4da52acfa34d`  |
| 1338   | No file  | `4da52acfa34d`  |
| 1335   | No file  | `4da52acfa34d`  |
| 1333   | No file  | `4da52acfa34d`  |
| 1329   | No file  | `4da52acfa34d`  |
| 1327   | No file  | `4da52acfa34d`  |
| 1324   | No file  | `4da52acfa34d`  |
| 1321   | No file  | `4da52acfa34d`  |
| 1319   | No file  | `4da52acfa34d`  |
| 1318   | No file  | `4da52acfa34d`  |
| 1316   | No file  | `4da52acfa34d`  |
| 1313   | No file  | `4da52acfa34d`  |
| 1311   | No file  | `4da52acfa34d`  |
| 1309   | No file  | `4da52acfa34d`  |
| 1304   | No file  | `4da52acfa34d`  |
| 1292   | No file  | `4da52acfa34d`  |
| 1286   | No file  | `4da52acfa34d`  |
| 1280   | No file  | `4da52acfa34d`  |
| 1276   | No file  | `4da52acfa34d`  |
| 1267   | No file  | `4da52acfa34d`  |
| 1261   | No file  | `4da52acfa34d`  |
| 1256   | No file  | `4da52acfa34d`  |
| 1250   | No file  | `4da52acfa34d`  |
| 1246   | No file  | `4da52acfa34d`  |
| 1239   | No file  | `4da52acfa34d`  |
| 1230   | No file  | `4da52acfa34d`  |
| 1226   | No file  | `4da52acfa34d`  |
| 1220   | No file  | `4da52acfa34d`  |
| 1217   | No file  | `4da52acfa34d`  |
| 1211   | No file  | `4da52acfa34d`  |
| 1210   | No file  | `4da52acfa34d`  |
| 1208   | No file  | `4da52acfa34d`  |
| 1203   | No file  | `4da52acfa34d`  |
| 1197   | No file  | `4da52acfa34d`  |
| 1194   | No file  | `4da52acfa34d`  |
| 1192   | No file  | `4da52acfa34d`  |
| 1187   | No file  | `4da52acfa34d`  |
| 1183   | No file  | `4da52acfa34d`  |
| 1177   | No file  | `4da52acfa34d`  |
| 1173   | No file  | `4da52acfa34d`  |
| 1167   | No file  | `4da52acfa34d`  |
| 1164   | No file  | `4da52acfa34d`  |
| 1156   | No file  | `4da52acfa34d`  |
| 1149   | No file  | `4da52acfa34d`  |
| 1144   | No file  | `4da52acfa34d`  |
| 1137   | No file  | `4da52acfa34d`  |
| 1132   | No file  | `4da52acfa34d`  |
| 1127   | No file  | `4da52acfa34d`  |
| 1122   | No file  | `4da52acfa34d`  |
| 1118   | No file  | `4da52acfa34d`  |
| 1114   | No file  | `4da52acfa34d`  |
| 1109   | No file  | `4da52acfa34d`  |
| 1102   | No file  | `4da52acfa34d`  |
| 1096   | No file  | `4da52acfa34d`  |
| 1088   | No file  | `4da52acfa34d`  |
| 1081   | No file  | `4da52acfa34d`  |
| 1076   | No file  | `4da52acfa34d`  |
| 1069   | No file  | `4da52acfa34d`  |
| 1064   | No file  | `4da52acfa34d`  |
| 1058   | No file  | `4da52acfa34d`  |
| 1051   | No file  | `4da52acfa34d`  |
| 1044   | No file  | `4da52acfa34d`  |
| 1036   | No file  | `4da52acfa34d`  |
| 1026   | No file  | `4da52acfa34d`  |
| 1016   | No file  | `4da52acfa34d`  |
| 1009   | No file  | `4da52acfa34d`  |
| 1005   | No file  | `4da52acfa34d`  |
| 1000   | No file  | `4da52acfa34d`  |
| 998    | No file  | `4da52acfa34d`  |
| 990    | No file  | `4da52acfa34d`  |
| 979    | No file  | `4da52acfa34d`  |
| 972    | No file  | `4da52acfa34d`  |
| 963    | No file  | `4da52acfa34d`  |
| 955    | No file  | `4da52acfa34d`  |
| 946    | No file  | `4da52acfa34d`  |
| 938    | No file  | `4da52acfa34d`  |
| 927    | No file  | `4da52acfa34d`  |
| 911    | No file  | `4da52acfa34d`  |
| 904    | No file  | `4da52acfa34d`  |
| 899    | No file  | `4da52acfa34d`  |
| 894    | No file  | `4da52acfa34d`  |
| 885    | No file  | `4da52acfa34d`  |
| 879    | No file  | `4da52acfa34d`  |
| 872    | No file  | `4da52acfa34d`  |
| 864    | No file  | `4da52acfa34d`  |
| 855    | No file  | `4da52acfa34d`  |
| 853    | No file  | `4da52acfa34d`  |
| 845    | No file  | `4da52acfa34d`  |
| 837    | No file  | `4da52acfa34d`  |
| 829    | No file  | `4da52acfa34d`  |
| 822    | No file  | `4da52acfa34d`  |
| 814    | No file  | `4da52acfa34d`  |
| 805    | No file  | `4da52acfa34d`  |
| 794    | No file  | `4da52acfa34d`  |
| 787    | No file  | `4da52acfa34d`  |
| 780    | No file  | `4da52acfa34d`  |
| 771    | No file  | `4da52acfa34d`  |
| 760    | No file  | `4da52acfa34d`  |
| 748    | No file  | `4da52acfa34d`  |
| 741    | No file  | `4da52acfa34d`  |
| 736    | No file  | `4da52acfa34d`  |
| 731    | No file  | `4da52acfa34d`  |
| 723    | No file  | `4da52acfa34d`  |
| 711    | No file  | `4da52acfa34d`  |
| 707    | No file  | `4da52acfa34d`  |
| 697    | No file  | `4da52acfa34d`  |
| 689    | No file  | `4da52acfa34d`  |
| 683    | No file  | `4da52acfa34d`  |
| 678    | No file  | `4da52acfa34d`  |
| 670    | No file  | `4da52acfa34d`  |
| 661    | No file  | `4da52acfa34d`  |
| 656    | No file  | `4da52acfa34d`  |
| 652    | No file  | `4da52acfa34d`  |
| 643    | No file  | `4da52acfa34d`  |
| 637    | No file  | `4da52acfa34d`  |
| 630    | No file  | `4da52acfa34d`  |
| 627    | No file  | `4da52acfa34d`  |
| 621    | No file  | `4da52acfa34d`  |
| 617    | No file  | `4da52acfa34d`  |
| 615    | No file  | `4da52acfa34d`  |
| 606    | No file  | `4da52acfa34d`  |
| 599    | No file  | `4da52acfa34d`  |
| 592    | No file  | `4da52acfa34d`  |
| 586    | No file  | `4da52acfa34d`  |
| 577    | No file  | `4da52acfa34d`  |
| 569    | No file  | `4da52acfa34d`  |
| 561    | No file  | `4da52acfa34d`  |
| 554    | No file  | `4da52acfa34d`  |
| 542    | No file  | `4da52acfa34d`  |
| 532    | No file  | `4da52acfa34d`  |
| 531    | No file  | `4da52acfa34d`  |
| 526    | No file  | `4da52acfa34d`  |
| 521    | No file  | `4da52acfa34d`  |
| 517    | No file  | `4da52acfa34d`  |
| 510    | No file  | `4da52acfa34d`  |
| 508    | No file  | `4da52acfa34d`  |
| 504    | No file  | `4da52acfa34d`  |
| 497    | No file  | `4da52acfa34d`  |
| 491    | No file  | `4da52acfa34d`  |
| 485    | No file  | `4da52acfa34d`  |
| 478    | No file  | `4da52acfa34d`  |
| 472    | No file  | `4da52acfa34d`  |
| 466    | No file  | `4da52acfa34d`  |
| 457    | No file  | `4da52acfa34d`  |
| 452    | No file  | `4da52acfa34d`  |
| 449    | No file  | `4da52acfa34d`  |
| 435    | No file  | `4da52acfa34d`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                        |
| --------------------- | -------- | --------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6 |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset              | Type           | Field        | Notes                                     |
| ------------------- | -------------- | ------------ | ----------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                              |
| `+0x04`             | u32            | row_count    | Number of rows                            |
| `+0x08`             | Row[row_count] | rows         | See Row                                   |
| `rows+0x00`         | String Table   | string_table | See String Table                          |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                |

### Row (12 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | character_key | `characterstatic.dbss` key; the handler shows its LOC type 6 name     |
| `+0x04` | u32  | unknown_02    | `3000`, `5000` or `7000` on client 3482                               |
| `+0x08` | u32  | unknown_06    | `4000` to `10000` on client 3482; greater than `unknown_02` on every row |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (10 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | unknown_02 | |
| `+0x06` | u32  | unknown_06 | |

## Rows

Client 3482, in file order.

| `character_key` | Name (LOC type 6)     | `unknown_02` | `unknown_06` |
| --------------- | --------------------- | ------------ | ------------ |
| `21246`         | Black Spirit's Energy | `7000`       | `10000`      |
| `20900`         | Black Spirit's Energy | `5000`       | `8000`       |
| `20899`         | Black Spirit's Energy | `3000`       | `6000`       |
| `20885`         | Test                  | `7000`       | `8000`       |
| `20884`         | Test                  | `5000`       | `6000`       |
| `20883`         | Test                  | `3000`       | `4000`       |

## Field Names

Every key resolves to a LOC type 6 character name, so `character_key`
names the meaning. The file is not in the archives of client 1784, no
sheet or column of a private server's `DataSheets.bexcel` on that client
has `MonsterManager` in its name, and no client Lua on client 3482 names
the file or calls a getter for it. Both values stay unknown.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/world_tables.py`: the
  character key and name per row.

## Open Questions

### What the Two Values Set

Both values are multiples of `1000` and the second is always the larger,
so a range (minimum and maximum) on a `10000` scale would fit, as would two
durations in milliseconds. The three `Black Spirit's Energy` characters and
the three `Test` characters step through the same `unknown_02` values
(`7000`, `5000`, `3000`). Nothing in the client Lua or UI XML reads either
value.
