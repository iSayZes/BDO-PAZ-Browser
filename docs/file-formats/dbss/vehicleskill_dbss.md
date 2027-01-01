# `vehicleskill.dbss` Format

## Purpose

Mount and ship skills: one record per skill with its Korean name, skill EXP
cap, price, icon, key-command and description texts, contents groups,
condition, lock flag, the ship skills' display order and the Training level
that unlocks auto-sprint. On client 3474 the file has 106 records, keys 1 to
106, from Hind Kick (1) and Drift (3) to the ship skills such as
`충각 (항해 초급Lv.1이상)` (Ram, 36).
[servant.bss](../bss/servant_bss.md) lists the skills each servant starts with by
these keys.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes  | Records        | Row bytes                    |
| ------ | -------------- | ------------------------- | ------ | -------------- | ---------------------------- |
| 6      | 1572 and later | `vehicleskill.dbss`       | 83,593 | 127 Record     | 296 to 1,646, 658 on average |
| 6      | 1572 and later | `vehicleskilloffset.dbss` | 1,163  | 127 Offset Row | 9                            |
| 5      | 1481 to 1565   | `vehicleskill.dbss`       | 43,837 | 76 Record      | 250 to 1,608, 577 on average |
| 5      | 1481 to 1565   | `vehicleskilloffset.dbss` | 704    | 76 Offset Row  | 9                            |
| 4      | 1346 to 1474   | `vehicleskill.dbss`       | 41,315 | 71 Record      | 246 to 1,604, 582 on average |
| 4      | 1346 to 1474   | `vehicleskilloffset.dbss` | 659    | 71 Offset Row  | 9                            |
| 3      | 1286 to 1341   | `vehicleskill.dbss`       | 38,204 | 67 Record      | 246 to 1,604, 570 on average |
| 3      | 1286 to 1341   | `vehicleskilloffset.dbss` | 623    | 67 Offset Row  | 9                            |
| 2      | 1276           | `vehicleskill.dbss`       | 35,710 | 65 Record      | 242 to 1,392, 549 on average |
| 2      | 1276           | `vehicleskilloffset.dbss` | 605    | 65 Offset Row  | 9                            |
| 1      | 1261 to 1267   | `vehicleskill.dbss`       | 35,450 | 65 Record      | 238 to 1,388, 545 on average |
| 1      | 1261 to 1267   | `vehicleskilloffset.dbss` | 605    | 65 Offset Row  | 9                            |

