# `experience.bss` Format

## Purpose

Character level rules per class and level: one record for every
class slot and every character level from 0 to 130. Two kinds of field
change with level: `require_exp`, the EXP from a level to the next, and the
one-time AP and DP bonuses: DP `+1` from level 56 and AP `+1` from level 60,
which the level-up window shows on those two levels. The file holds no HP, MP
or weight growth.


## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes     | Records                                             | Row bytes |
| ------ | -------------- | ---------------- | --------- | --------------------------------------------------- | --------- |
| 3      | 3561 and later | `experience.bss` | 1,551,979 | 6,157 Stat Body, 6,157 Level Record, 47 Class Group | 216       |
| 2      | 2919 to 3537   | `experience.bss` | 1,453,467 | 6,157 Stat Body, 6,157 Level Record, 47 Class Group | 200       |
| 1      | 1519 to 2891   | `experience.bss` | 1,444,786 | 4,847 Stat Body, 4,847 Level Record, 87 Class Group | 270       |

| Layout | File             | Known             | Unknown             |
| ------ | ---------------- | ----------------- | ------------------- |
| 3      | `experience.bss` | 369,635 B (23.8%) | 1,182,344 B (76.2%) |
| 2      | `experience.bss` | 369,635 B (25.4%) | 1,083,832 B (74.6%) |
| 1      | `experience.bss` | 276,659 B (19.1%) | 1,168,127 B (80.9%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `05ea781f32ea`  |
| 3537   | Layout 2             | `05ea781f32ea`  |
| 3483   | Layout 2             | `05ea781f32ea`  |
| 3482   | Layout 2             | `05ea781f32ea`  |
| 3474   | Layout 2             | `05ea781f32ea`  |
| 3473   | Layout 2             | `05ea781f32ea`  |
| 3464   | Layout 2             | `05ea781f32ea`  |
| 3458   | No documented layout | `05ea781f32ea`  |
| 3454   | No documented layout | `05ea781f32ea`  |
| 3444   | No documented layout | `05ea781f32ea`  |
| 3435   | No documented layout | `05ea781f32ea`  |
| 3426   | No documented layout | `05ea781f32ea`  |
| 3418   | No documented layout | `05ea781f32ea`  |
| 3412   | No documented layout | `05ea781f32ea`  |
| 3402   | No documented layout | `05ea781f32ea`  |
| 3396   | No documented layout | `05ea781f32ea`  |
| 3387   | No documented layout | `05ea781f32ea`  |
| 3381   | No documented layout | `05ea781f32ea`  |
| 3373   | No documented layout | `05ea781f32ea`  |
| 3364   | No documented layout | `05ea781f32ea`  |
| 3356   | No documented layout | `05ea781f32ea`  |
| 3349   | No documented layout | `05ea781f32ea`  |
| 3342   | No documented layout | `05ea781f32ea`  |
| 3335   | No documented layout | `05ea781f32ea`  |
| 3326   | No documented layout | `05ea781f32ea`  |
| 3321   | No documented layout | `05ea781f32ea`  |
| 3314   | No documented layout | `05ea781f32ea`  |
| 3303   | No documented layout | `05ea781f32ea`  |
| 3302   | No documented layout | `05ea781f32ea`  |
| 3293   | No documented layout | `05ea781f32ea`  |
| 3283   | No documented layout | `05ea781f32ea`  |
| 3275   | No documented layout | `05ea781f32ea`  |
| 3267   | No documented layout | `05ea781f32ea`  |
| 3258   | No documented layout | `05ea781f32ea`  |
| 3251   | No documented layout | `05ea781f32ea`  |
| 3242   | No documented layout | `05ea781f32ea`  |
| 3235   | No documented layout | `05ea781f32ea`  |
| 3229   | No documented layout | `05ea781f32ea`  |
| 3212   | No documented layout | `05ea781f32ea`  |
| 3203   | No documented layout | `05ea781f32ea`  |
| 3193   | No documented layout | `05ea781f32ea`  |
| 3186   | No documented layout | `05ea781f32ea`  |
| 3177   | No documented layout | `05ea781f32ea`  |
| 3169   | No documented layout | `05ea781f32ea`  |
| 3158   | No documented layout | `05ea781f32ea`  |
| 3151   | No documented layout | `05ea781f32ea`  |
| 3144   | No documented layout | `05ea781f32ea`  |
| 3133   | No documented layout | `05ea781f32ea`  |
| 3125   | No documented layout | `05ea781f32ea`  |
| 3118   | No documented layout | `05ea781f32ea`  |
| 3111   | No documented layout | `05ea781f32ea`  |
| 3103   | No documented layout | `05ea781f32ea`  |
| 3095   | No documented layout | `05ea781f32ea`  |
| 3086   | No documented layout | `05ea781f32ea`  |
| 3072   | No documented layout | `05ea781f32ea`  |
| 3062   | No documented layout | `05ea781f32ea`  |
| 3052   | No documented layout | `05ea781f32ea`  |
| 3045   | No documented layout | `05ea781f32ea`  |
| 3037   | No documented layout | `05ea781f32ea`  |
| 3030   | No documented layout | `05ea781f32ea`  |
| 3021   | Layout 2             | `05ea781f32ea`  |
| 3012   | Layout 2             | `05ea781f32ea`  |
| 3002   | Layout 2             | `05ea781f32ea`  |
| 2995   | Layout 2             | `05ea781f32ea`  |
| 2987   | Layout 2             | `05ea781f32ea`  |
| 2978   | Layout 2             | `05ea781f32ea`  |
| 2970   | Layout 2             | `05ea781f32ea`  |
| 2959   | Layout 2             | `05ea781f32ea`  |
| 2951   | Layout 2             | `05ea781f32ea`  |
| 2942   | Layout 2             | `05ea781f32ea`  |
| 2935   | Layout 2             | `05ea781f32ea`  |
| 2932   | Layout 2             | `05ea781f32ea`  |
| 2923   | Layout 2             | `05ea781f32ea`  |
| 2919   | Layout 2             | `05ea781f32ea`  |
| 2907   | No documented layout | `05ea781f32ea`  |
| 2900   | No documented layout | `05ea781f32ea`  |
| 2891   | Layout 1             | `05ea781f32ea`  |
| 2882   | Layout 1             | `05ea781f32ea`  |
| 2872   | Layout 1             | `05ea781f32ea`  |
| 2863   | Layout 1             | `05ea781f32ea`  |
| 2855   | Layout 1             | `05ea781f32ea`  |
| 2849   | Layout 1             | `05ea781f32ea`  |
| 2844   | Layout 1             | `05ea781f32ea`  |
| 2834   | Layout 1             | `05ea781f32ea`  |
| 2825   | Layout 1             | `05ea781f32ea`  |
| 2819   | Layout 1             | `05ea781f32ea`  |
| 2811   | Layout 1             | `05ea781f32ea`  |
| 2803   | Layout 1             | `05ea781f32ea`  |
| 2794   | Layout 1             | `05ea781f32ea`  |
| 2783   | Layout 1             | `05ea781f32ea`  |
| 2774   | Layout 1             | `05ea781f32ea`  |
| 2765   | Layout 1             | `05ea781f32ea`  |
| 2756   | Layout 1             | `05ea781f32ea`  |
| 2750   | Layout 1             | `05ea781f32ea`  |
| 2743   | Layout 1             | `05ea781f32ea`  |
| 2736   | Layout 1             | `05ea781f32ea`  |
| 2726   | Layout 1             | `05ea781f32ea`  |
| 2717   | Layout 1             | `05ea781f32ea`  |
| 2709   | Layout 1             | `05ea781f32ea`  |
| 2703   | Layout 1             | `05ea781f32ea`  |
| 2695   | Layout 1             | `05ea781f32ea`  |
| 2684   | Layout 1             | `05ea781f32ea`  |
| 2672   | Layout 1             | `05ea781f32ea`  |
| 2665   | Layout 1             | `05ea781f32ea`  |
| 2657   | Layout 1             | `05ea781f32ea`  |
| 2649   | Layout 1             | `05ea781f32ea`  |
| 2644   | Layout 1             | `05ea781f32ea`  |
| 2637   | Layout 1             | `05ea781f32ea`  |
| 2629   | Layout 1             | `05ea781f32ea`  |
| 2619   | Layout 1             | `05ea781f32ea`  |
| 2612   | Layout 1             | `05ea781f32ea`  |
| 2606   | Layout 1             | `05ea781f32ea`  |
| 2602   | Layout 1             | `05ea781f32ea`  |
| 2601   | Layout 1             | `05ea781f32ea`  |
| 2592   | Layout 1             | `05ea781f32ea`  |
| 2583   | Layout 1             | `05ea781f32ea`  |
| 2575   | Layout 1             | `05ea781f32ea`  |
| 2567   | Layout 1             | `05ea781f32ea`  |
| 2560   | Layout 1             | `05ea781f32ea`  |
| 2553   | Layout 1             | `05ea781f32ea`  |
| 2545   | Layout 1             | `05ea781f32ea`  |
| 2538   | Layout 1             | `05ea781f32ea`  |
| 2529   | Layout 1             | `05ea781f32ea`  |
| 2519   | Layout 1             | `05ea781f32ea`  |
| 2513   | Layout 1             | `05ea781f32ea`  |
| 2510   | Layout 1             | `05ea781f32ea`  |
| 2507   | Layout 1             | `05ea781f32ea`  |
| 2503   | Layout 1             | `05ea781f32ea`  |
| 2498   | Layout 1             | `05ea781f32ea`  |
| 2492   | Layout 1             | `05ea781f32ea`  |
| 2487   | Layout 1             | `05ea781f32ea`  |
| 2480   | Layout 1             | `05ea781f32ea`  |
| 2474   | Layout 1             | `05ea781f32ea`  |
| 2468   | Layout 1             | `05ea781f32ea`  |
| 2460   | Layout 1             | `05ea781f32ea`  |
| 2453   | Layout 1             | `05ea781f32ea`  |
| 2444   | Layout 1             | `05ea781f32ea`  |
| 2438   | Layout 1             | `05ea781f32ea`  |
| 2434   | Layout 1             | `05ea781f32ea`  |
| 2429   | Layout 1             | `05ea781f32ea`  |
| 2421   | Layout 1             | `05ea781f32ea`  |
| 2414   | Layout 1             | `05ea781f32ea`  |
| 2407   | Layout 1             | `05ea781f32ea`  |
| 2401   | Layout 1             | `05ea781f32ea`  |
| 2397   | Layout 1             | `05ea781f32ea`  |
| 2393   | Layout 1             | `05ea781f32ea`  |
| 2384   | Layout 1             | `05ea781f32ea`  |
| 2378   | Layout 1             | `05ea781f32ea`  |
| 2372   | Layout 1             | `05ea781f32ea`  |
| 2358   | Layout 1             | `05ea781f32ea`  |
| 2352   | Layout 1             | `05ea781f32ea`  |
| 2347   | Layout 1             | `05ea781f32ea`  |
| 2343   | Layout 1             | `05ea781f32ea`  |
| 2335   | Layout 1             | `05ea781f32ea`  |
| 2327   | Layout 1             | `05ea781f32ea`  |
| 2324   | Layout 1             | `05ea781f32ea`  |
| 2319   | Layout 1             | `05ea781f32ea`  |
| 2313   | Layout 1             | `05ea781f32ea`  |
| 2308   | Layout 1             | `05ea781f32ea`  |
| 2302   | Layout 1             | `05ea781f32ea`  |
| 2295   | Layout 1             | `05ea781f32ea`  |
| 2290   | Layout 1             | `05ea781f32ea`  |
| 2284   | Layout 1             | `05ea781f32ea`  |
| 2276   | Layout 1             | `05ea781f32ea`  |
| 2269   | Layout 1             | `05ea781f32ea`  |
| 2259   | Layout 1             | `05ea781f32ea`  |
| 2250   | Layout 1             | `05ea781f32ea`  |
| 2243   | Layout 1             | `05ea781f32ea`  |
| 2235   | Layout 1             | `05ea781f32ea`  |
| 2229   | Layout 1             | `05ea781f32ea`  |
| 2224   | Layout 1             | `05ea781f32ea`  |
| 2218   | Layout 1             | `05ea781f32ea`  |
| 2215   | Layout 1             | `05ea781f32ea`  |
| 2207   | Layout 1             | `05ea781f32ea`  |
| 2203   | Layout 1             | `05ea781f32ea`  |
| 2196   | Layout 1             | `05ea781f32ea`  |
| 2192   | Layout 1             | `05ea781f32ea`  |
| 2189   | Layout 1             | `05ea781f32ea`  |
| 2183   | Layout 1             | `05ea781f32ea`  |
| 2179   | Layout 1             | `05ea781f32ea`  |
| 2171   | Layout 1             | `05ea781f32ea`  |
| 2163   | Layout 1             | `05ea781f32ea`  |
| 2156   | Layout 1             | `05ea781f32ea`  |
| 2151   | Layout 1             | `05ea781f32ea`  |
| 2147   | Layout 1             | `05ea781f32ea`  |
| 2142   | Layout 1             | `05ea781f32ea`  |
| 2138   | Layout 1             | `05ea781f32ea`  |
| 2134   | Layout 1             | `05ea781f32ea`  |
| 2130   | Layout 1             | `05ea781f32ea`  |
| 2122   | Layout 1             | `05ea781f32ea`  |
| 2107   | Layout 1             | `05ea781f32ea`  |
| 2098   | Layout 1             | `05ea781f32ea`  |
| 2089   | Layout 1             | `05ea781f32ea`  |
| 2081   | Layout 1             | `05ea781f32ea`  |
| 2073   | Layout 1             | `05ea781f32ea`  |
| 2067   | Layout 1             | `05ea781f32ea`  |
| 2063   | Layout 1             | `05ea781f32ea`  |
| 2059   | Layout 1             | `05ea781f32ea`  |
| 2052   | Layout 1             | `05ea781f32ea`  |
| 2044   | Layout 1             | `05ea781f32ea`  |
| 2039   | Layout 1             | `05ea781f32ea`  |
| 2032   | Layout 1             | `05ea781f32ea`  |
| 2025   | Layout 1             | `05ea781f32ea`  |
| 2011   | Layout 1             | `05ea781f32ea`  |
| 2005   | Layout 1             | `05ea781f32ea`  |
| 2000   | Layout 1             | `05ea781f32ea`  |
| 1996   | Layout 1             | `05ea781f32ea`  |
| 1991   | Layout 1             | `05ea781f32ea`  |
| 1985   | Layout 1             | `05ea781f32ea`  |
| 1980   | Layout 1             | `05ea781f32ea`  |
| 1969   | Layout 1             | `05ea781f32ea`  |
| 1964   | Layout 1             | `05ea781f32ea`  |
| 1958   | Layout 1             | `05ea781f32ea`  |
| 1950   | Layout 1             | `05ea781f32ea`  |
| 1945   | Layout 1             | `05ea781f32ea`  |
| 1937   | Layout 1             | `05ea781f32ea`  |
| 1933   | Layout 1             | `05ea781f32ea`  |
| 1927   | Layout 1             | `05ea781f32ea`  |
| 1921   | Layout 1             | `05ea781f32ea`  |
| 1914   | Layout 1             | `05ea781f32ea`  |
| 1908   | Layout 1             | `05ea781f32ea`  |
| 1897   | Layout 1             | `05ea781f32ea`  |
| 1892   | Layout 1             | `05ea781f32ea`  |
| 1886   | Layout 1             | `05ea781f32ea`  |
| 1881   | Layout 1             | `05ea781f32ea`  |
| 1871   | Layout 1             | `05ea781f32ea`  |
| 1866   | Layout 1             | `05ea781f32ea`  |
| 1862   | Layout 1             | `05ea781f32ea`  |
| 1854   | Layout 1             | `05ea781f32ea`  |
| 1846   | Layout 1             | `05ea781f32ea`  |
| 1838   | Layout 1             | `05ea781f32ea`  |
| 1832   | Layout 1             | `05ea781f32ea`  |
| 1826   | Layout 1             | `05ea781f32ea`  |
| 1822   | Layout 1             | `05ea781f32ea`  |
| 1818   | Layout 1             | `05ea781f32ea`  |
| 1804   | Layout 1             | `05ea781f32ea`  |
| 1794   | Layout 1             | `05ea781f32ea`  |
| 1790   | Layout 1             | `05ea781f32ea`  |
| 1784   | Layout 1             | `05ea781f32ea`  |
| 1774   | Layout 1             | `05ea781f32ea`  |
| 1771   | Layout 1             | `05ea781f32ea`  |
| 1762   | Layout 1             | `05ea781f32ea`  |
| 1759   | Layout 1             | `05ea781f32ea`  |
| 1754   | Layout 1             | `05ea781f32ea`  |
| 1749   | Layout 1             | `05ea781f32ea`  |
| 1743   | Layout 1             | `05ea781f32ea`  |
| 1737   | Layout 1             | `05ea781f32ea`  |
| 1731   | Layout 1             | `05ea781f32ea`  |
| 1725   | Layout 1             | `05ea781f32ea`  |
| 1717   | Layout 1             | `05ea781f32ea`  |
| 1710   | Layout 1             | `05ea781f32ea`  |
| 1704   | Layout 1             | `05ea781f32ea`  |
| 1698   | Layout 1             | `05ea781f32ea`  |
| 1690   | Layout 1             | `05ea781f32ea`  |
| 1685   | Layout 1             | `05ea781f32ea`  |
| 1680   | Layout 1             | `05ea781f32ea`  |
| 1674   | Layout 1             | `05ea781f32ea`  |
| 1668   | Layout 1             | `05ea781f32ea`  |
| 1659   | Layout 1             | `05ea781f32ea`  |
| 1649   | Layout 1             | `05ea781f32ea`  |
| 1642   | Layout 1             | `05ea781f32ea`  |
| 1636   | Layout 1             | `05ea781f32ea`  |
| 1628   | Layout 1             | `05ea781f32ea`  |
| 1622   | Layout 1             | `05ea781f32ea`  |
| 1614   | Layout 1             | `05ea781f32ea`  |
| 1608   | Layout 1             | `05ea781f32ea`  |
| 1602   | Layout 1             | `05ea781f32ea`  |
| 1598   | Layout 1             | `05ea781f32ea`  |
| 1594   | Layout 1             | `05ea781f32ea`  |
| 1590   | Layout 1             | `05ea781f32ea`  |
| 1587   | Layout 1             | `05ea781f32ea`  |
| 1584   | Layout 1             | `05ea781f32ea`  |
| 1579   | Layout 1             | `05ea781f32ea`  |
| 1572   | Layout 1             | `05ea781f32ea`  |
| 1565   | Layout 1             | `05ea781f32ea`  |
| 1559   | Layout 1             | `05ea781f32ea`  |
| 1554   | Layout 1             | `05ea781f32ea`  |
| 1547   | Layout 1             | `05ea781f32ea`  |
| 1537   | Layout 1             | `05ea781f32ea`  |
| 1529   | Layout 1             | `05ea781f32ea`  |
| 1524   | Layout 1             | `05ea781f32ea`  |
| 1519   | Layout 1             | `05ea781f32ea`  |
| 1509   | No documented layout | `05ea781f32ea`  |
| 1506   | No documented layout | `05ea781f32ea`  |
| 1504   | No documented layout | `05ea781f32ea`  |
| 1500   | No documented layout | `05ea781f32ea`  |
| 1493   | No documented layout | `05ea781f32ea`  |
| 1489   | No documented layout | `05ea781f32ea`  |
| 1485   | No documented layout | `05ea781f32ea`  |
| 1481   | No documented layout | `05ea781f32ea`  |
| 1474   | No documented layout | `05ea781f32ea`  |
| 1466   | No documented layout | `05ea781f32ea`  |
| 1462   | No documented layout | `05ea781f32ea`  |
| 1459   | No documented layout | `05ea781f32ea`  |
| 1453   | No documented layout | `05ea781f32ea`  |
| 1450   | No documented layout | `05ea781f32ea`  |
| 1445   | No documented layout | `05ea781f32ea`  |
| 1439   | No documented layout | `05ea781f32ea`  |
| 1433   | No documented layout | `05ea781f32ea`  |
| 1430   | No documented layout | `05ea781f32ea`  |
| 1426   | No documented layout | `05ea781f32ea`  |
| 1421   | No documented layout | `05ea781f32ea`  |
| 1417   | No documented layout | `05ea781f32ea`  |
| 1416   | No documented layout | `05ea781f32ea`  |
| 1409   | No documented layout | `05ea781f32ea`  |
| 1405   | No documented layout | `05ea781f32ea`  |
| 1401   | No documented layout | `05ea781f32ea`  |
| 1396   | No documented layout | `05ea781f32ea`  |
| 1391   | No documented layout | `05ea781f32ea`  |
| 1390   | No documented layout | `05ea781f32ea`  |
| 1386   | No documented layout | `05ea781f32ea`  |
| 1381   | No documented layout | `05ea781f32ea`  |
| 1379   | No documented layout | `05ea781f32ea`  |
| 1372   | No documented layout | `05ea781f32ea`  |
| 1366   | No documented layout | `05ea781f32ea`  |
| 1364   | No documented layout | `05ea781f32ea`  |
| 1363   | No documented layout | `05ea781f32ea`  |
| 1360   | No documented layout | `05ea781f32ea`  |
| 1358   | No documented layout | `05ea781f32ea`  |
| 1355   | No documented layout | `05ea781f32ea`  |
| 1351   | No documented layout | `05ea781f32ea`  |
| 1348   | No documented layout | `05ea781f32ea`  |
| 1346   | No documented layout | `05ea781f32ea`  |
| 1341   | No documented layout | `05ea781f32ea`  |
| 1340   | No documented layout | `05ea781f32ea`  |
| 1338   | No documented layout | `05ea781f32ea`  |
| 1335   | No documented layout | `05ea781f32ea`  |
| 1333   | No documented layout | `05ea781f32ea`  |
| 1329   | No documented layout | `05ea781f32ea`  |
| 1327   | No documented layout | `05ea781f32ea`  |
| 1324   | No documented layout | `05ea781f32ea`  |
| 1321   | No documented layout | `05ea781f32ea`  |
| 1319   | No documented layout | `05ea781f32ea`  |
| 1318   | No documented layout | `05ea781f32ea`  |
| 1316   | No documented layout | `05ea781f32ea`  |
| 1313   | No documented layout | `05ea781f32ea`  |
| 1311   | No documented layout | `05ea781f32ea`  |
| 1309   | No documented layout | `05ea781f32ea`  |
| 1304   | No documented layout | `05ea781f32ea`  |
| 1292   | No documented layout | `05ea781f32ea`  |
| 1286   | No documented layout | `05ea781f32ea`  |
| 1280   | No documented layout | `05ea781f32ea`  |
| 1276   | No documented layout | `05ea781f32ea`  |
| 1267   | No documented layout | `05ea781f32ea`  |
| 1261   | No documented layout | `05ea781f32ea`  |
| 1256   | No documented layout | `05ea781f32ea`  |
| 1250   | No documented layout | `05ea781f32ea`  |
| 1246   | No documented layout | `05ea781f32ea`  |
| 1239   | No documented layout | `05ea781f32ea`  |
| 1230   | No documented layout | `05ea781f32ea`  |
| 1226   | No documented layout | `05ea781f32ea`  |
| 1220   | No documented layout | `05ea781f32ea`  |
| 1217   | No documented layout | `05ea781f32ea`  |
| 1211   | No documented layout | `05ea781f32ea`  |
| 1210   | No documented layout | `05ea781f32ea`  |
| 1208   | No documented layout | `05ea781f32ea`  |
| 1203   | No documented layout | `05ea781f32ea`  |
| 1197   | No documented layout | `05ea781f32ea`  |
| 1194   | No documented layout | `05ea781f32ea`  |
| 1192   | No documented layout | `05ea781f32ea`  |
| 1187   | No documented layout | `05ea781f32ea`  |
| 1183   | No documented layout | `05ea781f32ea`  |
| 1177   | No documented layout | `05ea781f32ea`  |
| 1173   | No documented layout | `05ea781f32ea`  |
| 1167   | No documented layout | `05ea781f32ea`  |
| 1164   | No documented layout | `05ea781f32ea`  |
| 1156   | No documented layout | `05ea781f32ea`  |
| 1149   | No documented layout | `05ea781f32ea`  |
| 1144   | No documented layout | `05ea781f32ea`  |
| 1137   | No documented layout | `05ea781f32ea`  |
| 1132   | No documented layout | `05ea781f32ea`  |
| 1127   | No documented layout | `05ea781f32ea`  |
| 1122   | No documented layout | `05ea781f32ea`  |
| 1118   | No documented layout | `05ea781f32ea`  |
| 1114   | No documented layout | `05ea781f32ea`  |
| 1109   | No documented layout | `05ea781f32ea`  |
| 1102   | No documented layout | `05ea781f32ea`  |
| 1096   | No documented layout | `05ea781f32ea`  |
| 1088   | No documented layout | `05ea781f32ea`  |
| 1081   | No documented layout | `05ea781f32ea`  |
| 1076   | No documented layout | `05ea781f32ea`  |
| 1069   | No documented layout | `05ea781f32ea`  |
| 1064   | No documented layout | `05ea781f32ea`  |
| 1058   | No documented layout | `05ea781f32ea`  |
| 1051   | No documented layout | `05ea781f32ea`  |
| 1044   | No documented layout | `05ea781f32ea`  |
| 1036   | No documented layout | `05ea781f32ea`  |
| 1026   | No documented layout | `05ea781f32ea`  |
| 1016   | No documented layout | `05ea781f32ea`  |
| 1009   | No documented layout | `05ea781f32ea`  |
| 1005   | No documented layout | `05ea781f32ea`  |
| 1000   | No documented layout | `05ea781f32ea`  |
| 998    | No documented layout | `05ea781f32ea`  |
| 990    | No documented layout | `05ea781f32ea`  |
| 979    | No documented layout | `05ea781f32ea`  |
| 972    | No documented layout | `05ea781f32ea`  |
| 963    | No documented layout | `05ea781f32ea`  |
| 955    | No documented layout | `05ea781f32ea`  |
| 946    | No documented layout | `05ea781f32ea`  |
| 938    | No documented layout | `05ea781f32ea`  |
| 927    | No documented layout | `05ea781f32ea`  |
| 911    | No documented layout | `05ea781f32ea`  |
| 904    | No documented layout | `05ea781f32ea`  |
| 899    | No documented layout | `05ea781f32ea`  |
| 894    | No documented layout | `05ea781f32ea`  |
| 885    | No documented layout | `05ea781f32ea`  |
| 879    | No documented layout | `05ea781f32ea`  |
| 872    | No documented layout | `05ea781f32ea`  |
| 864    | No documented layout | `05ea781f32ea`  |
| 855    | No documented layout | `05ea781f32ea`  |
| 853    | No documented layout | `05ea781f32ea`  |
| 845    | No documented layout | `05ea781f32ea`  |
| 837    | No documented layout | `05ea781f32ea`  |
| 829    | No documented layout | `05ea781f32ea`  |
| 822    | No documented layout | `05ea781f32ea`  |
| 814    | No documented layout | `05ea781f32ea`  |
| 805    | No documented layout | `05ea781f32ea`  |
| 794    | No documented layout | `05ea781f32ea`  |
| 787    | No documented layout | `05ea781f32ea`  |
| 780    | No documented layout | `05ea781f32ea`  |
| 771    | No documented layout | `05ea781f32ea`  |
| 760    | No documented layout | `05ea781f32ea`  |
| 748    | No documented layout | `05ea781f32ea`  |
| 741    | No documented layout | `05ea781f32ea`  |
| 736    | No documented layout | `05ea781f32ea`  |
| 731    | No documented layout | `05ea781f32ea`  |
| 723    | No documented layout | `05ea781f32ea`  |
| 711    | No documented layout | `05ea781f32ea`  |
| 707    | No documented layout | `05ea781f32ea`  |
| 697    | No documented layout | `05ea781f32ea`  |
| 689    | No documented layout | `05ea781f32ea`  |
| 683    | No documented layout | `05ea781f32ea`  |
| 678    | No documented layout | `05ea781f32ea`  |
| 670    | No documented layout | `05ea781f32ea`  |
| 661    | No documented layout | `05ea781f32ea`  |
| 656    | No documented layout | `05ea781f32ea`  |
| 652    | No documented layout | `05ea781f32ea`  |
| 643    | No documented layout | `05ea781f32ea`  |
| 637    | No documented layout | `05ea781f32ea`  |
| 630    | No documented layout | `05ea781f32ea`  |
| 627    | No documented layout | `05ea781f32ea`  |
| 621    | No documented layout | `05ea781f32ea`  |
| 617    | No documented layout | `05ea781f32ea`  |
| 615    | No documented layout | `05ea781f32ea`  |
| 606    | No documented layout | `05ea781f32ea`  |
| 599    | No documented layout | `05ea781f32ea`  |
| 592    | No documented layout | `05ea781f32ea`  |
| 586    | No documented layout | `05ea781f32ea`  |
| 577    | No documented layout | `05ea781f32ea`  |
| 569    | No documented layout | `05ea781f32ea`  |
| 561    | No documented layout | `05ea781f32ea`  |
| 554    | No documented layout | `05ea781f32ea`  |
| 542    | No documented layout | `05ea781f32ea`  |
| 532    | No documented layout | `05ea781f32ea`  |
| 531    | No documented layout | `05ea781f32ea`  |
| 526    | No documented layout | `05ea781f32ea`  |
| 521    | No documented layout | `05ea781f32ea`  |
| 517    | No documented layout | `05ea781f32ea`  |
| 510    | No documented layout | `05ea781f32ea`  |
| 508    | No documented layout | `05ea781f32ea`  |
| 504    | No documented layout | `05ea781f32ea`  |
| 497    | No documented layout | `05ea781f32ea`  |
| 491    | No documented layout | `05ea781f32ea`  |
| 485    | No documented layout | `05ea781f32ea`  |
| 478    | No documented layout | `05ea781f32ea`  |
| 472    | No documented layout | `05ea781f32ea`  |
| 466    | No documented layout | `05ea781f32ea`  |
| 457    | No documented layout | `05ea781f32ea`  |
| 452    | No documented layout | `05ea781f32ea`  |
| 449    | No documented layout | `05ea781f32ea`  |
| 435    | No documented layout | `05ea781f32ea`  |

<!-- versions:end -->

## Companion Files

The file is self-contained. The handler reads class names through the shared
LOC lookup:

| File                  | Required | Role                                   |
| --------------------- | -------- | -------------------------------------- |
| `languagedata_en.loc` | Optional | Class names (LOC type 21, `str_id1` = class type) |

All multi-byte values are little-endian.

## Layout 3

Client 3561 added 16 bytes to the Stat Body: 8 zero bytes before
`max_varied_speed` and 8 after it. Without them, all 6,157 level records are the
same on clients 3537 and 3561. The zero run after the class groups stays 200
bytes. The hex in an `unknown_<hex>` name is the offset in Layout 2.

### File Layout

A PABR file with no row count after the magic: the class groups start at
`+0x04`, and each group opens with its own level count. After the groups come
200 zero bytes, then a PABR string table with the layout of
`employeeexp.bss`.

| Offset                      | Type                                  | Field                | Notes                                                             |
| --------------------------- | ------------------------------------- | -------------------- | ----------------------------------------------------------------- |
| `+0x00`                     | char[4]                               | magic                | ASCII `PABR`                                                      |
| `+0x04`                     | Class Group[while level_count != 0]   | class_groups         | One group per class slot, 47 groups (class types 0 to 46) on client 3464; they end at the first `level_count` of `0`, the start of `unknown_after_class_groups` |
| `class_groups+0x00`         | bytes[200]                            | unknown_after_class_groups | Always 0; the size of one Layout 2 stat body                             |
| `class_groups+0xC8`         | String Table                          | string_table         | See String Table                                                  |
| `string_table+0x00`         | u32                                   | table_start          | Offset of the string table                                        |
| `string_table+0x04`         | u32                                   | zero                 | Always 0                                                          |

The walk over the groups ends 200 bytes before the stored `table_start`. The string table holds one wide string,
`1D1`. The parser ends the groups at the first `level_count` of `0` or at
`table_start`, whichever comes first, and then needs exactly 200 zero bytes
before `table_start`.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                |
| ------- | ------------------ | ------------ | ------------------------------------ |
| `+0x00` | u32                | string_count | `1` on client 3464                   |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries                  |

### Class Group (variable: 4 bytes + levels)

`4 + 252 x level_count` bytes.

| Offset  | Type                      | Field       | Notes                                          |
| ------- | ------------------------- | ----------- | ---------------------------------------------- |
| `+0x00` | u32                       | level_count | `131` in every group on client 3464 (levels 0 to 130) |
| `+0x04` | Level Record[level_count] | levels      | `level_count` level records, level 0 first     |

### Level Record (252 bytes)

| Offset  | Type      | Field      | Notes                                                           |
| ------- | --------- | ---------- | --------------------------------------------------------------- |
| `+0x00` | u32       | class_type | Equals the group index; the class type `getClassType()` returns |
| `+0x04` | u32       | level      | Equals the record index in the group                            |
| `+0x08` | u64       | require_exp | EXP from `level` to the next, the same in every group (EXP to the Next Level) |
| `+0x10` | bytes[20] | unknown_10 | Always 0                                                        |
| `+0x24` | Stat Body | stats      | See Stat Body                                                   |

### Stat Body (216 bytes)

Offsets are from the start of the body, `+0x24` in a level record and `+0x01`
in a [hardcorecharacterstatstaticstatus.bss](hardcorecharacterstatstaticstatus_bss.md)
row; the `unknown_*` names follow these offsets in both files. Every offset
not named below is 0 in every body on client 3464.

| Offset  | Type      | Field               | Notes                                                 |
| ------- | --------- | ------------------- | ----------------------------------------------------- |
| `+0x00` | u32       | unknown_00          | Always `0`                                            |
| `+0x04` | f32       | max_hp              | Always `1.0` here; mount HP in `servantexperience.dbss` |
| `+0x08` | u32       | max_mp              | Always `1` here; mount stamina in `servantexperience.dbss` |
| `+0x0C` | bytes[20] | unknown_0c          | Always `0`                                            |
| `+0x20` | f32       | unknown_20          | Always `1.0`                                          |
| `+0x24` | bytes[20] | unknown_24          | Always `0`                                            |
| `+0x38` | u32       | max_critical_rate   | Always `0`; `5` for mounts                            |
| `+0x3C` | u32       | max_drop_item_luck  | `0` at level 0, `5` from level 1                      |
| `+0x40` | u32       | max_fishing_luck    | `0` at level 0, `5` from level 1                      |
| `+0x44` | u32       | max_collection_luck | `0` at level 0, `5` from level 1                      |
| `+0x48` | bytes[8]  | unknown_48          | Always `0`; `characterstatic.dbss` and `servantexperience.dbss` set the u32 at `+0x48`, see Notes |
| `+0x50` | f32       | unknown_50          | Always `1.0`                                          |
| `+0x54` | bytes[24] | unknown_54          | Always `0`                                            |
| `+0x6C` | u32[3]    | max_varied_speed    | Attack, movement and casting speed limits; `0, 0, 0` at level 0, `5, 5, 5` from level 1 |
| `+0x78` | bytes[8] | unknown_layout_3_78 | Always `0` (client 3561) |
| `+0x80` | f32       | unknown_70          | Always `1.0`                                          |
| `+0x84` | f32       | ap_bonus            | `LVDD`; `0` below level 60, `1.0` from level 60       |
| `+0x88` | f32       | dp_bonus            | `LVPV`; `0` below level 56, `1.0` from level 56       |
| `+0x8C` | bytes[76] | unknown_7c          | Always `0`                                            |

`ap_bonus` and `dp_bonus` are the `lvdd` and `lvpv` values of the level-up
window. `PaGlobalFunc_Levelup_Info_All_SelfPlayerCurrentLevelInfo(...,
lvdd, lvpv)` in `panel_window_levelup_info_all_2.luac` (decompiled with
unluac) clears `lvpv` unless the player is level 56 and `lvdd` unless the
player is level 60, then shows `lvdd` on the Attack line and `lvpv` on the
Defense line. Those are the two levels where `dp_bonus` and `ap_bonus` change
from 0 to 1.

## Layout 2

The Stat Body is 200 bytes, so a level record is 236 bytes.

### Class Group (variable: 4 bytes + levels)

| Offset  | Type                      | Field       | Notes                                          |
| ------- | ------------------------- | ----------- | ---------------------------------------------- |
| `+0x00` | u32                       | level_count | |
| `+0x04` | Level Record[level_count] | levels | |

### Level Record (236 bytes)

| Offset  | Type      | Field      | Notes                                                           |
| ------- | --------- | ---------- | --------------------------------------------------------------- |
| `+0x00` | u32       | class_type | |
| `+0x04` | u32       | level | |
| `+0x08` | u64       | require_exp | |
| `+0x10` | bytes[20] | unknown_10 | |
| `+0x24` | Stat Body | stats | |

### Stat Body (200 bytes)

| Offset  | Type      | Field               | Notes                                                 |
| ------- | --------- | ------------------- | ----------------------------------------------------- |
| `+0x00` | u32       | unknown_00 | |
| `+0x04` | f32       | max_hp | |
| `+0x08` | u32       | max_mp | |
| `+0x0C` | bytes[20] | unknown_0c | |
| `+0x20` | f32       | unknown_20 | |
| `+0x24` | bytes[20] | unknown_24 | |
| `+0x38` | u32       | max_critical_rate | |
| `+0x3C` | u32       | max_drop_item_luck | |
| `+0x40` | u32       | max_fishing_luck | |
| `+0x44` | u32       | max_collection_luck | |
| `+0x48` | bytes[8]  | unknown_48 | |
| `+0x50` | f32       | unknown_50 | |
| `+0x54` | bytes[16] | unknown_54 | |
| `+0x64` | u32[3]    | max_varied_speed | |
| `+0x70` | f32       | unknown_70 | |
| `+0x74` | f32       | ap_bonus | |
| `+0x78` | f32       | dp_bonus | |
| `+0x7C` | bytes[76] | unknown_7c | |

## Layout 1

On client 1784 a level record is 298 bytes. `class_type` is a u8, the run
after `level` is 20 bytes, and the stat body is 270 bytes: an i16 after
`max_mp` moves every later field 2 bytes on, `unknown_54` is 12 bytes longer
and the tail after `dp_bonus` is 56 bytes longer. Up to client 2235 the
groups run up to the string table with no zero run between. Client 1784 has
82 groups (class types 0 to 31 and 51 to 100). From client 2243 the groups
end in 200 zero bytes, as in Layout 2, and client 2891 has 37 groups (class
types 0 to 36).

### File Layout

| Offset              | Type                     | Field        | Notes                                                |
| ------------------- | ------------------------ | ------------ | ---------------------------------------------------- |
| `+0x00`             | char[4]                  | magic        | ASCII `PABR`                                         |
| `+0x04`             | Class Group[..table_start] | class_groups | Groups back to back until `table_start`. From client 2243 the last 200 bytes are 0 and read as 50 groups with a `level_count` of `0` |
| `class_groups+0x00` | String Table             | string_table | Two strings on client 1784, `1D1` and an empty one   |
| `EOF-0x08`          | u32                      | table_start  | Offset of the string table, where the groups end     |
| `EOF-0x04`          | u32                      | zero         | Always 0                                             |

### Level Record (298 bytes)

| Offset  | Type      | Field      | Notes                       |
| ------- | --------- | ---------- | --------------------------- |
| `+0x00` | u8        | class_type | The class type of the group |
| `+0x01` | bytes[3]  | unknown_01 | Byte 0 is the same in every record of a file and differs from build to build (`0x7C` on client 1784, `0x95` on client 1594, `0x02` on client 2891). Bytes 1 and 2 are always 0 |
| `+0x04` | u32       | level      | Equals the record index in the group |
| `+0x08` | u64       | require_exp | Always 0 on client 1784, see EXP to the Next Level |
| `+0x10` | bytes[12] | unknown_10 | Always 0                    |
| `+0x1C` | Stat Body | stats      | See Stat Body               |

### Stat Body (270 bytes)

Fields are unaligned. On the 4,192 (class, level) records client 1784
shares with client 3473, every field named in Layout 2 holds the same value
in both. Where the 12 extra bytes before `max_varied_speed` sit inside the
zero run is not known. They are counted into `unknown_54`.

| Offset  | Type      | Field               | Notes                                                 |
| ------- | --------- | ------------------- | ----------------------------------------------------- |
| `+0x00` | u32       | unknown_00          | Always `0`                                            |
| `+0x04` | f32       | max_hp              | Always `1.0`                                          |
| `+0x08` | u32       | max_mp              | Always `1`                                            |
| `+0x0C` | i16       | unknown_old_0c      | `0` at level 0, `100` at level 1, then `+2` per level up to `298` at level 100; the `StunGauge` pattern of the sheet in Field Names, at the place of the i16 that [servantexperience.dbss](../dbss/servantexperience_dbss.md) Layout 1 holds |
| `+0x0E` | bytes[20] | unknown_0c          | Always `0`                                            |
| `+0x22` | f32       | unknown_20          | Always `1.0`                                          |
| `+0x26` | bytes[20] | unknown_24          | Always `0`                                            |
| `+0x3A` | u32       | max_critical_rate   | Always `0`                                            |
| `+0x3E` | u32       | max_drop_item_luck  | `0` at level 0, `5` from level 1                      |
| `+0x42` | u32       | max_fishing_luck    | `0` at level 0, `5` from level 1                      |
| `+0x46` | u32       | max_collection_luck | `0` at level 0, `5` from level 1                      |
| `+0x4A` | bytes[8]  | unknown_48          | Always `0`                                            |
| `+0x52` | f32       | unknown_50          | Always `1.0`                                          |
| `+0x56` | bytes[28] | unknown_54          | Always `0`                                            |
| `+0x72` | u32[3]    | max_varied_speed    | `0, 0, 0` at level 0, `5, 5, 5` from level 1          |
| `+0x7E` | f32       | unknown_70          | Always `1.0`                                          |
| `+0x82` | f32       | ap_bonus            | `0` below level 60, `1.0` from level 60               |
| `+0x86` | f32       | dp_bonus            | `0` below level 56, `1.0` from level 56               |
| `+0x8A` | bytes[72] | unknown_7c          | Always `0`                                            |
| `+0xD2` | u32       | unknown_d2          | `1000000` in every body on client 1784                |
| `+0xD6` | bytes[8]  | unknown_d6          | Always `0`                                            |
| `+0xDE` | u32[9]    | unknown_de          | `1` in all nine, in every body on client 1784         |
| `+0x102` | bytes[12] | unknown_102        | Always `0`                                            |

## Notes

- The parser reads Layout 1 groups up to the first `level_count` of `0` or
  up to `table_start`, and then needs 0 or 200 zero bytes before
  `table_start`. It keeps a group's class type from its first record and
  needs every later record to hold the same class type and its own level,
  and the class types to rise from group to group. Read as a u32,
  `class_type` and `unknown_01` give `0x7C00` and up on client 1784, which
  is why the Layout 2 reading broke there.
- `unknown_01` byte 0 reads as the padding after a u8 class type: it holds
  one value per file, and that value changes between most builds from 1519
  to 2891. It is `0` on 13 of the 206 Layout 1 test clients (2401 to 2434
  and 2553 to 2601).

- On client 3464 the 47 groups are byte-identical apart from `class_type`,
  and each group holds four distinct stat bodies: level 0, levels 1 to 55,
  levels 56 to 59 and levels 60 to 130. The unused class types (13, 14, 18,
  22 and those above the last class) have the same records as Warrior.
- Each row of [hardcorecharacterstatstaticstatus.bss](hardcorecharacterstatstaticstatus_bss.md)
  holds a stat body; on client 3464 every one equals the level 60 body here.
- The stat body is `_bss/experience/stat_body.py`, which both handlers import.
- On client 3464 two more files carry the same 200-byte body:
  `characterstatic.dbss` (15,064 bodies found by its four `1.0` floats) and
  every record of [servantexperience.dbss](../dbss/servantexperience_dbss.md), where
  the body starts at record `+0x0A` and holds the mount's max HP (`+0x04`),
  max stamina (`+0x08`) and max weight (`+0x48`, LT x 10,000), checked
  against the stable window. Both hold `5, 5, 5` in the three luck limits
  and `10, 10, 10` in `max_varied_speed`; `servantexperience.dbss` also
  holds `5` in `max_critical_rate`. `characterstatic.dbss` also sets the u32 at
  `+0x48`, max weight, which is 0 here: `1` on 13,629 bodies, `100000` on 1,177, `0` on
  254 and `10000000` on 4. `servantexperience.dbss` keeps three inline `1D1`
  strings at body `+0xA0`, the place of this file's string fields (The `1D1`
  String).
