# `battleroyaletime.bss` Format

## Purpose

When the battle royale (Shadow Arena) is open: per nation the opening hour and
the closing hour of every weekday. An hour over 24 is on the next day. Clients
1774 to 2538 ship the file with no rows, and it is gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records            | Row bytes |
| ------ | -------------- | ---------------------- | ----- | ------------------ | --------- |
| 3      | 1346 and later | `battleroyaletime.bss` | 20    | 1 String Table     | 4         |
| 2      | 1149 to 1341   | `battleroyaletime.bss` | 198   | 14 Day Time, 2 Row | 12        |
| 1      | 1102 to 1144   | `battleroyaletime.bss` | 204   | 14 Day Time, 2 Row | 12        |

| Layout | File                   | Known          | Unknown    |
| ------ | ---------------------- | -------------- | ---------- |
| 3      | `battleroyaletime.bss` | 20 B (100.0%)  | 0 B (0.0%) |
| 2      | `battleroyaletime.bss` | 198 B (100.0%) | 0 B (0.0%) |
| 1      | `battleroyaletime.bss` | 204 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `6f2fba57a328`  |
| 3561   | No file  | `6f2fba57a328`  |
| 3537   | No file  | `6f2fba57a328`  |
| 3483   | No file  | `6f2fba57a328`  |
| 3482   | No file  | `6f2fba57a328`  |
| 3474   | No file  | `6f2fba57a328`  |
| 3473   | No file  | `6f2fba57a328`  |
| 3464   | No file  | `6f2fba57a328`  |
| 3458   | No file  | `6f2fba57a328`  |
| 3454   | No file  | `6f2fba57a328`  |
| 3444   | No file  | `6f2fba57a328`  |
| 3435   | No file  | `6f2fba57a328`  |
| 3426   | No file  | `6f2fba57a328`  |
| 3418   | No file  | `6f2fba57a328`  |
| 3412   | No file  | `6f2fba57a328`  |
| 3402   | No file  | `6f2fba57a328`  |
| 3396   | No file  | `6f2fba57a328`  |
| 3387   | No file  | `6f2fba57a328`  |
| 3381   | No file  | `6f2fba57a328`  |
| 3373   | No file  | `6f2fba57a328`  |
| 3364   | No file  | `6f2fba57a328`  |
| 3356   | No file  | `6f2fba57a328`  |
| 3349   | No file  | `6f2fba57a328`  |
| 3342   | No file  | `6f2fba57a328`  |
| 3335   | No file  | `6f2fba57a328`  |
| 3326   | No file  | `6f2fba57a328`  |
| 3321   | No file  | `6f2fba57a328`  |
| 3314   | No file  | `6f2fba57a328`  |
| 3303   | No file  | `6f2fba57a328`  |
| 3302   | No file  | `6f2fba57a328`  |
| 3293   | No file  | `6f2fba57a328`  |
| 3283   | No file  | `6f2fba57a328`  |
| 3275   | No file  | `6f2fba57a328`  |
| 3267   | No file  | `6f2fba57a328`  |
| 3258   | No file  | `6f2fba57a328`  |
| 3251   | No file  | `6f2fba57a328`  |
| 3242   | No file  | `6f2fba57a328`  |
| 3235   | No file  | `6f2fba57a328`  |
| 3229   | No file  | `6f2fba57a328`  |
| 3212   | No file  | `6f2fba57a328`  |
| 3203   | No file  | `6f2fba57a328`  |
| 3193   | No file  | `6f2fba57a328`  |
| 3186   | No file  | `6f2fba57a328`  |
| 3177   | No file  | `6f2fba57a328`  |
| 3169   | No file  | `6f2fba57a328`  |
| 3158   | No file  | `6f2fba57a328`  |
| 3151   | No file  | `6f2fba57a328`  |
| 3144   | No file  | `6f2fba57a328`  |
| 3133   | No file  | `6f2fba57a328`  |
| 3125   | No file  | `6f2fba57a328`  |
| 3118   | No file  | `6f2fba57a328`  |
| 3111   | No file  | `6f2fba57a328`  |
| 3103   | No file  | `6f2fba57a328`  |
| 3095   | No file  | `6f2fba57a328`  |
| 3086   | No file  | `6f2fba57a328`  |
| 3072   | No file  | `6f2fba57a328`  |
| 3062   | No file  | `6f2fba57a328`  |
| 3052   | No file  | `6f2fba57a328`  |
| 3045   | No file  | `6f2fba57a328`  |
| 3037   | No file  | `6f2fba57a328`  |
| 3030   | No file  | `6f2fba57a328`  |
| 3021   | No file  | `6f2fba57a328`  |
| 3012   | No file  | `6f2fba57a328`  |
| 3002   | No file  | `6f2fba57a328`  |
| 2995   | No file  | `6f2fba57a328`  |
| 2987   | No file  | `6f2fba57a328`  |
| 2978   | No file  | `6f2fba57a328`  |
| 2970   | No file  | `6f2fba57a328`  |
| 2959   | No file  | `6f2fba57a328`  |
| 2951   | No file  | `6f2fba57a328`  |
| 2942   | No file  | `6f2fba57a328`  |
| 2935   | No file  | `6f2fba57a328`  |
| 2932   | No file  | `6f2fba57a328`  |
| 2923   | No file  | `6f2fba57a328`  |
| 2919   | No file  | `6f2fba57a328`  |
| 2907   | No file  | `6f2fba57a328`  |
| 2900   | No file  | `6f2fba57a328`  |
| 2891   | No file  | `6f2fba57a328`  |
| 2882   | No file  | `6f2fba57a328`  |
| 2872   | No file  | `6f2fba57a328`  |
| 2863   | No file  | `6f2fba57a328`  |
| 2855   | No file  | `6f2fba57a328`  |
| 2849   | No file  | `6f2fba57a328`  |
| 2844   | No file  | `6f2fba57a328`  |
| 2834   | No file  | `6f2fba57a328`  |
| 2825   | No file  | `6f2fba57a328`  |
| 2819   | No file  | `6f2fba57a328`  |
| 2811   | No file  | `6f2fba57a328`  |
| 2803   | No file  | `6f2fba57a328`  |
| 2794   | No file  | `6f2fba57a328`  |
| 2783   | No file  | `6f2fba57a328`  |
| 2774   | No file  | `6f2fba57a328`  |
| 2765   | No file  | `6f2fba57a328`  |
| 2756   | No file  | `6f2fba57a328`  |
| 2750   | No file  | `6f2fba57a328`  |
| 2743   | No file  | `6f2fba57a328`  |
| 2736   | No file  | `6f2fba57a328`  |
| 2726   | No file  | `6f2fba57a328`  |
| 2717   | No file  | `6f2fba57a328`  |
| 2709   | No file  | `6f2fba57a328`  |
| 2703   | No file  | `6f2fba57a328`  |
| 2695   | No file  | `6f2fba57a328`  |
| 2684   | No file  | `6f2fba57a328`  |
| 2672   | No file  | `6f2fba57a328`  |
| 2665   | No file  | `6f2fba57a328`  |
| 2657   | No file  | `6f2fba57a328`  |
| 2649   | No file  | `6f2fba57a328`  |
| 2644   | No file  | `6f2fba57a328`  |
| 2637   | No file  | `6f2fba57a328`  |
| 2629   | No file  | `6f2fba57a328`  |
| 2619   | No file  | `6f2fba57a328`  |
| 2612   | No file  | `6f2fba57a328`  |
| 2606   | No file  | `6f2fba57a328`  |
| 2602   | No file  | `6f2fba57a328`  |
| 2601   | No file  | `6f2fba57a328`  |
| 2592   | No file  | `6f2fba57a328`  |
| 2583   | No file  | `6f2fba57a328`  |
| 2575   | No file  | `6f2fba57a328`  |
| 2567   | No file  | `6f2fba57a328`  |
| 2560   | No file  | `6f2fba57a328`  |
| 2553   | No file  | `6f2fba57a328`  |
| 2545   | No file  | `6f2fba57a328`  |
| 2538   | Layout 3 | `6f2fba57a328`  |
| 2529   | Layout 3 | `6f2fba57a328`  |
| 2519   | Layout 3 | `6f2fba57a328`  |
| 2513   | Layout 3 | `6f2fba57a328`  |
| 2510   | Layout 3 | `6f2fba57a328`  |
| 2507   | Layout 3 | `6f2fba57a328`  |
| 2503   | Layout 3 | `6f2fba57a328`  |
| 2498   | Layout 3 | `6f2fba57a328`  |
| 2492   | Layout 3 | `6f2fba57a328`  |
| 2487   | Layout 3 | `6f2fba57a328`  |
| 2480   | Layout 3 | `6f2fba57a328`  |
| 2474   | Layout 3 | `6f2fba57a328`  |
| 2468   | Layout 3 | `6f2fba57a328`  |
| 2460   | Layout 3 | `6f2fba57a328`  |
| 2453   | Layout 3 | `6f2fba57a328`  |
| 2444   | Layout 3 | `6f2fba57a328`  |
| 2438   | Layout 3 | `6f2fba57a328`  |
| 2434   | Layout 3 | `6f2fba57a328`  |
| 2429   | Layout 3 | `6f2fba57a328`  |
| 2421   | Layout 3 | `6f2fba57a328`  |
| 2414   | Layout 3 | `6f2fba57a328`  |
| 2407   | Layout 3 | `6f2fba57a328`  |
| 2401   | Layout 3 | `6f2fba57a328`  |
| 2397   | Layout 3 | `6f2fba57a328`  |
| 2393   | Layout 3 | `6f2fba57a328`  |
| 2384   | Layout 3 | `6f2fba57a328`  |
| 2378   | Layout 3 | `6f2fba57a328`  |
| 2372   | Layout 3 | `6f2fba57a328`  |
| 2358   | Layout 3 | `6f2fba57a328`  |
| 2352   | Layout 3 | `6f2fba57a328`  |
| 2347   | Layout 3 | `6f2fba57a328`  |
| 2343   | Layout 3 | `6f2fba57a328`  |
| 2335   | Layout 3 | `6f2fba57a328`  |
| 2327   | Layout 3 | `6f2fba57a328`  |
| 2324   | Layout 3 | `6f2fba57a328`  |
| 2319   | Layout 3 | `6f2fba57a328`  |
| 2313   | Layout 3 | `6f2fba57a328`  |
| 2308   | Layout 3 | `6f2fba57a328`  |
| 2302   | Layout 3 | `6f2fba57a328`  |
| 2295   | Layout 3 | `6f2fba57a328`  |
| 2290   | Layout 3 | `6f2fba57a328`  |
| 2284   | Layout 3 | `6f2fba57a328`  |
| 2276   | Layout 3 | `6f2fba57a328`  |
| 2269   | Layout 3 | `6f2fba57a328`  |
| 2259   | Layout 3 | `6f2fba57a328`  |
| 2250   | Layout 3 | `6f2fba57a328`  |
| 2243   | Layout 3 | `6f2fba57a328`  |
| 2235   | Layout 3 | `6f2fba57a328`  |
| 2229   | Layout 3 | `6f2fba57a328`  |
| 2224   | Layout 3 | `6f2fba57a328`  |
| 2218   | Layout 3 | `6f2fba57a328`  |
| 2215   | Layout 3 | `6f2fba57a328`  |
| 2207   | Layout 3 | `6f2fba57a328`  |
| 2203   | Layout 3 | `6f2fba57a328`  |
| 2196   | Layout 3 | `6f2fba57a328`  |
| 2192   | Layout 3 | `6f2fba57a328`  |
| 2189   | Layout 3 | `6f2fba57a328`  |
| 2183   | Layout 3 | `6f2fba57a328`  |
| 2179   | Layout 3 | `6f2fba57a328`  |
| 2171   | Layout 3 | `6f2fba57a328`  |
| 2163   | Layout 3 | `6f2fba57a328`  |
| 2156   | Layout 3 | `6f2fba57a328`  |
| 2151   | Layout 3 | `6f2fba57a328`  |
| 2147   | Layout 3 | `6f2fba57a328`  |
| 2142   | Layout 3 | `6f2fba57a328`  |
| 2138   | Layout 3 | `6f2fba57a328`  |
| 2134   | Layout 3 | `6f2fba57a328`  |
| 2130   | Layout 3 | `6f2fba57a328`  |
| 2122   | Layout 3 | `6f2fba57a328`  |
| 2107   | Layout 3 | `6f2fba57a328`  |
| 2098   | Layout 3 | `6f2fba57a328`  |
| 2089   | Layout 3 | `6f2fba57a328`  |
| 2081   | Layout 3 | `6f2fba57a328`  |
| 2073   | Layout 3 | `6f2fba57a328`  |
| 2067   | Layout 3 | `6f2fba57a328`  |
| 2063   | Layout 3 | `6f2fba57a328`  |
| 2059   | Layout 3 | `6f2fba57a328`  |
| 2052   | Layout 3 | `6f2fba57a328`  |
| 2044   | Layout 3 | `6f2fba57a328`  |
| 2039   | Layout 3 | `6f2fba57a328`  |
| 2032   | Layout 3 | `6f2fba57a328`  |
| 2025   | Layout 3 | `6f2fba57a328`  |
| 2011   | Layout 3 | `6f2fba57a328`  |
| 2005   | Layout 3 | `6f2fba57a328`  |
| 2000   | Layout 3 | `6f2fba57a328`  |
| 1996   | Layout 3 | `6f2fba57a328`  |
| 1991   | Layout 3 | `6f2fba57a328`  |
| 1985   | Layout 3 | `6f2fba57a328`  |
| 1980   | Layout 3 | `6f2fba57a328`  |
| 1969   | Layout 3 | `6f2fba57a328`  |
| 1964   | Layout 3 | `6f2fba57a328`  |
| 1958   | Layout 3 | `6f2fba57a328`  |
| 1950   | Layout 3 | `6f2fba57a328`  |
| 1945   | Layout 3 | `6f2fba57a328`  |
| 1937   | Layout 3 | `6f2fba57a328`  |
| 1933   | Layout 3 | `6f2fba57a328`  |
| 1927   | Layout 3 | `6f2fba57a328`  |
| 1921   | Layout 3 | `6f2fba57a328`  |
| 1914   | Layout 3 | `6f2fba57a328`  |
| 1908   | Layout 3 | `6f2fba57a328`  |
| 1897   | Layout 3 | `6f2fba57a328`  |
| 1892   | Layout 3 | `6f2fba57a328`  |
| 1886   | Layout 3 | `6f2fba57a328`  |
| 1881   | Layout 3 | `6f2fba57a328`  |
| 1871   | Layout 3 | `6f2fba57a328`  |
| 1866   | Layout 3 | `6f2fba57a328`  |
| 1862   | Layout 3 | `6f2fba57a328`  |
| 1854   | Layout 3 | `6f2fba57a328`  |
| 1846   | Layout 3 | `6f2fba57a328`  |
| 1838   | Layout 3 | `6f2fba57a328`  |
| 1832   | Layout 3 | `6f2fba57a328`  |
| 1826   | Layout 3 | `6f2fba57a328`  |
| 1822   | Layout 3 | `6f2fba57a328`  |
| 1818   | Layout 3 | `6f2fba57a328`  |
| 1804   | Layout 3 | `6f2fba57a328`  |
| 1794   | Layout 3 | `6f2fba57a328`  |
| 1790   | Layout 3 | `6f2fba57a328`  |
| 1784   | Layout 3 | `6f2fba57a328`  |
| 1774   | Layout 3 | `6f2fba57a328`  |
| 1771   | Layout 3 | `6f2fba57a328`  |
| 1762   | Layout 3 | `6f2fba57a328`  |
| 1759   | Layout 3 | `6f2fba57a328`  |
| 1754   | Layout 3 | `6f2fba57a328`  |
| 1749   | Layout 3 | `6f2fba57a328`  |
| 1743   | Layout 3 | `6f2fba57a328`  |
| 1737   | Layout 3 | `6f2fba57a328`  |
| 1731   | Layout 3 | `6f2fba57a328`  |
| 1725   | Layout 3 | `6f2fba57a328`  |
| 1717   | Layout 3 | `6f2fba57a328`  |
| 1710   | Layout 3 | `6f2fba57a328`  |
| 1704   | Layout 3 | `6f2fba57a328`  |
| 1698   | Layout 3 | `6f2fba57a328`  |
| 1690   | Layout 3 | `6f2fba57a328`  |
| 1685   | Layout 3 | `6f2fba57a328`  |
| 1680   | Layout 3 | `6f2fba57a328`  |
| 1674   | Layout 3 | `6f2fba57a328`  |
| 1668   | Layout 3 | `6f2fba57a328`  |
| 1659   | Layout 3 | `6f2fba57a328`  |
| 1649   | Layout 3 | `6f2fba57a328`  |
| 1642   | Layout 3 | `6f2fba57a328`  |
| 1636   | Layout 3 | `6f2fba57a328`  |
| 1628   | Layout 3 | `6f2fba57a328`  |
| 1622   | Layout 3 | `6f2fba57a328`  |
| 1614   | Layout 3 | `6f2fba57a328`  |
| 1608   | Layout 3 | `6f2fba57a328`  |
| 1602   | Layout 3 | `6f2fba57a328`  |
| 1598   | Layout 3 | `6f2fba57a328`  |
| 1594   | Layout 3 | `6f2fba57a328`  |
| 1590   | Layout 3 | `6f2fba57a328`  |
| 1587   | Layout 3 | `6f2fba57a328`  |
| 1584   | Layout 3 | `6f2fba57a328`  |
| 1579   | Layout 3 | `6f2fba57a328`  |
| 1572   | Layout 3 | `6f2fba57a328`  |
| 1565   | Layout 3 | `6f2fba57a328`  |
| 1559   | Layout 3 | `6f2fba57a328`  |
| 1554   | Layout 3 | `6f2fba57a328`  |
| 1547   | Layout 3 | `6f2fba57a328`  |
| 1537   | Layout 3 | `6f2fba57a328`  |
| 1529   | Layout 3 | `6f2fba57a328`  |
| 1524   | Layout 3 | `6f2fba57a328`  |
| 1519   | Layout 3 | `6f2fba57a328`  |
| 1509   | Layout 3 | `6f2fba57a328`  |
| 1506   | Layout 3 | `6f2fba57a328`  |
| 1504   | Layout 3 | `6f2fba57a328`  |
| 1500   | Layout 3 | `6f2fba57a328`  |
| 1493   | Layout 3 | `6f2fba57a328`  |
| 1489   | Layout 3 | `6f2fba57a328`  |
| 1485   | Layout 3 | `6f2fba57a328`  |
| 1481   | Layout 3 | `6f2fba57a328`  |
| 1474   | Layout 3 | `6f2fba57a328`  |
| 1466   | Layout 3 | `6f2fba57a328`  |
| 1462   | Layout 3 | `6f2fba57a328`  |
| 1459   | Layout 3 | `6f2fba57a328`  |
| 1453   | Layout 3 | `6f2fba57a328`  |
| 1450   | Layout 3 | `6f2fba57a328`  |
| 1445   | Layout 3 | `6f2fba57a328`  |
| 1439   | Layout 3 | `6f2fba57a328`  |
| 1433   | Layout 3 | `6f2fba57a328`  |
| 1430   | Layout 3 | `6f2fba57a328`  |
| 1426   | Layout 3 | `6f2fba57a328`  |
| 1421   | Layout 3 | `6f2fba57a328`  |
| 1417   | Layout 3 | `6f2fba57a328`  |
| 1416   | Layout 3 | `6f2fba57a328`  |
| 1409   | Layout 3 | `6f2fba57a328`  |
| 1405   | Layout 3 | `6f2fba57a328`  |
| 1401   | Layout 3 | `6f2fba57a328`  |
| 1396   | Layout 3 | `6f2fba57a328`  |
| 1391   | Layout 3 | `6f2fba57a328`  |
| 1390   | Layout 3 | `6f2fba57a328`  |
| 1386   | Layout 3 | `6f2fba57a328`  |
| 1381   | Layout 3 | `6f2fba57a328`  |
| 1379   | Layout 3 | `6f2fba57a328`  |
| 1372   | Layout 3 | `6f2fba57a328`  |
| 1366   | Layout 3 | `6f2fba57a328`  |
| 1364   | Layout 3 | `6f2fba57a328`  |
| 1363   | Layout 3 | `6f2fba57a328`  |
| 1360   | Layout 3 | `6f2fba57a328`  |
| 1358   | Layout 3 | `6f2fba57a328`  |
| 1355   | Layout 3 | `6f2fba57a328`  |
| 1351   | Layout 3 | `6f2fba57a328`  |
| 1348   | Layout 3 | `6f2fba57a328`  |
| 1346   | Layout 3 | `6f2fba57a328`  |
| 1341   | Layout 2 | `6f2fba57a328`  |
| 1340   | Layout 2 | `6f2fba57a328`  |
| 1338   | Layout 2 | `6f2fba57a328`  |
| 1335   | Layout 2 | `6f2fba57a328`  |
| 1333   | Layout 2 | `6f2fba57a328`  |
| 1329   | Layout 2 | `6f2fba57a328`  |
| 1327   | Layout 2 | `6f2fba57a328`  |
| 1324   | Layout 2 | `6f2fba57a328`  |
| 1321   | Layout 2 | `6f2fba57a328`  |
| 1319   | Layout 2 | `6f2fba57a328`  |
| 1318   | Layout 2 | `6f2fba57a328`  |
| 1316   | Layout 2 | `6f2fba57a328`  |
| 1313   | Layout 2 | `6f2fba57a328`  |
| 1311   | Layout 2 | `6f2fba57a328`  |
| 1309   | Layout 2 | `6f2fba57a328`  |
| 1304   | Layout 2 | `6f2fba57a328`  |
| 1292   | Layout 2 | `6f2fba57a328`  |
| 1286   | Layout 2 | `6f2fba57a328`  |
| 1280   | Layout 2 | `6f2fba57a328`  |
| 1276   | Layout 2 | `6f2fba57a328`  |
| 1267   | Layout 2 | `6f2fba57a328`  |
| 1261   | Layout 2 | `6f2fba57a328`  |
| 1256   | Layout 2 | `6f2fba57a328`  |
| 1250   | Layout 2 | `6f2fba57a328`  |
| 1246   | Layout 2 | `6f2fba57a328`  |
| 1239   | Layout 2 | `6f2fba57a328`  |
| 1230   | Layout 2 | `6f2fba57a328`  |
| 1226   | Layout 2 | `6f2fba57a328`  |
| 1220   | Layout 2 | `6f2fba57a328`  |
| 1217   | Layout 2 | `6f2fba57a328`  |
| 1211   | Layout 2 | `6f2fba57a328`  |
| 1210   | Layout 2 | `6f2fba57a328`  |
| 1208   | Layout 2 | `6f2fba57a328`  |
| 1203   | Layout 2 | `6f2fba57a328`  |
| 1197   | Layout 2 | `6f2fba57a328`  |
| 1194   | Layout 2 | `6f2fba57a328`  |
| 1192   | Layout 2 | `6f2fba57a328`  |
| 1187   | Layout 2 | `6f2fba57a328`  |
| 1183   | Layout 2 | `6f2fba57a328`  |
| 1177   | Layout 2 | `6f2fba57a328`  |
| 1173   | Layout 2 | `6f2fba57a328`  |
| 1167   | Layout 2 | `6f2fba57a328`  |
| 1164   | Layout 2 | `6f2fba57a328`  |
| 1156   | Layout 2 | `6f2fba57a328`  |
| 1149   | Layout 2 | `6f2fba57a328`  |
| 1144   | Layout 1 | `6f2fba57a328`  |
| 1137   | Layout 1 | `6f2fba57a328`  |
| 1132   | Layout 1 | `6f2fba57a328`  |
| 1127   | Layout 1 | `6f2fba57a328`  |
| 1122   | Layout 1 | `6f2fba57a328`  |
| 1118   | Layout 1 | `6f2fba57a328`  |
| 1114   | Layout 1 | `6f2fba57a328`  |
| 1109   | Layout 1 | `6f2fba57a328`  |
| 1102   | Layout 1 | `6f2fba57a328`  |
| 1096   | No file  | `6f2fba57a328`  |
| 1088   | No file  | `6f2fba57a328`  |
| 1081   | No file  | `6f2fba57a328`  |
| 1076   | No file  | `6f2fba57a328`  |
| 1069   | No file  | `6f2fba57a328`  |
| 1064   | No file  | `6f2fba57a328`  |
| 1058   | No file  | `6f2fba57a328`  |
| 1051   | No file  | `6f2fba57a328`  |
| 1044   | No file  | `6f2fba57a328`  |
| 1036   | No file  | `6f2fba57a328`  |
| 1026   | No file  | `6f2fba57a328`  |
| 1016   | No file  | `6f2fba57a328`  |
| 1009   | No file  | `6f2fba57a328`  |
| 1005   | No file  | `6f2fba57a328`  |
| 1000   | No file  | `6f2fba57a328`  |
| 998    | No file  | `6f2fba57a328`  |
| 990    | No file  | `6f2fba57a328`  |
| 979    | No file  | `6f2fba57a328`  |
| 972    | No file  | `6f2fba57a328`  |
| 963    | No file  | `6f2fba57a328`  |
| 955    | No file  | `6f2fba57a328`  |
| 946    | No file  | `6f2fba57a328`  |
| 938    | No file  | `6f2fba57a328`  |
| 927    | No file  | `6f2fba57a328`  |
| 911    | No file  | `6f2fba57a328`  |
| 904    | No file  | `6f2fba57a328`  |
| 899    | No file  | `6f2fba57a328`  |
| 894    | No file  | `6f2fba57a328`  |
| 885    | No file  | `6f2fba57a328`  |
| 879    | No file  | `6f2fba57a328`  |
| 872    | No file  | `6f2fba57a328`  |
| 864    | No file  | `6f2fba57a328`  |
| 855    | No file  | `6f2fba57a328`  |
| 853    | No file  | `6f2fba57a328`  |
| 845    | No file  | `6f2fba57a328`  |
| 837    | No file  | `6f2fba57a328`  |
| 829    | No file  | `6f2fba57a328`  |
| 822    | No file  | `6f2fba57a328`  |
| 814    | No file  | `6f2fba57a328`  |
| 805    | No file  | `6f2fba57a328`  |
| 794    | No file  | `6f2fba57a328`  |
| 787    | No file  | `6f2fba57a328`  |
| 780    | No file  | `6f2fba57a328`  |
| 771    | No file  | `6f2fba57a328`  |
| 760    | No file  | `6f2fba57a328`  |
| 748    | No file  | `6f2fba57a328`  |
| 741    | No file  | `6f2fba57a328`  |
| 736    | No file  | `6f2fba57a328`  |
| 731    | No file  | `6f2fba57a328`  |
| 723    | No file  | `6f2fba57a328`  |
| 711    | No file  | `6f2fba57a328`  |
| 707    | No file  | `6f2fba57a328`  |
| 697    | No file  | `6f2fba57a328`  |
| 689    | No file  | `6f2fba57a328`  |
| 683    | No file  | `6f2fba57a328`  |
| 678    | No file  | `6f2fba57a328`  |
| 670    | No file  | `6f2fba57a328`  |
| 661    | No file  | `6f2fba57a328`  |
| 656    | No file  | `6f2fba57a328`  |
| 652    | No file  | `6f2fba57a328`  |
| 643    | No file  | `6f2fba57a328`  |
| 637    | No file  | `6f2fba57a328`  |
| 630    | No file  | `6f2fba57a328`  |
| 627    | No file  | `6f2fba57a328`  |
| 621    | No file  | `6f2fba57a328`  |
| 617    | No file  | `6f2fba57a328`  |
| 615    | No file  | `6f2fba57a328`  |
| 606    | No file  | `6f2fba57a328`  |
| 599    | No file  | `6f2fba57a328`  |
| 592    | No file  | `6f2fba57a328`  |
| 586    | No file  | `6f2fba57a328`  |
| 577    | No file  | `6f2fba57a328`  |
| 569    | No file  | `6f2fba57a328`  |
| 561    | No file  | `6f2fba57a328`  |
| 554    | No file  | `6f2fba57a328`  |
| 542    | No file  | `6f2fba57a328`  |
| 532    | No file  | `6f2fba57a328`  |
| 531    | No file  | `6f2fba57a328`  |
| 526    | No file  | `6f2fba57a328`  |
| 521    | No file  | `6f2fba57a328`  |
| 517    | No file  | `6f2fba57a328`  |
| 510    | No file  | `6f2fba57a328`  |
| 508    | No file  | `6f2fba57a328`  |
| 504    | No file  | `6f2fba57a328`  |
| 497    | No file  | `6f2fba57a328`  |
| 491    | No file  | `6f2fba57a328`  |
| 485    | No file  | `6f2fba57a328`  |
| 478    | No file  | `6f2fba57a328`  |
| 472    | No file  | `6f2fba57a328`  |
| 466    | No file  | `6f2fba57a328`  |
| 457    | No file  | `6f2fba57a328`  |
| 452    | No file  | `6f2fba57a328`  |
| 449    | No file  | `6f2fba57a328`  |
| 435    | No file  | `6f2fba57a328`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field        | Notes                                                       |
| ------------------- | -------------- | ------------ | ----------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                |
| `+0x04`             | u32            | row_count    | Number of rows: `2` up to client 1771, `0` from client 1774 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                     |
| `rows+0x00`         | String Table   | string_table | See String Table                                            |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends               |
| `string_table+0x04` | u32            | zero         | Always `0`                                                  |

