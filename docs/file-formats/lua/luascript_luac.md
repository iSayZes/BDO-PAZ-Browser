# `*.luac` Lua Script Format

## Purpose

Every `.luac` file is one client UI script compiled to standard Lua 5.1
bytecode: a 12-byte header, then the main function, which holds its
constants and its nested functions. On client 3473, 3,073 of them ship. The
main function's `source` is the script's path on the developers' machine
(`@d:/bdo/pc_alpha/dev/ui_data\script\window\exchange\panel_window_barterinfosearch_2.lua`),
so every script names its UI folder. `tools/unluac/unluac.jar` decompiles
them back to Lua source.

A script that a table doc relies on gets its own doc in this folder, written
when a table task reads it: what the script calls in client data and which
table fields those calls read (see Script Docs). This doc covers the bytes
every script shares.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                                            | Bytes   | Records                                                 | Row bytes               |
| ------ | -------------- | --------------------------------------------------------------- | ------- | ------------------------------------------------------- | ----------------------- |
| 1      | 504 and later  | `luacscript/ui_data/x64/widget/tooltip/panel_tooltip_item.luac` | 163,718 | 1,461 Constant, 543 Local, 64 Upvalue Name, 31 Function | 1 to 67, 26 on average  |
| 1      | 435 and later  | `luacscript/x64/widget/tooltip/panel_tooltip_item.luac`         | 241,902 | 41 Function, 2,128 Constant, 836 Local, 88 Upvalue Name | 1 to 70, 27 on average  |
| 1      | 1203 and later | `panel_window_barterinfosearch_2.luac`                          | 51,932  | 47 Function, 807 Constant, 224 Local                    | 1 to 82, 27 on average  |
| 1      | 1327 and later | `panel_window_inventory_all_4.luac`                             | 82,294  | 53 Function, 1,246 Constant, 219 Local, 6 Upvalue Name  | 1 to 81, 29 on average  |
| 1      | 2513 and later | `panel_window_villagesiegemenu_all_1.luac`                      | 86,073  | 29 Function, 1,134 Constant, 371 Local                  | 1 to 102, 27 on average |

