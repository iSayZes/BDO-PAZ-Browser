# `guildteambattle.bss` Format

## Purpose

The arenas of the guild team battle: per territory the box the fight takes
place in, where each team starts and where its door is. Three skills for the
winners and the ring-out time stand once in front. Client 2567 and later do
not ship the file.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                  | Bytes | Records | Row bytes |
| ------ | ------------- | --------------------- | ----- | ------- | --------- |
| 4      | 822 and later | `guildteambattle.bss` | 298   | 3 Row   | 86        |
| 3      | 805 to 814    | `guildteambattle.bss` | 226   | 3 Row   | 62        |
| 2      | 771 to 794    | `guildteambattle.bss` | 210   | 3 Row   | 62        |
| 1      | 760           | `guildteambattle.bss` | 306   | 3 Row   | 94        |

| Layout | File                  | Known          | Unknown    |
| ------ | --------------------- | -------------- | ---------- |
| 4      | `guildteambattle.bss` | 298 B (100.0%) | 0 B (0.0%) |
| 3      | `guildteambattle.bss` | 226 B (100.0%) | 0 B (0.0%) |
| 2      | `guildteambattle.bss` | 210 B (100.0%) | 0 B (0.0%) |
| 1      | `guildteambattle.bss` | 306 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `5ec4e03fa410`  |
| 3561   | No file  | `5ec4e03fa410`  |
| 3537   | No file  | `5ec4e03fa410`  |
| 3483   | No file  | `5ec4e03fa410`  |
| 3482   | No file  | `5ec4e03fa410`  |
| 3474   | No file  | `5ec4e03fa410`  |
| 3473   | No file  | `5ec4e03fa410`  |
| 3464   | No file  | `5ec4e03fa410`  |
| 3458   | No file  | `5ec4e03fa410`  |
| 3454   | No file  | `5ec4e03fa410`  |
| 3444   | No file  | `5ec4e03fa410`  |
| 3435   | No file  | `5ec4e03fa410`  |
| 3426   | No file  | `5ec4e03fa410`  |
| 3418   | No file  | `5ec4e03fa410`  |
| 3412   | No file  | `5ec4e03fa410`  |
| 3402   | No file  | `5ec4e03fa410`  |
| 3396   | No file  | `5ec4e03fa410`  |
| 3387   | No file  | `5ec4e03fa410`  |
| 3381   | No file  | `5ec4e03fa410`  |
| 3373   | No file  | `5ec4e03fa410`  |
| 3364   | No file  | `5ec4e03fa410`  |
| 3356   | No file  | `5ec4e03fa410`  |
| 3349   | No file  | `5ec4e03fa410`  |
| 3342   | No file  | `5ec4e03fa410`  |
| 3335   | No file  | `5ec4e03fa410`  |
| 3326   | No file  | `5ec4e03fa410`  |
| 3321   | No file  | `5ec4e03fa410`  |
| 3314   | No file  | `5ec4e03fa410`  |
| 3303   | No file  | `5ec4e03fa410`  |
| 3302   | No file  | `5ec4e03fa410`  |
| 3293   | No file  | `5ec4e03fa410`  |
| 3283   | No file  | `5ec4e03fa410`  |
| 3275   | No file  | `5ec4e03fa410`  |
| 3267   | No file  | `5ec4e03fa410`  |
| 3258   | No file  | `5ec4e03fa410`  |
| 3251   | No file  | `5ec4e03fa410`  |
| 3242   | No file  | `5ec4e03fa410`  |
| 3235   | No file  | `5ec4e03fa410`  |
| 3229   | No file  | `5ec4e03fa410`  |
| 3212   | No file  | `5ec4e03fa410`  |
| 3203   | No file  | `5ec4e03fa410`  |
| 3193   | No file  | `5ec4e03fa410`  |
| 3186   | No file  | `5ec4e03fa410`  |
| 3177   | No file  | `5ec4e03fa410`  |
| 3169   | No file  | `5ec4e03fa410`  |
| 3158   | No file  | `5ec4e03fa410`  |
| 3151   | No file  | `5ec4e03fa410`  |
| 3144   | No file  | `5ec4e03fa410`  |
| 3133   | No file  | `5ec4e03fa410`  |
| 3125   | No file  | `5ec4e03fa410`  |
| 3118   | No file  | `5ec4e03fa410`  |
| 3111   | No file  | `5ec4e03fa410`  |
| 3103   | No file  | `5ec4e03fa410`  |
| 3095   | No file  | `5ec4e03fa410`  |
| 3086   | No file  | `5ec4e03fa410`  |
| 3072   | No file  | `5ec4e03fa410`  |
| 3062   | No file  | `5ec4e03fa410`  |
| 3052   | No file  | `5ec4e03fa410`  |
| 3045   | No file  | `5ec4e03fa410`  |
| 3037   | No file  | `5ec4e03fa410`  |
| 3030   | No file  | `5ec4e03fa410`  |
| 3021   | No file  | `5ec4e03fa410`  |
| 3012   | No file  | `5ec4e03fa410`  |
| 3002   | No file  | `5ec4e03fa410`  |
| 2995   | No file  | `5ec4e03fa410`  |
| 2987   | No file  | `5ec4e03fa410`  |
| 2978   | No file  | `5ec4e03fa410`  |
| 2970   | No file  | `5ec4e03fa410`  |
| 2959   | No file  | `5ec4e03fa410`  |
| 2951   | No file  | `5ec4e03fa410`  |
| 2942   | No file  | `5ec4e03fa410`  |
| 2935   | No file  | `5ec4e03fa410`  |
| 2932   | No file  | `5ec4e03fa410`  |
| 2923   | No file  | `5ec4e03fa410`  |
| 2919   | No file  | `5ec4e03fa410`  |
| 2907   | No file  | `5ec4e03fa410`  |
| 2900   | No file  | `5ec4e03fa410`  |
| 2891   | No file  | `5ec4e03fa410`  |
| 2882   | No file  | `5ec4e03fa410`  |
| 2872   | No file  | `5ec4e03fa410`  |
| 2863   | No file  | `5ec4e03fa410`  |
| 2855   | No file  | `5ec4e03fa410`  |
| 2849   | No file  | `5ec4e03fa410`  |
| 2844   | No file  | `5ec4e03fa410`  |
| 2834   | No file  | `5ec4e03fa410`  |
| 2825   | No file  | `5ec4e03fa410`  |
| 2819   | No file  | `5ec4e03fa410`  |
| 2811   | No file  | `5ec4e03fa410`  |
| 2803   | No file  | `5ec4e03fa410`  |
| 2794   | No file  | `5ec4e03fa410`  |
| 2783   | No file  | `5ec4e03fa410`  |
| 2774   | No file  | `5ec4e03fa410`  |
| 2765   | No file  | `5ec4e03fa410`  |
| 2756   | No file  | `5ec4e03fa410`  |
| 2750   | No file  | `5ec4e03fa410`  |
| 2743   | No file  | `5ec4e03fa410`  |
| 2736   | No file  | `5ec4e03fa410`  |
| 2726   | No file  | `5ec4e03fa410`  |
| 2717   | No file  | `5ec4e03fa410`  |
| 2709   | No file  | `5ec4e03fa410`  |
| 2703   | No file  | `5ec4e03fa410`  |
| 2695   | No file  | `5ec4e03fa410`  |
| 2684   | No file  | `5ec4e03fa410`  |
| 2672   | No file  | `5ec4e03fa410`  |
| 2665   | No file  | `5ec4e03fa410`  |
| 2657   | No file  | `5ec4e03fa410`  |
| 2649   | No file  | `5ec4e03fa410`  |
| 2644   | No file  | `5ec4e03fa410`  |
| 2637   | No file  | `5ec4e03fa410`  |
| 2629   | No file  | `5ec4e03fa410`  |
| 2619   | No file  | `5ec4e03fa410`  |
| 2612   | No file  | `5ec4e03fa410`  |
| 2606   | No file  | `5ec4e03fa410`  |
| 2602   | No file  | `5ec4e03fa410`  |
| 2601   | No file  | `5ec4e03fa410`  |
| 2592   | No file  | `5ec4e03fa410`  |
| 2583   | No file  | `5ec4e03fa410`  |
| 2575   | No file  | `5ec4e03fa410`  |
| 2567   | No file  | `5ec4e03fa410`  |
| 2560   | Layout 4 | `5ec4e03fa410`  |
| 2553   | Layout 4 | `5ec4e03fa410`  |
| 2545   | Layout 4 | `5ec4e03fa410`  |
| 2538   | Layout 4 | `5ec4e03fa410`  |
| 2529   | Layout 4 | `5ec4e03fa410`  |
| 2519   | Layout 4 | `5ec4e03fa410`  |
| 2513   | Layout 4 | `5ec4e03fa410`  |
| 2510   | Layout 4 | `5ec4e03fa410`  |
| 2507   | Layout 4 | `5ec4e03fa410`  |
| 2503   | Layout 4 | `5ec4e03fa410`  |
| 2498   | Layout 4 | `5ec4e03fa410`  |
| 2492   | Layout 4 | `5ec4e03fa410`  |
| 2487   | Layout 4 | `5ec4e03fa410`  |
| 2480   | Layout 4 | `5ec4e03fa410`  |
| 2474   | Layout 4 | `5ec4e03fa410`  |
| 2468   | Layout 4 | `5ec4e03fa410`  |
| 2460   | Layout 4 | `5ec4e03fa410`  |
| 2453   | Layout 4 | `5ec4e03fa410`  |
| 2444   | Layout 4 | `5ec4e03fa410`  |
| 2438   | Layout 4 | `5ec4e03fa410`  |
| 2434   | Layout 4 | `5ec4e03fa410`  |
| 2429   | Layout 4 | `5ec4e03fa410`  |
| 2421   | Layout 4 | `5ec4e03fa410`  |
| 2414   | Layout 4 | `5ec4e03fa410`  |
| 2407   | Layout 4 | `5ec4e03fa410`  |
| 2401   | Layout 4 | `5ec4e03fa410`  |
| 2397   | Layout 4 | `5ec4e03fa410`  |
| 2393   | Layout 4 | `5ec4e03fa410`  |
| 2384   | Layout 4 | `5ec4e03fa410`  |
| 2378   | Layout 4 | `5ec4e03fa410`  |
| 2372   | Layout 4 | `5ec4e03fa410`  |
| 2358   | Layout 4 | `5ec4e03fa410`  |
| 2352   | Layout 4 | `5ec4e03fa410`  |
| 2347   | Layout 4 | `5ec4e03fa410`  |
| 2343   | Layout 4 | `5ec4e03fa410`  |
| 2335   | Layout 4 | `5ec4e03fa410`  |
| 2327   | Layout 4 | `5ec4e03fa410`  |
| 2324   | Layout 4 | `5ec4e03fa410`  |
| 2319   | Layout 4 | `5ec4e03fa410`  |
| 2313   | Layout 4 | `5ec4e03fa410`  |
| 2308   | Layout 4 | `5ec4e03fa410`  |
| 2302   | Layout 4 | `5ec4e03fa410`  |
| 2295   | Layout 4 | `5ec4e03fa410`  |
| 2290   | Layout 4 | `5ec4e03fa410`  |
| 2284   | Layout 4 | `5ec4e03fa410`  |
| 2276   | Layout 4 | `5ec4e03fa410`  |
| 2269   | Layout 4 | `5ec4e03fa410`  |
| 2259   | Layout 4 | `5ec4e03fa410`  |
| 2250   | Layout 4 | `5ec4e03fa410`  |
| 2243   | Layout 4 | `5ec4e03fa410`  |
| 2235   | Layout 4 | `5ec4e03fa410`  |
| 2229   | Layout 4 | `5ec4e03fa410`  |
| 2224   | Layout 4 | `5ec4e03fa410`  |
| 2218   | Layout 4 | `5ec4e03fa410`  |
| 2215   | Layout 4 | `5ec4e03fa410`  |
| 2207   | Layout 4 | `5ec4e03fa410`  |
| 2203   | Layout 4 | `5ec4e03fa410`  |
| 2196   | Layout 4 | `5ec4e03fa410`  |
| 2192   | Layout 4 | `5ec4e03fa410`  |
| 2189   | Layout 4 | `5ec4e03fa410`  |
| 2183   | Layout 4 | `5ec4e03fa410`  |
| 2179   | Layout 4 | `5ec4e03fa410`  |
| 2171   | Layout 4 | `5ec4e03fa410`  |
| 2163   | Layout 4 | `5ec4e03fa410`  |
| 2156   | Layout 4 | `5ec4e03fa410`  |
| 2151   | Layout 4 | `5ec4e03fa410`  |
| 2147   | Layout 4 | `5ec4e03fa410`  |
| 2142   | Layout 4 | `5ec4e03fa410`  |
| 2138   | Layout 4 | `5ec4e03fa410`  |
| 2134   | Layout 4 | `5ec4e03fa410`  |
| 2130   | Layout 4 | `5ec4e03fa410`  |
| 2122   | Layout 4 | `5ec4e03fa410`  |
| 2107   | Layout 4 | `5ec4e03fa410`  |
| 2098   | Layout 4 | `5ec4e03fa410`  |
| 2089   | Layout 4 | `5ec4e03fa410`  |
| 2081   | Layout 4 | `5ec4e03fa410`  |
| 2073   | Layout 4 | `5ec4e03fa410`  |
| 2067   | Layout 4 | `5ec4e03fa410`  |
| 2063   | Layout 4 | `5ec4e03fa410`  |
| 2059   | Layout 4 | `5ec4e03fa410`  |
| 2052   | Layout 4 | `5ec4e03fa410`  |
| 2044   | Layout 4 | `5ec4e03fa410`  |
| 2039   | Layout 4 | `5ec4e03fa410`  |
| 2032   | Layout 4 | `5ec4e03fa410`  |
| 2025   | Layout 4 | `5ec4e03fa410`  |
| 2011   | Layout 4 | `5ec4e03fa410`  |
| 2005   | Layout 4 | `5ec4e03fa410`  |
| 2000   | Layout 4 | `5ec4e03fa410`  |
| 1996   | Layout 4 | `5ec4e03fa410`  |
| 1991   | Layout 4 | `5ec4e03fa410`  |
| 1985   | Layout 4 | `5ec4e03fa410`  |
| 1980   | Layout 4 | `5ec4e03fa410`  |
| 1969   | Layout 4 | `5ec4e03fa410`  |
| 1964   | Layout 4 | `5ec4e03fa410`  |
| 1958   | Layout 4 | `5ec4e03fa410`  |
| 1950   | Layout 4 | `5ec4e03fa410`  |
| 1945   | Layout 4 | `5ec4e03fa410`  |
| 1937   | Layout 4 | `5ec4e03fa410`  |
| 1933   | Layout 4 | `5ec4e03fa410`  |
| 1927   | Layout 4 | `5ec4e03fa410`  |
| 1921   | Layout 4 | `5ec4e03fa410`  |
| 1914   | Layout 4 | `5ec4e03fa410`  |
| 1908   | Layout 4 | `5ec4e03fa410`  |
| 1897   | Layout 4 | `5ec4e03fa410`  |
| 1892   | Layout 4 | `5ec4e03fa410`  |
| 1886   | Layout 4 | `5ec4e03fa410`  |
| 1881   | Layout 4 | `5ec4e03fa410`  |
| 1871   | Layout 4 | `5ec4e03fa410`  |
| 1866   | Layout 4 | `5ec4e03fa410`  |
| 1862   | Layout 4 | `5ec4e03fa410`  |
| 1854   | Layout 4 | `5ec4e03fa410`  |
| 1846   | Layout 4 | `5ec4e03fa410`  |
| 1838   | Layout 4 | `5ec4e03fa410`  |
| 1832   | Layout 4 | `5ec4e03fa410`  |
| 1826   | Layout 4 | `5ec4e03fa410`  |
| 1822   | Layout 4 | `5ec4e03fa410`  |
| 1818   | Layout 4 | `5ec4e03fa410`  |
| 1804   | Layout 4 | `5ec4e03fa410`  |
| 1794   | Layout 4 | `5ec4e03fa410`  |
| 1790   | Layout 4 | `5ec4e03fa410`  |
| 1784   | Layout 4 | `5ec4e03fa410`  |
| 1774   | Layout 4 | `5ec4e03fa410`  |
| 1771   | Layout 4 | `5ec4e03fa410`  |
| 1762   | Layout 4 | `5ec4e03fa410`  |
| 1759   | Layout 4 | `5ec4e03fa410`  |
| 1754   | Layout 4 | `5ec4e03fa410`  |
| 1749   | Layout 4 | `5ec4e03fa410`  |
| 1743   | Layout 4 | `5ec4e03fa410`  |
| 1737   | Layout 4 | `5ec4e03fa410`  |
| 1731   | Layout 4 | `5ec4e03fa410`  |
| 1725   | Layout 4 | `5ec4e03fa410`  |
| 1717   | Layout 4 | `5ec4e03fa410`  |
| 1710   | Layout 4 | `5ec4e03fa410`  |
| 1704   | Layout 4 | `5ec4e03fa410`  |
| 1698   | Layout 4 | `5ec4e03fa410`  |
| 1690   | Layout 4 | `5ec4e03fa410`  |
| 1685   | Layout 4 | `5ec4e03fa410`  |
| 1680   | Layout 4 | `5ec4e03fa410`  |
| 1674   | Layout 4 | `5ec4e03fa410`  |
| 1668   | Layout 4 | `5ec4e03fa410`  |
| 1659   | Layout 4 | `5ec4e03fa410`  |
| 1649   | Layout 4 | `5ec4e03fa410`  |
| 1642   | Layout 4 | `5ec4e03fa410`  |
| 1636   | Layout 4 | `5ec4e03fa410`  |
| 1628   | Layout 4 | `5ec4e03fa410`  |
| 1622   | Layout 4 | `5ec4e03fa410`  |
| 1614   | Layout 4 | `5ec4e03fa410`  |
| 1608   | Layout 4 | `5ec4e03fa410`  |
| 1602   | Layout 4 | `5ec4e03fa410`  |
| 1598   | Layout 4 | `5ec4e03fa410`  |
| 1594   | Layout 4 | `5ec4e03fa410`  |
| 1590   | Layout 4 | `5ec4e03fa410`  |
| 1587   | Layout 4 | `5ec4e03fa410`  |
| 1584   | Layout 4 | `5ec4e03fa410`  |
| 1579   | Layout 4 | `5ec4e03fa410`  |
| 1572   | Layout 4 | `5ec4e03fa410`  |
| 1565   | Layout 4 | `5ec4e03fa410`  |
| 1559   | Layout 4 | `5ec4e03fa410`  |
| 1554   | Layout 4 | `5ec4e03fa410`  |
| 1547   | Layout 4 | `5ec4e03fa410`  |
| 1537   | Layout 4 | `5ec4e03fa410`  |
| 1529   | Layout 4 | `5ec4e03fa410`  |
| 1524   | Layout 4 | `5ec4e03fa410`  |
| 1519   | Layout 4 | `5ec4e03fa410`  |
| 1509   | Layout 4 | `5ec4e03fa410`  |
| 1506   | Layout 4 | `5ec4e03fa410`  |
| 1504   | Layout 4 | `5ec4e03fa410`  |
| 1500   | Layout 4 | `5ec4e03fa410`  |
| 1493   | Layout 4 | `5ec4e03fa410`  |
| 1489   | Layout 4 | `5ec4e03fa410`  |
| 1485   | Layout 4 | `5ec4e03fa410`  |
| 1481   | Layout 4 | `5ec4e03fa410`  |
| 1474   | Layout 4 | `5ec4e03fa410`  |
| 1466   | Layout 4 | `5ec4e03fa410`  |
| 1462   | Layout 4 | `5ec4e03fa410`  |
| 1459   | Layout 4 | `5ec4e03fa410`  |
| 1453   | Layout 4 | `5ec4e03fa410`  |
| 1450   | Layout 4 | `5ec4e03fa410`  |
| 1445   | Layout 4 | `5ec4e03fa410`  |
| 1439   | Layout 4 | `5ec4e03fa410`  |
| 1433   | Layout 4 | `5ec4e03fa410`  |
| 1430   | Layout 4 | `5ec4e03fa410`  |
| 1426   | Layout 4 | `5ec4e03fa410`  |
| 1421   | Layout 4 | `5ec4e03fa410`  |
| 1417   | Layout 4 | `5ec4e03fa410`  |
| 1416   | Layout 4 | `5ec4e03fa410`  |
| 1409   | Layout 4 | `5ec4e03fa410`  |
| 1405   | Layout 4 | `5ec4e03fa410`  |
| 1401   | Layout 4 | `5ec4e03fa410`  |
| 1396   | Layout 4 | `5ec4e03fa410`  |
| 1391   | Layout 4 | `5ec4e03fa410`  |
| 1390   | Layout 4 | `5ec4e03fa410`  |
| 1386   | Layout 4 | `5ec4e03fa410`  |
| 1381   | Layout 4 | `5ec4e03fa410`  |
| 1379   | Layout 4 | `5ec4e03fa410`  |
| 1372   | Layout 4 | `5ec4e03fa410`  |
| 1366   | Layout 4 | `5ec4e03fa410`  |
| 1364   | Layout 4 | `5ec4e03fa410`  |
| 1363   | Layout 4 | `5ec4e03fa410`  |
| 1360   | Layout 4 | `5ec4e03fa410`  |
| 1358   | Layout 4 | `5ec4e03fa410`  |
| 1355   | Layout 4 | `5ec4e03fa410`  |
| 1351   | Layout 4 | `5ec4e03fa410`  |
| 1348   | Layout 4 | `5ec4e03fa410`  |
| 1346   | Layout 4 | `5ec4e03fa410`  |
| 1341   | Layout 4 | `5ec4e03fa410`  |
| 1340   | Layout 4 | `5ec4e03fa410`  |
| 1338   | Layout 4 | `5ec4e03fa410`  |
| 1335   | Layout 4 | `5ec4e03fa410`  |
| 1333   | Layout 4 | `5ec4e03fa410`  |
| 1329   | Layout 4 | `5ec4e03fa410`  |
| 1327   | Layout 4 | `5ec4e03fa410`  |
| 1324   | Layout 4 | `5ec4e03fa410`  |
| 1321   | Layout 4 | `5ec4e03fa410`  |
| 1319   | Layout 4 | `5ec4e03fa410`  |
| 1318   | Layout 4 | `5ec4e03fa410`  |
| 1316   | Layout 4 | `5ec4e03fa410`  |
| 1313   | Layout 4 | `5ec4e03fa410`  |
| 1311   | Layout 4 | `5ec4e03fa410`  |
| 1309   | Layout 4 | `5ec4e03fa410`  |
| 1304   | Layout 4 | `5ec4e03fa410`  |
| 1292   | Layout 4 | `5ec4e03fa410`  |
| 1286   | Layout 4 | `5ec4e03fa410`  |
| 1280   | Layout 4 | `5ec4e03fa410`  |
| 1276   | Layout 4 | `5ec4e03fa410`  |
| 1267   | Layout 4 | `5ec4e03fa410`  |
| 1261   | Layout 4 | `5ec4e03fa410`  |
| 1256   | Layout 4 | `5ec4e03fa410`  |
| 1250   | Layout 4 | `5ec4e03fa410`  |
| 1246   | Layout 4 | `5ec4e03fa410`  |
| 1239   | Layout 4 | `5ec4e03fa410`  |
| 1230   | Layout 4 | `5ec4e03fa410`  |
| 1226   | Layout 4 | `5ec4e03fa410`  |
| 1220   | Layout 4 | `5ec4e03fa410`  |
| 1217   | Layout 4 | `5ec4e03fa410`  |
| 1211   | Layout 4 | `5ec4e03fa410`  |
| 1210   | Layout 4 | `5ec4e03fa410`  |
| 1208   | Layout 4 | `5ec4e03fa410`  |
| 1203   | Layout 4 | `5ec4e03fa410`  |
| 1197   | Layout 4 | `5ec4e03fa410`  |
| 1194   | Layout 4 | `5ec4e03fa410`  |
| 1192   | Layout 4 | `5ec4e03fa410`  |
| 1187   | Layout 4 | `5ec4e03fa410`  |
| 1183   | Layout 4 | `5ec4e03fa410`  |
| 1177   | Layout 4 | `5ec4e03fa410`  |
| 1173   | Layout 4 | `5ec4e03fa410`  |
| 1167   | Layout 4 | `5ec4e03fa410`  |
| 1164   | Layout 4 | `5ec4e03fa410`  |
| 1156   | Layout 4 | `5ec4e03fa410`  |
| 1149   | Layout 4 | `5ec4e03fa410`  |
| 1144   | Layout 4 | `5ec4e03fa410`  |
| 1137   | Layout 4 | `5ec4e03fa410`  |
| 1132   | Layout 4 | `5ec4e03fa410`  |
| 1127   | Layout 4 | `5ec4e03fa410`  |
| 1122   | Layout 4 | `5ec4e03fa410`  |
| 1118   | Layout 4 | `5ec4e03fa410`  |
| 1114   | Layout 4 | `5ec4e03fa410`  |
| 1109   | Layout 4 | `5ec4e03fa410`  |
| 1102   | Layout 4 | `5ec4e03fa410`  |
| 1096   | Layout 4 | `5ec4e03fa410`  |
| 1088   | Layout 4 | `5ec4e03fa410`  |
| 1081   | Layout 4 | `5ec4e03fa410`  |
| 1076   | Layout 4 | `5ec4e03fa410`  |
| 1069   | Layout 4 | `5ec4e03fa410`  |
| 1064   | Layout 4 | `5ec4e03fa410`  |
| 1058   | Layout 4 | `5ec4e03fa410`  |
| 1051   | Layout 4 | `5ec4e03fa410`  |
| 1044   | Layout 4 | `5ec4e03fa410`  |
| 1036   | Layout 4 | `5ec4e03fa410`  |
| 1026   | Layout 4 | `5ec4e03fa410`  |
| 1016   | Layout 4 | `5ec4e03fa410`  |
| 1009   | Layout 4 | `5ec4e03fa410`  |
| 1005   | Layout 4 | `5ec4e03fa410`  |
| 1000   | Layout 4 | `5ec4e03fa410`  |
| 998    | Layout 4 | `5ec4e03fa410`  |
| 990    | Layout 4 | `5ec4e03fa410`  |
| 979    | Layout 4 | `5ec4e03fa410`  |
| 972    | Layout 4 | `5ec4e03fa410`  |
| 963    | Layout 4 | `5ec4e03fa410`  |
| 955    | Layout 4 | `5ec4e03fa410`  |
| 946    | Layout 4 | `5ec4e03fa410`  |
| 938    | Layout 4 | `5ec4e03fa410`  |
| 927    | Layout 4 | `5ec4e03fa410`  |
| 911    | Layout 4 | `5ec4e03fa410`  |
| 904    | Layout 4 | `5ec4e03fa410`  |
| 899    | Layout 4 | `5ec4e03fa410`  |
| 894    | Layout 4 | `5ec4e03fa410`  |
| 885    | Layout 4 | `5ec4e03fa410`  |
| 879    | Layout 4 | `5ec4e03fa410`  |
| 872    | Layout 4 | `5ec4e03fa410`  |
| 864    | Layout 4 | `5ec4e03fa410`  |
| 855    | Layout 4 | `5ec4e03fa410`  |
| 853    | Layout 4 | `5ec4e03fa410`  |
| 845    | Layout 4 | `5ec4e03fa410`  |
| 837    | Layout 4 | `5ec4e03fa410`  |
| 829    | Layout 4 | `5ec4e03fa410`  |
| 822    | Layout 4 | `5ec4e03fa410`  |
| 814    | Layout 3 | `5ec4e03fa410`  |
| 805    | Layout 3 | `5ec4e03fa410`  |
| 794    | Layout 2 | `5ec4e03fa410`  |
| 787    | Layout 2 | `5ec4e03fa410`  |
| 780    | Layout 2 | `5ec4e03fa410`  |
| 771    | Layout 2 | `5ec4e03fa410`  |
| 760    | Layout 1 | `5ec4e03fa410`  |
| 748    | No file  | `5ec4e03fa410`  |
| 741    | No file  | `5ec4e03fa410`  |
| 736    | No file  | `5ec4e03fa410`  |
| 731    | No file  | `5ec4e03fa410`  |
| 723    | No file  | `5ec4e03fa410`  |
| 711    | No file  | `5ec4e03fa410`  |
| 707    | No file  | `5ec4e03fa410`  |
| 697    | No file  | `5ec4e03fa410`  |
| 689    | No file  | `5ec4e03fa410`  |
| 683    | No file  | `5ec4e03fa410`  |
| 678    | No file  | `5ec4e03fa410`  |
| 670    | No file  | `5ec4e03fa410`  |
| 661    | No file  | `5ec4e03fa410`  |
| 656    | No file  | `5ec4e03fa410`  |
| 652    | No file  | `5ec4e03fa410`  |
| 643    | No file  | `5ec4e03fa410`  |
| 637    | No file  | `5ec4e03fa410`  |
| 630    | No file  | `5ec4e03fa410`  |
| 627    | No file  | `5ec4e03fa410`  |
| 621    | No file  | `5ec4e03fa410`  |
| 617    | No file  | `5ec4e03fa410`  |
| 615    | No file  | `5ec4e03fa410`  |
| 606    | No file  | `5ec4e03fa410`  |
| 599    | No file  | `5ec4e03fa410`  |
| 592    | No file  | `5ec4e03fa410`  |
| 586    | No file  | `5ec4e03fa410`  |
| 577    | No file  | `5ec4e03fa410`  |
| 569    | No file  | `5ec4e03fa410`  |
| 561    | No file  | `5ec4e03fa410`  |
| 554    | No file  | `5ec4e03fa410`  |
| 542    | No file  | `5ec4e03fa410`  |
| 532    | No file  | `5ec4e03fa410`  |
| 531    | No file  | `5ec4e03fa410`  |
| 526    | No file  | `5ec4e03fa410`  |
| 521    | No file  | `5ec4e03fa410`  |
| 517    | No file  | `5ec4e03fa410`  |
| 510    | No file  | `5ec4e03fa410`  |
| 508    | No file  | `5ec4e03fa410`  |
| 504    | No file  | `5ec4e03fa410`  |
| 497    | No file  | `5ec4e03fa410`  |
| 491    | No file  | `5ec4e03fa410`  |
| 485    | No file  | `5ec4e03fa410`  |
| 478    | No file  | `5ec4e03fa410`  |
| 472    | No file  | `5ec4e03fa410`  |
| 466    | No file  | `5ec4e03fa410`  |
| 457    | No file  | `5ec4e03fa410`  |
| 452    | No file  | `5ec4e03fa410`  |
| 449    | No file  | `5ec4e03fa410`  |
| 435    | No file  | `5ec4e03fa410`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                       |
| --------------------- | -------- | ---------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Territory names, LOC type 12, and skill names, LOC type 1  |

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset              | Type         | Field                              | Notes                                                 |
| ------------------- | ------------ | ---------------------------------- | ----------------------------------------------------- |
| `+0x00`             | char[4]      | magic                              | ASCII `PABR`                                          |
| `+0x04`             | u32          | attack_win_buff_skill_no           | Skill `65073`, for a win of the attack team           |
| `+0x08`             | u32          | attack_no_battle_win_buff_skill_no | Skill `65074`, for a win without a fight              |
| `+0x0C`             | u32          | defence_win_buff_skill_no          | Skill `65075`, for a win of the defense team          |
| `+0x10`             | i64          | ringout_time                       | `5300` on every client                                |
| `+0x18`             | u32          | count                              | Number of rows, `3` on every client                   |
| `+0x1C`             | Row[count]   | rows                               | See Row                                               |
| `rows+0x00`         | String Table | string_table                       | See String Table                                      |
| `string_table+0x00` | u32          | table_start                        | Offset of the string table, where the rows end        |
| `string_table+0x04` | u32          | zero                               | Always `0`                                            |

