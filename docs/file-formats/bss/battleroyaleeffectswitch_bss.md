# `battleroyaleeffectswitch.bss` Format

## Purpose

How a battle royale (Shadow Arena) player looks from a number of battle points
on: the effects switched on and the colour of the name. Clients 1774 to 2538
ship the file with no rows, and it is gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes | Records                | Row bytes |
| ------ | -------------- | ------------------------------ | ----- | ---------------------- | --------- |
| 3      | 1430 and later | `battleroyaleeffectswitch.bss` | 20    | 1 String Table         | 4         |
| 2      | 1261 to 1426   | `battleroyaleeffectswitch.bss` | 377   | 8 Effect Switch, 4 Row | 8         |
| 1      | 1167 to 1256   | `battleroyaleeffectswitch.bss` | 308   | 8 Effect Switch, 4 Row | 8         |

| Layout | File                           | Known          | Unknown    |
| ------ | ------------------------------ | -------------- | ---------- |
| 3      | `battleroyaleeffectswitch.bss` | 20 B (100.0%)  | 0 B (0.0%) |
| 2      | `battleroyaleeffectswitch.bss` | 377 B (100.0%) | 0 B (0.0%) |
| 1      | `battleroyaleeffectswitch.bss` | 308 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `b7877bf8dc36`  |
| 3561   | No file  | `b7877bf8dc36`  |
| 3537   | No file  | `b7877bf8dc36`  |
| 3483   | No file  | `b7877bf8dc36`  |
| 3482   | No file  | `b7877bf8dc36`  |
| 3474   | No file  | `b7877bf8dc36`  |
| 3473   | No file  | `b7877bf8dc36`  |
| 3464   | No file  | `b7877bf8dc36`  |
| 3458   | No file  | `b7877bf8dc36`  |
| 3454   | No file  | `b7877bf8dc36`  |
| 3444   | No file  | `b7877bf8dc36`  |
| 3435   | No file  | `b7877bf8dc36`  |
| 3426   | No file  | `b7877bf8dc36`  |
| 3418   | No file  | `b7877bf8dc36`  |
| 3412   | No file  | `b7877bf8dc36`  |
| 3402   | No file  | `b7877bf8dc36`  |
| 3396   | No file  | `b7877bf8dc36`  |
| 3387   | No file  | `b7877bf8dc36`  |
| 3381   | No file  | `b7877bf8dc36`  |
| 3373   | No file  | `b7877bf8dc36`  |
| 3364   | No file  | `b7877bf8dc36`  |
| 3356   | No file  | `b7877bf8dc36`  |
| 3349   | No file  | `b7877bf8dc36`  |
| 3342   | No file  | `b7877bf8dc36`  |
| 3335   | No file  | `b7877bf8dc36`  |
| 3326   | No file  | `b7877bf8dc36`  |
| 3321   | No file  | `b7877bf8dc36`  |
| 3314   | No file  | `b7877bf8dc36`  |
| 3303   | No file  | `b7877bf8dc36`  |
| 3302   | No file  | `b7877bf8dc36`  |
| 3293   | No file  | `b7877bf8dc36`  |
| 3283   | No file  | `b7877bf8dc36`  |
| 3275   | No file  | `b7877bf8dc36`  |
| 3267   | No file  | `b7877bf8dc36`  |
| 3258   | No file  | `b7877bf8dc36`  |
| 3251   | No file  | `b7877bf8dc36`  |
| 3242   | No file  | `b7877bf8dc36`  |
| 3235   | No file  | `b7877bf8dc36`  |
| 3229   | No file  | `b7877bf8dc36`  |
| 3212   | No file  | `b7877bf8dc36`  |
| 3203   | No file  | `b7877bf8dc36`  |
| 3193   | No file  | `b7877bf8dc36`  |
| 3186   | No file  | `b7877bf8dc36`  |
| 3177   | No file  | `b7877bf8dc36`  |
| 3169   | No file  | `b7877bf8dc36`  |
| 3158   | No file  | `b7877bf8dc36`  |
| 3151   | No file  | `b7877bf8dc36`  |
| 3144   | No file  | `b7877bf8dc36`  |
| 3133   | No file  | `b7877bf8dc36`  |
| 3125   | No file  | `b7877bf8dc36`  |
| 3118   | No file  | `b7877bf8dc36`  |
| 3111   | No file  | `b7877bf8dc36`  |
| 3103   | No file  | `b7877bf8dc36`  |
| 3095   | No file  | `b7877bf8dc36`  |
| 3086   | No file  | `b7877bf8dc36`  |
| 3072   | No file  | `b7877bf8dc36`  |
| 3062   | No file  | `b7877bf8dc36`  |
| 3052   | No file  | `b7877bf8dc36`  |
| 3045   | No file  | `b7877bf8dc36`  |
| 3037   | No file  | `b7877bf8dc36`  |
| 3030   | No file  | `b7877bf8dc36`  |
| 3021   | No file  | `b7877bf8dc36`  |
| 3012   | No file  | `b7877bf8dc36`  |
| 3002   | No file  | `b7877bf8dc36`  |
| 2995   | No file  | `b7877bf8dc36`  |
| 2987   | No file  | `b7877bf8dc36`  |
| 2978   | No file  | `b7877bf8dc36`  |
| 2970   | No file  | `b7877bf8dc36`  |
| 2959   | No file  | `b7877bf8dc36`  |
| 2951   | No file  | `b7877bf8dc36`  |
| 2942   | No file  | `b7877bf8dc36`  |
| 2935   | No file  | `b7877bf8dc36`  |
| 2932   | No file  | `b7877bf8dc36`  |
| 2923   | No file  | `b7877bf8dc36`  |
| 2919   | No file  | `b7877bf8dc36`  |
| 2907   | No file  | `b7877bf8dc36`  |
| 2900   | No file  | `b7877bf8dc36`  |
| 2891   | No file  | `b7877bf8dc36`  |
| 2882   | No file  | `b7877bf8dc36`  |
| 2872   | No file  | `b7877bf8dc36`  |
| 2863   | No file  | `b7877bf8dc36`  |
| 2855   | No file  | `b7877bf8dc36`  |
| 2849   | No file  | `b7877bf8dc36`  |
| 2844   | No file  | `b7877bf8dc36`  |
| 2834   | No file  | `b7877bf8dc36`  |
| 2825   | No file  | `b7877bf8dc36`  |
| 2819   | No file  | `b7877bf8dc36`  |
| 2811   | No file  | `b7877bf8dc36`  |
| 2803   | No file  | `b7877bf8dc36`  |
| 2794   | No file  | `b7877bf8dc36`  |
| 2783   | No file  | `b7877bf8dc36`  |
| 2774   | No file  | `b7877bf8dc36`  |
| 2765   | No file  | `b7877bf8dc36`  |
| 2756   | No file  | `b7877bf8dc36`  |
| 2750   | No file  | `b7877bf8dc36`  |
| 2743   | No file  | `b7877bf8dc36`  |
| 2736   | No file  | `b7877bf8dc36`  |
| 2726   | No file  | `b7877bf8dc36`  |
| 2717   | No file  | `b7877bf8dc36`  |
| 2709   | No file  | `b7877bf8dc36`  |
| 2703   | No file  | `b7877bf8dc36`  |
| 2695   | No file  | `b7877bf8dc36`  |
| 2684   | No file  | `b7877bf8dc36`  |
| 2672   | No file  | `b7877bf8dc36`  |
| 2665   | No file  | `b7877bf8dc36`  |
| 2657   | No file  | `b7877bf8dc36`  |
| 2649   | No file  | `b7877bf8dc36`  |
| 2644   | No file  | `b7877bf8dc36`  |
| 2637   | No file  | `b7877bf8dc36`  |
| 2629   | No file  | `b7877bf8dc36`  |
| 2619   | No file  | `b7877bf8dc36`  |
| 2612   | No file  | `b7877bf8dc36`  |
| 2606   | No file  | `b7877bf8dc36`  |
| 2602   | No file  | `b7877bf8dc36`  |
| 2601   | No file  | `b7877bf8dc36`  |
| 2592   | No file  | `b7877bf8dc36`  |
| 2583   | No file  | `b7877bf8dc36`  |
| 2575   | No file  | `b7877bf8dc36`  |
| 2567   | No file  | `b7877bf8dc36`  |
| 2560   | No file  | `b7877bf8dc36`  |
| 2553   | No file  | `b7877bf8dc36`  |
| 2545   | No file  | `b7877bf8dc36`  |
| 2538   | Layout 3 | `b7877bf8dc36`  |
| 2529   | Layout 3 | `b7877bf8dc36`  |
| 2519   | Layout 3 | `b7877bf8dc36`  |
| 2513   | Layout 3 | `b7877bf8dc36`  |
| 2510   | Layout 3 | `b7877bf8dc36`  |
| 2507   | Layout 3 | `b7877bf8dc36`  |
| 2503   | Layout 3 | `b7877bf8dc36`  |
| 2498   | Layout 3 | `b7877bf8dc36`  |
| 2492   | Layout 3 | `b7877bf8dc36`  |
| 2487   | Layout 3 | `b7877bf8dc36`  |
| 2480   | Layout 3 | `b7877bf8dc36`  |
| 2474   | Layout 3 | `b7877bf8dc36`  |
| 2468   | Layout 3 | `b7877bf8dc36`  |
| 2460   | Layout 3 | `b7877bf8dc36`  |
| 2453   | Layout 3 | `b7877bf8dc36`  |
| 2444   | Layout 3 | `b7877bf8dc36`  |
| 2438   | Layout 3 | `b7877bf8dc36`  |
| 2434   | Layout 3 | `b7877bf8dc36`  |
| 2429   | Layout 3 | `b7877bf8dc36`  |
| 2421   | Layout 3 | `b7877bf8dc36`  |
| 2414   | Layout 3 | `b7877bf8dc36`  |
| 2407   | Layout 3 | `b7877bf8dc36`  |
| 2401   | Layout 3 | `b7877bf8dc36`  |
| 2397   | Layout 3 | `b7877bf8dc36`  |
| 2393   | Layout 3 | `b7877bf8dc36`  |
| 2384   | Layout 3 | `b7877bf8dc36`  |
| 2378   | Layout 3 | `b7877bf8dc36`  |
| 2372   | Layout 3 | `b7877bf8dc36`  |
| 2358   | Layout 3 | `b7877bf8dc36`  |
| 2352   | Layout 3 | `b7877bf8dc36`  |
| 2347   | Layout 3 | `b7877bf8dc36`  |
| 2343   | Layout 3 | `b7877bf8dc36`  |
| 2335   | Layout 3 | `b7877bf8dc36`  |
| 2327   | Layout 3 | `b7877bf8dc36`  |
| 2324   | Layout 3 | `b7877bf8dc36`  |
| 2319   | Layout 3 | `b7877bf8dc36`  |
| 2313   | Layout 3 | `b7877bf8dc36`  |
| 2308   | Layout 3 | `b7877bf8dc36`  |
| 2302   | Layout 3 | `b7877bf8dc36`  |
| 2295   | Layout 3 | `b7877bf8dc36`  |
| 2290   | Layout 3 | `b7877bf8dc36`  |
| 2284   | Layout 3 | `b7877bf8dc36`  |
| 2276   | Layout 3 | `b7877bf8dc36`  |
| 2269   | Layout 3 | `b7877bf8dc36`  |
| 2259   | Layout 3 | `b7877bf8dc36`  |
| 2250   | Layout 3 | `b7877bf8dc36`  |
| 2243   | Layout 3 | `b7877bf8dc36`  |
| 2235   | Layout 3 | `b7877bf8dc36`  |
| 2229   | Layout 3 | `b7877bf8dc36`  |
| 2224   | Layout 3 | `b7877bf8dc36`  |
| 2218   | Layout 3 | `b7877bf8dc36`  |
| 2215   | Layout 3 | `b7877bf8dc36`  |
| 2207   | Layout 3 | `b7877bf8dc36`  |
| 2203   | Layout 3 | `b7877bf8dc36`  |
| 2196   | Layout 3 | `b7877bf8dc36`  |
| 2192   | Layout 3 | `b7877bf8dc36`  |
| 2189   | Layout 3 | `b7877bf8dc36`  |
| 2183   | Layout 3 | `b7877bf8dc36`  |
| 2179   | Layout 3 | `b7877bf8dc36`  |
| 2171   | Layout 3 | `b7877bf8dc36`  |
| 2163   | Layout 3 | `b7877bf8dc36`  |
| 2156   | Layout 3 | `b7877bf8dc36`  |
| 2151   | Layout 3 | `b7877bf8dc36`  |
| 2147   | Layout 3 | `b7877bf8dc36`  |
| 2142   | Layout 3 | `b7877bf8dc36`  |
| 2138   | Layout 3 | `b7877bf8dc36`  |
| 2134   | Layout 3 | `b7877bf8dc36`  |
| 2130   | Layout 3 | `b7877bf8dc36`  |
| 2122   | Layout 3 | `b7877bf8dc36`  |
| 2107   | Layout 3 | `b7877bf8dc36`  |
| 2098   | Layout 3 | `b7877bf8dc36`  |
| 2089   | Layout 3 | `b7877bf8dc36`  |
| 2081   | Layout 3 | `b7877bf8dc36`  |
| 2073   | Layout 3 | `b7877bf8dc36`  |
| 2067   | Layout 3 | `b7877bf8dc36`  |
| 2063   | Layout 3 | `b7877bf8dc36`  |
| 2059   | Layout 3 | `b7877bf8dc36`  |
| 2052   | Layout 3 | `b7877bf8dc36`  |
| 2044   | Layout 3 | `b7877bf8dc36`  |
| 2039   | Layout 3 | `b7877bf8dc36`  |
| 2032   | Layout 3 | `b7877bf8dc36`  |
| 2025   | Layout 3 | `b7877bf8dc36`  |
| 2011   | Layout 3 | `b7877bf8dc36`  |
| 2005   | Layout 3 | `b7877bf8dc36`  |
| 2000   | Layout 3 | `b7877bf8dc36`  |
| 1996   | Layout 3 | `b7877bf8dc36`  |
| 1991   | Layout 3 | `b7877bf8dc36`  |
| 1985   | Layout 3 | `b7877bf8dc36`  |
| 1980   | Layout 3 | `b7877bf8dc36`  |
| 1969   | Layout 3 | `b7877bf8dc36`  |
| 1964   | Layout 3 | `b7877bf8dc36`  |
| 1958   | Layout 3 | `b7877bf8dc36`  |
| 1950   | Layout 3 | `b7877bf8dc36`  |
| 1945   | Layout 3 | `b7877bf8dc36`  |
| 1937   | Layout 3 | `b7877bf8dc36`  |
| 1933   | Layout 3 | `b7877bf8dc36`  |
| 1927   | Layout 3 | `b7877bf8dc36`  |
| 1921   | Layout 3 | `b7877bf8dc36`  |
| 1914   | Layout 3 | `b7877bf8dc36`  |
| 1908   | Layout 3 | `b7877bf8dc36`  |
| 1897   | Layout 3 | `b7877bf8dc36`  |
| 1892   | Layout 3 | `b7877bf8dc36`  |
| 1886   | Layout 3 | `b7877bf8dc36`  |
| 1881   | Layout 3 | `b7877bf8dc36`  |
| 1871   | Layout 3 | `b7877bf8dc36`  |
| 1866   | Layout 3 | `b7877bf8dc36`  |
| 1862   | Layout 3 | `b7877bf8dc36`  |
| 1854   | Layout 3 | `b7877bf8dc36`  |
| 1846   | Layout 3 | `b7877bf8dc36`  |
| 1838   | Layout 3 | `b7877bf8dc36`  |
| 1832   | Layout 3 | `b7877bf8dc36`  |
| 1826   | Layout 3 | `b7877bf8dc36`  |
| 1822   | Layout 3 | `b7877bf8dc36`  |
| 1818   | Layout 3 | `b7877bf8dc36`  |
| 1804   | Layout 3 | `b7877bf8dc36`  |
| 1794   | Layout 3 | `b7877bf8dc36`  |
| 1790   | Layout 3 | `b7877bf8dc36`  |
| 1784   | Layout 3 | `b7877bf8dc36`  |
| 1774   | Layout 3 | `b7877bf8dc36`  |
| 1771   | Layout 3 | `b7877bf8dc36`  |
| 1762   | Layout 3 | `b7877bf8dc36`  |
| 1759   | Layout 3 | `b7877bf8dc36`  |
| 1754   | Layout 3 | `b7877bf8dc36`  |
| 1749   | Layout 3 | `b7877bf8dc36`  |
| 1743   | Layout 3 | `b7877bf8dc36`  |
| 1737   | Layout 3 | `b7877bf8dc36`  |
| 1731   | Layout 3 | `b7877bf8dc36`  |
| 1725   | Layout 3 | `b7877bf8dc36`  |
| 1717   | Layout 3 | `b7877bf8dc36`  |
| 1710   | Layout 3 | `b7877bf8dc36`  |
| 1704   | Layout 3 | `b7877bf8dc36`  |
| 1698   | Layout 3 | `b7877bf8dc36`  |
| 1690   | Layout 3 | `b7877bf8dc36`  |
| 1685   | Layout 3 | `b7877bf8dc36`  |
| 1680   | Layout 3 | `b7877bf8dc36`  |
| 1674   | Layout 3 | `b7877bf8dc36`  |
| 1668   | Layout 3 | `b7877bf8dc36`  |
| 1659   | Layout 3 | `b7877bf8dc36`  |
| 1649   | Layout 3 | `b7877bf8dc36`  |
| 1642   | Layout 3 | `b7877bf8dc36`  |
| 1636   | Layout 3 | `b7877bf8dc36`  |
| 1628   | Layout 3 | `b7877bf8dc36`  |
| 1622   | Layout 3 | `b7877bf8dc36`  |
| 1614   | Layout 3 | `b7877bf8dc36`  |
| 1608   | Layout 3 | `b7877bf8dc36`  |
| 1602   | Layout 3 | `b7877bf8dc36`  |
| 1598   | Layout 3 | `b7877bf8dc36`  |
| 1594   | Layout 3 | `b7877bf8dc36`  |
| 1590   | Layout 3 | `b7877bf8dc36`  |
| 1587   | Layout 3 | `b7877bf8dc36`  |
| 1584   | Layout 3 | `b7877bf8dc36`  |
| 1579   | Layout 3 | `b7877bf8dc36`  |
| 1572   | Layout 3 | `b7877bf8dc36`  |
| 1565   | Layout 3 | `b7877bf8dc36`  |
| 1559   | Layout 3 | `b7877bf8dc36`  |
| 1554   | Layout 3 | `b7877bf8dc36`  |
| 1547   | Layout 3 | `b7877bf8dc36`  |
| 1537   | Layout 3 | `b7877bf8dc36`  |
| 1529   | Layout 3 | `b7877bf8dc36`  |
| 1524   | Layout 3 | `b7877bf8dc36`  |
| 1519   | Layout 3 | `b7877bf8dc36`  |
| 1509   | Layout 3 | `b7877bf8dc36`  |
| 1506   | Layout 3 | `b7877bf8dc36`  |
| 1504   | Layout 3 | `b7877bf8dc36`  |
| 1500   | Layout 3 | `b7877bf8dc36`  |
| 1493   | Layout 3 | `b7877bf8dc36`  |
| 1489   | Layout 3 | `b7877bf8dc36`  |
| 1485   | Layout 3 | `b7877bf8dc36`  |
| 1481   | Layout 3 | `b7877bf8dc36`  |
| 1474   | Layout 3 | `b7877bf8dc36`  |
| 1466   | Layout 3 | `b7877bf8dc36`  |
| 1462   | Layout 3 | `b7877bf8dc36`  |
| 1459   | Layout 3 | `b7877bf8dc36`  |
| 1453   | Layout 3 | `b7877bf8dc36`  |
| 1450   | Layout 3 | `b7877bf8dc36`  |
| 1445   | Layout 3 | `b7877bf8dc36`  |
| 1439   | Layout 3 | `b7877bf8dc36`  |
| 1433   | Layout 3 | `b7877bf8dc36`  |
| 1430   | Layout 3 | `b7877bf8dc36`  |
| 1426   | Layout 2 | `b7877bf8dc36`  |
| 1421   | Layout 2 | `b7877bf8dc36`  |
| 1417   | Layout 2 | `b7877bf8dc36`  |
| 1416   | Layout 2 | `b7877bf8dc36`  |
| 1409   | Layout 2 | `b7877bf8dc36`  |
| 1405   | Layout 2 | `b7877bf8dc36`  |
| 1401   | Layout 2 | `b7877bf8dc36`  |
| 1396   | Layout 2 | `b7877bf8dc36`  |
| 1391   | Layout 2 | `b7877bf8dc36`  |
| 1390   | Layout 2 | `b7877bf8dc36`  |
| 1386   | Layout 2 | `b7877bf8dc36`  |
| 1381   | Layout 2 | `b7877bf8dc36`  |
| 1379   | Layout 2 | `b7877bf8dc36`  |
| 1372   | Layout 2 | `b7877bf8dc36`  |
| 1366   | Layout 2 | `b7877bf8dc36`  |
| 1364   | Layout 2 | `b7877bf8dc36`  |
| 1363   | Layout 2 | `b7877bf8dc36`  |
| 1360   | Layout 2 | `b7877bf8dc36`  |
| 1358   | Layout 2 | `b7877bf8dc36`  |
| 1355   | Layout 2 | `b7877bf8dc36`  |
| 1351   | Layout 2 | `b7877bf8dc36`  |
| 1348   | Layout 2 | `b7877bf8dc36`  |
| 1346   | Layout 2 | `b7877bf8dc36`  |
| 1341   | Layout 2 | `b7877bf8dc36`  |
| 1340   | Layout 2 | `b7877bf8dc36`  |
| 1338   | Layout 2 | `b7877bf8dc36`  |
| 1335   | Layout 2 | `b7877bf8dc36`  |
| 1333   | Layout 2 | `b7877bf8dc36`  |
| 1329   | Layout 2 | `b7877bf8dc36`  |
| 1327   | Layout 2 | `b7877bf8dc36`  |
| 1324   | Layout 2 | `b7877bf8dc36`  |
| 1321   | Layout 2 | `b7877bf8dc36`  |
| 1319   | Layout 2 | `b7877bf8dc36`  |
| 1318   | Layout 2 | `b7877bf8dc36`  |
| 1316   | Layout 2 | `b7877bf8dc36`  |
| 1313   | Layout 2 | `b7877bf8dc36`  |
| 1311   | Layout 2 | `b7877bf8dc36`  |
| 1309   | Layout 2 | `b7877bf8dc36`  |
| 1304   | Layout 2 | `b7877bf8dc36`  |
| 1292   | Layout 2 | `b7877bf8dc36`  |
| 1286   | Layout 2 | `b7877bf8dc36`  |
| 1280   | Layout 2 | `b7877bf8dc36`  |
| 1276   | Layout 2 | `b7877bf8dc36`  |
| 1267   | Layout 2 | `b7877bf8dc36`  |
| 1261   | Layout 2 | `b7877bf8dc36`  |
| 1256   | Layout 1 | `b7877bf8dc36`  |
| 1250   | Layout 1 | `b7877bf8dc36`  |
| 1246   | Layout 1 | `b7877bf8dc36`  |
| 1239   | Layout 1 | `b7877bf8dc36`  |
| 1230   | Layout 1 | `b7877bf8dc36`  |
| 1226   | Layout 1 | `b7877bf8dc36`  |
| 1220   | Layout 1 | `b7877bf8dc36`  |
| 1217   | Layout 1 | `b7877bf8dc36`  |
| 1211   | Layout 1 | `b7877bf8dc36`  |
| 1210   | Layout 1 | `b7877bf8dc36`  |
| 1208   | Layout 1 | `b7877bf8dc36`  |
| 1203   | Layout 1 | `b7877bf8dc36`  |
| 1197   | Layout 1 | `b7877bf8dc36`  |
| 1194   | Layout 1 | `b7877bf8dc36`  |
| 1192   | Layout 1 | `b7877bf8dc36`  |
| 1187   | Layout 1 | `b7877bf8dc36`  |
| 1183   | Layout 1 | `b7877bf8dc36`  |
| 1177   | Layout 1 | `b7877bf8dc36`  |
| 1173   | Layout 1 | `b7877bf8dc36`  |
| 1167   | Layout 1 | `b7877bf8dc36`  |
| 1164   | No file  | `b7877bf8dc36`  |
| 1156   | No file  | `b7877bf8dc36`  |
| 1149   | No file  | `b7877bf8dc36`  |
| 1144   | No file  | `b7877bf8dc36`  |
| 1137   | No file  | `b7877bf8dc36`  |
| 1132   | No file  | `b7877bf8dc36`  |
| 1127   | No file  | `b7877bf8dc36`  |
| 1122   | No file  | `b7877bf8dc36`  |
| 1118   | No file  | `b7877bf8dc36`  |
| 1114   | No file  | `b7877bf8dc36`  |
| 1109   | No file  | `b7877bf8dc36`  |
| 1102   | No file  | `b7877bf8dc36`  |
| 1096   | No file  | `b7877bf8dc36`  |
| 1088   | No file  | `b7877bf8dc36`  |
| 1081   | No file  | `b7877bf8dc36`  |
| 1076   | No file  | `b7877bf8dc36`  |
| 1069   | No file  | `b7877bf8dc36`  |
| 1064   | No file  | `b7877bf8dc36`  |
| 1058   | No file  | `b7877bf8dc36`  |
| 1051   | No file  | `b7877bf8dc36`  |
| 1044   | No file  | `b7877bf8dc36`  |
| 1036   | No file  | `b7877bf8dc36`  |
| 1026   | No file  | `b7877bf8dc36`  |
| 1016   | No file  | `b7877bf8dc36`  |
| 1009   | No file  | `b7877bf8dc36`  |
| 1005   | No file  | `b7877bf8dc36`  |
| 1000   | No file  | `b7877bf8dc36`  |
| 998    | No file  | `b7877bf8dc36`  |
| 990    | No file  | `b7877bf8dc36`  |
| 979    | No file  | `b7877bf8dc36`  |
| 972    | No file  | `b7877bf8dc36`  |
| 963    | No file  | `b7877bf8dc36`  |
| 955    | No file  | `b7877bf8dc36`  |
| 946    | No file  | `b7877bf8dc36`  |
| 938    | No file  | `b7877bf8dc36`  |
| 927    | No file  | `b7877bf8dc36`  |
| 911    | No file  | `b7877bf8dc36`  |
| 904    | No file  | `b7877bf8dc36`  |
| 899    | No file  | `b7877bf8dc36`  |
| 894    | No file  | `b7877bf8dc36`  |
| 885    | No file  | `b7877bf8dc36`  |
| 879    | No file  | `b7877bf8dc36`  |
| 872    | No file  | `b7877bf8dc36`  |
| 864    | No file  | `b7877bf8dc36`  |
| 855    | No file  | `b7877bf8dc36`  |
| 853    | No file  | `b7877bf8dc36`  |
| 845    | No file  | `b7877bf8dc36`  |
| 837    | No file  | `b7877bf8dc36`  |
| 829    | No file  | `b7877bf8dc36`  |
| 822    | No file  | `b7877bf8dc36`  |
| 814    | No file  | `b7877bf8dc36`  |
| 805    | No file  | `b7877bf8dc36`  |
| 794    | No file  | `b7877bf8dc36`  |
| 787    | No file  | `b7877bf8dc36`  |
| 780    | No file  | `b7877bf8dc36`  |
| 771    | No file  | `b7877bf8dc36`  |
| 760    | No file  | `b7877bf8dc36`  |
| 748    | No file  | `b7877bf8dc36`  |
| 741    | No file  | `b7877bf8dc36`  |
| 736    | No file  | `b7877bf8dc36`  |
| 731    | No file  | `b7877bf8dc36`  |
| 723    | No file  | `b7877bf8dc36`  |
| 711    | No file  | `b7877bf8dc36`  |
| 707    | No file  | `b7877bf8dc36`  |
| 697    | No file  | `b7877bf8dc36`  |
| 689    | No file  | `b7877bf8dc36`  |
| 683    | No file  | `b7877bf8dc36`  |
| 678    | No file  | `b7877bf8dc36`  |
| 670    | No file  | `b7877bf8dc36`  |
| 661    | No file  | `b7877bf8dc36`  |
| 656    | No file  | `b7877bf8dc36`  |
| 652    | No file  | `b7877bf8dc36`  |
| 643    | No file  | `b7877bf8dc36`  |
| 637    | No file  | `b7877bf8dc36`  |
| 630    | No file  | `b7877bf8dc36`  |
| 627    | No file  | `b7877bf8dc36`  |
| 621    | No file  | `b7877bf8dc36`  |
| 617    | No file  | `b7877bf8dc36`  |
| 615    | No file  | `b7877bf8dc36`  |
| 606    | No file  | `b7877bf8dc36`  |
| 599    | No file  | `b7877bf8dc36`  |
| 592    | No file  | `b7877bf8dc36`  |
| 586    | No file  | `b7877bf8dc36`  |
| 577    | No file  | `b7877bf8dc36`  |
| 569    | No file  | `b7877bf8dc36`  |
| 561    | No file  | `b7877bf8dc36`  |
| 554    | No file  | `b7877bf8dc36`  |
| 542    | No file  | `b7877bf8dc36`  |
| 532    | No file  | `b7877bf8dc36`  |
| 531    | No file  | `b7877bf8dc36`  |
| 526    | No file  | `b7877bf8dc36`  |
| 521    | No file  | `b7877bf8dc36`  |
| 517    | No file  | `b7877bf8dc36`  |
| 510    | No file  | `b7877bf8dc36`  |
| 508    | No file  | `b7877bf8dc36`  |
| 504    | No file  | `b7877bf8dc36`  |
| 497    | No file  | `b7877bf8dc36`  |
| 491    | No file  | `b7877bf8dc36`  |
| 485    | No file  | `b7877bf8dc36`  |
| 478    | No file  | `b7877bf8dc36`  |
| 472    | No file  | `b7877bf8dc36`  |
| 466    | No file  | `b7877bf8dc36`  |
| 457    | No file  | `b7877bf8dc36`  |
| 452    | No file  | `b7877bf8dc36`  |
| 449    | No file  | `b7877bf8dc36`  |
| 435    | No file  | `b7877bf8dc36`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field        | Notes                                                       |
| ------------------- | -------------- | ------------ | ----------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                |
| `+0x04`             | u32            | row_count    | Number of rows: `4` up to client 1771, `0` from client 1774 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                     |
| `rows+0x00`         | String Table   | string_table | See String Table                                            |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends               |
| `string_table+0x04` | u32            | zero         | Always `0`                                                  |

