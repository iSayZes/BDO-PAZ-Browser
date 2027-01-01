# `guildmanufacture.dbss` Format

## Purpose

The Guild Crafting recipes: one row per product item a guild can craft in
the Guild Crafting window, with its `itemexchangesource.bss` key, the six
required item slots and their counts, the product window category, the guild
houses that can craft it and the guild skill it needs. The client Lua reads
a row through `ToClient_GetGuildManufactureStaticStatusWrapper(itemEnchantKey)`
with the product item key. `guildmanufactureoffset.dbss` is the index into
it, keyed by the product item key.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records       | Row bytes                  |
| ------ | -------------- | ----------------------------- | ----- | ------------- | -------------------------- |
| 3      | 3561 and later | `guildmanufacture.dbss`       | 2,364 | 16 Row        | 133 to 209, 148 on average |
| 3      | 3561 and later | `guildmanufactureoffset.dbss` | 196   | 16 Offset Row | 12                         |
| 2      | 2726 to 3537   | `guildmanufacture.dbss`       | 2,120 | 16 Row        | 125 to 163, 132 on average |
| 2      | 2726 to 3537   | `guildmanufactureoffset.dbss` | 196   | 16 Offset Row | 12                         |
| 1      | 1346 to 2717   | `guildmanufacture.dbss`       | 2,612 | 20 Row        | 123 to 161, 130 on average |
| 1      | 1346 to 2717   | `guildmanufactureoffset.dbss` | 244   | 20 Offset Row | 12                         |

