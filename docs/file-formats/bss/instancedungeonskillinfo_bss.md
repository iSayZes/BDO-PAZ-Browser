# `instancedungeonskillinfo.bss` Format

## Purpose

The quick slot skills of the Shadow Arena heroes: per class type ten slots, each
with a list of skill keys. A table after them gives some of those skills the
icons that say what the skill does. Client 1784 fills class types 51 to 70 with
255 skills. Clients from 2243 on ship every list empty and no entries.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes  | Records                                                        | Row bytes             |
| ------ | -------------- | ------------------------------ | ------ | -------------------------------------------------------------- | --------------------- |
| 5      | 3381 and later | `instancedungeonskillinfo.bss` | 15,540 | 2 Slot Table, 194 Class Row, 1,940 Skill List                  | 8                     |
| 4      | 2250 to 3373   | `instancedungeonskillinfo.bss` | 13,940 | 1,740 Skill List, 174 Class Row, 2 Slot Table                  | 8                     |
| 3      | 1598 to 2243   | `instancedungeonskillinfo.bss` | 13,140 | 1,640 Skill List, 164 Class Row, 2 Slot Table                  | 8                     |
| 2      | 1250 to 1594   | `instancedungeonskillinfo.bss` | 9,155  | 820 Skill List, 82 Class Row, 166 Skill Entry                  | 8 to 20, 9 on average |
| 1      | 1173 to 1246   | `instancedungeonskillinfo.bss` | 12,891 | 820 Skill List, 82 Class Row, 166 Skill Entry, 157 Description | 8 to 20, 9 on average |

