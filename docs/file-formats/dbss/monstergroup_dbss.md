# `monstergroup.dbss` Format

## Purpose

Monster groups: per group key a list of monster character keys, each with a
`percent` on the 1,000,000 = 100% scale. The groups are hunting zones: on
client 3474, 29 of the 35 groups with members have every member in one
[`dropuihuntinggroundinfo.bss`](../bss/dropuihuntinggroundinfo_bss.md) hunting ground
(see Notes). The file stores no hunting ground itself; the Hunting Grounds
column shows the zones that list a member (see Hunting Grounds Column).
`monstergroupoffset.dbss` is required to address the variable-length records.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records                                | Row bytes |
| ------ | -------------- | ------------------------- | ----- | -------------------------------------- | --------- |
| 2      | 3561 and later | `monstergroup.dbss`       | 1,772 | 36 Record, 36 Group Record, 185 Member | 8         |
| 2      | 3561 and later | `monstergroupoffset.dbss` | 364   | 36 Offset Row                          | 10        |
| 1      | 1346 to 3537   | `monstergroup.dbss`       | 1,402 | 185 Member, 36 Group Record, 36 Record | 6         |
| 1      | 1346 to 3537   | `monstergroupoffset.dbss` | 364   | 36 Offset Row                          | 10        |

| Layout | File                      | Known            | Unknown    |
| ------ | ------------------------- | ---------------- | ---------- |
| 2      | `monstergroup.dbss`       | 1,772 B (100.0%) | 0 B (0.0%) |
| 2      | `monstergroupoffset.dbss` | 364 B (100.0%)   | 0 B (0.0%) |
| 1      | `monstergroup.dbss`       | 1,402 B (100.0%) | 0 B (0.0%) |
| 1      | `monstergroupoffset.dbss` | 364 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `f7e5a8cc302b`  |
| 3561   | Layout 2             | `f7e5a8cc302b`  |
| 3537   | Layout 1             | `f7e5a8cc302b`  |
| 3483   | Layout 1             | `f7e5a8cc302b`  |
| 3482   | Layout 1             | `f7e5a8cc302b`  |
| 3474   | Layout 1             | `f7e5a8cc302b`  |
| 3473   | Layout 1             | `f7e5a8cc302b`  |
| 3464   | Layout 1             | `f7e5a8cc302b`  |
| 3458   | Layout 1             | `f7e5a8cc302b`  |
| 3454   | Layout 1             | `f7e5a8cc302b`  |
| 3444   | Layout 1             | `f7e5a8cc302b`  |
| 3435   | Layout 1             | `f7e5a8cc302b`  |
| 3426   | Layout 1             | `f7e5a8cc302b`  |
| 3418   | Layout 1             | `f7e5a8cc302b`  |
| 3412   | Layout 1             | `f7e5a8cc302b`  |
| 3402   | Layout 1             | `f7e5a8cc302b`  |
| 3396   | Layout 1             | `f7e5a8cc302b`  |
| 3387   | Layout 1             | `f7e5a8cc302b`  |
| 3381   | Layout 1             | `f7e5a8cc302b`  |
| 3373   | Layout 1             | `f7e5a8cc302b`  |
| 3364   | Layout 1             | `f7e5a8cc302b`  |
| 3356   | Layout 1             | `f7e5a8cc302b`  |
| 3349   | Layout 1             | `f7e5a8cc302b`  |
| 3342   | Layout 1             | `f7e5a8cc302b`  |
| 3335   | Layout 1             | `f7e5a8cc302b`  |
| 3326   | Layout 1             | `f7e5a8cc302b`  |
| 3321   | Layout 1             | `f7e5a8cc302b`  |
| 3314   | Layout 1             | `f7e5a8cc302b`  |
| 3303   | Layout 1             | `f7e5a8cc302b`  |
| 3302   | Layout 1             | `f7e5a8cc302b`  |
| 3293   | Layout 1             | `f7e5a8cc302b`  |
| 3283   | Layout 1             | `f7e5a8cc302b`  |
| 3275   | Layout 1             | `f7e5a8cc302b`  |
| 3267   | Layout 1             | `f7e5a8cc302b`  |
| 3258   | Layout 1             | `f7e5a8cc302b`  |
| 3251   | Layout 1             | `f7e5a8cc302b`  |
| 3242   | Layout 1             | `f7e5a8cc302b`  |
| 3235   | Layout 1             | `f7e5a8cc302b`  |
| 3229   | Layout 1             | `f7e5a8cc302b`  |
| 3212   | Layout 1             | `f7e5a8cc302b`  |
| 3203   | Layout 1             | `f7e5a8cc302b`  |
| 3193   | Layout 1             | `f7e5a8cc302b`  |
| 3186   | Layout 1             | `f7e5a8cc302b`  |
| 3177   | Layout 1             | `f7e5a8cc302b`  |
| 3169   | Layout 1             | `f7e5a8cc302b`  |
| 3158   | Layout 1             | `f7e5a8cc302b`  |
| 3151   | Layout 1             | `f7e5a8cc302b`  |
| 3144   | Layout 1             | `f7e5a8cc302b`  |
| 3133   | Layout 1             | `f7e5a8cc302b`  |
| 3125   | Layout 1             | `f7e5a8cc302b`  |
| 3118   | Layout 1             | `f7e5a8cc302b`  |
| 3111   | Layout 1             | `f7e5a8cc302b`  |
| 3103   | Layout 1             | `f7e5a8cc302b`  |
| 3095   | Layout 1             | `f7e5a8cc302b`  |
| 3086   | Layout 1             | `f7e5a8cc302b`  |
| 3072   | Layout 1             | `f7e5a8cc302b`  |
| 3062   | Layout 1             | `f7e5a8cc302b`  |
| 3052   | Layout 1             | `f7e5a8cc302b`  |
| 3045   | Layout 1             | `f7e5a8cc302b`  |
| 3037   | Layout 1             | `f7e5a8cc302b`  |
| 3030   | Layout 1             | `f7e5a8cc302b`  |
| 3021   | Layout 1             | `f7e5a8cc302b`  |
| 3012   | Layout 1             | `f7e5a8cc302b`  |
| 3002   | Layout 1             | `f7e5a8cc302b`  |
| 2995   | Layout 1             | `f7e5a8cc302b`  |
| 2987   | Layout 1             | `f7e5a8cc302b`  |
| 2978   | Layout 1             | `f7e5a8cc302b`  |
| 2970   | Layout 1             | `f7e5a8cc302b`  |
| 2959   | Layout 1             | `f7e5a8cc302b`  |
| 2951   | Layout 1             | `f7e5a8cc302b`  |
| 2942   | Layout 1             | `f7e5a8cc302b`  |
| 2935   | Layout 1             | `f7e5a8cc302b`  |
| 2932   | Layout 1             | `f7e5a8cc302b`  |
| 2923   | Layout 1             | `f7e5a8cc302b`  |
| 2919   | Layout 1             | `f7e5a8cc302b`  |
| 2907   | Layout 1             | `f7e5a8cc302b`  |
| 2900   | Layout 1             | `f7e5a8cc302b`  |
| 2891   | Layout 1             | `f7e5a8cc302b`  |
| 2882   | Layout 1             | `f7e5a8cc302b`  |
| 2872   | Layout 1             | `f7e5a8cc302b`  |
| 2863   | Layout 1             | `f7e5a8cc302b`  |
| 2855   | Layout 1             | `f7e5a8cc302b`  |
| 2849   | Layout 1             | `f7e5a8cc302b`  |
| 2844   | Layout 1             | `f7e5a8cc302b`  |
| 2834   | Layout 1             | `f7e5a8cc302b`  |
| 2825   | Layout 1             | `f7e5a8cc302b`  |
| 2819   | Layout 1             | `f7e5a8cc302b`  |
| 2811   | Layout 1             | `f7e5a8cc302b`  |
| 2803   | Layout 1             | `f7e5a8cc302b`  |
| 2794   | Layout 1             | `f7e5a8cc302b`  |
| 2783   | Layout 1             | `f7e5a8cc302b`  |
| 2774   | Layout 1             | `f7e5a8cc302b`  |
| 2765   | Layout 1             | `f7e5a8cc302b`  |
| 2756   | Layout 1             | `f7e5a8cc302b`  |
| 2750   | Layout 1             | `f7e5a8cc302b`  |
| 2743   | Layout 1             | `f7e5a8cc302b`  |
| 2736   | Layout 1             | `f7e5a8cc302b`  |
| 2726   | Layout 1             | `f7e5a8cc302b`  |
| 2717   | Layout 1             | `f7e5a8cc302b`  |
| 2709   | Layout 1             | `f7e5a8cc302b`  |
| 2703   | Layout 1             | `f7e5a8cc302b`  |
| 2695   | Layout 1             | `f7e5a8cc302b`  |
| 2684   | Layout 1             | `f7e5a8cc302b`  |
| 2672   | Layout 1             | `f7e5a8cc302b`  |
| 2665   | Layout 1             | `f7e5a8cc302b`  |
| 2657   | Layout 1             | `f7e5a8cc302b`  |
| 2649   | Layout 1             | `f7e5a8cc302b`  |
| 2644   | Layout 1             | `f7e5a8cc302b`  |
| 2637   | Layout 1             | `f7e5a8cc302b`  |
| 2629   | Layout 1             | `f7e5a8cc302b`  |
| 2619   | Layout 1             | `f7e5a8cc302b`  |
| 2612   | Layout 1             | `f7e5a8cc302b`  |
| 2606   | Layout 1             | `f7e5a8cc302b`  |
| 2602   | Layout 1             | `f7e5a8cc302b`  |
| 2601   | Layout 1             | `f7e5a8cc302b`  |
| 2592   | Layout 1             | `f7e5a8cc302b`  |
| 2583   | Layout 1             | `f7e5a8cc302b`  |
| 2575   | Layout 1             | `f7e5a8cc302b`  |
| 2567   | Layout 1             | `f7e5a8cc302b`  |
| 2560   | Layout 1             | `f7e5a8cc302b`  |
| 2553   | Layout 1             | `f7e5a8cc302b`  |
| 2545   | Layout 1             | `f7e5a8cc302b`  |
| 2538   | Layout 1             | `f7e5a8cc302b`  |
| 2529   | Layout 1             | `f7e5a8cc302b`  |
| 2519   | Layout 1             | `f7e5a8cc302b`  |
| 2513   | Layout 1             | `f7e5a8cc302b`  |
| 2510   | Layout 1             | `f7e5a8cc302b`  |
| 2507   | Layout 1             | `f7e5a8cc302b`  |
| 2503   | Layout 1             | `f7e5a8cc302b`  |
| 2498   | Layout 1             | `f7e5a8cc302b`  |
| 2492   | Layout 1             | `f7e5a8cc302b`  |
| 2487   | Layout 1             | `f7e5a8cc302b`  |
| 2480   | Layout 1             | `f7e5a8cc302b`  |
| 2474   | Layout 1             | `f7e5a8cc302b`  |
| 2468   | Layout 1             | `f7e5a8cc302b`  |
| 2460   | Layout 1             | `f7e5a8cc302b`  |
| 2453   | Layout 1             | `f7e5a8cc302b`  |
| 2444   | Layout 1             | `f7e5a8cc302b`  |
| 2438   | Layout 1             | `f7e5a8cc302b`  |
| 2434   | Layout 1             | `f7e5a8cc302b`  |
| 2429   | Layout 1             | `f7e5a8cc302b`  |
| 2421   | Layout 1             | `f7e5a8cc302b`  |
| 2414   | Layout 1             | `f7e5a8cc302b`  |
| 2407   | Layout 1             | `f7e5a8cc302b`  |
| 2401   | Layout 1             | `f7e5a8cc302b`  |
| 2397   | Layout 1             | `f7e5a8cc302b`  |
| 2393   | Layout 1             | `f7e5a8cc302b`  |
| 2384   | Layout 1             | `f7e5a8cc302b`  |
| 2378   | Layout 1             | `f7e5a8cc302b`  |
| 2372   | Layout 1             | `f7e5a8cc302b`  |
| 2358   | Layout 1             | `f7e5a8cc302b`  |
| 2352   | Layout 1             | `f7e5a8cc302b`  |
| 2347   | Layout 1             | `f7e5a8cc302b`  |
| 2343   | Layout 1             | `f7e5a8cc302b`  |
| 2335   | Layout 1             | `f7e5a8cc302b`  |
| 2327   | Layout 1             | `f7e5a8cc302b`  |
| 2324   | Layout 1             | `f7e5a8cc302b`  |
| 2319   | Layout 1             | `f7e5a8cc302b`  |
| 2313   | Layout 1             | `f7e5a8cc302b`  |
| 2308   | Layout 1             | `f7e5a8cc302b`  |
| 2302   | Layout 1             | `f7e5a8cc302b`  |
| 2295   | Layout 1             | `f7e5a8cc302b`  |
| 2290   | Layout 1             | `f7e5a8cc302b`  |
| 2284   | Layout 1             | `f7e5a8cc302b`  |
| 2276   | Layout 1             | `f7e5a8cc302b`  |
| 2269   | Layout 1             | `f7e5a8cc302b`  |
| 2259   | Layout 1             | `f7e5a8cc302b`  |
| 2250   | Layout 1             | `f7e5a8cc302b`  |
| 2243   | Layout 1             | `f7e5a8cc302b`  |
| 2235   | Layout 1             | `f7e5a8cc302b`  |
| 2229   | Layout 1             | `f7e5a8cc302b`  |
| 2224   | Layout 1             | `f7e5a8cc302b`  |
| 2218   | Layout 1             | `f7e5a8cc302b`  |
| 2215   | Layout 1             | `f7e5a8cc302b`  |
| 2207   | Layout 1             | `f7e5a8cc302b`  |
| 2203   | Layout 1             | `f7e5a8cc302b`  |
| 2196   | Layout 1             | `f7e5a8cc302b`  |
| 2192   | Layout 1             | `f7e5a8cc302b`  |
| 2189   | Layout 1             | `f7e5a8cc302b`  |
| 2183   | Layout 1             | `f7e5a8cc302b`  |
| 2179   | Layout 1             | `f7e5a8cc302b`  |
| 2171   | Layout 1             | `f7e5a8cc302b`  |
| 2163   | Layout 1             | `f7e5a8cc302b`  |
| 2156   | Layout 1             | `f7e5a8cc302b`  |
| 2151   | Layout 1             | `f7e5a8cc302b`  |
| 2147   | Layout 1             | `f7e5a8cc302b`  |
| 2142   | Layout 1             | `f7e5a8cc302b`  |
| 2138   | Layout 1             | `f7e5a8cc302b`  |
| 2134   | Layout 1             | `f7e5a8cc302b`  |
| 2130   | Layout 1             | `f7e5a8cc302b`  |
| 2122   | Layout 1             | `f7e5a8cc302b`  |
| 2107   | Layout 1             | `f7e5a8cc302b`  |
| 2098   | Layout 1             | `f7e5a8cc302b`  |
| 2089   | Layout 1             | `f7e5a8cc302b`  |
| 2081   | Layout 1             | `f7e5a8cc302b`  |
| 2073   | Layout 1             | `f7e5a8cc302b`  |
| 2067   | Layout 1             | `f7e5a8cc302b`  |
| 2063   | Layout 1             | `f7e5a8cc302b`  |
| 2059   | Layout 1             | `f7e5a8cc302b`  |
| 2052   | Layout 1             | `f7e5a8cc302b`  |
| 2044   | Layout 1             | `f7e5a8cc302b`  |
| 2039   | Layout 1             | `f7e5a8cc302b`  |
| 2032   | Layout 1             | `f7e5a8cc302b`  |
| 2025   | Layout 1             | `f7e5a8cc302b`  |
| 2011   | Layout 1             | `f7e5a8cc302b`  |
| 2005   | Layout 1             | `f7e5a8cc302b`  |
| 2000   | Layout 1             | `f7e5a8cc302b`  |
| 1996   | Layout 1             | `f7e5a8cc302b`  |
| 1991   | Layout 1             | `f7e5a8cc302b`  |
| 1985   | Layout 1             | `f7e5a8cc302b`  |
| 1980   | Layout 1             | `f7e5a8cc302b`  |
| 1969   | Layout 1             | `f7e5a8cc302b`  |
| 1964   | Layout 1             | `f7e5a8cc302b`  |
| 1958   | Layout 1             | `f7e5a8cc302b`  |
| 1950   | Layout 1             | `f7e5a8cc302b`  |
| 1945   | Layout 1             | `f7e5a8cc302b`  |
| 1937   | Layout 1             | `f7e5a8cc302b`  |
| 1933   | Layout 1             | `f7e5a8cc302b`  |
| 1927   | Layout 1             | `f7e5a8cc302b`  |
| 1921   | Layout 1             | `f7e5a8cc302b`  |
| 1914   | Layout 1             | `f7e5a8cc302b`  |
| 1908   | Layout 1             | `f7e5a8cc302b`  |
| 1897   | Layout 1             | `f7e5a8cc302b`  |
| 1892   | Layout 1             | `f7e5a8cc302b`  |
| 1886   | Layout 1             | `f7e5a8cc302b`  |
| 1881   | Layout 1             | `f7e5a8cc302b`  |
| 1871   | Layout 1             | `f7e5a8cc302b`  |
| 1866   | Layout 1             | `f7e5a8cc302b`  |
| 1862   | Layout 1             | `f7e5a8cc302b`  |
| 1854   | Layout 1             | `f7e5a8cc302b`  |
| 1846   | Layout 1             | `f7e5a8cc302b`  |
| 1838   | Layout 1             | `f7e5a8cc302b`  |
| 1832   | Layout 1             | `f7e5a8cc302b`  |
| 1826   | Layout 1             | `f7e5a8cc302b`  |
| 1822   | Layout 1             | `f7e5a8cc302b`  |
| 1818   | Layout 1             | `f7e5a8cc302b`  |
| 1804   | Layout 1             | `f7e5a8cc302b`  |
| 1794   | Layout 1             | `f7e5a8cc302b`  |
| 1790   | Layout 1             | `f7e5a8cc302b`  |
| 1784   | Layout 1             | `f7e5a8cc302b`  |
| 1774   | Layout 1             | `f7e5a8cc302b`  |
| 1771   | Layout 1             | `f7e5a8cc302b`  |
| 1762   | Layout 1             | `f7e5a8cc302b`  |
| 1759   | Layout 1             | `f7e5a8cc302b`  |
| 1754   | Layout 1             | `f7e5a8cc302b`  |
| 1749   | Layout 1             | `f7e5a8cc302b`  |
| 1743   | Layout 1             | `f7e5a8cc302b`  |
| 1737   | Layout 1             | `f7e5a8cc302b`  |
| 1731   | Layout 1             | `f7e5a8cc302b`  |
| 1725   | Layout 1             | `f7e5a8cc302b`  |
| 1717   | Layout 1             | `f7e5a8cc302b`  |
| 1710   | Layout 1             | `f7e5a8cc302b`  |
| 1704   | Layout 1             | `f7e5a8cc302b`  |
| 1698   | Layout 1             | `f7e5a8cc302b`  |
| 1690   | Layout 1             | `f7e5a8cc302b`  |
| 1685   | Layout 1             | `f7e5a8cc302b`  |
| 1680   | Layout 1             | `f7e5a8cc302b`  |
| 1674   | Layout 1             | `f7e5a8cc302b`  |
| 1668   | Layout 1             | `f7e5a8cc302b`  |
| 1659   | Layout 1             | `f7e5a8cc302b`  |
| 1649   | Layout 1             | `f7e5a8cc302b`  |
| 1642   | Layout 1             | `f7e5a8cc302b`  |
| 1636   | Layout 1             | `f7e5a8cc302b`  |
| 1628   | Layout 1             | `f7e5a8cc302b`  |
| 1622   | Layout 1             | `f7e5a8cc302b`  |
| 1614   | Layout 1             | `f7e5a8cc302b`  |
| 1608   | Layout 1             | `f7e5a8cc302b`  |
| 1602   | Layout 1             | `f7e5a8cc302b`  |
| 1598   | Layout 1             | `f7e5a8cc302b`  |
| 1594   | Layout 1             | `f7e5a8cc302b`  |
| 1590   | Layout 1             | `f7e5a8cc302b`  |
| 1587   | Layout 1             | `f7e5a8cc302b`  |
| 1584   | Layout 1             | `f7e5a8cc302b`  |
| 1579   | Layout 1             | `f7e5a8cc302b`  |
| 1572   | Layout 1             | `f7e5a8cc302b`  |
| 1565   | Layout 1             | `f7e5a8cc302b`  |
| 1559   | Layout 1             | `f7e5a8cc302b`  |
| 1554   | Layout 1             | `f7e5a8cc302b`  |
| 1547   | Layout 1             | `f7e5a8cc302b`  |
| 1537   | Layout 1             | `f7e5a8cc302b`  |
| 1529   | Layout 1             | `f7e5a8cc302b`  |
| 1524   | Layout 1             | `f7e5a8cc302b`  |
| 1519   | Layout 1             | `f7e5a8cc302b`  |
| 1509   | Layout 1             | `f7e5a8cc302b`  |
| 1506   | Layout 1             | `f7e5a8cc302b`  |
| 1504   | Layout 1             | `f7e5a8cc302b`  |
| 1500   | Layout 1             | `f7e5a8cc302b`  |
| 1493   | Layout 1             | `f7e5a8cc302b`  |
| 1489   | Layout 1             | `f7e5a8cc302b`  |
| 1485   | Layout 1             | `f7e5a8cc302b`  |
| 1481   | Layout 1             | `f7e5a8cc302b`  |
| 1474   | Layout 1             | `f7e5a8cc302b`  |
| 1466   | Layout 1             | `f7e5a8cc302b`  |
| 1462   | Layout 1             | `f7e5a8cc302b`  |
| 1459   | Layout 1             | `f7e5a8cc302b`  |
| 1453   | Layout 1             | `f7e5a8cc302b`  |
| 1450   | Layout 1             | `f7e5a8cc302b`  |
| 1445   | Layout 1             | `f7e5a8cc302b`  |
| 1439   | Layout 1             | `f7e5a8cc302b`  |
| 1433   | Layout 1             | `f7e5a8cc302b`  |
| 1430   | Layout 1             | `f7e5a8cc302b`  |
| 1426   | Layout 1             | `f7e5a8cc302b`  |
| 1421   | Layout 1             | `f7e5a8cc302b`  |
| 1417   | Layout 1             | `f7e5a8cc302b`  |
| 1416   | Layout 1             | `f7e5a8cc302b`  |
| 1409   | Layout 1             | `f7e5a8cc302b`  |
| 1405   | Layout 1             | `f7e5a8cc302b`  |
| 1401   | Layout 1             | `f7e5a8cc302b`  |
| 1396   | Layout 1             | `f7e5a8cc302b`  |
| 1391   | Layout 1             | `f7e5a8cc302b`  |
| 1390   | Layout 1             | `f7e5a8cc302b`  |
| 1386   | Layout 1             | `f7e5a8cc302b`  |
| 1381   | Layout 1             | `f7e5a8cc302b`  |
| 1379   | Layout 1             | `f7e5a8cc302b`  |
| 1372   | Layout 1             | `f7e5a8cc302b`  |
| 1366   | Layout 1             | `f7e5a8cc302b`  |
| 1364   | Layout 1             | `f7e5a8cc302b`  |
| 1363   | Layout 1             | `f7e5a8cc302b`  |
| 1360   | Layout 1             | `f7e5a8cc302b`  |
| 1358   | Layout 1             | `f7e5a8cc302b`  |
| 1355   | Layout 1             | `f7e5a8cc302b`  |
| 1351   | Layout 1             | `f7e5a8cc302b`  |
| 1348   | Layout 1             | `f7e5a8cc302b`  |
| 1346   | Layout 1             | `f7e5a8cc302b`  |
| 1341   | No documented layout | `f7e5a8cc302b`  |
| 1340   | No documented layout | `f7e5a8cc302b`  |
| 1338   | No documented layout | `f7e5a8cc302b`  |
| 1335   | No documented layout | `f7e5a8cc302b`  |
| 1333   | No documented layout | `f7e5a8cc302b`  |
| 1329   | No documented layout | `f7e5a8cc302b`  |
| 1327   | No documented layout | `f7e5a8cc302b`  |
| 1324   | No documented layout | `f7e5a8cc302b`  |
| 1321   | No documented layout | `f7e5a8cc302b`  |
| 1319   | No documented layout | `f7e5a8cc302b`  |
| 1318   | No documented layout | `f7e5a8cc302b`  |
| 1316   | No documented layout | `f7e5a8cc302b`  |
| 1313   | No documented layout | `f7e5a8cc302b`  |
| 1311   | No documented layout | `f7e5a8cc302b`  |
| 1309   | No documented layout | `f7e5a8cc302b`  |
| 1304   | No documented layout | `f7e5a8cc302b`  |
| 1292   | No documented layout | `f7e5a8cc302b`  |
| 1286   | No documented layout | `f7e5a8cc302b`  |
| 1280   | No documented layout | `f7e5a8cc302b`  |
| 1276   | No file              | `f7e5a8cc302b`  |
| 1267   | No file              | `f7e5a8cc302b`  |
| 1261   | No file              | `f7e5a8cc302b`  |
| 1256   | No file              | `f7e5a8cc302b`  |
| 1250   | No file              | `f7e5a8cc302b`  |
| 1246   | No file              | `f7e5a8cc302b`  |
| 1239   | No file              | `f7e5a8cc302b`  |
| 1230   | No file              | `f7e5a8cc302b`  |
| 1226   | No file              | `f7e5a8cc302b`  |
| 1220   | No file              | `f7e5a8cc302b`  |
| 1217   | No file              | `f7e5a8cc302b`  |
| 1211   | No file              | `f7e5a8cc302b`  |
| 1210   | No file              | `f7e5a8cc302b`  |
| 1208   | No file              | `f7e5a8cc302b`  |
| 1203   | No file              | `f7e5a8cc302b`  |
| 1197   | No file              | `f7e5a8cc302b`  |
| 1194   | No file              | `f7e5a8cc302b`  |
| 1192   | No file              | `f7e5a8cc302b`  |
| 1187   | No file              | `f7e5a8cc302b`  |
| 1183   | No file              | `f7e5a8cc302b`  |
| 1177   | No file              | `f7e5a8cc302b`  |
| 1173   | No file              | `f7e5a8cc302b`  |
| 1167   | No file              | `f7e5a8cc302b`  |
| 1164   | No file              | `f7e5a8cc302b`  |
| 1156   | No file              | `f7e5a8cc302b`  |
| 1149   | No file              | `f7e5a8cc302b`  |
| 1144   | No file              | `f7e5a8cc302b`  |
| 1137   | No file              | `f7e5a8cc302b`  |
| 1132   | No file              | `f7e5a8cc302b`  |
| 1127   | No file              | `f7e5a8cc302b`  |
| 1122   | No file              | `f7e5a8cc302b`  |
| 1118   | No file              | `f7e5a8cc302b`  |
| 1114   | No file              | `f7e5a8cc302b`  |
| 1109   | No file              | `f7e5a8cc302b`  |
| 1102   | No file              | `f7e5a8cc302b`  |
| 1096   | No file              | `f7e5a8cc302b`  |
| 1088   | No file              | `f7e5a8cc302b`  |
| 1081   | No file              | `f7e5a8cc302b`  |
| 1076   | No file              | `f7e5a8cc302b`  |
| 1069   | No file              | `f7e5a8cc302b`  |
| 1064   | No file              | `f7e5a8cc302b`  |
| 1058   | No file              | `f7e5a8cc302b`  |
| 1051   | No file              | `f7e5a8cc302b`  |
| 1044   | No file              | `f7e5a8cc302b`  |
| 1036   | No file              | `f7e5a8cc302b`  |
| 1026   | No file              | `f7e5a8cc302b`  |
| 1016   | No file              | `f7e5a8cc302b`  |
| 1009   | No file              | `f7e5a8cc302b`  |
| 1005   | No file              | `f7e5a8cc302b`  |
| 1000   | No file              | `f7e5a8cc302b`  |
| 998    | No file              | `f7e5a8cc302b`  |
| 990    | No file              | `f7e5a8cc302b`  |
| 979    | No file              | `f7e5a8cc302b`  |
| 972    | No file              | `f7e5a8cc302b`  |
| 963    | No file              | `f7e5a8cc302b`  |
| 955    | No file              | `f7e5a8cc302b`  |
| 946    | No file              | `f7e5a8cc302b`  |
| 938    | No file              | `f7e5a8cc302b`  |
| 927    | No file              | `f7e5a8cc302b`  |
| 911    | No file              | `f7e5a8cc302b`  |
| 904    | No file              | `f7e5a8cc302b`  |
| 899    | No file              | `f7e5a8cc302b`  |
| 894    | No file              | `f7e5a8cc302b`  |
| 885    | No file              | `f7e5a8cc302b`  |
| 879    | No file              | `f7e5a8cc302b`  |
| 872    | No file              | `f7e5a8cc302b`  |
| 864    | No file              | `f7e5a8cc302b`  |
| 855    | No file              | `f7e5a8cc302b`  |
| 853    | No file              | `f7e5a8cc302b`  |
| 845    | No file              | `f7e5a8cc302b`  |
| 837    | No file              | `f7e5a8cc302b`  |
| 829    | No file              | `f7e5a8cc302b`  |
| 822    | No file              | `f7e5a8cc302b`  |
| 814    | No file              | `f7e5a8cc302b`  |
| 805    | No file              | `f7e5a8cc302b`  |
| 794    | No file              | `f7e5a8cc302b`  |
| 787    | No file              | `f7e5a8cc302b`  |
| 780    | No file              | `f7e5a8cc302b`  |
| 771    | No file              | `f7e5a8cc302b`  |
| 760    | No file              | `f7e5a8cc302b`  |
| 748    | No file              | `f7e5a8cc302b`  |
| 741    | No file              | `f7e5a8cc302b`  |
| 736    | No file              | `f7e5a8cc302b`  |
| 731    | No file              | `f7e5a8cc302b`  |
| 723    | No file              | `f7e5a8cc302b`  |
| 711    | No file              | `f7e5a8cc302b`  |
| 707    | No file              | `f7e5a8cc302b`  |
| 697    | No file              | `f7e5a8cc302b`  |
| 689    | No file              | `f7e5a8cc302b`  |
| 683    | No file              | `f7e5a8cc302b`  |
| 678    | No file              | `f7e5a8cc302b`  |
| 670    | No file              | `f7e5a8cc302b`  |
| 661    | No file              | `f7e5a8cc302b`  |
| 656    | No file              | `f7e5a8cc302b`  |
| 652    | No file              | `f7e5a8cc302b`  |
| 643    | No file              | `f7e5a8cc302b`  |
| 637    | No file              | `f7e5a8cc302b`  |
| 630    | No file              | `f7e5a8cc302b`  |
| 627    | No file              | `f7e5a8cc302b`  |
| 621    | No file              | `f7e5a8cc302b`  |
| 617    | No file              | `f7e5a8cc302b`  |
| 615    | No file              | `f7e5a8cc302b`  |
| 606    | No file              | `f7e5a8cc302b`  |
| 599    | No file              | `f7e5a8cc302b`  |
| 592    | No file              | `f7e5a8cc302b`  |
| 586    | No file              | `f7e5a8cc302b`  |
| 577    | No file              | `f7e5a8cc302b`  |
| 569    | No file              | `f7e5a8cc302b`  |
| 561    | No file              | `f7e5a8cc302b`  |
| 554    | No file              | `f7e5a8cc302b`  |
| 542    | No file              | `f7e5a8cc302b`  |
| 532    | No file              | `f7e5a8cc302b`  |
| 531    | No file              | `f7e5a8cc302b`  |
| 526    | No file              | `f7e5a8cc302b`  |
| 521    | No file              | `f7e5a8cc302b`  |
| 517    | No file              | `f7e5a8cc302b`  |
| 510    | No file              | `f7e5a8cc302b`  |
| 508    | No file              | `f7e5a8cc302b`  |
| 504    | No file              | `f7e5a8cc302b`  |
| 497    | No file              | `f7e5a8cc302b`  |
| 491    | No file              | `f7e5a8cc302b`  |
| 485    | No file              | `f7e5a8cc302b`  |
| 478    | No file              | `f7e5a8cc302b`  |
| 472    | No file              | `f7e5a8cc302b`  |
| 466    | No file              | `f7e5a8cc302b`  |
| 457    | No file              | `f7e5a8cc302b`  |
| 452    | No file              | `f7e5a8cc302b`  |
| 449    | No file              | `f7e5a8cc302b`  |
| 435    | No file              | `f7e5a8cc302b`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                      |
| ------------------------- | -------- | --------------------------------------------------------- |
| `monstergroupoffset.dbss` | Required | Bare u16-keyed index: group key -> record offset and size |
| `languagedata_en.loc`     | Optional | Monster names, LOC type 6 at `str_id1` = `character_key`; hunting ground names, LOC type 116 |
| [`dropuihuntinggroundinfo.bss`](../bss/dropuihuntinggroundinfo_bss.md) | Optional | The hunting grounds that list each member, through the `CHARACTER_HUNTING_GROUNDS` and `HUNTING_GROUND_NAME_KR` lookup indexes |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset  | Type          | Field   | Notes                                  |
| ------- | ------------- | ------- | -------------------------------------- |
| `+0x00` | u32           | count   | Same count as the offset table         |
| `+0x04` | Record[count] | records | See Record; in offset-table order      |

