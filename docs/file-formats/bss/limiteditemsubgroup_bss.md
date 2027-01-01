# `limiteditemsubgroup.bss` Format

## Purpose

The purchase limits of shop items: one row per item subgroup, each a list
of the items in it that a character or family can buy only so many times
before a reset. Every `subgroup_key` is an
[`itemsubgroup.dbss`](../dbss/itemsubgroup_dbss.md) key (53 of 53 on client 3482).
The NPC shop Lua (`panel_dialog_npcshop_all_1.luac`) shows a limited item
through the shop item wrapper's `isLimitedBuyableCount()`,
`getRemainingCount()`, `getBuyableMaxCount()`, `getResetType()` and
`isLimitedByUser()`, and picks the `LUA_LIMITEDITEMSHOP_FAMILY_*` or
`LUA_LIMITEDITEMSHOP_CHARACTER_*` text by the last one.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes  | Records           | Row bytes |
| ------ | -------------- | ------------------------- | ------ | ----------------- | --------- |
| 3      | 3537 and later | `limiteditemsubgroup.bss` | 13,074 | 55 Row, 713 Entry | 18        |
| 2      | 1594 to 3483   | `limiteditemsubgroup.bss` | 11,512 | 705 Entry, 53 Row | 16        |
| 1      | 1321 to 1590   | `limiteditemsubgroup.bss` | 3,376  | 273 Entry, 20 Row | 12        |