| Layout | File                                                            | Known              | Unknown    |
| ------ | --------------------------------------------------------------- | ------------------ | ---------- |
| 1      | `luacscript/ui_data/x64/widget/tooltip/panel_tooltip_item.luac` | 163,718 B (100.0%) | 0 B (0.0%) |
| 1      | `luacscript/x64/widget/tooltip/panel_tooltip_item.luac`         | 241,902 B (100.0%) | 0 B (0.0%) |
| 1      | `panel_window_barterinfosearch_2.luac`                          | 51,932 B (100.0%)  | 0 B (0.0%) |
| 1      | `panel_window_inventory_all_4.luac`                             | 82,294 B (100.0%)  | 0 B (0.0%) |
| 1      | `panel_window_villagesiegemenu_all_1.luac`                      | 86,073 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `02bd33fa3a40`  |
| 3561   | Layout 1 | `02bd33fa3a40`  |
| 3537   | Layout 1 | `02bd33fa3a40`  |
| 3483   | Layout 1 | `02bd33fa3a40`  |
| 3482   | Layout 1 | `02bd33fa3a40`  |
| 3474   | Layout 1 | `02bd33fa3a40`  |
| 3473   | Layout 1 | `02bd33fa3a40`  |
| 3464   | Layout 1 | `02bd33fa3a40`  |
| 3458   | Layout 1 | `02bd33fa3a40`  |
| 3454   | Layout 1 | `02bd33fa3a40`  |
| 3444   | Layout 1 | `02bd33fa3a40`  |
| 3435   | Layout 1 | `02bd33fa3a40`  |
| 3426   | Layout 1 | `02bd33fa3a40`  |
| 3418   | Layout 1 | `02bd33fa3a40`  |
| 3412   | Layout 1 | `02bd33fa3a40`  |
| 3402   | Layout 1 | `02bd33fa3a40`  |
| 3396   | Layout 1 | `02bd33fa3a40`  |
| 3387   | Layout 1 | `02bd33fa3a40`  |
| 3381   | Layout 1 | `02bd33fa3a40`  |
| 3373   | Layout 1 | `02bd33fa3a40`  |
| 3364   | Layout 1 | `02bd33fa3a40`  |
| 3356   | Layout 1 | `02bd33fa3a40`  |
| 3349   | Layout 1 | `02bd33fa3a40`  |
| 3342   | Layout 1 | `02bd33fa3a40`  |
| 3335   | Layout 1 | `02bd33fa3a40`  |
| 3326   | Layout 1 | `02bd33fa3a40`  |
| 3321   | Layout 1 | `02bd33fa3a40`  |
| 3314   | Layout 1 | `02bd33fa3a40`  |
| 3303   | Layout 1 | `02bd33fa3a40`  |
| 3302   | Layout 1 | `02bd33fa3a40`  |
| 3293   | Layout 1 | `02bd33fa3a40`  |
| 3283   | Layout 1 | `02bd33fa3a40`  |
| 3275   | Layout 1 | `02bd33fa3a40`  |
| 3267   | Layout 1 | `02bd33fa3a40`  |
| 3258   | Layout 1 | `02bd33fa3a40`  |
| 3251   | Layout 1 | `02bd33fa3a40`  |
| 3242   | Layout 1 | `02bd33fa3a40`  |
| 3235   | Layout 1 | `02bd33fa3a40`  |
| 3229   | Layout 1 | `02bd33fa3a40`  |
| 3212   | Layout 1 | `02bd33fa3a40`  |
| 3203   | Layout 1 | `02bd33fa3a40`  |
| 3193   | Layout 1 | `02bd33fa3a40`  |
| 3186   | Layout 1 | `02bd33fa3a40`  |
| 3177   | Layout 1 | `02bd33fa3a40`  |
| 3169   | Layout 1 | `02bd33fa3a40`  |
| 3158   | Layout 1 | `02bd33fa3a40`  |
| 3151   | Layout 1 | `02bd33fa3a40`  |
| 3144   | Layout 1 | `02bd33fa3a40`  |
| 3133   | Layout 1 | `02bd33fa3a40`  |
| 3125   | Layout 1 | `02bd33fa3a40`  |
| 3118   | Layout 1 | `02bd33fa3a40`  |
| 3111   | Layout 1 | `02bd33fa3a40`  |
| 3103   | Layout 1 | `02bd33fa3a40`  |
| 3095   | Layout 1 | `02bd33fa3a40`  |
| 3086   | Layout 1 | `02bd33fa3a40`  |
| 3072   | Layout 1 | `02bd33fa3a40`  |
| 3062   | Layout 1 | `02bd33fa3a40`  |
| 3052   | Layout 1 | `02bd33fa3a40`  |
| 3045   | Layout 1 | `02bd33fa3a40`  |
| 3037   | Layout 1 | `02bd33fa3a40`  |
| 3030   | Layout 1 | `02bd33fa3a40`  |
| 3021   | Layout 1 | `02bd33fa3a40`  |
| 3012   | Layout 1 | `02bd33fa3a40`  |
| 3002   | Layout 1 | `02bd33fa3a40`  |
| 2995   | Layout 1 | `02bd33fa3a40`  |
| 2987   | Layout 1 | `02bd33fa3a40`  |
| 2978   | Layout 1 | `02bd33fa3a40`  |
| 2970   | Layout 1 | `02bd33fa3a40`  |
| 2959   | Layout 1 | `02bd33fa3a40`  |
| 2951   | Layout 1 | `02bd33fa3a40`  |
| 2942   | Layout 1 | `02bd33fa3a40`  |
| 2935   | Layout 1 | `02bd33fa3a40`  |
| 2932   | Layout 1 | `02bd33fa3a40`  |
| 2923   | Layout 1 | `02bd33fa3a40`  |
| 2919   | Layout 1 | `02bd33fa3a40`  |
| 2907   | Layout 1 | `02bd33fa3a40`  |
| 2900   | Layout 1 | `02bd33fa3a40`  |
| 2891   | Layout 1 | `02bd33fa3a40`  |
| 2882   | Layout 1 | `02bd33fa3a40`  |
| 2872   | Layout 1 | `02bd33fa3a40`  |
| 2863   | Layout 1 | `02bd33fa3a40`  |
| 2855   | Layout 1 | `02bd33fa3a40`  |
| 2849   | Layout 1 | `02bd33fa3a40`  |
| 2844   | Layout 1 | `02bd33fa3a40`  |
| 2834   | Layout 1 | `02bd33fa3a40`  |
| 2825   | Layout 1 | `02bd33fa3a40`  |
| 2819   | Layout 1 | `02bd33fa3a40`  |
| 2811   | Layout 1 | `02bd33fa3a40`  |
| 2803   | Layout 1 | `02bd33fa3a40`  |
| 2794   | Layout 1 | `02bd33fa3a40`  |
| 2783   | Layout 1 | `02bd33fa3a40`  |
| 2774   | Layout 1 | `02bd33fa3a40`  |
| 2765   | Layout 1 | `02bd33fa3a40`  |
| 2756   | Layout 1 | `02bd33fa3a40`  |
| 2750   | Layout 1 | `02bd33fa3a40`  |
| 2743   | Layout 1 | `02bd33fa3a40`  |
| 2736   | Layout 1 | `02bd33fa3a40`  |
| 2726   | Layout 1 | `02bd33fa3a40`  |
| 2717   | Layout 1 | `02bd33fa3a40`  |
| 2709   | Layout 1 | `02bd33fa3a40`  |
| 2703   | Layout 1 | `02bd33fa3a40`  |
| 2695   | Layout 1 | `02bd33fa3a40`  |
| 2684   | Layout 1 | `02bd33fa3a40`  |
| 2672   | Layout 1 | `02bd33fa3a40`  |
| 2665   | Layout 1 | `02bd33fa3a40`  |
| 2657   | Layout 1 | `02bd33fa3a40`  |
| 2649   | Layout 1 | `02bd33fa3a40`  |
| 2644   | Layout 1 | `02bd33fa3a40`  |
| 2637   | Layout 1 | `02bd33fa3a40`  |
| 2629   | Layout 1 | `02bd33fa3a40`  |
| 2619   | Layout 1 | `02bd33fa3a40`  |
| 2612   | Layout 1 | `02bd33fa3a40`  |
| 2606   | Layout 1 | `02bd33fa3a40`  |
| 2602   | Layout 1 | `02bd33fa3a40`  |
| 2601   | Layout 1 | `02bd33fa3a40`  |
| 2592   | Layout 1 | `02bd33fa3a40`  |
| 2583   | Layout 1 | `02bd33fa3a40`  |
| 2575   | Layout 1 | `02bd33fa3a40`  |
| 2567   | Layout 1 | `02bd33fa3a40`  |
| 2560   | Layout 1 | `02bd33fa3a40`  |
| 2553   | Layout 1 | `02bd33fa3a40`  |
| 2545   | Layout 1 | `02bd33fa3a40`  |
| 2538   | Layout 1 | `02bd33fa3a40`  |
| 2529   | Layout 1 | `02bd33fa3a40`  |
| 2519   | Layout 1 | `02bd33fa3a40`  |
| 2513   | Layout 1 | `02bd33fa3a40`  |
| 2510   | Layout 1 | `02bd33fa3a40`  |
| 2507   | Layout 1 | `02bd33fa3a40`  |
| 2503   | Layout 1 | `02bd33fa3a40`  |
| 2498   | Layout 1 | `02bd33fa3a40`  |
| 2492   | Layout 1 | `02bd33fa3a40`  |
| 2487   | Layout 1 | `02bd33fa3a40`  |
| 2480   | Layout 1 | `02bd33fa3a40`  |
| 2474   | Layout 1 | `02bd33fa3a40`  |
| 2468   | Layout 1 | `02bd33fa3a40`  |
| 2460   | Layout 1 | `02bd33fa3a40`  |
| 2453   | Layout 1 | `02bd33fa3a40`  |
| 2444   | Layout 1 | `02bd33fa3a40`  |
| 2438   | Layout 1 | `02bd33fa3a40`  |
| 2434   | Layout 1 | `02bd33fa3a40`  |
| 2429   | Layout 1 | `02bd33fa3a40`  |
| 2421   | Layout 1 | `02bd33fa3a40`  |
| 2414   | Layout 1 | `02bd33fa3a40`  |
| 2407   | Layout 1 | `02bd33fa3a40`  |
| 2401   | Layout 1 | `02bd33fa3a40`  |
| 2397   | Layout 1 | `02bd33fa3a40`  |
| 2393   | Layout 1 | `02bd33fa3a40`  |
| 2384   | Layout 1 | `02bd33fa3a40`  |
| 2378   | Layout 1 | `02bd33fa3a40`  |
| 2372   | Layout 1 | `02bd33fa3a40`  |
| 2358   | Layout 1 | `02bd33fa3a40`  |
| 2352   | Layout 1 | `02bd33fa3a40`  |
| 2347   | Layout 1 | `02bd33fa3a40`  |
| 2343   | Layout 1 | `02bd33fa3a40`  |
| 2335   | Layout 1 | `02bd33fa3a40`  |
| 2327   | Layout 1 | `02bd33fa3a40`  |
| 2324   | Layout 1 | `02bd33fa3a40`  |
| 2319   | Layout 1 | `02bd33fa3a40`  |
| 2313   | Layout 1 | `02bd33fa3a40`  |
| 2308   | Layout 1 | `02bd33fa3a40`  |
| 2302   | Layout 1 | `02bd33fa3a40`  |
| 2295   | Layout 1 | `02bd33fa3a40`  |
| 2290   | Layout 1 | `02bd33fa3a40`  |
| 2284   | Layout 1 | `02bd33fa3a40`  |
| 2276   | Layout 1 | `02bd33fa3a40`  |
| 2269   | Layout 1 | `02bd33fa3a40`  |
| 2259   | Layout 1 | `02bd33fa3a40`  |
| 2250   | Layout 1 | `02bd33fa3a40`  |
| 2243   | Layout 1 | `02bd33fa3a40`  |
| 2235   | Layout 1 | `02bd33fa3a40`  |
| 2229   | Layout 1 | `02bd33fa3a40`  |
| 2224   | Layout 1 | `02bd33fa3a40`  |
| 2218   | Layout 1 | `02bd33fa3a40`  |
| 2215   | Layout 1 | `02bd33fa3a40`  |
| 2207   | Layout 1 | `02bd33fa3a40`  |
| 2203   | Layout 1 | `02bd33fa3a40`  |
| 2196   | Layout 1 | `02bd33fa3a40`  |
| 2192   | Layout 1 | `02bd33fa3a40`  |
| 2189   | Layout 1 | `02bd33fa3a40`  |
| 2183   | Layout 1 | `02bd33fa3a40`  |
| 2179   | Layout 1 | `02bd33fa3a40`  |
| 2171   | Layout 1 | `02bd33fa3a40`  |
| 2163   | Layout 1 | `02bd33fa3a40`  |
| 2156   | Layout 1 | `02bd33fa3a40`  |
| 2151   | Layout 1 | `02bd33fa3a40`  |
| 2147   | Layout 1 | `02bd33fa3a40`  |
| 2142   | Layout 1 | `02bd33fa3a40`  |
| 2138   | Layout 1 | `02bd33fa3a40`  |
| 2134   | Layout 1 | `02bd33fa3a40`  |
| 2130   | Layout 1 | `02bd33fa3a40`  |
| 2122   | Layout 1 | `02bd33fa3a40`  |
| 2107   | Layout 1 | `02bd33fa3a40`  |
| 2098   | Layout 1 | `02bd33fa3a40`  |
| 2089   | Layout 1 | `02bd33fa3a40`  |
| 2081   | Layout 1 | `02bd33fa3a40`  |
| 2073   | Layout 1 | `02bd33fa3a40`  |
| 2067   | Layout 1 | `02bd33fa3a40`  |
| 2063   | Layout 1 | `02bd33fa3a40`  |
| 2059   | Layout 1 | `02bd33fa3a40`  |
| 2052   | Layout 1 | `02bd33fa3a40`  |
| 2044   | Layout 1 | `02bd33fa3a40`  |
| 2039   | Layout 1 | `02bd33fa3a40`  |
| 2032   | Layout 1 | `02bd33fa3a40`  |
| 2025   | Layout 1 | `02bd33fa3a40`  |
| 2011   | Layout 1 | `02bd33fa3a40`  |
| 2005   | Layout 1 | `02bd33fa3a40`  |
| 2000   | Layout 1 | `02bd33fa3a40`  |
| 1996   | Layout 1 | `02bd33fa3a40`  |
| 1991   | Layout 1 | `02bd33fa3a40`  |
| 1985   | Layout 1 | `02bd33fa3a40`  |
| 1980   | Layout 1 | `02bd33fa3a40`  |
| 1969   | Layout 1 | `02bd33fa3a40`  |
| 1964   | Layout 1 | `02bd33fa3a40`  |
| 1958   | Layout 1 | `02bd33fa3a40`  |
| 1950   | Layout 1 | `02bd33fa3a40`  |
| 1945   | Layout 1 | `02bd33fa3a40`  |
| 1937   | Layout 1 | `02bd33fa3a40`  |
| 1933   | Layout 1 | `02bd33fa3a40`  |
| 1927   | Layout 1 | `02bd33fa3a40`  |
| 1921   | Layout 1 | `02bd33fa3a40`  |
| 1914   | Layout 1 | `02bd33fa3a40`  |
| 1908   | Layout 1 | `02bd33fa3a40`  |
| 1897   | Layout 1 | `02bd33fa3a40`  |
| 1892   | Layout 1 | `02bd33fa3a40`  |
| 1886   | Layout 1 | `02bd33fa3a40`  |
| 1881   | Layout 1 | `02bd33fa3a40`  |
| 1871   | Layout 1 | `02bd33fa3a40`  |
| 1866   | Layout 1 | `02bd33fa3a40`  |
| 1862   | Layout 1 | `02bd33fa3a40`  |
| 1854   | Layout 1 | `02bd33fa3a40`  |
| 1846   | Layout 1 | `02bd33fa3a40`  |
| 1838   | Layout 1 | `02bd33fa3a40`  |
| 1832   | Layout 1 | `02bd33fa3a40`  |
| 1826   | Layout 1 | `02bd33fa3a40`  |
| 1822   | Layout 1 | `02bd33fa3a40`  |
| 1818   | Layout 1 | `02bd33fa3a40`  |
| 1804   | Layout 1 | `02bd33fa3a40`  |
| 1794   | Layout 1 | `02bd33fa3a40`  |
| 1790   | Layout 1 | `02bd33fa3a40`  |
| 1784   | Layout 1 | `02bd33fa3a40`  |
| 1774   | Layout 1 | `02bd33fa3a40`  |
| 1771   | Layout 1 | `02bd33fa3a40`  |
| 1762   | Layout 1 | `02bd33fa3a40`  |
| 1759   | Layout 1 | `02bd33fa3a40`  |
| 1754   | Layout 1 | `02bd33fa3a40`  |
| 1749   | Layout 1 | `02bd33fa3a40`  |
| 1743   | Layout 1 | `02bd33fa3a40`  |
| 1737   | Layout 1 | `02bd33fa3a40`  |
| 1731   | Layout 1 | `02bd33fa3a40`  |
| 1725   | Layout 1 | `02bd33fa3a40`  |
| 1717   | Layout 1 | `02bd33fa3a40`  |
| 1710   | Layout 1 | `02bd33fa3a40`  |
| 1704   | Layout 1 | `02bd33fa3a40`  |
| 1698   | Layout 1 | `02bd33fa3a40`  |
| 1690   | Layout 1 | `02bd33fa3a40`  |
| 1685   | Layout 1 | `02bd33fa3a40`  |
| 1680   | Layout 1 | `02bd33fa3a40`  |
| 1674   | Layout 1 | `02bd33fa3a40`  |
| 1668   | Layout 1 | `02bd33fa3a40`  |
| 1659   | Layout 1 | `02bd33fa3a40`  |
| 1649   | Layout 1 | `02bd33fa3a40`  |
| 1642   | Layout 1 | `02bd33fa3a40`  |
| 1636   | Layout 1 | `02bd33fa3a40`  |
| 1628   | Layout 1 | `02bd33fa3a40`  |
| 1622   | Layout 1 | `02bd33fa3a40`  |
| 1614   | Layout 1 | `02bd33fa3a40`  |
| 1608   | Layout 1 | `02bd33fa3a40`  |
| 1602   | Layout 1 | `02bd33fa3a40`  |
| 1598   | Layout 1 | `02bd33fa3a40`  |
| 1594   | Layout 1 | `02bd33fa3a40`  |
| 1590   | Layout 1 | `02bd33fa3a40`  |
| 1587   | Layout 1 | `02bd33fa3a40`  |
| 1584   | Layout 1 | `02bd33fa3a40`  |
| 1579   | Layout 1 | `02bd33fa3a40`  |
| 1572   | Layout 1 | `02bd33fa3a40`  |
| 1565   | Layout 1 | `02bd33fa3a40`  |
| 1559   | Layout 1 | `02bd33fa3a40`  |
| 1554   | Layout 1 | `02bd33fa3a40`  |
| 1547   | Layout 1 | `02bd33fa3a40`  |
| 1537   | Layout 1 | `02bd33fa3a40`  |
| 1529   | Layout 1 | `02bd33fa3a40`  |
| 1524   | Layout 1 | `02bd33fa3a40`  |
| 1519   | Layout 1 | `02bd33fa3a40`  |
| 1509   | Layout 1 | `02bd33fa3a40`  |
| 1506   | Layout 1 | `02bd33fa3a40`  |
| 1504   | Layout 1 | `02bd33fa3a40`  |
| 1500   | Layout 1 | `02bd33fa3a40`  |
| 1493   | Layout 1 | `02bd33fa3a40`  |
| 1489   | Layout 1 | `02bd33fa3a40`  |
| 1485   | Layout 1 | `02bd33fa3a40`  |
| 1481   | Layout 1 | `02bd33fa3a40`  |
| 1474   | Layout 1 | `02bd33fa3a40`  |
| 1466   | Layout 1 | `02bd33fa3a40`  |
| 1462   | Layout 1 | `02bd33fa3a40`  |
| 1459   | Layout 1 | `02bd33fa3a40`  |
| 1453   | Layout 1 | `02bd33fa3a40`  |
| 1450   | Layout 1 | `02bd33fa3a40`  |
| 1445   | Layout 1 | `02bd33fa3a40`  |
| 1439   | Layout 1 | `02bd33fa3a40`  |
| 1433   | Layout 1 | `02bd33fa3a40`  |
| 1430   | Layout 1 | `02bd33fa3a40`  |
| 1426   | Layout 1 | `02bd33fa3a40`  |
| 1421   | Layout 1 | `02bd33fa3a40`  |
| 1417   | Layout 1 | `02bd33fa3a40`  |
| 1416   | Layout 1 | `02bd33fa3a40`  |
| 1409   | Layout 1 | `02bd33fa3a40`  |
| 1405   | Layout 1 | `02bd33fa3a40`  |
| 1401   | Layout 1 | `02bd33fa3a40`  |
| 1396   | Layout 1 | `02bd33fa3a40`  |
| 1391   | Layout 1 | `02bd33fa3a40`  |
| 1390   | Layout 1 | `02bd33fa3a40`  |
| 1386   | Layout 1 | `02bd33fa3a40`  |
| 1381   | Layout 1 | `02bd33fa3a40`  |
| 1379   | Layout 1 | `02bd33fa3a40`  |
| 1372   | Layout 1 | `02bd33fa3a40`  |
| 1366   | Layout 1 | `02bd33fa3a40`  |
| 1364   | Layout 1 | `02bd33fa3a40`  |
| 1363   | Layout 1 | `02bd33fa3a40`  |
| 1360   | Layout 1 | `02bd33fa3a40`  |
| 1358   | Layout 1 | `02bd33fa3a40`  |
| 1355   | Layout 1 | `02bd33fa3a40`  |
| 1351   | Layout 1 | `02bd33fa3a40`  |
| 1348   | Layout 1 | `02bd33fa3a40`  |
| 1346   | Layout 1 | `02bd33fa3a40`  |
| 1341   | Layout 1 | `02bd33fa3a40`  |
| 1340   | Layout 1 | `02bd33fa3a40`  |
| 1338   | Layout 1 | `02bd33fa3a40`  |
| 1335   | Layout 1 | `02bd33fa3a40`  |
| 1333   | Layout 1 | `02bd33fa3a40`  |
| 1329   | Layout 1 | `02bd33fa3a40`  |
| 1327   | Layout 1 | `02bd33fa3a40`  |
| 1324   | Layout 1 | `02bd33fa3a40`  |
| 1321   | Layout 1 | `02bd33fa3a40`  |
| 1319   | Layout 1 | `02bd33fa3a40`  |
| 1318   | Layout 1 | `02bd33fa3a40`  |
| 1316   | Layout 1 | `02bd33fa3a40`  |
| 1313   | Layout 1 | `02bd33fa3a40`  |
| 1311   | Layout 1 | `02bd33fa3a40`  |
| 1309   | Layout 1 | `02bd33fa3a40`  |
| 1304   | Layout 1 | `02bd33fa3a40`  |
| 1292   | Layout 1 | `02bd33fa3a40`  |
| 1286   | Layout 1 | `02bd33fa3a40`  |
| 1280   | Layout 1 | `02bd33fa3a40`  |
| 1276   | Layout 1 | `02bd33fa3a40`  |
| 1267   | Layout 1 | `02bd33fa3a40`  |
| 1261   | Layout 1 | `02bd33fa3a40`  |
| 1256   | Layout 1 | `02bd33fa3a40`  |
| 1250   | Layout 1 | `02bd33fa3a40`  |
| 1246   | Layout 1 | `02bd33fa3a40`  |
| 1239   | Layout 1 | `02bd33fa3a40`  |
| 1230   | Layout 1 | `02bd33fa3a40`  |
| 1226   | Layout 1 | `02bd33fa3a40`  |
| 1220   | Layout 1 | `02bd33fa3a40`  |
| 1217   | Layout 1 | `02bd33fa3a40`  |
| 1211   | Layout 1 | `02bd33fa3a40`  |
| 1210   | Layout 1 | `02bd33fa3a40`  |
| 1208   | Layout 1 | `02bd33fa3a40`  |
| 1203   | Layout 1 | `02bd33fa3a40`  |
| 1197   | Layout 1 | `02bd33fa3a40`  |
| 1194   | Layout 1 | `02bd33fa3a40`  |
| 1192   | Layout 1 | `02bd33fa3a40`  |
| 1187   | Layout 1 | `02bd33fa3a40`  |
| 1183   | Layout 1 | `02bd33fa3a40`  |
| 1177   | Layout 1 | `02bd33fa3a40`  |
| 1173   | Layout 1 | `02bd33fa3a40`  |
| 1167   | Layout 1 | `02bd33fa3a40`  |
| 1164   | Layout 1 | `02bd33fa3a40`  |
| 1156   | Layout 1 | `02bd33fa3a40`  |
| 1149   | Layout 1 | `02bd33fa3a40`  |
| 1144   | Layout 1 | `02bd33fa3a40`  |
| 1137   | Layout 1 | `02bd33fa3a40`  |
| 1132   | Layout 1 | `02bd33fa3a40`  |
| 1127   | Layout 1 | `02bd33fa3a40`  |
| 1122   | Layout 1 | `02bd33fa3a40`  |
| 1118   | Layout 1 | `02bd33fa3a40`  |
| 1114   | Layout 1 | `02bd33fa3a40`  |
| 1109   | Layout 1 | `02bd33fa3a40`  |
| 1102   | Layout 1 | `02bd33fa3a40`  |
| 1096   | Layout 1 | `02bd33fa3a40`  |
| 1088   | Layout 1 | `02bd33fa3a40`  |
| 1081   | Layout 1 | `02bd33fa3a40`  |
| 1076   | Layout 1 | `02bd33fa3a40`  |
| 1069   | Layout 1 | `02bd33fa3a40`  |
| 1064   | Layout 1 | `02bd33fa3a40`  |
| 1058   | Layout 1 | `02bd33fa3a40`  |
| 1051   | Layout 1 | `02bd33fa3a40`  |
| 1044   | Layout 1 | `02bd33fa3a40`  |
| 1036   | Layout 1 | `02bd33fa3a40`  |
| 1026   | Layout 1 | `02bd33fa3a40`  |
| 1016   | Layout 1 | `02bd33fa3a40`  |
| 1009   | Layout 1 | `02bd33fa3a40`  |
| 1005   | Layout 1 | `02bd33fa3a40`  |
| 1000   | Layout 1 | `02bd33fa3a40`  |
| 998    | Layout 1 | `02bd33fa3a40`  |
| 990    | Layout 1 | `02bd33fa3a40`  |
| 979    | Layout 1 | `02bd33fa3a40`  |
| 972    | Layout 1 | `02bd33fa3a40`  |
| 963    | Layout 1 | `02bd33fa3a40`  |
| 955    | Layout 1 | `02bd33fa3a40`  |
| 946    | Layout 1 | `02bd33fa3a40`  |
| 938    | Layout 1 | `02bd33fa3a40`  |
| 927    | Layout 1 | `02bd33fa3a40`  |
| 911    | Layout 1 | `02bd33fa3a40`  |
| 904    | Layout 1 | `02bd33fa3a40`  |
| 899    | Layout 1 | `02bd33fa3a40`  |
| 894    | Layout 1 | `02bd33fa3a40`  |
| 885    | Layout 1 | `02bd33fa3a40`  |
| 879    | Layout 1 | `02bd33fa3a40`  |
| 872    | Layout 1 | `02bd33fa3a40`  |
| 864    | Layout 1 | `02bd33fa3a40`  |
| 855    | Layout 1 | `02bd33fa3a40`  |
| 853    | Layout 1 | `02bd33fa3a40`  |
| 845    | Layout 1 | `02bd33fa3a40`  |
| 837    | Layout 1 | `02bd33fa3a40`  |
| 829    | Layout 1 | `02bd33fa3a40`  |
| 822    | Layout 1 | `02bd33fa3a40`  |
| 814    | Layout 1 | `02bd33fa3a40`  |
| 805    | Layout 1 | `02bd33fa3a40`  |
| 794    | Layout 1 | `02bd33fa3a40`  |
| 787    | Layout 1 | `02bd33fa3a40`  |
| 780    | Layout 1 | `02bd33fa3a40`  |
| 771    | Layout 1 | `02bd33fa3a40`  |
| 760    | Layout 1 | `02bd33fa3a40`  |
| 748    | Layout 1 | `02bd33fa3a40`  |
| 741    | Layout 1 | `02bd33fa3a40`  |
| 736    | Layout 1 | `02bd33fa3a40`  |
| 731    | Layout 1 | `02bd33fa3a40`  |
| 723    | Layout 1 | `02bd33fa3a40`  |
| 711    | Layout 1 | `02bd33fa3a40`  |
| 707    | Layout 1 | `02bd33fa3a40`  |
| 697    | Layout 1 | `02bd33fa3a40`  |
| 689    | Layout 1 | `02bd33fa3a40`  |
| 683    | Layout 1 | `02bd33fa3a40`  |
| 678    | Layout 1 | `02bd33fa3a40`  |
| 670    | Layout 1 | `02bd33fa3a40`  |
| 661    | Layout 1 | `02bd33fa3a40`  |
| 656    | Layout 1 | `02bd33fa3a40`  |
| 652    | Layout 1 | `02bd33fa3a40`  |
| 643    | Layout 1 | `02bd33fa3a40`  |
| 637    | Layout 1 | `02bd33fa3a40`  |
| 630    | Layout 1 | `02bd33fa3a40`  |
| 627    | Layout 1 | `02bd33fa3a40`  |
| 621    | Layout 1 | `02bd33fa3a40`  |
| 617    | Layout 1 | `02bd33fa3a40`  |
| 615    | Layout 1 | `02bd33fa3a40`  |
| 606    | Layout 1 | `02bd33fa3a40`  |
| 599    | Layout 1 | `02bd33fa3a40`  |
| 592    | Layout 1 | `02bd33fa3a40`  |
| 586    | Layout 1 | `02bd33fa3a40`  |
| 577    | Layout 1 | `02bd33fa3a40`  |
| 569    | Layout 1 | `02bd33fa3a40`  |
| 561    | Layout 1 | `02bd33fa3a40`  |
| 554    | Layout 1 | `02bd33fa3a40`  |
| 542    | Layout 1 | `02bd33fa3a40`  |
| 532    | Layout 1 | `02bd33fa3a40`  |
| 531    | Layout 1 | `02bd33fa3a40`  |
| 526    | Layout 1 | `02bd33fa3a40`  |
| 521    | Layout 1 | `02bd33fa3a40`  |
| 517    | Layout 1 | `02bd33fa3a40`  |
| 510    | Layout 1 | `02bd33fa3a40`  |
| 508    | Layout 1 | `02bd33fa3a40`  |
| 504    | Layout 1 | `02bd33fa3a40`  |
| 497    | Layout 1 | `02bd33fa3a40`  |
| 491    | Layout 1 | `02bd33fa3a40`  |
| 485    | Layout 1 | `02bd33fa3a40`  |
| 478    | Layout 1 | `02bd33fa3a40`  |
| 472    | Layout 1 | `02bd33fa3a40`  |
| 466    | Layout 1 | `02bd33fa3a40`  |
| 457    | Layout 1 | `02bd33fa3a40`  |
| 452    | Layout 1 | `02bd33fa3a40`  |
| 449    | Layout 1 | `02bd33fa3a40`  |
| 435    | Layout 1 | `02bd33fa3a40`  |