- bdo-data-extractor describes 228-byte records with 20 reserved bytes and the
  stat body at `+0x1C`. On client 3464 that run (`require_exp` and `unknown_10`) is 28 bytes and the
  records are 236 bytes; with 228 the groups do not end before the string
  table. Its stat-relative `apBonus` (+116, `+0x74`) and `dpBonus` (+120,
  `+0x78`) are `ap_bonus` and `dp_bonus` here.
- The level-up window gets HP, MP, stun and weight gains from the same event
  (`hp, mp, stun, weight, lvdd, lvpv`), but no field of this file changes
  with them. `max_hp` and `max_mp` hold `1.0` and `1` on every level, the
  level 0 placeholders of `servantexperience.dbss`, so player HP and MP come
  from another table.

## Field Names

The names of the luck and speed limits and of `ap_bonus` and `dp_bonus` follow the `Pc_Table` sheet of a private server's `DataSheets.bexcel` on client 1784, which shares 4,192 (class, level) rows with client 3473. `LVDD` equals `ap_bonus` and `LVPV` equals `dp_bonus` on all 4,192. `MaxAttackSpeed`, `MaxMoveSpeed`, `MaxCastingSpeed`, `MaxDropItemLuck`, `MaxFishingLuck` and `MaxCollectionLuck` are `0` on level 0 and `5` from level 1, the pattern of `+0x3C` to `+0x44` and `+0x64` to `+0x6C` on all 4,192 rows, and `MaxCriticalRate` is `0` on every row, as is `+0x38`.

