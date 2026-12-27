# `ui_skillgroup_*.bss` Format

## Purpose

The skill window layout of every class: one grid per class, cell by cell,
with the skill groups placed on it, the connecting lines between them, and the
tabs the skills are sorted into. Three files share the format:

| File                           | Window           | Classes on client 3458 |
| ------------------------------ | ---------------- | ---------------------- |
| `ui_skillgroup_combat.bss`     | Combat skills    | 32                     |
| `ui_skillgroup_awakening.bss`  | Awakening skills | 32                     |
| `ui_skillgroup_succession.bss` | Succession       | 0 (empty)              |

The succession file is empty from client 1364 on. Clients 1321 to 1363 fill it
for 17 classes.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes   | Records                                            | Row bytes             |
| ------ | -------------- | ------------------------------ | ------- | -------------------------------------------------- | --------------------- |
| 4      | 1363 and later | `ui_skillgroup_awakening.bss`  | 69,740  | 7,592 Cell, 32 Class Grid, 68 Tab, 32 Class Tabs   | 9 to 11, 9 on average |
| 4      | 1363 and later | `ui_skillgroup_combat.bss`     | 242,103 | 26,224 Cell, 32 Class Grid, 160 Tab, 32 Class Tabs | 9 to 11, 9 on average |
| 4      | 1363 and later | `ui_skillgroup_succession.bss` | 230     | 1 String Table                                     | 4                     |
| 3      | 1351 to 1360   | `ui_skillgroup_awakening.bss`  | 29,507  | 3,224 Cell, 19 Class Grid, 19 Tab, 19 Class Tabs   | 9                     |
| 3      | 1351 to 1360   | `ui_skillgroup_combat.bss`     | 143,945 | 15,632 Cell, 20 Class Grid, 60 Tab, 20 Class Tabs  | 9 to 11, 9 on average |
| 3      | 1351 to 1360   | `ui_skillgroup_succession.bss` | 25,933  | 2,832 Cell, 17 Class Grid, 17 Tab, 17 Class Tabs   | 9                     |
| 2      | 1348           | `ui_skillgroup_awakening.bss`  | 18,614  | 3,064 Cell, 19 Class Grid                          | 6                     |
| 2      | 1348           | `ui_skillgroup_combat.bss`     | 78,300  | 13,000 Cell, 19 Class Grid, 3 Tab                  | 6                     |
| 2      | 1348           | `ui_skillgroup_succession.bss` | 16,820  | 2,768 Cell, 17 Class Grid                          | 6                     |
| 1      | 1313 to 1346   | `ui_skillgroup_awakening.bss`  | 9,383   | 3,064 Cell, 19 Class Grid                          | 3                     |
| 1      | 1313 to 1346   | `ui_skillgroup_combat.bss`     | 38,639  | 12,816 Cell, 19 Class Grid                         | 3                     |
| 1      | 1313 to 1346   | `ui_skillgroup_succession.bss` | 8,693   | 2,840 Cell, 17 Class Grid                          | 3                     |

