# `servantexperience.dbss` Format

## Purpose

Level table of the mounts and ships (servants): one record per servant
character and level, with the EXP to the next level, max HP, stamina and
weight, the four movement stats and the dice that add a random bonus on each
level-up. Each record holds
the stat body of [experience.bss](../bss/experience_bss.md) in its middle. On client
3464 the file has 20,885 records for 418 servants.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes     | Records                                 | Row bytes |
| ------ | -------------- | ------------------------------ | --------- | --------------------------------------- | --------- |
| 2      | 3326 and later | `servantexperience.dbss`       | 8,360,280 | 62,655 Body String, 20,885 Level Record | 18        |
| 2      | 3326 and later | `servantexperienceoffset.dbss` | 250,624   | 20,885 Index Row                        | 12        |
| 1      | 1338 to 2907   | `servantexperience.dbss`       | 7,631,446 | 55,359 Body String, 18,453 Level Record | 18        |
| 1      | 1338 to 2907   | `servantexperienceoffset.dbss` | 221,440   | 18,453 Index Row                        | 12        |

| Layout | File                           | Known               | Unknown             |
| ------ | ------------------------------ | ------------------- | ------------------- |
| 2      | `servantexperience.dbss`       | 3,890,890 B (46.5%) | 4,469,390 B (53.5%) |
| 2      | `servantexperienceoffset.dbss` | 250,624 B (100.0%)  | 0 B (0.0%)          |
| 1      | `servantexperience.dbss`       | 3,424,162 B (44.9%) | 4,207,284 B (55.1%) |
| 1      | `servantexperienceoffset.dbss` | 221,440 B (100.0%)  | 0 B (0.0%)          |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3537   | Layout 2             | `ce553bc433e4`  |
| 3483   | Layout 2             | `2cd0e3840987`  |
| 3482   | Layout 2             | `ce553bc433e4`  |
| 3474   | Layout 2             | `ce553bc433e4`  |
| 3473   | Layout 2             | `ce553bc433e4`  |
| 3464   | Layout 2             | `ce553bc433e4`  |
| 3458   | Layout 2             | `ce553bc433e4`  |
| 3454   | Layout 2             | `ce553bc433e4`  |
| 3444   | Layout 2             | `ce553bc433e4`  |
| 3435   | Layout 2             | `ce553bc433e4`  |
| 3426   | Layout 2             | `ce553bc433e4`  |
| 3418   | Layout 2             | `ce553bc433e4`  |
| 3412   | Layout 2             | `ce553bc433e4`  |
| 3402   | Layout 2             | `ce553bc433e4`  |
| 3396   | Layout 2             | `ce553bc433e4`  |
| 3387   | Layout 2             | `ce553bc433e4`  |
| 3381   | Layout 2             | `ce553bc433e4`  |
| 3373   | Layout 2             | `ce553bc433e4`  |
| 3364   | Layout 2             | `ce553bc433e4`  |
| 3356   | Layout 2             | `ce553bc433e4`  |
| 3349   | Layout 2             | `ce553bc433e4`  |
| 3342   | Layout 2             | `ce553bc433e4`  |
| 3335   | Layout 2             | `ce553bc433e4`  |
| 3326   | Layout 2             | `ce553bc433e4`  |
| 3321   | No documented layout | `ce553bc433e4`  |
| 3314   | No documented layout | `ce553bc433e4`  |
| 3303   | No documented layout | `ce553bc433e4`  |
| 3302   | No documented layout | `ce553bc433e4`  |
| 3293   | No documented layout | `ce553bc433e4`  |
| 3283   | No documented layout | `ce553bc433e4`  |
| 3275   | No documented layout | `ce553bc433e4`  |
| 3267   | No documented layout | `ce553bc433e4`  |
| 3258   | No documented layout | `ce553bc433e4`  |
| 3251   | No documented layout | `ce553bc433e4`  |
| 3242   | No documented layout | `ce553bc433e4`  |
| 3235   | No documented layout | `ce553bc433e4`  |
| 3229   | No documented layout | `ce553bc433e4`  |
| 3212   | No documented layout | `ce553bc433e4`  |
| 3203   | No documented layout | `ce553bc433e4`  |
| 3193   | No documented layout | `ce553bc433e4`  |
| 3186   | No documented layout | `ce553bc433e4`  |
| 3177   | No documented layout | `ce553bc433e4`  |
| 3169   | No documented layout | `ce553bc433e4`  |
| 3158   | No documented layout | `ce553bc433e4`  |
| 3151   | No documented layout | `ce553bc433e4`  |
| 3144   | No documented layout | `ce553bc433e4`  |
| 3133   | No documented layout | `ce553bc433e4`  |
| 3125   | No documented layout | `ce553bc433e4`  |
| 3118   | No documented layout | `ce553bc433e4`  |
| 3111   | No documented layout | `ce553bc433e4`  |
| 3103   | No documented layout | `ce553bc433e4`  |
| 3095   | No documented layout | `ce553bc433e4`  |
| 3086   | No documented layout | `ce553bc433e4`  |
| 3072   | No documented layout | `ce553bc433e4`  |
| 3062   | No documented layout | `ce553bc433e4`  |
| 3052   | No documented layout | `ce553bc433e4`  |
| 3045   | No documented layout | `ce553bc433e4`  |
| 3037   | No documented layout | `ce553bc433e4`  |
| 3030   | No documented layout | `ce553bc433e4`  |
| 3021   | No documented layout | `ce553bc433e4`  |
| 3012   | No documented layout | `ce553bc433e4`  |
| 3002   | No documented layout | `ce553bc433e4`  |
| 2995   | No documented layout | `ce553bc433e4`  |
| 2987   | No documented layout | `ce553bc433e4`  |
| 2978   | No documented layout | `ce553bc433e4`  |
| 2970   | No documented layout | `ce553bc433e4`  |
| 2959   | No documented layout | `ce553bc433e4`  |
| 2951   | No documented layout | `ce553bc433e4`  |
| 2942   | No documented layout | `ce553bc433e4`  |
| 2935   | No documented layout | `ce553bc433e4`  |
| 2932   | No documented layout | `ce553bc433e4`  |
| 2923   | No documented layout | `ce553bc433e4`  |
| 2919   | No documented layout | `ce553bc433e4`  |
| 2907   | Layout 1             | `ce553bc433e4`  |
| 2900   | Layout 1             | `ce553bc433e4`  |
| 2891   | Layout 1             | `ce553bc433e4`  |
| 2882   | Layout 1             | `ce553bc433e4`  |
| 2872   | Layout 1             | `ce553bc433e4`  |
| 2863   | Layout 1             | `ce553bc433e4`  |
| 2855   | Layout 1             | `ce553bc433e4`  |
| 2849   | Layout 1             | `ce553bc433e4`  |
| 2844   | Layout 1             | `ce553bc433e4`  |
| 2834   | Layout 1             | `ce553bc433e4`  |
| 2825   | Layout 1             | `ce553bc433e4`  |
| 2819   | Layout 1             | `ce553bc433e4`  |
| 2811   | Layout 1             | `ce553bc433e4`  |
| 2803   | Layout 1             | `ce553bc433e4`  |
| 2794   | Layout 1             | `ce553bc433e4`  |
| 2783   | Layout 1             | `ce553bc433e4`  |
| 2774   | Layout 1             | `ce553bc433e4`  |
| 2765   | Layout 1             | `ce553bc433e4`  |
| 2756   | Layout 1             | `ce553bc433e4`  |
| 2750   | Layout 1             | `ce553bc433e4`  |
| 2743   | Layout 1             | `ce553bc433e4`  |
| 2736   | Layout 1             | `ce553bc433e4`  |
| 2726   | Layout 1             | `ce553bc433e4`  |
| 2717   | Layout 1             | `ce553bc433e4`  |
| 2709   | Layout 1             | `ce553bc433e4`  |
| 2703   | Layout 1             | `ce553bc433e4`  |
| 2695   | Layout 1             | `ce553bc433e4`  |
| 2684   | Layout 1             | `ce553bc433e4`  |
| 2672   | Layout 1             | `ce553bc433e4`  |
| 2665   | Layout 1             | `ce553bc433e4`  |
| 2657   | Layout 1             | `ce553bc433e4`  |
| 2649   | Layout 1             | `ce553bc433e4`  |
| 2644   | Layout 1             | `ce553bc433e4`  |
| 2637   | Layout 1             | `ce553bc433e4`  |
| 2629   | Layout 1             | `ce553bc433e4`  |
| 2619   | Layout 1             | `ce553bc433e4`  |
| 2612   | Layout 1             | `ce553bc433e4`  |
| 2606   | Layout 1             | `ce553bc433e4`  |
| 2602   | Layout 1             | `ce553bc433e4`  |
| 2601   | Layout 1             | `ce553bc433e4`  |
| 2592   | Layout 1             | `ce553bc433e4`  |
| 2583   | Layout 1             | `ce553bc433e4`  |
| 2575   | Layout 1             | `ce553bc433e4`  |
| 2567   | Layout 1             | `ce553bc433e4`  |
| 2560   | Layout 1             | `ce553bc433e4`  |
| 2553   | Layout 1             | `ce553bc433e4`  |
| 2545   | Layout 1             | `ce553bc433e4`  |
| 2538   | Layout 1             | `ce553bc433e4`  |
| 2529   | Layout 1             | `ce553bc433e4`  |
| 2519   | Layout 1             | `ce553bc433e4`  |
| 2513   | Layout 1             | `ce553bc433e4`  |
| 2510   | Layout 1             | `ce553bc433e4`  |
| 2507   | Layout 1             | `ce553bc433e4`  |
| 2503   | Layout 1             | `ce553bc433e4`  |
| 2498   | Layout 1             | `ce553bc433e4`  |
| 2492   | Layout 1             | `ce553bc433e4`  |
| 2487   | Layout 1             | `ce553bc433e4`  |
| 2480   | Layout 1             | `ce553bc433e4`  |
| 2474   | Layout 1             | `ce553bc433e4`  |
| 2468   | Layout 1             | `ce553bc433e4`  |
| 2460   | Layout 1             | `ce553bc433e4`  |
| 2453   | Layout 1             | `ce553bc433e4`  |
| 2444   | Layout 1             | `ce553bc433e4`  |
| 2438   | Layout 1             | `ce553bc433e4`  |
| 2434   | Layout 1             | `ce553bc433e4`  |
| 2429   | Layout 1             | `ce553bc433e4`  |
| 2421   | Layout 1             | `ce553bc433e4`  |
| 2414   | Layout 1             | `ce553bc433e4`  |
| 2407   | Layout 1             | `ce553bc433e4`  |
| 2401   | Layout 1             | `ce553bc433e4`  |
| 2397   | Layout 1             | `ce553bc433e4`  |
| 2393   | Layout 1             | `ce553bc433e4`  |
| 2384   | Layout 1             | `ce553bc433e4`  |
| 2378   | Layout 1             | `ce553bc433e4`  |
| 2372   | Layout 1             | `ce553bc433e4`  |
| 2358   | Layout 1             | `ce553bc433e4`  |
| 2352   | Layout 1             | `ce553bc433e4`  |
| 2347   | Layout 1             | `ce553bc433e4`  |
| 2343   | Layout 1             | `ce553bc433e4`  |
| 2335   | Layout 1             | `ce553bc433e4`  |
| 2327   | Layout 1             | `ce553bc433e4`  |
| 2324   | Layout 1             | `ce553bc433e4`  |
| 2319   | Layout 1             | `ce553bc433e4`  |
| 2313   | Layout 1             | `ce553bc433e4`  |
| 2308   | Layout 1             | `ce553bc433e4`  |
| 2302   | Layout 1             | `ce553bc433e4`  |
| 2295   | Layout 1             | `ce553bc433e4`  |
| 2290   | Layout 1             | `ce553bc433e4`  |
| 2284   | Layout 1             | `ce553bc433e4`  |
| 2276   | Layout 1             | `ce553bc433e4`  |
| 2269   | Layout 1             | `ce553bc433e4`  |
| 2259   | Layout 1             | `ce553bc433e4`  |
| 2250   | Layout 1             | `ce553bc433e4`  |
| 2243   | Layout 1             | `ce553bc433e4`  |
| 2235   | Layout 1             | `ce553bc433e4`  |
| 2229   | Layout 1             | `ce553bc433e4`  |
| 2224   | Layout 1             | `ce553bc433e4`  |
| 2218   | Layout 1             | `ce553bc433e4`  |
| 2215   | Layout 1             | `ce553bc433e4`  |
| 2207   | Layout 1             | `ce553bc433e4`  |
| 2203   | Layout 1             | `ce553bc433e4`  |
| 2196   | Layout 1             | `ce553bc433e4`  |
| 2192   | Layout 1             | `ce553bc433e4`  |
| 2189   | Layout 1             | `ce553bc433e4`  |
| 2183   | Layout 1             | `ce553bc433e4`  |
| 2179   | Layout 1             | `ce553bc433e4`  |
| 2171   | Layout 1             | `ce553bc433e4`  |
| 2163   | Layout 1             | `ce553bc433e4`  |
| 2156   | Layout 1             | `ce553bc433e4`  |
| 2151   | Layout 1             | `ce553bc433e4`  |
| 2147   | Layout 1             | `ce553bc433e4`  |
| 2142   | Layout 1             | `ce553bc433e4`  |
| 2138   | Layout 1             | `ce553bc433e4`  |
| 2134   | Layout 1             | `ce553bc433e4`  |
| 2130   | Layout 1             | `ce553bc433e4`  |
| 2122   | Layout 1             | `ce553bc433e4`  |
| 2107   | Layout 1             | `ce553bc433e4`  |
| 2098   | Layout 1             | `ce553bc433e4`  |
| 2089   | Layout 1             | `ce553bc433e4`  |
| 2081   | Layout 1             | `ce553bc433e4`  |
| 2073   | Layout 1             | `ce553bc433e4`  |
| 2067   | Layout 1             | `ce553bc433e4`  |
| 2063   | Layout 1             | `ce553bc433e4`  |
| 2059   | Layout 1             | `ce553bc433e4`  |
| 2052   | Layout 1             | `ce553bc433e4`  |
| 2044   | Layout 1             | `ce553bc433e4`  |
| 2039   | Layout 1             | `ce553bc433e4`  |
| 2032   | Layout 1             | `ce553bc433e4`  |
| 2025   | Layout 1             | `ce553bc433e4`  |
| 2011   | Layout 1             | `ce553bc433e4`  |
| 2005   | Layout 1             | `ce553bc433e4`  |
| 2000   | Layout 1             | `ce553bc433e4`  |
| 1996   | Layout 1             | `ce553bc433e4`  |
| 1991   | Layout 1             | `ce553bc433e4`  |
| 1985   | Layout 1             | `ce553bc433e4`  |
| 1980   | Layout 1             | `ce553bc433e4`  |
| 1969   | Layout 1             | `ce553bc433e4`  |
| 1964   | Layout 1             | `ce553bc433e4`  |
| 1958   | Layout 1             | `ce553bc433e4`  |
| 1950   | Layout 1             | `ce553bc433e4`  |
| 1945   | Layout 1             | `ce553bc433e4`  |
| 1937   | Layout 1             | `ce553bc433e4`  |
| 1933   | Layout 1             | `ce553bc433e4`  |
| 1927   | Layout 1             | `ce553bc433e4`  |
| 1921   | Layout 1             | `ce553bc433e4`  |
| 1914   | Layout 1             | `ce553bc433e4`  |
| 1908   | Layout 1             | `ce553bc433e4`  |
| 1897   | Layout 1             | `ce553bc433e4`  |
| 1892   | Layout 1             | `ce553bc433e4`  |
| 1886   | Layout 1             | `ce553bc433e4`  |
| 1881   | Layout 1             | `ce553bc433e4`  |
| 1871   | Layout 1             | `ce553bc433e4`  |
| 1866   | Layout 1             | `ce553bc433e4`  |
| 1862   | Layout 1             | `ce553bc433e4`  |
| 1854   | Layout 1             | `ce553bc433e4`  |
| 1846   | Layout 1             | `ce553bc433e4`  |
| 1838   | Layout 1             | `ce553bc433e4`  |
| 1832   | Layout 1             | `ce553bc433e4`  |
| 1826   | Layout 1             | `ce553bc433e4`  |
| 1822   | Layout 1             | `ce553bc433e4`  |
| 1818   | Layout 1             | `ce553bc433e4`  |
| 1804   | Layout 1             | `ce553bc433e4`  |
| 1794   | Layout 1             | `ce553bc433e4`  |
| 1790   | Layout 1             | `ce553bc433e4`  |
| 1784   | Layout 1             | `ce553bc433e4`  |
| 1774   | Layout 1             | `ce553bc433e4`  |
| 1771   | Layout 1             | `ce553bc433e4`  |
| 1762   | Layout 1             | `ce553bc433e4`  |
| 1759   | Layout 1             | `ce553bc433e4`  |
| 1754   | Layout 1             | `ce553bc433e4`  |
| 1749   | Layout 1             | `ce553bc433e4`  |
| 1743   | Layout 1             | `ce553bc433e4`  |
| 1737   | Layout 1             | `ce553bc433e4`  |
| 1731   | Layout 1             | `ce553bc433e4`  |
| 1725   | Layout 1             | `ce553bc433e4`  |
| 1717   | Layout 1             | `ce553bc433e4`  |
| 1710   | Layout 1             | `ce553bc433e4`  |
| 1704   | Layout 1             | `ce553bc433e4`  |
| 1698   | Layout 1             | `ce553bc433e4`  |
| 1690   | Layout 1             | `ce553bc433e4`  |
| 1685   | Layout 1             | `ce553bc433e4`  |
| 1680   | Layout 1             | `ce553bc433e4`  |
| 1674   | Layout 1             | `ce553bc433e4`  |
| 1668   | Layout 1             | `ce553bc433e4`  |
| 1659   | Layout 1             | `ce553bc433e4`  |
| 1649   | Layout 1             | `ce553bc433e4`  |
| 1642   | Layout 1             | `ce553bc433e4`  |
| 1636   | Layout 1             | `ce553bc433e4`  |
| 1628   | Layout 1             | `ce553bc433e4`  |
| 1622   | Layout 1             | `ce553bc433e4`  |
| 1614   | Layout 1             | `ce553bc433e4`  |
| 1608   | Layout 1             | `ce553bc433e4`  |
| 1602   | Layout 1             | `ce553bc433e4`  |
| 1598   | Layout 1             | `ce553bc433e4`  |
| 1594   | Layout 1             | `ce553bc433e4`  |
| 1590   | Layout 1             | `ce553bc433e4`  |
| 1587   | Layout 1             | `ce553bc433e4`  |
| 1584   | Layout 1             | `ce553bc433e4`  |
| 1579   | Layout 1             | `ce553bc433e4`  |
| 1572   | Layout 1             | `ce553bc433e4`  |
| 1565   | Layout 1             | `ce553bc433e4`  |
| 1559   | Layout 1             | `ce553bc433e4`  |
| 1554   | Layout 1             | `ce553bc433e4`  |
| 1547   | Layout 1             | `ce553bc433e4`  |
| 1537   | Layout 1             | `ce553bc433e4`  |
| 1529   | Layout 1             | `ce553bc433e4`  |
| 1524   | Layout 1             | `ce553bc433e4`  |
| 1519   | Layout 1             | `ce553bc433e4`  |
| 1509   | Layout 1             | `ce553bc433e4`  |
| 1506   | Layout 1             | `ce553bc433e4`  |
| 1504   | Layout 1             | `ce553bc433e4`  |
| 1500   | Layout 1             | `ce553bc433e4`  |
| 1493   | Layout 1             | `ce553bc433e4`  |
| 1489   | Layout 1             | `ce553bc433e4`  |
| 1485   | Layout 1             | `ce553bc433e4`  |
| 1481   | Layout 1             | `ce553bc433e4`  |
| 1474   | Layout 1             | `ce553bc433e4`  |
| 1466   | Layout 1             | `ce553bc433e4`  |
| 1462   | Layout 1             | `ce553bc433e4`  |
| 1459   | Layout 1             | `ce553bc433e4`  |
| 1453   | Layout 1             | `ce553bc433e4`  |
| 1450   | Layout 1             | `ce553bc433e4`  |
| 1445   | Layout 1             | `ce553bc433e4`  |
| 1439   | Layout 1             | `ce553bc433e4`  |
| 1433   | Layout 1             | `ce553bc433e4`  |
| 1430   | Layout 1             | `ce553bc433e4`  |
| 1426   | Layout 1             | `ce553bc433e4`  |
| 1421   | Layout 1             | `ce553bc433e4`  |
| 1417   | Layout 1             | `ce553bc433e4`  |
| 1416   | Layout 1             | `ce553bc433e4`  |
| 1409   | Layout 1             | `ce553bc433e4`  |
| 1405   | Layout 1             | `ce553bc433e4`  |
| 1401   | Layout 1             | `ce553bc433e4`  |
| 1396   | Layout 1             | `ce553bc433e4`  |
| 1391   | Layout 1             | `ce553bc433e4`  |
| 1390   | Layout 1             | `ce553bc433e4`  |
| 1386   | Layout 1             | `ce553bc433e4`  |
| 1381   | Layout 1             | `ce553bc433e4`  |
| 1379   | Layout 1             | `ce553bc433e4`  |
| 1372   | Layout 1             | `ce553bc433e4`  |
| 1366   | Layout 1             | `ce553bc433e4`  |
| 1364   | Layout 1             | `ce553bc433e4`  |
| 1363   | Layout 1             | `ce553bc433e4`  |
| 1360   | Layout 1             | `ce553bc433e4`  |
| 1358   | Layout 1             | `ce553bc433e4`  |
| 1355   | Layout 1             | `ce553bc433e4`  |
| 1351   | Layout 1             | `ce553bc433e4`  |
| 1348   | Layout 1             | `ce553bc433e4`  |
| 1346   | Layout 1             | `ce553bc433e4`  |
| 1341   | Layout 1             | `ce553bc433e4`  |
| 1340   | Layout 1             | `ce553bc433e4`  |
| 1338   | Layout 1             | `ce553bc433e4`  |
| 1335   | No documented layout | `ce553bc433e4`  |
| 1333   | No documented layout | `ce553bc433e4`  |
| 1329   | No documented layout | `ce553bc433e4`  |
| 1327   | No documented layout | `ce553bc433e4`  |
| 1324   | No documented layout | `ce553bc433e4`  |
| 1321   | No documented layout | `ce553bc433e4`  |
| 1319   | No documented layout | `ce553bc433e4`  |
| 1318   | No documented layout | `ce553bc433e4`  |
| 1316   | No documented layout | `ce553bc433e4`  |
| 1313   | No documented layout | `ce553bc433e4`  |
| 1311   | No documented layout | `ce553bc433e4`  |
| 1309   | No documented layout | `ce553bc433e4`  |
| 1304   | No documented layout | `ce553bc433e4`  |
| 1292   | No documented layout | `ce553bc433e4`  |
| 1286   | No documented layout | `ce553bc433e4`  |
| 1280   | No documented layout | `ce553bc433e4`  |
| 1276   | No documented layout | `ce553bc433e4`  |
| 1267   | No file              | `ce553bc433e4`  |
| 1261   | No file              | `ce553bc433e4`  |
| 1256   | No documented layout | `ce553bc433e4`  |
| 1250   | No file              | `ce553bc433e4`  |
| 1246   | No file              | `ce553bc433e4`  |
| 1239   | No file              | `ce553bc433e4`  |
| 1230   | No file              | `ce553bc433e4`  |
| 1226   | No file              | `ce553bc433e4`  |
| 1220   | No file              | `ce553bc433e4`  |
| 1217   | No file              | `ce553bc433e4`  |
| 1211   | No file              | `ce553bc433e4`  |
| 1210   | No file              | `ce553bc433e4`  |
| 1208   | No file              | `ce553bc433e4`  |
| 1203   | No file              | `ce553bc433e4`  |
| 1197   | No file              | `ce553bc433e4`  |
| 1194   | No file              | `ce553bc433e4`  |
| 1192   | No file              | `ce553bc433e4`  |
| 1187   | No file              | `ce553bc433e4`  |
| 1183   | No file              | `ce553bc433e4`  |
| 1177   | No file              | `ce553bc433e4`  |
| 1173   | No file              | `ce553bc433e4`  |
| 1167   | No file              | `ce553bc433e4`  |
| 1164   | No file              | `ce553bc433e4`  |
| 1156   | No file              | `ce553bc433e4`  |
| 1149   | No file              | `ce553bc433e4`  |
| 1144   | No file              | `ce553bc433e4`  |
| 1137   | No file              | `ce553bc433e4`  |
| 1132   | No file              | `ce553bc433e4`  |
| 1127   | No file              | `ce553bc433e4`  |
| 1122   | No file              | `ce553bc433e4`  |
| 1118   | No file              | `ce553bc433e4`  |
| 1114   | No file              | `ce553bc433e4`  |
| 1109   | No file              | `ce553bc433e4`  |
| 1102   | No file              | `ce553bc433e4`  |
| 1096   | No file              | `ce553bc433e4`  |
| 1088   | No file              | `ce553bc433e4`  |
| 1081   | No file              | `ce553bc433e4`  |
| 1076   | No file              | `ce553bc433e4`  |
| 1069   | No file              | `ce553bc433e4`  |
| 1064   | No file              | `ce553bc433e4`  |
| 1058   | No file              | `ce553bc433e4`  |
| 1051   | No file              | `ce553bc433e4`  |
| 1044   | No file              | `ce553bc433e4`  |
| 1036   | No file              | `ce553bc433e4`  |
| 1026   | No file              | `ce553bc433e4`  |
| 1016   | No file              | `ce553bc433e4`  |
| 1009   | No file              | `ce553bc433e4`  |
| 1005   | No file              | `ce553bc433e4`  |
| 1000   | No file              | `ce553bc433e4`  |
| 998    | No file              | `ce553bc433e4`  |
| 990    | No file              | `ce553bc433e4`  |
| 979    | No file              | `ce553bc433e4`  |
| 972    | No file              | `ce553bc433e4`  |
| 963    | No file              | `ce553bc433e4`  |
| 955    | No file              | `ce553bc433e4`  |
| 946    | No file              | `ce553bc433e4`  |
| 938    | No file              | `ce553bc433e4`  |
| 927    | No file              | `ce553bc433e4`  |
| 911    | No file              | `ce553bc433e4`  |
| 904    | No file              | `ce553bc433e4`  |
| 899    | No file              | `ce553bc433e4`  |
| 894    | No file              | `ce553bc433e4`  |
| 885    | No file              | `ce553bc433e4`  |
| 879    | No file              | `ce553bc433e4`  |
| 872    | No file              | `ce553bc433e4`  |
| 864    | No file              | `ce553bc433e4`  |
| 855    | No file              | `ce553bc433e4`  |
| 853    | No file              | `ce553bc433e4`  |
| 845    | No file              | `ce553bc433e4`  |
| 837    | No file              | `ce553bc433e4`  |
| 829    | No file              | `ce553bc433e4`  |
| 822    | No file              | `ce553bc433e4`  |
| 814    | No file              | `ce553bc433e4`  |
| 805    | No file              | `ce553bc433e4`  |
| 794    | No file              | `ce553bc433e4`  |
| 787    | No file              | `ce553bc433e4`  |
| 780    | No file              | `ce553bc433e4`  |
| 771    | No file              | `ce553bc433e4`  |
| 760    | No file              | `ce553bc433e4`  |
| 748    | No file              | `ce553bc433e4`  |
| 741    | No file              | `ce553bc433e4`  |
| 736    | No file              | `ce553bc433e4`  |
| 731    | No file              | `ce553bc433e4`  |
| 723    | No file              | `ce553bc433e4`  |
| 711    | No file              | `ce553bc433e4`  |
| 707    | No file              | `ce553bc433e4`  |
| 697    | No file              | `ce553bc433e4`  |
| 689    | No file              | `ce553bc433e4`  |
| 683    | No file              | `ce553bc433e4`  |
| 678    | No file              | `ce553bc433e4`  |
| 670    | No file              | `ce553bc433e4`  |
| 661    | No file              | `ce553bc433e4`  |
| 656    | No file              | `ce553bc433e4`  |
| 652    | No file              | `ce553bc433e4`  |
| 643    | No file              | `ce553bc433e4`  |
| 637    | No file              | `ce553bc433e4`  |
| 630    | No file              | `ce553bc433e4`  |
| 627    | No file              | `ce553bc433e4`  |
| 621    | No file              | `ce553bc433e4`  |
| 617    | No file              | `ce553bc433e4`  |
| 615    | No file              | `ce553bc433e4`  |
| 606    | No file              | `ce553bc433e4`  |
| 599    | No file              | `ce553bc433e4`  |
| 592    | No file              | `ce553bc433e4`  |
| 586    | No file              | `ce553bc433e4`  |
| 577    | No file              | `ce553bc433e4`  |
| 569    | No file              | `ce553bc433e4`  |
| 561    | No file              | `ce553bc433e4`  |
| 554    | No file              | `ce553bc433e4`  |
| 542    | No file              | `ce553bc433e4`  |
| 532    | No file              | `ce553bc433e4`  |
| 531    | No file              | `ce553bc433e4`  |
| 526    | No file              | `ce553bc433e4`  |
| 521    | No file              | `ce553bc433e4`  |
| 517    | No file              | `ce553bc433e4`  |
| 510    | No file              | `ce553bc433e4`  |
| 508    | No file              | `ce553bc433e4`  |
| 504    | No file              | `ce553bc433e4`  |
| 497    | No file              | `ce553bc433e4`  |
| 491    | No file              | `ce553bc433e4`  |
| 485    | No file              | `ce553bc433e4`  |
| 478    | No file              | `ce553bc433e4`  |
| 472    | No file              | `ce553bc433e4`  |
| 466    | No file              | `ce553bc433e4`  |
| 457    | No file              | `ce553bc433e4`  |
| 452    | No file              | `ce553bc433e4`  |
| 449    | No file              | `ce553bc433e4`  |
| 435    | No file              | `ce553bc433e4`  |

