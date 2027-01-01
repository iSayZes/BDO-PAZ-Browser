# `pet.dbss` Format

## Purpose

Defines one record per pet: species, tier, level cap, EXP table, look, icon path, market price fields, the loot, race and base skills, the equip-skill roll pool and the ten action rates. Each record is a specific pet at a specific tier (e.g. "Dog variant #40 at Tier 4"); fairies are pet records too (`pet_type` 1). Companion `petoffset.dbss` enables O(1) lookup by pet ID.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes   | Records                     | Row bytes                  |
| ------ | -------------- | ---------------- | ------- | --------------------------- | -------------------------- |
| 4      | 3561 and later | `pet.dbss`       | 384,114 | 2,009 Record, 2,009 Payload | 186 to 200, 191 on average |
| 4      | 3561 and later | `petoffset.dbss` | 24,112  | 2,009 Offset Row            | 12                         |
| 3      | 1685 to 3537   | `pet.dbss`       | 376,078 | 2,009 Payload, 2,009 Record | 180 to 194, 185 on average |
| 3      | 1685 to 3537   | `petoffset.dbss` | 20,094  | 2,009 Offset Row            | 10                         |
| 2      | 1346 to 1680   | `pet.dbss`       | 223,243 | 1,226 Payload, 1,226 Record | 176 to 190, 180 on average |
| 2      | 1346 to 1680   | `petoffset.dbss` | 12,264  | 1,226 Offset Row            | 10                         |
| 1      | 1261 to 1341   | `pet.dbss`       | 212,387 | 1,180 Payload               | 177 to 190, 180 on average |
| 1      | 1261 to 1341   | `petoffset.dbss` | 11,804  | 1,180 Offset Row            | 10                         |

