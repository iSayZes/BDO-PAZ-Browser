# `exploration.bss` Format

## Purpose

Stores the worldmap node network: one record per node (towns, connection nodes, danger zones and worker production sub-nodes). The primary key is a node key that resolves through LOC `str_type=29` (`str_id4=0` name, `str_id4=1` description) and matches the waypoint keys in `mapdata_realexplore2.bwp`. Each record also has its node kind, contribution cost, node war region, contents groups, manager and representative NPCs, and the knowledge entries tied to the node.

The `ExplorationNodeType` mapping follows [iDevelopThings/bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor) (`FORMATS.md`, section 12). The field order was checked in the game code of client 1784 and the names against the `Explore_Table` sheet.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes   | Records                                                                         | Row bytes              |
| ------ | -------------- | ----------------- | ------- | ------------------------------------------------------------------------------- | ---------------------- |
| 7      | 3561 and later | `exploration.bss` | 186,020 | 3,240 Need Item, 1,080 Node Head, 6,480 List, 1,080 Node Record, 118 Footer Row | 4 to 200, 6 on average |
| 6      | 2726 to 3537   | `exploration.bss` | 181,700 | 3,240 Need Item, 1,080 Node Head, 6,480 List, 1,080 Node Record, 118 Footer Row | 4 to 200, 6 on average |
| 5      | 2583 to 2717   | `exploration.bss` | 153,793 | 2,799 Need Item, 933 Node Head, 5,598 List, 933 Node Record, 101 Footer Row     | 4 to 200, 6 on average |
| 4      | 2553 to 2575   | `exploration.bss` | 148,262 | 2,664 Need Item, 888 Node Head, 5,328 List, 888 Node Record, 99 Footer Row      | 4 to 196, 6 on average |
| 3      | 2130 to 2545   | `exploration.bss` | 150,038 | 2,664 Need Item, 888 Node Head, 5,328 List, 888 Node Record, 99 Footer Row      | 4 to 196, 6 on average |
| 2      | 1351 to 2122   | `exploration.bss` | 137,562 | 2,493 Need Item, 831 Node Head, 4,986 List, 831 Node Record                     | 4 to 196, 6 on average |
| 1      | 1280 to 1348   | `exploration.bss` | 129,651 | 2,391 Need Item, 797 Node Head, 4,782 List, 797 Node Record                     | 4 to 196, 6 on average |