### Row (variable: 5 bytes + day times)

| Offset  | Type                     | Field          | Notes                              |
| ------- | ------------------------ | -------------- | ---------------------------------- |
| `+0x00` | u8                       | nation_type    | `PA_GAME_NATION_TYPE`: `0` and `1` |
| `+0x01` | u32                      | day_time_count | `7` in every row                   |
| `+0x05` | Day Time[day_time_count] | day_times      | One per weekday, see Day Time      |

### Day Time (9 bytes)

| Offset  | Type | Field      | Notes                                                                          |
| ------- | ---- | ---------- | ------------------------------------------------------------------------------ |
| `+0x00` | u8   | day        | The position of the weekday column, `0` (`SundayTime`) to `6` (`SaturdayTime`) |
| `+0x01` | i32  | start_hour | First number of the column: `22` on Monday for nation `0`                      |
| `+0x05` | i32  | end_hour   | Second number: `31` on Monday for nation `0`, which is 07:00 on Tuesday        |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 2

The day is a u32.

### Day Time (12 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u32  | day        |       |
| `+0x04` | i32  | start_hour |       |
| `+0x08` | i32  | end_hour   |       |

## Layout 1

The nation is a u32 too.

### Row (variable: 8 bytes + day times)

| Offset  | Type                     | Field          | Notes |
| ------- | ------------------------ | -------------- | ----- |
| `+0x00` | u32                      | nation_type    |       |
| `+0x04` | u32                      | day_time_count |       |
| `+0x08` | Day Time[day_time_count] | day_times      |       |

## Field Names

The names are the columns of the `BattleRoyaleTime_Table` sheet of the
version 1784 server datasheets, which has one column per weekday
(`SundayTime` to `SaturdayTime`), each two hours. The rows of client 1771
equal the sheet's rows of service type `12` for the nations `0` and `1`.

## Notes

- Clients 1102 to 1144 ship the file as `#na#battleroyaletime.bss`.
- A file with no rows fits every layout. The doc check and the parser read it
  with Layout 3.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_bss/pabr_values/battleroyale_tables.py`.