| Layout | File             | Known              | Unknown    |
| ------ | ---------------- | ------------------ | ---------- |
| 4      | `pet.dbss`       | 384,114 B (100.0%) | 0 B (0.0%) |
| 4      | `petoffset.dbss` | 24,112 B (100.0%)  | 0 B (0.0%) |
| 3      | `pet.dbss`       | 376,078 B (100.0%) | 0 B (0.0%) |
| 3      | `petoffset.dbss` | 20,094 B (100.0%)  | 0 B (0.0%) |
| 2      | `pet.dbss`       | 223,243 B (100.0%) | 0 B (0.0%) |
| 2      | `petoffset.dbss` | 12,264 B (100.0%)  | 0 B (0.0%) |
| 1      | `pet.dbss`       | 212,387 B (100.0%) | 0 B (0.0%) |
| 1      | `petoffset.dbss` | 11,804 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `5673508d689c`  |
| 3561   | Layout 4 | `5673508d689c`  |
| 3537   | Layout 3 | `5673508d689c`  |
| 3483   | Layout 3 | `5673508d689c`  |
| 3482   | Layout 3 | `5673508d689c`  |
| 3474   | Layout 3 | `5673508d689c`  |
| 3473   | Layout 3 | `5673508d689c`  |
| 3464   | Layout 3 | `5673508d689c`  |
| 3458   | Layout 3 | `5673508d689c`  |
| 3454   | Layout 3 | `5673508d689c`  |
| 3444   | Layout 3 | `5673508d689c`  |
| 3435   | Layout 3 | `5673508d689c`  |
| 3426   | Layout 3 | `5673508d689c`  |
| 3418   | Layout 3 | `5673508d689c`  |
| 3412   | Layout 3 | `5673508d689c`  |
| 3402   | Layout 3 | `5673508d689c`  |
| 3396   | Layout 3 | `5673508d689c`  |
| 3387   | Layout 3 | `5673508d689c`  |
| 3381   | Layout 3 | `5673508d689c`  |
| 3373   | Layout 3 | `5673508d689c`  |
| 3364   | Layout 3 | `5673508d689c`  |
| 3356   | Layout 3 | `5673508d689c`  |
| 3349   | Layout 3 | `5673508d689c`  |
| 3342   | Layout 3 | `5673508d689c`  |
| 3335   | Layout 3 | `5673508d689c`  |
| 3326   | Layout 3 | `5673508d689c`  |
| 3321   | Layout 3 | `5673508d689c`  |
| 3314   | Layout 3 | `5673508d689c`  |
| 3303   | Layout 3 | `5673508d689c`  |
| 3302   | Layout 3 | `5673508d689c`  |
| 3293   | Layout 3 | `5673508d689c`  |
| 3283   | Layout 3 | `5673508d689c`  |
| 3275   | Layout 3 | `5673508d689c`  |
| 3267   | Layout 3 | `5673508d689c`  |
| 3258   | Layout 3 | `5673508d689c`  |
| 3251   | Layout 3 | `5673508d689c`  |
| 3242   | Layout 3 | `5673508d689c`  |
| 3235   | Layout 3 | `5673508d689c`  |
| 3229   | Layout 3 | `5673508d689c`  |
| 3212   | Layout 3 | `5673508d689c`  |
| 3203   | Layout 3 | `5673508d689c`  |
| 3193   | Layout 3 | `5673508d689c`  |
| 3186   | Layout 3 | `5673508d689c`  |
| 3177   | Layout 3 | `5673508d689c`  |
| 3169   | Layout 3 | `5673508d689c`  |
| 3158   | Layout 3 | `5673508d689c`  |
| 3151   | Layout 3 | `5673508d689c`  |
| 3144   | Layout 3 | `5673508d689c`  |
| 3133   | Layout 3 | `5673508d689c`  |
| 3125   | Layout 3 | `5673508d689c`  |
| 3118   | Layout 3 | `5673508d689c`  |
| 3111   | Layout 3 | `5673508d689c`  |
| 3103   | Layout 3 | `5673508d689c`  |
| 3095   | Layout 3 | `5673508d689c`  |
| 3086   | Layout 3 | `5673508d689c`  |
| 3072   | Layout 3 | `5673508d689c`  |
| 3062   | Layout 3 | `5673508d689c`  |
| 3052   | Layout 3 | `5673508d689c`  |
| 3045   | Layout 3 | `5673508d689c`  |
| 3037   | Layout 3 | `5673508d689c`  |
| 3030   | Layout 3 | `5673508d689c`  |
| 3021   | Layout 3 | `5673508d689c`  |
| 3012   | Layout 3 | `5673508d689c`  |
| 3002   | Layout 3 | `5673508d689c`  |
| 2995   | Layout 3 | `5673508d689c`  |
| 2987   | Layout 3 | `5673508d689c`  |
| 2978   | Layout 3 | `5673508d689c`  |
| 2970   | Layout 3 | `5673508d689c`  |
| 2959   | Layout 3 | `5673508d689c`  |
| 2951   | Layout 3 | `5673508d689c`  |
| 2942   | Layout 3 | `5673508d689c`  |
| 2935   | Layout 3 | `5673508d689c`  |
| 2932   | Layout 3 | `5673508d689c`  |
| 2923   | Layout 3 | `5673508d689c`  |
| 2919   | Layout 3 | `5673508d689c`  |
| 2907   | Layout 3 | `5673508d689c`  |
| 2900   | Layout 3 | `5673508d689c`  |
| 2891   | Layout 3 | `5673508d689c`  |
| 2882   | Layout 3 | `5673508d689c`  |
| 2872   | Layout 3 | `5673508d689c`  |
| 2863   | Layout 3 | `5673508d689c`  |
| 2855   | Layout 3 | `5673508d689c`  |
| 2849   | Layout 3 | `5673508d689c`  |
| 2844   | Layout 3 | `5673508d689c`  |
| 2834   | Layout 3 | `5673508d689c`  |
| 2825   | Layout 3 | `5673508d689c`  |
| 2819   | Layout 3 | `5673508d689c`  |
| 2811   | Layout 3 | `5673508d689c`  |
| 2803   | Layout 3 | `5673508d689c`  |
| 2794   | Layout 3 | `5673508d689c`  |
| 2783   | Layout 3 | `5673508d689c`  |
| 2774   | Layout 3 | `5673508d689c`  |
| 2765   | Layout 3 | `5673508d689c`  |
| 2756   | Layout 3 | `5673508d689c`  |
| 2750   | Layout 3 | `5673508d689c`  |
| 2743   | Layout 3 | `5673508d689c`  |
| 2736   | Layout 3 | `5673508d689c`  |
| 2726   | Layout 3 | `5673508d689c`  |
| 2717   | Layout 3 | `5673508d689c`  |
| 2709   | Layout 3 | `5673508d689c`  |
| 2703   | Layout 3 | `5673508d689c`  |
| 2695   | Layout 3 | `5673508d689c`  |
| 2684   | Layout 3 | `5673508d689c`  |
| 2672   | Layout 3 | `5673508d689c`  |
| 2665   | Layout 3 | `5673508d689c`  |
| 2657   | Layout 3 | `5673508d689c`  |
| 2649   | Layout 3 | `5673508d689c`  |
| 2644   | Layout 3 | `5673508d689c`  |
| 2637   | Layout 3 | `5673508d689c`  |
| 2629   | Layout 3 | `5673508d689c`  |
| 2619   | Layout 3 | `5673508d689c`  |
| 2612   | Layout 3 | `5673508d689c`  |
| 2606   | Layout 3 | `5673508d689c`  |
| 2602   | Layout 3 | `5673508d689c`  |
| 2601   | Layout 3 | `5673508d689c`  |
| 2592   | Layout 3 | `5673508d689c`  |
| 2583   | Layout 3 | `5673508d689c`  |
| 2575   | Layout 3 | `5673508d689c`  |
| 2567   | Layout 3 | `5673508d689c`  |
| 2560   | Layout 3 | `5673508d689c`  |
| 2553   | Layout 3 | `5673508d689c`  |
| 2545   | Layout 3 | `5673508d689c`  |
| 2538   | Layout 3 | `5673508d689c`  |
| 2529   | Layout 3 | `5673508d689c`  |
| 2519   | Layout 3 | `5673508d689c`  |
| 2513   | Layout 3 | `5673508d689c`  |
| 2510   | Layout 3 | `5673508d689c`  |
| 2507   | Layout 3 | `5673508d689c`  |
| 2503   | Layout 3 | `5673508d689c`  |
| 2498   | Layout 3 | `5673508d689c`  |
| 2492   | Layout 3 | `5673508d689c`  |
| 2487   | Layout 3 | `5673508d689c`  |
| 2480   | Layout 3 | `5673508d689c`  |
| 2474   | Layout 3 | `5673508d689c`  |
| 2468   | Layout 3 | `5673508d689c`  |
| 2460   | Layout 3 | `5673508d689c`  |
| 2453   | Layout 3 | `5673508d689c`  |
| 2444   | Layout 3 | `5673508d689c`  |
| 2438   | Layout 3 | `5673508d689c`  |
| 2434   | Layout 3 | `5673508d689c`  |
| 2429   | Layout 3 | `5673508d689c`  |
| 2421   | Layout 3 | `5673508d689c`  |
| 2414   | Layout 3 | `5673508d689c`  |
| 2407   | Layout 3 | `5673508d689c`  |
| 2401   | Layout 3 | `5673508d689c`  |
| 2397   | Layout 3 | `5673508d689c`  |
| 2393   | Layout 3 | `5673508d689c`  |
| 2384   | Layout 3 | `5673508d689c`  |
| 2378   | Layout 3 | `5673508d689c`  |
| 2372   | Layout 3 | `5673508d689c`  |
| 2358   | Layout 3 | `5673508d689c`  |
| 2352   | Layout 3 | `5673508d689c`  |
| 2347   | Layout 3 | `5673508d689c`  |
| 2343   | Layout 3 | `5673508d689c`  |
| 2335   | Layout 3 | `5673508d689c`  |
| 2327   | Layout 3 | `5673508d689c`  |
| 2324   | Layout 3 | `5673508d689c`  |
| 2319   | Layout 3 | `5673508d689c`  |
| 2313   | Layout 3 | `5673508d689c`  |
| 2308   | Layout 3 | `5673508d689c`  |
| 2302   | Layout 3 | `5673508d689c`  |
| 2295   | Layout 3 | `5673508d689c`  |
| 2290   | Layout 3 | `5673508d689c`  |
| 2284   | Layout 3 | `5673508d689c`  |
| 2276   | Layout 3 | `5673508d689c`  |
| 2269   | Layout 3 | `5673508d689c`  |
| 2259   | Layout 3 | `5673508d689c`  |
| 2250   | Layout 3 | `5673508d689c`  |
| 2243   | Layout 3 | `5673508d689c`  |
| 2235   | Layout 3 | `5673508d689c`  |
| 2229   | Layout 3 | `5673508d689c`  |
| 2224   | Layout 3 | `5673508d689c`  |
| 2218   | Layout 3 | `5673508d689c`  |
| 2215   | Layout 3 | `5673508d689c`  |
| 2207   | Layout 3 | `5673508d689c`  |
| 2203   | Layout 3 | `5673508d689c`  |
| 2196   | Layout 3 | `5673508d689c`  |
| 2192   | Layout 3 | `5673508d689c`  |
| 2189   | Layout 3 | `5673508d689c`  |
| 2183   | Layout 3 | `5673508d689c`  |
| 2179   | Layout 3 | `5673508d689c`  |
| 2171   | Layout 3 | `5673508d689c`  |
| 2163   | Layout 3 | `5673508d689c`  |
| 2156   | Layout 3 | `5673508d689c`  |
| 2151   | Layout 3 | `5673508d689c`  |
| 2147   | Layout 3 | `5673508d689c`  |
| 2142   | Layout 3 | `5673508d689c`  |
| 2138   | Layout 3 | `5673508d689c`  |
| 2134   | Layout 3 | `5673508d689c`  |
| 2130   | Layout 3 | `5673508d689c`  |
| 2122   | Layout 3 | `5673508d689c`  |
| 2107   | Layout 3 | `5673508d689c`  |
| 2098   | Layout 3 | `5673508d689c`  |
| 2089   | Layout 3 | `5673508d689c`  |
| 2081   | Layout 3 | `5673508d689c`  |
| 2073   | Layout 3 | `5673508d689c`  |
| 2067   | Layout 3 | `5673508d689c`  |
| 2063   | Layout 3 | `5673508d689c`  |
| 2059   | Layout 3 | `5673508d689c`  |
| 2052   | Layout 3 | `5673508d689c`  |
| 2044   | Layout 3 | `5673508d689c`  |
| 2039   | Layout 3 | `5673508d689c`  |
| 2032   | Layout 3 | `5673508d689c`  |
| 2025   | Layout 3 | `5673508d689c`  |
| 2011   | Layout 3 | `5673508d689c`  |
| 2005   | Layout 3 | `5673508d689c`  |
| 2000   | Layout 3 | `5673508d689c`  |
| 1996   | Layout 3 | `5673508d689c`  |
| 1991   | Layout 3 | `5673508d689c`  |
| 1985   | Layout 3 | `5673508d689c`  |
| 1980   | Layout 3 | `5673508d689c`  |
| 1969   | Layout 3 | `5673508d689c`  |
| 1964   | Layout 3 | `5673508d689c`  |
| 1958   | Layout 3 | `5673508d689c`  |
| 1950   | Layout 3 | `5673508d689c`  |
| 1945   | Layout 3 | `5673508d689c`  |
| 1937   | Layout 3 | `5673508d689c`  |
| 1933   | Layout 3 | `5673508d689c`  |
| 1927   | Layout 3 | `5673508d689c`  |
| 1921   | Layout 3 | `5673508d689c`  |
| 1914   | Layout 3 | `5673508d689c`  |
| 1908   | Layout 3 | `5673508d689c`  |
| 1897   | Layout 3 | `5673508d689c`  |
| 1892   | Layout 3 | `5673508d689c`  |
| 1886   | Layout 3 | `5673508d689c`  |
| 1881   | Layout 3 | `5673508d689c`  |
| 1871   | Layout 3 | `5673508d689c`  |
| 1866   | Layout 3 | `5673508d689c`  |
| 1862   | Layout 3 | `5673508d689c`  |
| 1854   | Layout 3 | `5673508d689c`  |
| 1846   | Layout 3 | `5673508d689c`  |
| 1838   | Layout 3 | `5673508d689c`  |
| 1832   | Layout 3 | `5673508d689c`  |
| 1826   | Layout 3 | `5673508d689c`  |
| 1822   | Layout 3 | `5673508d689c`  |
| 1818   | Layout 3 | `5673508d689c`  |
| 1804   | Layout 3 | `5673508d689c`  |
| 1794   | Layout 3 | `5673508d689c`  |
| 1790   | Layout 3 | `5673508d689c`  |
| 1784   | Layout 3 | `5673508d689c`  |
| 1774   | Layout 3 | `5673508d689c`  |
| 1771   | Layout 3 | `5673508d689c`  |
| 1762   | Layout 3 | `5673508d689c`  |
| 1759   | Layout 3 | `5673508d689c`  |
| 1754   | Layout 3 | `5673508d689c`  |
| 1749   | Layout 3 | `5673508d689c`  |
| 1743   | Layout 3 | `5673508d689c`  |
| 1737   | Layout 3 | `5673508d689c`  |
| 1731   | Layout 3 | `5673508d689c`  |
| 1725   | Layout 3 | `5673508d689c`  |
| 1717   | Layout 3 | `5673508d689c`  |
| 1710   | Layout 3 | `5673508d689c`  |
| 1704   | Layout 3 | `5673508d689c`  |
| 1698   | Layout 3 | `5673508d689c`  |
| 1690   | Layout 3 | `5673508d689c`  |
| 1685   | Layout 3 | `5673508d689c`  |
| 1680   | Layout 2 | `5673508d689c`  |
| 1674   | Layout 2 | `5673508d689c`  |
| 1668   | Layout 2 | `5673508d689c`  |
| 1659   | Layout 2 | `5673508d689c`  |
| 1649   | Layout 2 | `5673508d689c`  |
| 1642   | Layout 2 | `5673508d689c`  |
| 1636   | Layout 2 | `5673508d689c`  |
| 1628   | Layout 2 | `5673508d689c`  |
| 1622   | Layout 2 | `5673508d689c`  |
| 1614   | Layout 2 | `5673508d689c`  |
| 1608   | Layout 2 | `5673508d689c`  |
| 1602   | Layout 2 | `5673508d689c`  |
| 1598   | Layout 2 | `5673508d689c`  |
| 1594   | Layout 2 | `5673508d689c`  |
| 1590   | Layout 2 | `5673508d689c`  |
| 1587   | Layout 2 | `5673508d689c`  |
| 1584   | Layout 2 | `5673508d689c`  |
| 1579   | Layout 2 | `5673508d689c`  |
| 1572   | Layout 2 | `5673508d689c`  |
| 1565   | Layout 2 | `5673508d689c`  |
| 1559   | Layout 2 | `5673508d689c`  |
| 1554   | Layout 2 | `5673508d689c`  |
| 1547   | Layout 2 | `5673508d689c`  |
| 1537   | Layout 2 | `5673508d689c`  |
| 1529   | Layout 2 | `5673508d689c`  |
| 1524   | Layout 2 | `5673508d689c`  |
| 1519   | Layout 2 | `5673508d689c`  |
| 1509   | Layout 2 | `5673508d689c`  |
| 1506   | Layout 2 | `5673508d689c`  |
| 1504   | Layout 2 | `5673508d689c`  |
| 1500   | Layout 2 | `5673508d689c`  |
| 1493   | Layout 2 | `5673508d689c`  |
| 1489   | Layout 2 | `5673508d689c`  |
| 1485   | Layout 2 | `5673508d689c`  |
| 1481   | Layout 2 | `5673508d689c`  |
| 1474   | Layout 2 | `5673508d689c`  |
| 1466   | Layout 2 | `5673508d689c`  |
| 1462   | Layout 2 | `5673508d689c`  |
| 1459   | Layout 2 | `5673508d689c`  |
| 1453   | Layout 2 | `5673508d689c`  |
| 1450   | Layout 2 | `5673508d689c`  |
| 1445   | Layout 2 | `5673508d689c`  |
| 1439   | Layout 2 | `5673508d689c`  |
| 1433   | Layout 2 | `5673508d689c`  |
| 1430   | Layout 2 | `5673508d689c`  |
| 1426   | Layout 2 | `5673508d689c`  |
| 1421   | Layout 2 | `5673508d689c`  |
| 1417   | Layout 2 | `5673508d689c`  |
| 1416   | Layout 2 | `5673508d689c`  |
| 1409   | Layout 2 | `5673508d689c`  |
| 1405   | Layout 2 | `5673508d689c`  |
| 1401   | Layout 2 | `5673508d689c`  |
| 1396   | Layout 2 | `5673508d689c`  |
| 1391   | Layout 2 | `5673508d689c`  |
| 1390   | Layout 2 | `5673508d689c`  |
| 1386   | Layout 2 | `5673508d689c`  |
| 1381   | Layout 2 | `5673508d689c`  |
| 1379   | Layout 2 | `5673508d689c`  |
| 1372   | Layout 2 | `5673508d689c`  |
| 1366   | Layout 2 | `5673508d689c`  |
| 1364   | Layout 2 | `5673508d689c`  |
| 1363   | Layout 2 | `5673508d689c`  |
| 1360   | Layout 2 | `5673508d689c`  |
| 1358   | Layout 2 | `5673508d689c`  |
| 1355   | Layout 2 | `5673508d689c`  |
| 1351   | Layout 2 | `5673508d689c`  |
| 1348   | Layout 2 | `5673508d689c`  |
| 1346   | Layout 2 | `5673508d689c`  |
| 1341   | Layout 1 | `5673508d689c`  |
| 1340   | Layout 1 | `5673508d689c`  |
| 1338   | Layout 1 | `5673508d689c`  |
| 1335   | Layout 1 | `5673508d689c`  |
| 1333   | Layout 1 | `5673508d689c`  |
| 1329   | Layout 1 | `5673508d689c`  |
| 1327   | Layout 1 | `5673508d689c`  |
| 1324   | Layout 1 | `5673508d689c`  |
| 1321   | Layout 1 | `5673508d689c`  |
| 1319   | Layout 1 | `5673508d689c`  |
| 1318   | Layout 1 | `5673508d689c`  |
| 1316   | Layout 1 | `5673508d689c`  |
| 1313   | Layout 1 | `5673508d689c`  |
| 1311   | Layout 1 | `5673508d689c`  |
| 1309   | Layout 1 | `5673508d689c`  |
| 1304   | Layout 1 | `5673508d689c`  |
| 1292   | Layout 1 | `5673508d689c`  |
| 1286   | Layout 1 | `5673508d689c`  |
| 1280   | No file  | `5673508d689c`  |
| 1276   | No file  | `5673508d689c`  |
| 1267   | Layout 1 | `5673508d689c`  |
| 1261   | Layout 1 | `5673508d689c`  |
| 1256   | No file  | `5673508d689c`  |
| 1250   | No file  | `5673508d689c`  |
| 1246   | No file  | `5673508d689c`  |
| 1239   | No file  | `5673508d689c`  |
| 1230   | No file  | `5673508d689c`  |
| 1226   | No file  | `5673508d689c`  |
| 1220   | No file  | `5673508d689c`  |
| 1217   | No file  | `5673508d689c`  |
| 1211   | No file  | `5673508d689c`  |
| 1210   | No file  | `5673508d689c`  |
| 1208   | No file  | `5673508d689c`  |
| 1203   | No file  | `5673508d689c`  |
| 1197   | No file  | `5673508d689c`  |
| 1194   | No file  | `5673508d689c`  |
| 1192   | No file  | `5673508d689c`  |
| 1187   | No file  | `5673508d689c`  |
| 1183   | No file  | `5673508d689c`  |
| 1177   | No file  | `5673508d689c`  |
| 1173   | No file  | `5673508d689c`  |
| 1167   | No file  | `5673508d689c`  |
| 1164   | No file  | `5673508d689c`  |
| 1156   | No file  | `5673508d689c`  |
| 1149   | No file  | `5673508d689c`  |
| 1144   | No file  | `5673508d689c`  |
| 1137   | No file  | `5673508d689c`  |
| 1132   | No file  | `5673508d689c`  |
| 1127   | No file  | `5673508d689c`  |
| 1122   | No file  | `5673508d689c`  |
| 1118   | No file  | `5673508d689c`  |
| 1114   | No file  | `5673508d689c`  |
| 1109   | No file  | `5673508d689c`  |
| 1102   | No file  | `5673508d689c`  |
| 1096   | No file  | `5673508d689c`  |
| 1088   | No file  | `5673508d689c`  |
| 1081   | No file  | `5673508d689c`  |
| 1076   | No file  | `5673508d689c`  |
| 1069   | No file  | `5673508d689c`  |
| 1064   | No file  | `5673508d689c`  |
| 1058   | No file  | `5673508d689c`  |
| 1051   | No file  | `5673508d689c`  |
| 1044   | No file  | `5673508d689c`  |
| 1036   | No file  | `5673508d689c`  |
| 1026   | No file  | `5673508d689c`  |
| 1016   | No file  | `5673508d689c`  |
| 1009   | No file  | `5673508d689c`  |
| 1005   | No file  | `5673508d689c`  |
| 1000   | No file  | `5673508d689c`  |
| 998    | No file  | `5673508d689c`  |
| 990    | No file  | `5673508d689c`  |
| 979    | No file  | `5673508d689c`  |
| 972    | No file  | `5673508d689c`  |
| 963    | No file  | `5673508d689c`  |
| 955    | No file  | `5673508d689c`  |
| 946    | No file  | `5673508d689c`  |
| 938    | No file  | `5673508d689c`  |
| 927    | No file  | `5673508d689c`  |
| 911    | No file  | `5673508d689c`  |
| 904    | No file  | `5673508d689c`  |
| 899    | No file  | `5673508d689c`  |
| 894    | No file  | `5673508d689c`  |
| 885    | No file  | `5673508d689c`  |
| 879    | No file  | `5673508d689c`  |
| 872    | No file  | `5673508d689c`  |
| 864    | No file  | `5673508d689c`  |
| 855    | No file  | `5673508d689c`  |
| 853    | No file  | `5673508d689c`  |
| 845    | No file  | `5673508d689c`  |
| 837    | No file  | `5673508d689c`  |
| 829    | No file  | `5673508d689c`  |
| 822    | No file  | `5673508d689c`  |
| 814    | No file  | `5673508d689c`  |
| 805    | No file  | `5673508d689c`  |
| 794    | No file  | `5673508d689c`  |
| 787    | No file  | `5673508d689c`  |
| 780    | No file  | `5673508d689c`  |
| 771    | No file  | `5673508d689c`  |
| 760    | No file  | `5673508d689c`  |
| 748    | No file  | `5673508d689c`  |
| 741    | No file  | `5673508d689c`  |
| 736    | No file  | `5673508d689c`  |
| 731    | No file  | `5673508d689c`  |
| 723    | No file  | `5673508d689c`  |
| 711    | No file  | `5673508d689c`  |
| 707    | No file  | `5673508d689c`  |
| 697    | No file  | `5673508d689c`  |
| 689    | No file  | `5673508d689c`  |
| 683    | No file  | `5673508d689c`  |
| 678    | No file  | `5673508d689c`  |
| 670    | No file  | `5673508d689c`  |
| 661    | No file  | `5673508d689c`  |
| 656    | No file  | `5673508d689c`  |
| 652    | No file  | `5673508d689c`  |
| 643    | No file  | `5673508d689c`  |
| 637    | No file  | `5673508d689c`  |
| 630    | No file  | `5673508d689c`  |
| 627    | No file  | `5673508d689c`  |
| 621    | No file  | `5673508d689c`  |
| 617    | No file  | `5673508d689c`  |
| 615    | No file  | `5673508d689c`  |
| 606    | No file  | `5673508d689c`  |
| 599    | No file  | `5673508d689c`  |
| 592    | No file  | `5673508d689c`  |
| 586    | No file  | `5673508d689c`  |
| 577    | No file  | `5673508d689c`  |
| 569    | No file  | `5673508d689c`  |
| 561    | No file  | `5673508d689c`  |
| 554    | No file  | `5673508d689c`  |
| 542    | No file  | `5673508d689c`  |
| 532    | No file  | `5673508d689c`  |
| 531    | No file  | `5673508d689c`  |
| 526    | No file  | `5673508d689c`  |
| 521    | No file  | `5673508d689c`  |
| 517    | No file  | `5673508d689c`  |
| 510    | No file  | `5673508d689c`  |
| 508    | No file  | `5673508d689c`  |
| 504    | No file  | `5673508d689c`  |
| 497    | No file  | `5673508d689c`  |
| 491    | No file  | `5673508d689c`  |
| 485    | No file  | `5673508d689c`  |
| 478    | No file  | `5673508d689c`  |
| 472    | No file  | `5673508d689c`  |
| 466    | No file  | `5673508d689c`  |
| 457    | No file  | `5673508d689c`  |
| 452    | No file  | `5673508d689c`  |
| 449    | No file  | `5673508d689c`  |
| 435    | No file  | `5673508d689c`  |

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

