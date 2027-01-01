# `instancespawninfo.bss` Format

## Purpose

The hunting grounds of the private monster zones (personal fields, Marni's
Realm): per zone a sector box, a centre point and radius, the Korean area
name, the recommended AP, the scroll a deep entry consumes and the entry
type. The Personal Field window (`panel_window_personalfield_main_all_1.luac`)
lists them through `ToClient_getInstanceSpawnInfoWrapperByIndex(index)`.
On client 3482 the file has 54 zones, from Tshira Ruins (recommended AP
140) to Event Horizon (420). The file is a u32 count and variable rows,
with no PABR magic.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records | Row bytes                 |
| ------ | -------------- | ----------------------- | ----- | ------- | ------------------------- |
| 7      | 3435 and later | `instancespawninfo.bss` | 4,582 | 54 Row  | 74 to 98, 85 on average   |
| 6      | 3125 to 3426   | `instancespawninfo.bss` | 5,122 | 54 Row  | 84 to 108, 95 on average  |
| 5      | 3002 to 3118   | `instancespawninfo.bss` | 4,592 | 44 Row  | 93 to 117, 104 on average |
| 4      | 2134 to 2995   | `instancespawninfo.bss` | 3,490 | 38 Row  | 80 to 104, 92 on average  |
| 3      | 1881 to 2130   | `instancespawninfo.bss` | 2,266 | 25 Row  | 78 to 102, 90 on average  |
| 2      | 1854 to 1871   | `instancespawninfo.bss` | 40    | 1 Row   | 36                        |
| 1      | 1846           | `instancespawninfo.bss` | 24    | 1 Row   | 20                        |

