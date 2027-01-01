# `employeespawnposition.dbss` Format

## Purpose

Spawn positions of the hireable sailors (the client calls sailors "employees") in the three port towns where they wait to be hired: Velia, Port Epheria and Iliya Island. Each row is a world position, a facing direction and the region the spot lies in. `employeespawninfo.dbss` lists, per sailor character, the spawn position keys that sailor can appear on. Companion `employeespawnpositionoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes | Records               | Row bytes |
| ------ | -------------- | ---------------------------------- | ----- | --------------------- | --------- |
| 1      | 1267 and later | `employeespawnposition.dbss`       | 514   | 15 Spawn Position Row | 34        |
| 1      | 1267 and later | `employeespawnpositionoffset.dbss` | 184   | 15 Offset Row         | 12        |

| Layout | File                               | Known          | Unknown    |
| ------ | ---------------------------------- | -------------- | ---------- |
| 1      | `employeespawnposition.dbss`       | 514 B (100.0%) | 0 B (0.0%) |
| 1      | `employeespawnpositionoffset.dbss` | 184 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `5f5269e9a394`  |
| 3561   | Layout 1 | `5f5269e9a394`  |
| 3537   | Layout 1 | `5f5269e9a394`  |
| 3483   | Layout 1 | `5f5269e9a394`  |
| 3482   | Layout 1 | `5f5269e9a394`  |
| 3474   | Layout 1 | `5f5269e9a394`  |
| 3473   | Layout 1 | `5f5269e9a394`  |
| 3464   | Layout 1 | `5f5269e9a394`  |
| 3458   | Layout 1 | `5f5269e9a394`  |
| 3454   | Layout 1 | `5f5269e9a394`  |
| 3444   | Layout 1 | `5f5269e9a394`  |
| 3435   | Layout 1 | `5f5269e9a394`  |
| 3426   | Layout 1 | `5f5269e9a394`  |
| 3418   | Layout 1 | `5f5269e9a394`  |
| 3412   | Layout 1 | `5f5269e9a394`  |
| 3402   | Layout 1 | `5f5269e9a394`  |
| 3396   | Layout 1 | `5f5269e9a394`  |
| 3387   | Layout 1 | `5f5269e9a394`  |
| 3381   | Layout 1 | `5f5269e9a394`  |
| 3373   | Layout 1 | `5f5269e9a394`  |
| 3364   | Layout 1 | `5f5269e9a394`  |
| 3356   | Layout 1 | `5f5269e9a394`  |
| 3349   | Layout 1 | `5f5269e9a394`  |
| 3342   | Layout 1 | `5f5269e9a394`  |
| 3335   | Layout 1 | `5f5269e9a394`  |
| 3326   | Layout 1 | `5f5269e9a394`  |
| 3321   | Layout 1 | `5f5269e9a394`  |
| 3314   | Layout 1 | `5f5269e9a394`  |
| 3303   | Layout 1 | `5f5269e9a394`  |
| 3302   | Layout 1 | `5f5269e9a394`  |
| 3293   | Layout 1 | `5f5269e9a394`  |
| 3283   | Layout 1 | `5f5269e9a394`  |
| 3275   | Layout 1 | `5f5269e9a394`  |
| 3267   | Layout 1 | `5f5269e9a394`  |
| 3258   | Layout 1 | `5f5269e9a394`  |
| 3251   | Layout 1 | `5f5269e9a394`  |
| 3242   | Layout 1 | `5f5269e9a394`  |
| 3235   | Layout 1 | `5f5269e9a394`  |
| 3229   | Layout 1 | `5f5269e9a394`  |
| 3212   | Layout 1 | `5f5269e9a394`  |
| 3203   | Layout 1 | `5f5269e9a394`  |
| 3193   | Layout 1 | `5f5269e9a394`  |
| 3186   | Layout 1 | `5f5269e9a394`  |
| 3177   | Layout 1 | `5f5269e9a394`  |
| 3169   | Layout 1 | `5f5269e9a394`  |
| 3158   | Layout 1 | `5f5269e9a394`  |
| 3151   | Layout 1 | `5f5269e9a394`  |
| 3144   | Layout 1 | `5f5269e9a394`  |
| 3133   | Layout 1 | `5f5269e9a394`  |
| 3125   | Layout 1 | `5f5269e9a394`  |
| 3118   | Layout 1 | `5f5269e9a394`  |
| 3111   | Layout 1 | `5f5269e9a394`  |
| 3103   | Layout 1 | `5f5269e9a394`  |
| 3095   | Layout 1 | `5f5269e9a394`  |
| 3086   | Layout 1 | `5f5269e9a394`  |
| 3072   | Layout 1 | `5f5269e9a394`  |
| 3062   | Layout 1 | `5f5269e9a394`  |
| 3052   | Layout 1 | `5f5269e9a394`  |
| 3045   | Layout 1 | `5f5269e9a394`  |
| 3037   | Layout 1 | `5f5269e9a394`  |
| 3030   | Layout 1 | `5f5269e9a394`  |
| 3021   | Layout 1 | `5f5269e9a394`  |
| 3012   | Layout 1 | `5f5269e9a394`  |
| 3002   | Layout 1 | `5f5269e9a394`  |
| 2995   | Layout 1 | `5f5269e9a394`  |
| 2987   | Layout 1 | `5f5269e9a394`  |
| 2978   | Layout 1 | `5f5269e9a394`  |
| 2970   | Layout 1 | `5f5269e9a394`  |
| 2959   | Layout 1 | `5f5269e9a394`  |
| 2951   | Layout 1 | `5f5269e9a394`  |
| 2942   | Layout 1 | `5f5269e9a394`  |
| 2935   | Layout 1 | `5f5269e9a394`  |
| 2932   | Layout 1 | `5f5269e9a394`  |
| 2923   | Layout 1 | `5f5269e9a394`  |
| 2919   | Layout 1 | `5f5269e9a394`  |
| 2907   | Layout 1 | `5f5269e9a394`  |
| 2900   | Layout 1 | `5f5269e9a394`  |
| 2891   | Layout 1 | `5f5269e9a394`  |
| 2882   | Layout 1 | `5f5269e9a394`  |
| 2872   | Layout 1 | `5f5269e9a394`  |
| 2863   | Layout 1 | `5f5269e9a394`  |
| 2855   | Layout 1 | `5f5269e9a394`  |
| 2849   | Layout 1 | `5f5269e9a394`  |
| 2844   | Layout 1 | `5f5269e9a394`  |
| 2834   | Layout 1 | `5f5269e9a394`  |
| 2825   | Layout 1 | `5f5269e9a394`  |
| 2819   | Layout 1 | `5f5269e9a394`  |
| 2811   | Layout 1 | `5f5269e9a394`  |
| 2803   | Layout 1 | `5f5269e9a394`  |
| 2794   | Layout 1 | `5f5269e9a394`  |
| 2783   | Layout 1 | `5f5269e9a394`  |
| 2774   | Layout 1 | `5f5269e9a394`  |
| 2765   | Layout 1 | `5f5269e9a394`  |
| 2756   | Layout 1 | `5f5269e9a394`  |
| 2750   | Layout 1 | `5f5269e9a394`  |
| 2743   | Layout 1 | `5f5269e9a394`  |
| 2736   | Layout 1 | `5f5269e9a394`  |
| 2726   | Layout 1 | `5f5269e9a394`  |
| 2717   | Layout 1 | `5f5269e9a394`  |
| 2709   | Layout 1 | `5f5269e9a394`  |
| 2703   | Layout 1 | `5f5269e9a394`  |
| 2695   | Layout 1 | `5f5269e9a394`  |
| 2684   | Layout 1 | `5f5269e9a394`  |
| 2672   | Layout 1 | `5f5269e9a394`  |
| 2665   | Layout 1 | `5f5269e9a394`  |
| 2657   | Layout 1 | `5f5269e9a394`  |
| 2649   | Layout 1 | `5f5269e9a394`  |
| 2644   | Layout 1 | `5f5269e9a394`  |
| 2637   | Layout 1 | `5f5269e9a394`  |
| 2629   | Layout 1 | `5f5269e9a394`  |
| 2619   | Layout 1 | `5f5269e9a394`  |
| 2612   | Layout 1 | `5f5269e9a394`  |
| 2606   | Layout 1 | `5f5269e9a394`  |
| 2602   | Layout 1 | `5f5269e9a394`  |
| 2601   | Layout 1 | `5f5269e9a394`  |
| 2592   | Layout 1 | `5f5269e9a394`  |
| 2583   | Layout 1 | `5f5269e9a394`  |
| 2575   | Layout 1 | `5f5269e9a394`  |
| 2567   | Layout 1 | `5f5269e9a394`  |
| 2560   | Layout 1 | `5f5269e9a394`  |
| 2553   | Layout 1 | `5f5269e9a394`  |
| 2545   | Layout 1 | `5f5269e9a394`  |
| 2538   | Layout 1 | `5f5269e9a394`  |
| 2529   | Layout 1 | `5f5269e9a394`  |
| 2519   | Layout 1 | `5f5269e9a394`  |
| 2513   | Layout 1 | `5f5269e9a394`  |
| 2510   | Layout 1 | `5f5269e9a394`  |
| 2507   | Layout 1 | `5f5269e9a394`  |
| 2503   | Layout 1 | `5f5269e9a394`  |
| 2498   | Layout 1 | `5f5269e9a394`  |
| 2492   | Layout 1 | `5f5269e9a394`  |
| 2487   | Layout 1 | `5f5269e9a394`  |
| 2480   | Layout 1 | `5f5269e9a394`  |
| 2474   | Layout 1 | `5f5269e9a394`  |
| 2468   | Layout 1 | `5f5269e9a394`  |
| 2460   | Layout 1 | `5f5269e9a394`  |
| 2453   | Layout 1 | `5f5269e9a394`  |
| 2444   | Layout 1 | `5f5269e9a394`  |
| 2438   | Layout 1 | `5f5269e9a394`  |
| 2434   | Layout 1 | `5f5269e9a394`  |
| 2429   | Layout 1 | `5f5269e9a394`  |
| 2421   | Layout 1 | `5f5269e9a394`  |
| 2414   | Layout 1 | `5f5269e9a394`  |
| 2407   | Layout 1 | `5f5269e9a394`  |
| 2401   | Layout 1 | `5f5269e9a394`  |
| 2397   | Layout 1 | `5f5269e9a394`  |
| 2393   | Layout 1 | `5f5269e9a394`  |
| 2384   | Layout 1 | `5f5269e9a394`  |
| 2378   | Layout 1 | `5f5269e9a394`  |
| 2372   | Layout 1 | `5f5269e9a394`  |
| 2358   | Layout 1 | `5f5269e9a394`  |
| 2352   | Layout 1 | `5f5269e9a394`  |
| 2347   | Layout 1 | `5f5269e9a394`  |
| 2343   | Layout 1 | `5f5269e9a394`  |
| 2335   | Layout 1 | `5f5269e9a394`  |
| 2327   | Layout 1 | `5f5269e9a394`  |
| 2324   | Layout 1 | `5f5269e9a394`  |
| 2319   | Layout 1 | `5f5269e9a394`  |
| 2313   | Layout 1 | `5f5269e9a394`  |
| 2308   | Layout 1 | `5f5269e9a394`  |
| 2302   | Layout 1 | `5f5269e9a394`  |
| 2295   | Layout 1 | `5f5269e9a394`  |
| 2290   | Layout 1 | `5f5269e9a394`  |
| 2284   | Layout 1 | `5f5269e9a394`  |
| 2276   | Layout 1 | `5f5269e9a394`  |
| 2269   | Layout 1 | `5f5269e9a394`  |
| 2259   | Layout 1 | `5f5269e9a394`  |
| 2250   | Layout 1 | `5f5269e9a394`  |
| 2243   | Layout 1 | `5f5269e9a394`  |
| 2235   | Layout 1 | `5f5269e9a394`  |
| 2229   | Layout 1 | `5f5269e9a394`  |
| 2224   | Layout 1 | `5f5269e9a394`  |
| 2218   | Layout 1 | `5f5269e9a394`  |
| 2215   | Layout 1 | `5f5269e9a394`  |
| 2207   | Layout 1 | `5f5269e9a394`  |
| 2203   | Layout 1 | `5f5269e9a394`  |
| 2196   | Layout 1 | `5f5269e9a394`  |
| 2192   | Layout 1 | `5f5269e9a394`  |
| 2189   | Layout 1 | `5f5269e9a394`  |
| 2183   | Layout 1 | `5f5269e9a394`  |
| 2179   | Layout 1 | `5f5269e9a394`  |
| 2171   | Layout 1 | `5f5269e9a394`  |
| 2163   | Layout 1 | `5f5269e9a394`  |
| 2156   | Layout 1 | `5f5269e9a394`  |
| 2151   | Layout 1 | `5f5269e9a394`  |
| 2147   | Layout 1 | `5f5269e9a394`  |
| 2142   | Layout 1 | `5f5269e9a394`  |
| 2138   | Layout 1 | `5f5269e9a394`  |
| 2134   | Layout 1 | `5f5269e9a394`  |
| 2130   | Layout 1 | `5f5269e9a394`  |
| 2122   | Layout 1 | `5f5269e9a394`  |
| 2107   | Layout 1 | `5f5269e9a394`  |
| 2098   | Layout 1 | `5f5269e9a394`  |
| 2089   | Layout 1 | `5f5269e9a394`  |
| 2081   | Layout 1 | `5f5269e9a394`  |
| 2073   | Layout 1 | `5f5269e9a394`  |
| 2067   | Layout 1 | `5f5269e9a394`  |
| 2063   | Layout 1 | `5f5269e9a394`  |
| 2059   | Layout 1 | `5f5269e9a394`  |
| 2052   | Layout 1 | `5f5269e9a394`  |
| 2044   | Layout 1 | `5f5269e9a394`  |
| 2039   | Layout 1 | `5f5269e9a394`  |
| 2032   | Layout 1 | `5f5269e9a394`  |
| 2025   | Layout 1 | `5f5269e9a394`  |
| 2011   | Layout 1 | `5f5269e9a394`  |
| 2005   | Layout 1 | `5f5269e9a394`  |
| 2000   | Layout 1 | `5f5269e9a394`  |
| 1996   | Layout 1 | `5f5269e9a394`  |
| 1991   | Layout 1 | `5f5269e9a394`  |
| 1985   | Layout 1 | `5f5269e9a394`  |
| 1980   | Layout 1 | `5f5269e9a394`  |
| 1969   | Layout 1 | `5f5269e9a394`  |
| 1964   | Layout 1 | `5f5269e9a394`  |
| 1958   | Layout 1 | `5f5269e9a394`  |
| 1950   | Layout 1 | `5f5269e9a394`  |
| 1945   | Layout 1 | `5f5269e9a394`  |
| 1937   | Layout 1 | `5f5269e9a394`  |
| 1933   | Layout 1 | `5f5269e9a394`  |
| 1927   | Layout 1 | `5f5269e9a394`  |
| 1921   | Layout 1 | `5f5269e9a394`  |
| 1914   | Layout 1 | `5f5269e9a394`  |
| 1908   | Layout 1 | `5f5269e9a394`  |
| 1897   | Layout 1 | `5f5269e9a394`  |
| 1892   | Layout 1 | `5f5269e9a394`  |
| 1886   | Layout 1 | `5f5269e9a394`  |
| 1881   | Layout 1 | `5f5269e9a394`  |
| 1871   | Layout 1 | `5f5269e9a394`  |
| 1866   | Layout 1 | `5f5269e9a394`  |
| 1862   | Layout 1 | `5f5269e9a394`  |
| 1854   | Layout 1 | `5f5269e9a394`  |
| 1846   | Layout 1 | `5f5269e9a394`  |
| 1838   | Layout 1 | `5f5269e9a394`  |
| 1832   | Layout 1 | `5f5269e9a394`  |
| 1826   | Layout 1 | `5f5269e9a394`  |
| 1822   | Layout 1 | `5f5269e9a394`  |
| 1818   | Layout 1 | `5f5269e9a394`  |
| 1804   | Layout 1 | `5f5269e9a394`  |
| 1794   | Layout 1 | `5f5269e9a394`  |
| 1790   | Layout 1 | `5f5269e9a394`  |
| 1784   | Layout 1 | `5f5269e9a394`  |
| 1774   | Layout 1 | `5f5269e9a394`  |
| 1771   | Layout 1 | `5f5269e9a394`  |
| 1762   | Layout 1 | `5f5269e9a394`  |
| 1759   | Layout 1 | `5f5269e9a394`  |
| 1754   | Layout 1 | `5f5269e9a394`  |
| 1749   | Layout 1 | `5f5269e9a394`  |
| 1743   | Layout 1 | `5f5269e9a394`  |
| 1737   | Layout 1 | `5f5269e9a394`  |
| 1731   | Layout 1 | `5f5269e9a394`  |
| 1725   | Layout 1 | `5f5269e9a394`  |
| 1717   | Layout 1 | `5f5269e9a394`  |
| 1710   | Layout 1 | `5f5269e9a394`  |
| 1704   | Layout 1 | `5f5269e9a394`  |
| 1698   | Layout 1 | `5f5269e9a394`  |
| 1690   | Layout 1 | `5f5269e9a394`  |
| 1685   | Layout 1 | `5f5269e9a394`  |
| 1680   | Layout 1 | `5f5269e9a394`  |
| 1674   | Layout 1 | `5f5269e9a394`  |
| 1668   | Layout 1 | `5f5269e9a394`  |
| 1659   | Layout 1 | `5f5269e9a394`  |
| 1649   | Layout 1 | `5f5269e9a394`  |
| 1642   | Layout 1 | `5f5269e9a394`  |
| 1636   | Layout 1 | `5f5269e9a394`  |
| 1628   | Layout 1 | `5f5269e9a394`  |
| 1622   | Layout 1 | `5f5269e9a394`  |
| 1614   | Layout 1 | `5f5269e9a394`  |
| 1608   | Layout 1 | `5f5269e9a394`  |
| 1602   | Layout 1 | `5f5269e9a394`  |
| 1598   | Layout 1 | `5f5269e9a394`  |
| 1594   | Layout 1 | `5f5269e9a394`  |
| 1590   | Layout 1 | `5f5269e9a394`  |
| 1587   | Layout 1 | `5f5269e9a394`  |
| 1584   | Layout 1 | `5f5269e9a394`  |
| 1579   | Layout 1 | `5f5269e9a394`  |
| 1572   | Layout 1 | `5f5269e9a394`  |
| 1565   | Layout 1 | `5f5269e9a394`  |
| 1559   | Layout 1 | `5f5269e9a394`  |
| 1554   | Layout 1 | `5f5269e9a394`  |
| 1547   | Layout 1 | `5f5269e9a394`  |
| 1537   | Layout 1 | `5f5269e9a394`  |
| 1529   | Layout 1 | `5f5269e9a394`  |
| 1524   | Layout 1 | `5f5269e9a394`  |
| 1519   | Layout 1 | `5f5269e9a394`  |
| 1509   | Layout 1 | `5f5269e9a394`  |
| 1506   | Layout 1 | `5f5269e9a394`  |
| 1504   | Layout 1 | `5f5269e9a394`  |
| 1500   | Layout 1 | `5f5269e9a394`  |
| 1493   | Layout 1 | `5f5269e9a394`  |
| 1489   | Layout 1 | `5f5269e9a394`  |
| 1485   | Layout 1 | `5f5269e9a394`  |
| 1481   | Layout 1 | `5f5269e9a394`  |
| 1474   | Layout 1 | `5f5269e9a394`  |
| 1466   | Layout 1 | `5f5269e9a394`  |
| 1462   | Layout 1 | `5f5269e9a394`  |
| 1459   | Layout 1 | `5f5269e9a394`  |
| 1453   | Layout 1 | `5f5269e9a394`  |
| 1450   | Layout 1 | `5f5269e9a394`  |
| 1445   | Layout 1 | `5f5269e9a394`  |
| 1439   | Layout 1 | `5f5269e9a394`  |
| 1433   | Layout 1 | `5f5269e9a394`  |
| 1430   | Layout 1 | `5f5269e9a394`  |
| 1426   | Layout 1 | `5f5269e9a394`  |
| 1421   | Layout 1 | `5f5269e9a394`  |
| 1417   | Layout 1 | `5f5269e9a394`  |
| 1416   | Layout 1 | `5f5269e9a394`  |
| 1409   | Layout 1 | `5f5269e9a394`  |
| 1405   | Layout 1 | `5f5269e9a394`  |
| 1401   | Layout 1 | `5f5269e9a394`  |
| 1396   | Layout 1 | `5f5269e9a394`  |
| 1391   | Layout 1 | `5f5269e9a394`  |
| 1390   | Layout 1 | `5f5269e9a394`  |
| 1386   | Layout 1 | `5f5269e9a394`  |
| 1381   | Layout 1 | `5f5269e9a394`  |
| 1379   | Layout 1 | `5f5269e9a394`  |
| 1372   | Layout 1 | `5f5269e9a394`  |
| 1366   | Layout 1 | `5f5269e9a394`  |
| 1364   | Layout 1 | `5f5269e9a394`  |
| 1363   | Layout 1 | `5f5269e9a394`  |
| 1360   | Layout 1 | `5f5269e9a394`  |
| 1358   | Layout 1 | `5f5269e9a394`  |
| 1355   | Layout 1 | `5f5269e9a394`  |
| 1351   | Layout 1 | `5f5269e9a394`  |
| 1348   | Layout 1 | `5f5269e9a394`  |
| 1346   | Layout 1 | `5f5269e9a394`  |
| 1341   | Layout 1 | `5f5269e9a394`  |
| 1340   | Layout 1 | `5f5269e9a394`  |
| 1338   | Layout 1 | `5f5269e9a394`  |
| 1335   | Layout 1 | `5f5269e9a394`  |
| 1333   | Layout 1 | `5f5269e9a394`  |
| 1329   | Layout 1 | `5f5269e9a394`  |
| 1327   | Layout 1 | `5f5269e9a394`  |
| 1324   | Layout 1 | `5f5269e9a394`  |
| 1321   | Layout 1 | `5f5269e9a394`  |
| 1319   | Layout 1 | `5f5269e9a394`  |
| 1318   | Layout 1 | `5f5269e9a394`  |
| 1316   | Layout 1 | `5f5269e9a394`  |
| 1313   | Layout 1 | `5f5269e9a394`  |
| 1311   | Layout 1 | `5f5269e9a394`  |
| 1309   | Layout 1 | `5f5269e9a394`  |
| 1304   | Layout 1 | `5f5269e9a394`  |
| 1292   | Layout 1 | `5f5269e9a394`  |
| 1286   | Layout 1 | `5f5269e9a394`  |
| 1280   | Layout 1 | `5f5269e9a394`  |
| 1276   | Layout 1 | `5f5269e9a394`  |
| 1267   | Layout 1 | `5f5269e9a394`  |
| 1261   | No file  | `5f5269e9a394`  |
| 1256   | No file  | `5f5269e9a394`  |
| 1250   | No file  | `5f5269e9a394`  |
| 1246   | No file  | `5f5269e9a394`  |
| 1239   | No file  | `5f5269e9a394`  |
| 1230   | No file  | `5f5269e9a394`  |
| 1226   | No file  | `5f5269e9a394`  |
| 1220   | No file  | `5f5269e9a394`  |
| 1217   | No file  | `5f5269e9a394`  |
| 1211   | No file  | `5f5269e9a394`  |
| 1210   | No file  | `5f5269e9a394`  |
| 1208   | No file  | `5f5269e9a394`  |
| 1203   | No file  | `5f5269e9a394`  |
| 1197   | No file  | `5f5269e9a394`  |
| 1194   | No file  | `5f5269e9a394`  |
| 1192   | No file  | `5f5269e9a394`  |
| 1187   | No file  | `5f5269e9a394`  |
| 1183   | No file  | `5f5269e9a394`  |
| 1177   | No file  | `5f5269e9a394`  |
| 1173   | No file  | `5f5269e9a394`  |
| 1167   | No file  | `5f5269e9a394`  |
| 1164   | No file  | `5f5269e9a394`  |
| 1156   | No file  | `5f5269e9a394`  |
| 1149   | No file  | `5f5269e9a394`  |
| 1144   | No file  | `5f5269e9a394`  |
| 1137   | No file  | `5f5269e9a394`  |
| 1132   | No file  | `5f5269e9a394`  |
| 1127   | No file  | `5f5269e9a394`  |
| 1122   | No file  | `5f5269e9a394`  |
| 1118   | No file  | `5f5269e9a394`  |
| 1114   | No file  | `5f5269e9a394`  |
| 1109   | No file  | `5f5269e9a394`  |
| 1102   | No file  | `5f5269e9a394`  |
| 1096   | No file  | `5f5269e9a394`  |
| 1088   | No file  | `5f5269e9a394`  |
| 1081   | No file  | `5f5269e9a394`  |
| 1076   | No file  | `5f5269e9a394`  |
| 1069   | No file  | `5f5269e9a394`  |
| 1064   | No file  | `5f5269e9a394`  |
| 1058   | No file  | `5f5269e9a394`  |
| 1051   | No file  | `5f5269e9a394`  |
| 1044   | No file  | `5f5269e9a394`  |
| 1036   | No file  | `5f5269e9a394`  |
| 1026   | No file  | `5f5269e9a394`  |
| 1016   | No file  | `5f5269e9a394`  |
| 1009   | No file  | `5f5269e9a394`  |
| 1005   | No file  | `5f5269e9a394`  |
| 1000   | No file  | `5f5269e9a394`  |
| 998    | No file  | `5f5269e9a394`  |
| 990    | No file  | `5f5269e9a394`  |
| 979    | No file  | `5f5269e9a394`  |
| 972    | No file  | `5f5269e9a394`  |
| 963    | No file  | `5f5269e9a394`  |
| 955    | No file  | `5f5269e9a394`  |
| 946    | No file  | `5f5269e9a394`  |
| 938    | No file  | `5f5269e9a394`  |
| 927    | No file  | `5f5269e9a394`  |
| 911    | No file  | `5f5269e9a394`  |
| 904    | No file  | `5f5269e9a394`  |
| 899    | No file  | `5f5269e9a394`  |
| 894    | No file  | `5f5269e9a394`  |
| 885    | No file  | `5f5269e9a394`  |
| 879    | No file  | `5f5269e9a394`  |
| 872    | No file  | `5f5269e9a394`  |
| 864    | No file  | `5f5269e9a394`  |
| 855    | No file  | `5f5269e9a394`  |
| 853    | No file  | `5f5269e9a394`  |
| 845    | No file  | `5f5269e9a394`  |
| 837    | No file  | `5f5269e9a394`  |
| 829    | No file  | `5f5269e9a394`  |
| 822    | No file  | `5f5269e9a394`  |
| 814    | No file  | `5f5269e9a394`  |
| 805    | No file  | `5f5269e9a394`  |
| 794    | No file  | `5f5269e9a394`  |
| 787    | No file  | `5f5269e9a394`  |
| 780    | No file  | `5f5269e9a394`  |
| 771    | No file  | `5f5269e9a394`  |
| 760    | No file  | `5f5269e9a394`  |
| 748    | No file  | `5f5269e9a394`  |
| 741    | No file  | `5f5269e9a394`  |
| 736    | No file  | `5f5269e9a394`  |
| 731    | No file  | `5f5269e9a394`  |
| 723    | No file  | `5f5269e9a394`  |
| 711    | No file  | `5f5269e9a394`  |
| 707    | No file  | `5f5269e9a394`  |
| 697    | No file  | `5f5269e9a394`  |
| 689    | No file  | `5f5269e9a394`  |
| 683    | No file  | `5f5269e9a394`  |
| 678    | No file  | `5f5269e9a394`  |
| 670    | No file  | `5f5269e9a394`  |
| 661    | No file  | `5f5269e9a394`  |
| 656    | No file  | `5f5269e9a394`  |
| 652    | No file  | `5f5269e9a394`  |
| 643    | No file  | `5f5269e9a394`  |
| 637    | No file  | `5f5269e9a394`  |
| 630    | No file  | `5f5269e9a394`  |
| 627    | No file  | `5f5269e9a394`  |
| 621    | No file  | `5f5269e9a394`  |
| 617    | No file  | `5f5269e9a394`  |
| 615    | No file  | `5f5269e9a394`  |
| 606    | No file  | `5f5269e9a394`  |
| 599    | No file  | `5f5269e9a394`  |
| 592    | No file  | `5f5269e9a394`  |
| 586    | No file  | `5f5269e9a394`  |
| 577    | No file  | `5f5269e9a394`  |
| 569    | No file  | `5f5269e9a394`  |
| 561    | No file  | `5f5269e9a394`  |
| 554    | No file  | `5f5269e9a394`  |
| 542    | No file  | `5f5269e9a394`  |
| 532    | No file  | `5f5269e9a394`  |
| 531    | No file  | `5f5269e9a394`  |
| 526    | No file  | `5f5269e9a394`  |
| 521    | No file  | `5f5269e9a394`  |
| 517    | No file  | `5f5269e9a394`  |
| 510    | No file  | `5f5269e9a394`  |
| 508    | No file  | `5f5269e9a394`  |
| 504    | No file  | `5f5269e9a394`  |
| 497    | No file  | `5f5269e9a394`  |
| 491    | No file  | `5f5269e9a394`  |
| 485    | No file  | `5f5269e9a394`  |
| 478    | No file  | `5f5269e9a394`  |
| 472    | No file  | `5f5269e9a394`  |
| 466    | No file  | `5f5269e9a394`  |
| 457    | No file  | `5f5269e9a394`  |
| 452    | No file  | `5f5269e9a394`  |
| 449    | No file  | `5f5269e9a394`  |
| 435    | No file  | `5f5269e9a394`  |

<!-- versions:end -->

## Companion Files

| File                               | Required | Role                                                      |
| ---------------------------------- | -------- | --------------------------------------------------------- |
| `employeespawnpositionoffset.dbss` | Required | `spawn_position_key -> (offset, size)` of every row       |
| `employeespawninfo.dbss`           | Optional | Sailors that list each spawn position, for the Sailors column |
| `employeespawninfooffset.dbss`     | Optional | Offset table of `employeespawninfo.dbss`                  |
| `languagedata_en.loc`              | Optional | Region names (LOC type 17, `str_id1` = `region_key`), sailor names and titles (type 6) |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type                      | Field | Notes                                    |
| ------- | ------------------------- | ----- | ---------------------------------------- |
| `+0x00` | u32                       | count | Number of spawn positions (observed: 15) |
| `+0x04` | Spawn Position Row[count] | rows  | See Spawn Position Row                   |

The rows fill the file exactly: 4 + 15 x 34 = 514 bytes on client 3458.

### Spawn Position Row (34 bytes)

| Offset  | Type | Field              | Notes                                                                                    |
| ------- | ---- | ------------------ | ---------------------------------------------------------------------------------------- |
| `+0x00` | u32  | spawn_position_key | Row key; `1` to `5` in Velia, `41` to `45` in Port Epheria, `46` to `50` in Iliya Island |
| `+0x04` | f32  | pos_x              | World X                                                                                  |
| `+0x08` | f32  | pos_y              | World Y (height)                                                                         |
| `+0x0C` | f32  | pos_z              | World Z                                                                                  |
| `+0x10` | f32  | dir_x              | Facing direction, X part                                                                 |
| `+0x14` | f32  | dir_y              | Facing direction, Y part; always `0`                                                     |
| `+0x18` | f32  | dir_z              | Facing direction, Z part                                                                 |
| `+0x1C` | f32  | spawn_distance     | `5000.0` on every row of every client from 1267 to 3561                                   |
| `+0x20` | u16  | region_key         | Region the spot lies in, LOC type 17: `5` Velia, `120` Port Epheria, `182` Iliya Island  |

`(dir_x, dir_y, dir_z)` is a unit vector in the horizontal plane on every row (`dir_x² + dir_z² = 1`, every angle a multiple of 5 degrees, such as `(-0.7071, 0, 0.7071)` and `(0.1736, 0, 0.9848)`), so it reads as the way the sailor faces. The positions are world coordinates in centimetres, like `teleport.dbss` and the waypoint files. Velia's five spots lie within 12 m of each other, Port Epheria's within 28 m and Iliya Island's within 106 m.

### `employeespawnpositionoffset.dbss`

Bare offset table into `employeespawnposition.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                             |
| ------- | ----------------- | ----- | ------------------------------------------------- |
| `+0x00` | u32               | count | Number of offset rows; equals the main file count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                                    |

