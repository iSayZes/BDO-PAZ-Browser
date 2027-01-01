# `petpcroom.dbss` Format

## Purpose

The equip skills of the PC room pets: each row is a pet key from
[`pet.dbss`](pet_dbss.md) and three `equip_skill_id`s from Section 1 of
[`petequipskill.bss`](../bss/petequipskill_bss.md). Companion
`petpcroomoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records       | Row bytes |
| ------ | -------------- | ---------------------- | ----- | ------------- | --------- |
| 2      | 3561 and later | `petpcroom.dbss`       | 164   | 10 Row        | 16        |
| 2      | 3561 and later | `petpcroomoffset.dbss` | 124   | 10 Offset Row | 12        |
| 1      | 1261 to 3537   | `petpcroom.dbss`       | 144   | 10 Row        | 14        |
| 1      | 1261 to 3537   | `petpcroomoffset.dbss` | 104   | 10 Offset Row | 10        |

| Layout | File                   | Known          | Unknown    |
| ------ | ---------------------- | -------------- | ---------- |
| 2      | `petpcroom.dbss`       | 164 B (100.0%) | 0 B (0.0%) |
| 2      | `petpcroomoffset.dbss` | 124 B (100.0%) | 0 B (0.0%) |
| 1      | `petpcroom.dbss`       | 144 B (100.0%) | 0 B (0.0%) |
| 1      | `petpcroomoffset.dbss` | 104 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `7b3f61cd351c`  |
| 3561   | Layout 2 | `7b3f61cd351c`  |
| 3537   | Layout 1 | `7b3f61cd351c`  |
| 3483   | Layout 1 | `7b3f61cd351c`  |
| 3482   | Layout 1 | `7b3f61cd351c`  |
| 3474   | Layout 1 | `7b3f61cd351c`  |
| 3473   | Layout 1 | `7b3f61cd351c`  |
| 3464   | Layout 1 | `7b3f61cd351c`  |
| 3458   | Layout 1 | `7b3f61cd351c`  |
| 3454   | Layout 1 | `7b3f61cd351c`  |
| 3444   | Layout 1 | `7b3f61cd351c`  |
| 3435   | Layout 1 | `7b3f61cd351c`  |
| 3426   | Layout 1 | `7b3f61cd351c`  |
| 3418   | Layout 1 | `7b3f61cd351c`  |
| 3412   | Layout 1 | `7b3f61cd351c`  |
| 3402   | Layout 1 | `7b3f61cd351c`  |
| 3396   | Layout 1 | `7b3f61cd351c`  |
| 3387   | Layout 1 | `7b3f61cd351c`  |
| 3381   | Layout 1 | `7b3f61cd351c`  |
| 3373   | Layout 1 | `7b3f61cd351c`  |
| 3364   | Layout 1 | `7b3f61cd351c`  |
| 3356   | Layout 1 | `7b3f61cd351c`  |
| 3349   | Layout 1 | `7b3f61cd351c`  |
| 3342   | Layout 1 | `7b3f61cd351c`  |
| 3335   | Layout 1 | `7b3f61cd351c`  |
| 3326   | Layout 1 | `7b3f61cd351c`  |
| 3321   | Layout 1 | `7b3f61cd351c`  |
| 3314   | Layout 1 | `7b3f61cd351c`  |
| 3303   | Layout 1 | `7b3f61cd351c`  |
| 3302   | Layout 1 | `7b3f61cd351c`  |
| 3293   | Layout 1 | `7b3f61cd351c`  |
| 3283   | Layout 1 | `7b3f61cd351c`  |
| 3275   | Layout 1 | `7b3f61cd351c`  |
| 3267   | Layout 1 | `7b3f61cd351c`  |
| 3258   | Layout 1 | `7b3f61cd351c`  |
| 3251   | Layout 1 | `7b3f61cd351c`  |
| 3242   | Layout 1 | `7b3f61cd351c`  |
| 3235   | Layout 1 | `7b3f61cd351c`  |
| 3229   | Layout 1 | `7b3f61cd351c`  |
| 3212   | Layout 1 | `7b3f61cd351c`  |
| 3203   | Layout 1 | `7b3f61cd351c`  |
| 3193   | Layout 1 | `7b3f61cd351c`  |
| 3186   | Layout 1 | `7b3f61cd351c`  |
| 3177   | Layout 1 | `7b3f61cd351c`  |
| 3169   | Layout 1 | `7b3f61cd351c`  |
| 3158   | Layout 1 | `7b3f61cd351c`  |
| 3151   | Layout 1 | `7b3f61cd351c`  |
| 3144   | Layout 1 | `7b3f61cd351c`  |
| 3133   | Layout 1 | `7b3f61cd351c`  |
| 3125   | Layout 1 | `7b3f61cd351c`  |
| 3118   | Layout 1 | `7b3f61cd351c`  |
| 3111   | Layout 1 | `7b3f61cd351c`  |
| 3103   | Layout 1 | `7b3f61cd351c`  |
| 3095   | Layout 1 | `7b3f61cd351c`  |
| 3086   | Layout 1 | `7b3f61cd351c`  |
| 3072   | Layout 1 | `7b3f61cd351c`  |
| 3062   | Layout 1 | `7b3f61cd351c`  |
| 3052   | Layout 1 | `7b3f61cd351c`  |
| 3045   | Layout 1 | `7b3f61cd351c`  |
| 3037   | Layout 1 | `7b3f61cd351c`  |
| 3030   | Layout 1 | `7b3f61cd351c`  |
| 3021   | Layout 1 | `7b3f61cd351c`  |
| 3012   | Layout 1 | `7b3f61cd351c`  |
| 3002   | Layout 1 | `7b3f61cd351c`  |
| 2995   | Layout 1 | `7b3f61cd351c`  |
| 2987   | Layout 1 | `7b3f61cd351c`  |
| 2978   | Layout 1 | `7b3f61cd351c`  |
| 2970   | Layout 1 | `7b3f61cd351c`  |
| 2959   | Layout 1 | `7b3f61cd351c`  |
| 2951   | Layout 1 | `7b3f61cd351c`  |
| 2942   | Layout 1 | `7b3f61cd351c`  |
| 2935   | Layout 1 | `7b3f61cd351c`  |
| 2932   | Layout 1 | `7b3f61cd351c`  |
| 2923   | Layout 1 | `7b3f61cd351c`  |
| 2919   | Layout 1 | `7b3f61cd351c`  |
| 2907   | Layout 1 | `7b3f61cd351c`  |
| 2900   | Layout 1 | `7b3f61cd351c`  |
| 2891   | Layout 1 | `7b3f61cd351c`  |
| 2882   | Layout 1 | `7b3f61cd351c`  |
| 2872   | Layout 1 | `7b3f61cd351c`  |
| 2863   | Layout 1 | `7b3f61cd351c`  |
| 2855   | Layout 1 | `7b3f61cd351c`  |
| 2849   | Layout 1 | `7b3f61cd351c`  |
| 2844   | Layout 1 | `7b3f61cd351c`  |
| 2834   | Layout 1 | `7b3f61cd351c`  |
| 2825   | Layout 1 | `7b3f61cd351c`  |
| 2819   | Layout 1 | `7b3f61cd351c`  |
| 2811   | Layout 1 | `7b3f61cd351c`  |
| 2803   | Layout 1 | `7b3f61cd351c`  |
| 2794   | Layout 1 | `7b3f61cd351c`  |
| 2783   | Layout 1 | `7b3f61cd351c`  |
| 2774   | Layout 1 | `7b3f61cd351c`  |
| 2765   | Layout 1 | `7b3f61cd351c`  |
| 2756   | Layout 1 | `7b3f61cd351c`  |
| 2750   | Layout 1 | `7b3f61cd351c`  |
| 2743   | Layout 1 | `7b3f61cd351c`  |
| 2736   | Layout 1 | `7b3f61cd351c`  |
| 2726   | Layout 1 | `7b3f61cd351c`  |
| 2717   | Layout 1 | `7b3f61cd351c`  |
| 2709   | Layout 1 | `7b3f61cd351c`  |
| 2703   | Layout 1 | `7b3f61cd351c`  |
| 2695   | Layout 1 | `7b3f61cd351c`  |
| 2684   | Layout 1 | `7b3f61cd351c`  |
| 2672   | Layout 1 | `7b3f61cd351c`  |
| 2665   | Layout 1 | `7b3f61cd351c`  |
| 2657   | Layout 1 | `7b3f61cd351c`  |
| 2649   | Layout 1 | `7b3f61cd351c`  |
| 2644   | Layout 1 | `7b3f61cd351c`  |
| 2637   | Layout 1 | `7b3f61cd351c`  |
| 2629   | Layout 1 | `7b3f61cd351c`  |
| 2619   | Layout 1 | `7b3f61cd351c`  |
| 2612   | Layout 1 | `7b3f61cd351c`  |
| 2606   | Layout 1 | `7b3f61cd351c`  |
| 2602   | Layout 1 | `7b3f61cd351c`  |
| 2601   | Layout 1 | `7b3f61cd351c`  |
| 2592   | Layout 1 | `7b3f61cd351c`  |
| 2583   | Layout 1 | `7b3f61cd351c`  |
| 2575   | Layout 1 | `7b3f61cd351c`  |
| 2567   | Layout 1 | `7b3f61cd351c`  |
| 2560   | Layout 1 | `7b3f61cd351c`  |
| 2553   | Layout 1 | `7b3f61cd351c`  |
| 2545   | Layout 1 | `7b3f61cd351c`  |
| 2538   | Layout 1 | `7b3f61cd351c`  |
| 2529   | Layout 1 | `7b3f61cd351c`  |
| 2519   | Layout 1 | `7b3f61cd351c`  |
| 2513   | Layout 1 | `7b3f61cd351c`  |
| 2510   | Layout 1 | `7b3f61cd351c`  |
| 2507   | Layout 1 | `7b3f61cd351c`  |
| 2503   | Layout 1 | `7b3f61cd351c`  |
| 2498   | Layout 1 | `7b3f61cd351c`  |
| 2492   | Layout 1 | `7b3f61cd351c`  |
| 2487   | Layout 1 | `7b3f61cd351c`  |
| 2480   | Layout 1 | `7b3f61cd351c`  |
| 2474   | Layout 1 | `7b3f61cd351c`  |
| 2468   | Layout 1 | `7b3f61cd351c`  |
| 2460   | Layout 1 | `7b3f61cd351c`  |
| 2453   | Layout 1 | `7b3f61cd351c`  |
| 2444   | Layout 1 | `7b3f61cd351c`  |
| 2438   | Layout 1 | `7b3f61cd351c`  |
| 2434   | Layout 1 | `7b3f61cd351c`  |
| 2429   | Layout 1 | `7b3f61cd351c`  |
| 2421   | Layout 1 | `7b3f61cd351c`  |
| 2414   | Layout 1 | `7b3f61cd351c`  |
| 2407   | Layout 1 | `7b3f61cd351c`  |
| 2401   | Layout 1 | `7b3f61cd351c`  |
| 2397   | Layout 1 | `7b3f61cd351c`  |
| 2393   | Layout 1 | `7b3f61cd351c`  |
| 2384   | Layout 1 | `7b3f61cd351c`  |
| 2378   | Layout 1 | `7b3f61cd351c`  |
| 2372   | Layout 1 | `7b3f61cd351c`  |
| 2358   | Layout 1 | `7b3f61cd351c`  |
| 2352   | Layout 1 | `7b3f61cd351c`  |
| 2347   | Layout 1 | `7b3f61cd351c`  |
| 2343   | Layout 1 | `7b3f61cd351c`  |
| 2335   | Layout 1 | `7b3f61cd351c`  |
| 2327   | Layout 1 | `7b3f61cd351c`  |
| 2324   | Layout 1 | `7b3f61cd351c`  |
| 2319   | Layout 1 | `7b3f61cd351c`  |
| 2313   | Layout 1 | `7b3f61cd351c`  |
| 2308   | Layout 1 | `7b3f61cd351c`  |
| 2302   | Layout 1 | `7b3f61cd351c`  |
| 2295   | Layout 1 | `7b3f61cd351c`  |
| 2290   | Layout 1 | `7b3f61cd351c`  |
| 2284   | Layout 1 | `7b3f61cd351c`  |
| 2276   | Layout 1 | `7b3f61cd351c`  |
| 2269   | Layout 1 | `7b3f61cd351c`  |
| 2259   | Layout 1 | `7b3f61cd351c`  |
| 2250   | Layout 1 | `7b3f61cd351c`  |
| 2243   | Layout 1 | `7b3f61cd351c`  |
| 2235   | Layout 1 | `7b3f61cd351c`  |
| 2229   | Layout 1 | `7b3f61cd351c`  |
| 2224   | Layout 1 | `7b3f61cd351c`  |
| 2218   | Layout 1 | `7b3f61cd351c`  |
| 2215   | Layout 1 | `7b3f61cd351c`  |
| 2207   | Layout 1 | `7b3f61cd351c`  |
| 2203   | Layout 1 | `7b3f61cd351c`  |
| 2196   | Layout 1 | `7b3f61cd351c`  |
| 2192   | Layout 1 | `7b3f61cd351c`  |
| 2189   | Layout 1 | `7b3f61cd351c`  |
| 2183   | Layout 1 | `7b3f61cd351c`  |
| 2179   | Layout 1 | `7b3f61cd351c`  |
| 2171   | Layout 1 | `7b3f61cd351c`  |
| 2163   | Layout 1 | `7b3f61cd351c`  |
| 2156   | Layout 1 | `7b3f61cd351c`  |
| 2151   | Layout 1 | `7b3f61cd351c`  |
| 2147   | Layout 1 | `7b3f61cd351c`  |
| 2142   | Layout 1 | `7b3f61cd351c`  |
| 2138   | Layout 1 | `7b3f61cd351c`  |
| 2134   | Layout 1 | `7b3f61cd351c`  |
| 2130   | Layout 1 | `7b3f61cd351c`  |
| 2122   | Layout 1 | `7b3f61cd351c`  |
| 2107   | Layout 1 | `7b3f61cd351c`  |
| 2098   | Layout 1 | `7b3f61cd351c`  |
| 2089   | Layout 1 | `7b3f61cd351c`  |
| 2081   | Layout 1 | `7b3f61cd351c`  |
| 2073   | Layout 1 | `7b3f61cd351c`  |
| 2067   | Layout 1 | `7b3f61cd351c`  |
| 2063   | Layout 1 | `7b3f61cd351c`  |
| 2059   | Layout 1 | `7b3f61cd351c`  |
| 2052   | Layout 1 | `7b3f61cd351c`  |
| 2044   | Layout 1 | `7b3f61cd351c`  |
| 2039   | Layout 1 | `7b3f61cd351c`  |
| 2032   | Layout 1 | `7b3f61cd351c`  |
| 2025   | Layout 1 | `7b3f61cd351c`  |
| 2011   | Layout 1 | `7b3f61cd351c`  |
| 2005   | Layout 1 | `7b3f61cd351c`  |
| 2000   | Layout 1 | `7b3f61cd351c`  |
| 1996   | Layout 1 | `7b3f61cd351c`  |
| 1991   | Layout 1 | `7b3f61cd351c`  |
| 1985   | Layout 1 | `7b3f61cd351c`  |
| 1980   | Layout 1 | `7b3f61cd351c`  |
| 1969   | Layout 1 | `7b3f61cd351c`  |
| 1964   | Layout 1 | `7b3f61cd351c`  |
| 1958   | Layout 1 | `7b3f61cd351c`  |
| 1950   | Layout 1 | `7b3f61cd351c`  |
| 1945   | Layout 1 | `7b3f61cd351c`  |
| 1937   | Layout 1 | `7b3f61cd351c`  |
| 1933   | Layout 1 | `7b3f61cd351c`  |
| 1927   | Layout 1 | `7b3f61cd351c`  |
| 1921   | Layout 1 | `7b3f61cd351c`  |
| 1914   | Layout 1 | `7b3f61cd351c`  |
| 1908   | Layout 1 | `7b3f61cd351c`  |
| 1897   | Layout 1 | `7b3f61cd351c`  |
| 1892   | Layout 1 | `7b3f61cd351c`  |
| 1886   | Layout 1 | `7b3f61cd351c`  |
| 1881   | Layout 1 | `7b3f61cd351c`  |
| 1871   | Layout 1 | `7b3f61cd351c`  |
| 1866   | Layout 1 | `7b3f61cd351c`  |
| 1862   | Layout 1 | `7b3f61cd351c`  |
| 1854   | Layout 1 | `7b3f61cd351c`  |
| 1846   | Layout 1 | `7b3f61cd351c`  |
| 1838   | Layout 1 | `7b3f61cd351c`  |
| 1832   | Layout 1 | `7b3f61cd351c`  |
| 1826   | Layout 1 | `7b3f61cd351c`  |
| 1822   | Layout 1 | `7b3f61cd351c`  |
| 1818   | Layout 1 | `7b3f61cd351c`  |
| 1804   | Layout 1 | `7b3f61cd351c`  |
| 1794   | Layout 1 | `7b3f61cd351c`  |
| 1790   | Layout 1 | `7b3f61cd351c`  |
| 1784   | Layout 1 | `7b3f61cd351c`  |
| 1774   | Layout 1 | `7b3f61cd351c`  |
| 1771   | Layout 1 | `7b3f61cd351c`  |
| 1762   | Layout 1 | `7b3f61cd351c`  |
| 1759   | Layout 1 | `7b3f61cd351c`  |
| 1754   | Layout 1 | `7b3f61cd351c`  |
| 1749   | Layout 1 | `7b3f61cd351c`  |
| 1743   | Layout 1 | `7b3f61cd351c`  |
| 1737   | Layout 1 | `7b3f61cd351c`  |
| 1731   | Layout 1 | `7b3f61cd351c`  |
| 1725   | Layout 1 | `7b3f61cd351c`  |
| 1717   | Layout 1 | `7b3f61cd351c`  |
| 1710   | Layout 1 | `7b3f61cd351c`  |
| 1704   | Layout 1 | `7b3f61cd351c`  |
| 1698   | Layout 1 | `7b3f61cd351c`  |
| 1690   | Layout 1 | `7b3f61cd351c`  |
| 1685   | Layout 1 | `7b3f61cd351c`  |
| 1680   | Layout 1 | `7b3f61cd351c`  |
| 1674   | Layout 1 | `7b3f61cd351c`  |
| 1668   | Layout 1 | `7b3f61cd351c`  |
| 1659   | Layout 1 | `7b3f61cd351c`  |
| 1649   | Layout 1 | `7b3f61cd351c`  |
| 1642   | Layout 1 | `7b3f61cd351c`  |
| 1636   | Layout 1 | `7b3f61cd351c`  |
| 1628   | Layout 1 | `7b3f61cd351c`  |
| 1622   | Layout 1 | `7b3f61cd351c`  |
| 1614   | Layout 1 | `7b3f61cd351c`  |
| 1608   | Layout 1 | `7b3f61cd351c`  |
| 1602   | Layout 1 | `7b3f61cd351c`  |
| 1598   | Layout 1 | `7b3f61cd351c`  |
| 1594   | Layout 1 | `7b3f61cd351c`  |
| 1590   | Layout 1 | `7b3f61cd351c`  |
| 1587   | Layout 1 | `7b3f61cd351c`  |
| 1584   | Layout 1 | `7b3f61cd351c`  |
| 1579   | Layout 1 | `7b3f61cd351c`  |
| 1572   | Layout 1 | `7b3f61cd351c`  |
| 1565   | Layout 1 | `7b3f61cd351c`  |
| 1559   | Layout 1 | `7b3f61cd351c`  |
| 1554   | Layout 1 | `7b3f61cd351c`  |
| 1547   | Layout 1 | `7b3f61cd351c`  |
| 1537   | Layout 1 | `7b3f61cd351c`  |
| 1529   | Layout 1 | `7b3f61cd351c`  |
| 1524   | Layout 1 | `7b3f61cd351c`  |
| 1519   | Layout 1 | `7b3f61cd351c`  |
| 1509   | Layout 1 | `7b3f61cd351c`  |
| 1506   | Layout 1 | `7b3f61cd351c`  |
| 1504   | Layout 1 | `7b3f61cd351c`  |
| 1500   | Layout 1 | `7b3f61cd351c`  |
| 1493   | Layout 1 | `7b3f61cd351c`  |
| 1489   | Layout 1 | `7b3f61cd351c`  |
| 1485   | Layout 1 | `7b3f61cd351c`  |
| 1481   | Layout 1 | `7b3f61cd351c`  |
| 1474   | Layout 1 | `7b3f61cd351c`  |
| 1466   | Layout 1 | `7b3f61cd351c`  |
| 1462   | Layout 1 | `7b3f61cd351c`  |
| 1459   | Layout 1 | `7b3f61cd351c`  |
| 1453   | Layout 1 | `7b3f61cd351c`  |
| 1450   | Layout 1 | `7b3f61cd351c`  |
| 1445   | Layout 1 | `7b3f61cd351c`  |
| 1439   | Layout 1 | `7b3f61cd351c`  |
| 1433   | Layout 1 | `7b3f61cd351c`  |
| 1430   | Layout 1 | `7b3f61cd351c`  |
| 1426   | Layout 1 | `7b3f61cd351c`  |
| 1421   | Layout 1 | `7b3f61cd351c`  |
| 1417   | Layout 1 | `7b3f61cd351c`  |
| 1416   | Layout 1 | `7b3f61cd351c`  |
| 1409   | Layout 1 | `7b3f61cd351c`  |
| 1405   | Layout 1 | `7b3f61cd351c`  |
| 1401   | Layout 1 | `7b3f61cd351c`  |
| 1396   | Layout 1 | `7b3f61cd351c`  |
| 1391   | Layout 1 | `7b3f61cd351c`  |
| 1390   | Layout 1 | `7b3f61cd351c`  |
| 1386   | Layout 1 | `7b3f61cd351c`  |
| 1381   | Layout 1 | `7b3f61cd351c`  |
| 1379   | Layout 1 | `7b3f61cd351c`  |
| 1372   | Layout 1 | `7b3f61cd351c`  |
| 1366   | Layout 1 | `7b3f61cd351c`  |
| 1364   | Layout 1 | `7b3f61cd351c`  |
| 1363   | Layout 1 | `7b3f61cd351c`  |
| 1360   | Layout 1 | `7b3f61cd351c`  |
| 1358   | Layout 1 | `7b3f61cd351c`  |
| 1355   | Layout 1 | `7b3f61cd351c`  |
| 1351   | Layout 1 | `7b3f61cd351c`  |
| 1348   | Layout 1 | `7b3f61cd351c`  |
| 1346   | Layout 1 | `7b3f61cd351c`  |
| 1341   | Layout 1 | `7b3f61cd351c`  |
| 1340   | Layout 1 | `7b3f61cd351c`  |
| 1338   | Layout 1 | `7b3f61cd351c`  |
| 1335   | Layout 1 | `7b3f61cd351c`  |
| 1333   | Layout 1 | `7b3f61cd351c`  |
| 1329   | Layout 1 | `7b3f61cd351c`  |
| 1327   | Layout 1 | `7b3f61cd351c`  |
| 1324   | Layout 1 | `7b3f61cd351c`  |
| 1321   | Layout 1 | `7b3f61cd351c`  |
| 1319   | Layout 1 | `7b3f61cd351c`  |
| 1318   | Layout 1 | `7b3f61cd351c`  |
| 1316   | Layout 1 | `7b3f61cd351c`  |
| 1313   | Layout 1 | `7b3f61cd351c`  |
| 1311   | Layout 1 | `7b3f61cd351c`  |
| 1309   | Layout 1 | `7b3f61cd351c`  |
| 1304   | Layout 1 | `7b3f61cd351c`  |
| 1292   | Layout 1 | `7b3f61cd351c`  |
| 1286   | Layout 1 | `7b3f61cd351c`  |
| 1280   | No file  | `7b3f61cd351c`  |
| 1276   | No file  | `7b3f61cd351c`  |
| 1267   | Layout 1 | `7b3f61cd351c`  |
| 1261   | Layout 1 | `7b3f61cd351c`  |
| 1256   | No file  | `7b3f61cd351c`  |
| 1250   | No file  | `7b3f61cd351c`  |
| 1246   | No file  | `7b3f61cd351c`  |
| 1239   | No file  | `7b3f61cd351c`  |
| 1230   | No file  | `7b3f61cd351c`  |
| 1226   | No file  | `7b3f61cd351c`  |
| 1220   | No file  | `7b3f61cd351c`  |
| 1217   | No file  | `7b3f61cd351c`  |
| 1211   | No file  | `7b3f61cd351c`  |
| 1210   | No file  | `7b3f61cd351c`  |
| 1208   | No file  | `7b3f61cd351c`  |
| 1203   | No file  | `7b3f61cd351c`  |
| 1197   | No file  | `7b3f61cd351c`  |
| 1194   | No file  | `7b3f61cd351c`  |
| 1192   | No file  | `7b3f61cd351c`  |
| 1187   | No file  | `7b3f61cd351c`  |
| 1183   | No file  | `7b3f61cd351c`  |
| 1177   | No file  | `7b3f61cd351c`  |
| 1173   | No file  | `7b3f61cd351c`  |
| 1167   | No file  | `7b3f61cd351c`  |
| 1164   | No file  | `7b3f61cd351c`  |
| 1156   | No file  | `7b3f61cd351c`  |
| 1149   | No file  | `7b3f61cd351c`  |
| 1144   | No file  | `7b3f61cd351c`  |
| 1137   | No file  | `7b3f61cd351c`  |
| 1132   | No file  | `7b3f61cd351c`  |
| 1127   | No file  | `7b3f61cd351c`  |
| 1122   | No file  | `7b3f61cd351c`  |
| 1118   | No file  | `7b3f61cd351c`  |
| 1114   | No file  | `7b3f61cd351c`  |
| 1109   | No file  | `7b3f61cd351c`  |
| 1102   | No file  | `7b3f61cd351c`  |
| 1096   | No file  | `7b3f61cd351c`  |
| 1088   | No file  | `7b3f61cd351c`  |
| 1081   | No file  | `7b3f61cd351c`  |
| 1076   | No file  | `7b3f61cd351c`  |
| 1069   | No file  | `7b3f61cd351c`  |
| 1064   | No file  | `7b3f61cd351c`  |
| 1058   | No file  | `7b3f61cd351c`  |
| 1051   | No file  | `7b3f61cd351c`  |
| 1044   | No file  | `7b3f61cd351c`  |
| 1036   | No file  | `7b3f61cd351c`  |
| 1026   | No file  | `7b3f61cd351c`  |
| 1016   | No file  | `7b3f61cd351c`  |
| 1009   | No file  | `7b3f61cd351c`  |
| 1005   | No file  | `7b3f61cd351c`  |
| 1000   | No file  | `7b3f61cd351c`  |
| 998    | No file  | `7b3f61cd351c`  |
| 990    | No file  | `7b3f61cd351c`  |
| 979    | No file  | `7b3f61cd351c`  |
| 972    | No file  | `7b3f61cd351c`  |
| 963    | No file  | `7b3f61cd351c`  |
| 955    | No file  | `7b3f61cd351c`  |
| 946    | No file  | `7b3f61cd351c`  |
| 938    | No file  | `7b3f61cd351c`  |
| 927    | No file  | `7b3f61cd351c`  |
| 911    | No file  | `7b3f61cd351c`  |
| 904    | No file  | `7b3f61cd351c`  |
| 899    | No file  | `7b3f61cd351c`  |
| 894    | No file  | `7b3f61cd351c`  |
| 885    | No file  | `7b3f61cd351c`  |
| 879    | No file  | `7b3f61cd351c`  |
| 872    | No file  | `7b3f61cd351c`  |
| 864    | No file  | `7b3f61cd351c`  |
| 855    | No file  | `7b3f61cd351c`  |
| 853    | No file  | `7b3f61cd351c`  |
| 845    | No file  | `7b3f61cd351c`  |
| 837    | No file  | `7b3f61cd351c`  |
| 829    | No file  | `7b3f61cd351c`  |
| 822    | No file  | `7b3f61cd351c`  |
| 814    | No file  | `7b3f61cd351c`  |
| 805    | No file  | `7b3f61cd351c`  |
| 794    | No file  | `7b3f61cd351c`  |
| 787    | No file  | `7b3f61cd351c`  |
| 780    | No file  | `7b3f61cd351c`  |
| 771    | No file  | `7b3f61cd351c`  |
| 760    | No file  | `7b3f61cd351c`  |
| 748    | No file  | `7b3f61cd351c`  |
| 741    | No file  | `7b3f61cd351c`  |
| 736    | No file  | `7b3f61cd351c`  |
| 731    | No file  | `7b3f61cd351c`  |
| 723    | No file  | `7b3f61cd351c`  |
| 711    | No file  | `7b3f61cd351c`  |
| 707    | No file  | `7b3f61cd351c`  |
| 697    | No file  | `7b3f61cd351c`  |
| 689    | No file  | `7b3f61cd351c`  |
| 683    | No file  | `7b3f61cd351c`  |
| 678    | No file  | `7b3f61cd351c`  |
| 670    | No file  | `7b3f61cd351c`  |
| 661    | No file  | `7b3f61cd351c`  |
| 656    | No file  | `7b3f61cd351c`  |
| 652    | No file  | `7b3f61cd351c`  |
| 643    | No file  | `7b3f61cd351c`  |
| 637    | No file  | `7b3f61cd351c`  |
| 630    | No file  | `7b3f61cd351c`  |
| 627    | No file  | `7b3f61cd351c`  |
| 621    | No file  | `7b3f61cd351c`  |
| 617    | No file  | `7b3f61cd351c`  |
| 615    | No file  | `7b3f61cd351c`  |
| 606    | No file  | `7b3f61cd351c`  |
| 599    | No file  | `7b3f61cd351c`  |
| 592    | No file  | `7b3f61cd351c`  |
| 586    | No file  | `7b3f61cd351c`  |
| 577    | No file  | `7b3f61cd351c`  |
| 569    | No file  | `7b3f61cd351c`  |
| 561    | No file  | `7b3f61cd351c`  |
| 554    | No file  | `7b3f61cd351c`  |
| 542    | No file  | `7b3f61cd351c`  |
| 532    | No file  | `7b3f61cd351c`  |
| 531    | No file  | `7b3f61cd351c`  |
| 526    | No file  | `7b3f61cd351c`  |
| 521    | No file  | `7b3f61cd351c`  |
| 517    | No file  | `7b3f61cd351c`  |
| 510    | No file  | `7b3f61cd351c`  |
| 508    | No file  | `7b3f61cd351c`  |
| 504    | No file  | `7b3f61cd351c`  |
| 497    | No file  | `7b3f61cd351c`  |
| 491    | No file  | `7b3f61cd351c`  |
| 485    | No file  | `7b3f61cd351c`  |
| 478    | No file  | `7b3f61cd351c`  |
| 472    | No file  | `7b3f61cd351c`  |
| 466    | No file  | `7b3f61cd351c`  |
| 457    | No file  | `7b3f61cd351c`  |
| 452    | No file  | `7b3f61cd351c`  |
| 449    | No file  | `7b3f61cd351c`  |
| 435    | No file  | `7b3f61cd351c`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                                                     |
| ---------------------- | -------- | ------------------------------------------------------------------------ |
| `petpcroomoffset.dbss` | Optional | `pet_id -> (offset, size)` of every row; the parser walks the main file without it |
| `petequipskill.bss`    | Optional | `equip_skill_id -> skill_no`, for the skill names (LOC type 10)          |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `pet_id`, a character key, to a u32.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

The rows fill the file exactly: 4 + 10 x 16 = 164 bytes on client 3561.

### Row (16 bytes)

| Offset  | Type | Field            | Notes                                                                        |
| ------- | ---- | ---------------- | ---------------------------------------------------------------------------- |
| `+0x00` | u32  | pet_id           | Row key; the `pet_id` of a [`pet.dbss`](pet_dbss.md) record                  |
| `+0x04` | u32  | equip_skill_id_0 | Section 1 `equip_skill_id` of [`petequipskill.bss`](../bss/petequipskill_bss.md)    |
| `+0x08` | u32  | equip_skill_id_1 | Section 1 `equip_skill_id` of `petequipskill.bss`                            |
| `+0x0C` | u32  | equip_skill_id_2 | Section 1 `equip_skill_id` of `petequipskill.bss`                            |

The rows have no padding: the version 1784 server loader fills a 24-byte
entry with the key at `+0x00` and the three skill ids at `+0x04`, `+0x08`
and `+0x0C`, and the file packs those members back to back.

### `petpcroomoffset.dbss`

Bare offset table into `petpcroom.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                               |
| ------- | ----------------- | ----- | ----------------------------------- |
| `+0x00` | u32               | count | Equals the `petpcroom.dbss` count   |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                      |

