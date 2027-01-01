# `acceptquest.bss` Format

## Purpose

The NPC dialog that gives each quest: one 8-byte row per quest with the quest key, the NPC's character key and the dialog index. `dialog_index << 16 | npc_id` is the `detail_dialog.dbss` key of the dialog, and the same value is `accept_dialog_key` at `+0x00` of the quest's `quest.dbss` record. [completequest_bss.md](completequest_bss.md) has the same layout for the dialog that takes the quest.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes   | Records                 | Row bytes |
| ------ | -------------- | ----------------- | ------- | ----------------------- | --------- |
| 2      | 3561 and later | `acceptquest.bss` | 186,650 | 18,663 Accept Quest Row | 10        |
| 1      | 972 to 3537    | `acceptquest.bss` | 148,204 | 18,523 Accept Quest Row | 8         |

| Layout | File              | Known              | Unknown    |
| ------ | ----------------- | ------------------ | ---------- |
| 2      | `acceptquest.bss` | 186,650 B (100.0%) | 0 B (0.0%) |
| 1      | `acceptquest.bss` | 148,204 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `27cfb248f6f5`  |
| 3561   | Layout 2 | `27cfb248f6f5`  |
| 3537   | Layout 1 | `27cfb248f6f5`  |
| 3483   | Layout 1 | `27cfb248f6f5`  |
| 3482   | Layout 1 | `27cfb248f6f5`  |
| 3474   | Layout 1 | `27cfb248f6f5`  |
| 3473   | Layout 1 | `27cfb248f6f5`  |
| 3464   | Layout 1 | `27cfb248f6f5`  |
| 3458   | Layout 1 | `27cfb248f6f5`  |
| 3454   | Layout 1 | `27cfb248f6f5`  |
| 3444   | Layout 1 | `27cfb248f6f5`  |
| 3435   | Layout 1 | `27cfb248f6f5`  |
| 3426   | Layout 1 | `27cfb248f6f5`  |
| 3418   | Layout 1 | `27cfb248f6f5`  |
| 3412   | Layout 1 | `27cfb248f6f5`  |
| 3402   | Layout 1 | `27cfb248f6f5`  |
| 3396   | Layout 1 | `27cfb248f6f5`  |
| 3387   | Layout 1 | `27cfb248f6f5`  |
| 3381   | Layout 1 | `27cfb248f6f5`  |
| 3373   | Layout 1 | `27cfb248f6f5`  |
| 3364   | Layout 1 | `27cfb248f6f5`  |
| 3356   | Layout 1 | `27cfb248f6f5`  |
| 3349   | Layout 1 | `27cfb248f6f5`  |
| 3342   | Layout 1 | `27cfb248f6f5`  |
| 3335   | Layout 1 | `27cfb248f6f5`  |
| 3326   | Layout 1 | `27cfb248f6f5`  |
| 3321   | Layout 1 | `27cfb248f6f5`  |
| 3314   | Layout 1 | `27cfb248f6f5`  |
| 3303   | Layout 1 | `27cfb248f6f5`  |
| 3302   | Layout 1 | `27cfb248f6f5`  |
| 3293   | Layout 1 | `27cfb248f6f5`  |
| 3283   | Layout 1 | `27cfb248f6f5`  |
| 3275   | Layout 1 | `27cfb248f6f5`  |
| 3267   | Layout 1 | `27cfb248f6f5`  |
| 3258   | Layout 1 | `27cfb248f6f5`  |
| 3251   | Layout 1 | `27cfb248f6f5`  |
| 3242   | Layout 1 | `27cfb248f6f5`  |
| 3235   | Layout 1 | `27cfb248f6f5`  |
| 3229   | Layout 1 | `27cfb248f6f5`  |
| 3212   | Layout 1 | `27cfb248f6f5`  |
| 3203   | Layout 1 | `27cfb248f6f5`  |
| 3193   | Layout 1 | `27cfb248f6f5`  |
| 3186   | Layout 1 | `27cfb248f6f5`  |
| 3177   | Layout 1 | `27cfb248f6f5`  |
| 3169   | Layout 1 | `27cfb248f6f5`  |
| 3158   | Layout 1 | `27cfb248f6f5`  |
| 3151   | Layout 1 | `27cfb248f6f5`  |
| 3144   | Layout 1 | `27cfb248f6f5`  |
| 3133   | Layout 1 | `27cfb248f6f5`  |
| 3125   | Layout 1 | `27cfb248f6f5`  |
| 3118   | Layout 1 | `27cfb248f6f5`  |
| 3111   | Layout 1 | `27cfb248f6f5`  |
| 3103   | Layout 1 | `27cfb248f6f5`  |
| 3095   | Layout 1 | `27cfb248f6f5`  |
| 3086   | Layout 1 | `27cfb248f6f5`  |
| 3072   | Layout 1 | `27cfb248f6f5`  |
| 3062   | Layout 1 | `27cfb248f6f5`  |
| 3052   | Layout 1 | `27cfb248f6f5`  |
| 3045   | Layout 1 | `27cfb248f6f5`  |
| 3037   | Layout 1 | `27cfb248f6f5`  |
| 3030   | Layout 1 | `27cfb248f6f5`  |
| 3021   | Layout 1 | `27cfb248f6f5`  |
| 3012   | Layout 1 | `27cfb248f6f5`  |
| 3002   | Layout 1 | `27cfb248f6f5`  |
| 2995   | Layout 1 | `27cfb248f6f5`  |
| 2987   | Layout 1 | `27cfb248f6f5`  |
| 2978   | Layout 1 | `27cfb248f6f5`  |
| 2970   | Layout 1 | `27cfb248f6f5`  |
| 2959   | Layout 1 | `27cfb248f6f5`  |
| 2951   | Layout 1 | `27cfb248f6f5`  |
| 2942   | Layout 1 | `27cfb248f6f5`  |
| 2935   | Layout 1 | `27cfb248f6f5`  |
| 2932   | Layout 1 | `27cfb248f6f5`  |
| 2923   | Layout 1 | `27cfb248f6f5`  |
| 2919   | Layout 1 | `27cfb248f6f5`  |
| 2907   | Layout 1 | `27cfb248f6f5`  |
| 2900   | Layout 1 | `27cfb248f6f5`  |
| 2891   | Layout 1 | `27cfb248f6f5`  |
| 2882   | Layout 1 | `27cfb248f6f5`  |
| 2872   | Layout 1 | `27cfb248f6f5`  |
| 2863   | Layout 1 | `27cfb248f6f5`  |
| 2855   | Layout 1 | `27cfb248f6f5`  |
| 2849   | Layout 1 | `27cfb248f6f5`  |
| 2844   | Layout 1 | `27cfb248f6f5`  |
| 2834   | Layout 1 | `27cfb248f6f5`  |
| 2825   | Layout 1 | `27cfb248f6f5`  |
| 2819   | Layout 1 | `27cfb248f6f5`  |
| 2811   | Layout 1 | `27cfb248f6f5`  |
| 2803   | Layout 1 | `27cfb248f6f5`  |
| 2794   | Layout 1 | `27cfb248f6f5`  |
| 2783   | Layout 1 | `27cfb248f6f5`  |
| 2774   | Layout 1 | `27cfb248f6f5`  |
| 2765   | Layout 1 | `27cfb248f6f5`  |
| 2756   | Layout 1 | `27cfb248f6f5`  |
| 2750   | Layout 1 | `27cfb248f6f5`  |
| 2743   | Layout 1 | `27cfb248f6f5`  |
| 2736   | Layout 1 | `27cfb248f6f5`  |
| 2726   | Layout 1 | `27cfb248f6f5`  |
| 2717   | Layout 1 | `27cfb248f6f5`  |
| 2709   | Layout 1 | `27cfb248f6f5`  |
| 2703   | Layout 1 | `27cfb248f6f5`  |
| 2695   | Layout 1 | `27cfb248f6f5`  |
| 2684   | Layout 1 | `27cfb248f6f5`  |
| 2672   | Layout 1 | `27cfb248f6f5`  |
| 2665   | Layout 1 | `27cfb248f6f5`  |
| 2657   | Layout 1 | `27cfb248f6f5`  |
| 2649   | Layout 1 | `27cfb248f6f5`  |
| 2644   | Layout 1 | `27cfb248f6f5`  |
| 2637   | Layout 1 | `27cfb248f6f5`  |
| 2629   | Layout 1 | `27cfb248f6f5`  |
| 2619   | Layout 1 | `27cfb248f6f5`  |
| 2612   | Layout 1 | `27cfb248f6f5`  |
| 2606   | Layout 1 | `27cfb248f6f5`  |
| 2602   | Layout 1 | `27cfb248f6f5`  |
| 2601   | Layout 1 | `27cfb248f6f5`  |
| 2592   | Layout 1 | `27cfb248f6f5`  |
| 2583   | Layout 1 | `27cfb248f6f5`  |
| 2575   | Layout 1 | `27cfb248f6f5`  |
| 2567   | Layout 1 | `27cfb248f6f5`  |
| 2560   | Layout 1 | `27cfb248f6f5`  |
| 2553   | Layout 1 | `27cfb248f6f5`  |
| 2545   | Layout 1 | `27cfb248f6f5`  |
| 2538   | Layout 1 | `27cfb248f6f5`  |
| 2529   | Layout 1 | `27cfb248f6f5`  |
| 2519   | Layout 1 | `27cfb248f6f5`  |
| 2513   | Layout 1 | `27cfb248f6f5`  |
| 2510   | Layout 1 | `27cfb248f6f5`  |
| 2507   | Layout 1 | `27cfb248f6f5`  |
| 2503   | Layout 1 | `27cfb248f6f5`  |
| 2498   | Layout 1 | `27cfb248f6f5`  |
| 2492   | Layout 1 | `27cfb248f6f5`  |
| 2487   | Layout 1 | `27cfb248f6f5`  |
| 2480   | Layout 1 | `27cfb248f6f5`  |
| 2474   | Layout 1 | `27cfb248f6f5`  |
| 2468   | Layout 1 | `27cfb248f6f5`  |
| 2460   | Layout 1 | `27cfb248f6f5`  |
| 2453   | Layout 1 | `27cfb248f6f5`  |
| 2444   | Layout 1 | `27cfb248f6f5`  |
| 2438   | Layout 1 | `27cfb248f6f5`  |
| 2434   | Layout 1 | `27cfb248f6f5`  |
| 2429   | Layout 1 | `27cfb248f6f5`  |
| 2421   | Layout 1 | `27cfb248f6f5`  |
| 2414   | Layout 1 | `27cfb248f6f5`  |
| 2407   | Layout 1 | `27cfb248f6f5`  |
| 2401   | Layout 1 | `27cfb248f6f5`  |
| 2397   | Layout 1 | `27cfb248f6f5`  |
| 2393   | Layout 1 | `27cfb248f6f5`  |
| 2384   | Layout 1 | `27cfb248f6f5`  |
| 2378   | Layout 1 | `27cfb248f6f5`  |
| 2372   | Layout 1 | `27cfb248f6f5`  |
| 2358   | Layout 1 | `27cfb248f6f5`  |
| 2352   | Layout 1 | `27cfb248f6f5`  |
| 2347   | Layout 1 | `27cfb248f6f5`  |
| 2343   | Layout 1 | `27cfb248f6f5`  |
| 2335   | Layout 1 | `27cfb248f6f5`  |
| 2327   | Layout 1 | `27cfb248f6f5`  |
| 2324   | Layout 1 | `27cfb248f6f5`  |
| 2319   | Layout 1 | `27cfb248f6f5`  |
| 2313   | Layout 1 | `27cfb248f6f5`  |
| 2308   | Layout 1 | `27cfb248f6f5`  |
| 2302   | Layout 1 | `27cfb248f6f5`  |
| 2295   | Layout 1 | `27cfb248f6f5`  |
| 2290   | Layout 1 | `27cfb248f6f5`  |
| 2284   | Layout 1 | `27cfb248f6f5`  |
| 2276   | Layout 1 | `27cfb248f6f5`  |
| 2269   | Layout 1 | `27cfb248f6f5`  |
| 2259   | Layout 1 | `27cfb248f6f5`  |
| 2250   | Layout 1 | `27cfb248f6f5`  |
| 2243   | Layout 1 | `27cfb248f6f5`  |
| 2235   | Layout 1 | `27cfb248f6f5`  |
| 2229   | Layout 1 | `27cfb248f6f5`  |
| 2224   | Layout 1 | `27cfb248f6f5`  |
| 2218   | Layout 1 | `27cfb248f6f5`  |
| 2215   | Layout 1 | `27cfb248f6f5`  |
| 2207   | Layout 1 | `27cfb248f6f5`  |
| 2203   | Layout 1 | `27cfb248f6f5`  |
| 2196   | Layout 1 | `27cfb248f6f5`  |
| 2192   | Layout 1 | `27cfb248f6f5`  |
| 2189   | Layout 1 | `27cfb248f6f5`  |
| 2183   | Layout 1 | `27cfb248f6f5`  |
| 2179   | Layout 1 | `27cfb248f6f5`  |
| 2171   | Layout 1 | `27cfb248f6f5`  |
| 2163   | Layout 1 | `27cfb248f6f5`  |
| 2156   | Layout 1 | `27cfb248f6f5`  |
| 2151   | Layout 1 | `27cfb248f6f5`  |
| 2147   | Layout 1 | `27cfb248f6f5`  |
| 2142   | Layout 1 | `27cfb248f6f5`  |
| 2138   | Layout 1 | `27cfb248f6f5`  |
| 2134   | Layout 1 | `27cfb248f6f5`  |
| 2130   | Layout 1 | `27cfb248f6f5`  |
| 2122   | Layout 1 | `27cfb248f6f5`  |
| 2107   | Layout 1 | `27cfb248f6f5`  |
| 2098   | Layout 1 | `27cfb248f6f5`  |
| 2089   | Layout 1 | `27cfb248f6f5`  |
| 2081   | Layout 1 | `27cfb248f6f5`  |
| 2073   | Layout 1 | `27cfb248f6f5`  |
| 2067   | Layout 1 | `27cfb248f6f5`  |
| 2063   | Layout 1 | `27cfb248f6f5`  |
| 2059   | Layout 1 | `27cfb248f6f5`  |
| 2052   | Layout 1 | `27cfb248f6f5`  |
| 2044   | Layout 1 | `27cfb248f6f5`  |
| 2039   | Layout 1 | `27cfb248f6f5`  |
| 2032   | Layout 1 | `27cfb248f6f5`  |
| 2025   | Layout 1 | `27cfb248f6f5`  |
| 2011   | Layout 1 | `27cfb248f6f5`  |
| 2005   | Layout 1 | `27cfb248f6f5`  |
| 2000   | Layout 1 | `27cfb248f6f5`  |
| 1996   | Layout 1 | `27cfb248f6f5`  |
| 1991   | Layout 1 | `27cfb248f6f5`  |
| 1985   | Layout 1 | `27cfb248f6f5`  |
| 1980   | Layout 1 | `27cfb248f6f5`  |
| 1969   | Layout 1 | `27cfb248f6f5`  |
| 1964   | Layout 1 | `27cfb248f6f5`  |
| 1958   | Layout 1 | `27cfb248f6f5`  |
| 1950   | Layout 1 | `27cfb248f6f5`  |
| 1945   | Layout 1 | `27cfb248f6f5`  |
| 1937   | Layout 1 | `27cfb248f6f5`  |
| 1933   | Layout 1 | `27cfb248f6f5`  |
| 1927   | Layout 1 | `27cfb248f6f5`  |
| 1921   | Layout 1 | `27cfb248f6f5`  |
| 1914   | Layout 1 | `27cfb248f6f5`  |
| 1908   | Layout 1 | `27cfb248f6f5`  |
| 1897   | Layout 1 | `27cfb248f6f5`  |
| 1892   | Layout 1 | `27cfb248f6f5`  |
| 1886   | Layout 1 | `27cfb248f6f5`  |
| 1881   | Layout 1 | `27cfb248f6f5`  |
| 1871   | Layout 1 | `27cfb248f6f5`  |
| 1866   | Layout 1 | `27cfb248f6f5`  |
| 1862   | Layout 1 | `27cfb248f6f5`  |
| 1854   | Layout 1 | `27cfb248f6f5`  |
| 1846   | Layout 1 | `27cfb248f6f5`  |
| 1838   | Layout 1 | `27cfb248f6f5`  |
| 1832   | Layout 1 | `27cfb248f6f5`  |
| 1826   | Layout 1 | `27cfb248f6f5`  |
| 1822   | Layout 1 | `27cfb248f6f5`  |
| 1818   | Layout 1 | `27cfb248f6f5`  |
| 1804   | Layout 1 | `27cfb248f6f5`  |
| 1794   | Layout 1 | `27cfb248f6f5`  |
| 1790   | Layout 1 | `27cfb248f6f5`  |
| 1784   | Layout 1 | `27cfb248f6f5`  |
| 1774   | Layout 1 | `27cfb248f6f5`  |
| 1771   | Layout 1 | `27cfb248f6f5`  |
| 1762   | Layout 1 | `27cfb248f6f5`  |
| 1759   | Layout 1 | `27cfb248f6f5`  |
| 1754   | Layout 1 | `27cfb248f6f5`  |
| 1749   | Layout 1 | `27cfb248f6f5`  |
| 1743   | Layout 1 | `27cfb248f6f5`  |
| 1737   | Layout 1 | `27cfb248f6f5`  |
| 1731   | Layout 1 | `27cfb248f6f5`  |
| 1725   | Layout 1 | `27cfb248f6f5`  |
| 1717   | Layout 1 | `27cfb248f6f5`  |
| 1710   | Layout 1 | `27cfb248f6f5`  |
| 1704   | Layout 1 | `27cfb248f6f5`  |
| 1698   | Layout 1 | `27cfb248f6f5`  |
| 1690   | Layout 1 | `27cfb248f6f5`  |
| 1685   | Layout 1 | `27cfb248f6f5`  |
| 1680   | Layout 1 | `27cfb248f6f5`  |
| 1674   | Layout 1 | `27cfb248f6f5`  |
| 1668   | Layout 1 | `27cfb248f6f5`  |
| 1659   | Layout 1 | `27cfb248f6f5`  |
| 1649   | Layout 1 | `27cfb248f6f5`  |
| 1642   | Layout 1 | `27cfb248f6f5`  |
| 1636   | Layout 1 | `27cfb248f6f5`  |
| 1628   | Layout 1 | `27cfb248f6f5`  |
| 1622   | Layout 1 | `27cfb248f6f5`  |
| 1614   | Layout 1 | `27cfb248f6f5`  |
| 1608   | Layout 1 | `27cfb248f6f5`  |
| 1602   | Layout 1 | `27cfb248f6f5`  |
| 1598   | Layout 1 | `27cfb248f6f5`  |
| 1594   | Layout 1 | `27cfb248f6f5`  |
| 1590   | Layout 1 | `27cfb248f6f5`  |
| 1587   | Layout 1 | `27cfb248f6f5`  |
| 1584   | Layout 1 | `27cfb248f6f5`  |
| 1579   | Layout 1 | `27cfb248f6f5`  |
| 1572   | Layout 1 | `27cfb248f6f5`  |
| 1565   | Layout 1 | `27cfb248f6f5`  |
| 1559   | Layout 1 | `27cfb248f6f5`  |
| 1554   | Layout 1 | `27cfb248f6f5`  |
| 1547   | Layout 1 | `27cfb248f6f5`  |
| 1537   | Layout 1 | `27cfb248f6f5`  |
| 1529   | Layout 1 | `27cfb248f6f5`  |
| 1524   | Layout 1 | `27cfb248f6f5`  |
| 1519   | Layout 1 | `27cfb248f6f5`  |
| 1509   | Layout 1 | `27cfb248f6f5`  |
| 1506   | Layout 1 | `27cfb248f6f5`  |
| 1504   | Layout 1 | `27cfb248f6f5`  |
| 1500   | Layout 1 | `27cfb248f6f5`  |
| 1493   | Layout 1 | `27cfb248f6f5`  |
| 1489   | Layout 1 | `27cfb248f6f5`  |
| 1485   | Layout 1 | `27cfb248f6f5`  |
| 1481   | Layout 1 | `27cfb248f6f5`  |
| 1474   | Layout 1 | `27cfb248f6f5`  |
| 1466   | Layout 1 | `27cfb248f6f5`  |
| 1462   | Layout 1 | `27cfb248f6f5`  |
| 1459   | Layout 1 | `27cfb248f6f5`  |
| 1453   | Layout 1 | `27cfb248f6f5`  |
| 1450   | Layout 1 | `27cfb248f6f5`  |
| 1445   | Layout 1 | `27cfb248f6f5`  |
| 1439   | Layout 1 | `27cfb248f6f5`  |
| 1433   | Layout 1 | `27cfb248f6f5`  |
| 1430   | Layout 1 | `27cfb248f6f5`  |
| 1426   | Layout 1 | `27cfb248f6f5`  |
| 1421   | Layout 1 | `27cfb248f6f5`  |
| 1417   | Layout 1 | `27cfb248f6f5`  |
| 1416   | Layout 1 | `27cfb248f6f5`  |
| 1409   | Layout 1 | `27cfb248f6f5`  |
| 1405   | Layout 1 | `27cfb248f6f5`  |
| 1401   | Layout 1 | `27cfb248f6f5`  |
| 1396   | Layout 1 | `27cfb248f6f5`  |
| 1391   | Layout 1 | `27cfb248f6f5`  |
| 1390   | Layout 1 | `27cfb248f6f5`  |
| 1386   | Layout 1 | `27cfb248f6f5`  |
| 1381   | Layout 1 | `27cfb248f6f5`  |
| 1379   | Layout 1 | `27cfb248f6f5`  |
| 1372   | Layout 1 | `27cfb248f6f5`  |
| 1366   | Layout 1 | `27cfb248f6f5`  |
| 1364   | Layout 1 | `27cfb248f6f5`  |
| 1363   | Layout 1 | `27cfb248f6f5`  |
| 1360   | Layout 1 | `27cfb248f6f5`  |
| 1358   | Layout 1 | `27cfb248f6f5`  |
| 1355   | Layout 1 | `27cfb248f6f5`  |
| 1351   | Layout 1 | `27cfb248f6f5`  |
| 1348   | Layout 1 | `27cfb248f6f5`  |
| 1346   | Layout 1 | `27cfb248f6f5`  |
| 1341   | Layout 1 | `27cfb248f6f5`  |
| 1340   | Layout 1 | `27cfb248f6f5`  |
| 1338   | Layout 1 | `27cfb248f6f5`  |
| 1335   | Layout 1 | `27cfb248f6f5`  |
| 1333   | Layout 1 | `27cfb248f6f5`  |
| 1329   | Layout 1 | `27cfb248f6f5`  |
| 1327   | Layout 1 | `27cfb248f6f5`  |
| 1324   | Layout 1 | `27cfb248f6f5`  |
| 1321   | Layout 1 | `27cfb248f6f5`  |
| 1319   | Layout 1 | `27cfb248f6f5`  |
| 1318   | Layout 1 | `27cfb248f6f5`  |
| 1316   | Layout 1 | `27cfb248f6f5`  |
| 1313   | Layout 1 | `27cfb248f6f5`  |
| 1311   | Layout 1 | `27cfb248f6f5`  |
| 1309   | Layout 1 | `27cfb248f6f5`  |
| 1304   | Layout 1 | `27cfb248f6f5`  |
| 1292   | Layout 1 | `27cfb248f6f5`  |
| 1286   | Layout 1 | `27cfb248f6f5`  |
| 1280   | Layout 1 | `27cfb248f6f5`  |
| 1276   | Layout 1 | `27cfb248f6f5`  |
| 1267   | Layout 1 | `27cfb248f6f5`  |
| 1261   | Layout 1 | `27cfb248f6f5`  |
| 1256   | Layout 1 | `27cfb248f6f5`  |
| 1250   | Layout 1 | `27cfb248f6f5`  |
| 1246   | Layout 1 | `27cfb248f6f5`  |
| 1239   | Layout 1 | `27cfb248f6f5`  |
| 1230   | Layout 1 | `27cfb248f6f5`  |
| 1226   | Layout 1 | `27cfb248f6f5`  |
| 1220   | Layout 1 | `27cfb248f6f5`  |
| 1217   | Layout 1 | `27cfb248f6f5`  |
| 1211   | Layout 1 | `27cfb248f6f5`  |
| 1210   | Layout 1 | `27cfb248f6f5`  |
| 1208   | Layout 1 | `27cfb248f6f5`  |
| 1203   | Layout 1 | `27cfb248f6f5`  |
| 1197   | Layout 1 | `27cfb248f6f5`  |
| 1194   | Layout 1 | `27cfb248f6f5`  |
| 1192   | Layout 1 | `27cfb248f6f5`  |
| 1187   | Layout 1 | `27cfb248f6f5`  |
| 1183   | Layout 1 | `27cfb248f6f5`  |
| 1177   | Layout 1 | `27cfb248f6f5`  |
| 1173   | Layout 1 | `27cfb248f6f5`  |
| 1167   | Layout 1 | `27cfb248f6f5`  |
| 1164   | Layout 1 | `27cfb248f6f5`  |
| 1156   | Layout 1 | `27cfb248f6f5`  |
| 1149   | Layout 1 | `27cfb248f6f5`  |
| 1144   | Layout 1 | `27cfb248f6f5`  |
| 1137   | Layout 1 | `27cfb248f6f5`  |
| 1132   | Layout 1 | `27cfb248f6f5`  |
| 1127   | Layout 1 | `27cfb248f6f5`  |
| 1122   | Layout 1 | `27cfb248f6f5`  |
| 1118   | Layout 1 | `27cfb248f6f5`  |
| 1114   | Layout 1 | `27cfb248f6f5`  |
| 1109   | Layout 1 | `27cfb248f6f5`  |
| 1102   | Layout 1 | `27cfb248f6f5`  |
| 1096   | Layout 1 | `27cfb248f6f5`  |
| 1088   | Layout 1 | `27cfb248f6f5`  |
| 1081   | Layout 1 | `27cfb248f6f5`  |
| 1076   | Layout 1 | `27cfb248f6f5`  |
| 1069   | Layout 1 | `27cfb248f6f5`  |
| 1064   | Layout 1 | `27cfb248f6f5`  |
| 1058   | Layout 1 | `27cfb248f6f5`  |
| 1051   | Layout 1 | `27cfb248f6f5`  |
| 1044   | Layout 1 | `27cfb248f6f5`  |
| 1036   | Layout 1 | `27cfb248f6f5`  |
| 1026   | Layout 1 | `27cfb248f6f5`  |
| 1016   | Layout 1 | `27cfb248f6f5`  |
| 1009   | Layout 1 | `27cfb248f6f5`  |
| 1005   | Layout 1 | `27cfb248f6f5`  |
| 1000   | Layout 1 | `27cfb248f6f5`  |
| 998    | Layout 1 | `27cfb248f6f5`  |
| 990    | Layout 1 | `27cfb248f6f5`  |
| 979    | Layout 1 | `27cfb248f6f5`  |
| 972    | Layout 1 | `27cfb248f6f5`  |
| 963    | No file  | `27cfb248f6f5`  |
| 955    | No file  | `27cfb248f6f5`  |
| 946    | No file  | `27cfb248f6f5`  |
| 938    | No file  | `27cfb248f6f5`  |
| 927    | No file  | `27cfb248f6f5`  |
| 911    | No file  | `27cfb248f6f5`  |
| 904    | No file  | `27cfb248f6f5`  |
| 899    | No file  | `27cfb248f6f5`  |
| 894    | No file  | `27cfb248f6f5`  |
| 885    | No file  | `27cfb248f6f5`  |
| 879    | No file  | `27cfb248f6f5`  |
| 872    | No file  | `27cfb248f6f5`  |
| 864    | No file  | `27cfb248f6f5`  |
| 855    | No file  | `27cfb248f6f5`  |
| 853    | No file  | `27cfb248f6f5`  |
| 845    | No file  | `27cfb248f6f5`  |
| 837    | No file  | `27cfb248f6f5`  |
| 829    | No file  | `27cfb248f6f5`  |
| 822    | No file  | `27cfb248f6f5`  |
| 814    | No file  | `27cfb248f6f5`  |
| 805    | No file  | `27cfb248f6f5`  |
| 794    | No file  | `27cfb248f6f5`  |
| 787    | No file  | `27cfb248f6f5`  |
| 780    | No file  | `27cfb248f6f5`  |
| 771    | No file  | `27cfb248f6f5`  |
| 760    | No file  | `27cfb248f6f5`  |
| 748    | No file  | `27cfb248f6f5`  |
| 741    | No file  | `27cfb248f6f5`  |
| 736    | No file  | `27cfb248f6f5`  |
| 731    | No file  | `27cfb248f6f5`  |
| 723    | No file  | `27cfb248f6f5`  |
| 711    | No file  | `27cfb248f6f5`  |
| 707    | No file  | `27cfb248f6f5`  |
| 697    | No file  | `27cfb248f6f5`  |
| 689    | No file  | `27cfb248f6f5`  |
| 683    | No file  | `27cfb248f6f5`  |
| 678    | No file  | `27cfb248f6f5`  |
| 670    | No file  | `27cfb248f6f5`  |
| 661    | No file  | `27cfb248f6f5`  |
| 656    | No file  | `27cfb248f6f5`  |
| 652    | No file  | `27cfb248f6f5`  |
| 643    | No file  | `27cfb248f6f5`  |
| 637    | No file  | `27cfb248f6f5`  |
| 630    | No file  | `27cfb248f6f5`  |
| 627    | No file  | `27cfb248f6f5`  |
| 621    | No file  | `27cfb248f6f5`  |
| 617    | No file  | `27cfb248f6f5`  |
| 615    | No file  | `27cfb248f6f5`  |
| 606    | No file  | `27cfb248f6f5`  |
| 599    | No file  | `27cfb248f6f5`  |
| 592    | No file  | `27cfb248f6f5`  |
| 586    | No file  | `27cfb248f6f5`  |
| 577    | No file  | `27cfb248f6f5`  |
| 569    | No file  | `27cfb248f6f5`  |
| 561    | No file  | `27cfb248f6f5`  |
| 554    | No file  | `27cfb248f6f5`  |
| 542    | No file  | `27cfb248f6f5`  |
| 532    | No file  | `27cfb248f6f5`  |
| 531    | No file  | `27cfb248f6f5`  |
| 526    | No file  | `27cfb248f6f5`  |
| 521    | No file  | `27cfb248f6f5`  |
| 517    | No file  | `27cfb248f6f5`  |
| 510    | No file  | `27cfb248f6f5`  |
| 508    | No file  | `27cfb248f6f5`  |
| 504    | No file  | `27cfb248f6f5`  |
| 497    | No file  | `27cfb248f6f5`  |
| 491    | No file  | `27cfb248f6f5`  |
| 485    | No file  | `27cfb248f6f5`  |
| 478    | No file  | `27cfb248f6f5`  |
| 472    | No file  | `27cfb248f6f5`  |
| 466    | No file  | `27cfb248f6f5`  |
| 457    | No file  | `27cfb248f6f5`  |
| 452    | No file  | `27cfb248f6f5`  |
| 449    | No file  | `27cfb248f6f5`  |
| 435    | No file  | `27cfb248f6f5`  |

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
| `+0x08`             | Accept Quest Row[count] | rows         | See Accept Quest Row |
| `rows+0x00`         | String Table           | string_table | The PABR string table of `exploration.bss`, here with no strings |
| `string_table+0x00` | u32                    | rows_end     | `8 + count * 10`, where the rows end |
| `string_table+0x04` | u32                    | zero         | Always `0` |

