# `fairyequipskillaquire.dbss` Format

## Purpose

Defines the skill roll table used when a fairy's skills are changed. Each record is one fairy grade and holds a weight for every skill in [fairyequipskill.bss](../bss/fairyequipskill_bss.md), expressed in parts-per-million. A weight of `0` means that grade cannot roll that skill.

This is the data behind the "% chance to obtain the new skill" the game shows on the Change Skill window.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes | Records         | Row bytes |
| ------ | -------------- | ---------------------------------- | ----- | --------------- | --------- |
| 2      | 1346 and later | `fairyequipskillaquire.dbss`       | 708   | 4 Record        | 176       |
| 2      | 1346 and later | `fairyequipskillaquireoffset.dbss` | 44    | 4 Offset Record | 10        |
| 1      | 1261 to 1341   | `fairyequipskillaquire.dbss`       | 700   | 4 Record        | 174       |
| 1      | 1261 to 1341   | `fairyequipskillaquireoffset.dbss` | 44    | 4 Offset Record | 10        |

| Layout | File                               | Known          | Unknown    |
| ------ | ---------------------------------- | -------------- | ---------- |
| 2      | `fairyequipskillaquire.dbss`       | 708 B (100.0%) | 0 B (0.0%) |
| 2      | `fairyequipskillaquireoffset.dbss` | 44 B (100.0%)  | 0 B (0.0%) |
| 1      | `fairyequipskillaquire.dbss`       | 700 B (100.0%) | 0 B (0.0%) |
| 1      | `fairyequipskillaquireoffset.dbss` | 44 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `1f54865c6f28`  |
| 3561   | Layout 2 | `1f54865c6f28`  |
| 3537   | Layout 2 | `1f54865c6f28`  |
| 3483   | Layout 2 | `1f54865c6f28`  |
| 3482   | Layout 2 | `1f54865c6f28`  |
| 3474   | Layout 2 | `1f54865c6f28`  |
| 3473   | Layout 2 | `1f54865c6f28`  |
| 3464   | Layout 2 | `1f54865c6f28`  |
| 3458   | Layout 2 | `1f54865c6f28`  |
| 3454   | Layout 2 | `1f54865c6f28`  |
| 3444   | Layout 2 | `1f54865c6f28`  |
| 3435   | Layout 2 | `1f54865c6f28`  |
| 3426   | Layout 2 | `1f54865c6f28`  |
| 3418   | Layout 2 | `1f54865c6f28`  |
| 3412   | Layout 2 | `1f54865c6f28`  |
| 3402   | Layout 2 | `1f54865c6f28`  |
| 3396   | Layout 2 | `1f54865c6f28`  |
| 3387   | Layout 2 | `1f54865c6f28`  |
| 3381   | Layout 2 | `1f54865c6f28`  |
| 3373   | Layout 2 | `1f54865c6f28`  |
| 3364   | Layout 2 | `1f54865c6f28`  |
| 3356   | Layout 2 | `1f54865c6f28`  |
| 3349   | Layout 2 | `1f54865c6f28`  |
| 3342   | Layout 2 | `1f54865c6f28`  |
| 3335   | Layout 2 | `1f54865c6f28`  |
| 3326   | Layout 2 | `1f54865c6f28`  |
| 3321   | Layout 2 | `1f54865c6f28`  |
| 3314   | Layout 2 | `1f54865c6f28`  |
| 3303   | Layout 2 | `1f54865c6f28`  |
| 3302   | Layout 2 | `1f54865c6f28`  |
| 3293   | Layout 2 | `1f54865c6f28`  |
| 3283   | Layout 2 | `1f54865c6f28`  |
| 3275   | Layout 2 | `1f54865c6f28`  |
| 3267   | Layout 2 | `1f54865c6f28`  |
| 3258   | Layout 2 | `1f54865c6f28`  |
| 3251   | Layout 2 | `1f54865c6f28`  |
| 3242   | Layout 2 | `1f54865c6f28`  |
| 3235   | Layout 2 | `1f54865c6f28`  |
| 3229   | Layout 2 | `1f54865c6f28`  |
| 3212   | Layout 2 | `1f54865c6f28`  |
| 3203   | Layout 2 | `1f54865c6f28`  |
| 3193   | Layout 2 | `1f54865c6f28`  |
| 3186   | Layout 2 | `1f54865c6f28`  |
| 3177   | Layout 2 | `1f54865c6f28`  |
| 3169   | Layout 2 | `1f54865c6f28`  |
| 3158   | Layout 2 | `1f54865c6f28`  |
| 3151   | Layout 2 | `1f54865c6f28`  |
| 3144   | Layout 2 | `1f54865c6f28`  |
| 3133   | Layout 2 | `1f54865c6f28`  |
| 3125   | Layout 2 | `1f54865c6f28`  |
| 3118   | Layout 2 | `1f54865c6f28`  |
| 3111   | Layout 2 | `1f54865c6f28`  |
| 3103   | Layout 2 | `1f54865c6f28`  |
| 3095   | Layout 2 | `1f54865c6f28`  |
| 3086   | Layout 2 | `1f54865c6f28`  |
| 3072   | Layout 2 | `1f54865c6f28`  |
| 3062   | Layout 2 | `1f54865c6f28`  |
| 3052   | Layout 2 | `1f54865c6f28`  |
| 3045   | Layout 2 | `1f54865c6f28`  |
| 3037   | Layout 2 | `1f54865c6f28`  |
| 3030   | Layout 2 | `1f54865c6f28`  |
| 3021   | Layout 2 | `1f54865c6f28`  |
| 3012   | Layout 2 | `1f54865c6f28`  |
| 3002   | Layout 2 | `1f54865c6f28`  |
| 2995   | Layout 2 | `1f54865c6f28`  |
| 2987   | Layout 2 | `1f54865c6f28`  |
| 2978   | Layout 2 | `1f54865c6f28`  |
| 2970   | Layout 2 | `1f54865c6f28`  |
| 2959   | Layout 2 | `1f54865c6f28`  |
| 2951   | Layout 2 | `1f54865c6f28`  |
| 2942   | Layout 2 | `1f54865c6f28`  |
| 2935   | Layout 2 | `1f54865c6f28`  |
| 2932   | Layout 2 | `1f54865c6f28`  |
| 2923   | Layout 2 | `1f54865c6f28`  |
| 2919   | Layout 2 | `1f54865c6f28`  |
| 2907   | Layout 2 | `1f54865c6f28`  |
| 2900   | Layout 2 | `1f54865c6f28`  |
| 2891   | Layout 2 | `1f54865c6f28`  |
| 2882   | Layout 2 | `1f54865c6f28`  |
| 2872   | Layout 2 | `1f54865c6f28`  |
| 2863   | Layout 2 | `1f54865c6f28`  |
| 2855   | Layout 2 | `1f54865c6f28`  |
| 2849   | Layout 2 | `1f54865c6f28`  |
| 2844   | Layout 2 | `1f54865c6f28`  |
| 2834   | Layout 2 | `1f54865c6f28`  |
| 2825   | Layout 2 | `1f54865c6f28`  |
| 2819   | Layout 2 | `1f54865c6f28`  |
| 2811   | Layout 2 | `1f54865c6f28`  |
| 2803   | Layout 2 | `1f54865c6f28`  |
| 2794   | Layout 2 | `1f54865c6f28`  |
| 2783   | Layout 2 | `1f54865c6f28`  |
| 2774   | Layout 2 | `1f54865c6f28`  |
| 2765   | Layout 2 | `1f54865c6f28`  |
| 2756   | Layout 2 | `1f54865c6f28`  |
| 2750   | Layout 2 | `1f54865c6f28`  |
| 2743   | Layout 2 | `1f54865c6f28`  |
| 2736   | Layout 2 | `1f54865c6f28`  |
| 2726   | Layout 2 | `1f54865c6f28`  |
| 2717   | Layout 2 | `1f54865c6f28`  |
| 2709   | Layout 2 | `1f54865c6f28`  |
| 2703   | Layout 2 | `1f54865c6f28`  |
| 2695   | Layout 2 | `1f54865c6f28`  |
| 2684   | Layout 2 | `1f54865c6f28`  |
| 2672   | Layout 2 | `1f54865c6f28`  |
| 2665   | Layout 2 | `1f54865c6f28`  |
| 2657   | Layout 2 | `1f54865c6f28`  |
| 2649   | Layout 2 | `1f54865c6f28`  |
| 2644   | Layout 2 | `1f54865c6f28`  |
| 2637   | Layout 2 | `1f54865c6f28`  |
| 2629   | Layout 2 | `1f54865c6f28`  |
| 2619   | Layout 2 | `1f54865c6f28`  |
| 2612   | Layout 2 | `1f54865c6f28`  |
| 2606   | Layout 2 | `1f54865c6f28`  |
| 2602   | Layout 2 | `1f54865c6f28`  |
| 2601   | Layout 2 | `1f54865c6f28`  |
| 2592   | Layout 2 | `1f54865c6f28`  |
| 2583   | Layout 2 | `1f54865c6f28`  |
| 2575   | Layout 2 | `1f54865c6f28`  |
| 2567   | Layout 2 | `1f54865c6f28`  |
| 2560   | Layout 2 | `1f54865c6f28`  |
| 2553   | Layout 2 | `1f54865c6f28`  |
| 2545   | Layout 2 | `1f54865c6f28`  |
| 2538   | Layout 2 | `1f54865c6f28`  |
| 2529   | Layout 2 | `1f54865c6f28`  |
| 2519   | Layout 2 | `1f54865c6f28`  |
| 2513   | Layout 2 | `1f54865c6f28`  |
| 2510   | Layout 2 | `1f54865c6f28`  |
| 2507   | Layout 2 | `1f54865c6f28`  |
| 2503   | Layout 2 | `1f54865c6f28`  |
| 2498   | Layout 2 | `1f54865c6f28`  |
| 2492   | Layout 2 | `1f54865c6f28`  |
| 2487   | Layout 2 | `1f54865c6f28`  |
| 2480   | Layout 2 | `1f54865c6f28`  |
| 2474   | Layout 2 | `1f54865c6f28`  |
| 2468   | Layout 2 | `1f54865c6f28`  |
| 2460   | Layout 2 | `1f54865c6f28`  |
| 2453   | Layout 2 | `1f54865c6f28`  |
| 2444   | Layout 2 | `1f54865c6f28`  |
| 2438   | Layout 2 | `1f54865c6f28`  |
| 2434   | Layout 2 | `1f54865c6f28`  |
| 2429   | Layout 2 | `1f54865c6f28`  |
| 2421   | Layout 2 | `1f54865c6f28`  |
| 2414   | Layout 2 | `1f54865c6f28`  |
| 2407   | Layout 2 | `1f54865c6f28`  |
| 2401   | Layout 2 | `1f54865c6f28`  |
| 2397   | Layout 2 | `1f54865c6f28`  |
| 2393   | Layout 2 | `1f54865c6f28`  |
| 2384   | Layout 2 | `1f54865c6f28`  |
| 2378   | Layout 2 | `1f54865c6f28`  |
| 2372   | Layout 2 | `1f54865c6f28`  |
| 2358   | Layout 2 | `1f54865c6f28`  |
| 2352   | Layout 2 | `1f54865c6f28`  |
| 2347   | Layout 2 | `1f54865c6f28`  |
| 2343   | Layout 2 | `1f54865c6f28`  |
| 2335   | Layout 2 | `1f54865c6f28`  |
| 2327   | Layout 2 | `1f54865c6f28`  |
| 2324   | Layout 2 | `1f54865c6f28`  |
| 2319   | Layout 2 | `1f54865c6f28`  |
| 2313   | Layout 2 | `1f54865c6f28`  |
| 2308   | Layout 2 | `1f54865c6f28`  |
| 2302   | Layout 2 | `1f54865c6f28`  |
| 2295   | Layout 2 | `1f54865c6f28`  |
| 2290   | Layout 2 | `1f54865c6f28`  |
| 2284   | Layout 2 | `1f54865c6f28`  |
| 2276   | Layout 2 | `1f54865c6f28`  |
| 2269   | Layout 2 | `1f54865c6f28`  |
| 2259   | Layout 2 | `1f54865c6f28`  |
| 2250   | Layout 2 | `1f54865c6f28`  |
| 2243   | Layout 2 | `1f54865c6f28`  |
| 2235   | Layout 2 | `1f54865c6f28`  |
| 2229   | Layout 2 | `1f54865c6f28`  |
| 2224   | Layout 2 | `1f54865c6f28`  |
| 2218   | Layout 2 | `1f54865c6f28`  |
| 2215   | Layout 2 | `1f54865c6f28`  |
| 2207   | Layout 2 | `1f54865c6f28`  |
| 2203   | Layout 2 | `1f54865c6f28`  |
| 2196   | Layout 2 | `1f54865c6f28`  |
| 2192   | Layout 2 | `1f54865c6f28`  |
| 2189   | Layout 2 | `1f54865c6f28`  |
| 2183   | Layout 2 | `1f54865c6f28`  |
| 2179   | Layout 2 | `1f54865c6f28`  |
| 2171   | Layout 2 | `1f54865c6f28`  |
| 2163   | Layout 2 | `1f54865c6f28`  |
| 2156   | Layout 2 | `1f54865c6f28`  |
| 2151   | Layout 2 | `1f54865c6f28`  |
| 2147   | Layout 2 | `1f54865c6f28`  |
| 2142   | Layout 2 | `1f54865c6f28`  |
| 2138   | Layout 2 | `1f54865c6f28`  |
| 2134   | Layout 2 | `1f54865c6f28`  |
| 2130   | Layout 2 | `1f54865c6f28`  |
| 2122   | Layout 2 | `1f54865c6f28`  |
| 2107   | Layout 2 | `1f54865c6f28`  |
| 2098   | Layout 2 | `1f54865c6f28`  |
| 2089   | Layout 2 | `1f54865c6f28`  |
| 2081   | Layout 2 | `1f54865c6f28`  |
| 2073   | Layout 2 | `1f54865c6f28`  |
| 2067   | Layout 2 | `1f54865c6f28`  |
| 2063   | Layout 2 | `1f54865c6f28`  |
| 2059   | Layout 2 | `1f54865c6f28`  |
| 2052   | Layout 2 | `1f54865c6f28`  |
| 2044   | Layout 2 | `1f54865c6f28`  |
| 2039   | Layout 2 | `1f54865c6f28`  |
| 2032   | Layout 2 | `1f54865c6f28`  |
| 2025   | Layout 2 | `1f54865c6f28`  |
| 2011   | Layout 2 | `1f54865c6f28`  |
| 2005   | Layout 2 | `1f54865c6f28`  |
| 2000   | Layout 2 | `1f54865c6f28`  |
| 1996   | Layout 2 | `1f54865c6f28`  |
| 1991   | Layout 2 | `1f54865c6f28`  |
| 1985   | Layout 2 | `1f54865c6f28`  |
| 1980   | Layout 2 | `1f54865c6f28`  |
| 1969   | Layout 2 | `1f54865c6f28`  |
| 1964   | Layout 2 | `1f54865c6f28`  |
| 1958   | Layout 2 | `1f54865c6f28`  |
| 1950   | Layout 2 | `1f54865c6f28`  |
| 1945   | Layout 2 | `1f54865c6f28`  |
| 1937   | Layout 2 | `1f54865c6f28`  |
| 1933   | Layout 2 | `1f54865c6f28`  |
| 1927   | Layout 2 | `1f54865c6f28`  |
| 1921   | Layout 2 | `1f54865c6f28`  |
| 1914   | Layout 2 | `1f54865c6f28`  |
| 1908   | Layout 2 | `1f54865c6f28`  |
| 1897   | Layout 2 | `1f54865c6f28`  |
| 1892   | Layout 2 | `1f54865c6f28`  |
| 1886   | Layout 2 | `1f54865c6f28`  |
| 1881   | Layout 2 | `1f54865c6f28`  |
| 1871   | Layout 2 | `1f54865c6f28`  |
| 1866   | Layout 2 | `1f54865c6f28`  |
| 1862   | Layout 2 | `1f54865c6f28`  |
| 1854   | Layout 2 | `1f54865c6f28`  |
| 1846   | Layout 2 | `1f54865c6f28`  |
| 1838   | Layout 2 | `1f54865c6f28`  |
| 1832   | Layout 2 | `1f54865c6f28`  |
| 1826   | Layout 2 | `1f54865c6f28`  |
| 1822   | Layout 2 | `1f54865c6f28`  |
| 1818   | Layout 2 | `1f54865c6f28`  |
| 1804   | Layout 2 | `1f54865c6f28`  |
| 1794   | Layout 2 | `1f54865c6f28`  |
| 1790   | Layout 2 | `1f54865c6f28`  |
| 1784   | Layout 2 | `1f54865c6f28`  |
| 1774   | Layout 2 | `1f54865c6f28`  |
| 1771   | Layout 2 | `1f54865c6f28`  |
| 1762   | Layout 2 | `1f54865c6f28`  |
| 1759   | Layout 2 | `1f54865c6f28`  |
| 1754   | Layout 2 | `1f54865c6f28`  |
| 1749   | Layout 2 | `1f54865c6f28`  |
| 1743   | Layout 2 | `1f54865c6f28`  |
| 1737   | Layout 2 | `1f54865c6f28`  |
| 1731   | Layout 2 | `1f54865c6f28`  |
| 1725   | Layout 2 | `1f54865c6f28`  |
| 1717   | Layout 2 | `1f54865c6f28`  |
| 1710   | Layout 2 | `1f54865c6f28`  |
| 1704   | Layout 2 | `1f54865c6f28`  |
| 1698   | Layout 2 | `1f54865c6f28`  |
| 1690   | Layout 2 | `1f54865c6f28`  |
| 1685   | Layout 2 | `1f54865c6f28`  |
| 1680   | Layout 2 | `1f54865c6f28`  |
| 1674   | Layout 2 | `1f54865c6f28`  |
| 1668   | Layout 2 | `1f54865c6f28`  |
| 1659   | Layout 2 | `1f54865c6f28`  |
| 1649   | Layout 2 | `1f54865c6f28`  |
| 1642   | Layout 2 | `1f54865c6f28`  |
| 1636   | Layout 2 | `1f54865c6f28`  |
| 1628   | Layout 2 | `1f54865c6f28`  |
| 1622   | Layout 2 | `1f54865c6f28`  |
| 1614   | Layout 2 | `1f54865c6f28`  |
| 1608   | Layout 2 | `1f54865c6f28`  |
| 1602   | Layout 2 | `1f54865c6f28`  |
| 1598   | Layout 2 | `1f54865c6f28`  |
| 1594   | Layout 2 | `1f54865c6f28`  |
| 1590   | Layout 2 | `1f54865c6f28`  |
| 1587   | Layout 2 | `1f54865c6f28`  |
| 1584   | Layout 2 | `1f54865c6f28`  |
| 1579   | Layout 2 | `1f54865c6f28`  |
| 1572   | Layout 2 | `1f54865c6f28`  |
| 1565   | Layout 2 | `1f54865c6f28`  |
| 1559   | Layout 2 | `1f54865c6f28`  |
| 1554   | Layout 2 | `1f54865c6f28`  |
| 1547   | Layout 2 | `1f54865c6f28`  |
| 1537   | Layout 2 | `1f54865c6f28`  |
| 1529   | Layout 2 | `1f54865c6f28`  |
| 1524   | Layout 2 | `1f54865c6f28`  |
| 1519   | Layout 2 | `1f54865c6f28`  |
| 1509   | Layout 2 | `1f54865c6f28`  |
| 1506   | Layout 2 | `1f54865c6f28`  |
| 1504   | Layout 2 | `1f54865c6f28`  |
| 1500   | Layout 2 | `1f54865c6f28`  |
| 1493   | Layout 2 | `1f54865c6f28`  |
| 1489   | Layout 2 | `1f54865c6f28`  |
| 1485   | Layout 2 | `1f54865c6f28`  |
| 1481   | Layout 2 | `1f54865c6f28`  |
| 1474   | Layout 2 | `1f54865c6f28`  |
| 1466   | Layout 2 | `1f54865c6f28`  |
| 1462   | Layout 2 | `1f54865c6f28`  |
| 1459   | Layout 2 | `1f54865c6f28`  |
| 1453   | Layout 2 | `1f54865c6f28`  |
| 1450   | Layout 2 | `1f54865c6f28`  |
| 1445   | Layout 2 | `1f54865c6f28`  |
| 1439   | Layout 2 | `1f54865c6f28`  |
| 1433   | Layout 2 | `1f54865c6f28`  |
| 1430   | Layout 2 | `1f54865c6f28`  |
| 1426   | Layout 2 | `1f54865c6f28`  |
| 1421   | Layout 2 | `1f54865c6f28`  |
| 1417   | Layout 2 | `1f54865c6f28`  |
| 1416   | Layout 2 | `1f54865c6f28`  |
| 1409   | Layout 2 | `1f54865c6f28`  |
| 1405   | Layout 2 | `1f54865c6f28`  |
| 1401   | Layout 2 | `1f54865c6f28`  |
| 1396   | Layout 2 | `1f54865c6f28`  |
| 1391   | Layout 2 | `1f54865c6f28`  |
| 1390   | Layout 2 | `1f54865c6f28`  |
| 1386   | Layout 2 | `1f54865c6f28`  |
| 1381   | Layout 2 | `1f54865c6f28`  |
| 1379   | Layout 2 | `1f54865c6f28`  |
| 1372   | Layout 2 | `1f54865c6f28`  |
| 1366   | Layout 2 | `1f54865c6f28`  |
| 1364   | Layout 2 | `1f54865c6f28`  |
| 1363   | Layout 2 | `1f54865c6f28`  |
| 1360   | Layout 2 | `1f54865c6f28`  |
| 1358   | Layout 2 | `1f54865c6f28`  |
| 1355   | Layout 2 | `1f54865c6f28`  |
| 1351   | Layout 2 | `1f54865c6f28`  |
| 1348   | Layout 2 | `1f54865c6f28`  |
| 1346   | Layout 2 | `1f54865c6f28`  |
| 1341   | Layout 1 | `1f54865c6f28`  |
| 1340   | Layout 1 | `1f54865c6f28`  |
| 1338   | Layout 1 | `1f54865c6f28`  |
| 1335   | Layout 1 | `1f54865c6f28`  |
| 1333   | Layout 1 | `1f54865c6f28`  |
| 1329   | Layout 1 | `1f54865c6f28`  |
| 1327   | Layout 1 | `1f54865c6f28`  |
| 1324   | Layout 1 | `1f54865c6f28`  |
| 1321   | Layout 1 | `1f54865c6f28`  |
| 1319   | Layout 1 | `1f54865c6f28`  |
| 1318   | Layout 1 | `1f54865c6f28`  |
| 1316   | Layout 1 | `1f54865c6f28`  |
| 1313   | Layout 1 | `1f54865c6f28`  |
| 1311   | Layout 1 | `1f54865c6f28`  |
| 1309   | Layout 1 | `1f54865c6f28`  |
| 1304   | Layout 1 | `1f54865c6f28`  |
| 1292   | Layout 1 | `1f54865c6f28`  |
| 1286   | Layout 1 | `1f54865c6f28`  |
| 1280   | No file  | `1f54865c6f28`  |
| 1276   | No file  | `1f54865c6f28`  |
| 1267   | Layout 1 | `1f54865c6f28`  |
| 1261   | Layout 1 | `1f54865c6f28`  |
| 1256   | No file  | `1f54865c6f28`  |
| 1250   | No file  | `1f54865c6f28`  |
| 1246   | No file  | `1f54865c6f28`  |
| 1239   | No file  | `1f54865c6f28`  |
| 1230   | No file  | `1f54865c6f28`  |
| 1226   | No file  | `1f54865c6f28`  |
| 1220   | No file  | `1f54865c6f28`  |
| 1217   | No file  | `1f54865c6f28`  |
| 1211   | No file  | `1f54865c6f28`  |
| 1210   | No file  | `1f54865c6f28`  |
| 1208   | No file  | `1f54865c6f28`  |
| 1203   | No file  | `1f54865c6f28`  |
| 1197   | No file  | `1f54865c6f28`  |
| 1194   | No file  | `1f54865c6f28`  |
| 1192   | No file  | `1f54865c6f28`  |
| 1187   | No file  | `1f54865c6f28`  |
| 1183   | No file  | `1f54865c6f28`  |
| 1177   | No file  | `1f54865c6f28`  |
| 1173   | No file  | `1f54865c6f28`  |
| 1167   | No file  | `1f54865c6f28`  |
| 1164   | No file  | `1f54865c6f28`  |
| 1156   | No file  | `1f54865c6f28`  |
| 1149   | No file  | `1f54865c6f28`  |
| 1144   | No file  | `1f54865c6f28`  |
| 1137   | No file  | `1f54865c6f28`  |
| 1132   | No file  | `1f54865c6f28`  |
| 1127   | No file  | `1f54865c6f28`  |
| 1122   | No file  | `1f54865c6f28`  |
| 1118   | No file  | `1f54865c6f28`  |
| 1114   | No file  | `1f54865c6f28`  |
| 1109   | No file  | `1f54865c6f28`  |
| 1102   | No file  | `1f54865c6f28`  |
| 1096   | No file  | `1f54865c6f28`  |
| 1088   | No file  | `1f54865c6f28`  |
| 1081   | No file  | `1f54865c6f28`  |
| 1076   | No file  | `1f54865c6f28`  |
| 1069   | No file  | `1f54865c6f28`  |
| 1064   | No file  | `1f54865c6f28`  |
| 1058   | No file  | `1f54865c6f28`  |
| 1051   | No file  | `1f54865c6f28`  |
| 1044   | No file  | `1f54865c6f28`  |
| 1036   | No file  | `1f54865c6f28`  |
| 1026   | No file  | `1f54865c6f28`  |
| 1016   | No file  | `1f54865c6f28`  |
| 1009   | No file  | `1f54865c6f28`  |
| 1005   | No file  | `1f54865c6f28`  |
| 1000   | No file  | `1f54865c6f28`  |
| 998    | No file  | `1f54865c6f28`  |
| 990    | No file  | `1f54865c6f28`  |
| 979    | No file  | `1f54865c6f28`  |
| 972    | No file  | `1f54865c6f28`  |
| 963    | No file  | `1f54865c6f28`  |
| 955    | No file  | `1f54865c6f28`  |
| 946    | No file  | `1f54865c6f28`  |
| 938    | No file  | `1f54865c6f28`  |
| 927    | No file  | `1f54865c6f28`  |
| 911    | No file  | `1f54865c6f28`  |
| 904    | No file  | `1f54865c6f28`  |
| 899    | No file  | `1f54865c6f28`  |
| 894    | No file  | `1f54865c6f28`  |
| 885    | No file  | `1f54865c6f28`  |
| 879    | No file  | `1f54865c6f28`  |
| 872    | No file  | `1f54865c6f28`  |
| 864    | No file  | `1f54865c6f28`  |
| 855    | No file  | `1f54865c6f28`  |
| 853    | No file  | `1f54865c6f28`  |
| 845    | No file  | `1f54865c6f28`  |
| 837    | No file  | `1f54865c6f28`  |
| 829    | No file  | `1f54865c6f28`  |
| 822    | No file  | `1f54865c6f28`  |
| 814    | No file  | `1f54865c6f28`  |
| 805    | No file  | `1f54865c6f28`  |
| 794    | No file  | `1f54865c6f28`  |
| 787    | No file  | `1f54865c6f28`  |
| 780    | No file  | `1f54865c6f28`  |
| 771    | No file  | `1f54865c6f28`  |
| 760    | No file  | `1f54865c6f28`  |
| 748    | No file  | `1f54865c6f28`  |
| 741    | No file  | `1f54865c6f28`  |
| 736    | No file  | `1f54865c6f28`  |
| 731    | No file  | `1f54865c6f28`  |
| 723    | No file  | `1f54865c6f28`  |
| 711    | No file  | `1f54865c6f28`  |
| 707    | No file  | `1f54865c6f28`  |
| 697    | No file  | `1f54865c6f28`  |
| 689    | No file  | `1f54865c6f28`  |
| 683    | No file  | `1f54865c6f28`  |
| 678    | No file  | `1f54865c6f28`  |
| 670    | No file  | `1f54865c6f28`  |
| 661    | No file  | `1f54865c6f28`  |
| 656    | No file  | `1f54865c6f28`  |
| 652    | No file  | `1f54865c6f28`  |
| 643    | No file  | `1f54865c6f28`  |
| 637    | No file  | `1f54865c6f28`  |
| 630    | No file  | `1f54865c6f28`  |
| 627    | No file  | `1f54865c6f28`  |
| 621    | No file  | `1f54865c6f28`  |
| 617    | No file  | `1f54865c6f28`  |
| 615    | No file  | `1f54865c6f28`  |
| 606    | No file  | `1f54865c6f28`  |
| 599    | No file  | `1f54865c6f28`  |
| 592    | No file  | `1f54865c6f28`  |
| 586    | No file  | `1f54865c6f28`  |
| 577    | No file  | `1f54865c6f28`  |
| 569    | No file  | `1f54865c6f28`  |
| 561    | No file  | `1f54865c6f28`  |
| 554    | No file  | `1f54865c6f28`  |
| 542    | No file  | `1f54865c6f28`  |
| 532    | No file  | `1f54865c6f28`  |
| 531    | No file  | `1f54865c6f28`  |
| 526    | No file  | `1f54865c6f28`  |
| 521    | No file  | `1f54865c6f28`  |
| 517    | No file  | `1f54865c6f28`  |
| 510    | No file  | `1f54865c6f28`  |
| 508    | No file  | `1f54865c6f28`  |
| 504    | No file  | `1f54865c6f28`  |
| 497    | No file  | `1f54865c6f28`  |
| 491    | No file  | `1f54865c6f28`  |
| 485    | No file  | `1f54865c6f28`  |
| 478    | No file  | `1f54865c6f28`  |
| 472    | No file  | `1f54865c6f28`  |
| 466    | No file  | `1f54865c6f28`  |
| 457    | No file  | `1f54865c6f28`  |
| 452    | No file  | `1f54865c6f28`  |
| 449    | No file  | `1f54865c6f28`  |
| 435    | No file  | `1f54865c6f28`  |