<!-- versions:end -->

## Companion Files

None. A script calls into client data through `ToClient_*` functions and
wrapper objects; the script docs list those calls.

## Layout 1

### File Layout

| Offset  | Type     | Field            | Notes                                                        |
| ------- | -------- | ---------------- | ------------------------------------------------------------ |
| `+0x00` | char[4]  | signature        | `1B 4C 75 61`, ESC then `Lua`                                |
| `+0x04` | u8       | version          | `0x51`, Lua 5.1                                              |
| `+0x05` | u8       | format           | `0`, the official format                                     |
| `+0x06` | u8       | endianness       | `1`, little-endian                                           |
| `+0x07` | u8       | int_size         | `4`: counts and line numbers are 4 bytes                     |
| `+0x08` | u8       | size_t_size      | `8`: string lengths are 8 bytes, so strings read as `str8`   |
| `+0x09` | u8       | instruction_size | `4`                                                          |
| `+0x0A` | u8       | number_size      | `8`: numbers are `f64`                                       |
| `+0x0B` | u8       | is_integral      | `0`: numbers are floating point                              |
| `+0x0C` | Function | main             | The main chunk                                               |

### Function (variable: 44 bytes + source text, code, constants, functions, debug info)

| Offset                | Type                              | Field              | Notes                                                                   |
| --------------------- | --------------------------------- | ------------------ | ----------------------------------------------------------------------- |
| `+0x00`               | str8                              | source             | Count includes the closing `0` byte; the script path on `main`, count `0` (no text) on nested functions |
| `source+0x00`         | i32                               | line_defined       | Source line the function starts on; `0` on `main`                       |
| `source+0x04`         | i32                               | last_line_defined  | Source line it ends on; `0` on `main`                                   |
| `source+0x08`         | u8                                | upvalue_count      |                                                                         |
| `source+0x09`         | u8                                | param_count        |                                                                         |
| `source+0x0A`         | u8                                | is_vararg          | Flag bits; `main` has `2` (vararg)                                      |
| `source+0x0B`         | u8                                | max_stack_size     | Registers the function uses                                             |
| `source+0x0C`         | u32                               | code_count         |                                                                         |
| `source+0x10`         | u32[code_count]                   | code               | Lua 5.1 instructions, opcode in the low 6 bits                          |
| `code+0x00`           | u32                               | constant_count     |                                                                         |
| `code+0x04`           | Constant[constant_count]          | constants          | Strings here are the names of the globals, fields and `ToClient_*` functions it calls |
| `constants+0x00`      | u32                               | function_count     |                                                                         |
| `constants+0x04`      | Function[function_count]          | functions          | Nested functions, each the same structure                               |
| `functions+0x00`      | u32                               | line_info_count    | `code_count`, or `0` when debug info is stripped                        |
| `functions+0x04`      | i32[line_info_count]              | line_info          | Source line of each instruction                                         |
| `line_info+0x00`      | u32                               | local_count        |                                                                         |
| `line_info+0x04`      | Local[local_count]                | locals             |                                                                         |
| `locals+0x00`         | u32                               | upvalue_name_count |                                                                         |
| `locals+0x04`         | Upvalue Name[upvalue_name_count]  | upvalue_names      |                                                                         |