The file is `8 + count * 10 + 12` bytes.

The rows are grouped by NPC: every NPC's rows form one run, and the rows without an NPC form one more. On client 3464 that is 1,986 runs for 1,985 NPCs plus the no-NPC run. The runs follow no sorted order of NPC or quest key.

### Accept Quest Row (10 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u32  | npc_id         | Character key (`characterstatic.dbss`) of the NPC who gives the quest; `0` when the quest names none |
| `+0x04` | u16  | quest_chain_id | LOC type 18 `str_id1` |
| `+0x06` | u16  | quest_id       | LOC type 18 `str_id2` |
| `+0x08` | u16  | dialog_index   | The NPC's dialog: `dialog_index << 16 \| npc_id` is a `detail_dialog.dbss` and `base_dialog.dbss` key. `0` (the Black Spirit) or `1` when `npc_id` is `0` |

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

### Accept Quest Row (8 bytes)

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
| 1001 / 49             | Dins, Spoiling for a Fight    | 544    | Villager          | 430          | Dins                  |
| 1001 / 55             | Meutt's Sand Castle           | 544    | Villager          | 417          | Neutt                 |
| 8500 / 4              | [LoML] Emma's Invitation      | 0      | -                 | 0            | -                     |

## Notes

Figures from client 3464.

