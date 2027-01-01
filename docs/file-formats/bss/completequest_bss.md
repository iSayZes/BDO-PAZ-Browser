# `completequest.bss` Format

## Purpose

The NPC dialog that takes each quest (the turn-in): one 8-byte row per quest with the quest key, the NPC's character key and the dialog index. `dialog_index << 16 | npc_id` is the `detail_dialog.dbss` key of the dialog, and the same value is `complete_dialog_key` at `+0x04` of the quest's `quest.dbss` record. The layout is that of [acceptquest_bss.md](acceptquest_bss.md), which holds the dialog that gives the quest.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                | Bytes   | Records                   | Row bytes |
| ------ | -------------- | ------------------- | ------- | ------------------------- | --------- |
| 2      | 3561 and later | `completequest.bss` | 186,650 | 18,663 Complete Quest Row | 10        |
| 1      | 972 to 3537    | `completequest.bss` | 148,204 | 18,523 Complete Quest Row | 8         |

| Layout | File                | Known              | Unknown    |
| ------ | ------------------- | ------------------ | ---------- |
| 2      | `completequest.bss` | 186,650 B (100.0%) | 0 B (0.0%) |
| 1      | `completequest.bss` | 148,204 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `e4ab2638a78c`  |
| 3561   | Layout 2 | `e4ab2638a78c`  |
| 3537   | Layout 1 | `e4ab2638a78c`  |
| 3483   | Layout 1 | `e4ab2638a78c`  |
| 3482   | Layout 1 | `e4ab2638a78c`  |
| 3474   | Layout 1 | `e4ab2638a78c`  |
| 3473   | Layout 1 | `e4ab2638a78c`  |
| 3464   | Layout 1 | `e4ab2638a78c`  |
| 3458   | Layout 1 | `e4ab2638a78c`  |
| 3454   | Layout 1 | `e4ab2638a78c`  |
| 3444   | Layout 1 | `e4ab2638a78c`  |
| 3435   | Layout 1 | `e4ab2638a78c`  |
| 3426   | Layout 1 | `e4ab2638a78c`  |
| 3418   | Layout 1 | `e4ab2638a78c`  |
| 3412   | Layout 1 | `e4ab2638a78c`  |
| 3402   | Layout 1 | `e4ab2638a78c`  |
| 3396   | Layout 1 | `e4ab2638a78c`  |
| 3387   | Layout 1 | `e4ab2638a78c`  |
| 3381   | Layout 1 | `e4ab2638a78c`  |
| 3373   | Layout 1 | `e4ab2638a78c`  |
| 3364   | Layout 1 | `e4ab2638a78c`  |
| 3356   | Layout 1 | `e4ab2638a78c`  |
| 3349   | Layout 1 | `e4ab2638a78c`  |
| 3342   | Layout 1 | `e4ab2638a78c`  |
| 3335   | Layout 1 | `e4ab2638a78c`  |
| 3326   | Layout 1 | `e4ab2638a78c`  |
| 3321   | Layout 1 | `e4ab2638a78c`  |
| 3314   | Layout 1 | `e4ab2638a78c`  |
| 3303   | Layout 1 | `e4ab2638a78c`  |
| 3302   | Layout 1 | `e4ab2638a78c`  |
| 3293   | Layout 1 | `e4ab2638a78c`  |
| 3283   | Layout 1 | `e4ab2638a78c`  |
| 3275   | Layout 1 | `e4ab2638a78c`  |
| 3267   | Layout 1 | `e4ab2638a78c`  |
| 3258   | Layout 1 | `e4ab2638a78c`  |
| 3251   | Layout 1 | `e4ab2638a78c`  |
| 3242   | Layout 1 | `e4ab2638a78c`  |
| 3235   | Layout 1 | `e4ab2638a78c`  |
| 3229   | Layout 1 | `e4ab2638a78c`  |
| 3212   | Layout 1 | `e4ab2638a78c`  |
| 3203   | Layout 1 | `e4ab2638a78c`  |
| 3193   | Layout 1 | `e4ab2638a78c`  |
| 3186   | Layout 1 | `e4ab2638a78c`  |
| 3177   | Layout 1 | `e4ab2638a78c`  |
| 3169   | Layout 1 | `e4ab2638a78c`  |
| 3158   | Layout 1 | `e4ab2638a78c`  |
| 3151   | Layout 1 | `e4ab2638a78c`  |
| 3144   | Layout 1 | `e4ab2638a78c`  |
| 3133   | Layout 1 | `e4ab2638a78c`  |
| 3125   | Layout 1 | `e4ab2638a78c`  |
| 3118   | Layout 1 | `e4ab2638a78c`  |
| 3111   | Layout 1 | `e4ab2638a78c`  |
| 3103   | Layout 1 | `e4ab2638a78c`  |
| 3095   | Layout 1 | `e4ab2638a78c`  |
| 3086   | Layout 1 | `e4ab2638a78c`  |
| 3072   | Layout 1 | `e4ab2638a78c`  |
| 3062   | Layout 1 | `e4ab2638a78c`  |
| 3052   | Layout 1 | `e4ab2638a78c`  |
| 3045   | Layout 1 | `e4ab2638a78c`  |
| 3037   | Layout 1 | `e4ab2638a78c`  |
| 3030   | Layout 1 | `e4ab2638a78c`  |
| 3021   | Layout 1 | `e4ab2638a78c`  |
| 3012   | Layout 1 | `e4ab2638a78c`  |
| 3002   | Layout 1 | `e4ab2638a78c`  |
| 2995   | Layout 1 | `e4ab2638a78c`  |
| 2987   | Layout 1 | `e4ab2638a78c`  |
| 2978   | Layout 1 | `e4ab2638a78c`  |
| 2970   | Layout 1 | `e4ab2638a78c`  |
| 2959   | Layout 1 | `e4ab2638a78c`  |
| 2951   | Layout 1 | `e4ab2638a78c`  |
| 2942   | Layout 1 | `e4ab2638a78c`  |
| 2935   | Layout 1 | `e4ab2638a78c`  |
| 2932   | Layout 1 | `e4ab2638a78c`  |
| 2923   | Layout 1 | `e4ab2638a78c`  |
| 2919   | Layout 1 | `e4ab2638a78c`  |
| 2907   | Layout 1 | `e4ab2638a78c`  |
| 2900   | Layout 1 | `e4ab2638a78c`  |
| 2891   | Layout 1 | `e4ab2638a78c`  |
| 2882   | Layout 1 | `e4ab2638a78c`  |
| 2872   | Layout 1 | `e4ab2638a78c`  |
| 2863   | Layout 1 | `e4ab2638a78c`  |
| 2855   | Layout 1 | `e4ab2638a78c`  |
| 2849   | Layout 1 | `e4ab2638a78c`  |
| 2844   | Layout 1 | `e4ab2638a78c`  |
| 2834   | Layout 1 | `e4ab2638a78c`  |
| 2825   | Layout 1 | `e4ab2638a78c`  |
| 2819   | Layout 1 | `e4ab2638a78c`  |
| 2811   | Layout 1 | `e4ab2638a78c`  |
| 2803   | Layout 1 | `e4ab2638a78c`  |
| 2794   | Layout 1 | `e4ab2638a78c`  |
| 2783   | Layout 1 | `e4ab2638a78c`  |
| 2774   | Layout 1 | `e4ab2638a78c`  |
| 2765   | Layout 1 | `e4ab2638a78c`  |
| 2756   | Layout 1 | `e4ab2638a78c`  |
| 2750   | Layout 1 | `e4ab2638a78c`  |
| 2743   | Layout 1 | `e4ab2638a78c`  |
| 2736   | Layout 1 | `e4ab2638a78c`  |
| 2726   | Layout 1 | `e4ab2638a78c`  |
| 2717   | Layout 1 | `e4ab2638a78c`  |
| 2709   | Layout 1 | `e4ab2638a78c`  |
| 2703   | Layout 1 | `e4ab2638a78c`  |
| 2695   | Layout 1 | `e4ab2638a78c`  |
| 2684   | Layout 1 | `e4ab2638a78c`  |
| 2672   | Layout 1 | `e4ab2638a78c`  |
| 2665   | Layout 1 | `e4ab2638a78c`  |
| 2657   | Layout 1 | `e4ab2638a78c`  |
| 2649   | Layout 1 | `e4ab2638a78c`  |
| 2644   | Layout 1 | `e4ab2638a78c`  |
| 2637   | Layout 1 | `e4ab2638a78c`  |
| 2629   | Layout 1 | `e4ab2638a78c`  |
| 2619   | Layout 1 | `e4ab2638a78c`  |
| 2612   | Layout 1 | `e4ab2638a78c`  |
| 2606   | Layout 1 | `e4ab2638a78c`  |
| 2602   | Layout 1 | `e4ab2638a78c`  |
| 2601   | Layout 1 | `e4ab2638a78c`  |
| 2592   | Layout 1 | `e4ab2638a78c`  |
| 2583   | Layout 1 | `e4ab2638a78c`  |
| 2575   | Layout 1 | `e4ab2638a78c`  |
| 2567   | Layout 1 | `e4ab2638a78c`  |
| 2560   | Layout 1 | `e4ab2638a78c`  |
| 2553   | Layout 1 | `e4ab2638a78c`  |
| 2545   | Layout 1 | `e4ab2638a78c`  |
| 2538   | Layout 1 | `e4ab2638a78c`  |
| 2529   | Layout 1 | `e4ab2638a78c`  |
| 2519   | Layout 1 | `e4ab2638a78c`  |
| 2513   | Layout 1 | `e4ab2638a78c`  |
| 2510   | Layout 1 | `e4ab2638a78c`  |
| 2507   | Layout 1 | `e4ab2638a78c`  |
| 2503   | Layout 1 | `e4ab2638a78c`  |
| 2498   | Layout 1 | `e4ab2638a78c`  |
| 2492   | Layout 1 | `e4ab2638a78c`  |
| 2487   | Layout 1 | `e4ab2638a78c`  |
| 2480   | Layout 1 | `e4ab2638a78c`  |
| 2474   | Layout 1 | `e4ab2638a78c`  |
| 2468   | Layout 1 | `e4ab2638a78c`  |
| 2460   | Layout 1 | `e4ab2638a78c`  |
| 2453   | Layout 1 | `e4ab2638a78c`  |
| 2444   | Layout 1 | `e4ab2638a78c`  |
| 2438   | Layout 1 | `e4ab2638a78c`  |
| 2434   | Layout 1 | `e4ab2638a78c`  |
| 2429   | Layout 1 | `e4ab2638a78c`  |
| 2421   | Layout 1 | `e4ab2638a78c`  |
| 2414   | Layout 1 | `e4ab2638a78c`  |
| 2407   | Layout 1 | `e4ab2638a78c`  |
| 2401   | Layout 1 | `e4ab2638a78c`  |
| 2397   | Layout 1 | `e4ab2638a78c`  |
| 2393   | Layout 1 | `e4ab2638a78c`  |
| 2384   | Layout 1 | `e4ab2638a78c`  |
| 2378   | Layout 1 | `e4ab2638a78c`  |
| 2372   | Layout 1 | `e4ab2638a78c`  |
| 2358   | Layout 1 | `e4ab2638a78c`  |
| 2352   | Layout 1 | `e4ab2638a78c`  |
| 2347   | Layout 1 | `e4ab2638a78c`  |
| 2343   | Layout 1 | `e4ab2638a78c`  |
| 2335   | Layout 1 | `e4ab2638a78c`  |
| 2327   | Layout 1 | `e4ab2638a78c`  |
| 2324   | Layout 1 | `e4ab2638a78c`  |
| 2319   | Layout 1 | `e4ab2638a78c`  |
| 2313   | Layout 1 | `e4ab2638a78c`  |
| 2308   | Layout 1 | `e4ab2638a78c`  |
| 2302   | Layout 1 | `e4ab2638a78c`  |
| 2295   | Layout 1 | `e4ab2638a78c`  |
| 2290   | Layout 1 | `e4ab2638a78c`  |
| 2284   | Layout 1 | `e4ab2638a78c`  |
| 2276   | Layout 1 | `e4ab2638a78c`  |
| 2269   | Layout 1 | `e4ab2638a78c`  |
| 2259   | Layout 1 | `e4ab2638a78c`  |
| 2250   | Layout 1 | `e4ab2638a78c`  |
| 2243   | Layout 1 | `e4ab2638a78c`  |
| 2235   | Layout 1 | `e4ab2638a78c`  |
| 2229   | Layout 1 | `e4ab2638a78c`  |
| 2224   | Layout 1 | `e4ab2638a78c`  |
| 2218   | Layout 1 | `e4ab2638a78c`  |
| 2215   | Layout 1 | `e4ab2638a78c`  |
| 2207   | Layout 1 | `e4ab2638a78c`  |
| 2203   | Layout 1 | `e4ab2638a78c`  |
| 2196   | Layout 1 | `e4ab2638a78c`  |
| 2192   | Layout 1 | `e4ab2638a78c`  |
| 2189   | Layout 1 | `e4ab2638a78c`  |
| 2183   | Layout 1 | `e4ab2638a78c`  |
| 2179   | Layout 1 | `e4ab2638a78c`  |
| 2171   | Layout 1 | `e4ab2638a78c`  |
| 2163   | Layout 1 | `e4ab2638a78c`  |
| 2156   | Layout 1 | `e4ab2638a78c`  |
| 2151   | Layout 1 | `e4ab2638a78c`  |
| 2147   | Layout 1 | `e4ab2638a78c`  |
| 2142   | Layout 1 | `e4ab2638a78c`  |
| 2138   | Layout 1 | `e4ab2638a78c`  |
| 2134   | Layout 1 | `e4ab2638a78c`  |
| 2130   | Layout 1 | `e4ab2638a78c`  |
| 2122   | Layout 1 | `e4ab2638a78c`  |
| 2107   | Layout 1 | `e4ab2638a78c`  |
| 2098   | Layout 1 | `e4ab2638a78c`  |
| 2089   | Layout 1 | `e4ab2638a78c`  |
| 2081   | Layout 1 | `e4ab2638a78c`  |
| 2073   | Layout 1 | `e4ab2638a78c`  |
| 2067   | Layout 1 | `e4ab2638a78c`  |
| 2063   | Layout 1 | `e4ab2638a78c`  |
| 2059   | Layout 1 | `e4ab2638a78c`  |
| 2052   | Layout 1 | `e4ab2638a78c`  |
| 2044   | Layout 1 | `e4ab2638a78c`  |
| 2039   | Layout 1 | `e4ab2638a78c`  |
| 2032   | Layout 1 | `e4ab2638a78c`  |
| 2025   | Layout 1 | `e4ab2638a78c`  |
| 2011   | Layout 1 | `e4ab2638a78c`  |
| 2005   | Layout 1 | `e4ab2638a78c`  |
| 2000   | Layout 1 | `e4ab2638a78c`  |
| 1996   | Layout 1 | `e4ab2638a78c`  |
| 1991   | Layout 1 | `e4ab2638a78c`  |
| 1985   | Layout 1 | `e4ab2638a78c`  |
| 1980   | Layout 1 | `e4ab2638a78c`  |
| 1969   | Layout 1 | `e4ab2638a78c`  |
| 1964   | Layout 1 | `e4ab2638a78c`  |
| 1958   | Layout 1 | `e4ab2638a78c`  |
| 1950   | Layout 1 | `e4ab2638a78c`  |
| 1945   | Layout 1 | `e4ab2638a78c`  |
| 1937   | Layout 1 | `e4ab2638a78c`  |
| 1933   | Layout 1 | `e4ab2638a78c`  |
| 1927   | Layout 1 | `e4ab2638a78c`  |
| 1921   | Layout 1 | `e4ab2638a78c`  |
| 1914   | Layout 1 | `e4ab2638a78c`  |
| 1908   | Layout 1 | `e4ab2638a78c`  |
| 1897   | Layout 1 | `e4ab2638a78c`  |
| 1892   | Layout 1 | `e4ab2638a78c`  |
| 1886   | Layout 1 | `e4ab2638a78c`  |
| 1881   | Layout 1 | `e4ab2638a78c`  |
| 1871   | Layout 1 | `e4ab2638a78c`  |
| 1866   | Layout 1 | `e4ab2638a78c`  |
| 1862   | Layout 1 | `e4ab2638a78c`  |
| 1854   | Layout 1 | `e4ab2638a78c`  |
| 1846   | Layout 1 | `e4ab2638a78c`  |
| 1838   | Layout 1 | `e4ab2638a78c`  |
| 1832   | Layout 1 | `e4ab2638a78c`  |
| 1826   | Layout 1 | `e4ab2638a78c`  |
| 1822   | Layout 1 | `e4ab2638a78c`  |
| 1818   | Layout 1 | `e4ab2638a78c`  |
| 1804   | Layout 1 | `e4ab2638a78c`  |
| 1794   | Layout 1 | `e4ab2638a78c`  |
| 1790   | Layout 1 | `e4ab2638a78c`  |
| 1784   | Layout 1 | `e4ab2638a78c`  |
| 1774   | Layout 1 | `e4ab2638a78c`  |
| 1771   | Layout 1 | `e4ab2638a78c`  |
| 1762   | Layout 1 | `e4ab2638a78c`  |
| 1759   | Layout 1 | `e4ab2638a78c`  |
| 1754   | Layout 1 | `e4ab2638a78c`  |
| 1749   | Layout 1 | `e4ab2638a78c`  |
| 1743   | Layout 1 | `e4ab2638a78c`  |
| 1737   | Layout 1 | `e4ab2638a78c`  |
| 1731   | Layout 1 | `e4ab2638a78c`  |
| 1725   | Layout 1 | `e4ab2638a78c`  |
| 1717   | Layout 1 | `e4ab2638a78c`  |
| 1710   | Layout 1 | `e4ab2638a78c`  |
| 1704   | Layout 1 | `e4ab2638a78c`  |
| 1698   | Layout 1 | `e4ab2638a78c`  |
| 1690   | Layout 1 | `e4ab2638a78c`  |
| 1685   | Layout 1 | `e4ab2638a78c`  |
| 1680   | Layout 1 | `e4ab2638a78c`  |
| 1674   | Layout 1 | `e4ab2638a78c`  |
| 1668   | Layout 1 | `e4ab2638a78c`  |
| 1659   | Layout 1 | `e4ab2638a78c`  |
| 1649   | Layout 1 | `e4ab2638a78c`  |
| 1642   | Layout 1 | `e4ab2638a78c`  |
| 1636   | Layout 1 | `e4ab2638a78c`  |
| 1628   | Layout 1 | `e4ab2638a78c`  |
| 1622   | Layout 1 | `e4ab2638a78c`  |
| 1614   | Layout 1 | `e4ab2638a78c`  |
| 1608   | Layout 1 | `e4ab2638a78c`  |
| 1602   | Layout 1 | `e4ab2638a78c`  |
| 1598   | Layout 1 | `e4ab2638a78c`  |
| 1594   | Layout 1 | `e4ab2638a78c`  |
| 1590   | Layout 1 | `e4ab2638a78c`  |
| 1587   | Layout 1 | `e4ab2638a78c`  |
| 1584   | Layout 1 | `e4ab2638a78c`  |
| 1579   | Layout 1 | `e4ab2638a78c`  |
| 1572   | Layout 1 | `e4ab2638a78c`  |
| 1565   | Layout 1 | `e4ab2638a78c`  |
| 1559   | Layout 1 | `e4ab2638a78c`  |
| 1554   | Layout 1 | `e4ab2638a78c`  |
| 1547   | Layout 1 | `e4ab2638a78c`  |
| 1537   | Layout 1 | `e4ab2638a78c`  |
| 1529   | Layout 1 | `e4ab2638a78c`  |
| 1524   | Layout 1 | `e4ab2638a78c`  |
| 1519   | Layout 1 | `e4ab2638a78c`  |
| 1509   | Layout 1 | `e4ab2638a78c`  |
| 1506   | Layout 1 | `e4ab2638a78c`  |
| 1504   | Layout 1 | `e4ab2638a78c`  |
| 1500   | Layout 1 | `e4ab2638a78c`  |
| 1493   | Layout 1 | `e4ab2638a78c`  |
| 1489   | Layout 1 | `e4ab2638a78c`  |
| 1485   | Layout 1 | `e4ab2638a78c`  |
| 1481   | Layout 1 | `e4ab2638a78c`  |
| 1474   | Layout 1 | `e4ab2638a78c`  |
| 1466   | Layout 1 | `e4ab2638a78c`  |
| 1462   | Layout 1 | `e4ab2638a78c`  |
| 1459   | Layout 1 | `e4ab2638a78c`  |
| 1453   | Layout 1 | `e4ab2638a78c`  |
| 1450   | Layout 1 | `e4ab2638a78c`  |
| 1445   | Layout 1 | `e4ab2638a78c`  |
| 1439   | Layout 1 | `e4ab2638a78c`  |
| 1433   | Layout 1 | `e4ab2638a78c`  |
| 1430   | Layout 1 | `e4ab2638a78c`  |
| 1426   | Layout 1 | `e4ab2638a78c`  |
| 1421   | Layout 1 | `e4ab2638a78c`  |
| 1417   | Layout 1 | `e4ab2638a78c`  |
| 1416   | Layout 1 | `e4ab2638a78c`  |
| 1409   | Layout 1 | `e4ab2638a78c`  |
| 1405   | Layout 1 | `e4ab2638a78c`  |
| 1401   | Layout 1 | `e4ab2638a78c`  |
| 1396   | Layout 1 | `e4ab2638a78c`  |
| 1391   | Layout 1 | `e4ab2638a78c`  |
| 1390   | Layout 1 | `e4ab2638a78c`  |
| 1386   | Layout 1 | `e4ab2638a78c`  |
| 1381   | Layout 1 | `e4ab2638a78c`  |
| 1379   | Layout 1 | `e4ab2638a78c`  |
| 1372   | Layout 1 | `e4ab2638a78c`  |
| 1366   | Layout 1 | `e4ab2638a78c`  |
| 1364   | Layout 1 | `e4ab2638a78c`  |
| 1363   | Layout 1 | `e4ab2638a78c`  |
| 1360   | Layout 1 | `e4ab2638a78c`  |
| 1358   | Layout 1 | `e4ab2638a78c`  |
| 1355   | Layout 1 | `e4ab2638a78c`  |
| 1351   | Layout 1 | `e4ab2638a78c`  |
| 1348   | Layout 1 | `e4ab2638a78c`  |
| 1346   | Layout 1 | `e4ab2638a78c`  |
| 1341   | Layout 1 | `e4ab2638a78c`  |
| 1340   | Layout 1 | `e4ab2638a78c`  |
| 1338   | Layout 1 | `e4ab2638a78c`  |
| 1335   | Layout 1 | `e4ab2638a78c`  |
| 1333   | Layout 1 | `e4ab2638a78c`  |
| 1329   | Layout 1 | `e4ab2638a78c`  |
| 1327   | Layout 1 | `e4ab2638a78c`  |
| 1324   | Layout 1 | `e4ab2638a78c`  |
| 1321   | Layout 1 | `e4ab2638a78c`  |
| 1319   | Layout 1 | `e4ab2638a78c`  |
| 1318   | Layout 1 | `e4ab2638a78c`  |
| 1316   | Layout 1 | `e4ab2638a78c`  |
| 1313   | Layout 1 | `e4ab2638a78c`  |
| 1311   | Layout 1 | `e4ab2638a78c`  |
| 1309   | Layout 1 | `e4ab2638a78c`  |
| 1304   | Layout 1 | `e4ab2638a78c`  |
| 1292   | Layout 1 | `e4ab2638a78c`  |
| 1286   | Layout 1 | `e4ab2638a78c`  |
| 1280   | Layout 1 | `e4ab2638a78c`  |
| 1276   | Layout 1 | `e4ab2638a78c`  |
| 1267   | Layout 1 | `e4ab2638a78c`  |
| 1261   | Layout 1 | `e4ab2638a78c`  |
| 1256   | Layout 1 | `e4ab2638a78c`  |
| 1250   | Layout 1 | `e4ab2638a78c`  |
| 1246   | Layout 1 | `e4ab2638a78c`  |
| 1239   | Layout 1 | `e4ab2638a78c`  |
| 1230   | Layout 1 | `e4ab2638a78c`  |
| 1226   | Layout 1 | `e4ab2638a78c`  |
| 1220   | Layout 1 | `e4ab2638a78c`  |
| 1217   | Layout 1 | `e4ab2638a78c`  |
| 1211   | Layout 1 | `e4ab2638a78c`  |
| 1210   | Layout 1 | `e4ab2638a78c`  |
| 1208   | Layout 1 | `e4ab2638a78c`  |
| 1203   | Layout 1 | `e4ab2638a78c`  |
| 1197   | Layout 1 | `e4ab2638a78c`  |
| 1194   | Layout 1 | `e4ab2638a78c`  |
| 1192   | Layout 1 | `e4ab2638a78c`  |
| 1187   | Layout 1 | `e4ab2638a78c`  |
| 1183   | Layout 1 | `e4ab2638a78c`  |
| 1177   | Layout 1 | `e4ab2638a78c`  |
| 1173   | Layout 1 | `e4ab2638a78c`  |
| 1167   | Layout 1 | `e4ab2638a78c`  |
| 1164   | Layout 1 | `e4ab2638a78c`  |
| 1156   | Layout 1 | `e4ab2638a78c`  |
| 1149   | Layout 1 | `e4ab2638a78c`  |
| 1144   | Layout 1 | `e4ab2638a78c`  |
| 1137   | Layout 1 | `e4ab2638a78c`  |
| 1132   | Layout 1 | `e4ab2638a78c`  |
| 1127   | Layout 1 | `e4ab2638a78c`  |
| 1122   | Layout 1 | `e4ab2638a78c`  |
| 1118   | Layout 1 | `e4ab2638a78c`  |
| 1114   | Layout 1 | `e4ab2638a78c`  |
| 1109   | Layout 1 | `e4ab2638a78c`  |
| 1102   | Layout 1 | `e4ab2638a78c`  |
| 1096   | Layout 1 | `e4ab2638a78c`  |
| 1088   | Layout 1 | `e4ab2638a78c`  |
| 1081   | Layout 1 | `e4ab2638a78c`  |
| 1076   | Layout 1 | `e4ab2638a78c`  |
| 1069   | Layout 1 | `e4ab2638a78c`  |
| 1064   | Layout 1 | `e4ab2638a78c`  |
| 1058   | Layout 1 | `e4ab2638a78c`  |
| 1051   | Layout 1 | `e4ab2638a78c`  |
| 1044   | Layout 1 | `e4ab2638a78c`  |
| 1036   | Layout 1 | `e4ab2638a78c`  |
| 1026   | Layout 1 | `e4ab2638a78c`  |
| 1016   | Layout 1 | `e4ab2638a78c`  |
| 1009   | Layout 1 | `e4ab2638a78c`  |
| 1005   | Layout 1 | `e4ab2638a78c`  |
| 1000   | Layout 1 | `e4ab2638a78c`  |
| 998    | Layout 1 | `e4ab2638a78c`  |
| 990    | Layout 1 | `e4ab2638a78c`  |
| 979    | Layout 1 | `e4ab2638a78c`  |
| 972    | Layout 1 | `e4ab2638a78c`  |
| 963    | No file  | `e4ab2638a78c`  |
| 955    | No file  | `e4ab2638a78c`  |
| 946    | No file  | `e4ab2638a78c`  |
| 938    | No file  | `e4ab2638a78c`  |
| 927    | No file  | `e4ab2638a78c`  |
| 911    | No file  | `e4ab2638a78c`  |
| 904    | No file  | `e4ab2638a78c`  |
| 899    | No file  | `e4ab2638a78c`  |
| 894    | No file  | `e4ab2638a78c`  |
| 885    | No file  | `e4ab2638a78c`  |
| 879    | No file  | `e4ab2638a78c`  |
| 872    | No file  | `e4ab2638a78c`  |
| 864    | No file  | `e4ab2638a78c`  |
| 855    | No file  | `e4ab2638a78c`  |
| 853    | No file  | `e4ab2638a78c`  |
| 845    | No file  | `e4ab2638a78c`  |
| 837    | No file  | `e4ab2638a78c`  |
| 829    | No file  | `e4ab2638a78c`  |
| 822    | No file  | `e4ab2638a78c`  |
| 814    | No file  | `e4ab2638a78c`  |
| 805    | No file  | `e4ab2638a78c`  |
| 794    | No file  | `e4ab2638a78c`  |
| 787    | No file  | `e4ab2638a78c`  |
| 780    | No file  | `e4ab2638a78c`  |
| 771    | No file  | `e4ab2638a78c`  |
| 760    | No file  | `e4ab2638a78c`  |
| 748    | No file  | `e4ab2638a78c`  |
| 741    | No file  | `e4ab2638a78c`  |
| 736    | No file  | `e4ab2638a78c`  |
| 731    | No file  | `e4ab2638a78c`  |
| 723    | No file  | `e4ab2638a78c`  |
| 711    | No file  | `e4ab2638a78c`  |
| 707    | No file  | `e4ab2638a78c`  |
| 697    | No file  | `e4ab2638a78c`  |
| 689    | No file  | `e4ab2638a78c`  |
| 683    | No file  | `e4ab2638a78c`  |
| 678    | No file  | `e4ab2638a78c`  |
| 670    | No file  | `e4ab2638a78c`  |
| 661    | No file  | `e4ab2638a78c`  |
| 656    | No file  | `e4ab2638a78c`  |
| 652    | No file  | `e4ab2638a78c`  |
| 643    | No file  | `e4ab2638a78c`  |
| 637    | No file  | `e4ab2638a78c`  |
| 630    | No file  | `e4ab2638a78c`  |
| 627    | No file  | `e4ab2638a78c`  |
| 621    | No file  | `e4ab2638a78c`  |
| 617    | No file  | `e4ab2638a78c`  |
| 615    | No file  | `e4ab2638a78c`  |
| 606    | No file  | `e4ab2638a78c`  |
| 599    | No file  | `e4ab2638a78c`  |
| 592    | No file  | `e4ab2638a78c`  |
| 586    | No file  | `e4ab2638a78c`  |
| 577    | No file  | `e4ab2638a78c`  |
| 569    | No file  | `e4ab2638a78c`  |
| 561    | No file  | `e4ab2638a78c`  |
| 554    | No file  | `e4ab2638a78c`  |
| 542    | No file  | `e4ab2638a78c`  |
| 532    | No file  | `e4ab2638a78c`  |
| 531    | No file  | `e4ab2638a78c`  |
| 526    | No file  | `e4ab2638a78c`  |
| 521    | No file  | `e4ab2638a78c`  |
| 517    | No file  | `e4ab2638a78c`  |
| 510    | No file  | `e4ab2638a78c`  |
| 508    | No file  | `e4ab2638a78c`  |
| 504    | No file  | `e4ab2638a78c`  |
| 497    | No file  | `e4ab2638a78c`  |
| 491    | No file  | `e4ab2638a78c`  |
| 485    | No file  | `e4ab2638a78c`  |
| 478    | No file  | `e4ab2638a78c`  |
| 472    | No file  | `e4ab2638a78c`  |
| 466    | No file  | `e4ab2638a78c`  |
| 457    | No file  | `e4ab2638a78c`  |
| 452    | No file  | `e4ab2638a78c`  |
| 449    | No file  | `e4ab2638a78c`  |
| 435    | No file  | `e4ab2638a78c`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role |
| --------------------- | -------- | ---- |
| `languagedata_*.loc`  | Optional | Quest titles (type `18`), NPC names (type `6`) and the name the NPC shows in the dialog (type `38`, keyed `npc_id`, `dialog_index`) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `npc_id` to a u32.