| Layout | File                          | Known            | Unknown    |
| ------ | ----------------------------- | ---------------- | ---------- |
| 3      | `guildmanufacture.dbss`       | 2,364 B (100.0%) | 0 B (0.0%) |
| 3      | `guildmanufactureoffset.dbss` | 196 B (100.0%)   | 0 B (0.0%) |
| 2      | `guildmanufacture.dbss`       | 2,120 B (100.0%) | 0 B (0.0%) |
| 2      | `guildmanufactureoffset.dbss` | 196 B (100.0%)   | 0 B (0.0%) |
| 1      | `guildmanufacture.dbss`       | 2,612 B (100.0%) | 0 B (0.0%) |
| 1      | `guildmanufactureoffset.dbss` | 244 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `3cffd7d6fe38`  |
| 3561   | Layout 3             | `3cffd7d6fe38`  |
| 3537   | Layout 2             | `3cffd7d6fe38`  |
| 3483   | Layout 2             | `3cffd7d6fe38`  |
| 3482   | Layout 2             | `3cffd7d6fe38`  |
| 3474   | Layout 2             | `3cffd7d6fe38`  |
| 3473   | Layout 2             | `3cffd7d6fe38`  |
| 3464   | Layout 2             | `3cffd7d6fe38`  |
| 3458   | Layout 2             | `3cffd7d6fe38`  |
| 3454   | Layout 2             | `3cffd7d6fe38`  |
| 3444   | Layout 2             | `3cffd7d6fe38`  |
| 3435   | Layout 2             | `3cffd7d6fe38`  |
| 3426   | Layout 2             | `3cffd7d6fe38`  |
| 3418   | Layout 2             | `3cffd7d6fe38`  |
| 3412   | Layout 2             | `3cffd7d6fe38`  |
| 3402   | Layout 2             | `3cffd7d6fe38`  |
| 3396   | Layout 2             | `3cffd7d6fe38`  |
| 3387   | Layout 2             | `3cffd7d6fe38`  |
| 3381   | Layout 2             | `3cffd7d6fe38`  |
| 3373   | Layout 2             | `3cffd7d6fe38`  |
| 3364   | Layout 2             | `3cffd7d6fe38`  |
| 3356   | Layout 2             | `3cffd7d6fe38`  |
| 3349   | Layout 2             | `3cffd7d6fe38`  |
| 3342   | Layout 2             | `3cffd7d6fe38`  |
| 3335   | Layout 2             | `3cffd7d6fe38`  |
| 3326   | Layout 2             | `3cffd7d6fe38`  |
| 3321   | Layout 2             | `3cffd7d6fe38`  |
| 3314   | Layout 2             | `3cffd7d6fe38`  |
| 3303   | Layout 2             | `3cffd7d6fe38`  |
| 3302   | Layout 2             | `3cffd7d6fe38`  |
| 3293   | Layout 2             | `3cffd7d6fe38`  |
| 3283   | Layout 2             | `3cffd7d6fe38`  |
| 3275   | Layout 2             | `3cffd7d6fe38`  |
| 3267   | Layout 2             | `3cffd7d6fe38`  |
| 3258   | Layout 2             | `3cffd7d6fe38`  |
| 3251   | Layout 2             | `3cffd7d6fe38`  |
| 3242   | Layout 2             | `3cffd7d6fe38`  |
| 3235   | Layout 2             | `3cffd7d6fe38`  |
| 3229   | Layout 2             | `3cffd7d6fe38`  |
| 3212   | Layout 2             | `3cffd7d6fe38`  |
| 3203   | Layout 2             | `3cffd7d6fe38`  |
| 3193   | Layout 2             | `3cffd7d6fe38`  |
| 3186   | Layout 2             | `3cffd7d6fe38`  |
| 3177   | Layout 2             | `3cffd7d6fe38`  |
| 3169   | Layout 2             | `3cffd7d6fe38`  |
| 3158   | Layout 2             | `3cffd7d6fe38`  |
| 3151   | Layout 2             | `3cffd7d6fe38`  |
| 3144   | Layout 2             | `3cffd7d6fe38`  |
| 3133   | Layout 2             | `3cffd7d6fe38`  |
| 3125   | Layout 2             | `3cffd7d6fe38`  |
| 3118   | Layout 2             | `3cffd7d6fe38`  |
| 3111   | Layout 2             | `3cffd7d6fe38`  |
| 3103   | Layout 2             | `3cffd7d6fe38`  |
| 3095   | Layout 2             | `3cffd7d6fe38`  |
| 3086   | Layout 2             | `3cffd7d6fe38`  |
| 3072   | Layout 2             | `3cffd7d6fe38`  |
| 3062   | Layout 2             | `3cffd7d6fe38`  |
| 3052   | Layout 2             | `3cffd7d6fe38`  |
| 3045   | Layout 2             | `3cffd7d6fe38`  |
| 3037   | Layout 2             | `3cffd7d6fe38`  |
| 3030   | Layout 2             | `3cffd7d6fe38`  |
| 3021   | Layout 2             | `3cffd7d6fe38`  |
| 3012   | Layout 2             | `3cffd7d6fe38`  |
| 3002   | Layout 2             | `3cffd7d6fe38`  |
| 2995   | Layout 2             | `3cffd7d6fe38`  |
| 2987   | Layout 2             | `3cffd7d6fe38`  |
| 2978   | Layout 2             | `3cffd7d6fe38`  |
| 2970   | Layout 2             | `3cffd7d6fe38`  |
| 2959   | Layout 2             | `3cffd7d6fe38`  |
| 2951   | Layout 2             | `3cffd7d6fe38`  |
| 2942   | Layout 2             | `3cffd7d6fe38`  |
| 2935   | Layout 2             | `3cffd7d6fe38`  |
| 2932   | Layout 2             | `3cffd7d6fe38`  |
| 2923   | Layout 2             | `3cffd7d6fe38`  |
| 2919   | Layout 2             | `3cffd7d6fe38`  |
| 2907   | Layout 2             | `3cffd7d6fe38`  |
| 2900   | Layout 2             | `3cffd7d6fe38`  |
| 2891   | Layout 2             | `3cffd7d6fe38`  |
| 2882   | Layout 2             | `3cffd7d6fe38`  |
| 2872   | Layout 2             | `3cffd7d6fe38`  |
| 2863   | Layout 2             | `3cffd7d6fe38`  |
| 2855   | Layout 2             | `3cffd7d6fe38`  |
| 2849   | Layout 2             | `3cffd7d6fe38`  |
| 2844   | Layout 2             | `3cffd7d6fe38`  |
| 2834   | Layout 2             | `3cffd7d6fe38`  |
| 2825   | Layout 2             | `3cffd7d6fe38`  |
| 2819   | Layout 2             | `3cffd7d6fe38`  |
| 2811   | Layout 2             | `3cffd7d6fe38`  |
| 2803   | Layout 2             | `3cffd7d6fe38`  |
| 2794   | Layout 2             | `3cffd7d6fe38`  |
| 2783   | Layout 2             | `3cffd7d6fe38`  |
| 2774   | Layout 2             | `3cffd7d6fe38`  |
| 2765   | Layout 2             | `3cffd7d6fe38`  |
| 2756   | Layout 2             | `3cffd7d6fe38`  |
| 2750   | Layout 2             | `3cffd7d6fe38`  |
| 2743   | Layout 2             | `3cffd7d6fe38`  |
| 2736   | Layout 2             | `3cffd7d6fe38`  |
| 2726   | Layout 2             | `3cffd7d6fe38`  |
| 2717   | Layout 1             | `3cffd7d6fe38`  |
| 2709   | Layout 1             | `3cffd7d6fe38`  |
| 2703   | Layout 1             | `3cffd7d6fe38`  |
| 2695   | Layout 1             | `3cffd7d6fe38`  |
| 2684   | Layout 1             | `3cffd7d6fe38`  |
| 2672   | Layout 1             | `3cffd7d6fe38`  |
| 2665   | Layout 1             | `3cffd7d6fe38`  |
| 2657   | Layout 1             | `3cffd7d6fe38`  |
| 2649   | Layout 1             | `3cffd7d6fe38`  |
| 2644   | Layout 1             | `3cffd7d6fe38`  |
| 2637   | Layout 1             | `3cffd7d6fe38`  |
| 2629   | Layout 1             | `3cffd7d6fe38`  |
| 2619   | Layout 1             | `3cffd7d6fe38`  |
| 2612   | Layout 1             | `3cffd7d6fe38`  |
| 2606   | Layout 1             | `3cffd7d6fe38`  |
| 2602   | Layout 1             | `3cffd7d6fe38`  |
| 2601   | Layout 1             | `3cffd7d6fe38`  |
| 2592   | Layout 1             | `3cffd7d6fe38`  |
| 2583   | Layout 1             | `3cffd7d6fe38`  |
| 2575   | Layout 1             | `3cffd7d6fe38`  |
| 2567   | Layout 1             | `3cffd7d6fe38`  |
| 2560   | Layout 1             | `3cffd7d6fe38`  |
| 2553   | Layout 1             | `3cffd7d6fe38`  |
| 2545   | Layout 1             | `3cffd7d6fe38`  |
| 2538   | Layout 1             | `3cffd7d6fe38`  |
| 2529   | Layout 1             | `3cffd7d6fe38`  |
| 2519   | Layout 1             | `3cffd7d6fe38`  |
| 2513   | Layout 1             | `3cffd7d6fe38`  |
| 2510   | Layout 1             | `3cffd7d6fe38`  |
| 2507   | Layout 1             | `3cffd7d6fe38`  |
| 2503   | Layout 1             | `3cffd7d6fe38`  |
| 2498   | Layout 1             | `3cffd7d6fe38`  |
| 2492   | Layout 1             | `3cffd7d6fe38`  |
| 2487   | Layout 1             | `3cffd7d6fe38`  |
| 2480   | Layout 1             | `3cffd7d6fe38`  |
| 2474   | Layout 1             | `3cffd7d6fe38`  |
| 2468   | Layout 1             | `3cffd7d6fe38`  |
| 2460   | Layout 1             | `3cffd7d6fe38`  |
| 2453   | Layout 1             | `3cffd7d6fe38`  |
| 2444   | Layout 1             | `3cffd7d6fe38`  |
| 2438   | Layout 1             | `3cffd7d6fe38`  |
| 2434   | Layout 1             | `3cffd7d6fe38`  |
| 2429   | Layout 1             | `3cffd7d6fe38`  |
| 2421   | Layout 1             | `3cffd7d6fe38`  |
| 2414   | Layout 1             | `3cffd7d6fe38`  |
| 2407   | Layout 1             | `3cffd7d6fe38`  |
| 2401   | Layout 1             | `3cffd7d6fe38`  |
| 2397   | Layout 1             | `3cffd7d6fe38`  |
| 2393   | Layout 1             | `3cffd7d6fe38`  |
| 2384   | Layout 1             | `3cffd7d6fe38`  |
| 2378   | Layout 1             | `3cffd7d6fe38`  |
| 2372   | Layout 1             | `3cffd7d6fe38`  |
| 2358   | Layout 1             | `3cffd7d6fe38`  |
| 2352   | Layout 1             | `3cffd7d6fe38`  |
| 2347   | Layout 1             | `3cffd7d6fe38`  |
| 2343   | Layout 1             | `3cffd7d6fe38`  |
| 2335   | Layout 1             | `3cffd7d6fe38`  |
| 2327   | Layout 1             | `3cffd7d6fe38`  |
| 2324   | Layout 1             | `3cffd7d6fe38`  |
| 2319   | Layout 1             | `3cffd7d6fe38`  |
| 2313   | Layout 1             | `3cffd7d6fe38`  |
| 2308   | Layout 1             | `3cffd7d6fe38`  |
| 2302   | Layout 1             | `3cffd7d6fe38`  |
| 2295   | Layout 1             | `3cffd7d6fe38`  |
| 2290   | Layout 1             | `3cffd7d6fe38`  |
| 2284   | Layout 1             | `3cffd7d6fe38`  |
| 2276   | Layout 1             | `3cffd7d6fe38`  |
| 2269   | Layout 1             | `3cffd7d6fe38`  |
| 2259   | Layout 1             | `3cffd7d6fe38`  |
| 2250   | Layout 1             | `3cffd7d6fe38`  |
| 2243   | Layout 1             | `3cffd7d6fe38`  |
| 2235   | Layout 1             | `3cffd7d6fe38`  |
| 2229   | Layout 1             | `3cffd7d6fe38`  |
| 2224   | Layout 1             | `3cffd7d6fe38`  |
| 2218   | Layout 1             | `3cffd7d6fe38`  |
| 2215   | Layout 1             | `3cffd7d6fe38`  |
| 2207   | Layout 1             | `3cffd7d6fe38`  |
| 2203   | Layout 1             | `3cffd7d6fe38`  |
| 2196   | Layout 1             | `3cffd7d6fe38`  |
| 2192   | Layout 1             | `3cffd7d6fe38`  |
| 2189   | Layout 1             | `3cffd7d6fe38`  |
| 2183   | Layout 1             | `3cffd7d6fe38`  |
| 2179   | Layout 1             | `3cffd7d6fe38`  |
| 2171   | Layout 1             | `3cffd7d6fe38`  |
| 2163   | Layout 1             | `3cffd7d6fe38`  |
| 2156   | Layout 1             | `3cffd7d6fe38`  |
| 2151   | Layout 1             | `3cffd7d6fe38`  |
| 2147   | Layout 1             | `3cffd7d6fe38`  |
| 2142   | Layout 1             | `3cffd7d6fe38`  |
| 2138   | Layout 1             | `3cffd7d6fe38`  |
| 2134   | Layout 1             | `3cffd7d6fe38`  |
| 2130   | Layout 1             | `3cffd7d6fe38`  |
| 2122   | Layout 1             | `3cffd7d6fe38`  |
| 2107   | Layout 1             | `3cffd7d6fe38`  |
| 2098   | Layout 1             | `3cffd7d6fe38`  |
| 2089   | Layout 1             | `3cffd7d6fe38`  |
| 2081   | Layout 1             | `3cffd7d6fe38`  |
| 2073   | Layout 1             | `3cffd7d6fe38`  |
| 2067   | Layout 1             | `3cffd7d6fe38`  |
| 2063   | Layout 1             | `3cffd7d6fe38`  |
| 2059   | Layout 1             | `3cffd7d6fe38`  |
| 2052   | Layout 1             | `3cffd7d6fe38`  |
| 2044   | Layout 1             | `3cffd7d6fe38`  |
| 2039   | Layout 1             | `3cffd7d6fe38`  |
| 2032   | Layout 1             | `3cffd7d6fe38`  |
| 2025   | Layout 1             | `3cffd7d6fe38`  |
| 2011   | Layout 1             | `3cffd7d6fe38`  |
| 2005   | Layout 1             | `3cffd7d6fe38`  |
| 2000   | Layout 1             | `3cffd7d6fe38`  |
| 1996   | Layout 1             | `3cffd7d6fe38`  |
| 1991   | Layout 1             | `3cffd7d6fe38`  |
| 1985   | Layout 1             | `3cffd7d6fe38`  |
| 1980   | Layout 1             | `3cffd7d6fe38`  |
| 1969   | Layout 1             | `3cffd7d6fe38`  |
| 1964   | Layout 1             | `3cffd7d6fe38`  |
| 1958   | Layout 1             | `3cffd7d6fe38`  |
| 1950   | Layout 1             | `3cffd7d6fe38`  |
| 1945   | Layout 1             | `3cffd7d6fe38`  |
| 1937   | Layout 1             | `3cffd7d6fe38`  |
| 1933   | Layout 1             | `3cffd7d6fe38`  |
| 1927   | Layout 1             | `3cffd7d6fe38`  |
| 1921   | Layout 1             | `3cffd7d6fe38`  |
| 1914   | Layout 1             | `3cffd7d6fe38`  |
| 1908   | Layout 1             | `3cffd7d6fe38`  |
| 1897   | Layout 1             | `3cffd7d6fe38`  |
| 1892   | Layout 1             | `3cffd7d6fe38`  |
| 1886   | Layout 1             | `3cffd7d6fe38`  |
| 1881   | Layout 1             | `3cffd7d6fe38`  |
| 1871   | Layout 1             | `3cffd7d6fe38`  |
| 1866   | Layout 1             | `3cffd7d6fe38`  |
| 1862   | Layout 1             | `3cffd7d6fe38`  |
| 1854   | Layout 1             | `3cffd7d6fe38`  |
| 1846   | Layout 1             | `3cffd7d6fe38`  |
| 1838   | Layout 1             | `3cffd7d6fe38`  |
| 1832   | Layout 1             | `3cffd7d6fe38`  |
| 1826   | Layout 1             | `3cffd7d6fe38`  |
| 1822   | Layout 1             | `3cffd7d6fe38`  |
| 1818   | Layout 1             | `3cffd7d6fe38`  |
| 1804   | Layout 1             | `3cffd7d6fe38`  |
| 1794   | Layout 1             | `3cffd7d6fe38`  |
| 1790   | Layout 1             | `3cffd7d6fe38`  |
| 1784   | Layout 1             | `3cffd7d6fe38`  |
| 1774   | Layout 1             | `3cffd7d6fe38`  |
| 1771   | Layout 1             | `3cffd7d6fe38`  |
| 1762   | Layout 1             | `3cffd7d6fe38`  |
| 1759   | Layout 1             | `3cffd7d6fe38`  |
| 1754   | Layout 1             | `3cffd7d6fe38`  |
| 1749   | Layout 1             | `3cffd7d6fe38`  |
| 1743   | Layout 1             | `3cffd7d6fe38`  |
| 1737   | Layout 1             | `3cffd7d6fe38`  |
| 1731   | Layout 1             | `3cffd7d6fe38`  |
| 1725   | Layout 1             | `3cffd7d6fe38`  |
| 1717   | Layout 1             | `3cffd7d6fe38`  |
| 1710   | Layout 1             | `3cffd7d6fe38`  |
| 1704   | Layout 1             | `3cffd7d6fe38`  |
| 1698   | Layout 1             | `3cffd7d6fe38`  |
| 1690   | Layout 1             | `3cffd7d6fe38`  |
| 1685   | Layout 1             | `3cffd7d6fe38`  |
| 1680   | Layout 1             | `3cffd7d6fe38`  |
| 1674   | Layout 1             | `3cffd7d6fe38`  |
| 1668   | Layout 1             | `3cffd7d6fe38`  |
| 1659   | Layout 1             | `3cffd7d6fe38`  |
| 1649   | Layout 1             | `3cffd7d6fe38`  |
| 1642   | Layout 1             | `3cffd7d6fe38`  |
| 1636   | Layout 1             | `3cffd7d6fe38`  |
| 1628   | Layout 1             | `3cffd7d6fe38`  |
| 1622   | Layout 1             | `3cffd7d6fe38`  |
| 1614   | Layout 1             | `3cffd7d6fe38`  |
| 1608   | Layout 1             | `3cffd7d6fe38`  |
| 1602   | Layout 1             | `3cffd7d6fe38`  |
| 1598   | Layout 1             | `3cffd7d6fe38`  |
| 1594   | Layout 1             | `3cffd7d6fe38`  |
| 1590   | Layout 1             | `3cffd7d6fe38`  |
| 1587   | Layout 1             | `3cffd7d6fe38`  |
| 1584   | Layout 1             | `3cffd7d6fe38`  |
| 1579   | Layout 1             | `3cffd7d6fe38`  |
| 1572   | Layout 1             | `3cffd7d6fe38`  |
| 1565   | Layout 1             | `3cffd7d6fe38`  |
| 1559   | Layout 1             | `3cffd7d6fe38`  |
| 1554   | Layout 1             | `3cffd7d6fe38`  |
| 1547   | Layout 1             | `3cffd7d6fe38`  |
| 1537   | Layout 1             | `3cffd7d6fe38`  |
| 1529   | Layout 1             | `3cffd7d6fe38`  |
| 1524   | Layout 1             | `3cffd7d6fe38`  |
| 1519   | Layout 1             | `3cffd7d6fe38`  |
| 1509   | Layout 1             | `3cffd7d6fe38`  |
| 1506   | Layout 1             | `3cffd7d6fe38`  |
| 1504   | Layout 1             | `3cffd7d6fe38`  |
| 1500   | Layout 1             | `3cffd7d6fe38`  |
| 1493   | Layout 1             | `3cffd7d6fe38`  |
| 1489   | Layout 1             | `3cffd7d6fe38`  |
| 1485   | Layout 1             | `3cffd7d6fe38`  |
| 1481   | Layout 1             | `3cffd7d6fe38`  |
| 1474   | Layout 1             | `3cffd7d6fe38`  |
| 1466   | Layout 1             | `3cffd7d6fe38`  |
| 1462   | Layout 1             | `3cffd7d6fe38`  |
| 1459   | Layout 1             | `3cffd7d6fe38`  |
| 1453   | Layout 1             | `3cffd7d6fe38`  |
| 1450   | Layout 1             | `3cffd7d6fe38`  |
| 1445   | Layout 1             | `3cffd7d6fe38`  |
| 1439   | Layout 1             | `3cffd7d6fe38`  |
| 1433   | Layout 1             | `3cffd7d6fe38`  |
| 1430   | Layout 1             | `3cffd7d6fe38`  |
| 1426   | Layout 1             | `3cffd7d6fe38`  |
| 1421   | Layout 1             | `3cffd7d6fe38`  |
| 1417   | Layout 1             | `3cffd7d6fe38`  |
| 1416   | Layout 1             | `3cffd7d6fe38`  |
| 1409   | Layout 1             | `3cffd7d6fe38`  |
| 1405   | Layout 1             | `3cffd7d6fe38`  |
| 1401   | Layout 1             | `3cffd7d6fe38`  |
| 1396   | Layout 1             | `3cffd7d6fe38`  |
| 1391   | Layout 1             | `3cffd7d6fe38`  |
| 1390   | Layout 1             | `3cffd7d6fe38`  |
| 1386   | Layout 1             | `3cffd7d6fe38`  |
| 1381   | Layout 1             | `3cffd7d6fe38`  |
| 1379   | Layout 1             | `3cffd7d6fe38`  |
| 1372   | Layout 1             | `3cffd7d6fe38`  |
| 1366   | Layout 1             | `3cffd7d6fe38`  |
| 1364   | Layout 1             | `3cffd7d6fe38`  |
| 1363   | Layout 1             | `3cffd7d6fe38`  |
| 1360   | Layout 1             | `3cffd7d6fe38`  |
| 1358   | Layout 1             | `3cffd7d6fe38`  |
| 1355   | Layout 1             | `3cffd7d6fe38`  |
| 1351   | Layout 1             | `3cffd7d6fe38`  |
| 1348   | Layout 1             | `3cffd7d6fe38`  |
| 1346   | Layout 1             | `3cffd7d6fe38`  |
| 1341   | No documented layout | `3cffd7d6fe38`  |
| 1340   | No documented layout | `3cffd7d6fe38`  |
| 1338   | No documented layout | `3cffd7d6fe38`  |
| 1335   | No documented layout | `3cffd7d6fe38`  |
| 1333   | No documented layout | `3cffd7d6fe38`  |
| 1329   | No documented layout | `3cffd7d6fe38`  |
| 1327   | No documented layout | `3cffd7d6fe38`  |
| 1324   | No documented layout | `3cffd7d6fe38`  |
| 1321   | No documented layout | `3cffd7d6fe38`  |
| 1319   | No documented layout | `3cffd7d6fe38`  |
| 1318   | No documented layout | `3cffd7d6fe38`  |
| 1316   | No documented layout | `3cffd7d6fe38`  |
| 1313   | No documented layout | `3cffd7d6fe38`  |
| 1311   | No documented layout | `3cffd7d6fe38`  |
| 1309   | No documented layout | `3cffd7d6fe38`  |
| 1304   | No documented layout | `3cffd7d6fe38`  |
| 1292   | No documented layout | `3cffd7d6fe38`  |
| 1286   | No documented layout | `3cffd7d6fe38`  |
| 1280   | No documented layout | `3cffd7d6fe38`  |
| 1276   | No documented layout | `3cffd7d6fe38`  |
| 1267   | No file              | `3cffd7d6fe38`  |
| 1261   | No file              | `3cffd7d6fe38`  |
| 1256   | No file              | `3cffd7d6fe38`  |
| 1250   | No file              | `3cffd7d6fe38`  |
| 1246   | No file              | `3cffd7d6fe38`  |
| 1239   | No file              | `3cffd7d6fe38`  |
| 1230   | No file              | `3cffd7d6fe38`  |
| 1226   | No file              | `3cffd7d6fe38`  |
| 1220   | No file              | `3cffd7d6fe38`  |
| 1217   | No file              | `3cffd7d6fe38`  |
| 1211   | No file              | `3cffd7d6fe38`  |
| 1210   | No file              | `3cffd7d6fe38`  |
| 1208   | No file              | `3cffd7d6fe38`  |
| 1203   | No file              | `3cffd7d6fe38`  |
| 1197   | No file              | `3cffd7d6fe38`  |
| 1194   | No file              | `3cffd7d6fe38`  |
| 1192   | No file              | `3cffd7d6fe38`  |
| 1187   | No file              | `3cffd7d6fe38`  |
| 1183   | No file              | `3cffd7d6fe38`  |
| 1177   | No file              | `3cffd7d6fe38`  |
| 1173   | No file              | `3cffd7d6fe38`  |
| 1167   | No file              | `3cffd7d6fe38`  |
| 1164   | No file              | `3cffd7d6fe38`  |
| 1156   | No file              | `3cffd7d6fe38`  |
| 1149   | No file              | `3cffd7d6fe38`  |
| 1144   | No file              | `3cffd7d6fe38`  |
| 1137   | No file              | `3cffd7d6fe38`  |
| 1132   | No file              | `3cffd7d6fe38`  |
| 1127   | No file              | `3cffd7d6fe38`  |
| 1122   | No file              | `3cffd7d6fe38`  |
| 1118   | No file              | `3cffd7d6fe38`  |
| 1114   | No file              | `3cffd7d6fe38`  |
| 1109   | No file              | `3cffd7d6fe38`  |
| 1102   | No file              | `3cffd7d6fe38`  |
| 1096   | No file              | `3cffd7d6fe38`  |
| 1088   | No file              | `3cffd7d6fe38`  |
| 1081   | No file              | `3cffd7d6fe38`  |
| 1076   | No file              | `3cffd7d6fe38`  |
| 1069   | No file              | `3cffd7d6fe38`  |
| 1064   | No file              | `3cffd7d6fe38`  |
| 1058   | No file              | `3cffd7d6fe38`  |
| 1051   | No file              | `3cffd7d6fe38`  |
| 1044   | No file              | `3cffd7d6fe38`  |
| 1036   | No file              | `3cffd7d6fe38`  |
| 1026   | No file              | `3cffd7d6fe38`  |
| 1016   | No file              | `3cffd7d6fe38`  |
| 1009   | No file              | `3cffd7d6fe38`  |
| 1005   | No file              | `3cffd7d6fe38`  |
| 1000   | No file              | `3cffd7d6fe38`  |
| 998    | No file              | `3cffd7d6fe38`  |
| 990    | No file              | `3cffd7d6fe38`  |
| 979    | No file              | `3cffd7d6fe38`  |
| 972    | No file              | `3cffd7d6fe38`  |
| 963    | No file              | `3cffd7d6fe38`  |
| 955    | No file              | `3cffd7d6fe38`  |
| 946    | No file              | `3cffd7d6fe38`  |
| 938    | No file              | `3cffd7d6fe38`  |
| 927    | No file              | `3cffd7d6fe38`  |
| 911    | No file              | `3cffd7d6fe38`  |
| 904    | No file              | `3cffd7d6fe38`  |
| 899    | No file              | `3cffd7d6fe38`  |
| 894    | No file              | `3cffd7d6fe38`  |
| 885    | No file              | `3cffd7d6fe38`  |
| 879    | No file              | `3cffd7d6fe38`  |
| 872    | No file              | `3cffd7d6fe38`  |
| 864    | No file              | `3cffd7d6fe38`  |
| 855    | No file              | `3cffd7d6fe38`  |
| 853    | No file              | `3cffd7d6fe38`  |
| 845    | No file              | `3cffd7d6fe38`  |
| 837    | No file              | `3cffd7d6fe38`  |
| 829    | No file              | `3cffd7d6fe38`  |
| 822    | No file              | `3cffd7d6fe38`  |
| 814    | No file              | `3cffd7d6fe38`  |
| 805    | No file              | `3cffd7d6fe38`  |
| 794    | No file              | `3cffd7d6fe38`  |
| 787    | No file              | `3cffd7d6fe38`  |
| 780    | No file              | `3cffd7d6fe38`  |
| 771    | No file              | `3cffd7d6fe38`  |
| 760    | No file              | `3cffd7d6fe38`  |
| 748    | No file              | `3cffd7d6fe38`  |
| 741    | No file              | `3cffd7d6fe38`  |
| 736    | No file              | `3cffd7d6fe38`  |
| 731    | No file              | `3cffd7d6fe38`  |
| 723    | No file              | `3cffd7d6fe38`  |
| 711    | No file              | `3cffd7d6fe38`  |
| 707    | No file              | `3cffd7d6fe38`  |
| 697    | No file              | `3cffd7d6fe38`  |
| 689    | No file              | `3cffd7d6fe38`  |
| 683    | No file              | `3cffd7d6fe38`  |
| 678    | No file              | `3cffd7d6fe38`  |
| 670    | No file              | `3cffd7d6fe38`  |
| 661    | No file              | `3cffd7d6fe38`  |
| 656    | No file              | `3cffd7d6fe38`  |
| 652    | No file              | `3cffd7d6fe38`  |
| 643    | No file              | `3cffd7d6fe38`  |
| 637    | No file              | `3cffd7d6fe38`  |
| 630    | No file              | `3cffd7d6fe38`  |
| 627    | No file              | `3cffd7d6fe38`  |
| 621    | No file              | `3cffd7d6fe38`  |
| 617    | No file              | `3cffd7d6fe38`  |
| 615    | No file              | `3cffd7d6fe38`  |
| 606    | No file              | `3cffd7d6fe38`  |
| 599    | No file              | `3cffd7d6fe38`  |
| 592    | No file              | `3cffd7d6fe38`  |
| 586    | No file              | `3cffd7d6fe38`  |
| 577    | No file              | `3cffd7d6fe38`  |
| 569    | No file              | `3cffd7d6fe38`  |
| 561    | No file              | `3cffd7d6fe38`  |
| 554    | No file              | `3cffd7d6fe38`  |
| 542    | No file              | `3cffd7d6fe38`  |
| 532    | No file              | `3cffd7d6fe38`  |
| 531    | No file              | `3cffd7d6fe38`  |
| 526    | No file              | `3cffd7d6fe38`  |
| 521    | No file              | `3cffd7d6fe38`  |
| 517    | No file              | `3cffd7d6fe38`  |
| 510    | No file              | `3cffd7d6fe38`  |
| 508    | No file              | `3cffd7d6fe38`  |
| 504    | No file              | `3cffd7d6fe38`  |
| 497    | No file              | `3cffd7d6fe38`  |
| 491    | No file              | `3cffd7d6fe38`  |
| 485    | No file              | `3cffd7d6fe38`  |
| 478    | No file              | `3cffd7d6fe38`  |
| 472    | No file              | `3cffd7d6fe38`  |
| 466    | No file              | `3cffd7d6fe38`  |
| 457    | No file              | `3cffd7d6fe38`  |
| 452    | No file              | `3cffd7d6fe38`  |
| 449    | No file              | `3cffd7d6fe38`  |
| 435    | No file              | `3cffd7d6fe38`  |