| Layout | File                      | Known            | Unknown        |
| ------ | ------------------------- | ---------------- | -------------- |
| 6      | `vehicleskill.dbss`       | 82,577 B (98.8%) | 1,016 B (1.2%) |
| 6      | `vehicleskilloffset.dbss` | 1,163 B (100.0%) | 0 B (0.0%)     |
| 5      | `vehicleskill.dbss`       | 43,229 B (98.6%) | 608 B (1.4%)   |
| 5      | `vehicleskilloffset.dbss` | 704 B (100.0%)   | 0 B (0.0%)     |
| 4      | `vehicleskill.dbss`       | 40,747 B (98.6%) | 568 B (1.4%)   |
| 4      | `vehicleskilloffset.dbss` | 659 B (100.0%)   | 0 B (0.0%)     |
| 3      | `vehicleskill.dbss`       | 37,668 B (98.6%) | 536 B (1.4%)   |
| 3      | `vehicleskilloffset.dbss` | 623 B (100.0%)   | 0 B (0.0%)     |
| 2      | `vehicleskill.dbss`       | 34,930 B (97.8%) | 780 B (2.2%)   |
| 2      | `vehicleskilloffset.dbss` | 605 B (100.0%)   | 0 B (0.0%)     |
| 1      | `vehicleskill.dbss`       | 34,930 B (98.5%) | 520 B (1.5%)   |
| 1      | `vehicleskilloffset.dbss` | 605 B (100.0%)   | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 6 | `784a34a7fd0b`  |
| 3561   | Layout 6 | `784a34a7fd0b`  |
| 3537   | Layout 6 | `784a34a7fd0b`  |
| 3483   | Layout 6 | `784a34a7fd0b`  |
| 3482   | Layout 6 | `784a34a7fd0b`  |
| 3474   | Layout 6 | `784a34a7fd0b`  |
| 3473   | Layout 6 | `784a34a7fd0b`  |
| 3464   | Layout 6 | `784a34a7fd0b`  |
| 3458   | Layout 6 | `784a34a7fd0b`  |
| 3454   | Layout 6 | `784a34a7fd0b`  |
| 3444   | Layout 6 | `784a34a7fd0b`  |
| 3435   | Layout 6 | `784a34a7fd0b`  |
| 3426   | Layout 6 | `784a34a7fd0b`  |
| 3418   | Layout 6 | `784a34a7fd0b`  |
| 3412   | Layout 6 | `784a34a7fd0b`  |
| 3402   | Layout 6 | `784a34a7fd0b`  |
| 3396   | Layout 6 | `784a34a7fd0b`  |
| 3387   | Layout 6 | `784a34a7fd0b`  |
| 3381   | Layout 6 | `784a34a7fd0b`  |
| 3373   | Layout 6 | `784a34a7fd0b`  |
| 3364   | Layout 6 | `784a34a7fd0b`  |
| 3356   | Layout 6 | `784a34a7fd0b`  |
| 3349   | Layout 6 | `784a34a7fd0b`  |
| 3342   | Layout 6 | `784a34a7fd0b`  |
| 3335   | Layout 6 | `784a34a7fd0b`  |
| 3326   | Layout 6 | `784a34a7fd0b`  |
| 3321   | Layout 6 | `784a34a7fd0b`  |
| 3314   | Layout 6 | `784a34a7fd0b`  |
| 3303   | Layout 6 | `784a34a7fd0b`  |
| 3302   | Layout 6 | `784a34a7fd0b`  |
| 3293   | Layout 6 | `784a34a7fd0b`  |
| 3283   | Layout 6 | `784a34a7fd0b`  |
| 3275   | Layout 6 | `784a34a7fd0b`  |
| 3267   | Layout 6 | `784a34a7fd0b`  |
| 3258   | Layout 6 | `784a34a7fd0b`  |
| 3251   | Layout 6 | `784a34a7fd0b`  |
| 3242   | Layout 6 | `784a34a7fd0b`  |
| 3235   | Layout 6 | `784a34a7fd0b`  |
| 3229   | Layout 6 | `784a34a7fd0b`  |
| 3212   | Layout 6 | `784a34a7fd0b`  |
| 3203   | Layout 6 | `784a34a7fd0b`  |
| 3193   | Layout 6 | `784a34a7fd0b`  |
| 3186   | Layout 6 | `784a34a7fd0b`  |
| 3177   | Layout 6 | `784a34a7fd0b`  |
| 3169   | Layout 6 | `784a34a7fd0b`  |
| 3158   | Layout 6 | `784a34a7fd0b`  |
| 3151   | Layout 6 | `784a34a7fd0b`  |
| 3144   | Layout 6 | `784a34a7fd0b`  |
| 3133   | Layout 6 | `784a34a7fd0b`  |
| 3125   | Layout 6 | `784a34a7fd0b`  |
| 3118   | Layout 6 | `784a34a7fd0b`  |
| 3111   | Layout 6 | `784a34a7fd0b`  |
| 3103   | Layout 6 | `784a34a7fd0b`  |
| 3095   | Layout 6 | `784a34a7fd0b`  |
| 3086   | Layout 6 | `784a34a7fd0b`  |
| 3072   | Layout 6 | `784a34a7fd0b`  |
| 3062   | Layout 6 | `784a34a7fd0b`  |
| 3052   | Layout 6 | `784a34a7fd0b`  |
| 3045   | Layout 6 | `784a34a7fd0b`  |
| 3037   | Layout 6 | `784a34a7fd0b`  |
| 3030   | Layout 6 | `784a34a7fd0b`  |
| 3021   | Layout 6 | `784a34a7fd0b`  |
| 3012   | Layout 6 | `784a34a7fd0b`  |
| 3002   | Layout 6 | `784a34a7fd0b`  |
| 2995   | Layout 6 | `784a34a7fd0b`  |
| 2987   | Layout 6 | `784a34a7fd0b`  |
| 2978   | Layout 6 | `784a34a7fd0b`  |
| 2970   | Layout 6 | `784a34a7fd0b`  |
| 2959   | Layout 6 | `784a34a7fd0b`  |
| 2951   | Layout 6 | `784a34a7fd0b`  |
| 2942   | Layout 6 | `784a34a7fd0b`  |
| 2935   | Layout 6 | `784a34a7fd0b`  |
| 2932   | Layout 6 | `784a34a7fd0b`  |
| 2923   | Layout 6 | `784a34a7fd0b`  |
| 2919   | Layout 6 | `784a34a7fd0b`  |
| 2907   | Layout 6 | `784a34a7fd0b`  |
| 2900   | Layout 6 | `784a34a7fd0b`  |
| 2891   | Layout 6 | `784a34a7fd0b`  |
| 2882   | Layout 6 | `784a34a7fd0b`  |
| 2872   | Layout 6 | `784a34a7fd0b`  |
| 2863   | Layout 6 | `784a34a7fd0b`  |
| 2855   | Layout 6 | `784a34a7fd0b`  |
| 2849   | Layout 6 | `784a34a7fd0b`  |
| 2844   | Layout 6 | `784a34a7fd0b`  |
| 2834   | Layout 6 | `784a34a7fd0b`  |
| 2825   | Layout 6 | `784a34a7fd0b`  |
| 2819   | Layout 6 | `784a34a7fd0b`  |
| 2811   | Layout 6 | `784a34a7fd0b`  |
| 2803   | Layout 6 | `784a34a7fd0b`  |
| 2794   | Layout 6 | `784a34a7fd0b`  |
| 2783   | Layout 6 | `784a34a7fd0b`  |
| 2774   | Layout 6 | `784a34a7fd0b`  |
| 2765   | Layout 6 | `784a34a7fd0b`  |
| 2756   | Layout 6 | `784a34a7fd0b`  |
| 2750   | Layout 6 | `784a34a7fd0b`  |
| 2743   | Layout 6 | `784a34a7fd0b`  |
| 2736   | Layout 6 | `784a34a7fd0b`  |
| 2726   | Layout 6 | `784a34a7fd0b`  |
| 2717   | Layout 6 | `784a34a7fd0b`  |
| 2709   | Layout 6 | `784a34a7fd0b`  |
| 2703   | Layout 6 | `784a34a7fd0b`  |
| 2695   | Layout 6 | `784a34a7fd0b`  |
| 2684   | Layout 6 | `784a34a7fd0b`  |
| 2672   | Layout 6 | `784a34a7fd0b`  |
| 2665   | Layout 6 | `784a34a7fd0b`  |
| 2657   | Layout 6 | `784a34a7fd0b`  |
| 2649   | Layout 6 | `784a34a7fd0b`  |
| 2644   | Layout 6 | `784a34a7fd0b`  |
| 2637   | Layout 6 | `784a34a7fd0b`  |
| 2629   | Layout 6 | `784a34a7fd0b`  |
| 2619   | Layout 6 | `784a34a7fd0b`  |
| 2612   | Layout 6 | `784a34a7fd0b`  |
| 2606   | Layout 6 | `784a34a7fd0b`  |
| 2602   | Layout 6 | `784a34a7fd0b`  |
| 2601   | Layout 6 | `784a34a7fd0b`  |
| 2592   | Layout 6 | `784a34a7fd0b`  |
| 2583   | Layout 6 | `784a34a7fd0b`  |
| 2575   | Layout 6 | `784a34a7fd0b`  |
| 2567   | Layout 6 | `784a34a7fd0b`  |
| 2560   | Layout 6 | `784a34a7fd0b`  |
| 2553   | Layout 6 | `784a34a7fd0b`  |
| 2545   | Layout 6 | `784a34a7fd0b`  |
| 2538   | Layout 6 | `784a34a7fd0b`  |
| 2529   | Layout 6 | `784a34a7fd0b`  |
| 2519   | Layout 6 | `784a34a7fd0b`  |
| 2513   | Layout 6 | `784a34a7fd0b`  |
| 2510   | Layout 6 | `784a34a7fd0b`  |
| 2507   | Layout 6 | `784a34a7fd0b`  |
| 2503   | Layout 6 | `784a34a7fd0b`  |
| 2498   | Layout 6 | `784a34a7fd0b`  |
| 2492   | Layout 6 | `784a34a7fd0b`  |
| 2487   | Layout 6 | `784a34a7fd0b`  |
| 2480   | Layout 6 | `784a34a7fd0b`  |
| 2474   | Layout 6 | `784a34a7fd0b`  |
| 2468   | Layout 6 | `784a34a7fd0b`  |
| 2460   | Layout 6 | `784a34a7fd0b`  |
| 2453   | Layout 6 | `784a34a7fd0b`  |
| 2444   | Layout 6 | `784a34a7fd0b`  |
| 2438   | Layout 6 | `784a34a7fd0b`  |
| 2434   | Layout 6 | `784a34a7fd0b`  |
| 2429   | Layout 6 | `784a34a7fd0b`  |
| 2421   | Layout 6 | `784a34a7fd0b`  |
| 2414   | Layout 6 | `784a34a7fd0b`  |
| 2407   | Layout 6 | `784a34a7fd0b`  |
| 2401   | Layout 6 | `784a34a7fd0b`  |
| 2397   | Layout 6 | `784a34a7fd0b`  |
| 2393   | Layout 6 | `784a34a7fd0b`  |
| 2384   | Layout 6 | `784a34a7fd0b`  |
| 2378   | Layout 6 | `784a34a7fd0b`  |
| 2372   | Layout 6 | `784a34a7fd0b`  |
| 2358   | Layout 6 | `784a34a7fd0b`  |
| 2352   | Layout 6 | `784a34a7fd0b`  |
| 2347   | Layout 6 | `784a34a7fd0b`  |
| 2343   | Layout 6 | `784a34a7fd0b`  |
| 2335   | Layout 6 | `784a34a7fd0b`  |
| 2327   | Layout 6 | `784a34a7fd0b`  |
| 2324   | Layout 6 | `784a34a7fd0b`  |
| 2319   | Layout 6 | `784a34a7fd0b`  |
| 2313   | Layout 6 | `784a34a7fd0b`  |
| 2308   | Layout 6 | `784a34a7fd0b`  |
| 2302   | Layout 6 | `784a34a7fd0b`  |
| 2295   | Layout 6 | `784a34a7fd0b`  |
| 2290   | Layout 6 | `784a34a7fd0b`  |
| 2284   | Layout 6 | `784a34a7fd0b`  |
| 2276   | Layout 6 | `784a34a7fd0b`  |
| 2269   | Layout 6 | `784a34a7fd0b`  |
| 2259   | Layout 6 | `784a34a7fd0b`  |
| 2250   | Layout 6 | `784a34a7fd0b`  |
| 2243   | Layout 6 | `784a34a7fd0b`  |
| 2235   | Layout 6 | `784a34a7fd0b`  |
| 2229   | Layout 6 | `784a34a7fd0b`  |
| 2224   | Layout 6 | `784a34a7fd0b`  |
| 2218   | Layout 6 | `784a34a7fd0b`  |
| 2215   | Layout 6 | `784a34a7fd0b`  |
| 2207   | Layout 6 | `784a34a7fd0b`  |
| 2203   | Layout 6 | `784a34a7fd0b`  |
| 2196   | Layout 6 | `784a34a7fd0b`  |
| 2192   | Layout 6 | `784a34a7fd0b`  |
| 2189   | Layout 6 | `784a34a7fd0b`  |
| 2183   | Layout 6 | `784a34a7fd0b`  |
| 2179   | Layout 6 | `784a34a7fd0b`  |
| 2171   | Layout 6 | `784a34a7fd0b`  |
| 2163   | Layout 6 | `784a34a7fd0b`  |
| 2156   | Layout 6 | `784a34a7fd0b`  |
| 2151   | Layout 6 | `784a34a7fd0b`  |
| 2147   | Layout 6 | `784a34a7fd0b`  |
| 2142   | Layout 6 | `784a34a7fd0b`  |
| 2138   | Layout 6 | `784a34a7fd0b`  |
| 2134   | Layout 6 | `784a34a7fd0b`  |
| 2130   | Layout 6 | `784a34a7fd0b`  |
| 2122   | Layout 6 | `784a34a7fd0b`  |
| 2107   | Layout 6 | `784a34a7fd0b`  |
| 2098   | Layout 6 | `784a34a7fd0b`  |
| 2089   | Layout 6 | `784a34a7fd0b`  |
| 2081   | Layout 6 | `784a34a7fd0b`  |
| 2073   | Layout 6 | `784a34a7fd0b`  |
| 2067   | Layout 6 | `784a34a7fd0b`  |
| 2063   | Layout 6 | `784a34a7fd0b`  |
| 2059   | Layout 6 | `784a34a7fd0b`  |
| 2052   | Layout 6 | `784a34a7fd0b`  |
| 2044   | Layout 6 | `784a34a7fd0b`  |
| 2039   | Layout 6 | `784a34a7fd0b`  |
| 2032   | Layout 6 | `784a34a7fd0b`  |
| 2025   | Layout 6 | `784a34a7fd0b`  |
| 2011   | Layout 6 | `784a34a7fd0b`  |
| 2005   | Layout 6 | `784a34a7fd0b`  |
| 2000   | Layout 6 | `784a34a7fd0b`  |
| 1996   | Layout 6 | `784a34a7fd0b`  |
| 1991   | Layout 6 | `784a34a7fd0b`  |
| 1985   | Layout 6 | `784a34a7fd0b`  |
| 1980   | Layout 6 | `784a34a7fd0b`  |
| 1969   | Layout 6 | `784a34a7fd0b`  |
| 1964   | Layout 6 | `784a34a7fd0b`  |
| 1958   | Layout 6 | `784a34a7fd0b`  |
| 1950   | Layout 6 | `784a34a7fd0b`  |
| 1945   | Layout 6 | `784a34a7fd0b`  |
| 1937   | Layout 6 | `784a34a7fd0b`  |
| 1933   | Layout 6 | `784a34a7fd0b`  |
| 1927   | Layout 6 | `784a34a7fd0b`  |
| 1921   | Layout 6 | `784a34a7fd0b`  |
| 1914   | Layout 6 | `784a34a7fd0b`  |
| 1908   | Layout 6 | `784a34a7fd0b`  |
| 1897   | Layout 6 | `784a34a7fd0b`  |
| 1892   | Layout 6 | `784a34a7fd0b`  |
| 1886   | Layout 6 | `784a34a7fd0b`  |
| 1881   | Layout 6 | `784a34a7fd0b`  |
| 1871   | Layout 6 | `784a34a7fd0b`  |
| 1866   | Layout 6 | `784a34a7fd0b`  |
| 1862   | Layout 6 | `784a34a7fd0b`  |
| 1854   | Layout 6 | `784a34a7fd0b`  |
| 1846   | Layout 6 | `784a34a7fd0b`  |
| 1838   | Layout 6 | `784a34a7fd0b`  |
| 1832   | Layout 6 | `784a34a7fd0b`  |
| 1826   | Layout 6 | `784a34a7fd0b`  |
| 1822   | Layout 6 | `784a34a7fd0b`  |
| 1818   | Layout 6 | `784a34a7fd0b`  |
| 1804   | Layout 6 | `784a34a7fd0b`  |
| 1794   | Layout 6 | `784a34a7fd0b`  |
| 1790   | Layout 6 | `784a34a7fd0b`  |
| 1784   | Layout 6 | `784a34a7fd0b`  |
| 1774   | Layout 6 | `784a34a7fd0b`  |
| 1771   | Layout 6 | `784a34a7fd0b`  |
| 1762   | Layout 6 | `784a34a7fd0b`  |
| 1759   | Layout 6 | `784a34a7fd0b`  |
| 1754   | Layout 6 | `784a34a7fd0b`  |
| 1749   | Layout 6 | `784a34a7fd0b`  |
| 1743   | Layout 6 | `784a34a7fd0b`  |
| 1737   | Layout 6 | `784a34a7fd0b`  |
| 1731   | Layout 6 | `784a34a7fd0b`  |
| 1725   | Layout 6 | `784a34a7fd0b`  |
| 1717   | Layout 6 | `784a34a7fd0b`  |
| 1710   | Layout 6 | `784a34a7fd0b`  |
| 1704   | Layout 6 | `784a34a7fd0b`  |
| 1698   | Layout 6 | `784a34a7fd0b`  |
| 1690   | Layout 6 | `784a34a7fd0b`  |
| 1685   | Layout 6 | `784a34a7fd0b`  |
| 1680   | Layout 6 | `784a34a7fd0b`  |
| 1674   | Layout 6 | `784a34a7fd0b`  |
| 1668   | Layout 6 | `784a34a7fd0b`  |
| 1659   | Layout 6 | `784a34a7fd0b`  |
| 1649   | Layout 6 | `784a34a7fd0b`  |
| 1642   | Layout 6 | `784a34a7fd0b`  |
| 1636   | Layout 6 | `784a34a7fd0b`  |
| 1628   | Layout 6 | `784a34a7fd0b`  |
| 1622   | Layout 6 | `784a34a7fd0b`  |
| 1614   | Layout 6 | `784a34a7fd0b`  |
| 1608   | Layout 6 | `784a34a7fd0b`  |
| 1602   | Layout 6 | `784a34a7fd0b`  |
| 1598   | Layout 6 | `784a34a7fd0b`  |
| 1594   | Layout 6 | `784a34a7fd0b`  |
| 1590   | Layout 6 | `784a34a7fd0b`  |
| 1587   | Layout 6 | `784a34a7fd0b`  |
| 1584   | Layout 6 | `784a34a7fd0b`  |
| 1579   | Layout 6 | `784a34a7fd0b`  |
| 1572   | Layout 6 | `784a34a7fd0b`  |
| 1565   | Layout 5 | `784a34a7fd0b`  |
| 1559   | Layout 5 | `784a34a7fd0b`  |
| 1554   | Layout 5 | `784a34a7fd0b`  |
| 1547   | Layout 5 | `784a34a7fd0b`  |
| 1537   | Layout 5 | `784a34a7fd0b`  |
| 1529   | Layout 5 | `784a34a7fd0b`  |
| 1524   | Layout 5 | `784a34a7fd0b`  |
| 1519   | Layout 5 | `784a34a7fd0b`  |
| 1509   | Layout 5 | `784a34a7fd0b`  |
| 1506   | Layout 5 | `784a34a7fd0b`  |
| 1504   | Layout 5 | `784a34a7fd0b`  |
| 1500   | Layout 5 | `784a34a7fd0b`  |
| 1493   | Layout 5 | `784a34a7fd0b`  |
| 1489   | Layout 5 | `784a34a7fd0b`  |
| 1485   | Layout 5 | `784a34a7fd0b`  |
| 1481   | Layout 5 | `784a34a7fd0b`  |
| 1474   | Layout 4 | `784a34a7fd0b`  |
| 1466   | Layout 4 | `784a34a7fd0b`  |
| 1462   | Layout 4 | `784a34a7fd0b`  |
| 1459   | Layout 4 | `784a34a7fd0b`  |
| 1453   | Layout 4 | `784a34a7fd0b`  |
| 1450   | Layout 4 | `784a34a7fd0b`  |
| 1445   | Layout 4 | `784a34a7fd0b`  |
| 1439   | Layout 4 | `784a34a7fd0b`  |
| 1433   | Layout 4 | `784a34a7fd0b`  |
| 1430   | Layout 4 | `784a34a7fd0b`  |
| 1426   | Layout 4 | `784a34a7fd0b`  |
| 1421   | Layout 4 | `784a34a7fd0b`  |
| 1417   | Layout 4 | `784a34a7fd0b`  |
| 1416   | Layout 4 | `784a34a7fd0b`  |
| 1409   | Layout 4 | `784a34a7fd0b`  |
| 1405   | Layout 4 | `784a34a7fd0b`  |
| 1401   | Layout 4 | `784a34a7fd0b`  |
| 1396   | Layout 4 | `784a34a7fd0b`  |
| 1391   | Layout 4 | `784a34a7fd0b`  |
| 1390   | Layout 4 | `784a34a7fd0b`  |
| 1386   | Layout 4 | `784a34a7fd0b`  |
| 1381   | Layout 4 | `784a34a7fd0b`  |
| 1379   | Layout 4 | `784a34a7fd0b`  |
| 1372   | Layout 4 | `784a34a7fd0b`  |
| 1366   | Layout 4 | `784a34a7fd0b`  |
| 1364   | Layout 4 | `784a34a7fd0b`  |
| 1363   | Layout 4 | `784a34a7fd0b`  |
| 1360   | Layout 4 | `784a34a7fd0b`  |
| 1358   | Layout 4 | `784a34a7fd0b`  |
| 1355   | Layout 4 | `784a34a7fd0b`  |
| 1351   | Layout 4 | `784a34a7fd0b`  |
| 1348   | Layout 4 | `784a34a7fd0b`  |
| 1346   | Layout 4 | `784a34a7fd0b`  |
| 1341   | Layout 3 | `784a34a7fd0b`  |
| 1340   | Layout 3 | `784a34a7fd0b`  |
| 1338   | Layout 3 | `784a34a7fd0b`  |
| 1335   | Layout 3 | `784a34a7fd0b`  |
| 1333   | Layout 3 | `784a34a7fd0b`  |
| 1329   | Layout 3 | `784a34a7fd0b`  |
| 1327   | Layout 3 | `784a34a7fd0b`  |
| 1324   | Layout 3 | `784a34a7fd0b`  |
| 1321   | Layout 3 | `784a34a7fd0b`  |
| 1319   | Layout 3 | `784a34a7fd0b`  |
| 1318   | Layout 3 | `784a34a7fd0b`  |
| 1316   | Layout 3 | `784a34a7fd0b`  |
| 1313   | Layout 3 | `784a34a7fd0b`  |
| 1311   | Layout 3 | `784a34a7fd0b`  |
| 1309   | Layout 3 | `784a34a7fd0b`  |
| 1304   | Layout 3 | `784a34a7fd0b`  |
| 1292   | Layout 3 | `784a34a7fd0b`  |
| 1286   | Layout 3 | `784a34a7fd0b`  |
| 1280   | No file  | `784a34a7fd0b`  |
| 1276   | Layout 2 | `784a34a7fd0b`  |
| 1267   | Layout 1 | `784a34a7fd0b`  |
| 1261   | Layout 1 | `784a34a7fd0b`  |
| 1256   | No file  | `784a34a7fd0b`  |
| 1250   | No file  | `784a34a7fd0b`  |
| 1246   | No file  | `784a34a7fd0b`  |
| 1239   | No file  | `784a34a7fd0b`  |
| 1230   | No file  | `784a34a7fd0b`  |
| 1226   | No file  | `784a34a7fd0b`  |
| 1220   | No file  | `784a34a7fd0b`  |
| 1217   | No file  | `784a34a7fd0b`  |
| 1211   | No file  | `784a34a7fd0b`  |
| 1210   | No file  | `784a34a7fd0b`  |
| 1208   | No file  | `784a34a7fd0b`  |
| 1203   | No file  | `784a34a7fd0b`  |
| 1197   | No file  | `784a34a7fd0b`  |
| 1194   | No file  | `784a34a7fd0b`  |
| 1192   | No file  | `784a34a7fd0b`  |
| 1187   | No file  | `784a34a7fd0b`  |
| 1183   | No file  | `784a34a7fd0b`  |
| 1177   | No file  | `784a34a7fd0b`  |
| 1173   | No file  | `784a34a7fd0b`  |
| 1167   | No file  | `784a34a7fd0b`  |
| 1164   | No file  | `784a34a7fd0b`  |
| 1156   | No file  | `784a34a7fd0b`  |
| 1149   | No file  | `784a34a7fd0b`  |
| 1144   | No file  | `784a34a7fd0b`  |
| 1137   | No file  | `784a34a7fd0b`  |
| 1132   | No file  | `784a34a7fd0b`  |
| 1127   | No file  | `784a34a7fd0b`  |
| 1122   | No file  | `784a34a7fd0b`  |
| 1118   | No file  | `784a34a7fd0b`  |
| 1114   | No file  | `784a34a7fd0b`  |
| 1109   | No file  | `784a34a7fd0b`  |
| 1102   | No file  | `784a34a7fd0b`  |
| 1096   | No file  | `784a34a7fd0b`  |
| 1088   | No file  | `784a34a7fd0b`  |
| 1081   | No file  | `784a34a7fd0b`  |
| 1076   | No file  | `784a34a7fd0b`  |
| 1069   | No file  | `784a34a7fd0b`  |
| 1064   | No file  | `784a34a7fd0b`  |
| 1058   | No file  | `784a34a7fd0b`  |
| 1051   | No file  | `784a34a7fd0b`  |
| 1044   | No file  | `784a34a7fd0b`  |
| 1036   | No file  | `784a34a7fd0b`  |
| 1026   | No file  | `784a34a7fd0b`  |
| 1016   | No file  | `784a34a7fd0b`  |
| 1009   | No file  | `784a34a7fd0b`  |
| 1005   | No file  | `784a34a7fd0b`  |
| 1000   | No file  | `784a34a7fd0b`  |
| 998    | No file  | `784a34a7fd0b`  |
| 990    | No file  | `784a34a7fd0b`  |
| 979    | No file  | `784a34a7fd0b`  |
| 972    | No file  | `784a34a7fd0b`  |
| 963    | No file  | `784a34a7fd0b`  |
| 955    | No file  | `784a34a7fd0b`  |
| 946    | No file  | `784a34a7fd0b`  |
| 938    | No file  | `784a34a7fd0b`  |
| 927    | No file  | `784a34a7fd0b`  |
| 911    | No file  | `784a34a7fd0b`  |
| 904    | No file  | `784a34a7fd0b`  |
| 899    | No file  | `784a34a7fd0b`  |
| 894    | No file  | `784a34a7fd0b`  |
| 885    | No file  | `784a34a7fd0b`  |
| 879    | No file  | `784a34a7fd0b`  |
| 872    | No file  | `784a34a7fd0b`  |
| 864    | No file  | `784a34a7fd0b`  |
| 855    | No file  | `784a34a7fd0b`  |
| 853    | No file  | `784a34a7fd0b`  |
| 845    | No file  | `784a34a7fd0b`  |
| 837    | No file  | `784a34a7fd0b`  |
| 829    | No file  | `784a34a7fd0b`  |
| 822    | No file  | `784a34a7fd0b`  |
| 814    | No file  | `784a34a7fd0b`  |
| 805    | No file  | `784a34a7fd0b`  |
| 794    | No file  | `784a34a7fd0b`  |
| 787    | No file  | `784a34a7fd0b`  |
| 780    | No file  | `784a34a7fd0b`  |
| 771    | No file  | `784a34a7fd0b`  |
| 760    | No file  | `784a34a7fd0b`  |
| 748    | No file  | `784a34a7fd0b`  |
| 741    | No file  | `784a34a7fd0b`  |
| 736    | No file  | `784a34a7fd0b`  |
| 731    | No file  | `784a34a7fd0b`  |
| 723    | No file  | `784a34a7fd0b`  |
| 711    | No file  | `784a34a7fd0b`  |
| 707    | No file  | `784a34a7fd0b`  |
| 697    | No file  | `784a34a7fd0b`  |
| 689    | No file  | `784a34a7fd0b`  |
| 683    | No file  | `784a34a7fd0b`  |
| 678    | No file  | `784a34a7fd0b`  |
| 670    | No file  | `784a34a7fd0b`  |
| 661    | No file  | `784a34a7fd0b`  |
| 656    | No file  | `784a34a7fd0b`  |
| 652    | No file  | `784a34a7fd0b`  |
| 643    | No file  | `784a34a7fd0b`  |
| 637    | No file  | `784a34a7fd0b`  |
| 630    | No file  | `784a34a7fd0b`  |
| 627    | No file  | `784a34a7fd0b`  |
| 621    | No file  | `784a34a7fd0b`  |
| 617    | No file  | `784a34a7fd0b`  |
| 615    | No file  | `784a34a7fd0b`  |
| 606    | No file  | `784a34a7fd0b`  |
| 599    | No file  | `784a34a7fd0b`  |
| 592    | No file  | `784a34a7fd0b`  |
| 586    | No file  | `784a34a7fd0b`  |
| 577    | No file  | `784a34a7fd0b`  |
| 569    | No file  | `784a34a7fd0b`  |
| 561    | No file  | `784a34a7fd0b`  |
| 554    | No file  | `784a34a7fd0b`  |
| 542    | No file  | `784a34a7fd0b`  |
| 532    | No file  | `784a34a7fd0b`  |
| 531    | No file  | `784a34a7fd0b`  |
| 526    | No file  | `784a34a7fd0b`  |
| 521    | No file  | `784a34a7fd0b`  |
| 517    | No file  | `784a34a7fd0b`  |
| 510    | No file  | `784a34a7fd0b`  |
| 508    | No file  | `784a34a7fd0b`  |
| 504    | No file  | `784a34a7fd0b`  |
| 497    | No file  | `784a34a7fd0b`  |
| 491    | No file  | `784a34a7fd0b`  |
| 485    | No file  | `784a34a7fd0b`  |
| 478    | No file  | `784a34a7fd0b`  |
| 472    | No file  | `784a34a7fd0b`  |
| 466    | No file  | `784a34a7fd0b`  |
| 457    | No file  | `784a34a7fd0b`  |
| 452    | No file  | `784a34a7fd0b`  |
| 449    | No file  | `784a34a7fd0b`  |
| 435    | No file  | `784a34a7fd0b`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                               |
| ------------------------- | -------- | ------------------------------------------------------------------ |
| `vehicleskilloffset.dbss` | Optional | PABR index: key to the record's offset and size                    |
| `languagedata_en.loc`     | Optional | LOC type 8, `str_id1` = `key`: `str_id4` 0 name, 1 key command, 3 description, 4 console key command |

