# `autoseasonclosechangeitemstaticstatus.bss` Format

## Purpose

The Season server gear conversions: per row a conversion item ([Season]
Tuvala Helmet Conversion Stone), the Season item it applies to and the
normal item it turns into. After the rows come three lists of the season's
graduation settings: the season challenges with their reward items, the
character types, and the graduation quests with their items.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                        | Bytes | Records                                      | Row bytes |
| ------ | -------------- | ------------------------------------------- | ----- | -------------------------------------------- | --------- |
| 1      | 1590 and later | `autoseasonclosechangeitemstaticstatus.bss` | 1,496 | 89 Row, 2 Season Challenge, 2 Character Type | 16        |

| Layout | File                                        | Known           | Unknown     |
| ------ | ------------------------------------------- | --------------- | ----------- |
| 1      | `autoseasonclosechangeitemstaticstatus.bss` | 1,484 B (99.2%) | 12 B (0.8%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `eb118e9415f3`  |
| 3561   | Layout 1 | `eb118e9415f3`  |
| 3537   | Layout 1 | `eb118e9415f3`  |
| 3483   | Layout 1 | `eb118e9415f3`  |
| 3482   | Layout 1 | `eb118e9415f3`  |
| 3474   | Layout 1 | `eb118e9415f3`  |
| 3473   | Layout 1 | `eb118e9415f3`  |
| 3464   | Layout 1 | `eb118e9415f3`  |
| 3458   | Layout 1 | `eb118e9415f3`  |
| 3454   | Layout 1 | `eb118e9415f3`  |
| 3444   | Layout 1 | `eb118e9415f3`  |
| 3435   | Layout 1 | `eb118e9415f3`  |
| 3426   | Layout 1 | `eb118e9415f3`  |
| 3418   | Layout 1 | `eb118e9415f3`  |
| 3412   | Layout 1 | `eb118e9415f3`  |
| 3402   | Layout 1 | `eb118e9415f3`  |
| 3396   | Layout 1 | `eb118e9415f3`  |
| 3387   | Layout 1 | `eb118e9415f3`  |
| 3381   | Layout 1 | `eb118e9415f3`  |
| 3373   | Layout 1 | `eb118e9415f3`  |
| 3364   | Layout 1 | `eb118e9415f3`  |
| 3356   | Layout 1 | `eb118e9415f3`  |
| 3349   | Layout 1 | `eb118e9415f3`  |
| 3342   | Layout 1 | `eb118e9415f3`  |
| 3335   | Layout 1 | `eb118e9415f3`  |
| 3326   | Layout 1 | `eb118e9415f3`  |
| 3321   | Layout 1 | `eb118e9415f3`  |
| 3314   | Layout 1 | `eb118e9415f3`  |
| 3303   | Layout 1 | `eb118e9415f3`  |
| 3302   | Layout 1 | `eb118e9415f3`  |
| 3293   | Layout 1 | `eb118e9415f3`  |
| 3283   | Layout 1 | `eb118e9415f3`  |
| 3275   | Layout 1 | `eb118e9415f3`  |
| 3267   | Layout 1 | `eb118e9415f3`  |
| 3258   | Layout 1 | `eb118e9415f3`  |
| 3251   | Layout 1 | `eb118e9415f3`  |
| 3242   | Layout 1 | `eb118e9415f3`  |
| 3235   | Layout 1 | `eb118e9415f3`  |
| 3229   | Layout 1 | `eb118e9415f3`  |
| 3212   | Layout 1 | `eb118e9415f3`  |
| 3203   | Layout 1 | `eb118e9415f3`  |
| 3193   | Layout 1 | `eb118e9415f3`  |
| 3186   | Layout 1 | `eb118e9415f3`  |
| 3177   | Layout 1 | `eb118e9415f3`  |
| 3169   | Layout 1 | `eb118e9415f3`  |
| 3158   | Layout 1 | `eb118e9415f3`  |
| 3151   | Layout 1 | `eb118e9415f3`  |
| 3144   | Layout 1 | `eb118e9415f3`  |
| 3133   | Layout 1 | `eb118e9415f3`  |
| 3125   | Layout 1 | `eb118e9415f3`  |
| 3118   | Layout 1 | `eb118e9415f3`  |
| 3111   | Layout 1 | `eb118e9415f3`  |
| 3103   | Layout 1 | `eb118e9415f3`  |
| 3095   | Layout 1 | `eb118e9415f3`  |
| 3086   | Layout 1 | `eb118e9415f3`  |
| 3072   | Layout 1 | `eb118e9415f3`  |
| 3062   | Layout 1 | `eb118e9415f3`  |
| 3052   | Layout 1 | `eb118e9415f3`  |
| 3045   | Layout 1 | `eb118e9415f3`  |
| 3037   | Layout 1 | `eb118e9415f3`  |
| 3030   | Layout 1 | `eb118e9415f3`  |
| 3021   | Layout 1 | `eb118e9415f3`  |
| 3012   | Layout 1 | `eb118e9415f3`  |
| 3002   | Layout 1 | `eb118e9415f3`  |
| 2995   | Layout 1 | `eb118e9415f3`  |
| 2987   | Layout 1 | `eb118e9415f3`  |
| 2978   | Layout 1 | `eb118e9415f3`  |
| 2970   | Layout 1 | `eb118e9415f3`  |
| 2959   | Layout 1 | `eb118e9415f3`  |
| 2951   | Layout 1 | `eb118e9415f3`  |
| 2942   | Layout 1 | `eb118e9415f3`  |
| 2935   | Layout 1 | `eb118e9415f3`  |
| 2932   | Layout 1 | `eb118e9415f3`  |
| 2923   | Layout 1 | `eb118e9415f3`  |
| 2919   | Layout 1 | `eb118e9415f3`  |
| 2907   | Layout 1 | `eb118e9415f3`  |
| 2900   | Layout 1 | `eb118e9415f3`  |
| 2891   | Layout 1 | `eb118e9415f3`  |
| 2882   | Layout 1 | `eb118e9415f3`  |
| 2872   | Layout 1 | `eb118e9415f3`  |
| 2863   | Layout 1 | `eb118e9415f3`  |
| 2855   | Layout 1 | `eb118e9415f3`  |
| 2849   | Layout 1 | `eb118e9415f3`  |
| 2844   | Layout 1 | `eb118e9415f3`  |
| 2834   | Layout 1 | `eb118e9415f3`  |
| 2825   | Layout 1 | `eb118e9415f3`  |
| 2819   | Layout 1 | `eb118e9415f3`  |
| 2811   | Layout 1 | `eb118e9415f3`  |
| 2803   | Layout 1 | `eb118e9415f3`  |
| 2794   | Layout 1 | `eb118e9415f3`  |
| 2783   | Layout 1 | `eb118e9415f3`  |
| 2774   | Layout 1 | `eb118e9415f3`  |
| 2765   | Layout 1 | `eb118e9415f3`  |
| 2756   | Layout 1 | `eb118e9415f3`  |
| 2750   | Layout 1 | `eb118e9415f3`  |
| 2743   | Layout 1 | `eb118e9415f3`  |
| 2736   | Layout 1 | `eb118e9415f3`  |
| 2726   | Layout 1 | `eb118e9415f3`  |
| 2717   | Layout 1 | `eb118e9415f3`  |
| 2709   | Layout 1 | `eb118e9415f3`  |
| 2703   | Layout 1 | `eb118e9415f3`  |
| 2695   | Layout 1 | `eb118e9415f3`  |
| 2684   | Layout 1 | `eb118e9415f3`  |
| 2672   | Layout 1 | `eb118e9415f3`  |
| 2665   | Layout 1 | `eb118e9415f3`  |
| 2657   | Layout 1 | `eb118e9415f3`  |
| 2649   | Layout 1 | `eb118e9415f3`  |
| 2644   | Layout 1 | `eb118e9415f3`  |
| 2637   | Layout 1 | `eb118e9415f3`  |
| 2629   | Layout 1 | `eb118e9415f3`  |
| 2619   | Layout 1 | `eb118e9415f3`  |
| 2612   | Layout 1 | `eb118e9415f3`  |
| 2606   | Layout 1 | `eb118e9415f3`  |
| 2602   | Layout 1 | `eb118e9415f3`  |
| 2601   | Layout 1 | `eb118e9415f3`  |
| 2592   | Layout 1 | `eb118e9415f3`  |
| 2583   | Layout 1 | `eb118e9415f3`  |
| 2575   | Layout 1 | `eb118e9415f3`  |
| 2567   | Layout 1 | `eb118e9415f3`  |
| 2560   | Layout 1 | `eb118e9415f3`  |
| 2553   | Layout 1 | `eb118e9415f3`  |
| 2545   | Layout 1 | `eb118e9415f3`  |
| 2538   | Layout 1 | `eb118e9415f3`  |
| 2529   | Layout 1 | `eb118e9415f3`  |
| 2519   | Layout 1 | `eb118e9415f3`  |
| 2513   | Layout 1 | `eb118e9415f3`  |
| 2510   | Layout 1 | `eb118e9415f3`  |
| 2507   | Layout 1 | `eb118e9415f3`  |
| 2503   | Layout 1 | `eb118e9415f3`  |
| 2498   | Layout 1 | `eb118e9415f3`  |
| 2492   | Layout 1 | `eb118e9415f3`  |
| 2487   | Layout 1 | `eb118e9415f3`  |
| 2480   | Layout 1 | `eb118e9415f3`  |
| 2474   | Layout 1 | `eb118e9415f3`  |
| 2468   | Layout 1 | `eb118e9415f3`  |
| 2460   | Layout 1 | `eb118e9415f3`  |
| 2453   | Layout 1 | `eb118e9415f3`  |
| 2444   | Layout 1 | `eb118e9415f3`  |
| 2438   | Layout 1 | `eb118e9415f3`  |
| 2434   | Layout 1 | `eb118e9415f3`  |
| 2429   | Layout 1 | `eb118e9415f3`  |
| 2421   | Layout 1 | `eb118e9415f3`  |
| 2414   | Layout 1 | `eb118e9415f3`  |
| 2407   | Layout 1 | `eb118e9415f3`  |
| 2401   | Layout 1 | `eb118e9415f3`  |
| 2397   | Layout 1 | `eb118e9415f3`  |
| 2393   | Layout 1 | `eb118e9415f3`  |
| 2384   | Layout 1 | `eb118e9415f3`  |
| 2378   | Layout 1 | `eb118e9415f3`  |
| 2372   | Layout 1 | `eb118e9415f3`  |
| 2358   | Layout 1 | `eb118e9415f3`  |
| 2352   | Layout 1 | `eb118e9415f3`  |
| 2347   | Layout 1 | `eb118e9415f3`  |
| 2343   | Layout 1 | `eb118e9415f3`  |
| 2335   | Layout 1 | `eb118e9415f3`  |
| 2327   | Layout 1 | `eb118e9415f3`  |
| 2324   | Layout 1 | `eb118e9415f3`  |
| 2319   | Layout 1 | `eb118e9415f3`  |
| 2313   | Layout 1 | `eb118e9415f3`  |
| 2308   | Layout 1 | `eb118e9415f3`  |
| 2302   | Layout 1 | `eb118e9415f3`  |
| 2295   | Layout 1 | `eb118e9415f3`  |
| 2290   | Layout 1 | `eb118e9415f3`  |
| 2284   | Layout 1 | `eb118e9415f3`  |
| 2276   | Layout 1 | `eb118e9415f3`  |
| 2269   | Layout 1 | `eb118e9415f3`  |
| 2259   | Layout 1 | `eb118e9415f3`  |
| 2250   | Layout 1 | `eb118e9415f3`  |
| 2243   | Layout 1 | `eb118e9415f3`  |
| 2235   | Layout 1 | `eb118e9415f3`  |
| 2229   | Layout 1 | `eb118e9415f3`  |
| 2224   | Layout 1 | `eb118e9415f3`  |
| 2218   | Layout 1 | `eb118e9415f3`  |
| 2215   | Layout 1 | `eb118e9415f3`  |
| 2207   | Layout 1 | `eb118e9415f3`  |
| 2203   | Layout 1 | `eb118e9415f3`  |
| 2196   | Layout 1 | `eb118e9415f3`  |
| 2192   | Layout 1 | `eb118e9415f3`  |
| 2189   | Layout 1 | `eb118e9415f3`  |
| 2183   | Layout 1 | `eb118e9415f3`  |
| 2179   | Layout 1 | `eb118e9415f3`  |
| 2171   | Layout 1 | `eb118e9415f3`  |
| 2163   | Layout 1 | `eb118e9415f3`  |
| 2156   | Layout 1 | `eb118e9415f3`  |
| 2151   | Layout 1 | `eb118e9415f3`  |
| 2147   | Layout 1 | `eb118e9415f3`  |
| 2142   | Layout 1 | `eb118e9415f3`  |
| 2138   | Layout 1 | `eb118e9415f3`  |
| 2134   | Layout 1 | `eb118e9415f3`  |
| 2130   | Layout 1 | `eb118e9415f3`  |
| 2122   | Layout 1 | `eb118e9415f3`  |
| 2107   | Layout 1 | `eb118e9415f3`  |
| 2098   | Layout 1 | `eb118e9415f3`  |
| 2089   | Layout 1 | `eb118e9415f3`  |
| 2081   | Layout 1 | `eb118e9415f3`  |
| 2073   | Layout 1 | `eb118e9415f3`  |
| 2067   | Layout 1 | `eb118e9415f3`  |
| 2063   | Layout 1 | `eb118e9415f3`  |
| 2059   | Layout 1 | `eb118e9415f3`  |
| 2052   | Layout 1 | `eb118e9415f3`  |
| 2044   | Layout 1 | `eb118e9415f3`  |
| 2039   | Layout 1 | `eb118e9415f3`  |
| 2032   | Layout 1 | `eb118e9415f3`  |
| 2025   | Layout 1 | `eb118e9415f3`  |
| 2011   | Layout 1 | `eb118e9415f3`  |
| 2005   | Layout 1 | `eb118e9415f3`  |
| 2000   | Layout 1 | `eb118e9415f3`  |
| 1996   | Layout 1 | `eb118e9415f3`  |
| 1991   | Layout 1 | `eb118e9415f3`  |
| 1985   | Layout 1 | `eb118e9415f3`  |
| 1980   | Layout 1 | `eb118e9415f3`  |
| 1969   | Layout 1 | `eb118e9415f3`  |
| 1964   | Layout 1 | `eb118e9415f3`  |
| 1958   | Layout 1 | `eb118e9415f3`  |
| 1950   | Layout 1 | `eb118e9415f3`  |
| 1945   | Layout 1 | `eb118e9415f3`  |
| 1937   | Layout 1 | `eb118e9415f3`  |
| 1933   | Layout 1 | `eb118e9415f3`  |
| 1927   | Layout 1 | `eb118e9415f3`  |
| 1921   | Layout 1 | `eb118e9415f3`  |
| 1914   | Layout 1 | `eb118e9415f3`  |
| 1908   | Layout 1 | `eb118e9415f3`  |
| 1897   | Layout 1 | `eb118e9415f3`  |
| 1892   | Layout 1 | `eb118e9415f3`  |
| 1886   | Layout 1 | `eb118e9415f3`  |
| 1881   | Layout 1 | `eb118e9415f3`  |
| 1871   | Layout 1 | `eb118e9415f3`  |
| 1866   | Layout 1 | `eb118e9415f3`  |
| 1862   | Layout 1 | `eb118e9415f3`  |
| 1854   | Layout 1 | `eb118e9415f3`  |
| 1846   | Layout 1 | `eb118e9415f3`  |
| 1838   | Layout 1 | `eb118e9415f3`  |
| 1832   | Layout 1 | `eb118e9415f3`  |
| 1826   | Layout 1 | `eb118e9415f3`  |
| 1822   | Layout 1 | `eb118e9415f3`  |
| 1818   | Layout 1 | `eb118e9415f3`  |
| 1804   | Layout 1 | `eb118e9415f3`  |
| 1794   | Layout 1 | `eb118e9415f3`  |
| 1790   | Layout 1 | `eb118e9415f3`  |
| 1784   | Layout 1 | `eb118e9415f3`  |
| 1774   | Layout 1 | `eb118e9415f3`  |
| 1771   | Layout 1 | `eb118e9415f3`  |
| 1762   | Layout 1 | `eb118e9415f3`  |
| 1759   | Layout 1 | `eb118e9415f3`  |
| 1754   | Layout 1 | `eb118e9415f3`  |
| 1749   | Layout 1 | `eb118e9415f3`  |
| 1743   | Layout 1 | `eb118e9415f3`  |
| 1737   | Layout 1 | `eb118e9415f3`  |
| 1731   | Layout 1 | `eb118e9415f3`  |
| 1725   | Layout 1 | `eb118e9415f3`  |
| 1717   | Layout 1 | `eb118e9415f3`  |
| 1710   | Layout 1 | `eb118e9415f3`  |
| 1704   | Layout 1 | `eb118e9415f3`  |
| 1698   | Layout 1 | `eb118e9415f3`  |
| 1690   | Layout 1 | `eb118e9415f3`  |
| 1685   | Layout 1 | `eb118e9415f3`  |
| 1680   | Layout 1 | `eb118e9415f3`  |
| 1674   | Layout 1 | `eb118e9415f3`  |
| 1668   | Layout 1 | `eb118e9415f3`  |
| 1659   | Layout 1 | `eb118e9415f3`  |
| 1649   | Layout 1 | `eb118e9415f3`  |
| 1642   | Layout 1 | `eb118e9415f3`  |
| 1636   | Layout 1 | `eb118e9415f3`  |
| 1628   | Layout 1 | `eb118e9415f3`  |
| 1622   | Layout 1 | `eb118e9415f3`  |
| 1614   | Layout 1 | `eb118e9415f3`  |
| 1608   | Layout 1 | `eb118e9415f3`  |
| 1602   | Layout 1 | `eb118e9415f3`  |
| 1598   | Layout 1 | `eb118e9415f3`  |
| 1594   | Layout 1 | `eb118e9415f3`  |
| 1590   | Layout 1 | `eb118e9415f3`  |
| 1587   | No file  | `eb118e9415f3`  |
| 1584   | No file  | `eb118e9415f3`  |
| 1579   | No file  | `eb118e9415f3`  |
| 1572   | No file  | `eb118e9415f3`  |
| 1565   | No file  | `eb118e9415f3`  |
| 1559   | No file  | `eb118e9415f3`  |
| 1554   | No file  | `eb118e9415f3`  |
| 1547   | No file  | `eb118e9415f3`  |
| 1537   | No file  | `eb118e9415f3`  |
| 1529   | No file  | `eb118e9415f3`  |
| 1524   | No file  | `eb118e9415f3`  |
| 1519   | No file  | `eb118e9415f3`  |
| 1509   | No file  | `eb118e9415f3`  |
| 1506   | No file  | `eb118e9415f3`  |
| 1504   | No file  | `eb118e9415f3`  |
| 1500   | No file  | `eb118e9415f3`  |
| 1493   | No file  | `eb118e9415f3`  |
| 1489   | No file  | `eb118e9415f3`  |
| 1485   | No file  | `eb118e9415f3`  |
| 1481   | No file  | `eb118e9415f3`  |
| 1474   | No file  | `eb118e9415f3`  |
| 1466   | No file  | `eb118e9415f3`  |
| 1462   | No file  | `eb118e9415f3`  |
| 1459   | No file  | `eb118e9415f3`  |
| 1453   | No file  | `eb118e9415f3`  |
| 1450   | No file  | `eb118e9415f3`  |
| 1445   | No file  | `eb118e9415f3`  |
| 1439   | No file  | `eb118e9415f3`  |
| 1433   | No file  | `eb118e9415f3`  |
| 1430   | No file  | `eb118e9415f3`  |
| 1426   | No file  | `eb118e9415f3`  |
| 1421   | No file  | `eb118e9415f3`  |
| 1417   | No file  | `eb118e9415f3`  |
| 1416   | No file  | `eb118e9415f3`  |
| 1409   | No file  | `eb118e9415f3`  |
| 1405   | No file  | `eb118e9415f3`  |
| 1401   | No file  | `eb118e9415f3`  |
| 1396   | No file  | `eb118e9415f3`  |
| 1391   | No file  | `eb118e9415f3`  |
| 1390   | No file  | `eb118e9415f3`  |
| 1386   | No file  | `eb118e9415f3`  |
| 1381   | No file  | `eb118e9415f3`  |
| 1379   | No file  | `eb118e9415f3`  |
| 1372   | No file  | `eb118e9415f3`  |
| 1366   | No file  | `eb118e9415f3`  |
| 1364   | No file  | `eb118e9415f3`  |
| 1363   | No file  | `eb118e9415f3`  |
| 1360   | No file  | `eb118e9415f3`  |
| 1358   | No file  | `eb118e9415f3`  |
| 1355   | No file  | `eb118e9415f3`  |
| 1351   | No file  | `eb118e9415f3`  |
| 1348   | No file  | `eb118e9415f3`  |
| 1346   | No file  | `eb118e9415f3`  |
| 1341   | No file  | `eb118e9415f3`  |
| 1340   | No file  | `eb118e9415f3`  |
| 1338   | No file  | `eb118e9415f3`  |
| 1335   | No file  | `eb118e9415f3`  |
| 1333   | No file  | `eb118e9415f3`  |
| 1329   | No file  | `eb118e9415f3`  |
| 1327   | No file  | `eb118e9415f3`  |
| 1324   | No file  | `eb118e9415f3`  |
| 1321   | No file  | `eb118e9415f3`  |
| 1319   | No file  | `eb118e9415f3`  |
| 1318   | No file  | `eb118e9415f3`  |
| 1316   | No file  | `eb118e9415f3`  |
| 1313   | No file  | `eb118e9415f3`  |
| 1311   | No file  | `eb118e9415f3`  |
| 1309   | No file  | `eb118e9415f3`  |
| 1304   | No file  | `eb118e9415f3`  |
| 1292   | No file  | `eb118e9415f3`  |
| 1286   | No file  | `eb118e9415f3`  |
| 1280   | No file  | `eb118e9415f3`  |
| 1276   | No file  | `eb118e9415f3`  |
| 1267   | No file  | `eb118e9415f3`  |
| 1261   | No file  | `eb118e9415f3`  |
| 1256   | No file  | `eb118e9415f3`  |
| 1250   | No file  | `eb118e9415f3`  |
| 1246   | No file  | `eb118e9415f3`  |
| 1239   | No file  | `eb118e9415f3`  |
| 1230   | No file  | `eb118e9415f3`  |
| 1226   | No file  | `eb118e9415f3`  |
| 1220   | No file  | `eb118e9415f3`  |
| 1217   | No file  | `eb118e9415f3`  |
| 1211   | No file  | `eb118e9415f3`  |
| 1210   | No file  | `eb118e9415f3`  |
| 1208   | No file  | `eb118e9415f3`  |
| 1203   | No file  | `eb118e9415f3`  |
| 1197   | No file  | `eb118e9415f3`  |
| 1194   | No file  | `eb118e9415f3`  |
| 1192   | No file  | `eb118e9415f3`  |
| 1187   | No file  | `eb118e9415f3`  |
| 1183   | No file  | `eb118e9415f3`  |
| 1177   | No file  | `eb118e9415f3`  |
| 1173   | No file  | `eb118e9415f3`  |
| 1167   | No file  | `eb118e9415f3`  |
| 1164   | No file  | `eb118e9415f3`  |
| 1156   | No file  | `eb118e9415f3`  |
| 1149   | No file  | `eb118e9415f3`  |
| 1144   | No file  | `eb118e9415f3`  |
| 1137   | No file  | `eb118e9415f3`  |
| 1132   | No file  | `eb118e9415f3`  |
| 1127   | No file  | `eb118e9415f3`  |
| 1122   | No file  | `eb118e9415f3`  |
| 1118   | No file  | `eb118e9415f3`  |
| 1114   | No file  | `eb118e9415f3`  |
| 1109   | No file  | `eb118e9415f3`  |
| 1102   | No file  | `eb118e9415f3`  |
| 1096   | No file  | `eb118e9415f3`  |
| 1088   | No file  | `eb118e9415f3`  |
| 1081   | No file  | `eb118e9415f3`  |
| 1076   | No file  | `eb118e9415f3`  |
| 1069   | No file  | `eb118e9415f3`  |
| 1064   | No file  | `eb118e9415f3`  |
| 1058   | No file  | `eb118e9415f3`  |
| 1051   | No file  | `eb118e9415f3`  |
| 1044   | No file  | `eb118e9415f3`  |
| 1036   | No file  | `eb118e9415f3`  |
| 1026   | No file  | `eb118e9415f3`  |
| 1016   | No file  | `eb118e9415f3`  |
| 1009   | No file  | `eb118e9415f3`  |
| 1005   | No file  | `eb118e9415f3`  |
| 1000   | No file  | `eb118e9415f3`  |
| 998    | No file  | `eb118e9415f3`  |
| 990    | No file  | `eb118e9415f3`  |
| 979    | No file  | `eb118e9415f3`  |
| 972    | No file  | `eb118e9415f3`  |
| 963    | No file  | `eb118e9415f3`  |
| 955    | No file  | `eb118e9415f3`  |
| 946    | No file  | `eb118e9415f3`  |
| 938    | No file  | `eb118e9415f3`  |
| 927    | No file  | `eb118e9415f3`  |
| 911    | No file  | `eb118e9415f3`  |
| 904    | No file  | `eb118e9415f3`  |
| 899    | No file  | `eb118e9415f3`  |
| 894    | No file  | `eb118e9415f3`  |
| 885    | No file  | `eb118e9415f3`  |
| 879    | No file  | `eb118e9415f3`  |
| 872    | No file  | `eb118e9415f3`  |
| 864    | No file  | `eb118e9415f3`  |
| 855    | No file  | `eb118e9415f3`  |
| 853    | No file  | `eb118e9415f3`  |
| 845    | No file  | `eb118e9415f3`  |
| 837    | No file  | `eb118e9415f3`  |
| 829    | No file  | `eb118e9415f3`  |
| 822    | No file  | `eb118e9415f3`  |
| 814    | No file  | `eb118e9415f3`  |
| 805    | No file  | `eb118e9415f3`  |
| 794    | No file  | `eb118e9415f3`  |
| 787    | No file  | `eb118e9415f3`  |
| 780    | No file  | `eb118e9415f3`  |
| 771    | No file  | `eb118e9415f3`  |
| 760    | No file  | `eb118e9415f3`  |
| 748    | No file  | `eb118e9415f3`  |
| 741    | No file  | `eb118e9415f3`  |
| 736    | No file  | `eb118e9415f3`  |
| 731    | No file  | `eb118e9415f3`  |
| 723    | No file  | `eb118e9415f3`  |
| 711    | No file  | `eb118e9415f3`  |
| 707    | No file  | `eb118e9415f3`  |
| 697    | No file  | `eb118e9415f3`  |
| 689    | No file  | `eb118e9415f3`  |
| 683    | No file  | `eb118e9415f3`  |
| 678    | No file  | `eb118e9415f3`  |
| 670    | No file  | `eb118e9415f3`  |
| 661    | No file  | `eb118e9415f3`  |
| 656    | No file  | `eb118e9415f3`  |
| 652    | No file  | `eb118e9415f3`  |
| 643    | No file  | `eb118e9415f3`  |
| 637    | No file  | `eb118e9415f3`  |
| 630    | No file  | `eb118e9415f3`  |
| 627    | No file  | `eb118e9415f3`  |
| 621    | No file  | `eb118e9415f3`  |
| 617    | No file  | `eb118e9415f3`  |
| 615    | No file  | `eb118e9415f3`  |
| 606    | No file  | `eb118e9415f3`  |
| 599    | No file  | `eb118e9415f3`  |
| 592    | No file  | `eb118e9415f3`  |
| 586    | No file  | `eb118e9415f3`  |
| 577    | No file  | `eb118e9415f3`  |
| 569    | No file  | `eb118e9415f3`  |
| 561    | No file  | `eb118e9415f3`  |
| 554    | No file  | `eb118e9415f3`  |
| 542    | No file  | `eb118e9415f3`  |
| 532    | No file  | `eb118e9415f3`  |
| 531    | No file  | `eb118e9415f3`  |
| 526    | No file  | `eb118e9415f3`  |
| 521    | No file  | `eb118e9415f3`  |
| 517    | No file  | `eb118e9415f3`  |
| 510    | No file  | `eb118e9415f3`  |
| 508    | No file  | `eb118e9415f3`  |
| 504    | No file  | `eb118e9415f3`  |
| 497    | No file  | `eb118e9415f3`  |
| 491    | No file  | `eb118e9415f3`  |
| 485    | No file  | `eb118e9415f3`  |
| 478    | No file  | `eb118e9415f3`  |
| 472    | No file  | `eb118e9415f3`  |
| 466    | No file  | `eb118e9415f3`  |
| 457    | No file  | `eb118e9415f3`  |
| 452    | No file  | `eb118e9415f3`  |
| 449    | No file  | `eb118e9415f3`  |
| 435    | No file  | `eb118e9415f3`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                    |
| --------------------- | -------- | ----------------------- |
| `languagedata_en.loc` | Optional | Item names (LOC type 0) |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset                                   | Type                                            | Field                                | Notes                                                    |
| ---------------------------------------- | ----------------------------------------------- | ------------------------------------ | -------------------------------------------------------- |
| `+0x00`                                  | char[4]                                         | magic                                | ASCII `PABR`                                             |
| `+0x04`                                  | u32                                             | row_count                            | Number of rows                                           |
| `+0x08`                                  | Row[row_count]                                  | rows                                 | See Row                                                  |
| `rows+0x00`                              | u32                                             | season_challenge_count               | Number of `season_challenges`; `2` on every client checked |
| `rows+0x04`                              | Season Challenge[season_challenge_count]        | season_challenges                    | See Season Challenge                                     |
| `season_challenges+0x00`                 | u32                                             | character_type_count                 | Number of `auto_graduation_character_types`              |
| `season_challenges+0x04`                 | Character Type[character_type_count]            | auto_graduation_character_types      | See Character Type                                       |
| `auto_graduation_character_types+0x00`   | u32                                             | graduation_quest_count               | Number of `auto_graduation_quests`, `1` on every client checked |
| `auto_graduation_character_types+0x04`   | Graduation Quest[graduation_quest_count]        | auto_graduation_quests               | See Graduation Quest                                     |
| `auto_graduation_quests+0x00`            | String Table                                    | string_table                         | See String Table                                         |
| `EOF-0x08`                               | u32                                             | table_start                          | Offset of the string table                               |
| `EOF-0x04`                               | u32                                             | zero                                 | Always `0`                                               |

### Row (16 bytes)

| Offset  | Type | Field           | Notes                                                                                  |
| ------- | ---- | --------------- | -------------------------------------------------------------------------------------- |
| `+0x00` | u32  | index           | Row number; `54` and `85` appear twice on client 3482                                   |
| `+0x04` | u32  | change_item_key | Conversion item, a packed item key (`8046` [Season] Tuvala Helmet Conversion Stone)     |
| `+0x08` | u32  | before_item_key | Season item the conversion applies to (`694105` Tuvala Helmet); unique per row          |
| `+0x0C` | u32  | after_item_key  | Normal item it turns into (`695105` Tuvala Helmet)                                      |

### Season Challenge (8 bytes)

| Offset  | Type | Field         | Notes                                                       |
| ------- | ---- | ------------- | ----------------------------------------------------------- |
| `+0x00` | u16  | challenge_key | Challenge key; `2964` and `2965` on clients 1784 to 3482     |
| `+0x02` | u32  | item_id       | Item; `694111` Tuvala Ring and `694110` Tuvala Earring       |
| `+0x06` | u8   | unknown_06    | `5` on both entries; see Open Questions                      |
| `+0x07` | u8   | unknown_07    | `1` on both entries                                          |

### Character Type (2 bytes)

| Offset  | Type | Field      | Notes                         |
| ------- | ---- | ---------- | ----------------------------- |
| `+0x00` | u8   | unknown_00 | `1` and `2`                    |
| `+0x01` | u8   | unknown_01 | `0` on both entries            |

### Graduation Quest (variable: 12 bytes + items)

| Offset       | Type            | Field            | Notes                                                                       |
| ------------ | --------------- | ---------------- | --------------------------------------------------------------------------- |
| `+0x00`      | u32             | quest            | Packed quest ID (low u16 chain, high u16 quest), `40071/2` on client 3482   |
| `+0x04`      | u32             | item_count       | Number of `items`, `2` on every client checked                              |
| `+0x08`      | u32[item_count] | items            | Item IDs, Season Graduation Gift Box and Fughar's Letter of Encouragement on client 3482 |
| `items+0x00` | u32             | unknown_items_00 | Leftover memory, see Notes                                                  |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Field Names

The version 1784 server datasheets have the rows in the
`SeasonAutoChangeItem` sheet (`Index`, `ChangeItemKey`, `BeforeItemKey`,
`AfterItemKey`), 63 of 63 rows equal to the file of that client. The lists
come from two sheets of the same workbook:

| Field                           | Sheet and column                                   | Client 1784                                    |
| ------------------------------- | -------------------------------------------------- | ---------------------------------------------- |
| season_challenges               | `SeasonChallenges` `ChallengesKey`                 | `2964, 694111, 5, 1; 2965, 694110, 5, 1;` (the row for service type 12, nations 0 and 1), equal |
| auto_graduation_character_types | `SeasonEtc` `SeasonAutoGraduationCharacterType`    | `1, 0; 2, 0;`, equal                            |
| `quest` of a Graduation Quest   | `SeasonEtc` `SeasonAutoGraduationQuest`            | `40041, 2` against `40036/2` in the file        |
| `items` of a Graduation Quest   | `SeasonEtc` `SeasonAutoGraduationItem`             | `8089, 8200`, equal                             |

The quest differs (some sheet values were edited later); the column order
places it. `SeasonEtc` also has the graduation mail title, sender and text
(`{TextBind:SEASON_TITLE5}`) and `RunSeasonAutoGraduation`, which the file
does not hold. The sheet names each challenge entry's four numbers as one
`ChallengesKey` cell, so the two u8 stay unnamed.

## Notes

- The 89 rows of client 3482 convert Tuvala gear and accessories to the
  normal Tuvala items, several Season items through one conversion item
  (`8044`, `8045` Tuvala Awakening Weapon Conversion Stone).
- The lists hold the same values on clients 1784 to 3482, apart
  from the quest (`40036/2` on 1784, `40056/2` on 2107, `40071/2` from
  2519) and the first item (`8089` up to 3251, `890081` Season Graduation
  Gift Box from 3474); the second item is `8200`, `5919` and from 2519
  `8445`.
- Client 1784 has 63 rows in index order; client 3482 adds rows out of
  order (`86, 85, 87` at the end) and repeats indices 54 and 85.
- `unknown_items_00` is a value the game never sets: the game code of client
  1784 leaves it out when it builds the entry and copies it to the file as it
  is, so the file holds whatever was in memory. Its low u16 is `0` and its high
  u16 differs from client to client on most clients up to 2684. From client 2695
  on the value is `0` or `0x00010001`.
- The handler (`_bss/autoseasonclosechangeitemstaticstatus/`) shows one
  row per conversion with the three items; the lists after the rows are
  read and checked but not shown.

## Open Questions

### What the Season Challenge Bytes and Character Types Are

Each season challenge entry ends with `5` and `1`, which fit an
enhancement level (PEN) and a count of its Tuvala ring or earring; the
character types `1, 0` and `2, 0` may name the Season character kinds
that graduate. In the sheet the two bytes are the third and fourth number of a
`ChallengesKey` entry and the two numbers of a
`SeasonAutoGraduationCharacterType` entry, with no name of their own. They are
the same on every checked client, no Lua getter of client 3482 reads them, and
no game code of client 1784 uses the loaded lists.