<!-- versions:end -->

## Companion Files

| File                            | Required | Role                                                                          |
| ------------------------------- | -------- | ----------------------------------------------------------------------------- |
| `servantexperienceoffset.dbss`  | Required | Key to `(offset, size)` index of the records                                  |
| `languagedata_en.loc`           | Optional | Servant names (LOC type 6, `str_id1` = `character_id`)                        |

[servantexperiencemaxlevel.bss](../bss/servantexperiencemaxlevel_bss.md) holds each
servant's top level; the handler does not need it, since the records give the
same number.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type                | Field   | Notes                                         |
| ------- | ------------------- | ------- | --------------------------------------------- |
| `+0x00` | u32                 | count   | 20,885 on client 3464; equals the index count |
| `+0x04` | Level Record[count] | records | Back to back, variable size                   |

The record sizes sum to the file size minus 4.

### Level Record (variable: 250 bytes + strings)

352 to 412 bytes on client 3464. The record size is 352 plus twice the
characters of the six dice strings. Offsets after `+0xAA` follow the strings.

| Offset              | Type            | Field        | Notes                                                                 |
| ------------------- | --------------- | ------------ | --------------------------------------------------------------------- |
| `+0x00`             | u16             | character_id | Servant character, as in `characterstatic.dbss`                       |
| `+0x02`             | i32             | level        | 0 to the servant's top level                                          |
| `+0x06`             | u64             | exp          | EXP from `level` to `level + 1` (Notes)                               |
| `+0x0E`             | f32             | max_hp       | Max HP, shown as is; `1.0` at level 0                                 |
| `+0x12`             | u32             | max_mp       | Max stamina (`getMaxMp()`), shown as is; 0 on ships; `1` at level 0   |
| `+0x16`             | bytes[20]       | unknown_16   | Always 0                                                              |
| `+0x2A`             | f32             | unknown_2a   | `1.0` at level 0, else 0                                              |
| `+0x2E`             | bytes[20]       | unknown_2e   | Always 0                                                              |
| `+0x42`             | u32             | max_critical_rate | Always `5`                                                       |
| `+0x46`             | u32             | max_drop_item_luck | Always `5`                                                      |
| `+0x4A`             | u32             | max_fishing_luck | Always `5`                                                        |
| `+0x4E`             | u32             | max_collection_luck | Always `5`                                                     |
| `+0x52`             | i64             | max_weight   | Max weight, LT x 10,000; 0 at level 0                                 |
| `+0x5A`             | f32             | unknown_5a   | Always `1.0`                                                          |
| `+0x5E`             | bytes[16]       | unknown_5e   | Always 0                                                              |
| `+0x6E`             | u32[3]          | max_varied_speed | Always `10, 10, 10`: attack, movement and casting speed limits (Field Names) |
| `+0x7A`             | f32             | unknown_7a   | `1.0` at level 0, else 0                                              |
| `+0x7E`             | bytes[12]       | unknown_7e   | Always 0                                                              |
| `+0x8A`             | u32[8]          | stats        | By `ServantStatType` (Enum Values), percent x 10,000                  |
| `+0xAA`             | Body String[3]  | unknown_aa   | Always `1D1` and 0; the parser keeps the strings as `unknown_aa` and the u32s as `unknown_aa_values` |
| `unknown_aa+0x00`   | bytes[48]       | unknown_e0   | Always 0                                                              |
| `unknown_aa+0x30`   | str16[6]        | growth_dice  | Level-up bonus dice: HP, stamina, acceleration, speed, cornering, brake (Notes) |
| `growth_dice+0x00`  | bytes[32]       | unknown_end  | Always 0                                                              |