### Constant (variable: 1 byte + value)

| Offset                | Type             | Field         | Notes                                   |
| --------------------- | ---------------- | ------------- | --------------------------------------- |
| `+0x00`               | u8               | type          | `0` nil, `1` boolean, `3` number, `4` string |
| `+0x01`               | u8 if type = 1   | boolean_value | `0` false, `1` true                     |
| `boolean_value+0x00`  | f64 if type = 3  | number_value  |                                         |
| `number_value+0x00`   | str8 if type = 4 | string_value  | Count includes the closing `0` byte     |

### Local (variable: 16 bytes + name text)

| Offset        | Type | Field    | Notes                                     |
| ------------- | ---- | -------- | ----------------------------------------- |
| `+0x00`       | str8 | name     | Local variable name                       |
| `name+0x00`   | i32  | start_pc | First instruction where the local is live |
| `name+0x04`   | i32  | end_pc   | Instruction where it goes out of scope    |

### Upvalue Name (variable: 8 bytes + name text)

| Offset  | Type | Field | Notes        |
| ------- | ---- | ----- | ------------ |
| `+0x00` | str8 | name  | Upvalue name |

## Script View

The app lists each script as one row per function and one per constant table
(`handlers/_luac/script/analysis.py`). It follows the values in the registers
through each function's code, so a call reads
`ToClient_IsContentsGroupOpen` and an enum `CppEnums.SpawnType.eSpawnType_Guild`
instead of single constants.