The records end exactly at the end of the file.

### Record (variable: 2 bytes + group)

Each record is preceded by a copy of its u16 key. The offset of a row points
past that copy, at the group's own key, as in
[`worldmapmonster.dbss`](worldmapmonster_dbss.md).

| Offset  | Type         | Field      | Notes                                                    |
| ------- | ------------ | ---------- | -------------------------------------------------------- |
| `+0x00` | u16          | key_prefix | Copy of the group's `group_key`                          |
| `+0x02` | Group Record | group      | `size` bytes of the offset row; the offset row points here |

### Group Record (variable: 6 bytes + members)

| Offset  | Type                  | Field        | Notes                                              |
| ------- | --------------------- | ------------ | -------------------------------------------------- |
| `+0x00` | u16                   | group_key    | Same as the offset row `group_key`                 |
| `+0x02` | u32                   | member_count | Number of members; `0` on group 18 (client 3474)   |
| `+0x06` | Member[member_count]  | members      | See Member; ascending `character_key` in every group |

`6 + 8 * member_count` equals the offset row `size` on every record.

### Member (8 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | character_key | Monster character key; LOC type 6 names it                            |
| `+0x04` | u32  | percent       | On the 1,000,000 = 100% scale; `1,000,000` on the last member of every group, see `percent` Values |

