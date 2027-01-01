# `characterlobby.bss` Format

## Purpose

The camera zoom limits of the character select and creation lobby, per
class character. A PABR list of rows; each row names a player character
key and two zoom limits of the lobby camera on it. On
client 3482 it holds 32 class characters, from key `1` (Warrior) up to
key `36`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `characterlobby.bss` | 404   | 32 Row  | 12        |
| 1      | 1109 to 3537   | `characterlobby.bss` | 340   | 32 Row  | 10        |

| Layout | File                 | Known          | Unknown    |
| ------ | -------------------- | -------------- | ---------- |
| 2      | `characterlobby.bss` | 404 B (100.0%) | 0 B (0.0%) |
| 1      | `characterlobby.bss` | 340 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `a097f1a661bb`  |
| 3561   | Layout 2 | `a097f1a661bb`  |
| 3537   | Layout 1 | `a097f1a661bb`  |
| 3483   | Layout 1 | `a097f1a661bb`  |
| 3482   | Layout 1 | `a097f1a661bb`  |
| 3474   | Layout 1 | `a097f1a661bb`  |
| 3473   | Layout 1 | `a097f1a661bb`  |
| 3464   | Layout 1 | `a097f1a661bb`  |
| 3458   | Layout 1 | `a097f1a661bb`  |
| 3454   | Layout 1 | `a097f1a661bb`  |
| 3444   | Layout 1 | `a097f1a661bb`  |
| 3435   | Layout 1 | `a097f1a661bb`  |
| 3426   | Layout 1 | `a097f1a661bb`  |
| 3418   | Layout 1 | `a097f1a661bb`  |
| 3412   | Layout 1 | `a097f1a661bb`  |
| 3402   | Layout 1 | `a097f1a661bb`  |
| 3396   | Layout 1 | `a097f1a661bb`  |
| 3387   | Layout 1 | `a097f1a661bb`  |
| 3381   | Layout 1 | `a097f1a661bb`  |
| 3373   | Layout 1 | `a097f1a661bb`  |
| 3364   | Layout 1 | `a097f1a661bb`  |
| 3356   | Layout 1 | `a097f1a661bb`  |
| 3349   | Layout 1 | `a097f1a661bb`  |
| 3342   | Layout 1 | `a097f1a661bb`  |
| 3335   | Layout 1 | `a097f1a661bb`  |
| 3326   | Layout 1 | `a097f1a661bb`  |
| 3321   | Layout 1 | `a097f1a661bb`  |
| 3314   | Layout 1 | `a097f1a661bb`  |
| 3303   | Layout 1 | `a097f1a661bb`  |
| 3302   | Layout 1 | `a097f1a661bb`  |
| 3293   | Layout 1 | `a097f1a661bb`  |
| 3283   | Layout 1 | `a097f1a661bb`  |
| 3275   | Layout 1 | `a097f1a661bb`  |
| 3267   | Layout 1 | `a097f1a661bb`  |
| 3258   | Layout 1 | `a097f1a661bb`  |
| 3251   | Layout 1 | `a097f1a661bb`  |
| 3242   | Layout 1 | `a097f1a661bb`  |
| 3235   | Layout 1 | `a097f1a661bb`  |
| 3229   | Layout 1 | `a097f1a661bb`  |
| 3212   | Layout 1 | `a097f1a661bb`  |
| 3203   | Layout 1 | `a097f1a661bb`  |
| 3193   | Layout 1 | `a097f1a661bb`  |
| 3186   | Layout 1 | `a097f1a661bb`  |
| 3177   | Layout 1 | `a097f1a661bb`  |
| 3169   | Layout 1 | `a097f1a661bb`  |
| 3158   | Layout 1 | `a097f1a661bb`  |
| 3151   | Layout 1 | `a097f1a661bb`  |
| 3144   | Layout 1 | `a097f1a661bb`  |
| 3133   | Layout 1 | `a097f1a661bb`  |
| 3125   | Layout 1 | `a097f1a661bb`  |
| 3118   | Layout 1 | `a097f1a661bb`  |
| 3111   | Layout 1 | `a097f1a661bb`  |
| 3103   | Layout 1 | `a097f1a661bb`  |
| 3095   | Layout 1 | `a097f1a661bb`  |
| 3086   | Layout 1 | `a097f1a661bb`  |
| 3072   | Layout 1 | `a097f1a661bb`  |
| 3062   | Layout 1 | `a097f1a661bb`  |
| 3052   | Layout 1 | `a097f1a661bb`  |
| 3045   | Layout 1 | `a097f1a661bb`  |
| 3037   | Layout 1 | `a097f1a661bb`  |
| 3030   | Layout 1 | `a097f1a661bb`  |
| 3021   | Layout 1 | `a097f1a661bb`  |
| 3012   | Layout 1 | `a097f1a661bb`  |
| 3002   | Layout 1 | `a097f1a661bb`  |
| 2995   | Layout 1 | `a097f1a661bb`  |
| 2987   | Layout 1 | `a097f1a661bb`  |
| 2978   | Layout 1 | `a097f1a661bb`  |
| 2970   | Layout 1 | `a097f1a661bb`  |
| 2959   | Layout 1 | `a097f1a661bb`  |
| 2951   | Layout 1 | `a097f1a661bb`  |
| 2942   | Layout 1 | `a097f1a661bb`  |
| 2935   | Layout 1 | `a097f1a661bb`  |
| 2932   | Layout 1 | `a097f1a661bb`  |
| 2923   | Layout 1 | `a097f1a661bb`  |
| 2919   | Layout 1 | `a097f1a661bb`  |
| 2907   | Layout 1 | `a097f1a661bb`  |
| 2900   | Layout 1 | `a097f1a661bb`  |
| 2891   | Layout 1 | `a097f1a661bb`  |
| 2882   | Layout 1 | `a097f1a661bb`  |
| 2872   | Layout 1 | `a097f1a661bb`  |
| 2863   | Layout 1 | `a097f1a661bb`  |
| 2855   | Layout 1 | `a097f1a661bb`  |
| 2849   | Layout 1 | `a097f1a661bb`  |
| 2844   | Layout 1 | `a097f1a661bb`  |
| 2834   | Layout 1 | `a097f1a661bb`  |
| 2825   | Layout 1 | `a097f1a661bb`  |
| 2819   | Layout 1 | `a097f1a661bb`  |
| 2811   | Layout 1 | `a097f1a661bb`  |
| 2803   | Layout 1 | `a097f1a661bb`  |
| 2794   | Layout 1 | `a097f1a661bb`  |
| 2783   | Layout 1 | `a097f1a661bb`  |
| 2774   | Layout 1 | `a097f1a661bb`  |
| 2765   | Layout 1 | `a097f1a661bb`  |
| 2756   | Layout 1 | `a097f1a661bb`  |
| 2750   | Layout 1 | `a097f1a661bb`  |
| 2743   | Layout 1 | `a097f1a661bb`  |
| 2736   | Layout 1 | `a097f1a661bb`  |
| 2726   | Layout 1 | `a097f1a661bb`  |
| 2717   | Layout 1 | `a097f1a661bb`  |
| 2709   | Layout 1 | `a097f1a661bb`  |
| 2703   | Layout 1 | `a097f1a661bb`  |
| 2695   | Layout 1 | `a097f1a661bb`  |
| 2684   | Layout 1 | `a097f1a661bb`  |
| 2672   | Layout 1 | `a097f1a661bb`  |
| 2665   | Layout 1 | `a097f1a661bb`  |
| 2657   | Layout 1 | `a097f1a661bb`  |
| 2649   | Layout 1 | `a097f1a661bb`  |
| 2644   | Layout 1 | `a097f1a661bb`  |
| 2637   | Layout 1 | `a097f1a661bb`  |
| 2629   | Layout 1 | `a097f1a661bb`  |
| 2619   | Layout 1 | `a097f1a661bb`  |
| 2612   | Layout 1 | `a097f1a661bb`  |
| 2606   | Layout 1 | `a097f1a661bb`  |
| 2602   | Layout 1 | `a097f1a661bb`  |
| 2601   | Layout 1 | `a097f1a661bb`  |
| 2592   | Layout 1 | `a097f1a661bb`  |
| 2583   | Layout 1 | `a097f1a661bb`  |
| 2575   | Layout 1 | `a097f1a661bb`  |
| 2567   | Layout 1 | `a097f1a661bb`  |
| 2560   | Layout 1 | `a097f1a661bb`  |
| 2553   | Layout 1 | `a097f1a661bb`  |
| 2545   | Layout 1 | `a097f1a661bb`  |
| 2538   | Layout 1 | `a097f1a661bb`  |
| 2529   | Layout 1 | `a097f1a661bb`  |
| 2519   | Layout 1 | `a097f1a661bb`  |
| 2513   | Layout 1 | `a097f1a661bb`  |
| 2510   | Layout 1 | `a097f1a661bb`  |
| 2507   | Layout 1 | `a097f1a661bb`  |
| 2503   | Layout 1 | `a097f1a661bb`  |
| 2498   | Layout 1 | `a097f1a661bb`  |
| 2492   | Layout 1 | `a097f1a661bb`  |
| 2487   | Layout 1 | `a097f1a661bb`  |
| 2480   | Layout 1 | `a097f1a661bb`  |
| 2474   | Layout 1 | `a097f1a661bb`  |
| 2468   | Layout 1 | `a097f1a661bb`  |
| 2460   | Layout 1 | `a097f1a661bb`  |
| 2453   | Layout 1 | `a097f1a661bb`  |
| 2444   | Layout 1 | `a097f1a661bb`  |
| 2438   | Layout 1 | `a097f1a661bb`  |
| 2434   | Layout 1 | `a097f1a661bb`  |
| 2429   | Layout 1 | `a097f1a661bb`  |
| 2421   | Layout 1 | `a097f1a661bb`  |
| 2414   | Layout 1 | `a097f1a661bb`  |
| 2407   | Layout 1 | `a097f1a661bb`  |
| 2401   | Layout 1 | `a097f1a661bb`  |
| 2397   | Layout 1 | `a097f1a661bb`  |
| 2393   | Layout 1 | `a097f1a661bb`  |
| 2384   | Layout 1 | `a097f1a661bb`  |
| 2378   | Layout 1 | `a097f1a661bb`  |
| 2372   | Layout 1 | `a097f1a661bb`  |
| 2358   | Layout 1 | `a097f1a661bb`  |
| 2352   | Layout 1 | `a097f1a661bb`  |
| 2347   | Layout 1 | `a097f1a661bb`  |
| 2343   | Layout 1 | `a097f1a661bb`  |
| 2335   | Layout 1 | `a097f1a661bb`  |
| 2327   | Layout 1 | `a097f1a661bb`  |
| 2324   | Layout 1 | `a097f1a661bb`  |
| 2319   | Layout 1 | `a097f1a661bb`  |
| 2313   | Layout 1 | `a097f1a661bb`  |
| 2308   | Layout 1 | `a097f1a661bb`  |
| 2302   | Layout 1 | `a097f1a661bb`  |
| 2295   | Layout 1 | `a097f1a661bb`  |
| 2290   | Layout 1 | `a097f1a661bb`  |
| 2284   | Layout 1 | `a097f1a661bb`  |
| 2276   | Layout 1 | `a097f1a661bb`  |
| 2269   | Layout 1 | `a097f1a661bb`  |
| 2259   | Layout 1 | `a097f1a661bb`  |
| 2250   | Layout 1 | `a097f1a661bb`  |
| 2243   | Layout 1 | `a097f1a661bb`  |
| 2235   | Layout 1 | `a097f1a661bb`  |
| 2229   | Layout 1 | `a097f1a661bb`  |
| 2224   | Layout 1 | `a097f1a661bb`  |
| 2218   | Layout 1 | `a097f1a661bb`  |
| 2215   | Layout 1 | `a097f1a661bb`  |
| 2207   | Layout 1 | `a097f1a661bb`  |
| 2203   | Layout 1 | `a097f1a661bb`  |
| 2196   | Layout 1 | `a097f1a661bb`  |
| 2192   | Layout 1 | `a097f1a661bb`  |
| 2189   | Layout 1 | `a097f1a661bb`  |
| 2183   | Layout 1 | `a097f1a661bb`  |
| 2179   | Layout 1 | `a097f1a661bb`  |
| 2171   | Layout 1 | `a097f1a661bb`  |
| 2163   | Layout 1 | `a097f1a661bb`  |
| 2156   | Layout 1 | `a097f1a661bb`  |
| 2151   | Layout 1 | `a097f1a661bb`  |
| 2147   | Layout 1 | `a097f1a661bb`  |
| 2142   | Layout 1 | `a097f1a661bb`  |
| 2138   | Layout 1 | `a097f1a661bb`  |
| 2134   | Layout 1 | `a097f1a661bb`  |
| 2130   | Layout 1 | `a097f1a661bb`  |
| 2122   | Layout 1 | `a097f1a661bb`  |
| 2107   | Layout 1 | `a097f1a661bb`  |
| 2098   | Layout 1 | `a097f1a661bb`  |
| 2089   | Layout 1 | `a097f1a661bb`  |
| 2081   | Layout 1 | `a097f1a661bb`  |
| 2073   | Layout 1 | `a097f1a661bb`  |
| 2067   | Layout 1 | `a097f1a661bb`  |
| 2063   | Layout 1 | `a097f1a661bb`  |
| 2059   | Layout 1 | `a097f1a661bb`  |
| 2052   | Layout 1 | `a097f1a661bb`  |
| 2044   | Layout 1 | `a097f1a661bb`  |
| 2039   | Layout 1 | `a097f1a661bb`  |
| 2032   | Layout 1 | `a097f1a661bb`  |
| 2025   | Layout 1 | `a097f1a661bb`  |
| 2011   | Layout 1 | `a097f1a661bb`  |
| 2005   | Layout 1 | `a097f1a661bb`  |
| 2000   | Layout 1 | `a097f1a661bb`  |
| 1996   | Layout 1 | `a097f1a661bb`  |
| 1991   | Layout 1 | `a097f1a661bb`  |
| 1985   | Layout 1 | `a097f1a661bb`  |
| 1980   | Layout 1 | `a097f1a661bb`  |
| 1969   | Layout 1 | `a097f1a661bb`  |
| 1964   | Layout 1 | `a097f1a661bb`  |
| 1958   | Layout 1 | `a097f1a661bb`  |
| 1950   | Layout 1 | `a097f1a661bb`  |
| 1945   | Layout 1 | `a097f1a661bb`  |
| 1937   | Layout 1 | `a097f1a661bb`  |
| 1933   | Layout 1 | `a097f1a661bb`  |
| 1927   | Layout 1 | `a097f1a661bb`  |
| 1921   | Layout 1 | `a097f1a661bb`  |
| 1914   | Layout 1 | `a097f1a661bb`  |
| 1908   | Layout 1 | `a097f1a661bb`  |
| 1897   | Layout 1 | `a097f1a661bb`  |
| 1892   | Layout 1 | `a097f1a661bb`  |
| 1886   | Layout 1 | `a097f1a661bb`  |
| 1881   | Layout 1 | `a097f1a661bb`  |
| 1871   | Layout 1 | `a097f1a661bb`  |
| 1866   | Layout 1 | `a097f1a661bb`  |
| 1862   | Layout 1 | `a097f1a661bb`  |
| 1854   | Layout 1 | `a097f1a661bb`  |
| 1846   | Layout 1 | `a097f1a661bb`  |
| 1838   | Layout 1 | `a097f1a661bb`  |
| 1832   | Layout 1 | `a097f1a661bb`  |
| 1826   | Layout 1 | `a097f1a661bb`  |
| 1822   | Layout 1 | `a097f1a661bb`  |
| 1818   | Layout 1 | `a097f1a661bb`  |
| 1804   | Layout 1 | `a097f1a661bb`  |
| 1794   | Layout 1 | `a097f1a661bb`  |
| 1790   | Layout 1 | `a097f1a661bb`  |
| 1784   | Layout 1 | `a097f1a661bb`  |
| 1774   | Layout 1 | `a097f1a661bb`  |
| 1771   | Layout 1 | `a097f1a661bb`  |
| 1762   | Layout 1 | `a097f1a661bb`  |
| 1759   | Layout 1 | `a097f1a661bb`  |
| 1754   | Layout 1 | `a097f1a661bb`  |
| 1749   | Layout 1 | `a097f1a661bb`  |
| 1743   | Layout 1 | `a097f1a661bb`  |
| 1737   | Layout 1 | `a097f1a661bb`  |
| 1731   | Layout 1 | `a097f1a661bb`  |
| 1725   | Layout 1 | `a097f1a661bb`  |
| 1717   | Layout 1 | `a097f1a661bb`  |
| 1710   | Layout 1 | `a097f1a661bb`  |
| 1704   | Layout 1 | `a097f1a661bb`  |
| 1698   | Layout 1 | `a097f1a661bb`  |
| 1690   | Layout 1 | `a097f1a661bb`  |
| 1685   | Layout 1 | `a097f1a661bb`  |
| 1680   | Layout 1 | `a097f1a661bb`  |
| 1674   | Layout 1 | `a097f1a661bb`  |
| 1668   | Layout 1 | `a097f1a661bb`  |
| 1659   | Layout 1 | `a097f1a661bb`  |
| 1649   | Layout 1 | `a097f1a661bb`  |
| 1642   | Layout 1 | `a097f1a661bb`  |
| 1636   | Layout 1 | `a097f1a661bb`  |
| 1628   | Layout 1 | `a097f1a661bb`  |
| 1622   | Layout 1 | `a097f1a661bb`  |
| 1614   | Layout 1 | `a097f1a661bb`  |
| 1608   | Layout 1 | `a097f1a661bb`  |
| 1602   | Layout 1 | `a097f1a661bb`  |
| 1598   | Layout 1 | `a097f1a661bb`  |
| 1594   | Layout 1 | `a097f1a661bb`  |
| 1590   | Layout 1 | `a097f1a661bb`  |
| 1587   | Layout 1 | `a097f1a661bb`  |
| 1584   | Layout 1 | `a097f1a661bb`  |
| 1579   | Layout 1 | `a097f1a661bb`  |
| 1572   | Layout 1 | `a097f1a661bb`  |
| 1565   | Layout 1 | `a097f1a661bb`  |
| 1559   | Layout 1 | `a097f1a661bb`  |
| 1554   | Layout 1 | `a097f1a661bb`  |
| 1547   | Layout 1 | `a097f1a661bb`  |
| 1537   | Layout 1 | `a097f1a661bb`  |
| 1529   | Layout 1 | `a097f1a661bb`  |
| 1524   | Layout 1 | `a097f1a661bb`  |
| 1519   | Layout 1 | `a097f1a661bb`  |
| 1509   | Layout 1 | `a097f1a661bb`  |
| 1506   | Layout 1 | `a097f1a661bb`  |
| 1504   | Layout 1 | `a097f1a661bb`  |
| 1500   | Layout 1 | `a097f1a661bb`  |
| 1493   | Layout 1 | `a097f1a661bb`  |
| 1489   | Layout 1 | `a097f1a661bb`  |
| 1485   | Layout 1 | `a097f1a661bb`  |
| 1481   | Layout 1 | `a097f1a661bb`  |
| 1474   | Layout 1 | `a097f1a661bb`  |
| 1466   | Layout 1 | `a097f1a661bb`  |
| 1462   | Layout 1 | `a097f1a661bb`  |
| 1459   | Layout 1 | `a097f1a661bb`  |
| 1453   | Layout 1 | `a097f1a661bb`  |
| 1450   | Layout 1 | `a097f1a661bb`  |
| 1445   | Layout 1 | `a097f1a661bb`  |
| 1439   | Layout 1 | `a097f1a661bb`  |
| 1433   | Layout 1 | `a097f1a661bb`  |
| 1430   | Layout 1 | `a097f1a661bb`  |
| 1426   | Layout 1 | `a097f1a661bb`  |
| 1421   | Layout 1 | `a097f1a661bb`  |
| 1417   | Layout 1 | `a097f1a661bb`  |
| 1416   | Layout 1 | `a097f1a661bb`  |
| 1409   | Layout 1 | `a097f1a661bb`  |
| 1405   | Layout 1 | `a097f1a661bb`  |
| 1401   | Layout 1 | `a097f1a661bb`  |
| 1396   | Layout 1 | `a097f1a661bb`  |
| 1391   | Layout 1 | `a097f1a661bb`  |
| 1390   | Layout 1 | `a097f1a661bb`  |
| 1386   | Layout 1 | `a097f1a661bb`  |
| 1381   | Layout 1 | `a097f1a661bb`  |
| 1379   | Layout 1 | `a097f1a661bb`  |
| 1372   | Layout 1 | `a097f1a661bb`  |
| 1366   | Layout 1 | `a097f1a661bb`  |
| 1364   | Layout 1 | `a097f1a661bb`  |
| 1363   | Layout 1 | `a097f1a661bb`  |
| 1360   | Layout 1 | `a097f1a661bb`  |
| 1358   | Layout 1 | `a097f1a661bb`  |
| 1355   | Layout 1 | `a097f1a661bb`  |
| 1351   | Layout 1 | `a097f1a661bb`  |
| 1348   | Layout 1 | `a097f1a661bb`  |
| 1346   | Layout 1 | `a097f1a661bb`  |
| 1341   | Layout 1 | `a097f1a661bb`  |
| 1340   | Layout 1 | `a097f1a661bb`  |
| 1338   | Layout 1 | `a097f1a661bb`  |
| 1335   | Layout 1 | `a097f1a661bb`  |
| 1333   | Layout 1 | `a097f1a661bb`  |
| 1329   | Layout 1 | `a097f1a661bb`  |
| 1327   | Layout 1 | `a097f1a661bb`  |
| 1324   | Layout 1 | `a097f1a661bb`  |
| 1321   | Layout 1 | `a097f1a661bb`  |
| 1319   | Layout 1 | `a097f1a661bb`  |
| 1318   | Layout 1 | `a097f1a661bb`  |
| 1316   | Layout 1 | `a097f1a661bb`  |
| 1313   | Layout 1 | `a097f1a661bb`  |
| 1311   | Layout 1 | `a097f1a661bb`  |
| 1309   | Layout 1 | `a097f1a661bb`  |
| 1304   | Layout 1 | `a097f1a661bb`  |
| 1292   | Layout 1 | `a097f1a661bb`  |
| 1286   | Layout 1 | `a097f1a661bb`  |
| 1280   | Layout 1 | `a097f1a661bb`  |
| 1276   | Layout 1 | `a097f1a661bb`  |
| 1267   | Layout 1 | `a097f1a661bb`  |
| 1261   | Layout 1 | `a097f1a661bb`  |
| 1256   | Layout 1 | `a097f1a661bb`  |
| 1250   | Layout 1 | `a097f1a661bb`  |
| 1246   | Layout 1 | `a097f1a661bb`  |
| 1239   | Layout 1 | `a097f1a661bb`  |
| 1230   | Layout 1 | `a097f1a661bb`  |
| 1226   | Layout 1 | `a097f1a661bb`  |
| 1220   | Layout 1 | `a097f1a661bb`  |
| 1217   | Layout 1 | `a097f1a661bb`  |
| 1211   | Layout 1 | `a097f1a661bb`  |
| 1210   | Layout 1 | `a097f1a661bb`  |
| 1208   | Layout 1 | `a097f1a661bb`  |
| 1203   | Layout 1 | `a097f1a661bb`  |
| 1197   | Layout 1 | `a097f1a661bb`  |
| 1194   | Layout 1 | `a097f1a661bb`  |
| 1192   | Layout 1 | `a097f1a661bb`  |
| 1187   | Layout 1 | `a097f1a661bb`  |
| 1183   | Layout 1 | `a097f1a661bb`  |
| 1177   | Layout 1 | `a097f1a661bb`  |
| 1173   | Layout 1 | `a097f1a661bb`  |
| 1167   | Layout 1 | `a097f1a661bb`  |
| 1164   | Layout 1 | `a097f1a661bb`  |
| 1156   | Layout 1 | `a097f1a661bb`  |
| 1149   | Layout 1 | `a097f1a661bb`  |
| 1144   | Layout 1 | `a097f1a661bb`  |
| 1137   | Layout 1 | `a097f1a661bb`  |
| 1132   | Layout 1 | `a097f1a661bb`  |
| 1127   | Layout 1 | `a097f1a661bb`  |
| 1122   | Layout 1 | `a097f1a661bb`  |
| 1118   | Layout 1 | `a097f1a661bb`  |
| 1114   | Layout 1 | `a097f1a661bb`  |
| 1109   | Layout 1 | `a097f1a661bb`  |
| 1102   | No file  | `a097f1a661bb`  |
| 1096   | No file  | `a097f1a661bb`  |
| 1088   | No file  | `a097f1a661bb`  |
| 1081   | No file  | `a097f1a661bb`  |
| 1076   | No file  | `a097f1a661bb`  |
| 1069   | No file  | `a097f1a661bb`  |
| 1064   | No file  | `a097f1a661bb`  |
| 1058   | No file  | `a097f1a661bb`  |
| 1051   | No file  | `a097f1a661bb`  |
| 1044   | No file  | `a097f1a661bb`  |
| 1036   | No file  | `a097f1a661bb`  |
| 1026   | No file  | `a097f1a661bb`  |
| 1016   | No file  | `a097f1a661bb`  |
| 1009   | No file  | `a097f1a661bb`  |
| 1005   | No file  | `a097f1a661bb`  |
| 1000   | No file  | `a097f1a661bb`  |
| 998    | No file  | `a097f1a661bb`  |
| 990    | No file  | `a097f1a661bb`  |
| 979    | No file  | `a097f1a661bb`  |
| 972    | No file  | `a097f1a661bb`  |
| 963    | No file  | `a097f1a661bb`  |
| 955    | No file  | `a097f1a661bb`  |
| 946    | No file  | `a097f1a661bb`  |
| 938    | No file  | `a097f1a661bb`  |
| 927    | No file  | `a097f1a661bb`  |
| 911    | No file  | `a097f1a661bb`  |
| 904    | No file  | `a097f1a661bb`  |
| 899    | No file  | `a097f1a661bb`  |
| 894    | No file  | `a097f1a661bb`  |
| 885    | No file  | `a097f1a661bb`  |
| 879    | No file  | `a097f1a661bb`  |
| 872    | No file  | `a097f1a661bb`  |
| 864    | No file  | `a097f1a661bb`  |
| 855    | No file  | `a097f1a661bb`  |
| 853    | No file  | `a097f1a661bb`  |
| 845    | No file  | `a097f1a661bb`  |
| 837    | No file  | `a097f1a661bb`  |
| 829    | No file  | `a097f1a661bb`  |
| 822    | No file  | `a097f1a661bb`  |
| 814    | No file  | `a097f1a661bb`  |
| 805    | No file  | `a097f1a661bb`  |
| 794    | No file  | `a097f1a661bb`  |
| 787    | No file  | `a097f1a661bb`  |
| 780    | No file  | `a097f1a661bb`  |
| 771    | No file  | `a097f1a661bb`  |
| 760    | No file  | `a097f1a661bb`  |
| 748    | No file  | `a097f1a661bb`  |
| 741    | No file  | `a097f1a661bb`  |
| 736    | No file  | `a097f1a661bb`  |
| 731    | No file  | `a097f1a661bb`  |
| 723    | No file  | `a097f1a661bb`  |
| 711    | No file  | `a097f1a661bb`  |
| 707    | No file  | `a097f1a661bb`  |
| 697    | No file  | `a097f1a661bb`  |
| 689    | No file  | `a097f1a661bb`  |
| 683    | No file  | `a097f1a661bb`  |
| 678    | No file  | `a097f1a661bb`  |
| 670    | No file  | `a097f1a661bb`  |
| 661    | No file  | `a097f1a661bb`  |
| 656    | No file  | `a097f1a661bb`  |
| 652    | No file  | `a097f1a661bb`  |
| 643    | No file  | `a097f1a661bb`  |
| 637    | No file  | `a097f1a661bb`  |
| 630    | No file  | `a097f1a661bb`  |
| 627    | No file  | `a097f1a661bb`  |
| 621    | No file  | `a097f1a661bb`  |
| 617    | No file  | `a097f1a661bb`  |
| 615    | No file  | `a097f1a661bb`  |
| 606    | No file  | `a097f1a661bb`  |
| 599    | No file  | `a097f1a661bb`  |
| 592    | No file  | `a097f1a661bb`  |
| 586    | No file  | `a097f1a661bb`  |
| 577    | No file  | `a097f1a661bb`  |
| 569    | No file  | `a097f1a661bb`  |
| 561    | No file  | `a097f1a661bb`  |
| 554    | No file  | `a097f1a661bb`  |
| 542    | No file  | `a097f1a661bb`  |
| 532    | No file  | `a097f1a661bb`  |
| 531    | No file  | `a097f1a661bb`  |
| 526    | No file  | `a097f1a661bb`  |
| 521    | No file  | `a097f1a661bb`  |
| 517    | No file  | `a097f1a661bb`  |
| 510    | No file  | `a097f1a661bb`  |
| 508    | No file  | `a097f1a661bb`  |
| 504    | No file  | `a097f1a661bb`  |
| 497    | No file  | `a097f1a661bb`  |
| 491    | No file  | `a097f1a661bb`  |
| 485    | No file  | `a097f1a661bb`  |
| 478    | No file  | `a097f1a661bb`  |
| 472    | No file  | `a097f1a661bb`  |
| 466    | No file  | `a097f1a661bb`  |
| 457    | No file  | `a097f1a661bb`  |
| 452    | No file  | `a097f1a661bb`  |
| 449    | No file  | `a097f1a661bb`  |
| 435    | No file  | `a097f1a661bb`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                       |
| --------------------- | -------- | ------------------------------------------ |
| `languagedata_en.loc` | Optional | Character names of `character_key`, LOC type 6 |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of class characters                    |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (12 bytes)

