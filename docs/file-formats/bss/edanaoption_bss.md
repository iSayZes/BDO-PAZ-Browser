# `edanaoption.bss` Format

## Purpose

Settings of Hadum's Realm, the field a character opens to summon monsters for
Combat and Skill EXP: the daily and contract point limits, and the number,
spacing, AP increase and level condition of the summon. One record of single
values, the same on clients 1164 to 2575. The file is gone from client 2583.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------- | ----- | -------------- | --------- |
| 2      | 1164 and later | `edanaoption.bss` | 44    | 1 String Table | 4         |
| 1      | 1144 to 1156   | `edanaoption.bss` | 48    | 1 String Table | 4         |

| Layout | File              | Known         | Unknown     |
| ------ | ----------------- | ------------- | ----------- |
| 2      | `edanaoption.bss` | 44 B (100.0%) | 0 B (0.0%)  |
| 1      | `edanaoption.bss` | 40 B (83.3%)  | 8 B (16.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `79b8e02a58b4`  |
| 3561   | No file  | `79b8e02a58b4`  |
| 3537   | No file  | `79b8e02a58b4`  |
| 3483   | No file  | `79b8e02a58b4`  |
| 3482   | No file  | `79b8e02a58b4`  |
| 3474   | No file  | `79b8e02a58b4`  |
| 3473   | No file  | `79b8e02a58b4`  |
| 3464   | No file  | `79b8e02a58b4`  |
| 3458   | No file  | `79b8e02a58b4`  |
| 3454   | No file  | `79b8e02a58b4`  |
| 3444   | No file  | `79b8e02a58b4`  |
| 3435   | No file  | `79b8e02a58b4`  |
| 3426   | No file  | `79b8e02a58b4`  |
| 3418   | No file  | `79b8e02a58b4`  |
| 3412   | No file  | `79b8e02a58b4`  |
| 3402   | No file  | `79b8e02a58b4`  |
| 3396   | No file  | `79b8e02a58b4`  |
| 3387   | No file  | `79b8e02a58b4`  |
| 3381   | No file  | `79b8e02a58b4`  |
| 3373   | No file  | `79b8e02a58b4`  |
| 3364   | No file  | `79b8e02a58b4`  |
| 3356   | No file  | `79b8e02a58b4`  |
| 3349   | No file  | `79b8e02a58b4`  |
| 3342   | No file  | `79b8e02a58b4`  |
| 3335   | No file  | `79b8e02a58b4`  |
| 3326   | No file  | `79b8e02a58b4`  |
| 3321   | No file  | `79b8e02a58b4`  |
| 3314   | No file  | `79b8e02a58b4`  |
| 3303   | No file  | `79b8e02a58b4`  |
| 3302   | No file  | `79b8e02a58b4`  |
| 3293   | No file  | `79b8e02a58b4`  |
| 3283   | No file  | `79b8e02a58b4`  |
| 3275   | No file  | `79b8e02a58b4`  |
| 3267   | No file  | `79b8e02a58b4`  |
| 3258   | No file  | `79b8e02a58b4`  |
| 3251   | No file  | `79b8e02a58b4`  |
| 3242   | No file  | `79b8e02a58b4`  |
| 3235   | No file  | `79b8e02a58b4`  |
| 3229   | No file  | `79b8e02a58b4`  |
| 3212   | No file  | `79b8e02a58b4`  |
| 3203   | No file  | `79b8e02a58b4`  |
| 3193   | No file  | `79b8e02a58b4`  |
| 3186   | No file  | `79b8e02a58b4`  |
| 3177   | No file  | `79b8e02a58b4`  |
| 3169   | No file  | `79b8e02a58b4`  |
| 3158   | No file  | `79b8e02a58b4`  |
| 3151   | No file  | `79b8e02a58b4`  |
| 3144   | No file  | `79b8e02a58b4`  |
| 3133   | No file  | `79b8e02a58b4`  |
| 3125   | No file  | `79b8e02a58b4`  |
| 3118   | No file  | `79b8e02a58b4`  |
| 3111   | No file  | `79b8e02a58b4`  |
| 3103   | No file  | `79b8e02a58b4`  |
| 3095   | No file  | `79b8e02a58b4`  |
| 3086   | No file  | `79b8e02a58b4`  |
| 3072   | No file  | `79b8e02a58b4`  |
| 3062   | No file  | `79b8e02a58b4`  |
| 3052   | No file  | `79b8e02a58b4`  |
| 3045   | No file  | `79b8e02a58b4`  |
| 3037   | No file  | `79b8e02a58b4`  |
| 3030   | No file  | `79b8e02a58b4`  |
| 3021   | No file  | `79b8e02a58b4`  |
| 3012   | No file  | `79b8e02a58b4`  |
| 3002   | No file  | `79b8e02a58b4`  |
| 2995   | No file  | `79b8e02a58b4`  |
| 2987   | No file  | `79b8e02a58b4`  |
| 2978   | No file  | `79b8e02a58b4`  |
| 2970   | No file  | `79b8e02a58b4`  |
| 2959   | No file  | `79b8e02a58b4`  |
| 2951   | No file  | `79b8e02a58b4`  |
| 2942   | No file  | `79b8e02a58b4`  |
| 2935   | No file  | `79b8e02a58b4`  |
| 2932   | No file  | `79b8e02a58b4`  |
| 2923   | No file  | `79b8e02a58b4`  |
| 2919   | No file  | `79b8e02a58b4`  |
| 2907   | No file  | `79b8e02a58b4`  |
| 2900   | No file  | `79b8e02a58b4`  |
| 2891   | No file  | `79b8e02a58b4`  |
| 2882   | No file  | `79b8e02a58b4`  |
| 2872   | No file  | `79b8e02a58b4`  |
| 2863   | No file  | `79b8e02a58b4`  |
| 2855   | No file  | `79b8e02a58b4`  |
| 2849   | No file  | `79b8e02a58b4`  |
| 2844   | No file  | `79b8e02a58b4`  |
| 2834   | No file  | `79b8e02a58b4`  |
| 2825   | No file  | `79b8e02a58b4`  |
| 2819   | No file  | `79b8e02a58b4`  |
| 2811   | No file  | `79b8e02a58b4`  |
| 2803   | No file  | `79b8e02a58b4`  |
| 2794   | No file  | `79b8e02a58b4`  |
| 2783   | No file  | `79b8e02a58b4`  |
| 2774   | No file  | `79b8e02a58b4`  |
| 2765   | No file  | `79b8e02a58b4`  |
| 2756   | No file  | `79b8e02a58b4`  |
| 2750   | No file  | `79b8e02a58b4`  |
| 2743   | No file  | `79b8e02a58b4`  |
| 2736   | No file  | `79b8e02a58b4`  |
| 2726   | No file  | `79b8e02a58b4`  |
| 2717   | No file  | `79b8e02a58b4`  |
| 2709   | No file  | `79b8e02a58b4`  |
| 2703   | No file  | `79b8e02a58b4`  |
| 2695   | No file  | `79b8e02a58b4`  |
| 2684   | No file  | `79b8e02a58b4`  |
| 2672   | No file  | `79b8e02a58b4`  |
| 2665   | No file  | `79b8e02a58b4`  |
| 2657   | No file  | `79b8e02a58b4`  |
| 2649   | No file  | `79b8e02a58b4`  |
| 2644   | No file  | `79b8e02a58b4`  |
| 2637   | No file  | `79b8e02a58b4`  |
| 2629   | No file  | `79b8e02a58b4`  |
| 2619   | No file  | `79b8e02a58b4`  |
| 2612   | No file  | `79b8e02a58b4`  |
| 2606   | No file  | `79b8e02a58b4`  |
| 2602   | No file  | `79b8e02a58b4`  |
| 2601   | No file  | `79b8e02a58b4`  |
| 2592   | No file  | `79b8e02a58b4`  |
| 2583   | No file  | `79b8e02a58b4`  |
| 2575   | Layout 2 | `79b8e02a58b4`  |
| 2567   | Layout 2 | `79b8e02a58b4`  |
| 2560   | Layout 2 | `79b8e02a58b4`  |
| 2553   | Layout 2 | `79b8e02a58b4`  |
| 2545   | Layout 2 | `79b8e02a58b4`  |
| 2538   | Layout 2 | `79b8e02a58b4`  |
| 2529   | Layout 2 | `79b8e02a58b4`  |
| 2519   | Layout 2 | `79b8e02a58b4`  |
| 2513   | Layout 2 | `79b8e02a58b4`  |
| 2510   | Layout 2 | `79b8e02a58b4`  |
| 2507   | Layout 2 | `79b8e02a58b4`  |
| 2503   | Layout 2 | `79b8e02a58b4`  |
| 2498   | Layout 2 | `79b8e02a58b4`  |
| 2492   | Layout 2 | `79b8e02a58b4`  |
| 2487   | Layout 2 | `79b8e02a58b4`  |
| 2480   | Layout 2 | `79b8e02a58b4`  |
| 2474   | Layout 2 | `79b8e02a58b4`  |
| 2468   | Layout 2 | `79b8e02a58b4`  |
| 2460   | Layout 2 | `79b8e02a58b4`  |
| 2453   | Layout 2 | `79b8e02a58b4`  |
| 2444   | Layout 2 | `79b8e02a58b4`  |
| 2438   | Layout 2 | `79b8e02a58b4`  |
| 2434   | Layout 2 | `79b8e02a58b4`  |
| 2429   | Layout 2 | `79b8e02a58b4`  |
| 2421   | Layout 2 | `79b8e02a58b4`  |
| 2414   | Layout 2 | `79b8e02a58b4`  |
| 2407   | Layout 2 | `79b8e02a58b4`  |
| 2401   | Layout 2 | `79b8e02a58b4`  |
| 2397   | Layout 2 | `79b8e02a58b4`  |
| 2393   | Layout 2 | `79b8e02a58b4`  |
| 2384   | Layout 2 | `79b8e02a58b4`  |
| 2378   | Layout 2 | `79b8e02a58b4`  |
| 2372   | Layout 2 | `79b8e02a58b4`  |
| 2358   | Layout 2 | `79b8e02a58b4`  |
| 2352   | Layout 2 | `79b8e02a58b4`  |
| 2347   | Layout 2 | `79b8e02a58b4`  |
| 2343   | Layout 2 | `79b8e02a58b4`  |
| 2335   | Layout 2 | `79b8e02a58b4`  |
| 2327   | Layout 2 | `79b8e02a58b4`  |
| 2324   | Layout 2 | `79b8e02a58b4`  |
| 2319   | Layout 2 | `79b8e02a58b4`  |
| 2313   | Layout 2 | `79b8e02a58b4`  |
| 2308   | Layout 2 | `79b8e02a58b4`  |
| 2302   | Layout 2 | `79b8e02a58b4`  |
| 2295   | Layout 2 | `79b8e02a58b4`  |
| 2290   | Layout 2 | `79b8e02a58b4`  |
| 2284   | Layout 2 | `79b8e02a58b4`  |
| 2276   | Layout 2 | `79b8e02a58b4`  |
| 2269   | Layout 2 | `79b8e02a58b4`  |
| 2259   | Layout 2 | `79b8e02a58b4`  |
| 2250   | Layout 2 | `79b8e02a58b4`  |
| 2243   | Layout 2 | `79b8e02a58b4`  |
| 2235   | Layout 2 | `79b8e02a58b4`  |
| 2229   | Layout 2 | `79b8e02a58b4`  |
| 2224   | Layout 2 | `79b8e02a58b4`  |
| 2218   | Layout 2 | `79b8e02a58b4`  |
| 2215   | Layout 2 | `79b8e02a58b4`  |
| 2207   | Layout 2 | `79b8e02a58b4`  |
| 2203   | Layout 2 | `79b8e02a58b4`  |
| 2196   | Layout 2 | `79b8e02a58b4`  |
| 2192   | Layout 2 | `79b8e02a58b4`  |
| 2189   | Layout 2 | `79b8e02a58b4`  |
| 2183   | Layout 2 | `79b8e02a58b4`  |
| 2179   | Layout 2 | `79b8e02a58b4`  |
| 2171   | Layout 2 | `79b8e02a58b4`  |
| 2163   | Layout 2 | `79b8e02a58b4`  |
| 2156   | Layout 2 | `79b8e02a58b4`  |
| 2151   | Layout 2 | `79b8e02a58b4`  |
| 2147   | Layout 2 | `79b8e02a58b4`  |
| 2142   | Layout 2 | `79b8e02a58b4`  |
| 2138   | Layout 2 | `79b8e02a58b4`  |
| 2134   | Layout 2 | `79b8e02a58b4`  |
| 2130   | Layout 2 | `79b8e02a58b4`  |
| 2122   | Layout 2 | `79b8e02a58b4`  |
| 2107   | Layout 2 | `79b8e02a58b4`  |
| 2098   | Layout 2 | `79b8e02a58b4`  |
| 2089   | Layout 2 | `79b8e02a58b4`  |
| 2081   | Layout 2 | `79b8e02a58b4`  |
| 2073   | Layout 2 | `79b8e02a58b4`  |
| 2067   | Layout 2 | `79b8e02a58b4`  |
| 2063   | Layout 2 | `79b8e02a58b4`  |
| 2059   | Layout 2 | `79b8e02a58b4`  |
| 2052   | Layout 2 | `79b8e02a58b4`  |
| 2044   | Layout 2 | `79b8e02a58b4`  |
| 2039   | Layout 2 | `79b8e02a58b4`  |
| 2032   | Layout 2 | `79b8e02a58b4`  |
| 2025   | Layout 2 | `79b8e02a58b4`  |
| 2011   | Layout 2 | `79b8e02a58b4`  |
| 2005   | Layout 2 | `79b8e02a58b4`  |
| 2000   | Layout 2 | `79b8e02a58b4`  |
| 1996   | Layout 2 | `79b8e02a58b4`  |
| 1991   | Layout 2 | `79b8e02a58b4`  |
| 1985   | Layout 2 | `79b8e02a58b4`  |
| 1980   | Layout 2 | `79b8e02a58b4`  |
| 1969   | Layout 2 | `79b8e02a58b4`  |
| 1964   | Layout 2 | `79b8e02a58b4`  |
| 1958   | Layout 2 | `79b8e02a58b4`  |
| 1950   | Layout 2 | `79b8e02a58b4`  |
| 1945   | Layout 2 | `79b8e02a58b4`  |
| 1937   | Layout 2 | `79b8e02a58b4`  |
| 1933   | Layout 2 | `79b8e02a58b4`  |
| 1927   | Layout 2 | `79b8e02a58b4`  |
| 1921   | Layout 2 | `79b8e02a58b4`  |
| 1914   | Layout 2 | `79b8e02a58b4`  |
| 1908   | Layout 2 | `79b8e02a58b4`  |
| 1897   | Layout 2 | `79b8e02a58b4`  |
| 1892   | Layout 2 | `79b8e02a58b4`  |
| 1886   | Layout 2 | `79b8e02a58b4`  |
| 1881   | Layout 2 | `79b8e02a58b4`  |
| 1871   | Layout 2 | `79b8e02a58b4`  |
| 1866   | Layout 2 | `79b8e02a58b4`  |
| 1862   | Layout 2 | `79b8e02a58b4`  |
| 1854   | Layout 2 | `79b8e02a58b4`  |
| 1846   | Layout 2 | `79b8e02a58b4`  |
| 1838   | Layout 2 | `79b8e02a58b4`  |
| 1832   | Layout 2 | `79b8e02a58b4`  |
| 1826   | Layout 2 | `79b8e02a58b4`  |
| 1822   | Layout 2 | `79b8e02a58b4`  |
| 1818   | Layout 2 | `79b8e02a58b4`  |
| 1804   | Layout 2 | `79b8e02a58b4`  |
| 1794   | Layout 2 | `79b8e02a58b4`  |
| 1790   | Layout 2 | `79b8e02a58b4`  |
| 1784   | Layout 2 | `79b8e02a58b4`  |
| 1774   | Layout 2 | `79b8e02a58b4`  |
| 1771   | Layout 2 | `79b8e02a58b4`  |
| 1762   | Layout 2 | `79b8e02a58b4`  |
| 1759   | Layout 2 | `79b8e02a58b4`  |
| 1754   | Layout 2 | `79b8e02a58b4`  |
| 1749   | Layout 2 | `79b8e02a58b4`  |
| 1743   | Layout 2 | `79b8e02a58b4`  |
| 1737   | Layout 2 | `79b8e02a58b4`  |
| 1731   | Layout 2 | `79b8e02a58b4`  |
| 1725   | Layout 2 | `79b8e02a58b4`  |
| 1717   | Layout 2 | `79b8e02a58b4`  |
| 1710   | Layout 2 | `79b8e02a58b4`  |
| 1704   | Layout 2 | `79b8e02a58b4`  |
| 1698   | Layout 2 | `79b8e02a58b4`  |
| 1690   | Layout 2 | `79b8e02a58b4`  |
| 1685   | Layout 2 | `79b8e02a58b4`  |
| 1680   | Layout 2 | `79b8e02a58b4`  |
| 1674   | Layout 2 | `79b8e02a58b4`  |
| 1668   | Layout 2 | `79b8e02a58b4`  |
| 1659   | Layout 2 | `79b8e02a58b4`  |
| 1649   | Layout 2 | `79b8e02a58b4`  |
| 1642   | Layout 2 | `79b8e02a58b4`  |
| 1636   | Layout 2 | `79b8e02a58b4`  |
| 1628   | Layout 2 | `79b8e02a58b4`  |
| 1622   | Layout 2 | `79b8e02a58b4`  |
| 1614   | Layout 2 | `79b8e02a58b4`  |
| 1608   | Layout 2 | `79b8e02a58b4`  |
| 1602   | Layout 2 | `79b8e02a58b4`  |
| 1598   | Layout 2 | `79b8e02a58b4`  |
| 1594   | Layout 2 | `79b8e02a58b4`  |
| 1590   | Layout 2 | `79b8e02a58b4`  |
| 1587   | Layout 2 | `79b8e02a58b4`  |
| 1584   | Layout 2 | `79b8e02a58b4`  |
| 1579   | Layout 2 | `79b8e02a58b4`  |
| 1572   | Layout 2 | `79b8e02a58b4`  |
| 1565   | Layout 2 | `79b8e02a58b4`  |
| 1559   | Layout 2 | `79b8e02a58b4`  |
| 1554   | Layout 2 | `79b8e02a58b4`  |
| 1547   | Layout 2 | `79b8e02a58b4`  |
| 1537   | Layout 2 | `79b8e02a58b4`  |
| 1529   | Layout 2 | `79b8e02a58b4`  |
| 1524   | Layout 2 | `79b8e02a58b4`  |
| 1519   | Layout 2 | `79b8e02a58b4`  |
| 1509   | Layout 2 | `79b8e02a58b4`  |
| 1506   | Layout 2 | `79b8e02a58b4`  |
| 1504   | Layout 2 | `79b8e02a58b4`  |
| 1500   | Layout 2 | `79b8e02a58b4`  |
| 1493   | Layout 2 | `79b8e02a58b4`  |
| 1489   | Layout 2 | `79b8e02a58b4`  |
| 1485   | Layout 2 | `79b8e02a58b4`  |
| 1481   | Layout 2 | `79b8e02a58b4`  |
| 1474   | Layout 2 | `79b8e02a58b4`  |
| 1466   | Layout 2 | `79b8e02a58b4`  |
| 1462   | Layout 2 | `79b8e02a58b4`  |
| 1459   | Layout 2 | `79b8e02a58b4`  |
| 1453   | Layout 2 | `79b8e02a58b4`  |
| 1450   | Layout 2 | `79b8e02a58b4`  |
| 1445   | Layout 2 | `79b8e02a58b4`  |
| 1439   | Layout 2 | `79b8e02a58b4`  |
| 1433   | Layout 2 | `79b8e02a58b4`  |
| 1430   | Layout 2 | `79b8e02a58b4`  |
| 1426   | Layout 2 | `79b8e02a58b4`  |
| 1421   | Layout 2 | `79b8e02a58b4`  |
| 1417   | Layout 2 | `79b8e02a58b4`  |
| 1416   | Layout 2 | `79b8e02a58b4`  |
| 1409   | Layout 2 | `79b8e02a58b4`  |
| 1405   | Layout 2 | `79b8e02a58b4`  |
| 1401   | Layout 2 | `79b8e02a58b4`  |
| 1396   | Layout 2 | `79b8e02a58b4`  |
| 1391   | Layout 2 | `79b8e02a58b4`  |
| 1390   | Layout 2 | `79b8e02a58b4`  |
| 1386   | Layout 2 | `79b8e02a58b4`  |
| 1381   | Layout 2 | `79b8e02a58b4`  |
| 1379   | Layout 2 | `79b8e02a58b4`  |
| 1372   | Layout 2 | `79b8e02a58b4`  |
| 1366   | Layout 2 | `79b8e02a58b4`  |
| 1364   | Layout 2 | `79b8e02a58b4`  |
| 1363   | Layout 2 | `79b8e02a58b4`  |
| 1360   | Layout 2 | `79b8e02a58b4`  |
| 1358   | Layout 2 | `79b8e02a58b4`  |
| 1355   | Layout 2 | `79b8e02a58b4`  |
| 1351   | Layout 2 | `79b8e02a58b4`  |
| 1348   | Layout 2 | `79b8e02a58b4`  |
| 1346   | Layout 2 | `79b8e02a58b4`  |
| 1341   | Layout 2 | `79b8e02a58b4`  |
| 1340   | Layout 2 | `79b8e02a58b4`  |
| 1338   | Layout 2 | `79b8e02a58b4`  |
| 1335   | Layout 2 | `79b8e02a58b4`  |
| 1333   | Layout 2 | `79b8e02a58b4`  |
| 1329   | Layout 2 | `79b8e02a58b4`  |
| 1327   | Layout 2 | `79b8e02a58b4`  |
| 1324   | Layout 2 | `79b8e02a58b4`  |
| 1321   | Layout 2 | `79b8e02a58b4`  |
| 1319   | Layout 2 | `79b8e02a58b4`  |
| 1318   | Layout 2 | `79b8e02a58b4`  |
| 1316   | Layout 2 | `79b8e02a58b4`  |
| 1313   | Layout 2 | `79b8e02a58b4`  |
| 1311   | Layout 2 | `79b8e02a58b4`  |
| 1309   | Layout 2 | `79b8e02a58b4`  |
| 1304   | Layout 2 | `79b8e02a58b4`  |
| 1292   | Layout 2 | `79b8e02a58b4`  |
| 1286   | Layout 2 | `79b8e02a58b4`  |
| 1280   | Layout 2 | `79b8e02a58b4`  |
| 1276   | Layout 2 | `79b8e02a58b4`  |
| 1267   | Layout 2 | `79b8e02a58b4`  |
| 1261   | Layout 2 | `79b8e02a58b4`  |
| 1256   | Layout 2 | `79b8e02a58b4`  |
| 1250   | Layout 2 | `79b8e02a58b4`  |
| 1246   | Layout 2 | `79b8e02a58b4`  |
| 1239   | Layout 2 | `79b8e02a58b4`  |
| 1230   | Layout 2 | `79b8e02a58b4`  |
| 1226   | Layout 2 | `79b8e02a58b4`  |
| 1220   | Layout 2 | `79b8e02a58b4`  |
| 1217   | Layout 2 | `79b8e02a58b4`  |
| 1211   | Layout 2 | `79b8e02a58b4`  |
| 1210   | Layout 2 | `79b8e02a58b4`  |
| 1208   | Layout 2 | `79b8e02a58b4`  |
| 1203   | Layout 2 | `79b8e02a58b4`  |
| 1197   | Layout 2 | `79b8e02a58b4`  |
| 1194   | Layout 2 | `79b8e02a58b4`  |
| 1192   | Layout 2 | `79b8e02a58b4`  |
| 1187   | Layout 2 | `79b8e02a58b4`  |
| 1183   | Layout 2 | `79b8e02a58b4`  |
| 1177   | Layout 2 | `79b8e02a58b4`  |
| 1173   | Layout 2 | `79b8e02a58b4`  |
| 1167   | Layout 2 | `79b8e02a58b4`  |
| 1164   | Layout 2 | `79b8e02a58b4`  |
| 1156   | Layout 1 | `79b8e02a58b4`  |
| 1149   | Layout 1 | `79b8e02a58b4`  |
| 1144   | Layout 1 | `79b8e02a58b4`  |
| 1137   | No file  | `79b8e02a58b4`  |
| 1132   | No file  | `79b8e02a58b4`  |
| 1127   | No file  | `79b8e02a58b4`  |
| 1122   | No file  | `79b8e02a58b4`  |
| 1118   | No file  | `79b8e02a58b4`  |
| 1114   | No file  | `79b8e02a58b4`  |
| 1109   | No file  | `79b8e02a58b4`  |
| 1102   | No file  | `79b8e02a58b4`  |
| 1096   | No file  | `79b8e02a58b4`  |
| 1088   | No file  | `79b8e02a58b4`  |
| 1081   | No file  | `79b8e02a58b4`  |
| 1076   | No file  | `79b8e02a58b4`  |
| 1069   | No file  | `79b8e02a58b4`  |
| 1064   | No file  | `79b8e02a58b4`  |
| 1058   | No file  | `79b8e02a58b4`  |
| 1051   | No file  | `79b8e02a58b4`  |
| 1044   | No file  | `79b8e02a58b4`  |
| 1036   | No file  | `79b8e02a58b4`  |
| 1026   | No file  | `79b8e02a58b4`  |
| 1016   | No file  | `79b8e02a58b4`  |
| 1009   | No file  | `79b8e02a58b4`  |
| 1005   | No file  | `79b8e02a58b4`  |
| 1000   | No file  | `79b8e02a58b4`  |
| 998    | No file  | `79b8e02a58b4`  |
| 990    | No file  | `79b8e02a58b4`  |
| 979    | No file  | `79b8e02a58b4`  |
| 972    | No file  | `79b8e02a58b4`  |
| 963    | No file  | `79b8e02a58b4`  |
| 955    | No file  | `79b8e02a58b4`  |
| 946    | No file  | `79b8e02a58b4`  |
| 938    | No file  | `79b8e02a58b4`  |
| 927    | No file  | `79b8e02a58b4`  |
| 911    | No file  | `79b8e02a58b4`  |
| 904    | No file  | `79b8e02a58b4`  |
| 899    | No file  | `79b8e02a58b4`  |
| 894    | No file  | `79b8e02a58b4`  |
| 885    | No file  | `79b8e02a58b4`  |
| 879    | No file  | `79b8e02a58b4`  |
| 872    | No file  | `79b8e02a58b4`  |
| 864    | No file  | `79b8e02a58b4`  |
| 855    | No file  | `79b8e02a58b4`  |
| 853    | No file  | `79b8e02a58b4`  |
| 845    | No file  | `79b8e02a58b4`  |
| 837    | No file  | `79b8e02a58b4`  |
| 829    | No file  | `79b8e02a58b4`  |
| 822    | No file  | `79b8e02a58b4`  |
| 814    | No file  | `79b8e02a58b4`  |
| 805    | No file  | `79b8e02a58b4`  |
| 794    | No file  | `79b8e02a58b4`  |
| 787    | No file  | `79b8e02a58b4`  |
| 780    | No file  | `79b8e02a58b4`  |
| 771    | No file  | `79b8e02a58b4`  |
| 760    | No file  | `79b8e02a58b4`  |
| 748    | No file  | `79b8e02a58b4`  |
| 741    | No file  | `79b8e02a58b4`  |
| 736    | No file  | `79b8e02a58b4`  |
| 731    | No file  | `79b8e02a58b4`  |
| 723    | No file  | `79b8e02a58b4`  |
| 711    | No file  | `79b8e02a58b4`  |
| 707    | No file  | `79b8e02a58b4`  |
| 697    | No file  | `79b8e02a58b4`  |
| 689    | No file  | `79b8e02a58b4`  |
| 683    | No file  | `79b8e02a58b4`  |
| 678    | No file  | `79b8e02a58b4`  |
| 670    | No file  | `79b8e02a58b4`  |
| 661    | No file  | `79b8e02a58b4`  |
| 656    | No file  | `79b8e02a58b4`  |
| 652    | No file  | `79b8e02a58b4`  |
| 643    | No file  | `79b8e02a58b4`  |
| 637    | No file  | `79b8e02a58b4`  |
| 630    | No file  | `79b8e02a58b4`  |
| 627    | No file  | `79b8e02a58b4`  |
| 621    | No file  | `79b8e02a58b4`  |
| 617    | No file  | `79b8e02a58b4`  |
| 615    | No file  | `79b8e02a58b4`  |
| 606    | No file  | `79b8e02a58b4`  |
| 599    | No file  | `79b8e02a58b4`  |
| 592    | No file  | `79b8e02a58b4`  |
| 586    | No file  | `79b8e02a58b4`  |
| 577    | No file  | `79b8e02a58b4`  |
| 569    | No file  | `79b8e02a58b4`  |
| 561    | No file  | `79b8e02a58b4`  |
| 554    | No file  | `79b8e02a58b4`  |
| 542    | No file  | `79b8e02a58b4`  |
| 532    | No file  | `79b8e02a58b4`  |
| 531    | No file  | `79b8e02a58b4`  |
| 526    | No file  | `79b8e02a58b4`  |
| 521    | No file  | `79b8e02a58b4`  |
| 517    | No file  | `79b8e02a58b4`  |
| 510    | No file  | `79b8e02a58b4`  |
| 508    | No file  | `79b8e02a58b4`  |
| 504    | No file  | `79b8e02a58b4`  |
| 497    | No file  | `79b8e02a58b4`  |
| 491    | No file  | `79b8e02a58b4`  |
| 485    | No file  | `79b8e02a58b4`  |
| 478    | No file  | `79b8e02a58b4`  |
| 472    | No file  | `79b8e02a58b4`  |
| 466    | No file  | `79b8e02a58b4`  |
| 457    | No file  | `79b8e02a58b4`  |
| 452    | No file  | `79b8e02a58b4`  |
| 449    | No file  | `79b8e02a58b4`  |
| 435    | No file  | `79b8e02a58b4`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

The values in the notes are those of client 1784.

### File Layout

| Offset              | Type         | Field                        | Notes                                                               |
| ------------------- | ------------ | ---------------------------- | ------------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic                        | ASCII `PABR`                                                        |
| `+0x04`             | u32          | max_point_per_day            | `MaxPointPerDay`: `3000`                                            |
| `+0x08`             | u32          | max_point_of_contract        | `MaxPointOfContract`: `10000`                                       |
| `+0x0C`             | i64          | number_of_monster            | `NumberOfMonster`: `10`. Most monsters summoned at once             |
| `+0x14`             | f32          | summon_monster_distance      | `SummonMonsterDistance`: `150`. Space between two summoned monsters |
| `+0x18`             | u32          | monster_attack_increase_rate | `MonsterAttackIncreaseRate`: `1250000`. `10,000` = 1%               |
| `+0x1C`             | u32          | summon_condition             | `SummonCondition`: `56`. Character level the summon needs           |
| `+0x20`             | String Table | string_table                 | See String Table                                                    |
| `string_table+0x00` | u32          | table_start                  | Offset of the string table, where the values end                    |
| `string_table+0x04` | u32          | zero                         | Always `0`                                                          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 1

One more i64 before `number_of_monster` and no `summon_condition`.

### File Layout

| Offset              | Type         | Field                        | Notes                                            |
| ------------------- | ------------ | ---------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                        | ASCII `PABR`                                     |
| `+0x04`             | u32          | max_point_per_day            |                                                  |
| `+0x08`             | u32          | max_point_of_contract        |                                                  |
| `+0x0C`             | i64          | unknown_0c                   | `1` on clients 1144 to 1156, see Open Questions  |
| `+0x14`             | i64          | number_of_monster            |                                                  |
| `+0x1C`             | f32          | summon_monster_distance      |                                                  |
| `+0x20`             | u32          | monster_attack_increase_rate |                                                  |
| `+0x24`             | String Table | string_table                 | See String Table                                 |
| `string_table+0x00` | u32          | table_start                  | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                         | Always `0`                                       |

## Field Names

The names are the columns of the `AreaOfHadumOption` sheet (one row) of the
version 1784 server datasheets. The game code of client 1784 reads the
fields under the same names, and all six values of the client 1784 file
equal the sheet.

The comments of the sheet give the meaning of four columns: the condition for
opening the realm, for now a character level only, the attack increase of the
summoned monsters with `10,000` = 1%, the space between them and their
largest number.

## Notes

- The LOC of client 1784 describes the summon as "Open Hadum's Realm and
  summon monsters. You can obtain a substantial amount of Combat EXP and
  Skill EXP from defeating these monsters." (LOC type 37).
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_bss/pabr_values/older_client_tables.py`.

## Open Questions

### The Value Client 1164 Dropped

`unknown_0c` is `1` on the three clients that have it (1144, 1149 and 1156).
Client 1164 dropped it and added `summon_condition` at the end. The sheet of
client 1784 has no column for it.