- A function has no name in the bytecode. It takes the global, table field or
  local it is stored in. In the 3,114 scripts of client 3561, 46,150 of 46,762 do.
- A jump target can be reached with different register contents, so the
  registers are forgotten there. A call whose function was chosen before the
  jump is then missing from the row.
- A table field set in two branches shows the value of the later one.
- The order of the calls and the conditions around them are not shown. For
  those, use `unluac` (see Notes).

## Script Docs

A script doc is named after the script (`panel_window_barterinfosearch_2_luac.md`)
and written while a table task reads that script, never as a sweep. Its
sections, in order:

| Section                     | Content                                                                 |
| --------------------------- | ----------------------------------------------------------------------- |
| `## Purpose`                | Which UI the script drives, and its `source` folder                     |
| `## Calls Into Client Data` | A table: Call, what the script does with it, the format doc field it reads, the client checked |
| `## Enums Used`             | `CppEnums.*` values the script compares against, and what they select; omitted when empty |
| `## Versions`               | The client the script first ships on, and the clients where a call a doc relies on appears or changes |
| `## Open Questions`         | One `###` per question; omitted when empty                              |

A call goes into the table only when it is traced to a field; a guess gets
a `?` after the field and its question under Open Questions. The table doc's
Field Names links the script doc that confirmed a field.

## Notes

- The client Lua is unmodified Lua 5.1 bytecode with debug info, so
  `unluac` restores names of locals and the call shape (which wrapper a
  getter is called on, which arguments a `ToClient_*` function takes).
- `browser.py --file "*.luac" --output <folder>` extracts every script; a
  claim that no script reads something needs all of them, not a subset.