| Offset  | Type | Field         | Notes                                                              |
| ------- | ---- | ------------- | ------------------------------------------------------------------ |
| `+0x00` | u32  | character_key | Player character key (`1` Warrior, `2` Ranger, ...)                 |
| `+0x04` | f32  | zoom_in_max   | `10` to `60` on client 3482, in steps of `10`                      |
| `+0x08` | f32  | zoom_out_max  | `10` to `100` on client 3482                                       |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (10 bytes)

| Offset  | Type | Field         | Notes                                                              |
| ------- | ---- | ------------- | ------------------------------------------------------------------ |
| `+0x00` | u16  | character_key | |
| `+0x02` | f32  | zoom_in_max | |
| `+0x06` | f32  | zoom_out_max | |

## Field Names

The names are the `CharacterKey`, `ZoomInMax` and `ZoomOutMax` columns of
the `CharacterLobby_Table` sheet of the version 1784 server datasheets, in
that order; the sheet's `CharName` column (Korean character names such as
`PC-워리어`) is not compiled. The client 1784 file holds 44 rows and all 44
match the sheet on both zoom values. The sheet lists key `29` twice (the
young and the old Wizard, both `50` and `100`); the file holds it once.

On client 3482, 23 of the 24 keys the file shares with the sheet match;
key `29` holds `20` and `50` there. The keys `10`, `11`, `17`, `31` and
`33` to `36` are newer than the sheet, and the sheet's keys `65001` to
`65020` (NPC lobby characters such as `클리프`) are not in the file.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/client_tables.py`, with
  the character name next to the key.

## Open Questions

### Zoom Unit

`zoom_in_max` and `zoom_out_max` keep their sheet names. No client Lua
file reads the table, so whether the values are a camera distance or a
zoom step is open. Two rows of client 3482 hold a larger `zoom_in_max`
than `zoom_out_max` (key `11`: `30` and `10`, key `24`: `60` and `50`),
so the two may not be the near and far end of one range.