<!-- versions:end -->

## Companion Files

| File                          | Required | Role                                                                 |
| ----------------------------- | -------- | -------------------------------------------------------------------- |
| `guildmanufactureoffset.dbss` | Optional | `product_item_key -> (data_offset, data_size)` index; the rows carry their own counts and can be walked without it |
| `languagedata_en.loc`         | Optional | Item names (type `0`), guild skill names (type `10`), guild house names (type `6`), exchange names (type `24`) and the category titles (type `37`, `GAME` sheet) |
| `itemexchangesource.bss`      | Optional | The exchange each row names. The handler reads the exchange name from the `EXCHANGE_NAME_KR` lookup index (see `docs/handler.md`), shows `[Guild] Ship License: Galley (7901)` in the Exchange column and links it to the exchange's row; it does not open the file |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened the entries of `guild_house_keys`, which are character keys,
to u32.

### File Layout

| Offset  | Type       | Field | Notes                                        |
| ------- | ---------- | ----- | -------------------------------------------- |
| `+0x00` | u32        | count | Number of rows; `16` on client 3474          |
| `+0x04` | Row[count] | rows  | Back to back to the end of the file; see Row |

### Row (variable: 117 bytes + guild house keys)

| Offset                  | Type                   | Field                | Notes                                                        |
| ----------------------- | ---------------------- | -------------------- | ------------------------------------------------------------ |
| `+0x00`                 | u32                    | product_item_key     | Item key (`enchant_level << 24 \| item_id`) of the product; the index key, unique per row |
| `+0x04`                 | u32                    | exchange_item_key    | [`itemexchangesource.bss`](../bss/itemexchangesource_bss.md) key the product slot's tooltip reads (`getExchangeKey()`); `7901` to `7932` and `9773` to `9776` on client 3474, all 16 `exchange_type` 8 (GuildHouseLargeCraft) rows |
| `+0x08`                 | u32                    | product_item_key_dup | Equal to `product_item_key` in every row                     |
| `+0x0C`                 | u64                    | time                 | `43200`, `72000` or `86400` on client 3474; the unit is an In-Game Check |
| `+0x14`                 | u64                    | price                | `10000` in every row of clients 1784 and 3474; see Open Questions |
| `+0x1C`                 | u64                    | product_item_limit   | `1` or `2` on client 3474                                    |
| `+0x24`                 | u32[6]                 | required_item_keys   | Item keys of the six material slots (`getRequiredItemEnchantKey(i)`); filled from slot 0, `0` for an empty slot |
| `+0x3C`                 | u64[6]                 | required_item_counts | Count per slot for one product (`getRequiredItemCount(i)`); `0` for an empty slot |
| `+0x6C`                 | u8                     | category             | Product window category, see Categories                     |
| `+0x6D`                 | u32                    | guild_house_count    | Number of `guild_house_keys`; `4`, `8` or `23` on client 3474 |
| `+0x71`                 | u32[guild_house_count] | guild_house_keys     | Character keys of the guild houses that can craft the product, ascending |
| `guild_house_keys+0x00` | u32                    | skill_key            | Guild skill the guild needs, `skill_no << 16 \| level`; level `1` in every row |

