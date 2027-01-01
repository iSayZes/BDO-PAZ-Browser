# `skill.dbss` Format

## Purpose

The rule record of every skill rank: class skills, passives, item and event
skills, mount and guild skills. Each record carries the rank's cooldown, the
buffs it applies, an effect script, and the skills it leads to. This is the
middle link of the item effect chain: a consumable names a skill key, and
the skill names its buffs.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes     | Records                            | Row bytes                    |
| ------ | -------------- | ------------------ | --------- | ---------------------------------- | ---------------------------- |
| 5      | 3464 and later | `skill.dbss`       | 9,843,586 | 30,720 Record, 30,720 Skill Record | 214 to 1,544, 320 on average |
| 5      | 3464 and later | `skilloffset.dbss` | 368,396   | 30,698 Index Row                   | 12                           |
| 4      | 3242 to 3458   | `skill.dbss`       | 9,128,941 | 30,424 Skill Record, 30,424 Record | 190 to 1,520, 296 on average |
| 4      | 3242 to 3458   | `skilloffset.dbss` | 365,108   | 30,424 Index Row                   | 12                           |
| 3      | 2259 to 3235   | `skill.dbss`       | 8,849,262 | 29,628 Skill Record, 29,628 Record | 188 to 1,518, 295 on average |
| 3      | 2259 to 3235   | `skilloffset.dbss` | 355,556   | 29,628 Index Row                   | 12                           |
| 2      | 2250           | `skill.dbss`       | 8,049,794 | 25,997 Skill Record, 25,997 Record | 192 to 1,322, 306 on average |
| 2      | 2250           | `skilloffset.dbss` | 311,984   | 25,997 Index Row                   | 12                           |
| 1      | 1481 to 2243   | `skill.dbss`       | 7,997,606 | 25,996 Skill Record, 25,996 Record | 190 to 1,320, 304 on average |
| 1      | 1481 to 2243   | `skilloffset.dbss` | 311,972   | 25,996 Index Row                   | 12                           |