| Layout | File              | Known             | Unknown        |
| ------ | ----------------- | ----------------- | -------------- |
| 7      | `exploration.bss` | 179,304 B (96.4%) | 6,716 B (3.6%) |
| 6      | `exploration.bss` | 174,984 B (96.3%) | 6,716 B (3.7%) |
| 5      | `exploration.bss` | 147,993 B (96.2%) | 5,800 B (3.8%) |
| 4      | `exploration.bss` | 142,736 B (96.3%) | 5,526 B (3.7%) |
| 3      | `exploration.bss` | 142,736 B (95.1%) | 7,302 B (4.9%) |
| 2      | `exploration.bss` | 132,576 B (96.4%) | 4,986 B (3.6%) |
| 1      | `exploration.bss` | 126,463 B (97.5%) | 3,188 B (2.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 7             | `19033d6f440f`  |
| 3537   | Layout 6             | `19033d6f440f`  |
| 3483   | Layout 6             | `19033d6f440f`  |
| 3482   | Layout 6             | `19033d6f440f`  |
| 3474   | Layout 6             | `19033d6f440f`  |
| 3473   | Layout 6             | `19033d6f440f`  |
| 3464   | Layout 6             | `19033d6f440f`  |
| 3458   | Layout 6             | `19033d6f440f`  |
| 3454   | Layout 6             | `19033d6f440f`  |
| 3444   | Layout 6             | `19033d6f440f`  |
| 3435   | Layout 6             | `19033d6f440f`  |
| 3426   | Layout 6             | `19033d6f440f`  |
| 3418   | Layout 6             | `19033d6f440f`  |
| 3412   | Layout 6             | `19033d6f440f`  |
| 3402   | Layout 6             | `19033d6f440f`  |
| 3396   | Layout 6             | `19033d6f440f`  |
| 3387   | Layout 6             | `19033d6f440f`  |
| 3381   | Layout 6             | `19033d6f440f`  |
| 3373   | Layout 6             | `19033d6f440f`  |
| 3364   | Layout 6             | `19033d6f440f`  |
| 3356   | Layout 6             | `19033d6f440f`  |
| 3349   | Layout 6             | `19033d6f440f`  |
| 3342   | Layout 6             | `19033d6f440f`  |
| 3335   | Layout 6             | `19033d6f440f`  |
| 3326   | Layout 6             | `19033d6f440f`  |
| 3321   | Layout 6             | `19033d6f440f`  |
| 3314   | Layout 6             | `19033d6f440f`  |
| 3303   | Layout 6             | `19033d6f440f`  |
| 3302   | Layout 6             | `19033d6f440f`  |
| 3293   | Layout 6             | `19033d6f440f`  |
| 3283   | Layout 6             | `19033d6f440f`  |
| 3275   | Layout 6             | `19033d6f440f`  |
| 3267   | Layout 6             | `19033d6f440f`  |
| 3258   | Layout 6             | `19033d6f440f`  |
| 3251   | Layout 6             | `19033d6f440f`  |
| 3242   | Layout 6             | `19033d6f440f`  |
| 3235   | Layout 6             | `19033d6f440f`  |
| 3229   | Layout 6             | `19033d6f440f`  |
| 3212   | Layout 6             | `19033d6f440f`  |
| 3203   | Layout 6             | `19033d6f440f`  |
| 3193   | Layout 6             | `19033d6f440f`  |
| 3186   | Layout 6             | `19033d6f440f`  |
| 3177   | Layout 6             | `19033d6f440f`  |
| 3169   | Layout 6             | `19033d6f440f`  |
| 3158   | Layout 6             | `19033d6f440f`  |
| 3151   | Layout 6             | `19033d6f440f`  |
| 3144   | Layout 6             | `19033d6f440f`  |
| 3133   | Layout 6             | `19033d6f440f`  |
| 3125   | Layout 6             | `19033d6f440f`  |
| 3118   | Layout 6             | `19033d6f440f`  |
| 3111   | Layout 6             | `19033d6f440f`  |
| 3103   | Layout 6             | `19033d6f440f`  |
| 3095   | Layout 6             | `19033d6f440f`  |
| 3086   | Layout 6             | `19033d6f440f`  |
| 3072   | Layout 6             | `19033d6f440f`  |
| 3062   | Layout 6             | `19033d6f440f`  |
| 3052   | Layout 6             | `19033d6f440f`  |
| 3045   | Layout 6             | `19033d6f440f`  |
| 3037   | Layout 6             | `19033d6f440f`  |
| 3030   | Layout 6             | `19033d6f440f`  |
| 3021   | Layout 6             | `19033d6f440f`  |
| 3012   | Layout 6             | `19033d6f440f`  |
| 3002   | Layout 6             | `19033d6f440f`  |
| 2995   | Layout 6             | `19033d6f440f`  |
| 2987   | Layout 6             | `19033d6f440f`  |
| 2978   | Layout 6             | `19033d6f440f`  |
| 2970   | Layout 6             | `19033d6f440f`  |
| 2959   | Layout 6             | `19033d6f440f`  |
| 2951   | Layout 6             | `19033d6f440f`  |
| 2942   | Layout 6             | `19033d6f440f`  |
| 2935   | Layout 6             | `19033d6f440f`  |
| 2932   | Layout 6             | `19033d6f440f`  |
| 2923   | Layout 6             | `19033d6f440f`  |
| 2919   | Layout 6             | `19033d6f440f`  |
| 2907   | Layout 6             | `19033d6f440f`  |
| 2900   | Layout 6             | `19033d6f440f`  |
| 2891   | Layout 6             | `19033d6f440f`  |
| 2882   | Layout 6             | `19033d6f440f`  |
| 2872   | Layout 6             | `19033d6f440f`  |
| 2863   | Layout 6             | `19033d6f440f`  |
| 2855   | Layout 6             | `19033d6f440f`  |
| 2849   | Layout 6             | `19033d6f440f`  |
| 2844   | Layout 6             | `19033d6f440f`  |
| 2834   | Layout 6             | `19033d6f440f`  |
| 2825   | Layout 6             | `19033d6f440f`  |
| 2819   | Layout 6             | `19033d6f440f`  |
| 2811   | Layout 6             | `19033d6f440f`  |
| 2803   | Layout 6             | `19033d6f440f`  |
| 2794   | Layout 6             | `19033d6f440f`  |
| 2783   | Layout 6             | `19033d6f440f`  |
| 2774   | Layout 6             | `19033d6f440f`  |
| 2765   | Layout 6             | `19033d6f440f`  |
| 2756   | Layout 6             | `19033d6f440f`  |
| 2750   | Layout 6             | `19033d6f440f`  |
| 2743   | Layout 6             | `19033d6f440f`  |
| 2736   | Layout 6             | `19033d6f440f`  |
| 2726   | Layout 6             | `19033d6f440f`  |
| 2717   | Layout 5             | `19033d6f440f`  |
| 2709   | Layout 5             | `19033d6f440f`  |
| 2703   | Layout 5             | `19033d6f440f`  |
| 2695   | Layout 5             | `19033d6f440f`  |
| 2684   | Layout 5             | `19033d6f440f`  |
| 2672   | Layout 5             | `19033d6f440f`  |
| 2665   | Layout 5             | `19033d6f440f`  |
| 2657   | Layout 5             | `19033d6f440f`  |
| 2649   | Layout 5             | `19033d6f440f`  |
| 2644   | Layout 5             | `19033d6f440f`  |
| 2637   | Layout 5             | `19033d6f440f`  |
| 2629   | Layout 5             | `19033d6f440f`  |
| 2619   | Layout 5             | `19033d6f440f`  |
| 2612   | Layout 5             | `19033d6f440f`  |
| 2606   | Layout 5             | `19033d6f440f`  |
| 2602   | Layout 5             | `19033d6f440f`  |
| 2601   | Layout 5             | `19033d6f440f`  |
| 2592   | Layout 5             | `19033d6f440f`  |
| 2583   | Layout 5             | `19033d6f440f`  |
| 2575   | Layout 4             | `19033d6f440f`  |
| 2567   | Layout 4             | `19033d6f440f`  |
| 2560   | Layout 4             | `19033d6f440f`  |
| 2553   | Layout 4             | `19033d6f440f`  |
| 2545   | Layout 3             | `19033d6f440f`  |
| 2538   | Layout 3             | `19033d6f440f`  |
| 2529   | Layout 3             | `19033d6f440f`  |
| 2519   | Layout 3             | `19033d6f440f`  |
| 2513   | Layout 3             | `19033d6f440f`  |
| 2510   | Layout 3             | `19033d6f440f`  |
| 2507   | Layout 3             | `19033d6f440f`  |
| 2503   | Layout 3             | `19033d6f440f`  |
| 2498   | Layout 3             | `19033d6f440f`  |
| 2492   | Layout 3             | `19033d6f440f`  |
| 2487   | Layout 3             | `19033d6f440f`  |
| 2480   | Layout 3             | `19033d6f440f`  |
| 2474   | Layout 3             | `19033d6f440f`  |
| 2468   | Layout 3             | `19033d6f440f`  |
| 2460   | Layout 3             | `19033d6f440f`  |
| 2453   | Layout 3             | `19033d6f440f`  |
| 2444   | Layout 3             | `19033d6f440f`  |
| 2438   | Layout 3             | `19033d6f440f`  |
| 2434   | Layout 3             | `19033d6f440f`  |
| 2429   | Layout 3             | `19033d6f440f`  |
| 2421   | Layout 3             | `19033d6f440f`  |
| 2414   | Layout 3             | `19033d6f440f`  |
| 2407   | Layout 3             | `19033d6f440f`  |
| 2401   | Layout 3             | `19033d6f440f`  |
| 2397   | Layout 3             | `19033d6f440f`  |
| 2393   | Layout 3             | `19033d6f440f`  |
| 2384   | Layout 3             | `19033d6f440f`  |
| 2378   | Layout 3             | `19033d6f440f`  |
| 2372   | Layout 3             | `19033d6f440f`  |
| 2358   | Layout 3             | `19033d6f440f`  |
| 2352   | Layout 3             | `19033d6f440f`  |
| 2347   | Layout 3             | `19033d6f440f`  |
| 2343   | Layout 3             | `19033d6f440f`  |
| 2335   | Layout 3             | `19033d6f440f`  |
| 2327   | Layout 3             | `19033d6f440f`  |
| 2324   | Layout 3             | `19033d6f440f`  |
| 2319   | Layout 3             | `19033d6f440f`  |
| 2313   | Layout 3             | `19033d6f440f`  |
| 2308   | Layout 3             | `19033d6f440f`  |
| 2302   | Layout 3             | `19033d6f440f`  |
| 2295   | Layout 3             | `19033d6f440f`  |
| 2290   | Layout 3             | `19033d6f440f`  |
| 2284   | Layout 3             | `19033d6f440f`  |
| 2276   | Layout 3             | `19033d6f440f`  |
| 2269   | Layout 3             | `19033d6f440f`  |
| 2259   | Layout 3             | `19033d6f440f`  |
| 2250   | Layout 3             | `19033d6f440f`  |
| 2243   | Layout 3             | `19033d6f440f`  |
| 2235   | Layout 3             | `19033d6f440f`  |
| 2229   | Layout 3             | `19033d6f440f`  |
| 2224   | Layout 3             | `19033d6f440f`  |
| 2218   | Layout 3             | `19033d6f440f`  |
| 2215   | Layout 3             | `19033d6f440f`  |
| 2207   | Layout 3             | `19033d6f440f`  |
| 2203   | Layout 3             | `19033d6f440f`  |
| 2196   | Layout 3             | `19033d6f440f`  |
| 2192   | Layout 3             | `19033d6f440f`  |
| 2189   | Layout 3             | `19033d6f440f`  |
| 2183   | Layout 3             | `19033d6f440f`  |
| 2179   | Layout 3             | `19033d6f440f`  |
| 2171   | Layout 3             | `19033d6f440f`  |
| 2163   | Layout 3             | `19033d6f440f`  |
| 2156   | Layout 3             | `19033d6f440f`  |
| 2151   | Layout 3             | `19033d6f440f`  |
| 2147   | Layout 3             | `19033d6f440f`  |
| 2142   | Layout 3             | `19033d6f440f`  |
| 2138   | Layout 3             | `19033d6f440f`  |
| 2134   | Layout 3             | `19033d6f440f`  |
| 2130   | Layout 3             | `19033d6f440f`  |
| 2122   | Layout 2             | `19033d6f440f`  |
| 2107   | Layout 2             | `19033d6f440f`  |
| 2098   | Layout 2             | `19033d6f440f`  |
| 2089   | Layout 2             | `19033d6f440f`  |
| 2081   | Layout 2             | `19033d6f440f`  |
| 2073   | Layout 2             | `19033d6f440f`  |
| 2067   | Layout 2             | `19033d6f440f`  |
| 2063   | Layout 2             | `19033d6f440f`  |
| 2059   | Layout 2             | `19033d6f440f`  |
| 2052   | Layout 2             | `19033d6f440f`  |
| 2044   | Layout 2             | `19033d6f440f`  |
| 2039   | Layout 2             | `19033d6f440f`  |
| 2032   | Layout 2             | `19033d6f440f`  |
| 2025   | Layout 2             | `19033d6f440f`  |
| 2011   | Layout 2             | `19033d6f440f`  |
| 2005   | Layout 2             | `19033d6f440f`  |
| 2000   | Layout 2             | `19033d6f440f`  |
| 1996   | Layout 2             | `19033d6f440f`  |
| 1991   | Layout 2             | `19033d6f440f`  |
| 1985   | Layout 2             | `19033d6f440f`  |
| 1980   | Layout 2             | `19033d6f440f`  |
| 1969   | Layout 2             | `19033d6f440f`  |
| 1964   | Layout 2             | `19033d6f440f`  |
| 1958   | Layout 2             | `19033d6f440f`  |
| 1950   | Layout 2             | `19033d6f440f`  |
| 1945   | Layout 2             | `19033d6f440f`  |
| 1937   | Layout 2             | `19033d6f440f`  |
| 1933   | Layout 2             | `19033d6f440f`  |
| 1927   | Layout 2             | `19033d6f440f`  |
| 1921   | Layout 2             | `19033d6f440f`  |
| 1914   | Layout 2             | `19033d6f440f`  |
| 1908   | Layout 2             | `19033d6f440f`  |
| 1897   | Layout 2             | `19033d6f440f`  |
| 1892   | Layout 2             | `19033d6f440f`  |
| 1886   | Layout 2             | `19033d6f440f`  |
| 1881   | Layout 2             | `19033d6f440f`  |
| 1871   | Layout 2             | `19033d6f440f`  |
| 1866   | Layout 2             | `19033d6f440f`  |
| 1862   | Layout 2             | `19033d6f440f`  |
| 1854   | Layout 2             | `19033d6f440f`  |
| 1846   | Layout 2             | `19033d6f440f`  |
| 1838   | Layout 2             | `19033d6f440f`  |
| 1832   | Layout 2             | `19033d6f440f`  |
| 1826   | Layout 2             | `19033d6f440f`  |
| 1822   | Layout 2             | `19033d6f440f`  |
| 1818   | Layout 2             | `19033d6f440f`  |
| 1804   | Layout 2             | `19033d6f440f`  |
| 1794   | Layout 2             | `19033d6f440f`  |
| 1790   | Layout 2             | `19033d6f440f`  |
| 1784   | Layout 2             | `19033d6f440f`  |
| 1774   | Layout 2             | `19033d6f440f`  |
| 1771   | Layout 2             | `19033d6f440f`  |
| 1762   | Layout 2             | `19033d6f440f`  |
| 1759   | Layout 2             | `19033d6f440f`  |
| 1754   | Layout 2             | `19033d6f440f`  |
| 1749   | Layout 2             | `19033d6f440f`  |
| 1743   | Layout 2             | `19033d6f440f`  |
| 1737   | Layout 2             | `19033d6f440f`  |
| 1731   | Layout 2             | `19033d6f440f`  |
| 1725   | Layout 2             | `19033d6f440f`  |
| 1717   | Layout 2             | `19033d6f440f`  |
| 1710   | Layout 2             | `19033d6f440f`  |
| 1704   | Layout 2             | `19033d6f440f`  |
| 1698   | Layout 2             | `19033d6f440f`  |
| 1690   | Layout 2             | `19033d6f440f`  |
| 1685   | Layout 2             | `19033d6f440f`  |
| 1680   | Layout 2             | `19033d6f440f`  |
| 1674   | Layout 2             | `19033d6f440f`  |
| 1668   | Layout 2             | `19033d6f440f`  |
| 1659   | Layout 2             | `19033d6f440f`  |
| 1649   | Layout 2             | `19033d6f440f`  |
| 1642   | Layout 2             | `19033d6f440f`  |
| 1636   | Layout 2             | `19033d6f440f`  |
| 1628   | Layout 2             | `19033d6f440f`  |
| 1622   | Layout 2             | `19033d6f440f`  |
| 1614   | Layout 2             | `19033d6f440f`  |
| 1608   | Layout 2             | `19033d6f440f`  |
| 1602   | Layout 2             | `19033d6f440f`  |
| 1598   | Layout 2             | `19033d6f440f`  |
| 1594   | Layout 2             | `19033d6f440f`  |
| 1590   | Layout 2             | `19033d6f440f`  |
| 1587   | Layout 2             | `19033d6f440f`  |
| 1584   | Layout 2             | `19033d6f440f`  |
| 1579   | Layout 2             | `19033d6f440f`  |
| 1572   | Layout 2             | `19033d6f440f`  |
| 1565   | Layout 2             | `19033d6f440f`  |
| 1559   | Layout 2             | `19033d6f440f`  |
| 1554   | Layout 2             | `19033d6f440f`  |
| 1547   | Layout 2             | `19033d6f440f`  |
| 1537   | Layout 2             | `19033d6f440f`  |
| 1529   | Layout 2             | `19033d6f440f`  |
| 1524   | Layout 2             | `19033d6f440f`  |
| 1519   | Layout 2             | `19033d6f440f`  |
| 1509   | Layout 2             | `19033d6f440f`  |
| 1506   | Layout 2             | `19033d6f440f`  |
| 1504   | Layout 2             | `19033d6f440f`  |
| 1500   | Layout 2             | `19033d6f440f`  |
| 1493   | Layout 2             | `19033d6f440f`  |
| 1489   | Layout 2             | `19033d6f440f`  |
| 1485   | Layout 2             | `19033d6f440f`  |
| 1481   | Layout 2             | `19033d6f440f`  |
| 1474   | Layout 2             | `19033d6f440f`  |
| 1466   | Layout 2             | `19033d6f440f`  |
| 1462   | Layout 2             | `19033d6f440f`  |
| 1459   | Layout 2             | `19033d6f440f`  |
| 1453   | Layout 2             | `19033d6f440f`  |
| 1450   | Layout 2             | `19033d6f440f`  |
| 1445   | Layout 2             | `19033d6f440f`  |
| 1439   | Layout 2             | `19033d6f440f`  |
| 1433   | Layout 2             | `19033d6f440f`  |
| 1430   | Layout 2             | `19033d6f440f`  |
| 1426   | Layout 2             | `19033d6f440f`  |
| 1421   | Layout 2             | `19033d6f440f`  |
| 1417   | Layout 2             | `19033d6f440f`  |
| 1416   | Layout 2             | `19033d6f440f`  |
| 1409   | Layout 2             | `19033d6f440f`  |
| 1405   | Layout 2             | `19033d6f440f`  |
| 1401   | Layout 2             | `19033d6f440f`  |
| 1396   | Layout 2             | `19033d6f440f`  |
| 1391   | Layout 2             | `19033d6f440f`  |
| 1390   | Layout 2             | `19033d6f440f`  |
| 1386   | Layout 2             | `19033d6f440f`  |
| 1381   | Layout 2             | `19033d6f440f`  |
| 1379   | Layout 2             | `19033d6f440f`  |
| 1372   | Layout 2             | `19033d6f440f`  |
| 1366   | Layout 2             | `19033d6f440f`  |
| 1364   | Layout 2             | `19033d6f440f`  |
| 1363   | Layout 2             | `19033d6f440f`  |
| 1360   | Layout 2             | `19033d6f440f`  |
| 1358   | Layout 2             | `19033d6f440f`  |
| 1355   | Layout 2             | `19033d6f440f`  |
| 1351   | Layout 2             | `19033d6f440f`  |
| 1348   | Layout 1             | `19033d6f440f`  |
| 1346   | Layout 1             | `19033d6f440f`  |
| 1341   | Layout 1             | `19033d6f440f`  |
| 1340   | Layout 1             | `19033d6f440f`  |
| 1338   | Layout 1             | `19033d6f440f`  |
| 1335   | Layout 1             | `19033d6f440f`  |
| 1333   | Layout 1             | `19033d6f440f`  |
| 1329   | Layout 1             | `19033d6f440f`  |
| 1327   | Layout 1             | `19033d6f440f`  |
| 1324   | Layout 1             | `19033d6f440f`  |
| 1321   | Layout 1             | `19033d6f440f`  |
| 1319   | Layout 1             | `19033d6f440f`  |
| 1318   | Layout 1             | `19033d6f440f`  |
| 1316   | Layout 1             | `19033d6f440f`  |
| 1313   | Layout 1             | `19033d6f440f`  |
| 1311   | Layout 1             | `19033d6f440f`  |
| 1309   | Layout 1             | `19033d6f440f`  |
| 1304   | Layout 1             | `19033d6f440f`  |
| 1292   | Layout 1             | `19033d6f440f`  |
| 1286   | Layout 1             | `19033d6f440f`  |
| 1280   | Layout 1             | `19033d6f440f`  |
| 1276   | No documented layout | `19033d6f440f`  |
| 1267   | No documented layout | `19033d6f440f`  |
| 1261   | No documented layout | `19033d6f440f`  |
| 1256   | No documented layout | `19033d6f440f`  |
| 1250   | No documented layout | `19033d6f440f`  |
| 1246   | No documented layout | `19033d6f440f`  |
| 1239   | No documented layout | `19033d6f440f`  |
| 1230   | No documented layout | `19033d6f440f`  |
| 1226   | No documented layout | `19033d6f440f`  |
| 1220   | No documented layout | `19033d6f440f`  |
| 1217   | No documented layout | `19033d6f440f`  |
| 1211   | No documented layout | `19033d6f440f`  |
| 1210   | No documented layout | `19033d6f440f`  |
| 1208   | No documented layout | `19033d6f440f`  |
| 1203   | No documented layout | `19033d6f440f`  |
| 1197   | No documented layout | `19033d6f440f`  |
| 1194   | No documented layout | `19033d6f440f`  |
| 1192   | No documented layout | `19033d6f440f`  |
| 1187   | No documented layout | `19033d6f440f`  |
| 1183   | No documented layout | `19033d6f440f`  |
| 1177   | No documented layout | `19033d6f440f`  |
| 1173   | No documented layout | `19033d6f440f`  |
| 1167   | No documented layout | `19033d6f440f`  |
| 1164   | No documented layout | `19033d6f440f`  |
| 1156   | No documented layout | `19033d6f440f`  |
| 1149   | No documented layout | `19033d6f440f`  |
| 1144   | No documented layout | `19033d6f440f`  |
| 1137   | No documented layout | `19033d6f440f`  |
| 1132   | No documented layout | `19033d6f440f`  |
| 1127   | No documented layout | `19033d6f440f`  |
| 1122   | No documented layout | `19033d6f440f`  |
| 1118   | No documented layout | `19033d6f440f`  |
| 1114   | No documented layout | `19033d6f440f`  |
| 1109   | No documented layout | `19033d6f440f`  |
| 1102   | No documented layout | `19033d6f440f`  |
| 1096   | No documented layout | `19033d6f440f`  |
| 1088   | No documented layout | `19033d6f440f`  |
| 1081   | No documented layout | `19033d6f440f`  |
| 1076   | No documented layout | `19033d6f440f`  |
| 1069   | No documented layout | `19033d6f440f`  |
| 1064   | No documented layout | `19033d6f440f`  |
| 1058   | No documented layout | `19033d6f440f`  |
| 1051   | No documented layout | `19033d6f440f`  |
| 1044   | No documented layout | `19033d6f440f`  |
| 1036   | No documented layout | `19033d6f440f`  |
| 1026   | No documented layout | `19033d6f440f`  |
| 1016   | No documented layout | `19033d6f440f`  |
| 1009   | No documented layout | `19033d6f440f`  |
| 1005   | No documented layout | `19033d6f440f`  |
| 1000   | No documented layout | `19033d6f440f`  |
| 998    | No documented layout | `19033d6f440f`  |
| 990    | No documented layout | `19033d6f440f`  |
| 979    | No documented layout | `19033d6f440f`  |
| 972    | No documented layout | `19033d6f440f`  |
| 963    | No documented layout | `19033d6f440f`  |
| 955    | No documented layout | `19033d6f440f`  |
| 946    | No documented layout | `19033d6f440f`  |
| 938    | No documented layout | `19033d6f440f`  |
| 927    | No documented layout | `19033d6f440f`  |
| 911    | No documented layout | `19033d6f440f`  |
| 904    | No documented layout | `19033d6f440f`  |
| 899    | No documented layout | `19033d6f440f`  |
| 894    | No documented layout | `19033d6f440f`  |
| 885    | No documented layout | `19033d6f440f`  |
| 879    | No documented layout | `19033d6f440f`  |
| 872    | No documented layout | `19033d6f440f`  |
| 864    | No documented layout | `19033d6f440f`  |
| 855    | No documented layout | `19033d6f440f`  |
| 853    | No documented layout | `19033d6f440f`  |
| 845    | No documented layout | `19033d6f440f`  |
| 837    | No documented layout | `19033d6f440f`  |
| 829    | No documented layout | `19033d6f440f`  |
| 822    | No documented layout | `19033d6f440f`  |
| 814    | No documented layout | `19033d6f440f`  |
| 805    | No documented layout | `19033d6f440f`  |
| 794    | No documented layout | `19033d6f440f`  |
| 787    | No documented layout | `19033d6f440f`  |
| 780    | No documented layout | `19033d6f440f`  |
| 771    | No documented layout | `19033d6f440f`  |
| 760    | No documented layout | `19033d6f440f`  |
| 748    | No documented layout | `19033d6f440f`  |
| 741    | No documented layout | `19033d6f440f`  |
| 736    | No documented layout | `19033d6f440f`  |
| 731    | No documented layout | `19033d6f440f`  |
| 723    | No documented layout | `19033d6f440f`  |
| 711    | No documented layout | `19033d6f440f`  |
| 707    | No documented layout | `19033d6f440f`  |
| 697    | No documented layout | `19033d6f440f`  |
| 689    | No documented layout | `19033d6f440f`  |
| 683    | No documented layout | `19033d6f440f`  |
| 678    | No documented layout | `19033d6f440f`  |
| 670    | No documented layout | `19033d6f440f`  |
| 661    | No documented layout | `19033d6f440f`  |
| 656    | No documented layout | `19033d6f440f`  |
| 652    | No documented layout | `19033d6f440f`  |
| 643    | No documented layout | `19033d6f440f`  |
| 637    | No documented layout | `19033d6f440f`  |
| 630    | No documented layout | `19033d6f440f`  |
| 627    | No documented layout | `19033d6f440f`  |
| 621    | No documented layout | `19033d6f440f`  |
| 617    | No documented layout | `19033d6f440f`  |
| 615    | No documented layout | `19033d6f440f`  |
| 606    | No documented layout | `19033d6f440f`  |
| 599    | No documented layout | `19033d6f440f`  |
| 592    | No documented layout | `19033d6f440f`  |
| 586    | No documented layout | `19033d6f440f`  |
| 577    | No documented layout | `19033d6f440f`  |
| 569    | No documented layout | `19033d6f440f`  |
| 561    | No documented layout | `19033d6f440f`  |
| 554    | No documented layout | `19033d6f440f`  |
| 542    | No documented layout | `19033d6f440f`  |
| 532    | No documented layout | `19033d6f440f`  |
| 531    | No documented layout | `19033d6f440f`  |
| 526    | No documented layout | `19033d6f440f`  |
| 521    | No documented layout | `19033d6f440f`  |
| 517    | No documented layout | `19033d6f440f`  |
| 510    | No documented layout | `19033d6f440f`  |
| 508    | No documented layout | `19033d6f440f`  |
| 504    | No documented layout | `19033d6f440f`  |
| 497    | No documented layout | `19033d6f440f`  |
| 491    | No documented layout | `19033d6f440f`  |
| 485    | No documented layout | `19033d6f440f`  |
| 478    | No documented layout | `19033d6f440f`  |
| 472    | No documented layout | `19033d6f440f`  |
| 466    | No documented layout | `19033d6f440f`  |
| 457    | No documented layout | `19033d6f440f`  |
| 452    | No documented layout | `19033d6f440f`  |
| 449    | No documented layout | `19033d6f440f`  |
| 435    | No documented layout | `19033d6f440f`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                  |
| --------------------- | -------- | --------------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Resolves node names/descriptions (type 29) and NPC names (type 6)     |

All multi-byte values are little-endian unless noted otherwise.

## Layout 7

Counts in the notes are from client 3561. A column name in backquotes at the
start of a note is the field's column in the `Explore_Table` sheet (see Field
Names).