| Layout | File                    | Known           | Unknown       |
| ------ | ----------------------- | --------------- | ------------- |
| 7      | `instancespawninfo.bss` | 3,664 B (80.0%) | 918 B (20.0%) |
| 6      | `instancespawninfo.bss` | 4,204 B (82.1%) | 918 B (17.9%) |
| 5      | `instancespawninfo.bss` | 4,064 B (88.5%) | 528 B (11.5%) |
| 4      | `instancespawninfo.bss` | 3,338 B (95.6%) | 152 B (4.4%)  |
| 3      | `instancespawninfo.bss` | 2,216 B (97.8%) | 50 B (2.2%)   |
| 2      | `instancespawninfo.bss` | 38 B (95.0%)    | 2 B (5.0%)    |
| 1      | `instancespawninfo.bss` | 22 B (91.7%)    | 2 B (8.3%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 7 | `e1c1700e650f`  |
| 3561   | Layout 7 | `e1c1700e650f`  |
| 3537   | Layout 7 | `e1c1700e650f`  |
| 3483   | Layout 7 | `e1c1700e650f`  |
| 3482   | Layout 7 | `e1c1700e650f`  |
| 3474   | Layout 7 | `e1c1700e650f`  |
| 3473   | Layout 7 | `e1c1700e650f`  |
| 3464   | Layout 7 | `e1c1700e650f`  |
| 3458   | Layout 7 | `e1c1700e650f`  |
| 3454   | Layout 7 | `e1c1700e650f`  |
| 3444   | Layout 7 | `e1c1700e650f`  |
| 3435   | Layout 7 | `e1c1700e650f`  |
| 3426   | Layout 6 | `e1c1700e650f`  |
| 3418   | Layout 6 | `e1c1700e650f`  |
| 3412   | Layout 6 | `e1c1700e650f`  |
| 3402   | Layout 6 | `e1c1700e650f`  |
| 3396   | Layout 6 | `e1c1700e650f`  |
| 3387   | Layout 6 | `e1c1700e650f`  |
| 3381   | Layout 6 | `e1c1700e650f`  |
| 3373   | Layout 6 | `e1c1700e650f`  |
| 3364   | Layout 6 | `e1c1700e650f`  |
| 3356   | Layout 6 | `e1c1700e650f`  |
| 3349   | Layout 6 | `e1c1700e650f`  |
| 3342   | Layout 6 | `e1c1700e650f`  |
| 3335   | Layout 6 | `e1c1700e650f`  |
| 3326   | Layout 6 | `e1c1700e650f`  |
| 3321   | Layout 6 | `e1c1700e650f`  |
| 3314   | Layout 6 | `e1c1700e650f`  |
| 3303   | Layout 6 | `e1c1700e650f`  |
| 3302   | Layout 6 | `e1c1700e650f`  |
| 3293   | Layout 6 | `e1c1700e650f`  |
| 3283   | Layout 6 | `e1c1700e650f`  |
| 3275   | Layout 6 | `e1c1700e650f`  |
| 3267   | Layout 6 | `e1c1700e650f`  |
| 3258   | Layout 6 | `e1c1700e650f`  |
| 3251   | Layout 6 | `e1c1700e650f`  |
| 3242   | Layout 6 | `e1c1700e650f`  |
| 3235   | Layout 6 | `e1c1700e650f`  |
| 3229   | Layout 6 | `e1c1700e650f`  |
| 3212   | Layout 6 | `e1c1700e650f`  |
| 3203   | Layout 6 | `e1c1700e650f`  |
| 3193   | Layout 6 | `e1c1700e650f`  |
| 3186   | Layout 6 | `e1c1700e650f`  |
| 3177   | Layout 6 | `e1c1700e650f`  |
| 3169   | Layout 6 | `e1c1700e650f`  |
| 3158   | Layout 6 | `e1c1700e650f`  |
| 3151   | Layout 6 | `e1c1700e650f`  |
| 3144   | Layout 6 | `e1c1700e650f`  |
| 3133   | Layout 6 | `e1c1700e650f`  |
| 3125   | Layout 6 | `e1c1700e650f`  |
| 3118   | Layout 5 | `e1c1700e650f`  |
| 3111   | Layout 5 | `e1c1700e650f`  |
| 3103   | Layout 5 | `e1c1700e650f`  |
| 3095   | Layout 5 | `e1c1700e650f`  |
| 3086   | Layout 5 | `e1c1700e650f`  |
| 3072   | Layout 5 | `e1c1700e650f`  |
| 3062   | Layout 5 | `e1c1700e650f`  |
| 3052   | Layout 5 | `e1c1700e650f`  |
| 3045   | Layout 5 | `e1c1700e650f`  |
| 3037   | Layout 5 | `e1c1700e650f`  |
| 3030   | Layout 5 | `e1c1700e650f`  |
| 3021   | Layout 5 | `e1c1700e650f`  |
| 3012   | Layout 5 | `e1c1700e650f`  |
| 3002   | Layout 5 | `e1c1700e650f`  |
| 2995   | Layout 4 | `e1c1700e650f`  |
| 2987   | Layout 4 | `e1c1700e650f`  |
| 2978   | Layout 4 | `e1c1700e650f`  |
| 2970   | Layout 4 | `e1c1700e650f`  |
| 2959   | Layout 4 | `e1c1700e650f`  |
| 2951   | Layout 4 | `e1c1700e650f`  |
| 2942   | Layout 4 | `e1c1700e650f`  |
| 2935   | Layout 4 | `e1c1700e650f`  |
| 2932   | Layout 4 | `e1c1700e650f`  |
| 2923   | Layout 4 | `e1c1700e650f`  |
| 2919   | Layout 4 | `e1c1700e650f`  |
| 2907   | Layout 4 | `e1c1700e650f`  |
| 2900   | Layout 4 | `e1c1700e650f`  |
| 2891   | Layout 4 | `e1c1700e650f`  |
| 2882   | Layout 4 | `e1c1700e650f`  |
| 2872   | Layout 4 | `e1c1700e650f`  |
| 2863   | Layout 4 | `e1c1700e650f`  |
| 2855   | Layout 4 | `e1c1700e650f`  |
| 2849   | Layout 4 | `e1c1700e650f`  |
| 2844   | Layout 4 | `e1c1700e650f`  |
| 2834   | Layout 4 | `e1c1700e650f`  |
| 2825   | Layout 4 | `e1c1700e650f`  |
| 2819   | Layout 4 | `e1c1700e650f`  |
| 2811   | Layout 4 | `e1c1700e650f`  |
| 2803   | Layout 4 | `e1c1700e650f`  |
| 2794   | Layout 4 | `e1c1700e650f`  |
| 2783   | Layout 4 | `e1c1700e650f`  |
| 2774   | Layout 4 | `e1c1700e650f`  |
| 2765   | Layout 4 | `e1c1700e650f`  |
| 2756   | Layout 4 | `e1c1700e650f`  |
| 2750   | Layout 4 | `e1c1700e650f`  |
| 2743   | Layout 4 | `e1c1700e650f`  |
| 2736   | Layout 4 | `e1c1700e650f`  |
| 2726   | Layout 4 | `e1c1700e650f`  |
| 2717   | Layout 4 | `e1c1700e650f`  |
| 2709   | Layout 4 | `e1c1700e650f`  |
| 2703   | Layout 4 | `e1c1700e650f`  |
| 2695   | Layout 4 | `e1c1700e650f`  |
| 2684   | Layout 4 | `e1c1700e650f`  |
| 2672   | Layout 4 | `e1c1700e650f`  |
| 2665   | Layout 4 | `e1c1700e650f`  |
| 2657   | Layout 4 | `e1c1700e650f`  |
| 2649   | Layout 4 | `e1c1700e650f`  |
| 2644   | Layout 4 | `e1c1700e650f`  |
| 2637   | Layout 4 | `e1c1700e650f`  |
| 2629   | Layout 4 | `e1c1700e650f`  |
| 2619   | Layout 4 | `e1c1700e650f`  |
| 2612   | Layout 4 | `e1c1700e650f`  |
| 2606   | Layout 4 | `e1c1700e650f`  |
| 2602   | Layout 4 | `e1c1700e650f`  |
| 2601   | Layout 4 | `e1c1700e650f`  |
| 2592   | Layout 4 | `e1c1700e650f`  |
| 2583   | Layout 4 | `e1c1700e650f`  |
| 2575   | Layout 4 | `e1c1700e650f`  |
| 2567   | Layout 4 | `e1c1700e650f`  |
| 2560   | Layout 4 | `e1c1700e650f`  |
| 2553   | Layout 4 | `e1c1700e650f`  |
| 2545   | Layout 4 | `e1c1700e650f`  |
| 2538   | Layout 4 | `e1c1700e650f`  |
| 2529   | Layout 4 | `e1c1700e650f`  |
| 2519   | Layout 4 | `e1c1700e650f`  |
| 2513   | Layout 4 | `e1c1700e650f`  |
| 2510   | Layout 4 | `e1c1700e650f`  |
| 2507   | Layout 4 | `e1c1700e650f`  |
| 2503   | Layout 4 | `e1c1700e650f`  |
| 2498   | Layout 4 | `e1c1700e650f`  |
| 2492   | Layout 4 | `e1c1700e650f`  |
| 2487   | Layout 4 | `e1c1700e650f`  |
| 2480   | Layout 4 | `e1c1700e650f`  |
| 2474   | Layout 4 | `e1c1700e650f`  |
| 2468   | Layout 4 | `e1c1700e650f`  |
| 2460   | Layout 4 | `e1c1700e650f`  |
| 2453   | Layout 4 | `e1c1700e650f`  |
| 2444   | Layout 4 | `e1c1700e650f`  |
| 2438   | Layout 4 | `e1c1700e650f`  |
| 2434   | Layout 4 | `e1c1700e650f`  |
| 2429   | Layout 4 | `e1c1700e650f`  |
| 2421   | Layout 4 | `e1c1700e650f`  |
| 2414   | Layout 4 | `e1c1700e650f`  |
| 2407   | Layout 4 | `e1c1700e650f`  |
| 2401   | Layout 4 | `e1c1700e650f`  |
| 2397   | Layout 4 | `e1c1700e650f`  |
| 2393   | Layout 4 | `e1c1700e650f`  |
| 2384   | Layout 4 | `e1c1700e650f`  |
| 2378   | Layout 4 | `e1c1700e650f`  |
| 2372   | Layout 4 | `e1c1700e650f`  |
| 2358   | Layout 4 | `e1c1700e650f`  |
| 2352   | Layout 4 | `e1c1700e650f`  |
| 2347   | Layout 4 | `e1c1700e650f`  |
| 2343   | Layout 4 | `e1c1700e650f`  |
| 2335   | Layout 4 | `e1c1700e650f`  |
| 2327   | Layout 4 | `e1c1700e650f`  |
| 2324   | Layout 4 | `e1c1700e650f`  |
| 2319   | Layout 4 | `e1c1700e650f`  |
| 2313   | Layout 4 | `e1c1700e650f`  |
| 2308   | Layout 4 | `e1c1700e650f`  |
| 2302   | Layout 4 | `e1c1700e650f`  |
| 2295   | Layout 4 | `e1c1700e650f`  |
| 2290   | Layout 4 | `e1c1700e650f`  |
| 2284   | Layout 4 | `e1c1700e650f`  |
| 2276   | Layout 4 | `e1c1700e650f`  |
| 2269   | Layout 4 | `e1c1700e650f`  |
| 2259   | Layout 4 | `e1c1700e650f`  |
| 2250   | Layout 4 | `e1c1700e650f`  |
| 2243   | Layout 4 | `e1c1700e650f`  |
| 2235   | Layout 4 | `e1c1700e650f`  |
| 2229   | Layout 4 | `e1c1700e650f`  |
| 2224   | Layout 4 | `e1c1700e650f`  |
| 2218   | Layout 4 | `e1c1700e650f`  |
| 2215   | Layout 4 | `e1c1700e650f`  |
| 2207   | Layout 4 | `e1c1700e650f`  |
| 2203   | Layout 4 | `e1c1700e650f`  |
| 2196   | Layout 4 | `e1c1700e650f`  |
| 2192   | Layout 4 | `e1c1700e650f`  |
| 2189   | Layout 4 | `e1c1700e650f`  |
| 2183   | Layout 4 | `e1c1700e650f`  |
| 2179   | Layout 4 | `e1c1700e650f`  |
| 2171   | Layout 4 | `e1c1700e650f`  |
| 2163   | Layout 4 | `e1c1700e650f`  |
| 2156   | Layout 4 | `e1c1700e650f`  |
| 2151   | Layout 4 | `e1c1700e650f`  |
| 2147   | Layout 4 | `e1c1700e650f`  |
| 2142   | Layout 4 | `e1c1700e650f`  |
| 2138   | Layout 4 | `e1c1700e650f`  |
| 2134   | Layout 4 | `e1c1700e650f`  |
| 2130   | Layout 3 | `e1c1700e650f`  |
| 2122   | Layout 3 | `e1c1700e650f`  |
| 2107   | Layout 3 | `e1c1700e650f`  |
| 2098   | Layout 3 | `e1c1700e650f`  |
| 2089   | Layout 3 | `e1c1700e650f`  |
| 2081   | Layout 3 | `e1c1700e650f`  |
| 2073   | Layout 3 | `e1c1700e650f`  |
| 2067   | Layout 3 | `e1c1700e650f`  |
| 2063   | Layout 3 | `e1c1700e650f`  |
| 2059   | Layout 3 | `e1c1700e650f`  |
| 2052   | Layout 3 | `e1c1700e650f`  |
| 2044   | Layout 3 | `e1c1700e650f`  |
| 2039   | Layout 3 | `e1c1700e650f`  |
| 2032   | Layout 3 | `e1c1700e650f`  |
| 2025   | Layout 3 | `e1c1700e650f`  |
| 2011   | Layout 3 | `e1c1700e650f`  |
| 2005   | Layout 3 | `e1c1700e650f`  |
| 2000   | Layout 3 | `e1c1700e650f`  |
| 1996   | Layout 3 | `e1c1700e650f`  |
| 1991   | Layout 3 | `e1c1700e650f`  |
| 1985   | Layout 3 | `e1c1700e650f`  |
| 1980   | Layout 3 | `e1c1700e650f`  |
| 1969   | Layout 3 | `e1c1700e650f`  |
| 1964   | Layout 3 | `e1c1700e650f`  |
| 1958   | Layout 3 | `e1c1700e650f`  |
| 1950   | Layout 3 | `e1c1700e650f`  |
| 1945   | Layout 3 | `e1c1700e650f`  |
| 1937   | Layout 3 | `e1c1700e650f`  |
| 1933   | Layout 3 | `e1c1700e650f`  |
| 1927   | Layout 3 | `e1c1700e650f`  |
| 1921   | Layout 3 | `e1c1700e650f`  |
| 1914   | Layout 3 | `e1c1700e650f`  |
| 1908   | Layout 3 | `e1c1700e650f`  |
| 1897   | Layout 3 | `e1c1700e650f`  |
| 1892   | Layout 3 | `e1c1700e650f`  |
| 1886   | Layout 3 | `e1c1700e650f`  |
| 1881   | Layout 3 | `e1c1700e650f`  |
| 1871   | Layout 2 | `e1c1700e650f`  |
| 1866   | Layout 2 | `e1c1700e650f`  |
| 1862   | Layout 2 | `e1c1700e650f`  |
| 1854   | Layout 2 | `e1c1700e650f`  |
| 1846   | Layout 1 | `e1c1700e650f`  |
| 1838   | No file  | `e1c1700e650f`  |
| 1832   | No file  | `e1c1700e650f`  |
| 1826   | No file  | `e1c1700e650f`  |
| 1822   | No file  | `e1c1700e650f`  |
| 1818   | No file  | `e1c1700e650f`  |
| 1804   | No file  | `e1c1700e650f`  |
| 1794   | No file  | `e1c1700e650f`  |
| 1790   | No file  | `e1c1700e650f`  |
| 1784   | No file  | `e1c1700e650f`  |
| 1774   | No file  | `e1c1700e650f`  |
| 1771   | No file  | `e1c1700e650f`  |
| 1762   | No file  | `e1c1700e650f`  |
| 1759   | No file  | `e1c1700e650f`  |
| 1754   | No file  | `e1c1700e650f`  |
| 1749   | No file  | `e1c1700e650f`  |
| 1743   | No file  | `e1c1700e650f`  |
| 1737   | No file  | `e1c1700e650f`  |
| 1731   | No file  | `e1c1700e650f`  |
| 1725   | No file  | `e1c1700e650f`  |
| 1717   | No file  | `e1c1700e650f`  |
| 1710   | No file  | `e1c1700e650f`  |
| 1704   | No file  | `e1c1700e650f`  |
| 1698   | No file  | `e1c1700e650f`  |
| 1690   | No file  | `e1c1700e650f`  |
| 1685   | No file  | `e1c1700e650f`  |
| 1680   | No file  | `e1c1700e650f`  |
| 1674   | No file  | `e1c1700e650f`  |
| 1668   | No file  | `e1c1700e650f`  |
| 1659   | No file  | `e1c1700e650f`  |
| 1649   | No file  | `e1c1700e650f`  |
| 1642   | No file  | `e1c1700e650f`  |
| 1636   | No file  | `e1c1700e650f`  |
| 1628   | No file  | `e1c1700e650f`  |
| 1622   | No file  | `e1c1700e650f`  |
| 1614   | No file  | `e1c1700e650f`  |
| 1608   | No file  | `e1c1700e650f`  |
| 1602   | No file  | `e1c1700e650f`  |
| 1598   | No file  | `e1c1700e650f`  |
| 1594   | No file  | `e1c1700e650f`  |
| 1590   | No file  | `e1c1700e650f`  |
| 1587   | No file  | `e1c1700e650f`  |
| 1584   | No file  | `e1c1700e650f`  |
| 1579   | No file  | `e1c1700e650f`  |
| 1572   | No file  | `e1c1700e650f`  |
| 1565   | No file  | `e1c1700e650f`  |
| 1559   | No file  | `e1c1700e650f`  |
| 1554   | No file  | `e1c1700e650f`  |
| 1547   | No file  | `e1c1700e650f`  |
| 1537   | No file  | `e1c1700e650f`  |
| 1529   | No file  | `e1c1700e650f`  |
| 1524   | No file  | `e1c1700e650f`  |
| 1519   | No file  | `e1c1700e650f`  |
| 1509   | No file  | `e1c1700e650f`  |
| 1506   | No file  | `e1c1700e650f`  |
| 1504   | No file  | `e1c1700e650f`  |
| 1500   | No file  | `e1c1700e650f`  |
| 1493   | No file  | `e1c1700e650f`  |
| 1489   | No file  | `e1c1700e650f`  |
| 1485   | No file  | `e1c1700e650f`  |
| 1481   | No file  | `e1c1700e650f`  |
| 1474   | No file  | `e1c1700e650f`  |
| 1466   | No file  | `e1c1700e650f`  |
| 1462   | No file  | `e1c1700e650f`  |
| 1459   | No file  | `e1c1700e650f`  |
| 1453   | No file  | `e1c1700e650f`  |
| 1450   | No file  | `e1c1700e650f`  |
| 1445   | No file  | `e1c1700e650f`  |
| 1439   | No file  | `e1c1700e650f`  |
| 1433   | No file  | `e1c1700e650f`  |
| 1430   | No file  | `e1c1700e650f`  |
| 1426   | No file  | `e1c1700e650f`  |
| 1421   | No file  | `e1c1700e650f`  |
| 1417   | No file  | `e1c1700e650f`  |
| 1416   | No file  | `e1c1700e650f`  |
| 1409   | No file  | `e1c1700e650f`  |
| 1405   | No file  | `e1c1700e650f`  |
| 1401   | No file  | `e1c1700e650f`  |
| 1396   | No file  | `e1c1700e650f`  |
| 1391   | No file  | `e1c1700e650f`  |
| 1390   | No file  | `e1c1700e650f`  |
| 1386   | No file  | `e1c1700e650f`  |
| 1381   | No file  | `e1c1700e650f`  |
| 1379   | No file  | `e1c1700e650f`  |
| 1372   | No file  | `e1c1700e650f`  |
| 1366   | No file  | `e1c1700e650f`  |
| 1364   | No file  | `e1c1700e650f`  |
| 1363   | No file  | `e1c1700e650f`  |
| 1360   | No file  | `e1c1700e650f`  |
| 1358   | No file  | `e1c1700e650f`  |
| 1355   | No file  | `e1c1700e650f`  |
| 1351   | No file  | `e1c1700e650f`  |
| 1348   | No file  | `e1c1700e650f`  |
| 1346   | No file  | `e1c1700e650f`  |
| 1341   | No file  | `e1c1700e650f`  |
| 1340   | No file  | `e1c1700e650f`  |
| 1338   | No file  | `e1c1700e650f`  |
| 1335   | No file  | `e1c1700e650f`  |
| 1333   | No file  | `e1c1700e650f`  |
| 1329   | No file  | `e1c1700e650f`  |
| 1327   | No file  | `e1c1700e650f`  |
| 1324   | No file  | `e1c1700e650f`  |
| 1321   | No file  | `e1c1700e650f`  |
| 1319   | No file  | `e1c1700e650f`  |
| 1318   | No file  | `e1c1700e650f`  |
| 1316   | No file  | `e1c1700e650f`  |
| 1313   | No file  | `e1c1700e650f`  |
| 1311   | No file  | `e1c1700e650f`  |
| 1309   | No file  | `e1c1700e650f`  |
| 1304   | No file  | `e1c1700e650f`  |
| 1292   | No file  | `e1c1700e650f`  |
| 1286   | No file  | `e1c1700e650f`  |
| 1280   | No file  | `e1c1700e650f`  |
| 1276   | No file  | `e1c1700e650f`  |
| 1267   | No file  | `e1c1700e650f`  |
| 1261   | No file  | `e1c1700e650f`  |
| 1256   | No file  | `e1c1700e650f`  |
| 1250   | No file  | `e1c1700e650f`  |
| 1246   | No file  | `e1c1700e650f`  |
| 1239   | No file  | `e1c1700e650f`  |
| 1230   | No file  | `e1c1700e650f`  |
| 1226   | No file  | `e1c1700e650f`  |
| 1220   | No file  | `e1c1700e650f`  |
| 1217   | No file  | `e1c1700e650f`  |
| 1211   | No file  | `e1c1700e650f`  |
| 1210   | No file  | `e1c1700e650f`  |
| 1208   | No file  | `e1c1700e650f`  |
| 1203   | No file  | `e1c1700e650f`  |
| 1197   | No file  | `e1c1700e650f`  |
| 1194   | No file  | `e1c1700e650f`  |
| 1192   | No file  | `e1c1700e650f`  |
| 1187   | No file  | `e1c1700e650f`  |
| 1183   | No file  | `e1c1700e650f`  |
| 1177   | No file  | `e1c1700e650f`  |
| 1173   | No file  | `e1c1700e650f`  |
| 1167   | No file  | `e1c1700e650f`  |
| 1164   | No file  | `e1c1700e650f`  |
| 1156   | No file  | `e1c1700e650f`  |
| 1149   | No file  | `e1c1700e650f`  |
| 1144   | No file  | `e1c1700e650f`  |
| 1137   | No file  | `e1c1700e650f`  |
| 1132   | No file  | `e1c1700e650f`  |
| 1127   | No file  | `e1c1700e650f`  |
| 1122   | No file  | `e1c1700e650f`  |
| 1118   | No file  | `e1c1700e650f`  |
| 1114   | No file  | `e1c1700e650f`  |
| 1109   | No file  | `e1c1700e650f`  |
| 1102   | No file  | `e1c1700e650f`  |
| 1096   | No file  | `e1c1700e650f`  |
| 1088   | No file  | `e1c1700e650f`  |
| 1081   | No file  | `e1c1700e650f`  |
| 1076   | No file  | `e1c1700e650f`  |
| 1069   | No file  | `e1c1700e650f`  |
| 1064   | No file  | `e1c1700e650f`  |
| 1058   | No file  | `e1c1700e650f`  |
| 1051   | No file  | `e1c1700e650f`  |
| 1044   | No file  | `e1c1700e650f`  |
| 1036   | No file  | `e1c1700e650f`  |
| 1026   | No file  | `e1c1700e650f`  |
| 1016   | No file  | `e1c1700e650f`  |
| 1009   | No file  | `e1c1700e650f`  |
| 1005   | No file  | `e1c1700e650f`  |
| 1000   | No file  | `e1c1700e650f`  |
| 998    | No file  | `e1c1700e650f`  |
| 990    | No file  | `e1c1700e650f`  |
| 979    | No file  | `e1c1700e650f`  |
| 972    | No file  | `e1c1700e650f`  |
| 963    | No file  | `e1c1700e650f`  |
| 955    | No file  | `e1c1700e650f`  |
| 946    | No file  | `e1c1700e650f`  |
| 938    | No file  | `e1c1700e650f`  |
| 927    | No file  | `e1c1700e650f`  |
| 911    | No file  | `e1c1700e650f`  |
| 904    | No file  | `e1c1700e650f`  |
| 899    | No file  | `e1c1700e650f`  |
| 894    | No file  | `e1c1700e650f`  |
| 885    | No file  | `e1c1700e650f`  |
| 879    | No file  | `e1c1700e650f`  |
| 872    | No file  | `e1c1700e650f`  |
| 864    | No file  | `e1c1700e650f`  |
| 855    | No file  | `e1c1700e650f`  |
| 853    | No file  | `e1c1700e650f`  |
| 845    | No file  | `e1c1700e650f`  |
| 837    | No file  | `e1c1700e650f`  |
| 829    | No file  | `e1c1700e650f`  |
| 822    | No file  | `e1c1700e650f`  |
| 814    | No file  | `e1c1700e650f`  |
| 805    | No file  | `e1c1700e650f`  |
| 794    | No file  | `e1c1700e650f`  |
| 787    | No file  | `e1c1700e650f`  |
| 780    | No file  | `e1c1700e650f`  |
| 771    | No file  | `e1c1700e650f`  |
| 760    | No file  | `e1c1700e650f`  |
| 748    | No file  | `e1c1700e650f`  |
| 741    | No file  | `e1c1700e650f`  |
| 736    | No file  | `e1c1700e650f`  |
| 731    | No file  | `e1c1700e650f`  |
| 723    | No file  | `e1c1700e650f`  |
| 711    | No file  | `e1c1700e650f`  |
| 707    | No file  | `e1c1700e650f`  |
| 697    | No file  | `e1c1700e650f`  |
| 689    | No file  | `e1c1700e650f`  |
| 683    | No file  | `e1c1700e650f`  |
| 678    | No file  | `e1c1700e650f`  |
| 670    | No file  | `e1c1700e650f`  |
| 661    | No file  | `e1c1700e650f`  |
| 656    | No file  | `e1c1700e650f`  |
| 652    | No file  | `e1c1700e650f`  |
| 643    | No file  | `e1c1700e650f`  |
| 637    | No file  | `e1c1700e650f`  |
| 630    | No file  | `e1c1700e650f`  |
| 627    | No file  | `e1c1700e650f`  |
| 621    | No file  | `e1c1700e650f`  |
| 617    | No file  | `e1c1700e650f`  |
| 615    | No file  | `e1c1700e650f`  |
| 606    | No file  | `e1c1700e650f`  |
| 599    | No file  | `e1c1700e650f`  |
| 592    | No file  | `e1c1700e650f`  |
| 586    | No file  | `e1c1700e650f`  |
| 577    | No file  | `e1c1700e650f`  |
| 569    | No file  | `e1c1700e650f`  |
| 561    | No file  | `e1c1700e650f`  |
| 554    | No file  | `e1c1700e650f`  |
| 542    | No file  | `e1c1700e650f`  |
| 532    | No file  | `e1c1700e650f`  |
| 531    | No file  | `e1c1700e650f`  |
| 526    | No file  | `e1c1700e650f`  |
| 521    | No file  | `e1c1700e650f`  |
| 517    | No file  | `e1c1700e650f`  |
| 510    | No file  | `e1c1700e650f`  |
| 508    | No file  | `e1c1700e650f`  |
| 504    | No file  | `e1c1700e650f`  |
| 497    | No file  | `e1c1700e650f`  |
| 491    | No file  | `e1c1700e650f`  |
| 485    | No file  | `e1c1700e650f`  |
| 478    | No file  | `e1c1700e650f`  |
| 472    | No file  | `e1c1700e650f`  |
| 466    | No file  | `e1c1700e650f`  |
| 457    | No file  | `e1c1700e650f`  |
| 452    | No file  | `e1c1700e650f`  |
| 449    | No file  | `e1c1700e650f`  |
| 435    | No file  | `e1c1700e650f`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role |
| --------------------- | -------- | ---- |
| `languagedata_en.loc` | Optional | Item names of `enter_item_key` (LOC type 0) |

All multi-byte values are little-endian.

## Layout 7

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 68 bytes + name text)

