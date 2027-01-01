# `publicskill.bss` Format

## Purpose

The skill key of every item and event skill: one u32 `skill_key` per skill
number at level `1`, for every `skill.dbss` skill whose `kind` is `0`
(`eItemSkillType`) and whose `skill_owner_type` is `0`. A list for the
production skills (`kind` `3`) comes first and is empty. The active and
passive skills are in [`privateskill.bss`](privateskill_bss.md), which has
its own layout.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes  | Records        | Row bytes |
| ------ | -------------- | ----------------- | ------ | -------------- | --------- |
| 1      | 1194 and later | `publicskill.bss` | 58,048 | 1 String Table | 4         |

| Layout | File              | Known             | Unknown    |
| ------ | ----------------- | ----------------- | ---------- |
| 1      | `publicskill.bss` | 58,048 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `ebf3b4e9739a`  |
| 3561   | Layout 1 | `ebf3b4e9739a`  |
| 3537   | Layout 1 | `ebf3b4e9739a`  |
| 3483   | Layout 1 | `ebf3b4e9739a`  |
| 3482   | Layout 1 | `ebf3b4e9739a`  |
| 3474   | Layout 1 | `ebf3b4e9739a`  |
| 3473   | Layout 1 | `ebf3b4e9739a`  |
| 3464   | Layout 1 | `ebf3b4e9739a`  |
| 3458   | Layout 1 | `ebf3b4e9739a`  |
| 3454   | Layout 1 | `ebf3b4e9739a`  |
| 3444   | Layout 1 | `ebf3b4e9739a`  |
| 3435   | Layout 1 | `ebf3b4e9739a`  |
| 3426   | Layout 1 | `ebf3b4e9739a`  |
| 3418   | Layout 1 | `ebf3b4e9739a`  |
| 3412   | Layout 1 | `ebf3b4e9739a`  |
| 3402   | Layout 1 | `ebf3b4e9739a`  |
| 3396   | Layout 1 | `ebf3b4e9739a`  |
| 3387   | Layout 1 | `ebf3b4e9739a`  |
| 3381   | Layout 1 | `ebf3b4e9739a`  |
| 3373   | Layout 1 | `ebf3b4e9739a`  |
| 3364   | Layout 1 | `ebf3b4e9739a`  |
| 3356   | Layout 1 | `ebf3b4e9739a`  |
| 3349   | Layout 1 | `ebf3b4e9739a`  |
| 3342   | Layout 1 | `ebf3b4e9739a`  |
| 3335   | Layout 1 | `ebf3b4e9739a`  |
| 3326   | Layout 1 | `ebf3b4e9739a`  |
| 3321   | Layout 1 | `ebf3b4e9739a`  |
| 3314   | Layout 1 | `ebf3b4e9739a`  |
| 3303   | Layout 1 | `ebf3b4e9739a`  |
| 3302   | Layout 1 | `ebf3b4e9739a`  |
| 3293   | Layout 1 | `ebf3b4e9739a`  |
| 3283   | Layout 1 | `ebf3b4e9739a`  |
| 3275   | Layout 1 | `ebf3b4e9739a`  |
| 3267   | Layout 1 | `ebf3b4e9739a`  |
| 3258   | Layout 1 | `ebf3b4e9739a`  |
| 3251   | Layout 1 | `ebf3b4e9739a`  |
| 3242   | Layout 1 | `ebf3b4e9739a`  |
| 3235   | Layout 1 | `ebf3b4e9739a`  |
| 3229   | Layout 1 | `ebf3b4e9739a`  |
| 3212   | Layout 1 | `ebf3b4e9739a`  |
| 3203   | Layout 1 | `ebf3b4e9739a`  |
| 3193   | Layout 1 | `ebf3b4e9739a`  |
| 3186   | Layout 1 | `ebf3b4e9739a`  |
| 3177   | Layout 1 | `ebf3b4e9739a`  |
| 3169   | Layout 1 | `ebf3b4e9739a`  |
| 3158   | Layout 1 | `ebf3b4e9739a`  |
| 3151   | Layout 1 | `ebf3b4e9739a`  |
| 3144   | Layout 1 | `ebf3b4e9739a`  |
| 3133   | Layout 1 | `ebf3b4e9739a`  |
| 3125   | Layout 1 | `ebf3b4e9739a`  |
| 3118   | Layout 1 | `ebf3b4e9739a`  |
| 3111   | Layout 1 | `ebf3b4e9739a`  |
| 3103   | Layout 1 | `ebf3b4e9739a`  |
| 3095   | Layout 1 | `ebf3b4e9739a`  |
| 3086   | Layout 1 | `ebf3b4e9739a`  |
| 3072   | Layout 1 | `ebf3b4e9739a`  |
| 3062   | Layout 1 | `ebf3b4e9739a`  |
| 3052   | Layout 1 | `ebf3b4e9739a`  |
| 3045   | Layout 1 | `ebf3b4e9739a`  |
| 3037   | Layout 1 | `ebf3b4e9739a`  |
| 3030   | Layout 1 | `ebf3b4e9739a`  |
| 3021   | Layout 1 | `ebf3b4e9739a`  |
| 3012   | Layout 1 | `ebf3b4e9739a`  |
| 3002   | Layout 1 | `ebf3b4e9739a`  |
| 2995   | Layout 1 | `ebf3b4e9739a`  |
| 2987   | Layout 1 | `ebf3b4e9739a`  |
| 2978   | Layout 1 | `ebf3b4e9739a`  |
| 2970   | Layout 1 | `ebf3b4e9739a`  |
| 2959   | Layout 1 | `ebf3b4e9739a`  |
| 2951   | Layout 1 | `ebf3b4e9739a`  |
| 2942   | Layout 1 | `ebf3b4e9739a`  |
| 2935   | Layout 1 | `ebf3b4e9739a`  |
| 2932   | Layout 1 | `ebf3b4e9739a`  |
| 2923   | Layout 1 | `ebf3b4e9739a`  |
| 2919   | Layout 1 | `ebf3b4e9739a`  |
| 2907   | Layout 1 | `ebf3b4e9739a`  |
| 2900   | Layout 1 | `ebf3b4e9739a`  |
| 2891   | Layout 1 | `ebf3b4e9739a`  |
| 2882   | Layout 1 | `ebf3b4e9739a`  |
| 2872   | Layout 1 | `ebf3b4e9739a`  |
| 2863   | Layout 1 | `ebf3b4e9739a`  |
| 2855   | Layout 1 | `ebf3b4e9739a`  |
| 2849   | Layout 1 | `ebf3b4e9739a`  |
| 2844   | Layout 1 | `ebf3b4e9739a`  |
| 2834   | Layout 1 | `ebf3b4e9739a`  |
| 2825   | Layout 1 | `ebf3b4e9739a`  |
| 2819   | Layout 1 | `ebf3b4e9739a`  |
| 2811   | Layout 1 | `ebf3b4e9739a`  |
| 2803   | Layout 1 | `ebf3b4e9739a`  |
| 2794   | Layout 1 | `ebf3b4e9739a`  |
| 2783   | Layout 1 | `ebf3b4e9739a`  |
| 2774   | Layout 1 | `ebf3b4e9739a`  |
| 2765   | Layout 1 | `ebf3b4e9739a`  |
| 2756   | Layout 1 | `ebf3b4e9739a`  |
| 2750   | Layout 1 | `ebf3b4e9739a`  |
| 2743   | Layout 1 | `ebf3b4e9739a`  |
| 2736   | Layout 1 | `ebf3b4e9739a`  |
| 2726   | Layout 1 | `ebf3b4e9739a`  |
| 2717   | Layout 1 | `ebf3b4e9739a`  |
| 2709   | Layout 1 | `ebf3b4e9739a`  |
| 2703   | Layout 1 | `ebf3b4e9739a`  |
| 2695   | Layout 1 | `ebf3b4e9739a`  |
| 2684   | Layout 1 | `ebf3b4e9739a`  |
| 2672   | Layout 1 | `ebf3b4e9739a`  |
| 2665   | Layout 1 | `ebf3b4e9739a`  |
| 2657   | Layout 1 | `ebf3b4e9739a`  |
| 2649   | Layout 1 | `ebf3b4e9739a`  |
| 2644   | Layout 1 | `ebf3b4e9739a`  |
| 2637   | Layout 1 | `ebf3b4e9739a`  |
| 2629   | Layout 1 | `ebf3b4e9739a`  |
| 2619   | Layout 1 | `ebf3b4e9739a`  |
| 2612   | Layout 1 | `ebf3b4e9739a`  |
| 2606   | Layout 1 | `ebf3b4e9739a`  |
| 2602   | Layout 1 | `ebf3b4e9739a`  |
| 2601   | Layout 1 | `ebf3b4e9739a`  |
| 2592   | Layout 1 | `ebf3b4e9739a`  |
| 2583   | Layout 1 | `ebf3b4e9739a`  |
| 2575   | Layout 1 | `ebf3b4e9739a`  |
| 2567   | Layout 1 | `ebf3b4e9739a`  |
| 2560   | Layout 1 | `ebf3b4e9739a`  |
| 2553   | Layout 1 | `ebf3b4e9739a`  |
| 2545   | Layout 1 | `ebf3b4e9739a`  |
| 2538   | Layout 1 | `ebf3b4e9739a`  |
| 2529   | Layout 1 | `ebf3b4e9739a`  |
| 2519   | Layout 1 | `ebf3b4e9739a`  |
| 2513   | Layout 1 | `ebf3b4e9739a`  |
| 2510   | Layout 1 | `ebf3b4e9739a`  |
| 2507   | Layout 1 | `ebf3b4e9739a`  |
| 2503   | Layout 1 | `ebf3b4e9739a`  |
| 2498   | Layout 1 | `ebf3b4e9739a`  |
| 2492   | Layout 1 | `ebf3b4e9739a`  |
| 2487   | Layout 1 | `ebf3b4e9739a`  |
| 2480   | Layout 1 | `ebf3b4e9739a`  |
| 2474   | Layout 1 | `ebf3b4e9739a`  |
| 2468   | Layout 1 | `ebf3b4e9739a`  |
| 2460   | Layout 1 | `ebf3b4e9739a`  |
| 2453   | Layout 1 | `ebf3b4e9739a`  |
| 2444   | Layout 1 | `ebf3b4e9739a`  |
| 2438   | Layout 1 | `ebf3b4e9739a`  |
| 2434   | Layout 1 | `ebf3b4e9739a`  |
| 2429   | Layout 1 | `ebf3b4e9739a`  |
| 2421   | Layout 1 | `ebf3b4e9739a`  |
| 2414   | Layout 1 | `ebf3b4e9739a`  |
| 2407   | Layout 1 | `ebf3b4e9739a`  |
| 2401   | Layout 1 | `ebf3b4e9739a`  |
| 2397   | Layout 1 | `ebf3b4e9739a`  |
| 2393   | Layout 1 | `ebf3b4e9739a`  |
| 2384   | Layout 1 | `ebf3b4e9739a`  |
| 2378   | Layout 1 | `ebf3b4e9739a`  |
| 2372   | Layout 1 | `ebf3b4e9739a`  |
| 2358   | Layout 1 | `ebf3b4e9739a`  |
| 2352   | Layout 1 | `ebf3b4e9739a`  |
| 2347   | Layout 1 | `ebf3b4e9739a`  |
| 2343   | Layout 1 | `ebf3b4e9739a`  |
| 2335   | Layout 1 | `ebf3b4e9739a`  |
| 2327   | Layout 1 | `ebf3b4e9739a`  |
| 2324   | Layout 1 | `ebf3b4e9739a`  |
| 2319   | Layout 1 | `ebf3b4e9739a`  |
| 2313   | Layout 1 | `ebf3b4e9739a`  |
| 2308   | Layout 1 | `ebf3b4e9739a`  |
| 2302   | Layout 1 | `ebf3b4e9739a`  |
| 2295   | Layout 1 | `ebf3b4e9739a`  |
| 2290   | Layout 1 | `ebf3b4e9739a`  |
| 2284   | Layout 1 | `ebf3b4e9739a`  |
| 2276   | Layout 1 | `ebf3b4e9739a`  |
| 2269   | Layout 1 | `ebf3b4e9739a`  |
| 2259   | Layout 1 | `ebf3b4e9739a`  |
| 2250   | Layout 1 | `ebf3b4e9739a`  |
| 2243   | Layout 1 | `ebf3b4e9739a`  |
| 2235   | Layout 1 | `ebf3b4e9739a`  |
| 2229   | Layout 1 | `ebf3b4e9739a`  |
| 2224   | Layout 1 | `ebf3b4e9739a`  |
| 2218   | Layout 1 | `ebf3b4e9739a`  |
| 2215   | Layout 1 | `ebf3b4e9739a`  |
| 2207   | Layout 1 | `ebf3b4e9739a`  |
| 2203   | Layout 1 | `ebf3b4e9739a`  |
| 2196   | Layout 1 | `ebf3b4e9739a`  |
| 2192   | Layout 1 | `ebf3b4e9739a`  |
| 2189   | Layout 1 | `ebf3b4e9739a`  |
| 2183   | Layout 1 | `ebf3b4e9739a`  |
| 2179   | Layout 1 | `ebf3b4e9739a`  |
| 2171   | Layout 1 | `ebf3b4e9739a`  |
| 2163   | Layout 1 | `ebf3b4e9739a`  |
| 2156   | Layout 1 | `ebf3b4e9739a`  |
| 2151   | Layout 1 | `ebf3b4e9739a`  |
| 2147   | Layout 1 | `ebf3b4e9739a`  |
| 2142   | Layout 1 | `ebf3b4e9739a`  |
| 2138   | Layout 1 | `ebf3b4e9739a`  |
| 2134   | Layout 1 | `ebf3b4e9739a`  |
| 2130   | Layout 1 | `ebf3b4e9739a`  |
| 2122   | Layout 1 | `ebf3b4e9739a`  |
| 2107   | Layout 1 | `ebf3b4e9739a`  |
| 2098   | Layout 1 | `ebf3b4e9739a`  |
| 2089   | Layout 1 | `ebf3b4e9739a`  |
| 2081   | Layout 1 | `ebf3b4e9739a`  |
| 2073   | Layout 1 | `ebf3b4e9739a`  |
| 2067   | Layout 1 | `ebf3b4e9739a`  |
| 2063   | Layout 1 | `ebf3b4e9739a`  |
| 2059   | Layout 1 | `ebf3b4e9739a`  |
| 2052   | Layout 1 | `ebf3b4e9739a`  |
| 2044   | Layout 1 | `ebf3b4e9739a`  |
| 2039   | Layout 1 | `ebf3b4e9739a`  |
| 2032   | Layout 1 | `ebf3b4e9739a`  |
| 2025   | Layout 1 | `ebf3b4e9739a`  |
| 2011   | Layout 1 | `ebf3b4e9739a`  |
| 2005   | Layout 1 | `ebf3b4e9739a`  |
| 2000   | Layout 1 | `ebf3b4e9739a`  |
| 1996   | Layout 1 | `ebf3b4e9739a`  |
| 1991   | Layout 1 | `ebf3b4e9739a`  |
| 1985   | Layout 1 | `ebf3b4e9739a`  |
| 1980   | Layout 1 | `ebf3b4e9739a`  |
| 1969   | Layout 1 | `ebf3b4e9739a`  |
| 1964   | Layout 1 | `ebf3b4e9739a`  |
| 1958   | Layout 1 | `ebf3b4e9739a`  |
| 1950   | Layout 1 | `ebf3b4e9739a`  |
| 1945   | Layout 1 | `ebf3b4e9739a`  |
| 1937   | Layout 1 | `ebf3b4e9739a`  |
| 1933   | Layout 1 | `ebf3b4e9739a`  |
| 1927   | Layout 1 | `ebf3b4e9739a`  |
| 1921   | Layout 1 | `ebf3b4e9739a`  |
| 1914   | Layout 1 | `ebf3b4e9739a`  |
| 1908   | Layout 1 | `ebf3b4e9739a`  |
| 1897   | Layout 1 | `ebf3b4e9739a`  |
| 1892   | Layout 1 | `ebf3b4e9739a`  |
| 1886   | Layout 1 | `ebf3b4e9739a`  |
| 1881   | Layout 1 | `ebf3b4e9739a`  |
| 1871   | Layout 1 | `ebf3b4e9739a`  |
| 1866   | Layout 1 | `ebf3b4e9739a`  |
| 1862   | Layout 1 | `ebf3b4e9739a`  |
| 1854   | Layout 1 | `ebf3b4e9739a`  |
| 1846   | Layout 1 | `ebf3b4e9739a`  |
| 1838   | Layout 1 | `ebf3b4e9739a`  |
| 1832   | Layout 1 | `ebf3b4e9739a`  |
| 1826   | Layout 1 | `ebf3b4e9739a`  |
| 1822   | Layout 1 | `ebf3b4e9739a`  |
| 1818   | Layout 1 | `ebf3b4e9739a`  |
| 1804   | Layout 1 | `ebf3b4e9739a`  |
| 1794   | Layout 1 | `ebf3b4e9739a`  |
| 1790   | Layout 1 | `ebf3b4e9739a`  |
| 1784   | Layout 1 | `ebf3b4e9739a`  |
| 1774   | Layout 1 | `ebf3b4e9739a`  |
| 1771   | Layout 1 | `ebf3b4e9739a`  |
| 1762   | Layout 1 | `ebf3b4e9739a`  |
| 1759   | Layout 1 | `ebf3b4e9739a`  |
| 1754   | Layout 1 | `ebf3b4e9739a`  |
| 1749   | Layout 1 | `ebf3b4e9739a`  |
| 1743   | Layout 1 | `ebf3b4e9739a`  |
| 1737   | Layout 1 | `ebf3b4e9739a`  |
| 1731   | Layout 1 | `ebf3b4e9739a`  |
| 1725   | Layout 1 | `ebf3b4e9739a`  |
| 1717   | Layout 1 | `ebf3b4e9739a`  |
| 1710   | Layout 1 | `ebf3b4e9739a`  |
| 1704   | Layout 1 | `ebf3b4e9739a`  |
| 1698   | Layout 1 | `ebf3b4e9739a`  |
| 1690   | Layout 1 | `ebf3b4e9739a`  |
| 1685   | Layout 1 | `ebf3b4e9739a`  |
| 1680   | Layout 1 | `ebf3b4e9739a`  |
| 1674   | Layout 1 | `ebf3b4e9739a`  |
| 1668   | Layout 1 | `ebf3b4e9739a`  |
| 1659   | Layout 1 | `ebf3b4e9739a`  |
| 1649   | Layout 1 | `ebf3b4e9739a`  |
| 1642   | Layout 1 | `ebf3b4e9739a`  |
| 1636   | Layout 1 | `ebf3b4e9739a`  |
| 1628   | Layout 1 | `ebf3b4e9739a`  |
| 1622   | Layout 1 | `ebf3b4e9739a`  |
| 1614   | Layout 1 | `ebf3b4e9739a`  |
| 1608   | Layout 1 | `ebf3b4e9739a`  |
| 1602   | Layout 1 | `ebf3b4e9739a`  |
| 1598   | Layout 1 | `ebf3b4e9739a`  |
| 1594   | Layout 1 | `ebf3b4e9739a`  |
| 1590   | Layout 1 | `ebf3b4e9739a`  |
| 1587   | Layout 1 | `ebf3b4e9739a`  |
| 1584   | Layout 1 | `ebf3b4e9739a`  |
| 1579   | Layout 1 | `ebf3b4e9739a`  |
| 1572   | Layout 1 | `ebf3b4e9739a`  |
| 1565   | Layout 1 | `ebf3b4e9739a`  |
| 1559   | Layout 1 | `ebf3b4e9739a`  |
| 1554   | Layout 1 | `ebf3b4e9739a`  |
| 1547   | Layout 1 | `ebf3b4e9739a`  |
| 1537   | Layout 1 | `ebf3b4e9739a`  |
| 1529   | Layout 1 | `ebf3b4e9739a`  |
| 1524   | Layout 1 | `ebf3b4e9739a`  |
| 1519   | Layout 1 | `ebf3b4e9739a`  |
| 1509   | Layout 1 | `ebf3b4e9739a`  |
| 1506   | Layout 1 | `ebf3b4e9739a`  |
| 1504   | Layout 1 | `ebf3b4e9739a`  |
| 1500   | Layout 1 | `ebf3b4e9739a`  |
| 1493   | Layout 1 | `ebf3b4e9739a`  |
| 1489   | Layout 1 | `ebf3b4e9739a`  |
| 1485   | Layout 1 | `ebf3b4e9739a`  |
| 1481   | Layout 1 | `ebf3b4e9739a`  |
| 1474   | Layout 1 | `ebf3b4e9739a`  |
| 1466   | Layout 1 | `ebf3b4e9739a`  |
| 1462   | Layout 1 | `ebf3b4e9739a`  |
| 1459   | Layout 1 | `ebf3b4e9739a`  |
| 1453   | Layout 1 | `ebf3b4e9739a`  |
| 1450   | Layout 1 | `ebf3b4e9739a`  |
| 1445   | Layout 1 | `ebf3b4e9739a`  |
| 1439   | Layout 1 | `ebf3b4e9739a`  |
| 1433   | Layout 1 | `ebf3b4e9739a`  |
| 1430   | Layout 1 | `ebf3b4e9739a`  |
| 1426   | Layout 1 | `ebf3b4e9739a`  |
| 1421   | Layout 1 | `ebf3b4e9739a`  |
| 1417   | Layout 1 | `ebf3b4e9739a`  |
| 1416   | Layout 1 | `ebf3b4e9739a`  |
| 1409   | Layout 1 | `ebf3b4e9739a`  |
| 1405   | Layout 1 | `ebf3b4e9739a`  |
| 1401   | Layout 1 | `ebf3b4e9739a`  |
| 1396   | Layout 1 | `ebf3b4e9739a`  |
| 1391   | Layout 1 | `ebf3b4e9739a`  |
| 1390   | Layout 1 | `ebf3b4e9739a`  |
| 1386   | Layout 1 | `ebf3b4e9739a`  |
| 1381   | Layout 1 | `ebf3b4e9739a`  |
| 1379   | Layout 1 | `ebf3b4e9739a`  |
| 1372   | Layout 1 | `ebf3b4e9739a`  |
| 1366   | Layout 1 | `ebf3b4e9739a`  |
| 1364   | Layout 1 | `ebf3b4e9739a`  |
| 1363   | Layout 1 | `ebf3b4e9739a`  |
| 1360   | Layout 1 | `ebf3b4e9739a`  |
| 1358   | Layout 1 | `ebf3b4e9739a`  |
| 1355   | Layout 1 | `ebf3b4e9739a`  |
| 1351   | Layout 1 | `ebf3b4e9739a`  |
| 1348   | Layout 1 | `ebf3b4e9739a`  |
| 1346   | Layout 1 | `ebf3b4e9739a`  |
| 1341   | Layout 1 | `ebf3b4e9739a`  |
| 1340   | Layout 1 | `ebf3b4e9739a`  |
| 1338   | Layout 1 | `ebf3b4e9739a`  |
| 1335   | Layout 1 | `ebf3b4e9739a`  |
| 1333   | Layout 1 | `ebf3b4e9739a`  |
| 1329   | Layout 1 | `ebf3b4e9739a`  |
| 1327   | Layout 1 | `ebf3b4e9739a`  |
| 1324   | Layout 1 | `ebf3b4e9739a`  |
| 1321   | Layout 1 | `ebf3b4e9739a`  |
| 1319   | Layout 1 | `ebf3b4e9739a`  |
| 1318   | Layout 1 | `ebf3b4e9739a`  |
| 1316   | Layout 1 | `ebf3b4e9739a`  |
| 1313   | Layout 1 | `ebf3b4e9739a`  |
| 1311   | Layout 1 | `ebf3b4e9739a`  |
| 1309   | Layout 1 | `ebf3b4e9739a`  |
| 1304   | Layout 1 | `ebf3b4e9739a`  |
| 1292   | Layout 1 | `ebf3b4e9739a`  |
| 1286   | Layout 1 | `ebf3b4e9739a`  |
| 1280   | Layout 1 | `ebf3b4e9739a`  |
| 1276   | Layout 1 | `ebf3b4e9739a`  |
| 1267   | Layout 1 | `ebf3b4e9739a`  |
| 1261   | Layout 1 | `ebf3b4e9739a`  |
| 1256   | Layout 1 | `ebf3b4e9739a`  |
| 1250   | Layout 1 | `ebf3b4e9739a`  |
| 1246   | Layout 1 | `ebf3b4e9739a`  |
| 1239   | Layout 1 | `ebf3b4e9739a`  |
| 1230   | Layout 1 | `ebf3b4e9739a`  |
| 1226   | Layout 1 | `ebf3b4e9739a`  |
| 1220   | Layout 1 | `ebf3b4e9739a`  |
| 1217   | Layout 1 | `ebf3b4e9739a`  |
| 1211   | Layout 1 | `ebf3b4e9739a`  |
| 1210   | Layout 1 | `ebf3b4e9739a`  |
| 1208   | Layout 1 | `ebf3b4e9739a`  |
| 1203   | Layout 1 | `ebf3b4e9739a`  |
| 1197   | Layout 1 | `ebf3b4e9739a`  |
| 1194   | Layout 1 | `ebf3b4e9739a`  |
| 1192   | No file  | `ebf3b4e9739a`  |
| 1187   | No file  | `ebf3b4e9739a`  |
| 1183   | No file  | `ebf3b4e9739a`  |
| 1177   | No file  | `ebf3b4e9739a`  |
| 1173   | No file  | `ebf3b4e9739a`  |
| 1167   | No file  | `ebf3b4e9739a`  |
| 1164   | No file  | `ebf3b4e9739a`  |
| 1156   | No file  | `ebf3b4e9739a`  |
| 1149   | No file  | `ebf3b4e9739a`  |
| 1144   | No file  | `ebf3b4e9739a`  |
| 1137   | No file  | `ebf3b4e9739a`  |
| 1132   | No file  | `ebf3b4e9739a`  |
| 1127   | No file  | `ebf3b4e9739a`  |
| 1122   | No file  | `ebf3b4e9739a`  |
| 1118   | No file  | `ebf3b4e9739a`  |
| 1114   | No file  | `ebf3b4e9739a`  |
| 1109   | No file  | `ebf3b4e9739a`  |
| 1102   | No file  | `ebf3b4e9739a`  |
| 1096   | No file  | `ebf3b4e9739a`  |
| 1088   | No file  | `ebf3b4e9739a`  |
| 1081   | No file  | `ebf3b4e9739a`  |
| 1076   | No file  | `ebf3b4e9739a`  |
| 1069   | No file  | `ebf3b4e9739a`  |
| 1064   | No file  | `ebf3b4e9739a`  |
| 1058   | No file  | `ebf3b4e9739a`  |
| 1051   | No file  | `ebf3b4e9739a`  |
| 1044   | No file  | `ebf3b4e9739a`  |
| 1036   | No file  | `ebf3b4e9739a`  |
| 1026   | No file  | `ebf3b4e9739a`  |
| 1016   | No file  | `ebf3b4e9739a`  |
| 1009   | No file  | `ebf3b4e9739a`  |
| 1005   | No file  | `ebf3b4e9739a`  |
| 1000   | No file  | `ebf3b4e9739a`  |
| 998    | No file  | `ebf3b4e9739a`  |
| 990    | No file  | `ebf3b4e9739a`  |
| 979    | No file  | `ebf3b4e9739a`  |
| 972    | No file  | `ebf3b4e9739a`  |
| 963    | No file  | `ebf3b4e9739a`  |
| 955    | No file  | `ebf3b4e9739a`  |
| 946    | No file  | `ebf3b4e9739a`  |
| 938    | No file  | `ebf3b4e9739a`  |
| 927    | No file  | `ebf3b4e9739a`  |
| 911    | No file  | `ebf3b4e9739a`  |
| 904    | No file  | `ebf3b4e9739a`  |
| 899    | No file  | `ebf3b4e9739a`  |
| 894    | No file  | `ebf3b4e9739a`  |
| 885    | No file  | `ebf3b4e9739a`  |
| 879    | No file  | `ebf3b4e9739a`  |
| 872    | No file  | `ebf3b4e9739a`  |
| 864    | No file  | `ebf3b4e9739a`  |
| 855    | No file  | `ebf3b4e9739a`  |
| 853    | No file  | `ebf3b4e9739a`  |
| 845    | No file  | `ebf3b4e9739a`  |
| 837    | No file  | `ebf3b4e9739a`  |
| 829    | No file  | `ebf3b4e9739a`  |
| 822    | No file  | `ebf3b4e9739a`  |
| 814    | No file  | `ebf3b4e9739a`  |
| 805    | No file  | `ebf3b4e9739a`  |
| 794    | No file  | `ebf3b4e9739a`  |
| 787    | No file  | `ebf3b4e9739a`  |
| 780    | No file  | `ebf3b4e9739a`  |
| 771    | No file  | `ebf3b4e9739a`  |
| 760    | No file  | `ebf3b4e9739a`  |
| 748    | No file  | `ebf3b4e9739a`  |
| 741    | No file  | `ebf3b4e9739a`  |
| 736    | No file  | `ebf3b4e9739a`  |
| 731    | No file  | `ebf3b4e9739a`  |
| 723    | No file  | `ebf3b4e9739a`  |
| 711    | No file  | `ebf3b4e9739a`  |
| 707    | No file  | `ebf3b4e9739a`  |
| 697    | No file  | `ebf3b4e9739a`  |
| 689    | No file  | `ebf3b4e9739a`  |
| 683    | No file  | `ebf3b4e9739a`  |
| 678    | No file  | `ebf3b4e9739a`  |
| 670    | No file  | `ebf3b4e9739a`  |
| 661    | No file  | `ebf3b4e9739a`  |
| 656    | No file  | `ebf3b4e9739a`  |
| 652    | No file  | `ebf3b4e9739a`  |
| 643    | No file  | `ebf3b4e9739a`  |
| 637    | No file  | `ebf3b4e9739a`  |
| 630    | No file  | `ebf3b4e9739a`  |
| 627    | No file  | `ebf3b4e9739a`  |
| 621    | No file  | `ebf3b4e9739a`  |
| 617    | No file  | `ebf3b4e9739a`  |
| 615    | No file  | `ebf3b4e9739a`  |
| 606    | No file  | `ebf3b4e9739a`  |
| 599    | No file  | `ebf3b4e9739a`  |
| 592    | No file  | `ebf3b4e9739a`  |
| 586    | No file  | `ebf3b4e9739a`  |
| 577    | No file  | `ebf3b4e9739a`  |
| 569    | No file  | `ebf3b4e9739a`  |
| 561    | No file  | `ebf3b4e9739a`  |
| 554    | No file  | `ebf3b4e9739a`  |
| 542    | No file  | `ebf3b4e9739a`  |
| 532    | No file  | `ebf3b4e9739a`  |
| 531    | No file  | `ebf3b4e9739a`  |
| 526    | No file  | `ebf3b4e9739a`  |
| 521    | No file  | `ebf3b4e9739a`  |
| 517    | No file  | `ebf3b4e9739a`  |
| 510    | No file  | `ebf3b4e9739a`  |
| 508    | No file  | `ebf3b4e9739a`  |
| 504    | No file  | `ebf3b4e9739a`  |
| 497    | No file  | `ebf3b4e9739a`  |
| 491    | No file  | `ebf3b4e9739a`  |
| 485    | No file  | `ebf3b4e9739a`  |
| 478    | No file  | `ebf3b4e9739a`  |
| 472    | No file  | `ebf3b4e9739a`  |
| 466    | No file  | `ebf3b4e9739a`  |
| 457    | No file  | `ebf3b4e9739a`  |
| 452    | No file  | `ebf3b4e9739a`  |
| 449    | No file  | `ebf3b4e9739a`  |
| 435    | No file  | `ebf3b4e9739a`  |

