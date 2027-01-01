# `plantworkerselect.bss` Format

## Purpose

Worker selection table keyed by town/node LOC IDs. Each group lists workers that can appear for one town/node, each with the silver price to hire that worker there (`hire_cost`).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records                                 | Row bytes |
| ------ | -------------- | ----------------------- | ----- | --------------------------------------- | --------- |
| 2      | 3561 and later | `plantworkerselect.bss` | 7,058 | 31 Selection Group, 385 Selection Entry | 18        |
| 1      | 2783 to 3537   | `plantworkerselect.bss` | 6,288 | 385 Selection Entry, 31 Selection Group | 16        |

| Layout | File                    | Known           | Unknown         |
| ------ | ----------------------- | --------------- | --------------- |
| 2      | `plantworkerselect.bss` | 5,518 B (78.2%) | 1,540 B (21.8%) |
| 1      | `plantworkerselect.bss` | 4,748 B (75.5%) | 1,540 B (24.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `7a641a4e6214`  |
| 3561   | Layout 2 | `7a641a4e6214`  |
| 3537   | Layout 1 | `7a641a4e6214`  |
| 3483   | Layout 1 | `7a641a4e6214`  |
| 3482   | Layout 1 | `7a641a4e6214`  |
| 3474   | Layout 1 | `7a641a4e6214`  |
| 3473   | Layout 1 | `7a641a4e6214`  |
| 3464   | Layout 1 | `7a641a4e6214`  |
| 3458   | Layout 1 | `7a641a4e6214`  |
| 3454   | Layout 1 | `7a641a4e6214`  |
| 3444   | Layout 1 | `7a641a4e6214`  |
| 3435   | Layout 1 | `7a641a4e6214`  |
| 3426   | Layout 1 | `7a641a4e6214`  |
| 3418   | Layout 1 | `7a641a4e6214`  |
| 3412   | Layout 1 | `7a641a4e6214`  |
| 3402   | Layout 1 | `7a641a4e6214`  |
| 3396   | Layout 1 | `7a641a4e6214`  |
| 3387   | Layout 1 | `7a641a4e6214`  |
| 3381   | Layout 1 | `7a641a4e6214`  |
| 3373   | Layout 1 | `7a641a4e6214`  |
| 3364   | Layout 1 | `7a641a4e6214`  |
| 3356   | Layout 1 | `7a641a4e6214`  |
| 3349   | Layout 1 | `7a641a4e6214`  |
| 3342   | Layout 1 | `7a641a4e6214`  |
| 3335   | Layout 1 | `7a641a4e6214`  |
| 3326   | Layout 1 | `7a641a4e6214`  |
| 3321   | Layout 1 | `7a641a4e6214`  |
| 3314   | Layout 1 | `7a641a4e6214`  |
| 3303   | Layout 1 | `7a641a4e6214`  |
| 3302   | Layout 1 | `7a641a4e6214`  |
| 3293   | Layout 1 | `7a641a4e6214`  |
| 3283   | Layout 1 | `7a641a4e6214`  |
| 3275   | Layout 1 | `7a641a4e6214`  |
| 3267   | Layout 1 | `7a641a4e6214`  |
| 3258   | Layout 1 | `7a641a4e6214`  |
| 3251   | Layout 1 | `7a641a4e6214`  |
| 3242   | Layout 1 | `7a641a4e6214`  |
| 3235   | Layout 1 | `7a641a4e6214`  |
| 3229   | Layout 1 | `7a641a4e6214`  |
| 3212   | Layout 1 | `7a641a4e6214`  |
| 3203   | Layout 1 | `7a641a4e6214`  |
| 3193   | Layout 1 | `7a641a4e6214`  |
| 3186   | Layout 1 | `7a641a4e6214`  |
| 3177   | Layout 1 | `7a641a4e6214`  |
| 3169   | Layout 1 | `7a641a4e6214`  |
| 3158   | Layout 1 | `7a641a4e6214`  |
| 3151   | Layout 1 | `7a641a4e6214`  |
| 3144   | Layout 1 | `7a641a4e6214`  |
| 3133   | Layout 1 | `7a641a4e6214`  |
| 3125   | Layout 1 | `7a641a4e6214`  |
| 3118   | Layout 1 | `7a641a4e6214`  |
| 3111   | Layout 1 | `7a641a4e6214`  |
| 3103   | Layout 1 | `7a641a4e6214`  |
| 3095   | Layout 1 | `7a641a4e6214`  |
| 3086   | Layout 1 | `7a641a4e6214`  |
| 3072   | Layout 1 | `7a641a4e6214`  |
| 3062   | Layout 1 | `7a641a4e6214`  |
| 3052   | Layout 1 | `7a641a4e6214`  |
| 3045   | Layout 1 | `7a641a4e6214`  |
| 3037   | Layout 1 | `7a641a4e6214`  |
| 3030   | Layout 1 | `7a641a4e6214`  |
| 3021   | Layout 1 | `7a641a4e6214`  |
| 3012   | Layout 1 | `7a641a4e6214`  |
| 3002   | Layout 1 | `7a641a4e6214`  |
| 2995   | Layout 1 | `7a641a4e6214`  |
| 2987   | Layout 1 | `7a641a4e6214`  |
| 2978   | Layout 1 | `7a641a4e6214`  |
| 2970   | Layout 1 | `7a641a4e6214`  |
| 2959   | Layout 1 | `7a641a4e6214`  |
| 2951   | Layout 1 | `7a641a4e6214`  |
| 2942   | Layout 1 | `7a641a4e6214`  |
| 2935   | Layout 1 | `7a641a4e6214`  |
| 2932   | Layout 1 | `7a641a4e6214`  |
| 2923   | Layout 1 | `7a641a4e6214`  |
| 2919   | Layout 1 | `7a641a4e6214`  |
| 2907   | Layout 1 | `7a641a4e6214`  |
| 2900   | Layout 1 | `7a641a4e6214`  |
| 2891   | Layout 1 | `7a641a4e6214`  |
| 2882   | Layout 1 | `7a641a4e6214`  |
| 2872   | Layout 1 | `7a641a4e6214`  |
| 2863   | Layout 1 | `7a641a4e6214`  |
| 2855   | Layout 1 | `7a641a4e6214`  |
| 2849   | Layout 1 | `7a641a4e6214`  |
| 2844   | Layout 1 | `7a641a4e6214`  |
| 2834   | Layout 1 | `7a641a4e6214`  |
| 2825   | Layout 1 | `7a641a4e6214`  |
| 2819   | Layout 1 | `7a641a4e6214`  |
| 2811   | Layout 1 | `7a641a4e6214`  |
| 2803   | Layout 1 | `7a641a4e6214`  |
| 2794   | Layout 1 | `7a641a4e6214`  |
| 2783   | Layout 1 | `7a641a4e6214`  |
| 2774   | No file  | `7a641a4e6214`  |
| 2765   | No file  | `7a641a4e6214`  |
| 2756   | No file  | `7a641a4e6214`  |
| 2750   | No file  | `7a641a4e6214`  |
| 2743   | No file  | `7a641a4e6214`  |
| 2736   | No file  | `7a641a4e6214`  |
| 2726   | No file  | `7a641a4e6214`  |
| 2717   | No file  | `7a641a4e6214`  |
| 2709   | No file  | `7a641a4e6214`  |
| 2703   | No file  | `7a641a4e6214`  |
| 2695   | No file  | `7a641a4e6214`  |
| 2684   | No file  | `7a641a4e6214`  |
| 2672   | No file  | `7a641a4e6214`  |
| 2665   | No file  | `7a641a4e6214`  |
| 2657   | No file  | `7a641a4e6214`  |
| 2649   | No file  | `7a641a4e6214`  |
| 2644   | No file  | `7a641a4e6214`  |
| 2637   | No file  | `7a641a4e6214`  |
| 2629   | No file  | `7a641a4e6214`  |
| 2619   | No file  | `7a641a4e6214`  |
| 2612   | No file  | `7a641a4e6214`  |
| 2606   | No file  | `7a641a4e6214`  |
| 2602   | No file  | `7a641a4e6214`  |
| 2601   | No file  | `7a641a4e6214`  |
| 2592   | No file  | `7a641a4e6214`  |
| 2583   | No file  | `7a641a4e6214`  |
| 2575   | No file  | `7a641a4e6214`  |
| 2567   | No file  | `7a641a4e6214`  |
| 2560   | No file  | `7a641a4e6214`  |
| 2553   | No file  | `7a641a4e6214`  |
| 2545   | No file  | `7a641a4e6214`  |
| 2538   | No file  | `7a641a4e6214`  |
| 2529   | No file  | `7a641a4e6214`  |
| 2519   | No file  | `7a641a4e6214`  |
| 2513   | No file  | `7a641a4e6214`  |
| 2510   | No file  | `7a641a4e6214`  |
| 2507   | No file  | `7a641a4e6214`  |
| 2503   | No file  | `7a641a4e6214`  |
| 2498   | No file  | `7a641a4e6214`  |
| 2492   | No file  | `7a641a4e6214`  |
| 2487   | No file  | `7a641a4e6214`  |
| 2480   | No file  | `7a641a4e6214`  |
| 2474   | No file  | `7a641a4e6214`  |
| 2468   | No file  | `7a641a4e6214`  |
| 2460   | No file  | `7a641a4e6214`  |
| 2453   | No file  | `7a641a4e6214`  |
| 2444   | No file  | `7a641a4e6214`  |
| 2438   | No file  | `7a641a4e6214`  |
| 2434   | No file  | `7a641a4e6214`  |
| 2429   | No file  | `7a641a4e6214`  |
| 2421   | No file  | `7a641a4e6214`  |
| 2414   | No file  | `7a641a4e6214`  |
| 2407   | No file  | `7a641a4e6214`  |
| 2401   | No file  | `7a641a4e6214`  |
| 2397   | No file  | `7a641a4e6214`  |
| 2393   | No file  | `7a641a4e6214`  |
| 2384   | No file  | `7a641a4e6214`  |
| 2378   | No file  | `7a641a4e6214`  |
| 2372   | No file  | `7a641a4e6214`  |
| 2358   | No file  | `7a641a4e6214`  |
| 2352   | No file  | `7a641a4e6214`  |
| 2347   | No file  | `7a641a4e6214`  |
| 2343   | No file  | `7a641a4e6214`  |
| 2335   | No file  | `7a641a4e6214`  |
| 2327   | No file  | `7a641a4e6214`  |
| 2324   | No file  | `7a641a4e6214`  |
| 2319   | No file  | `7a641a4e6214`  |
| 2313   | No file  | `7a641a4e6214`  |
| 2308   | No file  | `7a641a4e6214`  |
| 2302   | No file  | `7a641a4e6214`  |
| 2295   | No file  | `7a641a4e6214`  |
| 2290   | No file  | `7a641a4e6214`  |
| 2284   | No file  | `7a641a4e6214`  |
| 2276   | No file  | `7a641a4e6214`  |
| 2269   | No file  | `7a641a4e6214`  |
| 2259   | No file  | `7a641a4e6214`  |
| 2250   | No file  | `7a641a4e6214`  |
| 2243   | No file  | `7a641a4e6214`  |
| 2235   | No file  | `7a641a4e6214`  |
| 2229   | No file  | `7a641a4e6214`  |
| 2224   | No file  | `7a641a4e6214`  |
| 2218   | No file  | `7a641a4e6214`  |
| 2215   | No file  | `7a641a4e6214`  |
| 2207   | No file  | `7a641a4e6214`  |
| 2203   | No file  | `7a641a4e6214`  |
| 2196   | No file  | `7a641a4e6214`  |
| 2192   | No file  | `7a641a4e6214`  |
| 2189   | No file  | `7a641a4e6214`  |
| 2183   | No file  | `7a641a4e6214`  |
| 2179   | No file  | `7a641a4e6214`  |
| 2171   | No file  | `7a641a4e6214`  |
| 2163   | No file  | `7a641a4e6214`  |
| 2156   | No file  | `7a641a4e6214`  |
| 2151   | No file  | `7a641a4e6214`  |
| 2147   | No file  | `7a641a4e6214`  |
| 2142   | No file  | `7a641a4e6214`  |
| 2138   | No file  | `7a641a4e6214`  |
| 2134   | No file  | `7a641a4e6214`  |
| 2130   | No file  | `7a641a4e6214`  |
| 2122   | No file  | `7a641a4e6214`  |
| 2107   | No file  | `7a641a4e6214`  |
| 2098   | No file  | `7a641a4e6214`  |
| 2089   | No file  | `7a641a4e6214`  |
| 2081   | No file  | `7a641a4e6214`  |
| 2073   | No file  | `7a641a4e6214`  |
| 2067   | No file  | `7a641a4e6214`  |
| 2063   | No file  | `7a641a4e6214`  |
| 2059   | No file  | `7a641a4e6214`  |
| 2052   | No file  | `7a641a4e6214`  |
| 2044   | No file  | `7a641a4e6214`  |
| 2039   | No file  | `7a641a4e6214`  |
| 2032   | No file  | `7a641a4e6214`  |
| 2025   | No file  | `7a641a4e6214`  |
| 2011   | No file  | `7a641a4e6214`  |
| 2005   | No file  | `7a641a4e6214`  |
| 2000   | No file  | `7a641a4e6214`  |
| 1996   | No file  | `7a641a4e6214`  |
| 1991   | No file  | `7a641a4e6214`  |
| 1985   | No file  | `7a641a4e6214`  |
| 1980   | No file  | `7a641a4e6214`  |
| 1969   | No file  | `7a641a4e6214`  |
| 1964   | No file  | `7a641a4e6214`  |
| 1958   | No file  | `7a641a4e6214`  |
| 1950   | No file  | `7a641a4e6214`  |
| 1945   | No file  | `7a641a4e6214`  |
| 1937   | No file  | `7a641a4e6214`  |
| 1933   | No file  | `7a641a4e6214`  |
| 1927   | No file  | `7a641a4e6214`  |
| 1921   | No file  | `7a641a4e6214`  |
| 1914   | No file  | `7a641a4e6214`  |
| 1908   | No file  | `7a641a4e6214`  |
| 1897   | No file  | `7a641a4e6214`  |
| 1892   | No file  | `7a641a4e6214`  |
| 1886   | No file  | `7a641a4e6214`  |
| 1881   | No file  | `7a641a4e6214`  |
| 1871   | No file  | `7a641a4e6214`  |
| 1866   | No file  | `7a641a4e6214`  |
| 1862   | No file  | `7a641a4e6214`  |
| 1854   | No file  | `7a641a4e6214`  |
| 1846   | No file  | `7a641a4e6214`  |
| 1838   | No file  | `7a641a4e6214`  |
| 1832   | No file  | `7a641a4e6214`  |
| 1826   | No file  | `7a641a4e6214`  |
| 1822   | No file  | `7a641a4e6214`  |
| 1818   | No file  | `7a641a4e6214`  |
| 1804   | No file  | `7a641a4e6214`  |
| 1794   | No file  | `7a641a4e6214`  |
| 1790   | No file  | `7a641a4e6214`  |
| 1784   | No file  | `7a641a4e6214`  |
| 1774   | No file  | `7a641a4e6214`  |
| 1771   | No file  | `7a641a4e6214`  |
| 1762   | No file  | `7a641a4e6214`  |
| 1759   | No file  | `7a641a4e6214`  |
| 1754   | No file  | `7a641a4e6214`  |
| 1749   | No file  | `7a641a4e6214`  |
| 1743   | No file  | `7a641a4e6214`  |
| 1737   | No file  | `7a641a4e6214`  |
| 1731   | No file  | `7a641a4e6214`  |
| 1725   | No file  | `7a641a4e6214`  |
| 1717   | No file  | `7a641a4e6214`  |
| 1710   | No file  | `7a641a4e6214`  |
| 1704   | No file  | `7a641a4e6214`  |
| 1698   | No file  | `7a641a4e6214`  |
| 1690   | No file  | `7a641a4e6214`  |
| 1685   | No file  | `7a641a4e6214`  |
| 1680   | No file  | `7a641a4e6214`  |
| 1674   | No file  | `7a641a4e6214`  |
| 1668   | No file  | `7a641a4e6214`  |
| 1659   | No file  | `7a641a4e6214`  |
| 1649   | No file  | `7a641a4e6214`  |
| 1642   | No file  | `7a641a4e6214`  |
| 1636   | No file  | `7a641a4e6214`  |
| 1628   | No file  | `7a641a4e6214`  |
| 1622   | No file  | `7a641a4e6214`  |
| 1614   | No file  | `7a641a4e6214`  |
| 1608   | No file  | `7a641a4e6214`  |
| 1602   | No file  | `7a641a4e6214`  |
| 1598   | No file  | `7a641a4e6214`  |
| 1594   | No file  | `7a641a4e6214`  |
| 1590   | No file  | `7a641a4e6214`  |
| 1587   | No file  | `7a641a4e6214`  |
| 1584   | No file  | `7a641a4e6214`  |
| 1579   | No file  | `7a641a4e6214`  |
| 1572   | No file  | `7a641a4e6214`  |
| 1565   | No file  | `7a641a4e6214`  |
| 1559   | No file  | `7a641a4e6214`  |
| 1554   | No file  | `7a641a4e6214`  |
| 1547   | No file  | `7a641a4e6214`  |
| 1537   | No file  | `7a641a4e6214`  |
| 1529   | No file  | `7a641a4e6214`  |
| 1524   | No file  | `7a641a4e6214`  |
| 1519   | No file  | `7a641a4e6214`  |
| 1509   | No file  | `7a641a4e6214`  |
| 1506   | No file  | `7a641a4e6214`  |
| 1504   | No file  | `7a641a4e6214`  |
| 1500   | No file  | `7a641a4e6214`  |
| 1493   | No file  | `7a641a4e6214`  |
| 1489   | No file  | `7a641a4e6214`  |
| 1485   | No file  | `7a641a4e6214`  |
| 1481   | No file  | `7a641a4e6214`  |
| 1474   | No file  | `7a641a4e6214`  |
| 1466   | No file  | `7a641a4e6214`  |
| 1462   | No file  | `7a641a4e6214`  |
| 1459   | No file  | `7a641a4e6214`  |
| 1453   | No file  | `7a641a4e6214`  |
| 1450   | No file  | `7a641a4e6214`  |
| 1445   | No file  | `7a641a4e6214`  |
| 1439   | No file  | `7a641a4e6214`  |
| 1433   | No file  | `7a641a4e6214`  |
| 1430   | No file  | `7a641a4e6214`  |
| 1426   | No file  | `7a641a4e6214`  |
| 1421   | No file  | `7a641a4e6214`  |
| 1417   | No file  | `7a641a4e6214`  |
| 1416   | No file  | `7a641a4e6214`  |
| 1409   | No file  | `7a641a4e6214`  |
| 1405   | No file  | `7a641a4e6214`  |
| 1401   | No file  | `7a641a4e6214`  |
| 1396   | No file  | `7a641a4e6214`  |
| 1391   | No file  | `7a641a4e6214`  |
| 1390   | No file  | `7a641a4e6214`  |
| 1386   | No file  | `7a641a4e6214`  |
| 1381   | No file  | `7a641a4e6214`  |
| 1379   | No file  | `7a641a4e6214`  |
| 1372   | No file  | `7a641a4e6214`  |
| 1366   | No file  | `7a641a4e6214`  |
| 1364   | No file  | `7a641a4e6214`  |
| 1363   | No file  | `7a641a4e6214`  |
| 1360   | No file  | `7a641a4e6214`  |
| 1358   | No file  | `7a641a4e6214`  |
| 1355   | No file  | `7a641a4e6214`  |
| 1351   | No file  | `7a641a4e6214`  |
| 1348   | No file  | `7a641a4e6214`  |
| 1346   | No file  | `7a641a4e6214`  |
| 1341   | No file  | `7a641a4e6214`  |
| 1340   | No file  | `7a641a4e6214`  |
| 1338   | No file  | `7a641a4e6214`  |
| 1335   | No file  | `7a641a4e6214`  |
| 1333   | No file  | `7a641a4e6214`  |
| 1329   | No file  | `7a641a4e6214`  |
| 1327   | No file  | `7a641a4e6214`  |
| 1324   | No file  | `7a641a4e6214`  |
| 1321   | No file  | `7a641a4e6214`  |
| 1319   | No file  | `7a641a4e6214`  |
| 1318   | No file  | `7a641a4e6214`  |
| 1316   | No file  | `7a641a4e6214`  |
| 1313   | No file  | `7a641a4e6214`  |
| 1311   | No file  | `7a641a4e6214`  |
| 1309   | No file  | `7a641a4e6214`  |
| 1304   | No file  | `7a641a4e6214`  |
| 1292   | No file  | `7a641a4e6214`  |
| 1286   | No file  | `7a641a4e6214`  |
| 1280   | No file  | `7a641a4e6214`  |
| 1276   | No file  | `7a641a4e6214`  |
| 1267   | No file  | `7a641a4e6214`  |
| 1261   | No file  | `7a641a4e6214`  |
| 1256   | No file  | `7a641a4e6214`  |
| 1250   | No file  | `7a641a4e6214`  |
| 1246   | No file  | `7a641a4e6214`  |
| 1239   | No file  | `7a641a4e6214`  |
| 1230   | No file  | `7a641a4e6214`  |
| 1226   | No file  | `7a641a4e6214`  |
| 1220   | No file  | `7a641a4e6214`  |
| 1217   | No file  | `7a641a4e6214`  |
| 1211   | No file  | `7a641a4e6214`  |
| 1210   | No file  | `7a641a4e6214`  |
| 1208   | No file  | `7a641a4e6214`  |
| 1203   | No file  | `7a641a4e6214`  |
| 1197   | No file  | `7a641a4e6214`  |
| 1194   | No file  | `7a641a4e6214`  |
| 1192   | No file  | `7a641a4e6214`  |
| 1187   | No file  | `7a641a4e6214`  |
| 1183   | No file  | `7a641a4e6214`  |
| 1177   | No file  | `7a641a4e6214`  |
| 1173   | No file  | `7a641a4e6214`  |
| 1167   | No file  | `7a641a4e6214`  |
| 1164   | No file  | `7a641a4e6214`  |
| 1156   | No file  | `7a641a4e6214`  |
| 1149   | No file  | `7a641a4e6214`  |
| 1144   | No file  | `7a641a4e6214`  |
| 1137   | No file  | `7a641a4e6214`  |
| 1132   | No file  | `7a641a4e6214`  |
| 1127   | No file  | `7a641a4e6214`  |
| 1122   | No file  | `7a641a4e6214`  |
| 1118   | No file  | `7a641a4e6214`  |
| 1114   | No file  | `7a641a4e6214`  |
| 1109   | No file  | `7a641a4e6214`  |
| 1102   | No file  | `7a641a4e6214`  |
| 1096   | No file  | `7a641a4e6214`  |
| 1088   | No file  | `7a641a4e6214`  |
| 1081   | No file  | `7a641a4e6214`  |
| 1076   | No file  | `7a641a4e6214`  |
| 1069   | No file  | `7a641a4e6214`  |
| 1064   | No file  | `7a641a4e6214`  |
| 1058   | No file  | `7a641a4e6214`  |
| 1051   | No file  | `7a641a4e6214`  |
| 1044   | No file  | `7a641a4e6214`  |
| 1036   | No file  | `7a641a4e6214`  |
| 1026   | No file  | `7a641a4e6214`  |
| 1016   | No file  | `7a641a4e6214`  |
| 1009   | No file  | `7a641a4e6214`  |
| 1005   | No file  | `7a641a4e6214`  |
| 1000   | No file  | `7a641a4e6214`  |
| 998    | No file  | `7a641a4e6214`  |
| 990    | No file  | `7a641a4e6214`  |
| 979    | No file  | `7a641a4e6214`  |
| 972    | No file  | `7a641a4e6214`  |
| 963    | No file  | `7a641a4e6214`  |
| 955    | No file  | `7a641a4e6214`  |
| 946    | No file  | `7a641a4e6214`  |
| 938    | No file  | `7a641a4e6214`  |
| 927    | No file  | `7a641a4e6214`  |
| 911    | No file  | `7a641a4e6214`  |
| 904    | No file  | `7a641a4e6214`  |
| 899    | No file  | `7a641a4e6214`  |
| 894    | No file  | `7a641a4e6214`  |
| 885    | No file  | `7a641a4e6214`  |
| 879    | No file  | `7a641a4e6214`  |
| 872    | No file  | `7a641a4e6214`  |
| 864    | No file  | `7a641a4e6214`  |
| 855    | No file  | `7a641a4e6214`  |
| 853    | No file  | `7a641a4e6214`  |
| 845    | No file  | `7a641a4e6214`  |
| 837    | No file  | `7a641a4e6214`  |
| 829    | No file  | `7a641a4e6214`  |
| 822    | No file  | `7a641a4e6214`  |
| 814    | No file  | `7a641a4e6214`  |
| 805    | No file  | `7a641a4e6214`  |
| 794    | No file  | `7a641a4e6214`  |
| 787    | No file  | `7a641a4e6214`  |
| 780    | No file  | `7a641a4e6214`  |
| 771    | No file  | `7a641a4e6214`  |
| 760    | No file  | `7a641a4e6214`  |
| 748    | No file  | `7a641a4e6214`  |
| 741    | No file  | `7a641a4e6214`  |
| 736    | No file  | `7a641a4e6214`  |
| 731    | No file  | `7a641a4e6214`  |
| 723    | No file  | `7a641a4e6214`  |
| 711    | No file  | `7a641a4e6214`  |
| 707    | No file  | `7a641a4e6214`  |
| 697    | No file  | `7a641a4e6214`  |
| 689    | No file  | `7a641a4e6214`  |
| 683    | No file  | `7a641a4e6214`  |
| 678    | No file  | `7a641a4e6214`  |
| 670    | No file  | `7a641a4e6214`  |
| 661    | No file  | `7a641a4e6214`  |
| 656    | No file  | `7a641a4e6214`  |
| 652    | No file  | `7a641a4e6214`  |
| 643    | No file  | `7a641a4e6214`  |
| 637    | No file  | `7a641a4e6214`  |
| 630    | No file  | `7a641a4e6214`  |
| 627    | No file  | `7a641a4e6214`  |
| 621    | No file  | `7a641a4e6214`  |
| 617    | No file  | `7a641a4e6214`  |
| 615    | No file  | `7a641a4e6214`  |
| 606    | No file  | `7a641a4e6214`  |
| 599    | No file  | `7a641a4e6214`  |
| 592    | No file  | `7a641a4e6214`  |
| 586    | No file  | `7a641a4e6214`  |
| 577    | No file  | `7a641a4e6214`  |
| 569    | No file  | `7a641a4e6214`  |
| 561    | No file  | `7a641a4e6214`  |
| 554    | No file  | `7a641a4e6214`  |
| 542    | No file  | `7a641a4e6214`  |
| 532    | No file  | `7a641a4e6214`  |
| 531    | No file  | `7a641a4e6214`  |
| 526    | No file  | `7a641a4e6214`  |
| 521    | No file  | `7a641a4e6214`  |
| 517    | No file  | `7a641a4e6214`  |
| 510    | No file  | `7a641a4e6214`  |
| 508    | No file  | `7a641a4e6214`  |
| 504    | No file  | `7a641a4e6214`  |
| 497    | No file  | `7a641a4e6214`  |
| 491    | No file  | `7a641a4e6214`  |
| 485    | No file  | `7a641a4e6214`  |
| 478    | No file  | `7a641a4e6214`  |
| 472    | No file  | `7a641a4e6214`  |
| 466    | No file  | `7a641a4e6214`  |
| 457    | No file  | `7a641a4e6214`  |
| 452    | No file  | `7a641a4e6214`  |
| 449    | No file  | `7a641a4e6214`  |
| 435    | No file  | `7a641a4e6214`  |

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
| `+0x0A` | i64  | hire_cost    | Hire price in silver. Observed `1500`, `3500`, `10000`, `30000`, `90000`, see Field Names |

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
| `+0x08` | i64  | hire_cost | |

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

## Field Names

`hire_cost` is 8 bytes wide. The worker hiring window
([`panel_window_workerrandomselect_all_2.luac`](../lua/panel_window_workerrandomselect_all_2_luac.md))
gets an entry by region and character key through
`ToClient_GetPlantWorkerSelectStaticStatus` and compares its `getPrice()` with
the 64-bit silver of the player. The call first ships on client 2783, the first
client with this file. Earlier versions of this doc read the high half as a
field of its own, `unknown_0c`.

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
- `unknown_04` is `0` on every entry of the 90 clients checked from 2783 to 3561.
- Hire costs map to a small fixed set: `1500`, `3500`, `10000`, `30000`, and `90000`. In most towns the price rises with grade (Naive `1500`, base `3500`, Skilled `10000`, Professional `30000`, Artisan `90000`).
- In game the five grades are colored white (Naive), green (base, e.g. `Papu Worker`), blue (Skilled), yellow (Professional) and red (Artisan); this file stores only the worker ID, the grade comes from `plantworker.bss`.
- Old Wisdom Tree (`706`) prices its Papu and Fadus grades in reverse: Artisan `3500`, Professional `10000`, Skilled `30000`, base `90000`.
- Checked in game on 2026-09-28: in Grána (`735`) a base worker costs 3,500, a Skilled 10,000 and a Professional 30,000; in Old Wisdom Tree an Artisan costs 3,500; in O'draxxia (`955`) a base Dwarf Worker (`8020`) costs 3,500; in Heidel (`32`) a Naive worker costs 1,500, a base 3,500, a Skilled 10,000 and an Artisan Goblin Worker (`7572`) 90,000. All nine match the stored `hire_cost` of that row, covering every price level.

## In-Game Checks

### Old Wisdom Tree Grades After the Event

Needs NPC: [Mathieu](https://bdocodex.com/us/npc/45593/)

Needs zone: Old Wisdom Tree

Old Wisdom Tree (`706`) lists all four Papu and Fadus grades, but on 2026-09-28 only Artisan Papu and Fadus workers came up there (3,500 silver, several rolls), most likely because of an event. Once it ends, roll workers at Mathieu a few times. If base, Skilled and Professional workers come up again, the list is the whole story and the reverse prices hold: a base worker costs 90,000. If only Artisans come up, something outside this file limits the grades there.