Every byte from `+0x0E` to `+0xA9` that has no name is 0 in every record on
client 3464.

### Body String (variable: 12 bytes + text)

| Offset            | Type  | Field           | Notes                     |
| ----------------- | ----- | --------------- | ------------------------- |
| `+0x00`           | str16 | unknown_00      | Always `1D1`              |
| `unknown_00+0x00` | u32   | unknown_tail_00 | Always 0                  |

### `servantexperienceoffset.dbss`

| Offset  | Type             | Field   | Notes                                |
| ------- | ---------------- | ------- | ------------------------------------ |
| `+0x00` | u32              | count   | Number of entries                    |
| `+0x04` | Index Row[count] | entries | `count` entries of 12 bytes          |

### Index Row (12 bytes)

| Offset  | Type | Field  | Notes                                                      |
| ------- | ---- | ------ | ---------------------------------------------------------- |
| `+0x00` | u32  | key    | `level << 16 \| character_id`; the first 4 bytes of the record |
| `+0x04` | u32  | offset | Byte offset of the record in `servantexperience.dbss`      |
| `+0x08` | u32  | size   | Record size in bytes                                       |

The index is not in file order: the first entry is level 0 of character
31017, whose record sits after its level 1 record.

## Layout 1

On client 1784 a record holds the sheet's `StunGauge` as an i16 at `+0x16`
(Field Names), so every later field sits 2 bytes further on. `unknown_5e`
is 12 bytes longer and `unknown_7e` 4 bytes shorter, and a u32 follows
`unknown_e0`. A record is 14 bytes longer than in Layout 2. Fields that
Layout 2 also has keep its names, and the two Layout 1 fields are named by
their Layout 1 offset in a record whose Body Strings are `1D1`. File Layout,
Body String and the offset file are as in Layout 2.