## Layout 4

Client 3561 widened `pet_id`, a character key, to a u32. The hex in
`padding_04` is the offset in Layout 3.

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
| `+0x06`          | u8       | padding_04                    | Unused byte of the u32 fusion key (one u32 in the 2016 PDB). See Fusion Key |
| `+0x07`          | u8       | tier                          | Tier (0 = lowest, 4 = highest for regular pets)                                         |
| `+0x08`          | u8       | is_valid                      | `1` in every record. The client's row check sets it once every check passed             |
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
| `icon_path+0x26` | u32      | base_skill_id                 | The pet's base skill, a Section 2 `equip_skill_id` of [petequipskill.bss](../bss/petequipskill_bss.md) on all 2,009 records |
| `icon_path+0x2A` | i32[10]  | action_rates                  | One millionths rate per pet action, see below                                           |
| `icon_path+0x52` | u8       | pet_type                      | `1` on the 21 fairy records, else `0`                                                   |
| `icon_path+0x53` | u16      | loot_skill_id                 | Key into [petskill.dbss](petskill_dbss.md): 11, 16 or 17 on 1,908 records; the pet window's "Basic" skill |
| `icon_path+0x55` | u16      | race_skill_id                 | Key into [petskill.dbss](petskill_dbss.md); the pet window's "Special" skill            |
| `icon_path+0x57` | u8       | can_summon_several            | `0` when only one pet of the species can be out at a time, see Only One Allowed         |
| `icon_path+0x58` | u8       | is_joker_pet_use              | `1` on 1,974 records                                                                    |
| `icon_path+0x59` | u8       | pc_room_type                  | `1` on 20 records, two each of ten species                                              |
| `icon_path+0x5A` | f32      | bone_scale                    | `0.0` in every record                                                                   |

