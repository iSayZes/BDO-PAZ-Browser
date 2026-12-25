# `monsterselfmanager.bss` Format

## Purpose

A PABR list of monster characters, each with one u32 value. On client
3482 it holds 40 rows, all of the Great Ocean and its pirates: sea
monsters (Nineshark, Black Rust, Candidum, Hekaru, Ocean Stalker,
Saltwater Crocodile, Lyngbakr and their Young versions), the Goldmont
Small, Medium and Large Battleships, the Cursed Pirate Ship and the Cox
Pirates' Shadow Ghost, Barrack and Pirate Flag. The value is `10000` on
every row; what it sets is open (see Open Questions).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------ | ----- | ------- | --------- |
| 2      | 3561 and later | `monsterselfmanager.bss` | 340   | 40 Row  | 8         |
| 1      | 2000 to 3537   | `monsterselfmanager.bss` | 260   | 40 Row  | 6         |

| Layout | File                     | Known         | Unknown       |
| ------ | ------------------------ | ------------- | ------------- |
| 2      | `monsterselfmanager.bss` | 180 B (52.9%) | 160 B (47.1%) |
| 1      | `monsterselfmanager.bss` | 100 B (38.5%) | 160 B (61.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `dbf5ef9dac7b`  |
| 3537   | Layout 1 | `dbf5ef9dac7b`  |
| 3483   | Layout 1 | `9695c8ca006a`  |
| 3482   | Layout 1 | `dbf5ef9dac7b`  |
| 3474   | Layout 1 | `dbf5ef9dac7b`  |
| 3473   | Layout 1 | `dbf5ef9dac7b`  |
| 3464   | Layout 1 | `dbf5ef9dac7b`  |
| 3458   | Layout 1 | `dbf5ef9dac7b`  |
| 3454   | Layout 1 | `dbf5ef9dac7b`  |
| 3444   | Layout 1 | `dbf5ef9dac7b`  |
| 3435   | Layout 1 | `dbf5ef9dac7b`  |
| 3426   | Layout 1 | `dbf5ef9dac7b`  |
| 3418   | Layout 1 | `dbf5ef9dac7b`  |
| 3412   | Layout 1 | `dbf5ef9dac7b`  |
| 3402   | Layout 1 | `dbf5ef9dac7b`  |
| 3396   | Layout 1 | `dbf5ef9dac7b`  |
| 3387   | Layout 1 | `dbf5ef9dac7b`  |
| 3381   | Layout 1 | `dbf5ef9dac7b`  |
| 3373   | Layout 1 | `dbf5ef9dac7b`  |
| 3364   | Layout 1 | `dbf5ef9dac7b`  |
| 3356   | Layout 1 | `dbf5ef9dac7b`  |
| 3349   | Layout 1 | `dbf5ef9dac7b`  |
| 3342   | Layout 1 | `dbf5ef9dac7b`  |
| 3335   | Layout 1 | `dbf5ef9dac7b`  |
| 3326   | Layout 1 | `dbf5ef9dac7b`  |
| 3321   | Layout 1 | `dbf5ef9dac7b`  |
| 3314   | Layout 1 | `dbf5ef9dac7b`  |
| 3303   | Layout 1 | `dbf5ef9dac7b`  |
| 3302   | Layout 1 | `dbf5ef9dac7b`  |
| 3293   | Layout 1 | `dbf5ef9dac7b`  |
| 3283   | Layout 1 | `dbf5ef9dac7b`  |
| 3275   | Layout 1 | `dbf5ef9dac7b`  |
| 3267   | Layout 1 | `dbf5ef9dac7b`  |
| 3258   | Layout 1 | `dbf5ef9dac7b`  |
| 3251   | Layout 1 | `dbf5ef9dac7b`  |
| 3242   | Layout 1 | `dbf5ef9dac7b`  |
| 3235   | Layout 1 | `dbf5ef9dac7b`  |
| 3229   | Layout 1 | `dbf5ef9dac7b`  |
| 3212   | Layout 1 | `dbf5ef9dac7b`  |
| 3203   | Layout 1 | `dbf5ef9dac7b`  |
| 3193   | Layout 1 | `dbf5ef9dac7b`  |
| 3186   | Layout 1 | `dbf5ef9dac7b`  |
| 3177   | Layout 1 | `dbf5ef9dac7b`  |
| 3169   | Layout 1 | `dbf5ef9dac7b`  |
| 3158   | Layout 1 | `dbf5ef9dac7b`  |
| 3151   | Layout 1 | `dbf5ef9dac7b`  |
| 3144   | Layout 1 | `dbf5ef9dac7b`  |
| 3133   | Layout 1 | `dbf5ef9dac7b`  |
| 3125   | Layout 1 | `dbf5ef9dac7b`  |
| 3118   | Layout 1 | `dbf5ef9dac7b`  |
| 3111   | Layout 1 | `dbf5ef9dac7b`  |
| 3103   | Layout 1 | `dbf5ef9dac7b`  |
| 3095   | Layout 1 | `dbf5ef9dac7b`  |
| 3086   | Layout 1 | `dbf5ef9dac7b`  |
| 3072   | Layout 1 | `dbf5ef9dac7b`  |
| 3062   | Layout 1 | `dbf5ef9dac7b`  |
| 3052   | Layout 1 | `dbf5ef9dac7b`  |
| 3045   | Layout 1 | `dbf5ef9dac7b`  |
| 3037   | Layout 1 | `dbf5ef9dac7b`  |
| 3030   | Layout 1 | `dbf5ef9dac7b`  |
| 3021   | Layout 1 | `dbf5ef9dac7b`  |
| 3012   | Layout 1 | `dbf5ef9dac7b`  |
| 3002   | Layout 1 | `dbf5ef9dac7b`  |
| 2995   | Layout 1 | `dbf5ef9dac7b`  |
| 2987   | Layout 1 | `dbf5ef9dac7b`  |
| 2978   | Layout 1 | `dbf5ef9dac7b`  |
| 2970   | Layout 1 | `dbf5ef9dac7b`  |
| 2959   | Layout 1 | `dbf5ef9dac7b`  |
| 2951   | Layout 1 | `dbf5ef9dac7b`  |
| 2942   | Layout 1 | `dbf5ef9dac7b`  |
| 2935   | Layout 1 | `dbf5ef9dac7b`  |
| 2932   | Layout 1 | `dbf5ef9dac7b`  |
| 2923   | Layout 1 | `dbf5ef9dac7b`  |
| 2919   | Layout 1 | `dbf5ef9dac7b`  |
| 2907   | Layout 1 | `dbf5ef9dac7b`  |
| 2900   | Layout 1 | `dbf5ef9dac7b`  |
| 2891   | Layout 1 | `dbf5ef9dac7b`  |
| 2882   | Layout 1 | `dbf5ef9dac7b`  |
| 2872   | Layout 1 | `dbf5ef9dac7b`  |
| 2863   | Layout 1 | `dbf5ef9dac7b`  |
| 2855   | Layout 1 | `dbf5ef9dac7b`  |
| 2849   | Layout 1 | `dbf5ef9dac7b`  |
| 2844   | Layout 1 | `dbf5ef9dac7b`  |
| 2834   | Layout 1 | `dbf5ef9dac7b`  |
| 2825   | Layout 1 | `dbf5ef9dac7b`  |
| 2819   | Layout 1 | `dbf5ef9dac7b`  |
| 2811   | Layout 1 | `dbf5ef9dac7b`  |
| 2803   | Layout 1 | `dbf5ef9dac7b`  |
| 2794   | Layout 1 | `dbf5ef9dac7b`  |
| 2783   | Layout 1 | `dbf5ef9dac7b`  |
| 2774   | Layout 1 | `dbf5ef9dac7b`  |
| 2765   | Layout 1 | `dbf5ef9dac7b`  |
| 2756   | Layout 1 | `dbf5ef9dac7b`  |
| 2750   | Layout 1 | `dbf5ef9dac7b`  |
| 2743   | Layout 1 | `dbf5ef9dac7b`  |
| 2736   | Layout 1 | `dbf5ef9dac7b`  |
| 2726   | Layout 1 | `dbf5ef9dac7b`  |
| 2717   | Layout 1 | `dbf5ef9dac7b`  |
| 2709   | Layout 1 | `dbf5ef9dac7b`  |
| 2703   | Layout 1 | `dbf5ef9dac7b`  |
| 2695   | Layout 1 | `dbf5ef9dac7b`  |
| 2684   | Layout 1 | `dbf5ef9dac7b`  |
| 2672   | Layout 1 | `dbf5ef9dac7b`  |
| 2665   | Layout 1 | `dbf5ef9dac7b`  |
| 2657   | Layout 1 | `dbf5ef9dac7b`  |
| 2649   | Layout 1 | `dbf5ef9dac7b`  |
| 2644   | Layout 1 | `dbf5ef9dac7b`  |
| 2637   | Layout 1 | `dbf5ef9dac7b`  |
| 2629   | Layout 1 | `dbf5ef9dac7b`  |
| 2619   | Layout 1 | `dbf5ef9dac7b`  |
| 2612   | Layout 1 | `dbf5ef9dac7b`  |
| 2606   | Layout 1 | `dbf5ef9dac7b`  |
| 2602   | Layout 1 | `dbf5ef9dac7b`  |
| 2601   | Layout 1 | `dbf5ef9dac7b`  |
| 2592   | Layout 1 | `dbf5ef9dac7b`  |
| 2583   | Layout 1 | `dbf5ef9dac7b`  |
| 2575   | Layout 1 | `dbf5ef9dac7b`  |
| 2567   | Layout 1 | `dbf5ef9dac7b`  |
| 2560   | Layout 1 | `dbf5ef9dac7b`  |
| 2553   | Layout 1 | `dbf5ef9dac7b`  |
| 2545   | Layout 1 | `dbf5ef9dac7b`  |
| 2538   | Layout 1 | `dbf5ef9dac7b`  |
| 2529   | Layout 1 | `dbf5ef9dac7b`  |
| 2519   | Layout 1 | `dbf5ef9dac7b`  |
| 2513   | Layout 1 | `dbf5ef9dac7b`  |
| 2510   | Layout 1 | `dbf5ef9dac7b`  |
| 2507   | Layout 1 | `dbf5ef9dac7b`  |
| 2503   | Layout 1 | `dbf5ef9dac7b`  |
| 2498   | Layout 1 | `dbf5ef9dac7b`  |
| 2492   | Layout 1 | `dbf5ef9dac7b`  |
| 2487   | Layout 1 | `dbf5ef9dac7b`  |
| 2480   | Layout 1 | `dbf5ef9dac7b`  |
| 2474   | Layout 1 | `dbf5ef9dac7b`  |
| 2468   | Layout 1 | `dbf5ef9dac7b`  |
| 2460   | Layout 1 | `dbf5ef9dac7b`  |
| 2453   | Layout 1 | `dbf5ef9dac7b`  |
| 2444   | Layout 1 | `dbf5ef9dac7b`  |
| 2438   | Layout 1 | `dbf5ef9dac7b`  |
| 2434   | Layout 1 | `dbf5ef9dac7b`  |
| 2429   | Layout 1 | `dbf5ef9dac7b`  |
| 2421   | Layout 1 | `dbf5ef9dac7b`  |
| 2414   | Layout 1 | `dbf5ef9dac7b`  |
| 2407   | Layout 1 | `dbf5ef9dac7b`  |
| 2401   | Layout 1 | `dbf5ef9dac7b`  |
| 2397   | Layout 1 | `dbf5ef9dac7b`  |
| 2393   | Layout 1 | `dbf5ef9dac7b`  |
| 2384   | Layout 1 | `dbf5ef9dac7b`  |
| 2378   | Layout 1 | `dbf5ef9dac7b`  |
| 2372   | Layout 1 | `dbf5ef9dac7b`  |
| 2358   | Layout 1 | `dbf5ef9dac7b`  |
| 2352   | Layout 1 | `dbf5ef9dac7b`  |
| 2347   | Layout 1 | `dbf5ef9dac7b`  |
| 2343   | Layout 1 | `dbf5ef9dac7b`  |
| 2335   | Layout 1 | `dbf5ef9dac7b`  |
| 2327   | Layout 1 | `dbf5ef9dac7b`  |
| 2324   | Layout 1 | `dbf5ef9dac7b`  |
| 2319   | Layout 1 | `dbf5ef9dac7b`  |
| 2313   | Layout 1 | `dbf5ef9dac7b`  |
| 2308   | Layout 1 | `dbf5ef9dac7b`  |
| 2302   | Layout 1 | `dbf5ef9dac7b`  |
| 2295   | Layout 1 | `dbf5ef9dac7b`  |
| 2290   | Layout 1 | `dbf5ef9dac7b`  |
| 2284   | Layout 1 | `dbf5ef9dac7b`  |
| 2276   | Layout 1 | `dbf5ef9dac7b`  |
| 2269   | Layout 1 | `dbf5ef9dac7b`  |
| 2259   | Layout 1 | `dbf5ef9dac7b`  |
| 2250   | Layout 1 | `dbf5ef9dac7b`  |
| 2243   | Layout 1 | `dbf5ef9dac7b`  |
| 2235   | Layout 1 | `dbf5ef9dac7b`  |
| 2229   | Layout 1 | `dbf5ef9dac7b`  |
| 2224   | Layout 1 | `dbf5ef9dac7b`  |
| 2218   | Layout 1 | `dbf5ef9dac7b`  |
| 2215   | Layout 1 | `dbf5ef9dac7b`  |
| 2207   | Layout 1 | `dbf5ef9dac7b`  |
| 2203   | Layout 1 | `dbf5ef9dac7b`  |
| 2196   | Layout 1 | `dbf5ef9dac7b`  |
| 2192   | Layout 1 | `dbf5ef9dac7b`  |
| 2189   | Layout 1 | `dbf5ef9dac7b`  |
| 2183   | Layout 1 | `dbf5ef9dac7b`  |
| 2179   | Layout 1 | `dbf5ef9dac7b`  |
| 2171   | Layout 1 | `dbf5ef9dac7b`  |
| 2163   | Layout 1 | `dbf5ef9dac7b`  |
| 2156   | Layout 1 | `dbf5ef9dac7b`  |
| 2151   | Layout 1 | `dbf5ef9dac7b`  |
| 2147   | Layout 1 | `dbf5ef9dac7b`  |
| 2142   | Layout 1 | `dbf5ef9dac7b`  |
| 2138   | Layout 1 | `dbf5ef9dac7b`  |
| 2134   | Layout 1 | `dbf5ef9dac7b`  |
| 2130   | Layout 1 | `dbf5ef9dac7b`  |
| 2122   | Layout 1 | `dbf5ef9dac7b`  |
| 2107   | Layout 1 | `dbf5ef9dac7b`  |
| 2098   | Layout 1 | `dbf5ef9dac7b`  |
| 2089   | Layout 1 | `dbf5ef9dac7b`  |
| 2081   | Layout 1 | `dbf5ef9dac7b`  |
| 2073   | Layout 1 | `dbf5ef9dac7b`  |
| 2067   | Layout 1 | `dbf5ef9dac7b`  |
| 2063   | Layout 1 | `dbf5ef9dac7b`  |
| 2059   | Layout 1 | `dbf5ef9dac7b`  |
| 2052   | Layout 1 | `dbf5ef9dac7b`  |
| 2044   | Layout 1 | `dbf5ef9dac7b`  |
| 2039   | Layout 1 | `dbf5ef9dac7b`  |
| 2032   | Layout 1 | `dbf5ef9dac7b`  |
| 2025   | Layout 1 | `dbf5ef9dac7b`  |
| 2011   | Layout 1 | `dbf5ef9dac7b`  |
| 2005   | Layout 1 | `dbf5ef9dac7b`  |
| 2000   | Layout 1 | `dbf5ef9dac7b`  |
| 1996   | No file  | `dbf5ef9dac7b`  |
| 1991   | No file  | `dbf5ef9dac7b`  |
| 1985   | No file  | `dbf5ef9dac7b`  |
| 1980   | No file  | `dbf5ef9dac7b`  |
| 1969   | No file  | `dbf5ef9dac7b`  |
| 1964   | No file  | `dbf5ef9dac7b`  |
| 1958   | No file  | `dbf5ef9dac7b`  |
| 1950   | No file  | `dbf5ef9dac7b`  |
| 1945   | No file  | `dbf5ef9dac7b`  |
| 1937   | No file  | `dbf5ef9dac7b`  |
| 1933   | No file  | `dbf5ef9dac7b`  |
| 1927   | No file  | `dbf5ef9dac7b`  |
| 1921   | No file  | `dbf5ef9dac7b`  |
| 1914   | No file  | `dbf5ef9dac7b`  |
| 1908   | No file  | `dbf5ef9dac7b`  |
| 1897   | No file  | `dbf5ef9dac7b`  |
| 1892   | No file  | `dbf5ef9dac7b`  |
| 1886   | No file  | `dbf5ef9dac7b`  |
| 1881   | No file  | `dbf5ef9dac7b`  |
| 1871   | No file  | `dbf5ef9dac7b`  |
| 1866   | No file  | `dbf5ef9dac7b`  |
| 1862   | No file  | `dbf5ef9dac7b`  |
| 1854   | No file  | `dbf5ef9dac7b`  |
| 1846   | No file  | `dbf5ef9dac7b`  |
| 1838   | No file  | `dbf5ef9dac7b`  |
| 1832   | No file  | `dbf5ef9dac7b`  |
| 1826   | No file  | `dbf5ef9dac7b`  |
| 1822   | No file  | `dbf5ef9dac7b`  |
| 1818   | No file  | `dbf5ef9dac7b`  |
| 1804   | No file  | `dbf5ef9dac7b`  |
| 1794   | No file  | `dbf5ef9dac7b`  |
| 1790   | No file  | `dbf5ef9dac7b`  |
| 1784   | No file  | `dbf5ef9dac7b`  |
| 1774   | No file  | `dbf5ef9dac7b`  |
| 1771   | No file  | `dbf5ef9dac7b`  |
| 1762   | No file  | `dbf5ef9dac7b`  |
| 1759   | No file  | `dbf5ef9dac7b`  |
| 1754   | No file  | `dbf5ef9dac7b`  |
| 1749   | No file  | `dbf5ef9dac7b`  |
| 1743   | No file  | `dbf5ef9dac7b`  |
| 1737   | No file  | `dbf5ef9dac7b`  |
| 1731   | No file  | `dbf5ef9dac7b`  |
| 1725   | No file  | `dbf5ef9dac7b`  |
| 1717   | No file  | `dbf5ef9dac7b`  |
| 1710   | No file  | `dbf5ef9dac7b`  |
| 1704   | No file  | `dbf5ef9dac7b`  |
| 1698   | No file  | `dbf5ef9dac7b`  |
| 1690   | No file  | `dbf5ef9dac7b`  |
| 1685   | No file  | `dbf5ef9dac7b`  |
| 1680   | No file  | `dbf5ef9dac7b`  |
| 1674   | No file  | `dbf5ef9dac7b`  |
| 1668   | No file  | `dbf5ef9dac7b`  |
| 1659   | No file  | `dbf5ef9dac7b`  |
| 1649   | No file  | `dbf5ef9dac7b`  |
| 1642   | No file  | `dbf5ef9dac7b`  |
| 1636   | No file  | `dbf5ef9dac7b`  |
| 1628   | No file  | `dbf5ef9dac7b`  |
| 1622   | No file  | `dbf5ef9dac7b`  |
| 1614   | No file  | `dbf5ef9dac7b`  |
| 1608   | No file  | `dbf5ef9dac7b`  |
| 1602   | No file  | `dbf5ef9dac7b`  |
| 1598   | No file  | `dbf5ef9dac7b`  |
| 1594   | No file  | `dbf5ef9dac7b`  |
| 1590   | No file  | `dbf5ef9dac7b`  |
| 1587   | No file  | `dbf5ef9dac7b`  |
| 1584   | No file  | `dbf5ef9dac7b`  |
| 1579   | No file  | `dbf5ef9dac7b`  |
| 1572   | No file  | `dbf5ef9dac7b`  |
| 1565   | No file  | `dbf5ef9dac7b`  |
| 1559   | No file  | `dbf5ef9dac7b`  |
| 1554   | No file  | `dbf5ef9dac7b`  |
| 1547   | No file  | `dbf5ef9dac7b`  |
| 1537   | No file  | `dbf5ef9dac7b`  |
| 1529   | No file  | `dbf5ef9dac7b`  |
| 1524   | No file  | `dbf5ef9dac7b`  |
| 1519   | No file  | `dbf5ef9dac7b`  |
| 1509   | No file  | `dbf5ef9dac7b`  |
| 1506   | No file  | `dbf5ef9dac7b`  |
| 1504   | No file  | `dbf5ef9dac7b`  |
| 1500   | No file  | `dbf5ef9dac7b`  |
| 1493   | No file  | `dbf5ef9dac7b`  |
| 1489   | No file  | `dbf5ef9dac7b`  |
| 1485   | No file  | `dbf5ef9dac7b`  |
| 1481   | No file  | `dbf5ef9dac7b`  |
| 1474   | No file  | `dbf5ef9dac7b`  |
| 1466   | No file  | `dbf5ef9dac7b`  |
| 1462   | No file  | `dbf5ef9dac7b`  |
| 1459   | No file  | `dbf5ef9dac7b`  |
| 1453   | No file  | `dbf5ef9dac7b`  |
| 1450   | No file  | `dbf5ef9dac7b`  |
| 1445   | No file  | `dbf5ef9dac7b`  |
| 1439   | No file  | `dbf5ef9dac7b`  |
| 1433   | No file  | `dbf5ef9dac7b`  |
| 1430   | No file  | `dbf5ef9dac7b`  |
| 1426   | No file  | `dbf5ef9dac7b`  |
| 1421   | No file  | `dbf5ef9dac7b`  |
| 1417   | No file  | `dbf5ef9dac7b`  |
| 1416   | No file  | `dbf5ef9dac7b`  |
| 1409   | No file  | `dbf5ef9dac7b`  |
| 1405   | No file  | `dbf5ef9dac7b`  |
| 1401   | No file  | `dbf5ef9dac7b`  |
| 1396   | No file  | `dbf5ef9dac7b`  |
| 1391   | No file  | `dbf5ef9dac7b`  |
| 1390   | No file  | `dbf5ef9dac7b`  |
| 1386   | No file  | `dbf5ef9dac7b`  |
| 1381   | No file  | `dbf5ef9dac7b`  |
| 1379   | No file  | `dbf5ef9dac7b`  |
| 1372   | No file  | `dbf5ef9dac7b`  |
| 1366   | No file  | `dbf5ef9dac7b`  |
| 1364   | No file  | `dbf5ef9dac7b`  |
| 1363   | No file  | `dbf5ef9dac7b`  |
| 1360   | No file  | `dbf5ef9dac7b`  |
| 1358   | No file  | `dbf5ef9dac7b`  |
| 1355   | No file  | `dbf5ef9dac7b`  |
| 1351   | No file  | `dbf5ef9dac7b`  |
| 1348   | No file  | `dbf5ef9dac7b`  |
| 1346   | No file  | `dbf5ef9dac7b`  |
| 1341   | No file  | `dbf5ef9dac7b`  |
| 1340   | No file  | `dbf5ef9dac7b`  |
| 1338   | No file  | `dbf5ef9dac7b`  |
| 1335   | No file  | `dbf5ef9dac7b`  |
| 1333   | No file  | `dbf5ef9dac7b`  |
| 1329   | No file  | `dbf5ef9dac7b`  |
| 1327   | No file  | `dbf5ef9dac7b`  |
| 1324   | No file  | `dbf5ef9dac7b`  |
| 1321   | No file  | `dbf5ef9dac7b`  |
| 1319   | No file  | `dbf5ef9dac7b`  |
| 1318   | No file  | `dbf5ef9dac7b`  |
| 1316   | No file  | `dbf5ef9dac7b`  |
| 1313   | No file  | `dbf5ef9dac7b`  |
| 1311   | No file  | `dbf5ef9dac7b`  |
| 1309   | No file  | `dbf5ef9dac7b`  |
| 1304   | No file  | `dbf5ef9dac7b`  |
| 1292   | No file  | `dbf5ef9dac7b`  |
| 1286   | No file  | `dbf5ef9dac7b`  |
| 1280   | No file  | `dbf5ef9dac7b`  |
| 1276   | No file  | `dbf5ef9dac7b`  |
| 1267   | No file  | `dbf5ef9dac7b`  |
| 1261   | No file  | `dbf5ef9dac7b`  |
| 1256   | No file  | `dbf5ef9dac7b`  |
| 1250   | No file  | `dbf5ef9dac7b`  |
| 1246   | No file  | `dbf5ef9dac7b`  |
| 1239   | No file  | `dbf5ef9dac7b`  |
| 1230   | No file  | `dbf5ef9dac7b`  |
| 1226   | No file  | `dbf5ef9dac7b`  |
| 1220   | No file  | `dbf5ef9dac7b`  |
| 1217   | No file  | `dbf5ef9dac7b`  |
| 1211   | No file  | `dbf5ef9dac7b`  |
| 1210   | No file  | `dbf5ef9dac7b`  |
| 1208   | No file  | `dbf5ef9dac7b`  |
| 1203   | No file  | `dbf5ef9dac7b`  |
| 1197   | No file  | `dbf5ef9dac7b`  |
| 1194   | No file  | `dbf5ef9dac7b`  |
| 1192   | No file  | `dbf5ef9dac7b`  |
| 1187   | No file  | `dbf5ef9dac7b`  |
| 1183   | No file  | `dbf5ef9dac7b`  |
| 1177   | No file  | `dbf5ef9dac7b`  |
| 1173   | No file  | `dbf5ef9dac7b`  |
| 1167   | No file  | `dbf5ef9dac7b`  |
| 1164   | No file  | `dbf5ef9dac7b`  |
| 1156   | No file  | `dbf5ef9dac7b`  |
| 1149   | No file  | `dbf5ef9dac7b`  |
| 1144   | No file  | `dbf5ef9dac7b`  |
| 1137   | No file  | `dbf5ef9dac7b`  |
| 1132   | No file  | `dbf5ef9dac7b`  |
| 1127   | No file  | `dbf5ef9dac7b`  |
| 1122   | No file  | `dbf5ef9dac7b`  |
| 1118   | No file  | `dbf5ef9dac7b`  |
| 1114   | No file  | `dbf5ef9dac7b`  |
| 1109   | No file  | `dbf5ef9dac7b`  |
| 1102   | No file  | `dbf5ef9dac7b`  |
| 1096   | No file  | `dbf5ef9dac7b`  |
| 1088   | No file  | `dbf5ef9dac7b`  |
| 1081   | No file  | `dbf5ef9dac7b`  |
| 1076   | No file  | `dbf5ef9dac7b`  |
| 1069   | No file  | `dbf5ef9dac7b`  |
| 1064   | No file  | `dbf5ef9dac7b`  |
| 1058   | No file  | `dbf5ef9dac7b`  |
| 1051   | No file  | `dbf5ef9dac7b`  |
| 1044   | No file  | `dbf5ef9dac7b`  |
| 1036   | No file  | `dbf5ef9dac7b`  |
| 1026   | No file  | `dbf5ef9dac7b`  |
| 1016   | No file  | `dbf5ef9dac7b`  |
| 1009   | No file  | `dbf5ef9dac7b`  |
| 1005   | No file  | `dbf5ef9dac7b`  |
| 1000   | No file  | `dbf5ef9dac7b`  |
| 998    | No file  | `dbf5ef9dac7b`  |
| 990    | No file  | `dbf5ef9dac7b`  |
| 979    | No file  | `dbf5ef9dac7b`  |
| 972    | No file  | `dbf5ef9dac7b`  |
| 963    | No file  | `dbf5ef9dac7b`  |
| 955    | No file  | `dbf5ef9dac7b`  |
| 946    | No file  | `dbf5ef9dac7b`  |
| 938    | No file  | `dbf5ef9dac7b`  |
| 927    | No file  | `dbf5ef9dac7b`  |
| 911    | No file  | `dbf5ef9dac7b`  |
| 904    | No file  | `dbf5ef9dac7b`  |
| 899    | No file  | `dbf5ef9dac7b`  |
| 894    | No file  | `dbf5ef9dac7b`  |
| 885    | No file  | `dbf5ef9dac7b`  |
| 879    | No file  | `dbf5ef9dac7b`  |
| 872    | No file  | `dbf5ef9dac7b`  |
| 864    | No file  | `dbf5ef9dac7b`  |
| 855    | No file  | `dbf5ef9dac7b`  |
| 853    | No file  | `dbf5ef9dac7b`  |
| 845    | No file  | `dbf5ef9dac7b`  |
| 837    | No file  | `dbf5ef9dac7b`  |
| 829    | No file  | `dbf5ef9dac7b`  |
| 822    | No file  | `dbf5ef9dac7b`  |
| 814    | No file  | `dbf5ef9dac7b`  |
| 805    | No file  | `dbf5ef9dac7b`  |
| 794    | No file  | `dbf5ef9dac7b`  |
| 787    | No file  | `dbf5ef9dac7b`  |
| 780    | No file  | `dbf5ef9dac7b`  |
| 771    | No file  | `dbf5ef9dac7b`  |
| 760    | No file  | `dbf5ef9dac7b`  |
| 748    | No file  | `dbf5ef9dac7b`  |
| 741    | No file  | `dbf5ef9dac7b`  |
| 736    | No file  | `dbf5ef9dac7b`  |
| 731    | No file  | `dbf5ef9dac7b`  |
| 723    | No file  | `dbf5ef9dac7b`  |
| 711    | No file  | `dbf5ef9dac7b`  |
| 707    | No file  | `dbf5ef9dac7b`  |
| 697    | No file  | `dbf5ef9dac7b`  |
| 689    | No file  | `dbf5ef9dac7b`  |
| 683    | No file  | `dbf5ef9dac7b`  |
| 678    | No file  | `dbf5ef9dac7b`  |
| 670    | No file  | `dbf5ef9dac7b`  |
| 661    | No file  | `dbf5ef9dac7b`  |
| 656    | No file  | `dbf5ef9dac7b`  |
| 652    | No file  | `dbf5ef9dac7b`  |
| 643    | No file  | `dbf5ef9dac7b`  |
| 637    | No file  | `dbf5ef9dac7b`  |
| 630    | No file  | `dbf5ef9dac7b`  |
| 627    | No file  | `dbf5ef9dac7b`  |
| 621    | No file  | `dbf5ef9dac7b`  |
| 617    | No file  | `dbf5ef9dac7b`  |
| 615    | No file  | `dbf5ef9dac7b`  |
| 606    | No file  | `dbf5ef9dac7b`  |
| 599    | No file  | `dbf5ef9dac7b`  |
| 592    | No file  | `dbf5ef9dac7b`  |
| 586    | No file  | `dbf5ef9dac7b`  |
| 577    | No file  | `dbf5ef9dac7b`  |
| 569    | No file  | `dbf5ef9dac7b`  |
| 561    | No file  | `dbf5ef9dac7b`  |
| 554    | No file  | `dbf5ef9dac7b`  |
| 542    | No file  | `dbf5ef9dac7b`  |
| 532    | No file  | `dbf5ef9dac7b`  |
| 531    | No file  | `dbf5ef9dac7b`  |
| 526    | No file  | `dbf5ef9dac7b`  |
| 521    | No file  | `dbf5ef9dac7b`  |
| 517    | No file  | `dbf5ef9dac7b`  |
| 510    | No file  | `dbf5ef9dac7b`  |
| 508    | No file  | `dbf5ef9dac7b`  |
| 504    | No file  | `dbf5ef9dac7b`  |
| 497    | No file  | `dbf5ef9dac7b`  |
| 491    | No file  | `dbf5ef9dac7b`  |
| 485    | No file  | `dbf5ef9dac7b`  |
| 478    | No file  | `dbf5ef9dac7b`  |
| 472    | No file  | `dbf5ef9dac7b`  |
| 466    | No file  | `dbf5ef9dac7b`  |
| 457    | No file  | `dbf5ef9dac7b`  |
| 452    | No file  | `dbf5ef9dac7b`  |
| 449    | No file  | `dbf5ef9dac7b`  |
| 435    | No file  | `dbf5ef9dac7b`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                        |
| --------------------- | -------- | --------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6 |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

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

| Offset  | Type | Field         | Notes                                                             |
| ------- | ---- | ------------- | ----------------------------------------------------------------- |
| `+0x00` | u32  | character_key | `characterstatic.dbss` key; the handler shows its LOC type 6 name |
| `+0x04` | u32  | unknown_02    | `10000` on every row of client 3482                               |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (6 bytes)

| Offset  | Type | Field         | Notes                                                             |
| ------- | ---- | ------------- | ----------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | unknown_02 | |

## Field Names

Every key resolves to a LOC type 6 character name, so `character_key`
names the meaning. The file is not in the archives of client 1784, no
sheet or column of a private server's `DataSheets.bexcel` on that client
has `SelfManager` in its name, and no client Lua on client 3482 names the
file or calls a getter for it. `unknown_02` stays unknown.

## Notes

- On client 3482 the characters come in key blocks (`21401` to `21405`,
  `21412` to `21430`, `21447` to `21449`, `21480` to `21484`) and single
  keys (`20751`, `20753`, `20754`, `21489`, `28682`, `28827`, `28829`,
  `28834`); several names repeat under different keys.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/world_tables.py`: the
  character key and name per row.

## Open Questions

### What the Value Sets

`unknown_02` is `10000` on all 40 rows of client 3482, which would be
100% on a `10000` scale. Every
listed character is a Great Ocean monster, ship or pirate object, so the
file reads as a per-monster setting for that sea, but nothing in the
client Lua or UI XML reads it.