### Level Record (variable: 264 bytes + strings)

| Offset              | Type            | Field             | Notes                                          |
| ------------------- | --------------- | ----------------- | ---------------------------------------------- |
| `+0x00`             | u16             | character_id      |                                                |
| `+0x02`             | i32             | level             |                                                |
| `+0x06`             | u64             | exp               |                                                |
| `+0x0E`             | f32             | max_hp            |                                                |
| `+0x12`             | u32             | max_mp            |                                                |
| `+0x16`             | i16             | unknown_old_16    | `100` on every record on client 1784; the sheet's `StunGauge` |
| `+0x18`             | bytes[20]       | unknown_16        | Always 0                                       |
| `+0x2C`             | f32             | unknown_2a        | `1.0` at level 0, else 0                       |
| `+0x30`             | bytes[20]       | unknown_2e        | Always 0                                       |
| `+0x44`             | u32             | max_critical_rate | Always `5`                                     |
| `+0x48`             | u32             | max_drop_item_luck | Always `5`                                    |
| `+0x4C`             | u32             | max_fishing_luck  | Always `5`                                     |
| `+0x50`             | u32             | max_collection_luck | Always `5`                                   |
| `+0x54`             | i64             | max_weight        |                                                |
| `+0x5C`             | f32             | unknown_5a        | Always `1.0`                                   |
| `+0x60`             | bytes[28]       | unknown_5e        | Always 0                                       |
| `+0x7C`             | u32[3]          | max_varied_speed  | Always `10, 10, 10`                            |
| `+0x88`             | f32             | unknown_7a        | `1.0` at level 0, else 0                       |
| `+0x8C`             | bytes[8]        | unknown_7e        | Always 0                                       |
| `+0x94`             | u32[8]          | stats             |                                                |
| `+0xB4`             | Body String[3]  | unknown_aa        | Always `1D1` and 0                             |
| `unknown_aa+0x00`   | bytes[48]       | unknown_e0        | Always 0                                       |
| `unknown_aa+0x30`   | u32             | unknown_old_11a   | `1000000` on every record on client 1784       |
| `unknown_aa+0x34`   | str16[6]        | growth_dice       | `1D1` x 6 on client 1784, empty on 272 records |
| `growth_dice+0x00`  | bytes[32]       | unknown_end       | Always 0                                       |

