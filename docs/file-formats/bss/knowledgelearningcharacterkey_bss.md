# `knowledgelearningcharacterkey.bss` Format

## Purpose

Lists, for each knowledge card that a character teaches, every character that teaches it. It is the reverse of `knowledgelearning.dbss` table 0 (character → card), grouped by card: same pairs, no extra data.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes  | Records          | Row bytes                |
| ------ | -------------- | ----------------------------------- | ------ | ---------------- | ------------------------ |
| 2      | 3561 and later | `knowledgelearningcharacterkey.bss` | 22,028 | 1,458 Card Entry | 12 to 132, 15 on average |
| 1      | 1239 to 3537   | `knowledgelearningcharacterkey.bss` | 16,848 | 1,458 Card Entry | 10 to 70, 12 on average  |

| Layout | File                                | Known             | Unknown    |
| ------ | ----------------------------------- | ----------------- | ---------- |
| 2      | `knowledgelearningcharacterkey.bss` | 22,028 B (100.0%) | 0 B (0.0%) |
| 1      | `knowledgelearningcharacterkey.bss` | 16,848 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `d7ef1523f5ec`  |
| 3561   | Layout 2 | `d7ef1523f5ec`  |
| 3537   | Layout 1 | `d7ef1523f5ec`  |
| 3483   | Layout 1 | `d7ef1523f5ec`  |
| 3482   | Layout 1 | `d7ef1523f5ec`  |
| 3474   | Layout 1 | `d7ef1523f5ec`  |
| 3473   | Layout 1 | `d7ef1523f5ec`  |
| 3464   | Layout 1 | `d7ef1523f5ec`  |
| 3458   | Layout 1 | `d7ef1523f5ec`  |
| 3454   | Layout 1 | `d7ef1523f5ec`  |
| 3444   | Layout 1 | `d7ef1523f5ec`  |
| 3435   | Layout 1 | `d7ef1523f5ec`  |
| 3426   | Layout 1 | `d7ef1523f5ec`  |
| 3418   | Layout 1 | `d7ef1523f5ec`  |
| 3412   | Layout 1 | `d7ef1523f5ec`  |
| 3402   | Layout 1 | `d7ef1523f5ec`  |
| 3396   | Layout 1 | `d7ef1523f5ec`  |
| 3387   | Layout 1 | `d7ef1523f5ec`  |
| 3381   | Layout 1 | `d7ef1523f5ec`  |
| 3373   | Layout 1 | `d7ef1523f5ec`  |
| 3364   | Layout 1 | `d7ef1523f5ec`  |
| 3356   | Layout 1 | `d7ef1523f5ec`  |
| 3349   | Layout 1 | `d7ef1523f5ec`  |
| 3342   | Layout 1 | `d7ef1523f5ec`  |
| 3335   | Layout 1 | `d7ef1523f5ec`  |
| 3326   | Layout 1 | `d7ef1523f5ec`  |
| 3321   | Layout 1 | `d7ef1523f5ec`  |
| 3314   | Layout 1 | `d7ef1523f5ec`  |
| 3303   | Layout 1 | `d7ef1523f5ec`  |
| 3302   | Layout 1 | `d7ef1523f5ec`  |
| 3293   | Layout 1 | `d7ef1523f5ec`  |
| 3283   | Layout 1 | `d7ef1523f5ec`  |
| 3275   | Layout 1 | `d7ef1523f5ec`  |
| 3267   | Layout 1 | `d7ef1523f5ec`  |
| 3258   | Layout 1 | `d7ef1523f5ec`  |
| 3251   | Layout 1 | `d7ef1523f5ec`  |
| 3242   | Layout 1 | `d7ef1523f5ec`  |
| 3235   | Layout 1 | `d7ef1523f5ec`  |
| 3229   | Layout 1 | `d7ef1523f5ec`  |
| 3212   | Layout 1 | `d7ef1523f5ec`  |
| 3203   | Layout 1 | `d7ef1523f5ec`  |
| 3193   | Layout 1 | `d7ef1523f5ec`  |
| 3186   | Layout 1 | `d7ef1523f5ec`  |
| 3177   | Layout 1 | `d7ef1523f5ec`  |
| 3169   | Layout 1 | `d7ef1523f5ec`  |
| 3158   | Layout 1 | `d7ef1523f5ec`  |
| 3151   | Layout 1 | `d7ef1523f5ec`  |
| 3144   | Layout 1 | `d7ef1523f5ec`  |
| 3133   | Layout 1 | `d7ef1523f5ec`  |
| 3125   | Layout 1 | `d7ef1523f5ec`  |
| 3118   | Layout 1 | `d7ef1523f5ec`  |
| 3111   | Layout 1 | `d7ef1523f5ec`  |
| 3103   | Layout 1 | `d7ef1523f5ec`  |
| 3095   | Layout 1 | `d7ef1523f5ec`  |
| 3086   | Layout 1 | `d7ef1523f5ec`  |
| 3072   | Layout 1 | `d7ef1523f5ec`  |
| 3062   | Layout 1 | `d7ef1523f5ec`  |
| 3052   | Layout 1 | `d7ef1523f5ec`  |
| 3045   | Layout 1 | `d7ef1523f5ec`  |
| 3037   | Layout 1 | `d7ef1523f5ec`  |
| 3030   | Layout 1 | `d7ef1523f5ec`  |
| 3021   | Layout 1 | `d7ef1523f5ec`  |
| 3012   | Layout 1 | `d7ef1523f5ec`  |
| 3002   | Layout 1 | `d7ef1523f5ec`  |
| 2995   | Layout 1 | `d7ef1523f5ec`  |
| 2987   | Layout 1 | `d7ef1523f5ec`  |
| 2978   | Layout 1 | `d7ef1523f5ec`  |
| 2970   | Layout 1 | `d7ef1523f5ec`  |
| 2959   | Layout 1 | `d7ef1523f5ec`  |
| 2951   | Layout 1 | `d7ef1523f5ec`  |
| 2942   | Layout 1 | `d7ef1523f5ec`  |
| 2935   | Layout 1 | `d7ef1523f5ec`  |
| 2932   | Layout 1 | `d7ef1523f5ec`  |
| 2923   | Layout 1 | `d7ef1523f5ec`  |
| 2919   | Layout 1 | `d7ef1523f5ec`  |
| 2907   | Layout 1 | `d7ef1523f5ec`  |
| 2900   | Layout 1 | `d7ef1523f5ec`  |
| 2891   | Layout 1 | `d7ef1523f5ec`  |
| 2882   | Layout 1 | `d7ef1523f5ec`  |
| 2872   | Layout 1 | `d7ef1523f5ec`  |
| 2863   | Layout 1 | `d7ef1523f5ec`  |
| 2855   | Layout 1 | `d7ef1523f5ec`  |
| 2849   | Layout 1 | `d7ef1523f5ec`  |
| 2844   | Layout 1 | `d7ef1523f5ec`  |
| 2834   | Layout 1 | `d7ef1523f5ec`  |
| 2825   | Layout 1 | `d7ef1523f5ec`  |
| 2819   | Layout 1 | `d7ef1523f5ec`  |
| 2811   | Layout 1 | `d7ef1523f5ec`  |
| 2803   | Layout 1 | `d7ef1523f5ec`  |
| 2794   | Layout 1 | `d7ef1523f5ec`  |
| 2783   | Layout 1 | `d7ef1523f5ec`  |
| 2774   | Layout 1 | `d7ef1523f5ec`  |
| 2765   | Layout 1 | `d7ef1523f5ec`  |
| 2756   | Layout 1 | `d7ef1523f5ec`  |
| 2750   | Layout 1 | `d7ef1523f5ec`  |
| 2743   | Layout 1 | `d7ef1523f5ec`  |
| 2736   | Layout 1 | `d7ef1523f5ec`  |
| 2726   | Layout 1 | `d7ef1523f5ec`  |
| 2717   | Layout 1 | `d7ef1523f5ec`  |
| 2709   | Layout 1 | `d7ef1523f5ec`  |
| 2703   | Layout 1 | `d7ef1523f5ec`  |
| 2695   | Layout 1 | `d7ef1523f5ec`  |
| 2684   | Layout 1 | `d7ef1523f5ec`  |
| 2672   | Layout 1 | `d7ef1523f5ec`  |
| 2665   | Layout 1 | `d7ef1523f5ec`  |
| 2657   | Layout 1 | `d7ef1523f5ec`  |
| 2649   | Layout 1 | `d7ef1523f5ec`  |
| 2644   | Layout 1 | `d7ef1523f5ec`  |
| 2637   | Layout 1 | `d7ef1523f5ec`  |
| 2629   | Layout 1 | `d7ef1523f5ec`  |
| 2619   | Layout 1 | `d7ef1523f5ec`  |
| 2612   | Layout 1 | `d7ef1523f5ec`  |
| 2606   | Layout 1 | `d7ef1523f5ec`  |
| 2602   | Layout 1 | `d7ef1523f5ec`  |
| 2601   | Layout 1 | `d7ef1523f5ec`  |
| 2592   | Layout 1 | `d7ef1523f5ec`  |
| 2583   | Layout 1 | `d7ef1523f5ec`  |
| 2575   | Layout 1 | `d7ef1523f5ec`  |
| 2567   | Layout 1 | `d7ef1523f5ec`  |
| 2560   | Layout 1 | `d7ef1523f5ec`  |
| 2553   | Layout 1 | `d7ef1523f5ec`  |
| 2545   | Layout 1 | `d7ef1523f5ec`  |
| 2538   | Layout 1 | `d7ef1523f5ec`  |
| 2529   | Layout 1 | `d7ef1523f5ec`  |
| 2519   | Layout 1 | `d7ef1523f5ec`  |
| 2513   | Layout 1 | `d7ef1523f5ec`  |
| 2510   | Layout 1 | `d7ef1523f5ec`  |
| 2507   | Layout 1 | `d7ef1523f5ec`  |
| 2503   | Layout 1 | `d7ef1523f5ec`  |
| 2498   | Layout 1 | `d7ef1523f5ec`  |
| 2492   | Layout 1 | `d7ef1523f5ec`  |
| 2487   | Layout 1 | `d7ef1523f5ec`  |
| 2480   | Layout 1 | `d7ef1523f5ec`  |
| 2474   | Layout 1 | `d7ef1523f5ec`  |
| 2468   | Layout 1 | `d7ef1523f5ec`  |
| 2460   | Layout 1 | `d7ef1523f5ec`  |
| 2453   | Layout 1 | `d7ef1523f5ec`  |
| 2444   | Layout 1 | `d7ef1523f5ec`  |
| 2438   | Layout 1 | `d7ef1523f5ec`  |
| 2434   | Layout 1 | `d7ef1523f5ec`  |
| 2429   | Layout 1 | `d7ef1523f5ec`  |
| 2421   | Layout 1 | `d7ef1523f5ec`  |
| 2414   | Layout 1 | `d7ef1523f5ec`  |
| 2407   | Layout 1 | `d7ef1523f5ec`  |
| 2401   | Layout 1 | `d7ef1523f5ec`  |
| 2397   | Layout 1 | `d7ef1523f5ec`  |
| 2393   | Layout 1 | `d7ef1523f5ec`  |
| 2384   | Layout 1 | `d7ef1523f5ec`  |
| 2378   | Layout 1 | `d7ef1523f5ec`  |
| 2372   | Layout 1 | `d7ef1523f5ec`  |
| 2358   | Layout 1 | `d7ef1523f5ec`  |
| 2352   | Layout 1 | `d7ef1523f5ec`  |
| 2347   | Layout 1 | `d7ef1523f5ec`  |
| 2343   | Layout 1 | `d7ef1523f5ec`  |
| 2335   | Layout 1 | `d7ef1523f5ec`  |
| 2327   | Layout 1 | `d7ef1523f5ec`  |
| 2324   | Layout 1 | `d7ef1523f5ec`  |
| 2319   | Layout 1 | `d7ef1523f5ec`  |
| 2313   | Layout 1 | `d7ef1523f5ec`  |
| 2308   | Layout 1 | `d7ef1523f5ec`  |
| 2302   | Layout 1 | `d7ef1523f5ec`  |
| 2295   | Layout 1 | `d7ef1523f5ec`  |
| 2290   | Layout 1 | `d7ef1523f5ec`  |
| 2284   | Layout 1 | `d7ef1523f5ec`  |
| 2276   | Layout 1 | `d7ef1523f5ec`  |
| 2269   | Layout 1 | `d7ef1523f5ec`  |
| 2259   | Layout 1 | `d7ef1523f5ec`  |
| 2250   | Layout 1 | `d7ef1523f5ec`  |
| 2243   | Layout 1 | `d7ef1523f5ec`  |
| 2235   | Layout 1 | `d7ef1523f5ec`  |
| 2229   | Layout 1 | `d7ef1523f5ec`  |
| 2224   | Layout 1 | `d7ef1523f5ec`  |
| 2218   | Layout 1 | `d7ef1523f5ec`  |
| 2215   | Layout 1 | `d7ef1523f5ec`  |
| 2207   | Layout 1 | `d7ef1523f5ec`  |
| 2203   | Layout 1 | `d7ef1523f5ec`  |
| 2196   | Layout 1 | `d7ef1523f5ec`  |
| 2192   | Layout 1 | `d7ef1523f5ec`  |
| 2189   | Layout 1 | `d7ef1523f5ec`  |
| 2183   | Layout 1 | `d7ef1523f5ec`  |
| 2179   | Layout 1 | `d7ef1523f5ec`  |
| 2171   | Layout 1 | `d7ef1523f5ec`  |
| 2163   | Layout 1 | `d7ef1523f5ec`  |
| 2156   | Layout 1 | `d7ef1523f5ec`  |
| 2151   | Layout 1 | `d7ef1523f5ec`  |
| 2147   | Layout 1 | `d7ef1523f5ec`  |
| 2142   | Layout 1 | `d7ef1523f5ec`  |
| 2138   | Layout 1 | `d7ef1523f5ec`  |
| 2134   | Layout 1 | `d7ef1523f5ec`  |
| 2130   | Layout 1 | `d7ef1523f5ec`  |
| 2122   | Layout 1 | `d7ef1523f5ec`  |
| 2107   | Layout 1 | `d7ef1523f5ec`  |
| 2098   | Layout 1 | `d7ef1523f5ec`  |
| 2089   | Layout 1 | `d7ef1523f5ec`  |
| 2081   | Layout 1 | `d7ef1523f5ec`  |
| 2073   | Layout 1 | `d7ef1523f5ec`  |
| 2067   | Layout 1 | `d7ef1523f5ec`  |
| 2063   | Layout 1 | `d7ef1523f5ec`  |
| 2059   | Layout 1 | `d7ef1523f5ec`  |
| 2052   | Layout 1 | `d7ef1523f5ec`  |
| 2044   | Layout 1 | `d7ef1523f5ec`  |
| 2039   | Layout 1 | `d7ef1523f5ec`  |
| 2032   | Layout 1 | `d7ef1523f5ec`  |
| 2025   | Layout 1 | `d7ef1523f5ec`  |
| 2011   | Layout 1 | `d7ef1523f5ec`  |
| 2005   | Layout 1 | `d7ef1523f5ec`  |
| 2000   | Layout 1 | `d7ef1523f5ec`  |
| 1996   | Layout 1 | `d7ef1523f5ec`  |
| 1991   | Layout 1 | `d7ef1523f5ec`  |
| 1985   | Layout 1 | `d7ef1523f5ec`  |
| 1980   | Layout 1 | `d7ef1523f5ec`  |
| 1969   | Layout 1 | `d7ef1523f5ec`  |
| 1964   | Layout 1 | `d7ef1523f5ec`  |
| 1958   | Layout 1 | `d7ef1523f5ec`  |
| 1950   | Layout 1 | `d7ef1523f5ec`  |
| 1945   | Layout 1 | `d7ef1523f5ec`  |
| 1937   | Layout 1 | `d7ef1523f5ec`  |
| 1933   | Layout 1 | `d7ef1523f5ec`  |
| 1927   | Layout 1 | `d7ef1523f5ec`  |
| 1921   | Layout 1 | `d7ef1523f5ec`  |
| 1914   | Layout 1 | `d7ef1523f5ec`  |
| 1908   | Layout 1 | `d7ef1523f5ec`  |
| 1897   | Layout 1 | `d7ef1523f5ec`  |
| 1892   | Layout 1 | `d7ef1523f5ec`  |
| 1886   | Layout 1 | `d7ef1523f5ec`  |
| 1881   | Layout 1 | `d7ef1523f5ec`  |
| 1871   | Layout 1 | `d7ef1523f5ec`  |
| 1866   | Layout 1 | `d7ef1523f5ec`  |
| 1862   | Layout 1 | `d7ef1523f5ec`  |
| 1854   | Layout 1 | `d7ef1523f5ec`  |
| 1846   | Layout 1 | `d7ef1523f5ec`  |
| 1838   | Layout 1 | `d7ef1523f5ec`  |
| 1832   | Layout 1 | `d7ef1523f5ec`  |
| 1826   | Layout 1 | `d7ef1523f5ec`  |
| 1822   | Layout 1 | `d7ef1523f5ec`  |
| 1818   | Layout 1 | `d7ef1523f5ec`  |
| 1804   | Layout 1 | `d7ef1523f5ec`  |
| 1794   | Layout 1 | `d7ef1523f5ec`  |
| 1790   | Layout 1 | `d7ef1523f5ec`  |
| 1784   | Layout 1 | `d7ef1523f5ec`  |
| 1774   | Layout 1 | `d7ef1523f5ec`  |
| 1771   | Layout 1 | `d7ef1523f5ec`  |
| 1762   | Layout 1 | `d7ef1523f5ec`  |
| 1759   | Layout 1 | `d7ef1523f5ec`  |
| 1754   | Layout 1 | `d7ef1523f5ec`  |
| 1749   | Layout 1 | `d7ef1523f5ec`  |
| 1743   | Layout 1 | `d7ef1523f5ec`  |
| 1737   | Layout 1 | `d7ef1523f5ec`  |
| 1731   | Layout 1 | `d7ef1523f5ec`  |
| 1725   | Layout 1 | `d7ef1523f5ec`  |
| 1717   | Layout 1 | `d7ef1523f5ec`  |
| 1710   | Layout 1 | `d7ef1523f5ec`  |
| 1704   | Layout 1 | `d7ef1523f5ec`  |
| 1698   | Layout 1 | `d7ef1523f5ec`  |
| 1690   | Layout 1 | `d7ef1523f5ec`  |
| 1685   | Layout 1 | `d7ef1523f5ec`  |
| 1680   | Layout 1 | `d7ef1523f5ec`  |
| 1674   | Layout 1 | `d7ef1523f5ec`  |
| 1668   | Layout 1 | `d7ef1523f5ec`  |
| 1659   | Layout 1 | `d7ef1523f5ec`  |
| 1649   | Layout 1 | `d7ef1523f5ec`  |
| 1642   | Layout 1 | `d7ef1523f5ec`  |
| 1636   | Layout 1 | `d7ef1523f5ec`  |
| 1628   | Layout 1 | `d7ef1523f5ec`  |
| 1622   | Layout 1 | `d7ef1523f5ec`  |
| 1614   | Layout 1 | `d7ef1523f5ec`  |
| 1608   | Layout 1 | `d7ef1523f5ec`  |
| 1602   | Layout 1 | `d7ef1523f5ec`  |
| 1598   | Layout 1 | `d7ef1523f5ec`  |
| 1594   | Layout 1 | `d7ef1523f5ec`  |
| 1590   | Layout 1 | `d7ef1523f5ec`  |
| 1587   | Layout 1 | `d7ef1523f5ec`  |
| 1584   | Layout 1 | `d7ef1523f5ec`  |
| 1579   | Layout 1 | `d7ef1523f5ec`  |
| 1572   | Layout 1 | `d7ef1523f5ec`  |
| 1565   | Layout 1 | `d7ef1523f5ec`  |
| 1559   | Layout 1 | `d7ef1523f5ec`  |
| 1554   | Layout 1 | `d7ef1523f5ec`  |
| 1547   | Layout 1 | `d7ef1523f5ec`  |
| 1537   | Layout 1 | `d7ef1523f5ec`  |
| 1529   | Layout 1 | `d7ef1523f5ec`  |
| 1524   | Layout 1 | `d7ef1523f5ec`  |
| 1519   | Layout 1 | `d7ef1523f5ec`  |
| 1509   | Layout 1 | `d7ef1523f5ec`  |
| 1506   | Layout 1 | `d7ef1523f5ec`  |
| 1504   | Layout 1 | `d7ef1523f5ec`  |
| 1500   | Layout 1 | `d7ef1523f5ec`  |
| 1493   | Layout 1 | `d7ef1523f5ec`  |
| 1489   | Layout 1 | `d7ef1523f5ec`  |
| 1485   | Layout 1 | `d7ef1523f5ec`  |
| 1481   | Layout 1 | `d7ef1523f5ec`  |
| 1474   | Layout 1 | `d7ef1523f5ec`  |
| 1466   | Layout 1 | `d7ef1523f5ec`  |
| 1462   | Layout 1 | `d7ef1523f5ec`  |
| 1459   | Layout 1 | `d7ef1523f5ec`  |
| 1453   | Layout 1 | `d7ef1523f5ec`  |
| 1450   | Layout 1 | `d7ef1523f5ec`  |
| 1445   | Layout 1 | `d7ef1523f5ec`  |
| 1439   | Layout 1 | `d7ef1523f5ec`  |
| 1433   | Layout 1 | `d7ef1523f5ec`  |
| 1430   | Layout 1 | `d7ef1523f5ec`  |
| 1426   | Layout 1 | `d7ef1523f5ec`  |
| 1421   | Layout 1 | `d7ef1523f5ec`  |
| 1417   | Layout 1 | `d7ef1523f5ec`  |
| 1416   | Layout 1 | `d7ef1523f5ec`  |
| 1409   | Layout 1 | `d7ef1523f5ec`  |
| 1405   | Layout 1 | `d7ef1523f5ec`  |
| 1401   | Layout 1 | `d7ef1523f5ec`  |
| 1396   | Layout 1 | `d7ef1523f5ec`  |
| 1391   | Layout 1 | `d7ef1523f5ec`  |
| 1390   | Layout 1 | `d7ef1523f5ec`  |
| 1386   | Layout 1 | `d7ef1523f5ec`  |
| 1381   | Layout 1 | `d7ef1523f5ec`  |
| 1379   | Layout 1 | `d7ef1523f5ec`  |
| 1372   | Layout 1 | `d7ef1523f5ec`  |
| 1366   | Layout 1 | `d7ef1523f5ec`  |
| 1364   | Layout 1 | `d7ef1523f5ec`  |
| 1363   | Layout 1 | `d7ef1523f5ec`  |
| 1360   | Layout 1 | `d7ef1523f5ec`  |
| 1358   | Layout 1 | `d7ef1523f5ec`  |
| 1355   | Layout 1 | `d7ef1523f5ec`  |
| 1351   | Layout 1 | `d7ef1523f5ec`  |
| 1348   | Layout 1 | `d7ef1523f5ec`  |
| 1346   | Layout 1 | `d7ef1523f5ec`  |
| 1341   | Layout 1 | `d7ef1523f5ec`  |
| 1340   | Layout 1 | `d7ef1523f5ec`  |
| 1338   | Layout 1 | `d7ef1523f5ec`  |
| 1335   | Layout 1 | `d7ef1523f5ec`  |
| 1333   | Layout 1 | `d7ef1523f5ec`  |
| 1329   | Layout 1 | `d7ef1523f5ec`  |
| 1327   | Layout 1 | `d7ef1523f5ec`  |
| 1324   | Layout 1 | `d7ef1523f5ec`  |
| 1321   | Layout 1 | `d7ef1523f5ec`  |
| 1319   | Layout 1 | `d7ef1523f5ec`  |
| 1318   | Layout 1 | `d7ef1523f5ec`  |
| 1316   | Layout 1 | `d7ef1523f5ec`  |
| 1313   | Layout 1 | `d7ef1523f5ec`  |
| 1311   | Layout 1 | `d7ef1523f5ec`  |
| 1309   | Layout 1 | `d7ef1523f5ec`  |
| 1304   | Layout 1 | `d7ef1523f5ec`  |
| 1292   | Layout 1 | `d7ef1523f5ec`  |
| 1286   | Layout 1 | `d7ef1523f5ec`  |
| 1280   | Layout 1 | `d7ef1523f5ec`  |
| 1276   | Layout 1 | `d7ef1523f5ec`  |
| 1267   | Layout 1 | `d7ef1523f5ec`  |
| 1261   | Layout 1 | `d7ef1523f5ec`  |
| 1256   | Layout 1 | `d7ef1523f5ec`  |
| 1250   | Layout 1 | `d7ef1523f5ec`  |
| 1246   | Layout 1 | `d7ef1523f5ec`  |
| 1239   | Layout 1 | `d7ef1523f5ec`  |
| 1230   | No file  | `d7ef1523f5ec`  |
| 1226   | No file  | `d7ef1523f5ec`  |
| 1220   | No file  | `d7ef1523f5ec`  |
| 1217   | No file  | `d7ef1523f5ec`  |
| 1211   | No file  | `d7ef1523f5ec`  |
| 1210   | No file  | `d7ef1523f5ec`  |
| 1208   | No file  | `d7ef1523f5ec`  |
| 1203   | No file  | `d7ef1523f5ec`  |
| 1197   | No file  | `d7ef1523f5ec`  |
| 1194   | No file  | `d7ef1523f5ec`  |
| 1192   | No file  | `d7ef1523f5ec`  |
| 1187   | No file  | `d7ef1523f5ec`  |
| 1183   | No file  | `d7ef1523f5ec`  |
| 1177   | No file  | `d7ef1523f5ec`  |
| 1173   | No file  | `d7ef1523f5ec`  |
| 1167   | No file  | `d7ef1523f5ec`  |
| 1164   | No file  | `d7ef1523f5ec`  |
| 1156   | No file  | `d7ef1523f5ec`  |
| 1149   | No file  | `d7ef1523f5ec`  |
| 1144   | No file  | `d7ef1523f5ec`  |
| 1137   | No file  | `d7ef1523f5ec`  |
| 1132   | No file  | `d7ef1523f5ec`  |
| 1127   | No file  | `d7ef1523f5ec`  |
| 1122   | No file  | `d7ef1523f5ec`  |
| 1118   | No file  | `d7ef1523f5ec`  |
| 1114   | No file  | `d7ef1523f5ec`  |
| 1109   | No file  | `d7ef1523f5ec`  |
| 1102   | No file  | `d7ef1523f5ec`  |
| 1096   | No file  | `d7ef1523f5ec`  |
| 1088   | No file  | `d7ef1523f5ec`  |
| 1081   | No file  | `d7ef1523f5ec`  |
| 1076   | No file  | `d7ef1523f5ec`  |
| 1069   | No file  | `d7ef1523f5ec`  |
| 1064   | No file  | `d7ef1523f5ec`  |
| 1058   | No file  | `d7ef1523f5ec`  |
| 1051   | No file  | `d7ef1523f5ec`  |
| 1044   | No file  | `d7ef1523f5ec`  |
| 1036   | No file  | `d7ef1523f5ec`  |
| 1026   | No file  | `d7ef1523f5ec`  |
| 1016   | No file  | `d7ef1523f5ec`  |
| 1009   | No file  | `d7ef1523f5ec`  |
| 1005   | No file  | `d7ef1523f5ec`  |
| 1000   | No file  | `d7ef1523f5ec`  |
| 998    | No file  | `d7ef1523f5ec`  |
| 990    | No file  | `d7ef1523f5ec`  |
| 979    | No file  | `d7ef1523f5ec`  |
| 972    | No file  | `d7ef1523f5ec`  |
| 963    | No file  | `d7ef1523f5ec`  |
| 955    | No file  | `d7ef1523f5ec`  |
| 946    | No file  | `d7ef1523f5ec`  |
| 938    | No file  | `d7ef1523f5ec`  |
| 927    | No file  | `d7ef1523f5ec`  |
| 911    | No file  | `d7ef1523f5ec`  |
| 904    | No file  | `d7ef1523f5ec`  |
| 899    | No file  | `d7ef1523f5ec`  |
| 894    | No file  | `d7ef1523f5ec`  |
| 885    | No file  | `d7ef1523f5ec`  |
| 879    | No file  | `d7ef1523f5ec`  |
| 872    | No file  | `d7ef1523f5ec`  |
| 864    | No file  | `d7ef1523f5ec`  |
| 855    | No file  | `d7ef1523f5ec`  |
| 853    | No file  | `d7ef1523f5ec`  |
| 845    | No file  | `d7ef1523f5ec`  |
| 837    | No file  | `d7ef1523f5ec`  |
| 829    | No file  | `d7ef1523f5ec`  |
| 822    | No file  | `d7ef1523f5ec`  |
| 814    | No file  | `d7ef1523f5ec`  |
| 805    | No file  | `d7ef1523f5ec`  |
| 794    | No file  | `d7ef1523f5ec`  |
| 787    | No file  | `d7ef1523f5ec`  |
| 780    | No file  | `d7ef1523f5ec`  |
| 771    | No file  | `d7ef1523f5ec`  |
| 760    | No file  | `d7ef1523f5ec`  |
| 748    | No file  | `d7ef1523f5ec`  |
| 741    | No file  | `d7ef1523f5ec`  |
| 736    | No file  | `d7ef1523f5ec`  |
| 731    | No file  | `d7ef1523f5ec`  |
| 723    | No file  | `d7ef1523f5ec`  |
| 711    | No file  | `d7ef1523f5ec`  |
| 707    | No file  | `d7ef1523f5ec`  |
| 697    | No file  | `d7ef1523f5ec`  |
| 689    | No file  | `d7ef1523f5ec`  |
| 683    | No file  | `d7ef1523f5ec`  |
| 678    | No file  | `d7ef1523f5ec`  |
| 670    | No file  | `d7ef1523f5ec`  |
| 661    | No file  | `d7ef1523f5ec`  |
| 656    | No file  | `d7ef1523f5ec`  |
| 652    | No file  | `d7ef1523f5ec`  |
| 643    | No file  | `d7ef1523f5ec`  |
| 637    | No file  | `d7ef1523f5ec`  |
| 630    | No file  | `d7ef1523f5ec`  |
| 627    | No file  | `d7ef1523f5ec`  |
| 621    | No file  | `d7ef1523f5ec`  |
| 617    | No file  | `d7ef1523f5ec`  |
| 615    | No file  | `d7ef1523f5ec`  |
| 606    | No file  | `d7ef1523f5ec`  |
| 599    | No file  | `d7ef1523f5ec`  |
| 592    | No file  | `d7ef1523f5ec`  |
| 586    | No file  | `d7ef1523f5ec`  |
| 577    | No file  | `d7ef1523f5ec`  |
| 569    | No file  | `d7ef1523f5ec`  |
| 561    | No file  | `d7ef1523f5ec`  |
| 554    | No file  | `d7ef1523f5ec`  |
| 542    | No file  | `d7ef1523f5ec`  |
| 532    | No file  | `d7ef1523f5ec`  |
| 531    | No file  | `d7ef1523f5ec`  |
| 526    | No file  | `d7ef1523f5ec`  |
| 521    | No file  | `d7ef1523f5ec`  |
| 517    | No file  | `d7ef1523f5ec`  |
| 510    | No file  | `d7ef1523f5ec`  |
| 508    | No file  | `d7ef1523f5ec`  |
| 504    | No file  | `d7ef1523f5ec`  |
| 497    | No file  | `d7ef1523f5ec`  |
| 491    | No file  | `d7ef1523f5ec`  |
| 485    | No file  | `d7ef1523f5ec`  |
| 478    | No file  | `d7ef1523f5ec`  |
| 472    | No file  | `d7ef1523f5ec`  |
| 466    | No file  | `d7ef1523f5ec`  |
| 457    | No file  | `d7ef1523f5ec`  |
| 452    | No file  | `d7ef1523f5ec`  |
| 449    | No file  | `d7ef1523f5ec`  |
| 435    | No file  | `d7ef1523f5ec`  |