| Layout | File                           | Known             | Unknown          |
| ------ | ------------------------------ | ----------------- | ---------------- |
| 4      | `ui_skillgroup_awakening.bss`  | 62,148 B (89.1%)  | 7,592 B (10.9%)  |
| 4      | `ui_skillgroup_combat.bss`     | 215,879 B (89.2%) | 26,224 B (10.8%) |
| 4      | `ui_skillgroup_succession.bss` | 230 B (100.0%)    | 0 B (0.0%)       |
| 3      | `ui_skillgroup_awakening.bss`  | 26,283 B (89.1%)  | 3,224 B (10.9%)  |
| 3      | `ui_skillgroup_combat.bss`     | 128,313 B (89.1%) | 15,632 B (10.9%) |
| 3      | `ui_skillgroup_succession.bss` | 23,101 B (89.1%)  | 2,832 B (10.9%)  |
| 2      | `ui_skillgroup_awakening.bss`  | 12,486 B (67.1%)  | 6,128 B (32.9%)  |
| 2      | `ui_skillgroup_combat.bss`     | 52,300 B (66.8%)  | 26,000 B (33.2%) |
| 2      | `ui_skillgroup_succession.bss` | 11,284 B (67.1%)  | 5,536 B (32.9%)  |
| 1      | `ui_skillgroup_awakening.bss`  | 9,383 B (100.0%)  | 0 B (0.0%)       |
| 1      | `ui_skillgroup_combat.bss`     | 38,639 B (100.0%) | 0 B (0.0%)       |
| 1      | `ui_skillgroup_succession.bss` | 8,693 B (100.0%)  | 0 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 4 | `69ac520e922b`  |
| 3537   | Layout 4 | `69ac520e922b`  |
| 3483   | Layout 4 | `69ac520e922b`  |
| 3482   | Layout 4 | `69ac520e922b`  |
| 3474   | Layout 4 | `69ac520e922b`  |
| 3473   | Layout 4 | `69ac520e922b`  |
| 3464   | Layout 4 | `69ac520e922b`  |
| 3458   | Layout 4 | `69ac520e922b`  |
| 3454   | Layout 4 | `69ac520e922b`  |
| 3444   | Layout 4 | `69ac520e922b`  |
| 3435   | Layout 4 | `69ac520e922b`  |
| 3426   | Layout 4 | `69ac520e922b`  |
| 3418   | Layout 4 | `69ac520e922b`  |
| 3412   | Layout 4 | `69ac520e922b`  |
| 3402   | Layout 4 | `69ac520e922b`  |
| 3396   | Layout 4 | `69ac520e922b`  |
| 3387   | Layout 4 | `69ac520e922b`  |
| 3381   | Layout 4 | `69ac520e922b`  |
| 3373   | Layout 4 | `69ac520e922b`  |
| 3364   | Layout 4 | `69ac520e922b`  |
| 3356   | Layout 4 | `69ac520e922b`  |
| 3349   | Layout 4 | `69ac520e922b`  |
| 3342   | Layout 4 | `69ac520e922b`  |
| 3335   | Layout 4 | `69ac520e922b`  |
| 3326   | Layout 4 | `69ac520e922b`  |
| 3321   | Layout 4 | `69ac520e922b`  |
| 3314   | Layout 4 | `69ac520e922b`  |
| 3303   | Layout 4 | `69ac520e922b`  |
| 3302   | Layout 4 | `69ac520e922b`  |
| 3293   | Layout 4 | `69ac520e922b`  |
| 3283   | Layout 4 | `69ac520e922b`  |
| 3275   | Layout 4 | `69ac520e922b`  |
| 3267   | Layout 4 | `69ac520e922b`  |
| 3258   | Layout 4 | `69ac520e922b`  |
| 3251   | Layout 4 | `69ac520e922b`  |
| 3242   | Layout 4 | `69ac520e922b`  |
| 3235   | Layout 4 | `69ac520e922b`  |
| 3229   | Layout 4 | `69ac520e922b`  |
| 3212   | Layout 4 | `69ac520e922b`  |
| 3203   | Layout 4 | `69ac520e922b`  |
| 3193   | Layout 4 | `69ac520e922b`  |
| 3186   | Layout 4 | `69ac520e922b`  |
| 3177   | Layout 4 | `69ac520e922b`  |
| 3169   | Layout 4 | `69ac520e922b`  |
| 3158   | Layout 4 | `69ac520e922b`  |
| 3151   | Layout 4 | `69ac520e922b`  |
| 3144   | Layout 4 | `69ac520e922b`  |
| 3133   | Layout 4 | `69ac520e922b`  |
| 3125   | Layout 4 | `69ac520e922b`  |
| 3118   | Layout 4 | `69ac520e922b`  |
| 3111   | Layout 4 | `69ac520e922b`  |
| 3103   | Layout 4 | `69ac520e922b`  |
| 3095   | Layout 4 | `69ac520e922b`  |
| 3086   | Layout 4 | `69ac520e922b`  |
| 3072   | Layout 4 | `69ac520e922b`  |
| 3062   | Layout 4 | `69ac520e922b`  |
| 3052   | Layout 4 | `69ac520e922b`  |
| 3045   | Layout 4 | `69ac520e922b`  |
| 3037   | Layout 4 | `69ac520e922b`  |
| 3030   | Layout 4 | `69ac520e922b`  |
| 3021   | Layout 4 | `69ac520e922b`  |
| 3012   | Layout 4 | `69ac520e922b`  |
| 3002   | Layout 4 | `69ac520e922b`  |
| 2995   | Layout 4 | `69ac520e922b`  |
| 2987   | Layout 4 | `69ac520e922b`  |
| 2978   | Layout 4 | `69ac520e922b`  |
| 2970   | Layout 4 | `69ac520e922b`  |
| 2959   | Layout 4 | `69ac520e922b`  |
| 2951   | Layout 4 | `69ac520e922b`  |
| 2942   | Layout 4 | `69ac520e922b`  |
| 2935   | Layout 4 | `69ac520e922b`  |
| 2932   | Layout 4 | `69ac520e922b`  |
| 2923   | Layout 4 | `69ac520e922b`  |
| 2919   | Layout 4 | `69ac520e922b`  |
| 2907   | Layout 4 | `69ac520e922b`  |
| 2900   | Layout 4 | `69ac520e922b`  |
| 2891   | Layout 4 | `69ac520e922b`  |
| 2882   | Layout 4 | `69ac520e922b`  |
| 2872   | Layout 4 | `69ac520e922b`  |
| 2863   | Layout 4 | `69ac520e922b`  |
| 2855   | Layout 4 | `69ac520e922b`  |
| 2849   | Layout 4 | `69ac520e922b`  |
| 2844   | Layout 4 | `69ac520e922b`  |
| 2834   | Layout 4 | `69ac520e922b`  |
| 2825   | Layout 4 | `69ac520e922b`  |
| 2819   | Layout 4 | `69ac520e922b`  |
| 2811   | Layout 4 | `69ac520e922b`  |
| 2803   | Layout 4 | `69ac520e922b`  |
| 2794   | Layout 4 | `69ac520e922b`  |
| 2783   | Layout 4 | `69ac520e922b`  |
| 2774   | Layout 4 | `69ac520e922b`  |
| 2765   | Layout 4 | `69ac520e922b`  |
| 2756   | Layout 4 | `69ac520e922b`  |
| 2750   | Layout 4 | `69ac520e922b`  |
| 2743   | Layout 4 | `69ac520e922b`  |
| 2736   | Layout 4 | `69ac520e922b`  |
| 2726   | Layout 4 | `69ac520e922b`  |
| 2717   | Layout 4 | `69ac520e922b`  |
| 2709   | Layout 4 | `69ac520e922b`  |
| 2703   | Layout 4 | `69ac520e922b`  |
| 2695   | Layout 4 | `69ac520e922b`  |
| 2684   | Layout 4 | `69ac520e922b`  |
| 2672   | Layout 4 | `69ac520e922b`  |
| 2665   | Layout 4 | `69ac520e922b`  |
| 2657   | Layout 4 | `69ac520e922b`  |
| 2649   | Layout 4 | `69ac520e922b`  |
| 2644   | Layout 4 | `69ac520e922b`  |
| 2637   | Layout 4 | `69ac520e922b`  |
| 2629   | Layout 4 | `69ac520e922b`  |
| 2619   | Layout 4 | `69ac520e922b`  |
| 2612   | Layout 4 | `69ac520e922b`  |
| 2606   | Layout 4 | `69ac520e922b`  |
| 2602   | Layout 4 | `69ac520e922b`  |
| 2601   | Layout 4 | `69ac520e922b`  |
| 2592   | Layout 4 | `69ac520e922b`  |
| 2583   | Layout 4 | `69ac520e922b`  |
| 2575   | Layout 4 | `69ac520e922b`  |
| 2567   | Layout 4 | `69ac520e922b`  |
| 2560   | Layout 4 | `69ac520e922b`  |
| 2553   | Layout 4 | `69ac520e922b`  |
| 2545   | Layout 4 | `69ac520e922b`  |
| 2538   | Layout 4 | `69ac520e922b`  |
| 2529   | Layout 4 | `69ac520e922b`  |
| 2519   | Layout 4 | `69ac520e922b`  |
| 2513   | Layout 4 | `69ac520e922b`  |
| 2510   | Layout 4 | `69ac520e922b`  |
| 2507   | Layout 4 | `69ac520e922b`  |
| 2503   | Layout 4 | `69ac520e922b`  |
| 2498   | Layout 4 | `69ac520e922b`  |
| 2492   | Layout 4 | `69ac520e922b`  |
| 2487   | Layout 4 | `69ac520e922b`  |
| 2480   | Layout 4 | `69ac520e922b`  |
| 2474   | Layout 4 | `69ac520e922b`  |
| 2468   | Layout 4 | `69ac520e922b`  |
| 2460   | Layout 4 | `69ac520e922b`  |
| 2453   | Layout 4 | `69ac520e922b`  |
| 2444   | Layout 4 | `69ac520e922b`  |
| 2438   | Layout 4 | `69ac520e922b`  |
| 2434   | Layout 4 | `69ac520e922b`  |
| 2429   | Layout 4 | `69ac520e922b`  |
| 2421   | Layout 4 | `69ac520e922b`  |
| 2414   | Layout 4 | `69ac520e922b`  |
| 2407   | Layout 4 | `69ac520e922b`  |
| 2401   | Layout 4 | `69ac520e922b`  |
| 2397   | Layout 4 | `69ac520e922b`  |
| 2393   | Layout 4 | `69ac520e922b`  |
| 2384   | Layout 4 | `69ac520e922b`  |
| 2378   | Layout 4 | `69ac520e922b`  |
| 2372   | Layout 4 | `69ac520e922b`  |
| 2358   | Layout 4 | `69ac520e922b`  |
| 2352   | Layout 4 | `69ac520e922b`  |
| 2347   | Layout 4 | `69ac520e922b`  |
| 2343   | Layout 4 | `69ac520e922b`  |
| 2335   | Layout 4 | `69ac520e922b`  |
| 2327   | Layout 4 | `69ac520e922b`  |
| 2324   | Layout 4 | `69ac520e922b`  |
| 2319   | Layout 4 | `69ac520e922b`  |
| 2313   | Layout 4 | `69ac520e922b`  |
| 2308   | Layout 4 | `69ac520e922b`  |
| 2302   | Layout 4 | `69ac520e922b`  |
| 2295   | Layout 4 | `69ac520e922b`  |
| 2290   | Layout 4 | `69ac520e922b`  |
| 2284   | Layout 4 | `69ac520e922b`  |
| 2276   | Layout 4 | `69ac520e922b`  |
| 2269   | Layout 4 | `69ac520e922b`  |
| 2259   | Layout 4 | `69ac520e922b`  |
| 2250   | Layout 4 | `69ac520e922b`  |
| 2243   | Layout 4 | `69ac520e922b`  |
| 2235   | Layout 4 | `69ac520e922b`  |
| 2229   | Layout 4 | `69ac520e922b`  |
| 2224   | Layout 4 | `69ac520e922b`  |
| 2218   | Layout 4 | `69ac520e922b`  |
| 2215   | Layout 4 | `69ac520e922b`  |
| 2207   | Layout 4 | `69ac520e922b`  |
| 2203   | Layout 4 | `69ac520e922b`  |
| 2196   | Layout 4 | `69ac520e922b`  |
| 2192   | Layout 4 | `69ac520e922b`  |
| 2189   | Layout 4 | `69ac520e922b`  |
| 2183   | Layout 4 | `69ac520e922b`  |
| 2179   | Layout 4 | `69ac520e922b`  |
| 2171   | Layout 4 | `69ac520e922b`  |
| 2163   | Layout 4 | `69ac520e922b`  |
| 2156   | Layout 4 | `69ac520e922b`  |
| 2151   | Layout 4 | `69ac520e922b`  |
| 2147   | Layout 4 | `69ac520e922b`  |
| 2142   | Layout 4 | `69ac520e922b`  |
| 2138   | Layout 4 | `69ac520e922b`  |
| 2134   | Layout 4 | `69ac520e922b`  |
| 2130   | Layout 4 | `69ac520e922b`  |
| 2122   | Layout 4 | `69ac520e922b`  |
| 2107   | Layout 4 | `69ac520e922b`  |
| 2098   | Layout 4 | `69ac520e922b`  |
| 2089   | Layout 4 | `69ac520e922b`  |
| 2081   | Layout 4 | `69ac520e922b`  |
| 2073   | Layout 4 | `69ac520e922b`  |
| 2067   | Layout 4 | `69ac520e922b`  |
| 2063   | Layout 4 | `69ac520e922b`  |
| 2059   | Layout 4 | `69ac520e922b`  |
| 2052   | Layout 4 | `69ac520e922b`  |
| 2044   | Layout 4 | `69ac520e922b`  |
| 2039   | Layout 4 | `69ac520e922b`  |
| 2032   | Layout 4 | `69ac520e922b`  |
| 2025   | Layout 4 | `69ac520e922b`  |
| 2011   | Layout 4 | `69ac520e922b`  |
| 2005   | Layout 4 | `69ac520e922b`  |
| 2000   | Layout 4 | `69ac520e922b`  |
| 1996   | Layout 4 | `69ac520e922b`  |
| 1991   | Layout 4 | `69ac520e922b`  |
| 1985   | Layout 4 | `69ac520e922b`  |
| 1980   | Layout 4 | `69ac520e922b`  |
| 1969   | Layout 4 | `69ac520e922b`  |
| 1964   | Layout 4 | `69ac520e922b`  |
| 1958   | Layout 4 | `69ac520e922b`  |
| 1950   | Layout 4 | `69ac520e922b`  |
| 1945   | Layout 4 | `69ac520e922b`  |
| 1937   | Layout 4 | `69ac520e922b`  |
| 1933   | Layout 4 | `69ac520e922b`  |
| 1927   | Layout 4 | `69ac520e922b`  |
| 1921   | Layout 4 | `69ac520e922b`  |
| 1914   | Layout 4 | `69ac520e922b`  |
| 1908   | Layout 4 | `69ac520e922b`  |
| 1897   | Layout 4 | `69ac520e922b`  |
| 1892   | Layout 4 | `69ac520e922b`  |
| 1886   | Layout 4 | `69ac520e922b`  |
| 1881   | Layout 4 | `69ac520e922b`  |
| 1871   | Layout 4 | `69ac520e922b`  |
| 1866   | Layout 4 | `69ac520e922b`  |
| 1862   | Layout 4 | `69ac520e922b`  |
| 1854   | Layout 4 | `69ac520e922b`  |
| 1846   | Layout 4 | `69ac520e922b`  |
| 1838   | Layout 4 | `69ac520e922b`  |
| 1832   | Layout 4 | `69ac520e922b`  |
| 1826   | Layout 4 | `69ac520e922b`  |
| 1822   | Layout 4 | `69ac520e922b`  |
| 1818   | Layout 4 | `69ac520e922b`  |
| 1804   | Layout 4 | `69ac520e922b`  |
| 1794   | Layout 4 | `69ac520e922b`  |
| 1790   | Layout 4 | `69ac520e922b`  |
| 1784   | Layout 4 | `69ac520e922b`  |
| 1774   | Layout 4 | `69ac520e922b`  |
| 1771   | Layout 4 | `69ac520e922b`  |
| 1762   | Layout 4 | `69ac520e922b`  |
| 1759   | Layout 4 | `69ac520e922b`  |
| 1754   | Layout 4 | `69ac520e922b`  |
| 1749   | Layout 4 | `69ac520e922b`  |
| 1743   | Layout 4 | `69ac520e922b`  |
| 1737   | Layout 4 | `69ac520e922b`  |
| 1731   | Layout 4 | `69ac520e922b`  |
| 1725   | Layout 4 | `69ac520e922b`  |
| 1717   | Layout 4 | `69ac520e922b`  |
| 1710   | Layout 4 | `69ac520e922b`  |
| 1704   | Layout 4 | `69ac520e922b`  |
| 1698   | Layout 4 | `69ac520e922b`  |
| 1690   | Layout 4 | `69ac520e922b`  |
| 1685   | Layout 4 | `69ac520e922b`  |
| 1680   | Layout 4 | `69ac520e922b`  |
| 1674   | Layout 4 | `69ac520e922b`  |
| 1668   | Layout 4 | `69ac520e922b`  |
| 1659   | Layout 4 | `69ac520e922b`  |
| 1649   | Layout 4 | `69ac520e922b`  |
| 1642   | Layout 4 | `69ac520e922b`  |
| 1636   | Layout 4 | `69ac520e922b`  |
| 1628   | Layout 4 | `69ac520e922b`  |
| 1622   | Layout 4 | `69ac520e922b`  |
| 1614   | Layout 4 | `69ac520e922b`  |
| 1608   | Layout 4 | `69ac520e922b`  |
| 1602   | Layout 4 | `69ac520e922b`  |
| 1598   | Layout 4 | `69ac520e922b`  |
| 1594   | Layout 4 | `69ac520e922b`  |
| 1590   | Layout 4 | `69ac520e922b`  |
| 1587   | Layout 4 | `69ac520e922b`  |
| 1584   | Layout 4 | `69ac520e922b`  |
| 1579   | Layout 4 | `69ac520e922b`  |
| 1572   | Layout 4 | `69ac520e922b`  |
| 1565   | Layout 4 | `69ac520e922b`  |
| 1559   | Layout 4 | `69ac520e922b`  |
| 1554   | Layout 4 | `69ac520e922b`  |
| 1547   | Layout 4 | `69ac520e922b`  |
| 1537   | Layout 4 | `69ac520e922b`  |
| 1529   | Layout 4 | `69ac520e922b`  |
| 1524   | Layout 4 | `69ac520e922b`  |
| 1519   | Layout 4 | `69ac520e922b`  |
| 1509   | Layout 4 | `69ac520e922b`  |
| 1506   | Layout 4 | `69ac520e922b`  |
| 1504   | Layout 4 | `69ac520e922b`  |
| 1500   | Layout 4 | `69ac520e922b`  |
| 1493   | Layout 4 | `69ac520e922b`  |
| 1489   | Layout 4 | `69ac520e922b`  |
| 1485   | Layout 4 | `69ac520e922b`  |
| 1481   | Layout 4 | `69ac520e922b`  |
| 1474   | Layout 4 | `69ac520e922b`  |
| 1466   | Layout 4 | `69ac520e922b`  |
| 1462   | Layout 4 | `69ac520e922b`  |
| 1459   | Layout 4 | `69ac520e922b`  |
| 1453   | Layout 4 | `69ac520e922b`  |
| 1450   | Layout 4 | `69ac520e922b`  |
| 1445   | Layout 4 | `69ac520e922b`  |
| 1439   | Layout 4 | `69ac520e922b`  |
| 1433   | Layout 4 | `69ac520e922b`  |
| 1430   | Layout 4 | `69ac520e922b`  |
| 1426   | Layout 4 | `69ac520e922b`  |
| 1421   | Layout 4 | `69ac520e922b`  |
| 1417   | Layout 4 | `69ac520e922b`  |
| 1416   | Layout 4 | `69ac520e922b`  |
| 1409   | Layout 4 | `69ac520e922b`  |
| 1405   | Layout 4 | `69ac520e922b`  |
| 1401   | Layout 4 | `69ac520e922b`  |
| 1396   | Layout 4 | `69ac520e922b`  |
| 1391   | Layout 4 | `69ac520e922b`  |
| 1390   | Layout 4 | `69ac520e922b`  |
| 1386   | Layout 4 | `69ac520e922b`  |
| 1381   | Layout 4 | `69ac520e922b`  |
| 1379   | Layout 4 | `69ac520e922b`  |
| 1372   | Layout 4 | `69ac520e922b`  |
| 1366   | Layout 4 | `69ac520e922b`  |
| 1364   | Layout 4 | `69ac520e922b`  |
| 1363   | Layout 4 | `69ac520e922b`  |
| 1360   | Layout 3 | `69ac520e922b`  |
| 1358   | Layout 3 | `69ac520e922b`  |
| 1355   | Layout 3 | `69ac520e922b`  |
| 1351   | Layout 3 | `69ac520e922b`  |
| 1348   | Layout 2 | `69ac520e922b`  |
| 1346   | Layout 1 | `69ac520e922b`  |
| 1341   | Layout 1 | `69ac520e922b`  |
| 1340   | Layout 1 | `69ac520e922b`  |
| 1338   | Layout 1 | `69ac520e922b`  |
| 1335   | Layout 1 | `69ac520e922b`  |
| 1333   | Layout 1 | `69ac520e922b`  |
| 1329   | Layout 1 | `69ac520e922b`  |
| 1327   | Layout 1 | `69ac520e922b`  |
| 1324   | Layout 1 | `69ac520e922b`  |
| 1321   | Layout 1 | `69ac520e922b`  |
| 1319   | Layout 1 | `69ac520e922b`  |
| 1318   | Layout 1 | `69ac520e922b`  |
| 1316   | Layout 1 | `69ac520e922b`  |
| 1313   | Layout 1 | `69ac520e922b`  |
| 1311   | No file  | `69ac520e922b`  |
| 1309   | No file  | `69ac520e922b`  |
| 1304   | No file  | `69ac520e922b`  |
| 1292   | No file  | `69ac520e922b`  |
| 1286   | No file  | `69ac520e922b`  |
| 1280   | No file  | `69ac520e922b`  |
| 1276   | No file  | `69ac520e922b`  |
| 1267   | No file  | `69ac520e922b`  |
| 1261   | No file  | `69ac520e922b`  |
| 1256   | No file  | `69ac520e922b`  |
| 1250   | No file  | `69ac520e922b`  |
| 1246   | No file  | `69ac520e922b`  |
| 1239   | No file  | `69ac520e922b`  |
| 1230   | No file  | `69ac520e922b`  |
| 1226   | No file  | `69ac520e922b`  |
| 1220   | No file  | `69ac520e922b`  |
| 1217   | No file  | `69ac520e922b`  |
| 1211   | No file  | `69ac520e922b`  |
| 1210   | No file  | `69ac520e922b`  |
| 1208   | No file  | `69ac520e922b`  |
| 1203   | No file  | `69ac520e922b`  |
| 1197   | No file  | `69ac520e922b`  |
| 1194   | No file  | `69ac520e922b`  |
| 1192   | No file  | `69ac520e922b`  |
| 1187   | No file  | `69ac520e922b`  |
| 1183   | No file  | `69ac520e922b`  |
| 1177   | No file  | `69ac520e922b`  |
| 1173   | No file  | `69ac520e922b`  |
| 1167   | No file  | `69ac520e922b`  |
| 1164   | No file  | `69ac520e922b`  |
| 1156   | No file  | `69ac520e922b`  |
| 1149   | No file  | `69ac520e922b`  |
| 1144   | No file  | `69ac520e922b`  |
| 1137   | No file  | `69ac520e922b`  |
| 1132   | No file  | `69ac520e922b`  |
| 1127   | No file  | `69ac520e922b`  |
| 1122   | No file  | `69ac520e922b`  |
| 1118   | No file  | `69ac520e922b`  |
| 1114   | No file  | `69ac520e922b`  |
| 1109   | No file  | `69ac520e922b`  |
| 1102   | No file  | `69ac520e922b`  |
| 1096   | No file  | `69ac520e922b`  |
| 1088   | No file  | `69ac520e922b`  |
| 1081   | No file  | `69ac520e922b`  |
| 1076   | No file  | `69ac520e922b`  |
| 1069   | No file  | `69ac520e922b`  |
| 1064   | No file  | `69ac520e922b`  |
| 1058   | No file  | `69ac520e922b`  |
| 1051   | No file  | `69ac520e922b`  |
| 1044   | No file  | `69ac520e922b`  |
| 1036   | No file  | `69ac520e922b`  |
| 1026   | No file  | `69ac520e922b`  |
| 1016   | No file  | `69ac520e922b`  |
| 1009   | No file  | `69ac520e922b`  |
| 1005   | No file  | `69ac520e922b`  |
| 1000   | No file  | `69ac520e922b`  |
| 998    | No file  | `69ac520e922b`  |
| 990    | No file  | `69ac520e922b`  |
| 979    | No file  | `69ac520e922b`  |
| 972    | No file  | `69ac520e922b`  |
| 963    | No file  | `69ac520e922b`  |
| 955    | No file  | `69ac520e922b`  |
| 946    | No file  | `69ac520e922b`  |
| 938    | No file  | `69ac520e922b`  |
| 927    | No file  | `69ac520e922b`  |
| 911    | No file  | `69ac520e922b`  |
| 904    | No file  | `69ac520e922b`  |
| 899    | No file  | `69ac520e922b`  |
| 894    | No file  | `69ac520e922b`  |
| 885    | No file  | `69ac520e922b`  |
| 879    | No file  | `69ac520e922b`  |
| 872    | No file  | `69ac520e922b`  |
| 864    | No file  | `69ac520e922b`  |
| 855    | No file  | `69ac520e922b`  |
| 853    | No file  | `69ac520e922b`  |
| 845    | No file  | `69ac520e922b`  |
| 837    | No file  | `69ac520e922b`  |
| 829    | No file  | `69ac520e922b`  |
| 822    | No file  | `69ac520e922b`  |
| 814    | No file  | `69ac520e922b`  |
| 805    | No file  | `69ac520e922b`  |
| 794    | No file  | `69ac520e922b`  |
| 787    | No file  | `69ac520e922b`  |
| 780    | No file  | `69ac520e922b`  |
| 771    | No file  | `69ac520e922b`  |
| 760    | No file  | `69ac520e922b`  |
| 748    | No file  | `69ac520e922b`  |
| 741    | No file  | `69ac520e922b`  |
| 736    | No file  | `69ac520e922b`  |
| 731    | No file  | `69ac520e922b`  |
| 723    | No file  | `69ac520e922b`  |
| 711    | No file  | `69ac520e922b`  |
| 707    | No file  | `69ac520e922b`  |
| 697    | No file  | `69ac520e922b`  |
| 689    | No file  | `69ac520e922b`  |
| 683    | No file  | `69ac520e922b`  |
| 678    | No file  | `69ac520e922b`  |
| 670    | No file  | `69ac520e922b`  |
| 661    | No file  | `69ac520e922b`  |
| 656    | No file  | `69ac520e922b`  |
| 652    | No file  | `69ac520e922b`  |
| 643    | No file  | `69ac520e922b`  |
| 637    | No file  | `69ac520e922b`  |
| 630    | No file  | `69ac520e922b`  |
| 627    | No file  | `69ac520e922b`  |
| 621    | No file  | `69ac520e922b`  |
| 617    | No file  | `69ac520e922b`  |
| 615    | No file  | `69ac520e922b`  |
| 606    | No file  | `69ac520e922b`  |
| 599    | No file  | `69ac520e922b`  |
| 592    | No file  | `69ac520e922b`  |
| 586    | No file  | `69ac520e922b`  |
| 577    | No file  | `69ac520e922b`  |
| 569    | No file  | `69ac520e922b`  |
| 561    | No file  | `69ac520e922b`  |
| 554    | No file  | `69ac520e922b`  |
| 542    | No file  | `69ac520e922b`  |
| 532    | No file  | `69ac520e922b`  |
| 531    | No file  | `69ac520e922b`  |
| 526    | No file  | `69ac520e922b`  |
| 521    | No file  | `69ac520e922b`  |
| 517    | No file  | `69ac520e922b`  |
| 510    | No file  | `69ac520e922b`  |
| 508    | No file  | `69ac520e922b`  |
| 504    | No file  | `69ac520e922b`  |
| 497    | No file  | `69ac520e922b`  |
| 491    | No file  | `69ac520e922b`  |
| 485    | No file  | `69ac520e922b`  |
| 478    | No file  | `69ac520e922b`  |
| 472    | No file  | `69ac520e922b`  |
| 466    | No file  | `69ac520e922b`  |
| 457    | No file  | `69ac520e922b`  |
| 452    | No file  | `69ac520e922b`  |
| 449    | No file  | `69ac520e922b`  |
| 435    | No file  | `69ac520e922b`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                              |
| --------------------- | -------- | ----------------------------------------------------------------- |
| `skillgroup.bss`      | Optional | The skills of each placed group, see [`skillgroup.bss`](skillgroup_bss.md) |
| `stringtable.bss`     | Optional | Hash of each tab name key, see [`stringtable.bss`](stringtable_bss.md) |
| `languagedata_en.loc` | Optional | Class names (type `21`) and tab names (type `37`, `GAME` sheet)   |