On the 9,485 records client 1784 shares with client 3473 the fields from
`max_critical_rate` to `max_weight`, `max_varied_speed` and `stats` hold
the same values in both on all but 13 records. Client 1784 has 10,495
records for 332 servants.

## Enum Values

`stats` follows `CppEnums.ServantStatType`, the order
[sailstatdata.bss](../bss/masterystatdata_bss.md) uses for its eight values:

| Index | Offset  | Name                  | Values on client 3464                  |
| ----- | ------- | --------------------- | -------------------------------------- |
| 0     | `+0x8A` | `Type_Acceleration`   | 200,000 to 2,000,000                   |
| 1     | `+0x8E` | `Type_MaxMoveSpeed`   | 200,000 to 2,000,000                   |
| 2     | `+0x92` | `Type_CorneringSpeed` | 200,000 to 2,000,000                   |
| 3     | `+0x96` | `Type_BrakeSpeed`     | 200,000 to 2,000,000                   |
| 4     | `+0x9A` | `Type_CannonCoolTime` | Always 0                               |
| 5     | `+0x9E` | `Type_CannonAccuracy` | Always 0                               |
| 6     | `+0xA2` | `Type_MaxLength`      | Always 0                               |
| 7     | `+0xA6` | `Type_MaxAngle`       | Always 0                               |