<!-- versions:end -->

## Companion Files

| File                               | Required | Role                                                  |
| ---------------------------------- | -------- | ----------------------------------------------------- |
| `fairyequipskillaquireoffset.dbss` | Required | `acquire_type_id → (data_offset, data_size)` index    |
| `fairyequipskill.bss`              | Optional | Resolves a weight's `equip_skill_id` to a skill name  |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type          | Field   | Notes                           |
| ------- | ------------- | ------- | ------------------------------- |
| `+0x00` | u32           | count   | Number of records; observed `4` |
| `+0x04` | Record[count] | records | See Record                      |

### Record (176 bytes)

| Offset  | Type    | Field           | Notes                                       |
| ------- | ------- | --------------- | ------------------------------------------- |
| `+0x00` | u16     | key_prefix      | Equals `acquire_type_id`                    |
| `+0x02` | u16     | acquire_type_id | Record key, where the offset row points     |
| `+0x04` | u32[43] | weights         | Roll weight per `equip_skill_id`, in parts-per-million |

`2 + 2 + 43 × 4 = 176` bytes exactly. `weights[i]` is the chance of rolling the skill whose `equip_skill_id` is `i`. Index `0` is the first weight.

The offset companion points past the key prefix, so the record starts at `data_offset - 2`.

### `fairyequipskillaquireoffset.dbss`