| Layout | File                           | Known             | Unknown    |
| ------ | ------------------------------ | ----------------- | ---------- |
| 5      | `instancedungeonskillinfo.bss` | 15,540 B (100.0%) | 0 B (0.0%) |
| 4      | `instancedungeonskillinfo.bss` | 13,940 B (100.0%) | 0 B (0.0%) |
| 3      | `instancedungeonskillinfo.bss` | 13,140 B (100.0%) | 0 B (0.0%) |
| 2      | `instancedungeonskillinfo.bss` | 9,155 B (100.0%)  | 0 B (0.0%) |
| 1      | `instancedungeonskillinfo.bss` | 12,891 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 5             | `dbcf3a57ec17`  |
| 3561   | Layout 5             | `dbcf3a57ec17`  |
| 3537   | Layout 5             | `dbcf3a57ec17`  |
| 3483   | Layout 5             | `dbcf3a57ec17`  |
| 3482   | Layout 5             | `dbcf3a57ec17`  |
| 3474   | Layout 5             | `dbcf3a57ec17`  |
| 3473   | Layout 5             | `dbcf3a57ec17`  |
| 3464   | Layout 5             | `dbcf3a57ec17`  |
| 3458   | Layout 5             | `dbcf3a57ec17`  |
| 3454   | Layout 5             | `dbcf3a57ec17`  |
| 3444   | Layout 5             | `dbcf3a57ec17`  |
| 3435   | Layout 5             | `dbcf3a57ec17`  |
| 3426   | Layout 5             | `dbcf3a57ec17`  |
| 3418   | Layout 5             | `dbcf3a57ec17`  |
| 3412   | Layout 5             | `dbcf3a57ec17`  |
| 3402   | Layout 5             | `dbcf3a57ec17`  |
| 3396   | Layout 5             | `dbcf3a57ec17`  |
| 3387   | Layout 5             | `dbcf3a57ec17`  |
| 3381   | Layout 5             | `dbcf3a57ec17`  |
| 3373   | Layout 4             | `dbcf3a57ec17`  |
| 3364   | Layout 4             | `dbcf3a57ec17`  |
| 3356   | Layout 4             | `dbcf3a57ec17`  |
| 3349   | Layout 4             | `dbcf3a57ec17`  |
| 3342   | Layout 4             | `dbcf3a57ec17`  |
| 3335   | Layout 4             | `dbcf3a57ec17`  |
| 3326   | Layout 4             | `dbcf3a57ec17`  |
| 3321   | Layout 4             | `dbcf3a57ec17`  |
| 3314   | Layout 4             | `dbcf3a57ec17`  |
| 3303   | Layout 4             | `dbcf3a57ec17`  |
| 3302   | Layout 4             | `dbcf3a57ec17`  |
| 3293   | Layout 4             | `dbcf3a57ec17`  |
| 3283   | Layout 4             | `dbcf3a57ec17`  |
| 3275   | Layout 4             | `dbcf3a57ec17`  |
| 3267   | Layout 4             | `dbcf3a57ec17`  |
| 3258   | Layout 4             | `dbcf3a57ec17`  |
| 3251   | Layout 4             | `dbcf3a57ec17`  |
| 3242   | Layout 4             | `dbcf3a57ec17`  |
| 3235   | Layout 4             | `dbcf3a57ec17`  |
| 3229   | Layout 4             | `dbcf3a57ec17`  |
| 3212   | Layout 4             | `dbcf3a57ec17`  |
| 3203   | Layout 4             | `dbcf3a57ec17`  |
| 3193   | Layout 4             | `dbcf3a57ec17`  |
| 3186   | Layout 4             | `dbcf3a57ec17`  |
| 3177   | Layout 4             | `dbcf3a57ec17`  |
| 3169   | Layout 4             | `dbcf3a57ec17`  |
| 3158   | Layout 4             | `dbcf3a57ec17`  |
| 3151   | Layout 4             | `dbcf3a57ec17`  |
| 3144   | Layout 4             | `dbcf3a57ec17`  |
| 3133   | Layout 4             | `dbcf3a57ec17`  |
| 3125   | Layout 4             | `dbcf3a57ec17`  |
| 3118   | Layout 4             | `dbcf3a57ec17`  |
| 3111   | Layout 4             | `dbcf3a57ec17`  |
| 3103   | Layout 4             | `dbcf3a57ec17`  |
| 3095   | Layout 4             | `dbcf3a57ec17`  |
| 3086   | Layout 4             | `dbcf3a57ec17`  |
| 3072   | Layout 4             | `dbcf3a57ec17`  |
| 3062   | Layout 4             | `dbcf3a57ec17`  |
| 3052   | Layout 4             | `dbcf3a57ec17`  |
| 3045   | Layout 4             | `dbcf3a57ec17`  |
| 3037   | Layout 4             | `dbcf3a57ec17`  |
| 3030   | Layout 4             | `dbcf3a57ec17`  |
| 3021   | Layout 4             | `dbcf3a57ec17`  |
| 3012   | Layout 4             | `dbcf3a57ec17`  |
| 3002   | Layout 4             | `dbcf3a57ec17`  |
| 2995   | Layout 4             | `dbcf3a57ec17`  |
| 2987   | Layout 4             | `dbcf3a57ec17`  |
| 2978   | Layout 4             | `dbcf3a57ec17`  |
| 2970   | Layout 4             | `dbcf3a57ec17`  |
| 2959   | Layout 4             | `dbcf3a57ec17`  |
| 2951   | Layout 4             | `dbcf3a57ec17`  |
| 2942   | Layout 4             | `dbcf3a57ec17`  |
| 2935   | Layout 4             | `dbcf3a57ec17`  |
| 2932   | Layout 4             | `dbcf3a57ec17`  |
| 2923   | Layout 4             | `dbcf3a57ec17`  |
| 2919   | Layout 4             | `dbcf3a57ec17`  |
| 2907   | Layout 4             | `dbcf3a57ec17`  |
| 2900   | Layout 4             | `dbcf3a57ec17`  |
| 2891   | Layout 4             | `dbcf3a57ec17`  |
| 2882   | Layout 4             | `dbcf3a57ec17`  |
| 2872   | Layout 4             | `dbcf3a57ec17`  |
| 2863   | Layout 4             | `dbcf3a57ec17`  |
| 2855   | Layout 4             | `dbcf3a57ec17`  |
| 2849   | Layout 4             | `dbcf3a57ec17`  |
| 2844   | Layout 4             | `dbcf3a57ec17`  |
| 2834   | Layout 4             | `dbcf3a57ec17`  |
| 2825   | Layout 4             | `dbcf3a57ec17`  |
| 2819   | Layout 4             | `dbcf3a57ec17`  |
| 2811   | Layout 4             | `dbcf3a57ec17`  |
| 2803   | Layout 4             | `dbcf3a57ec17`  |
| 2794   | Layout 4             | `dbcf3a57ec17`  |
| 2783   | Layout 4             | `dbcf3a57ec17`  |
| 2774   | Layout 4             | `dbcf3a57ec17`  |
| 2765   | Layout 4             | `dbcf3a57ec17`  |
| 2756   | Layout 4             | `dbcf3a57ec17`  |
| 2750   | Layout 4             | `dbcf3a57ec17`  |
| 2743   | Layout 4             | `dbcf3a57ec17`  |
| 2736   | Layout 4             | `dbcf3a57ec17`  |
| 2726   | Layout 4             | `dbcf3a57ec17`  |
| 2717   | Layout 4             | `dbcf3a57ec17`  |
| 2709   | Layout 4             | `dbcf3a57ec17`  |
| 2703   | Layout 4             | `dbcf3a57ec17`  |
| 2695   | Layout 4             | `dbcf3a57ec17`  |
| 2684   | Layout 4             | `dbcf3a57ec17`  |
| 2672   | Layout 4             | `dbcf3a57ec17`  |
| 2665   | Layout 4             | `dbcf3a57ec17`  |
| 2657   | Layout 4             | `dbcf3a57ec17`  |
| 2649   | Layout 4             | `dbcf3a57ec17`  |
| 2644   | Layout 4             | `dbcf3a57ec17`  |
| 2637   | Layout 4             | `dbcf3a57ec17`  |
| 2629   | Layout 4             | `dbcf3a57ec17`  |
| 2619   | Layout 4             | `dbcf3a57ec17`  |
| 2612   | Layout 4             | `dbcf3a57ec17`  |
| 2606   | Layout 4             | `dbcf3a57ec17`  |
| 2602   | Layout 4             | `dbcf3a57ec17`  |
| 2601   | Layout 4             | `dbcf3a57ec17`  |
| 2592   | Layout 4             | `dbcf3a57ec17`  |
| 2583   | Layout 4             | `dbcf3a57ec17`  |
| 2575   | Layout 4             | `dbcf3a57ec17`  |
| 2567   | Layout 4             | `dbcf3a57ec17`  |
| 2560   | Layout 4             | `dbcf3a57ec17`  |
| 2553   | Layout 4             | `dbcf3a57ec17`  |
| 2545   | Layout 4             | `dbcf3a57ec17`  |
| 2538   | Layout 4             | `dbcf3a57ec17`  |
| 2529   | Layout 4             | `dbcf3a57ec17`  |
| 2519   | Layout 4             | `dbcf3a57ec17`  |
| 2513   | Layout 4             | `dbcf3a57ec17`  |
| 2510   | Layout 4             | `dbcf3a57ec17`  |
| 2507   | Layout 4             | `dbcf3a57ec17`  |
| 2503   | Layout 4             | `dbcf3a57ec17`  |
| 2498   | Layout 4             | `dbcf3a57ec17`  |
| 2492   | Layout 4             | `dbcf3a57ec17`  |
| 2487   | Layout 4             | `dbcf3a57ec17`  |
| 2480   | Layout 4             | `dbcf3a57ec17`  |
| 2474   | Layout 4             | `dbcf3a57ec17`  |
| 2468   | Layout 4             | `dbcf3a57ec17`  |
| 2460   | Layout 4             | `dbcf3a57ec17`  |
| 2453   | Layout 4             | `dbcf3a57ec17`  |
| 2444   | Layout 4             | `dbcf3a57ec17`  |
| 2438   | Layout 4             | `dbcf3a57ec17`  |
| 2434   | Layout 4             | `dbcf3a57ec17`  |
| 2429   | Layout 4             | `dbcf3a57ec17`  |
| 2421   | Layout 4             | `dbcf3a57ec17`  |
| 2414   | Layout 4             | `dbcf3a57ec17`  |
| 2407   | Layout 4             | `dbcf3a57ec17`  |
| 2401   | Layout 4             | `dbcf3a57ec17`  |
| 2397   | Layout 4             | `dbcf3a57ec17`  |
| 2393   | Layout 4             | `dbcf3a57ec17`  |
| 2384   | Layout 4             | `dbcf3a57ec17`  |
| 2378   | Layout 4             | `dbcf3a57ec17`  |
| 2372   | Layout 4             | `dbcf3a57ec17`  |
| 2358   | Layout 4             | `dbcf3a57ec17`  |
| 2352   | Layout 4             | `dbcf3a57ec17`  |
| 2347   | Layout 4             | `dbcf3a57ec17`  |
| 2343   | Layout 4             | `dbcf3a57ec17`  |
| 2335   | Layout 4             | `dbcf3a57ec17`  |
| 2327   | Layout 4             | `dbcf3a57ec17`  |
| 2324   | Layout 4             | `dbcf3a57ec17`  |
| 2319   | Layout 4             | `dbcf3a57ec17`  |
| 2313   | Layout 4             | `dbcf3a57ec17`  |
| 2308   | Layout 4             | `dbcf3a57ec17`  |
| 2302   | Layout 4             | `dbcf3a57ec17`  |
| 2295   | Layout 4             | `dbcf3a57ec17`  |
| 2290   | Layout 4             | `dbcf3a57ec17`  |
| 2284   | Layout 4             | `dbcf3a57ec17`  |
| 2276   | Layout 4             | `dbcf3a57ec17`  |
| 2269   | Layout 4             | `dbcf3a57ec17`  |
| 2259   | Layout 4             | `dbcf3a57ec17`  |
| 2250   | Layout 4             | `dbcf3a57ec17`  |
| 2243   | Layout 3             | `dbcf3a57ec17`  |
| 2235   | Layout 3             | `dbcf3a57ec17`  |
| 2229   | Layout 3             | `dbcf3a57ec17`  |
| 2224   | Layout 3             | `dbcf3a57ec17`  |
| 2218   | Layout 3             | `dbcf3a57ec17`  |
| 2215   | Layout 3             | `dbcf3a57ec17`  |
| 2207   | Layout 3             | `dbcf3a57ec17`  |
| 2203   | Layout 3             | `dbcf3a57ec17`  |
| 2196   | Layout 3             | `dbcf3a57ec17`  |
| 2192   | Layout 3             | `dbcf3a57ec17`  |
| 2189   | Layout 3             | `dbcf3a57ec17`  |
| 2183   | Layout 3             | `dbcf3a57ec17`  |
| 2179   | Layout 3             | `dbcf3a57ec17`  |
| 2171   | Layout 3             | `dbcf3a57ec17`  |
| 2163   | Layout 3             | `dbcf3a57ec17`  |
| 2156   | Layout 3             | `dbcf3a57ec17`  |
| 2151   | Layout 3             | `dbcf3a57ec17`  |
| 2147   | Layout 3             | `dbcf3a57ec17`  |
| 2142   | Layout 3             | `dbcf3a57ec17`  |
| 2138   | Layout 3             | `dbcf3a57ec17`  |
| 2134   | Layout 3             | `dbcf3a57ec17`  |
| 2130   | Layout 3             | `dbcf3a57ec17`  |
| 2122   | Layout 3             | `dbcf3a57ec17`  |
| 2107   | Layout 3             | `dbcf3a57ec17`  |
| 2098   | Layout 3             | `dbcf3a57ec17`  |
| 2089   | Layout 3             | `dbcf3a57ec17`  |
| 2081   | Layout 3             | `dbcf3a57ec17`  |
| 2073   | Layout 3             | `dbcf3a57ec17`  |
| 2067   | Layout 3             | `dbcf3a57ec17`  |
| 2063   | Layout 3             | `dbcf3a57ec17`  |
| 2059   | Layout 3             | `dbcf3a57ec17`  |
| 2052   | Layout 3             | `dbcf3a57ec17`  |
| 2044   | Layout 3             | `dbcf3a57ec17`  |
| 2039   | Layout 3             | `dbcf3a57ec17`  |
| 2032   | Layout 3             | `dbcf3a57ec17`  |
| 2025   | Layout 3             | `dbcf3a57ec17`  |
| 2011   | Layout 3             | `dbcf3a57ec17`  |
| 2005   | Layout 3             | `dbcf3a57ec17`  |
| 2000   | Layout 3             | `dbcf3a57ec17`  |
| 1996   | Layout 3             | `dbcf3a57ec17`  |
| 1991   | Layout 3             | `dbcf3a57ec17`  |
| 1985   | Layout 3             | `dbcf3a57ec17`  |
| 1980   | Layout 3             | `dbcf3a57ec17`  |
| 1969   | Layout 3             | `dbcf3a57ec17`  |
| 1964   | Layout 3             | `dbcf3a57ec17`  |
| 1958   | Layout 3             | `dbcf3a57ec17`  |
| 1950   | Layout 3             | `dbcf3a57ec17`  |
| 1945   | Layout 3             | `dbcf3a57ec17`  |
| 1937   | Layout 3             | `dbcf3a57ec17`  |
| 1933   | Layout 3             | `dbcf3a57ec17`  |
| 1927   | Layout 3             | `dbcf3a57ec17`  |
| 1921   | Layout 3             | `dbcf3a57ec17`  |
| 1914   | Layout 3             | `dbcf3a57ec17`  |
| 1908   | Layout 3             | `dbcf3a57ec17`  |
| 1897   | Layout 3             | `dbcf3a57ec17`  |
| 1892   | Layout 3             | `dbcf3a57ec17`  |
| 1886   | Layout 3             | `dbcf3a57ec17`  |
| 1881   | Layout 3             | `dbcf3a57ec17`  |
| 1871   | Layout 3             | `dbcf3a57ec17`  |
| 1866   | Layout 3             | `dbcf3a57ec17`  |
| 1862   | Layout 3             | `dbcf3a57ec17`  |
| 1854   | Layout 3             | `dbcf3a57ec17`  |
| 1846   | Layout 3             | `dbcf3a57ec17`  |
| 1838   | Layout 3             | `dbcf3a57ec17`  |
| 1832   | Layout 3             | `dbcf3a57ec17`  |
| 1826   | Layout 3             | `dbcf3a57ec17`  |
| 1822   | Layout 3             | `dbcf3a57ec17`  |
| 1818   | Layout 3             | `dbcf3a57ec17`  |
| 1804   | Layout 3             | `dbcf3a57ec17`  |
| 1794   | Layout 3             | `dbcf3a57ec17`  |
| 1790   | Layout 3             | `dbcf3a57ec17`  |
| 1784   | Layout 3             | `dbcf3a57ec17`  |
| 1774   | Layout 3             | `dbcf3a57ec17`  |
| 1771   | Layout 3             | `dbcf3a57ec17`  |
| 1762   | Layout 3             | `dbcf3a57ec17`  |
| 1759   | Layout 3             | `dbcf3a57ec17`  |
| 1754   | Layout 3             | `dbcf3a57ec17`  |
| 1749   | Layout 3             | `dbcf3a57ec17`  |
| 1743   | Layout 3             | `dbcf3a57ec17`  |
| 1737   | Layout 3             | `dbcf3a57ec17`  |
| 1731   | Layout 3             | `dbcf3a57ec17`  |
| 1725   | Layout 3             | `dbcf3a57ec17`  |
| 1717   | Layout 3             | `dbcf3a57ec17`  |
| 1710   | Layout 3             | `dbcf3a57ec17`  |
| 1704   | Layout 3             | `dbcf3a57ec17`  |
| 1698   | Layout 3             | `dbcf3a57ec17`  |
| 1690   | Layout 3             | `dbcf3a57ec17`  |
| 1685   | Layout 3             | `dbcf3a57ec17`  |
| 1680   | Layout 3             | `dbcf3a57ec17`  |
| 1674   | Layout 3             | `dbcf3a57ec17`  |
| 1668   | Layout 3             | `dbcf3a57ec17`  |
| 1659   | Layout 3             | `dbcf3a57ec17`  |
| 1649   | Layout 3             | `dbcf3a57ec17`  |
| 1642   | Layout 3             | `dbcf3a57ec17`  |
| 1636   | Layout 3             | `dbcf3a57ec17`  |
| 1628   | Layout 3             | `dbcf3a57ec17`  |
| 1622   | Layout 3             | `dbcf3a57ec17`  |
| 1614   | Layout 3             | `dbcf3a57ec17`  |
| 1608   | Layout 3             | `dbcf3a57ec17`  |
| 1602   | Layout 3             | `dbcf3a57ec17`  |
| 1598   | Layout 3             | `dbcf3a57ec17`  |
| 1594   | Layout 2             | `dbcf3a57ec17`  |
| 1590   | Layout 2             | `dbcf3a57ec17`  |
| 1587   | Layout 2             | `dbcf3a57ec17`  |
| 1584   | Layout 2             | `dbcf3a57ec17`  |
| 1579   | Layout 2             | `dbcf3a57ec17`  |
| 1572   | Layout 2             | `dbcf3a57ec17`  |
| 1565   | Layout 2             | `dbcf3a57ec17`  |
| 1559   | Layout 2             | `dbcf3a57ec17`  |
| 1554   | Layout 2             | `dbcf3a57ec17`  |
| 1547   | Layout 2             | `dbcf3a57ec17`  |
| 1537   | Layout 2             | `dbcf3a57ec17`  |
| 1529   | Layout 2             | `dbcf3a57ec17`  |
| 1524   | Layout 2             | `dbcf3a57ec17`  |
| 1519   | Layout 2             | `dbcf3a57ec17`  |
| 1509   | Layout 2             | `dbcf3a57ec17`  |
| 1506   | Layout 2             | `dbcf3a57ec17`  |
| 1504   | Layout 2             | `dbcf3a57ec17`  |
| 1500   | Layout 2             | `dbcf3a57ec17`  |
| 1493   | Layout 2             | `dbcf3a57ec17`  |
| 1489   | Layout 2             | `dbcf3a57ec17`  |
| 1485   | Layout 2             | `dbcf3a57ec17`  |
| 1481   | Layout 2             | `dbcf3a57ec17`  |
| 1474   | Layout 2             | `dbcf3a57ec17`  |
| 1466   | Layout 2             | `dbcf3a57ec17`  |
| 1462   | Layout 2             | `dbcf3a57ec17`  |
| 1459   | Layout 2             | `dbcf3a57ec17`  |
| 1453   | Layout 2             | `dbcf3a57ec17`  |
| 1450   | Layout 2             | `dbcf3a57ec17`  |
| 1445   | Layout 2             | `dbcf3a57ec17`  |
| 1439   | Layout 2             | `dbcf3a57ec17`  |
| 1433   | Layout 2             | `dbcf3a57ec17`  |
| 1430   | Layout 2             | `dbcf3a57ec17`  |
| 1426   | Layout 2             | `dbcf3a57ec17`  |
| 1421   | Layout 2             | `dbcf3a57ec17`  |
| 1417   | Layout 2             | `dbcf3a57ec17`  |
| 1416   | Layout 2             | `dbcf3a57ec17`  |
| 1409   | Layout 2             | `dbcf3a57ec17`  |
| 1405   | Layout 2             | `dbcf3a57ec17`  |
| 1401   | Layout 2             | `dbcf3a57ec17`  |
| 1396   | Layout 2             | `dbcf3a57ec17`  |
| 1391   | Layout 2             | `dbcf3a57ec17`  |
| 1390   | Layout 2             | `dbcf3a57ec17`  |
| 1386   | Layout 2             | `dbcf3a57ec17`  |
| 1381   | Layout 2             | `dbcf3a57ec17`  |
| 1379   | Layout 2             | `dbcf3a57ec17`  |
| 1372   | Layout 2             | `dbcf3a57ec17`  |
| 1366   | Layout 2             | `dbcf3a57ec17`  |
| 1364   | Layout 2             | `dbcf3a57ec17`  |
| 1363   | Layout 2             | `dbcf3a57ec17`  |
| 1360   | Layout 2             | `dbcf3a57ec17`  |
| 1358   | Layout 2             | `dbcf3a57ec17`  |
| 1355   | Layout 2             | `dbcf3a57ec17`  |
| 1351   | Layout 2             | `dbcf3a57ec17`  |
| 1348   | Layout 2             | `dbcf3a57ec17`  |
| 1346   | Layout 2             | `dbcf3a57ec17`  |
| 1341   | Layout 2             | `dbcf3a57ec17`  |
| 1340   | Layout 2             | `dbcf3a57ec17`  |
| 1338   | Layout 2             | `dbcf3a57ec17`  |
| 1335   | Layout 2             | `dbcf3a57ec17`  |
| 1333   | Layout 2             | `dbcf3a57ec17`  |
| 1329   | Layout 2             | `dbcf3a57ec17`  |
| 1327   | Layout 2             | `dbcf3a57ec17`  |
| 1324   | Layout 2             | `dbcf3a57ec17`  |
| 1321   | Layout 2             | `dbcf3a57ec17`  |
| 1319   | Layout 2             | `dbcf3a57ec17`  |
| 1318   | Layout 2             | `dbcf3a57ec17`  |
| 1316   | Layout 2             | `dbcf3a57ec17`  |
| 1313   | Layout 2             | `dbcf3a57ec17`  |
| 1311   | Layout 2             | `dbcf3a57ec17`  |
| 1309   | Layout 2             | `dbcf3a57ec17`  |
| 1304   | Layout 2             | `dbcf3a57ec17`  |
| 1292   | Layout 2             | `dbcf3a57ec17`  |
| 1286   | Layout 2             | `dbcf3a57ec17`  |
| 1280   | Layout 2             | `dbcf3a57ec17`  |
| 1276   | Layout 2             | `dbcf3a57ec17`  |
| 1267   | Layout 2             | `dbcf3a57ec17`  |
| 1261   | Layout 2             | `dbcf3a57ec17`  |
| 1256   | Layout 2             | `dbcf3a57ec17`  |
| 1250   | Layout 2             | `dbcf3a57ec17`  |
| 1246   | Layout 1             | `dbcf3a57ec17`  |
| 1239   | Layout 1             | `dbcf3a57ec17`  |
| 1230   | Layout 1             | `dbcf3a57ec17`  |
| 1226   | Layout 1             | `dbcf3a57ec17`  |
| 1220   | Layout 1             | `dbcf3a57ec17`  |
| 1217   | Layout 1             | `dbcf3a57ec17`  |
| 1211   | Layout 1             | `dbcf3a57ec17`  |
| 1210   | Layout 1             | `dbcf3a57ec17`  |
| 1208   | Layout 1             | `dbcf3a57ec17`  |
| 1203   | Layout 1             | `dbcf3a57ec17`  |
| 1197   | Layout 1             | `dbcf3a57ec17`  |
| 1194   | Layout 1             | `dbcf3a57ec17`  |
| 1192   | Layout 1             | `dbcf3a57ec17`  |
| 1187   | Layout 1             | `dbcf3a57ec17`  |
| 1183   | Layout 1             | `dbcf3a57ec17`  |
| 1177   | Layout 1             | `dbcf3a57ec17`  |
| 1173   | Layout 1             | `dbcf3a57ec17`  |
| 1167   | No documented layout | `dbcf3a57ec17`  |
| 1164   | No documented layout | `dbcf3a57ec17`  |
| 1156   | No documented layout | `dbcf3a57ec17`  |
| 1149   | No documented layout | `dbcf3a57ec17`  |
| 1144   | No documented layout | `dbcf3a57ec17`  |
| 1137   | No documented layout | `dbcf3a57ec17`  |
| 1132   | No documented layout | `dbcf3a57ec17`  |
| 1127   | No documented layout | `dbcf3a57ec17`  |
| 1122   | No documented layout | `dbcf3a57ec17`  |
| 1118   | No documented layout | `dbcf3a57ec17`  |
| 1114   | No documented layout | `dbcf3a57ec17`  |
| 1109   | No documented layout | `dbcf3a57ec17`  |
| 1102   | No documented layout | `dbcf3a57ec17`  |
| 1096   | No documented layout | `dbcf3a57ec17`  |
| 1088   | No documented layout | `dbcf3a57ec17`  |
| 1081   | No documented layout | `dbcf3a57ec17`  |
| 1076   | No documented layout | `dbcf3a57ec17`  |
| 1069   | No documented layout | `dbcf3a57ec17`  |
| 1064   | No documented layout | `dbcf3a57ec17`  |
| 1058   | No documented layout | `dbcf3a57ec17`  |
| 1051   | No documented layout | `dbcf3a57ec17`  |
| 1044   | No documented layout | `dbcf3a57ec17`  |
| 1036   | No documented layout | `dbcf3a57ec17`  |
| 1026   | No file              | `dbcf3a57ec17`  |
| 1016   | No file              | `dbcf3a57ec17`  |
| 1009   | No file              | `dbcf3a57ec17`  |
| 1005   | No file              | `dbcf3a57ec17`  |
| 1000   | No file              | `dbcf3a57ec17`  |
| 998    | No file              | `dbcf3a57ec17`  |
| 990    | No file              | `dbcf3a57ec17`  |
| 979    | No file              | `dbcf3a57ec17`  |
| 972    | No file              | `dbcf3a57ec17`  |
| 963    | No file              | `dbcf3a57ec17`  |
| 955    | No file              | `dbcf3a57ec17`  |
| 946    | No file              | `dbcf3a57ec17`  |
| 938    | No file              | `dbcf3a57ec17`  |
| 927    | No file              | `dbcf3a57ec17`  |
| 911    | No file              | `dbcf3a57ec17`  |
| 904    | No file              | `dbcf3a57ec17`  |
| 899    | No file              | `dbcf3a57ec17`  |
| 894    | No file              | `dbcf3a57ec17`  |
| 885    | No file              | `dbcf3a57ec17`  |
| 879    | No file              | `dbcf3a57ec17`  |
| 872    | No file              | `dbcf3a57ec17`  |
| 864    | No file              | `dbcf3a57ec17`  |
| 855    | No file              | `dbcf3a57ec17`  |
| 853    | No file              | `dbcf3a57ec17`  |
| 845    | No file              | `dbcf3a57ec17`  |
| 837    | No file              | `dbcf3a57ec17`  |
| 829    | No file              | `dbcf3a57ec17`  |
| 822    | No file              | `dbcf3a57ec17`  |
| 814    | No file              | `dbcf3a57ec17`  |
| 805    | No file              | `dbcf3a57ec17`  |
| 794    | No file              | `dbcf3a57ec17`  |
| 787    | No file              | `dbcf3a57ec17`  |
| 780    | No file              | `dbcf3a57ec17`  |
| 771    | No file              | `dbcf3a57ec17`  |
| 760    | No file              | `dbcf3a57ec17`  |
| 748    | No file              | `dbcf3a57ec17`  |
| 741    | No file              | `dbcf3a57ec17`  |
| 736    | No file              | `dbcf3a57ec17`  |
| 731    | No file              | `dbcf3a57ec17`  |
| 723    | No file              | `dbcf3a57ec17`  |
| 711    | No file              | `dbcf3a57ec17`  |
| 707    | No file              | `dbcf3a57ec17`  |
| 697    | No file              | `dbcf3a57ec17`  |
| 689    | No file              | `dbcf3a57ec17`  |
| 683    | No file              | `dbcf3a57ec17`  |
| 678    | No file              | `dbcf3a57ec17`  |
| 670    | No file              | `dbcf3a57ec17`  |
| 661    | No file              | `dbcf3a57ec17`  |
| 656    | No file              | `dbcf3a57ec17`  |
| 652    | No file              | `dbcf3a57ec17`  |
| 643    | No file              | `dbcf3a57ec17`  |
| 637    | No file              | `dbcf3a57ec17`  |
| 630    | No file              | `dbcf3a57ec17`  |
| 627    | No file              | `dbcf3a57ec17`  |
| 621    | No file              | `dbcf3a57ec17`  |
| 617    | No file              | `dbcf3a57ec17`  |
| 615    | No file              | `dbcf3a57ec17`  |
| 606    | No file              | `dbcf3a57ec17`  |
| 599    | No file              | `dbcf3a57ec17`  |
| 592    | No file              | `dbcf3a57ec17`  |
| 586    | No file              | `dbcf3a57ec17`  |
| 577    | No file              | `dbcf3a57ec17`  |
| 569    | No file              | `dbcf3a57ec17`  |
| 561    | No file              | `dbcf3a57ec17`  |
| 554    | No file              | `dbcf3a57ec17`  |
| 542    | No file              | `dbcf3a57ec17`  |
| 532    | No file              | `dbcf3a57ec17`  |
| 531    | No file              | `dbcf3a57ec17`  |
| 526    | No file              | `dbcf3a57ec17`  |
| 521    | No file              | `dbcf3a57ec17`  |
| 517    | No file              | `dbcf3a57ec17`  |
| 510    | No file              | `dbcf3a57ec17`  |
| 508    | No file              | `dbcf3a57ec17`  |
| 504    | No file              | `dbcf3a57ec17`  |
| 497    | No file              | `dbcf3a57ec17`  |
| 491    | No file              | `dbcf3a57ec17`  |
| 485    | No file              | `dbcf3a57ec17`  |
| 478    | No file              | `dbcf3a57ec17`  |
| 472    | No file              | `dbcf3a57ec17`  |
| 466    | No file              | `dbcf3a57ec17`  |
| 457    | No file              | `dbcf3a57ec17`  |
| 452    | No file              | `dbcf3a57ec17`  |
| 449    | No file              | `dbcf3a57ec17`  |
| 435    | No file              | `dbcf3a57ec17`  |