### File Layout

| Offset              | Type                      | Field              | Notes                                               |
| ------------------- | ------------------------- | ------------------ | --------------------------------------------------- |
| `+0x00`             | char[4]                   | magic              | `PABR` (ASCII)                                      |
| `+0x04`             | u32                       | record_count       | `1080` on client 3561                               |
| `+0x08`             | Node Record[record_count] | records            |                                                     |
| `records+0x00`      | Footer                    | footer             | 118 rows on client 3561                             |
| `footer+0x00`       | String Table              | string_table       | 654 entries on client 3561                          |
| `string_table+0x00` | u32                       | string_table_start | Absolute file offset of `string_table.string_count` |
| `string_table+0x04` | u32                       | zero               |                                                     |

### Node Record (variable: 125 bytes + lists)

| Offset       | Type      | Field            | Notes                                                     |
| ------------ | --------- | ---------------- | --------------------------------------------------------- |
| `+0x00`      | Node Head | head             | See Node Head                                             |
| `+0x79`      | List[6]   | lists            | `ContentsGroupKey` hashes and knowledge entries, see List |
| `lists+0x00` | u32       | unknown_lists_00 | Always `0`                                                |

### Node Head (121 bytes)

| Offset  | Type         | Field                       | Notes                                                                                                                                                                                                                                          |
| ------- | ------------ | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00` | u32          | node_key                    | `WaypointKey`. LOC `str_type=29`, `str_id1=node_key`. Unique                                                                                                                                                                                   |
| `+0x04` | u8           | enabled                     | `0` on 4 records, all named `UnKnown` (1503, 1706, 1831, 1839). See Disabled Nodes                                                                                                                                                             |
| `+0x05` | u8           | node_kind                   | `NodeKind`, the client's `ExplorationNodeType`. See the table below                                                                                                                                                                            |
| `+0x06` | u32          | node_key_dup                | Equals `node_key` in every record                                                                                                                                                                                                              |
| `+0x0A` | u32          | name_index                  | `Name`: index into `string_table`, Korean (640 distinct)                                                                                                                                                                                       |
| `+0x0E` | u16          | max_level                   | `MaxLevel`, always `1`                                                                                                                                                                                                                         |
| `+0x10` | u8           | has_contribution_cost       | `1` exactly when `contribution` is above 0 (959 records)                                                                                                                                                                                       |
| `+0x11` | u8           | is_auto_discovery           | `isAutoDiscovery`. `1` on every main node except Ossuary 133, Ossuary 134 and Velia Beach 1898, `0` on every sub-node                                                                                                                          |
| `+0x12` | u8           | is_main                     | `isMainNode`, the inverse of `is_sub_node`                                                                                                                                                                                                     |
| `+0x13` | u16          | minor_siege_region_key      | `MinorSiegeRegion`: the [`regioninfo.bss`](regioninfo_bss.md) key of the node war region this node belongs to, `0` for none. Set on 63 nodes, one per node war region                                                                          |
| `+0x15` | u16          | unknown_15                  | Set on 26 nodes, always to a `regioninfo.bss` key. See Open Questions                                                                                                                                                                          |
| `+0x17` | u32          | discovery_drop_key          | `GivingDropItemKeyOnDiscovery`: the drop group a player gets for finding the node. Unique where set (552 main nodes), `0` on every sub-node                                                                                                    |
| `+0x1B` | u32          | investment_drop_key         | `GivingDropItemKeyOnInvestment`: equals `discovery_drop_key` on 484 nodes, `0` on the other 68                                                                                                                                                 |
| `+0x1F` | f32          | radius                      | How near a player has to come to discover the node, in world cm: the sheet's `DiscoveryRange` minus 300 (see Field Names). `12700.0` on Velia, `0.0` only on Duvencrune 1651, a second Duvencrune far off the map that the Map view leaves out |
| `+0x23` | f32          | radius_squared              | `radius` squared in every record                                                                                                                                                                                                               |
| `+0x27` | u32          | description_index           | `Description`: index into `string_table`. 13 shared Korean descriptions, each maps 1:1 to LOC type 29 `str_id4=1`                                                                                                                              |
| `+0x2B` | u32          | manager_id                  | Character ID (LOC type 6) shared by a main node and its production nodes, `0` on 123 records                                                                                                                                                   |
| `+0x2F` | u32          | representative_id           | Character ID (LOC type 6) of the town's ruler or representative, set on 21 records                                                                                                                                                             |
| `+0x33` | u16          | decoration_static_key       | `DecorationStaticKey`, set on 235 nodes. Cities have round values: `1` Velia, `101` Heidel, `301` Calpheon, `1201` Valencia City                                                                                                               |
| `+0x35` | u32          | world_map_object_file_index | `WorldMapObjectFile`: index into `string_table`, always `2`, the empty string                                                                                                                                                                  |
| `+0x39` | u8           | expose_range                | `ExposeRange`, `1` to `185`. `3` on half the nodes                                                                                                                                                                                             |
| `+0x3A` | u32          | fog_calc_size               | `FogCalcSize`, `15` to `37`. `19` on 1,013 nodes                                                                                                                                                                                               |
| `+0x3E` | Need Item[3] | need_items                  | Items the investment costs, `0` in every record                                                                                                                                                                                                |
| `+0x62` | u16          | contribution                | `NeedExplorePoint`: contribution point cost, `0` to `3`                                                                                                                                                                                        |
| `+0x64` | i64          | need_money                  | `NeedMoney`, always `0`                                                                                                                                                                                                                        |
| `+0x6C` | f32[3]       | resurrection_point          | `ExploreResurrectionPointX`, `Y` and `Z`. Sub-nodes repeat their parent's point                                                                                                                                                                |
| `+0x78` | u8           | is_sub_node                 | `0` main node (615), `1` sub-node (465)                                                                                                                                                                                                        |

### Need Item (12 bytes)

| Offset  | Type | Field      | Notes                                            |
| ------- | ---- | ---------- | ------------------------------------------------ |
| `+0x00` | u32  | item_id    | `NeedItem1` to `NeedItem3`, always `0`           |
| `+0x04` | i64  | item_count | `NeedItemCount1` to `NeedItemCount3`, always `0` |

### List (variable: 4 bytes + values)

| Offset  | Type       | Field  | Notes               |
| ------- | ---------- | ------ | ------------------- |
| `+0x00` | u32        | count  | Number of values    |
| `+0x04` | u32[count] | values | See the table below |

| List   | Lengths (client 3561) | Content                                                                                              |
| ------ | --------------------- | ---------------------------------------------------------------------------------------------------- |
| 0      | 1 to 3                | `ContentsGroupKey`: the [hash](stringtable_bss.md) of each contents group key's decimal text. 1 entry on 1,028 records |
| 1 to 5 | 0 to 49               | Knowledge entry IDs (LOC `str_type=34`, `mentalcard.dbss`), 2,009 values, none twice                 |

Lists 2 to 5 are filled on 41 records of client 3561, mostly towns, cities, gates and hubs (Velia, Arehaza, Tarif, Heidel, Calpheon).

### Footer (variable: 4 bytes + rows)

| Offset  | Type              | Field | Notes          |
| ------- | ----------------- | ----- | -------------- |
| `+0x00` | u32               | count | Number of rows |
| `+0x04` | Footer Row[count] | rows  | See Footer Row |

### Footer Row (6 bytes)

| Offset  | Type | Field      | Notes                                                                                           |
| ------- | ---- | ---------- | ----------------------------------------------------------------------------------------------- |
| `+0x00` | u16  | index      | 118 distinct values in `0` to `1454`, not sorted                                                |
| `+0x02` | u16  | node_key   | Always a main node key, mostly of Dangerous and Normal nodes                                    |
| `+0x04` | u16  | unknown_04 | Always `0`. As every other node key of the file is a u32, it may be the high half of `node_key` |

Some nodes appear twice (Castle Ruins 324 with index 21 and 153, Bloody Monastery 325 with 19 and 150).

### String Table (variable: 4 bytes + strings)

Each entry is a `pstr`: the u8 `is_wide` is `1` (UTF-16LE) on every entry but
the empty one (`0`, UTF-8), the u32 is the payload length in bytes with no
terminator, and the payload is Korean text.

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count |                     |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries |

## Layout 6

Clients before 3561 have u16 character keys: `manager_id` and
`representative_id` are two bytes shorter each.

### Node Record (variable: 121 bytes + lists)

| Offset       | Type      | Field            | Notes |
| ------------ | --------- | ---------------- | ----- |
| `+0x00`      | Node Head | head             |       |
| `+0x75`      | List[6]   | lists            |       |
| `lists+0x00` | u32       | unknown_lists_00 |       |

### Node Head (117 bytes)

| Offset  | Type         | Field                       | Notes                                                                      |
| ------- | ------------ | --------------------------- | -------------------------------------------------------------------------- |
| `+0x00` | u32          | node_key                    |                                                                            |
| `+0x04` | u8           | enabled                     |                                                                            |
| `+0x05` | u8           | node_kind                   |                                                                            |
| `+0x06` | u32          | node_key_dup                |                                                                            |
| `+0x0A` | u32          | name_index                  |                                                                            |
| `+0x0E` | u16          | max_level                   |                                                                            |
| `+0x10` | u8           | has_contribution_cost       |                                                                            |
| `+0x11` | u8           | is_auto_discovery           |                                                                            |
| `+0x12` | u8           | is_main                     |                                                                            |
| `+0x13` | u16          | minor_siege_region_key      |                                                                            |
| `+0x15` | u16          | unknown_15                  |                                                                            |
| `+0x17` | u32          | discovery_drop_key          |                                                                            |
| `+0x1B` | u32          | investment_drop_key         |                                                                            |
| `+0x1F` | f32          | radius                      |                                                                            |
| `+0x23` | f32          | radius_squared              |                                                                            |
| `+0x27` | u32          | description_index           |                                                                            |
| `+0x2B` | u16          | manager_id                  |                                                                            |
| `+0x2D` | u16          | representative_id           |                                                                            |
| `+0x2F` | u16          | decoration_static_key       |                                                                            |
| `+0x31` | u32 = 2      | world_map_object_file_index | Always `2`. It tells Layouts 3 and 6 apart, whose heads have the same size |
| `+0x35` | u8           | expose_range                |                                                                            |
| `+0x36` | u32          | fog_calc_size               |                                                                            |
| `+0x3A` | Need Item[3] | need_items                  |                                                                            |
| `+0x5E` | u16          | contribution                |                                                                            |
| `+0x60` | i64          | need_money                  |                                                                            |
| `+0x68` | f32[3]       | resurrection_point          |                                                                            |
| `+0x74` | u8           | is_sub_node                 |                                                                            |

## Layout 5

`discovery_drop_key` and `investment_drop_key` are u16.

### Node Record (variable: 117 bytes + lists)

| Offset       | Type      | Field            | Notes |
| ------------ | --------- | ---------------- | ----- |
| `+0x00`      | Node Head | head             |       |
| `+0x71`      | List[6]   | lists            |       |
| `lists+0x00` | u32       | unknown_lists_00 |       |

### Node Head (113 bytes)

| Offset  | Type         | Field                       | Notes |
| ------- | ------------ | --------------------------- | ----- |
| `+0x00` | u32          | node_key                    |       |
| `+0x04` | u8           | enabled                     |       |
| `+0x05` | u8           | node_kind                   |       |
| `+0x06` | u32          | node_key_dup                |       |
| `+0x0A` | u32          | name_index                  |       |
| `+0x0E` | u16          | max_level                   |       |
| `+0x10` | u8           | has_contribution_cost       |       |
| `+0x11` | u8           | is_auto_discovery           |       |
| `+0x12` | u8           | is_main                     |       |
| `+0x13` | u16          | minor_siege_region_key      |       |
| `+0x15` | u16          | unknown_15                  |       |
| `+0x17` | u16          | discovery_drop_key          |       |
| `+0x19` | u16          | investment_drop_key         |       |
| `+0x1B` | f32          | radius                      |       |
| `+0x1F` | f32          | radius_squared              |       |
| `+0x23` | u32          | description_index           |       |
| `+0x27` | u16          | manager_id                  |       |
| `+0x29` | u16          | representative_id           |       |
| `+0x2B` | u16          | decoration_static_key       |       |
| `+0x2D` | u32 = 2      | world_map_object_file_index |       |
| `+0x31` | u8           | expose_range                |       |
| `+0x32` | u32          | fog_calc_size               |       |
| `+0x36` | Need Item[3] | need_items                  |       |
| `+0x5A` | u16          | contribution                |       |
| `+0x5C` | i64          | need_money                  |       |
| `+0x64` | f32[3]       | resurrection_point          |       |
| `+0x70` | u8           | is_sub_node                 |       |

## Layout 4

A u16 `need_support_point` follows `contribution`.

### Node Record (variable: 119 bytes + lists)

| Offset       | Type      | Field            | Notes |
| ------------ | --------- | ---------------- | ----- |
| `+0x00`      | Node Head | head             |       |
| `+0x73`      | List[6]   | lists            |       |
| `lists+0x00` | u32       | unknown_lists_00 |       |

### Node Head (115 bytes)

| Offset  | Type         | Field                       | Notes                          |
| ------- | ------------ | --------------------------- | ------------------------------ |
| `+0x00` | u32          | node_key                    |                                |
| `+0x04` | u8           | enabled                     |                                |
| `+0x05` | u8           | node_kind                   |                                |
| `+0x06` | u32          | node_key_dup                |                                |
| `+0x0A` | u32          | name_index                  |                                |
| `+0x0E` | u16          | max_level                   |                                |
| `+0x10` | u8           | has_contribution_cost       |                                |
| `+0x11` | u8           | is_auto_discovery           |                                |
| `+0x12` | u8           | is_main                     |                                |
| `+0x13` | u16          | minor_siege_region_key      |                                |
| `+0x15` | u16          | unknown_15                  |                                |
| `+0x17` | u16          | discovery_drop_key          |                                |
| `+0x19` | u16          | investment_drop_key         |                                |
| `+0x1B` | f32          | radius                      |                                |
| `+0x1F` | f32          | radius_squared              |                                |
| `+0x23` | u32          | description_index           |                                |
| `+0x27` | u16          | manager_id                  |                                |
| `+0x29` | u16          | representative_id           |                                |
| `+0x2B` | u16          | decoration_static_key       |                                |
| `+0x2D` | u32 = 2      | world_map_object_file_index |                                |
| `+0x31` | u8           | expose_range                |                                |
| `+0x32` | u32          | fog_calc_size               |                                |
| `+0x36` | Need Item[3] | need_items                  |                                |
| `+0x5A` | u16          | contribution                |                                |
| `+0x5C` | u16          | need_support_point          | `NeedSupportPoint`, always `0` |
| `+0x5E` | i64          | need_money                  |                                |
| `+0x66` | f32[3]       | resurrection_point          |                                |
| `+0x72` | u8           | is_sub_node                 |                                |

## Layout 3

A third character key, `unknown_2b`, follows `representative_id`.

### Node Record (variable: 121 bytes + lists)

| Offset       | Type      | Field            | Notes |
| ------------ | --------- | ---------------- | ----- |
| `+0x00`      | Node Head | head             |       |
| `+0x75`      | List[6]   | lists            |       |
| `lists+0x00` | u32       | unknown_lists_00 |       |

### Node Head (117 bytes)

| Offset  | Type         | Field                       | Notes                                                                                  |
| ------- | ------------ | --------------------------- | -------------------------------------------------------------------------------------- |
| `+0x00` | u32          | node_key                    |                                                                                        |
| `+0x04` | u8           | enabled                     |                                                                                        |
| `+0x05` | u8           | node_kind                   |                                                                                        |
| `+0x06` | u32          | node_key_dup                |                                                                                        |
| `+0x0A` | u32          | name_index                  |                                                                                        |
| `+0x0E` | u16          | max_level                   |                                                                                        |
| `+0x10` | u8           | has_contribution_cost       |                                                                                        |
| `+0x11` | u8           | is_auto_discovery           |                                                                                        |
| `+0x12` | u8           | is_main                     |                                                                                        |
| `+0x13` | u16          | minor_siege_region_key      |                                                                                        |
| `+0x15` | u16          | unknown_15                  |                                                                                        |
| `+0x17` | u16          | discovery_drop_key          |                                                                                        |
| `+0x19` | u16          | investment_drop_key         |                                                                                        |
| `+0x1B` | f32          | radius                      |                                                                                        |
| `+0x1F` | f32          | radius_squared              |                                                                                        |
| `+0x23` | u32          | description_index           |                                                                                        |
| `+0x27` | u16          | manager_id                  |                                                                                        |
| `+0x29` | u16          | representative_id           |                                                                                        |
| `+0x2B` | u16          | unknown_2b                  | A third character ID on some main nodes. Not in Layout 4 and later. See Open Questions |
| `+0x2D` | u16          | decoration_static_key       |                                                                                        |
| `+0x2F` | u32 = 2      | world_map_object_file_index | Always `2`. It tells Layouts 3 and 6 apart, whose heads have the same size             |
| `+0x33` | u8           | expose_range                |                                                                                        |
| `+0x34` | u32          | fog_calc_size               |                                                                                        |
| `+0x38` | Need Item[3] | need_items                  |                                                                                        |
| `+0x5C` | u16          | contribution                |                                                                                        |
| `+0x5E` | u16          | need_support_point          |                                                                                        |
| `+0x60` | i64          | need_money                  |                                                                                        |
| `+0x68` | f32[3]       | resurrection_point          |                                                                                        |
| `+0x74` | u8           | is_sub_node                 |                                                                                        |

## Layout 2

The file has no Footer and the Node Head no `unknown_15`. The hex in
`unknown_2b` is its offset in Layout 3. On client 1784 the file has 816
records and 503 strings, and `contribution` goes up to `5`.

### File Layout

| Offset              | Type                      | Field              | Notes                                               |
| ------------------- | ------------------------- | ------------------ | --------------------------------------------------- |
| `+0x00`             | char[4]                   | magic              | `PABR` (ASCII)                                      |
| `+0x04`             | u32                       | record_count       |                                                     |
| `+0x08`             | Node Record[record_count] | records            |                                                     |
| `records+0x00`      | String Table              | string_table       | Directly after the records, there is no Footer      |
| `string_table+0x00` | u32                       | string_table_start | Absolute file offset of `string_table.string_count` |
| `string_table+0x04` | u32                       | zero               |                                                     |

### Node Record (variable: 119 bytes + lists)

| Offset       | Type      | Field            | Notes |
| ------------ | --------- | ---------------- | ----- |
| `+0x00`      | Node Head | head             |       |
| `+0x73`      | List[6]   | lists            |       |
| `lists+0x00` | u32       | unknown_lists_00 |       |

### Node Head (115 bytes)

| Offset  | Type         | Field                       | Notes |
| ------- | ------------ | --------------------------- | ----- |
| `+0x00` | u32          | node_key                    |       |
| `+0x04` | u8           | enabled                     |       |
| `+0x05` | u8           | node_kind                   |       |
| `+0x06` | u32          | node_key_dup                |       |
| `+0x0A` | u32          | name_index                  |       |
| `+0x0E` | u16          | max_level                   |       |
| `+0x10` | u8           | has_contribution_cost       |       |
| `+0x11` | u8           | is_auto_discovery           |       |
| `+0x12` | u8           | is_main                     |       |
| `+0x13` | u16          | minor_siege_region_key      |       |
| `+0x15` | u16          | discovery_drop_key          |       |
| `+0x17` | u16          | investment_drop_key         |       |
| `+0x19` | f32          | radius                      |       |
| `+0x1D` | f32          | radius_squared              |       |
| `+0x21` | u32          | description_index           |       |
| `+0x25` | u16          | manager_id                  |       |
| `+0x27` | u16          | representative_id           |       |
| `+0x29` | u16          | unknown_2b                  |       |
| `+0x2B` | u16          | decoration_static_key       |       |
| `+0x2D` | u32 = 2      | world_map_object_file_index |       |
| `+0x31` | u8           | expose_range                |       |
| `+0x32` | u32          | fog_calc_size               |       |
| `+0x36` | Need Item[3] | need_items                  |       |
| `+0x5A` | u16          | contribution                |       |
| `+0x5C` | u16          | need_support_point          |       |
| `+0x5E` | i64          | need_money                  |       |
| `+0x66` | f32[3]       | resurrection_point          |       |
| `+0x72` | u8           | is_sub_node                 |       |

## Layout 1

The Node Head has no third character key.

### Node Record (variable: 117 bytes + lists)

| Offset       | Type      | Field            | Notes |
| ------------ | --------- | ---------------- | ----- |
| `+0x00`      | Node Head | head             |       |
| `+0x71`      | List[6]   | lists            |       |
| `lists+0x00` | u32       | unknown_lists_00 |       |

### Node Head (113 bytes)

| Offset  | Type         | Field                       | Notes |
| ------- | ------------ | --------------------------- | ----- |
| `+0x00` | u32          | node_key                    |       |
| `+0x04` | u8           | enabled                     |       |
| `+0x05` | u8           | node_kind                   |       |
| `+0x06` | u32          | node_key_dup                |       |
| `+0x0A` | u32          | name_index                  |       |
| `+0x0E` | u16          | max_level                   |       |
| `+0x10` | u8           | has_contribution_cost       |       |
| `+0x11` | u8           | is_auto_discovery           |       |
| `+0x12` | u8           | is_main                     |       |
| `+0x13` | u16          | minor_siege_region_key      |       |
| `+0x15` | u16          | discovery_drop_key          |       |
| `+0x17` | u16          | investment_drop_key         |       |
| `+0x19` | f32          | radius                      |       |
| `+0x1D` | f32          | radius_squared              |       |
| `+0x21` | u32          | description_index           |       |
| `+0x25` | u16          | manager_id                  |       |
| `+0x27` | u16          | representative_id           |       |
| `+0x29` | u16          | decoration_static_key       |       |
| `+0x2B` | u32 = 2      | world_map_object_file_index |       |
| `+0x2F` | u8           | expose_range                |       |
| `+0x30` | u32          | fog_calc_size               |       |
| `+0x34` | Need Item[3] | need_items                  |       |
| `+0x58` | u16          | contribution                |       |
| `+0x5A` | u16          | need_support_point          |       |
| `+0x5C` | i64          | need_money                  |       |
| `+0x64` | f32[3]       | resurrection_point          |       |
| `+0x70` | u8           | is_sub_node                 |       |

## `node_kind` Values

Names come from the client's `CppEnums.ExplorationNodeType` in `global_define_cpp_enum.luac` (member order `eExplorationNodeType_Normal` ... `eExplorationNodeType_Excavation`, then `_Count`=16; the client spells member 1 `Viliage`).

| Value | Enum         | Count (client 3561) | Examples                                               |
| ----- | ------------ | ------------------- | ------------------------------------------------------ |
| 0     | Normal       | 462                 | Wale Farm 65, Wolf Hills 66, Racid Island 1008         |
| 1     | Viliage      | 33                  | Western Guard Camp 2, Shakatu 1314, Tarif 1141         |
| 2     | City         | 14                  | Velia 1, Heidel 301, Calpheon 601, Altinova 1101       |
| 3     | Gate         | 56                  | Western Gateway 4, Heidel Pass 6, Mediah Castle 1152   |
| 4     | Farm         | 50                  | Potato Farming 131, Cinnamon Farming 1207              |
| 5     | Trade        | 5                   | Bartali Farm 21, Alejandro Farm 321, Grándiha 1738     |
| 6     | Collect      | 59                  | Gathering sub-nodes                                    |
| 7     | Quarry       | 83                  | Mining sub-nodes                                       |
| 8     | Logging      | 79                  | Lumbering sub-nodes                                    |
| 9     | Dangerous    | 68                  | Cron Castle 3, Goblin Cave 23                          |
| 10    | Finance      | 24                  | Investment Bank sub-nodes                              |
| 11    | FishTrap     | 41                  | Fish Drying Yard sub-nodes                             |
| 12    | MinorFinance | 2                   | Norma Leight 611 and Valentine 612 Investment Banks    |
| 13    | MonopolyFarm | 44                  | Specialties sub-nodes                                  |
| 14    | Craft        | 8                   | Chicken Meat Production 132, Honey Production 432      |
| 15    | Excavation   | 52                  | Excavation sub-nodes, Chiro's Figurehead Workshop 1736 |

## Manager Families

`manager_id` groups 957 records into 523 families (client 3561). Each family normally has exactly one main node plus its production sub-nodes (Wale 40605: Wale Farm 65, Specialties 109, Olives 204). Exceptions:

| Family                 | Shape                                                                 |
| ---------------------- | --------------------------------------------------------------------- |
| 47608 Jinwan           | Four Farm sub-nodes (1879-1882), no main node                         |
| 47278 Borabae          | Farm/Gathering sub-nodes (1826-1829), no main node                    |
| 40001 Islin Bartali    | Four Normal pseudo nodes (858, 961, 962, 963), all flagged sub-node   |
| 40025 Emma Bartali     | Bartali Farm 21 plus Ossuary 133 and 134 as extra main nodes          |
| 40026 Severo Loggia    | Loggia Farm 26 plus Velia Beach 1898 as an extra main node            |

Two main nodes have a `contribution` above 0 but no family: Duvencrune 1651 (1 CP, the live city is 1649) and `UnKnown` 1706 (3 CP).

## Field Names

I compared the client 1784 file with `Explore_Table`, the developer sheet of
the same client. Its 816 rows have the same node keys as the 816 records:

| Field                                                                   | Column                                                          | Rows equal |
| ----------------------------------------------------------------------- | --------------------------------------------------------------- | ---------- |
| `node_kind`                                                             | `NodeKind`                                                      | 816        |
| `max_level`                                                             | `MaxLevel`                                                      | 816        |
| `is_auto_discovery`                                                     | `isAutoDiscovery`                                               | 816        |
| `is_main`                                                               | `isMainNode`                                                    | 816        |
| `minor_siege_region_key`                                                | `MinorSiegeRegion`                                              | 746        |
| `discovery_drop_key`, `investment_drop_key`                             | `GivingDropItemKeyOnDiscovery`, `GivingDropItemKeyOnInvestment` | 816        |
| `radius`                                                                | `DiscoveryRange` - 300                                          | 816, with 22 values from `700` (sheet `1000`) to `54700` (`55000`) |
| `decoration_static_key`                                                 | `DecorationStaticKey`                                           | 816        |
| `expose_range`, `fog_calc_size`                                         | `ExposeRange`, `FogCalcSize`                                    | 816        |
| `contribution`                                                          | `NeedExplorePoint`                                              | 816        |
| `resurrection_point`                                                    | `ExploreResurrectionPointX`, `Y`, `Z`                           | 816        |
| List 0                                                                  | `ContentsGroupKey`, hashed                                      | 816        |

Of the 70 nodes with another `MinorSiegeRegion`, 51 are `0` in the file and 19
are set only in the file. On client 1784 the field is set on 76 nodes, and the
region is a village war area (`is_village_war_zone` in `regioninfo.bss`) on
each. On client 3537 `radius` is still `DiscoveryRange` - 300 on 793 of the
806 shared nodes. Why the file holds 300 less is open.

## Disabled Nodes

A node whose contents group is switched off in the client has `enabled` `0`
and the name `UnKnown` (checked in the game code of client 1784): 19 nodes on
client 1784 and 4 on client 3561.

## Notes

- Cross-checked against an independent node dataset (849 nodes, keyed by the same `node_key`): `contribution` matches the node's CP cost on all 849, `is_sub_node` matches on 847, and every node that dataset marks as a city has `node_kind` `1` or `2`. The exceptions are Mining site 156 and Fish Drying Yard 2 (1044), which the file flags as sub-nodes, and Oquilla's Eye 1727, which is kind `City` there but not a city in the dataset.
- The file has no same-stem companion in the current PAZ listing. The handler loads `waypoint_binary/mapdata_realexplore2.bwp` for the Connections columns.
- LOC type 34 also has entries for most node keys, but they are unrelated knowledge entries (key 65 is `Cron Castle Altar` in type 34, while the inline Korean name `웨일 농장` matches type 29 `Wale Farm`).
- All 45 `planttown.bss` node IDs and all 394 `plantzone.dbss` record IDs are keys in this file; every plant zone is a sub-node.
- The node links are not in this file; they are in [`mapdata_realexplore2.bwp`](../other/waypoint_bwp.md), keyed by the same node keys. There each plant zone has exactly one link, its parent node, which is not always the `manager_id` main node: Specialties 1563 links to Arehaza (1380), its family's main node is Areha Palm Forest (1379).
- On client 3458, 1,076 of the 1,080 nodes have links. The four without are Tiamat Sea (2114), Oceanus Sea (2113), Red Battlefield (1378) and Pit of the Undying (1745). Five links go to waypoints with no record here, for example Runn Gateway Intersection (1313) to 1320 and 1323 (`field(shakatu_area)`, `field(atumach)`); they have no LOC type 29 name either. The links match the in-game worldmap for the nodes I checked: Velia links to Bartali, Finto and Loggia Farms, Forest of Plunder, Coastal Cave, the two investment banks, Luivano Island and Velia Beach; Western Guard Camp to Western Gateway, Bandit's Den Byway, Imp Cave and Toscani Farm.

## Open Questions

### Second Region Key

`unknown_15` (Layout 3 and later) is a `regioninfo.bss` key on every node that
sets it, 26 on client 3561. 25 of them hold the region whose own `node_key` is
this node. It equals `minor_siege_region_key` on 6 of them, and on client 2130
on all 25 nodes that set it. No sheet names it, as the sheet is older than the
field. What these nodes share is open.

### Third Character Key

`unknown_2b` (Layouts 2 and 3) is a character ID on 21 nodes of client 1784:
`40001` on Velia 1, `41010` on Heidel 301, `42001` on Calpheon 601. The sheet
has no column for any of the three character keys. `manager_id` and
`representative_id` follow what the characters are, the role of the third is
open.

### Last Number of a Node

`unknown_lists_00` is `0` on every node of every client from 1280 on. It sits
where [`regioninfo.bss`](regioninfo_bss.md) and
[`territoryinfo.bss`](territoryinfo_bss.md) keep `text_no`, the row number of
their name in `Head_LanguageData`, which is also `0` in every file. Nothing
names it here yet.

### Footer Index

The footer `index` values and why some nodes appear twice are not mapped to any other table.

### Knowledge List Roles

Lists 1 to 5 all hold knowledge entry IDs, but what separates list 1 from lists 2 to 5 (filled on 41 mostly town and hub records) is not confirmed.

### Clients Before 1280

Clients 606 to 1276 ship the file with a head none of the layouts reads. I
have not worked it out.