| Offset  | Type                 | Field | Notes                                               |
| ------- | -------------------- | ----- | --------------------------------------------------- |
| `+0x00` | u32                  | count | Must equal `fairyequipskillaquire.dbss` count (`4`) |
| `+0x04` | Offset Record[count] | rows  | See Offset Record                                   |

### Offset Record (10 bytes)

| Offset  | Type | Field       | Notes                                                        |
| ------- | ---- | ----------- | ------------------------------------------------------------ |
| `+0x00` | u16  | key         | `acquire_type_id`; observed `504`, `503`, `502`, `501`       |
| `+0x02` | u32  | data_offset | Absolute byte offset in the main file past the 2-byte prefix |
| `+0x06` | u32  | data_size   | Always `174` (`176 - 2-byte key prefix`)                     |

Rows are ordered descending by key and ascending by `data_offset`.

## Layout 1

Clients 1261 to 1341 have no key prefix in front of the records. The offset
rows point at the same field, `acquire_type_id`.

### Record (174 bytes)

| Offset  | Type    | Field           | Notes                                   |
| ------- | ------- | --------------- | --------------------------------------- |
| `+0x00` | u16     | acquire_type_id | Record key, where the offset row points |
| `+0x02` | u32[43] | weights         |                                         |

## Acquire Type IDs, Fairy Grades