### File Layout

| Offset              | Type                   | Field        | Notes |
| ------------------- | ---------------------- | ------------ | ----- |
| `+0x00`             | char[4]                | magic        | ASCII `PABR` |
| `+0x04`             | u32                    | count        | Number of rows; `19,267` on client 3464, the count of `allquestlist.bss` |
| `+0x08`             | Complete Quest Row[count] | rows         | See Complete Quest Row |
| `rows+0x00`         | String Table           | string_table | The PABR string table of `exploration.bss`, here with no strings |
| `string_table+0x00` | u32                    | rows_end     | `8 + count * 10`, where the rows end |
| `string_table+0x04` | u32                    | zero         | Always `0` |

The file is `8 + count * 10 + 12` bytes.

The rows are grouped by NPC: every NPC's rows form one run, and the rows without an NPC form one more. On client 3464 that is 2,024 runs for 2,023 NPCs plus the no-NPC run.

### Complete Quest Row (10 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u32  | npc_id         | Character key (`characterstatic.dbss`) of the NPC who takes the quest; `0` when the quest names none |
| `+0x04` | u16  | quest_chain_id | LOC type 18 `str_id1` |
| `+0x06` | u16  | quest_id       | LOC type 18 `str_id2` |
| `+0x08` | u16  | dialog_index   | The NPC's dialog: `dialog_index << 16 \| npc_id` is a `detail_dialog.dbss` and `base_dialog.dbss` key. `0` (the Black Spirit) or `1` when `npc_id` is `0`, except one row with `12` |