| Layout | File                      | Known             | Unknown    |
| ------ | ------------------------- | ----------------- | ---------- |
| 3      | `limiteditemsubgroup.bss` | 13,074 B (100.0%) | 0 B (0.0%) |
| 2      | `limiteditemsubgroup.bss` | 11,512 B (100.0%) | 0 B (0.0%) |
| 1      | `limiteditemsubgroup.bss` | 3,376 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `ad27ddd4c55b`  |
| 3561   | Layout 3 | `ad27ddd4c55b`  |
| 3537   | Layout 3 | `ad27ddd4c55b`  |
| 3483   | Layout 2 | `ad27ddd4c55b`  |
| 3482   | Layout 2 | `ad27ddd4c55b`  |
| 3474   | Layout 2 | `ad27ddd4c55b`  |
| 3473   | Layout 2 | `ad27ddd4c55b`  |
| 3464   | Layout 2 | `ad27ddd4c55b`  |
| 3458   | Layout 2 | `ad27ddd4c55b`  |
| 3454   | Layout 2 | `ad27ddd4c55b`  |
| 3444   | Layout 2 | `ad27ddd4c55b`  |
| 3435   | Layout 2 | `ad27ddd4c55b`  |
| 3426   | Layout 2 | `ad27ddd4c55b`  |
| 3418   | Layout 2 | `ad27ddd4c55b`  |
| 3412   | Layout 2 | `ad27ddd4c55b`  |
| 3402   | Layout 2 | `ad27ddd4c55b`  |
| 3396   | Layout 2 | `ad27ddd4c55b`  |
| 3387   | Layout 2 | `ad27ddd4c55b`  |
| 3381   | Layout 2 | `ad27ddd4c55b`  |
| 3373   | Layout 2 | `ad27ddd4c55b`  |
| 3364   | Layout 2 | `ad27ddd4c55b`  |
| 3356   | Layout 2 | `ad27ddd4c55b`  |
| 3349   | Layout 2 | `ad27ddd4c55b`  |
| 3342   | Layout 2 | `ad27ddd4c55b`  |
| 3335   | Layout 2 | `ad27ddd4c55b`  |
| 3326   | Layout 2 | `ad27ddd4c55b`  |
| 3321   | Layout 2 | `ad27ddd4c55b`  |
| 3314   | Layout 2 | `ad27ddd4c55b`  |
| 3303   | Layout 2 | `ad27ddd4c55b`  |
| 3302   | Layout 2 | `ad27ddd4c55b`  |
| 3293   | Layout 2 | `ad27ddd4c55b`  |
| 3283   | Layout 2 | `ad27ddd4c55b`  |
| 3275   | Layout 2 | `ad27ddd4c55b`  |
| 3267   | Layout 2 | `ad27ddd4c55b`  |
| 3258   | Layout 2 | `ad27ddd4c55b`  |
| 3251   | Layout 2 | `ad27ddd4c55b`  |
| 3242   | Layout 2 | `ad27ddd4c55b`  |
| 3235   | Layout 2 | `ad27ddd4c55b`  |
| 3229   | Layout 2 | `ad27ddd4c55b`  |
| 3212   | Layout 2 | `ad27ddd4c55b`  |
| 3203   | Layout 2 | `ad27ddd4c55b`  |
| 3193   | Layout 2 | `ad27ddd4c55b`  |
| 3186   | Layout 2 | `ad27ddd4c55b`  |
| 3177   | Layout 2 | `ad27ddd4c55b`  |
| 3169   | Layout 2 | `ad27ddd4c55b`  |
| 3158   | Layout 2 | `ad27ddd4c55b`  |
| 3151   | Layout 2 | `ad27ddd4c55b`  |
| 3144   | Layout 2 | `ad27ddd4c55b`  |
| 3133   | Layout 2 | `ad27ddd4c55b`  |
| 3125   | Layout 2 | `ad27ddd4c55b`  |
| 3118   | Layout 2 | `ad27ddd4c55b`  |
| 3111   | Layout 2 | `ad27ddd4c55b`  |
| 3103   | Layout 2 | `ad27ddd4c55b`  |
| 3095   | Layout 2 | `ad27ddd4c55b`  |
| 3086   | Layout 2 | `ad27ddd4c55b`  |
| 3072   | Layout 2 | `ad27ddd4c55b`  |
| 3062   | Layout 2 | `ad27ddd4c55b`  |
| 3052   | Layout 2 | `ad27ddd4c55b`  |
| 3045   | Layout 2 | `ad27ddd4c55b`  |
| 3037   | Layout 2 | `ad27ddd4c55b`  |
| 3030   | Layout 2 | `ad27ddd4c55b`  |
| 3021   | Layout 2 | `ad27ddd4c55b`  |
| 3012   | Layout 2 | `ad27ddd4c55b`  |
| 3002   | Layout 2 | `ad27ddd4c55b`  |
| 2995   | Layout 2 | `ad27ddd4c55b`  |
| 2987   | Layout 2 | `ad27ddd4c55b`  |
| 2978   | Layout 2 | `ad27ddd4c55b`  |
| 2970   | Layout 2 | `ad27ddd4c55b`  |
| 2959   | Layout 2 | `ad27ddd4c55b`  |
| 2951   | Layout 2 | `ad27ddd4c55b`  |
| 2942   | Layout 2 | `ad27ddd4c55b`  |
| 2935   | Layout 2 | `ad27ddd4c55b`  |
| 2932   | Layout 2 | `ad27ddd4c55b`  |
| 2923   | Layout 2 | `ad27ddd4c55b`  |
| 2919   | Layout 2 | `ad27ddd4c55b`  |
| 2907   | Layout 2 | `ad27ddd4c55b`  |
| 2900   | Layout 2 | `ad27ddd4c55b`  |
| 2891   | Layout 2 | `ad27ddd4c55b`  |
| 2882   | Layout 2 | `ad27ddd4c55b`  |
| 2872   | Layout 2 | `ad27ddd4c55b`  |
| 2863   | Layout 2 | `ad27ddd4c55b`  |
| 2855   | Layout 2 | `ad27ddd4c55b`  |
| 2849   | Layout 2 | `ad27ddd4c55b`  |
| 2844   | Layout 2 | `ad27ddd4c55b`  |
| 2834   | Layout 2 | `ad27ddd4c55b`  |
| 2825   | Layout 2 | `ad27ddd4c55b`  |
| 2819   | Layout 2 | `ad27ddd4c55b`  |
| 2811   | Layout 2 | `ad27ddd4c55b`  |
| 2803   | Layout 2 | `ad27ddd4c55b`  |
| 2794   | Layout 2 | `ad27ddd4c55b`  |
| 2783   | Layout 2 | `ad27ddd4c55b`  |
| 2774   | Layout 2 | `ad27ddd4c55b`  |
| 2765   | Layout 2 | `ad27ddd4c55b`  |
| 2756   | Layout 2 | `ad27ddd4c55b`  |
| 2750   | Layout 2 | `ad27ddd4c55b`  |
| 2743   | Layout 2 | `ad27ddd4c55b`  |
| 2736   | Layout 2 | `ad27ddd4c55b`  |
| 2726   | Layout 2 | `ad27ddd4c55b`  |
| 2717   | Layout 2 | `ad27ddd4c55b`  |
| 2709   | Layout 2 | `ad27ddd4c55b`  |
| 2703   | Layout 2 | `ad27ddd4c55b`  |
| 2695   | Layout 2 | `ad27ddd4c55b`  |
| 2684   | Layout 2 | `ad27ddd4c55b`  |
| 2672   | Layout 2 | `ad27ddd4c55b`  |
| 2665   | Layout 2 | `ad27ddd4c55b`  |
| 2657   | Layout 2 | `ad27ddd4c55b`  |
| 2649   | Layout 2 | `ad27ddd4c55b`  |
| 2644   | Layout 2 | `ad27ddd4c55b`  |
| 2637   | Layout 2 | `ad27ddd4c55b`  |
| 2629   | Layout 2 | `ad27ddd4c55b`  |
| 2619   | Layout 2 | `ad27ddd4c55b`  |
| 2612   | Layout 2 | `ad27ddd4c55b`  |
| 2606   | Layout 2 | `ad27ddd4c55b`  |
| 2602   | Layout 2 | `ad27ddd4c55b`  |
| 2601   | Layout 2 | `ad27ddd4c55b`  |
| 2592   | Layout 2 | `ad27ddd4c55b`  |
| 2583   | Layout 2 | `ad27ddd4c55b`  |
| 2575   | Layout 2 | `ad27ddd4c55b`  |
| 2567   | Layout 2 | `ad27ddd4c55b`  |
| 2560   | Layout 2 | `ad27ddd4c55b`  |
| 2553   | Layout 2 | `ad27ddd4c55b`  |
| 2545   | Layout 2 | `ad27ddd4c55b`  |
| 2538   | Layout 2 | `ad27ddd4c55b`  |
| 2529   | Layout 2 | `ad27ddd4c55b`  |
| 2519   | Layout 2 | `ad27ddd4c55b`  |
| 2513   | Layout 2 | `ad27ddd4c55b`  |
| 2510   | Layout 2 | `ad27ddd4c55b`  |
| 2507   | Layout 2 | `ad27ddd4c55b`  |
| 2503   | Layout 2 | `ad27ddd4c55b`  |
| 2498   | Layout 2 | `ad27ddd4c55b`  |
| 2492   | Layout 2 | `ad27ddd4c55b`  |
| 2487   | Layout 2 | `ad27ddd4c55b`  |
| 2480   | Layout 2 | `ad27ddd4c55b`  |
| 2474   | Layout 2 | `ad27ddd4c55b`  |
| 2468   | Layout 2 | `ad27ddd4c55b`  |
| 2460   | Layout 2 | `ad27ddd4c55b`  |
| 2453   | Layout 2 | `ad27ddd4c55b`  |
| 2444   | Layout 2 | `ad27ddd4c55b`  |
| 2438   | Layout 2 | `ad27ddd4c55b`  |
| 2434   | Layout 2 | `ad27ddd4c55b`  |
| 2429   | Layout 2 | `ad27ddd4c55b`  |
| 2421   | Layout 2 | `ad27ddd4c55b`  |
| 2414   | Layout 2 | `ad27ddd4c55b`  |
| 2407   | Layout 2 | `ad27ddd4c55b`  |
| 2401   | Layout 2 | `ad27ddd4c55b`  |
| 2397   | Layout 2 | `ad27ddd4c55b`  |
| 2393   | Layout 2 | `ad27ddd4c55b`  |
| 2384   | Layout 2 | `ad27ddd4c55b`  |
| 2378   | Layout 2 | `ad27ddd4c55b`  |
| 2372   | Layout 2 | `ad27ddd4c55b`  |
| 2358   | Layout 2 | `ad27ddd4c55b`  |
| 2352   | Layout 2 | `ad27ddd4c55b`  |
| 2347   | Layout 2 | `ad27ddd4c55b`  |
| 2343   | Layout 2 | `ad27ddd4c55b`  |
| 2335   | Layout 2 | `ad27ddd4c55b`  |
| 2327   | Layout 2 | `ad27ddd4c55b`  |
| 2324   | Layout 2 | `ad27ddd4c55b`  |
| 2319   | Layout 2 | `ad27ddd4c55b`  |
| 2313   | Layout 2 | `ad27ddd4c55b`  |
| 2308   | Layout 2 | `ad27ddd4c55b`  |
| 2302   | Layout 2 | `ad27ddd4c55b`  |
| 2295   | Layout 2 | `ad27ddd4c55b`  |
| 2290   | Layout 2 | `ad27ddd4c55b`  |
| 2284   | Layout 2 | `ad27ddd4c55b`  |
| 2276   | Layout 2 | `ad27ddd4c55b`  |
| 2269   | Layout 2 | `ad27ddd4c55b`  |
| 2259   | Layout 2 | `ad27ddd4c55b`  |
| 2250   | Layout 2 | `ad27ddd4c55b`  |
| 2243   | Layout 2 | `ad27ddd4c55b`  |
| 2235   | Layout 2 | `ad27ddd4c55b`  |
| 2229   | Layout 2 | `ad27ddd4c55b`  |
| 2224   | Layout 2 | `ad27ddd4c55b`  |
| 2218   | Layout 2 | `ad27ddd4c55b`  |
| 2215   | Layout 2 | `ad27ddd4c55b`  |
| 2207   | Layout 2 | `ad27ddd4c55b`  |
| 2203   | Layout 2 | `ad27ddd4c55b`  |
| 2196   | Layout 2 | `ad27ddd4c55b`  |
| 2192   | Layout 2 | `ad27ddd4c55b`  |
| 2189   | Layout 2 | `ad27ddd4c55b`  |
| 2183   | Layout 2 | `ad27ddd4c55b`  |
| 2179   | Layout 2 | `ad27ddd4c55b`  |
| 2171   | Layout 2 | `ad27ddd4c55b`  |
| 2163   | Layout 2 | `ad27ddd4c55b`  |
| 2156   | Layout 2 | `ad27ddd4c55b`  |
| 2151   | Layout 2 | `ad27ddd4c55b`  |
| 2147   | Layout 2 | `ad27ddd4c55b`  |
| 2142   | Layout 2 | `ad27ddd4c55b`  |
| 2138   | Layout 2 | `ad27ddd4c55b`  |
| 2134   | Layout 2 | `ad27ddd4c55b`  |
| 2130   | Layout 2 | `ad27ddd4c55b`  |
| 2122   | Layout 2 | `ad27ddd4c55b`  |
| 2107   | Layout 2 | `ad27ddd4c55b`  |
| 2098   | Layout 2 | `ad27ddd4c55b`  |
| 2089   | Layout 2 | `ad27ddd4c55b`  |
| 2081   | Layout 2 | `ad27ddd4c55b`  |
| 2073   | Layout 2 | `ad27ddd4c55b`  |
| 2067   | Layout 2 | `ad27ddd4c55b`  |
| 2063   | Layout 2 | `ad27ddd4c55b`  |
| 2059   | Layout 2 | `ad27ddd4c55b`  |
| 2052   | Layout 2 | `ad27ddd4c55b`  |
| 2044   | Layout 2 | `ad27ddd4c55b`  |
| 2039   | Layout 2 | `ad27ddd4c55b`  |
| 2032   | Layout 2 | `ad27ddd4c55b`  |
| 2025   | Layout 2 | `ad27ddd4c55b`  |
| 2011   | Layout 2 | `ad27ddd4c55b`  |
| 2005   | Layout 2 | `ad27ddd4c55b`  |
| 2000   | Layout 2 | `ad27ddd4c55b`  |
| 1996   | Layout 2 | `ad27ddd4c55b`  |
| 1991   | Layout 2 | `ad27ddd4c55b`  |
| 1985   | Layout 2 | `ad27ddd4c55b`  |
| 1980   | Layout 2 | `ad27ddd4c55b`  |
| 1969   | Layout 2 | `ad27ddd4c55b`  |
| 1964   | Layout 2 | `ad27ddd4c55b`  |
| 1958   | Layout 2 | `ad27ddd4c55b`  |
| 1950   | Layout 2 | `ad27ddd4c55b`  |
| 1945   | Layout 2 | `ad27ddd4c55b`  |
| 1937   | Layout 2 | `ad27ddd4c55b`  |
| 1933   | Layout 2 | `ad27ddd4c55b`  |
| 1927   | Layout 2 | `ad27ddd4c55b`  |
| 1921   | Layout 2 | `ad27ddd4c55b`  |
| 1914   | Layout 2 | `ad27ddd4c55b`  |
| 1908   | Layout 2 | `ad27ddd4c55b`  |
| 1897   | Layout 2 | `ad27ddd4c55b`  |
| 1892   | Layout 2 | `ad27ddd4c55b`  |
| 1886   | Layout 2 | `ad27ddd4c55b`  |
| 1881   | Layout 2 | `ad27ddd4c55b`  |
| 1871   | Layout 2 | `ad27ddd4c55b`  |
| 1866   | Layout 2 | `ad27ddd4c55b`  |
| 1862   | Layout 2 | `ad27ddd4c55b`  |
| 1854   | Layout 2 | `ad27ddd4c55b`  |
| 1846   | Layout 2 | `ad27ddd4c55b`  |
| 1838   | Layout 2 | `ad27ddd4c55b`  |
| 1832   | Layout 2 | `ad27ddd4c55b`  |
| 1826   | Layout 2 | `ad27ddd4c55b`  |
| 1822   | Layout 2 | `ad27ddd4c55b`  |
| 1818   | Layout 2 | `ad27ddd4c55b`  |
| 1804   | Layout 2 | `ad27ddd4c55b`  |
| 1794   | Layout 2 | `ad27ddd4c55b`  |
| 1790   | Layout 2 | `ad27ddd4c55b`  |
| 1784   | Layout 2 | `ad27ddd4c55b`  |
| 1774   | Layout 2 | `ad27ddd4c55b`  |
| 1771   | Layout 2 | `ad27ddd4c55b`  |
| 1762   | Layout 2 | `ad27ddd4c55b`  |
| 1759   | Layout 2 | `ad27ddd4c55b`  |
| 1754   | Layout 2 | `ad27ddd4c55b`  |
| 1749   | Layout 2 | `ad27ddd4c55b`  |
| 1743   | Layout 2 | `ad27ddd4c55b`  |
| 1737   | Layout 2 | `ad27ddd4c55b`  |
| 1731   | Layout 2 | `ad27ddd4c55b`  |
| 1725   | Layout 2 | `ad27ddd4c55b`  |
| 1717   | Layout 2 | `ad27ddd4c55b`  |
| 1710   | Layout 2 | `ad27ddd4c55b`  |
| 1704   | Layout 2 | `ad27ddd4c55b`  |
| 1698   | Layout 2 | `ad27ddd4c55b`  |
| 1690   | Layout 2 | `ad27ddd4c55b`  |
| 1685   | Layout 2 | `ad27ddd4c55b`  |
| 1680   | Layout 2 | `ad27ddd4c55b`  |
| 1674   | Layout 2 | `ad27ddd4c55b`  |
| 1668   | Layout 2 | `ad27ddd4c55b`  |
| 1659   | Layout 2 | `ad27ddd4c55b`  |
| 1649   | Layout 2 | `ad27ddd4c55b`  |
| 1642   | Layout 2 | `ad27ddd4c55b`  |
| 1636   | Layout 2 | `ad27ddd4c55b`  |
| 1628   | Layout 2 | `ad27ddd4c55b`  |
| 1622   | Layout 2 | `ad27ddd4c55b`  |
| 1614   | Layout 2 | `ad27ddd4c55b`  |
| 1608   | Layout 2 | `ad27ddd4c55b`  |
| 1602   | Layout 2 | `ad27ddd4c55b`  |
| 1598   | Layout 2 | `ad27ddd4c55b`  |
| 1594   | Layout 2 | `ad27ddd4c55b`  |
| 1590   | Layout 1 | `ad27ddd4c55b`  |
| 1587   | Layout 1 | `ad27ddd4c55b`  |
| 1584   | Layout 1 | `ad27ddd4c55b`  |
| 1579   | Layout 1 | `ad27ddd4c55b`  |
| 1572   | Layout 1 | `ad27ddd4c55b`  |
| 1565   | Layout 1 | `ad27ddd4c55b`  |
| 1559   | Layout 1 | `ad27ddd4c55b`  |
| 1554   | Layout 1 | `ad27ddd4c55b`  |
| 1547   | Layout 1 | `ad27ddd4c55b`  |
| 1537   | Layout 1 | `ad27ddd4c55b`  |
| 1529   | Layout 1 | `ad27ddd4c55b`  |
| 1524   | Layout 1 | `ad27ddd4c55b`  |
| 1519   | Layout 1 | `ad27ddd4c55b`  |
| 1509   | Layout 1 | `ad27ddd4c55b`  |
| 1506   | Layout 1 | `ad27ddd4c55b`  |
| 1504   | Layout 1 | `ad27ddd4c55b`  |
| 1500   | Layout 1 | `ad27ddd4c55b`  |
| 1493   | Layout 1 | `ad27ddd4c55b`  |
| 1489   | Layout 1 | `ad27ddd4c55b`  |
| 1485   | Layout 1 | `ad27ddd4c55b`  |
| 1481   | Layout 1 | `ad27ddd4c55b`  |
| 1474   | Layout 1 | `ad27ddd4c55b`  |
| 1466   | Layout 1 | `ad27ddd4c55b`  |
| 1462   | Layout 1 | `ad27ddd4c55b`  |
| 1459   | Layout 1 | `ad27ddd4c55b`  |
| 1453   | Layout 1 | `ad27ddd4c55b`  |
| 1450   | Layout 1 | `ad27ddd4c55b`  |
| 1445   | Layout 1 | `ad27ddd4c55b`  |
| 1439   | Layout 1 | `ad27ddd4c55b`  |
| 1433   | Layout 1 | `ad27ddd4c55b`  |
| 1430   | Layout 1 | `ad27ddd4c55b`  |
| 1426   | Layout 1 | `ad27ddd4c55b`  |
| 1421   | Layout 1 | `ad27ddd4c55b`  |
| 1417   | Layout 1 | `ad27ddd4c55b`  |
| 1416   | Layout 1 | `ad27ddd4c55b`  |
| 1409   | Layout 1 | `ad27ddd4c55b`  |
| 1405   | Layout 1 | `ad27ddd4c55b`  |
| 1401   | Layout 1 | `ad27ddd4c55b`  |
| 1396   | Layout 1 | `ad27ddd4c55b`  |
| 1391   | Layout 1 | `ad27ddd4c55b`  |
| 1390   | Layout 1 | `ad27ddd4c55b`  |
| 1386   | Layout 1 | `ad27ddd4c55b`  |
| 1381   | Layout 1 | `ad27ddd4c55b`  |
| 1379   | Layout 1 | `ad27ddd4c55b`  |
| 1372   | Layout 1 | `ad27ddd4c55b`  |
| 1366   | Layout 1 | `ad27ddd4c55b`  |
| 1364   | Layout 1 | `ad27ddd4c55b`  |
| 1363   | Layout 1 | `ad27ddd4c55b`  |
| 1360   | Layout 1 | `ad27ddd4c55b`  |
| 1358   | Layout 1 | `ad27ddd4c55b`  |
| 1355   | Layout 1 | `ad27ddd4c55b`  |
| 1351   | Layout 1 | `ad27ddd4c55b`  |
| 1348   | Layout 1 | `ad27ddd4c55b`  |
| 1346   | Layout 1 | `ad27ddd4c55b`  |
| 1341   | Layout 1 | `ad27ddd4c55b`  |
| 1340   | Layout 1 | `ad27ddd4c55b`  |
| 1338   | Layout 1 | `ad27ddd4c55b`  |
| 1335   | Layout 1 | `ad27ddd4c55b`  |
| 1333   | Layout 1 | `ad27ddd4c55b`  |
| 1329   | Layout 1 | `ad27ddd4c55b`  |
| 1327   | Layout 1 | `ad27ddd4c55b`  |
| 1324   | Layout 1 | `ad27ddd4c55b`  |
| 1321   | Layout 1 | `ad27ddd4c55b`  |
| 1319   | No file  | `ad27ddd4c55b`  |
| 1318   | No file  | `ad27ddd4c55b`  |
| 1316   | No file  | `ad27ddd4c55b`  |
| 1313   | No file  | `ad27ddd4c55b`  |
| 1311   | No file  | `ad27ddd4c55b`  |
| 1309   | No file  | `ad27ddd4c55b`  |
| 1304   | No file  | `ad27ddd4c55b`  |
| 1292   | No file  | `ad27ddd4c55b`  |
| 1286   | No file  | `ad27ddd4c55b`  |
| 1280   | No file  | `ad27ddd4c55b`  |
| 1276   | No file  | `ad27ddd4c55b`  |
| 1267   | No file  | `ad27ddd4c55b`  |
| 1261   | No file  | `ad27ddd4c55b`  |
| 1256   | No file  | `ad27ddd4c55b`  |
| 1250   | No file  | `ad27ddd4c55b`  |
| 1246   | No file  | `ad27ddd4c55b`  |
| 1239   | No file  | `ad27ddd4c55b`  |
| 1230   | No file  | `ad27ddd4c55b`  |
| 1226   | No file  | `ad27ddd4c55b`  |
| 1220   | No file  | `ad27ddd4c55b`  |
| 1217   | No file  | `ad27ddd4c55b`  |
| 1211   | No file  | `ad27ddd4c55b`  |
| 1210   | No file  | `ad27ddd4c55b`  |
| 1208   | No file  | `ad27ddd4c55b`  |
| 1203   | No file  | `ad27ddd4c55b`  |
| 1197   | No file  | `ad27ddd4c55b`  |
| 1194   | No file  | `ad27ddd4c55b`  |
| 1192   | No file  | `ad27ddd4c55b`  |
| 1187   | No file  | `ad27ddd4c55b`  |
| 1183   | No file  | `ad27ddd4c55b`  |
| 1177   | No file  | `ad27ddd4c55b`  |
| 1173   | No file  | `ad27ddd4c55b`  |
| 1167   | No file  | `ad27ddd4c55b`  |
| 1164   | No file  | `ad27ddd4c55b`  |
| 1156   | No file  | `ad27ddd4c55b`  |
| 1149   | No file  | `ad27ddd4c55b`  |
| 1144   | No file  | `ad27ddd4c55b`  |
| 1137   | No file  | `ad27ddd4c55b`  |
| 1132   | No file  | `ad27ddd4c55b`  |
| 1127   | No file  | `ad27ddd4c55b`  |
| 1122   | No file  | `ad27ddd4c55b`  |
| 1118   | No file  | `ad27ddd4c55b`  |
| 1114   | No file  | `ad27ddd4c55b`  |
| 1109   | No file  | `ad27ddd4c55b`  |
| 1102   | No file  | `ad27ddd4c55b`  |
| 1096   | No file  | `ad27ddd4c55b`  |
| 1088   | No file  | `ad27ddd4c55b`  |
| 1081   | No file  | `ad27ddd4c55b`  |
| 1076   | No file  | `ad27ddd4c55b`  |
| 1069   | No file  | `ad27ddd4c55b`  |
| 1064   | No file  | `ad27ddd4c55b`  |
| 1058   | No file  | `ad27ddd4c55b`  |
| 1051   | No file  | `ad27ddd4c55b`  |
| 1044   | No file  | `ad27ddd4c55b`  |
| 1036   | No file  | `ad27ddd4c55b`  |
| 1026   | No file  | `ad27ddd4c55b`  |
| 1016   | No file  | `ad27ddd4c55b`  |
| 1009   | No file  | `ad27ddd4c55b`  |
| 1005   | No file  | `ad27ddd4c55b`  |
| 1000   | No file  | `ad27ddd4c55b`  |
| 998    | No file  | `ad27ddd4c55b`  |
| 990    | No file  | `ad27ddd4c55b`  |
| 979    | No file  | `ad27ddd4c55b`  |
| 972    | No file  | `ad27ddd4c55b`  |
| 963    | No file  | `ad27ddd4c55b`  |
| 955    | No file  | `ad27ddd4c55b`  |
| 946    | No file  | `ad27ddd4c55b`  |
| 938    | No file  | `ad27ddd4c55b`  |
| 927    | No file  | `ad27ddd4c55b`  |
| 911    | No file  | `ad27ddd4c55b`  |
| 904    | No file  | `ad27ddd4c55b`  |
| 899    | No file  | `ad27ddd4c55b`  |
| 894    | No file  | `ad27ddd4c55b`  |
| 885    | No file  | `ad27ddd4c55b`  |
| 879    | No file  | `ad27ddd4c55b`  |
| 872    | No file  | `ad27ddd4c55b`  |
| 864    | No file  | `ad27ddd4c55b`  |
| 855    | No file  | `ad27ddd4c55b`  |
| 853    | No file  | `ad27ddd4c55b`  |
| 845    | No file  | `ad27ddd4c55b`  |
| 837    | No file  | `ad27ddd4c55b`  |
| 829    | No file  | `ad27ddd4c55b`  |
| 822    | No file  | `ad27ddd4c55b`  |
| 814    | No file  | `ad27ddd4c55b`  |
| 805    | No file  | `ad27ddd4c55b`  |
| 794    | No file  | `ad27ddd4c55b`  |
| 787    | No file  | `ad27ddd4c55b`  |
| 780    | No file  | `ad27ddd4c55b`  |
| 771    | No file  | `ad27ddd4c55b`  |
| 760    | No file  | `ad27ddd4c55b`  |
| 748    | No file  | `ad27ddd4c55b`  |
| 741    | No file  | `ad27ddd4c55b`  |
| 736    | No file  | `ad27ddd4c55b`  |
| 731    | No file  | `ad27ddd4c55b`  |
| 723    | No file  | `ad27ddd4c55b`  |
| 711    | No file  | `ad27ddd4c55b`  |
| 707    | No file  | `ad27ddd4c55b`  |
| 697    | No file  | `ad27ddd4c55b`  |
| 689    | No file  | `ad27ddd4c55b`  |
| 683    | No file  | `ad27ddd4c55b`  |
| 678    | No file  | `ad27ddd4c55b`  |
| 670    | No file  | `ad27ddd4c55b`  |
| 661    | No file  | `ad27ddd4c55b`  |
| 656    | No file  | `ad27ddd4c55b`  |
| 652    | No file  | `ad27ddd4c55b`  |
| 643    | No file  | `ad27ddd4c55b`  |
| 637    | No file  | `ad27ddd4c55b`  |
| 630    | No file  | `ad27ddd4c55b`  |
| 627    | No file  | `ad27ddd4c55b`  |
| 621    | No file  | `ad27ddd4c55b`  |
| 617    | No file  | `ad27ddd4c55b`  |
| 615    | No file  | `ad27ddd4c55b`  |
| 606    | No file  | `ad27ddd4c55b`  |
| 599    | No file  | `ad27ddd4c55b`  |
| 592    | No file  | `ad27ddd4c55b`  |
| 586    | No file  | `ad27ddd4c55b`  |
| 577    | No file  | `ad27ddd4c55b`  |
| 569    | No file  | `ad27ddd4c55b`  |
| 561    | No file  | `ad27ddd4c55b`  |
| 554    | No file  | `ad27ddd4c55b`  |
| 542    | No file  | `ad27ddd4c55b`  |
| 532    | No file  | `ad27ddd4c55b`  |
| 531    | No file  | `ad27ddd4c55b`  |
| 526    | No file  | `ad27ddd4c55b`  |
| 521    | No file  | `ad27ddd4c55b`  |
| 517    | No file  | `ad27ddd4c55b`  |
| 510    | No file  | `ad27ddd4c55b`  |
| 508    | No file  | `ad27ddd4c55b`  |
| 504    | No file  | `ad27ddd4c55b`  |
| 497    | No file  | `ad27ddd4c55b`  |
| 491    | No file  | `ad27ddd4c55b`  |
| 485    | No file  | `ad27ddd4c55b`  |
| 478    | No file  | `ad27ddd4c55b`  |
| 472    | No file  | `ad27ddd4c55b`  |
| 466    | No file  | `ad27ddd4c55b`  |
| 457    | No file  | `ad27ddd4c55b`  |
| 452    | No file  | `ad27ddd4c55b`  |
| 449    | No file  | `ad27ddd4c55b`  |
| 435    | No file  | `ad27ddd4c55b`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                 |
| --------------------- | -------- | -------------------- |
| `languagedata_en.loc` | Optional | Item names (type 0)  |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of subgroups                           |
| `+0x08`             | Row[row_count] | rows         | See Row; in no key order                      |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 4 bytes + entries)