All multi-byte values are little-endian.

## Layout 6

### File Layout

| Offset  | Type          | Field      | Notes                                         |
| ------- | ------------- | ---------- | --------------------------------------------- |
| `+0x00` | u8            | max_key_plus_one | Highest `key` + 1, see Notes. `129` on client 3561 |
| `+0x01` | u32           | count      | 106 on client 3474                            |
| `+0x05` | Record[count] | records    | Back to back in key order, up to EOF          |

### Record (variable: 104 bytes + texts and contents groups)

| Offset                                | Type                         | Field                                | Notes |
| ------------------------------------- | ---------------------------- | ------------------------------------ | ----- |
| `+0x00`                               | u8                           | key                                  | 1 to 106 on client 3474 |
| `+0x01`                               | str16                        | name_kr                              | `뒷발차기` (Hind Kick) |
| `name_kr+0x00`                        | u32                          | max_exp                              | 30,000 on every record (client 3474) |
| `name_kr+0x04`                        | u32                          | add_exp_for_check                    | |
| `name_kr+0x08`                        | u64                          | base_price                           | |
| `name_kr+0x10`                        | u32                          | add_mating_rate                      | 0, or 20,000 to 40,000 on 5 records (client 3474) |
| `name_kr+0x14`                        | u8                           | is_learn_from_item                   | 1 on 16 records (client 3474) |
| `name_kr+0x15`                        | str16                        | icon_path                            | `New_Icon\04_PC_Skill/06_Riding_Skill/Riding_Skill_0004.dds` |
| `icon_path+0x00`                      | str16                        | desc_kr                              | Key command, `뒷발 공격 ↓+ F`; LOC `str_id4` 1 |
| `desc_kr+0x00`                        | str16                        | desc2_kr                             | Description with `<PAColor>` tags and `\n`; LOC `str_id4` 3 |
| `desc2_kr+0x00`                       | str16                        | console_desc_kr                      | Key command with `{KeyBind:...}`; LOC `str_id4` 4 |
| `console_desc_kr+0x00`                | str16                        | training_skill_characters            | Empty, or servant character IDs as text (`9989, 9889`) on keys 49 to 51 |
| `training_skill_characters+0x00`      | u8                           | is_market_filter                     | |
| `training_skill_characters+0x01`      | u32                          | contents_group_count                 | 1, or 2 on 4 records (client 3474) |
| `training_skill_characters+0x05`      | u32[contents_group_count]    | contents_group_key_hashes            | `key_hash` of each contents group key; `"0"` hashes to `1612107767` |
| `contents_group_key_hashes+0x00`      | str16                        | unknown_contents_group_key_hashes_00 | Empty on every record, see Open Questions |
| `unknown_contents_group_key_hashes_00+0x00` | str16                        | condition_desc                       | Empty, or a script call such as `VEHICLESKILL_CONDITION_4();` on 19 records (client 3474) |
| `condition_desc+0x00`                 | u8                           | vehicle_skill_lock                   | 0 on 9 records (client 3474) |
| `condition_desc+0x01`                 | u32                          | text_no                              | Always `0`. The row of the texts (LOC type `8`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |
| `condition_desc+0x05`                 | u32                          | skill_order                          | 0, or 101 to 115 on the 15 ship skills (client 3474) |
| `condition_desc+0x09`                 | u32                          | need_life_level_for_auto_skill       | 0, or 31 on the 5 sprint skills (client 3474) |

### `vehicleskilloffset.dbss`

| Offset              | Type              | Field              | Notes                                        |
| ------------------- | ----------------- | ------------------ | -------------------------------------------- |
| `+0x00`             | char[4]           | magic              | `PABR`                                       |
| `+0x04`             | u32               | count              | Equals the main file's `count`               |
| `+0x08`             | Offset Row[count] | entries            | Key order                                    |
| `entries+0x00`      | String Table      | string_table       | Present but empty                            |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`            |
| `string_table+0x04` | u32               | zero               | `0`                                          |

### Offset Row (9 bytes)

| Offset  | Type | Field  | Notes                                         |
| ------- | ---- | ------ | --------------------------------------------- |
| `+0x00` | u8   | key    | The record's `key`                            |
| `+0x01` | u32  | offset | Start of the record; the first is `5`         |
| `+0x05` | u32  | size   | Record size; each record ends where the next starts |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 5

The record has no `console_desc_kr`.

### Record (variable: 96 bytes + texts and contents groups)

| Offset                                | Type                         | Field                                | Notes |
| ------------------------------------- | ---------------------------- | ------------------------------------ | ----- |
| `+0x00` | u8 | key | |
| `+0x01` | str16 | name_kr | |
| `name_kr+0x00` | u32 | max_exp | |
| `name_kr+0x04` | u32 | add_exp_for_check | |
| `name_kr+0x08` | u64 | base_price | |
| `name_kr+0x10` | u32 | add_mating_rate | |
| `name_kr+0x14` | u8 | is_learn_from_item | |
| `name_kr+0x15` | str16 | icon_path | |
| `icon_path+0x00` | str16 | desc_kr | |
| `desc_kr+0x00` | str16 | desc2_kr | |
| `desc2_kr+0x00` | str16 | training_skill_characters | |
| `training_skill_characters+0x00` | u8 | is_market_filter | |
| `training_skill_characters+0x01` | u32 | contents_group_count | |
| `training_skill_characters+0x05` | u32[contents_group_count] | contents_group_key_hashes | |
| `contents_group_key_hashes+0x00` | str16 | unknown_contents_group_key_hashes_00 | |
| `unknown_contents_group_key_hashes_00+0x00` | str16 | condition_desc | |
| `condition_desc+0x00` | u8 | vehicle_skill_lock | |
| `condition_desc+0x01` | u32 | text_no | |
| `condition_desc+0x05` | u32 | skill_order | |
| `condition_desc+0x09` | u32 | need_life_level_for_auto_skill | |

## Layout 4

The record also has no `need_life_level_for_auto_skill`.

### Record (variable: 92 bytes + texts and contents groups)

| Offset                                | Type                         | Field                                | Notes |
| ------------------------------------- | ---------------------------- | ------------------------------------ | ----- |
| `+0x00` | u8 | key | |
| `+0x01` | str16 | name_kr | |
| `name_kr+0x00` | u32 | max_exp | |
| `name_kr+0x04` | u32 | add_exp_for_check | |
| `name_kr+0x08` | u64 | base_price | |
| `name_kr+0x10` | u32 | add_mating_rate | |
| `name_kr+0x14` | u8 | is_learn_from_item | |
| `name_kr+0x15` | str16 | icon_path | |
| `icon_path+0x00` | str16 | desc_kr | |
| `desc_kr+0x00` | str16 | desc2_kr | |
| `desc2_kr+0x00` | str16 | training_skill_characters | |
| `training_skill_characters+0x00` | u8 | is_market_filter | |
| `training_skill_characters+0x01` | u32 | contents_group_count | |
| `training_skill_characters+0x05` | u32[contents_group_count] | contents_group_key_hashes | |
| `contents_group_key_hashes+0x00` | str16 | unknown_contents_group_key_hashes_00 | |
| `unknown_contents_group_key_hashes_00+0x00` | str16 | condition_desc | |
| `condition_desc+0x00` | u8 | vehicle_skill_lock | |
| `condition_desc+0x01` | u32 | text_no | |
| `condition_desc+0x05` | u32 | skill_order | |

## Layout 3

The file is the records alone, without a count, and the index names their keys
too. The records are in no key order up to client 1364.

### File Layout

| Offset  | Type          | Field   | Notes                    |
| ------- | ------------- | ------- | ------------------------ |
| `+0x00` | Record[..end] | records | Back to back, up to EOF  |

## Layout 2

The record ends with one u32, `0` on all of them. It is `text_no` or
`skill_order`, the two fields Layout 3 has there.

### Record (variable: 88 bytes + texts and contents groups)

| Offset                                | Type                         | Field                                | Notes |
| ------------------------------------- | ---------------------------- | ------------------------------------ | ----- |
| `+0x00` | u8 | key | |
| `+0x01` | str16 | name_kr | |
| `name_kr+0x00` | u32 | max_exp | |
| `name_kr+0x04` | u32 | add_exp_for_check | |
| `name_kr+0x08` | u64 | base_price | |
| `name_kr+0x10` | u32 | add_mating_rate | |
| `name_kr+0x14` | u8 | is_learn_from_item | |
| `name_kr+0x15` | str16 | icon_path | |
| `icon_path+0x00` | str16 | desc_kr | |
| `desc_kr+0x00` | str16 | desc2_kr | |
| `desc2_kr+0x00` | str16 | training_skill_characters | |
| `training_skill_characters+0x00` | u8 | is_market_filter | |
| `training_skill_characters+0x01` | u32 | contents_group_count | |
| `training_skill_characters+0x05` | u32[contents_group_count] | contents_group_key_hashes | |
| `contents_group_key_hashes+0x00` | str16 | unknown_contents_group_key_hashes_00 | |
| `unknown_contents_group_key_hashes_00+0x00` | str16 | condition_desc | |
| `condition_desc+0x00` | u8 | vehicle_skill_lock | |
| `condition_desc+0x01` | u32 | unknown_condition_desc_01 | |

## Layout 1

The record ends with `vehicle_skill_lock`.

### Record (variable: 84 bytes + texts and contents groups)

| Offset                                | Type                         | Field                                | Notes |
| ------------------------------------- | ---------------------------- | ------------------------------------ | ----- |
| `+0x00` | u8 | key | |
| `+0x01` | str16 | name_kr | |
| `name_kr+0x00` | u32 | max_exp | |
| `name_kr+0x04` | u32 | add_exp_for_check | |
| `name_kr+0x08` | u64 | base_price | |
| `name_kr+0x10` | u32 | add_mating_rate | |
| `name_kr+0x14` | u8 | is_learn_from_item | |
| `name_kr+0x15` | str16 | icon_path | |
| `icon_path+0x00` | str16 | desc_kr | |
| `desc_kr+0x00` | str16 | desc2_kr | |
| `desc2_kr+0x00` | str16 | training_skill_characters | |
| `training_skill_characters+0x00` | u8 | is_market_filter | |
| `training_skill_characters+0x01` | u32 | contents_group_count | |
| `training_skill_characters+0x05` | u32[contents_group_count] | contents_group_key_hashes | |
| `contents_group_key_hashes+0x00` | str16 | unknown_contents_group_key_hashes_00 | |
| `unknown_contents_group_key_hashes_00+0x00` | str16 | condition_desc | |
| `condition_desc+0x00` | u8 | vehicle_skill_lock | |

## Field Names

The names follow the `VehicleSkill_Table` sheet of the version 1784 server
datasheets, matched value by value against client 1784 (76 records, every
one in the sheet) and the 76 client 3474 records in the sheet:

| Column | Field | Equal (client 1784) | Equal (client 3474) |
| ------ | ----- | ------------------- | ------------------- |
| `Index`, `Name`, `Icon` | `key`, `name_kr`, `icon_path` | 76 | 76 |
| `MaxExp`, `AddMatingRate`, `IsLearnFromItem` | `max_exp`, `add_mating_rate`, `is_learn_from_item` | 76 | 76 |
| `AddExpForCheck` | `add_exp_for_check` | 76 | 72 |
| `basePrice` | `base_price` | 76 | 12 |
| `Desc`, `Desc2`, `ConsoleDesc` | `desc_kr`, `desc2_kr`, `console_desc_kr` | 76 | 65, 61, 63 |
| `IsTrainingSkill` | `training_skill_characters` | 76 | 76 |
| `isMarketFilter` | `is_market_filter` | 76 | 76 |
| `ContentsGroupKey` (comma list) | `contents_group_key_hashes`, by `key_hash` | 76 | 76 |
| `ConditionDesc`, `VehicleSkillLock` | `condition_desc`, `vehicle_skill_lock` | 76 | 76 |
| `isSkillOrder` | `skill_order` | 76 | 68 |
| `LifeExperienceLevForAutoSkill` | `need_life_level_for_auto_skill` | 71 | 71 |

`key_hash` is the client's contents group key hash
([contentsgroupoptionstaticstatusmanager.bss](../bss/contentsgroupoptionstaticstatusmanager_bss.md#key-hash)):
`ContentsGroupKey` `284,80` is stored as the two hashes of `"284"` and
`"80"`, and an empty cell as the hash of `"0"`.

`need_life_level_for_auto_skill` is 41 on client 1784 and 31 on client 3474 for
Sprint (4), `빠른발걸음` (22), `빠른 뛰기` (28), `숲의 질주` (55) and `달려달려` (62); the sheet
and a private server's own compiled file hold 0 there. The client Lua confirms
the field: the horse stamina widget (`horsemp`, `panel_widget_horsemp_renew`)
blocks auto-sprint while the player's life level is below
`vehicleProxy:getNeedLifeLevelForAutoSkill(skillKey)`
(`LUA_AUTOSPRINT_CANNOTUSE`).

`skill_order` holds the column `isSkillOrder`, which is a number, not a flag:
the 15 ship skills on client 3474 run 101 to 115, the 10 on client 1784
101 to 110, and the new skills moved the old ones (Ram 101 on both,
`급발진` 105 on client 1784 and 108 on client 3474). `training_skill_characters` holds the column
`IsTrainingSkill`, a text list of servant character IDs (9989 and 9889 are
the male and female Arduanatt); the servant windows hide skills whose
wrapper says `isTrainingSkill()`. The client 3474 text misses are rewrites
of the descriptions and key hints; the price and EXP misses are rebalances.

The sheet's `PriceRate_0` to `PriceRate_2` (1,000,000 on every row) have no
field.

## Notes

- Client 1784 has the same layout with 76 records; 30 skills were added by
  client 3474.
- `max_key_plus_one` follows the keys and not `count`. Checked in the game code
  of client 1784: adding a record sets it from the record's key. On client
  1832 it is `87` with 83 records and highest key `86`, on client 3561 `129`
  with 127 records and highest key `128`. It equals the byte of
  [vehicleskillcount.dbss](vehicleskillcount_dbss.md) on every client from
  1346 on.
- `text_no` is the row the client opens when it runs with split language
  files (game code of client 1784).
- The skills each servant can learn are in
  [vehicleskillowner.dbss](vehicleskillowner_dbss.md).
- Nothing in the file names its layout. The parser reads it with the first
  layout, in client order, whose records end at the end of the file. A field
  the layout does not hold is empty.

## Open Questions

### What the Empty Text Holds

`unknown_contents_group_key_hashes_00` is a text that is empty on every record
of every checked client. No sheet column fills it, in the client's sheet loader
or in the version 1784 server's.