<!-- versions:end -->

## Companion Files

| File                                                   | Required | Role                                   |
| ------------------------------------------------------ | -------- | -------------------------------------- |
| [`skillquickslotinfo.bss`](skillquickslotinfo_bss.md) | Optional | The class row count this file does not store, read when it is one no layout has |

Class names come from LOC type 21 and skill names from LOC type 10.
[`instancedungeonskillstatic.dbss`](../dbss/instancedungeonskillstatic_dbss.md)
holds a Korean text for 157 of the 255 skills of client 1784.

All multi-byte values are little-endian.

## Layout 5

### File Layout

The file stores no class row count; see Open Questions.

| Offset               | Type                           | Field             | Notes                                         |
| -------------------- | ------------------------------ | ----------------- | --------------------------------------------- |
| `+0x00`              | char[4]                        | magic             | `PABR`                                        |
| `+0x04`              | Slot Table[2]                  | slot_tables       | See Slot Table                                |
| `slot_tables+0x00`   | u32                            | skill_entry_count | Number of `skill_entries`, `0` on client 3482 |
| `slot_tables+0x04`   | Skill Entry[skill_entry_count] | skill_entries     | See Skill Entry                               |
| `skill_entries+0x00` | String Table                   | string_table      | See String Table                              |
| `string_table+0x00`  | u32                            | table_start       | Offset of the string table                    |
| `string_table+0x04`  | u32                            | zero              | Always `0`                                    |

