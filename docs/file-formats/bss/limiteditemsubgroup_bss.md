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
| 3      | 1321 and later | `limiteditemsubgroup.bss` | 13,074 | 713 Entry, 55 Row | 18        |
| 2      | 1594 to 3483   | `limiteditemsubgroup.bss` | 11,512 | 705 Entry, 53 Row | 16        |
| 1      | 1327 to 1590   | `limiteditemsubgroup.bss` | 3,376  | 273 Entry, 20 Row | 12        |

| Layout | File                      | Known            | Unknown         |
| ------ | ------------------------- | ---------------- | --------------- |
| 3      | `limiteditemsubgroup.bss` | 10,222 B (78.2%) | 2,852 B (21.8%) |
| 2      | `limiteditemsubgroup.bss` | 8,692 B (75.5%)  | 2,820 B (24.5%) |
| 1      | `limiteditemsubgroup.bss` | 3,376 B (100.0%) | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `498da47e8c88`  |
| 3537   | Layout 3 | `498da47e8c88`  |
| 3483   | Layout 2 | `498da47e8c88`  |
| 3482   | Layout 2 | `498da47e8c88`  |
| 3474   | Layout 2 | `498da47e8c88`  |
| 3473   | Layout 2 | `498da47e8c88`  |
| 3464   | Layout 2 | `498da47e8c88`  |
| 3458   | Layout 2 | `498da47e8c88`  |
| 3454   | Layout 2 | `498da47e8c88`  |
| 3444   | Layout 2 | `498da47e8c88`  |
| 3435   | Layout 2 | `498da47e8c88`  |
| 3426   | Layout 2 | `498da47e8c88`  |
| 3418   | Layout 2 | `498da47e8c88`  |
| 3412   | Layout 2 | `498da47e8c88`  |
| 3402   | Layout 2 | `498da47e8c88`  |
| 3396   | Layout 2 | `498da47e8c88`  |
| 3387   | Layout 2 | `498da47e8c88`  |
| 3381   | Layout 2 | `498da47e8c88`  |
| 3373   | Layout 2 | `498da47e8c88`  |
| 3364   | Layout 2 | `498da47e8c88`  |
| 3356   | Layout 2 | `498da47e8c88`  |
| 3349   | Layout 2 | `498da47e8c88`  |
| 3342   | Layout 2 | `498da47e8c88`  |
| 3335   | Layout 2 | `498da47e8c88`  |
| 3326   | Layout 2 | `498da47e8c88`  |
| 3321   | Layout 2 | `498da47e8c88`  |
| 3314   | Layout 2 | `498da47e8c88`  |
| 3303   | Layout 2 | `498da47e8c88`  |
| 3302   | Layout 2 | `498da47e8c88`  |
| 3293   | Layout 2 | `498da47e8c88`  |
| 3283   | Layout 2 | `498da47e8c88`  |
| 3275   | Layout 2 | `498da47e8c88`  |
| 3267   | Layout 2 | `498da47e8c88`  |
| 3258   | Layout 2 | `498da47e8c88`  |
| 3251   | Layout 2 | `498da47e8c88`  |
| 3242   | Layout 2 | `498da47e8c88`  |
| 3235   | Layout 2 | `498da47e8c88`  |
| 3229   | Layout 2 | `498da47e8c88`  |
| 3212   | Layout 2 | `498da47e8c88`  |
| 3203   | Layout 2 | `498da47e8c88`  |
| 3193   | Layout 2 | `498da47e8c88`  |
| 3186   | Layout 2 | `498da47e8c88`  |
| 3177   | Layout 2 | `498da47e8c88`  |
| 3169   | Layout 2 | `498da47e8c88`  |
| 3158   | Layout 2 | `498da47e8c88`  |
| 3151   | Layout 2 | `498da47e8c88`  |
| 3144   | Layout 2 | `498da47e8c88`  |
| 3133   | Layout 2 | `498da47e8c88`  |
| 3125   | Layout 2 | `498da47e8c88`  |
| 3118   | Layout 2 | `498da47e8c88`  |
| 3111   | Layout 2 | `498da47e8c88`  |
| 3103   | Layout 2 | `498da47e8c88`  |
| 3095   | Layout 2 | `498da47e8c88`  |
| 3086   | Layout 2 | `498da47e8c88`  |
| 3072   | Layout 2 | `498da47e8c88`  |
| 3062   | Layout 2 | `498da47e8c88`  |
| 3052   | Layout 2 | `498da47e8c88`  |
| 3045   | Layout 2 | `498da47e8c88`  |
| 3037   | Layout 2 | `498da47e8c88`  |
| 3030   | Layout 2 | `498da47e8c88`  |
| 3021   | Layout 2 | `498da47e8c88`  |
| 3012   | Layout 2 | `498da47e8c88`  |
| 3002   | Layout 2 | `498da47e8c88`  |
| 2995   | Layout 2 | `498da47e8c88`  |
| 2987   | Layout 2 | `498da47e8c88`  |
| 2978   | Layout 2 | `498da47e8c88`  |
| 2970   | Layout 2 | `498da47e8c88`  |
| 2959   | Layout 2 | `498da47e8c88`  |
| 2951   | Layout 2 | `498da47e8c88`  |
| 2942   | Layout 2 | `498da47e8c88`  |
| 2935   | Layout 2 | `498da47e8c88`  |
| 2932   | Layout 2 | `498da47e8c88`  |
| 2923   | Layout 2 | `498da47e8c88`  |
| 2919   | Layout 2 | `498da47e8c88`  |
| 2907   | Layout 2 | `498da47e8c88`  |
| 2900   | Layout 2 | `498da47e8c88`  |
| 2891   | Layout 2 | `498da47e8c88`  |
| 2882   | Layout 2 | `498da47e8c88`  |
| 2872   | Layout 2 | `498da47e8c88`  |
| 2863   | Layout 2 | `498da47e8c88`  |
| 2855   | Layout 2 | `498da47e8c88`  |
| 2849   | Layout 2 | `498da47e8c88`  |
| 2844   | Layout 2 | `498da47e8c88`  |
| 2834   | Layout 2 | `498da47e8c88`  |
| 2825   | Layout 2 | `498da47e8c88`  |
| 2819   | Layout 2 | `498da47e8c88`  |
| 2811   | Layout 2 | `498da47e8c88`  |
| 2803   | Layout 2 | `498da47e8c88`  |
| 2794   | Layout 2 | `498da47e8c88`  |
| 2783   | Layout 2 | `498da47e8c88`  |
| 2774   | Layout 2 | `498da47e8c88`  |
| 2765   | Layout 2 | `498da47e8c88`  |
| 2756   | Layout 2 | `498da47e8c88`  |
| 2750   | Layout 2 | `498da47e8c88`  |
| 2743   | Layout 2 | `498da47e8c88`  |
| 2736   | Layout 2 | `498da47e8c88`  |
| 2726   | Layout 2 | `498da47e8c88`  |
| 2717   | Layout 2 | `498da47e8c88`  |
| 2709   | Layout 2 | `498da47e8c88`  |
| 2703   | Layout 2 | `498da47e8c88`  |
| 2695   | Layout 2 | `498da47e8c88`  |
| 2684   | Layout 2 | `498da47e8c88`  |
| 2672   | Layout 2 | `498da47e8c88`  |
| 2665   | Layout 2 | `498da47e8c88`  |
| 2657   | Layout 2 | `498da47e8c88`  |
| 2649   | Layout 2 | `498da47e8c88`  |
| 2644   | Layout 2 | `498da47e8c88`  |
| 2637   | Layout 2 | `498da47e8c88`  |
| 2629   | Layout 2 | `498da47e8c88`  |
| 2619   | Layout 2 | `498da47e8c88`  |
| 2612   | Layout 2 | `498da47e8c88`  |
| 2606   | Layout 2 | `498da47e8c88`  |
| 2602   | Layout 2 | `498da47e8c88`  |
| 2601   | Layout 2 | `498da47e8c88`  |
| 2592   | Layout 2 | `498da47e8c88`  |
| 2583   | Layout 2 | `498da47e8c88`  |
| 2575   | Layout 2 | `498da47e8c88`  |
| 2567   | Layout 2 | `498da47e8c88`  |
| 2560   | Layout 2 | `498da47e8c88`  |
| 2553   | Layout 2 | `498da47e8c88`  |
| 2545   | Layout 2 | `498da47e8c88`  |
| 2538   | Layout 2 | `498da47e8c88`  |
| 2529   | Layout 2 | `498da47e8c88`  |
| 2519   | Layout 2 | `498da47e8c88`  |
| 2513   | Layout 2 | `498da47e8c88`  |
| 2510   | Layout 2 | `498da47e8c88`  |
| 2507   | Layout 2 | `498da47e8c88`  |
| 2503   | Layout 2 | `498da47e8c88`  |
| 2498   | Layout 2 | `498da47e8c88`  |
| 2492   | Layout 2 | `498da47e8c88`  |
| 2487   | Layout 2 | `498da47e8c88`  |
| 2480   | Layout 2 | `498da47e8c88`  |
| 2474   | Layout 2 | `498da47e8c88`  |
| 2468   | Layout 2 | `498da47e8c88`  |
| 2460   | Layout 2 | `498da47e8c88`  |
| 2453   | Layout 2 | `498da47e8c88`  |
| 2444   | Layout 2 | `498da47e8c88`  |
| 2438   | Layout 2 | `498da47e8c88`  |
| 2434   | Layout 2 | `498da47e8c88`  |
| 2429   | Layout 2 | `498da47e8c88`  |
| 2421   | Layout 2 | `498da47e8c88`  |
| 2414   | Layout 2 | `498da47e8c88`  |
| 2407   | Layout 2 | `498da47e8c88`  |
| 2401   | Layout 2 | `498da47e8c88`  |
| 2397   | Layout 2 | `498da47e8c88`  |
| 2393   | Layout 2 | `498da47e8c88`  |
| 2384   | Layout 2 | `498da47e8c88`  |
| 2378   | Layout 2 | `498da47e8c88`  |
| 2372   | Layout 2 | `498da47e8c88`  |
| 2358   | Layout 2 | `498da47e8c88`  |
| 2352   | Layout 2 | `498da47e8c88`  |
| 2347   | Layout 2 | `498da47e8c88`  |
| 2343   | Layout 2 | `498da47e8c88`  |
| 2335   | Layout 2 | `498da47e8c88`  |
| 2327   | Layout 2 | `498da47e8c88`  |
| 2324   | Layout 2 | `498da47e8c88`  |
| 2319   | Layout 2 | `498da47e8c88`  |
| 2313   | Layout 2 | `498da47e8c88`  |
| 2308   | Layout 2 | `498da47e8c88`  |
| 2302   | Layout 2 | `498da47e8c88`  |
| 2295   | Layout 2 | `498da47e8c88`  |
| 2290   | Layout 2 | `498da47e8c88`  |
| 2284   | Layout 2 | `498da47e8c88`  |
| 2276   | Layout 2 | `498da47e8c88`  |
| 2269   | Layout 2 | `498da47e8c88`  |
| 2259   | Layout 2 | `498da47e8c88`  |
| 2250   | Layout 2 | `498da47e8c88`  |
| 2243   | Layout 2 | `498da47e8c88`  |
| 2235   | Layout 2 | `498da47e8c88`  |
| 2229   | Layout 2 | `498da47e8c88`  |
| 2224   | Layout 2 | `498da47e8c88`  |
| 2218   | Layout 2 | `498da47e8c88`  |
| 2215   | Layout 2 | `498da47e8c88`  |
| 2207   | Layout 2 | `498da47e8c88`  |
| 2203   | Layout 2 | `498da47e8c88`  |
| 2196   | Layout 2 | `498da47e8c88`  |
| 2192   | Layout 2 | `498da47e8c88`  |
| 2189   | Layout 2 | `498da47e8c88`  |
| 2183   | Layout 2 | `498da47e8c88`  |
| 2179   | Layout 2 | `498da47e8c88`  |
| 2171   | Layout 2 | `498da47e8c88`  |
| 2163   | Layout 2 | `498da47e8c88`  |
| 2156   | Layout 2 | `498da47e8c88`  |
| 2151   | Layout 2 | `498da47e8c88`  |
| 2147   | Layout 2 | `498da47e8c88`  |
| 2142   | Layout 2 | `498da47e8c88`  |
| 2138   | Layout 2 | `498da47e8c88`  |
| 2134   | Layout 2 | `498da47e8c88`  |
| 2130   | Layout 2 | `498da47e8c88`  |
| 2122   | Layout 2 | `498da47e8c88`  |
| 2107   | Layout 2 | `498da47e8c88`  |
| 2098   | Layout 2 | `498da47e8c88`  |
| 2089   | Layout 2 | `498da47e8c88`  |
| 2081   | Layout 2 | `498da47e8c88`  |
| 2073   | Layout 2 | `498da47e8c88`  |
| 2067   | Layout 2 | `498da47e8c88`  |
| 2063   | Layout 2 | `498da47e8c88`  |
| 2059   | Layout 2 | `498da47e8c88`  |
| 2052   | Layout 2 | `498da47e8c88`  |
| 2044   | Layout 2 | `498da47e8c88`  |
| 2039   | Layout 2 | `498da47e8c88`  |
| 2032   | Layout 2 | `498da47e8c88`  |
| 2025   | Layout 2 | `498da47e8c88`  |
| 2011   | Layout 2 | `498da47e8c88`  |
| 2005   | Layout 2 | `498da47e8c88`  |
| 2000   | Layout 2 | `498da47e8c88`  |
| 1996   | Layout 2 | `498da47e8c88`  |
| 1991   | Layout 2 | `498da47e8c88`  |
| 1985   | Layout 2 | `498da47e8c88`  |
| 1980   | Layout 2 | `498da47e8c88`  |
| 1969   | Layout 2 | `498da47e8c88`  |
| 1964   | Layout 2 | `498da47e8c88`  |
| 1958   | Layout 2 | `498da47e8c88`  |
| 1950   | Layout 2 | `498da47e8c88`  |
| 1945   | Layout 2 | `498da47e8c88`  |
| 1937   | Layout 2 | `498da47e8c88`  |
| 1933   | Layout 2 | `498da47e8c88`  |
| 1927   | Layout 2 | `498da47e8c88`  |
| 1921   | Layout 2 | `498da47e8c88`  |
| 1914   | Layout 2 | `498da47e8c88`  |
| 1908   | Layout 2 | `498da47e8c88`  |
| 1897   | Layout 2 | `498da47e8c88`  |
| 1892   | Layout 2 | `498da47e8c88`  |
| 1886   | Layout 2 | `498da47e8c88`  |
| 1881   | Layout 2 | `498da47e8c88`  |
| 1871   | Layout 2 | `498da47e8c88`  |
| 1866   | Layout 2 | `498da47e8c88`  |
| 1862   | Layout 2 | `498da47e8c88`  |
| 1854   | Layout 2 | `498da47e8c88`  |
| 1846   | Layout 2 | `498da47e8c88`  |
| 1838   | Layout 2 | `498da47e8c88`  |
| 1832   | Layout 2 | `498da47e8c88`  |
| 1826   | Layout 2 | `498da47e8c88`  |
| 1822   | Layout 2 | `498da47e8c88`  |
| 1818   | Layout 2 | `498da47e8c88`  |
| 1804   | Layout 2 | `498da47e8c88`  |
| 1794   | Layout 2 | `498da47e8c88`  |
| 1790   | Layout 2 | `498da47e8c88`  |
| 1784   | Layout 2 | `498da47e8c88`  |
| 1774   | Layout 2 | `498da47e8c88`  |
| 1771   | Layout 2 | `498da47e8c88`  |
| 1762   | Layout 2 | `498da47e8c88`  |
| 1759   | Layout 2 | `498da47e8c88`  |
| 1754   | Layout 2 | `498da47e8c88`  |
| 1749   | Layout 2 | `498da47e8c88`  |
| 1743   | Layout 2 | `498da47e8c88`  |
| 1737   | Layout 2 | `498da47e8c88`  |
| 1731   | Layout 2 | `498da47e8c88`  |
| 1725   | Layout 2 | `498da47e8c88`  |
| 1717   | Layout 2 | `498da47e8c88`  |
| 1710   | Layout 2 | `498da47e8c88`  |
| 1704   | Layout 2 | `498da47e8c88`  |
| 1698   | Layout 2 | `498da47e8c88`  |
| 1690   | Layout 2 | `498da47e8c88`  |
| 1685   | Layout 2 | `498da47e8c88`  |
| 1680   | Layout 2 | `498da47e8c88`  |
| 1674   | Layout 2 | `498da47e8c88`  |
| 1668   | Layout 2 | `498da47e8c88`  |
| 1659   | Layout 2 | `498da47e8c88`  |
| 1649   | Layout 2 | `498da47e8c88`  |
| 1642   | Layout 2 | `498da47e8c88`  |
| 1636   | Layout 2 | `498da47e8c88`  |
| 1628   | Layout 2 | `498da47e8c88`  |
| 1622   | Layout 2 | `498da47e8c88`  |
| 1614   | Layout 2 | `498da47e8c88`  |
| 1608   | Layout 2 | `498da47e8c88`  |
| 1602   | Layout 2 | `498da47e8c88`  |
| 1598   | Layout 2 | `498da47e8c88`  |
| 1594   | Layout 2 | `498da47e8c88`  |
| 1590   | Layout 1 | `498da47e8c88`  |
| 1587   | Layout 1 | `498da47e8c88`  |
| 1584   | Layout 1 | `498da47e8c88`  |
| 1579   | Layout 1 | `498da47e8c88`  |
| 1572   | Layout 1 | `498da47e8c88`  |
| 1565   | Layout 1 | `498da47e8c88`  |
| 1559   | Layout 1 | `498da47e8c88`  |
| 1554   | Layout 1 | `498da47e8c88`  |
| 1547   | Layout 1 | `498da47e8c88`  |
| 1537   | Layout 1 | `498da47e8c88`  |
| 1529   | Layout 1 | `498da47e8c88`  |
| 1524   | Layout 1 | `498da47e8c88`  |
| 1519   | Layout 1 | `498da47e8c88`  |
| 1509   | Layout 1 | `498da47e8c88`  |
| 1506   | Layout 1 | `498da47e8c88`  |
| 1504   | Layout 1 | `498da47e8c88`  |
| 1500   | Layout 1 | `498da47e8c88`  |
| 1493   | Layout 1 | `498da47e8c88`  |
| 1489   | Layout 1 | `498da47e8c88`  |
| 1485   | Layout 1 | `498da47e8c88`  |
| 1481   | Layout 1 | `498da47e8c88`  |
| 1474   | Layout 1 | `498da47e8c88`  |
| 1466   | Layout 1 | `498da47e8c88`  |
| 1462   | Layout 1 | `498da47e8c88`  |
| 1459   | Layout 1 | `498da47e8c88`  |
| 1453   | Layout 1 | `498da47e8c88`  |
| 1450   | Layout 1 | `498da47e8c88`  |
| 1445   | Layout 1 | `498da47e8c88`  |
| 1439   | Layout 1 | `498da47e8c88`  |
| 1433   | Layout 1 | `498da47e8c88`  |
| 1430   | Layout 1 | `498da47e8c88`  |
| 1426   | Layout 1 | `498da47e8c88`  |
| 1421   | Layout 1 | `498da47e8c88`  |
| 1417   | Layout 1 | `498da47e8c88`  |
| 1416   | Layout 1 | `498da47e8c88`  |
| 1409   | Layout 1 | `498da47e8c88`  |
| 1405   | Layout 1 | `498da47e8c88`  |
| 1401   | Layout 1 | `498da47e8c88`  |
| 1396   | Layout 1 | `498da47e8c88`  |
| 1391   | Layout 1 | `498da47e8c88`  |
| 1390   | Layout 1 | `498da47e8c88`  |
| 1386   | Layout 1 | `498da47e8c88`  |
| 1381   | Layout 1 | `498da47e8c88`  |
| 1379   | Layout 1 | `498da47e8c88`  |
| 1372   | Layout 1 | `498da47e8c88`  |
| 1366   | Layout 1 | `498da47e8c88`  |
| 1364   | Layout 1 | `498da47e8c88`  |
| 1363   | Layout 1 | `498da47e8c88`  |
| 1360   | Layout 1 | `498da47e8c88`  |
| 1358   | Layout 1 | `498da47e8c88`  |
| 1355   | Layout 1 | `498da47e8c88`  |
| 1351   | Layout 1 | `498da47e8c88`  |
| 1348   | Layout 1 | `498da47e8c88`  |
| 1346   | Layout 1 | `498da47e8c88`  |
| 1341   | Layout 1 | `498da47e8c88`  |
| 1340   | Layout 1 | `498da47e8c88`  |
| 1338   | Layout 1 | `498da47e8c88`  |
| 1335   | Layout 1 | `498da47e8c88`  |
| 1333   | Layout 1 | `498da47e8c88`  |
| 1329   | Layout 1 | `498da47e8c88`  |
| 1327   | Layout 1 | `498da47e8c88`  |
| 1324   | Layout 3 | `498da47e8c88`  |
| 1321   | Layout 3 | `498da47e8c88`  |
| 1319   | No file  | `498da47e8c88`  |
| 1318   | No file  | `498da47e8c88`  |
| 1316   | No file  | `498da47e8c88`  |
| 1313   | No file  | `498da47e8c88`  |
| 1311   | No file  | `498da47e8c88`  |
| 1309   | No file  | `498da47e8c88`  |
| 1304   | No file  | `498da47e8c88`  |
| 1292   | No file  | `498da47e8c88`  |
| 1286   | No file  | `498da47e8c88`  |
| 1280   | No file  | `498da47e8c88`  |
| 1276   | No file  | `498da47e8c88`  |
| 1267   | No file  | `498da47e8c88`  |
| 1261   | No file  | `498da47e8c88`  |
| 1256   | No file  | `498da47e8c88`  |
| 1250   | No file  | `498da47e8c88`  |
| 1246   | No file  | `498da47e8c88`  |
| 1239   | No file  | `498da47e8c88`  |
| 1230   | No file  | `498da47e8c88`  |
| 1226   | No file  | `498da47e8c88`  |
| 1220   | No file  | `498da47e8c88`  |
| 1217   | No file  | `498da47e8c88`  |
| 1211   | No file  | `498da47e8c88`  |
| 1210   | No file  | `498da47e8c88`  |
| 1208   | No file  | `498da47e8c88`  |
| 1203   | No file  | `498da47e8c88`  |
| 1197   | No file  | `498da47e8c88`  |
| 1194   | No file  | `498da47e8c88`  |
| 1192   | No file  | `498da47e8c88`  |
| 1187   | No file  | `498da47e8c88`  |
| 1183   | No file  | `498da47e8c88`  |
| 1177   | No file  | `498da47e8c88`  |
| 1173   | No file  | `498da47e8c88`  |
| 1167   | No file  | `498da47e8c88`  |
| 1164   | No file  | `498da47e8c88`  |
| 1156   | No file  | `498da47e8c88`  |
| 1149   | No file  | `498da47e8c88`  |
| 1144   | No file  | `498da47e8c88`  |
| 1137   | No file  | `498da47e8c88`  |
| 1132   | No file  | `498da47e8c88`  |
| 1127   | No file  | `498da47e8c88`  |
| 1122   | No file  | `498da47e8c88`  |
| 1118   | No file  | `498da47e8c88`  |
| 1114   | No file  | `498da47e8c88`  |
| 1109   | No file  | `498da47e8c88`  |
| 1102   | No file  | `498da47e8c88`  |
| 1096   | No file  | `498da47e8c88`  |
| 1088   | No file  | `498da47e8c88`  |
| 1081   | No file  | `498da47e8c88`  |
| 1076   | No file  | `498da47e8c88`  |
| 1069   | No file  | `498da47e8c88`  |
| 1064   | No file  | `498da47e8c88`  |
| 1058   | No file  | `498da47e8c88`  |
| 1051   | No file  | `498da47e8c88`  |
| 1044   | No file  | `498da47e8c88`  |
| 1036   | No file  | `498da47e8c88`  |
| 1026   | No file  | `498da47e8c88`  |
| 1016   | No file  | `498da47e8c88`  |
| 1009   | No file  | `498da47e8c88`  |
| 1005   | No file  | `498da47e8c88`  |
| 1000   | No file  | `498da47e8c88`  |
| 998    | No file  | `498da47e8c88`  |
| 990    | No file  | `498da47e8c88`  |
| 979    | No file  | `498da47e8c88`  |
| 972    | No file  | `498da47e8c88`  |
| 963    | No file  | `498da47e8c88`  |
| 955    | No file  | `498da47e8c88`  |
| 946    | No file  | `498da47e8c88`  |
| 938    | No file  | `498da47e8c88`  |
| 927    | No file  | `498da47e8c88`  |
| 911    | No file  | `498da47e8c88`  |
| 904    | No file  | `498da47e8c88`  |
| 899    | No file  | `498da47e8c88`  |
| 894    | No file  | `498da47e8c88`  |
| 885    | No file  | `498da47e8c88`  |
| 879    | No file  | `498da47e8c88`  |
| 872    | No file  | `498da47e8c88`  |
| 864    | No file  | `498da47e8c88`  |
| 855    | No file  | `498da47e8c88`  |
| 853    | No file  | `498da47e8c88`  |
| 845    | No file  | `498da47e8c88`  |
| 837    | No file  | `498da47e8c88`  |
| 829    | No file  | `498da47e8c88`  |
| 822    | No file  | `498da47e8c88`  |
| 814    | No file  | `498da47e8c88`  |
| 805    | No file  | `498da47e8c88`  |
| 794    | No file  | `498da47e8c88`  |
| 787    | No file  | `498da47e8c88`  |
| 780    | No file  | `498da47e8c88`  |
| 771    | No file  | `498da47e8c88`  |
| 760    | No file  | `498da47e8c88`  |
| 748    | No file  | `498da47e8c88`  |
| 741    | No file  | `498da47e8c88`  |
| 736    | No file  | `498da47e8c88`  |
| 731    | No file  | `498da47e8c88`  |
| 723    | No file  | `498da47e8c88`  |
| 711    | No file  | `498da47e8c88`  |
| 707    | No file  | `498da47e8c88`  |
| 697    | No file  | `498da47e8c88`  |
| 689    | No file  | `498da47e8c88`  |
| 683    | No file  | `498da47e8c88`  |
| 678    | No file  | `498da47e8c88`  |
| 670    | No file  | `498da47e8c88`  |
| 661    | No file  | `498da47e8c88`  |
| 656    | No file  | `498da47e8c88`  |
| 652    | No file  | `498da47e8c88`  |
| 643    | No file  | `498da47e8c88`  |
| 637    | No file  | `498da47e8c88`  |
| 630    | No file  | `498da47e8c88`  |
| 627    | No file  | `498da47e8c88`  |
| 621    | No file  | `498da47e8c88`  |
| 617    | No file  | `498da47e8c88`  |
| 615    | No file  | `498da47e8c88`  |
| 606    | No file  | `498da47e8c88`  |
| 599    | No file  | `498da47e8c88`  |
| 592    | No file  | `498da47e8c88`  |
| 586    | No file  | `498da47e8c88`  |
| 577    | No file  | `498da47e8c88`  |
| 569    | No file  | `498da47e8c88`  |
| 561    | No file  | `498da47e8c88`  |
| 554    | No file  | `498da47e8c88`  |
| 542    | No file  | `498da47e8c88`  |
| 532    | No file  | `498da47e8c88`  |
| 531    | No file  | `498da47e8c88`  |
| 526    | No file  | `498da47e8c88`  |
| 521    | No file  | `498da47e8c88`  |
| 517    | No file  | `498da47e8c88`  |
| 510    | No file  | `498da47e8c88`  |
| 508    | No file  | `498da47e8c88`  |
| 504    | No file  | `498da47e8c88`  |
| 497    | No file  | `498da47e8c88`  |
| 491    | No file  | `498da47e8c88`  |
| 485    | No file  | `498da47e8c88`  |
| 478    | No file  | `498da47e8c88`  |
| 472    | No file  | `498da47e8c88`  |
| 466    | No file  | `498da47e8c88`  |
| 457    | No file  | `498da47e8c88`  |
| 452    | No file  | `498da47e8c88`  |
| 449    | No file  | `498da47e8c88`  |
| 435    | No file  | `498da47e8c88`  |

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
| `+0x04` | u32  | item_key             | The item, a packed item key as in `itemsubgroup.dbss` (LOC type 0 name); see Open Questions |
| `+0x08` | u8   | purchase_subject     | `2` on 704 of 705 entries, `1` on one (client 3482); see Open Questions                   |
| `+0x09` | u32  | purchase_count_limit | How many the character or family can buy before the reset                                |
| `+0x0D` | u8   | reset_type           | When the count resets; see Reset Types                                                    |
| `+0x0E` | u32  | unknown_0e           | `0` on every entry (clients 1784, 3482 and 3537); see Open Questions                      |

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
| `+0x0C` | u32  | unknown_0e           |       |