The icon path is stored immediately after the fixed header, in ASCII.
**Not** null-terminated. Footer offsets are relative to the byte immediately
following the icon path.

```text
New_UI_Common_forLua\Window\Stable\Pet\GoldStar_Pet_0004.dds
```

`exp_key` follows the tier on most pets (tier 0 has key 1, tier 1 key 2, tier 2 key 3, tiers 3 and 4 key 4). 138 records do not: key 4 on 55 tier-2 and 18 tier-1 records, key 2 on 54 tier-0 and 4 tier-2 records, key 3 on 7 tier-1 records.

Earlier versions of this doc read `exp_key` as `equip_skill_slots`, `is_indexed` as `unknown_10` (a u16 at `+0x10` that was `256` when set), `default_action_index` as `unknown_12` and `change_look_key` as `unknown_14` (a u32 at `+0x14`, `change_look_key << 16`). `max_level` was a u8, and the bytes of `max_hunger` read as `0x90000000` at `+0x08` and a constant `1` at `+0x0C`.

The ten `action_rates` follow the sheet's `Action_0` to `Action_9`, whose Korean comments name the actions: joy, feed, angry, sleepy, run, sit, play, crouch, cry and sulk. 1,642 of the 1,782 records before the 2026-09-27 update store ten times 1,000,000 and 96 store ten zeros; the rest mix 0 and 1,000,000 or carry smaller values such as 220,000, 100,000 and 40,000.