### Slot Table (variable: 0 bytes + rows)

| Offset  | Type          | Field | Notes                                                        |
| ------- | ------------- | ----- | ------------------------------------------------------------ |
| `+0x00` | Class Row[97] | rows  | Which class type a row is, is not checked, as every list is empty. See Class Row |

### Class Row (variable: 0 bytes + lists)

| Offset  | Type           | Field       | Notes                                                    |
| ------- | -------------- | ----------- | -------------------------------------------------------- |
| `+0x00` | Skill List[10] | skill_lists | One per quick slot, `0` is the first one. See Skill List |

### Skill List (variable: 8 bytes + keys)

| Offset  | Type                   | Field           | Notes                                                    |
| ------- | ---------------------- | --------------- | -------------------------------------------------------- |
| `+0x00` | u64                    | skill_key_count | Number of keys; `0` for an empty list                    |
| `+0x08` | u32[skill_key_count]   | skill_keys      | Skill keys `skill_no << 16 \| level`, level `1` on client 1784 |

### Skill Entry (variable: 8 bytes + values)

| Offset  | Type                      | Field                 | Notes                                                        |
| ------- | ------------------------- | --------------------- | ------------------------------------------------------------ |
| `+0x00` | u16                       | skill_no              | A skill of the lists, LOC type `10`                          |
| `+0x02` | u16                       | skill_level           | Skill level, the low half of the skill key. `1` on every entry of client 1784 |
| `+0x04` | u32                       | quick_view_icon_count | Number of `quick_view_icons`, `1` or `2`                     |
| `+0x08` | u8[quick_view_icon_count] | quick_view_icons      | `2` (127 entries) or `3` (38) on client 1784, one entry holds `1, 2`. See Quick View Icons |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                 |
| ------- | ------------------ | ------------ | ------------------------------------- |
| `+0x00` | u32                | string_count | `0` on clients 1784 and 3482          |
| `+0x04` | pstr[string_count] | strings      | No field reads a string               |