### Row (variable: 20 bytes + effect switches)

| Offset                 | Type                               | Field                    | Notes                                                                               |
| ---------------------- | ---------------------------------- | ------------------------ | ----------------------------------------------------------------------------------- |
| `+0x00`                | u32                                | battle_point             | `BattlePoint`: `200`, `300`, `400` and `500`                                        |
| `+0x04`                | u32                                | effect_switch_count      | `2` in every row                                                                    |
| `+0x08`                | Effect Switch[effect_switch_count] | effect_switches          | `EffectSwitchName`, see Effect Switch                                               |
| `effect_switches+0x00` | u32                                | character_name_color_ref | `CharacterNameColor`, an index into the string table: `ff53de4b` (ARGB as hex text) |
| `effect_switches+0x04` | i64                                | bot_survival_time        | `BotSuvivalTime` (that spelling): `0`, `120`, `240` and `360`                       |

### Effect Switch (8 bytes)

| Offset  | Type | Field            | Notes                                                                  |
| ------- | ---- | ---------------- | ---------------------------------------------------------------------- |
| `+0x00` | u32  | switch_name_hash | `ascii_key_hash` of the string: `0xD2746DB5` for `BattleRoyal_Armor_2` |
| `+0x04` | u32  | switch_name_ref  | Index into the string table                                            |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                  |
| ------- | ------------------ | ------------ | ---------------------- |
| `+0x00` | u32                | string_count | Number of strings      |
| `+0x04` | pstr[string_count] | strings      | One byte per character |