Earlier versions of this doc split `base_skill_id` into a u16 and `unknown_tail_28`, and called `can_summon_several` `unknown_57`, `bone_scale` `unknown_tail_5a`, `padding_04` `unknown_04` and `is_valid` `unknown_06`. Before that they called the market fields and `skill_max_count` `unknown_00` (six `const_*` fields before that), `action_rates` `unknown_2a` (`upgrade_table` before that), `loot_skill_id` `unknown_53` (`tier_score`) and `base_skill_id` `equip_skill_id`. `pet_type`, `race_skill_id` and the two flags after `can_summon_several` were listed as constant bytes.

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
| `+0x08` | u32  | data_size   | Size of data in bytes (excluding the 4-byte key prefix)                         |

`record_start = data_offset - 4` gives the position of the 4-byte key prefix in the file.  
`total_record_size = data_size + 4`.

## Layout 3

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
| `+0x04`          | u8       | padding_04 | Unused byte of the u32 fusion key (one u32 in the 2016 PDB) |
| `+0x05`          | u8       | tier | |
| `+0x06`          | u8       | is_valid | |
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
| `icon_path+0x26` | u32      | base_skill_id | |
| `icon_path+0x2A` | i32[10]  | action_rates | |
| `icon_path+0x52` | u8       | pet_type | |
| `icon_path+0x53` | u16      | loot_skill_id | |
| `icon_path+0x55` | u16      | race_skill_id | |
| `icon_path+0x57` | u8       | can_summon_several | |
| `icon_path+0x58` | u8       | is_joker_pet_use | |
| `icon_path+0x59` | u8       | pc_room_type | |
| `icon_path+0x5A` | f32      | bone_scale | |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                                           |
| ------- | ---- | ----------- | ------------------------------------------------------------------------------- |
| `+0x00` | u16  | pet_id | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Layout 2