- Each packed quest ID of `allquestlist.bss` appears exactly once. The rows are in a different order from `allquestlist.bss`.
- `npc_id` is nonzero on 14,274 rows, and every one of those values is a `characterstatic.dbss` key. The other 4,993 rows have no NPC; their `dialog_index` is `0` on 2,532 and `1` on 2,461.
- `npc_id` `0` has dialogs of its own: `detail_dialog.dbss` holds keys `0` and `65536` (dialogs `0` and `1` of NPC `0`). Key `0` is the Black Spirit's dialog: LOC type 38 names (`0`, `0`) `Black Spirit`, and its greeting and options are the Black Spirit's lines. Key `65536` has no LOC name. On client 3464 the dialog `0` rows are dailies and story quests (`[Daily] Bolero's Helm Subjugation Request`, `Battle Against the Bashims`), the dialog `1` rows are pass and guide quests (`Hands-On Sailing! 10.`, `Enhancing Tuvala Adventure Gear 2`); see Open Questions.
- 14,198 of the 14,274 NPC rows give a `detail_dialog.dbss` key. The test that this is the dialog index and not a count: on the 5,282 rows whose NPC has more than one dialog, 5,212 name one of that NPC's dialog indexes, where always taking the NPC's lowest index would match 521. The other 76 rows name a dialog the client does not have: 24 on the Villager character `35695`, 21 on the Quest NPC character `59878`, and the `[Ulukita]` quests of character `59981` with indexes `300` to `310`.
- Generic characters speak through many dialogs, so the dialog name tells more than the NPC name: the Villager character `544` gives "Dins, Spoiling for a Fight" as Dins (dialog `430`). The LOC type 38 dialog name differs from the LOC type 6 name on 3,923 rows.
- `quest.dbss` stores `dialog_index << 16 | npc_id` of this file as its `accept_dialog_key` (`+0x00`) for all 19,267 quests, so this file is an index of that field, grouped by NPC.
- Quest scripts call `meet(npc_id, dialog_index)` with the same pair (see `quest_dbss.md`); only 403 rows of this file hold their pair in a `meet()` call of their own quest, against 3,196 rows of `completequest.bss`.
- `completequest.bss` has the same size, header, row width and trailer, and holds the same quest set.

## Open Questions

### No-NPC Dialog `1`

Rows with `npc_id` `0` and `dialog_index` `1` point at `detail_dialog.dbss` key `65536`, a record with no LOC name and a stock social greeting. Whether it means the quest is given or taken without a dialog (automatically) is not confirmed.

### Dialogs the Client Lacks

76 NPC rows (client 3464) give a `dialog_index << 16 | npc_id` key that `detail_dialog.dbss` does not hold, among them `[Ulukita]` quests and `[Test]` quests. Whether these quests are cut content or open a dialog from another source is not known.