## Layout 4

87 class rows per table.

### File Layout

| Offset               | Type                           | Field             | Notes                      |
| -------------------- | ------------------------------ | ----------------- | -------------------------- |
| `+0x00`              | char[4]                        | magic             | `PABR`                     |
| `+0x04`              | Slot Table[2]                  | slot_tables       | See Slot Table             |
| `slot_tables+0x00`   | u32                            | skill_entry_count | Number of `skill_entries`  |
| `slot_tables+0x04`   | Skill Entry[skill_entry_count] | skill_entries     | See Skill Entry            |
| `skill_entries+0x00` | String Table                   | string_table      | See String Table           |
| `string_table+0x00`  | u32                            | table_start       | Offset of the string table |
| `string_table+0x04`  | u32                            | zero              | Always `0`                 |

### Slot Table (variable: 0 bytes + rows)

| Offset  | Type          | Field | Notes                                                        |
| ------- | ------------- | ----- | ------------------------------------------------------------ |
| `+0x00` | Class Row[87] | rows  | Which class type a row is, is not checked, as every list is empty |

## Layout 3

82 class rows per table.

### File Layout

| Offset               | Type                           | Field             | Notes                      |
| -------------------- | ------------------------------ | ----------------- | -------------------------- |
| `+0x00`              | char[4]                        | magic             | `PABR`                     |
| `+0x04`              | Slot Table[2]                  | slot_tables       | See Slot Table             |
| `slot_tables+0x00`   | u32                            | skill_entry_count | `166` on client 1784       |
| `slot_tables+0x04`   | Skill Entry[skill_entry_count] | skill_entries     | See Skill Entry            |
| `skill_entries+0x00` | String Table                   | string_table      | See String Table           |
| `string_table+0x00`  | u32                            | table_start       | Offset of the string table |
| `string_table+0x04`  | u32                            | zero              | Always `0`                 |