### Row (86 bytes)

| Offset  | Type   | Field                 | Notes                                                       |
| ------- | ------ | --------------------- | ----------------------------------------------------------- |
| `+0x00` | u16    | territory_key         | [`territoryinfo.bss`](territoryinfo_bss.md) key, `2` to `4` |
| `+0x02` | f32[3] | ringout_box_pos       | Center of the arena, world position                         |
| `+0x0E` | f32    | ringout_box_angle     | Degrees                                                     |
| `+0x12` | f32[3] | ringout_box_size      | Size of the arena                                           |
| `+0x1E` | f32[3] | attack_team_pos_1     | Start of the attack team                                    |
| `+0x2A` | f32[3] | defence_team_pos_1    | Start of the defense team                                   |
| `+0x36` | f32    | attack_team_angle_1   | Degrees                                                     |
| `+0x3A` | f32    | defence_team_angle_1  | Degrees                                                     |
| `+0x3E` | f32[3] | attack_team_door_pos  | World position                                              |
| `+0x4A` | f32[3] | defence_team_door_pos | World position                                              |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Layout 3

The row has no door positions. Only the Row differs from Layout 4.

### Row (62 bytes)

| Offset  | Type   | Field                | Notes |
| ------- | ------ | -------------------- | ----- |
| `+0x00` | u16    | territory_key        |       |
| `+0x02` | f32[3] | ringout_box_pos      |       |
| `+0x0E` | f32    | ringout_box_angle    |       |
| `+0x12` | f32[3] | ringout_box_size     |       |
| `+0x1E` | f32[3] | attack_team_pos_1    |       |
| `+0x2A` | f32[3] | defence_team_pos_1   |       |
| `+0x36` | f32    | attack_team_angle_1  |       |
| `+0x3A` | f32    | defence_team_angle_1 |       |