The four keys are the four fairy grades, ascending:

| acquire_type_id | Fairy grade | Rollable skills | Max skill rank |
| --------------- | ----------- | --------------- | -------------- |
| `501`           | Faint       | 6               | I              |
| `502`           | Glimmering  | 13              | III            |
| `503`           | Brilliant   | 18              | IV             |
| `504`           | Radiant     | 30              | V              |

Every record's weights sum to exactly `1,000,000`, so each column below is a complete probability distribution.

## Roll Chances

`-` means the grade cannot roll that skill.

| equip_skill_id | Skill                  | Faint  | Glimmering | Brilliant | Radiant |
| -------------- | ---------------------- | ------ | ---------- | --------- | ------- |
| 0              | Tingling Breath I      | 15.0%  | 7.0%       | 5.0%      | 1.0%    |
| 1              | Tingling Breath II     | -      | 7.0%       | 5.0%      | 2.0%    |
| 2              | Tingling Breath III    | -      | -          | 5.0%      | 3.0%    |
| 3              | Tingling Breath IV     | -      | -          | -         | 3.0%    |
| 4              | Tingling Breath V      | -      | -          | -         | 3.0%    |
| 5              | Feathery Steps I       | 15.0%  | 7.0%       | 5.0%      | 1.0%    |
| 6              | Feathery Steps II      | -      | 7.0%       | 5.0%      | 2.0%    |
| 7              | Feathery Steps III     | -      | -          | 5.0%      | 3.0%    |
| 8              | Feathery Steps IV      | -      | -          | -         | 4.0%    |
| 9              | Feathery Steps V       | -      | -          | -         | 5.0%    |
| 10             | Fairy's Tear I         | 15.0%  | 7.0%       | 5.0%      | 2.0%    |
| 11             | Fairy's Tear II        | -      | 7.0%       | 5.0%      | 3.0%    |
| 12             | Fairy's Tear III       | -      | -          | 5.0%      | 4.0%    |
| 13             | Fairy's Tear IV        | -      | -          | -         | 5.0%    |
| 14             | Inexhaustible Well I   | 15.0%  | 7.0%       | 5.0%      | 1.0%    |
| 15             | Inexhaustible Well II  | -      | 7.0%       | 5.0%      | 2.0%    |
| 16             | Inexhaustible Well III | -      | 7.0%       | 5.0%      | 3.0%    |
| 17             | Inexhaustible Well IV  | -      | -          | 5.0%      | 3.0%    |
| 18             | Inexhaustible Well V   | -      | -          | -         | 4.0%    |
| 19             | Morning Star           | 25.0%  | 15.0%      | 10.0%     | 3.0%    |
| 24             | Miraculous Cheer I     | 15.0%  | 8.0%       | 5.0%      | 3.0%    |
| 25             | Miraculous Cheer II    | -      | 7.0%       | 5.0%      | 4.0%    |
| 26             | Miraculous Cheer III   | -      | 7.0%       | 5.0%      | 5.0%    |
| 27             | Miraculous Cheer IV    | -      | -          | 10.0%     | 6.0%    |
| 28             | Miraculous Cheer V     | -      | -          | -         | 10.0%   |
| 30             | Continuous Care I      | -      | -          | -         | 1.0%    |
| 31             | Continuous Care II     | -      | -          | -         | 2.0%    |
| 32             | Continuous Care III    | -      | -          | -         | 3.0%    |
| 33             | Continuous Care IV     | -      | -          | -         | 4.0%    |
| 34             | Continuous Care V      | -      | -          | -         | 5.0%    |
| **Total**      |                        | 100.0% | 100.0%     | 100.0%    | 100.0%  |