### `monstergroupoffset.dbss`

No magic and no trailer (`parse_bare_offset_rows()`).

| Offset  | Type              | Field | Notes          |
| ------- | ----------------- | ----- | -------------- |
| `+0x00` | u32               | count | Number of rows |
| `+0x04` | Offset Row[count] | rows  | See Offset Row |

The rows are in file order, which is not key order: on client 3474 the keys
run 36 to 32, 15 to 1, then 31 to 16.

### Offset Row (10 bytes)

| Offset  | Type | Field     | Notes                                                        |
| ------- | ---- | --------- | ------------------------------------------------------------ |
| `+0x00` | u16  | group_key | Group key                                                    |
| `+0x02` | u32  | offset    | Start of the group record in `monstergroup.dbss`, past the key copy |
| `+0x06` | u32  | size      | Length of the group record, the key copy left out           |

## Layout 1

`character_key` is a u16, so the offset row `size` is `6 + 6 * member_count`.

### Member (6 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | percent | |

## `percent` Values

Each member's `percent` is `1,000,000 / k` rounded, where `k` counts the
members from this one to the end of the group (within 2 on all 185 members,
client 3474). A group of five stores `200,000`, `250,000`, `333,334`,
`500,001`, `1,000,000`. Picking each member in list order with its own
chance, and moving on when it is not picked, gives every member the same
chance of `1 / member_count`. Read as cumulative chances, the values would
have to rise by equal steps (`200,000`, `400,000` ...); they do not.

