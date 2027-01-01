# `petupgraderesult.bss` Format

## Purpose

The outcome of Tier 5 Pet Training per pet: which Tier 5 pet a Tier 4 pet
trains into, and the talent (base skill) the pet shows while it is the
alpha. The file holds two maps with no PABR magic and no trailer: Tier 4
pet to result, then Tier 5 pet to alpha talent. Pet keys are `pet_id`s of
[`pet.dbss`](../dbss/pet_dbss.md); talents are Section 2 `equip_skill_id`s of
[`petequipskill.bss`](petequipskill_bss.md), the keys `pet.dbss` stores as
`base_skill_id`. The training cost is in [`petupgrade.bss`](petupgrade_bss.md)
and the alpha's loot cooldown bonus in
[`petleaderbuff.bss`](petleaderbuff_bss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes  | Records                      | Row bytes |
| ------ | -------------- | ---------------------- | ------ | ---------------------------- | --------- |
| 2      | 3561 and later | `petupgraderesult.bss` | 10,664 | 444 Result, 444 Leader Skill | 16        |
| 1      | 1927 to 3537   | `petupgraderesult.bss` | 7,112  | 444 Result, 444 Leader Skill | 10        |

| Layout | File                   | Known             | Unknown    |
| ------ | ---------------------- | ----------------- | ---------- |
| 2      | `petupgraderesult.bss` | 10,664 B (100.0%) | 0 B (0.0%) |
| 1      | `petupgraderesult.bss` | 7,112 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `a8e0091ccbac`  |
| 3561   | Layout 2 | `a8e0091ccbac`  |
| 3537   | Layout 1 | `a8e0091ccbac`  |
| 3483   | Layout 1 | `a8e0091ccbac`  |
| 3482   | Layout 1 | `a8e0091ccbac`  |
| 3474   | Layout 1 | `a8e0091ccbac`  |
| 3473   | Layout 1 | `a8e0091ccbac`  |
| 3464   | Layout 1 | `a8e0091ccbac`  |
| 3458   | Layout 1 | `a8e0091ccbac`  |
| 3454   | Layout 1 | `a8e0091ccbac`  |
| 3444   | Layout 1 | `a8e0091ccbac`  |
| 3435   | Layout 1 | `a8e0091ccbac`  |
| 3426   | Layout 1 | `a8e0091ccbac`  |
| 3418   | Layout 1 | `a8e0091ccbac`  |
| 3412   | Layout 1 | `a8e0091ccbac`  |
| 3402   | Layout 1 | `a8e0091ccbac`  |
| 3396   | Layout 1 | `a8e0091ccbac`  |
| 3387   | Layout 1 | `a8e0091ccbac`  |
| 3381   | Layout 1 | `a8e0091ccbac`  |
| 3373   | Layout 1 | `a8e0091ccbac`  |
| 3364   | Layout 1 | `a8e0091ccbac`  |
| 3356   | Layout 1 | `a8e0091ccbac`  |
| 3349   | Layout 1 | `a8e0091ccbac`  |
| 3342   | Layout 1 | `a8e0091ccbac`  |
| 3335   | Layout 1 | `a8e0091ccbac`  |
| 3326   | Layout 1 | `a8e0091ccbac`  |
| 3321   | Layout 1 | `a8e0091ccbac`  |
| 3314   | Layout 1 | `a8e0091ccbac`  |
| 3303   | Layout 1 | `a8e0091ccbac`  |
| 3302   | Layout 1 | `a8e0091ccbac`  |
| 3293   | Layout 1 | `a8e0091ccbac`  |
| 3283   | Layout 1 | `a8e0091ccbac`  |
| 3275   | Layout 1 | `a8e0091ccbac`  |
| 3267   | Layout 1 | `a8e0091ccbac`  |
| 3258   | Layout 1 | `a8e0091ccbac`  |
| 3251   | Layout 1 | `a8e0091ccbac`  |
| 3242   | Layout 1 | `a8e0091ccbac`  |
| 3235   | Layout 1 | `a8e0091ccbac`  |
| 3229   | Layout 1 | `a8e0091ccbac`  |
| 3212   | Layout 1 | `a8e0091ccbac`  |
| 3203   | Layout 1 | `a8e0091ccbac`  |
| 3193   | Layout 1 | `a8e0091ccbac`  |
| 3186   | Layout 1 | `a8e0091ccbac`  |
| 3177   | Layout 1 | `a8e0091ccbac`  |
| 3169   | Layout 1 | `a8e0091ccbac`  |
| 3158   | Layout 1 | `a8e0091ccbac`  |
| 3151   | Layout 1 | `a8e0091ccbac`  |
| 3144   | Layout 1 | `a8e0091ccbac`  |
| 3133   | Layout 1 | `a8e0091ccbac`  |
| 3125   | Layout 1 | `a8e0091ccbac`  |
| 3118   | Layout 1 | `a8e0091ccbac`  |
| 3111   | Layout 1 | `a8e0091ccbac`  |
| 3103   | Layout 1 | `a8e0091ccbac`  |
| 3095   | Layout 1 | `a8e0091ccbac`  |
| 3086   | Layout 1 | `a8e0091ccbac`  |
| 3072   | Layout 1 | `a8e0091ccbac`  |
| 3062   | Layout 1 | `a8e0091ccbac`  |
| 3052   | Layout 1 | `a8e0091ccbac`  |
| 3045   | Layout 1 | `a8e0091ccbac`  |
| 3037   | Layout 1 | `a8e0091ccbac`  |
| 3030   | Layout 1 | `a8e0091ccbac`  |
| 3021   | Layout 1 | `a8e0091ccbac`  |
| 3012   | Layout 1 | `a8e0091ccbac`  |
| 3002   | Layout 1 | `a8e0091ccbac`  |
| 2995   | Layout 1 | `a8e0091ccbac`  |
| 2987   | Layout 1 | `a8e0091ccbac`  |
| 2978   | Layout 1 | `a8e0091ccbac`  |
| 2970   | Layout 1 | `a8e0091ccbac`  |
| 2959   | Layout 1 | `a8e0091ccbac`  |
| 2951   | Layout 1 | `a8e0091ccbac`  |
| 2942   | Layout 1 | `a8e0091ccbac`  |
| 2935   | Layout 1 | `a8e0091ccbac`  |
| 2932   | Layout 1 | `a8e0091ccbac`  |
| 2923   | Layout 1 | `a8e0091ccbac`  |
| 2919   | Layout 1 | `a8e0091ccbac`  |
| 2907   | Layout 1 | `a8e0091ccbac`  |
| 2900   | Layout 1 | `a8e0091ccbac`  |
| 2891   | Layout 1 | `a8e0091ccbac`  |
| 2882   | Layout 1 | `a8e0091ccbac`  |
| 2872   | Layout 1 | `a8e0091ccbac`  |
| 2863   | Layout 1 | `a8e0091ccbac`  |
| 2855   | Layout 1 | `a8e0091ccbac`  |
| 2849   | Layout 1 | `a8e0091ccbac`  |
| 2844   | Layout 1 | `a8e0091ccbac`  |
| 2834   | Layout 1 | `a8e0091ccbac`  |
| 2825   | Layout 1 | `a8e0091ccbac`  |
| 2819   | Layout 1 | `a8e0091ccbac`  |
| 2811   | Layout 1 | `a8e0091ccbac`  |
| 2803   | Layout 1 | `a8e0091ccbac`  |
| 2794   | Layout 1 | `a8e0091ccbac`  |
| 2783   | Layout 1 | `a8e0091ccbac`  |
| 2774   | Layout 1 | `a8e0091ccbac`  |
| 2765   | Layout 1 | `a8e0091ccbac`  |
| 2756   | Layout 1 | `a8e0091ccbac`  |
| 2750   | Layout 1 | `a8e0091ccbac`  |
| 2743   | Layout 1 | `a8e0091ccbac`  |
| 2736   | Layout 1 | `a8e0091ccbac`  |
| 2726   | Layout 1 | `a8e0091ccbac`  |
| 2717   | Layout 1 | `a8e0091ccbac`  |
| 2709   | Layout 1 | `a8e0091ccbac`  |
| 2703   | Layout 1 | `a8e0091ccbac`  |
| 2695   | Layout 1 | `a8e0091ccbac`  |
| 2684   | Layout 1 | `a8e0091ccbac`  |
| 2672   | Layout 1 | `a8e0091ccbac`  |
| 2665   | Layout 1 | `a8e0091ccbac`  |
| 2657   | Layout 1 | `a8e0091ccbac`  |
| 2649   | Layout 1 | `a8e0091ccbac`  |
| 2644   | Layout 1 | `a8e0091ccbac`  |
| 2637   | Layout 1 | `a8e0091ccbac`  |
| 2629   | Layout 1 | `a8e0091ccbac`  |
| 2619   | Layout 1 | `a8e0091ccbac`  |
| 2612   | Layout 1 | `a8e0091ccbac`  |
| 2606   | Layout 1 | `a8e0091ccbac`  |
| 2602   | Layout 1 | `a8e0091ccbac`  |
| 2601   | Layout 1 | `a8e0091ccbac`  |
| 2592   | Layout 1 | `a8e0091ccbac`  |
| 2583   | Layout 1 | `a8e0091ccbac`  |
| 2575   | Layout 1 | `a8e0091ccbac`  |
| 2567   | Layout 1 | `a8e0091ccbac`  |
| 2560   | Layout 1 | `a8e0091ccbac`  |
| 2553   | Layout 1 | `a8e0091ccbac`  |
| 2545   | Layout 1 | `a8e0091ccbac`  |
| 2538   | Layout 1 | `a8e0091ccbac`  |
| 2529   | Layout 1 | `a8e0091ccbac`  |
| 2519   | Layout 1 | `a8e0091ccbac`  |
| 2513   | Layout 1 | `a8e0091ccbac`  |
| 2510   | Layout 1 | `a8e0091ccbac`  |
| 2507   | Layout 1 | `a8e0091ccbac`  |
| 2503   | Layout 1 | `a8e0091ccbac`  |
| 2498   | Layout 1 | `a8e0091ccbac`  |
| 2492   | Layout 1 | `a8e0091ccbac`  |
| 2487   | Layout 1 | `a8e0091ccbac`  |
| 2480   | Layout 1 | `a8e0091ccbac`  |
| 2474   | Layout 1 | `a8e0091ccbac`  |
| 2468   | Layout 1 | `a8e0091ccbac`  |
| 2460   | Layout 1 | `a8e0091ccbac`  |
| 2453   | Layout 1 | `a8e0091ccbac`  |
| 2444   | Layout 1 | `a8e0091ccbac`  |
| 2438   | Layout 1 | `a8e0091ccbac`  |
| 2434   | Layout 1 | `a8e0091ccbac`  |
| 2429   | Layout 1 | `a8e0091ccbac`  |
| 2421   | Layout 1 | `a8e0091ccbac`  |
| 2414   | Layout 1 | `a8e0091ccbac`  |
| 2407   | Layout 1 | `a8e0091ccbac`  |
| 2401   | Layout 1 | `a8e0091ccbac`  |
| 2397   | Layout 1 | `a8e0091ccbac`  |
| 2393   | Layout 1 | `a8e0091ccbac`  |
| 2384   | Layout 1 | `a8e0091ccbac`  |
| 2378   | Layout 1 | `a8e0091ccbac`  |
| 2372   | Layout 1 | `a8e0091ccbac`  |
| 2358   | Layout 1 | `a8e0091ccbac`  |
| 2352   | Layout 1 | `a8e0091ccbac`  |
| 2347   | Layout 1 | `a8e0091ccbac`  |
| 2343   | Layout 1 | `a8e0091ccbac`  |
| 2335   | Layout 1 | `a8e0091ccbac`  |
| 2327   | Layout 1 | `a8e0091ccbac`  |
| 2324   | Layout 1 | `a8e0091ccbac`  |
| 2319   | Layout 1 | `a8e0091ccbac`  |
| 2313   | Layout 1 | `a8e0091ccbac`  |
| 2308   | Layout 1 | `a8e0091ccbac`  |
| 2302   | Layout 1 | `a8e0091ccbac`  |
| 2295   | Layout 1 | `a8e0091ccbac`  |
| 2290   | Layout 1 | `a8e0091ccbac`  |
| 2284   | Layout 1 | `a8e0091ccbac`  |
| 2276   | Layout 1 | `a8e0091ccbac`  |
| 2269   | Layout 1 | `a8e0091ccbac`  |
| 2259   | Layout 1 | `a8e0091ccbac`  |
| 2250   | Layout 1 | `a8e0091ccbac`  |
| 2243   | Layout 1 | `a8e0091ccbac`  |
| 2235   | Layout 1 | `a8e0091ccbac`  |
| 2229   | Layout 1 | `a8e0091ccbac`  |
| 2224   | Layout 1 | `a8e0091ccbac`  |
| 2218   | Layout 1 | `a8e0091ccbac`  |
| 2215   | Layout 1 | `a8e0091ccbac`  |
| 2207   | Layout 1 | `a8e0091ccbac`  |
| 2203   | Layout 1 | `a8e0091ccbac`  |
| 2196   | Layout 1 | `a8e0091ccbac`  |
| 2192   | Layout 1 | `a8e0091ccbac`  |
| 2189   | Layout 1 | `a8e0091ccbac`  |
| 2183   | Layout 1 | `a8e0091ccbac`  |
| 2179   | Layout 1 | `a8e0091ccbac`  |
| 2171   | Layout 1 | `a8e0091ccbac`  |
| 2163   | Layout 1 | `a8e0091ccbac`  |
| 2156   | Layout 1 | `a8e0091ccbac`  |
| 2151   | Layout 1 | `a8e0091ccbac`  |
| 2147   | Layout 1 | `a8e0091ccbac`  |
| 2142   | Layout 1 | `a8e0091ccbac`  |
| 2138   | Layout 1 | `a8e0091ccbac`  |
| 2134   | Layout 1 | `a8e0091ccbac`  |
| 2130   | Layout 1 | `a8e0091ccbac`  |
| 2122   | Layout 1 | `a8e0091ccbac`  |
| 2107   | Layout 1 | `a8e0091ccbac`  |
| 2098   | Layout 1 | `a8e0091ccbac`  |
| 2089   | Layout 1 | `a8e0091ccbac`  |
| 2081   | Layout 1 | `a8e0091ccbac`  |
| 2073   | Layout 1 | `a8e0091ccbac`  |
| 2067   | Layout 1 | `a8e0091ccbac`  |
| 2063   | Layout 1 | `a8e0091ccbac`  |
| 2059   | Layout 1 | `a8e0091ccbac`  |
| 2052   | Layout 1 | `a8e0091ccbac`  |
| 2044   | Layout 1 | `a8e0091ccbac`  |
| 2039   | Layout 1 | `a8e0091ccbac`  |
| 2032   | Layout 1 | `a8e0091ccbac`  |
| 2025   | Layout 1 | `a8e0091ccbac`  |
| 2011   | Layout 1 | `a8e0091ccbac`  |
| 2005   | Layout 1 | `a8e0091ccbac`  |
| 2000   | Layout 1 | `a8e0091ccbac`  |
| 1996   | Layout 1 | `a8e0091ccbac`  |
| 1991   | Layout 1 | `a8e0091ccbac`  |
| 1985   | Layout 1 | `a8e0091ccbac`  |
| 1980   | Layout 1 | `a8e0091ccbac`  |
| 1969   | Layout 1 | `a8e0091ccbac`  |
| 1964   | Layout 1 | `a8e0091ccbac`  |
| 1958   | Layout 1 | `a8e0091ccbac`  |
| 1950   | Layout 1 | `a8e0091ccbac`  |
| 1945   | Layout 1 | `a8e0091ccbac`  |
| 1937   | Layout 1 | `a8e0091ccbac`  |
| 1933   | Layout 1 | `a8e0091ccbac`  |
| 1927   | Layout 1 | `a8e0091ccbac`  |
| 1921   | No file  | `a8e0091ccbac`  |
| 1914   | No file  | `a8e0091ccbac`  |
| 1908   | No file  | `a8e0091ccbac`  |
| 1897   | No file  | `a8e0091ccbac`  |
| 1892   | No file  | `a8e0091ccbac`  |
| 1886   | No file  | `a8e0091ccbac`  |
| 1881   | No file  | `a8e0091ccbac`  |
| 1871   | No file  | `a8e0091ccbac`  |
| 1866   | No file  | `a8e0091ccbac`  |
| 1862   | No file  | `a8e0091ccbac`  |
| 1854   | No file  | `a8e0091ccbac`  |
| 1846   | No file  | `a8e0091ccbac`  |
| 1838   | No file  | `a8e0091ccbac`  |
| 1832   | No file  | `a8e0091ccbac`  |
| 1826   | No file  | `a8e0091ccbac`  |
| 1822   | No file  | `a8e0091ccbac`  |
| 1818   | No file  | `a8e0091ccbac`  |
| 1804   | No file  | `a8e0091ccbac`  |
| 1794   | No file  | `a8e0091ccbac`  |
| 1790   | No file  | `a8e0091ccbac`  |
| 1784   | No file  | `a8e0091ccbac`  |
| 1774   | No file  | `a8e0091ccbac`  |
| 1771   | No file  | `a8e0091ccbac`  |
| 1762   | No file  | `a8e0091ccbac`  |
| 1759   | No file  | `a8e0091ccbac`  |
| 1754   | No file  | `a8e0091ccbac`  |
| 1749   | No file  | `a8e0091ccbac`  |
| 1743   | No file  | `a8e0091ccbac`  |
| 1737   | No file  | `a8e0091ccbac`  |
| 1731   | No file  | `a8e0091ccbac`  |
| 1725   | No file  | `a8e0091ccbac`  |
| 1717   | No file  | `a8e0091ccbac`  |
| 1710   | No file  | `a8e0091ccbac`  |
| 1704   | No file  | `a8e0091ccbac`  |
| 1698   | No file  | `a8e0091ccbac`  |
| 1690   | No file  | `a8e0091ccbac`  |
| 1685   | No file  | `a8e0091ccbac`  |
| 1680   | No file  | `a8e0091ccbac`  |
| 1674   | No file  | `a8e0091ccbac`  |
| 1668   | No file  | `a8e0091ccbac`  |
| 1659   | No file  | `a8e0091ccbac`  |
| 1649   | No file  | `a8e0091ccbac`  |
| 1642   | No file  | `a8e0091ccbac`  |
| 1636   | No file  | `a8e0091ccbac`  |
| 1628   | No file  | `a8e0091ccbac`  |
| 1622   | No file  | `a8e0091ccbac`  |
| 1614   | No file  | `a8e0091ccbac`  |
| 1608   | No file  | `a8e0091ccbac`  |
| 1602   | No file  | `a8e0091ccbac`  |
| 1598   | No file  | `a8e0091ccbac`  |
| 1594   | No file  | `a8e0091ccbac`  |
| 1590   | No file  | `a8e0091ccbac`  |
| 1587   | No file  | `a8e0091ccbac`  |
| 1584   | No file  | `a8e0091ccbac`  |
| 1579   | No file  | `a8e0091ccbac`  |
| 1572   | No file  | `a8e0091ccbac`  |
| 1565   | No file  | `a8e0091ccbac`  |
| 1559   | No file  | `a8e0091ccbac`  |
| 1554   | No file  | `a8e0091ccbac`  |
| 1547   | No file  | `a8e0091ccbac`  |
| 1537   | No file  | `a8e0091ccbac`  |
| 1529   | No file  | `a8e0091ccbac`  |
| 1524   | No file  | `a8e0091ccbac`  |
| 1519   | No file  | `a8e0091ccbac`  |
| 1509   | No file  | `a8e0091ccbac`  |
| 1506   | No file  | `a8e0091ccbac`  |
| 1504   | No file  | `a8e0091ccbac`  |
| 1500   | No file  | `a8e0091ccbac`  |
| 1493   | No file  | `a8e0091ccbac`  |
| 1489   | No file  | `a8e0091ccbac`  |
| 1485   | No file  | `a8e0091ccbac`  |
| 1481   | No file  | `a8e0091ccbac`  |
| 1474   | No file  | `a8e0091ccbac`  |
| 1466   | No file  | `a8e0091ccbac`  |
| 1462   | No file  | `a8e0091ccbac`  |
| 1459   | No file  | `a8e0091ccbac`  |
| 1453   | No file  | `a8e0091ccbac`  |
| 1450   | No file  | `a8e0091ccbac`  |
| 1445   | No file  | `a8e0091ccbac`  |
| 1439   | No file  | `a8e0091ccbac`  |
| 1433   | No file  | `a8e0091ccbac`  |
| 1430   | No file  | `a8e0091ccbac`  |
| 1426   | No file  | `a8e0091ccbac`  |
| 1421   | No file  | `a8e0091ccbac`  |
| 1417   | No file  | `a8e0091ccbac`  |
| 1416   | No file  | `a8e0091ccbac`  |
| 1409   | No file  | `a8e0091ccbac`  |
| 1405   | No file  | `a8e0091ccbac`  |
| 1401   | No file  | `a8e0091ccbac`  |
| 1396   | No file  | `a8e0091ccbac`  |
| 1391   | No file  | `a8e0091ccbac`  |
| 1390   | No file  | `a8e0091ccbac`  |
| 1386   | No file  | `a8e0091ccbac`  |
| 1381   | No file  | `a8e0091ccbac`  |
| 1379   | No file  | `a8e0091ccbac`  |
| 1372   | No file  | `a8e0091ccbac`  |
| 1366   | No file  | `a8e0091ccbac`  |
| 1364   | No file  | `a8e0091ccbac`  |
| 1363   | No file  | `a8e0091ccbac`  |
| 1360   | No file  | `a8e0091ccbac`  |
| 1358   | No file  | `a8e0091ccbac`  |
| 1355   | No file  | `a8e0091ccbac`  |
| 1351   | No file  | `a8e0091ccbac`  |
| 1348   | No file  | `a8e0091ccbac`  |
| 1346   | No file  | `a8e0091ccbac`  |
| 1341   | No file  | `a8e0091ccbac`  |
| 1340   | No file  | `a8e0091ccbac`  |
| 1338   | No file  | `a8e0091ccbac`  |
| 1335   | No file  | `a8e0091ccbac`  |
| 1333   | No file  | `a8e0091ccbac`  |
| 1329   | No file  | `a8e0091ccbac`  |
| 1327   | No file  | `a8e0091ccbac`  |
| 1324   | No file  | `a8e0091ccbac`  |
| 1321   | No file  | `a8e0091ccbac`  |
| 1319   | No file  | `a8e0091ccbac`  |
| 1318   | No file  | `a8e0091ccbac`  |
| 1316   | No file  | `a8e0091ccbac`  |
| 1313   | No file  | `a8e0091ccbac`  |
| 1311   | No file  | `a8e0091ccbac`  |
| 1309   | No file  | `a8e0091ccbac`  |
| 1304   | No file  | `a8e0091ccbac`  |
| 1292   | No file  | `a8e0091ccbac`  |
| 1286   | No file  | `a8e0091ccbac`  |
| 1280   | No file  | `a8e0091ccbac`  |
| 1276   | No file  | `a8e0091ccbac`  |
| 1267   | No file  | `a8e0091ccbac`  |
| 1261   | No file  | `a8e0091ccbac`  |
| 1256   | No file  | `a8e0091ccbac`  |
| 1250   | No file  | `a8e0091ccbac`  |
| 1246   | No file  | `a8e0091ccbac`  |
| 1239   | No file  | `a8e0091ccbac`  |
| 1230   | No file  | `a8e0091ccbac`  |
| 1226   | No file  | `a8e0091ccbac`  |
| 1220   | No file  | `a8e0091ccbac`  |
| 1217   | No file  | `a8e0091ccbac`  |
| 1211   | No file  | `a8e0091ccbac`  |
| 1210   | No file  | `a8e0091ccbac`  |
| 1208   | No file  | `a8e0091ccbac`  |
| 1203   | No file  | `a8e0091ccbac`  |
| 1197   | No file  | `a8e0091ccbac`  |
| 1194   | No file  | `a8e0091ccbac`  |
| 1192   | No file  | `a8e0091ccbac`  |
| 1187   | No file  | `a8e0091ccbac`  |
| 1183   | No file  | `a8e0091ccbac`  |
| 1177   | No file  | `a8e0091ccbac`  |
| 1173   | No file  | `a8e0091ccbac`  |
| 1167   | No file  | `a8e0091ccbac`  |
| 1164   | No file  | `a8e0091ccbac`  |
| 1156   | No file  | `a8e0091ccbac`  |
| 1149   | No file  | `a8e0091ccbac`  |
| 1144   | No file  | `a8e0091ccbac`  |
| 1137   | No file  | `a8e0091ccbac`  |
| 1132   | No file  | `a8e0091ccbac`  |
| 1127   | No file  | `a8e0091ccbac`  |
| 1122   | No file  | `a8e0091ccbac`  |
| 1118   | No file  | `a8e0091ccbac`  |
| 1114   | No file  | `a8e0091ccbac`  |
| 1109   | No file  | `a8e0091ccbac`  |
| 1102   | No file  | `a8e0091ccbac`  |
| 1096   | No file  | `a8e0091ccbac`  |
| 1088   | No file  | `a8e0091ccbac`  |
| 1081   | No file  | `a8e0091ccbac`  |
| 1076   | No file  | `a8e0091ccbac`  |
| 1069   | No file  | `a8e0091ccbac`  |
| 1064   | No file  | `a8e0091ccbac`  |
| 1058   | No file  | `a8e0091ccbac`  |
| 1051   | No file  | `a8e0091ccbac`  |
| 1044   | No file  | `a8e0091ccbac`  |
| 1036   | No file  | `a8e0091ccbac`  |
| 1026   | No file  | `a8e0091ccbac`  |
| 1016   | No file  | `a8e0091ccbac`  |
| 1009   | No file  | `a8e0091ccbac`  |
| 1005   | No file  | `a8e0091ccbac`  |
| 1000   | No file  | `a8e0091ccbac`  |
| 998    | No file  | `a8e0091ccbac`  |
| 990    | No file  | `a8e0091ccbac`  |
| 979    | No file  | `a8e0091ccbac`  |
| 972    | No file  | `a8e0091ccbac`  |
| 963    | No file  | `a8e0091ccbac`  |
| 955    | No file  | `a8e0091ccbac`  |
| 946    | No file  | `a8e0091ccbac`  |
| 938    | No file  | `a8e0091ccbac`  |
| 927    | No file  | `a8e0091ccbac`  |
| 911    | No file  | `a8e0091ccbac`  |
| 904    | No file  | `a8e0091ccbac`  |
| 899    | No file  | `a8e0091ccbac`  |
| 894    | No file  | `a8e0091ccbac`  |
| 885    | No file  | `a8e0091ccbac`  |
| 879    | No file  | `a8e0091ccbac`  |
| 872    | No file  | `a8e0091ccbac`  |
| 864    | No file  | `a8e0091ccbac`  |
| 855    | No file  | `a8e0091ccbac`  |
| 853    | No file  | `a8e0091ccbac`  |
| 845    | No file  | `a8e0091ccbac`  |
| 837    | No file  | `a8e0091ccbac`  |
| 829    | No file  | `a8e0091ccbac`  |
| 822    | No file  | `a8e0091ccbac`  |
| 814    | No file  | `a8e0091ccbac`  |
| 805    | No file  | `a8e0091ccbac`  |
| 794    | No file  | `a8e0091ccbac`  |
| 787    | No file  | `a8e0091ccbac`  |
| 780    | No file  | `a8e0091ccbac`  |
| 771    | No file  | `a8e0091ccbac`  |
| 760    | No file  | `a8e0091ccbac`  |
| 748    | No file  | `a8e0091ccbac`  |
| 741    | No file  | `a8e0091ccbac`  |
| 736    | No file  | `a8e0091ccbac`  |
| 731    | No file  | `a8e0091ccbac`  |
| 723    | No file  | `a8e0091ccbac`  |
| 711    | No file  | `a8e0091ccbac`  |
| 707    | No file  | `a8e0091ccbac`  |
| 697    | No file  | `a8e0091ccbac`  |
| 689    | No file  | `a8e0091ccbac`  |
| 683    | No file  | `a8e0091ccbac`  |
| 678    | No file  | `a8e0091ccbac`  |
| 670    | No file  | `a8e0091ccbac`  |
| 661    | No file  | `a8e0091ccbac`  |
| 656    | No file  | `a8e0091ccbac`  |
| 652    | No file  | `a8e0091ccbac`  |
| 643    | No file  | `a8e0091ccbac`  |
| 637    | No file  | `a8e0091ccbac`  |
| 630    | No file  | `a8e0091ccbac`  |
| 627    | No file  | `a8e0091ccbac`  |
| 621    | No file  | `a8e0091ccbac`  |
| 617    | No file  | `a8e0091ccbac`  |
| 615    | No file  | `a8e0091ccbac`  |
| 606    | No file  | `a8e0091ccbac`  |
| 599    | No file  | `a8e0091ccbac`  |
| 592    | No file  | `a8e0091ccbac`  |
| 586    | No file  | `a8e0091ccbac`  |
| 577    | No file  | `a8e0091ccbac`  |
| 569    | No file  | `a8e0091ccbac`  |
| 561    | No file  | `a8e0091ccbac`  |
| 554    | No file  | `a8e0091ccbac`  |
| 542    | No file  | `a8e0091ccbac`  |
| 532    | No file  | `a8e0091ccbac`  |
| 531    | No file  | `a8e0091ccbac`  |
| 526    | No file  | `a8e0091ccbac`  |
| 521    | No file  | `a8e0091ccbac`  |
| 517    | No file  | `a8e0091ccbac`  |
| 510    | No file  | `a8e0091ccbac`  |
| 508    | No file  | `a8e0091ccbac`  |
| 504    | No file  | `a8e0091ccbac`  |
| 497    | No file  | `a8e0091ccbac`  |
| 491    | No file  | `a8e0091ccbac`  |
| 485    | No file  | `a8e0091ccbac`  |
| 478    | No file  | `a8e0091ccbac`  |
| 472    | No file  | `a8e0091ccbac`  |
| 466    | No file  | `a8e0091ccbac`  |
| 457    | No file  | `a8e0091ccbac`  |
| 452    | No file  | `a8e0091ccbac`  |
| 449    | No file  | `a8e0091ccbac`  |
| 435    | No file  | `a8e0091ccbac`  |

<!-- versions:end -->

## Companion Files

None. The handler names the pets and the talents from
[`pet.dbss`](../dbss/pet_dbss.md) (with `petoffset.dbss`) and
[`petequipskill.bss`](petequipskill_bss.md) when they are present.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `pet_id`, `pet_id_dup` and `result_pet_id`, which are
character keys, to u32.

### File Layout

| Offset          | Type                          | Field              | Notes                                         |
| --------------- | ----------------------------- | ------------------ | --------------------------------------------- |
| `+0x00`         | u32                           | result_count       | Number of Result rows                         |
| `+0x04`         | Result[result_count]          | results            | See Result                                    |
| `results+0x00`  | u32                           | leader_skill_count | Number of Leader Skill rows; equals `result_count` on client 3474 |
| `results+0x04`  | Leader Skill[leader_skill_count] | leader_skills   | See Leader Skill                              |

On client 3561 the file is 4 + 444 x 16 + 4 + 444 x 8 = 10,664 bytes.

### Result (16 bytes)

| Offset  | Type | Field                | Notes                                                                                     |
| ------- | ---- | -------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u32  | pet_id               | Map key: the Tier 4 pet (`tier` `3` in [`pet.dbss`](../dbss/pet_dbss.md))                         |
| `+0x04` | u32  | pet_id_dup           | Equals `pet_id` on every row                                                              |
| `+0x08` | u32  | result_pet_id        | The Tier 5 pet the training gives (`tier` `4` in `pet.dbss`)                              |
| `+0x0C` | u32  | leader_base_skill_id | Talent of the trained pet as the alpha: a Section 2 `equip_skill_id` of [`petequipskill.bss`](petequipskill_bss.md) |

### Leader Skill (8 bytes)

| Offset  | Type | Field                | Notes                                                           |
| ------- | ---- | -------------------- | --------------------------------------------------------------- |
| `+0x00` | u32  | pet_id               | Map key: a Tier 5 pet, the `result_pet_id` of one Result row     |
| `+0x04` | u32  | leader_base_skill_id | Equals `leader_base_skill_id` of that Result row                 |

## Layout 1

`pet_id`, `pet_id_dup` and `result_pet_id` are u16.

### Result (10 bytes)

| Offset  | Type | Field                | Notes                                                                                     |
| ------- | ---- | -------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u16  | pet_id | |
| `+0x02` | u16  | pet_id_dup | |
| `+0x04` | u16  | result_pet_id | |
| `+0x06` | u32  | leader_base_skill_id | |

### Leader Skill (6 bytes)

| Offset  | Type | Field                | Notes                                                           |
| ------- | ---- | -------------------- | --------------------------------------------------------------- |
| `+0x00` | u16  | pet_id | |
| `+0x02` | u32  | leader_base_skill_id | |

## Training Results

On client 3474 every Tier 4 pet of `pet.dbss` has a Result row except the
five fairy records (`pet_type` 1), and every Tier 5 pet is the
`result_pet_id` of exactly one row. 431 of the 444 rows give a pet with the
same LOC name; the other 13 give the Tier 5 record of the same pet where
the Tier 4 record has no LOC name (`아토락시온 타르케스_T4` to Tarkhes,
`반려동물 쪼쪼_교역_T4` to Jojo).

`leader_base_skill_id` is the talent one level above the Tier 4 pet's own
`base_skill_id`, keyed by that base skill on all 444 rows:

| Tier 4 `base_skill_id` | `leader_base_skill_id` | Talent as the alpha (LOC type 10) | Rows (client 3474) |
| ---------------------- | ---------------------- | --------------------------------- | ------------------ |
| 18                     | 99                     | Skill EXP +5%                     | 118                |
| 38                     | 101                    | Durability Reduction Resistance +5% | 100              |
| 23                     | 100                    | Life EXP +5%                      | 99                 |
| 58                     | 103                    | Weight Limit +60 LT               | 31                 |
| 43                     | 102                    | Normal and Higher Grade Gain Chance Lv. 5 | 30         |
| 78                     | 106                    | Death Penalty Resistance +5%      | 28                 |
| 73                     | 105                    | Combat EXP +5%                    | 24                 |
| 82                     | 107                    | Item Drop Rate +5%                | 5                  |
| 68                     | 104                    | Max HP +125                       | 5                  |
| 86                     | 108                    | Mount EXP +5%                     | 2                  |
| 98                     | 111                    | Big Ship Inventory Weight +250 LT | 1                  |
| 94                     | 110                    | Barter EXP +5%                    | 1                  |

The Tier 5 pet's own record in `pet.dbss` keeps the Tier 4 `base_skill_id`
on every row.

## Field Names

No reference source has the table: the file is not in the client 1784
archive, the version 1784 server datasheets have no sheet with `Upgrade` and
`Pet` in its name, and the 2016 client's debug symbols have no pet upgrade
type. The names come from the client Lua of client 3474 and the official
Black Desert wiki:

- `pet_id` and `result_pet_id`: the Tier 5 Pet Training window
  (`panel_dialog_petleader_all_1.luac`) calls
  `ToClient_getPetUpgradeSimulationResult(characterKey)` with the character
  key of the Tier 4 pet in the slot and reads the tier of the pet it
  returns (`newPetStaticStatus:getPetTier()`) for the alpha bonus. Every
  key of Result is a Tier 4 pet and every `result_pet_id` a Tier 5 one.
- `leader_base_skill_id`: the same window, the pet list
  (`panel_window_petlist_all_2.luac`) and the pet info window
  (`panel_window_petinfo_all_1.luac`) show the talent of an alpha pet with
  `ToClient_getPetBaseSkillStaticStatus(ToClient_getLeaderBaseSkill(petNo))`,
  and of any other pet with `getPetBaseSkillIndex()`. The official Black
  Desert wiki page "Tier 5 Pet Training/Alpha Appointment" says "The Alpha
  Pet's Talent gains one additional level", with the examples "Combat EXP
  +4% -> +5%" and "HP +100 -> +125", and that other Tier 5 pets "share the
  same stats as a Tier 4 pet". That is the step from `base_skill_id` to
  `leader_base_skill_id` in Training Results (`73` Combat EXP +5% and `104`
  Max HP +125).
- `pet_id_dup`: equal to the key on all 444 rows, as `plantupgradeparam.bss`
  stores its map key again as the first member of the value.

## Notes

- Clients 2107, 2519, 3002 and 3251 ship the file too; client 1784 does
  not.
- The rows of neither map are sorted by key, and the two maps
  list the pets in different orders.
- `ToClient_getLeaderBaseSkill` takes a pet number, not a key, so the Lua
  does not show which of the two maps it reads. The training window calls
  it for a Tier 4 pet (a Result key), the pet list for an alpha, which is a
  Tier 5 pet (a Leader Skill key).

## Open Questions

### Why the Second Map

Leader Skill repeats the talent of every Result row under the Tier 5 pet's
key. The client could look the talent up through either key; which call
reads which map is not in the client Lua, and the client 3474 executable
does not name the table's loader.