## Notes

- A servant's base HP and stamina in game are its level row plus the
  `max_hp` and `max_mp` of its own character record in
  [characterstatic.dbss](characterstatic_dbss.md): 500.0 and 1 on 309 of
  the horses in `servant.bss` (client 3474). Checked in game on client 3474
  (2026-10-20) in Horse Growth Info, each horse picked out by its Base
  Coat breed ([bdoservanttitless.bss](../bss/bdoservanttitless_bss.md)):

  | Horse | Level 1 row HP, stamina | Shown HP, stamina |
  | ----- | ----------------------- | ----------------- |
  | 9953 and 9915 (tier 6) | 1,630, 3,400 | 2,130, 3,401 |
  | 9890 (tier 8) | 1,792, 3,408 | 2,292, 3,409 |
  | 31619 (Mythical Arduanatt) | 2,140, 3,540 | 2,640, 3,541 |
  | 9909, 31529 or 31624 (tier 6 Breed 1) | 1,594, 3,240 | 2,094, 3,241 |

  The movement stats match the row without an offset, and the shown base
  does not change with mount level, Training level, Mount Brand or the
  Horse Gear Set. The maximums carry the same +500 and +1.
- The stable window (`panel_dialog_servantinfo_all_1.luac`, decompiled with
  unluac) shows the four speed stats as
  `servantInfo:getStat(CppEnums.ServantStatType.Type_*) / 10000` with one
  decimal and `%`, so `1375000` reads 137.5%. On every horse the first two
  values are equal and so are the last two; only eleven ships differ
  (Epheria Galleon, Improved Galley, Panokseon, the four Epheria Carracks and
  four rowboats). The bexcel `Servant_Table` settles the acceleration and
  speed order: on the 8 ships where its `AccelerationRate` and
  `MaxMoveSpeedRate` differ, `+0x8A` holds the first and `+0x8E` the second
  (see Field Names).