## Hunting Grounds Column

The Hunting Grounds column lists every
[`dropuihuntinggroundinfo.bss`](../bss/dropuihuntinggroundinfo_bss.md) hunting
ground whose `monster_ids` hold at least one member of the group, in
ascending hunting ground key order. It picks no best match and shows no
member counts: a group whose members appear in two zones shows both. Each
zone shows its name as stored, LOC type 116 (`Lv. 51 Abandoned Iron Mine`,
the level is part of the name), else the Korean string table name, else the
key, and links to its row in the `dropuihuntinggroundinfo.bss` view. The
cell shows three zones and a hoverable `... (+N)`; `hunting_grounds` keeps
every name for search and CSV export and `hunting_ground_keys` the keys. A
group whose members appear in no zone shows `-`.

The handler reads the zones from the `CHARACTER_HUNTING_GROUNDS` lookup index
(character key -> hunting ground keys, see `docs/handler.md`), so the table
opens no companion for them.

## Field Names

The fields are named from the `MonsterGroup` sheet of the version 1784 server
datasheets (columns `Group`, `Character`, `Percent`). All 185 (group,
character) pairs of client 3474 are sheet rows, and all 185 have the same
`Percent`. The sheet has 188 rows; the 3 extra are group 18 (`21035` to
`21037`, the Basilisk Den monsters), which has no members in the client file
on clients 1784 and 3474. None of the three keys has a `characterstatic.dbss`
row on either client, so the client build leaves out members whose character
it does not ship.

