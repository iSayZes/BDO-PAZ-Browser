# `monsterselfmanager.bss` Format

## Purpose

A PABR list of monster characters, each with the radius in which it looks for
players. On client 3482 it holds 40 rows, all of the Great Ocean and its
pirates: sea monsters (Nineshark, Black Rust, Candidum, Hekaru, Ocean Stalker,
Saltwater Crocodile, Lyngbakr and their Young versions), the Goldmont Small,
Medium and Large Battleships, the Cursed Pirate Ship and the Cox Pirates'
Shadow Ghost, Barrack and Pirate Flag. The radius is `10000` on every row.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------ | ----- | ------- | --------- |
| 2      | 3561 and later | `monsterselfmanager.bss` | 340   | 40 Row  | 8         |
| 1      | 2000 to 3537   | `monsterselfmanager.bss` | 260   | 40 Row  | 6         |

| Layout | File                     | Known          | Unknown    |
| ------ | ------------------------ | -------------- | ---------- |
| 2      | `monsterselfmanager.bss` | 340 B (100.0%) | 0 B (0.0%) |
| 1      | `monsterselfmanager.bss` | 260 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `15b1c7a2e0ae`  |
| 3561   | Layout 2 | `15b1c7a2e0ae`  |
| 3537   | Layout 1 | `15b1c7a2e0ae`  |
| 3483   | Layout 1 | `15b1c7a2e0ae`  |
| 3482   | Layout 1 | `15b1c7a2e0ae`  |
| 3474   | Layout 1 | `15b1c7a2e0ae`  |
| 3473   | Layout 1 | `15b1c7a2e0ae`  |
| 3464   | Layout 1 | `15b1c7a2e0ae`  |
| 3458   | Layout 1 | `15b1c7a2e0ae`  |
| 3454   | Layout 1 | `15b1c7a2e0ae`  |
| 3444   | Layout 1 | `15b1c7a2e0ae`  |
| 3435   | Layout 1 | `15b1c7a2e0ae`  |
| 3426   | Layout 1 | `15b1c7a2e0ae`  |
| 3418   | Layout 1 | `15b1c7a2e0ae`  |
| 3412   | Layout 1 | `15b1c7a2e0ae`  |
| 3402   | Layout 1 | `15b1c7a2e0ae`  |
| 3396   | Layout 1 | `15b1c7a2e0ae`  |
| 3387   | Layout 1 | `15b1c7a2e0ae`  |
| 3381   | Layout 1 | `15b1c7a2e0ae`  |
| 3373   | Layout 1 | `15b1c7a2e0ae`  |
| 3364   | Layout 1 | `15b1c7a2e0ae`  |
| 3356   | Layout 1 | `15b1c7a2e0ae`  |
| 3349   | Layout 1 | `15b1c7a2e0ae`  |
| 3342   | Layout 1 | `15b1c7a2e0ae`  |
| 3335   | Layout 1 | `15b1c7a2e0ae`  |
| 3326   | Layout 1 | `15b1c7a2e0ae`  |
| 3321   | Layout 1 | `15b1c7a2e0ae`  |
| 3314   | Layout 1 | `15b1c7a2e0ae`  |
| 3303   | Layout 1 | `15b1c7a2e0ae`  |
| 3302   | Layout 1 | `15b1c7a2e0ae`  |
| 3293   | Layout 1 | `15b1c7a2e0ae`  |
| 3283   | Layout 1 | `15b1c7a2e0ae`  |
| 3275   | Layout 1 | `15b1c7a2e0ae`  |
| 3267   | Layout 1 | `15b1c7a2e0ae`  |
| 3258   | Layout 1 | `15b1c7a2e0ae`  |
| 3251   | Layout 1 | `15b1c7a2e0ae`  |
| 3242   | Layout 1 | `15b1c7a2e0ae`  |
| 3235   | Layout 1 | `15b1c7a2e0ae`  |
| 3229   | Layout 1 | `15b1c7a2e0ae`  |
| 3212   | Layout 1 | `15b1c7a2e0ae`  |
| 3203   | Layout 1 | `15b1c7a2e0ae`  |
| 3193   | Layout 1 | `15b1c7a2e0ae`  |
| 3186   | Layout 1 | `15b1c7a2e0ae`  |
| 3177   | Layout 1 | `15b1c7a2e0ae`  |
| 3169   | Layout 1 | `15b1c7a2e0ae`  |
| 3158   | Layout 1 | `15b1c7a2e0ae`  |
| 3151   | Layout 1 | `15b1c7a2e0ae`  |
| 3144   | Layout 1 | `15b1c7a2e0ae`  |
| 3133   | Layout 1 | `15b1c7a2e0ae`  |
| 3125   | Layout 1 | `15b1c7a2e0ae`  |
| 3118   | Layout 1 | `15b1c7a2e0ae`  |
| 3111   | Layout 1 | `15b1c7a2e0ae`  |
| 3103   | Layout 1 | `15b1c7a2e0ae`  |
| 3095   | Layout 1 | `15b1c7a2e0ae`  |
| 3086   | Layout 1 | `15b1c7a2e0ae`  |
| 3072   | Layout 1 | `15b1c7a2e0ae`  |
| 3062   | Layout 1 | `15b1c7a2e0ae`  |
| 3052   | Layout 1 | `15b1c7a2e0ae`  |
| 3045   | Layout 1 | `15b1c7a2e0ae`  |
| 3037   | Layout 1 | `15b1c7a2e0ae`  |
| 3030   | Layout 1 | `15b1c7a2e0ae`  |
| 3021   | Layout 1 | `15b1c7a2e0ae`  |
| 3012   | Layout 1 | `15b1c7a2e0ae`  |
| 3002   | Layout 1 | `15b1c7a2e0ae`  |
| 2995   | Layout 1 | `15b1c7a2e0ae`  |
| 2987   | Layout 1 | `15b1c7a2e0ae`  |
| 2978   | Layout 1 | `15b1c7a2e0ae`  |
| 2970   | Layout 1 | `15b1c7a2e0ae`  |
| 2959   | Layout 1 | `15b1c7a2e0ae`  |
| 2951   | Layout 1 | `15b1c7a2e0ae`  |
| 2942   | Layout 1 | `15b1c7a2e0ae`  |
| 2935   | Layout 1 | `15b1c7a2e0ae`  |
| 2932   | Layout 1 | `15b1c7a2e0ae`  |
| 2923   | Layout 1 | `15b1c7a2e0ae`  |
| 2919   | Layout 1 | `15b1c7a2e0ae`  |
| 2907   | Layout 1 | `15b1c7a2e0ae`  |
| 2900   | Layout 1 | `15b1c7a2e0ae`  |
| 2891   | Layout 1 | `15b1c7a2e0ae`  |
| 2882   | Layout 1 | `15b1c7a2e0ae`  |
| 2872   | Layout 1 | `15b1c7a2e0ae`  |
| 2863   | Layout 1 | `15b1c7a2e0ae`  |
| 2855   | Layout 1 | `15b1c7a2e0ae`  |
| 2849   | Layout 1 | `15b1c7a2e0ae`  |
| 2844   | Layout 1 | `15b1c7a2e0ae`  |
| 2834   | Layout 1 | `15b1c7a2e0ae`  |
| 2825   | Layout 1 | `15b1c7a2e0ae`  |
| 2819   | Layout 1 | `15b1c7a2e0ae`  |
| 2811   | Layout 1 | `15b1c7a2e0ae`  |
| 2803   | Layout 1 | `15b1c7a2e0ae`  |
| 2794   | Layout 1 | `15b1c7a2e0ae`  |
| 2783   | Layout 1 | `15b1c7a2e0ae`  |
| 2774   | Layout 1 | `15b1c7a2e0ae`  |
| 2765   | Layout 1 | `15b1c7a2e0ae`  |
| 2756   | Layout 1 | `15b1c7a2e0ae`  |
| 2750   | Layout 1 | `15b1c7a2e0ae`  |
| 2743   | Layout 1 | `15b1c7a2e0ae`  |
| 2736   | Layout 1 | `15b1c7a2e0ae`  |
| 2726   | Layout 1 | `15b1c7a2e0ae`  |
| 2717   | Layout 1 | `15b1c7a2e0ae`  |
| 2709   | Layout 1 | `15b1c7a2e0ae`  |
| 2703   | Layout 1 | `15b1c7a2e0ae`  |
| 2695   | Layout 1 | `15b1c7a2e0ae`  |
| 2684   | Layout 1 | `15b1c7a2e0ae`  |
| 2672   | Layout 1 | `15b1c7a2e0ae`  |
| 2665   | Layout 1 | `15b1c7a2e0ae`  |
| 2657   | Layout 1 | `15b1c7a2e0ae`  |
| 2649   | Layout 1 | `15b1c7a2e0ae`  |
| 2644   | Layout 1 | `15b1c7a2e0ae`  |
| 2637   | Layout 1 | `15b1c7a2e0ae`  |
| 2629   | Layout 1 | `15b1c7a2e0ae`  |
| 2619   | Layout 1 | `15b1c7a2e0ae`  |
| 2612   | Layout 1 | `15b1c7a2e0ae`  |
| 2606   | Layout 1 | `15b1c7a2e0ae`  |
| 2602   | Layout 1 | `15b1c7a2e0ae`  |
| 2601   | Layout 1 | `15b1c7a2e0ae`  |
| 2592   | Layout 1 | `15b1c7a2e0ae`  |
| 2583   | Layout 1 | `15b1c7a2e0ae`  |
| 2575   | Layout 1 | `15b1c7a2e0ae`  |
| 2567   | Layout 1 | `15b1c7a2e0ae`  |
| 2560   | Layout 1 | `15b1c7a2e0ae`  |
| 2553   | Layout 1 | `15b1c7a2e0ae`  |
| 2545   | Layout 1 | `15b1c7a2e0ae`  |
| 2538   | Layout 1 | `15b1c7a2e0ae`  |
| 2529   | Layout 1 | `15b1c7a2e0ae`  |
| 2519   | Layout 1 | `15b1c7a2e0ae`  |
| 2513   | Layout 1 | `15b1c7a2e0ae`  |
| 2510   | Layout 1 | `15b1c7a2e0ae`  |
| 2507   | Layout 1 | `15b1c7a2e0ae`  |
| 2503   | Layout 1 | `15b1c7a2e0ae`  |
| 2498   | Layout 1 | `15b1c7a2e0ae`  |
| 2492   | Layout 1 | `15b1c7a2e0ae`  |
| 2487   | Layout 1 | `15b1c7a2e0ae`  |
| 2480   | Layout 1 | `15b1c7a2e0ae`  |
| 2474   | Layout 1 | `15b1c7a2e0ae`  |
| 2468   | Layout 1 | `15b1c7a2e0ae`  |
| 2460   | Layout 1 | `15b1c7a2e0ae`  |
| 2453   | Layout 1 | `15b1c7a2e0ae`  |
| 2444   | Layout 1 | `15b1c7a2e0ae`  |
| 2438   | Layout 1 | `15b1c7a2e0ae`  |
| 2434   | Layout 1 | `15b1c7a2e0ae`  |
| 2429   | Layout 1 | `15b1c7a2e0ae`  |
| 2421   | Layout 1 | `15b1c7a2e0ae`  |
| 2414   | Layout 1 | `15b1c7a2e0ae`  |
| 2407   | Layout 1 | `15b1c7a2e0ae`  |
| 2401   | Layout 1 | `15b1c7a2e0ae`  |
| 2397   | Layout 1 | `15b1c7a2e0ae`  |
| 2393   | Layout 1 | `15b1c7a2e0ae`  |
| 2384   | Layout 1 | `15b1c7a2e0ae`  |
| 2378   | Layout 1 | `15b1c7a2e0ae`  |
| 2372   | Layout 1 | `15b1c7a2e0ae`  |
| 2358   | Layout 1 | `15b1c7a2e0ae`  |
| 2352   | Layout 1 | `15b1c7a2e0ae`  |
| 2347   | Layout 1 | `15b1c7a2e0ae`  |
| 2343   | Layout 1 | `15b1c7a2e0ae`  |
| 2335   | Layout 1 | `15b1c7a2e0ae`  |
| 2327   | Layout 1 | `15b1c7a2e0ae`  |
| 2324   | Layout 1 | `15b1c7a2e0ae`  |
| 2319   | Layout 1 | `15b1c7a2e0ae`  |
| 2313   | Layout 1 | `15b1c7a2e0ae`  |
| 2308   | Layout 1 | `15b1c7a2e0ae`  |
| 2302   | Layout 1 | `15b1c7a2e0ae`  |
| 2295   | Layout 1 | `15b1c7a2e0ae`  |
| 2290   | Layout 1 | `15b1c7a2e0ae`  |
| 2284   | Layout 1 | `15b1c7a2e0ae`  |
| 2276   | Layout 1 | `15b1c7a2e0ae`  |
| 2269   | Layout 1 | `15b1c7a2e0ae`  |
| 2259   | Layout 1 | `15b1c7a2e0ae`  |
| 2250   | Layout 1 | `15b1c7a2e0ae`  |
| 2243   | Layout 1 | `15b1c7a2e0ae`  |
| 2235   | Layout 1 | `15b1c7a2e0ae`  |
| 2229   | Layout 1 | `15b1c7a2e0ae`  |
| 2224   | Layout 1 | `15b1c7a2e0ae`  |
| 2218   | Layout 1 | `15b1c7a2e0ae`  |
| 2215   | Layout 1 | `15b1c7a2e0ae`  |
| 2207   | Layout 1 | `15b1c7a2e0ae`  |
| 2203   | Layout 1 | `15b1c7a2e0ae`  |
| 2196   | Layout 1 | `15b1c7a2e0ae`  |
| 2192   | Layout 1 | `15b1c7a2e0ae`  |
| 2189   | Layout 1 | `15b1c7a2e0ae`  |
| 2183   | Layout 1 | `15b1c7a2e0ae`  |
| 2179   | Layout 1 | `15b1c7a2e0ae`  |
| 2171   | Layout 1 | `15b1c7a2e0ae`  |
| 2163   | Layout 1 | `15b1c7a2e0ae`  |
| 2156   | Layout 1 | `15b1c7a2e0ae`  |
| 2151   | Layout 1 | `15b1c7a2e0ae`  |
| 2147   | Layout 1 | `15b1c7a2e0ae`  |
| 2142   | Layout 1 | `15b1c7a2e0ae`  |
| 2138   | Layout 1 | `15b1c7a2e0ae`  |
| 2134   | Layout 1 | `15b1c7a2e0ae`  |
| 2130   | Layout 1 | `15b1c7a2e0ae`  |
| 2122   | Layout 1 | `15b1c7a2e0ae`  |
| 2107   | Layout 1 | `15b1c7a2e0ae`  |
| 2098   | Layout 1 | `15b1c7a2e0ae`  |
| 2089   | Layout 1 | `15b1c7a2e0ae`  |
| 2081   | Layout 1 | `15b1c7a2e0ae`  |
| 2073   | Layout 1 | `15b1c7a2e0ae`  |
| 2067   | Layout 1 | `15b1c7a2e0ae`  |
| 2063   | Layout 1 | `15b1c7a2e0ae`  |
| 2059   | Layout 1 | `15b1c7a2e0ae`  |
| 2052   | Layout 1 | `15b1c7a2e0ae`  |
| 2044   | Layout 1 | `15b1c7a2e0ae`  |
| 2039   | Layout 1 | `15b1c7a2e0ae`  |
| 2032   | Layout 1 | `15b1c7a2e0ae`  |
| 2025   | Layout 1 | `15b1c7a2e0ae`  |
| 2011   | Layout 1 | `15b1c7a2e0ae`  |
| 2005   | Layout 1 | `15b1c7a2e0ae`  |
| 2000   | Layout 1 | `15b1c7a2e0ae`  |
| 1996   | No file  | `15b1c7a2e0ae`  |
| 1991   | No file  | `15b1c7a2e0ae`  |
| 1985   | No file  | `15b1c7a2e0ae`  |
| 1980   | No file  | `15b1c7a2e0ae`  |
| 1969   | No file  | `15b1c7a2e0ae`  |
| 1964   | No file  | `15b1c7a2e0ae`  |
| 1958   | No file  | `15b1c7a2e0ae`  |
| 1950   | No file  | `15b1c7a2e0ae`  |
| 1945   | No file  | `15b1c7a2e0ae`  |
| 1937   | No file  | `15b1c7a2e0ae`  |
| 1933   | No file  | `15b1c7a2e0ae`  |
| 1927   | No file  | `15b1c7a2e0ae`  |
| 1921   | No file  | `15b1c7a2e0ae`  |
| 1914   | No file  | `15b1c7a2e0ae`  |
| 1908   | No file  | `15b1c7a2e0ae`  |
| 1897   | No file  | `15b1c7a2e0ae`  |
| 1892   | No file  | `15b1c7a2e0ae`  |
| 1886   | No file  | `15b1c7a2e0ae`  |
| 1881   | No file  | `15b1c7a2e0ae`  |
| 1871   | No file  | `15b1c7a2e0ae`  |
| 1866   | No file  | `15b1c7a2e0ae`  |
| 1862   | No file  | `15b1c7a2e0ae`  |
| 1854   | No file  | `15b1c7a2e0ae`  |
| 1846   | No file  | `15b1c7a2e0ae`  |
| 1838   | No file  | `15b1c7a2e0ae`  |
| 1832   | No file  | `15b1c7a2e0ae`  |
| 1826   | No file  | `15b1c7a2e0ae`  |
| 1822   | No file  | `15b1c7a2e0ae`  |
| 1818   | No file  | `15b1c7a2e0ae`  |
| 1804   | No file  | `15b1c7a2e0ae`  |
| 1794   | No file  | `15b1c7a2e0ae`  |
| 1790   | No file  | `15b1c7a2e0ae`  |
| 1784   | No file  | `15b1c7a2e0ae`  |
| 1774   | No file  | `15b1c7a2e0ae`  |
| 1771   | No file  | `15b1c7a2e0ae`  |
| 1762   | No file  | `15b1c7a2e0ae`  |
| 1759   | No file  | `15b1c7a2e0ae`  |
| 1754   | No file  | `15b1c7a2e0ae`  |
| 1749   | No file  | `15b1c7a2e0ae`  |
| 1743   | No file  | `15b1c7a2e0ae`  |
| 1737   | No file  | `15b1c7a2e0ae`  |
| 1731   | No file  | `15b1c7a2e0ae`  |
| 1725   | No file  | `15b1c7a2e0ae`  |
| 1717   | No file  | `15b1c7a2e0ae`  |
| 1710   | No file  | `15b1c7a2e0ae`  |
| 1704   | No file  | `15b1c7a2e0ae`  |
| 1698   | No file  | `15b1c7a2e0ae`  |
| 1690   | No file  | `15b1c7a2e0ae`  |
| 1685   | No file  | `15b1c7a2e0ae`  |
| 1680   | No file  | `15b1c7a2e0ae`  |
| 1674   | No file  | `15b1c7a2e0ae`  |
| 1668   | No file  | `15b1c7a2e0ae`  |
| 1659   | No file  | `15b1c7a2e0ae`  |
| 1649   | No file  | `15b1c7a2e0ae`  |
| 1642   | No file  | `15b1c7a2e0ae`  |
| 1636   | No file  | `15b1c7a2e0ae`  |
| 1628   | No file  | `15b1c7a2e0ae`  |
| 1622   | No file  | `15b1c7a2e0ae`  |
| 1614   | No file  | `15b1c7a2e0ae`  |
| 1608   | No file  | `15b1c7a2e0ae`  |
| 1602   | No file  | `15b1c7a2e0ae`  |
| 1598   | No file  | `15b1c7a2e0ae`  |
| 1594   | No file  | `15b1c7a2e0ae`  |
| 1590   | No file  | `15b1c7a2e0ae`  |
| 1587   | No file  | `15b1c7a2e0ae`  |
| 1584   | No file  | `15b1c7a2e0ae`  |
| 1579   | No file  | `15b1c7a2e0ae`  |
| 1572   | No file  | `15b1c7a2e0ae`  |
| 1565   | No file  | `15b1c7a2e0ae`  |
| 1559   | No file  | `15b1c7a2e0ae`  |
| 1554   | No file  | `15b1c7a2e0ae`  |
| 1547   | No file  | `15b1c7a2e0ae`  |
| 1537   | No file  | `15b1c7a2e0ae`  |
| 1529   | No file  | `15b1c7a2e0ae`  |
| 1524   | No file  | `15b1c7a2e0ae`  |
| 1519   | No file  | `15b1c7a2e0ae`  |
| 1509   | No file  | `15b1c7a2e0ae`  |
| 1506   | No file  | `15b1c7a2e0ae`  |
| 1504   | No file  | `15b1c7a2e0ae`  |
| 1500   | No file  | `15b1c7a2e0ae`  |
| 1493   | No file  | `15b1c7a2e0ae`  |
| 1489   | No file  | `15b1c7a2e0ae`  |
| 1485   | No file  | `15b1c7a2e0ae`  |
| 1481   | No file  | `15b1c7a2e0ae`  |
| 1474   | No file  | `15b1c7a2e0ae`  |
| 1466   | No file  | `15b1c7a2e0ae`  |
| 1462   | No file  | `15b1c7a2e0ae`  |
| 1459   | No file  | `15b1c7a2e0ae`  |
| 1453   | No file  | `15b1c7a2e0ae`  |
| 1450   | No file  | `15b1c7a2e0ae`  |
| 1445   | No file  | `15b1c7a2e0ae`  |
| 1439   | No file  | `15b1c7a2e0ae`  |
| 1433   | No file  | `15b1c7a2e0ae`  |
| 1430   | No file  | `15b1c7a2e0ae`  |
| 1426   | No file  | `15b1c7a2e0ae`  |
| 1421   | No file  | `15b1c7a2e0ae`  |
| 1417   | No file  | `15b1c7a2e0ae`  |
| 1416   | No file  | `15b1c7a2e0ae`  |
| 1409   | No file  | `15b1c7a2e0ae`  |
| 1405   | No file  | `15b1c7a2e0ae`  |
| 1401   | No file  | `15b1c7a2e0ae`  |
| 1396   | No file  | `15b1c7a2e0ae`  |
| 1391   | No file  | `15b1c7a2e0ae`  |
| 1390   | No file  | `15b1c7a2e0ae`  |
| 1386   | No file  | `15b1c7a2e0ae`  |
| 1381   | No file  | `15b1c7a2e0ae`  |
| 1379   | No file  | `15b1c7a2e0ae`  |
| 1372   | No file  | `15b1c7a2e0ae`  |
| 1366   | No file  | `15b1c7a2e0ae`  |
| 1364   | No file  | `15b1c7a2e0ae`  |
| 1363   | No file  | `15b1c7a2e0ae`  |
| 1360   | No file  | `15b1c7a2e0ae`  |
| 1358   | No file  | `15b1c7a2e0ae`  |
| 1355   | No file  | `15b1c7a2e0ae`  |
| 1351   | No file  | `15b1c7a2e0ae`  |
| 1348   | No file  | `15b1c7a2e0ae`  |
| 1346   | No file  | `15b1c7a2e0ae`  |
| 1341   | No file  | `15b1c7a2e0ae`  |
| 1340   | No file  | `15b1c7a2e0ae`  |
| 1338   | No file  | `15b1c7a2e0ae`  |
| 1335   | No file  | `15b1c7a2e0ae`  |
| 1333   | No file  | `15b1c7a2e0ae`  |
| 1329   | No file  | `15b1c7a2e0ae`  |
| 1327   | No file  | `15b1c7a2e0ae`  |
| 1324   | No file  | `15b1c7a2e0ae`  |
| 1321   | No file  | `15b1c7a2e0ae`  |
| 1319   | No file  | `15b1c7a2e0ae`  |
| 1318   | No file  | `15b1c7a2e0ae`  |
| 1316   | No file  | `15b1c7a2e0ae`  |
| 1313   | No file  | `15b1c7a2e0ae`  |
| 1311   | No file  | `15b1c7a2e0ae`  |
| 1309   | No file  | `15b1c7a2e0ae`  |
| 1304   | No file  | `15b1c7a2e0ae`  |
| 1292   | No file  | `15b1c7a2e0ae`  |
| 1286   | No file  | `15b1c7a2e0ae`  |
| 1280   | No file  | `15b1c7a2e0ae`  |
| 1276   | No file  | `15b1c7a2e0ae`  |
| 1267   | No file  | `15b1c7a2e0ae`  |
| 1261   | No file  | `15b1c7a2e0ae`  |
| 1256   | No file  | `15b1c7a2e0ae`  |
| 1250   | No file  | `15b1c7a2e0ae`  |
| 1246   | No file  | `15b1c7a2e0ae`  |
| 1239   | No file  | `15b1c7a2e0ae`  |
| 1230   | No file  | `15b1c7a2e0ae`  |
| 1226   | No file  | `15b1c7a2e0ae`  |
| 1220   | No file  | `15b1c7a2e0ae`  |
| 1217   | No file  | `15b1c7a2e0ae`  |
| 1211   | No file  | `15b1c7a2e0ae`  |
| 1210   | No file  | `15b1c7a2e0ae`  |
| 1208   | No file  | `15b1c7a2e0ae`  |
| 1203   | No file  | `15b1c7a2e0ae`  |
| 1197   | No file  | `15b1c7a2e0ae`  |
| 1194   | No file  | `15b1c7a2e0ae`  |
| 1192   | No file  | `15b1c7a2e0ae`  |
| 1187   | No file  | `15b1c7a2e0ae`  |
| 1183   | No file  | `15b1c7a2e0ae`  |
| 1177   | No file  | `15b1c7a2e0ae`  |
| 1173   | No file  | `15b1c7a2e0ae`  |
| 1167   | No file  | `15b1c7a2e0ae`  |
| 1164   | No file  | `15b1c7a2e0ae`  |
| 1156   | No file  | `15b1c7a2e0ae`  |
| 1149   | No file  | `15b1c7a2e0ae`  |
| 1144   | No file  | `15b1c7a2e0ae`  |
| 1137   | No file  | `15b1c7a2e0ae`  |
| 1132   | No file  | `15b1c7a2e0ae`  |
| 1127   | No file  | `15b1c7a2e0ae`  |
| 1122   | No file  | `15b1c7a2e0ae`  |
| 1118   | No file  | `15b1c7a2e0ae`  |
| 1114   | No file  | `15b1c7a2e0ae`  |
| 1109   | No file  | `15b1c7a2e0ae`  |
| 1102   | No file  | `15b1c7a2e0ae`  |
| 1096   | No file  | `15b1c7a2e0ae`  |
| 1088   | No file  | `15b1c7a2e0ae`  |
| 1081   | No file  | `15b1c7a2e0ae`  |
| 1076   | No file  | `15b1c7a2e0ae`  |
| 1069   | No file  | `15b1c7a2e0ae`  |
| 1064   | No file  | `15b1c7a2e0ae`  |
| 1058   | No file  | `15b1c7a2e0ae`  |
| 1051   | No file  | `15b1c7a2e0ae`  |
| 1044   | No file  | `15b1c7a2e0ae`  |
| 1036   | No file  | `15b1c7a2e0ae`  |
| 1026   | No file  | `15b1c7a2e0ae`  |
| 1016   | No file  | `15b1c7a2e0ae`  |
| 1009   | No file  | `15b1c7a2e0ae`  |
| 1005   | No file  | `15b1c7a2e0ae`  |
| 1000   | No file  | `15b1c7a2e0ae`  |
| 998    | No file  | `15b1c7a2e0ae`  |
| 990    | No file  | `15b1c7a2e0ae`  |
| 979    | No file  | `15b1c7a2e0ae`  |
| 972    | No file  | `15b1c7a2e0ae`  |
| 963    | No file  | `15b1c7a2e0ae`  |
| 955    | No file  | `15b1c7a2e0ae`  |
| 946    | No file  | `15b1c7a2e0ae`  |
| 938    | No file  | `15b1c7a2e0ae`  |
| 927    | No file  | `15b1c7a2e0ae`  |
| 911    | No file  | `15b1c7a2e0ae`  |
| 904    | No file  | `15b1c7a2e0ae`  |
| 899    | No file  | `15b1c7a2e0ae`  |
| 894    | No file  | `15b1c7a2e0ae`  |
| 885    | No file  | `15b1c7a2e0ae`  |
| 879    | No file  | `15b1c7a2e0ae`  |
| 872    | No file  | `15b1c7a2e0ae`  |
| 864    | No file  | `15b1c7a2e0ae`  |
| 855    | No file  | `15b1c7a2e0ae`  |
| 853    | No file  | `15b1c7a2e0ae`  |
| 845    | No file  | `15b1c7a2e0ae`  |
| 837    | No file  | `15b1c7a2e0ae`  |
| 829    | No file  | `15b1c7a2e0ae`  |
| 822    | No file  | `15b1c7a2e0ae`  |
| 814    | No file  | `15b1c7a2e0ae`  |
| 805    | No file  | `15b1c7a2e0ae`  |
| 794    | No file  | `15b1c7a2e0ae`  |
| 787    | No file  | `15b1c7a2e0ae`  |
| 780    | No file  | `15b1c7a2e0ae`  |
| 771    | No file  | `15b1c7a2e0ae`  |
| 760    | No file  | `15b1c7a2e0ae`  |
| 748    | No file  | `15b1c7a2e0ae`  |
| 741    | No file  | `15b1c7a2e0ae`  |
| 736    | No file  | `15b1c7a2e0ae`  |
| 731    | No file  | `15b1c7a2e0ae`  |
| 723    | No file  | `15b1c7a2e0ae`  |
| 711    | No file  | `15b1c7a2e0ae`  |
| 707    | No file  | `15b1c7a2e0ae`  |
| 697    | No file  | `15b1c7a2e0ae`  |
| 689    | No file  | `15b1c7a2e0ae`  |
| 683    | No file  | `15b1c7a2e0ae`  |
| 678    | No file  | `15b1c7a2e0ae`  |
| 670    | No file  | `15b1c7a2e0ae`  |
| 661    | No file  | `15b1c7a2e0ae`  |
| 656    | No file  | `15b1c7a2e0ae`  |
| 652    | No file  | `15b1c7a2e0ae`  |
| 643    | No file  | `15b1c7a2e0ae`  |
| 637    | No file  | `15b1c7a2e0ae`  |
| 630    | No file  | `15b1c7a2e0ae`  |
| 627    | No file  | `15b1c7a2e0ae`  |
| 621    | No file  | `15b1c7a2e0ae`  |
| 617    | No file  | `15b1c7a2e0ae`  |
| 615    | No file  | `15b1c7a2e0ae`  |
| 606    | No file  | `15b1c7a2e0ae`  |
| 599    | No file  | `15b1c7a2e0ae`  |
| 592    | No file  | `15b1c7a2e0ae`  |
| 586    | No file  | `15b1c7a2e0ae`  |
| 577    | No file  | `15b1c7a2e0ae`  |
| 569    | No file  | `15b1c7a2e0ae`  |
| 561    | No file  | `15b1c7a2e0ae`  |
| 554    | No file  | `15b1c7a2e0ae`  |
| 542    | No file  | `15b1c7a2e0ae`  |
| 532    | No file  | `15b1c7a2e0ae`  |
| 531    | No file  | `15b1c7a2e0ae`  |
| 526    | No file  | `15b1c7a2e0ae`  |
| 521    | No file  | `15b1c7a2e0ae`  |
| 517    | No file  | `15b1c7a2e0ae`  |
| 510    | No file  | `15b1c7a2e0ae`  |
| 508    | No file  | `15b1c7a2e0ae`  |
| 504    | No file  | `15b1c7a2e0ae`  |
| 497    | No file  | `15b1c7a2e0ae`  |
| 491    | No file  | `15b1c7a2e0ae`  |
| 485    | No file  | `15b1c7a2e0ae`  |
| 478    | No file  | `15b1c7a2e0ae`  |
| 472    | No file  | `15b1c7a2e0ae`  |
| 466    | No file  | `15b1c7a2e0ae`  |
| 457    | No file  | `15b1c7a2e0ae`  |
| 452    | No file  | `15b1c7a2e0ae`  |
| 449    | No file  | `15b1c7a2e0ae`  |
| 435    | No file  | `15b1c7a2e0ae`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                        |
| --------------------- | -------- | --------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6 |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (8 bytes)

| Offset  | Type | Field                  | Notes                                                        |
| ------- | ---- | ---------------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | character_key          | `characterstatic.dbss` key; the handler shows its LOC type 6 name |
| `+0x04` | u32  | find_player_max_radius | `10000` on every row of client 3482                          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (6 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u16  | character_key          |       |
| `+0x02` | u32  | find_player_max_radius |       |

## Field Names

Every key resolves to a LOC type 6 character name, so `character_key` names
the meaning. `find_player_max_radius` is `FindPlayerMaxRadius`, the only other
column of the `ManagerSelfControl` sheet of a set of server sheets from about
client 2052. The sheet has the same 39 keys as client 2052, with `10000` on
each. Client 1784 has no such file.

## Notes

- On client 3482 the characters come in key blocks (`21401` to `21405`,
  `21412` to `21430`, `21447` to `21449`, `21480` to `21484`) and single
  keys (`20751`, `20753`, `20754`, `21489`, `28682`, `28827`, `28829`,
  `28834`); several names repeat under different keys.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/world_tables.py`: the
  character key and name per row.