- On client 3464, 401 of the 418 servants keep the same `stats` on every
  level from 1, and `max_hp`, `max_mp` and `max_weight` grow from level 1 to
  level 30 (312 servants grow all three, 4 keep `max_mp`). On 159 of the 161
  servants with levels 0 to 100, levels 31 to 100 repeat the level 30 values
  of the three.
- I checked the HP, stamina, weight and dice readings on a level 30 Mythical
  Arduanatt (every Arduanatt and Mythical Arduanatt row holds the same values
  and `1D13` x 6, client 3464). The Detailed Stats window shows inherent
  weight 180 LT and current and max 209 LT, the level 1 and level 30
  `max_weight`. The last level-up added HP 1,145, stamina 547 and weight
  1 LT; the table steps from level 29 to 30 are 1,140, 540 and 1 LT, so HP
  and stamina got a roll of 5 and 7 on top and weight none. Speed, Accel.,
  Turn and Brake grew 1.0%, 1.3%, 1.0% and 1.2%, rolls of 10, 13, 10 and 12
  in 0.1% steps, while `stats` stays the same. The max column is the table
  plus 13 on each of the 29 level-ups: HP 36,077 is 35,200 + 500 + 377 and
  stamina 19,578 is 19,200 + 1 + 377, where 500 and 1 are this horse's
  inherent HP 2,640 and stamina 3,541 above the level 1 row; speed and accel
  175.2% and turn and brake 160.2% are 137.5% and 122.5% + 37.7%.
- The Growth Calculator (`panel_dialog_servantsimulator_2.luac`) gives the
  same horse at levels 1, 5 and 10 an HP increase of 1,141 to 1,153 and a
  stamina increase of 541 to 553, 13 values at 7.6923% (1/13) each: the table
  step (1,140 and 540 on every Arduanatt level from 1 to 30) plus a uniform
  `1D13`. The four movement stats show 0.4% to 1.3% in ten steps of 10% with
  Training Artisan 7 selected. The top is the `1D13` maximum; the floor is a
  Training level bonus, since the Lua reads each movement minimum twice
  through `getVariedStat_MinMax(type, isMin, level + 1, applyBonus,
  lifeLevel)`, with and without the bonus, and the HP and stamina minimums
  stay at step + 1. The bonus is `add_servant_stat_rate` of
  [traininglevelskillstat.bss](../bss/traininglevelskillstat_bss.md) (Notes
  below).
- The movement floor rises with Training level and every value from the
  floor to the die maximum stays equally likely. The floor die value is
  `1 + round(die max x add_servant_stat_rate / 1,000,000)`. I checked it in
  the calculator on a `1D13` Mythical Arduanatt and a `1D10` tier 6 horse
  (`add_servant_stat_rate` from client 3464):

  | Horse         | Training  | Rate    | Die max x rate | Range shown           |
  | ------------- | --------- | ------- | -------------- | --------------------- |
  | `1D13`        | Artisan 2 | 192,000 | 2.496          | 0.3 to 1.3, 9.0909%   |
  | `1D13`        | Artisan 7 | 214,000 | 2.782          | 0.4 to 1.3, 10%       |
  | `1D13`        | Master 10 | 273,500 | 3.556          | 0.5 to 1.3, 11.1111%  |
  | `1D10`        | Artisan 7 | 214,000 | 2.14           | 0.3 to 1.0, 12.5%     |
  | `1D10`        | Master 10 | 273,500 | 2.735          | 0.4 to 1.0, 14.2857%  |

  Artisan 2 on the `1D13` horse sits just under a rounding boundary, which
  rules out rounding up; the `1D10` horse rules out a fixed 13.
- The tier 6 horse matches the tier 6 rows with 121% in all four movement
  stats (for example character 9815): HP steps of 630 and stamina steps of
  400, so the calculator's 631 to 640 and 401 to 410 are step + `1D10`.