### Slot Table (variable: 0 bytes + rows)

| Offset  | Type          | Field | Notes                                                        |
| ------- | ------------- | ----- | ------------------------------------------------------------ |
| `+0x00` | Class Row[82] | rows  | Rows 0 to 31 are the class types 0 to 31, rows 32 to 81 the class types 51 to 100 |

## Layout 2

One table of 82 class rows. The filled lists and the entries are those of client
1784.

### File Layout

| Offset               | Type                           | Field             | Notes                      |
| -------------------- | ------------------------------ | ----------------- | -------------------------- |
| `+0x00`              | char[4]                        | magic             | `PABR`                     |
| `+0x04`              | Slot Table[1]                  | slot_tables       | See Slot Table             |
| `slot_tables+0x00`   | u32                            | skill_entry_count | `166` on client 1594       |
| `slot_tables+0x04`   | Skill Entry[skill_entry_count] | skill_entries     | See Skill Entry            |
| `skill_entries+0x00` | String Table                   | string_table      | See String Table           |
| `string_table+0x00`  | u32                            | table_start       | Offset of the string table |
| `string_table+0x04`  | u32                            | zero              | Always `0`                 |

### Slot Table (variable: 0 bytes + rows)

| Offset  | Type          | Field | Notes                       |
| ------- | ------------- | ----- | --------------------------- |
| `+0x00` | Class Row[82] | rows  | The class types of Layout 3 |

