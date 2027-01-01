# `familyworkoption.bss` Format

## Purpose

The family work system, where a character of the family is sent to fish, gather or
process. The file holds the 13 works, the places each work can be done
at with their positions, and the three categories the works are listed under.
On client 3561 there are 133 places.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes  | Records                                                                         | Row bytes |
| ------ | -------------- | ---------------------- | ------ | ------------------------------------------------------------------------------- | --------- |
| 1      | 3537 and later | `familyworkoption.bss` | 14,754 | 4 Option Pair, 13 Work Type, 13 Place List, 3 Category, 133 Place, 451 Position | 16        |

| Layout | File                   | Known            | Unknown         |
| ------ | ---------------------- | ---------------- | --------------- |
| 1      | `familyworkoption.bss` | 11,420 B (77.4%) | 3,334 B (22.6%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `2949a5ff479e`  |
| 3561   | Layout 1 | `2949a5ff479e`  |
| 3537   | Layout 1 | `2949a5ff479e`  |
| 3483   | No file  | `2949a5ff479e`  |
| 3482   | No file  | `2949a5ff479e`  |
| 3474   | No file  | `2949a5ff479e`  |
| 3473   | No file  | `2949a5ff479e`  |
| 3464   | No file  | `2949a5ff479e`  |
| 3458   | No file  | `2949a5ff479e`  |
| 3454   | No file  | `2949a5ff479e`  |
| 3444   | No file  | `2949a5ff479e`  |
| 3435   | No file  | `2949a5ff479e`  |
| 3426   | No file  | `2949a5ff479e`  |
| 3418   | No file  | `2949a5ff479e`  |
| 3412   | No file  | `2949a5ff479e`  |
| 3402   | No file  | `2949a5ff479e`  |
| 3396   | No file  | `2949a5ff479e`  |
| 3387   | No file  | `2949a5ff479e`  |
| 3381   | No file  | `2949a5ff479e`  |
| 3373   | No file  | `2949a5ff479e`  |
| 3364   | No file  | `2949a5ff479e`  |
| 3356   | No file  | `2949a5ff479e`  |
| 3349   | No file  | `2949a5ff479e`  |
| 3342   | No file  | `2949a5ff479e`  |
| 3335   | No file  | `2949a5ff479e`  |
| 3326   | No file  | `2949a5ff479e`  |
| 3321   | No file  | `2949a5ff479e`  |
| 3314   | No file  | `2949a5ff479e`  |
| 3303   | No file  | `2949a5ff479e`  |
| 3302   | No file  | `2949a5ff479e`  |
| 3293   | No file  | `2949a5ff479e`  |
| 3283   | No file  | `2949a5ff479e`  |
| 3275   | No file  | `2949a5ff479e`  |
| 3267   | No file  | `2949a5ff479e`  |
| 3258   | No file  | `2949a5ff479e`  |
| 3251   | No file  | `2949a5ff479e`  |
| 3242   | No file  | `2949a5ff479e`  |
| 3235   | No file  | `2949a5ff479e`  |
| 3229   | No file  | `2949a5ff479e`  |
| 3212   | No file  | `2949a5ff479e`  |
| 3203   | No file  | `2949a5ff479e`  |
| 3193   | No file  | `2949a5ff479e`  |
| 3186   | No file  | `2949a5ff479e`  |
| 3177   | No file  | `2949a5ff479e`  |
| 3169   | No file  | `2949a5ff479e`  |
| 3158   | No file  | `2949a5ff479e`  |
| 3151   | No file  | `2949a5ff479e`  |
| 3144   | No file  | `2949a5ff479e`  |
| 3133   | No file  | `2949a5ff479e`  |
| 3125   | No file  | `2949a5ff479e`  |
| 3118   | No file  | `2949a5ff479e`  |
| 3111   | No file  | `2949a5ff479e`  |
| 3103   | No file  | `2949a5ff479e`  |
| 3095   | No file  | `2949a5ff479e`  |
| 3086   | No file  | `2949a5ff479e`  |
| 3072   | No file  | `2949a5ff479e`  |
| 3062   | No file  | `2949a5ff479e`  |
| 3052   | No file  | `2949a5ff479e`  |
| 3045   | No file  | `2949a5ff479e`  |
| 3037   | No file  | `2949a5ff479e`  |
| 3030   | No file  | `2949a5ff479e`  |
| 3021   | No file  | `2949a5ff479e`  |
| 3012   | No file  | `2949a5ff479e`  |
| 3002   | No file  | `2949a5ff479e`  |
| 2995   | No file  | `2949a5ff479e`  |
| 2987   | No file  | `2949a5ff479e`  |
| 2978   | No file  | `2949a5ff479e`  |
| 2970   | No file  | `2949a5ff479e`  |
| 2959   | No file  | `2949a5ff479e`  |
| 2951   | No file  | `2949a5ff479e`  |
| 2942   | No file  | `2949a5ff479e`  |
| 2935   | No file  | `2949a5ff479e`  |
| 2932   | No file  | `2949a5ff479e`  |
| 2923   | No file  | `2949a5ff479e`  |
| 2919   | No file  | `2949a5ff479e`  |
| 2907   | No file  | `2949a5ff479e`  |
| 2900   | No file  | `2949a5ff479e`  |
| 2891   | No file  | `2949a5ff479e`  |
| 2882   | No file  | `2949a5ff479e`  |
| 2872   | No file  | `2949a5ff479e`  |
| 2863   | No file  | `2949a5ff479e`  |
| 2855   | No file  | `2949a5ff479e`  |
| 2849   | No file  | `2949a5ff479e`  |
| 2844   | No file  | `2949a5ff479e`  |
| 2834   | No file  | `2949a5ff479e`  |
| 2825   | No file  | `2949a5ff479e`  |
| 2819   | No file  | `2949a5ff479e`  |
| 2811   | No file  | `2949a5ff479e`  |
| 2803   | No file  | `2949a5ff479e`  |
| 2794   | No file  | `2949a5ff479e`  |
| 2783   | No file  | `2949a5ff479e`  |
| 2774   | No file  | `2949a5ff479e`  |
| 2765   | No file  | `2949a5ff479e`  |
| 2756   | No file  | `2949a5ff479e`  |
| 2750   | No file  | `2949a5ff479e`  |
| 2743   | No file  | `2949a5ff479e`  |
| 2736   | No file  | `2949a5ff479e`  |
| 2726   | No file  | `2949a5ff479e`  |
| 2717   | No file  | `2949a5ff479e`  |
| 2709   | No file  | `2949a5ff479e`  |
| 2703   | No file  | `2949a5ff479e`  |
| 2695   | No file  | `2949a5ff479e`  |
| 2684   | No file  | `2949a5ff479e`  |
| 2672   | No file  | `2949a5ff479e`  |
| 2665   | No file  | `2949a5ff479e`  |
| 2657   | No file  | `2949a5ff479e`  |
| 2649   | No file  | `2949a5ff479e`  |
| 2644   | No file  | `2949a5ff479e`  |
| 2637   | No file  | `2949a5ff479e`  |
| 2629   | No file  | `2949a5ff479e`  |
| 2619   | No file  | `2949a5ff479e`  |
| 2612   | No file  | `2949a5ff479e`  |
| 2606   | No file  | `2949a5ff479e`  |
| 2602   | No file  | `2949a5ff479e`  |
| 2601   | No file  | `2949a5ff479e`  |
| 2592   | No file  | `2949a5ff479e`  |
| 2583   | No file  | `2949a5ff479e`  |
| 2575   | No file  | `2949a5ff479e`  |
| 2567   | No file  | `2949a5ff479e`  |
| 2560   | No file  | `2949a5ff479e`  |
| 2553   | No file  | `2949a5ff479e`  |
| 2545   | No file  | `2949a5ff479e`  |
| 2538   | No file  | `2949a5ff479e`  |
| 2529   | No file  | `2949a5ff479e`  |
| 2519   | No file  | `2949a5ff479e`  |
| 2513   | No file  | `2949a5ff479e`  |
| 2510   | No file  | `2949a5ff479e`  |
| 2507   | No file  | `2949a5ff479e`  |
| 2503   | No file  | `2949a5ff479e`  |
| 2498   | No file  | `2949a5ff479e`  |
| 2492   | No file  | `2949a5ff479e`  |
| 2487   | No file  | `2949a5ff479e`  |
| 2480   | No file  | `2949a5ff479e`  |
| 2474   | No file  | `2949a5ff479e`  |
| 2468   | No file  | `2949a5ff479e`  |
| 2460   | No file  | `2949a5ff479e`  |
| 2453   | No file  | `2949a5ff479e`  |
| 2444   | No file  | `2949a5ff479e`  |
| 2438   | No file  | `2949a5ff479e`  |
| 2434   | No file  | `2949a5ff479e`  |
| 2429   | No file  | `2949a5ff479e`  |
| 2421   | No file  | `2949a5ff479e`  |
| 2414   | No file  | `2949a5ff479e`  |
| 2407   | No file  | `2949a5ff479e`  |
| 2401   | No file  | `2949a5ff479e`  |
| 2397   | No file  | `2949a5ff479e`  |
| 2393   | No file  | `2949a5ff479e`  |
| 2384   | No file  | `2949a5ff479e`  |
| 2378   | No file  | `2949a5ff479e`  |
| 2372   | No file  | `2949a5ff479e`  |
| 2358   | No file  | `2949a5ff479e`  |
| 2352   | No file  | `2949a5ff479e`  |
| 2347   | No file  | `2949a5ff479e`  |
| 2343   | No file  | `2949a5ff479e`  |
| 2335   | No file  | `2949a5ff479e`  |
| 2327   | No file  | `2949a5ff479e`  |
| 2324   | No file  | `2949a5ff479e`  |
| 2319   | No file  | `2949a5ff479e`  |
| 2313   | No file  | `2949a5ff479e`  |
| 2308   | No file  | `2949a5ff479e`  |
| 2302   | No file  | `2949a5ff479e`  |
| 2295   | No file  | `2949a5ff479e`  |
| 2290   | No file  | `2949a5ff479e`  |
| 2284   | No file  | `2949a5ff479e`  |
| 2276   | No file  | `2949a5ff479e`  |
| 2269   | No file  | `2949a5ff479e`  |
| 2259   | No file  | `2949a5ff479e`  |
| 2250   | No file  | `2949a5ff479e`  |
| 2243   | No file  | `2949a5ff479e`  |
| 2235   | No file  | `2949a5ff479e`  |
| 2229   | No file  | `2949a5ff479e`  |
| 2224   | No file  | `2949a5ff479e`  |
| 2218   | No file  | `2949a5ff479e`  |
| 2215   | No file  | `2949a5ff479e`  |
| 2207   | No file  | `2949a5ff479e`  |
| 2203   | No file  | `2949a5ff479e`  |
| 2196   | No file  | `2949a5ff479e`  |
| 2192   | No file  | `2949a5ff479e`  |
| 2189   | No file  | `2949a5ff479e`  |
| 2183   | No file  | `2949a5ff479e`  |
| 2179   | No file  | `2949a5ff479e`  |
| 2171   | No file  | `2949a5ff479e`  |
| 2163   | No file  | `2949a5ff479e`  |
| 2156   | No file  | `2949a5ff479e`  |
| 2151   | No file  | `2949a5ff479e`  |
| 2147   | No file  | `2949a5ff479e`  |
| 2142   | No file  | `2949a5ff479e`  |
| 2138   | No file  | `2949a5ff479e`  |
| 2134   | No file  | `2949a5ff479e`  |
| 2130   | No file  | `2949a5ff479e`  |
| 2122   | No file  | `2949a5ff479e`  |
| 2107   | No file  | `2949a5ff479e`  |
| 2098   | No file  | `2949a5ff479e`  |
| 2089   | No file  | `2949a5ff479e`  |
| 2081   | No file  | `2949a5ff479e`  |
| 2073   | No file  | `2949a5ff479e`  |
| 2067   | No file  | `2949a5ff479e`  |
| 2063   | No file  | `2949a5ff479e`  |
| 2059   | No file  | `2949a5ff479e`  |
| 2052   | No file  | `2949a5ff479e`  |
| 2044   | No file  | `2949a5ff479e`  |
| 2039   | No file  | `2949a5ff479e`  |
| 2032   | No file  | `2949a5ff479e`  |
| 2025   | No file  | `2949a5ff479e`  |
| 2011   | No file  | `2949a5ff479e`  |
| 2005   | No file  | `2949a5ff479e`  |
| 2000   | No file  | `2949a5ff479e`  |
| 1996   | No file  | `2949a5ff479e`  |
| 1991   | No file  | `2949a5ff479e`  |
| 1985   | No file  | `2949a5ff479e`  |
| 1980   | No file  | `2949a5ff479e`  |
| 1969   | No file  | `2949a5ff479e`  |
| 1964   | No file  | `2949a5ff479e`  |
| 1958   | No file  | `2949a5ff479e`  |
| 1950   | No file  | `2949a5ff479e`  |
| 1945   | No file  | `2949a5ff479e`  |
| 1937   | No file  | `2949a5ff479e`  |
| 1933   | No file  | `2949a5ff479e`  |
| 1927   | No file  | `2949a5ff479e`  |
| 1921   | No file  | `2949a5ff479e`  |
| 1914   | No file  | `2949a5ff479e`  |
| 1908   | No file  | `2949a5ff479e`  |
| 1897   | No file  | `2949a5ff479e`  |
| 1892   | No file  | `2949a5ff479e`  |
| 1886   | No file  | `2949a5ff479e`  |
| 1881   | No file  | `2949a5ff479e`  |
| 1871   | No file  | `2949a5ff479e`  |
| 1866   | No file  | `2949a5ff479e`  |
| 1862   | No file  | `2949a5ff479e`  |
| 1854   | No file  | `2949a5ff479e`  |
| 1846   | No file  | `2949a5ff479e`  |
| 1838   | No file  | `2949a5ff479e`  |
| 1832   | No file  | `2949a5ff479e`  |
| 1826   | No file  | `2949a5ff479e`  |
| 1822   | No file  | `2949a5ff479e`  |
| 1818   | No file  | `2949a5ff479e`  |
| 1804   | No file  | `2949a5ff479e`  |
| 1794   | No file  | `2949a5ff479e`  |
| 1790   | No file  | `2949a5ff479e`  |
| 1784   | No file  | `2949a5ff479e`  |
| 1774   | No file  | `2949a5ff479e`  |
| 1771   | No file  | `2949a5ff479e`  |
| 1762   | No file  | `2949a5ff479e`  |
| 1759   | No file  | `2949a5ff479e`  |
| 1754   | No file  | `2949a5ff479e`  |
| 1749   | No file  | `2949a5ff479e`  |
| 1743   | No file  | `2949a5ff479e`  |
| 1737   | No file  | `2949a5ff479e`  |
| 1731   | No file  | `2949a5ff479e`  |
| 1725   | No file  | `2949a5ff479e`  |
| 1717   | No file  | `2949a5ff479e`  |
| 1710   | No file  | `2949a5ff479e`  |
| 1704   | No file  | `2949a5ff479e`  |
| 1698   | No file  | `2949a5ff479e`  |
| 1690   | No file  | `2949a5ff479e`  |
| 1685   | No file  | `2949a5ff479e`  |
| 1680   | No file  | `2949a5ff479e`  |
| 1674   | No file  | `2949a5ff479e`  |
| 1668   | No file  | `2949a5ff479e`  |
| 1659   | No file  | `2949a5ff479e`  |
| 1649   | No file  | `2949a5ff479e`  |
| 1642   | No file  | `2949a5ff479e`  |
| 1636   | No file  | `2949a5ff479e`  |
| 1628   | No file  | `2949a5ff479e`  |
| 1622   | No file  | `2949a5ff479e`  |
| 1614   | No file  | `2949a5ff479e`  |
| 1608   | No file  | `2949a5ff479e`  |
| 1602   | No file  | `2949a5ff479e`  |
| 1598   | No file  | `2949a5ff479e`  |
| 1594   | No file  | `2949a5ff479e`  |
| 1590   | No file  | `2949a5ff479e`  |
| 1587   | No file  | `2949a5ff479e`  |
| 1584   | No file  | `2949a5ff479e`  |
| 1579   | No file  | `2949a5ff479e`  |
| 1572   | No file  | `2949a5ff479e`  |
| 1565   | No file  | `2949a5ff479e`  |
| 1559   | No file  | `2949a5ff479e`  |
| 1554   | No file  | `2949a5ff479e`  |
| 1547   | No file  | `2949a5ff479e`  |
| 1537   | No file  | `2949a5ff479e`  |
| 1529   | No file  | `2949a5ff479e`  |
| 1524   | No file  | `2949a5ff479e`  |
| 1519   | No file  | `2949a5ff479e`  |
| 1509   | No file  | `2949a5ff479e`  |
| 1506   | No file  | `2949a5ff479e`  |
| 1504   | No file  | `2949a5ff479e`  |
| 1500   | No file  | `2949a5ff479e`  |
| 1493   | No file  | `2949a5ff479e`  |
| 1489   | No file  | `2949a5ff479e`  |
| 1485   | No file  | `2949a5ff479e`  |
| 1481   | No file  | `2949a5ff479e`  |
| 1474   | No file  | `2949a5ff479e`  |
| 1466   | No file  | `2949a5ff479e`  |
| 1462   | No file  | `2949a5ff479e`  |
| 1459   | No file  | `2949a5ff479e`  |
| 1453   | No file  | `2949a5ff479e`  |
| 1450   | No file  | `2949a5ff479e`  |
| 1445   | No file  | `2949a5ff479e`  |
| 1439   | No file  | `2949a5ff479e`  |
| 1433   | No file  | `2949a5ff479e`  |
| 1430   | No file  | `2949a5ff479e`  |
| 1426   | No file  | `2949a5ff479e`  |
| 1421   | No file  | `2949a5ff479e`  |
| 1417   | No file  | `2949a5ff479e`  |
| 1416   | No file  | `2949a5ff479e`  |
| 1409   | No file  | `2949a5ff479e`  |
| 1405   | No file  | `2949a5ff479e`  |
| 1401   | No file  | `2949a5ff479e`  |
| 1396   | No file  | `2949a5ff479e`  |
| 1391   | No file  | `2949a5ff479e`  |
| 1390   | No file  | `2949a5ff479e`  |
| 1386   | No file  | `2949a5ff479e`  |
| 1381   | No file  | `2949a5ff479e`  |
| 1379   | No file  | `2949a5ff479e`  |
| 1372   | No file  | `2949a5ff479e`  |
| 1366   | No file  | `2949a5ff479e`  |
| 1364   | No file  | `2949a5ff479e`  |
| 1363   | No file  | `2949a5ff479e`  |
| 1360   | No file  | `2949a5ff479e`  |
| 1358   | No file  | `2949a5ff479e`  |
| 1355   | No file  | `2949a5ff479e`  |
| 1351   | No file  | `2949a5ff479e`  |
| 1348   | No file  | `2949a5ff479e`  |
| 1346   | No file  | `2949a5ff479e`  |
| 1341   | No file  | `2949a5ff479e`  |
| 1340   | No file  | `2949a5ff479e`  |
| 1338   | No file  | `2949a5ff479e`  |
| 1335   | No file  | `2949a5ff479e`  |
| 1333   | No file  | `2949a5ff479e`  |
| 1329   | No file  | `2949a5ff479e`  |
| 1327   | No file  | `2949a5ff479e`  |
| 1324   | No file  | `2949a5ff479e`  |
| 1321   | No file  | `2949a5ff479e`  |
| 1319   | No file  | `2949a5ff479e`  |
| 1318   | No file  | `2949a5ff479e`  |
| 1316   | No file  | `2949a5ff479e`  |
| 1313   | No file  | `2949a5ff479e`  |
| 1311   | No file  | `2949a5ff479e`  |
| 1309   | No file  | `2949a5ff479e`  |
| 1304   | No file  | `2949a5ff479e`  |
| 1292   | No file  | `2949a5ff479e`  |
| 1286   | No file  | `2949a5ff479e`  |
| 1280   | No file  | `2949a5ff479e`  |
| 1276   | No file  | `2949a5ff479e`  |
| 1267   | No file  | `2949a5ff479e`  |
| 1261   | No file  | `2949a5ff479e`  |
| 1256   | No file  | `2949a5ff479e`  |
| 1250   | No file  | `2949a5ff479e`  |
| 1246   | No file  | `2949a5ff479e`  |
| 1239   | No file  | `2949a5ff479e`  |
| 1230   | No file  | `2949a5ff479e`  |
| 1226   | No file  | `2949a5ff479e`  |
| 1220   | No file  | `2949a5ff479e`  |
| 1217   | No file  | `2949a5ff479e`  |
| 1211   | No file  | `2949a5ff479e`  |
| 1210   | No file  | `2949a5ff479e`  |
| 1208   | No file  | `2949a5ff479e`  |
| 1203   | No file  | `2949a5ff479e`  |
| 1197   | No file  | `2949a5ff479e`  |
| 1194   | No file  | `2949a5ff479e`  |
| 1192   | No file  | `2949a5ff479e`  |
| 1187   | No file  | `2949a5ff479e`  |
| 1183   | No file  | `2949a5ff479e`  |
| 1177   | No file  | `2949a5ff479e`  |
| 1173   | No file  | `2949a5ff479e`  |
| 1167   | No file  | `2949a5ff479e`  |
| 1164   | No file  | `2949a5ff479e`  |
| 1156   | No file  | `2949a5ff479e`  |
| 1149   | No file  | `2949a5ff479e`  |
| 1144   | No file  | `2949a5ff479e`  |
| 1137   | No file  | `2949a5ff479e`  |
| 1132   | No file  | `2949a5ff479e`  |
| 1127   | No file  | `2949a5ff479e`  |
| 1122   | No file  | `2949a5ff479e`  |
| 1118   | No file  | `2949a5ff479e`  |
| 1114   | No file  | `2949a5ff479e`  |
| 1109   | No file  | `2949a5ff479e`  |
| 1102   | No file  | `2949a5ff479e`  |
| 1096   | No file  | `2949a5ff479e`  |
| 1088   | No file  | `2949a5ff479e`  |
| 1081   | No file  | `2949a5ff479e`  |
| 1076   | No file  | `2949a5ff479e`  |
| 1069   | No file  | `2949a5ff479e`  |
| 1064   | No file  | `2949a5ff479e`  |
| 1058   | No file  | `2949a5ff479e`  |
| 1051   | No file  | `2949a5ff479e`  |
| 1044   | No file  | `2949a5ff479e`  |
| 1036   | No file  | `2949a5ff479e`  |
| 1026   | No file  | `2949a5ff479e`  |
| 1016   | No file  | `2949a5ff479e`  |
| 1009   | No file  | `2949a5ff479e`  |
| 1005   | No file  | `2949a5ff479e`  |
| 1000   | No file  | `2949a5ff479e`  |
| 998    | No file  | `2949a5ff479e`  |
| 990    | No file  | `2949a5ff479e`  |
| 979    | No file  | `2949a5ff479e`  |
| 972    | No file  | `2949a5ff479e`  |
| 963    | No file  | `2949a5ff479e`  |
| 955    | No file  | `2949a5ff479e`  |
| 946    | No file  | `2949a5ff479e`  |
| 938    | No file  | `2949a5ff479e`  |
| 927    | No file  | `2949a5ff479e`  |
| 911    | No file  | `2949a5ff479e`  |
| 904    | No file  | `2949a5ff479e`  |
| 899    | No file  | `2949a5ff479e`  |
| 894    | No file  | `2949a5ff479e`  |
| 885    | No file  | `2949a5ff479e`  |
| 879    | No file  | `2949a5ff479e`  |
| 872    | No file  | `2949a5ff479e`  |
| 864    | No file  | `2949a5ff479e`  |
| 855    | No file  | `2949a5ff479e`  |
| 853    | No file  | `2949a5ff479e`  |
| 845    | No file  | `2949a5ff479e`  |
| 837    | No file  | `2949a5ff479e`  |
| 829    | No file  | `2949a5ff479e`  |
| 822    | No file  | `2949a5ff479e`  |
| 814    | No file  | `2949a5ff479e`  |
| 805    | No file  | `2949a5ff479e`  |
| 794    | No file  | `2949a5ff479e`  |
| 787    | No file  | `2949a5ff479e`  |
| 780    | No file  | `2949a5ff479e`  |
| 771    | No file  | `2949a5ff479e`  |
| 760    | No file  | `2949a5ff479e`  |
| 748    | No file  | `2949a5ff479e`  |
| 741    | No file  | `2949a5ff479e`  |
| 736    | No file  | `2949a5ff479e`  |
| 731    | No file  | `2949a5ff479e`  |
| 723    | No file  | `2949a5ff479e`  |
| 711    | No file  | `2949a5ff479e`  |
| 707    | No file  | `2949a5ff479e`  |
| 697    | No file  | `2949a5ff479e`  |
| 689    | No file  | `2949a5ff479e`  |
| 683    | No file  | `2949a5ff479e`  |
| 678    | No file  | `2949a5ff479e`  |
| 670    | No file  | `2949a5ff479e`  |
| 661    | No file  | `2949a5ff479e`  |
| 656    | No file  | `2949a5ff479e`  |
| 652    | No file  | `2949a5ff479e`  |
| 643    | No file  | `2949a5ff479e`  |
| 637    | No file  | `2949a5ff479e`  |
| 630    | No file  | `2949a5ff479e`  |
| 627    | No file  | `2949a5ff479e`  |
| 621    | No file  | `2949a5ff479e`  |
| 617    | No file  | `2949a5ff479e`  |
| 615    | No file  | `2949a5ff479e`  |
| 606    | No file  | `2949a5ff479e`  |
| 599    | No file  | `2949a5ff479e`  |
| 592    | No file  | `2949a5ff479e`  |
| 586    | No file  | `2949a5ff479e`  |
| 577    | No file  | `2949a5ff479e`  |
| 569    | No file  | `2949a5ff479e`  |
| 561    | No file  | `2949a5ff479e`  |
| 554    | No file  | `2949a5ff479e`  |
| 542    | No file  | `2949a5ff479e`  |
| 532    | No file  | `2949a5ff479e`  |
| 531    | No file  | `2949a5ff479e`  |
| 526    | No file  | `2949a5ff479e`  |
| 521    | No file  | `2949a5ff479e`  |
| 517    | No file  | `2949a5ff479e`  |
| 510    | No file  | `2949a5ff479e`  |
| 508    | No file  | `2949a5ff479e`  |
| 504    | No file  | `2949a5ff479e`  |
| 497    | No file  | `2949a5ff479e`  |
| 491    | No file  | `2949a5ff479e`  |
| 485    | No file  | `2949a5ff479e`  |
| 478    | No file  | `2949a5ff479e`  |
| 472    | No file  | `2949a5ff479e`  |
| 466    | No file  | `2949a5ff479e`  |
| 457    | No file  | `2949a5ff479e`  |
| 452    | No file  | `2949a5ff479e`  |
| 449    | No file  | `2949a5ff479e`  |
| 435    | No file  | `2949a5ff479e`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role |
| --------------------- | -------- | ----- |
| `languagedata_en.loc` | Optional | Category, work and place names, LOC type 139, and node and knowledge names |
| `mentalcard.dbss`     | Optional | Knowledge name of `knowledge_id` |
| `exploration.bss`     | Optional | Node of `storage_node_key` |

All multi-byte values are little-endian.

## Layout 1

### File Layout

No `PABR` magic and no string table. The values in the Notes of the unknown
fields are those of client 3561.

| Offset               | Type                            | Field                  | Notes |
| -------------------- | ------------------------------- | ---------------------- | ----- |
| `+0x00`              | u32                             | unknown_00             | `15000000` |
| `+0x04`              | u32                             | unknown_04             | `30000000` |
| `+0x08`              | u16                             | unknown_08             | `25` |
| `+0x0A`              | f32                             | unknown_0a             | `0.1` |
| `+0x0E`              | u32                             | unknown_0e             | `1` |
| `+0x12`              | u32                             | unknown_12             | `1000` |
| `+0x16`              | u8                              | unknown_16             | `1` |
| `+0x17`              | u8                              | unknown_17             | `1` |
| `+0x18`              | u32                             | unknown_pair_count     | `4` |
| `+0x1C`              | Option Pair[unknown_pair_count] | unknown_pairs          | See Option Pair |
| `unknown_pairs+0x00` | u32[7]                          | unknown_pairs_00       | `1000` seven times |
| `unknown_pairs+0x1C` | u16[12]                         | unknown_pairs_1c       | `100` and `30`, six times |
| `unknown_pairs+0x34` | u32                             | unknown_pairs_34       | `1000` |
| `unknown_pairs+0x38` | u32                             | work_type_count        | Number of works, `13` |
| `unknown_pairs+0x3C` | Work Type[work_type_count]      | work_types             | See Work Type |
| `work_types+0x00`    | Place List[work_type_count]     | place_lists            | One per work, in the order of `work_types` |
| `place_lists+0x00`   | u32                             | unknown_place_lists_00 | `0`, reads like one more place list with no places |
| `place_lists+0x04`   | u32                             | category_count         | Number of categories, `3` |
| `place_lists+0x08`   | Category[category_count]        | categories             | See Category. The last one ends at the end of the file |

### Option Pair (2 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u8   | unknown_00 | `0` to `3` |
| `+0x01` | u8   | unknown_01 | `1` on every pair |

### Work Type (variable: 17 bytes + name)

| Offset                   | Type  | Field                        | Notes |
| ------------------------ | ----- | ---------------------------- | ----- |
| `+0x00`                  | u8    | work_type                    | Work ID, `0` to `12` (see Works) |
| `+0x01`                  | str16 | work_type_name_kr            | Korean work name |
| `work_type_name_kr+0x00` | u32   | unknown_work_type_name_kr_00 | `390` for fishing, `90` for the gathering works, `900` for the processing works. See Open Questions |
| `work_type_name_kr+0x04` | u32   | unknown_work_type_name_kr_04 | `0` on every work |

### Place List (variable: 4 bytes + places)

| Offset  | Type               | Field       | Notes |
| ------- | ------------------ | ----------- | ----- |
| `+0x00` | u32                | place_count | `1` to `18` |
| `+0x04` | Place[place_count] | places      | See Place |

### Place (variable: 33 bytes + name and positions)

| Offset               | Type                     | Field                    | Notes |
| -------------------- | ------------------------ | ------------------------ | ----- |
| `+0x00`              | u8                       | work_type                | The work the list belongs to |
| `+0x01`              | u16                      | place_index              | Counts up from `0` in each list |
| `+0x03`              | u8                       | unknown_03               | `0` on fishing, `1` on gathering and `2` on processing places, the same as the category |
| `+0x04`              | u32                      | storage_node_key         | Node of the town whose storage a processing work uses, `0` on the other works |
| `+0x08`              | str16                    | place_name_kr            | Korean place name |
| `place_name_kr+0x00` | u32                      | knowledge_id             | Knowledge the player needs to pick the place |
| `place_name_kr+0x04` | u8                       | unknown_place_name_kr_04 | `0` on processing places, `1` on the others |
| `place_name_kr+0x05` | u32                      | position_count           | `1` to `5` |
| `place_name_kr+0x09` | Position[position_count] | positions                | See Position |
| `positions+0x00`     | u32                      | unknown_positions_00     | `0` on every place |
| `positions+0x04`     | u32                      | unknown_positions_04     | `0` on every place |

### Position (16 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | f32  | x          | World X |
| `+0x04` | f32  | y          | World height |
| `+0x08` | f32  | z          | World Z |
| `+0x0C` | u32  | unknown_0c | `0` on every position |

### Category (variable: 13 bytes + name and works)

| Offset                  | Type                | Field            | Notes |
| ----------------------- | ------------------- | ---------------- | ----- |
| `+0x00`                 | u8                  | category         | Category ID, `0` to `2` |
| `+0x01`                 | str16               | category_name_kr | Korean category name |
| `category_name_kr+0x00` | u32                 | work_type_count  | Number of works in the category |
| `category_name_kr+0x04` | u8[work_type_count] | work_types       | `work_type` of each work |

## Works

| Work ID | Category   | Korean name | Places (client 3561) |
| ------- | ---------- | ----------- | ----- |
| 0       | Fishing    | 낚시          | 4 |
| 1       | Gathering  | 벌목          | 16 |
| 2       | Gathering  | 수액          | 18 |
| 3       | Gathering  | 호미          | 1 |
| 4       | Gathering  | 도축          | 2 |
| 5       | Gathering  | 무두질         | 2 |
| 6       | Gathering  | 채광          | 6 |
| 7       | Processing | 흔들어섞기       | 14 |
| 8       | Processing | 빻기          | 14 |
| 9       | Processing | 장작패기        | 14 |
| 10      | Processing | 말리기         | 14 |
| 11      | Processing | 솎아내기        | 14 |
| 12      | Processing | 가열하기        | 14 |

## Field Names

[`panel_window_familyworkregist_all_1.luac`](../lua/panel_window_familyworkregist_all_1_luac.md) fills its three lists from the
categories, the works of a category and the places of a work. It greys out a
place while `ToClient_GetFamilyWorkWhereGroupMentalCardExist(workType, place)`
returns false, with the error `eErrNoFamilyWorkNeedMentalCard`, which is
`knowledge_id`. [`panel_window_familyworkmanufacture_all_2.luac`](../lua/panel_window_familyworkmanufacture_all_2_luac.md) takes the
storage of a processing work from
`ToClient_GetManufacturFamilyWorkWaypointKey(workType, place)`, which is
`storage_node_key`: `1` is Velia, `301` Heidel and `601` Calpheon.

## Notes

- LOC type 139 holds the names, with `str_id3` `12`: a place is
  `str_id1 = work_type`, `str_id2 = place_index`, a work
  `str_id1 = work_type`, `str_id2 = 255`, and a category `str_id1 = 255`,
  `str_id2 = category`.

## Open Questions

### The Options Before the Works

The fields up to `work_type_count` hold one value each and no script of client
3561 shows which call returns which. `unknown_pairs_1c` is six pairs, as many
as there are processing works.

### `unknown_work_type_name_kr_00`

The value is the same for all works of a category (`390`, `90`, `900`), so it
may be the seconds one round takes.