### Offset Row (12 bytes)

| Offset  | Type | Field              | Notes                                                |
| ------- | ---- | ------------------ | ---------------------------------------------------- |
| `+0x00` | u32  | spawn_position_key | Key of the row it points at                          |
| `+0x04` | u32  | data_offset        | Absolute byte offset in `employeespawnposition.dbss` |
| `+0x08` | u32  | data_size          | Always 34                                            |

The rows are in file order, which is not key order (41, 1, 42, 2, 43, 3, 4, 5, 44, 45, 46 to 50). The parser reads the main file through these rows and checks that every row holds the key of the offset row that points at it.

## Field Names

`spawn_distance` is the `SpawnDistance` column of the
`EmployeeSpawnPosition_Table` sheet, checked in the game code of client 1784.
The sheet of the version 1784 server datasheets holds `5000` on its rows too.
Its unit is not named. As a distance in world units, `5000` is 50 m.

## Notes

- "Employee" in these file names means sailor: the client's sailor windows (`panel_window_sailormanager_all_*.luac`) work on `ToClient_getEmployeeWrapperByIndex`, `getEmployeeKey` and the `__eEmployeeAbility_*` ship stats, and the characters `employeespawninfo.dbss` places here (`59053` to `59072`) are all named Sailor in `characterstatic.dbss` with model `npc/employee_sailor`.
- `employeespawninfo.dbss` rows (one per sailor character, keyed by a u16 character key) hold a sailor key, a u32 count and that many u32 spawn position keys, see [employeespawninfo](employeespawninfo_dbss.md). Examples: character `59061` lists `1` and `41` (Velia and Port Epheria), `59054` lists `46` (Iliya Island only), `59068` lists `44` and `50`. Every key 1 to 5 and 41 to 50 appears there.
- The spawn position keys are their own key space. They overlap employee name IDs in `employeename.dbss` (1 to 60) only by value; nothing links the two.
- The three regions match the towns where sailors can be hired in game: Velia, Port Epheria and Iliya Island.