## Layout 2

The rows are those of Layout 3. The file has no magic and no string table.

### File Layout

| Offset  | Type       | Field                              | Notes |
| ------- | ---------- | ---------------------------------- | ----- |
| `+0x00` | u32        | attack_win_buff_skill_no           |       |
| `+0x04` | u32        | attack_no_battle_win_buff_skill_no |       |
| `+0x08` | u32        | defence_win_buff_skill_no          |       |
| `+0x0C` | i64        | ringout_time                       |       |
| `+0x14` | u32        | count                              |       |
| `+0x18` | Row[count] | rows                               |       |

### Row (62 bytes)

| Offset  | Type   | Field                | Notes |
| ------- | ------ | -------------------- | ----- |
| `+0x00` | u16    | territory_key        |       |
| `+0x02` | f32[3] | ringout_box_pos      |       |
| `+0x0E` | f32    | ringout_box_angle    |       |
| `+0x12` | f32[3] | ringout_box_size     |       |
| `+0x1E` | f32[3] | attack_team_pos_1    |       |
| `+0x2A` | f32[3] | defence_team_pos_1   |       |
| `+0x36` | f32    | attack_team_angle_1  |       |
| `+0x3A` | f32    | defence_team_angle_1 |       |

## Layout 1

Each team has a second position and a second angle. The file has no magic and
no string table.

