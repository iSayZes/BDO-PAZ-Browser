# `guildskill.bss` Format

## Purpose

The list of guild skills: one row per skill key, every one at level `1`.
On client 3474 the file has 766 rows, skill numbers 62xxx (585), 65xxx
(177) and the four Giant Mudster boss summons 54414 to 54417. The rows are
the skills of [skill](../dbss/skill_dbss.md) by their `skill_key`; guild skills cost
guild points, whose levels are in
[guildskillexperience](../dbss/guildskillexperience_dbss.md).
[guildspecialskillright](guildspecialskillright_bss.md) sets which member
grades may use eight of them, and the 44 skill numbers of
[guildhousecraftskill](../dbss/guildhousecraftskill_dbss.md) are all rows here
(client 3474).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes | Records | Row bytes |
| ------ | -------------- | ---------------- | ----- | ------- | --------- |
| 1      | 1187 and later | `guildskill.bss` | 3,084 | 766 Row | 4         |

| Layout | File             | Known            | Unknown    |
| ------ | ---------------- | ---------------- | ---------- |
| 1      | `guildskill.bss` | 3,084 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `1d4aa5e4cad1`  |
| 3561   | Layout 1 | `1d4aa5e4cad1`  |
| 3537   | Layout 1 | `1d4aa5e4cad1`  |
| 3483   | Layout 1 | `1d4aa5e4cad1`  |
| 3482   | Layout 1 | `1d4aa5e4cad1`  |
| 3474   | Layout 1 | `1d4aa5e4cad1`  |
| 3473   | Layout 1 | `1d4aa5e4cad1`  |
| 3464   | Layout 1 | `1d4aa5e4cad1`  |
| 3458   | Layout 1 | `1d4aa5e4cad1`  |
| 3454   | Layout 1 | `1d4aa5e4cad1`  |
| 3444   | Layout 1 | `1d4aa5e4cad1`  |
| 3435   | Layout 1 | `1d4aa5e4cad1`  |
| 3426   | Layout 1 | `1d4aa5e4cad1`  |
| 3418   | Layout 1 | `1d4aa5e4cad1`  |
| 3412   | Layout 1 | `1d4aa5e4cad1`  |
| 3402   | Layout 1 | `1d4aa5e4cad1`  |
| 3396   | Layout 1 | `1d4aa5e4cad1`  |
| 3387   | Layout 1 | `1d4aa5e4cad1`  |
| 3381   | Layout 1 | `1d4aa5e4cad1`  |
| 3373   | Layout 1 | `1d4aa5e4cad1`  |
| 3364   | Layout 1 | `1d4aa5e4cad1`  |
| 3356   | Layout 1 | `1d4aa5e4cad1`  |
| 3349   | Layout 1 | `1d4aa5e4cad1`  |
| 3342   | Layout 1 | `1d4aa5e4cad1`  |
| 3335   | Layout 1 | `1d4aa5e4cad1`  |
| 3326   | Layout 1 | `1d4aa5e4cad1`  |
| 3321   | Layout 1 | `1d4aa5e4cad1`  |
| 3314   | Layout 1 | `1d4aa5e4cad1`  |
| 3303   | Layout 1 | `1d4aa5e4cad1`  |
| 3302   | Layout 1 | `1d4aa5e4cad1`  |
| 3293   | Layout 1 | `1d4aa5e4cad1`  |
| 3283   | Layout 1 | `1d4aa5e4cad1`  |
| 3275   | Layout 1 | `1d4aa5e4cad1`  |
| 3267   | Layout 1 | `1d4aa5e4cad1`  |
| 3258   | Layout 1 | `1d4aa5e4cad1`  |
| 3251   | Layout 1 | `1d4aa5e4cad1`  |
| 3242   | Layout 1 | `1d4aa5e4cad1`  |
| 3235   | Layout 1 | `1d4aa5e4cad1`  |
| 3229   | Layout 1 | `1d4aa5e4cad1`  |
| 3212   | Layout 1 | `1d4aa5e4cad1`  |
| 3203   | Layout 1 | `1d4aa5e4cad1`  |
| 3193   | Layout 1 | `1d4aa5e4cad1`  |
| 3186   | Layout 1 | `1d4aa5e4cad1`  |
| 3177   | Layout 1 | `1d4aa5e4cad1`  |
| 3169   | Layout 1 | `1d4aa5e4cad1`  |
| 3158   | Layout 1 | `1d4aa5e4cad1`  |
| 3151   | Layout 1 | `1d4aa5e4cad1`  |
| 3144   | Layout 1 | `1d4aa5e4cad1`  |
| 3133   | Layout 1 | `1d4aa5e4cad1`  |
| 3125   | Layout 1 | `1d4aa5e4cad1`  |
| 3118   | Layout 1 | `1d4aa5e4cad1`  |
| 3111   | Layout 1 | `1d4aa5e4cad1`  |
| 3103   | Layout 1 | `1d4aa5e4cad1`  |
| 3095   | Layout 1 | `1d4aa5e4cad1`  |
| 3086   | Layout 1 | `1d4aa5e4cad1`  |
| 3072   | Layout 1 | `1d4aa5e4cad1`  |
| 3062   | Layout 1 | `1d4aa5e4cad1`  |
| 3052   | Layout 1 | `1d4aa5e4cad1`  |
| 3045   | Layout 1 | `1d4aa5e4cad1`  |
| 3037   | Layout 1 | `1d4aa5e4cad1`  |
| 3030   | Layout 1 | `1d4aa5e4cad1`  |
| 3021   | Layout 1 | `1d4aa5e4cad1`  |
| 3012   | Layout 1 | `1d4aa5e4cad1`  |
| 3002   | Layout 1 | `1d4aa5e4cad1`  |
| 2995   | Layout 1 | `1d4aa5e4cad1`  |
| 2987   | Layout 1 | `1d4aa5e4cad1`  |
| 2978   | Layout 1 | `1d4aa5e4cad1`  |
| 2970   | Layout 1 | `1d4aa5e4cad1`  |
| 2959   | Layout 1 | `1d4aa5e4cad1`  |
| 2951   | Layout 1 | `1d4aa5e4cad1`  |
| 2942   | Layout 1 | `1d4aa5e4cad1`  |
| 2935   | Layout 1 | `1d4aa5e4cad1`  |
| 2932   | Layout 1 | `1d4aa5e4cad1`  |
| 2923   | Layout 1 | `1d4aa5e4cad1`  |
| 2919   | Layout 1 | `1d4aa5e4cad1`  |
| 2907   | Layout 1 | `1d4aa5e4cad1`  |
| 2900   | Layout 1 | `1d4aa5e4cad1`  |
| 2891   | Layout 1 | `1d4aa5e4cad1`  |
| 2882   | Layout 1 | `1d4aa5e4cad1`  |
| 2872   | Layout 1 | `1d4aa5e4cad1`  |
| 2863   | Layout 1 | `1d4aa5e4cad1`  |
| 2855   | Layout 1 | `1d4aa5e4cad1`  |
| 2849   | Layout 1 | `1d4aa5e4cad1`  |
| 2844   | Layout 1 | `1d4aa5e4cad1`  |
| 2834   | Layout 1 | `1d4aa5e4cad1`  |
| 2825   | Layout 1 | `1d4aa5e4cad1`  |
| 2819   | Layout 1 | `1d4aa5e4cad1`  |
| 2811   | Layout 1 | `1d4aa5e4cad1`  |
| 2803   | Layout 1 | `1d4aa5e4cad1`  |
| 2794   | Layout 1 | `1d4aa5e4cad1`  |
| 2783   | Layout 1 | `1d4aa5e4cad1`  |
| 2774   | Layout 1 | `1d4aa5e4cad1`  |
| 2765   | Layout 1 | `1d4aa5e4cad1`  |
| 2756   | Layout 1 | `1d4aa5e4cad1`  |
| 2750   | Layout 1 | `1d4aa5e4cad1`  |
| 2743   | Layout 1 | `1d4aa5e4cad1`  |
| 2736   | Layout 1 | `1d4aa5e4cad1`  |
| 2726   | Layout 1 | `1d4aa5e4cad1`  |
| 2717   | Layout 1 | `1d4aa5e4cad1`  |
| 2709   | Layout 1 | `1d4aa5e4cad1`  |
| 2703   | Layout 1 | `1d4aa5e4cad1`  |
| 2695   | Layout 1 | `1d4aa5e4cad1`  |
| 2684   | Layout 1 | `1d4aa5e4cad1`  |
| 2672   | Layout 1 | `1d4aa5e4cad1`  |
| 2665   | Layout 1 | `1d4aa5e4cad1`  |
| 2657   | Layout 1 | `1d4aa5e4cad1`  |
| 2649   | Layout 1 | `1d4aa5e4cad1`  |
| 2644   | Layout 1 | `1d4aa5e4cad1`  |
| 2637   | Layout 1 | `1d4aa5e4cad1`  |
| 2629   | Layout 1 | `1d4aa5e4cad1`  |
| 2619   | Layout 1 | `1d4aa5e4cad1`  |
| 2612   | Layout 1 | `1d4aa5e4cad1`  |
| 2606   | Layout 1 | `1d4aa5e4cad1`  |
| 2602   | Layout 1 | `1d4aa5e4cad1`  |
| 2601   | Layout 1 | `1d4aa5e4cad1`  |
| 2592   | Layout 1 | `1d4aa5e4cad1`  |
| 2583   | Layout 1 | `1d4aa5e4cad1`  |
| 2575   | Layout 1 | `1d4aa5e4cad1`  |
| 2567   | Layout 1 | `1d4aa5e4cad1`  |
| 2560   | Layout 1 | `1d4aa5e4cad1`  |
| 2553   | Layout 1 | `1d4aa5e4cad1`  |
| 2545   | Layout 1 | `1d4aa5e4cad1`  |
| 2538   | Layout 1 | `1d4aa5e4cad1`  |
| 2529   | Layout 1 | `1d4aa5e4cad1`  |
| 2519   | Layout 1 | `1d4aa5e4cad1`  |
| 2513   | Layout 1 | `1d4aa5e4cad1`  |
| 2510   | Layout 1 | `1d4aa5e4cad1`  |
| 2507   | Layout 1 | `1d4aa5e4cad1`  |
| 2503   | Layout 1 | `1d4aa5e4cad1`  |
| 2498   | Layout 1 | `1d4aa5e4cad1`  |
| 2492   | Layout 1 | `1d4aa5e4cad1`  |
| 2487   | Layout 1 | `1d4aa5e4cad1`  |
| 2480   | Layout 1 | `1d4aa5e4cad1`  |
| 2474   | Layout 1 | `1d4aa5e4cad1`  |
| 2468   | Layout 1 | `1d4aa5e4cad1`  |
| 2460   | Layout 1 | `1d4aa5e4cad1`  |
| 2453   | Layout 1 | `1d4aa5e4cad1`  |
| 2444   | Layout 1 | `1d4aa5e4cad1`  |
| 2438   | Layout 1 | `1d4aa5e4cad1`  |
| 2434   | Layout 1 | `1d4aa5e4cad1`  |
| 2429   | Layout 1 | `1d4aa5e4cad1`  |
| 2421   | Layout 1 | `1d4aa5e4cad1`  |
| 2414   | Layout 1 | `1d4aa5e4cad1`  |
| 2407   | Layout 1 | `1d4aa5e4cad1`  |
| 2401   | Layout 1 | `1d4aa5e4cad1`  |
| 2397   | Layout 1 | `1d4aa5e4cad1`  |
| 2393   | Layout 1 | `1d4aa5e4cad1`  |
| 2384   | Layout 1 | `1d4aa5e4cad1`  |
| 2378   | Layout 1 | `1d4aa5e4cad1`  |
| 2372   | Layout 1 | `1d4aa5e4cad1`  |
| 2358   | Layout 1 | `1d4aa5e4cad1`  |
| 2352   | Layout 1 | `1d4aa5e4cad1`  |
| 2347   | Layout 1 | `1d4aa5e4cad1`  |
| 2343   | Layout 1 | `1d4aa5e4cad1`  |
| 2335   | Layout 1 | `1d4aa5e4cad1`  |
| 2327   | Layout 1 | `1d4aa5e4cad1`  |
| 2324   | Layout 1 | `1d4aa5e4cad1`  |
| 2319   | Layout 1 | `1d4aa5e4cad1`  |
| 2313   | Layout 1 | `1d4aa5e4cad1`  |
| 2308   | Layout 1 | `1d4aa5e4cad1`  |
| 2302   | Layout 1 | `1d4aa5e4cad1`  |
| 2295   | Layout 1 | `1d4aa5e4cad1`  |
| 2290   | Layout 1 | `1d4aa5e4cad1`  |
| 2284   | Layout 1 | `1d4aa5e4cad1`  |
| 2276   | Layout 1 | `1d4aa5e4cad1`  |
| 2269   | Layout 1 | `1d4aa5e4cad1`  |
| 2259   | Layout 1 | `1d4aa5e4cad1`  |
| 2250   | Layout 1 | `1d4aa5e4cad1`  |
| 2243   | Layout 1 | `1d4aa5e4cad1`  |
| 2235   | Layout 1 | `1d4aa5e4cad1`  |
| 2229   | Layout 1 | `1d4aa5e4cad1`  |
| 2224   | Layout 1 | `1d4aa5e4cad1`  |
| 2218   | Layout 1 | `1d4aa5e4cad1`  |
| 2215   | Layout 1 | `1d4aa5e4cad1`  |
| 2207   | Layout 1 | `1d4aa5e4cad1`  |
| 2203   | Layout 1 | `1d4aa5e4cad1`  |
| 2196   | Layout 1 | `1d4aa5e4cad1`  |
| 2192   | Layout 1 | `1d4aa5e4cad1`  |
| 2189   | Layout 1 | `1d4aa5e4cad1`  |
| 2183   | Layout 1 | `1d4aa5e4cad1`  |
| 2179   | Layout 1 | `1d4aa5e4cad1`  |
| 2171   | Layout 1 | `1d4aa5e4cad1`  |
| 2163   | Layout 1 | `1d4aa5e4cad1`  |
| 2156   | Layout 1 | `1d4aa5e4cad1`  |
| 2151   | Layout 1 | `1d4aa5e4cad1`  |
| 2147   | Layout 1 | `1d4aa5e4cad1`  |
| 2142   | Layout 1 | `1d4aa5e4cad1`  |
| 2138   | Layout 1 | `1d4aa5e4cad1`  |
| 2134   | Layout 1 | `1d4aa5e4cad1`  |
| 2130   | Layout 1 | `1d4aa5e4cad1`  |
| 2122   | Layout 1 | `1d4aa5e4cad1`  |
| 2107   | Layout 1 | `1d4aa5e4cad1`  |
| 2098   | Layout 1 | `1d4aa5e4cad1`  |
| 2089   | Layout 1 | `1d4aa5e4cad1`  |
| 2081   | Layout 1 | `1d4aa5e4cad1`  |
| 2073   | Layout 1 | `1d4aa5e4cad1`  |
| 2067   | Layout 1 | `1d4aa5e4cad1`  |
| 2063   | Layout 1 | `1d4aa5e4cad1`  |
| 2059   | Layout 1 | `1d4aa5e4cad1`  |
| 2052   | Layout 1 | `1d4aa5e4cad1`  |
| 2044   | Layout 1 | `1d4aa5e4cad1`  |
| 2039   | Layout 1 | `1d4aa5e4cad1`  |
| 2032   | Layout 1 | `1d4aa5e4cad1`  |
| 2025   | Layout 1 | `1d4aa5e4cad1`  |
| 2011   | Layout 1 | `1d4aa5e4cad1`  |
| 2005   | Layout 1 | `1d4aa5e4cad1`  |
| 2000   | Layout 1 | `1d4aa5e4cad1`  |
| 1996   | Layout 1 | `1d4aa5e4cad1`  |
| 1991   | Layout 1 | `1d4aa5e4cad1`  |
| 1985   | Layout 1 | `1d4aa5e4cad1`  |
| 1980   | Layout 1 | `1d4aa5e4cad1`  |
| 1969   | Layout 1 | `1d4aa5e4cad1`  |
| 1964   | Layout 1 | `1d4aa5e4cad1`  |
| 1958   | Layout 1 | `1d4aa5e4cad1`  |
| 1950   | Layout 1 | `1d4aa5e4cad1`  |
| 1945   | Layout 1 | `1d4aa5e4cad1`  |
| 1937   | Layout 1 | `1d4aa5e4cad1`  |
| 1933   | Layout 1 | `1d4aa5e4cad1`  |
| 1927   | Layout 1 | `1d4aa5e4cad1`  |
| 1921   | Layout 1 | `1d4aa5e4cad1`  |
| 1914   | Layout 1 | `1d4aa5e4cad1`  |
| 1908   | Layout 1 | `1d4aa5e4cad1`  |
| 1897   | Layout 1 | `1d4aa5e4cad1`  |
| 1892   | Layout 1 | `1d4aa5e4cad1`  |
| 1886   | Layout 1 | `1d4aa5e4cad1`  |
| 1881   | Layout 1 | `1d4aa5e4cad1`  |
| 1871   | Layout 1 | `1d4aa5e4cad1`  |
| 1866   | Layout 1 | `1d4aa5e4cad1`  |
| 1862   | Layout 1 | `1d4aa5e4cad1`  |
| 1854   | Layout 1 | `1d4aa5e4cad1`  |
| 1846   | Layout 1 | `1d4aa5e4cad1`  |
| 1838   | Layout 1 | `1d4aa5e4cad1`  |
| 1832   | Layout 1 | `1d4aa5e4cad1`  |
| 1826   | Layout 1 | `1d4aa5e4cad1`  |
| 1822   | Layout 1 | `1d4aa5e4cad1`  |
| 1818   | Layout 1 | `1d4aa5e4cad1`  |
| 1804   | Layout 1 | `1d4aa5e4cad1`  |
| 1794   | Layout 1 | `1d4aa5e4cad1`  |
| 1790   | Layout 1 | `1d4aa5e4cad1`  |
| 1784   | Layout 1 | `1d4aa5e4cad1`  |
| 1774   | Layout 1 | `1d4aa5e4cad1`  |
| 1771   | Layout 1 | `1d4aa5e4cad1`  |
| 1762   | Layout 1 | `1d4aa5e4cad1`  |
| 1759   | Layout 1 | `1d4aa5e4cad1`  |
| 1754   | Layout 1 | `1d4aa5e4cad1`  |
| 1749   | Layout 1 | `1d4aa5e4cad1`  |
| 1743   | Layout 1 | `1d4aa5e4cad1`  |
| 1737   | Layout 1 | `1d4aa5e4cad1`  |
| 1731   | Layout 1 | `1d4aa5e4cad1`  |
| 1725   | Layout 1 | `1d4aa5e4cad1`  |
| 1717   | Layout 1 | `1d4aa5e4cad1`  |
| 1710   | Layout 1 | `1d4aa5e4cad1`  |
| 1704   | Layout 1 | `1d4aa5e4cad1`  |
| 1698   | Layout 1 | `1d4aa5e4cad1`  |
| 1690   | Layout 1 | `1d4aa5e4cad1`  |
| 1685   | Layout 1 | `1d4aa5e4cad1`  |
| 1680   | Layout 1 | `1d4aa5e4cad1`  |
| 1674   | Layout 1 | `1d4aa5e4cad1`  |
| 1668   | Layout 1 | `1d4aa5e4cad1`  |
| 1659   | Layout 1 | `1d4aa5e4cad1`  |
| 1649   | Layout 1 | `1d4aa5e4cad1`  |
| 1642   | Layout 1 | `1d4aa5e4cad1`  |
| 1636   | Layout 1 | `1d4aa5e4cad1`  |
| 1628   | Layout 1 | `1d4aa5e4cad1`  |
| 1622   | Layout 1 | `1d4aa5e4cad1`  |
| 1614   | Layout 1 | `1d4aa5e4cad1`  |
| 1608   | Layout 1 | `1d4aa5e4cad1`  |
| 1602   | Layout 1 | `1d4aa5e4cad1`  |
| 1598   | Layout 1 | `1d4aa5e4cad1`  |
| 1594   | Layout 1 | `1d4aa5e4cad1`  |
| 1590   | Layout 1 | `1d4aa5e4cad1`  |
| 1587   | Layout 1 | `1d4aa5e4cad1`  |
| 1584   | Layout 1 | `1d4aa5e4cad1`  |
| 1579   | Layout 1 | `1d4aa5e4cad1`  |
| 1572   | Layout 1 | `1d4aa5e4cad1`  |
| 1565   | Layout 1 | `1d4aa5e4cad1`  |
| 1559   | Layout 1 | `1d4aa5e4cad1`  |
| 1554   | Layout 1 | `1d4aa5e4cad1`  |
| 1547   | Layout 1 | `1d4aa5e4cad1`  |
| 1537   | Layout 1 | `1d4aa5e4cad1`  |
| 1529   | Layout 1 | `1d4aa5e4cad1`  |
| 1524   | Layout 1 | `1d4aa5e4cad1`  |
| 1519   | Layout 1 | `1d4aa5e4cad1`  |
| 1509   | Layout 1 | `1d4aa5e4cad1`  |
| 1506   | Layout 1 | `1d4aa5e4cad1`  |
| 1504   | Layout 1 | `1d4aa5e4cad1`  |
| 1500   | Layout 1 | `1d4aa5e4cad1`  |
| 1493   | Layout 1 | `1d4aa5e4cad1`  |
| 1489   | Layout 1 | `1d4aa5e4cad1`  |
| 1485   | Layout 1 | `1d4aa5e4cad1`  |
| 1481   | Layout 1 | `1d4aa5e4cad1`  |
| 1474   | Layout 1 | `1d4aa5e4cad1`  |
| 1466   | Layout 1 | `1d4aa5e4cad1`  |
| 1462   | Layout 1 | `1d4aa5e4cad1`  |
| 1459   | Layout 1 | `1d4aa5e4cad1`  |
| 1453   | Layout 1 | `1d4aa5e4cad1`  |
| 1450   | Layout 1 | `1d4aa5e4cad1`  |
| 1445   | Layout 1 | `1d4aa5e4cad1`  |
| 1439   | Layout 1 | `1d4aa5e4cad1`  |
| 1433   | Layout 1 | `1d4aa5e4cad1`  |
| 1430   | Layout 1 | `1d4aa5e4cad1`  |
| 1426   | Layout 1 | `1d4aa5e4cad1`  |
| 1421   | Layout 1 | `1d4aa5e4cad1`  |
| 1417   | Layout 1 | `1d4aa5e4cad1`  |
| 1416   | Layout 1 | `1d4aa5e4cad1`  |
| 1409   | Layout 1 | `1d4aa5e4cad1`  |
| 1405   | Layout 1 | `1d4aa5e4cad1`  |
| 1401   | Layout 1 | `1d4aa5e4cad1`  |
| 1396   | Layout 1 | `1d4aa5e4cad1`  |
| 1391   | Layout 1 | `1d4aa5e4cad1`  |
| 1390   | Layout 1 | `1d4aa5e4cad1`  |
| 1386   | Layout 1 | `1d4aa5e4cad1`  |
| 1381   | Layout 1 | `1d4aa5e4cad1`  |
| 1379   | Layout 1 | `1d4aa5e4cad1`  |
| 1372   | Layout 1 | `1d4aa5e4cad1`  |
| 1366   | Layout 1 | `1d4aa5e4cad1`  |
| 1364   | Layout 1 | `1d4aa5e4cad1`  |
| 1363   | Layout 1 | `1d4aa5e4cad1`  |
| 1360   | Layout 1 | `1d4aa5e4cad1`  |
| 1358   | Layout 1 | `1d4aa5e4cad1`  |
| 1355   | Layout 1 | `1d4aa5e4cad1`  |
| 1351   | Layout 1 | `1d4aa5e4cad1`  |
| 1348   | Layout 1 | `1d4aa5e4cad1`  |
| 1346   | Layout 1 | `1d4aa5e4cad1`  |
| 1341   | Layout 1 | `1d4aa5e4cad1`  |
| 1340   | Layout 1 | `1d4aa5e4cad1`  |
| 1338   | Layout 1 | `1d4aa5e4cad1`  |
| 1335   | Layout 1 | `1d4aa5e4cad1`  |
| 1333   | Layout 1 | `1d4aa5e4cad1`  |
| 1329   | Layout 1 | `1d4aa5e4cad1`  |
| 1327   | Layout 1 | `1d4aa5e4cad1`  |
| 1324   | Layout 1 | `1d4aa5e4cad1`  |
| 1321   | Layout 1 | `1d4aa5e4cad1`  |
| 1319   | Layout 1 | `1d4aa5e4cad1`  |
| 1318   | Layout 1 | `1d4aa5e4cad1`  |
| 1316   | Layout 1 | `1d4aa5e4cad1`  |
| 1313   | Layout 1 | `1d4aa5e4cad1`  |
| 1311   | Layout 1 | `1d4aa5e4cad1`  |
| 1309   | Layout 1 | `1d4aa5e4cad1`  |
| 1304   | Layout 1 | `1d4aa5e4cad1`  |
| 1292   | Layout 1 | `1d4aa5e4cad1`  |
| 1286   | Layout 1 | `1d4aa5e4cad1`  |
| 1280   | Layout 1 | `1d4aa5e4cad1`  |
| 1276   | Layout 1 | `1d4aa5e4cad1`  |
| 1267   | Layout 1 | `1d4aa5e4cad1`  |
| 1261   | Layout 1 | `1d4aa5e4cad1`  |
| 1256   | Layout 1 | `1d4aa5e4cad1`  |
| 1250   | Layout 1 | `1d4aa5e4cad1`  |
| 1246   | Layout 1 | `1d4aa5e4cad1`  |
| 1239   | Layout 1 | `1d4aa5e4cad1`  |
| 1230   | Layout 1 | `1d4aa5e4cad1`  |
| 1226   | Layout 1 | `1d4aa5e4cad1`  |
| 1220   | Layout 1 | `1d4aa5e4cad1`  |
| 1217   | Layout 1 | `1d4aa5e4cad1`  |
| 1211   | Layout 1 | `1d4aa5e4cad1`  |
| 1210   | Layout 1 | `1d4aa5e4cad1`  |
| 1208   | Layout 1 | `1d4aa5e4cad1`  |
| 1203   | Layout 1 | `1d4aa5e4cad1`  |
| 1197   | Layout 1 | `1d4aa5e4cad1`  |
| 1194   | Layout 1 | `1d4aa5e4cad1`  |
| 1192   | Layout 1 | `1d4aa5e4cad1`  |
| 1187   | Layout 1 | `1d4aa5e4cad1`  |
| 1183   | No file  | `1d4aa5e4cad1`  |
| 1177   | No file  | `1d4aa5e4cad1`  |
| 1173   | No file  | `1d4aa5e4cad1`  |
| 1167   | No file  | `1d4aa5e4cad1`  |
| 1164   | No file  | `1d4aa5e4cad1`  |
| 1156   | No file  | `1d4aa5e4cad1`  |
| 1149   | No file  | `1d4aa5e4cad1`  |
| 1144   | No file  | `1d4aa5e4cad1`  |
| 1137   | No file  | `1d4aa5e4cad1`  |
| 1132   | No file  | `1d4aa5e4cad1`  |
| 1127   | No file  | `1d4aa5e4cad1`  |
| 1122   | No file  | `1d4aa5e4cad1`  |
| 1118   | No file  | `1d4aa5e4cad1`  |
| 1114   | No file  | `1d4aa5e4cad1`  |
| 1109   | No file  | `1d4aa5e4cad1`  |
| 1102   | No file  | `1d4aa5e4cad1`  |
| 1096   | No file  | `1d4aa5e4cad1`  |
| 1088   | No file  | `1d4aa5e4cad1`  |
| 1081   | No file  | `1d4aa5e4cad1`  |
| 1076   | No file  | `1d4aa5e4cad1`  |
| 1069   | No file  | `1d4aa5e4cad1`  |
| 1064   | No file  | `1d4aa5e4cad1`  |
| 1058   | No file  | `1d4aa5e4cad1`  |
| 1051   | No file  | `1d4aa5e4cad1`  |
| 1044   | No file  | `1d4aa5e4cad1`  |
| 1036   | No file  | `1d4aa5e4cad1`  |
| 1026   | No file  | `1d4aa5e4cad1`  |
| 1016   | No file  | `1d4aa5e4cad1`  |
| 1009   | No file  | `1d4aa5e4cad1`  |
| 1005   | No file  | `1d4aa5e4cad1`  |
| 1000   | No file  | `1d4aa5e4cad1`  |
| 998    | No file  | `1d4aa5e4cad1`  |
| 990    | No file  | `1d4aa5e4cad1`  |
| 979    | No file  | `1d4aa5e4cad1`  |
| 972    | No file  | `1d4aa5e4cad1`  |
| 963    | No file  | `1d4aa5e4cad1`  |
| 955    | No file  | `1d4aa5e4cad1`  |
| 946    | No file  | `1d4aa5e4cad1`  |
| 938    | No file  | `1d4aa5e4cad1`  |
| 927    | No file  | `1d4aa5e4cad1`  |
| 911    | No file  | `1d4aa5e4cad1`  |
| 904    | No file  | `1d4aa5e4cad1`  |
| 899    | No file  | `1d4aa5e4cad1`  |
| 894    | No file  | `1d4aa5e4cad1`  |
| 885    | No file  | `1d4aa5e4cad1`  |
| 879    | No file  | `1d4aa5e4cad1`  |
| 872    | No file  | `1d4aa5e4cad1`  |
| 864    | No file  | `1d4aa5e4cad1`  |
| 855    | No file  | `1d4aa5e4cad1`  |
| 853    | No file  | `1d4aa5e4cad1`  |
| 845    | No file  | `1d4aa5e4cad1`  |
| 837    | No file  | `1d4aa5e4cad1`  |
| 829    | No file  | `1d4aa5e4cad1`  |
| 822    | No file  | `1d4aa5e4cad1`  |
| 814    | No file  | `1d4aa5e4cad1`  |
| 805    | No file  | `1d4aa5e4cad1`  |
| 794    | No file  | `1d4aa5e4cad1`  |
| 787    | No file  | `1d4aa5e4cad1`  |
| 780    | No file  | `1d4aa5e4cad1`  |
| 771    | No file  | `1d4aa5e4cad1`  |
| 760    | No file  | `1d4aa5e4cad1`  |
| 748    | No file  | `1d4aa5e4cad1`  |
| 741    | No file  | `1d4aa5e4cad1`  |
| 736    | No file  | `1d4aa5e4cad1`  |
| 731    | No file  | `1d4aa5e4cad1`  |
| 723    | No file  | `1d4aa5e4cad1`  |
| 711    | No file  | `1d4aa5e4cad1`  |
| 707    | No file  | `1d4aa5e4cad1`  |
| 697    | No file  | `1d4aa5e4cad1`  |
| 689    | No file  | `1d4aa5e4cad1`  |
| 683    | No file  | `1d4aa5e4cad1`  |
| 678    | No file  | `1d4aa5e4cad1`  |
| 670    | No file  | `1d4aa5e4cad1`  |
| 661    | No file  | `1d4aa5e4cad1`  |
| 656    | No file  | `1d4aa5e4cad1`  |
| 652    | No file  | `1d4aa5e4cad1`  |
| 643    | No file  | `1d4aa5e4cad1`  |
| 637    | No file  | `1d4aa5e4cad1`  |
| 630    | No file  | `1d4aa5e4cad1`  |
| 627    | No file  | `1d4aa5e4cad1`  |
| 621    | No file  | `1d4aa5e4cad1`  |
| 617    | No file  | `1d4aa5e4cad1`  |
| 615    | No file  | `1d4aa5e4cad1`  |
| 606    | No file  | `1d4aa5e4cad1`  |
| 599    | No file  | `1d4aa5e4cad1`  |
| 592    | No file  | `1d4aa5e4cad1`  |
| 586    | No file  | `1d4aa5e4cad1`  |
| 577    | No file  | `1d4aa5e4cad1`  |
| 569    | No file  | `1d4aa5e4cad1`  |
| 561    | No file  | `1d4aa5e4cad1`  |
| 554    | No file  | `1d4aa5e4cad1`  |
| 542    | No file  | `1d4aa5e4cad1`  |
| 532    | No file  | `1d4aa5e4cad1`  |
| 531    | No file  | `1d4aa5e4cad1`  |
| 526    | No file  | `1d4aa5e4cad1`  |
| 521    | No file  | `1d4aa5e4cad1`  |
| 517    | No file  | `1d4aa5e4cad1`  |
| 510    | No file  | `1d4aa5e4cad1`  |
| 508    | No file  | `1d4aa5e4cad1`  |
| 504    | No file  | `1d4aa5e4cad1`  |
| 497    | No file  | `1d4aa5e4cad1`  |
| 491    | No file  | `1d4aa5e4cad1`  |
| 485    | No file  | `1d4aa5e4cad1`  |
| 478    | No file  | `1d4aa5e4cad1`  |
| 472    | No file  | `1d4aa5e4cad1`  |
| 466    | No file  | `1d4aa5e4cad1`  |
| 457    | No file  | `1d4aa5e4cad1`  |
| 452    | No file  | `1d4aa5e4cad1`  |
| 449    | No file  | `1d4aa5e4cad1`  |
| 435    | No file  | `1d4aa5e4cad1`  |