All multi-byte values are little-endian.

## Layout 4

### File Layout

A PABR file of class grids, then a tab directory and a class table, then the
shared counted string table and 8-byte trailer (see
[`npcsimply.bss` String Table](npcsimply_bss.md#string-table-variable-4-bytes--strings)).

| Offset                     | Type                         | Field               | Notes                                           |
| -------------------------- | ---------------------------- | ------------------- | ----------------------------------------------- |
| `+0x00`                    | char[4]                      | magic               | `PABR`                                          |
| `+0x04`                    | u32                          | class_count         | Number of class grids                           |
| `+0x08`                    | Class Grid[class_count]      | grids               | One per class, see Class Grid                   |
| `grids+0x00`               | u32                          | tab_class_count     | Number of tab entries, equal to `class_count`   |
| `grids+0x04`               | Class Tabs[tab_class_count]  | tabs                | One per class, see Class Tabs                   |
| `tabs+0x00`                | u32                          | class_slots         | Always `101`                                    |
| `tabs+0x04`                | u16[class_slots]             | root_skill_group_nos | The class's Succession or Awakening skill group by class type, `0` for none, see Root Skill Groups |
| `root_skill_group_nos+0x00` | String Table                 | string_table        | Tab name keys, e.g. `LUA_SKILLTREE_PANEL_NAME0` |
| `string_table+0x00`        | u32                          | string_table_start  | Where `root_skill_group_nos` ends               |
| `string_table+0x04`        | u32                          | zero                | Always `0`                                      |

`ui_skillgroup_succession.bss` has `class_count` `0`, no tabs, the class
table and an empty string table.

### Class Grid (variable: 9 bytes + cells)

| Offset  | Type                | Field      | Notes                                                                    |
| ------- | ------------------- | ---------- | ------------------------------------------------------------------------ |
| `+0x00` | u8                  | class_type | Class, LOC type `21` (`0` Warrior, `4` Ranger, `32` Seraph)              |
| `+0x01` | u32                 | width      | Sheet columns; `8` on every class                                        |
| `+0x05` | u32                 | height     | Sheet rows; `42` to `123` in the combat window, `21` to `38` in awakening |
| `+0x09` | Cell[width][height] | cells      | `width * height` cells, column by column: cell `column * height + row`   |

### Cell (variable: 8 bytes + types)

| Offset        | Type           | Field                  | Notes                                                         |
| ------------- | -------------- | ---------------------- | ------------------------------------------------------------- |
| `+0x00`       | u32            | type_count             | Number of drawing types                                       |
| `+0x04`       | u8[type_count] | types                  | Cell types, see Cell Types; `2` means the cell holds a skill group |
| `types+0x00`  | u16            | group_no               | `skillgroup.bss` group when `types` holds `2`                 |
| `types+0x02`  | u8             | unknown_after_group_no | `0` on every cell of every checked client, see Developer Sheets |
| `types+0x03`  | u8             | subgroup               | The tab band of the cell's row, set on every cell; see Tabs   |

### Class Tabs (variable: 9 bytes + tabs)

| Offset  | Type           | Field      | Notes                                |
| ------- | -------------- | ---------- | ------------------------------------ |
| `+0x00` | u8             | class_type | Same classes as the grids            |
| `+0x01` | u64            | tab_count  | `4` for every combat class; `1` to `4` in awakening |
| `+0x09` | Tab[tab_count] | tabs       | See Tab                              |

### Tab (5 bytes)

| Offset  | Type | Field        | Notes                                      |
| ------- | ---- | ------------ | ------------------------------------------ |
| `+0x00` | u32  | string_index | String table index of the tab name key     |
| `+0x04` | u8   | subgroup     | The `subgroup` the tab names               |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries |

## Layout 3

The file has no class table: the tabs end where the string table starts.

### File Layout

| Offset              | Type                        | Field              | Notes                                         |
| ------------------- | --------------------------- | ------------------ | --------------------------------------------- |
| `+0x00`             | char[4]                     | magic              | `PABR`                                        |
| `+0x04`             | u32                         | class_count        | Number of class grids                         |
| `+0x08`             | Class Grid[class_count]     | grids              | One per class, see Class Grid                 |
| `grids+0x00`        | u32                         | tab_class_count    | Number of tab entries, equal to `class_count` |
| `grids+0x04`        | Class Tabs[tab_class_count] | tabs               | One per class, see Class Tabs                 |
| `tabs+0x00`         | String Table                | string_table       | Tab name keys                                 |
| `string_table+0x00` | u32                         | string_table_start | Where `tabs` ends                             |
| `string_table+0x04` | u32                         | zero               | Always `0`                                    |

## Layout 2

One tab list serves every class, and a cell has one drawing type.

### File Layout

| Offset              | Type                    | Field              | Notes                                             |
| ------------------- | ----------------------- | ------------------ | ------------------------------------------------- |
| `+0x00`             | char[4]                 | magic              | `PABR`                                            |
| `+0x04`             | u32                     | class_count        | Number of class grids                             |
| `+0x08`             | Class Grid[class_count] | grids              | One per class, see Class Grid                     |
| `grids+0x00`        | u32                     | tab_count          | `3` in the combat file, `1` in the other two      |
| `grids+0x04`        | Tab[tab_count]          | tabs               | The tabs of every class, see Tab                  |
| `tabs+0x00`         | String Table            | string_table       | Tab name keys                                     |
| `string_table+0x00` | u32                     | string_table_start | Where `tabs` ends                                 |
| `string_table+0x04` | u32                     | zero               | Always `0`                                        |

### Cell (6 bytes)

| Offset  | Type | Field                  | Notes                                             |
| ------- | ---- | ---------------------- | ------------------------------------------------- |
| `+0x00` | u8   | cell_type              | See Cell Types                                    |
| `+0x01` | u16  | group_no               | `skillgroup.bss` group when `cell_type` is `2`    |
| `+0x03` | u8   | unknown_after_group_no | `0` on every cell (client 1348)                   |
| `+0x04` | u8   | subgroup               | The tab band of the cell's row, set on every cell |
| `+0x05` | u8   | unknown_05             | `0` on every cell (client 1348)                   |

## Layout 1

The file has no tabs, and its string table is empty.

### File Layout

| Offset              | Type                    | Field              | Notes                         |
| ------------------- | ----------------------- | ------------------ | ----------------------------- |
| `+0x00`             | char[4]                 | magic              | `PABR`                        |
| `+0x04`             | u32                     | class_count        | Number of class grids         |
| `+0x08`             | Class Grid[class_count] | grids              | One per class, see Class Grid |
| `grids+0x00`        | String Table            | string_table       | Empty                         |
| `string_table+0x00` | u32                     | string_table_start | Where `grids` ends            |
| `string_table+0x04` | u32                     | zero               | Always `0`                    |

### Cell (3 bytes)

| Offset  | Type | Field     | Notes                                          |
| ------- | ---- | --------- | ---------------------------------------------- |
| `+0x00` | u8   | cell_type | See Cell Types                                 |
| `+0x01` | u16  | group_no  | `skillgroup.bss` group when `cell_type` is `2` |

## Cell Types

The client enum is `__eSkillGroupCellType_*`. Its values are not in any Lua
file (the client defines them), but the skill window script
(`luacscript/x64/window/skill/panel_window_skillgroup_all_1.luac`) draws
every type from `3` up with the line sprite `type - 2`, and those sprites
(`Combine_Etc_Skill_LineA_01` to `_11` in `Combine_Etc_Skill_01.dds`) are
box-drawing pieces. The enum names follow a 3 by 3 grid of left, centre,
right and top, middle, bottom.

| Value | Enum         | Draws | Combat cells |
| ----- | ------------ | ----- | ------------ |
| 0     | `Undefined`  |       | 0            |
| 1     | `Blank`      | Nothing | 21,363     |
| 2     | `SkillGroup` | A skill group | 2,546 |
| 3     | `LT`         | ┌     | 0            |
| 4     | `CT`         | ┬     | 449          |
| 5     | `RT`         | ┐     | 61           |
| 6     | `LM`         | ├     | 80           |
| 7     | `CM`         | ┼     | 5            |
| 8     | `RM`         | ┤     | 0            |
| 9     | `LB`         | └     | 408          |
| 10    | `CB`         | ┴     | 4            |
| 11    | `RB`         | ┘     | 3            |
| 12    | `Hori`       | ─     | 4,013        |
| 13    | `Vert`       | │     | 590          |

`CT` and `RT` are the two names the script never uses; they are placed by
the grid naming. The script adds one extra vertical piece for `LM`, `CM`,
`RM`, `LB`, `CB`, `RB` and `Vert`, exactly the pieces whose line reaches the
top edge of the cell. `TypeCount` (14) ends the enum.

All 2,091 combat and 788 awakening groups placed on a grid are in
`skillgroup.bss`.

## Tabs

Each tab names a `subgroup` by a string table index. Every `subgroup` a
class's cells use is one of its tabs. The string is a `GAME` sheet key, so
the English tab name is LOC type `37` with the key's
[`stringtable.bss`](stringtable_bss.md) hash and `str_id2 = 1`:

| Key                              | English (LOC)                                   |
| -------------------------------- | ----------------------------------------------- |
| `LUA_SKILLTREE_PANEL_NAME0`      | Main Skills                                     |
| `LUA_SKILLTREE_PANEL_NAME3`      | Secondary Skills                                |
| `LUA_SKILLTREE_PANEL_NAME1`      | Passives                                        |
| `LUA_SKILLTREE_PANEL_NAME6`      | Ascension Skill                                 |
| `LUA_SKILLTREE_PANEL_NAME5`      | Selected Skills                                 |
| `LUA_SKILLTREE_PANEL_PJKD_NAME`  | Fighting Buddha Skills                          |
| `LUA_SKILLTREE_PANEL_PNYW_NAME`  | Flow Skills                                     |
| `LUA_SKILLTREE_PANEL_PQW_NAME`   | Dragonblood Skills - "Bloodbearer of the Skysoaring Dragon" |
| `LUA_SKILLTREE_PANEL_PQW_NAME2`  | Hexeblood Skills - "Bloodbearer of the Landroving Witch" |
| `LUA_SKILLTREE_PANEL_PDKL_NAME`  | Champion of the Holy Covenant                   |
| `LUA_SKILLTREE_PANEL_PDKL_NAME2` | Avatar of Condemnation                          |

The combat window uses the first four for every class, in the same order.
In the awakening window 27 classes have Main Skills and Selected Skills.
Wukong (3), Scholar (6), Drakania (7) and Seraph (32) add or swap in
class-specific tabs. Shai (17) has only Main Skills: her awakening is the
Sol talents, not an awakening weapon. Agent (35) has a grid and tabs but no
skill cells; Agent has no awakening weapon yet (2026-09-28).

In game the two windows are the Main and Awakening tabs of the skill
window, and each tab lists its sections by `subgroup` number, not in the
order of the tab entries. Checked 2026-09-29:

- Wizard (28), Main: Main Skills, Secondary Skills, Passives. Awakening:
  Main Skills, Selected Skills.
- Scholar (6), Awakening: Main Skills, Flow Skills, Selected Skills, with
  the skills the file places under each.
- Drakania (7), Awakening: Main Skills, Hexeblood Skills, Dragonblood
  Skills, Selected Skills. The tab entries run Main Skills (subgroup `0`),
  Dragonblood (`2`), Hexeblood (`1`), Selected Skills (`3`), so the window
  sorts by `subgroup`. The two blood tabs are separate skill groups: both
  have Tip of the Scale, Spiteful Soul, Sundering Roar, Crackling Flame,
  Savage Decree, Storm Piercer and Tectonic Slam; Hexeblood adds Extinction,
  Flow: Concealed Claw, Flow: Obliterate and Storm Maul; Dragonblood adds
  Flow: Cloud's Strife, Aerial Burst and Doombringer.

The window no longer draws the tree: each section is a list of skill cards
in three columns, and those are the developer sheet's columns `0`, `3` and
`6` (sheet columns A, D and G; the two columns between them hold the tree
lines). A cell's card column is `column * 3 // width` (`0` left, `1` middle,
`2` right). On client 3474 the combat skill cells sit in columns `0`, `3` and
`6` 922, 581 and 1,107 times, the awakening ones 283, 282 and 223 times, and
no skill cell sits in another column. Earlier versions of this doc read the
cells row by row and split the grid height into thirds; that rule gives the
same card column for all 3,398 skill cells, because a column-by-column index
divided by the width falls in the same third.

`subgroup` is the same on all 8 cells of a sheet row (3,278 combat and 944
awakening rows on client 3474, none mixed), so it marks horizontal tab bands
of the sheet, and blank and line cells carry it too.

Drakania's Awakening grid has 38 rows (checked 2026-09-29). Main Skills
shows Burning Resolve, Fate Beckons and Trion Training (column `0`) on the
left, Legacy, Flow: Dragon Flight and Impale (column `3`) in the middle and
Elvia: Edict Unbound (column `6`) on the right. Over all four sections the
three columns hold 13, 11 and 10 skills in game, exactly the file's skill
cells per column. Inside a column the cards follow the cells top to bottom.
Hexeblood's middle column has an empty card slot after Extinction, probably
an empty grid cell between Extinction and Storm Piercer.

Elvia: Edict Unbound is usable only while the 10-minute Elvia weapon buff
from the Elvia realm is active, so the grid lists temporary skills too.

The Ascension Skill section holds skills that equipped items grant, the
same three on all 32 classes, each ranked PRI to PEN with the item's
enhancement level:

| Skill               | Item                      |
| ------------------- | ------------------------- |
| Blessing of Taebaek | Taebaek's Belt (`12282`)  |
| Blessing of Asadal  | Asadal Necklace (`11688`) |
| Fury of Asadal      | Asadal Belt (`12285`)     |

The skill window script tests `LUA_SKILLTREE_PANEL_NAME6` next to
`_isActiveItemGroup` and `PaGlobalFunc_SkillGroup_All_IsActiveItemSkill`,
and the section did not show on my Wizard, so it most likely appears only
while one of the items is equipped. Taebaek's Belt: see the GrumpyG guide
(grumpygreen.cricket/taebaeks-belt).

## Developer Sheets

The version 1784 server datasheets include the sheets the files are built
from, under `DataSheet/skilldatasheet/uiskilltree/`:
`ui_tree_awakening_weaponskill.xlsm` is the source of its
`ui_skillgroup_awakening.bss`, and `ui_tree_main_weaponskillNew.xlsm` and
`ui_tree_main_weaponskill2.xlsm` are older combat versions. Each class is a
grid sheet with no column headers: `END` in the first row and in column A
mark the grid's edges ("END marks the limit of the data, so it must be
written at the end of the first column and the end of the first row", a note
in `uiguildskilltreelayout.xlsm`), column I lists the tab keys, and a cell
holds a group number or a comma-separated list of line characters. A
trailing comma (`─,─,`) compiles to an extra type `1`. Read column by
column, the awakening sheet matches the 1784 file on 6,383 of 6,384 cells
(type list and group number); the one miss is Shai, whose sheet ends a row
early.