### Never-rolled skills

Five catalog entries carry a weight of `0` in every grade and are therefore unreachable through a skill change:

| equip_skill_id | Skill                       | Why                                     |
| -------------- | --------------------------- | --------------------------------------- |
| 20             | Miraculous Cheer 10 Seconds | Legacy naming, superseded by `I`–`V`    |
| 21             | Miraculous Cheer 9 Seconds  | Legacy naming                           |
| 22             | Miraculous Cheer 8 Seconds  | Legacy naming                           |
| 23             | Miraculous Cheer 7 Seconds  | Legacy naming                           |
| 29             | Gift                        | Every fairy starts with it; never rolled |

## Lookup Recipe

```python
def roll_chance(record, equip_skill_id):
    weight = record["weights"][equip_skill_id]
    return weight / record["total_weight"]  # total is 1,000,000 for fairies
```

## Notes

- Weights are probabilities, not costs. Earlier revisions of this document described the record as an acquisition cost table with `cost_a`/`cost_b`/`cost_c` triples and a `reserved` field; that reading was wrong. The values are parts-per-million and the "reserved" u32 is simply `weights[0]`.
- The record is a flat 43-element array, not 14 sub-entries of 3 values. The apparent triples were an artifact of grouping a dense array into 12-byte rows.
- Three independent checks confirm the reading: every grade sums to exactly `1,000,000`; the non-zero index set per grade matches the published per-tier skill availability exactly; and the highest rank reachable per grade (I / III / IV / V) matches the published rank caps.
- 43 weight slots cover `equip_skill_id` `0`–`42`, while the fairy catalog only defines `0`–`34`. Slots `35`–`42` are zero in every record, spare capacity shared with the pet table, which uses the same 176-byte record.
- Only Radiant can roll rank IV and V skills, which the weight table encodes directly rather than through a separate cap field.
- Morning Star is weighted far above any other skill at low grades (25% for Faint) and drops to 3% at Radiant.
- Observed: 4 records and 67 non-zero weights (6 + 13 + 18 + 30) in the pre-2026-09-27 fixture and in the 2026-09-27 client; both files are byte-identical between the two.

## Open Questions

### Sub-entry semantic mapping

Resolved. The former "14 sub-entries with `cost_a`/`cost_b`/`cost_c`" structure does not exist; the record is a flat weight array indexed by `equip_skill_id`. This entry is retained so the disproven reading is not re-derived.

### Spare weight slots

Slots `35`–`42` are always zero for fairies. Whether they are reserved for future fairy skills or exist only because the record size is shared with `petequipskillaquire.dbss` is unconfirmed.
