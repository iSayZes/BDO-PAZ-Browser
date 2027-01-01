# `siegegovernorcarriagespawn.bss` Format

## Purpose

The Conquest War supply wagon spawns per territory: rows of the wagon's
character key, the territory key, a maximum term, an action index, a list of
start times and a list of spawn position indexes into
[`siegegovernorcarriagespawnposition.bss`](siegegovernorcarriagespawnposition_bss.md).
On client 3482 the three rows are Calpheon, Mediah and Valencia, each
with the Military Supply Wagon (`59670`) and three positions.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `siegegovernorcarriagespawn.bss` | 158   | 3 Row   | 46        |
| 1      | 1743 to 3537   | `siegegovernorcarriagespawn.bss` | 152   | 3 Row   | 44        |

| Layout | File                             | Known          | Unknown    |
| ------ | -------------------------------- | -------------- | ---------- |
| 2      | `siegegovernorcarriagespawn.bss` | 158 B (100.0%) | 0 B (0.0%) |
| 1      | `siegegovernorcarriagespawn.bss` | 152 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `e5da1ec3eabd`  |
| 3561   | Layout 2 | `e5da1ec3eabd`  |
| 3537   | Layout 1 | `e5da1ec3eabd`  |
| 3483   | Layout 1 | `e5da1ec3eabd`  |
| 3482   | Layout 1 | `e5da1ec3eabd`  |
| 3474   | Layout 1 | `e5da1ec3eabd`  |
| 3473   | Layout 1 | `e5da1ec3eabd`  |
| 3464   | Layout 1 | `e5da1ec3eabd`  |
| 3458   | Layout 1 | `e5da1ec3eabd`  |
| 3454   | Layout 1 | `e5da1ec3eabd`  |
| 3444   | Layout 1 | `e5da1ec3eabd`  |
| 3435   | Layout 1 | `e5da1ec3eabd`  |
| 3426   | Layout 1 | `e5da1ec3eabd`  |
| 3418   | Layout 1 | `e5da1ec3eabd`  |
| 3412   | Layout 1 | `e5da1ec3eabd`  |
| 3402   | Layout 1 | `e5da1ec3eabd`  |
| 3396   | Layout 1 | `e5da1ec3eabd`  |
| 3387   | Layout 1 | `e5da1ec3eabd`  |
| 3381   | Layout 1 | `e5da1ec3eabd`  |
| 3373   | Layout 1 | `e5da1ec3eabd`  |
| 3364   | Layout 1 | `e5da1ec3eabd`  |
| 3356   | Layout 1 | `e5da1ec3eabd`  |
| 3349   | Layout 1 | `e5da1ec3eabd`  |
| 3342   | Layout 1 | `e5da1ec3eabd`  |
| 3335   | Layout 1 | `e5da1ec3eabd`  |
| 3326   | Layout 1 | `e5da1ec3eabd`  |
| 3321   | Layout 1 | `e5da1ec3eabd`  |
| 3314   | Layout 1 | `e5da1ec3eabd`  |
| 3303   | Layout 1 | `e5da1ec3eabd`  |
| 3302   | Layout 1 | `e5da1ec3eabd`  |
| 3293   | Layout 1 | `e5da1ec3eabd`  |
| 3283   | Layout 1 | `e5da1ec3eabd`  |
| 3275   | Layout 1 | `e5da1ec3eabd`  |
| 3267   | Layout 1 | `e5da1ec3eabd`  |
| 3258   | Layout 1 | `e5da1ec3eabd`  |
| 3251   | Layout 1 | `e5da1ec3eabd`  |
| 3242   | Layout 1 | `e5da1ec3eabd`  |
| 3235   | Layout 1 | `e5da1ec3eabd`  |
| 3229   | Layout 1 | `e5da1ec3eabd`  |
| 3212   | Layout 1 | `e5da1ec3eabd`  |
| 3203   | Layout 1 | `e5da1ec3eabd`  |
| 3193   | Layout 1 | `e5da1ec3eabd`  |
| 3186   | Layout 1 | `e5da1ec3eabd`  |
| 3177   | Layout 1 | `e5da1ec3eabd`  |
| 3169   | Layout 1 | `e5da1ec3eabd`  |
| 3158   | Layout 1 | `e5da1ec3eabd`  |
| 3151   | Layout 1 | `e5da1ec3eabd`  |
| 3144   | Layout 1 | `e5da1ec3eabd`  |
| 3133   | Layout 1 | `e5da1ec3eabd`  |
| 3125   | Layout 1 | `e5da1ec3eabd`  |
| 3118   | Layout 1 | `e5da1ec3eabd`  |
| 3111   | Layout 1 | `e5da1ec3eabd`  |
| 3103   | Layout 1 | `e5da1ec3eabd`  |
| 3095   | Layout 1 | `e5da1ec3eabd`  |
| 3086   | Layout 1 | `e5da1ec3eabd`  |
| 3072   | Layout 1 | `e5da1ec3eabd`  |
| 3062   | Layout 1 | `e5da1ec3eabd`  |
| 3052   | Layout 1 | `e5da1ec3eabd`  |
| 3045   | Layout 1 | `e5da1ec3eabd`  |
| 3037   | Layout 1 | `e5da1ec3eabd`  |
| 3030   | Layout 1 | `e5da1ec3eabd`  |
| 3021   | Layout 1 | `e5da1ec3eabd`  |
| 3012   | Layout 1 | `e5da1ec3eabd`  |
| 3002   | Layout 1 | `e5da1ec3eabd`  |
| 2995   | Layout 1 | `e5da1ec3eabd`  |
| 2987   | Layout 1 | `e5da1ec3eabd`  |
| 2978   | Layout 1 | `e5da1ec3eabd`  |
| 2970   | Layout 1 | `e5da1ec3eabd`  |
| 2959   | Layout 1 | `e5da1ec3eabd`  |
| 2951   | Layout 1 | `e5da1ec3eabd`  |
| 2942   | Layout 1 | `e5da1ec3eabd`  |
| 2935   | Layout 1 | `e5da1ec3eabd`  |
| 2932   | Layout 1 | `e5da1ec3eabd`  |
| 2923   | Layout 1 | `e5da1ec3eabd`  |
| 2919   | Layout 1 | `e5da1ec3eabd`  |
| 2907   | Layout 1 | `e5da1ec3eabd`  |
| 2900   | Layout 1 | `e5da1ec3eabd`  |
| 2891   | Layout 1 | `e5da1ec3eabd`  |
| 2882   | Layout 1 | `e5da1ec3eabd`  |
| 2872   | Layout 1 | `e5da1ec3eabd`  |
| 2863   | Layout 1 | `e5da1ec3eabd`  |
| 2855   | Layout 1 | `e5da1ec3eabd`  |
| 2849   | Layout 1 | `e5da1ec3eabd`  |
| 2844   | Layout 1 | `e5da1ec3eabd`  |
| 2834   | Layout 1 | `e5da1ec3eabd`  |
| 2825   | Layout 1 | `e5da1ec3eabd`  |
| 2819   | Layout 1 | `e5da1ec3eabd`  |
| 2811   | Layout 1 | `e5da1ec3eabd`  |
| 2803   | Layout 1 | `e5da1ec3eabd`  |
| 2794   | Layout 1 | `e5da1ec3eabd`  |
| 2783   | Layout 1 | `e5da1ec3eabd`  |
| 2774   | Layout 1 | `e5da1ec3eabd`  |
| 2765   | Layout 1 | `e5da1ec3eabd`  |
| 2756   | Layout 1 | `e5da1ec3eabd`  |
| 2750   | Layout 1 | `e5da1ec3eabd`  |
| 2743   | Layout 1 | `e5da1ec3eabd`  |
| 2736   | Layout 1 | `e5da1ec3eabd`  |
| 2726   | Layout 1 | `e5da1ec3eabd`  |
| 2717   | Layout 1 | `e5da1ec3eabd`  |
| 2709   | Layout 1 | `e5da1ec3eabd`  |
| 2703   | Layout 1 | `e5da1ec3eabd`  |
| 2695   | Layout 1 | `e5da1ec3eabd`  |
| 2684   | Layout 1 | `e5da1ec3eabd`  |
| 2672   | Layout 1 | `e5da1ec3eabd`  |
| 2665   | Layout 1 | `e5da1ec3eabd`  |
| 2657   | Layout 1 | `e5da1ec3eabd`  |
| 2649   | Layout 1 | `e5da1ec3eabd`  |
| 2644   | Layout 1 | `e5da1ec3eabd`  |
| 2637   | Layout 1 | `e5da1ec3eabd`  |
| 2629   | Layout 1 | `e5da1ec3eabd`  |
| 2619   | Layout 1 | `e5da1ec3eabd`  |
| 2612   | Layout 1 | `e5da1ec3eabd`  |
| 2606   | Layout 1 | `e5da1ec3eabd`  |
| 2602   | Layout 1 | `e5da1ec3eabd`  |
| 2601   | Layout 1 | `e5da1ec3eabd`  |
| 2592   | Layout 1 | `e5da1ec3eabd`  |
| 2583   | Layout 1 | `e5da1ec3eabd`  |
| 2575   | Layout 1 | `e5da1ec3eabd`  |
| 2567   | Layout 1 | `e5da1ec3eabd`  |
| 2560   | Layout 1 | `e5da1ec3eabd`  |
| 2553   | Layout 1 | `e5da1ec3eabd`  |
| 2545   | Layout 1 | `e5da1ec3eabd`  |
| 2538   | Layout 1 | `e5da1ec3eabd`  |
| 2529   | Layout 1 | `e5da1ec3eabd`  |
| 2519   | Layout 1 | `e5da1ec3eabd`  |
| 2513   | Layout 1 | `e5da1ec3eabd`  |
| 2510   | Layout 1 | `e5da1ec3eabd`  |
| 2507   | Layout 1 | `e5da1ec3eabd`  |
| 2503   | Layout 1 | `e5da1ec3eabd`  |
| 2498   | Layout 1 | `e5da1ec3eabd`  |
| 2492   | Layout 1 | `e5da1ec3eabd`  |
| 2487   | Layout 1 | `e5da1ec3eabd`  |
| 2480   | Layout 1 | `e5da1ec3eabd`  |
| 2474   | Layout 1 | `e5da1ec3eabd`  |
| 2468   | Layout 1 | `e5da1ec3eabd`  |
| 2460   | Layout 1 | `e5da1ec3eabd`  |
| 2453   | Layout 1 | `e5da1ec3eabd`  |
| 2444   | Layout 1 | `e5da1ec3eabd`  |
| 2438   | Layout 1 | `e5da1ec3eabd`  |
| 2434   | Layout 1 | `e5da1ec3eabd`  |
| 2429   | Layout 1 | `e5da1ec3eabd`  |
| 2421   | Layout 1 | `e5da1ec3eabd`  |
| 2414   | Layout 1 | `e5da1ec3eabd`  |
| 2407   | Layout 1 | `e5da1ec3eabd`  |
| 2401   | Layout 1 | `e5da1ec3eabd`  |
| 2397   | Layout 1 | `e5da1ec3eabd`  |
| 2393   | Layout 1 | `e5da1ec3eabd`  |
| 2384   | Layout 1 | `e5da1ec3eabd`  |
| 2378   | Layout 1 | `e5da1ec3eabd`  |
| 2372   | Layout 1 | `e5da1ec3eabd`  |
| 2358   | Layout 1 | `e5da1ec3eabd`  |
| 2352   | Layout 1 | `e5da1ec3eabd`  |
| 2347   | Layout 1 | `e5da1ec3eabd`  |
| 2343   | Layout 1 | `e5da1ec3eabd`  |
| 2335   | Layout 1 | `e5da1ec3eabd`  |
| 2327   | Layout 1 | `e5da1ec3eabd`  |
| 2324   | Layout 1 | `e5da1ec3eabd`  |
| 2319   | Layout 1 | `e5da1ec3eabd`  |
| 2313   | Layout 1 | `e5da1ec3eabd`  |
| 2308   | Layout 1 | `e5da1ec3eabd`  |
| 2302   | Layout 1 | `e5da1ec3eabd`  |
| 2295   | Layout 1 | `e5da1ec3eabd`  |
| 2290   | Layout 1 | `e5da1ec3eabd`  |
| 2284   | Layout 1 | `e5da1ec3eabd`  |
| 2276   | Layout 1 | `e5da1ec3eabd`  |
| 2269   | Layout 1 | `e5da1ec3eabd`  |
| 2259   | Layout 1 | `e5da1ec3eabd`  |
| 2250   | Layout 1 | `e5da1ec3eabd`  |
| 2243   | Layout 1 | `e5da1ec3eabd`  |
| 2235   | Layout 1 | `e5da1ec3eabd`  |
| 2229   | Layout 1 | `e5da1ec3eabd`  |
| 2224   | Layout 1 | `e5da1ec3eabd`  |
| 2218   | Layout 1 | `e5da1ec3eabd`  |
| 2215   | Layout 1 | `e5da1ec3eabd`  |
| 2207   | Layout 1 | `e5da1ec3eabd`  |
| 2203   | Layout 1 | `e5da1ec3eabd`  |
| 2196   | Layout 1 | `e5da1ec3eabd`  |
| 2192   | Layout 1 | `e5da1ec3eabd`  |
| 2189   | Layout 1 | `e5da1ec3eabd`  |
| 2183   | Layout 1 | `e5da1ec3eabd`  |
| 2179   | Layout 1 | `e5da1ec3eabd`  |
| 2171   | Layout 1 | `e5da1ec3eabd`  |
| 2163   | Layout 1 | `e5da1ec3eabd`  |
| 2156   | Layout 1 | `e5da1ec3eabd`  |
| 2151   | Layout 1 | `e5da1ec3eabd`  |
| 2147   | Layout 1 | `e5da1ec3eabd`  |
| 2142   | Layout 1 | `e5da1ec3eabd`  |
| 2138   | Layout 1 | `e5da1ec3eabd`  |
| 2134   | Layout 1 | `e5da1ec3eabd`  |
| 2130   | Layout 1 | `e5da1ec3eabd`  |
| 2122   | Layout 1 | `e5da1ec3eabd`  |
| 2107   | Layout 1 | `e5da1ec3eabd`  |
| 2098   | Layout 1 | `e5da1ec3eabd`  |
| 2089   | Layout 1 | `e5da1ec3eabd`  |
| 2081   | Layout 1 | `e5da1ec3eabd`  |
| 2073   | Layout 1 | `e5da1ec3eabd`  |
| 2067   | Layout 1 | `e5da1ec3eabd`  |
| 2063   | Layout 1 | `e5da1ec3eabd`  |
| 2059   | Layout 1 | `e5da1ec3eabd`  |
| 2052   | Layout 1 | `e5da1ec3eabd`  |
| 2044   | Layout 1 | `e5da1ec3eabd`  |
| 2039   | Layout 1 | `e5da1ec3eabd`  |
| 2032   | Layout 1 | `e5da1ec3eabd`  |
| 2025   | Layout 1 | `e5da1ec3eabd`  |
| 2011   | Layout 1 | `e5da1ec3eabd`  |
| 2005   | Layout 1 | `e5da1ec3eabd`  |
| 2000   | Layout 1 | `e5da1ec3eabd`  |
| 1996   | Layout 1 | `e5da1ec3eabd`  |
| 1991   | Layout 1 | `e5da1ec3eabd`  |
| 1985   | Layout 1 | `e5da1ec3eabd`  |
| 1980   | Layout 1 | `e5da1ec3eabd`  |
| 1969   | Layout 1 | `e5da1ec3eabd`  |
| 1964   | Layout 1 | `e5da1ec3eabd`  |
| 1958   | Layout 1 | `e5da1ec3eabd`  |
| 1950   | Layout 1 | `e5da1ec3eabd`  |
| 1945   | Layout 1 | `e5da1ec3eabd`  |
| 1937   | Layout 1 | `e5da1ec3eabd`  |
| 1933   | Layout 1 | `e5da1ec3eabd`  |
| 1927   | Layout 1 | `e5da1ec3eabd`  |
| 1921   | Layout 1 | `e5da1ec3eabd`  |
| 1914   | Layout 1 | `e5da1ec3eabd`  |
| 1908   | Layout 1 | `e5da1ec3eabd`  |
| 1897   | Layout 1 | `e5da1ec3eabd`  |
| 1892   | Layout 1 | `e5da1ec3eabd`  |
| 1886   | Layout 1 | `e5da1ec3eabd`  |
| 1881   | Layout 1 | `e5da1ec3eabd`  |
| 1871   | Layout 1 | `e5da1ec3eabd`  |
| 1866   | Layout 1 | `e5da1ec3eabd`  |
| 1862   | Layout 1 | `e5da1ec3eabd`  |
| 1854   | Layout 1 | `e5da1ec3eabd`  |
| 1846   | Layout 1 | `e5da1ec3eabd`  |
| 1838   | Layout 1 | `e5da1ec3eabd`  |
| 1832   | Layout 1 | `e5da1ec3eabd`  |
| 1826   | Layout 1 | `e5da1ec3eabd`  |
| 1822   | Layout 1 | `e5da1ec3eabd`  |
| 1818   | Layout 1 | `e5da1ec3eabd`  |
| 1804   | Layout 1 | `e5da1ec3eabd`  |
| 1794   | Layout 1 | `e5da1ec3eabd`  |
| 1790   | Layout 1 | `e5da1ec3eabd`  |
| 1784   | Layout 1 | `e5da1ec3eabd`  |
| 1774   | Layout 1 | `e5da1ec3eabd`  |
| 1771   | Layout 1 | `e5da1ec3eabd`  |
| 1762   | Layout 1 | `e5da1ec3eabd`  |
| 1759   | Layout 1 | `e5da1ec3eabd`  |
| 1754   | Layout 1 | `e5da1ec3eabd`  |
| 1749   | Layout 1 | `e5da1ec3eabd`  |
| 1743   | Layout 1 | `e5da1ec3eabd`  |
| 1737   | No file  | `e5da1ec3eabd`  |
| 1731   | No file  | `e5da1ec3eabd`  |
| 1725   | No file  | `e5da1ec3eabd`  |
| 1717   | No file  | `e5da1ec3eabd`  |
| 1710   | No file  | `e5da1ec3eabd`  |
| 1704   | No file  | `e5da1ec3eabd`  |
| 1698   | No file  | `e5da1ec3eabd`  |
| 1690   | No file  | `e5da1ec3eabd`  |
| 1685   | No file  | `e5da1ec3eabd`  |
| 1680   | No file  | `e5da1ec3eabd`  |
| 1674   | No file  | `e5da1ec3eabd`  |
| 1668   | No file  | `e5da1ec3eabd`  |
| 1659   | No file  | `e5da1ec3eabd`  |
| 1649   | No file  | `e5da1ec3eabd`  |
| 1642   | No file  | `e5da1ec3eabd`  |
| 1636   | No file  | `e5da1ec3eabd`  |
| 1628   | No file  | `e5da1ec3eabd`  |
| 1622   | No file  | `e5da1ec3eabd`  |
| 1614   | No file  | `e5da1ec3eabd`  |
| 1608   | No file  | `e5da1ec3eabd`  |
| 1602   | No file  | `e5da1ec3eabd`  |
| 1598   | No file  | `e5da1ec3eabd`  |
| 1594   | No file  | `e5da1ec3eabd`  |
| 1590   | No file  | `e5da1ec3eabd`  |
| 1587   | No file  | `e5da1ec3eabd`  |
| 1584   | No file  | `e5da1ec3eabd`  |
| 1579   | No file  | `e5da1ec3eabd`  |
| 1572   | No file  | `e5da1ec3eabd`  |
| 1565   | No file  | `e5da1ec3eabd`  |
| 1559   | No file  | `e5da1ec3eabd`  |
| 1554   | No file  | `e5da1ec3eabd`  |
| 1547   | No file  | `e5da1ec3eabd`  |
| 1537   | No file  | `e5da1ec3eabd`  |
| 1529   | No file  | `e5da1ec3eabd`  |
| 1524   | No file  | `e5da1ec3eabd`  |
| 1519   | No file  | `e5da1ec3eabd`  |
| 1509   | No file  | `e5da1ec3eabd`  |
| 1506   | No file  | `e5da1ec3eabd`  |
| 1504   | No file  | `e5da1ec3eabd`  |
| 1500   | No file  | `e5da1ec3eabd`  |
| 1493   | No file  | `e5da1ec3eabd`  |
| 1489   | No file  | `e5da1ec3eabd`  |
| 1485   | No file  | `e5da1ec3eabd`  |
| 1481   | No file  | `e5da1ec3eabd`  |
| 1474   | No file  | `e5da1ec3eabd`  |
| 1466   | No file  | `e5da1ec3eabd`  |
| 1462   | No file  | `e5da1ec3eabd`  |
| 1459   | No file  | `e5da1ec3eabd`  |
| 1453   | No file  | `e5da1ec3eabd`  |
| 1450   | No file  | `e5da1ec3eabd`  |
| 1445   | No file  | `e5da1ec3eabd`  |
| 1439   | No file  | `e5da1ec3eabd`  |
| 1433   | No file  | `e5da1ec3eabd`  |
| 1430   | No file  | `e5da1ec3eabd`  |
| 1426   | No file  | `e5da1ec3eabd`  |
| 1421   | No file  | `e5da1ec3eabd`  |
| 1417   | No file  | `e5da1ec3eabd`  |
| 1416   | No file  | `e5da1ec3eabd`  |
| 1409   | No file  | `e5da1ec3eabd`  |
| 1405   | No file  | `e5da1ec3eabd`  |
| 1401   | No file  | `e5da1ec3eabd`  |
| 1396   | No file  | `e5da1ec3eabd`  |
| 1391   | No file  | `e5da1ec3eabd`  |
| 1390   | No file  | `e5da1ec3eabd`  |
| 1386   | No file  | `e5da1ec3eabd`  |
| 1381   | No file  | `e5da1ec3eabd`  |
| 1379   | No file  | `e5da1ec3eabd`  |
| 1372   | No file  | `e5da1ec3eabd`  |
| 1366   | No file  | `e5da1ec3eabd`  |
| 1364   | No file  | `e5da1ec3eabd`  |
| 1363   | No file  | `e5da1ec3eabd`  |
| 1360   | No file  | `e5da1ec3eabd`  |
| 1358   | No file  | `e5da1ec3eabd`  |
| 1355   | No file  | `e5da1ec3eabd`  |
| 1351   | No file  | `e5da1ec3eabd`  |
| 1348   | No file  | `e5da1ec3eabd`  |
| 1346   | No file  | `e5da1ec3eabd`  |
| 1341   | No file  | `e5da1ec3eabd`  |
| 1340   | No file  | `e5da1ec3eabd`  |
| 1338   | No file  | `e5da1ec3eabd`  |
| 1335   | No file  | `e5da1ec3eabd`  |
| 1333   | No file  | `e5da1ec3eabd`  |
| 1329   | No file  | `e5da1ec3eabd`  |
| 1327   | No file  | `e5da1ec3eabd`  |
| 1324   | No file  | `e5da1ec3eabd`  |
| 1321   | No file  | `e5da1ec3eabd`  |
| 1319   | No file  | `e5da1ec3eabd`  |
| 1318   | No file  | `e5da1ec3eabd`  |
| 1316   | No file  | `e5da1ec3eabd`  |
| 1313   | No file  | `e5da1ec3eabd`  |
| 1311   | No file  | `e5da1ec3eabd`  |
| 1309   | No file  | `e5da1ec3eabd`  |
| 1304   | No file  | `e5da1ec3eabd`  |
| 1292   | No file  | `e5da1ec3eabd`  |
| 1286   | No file  | `e5da1ec3eabd`  |
| 1280   | No file  | `e5da1ec3eabd`  |
| 1276   | No file  | `e5da1ec3eabd`  |
| 1267   | No file  | `e5da1ec3eabd`  |
| 1261   | No file  | `e5da1ec3eabd`  |
| 1256   | No file  | `e5da1ec3eabd`  |
| 1250   | No file  | `e5da1ec3eabd`  |
| 1246   | No file  | `e5da1ec3eabd`  |
| 1239   | No file  | `e5da1ec3eabd`  |
| 1230   | No file  | `e5da1ec3eabd`  |
| 1226   | No file  | `e5da1ec3eabd`  |
| 1220   | No file  | `e5da1ec3eabd`  |
| 1217   | No file  | `e5da1ec3eabd`  |
| 1211   | No file  | `e5da1ec3eabd`  |
| 1210   | No file  | `e5da1ec3eabd`  |
| 1208   | No file  | `e5da1ec3eabd`  |
| 1203   | No file  | `e5da1ec3eabd`  |
| 1197   | No file  | `e5da1ec3eabd`  |
| 1194   | No file  | `e5da1ec3eabd`  |
| 1192   | No file  | `e5da1ec3eabd`  |
| 1187   | No file  | `e5da1ec3eabd`  |
| 1183   | No file  | `e5da1ec3eabd`  |
| 1177   | No file  | `e5da1ec3eabd`  |
| 1173   | No file  | `e5da1ec3eabd`  |
| 1167   | No file  | `e5da1ec3eabd`  |
| 1164   | No file  | `e5da1ec3eabd`  |
| 1156   | No file  | `e5da1ec3eabd`  |
| 1149   | No file  | `e5da1ec3eabd`  |
| 1144   | No file  | `e5da1ec3eabd`  |
| 1137   | No file  | `e5da1ec3eabd`  |
| 1132   | No file  | `e5da1ec3eabd`  |
| 1127   | No file  | `e5da1ec3eabd`  |
| 1122   | No file  | `e5da1ec3eabd`  |
| 1118   | No file  | `e5da1ec3eabd`  |
| 1114   | No file  | `e5da1ec3eabd`  |
| 1109   | No file  | `e5da1ec3eabd`  |
| 1102   | No file  | `e5da1ec3eabd`  |
| 1096   | No file  | `e5da1ec3eabd`  |
| 1088   | No file  | `e5da1ec3eabd`  |
| 1081   | No file  | `e5da1ec3eabd`  |
| 1076   | No file  | `e5da1ec3eabd`  |
| 1069   | No file  | `e5da1ec3eabd`  |
| 1064   | No file  | `e5da1ec3eabd`  |
| 1058   | No file  | `e5da1ec3eabd`  |
| 1051   | No file  | `e5da1ec3eabd`  |
| 1044   | No file  | `e5da1ec3eabd`  |
| 1036   | No file  | `e5da1ec3eabd`  |
| 1026   | No file  | `e5da1ec3eabd`  |
| 1016   | No file  | `e5da1ec3eabd`  |
| 1009   | No file  | `e5da1ec3eabd`  |
| 1005   | No file  | `e5da1ec3eabd`  |
| 1000   | No file  | `e5da1ec3eabd`  |
| 998    | No file  | `e5da1ec3eabd`  |
| 990    | No file  | `e5da1ec3eabd`  |
| 979    | No file  | `e5da1ec3eabd`  |
| 972    | No file  | `e5da1ec3eabd`  |
| 963    | No file  | `e5da1ec3eabd`  |
| 955    | No file  | `e5da1ec3eabd`  |
| 946    | No file  | `e5da1ec3eabd`  |
| 938    | No file  | `e5da1ec3eabd`  |
| 927    | No file  | `e5da1ec3eabd`  |
| 911    | No file  | `e5da1ec3eabd`  |
| 904    | No file  | `e5da1ec3eabd`  |
| 899    | No file  | `e5da1ec3eabd`  |
| 894    | No file  | `e5da1ec3eabd`  |
| 885    | No file  | `e5da1ec3eabd`  |
| 879    | No file  | `e5da1ec3eabd`  |
| 872    | No file  | `e5da1ec3eabd`  |
| 864    | No file  | `e5da1ec3eabd`  |
| 855    | No file  | `e5da1ec3eabd`  |
| 853    | No file  | `e5da1ec3eabd`  |
| 845    | No file  | `e5da1ec3eabd`  |
| 837    | No file  | `e5da1ec3eabd`  |
| 829    | No file  | `e5da1ec3eabd`  |
| 822    | No file  | `e5da1ec3eabd`  |
| 814    | No file  | `e5da1ec3eabd`  |
| 805    | No file  | `e5da1ec3eabd`  |
| 794    | No file  | `e5da1ec3eabd`  |
| 787    | No file  | `e5da1ec3eabd`  |
| 780    | No file  | `e5da1ec3eabd`  |
| 771    | No file  | `e5da1ec3eabd`  |
| 760    | No file  | `e5da1ec3eabd`  |
| 748    | No file  | `e5da1ec3eabd`  |
| 741    | No file  | `e5da1ec3eabd`  |
| 736    | No file  | `e5da1ec3eabd`  |
| 731    | No file  | `e5da1ec3eabd`  |
| 723    | No file  | `e5da1ec3eabd`  |
| 711    | No file  | `e5da1ec3eabd`  |
| 707    | No file  | `e5da1ec3eabd`  |
| 697    | No file  | `e5da1ec3eabd`  |
| 689    | No file  | `e5da1ec3eabd`  |
| 683    | No file  | `e5da1ec3eabd`  |
| 678    | No file  | `e5da1ec3eabd`  |
| 670    | No file  | `e5da1ec3eabd`  |
| 661    | No file  | `e5da1ec3eabd`  |
| 656    | No file  | `e5da1ec3eabd`  |
| 652    | No file  | `e5da1ec3eabd`  |
| 643    | No file  | `e5da1ec3eabd`  |
| 637    | No file  | `e5da1ec3eabd`  |
| 630    | No file  | `e5da1ec3eabd`  |
| 627    | No file  | `e5da1ec3eabd`  |
| 621    | No file  | `e5da1ec3eabd`  |
| 617    | No file  | `e5da1ec3eabd`  |
| 615    | No file  | `e5da1ec3eabd`  |
| 606    | No file  | `e5da1ec3eabd`  |
| 599    | No file  | `e5da1ec3eabd`  |
| 592    | No file  | `e5da1ec3eabd`  |
| 586    | No file  | `e5da1ec3eabd`  |
| 577    | No file  | `e5da1ec3eabd`  |
| 569    | No file  | `e5da1ec3eabd`  |
| 561    | No file  | `e5da1ec3eabd`  |
| 554    | No file  | `e5da1ec3eabd`  |
| 542    | No file  | `e5da1ec3eabd`  |
| 532    | No file  | `e5da1ec3eabd`  |
| 531    | No file  | `e5da1ec3eabd`  |
| 526    | No file  | `e5da1ec3eabd`  |
| 521    | No file  | `e5da1ec3eabd`  |
| 517    | No file  | `e5da1ec3eabd`  |
| 510    | No file  | `e5da1ec3eabd`  |
| 508    | No file  | `e5da1ec3eabd`  |
| 504    | No file  | `e5da1ec3eabd`  |
| 497    | No file  | `e5da1ec3eabd`  |
| 491    | No file  | `e5da1ec3eabd`  |
| 485    | No file  | `e5da1ec3eabd`  |
| 478    | No file  | `e5da1ec3eabd`  |
| 472    | No file  | `e5da1ec3eabd`  |
| 466    | No file  | `e5da1ec3eabd`  |
| 457    | No file  | `e5da1ec3eabd`  |
| 452    | No file  | `e5da1ec3eabd`  |
| 449    | No file  | `e5da1ec3eabd`  |
| 435    | No file  | `e5da1ec3eabd`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                           |
| --------------------- | -------- | -------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Character names (LOC type 6) and territory names (LOC type 12) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                                   |
| ------------------- | -------------- | ------------ | ------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                            |
| `+0x04`             | u32            | row_count    | Number of rows; `0` on clients that ship the file empty |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                                    |
| `rows+0x00`         | String Table   | string_table | See String Table                                        |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends           |
| `string_table+0x04` | u32            | zero         | Always `0`                                              |