### Offset Row (12 bytes)

| Offset  | Type | Field  | Notes                                                                 |
| ------- | ---- | ------ | --------------------------------------------------------------------- |
| `+0x00` | u32  | pet_id | Key of the row it points at                                           |
| `+0x04` | u32  | offset | Absolute byte offset of the row in `petpcroom.dbss`, at its `pet_id`  |
| `+0x08` | u32  | size   | The whole row: always `16` |

Both files list the keys in the same order: 55663 first, then 55672 down
to 55664. The offset points at the row's own key, as in
[`petdetectposition.dbss`](petdetectposition_dbss.md).

## Layout 1

`pet_id` is a u16, and `size` in the offset file is `14`.

### Row (14 bytes)

| Offset  | Type | Field            | Notes                                                                        |
| ------- | ---- | ---------------- | ---------------------------------------------------------------------------- |
| `+0x00` | u16  | pet_id | |
| `+0x02` | u32  | equip_skill_id_0 | |
| `+0x06` | u32  | equip_skill_id_1 | |
| `+0x0A` | u32  | equip_skill_id_2 | |

### Offset Row (10 bytes)

| Offset  | Type | Field  | Notes                                                                 |
| ------- | ---- | ------ | --------------------------------------------------------------------- |
| `+0x00` | u16  | pet_id | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## PC Room Pets