<!-- versions:end -->

## Companion Files

The file is self-contained. The handler reads names through the shared LOC
lookup and the skill icons through the skill icon index:

| File                  | Required | Role                                                     |
| --------------------- | -------- | -------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Skill names (LOC type `10`, `str_id1` = skill number)    |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type             | Field        | Notes                                                              |
| ------------------- | ---------------- | ------------ | ------------------------------------------------------------------ |
| `+0x00`             | char[4]          | magic        | ASCII `PABR`                                                       |
| `+0x04`             | u32              | product_count | Number of `product_keys`, `0` on every client from 1194 to 3561   |
| `+0x08`             | u32[product_count] | product_keys | Skill keys of `kind` `3`, `skill_no << 16 \| level`. Empty        |
| `product_keys+0x00` | u32              | skill_count  | Number of skill keys, `14405` on client 3482, `11327` on client 1784 |
| `product_keys+0x04` | u32[skill_count] | skill_keys   | Skill keys of `kind` `0`, see [Skill Keys](#skill-keys)            |
| `skill_keys+0x00`   | String Table     | string_table | Empty: `string_count` is `0`                                       |
| `string_table+0x00` | u32              | table_start  | Offset of the string table, where `skill_keys` ends                |
| `string_table+0x04` | u32              | zero         | Always `0`                                                         |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                        |
| ------- | ------------------ | ------------ | ---------------------------- |
| `+0x00` | u32                | string_count | `0` on clients 1784 and 3482 |
| `+0x04` | pstr[string_count] | strings      | No field reads a string      |

## Skill Keys

On client 3482 every key is level `1`, every skill number appears once, and
the keys are in no key order (the first are `57005`, `57004`, `57007`,
`57006`). All 14,405 keys have a `skill.dbss`, `skillsimply.dbss` and
`skilltype.dbss` row, and on all of them `kind` is `0` and
`skill_owner_type` is `0`, such as `57005` "[Event] Energy of Happiness".

Together with the two lists of `privateskill.bss` the file holds every
level `1` key of `skillsimply.dbss` with `skill_owner_type` `0`, each in
one list, by `kind`:

| File               | List             | `kind`    | Keys (client 3482) |
| ------------------ | ---------------- | --------- | ------------------ |
| `publicskill.bss`  | `product_keys`   | `3` Product | 0                 |
| `publicskill.bss`  | `skill_keys`     | `0` Other | 14,405             |
| `privateskill.bss` | `active_skills`  | `1` Active | 10,044            |
| `privateskill.bss` | `passive_skills` | `2` Passive | 5,250            |

None of the lists holds the 766 guild skills (`skill_owner_type`
`1`) or the 10 `skilltype.dbss` keys without a `skill.dbss` row, such as
`52185` "Olvia Academy Life EXP - Barter (324.5)".

## Field Names

No sheet of the version 1784 server datasheets has a publicskill or
privateskill name, and no client Lua on client 3482 names either file. The
`binary/` folder of a private server on client 1784 holds both files,
compiled from its sheets with the same layouts, so the client builds them
from the skill sheets.

| Field      | Source                                                                   |
| ---------- | ------------------------------------------------------------------------ |
| skill_key  | The `skill_no << 16 \| level` key of every skill table; 14,405 of 14,405 keys are `skill.dbss` keys (client 3482) |
| product_keys | The client writes the skills of `kind` `3` (`eProductSkillType`) here, checked in the game code of client 1784. No skill has that `kind` on client 3473 |
| skill_keys | Every key's `kind` is `0`, the 2016 enum `SkillType` value `eItemSkillType` |

## Notes

- The handler shows one row per key: the skill number linked to its
  `skill.dbss` row, then the skill icon and LOC type `10` name, as the
  `skillawakeningability2.bss` handler does.
- The 2016 exe binds `isPrivateSkill` on `SkillTypeStaticStatusWrapper` for
  the Lua; no `.luac` on client 3482 calls it.