| Offset  | Type               | Field       | Notes                                 |
| ------- | ------------------ | ----------- | ------------------------------------- |
| `+0x00` | u32                | entry_count | Number of `entries`; `1` to `44` on client 3482 |
| `+0x04` | Entry[entry_count] | entries     | See Entry; one per limited shop item  |

### Entry (18 bytes)

| Offset  | Type | Field                | Notes                                                                                     |
| ------- | ---- | -------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u32  | subgroup_key         | The `itemsubgroup.dbss` key; the same on every entry of one row                          |
| `+0x04` | u32  | item_key             | The item, a packed item key as in `itemsubgroup.dbss` (LOC type 0 name)                      |
| `+0x08` | u8   | purchase_subject     | `2` on 704 of 705 entries, `1` on one (client 3482); see Open Questions                   |
| `+0x09` | u32  | purchase_count_limit | How many the character or family can buy before the reset                                |
| `+0x0D` | u8   | reset_type           | When the count resets; see Reset Types                                                    |
| `+0x0E` | f32  | ad_summary           | `0.0` on every entry                                                                     |

The one `subgroup_key` above `65535` on client 3537 is 1300001 (Blessing
of Agris Scroll, 10 per week), a key that
[`itemsubgroup.dbss`](../dbss/itemsubgroup_dbss.md) gained in the same patch.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                         |
| ------- | ------------------ | ------------ | --------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on clients 1784 and 3482 |
| `+0x04` | pstr[string_count] | strings      | Empty                                         |