<!-- versions:end -->

## Companion Files

| File                     | Required | Role                                                              |
| ------------------------ | -------- | ----------------------------------------------------------------- |
| `knowledgelearning.dbss` | Optional | Table 0 holds the same character → card pairs, one row per character |
| `mentalcard.dbss`        | Optional | Card details; `card_id` is its key                                |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the entries of `character_ids` to u32.

### File Layout

Plain binary: no `PABR` magic, no index file and no trailer. The file ends exactly after the last entry.

| Offset  | Type              | Field   | Notes                                  |
| ------- | ----------------- | ------- | -------------------------------------- |
| `+0x00` | u32               | count   | Number of cards; `1458` on client 3458 |
| `+0x04` | Card Entry[count] | entries | See Card Entry                         |

### Card Entry (variable: 8 bytes + character IDs)

| Offset  | Type                 | Field           | Notes                                                       |
| ------- | -------------------- | --------------- | ----------------------------------------------------------- |
| `+0x00` | u32                  | character_count | Characters that teach this card; `1` to `31` observed       |
| `+0x04` | u32                  | card_id         | Knowledge card; LOC `str_type=34`, key of `mentalcard.dbss` |
| `+0x08` | u32[character_count] | character_ids   | Character IDs; LOC `str_type=6`, keys of `characterstatic.dbss` |