## Layout 1

One table of 82 class rows, and a second table after the entries with the quick
slot description of 157 skills. Clients from 1276 on hold these in
[`instancedungeonskillstatic.dbss`](../dbss/instancedungeonskillstatic_dbss.md).

### File Layout

| Offset               | Type                           | Field             | Notes                      |
| -------------------- | ------------------------------ | ----------------- | -------------------------- |
| `+0x00`              | char[4]                        | magic             | `PABR`                     |
| `+0x04`              | Slot Table[1]                  | slot_tables       | See Slot Table             |
| `slot_tables+0x00`   | u32                            | skill_entry_count | Number of `skill_entries`  |
| `slot_tables+0x04`   | Skill Entry[skill_entry_count] | skill_entries     | See Skill Entry            |
| `skill_entries+0x00` | u32                            | description_count | `157` on client 1230       |
| `skill_entries+0x04` | Description[description_count] | descriptions      | See Description            |
| `descriptions+0x00`  | String Table                   | string_table      | The Korean descriptions    |
| `string_table+0x00`  | u32                            | table_start       | Offset of the string table |
| `string_table+0x04`  | u32                            | zero              | Always `0`                 |

### Slot Table (variable: 0 bytes + rows)

| Offset  | Type          | Field | Notes                       |
| ------- | ------------- | ----- | --------------------------- |
| `+0x00` | Class Row[82] | rows  | The class types of Layout 3 |