## Layout 2

The row ends at `character_name_color_ref`.

### Row (variable: 12 bytes + effect switches)

| Offset                 | Type                               | Field                    | Notes |
| ---------------------- | ---------------------------------- | ------------------------ | ----- |
| `+0x00`                | u32                                | battle_point             |       |
| `+0x04`                | u32                                | effect_switch_count      |       |
| `+0x08`                | Effect Switch[effect_switch_count] | effect_switches          |       |
| `effect_switches+0x00` | u32                                | character_name_color_ref |       |

## Layout 1

The row ends at `effect_switches`.

### Row (variable: 8 bytes + effect switches)

| Offset  | Type                               | Field               | Notes |
| ------- | ---------------------------------- | ------------------- | ----- |
| `+0x00` | u32                                | battle_point        |       |
| `+0x04` | u32                                | effect_switch_count |       |
| `+0x08` | Effect Switch[effect_switch_count] | effect_switches     |       |

## Field Names

The names are the columns of the `BattlePointEffect_Table` sheet of the
version 1784 server datasheets, where `EffectSwitchName` lists the names with
commas between them. All 4 rows of client 1771 equal the sheet in every
column.

## Notes

- A file with no rows fits every layout. The doc check and the parser read it
  with Layout 3.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_bss/pabr_values/battleroyale_tables.py`.