- `growth_dice` slot 1 is stamina: Giorga Viento (9894) has `1D1-1` (0)
  there and a `max_mp` of 999 on every level. `1D1-1` x 6 is also the level 0
  value, and 93 level 0 rows hold six empty strings.
- The EXP bar is `getExp_s64() / getNeedExp_s64()`, so the EXP restarts on
  every level, as in [nodeexperience](../bss/nodeexperience_bss.md); `exp` reads as
  that need. It never falls with level on the 416 servants with all levels.
  Level 0 holds 100 or 1 and is a placeholder like `experience.bss` level 0.
- Level counts on client 3464: 161 servants with levels 0 to 100, 132 with
  0 to 30, 95 with 0 to 1, 20 with 0 to 15, 3 with 0 to 10, 2 with 0 to 20
  and 5 with level 0 only. Traveler's Horse (31560) and Doom's Shadow (31577)
  have only levels 0 and 30.
- The six dice are equal on most rows (`1D10` x 6 on 4,943 rows on client
  3464, Doom `1D13` x 6). Beginner's Brown Horse (9001) has
  `1D5, 1D5, 1D3, 1D3, 1D3, 1D3` and Giorga Viento (9894)
  `1D5, 1D1-1, 1D1, 1D1, 1D1, 1D1`. On 331 of the 413 servants with levels
  from 1 every level holds one dice set.
- The parser is `_dbss/servantexperience/parser.py`. It lists both layouts
  with their client ranges and reads the file with the first one, in client
  order, whose records all end at their index size. Layout 1 records add
  `unknown_old_16` and `unknown_old_11a`. The handler splits
  `stats` into `acceleration`, `speed`, `turn`, `brake` and the four
  `cannon_stats`, keeps the three `1D1` strings as `unknown_aa` and their
  u32s as `unknown_aa_values`, and the offset table splits each key into
  `character_id` and `level`.
- Record `+0x0A` is the start of the `experience.bss` stat body: `+0x0E` is
  body `+0x04`, `+0x42` body `+0x38`, `+0x6E` body `+0x64` and `+0xAA` body
  `+0xA0`. The `5` at `+0x42` has no counterpart in `experience.bss`, whose
  body `+0x38` is 0. `max_hp`, `max_mp` and `max_weight` are body `+0x04`,
  `+0x08` and `+0x48`; `characterstatic.dbss` sets body `+0x48` to values
  such as `100000` and `10000000`.
- The three `1D1` strings at `+0xAA` sit where the `experience.bss` body has
  three always-0 u32 pairs, and string index 0 of that file is `1D1`.

## Field Names

The names follow the `Servant_Table` sheet of a private server's `DataSheets.bexcel` on client 1784 (9,893 (character, level) rows shared with client 3473) and the `Servant_Table` of a second private server on client 519 (7,241 rows), matched value by value at every offset of the fixed part:

| Column | Field | Equal (client 1784) | Equal (client 519) |
| ------ | ----- | -------------- | -------------- |
| `RequireEXP` | `exp` | 9,887 | 7,235 |
| `HP` | `max_hp` | 9,549 | 6,914 |
| `MP` | `max_mp` | 9,181 | |
| `possessableWeight` | `max_weight` (i64) | 9,879 | 7,225 |
| `AccelerationRate` | `stats[0]` | 9,891 | 7,148 |
| `MaxMoveSpeedRate` | `stats[1]` | 9,891 | 7,148 |
| `CorneringSpeedRate`, `BrakeSpeedRate` | `stats[2]`, `stats[3]` | 9,891 | 7,148 |

`AccelerationRate` equals `stats[1]` on 8 fewer rows than `stats[0]`, and `MaxMoveSpeedRate` the other way round: the 8 ships 9032, 9049, 9050 and 9075 (the four rowboats) and 31054 to 31057 (the four Epheria Carracks) have a lower acceleration than speed in both. `CorneringSpeedRate` and `BrakeSpeedRate` are equal on every row and keep the enum order.

The constants are placed by value: the sheet's only columns that hold `5` on every row are `MaxCriticalRate`, `MaxDropItemLuck`, `MaxFishingLuck` and `MaxCollectionLuck`, the four u32 at `+0x42`, and its only `10` columns are `MaxAttackSpeed`, `MaxMoveSpeed` and `MaxCastingSpeed`, the three at `+0x6E`. The 2016 client (build of 2016-01-11) ships with debug symbols; its `gc::CharacterStatStaticStatus` holds `_maxCriticalHitPoint`, `_maxDropItemPoint`, `_maxFishingPoint` and `_maxCollectionPoint` in that order, which splits the four `5`s, and `_maxVariedSpeedPoint` as one array of three. Which index of `max_varied_speed` is attack, movement or casting is not settled by the data; the [experience.bss](../bss/experience_bss.md#the-max_varied_speed-order) Open Questions hold the character window Lua lead.

`growth_dice` follows the sheet columns `VariedMaxHP`, `VariedMaxMP`, `VariedAccelerationRate`, `VariedMaxMoveSpeedRate`, `VariedCorneringSpeedRate` and `VariedBrakeSpeedRate`, and the 2016 `_variedMaxHp`, `_variedMaxMp` and `_variedStat[4]`, which the 2016 `LoadServantExperienceStaticInformation` reads from those columns in that order. The bexcel holds `0` in all six columns and the private server's own file `1D1`, so only the order ties the four movement slots to their stats; client 3473 rolls the same die in all four on every servant.

The private server's own `servantexperience.dbss` (client 1784, 10,869 records) stores the sheet's `StunGauge` (`100`) as an i16 at `+0x16`, after `max_mp` as in the 2016 `_stunGauge`. The fields from there to `unknown_5a` sit 2 bytes further on; the longer `unknown_5e` and shorter `unknown_7e` (Layout 1) put `max_varied_speed` to `unknown_7e` 0xE bytes and `stats` and `unknown_aa` 0xA bytes further on. Client 3473 has no such field: `+0x16` starts the zero bytes before `unknown_2a`.

`level` is an i32, the 2016 `_level`; its high half (`+0x04`, earlier `unknown_04`) is 0 on every record.

## Open Questions

### The Constant Fields

`unknown_2a`, `unknown_5a` and `unknown_7a` are `experience.bss` constant fields with no sheet match. `unknown_5a` (`1.0` on every record) sits where the 2016 member order has `_productionHit`, but the `ProductionHit` columns of both private servers hold `0` on every row, and client 1784 stores `1.0` there too, so the value does not come from that column. `unknown_2a` and `unknown_7a` are `1.0` on level 0 and `0` otherwise; no sheet column has that pattern.