| Layout | File               | Known                | Unknown         |
| ------ | ------------------ | -------------------- | --------------- |
| 5      | `skill.dbss`       | 9,812,866 B (99.7%)  | 30,720 B (0.3%) |
| 5      | `skilloffset.dbss` | 368,396 B (100.0%)   | 0 B (0.0%)      |
| 4      | `skill.dbss`       | 9,098,517 B (99.7%)  | 30,424 B (0.3%) |
| 4      | `skilloffset.dbss` | 365,108 B (100.0%)   | 0 B (0.0%)      |
| 3      | `skill.dbss`       | 8,819,634 B (99.7%)  | 29,628 B (0.3%) |
| 3      | `skilloffset.dbss` | 355,556 B (100.0%)   | 0 B (0.0%)      |
| 2      | `skill.dbss`       | 8,023,797 B (99.7%)  | 25,997 B (0.3%) |
| 2      | `skilloffset.dbss` | 311,984 B (100.0%)   | 0 B (0.0%)      |
| 1      | `skill.dbss`       | 7,997,606 B (100.0%) | 0 B (0.0%)      |
| 1      | `skilloffset.dbss` | 311,972 B (100.0%)   | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 5             | `6426adcb9f54`  |
| 3561   | Layout 5             | `6426adcb9f54`  |
| 3537   | Layout 5             | `6426adcb9f54`  |
| 3483   | Layout 5             | `6426adcb9f54`  |
| 3482   | Layout 5             | `6426adcb9f54`  |
| 3474   | Layout 5             | `6426adcb9f54`  |
| 3473   | Layout 5             | `6426adcb9f54`  |
| 3464   | Layout 5             | `6426adcb9f54`  |
| 3458   | Layout 4             | `6426adcb9f54`  |
| 3454   | Layout 4             | `6426adcb9f54`  |
| 3444   | Layout 4             | `6426adcb9f54`  |
| 3435   | Layout 4             | `6426adcb9f54`  |
| 3426   | Layout 4             | `6426adcb9f54`  |
| 3418   | Layout 4             | `6426adcb9f54`  |
| 3412   | Layout 4             | `6426adcb9f54`  |
| 3402   | Layout 4             | `6426adcb9f54`  |
| 3396   | Layout 4             | `6426adcb9f54`  |
| 3387   | Layout 4             | `6426adcb9f54`  |
| 3381   | Layout 4             | `6426adcb9f54`  |
| 3373   | Layout 4             | `6426adcb9f54`  |
| 3364   | Layout 4             | `6426adcb9f54`  |
| 3356   | Layout 4             | `6426adcb9f54`  |
| 3349   | Layout 4             | `6426adcb9f54`  |
| 3342   | Layout 4             | `6426adcb9f54`  |
| 3335   | Layout 4             | `6426adcb9f54`  |
| 3326   | Layout 4             | `6426adcb9f54`  |
| 3321   | Layout 4             | `6426adcb9f54`  |
| 3314   | Layout 4             | `6426adcb9f54`  |
| 3303   | Layout 4             | `6426adcb9f54`  |
| 3302   | Layout 4             | `6426adcb9f54`  |
| 3293   | Layout 4             | `6426adcb9f54`  |
| 3283   | Layout 4             | `6426adcb9f54`  |
| 3275   | Layout 4             | `6426adcb9f54`  |
| 3267   | Layout 4             | `6426adcb9f54`  |
| 3258   | Layout 4             | `6426adcb9f54`  |
| 3251   | Layout 4             | `6426adcb9f54`  |
| 3242   | Layout 4             | `6426adcb9f54`  |
| 3235   | Layout 3             | `6426adcb9f54`  |
| 3229   | Layout 3             | `6426adcb9f54`  |
| 3212   | Layout 3             | `6426adcb9f54`  |
| 3203   | Layout 3             | `6426adcb9f54`  |
| 3193   | Layout 3             | `6426adcb9f54`  |
| 3186   | Layout 3             | `6426adcb9f54`  |
| 3177   | Layout 3             | `6426adcb9f54`  |
| 3169   | Layout 3             | `6426adcb9f54`  |
| 3158   | Layout 3             | `6426adcb9f54`  |
| 3151   | Layout 3             | `6426adcb9f54`  |
| 3144   | Layout 3             | `6426adcb9f54`  |
| 3133   | Layout 3             | `6426adcb9f54`  |
| 3125   | Layout 3             | `6426adcb9f54`  |
| 3118   | Layout 3             | `6426adcb9f54`  |
| 3111   | Layout 3             | `6426adcb9f54`  |
| 3103   | Layout 3             | `6426adcb9f54`  |
| 3095   | Layout 3             | `6426adcb9f54`  |
| 3086   | Layout 3             | `6426adcb9f54`  |
| 3072   | Layout 3             | `6426adcb9f54`  |
| 3062   | Layout 3             | `6426adcb9f54`  |
| 3052   | Layout 3             | `6426adcb9f54`  |
| 3045   | Layout 3             | `6426adcb9f54`  |
| 3037   | Layout 3             | `6426adcb9f54`  |
| 3030   | Layout 3             | `6426adcb9f54`  |
| 3021   | Layout 3             | `6426adcb9f54`  |
| 3012   | Layout 3             | `6426adcb9f54`  |
| 3002   | Layout 3             | `6426adcb9f54`  |
| 2995   | Layout 3             | `6426adcb9f54`  |
| 2987   | Layout 3             | `6426adcb9f54`  |
| 2978   | Layout 3             | `6426adcb9f54`  |
| 2970   | Layout 3             | `6426adcb9f54`  |
| 2959   | Layout 3             | `6426adcb9f54`  |
| 2951   | Layout 3             | `6426adcb9f54`  |
| 2942   | Layout 3             | `6426adcb9f54`  |
| 2935   | Layout 3             | `6426adcb9f54`  |
| 2932   | Layout 3             | `6426adcb9f54`  |
| 2923   | Layout 3             | `6426adcb9f54`  |
| 2919   | Layout 3             | `6426adcb9f54`  |
| 2907   | Layout 3             | `6426adcb9f54`  |
| 2900   | Layout 3             | `6426adcb9f54`  |
| 2891   | Layout 3             | `6426adcb9f54`  |
| 2882   | Layout 3             | `6426adcb9f54`  |
| 2872   | Layout 3             | `6426adcb9f54`  |
| 2863   | Layout 3             | `6426adcb9f54`  |
| 2855   | Layout 3             | `6426adcb9f54`  |
| 2849   | Layout 3             | `6426adcb9f54`  |
| 2844   | Layout 3             | `6426adcb9f54`  |
| 2834   | Layout 3             | `6426adcb9f54`  |
| 2825   | Layout 3             | `6426adcb9f54`  |
| 2819   | Layout 3             | `6426adcb9f54`  |
| 2811   | Layout 3             | `6426adcb9f54`  |
| 2803   | Layout 3             | `6426adcb9f54`  |
| 2794   | Layout 3             | `6426adcb9f54`  |
| 2783   | Layout 3             | `6426adcb9f54`  |
| 2774   | Layout 3             | `6426adcb9f54`  |
| 2765   | Layout 3             | `6426adcb9f54`  |
| 2756   | Layout 3             | `6426adcb9f54`  |
| 2750   | Layout 3             | `6426adcb9f54`  |
| 2743   | Layout 3             | `6426adcb9f54`  |
| 2736   | Layout 3             | `6426adcb9f54`  |
| 2726   | Layout 3             | `6426adcb9f54`  |
| 2717   | Layout 3             | `6426adcb9f54`  |
| 2709   | Layout 3             | `6426adcb9f54`  |
| 2703   | Layout 3             | `6426adcb9f54`  |
| 2695   | Layout 3             | `6426adcb9f54`  |
| 2684   | Layout 3             | `6426adcb9f54`  |
| 2672   | Layout 3             | `6426adcb9f54`  |
| 2665   | Layout 3             | `6426adcb9f54`  |
| 2657   | Layout 3             | `6426adcb9f54`  |
| 2649   | Layout 3             | `6426adcb9f54`  |
| 2644   | Layout 3             | `6426adcb9f54`  |
| 2637   | Layout 3             | `6426adcb9f54`  |
| 2629   | Layout 3             | `6426adcb9f54`  |
| 2619   | Layout 3             | `6426adcb9f54`  |
| 2612   | Layout 3             | `6426adcb9f54`  |
| 2606   | Layout 3             | `6426adcb9f54`  |
| 2602   | Layout 3             | `6426adcb9f54`  |
| 2601   | Layout 3             | `6426adcb9f54`  |
| 2592   | Layout 3             | `6426adcb9f54`  |
| 2583   | Layout 3             | `6426adcb9f54`  |
| 2575   | Layout 3             | `6426adcb9f54`  |
| 2567   | Layout 3             | `6426adcb9f54`  |
| 2560   | Layout 3             | `6426adcb9f54`  |
| 2553   | Layout 3             | `6426adcb9f54`  |
| 2545   | Layout 3             | `6426adcb9f54`  |
| 2538   | Layout 3             | `6426adcb9f54`  |
| 2529   | Layout 3             | `6426adcb9f54`  |
| 2519   | Layout 3             | `6426adcb9f54`  |
| 2513   | Layout 3             | `6426adcb9f54`  |
| 2510   | Layout 3             | `6426adcb9f54`  |
| 2507   | Layout 3             | `6426adcb9f54`  |
| 2503   | Layout 3             | `6426adcb9f54`  |
| 2498   | Layout 3             | `6426adcb9f54`  |
| 2492   | Layout 3             | `6426adcb9f54`  |
| 2487   | Layout 3             | `6426adcb9f54`  |
| 2480   | Layout 3             | `6426adcb9f54`  |
| 2474   | Layout 3             | `6426adcb9f54`  |
| 2468   | Layout 3             | `6426adcb9f54`  |
| 2460   | Layout 3             | `6426adcb9f54`  |
| 2453   | Layout 3             | `6426adcb9f54`  |
| 2444   | Layout 3             | `6426adcb9f54`  |
| 2438   | Layout 3             | `6426adcb9f54`  |
| 2434   | Layout 3             | `6426adcb9f54`  |
| 2429   | Layout 3             | `6426adcb9f54`  |
| 2421   | Layout 3             | `6426adcb9f54`  |
| 2414   | Layout 3             | `6426adcb9f54`  |
| 2407   | Layout 3             | `6426adcb9f54`  |
| 2401   | Layout 3             | `6426adcb9f54`  |
| 2397   | Layout 3             | `6426adcb9f54`  |
| 2393   | Layout 3             | `6426adcb9f54`  |
| 2384   | Layout 3             | `6426adcb9f54`  |
| 2378   | Layout 3             | `6426adcb9f54`  |
| 2372   | Layout 3             | `6426adcb9f54`  |
| 2358   | Layout 3             | `6426adcb9f54`  |
| 2352   | Layout 3             | `6426adcb9f54`  |
| 2347   | Layout 3             | `6426adcb9f54`  |
| 2343   | Layout 3             | `6426adcb9f54`  |
| 2335   | Layout 3             | `6426adcb9f54`  |
| 2327   | Layout 3             | `6426adcb9f54`  |
| 2324   | Layout 3             | `6426adcb9f54`  |
| 2319   | Layout 3             | `6426adcb9f54`  |
| 2313   | Layout 3             | `6426adcb9f54`  |
| 2308   | Layout 3             | `6426adcb9f54`  |
| 2302   | Layout 3             | `6426adcb9f54`  |
| 2295   | Layout 3             | `6426adcb9f54`  |
| 2290   | Layout 3             | `6426adcb9f54`  |
| 2284   | Layout 3             | `6426adcb9f54`  |
| 2276   | Layout 3             | `6426adcb9f54`  |
| 2269   | Layout 3             | `6426adcb9f54`  |
| 2259   | Layout 3             | `6426adcb9f54`  |
| 2250   | Layout 2             | `6426adcb9f54`  |
| 2243   | Layout 1             | `6426adcb9f54`  |
| 2235   | Layout 1             | `6426adcb9f54`  |
| 2229   | Layout 1             | `6426adcb9f54`  |
| 2224   | Layout 1             | `6426adcb9f54`  |
| 2218   | Layout 1             | `6426adcb9f54`  |
| 2215   | Layout 1             | `6426adcb9f54`  |
| 2207   | Layout 1             | `6426adcb9f54`  |
| 2203   | Layout 1             | `6426adcb9f54`  |
| 2196   | Layout 1             | `6426adcb9f54`  |
| 2192   | Layout 1             | `6426adcb9f54`  |
| 2189   | Layout 1             | `6426adcb9f54`  |
| 2183   | Layout 1             | `6426adcb9f54`  |
| 2179   | Layout 1             | `6426adcb9f54`  |
| 2171   | Layout 1             | `6426adcb9f54`  |
| 2163   | Layout 1             | `6426adcb9f54`  |
| 2156   | Layout 1             | `6426adcb9f54`  |
| 2151   | Layout 1             | `6426adcb9f54`  |
| 2147   | Layout 1             | `6426adcb9f54`  |
| 2142   | Layout 1             | `6426adcb9f54`  |
| 2138   | Layout 1             | `6426adcb9f54`  |
| 2134   | Layout 1             | `6426adcb9f54`  |
| 2130   | Layout 1             | `6426adcb9f54`  |
| 2122   | Layout 1             | `6426adcb9f54`  |
| 2107   | Layout 1             | `6426adcb9f54`  |
| 2098   | Layout 1             | `6426adcb9f54`  |
| 2089   | Layout 1             | `6426adcb9f54`  |
| 2081   | Layout 1             | `6426adcb9f54`  |
| 2073   | Layout 1             | `6426adcb9f54`  |
| 2067   | Layout 1             | `6426adcb9f54`  |
| 2063   | Layout 1             | `6426adcb9f54`  |
| 2059   | Layout 1             | `6426adcb9f54`  |
| 2052   | Layout 1             | `6426adcb9f54`  |
| 2044   | Layout 1             | `6426adcb9f54`  |
| 2039   | Layout 1             | `6426adcb9f54`  |
| 2032   | Layout 1             | `6426adcb9f54`  |
| 2025   | Layout 1             | `6426adcb9f54`  |
| 2011   | Layout 1             | `6426adcb9f54`  |
| 2005   | Layout 1             | `6426adcb9f54`  |
| 2000   | Layout 1             | `6426adcb9f54`  |
| 1996   | Layout 1             | `6426adcb9f54`  |
| 1991   | Layout 1             | `6426adcb9f54`  |
| 1985   | Layout 1             | `6426adcb9f54`  |
| 1980   | Layout 1             | `6426adcb9f54`  |
| 1969   | Layout 1             | `6426adcb9f54`  |
| 1964   | Layout 1             | `6426adcb9f54`  |
| 1958   | Layout 1             | `6426adcb9f54`  |
| 1950   | Layout 1             | `6426adcb9f54`  |
| 1945   | Layout 1             | `6426adcb9f54`  |
| 1937   | Layout 1             | `6426adcb9f54`  |
| 1933   | Layout 1             | `6426adcb9f54`  |
| 1927   | Layout 1             | `6426adcb9f54`  |
| 1921   | Layout 1             | `6426adcb9f54`  |
| 1914   | Layout 1             | `6426adcb9f54`  |
| 1908   | Layout 1             | `6426adcb9f54`  |
| 1897   | Layout 1             | `6426adcb9f54`  |
| 1892   | Layout 1             | `6426adcb9f54`  |
| 1886   | Layout 1             | `6426adcb9f54`  |
| 1881   | Layout 1             | `6426adcb9f54`  |
| 1871   | Layout 1             | `6426adcb9f54`  |
| 1866   | Layout 1             | `6426adcb9f54`  |
| 1862   | Layout 1             | `6426adcb9f54`  |
| 1854   | Layout 1             | `6426adcb9f54`  |
| 1846   | Layout 1             | `6426adcb9f54`  |
| 1838   | Layout 1             | `6426adcb9f54`  |
| 1832   | Layout 1             | `6426adcb9f54`  |
| 1826   | Layout 1             | `6426adcb9f54`  |
| 1822   | Layout 1             | `6426adcb9f54`  |
| 1818   | Layout 1             | `6426adcb9f54`  |
| 1804   | Layout 1             | `6426adcb9f54`  |
| 1794   | Layout 1             | `6426adcb9f54`  |
| 1790   | Layout 1             | `6426adcb9f54`  |
| 1784   | Layout 1             | `6426adcb9f54`  |
| 1774   | Layout 1             | `6426adcb9f54`  |
| 1771   | Layout 1             | `6426adcb9f54`  |
| 1762   | Layout 1             | `6426adcb9f54`  |
| 1759   | Layout 1             | `6426adcb9f54`  |
| 1754   | Layout 1             | `6426adcb9f54`  |
| 1749   | Layout 1             | `6426adcb9f54`  |
| 1743   | Layout 1             | `6426adcb9f54`  |
| 1737   | Layout 1             | `6426adcb9f54`  |
| 1731   | Layout 1             | `6426adcb9f54`  |
| 1725   | Layout 1             | `6426adcb9f54`  |
| 1717   | Layout 1             | `6426adcb9f54`  |
| 1710   | Layout 1             | `6426adcb9f54`  |
| 1704   | Layout 1             | `6426adcb9f54`  |
| 1698   | Layout 1             | `6426adcb9f54`  |
| 1690   | Layout 1             | `6426adcb9f54`  |
| 1685   | Layout 1             | `6426adcb9f54`  |
| 1680   | Layout 1             | `6426adcb9f54`  |
| 1674   | Layout 1             | `6426adcb9f54`  |
| 1668   | Layout 1             | `6426adcb9f54`  |
| 1659   | Layout 1             | `6426adcb9f54`  |
| 1649   | Layout 1             | `6426adcb9f54`  |
| 1642   | Layout 1             | `6426adcb9f54`  |
| 1636   | Layout 1             | `6426adcb9f54`  |
| 1628   | Layout 1             | `6426adcb9f54`  |
| 1622   | Layout 1             | `6426adcb9f54`  |
| 1614   | Layout 1             | `6426adcb9f54`  |
| 1608   | Layout 1             | `6426adcb9f54`  |
| 1602   | Layout 1             | `6426adcb9f54`  |
| 1598   | Layout 1             | `6426adcb9f54`  |
| 1594   | Layout 1             | `6426adcb9f54`  |
| 1590   | Layout 1             | `6426adcb9f54`  |
| 1587   | Layout 1             | `6426adcb9f54`  |
| 1584   | Layout 1             | `6426adcb9f54`  |
| 1579   | Layout 1             | `6426adcb9f54`  |
| 1572   | Layout 1             | `6426adcb9f54`  |
| 1565   | Layout 1             | `6426adcb9f54`  |
| 1559   | Layout 1             | `6426adcb9f54`  |
| 1554   | Layout 1             | `6426adcb9f54`  |
| 1547   | Layout 1             | `6426adcb9f54`  |
| 1537   | Layout 1             | `6426adcb9f54`  |
| 1529   | Layout 1             | `6426adcb9f54`  |
| 1524   | Layout 1             | `6426adcb9f54`  |
| 1519   | Layout 1             | `6426adcb9f54`  |
| 1509   | Layout 1             | `6426adcb9f54`  |
| 1506   | Layout 1             | `6426adcb9f54`  |
| 1504   | Layout 1             | `6426adcb9f54`  |
| 1500   | Layout 1             | `6426adcb9f54`  |
| 1493   | Layout 1             | `6426adcb9f54`  |
| 1489   | Layout 1             | `6426adcb9f54`  |
| 1485   | Layout 1             | `6426adcb9f54`  |
| 1481   | Layout 1             | `6426adcb9f54`  |
| 1474   | No documented layout | `6426adcb9f54`  |
| 1466   | No documented layout | `6426adcb9f54`  |
| 1462   | No documented layout | `6426adcb9f54`  |
| 1459   | No documented layout | `6426adcb9f54`  |
| 1453   | No documented layout | `6426adcb9f54`  |
| 1450   | No documented layout | `6426adcb9f54`  |
| 1445   | No documented layout | `6426adcb9f54`  |
| 1439   | No documented layout | `6426adcb9f54`  |
| 1433   | No documented layout | `6426adcb9f54`  |
| 1430   | No documented layout | `6426adcb9f54`  |
| 1426   | No documented layout | `6426adcb9f54`  |
| 1421   | No documented layout | `6426adcb9f54`  |
| 1417   | No documented layout | `6426adcb9f54`  |
| 1416   | No documented layout | `6426adcb9f54`  |
| 1409   | No documented layout | `6426adcb9f54`  |
| 1405   | No documented layout | `6426adcb9f54`  |
| 1401   | No documented layout | `6426adcb9f54`  |
| 1396   | No documented layout | `6426adcb9f54`  |
| 1391   | No documented layout | `6426adcb9f54`  |
| 1390   | No documented layout | `6426adcb9f54`  |
| 1386   | No documented layout | `6426adcb9f54`  |
| 1381   | No documented layout | `6426adcb9f54`  |
| 1379   | No documented layout | `6426adcb9f54`  |
| 1372   | No documented layout | `6426adcb9f54`  |
| 1366   | No documented layout | `6426adcb9f54`  |
| 1364   | No documented layout | `6426adcb9f54`  |
| 1363   | No documented layout | `6426adcb9f54`  |
| 1360   | No documented layout | `6426adcb9f54`  |
| 1358   | No documented layout | `6426adcb9f54`  |
| 1355   | No documented layout | `6426adcb9f54`  |
| 1351   | No documented layout | `6426adcb9f54`  |
| 1348   | No documented layout | `6426adcb9f54`  |
| 1346   | No documented layout | `6426adcb9f54`  |
| 1341   | No documented layout | `6426adcb9f54`  |
| 1340   | No documented layout | `6426adcb9f54`  |
| 1338   | No documented layout | `6426adcb9f54`  |
| 1335   | No documented layout | `6426adcb9f54`  |
| 1333   | No documented layout | `6426adcb9f54`  |
| 1329   | No documented layout | `6426adcb9f54`  |
| 1327   | No documented layout | `6426adcb9f54`  |
| 1324   | No documented layout | `6426adcb9f54`  |
| 1321   | No documented layout | `6426adcb9f54`  |
| 1319   | No documented layout | `6426adcb9f54`  |
| 1318   | No documented layout | `6426adcb9f54`  |
| 1316   | No documented layout | `6426adcb9f54`  |
| 1313   | No documented layout | `6426adcb9f54`  |
| 1311   | No documented layout | `6426adcb9f54`  |
| 1309   | No documented layout | `6426adcb9f54`  |
| 1304   | No documented layout | `6426adcb9f54`  |
| 1292   | No documented layout | `6426adcb9f54`  |
| 1286   | No file              | `6426adcb9f54`  |
| 1280   | No file              | `6426adcb9f54`  |
| 1276   | No file              | `6426adcb9f54`  |
| 1267   | No file              | `6426adcb9f54`  |
| 1261   | No file              | `6426adcb9f54`  |
| 1256   | No file              | `6426adcb9f54`  |
| 1250   | No file              | `6426adcb9f54`  |
| 1246   | No file              | `6426adcb9f54`  |
| 1239   | No file              | `6426adcb9f54`  |
| 1230   | No file              | `6426adcb9f54`  |
| 1226   | No file              | `6426adcb9f54`  |
| 1220   | No file              | `6426adcb9f54`  |
| 1217   | No file              | `6426adcb9f54`  |
| 1211   | No file              | `6426adcb9f54`  |
| 1210   | No file              | `6426adcb9f54`  |
| 1208   | No file              | `6426adcb9f54`  |
| 1203   | No file              | `6426adcb9f54`  |
| 1197   | No file              | `6426adcb9f54`  |
| 1194   | No file              | `6426adcb9f54`  |
| 1192   | No file              | `6426adcb9f54`  |
| 1187   | No file              | `6426adcb9f54`  |
| 1183   | No file              | `6426adcb9f54`  |
| 1177   | No file              | `6426adcb9f54`  |
| 1173   | No file              | `6426adcb9f54`  |
| 1167   | No file              | `6426adcb9f54`  |
| 1164   | No file              | `6426adcb9f54`  |
| 1156   | No file              | `6426adcb9f54`  |
| 1149   | No file              | `6426adcb9f54`  |
| 1144   | No file              | `6426adcb9f54`  |
| 1137   | No file              | `6426adcb9f54`  |
| 1132   | No file              | `6426adcb9f54`  |
| 1127   | No file              | `6426adcb9f54`  |
| 1122   | No file              | `6426adcb9f54`  |
| 1118   | No file              | `6426adcb9f54`  |
| 1114   | No file              | `6426adcb9f54`  |
| 1109   | No file              | `6426adcb9f54`  |
| 1102   | No file              | `6426adcb9f54`  |
| 1096   | No file              | `6426adcb9f54`  |
| 1088   | No file              | `6426adcb9f54`  |
| 1081   | No file              | `6426adcb9f54`  |
| 1076   | No file              | `6426adcb9f54`  |
| 1069   | No file              | `6426adcb9f54`  |
| 1064   | No file              | `6426adcb9f54`  |
| 1058   | No file              | `6426adcb9f54`  |
| 1051   | No file              | `6426adcb9f54`  |
| 1044   | No file              | `6426adcb9f54`  |
| 1036   | No file              | `6426adcb9f54`  |
| 1026   | No file              | `6426adcb9f54`  |
| 1016   | No file              | `6426adcb9f54`  |
| 1009   | No file              | `6426adcb9f54`  |
| 1005   | No file              | `6426adcb9f54`  |
| 1000   | No file              | `6426adcb9f54`  |
| 998    | No file              | `6426adcb9f54`  |
| 990    | No file              | `6426adcb9f54`  |
| 979    | No file              | `6426adcb9f54`  |
| 972    | No file              | `6426adcb9f54`  |
| 963    | No file              | `6426adcb9f54`  |
| 955    | No file              | `6426adcb9f54`  |
| 946    | No file              | `6426adcb9f54`  |
| 938    | No file              | `6426adcb9f54`  |
| 927    | No file              | `6426adcb9f54`  |
| 911    | No file              | `6426adcb9f54`  |
| 904    | No file              | `6426adcb9f54`  |
| 899    | No file              | `6426adcb9f54`  |
| 894    | No file              | `6426adcb9f54`  |
| 885    | No file              | `6426adcb9f54`  |
| 879    | No file              | `6426adcb9f54`  |
| 872    | No file              | `6426adcb9f54`  |
| 864    | No file              | `6426adcb9f54`  |
| 855    | No file              | `6426adcb9f54`  |
| 853    | No file              | `6426adcb9f54`  |
| 845    | No file              | `6426adcb9f54`  |
| 837    | No file              | `6426adcb9f54`  |
| 829    | No file              | `6426adcb9f54`  |
| 822    | No file              | `6426adcb9f54`  |
| 814    | No file              | `6426adcb9f54`  |
| 805    | No file              | `6426adcb9f54`  |
| 794    | No file              | `6426adcb9f54`  |
| 787    | No file              | `6426adcb9f54`  |
| 780    | No file              | `6426adcb9f54`  |
| 771    | No file              | `6426adcb9f54`  |
| 760    | No file              | `6426adcb9f54`  |
| 748    | No file              | `6426adcb9f54`  |
| 741    | No file              | `6426adcb9f54`  |
| 736    | No file              | `6426adcb9f54`  |
| 731    | No file              | `6426adcb9f54`  |
| 723    | No file              | `6426adcb9f54`  |
| 711    | No file              | `6426adcb9f54`  |
| 707    | No file              | `6426adcb9f54`  |
| 697    | No file              | `6426adcb9f54`  |
| 689    | No file              | `6426adcb9f54`  |
| 683    | No file              | `6426adcb9f54`  |
| 678    | No file              | `6426adcb9f54`  |
| 670    | No file              | `6426adcb9f54`  |
| 661    | No file              | `6426adcb9f54`  |
| 656    | No file              | `6426adcb9f54`  |
| 652    | No file              | `6426adcb9f54`  |
| 643    | No file              | `6426adcb9f54`  |
| 637    | No file              | `6426adcb9f54`  |
| 630    | No file              | `6426adcb9f54`  |
| 627    | No file              | `6426adcb9f54`  |
| 621    | No file              | `6426adcb9f54`  |
| 617    | No file              | `6426adcb9f54`  |
| 615    | No file              | `6426adcb9f54`  |
| 606    | No file              | `6426adcb9f54`  |
| 599    | No file              | `6426adcb9f54`  |
| 592    | No file              | `6426adcb9f54`  |
| 586    | No file              | `6426adcb9f54`  |
| 577    | No file              | `6426adcb9f54`  |
| 569    | No file              | `6426adcb9f54`  |
| 561    | No file              | `6426adcb9f54`  |
| 554    | No file              | `6426adcb9f54`  |
| 542    | No file              | `6426adcb9f54`  |
| 532    | No file              | `6426adcb9f54`  |
| 531    | No file              | `6426adcb9f54`  |
| 526    | No file              | `6426adcb9f54`  |
| 521    | No file              | `6426adcb9f54`  |
| 517    | No file              | `6426adcb9f54`  |
| 510    | No file              | `6426adcb9f54`  |
| 508    | No file              | `6426adcb9f54`  |
| 504    | No file              | `6426adcb9f54`  |
| 497    | No file              | `6426adcb9f54`  |
| 491    | No file              | `6426adcb9f54`  |
| 485    | No file              | `6426adcb9f54`  |
| 478    | No file              | `6426adcb9f54`  |
| 472    | No file              | `6426adcb9f54`  |
| 466    | No file              | `6426adcb9f54`  |
| 457    | No file              | `6426adcb9f54`  |
| 452    | No file              | `6426adcb9f54`  |
| 449    | No file              | `6426adcb9f54`  |
| 435    | No file              | `6426adcb9f54`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                            |
| --------------------- | -------- | --------------------------------------------------------------- |
| `skilloffset.dbss`    | Required | `skill_key → (offset, size)` index into this file               |
| `buff.dbss`           | Optional | The buffs named by `buff_ids`                                   |
| `skilltype.dbss`      | Optional | Korean name, kind and icon of the same skill, see [`skilltype.dbss`](skilltype_dbss.md); the app reads name and icon through the `SKILL_NAME_KR` and `SKILL_ICON` lookup indexes |
| `languagedata_en.loc` | Optional | Skill names and descriptions, LOC type `10`, `str_id1 = skill_no`; each rank's own text, LOC type `13`, `str_id1 = skill_no`, `str_id2 = level` |