The `.xlsm` copy of the sheet has two note columns that are not compiled:
`#GroupName`, a hunting zone name per group (`폐철광산`, Abandoned Iron Mine,
for group 2; group 1 is `세렌디아 북부 평원 (테스트용)`, marked as a test
group), and `#MonsterName`. The 2016 client has no monster group table: its
PDB holds `gc::KillMonsterGroup` (the quest condition) but no
`gc::MonsterGroup*` struct or loader.

## Regions per Group

The regions whose `MonsterGroupForTotem` column in the `Region_Table` sheet
(client 1784) names each group. Region names and territories come from
[`regioninfo.bss`](../bss/regioninfo_bss.md) on client 3474. No region names groups
1 (the Altar Imp test group), 5 (Helm) or 9 (Shultz Guard).

| Group | Regions                                                                                         | Territory  | Members                                     |
| ----: | ----------------------------------------------------------------------------------------------- | ---------- | ------------------------------------------- |
| 2     | 211 Abandoned Iron Mine, 555 Rhutum District, 556 Saunil District, 557 Entrance (same mine)     | Mediah     | Rhutum, Red Orc, Saunil and Khuruto (11)    |
| 3     | 35 Northern Plain of Serendia (Serendia), 213 Manes Hideout                                     | Mediah     | Manes (4)                                   |
| 4     | 214 Wandering Rogue Den                                                                         | Mediah     | Wandering Rogues, Servant of Darkness (4)   |
| 6     | 210 Canyon of Corruption                                                                        | Mediah     | Elric cultists, Decayed Swamp Monster (6)   |
| 7     | 417 Soldier's Cemetery                                                                          | Mediah     | Frenzied and Grudged Skeletons (6)          |
| 8     | 327 Sausan Garrison, 415 Sausan Garrison Wharf                                                  | Mediah     | Sausan soldiers (8)                         |
| 10    | 216 Hasrah Cliff                                                                                | Mediah     | Kamol, Balten, Kukuri, Buruko, Kamel (5)    |
| 11    | 241 Bashim Base, 585 and 674 Pujiya Canyon                                                      | Valencia   | Ohonsey, Terruda and Khala (10)             |
| 12    | 623 Titium Valley                                                                               | Valencia   | Desert Fogans (4)                           |
| 13    | 607 Desert Naga Temple                                                                          | Valencia   | Desert Nagas (3)                            |
| 14    | 603 and 678 Gahaz Bandits' Lair                                                                 | Valencia   | Sandstorm bandits (4)                       |
| 15    | 579 and 631 Cadry Ruins                                                                         | Valencia   | Cadry Fighter, Black Mage, Armored Fighter  |
| 16    | 622 Crescent Shrine, 625 Crescent Mountains                                                     | Valencia   | Crescent Watcher, Follower, Guardian        |
| 17    | 243 Taphtar Plain                                                                               | Valencia   | Centaurus (3)                               |
| 18    | 578 and 630 Gorgo Rock Belt, 632 Basilisk Den, 655 Basilisk Cave                                | Valencia   | none in the client file                     |
| 19    | 691 Pila Ku Jail                                                                                | Valencia   | Pila Ku Jail inmates and warders (6)        |
| 20    | 420 Roud Sulfur Works, 690 Roud Sulfur Mine                                                     | Valencia   | Lava monsters (6)                           |
| 21    | 688 Aakman Temple                                                                               | Valencia   | Aakman (7)                                  |
| 22    | 689 Hystria Ruins                                                                               | Valencia   | Kalqueesh, Vodkhan, Tukars and others (8)   |
| 23    | 736 and 747 Polly's Forest                                                                      | Kamasylvia | Poison mushrooms (5)                        |
| 24    | 728 and 746 Loopy Tree Forest                                                                   | Kamasylvia | Fadus (5)                                   |
| 25    | 708 Navarn Steppe                                                                               | Kamasylvia | Belladonna Elephant, Feather Wolf and others (5) |
| 26    | 711 Manshaum Forest, 723 Manshaum Forest Path                                                   | Kamasylvia | Manshaum (5)                                |
| 27    | 729 and 745 Tooth Fairy Forest                                                                  | Kamasylvia | Forest Ronaros (4)                          |
| 28    | 712 Mirumok Ruins, 722 Mirumok Ruins Entrance                                                   | Kamasylvia | Mirumok, Treants, Voraro (5)                |
| 29    | 739 and 755 Gyfin Rhasia Temple                                                                 | Kamasylvia | Gyfin Rhasia (4)                            |
| 30    | 895 and 934 Tshira Ruins                                                                        | Drieghan   | Tree Hermit, Keepers and others (7)         |
| 31    | 876 and 930 Blood Wolf Settlement                                                               | Drieghan   | Kagtum (6)                                  |
| 32    | 875 and 927 Sherekhan Necropolis                                                                | Drieghan   | Garud, Lateh, Belcadas, Nybrica, Federik    |
| 33    | 948 Protty Cave                                                                                 | Balenos    | Protty, Zera Protty, Kaz Protty             |
| 34    | 952 Sycraia Underwater Ruins                                                                    | Balenos    | Damaged Pirash, Lykin, Kureba               |
| 35    | 949 Sycraia Underwater Ruins                                                                    | Balenos    | Pirash, Lykin, Kureba, Elmermol             |
| 36    | 971 and 977 Star's End                                                                          | Calpheon   | Apostles and Harbingers (6)                 |

