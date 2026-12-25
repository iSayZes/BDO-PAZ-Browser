# `plantworkerselect.bss` Format

## Purpose

Worker selection table keyed by town/node LOC IDs. Each group lists workers that can appear for one town/node, each with the silver price to hire that worker there (`hire_cost`).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records                                 | Row bytes |
| ------ | -------------- | ----------------------- | ----- | --------------------------------------- | --------- |
| 2      | 3561 and later | `plantworkerselect.bss` | 7,058 | 385 Selection Entry, 31 Selection Group | 18        |
| 1      | 2783 to 3537   | `plantworkerselect.bss` | 6,288 | 385 Selection Entry, 31 Selection Group | 16        |

| Layout | File                    | Known           | Unknown         |
| ------ | ----------------------- | --------------- | --------------- |
| 2      | `plantworkerselect.bss` | 3,978 B (56.4%) | 3,080 B (43.6%) |
| 1      | `plantworkerselect.bss` | 3,208 B (51.0%) | 3,080 B (49.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `e30487809c7f`  |
| 3537   | Layout 1 | `e30487809c7f`  |
| 3483   | Layout 1 | `e30487809c7f`  |
| 3482   | Layout 1 | `e30487809c7f`  |
| 3474   | Layout 1 | `e30487809c7f`  |
| 3473   | Layout 1 | `e30487809c7f`  |
| 3464   | Layout 1 | `e30487809c7f`  |
| 3458   | Layout 1 | `e30487809c7f`  |
| 3454   | Layout 1 | `e30487809c7f`  |
| 3444   | Layout 1 | `e30487809c7f`  |
| 3435   | Layout 1 | `e30487809c7f`  |
| 3426   | Layout 1 | `e30487809c7f`  |
| 3418   | Layout 1 | `e30487809c7f`  |
| 3412   | Layout 1 | `e30487809c7f`  |
| 3402   | Layout 1 | `e30487809c7f`  |
| 3396   | Layout 1 | `e30487809c7f`  |
| 3387   | Layout 1 | `e30487809c7f`  |
| 3381   | Layout 1 | `e30487809c7f`  |
| 3373   | Layout 1 | `e30487809c7f`  |
| 3364   | Layout 1 | `e30487809c7f`  |
| 3356   | Layout 1 | `e30487809c7f`  |
| 3349   | Layout 1 | `e30487809c7f`  |
| 3342   | Layout 1 | `e30487809c7f`  |
| 3335   | Layout 1 | `e30487809c7f`  |
| 3326   | Layout 1 | `e30487809c7f`  |
| 3321   | Layout 1 | `e30487809c7f`  |
| 3314   | Layout 1 | `e30487809c7f`  |
| 3303   | Layout 1 | `e30487809c7f`  |
| 3302   | Layout 1 | `e30487809c7f`  |
| 3293   | Layout 1 | `e30487809c7f`  |
| 3283   | Layout 1 | `e30487809c7f`  |
| 3275   | Layout 1 | `e30487809c7f`  |
| 3267   | Layout 1 | `e30487809c7f`  |
| 3258   | Layout 1 | `e30487809c7f`  |
| 3251   | Layout 1 | `e30487809c7f`  |
| 3242   | Layout 1 | `e30487809c7f`  |
| 3235   | Layout 1 | `e30487809c7f`  |
| 3229   | Layout 1 | `e30487809c7f`  |
| 3212   | Layout 1 | `e30487809c7f`  |
| 3203   | Layout 1 | `e30487809c7f`  |
| 3193   | Layout 1 | `e30487809c7f`  |
| 3186   | Layout 1 | `e30487809c7f`  |
| 3177   | Layout 1 | `e30487809c7f`  |
| 3169   | Layout 1 | `e30487809c7f`  |
| 3158   | Layout 1 | `e30487809c7f`  |
| 3151   | Layout 1 | `e30487809c7f`  |
| 3144   | Layout 1 | `e30487809c7f`  |
| 3133   | Layout 1 | `e30487809c7f`  |
| 3125   | Layout 1 | `e30487809c7f`  |
| 3118   | Layout 1 | `e30487809c7f`  |
| 3111   | Layout 1 | `e30487809c7f`  |
| 3103   | Layout 1 | `e30487809c7f`  |
| 3095   | Layout 1 | `e30487809c7f`  |
| 3086   | Layout 1 | `e30487809c7f`  |
| 3072   | Layout 1 | `e30487809c7f`  |
| 3062   | Layout 1 | `e30487809c7f`  |
| 3052   | Layout 1 | `e30487809c7f`  |
| 3045   | Layout 1 | `e30487809c7f`  |
| 3037   | Layout 1 | `e30487809c7f`  |
| 3030   | Layout 1 | `e30487809c7f`  |
| 3021   | Layout 1 | `e30487809c7f`  |
| 3012   | Layout 1 | `e30487809c7f`  |
| 3002   | Layout 1 | `e30487809c7f`  |
| 2995   | Layout 1 | `e30487809c7f`  |
| 2987   | Layout 1 | `e30487809c7f`  |
| 2978   | Layout 1 | `e30487809c7f`  |
| 2970   | Layout 1 | `e30487809c7f`  |
| 2959   | Layout 1 | `e30487809c7f`  |
| 2951   | Layout 1 | `e30487809c7f`  |
| 2942   | Layout 1 | `e30487809c7f`  |
| 2935   | Layout 1 | `e30487809c7f`  |
| 2932   | Layout 1 | `e30487809c7f`  |
| 2923   | Layout 1 | `e30487809c7f`  |
| 2919   | Layout 1 | `e30487809c7f`  |
| 2907   | Layout 1 | `e30487809c7f`  |
| 2900   | Layout 1 | `e30487809c7f`  |
| 2891   | Layout 1 | `e30487809c7f`  |
| 2882   | Layout 1 | `e30487809c7f`  |
| 2872   | Layout 1 | `e30487809c7f`  |
| 2863   | Layout 1 | `e30487809c7f`  |
| 2855   | Layout 1 | `e30487809c7f`  |
| 2849   | Layout 1 | `e30487809c7f`  |
| 2844   | Layout 1 | `e30487809c7f`  |
| 2834   | Layout 1 | `e30487809c7f`  |
| 2825   | Layout 1 | `e30487809c7f`  |
| 2819   | Layout 1 | `e30487809c7f`  |
| 2811   | Layout 1 | `e30487809c7f`  |
| 2803   | Layout 1 | `e30487809c7f`  |
| 2794   | Layout 1 | `e30487809c7f`  |
| 2783   | Layout 1 | `e30487809c7f`  |
| 2774   | No file  | `e30487809c7f`  |
| 2765   | No file  | `e30487809c7f`  |
| 2756   | No file  | `e30487809c7f`  |
| 2750   | No file  | `e30487809c7f`  |
| 2743   | No file  | `e30487809c7f`  |
| 2736   | No file  | `e30487809c7f`  |
| 2726   | No file  | `e30487809c7f`  |
| 2717   | No file  | `e30487809c7f`  |
| 2709   | No file  | `e30487809c7f`  |
| 2703   | No file  | `e30487809c7f`  |
| 2695   | No file  | `e30487809c7f`  |
| 2684   | No file  | `e30487809c7f`  |
| 2672   | No file  | `e30487809c7f`  |
| 2665   | No file  | `e30487809c7f`  |
| 2657   | No file  | `e30487809c7f`  |
| 2649   | No file  | `e30487809c7f`  |
| 2644   | No file  | `e30487809c7f`  |
| 2637   | No file  | `e30487809c7f`  |
| 2629   | No file  | `e30487809c7f`  |
| 2619   | No file  | `e30487809c7f`  |
| 2612   | No file  | `e30487809c7f`  |
| 2606   | No file  | `e30487809c7f`  |
| 2602   | No file  | `e30487809c7f`  |
| 2601   | No file  | `e30487809c7f`  |
| 2592   | No file  | `e30487809c7f`  |
| 2583   | No file  | `e30487809c7f`  |
| 2575   | No file  | `e30487809c7f`  |
| 2567   | No file  | `e30487809c7f`  |
| 2560   | No file  | `e30487809c7f`  |
| 2553   | No file  | `e30487809c7f`  |
| 2545   | No file  | `e30487809c7f`  |
| 2538   | No file  | `e30487809c7f`  |
| 2529   | No file  | `e30487809c7f`  |
| 2519   | No file  | `e30487809c7f`  |
| 2513   | No file  | `e30487809c7f`  |
| 2510   | No file  | `e30487809c7f`  |
| 2507   | No file  | `e30487809c7f`  |
| 2503   | No file  | `e30487809c7f`  |
| 2498   | No file  | `e30487809c7f`  |
| 2492   | No file  | `e30487809c7f`  |
| 2487   | No file  | `e30487809c7f`  |
| 2480   | No file  | `e30487809c7f`  |
| 2474   | No file  | `e30487809c7f`  |
| 2468   | No file  | `e30487809c7f`  |
| 2460   | No file  | `e30487809c7f`  |
| 2453   | No file  | `e30487809c7f`  |
| 2444   | No file  | `e30487809c7f`  |
| 2438   | No file  | `e30487809c7f`  |
| 2434   | No file  | `e30487809c7f`  |
| 2429   | No file  | `e30487809c7f`  |
| 2421   | No file  | `e30487809c7f`  |
| 2414   | No file  | `e30487809c7f`  |
| 2407   | No file  | `e30487809c7f`  |
| 2401   | No file  | `e30487809c7f`  |
| 2397   | No file  | `e30487809c7f`  |
| 2393   | No file  | `e30487809c7f`  |
| 2384   | No file  | `e30487809c7f`  |
| 2378   | No file  | `e30487809c7f`  |
| 2372   | No file  | `e30487809c7f`  |
| 2358   | No file  | `e30487809c7f`  |
| 2352   | No file  | `e30487809c7f`  |
| 2347   | No file  | `e30487809c7f`  |
| 2343   | No file  | `e30487809c7f`  |
| 2335   | No file  | `e30487809c7f`  |
| 2327   | No file  | `e30487809c7f`  |
| 2324   | No file  | `e30487809c7f`  |
| 2319   | No file  | `e30487809c7f`  |
| 2313   | No file  | `e30487809c7f`  |
| 2308   | No file  | `e30487809c7f`  |
| 2302   | No file  | `e30487809c7f`  |
| 2295   | No file  | `e30487809c7f`  |
| 2290   | No file  | `e30487809c7f`  |
| 2284   | No file  | `e30487809c7f`  |
| 2276   | No file  | `e30487809c7f`  |
| 2269   | No file  | `e30487809c7f`  |
| 2259   | No file  | `e30487809c7f`  |
| 2250   | No file  | `e30487809c7f`  |
| 2243   | No file  | `e30487809c7f`  |
| 2235   | No file  | `e30487809c7f`  |
| 2229   | No file  | `e30487809c7f`  |
| 2224   | No file  | `e30487809c7f`  |
| 2218   | No file  | `e30487809c7f`  |
| 2215   | No file  | `e30487809c7f`  |
| 2207   | No file  | `e30487809c7f`  |
| 2203   | No file  | `e30487809c7f`  |
| 2196   | No file  | `e30487809c7f`  |
| 2192   | No file  | `e30487809c7f`  |
| 2189   | No file  | `e30487809c7f`  |
| 2183   | No file  | `e30487809c7f`  |
| 2179   | No file  | `e30487809c7f`  |
| 2171   | No file  | `e30487809c7f`  |
| 2163   | No file  | `e30487809c7f`  |
| 2156   | No file  | `e30487809c7f`  |
| 2151   | No file  | `e30487809c7f`  |
| 2147   | No file  | `e30487809c7f`  |
| 2142   | No file  | `e30487809c7f`  |
| 2138   | No file  | `e30487809c7f`  |
| 2134   | No file  | `e30487809c7f`  |
| 2130   | No file  | `e30487809c7f`  |
| 2122   | No file  | `e30487809c7f`  |
| 2107   | No file  | `e30487809c7f`  |
| 2098   | No file  | `e30487809c7f`  |
| 2089   | No file  | `e30487809c7f`  |
| 2081   | No file  | `e30487809c7f`  |
| 2073   | No file  | `e30487809c7f`  |
| 2067   | No file  | `e30487809c7f`  |
| 2063   | No file  | `e30487809c7f`  |
| 2059   | No file  | `e30487809c7f`  |
| 2052   | No file  | `e30487809c7f`  |
| 2044   | No file  | `e30487809c7f`  |
| 2039   | No file  | `e30487809c7f`  |
| 2032   | No file  | `e30487809c7f`  |
| 2025   | No file  | `e30487809c7f`  |
| 2011   | No file  | `e30487809c7f`  |
| 2005   | No file  | `e30487809c7f`  |
| 2000   | No file  | `e30487809c7f`  |
| 1996   | No file  | `e30487809c7f`  |
| 1991   | No file  | `e30487809c7f`  |
| 1985   | No file  | `e30487809c7f`  |
| 1980   | No file  | `e30487809c7f`  |
| 1969   | No file  | `e30487809c7f`  |
| 1964   | No file  | `e30487809c7f`  |
| 1958   | No file  | `e30487809c7f`  |
| 1950   | No file  | `e30487809c7f`  |
| 1945   | No file  | `e30487809c7f`  |
| 1937   | No file  | `e30487809c7f`  |
| 1933   | No file  | `e30487809c7f`  |
| 1927   | No file  | `e30487809c7f`  |
| 1921   | No file  | `e30487809c7f`  |
| 1914   | No file  | `e30487809c7f`  |
| 1908   | No file  | `e30487809c7f`  |
| 1897   | No file  | `e30487809c7f`  |
| 1892   | No file  | `e30487809c7f`  |
| 1886   | No file  | `e30487809c7f`  |
| 1881   | No file  | `e30487809c7f`  |
| 1871   | No file  | `e30487809c7f`  |
| 1866   | No file  | `e30487809c7f`  |
| 1862   | No file  | `e30487809c7f`  |
| 1854   | No file  | `e30487809c7f`  |
| 1846   | No file  | `e30487809c7f`  |
| 1838   | No file  | `e30487809c7f`  |
| 1832   | No file  | `e30487809c7f`  |
| 1826   | No file  | `e30487809c7f`  |
| 1822   | No file  | `e30487809c7f`  |
| 1818   | No file  | `e30487809c7f`  |
| 1804   | No file  | `e30487809c7f`  |
| 1794   | No file  | `e30487809c7f`  |
| 1790   | No file  | `e30487809c7f`  |
| 1784   | No file  | `e30487809c7f`  |
| 1774   | No file  | `e30487809c7f`  |
| 1771   | No file  | `e30487809c7f`  |
| 1762   | No file  | `e30487809c7f`  |
| 1759   | No file  | `e30487809c7f`  |
| 1754   | No file  | `e30487809c7f`  |
| 1749   | No file  | `e30487809c7f`  |
| 1743   | No file  | `e30487809c7f`  |
| 1737   | No file  | `e30487809c7f`  |
| 1731   | No file  | `e30487809c7f`  |
| 1725   | No file  | `e30487809c7f`  |
| 1717   | No file  | `e30487809c7f`  |
| 1710   | No file  | `e30487809c7f`  |
| 1704   | No file  | `e30487809c7f`  |
| 1698   | No file  | `e30487809c7f`  |
| 1690   | No file  | `e30487809c7f`  |
| 1685   | No file  | `e30487809c7f`  |
| 1680   | No file  | `e30487809c7f`  |
| 1674   | No file  | `e30487809c7f`  |
| 1668   | No file  | `e30487809c7f`  |
| 1659   | No file  | `e30487809c7f`  |
| 1649   | No file  | `e30487809c7f`  |
| 1642   | No file  | `e30487809c7f`  |
| 1636   | No file  | `e30487809c7f`  |
| 1628   | No file  | `e30487809c7f`  |
| 1622   | No file  | `e30487809c7f`  |
| 1614   | No file  | `e30487809c7f`  |
| 1608   | No file  | `e30487809c7f`  |
| 1602   | No file  | `e30487809c7f`  |
| 1598   | No file  | `e30487809c7f`  |
| 1594   | No file  | `e30487809c7f`  |
| 1590   | No file  | `e30487809c7f`  |
| 1587   | No file  | `e30487809c7f`  |
| 1584   | No file  | `e30487809c7f`  |
| 1579   | No file  | `e30487809c7f`  |
| 1572   | No file  | `e30487809c7f`  |
| 1565   | No file  | `e30487809c7f`  |
| 1559   | No file  | `e30487809c7f`  |
| 1554   | No file  | `e30487809c7f`  |
| 1547   | No file  | `e30487809c7f`  |
| 1537   | No file  | `e30487809c7f`  |
| 1529   | No file  | `e30487809c7f`  |
| 1524   | No file  | `e30487809c7f`  |
| 1519   | No file  | `e30487809c7f`  |
| 1509   | No file  | `e30487809c7f`  |
| 1506   | No file  | `e30487809c7f`  |
| 1504   | No file  | `e30487809c7f`  |
| 1500   | No file  | `e30487809c7f`  |
| 1493   | No file  | `e30487809c7f`  |
| 1489   | No file  | `e30487809c7f`  |
| 1485   | No file  | `e30487809c7f`  |
| 1481   | No file  | `e30487809c7f`  |
| 1474   | No file  | `e30487809c7f`  |
| 1466   | No file  | `e30487809c7f`  |
| 1462   | No file  | `e30487809c7f`  |
| 1459   | No file  | `e30487809c7f`  |
| 1453   | No file  | `e30487809c7f`  |
| 1450   | No file  | `e30487809c7f`  |
| 1445   | No file  | `e30487809c7f`  |
| 1439   | No file  | `e30487809c7f`  |
| 1433   | No file  | `e30487809c7f`  |
| 1430   | No file  | `e30487809c7f`  |
| 1426   | No file  | `e30487809c7f`  |
| 1421   | No file  | `e30487809c7f`  |
| 1417   | No file  | `e30487809c7f`  |
| 1416   | No file  | `e30487809c7f`  |
| 1409   | No file  | `e30487809c7f`  |
| 1405   | No file  | `e30487809c7f`  |
| 1401   | No file  | `e30487809c7f`  |
| 1396   | No file  | `e30487809c7f`  |
| 1391   | No file  | `e30487809c7f`  |
| 1390   | No file  | `e30487809c7f`  |
| 1386   | No file  | `e30487809c7f`  |
| 1381   | No file  | `e30487809c7f`  |
| 1379   | No file  | `e30487809c7f`  |
| 1372   | No file  | `e30487809c7f`  |
| 1366   | No file  | `e30487809c7f`  |
| 1364   | No file  | `e30487809c7f`  |
| 1363   | No file  | `e30487809c7f`  |
| 1360   | No file  | `e30487809c7f`  |
| 1358   | No file  | `e30487809c7f`  |
| 1355   | No file  | `e30487809c7f`  |
| 1351   | No file  | `e30487809c7f`  |
| 1348   | No file  | `e30487809c7f`  |
| 1346   | No file  | `e30487809c7f`  |
| 1341   | No file  | `e30487809c7f`  |
| 1340   | No file  | `e30487809c7f`  |
| 1338   | No file  | `e30487809c7f`  |
| 1335   | No file  | `e30487809c7f`  |
| 1333   | No file  | `e30487809c7f`  |
| 1329   | No file  | `e30487809c7f`  |
| 1327   | No file  | `e30487809c7f`  |
| 1324   | No file  | `e30487809c7f`  |
| 1321   | No file  | `e30487809c7f`  |
| 1319   | No file  | `e30487809c7f`  |
| 1318   | No file  | `e30487809c7f`  |
| 1316   | No file  | `e30487809c7f`  |
| 1313   | No file  | `e30487809c7f`  |
| 1311   | No file  | `e30487809c7f`  |
| 1309   | No file  | `e30487809c7f`  |
| 1304   | No file  | `e30487809c7f`  |
| 1292   | No file  | `e30487809c7f`  |
| 1286   | No file  | `e30487809c7f`  |
| 1280   | No file  | `e30487809c7f`  |
| 1276   | No file  | `e30487809c7f`  |
| 1267   | No file  | `e30487809c7f`  |
| 1261   | No file  | `e30487809c7f`  |
| 1256   | No file  | `e30487809c7f`  |
| 1250   | No file  | `e30487809c7f`  |
| 1246   | No file  | `e30487809c7f`  |
| 1239   | No file  | `e30487809c7f`  |
| 1230   | No file  | `e30487809c7f`  |
| 1226   | No file  | `e30487809c7f`  |
| 1220   | No file  | `e30487809c7f`  |
| 1217   | No file  | `e30487809c7f`  |
| 1211   | No file  | `e30487809c7f`  |
| 1210   | No file  | `e30487809c7f`  |
| 1208   | No file  | `e30487809c7f`  |
| 1203   | No file  | `e30487809c7f`  |
| 1197   | No file  | `e30487809c7f`  |
| 1194   | No file  | `e30487809c7f`  |
| 1192   | No file  | `e30487809c7f`  |
| 1187   | No file  | `e30487809c7f`  |
| 1183   | No file  | `e30487809c7f`  |
| 1177   | No file  | `e30487809c7f`  |
| 1173   | No file  | `e30487809c7f`  |
| 1167   | No file  | `e30487809c7f`  |
| 1164   | No file  | `e30487809c7f`  |
| 1156   | No file  | `e30487809c7f`  |
| 1149   | No file  | `e30487809c7f`  |
| 1144   | No file  | `e30487809c7f`  |
| 1137   | No file  | `e30487809c7f`  |
| 1132   | No file  | `e30487809c7f`  |
| 1127   | No file  | `e30487809c7f`  |
| 1122   | No file  | `e30487809c7f`  |
| 1118   | No file  | `e30487809c7f`  |
| 1114   | No file  | `e30487809c7f`  |
| 1109   | No file  | `e30487809c7f`  |
| 1102   | No file  | `e30487809c7f`  |
| 1096   | No file  | `e30487809c7f`  |
| 1088   | No file  | `e30487809c7f`  |
| 1081   | No file  | `e30487809c7f`  |
| 1076   | No file  | `e30487809c7f`  |
| 1069   | No file  | `e30487809c7f`  |
| 1064   | No file  | `e30487809c7f`  |
| 1058   | No file  | `e30487809c7f`  |
| 1051   | No file  | `e30487809c7f`  |
| 1044   | No file  | `e30487809c7f`  |
| 1036   | No file  | `e30487809c7f`  |
| 1026   | No file  | `e30487809c7f`  |
| 1016   | No file  | `e30487809c7f`  |
| 1009   | No file  | `e30487809c7f`  |
| 1005   | No file  | `e30487809c7f`  |
| 1000   | No file  | `e30487809c7f`  |
| 998    | No file  | `e30487809c7f`  |
| 990    | No file  | `e30487809c7f`  |
| 979    | No file  | `e30487809c7f`  |
| 972    | No file  | `e30487809c7f`  |
| 963    | No file  | `e30487809c7f`  |
| 955    | No file  | `e30487809c7f`  |
| 946    | No file  | `e30487809c7f`  |
| 938    | No file  | `e30487809c7f`  |
| 927    | No file  | `e30487809c7f`  |
| 911    | No file  | `e30487809c7f`  |
| 904    | No file  | `e30487809c7f`  |
| 899    | No file  | `e30487809c7f`  |
| 894    | No file  | `e30487809c7f`  |
| 885    | No file  | `e30487809c7f`  |
| 879    | No file  | `e30487809c7f`  |
| 872    | No file  | `e30487809c7f`  |
| 864    | No file  | `e30487809c7f`  |
| 855    | No file  | `e30487809c7f`  |
| 853    | No file  | `e30487809c7f`  |
| 845    | No file  | `e30487809c7f`  |
| 837    | No file  | `e30487809c7f`  |
| 829    | No file  | `e30487809c7f`  |
| 822    | No file  | `e30487809c7f`  |
| 814    | No file  | `e30487809c7f`  |
| 805    | No file  | `e30487809c7f`  |
| 794    | No file  | `e30487809c7f`  |
| 787    | No file  | `e30487809c7f`  |
| 780    | No file  | `e30487809c7f`  |
| 771    | No file  | `e30487809c7f`  |
| 760    | No file  | `e30487809c7f`  |
| 748    | No file  | `e30487809c7f`  |
| 741    | No file  | `e30487809c7f`  |
| 736    | No file  | `e30487809c7f`  |
| 731    | No file  | `e30487809c7f`  |
| 723    | No file  | `e30487809c7f`  |
| 711    | No file  | `e30487809c7f`  |
| 707    | No file  | `e30487809c7f`  |
| 697    | No file  | `e30487809c7f`  |
| 689    | No file  | `e30487809c7f`  |
| 683    | No file  | `e30487809c7f`  |
| 678    | No file  | `e30487809c7f`  |
| 670    | No file  | `e30487809c7f`  |
| 661    | No file  | `e30487809c7f`  |
| 656    | No file  | `e30487809c7f`  |
| 652    | No file  | `e30487809c7f`  |
| 643    | No file  | `e30487809c7f`  |
| 637    | No file  | `e30487809c7f`  |
| 630    | No file  | `e30487809c7f`  |
| 627    | No file  | `e30487809c7f`  |
| 621    | No file  | `e30487809c7f`  |
| 617    | No file  | `e30487809c7f`  |
| 615    | No file  | `e30487809c7f`  |
| 606    | No file  | `e30487809c7f`  |
| 599    | No file  | `e30487809c7f`  |
| 592    | No file  | `e30487809c7f`  |
| 586    | No file  | `e30487809c7f`  |
| 577    | No file  | `e30487809c7f`  |
| 569    | No file  | `e30487809c7f`  |
| 561    | No file  | `e30487809c7f`  |
| 554    | No file  | `e30487809c7f`  |
| 542    | No file  | `e30487809c7f`  |
| 532    | No file  | `e30487809c7f`  |
| 531    | No file  | `e30487809c7f`  |
| 526    | No file  | `e30487809c7f`  |
| 521    | No file  | `e30487809c7f`  |
| 517    | No file  | `e30487809c7f`  |
| 510    | No file  | `e30487809c7f`  |
| 508    | No file  | `e30487809c7f`  |
| 504    | No file  | `e30487809c7f`  |
| 497    | No file  | `e30487809c7f`  |
| 491    | No file  | `e30487809c7f`  |
| 485    | No file  | `e30487809c7f`  |
| 478    | No file  | `e30487809c7f`  |
| 472    | No file  | `e30487809c7f`  |
| 466    | No file  | `e30487809c7f`  |
| 457    | No file  | `e30487809c7f`  |
| 452    | No file  | `e30487809c7f`  |
| 449    | No file  | `e30487809c7f`  |
| 435    | No file  | `e30487809c7f`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                |
| --------------------- | -------- | --------------------------------------------------- |
| `plantworker.bss`     | Optional | Resolves `worker_id` to worker stats and icon paths |
| `languagedata_en.loc` | Optional | Resolves town/node names and worker names           |

All multi-byte values are little-endian unless noted otherwise.

## Layout 2

Client 3561 widened `worker_id`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset  | Type                         | Field        | Notes                              |
| ------- | ---------------------------- | ------------ | ---------------------------------- |
| `+0x00` | u32                          | group_count  | Number of selection groups; observed `30` in the pre-2026-09-27 fixture, `31` in the 2026-09-27 client |
| `+0x04` | Selection Group[group_count] | group_stream | `group_count` groups packed in row |

The file is fully consumed by `4 + sum(4 + entry_count * 0x12)`.

### Selection Group (variable: 4 bytes + entries)

| Offset  | Type                          | Field       | Notes                                           |
| ------- | ----------------------------- | ----------- | ----------------------------------------------- |
| `+0x00` | u32                           | entry_count | Number of entries in this group: 8, 12, or 13   |
| `+0x04` | Selection Entry[entry_count]  | entries     | `entry_count` 18-byte selection entries         |

Each group repeats one `selection_id` across all entries. Observed group sizes:

| Entry Count | Group Count |
| ----------- | ----------- |
| 8           | 2           |
| 12          | 8           |
| 13          | 20          |

These are the pre-2026-09-27 fixture's 30 groups and 372 entries. The 2026-09-27 client adds Angavu Outpost (`1733`, 13 entries) as group 1, for 31 groups and 385 entries.

### Selection Entry (18 bytes)

| Offset  | Type | Field        | Notes                                                 |
| ------- | ---- | ------------ | ----------------------------------------------------- |
| `+0x00` | u16  | selection_id | Town region key (`regioninfo.bss`), LOC type `17`; same value within group |
| `+0x02` | u32  | worker_id    | Worker ID; matches `plantworker.bss` and LOC type `6` |
| `+0x06` | u32  | unknown_04   | Always observed as `0`                                |
| `+0x0A` | u32  | hire_cost    | Hire price in silver; observed `1500`, `3500`, `10000`, `30000`, `90000` |
| `+0x0E` | u32  | unknown_0c   | Always observed as `0`                                |

Derived fields:

```text
selection_name = LOC type 17, str_id1=selection_id, str_id4=0
worker_name = LOC type 6, str_id1=worker_id, str_id4=0
```

## Layout 1

`worker_id` is a u16.

### Selection Entry (16 bytes)

| Offset  | Type | Field        | Notes                                                 |
| ------- | ---- | ------------ | ----------------------------------------------------- |
| `+0x00` | u16  | selection_id | |
| `+0x02` | u16  | worker_id | |
| `+0x04` | u32  | unknown_04 | |
| `+0x08` | u32  | hire_cost | |
| `+0x0C` | u32  | unknown_0c | |

## Selection IDs

| Selection ID | Name                   | Entry Count |
| ------------ | ---------------------- | ----------- |
| `5`          | Velia                  | 13          |
| `32`         | Heidel                 | 13          |
| `52`         | Glish                  | 13          |
| `77`         | Calpheon City          | 13          |
| `88`         | Olvia                  | 13          |
| `107`        | Keplan                 | 13          |
| `120`        | Port Epheria           | 13          |
| `126`        | Trent                  | 13          |
| `182`        | Iliya Island           | 13          |
| `202`        | Altinova               | 13          |
| `218`        | Asparkan               | 13          |
| `221`        | Tarif                  | 13          |
| `229`        | Valencia City          | 13          |
| `601`        | Shakatu                | 13          |
| `605`        | Sand Grain Bazaar      | 13          |
| `619`        | Ancado Inner Harbor    | 13          |
| `693`        | Arehaza                | 13          |
| `706`        | Old Wisdom Tree        | 8           |
| `735`        | Grana                  | 8           |
| `873`        | Duvencrune             | 13          |
| `955`        | O'draxxia              | 12          |
| `1124`       | Eilton                 | 12          |
| `1210`       | Dalbeol Village        | 12          |
| `1219`       | Nampo's Moodle Village | 12          |
| `1246`       | Nopsae's Byeot County  | 12          |
| `1375`       | Muzgar                 | 13          |
| `1420`       | Yukjo Street           | 12          |
| `1424`       | Godu Village           | 12          |
| `1444`       | Bukpo                  | 12          |
| `1553`       | Hakinza Sanctuary      | 13          |
| `1733`       | Angavu Outpost         | 13; 2026-09-27 client only |

## Reference Rows

| Group | Selection ID | Selection Name | Worker ID | Worker Name    | Hire Cost |
| ----- | ------------ | -------------- | --------- | -------------- | --------- |
| 0     | `77`         | Calpheon City  | `7501`    | Naive Worker   | `1500`     |
| 0     | `77`         | Calpheon City  | `7502`    | Giant Worker   | `3500`     |
| 0     | `77`         | Calpheon City  | `7571`    | Artisan Giant Worker | `90000`    |
| 18    | `735`        | Grana          | `8001`    | Papu Worker    | `3500`     |
| 20    | `955`        | O'draxxia      | `8020`    | Dwarf Worker   | `3500`     |
| 21    | `1444`       | Bukpo          | `8047`    | Dokkebi Worker | `3500`     |

Group numbers are from the pre-2026-09-27 fixture; in the 2026-09-27 client every group after `0` moves down by one.

## Notes

- Observed file size is `6,076` bytes in the pre-2026-09-27 fixture, `6,288` in the 2026-09-27 client.
- There is no `PABR` magic; the file starts with the top-level group count.
- All `worker_id` values in this file exist in `plantworker.bss`.
- `unknown_04` and `unknown_0c` are invariant zero fields across all observed entries.
- Hire costs map to a small fixed set: `1500`, `3500`, `10000`, `30000`, and `90000`. In most towns the price rises with grade (Naive `1500`, base `3500`, Skilled `10000`, Professional `30000`, Artisan `90000`).
- In game the five grades are colored white (Naive), green (base, e.g. `Papu Worker`), blue (Skilled), yellow (Professional) and red (Artisan); this file stores only the worker ID, the grade comes from `plantworker.bss`.
- Old Wisdom Tree (`706`) prices its Papu and Fadus grades in reverse: Artisan `3500`, Professional `10000`, Skilled `30000`, base `90000`.
- Checked in game on 2026-09-28: in Grána (`735`) a base worker costs 3,500, a Skilled 10,000 and a Professional 30,000; in Old Wisdom Tree an Artisan costs 3,500; in O'draxxia (`955`) a base Dwarf Worker (`8020`) costs 3,500; in Heidel (`32`) a Naive worker costs 1,500, a base 3,500, a Skilled 10,000 and an Artisan Goblin Worker (`7572`) 90,000. All nine match the stored `hire_cost` of that row, covering every price level.

## In-Game Checks

### Old Wisdom Tree Grades After the Event

Needs NPC: [Mathieu](https://bdocodex.com/us/npc/45593/)

Needs zone: Old Wisdom Tree

Old Wisdom Tree (`706`) lists all four Papu and Fadus grades, but on 2026-09-28 only Artisan Papu and Fadus workers came up there (3,500 silver, several rolls), most likely because of an event. Once it ends, roll workers at Mathieu a few times. If base, Skilled and Professional workers come up again, the list is the whole story and the reverse prices hold: a base worker costs 90,000. If only Artisans come up, something outside this file limits the grades there.