## Layout 2

`subgroup_key` is a u16, so an entry is 16 bytes. Only the Entry differs
from Layout 3.

### Entry (16 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u16  | subgroup_key         |       |
| `+0x02` | u32  | item_key             |       |
| `+0x06` | u8   | purchase_subject     |       |
| `+0x07` | u32  | purchase_count_limit |       |
| `+0x0B` | u8   | reset_type           |       |
| `+0x0C` | f32  | ad_summary           |       |

## Layout 1

No `ad_summary`: an entry is 12 bytes. Only the Entry differs from
Layout 2.

### Entry (12 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u16  | subgroup_key         |       |
| `+0x02` | u32  | item_key             |       |
| `+0x06` | u8   | purchase_subject     |       |
| `+0x07` | u32  | purchase_count_limit |       |
| `+0x0B` | u8   | reset_type           |       |

## Reset Types

The NPC shop Lua appends `DAY`, `WEEK`, `MONTH` or `SIEGE` to the limit
text key for `getResetType()` `1` to `4`. Entry counts are from client
3482.

| Value | Lua text key suffix | Sheet `ResetType` | Entries |
| ----- | ------------------- | ----------------- | ------- |
| 1     | `DAY`               | `Day`             | 360     |
| 2     | `WEEK`              | `Week`            | 54      |
| 3     | `MONTH`             | `Month`           | 220     |
| 4     | `SIEGE`             | `Siege`           | 71      |