Derived packed quest ID, as in `allquestlist.bss`:

```text
packed_quest_id = (quest_id << 16) | quest_chain_id
```

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0` |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 1

`npc_id` is a u16.

### Complete Quest Row (8 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u16  | npc_id | |
| `+0x02` | u16  | quest_chain_id | |
| `+0x04` | u16  | quest_id | |
| `+0x06` | u16  | dialog_index | |

## Reference Rows

Client 3464, names from `languagedata_en.loc`:

| Quest (Chain / Quest) | Title                         | npc_id | NPC Name (type 6) | dialog_index | Dialog Name (type 38) |
| --------------------- | ----------------------------- | -----: | ----------------- | -----------: | --------------------- |
| 1001 / 4              | Cat on the Roof               | 40066  | Mariano           | 1            | Mariano               |
| 1001 / 49             | Dins, Spoiling for a Fight    | 544    | Villager          | 326          | Vigilante             |
| 8500 / 4              | [LoML] Emma's Invitation      | 59875  | Quest NPC         | 73           | Igor Bartali          |

## Notes

Figures from client 3464.

- Each packed quest ID of `allquestlist.bss` appears exactly once, in a different order from `allquestlist.bss` and from `acceptquest.bss`.
- `npc_id` is nonzero on 15,728 rows, and every one of those values is a `characterstatic.dbss` key. The other 3,539 rows have no NPC; their `dialog_index` is `0` on 2,507, `1` on 1,031 and `12` on one (quest 21420 / 7, a key `detail_dialog.dbss` does not hold). Dialogs `0` and `1` of NPC `0` are those of `acceptquest.bss`: `0` is the Black Spirit.
- 15,672 of the 15,728 NPC rows give a `detail_dialog.dbss` key. On the 5,971 rows whose NPC has more than one dialog, 5,931 name one of that NPC's dialog indexes, where always taking the NPC's lowest index would match 561.
- The LOC type 38 dialog name differs from the LOC type 6 name on 4,557 rows. The generic Quest NPC character `59875` speaks as Igor Bartali, Dolswe, Yibang and others, one name per dialog.
- `quest.dbss` stores `dialog_index << 16 | npc_id` of this file as its `complete_dialog_key` (`+0x04`) for all 19,267 quests.
- Quest scripts call `meet(npc_id, dialog_index)` with the same pair (see `quest_dbss.md`): 3,196 rows of this file hold their exact pair in a `meet()` call of their own quest, against 403 rows of `acceptquest.bss`.

## Open Questions

### Dialogs the Client Lacks

56 NPC rows (client 3464) give a `dialog_index << 16 | npc_id` key that `detail_dialog.dbss` does not hold, as in `acceptquest.bss`. The largest groups are character `59725` (18 rows) and the Villager character `35695` (14 rows).