All multi-byte values are little-endian.

## Layout 5

### File Layout

| Offset  | Type          | Field   | Notes                                                    |
| ------- | ------------- | ------- | -------------------------------------------------------- |
| `+0x00` | u32           | count   | Number of records; matches the offset file               |
| `+0x04` | Record[count] | records | Each record is preceded by a repeated copy of its key   |

The records tile the file: each starts 4 bytes after the previous one ends
(the repeated key), the first at `8`, and the last ends at end of file.

Strings are a `u64` count followed by that many units: UTF-16LE for text and
scripts, single-byte ASCII for `action_name`. There is no terminator.

### Record (variable: 4 bytes + record)

| Offset  | Type         | Field      | Notes                                                       |
| ------- | ------------ | ---------- | ----------------------------------------------------------- |
| `+0x00` | u32          | key_prefix | Repeated copy of the record's `skill_key`                   |
| `+0x04` | Skill Record | record     | `size` bytes; the index row's `offset` points at this field |

### Skill Record (variable: 210 bytes + text and key lists)

Offsets `action_name+0xNN` count from the end of `action_name`, called `N`
in the notes below; with an empty name `N` is `17`. The sheet columns and
server members behind the names are in Field Names.

| Offset                 | Type                   | Field               | Notes                                                           |
| ---------------------- | ---------------------- | ------------------- | --------------------------------------------------------------- |
| `+0x00`                | u32                    | skill_key           | Equals the index key                                            |
| `+0x04`                | u32                    | level_1_key         | `skill_no << 16 \| 1`, the key of the skill's `skilltype.dbss` record; equals `skill_key` except on the 82 keys above level 1 |
| `+0x08`                | u8                     | is_attack_skill     | `1` on 8,738 records (client 3474); the same value as in `skillsimply.dbss`, see Field Names |
| `+0x09`                | str8                   | action_name         | ASCII action such as `SUMMON_BOSS`, `SETUP_QUESTITEM`; empty on 24,794 records |
| `action_name+0x00`     | u32                    | action_hash         | Hash of `action_name`; `0` when it is empty; one value per name (4,461 names) |
| `action_name+0x04`     | u8                     | is_prompt_for_learning | See Field Names                                              |
| `action_name+0x05`     | u16                    | need_skill_point    | Skill points it costs to learn                                  |
| `action_name+0x07`     | u32                    | need_level          | Character level needed to learn it                              |
| `action_name+0x0B`     | u64                    | need_money_for_learning | Always `0` on client 3474                                   |
| `action_name+0x13`     | u32                    | need_item_key_for_learning | Always `0` on client 3474                                |
| `action_name+0x17`     | u64                    | need_item_count_for_learning | Always `0` on client 3474                              |
| `action_name+0x1F`     | u16                    | need_skill_level_1  | Level of `need_skill_no_1`                                      |
| `action_name+0x21`     | u16                    | need_skill_no_1     | Skill number that must be learned first                         |
| `action_name+0x23`     | u16                    | need_skill_level_2  | Level of `need_skill_no_2`                                      |
| `action_name+0x25`     | u16                    | need_skill_no_2     | A second required skill                                         |
| `action_name+0x27`     | u8                     | do_require_point_need | `1` exactly where `require_hp`, `resource_cost` or `require_sub_resource_point` is set |
| `action_name+0x28`     | f32                    | require_hp          | HP the skill costs; see Field Names                             |
| `action_name+0x2C`     | u32                    | resource_cost       | MP or WP the skill costs, by class; `0` on 26,837 records, up to `660`; see below |
| `action_name+0x30`     | u32                    | require_sub_resource_point | Cost in the resource `sub_resource_type` names; see Field Names |
| `action_name+0x34`     | u8                     | sub_resource_type   | See Field Names                                                 |
| `action_name+0x35`     | u32                    | stamina_cost        | Stamina the skill costs; `0` on 26,635 records, `1` on 2,825, up to `600`; see below |
| `action_name+0x39`     | u32                    | need_item_key       | Always `0` on client 3474                                       |
| `action_name+0x3D`     | u64                    | need_item_count     | Always `0` on client 3474                                       |
| `action_name+0x45`     | u8                     | is_usable_when_alive | `0` only on revival skills, see Field Names                    |
| `action_name+0x46`     | u32                    | global_reuse_cycle  | Always `0` on client 3474; see Field Names                      |
| `action_name+0x4A`     | u32                    | reuse_group         | Set on 1,254 records (client 3474), 178 values. See Field Names |
| `action_name+0x4E`     | u32                    | cooldown_ms         | Cooldown in milliseconds; `0` on 22,798 records, see Notes      |
| `action_name+0x52`     | u32[10]                | buff_ids            | `buff.dbss` IDs, zero-padded; see below                          |
| `action_name+0x7A`     | str16                  | description         | Korean description, UTF-16; empty on 21,114 records, `UNKNOWN` on 1,284, `<null>` on 43. The Korean source of LOC type `13` for the same `(skill_no, level)`, and often the same text as LOC type `10` `str_id4 = 1`, see Notes. Line breaks are stored as the two characters `\n` (873 on client 3458) and decoded by the parser |
| `description+0x00`     | str16                  | script              | UTF-16 effect script such as `DAM_ATT_2(...)`, `AWAKEN();`, `BATH();`; empty on 21,594 records |
| `script+0x00`          | u8                     | is_usable_while_in_cool_time | `1` on 1,020 records (client 3474); the tooltip Lua reads it with `isUsableWhileInCoolTime` |
| `script+0x01`          | u8                     | has_party_buff         | `1` when the buffs in `buff_ids` are party buffs, see Field Names |
| `script+0x02`          | u8                     | is_expired_in_offline | See Field Names                                               |
| `script+0x03`          | u16                    | balance_channel_skill_no | Always `0` on client 3474                                  |
| `script+0x05`          | u8                     | is_developing_contents | See Field Names                                              |
| `script+0x06`          | u8                     | is_fusion           | `1` on the fusion skills                                        |
| `script+0x07`          | u8                     | enable_in_water     | `1` on 15 HP potion skills (client 3474); see Field Names      |
| `script+0x08`          | u32                    | preview_action_hash | Hash of the preview action name, `0` when there is none         |
| `script+0x0C`          | f32[3]                 | dummy_monster_distance | Three floats; see Field Names                                |
| `script+0x18`          | u32                    | black_skill_key     | Level 1 key of the skill's Black Spirit version                 |
| `script+0x1C`          | u32                    | adrenalin_point     | See Field Names                                                 |
| `script+0x20`          | u32                    | link_tooltip_skill_key | Level 1 key of the skill whose tooltip this skill links     |
| `script+0x24`          | u32                    | next_skill_count    | `0` on 25,209 records, `1` on 4,560; up to `75`, see below       |
| `script+0x28`          | u32[next_skill_count]  | next_skill_keys     | Skill keys this rank leads to, see below                        |
| `next_skill_keys+0x00` | u32                    | text_no | Always `0`. The row of the texts (LOC type `13`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |
| `next_skill_keys+0x04` | u32                    | related_cool_time_skill_count | `1` on 150 records (client 3474), else `0`            |
| `next_skill_keys+0x08` | u32[related_cool_time_skill_count] | related_cool_time_skill_keys | Set on the Core skills, see below    |
| `related_cool_time_skill_keys+0x00` | f32       | target_search_angle | `-1.0` (no value) on 29,788 records (client 3474), else `0.0`   |
| `related_cool_time_skill_keys+0x04` | u8        | is_except_cool_time | `1` on 255 "Black Spirit:" records (client 3474), see `skillsimply.dbss` |
| `related_cool_time_skill_keys+0x05` | u8        | is_active_item_skill | `1` on the skills gear grants (18 records on client 3561). Not in Layout 1, see Field Names |
| `related_cool_time_skill_keys+0x06` | u8        | unknown_end         | Always `0`. Not in Layout 1, see Open Questions                |

`need_level`, `need_skill_point`, `need_skill_no_1`, `need_skill_no_2`,
`is_fusion`, `is_except_cool_time` and `related_cool_time_skill_keys` (there
`base_skill_keys`) hold the same values as the `skillsimply.dbss` fields on
all 30,487 records of client 3474.

Every one of the 30,481 records on client 3464 walks to exactly its `size`
with this layout.

### `skilloffset.dbss`

| Offset              | Type             | Field        | Notes                                                 |
| ------------------- | ---------------- | ------------ | ----------------------------------------------------- |
| `+0x00`             | char[4]          | magic        | `PABR`                                                |
| `+0x04`             | u32              | count        | Number of index rows; `30424` on client 3458          |
| `+0x08`             | Index Row[count] | rows         | See Index Row                                         |
| `rows+0x00`         | String Table     | string_table | An empty PABR string table                            |
| `string_table+0x00` | u32              | rows_end     | End of the rows (`8 + 12 * count`)                    |
| `string_table+0x04` | u32              | zero         | Always `0`                                            |

Read it with `parse_pabr_u32_offset_rows()`.

### Index Row (12 bytes)

| Offset  | Type | Field     | Notes                                        |
| ------- | ---- | --------- | -------------------------------------------- |
| `+0x00` | u32  | skill_key | `skill_no << 16 \| level`                    |
| `+0x04` | u32  | offset    | Byte offset of the record in `skill.dbss`     |
| `+0x08` | u32  | size      | Record size in bytes                          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 4

Before client 3464 the `buff_ids` slots were u16, so the Skill Record was 20
bytes shorter and `description` started at `N+102`; see `buff_ids`. Only the
Skill Record differs from Layout 5.

### Skill Record (variable: 190 bytes + text and key lists)

| Offset                 | Type                   | Field               | Notes |
| ---------------------- | ---------------------- | ------------------- | ----- |
| `+0x00`                | u32                    | skill_key           |       |
| `+0x04`                | u32                    | level_1_key         |       |
| `+0x08`                | u8                     | is_attack_skill     |       |
| `+0x09`                | str8                   | action_name         |       |
| `action_name+0x00`     | u32                    | action_hash         |       |
| `action_name+0x04`     | u8                     | is_prompt_for_learning |    |
| `action_name+0x05`     | u16                    | need_skill_point    |       |
| `action_name+0x07`     | u32                    | need_level          |       |
| `action_name+0x0B`     | u64                    | need_money_for_learning |   |
| `action_name+0x13`     | u32                    | need_item_key_for_learning | |
| `action_name+0x17`     | u64                    | need_item_count_for_learning | |
| `action_name+0x1F`     | u16                    | need_skill_level_1  |       |
| `action_name+0x21`     | u16                    | need_skill_no_1     |       |
| `action_name+0x23`     | u16                    | need_skill_level_2  |       |
| `action_name+0x25`     | u16                    | need_skill_no_2     |       |
| `action_name+0x27`     | u8                     | do_require_point_need |     |
| `action_name+0x28`     | f32                    | require_hp          |       |
| `action_name+0x2C`     | u32                    | resource_cost       |       |
| `action_name+0x30`     | u32                    | require_sub_resource_point | |
| `action_name+0x34`     | u8                     | sub_resource_type   |       |
| `action_name+0x35`     | u32                    | stamina_cost        |       |
| `action_name+0x39`     | u32                    | need_item_key       |       |
| `action_name+0x3D`     | u64                    | need_item_count     |       |
| `action_name+0x45`     | u8                     | is_usable_when_alive |      |
| `action_name+0x46`     | u32                    | global_reuse_cycle  |       |
| `action_name+0x4A`     | u32                    | reuse_group         |       |
| `action_name+0x4E`     | u32                    | cooldown_ms         |       |
| `action_name+0x52`     | u16[10]                | buff_ids            |       |
| `action_name+0x66`     | str16                  | description         |       |
| `description+0x00`     | str16                  | script              |       |
| `script+0x00`          | u8                     | is_usable_while_in_cool_time | |
| `script+0x01`          | u8                     | has_party_buff         |       |
| `script+0x02`          | u8                     | is_expired_in_offline |     |
| `script+0x03`          | u16                    | balance_channel_skill_no | |
| `script+0x05`          | u8                     | is_developing_contents |    |
| `script+0x06`          | u8                     | is_fusion           |       |
| `script+0x07`          | u8                     | enable_in_water     |       |
| `script+0x08`          | u32                    | preview_action_hash |       |
| `script+0x0C`          | f32[3]                 | dummy_monster_distance |    |
| `script+0x18`          | u32                    | black_skill_key     |       |
| `script+0x1C`          | u32                    | adrenalin_point     |       |
| `script+0x20`          | u32                    | link_tooltip_skill_key |    |
| `script+0x24`          | u32                    | next_skill_count    |       |
| `script+0x28`          | u32[next_skill_count]  | next_skill_keys     |       |
| `next_skill_keys+0x00` | u32                    | text_no |  |
| `next_skill_keys+0x04` | u32                    | related_cool_time_skill_count | |
| `next_skill_keys+0x08` | u32[related_cool_time_skill_count] | related_cool_time_skill_keys | |
| `related_cool_time_skill_keys+0x00` | f32       | target_search_angle |       |
| `related_cool_time_skill_keys+0x04` | u8        | is_except_cool_time |       |
| `related_cool_time_skill_keys+0x05` | u8        | is_active_item_skill |       |
| `related_cool_time_skill_keys+0x06` | u8        | unknown_end         |       |

## Layout 3

`reuse_group` was a u16, so `cooldown_ms`, `buff_ids` and everything after
them sat 2 bytes earlier than in Layout 4. Only the Skill Record differs
from Layout 4.

### Skill Record (variable: 188 bytes + text and key lists)

| Offset                 | Type                   | Field               | Notes |
| ---------------------- | ---------------------- | ------------------- | ----- |
| `+0x00`                | u32                    | skill_key           |       |
| `+0x04`                | u32                    | level_1_key         |       |
| `+0x08`                | u8                     | is_attack_skill     |       |
| `+0x09`                | str8                   | action_name         |       |
| `action_name+0x00`     | u32                    | action_hash         |       |
| `action_name+0x04`     | u8                     | is_prompt_for_learning |    |
| `action_name+0x05`     | u16                    | need_skill_point    |       |
| `action_name+0x07`     | u32                    | need_level          |       |
| `action_name+0x0B`     | u64                    | need_money_for_learning |   |
| `action_name+0x13`     | u32                    | need_item_key_for_learning | |
| `action_name+0x17`     | u64                    | need_item_count_for_learning | |
| `action_name+0x1F`     | u16                    | need_skill_level_1  |       |
| `action_name+0x21`     | u16                    | need_skill_no_1     |       |
| `action_name+0x23`     | u16                    | need_skill_level_2  |       |
| `action_name+0x25`     | u16                    | need_skill_no_2     |       |
| `action_name+0x27`     | u8                     | do_require_point_need |     |
| `action_name+0x28`     | f32                    | require_hp          |       |
| `action_name+0x2C`     | u32                    | resource_cost       |       |
| `action_name+0x30`     | u32                    | require_sub_resource_point | |
| `action_name+0x34`     | u8                     | sub_resource_type   |       |
| `action_name+0x35`     | u32                    | stamina_cost        |       |
| `action_name+0x39`     | u32                    | need_item_key       |       |
| `action_name+0x3D`     | u64                    | need_item_count     |       |
| `action_name+0x45`     | u8                     | is_usable_when_alive |      |
| `action_name+0x46`     | u32                    | global_reuse_cycle  |       |
| `action_name+0x4A`     | u16                    | reuse_group         |       |
| `action_name+0x4C`     | u32                    | cooldown_ms         |      |
| `action_name+0x50`     | u16[10]                | buff_ids            |       |
| `action_name+0x64`     | str16                  | description         |       |
| `description+0x00`     | str16                  | script              |       |
| `script+0x00`          | u8                     | is_usable_while_in_cool_time | |
| `script+0x01`          | u8                     | has_party_buff         |       |
| `script+0x02`          | u8                     | is_expired_in_offline |     |
| `script+0x03`          | u16                    | balance_channel_skill_no | |
| `script+0x05`          | u8                     | is_developing_contents |    |
| `script+0x06`          | u8                     | is_fusion           |       |
| `script+0x07`          | u8                     | enable_in_water     |       |
| `script+0x08`          | u32                    | preview_action_hash |       |
| `script+0x0C`          | f32[3]                 | dummy_monster_distance |    |
| `script+0x18`          | u32                    | black_skill_key     |       |
| `script+0x1C`          | u32                    | adrenalin_point     |       |
| `script+0x20`          | u32                    | link_tooltip_skill_key |    |
| `script+0x24`          | u32                    | next_skill_count    |       |
| `script+0x28`          | u32[next_skill_count]  | next_skill_keys     |       |
| `next_skill_keys+0x00` | u32                    | text_no |  |
| `next_skill_keys+0x04` | u32                    | related_cool_time_skill_count | |
| `next_skill_keys+0x08` | u32[related_cool_time_skill_count] | related_cool_time_skill_keys | |
| `related_cool_time_skill_keys+0x00` | f32       | target_search_angle |       |
| `related_cool_time_skill_keys+0x04` | u8        | is_except_cool_time |       |
| `related_cool_time_skill_keys+0x05` | u8        | is_active_item_skill |       |
| `related_cool_time_skill_keys+0x06` | u8        | unknown_end         |       |

## Layout 2

A `special_weapon_hit_effects` list, empty on every record, followed
`related_cool_time_skill_keys`. Only the Skill Record differs from Layout 3.

### Skill Record (variable: 192 bytes + text and key lists)

| Offset                 | Type                   | Field               | Notes |
| ---------------------- | ---------------------- | ------------------- | ----- |
| `+0x00`                | u32                    | skill_key           |       |
| `+0x04`                | u32                    | level_1_key         |       |
| `+0x08`                | u8                     | is_attack_skill     |       |
| `+0x09`                | str8                   | action_name         |       |
| `action_name+0x00`     | u32                    | action_hash         |       |
| `action_name+0x04`     | u8                     | is_prompt_for_learning |    |
| `action_name+0x05`     | u16                    | need_skill_point    |       |
| `action_name+0x07`     | u32                    | need_level          |       |
| `action_name+0x0B`     | u64                    | need_money_for_learning |   |
| `action_name+0x13`     | u32                    | need_item_key_for_learning | |
| `action_name+0x17`     | u64                    | need_item_count_for_learning | |
| `action_name+0x1F`     | u16                    | need_skill_level_1  |       |
| `action_name+0x21`     | u16                    | need_skill_no_1     |       |
| `action_name+0x23`     | u16                    | need_skill_level_2  |       |
| `action_name+0x25`     | u16                    | need_skill_no_2     |       |
| `action_name+0x27`     | u8                     | do_require_point_need |     |
| `action_name+0x28`     | f32                    | require_hp          |       |
| `action_name+0x2C`     | u32                    | resource_cost       |       |
| `action_name+0x30`     | u32                    | require_sub_resource_point | |
| `action_name+0x34`     | u8                     | sub_resource_type   |       |
| `action_name+0x35`     | u32                    | stamina_cost        |       |
| `action_name+0x39`     | u32                    | need_item_key       |       |
| `action_name+0x3D`     | u64                    | need_item_count     |       |
| `action_name+0x45`     | u8                     | is_usable_when_alive |      |
| `action_name+0x46`     | u32                    | global_reuse_cycle  |       |
| `action_name+0x4A`     | u16                    | reuse_group         |       |
| `action_name+0x4C`     | u32                    | cooldown_ms         |      |
| `action_name+0x50`     | u16[10]                | buff_ids            |       |
| `action_name+0x64`     | str16                  | description         |       |
| `description+0x00`     | str16                  | script              |       |
| `script+0x00`          | u8                     | is_usable_while_in_cool_time | |
| `script+0x01`          | u8                     | has_party_buff         |       |
| `script+0x02`          | u8                     | is_expired_in_offline |     |
| `script+0x03`          | u16                    | balance_channel_skill_no | |
| `script+0x05`          | u8                     | is_developing_contents |    |
| `script+0x06`          | u8                     | is_fusion           |       |
| `script+0x07`          | u8                     | enable_in_water     |       |
| `script+0x08`          | u32                    | preview_action_hash |       |
| `script+0x0C`          | f32[3]                 | dummy_monster_distance |    |
| `script+0x18`          | u32                    | black_skill_key     |       |
| `script+0x1C`          | u32                    | adrenalin_point     |       |
| `script+0x20`          | u32                    | link_tooltip_skill_key |    |
| `script+0x24`          | u32                    | next_skill_count    |       |
| `script+0x28`          | u32[next_skill_count]  | next_skill_keys     |       |
| `next_skill_keys+0x00` | u32                    | text_no |  |
| `next_skill_keys+0x04` | u32                    | related_cool_time_skill_count | |
| `next_skill_keys+0x08` | u32[related_cool_time_skill_count] | related_cool_time_skill_keys | |
| `related_cool_time_skill_keys+0x00` | u32       | special_weapon_hit_effect_count | |
| `related_cool_time_skill_keys+0x04` | u32[special_weapon_hit_effect_count] | special_weapon_hit_effects | |
| `special_weapon_hit_effects+0x00` | f32         | target_search_angle | |
| `special_weapon_hit_effects+0x04` | u8          | is_except_cool_time | |
| `special_weapon_hit_effects+0x05` | u8          | is_active_item_skill | |
| `special_weapon_hit_effects+0x06` | u8          | unknown_end         | |

## Layout 1

`is_active_item_skill` and `unknown_end` did not exist yet. Only the Skill
Record differs from Layout 2.

The record size does not tell Layouts 1 and 4 apart: the wider
`reuse_group` and the last 2 bytes make up for the 4 of
`special_weapon_hit_effect_count`. A record with an empty `description` and
`script` and no linked skills walks to its size in both, as 8,458 of the
22,932 records of client 1784 do, the first 66 in index order among them. The
parser therefore keeps the first layout, in client order, under which every
record of the file ends at its size.

### Skill Record (variable: 190 bytes + text and key lists)

| Offset                 | Type                   | Field               | Notes |
| ---------------------- | ---------------------- | ------------------- | ----- |
| `+0x00`                | u32                    | skill_key           |       |
| `+0x04`                | u32                    | level_1_key         |       |
| `+0x08`                | u8                     | is_attack_skill     |       |
| `+0x09`                | str8                   | action_name         |       |
| `action_name+0x00`     | u32                    | action_hash         |       |
| `action_name+0x04`     | u8                     | is_prompt_for_learning |    |
| `action_name+0x05`     | u16                    | need_skill_point    |       |
| `action_name+0x07`     | u32                    | need_level          |       |
| `action_name+0x0B`     | u64                    | need_money_for_learning |   |
| `action_name+0x13`     | u32                    | need_item_key_for_learning | |
| `action_name+0x17`     | u64                    | need_item_count_for_learning | |
| `action_name+0x1F`     | u16                    | need_skill_level_1  |       |
| `action_name+0x21`     | u16                    | need_skill_no_1     |       |
| `action_name+0x23`     | u16                    | need_skill_level_2  |       |
| `action_name+0x25`     | u16                    | need_skill_no_2     |       |
| `action_name+0x27`     | u8                     | do_require_point_need |     |
| `action_name+0x28`     | f32                    | require_hp          |       |
| `action_name+0x2C`     | u32                    | resource_cost       |       |
| `action_name+0x30`     | u32                    | require_sub_resource_point | |
| `action_name+0x34`     | u8                     | sub_resource_type   |       |
| `action_name+0x35`     | u32                    | stamina_cost        |       |
| `action_name+0x39`     | u32                    | need_item_key       |       |
| `action_name+0x3D`     | u64                    | need_item_count     |       |
| `action_name+0x45`     | u8                     | is_usable_when_alive |      |
| `action_name+0x46`     | u32                    | global_reuse_cycle  |       |
| `action_name+0x4A`     | u16                    | reuse_group         |       |
| `action_name+0x4C`     | u32                    | cooldown_ms         | Equals client 3483's value in 21,375 of the 22,743 records both share |
| `action_name+0x50`     | u16[10]                | buff_ids            |       |
| `action_name+0x64`     | str16                  | description         |       |
| `description+0x00`     | str16                  | script              |       |
| `script+0x00`          | u8                     | is_usable_while_in_cool_time | |
| `script+0x01`          | u8                     | has_party_buff         |       |
| `script+0x02`          | u8                     | is_expired_in_offline |     |
| `script+0x03`          | u16                    | balance_channel_skill_no | |
| `script+0x05`          | u8                     | is_developing_contents |    |
| `script+0x06`          | u8                     | is_fusion           |       |
| `script+0x07`          | u8                     | enable_in_water     |       |
| `script+0x08`          | u32                    | preview_action_hash |       |
| `script+0x0C`          | f32[3]                 | dummy_monster_distance |    |
| `script+0x18`          | u32                    | black_skill_key     |       |
| `script+0x1C`          | u32                    | adrenalin_point     |       |
| `script+0x20`          | u32                    | link_tooltip_skill_key |    |
| `script+0x24`          | u32                    | next_skill_count    |       |
| `script+0x28`          | u32[next_skill_count]  | next_skill_keys     |       |
| `next_skill_keys+0x00` | u32                    | text_no |  |
| `next_skill_keys+0x04` | u32                    | related_cool_time_skill_count | |
| `next_skill_keys+0x08` | u32[related_cool_time_skill_count] | related_cool_time_skill_keys | |
| `related_cool_time_skill_keys+0x00` | u32       | special_weapon_hit_effect_count | `0` on every record of client 1784 |
| `related_cool_time_skill_keys+0x04` | u32[special_weapon_hit_effect_count] | special_weapon_hit_effects | The `SpecialWeaponHitEffect` column, empty on every sheet row |
| `special_weapon_hit_effects+0x00` | f32         | target_search_angle | `-1.0` on 22,361 records of client 1784, `0.0` on 571 |
| `special_weapon_hit_effects+0x04` | u8          | is_except_cool_time | Equals client 3483's value in 22,742 of the 22,743 records both share |

## Skill Keys

Every table in the skill cluster keys a skill rank by a u32:

```text
skill_key = skill_no << 16 | level
```

30,424 keys on client 3458, over 30,342 skill numbers. Almost every key is
level `1` (30,342); 54 are level `2`, 18 level `3`, and a handful go up to
`13`. Rank chains such as "Grave Digging I" to "IV" use separate skill numbers,
not levels, and [`skillgroup.bss`](../bss/skillgroup_bss.md) lists them.

The first key in the index, `0xDEAD0001`, is skill `57005` level 1,
"[Event] Energy of Happiness". It looks like a sentinel but is an ordinary
skill; `0xDEAC0001` next to it is skill `57004`, "Grim Reaper's Fury".

## `buff_ids`

Ten u32 slots. The IDs fill the front and the rest are `0`; no record has a
non-zero ID after a zero. On client 3464, 20,418 records name one buff, 507
fill all ten, and 96 name none. Every ID is a `buff.dbss` key.

Before client 3464 the slots were u16, so the block was 20 bytes shorter and
`description` started at `N+102`. The widening came with the first buff IDs
above 65,535 (see the `buff.dbss` Notes); skills 44974 to 44978 (level 1)
apply those five buffs.

This is the item to buff link: `itemenchant.dbss` `skill_key_1` and
`skill_key_2` are keys of this table, and the buffs of both skills are the
item's effects. Item 761880 casts skill 47683, which applies the six buffs
48723 to 48728. The browser builds the `SKILL_BUFFS` and `BUFF_ITEMS` lookup
indexes from it (see "Lookup Indexes" in docs/handler.md): the
`itemenchant.dbss` Buffs column and the `buff.dbss` Applied By column read
them.

## `resource_cost` and `stamina_cost`

`resource_cost` is the class's own resource, so the tooltip names it by
class: MP on Wizard, WP on Mystic. Checked in game (2026-10-01): "Fireball IV"
shows "Required MP : 30" and "Lightning V" 60, the Mystic's "Thunder Pound
IV" costs 50 WP, and "Teleport III" shows "Required Stamina : 200", each as
stored. bdocodex lists 100 MP for "Grave Digging III" (stored `100`) and no
cost for "Imminent Doom" (`0`). The skill tooltip Lua reads them as
`_requireMp` and `_requireSp`. 18 records set both.

2,825 records store a stamina cost of `1`, mostly basic attacks and weapon
training ranks ("Staff Attack I" to "X", "Magic Arrow I" to "V"); whether the
tooltip shows that is not checked.

## Learning Requirements

`need_skill_no_1` and `need_skill_no_2` name the skills that must be learned
first; the handler's Required Skills column shows their names. On clients
1784 and 3483 each `need_skill_level_*` is `1` where its skill number is set
and `0` elsewhere, so the column leaves the level out. "Spirit Arrow II"
(`3329`) needs "Spirit Arrow I" (`3328`) at level `1` and character level
`16` on client 1784.

`need_money_for_learning`, `need_item_key_for_learning` and
`need_item_count_for_learning` are `0` on every record of client 1784 too.

Client 1784's own file holds 22,209 ranks that the `Skill_Table_New` sheet
of the version 1784 server datasheets (Field Names) also has.
`is_prompt_for_learning` equals `IsPrompt_ForLearning` on all of them,
`need_skill_no_1` and `need_skill_no_2` equal their columns on 22,145 and
22,170. The other differences are sheet edits: "Earth Kick I" (`3343`) needs
level `3` in the file and `1` in the sheet. No client Lua of client 1784
reads `is_prompt_for_learning`.

## `next_skill_keys` and `related_cool_time_skill_keys`

Every key in both lists is a `skill.dbss` key (7,877 and 155 entries on
client 3458).

`next_skill_keys` points forward along a skill line: "Ample Storage Lv. 26"
lists Lv. 27, "Soul Shower III" lists its next rank and "Core: Soul Shower".
Awakening, Succession and a few other hub skills list every skill they
unlock: most "Succession:" skills list 34 Prime skills, and "Succession:
Elemental Revelation" (4933) lists 75.
Of the 3,858 consecutive rank pairs in `skillgroup.bss`, 3,422 appear here as
rank `i` listing rank `i + 1`.

`related_cool_time_skill_keys` is set only on the 155 "Core:" skills
(client 3458) and names the skill the Core enhances ("Core: Soul Shower" ->
"Soul Shower III"). In 154 of the 155 cases that base skill lists the Core in
its `next_skill_keys`. The handler's Base Skill column shows it. The sheet
column it comes from, `RelatedCoolTimeSkillNo`, links the cooldowns of two
skills; what that does for a Core in game is not checked.

## Notes

- `cooldown_ms` is checked on the wiki (2026-09-28) on three skill lines:
  Warrior's Grave Digging I to IV show 8 s (8,000 stored), Imminent Doom (1209)
  18 s (18,000) and Succession: Imminent Doom (4859) 14 s (14,000), and in
  game (2026-10-01) on Wizard: Fireball IV 3 s, Lightning V 5 s and Teleport
  III 7 s. 7,547 of the 7,626 non-zero values are whole
  seconds; the other 79 are mostly Black Spirit variants at 90% of a round
  value (13,500, 8,100). The field name and its position `@95` come from
  bdo-data-extractor, which reads it at a fixed offset. That only holds when
  `action_name` is empty: skill 17569 has the 22-character name
  `SHADOW_SKILL_SLOT4_2LV`, and its cooldown (9,000) sits 22 bytes later.
- `description` holds real text on 7,983 records (client 3458); 43 more
  store the literal `<null>`. Class skills leave it empty, so their LOC
  type `10` `str_id4 = 1` text has no Korean copy here.
- It is the Korean source of LOC type `13`, keyed `str_id1 = skill_no`,
  `str_id2 = level`: 28,537 of the 28,869 type 13 keys are `skill.dbss`
  ranks, and the numbers in the two texts agree on 7,955 of 7,959 pairs.
  Type 13 stores `0` where `description` is `UNKNOWN` (set effect skills).
- On 7,324 records it is also the source of LOC type `10` `str_id4 = 1`,
  the same text: utility skills whose buffs have no description, such as
  knowledge entries ("Adds acquired knowledge to the book.", 5,651),
  exploration nodes (1,028), workers (540), trade stock refreshes (66) and
  contribution points (39).
- 657 are guild skills (skill numbers 62000 to 65999). Their type 10
  `str_id4 = 1` is missing (614) or a usage hint such as
  `{TextBind:CASTING_CLICK_RMB} after learning the skill` (Healing Touch,
  65209; the browser fills it as `Cast with [Attack2] after learning the
  skill`), while type 13 holds the effect (`- Effect: Recover 200 HP every
  3 sec (only during Node/Conquest War)`). The Description column shows
  both, the hint first; which order the game tooltip uses is not checked.
  The effect text is close to the Korean `buff.dbss` description of the
  skill's buffs but never equal to it: 375 contain every buff text and add
  a line ("does not stack with the previous rank"), the rest add the
  war-only condition, the duration and the caster, or reword it. So the
  buff text cannot stand in for it; the Buffs column shows the buffs.
- Five guild skill ranks (Monster Extra AP, 65077 to 65081) have Korean
  text only, so their Description stays Korean.
- The skill tooltip Lua (`panel_tooltip_skill.luac`) calls `getDescription`
  on both the skill type and the rank's static data, matching the two
  texts.
- `action_hash` is not the `stringtable.bss` key hash; the hash function
  is unknown. The server computes it from `ActionName` when it loads the
  sheet (see Field Names).
- `skillsimply.dbss` has exactly the same 30,424 keys and holds the learning
  rules (class, level, skill points, prerequisites), see
  [`skillsimply.dbss`](skillsimply_dbss.md).

## Field Names

The record is one row of the `Skill_Table_New` sheet of the version 1784
server datasheets. I matched every record field against every column by
value, twice: that server's own `skill.dbss` against the sheet in the
`datasheet_skilldatatable_*.xlsm` workbooks it was compiled from (27,563
sheet rows of ranks the file has), and client 3474's file against the sheet
in the server's `DataSheets.bexcel` (22,876 shared ranks).

The game code of client 1784 names the fields whose values do not vary. It
reads the row twice, from the sheet and from the file, and both write the same
static status:

- The sheet loader reads each column into one member.
- The file reader reads the record fields in file order into the members.
  Layout 1 is exactly the order it reads.
- `SkillStaticStatus::set()` (named by its own error messages) and the reset
  before each row fill the members no column sets.

The 2016 member is the one of the 2016 client's `gc::SkillStaticStatus` at
the same place in the member order.

| Field | Column | Member | 2016 member | Equal, client 1784 | Equal, client 3474 |
| ----- | ------ | ------ | ----------- | ------------------ | ------------------ |
| `level_1_key` | | `+0x48` | | | |
| `is_attack_skill` | | `+0x58` | `_isAttackSkill` | | |
| `action_name` | `ActionName` | `+0x60` | `_actionName` | 27,543 | 22,624 |
| `action_hash` | `ActionName`, hashed | `+0x90` | `_actionHashKey` | | |
| `is_prompt_for_learning` | `IsPrompt_ForLearning` | `+0x184` | `_isPromptForLearning` | 27,563 | 22,857 |
| `need_skill_point` | `SkillPoint_ForLearning` | `+0xA0` | `_needSkillPointForLearning` | 27,278 | 19,409 |
| `need_level` | `PcLevel_ForLearning` | `+0xA4` | `_needCharacterLevelForLearning` | 27,527 | 22,049 |
| `need_money_for_learning` | `NeedMoney_ForLearning` | `+0xA8` | `_needMoneyForLearning` | 27,563 | 22,876 |
| `need_item_key_for_learning` | `NeedItemID_ForLearning` | `+0xB0` | `_needItemKeyForLearning` | 27,555 | 22,868 |
| `need_item_count_for_learning` | `NeedItemCount_ForLearning` | `+0xB8` | `_needItemCountForLearning` | 27,557 | 22,870 |
| `need_skill_level_1`, `need_skill_no_1` | `NeedSkillLevelNo0_ForLearning`, `NeedSkillNo0_ForLearning` | `+0xC0` | `_needPreSkillKeyForLearning` | 27,559, 27,557 | 22,399, 22,695 |
| `need_skill_level_2`, `need_skill_no_2` | `NeedSkillLevelNo1_ForLearning`, `NeedSkillNo1_ForLearning` | `+0xC4` | `_needPreSkillKeyForLearning` | 27,529, 27,558 | 22,646, 22,795 |
| `do_require_point_need` | | `+0xE0` | `_doRequirePointNeed` | | |
| `require_hp` | `RequireHP` | `+0xE4` | `_requireHp` | 27,563 | 22,876 |
| `resource_cost` | `RequireMP` | `+0xE8` | `_requireMp` | 27,550 | 22,697 |
| `require_sub_resource_point` | `RequireSubResourcePoint` | `+0xEC` | `_requireSubResourcePoint` | 27,563 | 22,875 |
| `sub_resource_type` | `SubResourceType` | `+0xF0` | | 27,563 | 22,876 |
| `stamina_cost` | `RequireSP` | `+0xF4` | `_requireSp` | 27,543 | 22,374 |
| `need_item_key` | `NeedItemID` | `+0xF8` | `_needItemKey` | 27,563 | 22,843 |
| `need_item_count` | `NeedItemCount` | `+0x100` | `_needItemCount` | 27,563 | 22,843 |
| `is_usable_when_alive` | | `+0x108` | `_isUsableWhenAlive` | | |
| `global_reuse_cycle` | `IsGlobalCycle` | `+0x10C` | `_globalReuseCycle` | 27,563 | 22,876 |
| `reuse_group` | `ReuseGroup` | `+0x110` | `_reuseCycleGroup` | 27,563 | 22,516 |
| `cooldown_ms` | `ReuseCycle` | `+0x114` | `_reuseCycle` | 27,547 | 21,520 |
| `buff_ids` | `Buff0` to `Buff9` | `+0x118` | `_buffKey` | 27,468 | 17,756 |
| `description` | `Desc` | `+0x138` | `_description` | 26,693 | 20,737 |
| `script` | `PatternDesc` | `+0x158` | | 26,811 | 16,693 |
| `is_usable_while_in_cool_time` | `UsableInCoolTime` | `+0x183` | `_isUsableWhileInCoolTime` | 27,563 | 22,796 |
| `has_party_buff` | | `+0x17E` | | | |
| `is_expired_in_offline` | `isExpiredInOffline` | `+0x17F` | | 27,563 | 22,875 |
| `balance_channel_skill_no` | `BalanceChannelSkillNo` | `+0x17C` | | 27,559 | 22,876 |
| `is_developing_contents` | `IsDevelopingContents` | `+0x180` | | 27,563 | 22,508 |
| `is_fusion` | `IsFusion` | `+0x181` | | 27,551 | 22,876 |
| `enable_in_water` | `EnableInWater` | `+0x182` | | 27,563 | 22,876 |
| `preview_action_hash` | `PreviewActionName`, hashed | `+0x80` | | | |
| `dummy_monster_distance` | `DummyMonsterDistance` | `+0x84` | | 27,558 | 22,763 |
| `black_skill_key` | `BlackSkillNo`, as a level 1 key | `+0x94` | | 27,563 | 22,774 |
| `adrenalin_point` | `AdrenalinPoint` | `+0x98` | | 27,563 | 22,769 |
| `link_tooltip_skill_key` | `LinkToolTipSkillNo`, as a level 1 key | `+0x9C` | | 27,563 | 22,837 |
| `next_skill_keys` | | `+0xC8` | `_postSkillsAfterLearning` | | |
| `text_no` | | `+0x2B0` | | | |
| `related_cool_time_skill_keys` | `RelatedCoolTimeSkillNo`, as level 1 keys | `+0x188` | | 27,551 | 22,871 |
| `special_weapon_hit_effects` (Layouts 1 and 2) | `SpecialWeaponHitEffect` | `+0x1A0` | | 27,563 | |
| `target_search_angle` | `TargetSearchAngle` | `+0x1B8` | | 27,563 | 22,862 |
| `is_except_cool_time` | `ExceptCoolTime` | `+0x185` | | 27,563 | 22,875 |

Most columns are `0` or empty on nearly every row, so the equal counts alone
say little for them; the member chain names them. The client 3474 counts are
lower where a private server edited balance values (skill points, costs,
cooldowns, buffs) or the live client added text. The fields that were
`name`, `name_hash` and `base_skill_keys` in earlier versions of this doc
take the column names `action_name`, `action_hash` and
`related_cool_time_skill_keys`, and `unknown_f32` is `target_search_angle`.
`resource_cost` and `stamina_cost` are u32, as the server reads them; their
values fit the u16 the doc gave them before.

- `level_1_key` is no column: `set()` looks up the skill type of
  `skill_no << 16 | 1` and stores its key and a pointer to it (the 2016
  `_skillType`).
- `is_attack_skill` has no column either, and neither the loader nor
  `set()` writes it. Its name rests on the member order: in both structs it
  is the bool after the skill type and Awakening pointers and right before
  the action name. The 2016 `_dontUse` sits right after `_key` instead. On
  client 3474 it is `1` on 8,738 records, and on Wizard it follows the
  damage line of the tooltip on 7 of 8 skills checked in game, see the
  `skillsimply.dbss` Notes. It is not the `DoCheckHit` column: on the
  server's own file the two agree on 25,343 of 26,639 sheet rows, with 895
  attack skills that have no `DoCheckHit` and 243 the other way. No other
  attack column matches it (`ApplyNumber`, `VariedHit`, `StunValue`, the
  attack dice, the `Skill_Attack_Table` sheet).
- `has_party_buff` has no column. The server's skill check sets it when a buff
  of the skill is a party buff, and logs an error when one buff of the skill
  is a party buff and another is not. It is `1` on exactly the skills with an
  `is_party_buff` in [`buff.dbss`](buff_dbss.md): 173 on clients 3235 and
  3242, 178 on 3561, such as the "[Party]" elixirs and "[Event] Energy of
  Happiness", and none on 1784. No skill of these clients mixes the two kinds.
- `text_no` has no column. Checked in the game code of client 1784: the client
  opens this row when it runs with split language files.
- `do_require_point_need` is set by `set()` when `require_hp`,
  `resource_cost` or `require_sub_resource_point` is not `0`, and holds
  exactly that on all 30,487 records of client 3474 (`1` on 3,582).
- `is_usable_when_alive` is `1` after the reset and no column changes it.
  On client 3474 it is `0` on 13 records: the item skills "Necklace of
  Resurrection" (Lv. 1 and 2), "Mount Consumable: Revive Mount", "[Savage]
  Medical Kit Resurrection", "Special Revival Potion", and the eight skills
  15280 to 15287 (such as "Strategic Revival" and "Summon Ogre").
- `require_hp` is set on one record of client 3474, "Beast Form" (1031),
  at `250.0`. The skill tooltip Lua reads it as `_requireHp` next to
  `_requireMp` and `_requireSp`.
- `sub_resource_type` is `2` on 19 guild skills (65201 to 65227) and `1` on
  five Matchlock skills (15339 to 15472) on client 3474;
  `require_sub_resource_point` is `1` on five class skills, such as
  "Augmentation" and "Dragon's Calling". What the two resources are is not
  named in the sources.
- `reuse_group` is a u32 from client 3242 on and a u16 before, as the key of
  [`reusegroup.bss`](../bss/reusegroup_bss.md) is. The non-zero values are
  exactly the keys of that table on clients 3235, 3242 and 3561.
- `is_active_item_skill` is `1` on exactly the skills of
  [`enchantactiveskillitem.bss`](../bss/enchantactiveskillitem_bss.md), the
  "Blessing of Taebaek", "Blessing of Asadal" and "Fury of Asadal" ranks that
  belts and necklaces grant: 6 skills on nine clients from 2250 to 2602, 18 on
  seven clients from 2709 to 3561. The table is older than the flag (client
  2171, the flag came with client 2250). The name is the skill window's `ToClient_IsActiveItemSkill(skillKey)`, see
  [`panel_window_skillgroup_all_2.luac`](../lua/panel_window_skillgroup_all_2_luac.md).
- `global_reuse_cycle`: the loader stores `1000` when `IsGlobalCycle` is
  set, else `0`. No row sets it.
- `is_expired_in_offline` is `1` on 24 records of client 3474, such as
  "Returnstone", "Compass", "Telescope" and "Reset Barter".
- `enable_in_water` is `1` on 15 records of client 3474, all HP potions
  ("HP Recovery Potion (Small)" to "(Huge)", "[Hardcore] HP Potion").
- `is_developing_contents` is `1` on 1,233 records of client 3474. The
  loader reads it before every other column of the row.
- `preview_action_hash` is set on 6,948 records of client 3474, with 1,611
  values. The loader hashes `PreviewActionName` with a different routine
  from `ActionName`, and no preview name is also an action name, so I could not check the two
  hashes against each other.
- `dummy_monster_distance` is the column's three comma-separated numbers
  as floats. On client 3474 the third is set on 8,326 records, most often
  `200.0` (3,337; `900.0` on "Soul Shower III"), the first on 39 and the
  second on none.
- `black_skill_key` and `link_tooltip_skill_key` are the level 1 keys of the
  `BlackSkillNo` and `LinkToolTipSkillNo` skill numbers. All 677 and 107 on
  client 3474 are `skill.dbss` keys: "Sahee's Descent III" names "Black
  Spirit: Sahee's Descent III", and "Flow: Brimbolt Wave" names
  "Succession: Flow: Brimbolt Wave". The skill tooltip Lua reads them with
  `getlinkBlackSkillNo` and `getLinkTooltipSkillNo`.
- `adrenalin_point` is set on 682 records of client 3474, mostly `10000`
  and `20000`.
- `related_cool_time_skill_keys`: the loader splits the column at commas
  and stores each skill number as a level 1 key. Of the 132 shared ranks
  where the bexcel or client 3474 has a list, 127 hold the same keys. The
  1784 file has no Core skills and stores no list; the 12 `.xlsm` rows with
  a value are in `datasheet_skilldatatable_pc_ninja22.xlsm`, a workbook the
  server's sheet load list (`loaddatafilelist.txt`) does not name.
- `target_search_angle`: the loader reads the column as an integer and
  stores it as a float when the cell is set; the reset sets `-1.0`. On the
  1784 file it is `0.0` on exactly the 605 rows whose cell is `0` and
  `-1.0` on the rest.
- The file does not hold `ContentsGroupKey` (see `skillsimply.dbss`),
  `DoCheckHit`, `VariedHit`, `ApplyNumber`, `BuffApplyRate`, `StunValue`,
  the attack dice columns (`DDD` to `HMPV`) or `DoNotTranslate`: the loader
  writes their members and the file reader does not.

## Open Questions

### What does `unknown_end` hold?

The byte came with `is_active_item_skill` after client 2243 and is `0` on
every record of the 16 clients from 2250 to 3561 I checked. The skill window
has a second call for these skills, `ToClient_IsActiveItemLearnSkillAutoLearn`,
which could read it, or `unknown_0c` of `enchantactiveskillitem.bss`.
