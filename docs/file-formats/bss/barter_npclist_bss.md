# `barter_npclist.bss` Format

## Purpose

Lists the barter NPCs of the Great Ocean: one row per barter region (the island, port or ship where the barter happens) with the NPC who trades there. The barter windows key everything by that region key (`ToClient_barterWrapper(RegionKey(regionKey))` in `panel_window_barterinfosearch_2.luac`), so this table is what ties a barter region to its NPC.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `barter_npclist.bss` | 566   | 91 Row  | 6         |
| 1      | 1239 to 3537   | `barter_npclist.bss` | 384   | 91 Row  | 4         |

| Layout | File                 | Known          | Unknown    |
| ------ | -------------------- | -------------- | ---------- |
| 2      | `barter_npclist.bss` | 566 B (100.0%) | 0 B (0.0%) |
| 1      | `barter_npclist.bss` | 384 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `b3bb55f23ec1`  |
| 3561   | Layout 2 | `b3bb55f23ec1`  |
| 3537   | Layout 1 | `b3bb55f23ec1`  |
| 3483   | Layout 1 | `b3bb55f23ec1`  |
| 3482   | Layout 1 | `b3bb55f23ec1`  |
| 3474   | Layout 1 | `b3bb55f23ec1`  |
| 3473   | Layout 1 | `b3bb55f23ec1`  |
| 3464   | Layout 1 | `b3bb55f23ec1`  |
| 3458   | Layout 1 | `b3bb55f23ec1`  |
| 3454   | Layout 1 | `b3bb55f23ec1`  |
| 3444   | Layout 1 | `b3bb55f23ec1`  |
| 3435   | Layout 1 | `b3bb55f23ec1`  |
| 3426   | Layout 1 | `b3bb55f23ec1`  |
| 3418   | Layout 1 | `b3bb55f23ec1`  |
| 3412   | Layout 1 | `b3bb55f23ec1`  |
| 3402   | Layout 1 | `b3bb55f23ec1`  |
| 3396   | Layout 1 | `b3bb55f23ec1`  |
| 3387   | Layout 1 | `b3bb55f23ec1`  |
| 3381   | Layout 1 | `b3bb55f23ec1`  |
| 3373   | Layout 1 | `b3bb55f23ec1`  |
| 3364   | Layout 1 | `b3bb55f23ec1`  |
| 3356   | Layout 1 | `b3bb55f23ec1`  |
| 3349   | Layout 1 | `b3bb55f23ec1`  |
| 3342   | Layout 1 | `b3bb55f23ec1`  |
| 3335   | Layout 1 | `b3bb55f23ec1`  |
| 3326   | Layout 1 | `b3bb55f23ec1`  |
| 3321   | Layout 1 | `b3bb55f23ec1`  |
| 3314   | Layout 1 | `b3bb55f23ec1`  |
| 3303   | Layout 1 | `b3bb55f23ec1`  |
| 3302   | Layout 1 | `b3bb55f23ec1`  |
| 3293   | Layout 1 | `b3bb55f23ec1`  |
| 3283   | Layout 1 | `b3bb55f23ec1`  |
| 3275   | Layout 1 | `b3bb55f23ec1`  |
| 3267   | Layout 1 | `b3bb55f23ec1`  |
| 3258   | Layout 1 | `b3bb55f23ec1`  |
| 3251   | Layout 1 | `b3bb55f23ec1`  |
| 3242   | Layout 1 | `b3bb55f23ec1`  |
| 3235   | Layout 1 | `b3bb55f23ec1`  |
| 3229   | Layout 1 | `b3bb55f23ec1`  |
| 3212   | Layout 1 | `b3bb55f23ec1`  |
| 3203   | Layout 1 | `b3bb55f23ec1`  |
| 3193   | Layout 1 | `b3bb55f23ec1`  |
| 3186   | Layout 1 | `b3bb55f23ec1`  |
| 3177   | Layout 1 | `b3bb55f23ec1`  |
| 3169   | Layout 1 | `b3bb55f23ec1`  |
| 3158   | Layout 1 | `b3bb55f23ec1`  |
| 3151   | Layout 1 | `b3bb55f23ec1`  |
| 3144   | Layout 1 | `b3bb55f23ec1`  |
| 3133   | Layout 1 | `b3bb55f23ec1`  |
| 3125   | Layout 1 | `b3bb55f23ec1`  |
| 3118   | Layout 1 | `b3bb55f23ec1`  |
| 3111   | Layout 1 | `b3bb55f23ec1`  |
| 3103   | Layout 1 | `b3bb55f23ec1`  |
| 3095   | Layout 1 | `b3bb55f23ec1`  |
| 3086   | Layout 1 | `b3bb55f23ec1`  |
| 3072   | Layout 1 | `b3bb55f23ec1`  |
| 3062   | Layout 1 | `b3bb55f23ec1`  |
| 3052   | Layout 1 | `b3bb55f23ec1`  |
| 3045   | Layout 1 | `b3bb55f23ec1`  |
| 3037   | Layout 1 | `b3bb55f23ec1`  |
| 3030   | Layout 1 | `b3bb55f23ec1`  |
| 3021   | Layout 1 | `b3bb55f23ec1`  |
| 3012   | Layout 1 | `b3bb55f23ec1`  |
| 3002   | Layout 1 | `b3bb55f23ec1`  |
| 2995   | Layout 1 | `b3bb55f23ec1`  |
| 2987   | Layout 1 | `b3bb55f23ec1`  |
| 2978   | Layout 1 | `b3bb55f23ec1`  |
| 2970   | Layout 1 | `b3bb55f23ec1`  |
| 2959   | Layout 1 | `b3bb55f23ec1`  |
| 2951   | Layout 1 | `b3bb55f23ec1`  |
| 2942   | Layout 1 | `b3bb55f23ec1`  |
| 2935   | Layout 1 | `b3bb55f23ec1`  |
| 2932   | Layout 1 | `b3bb55f23ec1`  |
| 2923   | Layout 1 | `b3bb55f23ec1`  |
| 2919   | Layout 1 | `b3bb55f23ec1`  |
| 2907   | Layout 1 | `b3bb55f23ec1`  |
| 2900   | Layout 1 | `b3bb55f23ec1`  |
| 2891   | Layout 1 | `b3bb55f23ec1`  |
| 2882   | Layout 1 | `b3bb55f23ec1`  |
| 2872   | Layout 1 | `b3bb55f23ec1`  |
| 2863   | Layout 1 | `b3bb55f23ec1`  |
| 2855   | Layout 1 | `b3bb55f23ec1`  |
| 2849   | Layout 1 | `b3bb55f23ec1`  |
| 2844   | Layout 1 | `b3bb55f23ec1`  |
| 2834   | Layout 1 | `b3bb55f23ec1`  |
| 2825   | Layout 1 | `b3bb55f23ec1`  |
| 2819   | Layout 1 | `b3bb55f23ec1`  |
| 2811   | Layout 1 | `b3bb55f23ec1`  |
| 2803   | Layout 1 | `b3bb55f23ec1`  |
| 2794   | Layout 1 | `b3bb55f23ec1`  |
| 2783   | Layout 1 | `b3bb55f23ec1`  |
| 2774   | Layout 1 | `b3bb55f23ec1`  |
| 2765   | Layout 1 | `b3bb55f23ec1`  |
| 2756   | Layout 1 | `b3bb55f23ec1`  |
| 2750   | Layout 1 | `b3bb55f23ec1`  |
| 2743   | Layout 1 | `b3bb55f23ec1`  |
| 2736   | Layout 1 | `b3bb55f23ec1`  |
| 2726   | Layout 1 | `b3bb55f23ec1`  |
| 2717   | Layout 1 | `b3bb55f23ec1`  |
| 2709   | Layout 1 | `b3bb55f23ec1`  |
| 2703   | Layout 1 | `b3bb55f23ec1`  |
| 2695   | Layout 1 | `b3bb55f23ec1`  |
| 2684   | Layout 1 | `b3bb55f23ec1`  |
| 2672   | Layout 1 | `b3bb55f23ec1`  |
| 2665   | Layout 1 | `b3bb55f23ec1`  |
| 2657   | Layout 1 | `b3bb55f23ec1`  |
| 2649   | Layout 1 | `b3bb55f23ec1`  |
| 2644   | Layout 1 | `b3bb55f23ec1`  |
| 2637   | Layout 1 | `b3bb55f23ec1`  |
| 2629   | Layout 1 | `b3bb55f23ec1`  |
| 2619   | Layout 1 | `b3bb55f23ec1`  |
| 2612   | Layout 1 | `b3bb55f23ec1`  |
| 2606   | Layout 1 | `b3bb55f23ec1`  |
| 2602   | Layout 1 | `b3bb55f23ec1`  |
| 2601   | Layout 1 | `b3bb55f23ec1`  |
| 2592   | Layout 1 | `b3bb55f23ec1`  |
| 2583   | Layout 1 | `b3bb55f23ec1`  |
| 2575   | Layout 1 | `b3bb55f23ec1`  |
| 2567   | Layout 1 | `b3bb55f23ec1`  |
| 2560   | Layout 1 | `b3bb55f23ec1`  |
| 2553   | Layout 1 | `b3bb55f23ec1`  |
| 2545   | Layout 1 | `b3bb55f23ec1`  |
| 2538   | Layout 1 | `b3bb55f23ec1`  |
| 2529   | Layout 1 | `b3bb55f23ec1`  |
| 2519   | Layout 1 | `b3bb55f23ec1`  |
| 2513   | Layout 1 | `b3bb55f23ec1`  |
| 2510   | Layout 1 | `b3bb55f23ec1`  |
| 2507   | Layout 1 | `b3bb55f23ec1`  |
| 2503   | Layout 1 | `b3bb55f23ec1`  |
| 2498   | Layout 1 | `b3bb55f23ec1`  |
| 2492   | Layout 1 | `b3bb55f23ec1`  |
| 2487   | Layout 1 | `b3bb55f23ec1`  |
| 2480   | Layout 1 | `b3bb55f23ec1`  |
| 2474   | Layout 1 | `b3bb55f23ec1`  |
| 2468   | Layout 1 | `b3bb55f23ec1`  |
| 2460   | Layout 1 | `b3bb55f23ec1`  |
| 2453   | Layout 1 | `b3bb55f23ec1`  |
| 2444   | Layout 1 | `b3bb55f23ec1`  |
| 2438   | Layout 1 | `b3bb55f23ec1`  |
| 2434   | Layout 1 | `b3bb55f23ec1`  |
| 2429   | Layout 1 | `b3bb55f23ec1`  |
| 2421   | Layout 1 | `b3bb55f23ec1`  |
| 2414   | Layout 1 | `b3bb55f23ec1`  |
| 2407   | Layout 1 | `b3bb55f23ec1`  |
| 2401   | Layout 1 | `b3bb55f23ec1`  |
| 2397   | Layout 1 | `b3bb55f23ec1`  |
| 2393   | Layout 1 | `b3bb55f23ec1`  |
| 2384   | Layout 1 | `b3bb55f23ec1`  |
| 2378   | Layout 1 | `b3bb55f23ec1`  |
| 2372   | Layout 1 | `b3bb55f23ec1`  |
| 2358   | Layout 1 | `b3bb55f23ec1`  |
| 2352   | Layout 1 | `b3bb55f23ec1`  |
| 2347   | Layout 1 | `b3bb55f23ec1`  |
| 2343   | Layout 1 | `b3bb55f23ec1`  |
| 2335   | Layout 1 | `b3bb55f23ec1`  |
| 2327   | Layout 1 | `b3bb55f23ec1`  |
| 2324   | Layout 1 | `b3bb55f23ec1`  |
| 2319   | Layout 1 | `b3bb55f23ec1`  |
| 2313   | Layout 1 | `b3bb55f23ec1`  |
| 2308   | Layout 1 | `b3bb55f23ec1`  |
| 2302   | Layout 1 | `b3bb55f23ec1`  |
| 2295   | Layout 1 | `b3bb55f23ec1`  |
| 2290   | Layout 1 | `b3bb55f23ec1`  |
| 2284   | Layout 1 | `b3bb55f23ec1`  |
| 2276   | Layout 1 | `b3bb55f23ec1`  |
| 2269   | Layout 1 | `b3bb55f23ec1`  |
| 2259   | Layout 1 | `b3bb55f23ec1`  |
| 2250   | Layout 1 | `b3bb55f23ec1`  |
| 2243   | Layout 1 | `b3bb55f23ec1`  |
| 2235   | Layout 1 | `b3bb55f23ec1`  |
| 2229   | Layout 1 | `b3bb55f23ec1`  |
| 2224   | Layout 1 | `b3bb55f23ec1`  |
| 2218   | Layout 1 | `b3bb55f23ec1`  |
| 2215   | Layout 1 | `b3bb55f23ec1`  |
| 2207   | Layout 1 | `b3bb55f23ec1`  |
| 2203   | Layout 1 | `b3bb55f23ec1`  |
| 2196   | Layout 1 | `b3bb55f23ec1`  |
| 2192   | Layout 1 | `b3bb55f23ec1`  |
| 2189   | Layout 1 | `b3bb55f23ec1`  |
| 2183   | Layout 1 | `b3bb55f23ec1`  |
| 2179   | Layout 1 | `b3bb55f23ec1`  |
| 2171   | Layout 1 | `b3bb55f23ec1`  |
| 2163   | Layout 1 | `b3bb55f23ec1`  |
| 2156   | Layout 1 | `b3bb55f23ec1`  |
| 2151   | Layout 1 | `b3bb55f23ec1`  |
| 2147   | Layout 1 | `b3bb55f23ec1`  |
| 2142   | Layout 1 | `b3bb55f23ec1`  |
| 2138   | Layout 1 | `b3bb55f23ec1`  |
| 2134   | Layout 1 | `b3bb55f23ec1`  |
| 2130   | Layout 1 | `b3bb55f23ec1`  |
| 2122   | Layout 1 | `b3bb55f23ec1`  |
| 2107   | Layout 1 | `b3bb55f23ec1`  |
| 2098   | Layout 1 | `b3bb55f23ec1`  |
| 2089   | Layout 1 | `b3bb55f23ec1`  |
| 2081   | Layout 1 | `b3bb55f23ec1`  |
| 2073   | Layout 1 | `b3bb55f23ec1`  |
| 2067   | Layout 1 | `b3bb55f23ec1`  |
| 2063   | Layout 1 | `b3bb55f23ec1`  |
| 2059   | Layout 1 | `b3bb55f23ec1`  |
| 2052   | Layout 1 | `b3bb55f23ec1`  |
| 2044   | Layout 1 | `b3bb55f23ec1`  |
| 2039   | Layout 1 | `b3bb55f23ec1`  |
| 2032   | Layout 1 | `b3bb55f23ec1`  |
| 2025   | Layout 1 | `b3bb55f23ec1`  |
| 2011   | Layout 1 | `b3bb55f23ec1`  |
| 2005   | Layout 1 | `b3bb55f23ec1`  |
| 2000   | Layout 1 | `b3bb55f23ec1`  |
| 1996   | Layout 1 | `b3bb55f23ec1`  |
| 1991   | Layout 1 | `b3bb55f23ec1`  |
| 1985   | Layout 1 | `b3bb55f23ec1`  |
| 1980   | Layout 1 | `b3bb55f23ec1`  |
| 1969   | Layout 1 | `b3bb55f23ec1`  |
| 1964   | Layout 1 | `b3bb55f23ec1`  |
| 1958   | Layout 1 | `b3bb55f23ec1`  |
| 1950   | Layout 1 | `b3bb55f23ec1`  |
| 1945   | Layout 1 | `b3bb55f23ec1`  |
| 1937   | Layout 1 | `b3bb55f23ec1`  |
| 1933   | Layout 1 | `b3bb55f23ec1`  |
| 1927   | Layout 1 | `b3bb55f23ec1`  |
| 1921   | Layout 1 | `b3bb55f23ec1`  |
| 1914   | Layout 1 | `b3bb55f23ec1`  |
| 1908   | Layout 1 | `b3bb55f23ec1`  |
| 1897   | Layout 1 | `b3bb55f23ec1`  |
| 1892   | Layout 1 | `b3bb55f23ec1`  |
| 1886   | Layout 1 | `b3bb55f23ec1`  |
| 1881   | Layout 1 | `b3bb55f23ec1`  |
| 1871   | Layout 1 | `b3bb55f23ec1`  |
| 1866   | Layout 1 | `b3bb55f23ec1`  |
| 1862   | Layout 1 | `b3bb55f23ec1`  |
| 1854   | Layout 1 | `b3bb55f23ec1`  |
| 1846   | Layout 1 | `b3bb55f23ec1`  |
| 1838   | Layout 1 | `b3bb55f23ec1`  |
| 1832   | Layout 1 | `b3bb55f23ec1`  |
| 1826   | Layout 1 | `b3bb55f23ec1`  |
| 1822   | Layout 1 | `b3bb55f23ec1`  |
| 1818   | Layout 1 | `b3bb55f23ec1`  |
| 1804   | Layout 1 | `b3bb55f23ec1`  |
| 1794   | Layout 1 | `b3bb55f23ec1`  |
| 1790   | Layout 1 | `b3bb55f23ec1`  |
| 1784   | Layout 1 | `b3bb55f23ec1`  |
| 1774   | Layout 1 | `b3bb55f23ec1`  |
| 1771   | Layout 1 | `b3bb55f23ec1`  |
| 1762   | Layout 1 | `b3bb55f23ec1`  |
| 1759   | Layout 1 | `b3bb55f23ec1`  |
| 1754   | Layout 1 | `b3bb55f23ec1`  |
| 1749   | Layout 1 | `b3bb55f23ec1`  |
| 1743   | Layout 1 | `b3bb55f23ec1`  |
| 1737   | Layout 1 | `b3bb55f23ec1`  |
| 1731   | Layout 1 | `b3bb55f23ec1`  |
| 1725   | Layout 1 | `b3bb55f23ec1`  |
| 1717   | Layout 1 | `b3bb55f23ec1`  |
| 1710   | Layout 1 | `b3bb55f23ec1`  |
| 1704   | Layout 1 | `b3bb55f23ec1`  |
| 1698   | Layout 1 | `b3bb55f23ec1`  |
| 1690   | Layout 1 | `b3bb55f23ec1`  |
| 1685   | Layout 1 | `b3bb55f23ec1`  |
| 1680   | Layout 1 | `b3bb55f23ec1`  |
| 1674   | Layout 1 | `b3bb55f23ec1`  |
| 1668   | Layout 1 | `b3bb55f23ec1`  |
| 1659   | Layout 1 | `b3bb55f23ec1`  |
| 1649   | Layout 1 | `b3bb55f23ec1`  |
| 1642   | Layout 1 | `b3bb55f23ec1`  |
| 1636   | Layout 1 | `b3bb55f23ec1`  |
| 1628   | Layout 1 | `b3bb55f23ec1`  |
| 1622   | Layout 1 | `b3bb55f23ec1`  |
| 1614   | Layout 1 | `b3bb55f23ec1`  |
| 1608   | Layout 1 | `b3bb55f23ec1`  |
| 1602   | Layout 1 | `b3bb55f23ec1`  |
| 1598   | Layout 1 | `b3bb55f23ec1`  |
| 1594   | Layout 1 | `b3bb55f23ec1`  |
| 1590   | Layout 1 | `b3bb55f23ec1`  |
| 1587   | Layout 1 | `b3bb55f23ec1`  |
| 1584   | Layout 1 | `b3bb55f23ec1`  |
| 1579   | Layout 1 | `b3bb55f23ec1`  |
| 1572   | Layout 1 | `b3bb55f23ec1`  |
| 1565   | Layout 1 | `b3bb55f23ec1`  |
| 1559   | Layout 1 | `b3bb55f23ec1`  |
| 1554   | Layout 1 | `b3bb55f23ec1`  |
| 1547   | Layout 1 | `b3bb55f23ec1`  |
| 1537   | Layout 1 | `b3bb55f23ec1`  |
| 1529   | Layout 1 | `b3bb55f23ec1`  |
| 1524   | Layout 1 | `b3bb55f23ec1`  |
| 1519   | Layout 1 | `b3bb55f23ec1`  |
| 1509   | Layout 1 | `b3bb55f23ec1`  |
| 1506   | Layout 1 | `b3bb55f23ec1`  |
| 1504   | Layout 1 | `b3bb55f23ec1`  |
| 1500   | Layout 1 | `b3bb55f23ec1`  |
| 1493   | Layout 1 | `b3bb55f23ec1`  |
| 1489   | Layout 1 | `b3bb55f23ec1`  |
| 1485   | Layout 1 | `b3bb55f23ec1`  |
| 1481   | Layout 1 | `b3bb55f23ec1`  |
| 1474   | Layout 1 | `b3bb55f23ec1`  |
| 1466   | Layout 1 | `b3bb55f23ec1`  |
| 1462   | Layout 1 | `b3bb55f23ec1`  |
| 1459   | Layout 1 | `b3bb55f23ec1`  |
| 1453   | Layout 1 | `b3bb55f23ec1`  |
| 1450   | Layout 1 | `b3bb55f23ec1`  |
| 1445   | Layout 1 | `b3bb55f23ec1`  |
| 1439   | Layout 1 | `b3bb55f23ec1`  |
| 1433   | Layout 1 | `b3bb55f23ec1`  |
| 1430   | Layout 1 | `b3bb55f23ec1`  |
| 1426   | Layout 1 | `b3bb55f23ec1`  |
| 1421   | Layout 1 | `b3bb55f23ec1`  |
| 1417   | Layout 1 | `b3bb55f23ec1`  |
| 1416   | Layout 1 | `b3bb55f23ec1`  |
| 1409   | Layout 1 | `b3bb55f23ec1`  |
| 1405   | Layout 1 | `b3bb55f23ec1`  |
| 1401   | Layout 1 | `b3bb55f23ec1`  |
| 1396   | Layout 1 | `b3bb55f23ec1`  |
| 1391   | Layout 1 | `b3bb55f23ec1`  |
| 1390   | Layout 1 | `b3bb55f23ec1`  |
| 1386   | Layout 1 | `b3bb55f23ec1`  |
| 1381   | Layout 1 | `b3bb55f23ec1`  |
| 1379   | Layout 1 | `b3bb55f23ec1`  |
| 1372   | Layout 1 | `b3bb55f23ec1`  |
| 1366   | Layout 1 | `b3bb55f23ec1`  |
| 1364   | Layout 1 | `b3bb55f23ec1`  |
| 1363   | Layout 1 | `b3bb55f23ec1`  |
| 1360   | Layout 1 | `b3bb55f23ec1`  |
| 1358   | Layout 1 | `b3bb55f23ec1`  |
| 1355   | Layout 1 | `b3bb55f23ec1`  |
| 1351   | Layout 1 | `b3bb55f23ec1`  |
| 1348   | Layout 1 | `b3bb55f23ec1`  |
| 1346   | Layout 1 | `b3bb55f23ec1`  |
| 1341   | Layout 1 | `b3bb55f23ec1`  |
| 1340   | Layout 1 | `b3bb55f23ec1`  |
| 1338   | Layout 1 | `b3bb55f23ec1`  |
| 1335   | Layout 1 | `b3bb55f23ec1`  |
| 1333   | Layout 1 | `b3bb55f23ec1`  |
| 1329   | Layout 1 | `b3bb55f23ec1`  |
| 1327   | Layout 1 | `b3bb55f23ec1`  |
| 1324   | Layout 1 | `b3bb55f23ec1`  |
| 1321   | Layout 1 | `b3bb55f23ec1`  |
| 1319   | Layout 1 | `b3bb55f23ec1`  |
| 1318   | Layout 1 | `b3bb55f23ec1`  |
| 1316   | Layout 1 | `b3bb55f23ec1`  |
| 1313   | Layout 1 | `b3bb55f23ec1`  |
| 1311   | Layout 1 | `b3bb55f23ec1`  |
| 1309   | Layout 1 | `b3bb55f23ec1`  |
| 1304   | Layout 1 | `b3bb55f23ec1`  |
| 1292   | Layout 1 | `b3bb55f23ec1`  |
| 1286   | Layout 1 | `b3bb55f23ec1`  |
| 1280   | Layout 1 | `b3bb55f23ec1`  |
| 1276   | Layout 1 | `b3bb55f23ec1`  |
| 1267   | Layout 1 | `b3bb55f23ec1`  |
| 1261   | Layout 1 | `b3bb55f23ec1`  |
| 1256   | Layout 1 | `b3bb55f23ec1`  |
| 1250   | Layout 1 | `b3bb55f23ec1`  |
| 1246   | Layout 1 | `b3bb55f23ec1`  |
| 1239   | Layout 1 | `b3bb55f23ec1`  |
| 1230   | No file  | `b3bb55f23ec1`  |
| 1226   | No file  | `b3bb55f23ec1`  |
| 1220   | No file  | `b3bb55f23ec1`  |
| 1217   | No file  | `b3bb55f23ec1`  |
| 1211   | No file  | `b3bb55f23ec1`  |
| 1210   | No file  | `b3bb55f23ec1`  |
| 1208   | No file  | `b3bb55f23ec1`  |
| 1203   | No file  | `b3bb55f23ec1`  |
| 1197   | No file  | `b3bb55f23ec1`  |
| 1194   | No file  | `b3bb55f23ec1`  |
| 1192   | No file  | `b3bb55f23ec1`  |
| 1187   | No file  | `b3bb55f23ec1`  |
| 1183   | No file  | `b3bb55f23ec1`  |
| 1177   | No file  | `b3bb55f23ec1`  |
| 1173   | No file  | `b3bb55f23ec1`  |
| 1167   | No file  | `b3bb55f23ec1`  |
| 1164   | No file  | `b3bb55f23ec1`  |
| 1156   | No file  | `b3bb55f23ec1`  |
| 1149   | No file  | `b3bb55f23ec1`  |
| 1144   | No file  | `b3bb55f23ec1`  |
| 1137   | No file  | `b3bb55f23ec1`  |
| 1132   | No file  | `b3bb55f23ec1`  |
| 1127   | No file  | `b3bb55f23ec1`  |
| 1122   | No file  | `b3bb55f23ec1`  |
| 1118   | No file  | `b3bb55f23ec1`  |
| 1114   | No file  | `b3bb55f23ec1`  |
| 1109   | No file  | `b3bb55f23ec1`  |
| 1102   | No file  | `b3bb55f23ec1`  |
| 1096   | No file  | `b3bb55f23ec1`  |
| 1088   | No file  | `b3bb55f23ec1`  |
| 1081   | No file  | `b3bb55f23ec1`  |
| 1076   | No file  | `b3bb55f23ec1`  |
| 1069   | No file  | `b3bb55f23ec1`  |
| 1064   | No file  | `b3bb55f23ec1`  |
| 1058   | No file  | `b3bb55f23ec1`  |
| 1051   | No file  | `b3bb55f23ec1`  |
| 1044   | No file  | `b3bb55f23ec1`  |
| 1036   | No file  | `b3bb55f23ec1`  |
| 1026   | No file  | `b3bb55f23ec1`  |
| 1016   | No file  | `b3bb55f23ec1`  |
| 1009   | No file  | `b3bb55f23ec1`  |
| 1005   | No file  | `b3bb55f23ec1`  |
| 1000   | No file  | `b3bb55f23ec1`  |
| 998    | No file  | `b3bb55f23ec1`  |
| 990    | No file  | `b3bb55f23ec1`  |
| 979    | No file  | `b3bb55f23ec1`  |
| 972    | No file  | `b3bb55f23ec1`  |
| 963    | No file  | `b3bb55f23ec1`  |
| 955    | No file  | `b3bb55f23ec1`  |
| 946    | No file  | `b3bb55f23ec1`  |
| 938    | No file  | `b3bb55f23ec1`  |
| 927    | No file  | `b3bb55f23ec1`  |
| 911    | No file  | `b3bb55f23ec1`  |
| 904    | No file  | `b3bb55f23ec1`  |
| 899    | No file  | `b3bb55f23ec1`  |
| 894    | No file  | `b3bb55f23ec1`  |
| 885    | No file  | `b3bb55f23ec1`  |
| 879    | No file  | `b3bb55f23ec1`  |
| 872    | No file  | `b3bb55f23ec1`  |
| 864    | No file  | `b3bb55f23ec1`  |
| 855    | No file  | `b3bb55f23ec1`  |
| 853    | No file  | `b3bb55f23ec1`  |
| 845    | No file  | `b3bb55f23ec1`  |
| 837    | No file  | `b3bb55f23ec1`  |
| 829    | No file  | `b3bb55f23ec1`  |
| 822    | No file  | `b3bb55f23ec1`  |
| 814    | No file  | `b3bb55f23ec1`  |
| 805    | No file  | `b3bb55f23ec1`  |
| 794    | No file  | `b3bb55f23ec1`  |
| 787    | No file  | `b3bb55f23ec1`  |
| 780    | No file  | `b3bb55f23ec1`  |
| 771    | No file  | `b3bb55f23ec1`  |
| 760    | No file  | `b3bb55f23ec1`  |
| 748    | No file  | `b3bb55f23ec1`  |
| 741    | No file  | `b3bb55f23ec1`  |
| 736    | No file  | `b3bb55f23ec1`  |
| 731    | No file  | `b3bb55f23ec1`  |
| 723    | No file  | `b3bb55f23ec1`  |
| 711    | No file  | `b3bb55f23ec1`  |
| 707    | No file  | `b3bb55f23ec1`  |
| 697    | No file  | `b3bb55f23ec1`  |
| 689    | No file  | `b3bb55f23ec1`  |
| 683    | No file  | `b3bb55f23ec1`  |
| 678    | No file  | `b3bb55f23ec1`  |
| 670    | No file  | `b3bb55f23ec1`  |
| 661    | No file  | `b3bb55f23ec1`  |
| 656    | No file  | `b3bb55f23ec1`  |
| 652    | No file  | `b3bb55f23ec1`  |
| 643    | No file  | `b3bb55f23ec1`  |
| 637    | No file  | `b3bb55f23ec1`  |
| 630    | No file  | `b3bb55f23ec1`  |
| 627    | No file  | `b3bb55f23ec1`  |
| 621    | No file  | `b3bb55f23ec1`  |
| 617    | No file  | `b3bb55f23ec1`  |
| 615    | No file  | `b3bb55f23ec1`  |
| 606    | No file  | `b3bb55f23ec1`  |
| 599    | No file  | `b3bb55f23ec1`  |
| 592    | No file  | `b3bb55f23ec1`  |
| 586    | No file  | `b3bb55f23ec1`  |
| 577    | No file  | `b3bb55f23ec1`  |
| 569    | No file  | `b3bb55f23ec1`  |
| 561    | No file  | `b3bb55f23ec1`  |
| 554    | No file  | `b3bb55f23ec1`  |
| 542    | No file  | `b3bb55f23ec1`  |
| 532    | No file  | `b3bb55f23ec1`  |
| 531    | No file  | `b3bb55f23ec1`  |
| 526    | No file  | `b3bb55f23ec1`  |
| 521    | No file  | `b3bb55f23ec1`  |
| 517    | No file  | `b3bb55f23ec1`  |
| 510    | No file  | `b3bb55f23ec1`  |
| 508    | No file  | `b3bb55f23ec1`  |
| 504    | No file  | `b3bb55f23ec1`  |
| 497    | No file  | `b3bb55f23ec1`  |
| 491    | No file  | `b3bb55f23ec1`  |
| 485    | No file  | `b3bb55f23ec1`  |
| 478    | No file  | `b3bb55f23ec1`  |
| 472    | No file  | `b3bb55f23ec1`  |
| 466    | No file  | `b3bb55f23ec1`  |
| 457    | No file  | `b3bb55f23ec1`  |
| 452    | No file  | `b3bb55f23ec1`  |
| 449    | No file  | `b3bb55f23ec1`  |
| 435    | No file  | `b3bb55f23ec1`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                          |
| --------------------- | -------- | --------------------------------------------- |
| `languagedata_en.loc` | Optional | Region names (type 17) and NPC names (type 6) |