`unknown_after_group_no` has no source in the sheets, and the client's own
sheet reader never sets it (checked in the game code of client 1784). The 2016
client read these sheets into `ge::UISkillTreeLayout_CellValue` (u8
`_cellType`, u8 `_arrowType`, u16 `_skillNo`), whose arrow byte came from
`↑ ↓ ← →` in a cell. No current sheet holds an arrow and the 1784 cell shape
differs, so `_arrowType` stays a candidate for the byte, not a name.

## Root Skill Groups

`root_skill_group_nos` holds one skill group per class type: in the combat
file the class's Succession skill (Warrior `596`, skill 4062 "전승 : 워리어의
투지", Succession: Warrior's Spirit. Woosa and Maegu hold their Predominance
and Transcendence skills), in the awakening file its Awakening skill (Warrior
`563`, skill 1712 "각성 : 고옌의 대검", Awakening: Goyen's Greatsword). Each is
a `skillgroup.bss` group with one rank, and none is placed on the grid. The
client Lua reads both tables, checked in the game code of client 1784:

| File                          | Lua function                                          |
| ----------------------------- | ----------------------------------------------------- |
| `ui_skillgroup_combat.bss`    | `ToClient_getSuccessionRootSkillGroupNo(classType)`   |
| `ui_skillgroup_awakening.bss` | `ToClient_getAwakenRootSkillGroupNo(classType)`       |

The number is cell A2 of the class's developer sheet. The compiler moves it
into the table and writes a Blank cell in its place (24 of 24 classes in the
awakening sheet, 21 of 21 in each older combat sheet). On client 1784 each
file has 21 of the 101 slots filled, on client 3561 26. The table of
`ui_skillgroup_succession.bss` is all `0`.

## Notes

- The grid and cell layout comes from bdo-data-extractor, which keeps the
  tab directory and class table as an opaque footer. Both are decoded here
  and walk exactly to the string table on all three files.
- The tab pairs read `u32 string_index` then `u8 subgroup`. In the combat
  window the two are equal for every tab, so only the awakening window (for
  example Scholar: strings `0`, `3`, `1` for subgroups `0`, `1`, `2`) shows
  the order. The game sorts the sections by `subgroup` (Drakania, see Tabs).
- The handler keeps each class's root group on the record as
  `root_skill_group_no`, without a column.
- Nothing in the file names its layout. The parser reads it with the first
  layout, in client order, that ends where the string table starts.

## Open Questions

### What the Byte After the Group Number Holds

`unknown_after_group_no` is `0` on every cell of every client from 1348 to
3561, and neither the developer sheets nor the client's sheet reader fills it.