### Row (variable: 26 bytes + start times and positions)

| Offset             | Type                      | Field                | Notes                                                                           |
| ------------------ | ------------------------- | -------------------- | ------------------------------------------------------------------------------- |
| `+0x00`            | u32                       | character_key        | `characterstatic.dbss` key of the wagon; `59670` on every row                   |
| `+0x04`            | u16                       | territory_key        | `territoryinfo.bss` key (LOC type 12); one row each                             |
| `+0x06`            | u64                       | max_term             | Seconds: `1800` on every row of client 3482. See Spawn Time                     |
| `+0x0E`            | u32                       | action_index         | `0`, `1`, `2`: the row's place in file order                                    |
| `+0x12`            | u32                       | start_time_count     | Number of start times, `1` on every row of client 3482                          |
| `+0x16`            | u64[start_time_count]     | start_times          | Seconds after the start of the Conquest War: `3600` on every row of client 3482 |
| `start_times+0x00` | u32                       | spawn_position_count | Number of spawn positions, `3` on every row of client 3482                      |
| `start_times+0x04` | u32[spawn_position_count] | spawn_position_list  | `index` values of `siegegovernorcarriagespawnposition.bss`                      |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (variable: 24 bytes + start times and positions)

| Offset             | Type                      | Field                | Notes |
| ------------------ | ------------------------- | -------------------- | ----- |
| `+0x00`            | u16                       | character_key        |       |
| `+0x02`            | u16                       | territory_key        |       |
| `+0x04`            | u64                       | max_term             |       |
| `+0x0C`            | u32                       | action_index         |       |
| `+0x10`            | u32                       | start_time_count     |       |
| `+0x14`            | u64[start_time_count]     | start_times          |       |
| `start_times+0x00` | u32                       | spawn_position_count |       |
| `start_times+0x04` | u32[spawn_position_count] | spawn_position_list  |       |