<!-- versions:end -->

## Companion Files

| File                                                         | Required | Role                                                                 |
| ------------------------------------------------------------ | -------- | -------------------------------------------------------------------- |
| [`uiguildskilltreelayout.bss`](uiguildskilltreelayout_bss.md) | Optional | The guild skill tree grid: the column and row of each `skill_no` it places |
| `languagedata_en.loc`                                        | Optional | Skill names, LOC type 10 at `str_id1=skill_no`                       |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; not in skill number order            |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (4 bytes)

| Offset  | Type | Field       | Notes                                                                                     |
| ------- | ---- | ----------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u16  | skill_level | Skill level of the skill key; `1` on every row (client 3474)                               |
| `+0x02` | u16  | skill_no    | Skill number; keys the LOC type 10 name; `skill_no << 16 \| skill_level` is the `skill_key` of a [skill](../dbss/skill_dbss.md) record |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Field Names

No sheet of the version 1784 server datasheets has this shape; the guild
skills are rows of its skill sheets (`DataSheet_SkillDataTable_Guild.xlsm`).
The two u16 are the halves of a little-endian `skill_key` (`skill_no << 16 |
level`, as in [fevertimeskill](fevertimeskill_bss.md)), and every `skill_no`
names a skill in LOC type 10 or, for 34 variants such as `기습적인 행동A`, only in
the Korean skill name of `skilltype.dbss` (client 3474).

## Guild Skill Tree

The guild window draws its skill page from
[`uiguildskilltreelayout.bss`](uiguildskilltreelayout_bss.md), a grid whose
skill cells hold a `skill_no`. Every skill cell of that grid is a row here,
and no skill sits on two cells: on client 3483, 58 of the 766 rows have a
cell. The other rows are skills the window does not place, such as the
Giant Mudster summons 54414 to 54417. A cell's column and row are its
position in the window, with even columns and rows the skill slots (see
[Client Use](uiguildskilltreelayout_bss.md#client-use)).

## Notes

- Clients 1784 and 2107 have 724 rows, 2519 736, 3002 738, 3251 750 and
  3474 766. Seven skill numbers of client 1784 are gone by client 3474.
- No skill number has two rows (client 3483), so `skill_no` alone keys a
  row.
- The handler (`_bss/guildskill/`) reads the rows with the PABR value table
  reader of `_bss/pabr_values/` and the grid with the reader of
  `_bss/uiskilltreelayout/`, joins them on `skill_no` and shows each row's
  tree column and row, empty for a row the grid does not place or when the
  grid file is missing.