The rows are not sorted by key.

### `guildmanufactureoffset.dbss`

| Offset  | Type              | Field | Notes                                     |
| ------- | ----------------- | ----- | ----------------------------------------- |
| `+0x00` | u32               | count | Equals the `guildmanufacture.dbss` count  |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer; see Offset Row      |

### Offset Row (12 bytes)

| Offset  | Type | Field            | Notes                                                    |
| ------- | ---- | ---------------- | -------------------------------------------------------- |
| `+0x00` | u32  | product_item_key | `product_item_key` of the row                            |
| `+0x04` | u32  | data_offset      | Row start + 4, at `exchange_item_key`                    |
| `+0x08` | u32  | data_size        | Row size - 4: `117 + 4 * guild_house_count - 4`          |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`. The index
rows are not in file order; on clients 1784 and 3474 every index row points
at the row with its key and covers the rest of it.

## Layout 2

The entries of `guild_house_keys` are u16, and the index `data_size` is `117 + 2
* guild_house_count - 4`.

### Row (variable: 117 bytes + guild house keys)

| Offset                  | Type                   | Field                | Notes                                                        |
| ----------------------- | ---------------------- | -------------------- | ------------------------------------------------------------ |
| `+0x00`                 | u32                    | product_item_key | |
| `+0x04`                 | u32                    | exchange_item_key | |
| `+0x08`                 | u32                    | product_item_key_dup | |
| `+0x0C`                 | u64                    | time | |
| `+0x14`                 | u64                    | price | |
| `+0x1C`                 | u64                    | product_item_limit | |
| `+0x24`                 | u32[6]                 | required_item_keys | |
| `+0x3C`                 | u64[6]                 | required_item_counts | |
| `+0x6C`                 | u8                     | category | |
| `+0x6D`                 | u32                    | guild_house_count | |
| `+0x71`                 | u16[guild_house_count] | guild_house_keys | |
| `guild_house_keys+0x00` | u32                    | skill_key | |

## Layout 1

### Row (variable: 115 bytes + guild house keys)

| Offset                  | Type                   | Field                | Notes                                  |
| ----------------------- | ---------------------- | -------------------- | -------------------------------------- |
| `+0x00`                 | u32                    | product_item_key     |                                        |
| `+0x04`                 | u16                    | exchange_item_key    | Two bytes here, four in Layout 2       |
| `+0x06`                 | u32                    | product_item_key_dup |                                        |
| `+0x0A`                 | u64                    | time                 |                                        |
| `+0x12`                 | u64                    | price                |                                        |
| `+0x1A`                 | u64                    | product_item_limit   |                                        |
| `+0x22`                 | u32[6]                 | required_item_keys   |                                        |
| `+0x3A`                 | u64[6]                 | required_item_counts |                                        |
| `+0x6A`                 | u8                     | category             |                                        |
| `+0x6B`                 | u32                    | guild_house_count    |                                        |
| `+0x6F`                 | u16[guild_house_count] | guild_house_keys     |                                        |
| `guild_house_keys+0x00` | u32                    | skill_key            |                                        |

Every row is 2 bytes shorter than in Layout 2, and the index's `data_size`
is `115 + 2 * guild_house_count - 4`. Client 1784 has 17 rows. Client 3474
drops `50007` ([Guild] Registration: Valencia Elephant) and the four "for
Combat" elephant items `59002`, `59102`, `59202` and `59302` (Steel Mask,
Steel Armor, Silk Saddle, Silk Stirrups), and adds the four Improved Galley
parts `49794` to `49797`.

## Categories

The product window (`panel_guild_manufactureselect_all.luac`) groups the
products by `getCategoryNo()` and titles each group with a `GAME` sheet key.
The fourth group exists only when the client's `_ContentsGroup_SummonGuildDrill`
is set, and its key skips `CATEGORY3`.

| Value | `GAME` key                               | Title (client 3474)      | Rows (client 3474) |
| ----- | ---------------------------------------- | ------------------------ | ------------------ |
| `0`   | `LUA_GUILD_MANUFACTURE_SELECT_CATEGORY0` | License and Registration | 2                  |
| `1`   | `LUA_GUILD_MANUFACTURE_SELECT_CATEGORY1` | Mount Equipment          | 12                 |
| `2`   | `LUA_GUILD_MANUFACTURE_SELECT_CATEGORY2` | Mount Recovery           | 2                  |
| `3`   | `LUA_GUILD_MANUFACTURE_SELECT_CATEGORY4` | Resource Gathering Tool  | 0                  |

## Field Names

The row is the `GuildManufactureInfo` sheet of the version 1784 server
datasheets, matched by `ProductItemNo`. The 2016 client has no guild
crafting structure, so the names come from the sheet columns and the Lua
getters.

| Field                | Column                       | Same value (client 1784) | Same value (client 3474) |
| -------------------- | ---------------------------- | ------------------------ | ------------------------ |
| product_item_key     | `ProductItemNo`              | 17 of 17 rows            | 12 of 16 rows            |
| exchange_item_key    | `ExchangeItemKey`            | 17 of 17                 | 12 of 12                 |
| category             | `CategoryNo`                 | 17 of 17                 | 12 of 12                 |
| guild_house_keys     | `GuildHouse`                 | 17 of 17, as a set       | 12 of 12, as a set       |
| skill_key            | `SkillNo1` (the skill_no half) | 17 of 17               | 12 of 12                 |
| required_item_keys   | `RequiredItemNo0` to `5`     | 17 of 17                 | 6 of 12                  |
| required_item_counts | `RequiredItemCount0` to `5`  | 17 of 17                 | 2 of 12                  |
| time                 | `Time`                       | 17 of 17                 | 12 of 12                 |
| price                | `Price`                      | 17 of 17                 | 12 of 12                 |
| product_item_limit   | `ProductItemLimit`           | 17 of 17                 | 12 of 12                 |

The four Improved Galley rows of client 3474 (`49794` to `49797`) are not
in the sheet. Of the 12 shared rows, five dropped their last material
(`54026` and the galley parts `49709` to `49712`), `50119` needs `9916` in
place of `50007` in slot 1, and the four Capotia rows keep their items with
new counts. The sheet lists `GuildHouse` with `2569` after
`2691`; the file stores the keys ascending. An empty sheet cell is `0` in
the file. The sheet's `ContentsOption` column has no field: the 13 sheet
rows missing from client 1784 are the rows whose option is `1000`, `1449` or
`1636`.

## Notes

- The Guild Crafting window (`panel_guild_manufacture_all_1.luac`) shows
  `__eGuildManufactureRequiredItemCount` material slots per product. For a
  slot it reads the key from the guild's current crafting job and the count
  of one product from this file, multiplied by the job's product count.
- The guide text `LUA_GUILD_MANUFACTURE_NOTICE_INFORMATION` says a guild
  needs a guild house that can craft the item, won at the guild house
  auction, and the guild skill needed for it; these are `guild_house_keys`
  and `skill_key`.
- On client 3474 the guild house lists are three sets: `2110`, `2140`,
  `2880`, `2905` (Velia, Olvia, Altinova Guild House 1 and 2) for the galley
  rows, `3351` to `3358` (Cadry, Pujiya and the other Valencia guild houses)
  for the elephant rows, and all 23 for the two Mount Recovery rows.
- The guild skills on client 3474 are `65042` and `65043` (Building Boat Lv.
  1 and 2), `65052` and `65053` (Monstrous Force Lv. 1 and 2) and `65059`
  (Fully Prepared). The level in the skill name belongs to the skill number;
  the key's level half is `1`.
- No decompiled guild crafting Lua reads `product_item_limit`. The `GAME`
  key `LUA_GUILD_MANUFACTURE_COUNT_LIMIT` reads "Daily Crafting Limit:
  {itemLimit}" on client 3474.

## Open Questions

### What price Is

`price` is `10000` in every row of both clients and matches the sheet's
`Price` column. The Complete Now cost the window shows
(`FromClient_Guild_Manufacture_All_CompletePrice`) comes from the server as
`price_s64`, so the Lua does not show whether this is the start cost, the
Complete Now cost or something else.

## In-Game Checks

### Unit of time

Needs item: the materials of [[Guild] Galley: Cloud Breeze Sail](https://bdocodex.com/us/item/49712/)

Needs zone: a Velia, Olvia or Altinova guild house that your guild holds

Needs skill: guild skill Building Boat Lv. 2

1. Open the Guild Crafting window of that guild house.
2. Select [Guild] Galley: Cloud Breeze Sail and start crafting.
3. Read the finish time the window shows (Processing will finish on ...).

A finish time 20 hours after the start means `time` is seconds (`72000`).

### Daily Crafting Limit

Needs zone: a guild house with a Guild Crafting window that your guild holds

1. Open the Guild Crafting window of that guild house.
2. Select each item in the list and read the "Daily Crafting Limit" line.

A limit equal to the row's `product_item_limit` (`1` or `2` on client 3474)
confirms the field name.