## Layout 1

The entries of `character_ids` are u16.

### Card Entry (variable: 8 bytes + character IDs)

| Offset  | Type                 | Field           | Notes                                                       |
| ------- | -------------------- | --------------- | ----------------------------------------------------------- |
| `+0x00` | u32                  | character_count | |
| `+0x04` | u32                  | card_id | |
| `+0x08` | u16[character_count] | character_ids | |

## Confirmed Examples

| card_id | Card name (LOC)          | character_ids                     | Character names (LOC)                |
| ------- | ------------------------ | --------------------------------- | ------------------------------------ |
| `4686`  | Khuruto Chaser           | `20665`                           | Khuruto Chaser                       |
| `4174`  | Demibeast Bandit Warrior | `24444`, `20170`                  | Demibeast Bandit Warrior (both)      |
| `4750`  | Lightning Trumpeter      | `20733`                           | Lightning Trumpeter                  |
| `7364`  | Wild Herb                | `10263`, `10273`, ... (31 IDs)    | Wild Herb                            |

## Notes

- Checked against `knowledgelearning.dbss` on client 3458: the 1,458 cards are exactly the distinct `card_id` values of table 0, the 2,596 character IDs are exactly its `source_id` values, and every card lists its characters in table 0 row order. No character appears twice.
- Character IDs were u16 here up to client 3537 while `knowledgelearning.dbss` already stored them as u32. The largest is `35405` on client 3458.
- `card_id` is unique, but the entries are not sorted by it and do not follow table 0's order. The order looks like a hash map dump and carries no meaning found so far.
- There is no item counterpart: no `knowledgelearningitemkey` file exists for table 1.
- The app does not read this file for the `mentalcard.dbss` Learned From column; it builds the same links from `knowledgelearning.dbss` (`KNOWLEDGE_LEARNING_CHARACTERS`), which also holds the item sources.
