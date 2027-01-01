# `newcutscenedatatable.bss` Format

## Purpose

The cutscenes that start at a place in the world: per row the region, the
`.pas` cutscene file, the condition that starts it and the quest actions that
run when it starts and ends. Clients 1790 to 1854 ship it with no rows, and
client 1927 and later do not ship it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes  | Records | Row bytes |
| ------ | -------------- | -------------------------- | ------ | ------- | --------- |
| 2      | 1790 and later | `newcutscenedatatable.bss` | 35,478 | 71 Row  | 26        |
| 1      | 1759 to 1784   | `newcutscenedatatable.bss` | 4,186  | 10 Row  | 22        |

| Layout | File                       | Known            | Unknown      |
| ------ | -------------------------- | ---------------- | ------------ |
| 2      | `newcutscenedatatable.bss` | 35,194 B (99.2%) | 284 B (0.8%) |
| 1      | `newcutscenedatatable.bss` | 4,186 B (100.0%) | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `84a8c7a0203f`  |
| 3561   | No file  | `84a8c7a0203f`  |
| 3537   | No file  | `84a8c7a0203f`  |
| 3483   | No file  | `84a8c7a0203f`  |
| 3482   | No file  | `84a8c7a0203f`  |
| 3474   | No file  | `84a8c7a0203f`  |
| 3473   | No file  | `84a8c7a0203f`  |
| 3464   | No file  | `84a8c7a0203f`  |
| 3458   | No file  | `84a8c7a0203f`  |
| 3454   | No file  | `84a8c7a0203f`  |
| 3444   | No file  | `84a8c7a0203f`  |
| 3435   | No file  | `84a8c7a0203f`  |
| 3426   | No file  | `84a8c7a0203f`  |
| 3418   | No file  | `84a8c7a0203f`  |
| 3412   | No file  | `84a8c7a0203f`  |
| 3402   | No file  | `84a8c7a0203f`  |
| 3396   | No file  | `84a8c7a0203f`  |
| 3387   | No file  | `84a8c7a0203f`  |
| 3381   | No file  | `84a8c7a0203f`  |
| 3373   | No file  | `84a8c7a0203f`  |
| 3364   | No file  | `84a8c7a0203f`  |
| 3356   | No file  | `84a8c7a0203f`  |
| 3349   | No file  | `84a8c7a0203f`  |
| 3342   | No file  | `84a8c7a0203f`  |
| 3335   | No file  | `84a8c7a0203f`  |
| 3326   | No file  | `84a8c7a0203f`  |
| 3321   | No file  | `84a8c7a0203f`  |
| 3314   | No file  | `84a8c7a0203f`  |
| 3303   | No file  | `84a8c7a0203f`  |
| 3302   | No file  | `84a8c7a0203f`  |
| 3293   | No file  | `84a8c7a0203f`  |
| 3283   | No file  | `84a8c7a0203f`  |
| 3275   | No file  | `84a8c7a0203f`  |
| 3267   | No file  | `84a8c7a0203f`  |
| 3258   | No file  | `84a8c7a0203f`  |
| 3251   | No file  | `84a8c7a0203f`  |
| 3242   | No file  | `84a8c7a0203f`  |
| 3235   | No file  | `84a8c7a0203f`  |
| 3229   | No file  | `84a8c7a0203f`  |
| 3212   | No file  | `84a8c7a0203f`  |
| 3203   | No file  | `84a8c7a0203f`  |
| 3193   | No file  | `84a8c7a0203f`  |
| 3186   | No file  | `84a8c7a0203f`  |
| 3177   | No file  | `84a8c7a0203f`  |
| 3169   | No file  | `84a8c7a0203f`  |
| 3158   | No file  | `84a8c7a0203f`  |
| 3151   | No file  | `84a8c7a0203f`  |
| 3144   | No file  | `84a8c7a0203f`  |
| 3133   | No file  | `84a8c7a0203f`  |
| 3125   | No file  | `84a8c7a0203f`  |
| 3118   | No file  | `84a8c7a0203f`  |
| 3111   | No file  | `84a8c7a0203f`  |
| 3103   | No file  | `84a8c7a0203f`  |
| 3095   | No file  | `84a8c7a0203f`  |
| 3086   | No file  | `84a8c7a0203f`  |
| 3072   | No file  | `84a8c7a0203f`  |
| 3062   | No file  | `84a8c7a0203f`  |
| 3052   | No file  | `84a8c7a0203f`  |
| 3045   | No file  | `84a8c7a0203f`  |
| 3037   | No file  | `84a8c7a0203f`  |
| 3030   | No file  | `84a8c7a0203f`  |
| 3021   | No file  | `84a8c7a0203f`  |
| 3012   | No file  | `84a8c7a0203f`  |
| 3002   | No file  | `84a8c7a0203f`  |
| 2995   | No file  | `84a8c7a0203f`  |
| 2987   | No file  | `84a8c7a0203f`  |
| 2978   | No file  | `84a8c7a0203f`  |
| 2970   | No file  | `84a8c7a0203f`  |
| 2959   | No file  | `84a8c7a0203f`  |
| 2951   | No file  | `84a8c7a0203f`  |
| 2942   | No file  | `84a8c7a0203f`  |
| 2935   | No file  | `84a8c7a0203f`  |
| 2932   | No file  | `84a8c7a0203f`  |
| 2923   | No file  | `84a8c7a0203f`  |
| 2919   | No file  | `84a8c7a0203f`  |
| 2907   | No file  | `84a8c7a0203f`  |
| 2900   | No file  | `84a8c7a0203f`  |
| 2891   | No file  | `84a8c7a0203f`  |
| 2882   | No file  | `84a8c7a0203f`  |
| 2872   | No file  | `84a8c7a0203f`  |
| 2863   | No file  | `84a8c7a0203f`  |
| 2855   | No file  | `84a8c7a0203f`  |
| 2849   | No file  | `84a8c7a0203f`  |
| 2844   | No file  | `84a8c7a0203f`  |
| 2834   | No file  | `84a8c7a0203f`  |
| 2825   | No file  | `84a8c7a0203f`  |
| 2819   | No file  | `84a8c7a0203f`  |
| 2811   | No file  | `84a8c7a0203f`  |
| 2803   | No file  | `84a8c7a0203f`  |
| 2794   | No file  | `84a8c7a0203f`  |
| 2783   | No file  | `84a8c7a0203f`  |
| 2774   | No file  | `84a8c7a0203f`  |
| 2765   | No file  | `84a8c7a0203f`  |
| 2756   | No file  | `84a8c7a0203f`  |
| 2750   | No file  | `84a8c7a0203f`  |
| 2743   | No file  | `84a8c7a0203f`  |
| 2736   | No file  | `84a8c7a0203f`  |
| 2726   | No file  | `84a8c7a0203f`  |
| 2717   | No file  | `84a8c7a0203f`  |
| 2709   | No file  | `84a8c7a0203f`  |
| 2703   | No file  | `84a8c7a0203f`  |
| 2695   | No file  | `84a8c7a0203f`  |
| 2684   | No file  | `84a8c7a0203f`  |
| 2672   | No file  | `84a8c7a0203f`  |
| 2665   | No file  | `84a8c7a0203f`  |
| 2657   | No file  | `84a8c7a0203f`  |
| 2649   | No file  | `84a8c7a0203f`  |
| 2644   | No file  | `84a8c7a0203f`  |
| 2637   | No file  | `84a8c7a0203f`  |
| 2629   | No file  | `84a8c7a0203f`  |
| 2619   | No file  | `84a8c7a0203f`  |
| 2612   | No file  | `84a8c7a0203f`  |
| 2606   | No file  | `84a8c7a0203f`  |
| 2602   | No file  | `84a8c7a0203f`  |
| 2601   | No file  | `84a8c7a0203f`  |
| 2592   | No file  | `84a8c7a0203f`  |
| 2583   | No file  | `84a8c7a0203f`  |
| 2575   | No file  | `84a8c7a0203f`  |
| 2567   | No file  | `84a8c7a0203f`  |
| 2560   | No file  | `84a8c7a0203f`  |
| 2553   | No file  | `84a8c7a0203f`  |
| 2545   | No file  | `84a8c7a0203f`  |
| 2538   | No file  | `84a8c7a0203f`  |
| 2529   | No file  | `84a8c7a0203f`  |
| 2519   | No file  | `84a8c7a0203f`  |
| 2513   | No file  | `84a8c7a0203f`  |
| 2510   | No file  | `84a8c7a0203f`  |
| 2507   | No file  | `84a8c7a0203f`  |
| 2503   | No file  | `84a8c7a0203f`  |
| 2498   | No file  | `84a8c7a0203f`  |
| 2492   | No file  | `84a8c7a0203f`  |
| 2487   | No file  | `84a8c7a0203f`  |
| 2480   | No file  | `84a8c7a0203f`  |
| 2474   | No file  | `84a8c7a0203f`  |
| 2468   | No file  | `84a8c7a0203f`  |
| 2460   | No file  | `84a8c7a0203f`  |
| 2453   | No file  | `84a8c7a0203f`  |
| 2444   | No file  | `84a8c7a0203f`  |
| 2438   | No file  | `84a8c7a0203f`  |
| 2434   | No file  | `84a8c7a0203f`  |
| 2429   | No file  | `84a8c7a0203f`  |
| 2421   | No file  | `84a8c7a0203f`  |
| 2414   | No file  | `84a8c7a0203f`  |
| 2407   | No file  | `84a8c7a0203f`  |
| 2401   | No file  | `84a8c7a0203f`  |
| 2397   | No file  | `84a8c7a0203f`  |
| 2393   | No file  | `84a8c7a0203f`  |
| 2384   | No file  | `84a8c7a0203f`  |
| 2378   | No file  | `84a8c7a0203f`  |
| 2372   | No file  | `84a8c7a0203f`  |
| 2358   | No file  | `84a8c7a0203f`  |
| 2352   | No file  | `84a8c7a0203f`  |
| 2347   | No file  | `84a8c7a0203f`  |
| 2343   | No file  | `84a8c7a0203f`  |
| 2335   | No file  | `84a8c7a0203f`  |
| 2327   | No file  | `84a8c7a0203f`  |
| 2324   | No file  | `84a8c7a0203f`  |
| 2319   | No file  | `84a8c7a0203f`  |
| 2313   | No file  | `84a8c7a0203f`  |
| 2308   | No file  | `84a8c7a0203f`  |
| 2302   | No file  | `84a8c7a0203f`  |
| 2295   | No file  | `84a8c7a0203f`  |
| 2290   | No file  | `84a8c7a0203f`  |
| 2284   | No file  | `84a8c7a0203f`  |
| 2276   | No file  | `84a8c7a0203f`  |
| 2269   | No file  | `84a8c7a0203f`  |
| 2259   | No file  | `84a8c7a0203f`  |
| 2250   | No file  | `84a8c7a0203f`  |
| 2243   | No file  | `84a8c7a0203f`  |
| 2235   | No file  | `84a8c7a0203f`  |
| 2229   | No file  | `84a8c7a0203f`  |
| 2224   | No file  | `84a8c7a0203f`  |
| 2218   | No file  | `84a8c7a0203f`  |
| 2215   | No file  | `84a8c7a0203f`  |
| 2207   | No file  | `84a8c7a0203f`  |
| 2203   | No file  | `84a8c7a0203f`  |
| 2196   | No file  | `84a8c7a0203f`  |
| 2192   | No file  | `84a8c7a0203f`  |
| 2189   | No file  | `84a8c7a0203f`  |
| 2183   | No file  | `84a8c7a0203f`  |
| 2179   | No file  | `84a8c7a0203f`  |
| 2171   | No file  | `84a8c7a0203f`  |
| 2163   | No file  | `84a8c7a0203f`  |
| 2156   | No file  | `84a8c7a0203f`  |
| 2151   | No file  | `84a8c7a0203f`  |
| 2147   | No file  | `84a8c7a0203f`  |
| 2142   | No file  | `84a8c7a0203f`  |
| 2138   | No file  | `84a8c7a0203f`  |
| 2134   | No file  | `84a8c7a0203f`  |
| 2130   | No file  | `84a8c7a0203f`  |
| 2122   | No file  | `84a8c7a0203f`  |
| 2107   | No file  | `84a8c7a0203f`  |
| 2098   | No file  | `84a8c7a0203f`  |
| 2089   | No file  | `84a8c7a0203f`  |
| 2081   | No file  | `84a8c7a0203f`  |
| 2073   | No file  | `84a8c7a0203f`  |
| 2067   | No file  | `84a8c7a0203f`  |
| 2063   | No file  | `84a8c7a0203f`  |
| 2059   | No file  | `84a8c7a0203f`  |
| 2052   | No file  | `84a8c7a0203f`  |
| 2044   | No file  | `84a8c7a0203f`  |
| 2039   | No file  | `84a8c7a0203f`  |
| 2032   | No file  | `84a8c7a0203f`  |
| 2025   | No file  | `84a8c7a0203f`  |
| 2011   | No file  | `84a8c7a0203f`  |
| 2005   | No file  | `84a8c7a0203f`  |
| 2000   | No file  | `84a8c7a0203f`  |
| 1996   | No file  | `84a8c7a0203f`  |
| 1991   | No file  | `84a8c7a0203f`  |
| 1985   | No file  | `84a8c7a0203f`  |
| 1980   | No file  | `84a8c7a0203f`  |
| 1969   | No file  | `84a8c7a0203f`  |
| 1964   | No file  | `84a8c7a0203f`  |
| 1958   | No file  | `84a8c7a0203f`  |
| 1950   | No file  | `84a8c7a0203f`  |
| 1945   | No file  | `84a8c7a0203f`  |
| 1937   | No file  | `84a8c7a0203f`  |
| 1933   | No file  | `84a8c7a0203f`  |
| 1927   | No file  | `84a8c7a0203f`  |
| 1921   | Layout 2 | `84a8c7a0203f`  |
| 1914   | Layout 2 | `84a8c7a0203f`  |
| 1908   | Layout 2 | `84a8c7a0203f`  |
| 1897   | Layout 2 | `84a8c7a0203f`  |
| 1892   | Layout 2 | `84a8c7a0203f`  |
| 1886   | Layout 2 | `84a8c7a0203f`  |
| 1881   | Layout 2 | `84a8c7a0203f`  |
| 1871   | Layout 2 | `84a8c7a0203f`  |
| 1866   | Layout 2 | `84a8c7a0203f`  |
| 1862   | Layout 2 | `84a8c7a0203f`  |
| 1854   | Layout 2 | `84a8c7a0203f`  |
| 1846   | Layout 2 | `84a8c7a0203f`  |
| 1838   | Layout 2 | `84a8c7a0203f`  |
| 1832   | Layout 2 | `84a8c7a0203f`  |
| 1826   | Layout 2 | `84a8c7a0203f`  |
| 1822   | Layout 2 | `84a8c7a0203f`  |
| 1818   | Layout 2 | `84a8c7a0203f`  |
| 1804   | Layout 2 | `84a8c7a0203f`  |
| 1794   | Layout 2 | `84a8c7a0203f`  |
| 1790   | Layout 2 | `84a8c7a0203f`  |
| 1784   | Layout 1 | `84a8c7a0203f`  |
| 1774   | Layout 1 | `84a8c7a0203f`  |
| 1771   | Layout 1 | `84a8c7a0203f`  |
| 1762   | Layout 1 | `84a8c7a0203f`  |
| 1759   | Layout 1 | `84a8c7a0203f`  |
| 1754   | No file  | `84a8c7a0203f`  |
| 1749   | No file  | `84a8c7a0203f`  |
| 1743   | No file  | `84a8c7a0203f`  |
| 1737   | No file  | `84a8c7a0203f`  |
| 1731   | No file  | `84a8c7a0203f`  |
| 1725   | No file  | `84a8c7a0203f`  |
| 1717   | No file  | `84a8c7a0203f`  |
| 1710   | No file  | `84a8c7a0203f`  |
| 1704   | No file  | `84a8c7a0203f`  |
| 1698   | No file  | `84a8c7a0203f`  |
| 1690   | No file  | `84a8c7a0203f`  |
| 1685   | No file  | `84a8c7a0203f`  |
| 1680   | No file  | `84a8c7a0203f`  |
| 1674   | No file  | `84a8c7a0203f`  |
| 1668   | No file  | `84a8c7a0203f`  |
| 1659   | No file  | `84a8c7a0203f`  |
| 1649   | No file  | `84a8c7a0203f`  |
| 1642   | No file  | `84a8c7a0203f`  |
| 1636   | No file  | `84a8c7a0203f`  |
| 1628   | No file  | `84a8c7a0203f`  |
| 1622   | No file  | `84a8c7a0203f`  |
| 1614   | No file  | `84a8c7a0203f`  |
| 1608   | No file  | `84a8c7a0203f`  |
| 1602   | No file  | `84a8c7a0203f`  |
| 1598   | No file  | `84a8c7a0203f`  |
| 1594   | No file  | `84a8c7a0203f`  |
| 1590   | No file  | `84a8c7a0203f`  |
| 1587   | No file  | `84a8c7a0203f`  |
| 1584   | No file  | `84a8c7a0203f`  |
| 1579   | No file  | `84a8c7a0203f`  |
| 1572   | No file  | `84a8c7a0203f`  |
| 1565   | No file  | `84a8c7a0203f`  |
| 1559   | No file  | `84a8c7a0203f`  |
| 1554   | No file  | `84a8c7a0203f`  |
| 1547   | No file  | `84a8c7a0203f`  |
| 1537   | No file  | `84a8c7a0203f`  |
| 1529   | No file  | `84a8c7a0203f`  |
| 1524   | No file  | `84a8c7a0203f`  |
| 1519   | No file  | `84a8c7a0203f`  |
| 1509   | No file  | `84a8c7a0203f`  |
| 1506   | No file  | `84a8c7a0203f`  |
| 1504   | No file  | `84a8c7a0203f`  |
| 1500   | No file  | `84a8c7a0203f`  |
| 1493   | No file  | `84a8c7a0203f`  |
| 1489   | No file  | `84a8c7a0203f`  |
| 1485   | No file  | `84a8c7a0203f`  |
| 1481   | No file  | `84a8c7a0203f`  |
| 1474   | No file  | `84a8c7a0203f`  |
| 1466   | No file  | `84a8c7a0203f`  |
| 1462   | No file  | `84a8c7a0203f`  |
| 1459   | No file  | `84a8c7a0203f`  |
| 1453   | No file  | `84a8c7a0203f`  |
| 1450   | No file  | `84a8c7a0203f`  |
| 1445   | No file  | `84a8c7a0203f`  |
| 1439   | No file  | `84a8c7a0203f`  |
| 1433   | No file  | `84a8c7a0203f`  |
| 1430   | No file  | `84a8c7a0203f`  |
| 1426   | No file  | `84a8c7a0203f`  |
| 1421   | No file  | `84a8c7a0203f`  |
| 1417   | No file  | `84a8c7a0203f`  |
| 1416   | No file  | `84a8c7a0203f`  |
| 1409   | No file  | `84a8c7a0203f`  |
| 1405   | No file  | `84a8c7a0203f`  |
| 1401   | No file  | `84a8c7a0203f`  |
| 1396   | No file  | `84a8c7a0203f`  |
| 1391   | No file  | `84a8c7a0203f`  |
| 1390   | No file  | `84a8c7a0203f`  |
| 1386   | No file  | `84a8c7a0203f`  |
| 1381   | No file  | `84a8c7a0203f`  |
| 1379   | No file  | `84a8c7a0203f`  |
| 1372   | No file  | `84a8c7a0203f`  |
| 1366   | No file  | `84a8c7a0203f`  |
| 1364   | No file  | `84a8c7a0203f`  |
| 1363   | No file  | `84a8c7a0203f`  |
| 1360   | No file  | `84a8c7a0203f`  |
| 1358   | No file  | `84a8c7a0203f`  |
| 1355   | No file  | `84a8c7a0203f`  |
| 1351   | No file  | `84a8c7a0203f`  |
| 1348   | No file  | `84a8c7a0203f`  |
| 1346   | No file  | `84a8c7a0203f`  |
| 1341   | No file  | `84a8c7a0203f`  |
| 1340   | No file  | `84a8c7a0203f`  |
| 1338   | No file  | `84a8c7a0203f`  |
| 1335   | No file  | `84a8c7a0203f`  |
| 1333   | No file  | `84a8c7a0203f`  |
| 1329   | No file  | `84a8c7a0203f`  |
| 1327   | No file  | `84a8c7a0203f`  |
| 1324   | No file  | `84a8c7a0203f`  |
| 1321   | No file  | `84a8c7a0203f`  |
| 1319   | No file  | `84a8c7a0203f`  |
| 1318   | No file  | `84a8c7a0203f`  |
| 1316   | No file  | `84a8c7a0203f`  |
| 1313   | No file  | `84a8c7a0203f`  |
| 1311   | No file  | `84a8c7a0203f`  |
| 1309   | No file  | `84a8c7a0203f`  |
| 1304   | No file  | `84a8c7a0203f`  |
| 1292   | No file  | `84a8c7a0203f`  |
| 1286   | No file  | `84a8c7a0203f`  |
| 1280   | No file  | `84a8c7a0203f`  |
| 1276   | No file  | `84a8c7a0203f`  |
| 1267   | No file  | `84a8c7a0203f`  |
| 1261   | No file  | `84a8c7a0203f`  |
| 1256   | No file  | `84a8c7a0203f`  |
| 1250   | No file  | `84a8c7a0203f`  |
| 1246   | No file  | `84a8c7a0203f`  |
| 1239   | No file  | `84a8c7a0203f`  |
| 1230   | No file  | `84a8c7a0203f`  |
| 1226   | No file  | `84a8c7a0203f`  |
| 1220   | No file  | `84a8c7a0203f`  |
| 1217   | No file  | `84a8c7a0203f`  |
| 1211   | No file  | `84a8c7a0203f`  |
| 1210   | No file  | `84a8c7a0203f`  |
| 1208   | No file  | `84a8c7a0203f`  |
| 1203   | No file  | `84a8c7a0203f`  |
| 1197   | No file  | `84a8c7a0203f`  |
| 1194   | No file  | `84a8c7a0203f`  |
| 1192   | No file  | `84a8c7a0203f`  |
| 1187   | No file  | `84a8c7a0203f`  |
| 1183   | No file  | `84a8c7a0203f`  |
| 1177   | No file  | `84a8c7a0203f`  |
| 1173   | No file  | `84a8c7a0203f`  |
| 1167   | No file  | `84a8c7a0203f`  |
| 1164   | No file  | `84a8c7a0203f`  |
| 1156   | No file  | `84a8c7a0203f`  |
| 1149   | No file  | `84a8c7a0203f`  |
| 1144   | No file  | `84a8c7a0203f`  |
| 1137   | No file  | `84a8c7a0203f`  |
| 1132   | No file  | `84a8c7a0203f`  |
| 1127   | No file  | `84a8c7a0203f`  |
| 1122   | No file  | `84a8c7a0203f`  |
| 1118   | No file  | `84a8c7a0203f`  |
| 1114   | No file  | `84a8c7a0203f`  |
| 1109   | No file  | `84a8c7a0203f`  |
| 1102   | No file  | `84a8c7a0203f`  |
| 1096   | No file  | `84a8c7a0203f`  |
| 1088   | No file  | `84a8c7a0203f`  |
| 1081   | No file  | `84a8c7a0203f`  |
| 1076   | No file  | `84a8c7a0203f`  |
| 1069   | No file  | `84a8c7a0203f`  |
| 1064   | No file  | `84a8c7a0203f`  |
| 1058   | No file  | `84a8c7a0203f`  |
| 1051   | No file  | `84a8c7a0203f`  |
| 1044   | No file  | `84a8c7a0203f`  |
| 1036   | No file  | `84a8c7a0203f`  |
| 1026   | No file  | `84a8c7a0203f`  |
| 1016   | No file  | `84a8c7a0203f`  |
| 1009   | No file  | `84a8c7a0203f`  |
| 1005   | No file  | `84a8c7a0203f`  |
| 1000   | No file  | `84a8c7a0203f`  |
| 998    | No file  | `84a8c7a0203f`  |
| 990    | No file  | `84a8c7a0203f`  |
| 979    | No file  | `84a8c7a0203f`  |
| 972    | No file  | `84a8c7a0203f`  |
| 963    | No file  | `84a8c7a0203f`  |
| 955    | No file  | `84a8c7a0203f`  |
| 946    | No file  | `84a8c7a0203f`  |
| 938    | No file  | `84a8c7a0203f`  |
| 927    | No file  | `84a8c7a0203f`  |
| 911    | No file  | `84a8c7a0203f`  |
| 904    | No file  | `84a8c7a0203f`  |
| 899    | No file  | `84a8c7a0203f`  |
| 894    | No file  | `84a8c7a0203f`  |
| 885    | No file  | `84a8c7a0203f`  |
| 879    | No file  | `84a8c7a0203f`  |
| 872    | No file  | `84a8c7a0203f`  |
| 864    | No file  | `84a8c7a0203f`  |
| 855    | No file  | `84a8c7a0203f`  |
| 853    | No file  | `84a8c7a0203f`  |
| 845    | No file  | `84a8c7a0203f`  |
| 837    | No file  | `84a8c7a0203f`  |
| 829    | No file  | `84a8c7a0203f`  |
| 822    | No file  | `84a8c7a0203f`  |
| 814    | No file  | `84a8c7a0203f`  |
| 805    | No file  | `84a8c7a0203f`  |
| 794    | No file  | `84a8c7a0203f`  |
| 787    | No file  | `84a8c7a0203f`  |
| 780    | No file  | `84a8c7a0203f`  |
| 771    | No file  | `84a8c7a0203f`  |
| 760    | No file  | `84a8c7a0203f`  |
| 748    | No file  | `84a8c7a0203f`  |
| 741    | No file  | `84a8c7a0203f`  |
| 736    | No file  | `84a8c7a0203f`  |
| 731    | No file  | `84a8c7a0203f`  |
| 723    | No file  | `84a8c7a0203f`  |
| 711    | No file  | `84a8c7a0203f`  |
| 707    | No file  | `84a8c7a0203f`  |
| 697    | No file  | `84a8c7a0203f`  |
| 689    | No file  | `84a8c7a0203f`  |
| 683    | No file  | `84a8c7a0203f`  |
| 678    | No file  | `84a8c7a0203f`  |
| 670    | No file  | `84a8c7a0203f`  |
| 661    | No file  | `84a8c7a0203f`  |
| 656    | No file  | `84a8c7a0203f`  |
| 652    | No file  | `84a8c7a0203f`  |
| 643    | No file  | `84a8c7a0203f`  |
| 637    | No file  | `84a8c7a0203f`  |
| 630    | No file  | `84a8c7a0203f`  |
| 627    | No file  | `84a8c7a0203f`  |
| 621    | No file  | `84a8c7a0203f`  |
| 617    | No file  | `84a8c7a0203f`  |
| 615    | No file  | `84a8c7a0203f`  |
| 606    | No file  | `84a8c7a0203f`  |
| 599    | No file  | `84a8c7a0203f`  |
| 592    | No file  | `84a8c7a0203f`  |
| 586    | No file  | `84a8c7a0203f`  |
| 577    | No file  | `84a8c7a0203f`  |
| 569    | No file  | `84a8c7a0203f`  |
| 561    | No file  | `84a8c7a0203f`  |
| 554    | No file  | `84a8c7a0203f`  |
| 542    | No file  | `84a8c7a0203f`  |
| 532    | No file  | `84a8c7a0203f`  |
| 531    | No file  | `84a8c7a0203f`  |
| 526    | No file  | `84a8c7a0203f`  |
| 521    | No file  | `84a8c7a0203f`  |
| 517    | No file  | `84a8c7a0203f`  |
| 510    | No file  | `84a8c7a0203f`  |
| 508    | No file  | `84a8c7a0203f`  |
| 504    | No file  | `84a8c7a0203f`  |
| 497    | No file  | `84a8c7a0203f`  |
| 491    | No file  | `84a8c7a0203f`  |
| 485    | No file  | `84a8c7a0203f`  |
| 478    | No file  | `84a8c7a0203f`  |
| 472    | No file  | `84a8c7a0203f`  |
| 466    | No file  | `84a8c7a0203f`  |
| 457    | No file  | `84a8c7a0203f`  |
| 452    | No file  | `84a8c7a0203f`  |
| 449    | No file  | `84a8c7a0203f`  |
| 435    | No file  | `84a8c7a0203f`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                      |
| --------------------- | -------- | ------------------------- |
| `languagedata_en.loc` | Optional | Region names, LOC type 17 |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type         | Field        | Notes                                          |
| ------------------- | ------------ | ------------ | ---------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                   |
| `+0x04`             | u32          | count        | Number of rows, `0` on clients 1790 to 1854   |
| `+0x08`             | Row[count]   | rows         | See Row                                        |
| `rows+0x00`         | String Table | string_table | See String Table                               |
| `string_table+0x00` | u32          | table_start  | Offset of the string table, where the rows end |
| `string_table+0x04` | u32          | zero         | Always `0`                                     |