## Layout 1

No `unknown_0e`: an entry is 12 bytes. Only the Entry differs from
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

The `LimitedItemSubGroup_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784 has the columns `ItemSubGroupKey`,
`ItemKey`, `EnchantLevel`, `PurchaseSubject`, `PurchaseCountLimit`,
`ResetType` and `ADSummary`, 322 rows. 313 of the 324 entries of the
client 1784 file have a row with the same subgroup and item.

| Field                | Column               | Same value (client 1784 file) |
| -------------------- | -------------------- | ----------------------------- |
| subgroup_key         | `ItemSubGroupKey`    | 313 of 313                    |
| item_key             | `ItemKey`            | 313 of 313                    |
| purchase_subject     | `PurchaseSubject`    | 313 of 313                    |
| purchase_count_limit | `PurchaseCountLimit` | 312 of 313                    |
| reset_type           | `ResetType`          | 313 of 313 (`Day` 260 as `1`, `Siege` 49 as `4`, `Week` 3 as `2`, `Month` 1 as `3`) |

The client 1784 server dump names the sheet's checks
(`LimitedItemSubGroup_Table(ItemSubGroupKey : %#)`,
`(ItemKey : %#, EnchantLevel : %#)`, `ResetType(%#)`,
`PurchaseCountLimit(%#)`, `AdSummary`).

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

### Enchant Level and the Last Field

The sheet has seven columns and the entry six fields. `item_key` equals
the packed item keys of `itemsubgroup.dbss`, which hold the enhancement
level in the top byte, but every `item_key` has a top byte of `0` and
every sheet `EnchantLevel` is `0`, so the data cannot tell whether the
level is in `item_key` or in `unknown_0e`. If the level is packed,
`unknown_0e` would be the `ADSummary` text, whose cells are all
`<null>`; the string table is empty on both clients. Clients 1348 and
1485 have no `unknown_0e` at all (Layout 1).