The payload ends after `pc_room_type`: it has no `bone_scale`.

### Payload (variable: 122 bytes + icon path text)

| Offset           | Type     | Field                         | Notes                                                                                   |
| ---------------- | -------- | ----------------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`          | u16      | pet_id | |
| `+0x02`          | u8       | variant | |
| `+0x03`          | u8       | species | |
| `+0x04`          | u8       | padding_04 | Unused byte of the u32 fusion key (one u32 in the 2016 PDB) |
| `+0x05`          | u8       | tier | |
| `+0x06`          | u8       | is_valid | |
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
| `icon_path+0x26` | u32      | base_skill_id | |
| `icon_path+0x2A` | i32[10]  | action_rates | |
| `icon_path+0x52` | u8       | pet_type | |
| `icon_path+0x53` | u16      | loot_skill_id | |
| `icon_path+0x55` | u16      | race_skill_id | |
| `icon_path+0x57` | u8       | can_summon_several | |
| `icon_path+0x58` | u8       | is_joker_pet_use | |
| `icon_path+0x59` | u8       | pc_room_type | |

## Layout 1

The payloads follow the count with no key prefix in front of each. The
offset rows point at the same field, the first byte of the payload.

### File Layout

| Offset  | Type           | Field   | Notes |
| ------- | -------------- | ------- | ----- |
| `+0x00` | u32            | count   |       |
| `+0x04` | Payload[count] | records |       |

## Fusion Key

`variant`, `species`, `padding_04` and `tier` are one u32 in the game code,
`tier * 0x1000000 + species * 0x100 + variant`. The loader of client 1784
cuts each of the three to a byte before it adds them, so the third byte is
never set. [`petoldfusion.dbss`](petoldfusion_dbss.md) and
[`possiblefusionpet.bss`](../bss/possiblefusionpet_bss.md) key their rows by
the same u32, and [`petgrade.dbss`](petgrade_dbss.md) by its lower half.

## Only One Allowed

`can_summon_several` is `0` when only one pet of the species can be out at
a time. It is not a column of the `Pet_Table` sheet: the client's row check
sets it to `0` when the species is in the list `PetOnlyOne` of the sheet
`LocalizingOption`, else to `1`, and the game refuses to take out a pet of such a species
while another one is out (checked in the game code of client 1784). The
client has the message "You cannot summon more than one of this pet type at
once."

The limit counts per species, not per pet name. Arctic Fox, Black Leopard,
Prankkebi and Tarkhes share species 46, so one of them blocks the other
three. All pets of a species have the same value. The species with `0` on client
3561, 85 records:

| `species` | Pets                                           | Records |
| --------: | ---------------------------------------------- | ------: |
| 4         | Penguin                                        | 10      |
| 21        | Kuku                                           | 10      |
| 39        | Young Crimson Dragon                           | 25      |
| 40        | Young Fogan                                    | 5       |
| 46        | Arctic Fox, Black Leopard, Prankkebi, Tarkhes  | 20      |
| 49        | Jojo, Putrakium                                | 15      |

Another Arctic Fox (species 71) and Young Fogan (species 77) have `1`.
Client 1261 has `0` on species 4, 21, 39 and 40 only, client 1286 also on
46 and client 1680 also on 49.

## Notes

- Total file size = 4 + Σ(key size + `data_size`) over all records, with a 4-byte key in Layout 4 and a 2-byte key before. In Layout 3 that is 332,420 bytes for the 1,782 records before the 2026-09-27 client update, 376,078 bytes for 2,009 records after it.
- Record size varies because `icon_path_len` differs per pet (observed: 55–68 bytes). The 32-byte header and 94-byte footer are fixed; only the path varies.
- `pet_id` appears three times per record: as the key prefix in the file (4 bytes in Layout 4, 2 bytes before), as field `+0x00` in the data header, and as the `pet_id` field in the `petoffset.dbss` index.
- English pet display names resolve from `languagedata_en.loc` with `str_type = 6` and `str_id1 = pet_id`.
- The fairy records are species 25 (Laila, 20 records, `exp_key` 6 to 9 by grade) and one "Fairy's Energy" record of species 100. They are the 21 records with `pet_type` 1 and the 21 with `acquire_type_id` 501 to 504, which have no row in `petequipskillaquire.dbss`.
- `acquire_type_id` values 301–304 appear for regular pets and correspond to tiers 0–4 (tier 0 → 301, tier 4 → 304); lower values (1, 2, 3, 4) and mid-range values (101–104, 201–204, 401–404) appear for specific sub-groups.
- 21 records have no `petgrade.dbss` row for their `(species, variant)` and show no grade.
- [`petleaderbuff.bss`](../bss/petleaderbuff_bss.md) is keyed by `tier`: tier `4` (Tier 5 in the game) holds the alpha pet's loot cooldown cut.
- [`petupgrade.bss`](../bss/petupgrade_bss.md) is keyed by `tier` too: tier `3` (Tier 4) holds the Tier 5 Pet Training item.

## Field Names

The names follow the `Pet_Table` sheet of the version 1784 server datasheets (keyed by `CharacterKey`), which shares 1,264 records with client 3473, and the 2016 `gc::PetStaticStatus` member order: `_maxLevel`, `_maxHungry`, `_petExpKey`, `_isIndexed`, `_defaultActionIndex`, `_changeLookKey`, `_iconPath`, `_basePriceForPetMarket`, `_minPriceForPetMarket`, `_maxPriceForPetMarket`, `_minestPricePercent`, `_maxestPricePercent`, `_skillMaxCount`, `_skillList[2]`, `_learnAttractList[10]`, `_petEquipSkillAquireKey`. In the 2016 struct the four bytes after `pet_id` are one u32 `_fusionKey`.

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

`BaseSkill` keys the `Pet_BaseSkill_Table` sheet, whose 60 rows match Section 2 of `petequipskill.bss` by skill number (60 of 60); `Pet_EquipSkill_Table` matches Section 1 (43 of 43). `BoneScale` is `bone_scale` by the loader of client 1784, and `<null>` on every sheet row, so the values say nothing. The sheet's `EquipSkill_0` to `EquipSkill_14` columns have no field in the record. The derived min and max prices are not sheet columns; the 2016 member order places them.