Group 3 is the only one that spans two territories: region 35 is in
Serendia, region 213 in Mediah.

## Notes

- The `Region_Table` sheet of the same `DataSheets.bexcel` points 57 regions
  at 33 groups (all but 1, 5 and 9) through its `MonsterGroupForTotem`
  column; see Regions per Group. That column is not in the client
  [`regioninfo.bss`](../bss/regioninfo_bss.md), so on the client nothing links a
  region to its group.
- Group to hunting ground, matched by members against
  [`dropuihuntinggroundinfo.bss`](../bss/dropuihuntinggroundinfo_bss.md) on client
  3474: 29 of the 35 non-empty groups have every member in one hunting ground
  (group 2 in `Lv.51 폐철광산`, 11 of 11). Groups 4 and 12 have all but one
  member in one hunting ground (3 of 4). Groups 1 (Altar Imp and four
  more), 34 (Damaged Pirash and two more), 35 (Pirash and three more) and 36
  (Apostle of Corruption and five more) share no member with any hunting
  ground. Group 6 is the one group with members in two zones: all 6 in
  `Lv. 53 Canyon of Corruption` and 5 of them in `Lv. 53 Elric Shrine`, so
  its Hunting Grounds cell names both. The cell of groups 1, 18, 34, 35 and
  36 is empty.