All multi-byte values are little-endian unless noted otherwise.

## Layout 2

Client 3561 widened `character_id`, a character key, to a u32.

### File Layout

| Offset              | Type              | Field              | Notes                                                    |
| ------------------- | ----------------- | ------------------ | -------------------------------------------------------- |
| `+0x00`             | char[4]           | magic              | `PABR` (ASCII)                                           |
| `+0x04`             | u32               | record_count       | `91` on client 3464                                      |
| `+0x08`             | Row[record_count] | records            | See Row                                                  |
| `records+0x00`      | String Table      | string_table       | The PABR string table, present but empty                 |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`; equals `8 + 6 × count` |
| `string_table+0x04` | u32               | zero               | Always `0`                                               |

The file is `8 + 6 × count + 12` bytes. The parser rejects a file whose rows do not end exactly at `string_table_start`.

### Row (6 bytes)

| Offset  | Type | Field             | Notes                                                                 |
| ------- | ---- | ----------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | barter_region_key | `regioninfo.bss` region key; unique                                   |
| `+0x02` | u32  | character_id      | The barter NPC; unique, and its `characterfunction.dbss` record has a Maritime Trade button |

Rows are in neither key nor character order.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 1

`character_id` is a u16.

### Row (4 bytes)

| Offset  | Type | Field             | Notes                                                                 |
| ------- | ---- | ----------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | barter_region_key | |
| `+0x02` | u16  | character_id | |

## Notes

- On client 3464 the `maritime_trade` slot of [`characterfunction.dbss`](../dbss/characterfunction_dbss.md) stores the same key as `barter_region_key` for all 91 characters, and those 91 are the only characters with a non-zero `barter_region_key`.
- The regions (client 3464): 70 islands, Arehaza, 8 coastal ports (Olvia Coast, Epheria Sentry Post, Sausan Garrison Wharf, Grándiha, Starry Midnight Port, Sanctuary Coastal Outpost, Dallae Pier, Crow's Nest) and 12 ship regions. Lema Island, Iliya Island and Arehaza are `MinorTown`, the others `Hunting`. The ship regions belong to characters 50814 to 50827 (Crow Merchants' Vessel, Old Moon Guild's Carrack, Wandering Merchant's Ship, Cholace Chico's Pirate Union and eight wrecks and rafts). The 12 ship regions are the only ones with `regioninfo.bss` `is_ocean` set.
- The other barter tables are [barter_normal](barter_normal_bss.md), [barter_special](barter_special_bss.md), [bartersubgroup](bartersubgroup_bss.md), [barterlifelevelinfo](barterlifelevelinfo_bss.md) and [barterresetoption](barterresetoption_bss.md). Both region lists of `barter_normal.bss` hold the 91 region keys of this file (client 3474).