### File Layout

| Offset  | Type       | Field                              | Notes |
| ------- | ---------- | ---------------------------------- | ----- |
| `+0x00` | u32        | attack_win_buff_skill_no           |       |
| `+0x04` | u32        | attack_no_battle_win_buff_skill_no |       |
| `+0x08` | u32        | defence_win_buff_skill_no          |       |
| `+0x0C` | i64        | ringout_time                       |       |
| `+0x14` | u32        | count                              |       |
| `+0x18` | Row[count] | rows                               |       |

### Row (94 bytes)

| Offset  | Type   | Field                | Notes |
| ------- | ------ | -------------------- | ----- |
| `+0x00` | u16    | territory_key        |       |
| `+0x02` | f32[3] | ringout_box_pos      |       |
| `+0x0E` | f32    | ringout_box_angle    |       |
| `+0x12` | f32[3] | ringout_box_size     |       |
| `+0x1E` | f32[3] | attack_team_pos_1    |       |
| `+0x2A` | f32[3] | attack_team_pos_2    |       |
| `+0x36` | f32[3] | defence_team_pos_1   |       |
| `+0x42` | f32[3] | defence_team_pos_2   |       |
| `+0x4E` | f32    | attack_team_angle_1  |       |
| `+0x52` | f32    | attack_team_angle_2  |       |
| `+0x56` | f32    | defence_team_angle_1 |       |
| `+0x5A` | f32    | defence_team_angle_2 |       |

## Field Names

The names come from two sheets of the version 1784 server datasheets.
`GuildTeamBattleGlobalInfo` has the three skills and `RingoutTime`.
`GuildTeamBattleTerritoryInfo` has `TerritoryKey`, `RingoutBoxPos`,
`RingoutBoxSize`, `AttackTeamPos1`, `AttackTeamPos2`, `DefenceTeamPos1`,
`DefenceTeamPos2`, `AttackTeamDoorPos` and `DefenceTeamDoorPos`. Every value
of the client 1784 file equals them. The angles are the fourth number of the
position cells. `AttackAttendBuffSkillNo` is not in the file.

The sheet has the same values in `AttackTeamPos1` and `AttackTeamPos2`. The
older clients show which one the later layouts keep: Layout 1 stores both,
and the positions and angles of client 771 equal the first of each pair on
client 760.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/siegeoption_tables.py`.