On client 3474 the ten rows key the pets `55663` to `55672`, one each of
ten species (Puppy, Red Panda, Panda, Polar Bear, Desert Fox, Young
Griffon, Newborn Crimson Dragon, Hawk, Hedgehog, Cat), all `tier` `3` and
all with `pc_room_type` `1` in `pet.dbss`. `pet.dbss` sets `pc_room_type`
on ten more pets, `56572` to `56581` (`tier` `4`, the same ten species),
which have no row here; they are not in the client 1784 `Pet_Table` sheet.

Every row has `equip_skill_id_0` `4` (Combat EXP +5%). `equip_skill_id_1`
is `41` (Skill EXP +5%), `38` (Life EXP +5%), `39` (Weight Limit +50 LT)
or `13` (Death Penalty Resistance +4%), and `equip_skill_id_2` one of
`9`, `10`, `11`, `13`, `40`, `41`, `42`. The names are the LOC type 10
names of the catalog's `skill_no` (client 3474).

## Field Names

The `Pet_PcRoom_Table` sheet of the version 1784 server datasheets has the
columns `CharacterKey`, `Skillindex_0`, `Skillindex_1` and `Skillindex_2`,
and its 10 rows match the file on all 10 keys and all three skill columns
(clients 1784 and 3474). The developer workbook
(`datasheet_petdatatable.xlsm`) adds note columns: `#CharName` names each
pet with a `_PC방` (PC room) suffix (`반려동물_황백 악동개_T4_PC방` for `55663`), and
`#SkillName_0` to `#SkillName_2` name each skill index with the skill
Section 1 of `petequipskill.bss` holds at that `equip_skill_id` (`전투 경험치
+5%`, combat EXP +5%, for `4`; `행운 1단계`, luck level 1, for `9`).
`CharacterKey` is the `pet.dbss` key, named `pet_id` there.