### Description (8 bytes)

| Offset  | Type | Field              | Notes                                      |
| ------- | ---- | ------------------ | ------------------------------------------ |
| `+0x00` | u16  | skill_no           | A skill of the lists, LOC type `10`        |
| `+0x02` | u16  | skill_level        | `1` on every row                           |
| `+0x04` | u32  | description_kr_ref | String table index of the text             |

## Slot Tables

The first table holds the skills every hero learns and the default skills, the
second the extra mastery skills, for slots 0 to 2 and 8 in the sheet. A list with
several skills holds the choices for the slot, by the use of the lists in the
game code of client 1784. On client 1784 only the first table is filled: slots 0 to
3 on all 20 heroes, slot 8 on 12 and slot 9 on 18.

## Quick View Icons

The values are the Lua enum `InstanceDungeonSkillCCQucikViewType_*` (the client's
spelling). `instance_quickslot.lua` draws one icon per value.

| Value | Name      | Sheet comment                                     |
| ----- | --------- | ------------------------------------------------- |
| `0`   | `None`    | None                                              |
| `1`   | `Defence` | Invincible, forward guard, super armor            |
| `2`   | `Offence` | Crowd control such as knockdown, bound, knockback |
| `3`   | `Catch`   | Grab                                              |

## Field Names

The rows come from the `SkillBalance_Table` sheet of the version 1784 server
datasheets (`ClassType`, `SkillNo`, `SlotNo`, `MasterySkillType`,
`QuickViewIcons`). All 110 filled slots of client 1784 and the icons of all 166
entries equal it. The two halves store a skill differently: a list key has the
skill number in the high half (`01 00 9F 42`, skill 17055 level 1), an entry the
skill number first (`AD 44 01 00`, skill 17581, then `1`). The log text of client
1784 names the halves of an entry `skillNo` and `skillLevel`.

## Notes

- Earlier versions of this doc read 20 lists per class row, which joined the ten
  slots of two class types and named the wrong classes.
- All 157 keys of the client 1784 `instancedungeonskillstatic.dbss` are
  skills of these lists. That file is empty from client 2243 on.

## Open Questions

### Class Rows of Newer Clients

Clients 2250 to 3373 have 87 rows per table and clients from 3381 on 97, the row
count of [`skillquickslotinfo.bss`](skillquickslotinfo_bss.md). Which class types
the added rows are is open, as no list has a skill.

### What Clients 1036 to 1167 Hold

Their files, 2,293 to 17,475 bytes, fit no layout.
