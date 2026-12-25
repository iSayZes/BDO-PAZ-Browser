# `pet.dbss` Format

## Purpose

Defines one record per pet: species, tier, level cap, EXP table, look, icon path, market price fields, the loot, race and base skills, the equip-skill roll pool and the ten action rates. Each record is a specific pet at a specific tier (e.g. "Dog variant #40 at Tier 4"); fairies are pet records too (`pet_type` 1). Companion `petoffset.dbss` enables O(1) lookup by pet ID.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes   | Records                     | Row bytes                  |
| ------ | -------------- | ---------------- | ------- | --------------------------- | -------------------------- |
| 2      | 3561 and later | `pet.dbss`       | 384,114 | 2,009 Payload, 2,009 Record | 182 to 196, 187 on average |
| 2      | 3561 and later | `petoffset.dbss` | 24,112  | 2,009 Offset Row            | 12                         |
| 1      | 1685 to 3537   | `pet.dbss`       | 376,078 | 2,009 Payload, 2,009 Record | 180 to 194, 185 on average |
| 1      | 1685 to 3537   | `petoffset.dbss` | 20,094  | 2,009 Offset Row            | 10                         |

| Layout | File             | Known             | Unknown         |
| ------ | ---------------- | ----------------- | --------------- |
| 2      | `pet.dbss`       | 366,033 B (95.3%) | 18,081 B (4.7%) |
| 2      | `petoffset.dbss` | 20,094 B (83.3%)  | 4,018 B (16.7%) |
| 1      | `pet.dbss`       | 357,997 B (95.2%) | 18,081 B (4.8%) |
| 1      | `petoffset.dbss` | 16,076 B (80.0%)  | 4,018 B (20.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `a482bb7e4fa4`  |
| 3537   | Layout 1             | `a482bb7e4fa4`  |
| 3483   | Layout 1             | `a482bb7e4fa4`  |
| 3482   | Layout 1             | `a482bb7e4fa4`  |
| 3474   | Layout 1             | `a482bb7e4fa4`  |
| 3473   | Layout 1             | `a482bb7e4fa4`  |
| 3464   | Layout 1             | `a482bb7e4fa4`  |
| 3458   | Layout 1             | `a482bb7e4fa4`  |
| 3454   | Layout 1             | `a482bb7e4fa4`  |
| 3444   | Layout 1             | `a482bb7e4fa4`  |
| 3435   | Layout 1             | `a482bb7e4fa4`  |
| 3426   | Layout 1             | `a482bb7e4fa4`  |
| 3418   | Layout 1             | `a482bb7e4fa4`  |
| 3412   | Layout 1             | `a482bb7e4fa4`  |
| 3402   | Layout 1             | `a482bb7e4fa4`  |
| 3396   | Layout 1             | `a482bb7e4fa4`  |
| 3387   | Layout 1             | `a482bb7e4fa4`  |
| 3381   | Layout 1             | `a482bb7e4fa4`  |
| 3373   | Layout 1             | `a482bb7e4fa4`  |
| 3364   | Layout 1             | `a482bb7e4fa4`  |
| 3356   | Layout 1             | `a482bb7e4fa4`  |
| 3349   | Layout 1             | `a482bb7e4fa4`  |
| 3342   | Layout 1             | `a482bb7e4fa4`  |
| 3335   | Layout 1             | `a482bb7e4fa4`  |
| 3326   | Layout 1             | `a482bb7e4fa4`  |
| 3321   | Layout 1             | `a482bb7e4fa4`  |
| 3314   | Layout 1             | `a482bb7e4fa4`  |
| 3303   | Layout 1             | `a482bb7e4fa4`  |
| 3302   | Layout 1             | `a482bb7e4fa4`  |
| 3293   | Layout 1             | `a482bb7e4fa4`  |
| 3283   | Layout 1             | `a482bb7e4fa4`  |
| 3275   | Layout 1             | `a482bb7e4fa4`  |
| 3267   | Layout 1             | `a482bb7e4fa4`  |
| 3258   | Layout 1             | `a482bb7e4fa4`  |
| 3251   | Layout 1             | `a482bb7e4fa4`  |
| 3242   | Layout 1             | `a482bb7e4fa4`  |
| 3235   | Layout 1             | `a482bb7e4fa4`  |
| 3229   | Layout 1             | `a482bb7e4fa4`  |
| 3212   | Layout 1             | `a482bb7e4fa4`  |
| 3203   | Layout 1             | `a482bb7e4fa4`  |
| 3193   | Layout 1             | `a482bb7e4fa4`  |
| 3186   | Layout 1             | `a482bb7e4fa4`  |
| 3177   | Layout 1             | `a482bb7e4fa4`  |
| 3169   | Layout 1             | `a482bb7e4fa4`  |
| 3158   | Layout 1             | `a482bb7e4fa4`  |
| 3151   | Layout 1             | `a482bb7e4fa4`  |
| 3144   | Layout 1             | `a482bb7e4fa4`  |
| 3133   | Layout 1             | `a482bb7e4fa4`  |
| 3125   | Layout 1             | `a482bb7e4fa4`  |
| 3118   | Layout 1             | `a482bb7e4fa4`  |
| 3111   | Layout 1             | `a482bb7e4fa4`  |
| 3103   | Layout 1             | `a482bb7e4fa4`  |
| 3095   | Layout 1             | `a482bb7e4fa4`  |
| 3086   | Layout 1             | `a482bb7e4fa4`  |
| 3072   | Layout 1             | `a482bb7e4fa4`  |
| 3062   | Layout 1             | `a482bb7e4fa4`  |
| 3052   | Layout 1             | `a482bb7e4fa4`  |
| 3045   | Layout 1             | `a482bb7e4fa4`  |
| 3037   | Layout 1             | `a482bb7e4fa4`  |
| 3030   | Layout 1             | `a482bb7e4fa4`  |
| 3021   | Layout 1             | `a482bb7e4fa4`  |
| 3012   | Layout 1             | `a482bb7e4fa4`  |
| 3002   | Layout 1             | `a482bb7e4fa4`  |
| 2995   | Layout 1             | `a482bb7e4fa4`  |
| 2987   | Layout 1             | `a482bb7e4fa4`  |
| 2978   | Layout 1             | `a482bb7e4fa4`  |
| 2970   | Layout 1             | `a482bb7e4fa4`  |
| 2959   | Layout 1             | `a482bb7e4fa4`  |
| 2951   | Layout 1             | `a482bb7e4fa4`  |
| 2942   | Layout 1             | `a482bb7e4fa4`  |
| 2935   | Layout 1             | `a482bb7e4fa4`  |
| 2932   | Layout 1             | `a482bb7e4fa4`  |
| 2923   | Layout 1             | `a482bb7e4fa4`  |
| 2919   | Layout 1             | `a482bb7e4fa4`  |
| 2907   | Layout 1             | `a482bb7e4fa4`  |
| 2900   | Layout 1             | `a482bb7e4fa4`  |
| 2891   | Layout 1             | `a482bb7e4fa4`  |
| 2882   | Layout 1             | `a482bb7e4fa4`  |
| 2872   | Layout 1             | `a482bb7e4fa4`  |
| 2863   | Layout 1             | `a482bb7e4fa4`  |
| 2855   | Layout 1             | `a482bb7e4fa4`  |
| 2849   | Layout 1             | `a482bb7e4fa4`  |
| 2844   | Layout 1             | `a482bb7e4fa4`  |
| 2834   | Layout 1             | `a482bb7e4fa4`  |
| 2825   | Layout 1             | `a482bb7e4fa4`  |
| 2819   | Layout 1             | `a482bb7e4fa4`  |
| 2811   | Layout 1             | `a482bb7e4fa4`  |
| 2803   | Layout 1             | `a482bb7e4fa4`  |
| 2794   | Layout 1             | `a482bb7e4fa4`  |
| 2783   | Layout 1             | `a482bb7e4fa4`  |
| 2774   | Layout 1             | `a482bb7e4fa4`  |
| 2765   | Layout 1             | `a482bb7e4fa4`  |
| 2756   | Layout 1             | `a482bb7e4fa4`  |
| 2750   | Layout 1             | `a482bb7e4fa4`  |
| 2743   | Layout 1             | `a482bb7e4fa4`  |
| 2736   | Layout 1             | `a482bb7e4fa4`  |
| 2726   | Layout 1             | `a482bb7e4fa4`  |
| 2717   | Layout 1             | `a482bb7e4fa4`  |
| 2709   | Layout 1             | `a482bb7e4fa4`  |
| 2703   | Layout 1             | `a482bb7e4fa4`  |
| 2695   | Layout 1             | `a482bb7e4fa4`  |
| 2684   | Layout 1             | `a482bb7e4fa4`  |
| 2672   | Layout 1             | `a482bb7e4fa4`  |
| 2665   | Layout 1             | `a482bb7e4fa4`  |
| 2657   | Layout 1             | `a482bb7e4fa4`  |
| 2649   | Layout 1             | `a482bb7e4fa4`  |
| 2644   | Layout 1             | `a482bb7e4fa4`  |
| 2637   | Layout 1             | `a482bb7e4fa4`  |
| 2629   | Layout 1             | `a482bb7e4fa4`  |
| 2619   | Layout 1             | `a482bb7e4fa4`  |
| 2612   | Layout 1             | `a482bb7e4fa4`  |
| 2606   | Layout 1             | `a482bb7e4fa4`  |
| 2602   | Layout 1             | `a482bb7e4fa4`  |
| 2601   | Layout 1             | `a482bb7e4fa4`  |
| 2592   | Layout 1             | `a482bb7e4fa4`  |
| 2583   | Layout 1             | `a482bb7e4fa4`  |
| 2575   | Layout 1             | `a482bb7e4fa4`  |
| 2567   | Layout 1             | `a482bb7e4fa4`  |
| 2560   | Layout 1             | `a482bb7e4fa4`  |
| 2553   | Layout 1             | `a482bb7e4fa4`  |
| 2545   | Layout 1             | `a482bb7e4fa4`  |
| 2538   | Layout 1             | `a482bb7e4fa4`  |
| 2529   | Layout 1             | `a482bb7e4fa4`  |
| 2519   | Layout 1             | `a482bb7e4fa4`  |
| 2513   | Layout 1             | `a482bb7e4fa4`  |
| 2510   | Layout 1             | `a482bb7e4fa4`  |
| 2507   | Layout 1             | `a482bb7e4fa4`  |
| 2503   | Layout 1             | `a482bb7e4fa4`  |
| 2498   | Layout 1             | `a482bb7e4fa4`  |
| 2492   | Layout 1             | `a482bb7e4fa4`  |
| 2487   | Layout 1             | `a482bb7e4fa4`  |
| 2480   | Layout 1             | `a482bb7e4fa4`  |
| 2474   | Layout 1             | `a482bb7e4fa4`  |
| 2468   | Layout 1             | `a482bb7e4fa4`  |
| 2460   | Layout 1             | `a482bb7e4fa4`  |
| 2453   | Layout 1             | `a482bb7e4fa4`  |
| 2444   | Layout 1             | `a482bb7e4fa4`  |
| 2438   | Layout 1             | `a482bb7e4fa4`  |
| 2434   | Layout 1             | `a482bb7e4fa4`  |
| 2429   | Layout 1             | `a482bb7e4fa4`  |
| 2421   | Layout 1             | `a482bb7e4fa4`  |
| 2414   | Layout 1             | `a482bb7e4fa4`  |
| 2407   | Layout 1             | `a482bb7e4fa4`  |
| 2401   | Layout 1             | `a482bb7e4fa4`  |
| 2397   | Layout 1             | `a482bb7e4fa4`  |
| 2393   | Layout 1             | `a482bb7e4fa4`  |
| 2384   | Layout 1             | `a482bb7e4fa4`  |
| 2378   | Layout 1             | `a482bb7e4fa4`  |
| 2372   | Layout 1             | `a482bb7e4fa4`  |
| 2358   | Layout 1             | `a482bb7e4fa4`  |
| 2352   | Layout 1             | `a482bb7e4fa4`  |
| 2347   | Layout 1             | `a482bb7e4fa4`  |
| 2343   | Layout 1             | `a482bb7e4fa4`  |
| 2335   | Layout 1             | `a482bb7e4fa4`  |
| 2327   | Layout 1             | `a482bb7e4fa4`  |
| 2324   | Layout 1             | `a482bb7e4fa4`  |
| 2319   | Layout 1             | `a482bb7e4fa4`  |
| 2313   | Layout 1             | `a482bb7e4fa4`  |
| 2308   | Layout 1             | `a482bb7e4fa4`  |
| 2302   | Layout 1             | `a482bb7e4fa4`  |
| 2295   | Layout 1             | `a482bb7e4fa4`  |
| 2290   | Layout 1             | `a482bb7e4fa4`  |
| 2284   | Layout 1             | `a482bb7e4fa4`  |
| 2276   | Layout 1             | `a482bb7e4fa4`  |
| 2269   | Layout 1             | `a482bb7e4fa4`  |
| 2259   | Layout 1             | `a482bb7e4fa4`  |
| 2250   | Layout 1             | `a482bb7e4fa4`  |
| 2243   | Layout 1             | `a482bb7e4fa4`  |
| 2235   | Layout 1             | `a482bb7e4fa4`  |
| 2229   | Layout 1             | `a482bb7e4fa4`  |
| 2224   | Layout 1             | `a482bb7e4fa4`  |
| 2218   | Layout 1             | `a482bb7e4fa4`  |
| 2215   | Layout 1             | `a482bb7e4fa4`  |
| 2207   | Layout 1             | `a482bb7e4fa4`  |
| 2203   | Layout 1             | `a482bb7e4fa4`  |
| 2196   | Layout 1             | `a482bb7e4fa4`  |
| 2192   | Layout 1             | `a482bb7e4fa4`  |
| 2189   | Layout 1             | `a482bb7e4fa4`  |
| 2183   | Layout 1             | `a482bb7e4fa4`  |
| 2179   | Layout 1             | `a482bb7e4fa4`  |
| 2171   | Layout 1             | `a482bb7e4fa4`  |
| 2163   | Layout 1             | `a482bb7e4fa4`  |
| 2156   | Layout 1             | `a482bb7e4fa4`  |
| 2151   | Layout 1             | `a482bb7e4fa4`  |
| 2147   | Layout 1             | `a482bb7e4fa4`  |
| 2142   | Layout 1             | `a482bb7e4fa4`  |
| 2138   | Layout 1             | `a482bb7e4fa4`  |
| 2134   | Layout 1             | `a482bb7e4fa4`  |
| 2130   | Layout 1             | `a482bb7e4fa4`  |
| 2122   | Layout 1             | `a482bb7e4fa4`  |
| 2107   | Layout 1             | `a482bb7e4fa4`  |
| 2098   | Layout 1             | `a482bb7e4fa4`  |
| 2089   | Layout 1             | `a482bb7e4fa4`  |
| 2081   | Layout 1             | `a482bb7e4fa4`  |
| 2073   | Layout 1             | `a482bb7e4fa4`  |
| 2067   | Layout 1             | `a482bb7e4fa4`  |
| 2063   | Layout 1             | `a482bb7e4fa4`  |
| 2059   | Layout 1             | `a482bb7e4fa4`  |
| 2052   | Layout 1             | `a482bb7e4fa4`  |
| 2044   | Layout 1             | `a482bb7e4fa4`  |
| 2039   | Layout 1             | `a482bb7e4fa4`  |
| 2032   | Layout 1             | `a482bb7e4fa4`  |
| 2025   | Layout 1             | `a482bb7e4fa4`  |
| 2011   | Layout 1             | `a482bb7e4fa4`  |
| 2005   | Layout 1             | `a482bb7e4fa4`  |
| 2000   | Layout 1             | `a482bb7e4fa4`  |
| 1996   | Layout 1             | `a482bb7e4fa4`  |
| 1991   | Layout 1             | `a482bb7e4fa4`  |
| 1985   | Layout 1             | `a482bb7e4fa4`  |
| 1980   | Layout 1             | `a482bb7e4fa4`  |
| 1969   | Layout 1             | `a482bb7e4fa4`  |
| 1964   | Layout 1             | `a482bb7e4fa4`  |
| 1958   | Layout 1             | `a482bb7e4fa4`  |
| 1950   | Layout 1             | `a482bb7e4fa4`  |
| 1945   | Layout 1             | `a482bb7e4fa4`  |
| 1937   | Layout 1             | `a482bb7e4fa4`  |
| 1933   | Layout 1             | `a482bb7e4fa4`  |
| 1927   | Layout 1             | `a482bb7e4fa4`  |
| 1921   | Layout 1             | `a482bb7e4fa4`  |
| 1914   | Layout 1             | `a482bb7e4fa4`  |
| 1908   | Layout 1             | `a482bb7e4fa4`  |
| 1897   | Layout 1             | `a482bb7e4fa4`  |
| 1892   | Layout 1             | `a482bb7e4fa4`  |
| 1886   | Layout 1             | `a482bb7e4fa4`  |
| 1881   | Layout 1             | `a482bb7e4fa4`  |
| 1871   | Layout 1             | `a482bb7e4fa4`  |
| 1866   | Layout 1             | `a482bb7e4fa4`  |
| 1862   | Layout 1             | `a482bb7e4fa4`  |
| 1854   | Layout 1             | `a482bb7e4fa4`  |
| 1846   | Layout 1             | `a482bb7e4fa4`  |
| 1838   | Layout 1             | `a482bb7e4fa4`  |
| 1832   | Layout 1             | `a482bb7e4fa4`  |
| 1826   | Layout 1             | `a482bb7e4fa4`  |
| 1822   | Layout 1             | `a482bb7e4fa4`  |
| 1818   | Layout 1             | `a482bb7e4fa4`  |
| 1804   | Layout 1             | `a482bb7e4fa4`  |
| 1794   | Layout 1             | `a482bb7e4fa4`  |
| 1790   | Layout 1             | `a482bb7e4fa4`  |
| 1784   | Layout 1             | `a482bb7e4fa4`  |
| 1774   | Layout 1             | `a482bb7e4fa4`  |
| 1771   | Layout 1             | `a482bb7e4fa4`  |
| 1762   | Layout 1             | `a482bb7e4fa4`  |
| 1759   | Layout 1             | `a482bb7e4fa4`  |
| 1754   | Layout 1             | `a482bb7e4fa4`  |
| 1749   | Layout 1             | `a482bb7e4fa4`  |
| 1743   | Layout 1             | `a482bb7e4fa4`  |
| 1737   | Layout 1             | `a482bb7e4fa4`  |
| 1731   | Layout 1             | `a482bb7e4fa4`  |
| 1725   | Layout 1             | `a482bb7e4fa4`  |
| 1717   | Layout 1             | `a482bb7e4fa4`  |
| 1710   | Layout 1             | `a482bb7e4fa4`  |
| 1704   | Layout 1             | `a482bb7e4fa4`  |
| 1698   | Layout 1             | `a482bb7e4fa4`  |
| 1690   | Layout 1             | `a482bb7e4fa4`  |
| 1685   | Layout 1             | `a482bb7e4fa4`  |
| 1680   | No documented layout | `a482bb7e4fa4`  |
| 1674   | No documented layout | `a482bb7e4fa4`  |
| 1668   | No documented layout | `a482bb7e4fa4`  |
| 1659   | No documented layout | `a482bb7e4fa4`  |
| 1649   | No documented layout | `a482bb7e4fa4`  |
| 1642   | No documented layout | `a482bb7e4fa4`  |
| 1636   | No documented layout | `a482bb7e4fa4`  |
| 1628   | No documented layout | `a482bb7e4fa4`  |
| 1622   | No documented layout | `a482bb7e4fa4`  |
| 1614   | No documented layout | `a482bb7e4fa4`  |
| 1608   | No documented layout | `a482bb7e4fa4`  |
| 1602   | No documented layout | `a482bb7e4fa4`  |
| 1598   | No documented layout | `a482bb7e4fa4`  |
| 1594   | No documented layout | `a482bb7e4fa4`  |
| 1590   | No documented layout | `a482bb7e4fa4`  |
| 1587   | No documented layout | `a482bb7e4fa4`  |
| 1584   | No documented layout | `a482bb7e4fa4`  |
| 1579   | No documented layout | `a482bb7e4fa4`  |
| 1572   | No documented layout | `a482bb7e4fa4`  |
| 1565   | No documented layout | `a482bb7e4fa4`  |
| 1559   | No documented layout | `a482bb7e4fa4`  |
| 1554   | No documented layout | `a482bb7e4fa4`  |
| 1547   | No documented layout | `a482bb7e4fa4`  |
| 1537   | No documented layout | `a482bb7e4fa4`  |
| 1529   | No documented layout | `a482bb7e4fa4`  |
| 1524   | No documented layout | `a482bb7e4fa4`  |
| 1519   | No documented layout | `a482bb7e4fa4`  |
| 1509   | No documented layout | `a482bb7e4fa4`  |
| 1506   | No documented layout | `a482bb7e4fa4`  |
| 1504   | No documented layout | `a482bb7e4fa4`  |
| 1500   | No documented layout | `a482bb7e4fa4`  |
| 1493   | No documented layout | `a482bb7e4fa4`  |
| 1489   | No documented layout | `a482bb7e4fa4`  |
| 1485   | No documented layout | `a482bb7e4fa4`  |
| 1481   | No documented layout | `a482bb7e4fa4`  |
| 1474   | No documented layout | `a482bb7e4fa4`  |
| 1466   | No documented layout | `a482bb7e4fa4`  |
| 1462   | No documented layout | `a482bb7e4fa4`  |
| 1459   | No documented layout | `a482bb7e4fa4`  |
| 1453   | No documented layout | `a482bb7e4fa4`  |
| 1450   | No documented layout | `a482bb7e4fa4`  |
| 1445   | No documented layout | `a482bb7e4fa4`  |
| 1439   | No documented layout | `a482bb7e4fa4`  |
| 1433   | No documented layout | `a482bb7e4fa4`  |
| 1430   | No documented layout | `a482bb7e4fa4`  |
| 1426   | No documented layout | `a482bb7e4fa4`  |
| 1421   | No documented layout | `a482bb7e4fa4`  |
| 1417   | No documented layout | `a482bb7e4fa4`  |
| 1416   | No documented layout | `a482bb7e4fa4`  |
| 1409   | No documented layout | `a482bb7e4fa4`  |
| 1405   | No documented layout | `a482bb7e4fa4`  |
| 1401   | No documented layout | `a482bb7e4fa4`  |
| 1396   | No documented layout | `a482bb7e4fa4`  |
| 1391   | No documented layout | `a482bb7e4fa4`  |
| 1390   | No documented layout | `a482bb7e4fa4`  |
| 1386   | No documented layout | `a482bb7e4fa4`  |
| 1381   | No documented layout | `a482bb7e4fa4`  |
| 1379   | No documented layout | `a482bb7e4fa4`  |
| 1372   | No documented layout | `a482bb7e4fa4`  |
| 1366   | No documented layout | `a482bb7e4fa4`  |
| 1364   | No documented layout | `a482bb7e4fa4`  |
| 1363   | No documented layout | `a482bb7e4fa4`  |
| 1360   | No documented layout | `a482bb7e4fa4`  |
| 1358   | No documented layout | `a482bb7e4fa4`  |
| 1355   | No documented layout | `a482bb7e4fa4`  |
| 1351   | No documented layout | `a482bb7e4fa4`  |
| 1348   | No documented layout | `a482bb7e4fa4`  |
| 1346   | No documented layout | `a482bb7e4fa4`  |
| 1341   | No documented layout | `a482bb7e4fa4`  |
| 1340   | No documented layout | `a482bb7e4fa4`  |
| 1338   | No documented layout | `a482bb7e4fa4`  |
| 1335   | No documented layout | `a482bb7e4fa4`  |
| 1333   | No documented layout | `a482bb7e4fa4`  |
| 1329   | No documented layout | `a482bb7e4fa4`  |
| 1327   | No documented layout | `a482bb7e4fa4`  |
| 1324   | No documented layout | `a482bb7e4fa4`  |
| 1321   | No documented layout | `a482bb7e4fa4`  |
| 1319   | No documented layout | `a482bb7e4fa4`  |
| 1318   | No documented layout | `a482bb7e4fa4`  |
| 1316   | No documented layout | `a482bb7e4fa4`  |
| 1313   | No documented layout | `a482bb7e4fa4`  |
| 1311   | No documented layout | `a482bb7e4fa4`  |
| 1309   | No documented layout | `a482bb7e4fa4`  |
| 1304   | No documented layout | `a482bb7e4fa4`  |
| 1292   | No documented layout | `a482bb7e4fa4`  |
| 1286   | No documented layout | `a482bb7e4fa4`  |
| 1280   | No file              | `a482bb7e4fa4`  |
| 1276   | No file              | `a482bb7e4fa4`  |
| 1267   | No documented layout | `a482bb7e4fa4`  |
| 1261   | No documented layout | `a482bb7e4fa4`  |
| 1256   | No file              | `a482bb7e4fa4`  |
| 1250   | No file              | `a482bb7e4fa4`  |
| 1246   | No file              | `a482bb7e4fa4`  |
| 1239   | No file              | `a482bb7e4fa4`  |
| 1230   | No file              | `a482bb7e4fa4`  |
| 1226   | No file              | `a482bb7e4fa4`  |
| 1220   | No file              | `a482bb7e4fa4`  |
| 1217   | No file              | `a482bb7e4fa4`  |
| 1211   | No file              | `a482bb7e4fa4`  |
| 1210   | No file              | `a482bb7e4fa4`  |
| 1208   | No file              | `a482bb7e4fa4`  |
| 1203   | No file              | `a482bb7e4fa4`  |
| 1197   | No file              | `a482bb7e4fa4`  |
| 1194   | No file              | `a482bb7e4fa4`  |
| 1192   | No file              | `a482bb7e4fa4`  |
| 1187   | No file              | `a482bb7e4fa4`  |
| 1183   | No file              | `a482bb7e4fa4`  |
| 1177   | No file              | `a482bb7e4fa4`  |
| 1173   | No file              | `a482bb7e4fa4`  |
| 1167   | No file              | `a482bb7e4fa4`  |
| 1164   | No file              | `a482bb7e4fa4`  |
| 1156   | No file              | `a482bb7e4fa4`  |
| 1149   | No file              | `a482bb7e4fa4`  |
| 1144   | No file              | `a482bb7e4fa4`  |
| 1137   | No file              | `a482bb7e4fa4`  |
| 1132   | No file              | `a482bb7e4fa4`  |
| 1127   | No file              | `a482bb7e4fa4`  |
| 1122   | No file              | `a482bb7e4fa4`  |
| 1118   | No file              | `a482bb7e4fa4`  |
| 1114   | No file              | `a482bb7e4fa4`  |
| 1109   | No file              | `a482bb7e4fa4`  |
| 1102   | No file              | `a482bb7e4fa4`  |
| 1096   | No file              | `a482bb7e4fa4`  |
| 1088   | No file              | `a482bb7e4fa4`  |
| 1081   | No file              | `a482bb7e4fa4`  |
| 1076   | No file              | `a482bb7e4fa4`  |
| 1069   | No file              | `a482bb7e4fa4`  |
| 1064   | No file              | `a482bb7e4fa4`  |
| 1058   | No file              | `a482bb7e4fa4`  |
| 1051   | No file              | `a482bb7e4fa4`  |
| 1044   | No file              | `a482bb7e4fa4`  |
| 1036   | No file              | `a482bb7e4fa4`  |
| 1026   | No file              | `a482bb7e4fa4`  |
| 1016   | No file              | `a482bb7e4fa4`  |
| 1009   | No file              | `a482bb7e4fa4`  |
| 1005   | No file              | `a482bb7e4fa4`  |
| 1000   | No file              | `a482bb7e4fa4`  |
| 998    | No file              | `a482bb7e4fa4`  |
| 990    | No file              | `a482bb7e4fa4`  |
| 979    | No file              | `a482bb7e4fa4`  |
| 972    | No file              | `a482bb7e4fa4`  |
| 963    | No file              | `a482bb7e4fa4`  |
| 955    | No file              | `a482bb7e4fa4`  |
| 946    | No file              | `a482bb7e4fa4`  |
| 938    | No file              | `a482bb7e4fa4`  |
| 927    | No file              | `a482bb7e4fa4`  |
| 911    | No file              | `a482bb7e4fa4`  |
| 904    | No file              | `a482bb7e4fa4`  |
| 899    | No file              | `a482bb7e4fa4`  |
| 894    | No file              | `a482bb7e4fa4`  |
| 885    | No file              | `a482bb7e4fa4`  |
| 879    | No file              | `a482bb7e4fa4`  |
| 872    | No file              | `a482bb7e4fa4`  |
| 864    | No file              | `a482bb7e4fa4`  |
| 855    | No file              | `a482bb7e4fa4`  |
| 853    | No file              | `a482bb7e4fa4`  |
| 845    | No file              | `a482bb7e4fa4`  |
| 837    | No file              | `a482bb7e4fa4`  |
| 829    | No file              | `a482bb7e4fa4`  |
| 822    | No file              | `a482bb7e4fa4`  |
| 814    | No file              | `a482bb7e4fa4`  |
| 805    | No file              | `a482bb7e4fa4`  |
| 794    | No file              | `a482bb7e4fa4`  |
| 787    | No file              | `a482bb7e4fa4`  |
| 780    | No file              | `a482bb7e4fa4`  |
| 771    | No file              | `a482bb7e4fa4`  |
| 760    | No file              | `a482bb7e4fa4`  |
| 748    | No file              | `a482bb7e4fa4`  |
| 741    | No file              | `a482bb7e4fa4`  |
| 736    | No file              | `a482bb7e4fa4`  |
| 731    | No file              | `a482bb7e4fa4`  |
| 723    | No file              | `a482bb7e4fa4`  |
| 711    | No file              | `a482bb7e4fa4`  |
| 707    | No file              | `a482bb7e4fa4`  |
| 697    | No file              | `a482bb7e4fa4`  |
| 689    | No file              | `a482bb7e4fa4`  |
| 683    | No file              | `a482bb7e4fa4`  |
| 678    | No file              | `a482bb7e4fa4`  |
| 670    | No file              | `a482bb7e4fa4`  |
| 661    | No file              | `a482bb7e4fa4`  |
| 656    | No file              | `a482bb7e4fa4`  |
| 652    | No file              | `a482bb7e4fa4`  |
| 643    | No file              | `a482bb7e4fa4`  |
| 637    | No file              | `a482bb7e4fa4`  |
| 630    | No file              | `a482bb7e4fa4`  |
| 627    | No file              | `a482bb7e4fa4`  |
| 621    | No file              | `a482bb7e4fa4`  |
| 617    | No file              | `a482bb7e4fa4`  |
| 615    | No file              | `a482bb7e4fa4`  |
| 606    | No file              | `a482bb7e4fa4`  |
| 599    | No file              | `a482bb7e4fa4`  |
| 592    | No file              | `a482bb7e4fa4`  |
| 586    | No file              | `a482bb7e4fa4`  |
| 577    | No file              | `a482bb7e4fa4`  |
| 569    | No file              | `a482bb7e4fa4`  |
| 561    | No file              | `a482bb7e4fa4`  |
| 554    | No file              | `a482bb7e4fa4`  |
| 542    | No file              | `a482bb7e4fa4`  |
| 532    | No file              | `a482bb7e4fa4`  |
| 531    | No file              | `a482bb7e4fa4`  |
| 526    | No file              | `a482bb7e4fa4`  |
| 521    | No file              | `a482bb7e4fa4`  |
| 517    | No file              | `a482bb7e4fa4`  |
| 510    | No file              | `a482bb7e4fa4`  |
| 508    | No file              | `a482bb7e4fa4`  |
| 504    | No file              | `a482bb7e4fa4`  |
| 497    | No file              | `a482bb7e4fa4`  |
| 491    | No file              | `a482bb7e4fa4`  |
| 485    | No file              | `a482bb7e4fa4`  |
| 478    | No file              | `a482bb7e4fa4`  |
| 472    | No file              | `a482bb7e4fa4`  |
| 466    | No file              | `a482bb7e4fa4`  |
| 457    | No file              | `a482bb7e4fa4`  |
| 452    | No file              | `a482bb7e4fa4`  |
| 449    | No file              | `a482bb7e4fa4`  |
| 435    | No file              | `a482bb7e4fa4`  |

<!-- versions:end -->

## Companion Files

| File             | Required | Role                                                     |
| ---------------- | -------- | -------------------------------------------------------- |
| `petoffset.dbss` | Required | `pet_id → (data_offset, data_size)` for variable records |
| `petgrade.dbss`  | Optional | `(species, variant) → grade` per pet type                |
| `petequipskill.bss` | Optional | `base_skill_id` → base skill name (Section 2, LOC type 10) |
| `petskill.dbss`, `petskilloffset.dbss` | Optional | `loot_skill_id` and `race_skill_id` → skill type |
| `stringtable.bss` | Optional | Key hashes of the skill type names, see [petskill.dbss](petskill_dbss.md#skill-types) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `pet_id`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

### File Layout

A record count, then the records back to back. Each record is a 4-byte key
prefix and the payload that `petoffset.dbss` addresses.

| Offset  | Type          | Field   | Notes                                                                  |
| ------- | ------------- | ------- | ---------------------------------------------------------------------- |
| `+0x00` | u32           | count   | Number of pet records (observed: 1,782 before 2026-09-27, 2,009 after) |
| `+0x04` | Record[count] | records | See Record                                                             |

`+0x04` is the key prefix of the first record (`first_record_key` in earlier
versions of this doc), not a standalone header field. Records begin
immediately at `+0x04`.

### Record (variable: 4 bytes + payload)

Each record is stored as
`[u32 key_prefix][data_bytes]`. The `key_prefix` (4 bytes) equals `pet_id`
and is also the first 4 bytes of `data_bytes`.

| Offset  | Type    | Field      | Notes                                                  |
| ------- | ------- | ---------- | ------------------------------------------------------ |
| `+0x00` | u32     | key_prefix | Equals `pet_id`                                        |
| `+0x04` | Payload | payload    | `data_size` bytes; the offset row points at this field |

### Payload (variable: 128 bytes + icon path text)

The 34-byte fixed header, the icon path, then the 94-byte fixed footer.
Counts are records on client 3473.

| Offset           | Type     | Field                         | Notes                                                                                   |
| ---------------- | -------- | ----------------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`          | u32      | pet_id                        | Unique record key; equal to the preceding 4-byte file prefix                            |
| `+0x04`          | u8       | variant                       | Sub-variant within the species (1–57 observed)                                          |
| `+0x05`          | u8       | species                       | Pet family/model code                                                                   |
| `+0x06`          | u8       | unknown_04                    | `0` in every record                                                                     |
| `+0x07`          | u8       | tier                          | Tier (0 = lowest, 4 = highest for regular pets)                                         |
| `+0x08`          | u8       | unknown_06                    | `1` in every record                                                                     |
| `+0x09`          | i32      | max_level                     | 10 on 1,994 records; Laila has 10, 20, 30 or 50 by `exp_key`                            |
| `+0x0D`          | i32      | max_hunger                    | `400` in every record                                                                   |
| `+0x11`          | u16      | exp_key                       | Key into [petexp.dbss](petexp_dbss.md): 1 to 4 for pets, 6 to 9 for the Laila grades    |
| `+0x13`          | u8       | is_indexed                    | `1` on 355 records                                                                      |
| `+0x14`          | u32      | default_action_index          | Default look within the `change_look_key` group                                         |
| `+0x18`          | u16      | change_look_key               | Key into [`petchangelook.dbss`](petchangelook_dbss.md); `0` on 614 records              |
| `+0x1A`          | str8     | icon_path                     | u64 byte length (`icon_path_len`), then the ASCII path with no null terminator          |
| `icon_path+0x00` | i64      | base_price_for_pet_market     | `30000` in every record                                                                 |
| `icon_path+0x08` | i64      | min_price_for_pet_market      | `base_price_for_pet_market × minest_percent_for_pet_market / 1,000,000`                  |
| `icon_path+0x10` | i64      | max_price_for_pet_market      | `base_price_for_pet_market × maxest_percent_for_pet_market / 1,000,000`                  |
| `icon_path+0x18` | i32      | minest_percent_for_pet_market | Millionths; `500000` in every record                                                    |
| `icon_path+0x1C` | i32      | maxest_percent_for_pet_market | Millionths; `1000000` in every record                                                   |
| `icon_path+0x20` | u32      | skill_max_count               | `2` in every record: `loot_skill_id` and `race_skill_id`                                 |
| `icon_path+0x24` | u16      | acquire_type_id               | Equip-skill roll pool; 0 = none. Pets key into [petequipskillaquire.dbss](petequipskillaquire_dbss.md), fairies (501 to 504) into [fairyequipskillaquire.dbss](fairyequipskillaquire_dbss.md) |
| `icon_path+0x26` | u16      | base_skill_id                 | The pet's base skill, a Section 2 `equip_skill_id` of [petequipskill.bss](../bss/petequipskill_bss.md) on all 2,009 records |
| `icon_path+0x28` | u16      | unknown_tail_28               | `0` in every record                                                                     |
| `icon_path+0x2A` | i32[10]  | action_rates                  | One millionths rate per pet action, see below                                           |
| `icon_path+0x52` | u8       | pet_type                      | `1` on the 21 fairy records, else `0`                                                   |
| `icon_path+0x53` | u16      | loot_skill_id                 | Key into [petskill.dbss](petskill_dbss.md): 11, 16 or 17 on 1,908 records; the pet window's "Basic" skill |
| `icon_path+0x55` | u16      | race_skill_id                 | Key into [petskill.dbss](petskill_dbss.md); the pet window's "Special" skill            |
| `icon_path+0x57` | u8       | unknown_57                    | `0` on 85 records, see Open Questions                                                   |
| `icon_path+0x58` | u8       | is_joker_pet_use              | `1` on 1,974 records                                                                    |
| `icon_path+0x59` | u8       | pc_room_type                  | `1` on 20 records, two each of ten species                                              |
| `icon_path+0x5A` | bytes[4] | unknown_tail_5a               | `0` in every record                                                                     |

The icon path is stored immediately after the fixed header, in ASCII.
**Not** null-terminated. Footer offsets are relative to the byte immediately
following the icon path. `unknown_57` keeps the name of its footer offset.

```text
New_UI_Common_forLua\Window\Stable\Pet\GoldStar_Pet_0004.dds
```

`exp_key` follows the tier on most pets (tier 0 has key 1, tier 1 key 2, tier 2 key 3, tiers 3 and 4 key 4). 138 records do not: key 4 on 55 tier-2 and 18 tier-1 records, key 2 on 54 tier-0 and 4 tier-2 records, key 3 on 7 tier-1 records.

Earlier versions of this doc read `exp_key` as `equip_skill_slots`, `is_indexed` as `unknown_10` (a u16 at `+0x10` that was `256` when set), `default_action_index` as `unknown_12` and `change_look_key` as `unknown_14` (a u32 at `+0x14`, `change_look_key << 16`). `max_level` was a u8, and the bytes of `max_hunger` read as `0x90000000` at `+0x08` and a constant `1` at `+0x0C`.

The ten `action_rates` follow the sheet's `Action_0` to `Action_9`, whose Korean comments name the actions: joy, feed, angry, sleepy, run, sit, play, crouch, cry and sulk. 1,642 of the 1,782 records before the 2026-09-27 update store ten times 1,000,000 and 96 store ten zeros; the rest mix 0 and 1,000,000 or carry smaller values such as 220,000, 100,000 and 40,000.

Earlier versions of this doc called the market fields and `skill_max_count` `unknown_00` (six `const_*` fields before that), `action_rates` `unknown_2a` (`upgrade_table` before that), `loot_skill_id` `unknown_53` (`tier_score`) and `base_skill_id` `equip_skill_id`. `pet_type`, `race_skill_id` and the two flags after `unknown_57` were listed as constant bytes.

### `petoffset.dbss`

Provides O(1) lookup of any pet record by `pet_id`. Records are **not** stored in file order; use the offset to locate any record.

| Offset  | Type              | Field | Notes                       |
| ------- | ----------------- | ----- | --------------------------- |
| `+0x00` | u32               | count | Must equal `pet.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row              |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                                           |
| ------- | ---- | ----------- | ------------------------------------------------------------------------------- |
| `+0x00` | u32  | pet_id      | Matches `pet_id` in the main record                                             |
| `+0x04` | u32  | data_offset | Absolute byte offset in `pet.dbss` to the **data** (past the 4-byte key prefix) |
| `+0x08` | u16  | data_size   | Size of data in bytes (excluding the 4-byte key prefix)                         |
| `+0x0A` | u16  | unknown_08  | Always 0                                                                        |

`record_start = data_offset - 4` gives the position of the 4-byte key prefix in the file.  
`total_record_size = data_size + 4`.  
The parser reads `data_size` and `unknown_08` as one u32 (`parse_bare_offset_rows()`).

## Layout 1

`pet_id` is a u16.

### Record (variable: 2 bytes + payload)

| Offset  | Type    | Field      | Notes                                                  |
| ------- | ------- | ---------- | ------------------------------------------------------ |
| `+0x00` | u16     | key_prefix | |
| `+0x02` | Payload | payload | |

### Payload (variable: 126 bytes + icon path text)

| Offset           | Type     | Field                         | Notes                                                                                   |
| ---------------- | -------- | ----------------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`          | u16      | pet_id | |
| `+0x02`          | u8       | variant | |
| `+0x03`          | u8       | species | |
| `+0x04`          | u8       | unknown_04 | |
| `+0x05`          | u8       | tier | |
| `+0x06`          | u8       | unknown_06 | |
| `+0x07`          | i32      | max_level | |
| `+0x0B`          | i32      | max_hunger | |
| `+0x0F`          | u16      | exp_key | |
| `+0x11`          | u8       | is_indexed | |
| `+0x12`          | u32      | default_action_index | |
| `+0x16`          | u16      | change_look_key | |
| `+0x18`          | str8     | icon_path | |
| `icon_path+0x00` | i64      | base_price_for_pet_market | |
| `icon_path+0x08` | i64      | min_price_for_pet_market | |
| `icon_path+0x10` | i64      | max_price_for_pet_market | |
| `icon_path+0x18` | i32      | minest_percent_for_pet_market | |
| `icon_path+0x1C` | i32      | maxest_percent_for_pet_market | |
| `icon_path+0x20` | u32      | skill_max_count | |
| `icon_path+0x24` | u16      | acquire_type_id | |
| `icon_path+0x26` | u16      | base_skill_id | |
| `icon_path+0x28` | u16      | unknown_tail_28 | |
| `icon_path+0x2A` | i32[10]  | action_rates | |
| `icon_path+0x52` | u8       | pet_type | |
| `icon_path+0x53` | u16      | loot_skill_id | |
| `icon_path+0x55` | u16      | race_skill_id | |
| `icon_path+0x57` | u8       | unknown_57 | |
| `icon_path+0x58` | u8       | is_joker_pet_use | |
| `icon_path+0x59` | u8       | pc_room_type | |
| `icon_path+0x5A` | bytes[4] | unknown_tail_5a | |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                                           |
| ------- | ---- | ----------- | ------------------------------------------------------------------------------- |
| `+0x00` | u16  | pet_id | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u16  | data_size | |
| `+0x08` | u16  | unknown_08 | |

## Notes

- Total file size = 4 + Σ(2 + `data_size`) over all records: 332,420 bytes for the 1,782 records before the 2026-09-27 client update, 376,078 bytes for 2,009 records after it.
- Record size varies because `icon_path_len` differs per pet (observed: 55–68 bytes). The 32-byte header and 94-byte footer are fixed; only the path varies.
- `pet_id` appears three times per record: as the 2-byte key prefix in the file, as field `+0x00` in the data header, and as the `pet_id` field in the `petoffset.dbss` index.
- English pet display names resolve from `languagedata_en.loc` with `str_type = 6` and `str_id1 = pet_id`.
- The fairy records are species 25 (Laila, 20 records, `exp_key` 6 to 9 by grade) and one "Fairy's Energy" record of species 100. They are the 21 records with `pet_type` 1 and the 21 with `acquire_type_id` 501 to 504, which have no row in `petequipskillaquire.dbss`.
- `acquire_type_id` values 301–304 appear for regular pets and correspond to tiers 0–4 (tier 0 → 301, tier 4 → 304); lower values (1, 2, 3, 4) and mid-range values (101–104, 201–204, 401–404) appear for specific sub-groups.
- 21 records have no `petgrade.dbss` row for their `(species, variant)` and show no grade.
- [`petleaderbuff.bss`](../bss/petleaderbuff_bss.md) is keyed by `tier`: tier `4` (Tier 5 in the game) holds the alpha pet's loot cooldown cut.
- [`petupgrade.bss`](../bss/petupgrade_bss.md) is keyed by `tier` too: tier `3` (Tier 4) holds the Tier 5 Pet Training item.

## Field Names

The names follow the `Pet_Table` sheet of a private server's `DataSheets.bexcel` on client 1784 (keyed by `CharacterKey`), which shares 1,264 records with client 3473, and the 2016 `gc::PetStaticStatus` member order: `_maxLevel`, `_maxHungry`, `_petExpKey`, `_isIndexed`, `_defaultActionIndex`, `_changeLookKey`, `_iconPath`, `_basePriceForPetMarket`, `_minPriceForPetMarket`, `_maxPriceForPetMarket`, `_minestPricePercent`, `_maxestPricePercent`, `_skillMaxCount`, `_skillList[2]`, `_learnAttractList[10]`, `_petEquipSkillAquireKey`. In the 2016 struct the four bytes at `+0x02` are one u32 `_fusionKey`: `variant`, `species`, a zero byte and `tier`.

| Column | Field | Equal (non-zero rows) |
| ------ | ----- | --------------------- |
| `Kind` (Korean comment "body type") | `variant` | 1,264 of 1,264 |
| `Race` ("race") | `species` | 1,262 of 1,264 |
| `Tier` ("grade") | `tier` | 1,023 of 1,023 |
| `Level` | `max_level` | 1,259 of 1,264 |
| `Hunger` | `max_hunger` | `400` on every sheet row and record |
| `RequireEXPType` | `exp_key` | 1,264 of 1,264 |
| `IsIndexed` | `is_indexed` | 285 of 285 |
| `DefaultActionIndex` ("appearance") | `default_action_index` | 1,249 of 1,249 |
| `PetChangeLookKey` | `change_look_key` | 956 of 956 |
| `basePriceForPetMarket`, `minestPercentForPetMarket`, `maxestPercentForPetMarket` | the market fields | `30000`, `500000` and `1000000` on every sheet row and record |
| `EquipSkillAquireKey` ("skill group") | `acquire_type_id` | 986 of 986 |
| `BaseSkill` ("base skill") | `base_skill_id` | 1,264 of 1,264 |
| `Action_0` to `Action_9` | `action_rates` | 1,168 of 1,168 to 1,187 of 1,187 per column |
| `PetType` | `pet_type` | 21 of 21 |
| `Skill_0` ("looting") | `loot_skill_id` | 1,221 of 1,264 |
| `Skill_1` ("race skill") | `race_skill_id` | 1,264 of 1,264 |
| `IsJokerPetUse` | `is_joker_pet_use` | 1,236 of 1,236 |
| `PcRoomType` | `pc_room_type` | 10 of 10 |

`BaseSkill` keys the `Pet_BaseSkill_Table` sheet, whose 60 rows match Section 2 of `petequipskill.bss` by skill number (60 of 60); `Pet_EquipSkill_Table` matches Section 1 (43 of 43). The sheet's `EquipSkill_0` to `EquipSkill_14` and `BoneScale` columns have no field in the record. The derived min and max prices are not sheet columns; the 2016 member order places them.

## Open Questions

### `unknown_57` Meaning

The u8 at footer `+0x57` is `0` on every record of species 4 (Penguin), 21 (Kuku), 39 (Young Crimson Dragon), 40 (Young Fogan), 46 (Arctic Fox, Black Leopard, Prankkebi, Tarkhes) and 49 (Jojo, Putrakium), 85 records on client 3473, and `1` on the rest. It sits between `race_skill_id` and `is_joker_pet_use`, where the sheet has no column. The private server's own `pet.dbss` (client 1784) stores the same byte with the same split by species, so it is filled from a source outside `Pet_Table`.