### Row (26 bytes)

| Offset  | Type | Field                   | Notes                                                                            |
| ------- | ---- | ----------------------- | -------------------------------------------------------------------------------- |
| `+0x00` | u16  | region_key              | [`regioninfo.bss`](regioninfo_bss.md) key                                        |
| `+0x02` | u32  | cutscene_file_name_hash | Row key, the hash of the file name (see Key Hash)                                |
| `+0x06` | u32  | cutscene_file_name_ref  | String table index of the file name (`CS_Tutorial_00_Illezra_0001.pas`)          |
| `+0x0A` | u32  | start_condition_ref     | String table index, a condition such as `checkposition(992150, 16764, 109137, 250);` |
| `+0x0E` | u32  | start_execute_ref       | String table index, an action such as `acceptquest(12030, 1);`                    |
| `+0x12` | u32  | end_execute_ref         | String table index, an action such as `completequest(12030, 1);`                  |
| `+0x16` | u32  | unknown_16              | `1` to `101`, another value on every row                                         |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | UTF-8 or UTF-16 text |

## Layout 1

The row ends at `end_execute_ref`. Only the Row differs from Layout 2. A file
with no rows fits both layouts and counts as Layout 2.

### Row (22 bytes)

| Offset  | Type | Field                   | Notes |
| ------- | ---- | ----------------------- | ----- |
| `+0x00` | u16  | region_key              |       |
| `+0x02` | u32  | cutscene_file_name_hash |       |
| `+0x06` | u32  | cutscene_file_name_ref  |       |
| `+0x0A` | u32  | start_condition_ref     |       |
| `+0x0E` | u32  | start_execute_ref       |       |
| `+0x12` | u32  | end_execute_ref         |       |

## Key Hash

`cutscene_file_name_hash` is Bob Jenkins' lookup3 `hashlittle` with the
initial value `0xC5EDE` over the ASCII file name without `.pas`, in its
stored case. `ascii_key_hash()` in `_common/string_hash.py` computes it:
`CS_Tutorial_00_Illezra_0001` gives `0x768A3D41`. It matches on every row of
every client checked.

## Field Names

The `CutsceneBeginningLocationInfo` sheet of the version 1784 server
datasheets has the columns `RegionKey`, `CutsceneFileName`, `StartCondition`,
`StartExecute` and `EndExecute`. All 10 rows of the client 1784 file equal
it. The sheet writes the file name without `.pas`.

## Notes

- The conditions and actions use the functions of the quest scripts
  ([`quest.dbss`](../dbss/quest_dbss.md)).
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/scene_tables.py`.

## Open Questions

### The Last U32 of Layout 2

`unknown_16` differs on every row and looks like a row number of the source
sheet. The version 1784 server sheet predates it.