With `4` the shop also shows its guild limit time line
(`_txt_GuildLimitTime`).

## Field Names

The `LimitedItemSubGroup_Table` sheet of the version 1784 server datasheets
has the columns `ItemSubGroupKey`, `ItemKey`, `EnchantLevel`,
`PurchaseSubject`, `PurchaseCountLimit`, `ResetType` and `ADSummary`, 322
rows. 313 of the 324 entries of the client 1784 file have a row with the
same subgroup and item.

| Field                | Column               | Same value (client 1784 file) |
| -------------------- | -------------------- | ----------------------------- |
| subgroup_key         | `ItemSubGroupKey`    | 313 of 313                    |
| item_key             | `ItemKey`            | 313 of 313                    |
| purchase_subject     | `PurchaseSubject`    | 313 of 313                    |
| purchase_count_limit | `PurchaseCountLimit` | 312 of 313                    |
| ad_summary           | `ADSummary`          | every cell is empty and the file holds `0.0` |
| reset_type           | `ResetType`          | 313 of 313 (`Day` 260 as `1`, `Siege` 49 as `4`, `Week` 3 as `2`, `Month` 1 as `3`) |

The game code of client 1784 reads `ADSummary` as an f32 and packs `ItemKey`
and `EnchantLevel` into `item_key`, with the level in the top byte as in
`itemsubgroup.dbss`. The level is `0` on every entry and in every sheet row.

## Notes

- 696 of the 705 entries of client 3482 name an item that the subgroup's
  `itemsubgroup.dbss` record lists. The other nine are items `756300`
  (subgroup 51660), `756301` (51661), `3560` to `3564` (51891) and
  `757010` (51761 and 51762).
- The one entry with `purchase_subject` `1` on client 3482 is Weight Limit
  +400 LT (`450126`, subgroup 51884), 7 per month.
- Client 1784 has 26 rows and 324 entries, every `purchase_subject` `2`.
- Clients 1321 and 1324 ship a 20-byte file with no rows, which every
  layout reads. The doc check puts them under the newest layout, so the
  Layout 3 range in Versions starts at 1321; the entry shape of Layout 3
  starts with client 3537.

## Open Questions

### Purchase Subject Values

`purchase_subject` decides whether the limit counts per character or per
family (`isLimitedByUser()` picks the `FAMILY` or `CHARACTER` text), but
which of `1` and `2` is the family is not in the Lua. The single `1`
entry is Weight Limit +400 LT (`450126`).