- `<Violent>` monsters: LOC type 6 gives 111 characters the title prefix
  `<Violent>` (`str_id4` = 1, client 3474), each a separate character key
  with the name of a regular monster. Every member of groups 13, 14, 16,
  19, 21 and 22 has a `<Violent>` character with the same name, and 3 of 4
  members of group 12 do. These seven groups belong to the seven zones that
  LOC type 10 lists as `[Hardcore] Violent ... Teleport` (49502 to 49507,
  49523): Titium Valley, Desert Naga Temple, Gahaz Bandits' Lair, Crescent
  Shrine, Pila Ku Jail, Aakman Temple and Hystria Ruins. In the other groups
  at most 2 members have one.
- The client Lua does not name the file: no `.luac` file of client 3474
  holds the string `monstergroup` or `totem`.
- The bytes are the same on clients 1784 and 3474 (1,402 and 364 bytes).
- The quest condition `killMonsterGroup(group, count)` does not read this
  file: its key is the `character_group` of
  [`characterstatic.dbss`](characterstatic_dbss.md#character-group). The
  2016 `gc::KillMonsterGroup` stores the first argument as
  `_characterGroupKey` (`gc::KeyType<short,-1>`, the type of the
  character's `_groupKey`), and on client 3474 every key of the 878
  `killMonsterGroup` calls in `quest.dbss` and the 16 in
  [`guildquest.dbss`](guildquest_dbss.md) (`84` and `125`) is a
  `character_group` value. The two key sets overlap without matching: Star's
  End is group 36 here and character group 116, and character group 36 is
  the Calpheon Shrine.
- The soul collectors' `monsterGroupKey` (`panel_whereuseitemdirection.luac`)
  is not a key of this file either: it is a `character_group`, see
  [`itemenchant.dbss`](itemenchant_dbss.md#soul-collectors). Bashim is
  group 11 here and character group 70 there.

## Open Questions

### What Reads the Groups

The server column `MonsterGroupForTotem` says a region uses its group for a
totem, and the `percent` values make one member pick with equal chances.
Nothing on the client names the feature: the Lua never names the file, and
the first 40 English LOC matches for `totem` are item names (Manshaum Totem,
Totem of the Sea). Which monster a region's totem spawns or targets, and
whether the client uses the file at all, is open.