The decompiled version 1784 server code names the type
`gc::PetPcRoomStaticStatus`, held in a `BinaryUnorderedMap` keyed by
`KeyType<unsigned short>`, with the manager `PetPcRoomStaticStatusManager`. Its
sheet loader reads `CharacterKey` with `ReadCellInt` and keeps the low u16 at
`+0x00`, then formats `Skillindex_%#` for indexes 0 to 2 and reads each with
`ReadCellInt` into a 4-byte slot at `+0x04`, `+0x08` and `+0x0C`. Each slot
starts at `43` (`0x2B`) before the read, one past the last Section 1
`equip_skill_id`. The 2016 client's debug symbols and the version 519 server
emulator's tables have no PC room pet type.

## Notes

- Clients 1485, 1784, 2107, 2519, 3002, 3251 and 3474 have the same 144-byte
  file and 104-byte offset file, byte for byte. Clients 794 and 1230 have
  neither file. A private server's own compiled `petpcroom.dbss` and
  `petpcroomoffset.dbss` (client 1784) are the same bytes as the client
  files.
- `pet.dbss` gives all 20 PC room pets `acquire_type_id` `0`, the same
  roll group as 344 other pets (client 3474), so the roll tables in
  [`petequipskillaquire.dbss`](petequipskillaquire_dbss.md) do not single
  them out.
- The client Lua of the pet list (`panel_window_petlist_all`) shows the
  PC room parts only in a premium PC room with the content group
  `_ContentsGroup_PcRoomPet`: it adds `ToClient_getPetUseMaxCountPcRoom()`
  to the summon limit, filters pets by `getPetStaticStatus():isOnlyPcRoom()`
  and registers the pets with `ToClient_requestPetForPcRoomRegister()`. No
  client Lua reads the skill indexes.
- The NA/EU LOC (client 3474) has no PC room pet text; the pet names in the
  PC Room Pets section are the LOC type 6 names of the pet keys.

## Open Questions

### How the Server Applies the Three Skills

The rows give each PC room pet three fixed equip skills, while other pets
roll theirs from `petequipskillaquire.dbss`. Whether the server gives the
three skills in place of a roll or on top of it, and why the second set of
PC room pets (`56572` to `56581`) has no row, cannot be read from the
client data.