Here all six limits hold `5`. [servantexperience.dbss](../dbss/servantexperience_dbss.md#field-names) tells them apart: its `Servant_Table` holds `5` in the four critical and luck columns and `10` in the three speed columns, and its body holds `5` at `+0x38` to `+0x44` and `10` at `+0x64`. The 2016 client's `gc::CharacterStatStaticStatus` lists `_maxCriticalHitPoint`, `_maxDropItemPoint`, `_maxFishingPoint` and `_maxCollectionPoint` in that order, which splits the four, and `_maxVariedSpeedPoint` as one array of three.

`StunGauge` and `Suspension` (`100` on level 1, rising with level) are not in this file.

`require_exp` is the `RequireEXP` column, which follows `Class` and `Level` in the `Pc_Table` developer sheet of client 1784 as the u64 follows `class_type` and `level` here.

## EXP to the Next Level

On client 3537 `require_exp` is the same in all 47 groups: 20 on levels 0 and 1, then 24, 28, 33, 39, 58 up to 14,313,752,948,579 on level 99, which levels 100 to 130 repeat. It never falls from one level to the next. Client 3473 holds the same values.

Client 1784 holds 0 on every record because its developer sheet has the column as `%RequireEXP`, and the sheet compiler leaves `%` columns out of the client's file. The sheet fills it on all 4,192 (class, level) rows: 5, 5, 6, 12, 46, 70, 94 from level 0 up, the same for every class up to level 70 (279,116,481,945,600). I checked its use in the game code of client 1784: while a character's EXP reaches the value of its level, the server subtracts it and raises the level by one, and it sends the current level's value to the client. The client Lua reads that one through `getNeedExp_s64()` for the bar in `panel_selfplayerexpgage.luac`.

The name on client 3537 rests on the place of the field and the shape of its curve: the values are lower than those of the 1784 sheet from level 4 up, so the two curves cannot be matched row by row.

## Open Questions

### The Constant Fields

`unknown_20`, `unknown_50` and `unknown_70` hold `1.0` in every body, and no `Pc_Table` column holds `1.0`. `unknown_50` sits where the 2016 member order has `_productionHit`, but `ProductionHit` is `0` on every sheet row. [servantexperience.dbss](../dbss/servantexperience_dbss.md#the-constant-fields) has the same three fields.

### The `max_varied_speed` Order

The three limits are equal in every body (`5` here, `10` for mounts), so the data does not tell which index is attack, movement or casting speed. The sheet lists `MaxAttackSpeed`, `MaxMoveSpeed` and `MaxCastingSpeed` in that order. `FromClient_CharInfoBasic_All_PotentialUpdate` in `panel_characterinfo_basic_all_3.lua` reads three speed indexes, `0` movement, `1` attack and `1 + _battleSpeed` casting, caps `characterStatPointSpeed(i)` at `characterStatPointLimitedSpeed(i)` and shows the result minus 5; a character with no speed gear shows `0`. If `characterStatPointLimitedSpeed` returns these limits, a player's limit of `5` would cap the shown value at `0`, so the player limit likely comes from elsewhere; which Lua index maps to which array index is open.

### The `1D1` String

The string table holds the dice expression `1D1`, in the form of the
`employeeexp.bss` growth dice (`1D5+30`). String index 0 is that string, so
any of the always-0 u32 fields could be an index to it; no field holds a
nonzero index. [servantexperience.dbss](../dbss/servantexperience_dbss.md) points
to body `+0xA0`, `+0xA8` and `+0xB0`: its records store three inline `1D1`
strings, each followed by a 0 u32, from the matching place in the body. The
use of the dice stays open.