| Offset              | Type  | Field                       | Notes |
| ------------------- | ----- | --------------------------- | ----- |
| `+0x00`             | u16   | key                         | Row key, `0` to `53` (client 3482), not sorted |
| `+0x02`             | i32   | max_x                       | Sector box, upper corner, in world units; a multiple of 12,800 (one sector) |
| `+0x06`             | i32   | max_z                       | |
| `+0x0A`             | i32   | min_x                       | Lower corner |
| `+0x0E`             | i32   | min_z                       | |
| `+0x12`             | u16   | unknown_12                  | Equals `key` on every row of every client |
| `+0x14`             | f32   | x                           | Centre point (centimetres), inside the box on every row |
| `+0x18`             | f32   | y                           | |
| `+0x1C`             | f32   | z                           | |
| `+0x20`             | f32   | radius                      | Centimetres around the centre point (`5000` to `30000`) |
| `+0x24`             | str16 | area_name_kr                | Korean area name (`트쉬라 폐허`, `[엘비아] 오크 캠프`) |
| `area_name_kr+0x00` | f32   | offense_point               | Recommended AP, a whole number (`140` to `420`) |
| `area_name_kr+0x04` | u16   | unknown_area_name_kr_04     | `1` on every row |
| `area_name_kr+0x06` | u32   | enter_item_key              | Item a deep entry consumes, `0` for none (`761679` Zephyros Castle Scroll) |
| `area_name_kr+0x0A` | u32   | unknown_area_name_kr_0a     | `1` where `enter_item_key` is set, else `0` |
| `area_name_kr+0x0E` | u32   | unknown_area_name_kr_0e     | `0` on every row |
| `area_name_kr+0x12` | u8    | enter_type                  | `1` on the ten Edania zones, else `0`; see [Field Names](#field-names) |
| `area_name_kr+0x13` | u32   | unknown_item_key            | A different item key on every row; see [unknown_item_key](#unknown_item_key) |
| `area_name_kr+0x17` | u8    | unknown_area_name_kr_17     | `0` to `4`; `4` on the ten Edania zones |

## Layout 6

Clients 3144 to 3412 store the recommended AP as Korean text (`추천 공격력 340`,
"recommended AP 340") right after the name; the fields after it are the
same.

### Row (variable: 72 bytes + texts)

| Offset                 | Type  | Field                   | Notes |
| ---------------------- | ----- | ----------------------- | ----- |
| `+0x00`                | u16   | key                     | |
| `+0x02`                | i32   | max_x                   | |
| `+0x06`                | i32   | max_z                   | |
| `+0x0A`                | i32   | min_x                   | |
| `+0x0E`                | i32   | min_z                   | |
| `+0x12`                | u16   | unknown_12              | |
| `+0x14`                | f32   | x                       | |
| `+0x18`                | f32   | y                       | |
| `+0x1C`                | f32   | z                       | |
| `+0x20`                | f32   | radius                  | |
| `+0x24`                | str16 | area_name_kr            | |
| `area_name_kr+0x00`    | str16 | offense_text_kr         | `추천 공격력` and the AP |
| `offense_text_kr+0x00` | u16   | unknown_area_name_kr_04 | |
| `offense_text_kr+0x02` | u32   | enter_item_key          | |
| `offense_text_kr+0x06` | u32   | unknown_area_name_kr_0a | |
| `offense_text_kr+0x0A` | u32   | unknown_area_name_kr_0e | |
| `offense_text_kr+0x0E` | u8    | enter_type              | |
| `offense_text_kr+0x0F` | u32   | unknown_item_key        | |
| `offense_text_kr+0x13` | u8    | unknown_area_name_kr_17 | |

## Layout 5

Clients 3002 to 3103 end the row after `enter_type`.

### Row (variable: 67 bytes + texts)

| Offset                 | Type  | Field                   | Notes |
| ---------------------- | ----- | ----------------------- | ----- |
| `+0x00`                | u16   | key                     | |
| `+0x02`                | i32   | max_x                   | |
| `+0x06`                | i32   | max_z                   | |
| `+0x0A`                | i32   | min_x                   | |
| `+0x0E`                | i32   | min_z                   | |
| `+0x12`                | u16   | unknown_12              | |
| `+0x14`                | f32   | x                       | |
| `+0x18`                | f32   | y                       | |
| `+0x1C`                | f32   | z                       | |
| `+0x20`                | f32   | radius                  | |
| `+0x24`                | str16 | area_name_kr            | |
| `area_name_kr+0x00`    | str16 | offense_text_kr         | |
| `offense_text_kr+0x00` | u16   | unknown_area_name_kr_04 | |
| `offense_text_kr+0x02` | u32   | enter_item_key          | |
| `offense_text_kr+0x06` | u32   | unknown_area_name_kr_0a | |
| `offense_text_kr+0x0A` | u32   | unknown_area_name_kr_0e | |
| `offense_text_kr+0x0E` | u8    | enter_type              | |

## Layout 4

Clients 2134 to 2959 end the row after `unknown_area_name_kr_04`.

### Row (variable: 54 bytes + texts)

| Offset                 | Type  | Field                   | Notes |
| ---------------------- | ----- | ----------------------- | ----- |
| `+0x00`                | u16   | key                     | |
| `+0x02`                | i32   | max_x                   | |
| `+0x06`                | i32   | max_z                   | |
| `+0x0A`                | i32   | min_x                   | |
| `+0x0E`                | i32   | min_z                   | |
| `+0x12`                | u16   | unknown_12              | |
| `+0x14`                | f32   | x                       | |
| `+0x18`                | f32   | y                       | |
| `+0x1C`                | f32   | z                       | |
| `+0x20`                | f32   | radius                  | |
| `+0x24`                | str16 | area_name_kr            | |
| `area_name_kr+0x00`    | str16 | offense_text_kr         | |
| `offense_text_kr+0x00` | u16   | unknown_area_name_kr_04 | |

## Layout 3

Clients 1886 to 2107 end the row after the AP text.

### Row (variable: 52 bytes + texts)

| Offset              | Type  | Field           | Notes |
| ------------------- | ----- | --------------- | ----- |
| `+0x00`             | u16   | key             | |
| `+0x02`             | i32   | max_x           | |
| `+0x06`             | i32   | max_z           | |
| `+0x0A`             | i32   | min_x           | |
| `+0x0E`             | i32   | min_z           | |
| `+0x12`             | u16   | unknown_12      | |
| `+0x14`             | f32   | x               | |
| `+0x18`             | f32   | y               | |
| `+0x1C`             | f32   | z               | |
| `+0x20`             | f32   | radius          | |
| `+0x24`             | str16 | area_name_kr    | |
| `area_name_kr+0x00` | str16 | offense_text_kr | |

## Layout 2

Client 1866 has one row and no texts: the row ends after `radius`.

### Row (36 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u16  | key        | `0` |
| `+0x02` | i32  | max_x      | |
| `+0x06` | i32  | max_z      | |
| `+0x0A` | i32  | min_x      | |
| `+0x0E` | i32  | min_z      | |
| `+0x12` | u16  | unknown_12 | |
| `+0x14` | f32  | x          | |
| `+0x18` | f32  | y          | |
| `+0x1C` | f32  | z          | |
| `+0x20` | f32  | radius     | |

## Layout 1

Client 1846 has one row, which ends after `unknown_12`.

### Row (20 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u16  | key        | `0` |
| `+0x02` | i32  | max_x      | |
| `+0x06` | i32  | max_z      | |
| `+0x0A` | i32  | min_x      | |
| `+0x0E` | i32  | min_z      | |
| `+0x12` | u16  | unknown_12 | `0` |

## Field Names

The names follow the getters of the wrapper the Personal Field window reads
(`panel_window_personalfield_main_all_1.luac`,
`panel_widget_personalfield_all_1.luac`, client 3482): `getAreaName()`,
`getCenterPos()`, `getRadius()` (the window offers the entry button below 80% of
it), `getOffensePoint()` (shown after the "AP" label of
`LUA_DROPINFO_MYVIEWSTATSINFO_ATT`), `getEnterItemKey()` and `getEnterType()`.
The scrolls of `enter_item_key` say they are consumed on entry to that zone
(`761679` Zephyros Castle Scroll, `980137` Event Horizon Scroll).
`getEnterType()` is compared with `__ePersonalMirrorFieldEnterType_Edania` to
pick the Edania or the Atoraxion button texture; `enter_type` is `1` on the ten
zones whose scroll pays a tax to an Edana (the five castles `39` to `43` and the
five zones `49` to `53`, Aphrodon Temple to Event Horizon) and `0` on Orzekea,
whose entry item is Maha's Fragment `757182` of Atoraxion. The getters
`getIndex()` and `getFieldNo()` match `key` or `unknown_12`; the two are equal
on every row, so which is which is not shown. The box fields follow the corner
order of the centre point: `max_x` is above and `min_x` below `x` on all 54
rows. The file is not in client 1784 and has no sheet in the version 1784 server
datasheets.

## Notes

- Row counts: 24 on client 2107, 38 on clients 2519 and 2765, 42 on
  client 3002, 48 on client 3251 and 54 on client 3482.

## Open Questions

### unknown_item_key

Every row holds an item key that LOC type 0 names: Decayed Cloth `65330`
in `어둠 추종자 침소`, Hardened Lava Chunk `767248` in Zephyros Castle,
Black Crystal Fragment `980128` in Event Horizon. They look like a
typical drop of the zone, which the looting report window
(`panel_window_lootingitemreport_main_all_1.luac`) could show, but the Lua
reads no such getter.

### unknown_area_name_kr_17

`0` to `4`, with `4` on every Edania zone. It is not the recommended AP
band (Tshira Ruins at 140 has `2`, Hystria Ruins at 230 also `2`).
What it selects is open.