## Rows

Client 3482, in file order. Every row has `character_key` `59670`
(Military Supply Wagon), `max_term` `1800` and the one start time `3600`.

| `territory_key` | Territory | `action_index` | `spawn_position_list` |
| --------------- | --------- | -------------- | --------------------- |
| 2               | Calpheon  | 0              | 0, 1, 2               |
| 3               | Mediah    | 1              | 3, 4, 5               |
| 4               | Valencia  | 2              | 6, 7, 8               |

## Field Names

The `MajorSiegeTankSpawn` sheet of the version 1784 server datasheets has the
columns `MajorSiegeRegion`, `CharacterKey`, `ActionIndex`, `StartTime`,
`MaxTerm` and `IndexPosition` and three rows. Client 1784 ships the file empty,
so the field order comes from the game code of client 1784, which reads
`MaxTerm` before `ActionIndex` and `StartTime` as a list, and the values are
checked against client 3482: `CharacterKey` (`59670`), `MajorSiegeRegion` (`2`,
`3`, `4`), `ActionIndex` (`0`, `1`, `2`) and `IndexPosition` (`0,1,2`, `3,4,5`,
`6,7,8`) match all three rows. The two times differ: the sheet has `StartTime`
`7200` and `MaxTerm` `3600`, the file `3600` and `1800`. The decompiled version
1784 server code (client 1784) names the members
`MajorSiegeTankSpawnStaticStatus _territoryKey`, `_characterKey`, `_startTime`
and `_spawnPositionList`. The server calls the wagon a tank (`MajorSiegeTank`);
the client file name calls it the governor's carriage.

## Spawn Time

The Pearl Abyss console notice
([board 13255](https://blackdesert.pearlabyss.com/Console/en-us/News/Notice/Detail?_boardNo=13255))
says the Military Supply Wagon spawns at a random time between 1 hour and
1 hour 30 minutes after the start of the Conquest War. In seconds that is the
start time `3600` plus up to `max_term` `1800`.

## Notes

- Clients up to 2923 ship the file with `row_count` `0`, client 2932 and
  later hold the three rows.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/siegeobject_tables.py`:
  the territory with its name first, then the wagon with its name and the
  other fields.
